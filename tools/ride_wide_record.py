"""Run referee/long_contact.py unchanged and record, for counting standing
waves in a wide 2D box, the surface profile at every frame and the sphere
positions at every POS_EVERY-th frame, in chunks that survive a killed job.

Same wrapping as tools/l0024_record_positions.py: the script's load_bulk is
replaced by one whose frame_quantities first copies what it is handed, then
calls the real function.  Nothing in the dynamics is touched.  The frame's
absolute time is read from the Simulation object (captured by wrapping its
__init__), as long_contact computes it: cycle * T + t_local.

Every FLUSH frames (default 320 = 10 cycles) the recorder writes
OUTDIR/surface/chunk_<first frame time>.npz with
  time[F]                 absolute time of each frame
  plate_z[F]              plate height
  h[F, NB]                mean height above the plate of the sphere centres in
                          each of NB equal columns across the box (NaN if empty)
  count[F, NB]            spheres in each column
  pos_time[P], r[P, N, 2] (x, z) of every sphere at every POS_EVERY-th frame,
                          float32
On resume the frames after the checkpoint are recorded again; analysis keeps
one frame per time (tools/ride_wide_waves.py).

usage: ride_wide_record.py --columns NB --pos-every K -- <long_contact arguments>
"""
import importlib.util
import json
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def main(argv):
    i = argv.index("--")
    opts, rest = argv[:i], argv[i + 1:]
    nb = int(opts[opts.index("--columns") + 1])
    pos_every = int(opts[opts.index("--pos-every") + 1])
    flush = int(opts[opts.index("--flush") + 1]) if "--flush" in opts else 320
    outdir = Path(rest[rest.index("--outdir") + 1]).expanduser().resolve()
    engine = Path(rest[rest.index("--engine") + 1]).expanduser().resolve()
    L = float(rest[rest.index("--L") + 1])
    sdir = outdir / "surface"

    sys.path.insert(0, str(engine))
    import granular.sim as gs
    holder = {}
    _init = gs.Simulation.__init__

    def init(self, *a, **k):
        _init(self, *a, **k)
        holder["sim"] = self
    gs.Simulation.__init__ = init

    spec = importlib.util.spec_from_file_location("lc_script", ROOT / "referee" / "long_contact.py")
    mod = importlib.util.module_from_spec(spec)
    sys.modules["lc_script"] = mod
    spec.loader.exec_module(mod)
    _load_bulk = mod.load_bulk
    buf = dict(time=[], plate_z=[], h=[], count=[], pos_time=[], r=[])
    state = dict(frames=0, chunks=0)

    def write():
        if not buf["time"]:
            return
        sdir.mkdir(parents=True, exist_ok=True)
        name = sdir / f"chunk_{buf['time'][0]:017.6f}.npz"
        tmp = sdir / "chunk.tmp.npz"
        np.savez_compressed(tmp, time=np.array(buf["time"]), plate_z=np.array(buf["plate_z"]),
                            h=np.array(buf["h"], dtype=np.float32),
                            count=np.array(buf["count"], dtype=np.int32),
                            pos_time=np.array(buf["pos_time"]),
                            r=np.array(buf["r"], dtype=np.float32).reshape(len(buf["r"]), -1, 2))
        tmp.replace(name)
        state["chunks"] += 1
        for k in buf:
            buf[k].clear()

    def load_bulk(*a, **k):
        bulk = _load_bulk(*a, **k)
        fq = bulk.frame_quantities

        def frame_quantities(r, v, diam, plate_z):
            sim = holder["sim"]
            t = float(sim.cycle * sim.T + sim.t_local)
            pz = float(np.asarray(plate_z)[0])
            x, z = np.asarray(r[0])[:, 0], np.asarray(r[0])[:, -1] - pz
            ix = np.clip((x / L * nb).astype(int), 0, nb - 1)
            cnt = np.bincount(ix, minlength=nb)
            hs = np.bincount(ix, z, nb)
            with np.errstate(invalid="ignore", divide="ignore"):
                h = np.where(cnt > 0, hs / cnt, np.nan)
            buf["time"].append(t)
            buf["plate_z"].append(pz)
            buf["h"].append(h)
            buf["count"].append(cnt)
            if state["frames"] % pos_every == 0:
                buf["pos_time"].append(t)
                buf["r"].append(np.stack([x, np.asarray(r[0])[:, -1]], 1).astype(np.float32))
            state["frames"] += 1
            if len(buf["time"]) >= flush:
                write()
            return fq(r, v, diam, plate_z)

        bulk.frame_quantities = frame_quantities
        return bulk

    mod.load_bulk = load_bulk
    try:
        mod.main(rest)
    finally:
        write()
        rec = outdir / "recorder.json"
        prev = json.loads(rec.read_text()) if rec.exists() else {"invocations": []}
        prev["invocations"].append(dict(columns=nb, pos_every=pos_every, flush=flush,
                                        frames_recorded=state["frames"], chunks=state["chunks"]))
        rec.write_text(json.dumps(prev, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])

"""Run grapenuts' copy of the long-contact test (scripts/sequel_long_contact.py
in the grapenuts repository) and record the layer's height field at every
recorded frame (32 per cycle), to OUTDIR/fields.npz, exactly as
field_recorder.py does for sequel's engine.

It takes field_recorder.py's arguments (the referee's long_contact.py
arguments, with --engine naming the grapenuts checkout), so tools/ramp.py can
use it unchanged as its --wrapper.  Three things differ from field_recorder.py:

- the script run is ENGINE/scripts/sequel_long_contact.py, not
  referee/long_contact.py; --engine is removed from its arguments and
  --bulk <sequel>/referee/bulk.py is added;
- the contact settings come from the environment variable GN_CONTACT, which
  must be set (no default, so a run never takes settings silently), e.g.
  GN_CONTACT="--mode tc --stiffness 1e10 --steps-per-contact 20";
  they are appended to the script's arguments and written to counters.json;
- counters.json also records the spring counters the script books in its
  audit rows (none are recomputed here).

The recorder only reads: it wraps the frame_quantities function of the
bulk module the script loads, which receives every recorded frame's
positions, and passes the call through.  Height field, spectrum, kept frames
(SEQUEL_FIELD_FRAMES), resume behaviour and the fields.npz format are
field_recorder.py's (functions imported from it).

usage: gn_field_recorder.py --engine GRAPENUTS --outdir OUT <long_contact args>
"""
import importlib.util
import json
import os
import shlex
import sys
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent
SEQ = TOOLS.parent
BULK = SEQ / "referee" / "bulk.py"
FRAMES_PER_CYCLE = 32


def _field_tools():
    spec = importlib.util.spec_from_file_location("field_recorder", TOOLS / "field_recorder.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m.height_field, m.spectrum


def main(argv):
    contact = os.environ.get("GN_CONTACT")
    if not contact:
        raise SystemExit("GN_CONTACT is not set: give the grapenuts contact settings explicitly")
    i = argv.index("--engine")
    engine = Path(argv[i + 1]).expanduser().resolve()
    argv = argv[:i] + argv[i + 2:]
    outdir = Path(argv[argv.index("--outdir") + 1]).expanduser().resolve()
    argv = argv + ["--bulk", str(BULK)] + shlex.split(contact)
    height_field, spectrum = _field_tools()

    sys.path.insert(0, str(engine))
    from granular import edmd as K
    from granular import sim as simmod
    assert Path(simmod.__file__).resolve().is_relative_to(engine), simmod.__file__

    ff = os.environ.get("SEQUEL_FIELD_FRAMES", "none")
    keep = [] if ff.lower() in ("", "none") else sorted(int(s) for s in ff.split(","))
    made = []
    rec = dict(time=[], frame=[], var=[], spec=[], field_time=[], field=[])
    state = dict(calls=0)
    _init = simmod.Simulation.__init__
    _save = simmod.Simulation.save_checkpoint
    _load = simmod.Simulation.load_checkpoint

    def write():
        if not made or not rec["time"] or not outdir.exists():
            return
        sim = made[-1]
        nb = int(sim.L // (2 if sim.dim == 2 else 2.5))
        tmp = outdir / "fields.tmp.npz"
        np.savez_compressed(
            tmp, time=np.array(rec["time"]), frame=np.array(rec["frame"], dtype=np.int8),
            var=np.array(rec["var"], dtype=np.float32),
            spec=np.array(rec["spec"], dtype=np.float32),
            field_time=np.array(rec["field_time"]),
            field=np.array(rec["field"], dtype=np.float32),
            L=sim.L, dim=sim.dim, nb=nb, T=sim.T, kept_frames=np.array(keep))
        os.replace(tmp, outdir / "fields.npz")

    def init(self, *a, **k):
        _init(self, *a, **k)
        made.append(self)

    def save_checkpoint(self, path):
        _save(self, path)
        write()

    def load_checkpoint(self, path):
        _load(self, path)
        p = outdir / "fields.npz"
        if p.exists():
            d = np.load(p)
            # a checkpoint may be inside a cycle (sequel_long_contact.py --checkpoint-cpu-minutes)
            limit = (self.cycle * self.T + self.t_local) * (1 + 1e-9)
            n = int(np.count_nonzero(d["time"] <= limit))
            g = int(np.count_nonzero(d["field_time"] <= limit))
            rec["time"], rec["frame"] = list(d["time"][:n]), list(d["frame"][:n])
            rec["var"], rec["spec"] = list(d["var"][:n]), list(d["spec"][:n])
            rec["field_time"], rec["field"] = list(d["field_time"][:g]), list(d["field"][:g])

    simmod.Simulation.__init__ = init
    simmod.Simulation.save_checkpoint = save_checkpoint
    simmod.Simulation.load_checkpoint = load_checkpoint

    script = engine / "scripts" / "sequel_long_contact.py"
    spec_ = importlib.util.spec_from_file_location("gn_long_contact", script)
    lc = importlib.util.module_from_spec(spec_)
    spec_.loader.exec_module(lc)
    _load_bulk = lc.load_bulk

    def load_bulk(path):
        bulk = _load_bulk(path)
        fq = bulk.frame_quantities

        def frame_quantities(r, v, diam, plate_z):
            sim = made[-1]
            state["calls"] += 1
            p = r[0]
            h = height_field(p[:, 0], p[:, 1], p[:, 2] - float(plate_z[0]), sim.L, sim.dim)
            nb = h.shape[0]
            frame = int(round(sim.t_local / sim.T * FRAMES_PER_CYCLE)) % FRAMES_PER_CYCLE
            t = sim.cycle * sim.T + sim.t_local
            rec["time"].append(t)
            rec["frame"].append(frame)
            rec["var"].append(float(h.var()))
            rec["spec"].append(spectrum(h, int(sim.L // 8) if sim.dim == 2 else nb // 2))
            if frame in keep:
                rec["field_time"].append(t)
                rec["field"].append(h.astype(np.float32))
            return fq(r, v, diam, plate_z)

        bulk.frame_quantities = frame_quantities
        return bulk

    lc.load_bulk = load_bulk
    try:
        lc.main(argv)
    finally:
        if made:
            sim = made[-1]
            write()
            names = {v: n for n, v in vars(K).items() if n.startswith("C_") and isinstance(v, int)}
            ennames = {v: n for n, v in vars(K).items() if n.startswith("EN_") and isinstance(v, int)}
            out = dict(engine="grapenuts", engine_path=str(engine), contact=contact,
                       cycle=int(sim.cycle), event_time=float(sim.ev_t[sim.tree[1]]),
                       counters={names.get(k, "c%d" % k): int(x) for k, x in enumerate(sim.cnt)},
                       energy_terms={ennames.get(k, "en%d" % k): float(x) for k, x in enumerate(sim.en)},
                       field_recorder=dict(frames_recorded=len(rec["time"]),
                                           fields_kept=len(rec["field_time"]),
                                           recorder_calls=state["calls"], kept_frames=keep))
            if outdir.exists():
                (outdir / "counters.json").write_text(json.dumps(out, indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])

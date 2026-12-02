"""Run a long-contact script unchanged and record every sphere's position and
velocity at every frame it records (32 per drive cycle), to OUTDIR/positions.npz.

Works for both codes, because both scripts hand each frame's positions to the
referee's bulk.frame_quantities:
  - sequel's engine:  referee/long_contact.py   (load_bulk())
  - grapenuts:        scripts/sequel_long_contact.py   (load_bulk(path))
The recorder replaces the script's load_bulk by one that returns the real bulk
module with frame_quantities wrapped: the wrapper copies r, v, the plate height
and diameters, then calls the real function and returns its result.  Nothing
in either code's dynamics is touched.

usage: l0024_record_positions.py --script <path to script> <script arguments>

positions.npz:
  r[F, N, 3], v[F, N, 3]  float32, frame by frame (x along the box, z up;
                          in 2D the y coordinate is constant)
  plate_z[F]              plate height at the frame
  time[F]                 absolute time of the frame, from the script's own
                          quantities.npz (its last F entries; on resume the
                          script records no frame at the restart time)
  diam[F, N]              sphere diameters frame by frame: both codes re-sort
                          the spheres at checkpoints, so the order (and so
                          which diameter goes with which row) changes between
                          frames; a sphere's row is not its identity
On resume, only the frames of this invocation are recorded.
"""
import importlib.util
import json
import os
import sys
from pathlib import Path

import numpy as np


def main(argv):
    i = argv.index("--script")
    script = Path(argv[i + 1]).expanduser().resolve()
    rest = argv[:i] + argv[i + 2:]
    outdir = Path(rest[rest.index("--outdir") + 1]).expanduser().resolve()
    rec = dict(r=[], v=[], plate_z=[], diam=[], calls=0)

    spec = importlib.util.spec_from_file_location("lc_script", script)
    mod = importlib.util.module_from_spec(spec)
    sys.modules["lc_script"] = mod
    spec.loader.exec_module(mod)
    _load_bulk = mod.load_bulk

    def load_bulk(*a, **k):
        bulk = _load_bulk(*a, **k)
        fq = bulk.frame_quantities

        def frame_quantities(r, v, diam, plate_z):
            rec["calls"] += 1
            rec["r"].append(np.asarray(r[0], dtype=np.float32).copy())
            rec["v"].append(np.asarray(v[0], dtype=np.float32).copy())
            rec["plate_z"].append(float(np.asarray(plate_z)[0]))
            rec["diam"].append(np.asarray(diam, dtype=np.float32).copy())
            return fq(r, v, diam, plate_z)

        bulk.frame_quantities = frame_quantities
        return bulk

    mod.load_bulk = load_bulk
    try:
        mod.main(rest)
    finally:
        n = len(rec["r"])
        if n:
            q = np.load(outdir / "quantities.npz")
            t = q["time"][-n:]
            np.savez_compressed(outdir / "positions.npz", r=np.array(rec["r"]),
                                v=np.array(rec["v"]), plate_z=np.array(rec["plate_z"]),
                                time=t, diam=np.array(rec["diam"]))
        (outdir / "recorder.json").write_text(json.dumps(
            dict(script=str(script), frames_recorded=n, recorder_calls=rec["calls"]),
            indent=1) + "\n")


if __name__ == "__main__":
    main(sys.argv[1:])

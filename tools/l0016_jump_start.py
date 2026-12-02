"""Write step 0 of a ramp from another run's final checkpoint, jumped to a new Gamma.

usage: l0016_jump_start.py SOURCE_CHECKPOINT LOOPDIR --gamma G --fstar F

Does for step 0 exactly what tools/ramp.py does between two steps: the
source checkpoint (a whole-cycle boundary, plate at its mean position) is
copied with its recorded Gamma set to G and its cycle counter set to 0, into
LOOPDIR/step-000-gG/checkpoint.npz, with the empty quantities.npz, audit.json
and summary.json that long_contact.py --resume reads.  ramp.py then runs
step 0 from it (its "step 0 written beforehand" path).  The spheres keep
their positions, velocities and spins; only the plate's velocity changes, by
(G - G_source) g / omega.  Nothing in the engine or the referee is changed.

The source must have the same f* as the new run (checked), so the layer's
own pattern, not another frequency's, is carried into the jump (L0016, E0206
restart, decision D0195).
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

SEQ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(SEQ / "referee"))
import bulk  # noqa: E402

ap = argparse.ArgumentParser()
ap.add_argument("source", type=Path)
ap.add_argument("loopdir", type=Path)
ap.add_argument("--gamma", type=float, required=True)
ap.add_argument("--fstar", type=float, required=True)
a = ap.parse_args()

prev = np.load(a.source)
data = {name: prev[name] for name in prev.files}
assert float(data["t_local"]) == 0.0, "source is not at a whole-cycle boundary"
prm = data["params"].copy()
assert prm[3] == a.fstar, f"source f* {prm[3]} differs from {a.fstar}"
g_source = float(prm[2])
prm[2] = a.gamma
data["params"] = prm
source_cycle = int(data["cycle"])
data["cycle"] = np.array(0)

d = a.loopdir.expanduser().resolve() / ("step-000-g%s" % a.gamma)
if (d / "checkpoint.npz").exists():
    print("step 0 already written:", d)     # resumable: ramp.py takes it from here
    sys.exit(0)
d.mkdir(parents=True, exist_ok=True)
np.savez(d / "checkpoint.npz", **data)
np.savez(d / "quantities.npz", time=np.zeros(0), drive_phase=np.zeros(0),
         particle_count=int(prm[0]), **{q: np.zeros(0) for q in bulk.QUANTITIES})
(d / "audit.json").write_text("[]\n")
info = dict(kind="jump", source=str(a.source), source_gamma=g_source,
            source_cycle=source_cycle, gamma=a.gamma, f_star=a.fstar)
(d / "summary.json").write_text(json.dumps(dict(
    wall_seconds=0.0, cpu_seconds=0.0, slow_episodes=[], jump_start=info)) + "\n")
print(d, json.dumps(info))

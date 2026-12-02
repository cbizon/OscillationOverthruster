"""Turn a ride-method checkpoint into one the unmodified engine can load.

Used to continue a ride run with the unmodified engine (the checker's test
of whether ride v2's different state at Gamma 3.5, f* 0.3, depth 10 is a
method artifact or a second physical state of the layer).

The ride engine stores 13 state columns per sphere; the first 8 (position,
velocity, local time, radius) have the same meaning as the unmodified
engine's 8. The extra 5 hold the ride state. The conversion is exact only
when every sphere is free (ride state 0), which this tool checks: a riding
sphere's stored z is not its position. The energy ledger keeps its first 7
entries (same meaning in both engines); entry 7 (capture losses in ride,
unused in the engine) is set to 0. The audit uses per-cycle changes only,
so the totals carried over don't matter.

Usage: python tools/ride_ckpt_to_engine.py <run folder>
Rewrites <run folder>/checkpoint.npz in place, keeping the original as
checkpoint.ride.npz.
"""
import shutil
import sys
from pathlib import Path

import numpy as np


def main(folder):
    folder = Path(folder)
    src = folder / "checkpoint.npz"
    keep = folder / "checkpoint.ride.npz"
    shutil.copy2(src, keep)
    d = dict(np.load(keep))
    S = d["S"]
    if S.shape[1] == 8:
        print("already an engine checkpoint")
        return
    states = S[:-1, 8]
    if np.any(states != 0):
        raise SystemExit(f"{int(np.count_nonzero(states))} spheres are not free; "
                         "conversion would be wrong")
    d["S"] = np.ascontiguousarray(S[:, :8])
    en = np.zeros(8)
    en[:7] = d["en"][:7]
    d["en"] = en
    # counters: the first 14 (C_PP .. C_EGAIN) mean the same in both engines;
    # the unmodified engine has 20 slots (granular/edmd.py NCOUNT), ride
    # versions 19 to 26. Keep the shared 14, zero the rest (counts only; the
    # audit and energy-gain check use per-cycle changes).
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
    from granular import edmd
    cnt = np.zeros(edmd.NCOUNT, dtype=np.int64)
    cnt[:14] = d["cnt"][:14]
    d["cnt"] = cnt
    np.savez(src, **d)
    print(f"converted {src}: cycle {int(d['cycle'])}, {S.shape[0] - 1} spheres, all free")


if __name__ == "__main__":
    main(sys.argv[1])

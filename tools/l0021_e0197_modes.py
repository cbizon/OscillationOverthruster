"""Which wave pattern does each E0197 hold end in?

usage: l0021_e0197_modes.py OUT.json KEY=DIR[@ARTIFACT] [...]   (same arguments
as l0021_e0197_hold.py)

For each run: mean power spectrum (all 32 phases) over the last 100 cycles of
the settling step and over the last 500 cycles of the hold; reports the
strongest mode (number of waves across the 200 D box, mode index k = k waves)
among modes 3 and up, and the share of band power it carries. Spectrum layout
as in settle_ramp: spec[:, k-1] is mode k.
"""
import json
import sys
from pathlib import Path

import numpy as np

FPC = 32
BAND_LO = 3


def strongest(spec):
    P = spec[:, BAND_LO - 1:].mean(axis=0)
    P = P - np.median(P)
    i = int(np.argmax(P))
    return dict(mode=i + BAND_LO, share=round(float(P[i] / P[P > 0].sum()), 3),
                second=int(np.argsort(P)[-2] + BAND_LO))


def main():
    out = {}
    for arg in sys.argv[2:]:
        key, d = arg.split("=", 1)
        d, _, art = d.partition("@")
        dirs = [p for p in sorted(Path(d).glob("step-*-g*")) if p.is_dir()]
        s0 = np.load(dirs[0] / "fields.npz")["spec"].astype(float)
        s1 = np.load(dirs[1] / "fields.npz")["spec"].astype(float)
        n0, n1 = (len(s0) - 1) // FPC, (len(s1) - 1) // FPC
        out[key] = dict(artifact=art or None,
                        start=strongest(s0[1 + (n0 - 100) * FPC: 1 + n0 * FPC]),
                        hold_last500=strongest(s1[1 + (n1 - 500) * FPC: 1 + n1 * FPC]))
        print(key, out[key]["start"], out[key]["hold_last500"])
    Path(sys.argv[1]).write_text(json.dumps(dict(experiment_id="E0197",
                                                 script="tools/l0021_e0197_modes.py",
                                                 runs=out), indent=1) + "\n")


if __name__ == "__main__":
    main()

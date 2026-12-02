"""Does a bulk measure carry a pattern's four-cycle period?  (E0218 check)

usage: l0016_bulk_vs_pattern.py OUT.json PERIOD_JSON_DIR STEPDIR ...

For each continuation step dir (fields.npz with a known short-band period
label from tools/l0014_period.py, in PERIOD_JSON_DIR/<artifact>.json), over
the last W = 8 drive cycles:

  zcm      centre-of-mass height parts from the period tool's own output:
           zcm_f4 / zcm_f2 says whether the bulk flight carries a
           four-cycle part next to its two-cycle part.
  var      the field recorder's per-frame pattern variance (32 frames a
           cycle, kept even when no fields are) cut into cycles V[n, frame];
           its fluctuation V - mean(V) split into the parts repeating every
           cycle, every two and every four cycles (periodic_parts of the
           period tool), as shares.

Written to answer whether the loops of E0206, which kept no fields, can be
labelled from either measure instead.
"""
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).parent))
from l0014_period import periodic_parts  # noqa: E402

W = 8
FPC = 32


def main():
    out, pdir, dirs = sys.argv[1], Path(sys.argv[2]), sys.argv[3:]
    res = {}
    for d in dirs:
        d = Path(d)
        art = d.parts[-4]
        lab = json.load(open(pdir / f"{art}.json"))[d.name]
        f = np.load(d / "fields.npz")
        v = f["var"]
        V = v[-1 - W * FPC:-1].reshape(W, FPC)
        tot, p1, p2, p4 = periodic_parts(V - V.mean())
        res[art] = dict(
            step=d.name,
            short_period=lab["short_period"],
            short_share_f4=lab["short_shares"][2],
            zcm_f2=lab["zcm_f2"],
            zcm_f4=lab["zcm_f4"],
            zcm_f4_over_f2=round(lab["zcm_f4"] / lab["zcm_f2"], 4),
            var_mean=round(float(V.mean()), 4),
            var_fluct_shares_f_f2_f4=[round(float(x / tot), 4) for x in (p1, p2, p4)],
        )
        print(art, res[art], flush=True)
    json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()

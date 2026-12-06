"""Rough price of the grapenuts fast-pass loops (L0029) from measured costs per cycle.

usage: python3 tools/l0029_price.py OUT.json

Cost per cycle (CPU seconds, one core) is known at a few Gamma for three
frequencies (the anchors below, each with its source).  Between anchors it is
interpolated linearly in log(cost) against Gamma.  Each of the ten f* takes
the anchors of the nearest measured f* in log f*.  A loop is the fast pass's
213 holds of 25 cycles (Gamma 1.7 to 7.0 and back by 0.05).  The price is split
into the flat-layer part (holds below Gamma 2.3) and the rest.  One loop runs
on one core, so its CPU hours are also its wall hours.

Where a pilot run (E0273, four cycles from a fresh start) is used, the anchor
is its last cycle's events per sphere times that run's CPU seconds per event
per sphere, not the four-cycle mean (the low-Gamma runs were still rising).
Where a 200-cycle paper-point run (E0272) exists, its mean cost is used.
"""
import json
import math
import sys

# (Gamma, CPU s per cycle, source)
ANCHORS = {
    0.27: [(1.7, 45008.0, "E0273 hatteras-168169: first cycle 45,008 CPU s (15,803 events per sphere); the second not finished after about 41,000 s more when the 1-day limit ended the job"),
           (2.2, 2452.0, "E0273 hatteras-168171: 4 cycles, steady at about 1,800 events per sphere"),
           (3.0, 145.4, "E0272 hatteras-168162: mean of 92 cycles"),
           (4.0, 97.0, "E0273 hatteras-168172: last cycle 255 events per sphere x 0.38 s"),
           (5.5, 225.0, "E0273 hatteras-168173: last cycle 414 events per sphere x 0.54 s"),
           (7.0, 136.0, "E0273 hatteras-168174: last cycle 389 events per sphere x 0.35 s")],
    0.44: [(1.7, 27575.0, "E0273 hatteras-168175: third cycle 14,644 events per sphere x 1.88 s (run mean); rising every cycle (7,200, 9,866, 14,644); the fourth not finished after about 26,600 s when the 1-day limit ended the job"),
           (2.2, 1005.0, "E0273 hatteras-168176: last cycle 781 events per sphere x 1.29 s (falling)"),
           (3.0, 59.4, "E0272 hatteras-168163: mean of 200 cycles"),
           (4.0, 69.7, "E0272 hatteras-168164 (f* 0.38): mean of 192 cycles"),
           (5.0, 500.6, "E0272 hatteras-168165: mean of 26 cycles"),
           (5.79, 136.4, "E0272 hatteras-168166 (f* 0.47): mean of 96 cycles"),
           (7.0, 56.4, "E0273 hatteras-168179: four-cycle mean (last cycle lower)")],
    0.84: [(1.7, 3840.0, "E0273 hatteras-168180: last cycle 2,992 events per sphere x 1.28 s, still rising"),
           (2.2, 77.0, "E0273 hatteras-168181: last cycle 222 events per sphere x 0.35 s"),
           (4.0, 29.0, "E0273 hatteras-168183: four-cycle mean"),
           (6.0, 42.5, "E0272 hatteras-168167: mean of 200 cycles"),
           (7.0, 32.4, "E0272 hatteras-168168 (f* 0.75): mean of 200 cycles")],
}
FSTARS = [0.27, 0.30, 0.33, 0.38, 0.44, 0.50, 0.57, 0.65, 0.74, 0.84]
HOLD = 25
FLAT_BELOW = 2.3


def cost(anchors, g):
    pts = sorted(anchors)
    if g <= pts[0][0]:
        return pts[0][1]
    for (g0, c0, _), (g1, c1, _) in zip(pts, pts[1:]):
        if g0 <= g <= g1:
            w = (g - g0) / (g1 - g0)
            return math.exp((1 - w) * math.log(c0) + w * math.log(c1))
    return pts[-1][1]


def loop_gammas():
    up = [round(1.7 + 0.05 * i, 2) for i in range(107)]          # 1.7 .. 7.0
    return up + up[-2::-1]                                         # back to 1.7: 213 holds


def main():
    gs = loop_gammas()
    assert len(gs) == 213
    rows = []
    for f in FSTARS:
        near = min(ANCHORS, key=lambda m: abs(math.log(m) - math.log(f)))
        flat = sum(HOLD * cost(ANCHORS[near], g) for g in gs if g < FLAT_BELOW - 1e-9) / 3600
        rest = sum(HOLD * cost(ANCHORS[near], g) for g in gs if g >= FLAT_BELOW - 1e-9) / 3600
        rows.append(dict(f_star=f, anchors_from=near, flat_layer_cpu_hours=round(flat), rest_cpu_hours=round(rest),
                         total_cpu_hours=round(flat + rest), wall_days_one_core=round((flat + rest) / 24, 1),
                         rest_wall_days=round(rest / 24, 1)))
    out = dict(
        what="Rough price of one grapenuts fast-pass loop per f* (213 holds of 25 cycles, Gamma 1.7 to 7.0 "
             "and back by 0.05), split at Gamma %.1f into the flat-layer holds and the rest" % FLAT_BELOW,
        method=__doc__.strip(),
        anchors={str(k): [dict(gamma=g, cpu_seconds_per_cycle=c, source=s) for g, c, s in v]
                 for k, v in ANCHORS.items()},
        loops=rows,
        ten_loops=dict(flat_layer_cpu_hours=sum(r["flat_layer_cpu_hours"] for r in rows),
                       rest_cpu_hours=sum(r["rest_cpu_hours"] for r in rows),
                       total_cpu_hours=sum(r["total_cpu_hours"] for r in rows)),
    )
    with open(sys.argv[1], "w") as fh:
        json.dump(out, fh, indent=1)
    for r in rows:
        print(r)
    print(out["ten_loops"])


if __name__ == "__main__":
    main()

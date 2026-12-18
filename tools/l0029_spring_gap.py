"""Do springs made or collisions follow the cost where the way down departs from the way up?  (L0029, E0294)

usage: python3 tools/l0029_spring_gap.py UP_DOWN.json OUT.json

Reads the output of tools/l0029_up_down.py.  For every loop that has turned
(f* 0.84, 0.74) and every Gamma step from 4.4 to 5.5 run both ways, it lists
the down/up ratios of the balanced cost, the springs made per cycle and the
parity-balanced collisions per sphere, and the gap springs - collisions.  It
then gives, for three stretches of Gamma (5.05-5.5, 4.7-5.0, 4.4-4.65), the
smallest and largest |gap| over both loops, so a statement like "springs and
collisions change together from 5.0 to 4.7" can be checked against a number.
A running step is included with its newest-save ratios (marked running).
"""
import json
import sys

src, out = sys.argv[1], sys.argv[2]
d = json.load(open(src))
STRETCHES = [(5.05, 5.5), (4.7, 5.0), (4.4, 4.65)]
rows = []
for lp in d["loops"]:
    for p in lp["pairs"]:
        g = p["gamma"]
        if not 4.4 - 1e-9 <= g <= 5.5 + 1e-9:
            continue
        sp, ev = p.get("down_over_up_springs"), p.get("down_over_up_events_balanced")
        if sp is None or ev is None:
            continue
        rows.append({
            "f_star": lp["f_star"], "gamma": g,
            "down_outcome": p["down"]["outcome"],
            "cost": p["down_over_up_balanced"], "springs": sp, "collisions": ev,
            "springs_minus_collisions": round(sp - ev, 2),
        })
summ = []
for lo, hi in STRETCHES:
    sel = [r for r in rows if lo - 1e-9 <= r["gamma"] <= hi + 1e-9]
    if not sel:
        continue
    gaps = [abs(r["springs_minus_collisions"]) for r in sel]
    summ.append({"gamma_from": lo, "gamma_to": hi, "steps": len(sel),
                 "abs_gap_min": round(min(gaps), 2), "abs_gap_max": round(max(gaps), 2),
                 "cost_min": min(r["cost"] for r in sel), "cost_max": max(r["cost"] for r in sel)})
for r in rows:
    print(r["f_star"], r["gamma"], r["down_outcome"], "cost", r["cost"], "springs", r["springs"],
          "coll", r["collisions"], "gap", r["springs_minus_collisions"])
for s in summ:
    print(s)
json.dump({"source": src, "method": __doc__, "rows": rows, "stretches": summ}, open(out, "w"), indent=1)
print("wrote", out)

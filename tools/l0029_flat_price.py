"""Price of the rest of one loop's way down to Gamma 1.7 and back up to 2.3,
from the measured cost per cycle of its latest steps.

usage: python3 tools/l0029_flat_price.py PROGRESS.json F_STAR OUT.json [R ...]

Extra R values on the command line are priced as further scenarios (ratio_R).

PROGRESS.json is a `tools/l0029_mirror_report.py loops` report.  Takes the
loop's down steps (finished, and the running one) with their CPU s per cycle.
The running step's cost is its CPU at the newest save over its finished
cycles (a little high, since the save falls partway into a cycle).

Each further 0.05 step down is priced as the step before times a ratio r, for
three r: the last measured step-to-step ratio, the mean of the last two, and a
slowing case r = 1.5.  25 cycles a step, one core, so CPU hours = wall hours.
The way back up from 1.75 to 2.3 is not measured; it is priced as the same
cost per cycle as the way down at the same Gamma (an assumption: on the
patterned steps the two ways differed by up to about 2x either way).
"""
import json
import sys

src, fstar, out = sys.argv[1], float(sys.argv[2]), sys.argv[3]
p = json.load(open(src))
row = [x for x in p["rows"] if x["f_star"] == fstar][0]
cols = row["cost_vs_miss_columns"]
gi, di, ci, si = (cols.index(k) for k in ("gamma", "direction", "cycles", "cpu_s_per_cycle"))
down = [c for c in row["cost_vs_miss"] if c[di] == "down" and c[gi] <= 2.3 + 1e-9]
down.sort(key=lambda c: -c[gi])
measured = [[c[gi], c[ci], c[si]] for c in down]
last_g, last_cyc, last_cost = measured[-1]
prev_cost, prev2_cost = measured[-2][2], measured[-3][2]
r_last = last_cost / prev_cost
r_mean2 = (last_cost / prev_cost + prev_cost / prev2_cost) / 2
CYC = 25
rest_of_running = (CYC - last_cyc) * last_cost / 3600
gammas_down = [round(last_g - 0.05 * k, 2) for k in range(1, 100) if last_g - 0.05 * k > 1.7 - 1e-9]
cost_at = {g: s for g, _, s in measured}
scen = {}
extra = [(f"ratio_{a}", float(a)) for a in sys.argv[4:]]
for name, r in [("last_ratio", r_last), ("mean_last_two_ratios", r_mean2), ("slowing_1.5", 1.5)] + extra:
    c, steps = last_cost, []
    for g in gammas_down:
        c *= r
        steps.append([g, round(c), round(CYC * c / 3600, 1)])
    up_cost = dict(cost_at)
    up_cost.update({g: s for g, s, _ in steps})
    gammas_up = [round(1.75 + 0.05 * k, 2) for k in range(0, 12) if 1.75 + 0.05 * k < 2.3 + 1e-9]
    up_h = sum(CYC * up_cost[g] / 3600 for g in gammas_up)
    down_h = rest_of_running + sum(s[2] for s in steps)
    scen[name] = {
        "ratio_per_step": round(r, 3),
        "steps_down": steps,
        "down_to_1.7_hours": round(down_h, 1),
        "down_to_1.7_days": round(down_h / 24, 1),
        "up_1.75_to_2.3_hours_assumed_same_as_down": round(up_h, 1),
        "total_days": round((down_h + up_h) / 24, 1),
    }
res = {
    "what": f"Price of f* {fstar}'s way down to Gamma 1.7 and back up to 2.3 from its measured cost per cycle",
    "source": src,
    "method": __doc__,
    "measured_down_steps_columns": ["gamma", "cycles", "cpu_s_per_cycle"],
    "measured_down_steps": measured,
    "running_step_rest_hours": round(rest_of_running, 1),
    "scenarios": scen,
}
json.dump(res, open(out, "w"), indent=1)
for k, v in scen.items():
    print(k, v["ratio_per_step"], v["down_to_1.7_days"], v["total_days"], [s[2] for s in v["steps_down"]])
print("wrote", out)

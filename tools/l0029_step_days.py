"""Days one 25-cycle Gamma step takes on one core at each loop's present cost (L0029, E0294).

usage: python3 tools/l0029_step_days.py HOLD_TREND.json CLIMB_PRICE.json OUT.json

For each loop: the Gamma of its running step, its parity-balanced CPU seconds
per cycle (from tools/l0029_hold_trend.py; read at the newest save, so a
little high, and also at the previous finished step's CPU rate where given),
the days a whole 25-cycle step takes at that cost on one core, and the days
left in the running step.  If the running step has fewer than 2 cycles the
last finished step's cost is used.  The climb price's longest-loop days to
Gamma 7.0 per scenario are copied alongside (tools/l0029_climb_price.py).
"""
import json, sys

hold, climb, out = sys.argv[1:4]
h = json.load(open(hold)); c = json.load(open(climb))
rows = []
for L in h["loops"]:
    hs = L["holds"]
    run = hs[-1] if hs[-1]["outcome"] == "running" else None
    use = run if run and run["cycles"] >= 2 else [x for x in hs if x["outcome"] == "completed"][-1]
    s = use["cpu_s_per_cycle_balanced"]
    sp = use.get("cpu_s_per_cycle_balanced_prev_rate")
    r = {"f_star": L["f_star"], "running_gamma": run["gamma"] if run else None,
         "running_cycles": run["cycles"] if run else None,
         "cost_from_step_gamma": use["gamma"], "cost_from": use["outcome"],
         "cpu_s_per_cycle": s, "hours_per_cycle": round(s / 3600, 1),
         "days_per_25_cycle_step": round(25 * s / 86400, 1)}
    if sp:
        r["cpu_s_per_cycle_prev_rate"] = sp
        r["days_per_25_cycle_step_prev_rate"] = round(25 * sp / 86400, 1)
    if run:
        r["days_left_in_running_step"] = round(max(0, 25 - run["cycles"]) * s / 86400, 1)
    rows.append(r)
json.dump({"method": __doc__, "sources": [hold, climb], "rows": rows,
           "climb_longest_loop_days_to_gamma_7": c["longest_loop_days"],
           "climb_longest_loop_days_to_gamma_7_prev_rate": c["longest_loop_days_prev_rate"],
           "climb_total_cpu_hours": c["total_cpu_hours_rest_of_climb"],
           "climb_total_cpu_hours_prev_rate": c["total_cpu_hours_rest_of_climb_prev_rate"]},
          open(out, "w"), indent=1)
for r in rows: print(r)

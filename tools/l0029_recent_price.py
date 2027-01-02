"""Price a running Gamma step's remaining cycles from its newest cycles, not its step mean.

usage: python3 tools/l0029_recent_price.py CYCLE_BOUNDS.json OUT.json OLD_SNAP.json NEW_SNAP.json [F_STAR ...]

Why: a step's mean CPU per cycle (cycle bounds) includes its cheap first
cycles; in the loops climbing through Gamma 4.6 the costly cycles are still
getting dearer, so the mean understates what the rest of the step costs.

Two readings per loop (default f* 0.27 0.30 0.33 0.38 0.50 0.57):

1. newest_pair: the spring kicks of the newest finished costly + cheap cycle
   pair (audit kick counts, exact) times the running step's CPU microseconds
   per kick (both bounds from tools/l0029_cycle_bounds.py), halved: CPU s per
   cycle of the newest pair.  Assumes a kick costs the same in the newest
   cycles as the step average (costly cycles dominate both).
2. snapshot_diff: CPU and finished cycles at two mirror snapshots
   (tools/l0029_save_snapshot.py).  Each save covers the finished cycles plus
   part (0 <= x < 1) of the next, so the work between the two saves is
   between dn - 1 and dn + 1 cycles: CPU s per cycle in
   [dCPU / (dn + 1), dCPU / (dn - 1)] (upper bound only if dn >= 2).
   Alternating loops: an odd dn mixes one extra costly or cheap cycle.

Days per 25-cycle step and days left in the running step (25 - n cycles, less
nothing for the part of the next cycle already done, so a little high) use
reading 1.  One core, CPU s = wall s.
"""
import json
import sys

cb_path, out, old_snap, new_snap = sys.argv[1:5]
wanted = [float(x) for x in sys.argv[5:]] or [0.27, 0.30, 0.33, 0.38, 0.50, 0.57]
cb = {r["f_star"]: r for r in json.load(open(cb_path))["rows"]}
old = {r["f_star"]: r for r in json.load(open(old_snap))["rows"]}
new = {r["f_star"]: r for r in json.load(open(new_snap))["rows"]}

rows = []
for f in wanted:
    r = cb[f]
    k = r["kicks_by_cycle_G"]
    n = r["cycles_finished"]
    lo_us, hi_us = r["cpu_us_per_kick_bounds"]
    row = {"f_star": f, "running_step": r["running_step"], "cycles_finished": n,
           "step_mean_cpu_s_per_cycle_bounds": [r["cpu_s_per_cycle_lower_cpu_over_n_plus_1"],
                                                r["cpu_s_per_cycle_upper_cpu_over_n"]]}
    if n >= 2:
        pair_kicks_G = k[-1] + k[-2]
        c = [round(pair_kicks_G * 1e9 * us * 1e-6 / 2, 1) for us in (lo_us, hi_us)]
        row["newest_pair_cycles"] = [n - 1, n]
        row["newest_pair_kicks_G"] = round(pair_kicks_G, 3)
        row["newest_pair_cpu_s_per_cycle_bounds"] = c
        row["days_per_25_cycle_step_newest_pair"] = [round(25 * x / 86400, 1) for x in c]
        row["days_left_in_step_newest_pair"] = [round((25 - n) * x / 86400, 1) for x in c]
    o, w = old.get(f), new.get(f)
    if o and w and o["step"] == w["step"]:
        dcpu = w["cpu_seconds"] - o["cpu_seconds"]
        dn = w["cycles_completed"] - o["cycles_completed"]
        d = {"from": [o["cycles_completed"], o["cpu_seconds"], o["summary_mtime_utc"]],
             "to": [w["cycles_completed"], w["cpu_seconds"], w["summary_mtime_utc"]],
             "d_cpu_s": round(dcpu, 1), "d_cycles": dn,
             "cpu_s_per_cycle_lower": round(dcpu / (dn + 1), 1)}
        if dn >= 2:
            d["cpu_s_per_cycle_upper"] = round(dcpu / (dn - 1), 1)
        row["snapshot_diff"] = d
    rows.append(row)
    print(json.dumps(row))

json.dump({"method": __doc__, "sources": [cb_path, old_snap, new_snap], "rows": rows},
          open(out, "w"), indent=1)
print("wrote", out)

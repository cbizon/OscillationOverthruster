"""Bounds on a running Gamma step's CPU per cycle when the newest save falls inside a cycle.

usage: python3 tools/l0029_cycle_bounds.py OUT.json JOB_DIR PREV_STEP RUNNING_STEP [JOB_DIR PREV_STEP RUNNING_STEP ...]

JOB_DIR is a mirror folder (e.g. .../mirror/E0294/hatteras-190612); PREV_STEP a
finished step folder under out/loop, RUNNING_STEP the running one.

The engine saves at every cycle end and also inside a cycle (first recorded
frame after 20 CPU minutes), so summary.json's cpu_seconds covers the n finished
cycles plus an unknown fraction x (0 <= x < 1) of cycle n+1.  This gives:

- per-cycle CPU bounds: cpu/(n+1) < mean finished-cycle CPU <= cpu/n;
- CPU per spring kick (audit kick_forces) bounds: cpu/(K_n + K_next) to cpu/K_n,
  where K_n is the kicks in the finished cycles and K_next the kicks of the
  next cycle, taken as the last finished cycle of the same parity (the loops
  in the patterned range alternate costly and cheap cycles), an assumption;
- the previous (finished) step's CPU per kick, and whether it lies inside the
  bounds (if it does, the data are consistent with an unchanged CPU per kick);
- at the previous step's CPU per kick: the finished cycles' CPU, their mean,
  the newest cycle's CPU, and the fraction x of the next cycle the remainder
  amounts to;
- work ratios (kicks, events per sphere) of the running step's finished cycles
  over the previous step: against its whole-step mean, and cycle by cycle
  against the same cycles (1..n) of the previous step.
"""
import glob
import json
import sys


def load(job, step):
    d = glob.glob(f"{job}/out/loop/{step}")[0]
    return json.load(open(d + "/summary.json")), json.load(open(d + "/audit.json"))


out = sys.argv[1]
args = sys.argv[2:]
rows = []
for i in range(0, len(args), 3):
    job, prev, run = args[i:i + 3]
    ps, pa = load(job, prev)
    rs, ra = load(job, run)
    n = rs["cycles_completed"]
    cpu = rs["cpu_seconds"]
    pk = [c["kick_forces"] for c in pa]
    pe = [c["events_per_particle"] for c in pa]
    rk = [c["kick_forces"] for c in ra][:n]
    re_ = [c["events_per_particle"] for c in ra][:n]
    prev_rate = ps["cpu_seconds"] / sum(pk)
    k_next = rk[-2] if n >= 2 else rk[-1]
    hi = cpu / sum(rk)
    lo = cpu / (sum(rk) + k_next)
    fin = prev_rate * sum(rk)
    rows.append({
        "job": job.rstrip("/").split("/")[-1], "f_star": rs["f_star"],
        "prev_step": prev, "prev_cycles": ps["cycles_completed"],
        "prev_cpu_s_per_cycle": round(ps["cpu_seconds"] / ps["cycles_completed"], 1),
        "prev_cpu_us_per_kick": round(prev_rate * 1e6, 3),
        "running_step": run, "cycles_finished": n, "cpu_s_at_newest_save": round(cpu, 1),
        "wall_s_at_newest_save": round(rs["wall_seconds"], 1),
        "cpu_s_per_cycle_upper_cpu_over_n": round(cpu / n, 1),
        "cpu_s_per_cycle_lower_cpu_over_n_plus_1": round(cpu / (n + 1), 1),
        "cpu_us_per_kick_bounds": [round(lo * 1e6, 3), round(hi * 1e6, 3)],
        "next_cycle_kicks_assumed": k_next,
        "prev_rate_inside_bounds": lo <= prev_rate <= hi,
        "at_prev_rate": {
            "finished_cycles_cpu_s": round(fin, 1),
            "mean_cpu_s_per_finished_cycle": round(fin / n, 1),
            "newest_cycle_cpu_s": round(prev_rate * rk[-1], 1),
            "remainder_cpu_s": round(cpu - fin, 1),
            "remainder_as_fraction_of_next_cycle": round((cpu - fin) / (prev_rate * k_next), 2),
        },
        "kicks_by_cycle_G": [round(k / 1e9, 3) for k in rk],
        "prev_kicks_by_cycle_G": [round(k / 1e9, 3) for k in pk],
        "events_per_sphere_by_cycle": [round(e, 1) for e in re_],
        "ratio_kicks_vs_prev_step_mean": round((sum(rk) / n) / (sum(pk) / len(pk)), 3),
        "ratio_events_vs_prev_step_mean": round((sum(re_) / n) / (sum(pe) / len(pe)), 3),
        "ratio_kicks_vs_prev_same_cycles": round(sum(rk) / sum(pk[:n]), 3),
        "ratio_events_vs_prev_same_cycles": round(sum(re_) / sum(pe[:n]), 3),
        "ratio_cpu_per_cycle_bounds_vs_prev": [round(cpu / (n + 1) / (ps["cpu_seconds"] / ps["cycles_completed"]), 3),
                                               round(cpu / n / (ps["cpu_seconds"] / ps["cycles_completed"]), 3)],
    })
json.dump({"method": __doc__, "rows": rows}, open(out, "w"), indent=1)
for r in rows:
    print(json.dumps(r))

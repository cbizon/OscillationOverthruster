"""Rough CPU left in a step with alternating expensive and cheap cycles.

usage: uv run python tools/l0015_cycles_left.py OUT RUNNING_CYCLE.json LABEL=CYCLES_REQUESTED[:JOB_H_LEFT] ...

JOB_H_LEFT is the CPU-hours the job now running has left before its 7-day limit (default
168, a job just started on one core); it is used to count the 7-day jobs needed after it.

Reads a tools/l0015_running_cycle.py output. For each labelled row: the step's pace is
(sum of finished cycles + the running cycle so far) collisions per sphere over step CPU
(only valid where the step's CPU is its own, i.e. it did not resume a restarted cycle with
an offset). Expensive parity is that of the largest finished cycle. Two estimates of what
is left: 'flat' (every expensive cycle left as the last finished expensive one, every cheap
one as the last cheap one) and 'linear' (expensive cycles go on growing by the mean step
between consecutive finished expensive ones, never below flat). The running cycle counts
as expensive or cheap by its parity and is credited with what it has done so far.
A third estimate, 'running ends now', applies only when the running cycle has expensive
parity and is already above the last finished expensive one: it ends where it is, and every
later expensive cycle costs what it has cost so far (cheap ones as the last cheap one).
For each estimate, jobs_after_current = ceil((cpu_h_left - JOB_H_LEFT) / 168), at least 0.
CPU follows collisions is an assumption, not a measurement.
"""
import json
import math
import sys
from datetime import datetime, timezone


def main(out, src, specs):
    d = json.load(open(src))
    rows = {r["label"]: r for r in d["rows"]}
    res = []
    for spec in specs:
        label, req = spec.split("=")
        req, _, jl = req.partition(":")
        req = int(req)
        job_left = float(jl) if jl else 168.0
        r = rows[label]
        fin = [c["events_per_particle"] for c in r["per_finished_cycle"]]
        run = r["running_cycle_events_per_particle_so_far"]
        pace = (sum(fin) + run) / r["step_cpu_h"]
        big = max(range(len(fin)), key=lambda i: fin[i]) % 2
        exp = [fin[i] for i in range(len(fin)) if i % 2 == big]
        chp = [fin[i] for i in range(len(fin)) if i % 2 != big]
        grow = (exp[-1] - exp[0]) / (len(exp) - 1) if len(exp) > 1 else 0.0
        idx = list(range(len(fin), req))  # 0-based indices still to do, running first
        flat = lin = 0.0
        run_exp = len(fin) % 2 == big
        now_ok = run_exp and run > exp[-1]
        now = 0.0
        k = 0
        for i in idx:
            if i % 2 == big:
                k += 1
                f, l = exp[-1], max(exp[-1], exp[-1] + grow * k)
            else:
                f = l = chp[-1]
            n = (run if i % 2 == big else chp[-1])
            if i == len(fin):
                f, l = max(f - run, 0.0), max(l - run, 0.0)
                n = 0.0
            flat += f
            lin += l
            now += n
        res.append({
            "label": label, "cycles_requested": req, "cycles_finished": len(fin),
            "running_so_far": run, "step_cpu_h": r["step_cpu_h"],
            "pace_collisions_per_sphere_per_cpu_h": round(pace, 1),
            "expensive_finished": exp, "cheap_finished": chp,
            "mean_growth_per_expensive_cycle": round(grow, 1),
            "expensive_left_incl_running": sum(1 for i in idx if i % 2 == big),
            "cheap_left_incl_running": sum(1 for i in idx if i % 2 != big),
            "cpu_h_left_flat": round(flat / pace, 1),
            "cpu_h_left_linear": round(lin / pace, 1),
            "weeks_left_flat": round(flat / pace / 168, 2),
            "weeks_left_linear": round(lin / pace / 168, 2),
            "current_job_cpu_h_left": job_left,
            "jobs_after_current_flat": max(0, math.ceil((flat / pace - job_left) / 168)),
            "jobs_after_current_linear": max(0, math.ceil((lin / pace - job_left) / 168)),
        })
        if now_ok:
            res[-1].update({
                "cpu_h_left_running_ends_now": round(now / pace, 1),
                "weeks_left_running_ends_now": round(now / pace / 168, 2),
                "jobs_after_current_running_ends_now": max(0, math.ceil((now / pace - job_left) / 168)),
            })
        print(label, res[-1]["cpu_h_left_flat"], res[-1]["cpu_h_left_linear"],
              res[-1].get("cpu_h_left_running_ends_now"))
    json.dump({"what": "rough CPU left in alternating-cycle steps (assumes CPU follows collisions)",
               "made_by": "tools/l0015_cycles_left.py", "source": src,
               "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"), "rows": res},
              open(out, "w"), indent=1)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])

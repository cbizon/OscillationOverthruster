"""CPU hours this line's Hatteras jobs spent inside a time window (default: the
last 7 days), not the CPU of jobs that ended in it.

usage: python3 tools/l0029_cpu_window.py OUT.json NOW_UTC DAYS [RUNNING_JOB:ELAPSED:CPUS ...]

Ended jobs come from their records (evidence/E0274/*.json, evidence/E0294/*.json):
start = ended_at - elapsed, and their cpu_hours are spread evenly over
[start, ended_at]; the part inside [NOW - DAYS, NOW] counts.  Running jobs are
given on the command line as job id, Slurm elapsed time (as `program jobs`
prints it, e.g. 1-00:41:50) and cores; they count elapsed-inside-window x cores
(the loops are single-core and CPU-bound, so CPU = wall time).
"""
import datetime as dt
import glob
import json
import sys


def parse_elapsed(s):
    days = 0
    if "-" in s:
        d, s = s.split("-", 1)
        days = int(d)
    h, m, sec = (int(x) for x in s.split(":"))
    return dt.timedelta(days=days, hours=h, minutes=m, seconds=sec)


def ts(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


out, now_s, days = sys.argv[1], sys.argv[2], float(sys.argv[3])
now = ts(now_s)
w0 = now - dt.timedelta(days=days)
rows, total = [], 0.0
for f in sorted(glob.glob("evidence/E0274/hatteras-*.json") + glob.glob("evidence/E0294/hatteras-*.json")):
    r = json.load(open(f))
    if not r.get("ended_at") or not r.get("elapsed"):
        continue
    end = ts(r["ended_at"])
    el = parse_elapsed(r["elapsed"])
    start = end - el
    ov = (min(end, now) - max(start, w0)).total_seconds()
    frac = max(0.0, ov) / el.total_seconds() if el.total_seconds() else 0.0
    cpu = r["cpu_hours"] * frac
    total += cpu
    rows.append([r["experiment_id"], r["job_id"], "ended", round(r["cpu_hours"], 3), round(cpu, 2)])
for a in sys.argv[4:]:
    job, el_s, cpus = a.split(":", 2)[0], a.split(":", 1)[1].rsplit(":", 1)[0], int(a.rsplit(":", 1)[1])
    el = parse_elapsed(el_s)
    start = now - el
    ov = (now - max(start, w0)).total_seconds()
    cpu = max(0.0, ov) / 3600 * cpus
    total += cpu
    rows.append(["E0294", job, "running", round(el.total_seconds() / 3600 * cpus, 2), round(cpu, 2)])
res = {
    "what": "CPU hours of this line's Hatteras jobs spent inside the window, ended jobs spread evenly over their run time",
    "window_utc": [w0.strftime("%Y-%m-%dT%H:%M:%SZ"), now_s],
    "budget_cpu_hours_per_week": 10000,
    "cpu_hours_in_window": round(total, 1),
    "fraction_of_week_budget": round(total / 10000, 4),
    "columns": ["experiment", "job", "state", "job_cpu_hours_total", "cpu_hours_in_window"],
    "rows": rows,
}
json.dump(res, open(out, "w"), indent=1)
print(res["window_utc"], res["cpu_hours_in_window"], res["fraction_of_week_budget"])

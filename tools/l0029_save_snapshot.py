"""Snapshot the newest step summary of each E0294 loop in the mirror (cycles, CPU s, file time, engine commit).

Two snapshots taken some minutes apart show a save inside a cycle as CPU rising with
cycles_completed unchanged (summary.json is rewritten only at a save).
usage: python3 tools/l0029_save_snapshot.py OUT.json [MIRROR_DIR]
"""
import json, os, sys, glob, datetime
out = sys.argv[1]
mirror = sys.argv[2] if len(sys.argv) > 2 else os.path.expanduser("~/Projects/experiments/sequel-data/mirror/E0294")
rows = []
for job in sorted(glob.glob(mirror + "/hatteras-*")):
    steps = sorted(glob.glob(job + "/out/loop/step-*/summary.json"))
    if not steps:
        continue
    p = steps[-1]
    s = json.load(open(p))
    if "cycles_completed" not in s:
        # a step that has just started: ramp.py writes a stub summary (no cycles yet)
        prev = json.load(open(steps[-2]))
        s = {"f_star": prev["f_star"], "gamma": s["ramp"]["gamma"], "outcome": "just started",
             "cycles_completed": 0, "cpu_seconds": s.get("cpu_seconds", 0.0), "engine": prev["engine"],
             "worst_referee_residual": 0.0, "energy_gains": 0}
    rows.append({"job": "E0294/" + os.path.basename(job), "f_star": s["f_star"], "gamma": s["gamma"],
                 "step": os.path.basename(os.path.dirname(p)), "outcome": s["outcome"],
                 "cycles_completed": s["cycles_completed"], "cpu_seconds": round(s["cpu_seconds"], 1),
                 "engine_commit": s["engine"]["commit"][:7],
                 "summary_mtime_utc": datetime.datetime.fromtimestamp(os.path.getmtime(p), datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
                 "worst_referee_residual": round(s["worst_referee_residual"], 4), "energy_gains": s["energy_gains"]})
rows.sort(key=lambda r: r["f_star"])
taken = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
json.dump({"taken_utc": taken, "mirror": mirror, "rows": rows}, open(out, "w"), indent=1)
for r in rows:
    print(r["f_star"], r["step"], r["outcome"], r["cycles_completed"], r["cpu_seconds"], r["summary_mtime_utc"], r["engine_commit"], r["worst_referee_residual"])

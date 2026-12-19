"""Bounds on the CPU of single cycles of a running Gamma step, from daily save snapshots.  (L0029, E0294)

Step summaries give only the step's total CPU, and a save can sit inside a
cycle.  For cycle k of one step in one job:
  lower bound = CPU between two saves that both have k-1 cycles completed
                (both inside cycle k);
  upper bound = CPU between a save with <= k-2 completed (before cycle k
                began) and a later save with >= k completed (after it ended);
                it may include other cycles, so it is only an upper bound.
Only saves of the same job and step are paired.

usage: python3 tools/l0029_cycle_share.py F_STAR OUT.json SNAPSHOT.json [SNAPSHOT.json ...]
"""
import json, sys

f, out, snaps = float(sys.argv[1]), sys.argv[2], sys.argv[3:]
saves = {}
for s in snaps:
    for r in json.load(open(s))["rows"]:
        if r["f_star"] == f:
            key = (r["job"], r["step"], r["cycles_completed"], r["cpu_seconds"])
            saves[key] = {"job": r["job"], "step": r["step"], "cycles": r["cycles_completed"],
                          "cpu_s": r["cpu_seconds"], "file_time": r["summary_mtime_utc"], "snapshot": s}
saves = sorted(saves.values(), key=lambda x: (x["job"], x["step"], x["cpu_s"]))
res = {"f_star": f, "snapshots": snaps, "saves": saves, "cycles": []}
groups = {}
for s in saves:
    groups.setdefault((s["job"], s["step"]), []).append(s)
for (job, step), ss in groups.items():
    hi_c = max(s["cycles"] for s in ss)
    for k in range(min(s["cycles"] for s in ss) + 1, hi_c + 2):
        inside = [s for s in ss if s["cycles"] == k - 1]
        lo = max(inside, key=lambda s: s["cpu_s"])["cpu_s"] - min(inside, key=lambda s: s["cpu_s"])["cpu_s"] if len(inside) > 1 else None
        before = [s for s in ss if s["cycles"] <= k - 2]
        after = [s for s in ss if s["cycles"] >= k]
        up = (min(after, key=lambda s: s["cpu_s"])["cpu_s"] - max(before, key=lambda s: s["cpu_s"])["cpu_s"]) if before and after else None
        res["cycles"].append({"job": job, "step": step, "cycle": k,
                              "cpu_h_at_least": round(lo / 3600, 2) if lo is not None else None,
                              "cpu_h_at_most": round(up / 3600, 2) if up is not None else None,
                              "finished": bool(after)})
json.dump(res, open(out, "w"), indent=1)
for c in res["cycles"]:
    print(c)

"""Long second cycle watch (L0015): for each given step summary.json in the job
mirror, report CPU hours and drive phase AS OF THE FILE'S LAST WRITE, the
write time, hours since the write at the snapshot, and the slow stretches
(simulated time advancing below 1e-6 of a drive period per 100 events per
particle). The runner rewrites a step summary at every cycle end and, inside
a slow stretch, every few minutes; so a stretch counts as open only if the
file was written within the last 15 minutes.

Pace: with PREV=<an earlier snapshot of this tool>, each job also gets the
change in drive phase and in CPU hours since that snapshot (both as of the
files' writes) and the pace, fraction of a cycle per CPU hour, beside the
pace averaged over the cycle so far (phase / CPU hours of the cycle, taking the
cycle's start at the first cycle's end, cpu_hours_cycle1).

usage: python3 tools/l0015_slow_cycle.py OUT.json NOTE [PREV=prev.json] LABEL=SUMMARY_PATH...
"""
import hashlib
import json
import os
import sys
import time

RECENT_S = 15 * 60


def main():
    out, note, items = sys.argv[1], sys.argv[2], sys.argv[3:]
    prev = {}
    if items and items[0].startswith("PREV="):
        prev = json.load(open(items.pop(0)[5:]))["jobs"]
    now = time.time()
    res = {"at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime(now)), "what": note,
           "rule": "CPU hours and phase are as of summary_mtime_utc; a slow stretch is open only if the file is under 15 minutes old",
           "jobs": {}}
    for it in items:
        label, path = it.split("=", 1)
        j = json.load(open(path))
        mt = os.path.getmtime(path)
        eps = j.get("slow_episodes") or []
        last = eps[-1] if eps else None
        cpu_s = j.get("cpu_seconds", 0.0)
        slow_cpu = sum(e.get("cpu_seconds", 0.0) for e in eps)
        res["jobs"][label] = {
            "f_star": j.get("f_star"), "gamma": j.get("gamma"),
            "outcome": j.get("outcome"), "cycles_completed": j.get("cycles_completed"),
            "summary_file": {"path": path, "bytes": os.path.getsize(path),
                             "sha256": hashlib.sha256(open(path, "rb").read()).hexdigest()},
            "summary_mtime_utc": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(mt)),
            "hours_since_write": round((now - mt) / 3600, 1),
            "cpu_hours_at_write": round(cpu_s / 3600, 2),
            "slow_count": len(eps),
            "slow_cpu_seconds_total": round(slow_cpu, 1),
            "slow_cpu_seconds_max": round(max((e.get("cpu_seconds", 0.0) for e in eps), default=0.0), 1),
            "slow_share_of_step_cpu": round(slow_cpu / cpu_s, 5) if cpu_s else None,
            "last_reached_phase_at_write": (last.get("reached_phase") if last else None),
            "last_episode_open": bool(last and "end_phase" not in last and now - mt < RECENT_S),
            "energy_gains": j.get("energy_gains"),
            "audit_failures": len(j.get("audit_failures") or []),
        }
    for label, v in res["jobs"].items():
        pv = prev.get(label)
        ph, cpu = v["last_reached_phase_at_write"], v["cpu_hours_at_write"]
        if pv and ph is not None and pv.get("last_reached_phase_at_write") is not None \
                and pv.get("cycles_completed") == v["cycles_completed"]:
            dph = ph - pv["last_reached_phase_at_write"]
            dcpu = cpu - pv["cpu_hours_at_write"]
            v["since_previous"] = {"previous_at": pv.get("summary_mtime_utc"),
                                   "phase_change": round(dph, 5), "cpu_hours": round(dcpu, 2),
                                   "pace_cycle_per_cpu_hour": round(dph / dcpu, 6) if dcpu > 0 else None}
    json.dump(res, open(out, "w"), indent=1)
    for k, v in res["jobs"].items():
        print(k, v["f_star"], v["gamma"], v["cycles_completed"], v["cpu_hours_at_write"],
              v["summary_mtime_utc"], v["hours_since_write"], v["slow_count"],
              v["slow_share_of_step_cpu"], v["last_reached_phase_at_write"], v["last_episode_open"])


if __name__ == "__main__":
    main()

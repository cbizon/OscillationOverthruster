"""How long each running loop goes between saves, from repeated mirror snapshots.

usage: python3 tools/l0029_save_gaps.py PROGRESS.json OUT.json SNAP.json@SYNC_UTC [SNAP.json@SYNC_UTC ...]

SNAP.json are tools/l0029_save_snapshot.py outputs taken right after a
`program jobs` sync made at SYNC_UTC (the mirror is only as new as its sync).
The engine (grapenuts scripts/sequel_long_contact.py, run with
--checkpoint-cpu-minutes 20) saves inside a cycle only at one of the 32
recorded frames of a cycle, at the first frame after 20 CPU minutes since the
last save, and at every cycle end; each save rewrites summary.json.  So at a
sync, "minutes since the last save" = SYNC_UTC - summary mtime, and any gap
above 20 minutes means one frame of the cycle has been running for at least
(gap - 20) minutes.  Loops are single-core, so wall minutes = CPU minutes.

For comparison each loop gets the mean CPU minutes of one frame (1/32 of a
cycle) of its running step (the previous step if the running one has finished
fewer than 2 cycles), overall and for its costly cycles (the loops
alternate costly and cheap cycles; a costly cycle's CPU is taken as the step's
CPU per cycle x costly events / mean events, both from PROGRESS.json).
Only the newest job per f* (as in the progress report) is used.
"""
import datetime as dt
import json
import sys


def ts(s):
    return dt.datetime.strptime(s, "%Y-%m-%dT%H:%M:%SZ")


def main(progress, out, snaps):
    prog = {r["f_star"]: r for r in json.load(open(progress))["rows"]}
    jobs = {f: r["job"] for f, r in prog.items()}
    loops = {}
    for arg in snaps:
        path, sync = arg.split("@")
        snap = json.load(open(path))
        for row in snap["rows"]:
            f = row["f_star"]
            if jobs.get(f) != row["job"]:
                continue
            gap = (ts(sync) - ts(row["summary_mtime_utc"])).total_seconds() / 60
            loops.setdefault(f, []).append({
                "snapshot": path, "sync_utc": sync, "gamma": row["gamma"],
                "cycles_completed": row["cycles_completed"],
                "summary_mtime_utc": row["summary_mtime_utc"],
                "cpu_seconds_at_save": row["cpu_seconds"],
                "minutes_since_save_at_sync": round(gap, 1)})
    rows = []
    for f in sorted(loops, reverse=True):
        obs = loops[f]
        run = prog[f]["running"]
        cost_from = "running step"
        done = [h for h in prog[f]["last_holds"] if h["step"] != run["step"]]
        if run["cycles_completed"] < 2 and done:
            run = done[-1]   # too few cycles: the previous step
            cost_from = "previous step " + run["step"]
        ev = run["events_per_sphere_by_cycle"]
        per_cycle = run.get("cpu_seconds_per_cycle")
        frame = costly_frame = None
        if per_cycle and len(ev) >= 2:
            even, odd = ev[0::2], ev[1::2]
            means = [sum(even) / len(even), sum(odd) / len(odd)]
            mean_ev = sum(ev) / len(ev)
            frame = per_cycle / 32 / 60
            costly_frame = per_cycle * max(means) / mean_ev / 32 / 60
        saves = sorted({(o["summary_mtime_utc"], o["cpu_seconds_at_save"]) for o in obs})
        intervals = [round((b[1] - a[1]) / 60, 1) for a, b in zip(saves, saves[1:])]
        longest = max(o["minutes_since_save_at_sync"] for o in obs)
        rows.append({
            "f_star": f, "job": jobs[f], "observations": obs,
            "distinct_saves_seen": len(saves),
            "cpu_minutes_between_consecutive_saves_seen": intervals,
            "longest_minutes_since_save_at_a_sync": longest,
            "a_frame_has_run_at_least_minutes": round(max(0.0, longest - 20), 1),
            "frame_cost_from": cost_from,
            "mean_frame_cpu_minutes_running_step": round(frame, 1) if frame else None,
            "mean_costly_frame_cpu_minutes_running_step":
                round(costly_frame, 1) if costly_frame else None,
            "longest_gap_over_mean_costly_frame":
                round(max(0.0, longest - 20) / costly_frame, 2) if costly_frame else None,
        })
    json.dump({"method": __doc__.strip(), "progress": progress, "rows": rows},
              open(out, "w"), indent=1)
    for r in rows:
        print(r["f_star"], r["observations"][-1]["gamma"], r["distinct_saves_seen"],
              r["cpu_minutes_between_consecutive_saves_seen"],
              r["longest_minutes_since_save_at_a_sync"],
              r["mean_frame_cpu_minutes_running_step"],
              r["mean_costly_frame_cpu_minutes_running_step"],
              r["longest_gap_over_mean_costly_frame"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])

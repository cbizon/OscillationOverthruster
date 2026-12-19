"""f* 0.27 running step: per-cycle collisions, the running cycle on its own, and a forecast.

usage: uv run python tools/l0015_f027_cycles.py OUT COPY_DIR LOOP_DIR LIMIT.json JOB_START_ISO LIMIT_ISO

The summary's events_per_particle_cycle times cycles_completed is NOT this step's
total: the engine's counters are carried in the checkpoint from step to step, so
it holds every earlier step's events since the job's loop folder began counting.
This tool shows that on the completed steps (summary total of step k minus its own
audit sum = summary total of step k-1), then takes the running cycle's events as
summary total - audit sum - previous step's summary total.
"""
import datetime as dt
import hashlib
import json
import shutil
import sys
from pathlib import Path


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def tot(step):
    s = json.loads((step / "summary.json").read_text())
    return s, s["events_per_particle_cycle"] * s["cycles_completed"]


def main(out, copy_dir, loop, limit_json, job_start, limit_at):
    loop = Path(loop)
    steps = sorted(p for p in loop.iterdir() if p.is_dir() and p.name.startswith("step-"))
    cur = steps[-1]
    carry = []
    for a, b in zip(steps[-4:-2], steps[-3:-1]):
        sa, ta = tot(a)
        sb, tb = tot(b)
        audit_b = sum(x["events_per_particle"] for x in json.loads((b / "audit.json").read_text()))
        carry.append({"step": b.name, "summary_total": round(tb, 1), "own_audit_sum": round(audit_b, 1),
                      "difference": round(tb - audit_b, 1), "previous_step": a.name,
                      "previous_summary_total": round(ta, 1),
                      "difference_minus_previous": round(tb - audit_b - ta, 3)})
    s, t = tot(cur)
    _, tprev = tot(steps[-2])
    audit = json.loads((cur / "audit.json").read_text())
    per = [x["events_per_particle"] for x in audit]
    running = t - sum(per) - tprev
    copy_dir = Path(copy_dir)
    copy_dir.mkdir(parents=True, exist_ok=True)
    copies = []
    for n in ("summary.json", "audit.json"):
        shutil.copyfile(cur / n, copy_dir / n)
        copies.append({"path": str(copy_dir / n), "sha256": sha(copy_dir / n)})
    lim = [x for x in json.loads(Path(limit_json).read_text())["loops"] if x["f_star"] == 0.27][0]
    cpu_lim = lim["step_cpu_h_at_last_write"]
    n_lim = lim["cycles_completed_in_step"]
    cpu_now = s["cpu_seconds"] / 3600
    n_now = s["cycles_completed"]
    since = cpu_now - cpu_lim
    per_cycle = since / (n_now - n_lim)  # includes the running cycle's part: an upper bound
    left = s["cycles_requested"] - n_now  # running cycle counted as whole
    t0 = dt.datetime.fromisoformat(job_start.replace("Z", "+00:00"))
    tl = dt.datetime.fromisoformat(limit_at.replace("Z", "+00:00"))
    now = dt.datetime.now(dt.timezone.utc)
    dear = [p for p in per if p > 100000]
    res = {
        "what": "f* 0.27 Gamma 4.55 up (E0291 continuation): each cycle's collisions per sphere, "
                "the running cycle on its own, and whether the step ends before the job's 7-day limit",
        "made_by": "tools/l0015_f027_cycles.py",
        "at": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
        "step": str(cur), "copies": copies,
        "limit_file": {"path": limit_json, "sha256": sha(limit_json)},
        "carry_check": carry,
        "cycles_completed": n_now, "cycles_requested": s["cycles_requested"],
        "events_per_particle_by_cycle": [round(p) for p in per],
        "dear_cycles": {"count": len(dear), "min": round(min(dear)), "max": round(max(dear))},
        "cycle_14": round(per[13]) if len(per) > 13 else None,
        "running_cycle_index": n_now,
        "running_cycle_events_per_particle_so_far": round(running),
        "running_cycle_is_dear_parity": n_now % 2 == 1,
        "step_cpu_h_at_limit": cpu_lim, "step_cpu_h_now": round(cpu_now, 3),
        "cpu_h_since_limit": round(since, 3),
        "cpu_h_per_cycle_since_limit_upper": round(per_cycle, 3),
        "cycles_left_incl_running": left,
        "forecast_cpu_h_left_upper": round(left * per_cycle, 1),
        "wall_h_to_limit": round((tl - now).total_seconds() / 3600, 1),
        "job_wall_h_so_far": round((now - t0).total_seconds() / 3600, 1),
        "energy_gains": s["energy_gains"], "audit_failures": len(s["audit_failures"]),
        "saves_inside_cycle": s["checkpoints_inside_cycle"],
        "slow_stretches": len(s.get("slow_episodes", [])),
        "note": "per-cycle CPU since the limit counts the running cycle's CPU against the "
                "whole cycles, so it is high; the forecast treats the running cycle as a whole "
                "one, so it is high too; the job runs at about one CPU-hour per wall hour",
    }
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: v for k, v in res.items() if k not in ("copies", "events_per_particle_by_cycle")}, indent=1))


if __name__ == "__main__":
    main(*sys.argv[1:7])

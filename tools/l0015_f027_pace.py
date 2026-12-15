"""Pace of f* 0.27's Gamma 4.55 up step, and when its continuation reaches its limit.

Usage: uv run python tools/l0015_f027_pace.py OUT LIMIT.json SUMMARY AUDIT JOB_START_ISO

LIMIT.json is the limit-check file written when the previous job ended (it holds the step
CPU at its last summary write, after 13 whole cycles plus part of the 14th). SUMMARY and
AUDIT are the running step's summary.json and audit.json in the mirror (the summary is
copied next to OUT with its checksum). JOB_START_ISO is when the continuation started.

The average CPU per cycle is the step CPU at the limit divided by the whole cycles done
then; it includes part of an unfinished cycle, so it is a little high as an average of
finished cycles. The remaining cost is that average times the cycles still to run, minus
the CPU spent since the limit. It is not a bound: near Gamma 4.6 single cycles have taken
days (f* 0.38, 0.44 and 0.30 each spent over 150 CPU-hours in one cycle), so the true
remaining cost is more likely above this estimate than below it.
"""
import hashlib
import json
import shutil
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

LIMIT_H = 168.0  # Hatteras 7-day job limit, 1 CPU


def fileref(p):
    b = Path(p).read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def main():
    out, limit_f, summ_f, audit_f, start = sys.argv[1:6]
    lim = json.loads(Path(limit_f).read_text())["loops"][0]
    s = json.loads(Path(summ_f).read_text())
    audit = json.loads(Path(audit_f).read_text())
    copy = Path(out).with_suffix("")
    copy.mkdir(parents=True, exist_ok=True)
    shutil.copy(summ_f, copy / "summary.json")
    shutil.copy(audit_f, copy / "audit.json")

    n_req = s["cycles_requested"]
    n_lim = lim["cycles_completed_in_step"]
    cpu_lim = lim["step_cpu_h_at_last_write"]
    cpu_now = s["cpu_seconds"] / 3600
    avg = cpu_lim / n_lim
    remaining_from_limit = avg * (n_req - n_lim)
    remaining_now = remaining_from_limit - (cpu_now - cpu_lim)
    t0 = datetime.fromisoformat(start.replace("Z", "+00:00"))
    end = t0 + timedelta(hours=LIMIT_H)
    finish = t0 + timedelta(hours=remaining_from_limit)
    ev = [c["events_per_particle"] for c in audit]
    res = {
        "experiment_id": "E0291",
        "what": "f* 0.27 Gamma 4.55 up: average CPU per whole cycle, estimated remaining "
                "CPU, and the continuation's 7-day limit time",
        "made_by": "tools/l0015_f027_pace.py",
        "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "limit_file": fileref(limit_f),
        "summary_copy": fileref(copy / "summary.json"),
        "audit_copy": fileref(copy / "audit.json"),
        "cycles_requested": n_req,
        "cycles_completed_now": s["cycles_completed"],
        "cycles_completed_at_limit": n_lim,
        "step_cpu_h_at_limit": round(cpu_lim, 3),
        "step_cpu_h_now": round(cpu_now, 3),
        "cpu_h_since_limit": round(cpu_now - cpu_lim, 3),
        "saves_inside_cycle_now": s.get("checkpoints_inside_cycle"),
        "energy_gains": s["energy_gains"],
        "audit_failures": sum(not c["passes"] for c in audit),
        "events_per_particle_by_cycle": [round(e) for e in ev],
        "avg_cpu_h_per_cycle": round(avg, 2),
        "avg_note": "step CPU at the limit / whole cycles then; includes part of cycle "
                    f"{n_lim + 1}, so slightly high for finished cycles",
        "remaining_cpu_h_estimate_from_limit": round(remaining_from_limit, 1),
        "remaining_cpu_h_estimate_now": round(remaining_now, 1),
        "estimate_kind": "rough estimate, NOT a bound; more likely low than high: cost "
                         "varies x10+ between cycles here and single Gamma 4.6 cycles "
                         "have taken over 150 CPU-h",
        "job_start": start,
        "job_limit_h": LIMIT_H,
        "job_limit_at": end.strftime("%Y-%m-%dT%H:%MZ"),
        "finish_at_average_pace": finish.strftime("%Y-%m-%dT%H:%MZ"),
        "finishes_before_limit_at_average_pace": remaining_from_limit <= LIMIT_H,
    }
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("avg_cpu_h_per_cycle",
          "remaining_cpu_h_estimate_now", "job_limit_at", "finish_at_average_pace",
          "finishes_before_limit_at_average_pace", "events_per_particle_by_cycle")}))


if __name__ == "__main__":
    main()

"""Where each E0291 loop stood when its Hatteras job hit the 7-day limit.

Usage: uv run python tools/l0015_limit_check.py OUT MIRROR_E0291 JOB=FSTAR=ARTIFACT ...

For each ended job, reads the mirrored loop folder: the running step (highest-numbered
step folder), its summary.json (cycles completed, step CPU, saves inside the cycle, slow
stretches), and the time Slurm cancelled the job (slurm-<job>.out, Hatteras local time,
UTC-5). The age of the checkpoint it resumes from is taken as cancel time minus the
summary's last write (the engine rewrites summary.json at every save and every cycle
end), so it is what a continuation loses. A slow stretch is 'open at the limit' if the
last one recorded has no end_phase.
"""
import hashlib
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path


def fileref(p):
    b = Path(p).read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def main(out, mirror, specs):
    rows = []
    for spec in specs:
        job, fstar, art = spec.split("=")
        jd = Path(mirror) / f"hatteras-{job}"
        log = (jd / f"slurm-{job}.out").read_text()
        m = re.search(r"CANCELLED AT (\S+) DUE TO TIME LIMIT", log)
        cancel = None
        if m:
            cancel = (datetime.fromisoformat(m.group(1).split(".")[0])
                      + timedelta(hours=5)).replace(tzinfo=timezone.utc)
        loop = jd / "out" / "loop"
        steps = sorted(p for p in loop.iterdir() if p.is_dir() and p.name.startswith("step-"))
        step = steps[-1]
        sp = step / "summary.json"
        s = json.loads(sp.read_text())
        written = datetime.fromtimestamp(sp.stat().st_mtime, tz=timezone.utc)
        eps = s.get("slow_episodes", [])
        last = eps[-1] if eps else None
        prev_done = steps[-2].name if len(steps) > 1 else None
        rows.append({
            "f_star": float(fstar), "job": job, "artifact": art,
            "cancelled_at": cancel.strftime("%Y-%m-%dT%H:%M:%SZ") if cancel else None,
            "step": step.name, "gamma": s.get("gamma"), "outcome": s.get("outcome"),
            "cycles_completed_in_step": s.get("cycles_completed"),
            "step_cpu_h_at_last_write": round(s.get("cpu_seconds", 0) / 3600, 3),
            "summary_last_write": written.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "checkpoint_age_min_at_limit": round((cancel - written).total_seconds() / 60, 1) if cancel else None,
            "saves_inside_cycle": s.get("checkpoints_inside_cycle"),
            "slow_stretches": len(eps),
            "slow_stretch_open_at_limit": bool(last and "end_phase" not in last),
            "last_stretch": last,
            "previous_step_folder": prev_done,
            "energy_gains": s.get("energy_gains"),
            "audit_failures": len(s.get("audit_failures", [])),
            "summary_file": fileref(sp),
            "slurm_log": fileref(jd / f"slurm-{job}.out"),
        })
    res = {"experiment_id": "E0291",
           "what": "where each loop stood at its Hatteras 7-day limit, and what its continuation resumes from",
           "made_by": "tools/l0015_limit_check.py",
           "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "loops": rows}
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    for r in rows:
        print(r["f_star"], r["step"], r["cycles_completed_in_step"], r["step_cpu_h_at_last_write"],
              "age", r["checkpoint_age_min_at_limit"], "open", r["slow_stretch_open_at_limit"],
              "saves", r["saves_inside_cycle"], "stretches", r["slow_stretches"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])

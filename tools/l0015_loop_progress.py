"""Snapshot of running fast-pass loops from the job mirror (L0015).

For each mirrored job folder given, report the newest step and, for that step
and any listed extra steps, the outcome, whole cycles done, CPU hours, energy
gains and audit failures read from the step's summary.json, with size and
SHA-256 of every summary file read.

usage: python3 tools/l0015_loop_progress.py OUT.json EXPERIMENT_ID NOTE MIRROR_JOB_DIR...
"""
import glob
import hashlib
import json
import os
import sys
import time


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def step_row(step_dir):
    f = os.path.join(step_dir, "summary.json")
    j = json.load(open(f))
    return {
        "step": os.path.basename(step_dir),
        "f_star": j.get("f_star"),
        "gamma": j.get("gamma"),
        "outcome": j.get("outcome"),
        "cycles_completed": j.get("cycles_completed"),
        "cycles_requested": j.get("cycles_requested"),
        "cpu_hours": round(j.get("cpu_seconds", 0.0) / 3600, 3),
        "energy_gains": j.get("energy_gains"),
        "audit_failures": len(j.get("audit_failures") or []),
        "summary_mtime_utc": time.strftime("%Y-%m-%dT%H:%MZ", time.gmtime(os.path.getmtime(f))),
        "summary_file": {"path": f, "bytes": os.path.getsize(f), "sha256": sha(f)},
    }


def main():
    out, exp, note, *jobs = sys.argv[1:]
    res = {"experiment_id": exp, "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
           "what": note, "jobs": {}}
    for d in jobs:
        steps = sorted(s for s in glob.glob(os.path.join(d, "out/loop/step-*")) if os.path.isdir(s))
        rows = [step_row(s) for s in steps if os.path.exists(os.path.join(s, "summary.json"))]
        res["jobs"][os.path.basename(d.rstrip("/"))] = {
            "step_folders": len(steps),
            "completed_steps": sum(r["outcome"] == "completed" for r in rows),
            "not_completed": [r["step"] + ":" + str(r["outcome"]) for r in rows if r["outcome"] != "completed"],
            "total_energy_gains": sum(r["energy_gains"] or 0 for r in rows),
            "total_audit_failures": sum(r["audit_failures"] for r in rows),
            "latest": rows[-1] if rows else None,
            "last_completed": next((r for r in reversed(rows) if r["outcome"] == "completed"), None),
        }
    json.dump(res, open(out, "w"), indent=1)


if __name__ == "__main__":
    main()

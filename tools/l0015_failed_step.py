"""Record a loop step that ended on a non-physical state (or frozen time).

usage: uv run python tools/l0015_failed_step.py OUT COPY_DIR STEP_DIR OFFSET_H [PREV_PHASE.json F_STAR]

Copies the step's summary/audit/counters/log into COPY_DIR (with sha256), and
writes OUT with: outcome, error, failure cycle and phase, step CPU, own CPU of a
restarted cycle (step CPU minus OFFSET_H, the CPU in the summary the restart
resumed from), saves inside the cycle, slow stretches (count, the last one, and
whether it was open at the stop), the engine counters, and, if PREV_PHASE.json
(a tools/l0015_rerun_phase.py output) is given, the change since that reading.
"""
import hashlib
import json
import shutil
import sys
from pathlib import Path


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(out, copy_dir, step_dir, offset_h, prev=None, f_star=None):
    step_dir = Path(step_dir)
    copy_dir = Path(copy_dir)
    copy_dir.mkdir(parents=True, exist_ok=True)
    copied = []
    srcs = [step_dir / n for n in ("summary.json", "audit.json", "counters.json")]
    srcs.append(step_dir.parent / (step_dir.name + ".log"))
    for src in srcs:
        if src.exists():
            dst = copy_dir / src.name
            shutil.copyfile(src, dst)
            copied.append({"from": str(src), "path": str(dst), "bytes": dst.stat().st_size,
                           "sha256": sha(dst)})
    s = json.loads((step_dir / "summary.json").read_text())
    eps = s.get("slow_episodes", [])
    step_h = s["cpu_seconds"] / 3600
    res = {
        "what": "A loop step that stopped before completing its cycles.",
        "how": "tools/l0015_failed_step.py; own CPU = step CPU minus the CPU already in the "
               "summary the restarted cycle resumed from (offset); phase counts from 0 at the "
               "start of the cycle; cycle index counts from 0",
        "step_dir": str(step_dir),
        "copies": copied,
        "gamma": s["gamma"], "f_star": s["f_star"],
        "outcome": s["outcome"], "error": s.get("error"), "error_type": s.get("error_type"),
        "failure_cycle_index": s.get("failure_cycle", s.get("frozen_cycle")),
        "failure_phase": s.get("failure_phase", s.get("frozen_phase")),
        "cycles_completed": s["cycles_completed"],
        "step_cpu_h": round(step_h, 3),
        "offset_h": offset_h,
        "own_cpu_h": round(step_h - offset_h, 3),
        "checkpoints_inside_cycle": s.get("checkpoints_inside_cycle"),
        "audit_failures": s.get("audit_failures"),
        "energy_gains": s.get("energy_gains"),
        "worst_energy_residual": s.get("worst_energy_residual"),
        "slow_stretches": len(eps),
        "cpu_h_in_stretches": round(sum(e["cpu_seconds"] for e in eps) / 3600, 3),
        "last_stretch": eps[-1] if eps else None,
        "stretch_open_at_stop": bool(eps) and eps[-1].get("end_cycle") is None,
    }
    cnt = json.loads((step_dir / "counters.json").read_text())
    res["counters"] = cnt.get("counters")
    res["energy_terms"] = cnt.get("energy_terms")
    if prev:
        p = json.loads(Path(prev).read_text())
        row = [r for r in p["rows"] if abs(r["f_star"] - float(f_star)) < 1e-9][0]
        res["previous_reading"] = {
            "path": prev, "sha256": sha(prev), "at": p.get("at"),
            "step_cpu_h": row["step_cpu_h_now"],
            "own_cpu_h": round(row["step_cpu_h_now"] - offset_h, 3),
            "furthest_phase_reached": row["furthest_phase_reached"],
            "phase_gained_since": round(res["failure_phase"] - row["furthest_phase_reached"], 6),
            "cpu_h_since": round(step_h - row["step_cpu_h_now"], 3),
        }
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("outcome", "error", "failure_phase", "step_cpu_h",
                                          "own_cpu_h", "slow_stretches", "stretch_open_at_stop")}))
    if prev:
        print(res["previous_reading"])


if __name__ == "__main__":
    a = sys.argv[1:]
    main(a[0], a[1], a[2], float(a[3]), *(a[4:6]))

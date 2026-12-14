"""Every frozen step in the cluster mirror: Gamma, f*, where in the cycle it froze, and
the slow stretches before it.

Usage: uv run python tools/l0015_frozen_steps.py OUT COPY_DIR MIRROR

Finds every step summary.json under MIRROR/*/*/out/loop/ whose outcome is
'frozen_time' (the engine ends a step so when one chunk of 100 collisions per sphere
moves simulated time by exactly zero), copies it into COPY_DIR (so the evidence stays
when the mirror changes), and lists: experiment, job, step, Gamma, f*, frozen cycle and
phase, cycles completed, step CPU, number of slow stretches (chunks that moved time by
less than 1e-6 of a cycle) and their CPU, the phases they started at, and whether any
stretch is in the frozen cycle within 0.05 of a cycle before the freeze.
"""
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(out, copy_dir, mirror):
    copy_dir = Path(copy_dir)
    copy_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for sp in sorted(Path(mirror).glob("*/*/out/loop/step-*/summary.json")):
        s = json.loads(sp.read_text())
        if s.get("outcome") != "frozen_time":
            continue
        exp, job, step = sp.parts[-6], sp.parts[-5], sp.parts[-2]
        dst = copy_dir / f"{exp}-{job}-{step}-summary.json"
        shutil.copyfile(sp, dst)
        eps = s.get("slow_episodes", [])
        fc, fp = s.get("frozen_cycle"), s.get("frozen_phase")
        near = [e for e in eps if e.get("start_cycle") == fc
                and fp is not None and 0 <= fp - e.get("start_phase", -9) <= 0.05]
        rows.append({
            "experiment": exp, "job": job.replace("hatteras-", ""), "step": step,
            "gamma": s.get("gamma"), "f_star": s.get("f_star"),
            "engine_branch": s.get("engine", {}).get("branch"),
            "engine_commit": s.get("engine", {}).get("commit"),
            "frozen_cycle": fc, "frozen_phase": round(fp, 4) if fp is not None else None,
            "cycles_completed": s.get("cycles_completed"),
            "step_cpu_h": round(s.get("cpu_seconds", 0) / 3600, 2),
            "slow_stretches": len(eps),
            "slow_stretch_cpu_h": round(sum(e.get("cpu_seconds", 0) for e in eps) / 3600, 3),
            "stretch_start_phases": [round(e.get("start_phase", 0), 4) for e in eps[:10]],
            "stretches_within_0.05_before_freeze": len(near),
            "energy_gains": s.get("energy_gains"),
            "audit_failures": len(s.get("audit_failures", [])),
            "copy": {"path": str(dst), "sha256": sha(dst), "mirror_path": str(sp)},
        })
    ph = [r["frozen_phase"] for r in rows if r["frozen_phase"] is not None]
    gm = [r["gamma"] for r in rows]
    res = {"what": "every step in the cluster mirror that ended frozen_time",
           "made_by": "tools/l0015_frozen_steps.py",
           "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "count": len(rows),
           "frozen_phase_range": [min(ph), max(ph)] if ph else None,
           "gamma_range": [min(gm), max(gm)] if gm else None,
           "with_no_slow_stretch": sum(r["slow_stretches"] == 0 for r in rows),
           "with_stretch_within_0.05_before_freeze": sum(r["stretches_within_0.05_before_freeze"] > 0 for r in rows),
           "distinct_freezes": len({(r["gamma"], r["f_star"], r["frozen_cycle"], r["frozen_phase"]) for r in rows}),
           "distinct_freezes_by_engine_branch": {b: len({(r["gamma"], r["f_star"], r["frozen_cycle"], r["frozen_phase"]) for r in rows if r["engine_branch"] == b}) for b in {r["engine_branch"] for r in rows}},
           "note": "pairs with the same Gamma, f*, frozen cycle and phase are the down and up loops of one start, which share their first step, so they are one freeze run twice",
           "rows": rows}
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    for r in rows:
        print(r["experiment"], r["job"], r["step"], r["f_star"], r["frozen_cycle"], r["frozen_phase"],
              r["slow_stretches"], r["slow_stretch_cpu_h"], r["stretches_within_0.05_before_freeze"])
    print({k: v for k, v in res.items() if k != "rows"})


if __name__ == "__main__":
    main(*sys.argv[1:4])

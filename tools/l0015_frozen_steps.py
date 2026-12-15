"""Every frozen step in the cluster mirror: Gamma, f*, where in the cycle it froze, and
the slow stretches before it.

Usage: uv run python tools/l0015_frozen_steps.py OUT COPY_DIR ROOT [ROOT ...]

Finds every summary.json at any depth under each ROOT (the cluster mirror and the local
runs/ folder) whose outcome is 'frozen_time' (the engine ends a step so when one chunk of 100 collisions per sphere
moves simulated time by exactly zero), copies it into COPY_DIR (so the evidence stays
when the mirror changes), and lists: experiment, job, step, Gamma, f*, frozen cycle and
phase, cycles completed, step CPU, number of slow stretches (chunks that moved time by
less than 1e-6 of a cycle) and their CPU, the phases they started at, and whether any
stretch is in the frozen cycle within 0.05 of a cycle before the freeze. Also counts
every summary by dimension and engine branch, and, as denominators, the DISTINCT finished
steps (outcome not 'running', duplicates carried by continuation folders collapsed) by
dimension, engine branch and friction, with freeze rates per thousand.
"""
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(out, copy_dir, roots):
    copy_dir = Path(copy_dir)
    copy_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    totals = {}
    distinct = {}
    for root in roots:
        root = Path(root)
        for sp in sorted(root.rglob("summary.json")):
            try:
                s = json.loads(sp.read_text())
            except (ValueError, OSError):
                continue
            if not isinstance(s, dict) or "outcome" not in s:
                continue
            eng = s.get("engine") if isinstance(s.get("engine"), dict) else {}
            key = f"{s.get('dim')}D|{eng.get('branch')}"
            t = totals.setdefault(key, {"summaries": 0, "frozen": 0})
            t["summaries"] += 1
            if s.get("outcome") != "running":
                # finished outcomes only, and each step once: a continuation's folder
                # carries all the loop's earlier steps, so the same step recurs per job
                fric = "|mu=" + str(s.get("mu", s.get("friction", "?")))
                dk = (round(float(s.get("gamma") or 0), 4), s.get("f_star"),
                      s.get("cycles_completed"), round(float(s.get("cpu_seconds") or 0), 3),
                      s.get("outcome"), s.get("frozen_phase"))
                distinct.setdefault(key + fric, set()).add(dk)
            if s.get("outcome") != "frozen_time":
                continue
            t["frozen"] += 1
            rel = sp.relative_to(root)
            exp = rel.parts[0]
            job = rel.parts[1] if len(rel.parts) > 2 and rel.parts[1].startswith("hatteras-") else ""
            step = sp.parent.name
            tag = "-".join(rel.parts[:-1]).replace("/", "-")
            dst = copy_dir / f"{root.name}-{tag}-summary.json"
            shutil.copyfile(sp, dst)
            eps = s.get("slow_episodes", [])
            fc, fp = s.get("frozen_cycle"), s.get("frozen_phase")
            near = [e for e in eps if e.get("start_cycle") == fc
                    and fp is not None and 0 <= fp - e.get("start_phase", -9) <= 0.05]
            rows.append({
                "root": root.name, "experiment": exp, "job": job.replace("hatteras-", ""), "step": step,
                "dim": s.get("dim"), "gamma": s.get("gamma"), "f_star": s.get("f_star"),
                "engine_branch": eng.get("branch"),
                "engine_commit": eng.get("commit"),
                "frozen_cycle": fc, "frozen_phase": round(fp, 4) if fp is not None else None,
                "cycles_completed": s.get("cycles_completed"),
                "step_cpu_h": round(s.get("cpu_seconds", 0) / 3600, 2),
                "slow_stretches": len(eps),
                "slow_stretch_cpu_h": round(sum(e.get("cpu_seconds", 0) for e in eps) / 3600, 3),
                "stretch_start_phases": [round(e.get("start_phase", 0), 4) for e in eps[:10]],
                "stretches_within_0.05_before_freeze": len(near),
                "energy_gains": s.get("energy_gains"),
                "audit_failures": len(s.get("audit_failures", []) or []),
                "copy": {"path": str(dst), "sha256": sha(dst), "source_path": str(sp)},
            })
    ph = [r["frozen_phase"] for r in rows if r["frozen_phase"] is not None]
    gm = [r["gamma"] for r in rows]
    res = {"what": "every summary.json in the cluster mirror and local runs/ that ended frozen_time",
           "roots": [str(r) for r in roots],
           "summaries_by_dim_and_engine_branch": totals,
           "made_by": "tools/l0015_frozen_steps.py",
           "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "distinct_finished_steps_by_dim_engine_branch_friction": {
               k: {"finished_steps": len(v), "frozen": (nf := sum(1 for d in v if d[4] == "frozen_time")),
                   "frozen_per_thousand": round(1000 * nf / len(v), 2) if v else None}
               for k, v in sorted(distinct.items())},
           "distinct_note": "finished outcomes only (not 'running'); a step is one (Gamma, f*, cycles completed, CPU seconds, outcome, frozen phase) per dim, engine branch and friction value, so the copies every continuation carries count once",
           "count": len(rows),
           "frozen_phase_range": [min(ph), max(ph)] if ph else None,
           "gamma_range": [min(gm), max(gm)] if gm else None,
           "with_no_slow_stretch": sum(r["slow_stretches"] == 0 for r in rows),
           "with_stretch_within_0.05_before_freeze": sum(r["stretches_within_0.05_before_freeze"] > 0 for r in rows),
           "distinct_freezes": len({(r["gamma"], r["f_star"], r["frozen_cycle"], r["frozen_phase"]) for r in rows}),
           "distinct_freezes_by_dim_and_engine_branch": {k: len({(r["gamma"], r["f_star"], r["frozen_cycle"], r["frozen_phase"]) for r in rows if f"{r['dim']}D|{r['engine_branch']}" == k}) for k in {f"{r['dim']}D|{r['engine_branch']}" for r in rows}},
           "frozen_phase_range_3d": [min(x), max(x)] if (x := [r["frozen_phase"] for r in rows if r["dim"] == 3 and r["frozen_phase"] is not None]) else None,
           "note": "pairs with the same Gamma, f*, frozen cycle and phase are the down and up loops of one start, which share their first step, so they are one freeze run twice",
           "rows": rows}
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    for r in rows:
        print(r["dim"], r["engine_branch"], r["experiment"], r["job"], r["step"], r["f_star"], r["frozen_cycle"], r["frozen_phase"],
              r["slow_stretches"], r["slow_stretch_cpu_h"], r["stretches_within_0.05_before_freeze"])
    print({k: v for k, v in res.items() if k != "rows"})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])

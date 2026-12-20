"""How steps stop, by engine branch: freezes and sphere-pair overlaps side by side.

Usage: uv run python tools/l0015_stop_kinds.py OUT COPY_DIR ROOT [ROOT ...]

Answers the checker's Dec 19 finding 1 for L0015: the stop-rate comparison between the nudge
(method/nudge) and the unmodified engine counted freezes ('frozen_time') only; the
'sphere pair overlaps' error (outcome 'physical_failure') also ends steps, mostly in the
unmodified engine. Finds every summary.json at any depth under each ROOT (cluster mirror,
local runs/), and counts DISTINCT finished steps (outcome not 'running'; the copies of
earlier steps that every continuation folder carries collapse to one, as in
tools/l0015_frozen_steps.py) by dimension, engine branch, friction value and outcome.
Every overlap stop is listed with its condition (Gamma, f*, sphere count, box width, cycle,
phase), the step's CPU, its slow stretches (chunks that moved time by less than 1e-6 of a
cycle) and whether one was open or ended within 0.01 of a cycle before the stop; its
summary is copied into COPY_DIR. Also lists log files (*.out, *.log) that contain the error
text, so stops that left no summary are seen.
"""
import hashlib
import json
import shutil
import sys
from datetime import datetime, timezone
from pathlib import Path

ERR = "sphere pair overlaps"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def main(out, copy_dir, roots):
    copy_dir = Path(copy_dir)
    copy_dir.mkdir(parents=True, exist_ok=True)
    distinct = {}
    overl = {}
    log_hits = []
    for root in map(Path, roots):
        for sp in sorted(root.rglob("summary.json")):
            try:
                s = json.loads(sp.read_text())
            except (ValueError, OSError):
                continue
            if not isinstance(s, dict) or "outcome" not in s or s.get("outcome") == "running":
                continue
            eng = s.get("engine") if isinstance(s.get("engine"), dict) else {}
            key = f"{s.get('dim')}D|{eng.get('branch')}|mu=" + str(s.get("mu", s.get("friction", "?")))
            ph = s.get("frozen_phase", s.get("failure_phase"))
            dk = (round(float(s.get("gamma") or 0), 4), s.get("f_star"), s.get("particle_count"),
                  s.get("width"), s.get("cycles_completed"), round(float(s.get("cpu_seconds") or 0), 3),
                  s.get("outcome"), s.get("error"), ph)
            distinct.setdefault(key, set()).add(dk)
            if s.get("error") != ERR or dk in overl:
                continue
            rel = sp.relative_to(root)
            tag = "-".join(rel.parts[:-1])
            dst = copy_dir / f"{root.name}-{tag}-summary.json"
            shutil.copyfile(sp, dst)
            eps = s.get("slow_episodes", []) or []
            fc = s.get("failure_cycle")
            last = eps[-1] if eps else None
            near = bool(last and last.get("start_cycle") == fc and ph is not None
                        and ph - (last.get("end_phase") or last.get("reached_phase") or last.get("start_phase", -9)) <= 0.01)
            overl[dk] = {
                "root": root.name, "path": str(rel), "dim": s.get("dim"),
                "engine_branch": eng.get("branch"), "engine_commit": eng.get("commit"),
                "gamma": s.get("gamma"), "f_star": s.get("f_star"),
                "particle_count": s.get("particle_count"), "width": s.get("width"),
                "failure_cycle": fc, "failure_phase": round(ph, 5) if ph is not None else None,
                "cycles_completed": s.get("cycles_completed"),
                "step_cpu_h": round((s.get("cpu_seconds") or 0) / 3600, 2),
                "slow_stretches": len(eps),
                "last_stretch_open_or_within_0.01_of_stop": near,
                "last_stretch": {k: last.get(k) for k in ("start_phase", "end_phase", "reached_phase", "events",
                                                          "cpu_seconds", "tiny_pair_collisions", "tiny_plate_collisions")} if last else None,
                "energy_gains": s.get("energy_gains"),
                "audit_failures": len(s.get("audit_failures", []) or []),
                "copy": {"path": str(dst), "sha256": sha(dst)},
            }
        for lp in list(root.rglob("*.out")) + list(root.rglob("*.log")):
            try:
                if ERR in lp.read_text(errors="replace"):
                    log_hits.append(str(lp.relative_to(root)))
            except OSError:
                pass
    table = {}
    for k, v in sorted(distinct.items()):
        n = len(v)
        nf = sum(1 for d in v if d[6] == "frozen_time")
        no = sum(1 for d in v if d[7] == ERR)
        other = sorted({f"{d[6]}:{d[7]}" for d in v if d[6] not in ("completed", "frozen_time") and d[7] != ERR})
        table[k] = {"finished_steps": n, "frozen": nf, "overlap": no,
                    "frozen_per_thousand": round(1000 * nf / n, 2), "overlap_per_thousand": round(1000 * no / n, 2),
                    "other_stop_kinds": other}
    cond = {}
    for k, v in distinct.items():
        if not k.startswith("3D"):
            continue
        for d in v:
            ck = f"{k}|N={d[2]}|W={d[3]}|" + ("Gamma>=4.5" if d[0] >= 4.5 else "Gamma<4.5")
            c = cond.setdefault(ck, {"finished_steps": 0, "frozen": 0, "overlap": 0})
            c["finished_steps"] += 1
            c["frozen"] += d[6] == "frozen_time"
            c["overlap"] += d[7] == ERR
    rows = sorted(overl.values(), key=lambda r: (str(r["engine_branch"]), r["gamma"] or 0))
    by_cond = {}
    for r in rows:
        c = f"{r['dim']}D|{r['engine_branch']}|N={r['particle_count']}|W={r['width']}"
        by_cond.setdefault(c, []).append([r["gamma"], r["f_star"], r["failure_phase"]])
    res = {"what": "distinct finished steps by dimension, engine branch, friction and how they ended; every 'sphere pair overlaps' stop listed",
           "made_by": "tools/l0015_stop_kinds.py", "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "roots": [str(r) for r in roots],
           "distinct_note": "a step is one (Gamma, f*, sphere count, width, cycles completed, CPU seconds, outcome, error, stop phase) per dim, engine branch and friction; friction is '?' when the summary carries no friction field (told by branch)",
           "by_dim_engine_branch_friction": table,
           "three_d_by_branch_size_and_gamma_band": dict(sorted(cond.items())),
           "overlap_stops": len(rows),
           "overlap_stops_by_condition_gamma_fstar_phase": by_cond,
           "overlap_with_stretch_open_or_just_before": sum(r["last_stretch_open_or_within_0.01_of_stop"] for r in rows),
           "log_files_with_error_text": sorted(log_hits),
           "rows": rows}
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    for k, v in sorted(cond.items()):
        print(k, v)
    for r in rows:
        print(r["dim"], r["engine_branch"], r["particle_count"], r["width"], r["gamma"], r["f_star"], r["failure_cycle"],
              r["failure_phase"], r["step_cpu_h"], r["slow_stretches"], r["last_stretch_open_or_within_0.01_of_stop"], r["path"])
    print(len(rows), "overlap stops;", len(log_hits), "log files")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])

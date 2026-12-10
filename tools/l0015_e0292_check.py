"""E0292 check: the f* 0.84 loop continued past its frozen Gamma 4.55 (down) step.

Per step from FIRST on (from the job's mirror): outcome, cycles, CPU, slow
episodes, audit failures, energy gains, height snapshots kept (field
recorder), per-cycle events per sphere from audit.json; and the earlier steps'
outcomes, to see that steps before FIRST were carried over.

usage: uv run python tools/l0015_e0292_check.py OUT LOOP_DIR FIRST JOB_RECORD
"""
import datetime, hashlib, json, pathlib, statistics, sys

out, loop, first, jobrec = sys.argv[1], pathlib.Path(sys.argv[2]), int(sys.argv[3]), pathlib.Path(sys.argv[4])


def ref(p):
    b = p.read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def idx(p):
    return int(p.name.split("-")[1])


steps = sorted((p for p in loop.glob("step-*") if p.is_dir()), key=idx)
before = [p for p in steps if idx(p) < first]
new = [p for p in steps if idx(p) >= first]
rows = []
for s in new:
    sm = json.load(open(s / "summary.json"))
    c = json.load(open(s / "counters.json")) if (s / "counters.json").exists() else {}
    au = json.load(open(s / "audit.json"))
    fr = c.get("field_recorder") or {}
    epp = [a["events_per_particle"] for a in au]
    rows.append({
        "step": s.name, "gamma": sm.get("gamma"), "outcome": sm.get("outcome"),
        "cycles_completed": sm.get("cycles_completed"),
        "cpu_hours": round(sm.get("cpu_seconds", 0) / 3600, 4),
        "slow_episodes": len(sm.get("slow_episodes", [])),
        "audit_failures": len(sm.get("audit_failures", [])),
        "energy_gains": sm.get("energy_gains"),
        "worst_energy_residual": sm.get("worst_energy_residual"),
        "audit_cycles_all_pass": all(a.get("passes") for a in au),
        "fields_kept": fr.get("fields_kept"), "kept_frames": fr.get("kept_frames"),
        "events_per_sphere_per_cycle_median": statistics.median(epp) if epp else None,
        "events_per_sphere_per_cycle_max": max(epp) if epp else None,
        "events_per_sphere_per_cycle_mean": statistics.mean(epp) if epp else None,
        "events_per_sphere_odd_cycles_mean": statistics.mean(epp[0::2]) if epp else None,
        "events_per_sphere_even_cycles_mean": statistics.mean(epp[1::2]) if len(epp) > 1 else None,
        "summary": ref(s / "summary.json"),
    })
first_log = (loop / (new[0].name + ".log")) if new else None
res = {
    "experiment_id": "E0292",
    "made_at": datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
    "made_by": "tools/l0015_e0292_check.py",
    "job_record": ref(jobrec),
    "loop_dir": str(loop),
    "steps_before_first": len(before),
    "steps_before_first_all_completed": all(
        json.load(open(p / "summary.json")).get("outcome") == "completed" for p in before),
    "first_new_step": new[0].name if new else None,
    "new_steps": len(rows),
    "new_steps_completed": sum(r["outcome"] == "completed" for r in rows),
    "lowest_gamma_reached": min((r["gamma"] for r in rows), default=None),
    "any_energy_gain": any((r["energy_gains"] or 0) > 0 for r in rows),
    "any_audit_failure": any(r["audit_failures"] or not r["audit_cycles_all_pass"] for r in rows),
    "all_new_steps_keep_snapshots": all((r["fields_kept"] or 0) > 0 and r["kept_frames"] == [0, 8, 16, 24] for r in rows),
    "new_steps_cpu_hours_total": round(sum(r["cpu_hours"] for r in rows), 3),
    "steps": rows,
}
pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
pathlib.Path(out).write_text(json.dumps(res, indent=1) + "\n")
print(json.dumps({k: v for k, v in res.items() if k != "steps"}, indent=1))
for r in rows:
    print(r["step"], r["outcome"], r["cycles_completed"], r["cpu_hours"], r["fields_kept"], r["kept_frames"],
          r["slow_episodes"], r["energy_gains"], r["events_per_sphere_per_cycle_median"])

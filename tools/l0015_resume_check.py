"""Did each continuation resume from its save? Compares the running step's summary.json
in a continuation's mirror with the values recorded at the 7-day limit.

Usage: uv run python tools/l0015_resume_check.py OUT LIMIT.json MIRROR_E0291 OLDJOB=NEWJOB ...

LIMIT.json is an output of tools/l0015_limit_check.py. A continuation resumed from its
save if its running step is the same step folder, and its step CPU, saves inside the
cycle and cycles completed are at least the limit values (the engine carries them on
from summary.json on --resume); a fresh start would show CPU near zero. Also reports the
slow stretches recorded since the limit, the furthest phase they reached, energy gains
and audit failures.
"""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def fileref(p):
    b = Path(p).read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def main(out, limit_file, mirror, pairs):
    lim = {r["job"]: r for r in json.load(open(limit_file))["loops"]}
    rows = []
    for pair in pairs:
        old, new = pair.split("=")
        L = lim[old]
        loop = Path(mirror) / f"hatteras-{new}" / "out" / "loop"
        steps = sorted(p for p in loop.iterdir() if p.is_dir() and p.name.startswith("step-"))
        step = steps[-1]
        sp = step / "summary.json"
        row = {"f_star": L["f_star"], "old_job": old, "new_job": new, "step": step.name,
               "same_step_as_limit": step.name == L["step"]}
        if not sp.exists():
            row["summary"] = None
            rows.append(row)
            continue
        s = json.load(open(sp))
        cpu_h = s.get("cpu_seconds", 0) / 3600
        st = s.get("slow_episodes") or []
        n_lim = L.get("slow_stretches") or 0
        new_st = st[n_lim:] if step.name == L["step"] else st
        mt = datetime.fromtimestamp(sp.stat().st_mtime, timezone.utc)
        row.update({
            "outcome": s.get("outcome"),
            "cycles_completed_in_step": s.get("cycles_completed"),
            "cycles_at_limit": L["cycles_completed_in_step"],
            "step_cpu_h": round(cpu_h, 3),
            "step_cpu_h_at_limit": L["step_cpu_h_at_last_write"],
            "cpu_h_since_resume": round(cpu_h - L["step_cpu_h_at_last_write"], 3)
            if step.name == L["step"] else None,
            "saves_inside_cycle": s.get("checkpoints_inside_cycle"),
            "saves_at_limit": L["saves_inside_cycle"],
            "slow_stretches": len(st),
            "slow_stretches_since_limit": len(new_st),
            "furthest_phase_since_limit": max((x.get("reached_phase") or x.get("end_phase") or 0)
                                              for x in new_st) if new_st else None,
            "energy_gains": s.get("energy_gains", 0),
            "audit_failures": s.get("audit_failures", 0),
            "summary_mtime": mt.isoformat(timespec="seconds"),
            "summary_file": fileref(sp),
        })
        if step.name == L["step"]:
            row["resumed_from_save"] = (cpu_h >= L["step_cpu_h_at_last_write"]
                                       and (s.get("checkpoints_inside_cycle") or 0) >= L["saves_inside_cycle"]
                                       and (s.get("cycles_completed") or 0) >= L["cycles_completed_in_step"])
        else:
            row["resumed_from_save"] = "moved on to a later step; resume of the limit step shown by its completion"
            prev = loop / L["step"] / "summary.json"
            if prev.exists():
                p = json.load(open(prev))
                row["limit_step_outcome"] = p.get("outcome")
                row["limit_step_cpu_h"] = round(p.get("cpu_seconds", 0) / 3600, 3)
                row["limit_step_cycles"] = p.get("cycles_completed")
        if "restarted_cycle_own_cpu_h" in L and step.name == L["step"]:
            row["restarted_cycle_own_cpu_h"] = round(cpu_h - L["own_cpu_offset_h"], 2)
            row["headroom_to_300h_h"] = round(300 - row["restarted_cycle_own_cpu_h"], 2)
        rows.append(row)
    res = {"experiment_id": "E0291", "made_by": "tools/l0015_resume_check.py",
           "what": "whether each continuation resumed from its save at the 7-day limit, and where it stands",
           "at": datetime.now(timezone.utc).isoformat(timespec="seconds"),
           "limit_file": fileref(limit_file), "loops": rows}
    Path(out).parent.mkdir(parents=True, exist_ok=True)
    json.dump(res, open(out, "w"), indent=1)
    for r in rows:
        print({k: r.get(k) for k in ("f_star", "new_job", "step", "resumed_from_save", "cycles_completed_in_step",
                                     "cpu_h_since_resume", "saves_inside_cycle", "saves_at_limit",
                                     "slow_stretches_since_limit", "furthest_phase_since_limit",
                                     "restarted_cycle_own_cpu_h", "summary_mtime", "energy_gains", "audit_failures")})


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3], sys.argv[4:])

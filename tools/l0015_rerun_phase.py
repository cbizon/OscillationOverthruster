"""Where the long Gamma 4.6 cycles stand, from the engine's slow-stretch records.

Usage: uv run python tools/l0015_rerun_phase.py OUT MIRROR_E0291 [PREV.json]

For each loop given below, reads the running step's summary.json in the mirror and
reports: the number of slow stretches (runs of chunks whose simulated time advanced
less than 1e-6 of a cycle), the CPU they took, the share of the step's CPU since the
previous check (PREV, an earlier output of this script or rerun-phase-20261211.json)
that went into new stretches, the furthest phase any stretch reached (a lower bound on
where the cycle is: the summary has no field for the current phase), and the tiny
collisions in the stretches split into plate and sphere-sphere.
Phase 0 is the plate at its middle height going up (plate height = A sin(2 pi phase)),
so 0.75 is its lowest point and 0.75-1.0 is the plate below the middle, rising.
"""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

# Continuations from Dec 14 20:16-20:41Z (7-day limit). f* 0.50's 4.6 up froze and was
# skipped (E0295), so it is no longer read here.
LOOPS = {0.38: ("176506", "step-084-g4.6"), 0.44: ("176504", "step-084-g4.6"),
         0.3: ("176510", "step-084-g4.6")}


def fileref(p):
    b = Path(p).read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def main(out, mirror, prev=None):
    prev_rows = {}
    if prev:
        for r in json.load(open(prev))["rows"]:
            prev_rows[r["f_star"]] = r
    rows = []
    for f, (job, step) in LOOPS.items():
        p = Path(mirror) / f"hatteras-{job}" / "out" / "loop" / step / "summary.json"
        s = json.load(open(p))
        eps = s.get("slow_episodes", [])
        cpu_h = s["cpu_seconds"] / 3600
        st_cpu = sum(e["cpu_seconds"] for e in eps) / 3600
        row = {"f_star": f, "job": job, "summary": fileref(p),
               "cycles_completed": s["cycles_completed"],
               "step_cpu_h_now": round(cpu_h, 3),
               "slow_stretches": len(eps),
               "cpu_h_in_stretches": round(st_cpu, 3)}
        if eps:
            last = max(eps, key=lambda e: (e["reached_cycle"], e["reached_phase"]))
            row.update({
                "cycle_index_of_stretches": sorted({e["start_cycle"] for e in eps}),
                "first_stretch_start_phase": round(min(e["start_phase"] for e in eps), 6),
                "furthest_phase_reached": round(last["reached_phase"], 6),
                "furthest_phase_cycle_index": last["reached_cycle"],
                "stretch_open_at_read": "end_phase" not in eps[-1],
                "tiny_plate_collisions": sum(e.get("tiny_plate_collisions", 0) for e in eps),
                "tiny_pair_collisions": sum(e.get("tiny_pair_collisions", 0) for e in eps)})
        pr = prev_rows.get(f)
        if pr:
            d_cpu = cpu_h - pr["step_cpu_h_now"]
            d_st = st_cpu - pr.get("cpu_h_in_stretches", 0.0)
            row["since_previous_check"] = {
                "step_cpu_h": round(d_cpu, 3),
                "new_stretches": len(eps) - pr.get("slow_stretches", 0),
                "stretch_cpu_h": round(d_st, 3),
                "stretch_share_of_cpu": round(d_st / d_cpu, 4) if d_cpu > 0 else None}
        rows.append(row)
    res = {"experiment_id": "E0291",
           "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%MZ"),
           "what": __doc__.strip().splitlines()[0],
           "how": "tools/l0015_rerun_phase.py; cycle index counts from 0 (1 = second cycle); "
                  "furthest_phase_reached is a lower bound on the cycle's current phase",
           "previous": fileref(prev) if prev else None,
           "rows": rows}
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    for r in rows:
        print(r["f_star"], r["cycles_completed"], r["step_cpu_h_now"], r["slow_stretches"],
              r["cpu_h_in_stretches"], r.get("furthest_phase_reached"),
              r.get("tiny_plate_collisions"), r.get("tiny_pair_collisions"),
              r.get("since_previous_check"))


if __name__ == "__main__":
    main(*sys.argv[1:])

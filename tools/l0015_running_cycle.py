"""Collisions per sphere in a step's unfinished (running) cycle, kept apart from its finished cycles.

usage: uv run python tools/l0015_running_cycle.py OUT LABEL=SUMMARY,AUDIT,PREV_SUMMARY [...]

The summary's events_per_particle_cycle times cycles_completed is not the step's own
total: the engine carries its counters in the checkpoint from step to step, so that
product is the previous step's product plus this step's own events (checked on the
completed steps in evidence/E0291/f027-cycles-20261219.json). So

    running cycle = summary product - sum of this step's audit (finished cycles)
                    - previous step's summary product.

PREV_SUMMARY is the summary.json of the step the running step started from (for a
loop that skipped a step, the step it restarted from). Also writes the energy figures
per finished cycle from the audit (energy change, plate work, sphere-sphere loss).
"""
import hashlib
import json
import sys
from datetime import datetime, timezone
from pathlib import Path


def ref(p):
    b = Path(p).read_bytes()
    return {"path": str(p), "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


def product(s):
    return s["events_per_particle_cycle"] * s["cycles_completed"]


def main(out, specs):
    rows = []
    for spec in specs:
        label, paths = spec.split("=", 1)
        sp, ap, pp = paths.split(",")
        s = json.loads(Path(sp).read_text())
        a = json.loads(Path(ap).read_text())
        p = json.loads(Path(pp).read_text())
        finished = [c["events_per_particle"] for c in a]
        running = product(s) - sum(finished) - product(p)
        dear = [x for x in finished if x > 100000]
        rows.append({
            "label": label,
            "summary": ref(sp), "audit": ref(ap), "previous_step_summary": ref(pp),
            "gamma": s["gamma"], "f_star": s["f_star"], "outcome": s["outcome"],
            "step_cpu_h": round(s["cpu_seconds"] / 3600, 3),
            "cycles_completed": s["cycles_completed"],
            "summary_product": round(product(s), 1),
            "previous_step_product": round(product(p), 1),
            "finished_cycles_sum": round(sum(finished), 1),
            "running_cycle_index_1based": s["cycles_completed"] + 1,
            "running_cycle_events_per_particle_so_far": round(running, 1),
            "finished_dear_cycles_events_per_particle": [round(x) for x in dear],
            "per_finished_cycle": [{
                "cycle": c["cycle"],
                "events_per_particle": round(c["events_per_particle"], 1),
                "energy_change": round(c["energy_change"], 1),
                "plate_work": round(c["plate_work"], 1),
                "pair_dissipation": round(c["pair_dissipation"], 1),
                "passes": c["passes"],
            } for c in a],
        })
    res = {
        "what": "collisions per sphere in each step's running cycle, apart from its finished cycles",
        "made_by": "tools/l0015_running_cycle.py",
        "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "rule": "running = summary events_per_particle_cycle*cycles_completed - own audit sum - previous step's product",
        "rows": rows,
    }
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    for r in rows:
        print(r["label"], r["cycles_completed"], r["step_cpu_h"], round(r["running_cycle_events_per_particle_so_far"]))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:])

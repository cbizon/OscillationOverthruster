"""Per-cycle work of chosen Gamma steps of one loop, from the mirror's audit.json.

usage: python3 tools/l0029_step_cycles.py OUT.json JOB_DIR STEP [STEP ...]

JOB_DIR is a mirror folder (e.g. .../mirror/E0294/hatteras-180596); STEP a
step folder name under out/loop (e.g. step-127-g4.65).  For each step: events
per sphere, spring contacts made and hard pair collisions in every finished
cycle; the loops alternate costly and cheap cycles, so the costly cycles (the
parity with more events) are summarised apart: their first three and last
three means, and last-three over first-three.  This is work done, a stand-in
for how much the layer moves; it is not the pattern (band variance needs the
height fields, which stay on Hatteras until the job ends).
"""
import json
import os
import sys


def mean(x):
    return sum(x) / len(x) if x else None


def main(out, job_dir, steps):
    rows = []
    for step in steps:
        a = json.load(open(os.path.join(job_dir, "out", "loop", step, "audit.json")))
        ev = [c["events_per_particle"] for c in a]
        sp = [c["springs_made"] for c in a]
        hp = [c["hard_pair"] for c in a]
        par = 0 if mean(ev[0::2]) >= mean(ev[1::2] or [0]) else 1
        cev, csp = ev[par::2], sp[par::2]
        first, last = csp[:3], csp[-3:]
        rows.append({
            "step": step, "cycles": len(a), "costly_parity_first_cycle_index": par,
            "events_per_sphere": [round(x, 1) for x in ev],
            "springs_made": sp, "hard_pair": hp,
            "costly_events_first3_last3": [round(mean(cev[:3]), 1), round(mean(cev[-3:]), 1)],
            "costly_springs_first3_last3": [round(mean(first)), round(mean(last))],
            "costly_springs_last3_over_first3": round(mean(last) / mean(first), 3),
            "costly_springs_min_max": [min(csp), max(csp)],
        })
    json.dump({"method": __doc__.strip(), "job_dir": job_dir, "rows": rows},
              open(out, "w"), indent=1)
    for r in rows:
        print(r["step"], r["cycles"], r["costly_events_first3_last3"],
              r["costly_springs_first3_last3"], r["costly_springs_last3_over_first3"],
              r["costly_springs_min_max"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2], sys.argv[3:])

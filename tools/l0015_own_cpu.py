"""Own CPU of the restarted Gamma 4.6 cycles, from a tools/l0015_rerun_phase.py reading.

usage: uv run python tools/l0015_own_cpu.py OUT PHASE.json F=OFFSET_H [F=OFFSET_H ...]

Own CPU = step CPU in the reading minus the offset (the CPU already in the summary
the restarted cycle resumed from; offsets as in tools/l0015_rerun_cost.py and
lines/L0015/progress.md). Also the CPU-hours left before the 300 CPU-hour mark of
E0288's first prediction, and the furthest phase reached (a lower bound).
"""
import hashlib
import json
import sys
from pathlib import Path

LIMIT_H = 300.0


def main(out, phase, *pairs):
    p = json.loads(Path(phase).read_text())
    offs = {float(k): float(v) for k, v in (x.split("=") for x in pairs)}
    rows = []
    for r in p["rows"]:
        if r["f_star"] not in offs:
            continue
        own = r["step_cpu_h_now"] - offs[r["f_star"]]
        rows.append({"f_star": r["f_star"], "step_cpu_h": r["step_cpu_h_now"],
                     "offset_h": offs[r["f_star"]], "own_cpu_h": round(own, 3),
                     "h_left_to_300": round(LIMIT_H - own, 3),
                     "furthest_phase_reached": r["furthest_phase_reached"],
                     "cycles_completed": r["cycles_completed"]})
    res = {"what": "Own CPU of the restarted Gamma 4.6 cycles", "made_by": "tools/l0015_own_cpu.py",
           "reading": {"path": phase, "sha256": hashlib.sha256(Path(phase).read_bytes()).hexdigest(),
                       "at": p.get("at")},
           "rows": rows}
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    for r in rows:
        print(r)


if __name__ == "__main__":
    main(*sys.argv[1:])

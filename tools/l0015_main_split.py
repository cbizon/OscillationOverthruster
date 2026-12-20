"""Split the 3D steps whose summary names engine branch 'main' by the friction actually used.

Usage: uv run python tools/l0015_main_split.py OUT MIRROR

Answers the checker's Dec 20 finding 1 for L0015: tools/l0015_stop_kinds.py grouped steps by
engine branch and took the branch to tell the friction, but the width-200 friction-off loops
(E0149, resumed from E0074, registered with friction zero) also report branch 'main'. Their
summaries carry no friction field, so friction is told by the experiment that ran them, read
from its registration: E0076 is the unmodified baseline with friction, E0149 friction-off.
Counts DISTINCT finished steps (same key as tools/l0015_stop_kinds.py) per experiment and
Gamma band (below / at or above 4.5), split by how they ended.
"""
import json
import sys
from datetime import datetime, timezone
from pathlib import Path

FRICTION = {"E0076": "friction on (unmodified baseline, E0076 registration)",
            "E0149": "friction off (E0149 registration: E0074's arguments, friction zero)"}
ERR = "sphere pair overlaps"


def main(out, mirror):
    mirror = Path(mirror)
    distinct = {}
    for sp in sorted(mirror.rglob("summary.json")):
        try:
            s = json.loads(sp.read_text())
        except (ValueError, OSError):
            continue
        if not isinstance(s, dict) or s.get("outcome") in (None, "running") or s.get("dim") != 3:
            continue
        eng = s.get("engine") if isinstance(s.get("engine"), dict) else {}
        if eng.get("branch") != "main":
            continue
        exp = sp.relative_to(mirror).parts[0]
        band = "Gamma>=4.5" if float(s.get("gamma") or 0) >= 4.5 else "Gamma<4.5"
        dk = (round(float(s.get("gamma") or 0), 4), s.get("f_star"), s.get("particle_count"), s.get("width"),
              s.get("cycles_completed"), round(float(s.get("cpu_seconds") or 0), 3), s.get("outcome"),
              s.get("error"), s.get("frozen_phase", s.get("failure_phase")))
        distinct.setdefault((exp, band), set()).add(dk)
    table = {}
    for (exp, band), v in sorted(distinct.items()):
        kinds = {}
        for d in v:
            k = "overlap" if d[7] == ERR else d[6]
            kinds[k] = kinds.get(k, 0) + 1
        stops = sum(n for k, n in kinds.items() if k != "completed")
        table[f"{exp}|{band}"] = {"friction": FRICTION.get(exp, "unknown"), "finished_steps": len(v),
                                  "by_outcome": dict(sorted(kinds.items())), "stopped": stops,
                                  "gamma_range": [min(d[0] for d in v), max(d[0] for d in v)],
                                  "sizes": sorted({f"N={d[2]} W={d[3]}" for d in v})}
    res = {"what": "3D steps reporting engine branch 'main', split by experiment (hence friction) and Gamma band",
           "made_by": "tools/l0015_main_split.py",
           "at": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
           "mirror": str(mirror), "table": table}
    Path(out).write_text(json.dumps(res, indent=1) + "\n")
    for k, v in table.items():
        print(k, v)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])

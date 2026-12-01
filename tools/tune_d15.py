"""L0020, E0183: which state each grapenuts run reaches at Gamma 3.5, f* 0.3, depth 15.

Reads a tune_judge.py output, takes every completed run at that condition,
fetches its quantities.npz and measures with the referee's bulk.measure
(cycles 20 to 120, period 2) the mean horizontal kinetic energy and layer
thickness. Hot state: horizontal kinetic energy above 2.6; cool: below 2.2
(the thresholds E0183 registered).

    uv run --frozen python tools/tune_d15.py evidence/L0020-judge-2026-12-01.json --out evidence/E0183-results.json
"""

import argparse
import json
from collections import defaultdict
from pathlib import Path

from tune_judge import fetch, file_record, load_bulk


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("judge", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    bulk = load_bulk()
    rows = []
    for r in json.loads(args.judge.read_text())["rows"]:
        c = r["cond"]
        if (r["dim"], c["gamma"], c["f_star"], c["depth"]) != (2, 3.5, 0.3, 15.0):
            continue
        if r.get("run", {}).get("outcome") != "completed" or not r.get("artifact"):
            continue
        q = fetch(r["artifact"], "out/run")
        m = bulk.measure(q, 20, 100, 2)
        ke, th = m["quantities"]["ke_horizontal"]["mean"], m["quantities"]["thickness"]["mean"]
        rows.append(dict(experiment=r["experiment"], job=r["job"], artifact=r["artifact"], seed=r["seed"],
                         stiffness=r["stiffness"], steps=r["steps"], ke_horizontal=ke, thickness=th,
                         state="hot" if ke > 2.6 else "cool" if ke < 2.2 else "between",
                         input=file_record(q)))
        print(rows[-1]["stiffness"], rows[-1]["steps"], rows[-1]["seed"], round(ke, 2), round(th, 2), rows[-1]["state"])
    tally = defaultdict(lambda: dict(hot=0, cool=0, between=0))
    for r in rows:
        tally["%g/%g" % (r["stiffness"], r["steps"])][r["state"]] += 1
    args.out.write_text(json.dumps(dict(tool="tools/tune_d15.py", condition="2D Gamma 3.5 f* 0.3 depth 15",
                                        tally=tally, rows=rows), indent=1) + "\n")
    print(json.dumps(tally))


if __name__ == "__main__":
    main()

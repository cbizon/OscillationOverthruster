"""L0020 tuning: bulk means at conditions with no baseline, per setting.

Where neither sequel's engine nor the 1998 C code completes a condition
(2D Gamma 3.5 depth 15, the 2D Gamma 5 conditions, the 3D 2400-sphere case),
the bulk rule cannot be applied. Chris asked to show how the result moves with
the two knobs there. For every finished 120-cycle run in a judge file
(tools/tune_judge.py) with no baseline, this measures the seven bulk means
(referee bulk.py measure, cycles 20 to 120) and writes them with the input
file's path, size and SHA-256.

    uv run python tools/tune_trend.py evidence/E0168-E0174-judge.json --out evidence/L0020-no-baseline-trend.json
"""

import argparse
import json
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
        run = r.get("run") or {}
        if r.get("bulk_passes") is not None or run.get("outcome") != "completed" or run.get("cycles") != 120:
            continue
        if not r.get("artifact"):
            continue
        path = fetch(r["artifact"], "out/run")
        q = bulk.measure(path, 20, 100, 2)["quantities"]
        rows.append(dict(experiment=r["experiment"], job=r["job"], artifact=r["artifact"], dim=r["dim"],
                         cond=r["cond"], seed=r["seed"], stiffness=r["stiffness"], steps=r["steps"],
                         means={k: v["mean"] for k, v in q.items()}, input=file_record(path)))
        print(r["job"], r["cond"], r["seed"], r["stiffness"], r["steps"], flush=True)
    args.out.write_text(json.dumps(dict(tool="tools/tune_trend.py", judge=str(args.judge), rows=rows),
                                   indent=1) + "\n")


if __name__ == "__main__":
    main()

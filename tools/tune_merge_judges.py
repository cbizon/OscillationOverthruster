"""L0020: merge tune_judge.py outputs; rows of an experiment in a later file replace that experiment's rows in earlier ones.

    uv run --frozen python tools/tune_merge_judges.py BASE.json NEWER.json [...] --out evidence/L0020-judge-<date>.json
"""

import argparse
import json
from pathlib import Path


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+", type=Path)
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    rows, order = {}, []
    for f in a.files:
        d = json.loads(f.read_text())
        by = {}
        for r in d["rows"]:
            by.setdefault(r["experiment"], []).append(r)
        for e, rs in by.items():
            if e not in rows:
                order.append(e)
            rows[e] = (f, rs)
    out = dict(experiments=order,
               tool="tools/tune_merge_judges.py " + " ".join(str(f) for f in a.files) + "; rows: " +
                    ", ".join(f"{e} from {rows[e][0]}" for e in order),
               rows=[r for e in order for r in rows[e][1]])
    a.out.write_text(json.dumps(out, indent=1) + "\n")
    print(out["tool"], len(out["rows"]), "rows")


if __name__ == "__main__":
    main()

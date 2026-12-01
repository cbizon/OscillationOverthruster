"""L0020: bulk judge of grapenuts at 60,000 spheres in 3D against sequel's engine.

Gamma 6, f* 0.84 (N 60000, L 100, depth 5.42): the engine's 1,020-cycle run
(E0179, A0706) gives the referee's 10-block baseline (bulk.py baseline from
cycle 20, 100-cycle blocks, period 2); grapenuts at stiffness 1e8 with 20
kicks (E0178, A0663) is measured over cycles 20 to 120 and judged with
bulk.py judge, as tools/tune_judge.py does for the 2D grid.

    uv run --frozen python tools/tune_judge_60k.py --out evidence/E0178-E0179-g6-judge.json
"""

import argparse
import json
from pathlib import Path

from tune_judge import fetch, file_record, load_bulk


def drift(m):
    return {k: {f: v[f] for f in ("mean", "trend", "trend_se", "drifting")} for k, v in m["quantities"].items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--baseline", default="A0706")
    ap.add_argument("--run", default="A0663")
    ap.add_argument("--from-cycle", type=int, default=20, help="start of the measured window, also of the baseline blocks")
    ap.add_argument("--cycles", type=int, default=100, help="window length, also the baseline block length")
    ap.add_argument("--code", default="grapenuts tune 8ae75b5, stiffness 1e8, 20 kicks")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    bulk = load_bulk()
    bpath = fetch(args.baseline, "out/run")
    qpath = fetch(args.run, "out/run")
    base = bulk.baseline(bpath, args.from_cycle, args.cycles, 10, 2)
    meas = bulk.measure(qpath, args.from_cycle, args.cycles, 2)
    bmeas = bulk.measure(bpath, args.from_cycle, args.cycles, 2)
    verdict = bulk.judge(base, meas)
    out = dict(tool="tools/tune_judge_60k.py", condition=dict(dim=3, gamma=6.0, f_star=0.84, N=60000, L=100,
                                                              depth=5.42),
               baseline=dict(artifact=args.baseline, blocks=base["blocks"], threshold=base["threshold"]),
               run=dict(artifact=args.run, code=args.code), window=dict(from_cycle=args.from_cycle, cycles=args.cycles),
               run_drift=drift(meas), baseline_drift_same_window=drift(bmeas),
               inputs=[file_record(bpath), file_record(qpath)],
               bulk_passes=all(v["passes"] for v in verdict.values()),
               worst_sigmas=max(abs(v["sigmas"]) for v in verdict.values()), quantities=verdict)
    args.out.write_text(json.dumps(out, indent=1, default=float) + "\n")
    for k, v in verdict.items():
        print(k, v)
    print("passes", out["bulk_passes"], "worst", out["worst_sigmas"])


if __name__ == "__main__":
    main()

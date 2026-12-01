"""L0020, E0184: seed scatter of the referee bulk rule at one condition.

Each E0184 job loops over seeds ("for s in 4 5 6; do ... --seed $s ...
--outdir $ROBOROBO_OUT/run_s$s") for one code and setting: sequel's
unmodified engine, or grapenuts at a stiffness and kicks per contact time.
For every run this fetches out/run_s<seed>/quantities.npz and judges it as
tools/tune_judge.py does (referee bulk.py baseline from cycle 20 in 100-cycle
blocks, 10 blocks; measure cycles 20 to 120; judge), against the baseline
given (default A0143, engine seed 1 at Gamma 3.5 f* 0.5 depth 5). Then per
setting: runs beyond the limit, and the spread across runs of each
quantity's offset in block deviations.

    uv run --frozen python tools/tune_scatter.py E0184 --out evidence/E0184-results.json
"""

import argparse
import json
import re
import statistics
from pathlib import Path

from tune_judge import HERE, fetch, file_record, load_bulk


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("experiment")
    ap.add_argument("--baseline", default="A0143:out/run")
    ap.add_argument("--extra-judge", type=Path, default=HERE / "evidence" / "E0168-E0174-E0183-judge.json",
                    help="earlier judged runs at the same condition, included in the per-setting tallies")
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    bulk = load_bulk()
    art, _, inner = args.baseline.partition(":")
    bpath = fetch(art, inner)
    base = bulk.baseline(bpath, 20, 100, 10, 2)
    rows = []
    for f in sorted((HERE / "evidence" / args.experiment).glob("hatteras-*.json")):
        rec = json.loads(f.read_text())
        cmd = rec["command"][2]
        seeds = re.search(r"for s in ([\d ]+);", cmd).group(1).split()
        if "--engine" in cmd:
            setting = "engine"
        else:
            k = re.search(r"--stiffness (\S+)", cmd).group(1)
            s = re.search(r"--steps-per-contact (\S+)", cmd).group(1)
            setting = f"{float(k):.0e}/{float(s):g}"
        for seed in seeds:
            row = dict(job=f.stem, artifact=rec.get("artifact_id"), state=rec.get("state"),
                       setting=setting, seed=int(seed), source=args.experiment)
            if rec.get("state") == "COMPLETED" and rec.get("artifact_id"):
                try:
                    q = fetch(rec["artifact_id"], f"out/run_s{seed}")
                    meas = bulk.measure(q, 20, 100, 2)
                    v = bulk.judge(base, meas)
                    row.update(input=file_record(q), passes=all(x["passes"] for x in v.values()),
                               sigmas={k2: x["sigmas"] for k2, x in v.items()})
                except Exception as exc:  # a run that did not finish 120 cycles
                    row.update(error=str(exc)[:300])
            rows.append(row)
            print(setting, seed, row.get("passes"), row.get("error", ""), flush=True)
    if args.extra_judge and args.extra_judge.exists():
        for r in json.loads(args.extra_judge.read_text())["rows"]:
            if r.get("bulk_passes") is None or r["cond"] != dict(gamma=3.5, f_star=0.5, depth=5.0):
                continue
            rows.append(dict(job=r["job"], artifact=r["artifact"], seed=r["seed"], source=r["experiment"],
                             setting=f"{r['stiffness']:.0e}/{r['steps']:g}", passes=r["bulk_passes"],
                             sigmas={k2: x["sigmas"] for k2, x in r["quantities"].items()}))
    table = {}
    for setting in sorted({r["setting"] for r in rows}):
        rs = [r for r in rows if r["setting"] == setting and "sigmas" in r]
        if not rs:
            continue
        qs = list(rs[0]["sigmas"])
        table[setting] = dict(
            runs=len(rs), fails=sum(not r["passes"] for r in rs),
            new_runs=sum(r["source"] == args.experiment for r in rs),
            new_fails=sum(r["source"] == args.experiment and not r["passes"] for r in rs),
            worst=max(max(abs(x) for x in r["sigmas"].values()) for r in rs),
            spread={k2: statistics.stdev([r["sigmas"][k2] for r in rs]) if len(rs) > 1 else None for k2 in qs},
            mean={k2: statistics.mean([r["sigmas"][k2] for r in rs]) for k2 in qs})
    args.out.write_text(json.dumps(dict(tool="tools/tune_scatter.py", experiment=args.experiment,
                                        baseline=dict(artifact=art, input=file_record(bpath),
                                                      threshold=base["threshold"], blocks=base["blocks"]),
                                        table=table, rows=rows), indent=1, default=float) + "\n")


if __name__ == "__main__":
    main()

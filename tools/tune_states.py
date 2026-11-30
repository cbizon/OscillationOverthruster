"""L0020, E0175: which lasting state each fresh start reaches at Gamma 3.5, f* 0.3, depth 10.

For each finished job of the given experiments (evidence/<E>/hatteras-*.json),
fetches out/run/quantities.npz from its artifact and measures, with the
referee's bulk.measure, the mean horizontal kinetic energy over cycles 20 to
120 (state: high above 1.5, low below 1.45, unclear otherwise) and its
10-cycle means. Jobs that did not complete 120 cycles are listed with their
outcome and no state. Extra earlier runs can be added with
--extra code,seed,ARTIFACT[:folder].

    uv run python tools/tune_states.py E0175 --extra ... --out evidence/E0175-results.json
"""

import argparse
import json
import re
from pathlib import Path

from tune_judge import DATA, HERE, fetch, file_record, load_bulk


def state(ke):
    return "high" if ke > 1.5 else "low" if ke < 1.45 else "unclear"


def measure_run(bulk, artifact, inner):
    path = fetch(artifact, inner)
    whole = bulk.measure(path, 20, 100, 2)["quantities"]
    tens = [bulk.measure(path, c, 10, 2)["quantities"]["ke_horizontal"]["mean"]
            for c in range(20, 120, 10)]
    means = {k: v["mean"] for k, v in whole.items()}
    return dict(ke_horizontal=means["ke_horizontal"], state=state(means["ke_horizontal"]),
                ke_horizontal_10cycle=tens, bulk_means=means, input=file_record(path))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("experiments", nargs="+")
    ap.add_argument("--extra", action="append", default=[])
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    bulk = load_bulk()
    rows = []
    for e in args.experiments:
        for f in sorted((HERE / "evidence" / e).glob("hatteras-*.json")):
            rec = json.loads(f.read_text())
            cmd = rec["command"][2]
            code = "grapenuts" if "grapenuts" in cmd else "engine"
            seed = int(re.search(r"--seed (\d+)", cmd).group(1))
            row = dict(experiment=e, job=f.stem, code=code, seed=seed, slurm_state=rec.get("state"),
                       artifact=rec.get("artifact_id"), cpu_hours=rec.get("cpu_hours"))
            summ = DATA / "mirror" / e / f.stem / "out" / "run" / "summary.json"
            if summ.exists():
                s = json.loads(summ.read_text())
                row.update(outcome=s["outcome"], cycles=s["cycles_completed"],
                           slow_episodes=len(s["slow_episodes"]), summary=file_record(summ))
            if row.get("outcome") == "completed" and row.get("cycles") == 120:
                row.update(measure_run(bulk, rec["artifact_id"], "out/run"))
            rows.append(row)
            print(row["job"], code, seed, row.get("outcome"), row.get("cycles"),
                  row.get("ke_horizontal"), row.get("state"), flush=True)
    for spec in args.extra:
        code, seed, art = spec.split(",")
        a, _, inner = art.partition(":")
        row = dict(experiment="earlier", code=code, seed=int(seed), artifact=a, outcome="completed")
        row.update(measure_run(bulk, a, inner or "out/run"))
        rows.append(row)
        print("extra", code, seed, row["ke_horizontal"], row["state"], flush=True)
    counts = {}
    for r in rows:
        if "state" in r:
            c = counts.setdefault(r["code"], dict(low=0, high=0, unclear=0))
            c[r["state"]] += 1
    out = dict(tool="tools/tune_states.py", experiments=args.experiments, extra=args.extra,
               counts=counts, rows=rows)
    try:
        from scipy.stats import fisher_exact
        g, en = counts.get("grapenuts"), counts.get("engine")
        if g and en:
            table = [[g["low"], g["high"]], [en["low"], en["high"]]]
            out["fisher_two_sided"] = dict(table_low_high=table,
                                           p=float(fisher_exact(table)[1]))
    except ImportError:
        pass
    args.out.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps(out["counts"]), out.get("fisher_two_sided"))


if __name__ == "__main__":
    main()

"""L0020: CPU cost of one seed of every check, per setting, from recorded evidence.

2D grid + 2400-sphere case: CPU hours per grid seed (sum over the 13 conditions
of the mean over seeds of each run's CPU seconds, as tools/tune_tables.py) from a judge file. 60,000 spheres: CPU seconds per cycle x 120
cycles, mean over seeds, from the collected run files. Also the 2D CPU per
cycle of 1e10/20 against sequel's engine at the conditions where the engine
runs.

    uv run --frozen python tools/tune_cost_summary.py --out evidence/L0020-cost-summary-2026-12-03.json
"""

import argparse
import json
import statistics as st
from collections import defaultdict
from pathlib import Path

EV = Path(__file__).resolve().parent.parent / "evidence"


def baseline_cpu(artifact):
    """CPU seconds per cycle of a baseline engine run, from its job record's mirrored summary (as tune_tables.py)."""
    for rec in EV.glob("*/hatteras-*.json"):
        r = json.loads(rec.read_text())
        if r.get("artifact_id") == artifact:
            s = Path(r["mirror"]) / "out" / "run" / "summary.json"
            if s.exists():
                d = json.loads(s.read_text())
                return d["cpu_seconds"] / d["cycles_completed"]
    return None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--judge", type=Path, default=EV / "L0020-judge-2026-12-03.json")
    ap.add_argument("--runs", nargs="*", type=Path, default=[EV / "E0213-results.json", EV / "E0217-g6-results.json",
                                                            EV / "L0020-collect-2026-12-03.json",
                                                            EV / "E0229-results.json"])
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    rows = json.loads(a.judge.read_text())["rows"]
    grid = defaultdict(lambda: defaultdict(list))   # setting -> condition -> run CPU seconds (as tune_tables.py)
    engine2d = {}
    per_cycle_2d = defaultdict(list)
    for r in rows:
        if r.get("stiffness") is None:
            continue
        run = r.get("run") or {}
        k = f"{r['stiffness']:.0e}/{r['steps']:.0f}"
        c = r["cond"]
        if run.get("outcome") == "completed" and run.get("cpu_seconds"):
            grid[k][(c["gamma"], c["f_star"], c["depth"], r.get("dim"))].append(run["cpu_seconds"])
        if r.get("baseline") and run.get("cpu_seconds") and k == "1e+10/20":
            name = f"Gamma {c['gamma']:g}, f* {c['f_star']:g}, depth {c['depth']:g}"
            per_cycle_2d[name].append(run["cpu_seconds"] / run["cycles"])
            b = r["baseline"]
            if isinstance(b, dict) and b.get("artifact") and name not in engine2d:
                engine2d[name] = baseline_cpu(b["artifact"])
    grid_mean = {k: sum(st.mean(x) for x in v.values()) / 3600 for k, v in grid.items()}
    runs = []
    for f in a.runs:
        runs += json.loads(f.read_text())["runs"]
    big = defaultdict(list)
    for r in runs:
        if r.get("outcome") == "completed" and (r.get("particle_count") in (None, 60000)):
            key = "engine" if r["code"] == "engine" else f"{r['stiffness']:.0e}/{r['kicks']:.0f}"
            big[(key, r["gamma"])].append(r["cpu_seconds_per_cycle"])
    big_hours = {f"{k} Gamma {g:g}": dict(per_cycle=v, cpu_hours_120_cycles=st.mean(v) * 120 / 3600)
                 for (k, g), v in big.items()}
    totals = {}
    for k in ("1e+10/20", "1e+10/320", "1e+08/20", "1e+08/10"):
        parts = {g: big_hours.get(f"{k} Gamma {g}") for g in (6, 3, 5)}
        totals[k] = dict(grid_seed_cpu_hours=grid_mean.get(k),
                         big_cpu_hours={g: (p["cpu_hours_120_cycles"] if p else None) for g, p in parts.items()},
                         total_cpu_hours=(grid_mean.get(k) or 0) + sum(p["cpu_hours_120_cycles"] for p in parts.values() if p),
                         complete=all(parts.values()))
    ratio_2d = {n: dict(engine=engine2d[n], grapenuts_1e10_20=st.mean(v), engine_over_grapenuts=engine2d[n] / st.mean(v),
                    grapenuts_over_engine=st.mean(v) / engine2d[n],
                    note="grapenuts side: mean over seeds; engine side: one baseline run")
                for n, v in per_cycle_2d.items() if engine2d.get(n)}
    out = dict(tool="tools/tune_cost_summary.py", judge=str(a.judge), runs=[str(f) for f in a.runs],
               grid_seed_cpu_hours=grid_mean, big_runs=big_hours, totals_one_seed=totals,
               per_cycle_2d_1e10_20=per_cycle_2d, engine_2d_per_cycle=engine2d,
               engine_over_grapenuts_2d_per_cycle=ratio_2d)
    a.out.write_text(json.dumps(out, indent=1) + "\n")
    print(json.dumps(totals, indent=1))
    print(json.dumps({k: round(v["grapenuts_over_engine"], 2) for k, v in ratio_2d.items()}))


if __name__ == "__main__":
    main()

"""Bulk-judge Hatteras runs of one experiment over a chosen 100-cycle window
against one or more 10-block baselines (baseline.json files), and write the
10-cycle horizontal kinetic energy series. Used for E0171 (window 220-320,
continuations from ride v2's cycle 120) and E0172 (window 20-120, new seeds).

    uv run python tools/ride_window_judge.py EXPERIMENT FROM_CYCLE OUT.json \
        LABEL=BASELINE_JSON [LABEL=BASELINE_JSON ...]

Method runs: every job of EXPERIMENT (evidence/EXPERIMENT/hatteras-*.json)
with an artifact whose summary reports at least FROM_CYCLE + 100 cycles and
that wrote quantities.npz (jobs that write baseline.json are baselines, not
method runs, and are skipped).  If the environment variable RIDE_JUDGE_MATCH
is set (e.g. "--gamma 3.5 --fstar 0.3 --N 1000"), only jobs whose command
contains that text are judged, so an experiment that ran several conditions
is judged only at the baseline's own condition. The same referee/bulk.py measure and judge as
tools/ride_bulk_judge.py; captures from counters.json when present.
"""
import hashlib
import json
import shlex
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ride_bulk_judge import DATA, HERE, fetch, load_bulk  # noqa: E402


def engine_arg(cmd):
    """The argument after --engine in the job's command, exactly (None if absent).
    "." is this repository's own engine (unmodified); "../engine" is a method
    branch checked out beside it."""
    toks = shlex.split(cmd.split(";")[-1])
    return toks[toks.index("--engine") + 1] if "--engine" in toks else None


def main():
    exp, start, out = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3])
    bases = {}
    for arg in sys.argv[4:]:
        label, path = arg.split("=", 1)
        p = Path(path).expanduser()
        bases[label] = dict(path=str(p), sha256=hashlib.sha256(p.read_bytes()).hexdigest(),
                            base=json.loads(p.read_text()))
    bulk = load_bulk()
    import os
    match = os.environ.get("RIDE_JUDGE_MATCH")
    rows = []
    for f in sorted((HERE / "evidence" / exp).glob("hatteras-*.json")):
        rec = json.loads(f.read_text())
        cmd = rec["command"][2]
        if not rec.get("artifact_id") or "bulk.py baseline" in cmd:
            continue
        if match and match not in cmd:
            continue
        mirror = DATA / "mirror" / exp / f.stem / "out" / "run"
        summ = json.loads((mirror / "summary.json").read_text())
        row = dict(job=f.stem, artifact=rec["artifact_id"], state=rec.get("state"),
                   engine=rec["trees"].get("engine", rec["trees"]["code"])["commit"][:7],
                   unmodified=engine_arg(cmd) == ".", outcome=summ.get("outcome"),
                   cycles_completed=summ.get("cycles_completed"),
                   worst_energy_residual=summ.get("worst_energy_residual"),
                   energy_gains=summ.get("energy_gains"),
                   audit_failures=len(summ.get("audit_failures", [])))
        cfile = mirror / "counters.json"
        if cfile.exists():
            c = json.loads(cfile.read_text())["counters"]
            row["captures_total_since_start"] = c.get("C_CAPTURE", 0) + c.get("C_SCAPTURE", 0)
        if (summ.get("cycles_completed") or 0) < start + 100:
            row["judged"] = False
            rows.append(row)
            continue
        q = fetch(row["artifact"])
        row["quantities_sha256"] = hashlib.sha256(q.read_bytes()).hexdigest()
        meas = bulk.measure(q, start, 100, 2)
        row["window"] = [start, start + 100]
        row["means"] = {k: meas["quantities"][k]["mean"] for k in bulk.QUANTITIES}
        row["judged"] = True
        row["verdicts"] = {}
        for label, b in bases.items():
            v = bulk.judge(b["base"], meas)
            row["verdicts"][label] = dict(
                passes=all(r["passes"] for r in v.values()),
                worst_sigmas=max(abs(r["sigmas"]) for r in v.values()),
                sigmas={k: r["sigmas"] for k, r in v.items()})
        d = np.load(q)
        T = bulk.drive_period(d["time"], d["drive_phase"])
        cyc = np.floor(d["time"] / T + 1e-9).astype(int)
        if True:
            row["ke_horizontal_by_10_cycles"] = {
                int(k): round(float(d["ke_horizontal"][(cyc >= k) & (cyc < k + 10)].mean()), 4)
                for k in range(0, int(cyc.max()) + 1, 10)
                if np.any((cyc >= k) & (cyc < k + 10))}
        rows.append(row)
        print(row["job"], row["engine"], row.get("captures_total_since_start"),
              {k: (v["passes"], round(v["worst_sigmas"], 2)) for k, v in row["verdicts"].items()},
              "ke_h %.3f thickness %.3f" % (row["means"]["ke_horizontal"], row["means"]["thickness"]))
    out.write_text(json.dumps(dict(experiment_id=exp, tool="tools/ride_window_judge.py",
                                   window_from=start, cycles=100, period=2,
                                   baselines={k: {kk: vv for kk, vv in b.items() if kk != "base"}
                                              for k, b in bases.items()},
                                   runs=rows), indent=1, default=float) + "\n")
    print("wrote", out)


if __name__ == "__main__":
    main()

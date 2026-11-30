"""Collect the ride grid runs of one experiment (E0098, E0153, ...) from the
mirror: per job, the condition, outcome, cycles completed, CPU seconds,
audit, and the ride counters.  Writes evidence/<experiment>-grid.json.

    uv run python tools/ride_grid_collect.py E0153
"""
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = Path("~/Projects/experiments/sequel-data").expanduser()
KEYS = ["C_EVENTS", "C_PP", "C_TINYPP", "C_CAPTURE", "C_SCAPTURE", "C_RELEASE", "C_CASCADE",
        "C_ROOTLIM", "C_ROOTIT", "C_ROOTIT_PRESS", "C_ROOTLIM_PRESS", "C_ROOTCALL_RR"]


def main(experiment):
    rows = []
    for f in sorted((HERE / "evidence" / experiment).glob("hatteras-*.json")):
        rec = json.loads(f.read_text())
        cmd = rec["command"][2]
        arg = lambda n: re.search(rf"--{n} (\S+)", cmd).group(1)
        run = DATA / "mirror" / experiment / f.stem / "out" / "run"
        row = dict(job=f.stem, artifact=rec.get("artifact_id"), state=rec.get("state"),
                   engine_commit=rec["trees"].get("engine", {}).get("commit"),
                   gamma=float(arg("gamma")), f_star=float(arg("fstar")), depth=float(arg("depth")),
                   resumed="--resume" in cmd, cpu_hours_job=rec.get("cpu_hours"))
        if rec.get("state") == "FAILED":
            row["note"] = "job failed before the engine ran; a resumed job's mirror holds only its copied input"
        elif (run / "summary.json").exists():
            s = json.loads((run / "summary.json").read_text())
            row.update(outcome=s.get("outcome"), cycles_completed=s.get("cycles_completed"),
                       cpu_seconds_total=s.get("cpu_seconds"), frozen_cycle=s.get("frozen_cycle"),
                       frozen_phase=s.get("frozen_phase"), audit_failures=len(s.get("audit_failures", [])),
                       worst_energy_residual=s.get("worst_energy_residual"),
                       energy_gains=s.get("energy_gains"), error=s.get("error"))
        if rec.get("state") != "FAILED" and (run / "counters.json").exists():
            c = json.loads((run / "counters.json").read_text())["counters"]
            row["counters"] = {k: c[k] for k in KEYS if k in c}
        rows.append(row)
    out = dict(experiment_id=experiment, tool="tools/ride_grid_collect.py", runs=rows)
    (HERE / "evidence" / f"{experiment}-grid.json").write_text(json.dumps(out, indent=1) + "\n")
    for r in rows:
        print(r["job"], r["gamma"], r["f_star"], r["depth"], "resume" if r["resumed"] else "",
              r.get("state"), r.get("outcome"), r.get("cycles_completed"),
              round(r.get("cpu_seconds_total") or 0), r.get("frozen_phase"))


if __name__ == "__main__":
    main(sys.argv[1])

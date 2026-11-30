"""E0150: bulk judge of the ride method's 120-cycle runs (E0098) against
10-block baselines.

Method side: every E0098 job that completed 120 cycles; its
out/run/quantities.npz is fetched and measured (bulk.py measure, cycles
20-120, period 2).  Baselines, per condition, in this order of preference:

1. the unmodified engine's 1020-cycle runs of E0100 (quantities.npz fetched,
   bulk.baseline from cycle 20, 100-cycle blocks, 10 blocks, period 2);
2. baseline.json written next to the data by an E0151 job (the same
   bulk.baseline call, run in the job because deep trajectories are large),
   the unmodified engine before the C code.

Every available baseline is judged, not just the preferred one, so that a
condition with two baselines shows both.  Writes evidence/E0150-results.json.
Fetched files are scratch (tmp/fetch).

    uv run python tools/ride_bulk_judge.py [E0098 E0153 E0154 ...]

Each judged row records the method run's capture count (plate and sphere
captures over its 120 cycles): a run with none followed exactly the
unmodified engine's rules, so its pass says nothing about the ride method.
"""

import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = Path("~/Projects/experiments/sequel-data").expanduser()
PROGRAM = ["uv", "run", "--project",
           str(Path("~/Projects/experiments/research-programs").expanduser()), "program"]


def load_bulk():
    import importlib.util
    spec = importlib.util.spec_from_file_location("bulk", HERE / "referee" / "bulk.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def jobs(experiment):
    out = []
    for f in sorted((HERE / "evidence" / experiment).glob("hatteras-*.json")):
        rec = json.loads(f.read_text())
        if not rec.get("artifact_id"):
            continue
        cmd = rec["command"][2] if rec["command"][0] == "bash" else " ".join(rec["command"])
        arg = lambda name: float(re.search(rf"--{name} (\S+)", cmd).group(1))
        code = "C 1998" if "c_baseline" in cmd else "sequel unmodified"
        out.append(dict(job=f.stem, artifact=rec["artifact_id"], state=rec.get("state"),
                        cond=(arg("gamma"), arg("fstar"), arg("depth")), code=code,
                        experiment=experiment, mirror=DATA / "mirror" / experiment / f.stem))
    return out


def fetch(artifact, path="out/run/quantities.npz"):
    subprocess.run(PROGRAM + ["fetch", f"{artifact}:{path}"], cwd=HERE, check=True,
                   capture_output=True)
    return DATA / "tmp" / "fetch" / artifact / path


def summary_of(job):
    s = job["mirror"] / "out" / "run" / "summary.json"
    return json.loads(s.read_text()) if s.exists() else None


def baselines(bulk):
    found, unavailable = [], []
    for b in jobs("E0100"):
        s = summary_of(b)
        if not s or s.get("outcome") != "completed":
            unavailable.append(dict(job=b["job"], artifact=b["artifact"], condition=b["cond"],
                                    code=b["code"], outcome=s and s.get("outcome"),
                                    cycles_completed=s and s.get("cycles_completed")))
            continue
        found.append(dict(b, base=bulk.baseline(fetch(b["artifact"]), 20, 100, 10, 2)))
    for b in jobs("E0151"):
        hits = list(b["mirror"].rglob("baseline.json"))
        if not hits:
            unavailable.append(dict(job=b["job"], artifact=b["artifact"], condition=b["cond"],
                                    code=b["code"], state=b["state"],
                                    outcome="no baseline.json"))
            continue
        found.append(dict(b, base=json.loads(hits[0].read_text())))
    return found, unavailable


def main():
    bulk = load_bulk()
    import sys
    methods = []
    for exp in (sys.argv[1:] or ["E0098"]):
        for m in jobs(exp):
            rec = json.loads((HERE / "evidence" / exp / (m["job"] + ".json")).read_text())
            if rec.get("state") != "COMPLETED" or "--resume" in rec["command"][2]:
                continue
            cfile = m["mirror"] / "out" / "run" / "counters.json"
            if not cfile.exists():
                continue
            c = json.loads(cfile.read_text())
            if c["cycle"] >= 120:
                m["engine_commit"] = rec["trees"]["engine"]["commit"][:7]
                m["captures"] = c["counters"].get("C_CAPTURE", 0) + c["counters"].get("C_SCAPTURE", 0)
                methods.append(m)
    found, unavailable = baselines(bulk)
    rows, unjudged = [], []
    for m in methods:
        meas = bulk.measure(fetch(m["artifact"]), 20, 100, 2)
        here = [b for b in found if b["cond"] == m["cond"]]
        if not here:
            unjudged.append(dict(condition=dict(zip(("gamma", "f_star", "depth"), m["cond"])),
                                 method_experiment=m["experiment"], method_engine=m["engine_commit"],
                                 method_captures=m["captures"],
                                 method_job=m["job"], method_artifact=m["artifact"],
                                 plate_contact_phases=meas["plate_contact_phases"]))
            print(m["cond"], "no baseline", flush=True)
            continue
        for b in here:
            verdict = bulk.judge(b["base"], meas)
            rows.append(dict(
                condition=dict(zip(("gamma", "f_star", "depth"), m["cond"])),
                method="ride, method/ride " + m["engine_commit"] + ", v_capture 1e-4",
                method_experiment=m["experiment"], method_captures=m["captures"],
                method_job=m["job"], method_artifact=m["artifact"],
                baseline_code=b["code"], baseline_experiment=b["experiment"],
                baseline_job=b["job"], baseline_artifact=b["artifact"],
                threshold_sd=b["base"]["threshold"], baseline_blocks=b["base"]["blocks"],
                passes=all(r["passes"] for r in verdict.values()),
                worst_sigmas=max(abs(r["sigmas"]) for r in verdict.values()),
                quantities=verdict,
                method_plate_contact_phases=meas["plate_contact_phases"],
                drifting=[k for k, v in meas["quantities"].items()
                          if isinstance(v, dict) and v.get("drifting")]))
            print(m["experiment"], m["cond"], "captures", m["captures"], b["code"], "pass" if rows[-1]["passes"] else "FAIL",
                  "worst %.2f sd" % rows[-1]["worst_sigmas"],
                  {k: round(v["sigmas"], 2) for k, v in verdict.items()}, flush=True)
    out = dict(experiment_id="E0150", tool="tools/ride_bulk_judge.py",
               rule="referee/bulk.py judge: 100-cycle mean (cycles 20-120) within the "
                    "threshold of block sd of a 10-block baseline (cycles 20-1020)",
               comparisons=rows, method_runs_without_baseline=unjudged,
               baselines_unavailable=unavailable)
    (HERE / "evidence" / "E0150-results.json").write_text(
        json.dumps(out, indent=1, default=float) + "\n")


if __name__ == "__main__":
    main()

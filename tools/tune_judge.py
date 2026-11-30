"""L0020 tuning: bulk judge of grapenuts grid runs against baselines.

For every finished job of the given experiments (evidence/<E>/hatteras-*.json,
state COMPLETED), finds its condition (gamma, f*, depth, dim, seed) and, where
a baseline artifact is known for that condition, fetches both trajectories'
quantities.npz, builds the 10-block baseline (referee bulk.py baseline, from
cycle 20, 100-cycle blocks) and judges the run (bulk.py measure from cycle 20
over 100 cycles, bulk.py judge). Also gathers survival, energy (tune_collect)
and CPU per cycle from the mirrored summary and audit.

Baselines (condition -> artifact holding <path>/quantities.npz):
sequel's unmodified engine on Hatteras, E0100 and L0019's E0151. Add more with
--baseline 3.5,0.5,15=A0123:out/run.

    uv run python tools/tune_judge.py E0160 [E0161 ...] --out evidence/E0160-judge.json
"""

import argparse
import importlib.util
import json
import re
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
DATA = Path("~/Projects/experiments/sequel-data").expanduser()
PROGRAM = ["uv", "run", "--project", str(Path("~/Projects/experiments/research-programs").expanduser()),
           "program"]
sys.path.insert(0, str(HERE / "tools"))
from tune_collect import summarise  # noqa: E402

BASELINES = {   # (gamma, f*, depth) -> (artifact, folder inside it, source)
    (3.5, 0.3, 5.0): ("A0142", "out/run", "sequel engine, E0100 hatteras-165029"),
    (3.5, 0.5, 5.0): ("A0143", "out/run", "sequel engine, E0100 hatteras-165031"),
    (3.5, 0.5, 10.0): ("A0146", "out/run", "sequel engine, E0100 hatteras-165032"),
    (3.5, 0.3, 10.0): ("A0302", "out/run", "sequel engine seed 3, L0019 E0151 hatteras-166348"),
}


def file_record(path):
    """Path (relative to sequel-data where possible), size and SHA-256 of an input file."""
    import hashlib
    path = Path(path)
    try:
        name = str(path.relative_to(DATA))
    except ValueError:
        name = str(path)
    return dict(path=name, bytes=path.stat().st_size,
                sha256=hashlib.sha256(path.read_bytes()).hexdigest())


def load_bulk():
    spec = importlib.util.spec_from_file_location("bulk", HERE / "referee" / "bulk.py")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def fetch(artifact, inner):
    subprocess.run(PROGRAM + ["fetch", f"{artifact}:{inner}/quantities.npz"],
                   cwd=HERE, check=True, capture_output=True)
    return DATA / "tmp" / "fetch" / artifact / inner / "quantities.npz"


def jobs(experiment):
    out = []
    for f in sorted((HERE / "evidence" / experiment).glob("hatteras-*.json")):
        rec = json.loads(f.read_text())
        cmd = rec["command"][2]
        arg = lambda name, default=None: (re.search(rf"--{name} (\S+)", cmd) or [None, default])[1]
        dim = int(arg("dim"))
        depth = float(arg("depth", 5.42 if dim == 3 else 0))
        out.append(dict(experiment=experiment, job=f.stem, state=rec.get("state"),
                        artifact=rec.get("artifact_id"), cpu_hours=rec.get("cpu_hours"),
                        cond=(float(arg("gamma")), float(arg("fstar")), depth), dim=dim,
                        seed=int(arg("seed", 1)), stiffness=float(arg("stiffness")),
                        steps=float(arg("steps-per-contact", 20))))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("experiments", nargs="+")
    ap.add_argument("--baseline", action="append", default=[])
    ap.add_argument("--out", type=Path, required=True)
    args = ap.parse_args()
    for spec in args.baseline:
        cond, art = spec.split("=")
        a, _, inner = art.partition(":")
        BASELINES[tuple(float(x) for x in cond.split(","))] = (a, inner or "out/run", "given")
    bulk = load_bulk()
    cache = {}
    rows = []
    for e in args.experiments:
        for j in jobs(e):
            row = dict(j, cond=dict(zip(("gamma", "f_star", "depth"), j["cond"])))
            mirror = DATA / "mirror" / e / j["job"] / "out" / "run"
            if (mirror / "summary.json").exists():
                row.update(run=summarise(mirror))
                row["inputs"] = [file_record(f) for f in sorted(mirror.iterdir()) if f.is_file()]
            base = BASELINES.get(j["cond"]) if j["dim"] == 2 else None
            done = row.get("run", {}).get("outcome") == "completed"
            if base and done and j["artifact"]:
                if j["cond"] not in cache:
                    bpath = fetch(base[0], base[1])
                    cache[j["cond"]] = (bulk.baseline(bpath, 20, 100, 10, 2), file_record(bpath))
                b, brec = cache[j["cond"]]
                qpath = fetch(j["artifact"], "out/run")
                row.setdefault("inputs", []).extend([file_record(qpath), brec])
                meas = bulk.measure(qpath, 20, 100, 2)
                verdict = bulk.judge(b, meas)
                row.update(baseline=dict(artifact=base[0], source=base[2], blocks=b["blocks"],
                                         threshold=b["threshold"]),
                           bulk_passes=all(v["passes"] for v in verdict.values()),
                           worst_sigmas=max(abs(v["sigmas"]) for v in verdict.values()),
                           quantities=verdict)
            elif j["dim"] == 2 and not base:
                row.update(baseline=None)
            rows.append(row)
            r = row.get("run", {})
            print(e, j["job"], j["cond"], "seed", j["seed"], r.get("outcome"), r.get("cycles"),
                  "bulk", row.get("bulk_passes"), "worst %.2f" % row["worst_sigmas"] if "worst_sigmas" in row else "",
                  flush=True)
    args.out.write_text(json.dumps(dict(experiments=args.experiments, tool="tools/tune_judge.py",
                                        rows=rows), indent=1, default=float) + "\n")


if __name__ == "__main__":
    main()

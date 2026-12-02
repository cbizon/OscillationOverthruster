"""Collect E0225: ride v2.5 seed 2 run to cycle 10, then continued to cycle 120
by v2.5 itself (out/ride, the control) and by the unmodified engine
(out/unmod, after tools/ride_ckpt_to_engine.py).

Writes evidence/E0225-results.json: per run the outcome, 10-cycle means of
horizontal kinetic energy (same binning as tools/ride_window_judge.py), the
control's agreement with the original seed-2 run (A0874), the first frame
where the two continuations differ, and the bulk judge over cycles 20-120
against the seed-3 unmodified baseline (E0151 hatteras-166348's
baseline.json), as descriptive context.

    uv run python tools/ride_e0225_collect.py A_FIRST_JOB A_UNMOD_JOB A0874

The first job (start + ride; its unmodified stage failed on the counter
length) and the resubmitted unmodified continuation are separate artifacts.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ride_bulk_judge import DATA, HERE, fetch, load_bulk  # noqa: E402,F401
import subprocess  # noqa: E402
from ride_bulk_judge import PROGRAM  # noqa: E402

BASE = DATA / "mirror/E0151/hatteras-166348/out/run/baseline.json"


def get(art, path):
    subprocess.run(PROGRAM + ["fetch", f"{art}:{path}"], check=True, capture_output=True)
    return DATA / "tmp/fetch" / art / path


def bins(bulk, d):
    T = bulk.drive_period(d["time"], d["drive_phase"])
    cyc = np.floor(d["time"] / T + 1e-9).astype(int)
    return {int(k): round(float(d["ke_horizontal"][(cyc >= k) & (cyc < k + 10)].mean()), 4)
            for k in range(0, int(cyc.max()) + 1, 10) if np.any((cyc >= k) & (cyc < k + 10))}


def main(art, art_unmod, orig, exp="E0225"):
    bulk = load_bulk()
    base = json.loads(BASE.read_text())
    out = dict(experiment_id=exp, tool="tools/ride_e0225_collect.py", artifact=art,
               unmod_artifact=art_unmod, original_run=orig, baseline=dict(path=str(BASE),
               sha256=hashlib.sha256(BASE.read_bytes()).hexdigest()), runs={})
    data = {}
    for name in ["start", "ride", "unmod"]:
        row = {}
        try:
            a = art_unmod if name == "unmod" else art
            s = json.loads(get(a, f"out/{name}/summary.json").read_text())
        except subprocess.CalledProcessError:
            out["runs"][name] = dict(note="no summary.json (run did not start or wrote nothing)")
            continue
        row.update(outcome=s.get("outcome"), cycles_completed=s.get("cycles_completed"),
                   cpu_seconds=s.get("cpu_seconds"), audit_failures=len(s.get("audit_failures", [])),
                   energy_gains=s.get("energy_gains"), worst_energy_residual=s.get("worst_energy_residual"),
                   engine_commit=s.get("engine", {}).get("commit"))
        q = get(a, f"out/{name}/quantities.npz")
        row["quantities_sha256"] = hashlib.sha256(q.read_bytes()).hexdigest()
        d = dict(np.load(q))
        data[name] = d
        row["ke_horizontal_by_10_cycles"] = bins(bulk, d)
        if (s.get("cycles_completed") or 0) >= 120:  # bulk window 20-120 needs 120
            meas = bulk.measure(q, 20, 100, 2)
            v = bulk.judge(base, meas)
            row["bulk_vs_seed3_baseline_20_120"] = dict(
                passes=all(r["passes"] for r in v.values()),
                sigmas={k: r["sigmas"] for k, r in v.items()},
                means={k: meas["quantities"][k]["mean"] for k in bulk.QUANTITIES})
        out["runs"][name] = row
    o = dict(np.load(get(orig, "out/run/quantities.npz")))
    out["original_ke_horizontal_by_10_cycles"] = bins(bulk, o)
    if "ride" in data:
        r = data["ride"]
        n = min(len(r["time"]), len(o["time"]))
        diff = np.abs(r["ke_horizontal"][:n] - o["ke_horizontal"][:n])
        out["control_vs_original"] = dict(frames_compared=int(n), max_abs_diff_ke_h=float(diff.max()),
                                          identical=bool(np.all(r["ke_horizontal"][:n] == o["ke_horizontal"][:n])))
    if "ride" in data and "unmod" in data:
        r, u = data["ride"], data["unmod"]
        n = min(len(r["time"]), len(u["time"]))
        neq = np.nonzero((r["ke_horizontal"][:n] != u["ke_horizontal"][:n]) | (r["ke_vertical"][:n] != u["ke_vertical"][:n]))[0]
        T = bulk.drive_period(r["time"], r["drive_phase"])
        out["continuations_first_differ"] = (dict(frame=int(neq[0]), time=float(r["time"][neq[0]]),
                                                  cycle=float(r["time"][neq[0]] / T)) if len(neq) else None)
    p = HERE / "evidence" / f"{exp}-results.json"
    p.write_text(json.dumps(out, indent=1, default=float) + "\n")
    print(json.dumps({k: (v.get("ke_horizontal_by_10_cycles"), v.get("outcome")) for k, v in out["runs"].items()}))
    print("orig", out["original_ke_horizontal_by_10_cycles"])
    print(out.get("control_vs_original"), out.get("continuations_first_differ"))


if __name__ == "__main__":
    main(*sys.argv[1:5])

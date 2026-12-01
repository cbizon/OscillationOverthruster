"""Ten-cycle bins of the seven bulk quantities for an unfinished run, plus its
stall, compared with a 10-block baseline's mean and block sd. Descriptive only:
not the registered bulk judge (that needs a full 100-cycle window).

    uv run python tools/ride_interim_bins.py ARTIFACT FROM_CYCLE OUT.json BASELINE_JSON \
        [--compare EVIDENCE_JSON RUN_JOB]

ARTIFACT's quantities.npz is fetched with `program fetch`; its summary.json is
read from the job's mirror. --compare copies the 10-cycle horizontal kinetic
energy series of RUN_JOB from an earlier results file for the same cycles.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ride_bulk_judge import fetch, load_bulk  # noqa: E402


def main():
    art, start, out, base_path = sys.argv[1], int(sys.argv[2]), Path(sys.argv[3]), Path(sys.argv[4])
    compare = sys.argv[sys.argv.index("--compare") + 1:] if "--compare" in sys.argv else None
    bulk = load_bulk()
    q = fetch(art)
    d = np.load(q)
    T = bulk.drive_period(d["time"], d["drive_phase"])
    cyc = np.floor(d["time"] / T + 1e-9).astype(int)
    base = json.loads(base_path.read_text())
    bins = {}
    for k in range(start, int(cyc.max()) + 1, 10):
        m = (cyc >= k) & (cyc < k + 10)
        bins[k] = dict(frames=int(m.sum()), **{
            n: round(float(d[n][m].mean()), 4) for n in bulk.QUANTITIES})
    m = (cyc >= start) & (cyc < int(cyc.max()))
    whole = {n: float(d[n][m].mean()) for n in bulk.QUANTITIES}
    sig = {n: (whole[n] - base["quantities"][n]["mean"]) / base["quantities"][n]["sd"]
           for n in bulk.QUANTITIES}
    res = dict(
        artifact=art, tool="tools/ride_interim_bins.py", judged=False,
        note="descriptive; complete cycles only; not the registered window",
        quantities_sha256=hashlib.sha256(q.read_bytes()).hexdigest(),
        quantities_bytes=q.stat().st_size,
        baseline=dict(path=str(base_path), sha256=hashlib.sha256(base_path.read_bytes()).hexdigest(),
                      means={n: base["quantities"][n]["mean"] for n in bulk.QUANTITIES},
                      sds={n: base["quantities"][n]["sd"] for n in bulk.QUANTITIES}),
        cycles=[start, int(cyc.max())], last_cycle_frames=int((cyc == cyc.max()).sum()),
        means_over_cycles=whole, sigmas_vs_baseline=sig, bins_10_cycles=bins)
    if compare:
        ev = json.loads(Path(compare[0]).read_text())
        run = next(r for r in ev["runs"] if r["job"] == compare[1])
        res["compare"] = dict(file=compare[0], job=compare[1], engine=run["engine"],
                              ke_horizontal_by_10_cycles={
                                  k: v for k, v in run["ke_horizontal_by_10_cycles"].items()
                                  if start <= int(k) < int(cyc.max())})
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(json.dumps({k: res[k] for k in ("cycles", "means_over_cycles", "sigmas_vs_baseline")}, indent=1))


if __name__ == "__main__":
    main()

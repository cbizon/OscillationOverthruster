"""E0236: do the seeds of the unmodified engine in the 500-wide box agree in
bulk quantities, and how many standing half-waves does each form?

For each run folder (long_contact output wrapped by tools/ride_wide_record.py):
  - bulk.measure over cycles FROM to FROM + CYCLES (period 2): seven means;
  - within-run scatter: the sd of the run's 10-cycle block means over the
    window, divided by sqrt(10) (estimate (b) of decision D0238);
  - wave count: the surface profile (mean height above the plate of each
    2-diameter column, empty columns filled with the frame's mean, minus its
    mean) projected on cos(n pi x / L), n = 1..NMAX, at every frame of the
    window (one frame per time; frames recorded twice after a resume are
    dropped); power share of each n, and the dominant n of each cycle at its
    roughest frame (tools/l0024_wavelength.py's method).
Across runs: estimate (a) = the narrow-box seed-3 baseline's block sd /
sqrt(L / 100); sd = min(a, mean over runs of b); for each run and quantity,
z = (run mean - mean of the other runs) / sd, agreeing if |z| < threshold
(roborobo.judge.threshold(10, 7), the pass rule's).

usage: ride_wide_waves.py OUT.json NARROW_BASELINE.json LABEL=RUNDIR ...
       [env WIDE_FROM=20 WIDE_CYCLES=100 WIDE_L=500 WIDE_NMAX=60]
"""
import glob
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "referee"))
import bulk  # noqa: E402
from roborobo import judge as rule  # noqa: E402

FROM = int(os.environ.get("WIDE_FROM", 20))
CYC = int(os.environ.get("WIDE_CYCLES", 100))
L = float(os.environ.get("WIDE_L", 500))
NMAX = int(os.environ.get("WIDE_NMAX", 60))
FPC = 32


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def surface(rundir, T):
    t, h = [], []
    for f in sorted(glob.glob(str(Path(rundir) / "surface" / "chunk_*.npz"))):
        z = np.load(f)
        t.append(z["time"])
        h.append(z["h"])
    t, h = np.concatenate(t), np.concatenate(h)
    _, keep = np.unique(np.round(t / T * FPC).astype(np.int64), return_index=True)
    t, h = t[keep], h[keep]
    sel = (t >= FROM * T - 1e-9 * T) & (t < (FROM + CYC) * T - 1e-9 * T)
    return t[sel], h[sel]


def waves(t, h, T):
    nb = h.shape[1]
    xc = (np.arange(nb) + 0.5) * L / nb
    basis = np.array([np.cos(n * np.pi * xc / L) for n in range(1, NMAX + 1)])
    P = []
    for row in h:
        row = np.where(np.isnan(row), np.nanmean(row), row)
        row = row - row.mean()
        a = basis @ row * 2 / nb
        P.append(a ** 2 / 2)
    P = np.array(P)
    share = P.sum(0) / P.sum()
    cyc = np.floor(t / T + 1e-9).astype(int)
    per_cycle = []
    for c in np.unique(cyc):
        blk = P[cyc == c]
        f = int(np.argmax(blk.sum(1)))
        per_cycle.append(int(np.argmax(blk[f])) + 1)
    top = np.argsort(-share)[:5]
    return dict(frames=len(t), dominant_n=int(top[0]) + 1,
                dominant_wavelength_D=round(2 * L / (int(top[0]) + 1), 1),
                top5={str(int(n) + 1): round(float(share[n]), 4) for n in top},
                dominant_n_each_cycle=per_cycle,
                power_share_by_n=[round(float(s), 5) for s in share])


def main(argv):
    out_path, narrow = argv[0], argv[1]
    nb = json.loads(Path(narrow).read_text())
    a_est = {k: v["sd"] / np.sqrt(L / 100.0) for k, v in nb["quantities"].items()}
    runs = {}
    for spec in argv[2:]:
        label, d = spec.split("=", 1)
        q = Path(d) / "quantities.npz"
        summ = json.loads((Path(d) / "summary.json").read_text())
        r = dict(rundir=d, outcome=summ["outcome"], cycles_completed=summ["cycles_completed"],
                 cpu_hours=round(summ["cpu_seconds"] / 3600, 2),
                 slow_episodes=len(summ["slow_episodes"]),
                 audit_failures=summ.get("audit_failures"), quantities_sha256=sha(q))
        if summ["cycles_completed"] >= FROM + CYC:
            m = bulk.measure(q, FROM, CYC, 2)
            r["means"] = {k: v["mean"] for k, v in m["quantities"].items()}
            r["drifting"] = [k for k, v in m["quantities"].items() if v["drifting"]]
            sub = [bulk.measure(q, FROM + 10 * k, 10, 2) for k in range(CYC // 10)]
            r["b_estimate"] = {k: float(np.std([s["quantities"][k]["mean"] for s in sub], ddof=1)
                                        / np.sqrt(CYC // 10)) for k in r["means"]}
            T = m["drive_period_time"]
            r["waves"] = waves(*surface(d, T), T)
        runs[label] = r
    done = [k for k, r in runs.items() if "means" in r]
    thr = rule.threshold(10, 7)
    res = dict(experiment_id="E0236", tool="tools/ride_wide_waves.py", window_from=FROM,
               cycles=CYC, L=L, threshold=thr, narrow_baseline=narrow,
               narrow_baseline_sha256=sha(narrow), a_estimate=a_est, runs=runs)
    if len(done) >= 2:
        b_est = {k: float(np.mean([runs[s]["b_estimate"][k] for s in done])) for k in a_est}
        sd = {k: min(a_est[k], b_est[k]) for k in a_est}
        sd_loose = {k: max(a_est[k], b_est[k]) for k in a_est}
        z, zl = {}, {}
        for s in done:
            others = [o for o in done if o != s]
            z[s], zl[s] = {}, {}
            for k in a_est:
                diff = runs[s]["means"][k] - np.mean([runs[o]["means"][k] for o in others])
                z[s][k] = float(diff / sd[k])
                zl[s][k] = float(diff / sd_loose[k])
        res.update(b_estimate_mean=b_est, sd_used=sd, sd_loose=sd_loose, z=z, z_loose=zl,
                   agree_strict=all(abs(v) < thr for s in z for v in z[s].values()),
                   agree_loose=all(abs(v) < thr for s in zl for v in zl[s].values()),
                   seeds_judged=done)
    Path(out_path).write_text(json.dumps(res, indent=1) + "\n")
    for s in runs:
        r = runs[s]
        print(s, r["outcome"], r["cycles_completed"], r.get("waves", {}).get("dominant_n"),
              {k: round(v, 2) for k, v in res.get("z", {}).get(s, {}).items()})
    print("agree strict", res.get("agree_strict"), "loose", res.get("agree_loose"))


if __name__ == "__main__":
    main(sys.argv[1:])

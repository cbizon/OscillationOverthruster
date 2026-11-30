"""Quench test (E0162): square pattern settled at Gamma 2.2, then dropped
straight to a target Gamma in the onset window and settled again.

usage: l0017_quench.py OUT_JSON JOBDIR [JOBDIR ...]

JOBDIR is a fetched job folder holding out/loop/ramp.jsonl and
out/loop/step-NNN-gG/{fields,quantities}.npz.  Per step:
  A_step, A_last100   corrected band amplitude (same formula as
                      tools/settle_loop_gap.py, 32 spectrum frames a cycle,
                      frame 0 dropped) over the whole step / last 100 cycles
  A_by_25_cycles      the same over consecutive 25-cycle blocks
  wander_last100      max - min of the 25-cycle-block amplitude within the
                      last 100 cycles (the registered "wandering")
  thickness_last100   mean layer thickness over the last 100 cycles
  shape               tools/pattern_shape.analyse over the last 100 cycles
                      (label, band variance, wavelength); "patterned" means
                      band variance >= 0.5 D^2 (E0144 note)
Also the fast-pass (E0144, f* 0.27) band variance at the same Gamma on the
way up and the way down, for context.
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
from pattern_shape import analyse  # noqa: E402

FPC = 32
BAND_LO = 3
PATTERNED = 0.5
SEQ = Path(__file__).resolve().parent.parent


def amp(spec):
    band = spec[:, BAND_LO - 1:]
    P = band.mean(axis=0)
    return float(np.sqrt(max(P.sum() - len(P) * np.median(P), 0.0)))


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


fast = json.loads((SEQ / "evidence" / "E0144-results.json").read_text())["f0.27"]
fast_bv = {(round(r["gamma"], 2), r["branch"]): r["band_variance"] for r in fast}

out = Path(sys.argv[1])
jobs = []
for jd in map(Path, sys.argv[2:]):
    loop = next(jd.glob("**/out/loop"))
    ramp = [json.loads(l) for l in (loop / "ramp.jsonl").read_text().splitlines() if l.strip()]
    steps = []
    for r in ramp:
        d = next(loop.glob("step-%03d-g*" % r["step"]))
        fz, qz = d / "fields.npz", d / "quantities.npz"
        n = r["cycles"]
        spec = np.load(fz)["spec"].astype(float)[1:1 + n * FPC]
        th = np.load(qz)["thickness"].astype(float)[1:1 + n * FPC]
        assert len(spec) == n * FPC, (d, len(spec), n)
        blocks = [round(amp(spec[c * FPC:(c + 25) * FPC]), 4) for c in range(0, n - 24, 25)]
        sh, _ = analyse(fz, 100)
        g = round(r["gamma"], 2)
        steps.append(dict(
            step=r["step"], gamma=g, cycles=n, settled=r["settled"], outcome=r["outcome"],
            cpu_hours=round(r["cpu_seconds"] / 3600, 3),
            worst_energy_residual=r["worst_energy_residual"],
            A_step=round(amp(spec), 4), A_last100=round(amp(spec[-100 * FPC:]), 4),
            A_by_25_cycles=blocks, wander_last100=round(max(blocks[-4:]) - min(blocks[-4:]), 4),
            thickness_last100=round(float(th[-100 * FPC:].mean()), 4),
            shape={k: sh[k] for k in sh if not isinstance(sh[k], (list, dict))},
            patterned=bool(sh["band_variance"] >= PATTERNED),
            fast_pass_band_variance={"up": fast_bv.get((g, "up")), "down": fast_bv.get((g, "down"))},
            files=[dict(path=str(f.relative_to(jd)), bytes=f.stat().st_size, sha256=sha(f))
                   for f in (fz, qz)]))
    jobs.append(dict(folder=jd.name, seed=json.loads(
        (next(loop.glob("step-000-g*")) / "summary.json").read_text())["seed"], steps=steps))

res = dict(
    experiment="E0162", interim=True,
    what=("Quench test at f* 0.27, no friction: per job, the settled square state at Gamma 2.2 "
          "and the state after dropping straight to the target Gamma, settled by rule D0056. "
          "Script tools/l0017_quench.py. The registered comparison is with E0147's way-up "
          "amplitude at the same Gamma, which does not exist yet; fast-pass (E0144) band "
          "variances are given for context only."),
    jobs=jobs)
out.write_text(json.dumps(res, indent=1) + "\n")
for j in jobs:
    for s in j["steps"]:
        print(j["seed"], s["gamma"], s["cycles"], "A100", s["A_last100"], "wander", s["wander_last100"],
              "bv", round(s["shape"]["band_variance"], 3), s["shape"]["shape"],
              "wl", s["shape"].get("wavelength"), "fast", s["fast_pass_band_variance"])

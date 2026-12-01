"""Judge L0021's long holds at the onset (E0197): is the layer bistable at
Gamma 1.9, 2.0 and 2.1 in Moon's frictionless box?

usage: l0021_e0197_hold.py OUT.json KEY=DIR[@ARTIFACT] [...]

KEY is "<start>-<gamma>-<seed>", start = flat (settled at Gamma 1.5 first) or
pattern (settled at Gamma 2.8 first), e.g. flat-2.0-51.  DIR is the job's
settle_ramp output folder (ramp.jsonl, step-000-gX.X/, step-001-gG/), whose
second step is the 3000-cycle hold at Gamma G.

Per run (amplitude = settle_ramp's noise-corrected band amplitude, modes 3
and up, all 32 phases, computed per 50-cycle block from fields.npz):
  start_amp   mean amplitude of the last 100 cycles of the settling step
  hold_blocks 50-cycle block amplitudes through the hold (60 blocks)
  m, sd       mean and standard deviation of the last 10 blocks (500 cycles)

Per (gamma, seed) pair, rule fixed before the data (E0197 registration):
  thr   = 0.5 x the pattern run's start_amp (half the Gamma 2.8 amplitude)
  floor = 5 x the flat run's start_amp (five times the Gamma 1.5 amplitude)
  "bistable"  if m_pattern > thr and m_flat < floor
  "same"      if |m_pattern - m_flat| <= max(0.1, 3 sqrt((sd_p^2 + sd_f^2) / 10))
  "different" otherwise
Verdict: "hysteresis" if at some Gamma at least two of three seeds are
bistable; "no hysteresis" if at every Gamma at least two of three seeds are
same; otherwise "inconclusive".
Also reported: for each hold, the first block from which the running block
amplitude stays within 0.1 of m to the end (cycles to reach its final state).
"""
import hashlib
import json
import sys
from pathlib import Path

import numpy as np

FPC = 32
BAND_LO = 3
BLOCK = 50


def corrected_amplitude(spec_frames):
    """settle_ramp.corrected_amplitude, verbatim."""
    band = spec_frames[:, BAND_LO - 1:]
    P = band.mean(axis=0)
    return float(np.sqrt(max(P.sum() - len(P) * np.median(P), 0.0)))


def load_step(p):
    f = np.load(p / "fields.npz")
    spec = f["spec"].astype(float)
    n = (len(spec) - 1) // FPC
    return spec, n, hashlib.sha256((p / "fields.npz").read_bytes()).hexdigest()


def run(d):
    d = Path(d)
    ramp = [json.loads(l) for l in (d / "ramp.jsonl").read_text().splitlines() if l.strip()]
    dirs = [p for p in sorted(d.glob("step-*-g*")) if p.is_dir()]
    assert len(dirs) == 2 == len(ramp), (d, dirs, len(ramp))
    spec0, n0, sha0 = load_step(dirs[0])
    start_amp = corrected_amplitude(spec0[1 + (n0 - 100) * FPC: 1 + n0 * FPC])
    spec1, n1, sha1 = load_step(dirs[1])
    blocks = [corrected_amplitude(spec1[1 + b * BLOCK * FPC: 1 + (b + 1) * BLOCK * FPC])
              for b in range(n1 // BLOCK)]
    last = np.array(blocks[-10:])
    m, sd = float(last.mean()), float(last.std(ddof=1))
    reach = None
    for i in range(len(blocks)):
        if all(abs(x - m) <= 0.1 for x in blocks[i:]):
            reach = i * BLOCK
            break
    return dict(start_gamma=ramp[0]["gamma"], start_cycles=ramp[0]["cycles"],
                start_settled=bool(ramp[0]["settled"]), start_amp=start_amp,
                hold_gamma=ramp[1]["gamma"], hold_cycles=n1, hold_outcome=ramp[1]["outcome"],
                hold_blocks=[round(x, 4) for x in blocks], m=m, sd=sd,
                cycles_to_final_state=reach,
                cpu_hours=round(sum(r["cpu_seconds"] for r in ramp) / 3600, 3),
                fields_sha256=[sha0, sha1])


def main():
    out = Path(sys.argv[1])
    runs = {}
    for arg in sys.argv[2:]:
        key, d = arg.split("=", 1)
        d, _, art = d.partition("@")
        runs[key] = dict(dir=d, artifact=art or None, **run(d))
    pairs = {}
    for key, r in runs.items():
        start, g, seed = key.split("-")
        if start != "pattern" or "flat-%s-%s" % (g, seed) not in runs:
            continue
        f = runs["flat-%s-%s" % (g, seed)]
        thr, floor = 0.5 * r["start_amp"], 5 * f["start_amp"]
        tol = max(0.1, 3 * np.sqrt((r["sd"] ** 2 + f["sd"] ** 2) / 10))
        if r["m"] > thr and f["m"] < floor:
            cls = "bistable"
        elif abs(r["m"] - f["m"]) <= tol:
            cls = "same"
        else:
            cls = "different"
        pairs.setdefault(g, {})[seed] = dict(m_pattern=round(r["m"], 4), m_flat=round(f["m"], 4),
                                             thr=round(thr, 4), floor=round(floor, 4),
                                             tol=round(float(tol), 4), cls=cls)
    per_gamma = {g: dict(bistable=sum(v["cls"] == "bistable" for v in s.values()),
                         same=sum(v["cls"] == "same" for v in s.values()), n=len(s))
                 for g, s in pairs.items()}
    if any(v["bistable"] >= 2 for v in per_gamma.values()):
        verdict = "hysteresis"
    elif per_gamma and all(v["same"] >= 2 for v in per_gamma.values()):
        verdict = "no hysteresis"
    else:
        verdict = "inconclusive"
    res = dict(experiment_id="E0197", script="tools/l0021_e0197_hold.py", runs=runs,
               pairs=pairs, per_gamma=per_gamma, verdict=verdict)
    out.write_text(json.dumps(res, indent=1) + "\n")
    print(verdict, per_gamma)
    for g in sorted(pairs):
        print(g, pairs[g])


if __name__ == "__main__":
    main()

"""E0289: do checkpoints inside a cycle change the cost of a cycle?  (checker, Dec 7 review)

For each seed, three small 3D nudge runs at the same condition, through tools/field_recorder.py
as the loops run them:
  R   the referee unchanged (no checkpoints inside a cycle)
  S0  --checkpoint-cpu-minutes 0   (a checkpoint after every chunk the times allow: the most often)
  SS  --checkpoint-cpu-minutes M   (M scaled so that the events per particle between saves match
                                    the full-size loops: about 1,550 at 20 CPU minutes)
Reads each run's audit.json (collisions per particle per cycle) and summary.json, and writes
per-seed rows plus paired ratios (arm / R) of collisions per particle summed over cycles
FROM..CYCLES and over the odd cycles in that range.

usage: l0015_save_cost_test.py ENGINE OUTDIR RESULTS.json --seeds 1-10 [--jobs 8] [--scaled-minutes M]
"""
import argparse
import json
import math
import os
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

TOOLS = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("engine", type=Path)
ap.add_argument("outdir", type=Path)
ap.add_argument("results", type=Path)
ap.add_argument("--seeds", default="1-10")
ap.add_argument("--jobs", type=int, default=8)
ap.add_argument("--N", type=int, default=2400)
ap.add_argument("--L", type=float, default=20.0)
ap.add_argument("--gamma", type=float, default=4.6)
ap.add_argument("--fstar", type=float, default=0.44)
ap.add_argument("--cycles", type=int, default=12)
ap.add_argument("--from-cycle", type=int, default=3)
ap.add_argument("--scaled-minutes", type=float, default=0.2)
a = ap.parse_args()
lo, hi = (int(x) for x in a.seeds.split("-"))
seeds = list(range(lo, hi + 1))
out = a.outdir.expanduser().resolve()
out.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, SEQUEL_FIELD_FRAMES="0,8,16,24")
ARMS = {"R": [], "S0": ["--checkpoint-cpu-minutes", "0"],
        "SS": ["--checkpoint-cpu-minutes", str(a.scaled_minutes)]}


def run(arm, seed):
    name = f"{arm}-s{seed}"
    d = out / name
    s = d / "summary.json"
    if s.exists() and json.loads(s.read_text()).get("outcome") == "completed":
        return
    c = [sys.executable, str(TOOLS / "field_recorder.py"), "--engine", str(a.engine.expanduser().resolve()),
         "--dim", "3", "--gamma", str(a.gamma), "--fstar", str(a.fstar), "--N", str(a.N), "--L", str(a.L),
         "--seed", str(seed), "--cycles", str(a.cycles), "--checkpoint-every", "1", "--max-cpu-hours", "5",
         "--outdir", str(d), *ARMS[arm]]
    with open(out / (name + ".log"), "w") as log:
        subprocess.run(c, stdout=log, stderr=subprocess.STDOUT, check=True, env=env)


with ThreadPoolExecutor(a.jobs) as ex:
    list(ex.map(lambda p: run(*p), [(arm, s) for s in seeds for arm in ARMS]))

rows = []
for s in seeds:
    row = {"seed": s}
    for arm in ARMS:
        d = out / f"{arm}-s{s}"
        aud = json.loads((d / "audit.json").read_text())
        summ = json.loads((d / "summary.json").read_text())
        epp = [r["events_per_particle"] for r in aud]
        rng = [r for r in aud if r["cycle"] >= a.from_cycle]
        row[arm] = {"events_per_particle": epp,
                    "sum_from": sum(r["events_per_particle"] for r in rng),
                    "sum_odd_from": sum(r["events_per_particle"] for r in rng if r["cycle"] % 2 == 1),
                    "sum_even_from": sum(r["events_per_particle"] for r in rng if r["cycle"] % 2 == 0),
                    "checkpoints_inside_cycle": summ.get("checkpoints_inside_cycle", 0),
                    "energy_gains": summ["energy_gains"], "audit_failures": len(summ["audit_failures"]),
                    "slow_episodes": len(summ["slow_episodes"]), "cpu_seconds": summ["cpu_seconds"],
                    "outcome": summ["outcome"]}
    rows.append(row)


def stats(key, arm):
    r = [row[arm][key] / row["R"][key] for row in rows]
    lr = [math.log(x) for x in r]
    gm = math.exp(sum(lr) / len(lr))
    rnd = random.Random(0)
    boots = sorted(math.exp(sum(rnd.choice(lr) for _ in lr) / len(lr)) for _ in range(10000))
    arm_v = [row[arm][key] for row in rows]
    ref_v = [row["R"][key] for row in rows]
    return {"ratios": r, "geometric_mean_ratio": gm, "bootstrap_95": [boots[249], boots[9749]],
            "cheaper_in": sum(x < 1 for x in r), "of": len(r),
            "mean_arm": sum(arm_v) / len(arm_v), "mean_referee": sum(ref_v) / len(ref_v)}


res = {"experiment": "E0289", "condition": {k: getattr(a, k) for k in
       ("N", "L", "gamma", "fstar", "cycles", "from_cycle", "scaled_minutes")},
       "engine": str(a.engine), "seeds": seeds, "rows": rows,
       "comparison": {arm: {k: stats(k, arm) for k in ("sum_from", "sum_odd_from", "sum_even_from")}
                      for arm in ("S0", "SS")}}
a.results.write_text(json.dumps(res, indent=1))
for arm in ("S0", "SS"):
    for k in ("sum_from", "sum_odd_from"):
        st = res["comparison"][arm][k]
        print(arm, k, "gm ratio %.3f  95%% [%.3f, %.3f]  cheaper %d/%d" % (
            st["geometric_mean_ratio"], *st["bootstrap_95"], st["cheaper_in"], st["of"]))

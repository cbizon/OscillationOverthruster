"""E0287: resume test of checkpoints inside a cycle (tools/lc_subcycle.py) on the nudge engine.

Runs, through tools/field_recorder.py as the loops do:
  R  the referee unchanged (no flag)
  O  tools/lc_subcycle.py run directly, option off
  A  option on (--checkpoint-cpu-minutes 0: a checkpoint after every chunk the times allow), uninterrupted
  B  as A, SIGKILLed at the given wall-clock moments and resumed with --resume each time
and compares O with R and B with A (audit rows, quantities.npz, fields.npz, final checkpoint,
summary without wall/CPU seconds), and finds where A first differs from R.

usage: l0015_subcycle_test.py ENGINE OUTDIR RESULTS.json [--kills 25,40,...] [--cycles 3] ...
"""
import argparse
import json
import os
import signal
import subprocess
import sys
import time
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument("engine", type=Path)
ap.add_argument("outdir", type=Path)
ap.add_argument("results", type=Path)
ap.add_argument("--N", type=int, default=2400)
ap.add_argument("--L", type=float, default=20.0)
ap.add_argument("--gamma", type=float, default=4.6)
ap.add_argument("--fstar", type=float, default=0.44)
ap.add_argument("--cycles", type=int, default=3)
ap.add_argument("--kills", default="25,40,55,70,85")
a = ap.parse_args()
out = a.outdir.expanduser().resolve()
out.mkdir(parents=True, exist_ok=True)
env = dict(os.environ, SEQUEL_FIELD_FRAMES="0,8,16,24")
COMMON = ["--engine", str(a.engine.expanduser().resolve()), "--dim", "3", "--gamma", str(a.gamma),
          "--fstar", str(a.fstar), "--N", str(a.N), "--L", str(a.L), "--seed", "1",
          "--cycles", str(a.cycles), "--checkpoint-every", "1", "--max-cpu-hours", "5"]


def cmd(name, extra=(), script="field_recorder.py"):
    return [sys.executable, str(TOOLS / script), *COMMON, "--outdir", str(out / name), *extra]


def done(name):
    p = out / name / "summary.json"
    return p.exists() and json.loads(p.read_text()).get("outcome") == "completed"


def run(name, extra=(), script="field_recorder.py"):
    if done(name):              # rerunning the comparison only
        return None
    t0 = time.time()
    with open(out / (name + ".log"), "a") as log:
        subprocess.run(cmd(name, extra, script), stdout=log, stderr=subprocess.STDOUT, check=True, env=env)
    return time.time() - t0


timing = {}
timing["R"] = run("R")
timing["O"] = run("O", (), "lc_subcycle.py")
timing["A"] = run("A", ("--checkpoint-cpu-minutes", "0"))

# B: killed at the given moments, resumed each time
kills, resumes = [float(x) for x in a.kills.split(",")], []
rfile = out / "B-resumes.json"
if done("B") and rfile.exists():
    resumes = json.loads(rfile.read_text())
    kills = []
extra = ["--checkpoint-cpu-minutes", "0"]
first = True
for k in (kills + [None] if kills else []):
    c = cmd("B", extra + ([] if first else ["--resume"]))
    if not first:
        ck = out / "B" / "checkpoint.npz"
        with np.load(ck) as d:
            resumes.append(dict(cycle=int(d["cycle"]), t_local=float(d["t_local"]),
                                inside_cycle="mid_phase" in d.files,
                                last_frame=int(d["mid_phase"]) if "mid_phase" in d.files else None))
    with open(out / "B.log", "a") as log:
        p = subprocess.Popen(c, stdout=log, stderr=subprocess.STDOUT, env=env)
        try:
            p.wait(timeout=k)
            print("B finished before kill at", k, "s; rc", p.returncode, flush=True)
            break
        except subprocess.TimeoutExpired:
            p.send_signal(signal.SIGKILL)
            p.wait()
            print("B killed after", k, "s", flush=True)
    first = False
    if not (out / "B" / "checkpoint.npz").exists():
        raise SystemExit("B killed before its first checkpoint: use later kill times")
else:
    pass
rfile.write_text(json.dumps(resumes))
s = json.loads((out / "B" / "summary.json").read_text())
if s.get("outcome") != "completed":
    # finish it
    with np.load(out / "B" / "checkpoint.npz") as d:
        resumes.append(dict(cycle=int(d["cycle"]), t_local=float(d["t_local"]),
                            inside_cycle="mid_phase" in d.files,
                            last_frame=int(d["mid_phase"]) if "mid_phase" in d.files else None))
    with open(out / "B.log", "a") as log:
        subprocess.run(cmd("B", extra + ["--resume"]), stdout=log, stderr=subprocess.STDOUT,
                       check=True, env=env)


def load(name):
    d = out / name
    res = {"audit": json.loads((d / "audit.json").read_text())}
    for f in ("quantities.npz", "fields.npz", "checkpoint.npz"):
        if not (d / f).exists():          # O runs lc_subcycle.py directly: no field recorder
            continue
        with np.load(d / f) as z:
            res[f] = {k: z[k].copy() for k in z.files}
    s = json.loads((d / "summary.json").read_text())
    for k in ("wall_seconds", "cpu_seconds", "engine"):
        s.pop(k, None)
    res["summary"] = s
    return res


def compare(x, y):
    diffs = []
    if x["audit"] != y["audit"]:
        diffs.append("audit rows")
    for f in ("quantities.npz", "fields.npz", "checkpoint.npz"):
        if f not in x or f not in y:
            continue
        keys = set(x[f]) | set(y[f])
        for k in sorted(keys):
            if k.startswith("mid_"):
                continue
            if k not in x[f] or k not in y[f]:
                diffs.append(f"{f}:{k} missing in one")
            elif not np.array_equal(x[f][k], y[f][k]):
                diffs.append(f"{f}:{k}")
    sx = {k: v for k, v in x["summary"].items() if k not in ("checkpoint_cpu_minutes", "checkpoints_inside_cycle")}
    sy = {k: v for k, v in y["summary"].items() if k not in ("checkpoint_cpu_minutes", "checkpoints_inside_cycle")}
    if sx != sy:
        diffs.append("summary: " + ",".join(k for k in sorted(set(sx) | set(sy)) if sx.get(k) != sy.get(k)))
    return diffs


R, O, A, B = (load(n) for n in "ROAB")
tq, tA = R["quantities.npz"]["time"], A["quantities.npz"]["time"]
first_diff = None
for i in range(min(len(tq), len(tA))):
    if any(not np.array_equal(R["quantities.npz"][k][i], A["quantities.npz"][k][i])
           for k in R["quantities.npz"] if R["quantities.npz"][k].ndim == 1 and len(R["quantities.npz"][k]) == len(tq)):
        first_diff = dict(frame_index=i, time=float(tq[i]), cycle=int(tq[i] // (tq[32] - tq[0])) if len(tq) > 32 else None)
        break
result = dict(
    experiment="E0287", engine=str(a.engine), N=a.N, L=a.L, gamma=a.gamma, fstar=a.fstar, cycles=a.cycles,
    kills_seconds=kills, wall_seconds=timing,
    O_vs_R=compare(O, R), B_vs_A=compare(B, A),
    A_first_differs_from_R=first_diff,
    A_checkpoints_inside_cycle=A["summary"].get("checkpoints_inside_cycle"),
    B_checkpoints_inside_cycle=B["summary"].get("checkpoints_inside_cycle"),
    B_resumes=resumes,
    outcomes={n: x["summary"]["outcome"] for n, x in zip("ROAB", (R, O, A, B))},
    cpu_seconds={n: json.loads((out / n / "summary.json").read_text())["cpu_seconds"] for n in "ROAB"},
    audit_failures={n: x["summary"]["audit_failures"] for n, x in zip("ROAB", (R, O, A, B))},
    worst_energy_residual={n: x["summary"]["worst_energy_residual"] for n, x in zip("ROAB", (R, O, A, B))},
    slow_episodes={n: len(x["summary"]["slow_episodes"]) for n, x in zip("ROAB", (R, O, A, B))},
)
a.results.write_text(json.dumps(result, indent=1) + "\n")
print(json.dumps(result, indent=1))

"""Does the nudge act without friction at f* 0.27, Gamma 1.8 (E0284)?

Starts one step of a settle-then-step loop from a kept checkpoint (as
tools/settle_ramp.py does: Gamma set in params, cycle and t_local reset) and
runs it for a few cycles with a given engine, with friction off (SEQUEL_MU=0),
through tools/field_recorder.py and the referee, checkpointing every cycle.

usage: l0017_nudge_pilot.py run ENGINE CHECKPOINT GAMMA CYCLES OUTDIR [SEED]
       l0017_nudge_pilot.py counting-engine NUDGE_WORKTREE OUT_ENGINE
       l0017_nudge_pilot.py compare OUT_JSON REF_STEPDIR RUN_STEPDIR ...

counting-engine copies the nudge branch's granular/ to OUT_ENGINE and adds
two counters, both only written, never read by the engine: counter slot 14
counts plate events after which the nudge moved the sphere, slot 15 those
where the move exceeded 1e-12 D (more than round-off).  The trajectory is
the nudge branch's exactly.

compare reports, per run, the first stored frame whose height field or
recorded bulk quantities differ from the reference step, the largest
difference per cycle, and the counters and EN_NUDGE (energy the nudge added)
per cycle from the per-cycle counters kept in OUTDIR/counters_by_cycle.json.
"""
import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

import numpy as np

TOOLS = Path(__file__).resolve().parent


def run(engine, ckpt, gamma, cycles, outdir, seed="16"):
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=False)
    prev = np.load(ckpt)
    data = {n: prev[n] for n in prev.files}
    assert float(data["t_local"]) == 0.0
    prm = data["params"].copy()
    prm[2] = float(gamma)
    data["params"] = prm
    data["cycle"] = np.array(0)
    np.savez(outdir / "checkpoint.npz", **data)
    import importlib.util
    spec = importlib.util.spec_from_file_location("bulk", TOOLS.parent / "referee/bulk.py")
    bulk = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(bulk)
    np.savez(outdir / "quantities.npz", time=np.zeros(0), drive_phase=np.zeros(0),
             particle_count=int(prm[0]), **{q: np.zeros(0) for q in bulk.QUANTITIES})
    (outdir / "audit.json").write_text("[]\n")
    (outdir / "summary.json").write_text(json.dumps(dict(wall_seconds=0.0, cpu_seconds=0.0,
                                                         slow_episodes=[])) + "\n")
    env = dict(os.environ, SEQUEL_MU="0", SEQUEL_FIELD_FRAMES="0,8,16,24")
    by_cycle = []
    for c in range(1, int(cycles) + 1):  # one cycle per call, to keep counters per cycle
        cmd = [sys.executable, str(TOOLS / "field_recorder.py"), "--engine", str(engine),
               "--outdir", str(outdir), "--dim", "3", "--gamma", str(gamma), "--fstar", "0.27",
               "--N", "60000", "--L", "100", "--depth", "5.42", "--seed", str(seed),
               "--cycles", str(c), "--checkpoint-every", "1", "--max-cpu-hours", "5", "--resume"]
        with open(str(outdir) + ".log", "a") as log:
            subprocess.run(cmd, stdout=log, stderr=subprocess.STDOUT, check=True, env=env)
        by_cycle.append(json.loads((outdir / "counters.json").read_text()))
        (outdir / "counters_by_cycle.json").write_text(json.dumps(by_cycle, indent=1))


def counting_engine(src, out):
    out = Path(out)
    shutil.copytree(Path(src) / "granular", out / "granular",
                    ignore=shutil.ignore_patterns("__pycache__"))
    p = out / "granular/edmd.py"
    s = p.read_text()
    old_call = "            nudge_onto_plate(i, t, S, mass, A, om, g, en)\n"
    new_call = "            nudge_onto_plate(i, t, S, mass, A, om, g, en, cnt)\n"
    old_def = ("def nudge_onto_plate(i, t, S, mass, A, om, g, en):\n")
    new_def = ("def nudge_onto_plate(i, t, S, mass, A, om, g, en, cnt):\n")
    old_body = ("        en[EN_NUDGE] += mass[i] * g * (target - S[i, SZ])\n"
                "        S[i, SZ] = target\n")
    new_body = ("        cnt[14] += 1\n"
                "        if target - S[i, SZ] > 1e-12:\n"
                "            cnt[15] += 1\n"
                "        en[EN_NUDGE] += mass[i] * g * (target - S[i, SZ])\n"
                "        S[i, SZ] = target\n")
    for o, n in ((old_call, new_call), (old_def, new_def), (old_body, new_body)):
        assert s.count(o) == 1, o
        s = s.replace(o, n)
    p.write_text(s)


def compare(out_json, ref, runs):
    ref = Path(ref)
    fr = np.load(ref / "fields.npz")
    qr = np.load(ref / "quantities.npz")
    res = dict(reference=str(ref), runs=[])
    for r in runs:
        r = Path(r)
        f = np.load(r / "fields.npz")
        q = np.load(r / "quantities.npz")
        n = len(f["field_time"])
        dif = np.abs(f["field"][:n].astype(float) - fr["field"][:n].astype(float)).reshape(n, -1).max(axis=1)
        first_field = next((k for k in range(n) if dif[k] > 0), None)
        names = [k for k in q.files if k not in ("particle_count",) and q[k].ndim == 1 and len(q[k])]
        m = len(q["time"])
        qd = np.zeros(m)
        for k in names:
            a, b = q[k][:m].astype(float), qr[k][:m].astype(float)
            qd = np.maximum(qd, np.abs(a - b) / np.maximum(np.abs(b), 1e-300))
        first_q = next((k for k in range(m) if qd[k] > 0), None)
        cc = json.loads((r / "counters_by_cycle.json").read_text())
        per = []
        prev = None
        for c in cc:
            cn = c["counters"]
            e = c.get("energy_terms", {})
            row = dict(cycle=c["cycle"], plate_events=cn["C_PLATE"], nudge_acts=cn.get("c14"),
                       nudge_acts_above_1e_12=cn.get("c15"),
                       nudge_energy=e.get("en7", e.get("EN_NUDGE")), plate_work=e.get("EN_PLATE_WORK"),
                       skip_and_tiny=cn["C_PPSKIP"] + cn["C_PLSKIP"] + cn["C_TINYPP"] + cn["C_TINYPL"])
            per.append(row)
        fpc = len(f["field_time"]) // max(len(cc), 1)
        res["runs"].append(dict(
            run=str(r), frames=n, fields_per_cycle=fpc,
            first_field_frame_differing=first_field,
            field_max_abs_diff_by_cycle=[float(dif[k * fpc:(k + 1) * fpc].max()) for k in range(len(cc))],
            first_quantity_frame_differing=first_q, quantity_frames=m,
            quantity_max_rel_diff_by_cycle=[float(qd[k * (m // len(cc)):(k + 1) * (m // len(cc))].max()) for k in range(len(cc))],
            counters_cumulative_by_cycle=per))
    Path(out_json).write_text(json.dumps(res, indent=1))
    print(json.dumps(res, indent=1)[:3000])


if __name__ == "__main__":
    cmd = sys.argv[1]
    if cmd == "run":
        run(*sys.argv[2:])
    elif cmd == "counting-engine":
        counting_engine(*sys.argv[2:4])
    elif cmd == "compare":
        compare(sys.argv[2], sys.argv[3], sys.argv[4:])

"""Find where a ride run's simulated time freezes and record the events there.

Runs the engine given by --engine (2D, the referee's construction) cycle by
cycle in chunks of 100 events per particle, like referee/long_contact.py.  At
the first chunk that advances time by exactly zero, it processes --trace
single events and records, for each, the event's particle, type, partner,
time, both spheres' riding state, the pair's gap and normal velocity, the
plate phase and acceleration.  Writes OUTDIR/freeze_trace.json.

    SEQUEL_V_CAPTURE=1e-4 uv run python tools/ride_freeze_trace.py \\
        --engine <worktree> --gamma 5 --fstar 0.3 --N 500 --depth 5 --seed 1 --outdir <dir>
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("--engine", required=True)
ap.add_argument("--gamma", type=float, required=True)
ap.add_argument("--fstar", type=float, required=True)
ap.add_argument("--N", type=int, required=True)
ap.add_argument("--L", type=float, default=100.0)
ap.add_argument("--depth", type=float, required=True)
ap.add_argument("--seed", type=int, default=1)
ap.add_argument("--cycles", type=int, default=120)
ap.add_argument("--trace", type=int, default=400)
ap.add_argument("--outdir", type=Path, required=True)
args = ap.parse_args()
sys.path.insert(0, str(Path(args.engine).expanduser().resolve()))
from granular import edmd as K   # noqa: E402
from granular.sim import Simulation  # noqa: E402

TYPES = {v: n for n, v in vars(K).items() if n.startswith("EV_") and isinstance(v, int)}
sim = Simulation(args.N, args.L, args.gamma, args.fstar, args.depth, args.seed, dim=2)
chunk = 100 * sim.N
frozen = None
while sim.cycle < args.cycles and frozen is None:
    while True:
        t0 = sim.t_local
        st = sim.run_to(sim.T, max_events=chunk)
        if st == 0:
            sim.end_cycle()
            break
        now = float(sim.ev_t[sim.tree[1]])
        if now == t0 or (st == 1 and now <= t0):
            pass
        # time reached so far is the earliest pending event time
        if st == 1:
            # run_to leaves t_local; measure progress by the earliest event
            if getattr(sim, "_last_now", None) == now:
                frozen = now
                break
            sim._last_now = now
print("cycle", sim.cycle, "frozen at", frozen, flush=True)
rows = []
S = sim.S
A, om, g = sim.A, sim.om, float(sim.P[K.P_G])
if frozen is not None:
    for _ in range(args.trace):
        i = int(sim.tree[1])
        t = float(sim.ev_t[i])
        typ = int(sim.ev_type[i])
        p = int(sim.ev_p[i])
        row = dict(i=i, t=t, type=TYPES.get(typ, typ), partner=p,
                   k_i=float(S[i, K.SK]), z_i=float(S[i, K.SZ]), vz_i=float(S[i, K.SVZ]),
                   phase=float((om * t) / (2 * np.pi) % 1.0),
                   plate_acc=float(-A * om * om * np.sin(om * t)))
        if typ == K.EV_PP and 0 <= p < sim.N:
            row.update(k_j=float(S[p, K.SK]),
                       dz_ji=float(S[p, K.SZ] - S[i, K.SZ]),
                       dx_ji=float(S[p, K.SX] - S[i, K.SX]))
        rows.append(row)
        sim.run_to(sim.T, max_events=1)
    cnt = {n: int(sim.cnt[v]) for n, v in vars(K).items()
           if n.startswith("C_") and isinstance(v, int)}
else:
    cnt = {}
args.outdir.mkdir(parents=True, exist_ok=True)
(args.outdir / "freeze_trace.json").write_text(json.dumps(
    dict(engine=str(args.engine), gamma=args.gamma, f_star=args.fstar, N=args.N,
         depth=args.depth, seed=args.seed, cycle=sim.cycle, frozen_time=frozen,
         counters=cnt, events=rows), indent=1) + "\n")

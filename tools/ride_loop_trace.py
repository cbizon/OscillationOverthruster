"""Trace a ride freeze event by event, with what each event did.

Like tools/ride_freeze_trace.py (same freeze detection: the earliest pending
event time stops moving over two chunks of 100 events per particle), but for
each traced event it records, besides the event itself, the riding state
(SK), supporter (SSUP) and cluster root (SRT) of the event's sphere and its
partner before and after the event, the pair's contact-normal vertical
component and normal closing speed before the event, and the change in every
engine counter the event caused (captures, sphere captures, cascades,
collisions).  Also counts how many spheres changed riding state over the
trace.  Writes OUTDIR/loop_trace.json.

    SEQUEL_V_CAPTURE=1e-4 uv run python tools/ride_loop_trace.py \\
        --engine <worktree> --gamma 5 --fstar 0.3 --N 1000 --depth 10 --seed 1 --outdir <dir>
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
CNT = {n: v for n, v in vars(K).items() if n.startswith("C_") and isinstance(v, int)
       and v < sim.cnt.shape[0]}
chunk = 100 * sim.N
frozen = None
last = None
while sim.cycle < args.cycles and frozen is None:
    st = sim.run_to(sim.T, max_events=chunk)
    if st == 0:
        sim.end_cycle()
        last = None
        continue
    now = float(sim.ev_t[sim.tree[1]])
    if last == now:
        frozen = now
    last = now
print("cycle", sim.cycle, "frozen at", frozen, flush=True)
S = sim.S
A, om = sim.A, sim.om


def st_of(k):
    return [float(S[k, K.SK]), int(S[k, K.SSUP]), int(S[k, K.SRT])]


rows = []
sk0 = S[:, K.SK].copy()
changed = set()
if frozen is not None:
    for _ in range(args.trace):
        i = int(sim.tree[1])
        t = float(sim.ev_t[i])
        typ = int(sim.ev_type[i])
        p = int(sim.ev_p[i])
        pair = typ == K.EV_PP and 0 <= p < sim.N
        row = dict(i=i, t=t, type=TYPES.get(typ, typ), partner=p,
                   phase=float((om * t) / (2 * np.pi) % 1.0), before_i=st_of(i))
        if pair:
            d = S[p, K.SX:K.SX + 3] - S[i, K.SX:K.SX + 3]
            dv = S[p, K.SVX:K.SVX + 3] - S[i, K.SVX:K.SVX + 3]
            dist = float(np.linalg.norm(d))
            row.update(before_j=st_of(p), nz_ji=float(d[2] / dist),
                       vn_ji=float(dv @ d / dist), gap=dist - float(S[i, K.SR] + S[p, K.SR]))
        c0 = sim.cnt.copy()
        skb = S[:, K.SK].copy()
        sim.run_to(sim.T, max_events=1)
        row["after_i"] = st_of(i)
        if pair:
            row["after_j"] = st_of(p)
        row["counters"] = {n: int(sim.cnt[v] - c0[v]) for n, v in CNT.items()
                           if sim.cnt[v] != c0[v] and n != "C_EVENTS"}
        flips = np.nonzero(S[:, K.SK] != skb)[0]
        row["n_sk_changed"] = int(flips.size)
        changed.update(int(k) for k in flips)
        rows.append(row)
args.outdir.mkdir(parents=True, exist_ok=True)
(args.outdir / "loop_trace.json").write_text(json.dumps(
    dict(engine=str(args.engine), gamma=args.gamma, f_star=args.fstar, N=args.N,
         depth=args.depth, seed=args.seed, cycle=sim.cycle, frozen_time=frozen,
         spheres_that_changed_state=sorted(changed),
         riding_at_freeze=int((sk0 == 1.0).sum()), events=rows), indent=1) + "\n")

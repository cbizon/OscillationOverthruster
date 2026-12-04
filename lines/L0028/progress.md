# L0028 Inelastic collapse — progress

## Current state (after the third run, Dec 4 11:09Z; summary `sessions/2026-12-04-L0028.json`)

Instruction: `lines/L0028/instruction.md`. Chris's entry of Dec 3 22:28 (local) asked three things
in order, plus fixes for the checker; this run did all three (oblique part of item 1: see below).
Words (Chris, D0273): **collapse** = flight times sum to a finite time before lift-off (cannot be
waited out); **finite stall** (term T0121) = finite number of events before lift-off. Engine
behaviour in plain words (event cap, overlap stop, frozen time, slow stretch).

### Results so far
1. E0254, E0256 (earlier runs): stalled ball = bottom of a pile; paper's e = 1 - 0.3 u^0.75 in
   both engines; one ball collapses exactly (d(u^(1/4))/dt = -0.3G/8); lone ball 68 fails the
   engines in exactly the three starts (above the elastic floor) where the exact model collapses
   inside the cycle; vertical two-ball stack collapses at ~2x one ball's rate; elastic floor ~2e-9.
2. E0265 (this run, `evidence/E0265-results.json`, A0959): two balls, both laws.
   - Linear law (1 - e = 0.3 u): one ball and vertical stacks never collapse; finite stall to
     lift-off (one ball from 1e-5: 107,927 bounces, lowest 5.6e-7; stacks 75k-555k events).
   - Paper's law: made-up slow vertical stacks collapse (E0256). The real pairs projected onto the
     vertical reach lift-off under both laws in 1,200-11,000 events (lowest 4e-6): the vertical
     projection does NOT reproduce the engines' failure.
   - Oblique pair (real geometry, engine's own friction/spin collision rule, tools/l0028_oblique_ref.py,
     3M-event cap, D0274): COLLAPSE under both laws. Pair approach speed x0.959-0.964 per pair
     collision over 11-13 decades, time gaps shrink by the same ratio; ends at 7.2743/7.2769 (5,12
     paper/linear), 6.7045/6.7055 (68,69), lift-off 8.0747. Friction off (diagnostic, --mu 0): no
     collapse (ratio 0.995, top disk slides off). So friction at the tilted contact drives it; the
     restitution law does not matter at these speeds. Reference floor: approach speed < ~1e-16 x
     sliding speed (0.01-0.02). Frictionless 5,12 runs went NaN after the top disk passed the side
     (no top-disk/plate collision in the tool) — only their resolvable part is used.
3. E0266 (local, partial; `evidence/E0266-results.json`, A0958): the law acted (first difference
   = a pair collision at u 0.21-0.28 in cycle 1, applied e = each law). Linear law finishes 200
   cycles on test layers f* 0.3 s1 and f* 0.4 s1; in slow stretches when stopped: f* 0.3 s2
   (cycle 31), depth 10 Gamma 5 (cycle 5), 3D Gamma 5 f* 0.44 (cycle 31). Paper: depth 10 froze in
   cycle 3; f* 0.4 s1 finished; others slow. Bulk differences 0.1-3% over common cycles.
   Stopped by me at 11:59Z: this worker has a **2-CPU quota** (cgroup cpu.max 200000/100000).
4. E0268 (Hatteras job **168077**, submitted 11:58Z, 24 h limit, 10 CPUs): the same ten runs, no
   CPU cap. Collect with `program jobs`; then `tools/l0028_e0266_summary.py` on the fetched folder.
5. E0267 (`evidence/E0267-results.json`, A0960): nudge engine. Lone squeezed ball settles at
   0.93-0.99 of u* = (G delta/0.3)^(1/2.75) ~ 4e-6, rate 1.01-1.08 of G/(2u*) (Chris's estimate
   holds). Stalled pairs: bottom ball at ~8-9e-8 (0.02 u*), ~1e7 plate events per time unit (80x),
   still finish the cycle.

## Code

- `method/collapse` (worktree `~/Projects/experiments/sequel-data/worktrees/collapse`): tools
  `l0028_two_ref.py` (`--alpha`, lowest speeds, lift-off stop), `l0028_pair_start.py`,
  `l0028_oblique_ref.py`, `l0028_nudge_settle.py`, `l0028_e0265_e0267_summary.py`,
  `l0028_evidence.py`, plus the earlier tools.
- `method/collapse-count` (worktree `.../worktrees/collapse-count`, from main 5d14505): main's
  engine + counters of plate/pair collisions below 1e-4, 1e-6, 1e-8 (count only; reproduces
  main's event count); `tools/l0028_law_run.py` (referee long-contact with `--alpha`),
  `l0028_first_diff.py`, `l0028_e0266_summary.py`, `l0028_e0266_hatteras.sh`.
- `method/nudge` worktree at `.../worktrees/nudge` (16f3334), used as an engine only.

## How to run

    D=~/Projects/experiments/sequel-data; PY=~/Projects/experiments/sequel.L0028/.venv/bin/python
    cd $D/worktrees/collapse; export PYTHONPATH=. NUMBA_CACHE_DIR=$D/tmp/L0028/nc
    $PY tools/l0028_two_ref.py --alpha 1 [--single] --t0 6.67 --s1 1e-5 [--h1 .. --h2 .. --s2=..] --e-stop 1e-30 --out o.json
    $PY tools/l0028_oblique_ref.py --engine ~/Projects/experiments/sequel.L0028 --state $D/runs/E0254/state_piston_t7.237.npz --balls 5,12 --alpha 1 --out o.json
    PYTHONPATH= $PY tools/l0028_nudge_settle.py --engine $D/worktrees/nudge --hist $D/runs/E0254/hist_piston_v0_f0.3_s2_b5.json --start-index 2694 --out o.json
    cd $D/worktrees/collapse-count; $PY tools/l0028_law_run.py --alpha 1 --referee ~/Projects/experiments/sequel.L0028/referee -- --engine $PWD --dim 2 --gamma 2 --fstar 0.3 --N 100 --L 20 --seed 1 --cycles 200 --outdir X
    Cost: oblique reference ~3.5 us/event; nudge pair to cycle end ~2 M events.
    This worker: 2 CPUs (cgroup quota). Run at most 2-3 processes; wall time = CPU time / share.
    Never match processes by a pattern your own shell's command line also contains (killed own shell).

## Jobs in flight

- Hatteras 168077 (E0268), see above. Wake timer set for its collection.

## Next

- Collect E0268: per case and law, finish / finite stall / stop; events and CPU per cycle; slow
  collision counts; bulk over common cycles. Answer item 2 in full.
- Oblique pair with the third ball (the top ball's second support) and in the full pile cut-outs:
  does the friction-driven collapse persist (expected) and at what ratio per collision.
- Then the fix: capture (lasting contact) where the model collapses; the nudge's floor as the
  comparison (it works, but at ~1e7 events per time unit under a ball).

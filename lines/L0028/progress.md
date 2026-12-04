# L0028 Inelastic collapse — progress

## Current state (after the fourth run, Dec 4 18:12Z, started by the timer; summary `sessions/2026-12-04-L0028-2.json`)

Instruction: `lines/L0028/instruction.md`. Chris's entry of Dec 3 22:28 (local) asked three things;
items 1 and 3 answered (Dec 4 11:09Z run), item 2 (linear-law test cases) waits on E0268.
Words (Chris, D0273): **collapse** = flight times sum to a finite time before lift-off (cannot be
waited out); **finite stall** (term T0121) = finite number of events before lift-off. Engine
behaviour in plain words (event cap, overlap stop, frozen time, slow stretch). New term T0124
"two-ball cut-out" (the oblique pair without the top ball's other neighbours).

### Results so far
1. E0254, E0256: stalled ball = bottom of a pile; paper's e = 1 - 0.3 u^0.75 in both engines; one
   ball collapses exactly; vertical two-ball stack collapses at ~2x one ball's rate; elastic floor ~2e-9.
2. E0265 (`evidence/E0265-results.json`, A0959): linear law: lone ball and vertical stacks finite
   stall; real pairs projected onto the vertical reach lift-off under both laws; two-ball cut-outs
   (oblique, full friction/spin rule) COLLAPSE under both laws, ratio 0.959-0.964 per pair collision,
   ends 7.2743/7.2769 (5,12), 6.7045/6.7055 (68,69), lift-off 8.0747.
3. E0269 (this run, `evidence/E0269-results.json`, A0964; checker's challenge): friction off at ONE
   contact (new flags --mu-pair, --mu-plate in tools/l0028_oblique_ref.py; default path reproduces
   E0265 exactly). Pair friction off: still collapse (x0.958-0.986, ends 6.730/6.735 and
   7.306/7.314). Plate friction off: no collapse (pair speed falls 1-2 decades, lowest 1.5e-5, top
   disk slides down: 40 deg for 5,12, 82-84 deg for 68,69); 1 of 4 reaches lift-off, 3 go NaN after
   t 8.048-8.059 (not traced). => PLATE friction drives the collapse (the line had said "tilted
   contact"; corrected in state and pinned page).
4. E0266 (local, partial, superseded by E0268): don't reuse its cycle numbers (checker).
5. E0268 (Hatteras **168077**, submitted 11:58Z Dec 4, 24 h limit, 10 CPUs) — interim read at
   18:13Z, `evidence/E0268-interim.json` (from the mirror):
   - linear: all three 2D test layers 200 cycles; depth 10 overlap stop in cycle 9 (2.2e9 events);
     3D running (cycle 112 at 6.4 CPU h, billions of collisions < 1e-8).
   - paper: f* 0.4 s1 200 cycles; f* 0.3 s1 time froze in cycle 96; depth 10 overlap stop in cycle
     3 (4.4e9 events); f* 0.3 s2 running (cycle 113); 3D running (cycle 38 — will NOT finish 200
     in 24 h; ends at the Slurm limit ~11:58Z Dec 5).
   - per_cycle.json of the 3D paper run lags its summary (rows 30, cpu_now 68 s) — check why.
   - quantities.npz are not in the mirror: `program fetch` the artifact after the job ends, then
     `tools/l0028_e0266_summary.py` (collapse-count branch) on it for the bulk comparison.
6. E0267 (`evidence/E0267-results.json`, A0960): nudge. Lone ball settles at 0.93-0.99 of u* ~ 4e-6;
   stalled pairs at ~8-9e-8, ~1e7 plate events per time unit; runs stop at the cycle end 7.45,
   BEFORE lift-off 8.07 (say so; checker).

## Code

- `method/collapse` (worktree `~/Projects/experiments/sequel-data/worktrees/collapse`): tools
  `l0028_two_ref.py` (`--alpha`, lowest speeds, lift-off stop), `l0028_pair_start.py`,
  `l0028_oblique_ref.py` (--mu, --mu-pair, --mu-plate), `l0028_e0269_summary.py`, `l0028_nudge_settle.py`, `l0028_e0265_e0267_summary.py`,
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
    Always pass --max-events 3000000 to the oblique reference (default 300M = ~17 min).
    Cost: oblique reference ~3.5 us/event; nudge pair to cycle end ~2 M events.
    This worker: 2 CPUs (cgroup quota). Run at most 2-3 processes; wall time = CPU time / share.
    Never match processes by a pattern your own shell's command line also contains (killed own shell).

## Jobs in flight

- Hatteras 168077 (E0268). Wake timer set for Dec 5 ~00:00Z (330 min from 18:30Z) to collect the
  3D linear and f* 0.3 s2 paper runs; the job's end (Slurm limit ~11:58Z Dec 5) starts the line anyway.

## Next

- Collect E0268 when it ends: per case and law, finish / finite stall / stop; events and CPU per
  cycle; lowest impact speeds INSIDE the slow stretches (counters PL/PP_lt_1e-8, C_TINY*); bulk
  over common cycles. Replace all local E0266 numbers. Answer item 2 in full; write E0268 outcome.
- Three-ball calculation: the cut-out with the top ball's second support, does the plate-friction
  collapse persist.
- Then the fix: capture (lasting contact) where the model collapses.
- Run pytest with --basetemp under sequel-data/tmp/L0028 (checker: it wrote to ~/.tmp).

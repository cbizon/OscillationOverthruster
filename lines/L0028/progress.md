# L0028 Inelastic collapse — progress

## Current state (after the first run, Dec 4 00:59Z; summary `sessions/2026-12-03-L0028.json`)

- **Reading of Chris's opening entry (Dec 3 19:53 local).** "The problematic ball" = the ball
  in the two shaken-box-experiment runs (E0246, contact method off) whose last 2,000 traced events were
  all plate collisions at one instant: stationary walls f* 0.3 seed 2, internal ball 5
  (exported id 38); shaken box f* 0.3 seed 1, ball 68. "Single ball simulation" = that ball alone
  on the same plate, from its own exact state at chosen moments, in both engines (D0260).
  "The model of e that goes to 1" = the paper's e = 1 - 0.3 u^0.75 for u < 1, else 0.7.
- **Done (E0254, outcome falsified; `evidence/E0254-results.json`, artifact A0930,
  `runs/E0254/`).** Pinned: `lines/L0028/pinned/what-happens.md`, `pinned/sequence.svg`.
  1. The ball is not alone. It is the bottom of a close-packed pile (balls 12 and 16 above ball 5;
     69 and 58 above ball 68), hit alternately by the plate and the balls above for most of a cycle;
     speeds fall to 5e-14; the ball above last touches it 4e-13 before time freezes (it is still
     there — only the clock is stuck on the bottom ball's plate events).
  2. Alone, from states before the squeeze (impact speed 1.5e-3, 5.6e-4, 2.8e-5), it never stalls
     in either engine and matches the exact model (2e-6 relative over 2,000 bounces). Alone from the
     squeezed state (5e-14): branch engine freezes after 12 bounces; main grinds 1.6 million bounces
     and gains speed by round-off (to 9e-8).
  3. Smallest stalling simulation: two balls (the bottom ball + any one ball on it); all four pairs
     stall (branch: frozen time or an overlap stop; main: about 1e-9 time per 1,000 events).
  4. Freeze versus grind = zero-gap booking in `plate_gap_root` (branch, from L0009): it books a
     touch shorter than 2e-14 at the bracket's lower end / steps back to gap >= 0, i.e. the same
     instant. Patching main's two choices into a scratch copy made the branch identical to main
     (1,647,766 plate events, same end time). Patching only the bracket exit did not act.
  5. Restitution in code: branch `granular/edmd.py:149`, main `granular/edmd.py:77`, B set in
     `sim.py` = 0.3. Measured on 33,215 collisions: matches to round-off for u >= 1e-6; below
     about 1e-10 collisions are exactly elastic (round-off).
  6. Exact model (plate-frame reference, D0259): one ball pressed on the plate collapses in finite
     time, d(u^(1/4))/dt = -0.3 G/8; checked on 24.6 million stepped bounces (ball 68 alone from
     9.7e-7 rests at 7.13, lift-off 8.07). From the squeezed states it rests 0.010 (piston) and
     0.005 (box) after, while the engine freezes earlier — so the frozen instant is numerical.
- Record times: several records of this run were written with times ahead of the clock;
  corrected by the appended D0261 (never edit committed records, Chris's B0012 ruling).

## Code

Branch `method/collapse` (worktree `~/Projects/experiments/sequel-data/worktrees/collapse`), from
`method/box` 910c02c; 90df1f9 holds all tools:
`tools/l0028_ball_history.py` (replay, every event of one ball in the stall cycle),
`l0028_one_ball.py` (ball alone, `--engine DIR` for main), `l0028_reference.py` (plate-frame
reference + averaged tail), `l0028_few_balls.py` (cut-out of chosen balls at a time; `--state`
npz cache), `l0028_plot.py` (pinned SVG).

## How to run

    D=~/Projects/experiments/sequel-data; cd $D/worktrees/collapse
    export PYTHONPATH=. NUMBA_CACHE_DIR=$D/tmp/L0028/nc
    PY=~/Projects/experiments/sequel.L0028/.venv/bin/python    (uv sync in the line worktree)
    $PY tools/l0028_ball_history.py --run $D/runs/E0246/layers/piston_v0_f0.3_s2.json --ball 5 --out h.json
    $PY tools/l0028_one_ball.py --hist h.json --start-index 2694 --keep 3000 [--engine ~/Projects/experiments/sequel.L0028] --out o.json
    $PY tools/l0028_reference.py --hist h.json --start-index 2694 --out r.json
    $PY tools/l0028_few_balls.py --run RUN.json --t 7.237 --balls 5,12 --state s.npz --out f.json
    $PY tools/l0028_plot.py --data $D/runs/E0254 --out lines/L0028/pinned/sequence.svg

## Jobs in flight

None. No wake timer set.

## Next

- Two-ball plate-frame reference (bottom ball + one ball resting on it; start with the vertical,
  normal-only case, then the real oblique geometry of balls 5 and 12): does the pair collapse in
  exact arithmetic, and how fast?
- On the single ball: what capture onto the plate below a speed v (the stuck-ball rule) changes
  against the exact collapse (the skipped bounces are lower than v^2/2G and last 8 v^(1/4)/(0.3 G)),
  as the basis of a proposed fix.

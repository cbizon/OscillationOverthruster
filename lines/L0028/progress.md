# L0028 Inelastic collapse — progress

## Current state (after the second run, Dec 4 03:33Z; summary `sessions/2026-12-03-L0028-2.json`)

- **Reading of Chris's opening entry (Dec 3 19:53 local).** "The problematic ball" = the bottom
  ball of the two stalled shaken-box-experiment runs (E0246, method off): stationary walls f* 0.3
  seed 2, ball 5; shaken box f* 0.3 seed 1, ball 68. "Single ball simulation" = that ball alone
  on the same plate from its own states (D0260). Closing condition read as: the collapse explained
  for the real geometry, plus a fix (capture rule) with its error bounded by the exact model.
- **Open question to Chris (asked Dec 4 01:34Z, still open):** accept lasting contact as the
  model's own end state, so a fix should capture? Default applied: yes.

### Done
1. E0254 (first run): stalled ball = bottom of a pile; sequence of events (pinned); e law
   confirmed in both engines; one-ball exact collapse law d(u^(1/4))/dt = -0.3G/8; freeze vs
   grind = zero-gap booking in `plate_gap_root`.
2. E0256 (this run; `evidence/E0256-results.json`, artifact A0934, `runs/E0256/`):
   - Lone-ball threshold: ball 68 alone finishes from impact 2.3e-4 ... 1.2e-5, stalls from
     3.8e-6, 2.8e-6 (and 9.7e-7): stall exactly where exact rest falls inside the window
     (cycle end 7.4536). Below the elastic floor (5e-10 ... 5e-14) main gets through by round-off.
     Branch engine also overlap-stopped once from 3.6e-8 (exact rest after the window).
   - Two-ball vertical stack (`tools/l0028_two_ref.py`): collapses, W=(2E)^(1/8) linear in
     integral of G, c = 0.078-0.082 (single 0.0375; same code single 0.039). 3 of 4 starts rest
     before lift-off; the most energetic start reaches lift-off first. From squeezed states the
     pair would rest 0.005 (piston) / 0.002 (box) after the engine froze.
   - Elastic floor ~2e-9 at plate speed 2.3 (5e-10 at 0.25), via the engine's own collide_wall.
   - Patch file `tools/patches/l0028_main_plate_root.diff` reproduces main exactly (1,647,766).
   - Capture (`--v-rest`): acts once and finishes the cycle whenever the ball reaches v before the
     engine breaks; from 3.8e-6 the branch engine breaks before 1e-7. No capture from 2.3e-4.
   - Main's energy gain from the squeezed lone ball: bounce energy 1.6e-27 -> 4.3e-15 per unit
     mass (piston), 1.7e-27 -> 1.6e-16 (box, at the event cap).

## Code

Branch `method/collapse` (worktree `~/Projects/experiments/sequel-data/worktrees/collapse`),
latest 465de4c. Tools: `l0028_ball_history.py`, `l0028_one_ball.py` (`--engine DIR`,
`--v-rest V`), `l0028_reference.py` (one-ball plate-frame reference), `l0028_few_balls.py`,
`l0028_plot.py`, `l0028_two_ref.py` (vertical two-ball reference, `--single`),
`l0028_elastic_cutoff.py`, `l0028_e0256_summary.py`, `patches/l0028_main_plate_root.diff`.

## How to run

    D=~/Projects/experiments/sequel-data; cd $D/worktrees/collapse
    export PYTHONPATH=. NUMBA_CACHE_DIR=$D/tmp/L0028/nc
    PY=~/Projects/experiments/sequel.L0028/.venv/bin/python
    $PY tools/l0028_one_ball.py --hist $D/runs/E0254/hist_box_v0_f0.3_s1_b68.json --start-index 1500 --keep 500 [--v-rest 1e-6] [--engine ~/Projects/experiments/sequel.L0028] --out o.json
    $PY tools/l0028_two_ref.py --t0 7.0 --s1 1e-5 [--h2 1e-9 --s2=-3e-5] [--single] --e-stop 5e-19 --out two.json
    (a 1e-5 -> 1e-9 two-ball run is ~34+34 million collisions, 10-30 min single-core)
    Negative numbers to argparse need `--s2=-3e-5`.

## Jobs in flight

None. No wake timer set.

## Next

- Exact reference for the real oblique pair (balls 5 and 12; 68 and 69): disks with friction
  and spin, contact normal off-vertical. Both balls feel the same acceleration, so the centre
  separation vector is still linear in time between collisions: the pair contact is a quadratic
  in time with exact coefficients; only the friction/spin collision rule is new. A third ball
  (the second support of the top ball) may be needed to keep it from sliding off. Does it
  collapse, at what rate c?
- Capture for the pair: what capturing the bottom ball at v (and the ball resting on it) changes
  against the exact pair collapse; propose a capture speed between the engine's breakdown
  (~1e-7 lone ball, test layers' engine) and dynamics that matter (bounce height v^2/2G).
- Keep the CPU-time measurement in the tools (the logs of this run did not record it).

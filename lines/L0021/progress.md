# L0021: Checking Moon et al. 2004

Chris's request (lines/L0017/instruction.md, Nov 29 22:30): "Start a new line
checking Moon results - I'm not sure I believe them. I think that there might
be some insufficiently slow loops and things like that." Made active by Chris
Nov 30 17:42Z. No line instruction file yet.

## What is known

- Paper: Moon, Swift, Swinney, PRE 69, 031301 (2004), arXiv cond-mat/0308541
  (sha256 a3c53a84...; download again into `sequel-data/tmp/L0021-*` and
  render pages with `uv run --no-project --with pypdfium2 --with pillow`;
  don't use tmp/fetch, other lines empty it).
- All conditions read from the figures: `evidence/E0188-moon-conditions.json`;
  table in `pinned/moon-protocols.md` (updated Nov 30 20:30Z per checker).
  - Fig 4 jump tests: 65500 spheres, 100x100, H~6, periodic. (a) Gamma 3.0
    f* 0.27 squares-with-friction -> "unstable stripe-like", last frame
    shown 80T (run length NOT stated); (b) 3.0/0.44 stripes, 132T;
    (c) 4.0/0.40 moving peaks, 198T. Moon switched Gamma AND f* from an
    unstated flat state.
  - Fig 1 onset loop: quasi-2D 8900 in 200x10, H~4, f* 0.3, step 0.1,
    40 + 20 cycles a step; frictionless 2.8->1.5->2.8 (by eye onset 1.95 up,
    1.7 down); frictional 3.5->2.1->3.5 (2.6 up, 2.5 down).
  - Fig 3: 181390 in 200x200, H~4, 3.0/0.27, wall friction removed -> disorder
    in ~20 cycles, last frame 90T.
- Collision model identical to this engine's (granular/sim.py constants).
- Depth convention: N (pi/6) / (Lx Ly 0.58): 5.92 for Fig 4 (D0159), 4.02 for
  Fig 1 (D0165).

## Periodic-box engine (branch `method/periodic-box`, worktree
`sequel-data/worktrees/periodic-box`, commit 525065f)

- `Simulation(..., box_width_y=Ly, periodic=True)`; kernel flags IP[I_PX],
  IP[I_PY]; P[P_LY], P[P_HY] (0 = square). collide_pp unchanged signature;
  collide_pp_sep + pair_separation give the nearest image (D0163).
  Periodic placement keeps centres rmax+0.001 from the sides (D0164).
- Tools: `tools/field_recorder.py` reads SEQUEL_BOX_Y and SEQUEL_PERIODIC=1;
  non-square 3D box -> 1D height profile along x (2 D bins), like 2D.
  settle_ramp.py unchanged (env passes through). `tools/periodic_check.py`
  for bit-identity/timing.
- E0189 (`evidence/E0189-results.json`): frozen tests 74 pass; tests/
  test_periodic.py 8 pass; walls bit-identical to main; ~8% slower with
  walls (1.45 -> 1.56 CPU-s/cycle at N 2400). Moon box frictionless
  ~1.25 CPU-s/cycle on the Mac.
- The repo's own tests/ folder (other files) was re-run per file in the
  background at the end of the Nov 30 20:06Z run; result in the summary
  (run them with `--basetemp sequel-data/tmp/L0021-pytest/...`; never the
  default pytest temp folder).
- Running tests on the branch: use `/Users/bizon/Projects/experiments/sequel.L0021/.venv/bin/python -m pytest`
  from the worktree (`uv run` there fails: research-programs path source).
  Run referee/tests and tests/ separately (duplicate basenames).
- Submitting: from the line worktree, `--tree engine=method/periodic-box`,
  command `uv run python ../engine/tools/settle_ramp.py ../engine $ROBOROBO_OUT/loop ...`.

## Jobs in flight (Hatteras)

| experiment | job | what | started | expected end |
| --- | --- | --- | --- | --- |
| E0188 | 166900 (seed 21), 166901 (22), 166902 (23) | jump test: settle at Gamma 1.5, f* 0.27, then Gamma 3.0 for exactly 3000 cycles; N 65500, L 100, depth 5.92, SEQUEL_MU=0, fields 4/cycle, main engine (walls) | Nov 30 19:06Z, commit 7222990 | ~Dec 2 |
| E0190 | 166910 (seed 31), 166911 (32), 166912 (33) | Moon onset loop as they ran it: periodic 200x10, N 8900, depth 4.02, f* 0.3, SEQUEL_MU=0, Gamma 2.8..1.5..2.8 step 0.1 (27 steps), exactly 60 cycles a step, blocks of 20 cycles, fields frames 0,16 | Nov 30 20:25Z, commit f49379a + branch 525065f | ~Nov 30 21:30-22:00Z |

E0188 output: `$ROBOROBO_OUT/jump/step-000-g1.5`, `step-001-g3.0`; progress
in mirror `out/jump/step-001-g3.0/blocks.json`. At 20:30Z still in step 0
(about 1h20 in).
E0190 output: `$ROBOROBO_OUT/loop/step-NNN-gX.X/` with blocks.json (three
20-cycle blocks a step; the last block is Moon's measured 20 cycles),
`loop/ramp.jsonl`. Both use the default per-step guard of 20 CPU-h in
settle_ramp (never binds: a step is ~75 CPU-s).

## Timers

- Nov 30 22:30Z: collect E0190.
- Dec 1 07:09Z: follow E0188.

## Next

1. Collect E0190 (`program jobs`), compute per step the mean amplitude of
   the last 20-cycle block, apply the registered rule (threshold = half the
   mean of the Gamma 2.8 amplitudes at loop start and end; onset up / down;
   width >= 0.2 in 2 of 3 seeds = reproduced, <= 0.1 = not; amplitude at
   2.8 must be >= 4x that at 1.5 or the threshold is meaningless). Write a
   small committed script and an evidence file; a pinned plot of amplitude
   against Gamma (down and up branches, three seeds) is the natural pinned
   item for this line.
2. Register and submit the settle-then-step version of the same loop
   (min 200, max 3000 cycles a step, 50-cycle blocks, three seeds,
   settle_ramp default rule), Hatteras, no CPU cap (pass
   --max-cpu-hours-per-step 500). Worst case ~27 x 3000 x 1.25 s = 28 CPU-h
   a seed.
3. E0188: confirm blocks.json has finite amplitudes once Gamma 3.0 passes
   50 cycles (checker's request); when done, label last 500 cycles with
   tools/pattern_shape.py, pictures at 80, 500, 1000, 2000, 3000. If squares:
   repeat with periodic sides and from a flat state at a different f*.
4. Later: the frictional onset loop (3.5 -> 2.1 -> 3.5) needs the nudge
   contact method (friction stalls without it); belongs with L0022.

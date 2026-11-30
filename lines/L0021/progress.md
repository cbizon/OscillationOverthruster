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

## E0190 result (collected Nov 30 22:06Z)

- Moon's frictionless onset loop, 60 cycles a step, seeds 31-33, artifacts
  A0668 (31), A0667 (32), A0666 (33). `evidence/E0190-results.json`, made by
  `tools/l0021_e0190_loop.py OUT 31=DIR 32=DIR 33=DIR` (DIR = fetched
  `out/loop/loop`; note the doubled `loop/loop` in the fetched folder).
  Plot: `tools/l0021_loop_plot.py lines/L0021/pinned/onset-loop-amplitude.svg`
  (reads the evidence only).
- Registered rule: widths 0.1/0.2/0.0 -> not reproduced (outcome falsified).
  Onsets down 1.9/2.0/2.0, up 2.0/2.2/2.0. Five-times-floor check: present
  at 1.9, gone at 1.8 down; back at 1.9 up, all seeds.
- Moon-like amplitude (strongest mode at phase 0 = plate mid-height going
  up, D0166) gives 0.0/0.7/0.7 by the same rule: an artefact of the up
  branch above 2.0 ending in mode 7 (vs 8-9 down) at ~60% amplitude, which
  pulls the threshold and hovers near it. Wavelength history effect is a
  separate finding (proposed direction).
- 1.9 going up still growing through 60 cycles in all seeds.
- E0190 cpu: 1.658 + 1.458 + 1.399 = 4.5 CPU-h (~3.2 CPU-s/cycle on Hatteras).

## Jobs in flight (Hatteras)

| experiment | job | what | started | expected end |
| --- | --- | --- | --- | --- |
| E0188 | 166900 (seed 21), 166901 (22), 166902 (23) | jump test: settle at Gamma 1.5, f* 0.27, then Gamma 3.0 for exactly 3000 cycles; N 65500, L 100, depth 5.92, SEQUEL_MU=0, main engine (walls) | Nov 30 19:06Z | ~Dec 2 (2-day Slurm limit: may need continuing) |
| E0191 | 166927 (seed 41), 166928 (42), 166929 (43) | same onset loop settled at every step: settle_ramp default rule, 50-cycle blocks, min 200 max 3000 cycles a step, --max-cpu-hours-per-step 500, branch method/periodic-box 525065f, line commit 83c49d3 | Nov 30 22:03Z | 5-24 h a seed; worst case 72 h > 2-day limit, then continue from checkpoint |

E0188: at 22:00Z still in step 0 (settling at 1.5, ~3 h in); output
`$ROBOROBO_OUT/jump/step-000-g1.5`, `step-001-g3.0`.
E0191: output `$ROBOROBO_OUT/loop/step-NNN-gX.X/` (blocks.json has 50-cycle
blocks). Judge by D0167: last 20 cycles of each step, computed from
fields.npz spec (the script's `blocks` field reads blocks.json, which for
E0191 is 50-cycle blocks: adapt `steps()` to compute the last-20-cycle
corrected amplitude from spec with settle_ramp's formula, and report the
last 100 cycles too). Also report unsettled steps (summary.json).

Note: E0191's registration and D0166-D0167 carry `at` 22:20Z by mistake;
committed 22:03:19Z (commit 83c49d3), before submission at 22:03:22Z.

## Timers

- Dec 1 06:10Z: follow E0191.
- Dec 1 07:09Z: follow E0188.

## Next

1. E0191: collect when done (program jobs); if a seed hits the 2-day limit,
   continue it with --input from its last checkpoint. Judge as registered;
   compare with E0190 on the same window; redraw the pinned plot with both
   loops (add the settled loop as a second row or panel).
2. E0188: confirm blocks.json has finite amplitudes once Gamma 3.0 passes
   50 cycles (checker's request); when done, label last 500 cycles with
   tools/pattern_shape.py, pictures at 80, 500, 1000, 2000, 3000. If squares:
   repeat with periodic sides and from a flat state at a different f*.
3. Before any frictional run on the periodic branch: repeat the checker's
   stall comparison (sequel-data/checker/L0021-2/probe3.py) with >= 10 seeds
   per geometry; find whether stuck pairs meet through a periodic side.
4. Later: the frictional onset loop (3.5 -> 2.1 -> 3.5) needs the nudge
   contact method (friction stalls without it); belongs with L0022.
5. A physical claim ("Moon's frictionless hysteresis is not reproduced")
   needs a second contact method or insensitivity shown, plus the settled
   loop; not proposed yet.

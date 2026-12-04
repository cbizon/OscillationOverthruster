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

(E0191's registration and D0166-D0167 carry `at` 22:20Z by mistake; committed
22:03:19Z, before submission 22:03:22Z; corrected in the Dec 1 line note.)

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

## E0191 result (collected Dec 1 05:20Z)

- Settled onset loop, seeds 41 (A0678), 42 (A0674), 43 (A0673); all 81 steps
  settled in 200-650 cycles, none at the 3000 cap, no slow episodes/audit
  failures; 17.28 CPU-h total. `evidence/E0191-results.json` by
  `tools/l0021_e0191_loop.py OUT 41=DIR@A0678 42=DIR@A0674 43=DIR@A0673`
  (DIR = fetched `out/loop/loop`, doubled again). fields.npz checksums match
  the manifests.
- Registered (last 20 cycles): widths 0.0/0.2/0.0 -> not reproduced
  (prediction supported). Last 100: 0.1/0.2/0.3 (formally "reproduced").
  Moon-like 20 and 10: 0.0/0.0/0.0. Five-times count: present 1.9, gone 1.8
  down; back at 1.9 up, all seeds, all measures (same as E0190).
- Gamma 1.9-2.1: intermediate fluctuating state on both branches, 50-cycle
  blocks 0.35-0.75, strongest Moon-like mode sometimes k=1. The settle rule
  (two 100-cycle means within 2 block SE, SE from only two blocks) passes
  these while still moving: weak rule here.
- Top of loop: all seeds back to mode 8 at 1.05-1.09 (E0190's 6/7-wave end
  states were a fast-stepping transient).
- Pinned plot redrawn with both loops (tools/l0021_loop_plot.py reads both
  evidence files). To look at an SVG: `uv run --no-project --with resvg-py`
  (no fonts, text missing; cairo is absent).

## E0197 result (collected Dec 2 05:10Z)

- All 18 holds judged: `evidence/E0197-results.json` by
  `tools/l0021_e0197_hold.py OUT KEY=DIR@A....` (DIR = fetched
  `out/hold/hold`, doubled). Keys/artifacts: flat 1.9: 51 A0701, 52 A0702,
  53 A0703; flat 2.0: A0700, A0694, A0705; flat 2.1: A0695, A0698, A0704;
  pattern 1.9: A0696, A0697, A0699; pattern 2.0: A0688, A0689, A0690;
  pattern 2.1: A0691, A0692, A0693 (seeds 51, 52, 53 in that order).
- Verdict "no hysteresis": all nine pairs "same". Last-500 means pattern/flat:
  1.9: 0.61/0.61 (all seeds); 2.0: 0.47/0.43, 0.46/0.44, 0.53/0.45;
  2.1: 0.86/0.86. Meet within 50-250 cycles at 1.9 and 2.1 (pattern-2.1-51
  dipped to 0.3 for ~500 cycles, back by 1250). At 2.0 blocks swing
  0.33-0.77 all hold from both starts.
- Wave pattern (`tools/l0021_e0197_modes.py`, `evidence/E0197-modes.json`,
  added after the data): 1.9 -> 9 waves in all six runs; 2.1 -> 8 waves in
  all six (even from a 9-wave start, seed 53); 2.0 -> 8 and 9 share power.
- Amplitude not monotonic: 0.61 at 1.9, 0.45 at 2.0, 0.86 at 2.1.
- Cost 45.4 CPU-h (job records). Pinned plot
  `lines/L0021/pinned/two-start-holds.svg` by `tools/l0021_hold_plot.py`
  (reads the two evidence files only).
- Fetching: `program fetch` of many artifacts in a row lost the first two
  from tmp/fetch before the copy (A0688, A0689); copy each one right after
  its fetch.

## E0215 result (collected Dec 2 19:20Z)

- "no hysteresis": all six pairs same. `evidence/E0215-results.json`,
  `evidence/E0215-modes.json` by the two E0197 tools, keys/artifacts:
  flat-1.8-61 A0829, pattern-1.8-61 A0822, flat-1.8-62 A0827,
  pattern-1.8-62 A0823, flat-1.8-63 A0830, pattern-1.8-63 A0824,
  flat-1.85-61 A0833, pattern-1.85-61 A0817, flat-1.85-62 A0821,
  pattern-1.85-62 A0818, flat-1.85-63 A0820, pattern-1.85-63 A0819.
- Last-500 amplitude 0.071-0.075 at 1.8 (5 waves, 73-76%), 0.111-0.114 at
  1.85 (6 waves, 81-87%), from either start, reached in the first 1-2
  blocks. Five-times floor: 1.8 below in all; 1.85 seed 62 above (quiet
  flat start 0.016). 33.5 CPU-h. Audits clean.
- Pinned hold plot: five panels; `tools/l0021_hold_plot.py` reads E0215 and
  E0197 evidence; seeds drawn by order (first/second/third).

## E0188 result (collected Dec 2 19:25Z)

- `evidence/E0188-results.json` by `tools/l0021_e0188_shapes.py OUT PNGDIR
  21=DIR@A0839 22=DIR@A0842 23=DIR@A0844` (DIR = fetched `out/jump/jump`;
  windows built in memory). Pictures `evidence/E0188-pictures/s<seed>-c<C>.png`.
- Verdict: "stripes or disordered moving (Moon supported)": registered
  doubt prediction falsified. 21, 22 mixed, k 2 (50 D), corr_2 0.68,
  corr_100 0.05/0.06; 23 squares k 3 (diagonal (2,2) lattice ~35 D),
  psi4 0.77, corr_100 0.81, squares from cycle 500. At 80 all mixed.
  Moving rule (mixed and corr_100 < 0.5) is D0202, fixed after first
  values; any threshold 0.06-0.81 gives the same count.
- Seed 21 fails the settle rule at the end but has no trend (steady ~1.4 from cycle 500; see Dec 3 review below). Jump after 200,
  250, 250 cycles. 136.0 CPU-h. Audits clean.

## Jobs in flight (Hatteras)

| experiment | jobs | what | started | expected end |
| --- | --- | --- | --- | --- |
| E0219 | 167643 (seed 24), 167645 (25), 167649 (26) | squares jump test with periodic sides: periodic branch 525065f, SEQUEL_PERIODIC=1, square box, otherwise as E0188 (N 65500, L 100, depth 5.92, f* 0.27, 1.5 -> 3.0, 3000 cycles, SEQUEL_MU=0); line commit 41823ce | Dec 2 19:28Z | seeds 24, 25 ~Dec 4 10:30Z; seed 26 ~Dec 4 14:00Z |

Checked Dec 4 08:16Z (mirror, `program jobs`): seed 25 (167645) COMPLETED,
artifact A0956, 3000 cycles at 3.0, 36.6 CPU-h, job record
`evidence/E0219/hatteras-167645.json`. Seed 24 at 2950, seed 26 at 2400 of
3000 (~35 s/cycle, so seed 26 ends ~14:00Z). Audits clean, no slow episodes;
recent 50-cycle amplitudes 1.0-1.1 in all three (not judged). All three run at
~187 events per sphere per cycle at 3.0 (checker, from audit/counter
differences); the summary's events_per_particle_cycle counts settling events
too and is inflated (more for 26, which settled 300 cycles): take rates from
the audit file or counter differences. Each job end starts the line; no timer.

Plan for judging (B0021, data volume): fetch ONE seed, copy its
`out/jump/jump` folder into `sequel-data/tmp/L0021-e0219/<seed>`, delete
tmp/fetch/<A>, next seed; run the shape tool on all three; empty the copies.

Judge with `tools/l0021_e0188_shapes.py` (step folder names are the same:
step-001-g3.0), compare with E0188 side by side; output
`evidence/E0219-results.json`, pictures `evidence/E0219-pictures/`.

## Timers

- None. (Dec 3 12:00Z check done: no forced jump needed.)

## Disk

- `~/Projects` is a 10 GB network volume (`df -h ~/Projects`), separate
  from `~` (196 GB). Only 0.7-2 GB free on Dec 2 19:30Z. Fetch one artifact
  at a time, copy what is needed, delete `tmp/fetch/<A>` and copies
  promptly. E0219 fetch: ~108 MB per seed.

## Checker's Dec 3 review (answered Dec 4 08:17Z)

- Seed 21 of E0188 is not growing: slope -0.001 per 1000 cycles, mean 1.41
  (sd 0.11) from cycle 500 (`evidence/E0188-amplitude-trend.json` by
  `tools/l0021_block_trend.py OUT SEED=blocks.json@A....`, mirror blocks).
  Line state corrected.
- Data volume blocker recorded: B0021.
- Events rate corrected above.

## Checker's Dec 1 review (answered Dec 1 06:27Z in the line state)

- Call the settled loop "mostly 200 to 300 cycles a step near the onset",
  not a slow limit; the E0197 holds are the slow-ramp check.
- Wavelength: settled seeds 42, 43 went down with 9 waves, came up with 8;
  only the weak 6/7-wave states vanished. Don't say "no memory".
- When E0197 is judged: phrase as "no bistability at Gamma 1.9, 2.0, 2.1
  over 3000 cycles; flat at 1.8 and patterned at 2.2 on both branches of
  both loops"; if inconclusive, show the block series of disagreeing pairs.

## Next

1. E0219: seed 25 done (A0956); 24 and 26 end ~08:45Z and ~14:00Z (job end
   wakes the line; nothing to do until all three are done); judge; if periodic
   sides give squares in 2 of 3, walls decided E0188's outcome; otherwise
   this engine agrees with Moon's Fig. 4a after long runs.
2. The onset part is answered for this engine (no hysteresis 1.8-2.1). A
   physical claim ("Moon's frictionless hysteresis is not reproduced")
   needs a second contact method or insensitivity; not proposed yet; waits
   on L0022's nudge method.
3. Before any frictional run on the periodic branch: repeat the checker's
   stall comparison (sequel-data/checker/L0021-2/probe3.py) with >= 10 seeds
   per geometry.
4. Later: frictional onset loop (3.5 -> 2.1 -> 3.5) needs the nudge
   contact method; belongs with L0022.
5. Take every record's `at` from `date -u`.

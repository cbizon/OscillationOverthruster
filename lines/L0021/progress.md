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

## Jobs in flight (Hatteras)

| experiment | jobs | what | started | expected end |
| --- | --- | --- | --- | --- |
| E0188 | 166900 (seed 21), 166901 (22), 166902 (23) | jump test: settle at Gamma 1.5, f* 0.27, then Gamma 3.0 for exactly 3000 cycles; N 65500, L 100, depth 5.92, SEQUEL_MU=0, main engine (walls) | Nov 30 19:06Z | sbatch limit 5 days (no continuation needed). Settling ~190 s/cycle; Gamma 3.0 ~41 s/cycle. Seed 21 at 3.0 since 05:27Z Dec 1, 150 cycles by 07:10Z, amplitude 1.29-1.36, ends ~Dec 2 16:00Z. Seeds 22, 23 failed the settle rule at 200 cycles (noise-level amplitudes 0.01-0.04), still settling at 07:29Z; each block 2.6 h. Evidence `evidence/E0188-progress-2026-12-01.json` |
| E0197 | 166968-166985 (see below) | two-start holds: settle at S (1.5 flat / 2.8 pattern), then exactly 3000 cycles at G; periodic branch 525065f, line commit d446c4b, --max-cpu-hours-per-step 1e6 (no cap, D0176) | Dec 1 05:22-05:32Z | ~3 CPU-h each (6300-6450 CPU-s per hold). Ended by 07:29Z: 166975 (A0688), 166977 (A0689), 166979 (A0690), 166981 (A0691), all pattern-start, clean; hold amplitudes at 2.0 drift 0.7 -> 0.35-0.6, at 2.1 stay 0.86 |

E0197 job map (G, seed, start): 166968 1.9/51/flat, 166969 1.9/51/pattern,
166970 1.9/52/flat, 166971 1.9/52/pattern, 166972 1.9/53/flat,
166973 1.9/53/pattern, 166974 2.0/51/flat, 166975 2.0/51/pattern,
166976 2.0/52/flat, 166977 2.0/52/pattern, 166978 2.0/53/flat,
166979 2.0/53/pattern, 166980 2.1/51/flat, 166981 2.1/51/pattern,
166982 2.1/52/flat, 166983 2.1/52/pattern, 166984 2.1/53/flat,
166985 2.1/53/pattern. Output `$ROBOROBO_OUT/hold/` (fetched: probably
`out/hold/hold`). Judge: `tools/l0021_e0197_hold.py OUT flat-2.0-51=DIR@A....
pattern-2.0-51=DIR@A.... ...` (keys start-gamma-seed). Fetch into tmp/fetch
then copy to a private `tmp/L0021-*` folder at once (other lines empty
tmp/fetch).

## Timers

- Dec 1 09:45Z: collect and judge E0197.
- Dec 1 15:32Z: follow E0188 (have seeds 22, 23 left settling?).

## Checker's Dec 1 review (answered Dec 1 06:27Z in the line state)

- Call the settled loop "mostly 200 to 300 cycles a step near the onset",
  not a slow limit; the E0197 holds are the slow-ramp check.
- Wavelength: settled seeds 42, 43 went down with 9 waves, came up with 8;
  only the weak 6/7-wave states vanished. Don't say "no memory".
- When E0197 is judged: phrase as "no bistability at Gamma 1.9, 2.0, 2.1
  over 3000 cycles; flat at 1.8 and patterned at 2.2 on both branches of
  both loops"; if inconclusive, show the block series of disagreeing pairs.

## Next

1. E0197: collect when done (program jobs), judge by the registered rule,
   write outcome; add the holds to the pinned plot or a second pinned plot
   (amplitude through the hold, both starts, per Gamma). If "no
   hysteresis", the onset-loop part of the line has its answer for this
   engine; the physical claim still needs a second contact method.
2. E0188: runs to the end within its 5-day limit (no continuation); seed 21
   finite at 3.0 (confirmed); confirm 22, 23 once they reach 3.0; when done, label last 500 cycles with
   tools/pattern_shape.py, pictures at 80, 500, 1000, 2000, 3000. If squares:
   repeat with periodic sides and from a flat state at a different f*.
3. Before any frictional run on the periodic branch: repeat the checker's
   stall comparison (sequel-data/checker/L0021-2/probe3.py) with >= 10 seeds
   per geometry; find whether stuck pairs meet through a periodic side.
4. Later: the frictional onset loop (3.5 -> 2.1 -> 3.5) needs the nudge
   contact method (friction stalls without it); belongs with L0022.
5. A physical claim ("Moon's frictionless hysteresis is not reproduced")
   needs a second contact method or insensitivity shown; not proposed yet.

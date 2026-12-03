# L0017: Slow loops

## What this line does

Steps Gamma slowly up and down near the onset of patterns, letting each step
settle, to see whether the onset is hysteretic. At f* 0.44 (stripes), Chris
read the result as no hysteresis (instruction of Nov 29). The line now runs the
same settle-then-step loop at lower frequencies, where experiments see
squares and hysteresis, and determines the pattern that forms.

Chris's plan (lines/L0017/instruction.md, Nov 29): if the lower frequencies
also show no hysteresis and the patterns are square-like, **open a new line**:
the hypothesis is that hysteresis depends on friction. Caveat from Chris: Moon
(2004) seems at odds with that. What Moon, Swift and Swinney, PRE 69, 031301
(2004) say, from the arXiv abstract (cond-mat/0308541): frictionless MD gives
onset about 30% lower than experiment, and only stripes; squares and hexagons
need friction. Melo, Umbanhowar and Swinney (1995, patt-sol/9507003) report
about 20% hysteresis for squares (low f) and little or none for stripes.

## Done

- f* 0.44, no friction, seed 1: fixed-rate loops (25, 100 and 400 cycles a
  step: E0058/E0060, E0064, E0069) and the settle-then-step loop (E0090;
  200 to 400 cycles a step, settled by rule D0056).
  - Same window for all (last 100 cycles of each step): the gap at Gamma 2.2
    is 0.039 D at 400 cycles a step and 0.021 settled; at 2.25 it is 0.069
    and 0.048. The 400-cycle values are in `evidence/E0069-last100.json`
    (tools/l0017_last100.py on fetched A0064); the whole-step values there
    reproduce E0069 exactly. The largest whole-step gap at 400 cycles is
    0.103 at Gamma 2.25 (0.101 at 2.2); the E0069 outcome text said "0.103 at
    2.2", which is a slip.
- **E0144** (Nov 30): pattern shape in the fast pass, f* 0.27 to 0.44, 190
  steps, tools/pattern_shape.py + tools/l0017_shape_survey.py.
  - By eye: squares at f* 0.27 and 0.30, squares and stripes at 0.33, stripes
    at 0.38 and 0.44. Wavelength 33 D at 0.27, 20 D at 0.44.
  - Registered labels were stricter: falsified on the way up (f* 0.27: 4
    squares out of 9; f* 0.44: 0 stripes out of 7, all "mixed", a labyrinth
    still forming). The way down holds.
  - At f* 0.27 the fast-pass way down stays square to Gamma 1.75; the way up
    forms squares at about 1.9.
  - The classifier treats a step as "patterned" from a band variance of
    0.05 D^2, which is too low. Real onset is near 0.5. Use 0.5 for the
    settled loops and say so.
- **E0162, all five runs** (1.85 and 1.9 collected Nov 30 about 09:15Z, jobs
  166478/166479, A0455/A0454; 1.7 and 1.8 about 10:20Z, jobs 166476/166477,
  A0456/A0458; 1.95 collected Dec 1 05:10Z, job 166480, A0460, 8.2 CPU-h).
  tools/l0017_quench.py over all five -> evidence/E0162-interim.json;
  tools/l0017_quench_snapshots.py -> evidence/E0162-snapshots.png/.json. Each
  settles a square pattern at 2.2 (amplitude last 100 cycles 1.62 to 1.70,
  wavelength 33 D) then drops:
  | target | seed | cycles | A last 100 | band var | shape | snapshot |
  | --- | --- | --- | --- | --- | --- | --- |
  | 1.7 | 11 | 200 | 0.027 | 0.03 | (flat) | flat by cycle 25 (block 2 amplitude 0.034) |
  | 1.8 | 12 | 300 | 0.93 | 2.69 | mixed | patches of squares with defects; last 25-cycle block 0.81 |
  | 1.85 | 13 | 200 | 1.52 | 5.24 | squares | perfect square lattice, unchanged |
  | 1.9 | 14 | 200 | 1.63 | 5.97 | squares | same |
  | 1.95 | 15 | 400 | 1.11 | 4.39 | squares | disordered squares with defects, moving; 25-cycle blocks 1.03 to 1.27 |
  Fast pass (E0144) band variance up/down: 1.7 0.03/0.70, 1.8 0.05/3.27,
  1.85 0.07/3.73, 1.9 0.61/4.34, 1.95 4.49/5.10. All settled by the rule; no slow episodes,
  worst energy residual 4.6e-13 (the 1.95 run). The steady amplitude at 1.85/1.9 is a
  standing square pattern locked at half the drive frequency (checker
  verified). Wording rule from the checker: say "the square pattern survives
  the drop", not "points to hysteresis", until E0147's way up is there; 1.85
  and 1.7 and 1.8 were below the patterned threshold on the fast pass's way up,
  1.9 just above it, 1.95 clearly patterned (checker's correction, Dec 1).
  **1.8 resolved: held (E0196, collected Dec 1 11:50Z, job 166967, A0730,
  6.16 CPU-h).** Continued 400 cycles from the end of the 300-cycle step (first
  stored field of the continuation identical to the last of the old step).
  25-cycle blocks rose 0.88 -> 1.35 by cycle 425 after the drop, then 1.376 to
  1.383 for the last 275 cycles; last 100 cycles A 1.380, wander 0.006, band
  var 4.37, squares, psi4 0.996. Snapshots: defects heal into a clean lattice
  (evidence/E0196-snapshots.png). The 0.74 dip was a transient. Lesson: the
  settle rule can stop a quench run mid-rearrangement; new quench runs use a
  fixed 400 cycles after the drop (D0182).
  The 1.95 range "1.03 to 1.27" is over all 400 cycles after the drop; the
  last-100 range is 1.04 to 1.25 (checker, Dec 1).
  **1.95 resolved: not locked (E0203, collected Dec 1 16:58Z, job 167125,
  A0776, 4.84 CPU-h; outcome falsified).** Continued 400 cycles (cycles 400 to
  800 after the drop; continuity exact, copied steps' checksums match E0162).
  Last 100 cycles A 1.157, wander 0.158 (limit 0.05), band var 4.53, shape
  'mixed' (psi4 0.76, psi2 0.43); 25-cycle blocks 1.055 to 1.316 over the new
  400 cycles, 1.03 to 1.32 over all 800, no trend. Snapshots
  (evidence/E0203-snapshots.png): square cells with defects, still moving,
  some joined into short stripes. Patterned but unsteady. Plot uses 1.157.
- **E0145 (f* 0.38 loop) collected Dec 3 02:05Z** (job 166323, A0891,
  72.15 CPU-h, all 25 steps, 7300 cycles). tools/settle_loop_gap.py (now takes
  a 4th arg WHAT for loops other than f* 0.44; skips the E0069 comparison) ->
  evidence/E0145-results.json; tools/l0017_shape_survey.py f038=DIR:25 (the
  registered 25 cycles) -> evidence/E0145-shape.json, -shape-strip.png.
  - All settled (200 to 600 cycles), 0 slow episodes, worst residual 7.3e-12.
  - Stripes: 11 of 12 patterned steps (band var >= 0.5), one mixed (down
    2.25); wavelength 25 D. Onset up between 2.0 and 2.05.
  - Last-100 gap within -0.02..+0.03 except Gamma 2.0: up 0.110, down 0.450,
    gap 0.34. Down 2.0 step (step 18, 550 cycles): 25-cycle blocks ~0.54 for
    300 cycles then 0.53 -> 0.444, ~0.016 per 100 cycles at the end. Down 1.95
    collapses 0.34 -> 0.06 in 100 cycles. Outcome 'supported' by the rule
    (gap at one Gamma only), single gap continued as E0228 (D0222, D0223).
- **E0163 (f* 0.30 loop) collected Dec 3 05:30Z** (job 166481, A0892,
  73.04 CPU-h, all 25 steps, 6650 cycles). Fetched A0892:out/loop (348 MB;
  the loop dir is out/loop/loop), tools/settle_loop_gap.py DIR E0163
  evidence/E0163-results.json WHAT; tools/l0017_shape_survey.py
  f030=DIR:25 -> evidence/E0163-shape.json, -shape-strip.png; drift fits
  -> evidence/E0163-onset-detail.json. Outcome **falsified** on (iii).
  - All settled (200 to 450 cycles), 0 slow episodes, worst residual 6.2e-12.
  - Squares: 11 of 14 patterned steps (2 mixed: down 1.9, 1.95; 1 stripes:
    up 1.9, a curved square lattice by eye); wavelength 33 D.
  - Last-100 gap: 1.85 0.826 (up 0.071, down 0.897), 1.9 0.148 (0.954 /
    1.102), 1.95 0.082 (1.029 / 1.111); elsewhere -0.012..+0.037. Up forms
    pattern at 1.9 within 50 cycles; down vanishes at 1.8 (0.67 -> 0.05 in
    150 cycles).
  - 1.85 not steady: up 200 cycles, blocks 0.055 -> 0.083, slope +0.035 /
    +0.012 per 100 (last 100 / 200 cycles); down 350 cycles, 0.98 -> 0.886,
    slope -0.016 / -0.011. Down 1.85 picture: square patch beside flat area.
  - Both 1.85 branches continued 1000 cycles: E0230 (D0227).
- **E0147 (f* 0.27 loop) collected Dec 3 08:00Z** (job 166325, A0897,
  78.05 CPU-h, all 17 steps, 4300 cycles, no step near the 20 CPU-h cap).
  Fetched A0897:out/loop (231 MB; loop dir out/loop/loop).
  tools/settle_loop_gap.py DIR E0147 evidence/E0147-results.json WHAT;
  tools/l0017_shape_survey.py f027=DIR:25 -> evidence/E0147-shape.json,
  -shape-strip.png. Outcome **inconclusive** (falsify rule needs two
  neighbouring Gammas; prediction's "largest gap <= 0.06" fails at 1.8).
  - All settled (200 to 500 cycles), 0 slow episodes, worst residual 4.1e-12.
  - Squares: 13 of 13 patterned steps, wavelength 33 D both branches.
  - Last-100 gap 1.326 at 1.8 (up 0.0553 flat, 300 cycles, blocks 0.04-0.06;
    down 1.3812, blocks 1.378-1.383); elsewhere |gap| <= 0.0041; 1.85 1.521
    both ways.
  - Way up 1.85 (500 cycles): flat 200 cycles (blocks 0.051 -> 0.077), then
    squares over 175 cycles (0.22 -> 1.51), level 1.52. Down 1.7: 0.67 ->
    0.017 within 50 cycles.
  - So the 300-cycle flat way up at 1.8 may be too short -> E0231.
- **E0162 judged Dec 3** (tools/l0017_quench_vs_loop.py ->
  evidence/E0162-results.json, reads only committed evidence). Way up flat
  at 1.7 and 1.8 only. Quench minus way up: 1.7 -0.006; 1.8 +1.325 (E0196
  end state 1.380); 1.85 within 0.003 (three seeds); 1.9 +0.001; 1.95 -0.558
  (E0203's moving pattern 1.157 vs the loop's locked 1.715). Outcome
  **inconclusive**, same reason as E0147. The interim file is kept as is (the
  plot reads its per-run steps).
- Checker (Dec 3 05:32Z run review), answered Dec 3 08:30Z: state now says
  any f* 0.30 hysteresis verdict rests on 1.85 alone; f* 0.30 way-down 1.9 and
  1.85 squares have wavelength 25 D (verified in E0163-shape.json); tests run
  with --basetemp under sequel-data/tmp; 'ended' taken after the last commit.
- **E0202 (two more 1.85 quench seeds) collected Dec 3** (A0780 seed 16,
  A0782 seed 17; 7.39 + 7.88 CPU-h). Both 1.85: locked squares, A last 100
  1.520 / 1.523, wander 0.003 / 0.006; A cycles 100-200 after the drop 1.378 /
  1.350 (tools/l0017_window_amp.py) vs seed 13's 1.52. Seed 16's 2.2 step
  ended 'mixed' (wavelength 50, psi4 0.20), so by registration not judged;
  seed 17 held. Outcome supported. evidence/E0202-results.json, -snapshots.png.
- **E0228 (f* 0.38 way-down Gamma 2.0 continued 1000 cycles) collected Dec 3
  09:25Z** (job 167706, A0898, 7.04 CPU-h). Fetched A0898:out/loop (loop dir
  out/loop/loop). New tool tools/l0017_continuation.py OUT LOOPDIR PREV NEW
  REF_EVIDENCE (continuity, copied checksums vs REF's "files", windows
  last100/600-800/800-1000, 25-cycle blocks, slope over last 400 cycles) ->
  evidence/E0228-results.json (+ l0017_quench.py, shape_survey :25,
  quench_snapshots on steps 6, 18, 19 -> E0228-snapshots.png/.json).
  Outcome **supported (decayed)**: continuity exact, 38 copied files match
  A0891; last 100 0.1005 (way up 0.1104, gap -0.010); 600-800 0.101 vs
  800-1000 0.103; blocks ~0.44 for 150 cycles, fall to ~0.10 by cycle 525,
  then 0.075-0.118, slope +0.003/100; band var 0.081 (way up 0.080).
  So f* 0.38 has no gap anywhere. Plot: tools/l0017_amplitude_plot.py now has
  LOOP_CONT (loop-step continuations replace that branch's point; E0230,
  E0231 (a) go there too).
- Checker (Dec 3 07:55Z run review), answered Dec 3: D0231 -- when judging
  E0231 report each run's slope_last400 next to the 1.85 build-up rate
  (0.01-0.015 D per 100 cycles), word 'flat' as 'no squares within N
  cycles', and call flat-but-rising runs unresolved in prose. Timestamps
  from date -u at writing.
- Checker (Dec 1 16:56Z run review): state's 1.95 sentence now says 'a moving
  pattern between squares and short stripes (shape label mixed)' (done Dec 3).
- Checker (Dec 1 11:47Z run review): legend no longer says 'held' (fixed this
  run); state now quotes the 25-cycle 0.66 low / 0.81 end for the 1.8 dip
  instead of the 10-cycle 0.74; take every 'at' from date -u when written.
- Analysis recipe used for E0196 (works): `program fetch A....:out/loop`, make
  tmp/<X>job/out and symlink out/loop -> tmp/fetch/<A>/out/loop/loop, then
  `uv run python tools/l0017_quench.py tmp/<X>-quench.json tmp/<X>job` and
  `tools/l0017_quench_snapshots.py OUT.png OUT.json <loop>/step-00N-g...`.
- Pinned: `amplitude-vs-gamma.svg` (tools/l0017_amplitude_plot.py, redraw
  after each collection) and `pattern-by-frequency.svg`
  (tools/l0017_pattern_figure.py, needs the fetched A0057 fields).

## Engine note

The branch method/mu0-unmodified (765c1f0), which all earlier loops used, is
gone from the repository. New loops run main's engine with SEQUEL_MU=0 (D0115).
A pilot showed it matches to 1e-14 until the first landing, then diverges
chaotically.

## Jobs in flight (Hatteras)

| experiment | f* | job | Gammas | cap |
| --- | --- | --- | --- | --- |
| E0230 up | 0.30 | 167727, submitted Dec 3 05:33Z from a5d7830, 3-day limit, ~9 CPU-h | way-up Gamma 1.85 (step 5) continued as new step 6, fixed 1000 cycles (input A0892:out/loop, steps 0-5 copied); started step 6 OK | guard 200 CPU-h |
| E0230 down | 0.30 | 167728, submitted Dec 3 05:33Z from a5d7830, ~11 CPU-h | way-down 1.85 (step 19) continued as new step 20, fixed 1000 cycles (steps 0-19 copied) | guard 200 CPU-h |
| E0146 | 0.33 | 166324 | 1.6 to 2.2 and back, step 0.05 (25 steps) | 95 CPU-h total and 20 CPU-h per step |
| E0231 (a) | 0.27 | 167743, submitted Dec 3 08:02Z from 70cb5f2, 3-day limit, ~17 CPU-h, ends ~Dec 4 01:00Z | way-up Gamma 1.8 (E0147 step 2) continued as new step 3, fixed 1000 cycles (input A0897:out/loop, steps 0-2 copied, seed 1) | guard 200 CPU-h |
| E0231 (b) | 0.27 | 167744, Dec 3 08:03Z, ~24 CPU-h, ends ~Dec 4 08:00Z | seed 2: fresh start 1.6 (settle rule), then 1.8 fixed 1000 cycles | guard 200 CPU-h |
| E0231 (c) | 0.27 | 167745, Dec 3 08:03Z, ~24 CPU-h | seed 3, same as (b) | guard 200 CPU-h |

E0145 to E0147 were submitted Nov 30 01:45Z from commit 2959c0d; E0162 and
E0163 Nov 30 04:14Z from adee3fe. All have a 5-day wall limit, store height
snapshots (SEQUEL_FIELD_FRAMES=0,8,16,24) and keep checkpoints from Gamma
1.5 to 2.5. The snapshot check is done: at Nov 30 04:10Z every first step
had `fields_kept` > 0 (401 at 100 cycles for E0145). Rechecked by timer at
Nov 30 08:10Z (evidence/E0145-E0147-check-20261130.json): all three RUNNING
6:23 h, first step finished and second under way in each; fields_kept =
4 x cycles + 1 at every step; audits clean (worst 1.7e-13); 50 to 58, 79 to
88 and 111 CPU-s a cycle at f* 0.38, 0.33, 0.27. No new timer set: job ends
restart the line.

Status at Dec 1 05:15Z: E0145 (0.38) on 2.15 (step 9); E0146 (0.33) finished
1.8, on 1.85; E0147 (0.27) finished 1.7, 1.8, 1.85 (1.85 took 500 cycles to
settle), 150 cycles into 1.9; E0163 (0.30) on 1.95, 50 cycles in. All audits
clean, no slow episodes.

Status at Nov 30 10:20Z (mirror step logs; a step counts as finished only
once the next step's folder exists): E0145 (0.38) finished 1.7 and 1.75, on
1.8; E0146 (0.33) finished 1.6, 150 cycles into 1.65; E0147 (0.27) finished
1.6, 100 cycles into 1.7 (about 81 CPU-s a cycle); E0163 (0.30) finished 1.6,
50 cycles into 1.65.

**The loops' step amplitudes are not in the mirror** (still true for E0146 and E0231). `program jobs` copies
only *.json, *.log etc.; ramp.jsonl (with amplitude_mean_last100) and the
npz files are not copied, and a running job is not an artifact, so it can't
be fetched. Read them when each job ends.

**Per-step cap (D0134).** E0145 to E0147 also stop a step at 20 CPU-hours:
about 1300, 850 and 650 cycles at f* 0.38, 0.33, 0.27, not 3000. E0162 and
E0163 have 60 CPU-hours a step. On collection read the last line of each
ramp.jsonl: a step that ended 'cpu_budget' is reported as cut by the cap,
unsettled, and continued with no total cap and a per-step cap of at least
3000 cycles' worth (100 CPU-h at f* 0.27, 75 at 0.33, 50 at 0.38).

Measured speed on Hatteras (first step): E0145 58 CPU-s a cycle, E0146 95,
E0147 120. The registrations assumed about 80 at f* 0.27. **Consequence:**
E0146 and E0147 will hit their 95 CPU-h total cap (and maybe the 5-day wall)
partway down. Chris said not to stop for CPU limits (D0125). When they end,
continue each loop: `program submit ... --input <artifact of the ended job>:loop`
with a command that copies `$ROBOROBO_IN/loop` to `$ROBOROBO_OUT/loop` and
reruns the same settle_ramp.py command without `--max-cpu-hours-total`
(settle_ramp skips completed steps, and resumes an interrupted step from its
checkpoint). Check the input path layout with a dry look at the artifact
first. The same applies to E0163 if the wall limit stops it.

## Moon et al. (2004), read this run (for L0021, L0022)

Their onset loop (Fig. 1) is quasi-2D (8900 spheres, 200 D long), f* 0.3,
Gamma 3.5 to 2.1 with friction and 2.8 to 1.5 without, steps 0.1, 40 cycles + ten f/2 frames (20 cycles) averaged, about 60 a step, and is "weakly hysteretic" both
with and without friction. Their frictionless "stripes only" (Fig. 4) is 3D,
65500 spheres in 100 D, flat start jumped to square conditions, shown to about 200 cycles; restitution down to 0.3 tried without stable patterns. Table:
lines/L0021/pinned/moon-protocols.md. The PDF text was extracted with a
zlib scan in tmp (Greek symbols lost).

Status at Dec 3 02:13Z (mirror): E0146 (0.33) on step 17 (1.95 down) of 25;
E0147 (0.27) on step 16 (1.6), its last; E0163 (0.30) on step 24 (1.6), its
last. E0228 started step 19 from step 18's checkpoint.

## Next

000. When the E0231 jobs end: fetch each (A....:out/loop). Use
   tools/l0017_continuation.py for (a) (ref evidence/E0147-results.json if it
   has a files list, else E0147-shape.json); report slope_last400 per D0231. For (a): continuity
   (first stored field of step 3 = last of step 2; copied steps' checksums =
   A0897's, in evidence/E0147-shape.json). For each run's 1.8 step: last-100
   amplitude, means of cycles 600-800 vs 800-1000, 25-cycle blocks, band
   variance and shape (last 25 cycles), snapshots. Judge per run (formed >=
   0.5 and patterned; flat < 0.1, band var < 0.5, means within 0.03; else
   unresolved) and overall (2 of 3). For (b), (c) also check the 1.6 step
   settled flat. Redraw the plot (the f* 0.27 1.8 way-up point should use
   (a)'s step 3; draw seeds 2, 3 as extra points) and drop the E0147 NOTE.
   If flat in 2 of 3: propose the physical-result path (second contact
   method, finer grid 1.7-1.85), as closes_when says.

00. When the E0230 jobs end: fetch both (A....:out/loop); tools/l0017_continuation.py
   (LOOPDIR 5 6 / 19 20, ref evidence/E0163-results.json); add E0230 to LOOP_CONT
   in the plot tool with a 'replaces' block in the evidence; continuity check
   (first stored field of the new step = last of step 5 / step 19; copied
   steps' checksums = A0892's, sha256 in evidence/E0163-shape.json), last-100
   amplitude, means of cycles 600-800 vs 800-1000, 25-cycle blocks, shape,
   snapshots. Judge by E0230's registration (gap <= 0.06 closed; >= 0.5 with
   both branches level within 0.03 held; else unresolved). Write E0230's
   outcome (E0163's stays falsified by its rule). Redraw the plot with the
   continuations replacing the 1.85 points (add to new_series, as for quench
   continuations) and drop the E0163 NOTE.

0. (Done Dec 3 09:25Z: E0228 collected, decayed; see Done.)

1. (Done Dec 3: E0202 collected; kept for the recipe.) When E0202 ended: fetch each seed (`A....:out/loop`), run the recipe above (use a
   tmp subfolder named L0017-...). Judge each seed by its registration (flat /
   held / unresolved, last 100 of 400 cycles) and also report A over cycles
   100-200 after the drop (blocks 5-8 of A_by_25_cycles) to compare with seed
   13 (1.52 over cycles 100-200). Check step 0 at 2.2 settled into squares.
   Write outcomes + evidence, update the state's quench statements and the
   plot (add E0202 to quench_points in tools/l0017_amplitude_plot.py: several
   seeds at 1.85 -> draw each).
2. (Done Dec 3 08:00Z: E0147 collected, E0162 judged; see Done.)
3. On collection of the loops: `program fetch`, tools/settle_loop_gap.py
   (check its branch assignment handles these Gamma lists), then
   tools/l0017_shape_survey.py LABEL=DIR:25 (the registered window; E0145 used 25). Redraw both pinned files
   (generalise l0017_pattern_figure.py to the settled loops). Continue any
   loop stopped by a cap (see above).
4. Judge: gap over the last 100 cycles against the wandering.
5. Lines L0021 (Moon check) and L0022 (friction and hysteresis) were opened
   as proposed; they run when Chris activates them.

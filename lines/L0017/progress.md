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
- **E0162 partial** (collected Nov 30 about 09:15Z, the 1.85 and 1.9 runs, jobs
  166478 and 166479, artifacts A0455 and A0454; tools/l0017_quench.py ->
  evidence/E0162-interim.json). Both settled at the minimum: 250 cycles at
  2.2, then 200 at the target. At 2.2: squares, wavelength 33 D, last-100
  amplitude 1.63 and 1.62. After the drop: still squares, wavelength 33 D,
  amplitude 1.52 (1.85) and 1.63 (1.9), band variance 5.2 and 6.0 D^2
  (fast pass way up: 0.07 and 0.61; way down 3.7 and 4.3). The amplitude
  after the drop is remarkably steady: 25-cycle blocks within 0.006 of each
  other over the last 100 cycles (0.32 at 2.2). Look at the snapshots
  before trusting that. Cost only 35 to 43 CPU-s a cycle (cluster nodes
  faster than E0147's, and fewer events at higher Gamma). Not yet judged:
  needs E0147's settled way up at 1.85 and 1.9.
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
| E0145 | 0.38 | 166323 | 1.7 to 2.3 and back, step 0.05 (25 steps) | 95 CPU-h total and 20 CPU-h per step |
| E0146 | 0.33 | 166324 | 1.6 to 2.2 and back, step 0.05 (25 steps) | 95 CPU-h total and 20 CPU-h per step |
| E0147 | 0.27 | 166325 | 1.6, 1.7, 1.8, 1.85, 1.9, 1.95, 2.0, 2.1, 2.2 and back (17 steps) | 95 CPU-h total and 20 CPU-h per step |
| E0162 | 0.27 | 166476 (1.7, seed 11), 166477 (1.8, seed 12), 166480 (1.95, seed 15) still running; 166478 (1.85) and 166479 (1.9) collected | quench test: 2.2 then the target | none (60 per step) |
| E0163 | 0.30 | 166481 | 1.6 to 2.2 and back, step 0.05 (25 steps) | none (60 per step) |

E0145 to E0147 were submitted Nov 30 01:45Z from commit 2959c0d; E0162 and
E0163 Nov 30 04:14Z from adee3fe. All have a 5-day wall limit, store height
snapshots (SEQUEL_FIELD_FRAMES=0,8,16,24) and keep checkpoints from Gamma
1.5 to 2.5. The snapshot check is done: at Nov 30 04:10Z every first step
had `fields_kept` > 0 (401 at 100 cycles for E0145). Rechecked by timer at
Nov 30 08:10Z (evidence/E0145-E0147-check-20261130.json): all three RUNNING
6:23 h, first step finished and second under way in each; fields_kept =
4 x cycles + 1 at every step; audits clean (worst 1.7e-13); 50 to 58, 79 to
88 and 111 CPU-s a cycle at f* 0.38, 0.33, 0.27. No new timer set: job ends
restart the line (E0162 first, about 17 h after 04:14Z).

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

## Next

1. On collection of the other E0162 runs: `program fetch`, then
   `uv run python tools/l0017_quench.py evidence/E0162-results.json DIRS...`
   over all five fetched job folders (tmp/fetch/A..../<stamp>). Compare each
   target's last-100 amplitude with E0147's way-up value at the same Gamma
   when E0147 gets there (it was still on its 1.7 step at Nov 30 09:10Z;
   1.85 and 1.9 are its 4th and 5th steps). Then write the E0162 outcome and
   judge against its registration. Look at the post-drop height snapshots
   (the amplitude is suspiciously steady).
2. On collection of the loops: `program fetch`, tools/settle_loop_gap.py
   (check its branch assignment handles these Gamma lists), then
   tools/l0017_shape_survey.py LABEL=DIR:100. Redraw both pinned files
   (generalise l0017_pattern_figure.py to the settled loops).
3. Judge: gap over the last 100 cycles against the wandering.
4. Lines L0021 (Moon check) and L0022 (friction and hysteresis) were opened
   as proposed; they run when Chris activates them (their progress files say
   what to do first).

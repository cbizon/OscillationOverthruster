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

## Done (newest first)

- **Dec 4 12:48Z run (started by job 167998 ending).** Collected **E0259 =
  supported**: A0961 (7.36 CPU-h). Way-down 1.65 and 1.6 settled at 200
  cycles, last100 0.0268/0.0262 vs up 0.0222/0.0228 (gaps +0.0046/+0.0034),
  band var 0.025/0.016. 46 copied files' sha256 match E0146's list; 23 step
  records identical. Whole loop last100 gap -0.053 (1.9) .. +0.050 (2.1).
  evidence/E0259-results.json (settle_loop_gap over 25 steps), -shape.json.
  Amplitude plot's f* 0.33 panel now reads E0259-results.json (NOTES empty);
  pattern figure SOURCES 0.33 = E0259-shape.json / A0961. Pattern figure
  tiles had to be rebuilt for every f* (tiles are not kept): A0898 and A0057
  exceed the 1000 MB fetch limit, so fetch parts: `A0898:out/loop/step-019-g2.0/fields.npz`,
  `A0057:mu0-3d-f0.44`; A0891 as `A0891:out/loop`.
- **Dec 4 run (started by six job ends).** Collected E0230, E0231, E0146.
  - **E0231 (f* 0.27, Gamma 1.8 way up, 1000 cycles) falsified = hysteresis
    at 1.8 for this engine.** Flat in 3 of 3: (a) seed 1 continuation A0927
    (job 167743, 15.15 CPU-h): last100 0.0481, 600-800 0.0498 / 800-1000
    0.0524, band var 0.052, slope +0.002/100; continuity exact, 6 copied files
    match A0897. (b) seed 2 = **A0936** (job 167744, 20.19 CPU-h): 0.0525,
    0.048/0.052, var 0.053, slope +0.003. (c) seed 3 = **A0935** (job 167745,
    20.09): 0.0574, 0.056/0.055, var 0.056, slope +0.001. NB the artifact
    numbers are crossed relative to the job order; seeds read from
    summary.json. 1.6 steps settled flat (200 cycles, var 0.017-0.018).
    1.85 build-up rate was 0.01-0.015/100 (D0231): these are 4-20x smaller.
    evidence/E0231-results.json (has `replacements` + `extra_points` for the
    plot), -shape.json, -snapshots.svg/.png/.json.
  - **E0230 (f* 0.30, 1.85 both branches +1000 cycles) falsified = gap held.**
    Up A0910 (167727, 11.90 CPU-h): 0.0541, 0.0595/0.055, var 0.086, slope
    -0.001. Down A0917 (167728, 12.80): 0.8823, 0.9007/0.8784 (diff 0.022 <=
    0.03), var 2.11, squares wavelength 25 D, blocks wander 0.78-0.92, slope
    -0.010. Gap 0.828. Continuity exact, 12 + 40 copied files match A0892.
    evidence/E0230-results.json (`replacements`), -shape.json, -snapshots.*.
  - **E0146 (f* 0.33 loop) supported on 23 of 25 steps.** Job 166324 FAILED
    on its 95 CPU-h total cap (96.87 CPU-h) before way-down 1.65 and 1.6.
    All 23 settled (200-650 cycles), worst residual 4.4e-12. Last-100 gap
    -0.053 (1.9) .. +0.050 (2.1); onset 1.85-1.9 both ways; near onset 5 of
    10 patterned steps stripes, 3 squares, 2 mixed; up: stripes 1.9-2.0,
    squares 2.15-2.2; down: squares 2.15-2.0, stripes 1.95-1.9. Wavelength
    25 D. evidence/E0146-results.json, -shape.json, -shape/f033.png.
  - Submitted **E0259** (finish E0146 without the cap; D0268: runs from the
    current commit, engine unchanged since 2959c0d) and **E0260** (window
    width at f* 0.27, D0269). See jobs table.
  - Tools: l0017_continuation.py takes REF "-" for fresh runs;
    l0017_quench_snapshots.py takes LABEL=STEPDIR and writes a labelled .svg
    next to the .png (checker's Dec 3 finding 2); l0017_amplitude_plot.py
    reads `replacements` lists and draws `extra_points` as triangles;
    l0017_pattern_figure.py rewritten: `tiles FSTAR FETCH TILE_DIR` per f*
    (sources in its SOURCES table), then `draw OUT.svg TILE_DIR`. Pinned
    pattern figure now from the settled loops.
  - Checker Dec 3 (run 3) finding 1 (the '11 of 12' striped count at f* 0.38)
    is moot: the new state no longer gives that count.
  - Shared tmp/fetch was emptied twice by other lines during this run
    (B0014); fetch, reduce and delete promptly.
- **E0228 (Dec 3)**: f* 0.38 way-down 2.0 continued 1000 cycles, the stripes
  melted (0.1005 vs way up 0.110). No gap at f* 0.38.
- **E0147 (f* 0.27 loop)**: squares 13/13 patterned steps, wavelength 33 D;
  only gap at 1.8 (up 0.0553, down 1.3812). Outcome inconclusive.
- **E0163 (f* 0.30 loop)**: squares; gap 0.826 at 1.85 (and 0.148/0.082 at
  1.9/1.95, step-length differences). Outcome falsified.
- **E0145 (f* 0.38 loop)**: stripes, wavelength 25 D; no gap after E0228.
- **E0162/E0196/E0202/E0203 (quench test, f* 0.27)**: squares dropped from
  2.2 hold at 1.8 (1.380 after 700 cycles), 1.85 (three seeds, 1.52), 1.9;
  die at 1.7; 1.95 moving pattern (1.157). Outcome inconclusive.
- **E0144**: fast-pass shapes: squares 0.27/0.30, mixed 0.33, stripes
  0.38/0.44; patterned threshold band variance 0.5.
- **f* 0.44** (E0058-E0090): no hysteresis; settled-loop last-100 gaps
  within -0.045..+0.057 (E0090).

## Engine note

The branch method/mu0-unmodified (765c1f0), which all earlier loops used, is
gone from the repository. New loops run main's engine with SEQUEL_MU=0 (D0115).
A pilot showed it matches to 1e-14 until the first landing, then diverges
chaotically.

## Jobs in flight (Hatteras)

| experiment | job | what | commit | expected |
| --- | --- | --- | --- | --- |
| E0260 down 1.775 | 168003 | from E0147 step 14 (way-down 1.8 squares) to 1.775, fixed 1000 cycles (new step 15) | cae7b12 | ~20 CPU-h |
| E0260 down 1.75 | 168005 | same to 1.75 | 93d31e5 | ~20 CPU-h |
| E0260 down 1.725 | 168008 | same to 1.725 | 93d31e5 | ~20 CPU-h |
| E0260 up 1.825 | 168009 | from E0147 step 2 (way-up 1.8 flat) to 1.825 (new step 3) | 93d31e5 | ~17 CPU-h |

Three E0260 jobs ran from 93d31e5 because the first submit loop was refused
on a dirty tree after one job; between cae7b12 and 93d31e5 only the plot tool,
evidence and ledger changed (no engine or settle_ramp change).

## Moon et al. (2004), read this run (for L0021, L0022)

Their onset loop (Fig. 1) is quasi-2D (8900 spheres, 200 D long), f* 0.3,
Gamma 3.5 to 2.1 with friction and 2.8 to 1.5 without, steps 0.1, 40 cycles + ten f/2 frames (20 cycles) averaged, about 60 a step, and is "weakly hysteretic" both
with and without friction. Their frictionless "stripes only" (Fig. 4) is 3D,
65500 spheres in 100 D, flat start jumped to square conditions, shown to about 200 cycles; restitution down to 0.3 tried without stable patterns. Table:
lines/L0021/pinned/moon-protocols.md. The PDF text was extracted with a
zlib scan in tmp (Greek symbols lost).

## Next

1. When E0260 jobs end: `program fetch A....:out/loop`, then
   tools/l0017_continuation.py OUT LOOPDIR 14 15 evidence/E0147-results.json
   (down) / LOOPDIR 2 3 (up). NB continuity there is a Gamma change, so the
   max height difference is not 0 by itself; report field times and check
   the copied checksums. Judge each by E0260's rule (patterned / flat /
   unresolved), shape survey :25, labelled snapshots. Write the window's
   edges. Add to the plot: E0260 points as extra points (new Gammas) on the
   f* 0.27 panel (way down: open markers; way up: filled), and add 1.725 to
   1.825 tiles to the pattern figure if useful.
2. Then register: two more initial conditions at the window edges, and the
   second-contact-method check (question asked Dec 4; default the nudge
   branch with friction off, first a pilot counting how often it acts).
3. A physical-result claim at f* 0.27 only after 2 (two methods or shown
   insensitive, three initial conditions).
4. L0021 (Moon check) and L0022 (friction) are proposed; they run when
   Chris activates them.

Analysis recipe: `program fetch A....:out/loop` (loop dir out/loop/loop);
tools/l0017_continuation.py, tools/l0017_shape_survey.py OUT PNGDIR
LABEL=DIR:25, tools/l0017_quench_snapshots.py OUT.png OUT.json
"LABEL=STEPDIR" ...; amplitude plot tools/l0017_amplitude_plot.py
lines/L0017/pinned/amplitude-vs-gamma.svg.

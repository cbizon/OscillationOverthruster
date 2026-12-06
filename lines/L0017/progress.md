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

- **Dec 6 09:01Z run (started by job 168269 ending; 168271 ended during it).**
  Collected the from-above E0276 jobs: seed 16 = **A1009** (19.909 CPU-h),
  seed 17 = **A1010** (19.999). 1.8 settled at 200 cycles, patterned
  (1.380 / 1.381, band var 4.37); 1.775 for 1000 cycles **patterned**
  (last100 1.2918 / 1.2914, 600-800 vs 800-1000 within 0.0015, band var
  3.86 / 3.85, slope +0.0007 / +0.0005), intact squares (k=3, modes
  (2,2),(-2,2)). Job log "unsettled after 1000 cycles" = settle_ramp's own
  rule, not the judging rule. Continuity exact 1.85->1.8 and 1.8->1.775;
  4 copied files each match A0780 / A0782 manifests. Engine clean.
  **E0276 outcome: supported** (edges hold from three starting states each).
  evidence/E0276-results.json final (4 runs, extra_points incl. 1.8 and 1.775
  down), E0276-snapshots-above.*. Amplitude plot: filled down triangles now
  point down (script fix), E0276 note extended.
  - **E0284 / E0285 (local, nudge pilot, default of the Dec 4 question).**
    From A1009's 1.85 checkpoint stepped to 1.8, friction off, 4 cycles.
    Nudge (branch method/nudge-count = method/nudge + write-only counters
    c14/c15, worktree sequel-data/worktrees/nudge-count) moves a sphere after
    ~80% of plate events (806k-822k of 1.01-1.03 M a cycle), never > 1e-12 D;
    energy added 1.7e-15 of plate work. Local main-engine control does NOT
    reproduce the hatteras run bit for bit (differs within cycle 1, before any
    restart: machine arithmetic) -> E0284 inconclusive by its void control;
    E0285: local control repeat identical; nudge differs from frame 1, max bin
    diff 1.3 D cycle 1, ~2 D after (same as local-vs-cluster). Conclusion: the
    nudge without friction is not a second method here. Tool
    tools/l0017_nudge_pilot.py (run / counting-engine / compare). A1011, A1012.
    NB the referee needs --engine to be a git checkout.
  - Checker Dec 5 (run 3): finding 1 ('flat' = no pattern at square
    wavelength or shorter; half-box undulation ~0.4 D in all three seeds)
    written into E0276's outcome and evidence judgement; finding 2 ('ended'
    taken after the last commit) applied.

- **Dec 6 03:30Z run (started by jobs 168267, 168268 ending).** Collected
  the two from-below E0276 jobs. seed 2 = **A1006** (job 168267, 14.48 CPU-h),
  seed 3 = **A1005** (job 168268, 14.449 CPU-h); seeds read from summary.json.
  Both **flat at 1.825**: last100 0.0547 / 0.0509, 600-800 vs 800-1000
  0.0558/0.0574 and 0.0612/0.0553, band var 0.117 / 0.114, slope
  +0.0016 / -0.0020 per 100. Shape tool "stripes" k=2 (50 D): the same weak
  half-box undulation as seed 1 (half-box mode ~0.37-0.39 D, square modes
  0.05-0.07 D); seed 3 rotated it by 90 degrees between cycles 500 and 800.
  Patches: only 3-7-bin specks (like flat 1.725). Continuity exact; 4 copied
  files each match A0936 / A0935 manifests. Audits pass, no gains/skips.
  evidence/E0276-results.json (interim, `runs`, `extra_points`),
  E0276-snapshots-below.*. Amplitude plot: E0276 added to LOOP_CONT[E0147]
  (filled triangles at 1.825). Prediction (a) holds; outcome waits for (b).
  - Mirror peek (not judged): both from-above jobs settled 1.8 at 200 cycles,
    at cycle 650 of 1000 at 1.775 at 03:35Z, ~60 s/cycle -> end ~09:30Z.
  - Checker Dec 5 (run 2) wording points (patches "about 1000 cycles after
    the squares broke up, flat by cycle 1550"; drift "held a few hundred
    cycles at first, then rearranged within 200") applied wherever re-said.

- **Dec 5 12:49Z run (started by job 168136 ending).** Collected **E0270 =
  supported** (A0991, 15.813 CPU-h Slurm). Way-down 1.75 step continued as
  step 16: **flat** (last100 0.0445, 600-800 0.0435 / 800-1000 0.0442, band
  var 0.047, slope -0.0002/100). 25-cycle amp 0.49 to cycle 150, 0.34 at 425,
  0.04 by 550. Patches (5-18 D) gone by ~cycle 1550 of the 1.75 run; late
  field = flat 1.725 (std 0.28-0.30 vs 0.26-0.29; specks 5-7 D; corr
  -0.33..-0.45/+0.52..+0.57 vs -0.27..-0.35/+0.50..+0.55). Drift: field corr
  0.5-0.7 over 200 cycles, -0.5..+0.1 over >=500 (they wander). Continuity
  exact; 113 copied files match A0966's manifest (reference list built from
  ledger/manifests/A0966-1.tsv, see tmp recipe below). Evidence
  E0270-results.json, -snapshots.*. Window seed 1: at least 1.775-1.825
  (~3%), at most (1.75, 1.85) exclusive (~6%).
  - Amplitude plot: extra points with `replaces_extra` replace an earlier
    extra point at same (gamma, branch); E0270 added to LOOP_CONT[E0147].
  - Checker Dec 5: cost from Slurm record used; "three to five sunken
    patches" if the 1.75 cycle-500 count is quoted (not quoted this run).
  - Registered and submitted **E0276** (D0284): edge repeats from other
    starting states, 4 jobs (table below).

- **Dec 5 07:46Z run (started by job 168008 ending).** Collected the last
  E0260 job: way down 1.725 (A0969, 20.39 CPU-h). Continuity exact, 30 copied
  files match E0147; engine checks clean.
  - **way down 1.725: flat** (last100 0.0427, 600-800 0.0384 / 800-1000
    0.0399, band var 0.042, slope +0.0013/100). Squares gone by cycle 200
    (square-mode strength 1.32 -> 0.35 -> 0.04-0.05 D per 100 cycles).
  - **E0260 outcome written: falsified** (way up 1.825 flat). Window: at
    least 1.775-1.825 (~3%), at most 1.725-1.85 exclusive (~7%).
  - **Bug fixed: tools/l0017_localized.py** read index 4c+4 = phase 0 of
    cycle c+1 (docstring said quarter 3). Now picks frames by field_time.
    All four runs' `localized` recomputed at phase 3; old kept as
    `localized_phase0_superseded`. 1.75 at phase 3: 4-8 peaks, 3-4 dips,
    3-66 bins; corr -0.67/+0.91 vs intact squares 1.775 -0.67/+0.97.
    NB fields.npz frames: index k has phase k mod 4 (frame 0 at t=0).
  - **New tools/l0017_mode_amplitudes.py** (D0281): strongest single mode of
    {(2,0),(0,2)} and {(3,0),(0,3),(2,2),(2,-2)}, phase 3, 100-cycle means.
    Reproduces the 1.825 inline numbers within 0.02 D. In evidence
    `mode_amplitudes` (six steps).
  - Amplitude plot: E0260 extra points carry `new_gamma: true` and draw as
    open triangles (apex down = way down, up = way up); the panel note is
    wrapped onto lines; title shortened (checker Dec 4 run 4 finding 1).
    Checker findings 2 (time limit + bracketed window) and 3 (committed
    tool) applied in E0260's judgement and outcome.
  - Snapshots evidence/E0260-snapshots.* now four rows (1.8, 1.775, 1.75, 1.725).
  - Fetch paths differ per job: A0965/A0966/A0967 have out/loop/step-...,
    A0969 out/loop/loop/step-.... Fetched files appear in tmp/fetch a
    moment after `program fetch` returns; check with find before mv.

- **Dec 4 21:53Z run (started by job 168009 ending).** Collected E0260 way
  up 1.825 (A0967, 15.78 CPU-h). Continues E0147 step 2 (way-up 1.8 flat)
  as new step 3; continuity exact (0), 6 copied files match E0147's list; no
  audit failures, energy gains, slow episodes, skip or tiny counters.
  - **way up 1.825: flat** (last100 0.052, 600-800 0.0532 / 800-1000
    0.0528, band var 0.107, slope +0.0004/100). Prediction (squares form)
    falsified. Shape tool says "stripes" at k=2 (50 D): a weak half-box
    undulation grew 0.12 -> 0.37 D (2|F| per mode, phase quarter 3) by
    cycle 500, then held; the 33 D square modes stayed 0.06-0.08 D. Stored
    in the run's `mode_amplitudes_per_100_cycles` (inline numpy this run).
    No patches (l0017_localized: 0 peaks/dips; sign-flip corr -0.5..-0.6).
  - evidence/E0260-results.json now 3 runs; up extra point drawn filled;
    snapshots evidence/E0260-snapshots-up.svg/.png/.json.
  - Checker Dec 4 (run 3): finding 1 (oscillon wording) applied to state,
    note and the 1.75 judgement; measures (1)-(3) go into E0270's analysis;
    finding 2 (times) applied: records stamped from the clock; finding 3
    (patch sizes in D) for E0270's analysis (bin = 2.5 D; area n bins ->
    diameter 2.5*sqrt(4n/pi)).

- **Dec 4 20:48Z run (started by job 168003 ending; 168005 had ended too).**
  Collected two of four E0260 jobs (A0965, 15.27 CPU-h; A0966, 15.32 CPU-h).
  Both continue E0147 step 14 (way-down 1.8 squares); continuity exact (max
  height difference 0), 30 copied files match E0147's list; no audit
  failures, energy gains, slow episodes or skip counters.
  - **way down 1.775: patterned** (squares, wavelength 33 D, last100 1.2936,
    600-800 1.290 / 800-1000 1.2935, band var 3.89, slope +0.0014/100).
  - **way down 1.75: unresolved** (last100 0.4867 < 0.5, band var 0.74,
    600-800 0.496 / 800-1000 0.481, slope -0.0071/100, shape mixed). The
    squares break up between cycles ~200 and ~500; from 500 to 1000 two or
    three isolated patches (5-16 bins of 2.5 D) on a flat layer, flipping
    sign every cycle (corr with next cycle -0.80, with the one after +0.89):
    oscillon-like (term T0125). New tool tools/l0017_localized.py counts
    patches (|dev| > 1 D, >= 3 bins, periodic) and the sign-flip correlation.
  - evidence/E0260-results.json (interim, `runs` + `extra_points`),
    E0260-snapshots.svg/.png/.json. Amplitude plot: E0260 is a second
    LOOP_CONT file for E0147; way-down extra points drawn as open triangles;
    evidence files without `replaces` are allowed.
  - Mirror peek (not judged): 168008 (1.725) at cycle 700 had decayed to
    ~0.03 D by cycle 250; 168009 (1.825 way up) at cycle 950 was ~0.05 D.
  - Submitted **E0270** = job 168136 (continue 1.75 by 1000 cycles; D0275).
  - Checker Dec 4 (run 2): (1) state's f* 0.30 wavelength corrected (33 D,
    except the way-down 1.85 squares, 25 D); (2) E0259 ran commit 9dde528
    instead of 2959c0d: between them only tools/settle_ramp.py (two options
    unused by the run) and a comment in tools/field_recorder.py changed, no
    engine file; recorded in the line note.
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

None.

## Moon et al. (2004), read this run (for L0021, L0022)

Their onset loop (Fig. 1) is quasi-2D (8900 spheres, 200 D long), f* 0.3,
Gamma 3.5 to 2.1 with friction and 2.8 to 1.5 without, steps 0.1, 40 cycles + ten f/2 frames (20 cycles) averaged, about 60 a step, and is "weakly hysteretic" both
with and without friction. Their frictionless "stripes only" (Fig. 4) is 3D,
65500 spheres in 100 D, flat start jumped to square conditions, shown to about 200 cycles; restitution down to 0.3 tried without stable patterns. Table:
lines/L0021/pinned/moon-protocols.md. The PDF text was extracted with a
zlib scan in tmp (Greek symbols lost).

## Next

1. Waiting for Chris's choice of second contact method (question of Dec 4,
   still open). Its default (nudge, friction off) is done: it acts only at
   round-off (E0284, E0285), so it is not a second method. Other options
   named in the question: a newer contact method from another line, or the
   1998 C code in 3D.
2. A physical-result claim at f* 0.27 only after 1.
3. Optional if asked: repeat the outer bounds (squares die at 1.75, form at
   1.85: one run each) from the E0276 starting states; and the checker's
   suggestion of a 200 D box at 1.825 from below if the half-box undulation
   matters.
4. L0021 (Moon check) and L0022 (friction) are proposed; they run when
   Chris activates them.

Analysis recipe: `program fetch A....:out/loop` (loop dir out/loop/loop);
tools/l0017_continuation.py, tools/l0017_shape_survey.py OUT PNGDIR
LABEL=DIR:25, tools/l0017_quench_snapshots.py OUT.png OUT.json
"LABEL=STEPDIR" ...; amplitude plot tools/l0017_amplitude_plot.py
lines/L0017/pinned/amplitude-vs-gamma.svg.

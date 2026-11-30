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
| E0145 | 0.38 | 166323 | 1.7 to 2.3 and back, step 0.05 (25 steps) | 95 CPU-h |
| E0146 | 0.33 | 166324 | 1.6 to 2.2 and back, step 0.05 (25 steps) | 95 CPU-h |
| E0147 | 0.27 | 166325 | 1.6, 1.7, 1.8, 1.85, 1.9, 1.95, 2.0, 2.1, 2.2 and back (17 steps) | 95 CPU-h |

All were submitted Nov 30 at 01:45Z, from commit 2959c0d, with a 5-day wall
limit. They store height snapshots (SEQUEL_FIELD_FRAMES=0,8,16,24) and keep
all checkpoints, so a loop can be extended. A timer wakes the line on Nov 30
at 07:59Z. Check then that `counters.json` in the mirror shows `fields_kept`
> 0. If not, cancel and resubmit.

## Next

1. On collection: `program fetch` the loop. Run tools/settle_loop_gap.py
   (check that its branch assignment handles these Gamma lists), then
   tools/l0017_shape_survey.py LABEL=DIR:100 to get the shape over the last
   100 cycles. Redraw both pinned files. (l0017_pattern_figure.py currently
   reads the E0144 survey; generalise it to the settled loops.)
2. Judge: the gap over the last 100 cycles against the wandering (the spread
   of the 25-cycle-block amplitude within the last 100 cycles).
3. If there is no hysteresis and the pattern is squares: open the friction line
   (proposed, with purpose, closes_when and pinned), as Chris instructed.
   Default design: the same loop at f* 0.27 with friction (the unmodified
   engine with friction stalls; it needs a contact method: nudge, or the
   L0009/L0019 methods). Ask Chris which engine.

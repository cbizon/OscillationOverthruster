# L0016: Fast pass, baseline

## Status

Dec 1 service run (23:18Z, summary `sessions/2026-12-01-L0016-3.json`): six
E0206 jobs failed at the Gamma 6.0 start, all "sphere pair overlaps"
(f* 0.30 at cycle 13, f* 0.33 and 0.38 in cycle 1; down and up identical).
Details in `evidence/E0206-interim.json`. Not resubmitted (D0192). Line
state corrected for the checker's Dec 1 review (hexagon point (c)/(d) is at
f* 0.38 and only partly hexagonal there; onset 2.6-2.8 vs paper 2.3-2.45;
f* 0.30-0.33 stripes below 3.8 are in the paper's transition band).

Dec 1 run (instruction `lines/L0016/instruction.md`, Chris Nov 30 12:50 and
Dec 1 15:52 to 16:02): pictures drawn and compared by eye with the 1998 paper
(E0207); twenty high-Gamma loops running on Hatteras (E0206). A wake timer
(420 min from 21:30Z) restarts the line to collect them.

## What is done

- E0073: ten baseline loops (unmodified engine with friction, half-push
  start, Gamma 3.0 down to the floor, up until a step fails, 25 cycles a
  step, N 60000, box 100 D, depth 5.42 D, seed 1). f* 0.27 failed at its
  first step; the others stop going up at Gamma 4.05 to 4.4. Data A0068
  (Hatteras). Evidence `evidence/E0073-results.json`.
- E0170: every step labelled (shape, band variance) by
  `tools/l0016_step_survey.py` on Hatteras; `evidence/E0170-steps.json`.
  The label uses 24 to 25 of the last 25 cycles (checker, Nov 30).
- Pinned `phase-diagram.svg` (`tools/l0016_phase_diagram.py`, D0133).
- E0207 (Dec 1): `tools/l0016_pattern_grid.py SNAP_DIR evidence/E0170-steps.json lines/L0016/pinned`
  draws pinned `pattern-grid.png` and `near-paper-points.png` from the
  E0187 snapshots (A0632, local at sequel-data/runs/E0187/period, 40x40
  bins of 2.5 D, last 4 cycles of each step). Run with
  `MPLCONFIGDIR=~/Projects/experiments/sequel-data/tmp/mpl uv run --no-project --with matplotlib --with numpy --with pillow python ...`.
  Greyscale PNG to stay under 500 KB. By-eye comparison table and
  pattern-finder check in `evidence/E0207-results.json`. Reading of the
  instruction: D0187 (paper Fig. 3 = experimental diagram, Fig. 1 =
  simulated points (a)-(h), "figure B" = Fig. 1(b)).
- Findings (by eye, one seed): squares at f* 0.30-0.33 near Gamma 3,
  stripes at 0.38-0.50, hexagonal cells at Gamma ~4.0 at f* 0.44-0.84 all
  match the paper; stripes instead of squares/hexagons at f* 0.30-0.33
  from Gamma 3.2 to 4.2, and unordered cells instead of stripes at f*
  0.57-0.84, do not. The 0.5 D^2 threshold hides visible patterns at f*
  >= 0.5 (their wavelengths 17-25 D are inside the label's band).
- Paper: PRL 80, 57 (1998), copy from the Shattuck group's publication page
  (gibbs.ccny.cuny.edu/publications/shattuck/pdf/PRL80(1)1998.pdf); read
  into tmp and deleted, not kept. Render pages with pymupdf (no poppler).

## Jobs in flight

FAILED (collected, records in `evidence/E0206/`): 167248/167249 (f* 0.30,
A0784/A0785), 167250/167251 (0.33, A0789/A0790), 167252/167253 (0.38,
A0786/A0787). At 23:20Z: f* 0.74 past its start (down at 5.5, up at 6.3),
the other twelve still in the 100-cycle start (only the 0.74 step-0 folder
has counters/audit in the mirror so far).

E0206, Hatteras, submitted Dec 1 21:15-21:22Z from commit 5446ec9,
`tools/l0016_highg_loop.sh FSTAR GAMMAS` (ramp.py, field recorder,
checkpoint every 5 cycles, no CPU cap, 2-day Slurm limit). Start Gamma 6.0
held 100 cycles, then 25-cycle steps of 0.1.

| f* | down 6.0 -> 4.0 | up 6.0 -> 7.0 -> 5.0 |
| --- | --- | --- |
| 0.27 | 167246 | 167247 |
| 0.30 | 167248 | 167249 |
| 0.33 | 167250 | 167251 |
| 0.38 | 167252 | 167253 |
| 0.44 | 167254 | 167255 |
| 0.50 | 167256 | 167257 |
| 0.57 | 167258 | 167259 |
| 0.65 | 167260 | 167261 |
| 0.74 | 167262 | 167263 |
| 0.84 | 167264 | 167265 |

First progress (21:28Z): 10-15 cycles done in each, 17 to 55 CPU-seconds a
cycle (slowest at f* 0.27-0.30), so about 3 to 9 hours a loop if steps
don't slow. The down and up jobs at one f* are identical for their first
100 cycles (same start, same seed); that duplicate is accepted (D0186).

## What is next

0. (D0192) When f* 0.27 or 0.44 has finished its Gamma 6.0 start, register a
   new experiment: start f* 0.30, 0.33, 0.38 from that 6.0 checkpoint
   (kept every 0.5 in Gamma; pass with `--input A....:path`), same
   down/up loops. Expectation (i) of E0206 is falsified if one more start
   fails (3 of 10 failed so far).

1. `program jobs`; for each finished loop, label every step with
   `tools/l0014_period.py` (period f/f/2/f/4) and the shape tool, as E0187
   did (`tools/l0014_period_all.sh OUTDIR ARTIFACT PREFIX` may need a
   variant for these artifacts); judge E0206's registered expectations.
2. Pictures of the high-Gamma steps next to the paper's points (e) to (h)
   (5.0/0.44 flat, 5.79/0.47 squares f/4, 6.0/0.84 stripes f/4, 7.0/0.75
   hexagons f/4); add rows above Gamma 4.4 to the grid and to the phase
   diagram.
3. Ask/propose: relabel with a strength threshold relative to each
   frequency (the 0.5 D^2 threshold misses patterns at f* >= 0.5).

# L0016: Fast pass, baseline

## Status

Dec 2 service run (02:28Z, summary `sessions/2026-12-01-L0016-4.json`):
E0206 f* 0.74 down (hatteras-167262, A0797) completed Gamma 6.0 (100
cycles), 5.9, 5.8, 5.7, 5.6, then failed "sphere pair overlaps" in cycle 1
of Gamma 5.5 after 3.18 CPU-hours in that unfinished cycle (5.9e9 events,
4.0e9 tiny plate collisions). Stall table for every running E0206 job in
`evidence/E0206-interim-2.json` (answers the checker's Dec 1 review).
Restart of f* 0.30/0.33/0.38 submitted as E0214 (D0195, supersedes D0192):
each from its OWN baseline layer near Gamma 4 jumped to 6.0. Wake timer set
for 08:39Z (360 min).

Earlier: Dec 1 runs drew the pictures (E0207) and submitted E0206 (twenty
loops from the engine's default start at Gamma 6.0).

## What is done

- E0073: ten baseline loops (unmodified engine with friction, half-push
  start, Gamma 3.0 down to the floor, up until a step fails, 25 cycles a
  step, N 60000, box 100 D, depth 5.42 D, seed 1). f* 0.27 failed at its
  first step; the others stop going up at Gamma 4.05 to 4.4. Data A0068
  (Hatteras, folders `main-3d-f0.XX/step-NNN-gG/`, final checkpoints of
  every step kept: checked for f* 0.30 step 77, 0.33 step 79, 0.38 step 72).
  Evidence `evidence/E0073-results.json`.
- E0170: every step labelled (shape, band variance, wavelength) by
  `tools/l0016_step_survey.py`; `evidence/E0170-steps.json`.
- Pinned `phase-diagram.svg` (`tools/l0016_phase_diagram.py`, D0133).
- E0207: `tools/l0016_pattern_grid.py SNAP_DIR evidence/E0170-steps.json lines/L0016/pinned`
  draws pinned `pattern-grid.png` and `near-paper-points.png` from E0187
  snapshots (A0632, local at sequel-data/runs/E0187/period). Run with
  `MPLCONFIGDIR=~/Projects/experiments/sequel-data/tmp/mpl uv run --no-project --with matplotlib --with numpy --with pillow python ...`.
  Greyscale PNG to stay under 500 KB. By-eye table in `evidence/E0207-results.json`.
- Findings (by eye, one seed): see the line state in `ledger/lines.jsonl`.
- Paper: PRL 80, 57 (1998), Shattuck group's publication page; render with
  pymupdf; not kept.

## Jobs in flight

All on Hatteras, 1 CPU, 4G, 2-day limit. Mirrors in
`sequel-data/mirror/<E>/hatteras-<job>/out/loop/step-*/summary.json`
(summary and audit rewritten at each 5-cycle checkpoint; a job stuck in an
event burst writes nothing for hours).

E0206 (commit 5446ec9, `tools/l0016_highg_loop.sh FSTAR GAMMAS`, default
start at Gamma 6.0 held 100 cycles, then 25-cycle steps of 0.1; DOWN 6.0 ->
4.0, UP 6.0 -> 7.0 -> 5.0):

| f* | down | up | at 02:16Z Dec 2 |
| --- | --- | --- | --- |
| 0.27 | 167246 | 167247 | start, 10 cycles, no checkpoint since 21:25Z |
| 0.30 | 167248 F | 167249 F | failed in start (A0784/A0785) |
| 0.33 | 167250 F | 167251 F | failed in start (A0789/A0790) |
| 0.38 | 167252 F | 167253 F | failed in start (A0786/A0787) |
| 0.44 | 167254 | 167255 | start, 10 cycles, none since 21:21Z |
| 0.50 | 167256 | 167257 | start, 10 cycles, none since 21:22Z |
| 0.57 | 167258 | 167259 | start, 30 cycles, none since 01:11Z |
| 0.65 | 167260 | 167261 | start, 20 cycles, none since 21:27Z |
| 0.74 | 167262 F | 167263 | down failed at 5.5 (A0797); up at 6.9 going down |
| 0.84 | 167264 | 167265 | down at 5.7 (15 cycles); up at 5.5 going down |

E0214 (commit 34847ee, `tools/l0016_jump_loop.sh FSTAR GAMMAS $ROBOROBO_IN/checkpoint.npz`,
input A0068:main-3d-f0.XX/step-NNN-gG/checkpoint.npz; same loops as E0206).
All six logs show the jump from the source Gamma to 6.0.

| f* | source | down | up |
| --- | --- | --- | --- |
| 0.30 | step 77, Gamma 4.25 (stripes, 33 D) | 167379 | 167380 |
| 0.33 | step 79, Gamma 4.35 (mixed, 25 D) | 167381 | 167382 |
| 0.38 | step 72, Gamma 4.0 (mixed, 25 D) | 167383 | 167384 |

Stalled E0206 jobs are deliberately not cancelled (D0195: budget allows,
0.84 up got through a stall).

## What is next

1. `program jobs`; update the stall table (time since last checkpoint for
   each running job). E0206 expectation (i) (7 of 10 starts complete) is
   falsified once one more start fails or the 2-day limit ends a stalled one.
2. For each finished loop (E0206 and E0214), label every step with
   `tools/l0014_period.py` (period f/f/2/f/4) and the shape tool, as E0187
   did (`tools/l0014_period_all.sh OUTDIR ARTIFACT PREFIX` may need a
   variant); run it as a Hatteras job next to the data. For E0214 compare
   the wavelength at the end of the 100-cycle hold with the source's (33 D
   / 25 D / 25 D; expectation iii). Judge both experiments' expectations.
3. Pictures of the high-Gamma steps next to the paper's points (e) to (h)
   (5.0/0.44 flat, 5.79/0.47 squares f/4, 6.0/0.84 stripes f/4, 7.0/0.75
   hexagons f/4); add rows above Gamma 4.4 to the grid and phase diagram.
4. Propose: relabel with a strength threshold relative to each frequency
   (the 0.5 D^2 threshold misses patterns at f* >= 0.5).

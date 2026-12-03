# L0016: Fast pass, baseline

## Status

Dec 3 service run (05:09Z, summary `sessions/2026-12-03-L0016.json`), started
by E0218 167644 (FAILED, frozen time at cycle 13, A0889), E0214 167381/167382
(FAILED, overlapping spheres at cycle 95, A0888/A0887) and the timer.
- E0218 CLOSED: outcome supported, `evidence/E0218-results.json` (15 rows;
  14 labelled, all f/4, shares 0.866-0.959; 12 completed; 0 energy gains).
  167644 labelled over its 13 cycles (D0224): f/4 0.937, mixed, 4 waves.
  Fetched files in `sequel-data/runs/E0218/fetched/A0889/`, labels
  `period/A0889.*`, `period/bulk_vs_pattern-4.json`; A0856 re-recorded.
  `evidence/E0218-states.png` redrawn from the results file (14 rows).
  (ii-b) passes as registered, picture left to Chris.
- E0214 CLOSED: outcome falsified, `evidence/E0214-results.json` (0 of 3
  holds complete: 0.30 frozen c59, 0.33 overlap c95, 0.38 frozen c23).
- E0206 0.44 is NOT stalled: both jobs at cycle 65 of the 100-cycle hold
  (29 CPU-h each, bursts of 9000-46000 events per sphere a cycle). Earlier
  runs read "no summary since Dec 1 21:21Z" as stalled; it was only slow.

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

All on Hatteras, 1 CPU, 4G, 2-day limit (ends ~Dec 3 21:20Z). Mirrors in
`sequel-data/mirror/E0206/hatteras-<job>/out/loop/step-*/summary.json`.
No fields kept (SEQUEL_FIELD_FRAMES unset in these scripts).

| job | f* | loop | where on Dec 3 05:10Z |
| --- | --- | --- | --- |
| 167254 | 0.44 | down | Gamma 6.0 hold, cycle 65 of 100 |
| 167255 | 0.44 | up | Gamma 6.0 hold, cycle 65 of 100 (identical to 167254 so far) |
| 167261 | 0.65 | up | step 9 (Gamma 6.9), cycle 5; finished 6.8 |
| 167264 | 0.84 | down | step 7 (Gamma 5.3), cycle 15; finished 5.4 |

All of E0218 and E0214 ended. Ended E0206 artifacts: 0.27 A0825/A0826, 0.30
A0784/A0785, 0.33 A0789/A0790, 0.38 A0786/A0787, 0.50 A0810/A0811, 0.57
A0805/A0806, 0.65 down A0841, 0.74 down A0797, 0.74 up A0840, 0.84 up A0837.
E0214: 0.30 A0809/A0808, 0.33 A0888/A0887, 0.38 A0803/A0804. E0218: A0846-A0855,
A0858, A0860, A0879, A0881, A0889 (labels in A0856 = sequel-data/runs/E0218).

## What is next

1. `program jobs`. When the E0206 jobs end (job end starts the line): if
   one ran out of time (TIMEOUT), continue it from its last checkpoint
   without a cap (BRIEF), under a new registration; if completed/failed,
   add it to the step table (as `evidence/E0206-interim-3.json`) and write
   E0206's outcome: (i) falsified (at most 4 of 10 starts complete), (ii)/(iii)
   from E0218 instead, (iv) from the down loops, (v) from all audits.
2. Rows above Gamma 4.4 in the pinned phase diagram and pattern grid
   (the 14 labelled E0218 states; paper points (g) 6.0/0.84 stripes f/4 and
   (h) 7.0/0.75 hexagons f/4).
3. Propose: relabel with a strength threshold relative to each frequency
   (the 0.5 D^2 threshold misses patterns at f* >= 0.5).

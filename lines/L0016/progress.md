# L0016: Fast pass, baseline

## Status

Dec 3 service run (07:37Z, summary `sessions/2026-12-03-L0016-3.json`), started
by E0206 job 167255 (f* 0.44 up) ending FAILED, artifact A0894.
- 167255 failed at cycle 71 of 100 at phase 0.926, "sphere pair overlaps",
  33.3 CPU-h, exactly like 167254 (audit.json and counters.json same SHA-256).
  E0206 (i) falsified: exactly 3 of 10 starts completed (0.65, 0.74, 0.84).
- `evidence/E0206-interim-5.json` (supersedes interim-4): all rows, f* 0.44
  per-cycle events per sphere (burst cycle 12: 627k; 69: 56k, 70: 16k just
  before the overlap), and cost: 236 CPU-h so far vs 200 registered.
- f* 0.84 down (167264) at Gamma 5.3 cycle 15: no summary written since
  Dec 3 00:56Z (cycle 16 is a long burst, like 0.44's cycle 12). Not cancelled;
  frozen-time detector has not fired. If it TIMEOUTs, continue from checkpoint.
- Checker (review 2026-12-03-L0016-2) asked: restart the f* 0.44 cycle-70
  checkpoint (A0893) on another node before using it as a fixed test case.
  Not done (not needed unless that direction is taken).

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

| job | f* | loop | where on Dec 3 07:39Z |
| --- | --- | --- | --- |
| 167261 | 0.65 | up | step 12 (Gamma 6.8 on the way down), cycle 20; finished 7.0 and 6.9 |
| 167264 | 0.84 | down | step 7 (Gamma 5.3), cycle 15, no summary since 00:56Z; finished 5.4 |

All of E0218 and E0214 ended. Ended E0206 artifacts: 0.27 A0825/A0826, 0.30
A0784/A0785, 0.33 A0789/A0790, 0.38 A0786/A0787, 0.50 A0810/A0811, 0.57
A0805/A0806, 0.44 down A0893, 0.44 up A0894, 0.65 down A0841, 0.74 down A0797, 0.74 up A0840, 0.84 up A0837.
E0214: 0.30 A0809/A0808, 0.33 A0888/A0887, 0.38 A0803/A0804. E0218: A0846-A0855,
A0858, A0860, A0879, A0881, A0889 (labels in A0856 = sequel-data/runs/E0218).

## What is next

1. `program jobs`. When the E0206 jobs end (job end starts the line): if
   one ran out of time (TIMEOUT), continue it from its last checkpoint
   without a cap (BRIEF), under a new registration; if completed/failed,
   add it to the step table (next `evidence/E0206-interim-6.json`, or the results file) and write
   E0206's outcome: (i) falsified (at most 4 of 10 starts complete), (ii)/(iii)
   from E0218 instead, (iv) from the down loops, (v) from all audits; give actual cost against the 200 CPU-h estimate (cost block in interim-5).
2. Rows above Gamma 4.4 in the pinned phase diagram and pattern grid
   (the 14 labelled E0218 states; paper points (g) 6.0/0.84 stripes f/4 and
   (h) 7.0/0.75 hexagons f/4).
3. Propose: relabel with a strength threshold relative to each frequency
   (the 0.5 D^2 threshold misses patterns at f* >= 0.5).

# L0016: Fast pass, baseline

## Status

Dec 2 service run 4 (23:12Z, summary `sessions/2026-12-02-L0016-4.json`),
started by E0218 jobs 167640 (0.74, 7.0, completed, A0879) and 167654 (0.65,
6.0, completed, A0881). Both labelled f/4 mixed. Evidence
`evidence/E0218-interim-3.json` (13 labelled states, all f/4; built from
interim-2 by a scratch script adding rows; `written` is real clock time now).
(i) HOLDS (12 completed; the run-3 claim "needs all 3" was wrong, review
2026-12-02-L0016-3 finding 1, answered in interim-3 `challenge_response_3`);
(iii) holds (share 0.916); (iv) holds for good; (v) holds so far (167644 left);
(ii-a) holds; (ii-b) undecided pending Chris's look at
`evidence/E0218-states.png` (redrawn from interim-3; marks the 13-cycle row).
At 0.74/7.0 bulk zcm four-cycle part is 0.066 of the two-cycle part (0.84/7.0:
0.558; elsewhere <= 0.037). Bulk check outputs:
`sequel-data/runs/E0218/period/bulk_vs_pattern-3.json`.
Older wake timer (~01:33Z Dec 3) still set; job ends start the line anyway.

Earlier (21:27Z run): 167648 (0.84/7.0) and 167655 (0.65/5.9, clock stuck
after 13 cycles, labelled from them, D0207) labelled f/4 mixed
(`evidence/E0218-interim-2.json`).

Earlier (20:25Z run): 9 completed E0218 jobs labelled, all f/4
(`evidence/E0218-interim-1.json`); 167652 frozen at cycle 2; bulk zcm cannot
label the loops (D0204).

Earlier (19:17Z run): step table of all E0206/E0214 jobs in
`evidence/E0206-interim-3.json`. E0206 starts completed only at 0.65, 0.74,
0.84; 0.44 stalled since Dec 1 21:21Z. E0214 0.30/0.38 failed (frozen), 0.33
at c40. Expectation (i) falsified for both. No E0206/E0214 job kept height
fields (SEQUEL_FIELD_FRAMES unset; scripts fixed in 1042403).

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
`sequel-data/mirror/<E>/hatteras-<job>/out/loop/step-*/summary.json`.

E0218 (commit 1042403, submitted 19:25-19:32Z Dec 2), input = checkpoint of
the named step of the named artifact; each job writes `out/loop/step-000-gG/`.
ENDED (collected Dec 2 20:25Z, artifacts A0846-A0855; 21:27Z, A0858 and
A0860; labels in `sequel-data/runs/E0218/period/` = A0856): 167638, 39, 41,
42, 46, 47, 48, 50, 51, 53 completed; 167652 and 167655 frozen. STILL
RUNNING: 167644 only (10 cycles; no checkpoint since 20:34Z). 167640 (A0879)
and 167654 (A0881) collected Dec 2 23:12Z.

| job | f* | Gamma | source |
| --- | --- | --- | --- |
| 167638 | 0.74 | 6.0 | A0840 step-000 (after hold) |
| 167639 | 0.74 | 6.5 | A0840 step-005 (up) |
| 167640 | 0.74 | 7.0 | A0840 step-010 (top) |
| 167641 | 0.74 | 6.5 | A0840 step-015 (down) |
| 167642 | 0.74 | 6.0 | A0840 step-020 (down) |
| 167644 | 0.74 | 5.5 | A0840 step-025 (down) |
| 167646 | 0.84 | 6.0 | A0837 step-000 (after hold) |
| 167647 | 0.84 | 6.5 | A0837 step-005 (up) |
| 167648 | 0.84 | 7.0 | A0837 step-010 (top) |
| 167650 | 0.84 | 6.5 | A0837 step-015 (down) |
| 167651 | 0.84 | 6.0 | A0837 step-020 (down) |
| 167652 | 0.84 | 5.6 | A0837 step-024 (down) |
| 167653 | 0.74 | 5.6 | A0797 step-004 (down loop) |
| 167654 | 0.65 | 6.0 | A0841 step-000 (after hold) |
| 167655 | 0.65 | 5.9 | A0841 step-001 (down loop) |

Still running from before (no fields kept; D0201 keeps them for where loops
stop and for kept checkpoints): E0206 167254/167255 (0.44 down/up, stalled in
start since Dec 1 21:21Z, 2-day limit ends ~Dec 3 21:20Z), 167261 (0.65 up,
at 6.3), 167264 (0.84 down, at 5.3); E0214 167381/167382 (0.33 down/up, c40).

Ended E0206 artifacts: 0.27 A0825/A0826, 0.30 A0784/A0785, 0.33 A0789/A0790,
0.38 A0786/A0787, 0.50 A0810/A0811, 0.57 A0805/A0806, 0.65 down A0841, 0.74
down A0797, 0.74 up A0840, 0.84 up A0837. E0214: 0.30 A0809/A0808, 0.38
A0803/A0804.

## What is next

1. `program jobs`; when 167644 ends (if completed): `program fetch A....:out/loop/step-000-g5.5/fields.npz`
   and `quantities.npz`, move to `sequel-data/runs/E0218/fetched/<A>/out/loop/<step>/`
   at once, then
   `uv run python tools/l0014_period.py sequel-data/runs/E0218/period/<A>.json sequel-data/runs/E0218/period/<A>.npz ledger/manifests/<A>-1.tsv out/loop <step>=<dir>`
   and `tools/l0016_bulk_vs_pattern.py OUT.json PERIOD_DIR STEPDIR`;
   `program record` runs/E0218 again. Write `evidence/E0218-results.json`
   from interim-3 plus that row, and the outcome: (i), (iii), (iv), (ii-a)
   hold; (v) from all 15; (ii-b) undecided unless Chris judged the picture.
   If 167644 fails, it changes only (v) (if energy gain/audit) and nothing else.
2. Rows above Gamma 4.4 in the pinned grid and phase diagram (the states
   picture is drawn; paper points (g) 6.0/0.84 stripes f/4 and (h) 7.0/0.75
   hexagons f/4).
3. Outcomes for E0206 and E0214 when their last jobs end: (i) falsified,
   (ii)/(iii) from E0218 instead, (iv)/(v) from the step table.
4. Propose: relabel with a strength threshold relative to each frequency
   (the 0.5 D^2 threshold misses patterns at f* >= 0.5).

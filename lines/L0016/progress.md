# L0016: Fast pass, baseline

## Status

Dec 2 service run 2 (20:25Z, summary `sessions/2026-12-02-L0016-2.json`),
started by 10 ended E0218 jobs. Labels: `evidence/E0218-interim-1.json`.
9 completed (all short-band f/4, share 0.92-0.96; zcm repeats every two
cycles), 1 failed (167652, f* 0.84 Gamma 5.6, frozen time at cycle 2).
E0218 expectations: (ii) holds (both 0.84/6.0 f/4, both mixed), (iv) holds
for good, (v) holds so far; (i) and (iii) wait for the 5 running jobs.
Review 2026-12-02 answered: bulk zcm measure does not carry the pattern
period (D0204); docstring of tools/field_recorder.py and header of
tools/l0016_relabel_run.sh fixed; true record times written into D0204.
Older wake timer (~01:33Z Dec 3) still set; job ends start the line anyway.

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
ENDED (collected Dec 2 20:25Z, artifacts A0846-A0855, labels in
`sequel-data/runs/E0218/period/` = A0856): 167638, 39, 41, 42, 46, 47, 50,
51, 53 completed; 167652 frozen. STILL RUNNING: 167640, 167644, 167648,
167654 (no cycle done after 55 min), 167655.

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

1. `program jobs`; for each ended E0218 job (167640, 167644, 167648, 167654,
   167655): `program fetch A....:out/loop/step-000-gG/fields.npz` and
   `quantities.npz`, move to `sequel-data/runs/E0218/fetched/<A>/out/loop/<step>/`
   at once, then
   `uv run python tools/l0014_period.py sequel-data/runs/E0218/period/<A>.json <A>.npz ledger/manifests/<A>-1.tsv out/loop <step>=<dir>`;
   `program record` runs/E0218 again. Judge E0218 (i) and (iii) and write
   `evidence/E0218-results.json` (start from E0218-interim-1.json) and the outcome.
2. Pictures of the labelled states next to the paper's points (g) 6.0/0.84
   stripes f/4 and (h) 7.0/0.75 hexagons f/4 (period tool's SNAP npz files
   in runs/E0218/period/); rows above Gamma 4.4 in the pinned grid and
   phase diagram.
3. Outcomes for E0206 and E0214 when their last jobs end: (i) falsified,
   (ii)/(iii) from E0218 instead, (iv)/(v) from the step table.
4. Propose: relabel with a strength threshold relative to each frequency
   (the 0.5 D^2 threshold misses patterns at f* >= 0.5).

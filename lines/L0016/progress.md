# L0016: Fast pass, baseline

## Status

Dec 4 service run (05:05Z, summary `sessions/2026-12-04-L0016.json`), started
by the last two E0206 jobs ending FAILED: 167264 (f* 0.84 down, A0899) and
167261 (f* 0.65 up, A0925). No jobs in flight for this line.
- 167264: Gamma 5.3 completed all 25 cycles (17.8 CPU-h, bursts up to 216k
  events per sphere a cycle; answers the checker: a long burst, not a stopped
  clock); 5.2 failed at cycle 8 on overlapping spheres.
- 167261: up to 7.0 and back down to 6.4 completed; 6.3 failed at cycle 15 on
  overlapping spheres. At 6.4 coming down, events per sphere alternate 57/185
  each cycle (flight repeats every two cycles).
- E0206 outcome written (falsified; `evidence/E0206-results.json`
  supersedes interim-5): 259.3 CPU-h against 200.
- Pinned `phase-diagram.svg` now has a Gamma 5 to 7.1 panel: E0206 steps
  (open circle = finished, no fields) and E0218 labels at their steps
  (`tools/l0016_phase_diagram.py`). Preview by rendering with pymupdf
  (`uv run --no-project --with pymupdf`); cairosvg has no libcairo here.
- Checker's earlier ask (restart the f* 0.44 cycle-70 checkpoint A0893 on
  another node before using it as a test case) still not done; only needed
  if that direction is taken.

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

None. All E0206, E0214 and E0218 jobs ended. E0206 artifacts: 0.27 A0825/A0826,
0.30 A0784/A0785, 0.33 A0789/A0790, 0.38 A0786/A0787, 0.44 A0893/A0894, 0.50
A0810/A0811, 0.57 A0805/A0806, 0.65 A0841 (down)/A0925 (up), 0.74 A0797/A0840,
0.84 A0899 (down)/A0837 (up). E0214: 0.30 A0809/A0808, 0.33 A0888/A0887, 0.38
A0803/A0804. E0218: A0846-A0855, A0858, A0860, A0879, A0881, A0889 (labels in
A0856 = sequel-data/runs/E0218). Mirrors in sequel-data/mirror/E0206/.

## What is next

1. Rows above Gamma 5 in the pinned pattern grid (the 14 labelled E0218
   states; snapshots drawn already in evidence/E0218-states.png by
   tools/l0016_e0218_states.py).
2. Wait for Chris: judgement of the pictures; open questions of Dec 1 (label
   threshold relative to each frequency; do the stripes and short cells look
   unsettled). Don't re-ask.
3. If wanted as a fixed test case for contact methods: restart A0893 (f* 0.44
   cycle 70, Gamma 6.0) on a different node first (checker).

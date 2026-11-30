# L0016: Fast pass, baseline

## Status

Data complete; pinned phase diagram drawn (Nov 30). Waiting for Chris on
whether the figure is what was wanted and whether to close the line.

## What is done

- E0073: ten baseline loops (unmodified engine with friction, half-push
  start, Gamma 3.0 down to the floor, up until a step fails, 25 cycles a
  step, N 60000, box 100 D, depth 5.42 D, seed 1). f* 0.27 failed at its
  first step; the other nine have 46 to 57 completed steps each (462 in all).
  Evidence: `evidence/E0073-results.json`. Data: A0068 (moved to Hatteras).
  The loops ran from five commits of main; the engine code is identical in
  all five (checked with git diff over granular/, pyproject.toml, uv.lock).
- E0170 (Nov 30): every step labelled on Hatteras (job 166552, 0.008
  CPU-hours, artifact A0414) by `tools/l0016_step_survey.py`, which uses
  `tools/pattern_shape.py` unchanged. Step table `evidence/E0170-steps.json`,
  counts and prediction verdicts `evidence/E0170-results.json`.
  - Patterned (band variance >= 0.5 D^2) between Gamma 2.2 and 3.0: f* 0.30
    21/21, 0.33 18/27, 0.38 9/27, f* 0.44 to 0.84 none.
  - Shapes: squares low on the way down at f* 0.30 to 0.33, stripes above
    and on the way up; mixed elsewhere.
  - Wavelengths below 12.5 D are not measured by the tool.
- Pinned figure: `lines/L0016/pinned/phase-diagram.svg`, drawn by
  `tools/l0016_phase_diagram.py` from `evidence/E0170-steps.json`. To
  redraw: `python3 tools/l0016_phase_diagram.py lines/L0016/pinned/phase-diagram.svg`.
  Choices: D0133.
- Preview on this machine (no fonts or cairo installed): render with
  `uv run --no-project --with resvg-py --with matplotlib` and point resvg at
  matplotlib's bundled DejaVu fonts (font_dirs).

## What is next

Nothing planned until Chris answers. Possible: a side-by-side with L0015's
nudge diagram; a second seed; checking the high-frequency steps for
patterns shorter than 12.5 D.

## Jobs in flight

None.

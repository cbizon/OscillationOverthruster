# L0014 progress: Fast pass, friction off

Last run: 2026-11-30 05:43-06:10 UTC (service start; instruction
`lines/L0014/instruction.md`, Chris Nov 29 23:32: "Generate the pinned
artifacts.").

## What this line is

Ten loops in the paper's 3D layer (N 60000, box 100 D, depth 5.42) with
the engine's friction set to zero, Gamma 1.7 up to 7.0 and back in steps of
0.05, 25 cycles a step, one seed, at f* 0.27, 0.30, 0.33, 0.38, 0.44, 0.50,
0.57, 0.65, 0.74, 0.84 (E0060, finished Nov 19, 150 CPU-hours; data in
artifact A0057, now on Hatteras).

## Done

- E0060: all ten loops, 2130 steps, no stall, clean energy audit.
- E0169 (Nov 30): the fixed pattern shape classifier (tools/pattern_shape.py)
  run on every step; evidence/E0169-results.json holds the label, band
  variance, wavelength and amplitudes per step, plus onset by branch and the
  box-scale variance ratio. Matches E0144's 190 labels exactly. Prediction
  (b) falsified: no stripes at f* 0.50 and up below Gamma about 4.
- Pinned figures, both drawn by `tools/l0014_pinned.py lines/L0014/pinned`
  from evidence/E0169-results.json:
  - `pinned/phase-diagram.svg`: Gamma against f*, every step marked by its
    shape label (way down left of each column, way up right).
  - `pinned/hysteresis-diagrams.svg`: amplitude A against Gamma, way up and
    way down, one panel per frequency, shared scale. A_all (with box-sized
    wavelengths) not drawn; the figure says how large it is (D0132).

## How to redo the labels

`tools/l0014_shape_all.sh [OUTDIR]` fetches each loop folder of A0057
(about 300 to 415 MB each; `program fetch` into the shared
`tmp/fetch/`, which other lines also use and clear, so the script waits for
the copy and moves it to `tmp/l0014-E0169/` first), runs the classifier in
8 processes, deletes the copy. About 9 minutes for all ten. Then
`python3 tools/l0014_shape_collect.py OUTDIR` and the figure script.

To look at an SVG here: `uv run --no-project --with resvg-py` with
`font_dirs` pointed at a DejaVu font folder (no Cairo on this machine).

## Jobs in flight

None.

## Next

Waiting for Chris: close the line, or keep it to redraw the figures with
a better pattern measure (period f/2 against f/4, a less strict shape
label). Hysteresis near onset continues in L0017; friction's part in L0022
(proposed).

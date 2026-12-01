# L0014 progress: Fast pass, friction off

**Line closed** on Chris's instruction (Nov 30 18:56).

Last run: 2026-12-01 00:08 UTC (service start; instruction
`lines/L0014/instruction.md`, Chris Nov 30 18:55 and 18:56: one-panel
phase diagram; close the line). Summary: `sessions/2026-11-30-L0014-3.json`.
The run before (Nov 30 17:42): `sessions/2026-11-30-L0014-2.json`.

## What this line is

Ten loops in the paper's 3D layer (N 60000, box 100 D, depth 5.42) with
the engine's friction set to zero, Gamma 1.7 up to 7.0 and back in steps of
0.05, 25 cycles a step, one seed, at f* 0.27, 0.30, 0.33, 0.38, 0.44, 0.50,
0.57, 0.65, 0.74, 0.84 (E0060, finished Nov 19; data in artifact A0057, on
Hatteras).

## Done

- E0060: all ten loops, 2130 steps, no stall, clean energy audit.
- E0169: strict shape label on every step (evidence/E0169-results.json).
  Its 'stripes' at f* 0.74 above Gamma 4 are a kink (checker, Nov 30);
  superseded for the diagram by E0186.
- E0186 (Nov 30 evening): period label (f, f/2, f/4, unsteady) for the
  pattern band (|k| 3..8) and the box band (|k| < 3), shape on the pattern
  band, whole-layer centre-of-mass f/2 and f/4, structure label (squares,
  stripes, hexagons, mixed, kink, long-wave, box-scale, weak, flat; D0155,
  D0157). Evidence evidence/E0186-results.json; per-step snapshots (last 4
  cycles, float16) in sequel-data/runs/E0186/period (A0614).
- E0187: the same labels on the friction baseline fast pass (L0016's
  E0073, A0068), matched with friction off. Friction makes patterns
  stronger up to Gamma 4.4; no subharmonic flat layer with friction there.
  evidence/E0187-results.json, data A0632.
- E0193 (Dec 1, answers the checker): friction run, way up, step by step.
  After whole-layer every-other-cycle onset (Gamma 3.7-3.85) the friction
  pattern fades every step to the end: x4.5, 4.1, 2.4, 2.3 in variance at
  f* 0.44, 0.50, 0.57, 0.65 (x1.3 at 0.38, 1.8 at 0.74, 1.2 at 0.84);
  friction off level or rising. Last complete step before each stop costs
  13-21x CPU per cycle (events per sphere-cycle only 1.3-1.8x); without
  steps over 2x cost the fade is still >= 2x at the same four. Registered
  stall part therefore falsified. evidence/E0193-results.json, figure
  lines/L0014/friction-fade.svg, tools/l0014_friction_fade.py FETCH_DIR
  (needs `program fetch` of A0068 ramp.jsonl and step summary.json files).
  The Nov 30 wording 'friction does not damp / data go against it' is
  withdrawn.
- Pinned (all in lines/L0014/pinned/):
  - phase-diagram.svg: one panel (D0171): mark = structure, colour =
    pattern-band period; weak/flat split by whole-layer f/2 landing. 256 KB. `python3 tools/l0014_pinned.py lines/L0014/pinned`
    (also redraws hysteresis-diagrams.svg; note now says 2 to 3 times in
    amplitude, 4 to 9 in variance).
  - representative-images.png: eight examples by fixed rules,
    `MPLCONFIGDIR=~/Projects/experiments/sequel-data/tmp/mpl uv run --no-project --with matplotlib --with numpy python tools/l0014_images.py ~/Projects/experiments/sequel-data/runs/E0186/period lines/L0014/pinned/representative-images.png`
    (needs the A0614 snapshot folder locally).

## Main findings (one seed, 25-cycle steps)

- f/2 patterns below Gamma ~4.5; f/4 from Gamma 4.3-5.15 at f* 0.57-0.84;
  unsteady at f* 0.27-0.44 above ~4.5.
- Subharmonic flat layer at f* 0.50-0.84, Gamma ~3.8-5.15 (uniform at 0.65,
  0.84; with a kink at 0.74). None at f* 0.27-0.44: patterns persist.
- With friction (to Gamma 4.05-4.4 only): below Gamma ~3.75 patterns
  1.2-1.8x in height (1.4-3.2x variance) at f* 0.30-0.44; above it they
  fade toward flat (E0193) but never reach the weak threshold; at f* 0.50-0.84 weak f/2 pattern from Gamma 2.75-3.1 where
  friction off is flat.

## How to redo the labels

`tools/l0014_period_all.sh OUTDIR [ARTIFACT PREFIX]` (defaults A0057 mu0;
A0068 main for the baseline) fetches each loop, runs tools/l0014_period.py
in 8 processes (hashes every input against the manifest), deletes the copy.
About 1 minute a loop. Then `python3 tools/l0014_period_collect.py OUTDIR`
(friction off) or `python3 tools/l0014_friction_compare.py OUTDIR`
(baseline). tools/l0014_period.py was changed after E0186 only to mark steps
with fewer than 8 cycles instead of failing; E0186's outputs are unaffected.

Record-keeping note: in this run, before anything reached main, I corrected
in place the times on the E0186 and E0187 registrations, the D0154 to D0157
decisions and this run's line records (written ahead of the clock), the
format of D0154 and D0155, the E0187 cost, and the line state and note once
the friction comparison was in. No registration's content changed after its
results existed.

## Jobs in flight

None.

## Next

Nothing: the line is closed. Open physics for other lines: friction past
Gamma 4.4 (does the fading pattern become a subharmonic flat layer?), and a
slow loop through the friction-off flat window at f* 0.65 and 0.84 (L0017).

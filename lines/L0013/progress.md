# L0013: Phase diagrams

Umbrella line for the phase diagram of the paper's 3D layer (box 100 x 100
sphere diameters, N 60000, depth 5.42) under three contact models: friction
off, nudge, and the unmodified engine with friction ("baseline"). Its work
was done in its child lines: the fast passes L0014 (friction off, E0060),
L0015 (nudge, E0065 and the continuations above the wall, E0089) and L0016
(baseline, E0073), all complete; the slow loops L0017 and the wider box
L0018 are still running.

## What's done

- Nov 13 to 18: plan, pilots, recorder, amplitude; fast passes started
  (see `evidence/phase-diagram-plan.md`, PROGRAM.md RQ2).
- Nov 30 (first run of this line on its own): all three fast passes stored
  height snapshots (`fields.npz`) at every step, including the nudge and
  baseline passes (L0015's diagram says otherwise: wrong, 585 and 481 files
  are in the manifests). Registered E0167: the pattern label
  (tools/pattern_shape.py, unchanged) at every step of the three passes, as
  one Hatteras job next to the data (tools/l0013_phase_survey.py). Decisions
  D0130 (nudge loops at f* 0.33 to 0.84 read from the E0089 continuation
  folders only) and D0131 (patterned at band variance >= 0.15 D^2 as
  registered; counts also reported at 0.5, L0017's settled-loop threshold).
- Drawing script for the pinned phase diagram: tools/l0013_phase_diagram.py
  SURVEY_JSON lines/L0013/pinned/phase-diagram.svg --date YYYY-MM-DD.
  Three panels (one per model), Gamma up, f* across; left of each column
  the way down, right the way up; mark = pattern label, grey dot = not
  patterned, cross = stopped step.
- Frozen tests 74/74 at the start of the Nov 30 run.

## Jobs in flight

- E0167 survey job on Hatteras: see the bottom of this file for the job id
  (filled in once the submit returned). Expected under 2 CPU-hours.
  The first submit attempt (04:40Z) was stopped by the agent tool's
  10-minute background limit while Hatteras copied the 6 GB of inputs; no
  job was created, but a partly filled run folder for E0167 may be left on
  Hatteras (the agent may not delete there).

## Next

1. `program jobs`; the survey JSON lands in
   `~/Projects/experiments/sequel-data/mirror/E0167/hatteras-<job>/out/E0167-survey.json`.
   Copy it to `evidence/E0167-results.json` (record path, size, SHA-256).
2. Draw the pinned diagram from it; commit `lines/L0013/pinned/phase-diagram.svg`.
3. Judge E0167 against its three predictions (counts at 0.15 and at 0.5 D^2)
   and write the outcome. Check by eye a handful of steps where nudge and
   baseline labels disagree (program fetch the two fields.npz, run
   tools/pattern_shape.py --png-dir).
4. Then: the cross-model comparison of amplitude against Gamma at the nine
   frequencies where all three models ran (L0016's stated next step).

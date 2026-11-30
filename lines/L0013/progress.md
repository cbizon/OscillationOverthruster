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

- E0167 survey job: the second submit (started 05:00Z, inputs A0057, A0068,
  A0061:nudge-3d-f0.27, A0061:nudge-3d-f0.30 and the eight E0089 folders) was
  still copying inputs on Hatteras when the Nov 30 run ended at about 05:32Z,
  so no job id is known. FIRST THING next run: `program jobs` and look for an
  E0167 job (or `~/Projects/experiments/sequel-data/jobs/hatteras-*.json`
  naming E0167). If none exists and no submit is running, resubmit the same
  command (in sessions/2026-11-29-L0013.json and the commit history), run
  in the background with a 2-hour limit, or split it into three jobs, one per
  model, so each copy is smaller. Expected under 2 CPU-hours. A timer
  restarts the line at about 07:58Z Nov 30.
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

## The E0167 submit command (as run at 05:00Z Nov 30)

Arguments: for each f* in 0.27 0.30 0.33 0.38 0.44 0.50 0.57 0.65 0.74 0.84,
`mu0:F=$ROBOROBO_IN/A0057/mu0-3d-fF baseline:F=$ROBOROBO_IN/A0068/main-3d-fF`,
and `nudge:F=$ROBOROBO_IN/<E0089 folder>/out/loop` with folders
0.33 20261122T052646Z (A0177), 0.38 20261122T052723Z (A0180),
0.44 20261122T052753Z (A0200), 0.50 20261122T052850Z (A0194),
0.57 20261122T052946Z (A0176), 0.65 20261122T053022Z (A0184),
0.74 20261122T053056Z (A0183), 0.84 20261122T053143Z (A0181);
`nudge:F=$ROBOROBO_IN/nudge-3d-fF` for 0.27 and 0.30.

    program submit --host hatteras --experiment E0167 --time 6:00:00 --mem 8G --cpus 1 \
      --input A0057 --input A0068 --input A0061:nudge-3d-f0.27 --input A0061:nudge-3d-f0.30 \
      --input A0176 --input A0177 --input A0180 --input A0181 --input A0183 --input A0184 \
      --input A0194 --input A0200 -- bash -c "uv run python tools/l0013_phase_survey.py \$ROBOROBO_OUT/E0167-survey.json <arguments>"

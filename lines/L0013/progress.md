# L0013: Phase diagrams

Umbrella line for the phase diagram of the paper's 3D layer (box 100 x 100
sphere diameters, N 60000, depth 5.42) under three contact models: friction
off, nudge, and the unmodified engine with friction ("baseline"). Its work
was done in its child lines: the fast passes L0014 (friction off, E0060),
L0015 (nudge, E0065 and the continuations above the wall, E0089) and L0016
(baseline, E0073), all complete; the slow loops L0017 and the wider box
L0018 are still running.

## What's done

- Nov 30 14:54Z run (timer): no E0167 job existed; resubmitted, timed out
  again; split per model (see Jobs in flight).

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

- E0167 survey, split per contact model (decision D0144, blocker B0013:
  the one-job submit copies ~5 GB on Hatteras and runs past the service's
  30-minute per-call limit; it failed that way at 05:00Z and 14:55Z Nov 30,
  no job created). Copy speed seen: 0.7 GB in about 7 minutes.
  - baseline: Hatteras job 166747 (submitted 15:43Z Nov 30, input A0068),
    writes out/E0167-survey-baseline.json.
  - nudge (inputs A0061:nudge-3d-f0.27, :nudge-3d-f0.30 and the eight E0089
    folders), then friction off in two halves (A0057:mu0-3d-fF, f* 0.27-0.44
    and 0.50-0.84): submitted one after another by the detached script
    ~/Projects/experiments/sequel-data/logs/E0167-submit-chain.sh, started
    ~15:44Z; logs E0167-submit-{nudge,mu0-a,mu0-b}.log in the same folder,
    E0167-submit-chain.done when all three calls returned. Outputs
    E0167-survey-nudge.json, -mu0-a.json, -mu0-b.json.
  - FIRST THING next run: `program jobs`; read the three submit logs. Any
    part without a job: resubmit it alone (commands in the chain script).
    If a half still times out, split further by frequency.
  - Timer set for about 16:58Z Nov 30.

## Next

1. `program jobs`; the four survey JSONs land in
   `~/Projects/experiments/sequel-data/mirror/E0167/hatteras-<job>/out/`.
   Merge them (same format, disjoint model/f* keys) into
   `evidence/E0167-results.json` (record each source path, size, SHA-256).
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

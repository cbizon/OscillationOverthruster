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
- Nov 30 04:35Z: all three fast passes stored height snapshots
  (`fields.npz`) at every step. Registered E0167: the pattern label
  (tools/pattern_shape.py, unchanged) at every step of the three passes, on
  Hatteras next to the data (tools/l0013_phase_survey.py). Decisions D0130
  (nudge f* 0.33 to 0.84 from the E0089 continuation folders only) and D0131
  (patterned at band variance >= 0.15 D^2; counts also at 0.5).
- Nov 30 14:54Z: one-job submit timed out twice (B0013); split per model
  (D0151, first recorded under the duplicated id D0144). Baseline part became Hatteras job 166747.
- Nov 30 16:06Z (service, job 166747 ended): baseline part collected
  (artifact A0529, 10 loops, 481 steps), friction-off halves too (jobs
  166779, 166780; onset at 0.15 D^2: Gamma 1.9-2.3 at f* 0.27-0.44, 4.0-5.4
  at 0.50-0.84, so prediction (iii) holds at both thresholds). Partial counts in
  `evidence/E0167-results.json` (tools/l0013_survey_summary.py). Baseline
  way-up onset at 0.15 D^2: Gamma 2.55 (f* 0.30, 0.33), 2.65, 2.75, 2.85
  (0.50), 2.9 (0.57, 0.65), 3.0 (0.74), 3.15 (0.84); f* 0.27 broke on its
  first step. So prediction (i) already fails for baseline at f* 0.74 and
  0.84; not judged until all parts are in. Pinned diagram drawn with the
  baseline panel only (others marked "not surveyed yet").
- The detached submit chain of the 14:54Z run died when that run ended (no
  process left, the nudge log stops after uv's install lines): background
  processes do NOT outlive a run here. Submit calls must finish inside a run.
- Running three submits at once raced on pushing the same commit to
  Hatteras ("cannot lock ref ... reference already exists"): the second and
  third failed before any copy. Stagger them by a minute.
- Drawing: tools/l0013_phase_diagram.py SURVEY_JSON OUT.svg --date D, where
  SURVEY_JSON is the `--loops` output of tools/l0013_survey_summary.py.
- L0016 drew its own baseline diagram from a separate labelling (E0170);
  compare once E0167 is complete.

## Jobs in flight

- E0167 parts collected: baseline job 166747 (A0529), friction off f* 0.27-0.44
  job 166779 (A0558), f* 0.50-0.84 job 166780 (A0559). Merged in
  `evidence/E0167-results.json`; pinned diagram drawn from the three.
- E0167 nudge: NO JOB yet. Nov 30 17:14Z the whole nudge part, submitted
  alone, timed out at 17:45Z with no job (log E0167-submit-nudge-3.log).
  Then split it in `sequel-data/logs/E0167-submit-part.sh`:
  `nudge-h` = the eight E0089 folders (Hatteras only, 0.92 GB), submitted
  alone at 17:46Z, still running at 17:58Z when the run ended (the client
  probably dies with the run; log E0167-submit-nudge-h.log);
  `nudge-l` = f* 0.27, 0.30 (A0061 sub-folders) NOT submitted.
- Timer: about 18:36Z Nov 30. FIRST `program jobs`. If a nudge-h job
  exists: submit `nudge-l` alone, in the foreground. If none: the per-call
  limit is the problem whatever the input; ask Chris (B0013), and don't
  keep resubmitting.

## Next

1. Scratch: use and empty ONLY `~/Projects/experiments/sequel-data/tmp/l0013/` (other lines run tests in tmp/; emptying all of it deleted L0015's files, B0014). `program jobs`; survey JSONs land in
   `~/Projects/experiments/sequel-data/mirror/E0167/hatteras-<job>/out/`.
   `python3 tools/l0013_survey_summary.py --loops ~/Projects/experiments/sequel-data/tmp/l0013/E0167-merged.json <all JSONs>`
   and the same without --loops to `evidence/E0167-results.json`.
2. Redraw `lines/L0013/pinned/phase-diagram.svg` from the merged file; commit.
3. Judge E0167 (predictions i to iii, both thresholds; the counts are in
   the results file) and write the outcome. Check by eye a few steps where
   nudge and baseline labels disagree.
4. Then: amplitude against Gamma for the three models side by side at the
   nine frequencies where all three ran.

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

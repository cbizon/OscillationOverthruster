# L0015: Fast pass, nudge

## Instruction (lines/L0015/instruction.md)

- Nov 29: the diagram should show pattern type and transitions; hysteresis is
  provisional (possibly a ramp-speed artifact); complete the phase diagram.
- Nov 30: show the patterns on the phase diagrams and complete the runs,
  ignore the CPU cap.

## What's done

- **E0065 (fast pass, ten frequencies, Mac):** start Gamma 3.0, down to a
  floor (2.0 to 2.35, set by the old half-hour cap), up to the wall. f* 0.27
  never finished step 0 (49 of 50 cycles at the half-hour cap, no
  checkpoint); f* 0.30 stopped at 4.35 (half-hour cap, after 4.3 completed).
  Data on Hatteras as artifact A0061.
- **E0089 (continuations, f* 0.33 to 0.84):** all eight stopped on the
  48 CPU-hour step cap at Gamma 4.55 (f* 0.38) or 4.6; period-2 (cheap and
  expensive cycles alternate); f* 0.44 and 0.50 one unfinished cycle of
  at least ~700,000 events per particle. Outcome: falsified. Artifacts
  A0177 (0.33), A0180 (0.38), A0200 (0.44), A0194 (0.50), A0176 (0.57),
  A0184 (0.65), A0183 (0.74), A0181 (0.84); each holds the whole loop
  history in `out/loop`.
- **E0088:** inelastic ball model predicts cost peak near 4.6, falling by 5.0.
- **Nov 30 17:39Z run:** registered **E0185** (finish all ten loops, no CPU
  cap, checkpoint every cycle; D0152) and D0153 (f* 0.27 from scratch:
  3.0 -> 2.0 -> 7.0 -> 2.0). `tools/ramp.py --checkpoint-every` added
  (only adds a file write at a cycle end; trajectory unchanged).
  `tools/l0015_pattern_diagram.py` written (pattern type per step, ticks
  where the kind changes; reads L0013's E0167 survey JSON format; tested on
  the baseline survey with `--model baseline`). Frozen tests: 74 passed.

## Jobs in flight (E0185, Hatteras, 7-day Slurm limit each, 1 CPU, 4G)

| f* | job | input | starts at |
|---|---|---|---|
| 0.27 | 166896 | none (from scratch; Gamma list in sequel-data/logs/E0185-gammas-027.txt) | step 0, Gamma 3.0 |
| 0.30 | 166895 | A0061:nudge-3d-f0.30 | step 79, Gamma 4.35 |
| 0.33 | 166882 | A0177:out/loop | step 84, Gamma 4.6 |
| 0.38 | 166884 | A0180:out/loop | step 83, Gamma 4.55 |
| 0.44 | 166869 | A0200:out/loop | step 84, Gamma 4.6 (first cycle checked identical to E0089) |
| 0.50 | 166879 | A0194:out/loop | step 84, Gamma 4.6 |
| 0.57 | 166888 | A0176:out/loop | step 84 |
| 0.65 | 166889 | A0184:out/loop | step 84 |
| 0.74 | 166891 | A0183:out/loop | step 84 |
| 0.84 | 166894 | A0181:out/loop | step 84 |

Submitted with `~/Projects/experiments/sequel-data/logs/E0185-submit.sh` (commands
there; Gamma lists in `logs/E0185-gammas-*.txt`). 166869, 166879 ran commit
61e6457, 166882 584d6f1, the rest cc58ee7 (same ramp.py logic for running
jobs; cc58ee7 adds the resume of a "running" step). Each job's
outputs: `$ROBOROBO_OUT/loop` (ramp.jsonl, step folders with fields.npz).
If a job hits the 7-day limit: continue it from its own artifact
(`--input <its artifact>:out/loop`, same command), never from scratch.
A job killed inside a step leaves that step "running" with no ramp.jsonl
row: continue_loop.sh keeps it (it only removes steps with a non-completed
ramp.jsonl row), and ramp.py (commit cc58ee7 on) resumes it from its last
whole-cycle checkpoint. Tested on a tiny 2D ramp only.

## Patterns on the diagram

- Labels for the existing nudge steps (everything up to Gamma 4.55/4.6, and
  f* 0.27/0.30 from A0061) come from L0013's survey E0167, nudge part
  (L0013's to run; it had no job at 17:39Z Nov 30, L0013 timer ~18:09Z).
  Its output: `~/Projects/experiments/sequel-data/mirror/E0167/hatteras-<job>/out/E0167-survey-nudge*.json`.
- When it lands: `python3 tools/l0015_pattern_diagram.py
  lines/L0015/pinned/phase-diagram.svg <nudge survey json> --date <d>
  --source "E0167 nudge part (E0065, E0089)"`, commit, and update the line's
  `pinned` description (the old amplitude tool, tools/l0015_phase_diagram.py,
  is then superseded).
- New steps from E0185 need labels too: run tools/l0013_phase_survey.py on
  E0185's loop folders as an L0015 experiment on Hatteras (inputs = E0185
  artifacts), once loops have advanced; the last survey file given to the
  drawing tool wins per f*.

## What's next

1. `program jobs`: follow E0185 (ramp.jsonl in the mirror). Check that each
   job's first rerun step reproduces the old step's first cycles (same
   checkpoint, deterministic engine) and that checkpoints are written each cycle.
2. Draw the pattern diagram once L0013's nudge labels exist.
3. Judge E0185 when the loops finish: (i) no non-physical/frozen steps,
   (ii) expensive-cycle cost at 5.0 below 4.6 (ball model), (iii) no
   energy gains. Per-cycle costs from audit.json (D0090), per pair of cycles.

## Rules learned

- sequel-data/tmp is shared and other lines empty it mid-run: keep anything
  a running script needs in sequel-data/logs.
- program submit refuses (in seconds) while the tree has uncommitted
  changes: commit first, and don't edit tracked files while a chain of
  submits runs.

- Per-cycle costs from each cycle's audit.json count, never step averages;
  counters are running totals: difference steps.
- Tests: pytest with `--basetemp ~/Projects/experiments/sequel-data/tmp/pytest/...`.
- Record timestamps from the clock.
- `program submit` takes ~2 min (more when the input is a big folder);
  run them one after another, never in parallel.
- `--input A0123:sub/path` lands at `$ROBOROBO_IN/<basename of sub/path>`.

## Key evidence files

- `evidence/E0089-cycle-table.json`, `evidence/E0089-step-table.json`,
  `evidence/E0089-pair-ratios.json`
- `evidence/E0065-results.json`, `evidence/E0085-nudge-wall-fields.json`,
  `evidence/E0088-comparison.json`

## Tools

- `tools/ramp.py`, `tools/continue_loop.sh`, `tools/field_recorder.py`,
  `tools/lc_counters.py`, `tools/inelastic_ball.py`
- `tools/e0089_step_table.py`, `tools/e0089_cycle_table.py`, `tools/e0089_pair_ratios.py`
- `tools/l0015_phase_diagram.py` (amplitude diagram, current pinned file)
- `tools/l0015_pattern_diagram.py` (pattern-type diagram, to replace it)

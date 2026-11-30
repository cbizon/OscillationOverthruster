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

See the table in "Job ids" below (filled at submission). Each job's
outputs: `$ROBOROBO_OUT/loop` (ramp.jsonl, step folders with fields.npz).
If a job hits the 7-day limit: continue it from its own artifact
(`--input <its artifact>:out/loop`, same command), never from scratch.
Note: in a step that is still running, its checkpoint is the last whole
cycle; continue_loop.sh removes a non-completed last step, which would
throw that away. Before continuing a timed-out job, change continue_loop.sh
to keep a step whose outcome is "running"/absent and let ramp.py resume it
(ramp.py's resume path needs a summary without "outcome" or a new flag).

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

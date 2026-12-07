# L0015: Fast pass, nudge

## Instruction (lines/L0015/instruction.md)

- Nov 29: the diagram should show pattern type and transitions; hysteresis is
  provisional (possibly a ramp-speed artifact); complete the phase diagram.
- Nov 30: show the patterns on the phase diagrams and complete the runs,
  ignore the CPU cap.

## What's done

- **E0065 (fast pass, ten frequencies, Mac):** start Gamma 3.0, down to a
  floor (2.0 to 2.35, set by the old half-hour cap), up to the wall. Data on
  Hatteras as artifact A0061.
- **E0089 (continuations, f* 0.33 to 0.84):** all eight stopped on the old
  48 CPU-hour step cap at Gamma 4.55/4.6. Outcome: falsified.
- **E0088:** inelastic ball model predicts cost peak near 4.6, falling by 5.0.
- **E0185 (Nov 30):** finish all loops, no CPU cap, checkpoint every cycle.
  Seven jobs ran to their 7-day limit and ended Dec 7 18:02-18:25Z (TIMEOUT);
  artifacts A1018 (0.33), A1019 (0.38), A1020 (0.57), A1021 (0.65), A1022
  (0.74), A1023 (0.84), A1024 (0.30). Where each stood and what it lost
  (only whole-cycle checkpoints): `evidence/E0185/limit-20261207.json`:
  0.38 lost ~93 h (its unfinished second Gamma 4.6 cycle, since Dec 3 21:16Z),
  0.65 ~19 h (4.6 cycle 25), 0.30 ~16 h (4.6 cycle 3), 0.84 ~2 h (4.6 down,
  cycle 15), others < 0.3 h. f* 0.27 froze at 2.05 up (A0781, step-021-g2.05):
  E0185's 'no step freezes' failed. Outcome NOT yet written (when loops finish).
- **E0204:** f* 0.27 continued from 2.0 straight to 2.1 (D0183).
- **E0198:** pattern labels for every step up to 4.55/4.6 (589 steps:
  251 unpatterned, 20 unreadable, 318 patterned = 207 mixed, 76 stripes,
  35 squares; say 'mixed is commonest among patterned', never 'of 589').
  Pinned diagram drawn from it.
- **E0287:** checkpoints inside a cycle resume exactly (six kills, bit for
  bit). DEPARTURE (checker Dec 7): registered for 3 cycles, ran 12 so that
  saves and resumes fell inside cycles; pass condition unchanged.
- **E0288:** loops continued with checkpoints inside a cycle (every 20 CPU min).
- **E0289 (Dec 7 18:40Z, checker's challenge):** do those saves change cycle
  cost? 10 seeds, small system (2,400 spheres, Gamma 4.6, f* 0.44, 12 cycles).
  Save after every chunk vs unchanged: geometric-mean ratio 0.92 (95% 0.78 to
  1.08), cheaper in 6/10; medians equal (5,518 vs 5,469 collisions per
  particle, cycles 3-12). Big drops only at the two seeds whose unchanged runs
  were unusually expensive. Scaled arm (0.2 CPU min) hardly saved (0-2 per
  run). INCONCLUSIVE: no sign of bias, up to ~20% either way not excluded.
  D0296: keep the saves; read restarted cycle cost as a second sample only
  within that margin. Evidence `evidence/E0289-results.json`, data A1025.

## Jobs in flight (Hatteras, 7-day limit, 1 CPU, 4G; all E0288 unless said)

| f* | job | input | started | where it starts |
|---|---|---|---|---|
| 0.27 | 167224 (E0204) | A0781:out/loop | Dec 1 19:51Z | 4.55 cycle 4 at Dec 7 snapshot; limit ~Dec 8 19:50Z |
| 0.30 | 168532 | A1024 | Dec 7 18:37Z | 4.6 cycle 3 |
| 0.33 | 168525 | A1018 | Dec 7 18:10Z | 5.05 cycle 10 |
| 0.38 | 168526 | A1019 | Dec 7 18:14Z | 4.6 cycle 2 (restarted from cycle-1 end) |
| 0.44 | 168460 | A1016 | Dec 7 08:36Z | 4.6 cycle 2: 9.76 CPU-h at 18:23Z, 29 saves, no slow stretches |
| 0.50 | 168461 | A1017 | Dec 7 08:38Z | 4.6 cycle 2: 9.76 CPU-h at 18:26Z, 29 saves |
| 0.57 | 168528 | A1020 | Dec 7 18:17Z | 4.95 down, cycle 25 |
| 0.65 | 168529 | A1021 | Dec 7 18:24Z | 4.6 cycle 25 |
| 0.74 | 168530 | A1022 | Dec 7 18:28Z | 4.8 cycle 12 |
| 0.84 | 168531 | A1023 | Dec 7 18:32Z | 4.6 down, cycle 15 |

The 0.44/0.50 step cpu_seconds carries the lost attempt: restarted cycle's
own cost = step CPU minus 155.74 (0.44) / 151.84 (0.50) h. For 0.38: step
CPU carries 89.18 h at the limit; cycle 1 took ~170 s, so own cost = step
CPU minus ~89.2. E0288 (i) falsified for a loop if a restarted cycle passes
300 CPU-h unfinished.

**At each 7-day limit (~Dec 14 08:40Z for 0.44/0.50, ~Dec 14 18:10-18:40Z for
the rest; each end starts the line):** continue from ITS OWN new artifact with
`bash ~/Projects/experiments/sequel-data/logs/E0288-submit.sh F=AXXXX ...`,
one submit after another (2.5-7 min each; run it in the background with a
long timeout: a 10-min foreground wait gets killed, though the submit itself
still goes through). Report, per the checker: the age of the checkpoint it
resumes from, and whether a slow stretch was open at the limit (no save is
taken inside one; 0.44's longest was 72 CPU min).
E0204 (0.27) at ~Dec 8 19:50Z: its Gamma list is logs/E0204-gammas-027.txt,
NOT the full list: write the command by hand from logs/E0204-submit.sh +
`--checkpoint-cpu-minutes 20`, under E0288. Never resubmit without the flag.

## E0290 (Dec 7 19:00-19:25Z, collected): NO SNAPSHOTS SINCE NOV 30

Survey of the seven ended loops (jobs 168535-168541, artifacts A1026-A1032,
`evidence/E0290-labels.json`). Reproducible: 457 of 458 shared steps agree
with E0198 (the other, 0.30 at 4.35, was re-run by E0185). But ALL 204 steps
run by E0185 are 'unreadable': fields.npz has var/spec per frame but field
and kept_frames empty, because tools/field_recorder.py keeps snapshots only
if SEQUEL_FIELD_FRAMES is set, and E0185/E0288 never set it (L0016 hit the
same, see tools/l0016_relabel_run.sh). Outcome: inconclusive.

**D0297, to do at the next run (timer 20:41Z Dec 7):**
1. Register a new experiment (E0288's command + `SEQUEL_FIELD_FRAMES=0,8,16,24`
   exported inside the job's bash -c, before continue_loop.sh). Write
   logs/E0291?-submit.sh (copy of E0288-submit.sh with the export).
2. Check first that continuing from a CANCELLED job's artifact resumes the
   running step from its checkpoint inside a cycle: read tools/continue_loop.sh
   (does it pass --resume for the unfinished step and keep checkpoint.npz?).
   If not, fix and test locally before cancelling anything.
3. Then one loop at a time: `program cancel <job> --reason D0297`, wait for
   `program jobs` to give its artifact, submit from it. Jobs: 168532 (0.30),
   168525 (0.33), 168526 (0.38), 168460 (0.44), 168461 (0.50), 168528 (0.57),
   168529 (0.65), 168530 (0.74), 168531 (0.84). Background the chain with a
   long timeout.
4. Relabel the steps without snapshots: from kept checkpoints (every 0.5 in
   Gamma, --keep-checkpoints-every 0.5) by a 25-cycle rerun with snapshots
   (as l0016_relabel_run.sh), or patterned/unpatterned from the 'var' series.
Redraw: `uv run python tools/l0015_pattern_diagram.py lines/L0015/pinned/phase-diagram.svg
<E0198 survey files> <new survey files> --date <d> --source "..."` (last
file per f* wins). 0.27's 2.05-up drawn as stopped, 2.1 follows a double step.

## What's next

1. `program jobs`; then D0297 (above): snapshots kept from now on; relabel.
2. Follow 0.38/0.44/0.50 restarted Gamma 4.6 cycles (cost, saves rising,
   slow stretches, pace with tools/l0015_slow_cycle.py PREV=).
3. E0204 limit ~Dec 8 19:50Z: continue under E0288 (see above).
4. Judge E0185 when loops finish (falsified on frozen time at f* 0.27 2.05
   up, A0781 step-021-g2.05; per-cycle costs from audit.json).

## Rules learned

- sequel-data/tmp is shared and other lines empty it mid-run: keep anything
  a running script needs in sequel-data/logs.
- program submit refuses while the tree has uncommitted changes: commit
  first, and don't edit tracked files while a chain of submits runs.
- The service records ended jobs on main itself: merge main into the line
  branch to see them (Dec 7: three of seven were recorded only there).
- The system python3 has no numpy: run tools with `uv run python`.
- Per-cycle costs from each cycle's audit.json count, never step averages.
- Tests: pytest with `--basetemp ~/Projects/experiments/sequel-data/tmp/pytest/...`.
- Take every ledger `at` from `date -u` when writing the record.
- `--input A0123:sub/path` lands at `$ROBOROBO_IN/<basename of sub/path>`.

## Key evidence files

- `evidence/E0185/limit-20261207.json`, `evidence/E0288/progress-20261207b.json`,
  `evidence/E0289-results.json`, `evidence/E0287-results.json`
- `evidence/E0198-labels.json`, `evidence/E0185/progress-2026120*.json`,
  `evidence/E0185/slow-cycle-2026120*.json`, `evidence/E0185/f084-steps-2026120*.json`
- `evidence/E0089-cycle-table.json`, `evidence/E0089-step-table.json`,
  `evidence/E0065-results.json`, `evidence/E0088-comparison.json`

## Tools

- `tools/ramp.py`, `tools/continue_loop.sh`, `tools/field_recorder.py`,
  `tools/lc_counters.py`, `tools/inelastic_ball.py`, `tools/lc_subcycle.py`
- `tools/l0015_loop_progress.py OUT EXP NOTE <mirror job dirs>`
- `tools/l0015_slow_cycle.py OUT NOTE [PREV=old.json] LABEL=summary...`
- `tools/l0015_step_costs.py OUT LOOP_DIR --from-step N`
- `tools/l0015_pattern_diagram.py` (the pinned file), `tools/l0013_phase_survey.py`
- `tools/l0015_subcycle_test.py` (E0287), `tools/l0015_save_cost_test.py` (E0289)

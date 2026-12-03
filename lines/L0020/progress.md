# L0020 Grapenuts evaluation: progress

Question (Chris, Nov 19 debrief): "Evaluation of the code in
~/Projects/experiments/grapenuts which is another solution to this problem.
Evaluation means both having the checker look at it, but also building a
phase diagram, comparing energies to baseline, etc."

**Current instruction: `lines/L0020/instruction.md`, entry of 2026-11-29
21:56 (Chris), plus Chris's two answers of 23:19 and 23:21.** Tune only the
spring stiffness and the kicks per contact time until grapenuts passes all
checks at every grid condition (survival 120 cycles, bulk vs baseline,
energy), then back off to the cheapest passing setting; report physics and
cost tables per setting. Don't check in between steps; keep going across
runs. Three seeds for any setting reported as passing.
- Answer 23:19: energy is reported, not a gate (D0128): "If it passes bulk
  physics then we're good".
- Answer 23:21: "the 3D case" = first the 3D survival case (Gamma 5, f* 0.44,
  N 2400, L 20), then the 3D 60,000-sphere conditions (N 60000, L 100, depth
  5.42; Gamma 3 f* 0.44 and Gamma 6 f* 0.84 bulk, Gamma 5 f* 0.44 survival).

## State (Dec 3, 07:39Z service run; summary sessions/2026-12-03-L0020-2.json)

Started by E0229 jobs 167723 (G3 seed 2, A0895) and 167724 (G3 seed 3,
A0896) ending: both COMPLETED, 120 cycles, 0 slow, 61.9 and 62.1 CPU-s/cycle
(seed 1: 68), 2.08 CPU-h each. Collected -> evidence/E0229-results.json
(tune_collect_jobs.py). E0229 outcome NOT yet written (waits for G5 seeds).
Checker review 2026-12-03-L0020 answered:
- finding 1: line state bullet 1 reworded as the checker asked (one seed
  fails the referee block rule at G6; passes by D0197, worst -2.4 of 3.61).
  Still to do: put D0197-for-block-rule to Chris as its own item when
  proposing closure.
- finding 3: tools/tune_engine_window_cost.py ->
  evidence/L0020-engine-g6-window-cost-2026-12-03.json (D0229: CPU taken
  proportional to audit events). Engine G6 per cycle: whole run 21-153,
  cycles 20-120 est. 17-138, 60-120 17-217; seeds 4, 5 settled 17-21; seed 5
  burst cycle 3 (89,411 events/sphere). Table added to tuning-tables.md.
- finding 4: tune_cost_summary.py fills engine_2d_per_cycle and
  engine_over_grapenuts_2d_per_cycle -> evidence/L0020-cost-summary-2026-12-03-run2.json
  (grapenuts/engine per cycle: 3.13 f*0.3 d5, 3.52 f*0.5 d5, 2.93 f*0.5 d10,
  0.85 f*0.3 d10). Both tools now also read E0229-results.json.
- findings 2, 5: budget figure from program check after the last record;
  ledger times from the clock.

Earlier (Dec 3 05:06Z run): five-seed spread evidence/E0216-spread-5seeds.json;
judge evidence/L0020-judge-2026-12-03.json; trend
evidence/L0020-no-baseline-trend-2026-12-03.json; E0201, E0213, E0216
supported, E0217 falsified; D0225, D0226.

## Plan (decide alone; don't ask Chris between steps)

1. E0229 G5 jobs 167725, 167726 end (~23:30Z Dec 3): uv run --frozen python
   tools/tune_collect_jobs.py E0229:167723:A0895 E0229:167724:A0896
   E0229:167725:<art> E0229:167726:<art> --out evidence/E0229-results.json
   (rewrites the file with all four); rerun tune_cost_summary.py (new dated
   --out) and tune_tables.py. Write the E0229 outcome (cost_actual = sum of the
   four job records' cpu_hours).
2. If all pass: final statement in tuning-tables.md (cheapest passing setting
   1e10/20; cost vs 1e10/320 and the engine), line state, and propose closing
   the line in `questions` (Chris opened it; closing is Chris's call); in the
   same run put to Chris, as its own item, that at 60k G6 the line's
   seed-spread rule (D0197) replaced the referee's block rule, which seed 1
   fails (checker 2026-12-03-L0020 finding 1).
   If one fails: register the next stiffer/finer setting at that condition.
3. Rebuild tables: uv run --frozen python tools/tune_tables.py
   evidence/L0020-judge-2026-12-03.json --trend
   evidence/L0020-no-baseline-trend-2026-12-03.json --states
   evidence/E0175-states.json --out lines/L0020/pinned/tuning-tables.md

Open question to Chris: none.

## Notes

- `program submit` refuses while tracked files are modified; untracked files
  are fine. Submission takes ~25 s a job: submit one seed (13 jobs, ~5 min) per background call so the 10-min limit never stops it.
- Wait loops: use a plain file test, not a /proc scan (it hung 10 min).
- sequel-data/tmp is shared with other lines; keep drafts in the worktree.
- `uv run` rewrites `uv.lock`; use `uv run --frozen` or `git checkout uv.lock`.
- Background processes on this container don't outlive the session.
- Write ledger `at` times from the clock when writing, never a planned time.
- No `caffeinate`, `uptime`, `pmset`, `ps`, `pgrep` here; /proc only.
- No `/usr/bin/time`; time local tools with bash `time` (TIMEFORMAT).
- Ledger records need `by`; decisions have no `line_id` and `alternatives`
  is a list.
- Take ids from `program next-id` right before use.
- 60k summary.json cpu_seconds is cumulative over the pilot and continuation.

## Jobs (Hatteras), in flight

- E0229 (1e10/20, 60k, fresh starts): 167725 G5 seed 2, 167726 G5 seed 3
  (limit 3 d), submitted 2026-12-03 05:23Z, ~18 h. (167723, 167724 G3
  collected Dec 3 07:4xZ.)

No timer set; job ends start the line.

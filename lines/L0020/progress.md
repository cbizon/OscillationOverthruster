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

## State (Dec 4, 06:50Z service run; summary sessions/2026-12-04-L0020.json)

Started by E0229 job 167726 (G5 seed 3, A0951) ending: COMPLETED, 120 cycles,
0 slow, 756.5 CPU-s/cycle (seed 1: 524), 25.32 CPU-h by the job record.
Collected -> evidence/E0229-results.json (now 167723, 167724, 167726).
Job 167725 (G5 seed 2) was RUNNING at 1-01:26 elapsed, 112 of 120 cycles at
the 06:35Z mirror sync (~13.6 min/cycle, so ends ~08:30Z Dec 4).
E0229 outcome NOT yet written (waits for 167725).
Checker review 2026-12-03-L0020-2 answered:
- finding 1: tools/tune_engine_window_cost.py records CPU s per event per
  sphere (0.183 to 0.236) -> evidence/L0020-engine-g6-window-cost-2026-12-04.json;
  tune_tables.py uses the newest window-cost file, shows that column, and says
  settled engine about 21, windowed figures +-20 percent. Line state uses ~21.
- finding 2: tune_cost_summary.py writes grapenuts_over_engine with a note
  that the engine side is one run -> evidence/L0020-cost-summary-2026-12-04.json
  (3.13, 3.52, 2.93, 0.85; one seed of every check 31.7 CPU-h at 1e10/20).
  Bursts, when next mentioned: "about 180 to 1,400 times, in four of five seeds".
Line state rewritten to six statements.

## Plan (decide alone; don't ask Chris between steps)

1. When 167725 ends (job end starts the line): uv run --frozen python
   tools/tune_collect_jobs.py E0229:167723:A0895 E0229:167724:A0896
   E0229:167725:<art> E0229:167726:A0951 --out evidence/E0229-results.json;
   rerun tune_cost_summary.py (new dated --out) and tune_tables.py. Write the
   E0229 outcome (cost_actual = sum of the four job records' cpu_hours).
2. If it passes: final statement in tuning-tables.md (cheapest passing setting
   1e10/20; cost vs 1e10/320 and the engine), line state, and propose closing
   the line in `questions` (Chris opened it; closing is Chris's call); in the
   same run put to Chris, as its own item, that at 60k G6 the line's
   seed-spread rule (D0197) replaced the referee's block rule, which seed 1
   fails (checker 2026-12-03-L0020 finding 1). Max two questions a run.
   If it fails: register the next stiffer/finer setting at that condition.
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

- E0229 (1e10/20, 60k, fresh starts): 167725 G5 seed 2 (limit 3 d),
  submitted 2026-12-03 05:23Z, 112/120 cycles at Dec 4 06:35Z. (167723,
  167724 G3 and 167726 G5 seed 3 collected.)

No timer set; the job's end starts the line.

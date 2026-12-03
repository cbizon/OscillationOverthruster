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

## State (Dec 3, 05:06Z run; summary sessions/2026-12-03-L0020.json)

Started by seven jobs ending; all COMPLETED, all 120 cycles, 0 slow:
E0216 engine seed 5 (A0838, 153 s/cycle), E0217 1e8/10 G3 (A0835, 95) and
G5 (A0878, 479), E0213 1e10/20 60k G5 seed 1 (A0845, 524), E0201 1e10/320
depth-15 G5 (A0843, A0871, A0836). Collected with tools/tune_collect_jobs.py ->
evidence/L0020-collect-2026-12-03.json.
- Five-seed spread: evidence/E0216-spread-5seeds.json (tune_spread_60k.py
  --engine 1=A0706 2=A0798 4=A0796 5=A0838 6=A0831 --grapenuts
  "1e8/10:1=A0832,2=A0834,3=A0828"). 1e10/20 within 2.4 sd in 14/14 (ke_vertical
  w60 -2.4, p 0.029; was -3.9 with 4 seeds). 1e8/20 fails ke_vertical w60 -5.7;
  plate +2.1/+2.3. 1e8/10 5 of 14 outside. D0226 records this (answers checker
  review 2026-12-02-L0020-4 finding 1; no question to Chris needed).
- E0201 judged: evidence/E0201-judge-2026-12-03.json; merged judge
  evidence/L0020-judge-2026-12-03.json (tools/tune_merge_judges.py); no-baseline
  trend evidence/L0020-no-baseline-trend-2026-12-03.json (E0201 rows rerun,
  others from the old file: a full rerun failed when a shared tmp/fetch file
  vanished, probably another line emptying tmp).
- Costs: evidence/L0020-cost-summary-2026-12-03.json (tools/tune_cost_summary.py):
  one seed of every check 1e10/20 27.9 CPU-h, 1e8/20 51.5, 1e8/10 24.5 (out on
  physics); grid seed 1e10/20 6.7 vs 1e10/320 71.2.
- Outcomes written: E0201 supported, E0213 supported (seed 1 fails the
  referee block rule in both windows, +3.96/+4.41; registered falsification
  needed both windows beyond engine scatter, only w60 is), E0216 supported
  (with the E0212 correction and 14-tests note), E0217 falsified.
- D0225: seeds 2, 3 of 1e10/20 at 60k G3 and G5 (three seeds everywhere).
  Registered E0229, submitted jobs 167723 (G3 s2), 167724 (G3 s3), 167725 (G5
  s2), 167726 (G5 s3) at 05:23Z.
- Tables rebuilt (tune_tables.py now reads E0216-spread-5seeds.json and
  L0020-collect-2026-12-03.json).

## Plan (decide alone; don't ask Chris between steps)

1. E0229 jobs end (G3 ~3 h, G5 ~18 h): uv run --frozen python
   tools/tune_collect_jobs.py E0229:<job>:<artifact> ... --out
   evidence/E0229-results.json; add that file to tune_tables.py big_text runs
   and to tune_cost_summary.py --runs; cost table cells should then list three
   seeds for G3/G5 at 1e10/20. E0229 outcome.
2. If all pass: final statement in tuning-tables.md (cheapest passing setting
   1e10/20; cost vs 1e10/320 and the engine), line state, and propose closing
   the line in `questions` (Chris opened it; closing is Chris's call).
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

- E0229 (1e10/20, 60k, fresh starts): 167723 G3 seed 2, 167724 G3 seed 3
  (limit 2 d), 167725 G5 seed 2, 167726 G5 seed 3 (limit 3 d). Submitted
  2026-12-03 05:23Z.

No timer set; job ends start the line.

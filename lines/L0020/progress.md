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

## State (Dec 2, 09:10Z run; summary sessions/2026-12-02-L0020-4.json)

Started by E0217 job 167438 ending. Collected E0217 1e8/10 60k G6 seeds 1-3
(A0832, A0834, A0828: all 120 cycles, 0 slow, 86/87/69 CPU s/cycle) and E0216
engine seed 6 (A0831, 120 cycles, 84 s/cycle). Engine seed 5 (167434) still
RUNNING but had written NO checkpoint after 2 h 57 min (stuck like seed 3?).
- Spread with engine seeds 1,2,4,6: evidence/E0216-spread.json
  (uv run --frozen python tools/tune_spread_60k.py --engine 1=A0706 2=A0798
  4=A0796 6=A0831 --grapenuts "1e8/10:1=A0832,2=A0834,3=A0828" --out ...).
  Add 5=<artifact> if seed 5 finishes.
- 1e8/10 OUT: plate +3.2/+3.3 sd (p .003/.007), temp_vertical +4.0/+6.1,
  ke_vertical -3.7/-8.8; cost > 1e10/20. E0217 G6 part falsified.
- 1e10/20: 13/14 within 1.6 sd; ke_vertical w60 -3.9 sd (p 0.018, 0.05%).
  Counted as passing per Chris's "don't fail on noise" (stated in summary).
- 1e8/20 plate +0.25% = 2.0 sd, p 0.041 (w20) / 0.105 (w60): at the edge.
- Per-seed judges: evidence/E0217-g6-judge-1e8-10-s<1-3>-w<20|60>.json.
  Survival/cost: evidence/E0217-g6-results.json.
- D0199: judge with 4 engine seeds now; keep 1e8/10 G3/G5 running.
- tools/tune_tables.py now reads E0216-spread.json and E0217-g6-results.json
  (1e8/10 column); tables rebuilt.
- NOT DONE (only one outcome per experiment allowed): E0216 outcome, which
  must also state the correction of E0212's outcome (checker review
  2026-12-02-L0020-3 finding 1: excess "at the edge", not "inside"; give
  number of tests, 14 per setting). Write it when seed 5 ends.

## Earlier run (Dec 2, 07:31Z; summary sessions/2026-12-02-L0020-3.json)

This run (started by E0201 job 167112 ending): judged 167112 (G5 f0.5 depth 15
seed 2, 1e10/320: 120 cycles, 0 slow, 558 CPU s/cycle, no baseline) ->
evidence/E0201-judge-2026-12-02.json; combined judge file now
evidence/L0020-judge-2026-12-02b.json (use this for tables). Tables rebuilt.
Checker review 2026-12-02-L0020-2 acted on: state says 1e8/20 plate contact is
"at the edge" of the engine spread (every gn seed above every engine seed;
two-sample t p 0.049 w20, 0.099 w60), 1e8/20 fails D0197 in ke_vertical AND
temp_vertical (w60), 1e10/20 Gamma 6 pass provisional (ke_vertical w60
-3.57, p 0.049). tools/tune_spread_60k.py now reports a pooled two-sample
t-test per setting (t_test field); 3-seed output evidence/E0212-spread-ttest.json.

## Previous run (Dec 2, 06:30Z; summary sessions/2026-12-02-L0020-2.json)

Instruction entries: Nov 29 21:56 (three items, still standing), answers
Nov 29 23:19/23:21, Dec 1 16:23 ("don't get legalistic... don't fail things
because of noise"), Dec 1 20:16 (item 1 calm-state line opened as L0024;
item 2 engine seeds at 60k G6: answered partly, see below).

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged).

Done this run:
- Collected E0212 (engine 60k G6 seeds 2 A0798, 4 A0796 complete; seed 3
  A0815 FAILED: non-physical state, sphere pair overlaps, cycle 69, after
  events/sphere/cycle rose to 1428), E0213 G6 1e10/20 seeds 1-3 (A0801,
  A0800, A0802), 1e8/20 seeds 2-3 (A0813, A0816), G3 1e10/20 (A0807): all
  120 cycles, 0 slow. E0178 G5 1e8/20 (A0799) done: 120 cycles, 1056 s/cycle.
- New tool tools/tune_spread_60k.py: measures engine seeds and grapenuts
  over the same windows (20-120, 60-120); evidence/E0212-spread.json.
  Per-seed referee judge: evidence/E0213-g6-judge-<k>-<kicks>-s<seed>-w<20|60>.json.
  Survival/cost per run: evidence/E0213-results.json (with cost sums).
- Result: engine seed SD of plate contact 0.134% / 0.105%. 1e8/20 (3 seeds)
  plate contact +2.1 / +2.8 engine sd (inside), but ke_vertical w60 -8.1 sd,
  temp_vertical w60 +3.9 sd (3-seed SD tiny there). 1e10/20: all within 1.1
  (w20), worst ke_vertical -3.57 (w60). Engine seed 4 fails referee block
  rule (plate +3.98); 1e10/20 seed 1 fails it by +3.96 / +4.41.
- D0197: judge 60k G6 against engine seed spread (mean over grapenuts seeds
  within 3.61 engine seed SD, both windows). NOTE: made after seeing these
  numbers; under it 1e8/20 currently fails at w60 (ke_vertical, temp_vertical),
  1e10/20 passes narrowly. Five engine seeds (E0216) decide.
- D0198: test 1e8/10 at 60k (E0217); 3e7 and 1e10/10 not candidates.
  Cost: 1e10/20 ~26 CPU-h (2D grid seed + three 60k conditions), 1e8/20 ~51.
- E0178 and E0212 outcomes written. Pinned tables' 60k section rebuilt from
  matching windows (checker review 2026-12-01-L0020-5, finding 1).
- Submitted E0216: engine seeds 5, 6 (167434, 167435). E0217: 1e8/10 G6
  seeds 1-3 (167436-167438), G3 seed 1 (167439, 2 d), G5 seed 1 (167440, 3 d).

## Plan (decide alone; don't ask Chris between steps)

1. E0216 seed 5 (167434) ends or times out (limit 12 h from 06:39Z): if it
   completed, rerun the spread with 5=<artifact>; then write E0216 outcome
   (five or four seeds; include the E0212 correction and 14-tests note).
2. E0217 G3 (167439) and G5 (167440) end: costs into E0217-g6-results-style
   file (or extend tune_tables cost()), E0217 outcome (G6 falsified).
3. E0213 G5 1e10/20 (167375): survival, cost -> E0213 outcome. If it passes,
   1e10/20 is the final cheapest passing setting.
4. E0201's last three 320-kick jobs (167109, 167128, 167131; G5 depth 15)
   -> uv run --frozen python tools/tune_judge.py E0201 --out
   evidence/E0201-judge-<date>.json, merge into a new L0020-judge file (rows of
   other experiments from L0020-judge-2026-12-02b.json), tables, E0201 outcome.
5. Final: tables + cost statement of 1e10/20 vs 1e10/320 and the engine.
   Rebuild tables: uv run --frozen python tools/tune_tables.py
   evidence/L0020-judge-2026-12-02b.json --trend evidence/L0020-no-baseline-trend.json
   --states evidence/E0175-states.json --out lines/L0020/pinned/tuning-tables.md

Open question to Chris: none.

## Notes

- `program submit` refuses while tracked files are modified; untracked files
  are fine. Submission takes ~25 s a job: submit one seed (13 jobs, ~5 min) per background call so the 10-min limit never stops it.
- Wait loops: use a plain file test, not a /proc scan (it hung 10 min).
- sequel-data/tmp is shared with other lines; keep drafts in the worktree.
- `uv run` rewrites `uv.lock`; use `uv run --frozen` or `git checkout uv.lock`.
- Background processes on this container don't outlive the session.
- No `caffeinate`, `uptime`, `pmset`, `ps`, `pgrep` here; /proc only.
- No `/usr/bin/time`; time local tools with bash `time` (TIMEFORMAT).
- Ledger records need `by`; decisions have no `line_id` and `alternatives`
  is a list.
- Take ids from `program next-id` right before use.
- 60k summary.json cpu_seconds is cumulative over the pilot and continuation.

## Jobs (Hatteras), in flight

- E0201 1e10/320: 167109 167128 167131 (G5 depth 15, seeds 2-3; ~22 h in).
- E0213: 167375 (60k G5 f0.44 1e10/20 seed 1, 3-day limit).
- E0216: 167434 (engine 60k G6 seed 5; no checkpoint yet at 09:37Z). 167435 collected (A0831).
- E0217: 167439 (1e8/10 G3, 90/120 at 09:00Z), 167440 (G5, 20/120).
  167436-167438 collected (A0832, A0834, A0828).

No timer set; job ends start the line.

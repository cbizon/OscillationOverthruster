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
- Answer 23:19: the "no net gain" energy rule is not applied literally; "If it
  passes bulk physics then we're good" (D0128: energy reported, not a gate).
- Answer 23:21: "the 3D case" = first the 3D survival case (Gamma 5, f* 0.44,
  N 2400, L 20), then the 3D 60,000-sphere bulk conditions (referee/README.md
  3a: N 60000, L 100, depth 5.42; Gamma 3 f* 0.44 and Gamma 6 f* 0.84 bulk,
  Gamma 5 f* 0.44 survival only). Cost pilots submitted Nov 30 15:07Z.

## State (Nov 30, 16:04Z run; summary sessions/2026-11-30-L0020-2.json)

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged).

Tools (sequel repo, tools/): `tune_judge.py E... --out` (bulk judge; records
path/size/SHA-256 of every input), `tune_tables.py JUDGE --trend TREND
--states STATES --out lines/L0020/pinned/tuning-tables.md` (run from repo
root), `tune_trend.py JUDGE --out` (bulk means at no-baseline conditions;
run with `cd tools` or a symlink so it imports tune_judge), `tune_states.py
E0175 --out` (state per run at the two-state condition), `tune_scaling.py`,
`tune_collect.py`, `tune_plot.py`, `tune_submit_grid.sh E K N "SEEDS"`.

Last judge: evidence/E0168-E0174-judge.json (E0160 E0161 E0173 E0168 E0174);
trend: evidence/L0020-no-baseline-trend.json; states:
evidence/E0175-states.json. Rerun judge (+E0183) and trend when jobs are in.

Results so far:
- Survival: all 149 finished tuning runs, eight settings: 120 cycles, no
  slow episode.
- Bulk at the three one-state baseline conditions: every run at 10 kicks or
  more passes (1e8/20 three seeds, worst 3.01 sd); 1e8/5 seed 1 FAILS at
  G3.5 f0.5 d5 (vertical T +4.5 sd). 3e7/20 seed 1 passes all four.
- Two-state condition G3.5 f0.3 d10 (term "Calm state"): E0175 done
  (outcome written): grapenuts calm 6/10, engine calm 2/4 (6 engine starts
  never finished cycle 1; 4 cancelled); with earlier starts 13/19 vs 2/6,
  Fisher p = 0.18; calm-state means agree within 2.2 grapenuts sd. D0142
  re-recorded as **proposed** (D0145), asked (question 1).
- **G3.5 f0.3 d15 (no baseline) depends on kicks.** At 1e8, all 5 runs at
  <=20 kicks: KE_h 2.94-2.96, thickness 13.3; 5 of 6 at >=40 kicks or
  stiffer: 1.93-1.96, 14.8-15.1 (1e8/80 seed 2: 2.40; 3e7/20: 2.67).
  E0183 tests it; asked Chris (question 2) whether disagreeing with stiff
  settings where no baseline exists is a fail. Default: name 40 kicks as
  cheapest that agrees if split holds. G5 f0.3 d15 scatters at every
  setting (KE_h 0.39-3.9).
- Cost, CPU-h per grid seed: 1e10/320 21.4 (11/13), 1e8/80 14.5, 1e8/40
  7.9, 1e8/20 5.0. Per cycle at baseline conditions: 1e8/20 0.14-2.45,
  1e8/40 0.16-4.1, engine 0.045-2.29.
- 60k 3D (1e8/20): G6 111 s/cycle (engine 16.7), G3 354 (engine FAILED
  cycle 1, seed 1), G5 ~540. E0177 outcome written; E0176 outcome waits for
  G5 pilot.

## Plan (decide alone; don't ask Chris between steps)

1. Collect E0183: d15 seeds 4-6 at 20 and 80 kicks (kicks vs seed), and
   40 kicks seeds 2, 3 whole grid. If kicks decide: 40 kicks = cheapest that
   agrees with the stiff settings (three seeds). If seed decides: continue
   the back-off (10 kicks / 3e7).
2. Submit what is registered but unsubmitted (below); priority follows 1.
3. 60k: continue E0176 G3 (166646) and G5 (166648) to 120 cycles under
   E0178 when they end (as 166756). Collect E0179; judge E0178 G6 against
   E0179's 1,020-cycle baseline.
4. Outcomes still due: E0168 (5 jobs running), E0174, E0176, E0178-E0180,
   E0183.
5. Final: tables per setting, cost statement, energy scaling; then Chris.

## Notes

- `program submit` refuses while the worktree has uncommitted changes; a
  batch submit in the background breaks if you edit tracked files.
  Submission took 20 s to 3 min per job this run.
- **sequel-data/tmp is shared: another line emptied it mid-run (16:40Z) and
  deleted all drafts.** Keep drafts in the worktree (uncommitted files block
  submit, so write them after submitting) or in your memory.
- `uv run` in the sequel worktree rewrites `uv.lock`; use `uv run --frozen`
  or `git checkout uv.lock` before commits.
- Background processes on this container don't outlive the session.
- No `caffeinate`, `uptime`, `pmset`, `ps`, `pgrep` here; /proc only.
- Take ids from `program next-id` right before use; E0181, E0182 went to
  other lines while this run was drafting.

## Jobs (Hatteras)

Running, from earlier runs:
- E0160 (1e10/320 seed 1): 166435 (G5 f0.3 d15), 166487 (G5 f0.5 d15).
- E0168 (1e8/20 seeds 2, 3): 166678, 166679, 166682, 166701, 166704.
- E0174 seed 1: 166714, 166741, 166744, 166745.
- E0176 (grapenuts 60k pilots): 166646 (G3, 10 cycles done), 166648 (G5).
- E0175 engine 166652, 166662, 166666, 166670: cancelled this run (stuck in
  cycle 1).

Submitted this run:
- E0178 (grapenuts 60k G6 to 120 cycles, resumed from A0487): 166756.
- E0179 (engine 60k): 166757 (G6 seed 1, resumed from A0465 to 1,020
  cycles), 166758, 166759 (G3 seeds 2, 3, fresh, 1,020 cycles).
- E0174 1e8/10 seed 2: 166760 (G3.5 f0.3 d5), 166761 (d10), 166762 (d15),
  166763 (f0.5 d5), 166764 (f0.5 d10).
- E0183 d15 test: 166765-166767 (1e8/20 seeds 4, 5, 6), 166768-166770
  (1e8/80 seeds 4, 5, 6).
- E0183 1e8/40 whole grid: seed 2 166771, 166773-166778, 166781, 166782,
  166785, 166787, 166789, 166790; seed 3 166791-166796, 166798-166804 (grid
  order G3.5 f0.3 d5,10,15; f0.5; G5 ...; 3D). Several short ones already
  ended (recorded).

Registered, NOT yet submitted:
- E0174 1e8/10 seed 2: G3.5 f0.5 d15, the six G5 conditions, 3D (8 jobs);
  seed 3 whole grid (13).
- E0174 3e7/20 seeds 2, 3 whole grid (26); lower priority if E0183 shows
  <=20 kicks unconverged at d15.
- E0180 3e7/10 seed 1 whole grid (13).
- E0178 G3 and G5 continuations (after 166646, 166648 end).

Timer: one set by the 15:01Z run (~21:40Z); job ends start the line anyway.

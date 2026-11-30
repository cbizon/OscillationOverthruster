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

## State (Nov 30, 17:10Z run; summary sessions/2026-11-30-L0020-3.json)

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged).

Tools (sequel repo, tools/): `tune_judge.py E... --out` (bulk judge),
`tune_tables.py JUDGE --trend TREND --states STATES --out
lines/L0020/pinned/tuning-tables.md` (repo root), `tune_trend.py JUDGE --out`
(run from tools/), `tune_states.py E0175 --out`, NEW `tune_scatter.py E0184
--out evidence/E0184-results.json` (multi-seed jobs, outputs run_s<seed>),
NEW `tune_submit_scatter.sh`, `tune_submit_grid.sh E K N "SEEDS"`.

Last judge: evidence/E0168-E0174-E0183-judge.json (E0160 E0161 E0173 E0168
E0174 E0183; 181 finished runs); trend: evidence/L0020-no-baseline-trend.json;
states: evidence/E0175-states.json; calm per run:
evidence/E0175-calm-state-per-run.json.

Results:
- Survival: all 181 runs, eight settings: 120 cycles, no slow episode.
- Bulk at one-state conditions: fails only at G3.5 f0.5 d5: 5 kicks s1
  (4.53), **40 kicks s2 (5.05)**. temp_vertical offset sd 2.41 over 15 runs,
  no order by kicks -> E0184 (chance rate; engine seeds 2-7 vs grapenuts
  5/20/80 kicks seeds 4-9). 20 kicks 9/9 (3 seeds), 10 kicks 6/6 (2 seeds).
- Two-state G3.5 f0.3 d10: unchanged (D0145 asked). Engine calm runs within
  2.84 grapenuts sd per run, <=2.1% low.
- d15 G3.5 f0.3: 20 kicks s4 cold (1.93), s5 s6 hot. <=20 kicks: 8/9 hot;
  >=40 or stiffer: 0/6 hot. E0183 not falsified on 20-kick side (1/3 cold);
  80-kick s4-6 running; 40-kick s2,s3 d15 running. Question 2 withdrawn (D0158).
- Cost per grid seed: 1e8/10 2.7, 3e7/20 3.7, 1e8/20 5.0, 40 7.9, 80 14.5,
  1e10/320 21.4.
- 60k: G6 111 s/cycle, G3 354, G5 695 (E0176 outcome written).
- Outcomes written: E0168 (supported), E0176 (supported). Due: E0174,
  E0178-E0180, E0183, E0184.

## Plan (decide alone; don't ask Chris between steps)

1. Collect E0184; write tools/tune_scatter.py output; if engine fails at a
   similar rate, ask Chris whether one seed beyond 3.62 is a fail (default:
   count a setting as passing if its fail rate is no higher than the
   engine's).
2. Collect E0183 80-kick and 40-kick d15 seeds; judge as registered.
3. Collect back-off seeds (E0174 1e8/10 s2,s3; 3e7/20 s2,s3; E0180 3e7/10 s1);
   submit the 4 unsubmitted E0180 jobs (G5 f0.5 d5,10,15 and 3D).
4. 60k: collect E0178 (G6 166756, G3 166816, G5 166817) and E0179; judge G6.
5. Final: tables per setting, cost statement; then Chris.

## Notes

- `program submit` refuses while the worktree has uncommitted changes; a
  batch submit in the background breaks if you edit tracked files.
  Submission took 20 s to 3 min per job (16:04Z run), 20 s then 10 min per job (17:10Z run).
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

Running (submitted earlier):
- E0160 (1e10/320 s1): 166435 (G5 f0.3 d15), 166487 (G5 f0.5 d15).
- E0178 G6 166756; E0179 166757, 166758, 166759.
- E0183: 80 kicks d15 s4-6 166768-166770; 40 kicks s2: 166774 (d15),
  166781, 166782, 166789, 166790; s3: 166793 (d15), 166799, 166800, 166802,
  166803, 166804.

Submitted Nov 30 17:24-17:58Z:
- E0184 scatter: 166812 (engine s2-7), 166813 (5 kicks), 166814 (20),
  166815 (80), seeds 4-9.
- E0178: 166816 (G3 from A0541), 166817 (G5 from A0580).
- Batch (log sequel-data/logs/L0020-batch-1730.log): E0174 1e8/10 s2
  remainder (8) and s3 grid (13); E0174 3e7/20 s2, s3 grids (26); E0180
  3e7/10 s1: 9 jobs (166865-166881; G3.5 all six, G5 f0.3 d5,10,15).
  Jobs 166818-166881.

Ended after this run's judging (records came in from main at its end, not yet judged): 166781, 166790 (E0183 40 kicks), 166825, 166838, 166844.

NOT submitted: E0180 3e7/10 s1 G5 f0.5 d5, d10, d15 and 3D (4 jobs).

Timer: one set by the 15:01Z run (~21:40Z); job ends start the line anyway.

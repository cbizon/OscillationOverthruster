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

## State (Dec 1, 09:31Z run; summary sessions/2026-12-01-L0020-2.json)

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged).

Tools (sequel repo, tools/; run judge-type tools from tools/ or repo root with
`uv run --frozen`):
- `tune_judge.py E... --out` (2D grid bulk judge; ~25 min for 270 jobs)
- `tune_trend.py JUDGE --out evidence/L0020-no-baseline-trend.json` (from tools/)
- `tune_tables.py JUDGE --trend TREND --states evidence/E0175-states.json --out
  lines/L0020/pinned/tuning-tables.md` (repo root). Its notes read
  evidence/E0184-offsets.json, E0183-results.json, E0178-E0179-g6-judge.json;
  the 60k paragraph text is hard-coded in `big_text()` (update it by hand).
- `tune_scatter.py E --out` (multi-seed jobs, outputs run_s<seed>); works for E0199(a).
- `tune_d15.py JUDGE --out evidence/E0183-results.json` (depth-15 states)
- `tune_judge_60k.py --run A.... --out` (60k Gamma 6 vs engine A0706)
- `tune_submit_grid.sh E K N "SEEDS"`, `tune_submit_scatter.sh E K N "SEEDS"`

Last judge: evidence/L0020-judge-2026-12-01.json (E0160 E0161 E0173 E0168
E0174 E0183 E0180; 253 completed runs, none slow).

Results:
- Survival: 253 of 253 completed runs, 9 settings: 120 cycles, no slow episode.
- Seed scatter (E0184, outcome inconclusive): engine fresh seeds 0/6 fail at
  G3.5 f0.5 d5; grapenuts 1e8 fails 1/6 at each of 5, 20, 80 kicks; pooled
  offset vs engine: temp_vertical +1.62, thickness +1.53 block sd (Welch t 3.6,
  4.3), same at all kicks. evidence/E0184-offsets.json.
- 60k G6 (E0178 A0663 vs E0179 A0706): all quantities within 1.7 except
  plate_contact +5.2 (+0.57%): FAIL. CPU/cycle grapenuts 139, engine 60.
- 60k G3: engine fails cycle 1 at seeds 1-3 (E0179 falsified) -> no baseline.
  Grapenuts G3 completed 120 cycles, 190 s/cycle.
- d15 G3.5 f0.3 (E0183 falsified): both states at 20 and 80 kicks.
  <=20 kicks & <=1e8: 13/14 hot; >=40 kicks or stiffer: 2 hot, 1 between, 8 cool.
- Back-off (E0174 outcome inconclusive): 1e8/10 9/9, 3e7/20 9/9 at one-state
  conditions, seeds 1-3; 1e8/5 2/3. 3e7/10 seed 1: 3/3 (9 of 13 runs in).
- Cost per grid seed (CPU h): 3e7/10 1.2 (9/13 conds), 1e8/10 2.7, 3e7/20 3.7,
  1e8/20 5.0, 40 7.9, 80 14.5, 1e9/80 16.2, 1e10/320 58.2.
- Outcomes written: E0168, E0176, E0174, E0179, E0183, E0184. Due: E0178
  (G5 still running), E0180 (4 jobs), E0199.

## Plan (decide alone; don't ask Chris between steps)

1. Collect E0199: (a) jobs 167023 (1e9/80) and 167025 (1e10/320), seeds 4-9
   at G3.5 f0.5 d5: `tools/tune_scatter.py E0199 --out evidence/E0199-results.json`
   (check --extra-judge default; compare to engine seeds as in
   E0184-offsets.json; falsified if pooled temp_vertical or thickness offset
   from engine stays > 1.2 at both). (b) job 167026, 60k G6 1e10/320, about a
   day: `tools/tune_judge_60k.py --run <artifact> --out evidence/E0199-60k-judge.json`.
2. If stiffness removes the offset: three seeds of the cheapest stiff setting
   that passes over the whole grid (E0199 follow-up registration), plus 60k.
   If not: report that no setting passes per run, with the trends.
3. Collect E0180 4 jobs (167027-167030) and write its outcome; E0178 G5
   (166817) outcome.
4. Final tables and cost statement; then Chris.

Open questions to Chris: D0145 (calm-state runs at depth 10), D0178 (bulk
check per run or as a rate against the engine). Proposed: hand the engine's
first-cycle failures (60k Gamma 3 seeds 1-3; depth-10 fresh starts) to L0019.

## Notes

- `program submit` refuses while tracked files are modified; untracked files
  are fine. Submission took ~20 s a job this run.
- sequel-data/tmp is shared with other lines; keep drafts in the worktree.
- `uv run` rewrites `uv.lock`; use `uv run --frozen` or `git checkout uv.lock`.
- Background processes on this container don't outlive the session.
- No `caffeinate`, `uptime`, `pmset`, `ps`, `pgrep` here; /proc only.
- Ledger records need `by`; decisions have no `line_id` and `alternatives`
  is a list.
- Take ids from `program next-id` right before use.
- 60k summary.json cpu_seconds is cumulative over the pilot and continuation.

## Jobs (Hatteras), in flight

- E0178: 166817 (60k G5 f0.44 1e8/20, from A0580), running since Nov 30 17:26Z.
- E0199: 167023 (1e9/80 s4-9), 167025 (1e10/320 s4-9), 167026 (60k G6 1e10/320).
- E0180: 167027, 167028, 167029 (3e7/10 G5 f0.5 d5, d10, d15), 167030 (3D G5 f0.44).

No timer set; job ends start the line.

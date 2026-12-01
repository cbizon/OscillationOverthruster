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

## State (Dec 1, 11:45Z run; summary sessions/2026-12-01-L0020-4.json)

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged).

Tools (sequel repo, tools/; run judge-type tools from tools/ or repo root with
`uv run --frozen`):
- `tune_judge.py E... --out` (2D grid bulk judge; ~4 min for 300 jobs)
- `tune_trend.py JUDGE --out evidence/L0020-no-baseline-trend.json` (from tools/)
- `tune_tables.py JUDGE --trend TREND --states evidence/E0175-states.json --out
  lines/L0020/pinned/tuning-tables.md` (repo root; ~1 min). Its
  notes read E0184-offsets.json, E0200-offsets.json, E0183-results.json and
  E0178-E0179-g6-judge-w20/-w60.json; the 60k paragraph text is in `big_text()`.
- `tune_scatter.py E --out`, `tune_offsets.py RESULTS... --out`,
  `tune_judge_60k.py --run A.... [--from-cycle 60 --cycles 60] [--code ...] --out`
  (60k Gamma 6 vs engine A0706; D0179: judge both windows),
  `tune_d15.py`, `tune_submit_grid.sh E K N "SEEDS"`, `tune_submit_scatter.sh`.
- The judge fetches into sequel-data/tmp/fetch/A*; delete those at the end.

Last judge: evidence/L0020-judge-2026-12-01c.json (E0160 E0161 E0173 E0168
E0174 E0183 E0180 E0201; 294 completed runs, all 120 cycles, none slow).
E0201 alone: evidence/E0201-judge.json.

Results:
- E0201 1e10/20 kicks: 30/39 finished, all 120 cycles, no slow; nine
  one-state bulk runs pass (worst 2.22); G3.5 f0.3 d10 seeds 1, 2 calm
  (76.3, 76.8; D0145), seed 3 passes 2.41. Cost so far 1.5 CPU-h per grid
  seed for 10 of 13 conditions. Running: G5 f0.3 d10 x3, G5 d15 x6.
- E0201 1e10/320 seeds 2-3: all 26 submitted 11:46-11:57Z (167100-167132);
  9 finished, all 120 cycles; 5 judged pass (worst 2.83 at G3.5 f0.5 d5).
- Stiffness fixes the offset at G3.5 f0.5 d5 (E0199 2D part, E0200) only
  as a pooled result: 1e8 pooled +1.53/+1.62, 1e10 pooled (20,80,320)
  +0.63/+0.64; single 1e10 settings scatter 0.0-1.2 in thickness; 10 kicks
  left out of the pool post hoc. Do not say "kicks don't matter" (review
  2026-12-01-L0020-3).
- 60k G6 1e8/20: plate_contact +5.2 (20-120), +4.9 (60-120): fail,
  provisional (one seed each code; horizontal KE/temperature still drift in
  60-120 at ~3 SE).
- Outcomes written: E0180, E0200. Due: E0201, E0199 (wait for 167026), E0178.

## Plan (decide alone; don't ask Chris between steps)

1. Collect E0201 as jobs end (deepest 320-kick ones up to ~22 h):
   `program jobs`, merge main, `tools/tune_judge.py` (full list above, E0201
   included) then tables. When all 65 are in, write E0201's outcome.
2. Collect E0199 (b) 167026 (60k G6 1e10/320, ~30 of 120 cycles at 11:45Z):
   `tune_judge_60k.py --run <A> --code "grapenuts tune 8ae75b5, stiffness 1e10, 320 kicks"`
   at both windows. Then E0199's outcome.
3. If 1e10/20 passes all for 3 seeds: cheapest passing setting found; final
   tables and cost statement (vs 1e10/320 and engine), go to Chris.
   Possibly a 1e9/20 six-seed test as a further back-off (proposed).
   If a seed fails: report beside the engine's fail rate (D0178 default).
4. E0178 G5 (166817, 64 of 120 cycles at 11:45Z) outcome.
5. Before writing the summary: `program jobs` last, judge everything ended,
   list every job of open experiments with its state (checker asks this).

Open questions to Chris: D0145 (calm-state runs at depth 10), D0178 (bulk
check per run or as a rate). Proposed: hand the engine's first-cycle
failures to L0019.

## Notes

- `program submit` refuses while tracked files are modified; untracked files
  are fine. Submission takes ~25 s a job: submit one seed (13 jobs, ~5 min) per background call so the 10-min limit never stops it.
- Wait loops: use a plain file test, not a /proc scan (it hung 10 min).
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
- E0199: 167026 (60k G6 1e10/320), running since Dec 1 09:4xZ.
- E0201 1e10/20: running 167059 167060 167063 167076 167077 167080 167089
  167090 167093 (G5 depth 10 f0.3 and depth 15).
- E0201 1e10/320 seeds 2-3: 167100 to 167132 (26 jobs; `program jobs`).

No timer set; job ends start the line.

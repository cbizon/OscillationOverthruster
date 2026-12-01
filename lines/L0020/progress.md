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

## State (Dec 1, 10:40Z run; summary sessions/2026-12-01-L0020-3.json)

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged).

Tools (sequel repo, tools/; run judge-type tools from tools/ or repo root with
`uv run --frozen`):
- `tune_judge.py E... --out` (2D grid bulk judge; ~10 min for 280 jobs)
- `tune_trend.py JUDGE --out evidence/L0020-no-baseline-trend.json` (from tools/)
- `tune_tables.py JUDGE --trend TREND --states evidence/E0175-states.json --out
  lines/L0020/pinned/tuning-tables.md` (repo root; slow, several minutes). Its
  notes read E0184-offsets.json, E0200-offsets.json, E0183-results.json and
  E0178-E0179-g6-judge-w20/-w60.json; the 60k paragraph text is in `big_text()`.
- `tune_scatter.py E --out` (multi-seed jobs, outputs run_s<seed>); rows labelled
  by experiment now.
- `tune_offsets.py RESULTS... --out` (offsets per setting and pooled vs the
  engine's fresh seeds in E0184-results.json; plain python3).
- `tune_judge_60k.py --run A.... [--from-cycle 60 --cycles 60] [--code ...] --out`
  (60k Gamma 6 vs engine A0706; reports drift; D0179: judge both windows).
- `tune_d15.py`, `tune_submit_grid.sh E K N "SEEDS"`, `tune_submit_scatter.sh E K N "SEEDS"`

Last judge: evidence/L0020-judge-2026-12-01b.json (E0160 E0161 E0173 E0168
E0174 E0183 E0180; 257 completed runs, all 120 cycles, none slow).

Results:
- Stiffness fixes the offset at G3.5 f0.5 d5 (E0199 2D part, E0200), six fresh
  seeds per setting vs engine 0/6 fails; offsets thickness / temp_vertical:
  1e8 pooled (5,20,80) +1.53/+1.62, 3/18 fail; 1e9/80 +0.81/+0.78, 1/6;
  1e10/10 +1.66/+1.57, 2/6; 1e10/20 +0.67/+1.09, 0/6; 1e10/80 +1.19/+0.57, 1/6;
  1e10/320 +0.04/+0.27, 1/6; 1e10 pooled (20,80,320) +0.63 (t 2.0)/+0.64 (t 1.5),
  2/18. evidence/E0200-offsets.json.
- E0180 (3e7/10 seed 1) falsified: 13/13 survive, 3/3 bulk, 2.2 CPU-h/grid seed.
- 60k G6 1e8/20: plate_contact +5.2 (cycles 20-120), +4.9 (60-120): fail holds.
  Both runs drift in zcm/thickness over 20-120; no plate-contact drift over 60-120.
- Outcomes written: E0180, E0200 (this run). Due: E0199 (wait for 60k 167026),
  E0201, E0178.

## Plan (decide alone; don't ask Chris between steps)

1. Submit E0201 1e10/320 seeds 2-3 (see Jobs). Collect E0201 (1e10/20 seeds 1-3, then 320):
   `tools/tune_judge.py` with E0201 added to the list, then tables. Note:
   1e10/320 seeds 2-3 already existed at two conditions (E0173), so a few
   duplicate runs; use both. Longest job ~22 h at 320 kicks.
2. Collect E0199 (b) 167026 (60k G6 1e10/320): judge with
   `tune_judge_60k.py --run <A> --code "grapenuts tune 8ae75b5, stiffness 1e10, 320 kicks"`
   at both windows (20/100 and 60/60). Then write E0199's outcome: part (a)
   not falsified (numbers above), part (b) from this.
3. If 1e10/20 passes all for 3 seeds: it is the cheapest passing setting found;
   write final tables and cost statement (vs 1e10/320 and engine), go to Chris.
   Possibly a 1e9/20 six-seed test as a further back-off (proposed).
   If a seed fails: report it beside the engine's fail rate (D0178 default).
4. E0178 G5 (166817) outcome.

Open questions to Chris: D0145 (calm-state runs at depth 10), D0178 (bulk
check per run or as a rate; restated with 1e10 numbers). Proposed: hand the
engine's first-cycle failures to L0019.

## Notes

- `program submit` refuses while tracked files are modified; untracked files
  are fine. Submission takes ~25 s a job: draft records in tmp while it runs.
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
- E0201: 39 jobs, 1e10/20 seeds 1-3 (167052 to 167094; `program jobs`). Some
  shallow ones ended within minutes and are already recorded.
- NOT YET SUBMITTED: E0201 1e10/320 seeds 2 and 3 (26 jobs). Submit first thing
  next run: `tools/tune_submit_grid.sh E0201 1e10 320 "2 3"` (~11 min; run it
  in the background with timeout 1200000, the default 10-min limit killed it).

No timer set; job ends start the line.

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

## State (Dec 2, 01:21Z run; summary sessions/2026-12-01-L0020-5.json)

Instruction entries: Nov 29 21:56 (three items, still standing), answers
Nov 29 23:19/23:21, Dec 1 16:23 ("don't get legalistic... don't fail things
because of noise"), **Dec 1 20:16** (new Asked: 1 open the calm-state line;
2 engine seeds at 60k G6 to measure the engine's spread; calm-state runs do
not count as bulk fails (settles D0145); the engine's first-cycle stops stay
here and are reported as 'no baseline'; don't call the 60k 1e8 excess
pass/fail until engine seeds are in).

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged).

Done this run:
- Opened L0024 "The calm state at depth 10" (proposed, parent L0020). This
  line does not make the movies.
- E0212 registered and submitted: engine seeds 2, 3, 4 at 60k G6 f0.84,
  120 cycles (hatteras 167366, 167367, 167368). ~2 CPU-h each.
- E0213 registered and submitted: grapenuts 60k, 1e10/20 G6 seeds 1-3
  (167369-167371), 1e8/20 G6 seeds 2-3 (167372, 167373), 1e10/20 G3 f0.44
  seed 1 (167374), 1e10/20 G5 f0.44 seed 1 (167375, 3-day limit).
- E0199 outcome written: 60k G6 1e10/320 passes in both windows (plate contact
  +2.39 / +1.34; 254 CPU-s/cycle vs engine 60).
- D0193: the 60k conditions count in the cheapest-setting search; 1e10/20
  costs 6.7 CPU-h per 2D grid seed (all 13 conditions; the 1.5 earlier was 10
  conditions), more than 1e8/20 (5.1), 1e8/10 (2.7), 3e7/10 (2.3), 1e8/5
  (1.4). So 1e10/20 is cheapest only if the 1e8 settings fail at 60k.
- tools/tune_tables.py prose fixed (review 2026-12-01-L0020-4): pooled
  offset wording, 60k paragraph (both settings, horizontal drift, no pass/fail
  for 1e8 yet), calm runs 'calm state (not counted)', cost = mean over seeds.
- Judge: evidence/L0020-judge-2026-12-02.json. E0201 1e10/20 complete: 39/39
  runs, 120 cycles, no slow; one-state bulk 9/9 pass (worst 2.22); depth-10
  two-state: seeds 1, 2 calm, seed 3 baseline state (2.41). 1e10/320 seeds
  2-3: 22 of 26 in, all 120 cycles; one-state 6/6 pass (worst 2.83); depth 10
  both calm.

## Plan (decide alone; don't ask Chris between steps)

1. When E0212 ends: measure engine seeds 2-4 (bulk.py measure, windows 20-120
   and 60-120) plus seed 1's same windows from A0706; seed-to-seed SD of
   plate contact; place grapenuts 1e8/20 (seeds 1-3) and 1e10/20 (1-3) and
   1e10/320 against it. Write a small tool (tools/tune_spread_60k.py). Then
   E0212 outcome; answer Chris's item 2.
2. When E0213 G6 ends: tune_judge_60k.py per seed both windows. If engine
   spread shows the 1e8 excess is within noise -> test 1e8/10 at 60k (three
   seeds, G6) as the cheaper candidate (D0193). Otherwise 1e10/20 is the
   cheapest passing setting once G3/G5 60k survive.
3. Collect E0201's last four 320-kick jobs (167109, 167112, 167128, 167131;
   G5 depth 15) -> rejudge, tables, E0201 outcome.
4. E0178 G5 60k 1e8/20 (166817, ~114/120 cycles at 01:30Z) -> outcome.
5. Final: tables for 1e10/320 and the cheapest, cost statement vs 1e10/320
   and the engine; go to Chris.

Open question to Chris: none new. D0145 settled by Chris Dec 1 20:16 (calm
runs not counted). D0178 answered Dec 1 16:23 (report, don't fail on noise).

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

- E0178: 166817 (60k G5 f0.44 1e8/20), running since Nov 30 17:26Z, ~114/120.
- E0201 1e10/320: 167109 167112 167128 167131 (G5 depth 15, seeds 2-3).
- E0212: 167366 167367 167368 (engine 60k G6 seeds 2-4), from Dec 2 01:24Z.
- E0213: 167369-167375 (grapenuts 60k), from Dec 2 01:33Z.

No timer set; job ends start the line.

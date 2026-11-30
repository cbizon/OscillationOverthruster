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
  N 2400, L 20), then the 3D 60,000-sphere bulk conditions. **Not started:**
  do the 60k after a 2D/3D-2400 passing setting exists (check
  referee/README.md for the 60k conditions; cost first with a short pilot).

## State (Nov 30, 04:34Z run; summary sessions/2026-11-29-L0020-2.json)

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged). Local worktree
`sequel-data/worktrees/grapenuts-ce` on branch tune. Grid summaries already
carry the per-contact diagnostic (`soft.contacts_gained` etc.).

Tools (this branch): `tools/tune_judge.py E... --out` (bulk judge of all
ended jobs, baseline map inside), `tools/tune_tables.py JUDGE... --out
lines/L0020/pinned/tuning-tables.md` (the per-setting tables, pinned),
`tools/tune_scaling.py` (energy/cost power-law fits, extrapolation to 1e-8),
`tools/tune_collect.py`, `tools/tune_plot.py` (pinned SVG),
`tools/tune_submit_grid.sh E K N "SEEDS" MAXH`.

Results (seed 1 unless said):
- Energy: 1e-8 out of reach. Deep layers (E0158, depth 15, 80 and 320
  kicks) extrapolate to 1e5..2.6e6 kicks, ~200..750,000 CPU-h per run
  (`evidence/E0158-results.json`; 1280-kick jobs still running). Shallow
  Gamma 5 f* 0.3 at k 1e10: no fall with the step (worst cycle 1.8e-7,
  5.6e-7, 1.9e-7 at 320/1280/2560; E0159 done, falsified).
- **Bulk surprise:** Gamma 3.5 f* 0.3 depth 10 FAILS at k 1e10 n320 and at
  k 1e9 n80 (horizontal KE 1.26 vs baseline 1.71, -78 block sd; all 7
  quantities fail), PASSES at k 1e8 n80 (worst 1.1 sd). KE series: the
  stiff runs settle at ~1.25, engine and k1e8 at ~1.75. Unknown whether this
  is the setting or a seed-chosen pattern state (baseline is one engine
  seed, A0302). E0172 tests it (seeds 2, 3 at both stiff settings).
- Otherwise every finished run survives 120 cycles with no slow episode
  (22 runs across three settings) and passes bulk where a baseline exists.
- Candidate passing setting: **k 1e8, n 80** (k 1e7 failed bulk at Gamma
  3.5 f* 0.5 d10 in E0100, so 1e8 is the stiffness floor).
- Cost at G3.5 d5: grapenuts 0.15-0.30 CPU-s/cycle vs engine 0.045-0.059;
  d10: 3.4-13.4 vs 0.32 (f0.5) and 2.29 (f0.3).
- Baselines: engine A0142, A0143, A0146, A0302 only. L0019's C-code runs at
  Gamma 3.5 d15 (both f*) and Gamma 5 f* 0.5 d5 all crashed (findroot
  assertion) in three seeds each (A0360-A0362): no baseline there.
  Gamma 5 f* 0.3 d5 also has none yet.

## Plan (decide alone; don't ask Chris between steps)

1. Collect E0160/E0161 seed 1 (Gamma 5 d10/d15 and 3D, all three settings);
   rerun `tools/tune_judge.py E0160 E0161 E0172 E0168 --out
   evidence/E0160-E0161-judge.json` (rename fine) and `tools/tune_tables.py`.
2. E0172: if seeds 2, 3 of the stiff settings also fail at G3.5 f0.3 d10,
   stiff settings fail bulk -> the passing setting is k 1e8 n80 (if its
   seeds 2, 3 pass). If they pass, it is a pattern-state lottery: ask L0019
   / propose more engine seeds at that condition.
3. E0161 seeds 2, 3 at k 1e8 n80 full grid (submitted this run) -> the
   "setting that passes".
4. E0168 back-off at k 1e8: n 40 and n 20, seed 1, full grid. Cheapest
   passing = lowest n that passes; then its seeds 2, 3 (under E0168).
5. Then the 3D 60k bulk conditions (Chris's 23:21 answer), pilot first.
6. Final: tables per setting (pinned), cost statement (cheapest vs stiffest
   vs baseline), energy scaling.

## Notes

- `uv run` in the sequel worktree rewrites `uv.lock`; `git checkout uv.lock`
  before commits.
- Background processes on this container don't outlive the session
  (E0159's last run was killed at cycle 25; resumed and finished this run).
  Run anything long on Hatteras.
- No `caffeinate`, `uptime`, `pmset`, `ps`, `pgrep` here; /proc only.
- `program submit` takes ~15 s per job; a 52-job batch outlasts a 10-minute
  tool call, so check the submit logs for the count.

## Jobs (Hatteras)

- E0158 (deep scaling, 15 cycles): running 166394, 166395, 166397, 166398,
  166400, 166401, 166404, 166407, 166410 (the 320- and 1280-kick ones).
- E0160 (k 1e10 n320, seed 1): running 166413 (G3.5 f0.3 d15), 166416 (G3.5
  f0.5 d15), 166431 (G5 f0.3 d10), 166435 (G5 f0.3 d15), 166455 (G5 f0.5
  d10), 166457 (3D), 166487 (G5 f0.5 d15, resubmitted this run: 166441 had
  failed at start-up and was never resubmitted).
- E0161 seed 1: k 1e9 n80 running 166432, 166433, 166436, 166437, 166438
  (G5 d10/d15, 3D); k 1e8 n80 running 166460 (G3.5 f0.3 d15), 166465,
  166466, 166468, 166469, 166470 (G5 d10/d15, 3D). 166459 was cancelled (a
  duplicate); ignore its partial output.
- E0161 seeds 2, 3 at k 1e8 n80, full grid (cap 60): 26 jobs in grid order
  (G3.5 f0.3 d5,10,15; f0.5 ...; G5 ...; 3D), seed 2 then seed 3: 166492,
  166493, 166494, 166495, 166496, 166497, 166499, 166500, 166502, 166504,
  166505, 166506, 166507 | 166508, 166510, 166512 ... 166522.
- E0172 (seed check, G3.5 f0.3 d10): 166488, 166489 (k1e10 n320 seeds 2, 3),
  166490, 166491 (k1e9 n80 seeds 2, 3).
- E0168 (k 1e8, seed 1, full grid): n40 = 13 jobs 166523 to 166536 in grid
  order (--max-cpu-hours 60); n20 = 13 jobs 166537 to 166549, without a cap
  (1e9), submitted at the end of the run (check `program jobs` that all 13 exist).
- **CPU caps (BRIEF.md, Nov 30):** new Hatteras jobs get no cap
  (`tools/tune_submit_grid.sh` now passes --max-cpu-hours 1e9; grapenuts'
  own default is 40). Older jobs carry 12 or 60: if one stops on its cap
  (outcome cpu_budget), continue it from its checkpoint (--resume, --input
  the artifact) without a cap; don't restart.
- **B0011 (resolved Nov 30):** this experiment was first registered as E0166, the
  number L0009 also registered; it is E0172 now. Its four jobs' folders on
  Hatteras keep E0166 in their paths.
- Timer: `program wake` set for 09:02Z Nov 30.

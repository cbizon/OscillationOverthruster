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

## State (Nov 30, 15:01Z run; summary sessions/2026-11-30-L0020.json)

Code: clone `~/Projects/experiments/sequel-data/grapenuts`, branch **tune**
(8ae75b5; engine 486d8eb unchanged). Grid summaries carry the per-contact
diagnostic (`soft.contacts_gained` etc.).

Tools (this branch): `tools/tune_judge.py E... --out` (bulk judge of all
ended jobs, baseline map inside; reads mirror/<E>/<job>, and E0173's mirror is
under mirror/E0173), `tools/tune_tables.py JUDGE... --out
lines/L0020/pinned/tuning-tables.md` (overview + per-setting tables; marks
the two-state condition), `tools/tune_scaling.py`, `tools/tune_collect.py`,
`tools/tune_plot.py` (pinned SVG), `tools/tune_submit_grid.sh E K N "SEEDS"`.

Results so far (evidence/E0160-E0161-judge.json, pinned tables):
- Survival: every finished run completes 120 cycles with no slow episode
  (93 runs over five settings: 1e10/320, 1e9/80, 1e8/80 x3 seeds, 1e8/40,
  1e8/20). Only 1e10/320 at Gamma 5 depth 15 (both f*) still running.
- Bulk at the three one-state baseline conditions (G3.5 f0.3 d5, f0.5 d5,
  f0.5 d10): every setting, every seed passes (worst 3.03 sd).
- **Two-state condition G3.5 f0.3 d10** (D0142, term T0066 "Calm state"):
  9 of 11 grapenuts runs (all five settings) settle at horizontal KE
  1.26-1.28 (calm state), 2 at 1.69/1.72 (baseline state, pass). Seed, not
  setting (E0173 falsified). Sequel's unmodified engine holds 1.28 for 300
  cycles once in the calm state (L0019 E0171). Engine fresh starts known:
  seeds 2, 3 both baseline state. E0175 measures the share of each state
  in 10 more fresh starts of each code.
- Energy (D0128, reported only): net -1.2e-3..+8.8e-6 at 1e8/20, falling
  with kicks; 1e-8 out of reach (E0158).
- Cost, CPU s/cycle seed 1, 1e8/20 vs engine: G3.5 f0.3 d5 0.19 vs 0.059;
  f0.5 d5 0.14 vs 0.045; f0.5 d10 1.55 vs 0.32; f0.3 d10 2.45 vs 2.29. vs
  1e10/320: 1.2x (d5) to 17x (G5 f0.3 d10, 16.4 vs 279) cheaper. Whole grid,
  one seed: 1e8/20 5.0 CPU-h, 1e8/80 14.5, 1e10/320 >21.4.
- Cheapest candidate so far: **stiffness 1e8, 20 kicks** (seed 1). k 1e7
  with 20 kicks failed bulk at G3.5 f0.5 d10 (E0100, seed 1).

## Plan (decide alone; don't ask Chris between steps)

1. Collect E0168 seeds 2, 3 at 1e8/20 (26 jobs): if they pass -> 1e8/20 is
   a three-seed passing setting (and 1e8/80 already is, apart from the
   two-state condition).
2. Collect E0174 (seed 1, full grid at 1e8/10, 1e8/5, 3e7/20): lowest that
   passes is the new cheapest candidate -> its seeds 2, 3 under E0174. If all
   three pass, back off further (e.g. 1e8/2.5? 1e7/40?) under a new id.
3. E0175: count calm vs baseline state, grapenuts 1e8/20 vs engine, seeds
   4-13; Fisher test per registration. Decides how the two-state condition
   enters the verdict (D0142).
4. 60k: collect E0176 (grapenuts 10 cycles) and E0177 (engine 10 cycles)
   pilots; if affordable, continue grapenuts to 120 cycles (--resume, --input
   artifact) and run engine 1,020-cycle baselines at G3 f0.44 and G6 f0.84,
   under new registrations.
5. Final: tables per setting (pinned), cost statement (cheapest vs stiffest
   vs baseline), energy scaling. Then come back to Chris.

## Notes

- `program submit` refuses while the worktree has uncommitted changes; a
  batch submit in the background breaks if you edit tracked files. Draft in
  sequel-data/tmp and commit before submitting.
- `uv run` in the sequel worktree rewrites `uv.lock`; `git checkout uv.lock`
  before commits.
- Background processes on this container don't outlive the session; run
  anything long on Hatteras.
- No `caffeinate`, `uptime`, `pmset`, `ps`, `pgrep` here; /proc only.
- `program submit` takes ~15 s per job.
- The service's renumbering commit (5c13e4c) emptied this file once;
  restored from 1a4bfef in the Nov 30 15:01Z run.

## Jobs (Hatteras)

- E0160 (1e10/320, seed 1): running 166435 (G5 f0.3 d15), 166487 (G5 f0.5
  d15).
- E0168 seeds 2, 3 at 1e8/20, full grid in grid order (G3.5 f0.3 d5,10,15;
  f0.5 ...; G5 ...; 3D), seed 2 then seed 3: 166671 to 166705 (26 jobs; the gaps are other lines' jobs).
- E0174 seed 1, full grid each, in order 1e8/10, 1e8/5, 3e7/20: 166706 to
  166745 (39 jobs; 166722 is another line's).
- E0175: seeds 4-13 at G3.5 f0.3 d10, alternating grapenuts 1e8/20 (first of each pair) and engine: 166651 (gn s4), 166652 (engine s4), ... 166670
  (engine s13).
- E0176 (grapenuts 60k, 10 cycles): 166646 (G3 f0.44), 166647 (G6 f0.84),
  166648 (G5 f0.44).
- E0177 (engine 60k, 10 cycles): 166649 (G3 f0.44), 166650 (G6 f0.84).
- Timer: `program wake` set Nov 30 ~15:40Z for +6 h (fallback; job ends start the line anyway).

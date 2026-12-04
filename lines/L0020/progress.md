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

## State (Dec 4, 07:55Z service run; summary sessions/2026-12-04-L0020-2.json)

The tuning asked for is DONE. Started by E0229 job 167725 (G5 seed 2, A0955)
ending: COMPLETED, 120 cycles, 0 slow, 789 CPU-s/cycle, 26.41 CPU-h.
E0229 outcome written: supported (survival); cost clause (within 1.5x seed 1)
missed narrowly by G5 seed 2 (1.51x). cost_actual 55.881 CPU-h.
- evidence/E0229-results.json now has all four jobs.
- evidence/L0020-cost-summary-2026-12-04-run2.json: one seed of every check
  33.3 CPU-h at 1e10/20; G5 524/789/756, mean 690.
- New tool tools/tune_soft_energy_60k.py -> evidence/L0020-soft-energy-60k-2026-12-04.json:
  share of spring contacts ending with net gain, gain vs net loss, per 60k run
  (checker 2026-12-04-L0020 finding 1). Use "no energy-gaining collisions",
  never "no energy-gaining contacts".
- tune_tables.py: new --cost and --soft args; page opens with a "Result"
  section (cheapest passing setting, cost, spring-contact energy table);
  engine spread now "0.18 to 0.24, a difference of about a quarter".
- Two questions put to Chris (summary 2026-12-04-L0020-2): close the line?
  accept the seed-spread rule (D0197) at 60k G6? Defaults: leave open, run
  nothing; report pass by seed-spread rule with the block-rule fail beside it.

## Plan

1. Wait for Chris. Nothing to run.
2. If Chris rejects the seed-spread rule at G6: register the next stiffer or
   finer setting (e.g. 1e10/40) at 60k G6, three seeds, on Hatteras.
3. Rebuild tables: uv run --frozen python tools/tune_tables.py
   evidence/L0020-judge-2026-12-03.json --trend
   evidence/L0020-no-baseline-trend-2026-12-03.json --states
   evidence/E0175-states.json --cost evidence/L0020-cost-summary-2026-12-04-run2.json
   --soft evidence/L0020-soft-energy-60k-2026-12-04.json
   --out lines/L0020/pinned/tuning-tables.md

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

None. No timer set.

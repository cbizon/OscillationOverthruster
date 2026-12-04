# L0020 Grapenuts evaluation: progress

Question (Chris, Nov 19 debrief): "Evaluation of the code in
~/Projects/experiments/grapenuts which is another solution to this problem.
Evaluation means both having the checker look at it, but also building a
phase diagram, comparing energies to baseline, etc."

**Instruction: `lines/L0020/instruction.md` (Nov 29 items, Dec 1 items, all answered; line closed Dec 4).** Tune only the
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

## State (Dec 4, 21:57Z run, Chris pressed Start; summary sessions/2026-12-04-L0020-3.json)

**LINE CLOSED** by Chris (Dec 4 16:05 answer: "yes, close it"). Answer:
stiffness 1e10 with 20 kicks per contact time is the cheapest setting that
passes every check, three seeds at every condition; one seed of every check
33.3 CPU-h. Chris also accepted the seed-spread rule (D0197) at 60k Gamma 6
(Dec 4 16:04).
- This run: checker finding (review 2026-12-04-L0020-2) answered.
  tools/tune_soft_energy_60k.py now records friction_kick_gain(_over_loss)
  and tangential-gain fields (evidence file regenerated in place, only
  fields added); tables' energy paragraph says gain is over a contact's whole
  life and friction kicks adding energy sum to 4.0-4.3% of net loss; Gamma 6
  section says Chris accepted the rule. Line note + update status closed.

## Plan

Nothing. Reopen only if Chris asks for more checks or another setting.
Rebuild tables: uv run --frozen python tools/tune_tables.py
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

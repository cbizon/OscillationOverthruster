# L0023 Option four, rolling contacts — progress

## Current state (written by the L0009 run of Dec 1 20:53Z, which opened this line)

The line is PROPOSED. It runs only once Chris makes it active. Nothing of the method is built and no
experiment is registered in this line.

- Instruction: lines/L0023/instruction.md (Chris's text of Dec 1 15:47, copied word for word from
  lines/L0009/instruction.md). Its "Asked" items 1 to 4 are this line's first work.
- Pinned: lines/L0023/pinned/current-algorithm.md. Rules in order, the general equation of a rolling
  ball (lower ball's acceleration and spin included), parameters, and five cases the rules do not
  settle, each with a proposed choice. Three were asked of Chris in sessions/2026-12-01-L0009-2.json
  (rolling speed after a slow touch; two contacts that do not prop; two stuck balls side by side).
  Look for Chris's answers before building; defaults are the proposals.
- Branch: method/roll (commit 00df6d6), worktree ~/Projects/experiments/sequel-data/worktrees/roll,
  made from main. Holds only the stuck-ball code: capture, closed-form ride, release, searches against
  a stuck ball, zero-gap booking, round-off overlap check (evidence/E0205-results.json lists what was
  copied and left; decisions D0184, D0185). A touch on a stuck ball frees it and collides ordinarily:
  that is the place the new rules 1 to 3 go (granular/edmd.py, run_events, the EV_PP branch).
- Tests there: 35 stuck-ball tests, 74 frozen tests pass. Run them with this repository's Python and
  PYTHONPATH=.:tests from the worktree (the worktree's own `uv run` fails); see lines/L0009/progress.md.
- With the rest speed at zero the branch equals main only up to round-off (zero-gap plate booking), so
  "the unmodified engine" in the instruction's cost and first-difference comparisons means main.

## What's next

1. Small cases first (Asked 1): one ball rolling on a stuck ball, angle against time and lift-off
   against a separate integration, energy books; then the three three-ball cases.
2. Then the three 2D test layers on this computer with a CPU cap (Asked 2), counts for Asked 3, and
   where the known error shows (Asked 4). No Hatteras runs before Chris has seen the small cases.

## Jobs in flight

- None.

# L0023 Option four, rolling contacts — progress

## Current state (after the Dec 1 22:16Z run, the first since Chris made the line active)

- Instruction: `lines/L0023/instruction.md`, one entry (Chris, Dec 1 15:47). No answers yet to
  the five cases put to Chris in `sessions/2026-12-01-L0009-2.json`; the proposals are used.
- Asked 1 (small cases): done, E0208, `evidence/E0208-results.json`, artifact A0788
  (`sequel-data/runs/E0208/case1.json`, `case3.json`). Stored path within round-off of a
  30-digit mpmath integration, books close to round-off, three-ball cases behave per the rules.
  These cases are built by hand around the stored path, not found by the engine's search.
- Asked 2 to 4: not started. They need the method in the event engine.
- Pinned `lines/L0023/pinned/current-algorithm.md`: up to date (how the path is stored, nine
  unsettled cases with the choices used). Decisions D0188 to D0191.

## Code (branch method/roll, worktree ~/Projects/experiments/sequel-data/worktrees/roll)

- `granular/roll.py` (Python): `RollPath` (Taylor order 24, stored pieces, lift-off by bisection,
  `end_reason` liftoff / horizon / lower_path_end), `plate_forcing`, `rolling_forcing` (lower ball
  rolling: its acceleration and spin series from its own polynomial), `slow_touch` (choice 1).
- `granular/roll_kernel.py` (numba): row layout R_T0, R_H, R_U, R_G, R_AX, R_WB; `build_plate_path`
  for a lower ball following the plate. Identical to roll.py (tests/test_roll.py, 3 pass).
- `tools/roll_small_case1.py`, `tools/roll_small_case3.py`: the E0208 cases. Run with
  `uv run --project /Users/bizon/Projects/experiments/sequel.L0023 --with mpmath python tools/...`
  from the worktree.
- Tests: `PYTHONPATH=.:tests NUMBA_CACHE_DIR=<sequel-data>/tmp/L0023/nc <line worktree>/.venv/bin/python
  -m pytest -q -p no:cacheprovider tests/test_roll.py` (run `uv sync` in the line worktree first).

## What's next: the engine form (plan)

1. Modes MODE_ROLL and MODE_FROZEN next to MODE_RIDER in `granular/edmd.py`; per-ball row block of
   stored steps (e.g. 64 rows × NROW), support index, list of balls resting on each ball.
2. Position-at-time for any mode, and a conservative-advancement search of a rolling ball against
   free, stuck, rolling and frozen balls, plate, walls and cell faces (like `first_contact_rider_*`).
3. EV_PP: judge every touch by approach speed (rule 1); slow → roll / freeze (case 1, 6, 7);
   fast → `collide_pp`, then resolve each support at the same instant (rule 2, case 4).
4. Lift-off event (EV_REL for a rolling ball), freeze release with the plate, support leaving.
5. When a ball's path changes, re-integrate every ball resting on it, bottom up (case 7).
   Forcing of a ball on a sliding stuck ball (a_x from plate friction) still to write.
6. Energy terms: roll-touch loss, freeze loss, work by a given lower-ball path (D0191).
7. Counters per rule, plus the Asked 3 counts (slow landing on a rolling ball, frozen ball with a
   rolling support, frozen ball losing a support) and the friction > 0.5 push count.
8. Then the three test layers (N 100, L 20, Gamma 2, f* 0.3 seeds 1 and 2, f* 0.4 seed 1) from
   t = 0 locally with a CPU cap; compare with main for cost per cycle and first difference.

## Jobs in flight

- None. A wake timer restarts the line to start the engine form.

# L0026 Does period boundaries help — progress

## Current state (after the service's repair run of Dec 3, 19:54Z; summary `sessions/2026-12-03-L0026-2.json`)

- Instruction: `lines/L0026/instruction.md`, one entry (Chris, Dec 3 13:46: implement periodic
  horizontal sides, run at the test locations, see if it reduces stalls; closes whether the runs
  stall or not). The first run (Dec 3, ~19:08Z) registered E0247 and E0248 and decisions D0251,
  D0252, wrote the periodic code uncommitted, then stopped on the usage limit; no summary. This
  run committed and checked that code and ran both experiments.
- Reading taken (D0252): "test locations" = L0023's three 2D test layers (N 100, L 20, Gamma 2,
  depth 5; f* 0.3 seeds 1, 2; f* 0.4 seed 1), method on (rest speed 0.01) and off.
- **Periodic code** (branch `method/roll-periodic`, worktree `<sequel-data>/worktrees/roll-periodic`):
  unwrapped x, cell = x cell mod nx, nearest image in every pair difference, no x walls (D0251).
  Walled box identical to `method/roll` 99313ca event for event (E0247, supported). Commits:
  5de1968 periodic sides; b5b8e5c one round-off scale (pair limits use at least the box width
  with periodic sides, searches and full check alike, D0253); af53403, a48d11c, 69cfa14 tools.
- **E0248 (supported by its registered test, but small):** method on, periodic runs further in
  3/3 layers (0.871 vs 0.801, 0.962 vs 0.921, 1.002 vs 0.993 cycles); none passes 1.002 cycles.
  Method off, periodic worse (1.002 vs 18.97, 3.99 vs 4.98 at cap, 5.02 vs 50.98; the last one a
  seam round-off defect). Table pinned: `lines/L0026/pinned/walls-against-periodic.md`.
- **Where the stops are** (`tools/l0026_stop_where.py`, `runs/E0249/where/`, code b5b8e5c):
  walls f* 0.3 s2 pair 56/51 at x 9.8 and 10.3 (mid-box); walls f* 0.4 pair 8/14 at x 2.8, 3.5;
  walls f* 0.3 s1 the known loop by the right wall. Periodic: x 13.7–14.4, 19.6–19.99, 7.3–8.3.
  So most stops are not at a wall.
- **Open problems found:** (1) with b5b8e5c, periodic f* 0.4 method on stops at t 5.4854 with
  the full check finding free balls 54 and 59 (x 11.3–11.9, never crossed the seam) overlapping
  by 6.2e-6 and ball 54 1e-7 into the plate: a gross overlap, not round-off, not yet traced.
  (2) two periodic runs stop on the plate 1.05 and 1.09 times its limit at local time 0.01 just
  after the first change of time origin (`end_cycle`); walled runs crossed 18 and 50 such changes.
  The plate limit does not depend on x; not yet understood.
- Stop times move with round-off-sized changes (b5b8e5c moved f* 0.4 periodic from 1.002 to
  0.981 cycles), so a single run's stop time is a noisy measure.

## Jobs in flight

- E0249 periodic reruns: driver pid 2543 (`SIDES=periodic tools/l0026_e0248.sh
  <sequel-data>/runs/E0249/runs`), started 20:17Z; method-off f* 0.3 s2 and f* 0.4 still running
  at 20:50Z (1200 s CPU cap each). Done when `runs/E0249/runs/ALL_DONE` exists. Entry in
  `runs/active.jsonl`. Wake set for 21:35Z.

## Next

1. Collect E0249: `tools/l0026_e0248_table.py <sequel-data>/runs/E0249/runs evidence/E0249-results.json`
   (merge in the event-log checks in `runs/E0249/logs/`), outcome, update the pinned table.
2. Trace the gross overlap of balls 54 and 59 in periodic f* 0.4 method on (b5b8e5c) with
   L0023's `tools/roll_window.py` (add `--periodic`), from t ≈ 5.40 to 5.4854.
3. Look at the two plate stops right after the first cycle (both periodic).
4. Then propose to Chris closing the line (closes whether the runs stall or not).

## How to run

From `<sequel-data>/worktrees/roll-periodic`:

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0026/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.4 --seed 1 --vrest 0.01 --periodic --max-cpu-s 600 --out X.json
    $PY tools/roll_event_log.py [--periodic] --fstar 0.3 --seed 1 --out a.npy ; --compare a.npy b.npy
    $PY tools/l0026_stop_where.py --fstar 0.4 --seed 1 --periodic --t-max 12 --balls 54,59
    $PY -m pytest -q -p no:cacheprovider --basetemp=<sequel-data>/tmp/L0026/pt tests/test_roll_periodic.py \
        tests/test_roll.py tests/test_roll_fast_touch.py tests/test_rest_kernel.py tests/test_roll_stop.py

Tests: 19 pass, 2 known failures (test_roll_fast_touch fast and slow, as on method/roll).
Do not run `uv run` inside the method worktree (no research-programs sibling there). The old
engine (`method/roll` 99313ca) is in `<sequel-data>/worktrees/roll`; give it its own NUMBA_CACHE_DIR.
`tools/l0026_stop_where.py` hangs in a same-instant loop (walls f* 0.3 s1): wrap it in `timeout`.

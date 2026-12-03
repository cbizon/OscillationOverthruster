# L0026 Does period boundaries help — progress

## Current state (after the service's repair run of Dec 3, 19:54Z to 21:09Z; summary `sessions/2026-12-03-L0026-2.json`)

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
- **E0248 (supported by its registered test, but small)** and **E0249 (periodic reruns with the
  fix, supported):** method on, periodic 0.879 / 0.961 / 0.981 cycles against walls 0.801 /
  0.921 / 0.993 (f* 0.3 s1, f* 0.3 s2, f* 0.4 s1); none past the first cycle. Method off,
  periodic 1.002 (plate stop just after the first cycle) / 3.99 (stall) / 6.07 (stall) against
  walls 18.97 / 4.98 (stall) / 50.98. "Stall" = the rest of the 1200 s CPU cap spent inside one
  cycle (events per cycle jump from ~1e4 to ~7e5). Table pinned:
  `lines/L0026/pinned/walls-against-periodic.md` (walls from E0248, periodic from E0249).
- **Where the stops are** (`tools/l0026_stop_where.py`, `runs/E0249/where/`): walls f* 0.3 s2 pair
  56/51 at x 9.8, 10.3 (mid-box); walls f* 0.4 pair 8/14 at x 2.8, 3.5; walls f* 0.3 s1 the known
  loop by the right wall. Periodic: x 13.7–14.4, 19.6–20.0, 7.3–8.3. Most stops are not at a wall.
- **E0250 (falsified):** the "6.2e-6 overlap of free balls 54 and 59" in the periodic f* 0.4 stop
  report is an artifact: the report's full check (`scan_at_t`) is evaluated at the search's
  look-ahead time (5.485441), past the balls' own pending collision; after every event the gaps are
  at round-off (`tools/l0026_gap_watch.py`, `runs/E0250/`). Applies to every line's stop reports.
- Loose ends, not planned: two periodic runs stop on the plate 1.05 and 1.09 times its limit at
  local time ~0.01 right after `end_cycle` (the plate limit scales with time since the cycle
  start, so it shrinks ~20x at the reset); walled runs passed 18 and 50 resets.
- Stop times move with round-off-sized changes (b5b8e5c moved f* 0.4 periodic method on from
  1.002 to 0.981 cycles).

## Jobs in flight

None, and no timers set. The 21:35Z wake fired (run of Dec 3 21:42Z, summary
`sessions/2026-12-03-L0026-3.json`): nothing to collect, nothing run.

## Next

Asked Chris (Dec 3 summary) whether to close the line. Default while unanswered: run nothing
more; a service-started run checks that nothing is pending, writes a short summary, and stops.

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

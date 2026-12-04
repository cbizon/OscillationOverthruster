# L0026 Does period boundaries help — progress

## Current state (after the run of Dec 4, 00:45Z to about 02:30Z; summary `sessions/2026-12-03-L0026-4.json`)

- Instruction: `lines/L0026/instruction.md`, two entries. Dec 3 13:46 (periodic sides) answered
  in `sessions/2026-12-03-L0026-2.json`. Dec 3 19:40 (Chris: "No. Overlap stop is a bug. Fix it.
  Everything else is a stall, there's only one real stop and it's in the non-periodic side.")
  dealt with in this run: fix written, runs in flight. Reading taken: every overlap stop of the test
  layers is a defect of the engine to find and fix; the "one real stop" is the walled f* 0.3 seed 1
  same-instant loop at the right wall, left alone.
- **Why the overlap stops happened** (E0252 supported, E0253 abandoned; `evidence/E0252-results.json`,
  `evidence/E0253-results.json`, data `runs/E0252`, `runs/E0253/first_fix`, `second_fix`):
  1. Held contacts: a pair booked again and again over 151 to 690 collisions at the gap the earlier
     events left; the gap drifted to the round-off limit of one evaluation.
  2. Plate-rider searches stepped from a round-off overlap past the limit and stopped on an overlap
     found ahead of time (three stops, including E0250's).
  3. Rounding bias of the ballistic advance: a ball touching the plate every 4.6e-9 drifted
     sideways one unit in the last place per touch into its neighbour (method off, periodic f* 0.3
     seed 1, second cycle).
  4. (Found with a buffer bug of mine present, see below; may not be real) free ball 22 carrying
     rolling ball 27: the plain free-free collision handler does not re-predict the balls on it.
- **The fix** (branch `method/roll-periodic`, worktree `<sequel-data>/worktrees/roll-periodic`):
  676c96d pair carry, rider steps capped; 3f4083e plate carry; 989f2fa compensated advance (S
  columns SCX, SCY, SCZ); c90bd75 search overshoot booked by bisection (statuses 8, 9; replaces
  676c96d's re-prediction, which turned a passed touch into a real 2.4e-7 overlap); d59e312 renames
  the S column count to NSCOL (989f2fa had named it NS, overwriting roll_engine.NS = 64, so rolling
  paths were built in an 11-row buffer: method-on results of 989f2fa and c90bd75 are void) and routes
  free-free collisions of a ball carrying a rolling or frozen ball to the lasting-contact handler.
  a556502 table tool. Decisions D0257 (carry, overshoot, capped steps), D0258 (compensated advance).
  Tests: 19 pass, 2 known failures (test_roll_fast_touch fast and slow, as before).
- **Did it act** (`evidence/E0255-results.json`): with 3f4083e every method-on layer ran to the
  400,000-event log limit without an overlap stop (old code: 5 of 6 stopped after 27k to 63k
  events); first differences at events 11k to 28k. Compensated advance changes every layer from
  event 124.
- **Interim results** (E0255, at 01:58Z): method off, walls: f* 0.3 s1 at 401 cycles (before 18.97,
  overlap stop), f* 0.3 s2 at 351 (before: stall at 4.98), f* 0.4 s1 at 371 (before 50.98). Method
  off, periodic f* 0.3 s1 still in its first cycle (stalling); f* 0.3 s2 past its first cycle. Method
  on, periodic f* 0.4 s1 past its first cycle (before the fix: 0.981); its first cycle's energy
  audit closes to 3e-13 once pending work is counted.
- **Checker's energy finding answered** (`evidence/E0248-energy-leftover.json`): the +0.099 at the
  end of the only finished method-on cycle equals the pending work of balls in lasting states to
  1.1e-13 (3.4e-13 at every phase). No energy is created; the cycle record of `tools/roll_layer.py`
  does not subtract pending work.

## Jobs in flight

Local, all writing to `<sequel-data>/runs/E0253/layers/` (artifact A0928; E0255 reuses the folder),
listed in `runs/active.jsonl` under E0255:
- xargs pid 5509 (`runs/E0253/remaining2.txt`, d59e312, 5 at a time): method on, all six layers;
  method off, periodic f* 0.4 s1.
- method-off runs pids 3147, 3148, 3150 (989f2fa) and 4376, 4817 (c90bd75): walls f* 0.3 s1,
  periodic f* 0.3 s1, walls f* 0.3 s2, periodic f* 0.3 s2, walls f* 0.4 s1. Each has a 1200 s CPU cap.
- Wake timer set for about 04:00Z to collect them.

## Next

1. Collect E0255: `python3 tools/l0026_e0255_table.py <sequel-data>/runs/E0253/layers
   <sequel-data>/runs/E0248 <sequel-data>/runs/E0249 out.json` (from the method worktree); finish
   `evidence/E0255-results.json`, write the outcome, update the pinned table, `program record`
   runs/E0253 and runs/E0255, remove the entries from `runs/active.jsonl`.
2. For any run that still ends on an overlap: watch the stopping pair with
   `tools/l0026_contact_watch.py` (`--cycle` for later cycles) or `tools/l0026_sched_watch.py`.
3. Check whether the "ball carried by a free ball" stop (27 and 32) recurs on d59e312; if not, say
   it came from the buffer bug.
4. The jobs' compiled-code caches sit inside the data folder (`runs/E0253/nc`, `nc5`, `nc6`): delete
   them once the jobs are collected, before the last `program record` of runs/E0253.
5. The checker's other findings: single runs per layer; different round-off floors for walls and
   periodic pairs (periodic pairs use at least the box width). Rewrite the line state accordingly.

## How to run

From `<sequel-data>/worktrees/roll-periodic`:

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0026/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.4 --seed 1 --vrest 0.01 --periodic --max-cpu-s 600 --out X.json
    $PY tools/roll_event_log.py [--periodic] --fstar 0.3 --seed 1 --out a.npy ; --compare a.npy b.npy
    $PY tools/l0026_contact_watch.py --fstar 0.3 --seed 2 --periodic [--cycle 1] --t0 6.95 --t1 7.0 --a 32 --b 27 --out w.json
    $PY tools/l0026_sched_watch.py --fstar 0.3 --seed 2 --periodic --t0 6.986 --t1 6.99 --a 32 --b 27
    $PY -m pytest -q -p no:cacheprovider --basetemp=<sequel-data>/tmp/L0026/pt tests/test_roll_periodic.py \
        tests/test_roll.py tests/test_roll_fast_touch.py tests/test_rest_kernel.py tests/test_roll_stop.py

Do not edit the method worktree while runs started from it are queued: queued runs import the
code on disk when they start. Kill processes by exact command prefix (a pattern that matches the
shell's own command line kills the shell). Do not run `uv run` inside the method worktree.
This worker has no ps: use /proc/<pid>/cmdline and /proc/<pid>/stat.

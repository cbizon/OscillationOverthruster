# L0023 Option four, rolling contacts — progress

## Current state (after the Dec 2 21:24Z run)

- Instruction: `lines/L0023/instruction.md`, two entries (Chris, Dec 1 15:47 and Dec 1 19:54). Both are
  dealt with in `sessions/2026-12-02-L0023.json`. Chris made cases 1 to 9 rules; cases 10 to 19 in the
  pinned file are new and wait for Chris. Two questions are open (what gives way when a rolling ball
  presses on a free ball that cannot move; what a frozen ball does when a support drifts away slowly).
- A run between the Dec 1 summary and this one (about Dec 2 00:50Z to 01:55Z) was cut off at the old
  60-minute limit with no summary. It did the known-error case (E0209) and the fast-touch case (E0210),
  both with outcomes, and wrote the engine form untested. This run reported all of it.
- The engine form: the rolling and frozen states and every rule are in `granular/edmd.py` and
  `granular/roll_engine.py` on `method/roll`. It runs. **No test layer completes its first cycle**
  (E0211, outcome falsified, `evidence/E0211-results.json`, artifact A0862):
  - f* 0.3 seed 1: CPU cap at t = 5.990 (cycle 7.454). Free ball 98 between the right wall and rolling
    ball 89: wall collision, slow touch without push, wall collision, 707,580 times. Traced, not fixed.
    With the earlier code (58ec83e): CPU cap at t = 6.039 in the freeze ratchet (ball 75 rolling on
    frozen 79 freezes on stuck 74, which drifts away at about 1e-7; support leaves; again every 3e-7).
  - f* 0.3 seed 2: overlap stop at t = 6.8239, balls 37 and 41, 1.12e-14. Not traced.
  - f* 0.4 seed 1: overlap stop at t = 5.35945, ball 20 becomes stuck with ball 14 resting on it;
    overlap 3.4e-15 before, 4.1e-15 after; the stuck-ball search (rest_kernel) refuses it though the
    full scan's limit is 8.2e-15 (the search uses relative speed x time, the scan each ball's own).
    Chris: the overlap check stays as it is, so the fix must be in how the overlap builds up.
  - Method off (same branch, rest speed 0): f* 0.4 runs 116 cycles (0.083 CPU s per cycle) then an
    overlap stop; f* 0.3 seeds 1 and 2 stop at the start of cycle 2 (plate overlap 1e-15).
  - First difference from method off: the first slow plate touch, t = 5.1399, 5.7064, 4.4028.
- Energy-gaining touches (C_EGAIN 150, 199, 1,927 with 7b1b28a; largest 2.7e-3): traced and
  corrected in 51b4ff1. They were slow touches on a spinning lower ball; the impulse times the lower
  ball's surface velocity (rB wB along the arc) is now booked under work by a given lower-ball path,
  and the slow-touch loss is what is left. Reruns (`roll3_*.json`): same events and stops, 0 gains.
- Also odd, not looked at: in one trace a ball was in the rolling state on a ball that was free
  (ball 85 on 84 at t = 6.0129, first code), inside a same-instant exchange.

## What this run changed in the engine (decisions D0212, D0213, D0214)

- `roll_on`: if the push would not be positive and the touch is fresh, the approach and slip are removed
  and the ball is free at once (counter C_SLOW_NOPUSH). Before: ordinary collision.
- `lasting_event`, slow pair with one free ball: stuck ball + free ball that cannot rest on it -> the
  stuck ball freezes with the plate as only support (C_STUCK_ON_FREE); free ball under a rolling ball ->
  the engine's law, rolling ball leaves its state (C_FREE_UNDER); frozen ball -> `roll_on`.
- Rolling arc drawn at the booked centre distance (`RF_D`), so forming a contact moves nothing.
- `first_contact_any`: no search for two balls that both move rigidly with the plate at the same velocity.
- `tools/roll_layer.py`: 64 phases per cycle, each recorded with shares, energy terms, unbooked work
  (`pending`); the CPU cap is checked every 500 events. `tools/roll_layer_summary.py` builds the
  evidence summary; `tools/roll_first_difference.py` compares with the method off event by event.

## How to run

From `~/Projects/experiments/sequel-data/worktrees/roll` (branch `method/roll`, head: see `git log -1` there (51b4ff1 plus the summary-tool fix)):

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0023/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.3 --seed 1 --vrest 0.01 --max-cpu-s 600 --cycles 100000 --out X.json
    $PY -m pytest -q -p no:cacheprovider --basetemp=<sequel-data>/tmp/L0023/pt tests/test_roll.py tests/test_roll_fast_touch.py

A first start compiles for about 60 to 100 CPU seconds. Tests: 5 pass, 2 fail (the two E0210
assertions). Frozen engine tests on main: 74 pass. To trace a stop, step with
`sim.run_to(t, max_events=1)` and print `sim.mode`, `sim.RI`, `sim.ev_type[sim.tree[1]]`.

## Next (default if Chris does not answer)

1. A rolling ball pressing on a free ball that cannot rest on it gives way everywhere (ordinary
   collision, rolling ball leaves its state), not only when the free ball is under it. Watch for a
   same-instant loop: the freed ball re-lands on its old support at zero approach speed.
2. Trace the two overlap stops to the events that build the overlap.
3. Run the three layers again here. No Hatteras until a layer completes cycles.
4. Still owed from the instruction once layers run through a cycle: CPU per cycle, shares through a
   cycle, rolling ended by rolling over against by the plate's release, lower-path work cycle by cycle.

## Jobs in flight

- None. A wake timer (the service reported 19:04 EST on Dec 3) restarts the line to go on with the defaults under "Next".

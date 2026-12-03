# L0023 Option four, rolling contacts — progress

## Current state (after the run of Dec 3, 16:31Z; summary `sessions/2026-12-03-L0023.json`)

- Instruction: `lines/L0023/instruction.md`, six entries. The four of Dec 3 (09:46 one round-off
  limit; 11:21 pictures of why the bottom ball does not stick; 11:25 two pictures to pin; 11:27 the
  stop-dead rule) are dealt with in this run's summary. Nothing in it is unread.
- Open questions with Chris (do not ask again): (1) should a frozen ball keep a support that moves
  away slower than the rest speed (default: rule 8 as written); (2) what happens to the balls under a
  rolling ball that gives way (asked once more on Dec 3 now that the pictures are pinned; default: as
  coded, the engine's law down to the plate).
- **No test layer completes its first cycle** (E0232, outcome inconclusive,
  `evidence/E0232-results.json`, artifact A0902, `runs/E0232/`). Final code a79de69:
  - f* 0.3 seed 1 (`B_f0.3_s1`): loops at t = 5.968500897960 (0.80 of the cycle). Stuck ball 93,
    ball 94 rolling on it, free ball 92 below-right of 94, 5.6e-6 above the plate and 1.9e-6 from the
    right wall. 92 touches rolling 94, 94 gives way, 93 is knocked off the plate, captured, stops
    dead, 94 lands again, touches 92 again; rounds 2.6e-8 apart shrink to one instant and the touches
    92-94 and 93-94 alternate for ever. Window trace: `runs/E0232/loopB_f0.3_s1_window.*`. Run to a
    240 s CPU cap. Traced, not fixed (any fix is a rule; told to Chris).
  - f* 0.3 seed 2: stop at t = 6.8617 (0.921), pair 56 and 51, 1.27e-14 against a limit 1.26e-14.
  - f* 0.4 seed 1: stop at t = 5.5506 (0.993), pair 8 and 14, 8.9e-15 against 8.8e-15.
    Both in piles that are freed and re-formed (`runs/E0232/traceB_*`); what builds the overlap is
    not traced to a step yet.
  - Stage A alone (one limit, b3a8bcb, `A_*`): stops at 6.0290, 6.8017, 5.4007 on pairs 1.29, 1.70,
    1.10 times the limit. Method off (`Aoff_*`): 18 cycles, 4 (300 s cap), 50 cycles; stops 1.07
    and 1.08 times the limit.
  - `runs/E0232/first_try`, `second_try`: the two faulty builds of the stop-dead rule (searches
    stepped across the velocity jump). Their "scan" depths are not overlaps of the layer.
- **Pictures** (E0233, outcome falsified, `evidence/E0233-results.json`, artifact A0901): three
  SVGs in `lines/L0023/pinned/`, drawn by `tools/roll_pictures.py` from `runs/E0233/win_*`
  (recorded by `tools/roll_window.py` with the engines of 4ea9c13 and c5b02fb).
  Finding: ball 6 sticks to ball 2 at first; ball 2 (on the wall and ball 1) is freed when ball 1
  rolls away under it at 2.8e-4, and after that is almost never in a lasting state.
- Checker's review of Dec 2: still owed, set the 1e-12 held-contact speed limit (`V_ROUND`) from
  round-off (largest speed absorbed in this run 1.7e-15).

## What this run changed in the engine (method/roll, head 99313ca; decisions D0234, D0241, D0242)

- `granular/roundoff.py`: the one place the round-off limit is set (`OVL`, `ball_mag`, `pair_limit`,
  `pair_limit_sq`, `plate_limit`, `wall_limit`, and the array forms the full scan uses). The `ovl`
  arguments of the rider and rolling searches are gone, and so is the rolling search's `nterm` factor.
- Stop-dead rule: `rest_kernel.ride_setup(..., vstop)` sets `RP_STOP` (1 will stop, 2 booked) and
  `RP_STOPE`; `ride_state` gives zero velocity and spin from the roll time on; `advance_rider` books
  `EN_STOP_DISS` and counts `C_ROLL_STOP`; `predict_rider` gives the ball an advancement event at its
  roll time; `stop_hzn` cuts every search against it there; `build_path` ends a rolling ball's path
  there (`END_STOP`), handled in the release branch (`C_ROLL_END_LOWER_STOP`: the ball is freed and
  lands again).
- Tools: `tools/roll_window.py` (every event in a window, all positions after each, velocity jumps),
  `tools/roll_pictures.py`, `tools/roll_e0232_evidence.py`. Test: `tests/test_roll_stop.py`.

## How to run

From `~/Projects/experiments/sequel-data/worktrees/roll` (branch `method/roll`):

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0023/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.3 --seed 1 --vrest 0.01 --max-cpu-s 600 --cycles 100000 --out X.json
    $PY tools/roll_window.py --fstar 0.4 --seed 1 --t0 5.395 --t1 5.4007 --out win
    $PY tools/roll_event_log.py --fstar 0.3 --seed 1 --out a.npy ; ... --compare a.npy b.npy
    $PY tools/roll_pictures.py --data <sequel-data>/runs/E0233 --out <line worktree>/lines/L0023/pinned
    $PY -m pytest -q -p no:cacheprovider --basetemp=<sequel-data>/tmp/L0023/pt tests/test_roll.py \
        tests/test_roll_fast_touch.py tests/test_rest_kernel.py tests/test_roll_stop.py

Tests: 16 pass, 2 fail (the two E0210 assertions, as before). Frozen engine tests on main: 74 pass.
To run another version of the engine beside this one, `git archive <commit> granular tools | tar -x
-C <sequel-data>/tmp/L0023/<name>` and give it its own NUMBA_CACHE_DIR. To look at an SVG: no
renderer is installed; `uv venv` plus `uv pip install pymupdf` under `tmp/L0023/` works
(`fitz.open(svg)[0].get_pixmap().save(png)`); it does not honour clip paths. Do not kill processes
by matching /proc command lines from the same shell (it matches the shell itself). Empty only
`tmp/L0023/` at the end, never all of `tmp/`.

## Next (default if Chris does not answer)

1. Round-off past the limit in a pile that touches hundreds of times at zero gap (seed 2 pair
   56/51, f* 0.4 pair 8/14, the method-off stops after 18 and 50 cycles). First look done
   (`evidence/E0232-results.json`, `stage_B_gap_drift_while_in_contact`): the gap walks in steps of
   1e-16 to 1e-15 over 1,400 to 2,000 events, no one kind of event carries it, no ball-moving step
   found. Next: log each ball's position change per event for the pair (roll_window.py jump-style,
   for positions), to separate re-representation (free to rolling to free) from plain stepping.
2. Set `V_ROUND` from measured round-off and show the layers' events do not change.
3. Nothing else moves the layers without Chris: the rolling ball pressed on a free ball, and the
   frozen ball whose rolling support moves away slowly. No Hatteras until a layer completes cycles.
4. Still owed from the instruction once a layer runs through a cycle: CPU per cycle, shares through
   a cycle, rolling ended by rolling over against by the plate's release, lower-path work cycle by
   cycle.

## Jobs in flight

- None, and no wake timer set: the line waits for Chris.

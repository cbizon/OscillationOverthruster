# L0023 Option four, rolling contacts — progress

## Current state (after the timer run of Dec 3, 00:13Z to 01:12Z; summary `sessions/2026-12-02-L0023-2.json`)

- Instruction: `lines/L0023/instruction.md`, two entries (Chris, Dec 1 15:47 and Dec 1 19:54), both
  dealt with in `sessions/2026-12-02-L0023.json`. No new entry since. This run was started by the
  line's own timer to apply the defaults.
- Open questions with Chris (do not ask again): (1) what gives way when a rolling ball presses on a
  free ball that cannot move away (default applied: the rolling ball); (2) what a frozen ball does when
  a support drifts away slowly (default: rules as they are, count the rounds); (3) new Dec 3: what
  happens to the balls under a rolling ball that gives way (default: as coded, the engine's law down
  to the plate); (4) new Dec 3: may the pair searches use the overlap check's own limit (default: no,
  leave them; proposed decision D0221).
- **No test layer completes its first cycle** with the final code (E0227, outcome supported,
  `evidence/E0227-results.json`, artifact A0890, `runs/E0227/roll7_*.json`):
  - f* 0.3 seed 1: stop at t = 6.0738 (cycle 7.4536), balls 92 and 94 1.82e-14 into each other
    (scan limit 1.73e-14), after a freeze ratchet (11,540 freezes, 10,754 lost supports) and a
    same-instant exchange of free balls 92, 94, 86 and the right wall. Not traced further.
  - f* 0.3 seed 2: stop at t = 6.8130, balls 41 and 37; the stuck-ball search refuses 7.7e-15
    (scan limit 1.23e-14). Pile on stuck ball 41 freed and re-formed every 5e-9 time units.
  - f* 0.4 seed 1: stop at t = 5.4007 (cycle 5.5902), balls 20 and 25; the search refuses 5.1e-15
    (scan limit 8.3e-15). Pile (stuck 20; 14 and 25 rolling on it; 22 on 25) freed 7 times by a slow
    touch of rolling ball 11 on free ball 6, approach falling 3x per round (2.3e-5 to 2.0e-8).
  - Method off, same engine (`base6_*`): f* 0.3 seed 1 runs 18 cycles then a pair-overlap stop
    (search refuses 7.6e-15, scan limit 1.5e-14); seed 2 four cycles to a 300 s CPU cap; f* 0.4 50
    cycles then a stop (8.0e-15, limit 9.1e-15). 0.146 and 0.107 CPU s per cycle (seed 1, f* 0.4).
- What the original (Dec 2) overlap stops were: a stuck ball under a small pile is freed and becomes
  stuck again hundreds of times; each capture put it exactly on the plate (a move up to 1e-15 against
  the ball on it), and the stuck-ball search's limit (relative speed x time) is below the scan's (own
  speed x time). Traces: `runs/E0227/trace_old_*.json`.
- Checker's review of Dec 2 (`reviews/2026-12-02-L0023.json`), dealt with here: state reworded on the
  energy gain (moved into lower-path work, not removed); the "no" on freezing climbing withdrawn
  (episodes, not balls); the 1e-12 held-contact branch counted (61,741, 1,692, 593 times; largest
  speed 3.3e-15); new cases named in the summary; records appended, not edited, and stamped when
  written; method-off f* 0.3 now runs past cycle 1. Still owed: set the 1e-12 limit from round-off.

## What this run changed in the engine (method/roll, head 4ea9c13; decisions D0217 to D0220)

- `roll_on(..., fresh)`: fresh is 0 (held contact judged again), 1 (new touch), 2 (new touch on a
  rolling ball: with no push it returns False and counts C_ROLL_GIVES_WAY; the caller sends the touch
  to the engine's law, the rolling ball leaves its state, `lawonly` carries the law down the supports).
- `RF_DB`: the ball the booked centre distance `RF_D` belongs to. With fresh 0 and the same ball the
  arc keeps `RF_D` (C_REDRAW). `freeze` forgets it unless that ball stays a support.
- `RP_H` (rest_kernel): height of a stuck ball's centre above the plate, set at capture from where the
  ball is (no move); `do_capture(..., h0)` and `freeze` hand it over between frozen and stuck.
- `Simulation.end_cycle`: balls with a pending plate event get an advancement event at t = 0
  (`sim.replate` counts them). Acts with the method off too.
- C_HELD_ROUND and EN_MAX_HELD: a held contact separating slower than `V_ROUND` (1e-12), and the
  largest such speed.
- Tools: `tools/roll_trace_pair.py` (trace a pair or a ball and the plate event by event up to a stop;
  `--watch a b c ...`, the first two give the gap; also records events of other balls that change a
  watched ball's state), `tools/roll_event_log.py` (event log and `--compare`),
  `tools/roll_e0227_evidence.py`.
- Tried and not kept (trees were in scratch; edits described in `evidence/E0227-results.json`,
  stages varB and varC): law only one support deep; every support by the speed rule. Neither got
  further; the second loops (hundreds of thousands of the same touch).

## How to run

From `~/Projects/experiments/sequel-data/worktrees/roll` (branch `method/roll`):

    export NUMBA_CACHE_DIR=<sequel-data>/tmp/L0023/nc PYTHONPATH=.
    PY=<line worktree>/.venv/bin/python        (run `uv sync` in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.3 --seed 1 --vrest 0.01 --max-cpu-s 600 --cycles 100000 --out X.json
    $PY tools/roll_trace_pair.py --fstar 0.4 --seed 1 --t0 5.3 --watch 20 25 --out trace.json
    $PY -m pytest -q -p no:cacheprovider --basetemp=<sequel-data>/tmp/L0023/pt tests/test_roll.py tests/test_roll_fast_touch.py tests/test_rest_kernel.py

A first start compiles for about 80 CPU seconds; with other lines running a 90 CPU-second run took up
to 9 minutes of wall time. Tests: 14 pass, 2 fail (the two E0210 assertions). Frozen engine tests on
main: 74 pass. To run another version of the engine beside this one, `git archive <commit> granular
tools | tar -x -C <sequel-data>/tmp/L0023/<name>` and give it its own NUMBA_CACHE_DIR. Empty only
`tmp/L0023/` at the end, never all of `tmp/` (other lines use it).

## Next (default if Chris does not answer)

1. Set the held-contact speed limit (`V_ROUND`, 1e-12) from measured round-off (largest seen 3.3e-15)
   and show the layers' events do not change.
2. Count, per layer, how often a pile is freed down to the plate by a slow touch and at what approach
   speeds; trace the seed 1 stop (balls 92, 94, 86 and the wall at t = 6.07375).
3. Nothing else moves the layers without Chris: the ratchet, the freed pile and the search limit are
   the three things in the way. No Hatteras until a layer completes cycles.
4. Still owed from the instruction once a layer runs through a cycle: CPU per cycle, shares through a
   cycle, rolling ended by rolling over against by the plate's release, lower-path work cycle by cycle.

## Jobs in flight

- None, and no wake timer set: the line waits for Chris.

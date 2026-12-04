# L0027 Box, not piston — progress

## Current state (after the run of Dec 3, 22:12Z; summary `sessions/2026-12-03-L0027-3.json`)

- **The line's question is answered: the shaken box does not resolve the stalls** (E0246, outcome
  falsified, `evidence/E0246-results.json`, artifact A0919, `runs/E0246/`). Table in the pinned
  file `lines/L0027/pinned/box-vs-piston.md`.
- **Where each run stopped** (E0251, outcome inconclusive, `evidence/E0251-results.json`, artifact
  A0926, `runs/E0251/`): all twelve runs replayed with `tools/l0027_stop_trace.py`; the eight
  overlap stops reproduce exactly. Wall rule registered for E0246 (named ball within one diameter
  of a side wall; CPU-cap runs: balls of the five most frequent touches, D0256): box 4 of 6
  (on f0.3 s1, on f0.4 s1, off f0.3 s2, off f0.4 s1), piston 2 of 6 (on f0.3 s1 loop at the
  right wall; off f0.3 s1 at 0.98 diameters, borderline). Agree in 2 of 6 pairs. "The box moves
  the stalls to the walls" is withdrawn from the line's text (checker challenge answered).
- Open question to Chris (do not ask again): may the line be closed? Default: stays open,
  nothing planned.
- Blocker B0018 (opened this run): how to repair a committed schema-invalid record. The Dec 3
  20:00Z run edited D0249 and D0250 in place (D0255), against Chris's ruling on B0012; this
  run's summary says so. Default: never edit a committed record; record a blocker and stop.
- Measure CPU of every process (bash `time`), not wall time: this worker has no ps or
  /usr/bin/time; the checker objected to estimates.

## Reading of Chris's opening entry (Dec 3 13:50)

- Shaken box = side walls get the plate's vertical velocity A omega cos(omega t) in the wall
  collision law. The walls are vertical planes, so their position and every event search are
  unchanged. Wall work (velocity x vertical impulse) booked as `EN_WALL_WORK`; wall dissipation in
  the wall's frame (D0249).
- "The test conditions" = the three 2D test layers of L0023 (N 100, width 20, Gamma 2, depth 5;
  f* 0.3 seeds 1 and 2, f* 0.4 seed 1), method on (rest speed 0.01) and off, piston and box, CPU cap
  1200 s (D0250).

## Code

- Branch `method/box` (worktree `~/Projects/experiments/sequel-data/worktrees/box`), from
  `method/roll` 99313ca. 7cf5f94: the switch (`P_BOX`, `Simulation(box=True)`, `--box` in
  `tools/roll_layer.py`, `roll_event_log.py`, `roll_window.py`). b2d8491: driver
  `tools/l0027_layers.sh OUTDIR CAP` (env PAR = runs at a time). 3076292: `tools/l0027_summary.py`. 20fa4bf, 910c02c: `tools/l0027_stop_trace.py`
  (E0251).

## How to run

From the box worktree:

    export PYTHONPATH=. NUMBA_CACHE_DIR=<sequel-data>/tmp/L0027/nc
    PY=<line worktree>/.venv/bin/python      (uv sync in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.3 --seed 1 --vrest 0.01 --box --max-cpu-s 1200 --out X.json
    $PY tools/roll_event_log.py --fstar 0.3 --seed 1 --vrest 0 --box --out a.npy ; --compare a.npy b.npy
    $PY tools/roll_window.py --fstar 0.3 --seed 1 --box --t0 6.2365 --t1 6.2367 --out win   (first cycle only)
    PAR=3 PY=$PY bash tools/l0027_layers.sh <sequel-data>/runs/E0246/layers 1200
    $PY tools/l0027_summary.py <sequel-data>/runs/E0246/layers out.json
    $PY tools/l0027_stop_trace.py --run <sequel-data>/runs/E0246/layers/RUN.json --out t.json [--cap-trace]

## Jobs in flight

None. No wake timer set.

## Next

- Nothing planned. Wait for Chris on closing the line and on B0018.

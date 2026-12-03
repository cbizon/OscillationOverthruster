# L0027 Box, not piston — progress

## Current state (after the run of Dec 3, 20:00Z; summary `sessions/2026-12-03-L0027-2.json`)

- **The line's question is answered: the shaken box does not resolve the stalls.** Shaken box
  against piston on the three test layers (E0246, outcome falsified, `evidence/E0246-results.json`,
  switch check `evidence/E0246-acted.json`, artifact A0919, `runs/E0246/`):

  | layer | method | piston cycles | box cycles | box stop |
  |---|---|---|---|---|
  | f* 0.3 s1 | on  | 0.801 (loop, CPU cap) | 0.837 | column of balls 0,1,2 against the left wall, overlap 0-1 1.39x limit |
  | f* 0.3 s2 | on  | 0.921 | 0.819 | chain 77-84-80-86-87/93-98, 98 against the right wall, overlap 77-84 1.04x |
  | f* 0.4 s1 | on  | 0.993 | 0.926 | right-corner pile (92 stuck at wall, 95 rolling at wall), overlap 86-87 1.01x |
  | f* 0.3 s1 | off | 18.97 | 0.898 (CPU cap) | ball 68 bouncing on the plate mid-layer |
  | f* 0.3 s2 | off | 4.98 (CPU cap) | 0.941 (CPU cap) | left third packed and moving with the plate, balls 1,6,9 at the left wall |
  | f* 0.4 s1 | off | 50.98 | 10.98 | ball 92 in the right corner under 95, overlap 92-95 1.01x |

- Piston runs reproduce L0023's E0232 numbers exactly (same code with the switch off).
- Pinned: `lines/L0027/pinned/box-vs-piston.md` (the table in plain words).
- Open question to Chris (do not ask again): may the line be closed? Default: stays open, nothing
  planned.
- Repair: this run removed the `line_id` field the schema forbids from D0249 and D0250 (D0255,
  disclosed against B0012).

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
  `tools/l0027_layers.sh OUTDIR CAP` (env PAR = runs at a time). 3076292: `tools/l0027_summary.py`.

## How to run

From the box worktree:

    export PYTHONPATH=. NUMBA_CACHE_DIR=<sequel-data>/tmp/L0027/nc
    PY=<line worktree>/.venv/bin/python      (uv sync in the line worktree first)
    $PY tools/roll_layer.py --fstar 0.3 --seed 1 --vrest 0.01 --box --max-cpu-s 1200 --out X.json
    $PY tools/roll_event_log.py --fstar 0.3 --seed 1 --vrest 0 --box --out a.npy ; --compare a.npy b.npy
    $PY tools/roll_window.py --fstar 0.3 --seed 1 --box --t0 6.2365 --t1 6.2367 --out win   (first cycle only)
    PAR=3 PY=$PY bash tools/l0027_layers.sh <sequel-data>/runs/E0246/layers 1200
    $PY tools/l0027_summary.py <sequel-data>/runs/E0246/layers out.json

## Jobs in flight

None. A wake timer is set for 22:06Z Dec 3 (fallback from this run); if it fires, there is nothing
to collect: write a short summary saying so and stop.

## Next

- Nothing planned. Wait for Chris on closing the line.

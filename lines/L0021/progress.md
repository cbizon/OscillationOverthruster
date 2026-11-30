# L0021: Checking Moon et al. 2004

Chris's request (lines/L0017/instruction.md, Nov 29 22:30): "Start a new line
checking Moon results - I'm not sure I believe them. I think that there might
be some insufficiently slow loops and things like that." Made active by Chris
Nov 30 17:42Z. No line instruction file yet.

## What is known

- Paper: Moon, Swift, Swinney, PRE 69, 031301 (2004), arXiv cond-mat/0308541
  (sha256 a3c53a84...; download again into `sequel-data/tmp/L0021-*` and
  render pages with `uv run --no-project --with pypdfium2 --with pillow`;
  don't use tmp/fetch, other lines empty it).
- All conditions read from the figures: `evidence/E0188-moon-conditions.json`;
  table in `pinned/moon-protocols.md` (rewritten Nov 30 19:10Z).
  - Fig 4 jump tests: 65500 spheres, 100x100, H~6, periodic. (a) Gamma 3.0
    f* 0.27 squares-with-friction -> "unstable stripe-like", last frame 80T;
    (b) 3.0/0.44 stripes, 132T; (c) 4.0/0.40 moving peaks, 198T.
  - Fig 1 onset loop: quasi-2D 8900 in 200x10, H~4, f* 0.3, step 0.1,
    40 + 20 cycles a step; frictionless 2.8->1.5->2.8 (by eye onset 1.95 up,
    1.7 down); frictional 3.5->2.1->3.5 (2.6 up, 2.5 down).
  - Fig 3: 181390 in 200x200, H~4, 3.0/0.27, wall friction removed -> disorder
    in ~20 cycles, last frame 90T.
- Collision model identical to this engine's (granular/sim.py constants).
- **Boundary difference**: Moon periodic; this engine has solid side walls
  (granular/edmd.py EV_WALL), frictionless under SEQUEL_MU=0 (D0161).
  Engine has only square boxes (one width L, one cell size hx for x and y).

## Done

- Nov 30 19:00Z run: paper read; tools/settle_ramp.py gained
  `--fixed-cycles-last N` (last Gamma runs exactly N cycles, no settle rule)
  and `--blocks-json` (per-50-cycle amplitude/thickness in
  `<step>/blocks.json`, visible in the mirror). Smoke test (1000 spheres,
  L 13): step 0 stopped at its max 8 cycles, step 1 ran the fixed 12, energy
  residual 1e-15. Without the flags behaviour is unchanged.

## Jobs in flight (Hatteras)

| experiment | job | what | started | expected end |
| --- | --- | --- | --- | --- |
| E0188 | 166900 (seed 21), 166901 (22), 166902 (23) | jump test: settle at Gamma 1.5, f* 0.27, then Gamma 3.0 for exactly 3000 cycles; N 65500, L 100, depth 5.92, SEQUEL_MU=0, fields 4/cycle | Nov 30 19:06Z, commit 7222990 | ~Dec 2 (about 45 CPU-h each at ~50 CPU-s a cycle; 5-day wall limit) |

Output under `$ROBOROBO_OUT/jump/step-000-g1.5`, `step-001-g3.0`. Follow
with `program jobs`; progress in mirror `out/jump/step-001-g3.0/blocks.json`.
No CPU cap in effect (per-step guard 500 CPU-h).

## Next

1. (Wake timer Nov 30 19:29Z) Build periodic sides + rectangular box
   (Lx, Ly) on branch `method/periodic-box` in
   `sequel-data/worktrees/periodic-box`, walls stay the default so the frozen
   tests are untouched. Kernel places to change: `cell_of_position` (hy),
   `predict` x/y faces (wrap instead of EV_WALL; y uses Ly, hy), pair search
   over neighbour cells (wrap + image shift), `collide_pp` displacement
   (minimum image), `EV_CELL` crossing (wrap cell index, shift position),
   `min_gap`, `check_cells`; sim.py `_rsa_fill`, cell counts, P array
   (new P_LY, P_HY, periodic flag), checkpoint params; field_recorder /
   bulk / pattern_shape for a non-square grid. Tests: periodic box with all
   pairs brute force; energy audit; a 2-particle wrap test.
2. Moon's frictionless onset loop in the quasi-2D box: as they ran it
   (40 + 20 cycles a step, 2.8 -> 1.5 -> 2.8, step 0.1) and settle-then-step,
   three seeds each, Hatteras. Then with friction (nudge engine, per Chris
   Nov 29 for L0022).
3. (Wake timer Dec 1 07:09Z) follow E0188; when done, label last 500 cycles
   with tools/pattern_shape.py, pictures at 80, 500, 1000, 2000, 3000. If
   squares: repeat with periodic sides.

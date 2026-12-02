# L0024: the calm state at depth 10, progress

**Closed Dec 2 2026 at Chris's instruction** (lines/L0024/instruction.md, Dec 2 17:12).

Question (Chris, Dec 1, in lines/L0020/instruction.md): what is the calm state at
Gamma 3.5, f* 0.3, depth 10? Generate it with both codes and make movies.

## What the line found

- The two lasting states at this condition are one standing wave of heaps (heaps
  swap places every drive cycle) with 4 or 3 half-wavelengths across the
  100-diameter walled box. Renamed on Chris's instruction: Calm state (T0066) is
  now the **Wave-4 state**, Usual state (T0091) the **Wave-3 state**; old names
  kept as aliases.
- Why there are two is Chris's explanation (natural heap wavelength doesn't fit
  the box; the start picks one of the two nearest fitting waves), not a result of
  the line.
- E0220 (run of Dec 2 21:00Z): four runs continued cycles 120 to 140 with every
  sphere's position recorded; movie and pinned frames (A0857). The Wave-3 state's
  extra sideways energy is more than 10 D above the plate. Registered after its
  data existed (checker's finding); said so in the Dec 2 -2 summary.
- E0224 (run of Dec 2 23:10Z): all 14 settled runs of the two-state study (E0175)
  continued two cycles from their cycle-120 checkpoints; wave number at the
  roughest moment of cycle 120 to 121 on the mean-column surface (T0096) and the
  top-of-layer surface (T0097, decision D0215): 8 of 8 Wave-4, 6 of 6 Wave-3,
  none neither. Weakest: grapenuts seed 8 top surface (29 percent power share).
  The four runs redone from E0220 reproduce its frames bit for bit. Data A0882.

## Gotchas (for anyone reusing the tools)

- Both codes re-sort spheres at checkpoints: a row in the saved arrays is not a
  sphere's identity; diameters must be saved per frame.
- The scripts record no frame at the restart time, so "the state at cycle N" from
  a checkpoint means the cycle after it (D0216).
- matplotlib isn't in the project: `uv run --with matplotlib --with pillow`,
  with MPLCONFIGDIR under sequel-data/tmp.
- Grapenuts runs use sequel-data/worktrees/grapenuts-ce (tune, 8ae75b5).
- `uv run` rewrites uv.lock (pytest-xdist); revert it, it isn't this line's.

## Jobs in flight

None.

## Next

Nothing: the line is closed.

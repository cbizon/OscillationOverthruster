# L0024: the calm state at depth 10, progress

Question (Chris, Dec 1, in lines/L0020/instruction.md): what is the calm state at
Gamma 3.5, f* 0.3, depth 10? Generate it with both codes (grapenuts and sequel's
engine), depth 10 only, and make movies of it and of the other state from recorded
sphere positions.

## Done (run of Dec 2, 21:00Z, started by Chris pressing Start)

- E0220: continued four settled runs of the two-state study (E0175) from their
  cycle-120 checkpoints to cycle 140, locally, with every sphere's position and
  velocity recorded at the 32 frames per cycle the scripts already record
  (tools/l0024_record_positions.py wraps the referee's bulk.frame_quantities):
  engine seed 7 (calm) and 5 (usual), grapenuts stiffness 1e8 / 20 kicks seed 4
  (calm) and 5 (usual). All stayed in their state. Data: A0857,
  `sequel-data/runs/E0220/` (positions.npz per run, ~9.7 MB each).
- Figures in `sequel-data/runs/E0220/figures/`: calm-vs-usual-8cycles.gif
  (four panels in step, cycles 120 to 128, 50 MB), frames.png (8 phases over two
  cycles), profile.png (sideways energy against height; surface roughness
  against time), wavelength.json. Pinned: lines/L0024/pinned/calm-vs-usual-frames.png.
- Finding: calm = standing wave with 4 half-wavelengths across the walled box
  (50 D); usual = 3 half-wavelengths (~67 D); both codes; heaps swap every cycle
  (period two cycles). Usual state's extra sideways energy is above 10 D.
- Decisions D0205 (continue from checkpoints, seeds, local), D0206 (drawing).
  Term T0091 "Usual state".

## Gotchas

- Both codes re-sort spheres at checkpoints: a row in the saved arrays is not a
  sphere's identity, and diameters (0.99 to 1.01) must be saved per frame.
- np.load of a compressed npz decompresses on every key access: load into a
  dict first.
- Plate amplitude at this condition is 9.85 D (real, not a drawing bug).
- matplotlib isn't in the project: `uv run --with matplotlib --with pillow`,
  with MPLCONFIGDIR under sequel-data/tmp.
- The grapenuts runs use the worktree sequel-data/worktrees/grapenuts-ce (tune,
  8ae75b5); don't change it.

## Jobs in flight

None.

## Next

Waiting for Chris to look at the movie and frames. If asked to go on, the
natural next question is what makes a start pick 4 or 3 half-wavelengths:
e.g. box width (a width where only one fits), and fresh starts recorded from
cycle 0 to see when the wave number is chosen.

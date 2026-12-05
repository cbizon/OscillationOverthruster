# L0029: Fast pass, grapenuts

Opened by Chris on Dec 4 (lines/L0029/instruction.md), branching from L0013
(the phase diagrams). Two asks:
1. Run the fast pass with grapenuts at L0020's final setting (spring
   stiffness 1e10, 20 kicks per contact time). Closes on a completed phase
   diagram; the pinned item is the current phase diagram (hysteresis plots).
2. Generate the patterns at the points of Bizon et al. 1998 (its Figure 1:
   seven simulated points, listed in evidence/E0207-results.json).

How I read "fast pass": the protocol of the earlier passes (L0014 friction
off, L0015 nudge, L0016 baseline; evidence/phase-diagram-plan.md section
0b): N 60000, L 100, depth 5.42, seed 1, ten f* (0.27 0.30 0.33 0.38 0.44
0.50 0.57 0.65 0.74 0.84), Gamma 1.7 up to 7.0 and back in steps of 0.05, 25
cycles a step (213 steps), one loop per f*, height fields stored, labelled
with tools/l0013_phase_survey.py, drawn as band variance against Gamma.

## Done (Dec 5 run 1, 03:49Z, Chris pressed Start; summary sessions/2026-12-04-L0029-2.json)

- tools/gn_field_recorder.py: runs grapenuts' scripts/sequel_long_contact.py
  (grapenuts tune branch 8ae75b5, the script L0020 judged it with) with the
  height-field recorder of tools/field_recorder.py; usable as tools/ramp.py's
  --wrapper. Contact settings must be given in env GN_CONTACT (no default).
  Tested locally: 2,400 spheres, steps Gamma 1.7, 1.75, 1.7 of 2 cycles:
  all completed, fields.npz written (D0278).
- That test cost 37 to 70 CPU s a cycle at 2,400 spheres, about 2,000 events
  per sphere a cycle at Gamma 1.7 (60k at Gamma 3: 165). If 60k is similar,
  Gamma 1.7 costs ~1,000+ s a cycle and the low-Gamma steps dominate the
  price. Hence the cost pilot E0273 before the loops.
- tools/l0029_phase_diagram.py draws the pinned
  lines/L0029/pinned/the-current-phase-diagram.svg (empty panels for now).

## Jobs in flight (Hatteras)

- E0272 Figure 1 points, 200 cycles each, fresh start, seed 1, fields at
  frames 0,8,16,24 (D0277). Jobs: 168162 (G3.0 f0.27), 168163 (3.0 0.44),
  168164 (4.0 0.38), 168165 (5.0 0.44), 168166 (5.79 0.47), 168167 (6.0
  0.84), 168168 (7.0 0.75). Slurm limit 5 days. Expect G5 and 5.79 ~40 h,
  the others a few hours.
- E0273 cost pilot, 4 cycles, fresh start. Jobs (f*, Gamma): 168169 (0.27,
  1.7), 168171 (0.27, 2.2), 168172 (0.27, 4.0), 168173 (0.27, 5.5), 168174
  (0.27, 7.0), 168175 (0.44, 1.7), 168176 (0.44, 2.2), 168177 (0.44, 4.0),
  168178 (0.44, 5.5), 168179 (0.44, 7.0), 168180 (0.84, 1.7), 168181 (0.84,
  2.2), 168183 (0.84, 4.0), 168184 (0.84, 5.5), 168185 (0.84, 7.0).
  At 04:33Z Dec 5 still running: 168169, 168171, 168175, 168176 (none had
  finished cycle 1 after ~20 min) and 168180. All others ended; some were
  recorded by other lines' `program jobs` (B0010), records on main.
  Interim table: evidence/E0273-interim-2026-12-05.json
  (`python3 tools/l0029_pilot_cost.py ~/Projects/experiments/sequel-data/mirror/E0273 OUT.json`).
  Caveat: 4 cycles from a fresh start understate the settled cost at high
  Gamma (pilot Gamma 5.5 f* 0.44: 66 s/cycle; L0020's settled Gamma 5: 524
  to 789). Price high Gamma from L0020's settled runs and E0272's per-cycle
  events (its Gamma 5 and 5.79 runs), low Gamma from the pilot.
- Wake timer set for 08:32Z Dec 5.

## Next

1. `program jobs`. Collect E0273: CPU s per cycle (summary.json) and events
   per sphere in cycles 3-4 (audit.json). Price each loop: sum over 213
   steps of 25 x cost interpolated in Gamma (and in f*). Write the E0273
   outcome and evidence/E0273-results.json.
2. If the ten loops fit the weekly budget (10,000 CPU-h; 22% used on Dec 5),
   register the fast pass and submit ten loops:
   `uv run python tools/ramp.py ../grapenuts "$ROBOROBO_OUT/loop" --dim 3
   --fstar F --N 60000 --L 100 --seed 1 --gammas <1.7..7.0..1.7 by 0.05>
   --hold 25 --max-cpu-hours-per-step 1e9 --checkpoint-every 1
   --keep-checkpoints-every 0.5 --wrapper gn_field_recorder.py` with
   GN_CONTACT="--mode tc --stiffness 1e10 --steps-per-contact 20",
   SEQUEL_FIELD_FRAMES=0,8,16,24, --tree grapenuts=<sequel-data/grapenuts>:8ae75b5,
   --time 7-00:00:00. A loop will likely need more than 7 days of wall time:
   continue from the artifact with --input (ramp.py resumes).
   If the price is too high, ask Chris (fewer f*, start at Gamma 3 and go
   down first as the baseline pass did, or a narrower Gamma range).
3. Collect E0272; draw pictures of the seven points (height field at two
   successive cycles, same phase; and the final particle positions from
   checkpoint.npz via `program fetch`). Pin them if Chris wants them pinned.

## Notes

- Scratch only in ~/Projects/experiments/sequel-data/tmp/l0029/ (tmp is shared).
- Submit jobs one at a time (pushing the same commit concurrently races); a
  submit takes ~25 s; long batches go past the 10-minute tool limit.
- `program submit` refuses while tracked files are modified.
- Render SVG to check: `uv run --no-project --with pymupdf python -c ...`.
- Draw: `MPLCONFIGDIR=~/Projects/experiments/sequel-data/tmp/l0029/mpl uv run --no-project --with matplotlib python tools/l0029_phase_diagram.py OUT.svg --date D [SURVEY_JSON]`.

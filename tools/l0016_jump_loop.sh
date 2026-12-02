#!/bin/bash
# l0016_jump_loop.sh FSTAR GAMMAS SOURCE_CHECKPOINT
# One high-Gamma loop of the baseline engine started from a patterned layer of
# the same f* (a baseline fast-pass checkpoint near Gamma 4) jumped to the
# first Gamma of GAMMAS (l0016_jump_start.py), then exactly as
# l0016_highg_loop.sh: held 100 cycles, 25 cycles a step along GAMMAS,
# height field four times a cycle, checkpoint every 5 cycles, no CPU cap.
# Output: $ROBOROBO_OUT/loop.  (E0214 restart of f* 0.30, 0.33, 0.38; D0195.)
set -e
# keep the height field four times a cycle (field_recorder.py keeps none unless
# this is set; E0206 and E0214 ran without it)
export SEQUEL_FIELD_FRAMES="${SEQUEL_FIELD_FRAMES:-0,8,16,24}"
f="$1"; g="$2"; src="$3"
out="${ROBOROBO_OUT:-/tmp}/loop"
uv run python tools/l0016_jump_start.py "$src" "$out" --gamma "${g%%,*}" --fstar "$f"
exec uv run python tools/ramp.py . "$out" \
  --dim 3 --fstar "$f" --N 60000 --L 100 --seed 1 \
  --gammas "$g" --first-hold 100 --hold 25 \
  --max-cpu-hours-per-step 100000 --keep-checkpoints-every 0.5 \
  --checkpoint-every 5 --wrapper field_recorder.py

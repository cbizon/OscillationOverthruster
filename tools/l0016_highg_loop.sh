#!/bin/bash
# l0016_highg_loop.sh FSTAR GAMMAS
# One high-Gamma loop of the baseline engine (this repository's own granular/,
# unmodified, friction on), for Hatteras via program submit (E0206).
# 3D, N 60000, L 100 D (depth 5.42 layers, as E0073), seed 1, the engine's default start at the
# first Gamma held 100 cycles so a pattern can form, then 25 cycles a step
# along GAMMAS; height field recorded four times a cycle (field_recorder.py).
# No CPU cap (BRIEF: Hatteras jobs run until they answer); stops at the first
# step that does not complete.  Output: $ROBOROBO_OUT/loop.
set -e
# keep the height field four times a cycle (field_recorder.py keeps none unless
# this is set; E0206 and E0214 ran without it)
export SEQUEL_FIELD_FRAMES="${SEQUEL_FIELD_FRAMES:-0,8,16,24}"
f="$1"; g="$2"
exec uv run python tools/ramp.py . "${ROBOROBO_OUT:-/tmp}/loop" \
  --dim 3 --fstar "$f" --N 60000 --L 100 --seed 1 \
  --gammas "$g" --first-hold 100 --hold 25 \
  --max-cpu-hours-per-step 100000 --keep-checkpoints-every 0.5 \
  --checkpoint-every 5 --wrapper field_recorder.py

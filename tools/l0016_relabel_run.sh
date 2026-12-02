#!/bin/bash
# l0016_relabel_run.sh FSTAR GAMMA SOURCE_CHECKPOINT [CYCLES]
# E0215: continue one stored high-Gamma state of the baseline engine (this
# repository's granular/, unmodified, friction on) for CYCLES (default 25)
# more cycles at the SAME Gamma, keeping the height field four times a cycle,
# so the period and shape tool (tools/l0014_period.py) can label it.
# E0206 and E0214 kept no height fields (SEQUEL_FIELD_FRAMES was unset and
# tools/field_recorder.py then keeps none, whatever its docstring says).
# Source: a whole-step-end checkpoint of an E0206 loop (--input).
# Output: $ROBOROBO_OUT/loop/step-000-gGAMMA/ (fields.npz with field arrays).
set -e
f="$1"; g="$2"; src="$3"; n="${4:-25}"
export SEQUEL_FIELD_FRAMES=0,8,16,24
out="${ROBOROBO_OUT:-/tmp}/loop"
uv run python tools/l0016_jump_start.py "$src" "$out" --gamma "$g" --fstar "$f"
exec uv run python tools/ramp.py . "$out" \
  --dim 3 --fstar "$f" --N 60000 --L 100 --seed 1 \
  --gammas "$g" --first-hold "$n" --hold "$n" \
  --max-cpu-hours-per-step 100000 \
  --checkpoint-every 5 --wrapper field_recorder.py

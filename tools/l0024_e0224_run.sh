#!/bin/bash
# E0224: continue every settled run of the two-state study (E0175) from its
# cycle-120 checkpoint for two cycles (to cycle 122), recording every sphere's
# position at the 32 frames per cycle the scripts already record.
#
# usage: tools/l0024_e0224_run.sh LABEL CODE SEED FETCHED_RUN_DIR
#   CODE is engine or grapenuts; FETCHED_RUN_DIR holds checkpoint.npz,
#   quantities.npz, audit.json, summary.json from the run's artifact.
set -euo pipefail
LABEL=$1; CODE=$2; SEED=$3; SRC=$4
REPO=$HOME/Projects/experiments/sequel.L0024
OUT=$HOME/Projects/experiments/sequel-data/runs/E0224/$LABEL
GN=$HOME/Projects/experiments/sequel-data/worktrees/grapenuts-ce
mkdir -p "$OUT"
rm -rf "$OUT/run"; cp -r "$SRC" "$OUT/run"
export OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
COMMON="--dim 2 --gamma 3.5 --fstar 0.3 --N 1000 --L 100 --depth 10 --seed $SEED --cycles 122 --checkpoint-every 5 --max-cpu-hours 1e9 --outdir $OUT/run --resume"
if [ "$CODE" = engine ]; then
  cd "$REPO"
  uv run python tools/l0024_record_positions.py --script referee/long_contact.py \
    --engine . $COMMON > "$OUT/log.txt" 2>&1
else
  cd "$GN"
  uv run python "$REPO/tools/l0024_record_positions.py" --script scripts/sequel_long_contact.py \
    --bulk "$REPO/referee/bulk.py" $COMMON --mode tc --stiffness 1e8 --steps-per-contact 20 \
    > "$OUT/log.txt" 2>&1
fi

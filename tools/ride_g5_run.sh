#!/bin/bash
# Local ride runs in sequence (tools/lc_counters.py wrapping referee/long_contact.py; 2D, L 100,
# N 100 x depth, seed 1, 120 cycles, 0.4 CPU-h cap as E0222/E0237; bounce and wedge capture on).
# usage: ride_g5_run.sh EXP WORKTREE PINCH NZ "G F D" ["G F D" ...]
#   WORKTREE: folder name under sequel-data/worktrees; PINCH: SEQUEL_PINCH_MERGE (ignored by
#   engines without it); NZ: SEQUEL_CAPTURE_NZ.
# Output in sequel-data/runs/EXP/p<PINCH>_nz<NZ>_g<G>_f<F>_d<D>/ (log next to it). An existing
# output folder is skipped (runs are short, not resumed). No caffeinate on this Linux machine.
set -u
X=$1; WT=$2; PM=$3; NZ=$4; shift 4
R=~/Projects/experiments/sequel-data/runs/$X
mkdir -p $R
cd ~/Projects/experiments/sequel.L0019
for c in "$@"; do
  set -- $c; G=$1; F=$2; D=$3
  N=$(python3 -c "print(int(100*$D))")
  OUT=$R/p${PM}_nz${NZ}_g${G}_f${F}_d${D}
  [ -e $OUT ] && continue
  SEQUEL_V_CAPTURE=1e-4 SEQUEL_CAPTURE_NZ=$NZ SEQUEL_CLUSTER_BOUNCE=1 SEQUEL_WEDGE_CAPTURE=1 \
    SEQUEL_PINCH_MERGE=$PM OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 \
    nice -n 10 uv run python tools/lc_counters.py \
    --engine ~/Projects/experiments/sequel-data/worktrees/$WT --dim 2 --gamma $G --fstar $F \
    --N $N --L 100 --depth $D --seed 1 --cycles 120 --max-cpu-hours 0.4 --outdir $OUT \
    > $OUT.log 2>&1
done

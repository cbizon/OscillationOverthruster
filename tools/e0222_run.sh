#!/bin/bash
# E0222: one local ride v2.5 run.  usage: e0222_run.sh BOUNCE GAMMA FSTAR DEPTH
# Engine: worktree sequel-data/worktrees/ride-bounce (method/ride-bounce).  No caffeinate on this
# Linux machine (it does not sleep).
# Output in sequel-data/runs/E0222/b<BOUNCE>_g<G>_f<F>_d<D>/ (log next to it).
set -u
B=$1; G=$2; F=$3; D=$4
N=$(python3 -c "print(int(100*$D))")
R=~/Projects/experiments/sequel-data/runs/E0222
OUT=$R/b${B}_g${G}_f${F}_d${D}
cd ~/Projects/experiments/sequel.L0019
SEQUEL_V_CAPTURE=1e-4 SEQUEL_CAPTURE_NZ=0.5 SEQUEL_CLUSTER_BOUNCE=$B OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 \
  nice -n 10 uv run python tools/lc_counters.py \
  --engine ~/Projects/experiments/sequel-data/worktrees/ride-bounce --dim 2 --gamma $G --fstar $F \
  --N $N --L 100 --depth $D --seed 1 --cycles 120 --max-cpu-hours 0.4 --outdir $OUT \
  > $OUT.log 2>&1

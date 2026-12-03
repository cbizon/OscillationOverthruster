#!/bin/bash
# E0237: local ride v2.6 runs, run in sequence.  usage: e0237_run.sh WEDGE NZ "G F D" ["G F D" ...]
# Engine: worktree sequel-data/worktrees/ride-wedge (method/ride-wedge).  No caffeinate on this
# Linux machine (it does not sleep).
# Output in sequel-data/runs/E0237/w<WEDGE>_nz<NZ>_g<G>_f<F>_d<D>/ (log next to it).
set -u
W=$1; NZ=$2; shift 2
R=~/Projects/experiments/sequel-data/runs/E0237
mkdir -p $R
cd ~/Projects/experiments/sequel.L0019
for c in "$@"; do
  set -- $c; G=$1; F=$2; D=$3
  N=$(python3 -c "print(int(100*$D))")
  OUT=$R/w${W}_nz${NZ}_g${G}_f${F}_d${D}
  [ -e $OUT ] && continue    # done or started before: runs are short, not resumed
  SEQUEL_V_CAPTURE=1e-4 SEQUEL_CAPTURE_NZ=$NZ SEQUEL_CLUSTER_BOUNCE=1 SEQUEL_WEDGE_CAPTURE=$W \
    OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1 \
    nice -n 10 uv run python tools/lc_counters.py \
    --engine ~/Projects/experiments/sequel-data/worktrees/ride-wedge --dim 2 --gamma $G --fstar $F \
    --N $N --L 100 --depth $D --seed 1 --cycles 120 --max-cpu-hours 0.4 --outdir $OUT \
    > $OUT.log 2>&1
done

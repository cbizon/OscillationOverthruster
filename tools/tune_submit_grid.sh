#!/bin/bash
# L0020 tuning: submit grapenuts (branch tune) at one setting over the
# referee's grid: the twelve 2D conditions (L 100, N = 100 x depth) and the
# 3D Gamma 5, f* 0.44 case (N 2400, L 20), 120 cycles, for the seeds given.
#
#   tools/tune_submit_grid.sh EXPERIMENT STIFFNESS STEPS "SEEDS" MAXCPU_H [TIME] [only-2d|only-3d]
set -euo pipefail
E=$1; K=$2; S=$3; SEEDS=$4; MAXH=$5; TIME=${6:-2-00:00:00}; WHICH=${7:-all}
P="uv run --project $HOME/Projects/experiments/research-programs program"
TREE="grapenuts=$HOME/Projects/experiments/sequel-data/grapenuts:tune"
conds=()
if [ "$WHICH" != only-3d ]; then
  for g in 3.5 5; do for f in 0.3 0.5; do for d in 5 10 15; do
    conds+=("--dim 2 --gamma $g --fstar $f --N $((100 * d)) --L 100 --depth $d"); done; done; done
fi
if [ "$WHICH" != only-2d ]; then
  conds+=("--dim 3 --gamma 5 --fstar 0.44 --N 2400 --L 20")
fi
for seed in $SEEDS; do
  for c in "${conds[@]}"; do
    $P submit --host hatteras --experiment "$E" --time "$TIME" --mem 4G --cpus 1 --tree "$TREE" -- \
      bash -c "export OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; B=\$PWD/referee/bulk.py; cd ../grapenuts && uv run python scripts/sequel_long_contact.py --bulk \$B $c --seed $seed --mode tc --stiffness $K --steps-per-contact $S --cycles 120 --checkpoint-every 5 --max-cpu-hours $MAXH --outdir \"\$ROBOROBO_OUT/run\"" 2>&1 | tail -1
  done
done

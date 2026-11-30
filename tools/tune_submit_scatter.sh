#!/bin/bash
# L0020, E0184: seed scatter at Gamma 3.5, f* 0.5, depth 5 (2D, N 500, L 100),
# 120 cycles per run, one job per code/setting looping over seeds; outputs
# $ROBOROBO_OUT/run_s<seed>. Judged by tools/tune_scatter.py.
#
#   tools/tune_submit_scatter.sh EXPERIMENT engine "SEEDS"
#   tools/tune_submit_scatter.sh EXPERIMENT STIFFNESS STEPS "SEEDS"
set -euo pipefail
E=$1
P="uv run --project $HOME/Projects/experiments/research-programs program"
C="--dim 2 --gamma 3.5 --fstar 0.5 --N 500 --L 100 --depth 5"
if [ "$2" = engine ]; then
  SEEDS=$3
  $P submit --host hatteras --experiment "$E" --time 6:00:00 --mem 4G --cpus 1 -- \
    bash -c "for s in $SEEDS; do uv run python referee/long_contact.py --engine . $C --seed \$s --cycles 120 --max-cpu-hours 3 --outdir \"\$ROBOROBO_OUT/run_s\$s\"; done" 2>&1 | tail -1
else
  K=$2; S=$3; SEEDS=$4
  TREE="grapenuts=$HOME/Projects/experiments/sequel-data/grapenuts:tune"
  $P submit --host hatteras --experiment "$E" --time 12:00:00 --mem 4G --cpus 1 --tree "$TREE" -- \
    bash -c "export OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1; B=\$PWD/referee/bulk.py; cd ../grapenuts && for s in $SEEDS; do uv run python scripts/sequel_long_contact.py --bulk \$B $C --seed \$s --mode tc --stiffness $K --steps-per-contact $S --cycles 120 --checkpoint-every 5 --max-cpu-hours 1e9 --outdir \"\$ROBOROBO_OUT/run_s\$s\"; done" 2>&1 | tail -1
fi

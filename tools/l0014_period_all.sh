#!/bin/bash
# E0186: run tools/l0014_period.py on every step of the fast pass
# without friction (E0060, artifact A0057), one loop folder at a time (each
# fetch replaces the last). Output: $OUT/f<f*>-<chunk>.json and .npz, merged
# later by tools/l0014_period_collect.py.
set -e
REPO=$(cd "$(dirname "$0")/.." && pwd)
OUT=${1:-$HOME/Projects/experiments/sequel-data/runs/E0186/period}
ART=${2:-A0057}      # artifact holding the loops
PFX=${3:-mu0}        # loop folder prefix: mu0 (friction off), main (baseline)
MAN=${4:-$ART-2}     # manifest file name in ledger/manifests
mkdir -p "$OUT"
FETCH=$HOME/Projects/experiments/sequel-data/tmp/fetch/$ART
SCR=$HOME/Projects/experiments/sequel-data/tmp/l0014-$ART
mkdir -p "$SCR"
for f in 0.27 0.30 0.33 0.38 0.44 0.50 0.57 0.65 0.74 0.84; do
  uv run --project $HOME/Projects/experiments/research-programs program fetch --max-mb 500 $ART:$PFX-3d-f$f | tail -1
  # the fetch lands at $FETCH/<loop>/<loop>; move it out of the shared fetch
  # folder at once (other lines fetch and clean there too)
  # wait for the copy to land and stop growing
  prev=-1
  for i in $(seq 1 120); do
    now=$(du -sb "$FETCH/$PFX-3d-f$f" 2>/dev/null | cut -f1); now=${now:-0}
    [ "$now" -gt 0 ] && [ "$now" = "$prev" ] && break
    prev=$now; sleep 3
  done
  SRC=$(dirname "$(find "$FETCH/$PFX-3d-f$f" -type d -name 'step-000-*' | head -1)")
  D=$SCR/$PFX-3d-f$f
  rm -rf "$D"; mv "$SRC" "$D"
  ls -d $D/step-*/ | xargs -n 1 basename > "$OUT/f$f.list"
  split -n l/8 -d "$OUT/f$f.list" "$OUT/f$f.chunk."
  for c in "$OUT"/f$f.chunk.*; do
    n=${c##*.}
    args=$(sed "s|.*|&=$D/&|" "$c")
    (cd "$REPO" && nice -n 10 uv run python tools/l0014_period.py "$OUT/f$f-$n.json" "$OUT/f$f-$n.npz" "$REPO/ledger/manifests/$MAN.tsv" "$PFX-3d-f$f" $args > "$OUT/f$f-$n.log" 2>&1) &
  done
  wait
  rm -f "$OUT"/f$f.chunk.*
  rm -rf "$D"
done

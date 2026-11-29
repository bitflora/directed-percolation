#!/bin/sh
# R2 and mu20 with the non-physical singularities fixed (nonphys.py fix), at
# 196-220 terms, for comparison with the unbiased gate rows (F17, F18).
# Points from nonphys.py locate on the 220-term series (bond220_nonphys_loc_*.json):
#   A = -0.226098 + 0.439912i  (all six series; spread 2e-6 in mu02; Jensen's pair)
#   B = +0.009980 + 0.474939i  (all six series; spread 1e-4)
#   C = +0.13925  + 0.45116i   (all six series; spread 1e-3, the nearest to 0)
cd "$(dirname "$0")/.."
PY=${PY:-analysis/.venv/Scripts/python}
S=results/series/bond220.json; K=bond_220; A=results/analysis; L=results/logs
PA="(-0.226098+0.439912j)"; PB="(0.009980+0.474939j)"; PC="(0.13925+0.45116j)"
TT="196 200 206 211 216 220"
for n in R2 mu20; do
  "$PY" analysis/nonphys.py fix $S $K --names $n --terms $TT --points $PA -o $A/bond220_fixA_$n.json > $L/fixA_$n.log 2>&1 &
  "$PY" analysis/nonphys.py fix $S $K --names $n --terms $TT --points $PA $PB -o $A/bond220_fixAB_$n.json > $L/fixAB_$n.log 2>&1 &
  "$PY" analysis/nonphys.py fix $S $K --names $n --terms $TT --points $PA $PB $PC -o $A/bond220_fixABC_$n.json > $L/fixABC_$n.log 2>&1 &
done
wait
echo "fix done $(date)"

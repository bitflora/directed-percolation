#!/bin/sh
# F16 analyses at 120, 125 and 130 terms on the order-130 wall series (run in parallel).
cd "$(dirname "$0")/.."
PY=${PY:-analysis/.venv/Scripts/python}
S=results/series/wall130.json; K=bond_wall_130; A=results/analysis; L=results/logs
"$PY" analysis/wall_analysis.py $S $K --terms 120 125 130 --names T S Rt Rx --K 2 3 \
  --Lmax 9 --Lstep 3 --mstep 2 --xc 0.64470018 0.644700185 0.64470019 \
  -o $A/wall130_biased.json > $L/wall130_biased.log 2>&1 &
"$PY" analysis/wall_analysis.py $S $K --terms 120 125 130 --names T S --K 1 2 3 4 \
  --Lmax 12 --Lstep 2 --xc 0.644700185 \
  -o $A/wall130_biased_robust.json > $L/wall130_robust.log 2>&1 &
"$PY" analysis/wall_analysis.py $S $K --terms 120 125 130 --names T S Rt Rx --K 2 3 \
  -o $A/wall130_unbiased.json > $L/wall130_unbiased.log 2>&1 &
wait
echo "all done $(date)"

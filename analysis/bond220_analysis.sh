#!/bin/sh
# Unbiased and biased analyses of the order-220 bond series, with the same
# settings as F17 (bond200_analysis.sh), so the rows extend that table. The
# 161-200-term rows are identical on the 220-term series (same coefficients,
# same settings), so only 206, 211, 216 and 220 are new; the report pools
# them with the bond200 rows.
cd "$(dirname "$0")/.."
PY=${PY:-analysis/.venv/Scripts/python}
S=results/series/bond220.json; K=bond_220; A=results/analysis; L=results/logs
for T in 206 211 216 220; do
  "$PY" analysis/gate.py $S $K --terms $T -o $A/bond220_gate_$T.json > $L/gate220_$T.log 2>&1 &
done
TGT="gamma=2.277730 nu_par=1.733847 gamma+2nu_perp=4.471425"
"$PY" analysis/biased_scan.py $S $K --xc 0.64470018 0.64470019 3 --names S R1 \
  --target $TGT -o $A/bond220_biased.json > $L/biased220.log 2>&1 &
"$PY" analysis/biased_scan.py $S $K --xc 0.64470018 0.64470019 3 --names R2 mu20 \
  --target $TGT -o $A/bond220_biased_x.json > $L/biased220x.log 2>&1 &
wait
"$PY" analysis/gate_report.py $A/bond200_gate_*.json $A/bond220_gate_*.json \
  -o $A/bond220_gate_report.md > $L/gate220_report.log 2>&1
echo "all done $(date)"

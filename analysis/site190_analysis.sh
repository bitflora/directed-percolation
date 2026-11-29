#!/bin/sh
# Unbiased and biased analyses of the order-190 site series, with the F13
# settings (K = 2 and 3, L = 0-10 step 2, span 10), so the rows extend the
# site158 table. Rows up to 158 are unchanged on the longer series, so only
# 166, 174, 182 and 190 are new; the report pools them with site158_gate.json.
#
# Biased scans: same x_c grid as F13. The crossings are located at the F18
# bond exponents (gamma, nu_par, 2 nu_perp, gamma + 2 nu_perp); the J99
# crossings can be read off the same scan.
cd "$(dirname "$0")/.."
PY=${PY:-analysis/.venv/Scripts/python}
S=results/series/site190.json; K=site_190; A=results/analysis; L=results/logs
for T in 166 174 182 190; do
  "$PY" analysis/gate.py $S $K --terms $T -o $A/site190_gate_$T.json > $L/site190_gate_$T.log 2>&1 &
done
TGT="gamma=2.277732 nu_par=1.733850 2nu_perp=2.193698 gamma+2nu_perp=4.471430"
"$PY" analysis/biased_scan.py $S $K --xc 0.70548505 0.7054854 8 --names S R1 \
  --target $TGT -o $A/site190_biased.json > $L/site190_biased.log 2>&1 &
"$PY" analysis/biased_scan.py $S $K --xc 0.70548505 0.7054854 8 --names R2 mu20 \
  --target $TGT -o $A/site190_biased_x.json > $L/site190_biased_x.log 2>&1 &
wait
"$PY" analysis/gate_report.py $A/site158_gate.json $A/site190_gate_*.json \
  -o $A/site190_gate_report.md > $L/site190_gate_report.log 2>&1
echo "all done $(date)"

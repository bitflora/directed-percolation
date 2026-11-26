#!/bin/sh
# F17 analyses on the order-200 bond series, with the same settings as F11/F12
# at 171 terms. Unbiased differential approximants (gate.py, K = 2 and 3, all
# six series) at 161, 166, ..., 196 and 200 terms, one process per length;
# then biased scans at p_c = 0.64470018, 0.644700185, 0.64470019 with crossings
# against Jensen's 1999 exponents; then the pooled report including the
# 161-171-term rows recomputed with these settings, so all rows compare.
cd "$(dirname "$0")/.."
PY=${PY:-analysis/.venv/Scripts/python}
S=results/series/bond200.json; K=bond_200; A=results/analysis; L=results/logs
for T in 161 166 171 176 181 186 191 196 200; do
  "$PY" analysis/gate.py $S $K --terms $T -o $A/bond200_gate_$T.json > $L/gate200_$T.log 2>&1 &
done
TGT="gamma=2.277730 nu_par=1.733847 gamma+2nu_perp=4.471425"
"$PY" analysis/biased_scan.py $S $K --xc 0.64470018 0.64470019 3 --names S R1 \
  --target $TGT -o $A/bond200_biased.json > $L/biased200.log 2>&1 &
"$PY" analysis/biased_scan.py $S $K --xc 0.64470018 0.64470019 3 --names R2 mu20 \
  --target $TGT -o $A/bond200_biased_x.json > $L/biased200x.log 2>&1 &
wait
"$PY" analysis/gate_report.py $A/bond200_gate_*.json \
  -o $A/bond200_gate_report.md > $L/gate200_report.log 2>&1
echo "all done $(date)"

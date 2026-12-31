#!/bin/sh
# R2 and mu20 after the change of variable z = x / (1 + b x) (nonphys.py
# conformal), b = 1 and 2, at 200 and 220 terms. With b = 2 the pairs A, B and C
# (bond220_nonphys.sh) move outside |z_c|, so x_c becomes the dominant
# singularity in z. Rerun in F40 with the 1200-bit retry of da.py.
cd "$(dirname "$0")/.."
PY=${PY:-analysis/.venv/Scripts/python}
export DA_WORKERS=${DA_WORKERS:-10}
S=results/series/bond220.json; K=bond_220; A=results/analysis; L=results/logs
for n in R2 mu20; do for b in 1 2; do
  "$PY" analysis/nonphys.py conformal $S $K --names $n --terms 200 220 --b $b -o $A/bond220_conf_b${b}_$n.json > $L/conf_b${b}_$n.log 2>&1 || exit 1
done; done
echo "conformal done $(date)"

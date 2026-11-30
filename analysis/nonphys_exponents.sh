#!/bin/sh
# Exponents at the non-physical singularities (F21), one process per series.
cd "$(dirname "$0")"
PY=.venv/Scripts/python
OUT=../results/analysis
for name in S mu01 mu02 mu20 R1 R2; do
  $PY nonphys_exponents.py ../results/series/bond220.json bond_220 --lattice bond \
    --terms 180 200 220 --names $name --mstep 1 -o $OUT/bond220_nonphys_exp_$name.json \
    > $OUT/bond220_nonphys_exp_$name.log 2>&1 &
  $PY nonphys_exponents.py ../results/series/site190.json site_190 --lattice site \
    --terms 150 170 190 --names $name --mstep 1 -o $OUT/site190_nonphys_exp_$name.json \
    > $OUT/site190_nonphys_exp_$name.log 2>&1 &
done
wait
echo done

#!/bin/sh
# Exponents at the non-physical singularities (F21, rerun in F41): the two
# lattices side by side, DA_WORKERS processes each.
cd "$(dirname "$0")"
PY=${PY:-.venv/Scripts/python}
export DA_WORKERS=${DA_WORKERS:-10}
OUT=../results/analysis
run() {  # lattice file-stem key terms
  for name in S mu01 mu02 mu20 R1 R2; do
    "$PY" nonphys_exponents.py ../results/series/$2.json $3 --lattice $1 \
      --terms $4 --names $name --mstep 1 -o $OUT/$2_nonphys_exp_$name.json \
      > ../results/logs/$2_nonphys_exp_$name.log 2>&1 || echo "FAILED $2 $name"
  done
}
run bond bond220 bond_220 "180 200 220" &
run site site190 site_190 "150 170 190" &
wait
echo done

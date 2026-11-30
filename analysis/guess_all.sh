#!/bin/sh
# Linear ODE, algebraic and D-algebraic exclusions for every verified long series (F22).
cd "$(dirname "$0")"
PY=.venv/Scripts/python
OUT=../results/analysis
$PY guess.py selftest > $OUT/guess_selftest.txt || exit 1
for spec in "bond220 bond_220 S mu01 mu02 mu20" "site190 site_190 S mu01 mu02 mu20" \
            "wall130 bond_wall_130 T S mx1 mx2 mt1 mt2"; do
  set -- $spec
  f=$1; key=$2; shift 2
  $PY guess.py linear    ../results/series/$f.json $key "$@" --kmax 110 -o $OUT/guess_${f}_linear.json > $OUT/guess_${f}_linear.txt &
  $PY guess.py linear    ../results/series/$f.json $key "$@" --kmax 110 --inhom -o $OUT/guess_${f}_inhom.json > $OUT/guess_${f}_inhom.txt &
  $PY guess.py algebraic ../results/series/$f.json $key "$@" --rmax 110 -o $OUT/guess_${f}_algebraic.json > $OUT/guess_${f}_algebraic.txt &
  $PY guess.py dalg      ../results/series/$f.json $key "$@" --kmax 20 --gmax 8 -o $OUT/guess_${f}_dalg.json > $OUT/guess_${f}_dalg.txt &
done
wait
grep -l CANDIDATE $OUT/guess_*.txt || echo "no candidates"

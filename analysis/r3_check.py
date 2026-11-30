"""Second estimator of 2 nu_perp: R3 = mu20 / S ~ (pc - p)^-(2 nu_perp).

R2 = mu20 mu02 / mu01^2 and R3 = mu20 / S share the leading singularity but
have different confluent-correction amplitudes (R3's corrections come from
S and mu20, R2's from mu20, mu01 and mu02). If the downward drift of the R2
2 nu_perp and its high critical point (F17, F18) come from the ratio's own
structure, R3 should not share them.

  unbiased: K = 2 and 3, L = 0-10 step 2, span 10 (gate.py settings)
  biased:   K = 2 at fixed x_c, same approximant set as biased_scan.py

Usage:
  python r3_check.py results/series/bond220.json bond_220 --terms 200 211 220 \
      --xc 0.64470018 0.644700185 0.64470019 -o results/analysis/bond220_r3.json
"""
import argparse
import json
import sys
import time
from fractions import Fraction

import numpy as np

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import da  # noqa: E402
from gate import series_div  # noqa: E402
from series_input import load_record  # noqa: E402


def r3(ser, T):
    """mu20 / S to T + 1 terms (both start at p^0)."""
    return series_div(ser["mu20"][:T + 1], ser["S"][:T + 1], T + 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("series_json")
    ap.add_argument("key")
    ap.add_argument("--terms", type=int, nargs="+", required=True)
    ap.add_argument("--xc", nargs="*", default=[])
    ap.add_argument("--guess", type=float, default=0.6447)
    ap.add_argument("-o")
    a = ap.parse_args()
    ser = load_record(a.series_json, a.key)
    out = []
    for T in a.terms:
        s = r3(ser, T)
        Tn = len(s)
        for K in (2, 3):
            t0 = time.time()
            ests = da.ensemble(s, K, range(0, 11, 2), range(Tn - 10, Tn + 1), a.guess,
                               defect_radius=0.002)
            summ = da.summarize(ests, f"R3 K={K} T={T}")
            if summ:
                summ.update({"series": "R3", "K": K, "terms": T, "quantity": "2nu_perp",
                             "kind": "unbiased", "seconds": round(time.time() - t0, 1)})
                out.append(summ)
                print(json.dumps(summ), flush=True)
    if a.xc:
        T = max(a.terms)
        s = r3(ser, T)
        Tn = len(s)
        grid = [Fraction(x) for x in a.xc]
        ens = da.biased_ensembles(s, 2, range(0, 11, 2), range(Tn - 10, Tn + 1), grid)
        for xc, v in zip(grid, ens):
            rec = {"series": "R3", "kind": "biased", "terms": T, "xc": float(xc),
                   "exponent": float(np.median(v)) if v else None,
                   "spread": float((np.quantile(v, 0.84) - np.quantile(v, 0.16)) / 2) if v else None,
                   "approximants": len(v)}
            out.append(rec)
            print(json.dumps(rec), flush=True)
    if a.o:
        json.dump(out, open(a.o, "w"), indent=1)


if __name__ == "__main__":
    main()

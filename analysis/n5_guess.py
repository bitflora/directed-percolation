"""F30: guess linear recurrences for N_5(L) modulo a 62-bit prime.

Values N_5(L) mod p for L <= LMAX from walk_toeplitz (cached). For each order r,
the minimal degree D such that sum_{i<=r} P_i(L) N(L+i) = 0 (deg P_i <= D) has a
solution on all available rows (with at least 30 rows to spare).

Usage: python analysis/n5_guess.py LMAX RMIN RMAX
"""
import json
import os
import sys

import flint

import walk_toeplitz as W

HERE = os.path.dirname(os.path.abspath(__file__))
P = W.PRIMES[0]


def values(d, Lmax):
    path = os.path.join(HERE, "..", "results", "analysis", f"n{d}_mod_p0_{Lmax}.json")
    if os.path.exists(path):
        return json.load(open(path))["N"]
    v = W.values_mod(d, Lmax, P)
    json.dump({"d": d, "p": P, "N": v}, open(path, "w"))
    return v


def nullity(N, r, D):
    m = (r + 1) * (D + 1)
    rows = len(N) - r
    if rows < m + 30:
        return None
    A = flint.nmod_mat([[pow(L, j, P) * N[L + i] % P for i in range(r + 1) for j in range(D + 1)]
                        for L in range(rows)], P)
    return m - A.rank()


def main():
    Lmax, rmin, rmax = map(int, sys.argv[1:4])
    N = values(5, Lmax)
    for r in range(rmin, rmax + 1):
        lo, hi = 0, (len(N) - r - 30) // (r + 1) - 1  # hi: largest testable D
        if hi < 0 or not nullity(N, r, hi):
            print(f"order {r}: none with D <= {hi}", flush=True)
            continue
        while lo < hi:
            mid = (lo + hi) // 2
            if nullity(N, r, mid):
                hi = mid
            else:
                lo = mid + 1
        print(f"order {r}: minimal degree {lo}, nullity {nullity(N, r, lo)}, "
              f"unknowns {(r + 1) * (lo + 1)}", flush=True)


if __name__ == "__main__":
    main()

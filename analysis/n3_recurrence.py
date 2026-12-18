"""F27: a linear recurrence for the d = 3 plateau walk count N_3(L) (guessed, not proved).

1. Exact N_3(L) for L <= 400 from the walk recursion (F25).
2. Search for sum_{i<=r} P_i(L) N(L+i) = 0 with deg P_i <= D, modulo a 62-bit prime;
   the smallest order found is r = 6 with D = 7, unique up to scale.
3. Exact integer coefficients from the fmpz nullspace, checked on all L <= 394.
4. Characteristic polynomial (leading coefficients), and N_3 extended to L = 4000
   by the recurrence (exact division is checked at every step).

Writes results/analysis/n3_recurrence.json.
Usage: python analysis/n3_recurrence.py
"""
import json
import os
from math import gcd

import flint
import sympy as sp

from aniso_multiplicity import scan

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "..", "results", "analysis", "n3_recurrence.json")
P62 = 4611686018427387847


def rows(N, r, D, M):
    return [[L ** j * N[L + i] for i in range(r + 1) for j in range(D + 1)] for L in range(M)]


def main():
    N = scan(3, 400)
    shapes = []
    for r in range(1, 12):
        for D in range(0, 40):
            m = (r + 1) * (D + 1)
            if m + 20 + r > len(N):
                break
            A = flint.nmod_mat([[x % P62 for x in row] for row in rows(N, r, D, m + 20)], P62)
            if m - A.rank() > 0:
                shapes.append((r, D))
                print(f"order {r}: minimal degree {D}", flush=True)
                break
    r, D = shapes[0]
    m = (r + 1) * (D + 1)
    X, nullity = flint.fmpz_mat(rows(N, r, D, len(N) - r)).nullspace()
    assert nullity == 1
    v = [int(X[k, 0]) for k in range(m)]
    g = 0
    for x in v:
        g = gcd(g, x)
    v = [x // g for x in v]
    if v[-1] > 0:
        v = [-x for x in v]

    def P(i, L):
        return sum(v[i * (D + 1) + j] * L ** j for j in range(D + 1))

    assert all(sum(P(i, L) * N[L + i] for i in range(r + 1)) == 0 for L in range(len(N) - r))
    Ls, x = sp.symbols("L x")
    polys = [sp.factor(sum(v[i * (D + 1) + j] * Ls ** j for j in range(D + 1))) for i in range(r + 1)]
    char = sp.factor(sum(v[i * (D + 1) + D] * x ** i for i in range(r + 1)))
    for i, q in enumerate(polys):
        print(f"P_{i}(L) = {q}")
    print("characteristic polynomial:", char)
    # extend by the recurrence
    E = list(N)
    for L in range(len(N) - r, 4001 - r):
        s = sum(P(i, L) * E[L + i] for i in range(r))
        assert s % P(r, L) == 0
        E.append(-s // P(r, L))
    zeros = [L for L, val in enumerate(E) if val == 0]
    print(f"N_3(L) from the recurrence, L <= 4000: zeros {zeros}")
    json.dump({"r": r, "D": D, "coeffs": v, "shapes": shapes, "char": str(char),
               "checked_exact_to": len(N) - 1, "zeros_to_4000": zeros}, open(OUT, "w"), indent=1)


if __name__ == "__main__":
    main()

"""The signed walk of Theorem 2 is the TASEP at negative time (F35).

Walk step M = H - B (H: allowed hops, B: number of blocked particles).
TASEP generator G = H - F (F = d - B: number of free particles).
With sigma = (-1)^(sum of positions), sigma M sigma^-1 = -G - d.

1. Checks M^n = sum_k C(n,k) (-d)^(n-k) (-1)^(k+shifts) G^k from the packed start.
2. Checks that Schuetz's determinant (J. Stat. Phys. 88 (1997) 427, eq. 2.15)
   at t = -z equals the walk's exponential generating function.
All arithmetic is exact.
"""
from collections import defaultdict
from fractions import Fraction as Q
from itertools import combinations, permutations
from math import comb, factorial


def powers(d, L, kind):
    v = {tuple(range(d)): 1}
    out = [v]
    for _ in range(L):
        new = defaultdict(int)
        for y, c in v.items():
            for j in range(d):
                if j == d - 1 or y[j + 1] > y[j] + 1:
                    t = list(y)
                    t[j] += 1
                    new[tuple(t)] += c
                    if kind == "G":
                        new[y] -= c
                elif kind == "M":
                    new[y] -= c
        v = {k: c for k, c in new.items() if c}
        out.append(v)
    return out


def shifts(y):
    return sum(y) - len(y) * (len(y) - 1) // 2


def check_operator(d, L):
    M, G = powers(d, L, "M"), powers(d, L, "G")
    for n in range(L + 1):
        tot = defaultdict(int)
        for k in range(n + 1):
            for y, c in G[k].items():
                tot[y] += comb(n, k) * (-d) ** (n - k) * (-1) ** (k + shifts(y)) * c
        assert {k: c for k, c in tot.items() if c} == M[n], (d, n)


def binom(k, p):
    return comb(k + p - 1, k) if p > 0 else (-1) ** k * comb(-p, k)


def F(p, n, order):
    """Coefficients in z of e^t F_p(n; t) at t = -z."""
    return [Q(binom(m - n, p) * (-1) ** m, factorial(m)) if m >= n else Q(0)
            for m in range(order + 1)]


def mul(a, b):
    return [sum(a[i] * b[n - i] for i in range(n + 1)) for n in range(len(a))]


def check_determinant(d, L):
    M = powers(d, L, "M")
    count = 0
    for y in combinations(range(-1, d + 4), d):
        D = [Q(0)] * (L + 1)
        for p in permutations(range(d)):
            sign = (-1) ** sum(p[i] > p[j] for i in range(d) for j in range(i + 1, d))
            t = [Q(sign)] + [Q(0)] * L
            for i in range(d):
                t = mul(t, F(p[i] - i, y[p[i]] - i, L))
            D = [u + v for u, v in zip(D, t)]
        for n in range(L + 1):
            assert D[n] * (-1) ** shifts(y) * factorial(n) == M[n].get(y, 0), (d, y, n)
            count += 1
    return count


if __name__ == "__main__":
    for d, L in ((2, 9), (3, 9), (4, 7), (5, 6)):
        check_operator(d, L)
        print(f"d = {d}: operator identity exact for L <= {L}")
    for d, L in ((2, 9), (3, 9), (4, 7)):
        print(f"d = {d}: Schuetz determinant at t = -z exact on {check_determinant(d, L)} coefficients")

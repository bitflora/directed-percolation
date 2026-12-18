"""F26: exact formula and asymptotics for the plateau walk count N_d(L) of F25.

Exact formula (Bethe ansatz -> SU(d) integral -> Schur orthogonality):

    N_d(L) = sum over partitions mu of L with at most d parts of
             (-1)^(L - d mu_d) f^mu dim_GL(d-1)(mu_1 - mu_d, ..., mu_{d-1} - mu_d),

f^mu = number of standard Young tableaux. Asymptotics (central elements of SU(d)):

    N_d(L) ~ K_d L^(-(d^2-1)/2) d^L S_d(L mod d),
    S_d(r) = sum_k omega^(kr) (1 + omega^(-k))^(-d(d-1)),  omega = exp(2 pi i/d).

Usage:
  python analysis/walk_formula.py check      formula == walk recursion (d <= 9)
  python analysis/walk_formula.py S DMAX     S_d(r) for odd d <= DMAX: sign and margin
  python analysis/walk_formula.py asym D L1 L2 ...   N_d(L) L^((d^2-1)/2) / d^L / S_d(L mod d)
"""
import cmath
import math
import sys
from fractions import Fraction
from math import factorial, prod

from aniso_multiplicity import scan


def partitions(n, k, mx=None):
    """Partitions of n into exactly k parts >= 0 (non-increasing)."""
    if mx is None:
        mx = n
    if k == 0:
        if n == 0:
            yield ()
        return
    lo = -(-n // k)  # the largest part is at least ceil(n/k)
    for a in range(min(n, mx), lo - 1, -1):
        for r in partitions(n - a, k - 1, a):
            yield (a,) + r


_FACT = [1]


def fact(n):
    while len(_FACT) <= n:
        _FACT.append(_FACT[-1] * len(_FACT))
    return _FACT[n]


def syt(mu):
    """f^mu via the hook length formula; mu has k parts, trailing zeros allowed."""
    k = len(mu)
    n = sum(mu)
    # f^mu = n! prod_{i<j} (l_i - l_j) / prod_i l_i!, with l_i = mu_i + k - 1 - i
    l = [mu[i] + k - 1 - i for i in range(k)]
    num = prod(l[i] - l[j] for i in range(k) for j in range(i + 1, k))
    return fact(n) * num // prod(fact(x) for x in l)


def dim_gl(lam):
    m = len(lam)
    num = prod(lam[i] - lam[j] + j - i for i in range(m) for j in range(i + 1, m))
    den = prod(j - i for i in range(m) for j in range(i + 1, m))
    return num // den


def N_formula(d, L):
    tot = 0
    for mu in partitions(L, d):
        c = mu[-1]
        tot += (-1) ** (L - d * c) * syt(mu) * dim_gl(tuple(m - c for m in mu[:-1]))
    return tot


def S_norm(d, r):
    """S_d(r) / (2 g(1/2)) for odd d, with g(1/2) = (2 sin(pi/2d))^(-d(d-1)).

    For odd d each term of S_d is real: (1 + omega^-k)^(-d(d-1)) = |2 cos(pi k/d)|^(-d(d-1)).
    """
    D = d * (d - 1)
    s = math.sin(math.pi / (2 * d))
    return sum(math.cos(2 * math.pi * k * r / d) * (s / abs(math.cos(math.pi * k / d))) ** D
               for k in range(d)) / 2


def S(d, r):
    w = cmath.exp(2j * cmath.pi / d)
    return sum(w ** (k * r) * (1 + w ** (-k)) ** (-d * (d - 1)) for k in range(d))


def main():
    mode = sys.argv[1]
    if mode == "check":
        for d in range(2, 10):
            Lm = 16 if d < 6 else 11
            ok = scan(d, Lm) == [N_formula(d, L) for L in range(Lm + 1)]
            print(f"d={d}: formula equals walk recursion for L <= {Lm}: {ok}", flush=True)
            assert ok
    elif mode == "S":
        for d in range(3, int(sys.argv[2]) + 1, 2):
            # S_d(r) = (-1)^r * 2 * sum_{m>0 half-integer} g(m) cos(2 pi m r/d),
            # g(m) = |2 sin(pi m/d)|^(-d(d-1)); compare with the m = 1/2 term
            if d <= 15:  # the complex form agrees and is real
                for r in range(d):
                    v = S(d, r)
                    g = (2 * math.sin(math.pi / (2 * d))) ** (-d * (d - 1))
                    assert abs(v.imag) <= 1e-9 * abs(v.real)
                    assert abs(v.real / (2 * g) - S_norm(d, r)) <= 1e-9 * abs(S_norm(d, r))
            vals = [S_norm(d, r) for r in range(d)]
            signs = "".join("+" if v > 0 else "-" for v in vals)
            pred = "".join("+" if (-1) ** r * math.cos(math.pi * r / d) > 0 else "-" for r in range(d))
            margin = min(abs(v) for v in vals)
            print(f"d={d}: signs by r = {signs} (predicted {pred}), "
                  f"min |S_d(r)| / (2 g(1/2)) = {margin:.6f}, sin(pi/2d) = {math.sin(math.pi / (2 * d)):.6f}",
                  flush=True)
            assert signs == pred
    elif mode == "asym":
        d = int(sys.argv[2])
        for L in map(int, sys.argv[3:]):
            N = N_formula(d, L)
            x = float(Fraction(N, d ** L)) * L ** ((d * d - 1) / 2) / S(d, L % d).real
            print(f"d={d} L={L} (L mod d = {L % d}): sign {'+' if N > 0 else '-'}, "
                  f"N L^((d^2-1)/2) / d^L / S_d = {x:.6g}", flush=True)


if __name__ == "__main__":
    main()

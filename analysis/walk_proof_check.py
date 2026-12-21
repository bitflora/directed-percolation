"""F34: exact check of every step in the proof of the plateau-walk formulas.

Row/column indices i, j = 0..d-1; the walk starts at (0, ..., d-1).
 1. propagator: sum_L P_L(y) z^L/L! = det[psi_ij(y_j)],
    psi_ij(y) = sum_k z^k/k! C(i-j, k-y+i), for every strictly increasing y;
 2. boundary rule: det at (.., a, a, ..) = -det at (.., a, a+1, ..);
 3. term by term in s: det[psi_ij(s+j)] = det[T_{s+j-i}],
    T_s = sum_m (-1)^m C(m+d-2, d-2) z^(m+s)/(m+s)!  (terms with m+s < 0 dropped);
 4. the sum over s >= 0 gives N_d(L); so does the Young-diagram sum.
Run: python analysis/walk_proof_check.py
"""
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import factorial, prod


def binom(a, m):
    """C(a, m) for any integer a, zero for m < 0."""
    if m < 0:
        return 0
    num = 1
    for t in range(m):
        num *= a - t
    return num // factorial(m)


def mul(a, b, n):
    c = [Fr(0)] * (n + 1)
    for i, x in enumerate(a):
        if x:
            for j in range(n + 1 - i):
                c[i + j] += x * b[j]
    return c


def det(M, n):
    d = len(M)
    out = [Fr(0)] * (n + 1)
    for s in permutations(range(d)):
        sg = (-1) ** sum(s[a] > s[b] for a in range(d) for b in range(a + 1, d))
        t = [Fr(sg)] + [Fr(0)] * n
        for i in range(d):
            t = mul(t, M[i][s[i]], n)
            if not any(t):
                break
        out = [x + y for x, y in zip(out, t)]
    return out


def psi(i, j, y, n):
    return [Fr(binom(i - j, k - y + i), factorial(k)) for k in range(n + 1)]


def prop(y, n):
    d = len(y)
    return det([[psi(i, j, y[j], n) for j in range(d)] for i in range(d)], n)


def T(s, d, n):
    c = [Fr(0)] * (n + 1)
    for m in range(max(0, -s), n - s + 1):
        c[m + s] = Fr((-1) ** m * binom(m + d - 2, d - 2), factorial(m + s))
    return c


def walks(d, n):
    layers = [{tuple(range(d)): 1}]
    for _ in range(n):
        new = {}
        for x, w in layers[-1].items():
            for i in range(d):
                if i + 1 < d and x[i + 1] == x[i] + 1:
                    y, v = x, -w
                else:
                    y, v = x[:i] + (x[i] + 1,) + x[i + 1:], w
                new[y] = new.get(y, 0) + v
        layers.append(new)
    return layers


def partitions(n, k, top=None):
    top = n if top is None else top
    if k == 0:
        if n == 0:
            yield ()
        return
    for a in range(min(n, top), -1, -1):
        for r in partitions(n - a, k - 1, a):
            yield (a,) + r


def young(d, L):
    tot = 0
    for mu in partitions(L, d):
        l = [mu[i] + d - 1 - i for i in range(d)]
        f = Fr(factorial(L) * prod(l[i] - l[j] for i in range(d) for j in range(i + 1, d)),
               prod(factorial(a) for a in l))
        nu = [mu[i] - mu[-1] for i in range(d - 1)]
        dim = prod((Fr(nu[i] - nu[j] + j - i, j - i) for i in range(d - 1) for j in range(i + 1, d - 1)),
                   start=Fr(1))
        tot += (-1) ** (L - d * mu[-1]) * f * dim
    return tot


for d, n in ((2, 8), (3, 7), (4, 5), (5, 5)):
    W = walks(d, n)
    ny = 0
    for y in combinations(range(-2, d + n), d):          # includes unreachable y
        g = prop(y, n)
        assert all(g[L] * factorial(L) == W[L].get(y, 0) for L in range(n + 1)), (d, y)
        ny += 1
    nb = 0
    if d <= 4:
        for y in product(range(-1, d + 1), repeat=d):    # arbitrary y, not only ordered
            for j in range(d - 1):
                if y[j] == y[j + 1]:
                    up = y[:j + 1] + (y[j] + 1,) + y[j + 2:]
                    assert [-v for v in prop(y, 4)] == prop(up, 4), (d, y)
                    nb += 1
    E = [Fr(0)] * (n + 1)
    for s in range(-3, n + 1):
        a = prop(tuple(s + j for j in range(d)), n)
        b = det([[T(s + j - i, d, n) for j in range(d)] for i in range(d)], n)
        assert a == b, (d, s)
        assert s >= 0 or not any(a)
        E = [u + v for u, v in zip(E, a)]
    for L in range(n + 1):
        N = sum(w for x, w in W[L].items() if x[-1] - x[0] == d - 1)
        assert E[L] * factorial(L) == N == young(d, L), (d, L)
    print(f"d = {d}: L <= {n}; propagator on {ny} configurations, boundary rule on {nb}, "
          "Toeplitz form for each s, N_d and Young sum: all exact")

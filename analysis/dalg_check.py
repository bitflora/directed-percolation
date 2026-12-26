"""F37: tests of the theorem that S(p, q) and its moments satisfy no algebraic differential
equation in q or p (GitHub issue #5).

moments    M_w(p, q) = sum w(c, t) C(c, t) from the cluster process itself (sets of wet columns,
           no path-union expansion), modulo a prime: [q^(2k-2)] M_w has a pole of order exactly
           1 + deg_t w(k-1, t) at the primitive k-th roots of unity, for k = 2, 3, 4
recurrence step 2 of the criterion, A(n) a_n = -[y^(n+e)] P(y, u_n, u_n', ...), exactly, on
           nonlinear equations whose coefficients depend on x
"""
from fractions import Fraction as Fr

import numpy as np

M = 2 ** 31 - 1
PSI = {1: [1, -1], 2: [1, 1], 3: [1, 1, 1], 4: [1, 0, 1]}
WEIGHTS = {"1": (lambda c, t: 1, 0), "t": (lambda c, t: t, 1), "t^2": (lambda c, t: t * t, 2),
           "(2c-t)^2": (lambda c, t: (2 * c - t) ** 2, 2), "c": (lambda c, t: c, 0),
           "t*(c-1)": (lambda c, t: t * (c - 1), 1)}


def process(n, T):
    """C[c][t] as an array over (q-degree <= n, p-degree <= T), modulo M"""
    sets = 1 << (n + 1)                          # columns 0..n: column c needs q-degree >= c
    ker = {}
    for A in range(1, sets):
        polys = [(0, {(0, 0): 1})]
        for x in range(n + 1):
            s, r = A >> x & 1, (A << 1) >> x & 1
            wet = {(0, 0): {}, (1, 0): {(0, 1): 1}, (0, 1): {(1, 0): 1},
                   (1, 1): {(0, 1): 1, (1, 0): 1, (1, 1): -1}}[s, r]
            dry = {(0, 0): 1}
            for k, v in wet.items():
                dry[k] = -v
            nxt = []
            for B, pol in polys:
                for bit, f in ((0, dry), (1 << x, wet)):
                    o = {}
                    for (i, j), u in pol.items():
                        for (g, h), v in f.items():
                            if i + g <= n:
                                o[i + g, j + h] = o.get((i + g, j + h), 0) + u * v
                    if any(o.values()):
                        nxt.append((B | bit, o))
            polys = nxt
        for B, pol in polys:
            for k, v in pol.items():
                if v and B and k[1] <= T:
                    ker.setdefault(k, np.zeros((sets, sets), np.int64))[B, A] += v
    st = np.zeros((sets, n + 1, T + 1), np.int64)
    st[1, 0, 0] = 1
    member = np.array([[B >> c & 1 for B in range(sets)] for c in range(n + 1)], np.int64)
    out = []
    for t in range(T + n + 1):                   # a path of length t has at least t - n straight bonds
        out.append(np.tensordot(member, st, 1) % M)
        new = np.zeros_like(st)
        for (g, h), K in ker.items():
            new[:, g:, h:] = (new[:, g:, h:] + np.tensordot(K, st[:, :n + 1 - g, :T + 1 - h], 1)) % M
        st = new
    return out


def polynomial(ser, den):
    """ser * den is a polynomial, judged by a vanishing tail; None if the tail is too short"""
    for d, e in den.items():
        for _ in range(e):
            f = PSI[d]
            ser = sum(np.concatenate([np.zeros(i, np.int64), ser[:len(ser) - i]]) * c for i, c in enumerate(f)) % M
    deg = sum(e * (len(PSI[d]) - 1) for d, e in den.items())
    assert len(ser) >= deg + 12
    return not ser[deg:].any()


def moments():
    n, T = 6, 60
    C = process(n, T)
    for name, (w, _) in WEIGHTS.items():
        found = []
        for k in (2, 3, 4):
            m = 2 * k - 2
            ser = sum(w(c, t) * C[t][c, m] % M for t in range(len(C)) for c in range(n + 1)) % M
            den = {d: m + 3 - 2 * d + 2 for d in range(1, m // 2 + 2)}
            assert polynomial(ser, den)
            while den[k] and polynomial(ser, {**den, k: den[k] - 1}):
                den[k] -= 1
            vals = [w(k - 1, t) for t in range(4)]
            deg = -1
            while any(vals):
                vals, deg = [b - a for a, b in zip(vals, vals[1:])], deg + 1
            assert den[k] == deg + 1, (name, k, den[k], deg)
            found.append(den[k])
        print(f"moments: w = {name:9s} pole order of [q^(2k-2)] M_w at the k-th roots, k = 2, 3, 4: {found}")


def recurrence(N=40):
    """f as a list of coefficients at x = x0; P given with its partial derivatives"""
    def mul(a, b, n):
        o = [Fr(0)] * n
        for i, u in enumerate(a[:n]):
            if u:
                for j, v in enumerate(b[:n - i]):
                    o[i + j] += u * v
        return o
    der = lambda a: [i * v for i, v in enumerate(a)][1:] + [Fr(0)]
    for x in (Fr(2, 3), Fr(-5, 7)):
        L = N + 6
        # Riccati f' = 1 + x f^2 + y f, and f f'' - f'^2 - x y f^2 + f f' = 0, solved term by term
        ric = [Fr(1, 3)]
        for m in range(L - 1):
            s = mul(ric, ric, m + 1)[m]
            ric.append(((m == 0) + x * s + (ric[m - 1] if m else 0)) / (m + 1))
        # (log f)' = g with g' = x y - g: f = exp(int g)
        g = [Fr(1, 2)]
        for m in range(L):
            g.append(((x if m == 1 else 0) - g[m]) / (m + 1))
        e = [Fr(1)]
        for m in range(L - 1):
            e.append(mul(g, e, m + 1)[m] / (m + 1))
        y = [Fr(0), Fr(1)] + [Fr(0)] * (L - 2)
        one = [Fr(1)] + [Fr(0)] * (L - 1)
        lin = lambda *ts: [sum(c * a[i] for c, a in ts) for i in range(L)]
        m2 = lambda a, b: mul(a, b, L)
        cases = [("Riccati", ric, 1,
                  lambda f, f1, f2: lin((1, f1), (-1, one), (-x, m2(f, f)), (-1, m2(y, f))),
                  lambda f, f1, f2: [lin((-2 * x, f), (-1, y)), one]),
                 ("second order", e, 2,
                  lambda f, f1, f2: lin((1, m2(f, f2)), (-1, m2(f1, f1)), (-x, m2(y, m2(f, f))), (1, m2(f, f1))),
                  lambda f, f1, f2: [lin((1, f2), (-2 * x, m2(y, f)), (1, f1)), lin((-2, f1), (1, f)), f])]
        for name, f, r, P, ds in cases:
            f1, f2 = der(f), der(der(f))
            assert not any(P(f, f1, f2)[:N])
            s = ds(f, f1, f2)
            v = [next(i for i, c in enumerate(a) if c) for a in s]
            ee = min(v[i] - i for i in range(r + 1))
            I = [i for i in range(r + 1) if v[i] - i == ee]
            cnt = 0
            for n in range(max(2 * r + ee, r) + 1, N - 2):
                A = Fr(0)
                for i in I:
                    t = s[i][v[i]]
                    for k in range(i):
                        t *= n - k
                    A += t
                u = f[:n] + [Fr(0)] * (L - n)
                assert A * f[n] == -P(u, der(u), der(der(u)))[n + ee]
                cnt += 1
            print(f"recurrence: {name}, x = {x}: e = {ee}, I = {I}, exact for {cnt} values of n")


if __name__ == "__main__":
    moments()
    recurrence()

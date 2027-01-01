"""F38: independent tests of the proof that N_d(L) != 0 for odd d (GitHub issue #6).

toeplitz D LMAX FILE  residues of nd_mod.rs (--dump FILE) against sum_s det[T_{s+j-i}]
                      (paper, Prop. 4(3)), with no Wronskian, ODE or interpolation
stored FILE3 FILE5    the same residues against the stored exact N_3 and N_5
bounds [N]            every inequality of steps 4-6 at N random points per d, many of them
                      placed at the edges of the regions, with the parameters of nd_bound.py
"""
import json
import os
import sys
from math import comb, cos, log, pi, sin, sinh, sqrt

import numpy as np

P = (1 << 61) - 1
RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "analysis")


def read(name):
    with open(name) as f:
        return [int(x) for x in f]


def toeplitz(d, lmax, name):
    import flint
    n = lmax + 1
    invf = [1] * (n + 1)
    for i in range(1, n + 1):
        invf[i] = invf[i - 1] * pow(i, -1, P) % P
    poly = lambda c: flint.nmod_poly(c, P)
    cut = poly([0] * n + [1])

    def T(s):
        c = [0] * n
        for m in range(max(0, -s), n - s):
            c[m + s] = (-1) ** m * comb(m + d - 2, d - 2) * invf[m + s] % P
        return poly(c)

    tot = poly([0])
    for s in range(lmax // d + 1):
        t = {k: T(s + k) for k in range(1 - d, d)}
        cur = {0: poly([1])}
        for i in range(d):                       # Laplace expansion over column sets
            new = {}
            for S, a in cur.items():
                for j in range(d):
                    if not S >> j & 1:
                        b = a * t[j - i] % cut
                        if bin(S >> j).count("1") & 1:
                            b = -b
                        k = S | 1 << j
                        new[k] = new[k] + b if k in new else b
            cur = new
        tot += cur[(1 << d) - 1]
    f, got = 1, read(name)
    for L in range(n):
        f = f * max(L, 1) % P
        assert int(tot[L]) * f % P == got[L], (d, L)
    print(f"toeplitz: d = {d}: residues agree for every L <= {lmax}")


def stored(f3, f5):
    for d, name, src in ((3, f3, "n3_values500.json"), (5, f5, "n5_values1500.json")):
        J = json.load(open(os.path.join(RES, src)))
        N = [int(v) for v in (J["N"] if isinstance(J, dict) else J)]
        got = read(name)
        assert all(v % P == r for v, r in zip(N, got)) and len(got) >= len(N)
        print(f"stored: d = {d}: residues agree with {src} for L <= {len(N) - 1}")


def bounds(num):
    rng = np.random.default_rng(38)
    for d in (3, 5, 7, 9, 11, 13, 15):
        m, a = d - 1, pi / (2 * d)
        b = 0.08 * pi / d
        a1, eps, b2, r = 0.4 * b, 0.3 * b, 0.45 * pi / d, pi / d - b
        sig = pi / (2 * (b - a1))
        delta = lambda n, x: min(1.0, d - abs(n + (d - n) * np.exp(1j * (pi - d * x) / (d - n))))
        # points of the torus: n1 angles near pi, the rest clustered or uniform, sum fixed by a shift of the rest
        n1 = rng.integers(0, d, num)
        near = np.arange(d)[None, :] < n1[:, None]
        edge = rng.choice([0, a1, b, b2], (num, d)) * rng.choice([-1, 1], (num, d))
        u = np.where(rng.random((num, d)) < .5, edge * rng.choice([.999, 1.001], (num, d)), rng.uniform(-1.2 * b, 1.2 * b, (num, d)))
        width = rng.choice([0, .01, .1, 1, pi], num)[:, None]
        rest = rng.uniform(-pi, pi, (num, 1)) + width * rng.uniform(-1, 1, (num, d))
        th = np.where(near, pi + u, rest)
        k = rng.integers(-d, d, num)
        th += np.where(near, 0, ((2 * pi * k - th.sum(1)) / (d - n1))[:, None])
        w = (th - pi + pi) % (2 * pi) - pi        # theta - pi in (-pi, pi]
        dist = np.abs(w)
        n, n2 = (dist < b).sum(1), (dist < b2).sum(1)
        assert (n2 < d).all()
        x = np.stack([(th - 2 * pi * j / d + pi) % (2 * pi) - pi for j in range(d)])
        inside = ((np.abs(x).max(2) <= r) & (np.abs(x.sum(2)) < 1e-6)).any(0)
        gap = np.array([max(delta(max(i, 1), b), delta(j, b2) if j else 0) for i, j in zip(n, n2)])
        S = np.abs(np.exp(-1j * th).sum(1))
        out = ~inside
        s1 = (d - S - gap)[out].min()
        # on the deformed cycle
        chi = np.where(dist <= a1, 1, np.where(dist >= b, 0, np.cos(pi * (np.clip(dist, a1, b) - a1) / (2 * (b - a1))) ** 2))
        tau = eps * (chi - chi.mean(1, keepdims=True))
        dchi = np.where((dist > a1) & (dist < b), -sig * np.sin(pi * (dist - a1) / (b - a1)) * np.sign(w), 0)
        q = out & (n >= 1)
        z = (th + 1j * tau)[q]
        nq, n2q, e = n[q], n2[q], np.exp(1j * z)
        top = np.array([max(i * (d - i) for i in range(c + 1)) / d for c in range(d)])
        s2 = (d - (1 - eps) * gap[q] + .5 * np.exp(eps) * eps ** 2 * top[nq] - np.abs((1 / e).sum(1))).min()
        eta = np.minimum(1 - np.exp(-eps * (1 - nq / d)), 2 * np.exp(-eps / 2) * sin(a1 / 2))
        s3 = (np.log(np.abs(1 + e)).sum(1) - nq * np.log(eta) - (n2q - nq) * log(2 * sin(b / 2))
              - (d - n2q) * log(2 * sin(b2 / 2))).min()
        i, j = np.triu_indices(d, 1)
        v = np.log(np.abs((e[:, i] - e[:, j]) * (1 / e[:, i] - 1 / e[:, j])) + 1e-300).sum(1)
        s4 = (d * log(sinh(d * eps) / sinh(eps)) - v).min()
        # Jacobian on the hyperplane sum = 0, in an orthonormal basis
        B = np.linalg.svd(np.eye(d) - 1 / d)[0][:, :d - 1]
        J = np.eye(d - 1) + 1j * eps * np.einsum("ia,ni,ib->nab", B, dchi[q], B)
        s5 = (nq * log(1 + eps * sig) - np.log(np.abs(np.linalg.det(J)))).min()
        # steps 5 and 6 in the central regions
        y = rng.uniform(-1, 1, (num, d)) * rng.uniform(0, 1, (num, 1))
        y -= y.mean(1, keepdims=True)
        y *= (r * rng.uniform(0, 1, num) ** 2 / np.abs(y).max(1))[:, None]
        lw = lambda k: -m * np.log(np.abs(2 * np.cos(pi * k / d + y / 2))).sum(1)
        kap = (d - 1) // 2
        s6 = min((m * d * log(sin(a) / abs(cos(pi * k / d))) + lw(kap) - lw(k)).min()
                 for k in range(d) if k not in (kap, kap + 1))
        Q, c = (y ** 2).sum(1), np.exp(-1j * y).sum(1)
        s7 = ((np.abs((y ** 3).sum(1)) / 6 + Q ** 2.5 / 120) / (d - Q / 2) - np.abs(np.angle(c)))[Q < d].min()
        umax = np.abs(y).max(1)
        h = lambda t: -m * np.log(np.sin(a - t / 2) / sin(a))
        g = (h(umax) - m / (2 * np.tan(a)) * umax) / umax ** 2
        w0 = -m * d * log(2 * sin(a))
        yd = np.abs(y[:, i] - y[:, j])
        ym = yd.max(1) / 2
        lV2 = 2 * np.log(yd + 1e-300).sum(1)
        lD2 = 2 * np.log(2 * np.sin(yd / 2) + 1e-300).sum(1)
        lS = np.log(np.abs(c) / d)
        s8 = min((g * Q - lw(kap) + w0).min(), (lw(kap) - w0).min(), (lV2 - lD2).min(),
                 (-(np.sin(ym) / ym) ** 2 * Q / (2 * d) - lS).min(), (lS + Q / (2 * d * (1 - Q / d)))[Q < d / 2].min(),
                 (lD2 - lV2 - np.log(np.sin(ym) / ym) / ym ** 2 * d * Q / 2).min())
        s = [s1, s2, s3, s4, s5, s6, s7, s8]
        assert min(s) > -1e-9, (d, s)
        print(f"bounds: d = {d:2d}: {out.sum()} points outside (n up to {n.max()}), {q.sum()} on the moved cycle, "
              f"{num} central; smallest slack " + " ".join(f"{v:.1e}" for v in s))


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[0] == "toeplitz":
        toeplitz(int(a[1]), int(a[2]), a[3])
    elif a[0] == "stored":
        stored(a[1], a[2])
    else:
        bounds(int(a[1]) if len(a) > 1 else 200000)

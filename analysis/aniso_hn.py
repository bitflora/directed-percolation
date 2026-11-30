"""Haruspicy prototype (RESEARCH_PLAN M6): the anisotropic coefficients
H_n(p) = [q^n] S(p, q) of bond directed percolation, and their denominators.

Model. Directed square lattice in light-cone coordinates: site c at time t+1
has two parent bonds, a "straight" bond from (c, t) with probability p and a
"right" bond from (c-1, t) with probability q. q = p is ordinary bond DP.
S(p, q) is the mean cluster size from a single seed; it is a formal power
series in p and q.

Why H_n is rational. Expand the Domany-Kinzel row transfer T(p, q) in q:
T = T_0 + q T_1 + q^2 T_2 + ... Every site contributes q-degree at most 1, and
a site not already in the occupied set A can only be occupied through a right
bond (factor q). So with q-degree n in total the occupied set never has span
above n + 1, and only the 2^n sets {0 in A, max A <= n} (up to translation)
occur. T_0 (straight bonds only) maps A to subsets of A, with diagonal p^|A|,
so it is triangular and (I - T_0)^-1 has denominators dividing
prod_{s <= n+1} (1 - p^s). With v = (I - T)^-1 |A| expanded as sum_j q^j v_j:

    (I - T_0) v_j = sum_{i >= 1} T_i v_{j-i} + [j = 0] |A|,    H_j = v_j[{0}],

so H_j is rational with denominator dividing prod_{k <= j+1} (1 - p^k)^(j+1).
The poles are therefore roots of unity of order at most j + 1. Rechnitzer's
criterion (S16, Theorem 5) needs infinitely many accumulation points of the
pole set, which holds if new cyclotomic orders Psi_k keep surviving
cancellation as n grows.

Method. Everything is computed modulo 28-bit primes: H_j is evaluated at K
points by the recursion above, multiplied by the a-priori denominator bound,
interpolated to a polynomial, and the cyclotomic factors Psi_d that divide
the numerator are cancelled. The reduced denominator prod Psi_d^e_d is
reported. Two primes must agree.

Checks (all mod P):
  * H_0 = 1/(1-p);
  * reflection symmetry S(p, q) = S(q, p): [p^m] H_n = [p^n] H_m;
  * an independent forward Domany-Kinzel iteration in two variables,
    truncated at total degree --check-order;
  * q = p reproduces the isotropic bond series (results/series/bond146.json).

Usage: python analysis/aniso_hn.py NMAX [--check-order M] [--out FILE]
"""
import argparse
import json
import time

import numpy as np


# ---------------------------------------------------------------- transitions

def site_factors(a, b):
    """(occupied, empty) probability polynomials {(deg_p, deg_q): coef} for a
    site with straight parent occupied (a) and right parent occupied (b)."""
    if a and not b:
        return {(1, 0): 1}, {(0, 0): 1, (1, 0): -1}
    if b and not a:
        return {(0, 1): 1}, {(0, 0): 1, (0, 1): -1}
    return ({(1, 0): 1, (0, 1): 1, (1, 1): -1},
            {(0, 0): 1, (1, 0): -1, (0, 1): -1, (1, 1): 1})


def transitions(A, n):
    """Targets of state A (bitmask, bit 0 set) with q-degree <= budget(A).
    Returns (target state indices, polys[t, deg_p, deg_q])."""
    span = A.bit_length()
    qmax = n - span + 1
    C = A | (A << 1)
    X = np.ones((1, 1, 1), dtype=np.int64)
    masks = np.zeros(1, dtype=np.int64)
    for c in range(span + 1):
        if not (C >> c) & 1:
            continue
        a = (A >> c) & 1
        b = (A >> (c - 1)) & 1 if c >= 1 else 0
        occ, emp = site_factors(a, b)
        Dp = X.shape[1] + 1
        Dq = min(X.shape[2] + 1, qmax + 1)
        parts, pm = [], []
        for f, bit in ((emp, 0), (occ, 1)):
            Y = np.zeros((X.shape[0], Dp, Dq), dtype=np.int64)
            for (dp, dq), v in f.items():
                w = min(X.shape[2], Dq - dq)
                if w <= 0:
                    continue
                Y[:, dp:dp + X.shape[1], dq:dq + w] += v * X[:, :, :w]
            keep = np.any(Y.reshape(len(Y), -1) != 0, axis=1)
            parts.append(Y[keep])
            pm.append(masks[keep] | (bit << c))
        X = np.concatenate(parts)
        masks = np.concatenate(pm)
    nz = masks != 0
    X, masks = X[nz], masks[nz]
    low = masks & -masks
    tz = np.round(np.log2(low.astype(np.float64))).astype(np.int64)
    canon = masks >> tz
    ok = canon < (1 << (n + 1))
    X, canon = X[ok], canon[ok]
    idx = (canon - 1) // 2
    uniq, inv = np.unique(idx, return_inverse=True)
    out = np.zeros((len(uniq),) + X.shape[1:], dtype=np.int64)
    np.add.at(out, inv, X)
    return uniq, out


def build(n):
    NS = 1 << n
    T = []
    for x in range(NS):
        T.append(transitions(2 * x + 1, n))
    return T


# ------------------------------------------------------------- modular tools

def isprime(m):
    if m < 2:
        return False
    d, s = m - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11, 13):
        y = pow(a, d, m)
        if y in (1, m - 1):
            continue
        for _ in range(s - 1):
            y = y * y % m
            if y == m - 1:
                break
        else:
            return False
    return True


def primes28(count):
    out, m = [], (1 << 28) - 1
    while len(out) < count:
        if isprime(m):
            out.append(m)
        m -= 2
    return out


def cyclotomic(d, _cache={}):
    """Integer coefficients (low order first) of the d-th cyclotomic polynomial."""
    if d in _cache:
        return _cache[d]
    num = [-1] + [0] * (d - 1) + [1]
    for e in range(1, d):
        if d % e == 0:
            num = exact_div(num, cyclotomic(e))
    _cache[d] = num
    return num


def exact_div(a, b):
    """Exact division of integer polynomials (b monic up to sign)."""
    a = list(a)
    q = [0] * (len(a) - len(b) + 1)
    lb = b[-1]
    for k in range(len(q) - 1, -1, -1):
        c = a[k + len(b) - 1] // lb
        q[k] = c
        for i, bi in enumerate(b):
            a[k + i] -= c * bi
    assert all(v == 0 for v in a[:len(b) - 1])
    return q


def divmod_p(a, b, P):
    """Division of polynomials mod P (b with unit leading coefficient)."""
    a = [v % P for v in a]
    inv = pow(b[-1] % P, P - 2, P)
    q = [0] * max(1, len(a) - len(b) + 1)
    for k in range(len(a) - len(b), -1, -1):
        c = a[k + len(b) - 1] * inv % P
        q[k] = c
        if c:
            for i, bi in enumerate(b):
                a[k + i] = (a[k + i] - c * bi) % P
    return q, a[:len(b) - 1]


def poly_mul_p(a, b, P):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                out[i + j] = (out[i + j] + x * y) % P
    return out


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def series_div_p(num, den, order, P):
    """Power series num/den mod P to the given order (den[0] = +-1)."""
    inv0 = pow(den[0] % P, P - 2, P)
    out = []
    num = list(num) + [0] * max(0, order - len(num))
    for k in range(order):
        s = num[k] if k < len(num) else 0
        for i in range(1, min(k, len(den) - 1) + 1):
            s -= den[i] * out[k - i]
        out.append(s * inv0 % P)
    return out


def interpolate_consecutive(vals, x0, P):
    """Monomial coefficients of the polynomial through (x0 + k, vals[k])."""
    c = np.array(vals, dtype=np.int64) % P
    d = len(c) - 1
    for j in range(1, d + 1):
        invj = pow(j, P - 2, P)
        c[j:] = (c[j:] - c[j - 1:-1]) % P * invj % P
    poly = np.array([c[d]], dtype=np.int64)
    for j in range(d - 1, -1, -1):
        node = (x0 + j) % P
        new = np.zeros(len(poly) + 1, dtype=np.int64)
        new[1:] = poly
        new[:-1] = (new[:-1] - poly * node % P) % P
        new[0] = (new[0] + c[j]) % P
        poly = new
    return [int(v) for v in poly]


# --------------------------------------------------------------- evaluation

def evaluate(T, n, P, K, x0=2):
    """H_j(x) mod P for j = 0..n at x = x0 .. x0+K-1; returns array [n+1, K]."""
    NS = 1 << n
    xs = (np.arange(K, dtype=np.int64) + x0) % P
    size = np.array([bin(2 * x + 1).count("1") for x in range(NS)])
    budget = np.array([n - (2 * x + 1).bit_length() + 1 for x in range(NS)])
    Dp = max(p.shape[1] for _, p in T)
    pw = np.ones((Dp, K), dtype=np.int64)
    for d in range(1, Dp):
        pw[d] = pw[d - 1] * xs % P
    invden = np.zeros((n + 2, K), dtype=np.int64)
    for s in range(1, n + 2):
        xs_pow = pw[s] if s < Dp else np.array([pow(int(x), s, P) for x in xs])
        den = (1 - xs_pow) % P
        assert np.all(den != 0), "evaluation point is a root of unity mod P"
        invden[s] = [pow(int(v), P - 2, P) for v in den]
    # weights W[A] = (targets, qdeg, K) mod P
    W = []
    for A, (idx, poly) in enumerate(T):
        pm = poly % P
        w = np.einsum("tdq,dk->tqk", pm, pw[:pm.shape[1]]) % P
        diag = np.nonzero(idx == A)[0]
        assert len(diag) == 1 and np.array_equal(w[diag[0], 0], pw[size[A]]), "T_0 diagonal is not p^|A|"
        w[diag[0], 0] = 0          # the diagonal is moved into (1 - p^|A|)
        W.append(w)
    order = np.argsort(size, kind="stable")
    v = np.zeros((n + 1, NS, K), dtype=np.int64)
    for j in range(n + 1):
        for A in order:
            if budget[A] < j:
                continue
            idx, _ = T[A]
            w = W[A]
            rhs = np.full(K, size[A] if j == 0 else 0, dtype=np.int64)
            for i in range(0, min(j, w.shape[1] - 1) + 1):
                prod = w[:, i, :] * v[j - i, idx, :] % P
                rhs = (rhs + prod.sum(axis=0)) % P
            v[j, A] = rhs * invden[size[A]] % P
    return v[:, 0, :]


def evaluate_cube(n, P, xs):
    """Same quantity as evaluate(), by a faster route (the default engine).

    States are subsets of absolute positions {0..n}: the seed is at 0, the
    minimum never decreases, and the maximum grows only through right bonds,
    so max A <= q-degree used. v_j is needed only on A with max A <= n - j.

    * T_0 is the tensor product over sites of M = [[1, 0], [1-p, p]]; on the
      functions f_S(A) = [S subset of A] it acts as p^|S|. So (I - T_0)^-1 is
      a Moebius transform, a division by (1 - p^|S|), and a zeta transform.
    * rhs_j = [q^j] T(q) sum_{k<j} q^k v_k is applied site by site: bit c of
      the index changes from the target's B_c to the source's A_c, with a
      weight that depends on A_{c-1} (bit c-1, already converted) and is
      linear in q.
    """
    xs = np.asarray(xs, dtype=np.int64) % P
    K = len(xs)
    p_ = xs
    one_m_p = (1 - xs) % P
    # weights (alpha, beta) for occ / emp at (a = A_c, a1 = A_{c-1})
    Z0 = np.zeros(K, dtype=np.int64)
    W1 = np.ones(K, dtype=np.int64)
    occ = {(1, 0): (p_, Z0), (0, 1): (Z0, W1), (1, 1): (p_, one_m_p)}
    emp = {(1, 0): (one_m_p, Z0), (0, 1): (W1, (P - 1) * W1 % P),
           (1, 1): (one_m_p, (P - one_m_p) % P)}
    invden = np.zeros((n + 2, K), dtype=np.int64)
    for s in range(1, n + 2):
        den = [(1 - pow(int(x), s, P)) % P for x in xs]
        assert all(den), "evaluation point is a root of unity mod P"
        invden[s] = [pow(d, P - 2, P) for d in den]

    def smul(ab, X):
        a, b = ab
        out = X * a % P
        out[..., 1:, :] = (out[..., 1:, :] + X[..., :-1, :] * b) % P
        return out

    def popcounts(w):
        pc = np.zeros(1 << w, dtype=np.int64)
        for c in range(w):
            pc.reshape(-1, 2, 1 << c)[:, 1] += 1
        return pc

    def resolvent(r, w):
        r = r.copy()
        for c in range(w):
            v = r.reshape(-1, 2, 1 << c, K)
            v[:, 1] = (v[:, 1] - v[:, 0]) % P
        r = r * invden[np.maximum(popcounts(w), 1)] % P
        r[0] = 0
        for c in range(w):
            v = r.reshape(-1, 2, 1 << c, K)
            v[:, 1] = (v[:, 1] + v[:, 0]) % P
        return r

    v = []
    w0 = n + 1
    v.append(resolvent(np.repeat(popcounts(w0)[:, None], K, axis=1) % P, w0))
    for j in range(1, n + 1):
        m = n - j
        W = m + 2
        X = np.zeros((1 << W, j + 1, K), dtype=np.int64)
        for k in range(j):
            X[:, k] = v[k][:1 << W]
        for c in range(W):
            if c == 0:
                Z = X.reshape(-1, 2, 1, j + 1, K)
                Y = np.empty_like(Z)
                Y[:, 0] = Z[:, 0]
                Y[:, 1] = (smul(emp[(1, 0)], Z[:, 0]) + smul(occ[(1, 0)], Z[:, 1])) % P
            else:
                Z = X.reshape(-1, 2, 2, 1 << (c - 1), j + 1, K)   # (hi, bit c, bit c-1, lo)
                Y = np.empty_like(Z)
                Y[:, 0, 0] = Z[:, 0, 0]
                for a, a1 in ((1, 0), (0, 1), (1, 1)):
                    Y[:, a, a1] = (smul(emp[(a, a1)], Z[:, 0, a1]) + smul(occ[(a, a1)], Z[:, 1, a1])) % P
            X = Y.reshape(1 << W, j + 1, K)
        rhs = X[:1 << (m + 1), j]
        v.append(resolvent(rhs, m + 1))
    return np.array([vj[1] for vj in v])


def _cube_task(args):
    n, P, x0, count = args
    return evaluate_cube(n, P, np.arange(x0, x0 + count))


def den_bound(j):
    """prod_{k <= j+1} (1 - p^k)^(j+1) as integer coefficients, and the
    multiplicity of each cyclotomic factor Psi_d in it."""
    D = [1]
    mult = {}
    for k in range(1, j + 2):
        f = [1] + [0] * (k - 1) + [-1]
        for _ in range(j + 1):
            D = [sum(D[i] * f[m - i] for i in range(len(D)) if 0 <= m - i < len(f)) for m in range(len(D) + len(f) - 1)]
        for d in range(1, k + 1):
            if k % d == 0:
                mult[d] = mult.get(d, 0) + j + 1
    return D, mult


def deg(a):
    for k in range(len(a) - 1, -1, -1):
        if a[k]:
            return k
    return -1


def poly_sub_p(a, b, P):
    n = max(len(a), len(b))
    return [((a[k] if k < len(a) else 0) - (b[k] if k < len(b) else 0)) % P for k in range(n)]


def rational_reconstruct(vals, x0, P, min_jump=12):
    """N/D mod P through (x0 + k, vals[k]) by the extended Euclidean algorithm
    on (prod (x - x_k), interpolant). A quotient of degree >= min_jump means
    the data overdetermine N/D by that many points, so the reconstruction is
    checked by the data themselves."""
    K = len(vals)
    f = trim(interpolate_consecutive(vals, x0, P))
    m = [1]
    for k in range(K):
        m = poly_mul_p(m, [(-(x0 + k)) % P, 1], P)
    r0, r1 = m, f
    t0, t1 = [0], [1]
    best = None
    while deg(r1) >= 0:
        q, r = divmod_p(r0[:deg(r0) + 1], r1[:deg(r1) + 1], P)
        jump = deg(q)
        if best is None or jump > best[0]:
            best = (jump, r1, t1)
        r0, r1 = r1, trim(r) if any(r) else [0]
        t0, t1 = t1, poly_sub_p(t0, poly_mul_p(q, t1, P), P)
        if deg(r1) < 0:
            break
    jump, N, D = best
    if jump < min_jump:
        raise RuntimeError(f"no rational function fits with {min_jump} points to spare; raise K")
    N, D = trim(N), trim(D)
    c = pow(D[0], P - 2, P)       # normalise D(0) = 1
    return [v * c % P for v in N], [v * c % P for v in D], jump


def reduce_one(Hvals, j, P, x0):
    """Reduced H_j = N/D mod P, and D as a product of cyclotomic factors."""
    N, D, jump = rational_reconstruct(Hvals, x0, P)
    e = {}
    rest = D
    for d in range(1, j + 2):
        psi = [v % P for v in cyclotomic(d)]
        k = 0
        while deg(rest) >= len(psi) - 1:
            q, r = divmod_p(rest, psi, P)
            if any(r):
                break
            rest = trim(q)
            k += 1
        if k:
            e[d] = k
    if deg(rest) != 0:
        raise RuntimeError(f"H_{j}: denominator is not a product of Psi_d, d <= {j + 1}")
    return e, N, D, jump


# ------------------------------------------------------------ forward check

def forward_series(order):
    """Independent check: S(p, q) truncated at total degree <= order by direct
    forward iteration of the Domany-Kinzel chain on absolute positions."""
    def mul(a, b):
        out = np.zeros_like(a)
        for i in range(order + 1):
            for j in range(order + 1 - i):
                if b[i, j]:
                    out[i:, j:] += b[i, j] * a[:order + 1 - i, :order + 1 - j]
        tri = np.add.outer(np.arange(order + 1), np.arange(order + 1)) <= order
        return out * tri

    def poly(d):
        z = np.zeros((order + 1, order + 1), dtype=object)
        for (i, j), v in d.items():
            if i + j <= order:
                z[i, j] = v
        return z

    S = np.zeros((order + 1, order + 1), dtype=object)
    one = poly({(0, 0): 1})
    dist = {1: one}             # bit c = site c occupied, positions 0..t
    for t in range(order + 1):
        for A, w in dist.items():
            S += w * bin(A).count("1")
        if t == order:
            break
        new = {}
        for A, w in dist.items():
            C = A | (A << 1)
            sites = [c for c in range(C.bit_length()) if (C >> c) & 1]
            facs = []
            for c in sites:
                a = (A >> c) & 1
                b = (A >> (c - 1)) & 1 if c else 0
                occ, emp = site_factors(a, b)
                facs.append((c, poly(occ), poly(emp)))
            branch = {0: w}
            for c, occ, emp in facs:
                nb = {}
                for B, x in branch.items():
                    for bit, f in ((0, emp), (1, occ)):
                        y = mul(x, f)
                        if np.any(y != 0):
                            key = B | (bit << c)
                            nb[key] = nb[key] + y if key in nb else y
                branch = nb
            for B, y in branch.items():
                if B:
                    new[B] = new[B] + y if B in new else y
        dist = new
    return S


# --------------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nmax", type=int)
    ap.add_argument("--check-order", type=int, default=9)
    ap.add_argument("--primes", type=int, default=2)
    ap.add_argument("--out", default=None)
    ap.add_argument("--points", type=int, default=0, help="evaluation points (default 1.5 n^2 + 60)")
    ap.add_argument("--chunk", type=int, default=8, help="points evaluated together")
    ap.add_argument("--engine", choices=("cube", "dense"), default="cube")
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--compare", default=None, help="JSON from an earlier run whose denominators must match")
    args = ap.parse_args()
    n = args.nmax
    t0 = time.time()
    if args.engine == "dense":
        T = build(n)
        ntr = sum(len(i) for i, _ in T)
        print(f"n={n}: {1 << n} states, {ntr} transitions, built in {time.time() - t0:.1f}s", flush=True)
    else:
        print(f"n={n}: cube engine, {1 << (n + 1)} absolute states, {args.workers} workers", flush=True)
    # expected reduced degrees are about 2 * sum_d phi(d)(n + 3 - 2d); keep >= 12 spare points
    K = args.points or (3 * n * n) // 2 + 60
    x0 = 2
    results = {}
    pool = None
    if args.engine == "cube" and args.workers > 1:
        from concurrent.futures import ProcessPoolExecutor
        pool = ProcessPoolExecutor(args.workers)
    for P in primes28(args.primes):
        t1 = time.time()
        starts = range(0, K, args.chunk)
        if args.engine == "dense":
            parts = [evaluate(T, n, P, min(args.chunk, K - s), x0 + s) for s in starts]
        else:
            tasks = [(n, P, x0 + s, min(args.chunk, K - s)) for s in starts]
            parts = list(pool.map(_cube_task, tasks)) if pool else [_cube_task(t) for t in tasks]
        H = np.concatenate(parts, axis=1)
        print(f"  P={P}: evaluated at {K} points in {time.time() - t1:.1f}s", flush=True)
        for j in range(n + 1):
            e, N, Dred, jump = reduce_one(H[j], j, P, x0)
            results.setdefault(j, []).append((P, e, N, Dred))
    # agreement between primes on the reduced denominator
    report = {}
    for j in range(n + 1):
        es = [r[1] for r in results[j]]
        assert all(x == es[0] for x in es), f"H_{j}: primes disagree on the denominator: {es}"
        P, e, N, Dred = results[j][0]
        report[j] = {"denominator": {str(d): k for d, k in sorted(e.items())},
                     "num_degree": len(N) - 1,
                     "den_degree": len(Dred) - 1,
                     "new_orders": sorted(d for d in e if d == j + 1)}
        print(f"H_{j}: denominator " + " ".join(f"Psi_{d}^{k}" for d, k in sorted(e.items()))
              + f"  (num deg {len(N) - 1}, den deg {len(Dred) - 1})", flush=True)
    # series of each H_j mod the first prime, for the checks
    P = results[0][0][0]
    M = max(args.check_order, n) + 1
    ser = {j: series_div_p(results[j][0][2], results[j][0][3], M, P) for j in range(n + 1)}
    assert ser[0] == [1] * M, "H_0 != 1/(1-p)"
    for a in range(n + 1):
        for b in range(n + 1):
            assert ser[a][b] == ser[b][a], f"symmetry fails at p^{b} q^{a}"
    print(f"checks: H_0 = 1/(1-p); [p^m]H_n = [p^n]H_m for m, n <= {n}", flush=True)
    co = args.check_order
    F = forward_series(co)
    for a in range(co + 1):          # q-degree
        for b in range(co + 1 - a):  # p-degree
            if a <= n:
                assert F[b, a] % P == ser[a][b], f"forward check fails at p^{b} q^{a}"
    print(f"checks: forward Domany-Kinzel iteration agrees through total degree {co}", flush=True)
    bond = json.load(open("results/series/bond146.json"))["bond_146"]["S"]
    for m in range(n + 1):
        iso = sum(ser[k][m - k] for k in range(m + 1)) % P
        assert iso == bond[m] % P, f"isotropic check fails at p^{m}"
    print(f"checks: q = p reproduces the bond series through p^{n}", flush=True)
    if args.compare:
        old = json.load(open(args.compare))["H"]
        for j, r in old.items():
            if int(j) <= n:
                assert r["denominator"] == report[int(j)]["denominator"], f"H_{j} differs from {args.compare}"
                assert r["num_degree"] == report[int(j)]["num_degree"], f"H_{j} numerator degree differs"
        print(f"checks: denominators and numerator degrees match {args.compare}", flush=True)
    if args.out:
        json.dump({"nmax": n, "primes": [r[0] for r in results[0]], "H": report}, open(args.out, "w"), indent=1)
        print("wrote", args.out)
    print(f"total {time.time() - t0:.1f}s")


if __name__ == "__main__":
    main()

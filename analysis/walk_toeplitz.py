"""Fast N_d(L) for L <= LMAX via Toeplitz determinants (used for d = 5, F30).

N_d(L) = int_{SU(d)} (tr U)^L det(1 + U^-1)^-(d-1) dU (F26). Write the SU(d)
integral as sum_k int_{U(d)} det(U)^k (...); with exp(x tr U) = prod_j exp(x z_j)
and Heine's identity,

    sum_L N_d(L) x^L / L! = sum_{k <= 0} det[ g_k(i - j) ]_{i,j < d},
    g_k(n) = [z^n] z^k e^(x z) (1 + 1/z)^-(d-1)
           = sum_{e >= 0} a_(k + e - n) x^e / e!,  a_m = (-1)^m C(m + d - 2, d - 2).

Only k <= 0 contribute: in the Schur expansion the k-th term pairs s_mu(U) with
s_lambda(U^-1), lambda = mu + k^d, and s_lambda(1^(d-1)) = 0 once lambda has d
rows, i.e. unless k = -mu_d. (The script checks that k = 1, 2 give zero.)
The k-th term starts at x^(-d k), so k >= -LMAX/d. Everything is done modulo
primes p > LMAX, and integers are recovered by CRT when asked.

Usage: python analysis/walk_toeplitz.py D LMAX [--exact OUT.json [--workers W]]
"""
import itertools
import json
import sys

import flint

PRIMES = [4611686018427387847, 4611686018427387817, 4611686018427387787,
          4611686018427387761, 4611686018427387733, 4611686018427387709]


def perm_sign(s):
    sg, s = 1, list(s)
    for i in range(len(s)):
        while s[i] != i:
            j = s[i]
            s[i], s[j] = s[j], s[i]
            sg = -sg
    return sg


def egf_mod(d, Lmax, p):
    """[N_d(L) / L! mod p for L <= Lmax], plus the k = 1, 2 terms (should vanish)."""
    n = Lmax + 1
    invfact = [1] * n
    f = 1
    for e in range(1, n):
        f = f * e % p
    invfact[-1] = pow(f, p - 2, p)
    for e in range(n - 1, 0, -1):
        invfact[e - 1] = invfact[e] * e % p
    # a_m for m up to Lmax + d + Lmax/d
    mmax = Lmax + 2 * d + Lmax // d + 2
    a = [0] * (mmax + 1)
    for m in range(mmax + 1):
        c = 1
        for t in range(1, d - 1):
            c = c * (m + t) // t
        a[m] = (-1) ** m * c % p
    perms = [(s, perm_sign(s)) for s in itertools.permutations(range(d))]

    def term(k):
        g = {}
        for nn in range(-(d - 1), d):
            co = [a[k + e - nn] * invfact[e] % p if k + e - nn >= 0 else 0 for e in range(n)]
            g[nn] = flint.nmod_poly(co, p)
        tot = flint.nmod_poly([], p)
        for s, sg in perms:
            prod = flint.nmod_poly([1], p)
            for i in range(d):
                prod = prod.mul_low(g[i - s[i]], n)
            tot = tot + prod if sg > 0 else tot - prod
        return tot

    total = flint.nmod_poly([], p)
    for k in range(0, -(Lmax // d) - 1, -1):
        total = total + term(k)
    zero_check = [term(k) for k in (1, 2)]
    return total, zero_check


def _trunc(poly, n, p):
    return flint.nmod_poly(poly.coeffs()[:n], p)


def values_mod(d, Lmax, p):
    egf, zc = egf_mod(d, Lmax, p)
    assert all(_trunc(z, Lmax + 1, p).is_zero() for z in zc), "k > 0 terms do not vanish"
    co = [int(c) for c in egf.coeffs()] + [0] * (Lmax + 1)
    out, f = [], 1
    for L in range(Lmax + 1):
        if L:
            f = f * L % p
        out.append(co[L] * f % p)
    return out


def primes(k):
    out = list(PRIMES)
    q = out[-1] - 2
    while len(out) < k:
        if flint.fmpz(q).is_prime():
            out.append(q)
        q -= 2
    return out[:k]


def _task(args):
    return values_mod(*args)


def values_exact(d, Lmax, nprimes=None, workers=1):
    """Exact N_d(L), L <= Lmax, by CRT; |N_d(L)| <= d^L (F25: d^L walks, signs +-1)."""
    import math
    if nprimes is None:
        nprimes = math.ceil((Lmax * math.log2(d) + 8) / 61) + 1
    ps = primes(nprimes)
    if workers > 1:
        from concurrent.futures import ProcessPoolExecutor
        with ProcessPoolExecutor(workers) as pool:
            res = list(pool.map(_task, [(d, Lmax, p) for p in ps]))
    else:
        res = [values_mod(d, Lmax, p) for p in ps]
    out = []
    for L in range(Lmax + 1):
        r, m = 0, 1
        for vals, p in zip(res, ps):
            t = (vals[L] - r) * pow(m, -1, p) % p
            r, m = r + m * t, m * p
        if r > m // 2:
            r -= m
        out.append(r)
    return out


if __name__ == "__main__":
    d, Lmax = int(sys.argv[1]), int(sys.argv[2])
    if "--exact" in sys.argv:
        vals = values_exact(d, Lmax, workers=int(sys.argv[sys.argv.index("--workers") + 1])
                            if "--workers" in sys.argv else 1)
        out = sys.argv[sys.argv.index("--exact") + 1]
        json.dump({"d": d, "Lmax": Lmax, "N": [str(v) for v in vals]}, open(out, "w"))
        print(f"wrote {out}; zeros {[L for L, v in enumerate(vals) if v == 0]}")
    else:
        print(values_mod(d, Lmax, PRIMES[0])[:20])

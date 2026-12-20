"""F30: exact recurrence and ODE for N_5(L), guessed from exact values (not proved).

Input: results/analysis/n5_values1500.json (walk_toeplitz.py, exact by CRT).

  python analysis/n5_operators.py odeshapes RMIN RMAX
      minimal degree of an ODE  sum_{i<=r} c_i(t) D_t^i G = 0  for each order r (mod p)
  python analysis/n5_operators.py exact rec R D | ode R D
      exact integer operator by multi-modular nullspaces + CRT (unique up to scale),
      checked on every available term; written to results/analysis/n5_{rec,ode}.json

Linear systems. Recurrence: sum_{i,j} a_ij L^j N(L+i) = 0 for each L.
ODE: [t^n] sum_{i,j} c_ij t^j D^i G = sum_{i,j} c_ij (n-j+1)_i N(n-j+i) = 0 for each n,
with (m+1)_i = (m+1)...(m+i) and N(<0) = 0; rows n from 0 to len(N) - 1 - r.
"""
import json
import os
import sys
from math import gcd, isqrt

import flint

import walk_toeplitz as W

HERE = os.path.dirname(os.path.abspath(__file__))
RES = os.path.join(HERE, "..", "results", "analysis")
N = [int(x) for x in json.load(open(os.path.join(RES, "n5_values1500.json")))["N"]]


def rising(m, i):
    out = 1
    for k in range(1, i + 1):
        out *= m + k
    return out


def rows(kind, r, D, p=None):
    red = (lambda x: x % p) if p else (lambda x: x)
    Nr = [x % p for x in N] if p else N
    out = []
    if kind == "rec":
        for L in range(len(N) - r):
            pw = [red(L ** j) for j in range(D + 1)]
            out.append([red(pw[j] * Nr[L + i]) for i in range(r + 1) for j in range(D + 1)])
    else:
        for n in range(len(N) - r):
            row = []
            for i in range(r + 1):
                for j in range(D + 1):
                    m = n - j
                    row.append(red(rising(m, i) * Nr[m + i]) if m >= 0 else 0)
            out.append(row)
    return out


def nullspace_mod(kind, r, D, p):
    A = flint.nmod_mat(rows(kind, r, D, p), p)
    X, k = A.nullspace()
    return [[int(X[a, b]) for a in range(X.nrows())] for b in range(k)]


def odeshapes(rmin, rmax):
    p = W.PRIMES[0]
    for r in range(rmin, rmax + 1):
        lo, hi = 0, (len(N) - r - 40) // (r + 1) - 1
        if hi < 0:
            break
        A = lambda D: (r + 1) * (D + 1) - flint.nmod_mat(rows("ode", r, D, p), p).rank()
        if not A(hi):
            print(f"ODE order {r}: none with degree <= {hi}", flush=True)
            continue
        while lo < hi:
            mid = (lo + hi) // 2
            if A(mid):
                hi = mid
            else:
                lo = mid + 1
        print(f"ODE order {r}: minimal degree {lo}, nullity {A(lo)}, unknowns {(r + 1) * (lo + 1)}",
              flush=True)


def _ns(args):
    return nullspace_mod(*args)


def exact(kind, r, D, workers=12):
    from concurrent.futures import ProcessPoolExecutor
    ps = W.primes(2000)
    pool = ProcessPoolExecutor(workers)
    it = pool.map(_ns, [(kind, r, D, p) for p in ps])
    acc, mod, last = None, 1, None
    piv = None
    for k, p in enumerate(ps):
        ns = next(it)
        assert len(ns) == 1, f"nullity {len(ns)} mod p"
        v = ns[0]
        if piv is None:
            piv = max(i for i, x in enumerate(v) if x)  # normalize the last nonzero coefficient
        inv = pow(v[piv], -1, p)
        v = [x * inv % p for x in v]
        if acc is None:
            acc, mod = v, p
        else:
            acc = [a + mod * ((x - a) * pow(mod, -1, p) % p) for a, x in zip(acc, v)]
            mod *= p
        if k % 12 == 11:
            # rational reconstruction with a common denominator
            try:
                q = ratrec_vector(acc, mod)
            except ValueError:
                q = None
            if q is not None and q == last:
                pool.shutdown(cancel_futures=True)
                return q, k + 1
            last = q
            print(f"  {k + 1} primes ({mod.bit_length()} bits): {'candidate' if q else 'no reconstruction yet'}",
                  flush=True)
    raise RuntimeError("did not stabilize")


def ratrec(a, m):
    """a = u / v mod m with |u|, v <= sqrt(m/2); raises ValueError."""
    a %= m
    r0, r1, s0, s1 = m, a, 0, 1
    bound = isqrt(m // 2)
    while r1 > bound:
        q = r0 // r1
        r0, r1 = r1, r0 - q * r1
        s0, s1 = s1, s0 - q * s1
    if s1 == 0 or abs(s1) > bound:
        raise ValueError
    return (r1, s1) if s1 > 0 else (-r1, -s1)


def ratrec_vector(acc, mod):
    """Integer vector proportional to acc mod `mod` (common denominator), or ValueError."""
    den = 1
    for a in acc:
        u, v = ratrec(a * den % mod, mod)
        den *= v
    ints = []
    half = mod // 2
    for a in acc:
        x = a * den % mod
        ints.append(x - mod if x > half else x)
    g = 0
    for x in ints:
        g = gcd(g, x)
    ints = [x // g for x in ints]
    return ints


def check(kind, r, D, v):
    for row in rows(kind, r, D):
        if sum(a * b for a, b in zip(row, v)):
            return False
    return True


def main():
    mode = sys.argv[1]
    if mode == "odeshapes":
        odeshapes(int(sys.argv[2]), int(sys.argv[3]))
    elif mode == "exact":
        kind, r, D = sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
        v, k = exact(kind, r, D)
        ok = check(kind, r, D, v)
        bits = max(abs(x).bit_length() for x in v)
        print(f"{kind} order {r} degree {D}: stable after {k} primes, max coefficient {bits} bits, "
              f"holds on all {len(N) - r} rows: {ok}", flush=True)
        assert ok
        json.dump({"kind": kind, "order": r, "degree": D, "coeffs_i_major": [str(x) for x in v],
                   "rows_checked": len(N) - r},
                  open(os.path.join(RES, f"n5_{kind}.json"), "w"))


if __name__ == "__main__":
    main()

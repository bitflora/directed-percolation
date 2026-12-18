"""F25 check: the top-multiplicity part of Psi_d in H_n comes from plateau graphs.

Claim (F25). For d >= 2 and n >= 2d - 2, set L = n - 2d + 2. The path-union
graphs whose number of slices of width divisible by d equals the F24 bound
n + 3 - 2d are exactly: the diamond's rising half to width d, then L plateau
layers at width d, then a falling half. Each plateau layer is a rung (one extra
diagonal into an occupied column: weight p^d, sign -1) or a shift (one strand
steps right into an empty column: weight p^(d-1), sign +1). Their total
contribution is

    T_{n,d}(p) = (-1)^(d-1) p^(d(d-1)) W_{d,L}(p)
                 / ((1 - p^d)^(L+1) prod_{j<d} (1 - p^j)^2),

with W_{d,L}(p) = sum over plateau walks from an interval back to an interval
of (-1)^rungs p^(d rungs + (d-1) shifts). So H_n - T_{n,d} must have Psi_d with
multiplicity at most n + 2 - 2d, and Psi_d attains n + 3 - 2d in H_n exactly
when W_{d,L}(zeta) = N_d(L) is nonzero at a primitive d-th root zeta.

This script checks both statements modulo two 28-bit primes for all n <= NMAX
and all d >= 2 with L >= 0, and also checks that W_{d,L}(zeta) = N_d(L).

Usage: python analysis/aniso_multiplicity.py NMAX [--workers W]
"""
import argparse
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import aniso_hn as A


def walk_poly(d, L):
    """W_{d,L} as {exponent: coefficient}; states are gap vectors (translation-free)."""
    start = (0,) * (d - 1)
    cur = {start: {0: 1}}
    for _ in range(L):
        nxt = defaultdict(lambda: defaultdict(int))
        for g, poly in cur.items():
            for i in range(d):
                if i < d - 1 and g[i] == 0:      # rung onto strand i + 1
                    tgt, sh, sg = g, d, -1
                else:                            # strand i shifts right
                    ng = list(g)
                    if i < d - 1:
                        ng[i] -= 1
                    if i > 0:
                        ng[i - 1] += 1
                    tgt, sh, sg = tuple(ng), d - 1, 1
                for e, c in poly.items():
                    nxt[tgt][e + sh] += sg * c
        cur = {g: {e: c for e, c in p.items() if c} for g, p in nxt.items()}
        cur = {g: p for g, p in cur.items() if p}
    return cur.get(start, {})


def N_count(d, L):
    """W_{d,L} at a primitive d-th root: every exponent is a multiple... check."""
    W = walk_poly(d, L)
    tot = 0
    for e, c in W.items():
        # e = d*rungs + (d-1)*shifts, shifts = s*d, so e = 0 mod d always
        assert e % d == 0, (d, L, e)
        tot += c
    return tot


def scan(d, Lmax):
    """N_d(L) for L = 0..Lmax, by the integer gap-vector recursion."""
    start = (0,) * (d - 1)
    cur, out = {start: 1}, [1]
    for _ in range(Lmax):
        nxt = defaultdict(int)
        for g, w in cur.items():
            for i in range(d):
                if i < d - 1 and g[i] == 0:
                    nxt[g] -= w
                    continue
                ng = list(g)
                if i < d - 1:
                    ng[i] -= 1
                if i > 0:
                    ng[i - 1] += 1
                nxt[tuple(ng)] += w
        cur = {k: v for k, v in nxt.items() if v}
        out.append(cur.get(start, 0))
    return out


def T_values(n, d, xs, P):
    L = n - 2 * d + 2
    W = walk_poly(d, L)
    out = []
    for x in xs:
        w = sum(c * pow(x, e, P) for e, c in W.items()) % P
        num = (-1) ** (d - 1) * pow(x, d * (d - 1), P) * w
        den = pow(1 - pow(x, d, P), L + 1, P)
        for j in range(1, d):
            den = den * (1 - pow(x, j, P)) ** 2 % P
        out.append(num % P * pow(den % P, P - 2, P) % P)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("nmax", type=int)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--chunk", type=int, default=8)
    ap.add_argument("--scan", nargs="*", metavar="D:LMAX",
                    help="only tabulate N_d(L) (zeros, sign, 2-adic valuation, N/(-(d-1))^L)")
    args = ap.parse_args()
    if args.scan is not None:
        for item in args.scan:
            d, Lmax = map(int, item.split(":"))
            o = scan(d, Lmax)
            v2 = [((v & -v).bit_length() - 1) for v in o]
            print(f"d={d} L<={Lmax}: zeros {[L for L, v in enumerate(o) if v == 0]}, "
                  f"sign changes vs (-1)^L {sum(1 for L, v in enumerate(o) if (v > 0) != (L % 2 == 0))}, "
                  f"max v2 {max(v2)}, min |N/(d-1)^L| {min(abs(v) / (d - 1) ** L for v, L in zip(o, range(len(o)))):.4g}")
            print(f"  first terms {o[:16]}", flush=True)
        return
    n = args.nmax
    K = (3 * n * n) // 2 + 60
    x0 = 2
    xs = [x0 + i for i in range(K)]
    for P in A.primes28(2):
        tasks = [(n, P, x0 + s, min(args.chunk, K - s)) for s in range(0, K, args.chunk)]
        if args.workers > 1:
            with ProcessPoolExecutor(args.workers) as pool:
                H = np.concatenate(list(pool.map(A._cube_task, tasks)), axis=1)
        else:
            H = np.concatenate([A._cube_task(t) for t in tasks], axis=1)
        for j in range(2, n + 1):
            e_full, _, _, _ = A.reduce_one(H[j], j, P, x0)
            for d in range(2, j // 2 + 2):
                top = j + 3 - 2 * d
                L = j - 2 * d + 2
                Nd = N_count(d, L)
                assert (e_full.get(d, 0) == top) == (Nd != 0), (j, d, e_full.get(d), Nd)
                rest = [(int(h) - t) % P for h, t in zip(H[j], T_values(j, d, xs, P))]
                e_rest, _, _, _ = A.reduce_one(rest, j, P, x0)
                assert e_rest.get(d, 0) < top, f"H_{j} - T_{j},{d} keeps Psi_{d}^{e_rest.get(d)}"
                print(f"P={P} n={j} d={d} L={L}: Psi_{d}^{e_full.get(d, 0)} (bound {top}), "
                      f"N={Nd}, H-T has Psi_{d}^{e_rest.get(d, 0)}", flush=True)
    print("multiplicity check passed")


if __name__ == "__main__":
    main()

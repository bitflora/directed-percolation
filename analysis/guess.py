"""Guess or exclude polynomial relations for a series, modulo 62-bit primes (M6, F22).

Every class is a set of basis series g_1 .. g_m built from f, and a relation is
  sum_c P_c(x) g_c(x) = 0 (mod x^N),   deg P_c <= d,   not all P_c zero.
The m(d+1) unknown coefficients satisfy one linear equation per power of x.
Only the first m(d+1) + margin equations are used, so any nonzero solution is
over-determined by `margin` equations. A trivial nullspace modulo p excludes
the relation over Q: a nonzero rational relation scaled to coprime integers
stays nonzero modulo all but finitely many p. Two primes are used.

Classes:
  linear    g_i = theta^i f, i = 0..k (theta = x d/dx): a linear ODE of order k,
            so the series is D-finite. (Inhomogeneous ODEs: add g = 1, `--inhom`.)
  algebraic g_i = f^i, i = 0..r: P(x, f) = 0 of degree r in f.
  dalg      g = every monomial of total degree <= g in f, theta f, .., theta^k f
            (1 included): a polynomial ODE P(x, f, theta f, .., theta^k f) = 0.
            k = 0 is the algebraic class.

The exact integer series (CRT-verified files) are reduced modulo each prime.

Usage:
  python guess.py selftest
  python guess.py linear    ../results/series/bond220.json bond_220 S mu01 mu02 mu20
  python guess.py algebraic ../results/series/bond220.json bond_220 S --rmax 12
  python guess.py dalg      ../results/series/bond220.json bond_220 S --kmax 3 --gmax 4
"""
import argparse
import itertools
import json
import random
import sys
from math import comb

import flint

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
from series_input import load_record  # noqa: E402

PRIMES = (4611686018427387847, 4611686018427387817)  # the two primes below 2^62


def theta(s, p):
    return [(n * v) % p for n, v in enumerate(s)]


def _mullow(a, b, p, N):
    """a * b mod (p, x^N)."""
    c = flint.nmod_poly(a, p) * flint.nmod_poly(b, p)
    out = [int(v) for v in c.coeffs()][:N]
    return out + [0] * (N - len(out))


def nullity(basis, d, p, margin):
    """Nullity of the relation system for these basis series and degree d."""
    m = len(basis)
    cols = m * (d + 1)
    nuse = cols + margin
    N = len(basis[0])
    if nuse > N:
        return None
    M = flint.nmod_mat(nuse, cols, p)
    for c, g in enumerate(basis):
        for j in range(d + 1):
            col = c * (d + 1) + j
            for n in range(j, nuse):
                v = g[n - j]
                if v:
                    M[n, col] = v
    _, k = M.nullspace()
    return k


def basis_linear(f, k, p, inhom=False):
    out, g = [], [v % p for v in f]
    for _ in range(k + 1):
        out.append(g)
        g = theta(g, p)
    if inhom:
        out.append([1] + [0] * (len(f) - 1))
    return out


def basis_algebraic(f, r, p):
    N = len(f)
    fp = [v % p for v in f]
    out, g = [], [1] + [0] * (N - 1)
    for _ in range(r + 1):
        out.append(g)
        g = _mullow(g, fp, p, N)
    return out


def basis_dalg(f, k, gdeg, p):
    N = len(f)
    ders = basis_linear(f, k, p)
    one = [1] + [0] * (N - 1)
    cache = {(): one}
    out = []
    for tot in range(gdeg + 1):
        for mono in itertools.combinations_with_replacement(range(k + 1), tot):
            if mono not in cache:
                cache[mono] = _mullow(cache[mono[:-1]], ders[mono[-1]], p, N)
            out.append(cache[mono])
    return out


def n_monomials(k, g):
    return comb(k + 1 + g, g)


def sweep(f, make, shapes, margin, label, out, size, primes=PRIMES):
    """For each shape, the largest d the data can test; report excluded or candidate.
    `size(shape)` is the basis size, checked before any basis is built."""
    N = len(f)
    for shape in shapes:
        if (N - margin) // size(shape) - 1 < 0:
            continue
        bases = [make(f, *shape, p) for p in primes]
        m = len(bases[0])
        dmax = (N - margin) // m - 1
        nul = [nullity(b, dmax, p, margin) for b, p in zip(bases, primes)]
        rec = {"series": label, "shape": list(shape), "basis": m, "d": dmax,
               "unknowns": m * (dmax + 1), "terms": N, "nullity": nul}
        status = "none (both primes)" if max(nul) == 0 else f"CANDIDATE nullity {nul}"
        print(f"  {label:6s} shape {str(shape):9s} basis {m:3d}  d <= {dmax:3d}  unknowns {m * (dmax + 1):4d}  {status}",
              flush=True)
        out.append(rec)


def load(path, key, names):
    ser = load_record(path, key)
    return {n: [int(v) for v in ser[n]] for n in names}


# ---------------------------------------------------------------- self-test

def selftest(margin=10):
    """Known positives must be found at their true size with N comparable to
    the real series; a random series must give nothing."""
    p = PRIMES[0]
    N = 221
    ok = True

    def expect(name, found):
        nonlocal ok
        print(f"  {name:58s} {'ok' if found else 'FAIL'}")
        ok &= found

    cb = [comb(2 * n, n) for n in range(N)]
    expect("central binomial: linear k=1 d=1",
           nullity(basis_linear(cb, 1, p), 1, p, margin) > 0)
    ap = [sum(comb(n, j) ** 2 * comb(n + j, j) ** 2 for j in range(n + 1)) for n in range(N)]
    expect("Apery zeta(3): linear k=3 d=2", nullity(basis_linear(ap, 3, p), 2, p, margin) > 0)
    expect("Apery zeta(3): linear k=2 d=2 must fail", nullity(basis_linear(ap, 2, p), 2, p, margin) == 0)
    cat = [comb(2 * n, n) // (n + 1) for n in range(N)]
    expect("Catalan: algebraic r=2 d=1", nullity(basis_algebraic(cat, 2, p), 1, p, margin) > 0)
    # Motzkin: x^2 M^2 + (x - 1) M + 1 = 0
    mz = [1, 1]
    for n in range(2, N):
        mz.append(((2 * n + 1) * mz[-1] + (3 * n - 3) * mz[-2]) // (n + 2))
    expect("Motzkin: algebraic r=2 d=2", nullity(basis_algebraic(mz, 2, p), 2, p, margin) > 0)
    # Riccati theta y = x + x^2 y^2 (y' = 1 + x y^2), y(0) = 0: D-algebraic
    y = [0] * N
    for n in range(1, N):
        y2 = sum(y[i] * y[n - 2 - i] for i in range(n - 1)) % p if n >= 2 else 0
        y[n] = ((1 if n == 1 else 0) + y2) * pow(n, -1, p) % p
    expect("Riccati y' = 1 + x y^2: dalg k=1 g=2 d=2", nullity(basis_dalg(y, 1, 2, p), 2, p, margin) > 0)
    expect("Riccati: not linear k=6 at full d (non-D-finite)",
           nullity(basis_linear(y, 6, p), (N - margin) // 7 - 1, p, margin) == 0)
    # a bigger D-finite case: product of the Apery and Catalan series (order and degree grow)
    pr = _mullow([v % p for v in ap], [v % p for v in cat], p, N)
    found = any(nullity(basis_linear(pr, k, p), (N - margin) // (k + 1) - 1, p, margin) > 0 for k in range(2, 12))
    expect("Apery x Catalan: some linear ODE within k <= 11", found)
    rng = random.Random(1)
    rnd = [rng.randrange(p) for _ in range(N)]
    expect("random series: no linear k=4", nullity(basis_linear(rnd, 4, p), (N - margin) // 5 - 1, p, margin) == 0)
    expect("random series: no dalg k=2 g=3",
           nullity(basis_dalg(rnd, 2, 3, p), (N - margin) // n_monomials(2, 3) - 1, p, margin) == 0)
    print("self-test", "passed" if ok else "FAILED")
    return ok


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["selftest", "linear", "algebraic", "dalg"])
    ap.add_argument("series_json", nargs="?")
    ap.add_argument("key", nargs="?")
    ap.add_argument("names", nargs="*")
    ap.add_argument("--margin", type=int, default=10)
    ap.add_argument("--kmax", type=int, default=12)
    ap.add_argument("--rmax", type=int, default=16)
    ap.add_argument("--gmax", type=int, default=4)
    ap.add_argument("--inhom", action="store_true")
    ap.add_argument("-o")
    a = ap.parse_args()
    if a.cmd == "selftest":
        sys.exit(0 if selftest(a.margin) else 1)
    data = load(a.series_json, a.key, a.names)
    out = []
    for name, f in data.items():
        if a.cmd == "linear":
            sweep(f, lambda f, k, p: basis_linear(f, k, p, a.inhom), [(k,) for k in range(a.kmax + 1)],
                  a.margin, name, out, lambda s: s[0] + 1 + a.inhom)
        elif a.cmd == "algebraic":
            sweep(f, basis_algebraic, [(r,) for r in range(1, a.rmax + 1)], a.margin, name, out,
                  lambda s: s[0] + 1)
        else:
            shapes = [(k, g) for k in range(1, a.kmax + 1) for g in range(2, a.gmax + 1)]
            sweep(f, basis_dalg, shapes, a.margin, name, out, lambda s: n_monomials(*s))
    if a.o:
        json.dump({"cmd": a.cmd, "file": a.series_json, "key": a.key, "margin": a.margin,
                   "primes": PRIMES, "results": out}, open(a.o, "w"), indent=1)


if __name__ == "__main__":
    main()

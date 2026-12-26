"""F36: recheck of the F24-F34 proofs in exact arithmetic, standard library only.

d1  The factor 1 - p (d = 1), which F25 leaves out: c_n = lim (1-p)^(n+1) H_n(p) at
    p -> 1, exactly, and the congruence that proves c_n != 0:
      l^(L+1) c_n = (-1)^(l-1) N_l(L) / ((l-1)!)^2 (mod l),  L = n + 2 - 2l,
    for every prime l with (n+2)/3 <= l <= (n+2)/2.
d3  F27's order-6 recurrence for N_3, proved by the telescoping of F33 instead of
    ore_algebra's creative telescoping (F28).
d5  The stored certificate of F33, and its step 3 by one right division.
kd  The leading coefficients of the stored ore_algebra expansions (F28, F30) against
    K_d = d^(d^2/2 - 1) (2 pi)^(-(d-1)/2) prod_{i<d} i!.

Notation of F33 for general d: T_s = sum_m (-1)^m C(m+d-2, d-2) x^(m+s)/(m+s)!, f = T_{K+d-1},
x f'' + (x-K-d+2) f' - K f = 0, W_K = det[f^(d-1-j+i)] = sum_r c_r V_r with V_r = f^r f'^(d-r),
E_d = sum_L N_d(L) x^L/L! = sum_{K>=0} W_K. A form is the list (c_0, ..., c_d) at an integer K,
each c_r a Laurent polynomial {exponent: Fraction}.

Usage: python analysis/proof_recheck.py [d1] [d3] [d5] [kd]     (default: all, under a minute)
"""
import ast
import json
import os
import random
import re
import sys
from fractions import Fraction as Fr
from math import comb, cos, factorial, pi

RES = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "results", "analysis")

# P(E_3) = 0, found from the exact N_3(L); rows p_0 .. p_6, columns x^0 .. x^7.
P3 = [[28800, 46080, -64152, -108792, -580554, 516888, 335745, -737100],
      [72000, 69120, -116136, -275688, -1186194, 1198938, 381591, -1031940],
      [62400, 33600, -45648, -275792, -884732, 752262, 470079, -442260],
      [19200, 25920, -8904, -91760, -442650, 171092, 542838, -120120],
      [0, 15360, -11976, 12336, -157846, 51622, 182427, 38220],
      [0, 0, 3264, -4608, 5388, -48834, 60243, 16380],
      [0, 0, 0, 192, -324, 424, -3579, 5460]]


def load(name):
    with open(os.path.join(RES, name)) as f:
        return f.read()


# ------------------------------------------------------------------- walks
def walk_count(d, L):
    """N_d(L) by brute force (positions up to translation)."""
    start = tuple(range(d))
    cur = {start: 1}
    for _ in range(L):
        new = {}
        for y, w in cur.items():
            for i in range(d):
                if i + 1 < d and y[i + 1] == y[i] + 1:
                    z, v = y, -w
                else:
                    z, v = y[:i] + (y[i] + 1,) + y[i + 1:], w
                    z = tuple(a - z[0] for a in z)
                new[z] = new.get(z, 0) + v
        cur = new
    return cur.get(start, 0)


def c_limits(nmax):
    """c_0 .. c_nmax: layers with one diagonal bond each, weight 1/|slice| per slice."""
    norm = lambda S: frozenset(a - min(S) for a in S)
    cur, out = {frozenset([0]): Fr(1)}, [Fr(1)]
    for step in range(1, nmax + 1):
        new = {}
        for V, w in cur.items():
            for a in V:
                hit = a + 1 in V             # the diagonal bond a -> a + 1 meets an occupied column
                for T in (V | {a + 1}, (V - {a}) | {a + 1}):    # a also continues straight, or not
                    T = norm(T)
                    new[T] = new.get(T, 0) + (-w if hit else w)
        cur = {V: w / len(V) for V, w in new.items() if w and len(V) - 1 <= nmax - step}
        out.append(cur.get(frozenset([0]), Fr(0)))
    return out


def check_d1(nmax=20):
    c = c_limits(nmax)
    print("d1: c_n =", ", ".join(map(str, c[:9])) + ", ...; negative for n in", [n for n, x in enumerate(c) if x < 0])
    pairs = 0
    for n in range(2, nmax + 1):
        for l in range(2, (n + 2) // 2 + 1):
            if 3 * l < n + 2 or any(l % q == 0 for q in range(2, l)):
                continue
            L = n + 2 - 2 * l
            N = walk_count(l, L)
            x = c[n] * l ** (L + 1)
            assert x.denominator % l and N % l == (1 if L < l else 2 % l)
            assert (x.numerator * factorial(l - 1) ** 2 - (-1) ** (l - 1) * N * x.denominator) % l == 0
            pairs += 1
    assert all(c)
    m, primes = 4, [2, 3, 5, 7, 11, 17, 19, 29]     # l works for 2l <= n + 2 <= 3l (l = 2: only 4, 5)
    for l in primes:
        assert m >= 2 * l
        m = max(m, 6 if l == 2 else 3 * l + 1)
    print(f"    nonzero for n <= {nmax}; congruence exact for {pairs} pairs (n, l); "
          f"the primes {primes} cover 4 <= n + 2 <= {m - 1}")


# ------------------------------------------- the rank-(d+1) module of F33
def add(a, b, c=1):
    out = dict(a)
    for e, v in b.items():
        out[e] = out.get(e, 0) + c * v
    return {e: v for e, v in out.items() if v}


def mul(a, b):
    out = {}
    for e, v in a.items():
        for g, w in b.items():
            out[e + g] = out.get(e + g, 0) + v * w
    return {e: v for e, v in out.items() if v}


def dx(a):
    return {e - 1: v * e for e, v in a.items() if e}


def second(d, K):
    """f'' = a f + b f'"""
    return {-1: Fr(K)}, {0: Fr(-1), -1: Fr(K + d - 2)}


def w_form(d, K):
    """W_K as a form, by expansion of the determinant over sets of columns."""
    fa, fb = second(d, K)
    der = [({0: Fr(1)}, {}), ({}, {0: Fr(1)})]
    while len(der) < 2 * d - 1:
        a, b = der[-1]
        der.append((add(dx(a), mul(b, fa)), add(add(dx(b), a), mul(b, fb))))
    state = {0: [{0: Fr(1)}]}
    for i in range(d):
        new = {}
        for S, form in state.items():
            for j in range(d):
                if S >> j & 1:
                    continue
                sg = (-1) ** bin(S >> j).count("1")
                a, b = der[d - 1 - j + i]
                tgt = new.setdefault(S | 1 << j, [{} for _ in range(i + 2)])
                for r, c in enumerate(form):
                    tgt[r + 1] = add(tgt[r + 1], mul(c, a), sg)
                    tgt[r] = add(tgt[r], mul(c, b), sg)
        state = new
    return state[(1 << d) - 1]


def d_form(d, K, c):
    """d/dx of a form"""
    fa, fb = second(d, K)
    out = [dx(a) for a in c]
    for r, a in enumerate(c):
        if r:
            out[r - 1] = add(out[r - 1], a, r)
        if r < d:
            out[r + 1] = add(out[r + 1], mul(a, fa), d - r)
            out[r] = add(out[r], mul(a, fb), d - r)
    return out


def to_next(d, K, c):
    """The same function written on V at K + 1: f = g', f' = g'' with g = T_{K+d}."""
    ga, gb = second(d, K + 1)
    pw = [[{0: Fr(1)}]]
    for r in range(d):
        q = [{} for _ in range(r + 2)]
        for i, a in enumerate(pw[-1]):
            q[i + 1] = add(q[i + 1], mul(a, ga))
            q[i] = add(q[i], mul(a, gb))
        pw.append(q)
    out = [{} for _ in range(d + 1)]
    for r, a in enumerate(c):
        for i, b in enumerate(pw[d - r]):
            out[i] = add(out[i], mul(a, b))
    return out


def telescopes(d, P, u, K):
    """u(K+1).V_{K+1} = u(K).V_K + P W_K, as an identity between forms"""
    c, tot = w_form(d, K), u(K)
    for i, p in enumerate(P):
        tot = [add(t, mul(p, a)) for t, a in zip(tot, c)]
        c = d_form(d, K, c)
    return to_next(d, K, tot)


# ------------------------------------------------------- right division
def right_remainder(P, R, x0, p=None):
    """The right remainder of sum_j R_j(x D) D^j modulo P, at x = x0: its values on the
    solutions of P with y^(k)(x0) = delta_kb. R_j is given by its values at 0, 1, 2, ...;
    p = None works over Q, otherwise modulo the prime p."""
    red = (lambda z: z % p) if p else (lambda z: z)
    inv = (lambda z: pow(z, -1, p)) if p else (lambda z: 1 / Fr(z))
    n, top = len(P) - 1, max(j + len(v) - 1 for j, v in enumerate(R))
    S = [[red(sum(c[k] * comb(k, e) * pow(x0, k - e, p) for k in range(e, len(c)))) for e in range(len(c))]
         for c in P]
    lead, out = inv(S[n][0]), []
    for b in range(n):
        y = [int(k == b) for k in range(n)]          # derivatives of the solution at x0
        for k in range(top - n + 1):                 # differentiate P y = 0 k times
            s = sum(comb(k, e) * factorial(e) * S[i][e] * y[k - e + i] for i in range(n + 1)
                    for e in range(min(k, len(S[i]) - 1) + 1) if (i, e) != (n, 0))
            y.append(red(-s * lead))
        tot = 0
        for j, v in enumerate(R):
            for k in range(len(v)):                  # Newton: R_j(n) = sum_k (Delta^k R_j)(0) C(n, k)
                tot += v[0] * inv(factorial(k)) * pow(x0, k, p) * y[j + k]
                v = [b_ - a_ for a_, b_ in zip(v, v[1:])]
        out.append(red(tot))
    return out


def check_d3(kmax=30, points=66):
    d = 3
    P = [{e: Fr(v) for e, v in enumerate(row) if v} for row in P3]
    U = [[{}] * (d + 1)]
    for K in range(kmax):
        U.append(telescopes(d, P, lambda K: U[K], K))
    deg = 0
    for r in range(d + 1):
        for e in {e for u in U for e in u[r]}:
            seq, k = [u[r].get(e, Fr(0)) for u in U], 0
            while any(seq):
                seq, k = [b - a for a, b in zip(seq, seq[1:])], k + 1
            assert seq
            deg = max(deg, k - 1)
    bound = d * (d - 1) + len(P) - 1 + d     # K-degree of P W_K written at K + 1
    assert max(deg, bound) < kmax
    print(f"d3: P W_K = U_(K+1) - U_K with U_0 = 0 and U_K polynomial in K of degree {deg}; "
          f"both sides have K-degree <= {bound} and agree at {kmax} values of K")
    J = json.loads(load("n3_recurrence.json"))
    r, D, v = J["r"], J["D"], J["coeffs"]
    R = [[sum(v[i * (D + 1) + j] * n ** j for j in range(D + 1)) for n in range(D + 1)] for i in range(r + 1)]
    bound = 7 * (r + D - 6 + 1) + D          # degree in x of the cleared remainder
    assert points > bound
    zero = all(not any(right_remainder(P3, R, Fr(x0))) for x0 in range(1, points + 1))
    assert zero
    print(f"    sum_i P_i(xD) D^i of F27 is a left multiple of P (exact at {points} points, degree <= {bound}): "
          "F27's recurrence holds for every L >= 0")


def parse_poly(s):
    out = {}
    for sg, co, var, e in re.findall(r"([+-]?)\s*(\d+(?:/\d+)?)?\*?(x(?:\^(\d+))?)?", s.replace(" ", "")):
        if co or var:
            c = Fr(co or 1) * (-1 if sg == "-" else 1)
            if c:
                out[int(e or 1) if var else 0] = c
    return out


def check_d5(kmax=45, points=4):
    d = 5
    J = json.loads(load("n5_egf_telescoper.json"))
    P = [parse_poly(s) for s in J["P_coeffs_in_x"]]
    uc = [[parse_poly(s) for s in row] for row in J["u_coeffs"]]
    low, high = min(min(c) for c in P), max(max(c) for c in P)

    def u(K):
        out = []
        for row in uc:
            a = {}
            for k, c in enumerate(row):
                a = add(a, c, Fr(K) ** k)
            out.append(a)
        return out

    assert not any(u(0))
    udeg = max(k for row in uc for k, c in enumerate(row) if c)
    bound = max(udeg, d * (d - 1) + len(P) - 1) + d
    assert bound < kmax and all(telescopes(d, P, u, K) == u(K + 1) for K in range(kmax))
    print(f"d5: stored certificate: u polynomial in x, u(0, x) = 0, P of order {len(P) - 1} with exponents "
          f"x^{low} .. x^{high}; identity exact at {kmax} values of K (K-degree <= {bound})")
    den = 1
    for c in P:
        for v in c.values():
            den = max(den, v.denominator) if den % v.denominator == 0 else den * v.denominator
    Pz = [[int(c.get(e, 0) * den) for e in range(low, high + 1)] for c in P]
    # the guessed ODE P_g: [t^m] P_g(G) = sum_s q_s(m) N(m + s)
    N = [int(v) for v in json.loads(load("n5_values1500.json"))["N"]]
    J = json.loads(load("n5_ode.json"))
    r, D = J["order"], J["degree"]
    g = [int(v) for v in J["coeffs_i_major"]]
    q = {}
    for i in range(r + 1):
        for j in range(D + 1):
            if g[i * (D + 1) + j]:
                q.setdefault(i - j, []).append((i, j, g[i * (D + 1) + j]))

    def qs(s, m):
        out = 0
        for i, j, a in q[s]:
            for k in range(1, i + 1):
                a *= m - j + k
            out += a
        return out

    lo, hi = min(q), max(q)
    assert all(sum(qs(s, m) * N[m + s] for s in q if m + s >= 0) == 0 for m in range(len(N) - hi))
    R = [[qs(s, n - lo) for n in range(r + 1)] if s in q else [0] for s in range(lo, hi + 1)]
    zeros = [n for n in range(-300, 300) if qs(hi, n - lo) == 0]
    rng = random.Random(36)
    p = (1 << 61) - 1
    for _ in range(points):
        assert not any(right_remainder([[a % p for a in c] for c in Pz], R, rng.randrange(2, p), p))
    print(f"    P_g(G) = O(t^{len(N) - hi}) from N_5(0..{len(N) - 1}); its recurrence has order {hi - lo} and leading "
          f"coefficient zero only at L = {zeros}\n    P_g written on the EGF is a left multiple of P: right remainder "
          f"zero at {points} random points modulo 2^61 - 1")


def check_kd():
    for d, name in ((3, "n3_bound_11_200.txt"), (5, "n5_bound_16_10000.txt")):
        K = d ** (d * d / 2 - 1) * (2 * pi) ** (-(d - 1) / 2)
        for i in range(1, d):
            K *= factorial(i)
        got = sorted(float(re.match(r"\[\(\[(\S+)", ser).group(1)) for _, ser in ast.literal_eval(load(name))[1])
        want = sorted(K * abs(2 * cos(pi * k / d)) ** (-d * (d - 1)) for k in range(d))
        assert all(abs(a / b - 1) < 1e-12 for a, b in zip(got, want))
        print(f"kd: d = {d}: K_d = {K:.10g}; all {d} leading coefficients in {name} agree to 12 digits")


if __name__ == "__main__":
    for part in sys.argv[1:] or ["d1", "d3", "d5", "kd"]:
        {"d1": check_d1, "d3": check_d3, "d5": check_d5, "kd": check_kd}[part]()

"""Measure what the ring (cylinder) haruspicy computation costs at small L, to
extrapolate. Bond DP on a ring of L sites, states = nonempty subsets up to
rotation (necklaces) or rotation+reflection (bracelets; S_L only sees the
symmetric sector because the start state and observable are symmetric).

For each L: orbit count N, nonzero fill of T, det(I - T(p)) degree, and the
bit size of its integer coefficients (CRT over 31-bit primes until stable).
"""
import sys, time
import numpy as np


def canon(m, L, refl):
    full = (1 << L) - 1
    best = min(((m << k) | (m >> (L - k))) & full for k in range(L))
    if refl:
        r = 0
        for c in range(L):
            if (m >> c) & 1:
                r |= 1 << ((-c) % L)
        best = min(best, min(((r << k) | (r >> (L - k))) & full for k in range(L)))
    return best


def pmul(a, b):
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return out


def transfer(L, refl):
    rep = {m: canon(m, L, refl) for m in range(1, 1 << L)}
    reps = sorted(set(rep.values()))
    idx = {r: i for i, r in enumerate(reps)}
    N, D = len(reps), 2 * L + 1
    T = np.zeros((N, N, D), dtype=np.int64)
    occ = {1: [0, 1], 2: [0, 2, -1]}
    emp = {1: [1, -1], 2: [1, -2, 1]}
    for ia, A in enumerate(reps):
        ks = [((A >> c) & 1) + ((A >> ((c - 1) % L)) & 1) for c in range(L)]
        cand = [c for c in range(L) if ks[c]]
        # dynamic programming over candidate sites: dict B -> poly
        cur = {0: [1]}
        for c in cand:
            nxt = {}
            for B, poly in cur.items():
                for bit, f in ((1, occ[ks[c]]), (0, emp[ks[c]])):
                    nb = B | (bit << c)
                    q = pmul(poly, f)
                    if nb in nxt:
                        o = nxt[nb]
                        if len(o) < len(q):
                            o += [0] * (len(q) - len(o))
                        for i, v in enumerate(q):
                            o[i] += v
                    else:
                        nxt[nb] = q
            cur = nxt
        for B, poly in cur.items():
            if B == 0:
                continue
            T[ia, idx[rep[B]], :len(poly)] += poly
    return N, T


def isprime(n):
    if n < 2:
        return False
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2; s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, n)
        if x in (1, n - 1):
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def primes31():
    p = (1 << 31) - 1
    while True:
        if isprime(p):
            yield p
        p -= 2


def det_mod(A, P):
    A = A.copy()
    n = A.shape[0]
    det = 1
    for k in range(n):
        nz = np.nonzero(A[k:, k])[0]
        if len(nz) == 0:
            return 0
        r = k + nz[0]
        if r != k:
            A[[k, r]] = A[[r, k]]
            det = -det
        piv = int(A[k, k])
        det = det * piv % P
        inv = pow(piv, P - 2, P)
        f = A[k + 1:, k] * inv % P
        A[k + 1:, k + 1:] = (A[k + 1:, k + 1:] - (f[:, None] * A[k, k + 1:][None, :]) % P) % P
    return det % P


def detpoly_mod(T, d, P):
    """det(I - T(x)) mod P as monomial coefficients, degree <= d, from x = 0..d."""
    N, _, D = T.shape
    Tm = T % P
    I = np.eye(N, dtype=np.int64)
    vals = []
    for x in range(d + 1):
        M = np.zeros((N, N), dtype=np.int64)
        for k in range(D - 1, -1, -1):
            M = (M * x + Tm[:, :, k]) % P
        vals.append(det_mod((I - M) % P, P))
    # Newton divided differences on x_i = i (differences are constant j)
    c = np.array(vals, dtype=np.int64)
    for j in range(1, d + 1):
        invj = pow(j, P - 2, P)
        c[j:] = (c[j:] - c[j - 1:-1]) % P * invj % P
    # Newton -> monomial: p = c0 + (x-0)(c1 + (x-1)(c2 + ...))
    poly = np.array([c[d]], dtype=np.int64)
    for j in range(d - 1, -1, -1):
        # poly = poly*(x - j) + c[j]
        new = np.zeros(len(poly) + 1, dtype=np.int64)
        new[1:] = poly
        new[:-1] = (new[:-1] - poly * j) % P
        new[0] = (new[0] + c[j]) % P
        poly = new % P
    return poly


def main():
    Ls = [int(a) for a in sys.argv[1:]]
    for L in Ls:
        for refl in (False, True):
            t0 = time.time()
            N, T = transfer(L, refl)
            fill = np.count_nonzero(np.any(T != 0, axis=2)) / N**2
            bound = int(np.sum(np.max(np.where(np.any(T != 0, axis=1), np.arange(T.shape[2])[None, :], 0), axis=1)))
            gen = primes31()
            P = next(gen)
            poly = detpoly_mod(T, bound, P)
            deg = int(np.max(np.nonzero(poly)[0]))
            # CRT until stable
            mods, res = [P], [poly[:deg + 1].astype(object)]
            prev = None
            M = P
            X = [int(v) for v in res[0]]
            while True:
                P = next(gen)
                pp = detpoly_mod(T, deg, P)
                newX = []
                for xv, rv in zip(X, pp):
                    t = (int(rv) - xv) * pow(M, -1, P) % P
                    newX.append(xv + M * t)
                M *= P
                sym = [v if v <= M // 2 else v - M for v in newX]
                X = newX
                if prev is not None and sym == prev:
                    break
                prev = sym
            bits = max(abs(v).bit_length() for v in sym)
            print(f"L={L} {'bracelet' if refl else 'necklace'}: N={N} fill={fill:.2f} "
                  f"deg={deg} (bound {bound}) maxbits={bits} lead={sym[-1].bit_length()}b "
                  f"const={sym[0]} t={time.time()-t0:.1f}s", flush=True)


if __name__ == "__main__":
    main()

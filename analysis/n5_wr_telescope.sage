# F33: telescoping the K-sum of the Wronskian form by hand (ore_algebra's ct
# returned a wrong certificate on this input: it implied S_K in the ideal).
#
# Basis V_r = f^r f'^(5-r) (r = 0..5) with f = T_{K+4}: D V = M_D V, S_K V = M_S V,
# where M_S has only powers of (K + 1) in its denominators. W_K = c(K, x) . V.
# We look for P = sum_{i<=rho} p_i(x) D^i and u in Q(x)[K]^6 (degree <= delta in K) with
#     P W_K = (S_K - 1)(u . V),  i.e.  u(K+1) M_S(K) - u(K) = sum_i p_i(x) c_i(K, x),
# c_0 = c, c_{i+1} = c_i' + c_i M_D.
#
# Mode "search RHO_MAX DELTA_EXTRA": modulo a prime and at a random x = x0, find the
#   smallest rho (with delta = rho + DELTA_EXTRA) admitting a solution with p != 0.
#   Result: rho = 15, unique (also with DELTA_EXTRA = 50).
# Mode "exact RHO DELTA OUT.sobj": the kernel over Q[x] from 16 primes of 61 bits
#   (8 in parallel; per prime, evaluation at 256 points x0 and rational
#   reconstruction in x), checked exactly over Q[x]; then the identity above is
#   verified in Q(K, x) and (p, U) saved. Set N5_KERNEL_CACHE to reuse the kernel.
#   Used for F33: exact 15 30 (about 16 min).
# Run in WSL: sage analysis/n5_wr_telescope.sage MODE ...
import sys, time
t0 = time.time()
exec(preparse(open("analysis/n5_wronskian.sage").read().split("# --- check W_K")[0]))

def sym_matrix(op):
    """6x6 matrix of op (dx or sk) on the basis V."""
    return matrix(Fk, [vec(op(b)) for b in basis])
MD = sym_matrix(dx)
MS = sym_matrix(sk)
c0 = vec(W)
dens = set()
for e in MS.list():
    for f_, _ in Rk(e.denominator()).factor():
        dens.add(f_)
print("denominator factors of M_S:", dens, flush=True)
print("denominator of c:", factor(lcm([e.denominator() for e in c0])), flush=True)

def chain(rho):
    cs = [c0]
    for i in range(rho):
        ci = cs[-1]
        cs.append(vector(Fk, [e.derivative(x) for e in ci]) + ci * MD)
    return cs

Rkz = PolynomialRing(ZZ, ["K", "x"])

def to_modp(e, Rp, x0):
    """element of Q(K, x) -> GF(p)(k) at x = x0 (x0 in GF(p))."""
    Fp = Rp.base_ring()
    def red(q):
        q = Rk(q)
        dn = q.denominator() if hasattr(q, "denominator") else 1
        return sum(Fp(cf) * Rp.gen()^m[0] * x0^m[1] for m, cf in q.dict().items())
    return red(e.numerator()) / red(e.denominator())

def system_mod(cs, delta, p, x0):
    Fp = GF(p)
    Rp = PolynomialRing(Fp, "k"); k = Rp.gen()
    MSp = matrix(Rp.fraction_field(), [[to_modp(e, Rp, x0) for e in row] for row in MS.rows()])
    Kp1 = (k + 1)^5
    MSn = (MSp * Kp1).change_ring(Rp)
    csp = [[Rp(to_modp(e, Rp, x0)) for e in ci] for ci in cs]
    cols = []
    # u_j = sum_d U[j][d] k^d: contribution (k+1)^5 [ (k+1)^d e_j MS(k)... shifted ] - (k+1)^5 k^d e_j
    for j in range(6):
        for d in range(delta + 1):
            row = MSn.row(j)                       # e_j * MS * (k+1)^5
            contrib = [((k + 1)^d) * row[m] - Kp1 * k^d * (1 if m == j else 0) for m in range(6)]
            cols.append(contrib)
    for ci in csp:
        cols.append([-Kp1 * ci[m] for m in range(6)])
    deg = max(q.degree() for col in cols for q in col if q != 0)
    A_ = matrix(Fp, 6*(deg + 1), len(cols))
    for cidx, col in enumerate(cols):
        for m in range(6):
            for e_, cf in enumerate(col[m].list()):
                A_[m*(deg + 1) + e_, cidx] = cf
    return A_

def search(rho_max, delta_extra, p=1000003):
    import random
    x0 = GF(p)(random.randint(2, p - 2))
    cs = chain(rho_max)
    print("chain built to rho = %d (%.0fs)" % (rho_max, time.time() - t0), flush=True)
    for rho in range(rho_max + 1):
        for delta in [rho + delta_extra]:
            A_ = system_mod(cs[:rho + 1], delta, p, x0)
            ker = A_.right_kernel_matrix()
            npart = [v for v in ker.rows() if any(v[6*(delta + 1):])]
            pdim = matrix(GF(p), [v[6*(delta + 1):] for v in ker.rows()]).rank() if ker.nrows() else 0
            print("rho %d delta %d: kernel dim %d, p-part rank %d (%.0fs)" % (rho, delta, ker.nrows(), pdim, time.time() - t0), flush=True)
            if pdim:
                return rho, delta

if __name__ == "__main__" and sys.argv[1] == "search":
    print(search(int(sys.argv[2]), int(sys.argv[3])))

def kernel_mod(Az, p, verbose=False):
    """1-dim right kernel of an integer polynomial matrix modulo p, by evaluation at
    x = x0 and rational reconstruction in x. Returned as a primitive polynomial vector
    whose last nonzero entry has leading coefficient 1."""
    Fp = GF(p)
    Fpx = PolynomialRing(Fp, "xx"); X = Fpx.gen()
    D = max(e.degree() for e in Az.list())
    mats = [matrix(Fp, Az.nrows(), Az.ncols(), lambda i, j: Az[i, j][d]) for d in range(D + 1)]
    xs_, vals = [], []
    piv = None
    npts = 64
    x0 = Fp(1)
    while True:
        while len(xs_) < npts:
            x0 += 1
            Mx = sum(m * x0^d for d, m in enumerate(mats))
            kb = Mx.right_kernel_matrix()
            if kb.nrows() != 1:
                continue
            v = kb.row(0)
            if piv is None:
                piv = max(i for i in range(len(v)) if v[i] != 0)
            if v[piv] == 0:
                continue
            xs_.append(x0); vals.append(v / v[piv])
        mod = prod(X - a for a in xs_)
        # reconstruct v_i / v_piv as rational functions, with a common denominator
        den = Fpx(1); ok = True
        for i in range(len(vals[0])):
            f = Fpx.lagrange_polynomial([(a, w[i] * den(a)) for a, w in zip(xs_, vals)])
            try:
                num, dd = f.rational_reconstruction(mod, len(xs_)//2, len(xs_)//2 - 1)
            except (ArithmeticError, ValueError):
                ok = False; break
            if dd.degree() > 0:
                den *= dd.monic()
        if ok:
            vec = [Fpx.lagrange_polynomial([(a, w[i] * den(a)) for a, w in zip(xs_, vals)]) for i in range(len(vals[0]))]
            maxdeg = max(e.degree() for e in vec)
            if 2*maxdeg + 8 < len(xs_):     # degrees well below the number of points: stable
                vv = vector(Fpx, vec)
                g = gcd(list(vv)); vv = vector(Fpx, [e // g for e in vv])
                last = max(i for i, e in enumerate(vv) if e != 0)
                if verbose:
                    print("  p = %d: %d points, max degree %d" % (p, len(xs_), maxdeg), flush=True)
                return vv / vv[last].leading_coefficient()
        npts *= 2

def kernel_multimodular(A_):
    Zx = PolynomialRing(ZZ, "xx")
    den = lcm([c.denominator() for e in A_.list() for c in e.list()])
    Az = (A_ * den).change_ring(Zx)
    primes_ = []; vecs = []
    p = 2^61
    old = None
    NW = 8
    @parallel(ncpus=NW)
    def one(q):
        try:
            return kernel_mod(Az, q)
        except AssertionError:
            return None
    while True:
        batch = []
        while len(batch) < NW:
            p = previous_prime(p); batch.append(p)
        for (args, _), v in sorted(one(batch), key=lambda r: r[0][0][0]):
            q = args[0]
            if v is None or v == "NO DATA":
                continue
            if vecs and [e.degree() for e in v] != [e.degree() for e in vecs[0]]:
                print("  prime %d: degree pattern differs, skipped" % q, flush=True)
                continue
            primes_.append(q); vecs.append(v)
        if True:
            M = prod(primes_)
            try:
                rec = []
                for i in range(len(vecs[0])):
                    deg = vecs[0][i].degree()
                    cs = []
                    for d in range(deg + 1):
                        cz = CRT_list([ZZ(w[i][d]) for w in vecs], primes_)
                        cs.append(rational_reconstruction(cz, M))
                    rec.append(cs)
                if rec == old:
                    Qx = PolynomialRing(QQ, "xx")
                    print("  kernel reconstructed from %d primes (%.0fs)" % (len(primes_), time.time() - t0), flush=True)
                    return vector(Qx, [Qx(cs) for cs in rec])
                old = rec
            except (ArithmeticError, ValueError):
                old = None
            print("  %d primes (%.0fs)" % (len(primes_), time.time() - t0), flush=True)

def solve_exact(rho, delta):
    """Kernel over Q(x); returns (p, U) with P = sum p_i D^i, u_j = sum_d U[j][d] K^d."""
    Qx = PolynomialRing(QQ, "xx"); xx = Qx.gen()
    Rq = PolynomialRing(Qx, "k"); k = Rq.gen()
    cs = chain(rho)
    shift = 16 + rho                          # c_i has denominator x^(16 + i)
    def to_q(e, mult=1):
        n_ = Rk(e.numerator()); d_ = Rk(e.denominator())
        conv = lambda q: sum(QQ(cf) * k^m[0] * xx^m[1] for m, cf in q.dict().items())
        num = conv(n_) * mult
        dd = conv(d_)
        assert dd.degree() <= 0 or all(c.is_monomial() or c == 0 for c in dd.list())
        return num, dd
    Kp1 = (k + 1)^5
    MSn = [[None]*6 for _ in range(6)]
    for j in range(6):
        for m in range(6):
            n_, d_ = to_q(MS[j, m] * (K + 1)^5)
            assert d_ == 1
            MSn[j][m] = n_
    csq = []
    for ci in cs:
        row = []
        for e in ci:
            n_, d_ = to_q(e * x^shift)
            assert d_ == 1, d_
            row.append(n_)
        csq.append(row)
    cols = []
    for j in range(6):
        for d in range(delta + 1):
            cols.append([(k + 1)^d * MSn[j][m] - Kp1 * k^d * (1 if m == j else 0) for m in range(6)])
    for ci in csq:
        cols.append([-Kp1 * ci[m] for m in range(6)])
    deg = max(q.degree() for col in cols for q in col if q != 0)
    A_ = matrix(Qx, 6*(deg + 1), len(cols))
    for cidx, col in enumerate(cols):
        for m in range(6):
            for e_, cf in enumerate(col[m].list()):
                A_[m*(deg + 1) + e_, cidx] = cf
    print("exact system %d x %d over Q[x] (%.0fs)" % (A_.nrows(), A_.ncols(), time.time() - t0), flush=True)
    import os
    cache = os.environ.get("N5_KERNEL_CACHE")
    if cache and os.path.exists(cache):
        v = load(cache)
    else:
        v = kernel_multimodular(A_)
        if cache: save(v, cache)
    assert (A_ * v).is_zero(), "reconstructed kernel vector fails over Q[x]"
    print("kernel vector checked exactly over Q[x] (%.0fs)" % (time.time() - t0), flush=True)
    print("kernel found (%.0fs)" % (time.time() - t0), flush=True)
    sub = {xx: x}
    U = [[Fk(v[j*(delta + 1) + d](x)) for d in range(delta + 1)] for j in range(6)]
    p = [Fk(v[6*(delta + 1) + i](x)) * x^shift for i in range(rho + 1)]   # columns carry c_i x^shift
    return p, U, cs

if __name__ == "__main__" and sys.argv[1] == "exact":
    rho, delta, out = int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    p, U, cs = solve_exact(rho, delta)
    # --- the proof step: u(K+1) M_S(K) - u(K) = sum_i p_i c_i, exactly in Q(K, x)^6
    u = vector(Fk, [sum(U[j][d] * K^d for d in range(len(U[j]))) for j in range(6)])
    u1 = vector(Fk, [e.subs(K=K + 1) for e in u])
    lhs = u1 * MS - u
    rhs = sum(p[i] * cs[i] for i in range(len(p)))
    print("telescoping identity P W_K = (S_K - 1)(u . V) holds in Q(K, x):", lhs == rhs, flush=True)
    assert lhs == rhs
    dk = lcm([e.denominator() for e in u])
    print("denominator of u:", factor(dk), flush=True)
    save((p, U), out)
    print("saved", out, "(%.0fs)" % (time.time() - t0))

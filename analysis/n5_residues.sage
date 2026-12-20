# d = 5 analogue of F29 (n3_residues.sage): the first two residues explicitly.
#
# Field K = Q((w4))((w3))((w2))((w1))((w0))((t)): t << w0 << w1 << ... << w4.
# The residue in w_j of a rational (or algebraic) function is the sum of its
# residues at the poles that tend to 0 as t -> 0. A root of a polynomial in w_j
# is small iff its t-adic valuation is positive (a root of valuation 0 is a
# nonzero element of Q((w4))...((w_{j+1})), hence huge against w_j), or it is 0.
#
# 1. H1 = res_w0 H is rational (one simple small pole).
# 2. H2 = res_w1 H1 = A + B s, s^2 = Delta: every small pole is classified by the
#    Newton polygon in t of its factor; linear factors give rational residues,
#    the quadratic factor with one small root brings in s.
# 3. Checks: [t^L] H2 = res_{w1=0} [t^L] H1 (Laurent expansion), and the
#    iterated residues of [t^L] H2 in w2, w3, w4 give N_5(L), for L <= LMAX.
# Output: a sage object with (A, B, Delta) for the telescoping of the remaining
# three stages.
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n5_residues.sage [LMAX] [OUT.sobj]
import json, sys, time
t0 = time.time()
LMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 4
OUT = sys.argv[2] if len(sys.argv) > 2 else None
d = 5
Pn = PolynomialRing(QQ, ["t"] + ["w%d" % j for j in range(d)])
F = Pn.fraction_field()
t = F(Pn.gen(0)); W = [F(g) for g in Pn.gens()[1:]]
V = prod(W[j] - W[i] for i in range(d) for j in range(i + 1, d))
R = V / (prod((1 + W[j])^(d - 1 - j) * W[j]^j for j in range(d)) * (1 - prod(W)))
den = prod(W) - t*sum(prod(W[k] for k in range(d) if k != j) for j in range(d))
H = R / den

# --- stage 1: den = c1 w0 - t W1, the only small w0-pole
W1 = prod(W[1:])
c1 = W1 - t*sum(prod(W[k] for k in range(1, d) if k != j) for j in range(1, d))
assert den == c1*W[0] - t*W1
H1 = (R / c1).subs(w0=t*W1/c1)
print("H1: num deg %d, den deg %d (%.0fs)" % (H1.numerator().total_degree(),
      H1.denominator().total_degree(), time.time() - t0), flush=True)

# --- stage 2 in K0[x], K0 = Q(t, w2, w3, w4), x = w1
B0 = PolynomialRing(QQ, ["t"] + ["w%d" % j for j in range(2, d)])
K0 = B0.fraction_field()
Kx.<x> = K0[]
phi = Pn.hom([K0(B0.gen(0)), 0, x] + [K0(g) for g in B0.gens()[1:]], Kx)
psi = Pn.hom([B0.gen(0), 0, 0] + list(B0.gens()[1:]), B0)   # for w1-free polynomials
N1, D1 = H1.numerator(), H1.denominator()
assert N1.degree(Pn.gen(1)) == 0 and D1.degree(Pn.gen(1)) == 0
tvar = Pn.gen(0)

def tval(c):
    return min(e[0] for e in c.exponents()) if c != 0 else oo

def small_roots(f):
    """Number of roots of f (in w1) of positive t-valuation, via the Newton polygon."""
    pf = f.polynomial(Pn.gen(2))
    pts = [(k, tval(c)) for k, c in enumerate(pf.list()) if c != 0]
    # lower convex hull
    hull = []
    for p in pts:
        while len(hull) >= 2 and (hull[-1][1] - hull[-2][1])*(p[0] - hull[-2][0]) >= (p[1] - hull[-2][1])*(hull[-1][0] - hull[-2][0]):
            hull.pop()
        hull.append(p)
    n = 0
    for (i, vi), (j, vj) in zip(hull, hull[1:]):
        if vj < vi:
            n += j - i
    return n, pf.degree()

fac = D1.factor()
Arat, Brat, Delta = K0(0), K0(0), None
for f, m in fac:
    if f.degree(Pn.gen(2)) == 0:
        continue
    if f == Pn.gen(2):
        print("  factor w1 ^%d: small (root 0)" % m, flush=True)
        ns, dg = 1, 1
    else:
        ns, dg = small_roots(f)
        print("  factor of w1-degree %d ^%d: %d small roots" % (dg, m, ns), flush=True)
    if ns == 0:
        continue
    fx = phi(f)
    g = phi(N1) / (phi(D1) // fx^m)          # H1 = g / fx^m
    if fx.degree() == 1:
        a1 = fx.leading_coefficient(); ra = -fx[0] / a1
        h = g / a1^m                          # H1 = h / (x - ra)^m
        for _ in range(m - 1):
            h = h.derivative()
        Arat += K0(h.numerator()(ra) / h.denominator()(ra)) / factorial(m - 1)
    else:
        assert fx.degree() == 2 and m == 1 and ns == 1, (fx.degree(), m, ns)
        assert Delta is None
        Kq = Kx.quotient(fx, "xb")
        rho = (Kq(g.numerator()) * (Kq(g.denominator()) * Kq(fx.derivative()))^(-1)).lift()
        alpha, beta = rho[0], rho[1]
        a, b, c = fx[2], fx[1], fx[0]
        # s := b sqrt(1 - 4ac/b^2), the branch of sqrt(Delta) in K; the small root
        # is (-b + s)/(2a) = -2c/(b + s). Needs v_t(4ac/b^2) > 0 and v_t(b) = 0.
        Delta = b^2 - 4*a*c
        Arat += alpha + beta*(-b)/(2*a)
        Brat += beta/(2*a)
        Bsave = (a, b, c)
print("H2 = A + B s: A num/den deg %d/%d, B num/den deg %d/%d, Delta deg %d (%.0fs)" % (
    Arat.numerator().total_degree(), Arat.denominator().total_degree(),
    Brat.numerator().total_degree(), Brat.denominator().total_degree(),
    Delta.numerator().total_degree(), time.time() - t0), flush=True)
print("Delta =", Delta.factor(), flush=True)
a, b, c = Bsave

# --- 3. checks, as series in t over Q(w2, w3, w4)
Q3 = PolynomialRing(QQ, ["w%d" % j for j in range(2, d)]).fraction_field()
St.<z> = PowerSeriesRing(Q3, default_prec=LMAX + 12)
def tser(e):
    e = K0(e)
    hom = lambda p: p(z, *[St(v) for v in Q3.gens()])
    return hom(e.numerator()) / hom(e.denominator())
bs = tser(b)
assert bs.valuation() == 0
r4 = tser(4*a*c/b^2)
assert r4.valuation() > 0
s_ser = bs * (1 - r4).sqrt()
H2_ser = tser(Arat) + tser(Brat) * s_ser
# independent: [t^L] H1 as rational in w1..w4, residue at w1 = 0 by Laurent expansion
Q4 = PolynomialRing(QQ, ["w%d" % j for j in range(1, d)]).fraction_field()
S4.<zz> = PowerSeriesRing(Q4, default_prec=LMAX + 12)
h4 = lambda p: p(zz, 0, *[S4(v) for v in Q4.gens()])
H1_t = h4(N1) / h4(D1)
Lw1.<u> = LaurentSeriesRing(Q3, default_prec=60)
ok = True
for L in range(LMAX + 1):
    cL = Q4(H1_t[L])
    hu = lambda p: p(u, *[Lw1(v) for v in Q3.gens()])
    r_indep = (hu(cL.numerator()) / hu(cL.denominator()))[-1]
    good = (r_indep == H2_ser[L])
    ok = ok and good
    print("L=%d: stage-2 residue check %s (%.0fs)" % (L, good, time.time() - t0), flush=True)
assert ok

# iterated residues of [t^L] H2 in w2, then w3, then w4 -> N_5(L)
Nvals = [ZZ(v) for v in json.load(open("results/analysis/n5_values1500.json"))["N"]]
def res_in(e, var_index, rest_ring_names):
    """Residue at 0 in the given variable of a rational function in Q3-like ring."""
    P = e.parent()
    gens = P.gens()
    Rr = PolynomialRing(QQ, rest_ring_names).fraction_field() if rest_ring_names else QQ
    LL = LaurentSeriesRing(Rr, "v", default_prec=200)
    v = LL.gen()
    imgs = []
    k = 0
    for i, gg in enumerate(gens):
        if i == var_index:
            imgs.append(v)
        else:
            imgs.append(LL(Rr.gens()[k]) if rest_ring_names else None); k += 1
    num = e.numerator()(*imgs); dnm = e.denominator()(*imgs)
    return (num / dnm)[-1]
for L in range(LMAX + 1):
    c2 = Q3(H2_ser[L])
    r2 = res_in(c2, 0, ["w3", "w4"])
    r3 = res_in(r2, 0, ["w4"])
    r4_ = res_in(r3, 0, [])
    print("L=%d: res_{w2,w3,w4} [t^L] H2 = %s, N_5 = %s" % (L, r4_, Nvals[L]), flush=True)
    assert r4_ == Nvals[L]
print("stage-1 and stage-2 residues verified against N_5(L), L <= %d (%.0fs)" % (LMAX, time.time() - t0))
if OUT:
    save((Arat, Brat, Delta, a, b, c), OUT)
    print("saved", OUT)

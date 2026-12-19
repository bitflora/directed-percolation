# F29: independent check of the F28 ODE through explicit intermediate residues.
#
# Field K = Q((w2))((w1))((w0))((t)): t << w0 << w1 << w2 << 1, each variable
# infinitesimal relative to every power of the next. The residue in w_j of a
# rational (or algebraic) function is the sum of its residues at the poles that
# tend to 0 as t -> 0: exactly the poles inside the formal contour.
#
# 1. H1 = res_w0 H is rational: H's only small w0-pole is the root of
#    den = w0 w1 w2 - t (w1 w2 + w0 w2 + w0 w1).
# 2. H2 = res_w1 H1 = A + B s with s^2 = Delta = (w2 - t)^2 - 4 t^2 w2^3: a
#    double pole at the root of fa = t w1 w2 - t w1 - t w2 + w1 w2, and the
#    small root r = ((w2 - t) - s) / (2 t w2^2) of fb = t w2^2 w1^2 + (t - w2) w1 + t w2,
#    with s the branch of sqrt(Delta) that is w2 - t + O(t^2) (the one in K).
# 3. Cross-check: [t^L] H2 against res_{w1=0} [t^L] H1, for L <= 6.
# 4. The proof: P(H2) = D_w2 (C3 (H2)) exactly in Q(t, w2)[s] / (s^2 - Delta),
#    with P, C3 the stage-3 telescoper and certificate, applied by hand-written
#    differentiation. That identity holds for both branches of s, so in K, and
#    taking res_w2 gives P(G) = 0 without using the stage-1 or stage-2 ideals.
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n3_residues.sage
from ore_algebra import *

P4.<t, w0, w1, w2> = QQ[]
F = P4.fraction_field()
t, w0, w1, w2 = F.gens()
R = (w1 - w0)*(w2 - w0)*(w2 - w1) / ((1 + w0)^2*(1 + w1)*w1*w2^2*(1 - w0*w1*w2))
den = w0*w1*w2 - t*(w1*w2 + w0*w2 + w0*w1)
H = R / den
assert H == R / ((1 - t*(1/w0 + 1/w1 + 1/w2))*w0*w1*w2)

# --- stage 1
c1 = w1*w2 - t*(w1 + w2)            # den = c1 * w0 - t w1 w2
p0 = t*w1*w2 / c1
H1 = F((R / c1).subs(w0=p0))

# --- stage 2, in K0[x] with K0 = Q(t, w2), x = w1
K0 = PolynomialRing(QQ, ["t", "w2"]).fraction_field()
tt, ww = K0.gens()
Kx.<x> = K0[]
to_x = lambda e: Kx(e.numerator().subs(w0=0).polynomial(P4.gen(2)).map_coefficients(lambda c: K0(c.subs(w0=0, w1=0)))) if False else None
num = H1.numerator(); dnm = H1.denominator()
def conv(p):
    # polynomial in t, w1, w2 (no w0) -> Kx
    out = Kx(0)
    for (a, b, c, d), co in p.dict().items():
        assert b == 0
        out += co * tt^a * ww^d * x^c
    return out
N1, D1 = conv(num), conv(dnm)
fa = conv(P4(t*w1*w2 - t*w1 - t*w2 + w1*w2))
fb = conv(P4(t*w2^2*w1^2 + (t - w2)*w1 + t*w2))
assert D1 % fa^2 == 0 and D1 % fb == 0
# residue at the root of fa (double pole): fa = a1 (x - ra)
a1 = fa.leading_coefficient(); ra = -fa[0]/a1
g = N1 / (D1 // fa^2) / a1^2          # H1 = g / (x - ra)^2
gd = g.derivative()
res_a = K0(gd.numerator()(ra) / gd.denominator()(ra))
# residue at the small root of fb (simple pole): g2(r) / fb'(r), reduced mod fb
other = D1 // fb
assert other % fb != 0
# rho(x) = N1 / (other * fb'), reduced to alpha + beta x modulo fb
Kq = Kx.quotient(fb, "xb")
xb = Kq.gen()
inv = (Kq(other) * Kq(fb.derivative()))^(-1)
rho = (Kq(N1) * inv).lift()
alpha, beta = rho[0], rho[1]
A_, B_ = fb.leading_coefficient(), fb[1]          # fb = A x^2 + B x + C
Delta = B_^2 - 4*A_*fb[0]
assert Delta == (ww - tt)^2 - 4*tt^2*ww^3
# small root r = (-B - s)/(2A) with s ~ -B = w2 - t; residue = alpha + beta r
Arat = res_a + alpha + beta*(-B_)/(2*A_)
Brat = -beta/(2*A_)
print("H2 = A + B s computed; deg num A", Arat.numerator().degree(), " deg num B", Brat.numerator().degree())

# --- 3. cross-check [t^L] H2 against res_{w1=0} [t^L] H1 (both as rational functions of w2)
LMAX = 6
S.<z> = PowerSeriesRing(PolynomialRing(QQ, "w2").fraction_field(), default_prec=LMAX + 4)
W2 = S.base_ring().gen()
def tser(e):
    return S(e.numerator()(z, W2)) / S(e.denominator()(z, W2))
s_ser = ((W2 - z)^2 - 4*z^2*W2^3).sqrt() if False else (W2 - z) * (1 - 4*z^2*W2^3/(W2 - z)^2).sqrt()
H2_ser = tser(Arat) + tser(Brat) * s_ser
# independent: [t^L] H1 as rational in w1, w2; residue at w1 = 0 via Laurent expansion in w1
PL.<u> = LaurentSeriesRing(PolynomialRing(QQ, "w2").fraction_field(), default_prec=40)
W2b = PL.base_ring().gen()
SS.<zz> = PowerSeriesRing(PolynomialRing(QQ, ["w1", "w2"]).fraction_field(), default_prec=LMAX + 4)
H1_t = SS(H1.numerator().subs(w0=0)(zz, 0, SS.base_ring().gen(0), SS.base_ring().gen(1))) / SS(H1.denominator().subs(w0=0)(zz, 0, SS.base_ring().gen(0), SS.base_ring().gen(1)))
ok = True
for L in range(LMAX + 1):
    cL = H1_t[L]                     # rational in w1, w2
    nm, dn = cL.numerator(), cL.denominator()
    lau = PL(nm(u, W2b)) / PL(dn(u, W2b))
    r_indep = lau[-1]
    ok = ok and (r_indep == H2_ser[L])
    print("L=%d: residue check %s" % (L, r_indep == H2_ser[L]), flush=True)
assert ok

save((Arat, Brat), "/tmp/n3_H2.sobj")
print("stage-2 residue verified on t^0..t^%d" % LMAX)

# --- 4. the stage-3 identity P(H2) = D_w2 (C3 (H2)) in Q(t, w2)[s] / (s^2 - Delta)
T3, C3 = load("/tmp/n3_ct_w2.sobj")
Pop, Cop = T3[0], C3[0]
dD_t = Delta.derivative(tt) / (2*Delta)      # s_t = s * Delta_t / (2 Delta)
dD_w = Delta.derivative(ww) / (2*Delta)
def d_t(e):
    a, b = e
    return (a.derivative(tt), b.derivative(tt) + b*dD_t)
def d_w(e):
    a, b = e
    return (a.derivative(ww), b.derivative(ww) + b*dD_w)
def K0el(c):
    return K0(c.numerator()) / K0(c.denominator())
def add(e, f): return (e[0] + f[0], e[1] + f[1])
def scale(c, e): return (c*e[0], c*e[1])
H2 = (Arat, Brat)
# derivatives table Dt^i Dw2^j H2
cache = {(0, 0): H2}
def der(i, j):
    if (i, j) not in cache:
        cache[(i, j)] = d_t(der(i - 1, j)) if i > 0 else d_w(der(i, j - 1))
    return cache[(i, j)]
# P(H2): P = sum_i p_i(t) Dt^i
lhs = (K0(0), K0(0))
for i, c in enumerate(Pop.coefficients(sparse=False)):
    if c != 0:
        lhs = add(lhs, scale(K0el(c), der(i, 0)))
print("P(H2) computed", flush=True)
# C3(H2): C3 = sum c_{ij}(t, w2) Dt^i Dw2^j
CH = (K0(0), K0(0))
for (i, j), c in Cop.polynomial().dict().items():
    CH = add(CH, scale(K0el(c), der(i, j)))
print("C3(H2) computed", flush=True)
rhs = d_w(CH)
diff = (lhs[0] - rhs[0], lhs[1] - rhs[1])
print("P(H2) - D_w2(C3(H2)) == 0 :", diff[0] == 0 and diff[1] == 0)
assert diff[0] == 0 and diff[1] == 0
print("PROVED: P annihilates G = res_w2 res_w1 res_w0 H (stages 1-2 by explicit residues).")

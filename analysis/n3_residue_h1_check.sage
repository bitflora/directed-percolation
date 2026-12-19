# F29 cross-check of stage 1: [t^L] H1 equals res_{w0=0} [t^L] H, for L <= 6,
# with H1 = R(p0) / (w1 w2 - t (w1 + w2)), p0 = t w1 w2 / (w1 w2 - t (w1 + w2)).
P4.<t, w0, w1, w2> = QQ[]
F = P4.fraction_field()
t, w0, w1, w2 = F.gens()
R = (w1 - w0)*(w2 - w0)*(w2 - w1) / ((1 + w0)^2*(1 + w1)*w1*w2^2*(1 - w0*w1*w2))
H = R / (w0*w1*w2 - t*(w1*w2 + w0*w2 + w0*w1))
c1 = w1*w2 - t*(w1 + w2)
H1 = F((R / c1).subs(w0=t*w1*w2/c1))
LMAX = 6
B = PolynomialRing(QQ, ["w0", "w1", "w2"]).fraction_field()
S.<z> = PowerSeriesRing(B, default_prec=LMAX + 2)
b0, b1, b2 = B.gens()
def tser(e):
    return S(e.numerator()(z, b0, b1, b2)) / S(e.denominator()(z, b0, b1, b2))
Ht, H1t = tser(H), tser(H1)
C = PolynomialRing(QQ, ["w1", "w2"]).fraction_field()
Lw.<u> = LaurentSeriesRing(C, default_prec=60)
for L in range(LMAX + 1):
    cL = Ht[L]
    nm, dn = cL.numerator(), cL.denominator()
    lau = Lw(nm(u, C.gen(0), C.gen(1))) / Lw(dn(u, C.gen(0), C.gen(1)))
    ok = (lau[-1] == C(H1t[L].numerator()(0, C.gen(0), C.gen(1))) / C(H1t[L].denominator()(0, C.gen(0), C.gen(1))))
    print("L=%d: [t^L] H1 == res_{w0=0} [t^L] H : %s" % (L, ok), flush=True)
    assert ok
print("stage-1 residue verified on t^0..t^%d" % LMAX)

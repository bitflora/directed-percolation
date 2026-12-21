# F33: a proven ODE for the EGF of N_5 from the Wronskian form (F32).
#
#   E(x) = sum_L N_5(L) x^L / L! = sum_{K>=0} W_K(x),
#   W_K = Wronskian(T_K, ..., T_{K+4}),  T_s = sum_{m>=0} (-1)^m C(m+3,3) x^(m+s)/(m+s)!.
#
# T_s' = T_{s-1}, so with f = T_{K+4}: W_K = det[f^(4-i+j)]_{i,j=0..4}. The
# coefficients of T_s satisfy t(e+1)(e+1)(e-s+1) + (e-s+4) t(e) = 0 for every
# e >= 0, so
#     x f'' + (x - K - 3) f' - K f = 0,
#     T_{K+5} = (x f' + (x - K - 4) f) / (K + 1),    T_{K+3} = f'.
# Hence W_K = sum_r c_r(K, x) f^r f'^(5-r), a vector in the rank-6 module
# spanned by V_r = f^r f'^(5-r), with explicit first-order systems in d/dx and
# in K -> K + 1. This file builds them and checks the quintic form against the series.
#
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n5_wronskian.sage
import sys, time, json
from ore_algebra import *
t0 = time.time()

Rk.<K, x> = QQ[]
Fk = Rk.fraction_field()
K, x = Fk(K), Fk(x)
PF.<F0, F1> = Fk[]          # F0 = f = T_{K+4}, F1 = f'
fpp = (K*F0 - (x - K - 3)*F1) / x

def dx(p):
    """d/dx of a polynomial in F0, F1 with coefficients in Q(K, x)."""
    out = PF(0)
    for (i, j), c in p.dict().items():
        out += c.derivative(x) * F0^i * F1^j
        if i: out += c * i * F0^(i - 1) * F1^j * F1
        if j: out += c * j * F0^i * F1^(j - 1) * fpp
    return out

def sk(p):
    """K -> K + 1: f -> T_{K+5}, f' -> T_{K+4}."""
    g0 = (x*F1 + (x - K - 4)*F0) / (K + 1)
    out = PF(0)
    for (i, j), c in p.dict().items():
        out += c.subs(K=K + 1) * g0^i * F0^j
    return out

# derivatives f^(k) as polynomials (linear in F0, F1), k = 0..8
der = [F0]
for k in range(8):
    der.append(dx(der[-1]))
W = matrix(PF, 5, 5, lambda i, j: der[4 - i + j]).det()
assert W.is_homogeneous() and W.degree() == 5
basis = [F0^r * F1^(5 - r) for r in range(6)]
vec = lambda p: vector(Fk, [p.monomial_coefficient(m) for m in basis])
print("W_K as a quintic in (f, f'): built (%.0fs)" % (time.time() - t0), flush=True)

# --- check W_K against the series definition for K = 0..3
LM = 30
Ls.<xs> = LaurentSeriesRing(QQ, default_prec=LM + 10)
def T_ser(s):
    return sum(QQ((-1)^m * binomial(m + 3, 3)) / factorial(m + s) * xs^(m + s)
               for m in range(max(0, -s), LM + 1 - s)).add_bigoh(LM + 1 - 0) if True else 0
for KK in range(4):
    f0, f1 = T_ser(KK + 4), T_ser(KK + 3)
    val = Ls(0)
    for (i, j), c in W.dict().items():
        cc = c.subs(K=KK)
        val += Ls(cc.numerator().subs(x=xs)) / Ls(cc.denominator().subs(x=xs)) * f0^i * f1^j
    direct = matrix(Ls, 5, 5, lambda i, j: T_ser(KK + i).derivative(j)).det()
    diff = val - direct
    ok = diff.valuation() >= LM - 10
    print("K=%d: quintic form = Wronskian up to x^%d: %s (valuation of W_K: %s)" % (KK, LM - 11, ok, direct.valuation()), flush=True)
    assert ok

# The telescoping over K is done in n5_wr_telescope.sage, in the basis V. (ore_algebra's
# ct, run on the annihilating ideal of W_K in Q[K, x]<S_K, D_x>, returned the telescoper
# 1 with certificate 1/4, which would put S_K in the ideal; it does not, so that output
# was discarded.)
print("Wronskian form checked for K <= 3 (%.0fs)" % (time.time() - t0))

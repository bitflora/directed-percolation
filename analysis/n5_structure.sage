# F30: structure of the guessed d = 5 ODE (results/analysis/n5_ode.json):
# singular points, local exponents at the dominant ones, and the recurrence it
# implies (with the integer roots of its leading coefficient).
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n5_structure.sage
import json
from ore_algebra import *

load("analysis/n5_load.sage")
deq = load_n5_ode()
print("ODE order", deq.order(), "degree", deq.degree())
N = [ZZ(x) for x in json.load(open("results/analysis/n5_values1500.json"))["N"]]
S = PowerSeriesRing(QQ, "t", default_prec=len(N))
print("residual valuation:", deq(S(N, len(N))).valuation(), "of", len(N))
lc = deq.leading_coefficient()
print("leading coefficient factors:")
sings = []
for f, e in lc.factor():
    rts = f.roots(QQbar, multiplicities=False)
    print("  deg %d ^%d: |roots| %s" % (f.degree(), e, sorted(set(round(abs(CC(x)), 6) for x in rts))))
    if f.degree() <= 4:
        print("     ", f)
    sings += rts
print("singular points with |t| < 0.25:", sorted(set(round(abs(CC(x)), 6) for x in sings if abs(CC(x)) < 0.25)))
print("local basis monomials at t = 1/5:", deq.local_basis_monomials(QQ(1)/5))
rec = deq.to_S(OreAlgebra(ZZ["n"], "Sn"))
print("recurrence from the ODE: order", rec.order(), "degree", rec.degree())
lr = rec.leading_coefficient()
print("  leading coefficient integer roots:", sorted(set(x for x, _ in lr.roots(ZZ))))
print("  trailing coefficient integer roots:", sorted(set(x for x, _ in rec.coefficients(sparse=False)[0].roots(ZZ))))
x = polygen(QQ, "x")
cs = rec.coefficients(sparse=False)
char = sum(cs[i][rec.degree()] * x^i for i in range(len(cs)))
print("  characteristic polynomial:", char.factor())
for f, e in char.factor():
    for z in f.roots(QQbar, multiplicities=False):
        print("     root |%.6f| arg/pi %.5f mult %d" % (abs(CC(z)), CC(z).arg()/RR(pi), e))

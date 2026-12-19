# F28 step 2: check the proved ODE, locate its singularities, and get a
# rigorous asymptotic expansion of N_3(L) with an explicit error bound.
#
# Input: /tmp/n3_ode.sobj (from n3_certify.sage), exact N_3(L) for L <= 500
# (results/analysis/n3_values500.json, from the walk recursion of F25).
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n3_asymptotics.sage
import json
from ore_algebra import *
from ore_algebra.analytic.singularity_analysis import bound_coefficients

Nvals = json.load(open("results/analysis/n3_values500.json"))
ode = load("/tmp/n3_ode.sobj")[0]
Pt.<t> = QQ[]
Dop.<Dt> = OreAlgebra(Pt)
deq = Dop([Pt(c) for c in ode.coefficients(sparse=False)])
print("ODE order", deq.order(), "degree", deq.degree())

# 1. the ODE annihilates the exact series to high order
S.<z> = PowerSeriesRing(QQ, default_prec=480)
G = S(Nvals[:480], prec=480)
res = sum(Pt(c)(z) * G.derivative(i) for i, c in enumerate(deq.coefficients(sparse=False)))
print("ODE residual valuation on 480 exact terms:", res.valuation(), "(precision", res.prec(), ")")

# 2. singular points
lc = deq.leading_coefficient()
print("leading coefficient:", lc.factor())
for f, m in lc.factor():
    for r in f.roots(QQbar, multiplicities=False):
        print("  root", r, "|r| =", RR(abs(r)), "from factor of degree", f.degree())

# 3. local exponents at the expected dominant singularities
for r in [QQbar(1/3), QQbar(1/3*exp(2*pi*I/3)), QQbar(-1), QQbar(1/(-1+2*I))]:
    try:
        print("indicial polynomial at", r, ":", deq.indicial_polynomial(t - r if r in QQ else None) if r in QQ else "")
    except Exception as e:
        print("indicial at", r, "failed:", e)

# 4. recurrence
rec = deq.to_S(OreAlgebra(QQ['n'], 'Sn'))
print("recurrence order", rec.order(), "degree", rec.degree())
save(deq, "/tmp/n3_deq.sobj")

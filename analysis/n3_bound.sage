# F28 step 3: rigorous asymptotic expansion of N_3(L) with an explicit error
# bound (Melczer-Mezzarobba singularity analysis, ore_algebra), then a lower
# bound for |N_3(L)| in each residue class mod 3.
#
# known_analytic: every singular point of the ODE in the open disc |t| < 1/3.
# G is analytic there because |N_3(L)| <= 3^L (each walk step has 3 choices of
# weight +-1).
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n3_bound.sage
import json, sys
from ore_algebra import *
from ore_algebra.analytic.singularity_analysis import bound_coefficients

Nvals = json.load(open("results/analysis/n3_values500.json"))
deq = load("/tmp/n3_deq.sobj")
Pt = deq.base_ring()
t = Pt.gen()
lc = deq.leading_coefficient()
inside = [r for f, _ in lc.factor() for r in f.roots(QQbar, multiplicities=False) if abs(r) < 1/3]
print("known analytic:", inside)

ORDER = int(sys.argv[1]) if len(sys.argv) > 1 else 5
N0 = int(sys.argv[2]) if len(sys.argv) > 2 else 50
n0, terms = bound_coefficients(deq, Nvals[:60], order=ORDER, prec=200, n0=N0,
                               known_analytic=inside, output='list')
print("bound valid for n >=", n0)
for rho, ser in terms:
    print("rho =", rho, "  |rho| =", RR(abs(rho)))
    print("   ", ser)
open("/tmp/n3_bound_%d_%d.txt" % (ORDER, N0), "w").write(repr((n0, [(str(r), str(s)) for r, s in terms])))

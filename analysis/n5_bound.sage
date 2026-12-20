# F30: rigorous asymptotic expansion of N_5(n) from the guessed d = 5 ODE
# (Melczer-Mezzarobba singularity analysis, ore_algebra bound_coefficients).
#
# known_analytic:
#  - every singular point with |t| < 1/5: G is analytic there since |N_5(L)| <= 5^L;
#  - the apparent singular points (roots of the degree-58 factor of the leading
#    coefficient) with 1/5 < |t| < 0.2101: checked here to have a basis of
#    log-free power series solutions with distinct nonnegative integer
#    exponents, so every solution, G included, is analytic there.
# The dominant singularities are then the five points t = omega^k / 5, and the
# next one is the true singularity at |t| = 0.210087 (x^4 + 4x^3 + 6x^2 + 4x + 257).
#
# Needs ore_algebra with analysis/ore_algebra_sage10.7.patch, which (besides the
# F28 fixes) detours the path 0 -> hub off the ray through the apparent point
# t = -0.0414, and evaluates the big circle by direct summation (the d&c
# summation gives NaN there). The run used for F30 (ORDER 16, N0 10000, PREC 200)
# takes about 75 min; its output is results/analysis/n5_bound_16_10000.txt,
# with every circle point in results/analysis/n5_circle_16_10000.txt.
# Run in WSL: sage analysis/n5_bound.sage ORDER N0 [PREC [HALFSIDE]] [noexp]
import json, sys, time
import faulthandler, signal; faulthandler.register(signal.SIGUSR1)  # kill -USR1 dumps the stack
from ore_algebra import *
from ore_algebra.analytic.singularity_analysis import bound_coefficients

load("analysis/n5_load.sage")
deq = load_n5_ode()
lc = deq.leading_coefficient()
app = [f for f, e in lc.factor() if f.degree() == 58][0]
inside = [r for f, _ in lc.factor() for r in f.roots(QQbar, multiplicities=False) if abs(r) < 1/5]
near = [r for r in app.roots(QQbar, multiplicities=False) if 1/5 < abs(r) < 0.2101]
print("singular points inside |t| < 1/5:", len(inside), flush=True)
print("apparent points in the annulus:", [CC(r) for r in near], flush=True)
for r in near:
    mons = deq.local_basis_monomials(r)
    s = str(mons)
    assert "log" not in s, s
    print("  at %s: %s" % (CC(r), s[:200]), flush=True)
# Outer radius, by ore_algebra's own rule [DMM, (11)], but computed numerically:
# its exact QQbar comparisons with the degree-58 roots do not finish in hours.
CF = ComplexField(200)
exn = [CF(r) for f, _ in lc.factor() for r in f.roots(QQbar, multiplicities=False)]
dom = [CF(exp(2*pi*I*k/5))/5 for k in range(5)]
max_smallrad = min(abs(e - s) for s in dom for e in exn if abs(e - s) > 1e-30)
true_sing = [CF(r) for f, _ in lc.factor() if f.degree() != 58 for r in f.roots(QQbar, multiplicities=False)]
next_rad = min(abs(s) for s in true_sing if abs(s) > 0.2 + 1e-30)
RAD = QQ(floor(min(0.875*next_rad + 0.125*0.2, 0.2 + 0.75*max_smallrad) * 10^8)) / 10^8
print("closest exceptional point to a dominant one: %.6f; next true singularity |t| = %.6f; rad = %s"
      % (max_smallrad, next_rad, RAD), flush=True)
NOEXP = "noexp" in sys.argv  # skip the big-circle term (NOT rigorous; for a quick look)
ARGS = [a for a in sys.argv[1:] if a != "noexp"]
ORDER, N0 = int(ARGS[0]), int(ARGS[1])
PREC = int(ARGS[2]) if len(ARGS) > 2 else 300
HALF = QQ(ARGS[3]) if len(ARGS) > 3 else None  # half-side of the circle covering
Nvals = [ZZ(x) for x in json.load(open("results/analysis/n5_values1500.json"))["N"]]

# Same computation as ore_algebra's max_big_circle, but every circle point is
# recorded (results/analysis/n5_circle_*.txt), so a blow-up can be located.
import ore_algebra.analytic.singularity_analysis as SA
def max_big_circle_logged(deq, ini, dominant_sing, sing_data, rad, halfside):
    pairs = SA.numerical_sol_big_circle(deq, ini, dominant_sing, rad, halfside)
    covering, f_big_circle = zip(*pairs)
    out, worst = [], RBF.zero()
    for z, fz in zip(covering, f_big_circle):
        g = sum((z - rho)**(CBF(edata.val))
                * edata.initial_terms(Z=z - rho, L=(~(1 - z/rho)).log())
                for sdata in sing_data for rho in (CBF(sdata.rho),)
                for edata in sdata.expo_group_data)
        d = (g - fz).above_abs()
        out.append("%s | f = %s | g = %s | diff <= %s" % (z, fz, g, d))
        worst = worst.max(d)
    open("results/analysis/n5_circle_%d_%d.txt" % (ORDER, N0), "w").write("\n".join(out) + "\n")
    bad = [s for s in out if "nan" in s or "inf" in s]
    print("big circle: %d points, %d non-finite, max diff %s" % (len(out), len(bad), worst), flush=True)
    return worst
SA.max_big_circle = max_big_circle_logged

t0 = time.time()
n0, terms = bound_coefficients(deq, Nvals[:300], order=ORDER, prec=PREC, n0=N0,
                               known_analytic=inside + near, rad=RAD, halfside=HALF, output='list',
                               ignore_exponentially_small_term=NOEXP)
print("bound valid for n >= %s (%.0fs)" % (n0, time.time() - t0), flush=True)
for rho, ser in terms:
    print("rho =", rho, "  |rho| =", RR(abs(rho)))
    print("   ", str(ser)[:3000])
open("results/analysis/n5_bound_%d_%d%s%s.txt" % (ORDER, N0, "" if HALF is None else "_h",
                                                  "_noexp" if NOEXP else ""), "w").write(
    repr((n0, [(str(r), str(s)) for r, s in terms])))

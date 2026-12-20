# Shared loader: the guessed d = 5 ODE from results/analysis/n5_ode.json.
import json
from ore_algebra import *

def load_n5_ode():
    J = json.load(open("results/analysis/n5_ode.json"))
    r, D = J["order"], J["degree"]
    c = [ZZ(x) for x in J["coeffs_i_major"]]
    Pt = PolynomialRing(ZZ, "t"); t = Pt.gen()
    A = OreAlgebra(Pt, "Dt"); Dt = A.gen()
    return sum(sum(c[i*(D + 1) + j] * t^j for j in range(D + 1)) * Dt^i for i in range(r + 1))

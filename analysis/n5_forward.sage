# F30: run the recurrence implied by the guessed d = 5 ODE forward (exactly) and
# look for zeros of N_5(L). Leading coefficient roots are all negative (-79..-73),
# so the recurrence determines every term from the first 73.
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n5_forward.sage LMAX
import json, sys, time
from ore_algebra import *

LMAX = int(sys.argv[1])
N = [ZZ(x) for x in json.load(open("results/analysis/n5_values1500.json"))["N"]]
load("analysis/n5_load.sage")
rec = load_n5_ode().to_S(OreAlgebra(ZZ["n"], "Sn"))
r = rec.order()
t0 = time.time()
E = rec.to_list(N[:r], LMAX + 1)
print("computed to L = %d in %.0fs" % (LMAX, time.time() - t0))
print("agrees with the independent exact values for L <= 1500:", E[:len(N)] == N)
zeros = [L for L, v in enumerate(E) if v == 0]
print("zeros of N_5(L), L <= %d: %s" % (LMAX, zeros))
RRp = RealField(60)
for L in [2000, 5000, LMAX - 4, LMAX - 3, LMAX - 2, LMAX - 1, LMAX]:
    if L <= LMAX:
        print("L = %d (mod 5 = %d): N * L^12 / 5^L = %s" % (L, L % 5, RRp(E[L] * L^12 / 5^L)))
# sign pattern by residue mod 5 at the end
print("signs, last 10:", "".join("+" if E[L] > 0 else "-" for L in range(LMAX - 9, LMAX + 1)))

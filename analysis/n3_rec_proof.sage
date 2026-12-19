# F28 step 2b: the guessed order-6 recurrence of F27 follows from the proved ODE.
#
# rec17 = the recurrence of G's ODE (proved, n3_certify.sage), annihilating N_3.
# rec6  = the guessed recurrence (results/analysis/n3_recurrence.json).
# If rec17 = Q * rec6 exactly, M = rec6(N_3) satisfies Q(M) = 0. M(L) = 0 for
# L <= 394 by exact computation; if every integer root of Q's leading
# coefficient (after the shift) is below that window, M = 0 for all L.
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n3_rec_proof.sage
import json
from ore_algebra import *

deq = load("/tmp/n3_deq.sobj")
Rn.<n> = QQ[]
Rec.<Sn> = OreAlgebra(Rn)
rec17 = deq.to_S(Rec)
data = json.load(open("results/analysis/n3_recurrence.json"))
r, D, v = data["r"], data["D"], data["coeffs"]
rec6 = Rec([sum(v[i*(D + 1) + j]*n**j for j in range(D + 1)) for i in range(r + 1)])
print("rec17: order", rec17.order(), "degree", rec17.degree())
Q, rem = rec17.quo_rem(rec6)
print("right division remainder is zero:", rem.is_zero())
print("Q: order", Q.order())
lcQ = Q.leading_coefficient()
num = lcQ.numerator() if hasattr(lcQ, "numerator") else lcQ
roots = [rt for rt in Rn(num).roots(QQ, multiplicities=False) if rt in ZZ]
print("integer roots of Q's leading coefficient:", roots)
print("Q order + largest root + 1 =", Q.order() + max([0] + [int(x) for x in roots]) + 1, "(must be <= 395)")
lc6 = rec6.leading_coefficient()
print("rec6 leading coefficient integer roots:", [x for x in lc6.roots(QQ, multiplicities=False) if x in ZZ])

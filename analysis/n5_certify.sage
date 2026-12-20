# F30: the d = 5 analogue of n3_certify.sage (feasibility test of creative telescoping).
# R_d = prod_{i<j} (w_j - w_i) / (prod_j (1 + w_j)^(d-1-j) w_j^j (1 - prod_j w_j)),
# checked against N_5(L) for L <= 6. Each stage is saved as soon as it finishes.
#
# The d = 3 version follows.
#
# N_3(L) = CT_w [ R(w) Lambda(w)^L ] (F27), so
#   G(t) = CT_w [ R / (1 - t Lambda) ] = res_{w0,w1,w2} [ H ],
#   H = R / ((1 - t Lambda) w0 w1 w2),   Lambda = 1/w0 + 1/w1 + 1/w2,
#   R = (w1 - w0)(w2 - w0)(w2 - w1) / ((1 + w0)^2 (1 + w1) w1 w2^2 (1 - w0 w1 w2)).
#
# Creative telescoping (ore_algebra ideal.ct) with D_{w0}, then D_{w1}, then
# D_{w2}. Rigour: all expansions live in K = Q((w2))((w1))((w0))((t)), where
# every nonzero polynomial is invertible and [w_j^-1] D_{w_j} Q = 0 for every
# Q in K. A telescoper T with T - D_{w_j} C in the annihilator ideal therefore
# annihilates the residue in w_j, with no boundary terms. The expansion of H in
# K is the one used for N_3 (F27), since (1 + w), (1 - w0 w1 w2) and
# (1 - t Lambda) each have constant leading term in their outer variable.
#
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n5_certify.sage
import time
from ore_algebra import *

d = 5
P = PolynomialRing(ZZ, ["t"] + ["w%d" % j for j in range(d)])
A = OreAlgebra(P, *["D" + str(v) for v in P.gens()])
t = P.gen(0); W = P.gens()[1:]
Lam = sum(1/w for w in W)
R = prod(W[j] - W[i] for i in range(d) for j in range(i + 1, d)) / (
    prod((1 + W[j])^(d - 1 - j) * W[j]^j for j in range(d)) * (1 - prod(W)))
H = R / ((1 - t*Lam)*prod(W))

def first_order(F, x, D):
    q = F.derivative(x) / F
    return A(q.denominator()*D - q.numerator())

I = A.ideal([first_order(H, v, D) for v, D in zip(P.gens(), A.gens())])
t0 = time.time()

def to_poly_algebra(T, names):
    """Rebuild telescopers over ZZ[names], clearing denominators of each operator."""
    Pn = PolynomialRing(ZZ, names)
    An = OreAlgebra(Pn, *["D" + v for v in names])
    out = []
    for g in T:
        coeffs = g.coefficients()
        den = lcm([c.denominator() for c in coeffs])
        out.append(An(den*g))
    return An, out

names = ["w%d" % j for j in range(d)]
remaining = ["t"] + names[1:]
for name in names:
    B = I.ring()
    D = B.gen(B.variable_names().index("D" + name))
    T, C = I.ct(D, infolevel=1)
    print("telescoping in %s done after %.0f s: %d generators" % (name, time.time() - t0, len(T)), flush=True)
    save((T, C), "/tmp/n5_ct_%s.sobj" % name)
    if name != names[-1]:
        if name != names[0]:
            remaining.remove(name)
        An, gens = to_poly_algebra(T, remaining)
        I = An.ideal(gens)
final = T
print("final telescopers:", flush=True)
for g in final:
    print(g, flush=True)
save(final, "/tmp/n5_ode.sobj")

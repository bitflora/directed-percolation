# F28 step 1: prove a differential equation for G(t) = sum_L N_3(L) t^L.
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
# Run in WSL: /opt/mamba/envs/sage/bin/sage analysis/n3_certify.sage
import time
from ore_algebra import *

P.<t, w0, w1, w2> = ZZ[]
A.<Dt, Dw0, Dw1, Dw2> = OreAlgebra(P)
Lam = 1/w0 + 1/w1 + 1/w2
R = (w1 - w0)*(w2 - w0)*(w2 - w1) / ((1 + w0)^2*(1 + w1)*w1*w2^2*(1 - w0*w1*w2))
H = R / ((1 - t*Lam)*w0*w1*w2)

def first_order(F, x, D):
    q = F.derivative(x) / F
    return A(q.denominator()*D - q.numerator())

I = A.ideal([first_order(H, v, D) for v, D in ((t, Dt), (w0, Dw0), (w1, Dw1), (w2, Dw2))])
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

remaining = ["t", "w1", "w2"]
for name in ("w0", "w1", "w2"):
    B = I.ring()
    D = B.gen(B.variable_names().index("D" + name))
    T, C = I.ct(D, infolevel=1)
    print("telescoping in %s done after %.0f s: %d generators" % (name, time.time() - t0, len(T)), flush=True)
    save((T, C), "/tmp/n3_ct_%s.sobj" % name)
    if name != "w2":
        if name == "w1":
            remaining.remove("w1")
        An, gens = to_poly_algebra(T, remaining)
        I = An.ideal(gens)
final = T
print("final telescopers:", flush=True)
for g in final:
    print(g, flush=True)
save(final, "/tmp/n3_ode.sobj")

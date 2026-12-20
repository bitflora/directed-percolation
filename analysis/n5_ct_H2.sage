# F31: creative telescoping for the last three stages (w2, w3, w4) of the d = 5
# integral, starting from the explicit stage-2 residue H2 = A + B s of
# n5_residues.sage (s^2 = Delta, s the branch of sqrt(Delta) in K).
#
# A and B s are each hyperexponential in (t, w2, w3, w4): B s has logarithmic
# derivatives B_x/B + Delta_x/(2 Delta). G = res_{w2,w3,w4} A + res_{w2,w3,w4} B s,
# so the product of telescopers (or their LCLM) annihilates G. The rigour argument is
# that of n5_certify.sage: in K every certificate C(term) is an element of K
# (a rational function times s), so [w^-1] D_w (C term) = 0 and no boundary terms arise.
#
# Run in WSL: sage analysis/n5_ct_H2.sage PART IN.sobj OUTPREFIX   (PART = A or B)
import sys, time
from ore_algebra import *
part, src, outp = sys.argv[1], sys.argv[2], sys.argv[3]
Arat, Brat, Delta, a, b, c = load(src)
K0 = Arat.parent()
P = PolynomialRing(ZZ, [str(g) for g in K0.gens()])      # t, w2, w3, w4
Alg = OreAlgebra(P, *["D" + str(v) for v in P.gens()])
F = P.fraction_field()
conv = lambda e: F(e.numerator()) / F(e.denominator())
A_, B_, D_ = conv(Arat), conv(Brat), conv(Delta)

def logder(v):
    if part == "A":
        return A_.derivative(v) / A_
    return B_.derivative(v) / B_ + D_.derivative(v) / (2*D_)

gens = []
for v, Dv in zip(P.gens(), Alg.gens()):
    q = logder(v)
    gens.append(Alg(q.denominator()*Dv - q.numerator()))
I = Alg.ideal(gens)
t0 = time.time()
names = [str(v) for v in P.gens()]
remaining = list(names)
for name in ["w2", "w3", "w4"]:
    B = I.ring()
    D = B.gen(B.variable_names().index("D" + name))
    T, C = I.ct(D, infolevel=1)
    print("part %s: telescoping in %s done after %.0f s: %d generators" % (part, name, time.time() - t0, len(T)), flush=True)
    save((T, C), "%s_%s_%s.sobj" % (outp, part, name))
    if name != "w4":
        remaining.remove(name)
        Pn = PolynomialRing(ZZ, remaining)
        An = OreAlgebra(Pn, *["D" + v for v in remaining])
        new = []
        for g in T:
            den = lcm([cc.denominator() for cc in g.coefficients()])
            new.append(An(den*g))
        I = An.ideal(new)
print("final telescopers for part %s:" % part, flush=True)
for g in T:
    print("  order %d, degree %d" % (g.order(), g.degree()), flush=True)
save(T, "%s_%s_final.sobj" % (outp, part))

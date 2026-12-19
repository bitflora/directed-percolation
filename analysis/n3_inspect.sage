# Inspect the saved creative-telescoping output (telescopers T, certificates C) per stage.
from ore_algebra import *
for name in ("w0", "w1", "w2"):
    T, C = load("/tmp/n3_ct_%s.sobj" % name)
    print("stage", name, ":", len(T), "telescopers; T in", T[0].parent())
    for i, (g, c) in enumerate(zip(T, C)):
        print("  T[%d] exponents %s" % (i, g.exponents()))
        print("  C[%d] in %s; exponents %s; size %d chars" % (i, c.parent(), c.exponents() if hasattr(c, "exponents") else "-", len(str(c))))
        dens = set(str(co.denominator().factor())[:120] for co in c.coefficients())
        print("     certificate coefficient denominators (%d distinct):" % len(dens), list(dens)[:4])

"""Exact-form tests at the 220-term precision (M6, F21).

1. Re-test the published proposals (S08 rationals, N08 golden-ratio forms,
   tau_1 = 1) against this work's estimates.
2. Simple-form search over a class declared here, before looking at matches:
     R(Q)    rationals p/q in lowest terms with q <= Q;
     S(H, D) quadratic surds (a + b sqrt(d)) / c with d squarefree, 2 <= d <= D,
             |a| <= H, 1 <= b <= H (either sign via a), 1 <= c <= H, in lowest terms.
   A "match" is a member within k standard errors. The expected number of
   chance matches is the local density of the class (counted in a window of
   +-0.01 around the estimate) times the width 2 k sigma. A match is claimed only
   if the expected number is far below 1 and the match survives at tighter k.

Usage: python exact_forms.py [-o out.json]
"""
import argparse
import json
from fractions import Fraction
from math import gcd, isqrt, sqrt

# This work: F18 (bond, 220 terms), F19 (site, 190), F20 (scaling), F16 (wall, 130).
EST = {
    "gamma": (2.277732, 5e-6),
    "nu_par": (1.733850, 3e-6),
    "nu_perp": (1.096849, 4e-6),
    "beta": (0.276484, 4e-6),
    "delta": (0.159462, 3e-6),
    "z": (1.580755, 6e-6),
    "tau_1": (1.00012, 1e-5),
    "pc_bond": (0.644700187, 2e-9),
    "pc_site": (0.70548521, 2e-8),
}
# Jensen 1999 (S01, S02) for comparison.
J99 = {"gamma": (2.277730, 5e-6), "nu_par": (1.733847, 6e-6), "nu_perp": (1.096854, 4e-6),
       "beta": (0.276486, 8e-6), "z": (1.580745, 1e-5), "tau_1": (1.00014, 2e-5),
       "pc_bond": (0.644700185, 5e-9), "pc_site": (0.70548522, 4e-8)}

PROPOSALS = [
    ("gamma", "41/18", 41 / 18, "S08"),
    ("nu_perp", "79/72", 79 / 72, "S08"),
    ("nu_par", "26/15", 26 / 15, "S08"),
    ("z", "(26/15)/(79/72) = 1872/1185", (26 / 15) / (79 / 72), "S08, implied"),
    ("beta", "(26/15 + 79/72 - 41/18)/2 = 199/720", (26 / 15 + 79 / 72 - 41 / 18) / 2, "S08, implied"),
    ("beta", "(1 - 1/sqrt5)/2", (1 - 1 / sqrt(5)) / 2, "N08 (approximation)"),
    ("pc_bond", "(sqrt5 - 1)/2", (sqrt(5) - 1) / 2, "N08 (approximation)"),
    ("tau_1", "1", 1.0, "S02 conjecture"),
]


def squarefree(n):
    return all(n % (p * p) for p in range(2, isqrt(n) + 1))


def rationals_near(x, w, Q):
    out = []
    for q in range(1, Q + 1):
        lo, hi = int((x - w) * q) - 1, int((x + w) * q) + 2
        for p in range(lo, hi + 1):
            if gcd(p, q) == 1 and abs(p / q - x) <= w:
                out.append((f"{p}/{q}", p / q))
    return out


def surds_near(x, w, H, D):
    out = []
    for d in (d for d in range(2, D + 1) if squarefree(d)):
        r = sqrt(d)
        for c in range(1, H + 1):
            for b in range(1, H + 1):
                # (a + b r)/c in [x - w, x + w]  ->  a in [c(x - w) - b r, c(x + w) - b r]
                for sgn in (1, -1):
                    lo = int(c * (x - w) - sgn * b * r) - 1
                    hi = int(c * (x + w) - sgn * b * r) + 1
                    for a in range(max(lo, -H), min(hi, H) + 1):
                        if gcd(gcd(abs(a), b), c) != 1:
                            continue
                        v = (a + sgn * b * r) / c
                        if abs(v - x) <= w:
                            s = "+" if sgn > 0 else "-"
                            out.append((f"({a} {s} {b}*sqrt{d})/{c}", v))
    return out


def search(x, sig, cls, k_list=(2, 3)):
    W = 0.01
    pool = cls(x, W)
    density = len(pool) / (2 * W)
    rows = []
    for k in k_list:
        hits = sorted([(abs(v - x) / sig, n, v) for n, v in pool if abs(v - x) <= k * sig])
        rows.append({"k": k, "expected": density * 2 * k * sig,
                     "matches": [{"form": n, "value": v, "sigma": round(s, 2)} for s, n, v in hits]})
    return {"density_per_unit": density, "rows": rows}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--Q", type=int, default=200)
    ap.add_argument("--H", type=int, default=12)
    ap.add_argument("--D", type=int, default=30)
    ap.add_argument("-o")
    a = ap.parse_args()

    out = {"class": {"rationals_qmax": a.Q, "surds_H": a.H, "surds_D": a.D}, "proposals": [], "search": {}}
    print("Proposals")
    for q, form, v, src in PROPOSALS:
        x, s = EST[q]
        xj, sj = J99.get(q, (None, None))
        rec = {"quantity": q, "form": form, "value": v, "source": src, "estimate": x, "error": s,
               "sigma": (v - x) / s, "sigma_J99": (v - xj) / sj if xj is not None else None}
        out["proposals"].append(rec)
        print(f"  {q:8s} {form:38s} {v:.9f}  est {x}({s:g})  {rec['sigma']:+9.1f} sigma"
              + (f"   [J99 {rec['sigma_J99']:+.1f}]" if xj is not None else ""))

    print(f"\nSearch: rationals q <= {a.Q}; surds |a|,b,c <= {a.H}, squarefree d <= {a.D}")
    for q, (x, s) in EST.items():
        r = search(x, s, lambda x, w: rationals_near(x, w, a.Q))
        u = search(x, s, lambda x, w: surds_near(x, w, a.H, a.D))
        out["search"][q] = {"estimate": x, "error": s, "rationals": r, "surds": u}
        for lab, res in (("R", r), ("S", u)):
            for row in res["rows"]:
                m = ", ".join(f"{h['form']} ({h['sigma']})" for h in row["matches"]) or "-"
                print(f"  {q:8s} {lab} k={row['k']}  expected {row['expected']:.3g}  matches: {m}")
    if a.o:
        json.dump(out, open(a.o, "w"), indent=1)


if __name__ == "__main__":
    main()

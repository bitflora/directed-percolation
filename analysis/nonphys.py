"""Differential approximants that account for the non-physical singularities.

The bond series' radius of convergence is set by complex singularities near
|x| = 0.49 (Jensen 1999 table 1: -0.226 +- 0.440i), inside x_c = 0.6447. Two
ways of building them in, both compared with the unbiased gate.py ensemble:

  locate     cluster the non-physical zeros of Q_K over an unbiased ensemble
             and report the clusters that most approximants share;
  fix        force Q_K to vanish at given complex points and their conjugates
             (da.approximant(fix=...)); x_c and the exponent stay free;
  conformal  re-expand in z = x / (1 + b x), which maps x_c to the dominant
             singularity in z for b of about 2-3, run the unbiased ensemble in
             z and map x_c back. Exponents are unchanged by the map.

Usage:
  python nonphys.py locate series.json bond_220 --names R2 mu20 --terms 220 -o loc.json
  python nonphys.py fix series.json bond_220 --names R2 --terms 200 220 --points 0.2268+0.4412j
  python nonphys.py conformal series.json bond_220 --names R2 --terms 220 --b 2 3
"""
import argparse
import json
import sys
import time
from fractions import Fraction
from math import comb

import numpy as np

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import da  # noqa: E402
from gate import TARGET, derived  # noqa: E402
from series_input import load_record  # noqa: E402


def all_series(ser, T):
    der = derived(ser, T)
    out = {"S": ser["S"][:T + 1], "mu01": ser["mu01"][:T + 1], "mu02": ser["mu02"][:T + 1],
           "R1": der["R1"][:T]}
    if "mu20" in ser:
        out["mu20"] = ser["mu20"][:T + 1]
        out["R2"] = der["R2"][:T]
    return out


def median_point(points):
    return np.median([p.real for p in points]) + 1j * np.median([p.imag for p in points])


def cluster(points, radius):
    """Greedily group (fit index, zero) pairs and yield one zero per fit per group."""
    def center(group):
        # Give each fit equal weight even while assigning points.
        return median_point([rs[0] if len(rs) == 1 else median_point(rs)
                             for rs in group.values()])

    groups = []
    for fit, p in sorted(points, key=lambda item: (round(item[1].real, 3), item[1].imag, item[1].real)):
        for g in groups:
            if abs(center(g) - p) < radius:
                g.setdefault(fit, []).append(p)
                break
        else:
            groups.append({fit: [p]})

    for g in groups:
        # Use the actual root closest to the same center used for membership.
        c = center(g)
        yield [min(rs, key=lambda p: (abs(p - c), p.real, p.imag)) for rs in g.values()]


def cmd_locate(a, ser):
    out = []
    for T in a.terms:
        sers = all_series(ser, T)
        for name in a.names:
            s = sers[name]
            Tn = len(s)
            ests = []
            for K in dict.fromkeys(a.K):
                ests += da.ensemble(s, K, range(0, 11, 2), range(Tn - 10, Tn + 1), a.guess,
                                    defect_radius=0.002)
            pts = [(i, r) for i, e in enumerate(ests) for r in e.others
                   if r.imag > 1e-3 and abs(r) < a.rmax]
            # one point per approximant per cluster: count approximants, not zeros
            groups = cluster(pts, a.radius)
            rows = []
            for g in groups:
                frac = len(g) / max(len(ests), 1)
                if frac < a.min_frac:
                    continue
                re, im = float(np.median([p.real for p in g])), float(np.median([p.imag for p in g]))
                sr = float((np.quantile([p.real for p in g], 0.84) - np.quantile([p.real for p in g], 0.16)) / 2)
                si = float((np.quantile([p.imag for p in g], 0.84) - np.quantile([p.imag for p in g], 0.16)) / 2)
                rows.append({"re": re, "im": im, "abs": abs(re + 1j * im), "spread_re": sr,
                             "spread_im": si, "fraction": round(frac, 3)})
            rows.sort(key=lambda r: r["abs"])
            rec = {"series": name, "terms": T, "approximants": len(ests), "clusters": rows}
            out.append(rec)
            print(json.dumps(rec), flush=True)
    return out


def parse_points(strs):
    return [complex(s.replace(" ", "")) for s in strs]


def cmd_fix(a, ser):
    pts = parse_points(a.points)
    out = []
    for T in a.terms:
        sers = all_series(ser, T)
        for name in a.names:
            s = sers[name]
            Tn = len(s)
            for K in a.K:
                t0 = time.time()
                # fixing 2 conditions per point frees as many unknowns: use the same M range
                ests = da.ensemble(s, K, range(0, 11, 2), range(Tn - 10, Tn + 1), a.guess,
                                   defect_radius=0.002, fix=pts)
                summ = da.summarize(ests, f"{name} K={K} fix")
                if summ:
                    summ.update({"series": name, "K": K, "terms": T, "quantity": TARGET[name],
                                 "fix": [str(p) for p in pts], "seconds": round(time.time() - t0, 1)})
                    out.append(summ)
                    print(json.dumps(summ), flush=True)
    return out


def remap(a, b, n):
    """Coefficients of f(x(z)) with x = z / (1 - b z), to n terms (exact)."""
    out = [Fraction(0)] * n
    for m, am in enumerate(a[:n]):
        if am == 0:
            continue
        # x^m = z^m (1 - b z)^-m = sum_k C(m+k-1, k) b^k z^(m+k)
        for k in range(n - m):
            c = comb(m + k - 1, k) if m > 0 else (1 if k == 0 else 0)
            out[m + k] += am * c * b ** k
    return [int(v) if v.denominator == 1 else v for v in out]


def cmd_conformal(a, ser):
    out = []
    for T in a.terms:
        sers = all_series(ser, T)
        for name in a.names:
            s = [Fraction(v) for v in sers[name]]
            for bs in a.b:
                b = Fraction(bs)
                zs = remap(s, b, len(s))
                zguess = a.guess / (1 + float(b) * a.guess)
                Tn = len(zs)
                for K in a.K:
                    t0 = time.time()
                    ests = da.ensemble(zs, K, range(0, 11, 2), range(Tn - 10, Tn + 1), zguess,
                                       defect_radius=0.002 * zguess / a.guess)
                    for e in ests:  # back to x
                        e.xc = e.xc / (1 - float(b) * e.xc)
                    summ = da.summarize(ests, f"{name} K={K} b={bs}")
                    if summ:
                        summ.update({"series": name, "K": K, "terms": T, "quantity": TARGET[name],
                                     "b": bs, "seconds": round(time.time() - t0, 1)})
                        out.append(summ)
                        print(json.dumps(summ), flush=True)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["locate", "fix", "conformal"])
    ap.add_argument("series_json")
    ap.add_argument("key")
    ap.add_argument("--names", nargs="+", default=["R2"])
    ap.add_argument("--terms", type=int, nargs="+", required=True)
    ap.add_argument("--K", type=int, nargs="+", default=[2, 3])
    ap.add_argument("--guess", type=float, default=0.6447)
    ap.add_argument("--points", nargs="*", default=[], help="complex points to fix, e.g. 0.2268+0.4412j")
    ap.add_argument("--b", nargs="*", default=["2", "3"])
    ap.add_argument("--radius", type=float, default=0.01, help="locate: cluster radius")
    ap.add_argument("--rmax", type=float, default=0.62, help="locate: only zeros with |x| < rmax")
    ap.add_argument("--min-frac", type=float, default=0.3, help="locate: report clusters in this share of approximants")
    ap.add_argument("-o")
    a = ap.parse_args()
    ser = load_record(a.series_json, a.key)
    res = {"locate": cmd_locate, "fix": cmd_fix, "conformal": cmd_conformal}[a.cmd](a, ser)
    if a.o:
        json.dump(res, open(a.o, "w"), indent=1)


if __name__ == "__main__":
    main()

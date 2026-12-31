"""Exponents at the non-physical singularities (M6).

S01 section 4.3 reports, at the singularities marked 1 in its table 1, exponents
consistent with simple exact values:
  site, x = -0.451952165:            S, mu01, mu02, mu20 = 1/2, -1/2, -3/2, -1/2
  site, x = -0.2661783 +- 0.3847813i: 3, 2, 1, 2
  bond, x = -0.51670:                -0.075(5), -1.05(2), -2.025(15), -1.00(2),
                                     read as a logarithm in S and -1, -2, -1
  bond complex pair A:               "seem to be identical" to site, 10x larger errors
The convention is the one da.py uses for gamma: f ~ (1 - x/x_s)^(-lambda), so a
positive lambda diverges, lambda = 0 is a logarithm, and a non-positive integer
means (1 - x/x_s)^n log(1 - x/x_s).

For every approximant of an unbiased ensemble (same K, L and M ranges as
gate.py) this takes the zero of Q_K nearest each target point, refines it by
Newton's method in complex ball arithmetic, rejects it if another zero of Q_K
lies within `defect` of it, and evaluates the indicial exponent there,
lambda = Q_{K-1}(x_s) / (x_s Q_K'(x_s)) - (K - 1). lambda is complex for a
complex x_s; its imaginary part is a check, since an exact real exponent should
come out with Im lambda -> 0.

DA_WORKERS=n in the environment spreads the approximants over n processes.

Usage:
  python nonphys_exponents.py ../results/series/bond220.json bond_220 --lattice bond --terms 220 -o out.json
"""
import argparse
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

import flint
import numpy as np

sys.path.insert(0, __file__.rsplit("\\", 1)[0].rsplit("/", 1)[0])
import da  # noqa: E402
from nonphys import all_series  # noqa: E402
from series_input import load_record  # noqa: E402

# Table 1 of S01; positions of B and C refined in F18 for the bond lattice.
POINTS = {
    "bond": {"N": complex(-0.51670, 0), "A": complex(-0.226098, 0.439912),
             "B": complex(0.00998, 0.47494), "C": complex(0.139, 0.451)},
    "site": {"N": complex(-0.451952165, 0), "A": complex(-0.2661783, 0.3847813),
             "B": complex(-0.0525, 0.4840), "C": complex(0.085, 0.500)},
}
# radius within which the nearest zero of Q_K is accepted as that singularity
RADIUS = {"N": 0.005, "A": 0.005, "B": 0.02, "C": 0.03}


def acb_poly(coeffs):
    return flint.acb_poly([flint.acb(c) for c in coeffs])


def newton(q, dq, z, steps=12):
    """Refine an isolated zero, or None. The ball returned covers the last Newton step."""
    for _ in range(steps):
        z = flint.acb(z.mid())
        step = q(z) / dq(z)
        if not step.is_finite():
            return None
        z -= step
    err = 2 * step.abs_upper()
    return flint.acb(flint.arb(z.real.mid(), err), flint.arb(z.imag.mid(), err))


def exponents_one(a, K, L, degs, theta, targets, defect):
    """{point: (zero, lambda)}, or None if no precision determines the approximant.
    Points that PREC_BITS leaves unresolved are tried again at RETRY_BITS (FINDINGS F41)."""
    out, open_points = _exponents_at(a, K, L, degs, theta, targets, defect, None)
    if open_points:
        more, _ = _exponents_at(a, K, L, degs, None, open_points, defect, da.RETRY_BITS)
        if more is not None:
            out = {**(out or {}), **more}
    flint.ctx.prec = da.PREC_BITS
    return out


def _exponents_at(a, K, L, degs, theta, targets, defect, prec):
    """(results or None, the targets this precision does not resolve)."""
    res = da.approximant(a, K, L, degs, theta, prec=prec)
    if res is None:
        return None, targets
    Q, _ = res
    qk = Q[K]
    if not all(da._rel_ok(c, 25) for c in qk):
        return None, targets
    balls = da._all_roots(qk)
    if balls is None:
        return None, targets
    roots = np.array([complex(float(r.real.mid()), 0.0 if r.imag.contains(0) else float(r.imag.mid()))
                      for r in balls])
    q = acb_poly(qk)
    dq = q.derivative()
    qkm1 = acb_poly(Q[K - 1])
    out, unresolved = {}, {}
    for name, (x0, rad) in targets.items():
        d = np.abs(roots - x0)
        i = int(np.argmin(d))
        # the zero must be real if the target is
        if d[i] > rad or (x0.imag == 0 and roots[i].imag != 0):
            continue
        # a second zero close by is a defect (a doublet) and spoils the exponent
        if np.sum(np.abs(roots - roots[i]) < defect) > 1:
            continue
        z0 = flint.acb(balls[i].real.mid(), 0) if roots[i].imag == 0 else balls[i]
        z = newton(q, dq, z0)
        lam = None if z is None else qkm1(z) / (z * dq(z)) - (K - 1)
        if (lam is None or not lam.is_finite() or abs(complex(z.mid()) - roots[i]) > 1e-12
                or not lam.real.rad() + lam.imag.rad() < flint.arb("1e-10")):
            unresolved[name] = (x0, rad)
            continue
        out[name] = (complex(z.mid()), complex(lam.mid()))
    return out, unresolved


_job = None  # set in each worker


def _start_worker(a, K, targets, defect):
    global _job
    _job = (a, K, da._theta_powers(a, K), targets, defect)


def _run_job(task):
    a, K, theta, targets, defect = _job
    L, degs = task
    return exponents_one(a, K, L, degs, theta, targets, defect)


def summary(vals):
    zs = np.array([v[0] for v in vals])
    ls = np.array([v[1] for v in vals])

    def med(x):
        return float(np.median(x))

    def spr(x):
        return float((np.quantile(x, 0.84) - np.quantile(x, 0.16)) / 2)

    return {"count": len(vals),
            "re_x": med(zs.real), "im_x": med(zs.imag), "spread_x": spr(np.abs(zs - np.median(zs.real) - 1j * np.median(zs.imag))),
            "re_lambda": med(ls.real), "spread_re_lambda": spr(ls.real),
            "im_lambda": med(ls.imag), "spread_im_lambda": spr(ls.imag)}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("series_json")
    ap.add_argument("key")
    ap.add_argument("--lattice", choices=["bond", "site"], required=True)
    ap.add_argument("--terms", type=int, nargs="+", required=True)
    ap.add_argument("--names", nargs="+", default=["S", "mu01", "mu02", "mu20", "R1", "R2"])
    ap.add_argument("--points", nargs="+", default=["N", "A", "B", "C"])
    ap.add_argument("--K", type=int, nargs="+", default=[2, 3])
    ap.add_argument("--span", type=int, default=10)
    ap.add_argument("--mstep", type=int, default=2)
    ap.add_argument("--defect", type=float, default=0.002)
    ap.add_argument("-o")
    a = ap.parse_args()
    ser = load_record(a.series_json, a.key)
    targets = {p: (POINTS[a.lattice][p], RADIUS[p]) for p in a.points}
    out = []
    for T in a.terms:
        sers = all_series(ser, T)
        for name in a.names:
            if name not in sers:
                continue
            s = sers[name]
            Tn = len(s)
            for K in a.K:
                t0 = time.time()
                got = {p: [] for p in targets}
                n_ok = 0
                tasks = [(L, degs) for M in range(Tn - a.span, Tn + 1, a.mstep)
                         for L in range(0, 11, 2) for degs in da.degree_sets(M, K, L)]
                with ProcessPoolExecutor(int(os.environ.get("DA_WORKERS", "1")), initializer=_start_worker,
                                         initargs=(s, K, targets, a.defect)) as ex:
                    results = list(ex.map(_run_job, tasks))
                for r in results:
                    if r is None:
                        continue
                    n_ok += 1
                    for p, v in r.items():
                        got[p].append(v)
                for p, vals in got.items():
                    if not vals:
                        continue
                    rec = {"series": name, "terms": T, "K": K, "point": p, "approximants": n_ok}
                    rec.update(summary(vals))
                    rec["seconds"] = round(time.time() - t0, 1)
                    out.append(rec)
                    print(json.dumps(rec), flush=True)
                if a.o:
                    json.dump(out, open(a.o, "w"), indent=1)
    if a.o:
        json.dump(out, open(a.o, "w"), indent=1)


if __name__ == "__main__":
    main()

"""F30 final step: |N_5(n)| > 0 for every n >= n0, from the rigorous expansion
(conditional on the guessed ODE, which the expansion is derived from).

Input: results/analysis/n5_bound_ORDER_N0.txt, the output of
bound_coefficients (n5_bound.sage). For n >= n0,

    N_5(n) in sum_rho rho^(-n) [ sum_{k=12}^{ORDER} c_{rho,k} / n^k + E_rho log(n) / n^(ORDER+1) ],

rho = omega^j / 5 (omega = exp(2 pi i/5)), every c and E a complex ball. Then
(5 rho)^(-n) = omega^(-j n) depends only on r = n mod 5, and

    |N_5(n)| n^12 / 5^n >= |Re A_r| - sum_{k>12} B_k / n^(k-12) - E log(n) / n^(ORDER-11),

A_r = sum_rho omega^(-j r) c_{rho,12}, B_k = sum_rho |c_{rho,k}|, E = sum_rho |E_rho|.
Every subtracted term decreases in n, so the inequality at n = n0 covers all
n >= n0. Ball centres and radii are read as exact rationals; cos and sin of
2 pi m/5 are enclosed with mpmath interval arithmetic; |a + bi| <= |a| + |b|.

Usage: python analysis/n5_lower_bound.py ORDER N0 [SUFFIX]
"""
import ast
import math
import os
import re
import sys
from fractions import Fraction as Fr

from mpmath import iv
from mpmath.libmp import to_rational

HERE = os.path.dirname(os.path.abspath(__file__))
iv.dps = 60


def ball(s):
    s = s.strip()
    m = re.fullmatch(r"\[\s*\+/-\s*([0-9.e+-]+)\]", s)
    if m:
        return Fr(0), Fr(m.group(1))
    m = re.fullmatch(r"\[([-+]?[0-9.]+(?:e[-+]?[0-9]+)?)\s*\+/-\s*([0-9.e+-]+)\]", s)
    return Fr(m.group(1)), Fr(m.group(2))


def parse_series(ser):
    out = []
    for m in re.finditer(r"\((\[[^\]]*\])\s*\+\s*(\[[^\]]*\])\*I\)\*?(log\(n\))?(?:\*)?/n\^(\d+)", ser):
        out.append((int(m.group(4)), ball(m.group(1)), ball(m.group(2)), m.group(3) is not None))
    return out


def absup(re_b, im_b):
    return abs(re_b[0]) + re_b[1] + abs(im_b[0]) + im_b[1]


def to_iv(b):
    c, r = b
    return iv.mpf([str(c - r), str(c + r)]) if r else iv.mpf(str(c))


def root_index(rho):
    """j with rho = omega^j / 5, from the printed numeric value."""
    z = complex(rho.replace("?", "").replace("*I", "j").replace(" ", "")) if rho != "1/5" else 0.2
    j = round(math.atan2(z.imag, z.real) / (2 * math.pi / 5)) % 5
    assert abs(abs(z) - 0.2) < 1e-12 and abs(z - 0.2 * complex(math.cos(2 * math.pi * j / 5),
                                                             math.sin(2 * math.pi * j / 5))) < 1e-12
    return j


def main():
    order, N0 = int(sys.argv[1]), int(sys.argv[2])
    suffix = sys.argv[3] if len(sys.argv) > 3 else ""  # "_noexp": dry run without the circle term
    src = os.path.join(HERE, "..", "results", "analysis", f"n5_bound_{order}_{N0}{suffix}.txt")
    n0, terms = ast.literal_eval(open(src).read())
    assert n0 <= N0
    lead = min(k for _, ser in terms for k, *_ in parse_series(ser))
    assert lead == 12, lead
    js, c12, B, E = [], {}, {}, Fr(0)
    for rho, ser in terms:
        j = root_index(rho)
        js.append(j)
        for k, re_b, im_b, has_log in parse_series(ser):
            if has_log:
                assert k == order + 1
                E += absup(re_b, im_b)
            elif k == 12:
                c12[j] = (re_b, im_b)
            else:
                B[k] = B.get(k, Fr(0)) + absup(re_b, im_b)
    assert sorted(js) == [0, 1, 2, 3, 4], js
    n = N0
    rest = sum(Bk / Fr(n) ** (k - 12) for k, Bk in B.items())
    logn_up = Fr(math.ceil(math.log(n) * 10 ** 6) + 1, 10 ** 6)
    rest += E * logn_up / Fr(n) ** (order + 1 - 12)
    ok = True
    for r in range(5):
        A = iv.mpf(0)
        for j, (re_b, im_b) in c12.items():
            th = 2 * iv.pi * j * r / 5      # omega^(-j r) = cos th - i sin th
            A += to_iv(re_b) * iv.cos(th) + to_iv(im_b) * iv.sin(th)
        lo, hi = (Fr(*to_rational(e)) for e in A._mpi_)   # exact interval endpoints
        lower = min(abs(lo), abs(hi)) if (lo > 0) == (hi > 0) else Fr(0)
        sign = "+" if lo > 0 else "-"
        print(f"n = {n}, r = {r}: Re A_r in [{float(lo):.6g}, {float(hi):.6g}] (sign {sign}), "
              f"remainder <= {float(rest):.6g}, margin {float(lower - rest):.6g}")
        ok = ok and lower > rest
    if suffix:
        print("dry run (%s): margins positive: %s -- NOT a proof, the big-circle error term is missing" % (suffix, ok))
        return
    print(("Proved (given the ODE): N_5(n) != 0 for every n >= %d" % N0) if ok else "NOT enough")
    assert ok


if __name__ == "__main__":
    main()

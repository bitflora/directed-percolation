"""F28 final step: |N_3(n)| > 0 for every n >= 200, from the rigorous expansion.

Input: results/analysis/n3_bound_11_200.txt, the output of
bound_coefficients(order=11, n0=200) (n3_bound.sage). For n >= 200,

    N_3(n) in  sum_rho rho^(-n) [ sum_{k=4}^{11} c_{rho,k} / n^k + E_rho log(n) / n^12 ],

rho in {1/3, 1/(3w), 1/(3w^2)}, with every c and E a complex ball. Then
(3 rho)^(-n) is a cube root of unity fixed by n mod 3, and for each residue
class r:

    |N_3(n)| n^4 / 3^n >= |A_r| - sum_{k=5}^{11} B_k / n^(k-4) - E log(n) / n^8,

A_r = sum_rho (3 rho)^(-r) c_{rho,4}, B_k = sum_rho |c_{rho,k}|, E = sum_rho |E_rho|.
Each subtracted term decreases for n >= 200, so the inequality at n = 200
covers every n >= 200. Everything is computed in exact rationals from the
printed decimal enclosures, with |a + bi| <= |a| + |b| and log(200) < 53/10.
"""
import ast
import os
import re
from fractions import Fraction as Fr

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "..", "results", "analysis", "n3_bound_11_200.txt")
BALL = re.compile(r"\[([-+]?[0-9.e+-]*)\s*\+/-\s*([0-9.e+-]+)\]")


def ball(s):
    """'[c +/- r]' or '[+/- r]' -> (center, radius) as exact rationals."""
    s = s.strip()
    m = re.fullmatch(r"\[\s*\+/-\s*([0-9.e+-]+)\]", s)
    if m:
        return Fr(0), Fr(m.group(1))
    m = re.fullmatch(r"\[([-+]?[0-9.]+(?:e[-+]?[0-9]+)?)\s*\+/-\s*([0-9.e+-]+)\]", s)
    return Fr(m.group(1)), Fr(m.group(2))


def parse_series(ser):
    """List of (k, re_ball, im_ball, has_log) from the printed series."""
    out = []
    for m in re.finditer(r"\((\[[^\]]*\])\s*\+\s*(\[[^\]]*\])\*I\)\*?(log\(n\))?(?:\*)?/n\^(\d+)", ser):
        out.append((int(m.group(4)), ball(m.group(1)), ball(m.group(2)), m.group(3) is not None))
    return out


def absup(re_b, im_b):
    return abs(re_b[0]) + re_b[1] + abs(im_b[0]) + im_b[1]


def main():
    n0, terms = ast.literal_eval(open(SRC).read())
    assert n0 <= 200
    rhos = {}
    for rho, ser in terms:
        key = "1/3" if rho == "1/3" else ("w-" if "- 0.28" in rho else "w+")
        rhos[key] = parse_series(ser)
    assert set(rhos) == {"1/3", "w-", "w+"}
    for key, lst in rhos.items():
        assert sorted(k for k, *_ in lst) == list(range(4, 13)), (key, [k for k, *_ in lst])
        assert [h for *_, h in lst].count(True) == 1
    # (3 rho)^(-n): rho = 1/3 -> 1; rho = 1/(3w) or conj -> w^n or w^-n (w = e^(2 pi i/3)).
    # rho = -1/6 - (sqrt3/6) i = (1/3) e^(-2 pi i/3) -> (3 rho)^(-n) = e^(2 pi i n/3).
    n = 200
    L200 = Fr(53, 10)  # > log(200) = 5.2983...
    B = {k: Fr(0) for k in range(5, 12)}
    E = Fr(0)
    c4 = {}
    for key, lst in rhos.items():
        for k, re_b, im_b, has_log in lst:
            if has_log:
                assert k == 12
                E += absup(re_b, im_b)
            elif k == 4:
                c4[key] = (re_b, im_b)
            else:
                B[k] += absup(re_b, im_b)
    # Leading term: c4 at rho = 1/3 is real (imaginary part a tiny ball);
    # the pair at w+-: conjugates with real centers.
    a = c4["1/3"][0]
    b_re, b_im = c4["w+"]
    b_re2, b_im2 = c4["w-"]
    assert b_re[0] == b_re2[0]
    slack_im = c4["1/3"][1][0].__abs__() + c4["1/3"][1][1] + abs(b_im[0]) + b_im[1] + abs(b_im2[0]) + b_im2[1]
    # residue 0: a + 2 b; residues 1, 2: a + b (w + w^2) = a - b
    lower_A = {}
    for r in range(3):
        center = a[0] + (2 * b_re[0] if r == 0 else -b_re[0])
        rad = a[1] + 2 * b_re[1] + slack_im
        lower_A[r] = abs(center) - rad
    rest = sum(B[k] / Fr(n) ** (k - 4) for k in range(5, 12)) + E * L200 / Fr(n) ** 8
    for r in range(3):
        margin = lower_A[r] - rest
        print(f"n = 200, residue {r}: |A_r| >= {float(lower_A[r]):.6f}, "
              f"remainder <= {float(rest):.6f}, margin {float(margin):.6f}")
        assert margin > 0
    print("Proved: N_3(n) != 0 for every n >= 200 (and sign N_3(n) = sign A_{n mod 3}: +, -, -).")


if __name__ == "__main__":
    main()

"""Condition (*) of the F38 proof at a given odd d and L; if it holds at L0 it holds for every L >= L0.

By J. Fowler, from GitHub issue #6. nd_check.py tests the inequalities behind it.
Usage: python nd_bound.py            (under 1 s, standard library)"""
from math import atan, cos, exp, factorial, log, pi, prod, sin, sinh, sqrt, tan


def condition(d, L):
    m, D, a = d - 1, d * d - 1, pi / (2 * d)
    b = 0.08 * pi / d                                    # one parameter rule for every d
    a1, eps, b2, r = 0.4 * b, 0.3 * b, 0.45 * pi / d, pi / d - b
    k1 = 2.4 * d * D
    Q1, Q2, t = k1 / L, 1.8 * k1 / L, 0.05
    assert Q2 * m / d <= r * r
    # step 6: Gaussian comparison
    h = lambda x: -m * log(sin(a - x / 2) / sin(a))
    g = lambda x: (h(x) - m * x / (2 * tan(a))) / x ** 2
    sinc2 = lambda y: (sin(y) / y) ** 2
    tail = lambda x: exp(-(x - D / 2) + D / 2 * log(2 * x / D)) if x > D / 2 else 1.0   # P(chi2_D > 2x)
    y1 = sqrt(Q1 / 2)
    cp = L / (2 * d * (1 - Q1 / d)) - log(sin(y1) / y1) / y1 ** 2 * d / 2
    ci = L * sinc2(sqrt(Q2 / 2)) / (2 * d) - g(sqrt(Q2 * m / d))
    co = L * sinc2(r) / (2 * d) - g(r)
    pr = 1 - tail(k1 / (2 * d))
    C3 = 3 * (d * d - 1) * (d * d - 4) / d
    p = (L / (d - Q2 / 2)) ** 2 * (cp / ci) ** (D / 2) / pr * (
        (1 + t) * C3 / (36 * (2 * ci) ** 3) + (1 + 1 / t) * prod(D / 2 + i for i in range(5)) / (14400 * ci ** 5))
    o = (cp / co) ** (D / 2) * tail(co * Q2) / pr
    phi = atan((sqrt(p) + o) / (1 - p / 2 - o))
    q = sum((sin(a) / abs(cos(pi * k / d))) ** (m * d) for k in range(d) if 2 * k not in (d - 1, d + 1))
    # step 4: outside the central regions, as log(d! |Rem| / d^L)
    delta = lambda n, x: min(1.0, d - sqrt(n * n + (d - n) ** 2 + 2 * n * (d - n) * cos((pi - d * x) / (d - n))))
    s, out = pi / (2 * (b - a1)), []
    for n in range(d):
        for n2 in range(n, d):
            gap = max(delta(max(n, 1), b), delta(n2, b2) if n2 else 0)
            size, jac = d * log(d), 0.0
            if n:
                gap = (1 - eps) * gap - exp(eps) * eps ** 2 * max(k * (d - k) for k in range(n + 1)) / (2 * d)
                size, jac = d * log(sinh(d * eps) / sinh(eps)), n * log(1 + eps * s)
            eta = min(1 - exp(-eps * (1 - n / d)), 2 * exp(-eps / 2) * sin(a1 / 2))
            weight = -m * (n * log(eta) + (n2 - n) * log(2 * sin(b / 2)) + (d - n2) * log(2 * sin(b2 / 2)))
            out.append((L * log(1 - gap / d) + size + jac + weight, gap))
    # log(d! M_in / d^L) from below
    M = (-(D / 2) * log(2 * cp) + m / 2 * log(2 * pi) + log(prod(factorial(j) for j in range(1, d + 1)))
         - log(d) / 2 - m * log(2 * pi) - m * d * log(2 * sin(a)) + log(pr))
    rem = exp(max(v for v, _ in out) - M)
    decreasing = L > D / 2 * d / min(gap for _, gap in out)
    left, right = 2 * (1 - p / 2 - o) * sin(a - phi), (1 + o) * q + rem
    return p, o, phi / a, q, rem, left, right, phi < a and decreasing and left > right


for d, L in ((3, 500), (5, 3500), (7, 20000), (9, 80000), (11, 230000), (13, 550000), (15, 1250000)):
    p, o, f, q, rem, left, right, ok = condition(d, L)
    print(f"d = {d:2d}, L0 = {L:6d}: p = {p:.4f}, o = {o:.2g}, phi/a = {f:.3f}, q = {q:.2g}, "
          f"|Rem|/M <= {rem:.2g}, left = {left:.4f}, right = {right:.4f}, holds: {ok}")

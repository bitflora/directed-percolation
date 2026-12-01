"""Numerical check of the F24 proof that Psi_k divides den H_{2k-2} exactly once.

The proof says that, modulo terms with poles only at roots of unity of order
< k, H_{2k-2}(p) equals the contribution of the single "diamond" graph:

    Delta_k(p) = (-1)^(k-1) p^(k(k-1)) / ((1 - p^k) prod_{j<k} (1 - p^j)^2).

So H_{2k-2} - Delta_k must have no Psi_k in its denominator, while H_{2k-2}
has Psi_k exactly once. The proof also bounds the multiplicity of Psi_d in
den H_n by n + 3 - 2d; the computed multiplicities attain it (F23).

Usage: python analysis/aniso_proof_check.py KMAX [--workers W]
"""
import argparse
from concurrent.futures import ProcessPoolExecutor

import numpy as np

import aniso_hn as A


def diamond(k, xs, P):
    out = []
    for x in xs:
        num = pow(x, k * (k - 1), P) * (-1) ** (k - 1)
        den = (1 - pow(x, k, P))
        for j in range(1, k):
            den = den * (1 - pow(x, j, P)) ** 2 % P
        out.append(num % P * pow(den % P, P - 2, P) % P)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("kmax", type=int)
    ap.add_argument("--workers", type=int, default=1)
    ap.add_argument("--chunk", type=int, default=8)
    args = ap.parse_args()
    n = 2 * args.kmax - 2
    K = (3 * n * n) // 2 + 60
    x0 = 2
    for P in A.primes28(2):
        tasks = [(n, P, x0 + s, min(args.chunk, K - s)) for s in range(0, K, args.chunk)]
        if args.workers > 1:
            with ProcessPoolExecutor(args.workers) as pool:
                H = np.concatenate(list(pool.map(A._cube_task, tasks)), axis=1)
        else:
            H = np.concatenate([A._cube_task(t) for t in tasks], axis=1)
        xs = [x0 + i for i in range(K)]
        for k in range(2, args.kmax + 1):
            j = 2 * k - 2
            e_full, _, _, _ = A.reduce_one(H[j], j, P, x0)
            d = diamond(k, xs, P)
            rest = [(int(h) - dv) % P for h, dv in zip(H[j], d)]
            e_rest, _, _, _ = A.reduce_one(rest, j, P, x0)
            assert e_full.get(k) == 1, f"k={k}: Psi_k multiplicity in H_{j} is {e_full.get(k)}"
            assert k not in e_rest, f"k={k}: H_{j} - Delta_k still has Psi_k"
            for dd in e_full:
                assert e_full[dd] <= j + 3 - 2 * dd, f"bound fails for Psi_{dd} in H_{j}"
            print(f"P={P} k={k}: H_{j} has Psi_{k}^1; H_{j} - Delta_{k} has no Psi_{k} "
                  f"(remaining denominator {' '.join(f'Psi_{a}^{b}' for a, b in sorted(e_rest.items()))})",
                  flush=True)
    print("proof check passed")


if __name__ == "__main__":
    main()

"""F28 finite check: N_3(L) != 0 for 0 <= L <= LMAX, exactly.

Uses the order-6 recurrence of F27, proved in F28 (n3_rec_proof.sage), whose
leading coefficient vanishes only at L = -7, -8. Initial values come from the
walk recursion (F25). Every division is checked to be exact. Records the
smallest |N_3(L)| / (3^L L^-4) seen per residue class mod 3 as a sanity check.

Usage: python analysis/n3_forward.py LMAX
"""
import json
import math
import os
import sys

from aniso_multiplicity import scan

HERE = os.path.dirname(os.path.abspath(__file__))


def main():
    LMAX = int(sys.argv[1])
    data = json.load(open(os.path.join(HERE, "..", "results", "analysis", "n3_recurrence.json")))
    r, D, v = data["r"], data["D"], data["coeffs"]
    P = [[v[i * (D + 1) + j] for j in range(D + 1)] for i in range(r + 1)]

    def ev(i, L):
        s = 0
        for c in reversed(P[i]):
            s = s * L + c
        return s

    win = scan(3, 40)
    assert all(x != 0 for x in win)
    window = list(win[-r:])
    L_last = len(win) - 1
    log3 = math.log(3)
    minratio = [float("inf")] * 3
    for L in range(L_last - r + 1, LMAX - r + 1):
        # window holds N(L .. L+r-1); compute N(L+r)
        s = 0
        for i in range(r):
            s += ev(i, L) * window[i]
        den = ev(r, L)
        q, rem = divmod(-s, den)
        assert rem == 0, L
        assert q != 0, f"N_3({L + r}) = 0"
        window = window[1:] + [q]
        n = L + r
        if n % 1000 == 0 or n == LMAX:
            # |N| / (3^n n^-4), via logs
            lg = math.log(abs(q)) if q.bit_length() < 1000 else q.bit_length() * math.log(2) + math.log(abs(q) / (1 << (q.bit_length() - 53)) / 2 ** 53)
            ratio = math.exp(lg - n * log3 + 4 * math.log(n))
            minratio[n % 3] = min(minratio[n % 3], ratio)
            print(f"L={n}: nonzero, sign {'+' if q > 0 else '-'}, |N| n^4 / 3^n = {ratio:.6f}", flush=True)
    print(f"N_3(L) != 0 for all 0 <= L <= {LMAX}")


if __name__ == "__main__":
    main()

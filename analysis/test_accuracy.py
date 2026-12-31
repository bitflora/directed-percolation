"""Accuracy regressions: python -m unittest discover -s analysis -p 'test_*.py'."""
from fractions import Fraction
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile
from types import SimpleNamespace
import unittest
from unittest.mock import patch

import flint

import crt
import da
import gate
import nonphys
import nonphys_exponents
from series_input import load_record
import wall_analysis


ROOT = Path(__file__).resolve().parents[1]


class LocatorTests(unittest.TestCase):
    def locate(self, roots, cutoff=0.3, orders=(2,)):
        opts = SimpleNamespace(terms=[10], names=["S"], K=orders, guess=.6447,
                               radius=.01, rmax=.62, min_frac=cutoff)
        fits = [SimpleNamespace(others=rs) for rs in roots]
        with patch.object(nonphys, "all_series", return_value={"S": [0]*11}), \
             patch.object(da, "ensemble", return_value=fits), patch("builtins.print"):
            return nonphys.cmd_locate(opts, {})[0]

    def test_one_vote_per_fit_at_cutoff(self):
        roots = [[.475j, .002+.475j], [], [], []]
        self.assertEqual(self.locate(roots)["clusters"], [])
        row, = self.locate(roots, .25)["clusters"]
        self.assertEqual(row["fraction"], .25)
        self.assertEqual(row["spread_re"], 0)
        self.assertEqual(row["re"], 0)

    def test_nearest_root_per_fit_for_each_cluster(self):
        other = -.2+.44j
        roots = [[.475j, .006+.478j, other], [.007+.479j, other]]
        expected = self.locate([roots[0][1:], roots[1]])
        self.assertEqual(self.locate(roots), expected)
        self.assertEqual([r["fraction"] for r in expected["clusters"]], [1, 1])

    def test_repeated_orders(self):
        rec = self.locate([[.475j]], orders=[1, 1, 2])
        self.assertEqual(rec["approximants"], 2)


class SeriesInputTests(unittest.TestCase):
    def test_excess_order_and_short_inputs_are_rejected(self):
        ser = json.loads((ROOT / "results/series/bond171.json").read_text())["bond_171"]
        self.assertEqual(len(gate.derived(ser, 171)["R1"]), 171)
        with self.assertRaises(ValueError):
            gate.derived(ser, 200)
        ser["mu20"] = ser["mu20"][:100]
        with self.assertRaises(ValueError):
            gate.derived(ser, 171)
        for a, b in (([1], [1, 2]), ([1, 2], [1])):
            with self.assertRaises(ValueError):
                gate.series_div(a, b, 2)

    def test_wall_ratios_respect_available_order(self):
        ser = json.loads((ROOT / "results/series/wall67.json").read_text())["bond_wall_67"]
        self.assertEqual(len(wall_analysis.all_series(ser, 67)["Rx"]), 67)
        with self.assertRaises(ValueError):
            wall_analysis.all_series(ser, 68)

    def test_ratio_coefficients_are_exact(self):
        self.assertEqual(gate.series_div([1, 0, 0, 0], [1, -2, 0, 0], 4), [1, 2, 4, 8])

    def test_unverified_reconstruction_requires_explicit_overrides(self):
        with tempfile.TemporaryDirectory() as td:
            runs = Path(td) / "runs.jsonl"
            output = Path(td) / "series.json"
            runs.write_text("\n".join(json.dumps({"model": "bond", "n": 1,
                            "prime": p, "S": [1, 100 % p]}) for p in (5, 7)))
            output.write_text("existing result")
            cmd = [sys.executable, str(ROOT / "analysis/crt.py"), str(runs), "-o", str(output)]
            failed = subprocess.run(cmd, capture_output=True, text=True)
            self.assertNotEqual(failed.returncode, 0)
            self.assertIn("CRT verification failed", failed.stderr)
            self.assertEqual(output.read_text(), "existing result")
            subprocess.run(cmd + ["--allow-unverified"], check=True, capture_output=True)
            with self.assertRaises(ValueError):
                load_record(output, "bond_1")
            self.assertFalse(load_record(output, "bond_1", allow_unverified=True)["verified"])

    def test_verified_reconstruction_still_writes_and_loads(self):
        with tempfile.TemporaryDirectory() as td:
            runs, output = Path(td) / "runs.jsonl", Path(td) / "series.json"
            runs.write_text("\n".join(json.dumps({"model": "bond", "n": 1,
                            "prime": p, "S": [1, 100]}) for p in (1009, 1013)))
            subprocess.run([sys.executable, str(ROOT / "analysis/crt.py"), str(runs),
                            "-o", str(output)], check=True, capture_output=True)
            self.assertEqual(load_record(output, "bond_1")["S"], [1, 100])


class NonphysicalExponentTests(unittest.TestCase):
    # f = (1 - x + x^2)^(1/2) satisfies (1 - x + x^2) theta f = (x^2 - x/2) f:
    # lambda = -1/2 at exp(+-i pi/3).
    series = [Fraction(1), Fraction(-1, 2)]
    for n in range(2, 12):
        series.append(((n - Fraction(3, 2)) * series[n-1] + (3 - n) * series[n-2]) / n)
    zero = complex(.5, math.sqrt(.75))
    targets = {"z": (zero + .01j, .1)}

    def check(self):
        got = nonphys_exponents.exponents_one(self.series, 1, 0, (2, 2), None, self.targets, .002)
        self.assertAlmostEqual(got["z"][0], self.zero, delta=1e-14)
        self.assertAlmostEqual(got["z"][1], -.5, delta=1e-14)

    def test_exact_complex_singularity(self):
        self.check()

    def test_low_precision_is_retried(self):
        with patch.object(da, "PREC_BITS", 40):
            self.check()

    def test_doublets_and_nonreal_zeros_are_rejected(self):
        one = nonphys_exponents.exponents_one
        self.assertEqual(one(self.series, 1, 0, (2, 2), None, self.targets, 3), {})
        self.assertEqual(one(self.series, 1, 0, (2, 2), None, {"N": (.5+0j, 2)}, .002), {})


class ApproximantTests(unittest.TestCase):
    def setUp(self):
        flint.ctx.prec = da.PREC_BITS

    def test_known_singularity_and_exponent(self):
        # (1 - 4p)^(-1/2): an independent exact reference.
        series = [math.comb(2*n, n) for n in range(12)]
        estimate = da.analyse_one(series, 1, 0, (1, 1), 0.25)
        self.assertIsNotNone(estimate)
        self.assertEqual(estimate.xc, 0.25)
        self.assertEqual(estimate.exponent, 0.5)

    def test_nearby_zero_survives_for_defect_filter(self):
        # Q0 = 1 - 19998x, Q1 = (1 - 20000x)(1 - 20001x), P = 1.
        # The two simple zeros are less than 1e-8 apart.
        series = [1, 9999, 199976667, 3999466680000, 79988000400000000]
        guess = 1 / 20000
        estimate = da.analyse_one(series, 1, 0, (1, 2), guess)
        self.assertIsNotNone(estimate)
        self.assertEqual(len(estimate.others), 1)
        self.assertAlmostEqual(estimate.others[0], 1 / 20001, delta=1e-13)
        fits = da.ensemble(series, 1, [0], [5], guess, defect_radius=0.002)
        self.assertEqual([fit.degs for fit in fits], [(2, 1)])

    def test_retry_precision_rescues_an_unresolved_solve(self):
        # The 220-term R2 series in z = x/(1 + 2x): 400 bits cannot solve it, and
        # double precision then misses the real zero near z_c (FINDINGS F40).
        ser = load_record(ROOT / "results/series/bond220.json", "bond_220")
        s = nonphys.remap(gate.derived(ser, 220)["R2"], 2, 220)
        guess = .6447 / (1 + 2 * .6447)
        degs = da.degree_sets(220, 2, 0)[0]
        self.assertIsNone(da.approximant(s, 2, 0, degs))
        fit = da.analyse_one(s, 2, 0, degs, guess)
        self.assertIsNotNone(fit)
        self.assertAlmostEqual(fit.xc / (1 - 2 * fit.xc), .6447002, delta=1e-6)
        self.assertEqual(flint.ctx.prec, da.PREC_BITS)

    def test_all_roots_of_an_ill_conditioned_polynomial(self):
        poly = flint.arb_poly([1])
        for k in range(1, 41):  # Wilkinson: double precision loses the middle zeros
            poly *= flint.arb_poly([-k, 1])
        roots = da._all_roots(list(poly))
        self.assertTrue(all(r.imag.contains(0) for r in roots))
        self.assertEqual(sorted(round(float(r.real.mid()), 9) for r in roots), list(range(1, 41)))

    def test_workers_do_not_change_an_ensemble(self):
        series = [math.comb(2*n, n) + n for n in range(16)]
        args = (series, 2, range(0, 3), range(12, 17), .25)
        with patch.dict("os.environ", DA_WORKERS="1"):
            serial = da.ensemble(*args)
        with patch.dict("os.environ", DA_WORKERS="2"):
            self.assertEqual(da.ensemble(*args), serial)
        self.assertTrue(serial)

    def test_root_encloses_exact_irrational_value(self):
        root = da._refine_root(flint.arb_poly([-2, 0, 1]), 1.4)
        self.assertIsNotNone(root)
        self.assertTrue(root.overlaps(flint.arb(2).sqrt()))
        self.assertTrue(da._rel_ok(root))

    def test_nonreal_and_multiple_roots_are_rejected(self):
        self.assertIsNone(da._refine_root(flint.arb_poly([1, 0, 1]), 0.1))
        self.assertIsNone(da._refine_root(flint.arb_poly([1, -2, 1]), 0.99))

    def test_uncertain_root_is_rejected(self):
        poly = flint.arb_poly([flint.arb(1, "1e-12"), -2])
        self.assertIsNone(da._refine_root(poly, 0.5))

    def test_uncertain_exponent_is_rejected(self):
        # A precise Q_K does not guarantee a precise Q_{K-1} or exponent.
        Q = [[flint.arb(-1, "1e-5")], [flint.arb(1), flint.arb(-2)]]
        with patch.object(da, "approximant", return_value=(Q, [flint.arb(0)])):
            self.assertIsNone(da.analyse_one([1]*4, 1, 0, (0, 1), 0.5))


if __name__ == "__main__":
    unittest.main()

"""Tests for the exact StRD recomputation (sweeps/strd/strd.py).

The NIST files are not in the repository (see sweeps/strd/README.md), so
these tests use small cases worked out by hand, and a file in the StRD layout
made up here. The full check against the 20 NIST files is
`python3 sweeps/strd/fetch.py && python3 sweeps/strd/check.py`.

Written by Claude (AI).
"""
import os
import sys
import unittest
from decimal import Decimal
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "sweeps", "strd"))
import strd  # noqa: E402

MADE_UP = """Made-up file in the StRD layout, for tests only.

File Format:   ASCII
               Data            : lines 12 to 15     (=   4)

                                                  Certified Values
Sample Mean                                ybar:  2.5
Sample Standard Deviation (denom. = n-1)      s:  0.129099444873581E+01
Sample Autocorrelation Coefficient (lag 1) r(1):  0.25

Data: Y
     1
     2
     3
     4
"""


class Summary(unittest.TestCase):
    def test_hand_case(self):
        # y = 1, 2, 3, 4: mean 5/2; deviations -3/2, -1/2, 1/2, 3/2;
        # sum of squares 5, variance 5/3; lag-1 products 3/4 - 1/4 + 3/4 = 5/4, r = 1/4.
        out = strd.summary([F(1), F(2), F(3), F(4)])
        self.assertEqual(out["mean"], Decimal("2.5"))
        self.assertEqual(out["lag1_autocorrelation"], Decimal("0.25"))
        self.assertEqual(str(out["standard_deviation"])[:20], "1.290994448735805628")

    def test_parse_made_up_file(self):
        values, cert = strd.parse_univariate(MADE_UP)
        self.assertEqual(values, [F(1), F(2), F(3), F(4)])
        self.assertEqual(cert["standard_deviation"], "0.129099444873581E+01")
        exact = strd.summary(values)
        self.assertGreater(strd.agreement(cert["standard_deviation"], exact["standard_deviation"]), 14)
        self.assertEqual(strd.agreement(cert["mean"], exact["mean"]), 50.0)


class Regression(unittest.TestCase):
    def test_hand_case(self):
        # x = 0, 1, 2; y = 0, 1, 1: Sxx = 2, Sxy = 1, b1 = 1/2, b0 = 2/3 - 1/2 = 1/6.
        # Residuals -1/6, 1/3, -1/6: RSS = 1/6, n - p = 1, s^2 = 1/6.
        # sd(b1) = sqrt(s^2 / Sxx) = sqrt(1/12); TSS = 2/3, R^2 = 3/4.
        rows = [[F(0), F(0)], [F(1), F(1)], [F(1), F(2)]]
        out = strd.regression(rows, ("poly", 1, True))
        self.assertEqual(out["coefficients"][0], strd.to_decimal(F(1, 6)))
        self.assertEqual(out["coefficients"][1], Decimal("0.5"))
        self.assertEqual(out["coefficient_standard_deviations"][1], strd.sqrt(F(1, 12)))
        self.assertEqual(out["residual_standard_deviation"], strd.sqrt(F(1, 6)))
        self.assertEqual(out["r_squared"], Decimal("0.75"))

    def test_no_intercept_uses_uncentred_r_squared(self):
        # y = 2x exactly through the origin: RSS = 0, R^2 = 1.
        rows = [[F(2), F(1)], [F(4), F(2)], [F(6), F(3)]]
        out = strd.regression(rows, ("poly", 1, False))
        self.assertEqual(out["coefficients"], [Decimal(2)])
        self.assertEqual(out["r_squared"], Decimal(1))

    def test_exact_fit_gives_zero_and_agreement_none(self):
        rows = [[F(1 + x + x * x), F(x)] for x in range(5)]
        out = strd.regression(rows, ("poly", 2, True))
        self.assertEqual(out["residual_standard_deviation"], 0)
        self.assertIsNone(strd.agreement("0.000000000000000", out["residual_standard_deviation"]))


class LibraryRun(unittest.TestCase):
    """sweeps/strd/run_libraries.py: the digits measure, without any library."""

    def test_lre(self):
        import run_libraries as rl
        from decimal import Decimal
        self.assertEqual(rl.lre(25.5, Decimal("25.5")), rl.CAP)
        self.assertAlmostEqual(rl.lre(1.001, Decimal(1)), 3, places=6)
        self.assertEqual(rl.lre(float("nan"), Decimal(1)), 0.0)
        self.assertAlmostEqual(rl.lre(1e-9, Decimal(0)), 9, places=6)


if __name__ == "__main__":
    unittest.main()

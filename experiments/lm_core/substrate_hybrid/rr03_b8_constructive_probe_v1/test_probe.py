"""Planted fixtures only; these never open B7 performance artifacts."""
from fractions import Fraction
import unittest
import numpy as np
from . import probe as P


class Planted(unittest.TestCase):
    def test_zero_response(self):
        self.assertEqual(P.response(0), 0)
        self.assertEqual(P.mean((0, 0, 0, 0), (1, -1, 1, -1)), Fraction(63, 128))

    def test_odd_response(self):
        for k in (-32768, -123, 0, 876, 32768):
            self.assertEqual(P.response(k), -P.response(-k))

    def test_exact_mean_sign(self):
        self.assertGreater(P.margin(P.mean((32768,) * 4, (1,) * 4), True), P.RESERVE)
        self.assertGreater(P.margin(P.mean((-32768,) * 4, (1,) * 4), False), P.RESERVE)

    def test_true_strict_boundary(self):
        self.assertEqual(P.margin(Fraction(17, 32), True), P.RESERVE)
        self.assertFalse(P.margin(Fraction(17, 32), True) > P.RESERVE)

    def test_false_strict_boundary(self):
        self.assertEqual(P.margin(Fraction(29, 64), False), P.RESERVE)
        self.assertFalse(P.margin(Fraction(29, 64), False) > P.RESERVE)

    def test_preservation_identity(self):
        metrics = P.verify((32768,) * 4, (32768,) * 4,
                           [(1,) * 4, (-1,) * 4], {0: True}, (1,))
        self.assertTrue(metrics["joint"])
        self.assertEqual(metrics["max_protected_delta"], [0, 1])

    def test_harm_rejected(self):
        metrics = P.verify((32768,) * 4, (-32768,) * 4,
                           [(1,) * 4, (-1,) * 4], {0: False}, (1,))
        self.assertTrue(metrics["acquired"])
        self.assertFalse(metrics["preserved"])
        self.assertEqual(metrics["changed_old_classifications"], [1])

    def test_empty_protection_disclosed(self):
        metrics = P.verify((0,) * 4, (0,) * 4, [(1,) * 4], {0: True}, ())
        self.assertTrue(metrics["empty_protection"])
        self.assertTrue(metrics["preserved"])
        self.assertFalse(metrics["joint"])

    def test_quantization_tie_and_plateau(self):
        table = np.array([-0.1, 0., 0., 0.1])
        self.assertEqual(P.quantize([0., 0.05, -1., 1.], table), (-32767, -32767, -32768, -32765))

    def test_invalid_state(self):
        with self.assertRaises(ValueError):
            P.verify((32769,) * 4, (0,) * 4, [(1,) * 4], {0: True}, ())
        with self.assertRaises(ValueError):
            P.quantize([float("nan")], np.array([0.]))

    def test_disjoint_construction(self):
        # Tiny planted quantization table spans the real integer domain endpoints.
        table = np.linspace(P.response(-32768), P.response(32768), 65537)
        values, report = P.construct((0, 0), [[1., 0.], [0., 1.]], [0.07, 0.], table)
        self.assertGreater(values[0], 0)
        self.assertEqual(values[1], 0)
        self.assertEqual(report["iterations"], 256)
        self.assertLess(report["terminal_max_affine_residual"], 1e-12)

    def test_incompatible_not_certificate(self):
        table = np.linspace(P.response(-32768), P.response(32768), 65537)
        _, report = P.construct((0,), [[1.], [1.]], [0.07, -0.07], table)
        self.assertGreater(report["terminal_max_affine_residual"], 0.06)
        self.assertNotIn("infeasible", report)

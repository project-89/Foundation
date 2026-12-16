"""Local identities away from the audit's grids and initial conditions."""
import unittest

import numpy as np
from scipy.special import i1, i0

import oscillator_closure as audit


class ClosureTests(unittest.TestCase):
    def test_bond_table(self):
        np.testing.assert_array_equal(audit.BONDS, [[0., 0., 1.], [1., 1., 0.]])

    def test_visible_recovery(self):
        old = np.array([.8, 1.1, 2.])
        p = .33
        now = audit.advance(old, p)
        for field in audit.FIELDS:
            q = audit.target(field, now)
            for rho in (0., .6, 1.):
                np.testing.assert_allclose(audit.from_frames(field, rho, old, now),
                                           audit.advance(now, rho*p+(1-rho)*q), atol=1e-14, rtol=0)

    def test_equilibrium_gradient_with_correct_mobility(self):
        k = np.array([.8, 1.1, 2.])
        for field in audit.FIELDS:
            def free(x):
                scores = audit.BONDS @ audit.field_at(field, x)
                return sum(audit.cost(field, z) for z in x) - np.logaddexp(*scores)
            eps = 1e-5
            gradient = np.array([(free(k+e)-free(k-e))/(2*eps) for e in eps*np.eye(3)])
            mobility = i1(k)/i0(k) if field == "linear" else 1.
            rate = (audit.advance(k, audit.target(field, k))-k)/audit.H
            np.testing.assert_allclose(-mobility*gradient, rate, atol=1e-9, rtol=0)

    def test_pair_contrast_and_floor(self):
        x, y, z = audit.BITS.T
        pair = 7 + x*y - y*z + z*x + 2*y
        self.assertEqual(audit.PARITY @ pair, 0)
        row = dict(field="synthetic", case="synthetic", free=pair-2*audit.PARITY, pair_fit=pair)
        result = audit.grid_summary(row)
        self.assertEqual(result["contrast"], -16)
        self.assertEqual(result["pair_floor"], result["actual_error"])


if __name__ == "__main__":
    unittest.main()

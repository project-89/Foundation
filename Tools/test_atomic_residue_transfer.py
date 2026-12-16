"""Synthetic checks of the directional calculation. No benchmark coordinates."""
import unittest

import numpy as np
from scipy.special import spherical_jn

import atomic_residue_transfer as t


class ProjectionTests(unittest.TestCase):
    def setUp(self):
        self.x = np.array([[0.1, 0.2, 0.6], [0.7, 0, -1.2], [-2, 0.1, 0.3], [1.7, 2.2, 1.6]])
        self.q = np.array([0.3, 1.1, 3.0, 6.0])
        self.f = np.random.default_rng(96).uniform(1, 8, size=(len(t.ARMS), len(self.q), 4))

    def test_single_atom_and_pair(self):
        a, _, _ = t.angular(self.x[:1], self.q, self.f[:, :, :1])
        np.testing.assert_array_equal(a, 0)
        pair = self.x[:2]
        x = self.q * np.linalg.norm(pair[0] - pair[1])
        losses, _, _ = t.angular(pair, self.q, np.ones_like(self.f[:, :, :2]))
        j0 = spherical_jn(0, x)
        exact = ((1 + spherical_jn(0, 2*x))/2 - j0**2) / (1+j0)**2
        np.testing.assert_allclose(losses[0], exact, atol=1e-14)
        np.testing.assert_allclose(losses[0] - losses[1],
                                   5 * (spherical_jn(2, x) / (1 + j0))**2, atol=1e-14)

    def test_covariance_and_permutation(self):
        a, T, _ = t.angular(self.x, self.q, self.f)
        R = np.array([[0.6, -0.8, 0], [0.8, 0.6, 0], [0, 0, 1]])
        perm = [2, 3, 1, 0]
        b, T2, _ = t.angular((self.x @ R + 5)[perm], self.q, self.f[:, :, perm])
        np.testing.assert_allclose(a, b, atol=2e-14)
        np.testing.assert_allclose(R.T @ T @ R, T2, atol=2e-14)
        np.testing.assert_allclose(np.trace(T, axis1=-2, axis2=-1), 0, atol=2e-14)

    def test_direct_integration(self):
        losses, T, mean = t.angular(self.x, self.q, self.f)
        self.assertLess(t.quadrature(self.x, self.q, self.f[0], T, mean, losses), 1e-10)
        self.assertTrue(np.all(losses[1] <= losses[2:]))
        self.assertTrue(np.all(losses[-1] >= losses[0]))

    def test_hidden_response(self):
        # Synthetic Gibbs states with nonzero variance and with a common alignment.
        from scipy.special import i0, i1
        beta, scale, r, K = 1.7, 1.2, 6., 1.6
        for c in (np.array([.25, .7, .95]), np.full(3, .8)):
            def ensemble(k):
                e = np.array([0., .3, -.2]) + scale*(k*k/r - c*np.log(i0(k)))
                w = np.exp(-beta*e)
                a = w @ c / w.sum()
                return np.array([-np.log(w.sum())/beta, a, w @ (c-a)**2 / w.sum()])
            _, a, var = ensemble(K)
            R = i1(K)/i0(K)
            h = 1e-5
            grad = (ensemble(K+h)-ensemble(K-h))/(2*h)
            np.testing.assert_allclose(grad[:2], [scale*(2*K/r-a*R), beta*scale*R*var],
                                       atol=1e-9, rtol=0)


if __name__ == "__main__":
    unittest.main()

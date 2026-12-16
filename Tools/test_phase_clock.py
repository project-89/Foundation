"""Local analytical identities off the full experiment grid."""
import unittest

import numpy as np
from scipy.special import iv

import phase_clock as pc


class PhaseTests(unittest.TestCase):
    def test_rates_and_stationarity(self):
        n, mu = 48, .7
        k = np.array([.3, .6, .8])
        for model in pc.MODELS:
            a = pc.score(n, model, k)
            f, b = pc.links(n, mu, a)
            np.testing.assert_allclose(np.log(f/b), np.roll(a, -1)-a, rtol=0, atol=1e-14)
            np.testing.assert_allclose(np.sqrt(f*b)*(2*np.pi/n)**2, mu, rtol=0, atol=1e-14)
            matrix, gap, target = pc.propagator(n, model, k, mu)
            p = np.exp(a)/np.exp(a).sum()
            np.testing.assert_allclose(matrix @ p, p, atol=1e-13, rtol=0)
            self.assertAlmostEqual(target, a[0]-a[n//4], places=13)
            self.assertAlmostEqual(pc.propagator(n, model, k, 2*mu)[1], 2*gap, places=10)

    def test_zero_field_diffusion(self):
        n = 48
        mat, gap, _ = pc.propagator(n, "direct", np.zeros(3), .7)
        theta, _ = pc.circle(n)
        lam = lambda j: .7*(2*np.sin(j*np.pi/n)/(2*np.pi/n))**2
        self.assertAlmostEqual(gap, lam(1), places=11)
        v = np.cos(3*theta)
        np.testing.assert_allclose(mat @ v, np.exp(-pc.DT*lam(3))*v, atol=1e-12, rtol=0)

    def test_rotated_canonical_moments(self):
        z = 1.37*np.exp(-.67j)
        j = np.arange(17)
        stationary = iv(j, abs(z))/iv(0, abs(z))*(z/abs(z))**j
        # Exclude the truncated last equation, which needs the next harmonic.
        np.testing.assert_allclose((pc.moment_matrix(z, 16) @ stationary)[:-1], 0, atol=2e-15)

    def test_mixed_second_harmonic(self):
        # Separate algebra test. Main starts are axis-aligned or have no second mode.
        n, mu, k = 48, .7, np.array([.3, .6, .8])
        t, basis = pc.circle(n)
        p = (1 + .06*np.cos(t) - .1*np.sin(t) + .3*np.cos(2*t) - .44*np.sin(2*t))/n
        k1 = pc.living(k, p @ basis)
        p1 = pc.propagator(n, "direct", k1, mu)[0] @ p
        k2 = pc.living(k1, p1 @ basis)
        result = pc.delayed("direct", mu, [k, k1, k2], n=n)
        np.testing.assert_allclose(result["second"], [.15, -.22], atol=1e-10, rtol=0)

    def test_visible_inversion(self):
        k, xy = np.array([.2, .85, 1.7]), np.array([.5, -.25])
        np.testing.assert_allclose(pc.infer_direction(k, pc.living(k, xy)), xy,
                                   rtol=0, atol=1e-13)


if __name__ == "__main__":
    unittest.main()

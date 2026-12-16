"""Small analytical and observation-boundary checks, separate from the scored histories."""
import unittest

import numpy as np

import collective_clock as cc


class ClockTests(unittest.TestCase):
    def test_free_first_moment(self):
        p = (1 + .35*np.sin(cc.ANGLE) + .2*np.cos(5*cc.ANGLE))/cc.N
        z = cc.heat(p, np.zeros(2), .31)
        decay = np.exp(-.31*4*np.sin(cc.D/2)**2/cc.D**2)
        np.testing.assert_allclose(z @ cc.BASIS, decay*(p @ cc.BASIS), atol=1e-12, rtol=0)

    def test_balanced_torque_and_rim_cancellation(self):
        u = .34 + np.arange(4)*np.pi/2
        l = np.array([1., 2., .5, .3])
        self.assertAlmostEqual(cc.rim_force(u, l).sum(), 0., places=13)
        np.testing.assert_allclose(np.ones(4) @ cc.geometry(u), 0, atol=1e-14)

    def test_stationarity(self):
        field = np.array([.42, -.68])
        p = np.exp(cc.BASIS @ field)
        p /= p.sum()
        np.testing.assert_allclose(cc.heat(p, field, .27), p, atol=1e-13, rtol=0)

    def test_observation_boundary(self):
        # The only spoke vector in the packet is the initial design.
        row = {"phase": np.arange(12).reshape(3, 4), "rim": [[.4, .7, .6, .9], [.37]],
               "spoke": [[.5]*4]}
        args = cc.packet(row, 0.)
        self.assertEqual(args[-1], .37)
        self.assertEqual([v.shape for v in args[:-1]], [(3, 4), (4,), (4,)])

    def test_symmetric_rim_does_not_determine_outer_scale_here(self):
        u = np.tile(np.arange(4)*np.pi/2, (3, 1))
        with self.assertRaisesRegex(ValueError, "exterior scale"):
            cc.observe(u, np.ones(4), np.ones(4), .8)


if __name__ == "__main__":
    unittest.main()

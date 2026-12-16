"""Synthetic checks only. No reference coordinates or evaluation seeds."""
import itertools
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

import centered_contact as c
import contact_panel as panel


class TestContact(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        path = Path(cls.tmp.name)
        source = c.lp100.compile_benchmark(path)
        prior = json.loads(c.lp100.RECEIPT.read_bytes())
        assert source == prior["provenance"]["kernel_sha256"]
        c.lp100.init_worker(path)

    def test_relaxation(self):
        values = np.array([0., .4, 2/3, .66667, .72, .88, .99])
        k = np.array([c.lp100.lib.solve_clr_Kstar(6., a) for a in values])
        np.testing.assert_allclose(c.minimize(values), k*k/6-values*np.log(c.i0(k)), atol=2e-14)
        self.assertLess(c.minimize(values).mean(), c.minimize(np.array([values.mean()]))[0])

    def test_mass(self):
        aa = np.arange(20)
        pos = np.zeros((20, 6, 3))
        length = c.constants("AA_SC_LEN")
        pos[:, 5, 0] = length
        sites, weights = c.centers(aa, pos, "living")
        hp = c.HYDRO > .35
        np.testing.assert_allclose(weights.sum(1), 1)
        np.testing.assert_allclose(sites[hp, 0, 0], 1.53)
        np.testing.assert_allclose((sites * weights[:, :, None]).sum(1), pos[:, 5])
        self.assertAlmostEqual(c.fractions("unit")[c.ref.AA_TO_IDX["W"]], .1)

    def test_isotropic(self):
        d, a, b, d0, coop = map(np.array, [[4.5, 4.9], [.3, .6], [.4, .1], [4., 4.5], [.9, .83]])
        zero = np.zeros_like(a)
        np.testing.assert_allclose(c.isotropic(d, zero, zero, d0, coop, 16),
                                   c.minimize(coop*c.contact(d, d0)), atol=1e-13)
        direct = c.isotropic(d, a, b, d0, coop, 32)
        reverse = c.isotropic(d, b, a, d0, coop, 32)
        np.testing.assert_allclose(direct, reverse, atol=1e-6)

    def test_angles(self):
        edge = np.zeros(1, dtype=c.EDGE)
        edge["i"], edge["j"], edge["nbr"] = 3, 0, -1
        pos = np.zeros((4, 6, 3))
        # Collinear N-H to O=C.
        pos[3, 4, 0], pos[0, 3, 0], pos[0, 2, 0] = 1., 3., 4.
        self.assertAlmostEqual(c.hb_values(pos, edge, True)[0], .72)
        pos[0, 2, 0] = 2.
        self.assertEqual(c.hb_values(pos, edge, True)[0], 0.)
        self.assertAlmostEqual(c.hb_values(pos, edge, False)[0], .72)

    def test_original_and_constant(self):
        aa = np.array([c.ref.AA_TO_IDX[x] for x in "AFIYWQGLPCVM"], np.int32)
        x = np.array([np.full(len(aa), np.radians(angle)) for angle in (-61, -42, 180)])
        scores, side = c.score(aa, x)
        self.assertEqual(set(scores), set(c.ARMS))
        for name, settle, k in (("bead", 1, .5), ("base", 0, 0.), ("frozen_hi", 0, c.lp100.k_hi)):
            state = c.ref.eval_state_py(c.lp100.lib, aa, c.ref.default_params(), *x, settle, k)
            self.assertAlmostEqual(state["E_tot"], scores[name], places=9)
        self.assertLessEqual(side["split"], side["shared"]+1e-12)
        self.assertLessEqual(side["shared"], 0.)

    def test_ranking(self):
        rows = [dict(generator="base", seed=i, rmsd_ang=r, gdt_ts=0., score=e)
                for i, (r, e) in enumerate([(1., 0.), (2., 0.), (3., 1.)])]
        for order in itertools.permutations(rows):
            result = panel.rank(list(order), lambda row: row["score"])
            self.assertEqual(result["pick"], ["base", 0])
            self.assertEqual(result["agreement"], 5/6)


if __name__ == "__main__":
    unittest.main()

"""Synthetic tests for the geometry and sign interventions. No panel data."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from scipy.special import i0

from centered_contact import alignments, lp100, ref
from pocket_contacts import Pocket, charge_alignment, direction_gate, isolated_energy, rise
from pocket_predict import background, relax
from rotor_tail import continue_one
from side_rotor import Tables


class ContactChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        root = Path(cls.tmp.name)
        lp100.compile_benchmark(root)
        lp100.init_worker(root)
        cls.aa = np.array([ref.AA_TO_IDX[a] for a in "YDKLWNIFYKEPRMYDTSK"], np.int32)
        cls.x = np.random.default_rng(255).uniform(-np.pi, np.pi, size=(3, len(cls.aa)))
        cls.xyz, cls.edges, cls.c, _ = alignments(cls.aa, cls.x)
        cls.bb = cls.xyz[:, :4]
        cls.center = cls.xyz[:, 5]

    def table(self, signed=True):
        return Pocket(self.aa, self.bb, lp100.k_hi, center=self.center, signed=signed)

    def test_prior_trajectory(self):
        old = Tables(self.aa, self.bb, self.center, lp100.k_hi)
        new = self.table(False)
        for mode in ("living", "repulsion"):
            a = old.advance(mode, 2)
            b = relax(new, mode, 2, 0.)
            self.assertEqual(a["phase"], b["cut"]["phase"])
            np.testing.assert_allclose(a["trace"], b["trace"][:65], atol=1e-11, rtol=0)
            if mode == "living":
                tail = continue_one(old, a, False)
                self.assertEqual(tail["phase"], b["end"]["phase"])
                self.assertAlmostEqual(tail["trace"][-1], b["end"]["score"], places=9)

    def test_chemistry(self):
        d = np.array([3., 4.2, 6., 9., 11.])
        e = isolated_energy(rise(d, 4.2, 10.), lp100.k_hi, True)
        self.assertTrue(np.all(np.diff(e) <= 1e-12))
        self.assertGreater(e[0], e[-1])
        salt = self.edges["kind"] == 2
        src, dst = self.edges["i"][salt], self.edges["j"][salt]
        r = np.linalg.norm(self.center[src]-self.center[dst], axis=1)
        np.testing.assert_allclose(charge_alignment(r), self.c[salt], rtol=0, atol=1e-12)
        ray = np.array([1., 0., 0.])
        self.assertEqual(direction_gate(ray, ray), 1)
        self.assertEqual(direction_gate(ray, -ray), 0)
        self.assertEqual(direction_gate(ray, np.roll(ray, 1)), 0)
        signed, standard = self.table(), self.table(False)
        self.assertEqual(set(signed.kind.ravel()), set(range(6)))
        x = np.arange(signed.n) % 12
        self.assertAlmostEqual(signed.values(x)[0], standard.values(x[:standard.n])[0], places=11)
        _, bg, geo = background(self.aa, self.x)
        opposite = self.edges["scale"][salt] @ isolated_energy(self.c[salt], lp100.k_hi, True)
        self.assertAlmostEqual(bg["living"]-bg["signed"], opposite+geo["E_elec_rep"], places=10)

    def test_signed_sweep(self):
        t = self.table()
        k = np.random.default_rng(127).uniform(.2, 2.3, size=t.scale.shape)
        x = np.arange(t.n) % 12
        after = x.copy()
        t.turn(after, k, t.active)
        def full(y):
            clash, c = t.values(y)
            return clash+float((t.scale*(k*k/6-c*np.log(i0(k)))).sum())
        for i in t.active:
            scores = []
            for j in range(12):
                x[i] = j
                scores.append(full(x))
            x[i] = after[i]
            self.assertLessEqual(scores[x[i]], min(scores)+2e-11)
        trial = relax(t, "signed", 6, 0.)
        self.assertTrue(trial["settled"])
        terms = trial["end"]["components"]
        for key in ("nonpolar", "hydrogen", "opposite"):
            self.assertLessEqual(terms[key], 1e-10)
        for key in ("mismatch", "like"):
            self.assertGreaterEqual(terms[key], -1e-10)
        self.assertAlmostEqual(sum(terms.values()), trial["end"]["interaction"], places=9)

    def test_signed_rotation(self):
        R, _ = np.linalg.qr(np.random.default_rng(9).normal(size=(3, 3)))
        rotated = Pocket(self.aa, self.bb @ R+7, lp100.k_hi, center=self.center @ R+7, signed=True)
        t = self.table()
        for key in ("scale", "c", "pair", "unary"):
            np.testing.assert_allclose(getattr(t, key), getattr(rotated, key), atol=1e-10)


if __name__ == "__main__":
    unittest.main()

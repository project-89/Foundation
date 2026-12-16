"""Pre-run tests on synthetic chains only."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np
from scipy.special import i0

from centered_contact import alignments, lp100, ref, side_scores
from rotor_panel import predict, summarize_state, tables
from side_rotor import ARMS, BEAD, NGRID, STEPS, STRAIGHT, frames, local_axes


class TestRotor(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        root = Path(cls.tmp.name)
        lp100.compile_benchmark(root)
        lp100.init_worker(root)
        cls.aa = np.array([ref.AA_TO_IDX[a] for a in "PFIYWQGLPCVMF"], np.int32)
        cls.x = np.random.default_rng(302).uniform(-np.pi, np.pi, size=(3, len(cls.aa)))
        cls.xyz, cls.edges, cls.align, _ = alignments(cls.aa, cls.x)
        cls.table = tables(cls.aa, cls.xyz[:, :4])

    def test_directions(self):
        f = frames(self.xyz[:, :4])
        for axes in f:
            np.testing.assert_allclose(axes @ axes.T, np.eye(3), atol=1e-12)
            self.assertAlmostEqual(np.linalg.det(axes), 1.)
        projected = self.xyz[:, 5]-self.xyz[:, 1]
        mask = self.aa != ref.AA_TO_IDX["G"]
        np.testing.assert_allclose(projected[mask]/np.linalg.norm(projected[mask], axis=1)[:, None],
                                   f[mask, 0], atol=1e-11)
        np.testing.assert_allclose(np.linalg.norm(local_axes(), axis=1), 1.)
        np.testing.assert_allclose(local_axes()[:, 0], 1/3)

    def test_rotation(self):
        R, _ = np.linalg.qr(np.random.default_rng(42).normal(size=(3, 3)))
        self.assertGreater(np.linalg.det(R), 0)
        rotated = tables(self.aa, self.xyz[:, :4] @ R+np.array([1., -3., 2.]))
        for key in ("unary", "pair", "c", "w"):
            np.testing.assert_allclose(getattr(rotated, key), getattr(self.table, key), atol=1e-11)
        for mode in ("living", "permanent", "repulsion"):
            one = self.table.advance(mode, 6)
            two = rotated.advance(mode, 6)
            self.assertEqual(one["phase"], two["phase"])
            np.testing.assert_allclose(one["trace"], two["trace"], atol=1e-9)

    def test_global_vs_local(self):
        t = self.table
        k = np.random.default_rng(516).uniform(.1, 2.5, size=t.scale.shape)
        original = np.arange(t.n) % NGRID
        after = original.copy()
        t.turn(after, k, t.active)
        # Full energy for every alternative, with no adjacency lookup.
        def cost(x):
            clash, c = t.values(x)
            return clash+float((t.scale*(k*k/6-c*np.log(i0(k)))).sum())
        for i in t.active:
            energies = []
            for j in range(NGRID):
                y = original.copy()
                y[i] = j
                energies.append(cost(y))
            self.assertLessEqual(energies[after[i]], min(energies)+2e-11)
            original[i] = after[i]
        np.testing.assert_array_equal(original, after)

    def test_controls_and_parity(self):
        row = predict(self.aa, self.x)
        scores = summarize_state(row)
        self.assertEqual(set(scores), set(ARMS))
        self.assertEqual(len({r["strain"] for r in scores.values()}), 1)
        direct = ref.eval_state_py(lp100.lib, self.aa, ref.default_params(), *self.x, 1, .5)
        self.assertAlmostEqual(scores["sphere"]["energy"], direct["E_tot"], places=8)
        hp = self.edges["kind"] == 1
        old = side_scores(self.aa, self.xyz, self.edges[hp], self.align[hp])
        self.assertAlmostEqual(self.table.reduced(BEAD)[1], old["bead"], places=8)
        self.assertAlmostEqual(self.table.reduced(STRAIGHT)[1], old["split"], places=8)
        self.assertAlmostEqual(scores["fixed"]["energy"], direct["E_tot"]-old["bead"]+old["split"], places=8)
        r = row["relax"]
        for a, b in zip(r["living"]["trials"], r["permanent"]["trials"], strict=True):
            self.assertEqual(a["trace"][:2], b["trace"][:2])
            self.assertLess(a["trace"][2], b["trace"][2])
        for group in r.values():
            for trial in group["trials"]:
                self.assertEqual(len(trial["trace"]), 2*STEPS+1)
                self.assertLessEqual(max(np.diff(trial["trace"])), 1e-8)
        json.dumps(row, allow_nan=False)

    def test_overlap(self):
        # Direct steric subtotal over all sphere pairs involving a represented site.
        total = 0.
        from side_rotor import HYDRO, RADIUS as radii
        for i in self.table.ids:
            for j, a in enumerate(self.aa):
                if i == j:
                    continue
                for s, rad in enumerate([1.48, 1.72, 1.62, 1.38, 0., radii[a]]):
                    if s == 4 or (s == 5 and (radii[a] == 0 or (HYDRO[a] > .35 and i > j))):
                        continue
                    cut = radii[self.aa[i]]+rad
                    if abs(i-j) == 1:
                        cut *= .78
                    if s == 5 and abs(i-j) >= 4 and self.aa[i] == a == 1:
                        cut = 3.10
                    total += 18*max(0., 1-np.linalg.norm(self.xyz[i, 5]-self.xyz[j, s])/cut)**4
        self.assertGreater(total, 0.)
        self.assertAlmostEqual(self.table.reduced(BEAD)[0], total, places=8)


if __name__ == "__main__":
    unittest.main()

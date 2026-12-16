"""Synthetic checks for the geometry interventions, including LP099 parity."""
from itertools import product
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from centered_contact import ROOT, lp100, ptr, ref
from pocket_backbone import ANGLE, LENGTH, backbone_frame, fit, rebuild
from pocket_geometry import drift, tetra_frames, variants
from side_rotor import BETA, frames, unit


def torsions(bb):
    atoms = [dict(zip(("N", "CA", "C", "O"), r, strict=True)) for r in bb]
    return np.array(ref.extract_torsions(atoms))


def lengths_angles(bb):
    bonds = np.diff(bb[:, :3].reshape(-1, 3), axis=0)
    sizes = np.linalg.norm(bonds, axis=1)
    u = bonds / sizes[:, None]
    return sizes, np.arccos(-(u[1:] * u[:-1]).sum(axis=1))


def oxygen_in_frame(bb):
    return np.einsum("nij,nj->ni", backbone_frame(bb), bb[:, 3] - bb[:, 2])


def kernel(angles):
    n = angles.shape[1]
    aa = np.zeros(n, dtype=np.int32)
    xyz = np.empty((n, 6, 3))
    lp100.lib.build_chain(n, ptr(aa), *map(ptr, angles), ptr(xyz))
    return xyz[:, :4].copy()


class TestBackbone(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        scratch = ROOT / ".lake/verification/pocket-study"
        scratch.mkdir(exist_ok=True, parents=True)
        tmp = TemporaryDirectory(dir=scratch)
        cls.addClassCleanup(tmp.cleanup)
        lp100.compile_benchmark(Path(tmp.name))
        lp100.init_worker(Path(tmp.name))
        lp100.lib.build_chain.restype = None
        rng = np.random.default_rng(2956)
        cls.angles = rng.uniform(-np.pi, np.pi, (3, 29))
        cls.ideal = kernel(cls.angles)
        cls.bb = cls.ideal + rng.normal(0., .04, cls.ideal.shape)
        cls.rotation, _ = np.linalg.qr(rng.normal(size=(3, 3)))
        cls.shift = np.array([1., -7., 3.])

    def test_lp099_parity(self):
        ideal = rebuild(self.bb, lengths=True, angles=True, oxygen=True)
        expected = kernel(torsions(self.bb))
        np.testing.assert_allclose(fit(ideal, expected), expected, atol=2e-11, rtol=0)
        planar = torsions(self.bb)
        planar[2] = np.pi
        ideal = rebuild(self.bb, lengths=True, angles=True, trans=True, oxygen=True)
        expected = kernel(planar)
        np.testing.assert_allclose(fit(ideal, expected), expected, atol=2e-11, rtol=0)
        restored = rebuild(self.ideal, lengths=True, angles=True, oxygen=True,
                           terminal_psi=self.angles[1, -1])
        np.testing.assert_allclose(restored, self.ideal, atol=2e-11, rtol=0)

    def test_all_interventions(self):
        original = self.bb.copy()
        base_length, base_angle = lengths_angles(original)
        np.testing.assert_array_equal(rebuild(original), original)
        for lengths, angles, trans, oxygen in product((False, True), repeat=4):
            with self.subTest(lengths=lengths, angles=angles, trans=trans, oxygen=oxygen):
                new = rebuild(original, lengths=lengths, angles=angles, trans=trans, oxygen=oxygen)
                size, bend = lengths_angles(new)
                wanted = torsions(original)
                if trans:
                    wanted[2] = np.pi
                np.testing.assert_allclose(np.exp(1j*torsions(new)), np.exp(1j*wanted), atol=1e-12, rtol=0)
                np.testing.assert_allclose(size, np.resize(LENGTH, len(size)) if lengths else base_length,
                                           atol=1e-12, rtol=0)
                np.testing.assert_allclose(bend, np.resize(ANGLE, len(bend)) if angles else base_angle,
                                           atol=1e-12, rtol=0)
                other = kernel(wanted) if oxygen else self.bb
                np.testing.assert_allclose(oxygen_in_frame(new), oxygen_in_frame(other), atol=1e-12, rtol=0)
        np.testing.assert_array_equal(original, self.bb)

    def test_frames_and_proper_motion(self):
        frame = backbone_frame(self.bb)
        np.testing.assert_allclose(frame @ frame.transpose(0, 2, 1),
                                   np.broadcast_to(np.eye(3), frame.shape), atol=1e-12)
        np.testing.assert_allclose(np.linalg.det(frame), 1., atol=1e-12)
        self.assertGreater(np.linalg.det(self.rotation), 0)
        moved = self.bb @ self.rotation + self.shift
        np.testing.assert_allclose(fit(moved, self.bb), self.bb, atol=1e-12, rtol=0)
        mirrored = self.bb * np.array([1, -1, 1])
        self.assertGreater(np.linalg.norm(fit(mirrored, self.bb) - self.bb), 1.)
        for oxygen in (False, True):
            options = dict(angles=True, lengths=True, trans=True, oxygen=oxygen)
            np.testing.assert_allclose(rebuild(moved, **options),
                                       rebuild(self.bb, **options) @ self.rotation + self.shift,
                                       atol=2e-11, rtol=0)

    def test_tetrahedron(self):
        axes = tetra_frames(self.bb)
        e = axes[:, 0]
        u = unit(self.bb[:, 0] - self.bb[:, 1])
        v = unit(self.bb[:, 2] - self.bb[:, 1])
        for ray in (u, v):
            np.testing.assert_allclose((ray * e).sum(axis=1), -1/3, atol=1e-13, rtol=0)
        self.assertTrue(np.all((np.cross(u, v) * e).sum(axis=1) > 0))
        np.testing.assert_allclose(axes @ axes.transpose(0, 2, 1),
                                   np.broadcast_to(np.eye(3), axes.shape), atol=1e-12)
        np.testing.assert_allclose(tetra_frames(self.bb @ self.rotation + self.shift),
                                   axes @ self.rotation, atol=1e-12)
        np.testing.assert_allclose(np.linalg.det(axes), 1., atol=1e-12)

    def test_variants(self):
        states = {key: (bb, tetra) for key, bb, tetra in variants(self.bb)}
        self.assertEqual(len(states), 34)
        for flags in product((False, True), repeat=5):
            key = "".join(c for c, on in zip("LAOTB", flags, strict=True) if on)
            bb, tetra = states[key or "M"]
            self.assertEqual(tetra, flags[4])
            np.testing.assert_array_equal(bb, rebuild(self.bb, lengths=flags[0], angles=flags[1],
                                                       oxygen=flags[2], trans=flags[3]))

        def local(x):
            return (x - x[:, 1:2]) @ backbone_frame(x).transpose(0, 2, 1)
        for key, geom, pose in (("local", "LAO", "M"), ("pose", "M", "LAO")):
            bb, tetra = states[key]
            self.assertFalse(tetra)
            np.testing.assert_allclose(local(bb), local(states[geom][0]), atol=1e-12)
            np.testing.assert_allclose(bb[:, 1], states[pose][0][:, 1], atol=1e-12)
            np.testing.assert_allclose(backbone_frame(bb), backbone_frame(states[pose][0]), atol=1e-12)

    def test_drift(self):
        # One mobile anchor. Initially all other atoms are in its pocket.
        # Glycine has no virtual beta. The other sites have no rotor.
        aa = np.array([ref.AA_TO_IDX[c] for c in "FGAANG"], np.int32)
        bb = self.bb[:1] + np.arange(6)[:, None, None] * np.array([.2, 0., 0.])
        moved = bb.copy()
        moved[1, 3, 1] += 12.
        moved[4, :, 2] -= 9.
        # Even distant displaced neighbors keep their original membership.
        changed = drift(aa, bb, moved @ self.rotation + self.shift, False)
        self.assertEqual(changed["n"], len(bb))
        self.assertGreater(changed["ca_sq"], 0.)
        for name, n, b, distance in (("near", 3, 2, 12.), ("far", 2, 1, 9.)):
            row = changed[name]
            self.assertEqual(row["o_n"], n)
            self.assertEqual(row["beta_n"], b)
            self.assertAlmostEqual(row["o_sq"], distance**2)
            self.assertAlmostEqual(row["beta_sq"], 0. if name == "near" else distance**2)
        same = drift(aa, bb, bb @ self.rotation + self.shift, False)
        self.assertLess(same["ca_sq"], 1e-20)
        alternate = drift(aa, bb, bb, True)
        d = BETA * (tetra_frames(bb)[:, 0] - frames(bb)[:, 0])
        for name, js in (("near", [2, 3]), ("far", [4])):
            self.assertLess(same[name]["o_sq"] + same[name]["beta_sq"], 1e-20)
            self.assertEqual(alternate[name]["o_sq"], 0.)
            self.assertAlmostEqual(alternate[name]["beta_sq"], (d[js]**2).sum())

    def test_degenerate_frame(self):
        broken = self.bb.copy()
        broken[2, 1] = broken[2, 0]
        with self.assertRaises(ValueError):
            rebuild(broken, angles=True)


if __name__ == "__main__":
    unittest.main()

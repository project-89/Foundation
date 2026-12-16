"""Synthetic conformance checks before any real-input relaxation."""
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from bend_model import ARMS, load, lp100, predict, properties, ptr, ref
from centered_contact import alignments
from pocket_predict import background, state
from pocket_backbone import ANGLE
from side_rotor import STARTS


class Mechanics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.lib = load(Path(cls.tmp.name).resolve())
        cls.stiff = np.array([249., 348., 230.])
        cls.aa = np.array([ref.AA_TO_IDX[a] for a in "YFWRSNDKVCPIHYRATGDCQLEW"], np.int32)
        cls.data = properties(cls.aa)
        cls.n = len(cls.aa)
        cls.x = np.random.default_rng(311).uniform(-np.pi,np.pi,(3,cls.n))
        cls.positions, _, _, _ = alignments(cls.aa, cls.x)
        cls.state = predict(cls.lib, {"sequence": cls.aa, "torsions": cls.x}, cls.stiff)

    def probe(self, x, delta, phase, chem):
        g, xyz = np.empty_like(delta), np.empty((self.n, 8, 3))
        val = self.lib.elastic_probe(self.n, ptr(self.aa), ptr(self.data), ptr(x),
                                     ptr(self.stiff), chem, lp100.k_hi, ptr(delta),
                                     ptr(phase), ptr(g), ptr(xyz))
        return val, g, xyz

    def test_all_angle_derivatives(self):
        rng = np.random.default_rng(318)
        d = rng.normal(0., .018, 3*self.n-2)
        p = rng.integers(0,12,self.n,dtype=np.int32)
        for chem in range(4):
            for x in (self.x, np.tile(np.array([[-1.05],[-.79],[np.pi]]), (1,self.n))):
                _, grad, _ = self.probe(x,d,p,chem)
                for j in range(len(d)):
                    e = np.zeros(len(d))
                    e[j] = 2.e-5
                    a,b,c,f = [self.probe(x,d+t*e,p,chem)[0] for t in (-2,-1,1,2)]
                    num = (a-8*b+8*c-f)/(12*e[j])
                    self.assertLess(abs(grad[j]-num), 2e-5*(1+abs(num)),
                                    (chem, j, grad[j], num))

    def test_kinematics(self):
        _, _, xyz = self.probe(self.x, np.zeros(3*self.n-2), np.zeros(self.n,np.int32), 0)
        np.testing.assert_allclose(xyz[:, :6], self.positions, atol=1e-10, rtol=0.)
        for arm, trials in self.state["arms"].items():
            for row in trials:
                bb = np.array(row["bb"])
                bonds = np.diff(bb[:,:3].reshape(-1,3),axis=0)
                size = np.linalg.norm(bonds,axis=1)
                np.testing.assert_allclose(size,np.resize([1.458,1.525,1.329],len(size)),atol=1e-10)
                u = bonds/size[:,None]
                ang = np.arccos(-(u[:-1]*u[1:]).sum(axis=1))
                np.testing.assert_allclose(ang-np.resize(ANGLE,len(ang)),row["delta"],atol=1e-11)
                ph,ps,om = ref.extract_torsions([dict(zip(("N","CA","C","O"),r)) for r in bb])
                for a,b in ((ph[1:],self.x[0,1:]),(ps[:-1],self.x[1,:-1]),(om[1:],self.x[2,1:])):
                    np.testing.assert_allclose(np.exp(1j*a), np.exp(1j*b), atol=1e-10)
                trace = np.array(row["trace"][1:]).reshape(-1,5)
                self.assertLess(max(np.diff(np.r_[row["trace"][0], trace[:,:3].ravel()])),1e-7)
                if ARMS[arm][1] in (1,3):
                    np.testing.assert_array_equal(trace[:,1],trace[:,2])

    def test_rigid_prior(self):
        xyz, costs, geom = background(self.aa, self.x)
        prior = state(self.aa, xyz[:,:4], center=xyz[:,5], costs=costs, geom=geom, all_arms=True)
        for new, old in (("steric","repulsion"),("rigid","living"),("signed_rigid","signed")):
            for i, start in enumerate(STARTS):
                now = self.state["arms"][new][i]
                before = prior[old][i]["cut"]
                self.assertEqual(now["start"],start)
                self.assertEqual(now["phase"],before["phase"])
                self.assertAlmostEqual(now["matched"],before["score"],places=7)

    def test_unsettled_environment(self):
        # Equilibrium parity alone misses weak alignments that exert a force
        # during relaxation. Include a disulfide in the taper of the old kernel.
        from scipy.special import i0
        from side_rotor import BEAD, Tables
        x = np.random.default_rng(312).uniform(-np.pi, np.pi, (3, self.n))
        xyz, edges, c, base = alignments(self.aa, x)
        self.assertTrue(5.1 < np.linalg.norm(xyz[9,5]-xyz[19,5]) < 7.8)
        high = lp100.k_hi
        table = Tables(self.aa, xyz[:,:4], xyz[:,5], high)
        collapsed = table.values(np.full(table.n, BEAD))[0]
        # Chemistry 3 keeps all background terms and turns off side attraction.
        phase = np.full(self.n, 2, np.int32)
        split = table.values(phase[table.ids])[0]
        other = edges["kind"] != 1
        edge_cost = edges["scale"][other] @ (high**2/6-c[other]*np.log(i0(high)))
        geom = ref.eval_state_py(lp100.lib, self.aa, ref.default_params(), *x, 0, 0.)
        expected = base-geom["E_rama"]-geom["E_omega"]-collapsed+split+edge_cost
        actual = self.probe(x, np.zeros(3*self.n-2), phase, 3)[0]
        self.assertAlmostEqual(actual, expected, places=7)

    def test_fresh_omission(self):
        for name in ("free_rigid","free_elastic","free_frozen"):
            for trial in self.state["arms"][name]:
                self.assertEqual(trial["terms"]["mismatch"],0.)
        self.assertTrue(any(t["terms"]["mismatch"] > .01 for t in self.state["arms"]["signed_rigid"]))
        self.assertTrue(any(a["phase"]!=b["phase"] for a,b in
                        zip(self.state["arms"]["signed_rigid"],self.state["arms"]["free_rigid"])))
        json.dumps(self.state,allow_nan=False)


if __name__ == "__main__":
    unittest.main()

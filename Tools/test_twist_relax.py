"""Numerical tests on synthetic configurations only."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from twist_model import load, predict, properties, ptr, ref, lp100, NEW


class JointMechanics(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp = TemporaryDirectory()
        cls.addClassCleanup(cls.temp.cleanup)
        cls.lib = load(Path(cls.temp.name).resolve())
        cls.aa = np.array([ref.AA_TO_IDX[a] for a in "YFWRSNDKVCPIHYRATGDCQLEW"], np.int32)
        cls.data = properties(cls.aa)
        cls.k = np.array([249., 348., 230.])
        cls.n = len(cls.aa)
        cls.m = 3*cls.n-2
        cls.x = np.random.default_rng(410).uniform(-np.pi,np.pi,(3,cls.n))

    def at(self, x, d):
        g = np.empty(self.m+2*self.n)
        q, ca = np.empty_like(g), np.empty((self.n,3))
        value = self.lib.twist_probe(self.n, ptr(self.aa), ptr(self.data), ptr(x), ptr(self.k),
                                     2, lp100.k_hi, ptr(d), ptr(g), ptr(q), ptr(ca))
        return value,g,q,(ca-ca.mean(axis=0)).ravel()

    def test_full_gradient_and_direction(self):
        # Independent centered Cartesian Jacobian and dense regularized solve.
        d = np.random.default_rng(119).normal(0.,.02,self.m)
        for x in (self.x, np.tile(np.array([[-1.05],[-.79],[np.pi]]), (1,self.n))):
            _,g,q,_ = self.at(x,d)
            jac = np.empty((3*self.n,len(g)))
            for j in range(len(g)):
                s = np.zeros(self.m+3*self.n)
                s[j] = 1.e-5
                def sample(t):
                    f,_,_,pos = self.at(x+t*s[self.m:].reshape(x.shape), d+t*s[:self.m])
                    return np.r_[f,pos]
                est = (sample(-2)-8*sample(-1)+8*sample(1)-sample(2))/(12*s[j])
                self.assertLess(abs(g[j]-est[0]), 2.e-5*(1+abs(g[j])), (j,g[j],est[0]))
                jac[:,j] = est[1:]
            active = np.delete(np.arange(len(g)),[self.m,len(g)-1])
            matrix = 18.*jac.T @ jac+np.diag(np.r_[np.resize(self.k,self.m),np.full(2*self.n,10.)])
            expected = np.linalg.solve(matrix[np.ix_(active,active)],-g[active])
            np.testing.assert_allclose(q[active],expected,atol=1.e-7,rtol=1.e-6)
            self.assertEqual(q[self.m],0.)
            self.assertEqual(q[-1],0.)
            self.assertLess(g@q,0.)

    def test_finite_path(self):
        state = predict(self.lib,dict(sequence=self.aa,torsions=self.x),self.k)
        origin = np.array(state["arms"]["rigid"][0]["bb"])[:,1]
        for arm in NEW:
            for t in state["arms"][arm]:
                bb = np.array(t["bb"])
                angles = np.array([*t["twists"],self.x[2]])
                check = ref.eval_state_py(lp100.lib,self.aa,ref.default_params(),*angles,0,0.)
                self.assertAlmostEqual(check["E_rama"],t["rama"],places=10)
                measured = ref.extract_torsions([dict(zip(("N","CA","C","O"),row)) for row in bb])
                for a,b in zip(measured,angles,strict=True):
                    np.testing.assert_allclose(np.exp(1j*a[1:-1]),np.exp(1j*b[1:-1]),atol=1e-10)
                if arm!="damped":
                    self.assertGreater(np.linalg.norm(angles-self.x),1.e-5)
                t0,*flat = t["trace"]
                steps = np.array(flat).reshape(32,7)
                self.assertLessEqual(np.diff(np.r_[t0,steps[:,:3].ravel()]).max(),1.e-7)
                if "frozen" not in arm:
                    self.assertLess(steps[0,2],steps[0,1])
                shift = bb[:,1]-origin
                size = np.linalg.norm(shift-shift.mean(axis=0),axis=1)
                self.assertLessEqual(size.max(),steps[:,5].sum()+1.e-9)
                self.assertLessEqual(np.linalg.norm(size)/np.sqrt(self.n),steps[:,6].sum()+1.e-9)


if __name__ == "__main__":
    unittest.main()

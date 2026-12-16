"""Pre-lock conformance tests using synthetic conformations only."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from water_model import (ARMS, EXTRA, FIELDS, KAPPA, load, lp100, predict, properties,
                         ptr, ref, trans)
from twist_model import coupled


class WaterChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = TemporaryDirectory()
        cls.addClassCleanup(cls.tmp.cleanup)
        cls.lib = load(Path(cls.tmp.name).resolve())
        cls.aa = np.array([ref.AA_TO_IDX[a] for a in "YFWRSNDKVCPIHYRATGDCQLEW"],np.int32)
        cls.data = properties(cls.aa)
        cls.n = len(cls.aa)
        cls.m = 3*cls.n-2
        cls.k = np.array([249.,348.,230.])
        rng = np.random.default_rng(741)
        cls.x = rng.uniform(-np.pi,np.pi,(3,cls.n))
        cls.x[2] = np.pi+rng.normal(0,.4,cls.n)
        cls.y = np.tile(np.array([[-1.05],[-.79],[np.pi]]),(1,cls.n))
        cls.z = np.random.default_rng(2).uniform(-np.pi,np.pi,(3,cls.n))
        cls.z[2] = cls.x[2]
        cls.d = rng.normal(0.,.015,cls.m)

    def probe(self,x,d,law):
        g = np.empty(self.m+3*self.n)
        q,ca = np.empty_like(g),np.empty((self.n,3))
        values = np.zeros(len(FIELDS)+len(EXTRA))
        v = self.lib.water_probe(self.n,ptr(self.aa),ptr(self.data),ptr(x),ptr(self.k),law,2,
                                 lp100.k_hi,ptr(d),ptr(g),ptr(q),ptr(ca),ptr(values))
        metrics = dict(zip((*FIELDS,*EXTRA),values,strict=True))
        return v,g,q,(ca-ca.mean(axis=0)).ravel(),metrics

    def test_derivative_and_elimination(self):
        active_h = active_w = False
        for x in (self.x,self.y,self.z):
            for law in (0,1,2,3):
                _,g,q,_,parts = self.probe(x,self.d,law)
                jac = np.empty((3*self.n,len(g)))
                active_h |= parts["excess"]>.01
                active_w |= parts["paired"]>.01
                for j in range(len(g)):
                    m = self.m
                    s = np.zeros_like(g)
                    s[j] = 1.e-5
                    def sample(t):
                        f,_,_,pos,_ = self.probe(x+t*s[m:].reshape(x.shape),self.d+t*s[:m],law)
                        return np.r_[f,pos]
                    z = (sample(-2)-8*sample(-1)+8*sample(1)-sample(2))/(12*s[j])
                    self.assertLess(abs(g[j]-z[0]),3.e-5*(1+abs(g[j])),(law,j,g[j],z[0]))
                    jac[:,j] = z[1:]
                active = np.delete(np.arange(len(g)),[m,m+2*self.n-1,m+2*self.n])
                weights = np.r_[np.resize(self.k,m),np.full(2*self.n,10.),np.full(self.n,KAPPA)]
                h = 18*jac.T@jac+np.diag(weights)
                expect = np.linalg.solve(h[np.ix_(active,active)],-g[active])
                np.testing.assert_allclose(q[active],expect,atol=2.e-7,rtol=1.e-6)
                self.assertLess(g@q,0.)
        self.assertTrue(active_h and active_w)

    def test_nonlinear_turns(self):
        for x in (self.x,self.y,self.z):
            gap = self.lib.water_turn_check(self.n,ptr(self.aa),ptr(self.data),ptr(x),ptr(self.k),
                                            lp100.k_hi)
            self.assertLess(gap,1.e-7)

    def test_relaxation(self):
        s = predict(self.lib,dict(sequence=self.aa,torsions=self.x),self.k)
        initial = np.array(s["initial_bb"])[:,1]
        for name, (law,mobile,mode) in ARMS.items():
            for t in s["arms"][name]:
                x = np.array([*t["twists"],t["amides"]])
                bb = np.array(t["bb"])
                pos = bb[:,1]
                shift = pos-initial
                size = np.linalg.norm(shift-shift.mean(axis=0),axis=1)
                steps = np.array(t["trace"][1:]).reshape(32,7)
                self.assertLessEqual(size.max(),steps[:,5].sum()+1.e-9)
                self.assertLessEqual(np.linalg.norm(size)/np.sqrt(self.n),steps[:,6].sum()+1.e-9)
                self.assertLessEqual(np.diff(np.r_[t["trace"][0],steps[:,:3].ravel()]).max(),1.e-7)
                angles = ref.extract_torsions([dict(zip(("N","CA","C","O"),r)) for r in bb])
                for a,b in zip(angles,x,strict=True):
                    np.testing.assert_allclose(np.exp(1j*a[1:-1]),np.exp(1j*b[1:-1]),atol=1.e-9)
                reference = ref.eval_state_py(lp100.lib,self.aa,ref.default_params(),*x,0,0.)
                self.assertAlmostEqual(t["omega"],reference["E_omega"],places=9)
                if mobile:
                    self.assertGreater(np.linalg.norm(trans(x[2])-trans(self.x[2])),1.e-5)
                if mode==2:
                    self.assertLess(steps[0,2],steps[0,1])
                if law==0 and not mobile:
                    old = coupled(self.lib,self.aa,self.data,self.x,self.k,
                                  {2:"living",1:"frozen",3:"local_frozen"}[mode],
                                  t["start"],s["initial_omega"])
                    for k in ("phase","bb","eq","matched","trace"):
                        self.assertEqual(old[k],t[k])


if __name__=="__main__":
    unittest.main()

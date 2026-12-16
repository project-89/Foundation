"""Numerical conformance on synthetic chains only."""
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

import numpy as np

from check_exchange_sites import reconstruct
from exchange_model import ARMS, load, lp100, predict, properties, ptr, ref


class ExchangeChecks(unittest.TestCase):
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

    def probe(self,x,d,law,channel):
        grad = np.empty(self.m+3*self.n)
        rows,info = np.empty((3*self.n,5)),np.zeros(9)
        cost = self.lib.exchange_probe(self.n,ptr(self.aa),ptr(self.data),ptr(x),ptr(self.k),
                                       law,channel,lp100.k_hi,ptr(d),ptr(grad),ptr(info),ptr(rows))
        return cost,grad,rows[:int(info[0])]

    def test_derivatives(self):
        active = np.zeros(3,bool)
        for x in (self.x,self.y,self.z):
            for law,channel in ((1,0),(2,0),(3,0),(3,2)):
                _,grad,r = self.probe(x,self.d,law,channel)
                b,y = r[:,2:4].T
                active |= [(y>b).any(),((y>0)&(y<b)).any(),((r[:,1]>=5)&(y>0)).any()]
                for j in range(len(grad)):
                    m = self.m
                    u = np.zeros_like(grad)
                    u[j] = 2.e-6
                    def sample(t):
                        return self.probe(x+t*u[m:].reshape(x.shape),self.d+t*u[:m],law,channel)[0]
                    z = (sample(-2)-8*sample(-1)+8*sample(1)-sample(2))/(12*u[j])
                    self.assertLess(abs(grad[j]-z),3.e-5*(1+abs(grad[j])),(law,j,grad[j],z))
                gap = self.lib.exchange_turn_check(self.n,ptr(self.aa),ptr(self.data),ptr(x),
                                                   ptr(self.k),law,channel,lp100.k_hi)
                self.assertLess(gap,1.e-8)
        self.assertTrue(active.all(),active)

    def test_sites_and_controls(self):
        for x in (self.x,self.y):
            s = predict(self.lib,dict(sequence=self.aa,torsions=x),self.k)
            for name,(law,channel,mode) in ARMS.items():
                for t in s["arms"][name]:
                    a = np.array(t["sites"])
                    np.testing.assert_allclose(a[:,2:4],reconstruct(self.aa,t,law!=1),
                                               rtol=0.,atol=1.e-8)
                    old = reconstruct(self.aa,t,False)
                    cost = 1.60*np.sum(old[:,0]*(1.-old[:,1]))
                    self.assertAlmostEqual(t["terms"]["old_backbone_polar"],cost,places=8)
                    if channel==2:
                        self.assertGreater(t["updates"]["drop"],0.)
                        self.assertGreater(t["updates"]["released"],0)
                    energy = np.array(t["trace"][1:]).reshape(32,7)
                    self.assertLessEqual(np.diff(np.r_[t["trace"][0],energy[:,:3].ravel()]).max(),1.e-7)
                    if mode!=2:
                        np.testing.assert_array_equal(energy[:,1],energy[:,2])
            for a in ("held","frozen"):
                for t,u in zip(s["arms"]["living"],s["arms"][a],strict=True):
                    self.assertEqual(t["trace"][:3],u["trace"][:3])


if __name__=="__main__":
    unittest.main()

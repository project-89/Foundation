"""Synthetic crowded backbones only. Check prior parity and covalent motion."""
from pathlib import Path
import sys

import numpy as np

from fit_angles import angles
from fit_model import ARMS, load, predict, properties, require, tip_model
from fit_verify import verify


def main(work):
    lib = load(work)
    rng = np.random.default_rng(731)
    spring = np.array([250.,345.,230.])
    checks = accepted = 0
    for j in range(3):
        aa = np.roll(np.array([*range(20),1,1],np.int32),j*4)
        data = properties(aa)
        centers = rng.normal(0.,3.5,(len(aa),1,3))
        bb = centers+np.array([[1.458,0,0],[0,0,0],[-.5,1.44,0],[-.9,2.1,1.]])[None,:,:]
        mask = (data[:,2]>.35)&(data[:,5]<1.)
        sites = [[i,s,rng.uniform(),0.,0.] for i in range(len(aa)) for s in (4,3,5)]
        t = dict(bb=bb.tolist(),phase=rng.integers(0,12,mask.sum()).tolist(),sites=sites,
                 eq=0.,terms=dict(clash=0.,polar=0.,disulfide=0.))
        row = predict(lib,spring,dict(sequence=aa,arms={"living":[t,t,t]}))
        for name,(strict,mobile,live) in ARMS.items():
            for k,r in enumerate(row[name]):
                verify(aa,t,r,strict)
                d = angles(r["bb"])-np.array(r["angles"])
                require(np.max(abs(np.arctan2(np.sin(d),np.cos(d))))<1.e-8,"moved torsions")
                if not strict and not mobile:
                    old = tip_model.trial(lib,aa,data,t,k,"atom","live" if live else "fixed",False)
                    require(old["score"]==r["score"] and old["atoms"]==r["atoms"],"legacy parity")
                accepted += int(r["drift"]>0)
                checks += 1
    require(accepted>0,"mobility")
    print(checks,"checked endpoints,",accepted,"moved")


if __name__=="__main__":
    main(Path(sys.argv[1]))

"""Synthetic backbone and randomized burial, with no archive or reference input."""
from pathlib import Path
import sys

import numpy as np

from tip_model import VARIANTS, load, properties, require, trial
from tip_recompute import verify


def main():
    lib = load(Path(sys.argv[1]))
    rng = np.random.default_rng(413)
    errors = []
    for j in range(6):
        aa = np.roll(np.array([*range(20),1,1,1,1,1],np.int32),j*3)
        data = properties(aa)
        offsets = rng.normal(0.,4.,(len(aa),1,3))
        frame = [[1.46,0.,0.],[0.,0.,0.],[-.5,1.44,0.],[-.9,2.1,1.]]
        bb = np.array(frame)[None,:,:]+offsets
        mask = (data[:,2]>.35)&(data[:,5]<1.)
        sites = [[i,s,rng.uniform(0.,1.),0.,0.] for i in range(len(aa)) for s in (4,3,5)]
        t = dict(bb=bb,phase=rng.integers(0,12,mask.sum()),sites=sites,eq=0.,
                 terms=dict(clash=0.,polar=0.,disulfide=0.))
        for variant in VARIANTS:
            r = trial(lib,aa,data,t,j%3,*variant)
            errors.append(max(verify(aa,t,r,variant[2]).values()))
            require(r==trial(lib,aa,data,t,j%3,*variant),"repeat")
    print(len(errors),"synthetic endpoints, max error",max(errors))


if __name__=="__main__":
    main()

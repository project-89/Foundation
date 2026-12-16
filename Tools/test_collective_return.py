"""Synthetic cases. Include a direct comparison to the inherited joint step."""
from pathlib import Path
import sys

import numpy as np

from bend_model import properties
from contact_panel import require
from fit_model import solve
from return_match import _self_test
from return_worker import ARMS, comfort, library, predict


def main(folder):
    lib = library(folder)
    _self_test()
    springs = np.array([250.,345.,230.])
    rng = np.random.default_rng(19207)
    moves = {a:0 for a in ARMS}
    errors = {}
    for j in range(3):
        aa = np.roll(np.arange(20,dtype=np.int32),4*j)
        data = properties(aa)
        bb = rng.normal(0.,4.,(len(aa),1,3))+np.array([[1.458,0,0],[0,0,0],
                                                     [-.5,1.44,0],[-.9,2.1,1.]])[None,:,:]
        sample = comfort(lib,aa,data,springs,bb)
        case = predict(lib,springs,dict(sequence=aa,bb=bb.tolist()))
        t = case["initial"]
        require(abs(sample["strain"]-t["terms"]["initial_internal"])<1.e-10,"common strain")
        require(case["neutral"]["state"]==sample["state"]
                and abs(sample["clash"]-case["neutral"]["clash"])<1.e-7,"neutral")
        from return_verify import verify
        for arm,(_,mode,live) in ARMS.items():
            for k,r in enumerate(case["arms"][arm]):
                if mode==1:
                    prior = solve(lib,aa,data,springs,t,k,(3,True,live))
                    require(all(v==r[key] for key,v in prior.items()),"parent parity")
                moves[arm] += sum(x[1]>0 for x in r["steps"])
                for key,value in verify(aa,t,r,mode,springs).items():
                    errors[key] = max(errors.get(key,0.),value)
    require(min(moves.values())>0 and max(errors.values())<1.e-6,"test coverage")
    print(moves,errors)


if __name__=="__main__":
    main(Path(sys.argv[1]))

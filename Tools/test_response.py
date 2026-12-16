"""Exercise matched starts and the complete motion/solvent checker on artificial cases."""
from collections import defaultdict
from pathlib import Path
import sys

import numpy as np

from check_twist_results import ca_rmsd
from contact_panel import encode, require
from response_grade import check_case, fingerprint, summarize
from response_worker import ARMS, library, predict
from return_worker import predict as parent


def main(work):
    lib = library(work)
    rng = np.random.default_rng(3315)
    springs = np.array([250.,345.,230.])
    n = 20
    aa = np.arange(n,dtype=np.int32)
    base = np.array([[1.458,0.,0.],[0.,0.,0.],[-.5,1.44,0.],[-.9,2.1,1.]])
    ref = rng.normal(0.,5.,(n,1,3))+base[None,:,:]
    cases,errors = [],defaultdict(float)
    for band,width in (("near",.03),("far",.3)):
        x = ref+rng.normal(0.,width,ref.shape)
        item = dict(sequence=aa.tolist(),bb=x.tolist())
        row = predict(lib,springs,item)
        original = parent(lib,springs,item)
        require(fingerprint(row,False)==fingerprint(original,True),"held trajectories")
        meta = dict(pid="synthetic",band=band,rmsd=ca_rmsd(x,ref),state=original["neutral"]["state"])
        case = check_case(item,meta,row,ref,springs,lib,errors)
        for arm,(_,water,law,penalty) in ARMS.items():
            for trial in row["arms"][arm]:
                if penalty=="omit":
                    require(trial["polar"]==0.,"penalty ablation")
                if water=="held":
                    require(trial["solvent"]==0.,"offset changed")
        cases.append(case)
    summary = summarize([(0,1)],cases)
    require(encode(summary) and min(s["moves"]["accepted"] for s in summary["arms"].values())>0,
            "move coverage")
    require(any(s["moves"]["audit"]["outward"]["terms"]["burial"]!=0. or
                s["moves"]["audit"]["inward"]["terms"]["burial"]!=0.
                for s in summary["arms"].values()),"solvent invariant")
    print("synthetic searches",len(ARMS)*3*len(cases),"max discrepancy",max(errors.values()))


if __name__=="__main__":
    main(Path(sys.argv[1]))

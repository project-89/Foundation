"""Candidate-only inference. Neither engine nor choice logic receives a grading label."""
import ctypes as ct
from itertools import product
import sys

import numpy as np

from bend_model import properties
from contact_panel import require
from fit_model import SLOTS, solve, start_choices
from funnel_model import initialize
from return_worker import library as inherited, run

AXES = (("block","single"),("held","fresh"),("fixed","live"),("full","omit"))
ARMS = {"_".join(x):x for x in product(*AXES)}


def library(work):
    lib = inherited(work,"response_model.cpp")
    lib.response_run.argtypes = [*lib.return_run.argtypes,ct.c_int,ct.c_int,ct.c_void_p]
    lib.response_run.restype = ct.c_int
    return lib


def predict(lib,springs,item):
    require(set(item)=={"bb","sequence"},"anonymous case")
    aa = np.array(item["sequence"],np.int32)
    n,data = len(aa),properties(aa)
    t = initialize(lib,aa,data,springs,item["bb"])
    idx = np.array([3*i+SLOTS.index(g) for i,g,*_ in t["sites"]])
    original = np.array([t["terms"][k] for k in ("burial","shielded")])

    def trial(arm,k):
        mode,water,law,penalty = ARMS[arm]
        fresh = water=="fresh"
        detail = np.zeros((4,12+12*n))
        history = np.zeros((4,2,2+9*n))
        r = solve(lib,aa,data,springs,t,k,(3,3 if mode=="block" else 4,law=="live"),
                  detail=detail,response=(fresh,penalty=="omit",history))
        require(np.isfinite(history).all() and np.isfinite(detail).all(),"nonfinite trajectory")
        field = history[:,:,2:].reshape(4,2,3,3*n)[:,:,:,idx]
        require(np.array_equal(field[:,0,2],field[:,1,2]) and
                np.array_equal(field[:-1,1,0],field[1:,0,0]),"field changed during wrong step")
        require(np.max(abs(history[0,0,:2]-original))<1.e-8,"reference environment")
        # Log actual solvent on both paths. Held rows keep the input solvent for scoring.
        shell = dict(offsets=(history[:,1,:2]-history[0,0,:2]).tolist(),
                     exposure=field[:,1,0].tolist(),I=field[:,:,1].tolist(),K=field[:,0,2].tolist())
        # The C++ ledger combines moving solvent and polar cost in column 1.
        # Report these separately without adding the correction to the score twice.
        r["solvent"] = sum(shell["offsets"][-1]) if fresh else 0.
        r["polar"] -= r["solvent"]
        return dict(r,moves=detail.tolist(),shell=shell)

    rows = {a:[trial(a,k) for k in range(3)] for a in ARMS}
    neutral = solve(lib,aa,data,springs,t,0,(3,0,False),detail=np.zeros((4,12+12*n)))
    for key in ("trace","steps","K","lag"):
        neutral.pop(key)
    return dict(initial=t,arms=rows,starts=start_choices(rows),neutral=neutral)


if __name__=="__main__":
    run(*sys.argv[1:],build=library,worker=predict,arms=ARMS)

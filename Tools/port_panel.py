"""Anonymous panel bridge. Initial alternatives, port predictions and later rollouts are separate."""
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct

import numpy as np

from bend_model import properties
from contact_panel import require
from fit_angles import angles
from fit_model import SLOTS
from funnel_model import initialize
from port_lattice import backbone, forecasts, outcome
from return_worker import library
from tip_coarse import pose


def build(work):
    lib = library(work,"port_moves.cpp")
    i,p = ct.c_int,ct.c_void_p
    lib.port_run.argtypes = [i]+[p]*6+[i]+[p]*7
    lib.port_run.restype = i
    return lib


def context(lib, item, springs):
    require(set(item)=={"bb","sequence"},"candidate-only input")
    aa = np.array(item["sequence"],np.int32)
    n = len(aa)
    props = properties(aa)
    t = initialize(lib,aa,props,springs,item["bb"])
    field = np.full(3*n,-1.)
    for i,g,v,*_ in t["sites"]:
        field[3*i+SLOTS.index(g)] = v
    buffers = (aa,props,np.ascontiguousarray(pose(aa,t)),field,springs,angles(t["bb"]))
    expected = [(n,), (n,9), (n,8,3), (3*n,), (3,), (6*n-2,)]
    require(all(x.shape==s and x.flags.c_contiguous and
                x.dtype==(np.int32 if j==0 else np.float64)
                for j,(x,s) in enumerate(zip(buffers,expected,strict=True))),"trial buffer layout")
    return buffers,t["eq"]


def run(lib,ctx,choices,branch):
    inputs,base = ctx
    n = len(inputs[0])
    cost, frames = np.zeros((6,6)), np.zeros((6,n,4,3))
    contacts = np.zeros((6,3*n,3*n))
    trace, steps, moves = np.zeros(97), np.zeros((4,3)), np.zeros((3,4))
    outputs = (choices,cost,frames,contacts,trace,steps,moves)
    require(choices.shape==(2,5) and choices.flags.c_contiguous and choices.dtype==np.float64,
            "option layout")
    code = lib.port_run(n,*(x.ctypes.data for x in inputs),branch,*(x.ctypes.data for x in outputs))
    require(code==0 and all(np.isfinite(y).all() for y in outputs),"C++ fork trial")
    if branch<0:
        require(choices[0,3]<=choices[1,3] and abs(choices[0,0]-choices[1,0])>4,
                "separate proposals")
        return choices
    # A forced first turn can cost energy. The other steps must obey inherited descent.
    require(np.max(np.delete(np.diff(trace),10))<=1.e-7 and steps[:,1].max()<=.4 and
            np.max(np.abs(cost.sum(axis=1)-2*cost[:,0]))<1.e-6,"motion or accounting")
    require(np.max(np.linalg.norm(frames[-1]-frames[0],axis=-1))<=steps[:,1].sum()+1.e-7 and
            abs(cost[-1,0]-trace[-1])<1.e-7,"drift cap")
    hit = [[(int(u),int(v),float(f[u,v])) for u,v in np.argwhere(f>0)] for f in contacts]
    # Identical inherited non-solvent offsets across all three continuations.
    return dict(bb=frames[-1], first_bb=frames[1], frames=frames, trace=trace, steps=steps,
                moves=moves, cost=cost, hits=hit, base=base, score=base+cost[-1,0]-cost[-1,1])


def apply_cases(lib, packet, entries=None):
    springs = np.array(packet["springs"],float)
    def case(job):
        k,item = job
        ctx = context(lib,item,springs)
        if entries is None:
            return run(lib,ctx,np.zeros((2,5)),-1)
        choices = np.array(entries[k],float)
        return [run(lib,ctx,choices,b) for b in range(3)]
    with ThreadPoolExecutor(4) as pool:
        return list(pool.map(case,enumerate(packet["items"])))


def networks(packet, options):
    return [backbone(np.array(item["bb"])[:,1], int(a[0])+2)
            for item,row in zip(packet["items"],options,strict=True) for a in row]


def predict(lib, packet):
    turns = apply_cases(lib,packet)
    scores,history,fields = forecasts(networks(packet,turns))
    # Positive always means choose the first port. Instant ties count as ties.
    scores["greedy"] = np.array([x[1,3]-x[0,3] for x in turns])
    return dict(turns=turns, scores=scores, history=history, fields=fields)


def settle(lib, packet, pre):
    turns = pre["turns"]
    return dict(load=outcome(networks(packet,turns)), arms=apply_cases(lib,packet,turns))

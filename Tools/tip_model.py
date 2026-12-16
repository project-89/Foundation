"""Repack anonymous archived endpoints. No grades, reference poses or link maps."""
import ctypes as ct
from concurrent.futures import ThreadPoolExecutor
from itertools import product
from pathlib import Path
import subprocess
import sys

import numpy as np

from bend_model import FLAGS, properties
from contact_panel import require
from tip_archive import HERE, INPUT, PROBE_INPUT, PINS, SOURCES, cases, pack, save
from tip_coarse import pose

VARIANTS = tuple(product(("proxy","atom"),("fixed","live"),(False,True)))


def load(work):
    path = work/"tips.so"
    subprocess.run(["clang++",*FLAGS,str(HERE/"tip_packing.cpp"),"-o",str(path)],check=True)
    lib = ct.CDLL(str(path))
    i,p = ct.c_int,ct.c_void_p
    lib.tip_run.argtypes = [i,p,p,p,p,p,i,i,i,i,p,p,p,p,p,p,p]
    lib.tip_run.restype = i
    return lib


def trial(lib,aa,data,t,start,shape,law,linked):
    n = len(aa)
    xyz = np.ascontiguousarray(pose(aa,t))
    mask = (data[:,2]>.35)&(data[:,5]<1.)
    phases = np.zeros(n,np.int32)
    phases[mask] = t["phase"]
    slots = {4:0,3:1,5:2,7:2}
    idx = np.array([3*int(i)+slots[int(g)] for i,g,*_ in t["sites"]])
    b = np.full(3*n,-1.)
    b[idx] = np.array(t["sites"])[:,2]
    require(len(set(idx))==len(idx) and np.all((b[idx]>=0)&(b[idx]<=1)),"site fields")
    values,state = np.empty(4),np.empty(n,np.int32)
    atoms,names = np.zeros((n,10,3)),np.zeros((n,10),dtype="S5")
    field,partner,trace = np.zeros((3*n,2)),np.full(n,-1,np.int32),np.empty(65)
    inputs = [aa,data,xyz,b,phases]
    outputs = [values,state,atoms,names,field,partner,trace]
    require(aa.dtype==np.int32 and data.shape==(n,9) and data.dtype==np.float64 and
            all(v.flags.c_contiguous for v in inputs+outputs),"layout")
    code = lib.tip_run(n,*(v.ctypes.data for v in inputs),start,shape=="atom",law=="live",linked,
                       *(v.ctypes.data for v in outputs))
    require(code==0,f"packing error {code}")
    clash,polar,bridge,lag = values.tolist()
    require(abs(sum(values)-trace[-1])<1.e-7 and np.max(np.diff(trace))<=1.e-8,"descent")
    require(lag>=-1.e-8 and (law=="live" or np.array_equal(trace[1::2],trace[2::2])),"coupling")
    score = t["eq"]-sum(t["terms"][key] for key in ("clash","polar","disulfide"))+clash+polar+bridge
    internal,k = field[idx].T
    out = dict(score=score,clash=clash,polar=polar,bridge=bridge,lag=lag,trace=trace.tolist(),
               links=[[i,j] for i,j in enumerate(partner.tolist()) if j>=0],
               I=internal.tolist(),K=k.tolist(),state=state.tolist())
    if shape=="atom":
        out["atoms"] = [{key.decode():v for key,v in zip(keys,row) if key}
                        for keys,row in zip(names.tolist(),atoms.tolist())]
    else:
        out["phase"] = state[mask].tolist()
    return out


def key(shape,law,linked):
    return shape+"_"+law+("_ss" if linked else "")


def predict(lib,case):
    aa = np.array(case["sequence"],np.int32)
    data = properties(aa)
    cysteines = np.flatnonzero(aa==1)
    possible = len(cysteines)>1 and cysteines[-1]-cysteines[0]>=4
    results = {}
    for source,starts in case["arms"].items():
        rows = results[source] = {}
        for shape,law,linked in VARIANTS:
            if linked and not possible:
                continue
            rows[key(shape,law,linked)] = [
                trial(lib,aa,data,t,j,shape,law,linked) for j,t in enumerate(starts)]
    return results


def records(row,shape,law,linked):
    # A sequence with no eligible cysteine pair has identical on and off trajectories.
    return row.get(key(shape,law,linked),row[key(shape,law,False)])


def scores(cases_in,rows):
    out = {}
    for prefix,source in zip(("L_","F_"),SOURCES,strict=True):
        starts = [c["arms"][source] for c in cases_in]
        out[prefix+"archive"] = [[t["eq"] for t in ts] for ts in starts]
        out[prefix+"strip"] = [[t["eq"]-t["terms"]["disulfide"] for t in ts] for ts in starts]
        for variant in VARIANTS:
            out[prefix+key(*variant)] = [[r["score"] for r in records(row[source],*variant)]
                                         for row in rows]
    return out


if __name__=="__main__":
    work,dest,kind = sys.argv[1:]
    require(kind in ("blind","probe"),"split")
    probes = kind=="probe"
    lib = load(Path(work))
    items = list(cases(probes))
    require(len(items)==(6 if probes else 216),"panel size")
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(lambda item:predict(lib,item),items))
    save(Path(dest),pack(dict(input_sha256=PINS[PROBE_INPUT if probes else INPUT],rows=rows)))

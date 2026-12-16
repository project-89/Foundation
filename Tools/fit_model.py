"""Candidate-only worker. Probe and side-only inputs are opened in later invocations."""
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import gzip
from itertools import product
import json
from pathlib import Path
import subprocess
import sys

import numpy as np

import tip_model
from bend_model import FLAGS, properties
from contact_panel import digest, require
from fit_angles import angles
from tip_archive import BLIND, DOC as OLD, HERE, INPUT, PINS, PROBE_INPUT, cases, checked, pack, read, save
from tip_coarse import pose
from tip_metrics import classify

ARMS = {f"L_{motion}_{rule}_{law}":(rule=="cone",motion=="joint",law=="live")
        for motion,rule,law in product(("held","joint"),("wide","cone"),("fixed","live"))}
PROXY = ("L_proxy_fixed","L_proxy_live")
PRIOR = {"blind":"40d415a54cd9fc901a284915432105265b8481d00a724f60a033c789c7adea60",
         "probe":"263ecdb6dd239f3cee4be39621dccd2ea07c0ea25b14a1da8d772e5c58e90e54",
         "side-only":"0e55fb734210e1c24d75bf534ad68858f32106e9fc88b8faa5730b874cc2bd04"}
SLOTS = (4,3,5)


def previous(kind):
    data = checked(OLD/(kind+".json.gz"))
    require(digest(data)==PRIOR[kind],"prior prediction hash")
    return json.loads(gzip.decompress(data))


def load(work,source="fit_relax.cpp"):
    path = work/"fit.so"
    subprocess.run(["clang++",*FLAGS,str(HERE/source),"-o",str(path)],check=True)
    lib = ct.CDLL(str(path))
    i,p = ct.c_int,ct.c_void_p
    lib.fit_run.argtypes = [i]+[p]*6+[i]*4+[p]*10
    lib.fit_run.restype = i
    lib.tip_run.argtypes = [i]+[p]*5+[i]*4+[p]*7
    lib.tip_run.restype = i
    return lib


def solve(lib,aa,data,springs,t,start,variant,*,detail=None,response=None):
    n = len(aa)
    xyz = np.ascontiguousarray(pose(aa,t))
    theta = angles(t["bb"])
    idx = np.array([3*int(i)+SLOTS.index(min(int(g),5)) for i,g,*_ in t["sites"]])
    b = np.full(3*n,-1.)
    b[idx] = np.array(t["sites"])[:,2]
    values,state = np.empty(4),np.empty(n,np.int32)
    coord,names = np.zeros((n,10,3)),np.zeros((n,10),dtype="S5")
    field,bb = np.zeros((3*n,2)),np.empty((n,4,3))
    result,contact = np.empty_like(theta),np.zeros((3*n,3*n))
    trace,steps = np.empty(97),np.zeros((4,3))
    inputs = [aa,data,xyz,b,springs,theta]
    outputs = [values,state,coord,names,field,bb,result,contact,trace,steps]
    require(aa.dtype==np.int32 and data.shape==(n,9) and springs.shape==(3,) and
            theta.shape==(6*n-2,) and all(v.dtype==np.float64 for v in inputs[1:]) and
            all(v.flags.c_contiguous for v in inputs+outputs),"fit layout")
    run = lib.fit_run
    if detail is not None:
        require(detail.shape==(4,12+12*n) and detail.dtype==np.float64 and detail.flags.c_contiguous,
                "motion ledger")
        run = lib.return_run
        outputs.append(detail)
    extra = ()
    if response is not None:
        fresh,omit,history = response
        require(detail is not None and history.shape==(4,2,2+9*n) and
                history.dtype==np.float64 and history.flags.c_contiguous,"response buffer")
        run = lib.response_run
        extra = (int(fresh),int(omit),history.ctypes.data)
    code = run(n,*(v.ctypes.data for v in inputs),start,*variant,*(v.ctypes.data for v in outputs),*extra)
    require(code==0,f"fit error {code}")
    clash,polar,change,lag = values.tolist()
    require(abs(sum(values)-trace[-1])<1.e-7 and np.max(np.diff(trace))<=1.e-8,"descent")
    require(lag>=-1.e-8 and (variant[2] or np.array_equal(trace[2::3],trace[3::3])),"lag or fixed")
    drift = float(np.linalg.norm(bb-xyz[:,:4],axis=2).max())
    require(steps[:,1].max()<=.4 and drift<=steps[:,1].sum()+1.e-8 and
            (variant[1] or (not drift and not change)),"movement guard")
    base = t["eq"]-sum(t["terms"][k] for k in ("clash","polar","disulfide"))
    hits = [[i//3,SLOTS[i%3],j//3,SLOTS[j%3],float(contact[i,j])]
            for i,j in np.argwhere(contact>0.).tolist()]
    atoms = [{k.decode():v for k,v in zip(keys,row) if k}
             for keys,row in zip(names.tolist(),coord.tolist())]
    return dict(score=base+clash+polar+change,clash=clash,polar=polar,internal=change,
                lag=lag,drift=drift,trace=trace.tolist(),steps=steps.tolist(),hits=hits,
                I=field[idx,0].tolist(),K=field[idx,1].tolist(),state=state.tolist(),
                bb=bb.tolist(),angles=result.tolist(),atoms=atoms)


def coarse(lib,aa,data,t,start,law):
    r = tip_model.trial(lib,aa,data,t,start,"proxy",law,False)
    hit,_ = classify(aa,dict(t,phase=r["phase"]))
    best = {}
    for (i,g),rows in hit.items():
        for j,h,*_,v in rows:
            if i<j:
                best[i,g,j,h] = max(v,best.get((i,g,j,h),0.))
    return dict(r,bb=t["bb"],hits=[[*k,v] for k,v in sorted(best.items())])


def predict(lib,springs,item):
    aa = np.array(item["sequence"],np.int32)
    data = properties(aa)
    starts = item["arms"]["living"]
    rows = {arm:[solve(lib,aa,data,springs,t,j,v) for j,t in enumerate(starts)]
            for arm,v in ARMS.items()}
    for arm in PROXY:
        rows[arm] = [coarse(lib,aa,data,t,j,arm.split("_")[-1]) for j,t in enumerate(starts)]
    return rows


def start_choices(rows):
    return {arm:min(range(3),key=lambda k:ts[k]["score"]) for arm,ts in rows.items()}


def get_inputs(kind):
    if kind=="side-only":
        # Discard previous side predictions and choices. Keep just the earlier
        # measured-backbone inputs with their fixed burial and phase schedules.
        return [dict(sequence=x["sequence"],arms={"living":x["starts"]})
                for x in previous(kind).values()]
    return list(cases(kind=="probe"))


if __name__=="__main__":
    work,dest,kind = sys.argv[1:]
    require(kind in PRIOR,"split")
    springs = np.array(read(BLIND)["stiffness"],float)
    lib = load(Path(work))
    items = get_inputs(kind)
    require(len(items)==(216 if kind=="blind" else 6),"case count")
    with ThreadPoolExecutor(4) as pool:
        rows = list(pool.map(lambda item:predict(lib,springs,item),items))
    pin = PRIOR[kind] if kind=="side-only" else PINS[INPUT if kind=="blind" else PROBE_INPUT]
    starts = [start_choices(r) for r in rows]
    if kind=="side-only":
        # An extra diagnostic screens the exact old winner without any reoptimization.
        from fit_verify import _pairs
        for case,row,picks in zip(items,rows,starts,strict=True):
            j = picks["L_held_wide_live"]
            r = row["L_held_wide_live"][j]
            atoms = [{k:np.array(v) for k,v in sites.items()} for sites in r["atoms"]]
            filtered = _pairs(np.array(case["sequence"]),case["arms"]["living"][j],atoms,True)
            row["gate_only"] = [dict(hits=[[*k,v] for k,v in sorted(filtered.items())])]
            picks["gate_only"] = 0
    save(Path(dest),pack(dict(input_sha256=pin,rows=rows,starts=starts)))

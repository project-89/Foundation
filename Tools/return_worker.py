"""Unlabelled inference. The only coordinate input is a candidate backbone."""
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from bend_model import properties
from contact_panel import digest, require
from fit_angles import _internal, angles
from fit_model import load, solve, start_choices
from funnel_model import initialize
from tip_archive import checked, pack, save
from tip_coarse import pose

MODES = ("joint","short","block","single")
ARMS = {f"{name}_{law}":(3,mode,law=="live") for mode,name in enumerate(MODES,1)
        for law in ("fixed","live")}


def library(work,source="return_model.cpp"):
    lib = load(work,source)
    i,p = ct.c_int,ct.c_void_p
    lib.funnel_offset.argtypes = [i]+[p]*6
    lib.funnel_offset.restype = i
    lib.return_comfort.argtypes = [i]+[p]*5
    lib.return_comfort.restype = i
    lib.return_run.argtypes = [*lib.fit_run.argtypes,p]
    lib.return_run.restype = i
    return lib


def comfort(lib,aa,data,springs,bb):
    count = int(((data[:,2]>.35)&(data[:,5]<1.)).sum())
    xyz = np.ascontiguousarray(pose(aa,dict(bb=bb,phase=[2]*count)))
    values = np.empty(3)
    state = np.empty(len(aa),np.int32)
    ptrs = [aa,data,xyz,values,state]
    require(aa.dtype==np.int32 and data.dtype==np.float64 and data.shape==(len(aa),9)
            and all(x.flags.c_contiguous for x in ptrs),"matching buffer")
    code = lib.return_comfort(len(aa),*(x.ctypes.data for x in ptrs))
    require(code==0 and np.isfinite(values).all(),"steric pack")
    return dict(strain=float(_internal(aa,angles(bb),springs)),clash=float(values[0]),
                local=float(values[1]),backbone=float(values[2]),state=state.tolist())


def predict(lib,springs,item):
    require(set(item)=={"bb","sequence"},"inference inputs")
    aa = np.array(item["sequence"],np.int32)
    data = properties(aa)
    t = initialize(lib,aa,data,springs,item["bb"])
    def run(arm,k):
        detail = np.zeros((4,12+12*len(aa)))
        r = solve(lib,aa,data,springs,t,k,ARMS[arm],detail=detail)
        require(np.isfinite(detail).all(),"move outputs")
        return dict(r,moves=detail.tolist())
    rows = {arm:[run(arm,k) for k in range(3)] for arm in ARMS}
    neutral = solve(lib,aa,data,springs,t,0,(3,0,False),detail=np.zeros((4,12+12*len(aa))))
    # This arm is evaluated once, with no trajectory or coupling updates.
    for key in ("trace","steps","K","lag"):
        neutral.pop(key)
    return dict(initial=t,arms=rows,starts=start_choices(rows),neutral=neutral)


def choose(rows,fixtures,arms=ARMS):
    # Fixture order is randomized independently of the arms. Exact ties
    # keep the first index for export and receive half credit when graded.
    def score(i,arm):
        row = rows[i]
        return row["arms"][arm][row["starts"][arm]]["score"]
    picks = {arm:[min(pair,key=lambda i:score(i,arm)) for pair in fixtures] for arm in arms}
    picks["neutral"] = [min(pair,key=lambda i:rows[i]["neutral"]["score"]) for pair in fixtures]
    return picks


def run(scratch,source,dest,*,build=library,worker=predict,arms=ARMS):
    raw = checked(Path(source))
    packet = json.loads(gzip.decompress(raw))
    require(set(packet)=={"springs","items","fixtures"},"inference schema")
    fixtures = packet["fixtures"]
    require(all(len(x)==2 for x in fixtures) and
            sorted(i for x in fixtures for i in x)==list(range(len(packet["items"]))),"pair schedule")
    lib = build(Path(scratch))
    springs = np.array(packet["springs"],float)
    with ThreadPoolExecutor(4) as pool:
        rows = []
        for row in pool.map(lambda x:worker(lib,springs,x),packet["items"]):
            rows.append(row)
            if len(rows)%12==0:
                print("anonymous cases",len(rows),flush=True)
    folder = Path(dest)
    shards = []
    for j in range(4):
        body = pack(rows[j::4])
        save(folder/f"trajectories-{j}.json.gz",body)
        shards.append(digest(body))
    save(folder/"choices.json.gz",pack(dict(input_sha256=digest(raw),shards=shards,
                                          choices=choose(rows,fixtures,arms))))


if __name__=="__main__":
    run(*sys.argv[1:])

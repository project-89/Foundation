"""Score sequences and candidate coordinates. No RMSD, path or grading input."""
from concurrent.futures import ThreadPoolExecutor
import ctypes as ct
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from bend_model import properties
from check_exchange_sites import reconstruct
from contact_panel import digest, require
from fit_angles import angles, _internal
from fit_model import PRIOR, get_inputs, load, solve, start_choices
from pocket_contacts import ACCEPT, DONOR
from tip_archive import BLIND, INPUT, PROBE_INPUT, PINS, checked, pack, read, save
from tip_coarse import pose

RULES = ("wide","cone","pin","flex")
ARMS = {f"L_{rule}_{law}":(index,True,law=="live")
        for index,rule in enumerate(RULES) for law in ("fixed","live")}
BACKGROUND = ("burial","flory","debye","hb","salt","shielded","directional","opposite","like")


def library(work):
    lib = load(work,"funnel_relax.cpp")
    lib.funnel_offset.argtypes = [ct.c_int]+[ct.c_void_p]*6
    lib.funnel_offset.restype = ct.c_int
    return lib


def background(lib,aa,data,springs,t):
    xyz = np.ascontiguousarray(pose(aa,t))
    theta = angles(t["bb"])
    out = np.empty(len(BACKGROUND))
    args = (aa,data,xyz,springs,theta,out)
    require(aa.dtype==np.int32 and data.shape==(len(aa),9) and springs.shape==(3,)
            and all(v.dtype==np.float64 for v in args[1:])
            and all(v.flags.c_contiguous for v in args),"background inputs")
    code = lib.funnel_offset(len(aa),*(v.ctypes.data for v in args))
    require(code==0 and np.isfinite(out).all(),"background")
    return out


def initialize(lib,aa,data,springs,bb):
    n = int(((data[:,2]>.35)&(data[:,5]<1.)).sum())
    poses = [dict(bb=bb,phase=[i]*n) for i in (2,6,10)]
    fields = np.mean([reconstruct(aa,t)[:,0] for t in poses],axis=0)
    energy = np.mean([background(lib,aa,data,springs,t) for t in poses],axis=0)
    terms = dict(zip(BACKGROUND,energy.tolist(),strict=True))
    terms.update(initial_internal=float(_internal(aa,angles(bb),springs)),
                 clash=0.,polar=0.,disulfide=0.)
    slots = [(i,g) for i,a in enumerate(aa) for g in (4,3,5)
             if g==3 or (g==4 and i>0 and a!=12) or (g==5 and (DONOR[a] or ACCEPT[a]))]
    sites = [[i,g,v,0.,0.] for (i,g),v in zip(slots,fields.tolist(),strict=True)]
    # All three heavy starts share this background. The remaining phase vector
    # only reconstructs the unused coarse tip slot in the heavy packing grid.
    return dict(poses[0],sites=sites,eq=sum(terms.values()),terms=terms)


def predict(lib,springs,item):
    aa = np.array(item["sequence"],np.int32)
    data = properties(aa)
    if "bb" in item:
        t = initialize(lib,aa,data,springs,item["bb"])
        starts = [t]*3
    else:
        t = None
        starts = item["arms"]["living"]
    return {arm:[solve(lib,aa,data,springs,s,k,variant) for k,s in enumerate(starts)]
            for arm,variant in ARMS.items()},t


def main(work,dest,kind,source=None):
    if kind=="ladder":
        raw = checked(Path(source))
        pin = digest(raw)
        packet = json.loads(gzip.decompress(raw))
        items = packet["items"]
        springs = np.array(packet["springs"],float)
        require(len(items)==144 and all(set(x)=={"sequence","bb"} for x in items),"anonymous inputs")
    else:
        springs = np.array(read(BLIND)["stiffness"],float)
        items = get_inputs(kind)[:72]
        require(len(items)==(72 if kind=="blind" else 6),"split length")
        pin = PRIOR[kind] if kind=="side-only" else PINS[INPUT if kind=="blind" else PROBE_INPUT]
    lib = library(Path(work))
    with ThreadPoolExecutor(4) as pool:
        rows,base = zip(*pool.map(lambda item:predict(lib,springs,item),items),strict=True)
    result = dict(input_sha256=pin,rows=rows,starts=[start_choices(r) for r in rows])
    if kind=="ladder":
        result["initial"] = base
    save(Path(dest),pack(result))


if __name__=="__main__":
    main(*sys.argv[1:])

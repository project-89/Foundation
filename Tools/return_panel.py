"""Reference-derived panel preparation. No contact score or trial endpoint is read."""
from concurrent.futures import ThreadPoolExecutor
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from bend_model import properties
from check_elastic_results import measured
from contact_panel import PANELS, digest, require
from funnel_ladder import _rmsd
from return_match import match
from return_worker import comfort, library
from tip_archive import ROOT, checked, pack, save

POOL = ROOT/"docs/audits/proton-funnel/inputs.json.gz"
PIN = "04cfccf1a6fb9e25cf63836d2ad5e3a1e1a99a29abf35765361715ab19fc88b0"
MAX_DRAWS = 8192
SAMPLES = 1024
BANDS = dict(near=(1.5,3.5),far=(4.5,8.))


def rotate_batch(bb,turns):
    """Distal peptide rotations, using one separate vector per draw."""
    axes = np.diff(bb[:,:3],axis=1).reshape(-1,3)
    axes /= np.linalg.norm(axes,axis=1,keepdims=True)
    w = np.cross(axes[:,None],np.eye(3))
    q = turns.reshape(len(turns),-1,1,1)
    rot = np.eye(3)+np.sin(q)*w+(1.-np.cos(q))*(w@w)
    x = np.broadcast_to(bb.reshape(-1,3),(len(turns),4*len(bb),3)).copy()
    for j in reversed(range(len(axes))):
        i,psi = divmod(j,2)
        center = bb[i,1+psi]
        tail = x[:,4*i+2+psi:]
        tail[:] = (tail-center)@rot[:,j]+center
    x = x.reshape(len(turns),*bb.shape)
    x -= x[:,:,1].mean(axis=1)[:,None,None]
    return x


def directions(aa,seed):
    """Mix weak distributed noise and sparse hinges without targeting any contact."""
    rng = np.random.Generator(np.random.PCG64(seed))
    available = np.ones((len(aa),2),bool)
    available[0,0] = available[-1,1] = False
    available[aa==12,0] = False
    # Concentrate large hinges away from the terminal two residues.
    ids = np.flatnonzero(available[2:-2].ravel())+4
    turns = rng.uniform(-2.,2.,(MAX_DRAWS,len(aa),2))*available
    for j,row in enumerate(turns):
        count = (2,4,6,8)[j%4]
        pivots = rng.choice(ids,size=count,replace=False)
        amp = rng.uniform(25.,100.)*np.sqrt(2./count)
        row.ravel()[pivots] += amp*rng.choice([-1.,1.],size=count)
    return np.deg2rad(turns)


def generate(bb,aa):
    seed = 89199000+len(aa)
    turns = directions(aa,seed)
    distances,selected = [],[]
    counts = {b:0 for b in BANDS}
    for start in range(0,MAX_DRAWS,128):
        x = rotate_batch(bb,turns[start:start+128])
        dist = _rmsd(x,bb)
        distances.extend(dist.tolist())
        for j,rmsd in enumerate(dist):
            for name,(lo,hi) in BANDS.items():
                if lo<=rmsd<=hi and counts[name]<SAMPLES:
                    selected.append((x[j].copy(),dict(band=name,draw=start+j,rmsd=float(rmsd))))
                    counts[name] += 1
    return selected,dict(seed=seed,rmsd=distances,counts=counts)


def prepare(scratch,folder):
    raw = checked(POOL)
    require(digest(raw)==PIN,"sequence and spring source")
    prior = json.loads(gzip.decompress(raw))
    seq = {len(x["sequence"]):x["sequence"] for x in prior["items"]}
    springs = np.array(prior["springs"],float)
    lib = library(scratch)
    selected,provenance = [],{}
    for pid,n in PANELS["blind"].items():
        aa = np.array(seq[n],np.int32)
        data = properties(aa)
        candidates,ledger = generate(measured(pid)[1],aa)
        # This operation only gets the displaced backbone and sequence.
        with ThreadPoolExecutor(4) as pool:
            costs = list(pool.map(lambda item:comfort(lib,aa,data,springs,item[0]),candidates))
        rows = [dict(meta,**c) for (_,meta),c in zip(candidates,costs,strict=True)]
        pairs,balance = match(rows)
        archive = pack(dict(ledger=ledger,rows=rows,pairs=pairs,balance=balance,
                            coordinates=[x.tolist() for x,_ in candidates]))
        save(folder/(pid+".json.gz"),archive)
        provenance[pid] = dict(sha256=digest(archive),balance=balance)
        for pair in pairs:
            selected.append([(dict(sequence=seq[n],bb=candidates[i][0].tolist()),
                              dict(pid=pid,index=i,**rows[i])) for i in pair])
        print(pid,"panel sealed",len(pairs),balance["gates"],flush=True)
    require(selected,"no pairs")
    rng = np.random.Generator(np.random.PCG64(89199999))
    flat = [s for pair in selected for s in pair]
    shuffle = rng.permutation(len(flat)).tolist()
    inverse = np.argsort(shuffle)
    fixtures = [rng.permutation(inverse[2*i:2*i+2]).tolist() for i in rng.permutation(len(selected))]
    inputs = pack(dict(springs=springs.tolist(),items=[flat[i][0] for i in shuffle],fixtures=fixtures))
    save(folder/"inputs.json.gz",inputs)
    save(folder/"labels.json.gz",pack(dict(cases=[flat[i][1] for i in shuffle],
         provenance=provenance,input_sha256=digest(inputs))))


if __name__=="__main__":
    prepare(*map(Path,sys.argv[1:]))

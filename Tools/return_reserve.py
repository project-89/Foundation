"""Secondary comparison of unused inputs. No access to recognition or motion in assignment."""
from copy import deepcopy
import gzip
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.stats import rankdata

from contact_panel import digest, encode, git, require
from return_match import FIELDS, N_PAIRS, KS_LIMIT, SMD_LIMIT, _assignment, _balance, _gates
from return_panel import POOL, PIN
from return_study import DOC, HERE, manifest
from tip_archive import checked, pack, save

SOURCES = {
    "1crn":"762050ea9ce834e784ced93462f5f8a38d9f66cd3cd50a5beffe8e33ddb8f5ef",
    "1pgb":"fd8ab17d8849fd194990bdc22781f5ad1b31e5bd301fb1f4cd6522dd220fea50",
}
ROUNDS = 16
ALTERNATIVES = 1024


def loss(groups):
    """Batch objective on literal matched margins. Tied CDF jumps count together."""
    near,far = groups[:,0],groups[:,1]
    spread = np.sqrt((near.var(axis=1,ddof=1)+far.var(axis=1,ddof=1))/2.)
    gap = abs(near.mean(axis=1)-far.mean(axis=1))
    smd = gap/np.maximum(spread,1.e-12)
    values = np.concatenate([near,far],axis=1)
    order = np.argsort(values,axis=1)
    ordered = np.take_along_axis(values,order,axis=1)
    excess = np.cumsum(np.where(order<N_PAIRS,1,-1),axis=1)
    excess[:,:-1][ordered[:,:-1]==ordered[:,1:]] = 0
    ks = np.max(abs(excess),axis=1)/N_PAIRS
    return (np.maximum(0.,smd-SMD_LIMIT)**2 + np.maximum(0.,ks-KS_LIMIT)**2
            + 1.e-7*(smd**2+ks**2)).sum(axis=1)


def reserve(original):
    info = deepcopy(original["balance"])
    excluded = {i for pair in original["pairs"] for i in pair}
    rows = original["rows"]
    eligible = [i for i,r in enumerate(rows) if i not in excluded and r["clash"]<=info["clash_limit"]]
    a,b = [np.array([i for i in eligible if rows[i]["band"]==s]) for s in ("near","far")]
    values = np.array([[r[k] for k in FIELDS] for r in rows])
    caps = np.array([info["calipers"][k] for k in FIELDS])
    unit = np.array([info["pooled_sd"][k] for k in FIELDS])
    ranks = np.zeros_like(values)
    ranks[eligible] = rankdata(values[eligible],axis=0)/len(eligible)
    delta = values[a,None]-values[b]
    allowed = (abs(delta)<=caps).all(axis=2)
    cost = ((delta/unit)**2+(ranks[a,None]-ranks[b])**2).sum(axis=2)
    cost[~allowed] = np.inf
    # No caliper fallback. Abort this secondary study if infeasible.
    i,j = _assignment(cost,N_PAIRS)
    order = np.argsort(cost,axis=None,kind="stable")[:min(ALTERNATIVES,int(allowed.sum()))]
    l,r = np.unravel_index(order,cost.shape)
    steps = 0
    for _ in range(ROUNDS):
        metrics,_ = _balance(values,a[i],b[j],unit)
        if all(_gates(metrics).values()):
            break
        x = values[np.array([a[i],b[j]])]
        best = (float(loss(x[None])[0]),None)
        for k in range(N_PAIRS):
            valid = (~np.isin(l,np.delete(i,k))) & (~np.isin(r,np.delete(j,k)))
            candidates = np.flatnonzero(valid)
            if not len(candidates):
                continue
            batch = np.broadcast_to(x,(len(candidates),*x.shape)).copy()
            batch[:,0,k] = values[a[l[candidates]]]
            batch[:,1,k] = values[b[r[candidates]]]
            score = loss(batch)
            m = int(np.argmin(score))
            if score[m]<best[0]-1.e-14:
                best = float(score[m]),(k,candidates[m])
        if best[1] is None:
            break
        k,m = best[1]
        i[k],j[k] = l[m],r[m]
        steps += 1
    metrics,_ = _balance(values,a[i],b[j],unit)
    pairs = np.column_stack([a[i],b[j]]).tolist()
    ids = {u for pair in pairs for u in pair}
    require(len(ids)==2*N_PAIRS and not ids.intersection(excluded),"disjoint reserve")
    gates = dict(count=len(pairs)==N_PAIRS,calipers=bool(allowed[i,j].all()),**_gates(metrics))
    info["limits"]["balance_steps"] = ROUNDS
    info.update(eligible=dict(near=len(a),far=len(b)),n_pairs=len(pairs),excluded=len(excluded),
                balance_steps=steps,metrics=metrics,gates=gates,ok=all(gates.values()),
                exploratory=True,reasons=[k for k,v in gates.items() if not v])
    return pairs,info


def source(pid):
    raw = checked(DOC/(pid+".json.gz"))
    require(digest(raw)==SOURCES[pid],"primary geometry pin")
    return json.loads(gzip.decompress(raw))


def prepare(folder):
    raw = checked(POOL)
    require(digest(raw)==PIN,"sequence pin")
    prior = json.loads(gzip.decompress(raw))
    seq = {len(x["sequence"]):x["sequence"] for x in prior["items"]}
    selected,provenance = [],{}
    for pid,sha in SOURCES.items():
        ledger = source(pid)
        pairs,info = reserve(ledger)
        provenance[pid] = dict(sha256=sha,pairs=pairs,balance=info)
        def item(i):
            bb = ledger["coordinates"][i]
            return (dict(sequence=seq[len(bb)],bb=bb),dict(pid=pid,index=i,**ledger["rows"][i]))
        selected.extend([[item(i),item(j)] for i,j in pairs])
    rng = np.random.Generator(np.random.PCG64(89220000))
    flat = [v for pair in selected for v in pair]
    order = rng.permutation(len(flat))
    inverse = np.argsort(order)
    fixtures = [rng.permutation(inverse[2*i:2*i+2]).tolist() for i in rng.permutation(len(selected))]
    inputs = pack(dict(items=[flat[i][0] for i in order],springs=prior["springs"],fixtures=fixtures))
    save(folder/"inputs.json.gz",inputs)
    save(folder/"labels.json.gz",pack(dict(cases=[flat[i][1] for i in order],provenance=provenance,
                                           input_sha256=digest(inputs))))


def audit(folder,inputs,labels):
    groups = {p:[] for p in SOURCES}
    for fixture in inputs["fixtures"]:
        a,b = sorted(fixture,key=lambda k:labels["cases"][k]["band"]=="far")
        l,r = [labels["cases"][x] for x in (a,b)]
        require(l["pid"]==r["pid"] and (l["band"],r["band"])==("near","far"),"reserve bands")
        groups[l["pid"]].append((a,b))
    for pid,ids in groups.items():
        original = source(pid)
        pairs,info = reserve(original)
        require(labels["provenance"][pid]==dict(sha256=SOURCES[pid],pairs=pairs,balance=info),
                "reserve allocation")
        used = []
        for pair in ids:
            indices = []
            for i in pair:
                meta = labels["cases"][i]
                j = meta["index"]
                require(meta==dict(pid=pid,index=j,**original["rows"][j]) and
                        inputs["items"][i]["bb"]==original["coordinates"][j],"reserve case")
                indices.append(j)
            used.append(indices)
        require(sorted(used)==sorted(pairs),"unused sample replay")
    return groups


def lock():
    info = manifest()
    doc = DOC/"reserve-protocol.md"
    info["sources"][str(doc.relative_to(DOC.parents[2]))] = digest(doc.read_bytes())
    info["pre_run_bundle_sha256"] = digest(encode(info["sources"]))
    info["matching_sources"] = SOURCES
    return info


def run(folder):
    require(not git("status","--porcelain","--untracked-files=all"),"dirty entry")
    folder.mkdir(parents=True,exist_ok=False)
    start = lock()
    save(folder/"source.json",encode(start))
    prepare(folder)
    print("reserve inputs",digest(checked(folder/"inputs.json.gz")),flush=True)
    with TemporaryDirectory(dir=folder) as scratch:
        subprocess.run([sys.executable,str(HERE/"return_worker.py"),scratch,
                        str(folder/"inputs.json.gz"),str(folder)],cwd=scratch,check=True)
    print("reserve predictions sealed",digest(checked(folder/"choices.json.gz")),flush=True)
    from return_grade import grade
    grade(folder,panel_audit=audit)
    print("results",digest(checked(folder/"results.json")),flush=True)
    require(not git("status","--porcelain") and lock()==start,"dirty exit")


if __name__=="__main__":
    run(Path(sys.argv[1]).resolve())

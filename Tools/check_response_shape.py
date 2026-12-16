"""Post-grade sensitivity to chain size. No new search or choices."""
from collections import defaultdict
from pathlib import Path
from statistics import fmean
import sys

import numpy as np

from check_collective_return import align,read
from check_elastic_results import measured
from contact_panel import digest,encode,require
from tip_archive import checked,save


def radius(x):
    ca = np.asarray(x)[:,1]
    return float(np.linalg.norm(ca-ca.mean(axis=0))/np.sqrt(len(ca)))


def distances(x,ref):
    r, R = radius(x),radius(ref)
    actual = align(x,ref)
    normalized = align(np.array(x)*(R/r),ref)
    require(abs(actual**2-(r-R)**2-r/R*normalized**2)<1.e-8,"scale identity")
    return np.array([actual,normalized,r,abs(r-R)])


def inspect(folder):
    graded = read(folder/"graded.json.gz")
    seal = read(folder/"choices.json.gz")
    refs = {p:measured(p)[1] for p in graded["pairs"]}
    descriptions = defaultdict(list)
    for j,sha in enumerate(seal["shards"]):
        path = folder/f"trajectories-{j}.json.gz"
        require(digest(checked(path))==sha,"trajectory seal")
        for i,row in enumerate(read(path)):
            index = 4*i+j
            case = graded["cases"][index]
            if case["band"]!="near":
                continue
            pid = case["pid"]
            ref = refs[pid]
            t = row["initial"]
            start = distances(t["bb"],ref)
            b0 = np.array([z[2] for z in t["sites"]])
            for arm,k in row["starts"].items():
                trial = row["arms"][arm][k]
                actual,shape,dr,ds = distances(trial["bb"],ref)-start
                require(abs(actual-case["arms"][arm]["delta"])<1.e-7,"reference change")
                s = trial["shell"]
                burial = np.vstack((b0,s["exposure"]))
                # Compare pre/post at the same conformer and field for each
                # backbone step. Rotamer sweeps and field updates stay outside.
                b = np.stack((burial[:-1],burial[1:]),axis=1)
                credit = np.minimum(b,np.asarray(s["I"]))
                def change(values):
                    return float((values[:,1]-values[:,0]).sum())
                descriptions[pid,arm].append(dict(index=index,delta=float(actual),shape=float(shape),
                    radius_change=float(dr),size_error_change=float(ds),extended=bool(start[2]>radius(ref)),
                    gross=1.6*change(b),credit=1.6*change(credit)))
    out,summary = {},{}
    for (pid,arm),rows in descriptions.items():
        require(len(rows)==24,"near count")
        rows.sort(key=lambda r:r["index"])
        out.setdefault(pid,{})[arm] = rows
        def group(block):
            if not block:
                return dict(n=0)
            means = {k:fmean(r[k] for r in block) for k in
                     ("delta","shape","radius_change","size_error_change","gross","credit")}
            return dict(means,n=len(block),closer=sum(r["delta"]<-1.e-8 for r in block),
                        shape_closer=sum(r["shape"]<-1.e-8 for r in block))
        summary.setdefault(pid,{})[arm] = dict(all=group(rows),
            extended=group([r for r in rows if r["extended"]]),
            compact=group([r for r in rows if not r["extended"]]))
    return dict(cases=out,summary=summary)


if __name__=="__main__":
    source,dest = map(Path,sys.argv[1:])
    save(dest,encode(inspect(source)))

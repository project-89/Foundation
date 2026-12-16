"""Post-grade audit of matched recognition and the amount of movement actually used."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
from statistics import fmean
import sys

import numpy as np
from scipy.spatial.distance import pdist
from scipy.stats import ks_2samp

from check_elastic_results import measured
from contact_panel import encode, require
from tip_archive import checked, save


def read(path):
    raw = checked(path)
    return json.loads(gzip.decompress(raw) if path.suffix==".gz" else raw)


def align(a,b):
    x,y = (np.asarray(s)[:,1] for s in (a,b))
    x,y = x-x.mean(axis=0),y-y.mean(axis=0)
    u,_,vt = np.linalg.svd(x.T@y)
    if np.linalg.det(u@vt)<0.:
        u[:,-1] *= -1.
    return float(np.linalg.norm(x@(u@vt)-y)/np.sqrt(len(y)))


def neutral(row):
    r,t = row["neutral"],row["initial"]
    e = t["terms"]
    b = np.array([z[2] for z in t["sites"]])
    credit = np.minimum(b,r["I"])
    burden = float(b.sum()*1.6)
    refund = float(-credit.sum()*1.6)
    ca = np.asarray(t["bb"])[:,1]
    # This is a geometry-only descriptor. Radius of gyration uses uniform CA mass.
    rg = float(np.linalg.norm(pdist(ca))/len(ca))
    parts = dict(internal=e["initial_internal"],clash=r["clash"],burden=burden,credit=refund,
                 hb=e["hb"]+e["directional"],shielded=e["shielded"],burial=e["burial"],
                 other=e["salt"]+e["opposite"]+e["like"]+e["debye"]+e["flory"])
    require(abs(sum(parts.values())-r["score"])<1.e-7,"static energy identity")
    positive = sum(1 for i,g,j,h,v in r["hits"] if j-i>4 and v>=.25)
    return dict(parts=parts,rg=rg,nonlocal_contacts=positive,
                satisfaction=float(credit.sum()/b.sum()),score=r["score"])


def check(src):
    score = read(src/"results.json")
    book = read(src/"graded.json.gz")
    meta = read(src/"labels.json.gz")["cases"]
    refs = {p:measured(p)[1] for p in book["pairs"]}
    receipt = {}
    errors = defaultdict(float)
    def compare(k,a,b):
        errors[k] = max(errors[k],float(abs(a-b)))
    for shard in range(4):
        for j,row in enumerate(read(src/f"trajectories-{shard}.json.gz")):
            i = shard+4*j
            case = book["cases"][i]
            bb = row["initial"]["bb"]
            ref = refs[case["pid"]]
            start = align(bb,ref)
            compare("start",start,case["before"])
            receipt[i] = neutral(row)
            for arm,versions in row["arms"].items():
                r = min(versions,key=lambda v:v["score"])
                a = case["arms"][arm]
                compare("travel",align(bb,r["bb"]),a["travel"])
                compare("delta",align(r["bb"],ref)-start,a["delta"])
                compare("score",r["score"],a["scores"]["full"])
    out = {}
    for pid,pairs in book["pairs"].items():
        if not pairs:
            continue
        target = score["targets"][pid]
        for k,stats in target["balance"]["metrics"].items():
            left,right = np.array([[meta[i][k],meta[j][k]] for i,j in pairs]).T
            compare("ks",ks_2samp(left,right,method="asymp").statistic,stats["ks"])
            spread = float(np.sqrt((np.var(left,ddof=1)+np.var(right,ddof=1))/2))
            if spread:
                compare("smd",(left.mean()-right.mean())/spread,stats["smd"])
        for arm,values in target["recognition"].items():
            s = [case["arms"][arm]["scores"]["full"] for case in book["cases"]]
            credit = [1 if s[i]<s[j] else .5 if s[i]==s[j] else 0 for i,j in pairs]
            compare("recognition",fmean(credit),values["full"]["accuracy"])
        groups = [[receipt[p[k]] for p in pairs] for k in (0,1)]
        def means(group):
            return {key:fmean(row[key] for row in group)
                    for key in ("rg","satisfaction","nonlocal_contacts","score")}
        margins = {k:fmean(receipt[j]["parts"][k]-receipt[i]["parts"][k] for i,j in pairs)
                   for k in groups[0][0]["parts"]}
        compare("component_sum",sum(margins.values()),target["recognition"]["neutral"]["full"]["mean_gap"])
        travel = {}
        for arm,stats in target["restoration"].items():
            small = [book["cases"][i]["arms"][arm] for i,_ in pairs]
            advance = -fmean(x["delta"] for x in small)
            distance = fmean(x["travel"] for x in small)
            compare("avg_travel",distance,stats["mean_step"])
            compare("avg_shift",advance,-stats["shift"]["mean"])
            travel[arm] = dict(mean_abs_delta=fmean(abs(x["delta"]) for x in small),
                net_inward_over_displacement=advance/distance if distance else None,
                max_inward=max(-x["delta"] for x in small),
                max_outward=max(x["delta"] for x in small))
        out[pid] = dict(near=means(groups[0]),far=means(groups[1]),far_minus_near=margins,travel=travel)
    require(max(errors.values())<1.e-6,"supplementary check")
    return dict(cases=len(receipt),errors=dict(errors),diagnostics=out)


if __name__=="__main__":
    src,dest = map(Path,sys.argv[1:])
    save(dest,encode(check(src)))

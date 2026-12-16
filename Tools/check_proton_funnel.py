"""After grading, recheck the ladder from raw selected coordinates and scores."""
from collections import defaultdict
import gzip
from itertools import islice
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory

import numpy as np
from scipy.stats import rankdata

from bend_model import properties
from check_elastic_results import measured
from contact_panel import encode, require
from fit_angles import angles, _internal
from funnel_model import background, library
from tip_archive import BLIND, cases, checked, read, save


def audit_offset(work):
    # Compare the new background readout to the previous stage evaluated
    # on its own coordinates and phases before any heavy-atom adjustments.
    lib = library(work)
    springs = np.array(read(BLIND)["stiffness"],float)
    errors = []
    for c in islice(cases(),72):
        aa = np.array(c["sequence"],np.int32)
        data = properties(aa)
        for t in c["arms"]["living"]:
            z = background(lib,aa,data,springs,t)
            old = t["eq"]-sum(t["terms"][k] for k in ("clash","polar","disulfide"))
            errors.append(float(abs(old-sum(z)-_internal(aa,angles(t["bb"]),springs))))
    return dict(n=len(errors),max_error=max(errors))


def fit(bb,ref):
    a,b = (np.asarray(x)[:,1] for x in (bb,ref))
    a,b = a-a.mean(axis=0), b-b.mean(axis=0)
    u,_,vt = np.linalg.svd(a.T@b)
    q = u@np.diag([1.,1.,np.sign(np.linalg.det(u@vt))])@vt
    return float(np.sqrt(np.square(a@q-b).sum()/len(b)))


def audit_rows(folder):
    meta = json.loads(checked(folder/"labels.json"))["labels"]
    packet = json.loads(gzip.decompress(checked(folder/"ladder.json.gz")))
    results = json.loads(checked(folder/"results.json"))["ladder"]
    refs = {pid:measured(pid)[1] for pid in results}
    groups = defaultdict(list)
    for mark,item,raw in zip(meta,packet["initial"],packet["rows"],strict=True):
        pid = mark["pid"]
        before = fit(item["bb"],refs[pid])
        for arm,ts in raw.items():
            r = min(ts,key=lambda t:t["score"])
            after = fit(r["bb"],refs[pid])
            groups[pid,arm].append((mark["goal"],mark["path"],r["score"],before,after))
    errors = defaultdict(float)
    path_stats = {}
    def compare(name,x,y):
        errors[name] = max(errors[name],float(abs(x-y)))
    for (pid,arm),rows in groups.items():
        goal,path,score,pre,post = np.array(rows).T
        compare("goal",np.max(abs(goal-pre)),0.)
        for key,select in (("near",goal<=4.),("far",goal>5.),("all",goal>0)):
            results_band = results[pid]["arms"][arm][key]
            compare("delta",np.mean((post-pre)[select]),results_band["mean_delta"])
            compare("median",np.median((post-pre)[select]),results_band["median_delta"])
            compare("improved",np.sum((post-pre)[select] < -1.e-8),results_band["improved"])
            e = score[select]
            a,b = np.where(goal[select][:,None]<goal[select][None,:])
            for x,band in ((goal[select],results_band),(post[select],results_band["final"])):
                compare("spearman",np.corrcoef(rankdata(x),rankdata(e))[0,1],band["spearman"])
                compare("pearson",np.corrcoef(x,e)[0,1],band["pearson"])
                value = (1.+np.sign(x[b]-x[a])*np.sign(e[b]-e[a]))/2.
                matched = path[select][b]==path[select][a]
                for prefix,mask in (("",x[a]!=x[b]),("matched_",matched & (x[a]!=x[b]))):
                    compare("pairs",mask.sum(),band[prefix+"pairs"])
                    compare("accuracy",value[mask].mean(),band[prefix+"accuracy"])
        if arm=="L_flex_live":
            # Secondary descriptive margins, within a shared path vs worst cross-path.
            def margins(near,far):
                diff = score[:,None]-score[None,:]
                mask = (goal[:,None]==far)&(goal[None,:]==near)
                paired = diff[mask&(path[:,None]==path[None,:])]
                return dict(worst=float(diff[mask].min()),paired_min=float(paired.min()),
                            paired_wins=int((paired>0.).sum()))
            shift = [float((post-pre)[(path==i)&(goal<=4.)].mean()) for i in range(8)]
            path_stats[pid] = dict(near_mean_deltas=shift,
                margins={f"{n:g}-{f:g}":margins(n,f)
                         for n,f in ((1.,2.),(2.,3.),(3.,4.5),(4.5,6.5),(6.5,9.))})
    require(max(errors.values())<1.e-6,"independent ladder check")
    return dict(max_errors=dict(errors),paths=path_stats,n=sum(map(len,groups.values())))


if __name__=="__main__":
    src,dest = map(Path,sys.argv[1:])
    out = audit_rows(src)
    with TemporaryDirectory(dir=dest.parent) as work:
        out["offset"] = audit_offset(Path(work).resolve())
    save(dest,encode(out))

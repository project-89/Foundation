"""Separate readout of sealed selections via proper-rotation SVD and direct counting."""
from collections import defaultdict
from itertools import combinations
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from check_elastic_results import measured
from contact_panel import jobs, ref, require
from tip_archive import checked, save
from contact_panel import encode


def load(root,name):
    raw = checked(root/name)
    return json.loads(gzip.decompress(raw) if name.endswith(".gz") else raw)


def deviation(bb,target):
    x,y = np.array(bb)[:,1],target[:,1]
    x = x-x.mean(axis=0)
    y = y-y.mean(axis=0)
    u,_,v = np.linalg.svd(x.T@y)
    if np.linalg.det(u@v)<0:
        u[:,-1] *= -1
    return float(np.linalg.norm(x@u@v-y)/np.sqrt(len(x)))


def readout(root):
    tables = load(root,"results.json")["panels"]
    blind,probes = (load(root,k+".json.gz")["rows"] for k in ("blind","probe"))
    groups = defaultdict(list)
    for job,row in zip(jobs(),blind,strict=True):
        groups[job[:2]].append((job[2],row))
    refs = dict(zip(ref.PRIMARY_PDBS,probes,strict=True))
    errors = []
    margins = defaultdict(dict)
    for (bank,p),group in groups.items():
        target = measured(p)[1]
        for name,summary in tables.items():
            stat = summary[bank][p]
            trials = [min(r[name],key=lambda t:t["score"]) for _,r in group]
            values = [r["score"] for r in trials]
            x = [deviation(t["bb"],target) for t in trials]
            errors.extend(abs(a-b) for a,b in zip(x,stat["rmsd"],strict=True))
            order = np.argsort(values,kind="stable").tolist()
            ranks = [sum(y<a for y in x)+1 for a in x]
            require(order[0]==stat["pick"] and ranks[order[0]]==stat["picked_rank"] and
                    order.index(x.index(min(x)))+1==stat["closest_energy_rank"],"independent rank")
            if bank=="blind":
                near,chosen = trials[x.index(min(x))],trials[order[0]]
                gap = {k:near.get(k,0.)-chosen.get(k,0.) for k in ("score","clash","polar","internal")}
                gap["offset"] = gap["score"]-gap["clash"]-gap["polar"]-gap["internal"]
                margins[name][p] = gap
            probe = min(z["score"] for z in refs[p][name])
            require(stat["native_rank"]==1+sum(y<=probe for y in values),"native rank")
            bins = {"within":[],"cross":[]}
            for i,j in combinations(range(len(group)),2):
                if x[i]==x[j]:
                    continue
                score = (x[i]-x[j])*(values[i]-values[j])
                bins["within" if group[i][0]==group[j][0] else "cross"].append(
                    1 if score>0 else 0 if score<0 else .5)
            for k,z in bins.items():
                require(len(z)==stat[k]["n"] and sum(z)/len(z)==stat[k]["accuracy"],"pair rate")
    require(max(errors)<1.e-7,"independent geometry")
    print(len(errors),"selected-start RMSDs. Maximum error",max(errors))
    return dict(selected=len(errors),max_error=max(errors),nearest_minus_pick=margins)


if __name__=="__main__":
    save(Path(sys.argv[2]),encode(readout(Path(sys.argv[1]))))

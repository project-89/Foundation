"""Exploratory post-grade breakdown of the fixed background. No reselection."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from contact_panel import encode, require
from fit_angles import angles, _rama
from funnel_score import summarize
from check_twist_results import ca_rmsd
from tip_archive import checked, save


def diagnose(folder):
    def read(name):
        raw = checked(folder/name)
        return json.loads(gzip.decompress(raw) if name.endswith(".gz") else raw)
    endpoints = read("endpoints.json")
    indices = {(pid,r["path"],r["goal"]):r
               for pid,arms in endpoints.items() for r in arms["L_flex_live"]}
    labels = read("labels.json")["labels"]
    items = read("inputs.json.gz")["items"]
    packet = read("ladder.json.gz")
    starts = packet["initial"]
    motion = defaultdict(list)
    groups = defaultdict(lambda:defaultdict(list))
    rest = defaultdict(list)
    for t,m,u,raw in zip(starts,labels,items,packet["rows"],strict=True):
        pid = m["pid"]
        r = indices[pid,m["path"],m["goal"]]
        if m["goal"]<=4.:
            end = raw["L_flex_live"][r["start"]]
            travel = ca_rmsd(end["bb"],np.asarray(t["bb"]))
            delta = r["after"]-r["before"]
            require(abs(delta)<=travel+1.e-8,"metric bound")
            motion[pid].append([travel,abs(delta),-delta])
        aa = np.array(u["sequence"],np.int32)
        phi,psi,_ = angles(u["bb"])[3*len(aa)-2:].reshape(3,-1)
        rama = float(_rama(aa,phi,psi))
        mechanical = t["terms"]["initial_internal"]
        rest[pid].append(mechanical-rama)
        env = r["initial"]-mechanical
        terms = dict(initial_rama=rama,initial_environment=env,scale=m["scale"],
                     score_without_initial_rama=r["energy"]-rama,
                     score_without_final_internal=r["energy"]-mechanical-r["internal"])
        for field,value in terms.items():
            groups[pid][field].append(dict(r,energy=value))
    out = {}
    for pid,collection in groups.items():
        span = max(rest[pid])-min(rest[pid])
        require(span<1.e-7,"fixed bends and peptide energy")
        stats = {}
        for name,rows in collection.items():
            z = summarize(rows)
            stats[name] = {k:{f:z[k][f] for f in ("spearman","accuracy","matched_accuracy")}
                           for k in ("near","far","all")}
        step,absolute,inward = np.mean(motion[pid],axis=0).tolist()
        out[pid] = dict(bend_and_peptide_span=span,ordering=stats,
                        near=dict(mean_step=step,mean_abs_change=absolute,
                                  mean_inward=inward,inward_over_travel=inward/step))
    return out


if __name__=="__main__":
    folder,dest = map(Path,sys.argv[1:])
    save(dest,encode(diagnose(folder)))

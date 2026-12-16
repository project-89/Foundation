"""Post-hoc descriptive audit only. The solver never receives these comparisons."""
from pathlib import Path
import sys

import numpy as np

from port_study import digest, encode, get


def compare(folder):
    geometry, post, pre = [get(folder/f"{k}.json.gz") for k in
                            ("geometry","endpoints","choices")]
    toy = get(folder/"toy.json.gz")
    dist = np.array([[v["rmsd"] for v in g["final"]] for g in geometry])
    first = np.array([[v["rmsd"] for v in g["first"]] for g in geometry])
    initial = np.array([g["start"]["rmsd"] for g in geometry])
    energies = np.array([[v["score"] for v in row] for row in post["arms"]])
    i = np.arange(len(dist))
    best = np.argmin(energies[:,:2],axis=1)
    correct = np.argmin(dist[:,:2],axis=1)
    selected = (np.array(pre["scores"]["living"])<0).astype(int)
    if any(np.min(np.abs(a[:,0]-a[:,1]))<=1.e-10 for a in (dist,energies)) or \
            np.min(abs(np.array(pre["scores"]["living"])))<=1.e-10:
        raise ValueError("ceiling audit assumes no ties")
    def summary(mask):
        def delta(x):
            return (x-initial)[mask].mean()
        return dict(n=mask.sum(),energy_winner_closer=(best==correct)[mask].sum(),
                    energy_winner_delta=delta(dist[i,best]),
                    live_first_delta=delta(first[i,selected]),
                    oracle_first_delta=delta(first[:,:2].min(axis=1)),
                    oracle_final_delta=delta(dist[:,:2].min(axis=1)),
                    oracle_final_improved=(dist[i,correct]<initial)[mask].sum(),
                    oracle_with_hold_delta=delta(dist.min(axis=1)),
                    mean_final_gap=abs(dist[mask,0]-dist[mask,1]).mean())
    near = np.array([g["band"]=="near" for g in geometry])
    masks = dict(all=np.ones(len(i),bool),near=near,far=~near)
    for pid in ("1vii","1crn","1pgb"):
        masks[pid+"_near"] = near & np.array([g["pid"]==pid for g in geometry])
    def max_feedback(row):
        return abs(np.asarray(row["history"]["living"])-row["history"]["replay"]).max()
    def count_diff(row,k):
        return (np.sign(row["scores"]["living"])!=np.sign(row["scores"][k])).sum()
    def hit(row):
        return {(i,j) for i,j,x in row if x>=.5}
    records = [hit(a[c]["hits"][-1]) for a,c in zip(post["arms"],selected,strict=True)]
    first_set = [hit(a[0]["hits"][0]) for a in post["arms"]]
    changed = [hit(a[0]["hits"][-1])!=hit(a[1]["hits"][-1]) for a in post["arms"]]
    lost = [x-y for x,y in zip(first_set,records,strict=True)]
    new = [y-x for x,y in zip(first_set,records,strict=True)]
    replaced = [any(set(edge).intersection(other) for edge in old for other in fresh)
                for old,fresh in zip(lost,new,strict=True)]
    return dict(scope="post-hoc, native access for grading only",
                groups={k:summary(v) for k,v in masks.items()},
                max_feedback=max_feedback(pre),positive_immediate=(np.array(pre["turns"])[:,:,3]>0).sum(),
                different_final_contact_sets=sum(changed),selected_cases_with_replacement=sum(replaced),
                selected_cases_with_loss=sum(bool(v) for v in lost),
                mirror_included_toy_differences={k:count_diff(toy,k) for k in ("fixed","replay","elastic")},
                results_sha256=digest((folder/"results.json").read_bytes()))


if __name__=="__main__":
    sys.stdout.buffer.write(encode(compare(Path(sys.argv[1]))))

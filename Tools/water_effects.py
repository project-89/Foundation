"""Descriptive post-run decomposition. Never used to choose a prospective winner."""
import argparse
from collections import defaultdict
import gzip
import json
from pathlib import Path
from statistics import mean

from contact_panel import digest, encode, jobs
from twist_study import checked, require
from water_grade import NEAR, PICKS

LAWS = ("A","B","P","C")


def partition(t):
    parts = t["terms"]
    b = parts["donor_b"] + parts["acceptor_b"]
    u = parts["donor_unpaired"] + parts["acceptor_unpaired"]
    require(b>0. and abs(parts["polar"]-1.60*u)<1.e-7,"polar budget")
    return dict(buried=b,unmet_fraction=u/b,paired=parts["paired"],cost=parts["polar"])


def difference(t,r):
    # Exact symmetric two-factor identity for the change in total unmet burial.
    a,b = partition(t),partition(r)
    x,y = a["buried"],b["buried"]
    u,v = a["unmet_fraction"],b["unmet_fraction"]
    volume = .8*(x-y)*(u+v)
    fraction = .8*(x+y)*(u-v)
    require(abs(volume+fraction-a["cost"]+b["cost"])<1.e-7,"product identity")
    return dict(near=a,comparison=b,burial_effect=volume,fraction_effect=fraction)


def readout(folder):
    data = checked(folder/"candidates.json.gz")
    scores = checked(folder/"scores.json")
    seal = checked(folder/"selections.json")
    archive = json.loads(seal)
    grade = json.loads(scores)
    require(archive["candidate_sha256"]==digest(data) and
            grade["selection_sha256"]==digest(seal),"sealed inputs")
    pools = defaultdict(list)
    for (bank,p,gen,_),s in zip(jobs(),json.loads(gzip.decompress(data))["rows"],strict=True):
        if bank=="blind":
            pools[p].append(s["arms"])
    summary = grade["summary"]["eq"]
    choices = archive["choices"]["eq"]
    out = {}
    for name in ("0_living","1_living"):
        source = "A"+name
        contrast = out[source] = {}
        for p,rows in pools.items():
            result = contrast[p] = {}
            i,j = (15 if p=="1vii" else NEAR[p]),PICKS[p]
            picks = choices[source]["blind"][p]["starts"]
            for law in LAWS:
                arm = law+name
                def price(t):
                    return (t["eq"] + (t["terms"]["excess"] if law in "BC" else 0.)
                            + (t["terms"]["polar"] if law in "PC" else 0.))
                recalculated = [[price(t) for t in row[source]] for row in rows]
                fixed = [r[k] for r,k in zip(recalculated,picks,strict=True)]
                reselected = [min(r) for r in recalculated]
                actual = choices[arm]["blind"][p]["scores"]
                same_start = [r[arm][k]["eq"] for r,k in zip(rows,picks,strict=True)]
                selected = summary[arm]["blind"][p]
                def view(values):
                    return dict(index=values.index(min(values)),gap=values[i]-values[j],
                                rank=1+sum(v<values[i] for v in values))
                starts = choices[arm]["blind"][p]["starts"]
                balance = difference(rows[i][arm][starts[i]],rows[j][arm][starts[j]])
                near,win = selected["closest_index"],selected["index"]
                actual_pair = difference(rows[near][arm][starts[near]],rows[win][arm][starts[win]])
                result[law] = dict(pair=[i,j],balance=balance,
                                   final_pair=[near,win], final_balance=actual_pair,
                                   base=view(choices[source]["blind"][p]["scores"]),
                                   repriced=view(fixed),repriced_all_starts=view(reselected),
                                   relaxed_same_starts=view(same_start),relaxed=view(actual),
                                   rmsd=selected["rmsd"],distance_rank=selected["selected_final_rank"],
                                   mean_drift=mean(t["self_rms"] for t in selected["endpoints"]),
                                   mean_pocket_drift=mean(t["self_o"] for t in selected["endpoints"]))
                require(selected["index"]==result[law]["relaxed"]["index"],"sealed choice")
    return dict(candidate_sha256=digest(data),scores_sha256=digest(scores),
                definition="Descriptive only. Fixed candidate i minus prior pick j. Negative favors i. "
                           "Repriced uses A geometries. Same starts fixes A's chosen starts. "
                           "All other start searches use all three starts for that law.",effects=out)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    print(encode(readout(parser.parse_args().folder)).decode(),end="")

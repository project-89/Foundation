"""Describe the premises of the exchange inequality on already graded endpoints."""
import argparse
from collections import defaultdict
import gzip
import json
from pathlib import Path

import numpy as np

from check_exchange_sites import reconstruct
from contact_panel import digest, encode, jobs
from twist_study import BLIND, checked, require


def account(t,r):
    # Compare nearer with the comparison shape using the same polar group IDs.
    x,y = (np.array(v["sites"]) for v in (t,r))
    require(np.array_equal(x[:,:2],y[:,:2]),"common sites")
    b,i = x[:,2:4].T
    b0,i0 = y[:,2:4].T
    d,d0 = np.maximum(b-i,0.),np.maximum(b0-i0,0.)
    more = b>b0+1.e-10
    worse = d>d0+1.e-10
    adequate = (i>=b-1.e-10) | (i-i0>=b-b0-1.e-10)
    require(np.array_equal(worse,~adequate),"sitewise inequality")
    side = x[:,1]>=5
    delta = 1.60*(d-d0)
    diff = t["terms"]["polar"]-r["terms"]["polar"]
    require(abs(delta.sum()-diff)<1.e-7,"site accounting")
    net = t["eq"]-r["eq"]
    return dict(groups=len(b),more=int(more.sum()),more_worse=int(sum(more&worse)),
                other_worse=int(sum(~more&worse)),sufficient=bool(not worse.any()),
                newly_covered=int(sum(more & (i>=b-1.e-10))),
                burial_change=float((b-b0).sum()),credit_change=float((np.minimum(b,i)-np.minimum(b0,i0)).sum()),
                new_penalty=float(delta[more].sum()),other_penalty=float(delta[~more].sum()),
                side_penalty=float(delta[side].sum()),backbone_penalty=float(delta[~side].sum()),
                deficit_gap=float(delta.sum()),product_gap=float(1.60*(b*(1-i)-b0*(1-i0)).sum()),
                no_internal_gap=float(1.60*((b*(i==0)).sum()-(b0*(i0==0)).sum())),
                total_gap=net,other_energy=net-diff,
                strain={k:t[k]-r[k] for k in ("omega","rama")} |
                       {k:t["terms"][k]-r["terms"][k] for k in ("clash","spring")})


def trace_control(state,k,sequence):
    # Keep the previous start and geometry fixed while changing one piece at a time.
    t = state["arms"]["prior"][k]
    b,i = reconstruct(np.array(sequence,np.int32),t,False).T
    raw = t["eq"]-t["terms"]["polar"]
    old_hinge = 1.60*np.maximum(b-i,0.).sum()
    rows = np.asarray(t["sites"])
    side = rows[:,1]>=5
    d = 1.60*np.maximum(rows[:,2]-rows[:,3],0.)
    full = raw+d.sum()
    require(abs(full-t["shadow"])<1.e-7,"prior rescore")
    return dict(old=t["eq"],backbone=float(raw+old_hinge),mixed=float(raw+d[~side].sum()),
                full=float(full),reselected=min(z["shadow"] for z in state["arms"]["prior"]),
                relaxed=min(z["eq"] for z in state["arms"]["living"]))


def analyze(folder):
    blob = checked(folder/"candidates.json.gz")
    scores = checked(folder/"scores.json")
    picks = checked(folder/"selections.json")
    s,c = json.loads(scores),json.loads(picks)
    require(s["selection_sha256"]==digest(picks) and c["candidate_sha256"]==digest(blob),"inputs")
    groups,seq = defaultdict(list),defaultdict(list)
    cases = json.loads(gzip.decompress(checked(BLIND)))["cases"]
    for (bank,p,_,_),case,row in zip(jobs(),cases,json.loads(gzip.decompress(blob))["rows"],strict=True):
        if bank=="blind":
            groups[p].append(row)
            seq[p].append(case["sequence"])
    out = {}
    for arm in ("exact","held","local","frozen","living"):
        out[arm] = {}
        for p,rows in groups.items():
            z = s["summary"]["eq"][arm]["blind"][p]
            starts = c["choices"]["eq"][arm]["blind"][p]["starts"]
            chosen = [r["arms"][arm][k] for r,k in zip(rows,starts,strict=True)]
            i = z["closest_index"]
            j = z["index"]
            # When the closest wins, use the next-best energy to avoid self-comparison.
            if i==j:
                j = c["choices"]["eq"][arm]["blind"][p]["order"][1]
            a = account(chosen[i],chosen[j])
            prior = {"1vii":13,"1crn":11,"1pgb":15}[p]
            near = {"1vii":15,"1crn":20,"1pgb":20}[p]
            out[arm][p] = dict(closest=i,compared=j,top=z["index"],actual=a,
                              old_pair=[near,prior],historical_pair=account(chosen[near],chosen[prior]))
            if arm=="living":
                starts = c["choices"]["eq"]["prior"]["blind"][p]["starts"]
                near,comparison = (trace_control(rows[k],starts[k],seq[p][k]) for k in (i,j))
                out[arm][p]["prior_fixed_sequence"] = {k:near[k]-comparison[k] for k in near}
                before = s["summary"]["eq"]["prior"]["blind"][p]["index"]
                after = z["index"]
                a,b = (trace_control(rows[k],starts[k],seq[p][k]) for k in (before,after))
                out[arm][p]["old_minus_new_pick"] = {k:a[k]-b[k] for k in a}
    return dict(scope="Post-grade description. Nearest minus winner, or nearest minus "
                      "runner-up if nearest won. Also compare the historical A1 identities. "
                      "Difference tolerance 1e-10 for the site counts only.",
                scores_sha256=digest(scores),comparisons=out)


if __name__=="__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("folder",type=Path)
    print(encode(analyze(parser.parse_args().folder)).decode(),end="")

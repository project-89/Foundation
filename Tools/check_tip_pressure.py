"""Post-grade decomposition only. No changes to score, candidates, choices or gates."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from contact_panel import encode, jobs, require
from tip_archive import cases, checked, save
from tip_metrics import block
from tip_recompute import geometry


def pressure(aa,t,r):
    # For a split proxy and for a resolved group, count the largest original
    # cost per group pair, retaining all backbone slots as distinct groups.
    _,_,clashes = geometry(aa,t,r)
    largest = defaultdict(float)
    deepest = defaultdict(float)
    for z in clashes:
        k = block(z)
        largest[k] = max(largest[k],z[6])
        deepest[k] = max(deepest[k],z[5]-z[4])
    total = sum(z[6] for z in clashes)
    require(abs(r["clash"]-total)<1.e-7,"clash decomposition")
    return dict(total=total,one_per_group=sum(largest.values()),groups=len(largest),
                repeated=total-sum(largest.values()),deep_groups=sum(x>=.4 for x in deepest.values()),
                severe_groups=sum(x>=1. for x in deepest.values()),polar=r["polar"],
                score=r["score"],other=r["score"]-total-r["polar"])


def decompose(src):
    inputs = list(cases())
    rows = json.loads(gzip.decompress(checked(src/"blind.json.gz")))["rows"]
    choices = json.loads(checked(src/"choices.json"))["selection"]
    panels = json.loads(checked(src/"results.json"))["panels"]
    out = {}
    for p,stat in panels["L_atom_live"]["blind"].items():
        ids = [i for i,job in enumerate(jobs()) if job[:2]==("blind",p)]
        out[p] = {}
        for label,j in (("closest",stat["closest_index"]),("pick",stat["pick"]),
                        ("historical_closest",panels["L_archive"]["blind"][p]["closest_index"])):
            i = ids[j]
            k = choices["L_archive" if label=="historical_closest" else "L_atom_live"]["blind"][p]["starts"][j]
            case = inputs[i]
            t = case["arms"]["living"][k]
            out[p][label] = dict(index=j,start=k)
            for name in ("proxy_live","atom_live"):
                r = rows[i]["living"][name][k]
                out[p][label][name] = pressure(np.array(case["sequence"],np.int32),t,r)
    return out


if __name__=="__main__":
    save(Path(sys.argv[2]),encode(decompose(Path(sys.argv[1]))))

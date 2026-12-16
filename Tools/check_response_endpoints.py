"""Exploratory endpoint diagnostic. No search, reselection or change to a gate."""
import sys
from pathlib import Path

import numpy as np

from check_collective_return import read
from contact_panel import digest, encode, require
from tip_archive import checked, save


def rescore(folder):
    seal = read(folder/"choices.json.gz")
    scores = {}
    for j,sha in enumerate(seal["shards"]):
        file = folder/f"trajectories-{j}.json.gz"
        require(digest(checked(file))==sha,"prediction seal")
        for i,row in enumerate(read(file)):
            idx = j+4*i
            scores[idx] = {}
            t = row["initial"]
            b0 = np.array([s[2] for s in t["sites"]])
            for arm,k in row["starts"].items():
                _,water,_,penalty = arm.split("_")
                z = row["arms"][arm][k]
                # No changed starts or coordinates. Retain every non-water term.
                b = np.array(z["shell"]["exposure"][-1])
                shift = sum(z["shell"]["offsets"][-1])
                base = t["eq"]+z["internal"]+z["clash"]
                def deficit(burial):
                    return float(1.6*np.maximum(burial-z["I"],0.).sum()) if penalty=="full" else 0.
                both = dict(held=base+deficit(b0),fresh=base+shift+deficit(b))
                require(abs(both[water]-z["score"])<1.e-7,"own score")
                scores[idx][arm] = both
    return scores


def grade(scores,folder):
    graded,results = read(folder/"graded.json.gz"),read(folder/"results.json")
    table = {}
    for pid,pairs in graded["pairs"].items():
        table[pid] = {}
        for arm,z in results["targets"][pid]["arms"].items():
            def compare(pair,water):
                i,j = pair
                gap = scores[j][arm][water]-scores[i][arm][water]
                return 1. if gap>0. else .5 if gap==0. else 0.
            rows = [[compare(p,w) for w in ("held","fresh")] for p in pairs]
            held,fresh = map(sum,zip(*rows))
            table[pid][arm] = dict(held=held,fresh=fresh,gained=sum(x<y for x,y in rows),
                                   lost=sum(x>y for x,y in rows))
            require(table[pid][arm][arm.split("_")[1]]==len(rows)*z["rank"]["accuracy"],
                    "ranking parity")
    return table


if __name__=="__main__":
    source,dest = map(Path,sys.argv[1:])
    scores = rescore(source)
    save(dest,encode(dict(endpoints=scores,summary=grade(scores,source))))

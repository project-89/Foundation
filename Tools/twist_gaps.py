"""Post-run energy accounting. All starts, geometries and primary decisions stay fixed."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys

from contact_panel import jobs


def diagnose(folder):
    values = json.loads((folder/"scores.json").read_bytes())["summary"]
    choices = json.loads((folder/"selections.json").read_bytes())["choices"]["eq"]["living"]["blind"]
    rows = json.loads(gzip.decompress((folder/"candidates.json.gz").read_bytes()))["rows"]
    banks = defaultdict(list)
    for (kind,p,gen,_),s in zip(jobs(),rows,strict=True):
        if kind=="blind":
            banks[p].append((gen,s))
    result = {}
    for p,group in banks.items():
        selected = choices[p]
        panel = values["eq"]["living"]["blind"][p]
        winner = panel["index"]
        terms = []
        for (gen,row),k,total in zip(group,selected["starts"],selected["scores"],strict=True):
            t = row["arms"]["living"][k]
            z = dict(t["terms"])
            del z["raw"]
            z.update(rama=t["rama"],omega=row["omega"])
            assert abs(sum(z.values())-total)<1e-7
            terms.append(z)
        full = selected["scores"]
        subtracted = [s-t["omega"] for s,t in zip(full,terms,strict=True)]
        def record(i):
            gap = {key:v-terms[winner][key] for key,v in terms[i].items()}
            assert abs(sum(gap.values())-(full[i]-full[winner]))<1e-7
            return dict(index=i, generator=group[i][0], gap=full[i]-full[winner], components=gap,
                        rank=selected["order"].index(i)+1,
                        rank_without_omega=sorted(range(len(group)),key=subtracted.__getitem__).index(i)+1,
                        relative_without_omega=subtracted[i]-subtracted[winner])
        result[p] = dict(winner=winner, winner_costs=terms[winner],
                         without_omega=subtracted.index(min(subtracted)),
                         closest=record(panel["closest_index"]),
                         prior=record(values["prior_near"][p]))
    return result


if __name__=="__main__":
    print(json.dumps(diagnose(Path(sys.argv[1])),indent=2,sort_keys=True,allow_nan=False))

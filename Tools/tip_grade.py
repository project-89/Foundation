"""Grade only after the two disjoint packets and the choice file are sealed."""
from collections import Counter, defaultdict

import numpy as np

from contact_panel import jobs, ref, require
from tip_archive import PRIOR, SOURCES, read
from tip_coarse import clashes
from tip_metrics import block, compare_clashes
from tip_model import VARIANTS, key, records
from tip_rank import grade
from tip_recompute import geometry, verify


def verify_all(items,rows):
    errors = defaultdict(float)
    count = changes = comparisons = 0
    for case,row in zip(items,rows,strict=True):
        aa = np.array(case["sequence"],np.int32)
        for source,arms in row.items():
            for name,trials in arms.items():
                for t,r in zip(case["arms"][source],trials,strict=True):
                    for k,v in verify(aa,t,r,name.endswith("_ss")).items():
                        errors[k] = max(errors[k],v)
                    count += 1
            for name,trials in arms.items():
                if "live" in name:
                    for l,f in zip(trials,arms[name.replace("live","fixed")],strict=True):
                        require(l["trace"][0]==f["trace"][0] and l["trace"][1]==f["trace"][1],
                                "same initial conditions and first sweep")
                        require(l["K"]!=f["K"] and len(set(f["K"]))==1,"feedback contrast")
                        changes += l["state"]!=f["state"]
                        comparisons += 1
    return dict(endpoints=count,max_error=dict(errors),changed=changes,comparisons=comparisons)


def at_start(aa,t,r,old):
    # Identical backbone, burial, case, and start even if the new scorer chose differently.
    sites = np.array(t["sites"])
    b,prior = sites[:,2:4].T
    new = np.array(r["I"])
    _,_,final = geometry(aa,t,r)
    comp = compare_clashes(old,final)
    old_side = {block(z) for z in old if z[1]>=5 or z[3]>=5}
    new_side = {block(z) for z in final if z[1]>=5 or z[3]>=5}
    def count(mask):
        return int(np.count_nonzero(mask))
    return dict(groups=len(b),empty=count((b>0)&(new==0)),incomplete=count(b>new),
                old_incomplete=count(b>prior),old_empty=count((b>0)&(prior==0)),
                recovered=count((b>prior)&(new>=b)),lost=count((b<=prior)&(new<b)),
                newfound=count((b>0)&(prior==0)&(new>0)),
                old_polar=t["terms"]["polar"],polar=r["polar"],old_clash=t["terms"]["clash"],
                clash=r["clash"],links=len(r["links"]),extra=comp["new_only_cost"],
                old_contacts=len(old),contacts=len(final),old_side_groups=len(old_side),
                side_groups=len(new_side),cleared_groups=len(old_side-new_side),
                introduced_groups=len(new_side-old_side),
                bb=comp["bb"]["cost"],cleared=sum(comp[k]["cleared_cost"] for k in ("mixed","side")),
                deep=sum(z[5]-z[4]>=.4 for z in final),old_deep=sum(z[5]-z[4]>=.4 for z in old))


def matched(items,rows,selection,panels):
    out = defaultdict(lambda:defaultdict(lambda:defaultdict(list)))
    index = Counter()
    for job,case,row in zip(jobs(),items,rows,strict=True):
        bank,p,_,_ = job
        i = index[bank,p]
        index[bank,p] += 1
        aa = np.array(case["sequence"],np.int32)
        for prefix,src in zip(("L_","F_"),SOURCES,strict=True):
            k = selection[prefix+"archive"][bank][p]["starts"][i]
            t = case["arms"][src][k]
            old = clashes(aa,t)
            for name,trials in row[src].items():
                out[prefix+name][bank][p].append(at_start(aa,t,trials[k],old))
    nearest,totals = {},{}
    for arm,banks in out.items():
        nearest[arm],totals[arm] = {},{}
        for bank,group in banks.items():
            nearest[arm][bank],totals[arm][bank] = {},{}
            for p,z in group.items():
                j = panels[arm[:2]+"archive"][bank][p]["closest_index"]
                nearest[arm][bank][p] = dict(index=j,**z[j])
                totals[arm][bank][p] = dict(sum(map(Counter,z),Counter()))
    return out,nearest,totals


def bridges(rows,probes,selection,panels):
    p = "1crn"
    subset = [row for row,job in zip(rows,jobs(),strict=True) if job[:2]==("blind",p)]
    probe = probes[list(ref.PRIMARY_PDBS).index(p)]
    result = {}
    for prefix,src in zip(("L_","F_"),SOURCES,strict=True):
        for shape,law,linked in VARIANTS:
            if not linked:
                continue
            variant = key(shape,law,linked)
            arm = prefix+variant
            sel = selection[arm]["blind"][p]
            stat = panels[arm]["blind"][p]
            links = [row[src][variant][j]["links"] for row,j in zip(subset,sel["starts"],strict=True)]
            result[arm] = dict(all=links,selected=links[stat["pick"]],closest=links[stat["closest_index"]],
                               probe=probe[src][variant][stat["native_start"]]["links"])
    return result


def report(inputs,rows,refs,probes,scores,probe_scores,selection):
    panel = grade(scores,probe_scores,selection)
    previous = read(PRIOR/"scores.json")["summary"]["eq"]
    for prefix,src in zip(("L_","F_"),SOURCES,strict=True):
        for bank,targets in panel[prefix+"archive"].items():
            for p,v in targets.items():
                w = previous[src][bank][p]
                require(v["closest_index"]==w["closest_index"] and v["pick"]==w["index"]
                        and v["native_rank"]==w["rank"] and abs(v["picked_rmsd"]-w["rmsd"])<1.e-7,
                        "historical parity")
    validation = verify_all(inputs+refs,rows+probes)
    raw,near,totals = matched(inputs,rows,selection,panel)
    pairing = bridges(rows,probes,selection,panel)
    tests = {}
    for p,v in panel["L_atom_live"]["blind"].items():
        a = near["L_atom_live"]["blind"][p]
        b = near["L_proxy_live"]["blind"][p]
        controls = [panel[arm]["blind"][p] for arm in ("L_archive","L_proxy_live")]
        tests[p] = dict(fewer_deficits=a["incomplete"]<min(a["old_incomplete"],b["incomplete"]),
                        less_crowding=a["clash"]<min(a["old_clash"],b["clash"]),
                        closest=v["picked_rank"]==1,recognized=v["native_rank"]==1,
                        within=all(v["within"]["accuracy"]>c["within"]["accuracy"] for c in controls),
                        cross=all(v["cross"]["accuracy"]>c["cross"]["accuracy"] for c in controls),
                        beats_fixed=v["picked_rmsd"]<panel["L_atom_fixed"]["blind"][p]["picked_rmsd"])
    return raw,dict(panels=panel,closest=near,totals=totals,checks=validation,bridges=pairing,tests=tests)

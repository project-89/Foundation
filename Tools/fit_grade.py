"""Post-seal checks and paired comparisons. No import from the prediction worker to here."""
from collections import defaultdict
import gzip
import json

import numpy as np

from check_elastic_results import measured
from check_twist_results import ca_rmsd
from contact_panel import digest, ref, require
from fit_angles import check, angles
from fit_metrics import partner_grade
from fit_model import ARMS, PROXY, OLD, previous, get_inputs
from fit_verify import verify
from tip_archive import BLIND, checked, read
from tip_rank import _panel, _panels
from tip_recompute import verify as verify_proxy

BASE = "L_held_wide_live"
MAIN = "L_joint_cone_live"
PROX = "L_proxy_live"
AUDIT = "954be236021af25aabfed634f78d50e1cb68e845f7fadca581bd11465278cc29"


def check_split(kind,packet):
    springs = np.array(read(BLIND)["stiffness"])
    prior = previous(kind)
    if kind=="side-only":
        old = [row["rows"] for row in prior.values()]
    else:
        old = [row["living"] for row in prior["rows"]]
    errors = defaultdict(float)
    counts = defaultdict(int)
    drift = 0.
    for case,rows,ref_rows in zip(get_inputs(kind),packet["rows"],old,strict=True):
        aa = np.array(case["sequence"],np.int32)
        for arm,trials in rows.items():
            if arm=="gate_only":
                continue
            for k,(t,r) in enumerate(zip(case["arms"]["living"],trials,strict=True)):
                if arm in PROXY or arm.startswith("L_held_wide"):
                    key = arm[2:].replace("held_wide","atom")
                    direct = ref_rows[key][k]
                    require(all(r[g]==direct[g] for g in ("score","state","clash","polar","I","K")),
                            f"prior parity {kind} {arm}")
                    counts["prior"] += 1
                if arm in PROXY:
                    verify_proxy(aa,t,r,False)
                    continue
                strict,mobile,live = ARMS[arm]
                stats = {**check(aa,t,r,springs),**verify(aa,t,r,strict)}
                base = t["eq"]-sum(t["terms"][s] for s in ("clash","polar","disulfide"))
                stats["score"] = abs(r["score"]-(base+r["clash"]+r["polar"]+r["internal"]))
                for name,value in stats.items():
                    errors[name] = max(errors[name],float(value))
                counts["atom"] += 1
                if mobile:
                    counts["joint"] += 1
                    counts["moved"] += int(r["drift"]>0)
                    counts["accepted"] += sum(step[1]>0 for step in r["steps"])
                    drift = max(drift,r["drift"])
                    held = rows[arm.replace("joint","held")][k]
                    require(r["trace"][:11]==held["trace"][:11],"path before first accommodation")
                    counts["lower_score"] += int(r["score"]<held["score"]-1.e-9)
                    counts["lower_clash"] += int(r["clash"]<held["clash"]-1.e-9)
                if live:
                    fixed = rows[arm.replace("_live","_fixed")][k]
                    require(r["trace"][:3]==fixed["trace"][:3] and r["K"]!=fixed["K"],"field contrast")
    require(max(errors.values())<1.e-6 and drift<=1.60000001,"verification")
    return dict(counts=dict(counts),max_error=dict(errors),max_drift=drift)


def compare_frames(t,rows,j,target):
    stats = {}
    initial = ca_rmsd(t["bb"],target)
    for arm,starts in rows.items():
        r = starts[j]
        packed = dict(score=r["score"],clash=r["clash"],polar=r["polar"],
                      before=initial,after=ca_rmsd(r["bb"],target))
        if arm in ARMS:
            diff = np.array(r["angles"])-angles(t["bb"])
            bends,x,y,z = np.split(diff,[3*len(r["bb"])-2,4*len(r["bb"])-2,5*len(r["bb"])-2])
            packed.update(peak=r["drift"],internal=r["internal"],accepted=sum(d>0 for _,d,_ in r["steps"]),
                          max_angle_deg=[float(np.rad2deg(abs(a)).max()) for a in (bends,x,y,z)])
        stats[arm] = packed
    return stats


def rank(rows,selection,probe):
    targets = {p:measured(p)[1] for p in ref.PRIMARY_PDBS}
    probes = dict(zip(ref.PRIMARY_PDBS,probe["rows"],strict=True))
    inputs = _panels(get_inputs("blind"))
    tables = defaultdict(lambda:defaultdict(dict))
    nearest,tests = defaultdict(dict),{}
    for (bank,p),group in _panels(rows).items():
        names = [g for g,_ in group]
        for arm in selection:
            sel = selection[arm][bank][p]
            errors = [ca_rmsd(r[arm][j]["bb"],targets[p])
                      for (_,r),j in zip(group,sel["starts"],strict=True)]
            reference = [z["score"] for z in probes[p][arm]]
            tables[arm][bank][p] = _panel(sel,names,errors,reference)
        baseline = tables[BASE][bank][p]
        for arm in selection:
            z = tables[arm][bank][p]
            z["input_rank"] = 1+sum(x<baseline["rmsd"][z["pick"]] for x in baseline["rmsd"])
            z["same_candidate"] = z["pick"]==baseline["pick"]
        # Every arm uses this exact candidate and start for the accommodation test.
        i = tables[BASE][bank][p]["closest_index"]
        j = selection[BASE][bank][p]["starts"][i]
        t = inputs[bank,p][i][1]["arms"]["living"][j]
        same = compare_frames(t,group[i][1],j,targets[p])
        # Separately preserve the older archive convention, before tip repacking.
        older = []
        for h,(_,item) in enumerate(inputs[bank,p]):
            ts = item["arms"]["living"]
            k = min(range(3),key=lambda k:ts[k]["eq"])
            older.append((ca_rmsd(ts[k]["bb"],targets[p]),h,k))
        _,h,k = min(older)
        original = inputs[bank,p][h][1]["arms"]["living"][k]
        archive = compare_frames(original,group[h][1],k,targets[p])
        nearest[bank][p] = dict(index=i,start=j,arms=same,
                                 archive=dict(index=h,start=k,arms=archive))
        if bank=="blind":
            a,b = same[MAIN],same["L_held_cone_live"]
            v = tables[MAIN][bank][p]
            controls = [tables[c][bank][p] for c in (BASE,PROX)]
            tests[p] = dict(lower_clash=a["clash"]<b["clash"]-1.e-9,
                lower_score=a["score"]<b["score"]-1.e-9,
                closest=v["picked_rank"]==1,recognition=v["native_rank"]==1,
                closer=all(v["picked_rmsd"]<c["picked_rmsd"]-1.e-9 for c in controls),
                better_rank=all(v["picked_rank"]<c["picked_rank"] for c in controls),
                within=all(v["within"]["accuracy"]>c["within"]["accuracy"] for c in controls),
                cross=all(v["cross"]["accuracy"]>c["cross"]["accuracy"] for c in controls),
                beats_fixed=v["picked_rmsd"]<tables["L_joint_cone_fixed"][bank][p]["picked_rmsd"]-1.e-9)
    return dict(panels=tables,closest=nearest,blind_tests=tests)


def measured_rates(side):
    raw = checked(OLD/"audit.json.gz")
    require(digest(raw)==AUDIT,"reference screen")
    truth = json.loads(gzip.decompress(raw))
    order = list(previous("side-only"))
    items = get_inputs("side-only")
    panel = {}
    for p,item,row,picks in zip(order,items,side["rows"],side["starts"],strict=True):
        panel[p] = dict(sequence=item["sequence"],rows=row,picks=picks)
    rates = partner_grade(panel,truth)
    prior = rates[BASE]["total"]["sites"]
    require([prior[k] for k in ("empty","measured","predicted","tp","fp")]==[217,31,60,22,38],
            "earlier empty-site control")
    tests = {}
    for k in ("gate_only","L_held_cone_live",MAIN):
        s = rates[k]["total"]["sites"]
        tests[k] = dict(higher_precision=(s["precision"] or 0)>prior["precision"],
                        fewer_unsupported=s["fp"]<prior["fp"],retains_count=s["tp"]>=prior["tp"])
        def recovered(arm):
            return {(p,*z["site"]) for p,v in rates[arm]["by_target"].items()
                    for z in v["site_labels"] if z["matched"]}
        def matched(arm):
            return {(p,*z["site"],*partner) for p,v in rates[arm]["by_target"].items()
                    for z in v["site_labels"] for partner in z["matched"]}
        retained = {x[:3] for x in matched(BASE)&matched(k)}
        tests[k].update(retained=len(recovered(BASE)&recovered(k)),gained=len(recovered(k)-recovered(BASE)),
                        same_partner_retained=len(retained))
    return dict(rates=rates,partner_tests=tests)

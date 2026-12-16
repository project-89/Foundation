"""Reconstruct sealed selections, assess initial balance and quantify motion."""
from collections import defaultdict
import gzip
import json
from statistics import fmean, median

import numpy as np

from check_elastic_results import measured
from check_twist_results import ca_rmsd
from contact_panel import PANELS, digest, encode, require
from fit_angles import angles, _internal
from fit_model import start_choices
from funnel_contacts import verify as check_static
from funnel_ladder import _rmsd
from return_match import match
from return_motion import motion, aggregate
from return_verify import verify
from return_worker import ARMS, choose
from tip_archive import checked, pack, save
from tip_metrics import heavy_clashes

TOL = 1.e-8


def unpack(path):
    return json.loads(gzip.decompress(checked(path)))


def audit_panel(folder,inputs,labels):
    """Verify the blinded sample against the preparation log and re-solve matching."""
    groups = {pid:[] for pid in PANELS["blind"]}
    for p in inputs["fixtures"]:
        a,b = sorted(p,key=lambda i:labels["cases"][i]["band"]=="far")
        l,r = [labels["cases"][i] for i in (a,b)]
        require(l["pid"]==r["pid"] and (l["band"],r["band"])==("near","far"),"bands")
        groups[l["pid"]].append((a,b))
    for pid,pairs in groups.items():
        raw = checked(folder/(pid+".json.gz"))
        info = labels["provenance"][pid]
        require(digest(raw)==info["sha256"],"preparation digest")
        ledger = json.loads(gzip.decompress(raw))
        matches,stats = match(ledger["rows"])
        require(stats==info["balance"]==ledger["balance"] and matches==ledger["pairs"],"matching")
        recorded = []
        for pair in pairs:
            ids = []
            for i in pair:
                y = labels["cases"][i]
                j = y["index"]
                ids.append(j)
                require(y==dict(ledger["rows"][j],pid=pid,index=j) and
                        inputs["items"][i]["bb"]==ledger["coordinates"][j],"matched inputs")
            recorded.append(ids)
        require(sorted(recorded)==sorted(matches),"fixtures")
    return groups


def difference(values):
    return dict(n=len(values),mean=fmean(values),median=median(values),
                closer=sum(v < -TOL for v in values),farther=sum(v > TOL for v in values),
                tied=sum(abs(v)<=TOL for v in values))


def rank(gaps):
    # Positive far minus near means the closer candidate wins.
    wins = sum(x>0 for x in gaps)
    ties = sum(x==0 for x in gaps)
    return dict(wins=wins,ties=ties,n=len(gaps),accuracy=(wins+.5*ties)/len(gaps),
                mean_gap=fmean(gaps),median_gap=median(gaps))


def scores(t,r):
    strain = t["terms"]["initial_internal"]+r["internal"]
    env = t["eq"]-t["terms"]["initial_internal"]
    local = strain+r["clash"]
    require(abs(local+env+r["polar"]-r["score"])<1.e-6,"component sum")
    return dict(full=r["score"],local=local,strain=strain,clash=r["clash"],
                nonlocal_score=env+r["polar"],environment=env,polar=r["polar"],
                without_polar=r["score"]-r["polar"],initial=t["eq"],
                hb=t["terms"]["hb"]+t["terms"]["directional"],shielded=t["terms"]["shielded"])


def summarize(pairs,cases):
    if not pairs:
        return {}
    counts,stats = {},{}
    near = [i for i,_ in pairs]
    for arm in ("neutral",*ARMS):
        def get(i):
            return cases[i]["arms"][arm]
        stats[arm] = {term:rank([get(j)["scores"][term]-get(i)["scores"][term] for i,j in pairs])
                      for term in get(near[0])["scores"]}
        if arm=="neutral":
            continue
        rows = [get(i) for i in near]
        final = difference([r["delta"] for r in rows])
        counts[arm] = dict(shift=final,mean_step=fmean(v["travel"] for v in rows),
                           mean_after=fmean(v["after"] for v in rows),
                           moves=aggregate([v["moves"] for v in rows]),
                           starts=[difference([v["all_delta"][k] for v in rows]) for k in range(3)])
    contrasts = {}
    for a,b in [("block_live","block_fixed"),("joint_live","joint_fixed"),
                *((f"block_{law}",f"{mode}_{law}") for law in ("live","fixed")
                  for mode in ("single","short","joint"))]:
        both = [(cases[i]["arms"][a],cases[i]["arms"][b]) for i in near]
        contrasts[a+"_vs_"+b] = dict(
            selected=difference([u["delta"]-v["delta"] for u,v in both]),
            matched_starts=difference([x-y for u,v in both
                for x,y in zip(u["all_delta"],v["all_delta"],strict=True)]),
            same_start=sum(u["start"]==v["start"] for u,v in both))
    def better(z):
        return z["mean"]<0 and z["median"]<0 and z["closer"]>z["n"]/2
    def acc(arm,k="full"):
        return stats[arm][k]["accuracy"]
    z = counts["block_live"]["shift"]
    recognition = (acc("neutral")>max(.5,acc("neutral","local")) and
                   acc("neutral","nonlocal_score")>.5)
    macroscopic = (z["mean"]<=-.10 and better(z) and all(
        better(contrasts["block_live_vs_"+mode+"_live"]["selected"])
        for mode in ("joint","single","short")))
    edge = (better(contrasts["block_live_vs_block_fixed"]["selected"]) and
            acc("block_live")>acc("block_fixed"))
    return dict(recognition=stats,restoration=counts,contrasts=contrasts,
                gates=dict(recognition=recognition,macroscopic=macroscopic,living_edge=edge),
                bands={k:[float(f(cases[q[idx]]["before"] for q in pairs))
                          for f in (min,fmean,max)] for idx,k in enumerate(("near","far"))})


def grade(folder,*,panel_audit=audit_panel):
    packet = unpack(folder/"choices.json.gz")
    inputs,labels = [unpack(folder/(name+".json.gz")) for name in ("inputs","labels")]
    require(digest(checked(folder/"inputs.json.gz"))==packet["input_sha256"]==
            labels["input_sha256"],"input pin")
    groups = panel_audit(folder,inputs,labels)
    rows = [None]*len(inputs["items"])
    for j,sha in enumerate(packet["shards"]):
        raw = checked(folder/f"trajectories-{j}.json.gz")
        require(digest(raw)==sha,"prediction digest")
        rows[j::4] = json.loads(gzip.decompress(raw))
    for row in rows:
        require(set(row["arms"])==set(ARMS) and row["starts"]==start_choices(row["arms"]),"starts")
    require(packet["choices"]==choose(rows,inputs["fixtures"]),"selection replay")
    springs = np.array(inputs["springs"],float)
    refs = {pid:measured(pid)[1] for pid in groups}
    cases = []
    counts,errors = defaultdict(int),defaultdict(float)
    def record(values):
        for k,v in values.items():
            errors[k] = max(errors[k],float(abs(v)))
    for i,(meta,item,row) in enumerate(zip(labels["cases"],inputs["items"],rows,strict=True)):
        aa = np.array(item["sequence"],np.int32)
        t = row["initial"]
        ref = refs[meta["pid"]]
        require(item["bb"]==t["bb"] and abs(t["eq"]-sum(t["terms"].values()))<1.e-8,"background")
        before = ca_rmsd(t["bb"],ref)
        neutral = row["neutral"]
        require(neutral["state"]==meta["state"] and neutral["bb"]==t["bb"],"prepacked state")
        record(check_static(aa,t,neutral,3,springs))
        atoms = [{k:np.array(v) for k,v in d.items()} for d in neutral["atoms"]]
        clashes = heavy_clashes(np.asarray(t["bb"]),atoms)
        record(dict(matched_strain=meta["strain"]-_internal(aa,angles(t["bb"]),springs),
                    matched_clash=neutral["clash"]-meta["clash"],
                    matched_local=sum(z[6] for z in clashes if z[2]-z[0]<=4)-meta["local"],
                    matched_backbone=sum(z[6] for z in clashes if z[1]<=3 and z[3]<=3)-meta["backbone"],
                    initial_distance=before-meta["rmsd"]))
        arms = dict(neutral=dict(scores=scores(t,neutral)))
        for arm,(_,mode,live) in ARMS.items():
            trials = row["arms"][arm]
            for k,r in enumerate(trials):
                record(verify(aa,t,r,mode,springs))
                counts["trials"] += 1
                if live:
                    fixed = row["arms"][arm.replace("_live","_fixed")][k]
                    require(r["trace"][:3]==fixed["trace"][:3] and r["K"]!=fixed["K"],"CLR")
                    counts["matched"] += 1
                require(r["trace"][:11]==row["arms"]["joint_"+arm.split("_")[1]][k]["trace"][:11],
                        "shared trajectory until motion")
            pick = row["starts"][arm]
            r = trials[pick]
            moves = motion(t,r,ref)
            after = moves[-1]["after"]
            end = _rmsd(np.asarray([v["bb"] for v in trials]),ref)
            record(dict(distance=after-end[pick]))
            arms[arm] = dict(start=pick,scores=scores(t,r),after=after,delta=after-before,
                travel=ca_rmsd(r["bb"],np.asarray(t["bb"])),all_delta=(end-before).tolist(),moves=moves)
        cases.append(dict(pid=meta["pid"],index=i,band=meta["band"],before=before,arms=arms))
        if (i+1)%36==0:
            print("checked",i+1,"cases",flush=True)
    require(max(errors.values())<1.e-6,"endpoint verification")
    save(folder/"graded.json.gz",pack(dict(cases=cases,pairs=groups)))
    summary = {pid:dict(balance=labels["provenance"][pid]["balance"],**summarize(pairs,cases))
               for pid,pairs in groups.items()}
    gates = {k:all(z["balance"]["ok"] and z["gates"][k] for z in summary.values())
             for k in ("recognition","macroscopic","living_edge")}
    save(folder/"results.json",encode(dict(targets=summary,gates=gates,counts=dict(counts),errors=dict(errors))))

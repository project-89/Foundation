"""Post-seal grading of the fixed archive. No selector imports these results."""
from collections import defaultdict
import gzip
import json
from statistics import mean

import numpy as np

from centered_contact import ROOT, ref, require
from check_elastic_results import OLD
from check_exchange_sites import reconstruct
from contact_panel import digest, jobs
from exchange_model import ARMS, STAGES, KAPPA
from twist_grade import answer
from water_grade import NEAR, contrast, evaluate

ARCHIVE = ROOT/"docs/audits/peptide-water"


def parity(rows,probes):
    n = changed = 0
    gap = 0.
    for states,name,sha,rigid_sha in [
            (rows,"candidates","dd11391a88c864609b1decbd48078459e8f301353ace5fa5fb957fd7969c3042",
             "fe6f1b92a5f671a7a3f895a2a7eff54c884c392a741f7c6b6efb7c8829a98aae"),
            (probes,"probes","5a88ce446019c0ef7a21c40d1b42a73debce79f85f25528fd4285884d52b5fcd",
             "9d6bd9a31aa708a334f2081b828f5a21747dc90886aacad500614b6293ecd1ed")]:
        filename = name+".json.gz"
        rigid = (ARCHIVE.parent/"coupled-twist"/filename).read_bytes()
        require(digest(rigid)==rigid_sha,"historical rigid control")
        for s,r in zip(states,json.loads(gzip.decompress(rigid))["rows"],strict=True):
            require(s["torsion_sha256"]==r["torsion_sha256"],"input order")
            s["arms"]["rigid"] = r["arms"]["rigid"]
        blob = (ARCHIVE/filename).read_bytes()
        require(digest(blob)==sha,"historical combined control")
        for s,r in zip(states,json.loads(gzip.decompress(blob))["rows"],strict=True):
            require(s["torsion_sha256"]==r["torsion_sha256"],"prior order")
            for t,u in zip(s["arms"]["prior"],r["arms"]["C1_living"],strict=True):
                n += 1
                changed += any(t[k]!=u[k] for k in
                               ("start","bb","phase","trace","amides","delta","twists"))
                gap = max(gap,*(abs(t[k]-u[k]) for k in STAGES))
            for arm in ("held","frozen"):
                for x,y in zip(s["arms"]["living"],s["arms"][arm],strict=True):
                    require(x["trace"][:3]==y["trace"][:3],"paired first proposal")
    require(changed==0 and gap<1.e-7,"prior replication")
    return dict(trials=n,changed=changed,score_gap=gap)


def audit(states):
    result = {}
    for arm,(_,channel,mode) in ARMS.items():
        runs = [t for s in states for t in s["arms"][arm]]
        tr = np.array([t["trace"][1:] for t in runs]).reshape(len(runs),32,7)
        steps = np.column_stack([[t["trace"][0] for t in runs],tr[:,:,:3].reshape(len(runs),-1)])
        motion = tr[:,:,1] < tr[:,:,0]-1.e-11
        strength = tr[:,:,2] < tr[:,:,1]-1.e-9
        info = dict(trials=len(runs), accepted=int(motion.sum()),
                    last_moving=int((motion[:,-1] | (tr[:,-1,3]>0)).sum()),
                    max_increase=float(np.diff(steps).max()), mean_calls=float(tr[:,:,4].mean()),
                    changed_strength_energy=int(strength.sum()),
                    trials_with_drop=int(strength.any(axis=1).sum()),
                    max_step=float(tr[:,:,5].max()), max_step_rms=float(tr[:,:,6].max()))
        # Reconstruct every peptide angle from the exported backbone coordinates.
        b = np.concatenate([np.asarray(t["bb"])[:-1,2] for t in runs])
        a = np.concatenate([np.asarray(t["bb"])[:-1,1] for t in runs])-b
        axis = np.concatenate([np.asarray(t["bb"])[1:,0] for t in runs])-b
        z = np.concatenate([np.asarray(t["bb"])[1:,1] for t in runs])-b-axis
        axis /= np.linalg.norm(axis,axis=1,keepdims=True)
        a -= axis*(a*axis).sum(axis=1,keepdims=True)
        actual = np.arctan2((np.cross(axis,a)*z).sum(axis=1),(a*z).sum(axis=1))
        angles = np.concatenate([t["amides"][1:] for t in runs])
        info["dihedral_error"] = float(np.max(abs(np.exp(1j*angles)-np.exp(1j*actual))))
        peak = rms = discrepancy = 0.
        for s in states:
            for t in s["arms"][arm]:
                u = np.array(t["bb"])[:,1]-np.array(s["initial_bb"])[:,1]
                norms = np.linalg.norm(u-u.mean(axis=0),axis=1)
                peak = max(peak,float(norms.max()))
                rms = max(rms,float(np.sqrt(np.mean(norms**2))))
                omega = np.array(t["amides"])[1:]
                discrepancy = max(discrepancy,abs(float(KAPPA*(1+np.cos(omega)).sum())-t["omega"]))
        info.update(peak=peak,rms=rms,cost_error=discrepancy)
        require(info["dihedral_error"]<1e-8 and discrepancy<1e-7,"peptide geometry")
        require(peak<=4.+1e-9 and rms<=2.+1e-9 and info["max_increase"]<=1e-7,"guard")
        require(info["trials_with_drop"]==(len(runs) if mode==2 else 0),"contact activity")
        info.update(strengthened=int(sum(t["updates"]["strengthened"] for t in runs)),
                    released=int(sum(t["updates"]["released"] for t in runs)),
                    trials_growing=sum(t["updates"]["strengthened"]>0 for t in runs),
                    peak_credit=max(t["updates"]["peak_credit"] for t in runs),
                    max_rise=max(t["updates"]["max_increase"] for t in runs),
                    max_fall=min(t["updates"]["min_increase"] for t in runs),
                    channel_drop=sum(t["updates"]["drop"] for t in runs),
                    mean_lag=mean(t["lag"] for t in runs))
        require((channel==2)==(info["channel_drop"]>0),"exchange activity")
        result[arm] = info
    return result


def inspect_sites(states,cases):
    error = base = 0.
    groups = endpoints = 0
    for s,case in zip(states,cases,strict=True):
        aa = np.array(case["sequence"],np.int32)
        for arm in ARMS:
            t = min(s["arms"][arm],key=lambda t:t["eq"])
            actual = np.array(t["sites"])[:,2:4]
            expected = reconstruct(aa,t,arm!="backbone")
            require(actual.shape==expected.shape and np.isfinite(expected).all(),"independent sites")
            error = max(error,float(np.max(abs(expected-actual))))
            endpoints += 1
            groups += len(expected)
            if arm=="prior":
                b,i = reconstruct(aa,t,False).T
                base = max(base,abs(float(1.60*np.sum(b*(1.-i)))-t["terms"]["polar"]))
    require(error<1.e-7 and base<1.e-7,"independent hydration")
    return dict(endpoints=endpoints,groups=groups,max_error=error,prior_error=base)


def attach(row,t,stage,arm):
    a = np.array(t["sites"])
    b,i = a[:,2:4].T
    sc = a[:,1]>=5
    deficit = np.maximum(0.,b-i)
    for key in ("paired","donor_unpaired","acceptor_unpaired"):
        row.pop(key)
    row["old_backbone_polar"] = t["terms"]["old_backbone_polar"]
    if stage=="shadow":
        row["polar"] = float(1.60*deficit.sum())
    row.update(burial_sum=float(b.sum()),credit_sum=float(np.minimum(b,i).sum()),
               internal_sum=float(i.sum()),covered=int(((b>0)&(i>=b)).sum()),
               incomplete=int(((i>0)&(i<b)).sum()),unpaired=int(((b>0)&(i==0)).sum()),
               deficit_cost=float(1.60*deficit.sum()),side_cost=float(1.60*deficit[sc].sum()),
               product_cost=float(1.60*(b*(1.-i)).sum()),lag=t["lag"],
               event_counts=t["updates"],accounting_scope="backbone" if arm=="backbone" else "all")


def panel(group,probe,target,sel,arm,stage):
    result = evaluate(group,probe,target,sel,arm,stage)
    for (_,s),k,r in zip(group,sel["starts"],result["endpoints"],strict=True):
        attach(r,s["arms"][arm][k],stage,arm)
    attach(result["probe"],min(probe["arms"][arm],key=lambda r:r[stage]),stage,arm)
    return result


def motion(group):
    # Pair each starting phase before selecting starts, measuring Cα shifts
    # after translation removal and phase differences under each intervention.
    result = {}
    for alt in ("prior","exact","frozen","local","held"):
        shifts,starts,turns = [],0,0
        for _,state in group:
            left,right = state["arms"]["living"],state["arms"][alt]
            starts += min(left,key=lambda t:t["eq"])["start"]!=min(right,key=lambda t:t["eq"])["start"]
            for t,r in zip(left,right,strict=True):
                require(t["start"]==r["start"],"paired start")
                shift = np.array(t["bb"])[:,1]-np.array(r["bb"])[:,1]
                shifts.append(float(np.sqrt(np.mean(np.sum((shift-shift.mean(axis=0))**2,axis=1)))))
                turns += t["phase"]!=r["phase"]
        result[alt] = dict(trials=len(shifts),mean_centered=mean(shifts),peak_centered=max(shifts),
                           different_phases=turns,changed_starts=starts)
    result["updates"] = {k:sum(t["updates"][k] for _,s in group for t in s["arms"]["living"])
                         for k in ("strengthened","released","drop")}
    return result


def decisions(table):
    live = table["living"]["blind"]
    first = {k:all(z["rank"]==1 for z in v["blind"].values()) for k,v in table.items()}
    def compare(arm,control):
        subject = table[arm]["blind"]
        d = contrast(subject,table[control]["blind"])
        gain = ("total_gain","rank_gain","choice_gain","within_gain","across_gain")
        wins = {p:all(r[k]>0 for k in gain) for p,r in d.items()}
        return dict(targets=d,improved=wins,all_improve=all(wins.values()))
    changes = {"living_vs_"+k:compare("living",k) for k in ARMS if k!="living"}
    for x,y in (("backbone","prior"),("product","prior"),("exact","product"),
                ("exact","backbone"),("held","exact"),("held","frozen")):
        changes[x+"_vs_"+y] = compare(x,y)
    preservation = {}
    for p,r in live.items():
        rows = r["endpoints"]
        def preserved(t):
            return t["rmsd"]<=t["before"]+.5 and t["far_o"]<=t["before_o"]+1.
        k = NEAR[p]
        t = rows[k]
        old = table["prior"]["blind"][p]["endpoints"][k]
        preservation[p] = dict(all_shapes=all(preserved(t) for t in rows),
                               nearest=preserved(rows[r["closest_index"]]),
                               strained=preserved(t),peak=t["omega_max"]<=30.,
                               clash_change=t["clash"]-old["clash"],rama_change=t["rama"]-old["rama"])
    primary = changes["living_vs_prior"]["improved"]
    choice = bool(live["1vii"]["exact"]) and primary["1crn"] and primary["1pgb"]
    return dict(comparisons=changes,first=first,shape=preservation,selection=choice,
                joint=choice and first["living"] and all(
                    x["all_shapes"] and x["peak"] for x in preservation.values()),
                separation=first["living"] and all(changes["living_vs_"+a]["all_improve"]
                                                 for a in ("frozen","local")),
                feedback=changes["living_vs_held"]["all_improve"])


def grade(rows,probes,choices,cases):
    from living_side_rotor import ANSWER_HASH
    blob = (OLD/"axis.json").read_bytes()
    require(digest(blob)==ANSWER_HASH,"prior pocket support")
    sites = defaultdict(list)
    for a in json.loads(blob)["rows"]:
        sites[a["pid"]].append(a)
    targets = {p:answer(p,sites[p]) for p in ref.PRIMARY_PDBS}
    require(sum(len(a[1]) for a in targets.values())==96,"pocket count")
    out = dict(parity=parity(rows,probes),audit=audit(rows+probes),
               sites=inspect_sites(rows+probes,cases),
               pocket_counts={p:len(t[1]) for p,t in targets.items()})
    groups = defaultdict(list)
    for (bank,p,g,_),r in zip(jobs(),rows,strict=True):
        groups[bank,p].append((g,r))
    refs = dict(zip(ref.PRIMARY_PDBS,probes,strict=True))
    for stage in (*STAGES,"shadow"):
        table = out[stage] = {}
        for a in choices[stage]:
            part = table[a] = {"blind":{},"kink":{}}
            for (bank,p),group in groups.items():
                part[bank][p] = panel(group,refs[p],targets[p],choices[stage][a][bank][p],a,stage)
    out["motion"] = {b:{p:motion(g) for (bank,p),g in groups.items() if b==bank}
                     for b in ("blind","kink")}
    out["gates"] = decisions(out["eq"])
    return out

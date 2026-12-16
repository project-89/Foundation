"""Grade only after the candidate choices and the separate probes are sealed."""
from collections import defaultdict
import gzip
from itertools import combinations
import json
from statistics import mean, median, pstdev

import numpy as np

from centered_contact import ROOT, ref, require
from check_elastic_results import OLD, measured, oxygens, pocket_pairs
from contact_panel import digest, jobs
from twist_model import ARMS, LEGACY, STAGES


def parity(rows, probes):
    f = ROOT/"docs/audits/elastic-backbone/predictions.json.gz"
    blob = f.read_bytes()
    require(digest(blob)=="e17b5ce786a1523825f5dd2bf69d074b83084fed03473cd9eb2cfd4d1bb26c19",
            "prior controls")
    old = json.loads(gzip.decompress(blob))
    prior = old["candidates"]+[old["references"][p] for p in ref.PRIMARY_PDBS]
    n = changed = 0
    gap = 0.
    for a,b in zip(rows+probes,prior,strict=True):
        require(a["torsion_sha256"]==b["torsion_sha256"], "prior order")
        for arm,source in LEGACY.items():
            for u,v in zip(a["arms"][arm],b["arms"][source],strict=True):
                require(u["start"]==v["start"], "prior start")
                n += 1
                changed += u["phase"]!=v["phase"] or u["bb"]!=v["bb"]
                gap = max(gap,*(abs(u[q]-v[q]) for q in STAGES))
    return dict(n=n, changed=changed, max_score_error=gap, passed=changed==0 and gap<1e-7)


def audit(states):
    result = {}
    for arm in ARMS:
        runs = [t for s in states for t in s["arms"][arm]]
        width = 5 if arm in LEGACY else 7
        tr = np.array([t["trace"][1:] for t in runs]).reshape(len(runs),32,width)
        prev = np.array([t["trace"][0] for t in runs])
        steps = np.column_stack([prev,tr[:,:,:3].reshape(len(runs),-1)])
        motion = tr[:,:,1] < tr[:,:,0]-1.e-11
        info = dict(trials=len(runs), accepted=int(motion.sum()),
                    last_moving=int((motion[:,-1] | (tr[:,-1,3]>0)).sum()),
                    max_increase=float(np.diff(steps).max()),
                    mean_calls=float(tr[:,:,4].mean()),
                    changed_strength_energy=int((tr[:,:,2] < tr[:,:,1]-1.e-9).sum()))
        if arm not in LEGACY:
            info.update(max_step=float(tr[:,:,5].max()),max_step_rms=float(tr[:,:,6].max()))
        result[arm] = info
    return result


def distance(a,b):
    return ref.kabsch_align(a[:,1],b[:,1])[1]


def rms(v):
    return float(np.sqrt(np.mean(np.sum(v*v,axis=1))))


def answer(p, sites):
    ids,bb = measured(p)
    pairs = pocket_pairs(ids,bb,sites)
    require(len(pairs)>0,"no distant O pairs")
    return bb,pairs,oxygens(bb,pairs)


def endpoint(state, t, target, start):
    # The rigid backbone is identical for every start.
    bb, pairs, native_o = target
    x = np.array(t["bb"])
    initial = np.array(state["arms"]["rigid"][0]["bb"])
    original = state["arms"]["rigid"][start]
    o, initial_o = oxygens(x,pairs),oxygens(initial,pairs)
    shift = x[:,1]-initial[:,1]
    z = shift-shift.mean(axis=0)
    change = np.rad2deg(np.array(t["twists"])-original["twists"])
    return dict(start=t["start"],rmsd=distance(x,bb),before=distance(initial,bb),
                self_rms=distance(initial,x),centered_rms=rms(z),
                centered_max=float(np.linalg.norm(z,axis=1).max()),
                far_o=rms(o-native_o),before_o=rms(initial_o-native_o),self_o=rms(o-initial_o),
                rama=t["rama"],omega=state["omega"],initial_rama=state["initial_rama"],
                initial_clash=t["initial_clash"],rigid_same_start_clash=original["terms"]["clash"],
                clash=t["terms"]["clash"],spring=t["terms"]["spring"],
                twist_rms=float(np.sqrt(np.mean(np.r_[change[0,1:],change[1,:-1]]**2))))


def ordering(scores,errors,indices):
    wins = 0.
    n = 0
    for i,j in indices:
        if errors[i]==errors[j]:
            continue
        n += 1
        wins += .5 if scores[i]==scores[j] else float(
            (scores[i]-scores[j])*(errors[i]-errors[j])>0)
    return dict(n=n,credit=wins,rate=wins/n if n else None)


def panel(group, refstate, target, sel, arm, stage):
    rows, names = [], []
    scores, order = sel["scores"],sel["order"]
    for (g,s),k,value in zip(group,sel["starts"],scores,strict=True):
        t = s["arms"][arm][k]
        require(t[stage]==value,"sealed start")
        names.append(g)
        rows.append(endpoint(s,t,target,k))
    winner = order[0]
    errors = [r["rmsd"] for r in rows]
    before = [r["before"] for r in rows]
    pairs = list(combinations(range(len(rows)),2))
    same = [(i,j) for i,j in pairs if names[i]==names[j]]
    cross = [(i,j) for i,j in pairs if names[i]!=names[j]]
    within = ordering(scores,errors,same)
    across = ordering(scores,errors,cross)
    by_generator = {}
    for g,i in sel["group_picks"].items():
        ids = [j for j,h in enumerate(names) if g==h]
        best = min(ids,key=errors.__getitem__)
        by_generator[g] = dict(index=i, rmsd=errors[i], before=before[i], closest=errors[best],
                               agreement=ordering(scores,errors,combinations(ids,2))["rate"],
                               median_rmsd=median(errors[j] for j in ids),
                               median_rama=median(rows[j]["rama"] for j in ids),
                               median_omega=median(rows[j]["omega"] for j in ids),
                               median_clash=median(rows[j]["clash"] for j in ids))
    probe = refstate["arms"][arm]
    k = min(range(len(probe)),key=lambda i:probe[i][stage])
    value = probe[k][stage]
    closest = min(range(len(rows)),key=errors.__getitem__)
    start_near = min(range(len(rows)),key=before.__getitem__)
    return dict(rank=1+sum(s<=value for s in scores),z=(value-mean(scores))/pstdev(scores),
                score_margin=scores[winner]-value,probe=endpoint(refstate,probe[k],target,k),
                index=winner,generator=names[winner],rmsd=errors[winner],closest=errors[closest],
                exact=int(errors[winner]==errors[closest]),closest_index=closest,
                closest_score_rank=order.index(closest)+1,initial_nearest=start_near,
                selected_initial_rank=1+sum(v<before[winner] for v in before),
                selected_final_rank=1+sum(v<errors[winner] for v in errors),
                selected_initial_error=before[winner],regret=errors[winner]-errors[closest],
                agreement=ordering(scores,errors,pairs)["rate"],within=within["rate"],
                across=across["rate"],within_counts=within,across_counts=across,
                within_initial=ordering(scores,before,same)["rate"],
                across_initial=ordering(scores,before,cross)["rate"],
                generators=by_generator,generator_wins=sum(
                    int(w["rmsd"]==w["closest"]) for w in by_generator.values()),
                endpoints=rows)


def contrast(result, bank, base):
    # Separate a different choice from motion of the same candidate.
    out = {}
    for p,z in result["living"][bank].items():
        b = result[base][bank][p]
        i,j = z["index"],b["index"]
        initial_gain = b["selected_initial_error"]-z["selected_initial_error"]
        held = z["endpoints"][j]["rmsd"]
        within = [b["generators"][g]["before"]-w["before"] for g,w in z["generators"].items()]
        out[p] = dict(switched=i!=j, initial_gain=initial_gain, choice_gain=held-z["rmsd"],
                      motion_gain=b["rmsd"]-held, total_gain=b["rmsd"]-z["rmsd"],
                      within_pick_wins=sum(v>0 for v in within),
                      within_pick_losses=sum(v<0 for v in within))
    return out


def decisions(result, previous_near):
    table = result["eq"]
    live = table["living"]["blind"]
    def test_at(p,i):
        t = live[p]["endpoints"][i]
        return dict(rama=t["rama"]<t["initial_rama"], clash=t["clash"]<t["initial_clash"],
                    ca=t["rmsd"]<=t["before"]+.5, pocket=t["far_o"]<=t["before_o"]+1.)
    rescue = {}
    for which,ids in (("initial",{p:z["initial_nearest"] for p,z in live.items()}),
                      ("prior",previous_near)):
        checks = {p:test_at(p,i) for p,i in ids.items()}
        rescue[which] = dict(checks=checks, passed=all(all(v.values()) for v in checks.values()))
    comparisons = {}
    for b in ARMS:
        if b=="living":
            continue
        control = table[b]["blind"]
        def beats(field):
            return all(z[field]>control[p][field] for p,z in live.items())
        change = result["changes"]["eq"]["blind"][b]
        comparisons[b] = dict(selected=all(r["total_gain"]>0 for r in change.values()),
                              choice=all(r["choice_gain"]>0 for r in change.values()),
                              within=beats("within"),across=beats("across"),
                              margin=all(z["z"]<control[p]["z"] for p,z in live.items()))
    frozen = all(all(comparisons[a][k] for k in ("selected","within","across"))
                 for a in ("frozen","local_frozen"))
    first = {stage:all(z["rank"]==1 for z in result[stage]["living"]["blind"].values())
             for stage in STAGES}
    return dict(rescue=rescue, comparisons=comparisons, first=first,
                living_separation=frozen and first["eq"])


def grade(rows,probes,choices):
    answer_file = (OLD/"axis.json").read_bytes()
    from living_side_rotor import ANSWER_HASH
    require(digest(answer_file)==ANSWER_HASH,"prior pocket support")
    sites = defaultdict(list)
    for a in json.loads(answer_file)["rows"]:
        sites[a["pid"]].append(a)
    targets = {p:answer(p,sites[p]) for p in ref.PRIMARY_PDBS}
    require(sum(len(a[1]) for a in targets.values())==96, "pocket pair count")
    groups = defaultdict(list)
    for (bank,p,g,_),r in zip(jobs(),rows,strict=True):
        groups[bank,p].append((g,r))
    refs = dict(zip(ref.PRIMARY_PDBS,probes,strict=True))
    out = dict(parity=parity(rows,probes),audit=audit(rows+probes),changes={},
               pocket_counts={p:len(t[1]) for p,t in targets.items()})
    for stage in STAGES:
        table = out[stage] = {}
        for a in ARMS:
            part = table[a] = {"blind":{},"kink":{}}
            for (bank,p),group in groups.items():
                part[bank][p] = panel(group,refs[p],targets[p],choices[stage][a][bank][p],a,stage)
        out["changes"][stage] = {b:{a:contrast(table,b,a) for a in ARMS if a!="living"}
                                 for b in ("blind","kink")}
    ids = {p:t["closest_index"] for p,t in out["matched"]["bend"]["blind"].items()}
    require(ids=={"1vii":19,"1crn":20,"1pgb":20},"prior closest identities")
    out["prior_near"] = ids
    out["gates"] = decisions(out,ids)
    return out

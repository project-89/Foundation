"""Post-seal peptide geometry, historical controls and fixed-pool decisions."""
from collections import defaultdict
import gzip
import json
import numpy as np

from centered_contact import ROOT, ref, require
from check_elastic_results import OLD
from contact_panel import digest, jobs
from twist_grade import panel, answer
from water_model import ARMS, STAGES, trans, KAPPA

PRIOR = ROOT/"docs/audits/coupled-twist"
NEAR = {"1vii":19,"1crn":20,"1pgb":20}
PICKS = {"1vii":13,"1crn":11,"1pgb":15}


def parity(rows,probes):
    n = changed = 0
    gap = 0.
    for states,filename,sha in [
        (rows,"candidates","fe6f1b92a5f671a7a3f895a2a7eff54c884c392a741f7c6b6efb7c8829a98aae"),
        (probes,"probes","9d6bd9a31aa708a334f2081b828f5a21747dc90886aacad500614b6293ecd1ed")]:
        blob = (PRIOR/(filename+".json.gz")).read_bytes()
        require(digest(blob)==sha,"prior rows")
        for s,old in zip(states,json.loads(gzip.decompress(blob))["rows"],strict=True):
            require(s["torsion_sha256"]==old["torsion_sha256"],"archive order")
            # Reuse the historical rigid run for the unchanged panel grader only.
            s["arms"]["rigid"] = old["arms"]["rigid"]
            require(np.max(abs(np.array(s["initial_bb"])-old["arms"]["rigid"][0]["bb"]))<1e-8,"initial backbone")
            for m,source in (("living","living"),("frozen","frozen"),("local","local_frozen")):
                for t,r in zip(s["arms"]["A0_"+m],old["arms"][source],strict=True):
                    n += 1
                    changed += any(t[k]!=r[k] for k in ("start","phase","bb","trace","twists","delta"))
                    gap = max(gap,abs(t["eq"]-r["eq"]),abs(t["matched"]-r["matched"]))
    require(changed==0 and gap<1e-7,"archived controls")
    return dict(trials=n, changed=changed, max_score_error=gap)


def audit(states):
    result = {}
    for arm,(_,mobile,mode) in ARMS.items():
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
        result[arm] = info
    return result


def details(row,t):
    phi = np.rad2deg(trans(np.asarray(t["amides"])))
    row.update(omega_rms=float(np.sqrt(np.mean(phi**2))),omega_max=float(max(abs(phi))),
               over30=int(sum(abs(phi)>30)),over90=int(sum(abs(phi)>90)),
               harmonic_cost=t["harmonic_cost"])
    for name in ("hydrophobic","excess","polar","paired","donor_unpaired","acceptor_unpaired"):
        row[name] = t["terms"][name]


def evaluate(group,probe,target,sel,arm,stage):
    def at(s,i):
        return dict(s,omega=s["arms"][arm][i]["omega"])
    rows = [(g,at(s,i)) for (g,s),i in zip(group,sel["starts"],strict=True)]
    j = min(range(len(probe["arms"][arm])),key=lambda i:probe["arms"][arm][i][stage])
    data = panel(rows,at(probe,j),target,sel,arm,stage)
    details(data["probe"],probe["arms"][arm][j])
    for (_,s),i,r in zip(rows,sel["starts"],data["endpoints"],strict=True):
        details(r,s["arms"][arm][i])
    return data


def diagnosis_check(table,choices):
    blob = (PRIOR.parent/"peptide-water/diagnosis.json").read_bytes()
    require(digest(blob)=="4ca76f492185a5a34c1e03fdd4f9a9791fc06bcb3fffd347645af6c5342150a9",
            "historical decomposition")
    gap = 0.
    for p,d in json.loads(blob)["targets"].items():
        r = table[p]
        require(r["index"]==PICKS[p] and r["closest_index"]==d["closest"],"prior identities")
        for q,t in zip(d["rows"],r["endpoints"],strict=True):
            require(t["start"]==q["start"],"diagnostic start")
            gap = max(gap,abs(t["excess"]-q["saturation_loss"]),abs(t["polar"]-q["polar_cost"]),
                      abs(choices[p]["scores"][q["index"]]-q["eq"]))
    require(gap<1.e-7,"diagnostic agreement")
    return gap


def contrast(a,b):
    out = {}
    for p,r in a.items():
        base = b[p]
        i,j = r["index"],base["index"]
        held = r["endpoints"][j]["rmsd"]
        within = [base["generators"][g]["before"]-v["before"] for g,v in r["generators"].items()]
        out[p] = dict(switched=i!=j, initial_gain=base["selected_initial_error"]-r["selected_initial_error"],
                      choice_gain=held-r["rmsd"], motion_gain=base["rmsd"]-held,
                      total_gain=base["rmsd"]-r["rmsd"],
                      rank_gain=base["selected_final_rank"]-r["selected_final_rank"],
                      within_gain=r["within"]-base["within"],across_gain=r["across"]-base["across"],
                      within_pick_wins=sum(v>0 for v in within),within_pick_losses=sum(v<0 for v in within))
    return out


def decisions(table,choices):
    def compare(x,y):
        delta = contrast(table[x]["blind"],table[y]["blind"])
        fields = ("choice_gain","total_gain","rank_gain","within_gain","across_gain")
        wins = {k:all(r[k]>0 for r in delta.values()) for k in fields}
        return dict(targets=delta,wins=wins,passed=all(wins.values()))
    gaps,mechanics,first = {},{},{}
    for arm in ARMS:
        data = table[arm]["blind"]
        first[arm] = all(r["rank"]==1 for r in data.values())
        gaps[arm] = {}
        for p,i in NEAR.items():
            row = data[p]
            near,refpick = row["endpoints"][i],row["endpoints"][PICKS[p]]
            costs = {k:near[k]-refpick[k] for k in ("omega","rama","spring","clash")}
            s = choices[arm]["blind"][p]["scores"]
            gaps[arm][p] = dict(terms=costs,net=s[i]-s[PICKS[p]],rank=1+sum(v<s[i] for v in s),
                                pair15=s[15]-s[13] if p=="1vii" else None)
    for p,i in NEAR.items():
        a = table["A1_living"]["blind"][p]["endpoints"][i]
        b = table["A0_living"]["blind"][p]["endpoints"][i]
        c = gaps["A1_living"][p]["terms"]
        mechanics[p] = dict(angles=a["omega_rms"]<b["omega_rms"] and a["omega_max"]<b["omega_max"]
                                   and a["over30"]<=b["over30"],
                            reduced=c["omega"]<gaps["A0_living"][p]["terms"]["omega"],
                            displaced=c["omega"]<=0 or c["omega"]<max(c[k] for k in ("rama","spring","clash")),
                            eliminated=c["omega"]<=0,
                            shape=a["rmsd"]<=a["before"]+.5 and a["far_o"]<=a["before_o"]+1.)
    pairs = [("A1_living","A0_living"),("C1_living","C0_living"),("C1_living","A0_living")]
    for w in ("0","1"):
        for m in ("living","frozen","local"):
            for x,y in (("B","A"),("P","A"),("C","A"),("C","B"),("C","P")):
                pairs.append((x+w+"_"+m,y+w+"_"+m))
        for a in "ABPC":
            for m in ("frozen","local"):
                pairs.append((a+w+"_living",a+w+"_"+m))
    results = {x+"_vs_"+y:compare(x,y) for x,y in pairs}
    return dict(gaps=gaps,mechanics=mechanics,first=first,comparisons=results,
                combined=first["C1_living"] and results["C1_living_vs_A1_living"]["passed"],
                living=first["C1_living"] and all(results["C1_living_vs_C1_"+m]["passed"]
                                                   for m in ("frozen","local")))


def grade(rows,probes,choices):
    from living_side_rotor import ANSWER_HASH
    blob = (OLD/"axis.json").read_bytes()
    require(digest(blob)==ANSWER_HASH,"prior pocket support")
    sites = defaultdict(list)
    for a in json.loads(blob)["rows"]:
        sites[a["pid"]].append(a)
    targets = {p:answer(p,sites[p]) for p in ref.PRIMARY_PDBS}
    require(sum(len(a[1]) for a in targets.values())==96,"pocket count")
    out = dict(parity=parity(rows,probes),audit=audit(rows+probes),
               pocket_counts={p:len(t[1]) for p,t in targets.items()})
    groups = defaultdict(list)
    for (bank,p,g,_),r in zip(jobs(),rows,strict=True):
        groups[bank,p].append((g,r))
    refs = dict(zip(ref.PRIMARY_PDBS,probes,strict=True))
    for stage in STAGES:
        table = out[stage] = {}
        for a in ARMS:
            part = table[a] = {"blind":{},"kink":{}}
            for (bank,p),group in groups.items():
                part[bank][p] = evaluate(group,refs[p],targets[p],choices[stage][a][bank][p],a,stage)
    out["parity"]["diagnosis_error"] = diagnosis_check(out["eq"]["A0_living"]["blind"],
                                                       choices["eq"]["A0_living"]["blind"])
    out["gates"] = decisions(out["eq"],choices["eq"])
    return out

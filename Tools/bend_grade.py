"""Post-sealing measurements only. Prediction code never imports this module."""
import gzip
from itertools import combinations
import json
from math import sqrt

import numpy as np

from bend_model import ARMS
from centered_contact import ref, require
from living_side_rotor import DOC as ROTOR
from pocket_backbone import ANGLE
from pocket_geometry import drift
from pocket_study import DOC as POCKET
from rotor_grade import angular_targets
from rotor_panel import PANEL, read_backbone


def pick(state, arm, stage):
    return min(state["arms"][arm], key=lambda t: t[stage])


def observed_deltas(bb):
    path = np.diff(bb[:, :3].reshape(-1,3), axis=0)
    path /= np.linalg.norm(path, axis=1)[:, None]
    a = np.arccos(-np.sum(path[:-1]*path[1:], axis=1))
    return np.rad2deg(a-np.resize(ANGLE, len(a)))


def angle_stats(pred, actual):
    err = pred-actual
    r = float(np.corrcoef(pred, actual)[0,1]) if np.ptp(pred) > 0 else None
    def rms(x):
        return float(np.sqrt(np.mean(x*x)))
    return dict(n=len(pred), r=r, rmse=rms(err), mae=float(np.mean(abs(err))),
                predicted_rms=rms(pred), observed_rms=rms(actual),
                hits_cap=int(np.sum(abs(pred) >= 8.-1e-8)))


def get_answers(pids):
    old = json.loads((ROTOR/"continuation"/"predictions.json").read_bytes())
    def chosen(arm):
        return np.array(arm["trials"][arm["selected"]]["phase"])
    answers = {}
    for p in pids:
        aa, _, bb, _ = read_backbone(p)
        observed = chosen(old["observed"][p]["living"])
        projected = chosen(old["projected"][p]["relax"]["living"])
        answers[p] = (aa, bb, observed_deltas(bb), observed, projected)
    return answers


def geometry(trials, answers):
    estimates, truths, groups, ids, per_target = [], [], [], [], {}
    restored = broken = total = before = near = far = near_n = far_n = 0
    for p, t in trials.items():
        aa, bb, target, old, projected = answers[p]
        new = np.array(t["bb"])
        delta = np.rad2deg(t["delta"])
        np.testing.assert_allclose(observed_deltas(new), delta, rtol=0., atol=1e-8)
        estimates.extend(delta)
        truths.extend(target)
        groups.extend(np.arange(len(delta)) % 3)
        ids.extend([p]*len(delta))
        err = drift(aa, bb, new, False)
        near += err["near"]["o_sq"]
        far += err["far"]["o_sq"]
        near_n += err["near"]["o_n"]
        far_n += err["far"]["o_n"]
        wrong = projected != old
        exact = np.array(t["phase"]) == old
        got, lost = int((exact & wrong).sum()), int((~exact & ~wrong).sum())
        restored += got
        broken += lost
        before += int(wrong.sum())
        total += len(wrong)
        per_target[p] = dict(**angle_stats(delta,target), restored=got, broken=lost,
                             ca=sqrt(err["ca_sq"]/len(aa)),
                             far_o=sqrt(err["far"]["o_sq"]/err["far"]["o_n"])
                             if err["far"]["o_n"] else None)
    require((before,total,far_n) == (50,71,96), "prior angular and oxygen support")
    x, y, family, pid = map(np.array, (estimates, truths, groups, ids))
    families = {}
    u,v = x.copy(), y.copy()
    for i, label in enumerate(("N_CA_C", "CA_C_N", "C_N_CA")):
        mask = family == i
        families[label] = angle_stats(x[mask], y[mask])
        for p in trials:
            sel = mask & (pid == p)
            u[sel] -= u[sel].mean()
            v[sel] -= v[sel].mean()
    return dict(**angle_stats(x,y), within_r=angle_stats(u,v)["r"], families=families,
                per_target=per_target, far_o=sqrt(far/far_n), near_o=sqrt(near/near_n),
                restored=restored, broken=broken, net=restored-broken)


def angular(rows, labels):
    power, loss = 0., 0.
    for p, t in rows:
        for a, (base, values, _) in zip(t["phase"], labels[p], strict=True):
            power += base
            loss += values[a]
    return float(1-loss/power)


def panel(rows, probe, stage, native):
    scores = np.array([t[stage] for t in rows])
    errors = [ref.kabsch_align(np.array(t["bb"])[:,1], native[:,1])[1] for t in rows]
    closest = int(np.argmin(scores))
    winner = rows[closest]
    concordant, pairs = 0., 0
    for i, j in combinations(range(len(rows)), 2):
        if errors[i] != errors[j]:
            pairs += 1
            concordant += .5 if scores[i] == scores[j] else int(
                (scores[i]-scores[j])*(errors[i]-errors[j]) > 0)
    return dict(rank=1+int((scores <= probe[stage]).sum()),
                z=float((probe[stage]-scores.mean())/scores.std()), index=closest,
                agreement=concordant/pairs, rmsd=errors[closest],
                median_clash=float(np.median([t["terms"]["clash"] for t in rows])),
                pick_clash=winner["terms"]["clash"], pick_spring=winner["terms"]["spring"])


def parity(raw):
    """The old rigid model must still match at its own 32-step readout."""
    with gzip.open(POCKET/"predictions.json.gz", "rt") as f:
        previous = json.load(f)
    pairs = [(s,previous["observed"][p]["LAO"]) for p,s in raw["references"].items()]
    pairs += [(s,t["variants"]["M"]) for s,t in
              zip(raw["candidates"],previous["candidates"],strict=True)]
    max_diff = 0.
    changes = 0
    for current, past in pairs:
        for name, old in (("rigid","living"), ("signed_rigid","signed"), ("steric","repulsion")):
            for a,b in zip(current["arms"][name],past[old],strict=True):
                require(a["start"] == b["start"], "start")
                changes += a["phase"] != b["cut"]["phase"]
                max_diff = max(max_diff, abs(a["matched"]-b["cut"]["score"]))
    return dict(count=len(pairs)*9, different_phases=changes, max_score_difference=max_diff,
                passed=changes == 0 and max_diff < 1e-7)


def verdict(eq, matched):
    a,b,c,d = [eq[k] for k in ("rigid","frozen","living","local_frozen")]
    def bends(t):
        return (t["rmse"] < a["rmse"] and t["r"] > 0 and t["within_r"] > 0)
    def preference(t):
        return (c["rmse"] < t["rmse"] and c["far_o"] < t["far_o"] and
                c["net"] > t["net"] and c["gains"]["rebuilt"] > t["gains"]["rebuilt"])
    def improvement(x,y,bank):
        return all(v["rank"] <= y["panels"][bank][p]["rank"] and
                   v["z"] < y["panels"][bank][p]["z"] for p,v in x["panels"][bank].items())
    results = dict(bend=bends(c), pocket=c["far_o"] < a["far_o"],
                   restoration=c["net"] > max(a["net"],0),
                   vs_frozen=preference(b), vs_local_frozen=preference(d))
    for kind in ("rigid", "elastic"):
        x,y = matched["free_"+kind], matched["signed_"+kind]
        results[kind] = dict(
            better_shape=all(x["gains"][p] > y["gains"][p] for p in ("rebuilt","blind","kink")),
            recognition=improvement(x,y,"blind"), kink_recognition=improvement(x,y,"kink"),
            first_everywhere=all(v["rank"] == 1 for v in x["panels"]["blind"].values()))
    return results


def grade(raw):
    targets = angular_targets()
    answers = get_answers(raw["references"])
    labels = json.loads(PANEL.read_bytes())["rows"]
    banks = {"blind": {}, "kink": {}}
    all_states = list(raw["references"].values()) + raw["candidates"]
    for s,label in zip(raw["candidates"],labels,strict=True):
        require(s["torsion_sha256"] == label["torsion_sha256"], "panel order")
        banks[label["kind"]].setdefault(label["target"],[]).append(s)
    result = dict(parity=parity(raw))
    for stage in ("eq","matched"):
        table = result[stage] = {}
        for arm in ARMS:
            refs = {p:pick(s,arm,stage) for p,s in raw["references"].items()}
            gains = {"rebuilt": angular(list(refs.items()),targets)}
            panels = {}
            for name, groups in banks.items():
                pool = []
                panels[name] = {}
                for p, rows in groups.items():
                    trials = [pick(r,arm,stage) for r in rows]
                    pool.extend((p,t) for t in trials)
                    panels[name][p] = panel(trials,refs[p],stage,answers[p][1])
                gains[name] = angular(pool,targets)
            table[arm] = dict(**geometry(refs, answers), gains=gains, panels=panels)
    result["gates"] = verdict(result["eq"],result["matched"])
    audit = {}
    for arm in ARMS:
        trials = [t for s in all_states for t in s["arms"][arm]]
        traces = np.array([t["trace"][1:] for t in trials]).reshape(len(trials),32,5)
        first = np.array([t["trace"][0] for t in trials])
        energies = np.column_stack((first,traces[:,:,:3].reshape(len(trials),-1)))
        audit[arm] = dict(count=len(trials), max_increase=float(np.diff(energies).max()),
                          accepted_bends=int((traces[:,:,1] < traces[:,:,0]-1e-11).sum()),
                          moving_last=int(((traces[:,-1,3] > 0) |
                                          (traces[:,-1,1] < traces[:,-1,0]-1e-11)).sum()),
                          mean_trials=float(traces[:,:,4].mean()))
    result["audit"] = audit
    return result

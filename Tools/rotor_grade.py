"""Post-prediction grading. No search code here can change saved orientations."""
from itertools import combinations
import json

import numpy as np
from scipy.special import spherical_jn

from centered_contact import BETA, HYDRO, fractions, ref, require
from rotor_panel import ARMS, PANEL, PIDS, PREVIOUS, frames, read_backbone, summarize_state
from side_rotor import LENGTH, STRAIGHT, local_axes

AXIS = PREVIOUS/"axis.json"
ANGULAR = ("sphere", "fixed", "uniform", "living", "permanent", "repulsion", "cone_oracle")
CONTROLS = ("sphere", "permanent")


def angular_targets():
    # Use the experimental tensor only after all predictions have been saved.
    archive = json.loads(AXIS.read_bytes())
    lookup = {(r["pid"], r["site"]): r for r in archive["rows"]}
    result = {}
    u = np.vstack((local_axes(), [1., 0., 0.]))
    basis = u[:, :, None]*u[:, None, :]-np.eye(3)/3
    for pid in PIDS:
        aa, labels, bb, _ = read_backbone(pid)
        frame = frames(bb)
        active = []
        for i, a in enumerate(aa):
            p = fractions("living")[a]
            if HYDRO[a] <= .35 or p >= 1.:
                continue
            label = lookup[pid, labels[i]]
            require(ref.AA_LIST[a] == label["aa"], "residue match")
            T = frame[i] @ np.array(label["tensor"]) @ frame[i].T
            qd = .3*(LENGTH[a]-BETA)/(1-p)
            coeff = -15*p*(1-p)*spherical_jn(2, qd)/(p*p+(1-p)**2+2*p*(1-p)*np.sinc(qd/np.pi))
            predicted = coeff*basis
            def loss(d):
                return (2/15*np.sum((T-d)**2, axis=(-2, -1)))
            energy = float(loss(np.zeros((3, 3))))
            choices = loss(predicted)
            require(abs(choices[STRAIGHT]-label["backbone"]["fixed"]) < 1e-11, "fixed-axis loss")
            active.append((energy, choices, float(loss(predicted[:STRAIGHT].mean(axis=0)))))
        result[pid] = active
    require(sum(map(len, result.values())) == len(lookup) == 71, "angular support")
    return result


def chosen(relax, mode):
    rec = relax[mode]
    trials = rec["trials"]
    k = min(range(len(trials)), key=lambda j: (trials[j]["trace"][-1], j))
    require(k == rec["selected"], "start selection mismatch")
    return trials[k]


def angular(relax, target):
    loss = dict.fromkeys(ANGULAR, 0.)
    phases = {m: chosen(relax, m)["phase"] for m in ("living", "repulsion", "permanent")}
    require(all(len(x) == len(target) for x in phases.values()), "phase count")
    for i, (power, options, avg) in enumerate(target):
        loss["sphere"] += power
        loss["fixed"] += float(options[STRAIGHT])
        loss["uniform"] += avg
        loss["cone_oracle"] += float(min(options[:STRAIGHT]))
        for m in phases:
            loss[m] += float(options[phases[m][i]])
    return loss


def gain(items):
    denom = sum(x["sphere"] for x in items)
    return {m: 1-sum(x[m] for x in items)/denom for m in ANGULAR}


def evaluate_panel(rows, reference, mode):
    scores = np.array([r["values"][mode]["energy"] for r in rows])
    native = reference[mode]["energy"]
    require(np.std(scores) > 0, "constant scores")
    selected = rows[int(np.argmin(scores))]
    right, pairs = 0., 0
    for i, j in combinations(range(len(rows)), 2):
        dr = rows[i]["rmsd"]-rows[j]["rmsd"]
        if dr:
            pairs += 1
            right += .5 if scores[i] == scores[j] else int((scores[i]-scores[j])*dr > 0)
    return dict(rank=1+int(np.sum(scores <= native)), count=len(scores)+1,
                z=float((native-np.mean(scores))/np.std(scores)), agreement=right/pairs,
                right=right, pairs=pairs, pick=selected["key"], rmsd=selected["rmsd"],
                gdt=selected["gdt"], selected=selected["values"][mode],
                median_steric=float(np.median([r["values"][mode]["steric"] for r in rows])))


def decisions(gains, packets):
    def beats(g, names):
        return all(g["living"] > g[n] for n in names)
    def recognition(kind):
        return all(t["living"]["rank"] == 1 and
                   all(t["living"]["z"] < t[a]["z"] for a in CONTROLS)
                   for t in packets[kind].values())
    blind = list(packets["blind"].values())
    return dict(
        angular=beats(gains["observed"], ("sphere", "fixed", "permanent")),
        neighbors=beats(gains["observed"], ("uniform", "repulsion")),
        transfer=all(beats(gains[k], ("sphere", "fixed", "permanent", "uniform", "repulsion"))
                     for k in ("blind", "kink")),
        recognition=recognition("blind"), kink_recognition=recognition("kink"),
        ranking=all(t["living"]["agreement"] > t[a]["agreement"]
                    for t in blind for a in CONTROLS),
        crowding=all(t["living"]["median_steric"] <= t[a]["median_steric"]+1e-9
                     for t in blind for a in CONTROLS),
        selection=all(t["living"]["rmsd"] < t[a]["rmsd"] and
                      all(t["living"]["selected"][k] <= t[a]["selected"][k]+1e-9
                          for k in ("steric", "strain", "amide"))
                      for t in blind for a in CONTROLS),
        kink=all(t["living"]["rmsd"] < t["initial"]-.5 and
                 all(t["living"]["rmsd"] < t[a]["rmsd"] for a in CONTROLS)
                 for t in packets["kink"].values()))


def grade(data):
    targets = angular_targets()
    old = json.loads(PANEL.read_bytes())["rows"]
    refs = {p: summarize_state(data["projected"][p]) for p in PIDS}
    measured = {p: angular(data["observed"][p], targets[p]) for p in PIDS}
    projected = {p: angular(data["projected"][p]["relax"], targets[p]) for p in PIDS}
    groups = {"blind": {}, "kink": {}}
    for r, known in zip(data["candidates"], old, strict=True):
        require(r["torsion_sha256"] == known["torsion_sha256"], "endpoint match")
        values = summarize_state(r)
        for m, prev in (("sphere", "bead"), ("fixed", "split")):
            require(abs(values[m]["energy"]-known["scores"][prev]) < 1e-8, "score parity")
        pid = known["target"]
        entry = dict(key=[known["generator"], known["seed"]], rmsd=known["rmsd_ang"],
                     gdt=known["gdt_ts"], initial=known["initial"], values=values,
                     angular=angular(r["relax"], targets[pid]))
        groups[known["kind"]].setdefault(pid, []).append(entry)
    gains = dict(observed=gain(list(measured.values())), projected=gain(list(projected.values())))
    packets = {}
    for kind, panels in groups.items():
        gains[kind] = gain([r["angular"] for rows in panels.values() for r in rows])
        packets[kind] = {}
        for p, rows in panels.items():
            t = {m: evaluate_panel(rows, refs[p], m) for m in ARMS}
            t.update(initial=rows[0]["initial"], oracle=min(r["rmsd"] for r in rows),
                     gain=gain([r["angular"] for r in rows]))
            packets[kind][p] = t
    require(abs(gains["observed"]["fixed"]+.18790202100291187) < 1e-10, "fixed-axis parity")
    runs = [chosen(x["relax"], "living") for x in data["candidates"]]
    motion = dict(moving_on_last=sum(r["moves"][-1] > 0 for r in runs),
                  max_drift=max(r["max_drift"] for r in runs),
                  median_drift=float(np.median([r["max_drift"] for r in runs])))
    return dict(gains=gains, measured=measured, projected=projected, reference_scores=refs,
                motion=motion, panels=packets, gates=decisions(gains, packets))

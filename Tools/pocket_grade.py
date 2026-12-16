"""Open labels only after prediction has been sealed. All comparisons are paired."""
from itertools import combinations
import json
from math import factorial, sqrt

import numpy as np

from centered_contact import require
from living_side_rotor import DOC as PRIOR
from pocket_predict import ARMS
from rotor_grade import AXIS, angular_targets
from rotor_panel import PANEL, frames, read_backbone
from side_rotor import local_axes


def best(state, arm, stage):
    return min((t[stage] for t in state[arm]), key=lambda t: t["clash"]+t["interaction"])


def curves():
    # For the tetrahedral alternative, transport its ray into the ordinary
    # local LP099 frame before applying the same measured tensor loss.
    rows = json.loads(AXIS.read_bytes())["rows"]
    data = {}
    for pid, sites in angular_targets().items():
        _, ids, bb, _ = read_backbone(pid)
        labels = {r["site"]: r for r in rows if r["pid"] == pid}
        tensors, coeff = [], []
        for key, frame in zip(ids, frames(bb), strict=True):
            if key in labels:
                tensors.append(frame @ np.array(labels[key]["tensor"]) @ frame.T)
                coeff.append(labels[key]["coefficient"])
        data[pid] = (np.array([q[0] for q in sites]), np.array([q[1] for q in sites]),
                     np.array(tensors), np.array(coeff), sum(q[2] for q in sites))
    return data


def angular(data, rows, arm, stage):
    loss = power = 0.
    phases = []
    for p, state in rows:
        phase = best(state, arm, stage)["phase"]
        phases.extend(phase)
        zero, grid, tensor, coeff, _ = data[p]
        power += float(zero.sum())
        if "basis" not in state:
            loss += float(grid[np.arange(len(zero)), phase].sum())
        else:
            u = np.einsum("ni,nij->nj", local_axes()[phase], state["basis"])
            pred = coeff[:, None, None]*(u[:, :, None]*u[:, None, :]-np.eye(3)/3)
            loss += float(2/15*((tensor-pred)**2).sum())
    return 1-loss/power, np.array(phases)


def offsets(states):
    n = sum(t["drift"]["n"] for t in states)
    result = dict(ca=sqrt(sum(t["drift"]["ca_sq"] for t in states)/n))
    for region in ("near", "far"):
        for atom in ("o", "beta"):
            values = [s["drift"][region] for s in states]
            total = sum(v[atom+"_n"] for v in values)
            sq = sum(v[atom+"_sq"] for v in values)
            result[region+"_"+atom] = dict(count=total, rms=sqrt(sq/total) if total else None)
    return result


def breakdown(data, banks, stage):
    keys = list(banks[0][1])
    packets = {}
    for key in keys:
        group = [(p, bank[key]) for p, bank in banks]
        packet = packets[key] = {}
        if "drift" in group[0][1]:
            packet["drift"] = offsets([s for _, s in group])
        for arm in ("repulsion", "living"):
            gain, phase = angular(data, group, arm, stage)
            _, initial = angular(data, [(p, b["M"]) for p, b in banks], arm, stage)
            packet[arm] = dict(gain=gain, flips=int((initial != phase).sum()), n=len(phase))
    return packets


def attribution(geo, factors, arm, metric):
    def value(indices):
        key = "".join(s for s in factors if s in indices) or "M"
        return geo[key][arm][metric]
    n = len(factors)
    out = {}
    for s in factors:
        total = 0.
        for k in range(n):
            weight = factorial(k)*factorial(n-k-1)/factorial(n)
            for subset in combinations(factors.replace(s, ""), k):
                total += weight*(value((*subset, s))-value(subset))
        out[s] = total
    require(abs(sum(out.values())-(value(factors)-value(""))) < 1e-9, "attribution")
    return out


def compare(rows, probe, arm, stage):
    energies = np.array([best(s, arm, stage)["score"] for _, s in rows])
    sterics = [s["steric_base"]+best(s, arm, stage)["clash"] for _, s in rows]
    ref = best(probe, arm, stage)["score"]
    ix = int(np.argmin(energies))
    label, winner = rows[ix]
    pairs, correct = 0, 0.
    for i, j in combinations(range(len(rows)), 2):
        delta = rows[i][0]["rmsd_ang"]-rows[j][0]["rmsd_ang"]
        if delta:
            pairs += 1
            correct += .5 if energies[i] == energies[j] else int((energies[i]-energies[j])*delta > 0)
    return dict(index=ix, pick=[label["generator"], label["seed"]], rmsd=label["rmsd_ang"],
                rank=1+int((energies <= ref).sum()), z=float((ref-energies.mean())/energies.std()),
                median_steric=float(np.median(sterics)), clash=sterics[ix],
                strain=winner["strain"], amide=winner["amide"], agreement=correct/pairs)


def decisions(gains, panels):
    def better(row):
        return row["signed"] > max(row["living"], row["repulsion"], row["uniform"], 0.)
    def wins(kind):
        return all(a["signed"]["rank"] == 1 and a["signed"]["z"] <
                   min(a[b]["z"] for b in ARMS[:2]) for a in panels[kind].values())
    blind = list(panels["blind"].values())
    return dict(local=better(gains["measured"]), reconstructed=better(gains["rebuilt"]),
                transfer=all(better(gains[k]) for k in ("blind", "kink")),
                recognition=wins("blind"), kink_recognition=wins("kink"),
                ordering=all(a["signed"]["agreement"] > a[b]["agreement"]
                             for a in blind for b in ARMS[:2]),
                crowding=all(a["signed"]["median_steric"] <= a[b]["median_steric"]+1e-9
                             for a in blind for b in ARMS[:2]),
                selection=all(a["signed"]["rmsd"] < a[b]["rmsd"] and
                              all(a["signed"][key] <= a[b][key]+1e-9
                                  for key in ("clash", "strain", "amide"))
                              for a in blind for b in ARMS[:2]))


def parity(raw, stage, comparisons):
    path = PRIOR if stage == "cut" else PRIOR/"continuation"
    old = json.loads((path/"predictions.json").read_bytes())
    pairings = [(r["variants"]["M"], p["relax"]) for r, p in
                zip(raw["candidates"], old["candidates"], strict=True)]
    for p, bank in raw["observed"].items():
        pairings.extend([(bank["M"], old["observed"][p]), (bank["LAO"], old["projected"][p]["relax"])])
    for current, previous in pairings:
        for arm in ARMS[:2]:
            past = previous[arm]
            prev = past["trials"][past["selected"]]
            new = best(current, arm, stage)
            require(prev["phase"] == new["phase"], "prior phase parity")
            require(abs(prev["clash"]-new["clash"]) < 1e-8 and
                    abs(prev["hp"]-new["interaction"]) < 1e-8, "prior contact parity")
    scores = json.loads((path/"scores.json").read_bytes())["summary"]
    for kind, group in comparisons.items():
        for p, table in group.items():
            for arm in ARMS[:2]:
                previous = scores["panels"][kind][p][arm]
                require(all(abs(table[arm][k]-previous[k]) < 1e-8 for k in
                            ("rank", "z", "median_steric", "rmsd", "agreement")), "prior panel parity")


def grade(raw):
    data = curves()
    observed = raw["observed"]
    labels = json.loads(PANEL.read_bytes())["rows"]
    groups = {"blind": {}, "kink": {}}
    candidates = {"blind": [], "kink": []}
    for row, label in zip(raw["candidates"], labels, strict=True):
        require(row["torsion_sha256"] == label["torsion_sha256"], "identity")
        kind, p = label["kind"], label["target"]
        groups[kind].setdefault(p, []).append((label, row["variants"]["M"]))
        candidates[kind].append((p, row["variants"]))
    pools = {"measured": [(p, b["M"]) for p, b in observed.items()],
             "rebuilt": [(p, b["LAO"]) for p, b in observed.items()]}
    pools.update({k: [(p, b["M"]) for p, b in rows] for k, rows in candidates.items()})
    results = {}
    for stage in ("cut", "end"):
        geo = breakdown(data, list(observed.items()), stage)
        shifts = {k: breakdown(data, v, stage) for k, v in candidates.items()}
        allocations = {a: {m: attribution(geo, "LAO", a, m) for m in ("flips", "gain")}
                       for a in ARMS[:2]}
        gains, terms, changed = {}, {}, {}
        for key, rows in pools.items():
            gains[key] = {arm: angular(data, rows, arm, stage)[0] for arm in ARMS}
            gains[key]["uniform"] = 1-sum(data[p][4] for p, _ in rows)/sum(
                float(data[p][0].sum()) for p, _ in rows)
            components = [best(s, "signed", stage)["components"] for _, s in rows]
            terms[key] = {ch: dict(count=sum(abs(t[ch]) > 1e-8 for t in components),
                                   mean=sum(t[ch] for t in components)/len(components))
                          for ch in components[0]}
            changed[key] = int((angular(data, rows, "living", stage)[1] !=
                                angular(data, rows, "signed", stage)[1]).sum())
        panels = {kind: {p: {a: compare(r, observed[p]["LAO"], a, stage) for a in ARMS}
                         for p, r in bank.items()} for kind, bank in groups.items()}
        parity(raw, stage, panels)
        results[stage] = dict(geometry=geo, endpoint_geometry=shifts, attribution=allocations,
                              gains=gains, changed=changed, terms=terms, panels=panels,
                              gates=decisions(gains, panels))
    states = [s for bank in list(observed.values())+[r["variants"] for r in raw["candidates"]]
              for s in bank.values()]
    stats = {}
    for arm in ARMS:
        trials = [t for s in states if arm in s for t in s[arm]]
        stats[arm] = dict(count=len(trials), unresolved=sum(not t["settled"] for t in trials),
                          maximum=max(t["sweeps"] for t in trials))
    results["trials"] = stats
    if any(m["unresolved"] for m in stats.values()):
        results["end"]["gates"] = None
    return results

"""Check final scores from archived backbones and reported side coordinates or phases."""
from functools import cache
from itertools import combinations
from math import acos, degrees, exp

import numpy as np

from centered_contact import require
from tip_coarse import CB, CYS, TIP, clashes, pose
from tip_metrics import classify, heavy_clashes, hgroup


def geometry(aa, t, r, *, savings=None):
    """Return observed contacts, group credits and positive exclusions after links."""
    heavy = "atoms" in r
    require(heavy != ("phase" in r), "one endpoint representation")
    state = t if heavy else dict(t, phase=r["phase"])
    atoms = None
    if heavy:
        require(len(r["atoms"]) == len(aa), "side count")
        atoms = [{k:np.asarray(v, float) for k,v in row.items()} for row in r["atoms"]]
    hits, internal = classify(aa, state, atoms)
    rows = heavy_clashes(np.asarray(t["bb"]), atoms) if heavy else clashes(aa, state)
    links = set(map(tuple, r["links"]))
    if not links and savings is None:
        return hits, internal, rows

    # CB-CB remains repulsive. A coarse cysteine's TIP represents its SG.
    sulfur, beta = ("SG", "CB") if heavy else (TIP, CB)
    removable = {(sulfur,sulfur), (sulfur,beta), (beta,sulfur)}
    kept = []
    for row in rows:
        pair = row[0], row[2]
        names = (row[7], row[8]) if heavy else (row[1], row[3])
        if names in removable:
            if savings is not None and pair in savings:
                savings[pair] += row[6]
            if pair in links:
                continue
        kept.append(row)
    return hits, internal, kept


def _bridges(aa, t, r):
    cys = np.flatnonzero(aa == CYS).tolist()
    if len(cys) < 2:
        return {}
    if "atoms" in r:
        points = {i:np.asarray([r["atoms"][i][k] for k in ("CB","SG")], float) for i in cys}
    else:
        xyz = pose(aa, dict(t, phase=r["phase"]))
        points = {i:xyz[i,[CB,TIP]] for i in cys}

    def deviation(arm, axis):
        cosine = np.dot(arm/np.linalg.norm(arm), axis)
        return degrees(acos(np.clip(cosine, -1., 1.))) - 104.

    energy = {}
    for i,j in combinations(cys, 2):
        if j-i < 4:
            continue
        a, s = points[i]
        b, u = points[j]
        d = np.linalg.norm(u-s)
        if 1.65 <= d <= 2.50:
            x, y = deviation(a-s, (u-s)/d), deviation(b-u, (s-u)/d)
            if max(abs(x), abs(y)) <= 30.+1.e-12:
                strain = ((d-2.03)/.2)**2 + (x/20.)**2 + (y/20.)**2
                energy[i,j] = -4.*exp(-.5*strain)
    return energy


def _optimum(gain):
    """Leave the first sulfur free or pair it with one available neighbor."""
    @cache
    def best(free):
        if not free:
            return 0.
        i = min(free)
        rest = free - {i}
        value = best(rest)
        for j in rest:
            if (i,j) in gain:
                value = max(value, gain[i,j] + best(rest - {j}))
        return value
    return best(frozenset(i for pair in gain for i in pair))


def verify(aa, t, r, linked):
    links = list(map(tuple, r["links"]))
    require(linked or not links, "links disabled")
    energy = _bridges(aa, t, r) if linked else {}
    require(all(pair in energy for pair in links), "ineligible bridge")
    require(len({i for pair in links for i in pair}) == 2*len(links), "shared sulfur")
    gain = {pair:-e for pair,e in energy.items()}
    _, internal, rows = geometry(aa, t, r, savings=gain or None)
    gap = abs(_optimum(gain) - sum(gain[pair] for pair in links))

    sites = np.asarray(t["sites"], float)
    credit = np.array([internal.get((int(i), hgroup(int(k))), 0.) for i,k in sites[:,:2]])
    reported = np.asarray(r["I"], float)
    require(reported.shape == credit.shape, "credit count")
    values = dict(clash=sum(row[6] for row in rows),
                  polar=1.6*np.maximum(sites[:,2]-credit, 0.).sum(),
                  bridge=sum(energy[pair] for pair in links))
    base = t["eq"] - sum(t["terms"][key] for key in ("clash","polar","disulfide"))
    values["score"] = base + sum(values.values())
    errors = {key:float(abs(v-r[key])) for key,v in values.items()}
    errors.update(I=float(np.max(abs(credit-reported))), matching=float(gap))
    require(np.max(list(errors.values())) < 1.e-6, f"endpoint mismatch {errors}")
    return errors

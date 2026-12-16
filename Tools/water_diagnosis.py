"""Historical shadow costs on the sealed coupled-twist blind endpoints. No relaxation."""
from collections import defaultdict
import gzip
import json
from statistics import mean

import numpy as np

from centered_contact import ROOT, AROM, HYDRO, contact, density, minimize, norm, ref, require, rise
from contact_panel import GENERATORS, digest, encode, jobs
from pocket_contacts import TIP, layout
from side_rotor import LENGTH, RADIUS, frames, unit

ARCHIVE = ROOT/"docs/audits/coupled-twist"
COMMIT = "c264b256763bda8bea9c4b5ad5b3de050a296723"
HASHES = {
    "input.json.gz": "9415deb87967c7ccf33d22120a253c9d3a89796c6a3a905d14d47947ce75f073",
    "candidates.json.gz": "fe6f1b92a5f671a7a3f895a2a7eff54c884c392a741f7c6b6efb7c8829a98aae",
    "selections.json": "5d1a74fb6fa1d905eceeb1003b4f964e0613b0f8edcbd88a0291a29e1afd8159",
    "scores.json": "7d84e037d864027c14804ee96f19707d3d8e28a1871cc878e342e7951c17b214",
}


def read(name):
    data = (ARCHIVE/name).read_bytes()
    require(digest(data) == HASHES[name], name)
    return json.loads(gzip.decompress(data) if name.endswith(".gz") else data)


def nonpolar(aa, bb, trial):
    """One row per eligible residue. Collapse all site contacts to residue partners first."""
    frame = frames(bb)
    center = bb[:, 1]+LENGTH[aa, None]*frame[:, 0]
    nh, ids, mass, xyz, _ = layout(aa, bb, frame, center)
    ids, mass = ids[:nh], mass[:nh].copy()
    phase = np.zeros(nh, int)
    phase[mass[:, 1] > 0] = trial["phase"]
    sites = xyz[np.arange(nh), phase]
    # Every eligible side chain is neutral. The distal W and Y sites are polar.
    mass[TIP[aa[ids]], 1] = 0.
    i, j = np.where(ids[None, :]-ids[:, None] >= 4)
    a, b = aa[ids[i]], aa[ids[j]]
    arom = AROM[a]*AROM[b]
    rho = density(aa, center)[ids]
    coop = .65+.12*arom+.22*np.tanh(.35*(rho[i]+rho[j]))
    d = norm(sites[i, :, None]-sites[j, None, :])
    c = coop[:, None, None]*contact(d, (RADIUS[a]+RADIUS[b]+.45)[:, None, None])
    w = 18.*HYDRO[a]*HYDRO[b]*(1.+.8*arom)
    reward = -w*np.sum(minimize(c)*mass[i, :, None]*mass[j, None, :], axis=(1, 2))
    share = np.zeros((nh, nh))
    share[i, j] = share[j, i] = reward/2
    degree = (share > 0).sum(axis=1)
    x = share.sum(axis=1)
    h = 1.60*HYDRO[aa[ids]]
    f = h*x/(h+x)
    # Compare a single shared budget to the same cap applied separately per partner.
    separate = (h[:, None]*share/(h[:, None]+share)).sum(axis=1)
    loss = x-f
    require(abs(x.sum()+trial["terms"]["hydrophobic"]) < 1.e-7, "nonpolar parity")
    return dict(additive=float(x.sum()), saturated=float(f.sum()), saturation_loss=float(loss.sum()),
                sharing_loss=float((separate-f).sum()), favorable_pairs=int(degree.sum()//2),
                participating=int((degree > 0).sum()), multiple=int((degree >= 2).sum()),
                multi_load=float(x[degree >= 2].sum()), multi_loss=float(loss[degree >= 2].sum()),
                residues=dict(index=ids.tolist(), degree=degree.tolist(), load=x.tolist(),
                              capacity=h.tolist(), loss=loss.tolist()))


def hydrogens(bb, omega):
    """Rebuild the branch opposite the CA azimuth at N, with its own opening angle."""
    ca, carbon, n = bb[:-1, 1], bb[:-1, 2], bb[1:, 0]
    axis = unit(n-carbon)
    normal = unit(np.cross(carbon-ca, axis))
    angle = omega[1:, None]
    radial = np.cross(normal, axis)*np.cos(angle)+normal*np.sin(angle)
    theta = np.deg2rad(119.2)
    return n-1.010*(axis*np.cos(theta)+radial*np.sin(theta))


def cooperative_cost(bare):
    """Parity check only. The water calculation itself uses no cooperativity."""
    n = len(bare)
    scaled = np.zeros_like(bare)
    for i, j in zip(*np.nonzero(bare), strict=True):
        if i-j in (3, 4):
            neighbors = [(i-1, j-1), (i+1, j+1)]
            if i-j == 4:
                neighbors += [(i-2, j-2), (i+2, j+2)]
        elif abs(i-j) >= 5:
            neighbors = [(j, i), (i-2, j+2), (i+2, j-2), (j+2, i-2), (j-2, i+2), (i+2, j+2)]
        else:
            neighbors = []
        s = sum(bare[k, l] for k, l in neighbors if 0 <= k < n and 0 <= l < n)
        scaled[i, j] = bare[i, j]*(.72+.25*np.tanh(2.2*s))
    return float(22.*minimize(scaled).sum())


def polar(aa, bb, omega, trial):
    ids = np.arange(len(aa))
    donors = ids[(ids > 0) & (aa != ref.AA_TO_IDX["P"])]
    h = hydrogens(bb, omega)[donors-1]
    o = bb[:, 3]
    ho = o[None, :]-h[:, None]
    d = norm(ho)
    direction = ho/np.maximum(d[..., None], 1.e-12)
    nh = unit(h-bb[donors, 0])
    oc = unit(bb[:, 2]-o)
    distant = abs(ids[:, None]-ids[None, :]) >= 3
    bare = np.zeros_like(distant, float)
    bare[donors] = (distant[donors]*rise(d, 1.20, 1.65)*(1-rise(d, 2.25, 3.60))
                    *rise((nh[:, None]*direction).sum(axis=2), .35, .80)
                    *rise((oc[None, :]*direction).sum(axis=2), .15, .50))
    hb = cooperative_cost(bare)
    require(abs(hb-trial["terms"]["backbone_hb"]) < 1.e-7, "backbone hydrogen parity")

    def sites(pos, indices, u):
        d = norm(pos[:, None]-bb[None, :, 1])
        s = (distant[indices]*(1-rise(d, 5.5, 10.5))).sum(axis=1)
        b = s/(6+s)
        return dict(index=indices.tolist(), burial=b.tolist(), unpaired=u.tolist(),
                    cost=float(1.60*(b*u).sum()))

    donor = sites(h, donors, (1-bare[donors]).prod(axis=1))
    acceptor = sites(o, ids, (1-bare).prod(axis=0))
    return dict(donor=donor, acceptor=acceptor, polar_cost=donor["cost"]+acceptor["cost"],
                hb_error=abs(hb-trial["terms"]["backbone_hb"]))


def panel(group, sealed, grade):
    rows = []
    for i, ((gen, case, row), k, score, endpoint) in enumerate(zip(
            group, sealed["starts"], sealed["scores"], grade["endpoints"], strict=True)):
        torsions = np.array(case["torsions"])
        require(digest(torsions.tobytes()) == row["torsion_sha256"], "input order")
        t = row["arms"]["living"][k]
        require(t["eq"] == score and t["start"] == endpoint["start"], "sealed endpoint")
        aa, bb = np.array(case["sequence"]), np.array(t["bb"])
        hp = nonpolar(aa, bb, t)
        water = polar(aa, bb, torsions[2], t)
        rows.append(dict(index=i, generator=gen, start_index=k, start=t["start"],
                         rmsd=endpoint["rmsd"], eq=score, rank=sealed["order"].index(i)+1,
                         nonpolar_error=abs(hp["additive"]+t["terms"]["hydrophobic"]),
                         adjusted=score+hp["saturation_loss"]+water["polar_cost"], **hp, **water))

    winner, closest = grade["index"], grade["closest_index"]
    require(winner == sealed["order"][0] and len(rows) == 24, "prior selection")
    measures = ("eq", "additive", "saturated", "saturation_loss", "sharing_loss",
                "multi_load", "multi_loss", "polar_cost", "adjusted")
    delta = {field: rows[closest][field]-rows[winner][field] for field in measures}
    generators = {}
    for gen in GENERATORS:
        sample = [r for r in rows if r["generator"] == gen]
        generators[gen] = {field: mean(r[field] for r in sample)
                           for field in (*measures, "participating", "multiple", "favorable_pairs")}
    return dict(winner=winner, closest=closest, closest_minus_winner=delta,
                generator_means=generators, rows=rows)


def diagnose():
    cases = read("input.json.gz")["cases"]
    endpoints = read("candidates.json.gz")["rows"]
    choices = read("selections.json")["choices"]["eq"]["living"]["blind"]
    grades = read("scores.json")["summary"]["eq"]["living"]["blind"]
    banks = defaultdict(list)
    for (kind, p, gen, _), case, row in zip(jobs(), cases, endpoints, strict=True):
        if kind == "blind":
            banks[p].append((gen, case, row))
    targets = {p: panel(group, choices[p], grades[p]) for p, group in banks.items()}
    rows = [r for t in targets.values() for r in t["rows"]]
    require(len(rows) == 72, "blind bank")
    return dict(commit=COMMIT, sha256=HASHES, endpoints=len(rows), targets=targets,
                max_nonpolar_error=max(r["nonpolar_error"] for r in rows),
                max_backbone_hb_error=max(r["hb_error"] for r in rows),
                definitions=dict(scope="Historical coupled-twist blind living eq starts, fixed geometries and picks",
                                 index="Zero-based candidate and sequence indices. Prior ranks start at one.",
                                 additive="Positive nonpolar reward, half each site-pair reward to each residue",
                                 degree="Distinct residue partners with favorable nonpolar contacts",
                                 multi_load="Additive reward on residues with degree >= 2",
                                 multi_loss="Saturation loss on residues with degree >= 2",
                                 sharing_loss="Extra loss vs saturating each distinct partner share separately",
                                 polar_cost="1.60 sum burial * unpaired over eligible backbone H and O",
                                 adjusted="Prior eq + saturation_loss + polar_cost. Lower is better."))


if __name__ == "__main__":
    print(encode(diagnose()).decode(), end="")

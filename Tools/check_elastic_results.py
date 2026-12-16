"""Independent arithmetic after sealing, using measured coordinates and saved trials."""
from collections import defaultdict
import gzip
import json
from math import fsum, sqrt
from pathlib import Path
from statistics import correlation, mean, pstdev
import sys

import numpy as np

from check_rotor_readout import OLD, PDB, axis_records

PREVIOUS = OLD.parent/"living-side-rotor/continuation/predictions.json"


def measured(pid):
    atoms = {}
    with gzip.open(PDB/f"pdb_0000{pid}.pdb.gz", "rt") as f:
        for line in f:
            if line.startswith("ENDMDL"):
                break
            if not line.startswith("ATOM  ") or line[21] != "A" or line[16] not in " A":
                continue
            key = line[12:16].strip()
            if key in ("N", "CA", "C", "O"):
                residue = atoms.setdefault(line[22:27].strip(), {})
                residue.setdefault(key, [float(line[i:i+8]) for i in (30, 38, 46)])
    bb = np.array([[r[k] for k in ("N", "CA", "C", "O")] for r in atoms.values()])
    return {site: i for i, site in enumerate(atoms)}, bb


def deviations(bb):
    """Internal angles along the open N, CA, C path, in degrees above ideal."""
    xyz = bb[:, :3].reshape(-1, 3)
    left, right = xyz[:-2]-xyz[1:-1], xyz[2:]-xyz[1:-1]
    sine = np.linalg.norm(np.cross(left, right), axis=1)
    cosine = (left*right).sum(axis=1)
    angles = np.degrees(np.arctan2(sine, cosine))
    return angles-np.resize([111.2, 116.2, 121.7], len(angles))


def pocket_pairs(ids, bb, records):
    pairs = []
    for row in records:
        i = ids[row["site"]]
        proxy = bb[i, 1]+1.53*np.array(row["axis"])
        for j, point in enumerate(bb[:, 3]):
            if abs(i-j) >= 4 and np.linalg.norm(point-proxy) <= 6.:
                pairs.append((i, j))
    return pairs


def oxygens(bb, pairs):
    """Project onto C, the in-plane part of N, and their right-handed normal."""
    out = np.empty((len(pairs), 3))
    for k, (i, j) in enumerate(pairs):
        n, ca, c = bb[i, :3]
        x = (c-ca)/np.linalg.norm(c-ca)
        y = n-ca-x*float((n-ca)@x)
        y /= np.linalg.norm(y)
        offset = bb[j, 3]-ca
        out[k] = x@offset, y@offset, np.cross(x, y)@offset
    return out


def targets(previous, sites):
    def prior(group):
        return group["trials"][group["selected"]]["phase"]

    out = {}
    for p, records in sites.items():
        ids, bb = measured(p)
        pairs = pocket_pairs(ids, bb, records)
        old = prior(previous["observed"][p]["living"])
        rebuilt = prior(previous["projected"][p]["relax"]["living"])
        out[p] = deviations(bb), pairs, oxygens(bb, pairs), old, rebuilt
    return out


def geometry(refs, answers):
    predicted, observed, errors = [], [], []
    restored = broken = 0
    for p, trial in refs.items():
        true, pairs, expected, old, rebuilt = answers[p]
        delta = np.degrees(trial["delta"])
        bb = np.asarray(trial["bb"])
        np.testing.assert_allclose(deviations(bb), delta, rtol=0, atol=1e-8)
        predicted.extend(delta.tolist())
        observed.extend(true.tolist())
        errors.extend(np.sum((oxygens(bb, pairs)-expected)**2, axis=1).tolist())
        for m, b, v in zip(old, rebuilt, trial["phase"], strict=True):
            restored += m != b and v == m
            broken += m == b and v != m
    squared = [(x-y)**2 for x, y in zip(predicted, observed, strict=True)]
    r = None if min(predicted) == max(predicted) else correlation(predicted, observed)
    return dict(rmse=sqrt(mean(squared)), r=r, far_o=sqrt(mean(errors)),
                restored=restored, broken=broken)


def gain(rows, lookup):
    power, loss = [], []
    for p, trial in rows:
        for site, angle in zip(lookup[p], trial["phase"], strict=True):
            power.append(site[0])
            loss.append(site[3][angle])
    return 1-fsum(loss)/fsum(power)


def summarize(raw, answers, labels, lookup):
    groups = defaultdict(list)
    for state, label in zip(raw["candidates"], labels, strict=True):
        if state["torsion_sha256"] != label["torsion_sha256"]:
            raise ValueError("candidate order mismatch")
        groups[label["kind"], label["target"]].append(state)
    arms = next(iter(raw["references"].values()))["arms"]
    summary = {}
    for stage in ("eq", "matched"):
        summary[stage] = {}
        for arm in arms:
            def pick(state):
                return min(state["arms"][arm], key=lambda trial: trial[stage])

            refs = {p: pick(state) for p, state in raw["references"].items()}
            pools = {"rebuilt": list(refs.items()), "blind": [], "kink": []}
            panels = {"blind": {}, "kink": {}}
            for (kind, p), states in groups.items():
                trials = [pick(s) for s in states]
                pools[kind].extend((p, t) for t in trials)
                values = [t[stage] for t in trials]
                probe = refs[p][stage]
                panels[kind][p] = dict(rank=1+sum(v <= probe for v in values),
                                       z=(probe-mean(values))/pstdev(values),
                                       index=values.index(min(values)))
            summary[stage][arm] = dict(**geometry(refs, answers), panels=panels,
                                       gains={k: gain(rows, lookup) for k, rows in pools.items()})
    return summary


def readout(folder):
    with gzip.open(Path(folder)/"predictions.json.gz", "rt") as f:
        raw = json.load(f)
    sites = defaultdict(list)
    for row in json.loads((OLD/"axis.json").read_bytes())["rows"]:
        sites[row["pid"]].append(row)
    answers = targets(json.loads(PREVIOUS.read_bytes()), sites)
    labels = json.loads((OLD/"panel.json").read_bytes())["rows"]
    return summarize(raw, answers, labels, axis_records())


if __name__ == "__main__":
    print(json.dumps(readout(sys.argv[1]), allow_nan=False, sort_keys=True))

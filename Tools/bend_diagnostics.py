"""Descriptive checks on sealed outputs. No fitting, new decisions or changes to selection."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
import sys

import numpy as np

from bend_grade import pick
from check_elastic_results import OLD, deviations, measured, oxygens, pocket_pairs


def movement(ideal, measured_values, end):
    target = np.concatenate(measured_values)-np.concatenate(ideal)
    prediction = np.concatenate(end)-np.concatenate(ideal)
    inner = float((prediction*target).sum())
    size = float(np.linalg.norm(target))
    norm = float(np.linalg.norm(prediction))
    loss = np.linalg.norm((target-prediction).reshape(len(target), -1), axis=1)
    original = np.linalg.norm(target.reshape(len(target), -1), axis=1)
    return dict(n=len(target), improved=int((loss < original).sum()),
                correction_rms=norm/np.sqrt(len(target)), target_rms=size/np.sqrt(len(target)),
                residual_rms=float(np.sqrt(np.mean(loss**2))),
                along=inner/size**2, cosine=inner/(norm*size))


def displacement(refs):
    records = defaultdict(list)
    for r in json.loads((OLD/"axis.json").read_bytes())["rows"]:
        records[r["pid"]].append(r)
    out = {}
    for arm in ("living", "frozen", "local_frozen", "signed_elastic", "free_elastic"):
        angles, pocket = [[], [], []], [[], [], []]
        for p, state in refs.items():
            ids, bb = measured(p)
            pairs = pocket_pairs(ids, bb, records[p])
            rigid = np.array(pick(state, "rigid", "eq")["bb"])
            end = np.array(pick(state, arm, "eq")["bb"])
            for i, x in enumerate([rigid, bb, end]):
                angles[i].append(deviations(x))
                pocket[i].append(oxygens(x, pairs))
        out[arm] = dict(openings=movement(*angles), far_o=movement(*pocket))
    return out


def chemistry(raw):
    labels = json.loads((OLD/"panel.json").read_bytes())["rows"]
    out = {}
    for mode in ("rigid", "elastic"):
        def choices(s):
            return tuple(pick(s, arm+"_"+mode, "matched") for arm in ("signed", "free"))
        refs = {p: choices(s) for p, s in raw["references"].items()}
        blind = defaultdict(list)
        for label, state in zip(labels, raw["candidates"], strict=True):
            if label["kind"] == "blind":
                blind[label["target"]].append(choices(state))
        by_target = {}
        for p, bank in blind.items():
            # Positive margin means that even the best candidate scored above the probe.
            margin = [min(t[i]["matched"] for t in bank)-refs[p][i]["matched"] for i in (0,1)]
            by_target[p] = dict(margins=margin, different_phases=sum(
                a["phase"] != b["phase"] for a,b in bank),
                different_starts=sum(a["start"] != b["start"] for a,b in bank))
        out[mode] = by_target
    return out


def selection(raw):
    """Compare the chosen blind endpoint with the closest available one, after grading."""
    from centered_contact import ref
    from itertools import combinations
    labels = json.loads((OLD/"panel.json").read_bytes())["rows"]
    def costs(s):
        t = pick(s, "free_elastic", "matched")
        v = t["terms"]
        shape = dict(torsion=s["torsion_cost"], spring=v["spring"], clash=v["clash"],
                     burial=v["burial"], extension=v["flory"], hb=v["backbone_hb"],
                     disulfide=v["disulfide"])
        shape["side"] = t["matched"]-sum(shape.values())
        assert abs(t["eq"]-sum(shape.values())+shape["side"]-sum(
            v[k] for k in ("hydrophobic", "directional", "opposite", "like"))) < 1e-7
        return shape
    archive, groups = defaultdict(list), defaultdict(list)
    for label, s in zip(labels, raw["candidates"], strict=True):
        if label["kind"] == "blind":
            archive[label["target"]].append(s)
            groups[label["target"]].append(label["generator"])
    result = {}
    for p, states in archive.items():
        _, bb = measured(p)
        rows = [pick(s, "free_elastic", "matched") for s in states]
        values = np.array([t["matched"] for t in rows])
        dist = np.array([ref.kabsch_align(np.array(t["bb"])[:,1], bb[:,1])[1] for t in rows])
        i, j = int(np.argmin(values)), int(np.argmin(dist))
        components = [costs(s) for s in states]
        # Mean contribution to the worse-minus-better score over all candidate pairs.
        # Negative values favor the farther endpoint. Pairwise contributions add.
        pairs = [(k,l) if dist[k]>dist[l] else (l,k)
                 for k,l in combinations(range(len(rows)), 2) if dist[k]!=dist[l]]
        gaps = {a: float(np.mean([components[k][a]-components[l][a] for k,l in pairs]))
                for a in components[0]}
        assert abs(sum(gaps.values())-np.mean([values[k]-values[l] for k,l in pairs])) < 1e-7
        def tally(tuples):
            return dict(n=len(tuples), right=sum(int(values[k]>values[l]) for k,l in tuples),
                        ties=sum(int(values[k]==values[l]) for k,l in tuples))
        names = groups[p]
        within, across = ([pair for pair in pairs if (names[pair[0]]==names[pair[1]]) == same]
                          for same in (True, False))
        generators = {}
        for g in sorted(set(names)):
            members = [q for q,name in enumerate(names) if name==g]
            generators[g] = dict(median_rms=float(np.median(dist[members])),
                                 median_torsion=float(np.median([components[q]["torsion"] for q in members])),
                                 median_clash=float(np.median([components[q]["clash"] for q in members])),
                                 ordering=tally([(k,l) for k,l in within if names[k]==g]))
        result[p] = dict(generators=generators, within=tally(within), across=tally(across),
                         selected_generator=names[i], closest_generator=names[j],
                         selected=i, closest=j, selected_rms=float(dist[i]),
                         closest_rms=float(dist[j]), median_rms=float(np.median(dist)),
                         selected_by_distance=1+int((dist < dist[i]).sum()),
                         closest_by_score=1+int((values < values[j]).sum()),
                         probe_costs=costs(raw["references"][p]),
                         selected_costs=components[i], closest_costs=components[j],
                         pair_count=len(pairs), mean_far_minus_near=gaps)
    return result


if __name__ == "__main__":
    with gzip.open(Path(sys.argv[1])/"predictions.json.gz", "rt") as f:
        trials = json.load(f)
    print(json.dumps(dict(displacement=displacement(trials["references"]),
                          chemistry=chemistry(trials), selection=selection(trials)), sort_keys=True, indent=2, allow_nan=False))

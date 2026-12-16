"""Post-grade reconstruction from sealed trajectories, independent of the response grader."""
from collections import Counter, defaultdict
from itertools import product
from pathlib import Path
from statistics import fmean, median
import sys

import numpy as np

from check_collective_return import align, read
from check_elastic_results import measured
from contact_panel import ROOT, digest, encode, require
from tip_archive import save

OLD = ROOT/"docs/audits/collective-return"
MODES = ("block", "single")
ARMS = ["_".join(x) for x in product(MODES, ("held", "fresh"), ("fixed", "live"), ("full", "omit"))]
TOL = 1.e-8


def panels(inputs, labels):
    groups = defaultdict(list)
    require(sorted(i for pair in inputs["fixtures"] for i in pair) == list(range(144)), "fixture split")
    for fixture in inputs["fixtures"]:
        i, j = sorted(fixture, key=lambda k: labels[k]["band"] == "far")
        a, b = labels[i], labels[j]
        require(a["pid"] == b["pid"] and (a["band"], b["band"]) == ("near", "far"), "paired labels")
        groups[a["pid"]].append((i, j))
    require(set(groups) == {"1vii", "1crn", "1pgb"}, "panel targets")
    previous = {}
    for pid, pairs in groups.items():
        root = OLD if pid == "1vii" else OLD/"reserve"
        old = read(root/"inputs.json.gz")
        meta = read(root/"labels.json.gz")["cases"]
        expected = {tuple(sorted(pair)) for pair in old["fixtures"] if meta[pair[0]]["pid"] == pid}
        mapped = {tuple(sorted(labels[i]["old"] for i in pair)) for pair in pairs}
        require(len(pairs) == len(mapped) == 24 and mapped == expected, "same parent pairs")
        for pair in pairs:
            for i in pair:
                j = labels[i]["old"]
                require(inputs["items"][i] == old["items"][j] and labels[i]["band"] == meta[j]["band"],
                        "same parent inputs")
        previous[pid] = read(root/"results.json")["targets"][pid]
        require(previous[pid]["balance"]["ok"], "balanced source")
    return groups, previous


def path(trial, start, ref):
    # SVD proper rotations for the whole path, separately fitted at every frame.
    frames = np.asarray(trial["moves"])[:, -ref.size:].reshape(4, *ref.shape)
    require(np.array_equal(frames[-1], trial["bb"]), "endpoint")
    ds = [align(x, ref) for x in frames]
    before, after = np.asarray(trial["trace"])[1:].reshape(32, 3)[3::8, :2].T
    accepted = before > after
    require(np.array_equal(accepted, np.asarray(trial["steps"])[:, 2] > 0), "descent flags")
    changes = np.diff([start, *ds])
    outward = int(np.count_nonzero(accepted & (changes > TOL)))
    inward = int(np.count_nonzero(accepted & (changes < -TOL)))
    return dict(delta=ds[-1]-start, score=trial["score"], inward=inward, outward=outward,
                accepted=int(accepted.sum()))


def first_step(arms, mode, counts):
    # Same candidate and restart before any backbone step. A sign comparison
    # only has a geometric meaning if the two rotation axes are the same.
    held, fresh = (arms[f"{mode}_{water}_live_full"] for water in ("held", "fresh"))
    for a, b in zip(held, fresh, strict=True):
        require(np.allclose(a["trace"][:11], b["trace"][:11], rtol=0., atol=1.e-8), "common prefix")
        left, right = (v["moves"][0] for v in (a, b))
        counts["starts"] += 1
        x, y = (v["steps"][0][2] > 0 for v in (a, b))
        if not (x and y):
            counts["held_only" if x else "fresh_only" if y else "neither"] += 1
            continue
        counts["both"] += 1
        switched = left[:2] != right[:2]
        reversed_sign = not switched and left[2]*right[2] < 0.
        counts["switched_hinge"] += switched
        counts["same_hinge_reversed"] += reversed_sign
        counts["hinge_or_sign_changed"] += switched or reversed_sign


def check(folder):
    folder = Path(folder)
    summary = read(folder/"results.json")
    seal = read(folder/"choices.json.gz")
    inputs = read(folder/"inputs.json.gz")
    require(digest((folder/"inputs.json.gz").read_bytes()) == seal["input_sha256"], "input lock")
    labels = read(folder/"labels.json.gz")["cases"]
    groups, previous = panels(inputs, labels)
    refs = {p:measured(p)[1] for p in groups}
    keys = ("starts", "both", "held_only", "fresh_only", "neither", "switched_hinge",
            "same_hinge_reversed", "hinge_or_sign_changed")
    first = {p:{m:Counter(dict.fromkeys(keys, 0)) for m in MODES} for p in groups}
    raw = {}
    for shard in range(4):
        file = folder/f"trajectories-{shard}.json.gz"
        require(digest(file.read_bytes()) == seal["shards"][shard], "sealed trajectories")
        for offset, row in enumerate(read(file)):
            i = shard + 4*offset
            pid = labels[i]["pid"]
            ref = refs[pid]
            start = align(inputs["items"][i]["bb"], ref)
            require((1.5 <= start <= 3.5) if labels[i]["band"] == "near" else (4.5 <= start <= 8.),
                    "reference band")
            raw[i] = {}
            for arm in ARMS:
                trials = row["arms"][arm]
                best = int(np.argmin([r["score"] for r in trials]))
                require(len(trials) == 3 and best == row["starts"][arm], "restart selection")
                raw[i][arm] = path(trials[best], start, ref)
            if labels[i]["band"] == "near":
                for mode in MODES:
                    first_step(row["arms"], mode, first[pid][mode])

    for arm in ARMS:
        winners = [min(pair, key=lambda i:raw[i][arm]["score"]) for pair in inputs["fixtures"]]
        require(winners == seal["choices"][arm], "pair selection")
    errors = defaultdict(float)
    def compare(label, got, expected):
        for key, value in got.items():
            error = abs(value-expected[key])
            require(error < 1.e-7, f"{label} {key} discrepancy {error}")
            errors[label] = max(errors[label], error)

    diagnostics, prior = {}, Counter()
    for pid, pairs in groups.items():
        data = {}
        for arm in ARMS:
            near = [raw[i][arm] for i, _ in pairs]
            delta = [r["delta"] for r in near]
            gap = [raw[j][arm]["score"]-raw[i][arm]["score"] for i, j in pairs]
            wins, ties = sum(z > 0 for z in gap), gap.count(0.)
            rank = dict(wins=wins, ties=ties, accuracy=(wins+.5*ties)/len(pairs))
            shift = dict(mean=fmean(delta), median=median(delta), closer=sum(x < -TOL for x in delta),
                         farther=sum(x > TOL for x in delta), tied=sum(abs(x) <= TOL for x in delta))
            moves = {k:sum(r[k] for r in near) for k in ("accepted", "inward", "outward")}
            data[arm] = dict(rank=rank, shift=shift, moves=moves)
            for k, actual in data[arm].items():
                compare(k, actual, summary["targets"][pid]["arms"][arm][k])
            mode, water, law, cost = arm.split("_")
            if water == "held" and cost == "full":
                key = f"{mode}_{law}"
                control = previous[pid]["restoration"][key]
                compare("parent shift", shift, control["shift"])
                compare("parent count", moves, control["moves"])
                compare("parent rank", rank, previous[pid]["recognition"][key]["full"])
                if key == "block_live":
                    prior.update(moves)
        diagnostics[pid] = dict(arms=data, first_step=first[pid])
    require((prior["outward"], prior["accepted"]) == (144, 288), "archived living block denominator")
    return dict(cases=len(raw), errors=dict(errors), held_block_live=dict(prior), diagnostics=diagnostics)


if __name__ == "__main__":
    src, dest = map(Path, sys.argv[1:])
    save(dest, encode(check(src)))

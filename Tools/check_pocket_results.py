"""Independent arithmetic from saved trials, original angular tensors and panel labels."""
from collections import defaultdict
import gzip
from itertools import permutations
import json
from math import fsum, isclose
from pathlib import Path
from statistics import mean, median, pstdev
import sys

import numpy as np

from check_rotor_readout import OLD, axis_records

ARMS = ("repulsion", "living", "signed")


def selected(state, arm, stage):
    # min preserves start order in an exact tie.
    trials = (trial[stage] for trial in state[arm])
    return min(trials, key=lambda t: t["clash"] + t["interaction"])


def geometry(observed):
    """Count changed local grid labels against the same measured start at every step."""
    def phases(key):
        return [x for bank in observed.values()
                for x in selected(bank[key], "living", "end")["phase"]]

    original = phases("M")
    changes = {"M": 0}
    for key in ("L", "A", "O", "T", "B", "LA", "LO", "AO", "LAO", "local", "pose"):
        changes[key] = sum(a != b for a, b in zip(original, phases(key), strict=True))

    # Average signed marginal changes over all paths. A restored label contributes −1.
    parts = defaultdict(list)
    for order in permutations("LAO"):
        subset = set()
        before = 0
        for name in order:
            subset.add(name)
            after = changes["".join(x for x in "LAO" if x in subset)]
            parts[name].append(after - before)
            before = after
    flips = {key: changes[key] for key in ("L", "A", "O", "T", "B", "LAO", "local", "pose")}
    return flips, {k: float(mean(v)) for k, v in parts.items()}


def angular(rows, lookup, stage):
    power = fsum(site[0] for p, _ in rows for site in lookup[p])
    gains = {}
    for arm in ARMS:
        # Curves are global-frame tensor residuals reconstructed by the previous checker.
        loss = fsum(site[3][angle] for p, state in rows
                    for site, angle in zip(lookup[p], selected(state, arm, stage)["phase"],
                                           strict=True))
        gains[arm] = 1 - loss / power
    return gains


def panel(rows, reference, arm, stage):
    def energy(state):
        t = selected(state, arm, stage)
        value = state["background"][arm] + t["clash"] + t["interaction"]
        if not isclose(value, t["score"], abs_tol=1e-9, rel_tol=1e-12):
            raise ValueError("inconsistent energy components")
        return value

    scores = [energy(state) for _, state in rows]
    baseline = energy(reference)
    crowd = [s["steric_base"] + selected(s, arm, stage)["clash"] for _, s in rows]
    # Orient each distinct-RMSD pair once, from smaller error to larger error.
    error = np.array([rmsd for rmsd, _ in rows])
    better, worse = np.nonzero(error[:, None] < error[None, :])
    delta = np.subtract.outer(scores, scores)[better, worse]
    concordant = np.count_nonzero(delta < 0) + .5 * np.count_nonzero(delta == 0)
    return dict(rank=1 + sum(x <= baseline for x in scores),
                z=(baseline - mean(scores)) / pstdev(scores),
                index=scores.index(min(scores)), median_steric=median(crowd),
                agreement=concordant / len(delta))


def summarize(raw, labels, lookup):
    observed = raw["observed"]
    flips, attribution = geometry(observed)
    out = dict(flips=flips, attribution=attribution)
    pools = {"measured": [(p, bank["M"]) for p, bank in observed.items()],
             "rebuilt": [(p, bank["LAO"]) for p, bank in observed.items()],
             "blind": [], "kink": []}
    banks = defaultdict(list)
    for row, label in zip(raw["candidates"], labels, strict=True):
        if row["torsion_sha256"] != label["torsion_sha256"]:
            raise ValueError("panel order mismatch")
        p, kind = label["target"], label["kind"]
        state = row["variants"]["M"]
        pools[kind].append((p, state))
        banks[kind, p].append((label["rmsd_ang"], state))
    for stage in ("cut", "end"):
        gains = {kind: angular(rows, lookup, stage) for kind, rows in pools.items()}
        panels = {"blind": {}, "kink": {}}
        for (kind, p), rows in banks.items():
            panels[kind][p] = {a: panel(rows, observed[p]["LAO"], a, stage) for a in ARMS}
        out[stage] = dict(gains=gains, panels=panels)
    return out


def readout(folder):
    with gzip.open(folder/"predictions.json.gz", "rt") as stream:
        raw = json.load(stream)
    labels = json.loads((OLD/"panel.json").read_bytes())["rows"]
    return summarize(raw, labels, axis_records())


if __name__ == "__main__":
    print(json.dumps(readout(Path(sys.argv[1])), allow_nan=False, sort_keys=True))

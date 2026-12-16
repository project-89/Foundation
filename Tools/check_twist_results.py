"""Independent post-run ranking from sealed trial scores and final coordinates."""
from collections import defaultdict
import gzip
import json
from pathlib import Path
from statistics import mean, pstdev
import sys

import numpy as np

from check_elastic_results import OLD, measured

# Archive order (rotor_panel.PIDS), kept here to avoid importing the predictor.
PIDS = ("1le1", "1l2y", "1fsd", "1vii", "1crn", "1pgb")


def ca_rmsd(bb, native):
    """Horn's unit quaternion fit allows translation and proper rotations only."""
    x = np.asarray(bb)[:, 1]
    x = x - x.mean(axis=0)
    y = native[:, 1] - native[:, 1].mean(axis=0)
    cov = x.T @ y
    skew = cov - cov.T
    horn = np.empty((4, 4))
    horn[0, 0] = cov.trace()
    horn[0, 1:] = horn[1:, 0] = skew[1, 2], skew[2, 0], skew[0, 1]
    horn[1:, 1:] = cov + cov.T - cov.trace() * np.eye(3)
    q = np.linalg.eigh(horn)[1][:, -1]
    # Rotate directly to avoid subtracting two large energies for a close fit.
    rotated = x + 2 * np.cross(q[1:], q[0] * x + np.cross(q[1:], x))
    return float(np.linalg.norm(rotated - y) / np.sqrt(len(y)))


def panel(rows, probe, native, arm, stage):
    def pick(row):
        return min(row["arms"][arm], key=lambda trial: trial[stage])

    trials = [pick(row) for _, row in rows]
    scores = [t[stage] for t in trials]
    reference = pick(probe)[stage]
    errors = [ca_rmsd(t["bb"], native) for t in trials]
    generators = np.array([name for name, _ in rows])
    winner = scores.index(min(scores))
    wins = 0
    for name in np.unique(generators):
        members = np.flatnonzero(generators == name)
        chosen = min(members, key=scores.__getitem__)
        wins += errors[chosen] == min(errors[i] for i in members)

    # Orient each eligible pair once, with the nearer structure first.
    near, far = np.nonzero(np.less.outer(errors, errors))
    values = np.asarray(scores)
    credit = (values[near] < values[far]) + .5 * (values[near] == values[far])
    same = generators[near] == generators[far]

    def agreement(points):
        return float(points.mean()) if points.size else None

    return dict(index=winner, rank=1 + sum(s <= reference for s in scores),
                z=(reference - mean(scores)) / pstdev(scores),
                rmsd=errors[winner], closest=min(errors),
                within=agreement(credit[same]), across=agreement(credit[~same]),
                agreement=agreement(credit), generator_wins=wins,
                exact=int(errors[winner] == min(errors)))


def readout(folder: Path):
    def load(name):
        with gzip.open(folder / name, "rt") as stream:
            return json.load(stream)["rows"]

    labels = json.loads((OLD / "panel.json").read_bytes())["rows"]
    groups = defaultdict(list)
    for label, row in zip(labels, load("candidates.json.gz"), strict=True):
        groups[label["kind"], label["target"]].append((label["generator"], row))
    probes = dict(zip(PIDS, load("probes.json.gz"), strict=True))
    native = {pid: measured(pid)[1] for pid in PIDS}
    result = {}
    for stage in ("eq", "matched"):
        result[stage] = {}
        for arm in probes[PIDS[0]]["arms"]:
            banks = {"blind": {}, "kink": {}}
            for (bank, pid), rows in groups.items():
                banks[bank][pid] = panel(rows, probes[pid], native[pid], arm, stage)
            result[stage][arm] = banks
    return result


if __name__ == "__main__":
    print(json.dumps(readout(Path(sys.argv[1])), allow_nan=False, sort_keys=True))

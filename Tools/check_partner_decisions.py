"""Independent decision recount and diagnostics on stored paths. Never runs the plant."""
import gzip
import json
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"experiments/lm_core/nursery_gate_v0/v03"))
from canon_metrics import compute_all_canon_metrics

EPS = 1e-9
COST = np.log(np.i0(2.2))+.65*np.sin(7*np.pi/12)**2


def cap(row, b):
    angles = np.array([0., row[0], *(np.pi/2+row[1:5])])
    mat = np.zeros((6, 6))
    mat[0, 1] = row[5]
    mat[1, 2] = .8*row[6]
    for j in range(3):
        mat[1, 3+j] = row[7+j]*b[j]
        mat[2, 3+j] = (4/3)*row[10+j]
    mat = mat + mat.T
    return compute_all_canon_metrics(angles, np.ones(6), mat, mat>0).C


def recount(a, worlds):
    out = []
    endpoints = []
    for branches, world in zip(a, worlds, strict=True):
        b = world["b"]
        initial = np.array([0.]*5+[2.2]+[world["seed"]]*4+[2.2]*3)
        first = cap(initial, b)
        stay = cap(branches[0, -1], b)
        row = [0.]
        final = [stay/first]
        for path in branches[1:]:
            new, earlier = cap(path[-1], b), cap(path[-2], b)
            row.append(min((new-max(first, stay, earlier))/first,
                           (path[-1, -1]-branches[0, -1, -1])/COST))
            final.append(new/first)
        out.append(row)
        endpoints.append(final)
    return np.array(out), np.array(endpoints)


def check(folder):
    def read(name):
        with gzip.open(folder/(name+".json.gz")) as f:
            return json.load(f)
    sim, sealed = read("paths"), read("forecasts")
    report = json.loads((folder/"results.json").read_text())
    truth, end = recount(np.array(sim["active"])[:, :, [24, 48]], sim["worlds"])
    arm = sealed["arms"]["primary"]
    model, _ = recount(np.asarray(arm["states"]), sim["worlds"])
    chosen = np.argmax(model >= model.max(axis=1, keepdims=True)-EPS, axis=1)
    if not np.array_equal(chosen, arm["action"]):
        raise ValueError("choice")
    top = np.max(truth, axis=1)
    got = truth[np.arange(len(chosen)), chosen]
    best = (top-got <= EPS)
    challenge = (truth > EPS).sum(axis=1) >= 2
    expected = report["actions"]["primary"]
    if not (report["opportunity"] == sum(top > EPS) and report["competing"] == sum(challenge)
            and expected["correct"] == sum(best) and expected["harmful"] == sum(got < -EPS)
            and expected["profitable"] == sum(got > EPS)
            and expected["best_in_competition"] == sum(best & challenge)
            and abs(expected["regret"] - (top-got).mean()) < 1e-10):
        raise ValueError("recount")
    print("Independent recount verified", int(best.sum()), "best decisions in", len(best))
    if np.any(chosen):
        print("Selected C / initial C on openings", end[np.arange(len(chosen)), chosen][chosen>0].mean())
    print("All choices above starting C", int(sum(end[np.arange(len(chosen)), chosen] > 1+EPS)))
    return truth, model, end


if __name__ == "__main__":
    check(Path(sys.argv[1]))

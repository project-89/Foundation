"""POST-RUN PROBE (unregistered, creditless, dev seeds 101-103): are module meta-oscillators becoming addresses?

For modular-herm (and dense-herm with the same index groups as the matched reading), train A then B exactly as
the Gate does, and at pre / after A / after B settle held-out noisy masked presentations of all 12 cues. Decode
(nearest centroid, even/odd split) (i) the 12-way cue identity and (ii) the 4-way outcome class from
  META: the 4 module resultant phasors, rotated so module 0 sits at phase 0 (global-phase invariant)
  OUT:  the 16 output phasors, rotated so output 0 sits at phase 0.
Chance: cue 1/12 = 0.083, outcome 0.25. Roles: native, shuffled, frozen.
"""
import json
import multiprocessing as mp
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(1, os.path.dirname(HERE))

import numpy as np  # noqa: E402

from gate import ROLES, make_body, make_learner, train_block  # noqa: E402
from organism import L, Organism  # noqa: E402
from world import make_world  # noqa: E402

REPS = 24


def feats(org, world, seed, tag):
    rng = np.random.default_rng([seed, 51, tag])
    dyn = np.random.default_rng([seed, 52, tag])
    Xm, Xo, yc, yo = [], [], [], []
    for c in range(12):
        n, m = world.present(c, rng, REPS)
        th = org.settle(n, m, rng=dyn)
        z = np.exp(1j * th[:, 32:64]).reshape(-1, 4, 8).mean(axis=2)
        rel = z * np.exp(-1j * np.angle(z[:, :1]))
        Xm.append(np.concatenate([rel.real, rel.imag], axis=1))
        zl = np.exp(1j * th[:, L])
        rl = zl * np.exp(-1j * np.angle(zl[:, :1]))
        Xo.append(np.concatenate([rl.real, rl.imag], axis=1))
        yc += [c] * REPS
        yo += [world.rule[c]] * REPS
    return np.concatenate(Xm), np.concatenate(Xo), np.array(yc), np.array(yo)


def ncc(X, y):
    tr = np.arange(len(y)) % 2 == 0
    cs = sorted(set(y))
    cent = np.array([X[tr & (y == c)].mean(0) for c in cs])
    d = ((X[~tr][:, None, :] - cent[None]) ** 2).sum(-1)
    return float(np.mean(np.array(cs)[d.argmin(1)] == y[~tr]))


def job(args):
    body_name, role, seed = args
    world = make_world(seed)
    learner = make_learner(role, 0.05)
    org = Organism.grow(make_body(body_name, 0.1), structure_seed=[seed, 101], rng_seed=[seed, 202, ROLES.index(role)])
    rng = np.random.default_rng([seed, 7])
    out = {"body": body_name, "role": role, "seed": seed}

    def read(label, tag):
        Xm, Xo, yc, yo = feats(org, world, seed, tag)
        out[label] = {"meta_cue": ncc(Xm, yc), "meta_outcome": ncc(Xm, yo),
                      "out_cue": ncc(Xo, yc), "out_outcome": ncc(Xo, yo)}

    read("pre", 0)
    train_block(learner, org, world, "A", rng, 96)
    read("after_A", 1)
    train_block(learner, org, world, "B", rng, 96)
    read("after_B", 2)
    return out


if __name__ == "__main__":
    jobs = [(b, r, s) for s in (101, 102, 103) for b in ("modular-herm", "dense-herm") for r in ROLES]
    with mp.get_context("spawn").Pool(int(sys.argv[2]) if len(sys.argv) > 2 else 4) as pool:
        rows = pool.map(job, jobs)
    json.dump(rows, open(sys.argv[1], "w"), indent=1)
    for b in ("modular-herm", "dense-herm"):
        for r in ROLES:
            rs = [x for x in rows if x["body"] == b and x["role"] == r]
            line = []
            for lab in ("pre", "after_A", "after_B"):
                mc = np.mean([x[lab]["meta_cue"] for x in rs]); mo = np.mean([x[lab]["meta_outcome"] for x in rs])
                oc = np.mean([x[lab]["out_cue"] for x in rs]); oo = np.mean([x[lab]["out_outcome"] for x in rs])
                line.append(f"{lab}: meta cue {mc:.2f} out {mo:.2f} | L cue {oc:.2f} out {oo:.2f}")
            print(f"{b:13s} {r:8s} " + " || ".join(line))

#!/usr/bin/env python3
"""d231: overtones on the living substrate. Run continuously with its couplings as grown (no learning), does the W1
organism keep decodable information about past inputs, for how long, and where (sensory P or hidden H)?

Protocol (per organism; B trials in parallel, each with its own presentation noise and thermal noise):
  200 free steps, then the input sequence. An input is a W1 presentation (von Mises kappa 4, 1/3 of sites masked)
  clamped for 200 steps; inputs are separated by 100 free steps. The later shared input Y is clamped on ALL 16 sites,
  so it overwrites every sensory unit; then the substrate runs free and is read at delays 0, 100, 300, 1000, 3000 steps.
Tasks
  T1 last input     X (one of 4 cues), then the free run; decode X                            chance 0.25
  T2 earlier input  X (one of 4 cues), then Y; decode X                                       chance 0.25
  T3 order          (A then B) or (B then A), then Y; decode the order                        chance 0.50
Readouts: ridge classifiers on global-phase-invariant features (living_substrate.features) of the hidden units H
(amplitude, phase, both), the sensory units P, or all units; 5-fold cross-validation over trials, the ridge strength
chosen by inner 3-fold CV on each training fold.
Controls: 'reset' re-initializes the state just before Y (T2, T3) or just before the free run (T1), removing all
history; 'shuffled' permutes the labels. Both must sit at chance.
Bodies: W1 (bistable sextic hidden, the canon); mono (the old minimal-scaffold body: monostable hidden, init_ph 1.0);
osc (supercritical hidden, mu_h +0.5); W1+omega (W1 plus a detuning omega ~ N(0, 0.5) on every unit: non-gradient).
Declared reading, fixed before the first run: an OVERTONE is H-only (both) decoding of the earlier input X in T2 at a
delay >= 300 steps after Y that beats chance by >= 0.10 and the reset control by >= 0.10 on at least 6 of 8 organisms
(75%). In T1, delay 0 is 100 steps after the input's release (the gap); in T2 and T3 it is the release of Y.
d231b (declared after d231, which used the organism's input regime: clamp 6.0 held 200 steps, and found the hidden
readout mirroring the sensory one) repeats the protocol with gentler inputs (--clamp, --inp) under the same reading,
and adds the dissociation control 'p_reset': only the sensory units are re-drawn after the last input, so an overtone
held by the hidden units themselves must survive it (decoding from H with H's own phase reference, 'H_own', above
chance by >= 0.10 under p_reset). Note on bodies: with lam 1.0 the 'osc' body's hidden units are held near the W1
amplitudes by inhibition (mean |w_H| 0.317 vs 0.307), so osc vs W1 does not isolate the hidden units' own dynamics.
usage: probe_d231_overtones.py [--seeds 101..108] [--per-class 128] [--workers 2] [--clamp 6.0] [--inp 200] [--out DIR]
"""

from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "VECLIB_MAXIMUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import argparse  # noqa: E402
import json  # noqa: E402
import multiprocessing as mp  # noqa: E402
import sys  # noqa: E402
import time  # noqa: E402

import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path[:0] = [HERE, ROOT]

from living_substrate import LivingSubstrate, features  # noqa: E402
from test_minimal_scaffold import code_version  # noqa: E402
from w1.organism_w1 import init_state  # noqa: E402
from minimal_scaffold import W1_BODY  # noqa: E402
from w1.organism_w1 import Body, Organism, Physics  # noqa: E402
from world1 import make_bandit_world  # noqa: E402

WARM, INP, GAP = 200, 200, 100
DELAYS = (0, 100, 300, 1000, 3000)
BODIES = {"W1": {}, "mono": dict(g_h=-1.0, s6_h=0.0, init_ph=1.0), "osc": dict(mu_h=0.5, g_h=-1.0, s6_h=0.0),
          "W1+omega": {}}
FEATS = {"H": (slice(32, 64), "both", "P"), "H_own": (slice(32, 64), "both", "own"),
         "H_amp": (slice(32, 64), "amp", "P"), "H_phase": (slice(32, 64), "phase", "P"),
         "P": (slice(0, 16), "both", "P"), "all": (slice(None), "both", "P")}
CONTROL_FEATS = ("H", "H_own", "all")
OUT_DEFAULT = os.path.join(ROOT, "v09", "artifacts", "v014_dev", "d231_overtones")


# ---------------------------------------------------------------- readout
def _fit(X, y, n_cls, lam):
    mu, sd = X.mean(0), X.std(0) + 1e-9
    Z = (X - mu) / sd
    Y = np.eye(n_cls)[y]
    ym = Y.mean(0)
    W = np.linalg.solve(Z.T @ Z + lam * np.eye(Z.shape[1]), Z.T @ (Y - ym))
    return mu, sd, W, ym


def _predict(model, X):
    mu, sd, W, ym = model
    return np.argmax(((X - mu) / sd) @ W + ym, axis=1)


def _splits(n, k, rng):
    return np.array_split(rng.permutation(n), k)


def cv_accuracy(X, y, n_cls, rng, folds=5, lambdas=(0.1, 1.0, 10.0, 100.0, 1000.0)):
    correct = 0
    for te in _splits(len(y), folds, rng):
        tr = np.setdiff1d(np.arange(len(y)), te)
        best, best_lam = -1.0, lambdas[0]
        for lam in lambdas:
            acc = 0
            for ite in _splits(len(tr), 3, rng):
                itr = np.setdiff1d(np.arange(len(tr)), ite)
                acc += (_predict(_fit(X[tr[itr]], y[tr[itr]], n_cls, lam), X[tr[ite]]) == y[tr[ite]]).sum()
            if acc > best:
                best, best_lam = acc, lam
        correct += (_predict(_fit(X[tr], y[tr], n_cls, best_lam), X[te]) == y[te]).sum()
    return correct / len(y)


# ---------------------------------------------------------------- simulation
def present(world, cue_ids, rng, full):
    xs, ms = zip(*(world.present(int(c), rng, 1) for c in cue_ids))
    m = np.concatenate(ms)
    return np.concatenate(xs), (np.ones_like(m) if full else m)


def simulate(seed, body, task, control, per_class, clamp=6.0, inp=INP):
    """States (B, N) at each delay after the last input, and the labels. clamp: the input drive strength (the organism's
    Physics.clamp_strength, 6.0 by default); inp: steps each input is held."""
    org = Organism.grow(Body(**{**W1_BODY, **BODIES[body]}), [seed, 101], [seed, 202], phys=Physics(clamp_strength=clamp))
    omega = np.random.default_rng([seed, 41]).normal(0.0, 0.5, org.N) if body == "W1+omega" else None
    world = make_bandit_world(seed)
    X4, A, B_, Y = world.cues("A")[:4], world.cues("A")[4], world.cues("A")[5], world.cues("B")[0]
    n_cls = 2 if task == "T3" else 4
    labels = np.repeat(np.arange(n_cls), per_class)
    prng = np.random.default_rng([seed, 11, ord(task[1])])
    sub = LivingSubstrate.start(org, len(labels), rng=np.random.default_rng([seed, 12]), omega=omega)
    dyn = np.random.default_rng([seed, 13, ord(task[1])])
    sub.run(WARM, rng=dyn)
    if task == "T3":
        firsts = np.where(labels == 0, A, B_)
        seconds = np.where(labels == 0, B_, A)
        for ids in (firsts, seconds):
            sub.run(inp, *present(world, ids, prng, False), rng=dyn)
            sub.run(GAP, rng=dyn)
    else:
        sub.run(inp, *present(world, np.array(X4)[labels], prng, False), rng=dyn)
        sub.run(GAP, rng=dyn)
    if control == "reset":
        sub.reset(np.random.default_rng([seed, 14]))
    if task in ("T2", "T3"):
        sub.run(inp, *present(world, np.full(len(labels), Y), prng, True), rng=dyn)
    if control == "p_reset":
        sub.w[:, 0:16] = init_state(np.random.default_rng([seed, 15]), len(labels), 16)
    states, t = {}, 0
    for d in DELAYS:
        sub.run(d - t, rng=dyn)
        t = d
        states[d] = sub.w.copy()
    return states, labels, n_cls


def run_job(job):
    seed, body, per_class, clamp, inp, code = job
    t0 = time.time()
    out = {"seed": seed, "body": body, "clamp": clamp, "inp": inp, "code": code}
    for task in ("T1", "T2", "T3"):
        for control in ("native", "reset", "p_reset"):
            states, y, n_cls = simulate(seed, body, task, control, per_class, clamp, inp)
            for d, w in states.items():
                folds = lambda: np.random.default_rng([seed, 99, ord(task[1]), d])  # noqa: E731  same folds everywhere
                for fname, (units, kind, ref) in FEATS.items():
                    if control != "native" and fname not in CONTROL_FEATS:
                        continue
                    out[f"{task}|{control}|{fname}|{d}"] = cv_accuracy(features(w, units, kind, ref), y, n_cls, folds())
                if control == "native":
                    perm = np.random.default_rng([seed, 98, ord(task[1]), d]).permutation(y)
                    out[f"{task}|shuffled|all|{d}"] = cv_accuracy(features(w), perm, n_cls, folds())
    out["seconds"] = round(time.time() - t0, 1)
    return out


def overtone(r, chance=0.25, delays=DELAYS, with_p_reset=False):
    """The declared reading for one organism: H-only T2 beats chance and the reset control by >= 0.10 at some delay
    >= 300; with_p_reset (d231b) also requires the hidden units' own readout to survive re-drawing P (>= chance + 0.10)."""
    for d in delays:
        if d < 300:
            continue
        ok = r[f"T2|native|H|{d}"] - max(chance, r[f"T2|reset|H|{d}"]) >= 0.10
        if with_p_reset:
            ok = ok and r[f"T2|p_reset|H_own|{d}"] >= chance + 0.10
        if ok:
            return True
    return False


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", default=",".join(str(s) for s in range(101, 109)))
    ap.add_argument("--bodies", default=",".join(BODIES))
    ap.add_argument("--per-class", type=int, default=128)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--clamp", type=float, default=6.0, help="input drive strength (organism default 6.0)")
    ap.add_argument("--inp", type=int, default=INP, help="steps each input is held")
    ap.add_argument("--out", default=OUT_DEFAULT)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    seeds, bodies = [int(s) for s in a.seeds.split(",")], a.bodies.split(",")
    code = code_version()
    print("code:", code, flush=True)
    jobs = [(s, b, a.per_class, a.clamp, a.inp, code) for b in bodies for s in seeds]
    results = []
    with mp.get_context("spawn").Pool(min(a.workers, 8, len(jobs))) as pool:
        for r in pool.imap_unordered(run_job, jobs):
            results.append(r)
            with open(os.path.join(a.out, f"{r['body']}_{r['seed']}.json"), "w") as f:
                json.dump(r, f, indent=1)
            print(f"done {r['body']:9s} {r['seed']} ({r['seconds']}s)", flush=True)
    for body in bodies:
        rows = [r for r in results if r["body"] == body]
        print(f"\n## {body} ({len(rows)} organisms): mean accuracy over organisms, by delay {DELAYS}")
        for task in ("T1", "T2", "T3"):
            for cond, fname in (("native", "H"), ("native", "H_own"), ("native", "H_amp"), ("native", "H_phase"),
                                ("native", "P"), ("native", "all"), ("reset", "H"), ("reset", "all"),
                                ("p_reset", "H"), ("p_reset", "H_own"), ("shuffled", "all")):
                v = [np.mean([r[f"{task}|{cond}|{fname}|{d}"] for r in rows]) for d in DELAYS]
                print(f"  {task} {cond:8s} {fname:7s} " + " ".join(f"{x:.3f}" for x in v))
        need = int(np.ceil(0.75 * len(rows)))
        h1 = sum(overtone(r) for r in rows)
        h2 = sum(overtone(r, with_p_reset=True) for r in rows)
        print(f"  OVERTONE d231 reading: {h1}/{len(rows)} organisms -> {'YES' if h1 >= need else 'no'}")
        print(f"  OVERTONE d231b reading (held by H: survives p_reset): {h2}/{len(rows)} -> {'YES' if h2 >= need else 'no'}")


if __name__ == "__main__":
    main()

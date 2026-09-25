#!/usr/bin/env python3
"""Nursery Growth Gate, milestone 1 (R1-R4) on organism v0. Development run: creditless.

Thresholds are the 2026-09-25 defaults in NURSERY_GROWTH_GATE_SCOPED_v0.md (all seeds must pass):
  R2 acc >= 0.70 on held-out noisy cues and >= +0.20 over frozen and outcome-shuffled
  R3 >= 90% of the post-learning gain retained through delay + kill-and-restart (+ exact answers)
  R4 B meets R2's absolute bar and A keeps >= 80% of its gain (forgetting normalized by learning)
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import tempfile
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from learners import EPOracle, EPShared, EPShuffled, Frozen, Scaffold  # noqa: E402
from organism import L, Organism, langevin, wrap  # noqa: E402
from world import make_world  # noqa: E402

CHANCE = 0.25
EPISODES_PER_CUE = 16
EVAL_REPS = 24
DELAY_STEPS = 2000


def evaluate(learner, org, world, which, eval_seed, reps=EVAL_REPS):
    rng = np.random.default_rng([eval_seed, 0 if which == "A" else 1])
    dyn = np.random.default_rng([eval_seed, 2, 0 if which == "A" else 1])  # shared dynamics noise
    correct, answers = 0, []
    for cue in world.cues(which):
        noisy, mask = world.present(cue, rng, reps)
        got = learner.respond(org, cue, noisy, mask, world, rng=dyn)
        answers.extend(int(a) for a in got)
        correct += int((got == world.rule[cue]).sum())
    return correct / (reps * len(world.cues(which))), answers


def train(learner, org, world, which, rng):
    order = [c for c in world.cues(which) for _ in range(EPISODES_PER_CUE)]
    rng.shuffle(order)
    for cue in order:
        noisy, mask = world.present(cue, rng, 1)
        learner.episode(org, cue, noisy, mask, world.consequence(cue), world)


def r1_probe(learner, org, world, rng):
    """Adaptation: does the settled OUTPUT slot carry cue identity? Nearest-centroid probe vs shuffled."""
    feats, labels = [], []
    for cue in world.cues("A"):
        noisy, mask = world.present(cue, rng, 16)
        K = learner.coupling(org, cue) if hasattr(learner, "coupling") else org.K
        th = org.settle(noisy, mask, K)[:, L]
        feats.append(np.concatenate([np.cos(th), np.sin(th)], axis=1)); labels += [cue] * 16
    X, y = np.concatenate(feats), np.array(labels)

    def acc(yy):
        tr = np.arange(len(yy)) % 2 == 0
        cents = {c: X[tr & (yy == c)].mean(0) for c in set(yy[tr])}
        cs = list(cents)
        pred = [cs[int(np.argmin([np.sum((x - cents[c]) ** 2) for c in cs]))] for x in X[~tr]]
        return float(np.mean(np.array(pred) == yy[~tr]))
    return acc(y), acc(rng.permutation(y))


def run_arm(make_learner, seed, eval_seed):
    world = make_world(seed)
    learner = make_learner()
    org = Organism(rng=np.random.default_rng([seed, sum(learner.name.encode())]))
    rng = np.random.default_rng([seed, 7])
    out = {"arm": learner.name, "seed": seed, "native": learner.native}
    t0 = time.time()
    pre_ckpt = org.checkpoint_bytes()
    # R1 after one pass over A
    one = [c for c in world.cues("A")]
    for cue in one:
        noisy, mask = world.present(cue, rng, 1)
        learner.episode(org, cue, noisy, mask, world.consequence(cue), world)
    if learner.native:
        out["R1_probe"], out["R1_null"] = r1_probe(learner, org, world, np.random.default_rng([seed, 9]))
    # R2: learn A
    train(learner, org, world, "A", rng)
    out["A_after_A"], ans_learned = evaluate(learner, org, world, "A", eval_seed)
    # R3: delay (unclamped noisy dynamics; plasticity is episode-gated), checkpoint, restart elsewhere
    if learner.native:
        theta0 = wrap(org.rng.standard_normal((1, 32)))
        langevin(theta0, org.K, org.rng, DELAY_STEPS, org.phys)
        out["A_after_delay"], ans_delay = evaluate(learner, org, world, "A", eval_seed)
        raw = org.checkpoint_bytes()
        in_proc = Organism.from_checkpoint(raw)
        out["A_restart_inproc"], ans_in = evaluate(learner, in_proc, world, "A", eval_seed)
        with tempfile.NamedTemporaryFile(suffix=".ckpt", delete=False) as fh:
            fh.write(raw)
        cmd = [sys.executable, os.path.abspath(__file__), "--eval-checkpoint", fh.name, "--seed", str(seed),
               "--eval-seed", str(eval_seed), "--arm", learner.name]
        res = json.loads(subprocess.run(cmd, capture_output=True, text=True, check=True).stdout)
        os.unlink(fh.name)
        out["A_restart_process"] = res["acc"]
        out["restart_answers_exact"] = (res["answers"] == ans_in)
        out["restart_semantic_ok"] = (res["answers"] == ans_delay)  # restored memory answers exactly as pre-kill
        out["checkpoint_sha256"] = res["sha256"]
        pre = Organism.from_checkpoint(pre_ckpt)
        out["A_restart_pre_learning"], _ = evaluate(learner, pre, world, "A", eval_seed)
    # R4: learn B, retest both
    train(learner, org, world, "B", rng)
    out["B_after_B"], _ = evaluate(learner, org, world, "B", eval_seed)
    out["A_after_B"], _ = evaluate(learner, org, world, "A", eval_seed)
    out["seconds"] = round(time.time() - t0, 1)
    return out


ARMS = {"L-EP-shared": EPShared, "L-EP-oracle(diagnostic)": EPOracle, "control:outcome-shuffled": EPShuffled,
        "control:plasticity-frozen": Frozen, "L-scaffold(digital)": Scaffold}


def verdicts(rows):
    by = {}
    for r in rows:
        by.setdefault(r["seed"], {})[r["arm"]] = r
    report = {}
    for arm in ARMS:
        per_seed = []
        for seed, arms in sorted(by.items()):
            r, fz, sh = arms[arm], arms["control:plasticity-frozen"], arms["control:outcome-shuffled"]
            gainA = r["A_after_A"] - CHANCE
            ok2 = r["A_after_A"] >= 0.70 and r["A_after_A"] - max(fz["A_after_A"], sh["A_after_A"]) >= 0.20
            ok3 = None
            if r["native"]:
                ok3 = bool(gainA > 0 and (r["A_restart_process"] - CHANCE) >= 0.9 * gainA and r["restart_answers_exact"] and r["restart_semantic_ok"])
            ok4 = bool(r["B_after_B"] >= 0.70 and gainA > 0 and (r["A_after_B"] - CHANCE) >= 0.8 * gainA)
            per_seed.append({"seed": seed, "R2": ok2, "R3": ok3, "R4": ok4,
                             "A": r["A_after_A"], "A_restart": r.get("A_restart_process"),
                             "B": r["B_after_B"], "A_after_B": r["A_after_B"],
                             "R1": (r.get("R1_probe"), r.get("R1_null"))})
        report[arm] = {"per_seed": per_seed,
                       "R2_all": all(p["R2"] for p in per_seed),
                       "R3_all": None if per_seed[0]["R3"] is None else all(p["R3"] for p in per_seed),
                       "R4_all": all(p["R4"] for p in per_seed)}
    return report


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, default=5)
    ap.add_argument("--eval-seed", type=int, default=424242)
    ap.add_argument("--out", default="")
    ap.add_argument("--eval-checkpoint", default="")
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--arm", default="L-EP-shared")
    a = ap.parse_args()
    if a.eval_checkpoint:  # restarted-process evaluation
        raw = open(a.eval_checkpoint, "rb").read()
        org = Organism.from_checkpoint(raw)
        acc, answers = evaluate(ARMS[a.arm](), org, make_world(a.seed), "A", a.eval_seed)
        print(json.dumps({"acc": acc, "answers": answers, "sha256": org.checkpoint_sha256()}))
        return
    rows = []
    for seed in range(1, a.seeds + 1):
        for name, cls in ARMS.items():
            row = run_arm(cls, seed, a.eval_seed)
            rows.append(row)
            print(json.dumps(row), flush=True)
    rep = verdicts(rows)
    print(json.dumps({k: {kk: vv for kk, vv in v.items() if kk != "per_seed"} for k, v in rep.items()}, indent=1))
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        json.dump({"rows": rows, "verdicts": rep}, open(a.out, "w"), indent=1)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""World W1 Gate harness (GATE_SCOPED_v0.md rungs R2, R4, R5, R6 plus the capacity ladder and compositional
generalization; see ../world1.py and ../DESIGN_W1_DRAFT.md).

Arms
  v06-organ       CANDIDATE: the triadic binding organ T alone (organism_w1.py; the v0.5 hidden population reduced to one
                  silenced unit pair), learner RewardSegEP with vigilance 0 (nothing to search).
  v06-bind        reference: the v0.5 body (16 registers) plus the organ, same learner with register search.
  v05-reward      reference: the v0.5 body without the organ, same learner (what v0.5 does on W1).
  kv-equal-bytes  KVReward at the CANDIDATE's plastic bytes (every structural bond plus T).
  reservoir       ReservoirReward (random complex features, REINFORCE softmax policy).
Roles: native; shuffled (reward drawn independently of the action with the chance rate 0.25, from a dedicated RNG);
frozen (no plasticity).

Suites (each on a FRESH organism of the job's arm, role and seed)
  bandit  A (6 cues) -> eval -> B (6 cues) -> eval A, B (R2, R4). Then R5 REVISION (native and frozen): one A cue's
          rewarded action changes; that cue alone is presented REVISE_EPISODES times; eval all cues under the new
          world; then an idle delay and an in-process byte-exact restore, and the changed cue is re-evaluated
          (resurrection check).
  ladder  A of 12 and of 24 cues (R2 at larger set sizes; nested pools, so A6 is a subset of A12 of A24).
  G1, G2  train on the 10 training factor combinations, evaluate the 10 trained and the 6 HELD-OUT combinations.
  chain   (native only) R6: organism CHAIN learns A' (x -> o revealed on L) then B' (o as a cue -> rewarded action);
          organisms A_ONLY and B_ONLY learn one phase each. All three are scored on x -> a(o(x)), never trained.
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

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]

import numpy as np  # noqa: E402

import organism_w1 as ow  # noqa: E402
from baselines_w1 import KVReward, ReservoirReward  # noqa: E402
from learners_w1 import RewardSegEP  # noqa: E402
from world1 import make_bandit_world, make_chain_world, make_factor_world  # noqa: E402

EVAL_REPS = 24
EVAL_SEED = 424242
DELAY_STEPS = 2000
REVISE_EPISODES = 10
ROLES = ("native", "shuffled", "frozen")
BODY = dict(n_hidden=32, modules=16, mu_h=-0.2, g_h=1.0, s6_h=1.0, lam=1.0, init_ph=0.3)
LEARNER = dict(eta=0.05, nu=1.0, reps=4, eta_T=0.002, kappa_T=0.04, rho=0.5, rho_T=0.0, commit_streak=6, vigilance=0.5, max_resets=8)
T_CAP = 0.5
ARMS = {
    "v06-organ": dict(kind="osc", triad=True, roles=ROLES, candidate=True,
                      body=dict(n_hidden=2, modules=1, mu_h=-5.0, init_ph=0.0),
                      learner=dict(vigilance=0.0)),   # the organ alone: one silenced register, so no register search
    "v06-bind": dict(kind="osc", triad=True, roles=("native",)),
    "v05-reward": dict(kind="osc", triad=False, roles=("native",)),
    "kv-equal-bytes": dict(kind="kv", roles=ROLES),
    "reservoir": dict(kind="res", roles=ROLES),
}
SUITES = ("bandit", "ladder", "G1", "G2", "chain")
KV_ENTRY_BYTES = 16 * 16 + 8
CFG = {"per_cue": 96}


def plastic_bytes(arm="v06-organ"):
    """The CANDIDATE's memory: every structural bond (16 bytes, complex128) plus the triadic organ."""
    a = ARMS[arm]
    org = ow.Organism.grow(ow.Body(**{**BODY, **a.get("body", {})}), [0, 101], [0], triad=a["triad"])
    return int(np.triu(org.mask, 1).sum()) * 16 + (org.T.size * 16 if org.T is not None else 0)


def plastic_bytes_strict(arm="v06-organ"):
    """Only the memory the learner can write: bonds touching the hidden population (P-H, H-L, H-H) plus T. The
    registered W1 run used plastic_bytes(), which also counted the never-written P-P and L-L bonds (ERRATA.md 2)."""
    a = ARMS[arm]
    org = ow.Organism.grow(ow.Body(**{**BODY, **a.get("body", {})}), [0, 101], [0], triad=a["triad"])
    touch = np.zeros_like(org.mask)
    touch[org.body.hidden, :] = True
    touch[:, org.body.hidden] = True
    return int(np.triu(org.mask & touch, 1).sum()) * 16 + (org.T.size * 16 if org.T is not None else 0)


def build(arm, role, seed, tag):
    a = ARMS[arm]
    rid = ROLES.index(role)
    if a["kind"] == "osc":
        org = ow.Organism.grow(ow.Body(**{**BODY, **a.get("body", {})}), [seed, 101], [seed, 202, rid, tag],
                               triad=a["triad"], t_cap=T_CAP)
        return org, RewardSegEP(frozen=(role == "frozen"), **{**LEARNER, **a.get("learner", {})})
    if a["kind"] == "kv":
        return None, KVReward(plastic_bytes_strict() // KV_ENTRY_BYTES, frozen=(role == "frozen"), seed=seed * 100 + rid * 10 + tag)
    return None, ReservoirReward(n_feat=BODY["n_hidden"], frozen=(role == "frozen"), seed=seed * 100 + rid * 10 + tag)


def evaluate(learner, org, world, which, key=0):
    rng = np.random.default_rng([EVAL_SEED, key])
    dyn = np.random.default_rng([EVAL_SEED, 2, key])
    cues, masks, truth, ids = [], [], [], []
    for c in world.cues(which):
        n, m = world.present(c, rng, EVAL_REPS)
        cues.append(n); masks.append(m); truth += [world.rule[c]] * EVAL_REPS; ids.append(c)
    got = np.asarray(learner.respond(org, None, np.concatenate(cues), np.concatenate(masks), world, rng=dyn))
    ok = got == np.array(truth)
    per = {int(c): float(ok[i * EVAL_REPS:(i + 1) * EVAL_REPS].mean()) for i, c in enumerate(ids)}
    return float(ok.mean()), per


def train(learner, org, world, cues, per_cue, rng, reward_rng, shuffled, observe=False):
    order = [c for c in cues for _ in range(per_cue)]
    rng.shuffle(order)
    wins = 0
    for c in order:
        n, m = world.present(c, rng, 1)
        if observe:
            learner.observe(org, c, n, m, world.consequence(c), world)
            continue
        fn = (lambda a: reward_rng.random() < 0.25) if shuffled else (lambda a, c=c: world.reward(c, a))
        _, r = learner.episode(org, c, n, m, world, fn)
        wins += int(r)
    return wins / max(len(order), 1)


def restore(learner, org):
    """Idle delay, then a byte-exact in-process restore of organism and learner state."""
    if org is None:
        return org
    ow.langevin(ow.init_state(org.rng, 1, org.N), org, org.rng, DELAY_STEPS)
    return ow.Organism.from_checkpoint(org.checkpoint_bytes())


def suite_bandit(arm, role, seed, per_cue):
    out = {}
    world = make_bandit_world(seed)
    org, lr = build(arm, role, seed, 0)
    rng, rr = np.random.default_rng([seed, 7]), np.random.default_rng([seed, 8])
    sh = role == "shuffled"
    out["A_pre"], _ = evaluate(lr, org, world, "A", 0)
    out["train_success_A"] = train(lr, org, world, world.cues("A"), per_cue, rng, rr, sh)
    out["A_after_A"], out["A_per_cue_after_A"] = evaluate(lr, org, world, "A", 0)
    out["B_pre"], _ = evaluate(lr, org, world, "B", 1)
    out["train_success_B"] = train(lr, org, world, world.cues("B"), per_cue, rng, rr, sh)
    out["B_after_B"], out["B_per_cue_after_B"] = evaluate(lr, org, world, "B", 1)
    out["A_after_B"], out["A_per_cue_after_B"] = evaluate(lr, org, world, "A", 0)
    if role == "shuffled":
        return out
    crng = np.random.default_rng([seed, 9])
    c_star = int(crng.choice(world.cues("A")))
    new_a = int((world.rule[c_star] + 1 + crng.integers(3)) % 4)
    w2 = world.revise(c_star, new_a)
    before = {**out["A_per_cue_after_B"], **out["B_per_cue_after_B"]}
    curve = []
    for k in range(REVISE_EPISODES):
        n, m = w2.present(c_star, rng, 1)
        _, r = lr.episode(org, c_star, n, m, w2, lambda a: w2.reward(c_star, a))
        curve.append(int(r))
    accA, perA = evaluate(lr, org, w2, "A", 0)
    accB, perB = evaluate(lr, org, w2, "B", 1)
    after = {**perA, **perB}
    others = [c for c in before if c != c_star]
    org2 = restore(lr, org)
    _, perA2 = evaluate(lr, org2, w2, "A", 0)
    out["revision"] = {"cue": c_star, "old_action": world.rule[c_star], "new_action": new_a,
                       "train_success_curve": curve, "changed_new_rule_acc": perA[c_star],
                       "others_mean_abs_change": float(np.mean([abs(after[c] - before[c]) for c in others])),
                       "changed_after_delay_restore": perA2[c_star],
                       "old_rule_after_delay_restore": None}
    old = world  # accuracy on the OLD rule for the changed cue after delay + restore (resurrection)
    _, perOld = evaluate(lr, org2, old, "A", 0)
    out["revision"]["old_rule_after_delay_restore"] = perOld[c_star]
    return out


def suite_ladder(arm, role, seed, per_cue):
    out = {}
    for size in (12, 24):
        world = make_bandit_world(seed, n_a=size)
        org, lr = build(arm, role, seed, size)
        rng, rr = np.random.default_rng([seed, 7, size]), np.random.default_rng([seed, 8, size])
        pre, _ = evaluate(lr, org, world, "A", 0)
        succ = train(lr, org, world, world.cues("A"), per_cue, rng, rr, role == "shuffled")
        acc, per = evaluate(lr, org, world, "A", 0)
        out[f"A{size}"] = {"pre": pre, "after": acc, "train_success": succ, "per_cue": per}
    return out


def suite_factor(arm, role, seed, per_cue, rule):
    world = make_factor_world(seed, rule)
    tag = 50 if rule == "G1" else 60
    org, lr = build(arm, role, seed, tag)
    rng, rr = np.random.default_rng([seed, 7, tag]), np.random.default_rng([seed, 8, tag])
    pre_tr, _ = evaluate(lr, org, world, "train", 0)
    pre_te, _ = evaluate(lr, org, world, "test", 1)
    succ = train(lr, org, world, world.cues("train"), per_cue, rng, rr, role == "shuffled")
    tr, ptr = evaluate(lr, org, world, "train", 0)
    te, pte = evaluate(lr, org, world, "test", 1)
    out = {"train_pre": pre_tr, "test_pre": pre_te, "train_after": tr, "test_after": te, "train_success": succ,
           "test_per_cue": pte}
    if org is not None and org.T is not None:
        out["T_absmean"] = float(np.abs(org.T).mean())
    return out


def suite_chain(arm, role, seed, per_cue):
    world = make_chain_world(seed)
    out = {}
    for variant in ("CHAIN", "A_ONLY", "B_ONLY"):
        tag = {"CHAIN": 70, "A_ONLY": 71, "B_ONLY": 72}[variant]
        org, lr = build(arm, role, seed, tag)
        rng, rr = np.random.default_rng([seed, 7, tag]), np.random.default_rng([seed, 8, tag])
        if variant in ("CHAIN", "A_ONLY") and ARMS[arm]["kind"] == "osc":
            train(lr, org, world, world.cues("x"), per_cue, rng, rr, False, observe=True)
        if variant in ("CHAIN", "B_ONLY"):
            train(lr, org, world, world.cues("o"), per_cue, rng, rr, False)
        acc_x, _ = evaluate(lr, org, world, "x", 0)
        acc_o, _ = evaluate(lr, org, world, "o", 1)
        out[variant] = {"chained_x_to_a": acc_x, "B_prime_o_to_a": acc_o}
    return out


def run_job(job):
    arm, role, seed, suites, per_cue = job
    t0 = time.time()
    row = {"arm": arm, "role": role, "seed": seed, "candidate": bool(ARMS[arm].get("candidate", False))}
    for s in suites:
        if s == "bandit":
            row["bandit"] = suite_bandit(arm, role, seed, per_cue)
        elif s == "ladder":
            row["ladder"] = suite_ladder(arm, role, seed, per_cue)
        elif s in ("G1", "G2"):
            row[s] = suite_factor(arm, role, seed, per_cue, s)
        elif s == "chain" and role == "native":
            row["chain"] = suite_chain(arm, role, seed, per_cue)
    return row, round(time.time() - t0, 1)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[1, 2, 3, 4, 5])
    ap.add_argument("--arms", nargs="+", default=list(ARMS))
    ap.add_argument("--roles", nargs="+", default=list(ROLES))
    ap.add_argument("--suites", nargs="+", default=list(SUITES))
    ap.add_argument("--per-cue", type=int, default=CFG["per_cue"])
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    jobs = [(arm, r, s, tuple(a.suites), a.per_cue) for s in a.seeds for arm in a.arms for r in ARMS[arm]["roles"]
            if r in a.roles]
    jobs.sort(key=lambda j: (ARMS[j[0]]["kind"] != "osc", j[1] == "frozen"))
    t0 = time.time()
    rows, timing = [], {}
    with mp.get_context("spawn").Pool(a.workers) as pool:
        for row, secs in pool.imap_unordered(run_job, jobs):
            rows.append(row)
            timing[f"{row['arm']}/{row['role']}/{row['seed']}"] = secs
            print(json.dumps({"done": f"{row['arm']}/{row['role']}/{row['seed']}", "secs": secs}), flush=True)
    rows.sort(key=lambda r: (r["seed"], list(ARMS).index(r["arm"]), ROLES.index(r["role"])))
    config = {"world": "W1", "organism": ow.VERSION, "arms": ARMS, "body": BODY, "learner": LEARNER, "t_cap": T_CAP,
              "seeds": a.seeds, "suites": a.suites, "per_cue": a.per_cue, "eval_reps": EVAL_REPS,
              "revise_episodes": REVISE_EPISODES, "delay_steps": DELAY_STEPS,
              "kv_capacity_entries": plastic_bytes_strict() // KV_ENTRY_BYTES, "candidate_plastic_bytes": plastic_bytes_strict()}
    if a.out:
        os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
        with open(a.out, "w") as fh:
            json.dump({"config": config, "rows": rows}, fh, indent=1, sort_keys=True)
        with open(os.path.join(os.path.dirname(os.path.abspath(a.out)), "timing.json"), "w") as fh:
            json.dump({"wall_seconds": round(time.time() - t0, 1), "jobs": dict(sorted(timing.items()))}, fh, indent=1)


if __name__ == "__main__":
    main()

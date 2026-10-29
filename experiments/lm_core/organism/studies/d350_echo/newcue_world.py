"""d350 (DESIGN 11.122): the cost of a NEW cue once the organism holds shared structure. Development.

The K-context world with FREE context answers (as d348's transfer world: a context cue's own answer is balanced within
each class, so it says nothing about the class) and three targets A, B, C, each with its own permutation of the four
actions over the classes (k mod 4); C never shares A's or B's answer in a class. Stage 1: A and B are learned after
every context (PER_COMBO pairs per combination, shuffled). Stage 2: target C, new, is learned after every context in
blocks of one pair per context (shuffled within the block), A and B pairs interleaved at the same rate so the old
targets keep living; after each block C is evaluated with learning off (EVAL_C pairs per context, fresh noise; the
organism state is restored afterwards, so evaluation never changes the life). C's curve says how many trials per
context a new cue needs: about one per class (4 classes) if the classes are shared, about one per context or more if
each cue must find them itself.
usage: python3 newcue_world.py SEED K OUT.json PER_COMBO BLOCKS EXTRA_JSON
"""
import copy
import json
import pickle
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import N_ACTIONS, World1, _actions  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../d326_context_scale")]
from context_world_k import CORE  # noqa: E402

EVAL_C = 6


def make_newcue_world(seed, K, width=64):
    """K context cues (0..K-1), targets A = K, B = K + 1, C = K + 2; classes k mod 4."""
    rng = np.random.default_rng([20261029, 350, seed, K])
    actions = _actions(rng, width)
    pool = rng.uniform(-np.pi, np.pi, size=(K + 3, width))
    rule = {}
    for c in range(N_ACTIONS):                                  # FREE context answers
        members = [k for k in range(K) if k % N_ACTIONS == c]
        answers = rng.permutation([i % N_ACTIONS for i in range(len(members))])
        for k, a in zip(members, answers):
            rule[k] = int(a)
    perms = [rng.permutation(N_ACTIONS)]
    while len(perms) < 3:                                       # no two targets share an answer in a class
        p = rng.permutation(N_ACTIONS)
        if all(all(p[c] != q[c] for c in range(N_ACTIONS)) for q in perms):
            perms.append(p)
    context_rule = {}
    for t, perm in enumerate(perms):
        rule[K + t] = int(perm[0])
        for k in range(K):
            context_rule[(k, K + t)] = int(perm[k % N_ACTIONS])
    return World1(cue_codes=pool, action_codes=actions, rule=rule,
                  sets={"context": list(range(K)), "target": [K, K + 1, K + 2]}, context_rule=context_rule)


def main(seed, K, out_path, per_combo, blocks, extra):
    t0 = time.time()
    world = make_newcue_world(seed, K)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    rng = np.random.default_rng([seed, 350])
    A, B, C = K, K + 1, K + 2

    def pair(c, t, learn=True, erng=None, i=0):
        org.oracle_class = None
        noisy, mask = world.present(c, erng if erng is not None else rng, 1)
        if learn:
            org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        else:
            org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 2350, i, 0]))
        org.oracle_class = c % 4
        noisy, mask = world.present(t, erng if erng is not None else rng, 1)
        if learn:
            return int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        r = org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 2350, i, 1]))
        return int(world.reward_after(c, t, r.action))

    order = [(c, t) for c in range(K) for t in (A, B) for _ in range(per_combo)]
    rng.shuffle(order)
    stage1 = [pair(c, t) for c, t in order]
    out = {"seed": seed, "K": K, "per_combo": per_combo, "extra": extra,
           "stage1_last_quarter": float(np.mean(stage1[3 * len(stage1) // 4:]))}

    def evaluate_c(tag):
        saved = pickle.dumps(org)                               # evaluation never changes the life
        erng = np.random.default_rng([seed, 1350, tag])
        acc = {t: [] for t in (A, B, C)}
        i = 0
        for c in range(K):
            for t in (A, B, C):
                for _ in range(EVAL_C):
                    acc[t].append(pair(c, t, learn=False, erng=erng, i=i))
                    i += 1
        res = {("A", "B", "C")[t - A]: float(np.mean(v)) for t, v in acc.items()}
        restored = pickle.loads(saved)
        org.__dict__.update(restored.__dict__)
        return res

    curve = [{"block": 0, **evaluate_c(0)}]
    learn_c = []
    for b in range(1, blocks + 1):
        block = [(c, C) for c in range(K)] + [(c, t) for c in range(K) for t in (A, B)]
        rng.shuffle(block)
        for c, t in block:
            ok = pair(c, t)
            if t == C:
                learn_c.append(ok)
        curve.append({"block": b, **evaluate_c(b)})
        print(f"block {b}: " + ", ".join(f"{k} {v:.3f}" for k, v in curve[-1].items() if k != "block"), flush=True)
    out.update({"curve": curve, "learn_c": learn_c, "in_use": int(org.filing.in_use.sum()),
                "stats": {k: v for k, v in org.filing.stats.items() if k.startswith(("sibling", "context_split", "recruit"))},
                "seconds": time.time() - t0})
    print(f"stage 1 last quarter {out['stage1_last_quarter']:.3f}; C by block "
          + " ".join(f"{x['C']:.2f}" for x in curve) + f" ({time.time() - t0:.0f}s)", flush=True)
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), json.loads(sys.argv[6]))

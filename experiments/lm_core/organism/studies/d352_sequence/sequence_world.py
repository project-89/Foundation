"""d352 (DESIGN 11.124): many cues, one shared structure: does each new cue get cheaper? Development.

K context cues (classes k mod 4, FREE context answers balanced within each class) and T targets, each with its own
permutation of the 4 actions over the classes (no two targets share an answer in any class while that is possible;
with T > 4 some pairs share answers in some classes). Target 0 is learned first, alone with the contexts (PER_COMBO
pairs per context). Then targets 1, 2, ... arrive one at a time: each is learned in blocks of one pair per context
(shuffled), with one pair per context of an earlier target (cycling through them) interleaved so the old ones keep
living; after each block the new target is evaluated with learning off (EVAL_REPS pairs per context; the organism's
state is restored, so evaluation never changes the life), until it reaches 0.9 or MAX_BLOCKS. Reported per target:
blocks to 0.9 (1 block = one trial per context), the curve, and at the end every target's accuracy.
With a shared class state a new cue should need about one trial per class, so its blocks to 0.9 should fall as the
organism matures, toward 1-2 at any K; without one, each cue must search its contexts (SharedSearchCost.lean).
usage: python3 sequence_world.py SEED K T OUT.json PER_COMBO MAX_BLOCKS EXTRA_JSON
"""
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

EVAL_REPS = 4


def make_sequence_world(seed, K, T, width=64):
    rng = np.random.default_rng([20261029, 352, seed, K, T])
    actions = _actions(rng, width)
    pool = rng.uniform(-np.pi, np.pi, size=(K + T, width))
    rule = {}
    for c in range(N_ACTIONS):                                   # FREE context answers
        members = [k for k in range(K) if k % N_ACTIONS == c]
        answers = rng.permutation([i % N_ACTIONS for i in range(len(members))])
        for k, a in zip(members, answers):
            rule[k] = int(a)
    perms = []
    for t in range(T):                                           # as different from the earlier targets as possible
        best, best_clash = None, None
        for _ in range(200):
            p = rng.permutation(N_ACTIONS)
            clash = sum(int(p[c] == q[c]) for q in perms for c in range(N_ACTIONS))
            if best is None or clash < best_clash:
                best, best_clash = p, clash
            if clash == 0:
                break
        perms.append(best)
    context_rule = {}
    for t, perm in enumerate(perms):
        rule[K + t] = int(perm[0])
        for k in range(K):
            context_rule[(k, K + t)] = int(perm[k % N_ACTIONS])
    return World1(cue_codes=pool, action_codes=actions, rule=rule,
                  sets={"context": list(range(K)), "target": list(range(K, K + T))}, context_rule=context_rule)


def main(seed, K, T, out_path, per_combo, max_blocks, extra):
    t0 = time.time()
    world = make_sequence_world(seed, K, T)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    rng = np.random.default_rng([seed, 352])
    targets = list(range(K, K + T))

    def pair(c, t, learn=True, erng=None, i=0):
        org.oracle_class = None
        noisy, mask = world.present(c, erng if erng is not None else rng, 1)
        if learn:
            org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        else:
            org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 2352, i, 0]))
        org.oracle_class = c % 4
        noisy, mask = world.present(t, erng if erng is not None else rng, 1)
        if learn:
            return int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        r = org.respond(noisy[0], mask[0], learn=False, rng=np.random.default_rng([seed, 2352, i, 1]))
        return int(world.reward_after(c, t, r.action))

    def evaluate(ts, tag):
        saved = pickle.dumps(org)
        erng = np.random.default_rng([seed, 1352, tag])
        acc, i = {}, 0
        for t in ts:
            v = []
            for c in range(K):
                for _ in range(EVAL_REPS):
                    v.append(pair(c, t, learn=False, erng=erng, i=i))
                    i += 1
            acc[t - K] = float(np.mean(v))
        org.__dict__.update(pickle.loads(saved).__dict__)
        return acc

    order = [c for c in range(K) for _ in range(per_combo)]
    rng.shuffle(order)
    first = [pair(c, targets[0]) for c in order]
    out = {"seed": seed, "K": K, "T": T, "per_combo": per_combo, "extra": extra,
           "target0_last_quarter": float(np.mean(first[3 * len(first) // 4:])), "targets": []}
    tag = 0
    for j in range(1, T):
        t = targets[j]
        curve, blocks_to = [], None
        tag += 1
        curve.append(evaluate([t], tag)[j])
        errors = 0
        for b in range(1, max_blocks + 1):
            block = [(c, t) for c in range(K)] + [(c, targets[(b + c) % j]) for c in range(K)]
            rng.shuffle(block)
            for c, tt in block:
                ok = pair(c, tt)
                if tt == t:
                    errors += 1 - ok
            tag += 1
            curve.append(evaluate([t], tag)[j])
            if blocks_to is None and curve[-1] >= 0.9:
                blocks_to = b
                break
        out["targets"].append({"target": j, "curve": curve, "blocks_to_0.9": blocks_to, "errors": errors})
        print(f"target {j}: blocks to 0.9 {blocks_to}, errors {errors}, curve " + " ".join(f"{x:.2f}" for x in curve),
              flush=True)
    tag += 1
    out["final"] = evaluate(targets, tag)
    out["in_use"] = int(org.filing.in_use.sum())
    out["seconds"] = time.time() - t0
    print("final " + " ".join(f"{k}:{v:.2f}" for k, v in out["final"].items()) + f" ({out['seconds']:.0f}s)", flush=True)
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), int(sys.argv[6]),
         json.loads(sys.argv[7]))

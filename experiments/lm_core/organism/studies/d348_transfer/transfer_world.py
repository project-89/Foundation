"""d348 (DESIGN 11.120): the transfer test (acquired equivalence). Development.

Does what one target cue learns about the contexts carry to another cue? The K-context world (worlds.
make_context_world_k: K context cues, classes k mod 4, two targets whose answers depend on the class) with two changes:
- FREE context answers: each context cue's own answer is drawn balanced WITHIN each class (every class holds every
  answer equally often), so a context's own answer says nothing about its class. The only thing that makes contexts
  k and k' "the same" is that the targets want the same answers after them.
- Target B (the second target) is trained in only HALF the contexts of each of its classes and tested in the other
  half (held out). Target A is trained in every context.
PARTITION "same": B's classes are A's (k mod 4), with a permutation of the 4 actions that never gives B A's answer for
the same class (so copying A's answer cannot pass as transfer): a learner that
discovers the classes through A can answer B in the held-out contexts. "other": B's classes are a different balanced
partition, (k mod 4 + k // 4) mod 4, so each B class mixes A's classes: nothing trained predicts B's held-out answers
(the control; a learner that transfers A's classes is pushed BELOW chance here).
In a held-out context every B memory is unproven, so a learner whose memories learn each context separately should
answer B there near chance (1/4).
Learning: PER_COMBO pairs per trained combination, shuffled, reward only. Evaluation (learning off): EVAL_PER_COMBO
pairs for every combination, held-out ones included; nulls SHUFFLED and FROZEN as d326 (the bank's state before each
target replaced by another evaluation pair's, or by the mean).
usage: python3 transfer_world.py SEED K OUT.json PER_COMBO EXTRA_JSON PARTITION
"""
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import N_ACTIONS, World1, _actions  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../d326_context_scale")]
from context_world_k import CORE, EVAL_PER_COMBO  # noqa: E402


def make_transfer_world(seed, K, partition, width=64):
    """K context cues (0..K-1), targets A = K and B = K + 1. Returns (world, trained B contexts, held-out B contexts)."""
    if K % 8 or partition not in ("same", "other"):
        raise ValueError("K a multiple of 8; partition 'same' or 'other'")
    rng = np.random.default_rng([20261028, 348, seed, K])
    actions = _actions(rng, width)
    pool = rng.uniform(-np.pi, np.pi, size=(K + 2, width))
    cls_a = {k: k % N_ACTIONS for k in range(K)}
    cls_b = cls_a if partition == "same" else {k: (k % N_ACTIONS + k // N_ACTIONS) % N_ACTIONS for k in range(K)}
    rule = {}
    for c in range(N_ACTIONS):                                  # FREE context answers: balanced within each class
        members = [k for k in range(K) if cls_a[k] == c]
        answers = rng.permutation([i % N_ACTIONS for i in range(len(members))])
        for k, a in zip(members, answers):
            rule[k] = int(a)
    perm_a = rng.permutation(N_ACTIONS)
    while True:                                                 # B never wants A's answer in the same class
        perm_b = rng.permutation(N_ACTIONS)
        if all(perm_b[c] != perm_a[c] for c in range(N_ACTIONS)):
            break
    rule[K], rule[K + 1] = int(perm_a[0]), int(perm_b[0])      # unused: the context rule decides
    context_rule = {}
    for k in range(K):
        context_rule[(k, K)] = int(perm_a[cls_a[k]])
        context_rule[(k, K + 1)] = int(perm_b[cls_b[k]])
    trained_b, held_b = [], []
    for c in range(N_ACTIONS):                                  # half of each B class trained, half held out
        members = [int(k) for k in rng.permutation([k for k in range(K) if cls_b[k] == c])]
        trained_b += members[:len(members) // 2]
        held_b += members[len(members) // 2:]
    world = World1(cue_codes=pool, action_codes=actions, rule=rule,
                   sets={"context": list(range(K)), "target": [K, K + 1]}, context_rule=context_rule)
    return world, sorted(trained_b), sorted(held_b)


def main(seed, K, out_path, per_combo, extra, partition):
    t0 = time.time()
    world, trained_b, held_b = make_transfer_world(seed, K, partition)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    rng = np.random.default_rng([seed, 348])
    A, B = K, K + 1
    train_combos = [(c, A) for c in range(K)] + [(c, B) for c in trained_b]
    order = [combo for combo in train_combos for _ in range(per_combo)]
    rng.shuffle(order)
    wins = {"context": 0, "A": 0, "B": 0}
    n = {"A": 0, "B": 0}
    curve = []
    for c, t in order:
        org.oracle_class = None                       # class_chord (11.121, oracle scaffold): no chord at a context
        noisy, mask = world.present(c, rng, 1)
        wins["context"] += int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))[1])
        org.oracle_class = c % 4                      # A's class of this pair's context (read only with class_chord)
        noisy, mask = world.present(t, rng, 1)
        ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        key = "A" if t == A else "B"
        wins[key] += ok
        n[key] += 1
        curve.append([int(t == B), ok])
    training = {"context": wins["context"] / len(order), "A": wins["A"] / n["A"], "B": wins["B"] / n["B"]}
    print(f"trained {training} ({time.time() - t0:.0f}s)", flush=True)

    combos = [(c, t) for c in range(K) for t in (A, B)]
    erng = np.random.default_rng([seed, 1348])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]

    claims = getattr(org, "claim_bells", 0.0) > 0.0
    claim_before = []

    def evaluate(replace_bank=None, chord_class=lambda i: pairs[i][0] % 4, replace_claim=None):
        by = {f"{c}_{t}": [] for c, t in combos}
        ctx, before, regs = [], [], {"A": set(), "B_trained": set(), "B_held": set()}
        for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
            org.oracle_class = None
            r = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 0]))
            ctx.append(world.reward(c, r.action))
            before.append(org.substrate.bank_state.copy())
            if claims:                                    # claim_bells (11.123): the claim bells are bells too
                org._claim_decay()
                claim_before.append(org._claim.copy())
            if replace_bank is not None:
                org.substrate.bank_state = replace_bank(i)
                if claims:
                    org._claim = replace_claim(i)
            org.oracle_class = chord_class(i)
            r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 1]))
            by[f"{c}_{t}"].append(world.reward_after(c, t, r.action))
            regs["A" if t == A else ("B_trained" if c in trained_b else "B_held")].add(int(r.register))
        mean = lambda keys: float(np.mean([x for k in keys for x in by[k]]))
        acc = {"context": float(np.mean(ctx)), "A": mean([f"{c}_{A}" for c in range(K)]),
               "B_trained": mean([f"{c}_{B}" for c in trained_b]), "B_held": mean([f"{c}_{B}" for c in held_b]),
               "by_combo": {k: float(np.mean(v)) for k, v in by.items()}}
        return acc, {k: sorted(v) for k, v in regs.items()}, before

    normal, regs, before = evaluate()
    idx = np.random.default_rng([seed, 3348]).permutation(len(before))
    normal_claims = list(claim_before)
    shuffled, _, _ = evaluate(lambda i: before[idx[i]].copy(), lambda i: pairs[idx[i]][0] % 4,
                              (lambda i: normal_claims[idx[i]].copy()) if claims else None)
    mean_state = np.mean(np.array(before), axis=0)
    mean_claim = np.mean(np.array(normal_claims), axis=0) if claims else None
    frozen, _, _ = evaluate(lambda i: mean_state.copy(), lambda i: None,
                            (lambda i: mean_claim.copy()) if claims else None)
    out = {"seed": seed, "K": K, "partition": partition, "per_combo": per_combo, "extra": extra,
           "trained_b": trained_b, "held_b": held_b, "training": training, "eval": normal,
           "shuffled": {k: v for k, v in shuffled.items() if k != "by_combo"},
           "frozen": {k: v for k, v in frozen.items() if k != "by_combo"},
           "registers": regs, "in_use": int(org.filing.in_use.sum()), "train_curve": curve,
           "seconds": time.time() - t0}
    print("eval", {k: v for k, v in normal.items() if k != "by_combo"}, "shuffled B_held", shuffled["B_held"],
          "frozen B_held", frozen["B_held"], flush=True)
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]), sys.argv[6])

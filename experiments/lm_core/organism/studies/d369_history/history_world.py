"""d369 (DESIGN 11.139): how far back can the deciding item be? Michael's sequences as a history-depth sweep.
Development, no claim.

d326's K-context world (worlds.make_context_world_k: K context cues, T targets, target t after context k ->
perm_t[k mod 4]) with DEPTH - 1 shared filler items between the context and the target:
    context, s_1, ..., s_{DEPTH-1}, target.
The fillers are the same items in the same order on every trial (the shared middle of A->B->C->D and X->B->C->E), each
with its own fixed rewarded action, so the target's action depends on the item DEPTH back and on nothing nearer. The
fillers are the first DEPTH - 1 of one pool of MAX_FILLERS per seed, so every depth uses the same items.
DEPTH 1 is d326's world and run exactly: the same world, random streams, organism and evaluation (context_world_k.py).
Learning: PER_COMBO trials per (context, target) in shuffled order, every item learned from reward. Evaluation, learning
off, as d326: EVAL_PER_COMBO fresh trials per combination, then the nulls on the same organism, SHUFFLED (the bank's
state before each target replaced by one recorded before another evaluation target) and FROZEN (replaced by their
mean). Chance for the targets is 1/4, and a memory per target that ignores the history scores at most 1/4 at K = 8.
usage: python3 history_world.py SEED K DEPTH OUT.json PER_COMBO EXTRA_JSON [TARGETS]
"""
import json
import os
import sys
import time
from dataclasses import replace

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import N_ACTIONS, make_context_world_k  # noqa: E402

sys.path[:0] = [os.path.abspath(__file__ + "/../../d326_context_scale")]
from context_world_k import CORE, EVAL_PER_COMBO  # noqa: E402

MAX_FILLERS = 7


def make_history_world(seed, K, depth, T=2, width=64):
    """d326's world plus DEPTH - 1 filler cues (indices K + T ...; set "filler"). Returns (world, fillers)."""
    world = make_context_world_k(seed, K, T, width=width)
    if depth == 1:
        return world, []
    rng = np.random.default_rng([20261029, 369, seed, K, T])
    codes = rng.uniform(-np.pi, np.pi, size=(MAX_FILLERS, width))[: depth - 1]
    acts = rng.permutation(np.arange(MAX_FILLERS) % N_ACTIONS)[: depth - 1]
    fillers = list(range(K + T, K + T + depth - 1))
    rule = dict(world.rule)
    rule.update({f: int(a) for f, a in zip(fillers, acts)})
    world = replace(world, cue_codes=np.concatenate([world.cue_codes, codes]), rule=rule,
                    sets=dict(world.sets, filler=fillers))
    return world, fillers


def main(seed, K, depth, out_path, per_combo, extra, T=2):
    t0 = time.time()
    world, fillers = make_history_world(seed, K, depth, T, width=64)
    extra = dict(extra)
    noise_tag = int(extra.pop("noise_tag", 0))
    org = gate.make_organism(dict(CORE, **extra), world, seed, noise_tag)
    rng = np.random.default_rng([seed, 326])
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    wins = {"context": 0, "target": 0}
    filler_wins = 0
    curve, split_trials = [], []
    for i, (c, t) in enumerate(order):
        org.oracle_class = None
        noisy, mask = world.present(c, rng, 1)
        wins["context"] += int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))[1])
        for f in fillers:                                   # the shared middle, the same on every trial
            noisy, mask = world.present(f, rng, 1)
            filler_wins += int(org.learn_from_reward(noisy[0], mask[0], lambda a, f=f: world.reward(f, a))[1])
        org.oracle_class = c % 4
        noisy, mask = world.present(t, rng, 1)
        splits_before = org.filing.stats.get("context_splits", 0)
        ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        wins["target"] += ok
        curve.append(ok)
        if org.filing.stats.get("context_splits", 0) > splits_before:
            split_trials.append(i)
    training = {k: v / len(order) for k, v in wins.items()}
    if fillers:
        training["filler"] = filler_wins / (len(order) * len(fillers))
    print(f"trained {training} ({time.time() - t0:.0f}s)", flush=True)
    stats_after_training = dict(org.filing.stats)

    erng = np.random.default_rng([seed, 1326])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), [world.present(f, erng, 1) for f in fillers],
                      world.present(t, erng, 1)) for c, t in pairs]

    claims = getattr(org, "claim_bells", 0.0) > 0.0
    claim_before = []

    def evaluate(replace_bank=None, chord_class=lambda i: pairs[i][0] % 4, replace_claim=None):
        right = {"context": [], "target": [], "by_combo": {f"{c}_{t}": [] for c, t in combos}}
        filler_right = []
        registers = {cue: set() for cue in contexts + targets + fillers}
        before = []
        for i, ((c, t), ((cn, cm), fp, (tn, tm))) in enumerate(zip(pairs, presentations)):
            org.oracle_class = None
            r = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
            right["context"].append(world.reward(c, r.action))
            registers[c].add(int(r.register))
            for j, (f, (fn, fm)) in enumerate(zip(fillers, fp)):
                r = org.respond(fn[0], fm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 2 + j]))
                filler_right.append(world.reward(f, r.action))
                registers[f].add(int(r.register))
            before.append(org.substrate.bank_state.copy())
            if claims:                                    # claim_bells (11.123): the claim bells are bells too
                org._claim_decay()
                claim_before.append(org._claim.copy())
            if replace_bank is not None:
                org.substrate.bank_state = replace_bank(i)
                if claims:
                    org._claim = replace_claim(i)
            org.oracle_class = chord_class(i)
            r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 1]))
            ok = world.reward_after(c, t, r.action)
            right["target"].append(ok)
            right["by_combo"][f"{c}_{t}"].append(ok)
            registers[t].add(int(r.register))
        acc = {"context": float(np.mean(right["context"])), "target": float(np.mean(right["target"])),
               "by_combo": {k: float(np.mean(v)) for k, v in right["by_combo"].items()}}
        if fillers:
            acc["filler"] = float(np.mean(filler_right))
        return acc, {str(k): sorted(v) for k, v in registers.items()}, before

    normal, registers, before = evaluate()
    srng = np.random.default_rng([seed, 3326])
    shuffled_idx = srng.permutation(len(before))
    normal_claims = list(claim_before)
    shuffled, _, _ = evaluate(lambda i: before[shuffled_idx[i]].copy(), lambda i: pairs[shuffled_idx[i]][0] % 4,
                              (lambda i: normal_claims[shuffled_idx[i]].copy()) if claims else None)
    mean_state = np.mean(np.array(before), axis=0)
    mean_claim = np.mean(np.array(normal_claims), axis=0) if claims else None
    frozen, _, _ = evaluate(lambda i: mean_state.copy(), lambda i: None,
                            (lambda i: mean_claim.copy()) if claims else None)
    keep = ("context_splits", "context_mismatches", "recruits_new", "recruits_existing", "recruit_none",
            "context_depressions", "phys_gate_opened", "in_use_checked", "in_use_cache_mismatch", "outcome_lit",
            "outcome_lit_other", "outcome_lit_multi", "outcome_lit_none", "merges",
            "in_use_from_trace", "split_no_room", "split_kept_cut", "evictions",
            # 11.181: the recruitment's paths and the family credit (counters only; absent when they never happened)
            "carved_events", "no_accept", "novelty_races", "sibling_failures", "sibling_new", "sibling_existing",
            "sibling_none", "born_race", "born_novelty", "born_recruit", "born_split", "guard_family", "guard_spare",
            "guard_waits", "guard_unlit", "family_up", "family_down", "family_fail", "family_unsure")
    out = {"seed": seed, "K": K, "T": T, "per_combo": per_combo, "extra": extra, "training": training,
           "eval": normal, "shuffled": shuffled, "frozen": frozen, "registers": registers,
           "memories_per_target": {str(t): len(registers[str(t)]) for t in targets},
           "in_use": int(org.filing.in_use.sum()),
           "stats": {k: v for k, v in stats_after_training.items() if k in keep},
           "train_curve": curve, "split_trials": split_trials,
           "seconds": time.time() - t0, "depth": depth, "fillers": fillers,
           "filler_actions": [int(world.rule[f]) for f in fillers]}
    print("eval", normal["target"], "shuffled", shuffled["target"], "frozen", frozen["target"], flush=True)
    if noise_tag:
        out["noise_tag"] = noise_tag
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], int(sys.argv[5]), json.loads(sys.argv[6]),
         int(sys.argv[7]) if len(sys.argv) > 7 else 2)

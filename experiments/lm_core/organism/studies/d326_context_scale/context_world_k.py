"""d326 (DESIGN 11.106): stage 2 at scale, the K-context world. Development, no claim.

K context cues and T target cues in pairs (a context, then a target); each target's action depends on the context
(worlds.make_context_world_k). The Gate's organism (d313's) with a slots bank (6 bells per slot) and the context options
in EXTRA_JSON. Learning: PER_COMBO pairs per combination in shuffled order, reward only. Evaluation, learning off:
EVAL_PER_COMBO fresh pairs per combination; then the nulls on the same organism, SHUFFLED (the bank's state before each
target replaced by one recorded before another evaluation target) and FROZEN (replaced by their mean). Chance for the
targets is 1/4; a memory per target that ignores the context scores at most the largest share of contexts that want
one action (1/2 at K = 2, 1/3 at K = 3, 1/4 at K = 4 or 8).
usage: python3 context_world_k.py SEED K OUT.json PER_COMBO EXTRA_JSON [TARGETS]
"""
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

CORE = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": 384, "bank_source": "slots", "context_weight": 5.0, "context_split_bar": -0.3}
EVAL_PER_COMBO = 24


def main(seed, K, out_path, per_combo, extra, T=2):
    t0 = time.time()
    world = make_context_world_k(seed, K, T, width=64)
    extra = dict(extra)
    noise_tag = int(extra.pop("noise_tag", 0))          # d343: another noise stream for the same body (0: as before)
    org = gate.make_organism(dict(CORE, **extra), world, seed, noise_tag)
    rng = np.random.default_rng([seed, 326])
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    wins = {"context": 0, "target": 0}
    curve, split_trials = [], []          # output only (d333): each training target's outcome; the trials that split
    for i, (c, t) in enumerate(order):
        org.oracle_class = None                       # class_chord (11.121, oracle scaffold): no chord at a context
        noisy, mask = world.present(c, rng, 1)
        wins["context"] += int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))[1])
        org.oracle_class = c % 4                      # the class of this pair's context (read only with class_chord)
        noisy, mask = world.present(t, rng, 1)
        splits_before = org.filing.stats.get("context_splits", 0)
        ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        wins["target"] += ok
        curve.append(ok)
        if org.filing.stats.get("context_splits", 0) > splits_before:
            split_trials.append(i)
    training = {k: v / len(order) for k, v in wins.items()}
    print(f"trained {training} ({time.time() - t0:.0f}s)", flush=True)
    stats_after_training = dict(org.filing.stats)

    erng = np.random.default_rng([seed, 1326])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]

    claims = getattr(org, "claim_bells", 0.0) > 0.0
    claim_before = []

    def evaluate(replace_bank=None, chord_class=lambda i: pairs[i][0] % 4, replace_claim=None):
        right = {"context": [], "target": [], "by_combo": {f"{c}_{t}": [] for c, t in combos}}
        registers = {cue: set() for cue in contexts + targets}
        before = []
        for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
            org.oracle_class = None
            r = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
            right["context"].append(world.reward(c, r.action))
            registers[c].add(int(r.register))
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
            "in_use_from_trace", "split_no_room", "split_kept_cut", "evictions")
    out = {"seed": seed, "K": K, "T": T, "per_combo": per_combo, "extra": extra, "training": training,
           "eval": normal, "shuffled": shuffled, "frozen": frozen, "registers": registers,
           "memories_per_target": {str(t): len(registers[str(t)]) for t in targets},
           "in_use": int(org.filing.in_use.sum()),
           "stats": {k: v for k, v in stats_after_training.items() if k in keep},
           "train_curve": curve, "split_trials": split_trials,
           "seconds": time.time() - t0}
    print("eval", normal, "shuffled", shuffled["target"], "frozen", frozen["target"], flush=True)
    if noise_tag:
        out["noise_tag"] = noise_tag
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]),
         int(sys.argv[6]) if len(sys.argv) > 6 else 2)

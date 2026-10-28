"""d318 (DESIGN 11.97): stage 2 on the context world. Development, no claim.

Four cues P, Q, X, Y in pairs (P or Q, then X or Y); P -> 0, Q -> 1, and the targets' action is an XOR on the pair
(worlds.make_context_world). The Gate's organism (d313's) with a slots bank (6 bells per slot) and context columns of
weight w (0 = today's organism). Learning: 384 pairs, 96 per combination in shuffled order, reward only. Evaluation,
learning off: 24 fresh pairs per combination. For w > 0 also the nulls, on the same organism after the normal
evaluation: SHUFFLED (the bank's state before each target replaced by one recorded before another evaluation target)
and FROZEN (replaced by the mean of those states).
usage: python3 context_world.py SEED W OUT.json [SPLIT_BAR] [PER_COMBO] [CONSISTENCY] [EXTRA_JSON]
EXTRA_JSON (11.100): more Organism options as a JSON object (e.g. {"context_learning": "eligibility"}); absent: none.
"""
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world  # noqa: E402

CORE = {"selection": "physical", "registers": 64, "width": 64, "gap": "decoupled", "gap_every_competition": True,
        "encoding_feedback": 0.0, "tuning": "hebbian", "familiarity": "race", "maturity": "trace",
        "write_target": "lit", "evidence": "physical", "protect": "chance", "failure_write": "directional",
        "mouth_gap": "gap", "surprise_boost": 5.0, "boost_writes": 3, "heat_rule": "confidence", "nudge": 4.0,
        "boost_rule": "count", "mouth_avoid": 3.0, "avoid_keep": 0.8, "explore_heat": 0.0,
        "bank": 384, "bank_source": "slots"}
P, Q, X, Y = 0, 1, 2, 3
PER_COMBO, EVAL_PER_COMBO = 96, 24


def main(seed, w, out_path, split_bar=None, per_combo=PER_COMBO, consistency=0.0, extra=None):
    t0 = time.time()
    world = make_context_world(seed, width=64)
    extra = dict(extra or {})
    noise_tag = int(extra.pop("noise_tag", 0))          # d343: another noise stream for the same body (0: as before)
    org = gate.make_organism(dict(CORE, context_weight=w, context_split_bar=split_bar,
                                  context_consistency=consistency, **extra), world, seed, noise_tag)
    rng = np.random.default_rng([seed, 318])
    combos = [(c, t) for c in (P, Q) for t in (X, Y)]
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    wins = {"context": 0, "target": 0}
    for c, t in order:
        noisy, mask = world.present(c, rng, 1)
        wins["context"] += int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))[1])
        noisy, mask = world.present(t, rng, 1)
        wins["target"] += int(org.learn_from_reward(noisy[0], mask[0],
                                                    lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
    training = {k: v / len(order) for k, v in wins.items()}
    print(f"trained {training} ({time.time() - t0:.0f}s)", flush=True)
    time_per_trial = getattr(org.substrate, "elapsed", 0.0) / max(2 * len(order), 1)   # time units (11.103)

    erng = np.random.default_rng([seed, 1318])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]

    def evaluate(replace_bank=None):
        """One frozen pass over the evaluation pairs. replace_bank(i) -> a bank state to put in before target i."""
        right = {"context": [], "target": [], "by_combo": {f"{c}{t}": [] for c, t in combos}}
        registers = {cue: set() for cue in (P, Q, X, Y)}
        before = []
        for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
            r = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2318, i, 0]))
            right["context"].append(world.reward(c, r.action))
            registers[c].add(int(r.register))
            before.append(org.substrate.bank_state.copy())
            if replace_bank is not None:
                org.substrate.bank_state = replace_bank(i)
            r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2318, i, 1]))
            ok = world.reward_after(c, t, r.action)
            right["target"].append(ok)
            right["by_combo"][f"{c}{t}"].append(ok)
            registers[t].add(int(r.register))
        acc = {"context": float(np.mean(right["context"])), "target": float(np.mean(right["target"])),
               "by_combo": {k: float(np.mean(v)) for k, v in right["by_combo"].items()}}
        return acc, {str(k): sorted(v) for k, v in registers.items()}, before

    normal, registers, before = evaluate()
    out = {"seed": seed, "w": w, "split_bar": split_bar, "extra": extra or {}, "training": training, "eval": normal, "registers": registers,
           "in_use": int(org.filing.in_use.sum()), "splits": int(org.filing.stats.get("context_splits", 0)), "merges": int(org.filing.stats.get("merges", 0)),
           "depressions": int(org.filing.stats.get("context_depressions", 0)),
           "context_log": [[int(t), bool(r), float(c), float(o)] for t, r, c, o in getattr(org, "context_log", [])],
           "crossings": [[int(t), int(m), float(o)] for t, m, o in getattr(org, "crossing_log", [])], "seconds": None}
    print("eval", normal, "registers", registers, flush=True)
    if w > 0:
        srng = np.random.default_rng([seed, 3318])
        shuffled_idx = srng.permutation(len(before))
        out["shuffled"], _, _ = evaluate(lambda i: before[shuffled_idx[i]].copy())
        mean_state = np.mean(np.array(before), axis=0)
        out["frozen"], _, _ = evaluate(lambda i: mean_state.copy())
        out["consistency"] = {str(m): float(np.linalg.norm(org.body.context_success[m])
                                            / max(1 - 0.7 ** org.body.context_success_n[m], 1e-12))
                              for m in np.flatnonzero(org.filing.in_use)}
        out["context_trace"] = {str(m): float(org.body.context_trace[org.body.register_units(m)
                                                                      - org.body.first_hidden].mean())
                                for m in np.flatnonzero(org.filing.in_use)}
        if getattr(org, "context_mode", "drive") == "gain":           # the gain rows' lengths (11.106-11.109)
            out["gain_rows"] = {str(m): float(np.linalg.norm(org.body.ctx_w[m]))
                                for m in np.flatnonzero(org.filing.in_use)}
        print("shuffled", out["shuffled"], "frozen", out["frozen"], flush=True)
    out["seconds"] = time.time() - t0
    out["time_per_trial"] = time_per_trial
    out["consistency_power"] = consistency
    out["filing_stats"] = {k: v for k, v in org.filing.stats.items() if k.startswith(("outcome_lit", "in_use"))}
    if noise_tag:
        out["noise_tag"] = noise_tag
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), float(sys.argv[2]), sys.argv[3], float(sys.argv[4]) if len(sys.argv) > 4 else None,
         int(sys.argv[5]) if len(sys.argv) > 5 else PER_COMBO, float(sys.argv[6]) if len(sys.argv) > 6 else 0.0,
         json.loads(sys.argv[7]) if len(sys.argv) > 7 else None)

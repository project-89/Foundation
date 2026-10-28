"""d331 trace (DESIGN 11.110; development, diagnosis only): why the hybrid (HX) holds K <= 4 but not K = 8.
Replays context_world_k.py's training exactly (same seeds, same order) and records, per target presentation, the
winner, the context, the outcome, the winner's confidence and every target memory's held gain; every split (parent,
child, context) and every crossing. At the end, every target memory's answer, row length and the row's cosine with
each context's mean onset read; at evaluation, the winner and its rivals' gains. Checks the replay against d331's
by_combo accuracies.
usage: python3 trace_k8.py SEED K D331_RESULT.json OUT.json"""
import json
import sys
from collections import Counter, defaultdict

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate, keys  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402
sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../d326_context_scale")]
from context_world_k import CORE, EVAL_PER_COMBO  # noqa: E402

seed, K, ref_path, out = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4]
ref = json.load(open(ref_path))
extra, per_combo, T = ref["extra"], ref["per_combo"], ref.get("T", 2)
world = make_context_world_k(seed, K, T, width=64)
org = gate.make_organism(dict(CORE, **extra), world, seed)
per = len(org.body.register_units(0))
rng = np.random.default_rng([seed, 326])
contexts, targets = list(range(K)), list(range(K, K + T))
combos = [(c, t) for c in contexts for t in targets]
order = [combo for combo in combos for _ in range(per_combo)]
rng.shuffle(order)

slot_gain = lambda: np.asarray(org.substrate.input_gain)[org.body.first_hidden::per].copy()
wins = defaultdict(Counter)          # target memory -> context -> wins
rewards = defaultdict(Counter)
reads = defaultdict(list)            # context -> onset reads before each target presentation
splits, crossings_before = [], 0
trial_log = []
for i, (c, t) in enumerate(order):
    noisy, mask = world.present(c, rng, 1)
    org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
    noisy, mask = world.present(t, rng, 1)
    s_before = org.filing.stats.get("context_splits", 0)
    in_use_before = org.filing.in_use.copy()
    holder = {}

    def reward(a, c=c, t=t):
        holder["gain"] = slot_gain()
        holder["tag"] = None if org._gain_tag is None else np.asarray(org._gain_tag).copy()
        holder["conf"] = None if org.filing.confidence is None else org.filing.confidence.copy()
        return world.reward_after(c, t, a)
    action, ok = org.learn_from_reward(noisy[0], mask[0], reward)
    w = int(org.current_register) if org.filing.stats.get("context_splits", 0) == s_before else None
    routed = int(org._outcome_slots[0]) if org._outcome_slots else None
    if holder.get("tag") is not None:
        reads[c].append(holder["tag"])
    new = [int(m) for m in np.flatnonzero(org.filing.in_use & ~in_use_before)]
    if org.filing.stats.get("context_splits", 0) > s_before:
        splits.append({"trial": i, "context": c, "target": t, "child": new, "parent_conf": None})
    winner = org.current_register
    trial_log.append([i, c, t, int(action), bool(ok), int(winner)])
    wins[(t, int(winner))][c] += 1
    if ok:
        rewards[(t, int(winner))][c] += 1

# the target memories: every slot that won a target presentation
mean_read = {c: np.mean(reads[c], axis=0) for c in contexts if reads[c]}
for c in mean_read:
    n = np.linalg.norm(mean_read[c])
    mean_read[c] = mean_read[c] / n if n > 0 else mean_read[c]
geometry = [[round(float(mean_read[a] @ mean_read[b]), 2) for b in contexts] for a in contexts]
memories = {}
for (t, m), cnt in sorted(wins.items()):
    W = org.body.ctx_w[m]
    nW = float(np.linalg.norm(W))
    memories[f"{t}:{m}"] = {"wins_by_context": dict(cnt), "rewards_by_context": dict(rewards[(t, m)]),
                            "row_length": round(nW, 3),
                            "row_cos": {c: round(float(W @ mean_read[c]) / nW, 2) if nW > 0 else 0.0 for c in mean_read},
                            "confidence": round(float(org.filing.confidence[m]), 3)}

erng = np.random.default_rng([seed, 1326])
pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
erng.shuffle(pairs)
presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]
right = {f"{c}_{t}": [] for c, t in combos}
ev = []
for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
    org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 0]))
    r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2326, i, 1]))
    ok = world.reward_after(c, t, r.action)
    right[f"{c}_{t}"].append(ok)
    g = slot_gain()
    match = keys.all_key_matches(org.body.C, org.body, keys.cue_pattern(tn[0], tm[0]))
    top = np.argsort(-np.asarray(match))[:4]
    ev.append({"c": c, "t": t, "ok": bool(ok), "winner": int(r.register),
               "top": [[int(m), round(float(match[m]), 2), round(float(g[m]), 2)] for m in top]})
by_combo = {k: float(np.mean(v)) for k, v in right.items()}
replay_ok = all(abs(by_combo[k] - ref["eval"]["by_combo"][k]) < 1e-9 for k in by_combo)
res = {"seed": seed, "K": K, "replay_matches_d331": replay_ok, "splits": splits, "geometry": geometry,
       "memories": memories, "eval": ev, "by_combo": by_combo, "trial_log": trial_log}
json.dump(res, open(out, "w"))
print("replay matches d331:", replay_ok)
print("splits:", [(s["trial"], s["context"], s["target"], s["child"]) for s in splits])
print("context geometry (cosine of mean onset reads):")
for row in geometry:
    print("  ", row)
for k, v in memories.items():
    if sum(v["wins_by_context"].values()) >= 10:
        print(k, "wins", dict(sorted(v["wins_by_context"].items())), "rewarded", dict(sorted(v["rewards_by_context"].items())),
              "row", v["row_length"], "cos", v["row_cos"], "conf", v["confidence"])

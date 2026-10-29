"""d348 trace (diagnosis only; DESIGN 11.120): what carries class information from target A to target B?

The sibling-search organisms score B in held-out contexts above the control on every seed (FS4R seed 102: "same" 0.42,
"other" 0.10, below chance). Some register's bells must carry A's classes into B's reading. This runs transfer_world's
world, order and organism (learning identical: the wrappers only read), then, in the evaluation (learning off), at
every B onset records:
- the bells struck during the context cue (per-slot rise of the bell envelopes between the context's onset and B's
  onset, weighted like the reading), with each slot's owner (the cue it answers in the evaluation);
- every slot's row match r (W.a) and the winner;
- the winner's match split by slot: W_winner restricted to one slot's bells, dotted with the reading (which slots'
  bells carry the winner's lift).
After training, each B register's row mass per slot (|W| summed over the slot's 6 bells), by the owner of that slot.
usage: python3 trace_transfer.py SEED K PARTITION PER_COMBO EXTRA_JSON OUT.json
"""
import collections
import json
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/..")]
from transfer_world import CORE, EVAL_PER_COMBO, make_transfer_world  # noqa: E402


def main(seed, K, partition, per_combo, extra, out_path):
    world, trained_b, held_b = make_transfer_world(seed, K, partition)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    rng = np.random.default_rng([seed, 348])
    A, B = K, K + 1
    train_combos = [(c, A) for c in range(K)] + [(c, B) for c in trained_b]
    order = [combo for combo in train_combos for _ in range(per_combo)]
    rng.shuffle(order)
    for c, t in order:                                   # learning exactly as transfer_world.main
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        noisy, mask = world.present(t, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))

    sub, body = org.substrate, org.body
    R = body.registers
    rates = sub.bank_state.shape[1] // R
    read_w = np.asarray(sub.context_read, float)          # the reading's per-bell weight (loss channel)
    captured = {}
    orig_onset = org._gain_onset

    def traced_onset(learn):                              # the normalized reading the gain uses (read before it moves)
        amp = np.abs(sub.bank_state[0])
        a = sub.context_read * (amp - sub.amp_mean)
        n = float(np.linalg.norm(a))
        captured["a"] = np.asarray(a / n if n > 0.0 else a, float)
        return orig_onset(learn)

    org._gain_onset = traced_onset
    combos = [(c, t) for c in range(K) for t in (A, B)]
    erng = np.random.default_rng([seed, 1348])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]

    # owners: which cue each register answers in this evaluation (most frequent)
    wins = collections.defaultdict(collections.Counter)
    rows = []
    for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
        amp0 = np.abs(sub.bank_state[0]).copy()
        r1 = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 0]))
        wins[int(r1.register)][f"c{c}"] += 1
        amp1 = np.abs(sub.bank_state[0]).copy()             # the bells at the target's onset
        r2 = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 1]))
        wins[int(r2.register)]["A" if t == A else "B"] += 1
        if t != B:
            continue
        struck = (read_w * (amp1 - amp0)).reshape(rates, R).sum(axis=0)          # per-slot rise, reading-weighted
        match = np.asarray(org._gain_match, float).copy()                        # W.a at B's onset, every slot
        a = captured["a"]
        Wn = np.asarray(body.ctx_w, float)
        split = lambda m: (Wn[m] * a).reshape(rates, R).sum(axis=0)          # slot m's match, split by source slot
        w = int(r2.register)
        sw = split(w)
        top = np.argsort(-np.abs(sw))[:4]
        rows.append({"i": i, "c": c, "held": c in held_b, "ok": bool(world.reward_after(c, B, r2.action)),
                     "winner": w, "struck_top": [int(x) for x in np.argsort(-struck)[:4]],
                     "struck_val": [float(struck[x]) for x in np.argsort(-struck)[:4]],
                     "match": match.tolist(),
                     "winner_split_top": [[int(x), float(sw[x])] for x in top]})
    owner = {m: cnt.most_common(1)[0][0] for m, cnt in wins.items()}

    # B registers' rows: mass per slot, grouped by the slot's owner
    W = np.asarray(body.ctx_w, float)
    b_regs = sorted({m for m, o in owner.items() if o == "B"})
    a_regs = sorted({m for m, o in owner.items() if o == "A"})
    row_mass = {}
    for m in b_regs + a_regs:
        mass = np.abs(W[m]).reshape(rates, R).sum(axis=0)
        signed = W[m].reshape(rates, R).sum(axis=0)
        by_owner = collections.defaultdict(float)
        for s in range(R):
            by_owner[owner.get(s, "none")] += float(mass[s])
        top = np.argsort(-mass)[:6]
        row_mass[m] = {"owner": owner[m], "by_owner": dict(by_owner),
                       "top_slots": [[int(s), owner.get(int(s), "none"), float(mass[s]), float(signed[s])] for s in top]}
    out = {"seed": seed, "K": K, "partition": partition, "trained_b": trained_b, "held_b": held_b,
           "owner": {str(k): v for k, v in owner.items()}, "rows": rows, "row_mass": {str(k): v for k, v in row_mass.items()},
           "a_regs": a_regs, "b_regs": b_regs}
    json.dump(out, open(out_path, "w"))
    # summary
    held = [r for r in rows if r["held"]]
    print(f"seed {seed} {partition}: B held {np.mean([r['ok'] for r in held]):.2f}, "
          f"B trained {np.mean([r['ok'] for r in rows if not r['held']]):.2f}; A registers {a_regs}, B registers {b_regs}")
    cls = lambda k: k % 4
    for r_ in b_regs:
        rm = row_mass[r_]
        print(f"  B register {r_}: row mass by owner " + ", ".join(f"{k} {v:.2f}" for k, v in sorted(rm['by_owner'].items(), key=lambda x: -x[1])[:6])
              + "; top slots " + " ".join(f"{s}({o}) {mm:.2f}/{sg:+.2f}" for s, o, mm, sg in rm["top_slots"]))
    struck_owner = collections.Counter()
    for r in rows:
        for s, v in zip(r["struck_top"], r["struck_val"]):
            if v > 0.05 * max(r["struck_val"][0], 1e-9):
                struck_owner[owner.get(s, "none")] += 1
    print("  slots struck during the context cue (top-4, B onsets), by owner: " + str(dict(struck_owner.most_common(12))))
    for c in held_b:
        rs = [r for r in held if r["c"] == c]
        win = collections.Counter(r["winner"] for r in rs)
        mt = np.mean([r["match"] for r in rs], axis=0)
        sp = collections.Counter()
        for r in rs:
            for x, v in r["winner_split_top"][:2]:
                sp[owner.get(x, "none")] += v
        print(f"  held context {c} (A-class {cls(c)}): winner's lift comes from slots owned by "
              + ", ".join(f"{k} {v:+.2f}" for k, v in sp.most_common(4)))
        print(f"  held context {c} (A-class {cls(c)}): ok {np.mean([r['ok'] for r in rs]):.2f}; winners {dict(win)}; "
              f"B registers' r " + " ".join(f"{m}:{mt[m]:+.2f}" for m in b_regs) + "; A registers' r "
              + " ".join(f"{m}:{mt[m]:+.2f}" for m in a_regs))


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]), sys.argv[6])

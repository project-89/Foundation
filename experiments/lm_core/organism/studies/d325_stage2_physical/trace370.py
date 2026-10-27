"""d325 trace (diagnosis only; judged after the verdict, changes nothing): why did the context cue Q lose on seed 370?
Replays d325's context world on one seed exactly as context_world.py does (training and the normal evaluation), and
for every evaluation presentation of a context cue records the winner and, for every memory in use, its key match with
the presented cue and its context drive (the context couplings against the bells at that moment, the drive "drive"
mode adds).
usage: python3 trace370.py SEED OUT.json"""
import json
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate, keys  # noqa: E402
from lm_core.organism.worlds import make_context_world  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../d318_context")]
from context_world import CORE, EVAL_PER_COMBO  # noqa: E402

P, Q, X, Y = 0, 1, 2, 3
EXTRA = {"context_learning": "eligibility", "context_depression": 0.5, "evidence_address": "lit",
         "split_recency": "unit", "split_records": False, "split_inherit": False, "merge": False,
         "context_rule": "leaky", "context_leak": 0.7}


def main(seed, out_path, per_combo=192):
    world = make_context_world(seed, width=64)
    org = gate.make_organism(dict(CORE, context_weight=5.0, context_split_bar=-0.3, context_consistency=0.0, **EXTRA),
                             world, seed)
    body = org.body
    rng = np.random.default_rng([seed, 318])
    combos = [(c, t) for c in (P, Q) for t in (X, Y)]
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    for c, t in order:
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        noisy, mask = world.present(t, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
    erng = np.random.default_rng([seed, 1318])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]
    used = [int(m) for m in np.flatnonzero(org.filing.in_use)]
    rows = []
    for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
        sub = org.substrate
        ctx = sub.context_read * (sub.bank_state[0] - sub.bank_mean)
        drive = {}
        for m in used:
            r = body.register_units(m) - body.first_hidden
            other = np.asarray(sub.bank_slot) != m
            push = body.context_in[r] @ np.where(other, ctx, 0.0)
            drive[m] = [round(float(keys.key_match(body.C, body.register_units(m), body.width, cn[0], cm[0])), 3),
                        round(float(np.mean(np.abs(push))), 3)]
        r = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2318, i, 0]))
        rows.append({"i": i, "cue": c, "target": t, "won": int(r.register), "ok": bool(world.reward(c, r.action)),
                     "drive": {str(m): v for m, v in drive.items()}})
        org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2318, i, 1]))
    with open(out_path, "w") as f:
        json.dump({"seed": seed, "used": used, "rows": rows}, f)
    lost = [x for x in rows if not x["ok"]]
    print(f"seed {seed}: context-cue presentations {len(rows)}, wrong {len(lost)}, winners of the wrong ones "
          f"{sorted(set(x['won'] for x in lost))}")


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])

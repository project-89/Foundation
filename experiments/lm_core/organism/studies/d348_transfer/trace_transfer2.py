"""d348 trace 2 (diagnosis only; DESIGN 11.120): how do A's class registers' bells reach B's onset reading?

Same world, order and organism as transfer_world.py (the wrappers only read). At EVERY target onset, in learning and in
the evaluation, records the normalized reading's mass per slot (the sum of the reading over the slot's 6 bells, the
reading the gain uses), the rows' matches, the previous pair, the routed winner and the outcome; per presentation,
the slots lit at the outcome (learning only: the outcome address). Output for offline analysis; a short summary on
stdout: for B onsets, the reading mass on the A register that owns the current context's A-class against the other
A registers, split by what the previous pair was.
usage: python3 trace_transfer2.py SEED K PARTITION PER_COMBO EXTRA_JSON OUT.json
"""
import collections
import json
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/..")]
from transfer_world import EVAL_PER_COMBO, CORE, make_transfer_world  # noqa: E402


def main(seed, K, partition, per_combo, extra, out_path):
    world, trained_b, held_b = make_transfer_world(seed, K, partition)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    sub, body = org.substrate, org.body
    R = body.registers
    rates = sub.bank_state.shape[1] // R
    now = {"phase": "learn", "kind": None}
    onsets = []
    lit_log = []

    orig_onset = org._gain_onset

    def traced_onset(learn):
        amp = np.abs(sub.bank_state[0])
        a = sub.context_read * (amp - sub.amp_mean)
        n = float(np.linalg.norm(a))
        a = np.asarray(a / n if n > 0.0 else a, float)
        out = orig_onset(learn)
        if now["kind"] == "target":
            onsets.append({"mass": a.reshape(rates, R).sum(axis=0).round(4).tolist(),
                           "match": np.asarray(org._gain_match, float).round(4).tolist()})
        return out

    org._gain_onset = traced_onset
    orig_addr = org._outcome_address

    def traced_addr(register):
        slots = orig_addr(register)
        lit_log.append([now["kind"], int(register), [int(s) for s in slots]])
        return slots

    org._outcome_address = traced_addr

    rng = np.random.default_rng([seed, 348])
    A, B = K, K + 1
    train_combos = [(c, A) for c in range(K)] + [(c, B) for c in trained_b]
    order = [combo for combo in train_combos for _ in range(per_combo)]
    rng.shuffle(order)
    trials = []
    prev = (-1, -1)
    for c, t in order:
        now["kind"] = "context"
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        now["kind"] = "target"
        noisy, mask = world.present(t, rng, 1)
        act, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
        trials.append(["learn", c, t, prev[0], prev[1], int(org.current_register), int(ok)])
        prev = (c, t)

    now["phase"] = "eval"
    combos = [(c, t) for c in range(K) for t in (A, B)]
    erng = np.random.default_rng([seed, 1348])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]
    wins = collections.defaultdict(collections.Counter)
    prev = (-1, -1)
    for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
        now["kind"] = "context"
        r1 = org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 0]))
        wins[int(r1.register)][f"c{c}"] += 1
        now["kind"] = "target"
        r2 = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 1]))
        wins[int(r2.register)]["A" if t == A else "B"] += 1
        trials.append(["eval", c, t, prev[0], prev[1], int(r2.register), int(world.reward_after(c, t, r2.action))])
        prev = (c, t)
    owner = {m: cnt.most_common(1)[0][0] for m, cnt in wins.items()}
    a_regs = sorted(m for m, o in owner.items() if o == "A")
    # A's class owner per context: the A register that answers A after that context most often in the evaluation
    a_owner = {}
    for c in range(K):
        cnt = collections.Counter(tr[5] for tr in trials if tr[0] == "eval" and tr[1] == c and tr[2] == A)
        a_owner[c] = cnt.most_common(1)[0][0] if cnt else -1
    json.dump({"seed": seed, "K": K, "partition": partition, "trained_b": trained_b, "held_b": held_b,
               "owner": {str(k): v for k, v in owner.items()}, "a_owner": a_owner, "trials": trials,
               "onsets": onsets, "lit": lit_log[-20000:], "rows": np.asarray(body.ctx_w, float).round(4).tolist(),
               "rates": rates}, open(out_path, "w"))
    assert len(onsets) == len(trials), (len(onsets), len(trials))
    # summary: at B onsets, reading mass on A's owner of this context vs other A registers, by previous pair
    print(f"seed {seed} {partition}: A registers {a_regs}; A owner per context {a_owner}")
    for ph in ("learn", "eval"):
        groups = collections.defaultdict(list)
        for tr, on in zip(trials, onsets):
            if tr[0] != ph or tr[2] != B:
                continue
            own = a_owner[tr[1]]
            others = [m for m in a_regs if m != own]
            if own < 0 or not others:
                continue
            prev_kind = "prev A same ctx-class" if (tr[4] == A and tr[3] >= 0 and tr[3] % 4 == tr[1] % 4) else \
                ("prev A other class" if tr[4] == A else ("prev B" if tr[4] == B else "none"))
            groups[prev_kind].append((on["mass"][own], np.mean([on["mass"][m] for m in others])))
        for k, v in sorted(groups.items()):
            v = np.array(v)
            print(f"  {ph} B onsets after {k:22s} n={len(v):4d}: mass on A's owner {v[:, 0].mean():+.3f}, "
                  f"on other A registers {v[:, 1].mean():+.3f}")


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]), sys.argv[6])

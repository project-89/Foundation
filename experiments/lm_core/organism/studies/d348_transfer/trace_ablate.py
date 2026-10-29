"""d348 trace 3 (diagnosis only; DESIGN 11.120): which pathway carries A's classes to B in held-out contexts?

Trains exactly as transfer_world.py, then evaluates the same organism four times (learning off), each with its own
fresh evaluation noise streams as transfer_world's (the bank's state carries over between evaluations, as the nulls'):
- "normal";
- "lift": at every B onset, A's registers' input gains are set to the neutral gain after the onset read (no A register
  is lifted or dropped during B's race);
- "bells": at every B onset, A's registers' bells are read as their slow averages (they contribute nothing to the
  reading, so to no row's match), and restored afterwards;
- "echo" (readiness_echo or claim_bells organisms): at every B onset, A's registers' confidence is read as 0, so their
  readiness is 0 and nothing of A reaches B's reading through the echo; restored afterwards. (For claim_bells this
  removes the claims A would strike at the end of B's own presentations, not those struck after the context cue: use
  it with readiness_echo.)
A's registers: those routed for A in the last quarter of learning. Reports A, B trained and B held out per mode.
With TRAIN_MODE "lift" or "bells" the same ablation also acts at every B onset during LEARNING (A's registers then
tracked online: those routed for A so far, at least 5 times).
usage: python3 trace_ablate.py SEED K PARTITION PER_COMBO EXTRA_JSON OUT.json [TRAIN_MODE]
"""
import collections
import json
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/..")]
from transfer_world import EVAL_PER_COMBO, CORE, make_transfer_world  # noqa: E402


def main(seed, K, partition, per_combo, extra, out_path, train_mode="none"):
    world, trained_b, held_b = make_transfer_world(seed, K, partition)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    sub, body = org.substrate, org.body
    R = body.registers
    rng = np.random.default_rng([seed, 348])
    A, B = K, K + 1
    train_combos = [(c, A) for c in range(K)] + [(c, B) for c in trained_b]
    order = [combo for combo in train_combos for _ in range(per_combo)]
    rng.shuffle(order)
    a_routed = collections.Counter()
    a_all = collections.Counter()
    per = len(body.register_units(0))
    neutral = float(getattr(org, "gain_neutral", 0.85))
    state = {"a_regs": [], "a_bells": np.zeros(0, dtype=int)}
    mode = {"m": train_mode, "b_onset": False}
    orig_onset = org._gain_onset

    def set_a(regs):
        state["a_regs"] = regs
        state["a_bells"] = np.array([q for q in range(sub.bank_state.shape[1]) if q % R in set(regs)], dtype=int)

    def onset(learn):
        a_regs, a_bells = state["a_regs"], state["a_bells"]
        if mode["b_onset"] and mode["m"] == "echo" and len(a_regs) and org.filing.confidence is not None:
            saved_c = org.filing.confidence[a_regs].copy()
            org.filing.confidence[a_regs] = 0.0
            out = orig_onset(learn)
            org.filing.confidence[a_regs] = saved_c
            return out
        if mode["b_onset"] and mode["m"] == "bells" and len(a_bells):
            saved = sub.bank_state[0, a_bells].copy()
            z = sub.bank_state[0, a_bells]
            sub.bank_state[0, a_bells] = sub.amp_mean[a_bells] * z / np.maximum(np.abs(z), 1e-300)
            out = orig_onset(learn)
            sub.bank_state[0, a_bells] = saved
            return out
        out = orig_onset(learn)
        if mode["b_onset"] and mode["m"] == "lift":
            g = sub.input_gain.copy()
            for m in a_regs:
                g[body.first_hidden + m * per: body.first_hidden + (m + 1) * per] = neutral
            sub.input_gain = g
        return out

    org._gain_onset = onset
    for i, (c, t) in enumerate(order):
        mode["b_onset"] = False
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        mode["b_onset"] = t == B and train_mode != "none"
        noisy, mask = world.present(t, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
        mode["b_onset"] = False
        if t == A:
            a_all[int(org.current_register)] += 1
            if train_mode != "none" and a_all[int(org.current_register)] == 5:
                set_a(sorted(m for m, n in a_all.items() if n >= 5))
            if i >= 3 * len(order) // 4:
                a_routed[int(org.current_register)] += 1
    set_a(sorted(m for m, n in a_routed.items() if n >= 5))
    a_regs = state["a_regs"]
    combos = [(c, t) for c in range(K) for t in (A, B)]
    erng = np.random.default_rng([seed, 1348])
    pairs = [combo for combo in combos for _ in range(EVAL_PER_COMBO)]
    erng.shuffle(pairs)
    presentations = [(world.present(c, erng, 1), world.present(t, erng, 1)) for c, t in pairs]
    out = {"seed": seed, "partition": partition, "a_regs": a_regs, "held_b": held_b, "trained_b": trained_b,
           "train_mode": train_mode}
    for m in ("normal", "lift", "bells", "echo"):
        mode["m"] = m
        right = collections.defaultdict(list)
        for i, ((c, t), ((cn, cm), (tn, tm))) in enumerate(zip(pairs, presentations)):
            mode["b_onset"] = False
            org.respond(cn[0], cm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 0]))
            mode["b_onset"] = t == B
            r = org.respond(tn[0], tm[0], learn=False, rng=np.random.default_rng([seed, 2348, i, 1]))
            ok = world.reward_after(c, t, r.action)
            right["A" if t == A else ("B_held" if c in held_b else "B_trained")].append(ok)
        out[m] = {k: float(np.mean(v)) for k, v in right.items()}
        print(f"seed {seed} {partition} train {train_mode} eval {m:6s}: " + ", ".join(f"{k} {v:.3f}" for k, v in sorted(out[m].items())), flush=True)
    json.dump(out, open(out_path, "w"))


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]), sys.argv[6],
         sys.argv[7] if len(sys.argv) > 7 else "none")

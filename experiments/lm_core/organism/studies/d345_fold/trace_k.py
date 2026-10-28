"""d345 (DESIGN 11.117): the K-context world, traced. Development, no claim.

The world, training order and organism of context_world_k.py (FG and whatever EXTRA_JSON adds); learning only, no
evaluation. The trace is output only: it reads the organism after each step and never changes it.

Per learning trial (context and target presentations alike):
  kind ("c" or "t"), pair index, context, target, rewarded, the routed register, slots in use, and for every slot lit
  at the outcome: the cue its key matches best and that match, its stored answer, its onset gain, context match W.a and
  row length |W| (target trials), and whether its answer is the right one for this pair.
Per target onset: the context reading a (the unit vector the gain reads): per-context sums over all trials, and every
  SAMPLE_EVERY-th vector with its context.

usage: python3 trace_k.py SEED K OUT_PREFIX PER_COMBO EXTRA_JSON   ->  OUT_PREFIX.json, OUT_PREFIX.npz
"""
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.keys import all_key_matches, cue_pattern  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../d326_context_scale")]
from context_world_k import CORE  # noqa: E402

SAMPLE_EVERY = 4


def main(seed, K, prefix, per_combo, extra, T=2):
    t0 = time.time()
    world = make_context_world_k(seed, K, T, width=64)
    org = gate.make_organism(dict(CORE, **extra), world, seed, 0)
    body, filing = org.body, org.filing
    full = np.ones(body.width, bool)
    patterns = [cue_pattern(world.cue_codes[q], full) for q in range(K + T)]

    onset = {"gain": None, "match": None, "a": None, "rowlen": None}
    orig_onset = org._gain_onset

    def traced_onset(learn):
        orig_onset(learn)
        per = len(body.register_units(0))
        onset["gain"] = np.asarray(org.substrate.input_gain)[body.first_hidden::per][:body.registers].copy()
        onset["match"] = None if org._gain_match is None else np.asarray(org._gain_match).copy()
        onset["a"] = None if getattr(org, "_gain_tag", None) is None else np.asarray(org._gain_tag).copy()
        onset["rowlen"] = np.linalg.norm(body.ctx_w, axis=1)

    org._gain_onset = traced_onset

    seen = {"lit": None}
    orig_address = org._outcome_address

    def traced_address(register):
        slots = orig_address(register)
        seen["lit"] = (int(register), list(slots))
        return slots

    org._outcome_address = traced_address

    rng = np.random.default_rng([seed, 326])
    contexts, targets = list(range(K)), list(range(K, K + T))
    combos = [(c, t) for c in contexts for t in targets]
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)

    events = []
    a_sum = {c: None for c in contexts}
    a_n = {c: 0 for c in contexts}
    a_samples, a_ctx, a_idx = [], [], []

    def describe(kind, i, c, t, ok, right):
        reg, lit = seen["lit"] if seen["lit"] is not None else (-1, [])
        C = body.C
        rows = []
        if lit:
            km = np.array([all_key_matches(C, body, p)[lit] for p in patterns])     # cues x lit slots
            for j, m in enumerate(lit):
                ans = int(filing.stored_answer(C, body.register_units(m)))
                g = onset["gain"][m] if (kind == "t" and onset["gain"] is not None) else None
                w = onset["match"][m] if (kind == "t" and onset["match"] is not None) else None
                n = onset["rowlen"][m] if (kind == "t" and onset["rowlen"] is not None) else None
                rows.append([int(m), int(np.argmax(km[:, j])), round(float(km[:, j].max()), 3), ans,
                             None if g is None else round(float(g), 3), None if w is None else round(float(w), 3),
                             int(ans == right), None if n is None else round(float(n), 3)])
        events.append([kind, i, c, t, int(ok), reg, int(filing.in_use.sum()), rows])

    for i, (c, t) in enumerate(order):
        noisy, mask = world.present(c, rng, 1)
        seen["lit"] = None
        ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))[1])
        describe("c", i, c, -1, ok, int(world.rule[c]))
        noisy, mask = world.present(t, rng, 1)
        seen["lit"] = None
        onset.update(gain=None, match=None, a=None, rowlen=None)
        ok = int(org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))[1])
        if onset["a"] is not None:
            a = onset["a"].astype(float)
            a_sum[c] = a.copy() if a_sum[c] is None else a_sum[c] + a
            a_n[c] += 1
            if i % SAMPLE_EVERY == 0:
                a_samples.append(a.astype(np.float32))
                a_ctx.append(c)
                a_idx.append(i)
        describe("t", i, c, t, ok, int(world.context_rule[(c, t)]))
        if i % 2000 == 0:
            print(f"{i}/{len(order)} in_use {int(filing.in_use.sum())} ({time.time() - t0:.0f}s)", flush=True)

    out = {"seed": seed, "K": K, "T": T, "per_combo": per_combo, "extra": extra,
           "registers": int(body.registers), "context_rule": {f"{c}_{t}": int(world.context_rule[(c, t)])
                                                              for c, t in combos},
           "rule": {str(q): int(world.rule[q]) for q in contexts},
           "fields": ["kind", "i", "context", "target", "rewarded", "routed", "in_use",
                      "lit: [slot, best cue, its match, stored answer, onset gain, W.a, answer right, |W|]"],
           "events": events, "stats": {k: v for k, v in filing.stats.items() if isinstance(v, (int, float))},
           "seconds": time.time() - t0}
    with open(prefix + ".json", "w") as f:
        json.dump(out, f)
    dim = len(next(v for v in a_sum.values() if v is not None))
    np.savez_compressed(prefix + ".npz",
                        a_sum=np.array([a_sum[c] if a_sum[c] is not None else np.zeros(dim) for c in contexts]),
                        a_n=np.array([a_n[c] for c in contexts]),
                        a_samples=np.array(a_samples), a_ctx=np.array(a_ctx), a_idx=np.array(a_idx))
    print(f"done {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]))

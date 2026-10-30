"""d371 (DESIGN 11.140; development): what sets the history horizon? A read-only trace of one d369 run.

Runs history_world.main exactly as d369 did (the same seed, depth, organism, learning and evaluation), with read-only
hooks on the organism:
  - at the onset of every evaluation item (learning off): the bank's reading before normalization,
    context_read x (|bells| - their slow average), taken just before the organism reads it, and every slot's match W.a
    (the organism's own, read just after);
  - after every evaluation answer: the answering slot and the action.
At the end it saves the normal evaluation's target onsets (the first of the three evaluations), the rows (ctx_w), the
slots in use and the bank's layout to OUT_PREFIX.npz, and the run's JSON to OUT_PREFIX.json. The hooks read and copy;
they write nothing to the organism and draw no random numbers, so the JSON must equal the reference (d369's) in every
key but "seconds". The check is printed.
usage: python3 trace_d371.py SEED DEPTH REF_JSON OUT_PREFIX EXTRA_JSON [PER_COMBO]
"""
import json
import os
import sys

import numpy as np

sys.path[:0] = [os.path.abspath(__file__ + "/../../d369_history")]
import history_world as hw  # noqa: E402

K, T = 8, 2
HOOKED = {"onsets": [], "answers": []}


def hooked(make):
    def make_organism(*args, **kwargs):
        org = make(*args, **kwargs)
        HOOKED["org"] = org
        onset, respond = org._gain_onset, org.respond

        def gain_onset(learn):
            raw = None
            if not learn:
                sub = org.substrate
                raw = (sub.context_read * (np.abs(sub.bank_state[0]) - sub.amp_mean)).copy()
            onset(learn)
            if not learn:
                HOOKED["onsets"].append((raw, np.array(org._gain_match, dtype=float).copy()))

        def respond_hooked(cue, mask, learn=True, rng=None):
            r = respond(cue, mask, learn=learn, rng=rng)
            if not learn:
                HOOKED["answers"].append((int(r.register), int(r.action)))
            return r

        org._gain_onset, org.respond = gain_onset, respond_hooked
        return org
    return make_organism


def main(seed, depth, ref_path, prefix, extra, per_combo=384):
    hw.gate.make_organism = hooked(hw.gate.make_organism)
    hw.main(seed, K, depth, prefix + ".json", per_combo, extra)
    mine, ref = json.load(open(prefix + ".json")), json.load(open(ref_path))
    diff = sorted(k for k in set(mine) | set(ref) if k != "seconds" and mine.get(k) != ref.get(k))
    print("identity: the run reproduces the reference exactly" if not diff else f"identity: DIFFERS in {diff}",
          flush=True)

    world, fillers = hw.make_history_world(seed, K, depth, T, width=64)
    combos = [(c, t) for c in range(K) for t in range(K, K + T)]
    pairs = [combo for combo in combos for _ in range(hw.EVAL_PER_COMBO)]
    np.random.default_rng([seed, 1326]).shuffle(pairs)          # history_world.main's evaluation order
    group, n = depth + 1, len(pairs)
    onsets, answers = HOOKED["onsets"], HOOKED["answers"]
    assert len(onsets) == len(answers) == 3 * n * group, (len(onsets), len(answers), 3 * n * group)
    tgt_i = [i * group + depth for i in range(n)]                # the normal evaluation: the first n groups
    raw = np.array([onsets[j][0] for j in tgt_i])
    match = np.array([onsets[j][1] for j in tgt_i])
    reg = np.array([answers[j][0] for j in tgt_i])
    act = np.array([answers[j][1] for j in tgt_i])
    ctx_reg = np.array([answers[i * group][0] for i in range(n)])
    fill_reg = np.array([[answers[i * group + 1 + j][0] for j in range(depth - 1)] for i in range(n)],
                        dtype=int).reshape(n, depth - 1)
    ctx = np.array([c for c, _ in pairs])
    tgt = np.array([t for _, t in pairs])
    right = np.array([float(world.reward_after(c, t, a)) for (c, t), a in zip(pairs, act)])
    if abs(right.mean() - mine["eval"]["target"]) > 1e-12:
        print(f"WARNING: traced targets {right.mean():.6f} against the run's {mine['eval']['target']:.6f}")
    org = HOOKED["org"]
    sub = org.substrate
    np.savez_compressed(
        prefix + ".npz", raw=raw, match=match, reg=reg, act=act, right=right, ctx=ctx, tgt=tgt, cls=ctx % 4,
        ctx_reg=ctx_reg, fill_reg=fill_reg, ctx_w=np.array(org.body.ctx_w, dtype=float),
        in_use=np.array(org.filing.in_use, dtype=bool), bank_slot=np.array(sub.bank_slot),
        bank_rates=np.repeat(np.asarray(org.bank_rates, float), len(sub.bank_slot) // len(org.bank_rates)),
        context_read=np.array(sub.context_read, dtype=float), gain_bar=float(org.gain_bar),
        gain_ramp=float(org.gain_ramp if getattr(org, "gain_ramp", None) is not None else 1.0 - org.gain_bar),
        seed=seed, depth=depth, identical=not diff)
    print(f"saved {prefix}.npz: {n} target onsets, traced targets {right.mean():.3f}", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], sys.argv[4], json.loads(sys.argv[5]),
         int(sys.argv[6]) if len(sys.argv) > 6 else 384)

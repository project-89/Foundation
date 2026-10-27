"""d319 trace 3 (diagnosis only; the verdict stands): are the failing parents' context rows SHORT or MISALIGNED?

Found while reading dynamics.run() for the next design: with context_consistency > 0 the step loop's context rows are
the body's rows times each memory's consistency factor g, and after any plastic run (every accepted presentation's
tuning window) the rows of every lit unit are written back into the body, still multiplied by g, even when the context
is not plastic. A rewarded write rescales the row to its full length; a failure leaves it shrunk, and failures compound
(g^k). Trace 2 read the parents' small push as rows "nearly orthogonal" to the bells; this replay separates length from
direction. Replays training exactly as context_world.py does (reads state only) and records, before every target trial,
for each memory in use whose key matches the cue (>= 0.25): its row length over the context length (mean over its two
units), the cosine of its rows with the bells it hears (in phase with its key's push), g, and its last outcome.
usage: python3 trace_shrink.py SEED OUT.json
"""
import json
import sys
import time

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate, keys  # noqa: E402
from lm_core.organism.worlds import make_context_world  # noqa: E402
from trace_cascade import CORE, P, Q, X, Y, PER_COMBO, W, BAR, CONS  # noqa: E402


def main(seed, out_path):
    t0 = time.time()
    world = make_context_world(seed, width=64)
    org = gate.make_organism(dict(CORE, context_weight=W, context_split_bar=BAR, context_consistency=CONS),
                             world, seed)
    body, sub = org.body, org.substrate
    fh, width = body.first_hidden, body.width
    slot = np.asarray(sub.bank_slot)
    L0 = sub.context_length
    rng = np.random.default_rng([seed, 318])
    combos = [(c, t) for c in (P, Q) for t in (X, Y)]
    order = [combo for combo in combos for _ in range(PER_COMBO)]
    rng.shuffle(order)
    last_outcome = {}
    splits, rows_out = [], []

    def consistency():
        n = body.context_success_n
        size = np.linalg.norm(body.context_success, axis=1) / np.maximum(1.0 - 0.7 ** n, 1e-12)
        return np.where(n > 0, np.minimum(size, 1.0), 1.0) ** CONS

    def candidates(cue, mask):
        pattern = keys.cue_pattern(cue, mask)
        x = sub.context_read * (sub.bank_state[0] - sub.bank_mean)
        g = consistency()
        out = []
        for m in np.flatnonzero(org.filing.in_use):
            m = int(m)
            units = body.register_units(m)
            match = keys.key_match(body.C, units, width, cue, mask)
            if match < 0.25:
                continue
            kd = body.C[np.ix_(units, np.arange(width))] @ pattern
            xm = np.where(slot != m, x, 0.0)
            R = body.context_in[units - fh]
            lengths = np.linalg.norm(R, axis=1)
            length = float(lengths.mean() / L0)
            push = R @ xm
            inphase = np.real(push * np.conj(kd)) / np.maximum(np.abs(kd), 1e-300)
            cos = float(np.mean(inphase / np.maximum(lengths * np.linalg.norm(xm), 1e-300)))
            out.append([m, round(match, 4), round(length, 4), round(cos, 4), round(float(g[m]), 3),
                        round(float(g[m] * inphase.sum()), 4), last_outcome.get(m, -1)])
        return out

    split_search = org._split_search

    def traced_split(cue, mask, parent=None):
        new = split_search(cue, mask, parent=parent)
        if new is not None:
            splits.append([org._trials, int(parent), int(new)])
        return new

    org._split_search = traced_split
    for c, t in order:
        noisy, mask = world.present(c, rng, 1)
        _, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        if org.last_search_accepted or True:
            last_outcome[int(org.current_register)] = int(ok)
        noisy, mask = world.present(t, rng, 1)
        cand = candidates(noisy[0], mask[0])
        _, ok = org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
        last_outcome[int(org.current_register)] = int(ok)
        rows_out.append({"trial": org._trials, "c": c, "t": t, "won": int(org.current_register), "ok": bool(ok),
                         "cand": cand})
    with open(out_path, "w") as f:
        json.dump({"seed": seed, "splits": splits, "trials": rows_out, "seconds": time.time() - t0}, f)
    print(f"seed {seed}: {len(splits)} splits, {time.time() - t0:.0f}s", flush=True)


if __name__ == "__main__":
    main(int(sys.argv[1]), sys.argv[2])

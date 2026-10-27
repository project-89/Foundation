"""d327 diagnostic (DESIGN 11.107; development, no claim): THE CONTEXT'S GEOMETRY, the margin ContextCapacity.bar_exact
needs (contexts overlapping by at most mu, readings within eps of their context, mu + 2 eps < 1).

Runs the K-context world with an organism (EXTRA_JSON) and, at every TARGET onset during training, records the bells'
reading under several READS:
  amp      the gain mode's: envelopes relative to their slow averages, through the loss channel (organism._gain_onset)
  amp_fast the same, fast bells only (each slot's fastest bell)
  amp_raw  envelopes through the loss channel, no adaptation
  cpx      the drive mode's: complex bells relative to their slow average, through the loss channel
For each read: each context's centroid (the mean of its readings, unit length), and for every reading its cosine with
its own context's centroid ("own") and with every other centroid ("foreign"). Reports the quantiles and the
separation, and the largest overlap between centroids (mu). A bar can split exactly when own and foreign do not overlap.
usage: python3 context_geometry.py SEED K OUT.json PER_COMBO EXTRA_JSON"""
import json
import sys

import numpy as np

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/../../../../..")]
from lm_core.organism import gate  # noqa: E402
from lm_core.organism.worlds import make_context_world_k  # noqa: E402

sys.path[:0] = [__import__("os").path.abspath(__file__ + "/..")]
from context_world_k import CORE  # noqa: E402


def main(seed, K, out_path, per_combo, extra):
    world = make_context_world_k(seed, K, 2, width=64)
    org = gate.make_organism(dict(CORE, **extra), world, seed)
    sub = org.substrate
    slot = np.asarray(sub.bank_slot)
    bells = len(org.bank_rates)
    fastest = np.zeros(sub.bank_state.shape[1], bool)
    fastest[::bells] = True                                   # each slot's row starts with its fastest bell
    amp_mean = np.zeros(sub.bank_state.shape[1])
    reads = {k: [] for k in ("amp", "amp_fast", "amp_raw", "cpx")}
    labels = []
    rng = np.random.default_rng([seed, 326])
    combos = [(c, t) for c in range(K) for t in range(K, K + 2)]
    order = [combo for combo in combos for _ in range(per_combo)]
    rng.shuffle(order)
    for c, t in order:
        noisy, mask = world.present(c, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c: world.reward(c, a))
        amp = np.abs(sub.bank_state[0])
        if getattr(sub, "amp_mean", None) is not None:
            am = sub.amp_mean
        else:
            am = amp_mean
            amp_mean += (amp - amp_mean) / 100.0
        a = sub.context_read * (amp - am)
        reads["amp"].append(a)
        reads["amp_fast"].append(np.where(fastest, a, 0.0))
        reads["amp_raw"].append(sub.context_read * amp)
        z = sub.context_read * (sub.bank_state[0] - sub.bank_mean) if getattr(sub, "bank_mean", None) is not None \
            else sub.context_read * sub.bank_state[0]
        reads["cpx"].append(np.concatenate([z.real, z.imag]))
        labels.append(c)
        noisy, mask = world.present(t, rng, 1)
        org.learn_from_reward(noisy[0], mask[0], lambda a, c=c, t=t: world.reward_after(c, t, a))
    labels = np.array(labels)
    np.savez_compressed(out_path.replace(".json", ".npz"), labels=labels, **{k: np.array(v) for k, v in reads.items()})
    out = {"seed": seed, "K": K, "extra": extra, "reads": {}}
    half = len(labels) // 2                                    # the second half: after adaptation has settled
    for name, xs in reads.items():
        X = np.array(xs)[half:]
        L = labels[half:]
        X = X / np.maximum(np.linalg.norm(X, axis=1, keepdims=True), 1e-12)
        cent = np.array([X[L == k].mean(axis=0) for k in range(K)])
        cent = cent / np.maximum(np.linalg.norm(cent, axis=1, keepdims=True), 1e-12)
        cos = X @ cent.T
        own = cos[np.arange(len(L)), L]
        foreign = np.concatenate([np.delete(cos[i], L[i]) for i in range(len(L))])
        G = cent @ cent.T
        mu = float(np.max(np.abs(G[~np.eye(K, dtype=bool)]))) if K > 1 else 0.0
        q = lambda v: [round(float(np.quantile(v, p)), 3) for p in (0.05, 0.25, 0.5, 0.75, 0.95)]
        out["reads"][name] = {"own": q(own), "foreign": q(foreign), "mu": round(mu, 3),
                              "gap_5_95": round(float(np.quantile(own, 0.05) - np.quantile(foreign, 0.95)), 3)}
        print(f"{name:9s} own {q(own)} foreign {q(foreign)} mu {mu:.3f} gap(own 5% - foreign 95%) "
              f"{out['reads'][name]['gap_5_95']:+.3f}", flush=True)
    with open(out_path, "w") as f:
        json.dump(out, f)


if __name__ == "__main__":
    main(int(sys.argv[1]), int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), json.loads(sys.argv[5]))

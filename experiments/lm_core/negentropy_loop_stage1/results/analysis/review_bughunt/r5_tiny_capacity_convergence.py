#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC. Adversarial review of bughunt.md, R5: are the tiny 'exact optimum'
capacity fits (bughunt d3_tiny.py mode capacity_<n_hid>, TRAIN world) converged and init-independent?

The bughunt ran ONE init (seed 0) and 800 Adam steps (lr 0.05) per fit and called the result the
exact optimum. This script copies its tiny_T3 world, setup, and Adam loop verbatim, imports its
TinyExact engine read-only (bughunt/tiny_exact.py), and for one (n_hid, init seed) records KL,
exact gradient rms and exact-predictive val / val_heldout bits at 800 steps (seed 0 must reproduce
the bughunt's numbers) and after continuing to 1600 steps. VAL only.
Writes only results/analysis/review_bughunt/r5_tiny_cap_nh<n>_s<seed>.json.
usage: r5_tiny_capacity_convergence.py N_HID SEED ITERS
"""
import json
import os
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "VECLIB_MAXIMUM_THREADS"):
    os.environ.setdefault(_v, "1")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, ROOT)
sys.path.insert(0, os.path.join(ROOT, "results", "analysis", "bughunt"))
from negloop.metrics import empirical_prior, info_summary  # noqa: E402
from negloop.world import PrototypeWorld  # noqa: E402
from tiny_exact import TinyExact  # noqa: E402

n_hid, seed, ITERS = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
t0 = time.perf_counter()


def tiny_T3(seed=12):  # verbatim from bughunt/d3_tiny.py
    r = np.random.default_rng(seed)
    blocks = [np.array([0, 1]), np.array([2, 3])]
    protos = [r.uniform(-np.pi, np.pi, size=(4, 2)) for _ in blocks]
    allc = np.array([(a, b) for a in range(4) for b in range(4)])
    sigma = r.permutation(4)
    held = {(a, int(sigma[a])) for a in range(4)}
    held_arr = np.array(sorted(held))
    train_arr = np.array([tuple(c) for c in allc if tuple(c) not in held])
    mk = lambda cmb, nm: PrototypeWorld(4, blocks, protos, cmb, kappa=4.0, kappa_cue=8.0, name=nm)
    wt, wh, wf = mk(train_arr, "train"), mk(held_arr, "held"), mk(allc, "fact")
    return {"world": wt, "train_world": wt, "tgt": np.array([1, 3]),
            "worlds": {"train": wt, "held": wh, "fact": wf}}


def eval_set(world, n, mask, s):  # verbatim
    r = np.random.default_rng(s)
    x = world.sample(n, r)
    cue = world.make_cues(x, mask, r)
    return (cue, mask.copy(), x[:, ~mask].copy())


tw = tiny_T3()
mask = np.ones(4, dtype=bool); mask[tw["tgt"]] = False
stream = tw["train_world"].sample(3000, np.random.default_rng(np.random.SeedSequence([7, len("tT3")])))
prior = empirical_prior(stream, tw["tgt"], 16)
sets = {"val": eval_set(tw["train_world"], 300, mask, 101),
        "val_heldout": eval_set(tw["worlds"]["held"], 300, mask, 102)}
te = TinyExact(4, n_hid, 20)
world = tw["worlds"]["train"]

# Adam loop verbatim from bughunt adam_fit (lam 0, lr 0.05, init_scale 0.1), with checkpoints
lr, init_scale, lam = 0.05, 0.1, 0.0
N = 4 + n_hid
r = np.random.default_rng(seed)
K = np.triu(init_scale * r.standard_normal((N, N)), 1); K = K + K.T
L = np.triu(init_scale * r.standard_normal((N, N)), 1); L = L - L.T
K[4:, 4:] = 0; L[4:, 4:] = 0
p = {"K": K, "L": L, "J": None, "h": np.zeros(N, dtype=complex)}
mK = np.zeros_like(K); vK = np.zeros_like(K); mL = np.zeros_like(L); vL = np.zeros_like(L)
mh = np.zeros(2 * N); vh = np.zeros(2 * N)
b1, b2, eps = 0.9, 0.999, 1e-8
iu = np.triu_indices(N, 1)
out = {"label": "EXPLORATORY/POST-HOC review of bughunt.md (R5)", "n_hid": n_hid, "init_seed": seed,
       "rows": []}
CPS = sorted({c for c in (200, 400, 800, 1600, ITERS) if c <= ITERS})
for t in range(1, ITERS + 1):
    Cw, mw = te.world_stats(p, world)
    Cf, mf = te.model_stats(p)
    dC = Cw - Cf
    gK = dC.real - lam * p["K"]; gL = dC.imag - lam * p["L"]
    gh = np.concatenate([(mw - mf).real, (mw - mf).imag]) - lam * np.concatenate([p["h"].real, p["h"].imag])
    if t - 1 in CPS:
        pass
    for g, m_, v_, key in ((gK, mK, vK, "K"), (gL, mL, vL, "L")):
        m_ *= b1; m_ += (1 - b1) * g; v_ *= b2; v_ += (1 - b2) * g * g
        step = lr * (m_ / (1 - b1 ** t)) / (np.sqrt(v_ / (1 - b2 ** t)) + eps)
        p[key] = p[key] + step
    p["K"] = 0.5 * (p["K"] + p["K"].T); np.fill_diagonal(p["K"], 0); p["K"][4:, 4:] = 0
    p["L"] = 0.5 * (p["L"] - p["L"].T); np.fill_diagonal(p["L"], 0); p["L"][4:, 4:] = 0
    mh *= b1; mh += (1 - b1) * gh; vh *= b2; vh += (1 - b2) * gh * gh
    sh = lr * (mh / (1 - b1 ** t)) / (np.sqrt(vh / (1 - b2 ** t)) + eps)
    p["h"] = p["h"] + sh[:N] + 1j * sh[N:]
    if t in CPS:
        Cw2, mw2 = te.world_stats(p, world)
        Cf2, mf2 = te.model_stats(p)
        d2 = Cw2 - Cf2
        # gradient over the FREE parameters only (hidden-hidden pinned at 0)
        free_pairs = [(i, j) for i, j in zip(*iu) if not (i >= 4 and j >= 4)]
        gv = np.concatenate([[d2.real[i, j] for i, j in free_pairs], [d2.imag[i, j] for i, j in free_pairs],
                             (mw2 - mf2).real, (mw2 - mf2).imag])
        row = {"iter": t, "kl_bits_train": te.kl_bits(p, world),
               "grad_rms": float(np.sqrt(np.mean(gv ** 2))), "grad_max": float(np.max(np.abs(gv))),
               "bits": {sn: info_summary(te.predictive(p, es[0], es[1]), es[2], prior)["bits"]
                        for sn, es in sets.items()},
               "t": time.perf_counter() - t0}
        out["rows"].append(row)
        print(json.dumps(row), flush=True)
json.dump(out, open(os.path.join(HERE, f"r5_tiny_cap_nh{n_hid}_s{seed}.json"), "w"), indent=1)
print("done", time.perf_counter() - t0, flush=True)

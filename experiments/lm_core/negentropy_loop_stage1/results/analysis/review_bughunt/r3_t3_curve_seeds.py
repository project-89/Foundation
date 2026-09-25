#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC. Adversarial review of bughunt.md, check R3 (T3 learning curve, seeds).

Replicates bughunt d1's extended T3 learning curve (selected hp, frozen train stream followed by
6000 fresh TRAIN-world samples drawn with the same extension rng SeedSequence([0, 99])) for one
arm and one learner seed, and at n = 3000, 6000, 9000 records:
  * per-item VAL bits on val (in-distribution) and val_heldout (diagnostics-only), predict rng
    = run_stage1.rng_val(0), so items are paired across checkpoints and seeds;
  * (oscillator arms) equilibrium mass on held-out combos, 256 fresh chains, 1000 + 4000 steps.
VAL only; the test split is not touched. Imports negloop read-only; no bytecode.
Writes only results/analysis/review_bughunt/r3_T3_<arm>_s<seed>.npz/.json.
usage: r3_t3_curve_seeds.py ARM SEED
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
from negloop.body import EnergyModel  # noqa: E402
from negloop.learners import ARMS  # noqa: E402
from negloop.metrics import info_summary, predictive_info_items  # noqa: E402
from negloop.world import make_task  # noqa: E402

arm, seed = sys.argv[1], int(sys.argv[2])
HP = {"A1_replica": {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5},     # frozen T3 selection
      "C_gaussian_twin": {"eta": 0.005, "lam": 0.0001, "n_hid": 6, "init_scale": 0.5}}[arm]
t0 = time.perf_counter()
tk = make_task("T3", {"n_train": 3000}, 0)
nv = tk["n_vis"]
w = tk["worlds"]["train"]
more = w.sample(6000, np.random.default_rng(np.random.SeedSequence([0, 99])))
stream = np.concatenate([tk["train_stream"], more])
wf = tk["worlds"]["factorized"]
MU = wf.mu
train_set = set(map(tuple, tk["train_combos"]))
held = np.array([tuple(cb) not in train_set for cb in wf.combos])


def rng_val():
    return np.random.default_rng(np.random.SeedSequence([0, 5, 0]))


def eq_mass(p, rng):
    model = EnergyModel(p)
    N = p["K"].shape[0]
    th = rng.uniform(-np.pi, np.pi, (256, N))
    z = np.exp(1j * th)
    ns = np.sqrt(2 * 0.02)
    labs = []
    for s in range(5000):
        th = th - model.grad_z(z) * 0.02 + ns * rng.standard_normal(th.shape)
        z = np.exp(1j * th)
        if s >= 1000 and s % 10 == 0:
            labs.append(np.argmax(np.cos(np.angle(z)[:, None, :nv] - MU[None]).sum(-1), axis=1))
    labs = np.array(labs)
    return float(held[labs].mean())


lrn = ARMS[arm](nv, dict(HP), seed)
out = {"label": "EXPLORATORY/POST-HOC review of bughunt.md (R3)", "arm": arm, "seed": seed, "hp": HP,
       "curve": []}
items = {}
i = 0
for cp in (3000, 6000, 9000):
    while i < cp:
        lrn.observe(np.asarray(stream[i], dtype=float))
        i += 1
    row = {"n": cp}
    for sname in ("val", "val_heldout"):
        cue, mask, tg = tk[sname]
        probs = lrn.predict(cue, mask, 16, rng_val())
        s = info_summary(probs, tg, tk["prior"])
        row[sname] = float(s["bits"])
        items[f"{sname}/n{cp}"] = predictive_info_items(probs, tg, tk["prior"]).mean(1)
    if hasattr(lrn, "body") and arm != "C_gaussian_twin":
        row["eq_mass_heldout"] = eq_mass(lrn.body.params, np.random.default_rng(1357 + seed))
    row["t"] = time.perf_counter() - t0
    out["curve"].append(row)
    print(json.dumps(row), flush=True)
np.savez(os.path.join(HERE, f"r3_T3_{arm}_s{seed}.npz"), **items)
json.dump(out, open(os.path.join(HERE, f"r3_T3_{arm}_s{seed}.json"), "w"), indent=1)
print("done", time.perf_counter() - t0, flush=True)

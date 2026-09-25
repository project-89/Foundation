#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC. Adversarial review of bughunt.md, check R2 (T3 mechanism).

The bughunt attributes A1's T3 failure to maximum-likelihood fitting of the TRAIN distribution
(the model learns the cross-block exclusion of the held-out combos). If that were the operative
mechanism at n = 3000, further training on the train world should push the model's equilibrium
mass on held-out combos DOWN and held-out val bits toward the train-world-lookup Bayes reference.

This script reads the bughunt's own A1 checkpoints (bughunt/params_T3_sel.pkl: selected hp,
learner seed 0, stream extended with fresh train-world samples to 9000) and, at every
checkpoint, measures (fresh chains, 256 x (1000 burn + 4000 steps), dt 0.02, every 10th):
  * equilibrium mass on held-out combos (nearest-combo labels, as in bughunt d2),
  * the full-scale Bayes references on val and val_heldout (train-world lookup, factorized),
and joins the held-out / in-dist val bits recorded in bughunt/d1_T3_sel.json. VAL sets only.
Imports negloop read-only. Writes only results/analysis/review_bughunt/r2_t3_trajectory.json.
"""
import json
import os
import pickle
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, ROOT)
from negloop.body import EnergyModel  # noqa: E402
from negloop.metrics import bayes_ceiling  # noqa: E402
from negloop.world import make_task  # noqa: E402

BH = os.path.join(ROOT, "results", "analysis", "bughunt")
t0 = time.perf_counter()
tk = make_task("T3", {"n_train": 3000}, 0)
nv = tk["n_vis"]
wf = tk["worlds"]["factorized"]
MU = wf.mu
train_set = set(map(tuple, tk["train_combos"]))
held = np.array([tuple(cb) not in train_set for cb in wf.combos])

out = {"label": "EXPLORATORY/POST-HOC review of bughunt.md (R2)", "bayes": {}, "curve": []}
for sname in ("val", "val_heldout"):
    cue, mask, tg = tk[sname]
    for wname in ("train", "factorized", "heldout"):
        b = bayes_ceiling(tk["worlds"][wname], cue, mask, tg, tk["prior"], 16)
        out["bayes"][f"{sname}|{wname}"] = float(b["bits"])
# data labelling floor: fraction of TRAIN-world samples whose nearest combo is a held-out combo
xs = tk["train_stream"]
lab = np.argmax(np.cos(xs[:, None, :] - MU[None]).sum(-1), axis=1)
out["train_stream_mass_labelled_heldout"] = float(held[lab].mean())
print("bayes", out["bayes"], "floor", out["train_stream_mass_labelled_heldout"], flush=True)

snaps = pickle.load(open(os.path.join(BH, "params_T3_sel.pkl"), "rb"))
d1 = json.load(open(os.path.join(BH, "d1_T3_sel.json")))
d1c = {row["n"]: row for row in d1["curve"]}
rng = np.random.default_rng(2468)
ns = np.sqrt(2 * 0.02)
for n in sorted(snaps):
    p = snaps[n]
    model = EnergyModel(p)
    N = p["K"].shape[0]
    th = rng.uniform(-np.pi, np.pi, (256, N))
    z = np.exp(1j * th)
    labs = []
    for s in range(5000):
        th = th - model.grad_z(z) * 0.02 + ns * rng.standard_normal(th.shape)
        z = np.exp(1j * th)
        if s >= 1000 and s % 10 == 0:
            labs.append(np.argmax(np.cos(np.angle(z)[:, None, :nv] - MU[None]).sum(-1), axis=1))
    labs = np.array(labs)
    occ = np.bincount(labs.ravel(), minlength=len(MU)) / labs.size
    # between-chain SE of the held-out mass (chain = unit)
    per_chain = held[labs].mean(0)
    row = {"n": n, "eq_mass_heldout": float(occ[held].sum()),
           "eq_mass_heldout_se_chains": float(per_chain.std(ddof=1) / np.sqrt(len(per_chain))),
           "eq_occupancy": occ.tolist(),
           "val_bits_d1": d1c.get(n, {}).get("val", {}).get("bits"),
           "val_heldout_bits_d1": d1c.get(n, {}).get("val_heldout", {}).get("bits"),
           "t": time.perf_counter() - t0}
    out["curve"].append(row)
    print({k: (round(v, 4) if isinstance(v, float) else v) for k, v in row.items() if k != "eq_occupancy"},
          flush=True)
json.dump(out, open(os.path.join(HERE, "r2_t3_trajectory.json"), "w"), indent=1)
print("done", time.perf_counter() - t0)

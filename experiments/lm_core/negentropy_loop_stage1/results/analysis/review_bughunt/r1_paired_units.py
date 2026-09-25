#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC. Adversarial review of bughunt.md, check R1.

Recomputes the bughunt's 'paired frozen test gaps' (A1_replica - B_precise, A1_replica - C) from
the frozen per-item npz files, with three choices of statistical unit:
  (a) bughunt method: average over the 3 learner seeds per item, SE = sd over 600 items / sqrt(600);
  (b) seed as unit: per-seed mean difference, SE = sd over 3 seeds / sqrt(3) (t with 2 df);
  (c) generative cluster as unit: per-item diff (seed-averaged), clustered by the world label
      (T3: the 4 held-out combos; T1/T2: the 4 prototypes), cluster-robust SE.
Reads only frozen files and rebuilds the task with negloop.world.make_task (read-only import).
Writes only results/analysis/review_bughunt/r1_paired_units.json.
"""
import glob
import json
import os
import sys

import numpy as np

sys.dont_write_bytecode = True
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", ".."))
sys.path.insert(0, ROOT)
from negloop.world import make_task  # noqa: E402

MAIN = os.path.join(ROOT, "results", "stage1_main")
OUT = os.path.join(os.path.dirname(__file__), "r1_paired_units.json")


def labels_for(task_name):
    t = make_task(task_name, {"n_train": 3000}, 0)
    if task_name == "T2":
        # A' test set labels: rebuild the rng consumption exactly as make_task does is fragile;
        # instead cluster by nearest prototype of the Aprime world on the full x (not available),
        # so return None and skip cluster SE for T2.
        return None, t
    return np.asarray(t["test_labels"]), t


def cluster_se(d, lab):
    """Cluster-robust SE of the mean of d with clusters lab (CR1-like, G/(G-1))."""
    lab = np.asarray(lab)
    if lab.ndim > 1:
        lab = np.array([hash(tuple(r)) for r in lab])
    u = np.unique(lab)
    G = len(u)
    m = d.mean()
    s = np.array([np.sum(d[lab == g] - m) for g in u])
    var = G / (G - 1) * np.sum(s ** 2) / len(d) ** 2
    return float(np.sqrt(var)), int(G), {str(g): float(d[lab == g].mean()) for g in u}


res = {"label": "EXPLORATORY/POST-HOC review of bughunt.md", "tasks": {}}
for T, key in (("T1", "test"), ("T2", "Aprime_after_Aprime"), ("T3", "test")):
    f = glob.glob(os.path.join(MAIN, f"stage1_{T}_*_items.npz"))[0]
    z = np.load(f)
    lab, task = labels_for(T)
    out = {"npz": f}
    for other in ("B_precise", "C_gaussian_twin", "D_backprop", "E_reservoir_pos", "F_kv"):
        ka = [f"A1_replica/seed{s}/{key}" for s in range(3)]
        kb = [f"{other}/seed{s}/{key}" for s in range(3)]
        if not all(k in z for k in ka + kb):
            continue
        A = np.stack([z[k].astype(float) for k in ka])  # (3, 600)
        B = np.stack([z[k].astype(float) for k in kb])
        D = A - B
        per_item = D.mean(0)
        per_seed = D.mean(1)
        r = {
            "mean": float(per_item.mean()),
            "se_items_bughunt": float(per_item.std(ddof=1) / np.sqrt(per_item.size)),
            "per_seed_diff": [float(x) for x in per_seed],
            "se_seeds": float(per_seed.std(ddof=1) / np.sqrt(3)),
            "t_seeds_df2": float(per_seed.mean() / (per_seed.std(ddof=1) / np.sqrt(3))),
            "A1_per_seed": [float(x) for x in A.mean(1)],
            "other_per_seed": [float(x) for x in B.mean(1)],
        }
        if lab is not None:
            se_c, G, cm = cluster_se(per_item, lab)
            r["se_cluster"] = se_c
            r["n_clusters"] = G
            r["cluster_means"] = cm
        out[f"A1_replica-{other}"] = r
    res["tasks"][T] = out

json.dump(res, open(OUT, "w"), indent=1)
for T, o in res["tasks"].items():
    for k, r in o.items():
        if k == "npz":
            continue
        line = (f"{T} {k:32s} mean {r['mean']:+.4f}  SE_items {r['se_items_bughunt']:.4f}  "
                f"SE_seeds {r['se_seeds']:.4f} (t2={r['t_seeds_df2']:+.2f}) per-seed "
                + " ".join(f"{x:+.3f}" for x in r["per_seed_diff"]))
        if "se_cluster" in r:
            line += f"  SE_cluster({r['n_clusters']}) {r['se_cluster']:.4f}"
        print(line)
        if "cluster_means" in r:
            print("      cluster means:", {k2: round(v, 3) for k2, v in r["cluster_means"].items()})
print("wrote", OUT)

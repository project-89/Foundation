#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC diagnostic for the adversarial review of thermo.md. NOT preregistered.
Train stream only (T1, task seed 0); no val or test item is touched; nothing is tuned.

Question: A1_onebody hard-injects each new sample x_t into visible phases that have just thermalised
in the free window. The ledger books this as energy (W_clamp = U_new - U_old) only. Overwriting a
thermalised continuous state is many-to-one; its minimum entropy cost (Landauer, k_B T per nat of
state entropy removed) is not in Q_bath. In A1_replica the clamped visibles are held exactly at
x_{t-1}, so their overwrite removes no thermal entropy, and the free chains are never reset.

This script estimates the per-sample entropy that the onebody's injection removes:
    dS_reset ~ H(phi_vis_before | x_{t-1}) - H(x_t)
using (i) the sum of per-coordinate marginal entropies of d = wrap(phi_vis_before - x_{t-1})
(an UPPER bound on the joint conditional entropy), (ii) a Kozachenko-Leonenko kNN estimate of the
joint 6-D entropy of d on the torus, and (iii) H(x) of the T1 world by Monte Carlo with the exact
log density. It does NOT condition on the hidden phases (which the body retains), so (i) and (ii)
over-state the erased information; the result is an order-of-magnitude ceiling, not a measurement.

negloop imported read-only; 1-4 processes; writes results/analysis/review_thermo_reset_entropy.json.
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS",
           "VECLIB_MAXIMUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import json  # noqa: E402
import math  # noqa: E402
import sys  # noqa: E402
from concurrent.futures import ProcessPoolExecutor  # noqa: E402
import multiprocessing as mp  # noqa: E402

import numpy as np  # noqa: E402
from scipy.special import digamma, gammaln  # noqa: E402
from scipy.spatial import cKDTree  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
PKG = os.path.dirname(os.path.dirname(HERE))
if PKG not in sys.path:
    sys.path.insert(0, PKG)

from negloop.learners import ARMS  # noqa: E402
from negloop.world import make_task  # noqa: E402

TWO_PI = 2 * math.pi
HP = {"cand50": {"eta": 0.02, "lam": 0.01, "n_hid": 12, "init_scale": 0.1},
      "cand39": {"eta": 0.02, "lam": 0.0001, "n_hid": 12, "init_scale": 0.5}}


def wrap(a):
    return (np.asarray(a) + np.pi) % TWO_PI - np.pi


def hist_entropy_1d(v, bins=48):
    c, e = np.histogram(wrap(v), bins=bins, range=(-np.pi, np.pi))
    p = c / c.sum()
    p = p[p > 0]
    return float(-(p * np.log(p)).sum() + math.log(TWO_PI / bins))


def kl_entropy_torus(X, k=4):
    X = np.mod(np.asarray(X), TWO_PI)
    n, d = X.shape
    tree = cKDTree(X, boxsize=TWO_PI)
    dist, _ = tree.query(X, k=k + 1)
    eps = dist[:, k]
    logV = (d / 2) * math.log(math.pi) - gammaln(d / 2 + 1)
    return float(digamma(n) - digamma(k) + logV + d * np.mean(np.log(eps)))


def job(args):
    arm, hpname, seed, R = args
    T = make_task("T1", None, 0)
    cfg = dict(HP[hpname])
    if arm == "A1_replica":
        cfg["R"] = R
    lrn = ARMS[arm](int(T["n_vis"]), cfg, int(seed))
    nv = int(T["n_vis"])
    stream = T["train_stream"]
    D, W = [], []
    prev = None
    for x in stream:
        if prev is not None:
            th = lrn.body.theta
            row = 0                               # onebody: the body; replica: clamped replica 0
            D.append(wrap(th[row, :nv] - prev))
        W0 = lrn.ledger.as_dict()["W_clamp"]
        lrn.observe(np.asarray(x, dtype=float))
        prev = np.asarray(x, dtype=float)
    D = np.array(D)
    burn = 300
    Dm = D[burn:]
    return {"arm": arm, "hp": hpname, "seed": seed, "R": R,
            "max_abs_d": float(np.max(np.abs(Dm))),
            "marg_H": [hist_entropy_1d(Dm[:, i]) for i in range(nv)],
            "joint_H_kl": kl_entropy_torus(Dm) if np.max(np.abs(Dm)) > 1e-9 else None,
            "mean_resultant": [float(np.abs(np.mean(np.exp(1j * Dm[:, i])))) for i in range(nv)],
            "Q_bath": lrn.ledger.as_dict()["Q_bath"], "n": int(len(Dm))}


def main():
    T = make_task("T1", None, 0)
    w = T["world"]
    rng = np.random.default_rng(np.random.SeedSequence([0, 991]))
    xs = w.sample(200000, rng)
    H_data = float(-np.mean(w.log_density(xs)))
    jobs = [("A1_onebody", "cand50", s, None) for s in (0, 1, 2)] + \
           [("A1_onebody", "cand39", 0, None), ("A1_replica", "cand39", 0, 1)]
    ctx = mp.get_context("spawn")
    with ProcessPoolExecutor(max_workers=4, mp_context=ctx) as ex:
        res = list(ex.map(job, jobs))
    out = {"label": "EXPLORATORY / POST-HOC review diagnostic (T1 train stream only)",
           "H_data_nats": H_data, "H_uniform_6_nats": 6 * math.log(TWO_PI), "results": []}
    for r in res:
        r["sum_marg_H"] = float(sum(r["marg_H"]))
        r["reset_upper_marg"] = r["sum_marg_H"] - H_data
        r["reset_est_kl"] = (r["joint_H_kl"] - H_data) if r["joint_H_kl"] is not None else None
        r["Q_per_sample"] = r["Q_bath"] / 3000
        out["results"].append(r)
        print(json.dumps({k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items()
                          if k not in ("marg_H", "mean_resultant")}))
    print("H_data", round(H_data, 3), "H_uniform", round(6 * math.log(TWO_PI), 3))
    with open(os.path.join(HERE, "review_thermo_reset_entropy.json"), "w") as fh:
        json.dump(out, fh, indent=1)


if __name__ == "__main__":
    main()

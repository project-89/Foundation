#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (bug hunt). PCD lag, PER-WINDOW version of d6 (no midpoint approximation).

The d1 learner (selected hp, seed 0, n = 3000) continues learning with the run's own observe()
path for 100 fresh train-world samples. At EVERY window k, before the update, the model's
equilibrium statistics at the current params theta_k are estimated with 128 fresh chains (600 burn
+ 1200 measured steps, every 10th recorded). Reported, in the rule's own gradient coordinates:
  used_k  = C_clamped,k - C_persistent_free,k   (what A1 applies)
  true_k  = C_clamped,k - C_eq(theta_k)          (same clamped half, exact-in-expectation free half)
  lag_k   = C_persistent_free,k - C_eq(theta_k)  (negative-phase bias)
means over the 100 windows with SEs from 10 sub-blocks, and the mode-hopping of the equilibrium
itself (TV of equilibrium combo occupancy between window 0 and window 99).
usage: d7_pcd_lag_perwindow.py TASK
"""
import sys
import time

import numpy as np

import common as C
from negloop.body import EnergyModel

task_name = sys.argv[1]
t0 = time.perf_counter()
tk = C.task(task_name)
lrn = C.load(f"learner_{task_name}_sel.pkl")
nv, N = tk["n_vis"], lrn.N
wcls = tk["worlds"]["factorized"] if task_name == "T3" else tk["world"]
MU = wcls.mu
iu = np.triu_indices(N, 1)
rng = np.random.default_rng(321)
ns = np.sqrt(2 * 0.02)


def gv(Cm, m):
    return np.concatenate([Cm.real[iu], Cm.imag[iu], m.real, m.imag])


def equilibrium(p, B=128, nb=600, nm=1200):
    model = EnergyModel(p)
    th = rng.uniform(-np.pi, np.pi, (B, N))
    z = np.exp(1j * th)
    Cm = np.zeros((N, N), dtype=complex); m = np.zeros(N, dtype=complex); cnt = 0; labs = []
    for s in range(nb + nm):
        th = th - model.grad_z(z) * 0.02 + ns * rng.standard_normal(th.shape)
        z = np.exp(1j * th)
        if s >= nb and s % 10 == 0:
            Cm += z.T @ np.conj(z); m += z.sum(0); cnt += B
            labs.append(np.argmax(np.cos(np.angle(z)[:, None, :nv] - MU[None]).sum(-1), axis=1))
    occ = np.bincount(np.concatenate(labs), minlength=len(MU)) / (len(labs) * B)
    return gv(Cm / cnt, m / cnt), occ


wtrain = tk["worlds"]["train"] if task_name == "T3" else tk["world"]
X = wtrain.sample(100, np.random.default_rng(np.random.SeedSequence([0, 99])))
used, true, lag, occs = [], [], [], []
for k in range(100):
    eq, occ = equilibrium(lrn.body.params)
    sc, sf = lrn._replica_window(np.broadcast_to(X[k], (lrn.R, nv)), int(lrn.cfg["n_burn"]), int(lrn.cfg["n_meas"]))
    c, f = gv(sc["C"], sc["m"]), gv(sf["C"], sf["m"])
    used.append(c - f); true.append(c - eq); lag.append(f - eq); occs.append(occ)
    lrn._update(sc, sf)
    lrn.n_seen += 1
used, true, lag = map(np.array, (used, true, lag))


def summ(a):
    mean = a.mean(0)
    se = a.reshape(10, 10, -1).mean(1).std(0, ddof=1) / np.sqrt(10)
    return mean, se


mu, su = summ(used); mt, st = summ(true); ml, sl = summ(lag)
cos = lambda a, b: float(a @ b / (np.linalg.norm(a) * np.linalg.norm(b)))
out = {"task": task_name, "n_windows": 100,
       "rms_mean_used_update": float(np.sqrt(np.mean(mu ** 2))), "rms_se_used": float(np.sqrt(np.mean(su ** 2))),
       "rms_mean_true_update": float(np.sqrt(np.mean(mt ** 2))), "rms_se_true": float(np.sqrt(np.mean(st ** 2))),
       "rms_mean_negphase_lag": float(np.sqrt(np.mean(ml ** 2))), "rms_se_lag": float(np.sqrt(np.mean(sl ** 2))),
       "frac_params_lag_z_gt_3": float(np.mean(np.abs(ml / np.maximum(sl, 1e-12)) > 3)),
       "cos_mean_used_vs_mean_true": cos(mu, mt),
       "per_window_cos_used_true_median": float(np.median([cos(a, b) for a, b in zip(used, true)])),
       "tv_eq_occupancy_window0_vs_99": float(0.5 * np.abs(occs[0] - occs[-1]).sum()),
       "tv_eq_occupancy_consecutive_median": float(np.median([0.5 * np.abs(occs[i] - occs[i + 1]).sum() for i in range(99)])),
       "eq_occupancy_w0": occs[0].tolist(), "eq_occupancy_w99": occs[-1].tolist(),
       "wall_s": time.perf_counter() - t0}
print({k: v for k, v in out.items() if not k.startswith("eq_occ")}, flush=True)
C.dump_json(f"d7_pcd_lag_perwindow_{task_name}.json", out)
print("done", flush=True)

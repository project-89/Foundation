#!/usr/bin/env python3
"""EXPLORATORY / POST-HOC (bug hunt). Check (2), DYNAMIC form: PCD lag DURING learning, T3.

d2 showed the free chains mix well at FROZEN trained params, but the persistent chains' snapshot
at the end of training differs from the model's equilibrium. Here the d1 learner (T3, selected
hp, seed 0, n = 3000) keeps learning (same rule, same eta) on 600 fresh train-world samples, and
per 100-sample block we compare what the rule USED (the persistent free chains' window statistics
and their combo labels) against the model's EQUILIBRIUM at the block-midpoint parameters (256
fresh chains, 1000 burn + 3000 measured steps). The bias of the negative phase is expressed in
the rule's own gradient coordinates and compared with the size of the block-mean update.
"""
import time

import numpy as np

import common as C
from negloop.body import EnergyModel, copy_params

t0 = time.perf_counter()
tk = C.task("T3")
lrn = C.load("learner_T3_sel.pkl")
nv, N = tk["n_vis"], lrn.N
MU = tk["worlds"]["factorized"].mu
held = np.array([tuple(c) in set(map(tuple, tk["heldout_combos"])) for c in tk["worlds"]["factorized"].combos])
iu = np.triu_indices(N, 1)


def lab(th):
    return np.argmax(np.cos(th[:, None, :nv] - MU[None]).sum(-1), axis=1)


def gv(Cm, m):
    return np.concatenate([Cm.real[iu], Cm.imag[iu], m.real, m.imag])


def equilibrium(p, rng, B=256, nb=1000, nm=3000):
    model = EnergyModel(p)
    th = rng.uniform(-np.pi, np.pi, (B, N))
    z = np.exp(1j * th)
    Cm = np.zeros((N, N), dtype=complex); m = np.zeros(N, dtype=complex); cnt = 0; labs = []
    ns = np.sqrt(2 * 0.02)
    for s in range(nb + nm):
        th = th - model.grad_z(z) * 0.02 + ns * rng.standard_normal(th.shape)
        z = np.exp(1j * th)
        if s >= nb and s % 10 == 0:
            Cm += z.T @ np.conj(z); m += z.sum(0); cnt += B
            labs.append(lab(np.angle(z)))
    return gv(Cm / cnt, m / cnt), np.bincount(np.concatenate(labs), minlength=16) / (len(labs) * B)


rng = np.random.default_rng(123)
X = tk["worlds"]["train"].sample(600, np.random.default_rng(np.random.SeedSequence([0, 99])))
blocks = []
for b in range(6):
    sf_list, sc_list, labs = [], [], []
    mid = None
    for k in range(100):
        x = X[b * 100 + k]
        sc, sf = lrn._replica_window(np.broadcast_to(x, (lrn.R, nv)), int(lrn.cfg["n_burn"]), int(lrn.cfg["n_meas"]))
        sf_list.append(gv(sf["C"], sf["m"])); sc_list.append(gv(sc["C"], sc["m"]))
        labs.append(lab(lrn.body.theta[lrn.free_rows]))
        lrn._update(sc, sf)
        lrn.n_seen += 1
        if k == 49:
            mid = copy_params(lrn.body.params)
    g_eq, occ_eq = equilibrium(mid, rng)
    sf_mean = np.mean(sf_list, 0); sc_mean = np.mean(sc_list, 0)
    occ_p = np.bincount(np.concatenate(labs), minlength=16) / (100 * lrn.R)
    # per-window noise of sf: SE of the block mean from 10 sub-block means
    sub = np.array(sf_list).reshape(10, 10, -1).mean(1)
    se = sub.std(0, ddof=1) / np.sqrt(10)
    bias = sf_mean - g_eq
    top2 = np.argsort(-occ_eq)[:2]
    row = {"block": b, "rms_negphase_bias": float(np.sqrt(np.mean(bias ** 2))),
           "rms_negphase_se": float(np.sqrt(np.mean(se ** 2))),
           "rms_block_mean_update_signal": float(np.sqrt(np.mean((sc_mean - g_eq) ** 2))),
           "cos_used_vs_true_update": float(((sc_mean - sf_mean) @ (sc_mean - g_eq)) /
                                            (np.linalg.norm(sc_mean - sf_mean) * np.linalg.norm(sc_mean - g_eq))),
           "occ_equilibrium_top2": [int(top2[0]), int(top2[1]), float(occ_eq[top2].sum())],
           "occ_persistent_on_eq_top2": float(occ_p[top2].sum()),
           "heldout_mass_eq": float(occ_eq[held].sum()), "heldout_mass_persistent": float(occ_p[held].sum()),
           "tv_occ_persistent_vs_eq": float(0.5 * np.abs(occ_p - occ_eq).sum())}
    blocks.append(row)
    print(f"[{time.perf_counter() - t0:6.1f}s]", row, flush=True)
C.dump_json("d6_pcd_lag_T3.json", {"blocks": blocks, "wall_s": time.perf_counter() - t0})
print("done", flush=True)

#!/usr/bin/env python3
"""POST-HOC (labelled; registered seeds 34/32 used only for diagnosis -- any fix must be re-validated on dev and a fresh
registration). Hypothesis: the consistency threshold rho*(N_eff) is derived for EXACT votes; with small clusters a
unanimous rule entry's cross-cluster resultant is lowered by within-cluster phase noise, so rule entries are vetoed.
Noise-corrected (parameter-free) rule: per entry, the noise ceiling C_max = sum_b n_b r_b / sum_b n_b, where r_b is the
reliability of cluster b's phase estimate, E[cos(phase error)], estimated from its own within-cluster resultant
R_b = |sum_e x_e| / sum_e |x_e| over its n_b samples via r_b = sqrt(max(0, (n_b R_b^2 - 1) / (n_b - 1))) (the
unbiased population resultant; r_b = 0 for n_b = 1); threshold = C_max * rho*(N_eff). Reports, at the final archive:
ideal-support coverage, spurious entries, and the rule organ's held-out accuracy (digital mouth decode of the drive)
for the registered rule and the noise-corrected rule."""
import json, sys
import numpy as np
import gate_v091 as GQ
import toy_t3_ideal_organ as T3
from organism_w1 import IU, JU
L91 = GQ.L91; G = GQ.G


def organ(buckets, codes, corrected):
    A, n, R = [], [], []
    for g in buckets:
        Z = np.stack([np.where(e["mask"], np.exp(1j * e["cue"]), 0.0) for e in g])
        Y = np.stack([np.exp(1j * codes[e["action"]]) for e in g])
        X = Y[:, :, None] * np.conj(Z[:, IU] * Z[:, JU])[:, None, :]          # per-sample contributions
        S = X.sum(axis=0); A.append(S); n.append(len(g))
        R.append(np.abs(S) / np.maximum(np.abs(X).sum(axis=0), 1e-300))
    A = np.stack(A); n = np.array(n, float)[:, None, None]; R = np.stack(R)
    obs = np.abs(A) > 1e-12
    U = np.where(obs, A / np.maximum(np.abs(A), 1e-300), 0)
    W = (n * obs).sum(axis=0)
    C = np.abs((n * U).sum(axis=0)) / np.maximum(W, 1e-300)
    Neff = W ** 2 / np.maximum((n ** 2 * obs).sum(axis=0), 1e-300)
    thr = np.where(Neff >= 2, L91.rho_star(np.maximum(Neff, 2)), 2.0)
    if corrected:
        r = np.where(n > 1, np.sqrt(np.clip((n * R ** 2 - 1) / np.maximum(n - 1, 1), 0, 1)), 0.0)
        Cmax = (n * r * obs).sum(axis=0) / np.maximum(W, 1e-300)
        thr = thr * Cmax
    mask = C > thr
    mean = (A / np.maximum(np.abs(A).reshape(len(A), -1).max(axis=1), 1e-300)[:, None, None]).mean(axis=0)
    return np.where(mask, mean, 0), C, thr


def acc(T, world):
    rng = np.random.default_rng([G.EVAL_SEED, 1]); ok = n_ = 0
    for c in world.cues("test"):
        nn, mm = world.present(c, rng, G.EVAL_REPS)
        Z = np.where(mm, np.exp(1j * nn), 0); d = (Z[:, IU] * Z[:, JU]) @ T.T
        sc = np.abs(np.mean(np.exp(1j * (np.angle(d)[:, None, :] - world.action_codes[None])), axis=2))
        ok += int((sc.argmax(axis=1) == world.rule[c]).sum()); n_ += len(nn)
    return ok / n_


for seed in [int(a) for a in sys.argv[1:]]:
    world = G.make_factor_world(seed, "G2")
    org, lr = GQ.build(GQ.CAND, "native", seed, 60)
    G.train(lr, org, world, world.cues("train"), G.CFG["per_cue"], np.random.default_rng([seed, 7, 60]), np.random.default_rng([seed, 8, 60]), False)
    Ti = T3.ideal_T(world, 1.0); sup = np.abs(Ti) > 0
    buckets = L91.cluster_buckets(lr.archive)
    out = {"seed": seed}
    for name, corr in (("registered", False), ("noise_corrected", True)):
        T, C, thr = organ(buckets, world.action_codes, corr)
        nz = np.abs(T) > 0
        out[name] = {"ideal_covered": int((nz & sup).sum()), "spurious": int((nz & ~sup).sum()), "rule_organ_digital_acc": round(acc(T, world), 3),
                     "C_on_ideal_median": round(float(np.median(C[sup])), 3), "thr_on_ideal_median": round(float(np.median(thr[sup])), 3)}
    print(json.dumps(out), flush=True)

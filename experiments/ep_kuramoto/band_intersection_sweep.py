#!/usr/bin/env python3
"""
BAND-INTERSECTION SWEEP — refine the EP-viability temperature boundary (toy units).

Companion to docs/BAND_INTERSECTION_2026-07-04.md (EP_GAP_LEDGER Appendix B question:
does the engine's canonical operating noise sit inside the EP-viability band?).

Protocol: EXACTLY sigma_dot_instrument.train_arm (same task instance — module import
regenerates ep_toy's W0/patterns/targets from seed 0; same epochs=150, beta=0.1
symmetric, lr=0.05, dt=0.01, 1000+1000 steps/segment; same Langevin convention
sqrt(2 T dt) per Euler-Maruyama step). The ONLY things added:
  (i)  a finer T grid: 7 log-spaced points through the coarse bracket [0.1, 0.3]
       plus the engine-mapped temperatures (ANNEAL/NOISE converted via beta = K/D,
       see the doc's conversion table);
  (ii) 2 seeds per bracket point (the original scoping was single-seed; its own
       T=0.03 vs T=0.1 ratio inversion shows seed noise ~0.05 in the ratio);
  (iii) a T=0 deterministic re-evaluation of each arm's trained W (ep_toy.settle),
       to separate "gradient estimator dies" from "thermal readout floor".

Criterion (pre-registered, inherited verbatim from sigma_dot_instrument.py:586):
  learning survives at T  iff  loss_final < 0.5 * loss_initial  (measured thermal loss).
T_crit = the 0.5-crossing of the seed-mean ratio, linear interpolation in ln T.

LABEL: EMPIRICAL (toy scale, 20 oscillators, 6 patterns, single task instance).

Run:  python3 band_intersection_sweep.py     (~15 min, numpy only)
Writes band_intersection_results.json next to itself.
"""

import json
import os
import time

import numpy as np

import ep_toy
import sigma_dot_instrument as sdi

HERE = os.path.dirname(os.path.abspath(__file__))

# T grid ----------------------------------------------------------------------
# bracket refinement: 7 log-spaced points 0.1 .. 0.3 (ratio (3)^(1/6) ~ 1.201)
T_BRACKET = [round(0.1 * (3.0 ** (k / 6.0)), 4) for k in range(7)]
# engine-mapped points (see BAND_INTERSECTION doc, conversion table; W_typ = rms 0.5184
# and mean|W| 0.4159 measured on the seed-0 toy instance):
#   ANNEAL  (K=2,   D=0.05, beta_th=40)  -> T = 0.5184/40  = 0.0130
#   NOISE   (K=2,   D=1.5,  beta_th=1.33)-> T = 0.5184/1.33 = 0.3888
#   NOISE hot edge (K_bulk=1.62, D=1.5, beta_th=1.08) -> T = 0.5184/1.08 = 0.4800
T_ENGINE = [0.0130, 0.3888, 0.4800]
SEEDS_BRACKET = [2000, 3000]     # 2 seeds per bracket point (seed = base + index)
SEEDS_ENGINE = [2000]            # far from boundary: 1 seed, labeled

def t0_eval(W):
    """Deterministic (T=0) settled cost of trained W, mean over the 6 patterns.

    Same warm-start protocol as ep_toy PART D's mean_free_cost: settle from the
    pattern inits with inputs clamped, beta=0.
    """
    cs = []
    for p in range(sdi.N_PATTERNS):
        th0 = sdi.THETA_INITS[p].copy()
        th0[ep_toy.IN_IDX] = sdi.INPUTS[p]
        th, _, ok = ep_toy.settle(W, th0, 0.0, sdi.TARGETS[p], tol=1e-9)
        cs.append(ep_toy.cost(th, sdi.TARGETS[p]))
    return float(np.mean(cs))


def train_arm_with_W(T, seed):
    """sigma_dot_instrument.train_arm, plus the trained W (copied body, W returned).

    Kept bit-identical to sdi.train_arm's update/measurement order so the ledger
    is protocol-comparable; only the final `W` is additionally returned.
    """
    rng = np.random.default_rng(seed)
    W = sdi.W0.copy()
    theta = sdi.THETA_INITS.copy()
    theta[:, ep_toy.IN_IDX] = sdi.INPUTS
    n_steps = sdi.N_SETTLE + sdi.N_MEAS

    losses = []
    g_prev = None
    for epoch in range(sdi.TRAIN_EPOCHS):
        if g_prev is not None:
            dW = np.zeros((sdi.N, sdi.N))
            dW[sdi.PI_, sdi.PJ_] = -sdi.TRAIN_LR * g_prev
            dW[sdi.PJ_, sdi.PI_] = -sdi.TRAIN_LR * g_prev
            W = W + dW

        meas = lambda t: np.concatenate(
            [sdi.net_cost(t, sdi.TARGETS)[:, None], sdi.net_dHdW(t)], axis=1)
        seg_f = sdi.langevin_segment(
            theta, lambda t: sdi.net_U(t, W, 0.0, None),
            lambda t: sdi.net_gradU(t, W, 0.0, None),
            T, sdi.TRAIN_DT, n_steps, sdi.FREE_MASK, rng,
            measure_fn=meas, n_meas=sdi.N_MEAS)
        theta = seg_f["theta"]
        losses.append(float(np.mean(seg_f["meas"][:, 0])))

        avg_dHdW = {}
        for s in (+1.0, -1.0):
            b = s * sdi.TRAIN_BETA
            seg_n = sdi.langevin_segment(
                theta.copy(), lambda t: sdi.net_U(t, W, b, sdi.TARGETS),
                lambda t: sdi.net_gradU(t, W, b, sdi.TARGETS),
                T, sdi.TRAIN_DT, n_steps, sdi.FREE_MASK, rng,
                measure_fn=lambda t: sdi.net_dHdW(t), n_meas=sdi.N_MEAS)
            avg_dHdW[s] = seg_n["meas"]
        g_pat = (avg_dHdW[+1.0] - avg_dHdW[-1.0]) / (2.0 * sdi.TRAIN_BETA)
        g_prev = np.mean(g_pat, axis=0)
    return losses, W


def main():
    t_start = time.time()
    results = {
        "protocol": {
            "inherits": "sigma_dot_instrument.train_arm (epochs=150, beta=0.1 sym, "
                        "lr=0.05, dt=0.01, 1000+1000 steps/segment, task=ep_toy seed 0)",
            "criterion": "survives iff loss_final < 0.5*loss_initial "
                         "(sigma_dot_instrument.py:586, pre-registered)",
            "note_seed_noise": "original scoping single-seed; T=0.03 ratio 0.4495 vs "
                               "T=0.1 ratio 0.4025 inversion => ratio noise ~0.05",
            "label": "EMPIRICAL (toy)",
        },
        "arms": [],
    }
    jobs = ([(T, s + i) for i, T in enumerate(T_BRACKET) for s in SEEDS_BRACKET]
            + [(T, s + 100 + i) for i, T in enumerate(T_ENGINE) for s in SEEDS_ENGINE])
    for T, seed in jobs:
        t0 = time.time()
        losses, W = train_arm_with_W(T, seed)
        wtr = np.abs(W[sdi.PI_, sdi.PJ_])
        arm = {
            "T": T, "seed": seed,
            "loss_initial": losses[0], "loss_final": losses[-1],
            "ratio": losses[-1] / losses[0],
            "survives": bool(losses[-1] < 0.5 * losses[0]),
            "loss_T0_eval_trained": t0_eval(W),
            "loss_T0_eval_init": None,   # filled once below
            "W_trained_mean_abs": float(wtr.mean()),
            "W_trained_rms": float(np.sqrt((wtr ** 2).mean())),
            "loss_curve_every5": [float(x) for x in losses[::5]],
            "seconds": round(time.time() - t0, 1),
        }
        results["arms"].append(arm)
        print(f"T={T:<7} seed={seed}: ratio={arm['ratio']:.4f} "
              f"({'SURVIVES' if arm['survives'] else 'FAILS'})  "
              f"T0-eval trained={arm['loss_T0_eval_trained']:.4f}  "
              f"|W|mean={arm['W_trained_mean_abs']:.4f}  [{arm['seconds']}s]",
              flush=True)

    base = t0_eval(sdi.W0)
    for a in results["arms"]:
        a["loss_T0_eval_init"] = base
    results["loss_T0_eval_init"] = base

    # T_crit: 0.5-crossing of the seed-mean ratio, linear in ln T (bracket points only)
    by_T = {}
    for a in results["arms"]:
        if a["T"] in T_BRACKET:
            by_T.setdefault(a["T"], []).append(a["ratio"])
    Ts = sorted(by_T)
    means = [float(np.mean(by_T[t])) for t in Ts]
    crossing = None
    for i in range(len(Ts) - 1):
        lo, hi = means[i], means[i + 1]
        if (lo - 0.5) * (hi - 0.5) < 0:
            f = (0.5 - lo) / (hi - lo)
            crossing = float(np.exp(np.log(Ts[i]) + f * (np.log(Ts[i + 1]) - np.log(Ts[i]))))
    results["bracket_mean_ratios"] = {str(t): m for t, m in zip(Ts, means)}
    results["T_crit_interp"] = crossing
    print(f"\nseed-mean ratios: " + ", ".join(f"{t}:{m:.3f}" for t, m in zip(Ts, means)))
    print(f"T_crit (0.5-crossing, ln-interp) = {crossing}")

    results["runtime_seconds"] = round(time.time() - t_start, 1)
    out = os.path.join(HERE, "band_intersection_results.json")
    with open(out, "w") as f:
        json.dump(results, f, indent=2)
    print(f"results written to {out} ({results['runtime_seconds']} s)")


if __name__ == "__main__":
    main()

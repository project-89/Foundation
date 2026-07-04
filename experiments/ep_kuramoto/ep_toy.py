#!/usr/bin/env python3
"""
Equilibrium Propagation on the Kuramoto/XY energy — toy demonstration.

Companion to foundation/docs/EP_KURAMOTO_2026-07-02.md. This is the "nudged
settling phase" the program currently lacks (LEARNING_THERMODYNAMICS_2026-07-02.md
T2 verdict), built in miniature: numpy only, no engine.

WHAT THIS SHOWS (toy scale, and ONLY toy scale):
  1. THEOREM CHECK — the EP estimate
         dEP_ij = [dH/dW_ij(theta^beta) - dH/dW_ij(theta*)] / beta
                = [cos(dtheta_ij)|free - cos(dtheta_ij)|nudged] / beta
     converges to the true gradient dC*/dW_ij of the settled cost as beta -> 0
     (cosine similarity -> 1, relative error -> 0 like O(beta) one-sided /
     O(beta^2) symmetric).
  2. HYPOTHESIS CHECK — with inputs clamped the free-phase Hessian is positive
     definite (nondegenerate minimum: the EP theorem's hypothesis holds); with
     NOTHING clamped the Hessian has an exact zero mode along 1 (global phase
     symmetry: the hypothesis FAILS, which is why clamping/gauge-fixing is
     load-bearing).
  3. TRAINING CHECK — descending the EP estimate actually learns the task
     (input phase pattern -> target output phase pattern); a random-sign
     control with identical update magnitudes does not; the EP learning curve
     tracks the exact-gradient (implicit differentiation) curve.

Ground truth is computed TWO independent ways and cross-checked:
  (a) central finite differences of the settled cost (re-settle per perturbed
      weight — expensive but exact at toy scale);
  (b) implicit differentiation (adjoint): dC*/dW_ij = -lambda^T d(grad_theta H)/dW_ij
      with Hess(theta*) lambda = grad_theta C.

Energy convention (matches foundation/Foundation/Rung0_Substrate/Kuramoto.lean:36
up to the symmetric-pair parametrization W_ij = K_ij + K_ji):
      H(theta) = - sum_{i<j} W_ij cos(theta_i - theta_j),   W symmetric.
Cost: C(theta) = sum_{o in outputs} (1 - cos(theta_o - target_o)).

Run:  python3 ep_toy.py            (writes ep_toy_results.json next to itself)
"""

import json
import os
import time

import numpy as np

# ----------------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------------
SEED = 0
N_IN, N_HID, N_OUT = 6, 10, 4
N = N_IN + N_HID + N_OUT                      # 20 oscillators
N_PATTERNS = 6
W_SCALE = 0.5                                 # std of random symmetric couplings
SETTLE_TOL = 1e-12                            # inf-norm of free-phase gradient
SETTLE_MAX_ITER = 400_000
FD_DELTA = 1e-5                               # central-difference step for ground truth
BETA_SWEEP = [1e-3, 3e-3, 1e-2, 3e-2, 1e-1, 3e-1, 5e-1]
# Training config. lr chosen small: C*(W) is only PIECEWISE smooth (the settled
# branch hops basins as W moves); at lr=0.15 both the EP arm AND the exact-
# gradient arm bounce (verified in scratch runs 2026-07-02); at lr=0.05 both
# descend smoothly. EP plateaus above the exact-gradient arm at the finite-nudge
# bias floor (descent stops when |true grad| ~ O(beta^2) bias — the known
# finite-beta effect, cf. Laborieux et al. arXiv:2006.03824).
TRAIN_EPOCHS = 800
TRAIN_BETA = 0.1                              # nudge used during training (symmetric)
TRAIN_LR = 0.05

IN_IDX = np.arange(0, N_IN)
FREE_IDX = np.arange(N_IN, N)                 # hidden + output
OUT_IDX = np.arange(N_IN + N_HID, N)

rng = np.random.default_rng(SEED)


# ----------------------------------------------------------------------------
# Model pieces
# ----------------------------------------------------------------------------
def make_weights(rng):
    """Random symmetric coupling matrix, zero diagonal, no input-input bonds."""
    A = rng.normal(0.0, W_SCALE, size=(N, N))
    W = (A + A.T) / np.sqrt(2.0)              # symmetric, entries ~ N(0, W_SCALE^2)
    np.fill_diagonal(W, 0.0)
    W[np.ix_(IN_IDX, IN_IDX)] = 0.0           # input-input bonds carry no gradient
    return W


def trainable_pairs():
    """Unordered pairs (i<j) with at least one free endpoint."""
    pairs = []
    for i in range(N):
        for j in range(i + 1, N):
            if i in FREE_IDX or j in FREE_IDX:
                pairs.append((i, j))
    return pairs


PAIRS = trainable_pairs()                     # 175 trainable weights
PI = np.array([p[0] for p in PAIRS])
PJ = np.array([p[1] for p in PAIRS])


def energy(W, theta):
    d = theta[:, None] - theta[None, :]
    return -0.5 * np.sum(W * np.cos(d))       # 0.5: each pair counted twice


def cost(theta, target):
    return float(np.sum(1.0 - np.cos(theta[OUT_IDX] - target)))


def grad_free(W, theta, beta, target):
    """Gradient of H + beta*C w.r.t. ALL coordinates; caller masks clamped ones.

    dH/dtheta_i = sum_j W_ij sin(theta_i - theta_j)
    dC/dtheta_o = sin(theta_o - target_o)
    """
    d = theta[:, None] - theta[None, :]
    g = np.sum(W * np.sin(d), axis=1)
    if beta != 0.0:
        gc = np.zeros(N)
        gc[OUT_IDX] = np.sin(theta[OUT_IDX] - target)
        g = g + beta * gc
    return g


def settle(W, theta0, beta, target, tol=SETTLE_TOL, max_iter=SETTLE_MAX_ITER):
    """Gradient descent on H + beta*C over free coordinates (inputs clamped).

    Step size 0.9/L with L an upper bound on the Hessian spectral norm
    (Gershgorin: |eig| <= 2 * max abs row sum, + cost curvature <= 1 per
    output) -> guaranteed descent.
    """
    theta = theta0.copy()
    L = 2.0 * float(np.max(np.sum(np.abs(W), axis=1))) + abs(beta) + 1e-9
    step = 0.9 / L
    for it in range(max_iter):
        g = grad_free(W, theta, beta, target)
        g[IN_IDX] = 0.0
        gmax = np.max(np.abs(g))
        if gmax < tol:
            return theta, it, True
        theta = theta - step * g
    return theta, max_iter, False


def hessian_free(W, theta, beta, target):
    """Hessian of H + beta*C restricted to free coordinates."""
    d = theta[:, None] - theta[None, :]
    Hoff = -W * np.cos(d)
    Hdiag = np.sum(W * np.cos(d), axis=1)
    Hess = Hoff.copy()
    np.fill_diagonal(Hess, Hdiag)
    if beta != 0.0:
        for o in OUT_IDX:
            Hess[o, o] += beta * np.cos(theta[o] - target[list(OUT_IDX).index(o)])
    return Hess[np.ix_(FREE_IDX, FREE_IDX)]


def dH_dW_pairs(theta):
    """dH/dW_ij = -cos(theta_i - theta_j) on the trainable pairs."""
    return -np.cos(theta[PI] - theta[PJ])


def ep_estimate(W, theta_free, beta, target, symmetric=False, tol=SETTLE_TOL):
    """EP gradient estimate for all trainable pairs.

    One-sided:  [dH/dW(theta^{+beta}) - dH/dW(theta^{0})] / beta
    Symmetric:  [dH/dW(theta^{+beta}) - dH/dW(theta^{-beta})] / (2 beta)
    Nudged settles are warm-started from theta_free (branch continuation).
    """
    theta_p, _, okp = settle(W, theta_free, +beta, target, tol=tol)
    if symmetric:
        theta_m, _, okm = settle(W, theta_free, -beta, target, tol=tol)
        est = (dH_dW_pairs(theta_p) - dH_dW_pairs(theta_m)) / (2.0 * beta)
        return est, (okp and okm)
    est = (dH_dW_pairs(theta_p) - dH_dW_pairs(theta_free)) / beta
    return est, okp


def true_grad_fd(W, theta_free, target, delta=FD_DELTA):
    """Ground truth (a): central finite differences of the settled cost.

    Perturbed settles are warm-started from theta_free so we stay on the same
    local branch of minima.
    """
    g = np.zeros(len(PAIRS))
    for k, (i, j) in enumerate(PAIRS):
        Wp = W.copy(); Wp[i, j] += delta; Wp[j, i] += delta
        tp, _, _ = settle(Wp, theta_free, 0.0, target)
        Wm = W.copy(); Wm[i, j] -= delta; Wm[j, i] -= delta
        tm, _, _ = settle(Wm, theta_free, 0.0, target)
        g[k] = (cost(tp, target) - cost(tm, target)) / (2.0 * delta)
    return g


def true_grad_implicit(W, theta_free, target):
    """Ground truth (b): implicit differentiation (adjoint method).

    Hess(theta*) lambda = grad_theta C  (free coords);
    dC*/dW_ij = -[lambda_i sin(theta_i-theta_j) + lambda_j sin(theta_j-theta_i)]
    with lambda = 0 on clamped coords.
    """
    Hess = hessian_free(W, theta_free, 0.0, target)
    gc = np.zeros(N)
    gc[OUT_IDX] = np.sin(theta_free[OUT_IDX] - target)
    lam_free = np.linalg.solve(Hess, gc[FREE_IDX])
    lam = np.zeros(N)
    lam[FREE_IDX] = lam_free
    s = np.sin(theta_free[PI] - theta_free[PJ])
    return -(lam[PI] * s + lam[PJ] * (-s))


def cos_sim(a, b):
    na, nb = np.linalg.norm(a), np.linalg.norm(b)
    if na < 1e-300 or nb < 1e-300:
        return float("nan")
    return float(np.dot(a, b) / (na * nb))


def rel_err(est, truth):
    nt = np.linalg.norm(truth)
    if nt < 1e-300:
        return float("nan")
    return float(np.linalg.norm(est - truth) / nt)


# ----------------------------------------------------------------------------
# Experiment
# ----------------------------------------------------------------------------
def main():
    t_start = time.time()
    results = {"config": {
        "seed": SEED, "N": N, "n_in": N_IN, "n_hid": N_HID, "n_out": N_OUT,
        "n_patterns": N_PATTERNS, "n_trainable_weights": len(PAIRS),
        "w_scale": W_SCALE, "settle_tol": SETTLE_TOL, "fd_delta": FD_DELTA,
        "beta_sweep": BETA_SWEEP, "train_epochs": TRAIN_EPOCHS,
        "train_beta": TRAIN_BETA, "train_lr": TRAIN_LR,
    }}

    W0 = make_weights(rng)
    inputs = rng.uniform(-np.pi, np.pi, size=(N_PATTERNS, N_IN))
    targets = rng.uniform(-np.pi, np.pi, size=(N_PATTERNS, N_OUT))
    theta_inits = rng.uniform(-np.pi, np.pi, size=(N_PATTERNS, N))

    def pattern_init(p, W=None):
        th = theta_inits[p].copy()
        th[IN_IDX] = inputs[p]
        return th

    # --- free settles + Hessian nondegeneracy check (EP hypothesis H1) -------
    print("=" * 78)
    print("PART A - free settling + hypothesis checks")
    print("=" * 78)
    free_states, hess_min_eigs = [], []
    for p in range(N_PATTERNS):
        th, iters, ok = settle(W0, pattern_init(p), 0.0, targets[p])
        assert ok, f"free settle failed to converge on pattern {p}"
        Hess = hessian_free(W0, th, 0.0, targets[p])
        evals = np.linalg.eigvalsh(Hess)
        free_states.append(th)
        hess_min_eigs.append(float(evals[0]))
        print(f"  pattern {p}: settled in {iters:6d} iters, "
              f"Hessian min-eig = {evals[0]:+.6f} "
              f"({'POSITIVE-DEFINITE (nondegenerate minimum)' if evals[0] > 0 else 'DEGENERATE/SADDLE'})")
    results["hessian_min_eigs_clamped"] = hess_min_eigs

    # Degeneracy demo: clamp NOTHING -> exact zero mode along 1 (global phase).
    th_all = theta_inits[0].copy()
    d = th_all[:, None] - th_all[None, :]
    for _ in range(200_000):
        g = np.sum(W0 * np.sin(th_all[:, None] - th_all[None, :]), axis=1)
        if np.max(np.abs(g)) < SETTLE_TOL:
            break
        L = float(np.max(np.sum(np.abs(W0), axis=1)))
        th_all = th_all - (0.9 / L) * g
    dfull = th_all[:, None] - th_all[None, :]
    Hfull = -W0 * np.cos(dfull)
    np.fill_diagonal(Hfull, np.sum(W0 * np.cos(dfull), axis=1))
    evals_full, evecs_full = np.linalg.eigh(Hfull)
    zero_idx = int(np.argmin(np.abs(evals_full)))
    zmode = evecs_full[:, zero_idx]
    align_with_ones = float(abs(np.dot(zmode, np.ones(N) / np.sqrt(N))))
    print(f"\n  UNCLAMPED control: Hessian eigenvalue nearest 0 = "
          f"{evals_full[zero_idx]:+.3e}, |<zero-mode, 1/sqrt(N)>| = {align_with_ones:.6f}")
    print("  -> global-phase zero mode is REAL; clamping inputs removes it "
          "(min-eigs above are strictly positive).")
    results["unclamped_zero_mode"] = {
        "eig_nearest_zero": float(evals_full[zero_idx]),
        "alignment_with_uniform_mode": align_with_ones,
    }

    # --- ground truth, two ways, cross-checked -------------------------------
    print("\n" + "=" * 78)
    print("PART B - ground-truth gradient (finite differences vs implicit/adjoint)")
    print("=" * 78)
    g_fd, g_imp = [], []
    for p in range(N_PATTERNS):
        gf = true_grad_fd(W0, free_states[p], targets[p])
        gi = true_grad_implicit(W0, free_states[p], targets[p])
        g_fd.append(gf)
        g_imp.append(gi)
        print(f"  pattern {p}: ||g_fd|| = {np.linalg.norm(gf):.6f}, "
              f"cos(fd, implicit) = {cos_sim(gf, gi):.12f}, "
              f"rel-err = {rel_err(gi, gf):.3e}")
    xcheck = [rel_err(g_imp[p], g_fd[p]) for p in range(N_PATTERNS)]
    results["ground_truth_crosscheck_rel_err"] = xcheck
    assert max(xcheck) < 1e-4, "FD and implicit ground truths disagree"

    # --- beta sweep: EP estimate vs truth ------------------------------------
    print("\n" + "=" * 78)
    print("PART C - EP estimate vs true gradient (beta sweep)")
    print("=" * 78)
    sweep = []
    header = (f"  {'beta':>8} | {'cos-sim (1-sided)':>18} | {'rel-err (1-sided)':>18} "
              f"| {'cos-sim (sym)':>14} | {'rel-err (sym)':>14}")
    print(header)
    print("  " + "-" * (len(header) - 2))
    for beta in BETA_SWEEP:
        cs1, re1, cs2, re2 = [], [], [], []
        for p in range(N_PATTERNS):
            est1, ok1 = ep_estimate(W0, free_states[p], beta, targets[p], symmetric=False)
            est2, ok2 = ep_estimate(W0, free_states[p], beta, targets[p], symmetric=True)
            assert ok1 and ok2
            cs1.append(cos_sim(est1, g_fd[p])); re1.append(rel_err(est1, g_fd[p]))
            cs2.append(cos_sim(est2, g_fd[p])); re2.append(rel_err(est2, g_fd[p]))
        row = {"beta": beta,
               "cos_sim_onesided_mean": float(np.mean(cs1)),
               "rel_err_onesided_mean": float(np.mean(re1)),
               "cos_sim_symmetric_mean": float(np.mean(cs2)),
               "rel_err_symmetric_mean": float(np.mean(re2)),
               "cos_sim_onesided_per_pattern": [float(x) for x in cs1],
               "rel_err_onesided_per_pattern": [float(x) for x in re1]}
        sweep.append(row)
        print(f"  {beta:8.3f} | {np.mean(cs1):18.9f} | {np.mean(re1):18.3e} "
              f"| {np.mean(cs2):14.9f} | {np.mean(re2):14.3e}")
    results["beta_sweep"] = sweep

    # --- training: EP vs random-sign control vs exact gradient ---------------
    print("\n" + "=" * 78)
    print(f"PART D - training (symmetric nudge beta={TRAIN_BETA}, lr={TRAIN_LR}, "
          f"{TRAIN_EPOCHS} epochs)")
    print("=" * 78)

    TRAIN_TOL = 1e-9   # settle noise ~1e-7 in theta, far below beta=0.1 nudges

    def mean_free_cost(W, warm, fails):
        cs = []
        for p in range(N_PATTERNS):
            th, _, ok = settle(W, warm[p], 0.0, targets[p], tol=TRAIN_TOL)
            if not ok:
                fails[0] += 1
            warm[p] = th
            cs.append(cost(th, targets[p]))
        return float(np.mean(cs)), warm

    ctrl_rng = np.random.default_rng(SEED + 1)
    arms = {}
    settle_failures = {}
    for arm in ["ep", "random_sign", "true_grad"]:
        W = W0.copy()
        warm = [pattern_init(p) for p in range(N_PATTERNS)]
        curve = []
        fails = [0]
        for epoch in range(TRAIN_EPOCHS):
            c0, warm = mean_free_cost(W, warm, fails)
            curve.append(c0)
            g_batch = np.zeros(len(PAIRS))
            for p in range(N_PATTERNS):
                if arm == "true_grad":
                    g_batch += true_grad_implicit(W, warm[p], targets[p])
                else:
                    est, ok = ep_estimate(W, warm[p], TRAIN_BETA, targets[p],
                                          symmetric=True, tol=TRAIN_TOL)
                    if not ok:
                        fails[0] += 1
                    g_batch += est
            g_batch /= N_PATTERNS
            if arm == "random_sign":
                g_batch = np.abs(g_batch) * ctrl_rng.choice([-1.0, 1.0],
                                                            size=len(PAIRS))
            dW = np.zeros((N, N))
            dW[PI, PJ] = -TRAIN_LR * g_batch
            dW[PJ, PI] = -TRAIN_LR * g_batch
            W = W + dW
        c_final, warm = mean_free_cost(W, warm, fails)
        curve.append(c_final)
        arms[arm] = curve
        settle_failures[arm] = fails[0]
        print(f"  {arm:12s}: cost {curve[0]:.4f} -> {curve[-1]:.4f} "
              f"({100.0 * (1 - curve[-1] / curve[0]):+.1f}% change; "
              f"{fails[0]} settle non-convergences)")
    results["training"] = {
        "curves": {k: [float(c) for c in v] for k, v in arms.items()},
        "initial_cost": arms["ep"][0],
        "final_cost_ep": arms["ep"][-1],
        "final_cost_random_sign": arms["random_sign"][-1],
        "final_cost_true_grad": arms["true_grad"][-1],
        "settle_failures": settle_failures,
    }

    # --- verdicts -------------------------------------------------------------
    print("\n" + "=" * 78)
    print("VERDICT TABLE (toy scale: 20 oscillators, 6 patterns - NOT engine scale)")
    print("=" * 78)
    best = sweep[0]
    v1 = best["cos_sim_onesided_mean"] > 0.999 and best["rel_err_onesided_mean"] < 0.05
    v2 = all(e > 0 for e in hess_min_eigs) and abs(
        results["unclamped_zero_mode"]["eig_nearest_zero"]) < 1e-8
    v3 = (arms["ep"][-1] < 0.25 * arms["ep"][0]
          and arms["random_sign"][-1] > 0.5 * arms["random_sign"][0])
    mono = all(sweep[k]["rel_err_onesided_mean"] <= sweep[k + 1]["rel_err_onesided_mean"]
               + 1e-12 for k in range(len(sweep) - 1))
    verdicts = {
        "V1_gradient_matching_as_beta_to_0": bool(v1),
        "V1_detail": f"beta={best['beta']}: cos-sim {best['cos_sim_onesided_mean']:.9f}, "
                     f"rel-err {best['rel_err_onesided_mean']:.3e}",
        "V2_nondegeneracy_hypothesis": bool(v2),
        "V2_detail": f"clamped min-eigs {['%.4f' % e for e in hess_min_eigs]}; "
                     f"unclamped zero-mode eig {results['unclamped_zero_mode']['eig_nearest_zero']:.3e}",
        "V3_ep_training_descends_vs_random_sign": bool(v3),
        "V3_detail": f"EP {arms['ep'][0]:.4f}->{arms['ep'][-1]:.4f}; "
                     f"random-sign {arms['random_sign'][0]:.4f}->{arms['random_sign'][-1]:.4f}; "
                     f"true-grad {arms['true_grad'][0]:.4f}->{arms['true_grad'][-1]:.4f}",
        "V4_error_monotone_in_beta": bool(mono),
    }
    for k, v in verdicts.items():
        if k.endswith("_detail"):
            print(f"      {v}")
        else:
            print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    results["verdicts"] = verdicts
    results["runtime_seconds"] = round(time.time() - t_start, 1)

    out_path = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "ep_toy_results.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nresults written to {out_path} ({results['runtime_seconds']} s)")


if __name__ == "__main__":
    main()

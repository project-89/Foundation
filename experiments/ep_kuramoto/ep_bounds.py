#!/usr/bin/env python3
"""
Gap 4 of the EP gap ledger: the two quantitative bounds, MEASURED.

Companion to foundation/docs/EP_BOUNDS_2026-07-03.md (derivations + tables).
REUSES the machinery of ep_toy.py (settle, ground-truth gradients, EP
estimator, the exact same random instance: seed 0, same draw order) — see
EP_KURAMOTO_2026-07-02.md section 3 for that toy's definition and results.

BOUND 1 — finite-settling bias (truncated-RBP argument on our energy):
  near a nondegenerate clamped minimum (hypothesis E1 = the ledger's Gap 3),
  the discrete settle map contracts errors at rho = max_i |1 - tau*lambda_i|
  = 1 - tau*mu (mu = lambda_min of the clamped Hessian, tau = step size), so
      |EP_N - EP_inf| <= C * rho^N <= C * exp(-mu*tau*N).
  MEASURED: truncation-error curves vs N for three start regimes (settled /
  warm / cold), both phases truncated identically; log-linear tail fit vs the
  rate PREDICTED from the toy's actual clamped Hessian eigenvalues; the N=3
  cell (the T5 rig's settling budget) reported explicitly.

BOUND 2 — variance separation (zeroth-order accept rule vs EP):
  a random direction u on S^{P-1} has |cos(u, g)| with RMS exactly 1/sqrt(P)
  and mean Gamma(P/2)/(sqrt(pi)*Gamma((P+1)/2)) ~ sqrt(2/(pi P)) — standard
  (Duchi et al. arXiv:1312.2139; Nesterov & Spokoiny FoCM 2017; Spall 1992).
  MEASURED at P=175: alignment distribution (linearized, 20000 draws, plus
  settle-verified sign probes), single-update loss descent at matched update
  norm (exact gradient / EP / zeroth-order accept), and 300-update training
  curves for the three arms — the EXP-NATIVE-TEACHER arm ordering at toy scale.

Run:  python3 ep_bounds.py     (writes ep_bounds_results.json next to itself)
"""

import json
import math
import os
import sys
import time

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ep_toy as T  # noqa: E402  (reused machinery; module rng is fresh here)

# ----------------------------------------------------------------------------
# Configuration
# ----------------------------------------------------------------------------
BETA_B = 0.1          # nudge for Bound-1 measurements (the training/T5-relevant value)
N_GRID = [1, 2, 3, 5, 8, 12, 20, 30, 40, 60, 80, 120, 160, 240, 320, 480,
          640, 960, 1280, 2560]
WARM_SIGMA = 0.2      # warm-start perturbation (radians, free coords only)
FIT_ERR_HI = 5e-2     # tail-fit window on relative truncation error
FIT_ERR_LO = 1e-8

P_DIM = len(T.PAIRS)  # 175 trainable weights
M_ALIGN = 20000       # linearized alignment draws
M_PROBE = 300         # settle-verified sign probes
PROBE_DELTA = 1e-3
ETA_UPDATE = 0.05     # matched update norm (single-update + training arms)
ETA_SMALL = 0.01      # secondary single-update norm (cleaner linearization)
R_ZO = 500            # zeroth-order draws for single-update descent (eta=0.05)
R_ZO_SMALL = 300      # draws at eta=0.01
T_UPDATES = 300       # multi-update training length
TRAIN_TOL_B = 1e-9    # settle tol during training arms (matches ep_toy PART D)

RESULTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                            "ep_bounds_results.json")
TOY_RESULTS_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                                "ep_toy_results.json")

rng2 = np.random.default_rng(89)   # all NEW randomness in this script


# ----------------------------------------------------------------------------
# Reconstruct the EXACT ep_toy instance (seed 0, identical draw order)
# ----------------------------------------------------------------------------
W0 = T.make_weights(T.rng)
inputs = T.rng.uniform(-np.pi, np.pi, size=(T.N_PATTERNS, T.N_IN))
targets = T.rng.uniform(-np.pi, np.pi, size=(T.N_PATTERNS, T.N_OUT))
theta_inits = T.rng.uniform(-np.pi, np.pi, size=(T.N_PATTERNS, T.N))


def pattern_init(p):
    th = theta_inits[p].copy()
    th[T.IN_IDX] = inputs[p]
    return th


def upd_matrix(vec_pairs):
    """Pair-space update vector -> symmetric dW matrix (toy convention)."""
    dW = np.zeros((T.N, T.N))
    dW[T.PI, T.PJ] = vec_pairs
    dW[T.PJ, T.PI] = vec_pairs
    return dW


def settle_n(W, theta0, beta, target, n_steps):
    """EXACTLY ep_toy.settle's iteration, truncated at a fixed step count."""
    theta = theta0.copy()
    L = 2.0 * float(np.max(np.sum(np.abs(W), axis=1))) + abs(beta) + 1e-9
    step = 0.9 / L
    for _ in range(n_steps):
        g = T.grad_free(W, theta, beta, target)
        g[T.IN_IDX] = 0.0
        theta = theta - step * g
    return theta


def ep_truncated(W, theta0, beta, target, n):
    """N-step EP: free phase n steps from theta0; each nudged phase n steps
    warm-started from the free endpoint (both phases truncated identically —
    the real-rig protocol)."""
    th_f = settle_n(W, theta0, 0.0, target, n)
    th_p = settle_n(W, th_f, +beta, target, n)
    th_m = settle_n(W, th_f, -beta, target, n)
    sym = (T.dH_dW_pairs(th_p) - T.dH_dW_pairs(th_m)) / (2.0 * beta)
    one = (T.dH_dW_pairs(th_p) - T.dH_dW_pairs(th_f)) / beta
    return sym, one


def loglinear_fit(ns, errs, lo=FIT_ERR_LO, hi=FIT_ERR_HI):
    """Least-squares fit of log(err) vs N on the window lo < err < hi.
    Returns (rate, intercept_C, r_squared, n_points, window_ns)."""
    ns = np.asarray(ns, dtype=float)
    errs = np.asarray(errs, dtype=float)
    mask = (errs > lo) & (errs < hi)
    if mask.sum() < 4:                       # relax window if too few points
        mask = (errs > lo) & (errs < 0.2)
    if mask.sum() < 3:
        return None
    x, y = ns[mask], np.log(errs[mask])
    A = np.vstack([x, np.ones_like(x)]).T
    coef, res, _, _ = np.linalg.lstsq(A, y, rcond=None)
    slope, intercept = coef
    yhat = A @ coef
    ss_res = float(np.sum((y - yhat) ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = 1.0 - ss_res / ss_tot if ss_tot > 0 else float("nan")
    return {"rate": float(-slope), "logC": float(intercept), "r2": r2,
            "n_points": int(mask.sum()),
            "window_ns": [int(n) for n in ns[mask]]}


def main():
    t_start = time.time()
    results = {"config": {
        "beta_bound1": BETA_B, "n_grid": N_GRID, "warm_sigma": WARM_SIGMA,
        "P": P_DIM, "m_align": M_ALIGN, "m_probe": M_PROBE,
        "probe_delta": PROBE_DELTA, "eta_update": ETA_UPDATE,
        "eta_small": ETA_SMALL, "r_zo": R_ZO, "r_zo_small": R_ZO_SMALL,
        "t_updates": T_UPDATES, "train_tol": TRAIN_TOL_B,
        "fit_window": [FIT_ERR_LO, FIT_ERR_HI],
        "instance": "ep_toy seed 0, identical draw order (verified below)",
    }}

    # =========================================================================
    # PART 0 — instance verification against the committed ep_toy_results.json
    # =========================================================================
    print("=" * 78)
    print("PART 0 - instance verification (same W0/patterns as ep_toy seed 0)")
    print("=" * 78)
    free_states, min_eigs, lam_free, g_true = [], [], [], []
    for p in range(T.N_PATTERNS):
        th, iters, ok = T.settle(W0, pattern_init(p), 0.0, targets[p])
        assert ok, f"free settle failed on pattern {p}"
        H = T.hessian_free(W0, th, 0.0, targets[p])
        ev = np.linalg.eigvalsh(H)
        free_states.append(th)
        lam_free.append(ev)
        min_eigs.append(float(ev[0]))
        g_true.append(T.true_grad_implicit(W0, th, targets[p]))
    with open(TOY_RESULTS_PATH) as f:
        toy = json.load(f)
    ref_eigs = toy["hessian_min_eigs_clamped"]
    eig_drift = float(max(abs(a - b) for a, b in zip(min_eigs, ref_eigs)))
    print(f"  clamped Hessian min-eigs: {['%.4f' % e for e in min_eigs]}")
    print(f"  max drift vs ep_toy_results.json: {eig_drift:.3e}")
    assert eig_drift < 1e-9, "instance mismatch — draw order changed?"
    results["instance_check"] = {"min_eigs": min_eigs,
                                 "max_drift_vs_toy_json": eig_drift}

    # ground-truth spot re-check: full FD on pattern 0 vs implicit
    gf0 = T.true_grad_fd(W0, free_states[0], targets[0])
    fd_xcheck = T.rel_err(g_true[0], gf0)
    print(f"  FD-vs-implicit ground-truth re-check (pattern 0): "
          f"rel-err {fd_xcheck:.3e}, cos {T.cos_sim(gf0, g_true[0]):.12f}")
    assert fd_xcheck < 1e-4
    results["ground_truth_fd_recheck_p0"] = {
        "rel_err": fd_xcheck, "cos": T.cos_sim(gf0, g_true[0])}

    # =========================================================================
    # PART 1 — finite-settling bias: measurement + rate prediction
    # =========================================================================
    print("\n" + "=" * 78)
    print(f"PART 1 - finite-settling bias (beta={BETA_B}, both phases "
          f"truncated identically)")
    print("=" * 78)

    # --- reference (fully settled) EP estimates and rate predictions ---------
    ep_inf_sym, ep_inf_1s, rate_pred = [], [], []
    for p in range(T.N_PATTERNS):
        est_s, ok_s = T.ep_estimate(W0, free_states[p], BETA_B, targets[p],
                                    symmetric=True)
        est_1, ok_1 = T.ep_estimate(W0, free_states[p], BETA_B, targets[p],
                                    symmetric=False)
        assert ok_s and ok_1
        ep_inf_sym.append(est_s)
        ep_inf_1s.append(est_1)

        # prediction from the ACTUAL clamped Hessian eigenvalues
        L0 = 2.0 * float(np.max(np.sum(np.abs(W0), axis=1))) + 1e-9
        Lb = L0 + BETA_B
        tau0, taub = 0.9 / L0, 0.9 / Lb
        th_plus, _, okp = T.settle(W0, free_states[p], +BETA_B, targets[p])
        th_minus, _, okm = T.settle(W0, free_states[p], -BETA_B, targets[p])
        assert okp and okm
        Hb = T.hessian_free(W0, th_plus, +BETA_B, targets[p])
        lam_b = np.linalg.eigvalsh(Hb)
        Hm = T.hessian_free(W0, th_minus, -BETA_B, targets[p])
        lam_m = np.linalg.eigvalsh(Hm)
        rho_free = float(np.max(np.abs(1.0 - tau0 * lam_free[p])))
        rho_nudg = float(np.max(np.abs(1.0 - taub * lam_b)))
        rho_nudg_m = float(np.max(np.abs(1.0 - taub * lam_m)))
        rho = max(rho_free, rho_nudg)
        # the symmetric estimator's error carries BOTH nudged relaxations;
        # the slower (softer-Hessian) side dominates the asymptotic rate
        rho_two = max(rho_free, rho_nudg, rho_nudg_m)
        # slow-mode overlap: s = H^{-1} grad_C must have weight on v_min
        gc = np.zeros(T.N)
        gc[T.OUT_IDX] = np.sin(free_states[p][T.OUT_IDX] - targets[p])
        Hf = T.hessian_free(W0, free_states[p], 0.0, targets[p])
        s_vec = np.linalg.solve(Hf, gc[T.FREE_IDX])
        w, V = np.linalg.eigh(Hf)
        overlap = float(abs(V[:, 0] @ (s_vec / np.linalg.norm(s_vec))))
        rate_pred.append({
            "pattern": p, "tau_free": tau0, "tau_nudged": taub,
            "lambda_min_free": float(lam_free[p][0]),
            "lambda_max_free": float(lam_free[p][-1]),
            "lambda_min_nudged": float(lam_b[0]),
            "lambda_min_nudged_minus": float(lam_m[0]),
            "mu_tau": float(taub * lam_b[0]),                 # continuous-flow rate
            "rho_pred": rho,                                  # discrete contraction (+beta side)
            "rate_pred": float(-np.log(rho)),                 # -ln(rho) per step
            "rho_pred_two_sided": rho_two,                    # worst of both nudged sides
            "rate_pred_two_sided": float(-np.log(rho_two)),
            "rho_at_lambda_min": bool(
                abs(rho_nudg - (1.0 - taub * lam_b[0])) < 1e-12),
            "slow_mode_overlap_of_s": overlap,
        })

    # bias floor of the fully settled estimator (ties Bound 1 to the beta sweep)
    bias_floor_sym = [T.rel_err(ep_inf_sym[p], g_true[p])
                      for p in range(T.N_PATTERNS)]
    bias_floor_1s = [T.rel_err(ep_inf_1s[p], g_true[p])
                     for p in range(T.N_PATTERNS)]
    print(f"  settled-estimator bias floor vs truth (rel): "
          f"sym mean {np.mean(bias_floor_sym):.3e}, "
          f"1-sided mean {np.mean(bias_floor_1s):.3e} "
          f"(toy beta-sweep at 0.1: 2.000e-03 / 4.233e-02)")
    results["bias_floor_settled"] = {"sym": bias_floor_sym,
                                     "one_sided": bias_floor_1s}

    # --- truncation curves for three start regimes ---------------------------
    warm_starts = []
    for p in range(T.N_PATTERNS):
        pert = np.zeros(T.N)
        pert[T.FREE_IDX] = rng2.normal(0.0, WARM_SIGMA, size=len(T.FREE_IDX))
        warm_starts.append(free_states[p] + pert)
    start_arms = {"settled": free_states, "warm": warm_starts,
                  "cold": [pattern_init(p) for p in range(T.N_PATTERNS)]}

    curves = {}     # curves[arm][p] = list of per-N dicts
    for arm, starts in start_arms.items():
        curves[arm] = []
        for p in range(T.N_PATTERNS):
            rows = []
            for n in N_GRID:
                est_s, est_1 = ep_truncated(W0, starts[p], BETA_B,
                                            targets[p], n)
                rows.append({
                    "N": n,
                    "trunc_rel_sym": T.rel_err(est_s, ep_inf_sym[p]),
                    "trunc_rel_1s": T.rel_err(est_1, ep_inf_1s[p]),
                    "truth_rel_sym": T.rel_err(est_s, g_true[p]),
                    "truth_rel_1s": T.rel_err(est_1, g_true[p]),
                    "cos_truth_sym": T.cos_sim(est_s, g_true[p]),
                    "cos_truth_1s": T.cos_sim(est_1, g_true[p]),
                    "norm_ratio_sym": float(np.linalg.norm(est_s)
                                            / np.linalg.norm(ep_inf_sym[p])),
                })
            curves[arm].append(rows)
    results["truncation_curves"] = curves

    # --- log-linear tail fits vs prediction -----------------------------------
    print(f"\n  {'p':>2} | {'mu*tau':>8} | {'-ln(rho)':>9} | {'2-sided':>8} | "
          f"{'fit settled':>11} | {'ratio2':>6} | {'R^2':>7} | "
          f"{'fit warm':>9} | {'fit cold':>9} | {'s-overlap':>9}")
    fits = []
    for p in range(T.N_PATTERNS):
        row = {"pattern": p}
        for arm in start_arms:
            ns = [r["N"] for r in curves[arm][p]]
            errs = [r["trunc_rel_sym"] for r in curves[arm][p]]
            row[arm] = loglinear_fit(ns, errs)
        pred = rate_pred[p]
        r_fit = row["settled"]["rate"] if row["settled"] else float("nan")
        row["rate_pred"] = pred["rate_pred"]
        row["rate_pred_two_sided"] = pred["rate_pred_two_sided"]
        row["mu_tau"] = pred["mu_tau"]
        row["ratio_fit_over_pred"] = float(r_fit / pred["rate_pred"])
        row["ratio_fit_over_pred_two_sided"] = float(
            r_fit / pred["rate_pred_two_sided"])
        fits.append(row)
        print(f"  {p:>2} | {pred['mu_tau']:8.5f} | {pred['rate_pred']:9.5f} | "
              f"{pred['rate_pred_two_sided']:8.5f} | "
              f"{r_fit:11.5f} | {row['ratio_fit_over_pred_two_sided']:6.3f} | "
              f"{row['settled']['r2']:7.5f} | "
              f"{row['warm']['rate'] if row['warm'] else float('nan'):9.5f} | "
              f"{row['cold']['rate'] if row['cold'] else float('nan'):9.5f} | "
              f"{pred['slow_mode_overlap_of_s']:9.4f}")
    results["rate_prediction"] = rate_pred
    results["rate_fits"] = fits

    # --- the practically loaded cell: N = 3 (and certification N*) -----------
    print(f"\n  N=3 cell (the T5 rig's settling budget), symmetric estimator:")
    n3 = {}
    for arm in start_arms:
        cell = []
        for p in range(T.N_PATTERNS):
            r3 = next(r for r in curves[arm][p] if r["N"] == 3)
            cell.append(r3)
        n3[arm] = {
            "trunc_rel_sym_mean": float(np.mean([c["trunc_rel_sym"] for c in cell])),
            "truth_rel_sym_mean": float(np.mean([c["truth_rel_sym"] for c in cell])),
            "cos_truth_sym_mean": float(np.mean([c["cos_truth_sym"] for c in cell])),
            "cos_truth_sym_per_pattern": [c["cos_truth_sym"] for c in cell],
            "norm_ratio_sym_mean": float(np.mean([c["norm_ratio_sym"] for c in cell])),
            "truth_rel_1s_mean": float(np.mean([c["truth_rel_1s"] for c in cell])),
            "cos_truth_1s_mean": float(np.mean([c["cos_truth_1s"] for c in cell])),
        }
        print(f"    {arm:8s}: cos(EP_3, grad) = {n3[arm]['cos_truth_sym_mean']:.4f}, "
              f"rel-err vs truth = {n3[arm]['truth_rel_sym_mean']:.3f}, "
              f"|EP_3|/|EP_inf| = {n3[arm]['norm_ratio_sym_mean']:.3f}  "
              f"[1-sided: cos {n3[arm]['cos_truth_1s_mean']:.4f}, "
              f"rel-err {n3[arm]['truth_rel_1s_mean']:.3f}]")
    # predicted mode recovery at N=3: 1 - (1 - tau*lambda_i)^3
    mode_rec = []
    for p in range(T.N_PATTERNS):
        taub = rate_pred[p]["tau_nudged"]
        rec = 1.0 - (1.0 - taub * lam_free[p]) ** 3
        mode_rec.append({"pattern": p, "slowest": float(rec[0]),
                         "median": float(np.median(rec)),
                         "fastest": float(rec[-1])})
    print(f"    predicted N=3 mode recovery 1-(1-tau*lambda)^3: "
          f"slowest {np.mean([m['slowest'] for m in mode_rec]):.3f}, "
          f"median {np.mean([m['median'] for m in mode_rec]):.3f}, "
          f"fastest {np.mean([m['fastest'] for m in mode_rec]):.3f} "
          f"(pattern means)")
    results["n3_cell"] = n3
    results["n3_mode_recovery_pred"] = mode_rec

    # N*: first grid N whose truncation error is below the settled bias floor
    n_star = []
    for p in range(T.N_PATTERNS):
        below = [r["N"] for r in curves["settled"][p]
                 if r["trunc_rel_sym"] < bias_floor_sym[p]]
        fit = fits[p]["settled"]
        # solve C * exp(-r N) = bias_floor (both sides relative errors)
        n_pred = (fit["logC"] - math.log(bias_floor_sym[p])) / fit["rate"]
        n_star.append({"pattern": p,
                       "first_grid_N_below_bias_floor": below[0] if below else None,
                       "N_star_pred_from_fit": float(n_pred)})
    print(f"    N* (truncation error sinks below the beta={BETA_B} bias floor): "
          f"grid {[x['first_grid_N_below_bias_floor'] for x in n_star]}, "
          f"fit-predicted {['%.0f' % x['N_star_pred_from_fit'] for x in n_star]}")
    results["n_star"] = n_star

    # =========================================================================
    # PART 2 — variance separation at P = 175
    # =========================================================================
    print("\n" + "=" * 78)
    print(f"PART 2 - variance separation (P = {P_DIM})")
    print("=" * 78)

    g_batch = np.mean(np.stack(g_true), axis=0)
    g_hat = g_batch / np.linalg.norm(g_batch)
    ep_batch = np.mean(np.stack(ep_inf_sym), axis=0)
    print(f"  ||g_batch|| = {np.linalg.norm(g_batch):.6f}; "
          f"cos(EP_batch, g_batch) = {T.cos_sim(ep_batch, g_batch):.9f} "
          f"(beta={BETA_B} symmetric, fully settled)")

    # --- (a) alignment distribution ------------------------------------------
    U = rng2.normal(size=(M_ALIGN, P_DIM))
    U /= np.linalg.norm(U, axis=1, keepdims=True)
    cosines = U @ g_hat
    abs_cos = np.abs(cosines)
    mean_pred_exact = math.exp(math.lgamma(P_DIM / 2.0)
                               - math.lgamma((P_DIM + 1) / 2.0)) / math.sqrt(math.pi)
    rms_pred = 1.0 / math.sqrt(P_DIM)
    align = {
        "P": P_DIM, "n_draws": M_ALIGN,
        "mean_abs_cos": float(np.mean(abs_cos)),
        "rms_cos": float(np.sqrt(np.mean(cosines ** 2))),
        "median_abs_cos": float(np.median(abs_cos)),
        "q90_abs_cos": float(np.quantile(abs_cos, 0.90)),
        "max_abs_cos": float(np.max(abs_cos)),
        "mean_pred_exact": mean_pred_exact,
        "mean_pred_asymptotic_sqrt_2_over_piP": math.sqrt(2.0 / (math.pi * P_DIM)),
        "rms_pred_1_over_sqrtP": rms_pred,
        "ep_alignment_settled": float(T.cos_sim(ep_batch, g_batch)),
        "hist_counts": np.histogram(abs_cos, bins=40, range=(0.0, 0.4))[0].tolist(),
        "hist_range": [0.0, 0.4],
    }
    print(f"  zeroth-order |cos(u, g)|: mean {align['mean_abs_cos']:.5f} "
          f"(exact pred {mean_pred_exact:.5f}), "
          f"RMS {align['rms_cos']:.5f} (pred 1/sqrt(P) = {rms_pred:.5f}), "
          f"q90 {align['q90_abs_cos']:.5f}, max {align['max_abs_cos']:.5f}")
    results["alignment"] = align

    # --- settle-verified sign probes ------------------------------------------
    def batch_cost(W, warm):
        cs, new_warm = [], []
        for p in range(T.N_PATTERNS):
            th, _, ok = T.settle(W, warm[p], 0.0, targets[p], tol=1e-10)
            assert ok
            new_warm.append(th)
            cs.append(T.cost(th, targets[p]))
        return float(np.mean(cs)), new_warm

    c0, _ = batch_cost(W0, free_states)
    Up = rng2.normal(size=(M_PROBE, P_DIM))
    Up /= np.linalg.norm(Up, axis=1, keepdims=True)
    sign_agree, lin_preds, meas_dcs = 0, [], []
    for m in range(M_PROBE):
        dW = upd_matrix(PROBE_DELTA * Up[m])
        cm, _ = batch_cost(W0 + dW, free_states)
        dc = cm - c0
        pred = PROBE_DELTA * float(Up[m] @ g_batch)
        lin_preds.append(pred)
        meas_dcs.append(dc)
        if np.sign(dc) == np.sign(pred):
            sign_agree += 1
    lin_preds, meas_dcs = np.array(lin_preds), np.array(meas_dcs)
    probe_corr = float(np.corrcoef(lin_preds, meas_dcs)[0, 1])
    probe = {"n_probes": M_PROBE, "delta": PROBE_DELTA,
             "sign_agreement": sign_agree / M_PROBE,
             "corr_lin_vs_measured": probe_corr,
             "regression_slope": float(np.polyfit(lin_preds, meas_dcs, 1)[0])}
    print(f"  settle-verified probes (delta={PROBE_DELTA}): sign agreement "
          f"{probe['sign_agreement']:.3f}, corr {probe_corr:.6f}, "
          f"slope {probe['regression_slope']:.4f}")
    results["sign_probe_verification"] = probe

    # --- (b) single-update descent at matched norm ----------------------------
    def descent_of(direction_pairs, eta):
        d = direction_pairs / np.linalg.norm(direction_pairs)
        cm, _ = batch_cost(W0 + upd_matrix(-eta * d), free_states)
        return cm - c0

    def zo_descent_draws(eta, n_draws):
        rows = []
        for _ in range(n_draws):
            u = rng2.normal(size=P_DIM)
            u /= np.linalg.norm(u)
            cp, _ = batch_cost(W0 + upd_matrix(eta * u), free_states)
            cn, _ = batch_cost(W0 + upd_matrix(-eta * u), free_states)
            dcp, dcn = cp - c0, cn - c0
            rows.append((dcp, dcn, float(abs(u @ g_hat))))
        dcp = np.array([r[0] for r in rows])
        dcn = np.array([r[1] for r in rows])
        acos = np.array([r[2] for r in rows])
        accept_only = np.where(dcp < 0.0, dcp, 0.0)         # Dec-18: reject -> no move
        sign_fold = np.where(dcp < 0.0, dcp, dcn)           # reject -> apply -u blind
        return {"mean_accept_only": float(np.mean(accept_only)),
                "mean_sign_fold": float(np.mean(sign_fold)),
                "sd_sign_fold": float(np.std(sign_fold)),
                "accept_rate": float(np.mean(dcp < 0.0)),
                "mean_abs_cos_of_draws": float(np.mean(acos)),
                "n_draws": n_draws}

    single = {}
    for eta, n_draws in [(ETA_UPDATE, R_ZO), (ETA_SMALL, R_ZO_SMALL)]:
        d_exact = descent_of(g_batch, eta)          # step along -g
        d_ep = descent_of(ep_batch, eta)            # step along -EP
        zo = zo_descent_draws(eta, n_draws)
        # bonus arms: truncated EP at N=3 (settled + warm starts)
        ep3_settled = np.mean(np.stack(
            [ep_truncated(W0, free_states[p], BETA_B, targets[p], 3)[0]
             for p in range(T.N_PATTERNS)]), axis=0)
        ep3_warm = np.mean(np.stack(
            [ep_truncated(W0, warm_starts[p], BETA_B, targets[p], 3)[0]
             for p in range(T.N_PATTERNS)]), axis=0)
        d_ep3_settled = descent_of(ep3_settled, eta)
        d_ep3_warm = descent_of(ep3_warm, eta)
        single[f"eta_{eta}"] = {
            "eta": eta, "c0": c0,
            "dC_exact": d_exact, "dC_ep": d_ep,
            "dC_ep3_settled": d_ep3_settled, "dC_ep3_warm": d_ep3_warm,
            "zo": zo,
            "ratio_ep_over_exact": d_ep / d_exact,
            "ratio_zo_signfold_over_exact": zo["mean_sign_fold"] / d_exact,
            "ratio_zo_acceptonly_over_exact": zo["mean_accept_only"] / d_exact,
            "ratio_ep3_settled_over_exact": d_ep3_settled / d_exact,
            "ratio_ep3_warm_over_exact": d_ep3_warm / d_exact,
            "pred_ratio_mean_abs_cos": mean_pred_exact,
            "cos_ep3_settled_vs_g": T.cos_sim(ep3_settled, g_batch),
            "cos_ep3_warm_vs_g": T.cos_sim(ep3_warm, g_batch),
        }
        s = single[f"eta_{eta}"]
        print(f"\n  single-update descent, matched norm eta={eta} "
              f"(zo: {n_draws} draws):")
        print(f"    exact  : dC = {d_exact:+.6f}")
        print(f"    EP     : dC = {d_ep:+.6f}   (ratio {s['ratio_ep_over_exact']:.4f})")
        print(f"    EP N=3 : dC = {d_ep3_settled:+.6f} settled / "
              f"{d_ep3_warm:+.6f} warm  (ratios "
              f"{s['ratio_ep3_settled_over_exact']:.4f} / "
              f"{s['ratio_ep3_warm_over_exact']:.4f})")
        print(f"    zo     : dC = {zo['mean_sign_fold']:+.6f} sign-fold / "
              f"{zo['mean_accept_only']:+.6f} accept-only  (ratios "
              f"{s['ratio_zo_signfold_over_exact']:.4f} / "
              f"{s['ratio_zo_acceptonly_over_exact']:.4f}; "
              f"pred ~E|cos| = {mean_pred_exact:.4f}; "
              f"accept rate {zo['accept_rate']:.3f})")
    results["single_update"] = single

    # --- (c) multi-update training curves, matched per-update norm ------------
    print(f"\n  multi-update training: {T_UPDATES} updates, matched norm "
          f"eta={ETA_UPDATE}")

    def mean_free_cost(W, warm):
        cs = []
        for p in range(T.N_PATTERNS):
            th, _, ok = T.settle(W, warm[p], 0.0, targets[p], tol=TRAIN_TOL_B)
            assert ok
            warm[p] = th
            cs.append(T.cost(th, targets[p]))
        return float(np.mean(cs)), warm

    arms_curves, zo_accepts = {}, 0
    for arm in ["exact", "ep", "zo_accept"]:
        W = W0.copy()
        warm = [pattern_init(p) for p in range(T.N_PATTERNS)]
        cur, warm = mean_free_cost(W, warm)
        curve = [cur]
        accepts = 0
        for step in range(T_UPDATES):
            if arm == "exact":
                g = np.mean(np.stack(
                    [T.true_grad_implicit(W, warm[p], targets[p])
                     for p in range(T.N_PATTERNS)]), axis=0)
                W = W + upd_matrix(-ETA_UPDATE * g / np.linalg.norm(g))
                cur, warm = mean_free_cost(W, warm)
            elif arm == "ep":
                ests = []
                for p in range(T.N_PATTERNS):
                    est, ok = T.ep_estimate(W, warm[p], BETA_B, targets[p],
                                            symmetric=True, tol=TRAIN_TOL_B)
                    assert ok
                    ests.append(est)
                g = np.mean(np.stack(ests), axis=0)
                W = W + upd_matrix(-ETA_UPDATE * g / np.linalg.norm(g))
                cur, warm = mean_free_cost(W, warm)
            else:  # zo_accept — the Dec-18 propose/test/accept rule, faithful
                u = rng2.normal(size=P_DIM)
                u /= np.linalg.norm(u)
                W_cand = W + upd_matrix(ETA_UPDATE * u)
                warm_cand = [w.copy() for w in warm]
                c_cand, warm_cand = mean_free_cost(W_cand, warm_cand)
                if c_cand < cur:
                    W, warm, cur = W_cand, warm_cand, c_cand
                    accepts += 1
            curve.append(cur)
        arms_curves[arm] = curve
        if arm == "zo_accept":
            zo_accepts = accepts
        print(f"    {arm:10s}: cost {curve[0]:.4f} -> {curve[-1]:.4f} "
              f"({100.0 * (1 - curve[-1] / curve[0]):+.1f}%)"
              + (f"  [accepted {accepts}/{T_UPDATES}]"
                 if arm == "zo_accept" else ""))
    results["training_arms"] = {
        "curves": arms_curves,
        "final": {k: v[-1] for k, v in arms_curves.items()},
        "zo_accept_count": zo_accepts,
        "note": ("per-UPDATE accounting at matched update norm; settle-count "
                 "per update differs by arm (exact: 1 settle + adjoint; ep: 3 "
                 "settles; zo: 2 settles) — see doc for the honest budget."),
    }

    # =========================================================================
    # VERDICTS
    # =========================================================================
    print("\n" + "=" * 78)
    print("VERDICTS (toy scale: N=20 oscillators, P=175 weights)")
    print("=" * 78)
    ratios = [f["ratio_fit_over_pred_two_sided"] for f in fits]
    r2s = [f["settled"]["r2"] for f in fits]
    v_b1 = all(abs(r - 1.0) < 0.15 for r in ratios) and all(r > 0.99 for r in r2s)
    n3s = n3["settled"]
    v_b2 = (n3s["trunc_rel_sym_mean"]
            > 10.0 * float(np.mean(bias_floor_sym)))
    v_b3 = (abs(align["mean_abs_cos"] / mean_pred_exact - 1.0) < 0.05
            and abs(align["rms_cos"] / rms_pred - 1.0) < 0.05)
    s05 = single[f"eta_{ETA_UPDATE}"]
    v_b4 = (0.9 < s05["ratio_ep_over_exact"] < 1.1
            and 0.0 < s05["ratio_zo_signfold_over_exact"] < 3.0 * rms_pred)
    v_b5 = (arms_curves["zo_accept"][-1] > 2.0 * arms_curves["ep"][-1]
            and arms_curves["ep"][-1] < 0.5 * arms_curves["ep"][0])
    verdicts = {
        "B1_rate_matches_hessian_prediction": bool(v_b1),
        "B1_detail": f"fit/pred ratios {['%.3f' % r for r in ratios]}, "
                     f"R^2 {['%.5f' % r for r in r2s]}",
        "B2_N3_is_truncation_dominated": bool(v_b2),
        "B2_detail": f"N=3 settled-start trunc rel-err {n3s['trunc_rel_sym_mean']:.3f} "
                     f"vs settled bias floor {np.mean(bias_floor_sym):.2e} "
                     f"({n3s['trunc_rel_sym_mean'] / np.mean(bias_floor_sym):.0f}x)",
        "B3_zo_alignment_matches_1_over_sqrtP": bool(v_b3),
        "B3_detail": f"mean|cos| {align['mean_abs_cos']:.5f} vs pred "
                     f"{mean_pred_exact:.5f}; RMS {align['rms_cos']:.5f} vs "
                     f"{rms_pred:.5f}",
        "B4_descent_ordering_single_update": bool(v_b4),
        "B4_detail": f"EP/exact {s05['ratio_ep_over_exact']:.4f}; "
                     f"zo/exact {s05['ratio_zo_signfold_over_exact']:.4f} "
                     f"(pred ~{mean_pred_exact:.4f})",
        "B5_training_ordering_ep_matches_exact_beats_zo": bool(v_b5),
        "B5_detail": f"finals: exact {arms_curves['exact'][-1]:.4f}, "
                     f"ep {arms_curves['ep'][-1]:.4f}, "
                     f"zo {arms_curves['zo_accept'][-1]:.4f}",
    }
    for k, v in verdicts.items():
        if k.endswith("_detail"):
            print(f"      {v}")
        else:
            print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    results["verdicts"] = verdicts
    results["runtime_seconds"] = round(time.time() - t_start, 1)

    with open(RESULTS_PATH, "w") as f:
        json.dump(results, f, indent=2)
    print(f"\nresults written to {RESULTS_PATH} "
          f"({results['runtime_seconds']} s)")


if __name__ == "__main__":
    main()

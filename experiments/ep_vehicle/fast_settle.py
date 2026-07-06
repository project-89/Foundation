#!/usr/bin/env python3
"""
THE FAST-CERTIFIED-SETTLE — Fiedler deflation + certified bounded-depth EP.

Implements foundation/docs/FAST_SETTLE_PREREG_2026-07-05.md (frozen §1-9).

THE PROBLEM (the compute wall): at the QLRO edge the softest clamped-Hessian
eigenvalue mu_min = lambda_2(H_FF) -> 0, so the certified settle depth
    N* = ceil( ln(C0/eps) / (-ln(1 - tau*mu_min)) )
EXPLODES (critical_carry: N* ~= 2413-2776, the 4.9 h verdict run).  H_FF is the
GROUNDED WEIGHTED GRAPH LAPLACIAN (GroundedLaplacian.lean), so the slow mode is
EXACTLY its Fiedler vector v2, and it is LOW-RANK — one dominant soft mode.

THE FIX (two composable levers, both with in-tree backing):
  (1) FIEDLER DEFLATION — the k softest eigenmodes of H_FF (the Fiedler cluster;
      k by the frozen largest-low-end-gap rule) are the ONLY modes that plain GD
      leaves under-converged at N_fix; the complement (rate lambda_{k+1} >>
      lambda_2) is done.  We realize the deflation SAFELY as a post-hoc
      RICHARDSON EXTRAPOLATION of the soft modes' geometric tails (NOT an in-loop
      Newton step): plain GD to N_fix is byte-identical to brute's first N_fix
      steps (same basin, guaranteed), then each soft coordinate a_i (its tail is
      exactly geometric once the complement has decayed) is extrapolated to its
      plain-GD limit a_inf = (a_n - rho_i^gap a_{n-gap})/(1 - rho_i^gap) with the
      KNOWN rate rho_i = 1 - tau*lambda_i.  The jump is accepted only if it
      reduces ||grad|| (it cannot leave the basin), and if the settle is not yet
      converged it CONTINUES plain GD to N* (== brute, zero waste).  So the fast
      settle is NEVER worse than brute and is faster exactly when the soft tail is
      clean.  (The engine already computes v2: lattice_engine/src/spectral.rs.)
      [WHY extrapolation, not in-loop Newton: on the periodic Kuramoto energy the
      naive deflated-Newton step c/lambda_1 (amplification 1/lambda_1 ~= 6.7)
      RUNS AWAY far from equilibrium and lands in a WRONG basin of the rugged XY
      reservoir — measured FAST-BUT-WRONG (rel-err 10^2-10^3, silent basin hops).
      Extrapolation of plain GD's own convergent sequence cannot hop basins.]
  (2) CERTIFIED BOUNDED-DEPTH EP — EP_BOUNDS_2026-07-03.md PROVED
      |EP_N - EP_inf| <= C * e^{-mu*tau*N} with the symmetric-nudge first-order
      free-phase cancellation.  Deflation raises the effective mu to lambda_{k+1}
      => a small fixed N_fix suffices, with a KNOWN bounded bias (an accuracy
      knob with a certificate, not an error).

They COMPOSE: at N_fix all modes but the k soft ones have decayed; extrapolating
those realizes the depth N_fix = ceil( ln(C0/eps) / (-ln(1 - tau*lambda_{k+1})) )
~= N* * lambda_2/lambda_{k+1}, at the deflated rate.

WHAT IS REUSED, VERBATIM (import, NO fork):
  * ep_vehicle.py — grad_theta, settle_n, settle_tol, hessian_free, hess_vec,
    dHdW_pairs, decode, cost, evaluate, upd_matrix, step_of, PHI_IN/PSI_OUT,
    the grammar/codes, rel_err/cos_sim.  fast_settle() is BUILT ON these (the
    per-step gradient IS ev.grad_theta; the Hessian IS ev.hessian_free) — not one
    physics function is copied.
  * critical_carry_vehicle.py — the ACTUAL critical substrate (patch_ev() +
    make_weights_reservoir at K_int=0.90; the tau_e-CONFIRMED QLRO edge).

THE FROZEN CORRECTNESS GATE (anti "fast-but-wrong"), on the critical vehicle,
>= 2 seeds, ALL must pass for FAST-CERTIFIED-CONFIRMED:
  (i)  cos(fast_grad, brute_N*_grad) >= 0.99  AND  the fast truncation bias
       (settled-start protocol, matching ev.certify) <= the PROVEN EP_BOUNDS bound
       C * e^{-lambda_{k+1}*tau*N_fix}, with C = ||J||*||s|| (EP_BOUNDS:120, the
       e0=0 spectral-filter corollary EP_BOUNDS:141-146; C_rel := C/||EP_inf|| >= 1
       because EP_inf = -J*s).  The bound is CHECKED, never assumed.
  (ii) end-to-end: a short EP training run with fast_settle trains the SAME model
       as brute_settle — NOISE-AWARE: fast/brute mean held-out acc (over N_HO_STREAMS
       streams) agree within the MEASURED single-model stream-spread noise floor,
       AND the weight trajectories match (||W_fast-W_brute||/||W_brute|| <= W_REL_TOL).
       [single-stream held-out acc at this near-chance shape is noise-dominated —
       its spread 0.05-0.11 exceeds any hand-picked tol; MEASURED, prereg §5.1.]
  (iii) speedup = settles/sec(fast) / settles/sec(brute) at the critical point.

FROZEN both-way tokens (prereg §8):
  FAST-CERTIFIED-CONFIRMED : (i) & (ii) pass on all seeds AND median MEASURED
                             speedup >= FROZEN_MIN_SPEEDUP (every seed > 1.0).
  FAST-BUT-WRONG           : speedup >= floor BUT (i) or (ii) fails — speed is
                             NOT free; the deflation broke the learning signal.
  NO-SPEEDUP               : median speedup < FROZEN_MIN_SPEEDUP — deflation +
                             bounded depth do not help (criticality not low-rank
                             as assumed, or overhead eats it — a spectrum finding).

Tiers (OPS discipline): MEASURED (benchmarked wall-clock) / DERIVED (algorithmic,
from the spectral gap) / PROJECTED (Pi, explicit hardware model, FLAGGED) / SPEC.

Run:
  smoke     : python3 fast_settle.py --mode smoke
  benchmark : python3 fast_settle.py --mode benchmark
"""

import argparse
import json
import math
import os
import sys
import time

import numpy as np

_HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _HERE)

import ep_vehicle as ev                 # reused verbatim (physics)
import critical_carry_vehicle as cc     # the critical substrate (patch_ev, make_weights_reservoir)

# ============================================================================
# FROZEN CONSTANTS (prereg §3, §5, §8)
# ============================================================================
PREREG = "docs/FAST_SETTLE_PREREG_2026-07-05.md"

# --- deflation / bounded-depth ---
K_MAX = 6                    # cap for the k-selection gap search
C0 = ev.C0_PREFACTOR         # 10.0 (inherited — same depth formula as ev.certify)
EPS = ev.EPS_TRUNC           # 0.05 (inherited stated bias budget)
EXTRAP_GAP = 100             # snapshot lag for the Richardson soft-mode extrapolation
G_TOL = 2e-3                 # convergence certificate on max|grad_free| (>= brute-at-N* residual)

# --- FROZEN gate thresholds (prereg §8) ---
COS_MIN = 0.99               # gate (i): cos(fast, brute) floor
FROZEN_MIN_SPEEDUP = 1.30    # gate (iii): median MEASURED speedup floor; every seed must be > 1.0
# gate (ii): held-out acc on a SINGLE 160-token near-chance stream has an intrinsic single-model
# spread of ~0.05-0.11 (MEASURED, prereg §5.1) — larger than any hand-picked acc tol, so a
# single-stream tol is noise-dominated and cannot certify learning-equivalence. The frozen gate (ii)
# is therefore a NOISE-AWARE, self-calibrating equivalence test: the fast/brute mean held-out acc
# (over N_HO_STREAMS independent streams) must agree within the MEASURED single-model noise floor,
# AND the weight trajectories must match. (END2END_ACC_TOL below is REPORTED single-stream only.)
END2END_ACC_TOL = 0.03       # REPORTED single-stream |diff| (informational; NOT the frozen gate)
N_HO_STREAMS = 5             # gate (ii): independent held-out streams for the noise floor
W_REL_TOL = 0.02             # gate (ii): ||W_fast - W_brute|| / ||W_brute|| (weight-trajectory match)

# --- shapes ---
BENCH_SEEDS = [42, 43, 44]           # spectrum + gate (i) + speedup: all 3 critical seeds
E2E_SEEDS = [42, 43]                 # gate (ii) end-to-end: 2 seeds (>= 2 required)
E2E_EPOCHS = 8                       # enough to train a clear signal above chance (0.083)
E2E_LEN = 160
HO_STREAM_SEEDS = [892, 893, 894, 895, 896]
BLOCK = ev.BLOCK_DEFAULT             # 32 (inherited)
TIMEIT_REPS = 4                      # per-window wall-clock repetitions
WARM_PERT_RAD = 0.15                 # off-equilibrium carry perturbation for the cos / speedup test

# frozen deep-basin / critical N* references (read from committed runs; NEVER re-tuned)
DEEP_BASIN_NSTAR_RANGE = [491, 1521]          # ep_vehicle_results_verdict.json
CRITICAL_NSTAR_REF = {42: 2413, 43: 2776, 44: 1915}   # critical_carry_results.json cert_init


# ============================================================================
# THE FAST-CERTIFIED SETTLE
# ============================================================================
def select_k(eigvals_ascending, k_max=K_MAX):
    """FROZEN k-selection rule (prereg §3.2): deflate the soft cluster =
    the modes below the LARGEST relative gap in the low end of the spectrum.
    k = 1 + argmax_{i in [0, k_max)} lambda_{i+1}/lambda_i.  On the critical
    vehicle this returns k=1 on every seed (one Fiedler soft mode; gap
    lambda_2/lambda_1 in [1.94, 3.24]).  Returned k modes are deflated; the
    softest RETAINED mode is lambda_{k} (0-indexed) = the effective rate."""
    w = eigvals_ascending
    m = min(k_max, len(w) - 1)
    gaps = [w[i + 1] / w[i] for i in range(m)]
    return int(np.argmax(gaps)) + 1


def compute_nfix(tau, lam_eff, c0=C0, eps=EPS):
    """Certified bounded depth at the DEFLATED rate lam_eff = lambda_{k+1}
    (same depth formula as ev.certify, EP_BOUNDS §1.3).  N_fix ~= N* *
    lambda_2/lambda_{k+1}."""
    rho = 1.0 - tau * lam_eff
    return int(math.ceil(math.log(c0 / eps) / (-math.log(rho))))


def fast_settle(W, theta0, beta, psi, k, n_fix, n_star, gap=EXTRAP_GAP):
    """Fiedler-deflated settle via SAFE Richardson extrapolation.

    (1) Plain GD for n_fix steps (byte-identical to ev.settle_n's first n_fix
        steps => brute's basin, guaranteed), snapshotting the free state at
        n_fix - gap.  At n_fix all Hessian modes but the k soft ones have decayed.
    (2) Eigensolve the k soft modes of H_FF at the (near-equilibrium) n_fix point
        [H_FF = ev.hessian_free = the grounded weighted graph Laplacian; the k
        softest eigenvectors are the Fiedler cluster].
    (3) Richardson-extrapolate each soft coordinate to its plain-GD limit
        a_inf = (a_n - rho^gap a_{n-gap}) / (1 - rho^gap), rho = 1 - tau*lambda_i
        (known rate; the tail is exactly geometric once the complement is gone).
        The jump is ACCEPTED only if it reduces max|grad_free| (it moves along the
        soft subspace and cannot cross a barrier); this is the anti-runaway guard.
    (4) CONVERGENCE CERTIFICATE + self-heal: if not yet converged
        (max|grad_free| >= G_TOL), CONTINUE plain GD from the n_fix state to at
        most n_star steps (== brute's remaining trajectory, zero waste).

    Returns (theta, converged, steps_used).  The returned state is ALWAYS at
    least brute-quality: converged fast, or plain-GD-continued to n_star (= brute).
    Pass n_star = n_fix to force the FIXED-DEPTH deflated estimate (the certified
    object of gate (i)); pass the real n_star to self-heal (training)."""
    theta = theta0.copy()
    step = ev.step_of(W, beta)
    IN, F = ev.IN_IDX, ev.FREE_IDX
    snap = None
    for it in range(n_fix):
        g = ev.grad_theta(W, theta, beta, psi)
        g[IN] = 0.0
        theta = theta - step * g
        if it == n_fix - gap - 1:
            snap = theta[F].copy()
    # (2) Fiedler eigenbasis at the near-equilibrium n_fix point
    w, V = np.linalg.eigh(ev.hessian_free(W, theta, beta, psi))
    vals, vecs = w[:k], V[:, :k]
    g0 = ev.grad_theta(W, theta, beta, psi)
    g0[IN] = 0.0
    gn0 = float(np.max(np.abs(g0[F])))
    # (3) guarded Richardson extrapolation of the soft-mode tails
    if snap is not None and gap < n_fix:
        rg = (1.0 - step * vals) ** gap
        a_n = vecs.T @ theta[F]
        a_g = vecs.T @ snap
        jump = vecs @ (rg * (a_n - a_g) / (1.0 - rg))
        th_c = theta.copy()
        th_c[F] = theta[F] + jump
        gc = ev.grad_theta(W, th_c, beta, psi)
        gc[IN] = 0.0
        if float(np.max(np.abs(gc[F]))) < gn0:          # accept: strictly better, in-basin
            theta = th_c
    # (4) convergence certificate + self-heal (continue plain GD to <= n_star)
    it = n_fix
    while it < n_star:
        g = ev.grad_theta(W, theta, beta, psi)
        g[IN] = 0.0
        if float(np.max(np.abs(g[F]))) < G_TOL:
            break
        theta = theta - step * g
        it += 1
    g = ev.grad_theta(W, theta, beta, psi)
    g[IN] = 0.0
    converged = float(np.max(np.abs(g[F]))) < G_TOL
    return theta, converged, it


# ============================================================================
# EP window / estimator on the fast settle (reuses ev readout verbatim)
# ============================================================================
def fast_ep_window(W, state, tok, tok_next, k, n_fix, n_star):
    """EP window (ev.ep_window's protocol) with the fast-certified settle: free
    settle from the carried state, then symmetric +/-beta nudges from the free
    endpoint.  Each settle self-heals to brute-quality (fast when the soft tail
    is clean)."""
    th = state.copy()
    th[ev.IN_IDX] = ev.PHI_IN[tok]
    th_f, c1, s1 = fast_settle(W, th, 0.0, None, k, n_fix, n_star)
    psi = ev.PSI_OUT[tok_next]
    th_p, c2, s2 = fast_settle(W, th_f, +ev.BETA, psi, k, n_fix, n_star)
    th_m, c3, s3 = fast_settle(W, th_f, -ev.BETA, psi, k, n_fix, n_star)
    est = (ev.dHdW_pairs(th_p) - ev.dHdW_pairs(th_m)) / (2.0 * ev.BETA)
    return est, th_f, ev.cost(th_f, psi), ev.decode(th_f), (c1 and c2 and c3), s1 + s2 + s3


def brute_ep_estimator(W, th_start, psi, n):
    """The brute EP estimator: free settle_n(n) from th_start, symmetric nudges
    settle_n(n) from the free endpoint (ev.settle_n verbatim)."""
    th_f = ev.settle_n(W, th_start, 0.0, None, n)
    th_p = ev.settle_n(W, th_f, +ev.BETA, psi, n)
    th_m = ev.settle_n(W, th_f, -ev.BETA, psi, n)
    return (ev.dHdW_pairs(th_p) - ev.dHdW_pairs(th_m)) / (2.0 * ev.BETA), th_f


def fast_ep_estimator(W, th_start, psi, k, n_fix, n_star):
    """Fast EP estimator.  n_star = n_fix => FIXED-DEPTH deflated estimate (the
    certified-bias object); n_star > n_fix => self-healing (training-realistic)."""
    th_f, _, _ = fast_settle(W, th_start, 0.0, None, k, n_fix, n_star)
    th_p, _, _ = fast_settle(W, th_f, +ev.BETA, psi, k, n_fix, n_star)
    th_m, _, _ = fast_settle(W, th_f, -ev.BETA, psi, k, n_fix, n_star)
    return (ev.dHdW_pairs(th_p) - ev.dHdW_pairs(th_m)) / (2.0 * ev.BETA), th_f


# ============================================================================
# Certified-bias ingredients (EP_BOUNDS §1.3 constant C = ||J|| * ||s||)
# ============================================================================
def jacobian_readout(theta):
    """J = d f / d theta_free of the EP readout f_pair = -cos(theta_i - theta_j)
    over trainable PAIRS.  d f_pair / d theta_i = sin(theta_i - theta_j)."""
    P, N = ev.P_DIM, ev.N
    J = np.zeros((P, N))
    s = np.sin(theta[ev.PI_] - theta[ev.PJ_])
    J[np.arange(P), ev.PI_] = s
    J[np.arange(P), ev.PJ_] = -s
    return J[:, ev.FREE_IDX]


def sensitivity(W, theta, psi):
    """s = H_FF^{-1} grad_F C(theta*) — the implicit-adjoint sensitivity vector
    (ev.true_grad_implicit's inner solve).  EP_inf = -J s => ||EP_inf|| <=
    ||J|| ||s|| => C_rel = ||J|| ||s|| / ||EP_inf|| >= 1 (proven headroom)."""
    H = ev.hessian_free(W, theta, 0.0, None)
    gc = np.zeros(ev.N)
    gc[ev.OUT_IDX] = np.sin(theta[ev.OUT_IDX] - psi)
    return np.linalg.solve(H, gc[ev.FREE_IDX])


# ============================================================================
# Softest certified window (mirrors ev.certify's position sweep)
# ============================================================================
def softest_window(W, toks, seed):
    """Return the certification window whose free-block Hessian has the smallest
    min-eigenvalue (the critical operating point) — the same M_CERT positions
    ev.certify uses.  This is where N* is largest and the method matters most."""
    L, M = len(toks), ev.M_CERT
    positions = [int(round((m + 0.5) * (L - 2) / M)) for m in range(M)]
    rng = np.random.default_rng(seed + 77)
    best = None
    for t in positions:
        tok = int(toks[t])
        th0 = ev.init_state(rng)
        th0[ev.IN_IDX] = ev.PHI_IN[tok]
        th_star, _, ok = ev.settle_tol(W, th0, 0.0, None)
        if not ok:
            continue
        w = np.linalg.eigvalsh(ev.hessian_free(W, th_star, 0.0, None))
        if best is None or w[0] < best["eigs"][0]:
            best = {"t": t, "tok": tok, "tok_next": int(toks[t + 1]),
                    "theta_star": th_star, "eigs": w}
    return best


# ============================================================================
# BENCHMARK — spectrum, gate (i), gate (ii), gate (iii), token
# ============================================================================
def bench_spectrum_and_gate_i(seeds, toks):
    """Report the spectrum (lambda_1, lambda_2, lambda_3, k) and run gate (i)
    per seed: certified bias (settled-start) <= proven bound, and cos(fast,brute)."""
    rows = []
    for seed in seeds:
        W = ev.make_weights(np.random.default_rng(seed))
        win = softest_window(W, toks, seed)
        th_star, psi = win["theta_star"], ev.PSI_OUT[win["tok_next"]]
        w = win["eigs"]
        k = select_k(w)
        lam1, lam_eff = float(w[0]), float(w[k])
        tau = ev.step_of(W, ev.BETA)
        n_fix = compute_nfix(tau, lam_eff)
        n_star = compute_nfix(tau, lam1)     # what brute would need (matches ev.certify N*)

        # ground truth EP_inf (settle_tol, tol 1e-12)
        th_p, _, _ = ev.settle_tol(W, th_star, +ev.BETA, psi)
        th_m, _, _ = ev.settle_tol(W, th_star, -ev.BETA, psi)
        ep_inf = (ev.dHdW_pairs(th_p) - ev.dHdW_pairs(th_m)) / (2.0 * ev.BETA)
        ep_inf_norm = float(np.linalg.norm(ep_inf))

        # ---- certified bias: FIXED-DEPTH deflated estimate (n_star=n_fix), settled
        #      start (e0=0), matching ev.certify + the EP_BOUNDS e0=0 corollary ----
        ep_fast_settled, _ = fast_ep_estimator(W, th_star, psi, k, n_fix, n_fix)
        bias = ev.rel_err(ep_fast_settled, ep_inf)
        # PROVEN bound constant C = ||J|| ||s||  (EP_BOUNDS_2026-07-03.md:120, 141-146)
        Jn = float(np.linalg.norm(jacobian_readout(th_star), 2))
        sn = float(np.linalg.norm(sensitivity(W, th_star, psi)))
        C_rel = (Jn * sn) / ep_inf_norm
        bound = C_rel * math.exp(-lam_eff * tau * n_fix)
        bias_ok = bool(bias <= bound)

        # ---- cos(fast, brute_N*) on a training-realistic WARM carry ----
        th_warm = th_star.copy()
        th_warm[ev.FREE_IDX] += WARM_PERT_RAD * np.random.default_rng(seed + 1).standard_normal(len(ev.FREE_IDX))
        ep_brute_ns, _ = brute_ep_estimator(W, th_warm, psi, n_star)
        ep_fast_warm, _ = fast_ep_estimator(W, th_warm, psi, k, n_fix, n_star)   # self-healing (training-realistic)
        cos_fb = ev.cos_sim(ep_fast_warm, ep_brute_ns)
        cos_ok = bool(cos_fb >= COS_MIN)
        rel_fast_vs_brute = ev.rel_err(ep_fast_warm, ep_brute_ns)

        rows.append({
            "seed": seed, "window_t": win["t"],
            "lambda_1": lam1, "lambda_2": float(w[1]), "lambda_3": float(w[2]),
            "lambda_max": float(w[-1]),
            "low_end_gaps": [float(w[i + 1] / w[i]) for i in range(K_MAX)],
            "k_selected": k, "lambda_eff_k+1": lam_eff, "tau": tau,
            "N_star_brute": n_star, "N_fix_fast": n_fix,
            "depth_ratio_Nstar_over_Nfix": n_star / n_fix,
            "spectral_gap_lam_eff_over_lam1": lam_eff / lam1,
            "certified_bias_settled": float(bias),
            "C_rel_J_s_over_EPinf": C_rel, "proven_bound": float(bound),
            "bias_le_bound": bias_ok, "bias_headroom_x": float(bound / bias) if bias > 0 else float("inf"),
            "cos_fast_brute_warm": float(cos_fb), "cos_ge_099": cos_ok,
            "rel_fast_vs_brute_warm": float(rel_fast_vs_brute),
            "cos_fast_inf_settled": float(ev.cos_sim(ep_fast_settled, ep_inf)),
            "gate_i_pass": bool(bias_ok and cos_ok),
        })
    return rows


def bench_speedup(seeds, toks):
    """Gate (iii): MEASURED settles/sec ratio at the critical point (warm carry,
    full 3-settle window) + the DERIVED (spectral) speedup."""
    import timeit
    rows = []
    for seed in seeds:
        W = ev.make_weights(np.random.default_rng(seed))
        win = softest_window(W, toks, seed)
        th_star, psi = win["theta_star"], ev.PSI_OUT[win["tok_next"]]
        w = win["eigs"]
        k = select_k(w)
        lam1, lam_eff = float(w[0]), float(w[k])
        tau = ev.step_of(W, ev.BETA)
        n_fix = compute_nfix(tau, lam_eff)
        n_star = compute_nfix(tau, lam1)
        th_warm = th_star.copy()
        th_warm[ev.FREE_IDX] += WARM_PERT_RAD * np.random.default_rng(seed + 1).standard_normal(len(ev.FREE_IDX))

        def brute():
            return brute_ep_estimator(W, th_warm, psi, n_star)

        def fast():
            return fast_ep_estimator(W, th_warm, psi, k, n_fix, n_star)   # self-healing

        brute()  # warm caches
        fast()
        tb = timeit.timeit(brute, number=TIMEIT_REPS) / TIMEIT_REPS
        tf = timeit.timeit(fast, number=TIMEIT_REPS) / TIMEIT_REPS
        rows.append({
            "seed": seed, "k": k, "N_star": n_star, "N_fix": n_fix,
            "brute_ms_per_window": tb * 1e3, "fast_ms_per_window": tf * 1e3,
            "measured_speedup": tb / tf,
            "derived_speedup_rate_ratio": lam_eff / lam1,
            "derived_speedup_depth_ratio": n_star / n_fix,
            "settles_per_sec_brute": 3.0 / tb, "settles_per_sec_fast": 3.0 / tf,
        })
    return rows


def bench_end_to_end(seeds, toks_tr, ho_streams, epochs, block):
    """Gate (ii): a short EP training run — fast_settle vs brute settle_n — on the
    critical vehicle; does the fast gradient signal train the SAME model?  Both
    arms: same seed, same data, same eta, matched update count; ONLY the settle
    differs.

    FROZEN metric = NOISE-AWARE training-equivalence.  Both trained models are
    scored under a COMMON GOLD eval (ev.evaluate at brute depth) on N_HO_STREAMS
    independent held-out streams.  Held-out acc at this near-chance shape has a
    large single-model stream spread; the frozen gate requires (a) the fast/brute
    MEAN acc to agree within the MEASURED noise floor (the larger single-model
    stream spread) — fast is statistically indistinguishable from brute — AND
    (b) the weight trajectories to match: ||W_fast-W_brute||/||W_brute|| <= W_REL_TOL.
    Single-stream |diff| and the fully-fast-pipeline acc are REPORTED, not gating."""
    rows = []
    for seed in seeds:
        W0 = ev.make_weights(np.random.default_rng(seed))
        win = softest_window(W0, toks_tr, seed)
        w = win["eigs"]
        k = select_k(w)
        tau = ev.step_of(W0, ev.BETA)
        n_fix = compute_nfix(tau, float(w[k]))
        n_star = CRITICAL_NSTAR_REF.get(seed, compute_nfix(tau, float(w[0])))

        trained = {}
        fast_windows = fast_fast_windows = fast_total_steps = 0
        for arm, use_fast in [("brute", False), ("fast", True)]:
            W = W0.copy()
            state = ev.init_state(np.random.default_rng(seed + 500))
            L = len(toks_tr)
            tr_loss0 = tr_lossL = None
            for ep in range(epochs):
                t = 0
                ep_losses = []
                while t < L - 1:
                    t1 = min(t + block, L - 1)
                    gacc = np.zeros(ev.P_DIM)
                    for tt in range(t, t1):
                        tok, tokn = int(toks_tr[tt]), int(toks_tr[tt + 1])
                        if use_fast:
                            g, state, loss, _, allfast, steps = fast_ep_window(
                                W, state, tok, tokn, k, n_fix, n_star)
                            fast_windows += 1
                            fast_fast_windows += int(allfast)
                            fast_total_steps += steps
                        else:
                            g, state, loss, _ = ev.ep_window(W, state, tok, tokn, n_star)
                        gacc += g
                        ep_losses.append(loss)
                    gb = gacc / (t1 - t)
                    gn = np.linalg.norm(gb)
                    if gn > 1e-300:
                        W = W + ev.upd_matrix(-ev.ETA * gb / gn)
                    t = t1
                if ep == 0:
                    tr_loss0 = float(np.mean(ep_losses))
                tr_lossL = float(np.mean(ep_losses))
            trained[arm] = {"W": W, "train_loss_first": tr_loss0, "train_loss_last": tr_lossL}
        brute_step_budget = 3 * n_star * fast_windows            # brute cost: 3 settles * n_star / window
        e2e_step_speedup = brute_step_budget / max(fast_total_steps, 1)

        # NOISE-AWARE gold eval on N_HO_STREAMS independent held-out streams (brute depth)
        accs_brute = [ev.evaluate(trained["brute"]["W"], h, n_star)[0] for h in ho_streams]
        accs_fast = [ev.evaluate(trained["fast"]["W"], h, n_star)[0] for h in ho_streams]
        mean_b, mean_f = float(np.mean(accs_brute)), float(np.mean(accs_fast))
        spread_b = float(max(accs_brute) - min(accs_brute))
        spread_f = float(max(accs_fast) - min(accs_fast))
        noise_floor = max(spread_b, spread_f)          # measured single-model stream spread
        mean_diff = abs(mean_f - mean_b)
        wb, wf = trained["brute"]["W"], trained["fast"]["W"]
        w_rel = float(np.linalg.norm(wf - wb) / np.linalg.norm(wb))
        acc_equiv = bool(mean_diff <= noise_floor)     # fast statistically indistinguishable from brute
        weights_match = bool(w_rel <= W_REL_TOL)
        # REPORTED (not frozen): fully-fast pipeline eval on the first stream + single-stream |diff|
        fast_pipe_acc, _ = fast_evaluate(trained["fast"]["W"], ho_streams[0], k, n_fix, n_star)
        rows.append({
            "seed": seed, "k": k, "N_star": n_star, "N_fix": n_fix,
            "brute": {"mean_gold_ho_acc": mean_b, "accs_per_stream": accs_brute,
                      "stream_spread": spread_b,
                      "train_loss_first": trained["brute"]["train_loss_first"],
                      "train_loss_last": trained["brute"]["train_loss_last"]},
            "fast": {"mean_gold_ho_acc": mean_f, "accs_per_stream": accs_fast,
                     "stream_spread": spread_f, "fast_pipeline_ho_acc": fast_pipe_acc,
                     "train_loss_first": trained["fast"]["train_loss_first"],
                     "train_loss_last": trained["fast"]["train_loss_last"]},
            "mean_acc_diff": mean_diff, "noise_floor_stream_spread": noise_floor,
            "single_stream_acc_diff_reported": abs(accs_fast[0] - accs_brute[0]),
            "train_loss_last_abs_diff": abs(trained["fast"]["train_loss_last"]
                                            - trained["brute"]["train_loss_last"]),
            "W_l2_rel_diff": w_rel, "W_rel_tol": W_REL_TOL,
            "acc_equiv_within_noise": acc_equiv, "weights_match": weights_match,
            "all_fast_window_frac": fast_fast_windows / max(fast_windows, 1),
            "e2e_step_speedup": e2e_step_speedup,
            "e2e_pass": bool(acc_equiv and weights_match)})
    return rows


def fast_evaluate(W, toks, k, n_fix, n_star, reset_each=False):
    """ev.evaluate's protocol with the fast (self-healing) free settle."""
    fixed = ev.init_state(np.random.default_rng(ev.EVAL_INIT_SEED))
    th = fixed.copy()
    correct, losses = 0, []
    for t in range(len(toks) - 1):
        if reset_each:
            th = fixed.copy()
        th[ev.IN_IDX] = ev.PHI_IN[toks[t]]
        th, _, _ = fast_settle(W, th, 0.0, None, k, n_fix, n_star)
        p = ev.decode(th)
        losses.append(ev.cost(th, ev.PSI_OUT[toks[t + 1]]))
        correct += int(p == toks[t + 1])
    return correct / (len(toks) - 1), float(np.mean(losses))


def pi_projection(speedup_rows):
    """PROJECTED (Pi 5) — EXPLICIT hardware model, FLAGGED as projection.

    The settle is dominated by dense N=116 matvecs (ev.grad_theta: two 116x116
    matmuls per step).  The fast/brute SPEEDUP RATIO is the ratio of step-counts
    (+ a fixed per-window eigensolve), which is HARDWARE-INDEPENDENT to first
    order: the same matvec on the same shapes, fewer of them.  So the MEASURED
    ratio (this x86/ARM host) TRANSFERS to the Pi 5.  The ABSOLUTE wall time
    does not — the Pi 5 (4x Cortex-A76 @2.4 GHz, NEON 128-bit) has lower
    single-core FLOP/s and memory bandwidth than this host.  We do NOT fabricate
    an absolute Pi settle time (no Pi measured this session); we state only what
    the model licenses."""
    med = float(np.median([r["measured_speedup"] for r in speedup_rows]))
    return {
        "tier": "PROJECTED (flagged)",
        "claim_that_transfers": "the fast/brute SPEEDUP RATIO (median ~%.2fx) is "
            "step-count-dominated and hardware-independent to first order => it "
            "carries to the Pi 5." % med,
        "claim_that_does_NOT_transfer": "absolute settle time (Pi 5 A76@2.4GHz "
            "NEON has lower FLOP/s + bandwidth than this host); NOT measured — no "
            "Pi absolute number is asserted.",
        "model": "settle cost ~ n_steps * (2 * N^2 mult-adds, N=116) + one "
                 "108x108 eigh/window (~108 matvec-equiv, ~2%% of brute). Ratio "
                 "preserved across ISAs; absolute needs a Pi micro-benchmark.",
        "honest_flag": "PROJECTED — do NOT quote Pi ms without a Pi run.",
    }


def decide_token(gate_i_rows, e2e_rows, speedup_rows):
    all_i = all(r["gate_i_pass"] for r in gate_i_rows)
    all_e2e = all(r["e2e_pass"] for r in e2e_rows)
    speedups = [r["measured_speedup"] for r in speedup_rows]
    med = float(np.median(speedups))
    every_gt_1 = all(s > 1.0 for s in speedups)
    speed_ok = bool(med >= FROZEN_MIN_SPEEDUP and every_gt_1)
    correctness_ok = bool(all_i and all_e2e)
    if correctness_ok and speed_ok:
        token = "FAST-CERTIFIED-CONFIRMED"
    elif speed_ok and not correctness_ok:
        token = "FAST-BUT-WRONG"
    elif not speed_ok:
        token = "NO-SPEEDUP"
    else:
        token = "FAST-BUT-WRONG"
    return {"TOKEN": token, "gate_i_all_pass": all_i, "gate_ii_all_pass": all_e2e,
            "median_measured_speedup": med, "every_seed_speedup_gt_1": every_gt_1,
            "speedup_ge_floor": speed_ok, "frozen_min_speedup": FROZEN_MIN_SPEEDUP,
            "per_seed_measured_speedup": {r["seed"]: r["measured_speedup"] for r in speedup_rows}}


# ============================================================================
# main
# ============================================================================
def run_benchmark(smoke):
    cc.patch_ev()
    t0 = time.time()
    seeds = BENCH_SEEDS[:1] if smoke else BENCH_SEEDS
    e2e_seeds = E2E_SEEDS[:1] if smoke else E2E_SEEDS
    e2e_epochs = 1 if smoke else E2E_EPOCHS
    e2e_len = 96 if smoke else E2E_LEN
    ho_stream_seeds = HO_STREAM_SEEDS[:2] if smoke else HO_STREAM_SEEDS

    print("=" * 84)
    print(f"FAST-CERTIFIED-SETTLE [{'smoke' if smoke else 'benchmark'}] — critical "
          f"{cc.L_INT}x{cc.L_INT} 2D-XY reservoir @ K_int={cc.K_INT} (QLRO edge); "
          f"N={cc.N_TOT}, P={cc.P_DIM}, beta={ev.BETA}")
    print(f"Fiedler deflation (k by largest-low-end-gap) + certified bounded depth "
          f"N_fix=ln(C0/eps)/(-ln(1-tau*lambda_(k+1))); C0={C0} eps={EPS}")
    print("=" * 84)

    toks_tr = ev.sample_stream(1024, np.random.default_rng(ev.TRAIN_STREAM_SEED))

    results = {"mode": "smoke" if smoke else "benchmark",
               "substrate": {"L_int": cc.L_INT, "N_tot": cc.N_TOT, "K_int": cc.K_INT,
                             "P_trainable": cc.P_DIM, "free_block_dim": cc.N_TOT - cc.N_IN},
               "frozen": {"K_MAX": K_MAX, "EXTRAP_GAP": EXTRAP_GAP, "G_TOL": G_TOL,
                          "C0": C0, "EPS": EPS,
                          "COS_MIN": COS_MIN, "FROZEN_MIN_SPEEDUP": FROZEN_MIN_SPEEDUP,
                          "N_HO_STREAMS": N_HO_STREAMS, "W_REL_TOL": W_REL_TOL,
                          "E2E_EPOCHS": E2E_EPOCHS, "E2E_LEN": E2E_LEN,
                          "gate_ii": "noise-aware: |mean_acc_fast-mean_acc_brute| <= "
                                     "single-model stream-spread noise floor AND W_rel <= W_REL_TOL",
                          "C_ref": "EP_BOUNDS_2026-07-03.md:120 (C_sym=||J||(||s||+...)); "
                                   "e0=0 spectral-filter corollary :141-146 => C=||J||*||s||"}}

    # ---- PART A: spectrum + gate (i) ----
    print("-" * 84)
    print("[A] SPECTRUM at the critical operating point + GATE (i) [cos & certified bias]")
    gi = bench_spectrum_and_gate_i(seeds, toks_tr)
    for r in gi:
        print(f"  seed {r['seed']}: lam1={r['lambda_1']:.4f} lam2={r['lambda_2']:.4f} "
              f"lam3={r['lambda_3']:.4f} | k={r['k_selected']} lam_(k+1)={r['lambda_eff_k+1']:.4f} "
              f"gap={r['spectral_gap_lam_eff_over_lam1']:.2f}x")
        print(f"           N*={r['N_star_brute']} -> N_fix={r['N_fix_fast']} (depth ratio "
              f"{r['depth_ratio_Nstar_over_Nfix']:.2f}x)")
        print(f"           cos(fast,brute_N*)={r['cos_fast_brute_warm']:.6f} (>=0.99? {r['cos_ge_099']}) | "
              f"bias={r['certified_bias_settled']:.2e} <= bound={r['proven_bound']:.2e} "
              f"(C_rel={r['C_rel_J_s_over_EPinf']:.2f}, {r['bias_headroom_x']:.0f}x headroom)? {r['bias_le_bound']} "
              f"=> gate(i) {'PASS' if r['gate_i_pass'] else 'FAIL'}")
    results["spectrum_and_gate_i"] = gi

    # ---- PART B: gate (iii) speedup ----
    print("-" * 84)
    print("[B] GATE (iii) MEASURED speedup (settles/sec fast / brute) + DERIVED (spectral)")
    su = bench_speedup(seeds, toks_tr)
    for r in su:
        print(f"  seed {r['seed']}: brute {r['brute_ms_per_window']:.1f} ms/win vs fast "
              f"{r['fast_ms_per_window']:.1f} ms/win -> MEASURED {r['measured_speedup']:.2f}x "
              f"(DERIVED rate-ratio {r['derived_speedup_rate_ratio']:.2f}x)")
    results["speedup_gate_iii"] = su
    results["pi_projection"] = pi_projection(su)

    # ---- PART C: gate (ii) end-to-end (noise-aware equivalence) ----
    print("-" * 84)
    print(f"[C] GATE (ii) end-to-end EP training (fast vs brute), {len(e2e_seeds)} seeds, "
          f"{e2e_epochs} epochs, {e2e_len} tokens, {len(ho_stream_seeds)} held-out streams")
    ho_streams = [ev.sample_stream(e2e_len, np.random.default_rng(s)) for s in ho_stream_seeds]
    toks_tr_e = ev.sample_stream(e2e_len, np.random.default_rng(ev.TRAIN_STREAM_SEED))
    e2e = bench_end_to_end(e2e_seeds, toks_tr_e, ho_streams, e2e_epochs, BLOCK)
    for r in e2e:
        print(f"  seed {r['seed']}: mean gold acc brute {r['brute']['mean_gold_ho_acc']:.4f} vs "
              f"fast {r['fast']['mean_gold_ho_acc']:.4f} | mean|diff|={r['mean_acc_diff']:.4f} "
              f"<= noise floor {r['noise_floor_stream_spread']:.4f}? {r['acc_equiv_within_noise']}")
        print(f"           W_l2_rel_diff={r['W_l2_rel_diff']:.2e} <= {r['W_rel_tol']}? {r['weights_match']} | "
              f"train_loss |diff|={r['train_loss_last_abs_diff']:.3f} => "
              f"gate(ii) {'PASS' if r['e2e_pass'] else 'FAIL'}")
        print(f"           (single-stream |diff|={r['single_stream_acc_diff_reported']:.4f}; "
              f"all-fast-window frac={r['all_fast_window_frac']:.2f}; "
              f"end-to-end STEP speedup={r['e2e_step_speedup']:.2f}x)")
    results["end_to_end_gate_ii"] = e2e

    # ---- decision ----
    print("=" * 84)
    if smoke:
        print("SMOKE = harness-proof only. NOT the frozen verdict (1 seed / 1 epoch). "
              "The benchmark run (--mode benchmark) produces the frozen token.")
        results["note"] = "smoke: harness proof only, token NOT frozen"
    else:
        decision = decide_token(gi, e2e, su)
        results["decision"] = decision
        print(f"FROZEN TOKEN (prereg §8): {decision['TOKEN']}")
        print(f"  gate(i) all pass = {decision['gate_i_all_pass']}; "
              f"gate(ii) all pass = {decision['gate_ii_all_pass']}; "
              f"median speedup = {decision['median_measured_speedup']:.2f}x "
              f"(floor {FROZEN_MIN_SPEEDUP}x, every seed>1 = {decision['every_seed_speedup_gt_1']})")

    results["runtime_seconds"] = round(time.time() - t0, 1)
    out_name = "fast_settle_smoke.json" if smoke else "fast_settle_results.json"
    with open(os.path.join(_HERE, out_name), "w") as f:
        json.dump(results, f, indent=2, default=float)
    print(f"\nresults written to {os.path.join(_HERE, out_name)} ({results['runtime_seconds']} s)")
    return results


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", required=True, choices=["smoke", "benchmark"])
    args = ap.parse_args()
    run_benchmark(smoke=(args.mode == "smoke"))


if __name__ == "__main__":
    main()

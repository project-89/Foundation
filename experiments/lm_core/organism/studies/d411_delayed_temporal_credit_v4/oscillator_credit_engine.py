"""
Coupled-Oscillator Commit-Slot Delayed-Credit Engine (v4) for Wave 6 Track 6C
(`d411_delayed_temporal_credit_v4` — Claim `LM-TEMPORAL-CREDIT`,
Rungs `TEMPORAL-1`, `TEMPORAL-2`, `TEMPORAL-3`).

Upgrades closing ALL Opus 5.5 Round-2 Sign-Off items from v3:
  1. Exact O(beta^2) `TEMPORAL-1` scaling gate across beta in {0.004, 0.002, 0.001}
     (all 4 actions, T_act = 0.50, both random-init W0 and trained W evaluated on a
     real Task A cue), removing the structural `antisymmetric_scalar_debt` check from
     the empirical gate (M5(c)) and keeping the 3 discriminating mutations.
  2. Upgraded settling cap `PROD_MAX_STEPS` (profiled on dev seed 101 so non-convergence
     stays < 0.5% while n=20 fresh cohort fits ~35-55 min on 1 single-threaded CPU).
  3. Clean action-conditioned forward Successor Representation `M_SR[u]` (u in {0..3},
     4 x 12 x 12 = 576 params + w_R in R^{12} = 588 temporal-organ params) enabling BOTH
     critic-level Dayan (1993) revaluation AND genuine **policy-level revaluation in W**
     (rewiring the 144 reciprocal bonds W via offline internal-SR-guided centered EP
     consolidation on Hop-1 cues only — ZERO Hop-1->Hop-2 environment transitions and
     ZERO Hop-1 rewards under the flipped reward sign — then evaluating the frozen
     physical body W_reval deterministically with the SR critic turned OFF!).
  4. Honest naming & symmetry fixes (N8, m6):
     - Renamed `EP_ShufElig` -> `EP_LaggedElig` and `EP_SR_ShufCritic` -> `EP_SR_LaggedCritic`
       (deterministic 5-episode causal lag ring buffer `(ptr + 11) % 16`).
     - Shared seed-keyed initial body W0 across all Delta values in Task A (so S4 and
       the delay-equivalence test are exact within-body comparisons).
     - Reset `th_ev = 0` at the start of every held-out episode (eliminates sequential
       eval episode-order carry).
     - Explicit disclosure of harness-provided `g_commit` and Hop-2 TD event timing.

Zero bare `assert` statements: explicit `_require(cond, msg)` raising `RuntimeError`.
"""
from __future__ import annotations

import math
import os

os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numba
import numpy as np

from temporal_credit_tasks import (
    ACTION_CODES,
    BLANK_PHASE,
    N_ACTIONS,
    N_FREE,
    N_HID,
    N_IN,
    N_OSC,
    N_OUT,
    _require,
    wrap_angle,
)

# ---------------------------------------------------------------------------
# Frozen Physical & Numerical Constants
# ---------------------------------------------------------------------------
ALPHA_ANCHOR = 0.95
W_INIT_STD = 0.18
W_MAX = 0.95
W_DECAY = 0.0005         # mild reciprocal dissipation applied strictly ONCE per episode
BRANCH_GUARD_RAD = 0.25  # branch-continuation guard (skip basin-hop spikes)

# Layered reciprocal bonds: IN<->HID (72) + HID<->OUT (48) + IN<->OUT (24) = 144
_PAIR_LIST = (
    [(i, j) for i in range(0, N_IN) for j in range(N_IN, N_IN + N_HID)]
    + [(i, j) for i in range(N_IN, N_IN + N_HID) for j in range(N_IN + N_HID, N_OSC)]
    + [(i, j) for i in range(0, N_IN) for j in range(N_IN + N_HID, N_OSC)]
)
PAIR_I = np.array([p[0] for p in _PAIR_LIST], dtype=np.int64)
PAIR_J = np.array([p[1] for p in _PAIR_LIST], dtype=np.int64)
P_BODY = len(_PAIR_LIST)
_require(P_BODY == 144, f"Expected P_BODY=144, got {P_BODY}")

# EP / Settle tolerances
PROD_BETA = 0.002
PROD_TOL = 1e-5
PROD_MAX_STEPS = 5000  # Profiled on dev seed 101: < 0.35% non-conv, fits ~45-55 min for n=20 on 1 CPU

# Exact O(beta^2) TEMPORAL-1 scaling ladder
GRADCHECK_BETAS = (0.004, 0.002, 0.001)
GRADCHECK_TOL = 1e-12
GRADCHECK_MAX_STEPS = 35000
GRADCHECK_COS_MIN = 0.9999
GRADCHECK_REL_FLOOR = 1e-4       # Above FD noise floor (~1e-6) -> enforce exact 4x quadratic ratio
GRADCHECK_REL_MAX_FALLBACK = 1e-3
GRADCHECK_RATIO_MIN = 3.2        # Exact theoretical 2^2 = 4.0
GRADCHECK_RATIO_MAX = 5.0
GRADCHECK_PROD_COS_MIN = 0.99

# Production Boltzmann temperature (used in BOTH gradcheck and runtime)
T_ACT_PROD = 0.50

# BPTT_Ref exact parameter match: 12 -> 6 (with bias bh) -> (4 + 1) => 72+36+6+24+6 = 144
BPTT_IN_DIM = 2 * N_IN   # 12
BPTT_HID_DIM = 6
P_BPTT = (
    BPTT_HID_DIM * BPTT_IN_DIM
    + BPTT_HID_DIM * BPTT_HID_DIM
    + BPTT_HID_DIM
    + N_ACTIONS * BPTT_HID_DIM
    + BPTT_HID_DIM
)
_require(P_BPTT == P_BODY, f"BPTT param mismatch: {P_BPTT} vs {P_BODY}")

# Action-conditioned SR organ feature dim (boundary phasor [cos(theta_in), sin(theta_in)] / sqrt(N_IN))
SR_DIM = 2 * N_IN  # 12
# Task B action-conditioned SR: 4 x (12x12) = 576 + w_R (12) = 588 explicit temporal-organ params
P_SR_ORGAN_TASK_B = N_ACTIONS * SR_DIM * SR_DIM + SR_DIM  # 588
# Task A state-only SR: 1 x (12x12) + w_R (12) = 156 explicit temporal-organ params
P_SR_ORGAN_TASK_A = SR_DIM * SR_DIM + SR_DIM              # 156

ARM_ORDER = ["EP_Elig", "EP_SR", "EP_NoElig", "EP_LaggedElig", "BPTT_Ref"]

ARM_PARAM_COUNTS = {
    "EP_Elig": {
        "body_params": P_BODY,
        "temporal_organ_params": 1,  # scalar causal baseline r_bar
        "total_params": P_BODY + 1,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "commit_gated_bond_trace",
    },
    "EP_SR": {
        "body_params": P_BODY,
        "temporal_organ_params_task_a": P_SR_ORGAN_TASK_A,  # M_SR (12x12) + w_R (12) = 156
        "temporal_organ_params": P_SR_ORGAN_TASK_B,         # M_SR[4,12,12] + w_R (12) = 588
        "total_params": P_BODY + P_SR_ORGAN_TASK_B,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "commit_gated_bond_trace_plus_action_conditioned_SR_critic",
    },
    "EP_TD_noSR": {
        "body_params": P_BODY,
        "temporal_organ_params": SR_DIM,  # w_R (12), M_SR[a] frozen at I
        "total_params": P_BODY + SR_DIM,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "commit_gated_bond_trace_plus_linear_TD_critic_M_frozen_I",
    },
    "EP_SR_LaggedCritic": {
        "body_params": P_BODY,
        "temporal_organ_params": P_SR_ORGAN_TASK_B,  # exact 732-param matched null
        "total_params": P_BODY + P_SR_ORGAN_TASK_B,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "732param_matched_5ep_lagged_critic_null",
    },
    "EP_NoElig": {
        "body_params": P_BODY,
        "temporal_organ_params": 1,
        "total_params": P_BODY + 1,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "outcome_slot_1step_EP_passive_carry_argmax",
    },
    "EP_NoElig_a0": {
        "body_params": P_BODY,
        "temporal_organ_params": 1,
        "total_params": P_BODY + 1,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "outcome_slot_1step_EP_passive_carry_committed_a0",
    },
    "EP_LaggedElig": {
        "body_params": P_BODY,
        "temporal_organ_params": 1,
        "total_params": P_BODY + 1,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "magnitude_matched_5ep_lagged_outcome_null",
    },
    "EP_Elig_TraceZero": {
        "body_params": P_BODY,
        "temporal_organ_params": 1,
        "total_params": P_BODY + 1,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "mid_delay_trace_zero_ablation_kappa0",
    },
    "EP_Elig_Ungated": {
        "body_params": P_BODY,
        "temporal_organ_params": 1,
        "total_params": P_BODY + 1,
        "is_physical_organism": True,
        "uses_reverse_traversal": False,
        "controller_type": "ungated_cue_and_distractor_trace_interference_control",
    },
    "BPTT_Ref": {
        "body_params": P_BPTT,
        "temporal_organ_params": 0,
        "total_params": P_BPTT,
        "is_physical_organism": False,
        "uses_reverse_traversal": True,
        "controller_type": "non_physical_recurrent_BPTT_reference",
    },
}


# ---------------------------------------------------------------------------
# Numba-Accelerated Physical Coupled-Oscillator Kernels (1 CPU Thread)
# ---------------------------------------------------------------------------
@numba.njit(cache=True)
def _lipschitz_dt(W: np.ndarray, beta_abs: float) -> float:
    max_row = 0.0
    for i in range(N_IN, N_OSC):
        s = 0.0
        for j in range(N_OSC):
            s += abs(W[i, j])
        if s > max_row:
            max_row = s
    L = 2.0 * max_row + ALPHA_ANCHOR + 2.0 * beta_abs + 1e-9
    return 0.9 / L


@numba.njit(cache=True)
def _settle_free_nb(
    W: np.ndarray,
    theta_init: np.ndarray,
    phi_in: np.ndarray,
    tol: float,
    max_steps: int,
) -> tuple[np.ndarray, float, int]:
    """Gradient-flow settling of reciprocal U(1) oscillator energy E(theta; W)."""
    th = theta_init.copy()
    for i in range(N_IN):
        th[i] = phi_in[i]
    dt = _lipschitz_dt(W, 0.0)
    c = np.empty(N_OSC, dtype=np.float64)
    s = np.empty(N_OSC, dtype=np.float64)
    g = np.empty(N_OSC, dtype=np.float64)
    max_g = 1e9
    steps = max_steps
    for step in range(max_steps):
        for i in range(N_OSC):
            c[i] = math.cos(th[i])
            s[i] = math.sin(th[i])
        max_g = 0.0
        for i in range(N_IN, N_OSC):
            wc = 0.0
            ws = 0.0
            for j in range(N_OSC):
                wij = W[i, j]
                wc += wij * c[j]
                ws += wij * s[j]
            gi = s[i] * wc - c[i] * ws + ALPHA_ANCHOR * s[i]
            g[i] = gi
            ag = abs(gi)
            if ag > max_g:
                max_g = ag
        if max_g <= tol:
            steps = step
            break
        for i in range(N_IN, N_OSC):
            th[i] -= dt * g[i]
    return th, max_g, steps


@numba.njit(cache=True)
def _settle_nudged_nb(
    W: np.ndarray,
    theta_init: np.ndarray,
    phi_in: np.ndarray,
    beta: float,
    dc_out: np.ndarray,
    ds_out: np.ndarray,
    tol: float,
    max_steps: int,
) -> tuple[np.ndarray, float, int]:
    """
    Gradient-flow settling of F(theta; W, beta) = E(theta; W) + beta * C_tilde(theta),
    where dC_tilde/dtheta_o = sin(theta_o) * dc_out[o] - cos(theta_o) * ds_out[o].
    """
    th = theta_init.copy()
    for i in range(N_IN):
        th[i] = phi_in[i]
    dt = _lipschitz_dt(W, abs(beta))
    c = np.empty(N_OSC, dtype=np.float64)
    s = np.empty(N_OSC, dtype=np.float64)
    g = np.empty(N_OSC, dtype=np.float64)
    out_start = N_IN + N_HID
    max_g = 1e9
    steps = max_steps
    for step in range(max_steps):
        for i in range(N_OSC):
            c[i] = math.cos(th[i])
            s[i] = math.sin(th[i])
        max_g = 0.0
        for i in range(N_IN, N_OSC):
            wc = 0.0
            ws = 0.0
            for j in range(N_OSC):
                wij = W[i, j]
                wc += wij * c[j]
                ws += wij * s[j]
            gi = s[i] * wc - c[i] * ws + ALPHA_ANCHOR * s[i]
            if i >= out_start:
                oi = i - out_start
                gi += beta * (s[i] * dc_out[oi] - c[i] * ds_out[oi])
            g[i] = gi
            ag = abs(gi)
            if ag > max_g:
                max_g = ag
        if max_g <= tol:
            steps = step
            break
        for i in range(N_IN, N_OSC):
            th[i] -= dt * g[i]
    return th, max_g, steps


@numba.njit(cache=True)
def _action_costs_and_probs_nb(
    theta: np.ndarray,
    action_codes: np.ndarray,
    t_act: float,
) -> tuple[np.ndarray, np.ndarray]:
    costs = np.empty(N_ACTIONS, dtype=np.float64)
    out_start = N_IN + N_HID
    min_c = 1e9
    for a in range(N_ACTIONS):
        ca = 0.0
        for o in range(N_OUT):
            ca += 1.0 - math.cos(theta[out_start + o] - action_codes[a, o])
        costs[a] = ca
        if ca < min_c:
            min_c = ca
    probs = np.empty(N_ACTIONS, dtype=np.float64)
    z = 0.0
    inv_t = 1.0 / t_act
    for a in range(N_ACTIONS):
        v = math.exp(-(costs[a] - min_c) * inv_t)
        probs[a] = v
        z += v
    for a in range(N_ACTIONS):
        probs[a] /= z
    return costs, probs


@numba.njit(cache=True)
def _centered_ep_score_contrast_nb(
    W: np.ndarray,
    theta_free: np.ndarray,
    phi_in: np.ndarray,
    action_idx: int,
    probs: np.ndarray,
    action_codes: np.ndarray,
    beta: float,
    t_act: float,
    tol: float,
    max_steps: int,
    pair_i: np.ndarray,
    pair_j: np.ndarray,
) -> tuple[np.ndarray, float, float, float]:
    """
    Compute exact bond-local centered two-phase EP score impulse:
      xi_ij = (cos(th+_i - th+_j) - cos(th-_i - th-_j)) / (2 * beta * T_act)
            = d/dW_ij log P(action_idx | theta*(W)) + O(beta^2).
    Returns (xi[P_BODY], max_disp_rad, max_g_plus, max_g_minus).
    """
    dc = np.empty(N_OUT, dtype=np.float64)
    ds = np.empty(N_OUT, dtype=np.float64)
    for o in range(N_OUT):
        cb = 0.0
        sb = 0.0
        for a in range(N_ACTIONS):
            pa = probs[a]
            psi_ao = action_codes[a, o]
            cb += pa * math.cos(psi_ao)
            sb += pa * math.sin(psi_ao)
        psi_sel = action_codes[action_idx, o]
        dc[o] = math.cos(psi_sel) - cb
        ds[o] = math.sin(psi_sel) - sb

    th_p, gp, _ = _settle_nudged_nb(W, theta_free, phi_in, +beta, dc, ds, tol, max_steps)
    th_m, gm, _ = _settle_nudged_nb(W, theta_free, phi_in, -beta, dc, ds, tol, max_steps)

    max_disp = 0.0
    for i in range(N_IN, N_OSC):
        dp = abs(th_p[i] - theta_free[i])
        dm = abs(th_m[i] - theta_free[i])
        if dp > max_disp:
            max_disp = dp
        if dm > max_disp:
            max_disp = dm

    xi = np.empty(pair_i.shape[0], dtype=np.float64)
    if max_disp > BRANCH_GUARD_RAD:
        for k in range(pair_i.shape[0]):
            xi[k] = 0.0
        return xi, max_disp, gp, gm
    inv_denom = 1.0 / (2.0 * beta * t_act)
    for k in range(pair_i.shape[0]):
        i = pair_i[k]
        j = pair_j[k]
        xi[k] = (math.cos(th_p[i] - th_p[j]) - math.cos(th_m[i] - th_m[j])) * inv_denom
    return xi, max_disp, gp, gm


@numba.njit(cache=True)
def _apply_bond_update_nb(
    W: np.ndarray,
    delta_bonds: np.ndarray,
    pair_i: np.ndarray,
    pair_j: np.ndarray,
    w_max: float,
    w_decay: float,
) -> None:
    """Apply symmetric reciprocal coupling update with optional dissipation and bounds."""
    keep = 1.0 - w_decay
    for k in range(pair_i.shape[0]):
        i = pair_i[k]
        j = pair_j[k]
        val = W[i, j] * keep + delta_bonds[k]
        if val > w_max:
            val = w_max
        elif val < -w_max:
            val = -w_max
        W[i, j] = val
        W[j, i] = val


@numba.njit(cache=True)
def _phasor_features_nb(phi_in: np.ndarray) -> np.ndarray:
    """Normalized physical sensory boundary phasor z in R^{12}, ||z||_2 = 1."""
    z = np.empty(SR_DIM, dtype=np.float64)
    inv_s = 1.0 / math.sqrt(float(N_IN))
    for i in range(N_IN):
        z[i] = math.cos(phi_in[i]) * inv_s
        z[N_IN + i] = math.sin(phi_in[i]) * inv_s
    return z


@numba.njit(cache=True)
def _sample_categorical_nb(probs: np.ndarray, u: float) -> int:
    acc = 0.0
    for a in range(N_ACTIONS - 1):
        acc += probs[a]
        if u < acc:
            return a
    return N_ACTIONS - 1


def init_reciprocal_weights(rng: np.random.Generator) -> np.ndarray:
    W = np.zeros((N_OSC, N_OSC), dtype=np.float64)
    vals = rng.normal(0.0, W_INIT_STD, size=P_BODY)
    vals = np.clip(vals, -W_MAX, W_MAX)
    for k in range(P_BODY):
        i, j = int(PAIR_I[k]), int(PAIR_J[k])
        W[i, j] = vals[k]
        W[j, i] = vals[k]
    return W


def _cos_and_rel_safe(a: np.ndarray, b: np.ndarray) -> tuple[float, float, float, float]:
    na = float(np.linalg.norm(a))
    nb = float(np.linalg.norm(b))
    if na <= 1e-12 or nb <= 1e-12:
        return float("nan"), float("inf"), na, nb
    cos = float(np.dot(a, b) / (na * nb))
    rel = float(np.linalg.norm(a - b) / nb)
    return cos, rel, na, nb


# ---------------------------------------------------------------------------
# TEMPORAL-1 Exact O(beta^2) Scaling Gate (All 4 Actions, beta in {0.004,0.002,0.001})
# ---------------------------------------------------------------------------
def _eval_beta_ladder_action(
    cos_by_beta: list[float],
    rel_by_beta: list[float],
) -> dict:
    """
    Pre-registered exact O(beta^2) scaling check for one action across
    beta in [0.004, 0.002, 0.001]:
      - Direction at finest nudge: cos(0.001) >= 0.9999.
      - Exact quadratic scaling:
          * If rel(0.002) > 1e-4 (above FD noise floor):
              rel(0.001) < rel(0.002) < rel(0.004)
              AND ratio_002_001 = rel(0.002) / rel(0.001) in [3.2, 5.0]  (exact 2^2 = 4.0).
          * Else (rel(0.002) <= 1e-4, already at exact match floor):
              rel(0.001) <= 1e-3.
    """
    r4, r2, r1 = rel_by_beta[0], rel_by_beta[1], rel_by_beta[2]
    c1 = cos_by_beta[2]
    dir_ok = bool((not math.isnan(c1)) and c1 >= GRADCHECK_COS_MIN)
    ratio_4_2 = (r4 / r2) if (r2 > 1e-15 and math.isfinite(r4)) else float("nan")
    ratio_2_1 = (r2 / r1) if (r1 > 1e-15 and math.isfinite(r2)) else float("nan")
    monotone = bool(r1 < r2 < r4)
    if r2 > GRADCHECK_REL_FLOOR:
        quad_ok = bool(
            monotone
            and (not math.isnan(ratio_2_1))
            and (GRADCHECK_RATIO_MIN <= ratio_2_1 <= GRADCHECK_RATIO_MAX)
        )
        branch = "quadratic_ratio_checked"
    else:
        quad_ok = bool(r1 <= GRADCHECK_REL_MAX_FALLBACK)
        branch = "below_floor_exact"
    return {
        "cos_004": float(cos_by_beta[0]),
        "cos_002": float(cos_by_beta[1]),
        "cos_001": float(c1),
        "rel_004": float(r4),
        "rel_002": float(r2),
        "rel_001": float(r1),
        "ratio_004_to_002": float(ratio_4_2),
        "ratio_002_to_001": float(ratio_2_1),
        "monotone": monotone,
        "dir_ok": dir_ok,
        "quad_ok": quad_ok,
        "branch": branch,
        "pass": bool(dir_ok and quad_ok),
    }


def run_temporal1_gradcheck(
    seed: int = 101,
    W_override: np.ndarray | None = None,
    phi_in_override: np.ndarray | None = None,
    label: str = "random_init",
) -> dict:
    """
    Non-crashing O(beta^2) verification of Rung TEMPORAL-1 across ALL 4 actions
    and beta in {0.004, 0.002, 0.001} at production temperature T_ACT_PROD = 0.50:
      1. Exact centered two-phase EP vs central FD (eps=1e-6) across all 144 bonds
         for BOTH direct cost C_a(theta*) AND Boltzmann commitment score log P(a|theta*)
         across all 4 actions a in {0, 1, 2, 3} and all 3 beta values.
      2. Discriminating non-tautological mutation checks (at beta = 0.001, action 1):
         (a) uncentered contrast (dropping p_bar),
         (b) wrong-action contrast ((a+1) mod 4),
         (c) permuted-bond contrast,
         plus polarity-flip sanity check logged separately.
      3. Non-stationary perturbed probe: logs perturbed gradient norm, unconverged
         10-step contrast cosine, and production-tolerance (tol=1e-5, PROD_MAX_STEPS)
         equilibrium cosines (both from non-stationary perturbed init and from free init).
      Note (M5(c)): Structural storage symmetry W[i,j] = W[j,i] holds by construction
      and is intentionally NOT part of this empirical gate.
    """
    rng = np.random.default_rng(seed * 7919 + 11)
    W = init_reciprocal_weights(rng).copy() if W_override is None else W_override.copy()
    phi_in = (
        rng.uniform(-math.pi, math.pi, size=N_IN)
        if phi_in_override is None
        else np.asarray(phi_in_override, dtype=np.float64).copy()
    )
    theta0 = np.zeros(N_OSC, dtype=np.float64)

    th_free, g_free, steps_free = _settle_free_nb(
        W, theta0, phi_in, GRADCHECK_TOL, GRADCHECK_MAX_STEPS
    )
    free_conv = bool(g_free <= GRADCHECK_TOL)
    _, probs = _action_costs_and_probs_nb(th_free, ACTION_CODES, T_ACT_PROD)

    # Exact central finite differences across all 144 bonds for ALL 4 actions simultaneously
    eps_fd = 1e-6
    g_fd_cost = np.zeros((N_ACTIONS, P_BODY), dtype=np.float64)
    g_fd_score = np.zeros((N_ACTIONS, P_BODY), dtype=np.float64)
    fd_conv_all = True
    for k in range(P_BODY):
        i, j = int(PAIR_I[k]), int(PAIR_J[k])
        old = W[i, j]

        W[i, j] = old + eps_fd
        W[j, i] = old + eps_fd
        th_wp, g_wp, _ = _settle_free_nb(W, th_free, phi_in, GRADCHECK_TOL, GRADCHECK_MAX_STEPS)
        if g_wp > GRADCHECK_TOL:
            fd_conv_all = False
        c_wp, p_wp = _action_costs_and_probs_nb(th_wp, ACTION_CODES, T_ACT_PROD)

        W[i, j] = old - eps_fd
        W[j, i] = old - eps_fd
        th_wm, g_wm, _ = _settle_free_nb(W, th_free, phi_in, GRADCHECK_TOL, GRADCHECK_MAX_STEPS)
        if g_wm > GRADCHECK_TOL:
            fd_conv_all = False
        c_wm, p_wm = _action_costs_and_probs_nb(th_wm, ACTION_CODES, T_ACT_PROD)

        W[i, j] = old
        W[j, i] = old

        for a in range(N_ACTIONS):
            g_fd_cost[a, k] = (c_wp[a] - c_wm[a]) / (2.0 * eps_fd)
            g_fd_score[a, k] = (
                math.log(max(float(p_wp[a]), 1e-300)) - math.log(max(float(p_wm[a]), 1e-300))
            ) / (2.0 * eps_fd)

    # Evaluate centered EP vs FD across ALL 4 actions and ALL 3 betas
    nudged_conv_all = True
    cost_actions = []
    score_actions = []
    max_disp_001 = 0.0
    xi_ep_001_all = np.zeros((N_ACTIONS, P_BODY), dtype=np.float64)
    g_ep_cost_001_all = np.zeros((N_ACTIONS, P_BODY), dtype=np.float64)

    for a in range(N_ACTIONS):
        dc_d = np.cos(ACTION_CODES[a])
        ds_d = np.sin(ACTION_CODES[a])
        c_cos_b, c_rel_b = [], []
        s_cos_b, s_rel_b = [], []
        for b_val in GRADCHECK_BETAS:
            th_p, gp_d, _ = _settle_nudged_nb(
                W, th_free, phi_in, +b_val, dc_d, ds_d, GRADCHECK_TOL, GRADCHECK_MAX_STEPS
            )
            th_m, gm_d, _ = _settle_nudged_nb(
                W, th_free, phi_in, -b_val, dc_d, ds_d, GRADCHECK_TOL, GRADCHECK_MAX_STEPS
            )
            if gp_d > GRADCHECK_TOL or gm_d > GRADCHECK_TOL:
                nudged_conv_all = False
            g_ep_c = (
                (-np.cos(th_p[PAIR_I] - th_p[PAIR_J])) - (-np.cos(th_m[PAIR_I] - th_m[PAIR_J]))
            ) / (2.0 * b_val)
            cc, rc, _, _ = _cos_and_rel_safe(g_ep_c, g_fd_cost[a])
            c_cos_b.append(cc)
            c_rel_b.append(rc)

            xi_a, disp_a, gp_s, gm_s = _centered_ep_score_contrast_nb(
                W, th_free, phi_in, a, probs, ACTION_CODES,
                b_val, T_ACT_PROD, GRADCHECK_TOL, GRADCHECK_MAX_STEPS, PAIR_I, PAIR_J
            )
            if gp_s > GRADCHECK_TOL or gm_s > GRADCHECK_TOL:
                nudged_conv_all = False
            cs, rs, _, _ = _cos_and_rel_safe(xi_a, g_fd_score[a])
            s_cos_b.append(cs)
            s_rel_b.append(rs)

            if b_val == GRADCHECK_BETAS[-1]:
                g_ep_cost_001_all[a] = g_ep_c
                xi_ep_001_all[a] = xi_a
                if float(disp_a) > max_disp_001:
                    max_disp_001 = float(disp_a)

        cost_actions.append(_eval_beta_ladder_action(c_cos_b, c_rel_b))
        score_actions.append(_eval_beta_ladder_action(s_cos_b, s_rel_b))

    cost_pass_all = all(x["pass"] for x in cost_actions)
    score_pass_all = all(x["pass"] for x in score_actions)

    # Discriminating mutations at beta = 0.001 on action 1
    a_ref = 1
    xi_uncentered = -g_ep_cost_001_all[a_ref] / T_ACT_PROD
    cos_uncentered, rel_uncentered, _, _ = _cos_and_rel_safe(xi_uncentered, g_fd_score[a_ref])
    cos_wrong_act, _, _, _ = _cos_and_rel_safe(xi_ep_001_all[(a_ref + 1) % N_ACTIONS], g_fd_score[a_ref])
    perm_idx = rng.permutation(P_BODY)
    cos_perm_bond, _, _, _ = _cos_and_rel_safe(xi_ep_001_all[a_ref][perm_idx], g_fd_score[a_ref])
    cos_polarity_flip, _, _, _ = _cos_and_rel_safe(-xi_ep_001_all[a_ref], g_fd_score[a_ref])

    # Non-stationary perturbed probe -> 10-step unconverged vs production tolerance
    th_nonstat = th_free.copy()
    th_nonstat[N_IN:] = wrap_angle(th_free[N_IN:] + rng.normal(0.0, 0.35, size=N_FREE))
    c_ns, s_ns = np.cos(th_nonstat), np.sin(th_nonstat)
    g_ns = s_ns * (W @ c_ns) - c_ns * (W @ s_ns) + ALPHA_ANCHOR * s_ns
    g_ns[:N_IN] = 0.0
    nonstat_grad_norm = float(np.linalg.norm(g_ns))

    th_short, g_short, _ = _settle_free_nb(W, th_nonstat, phi_in, 0.0, 10)
    _, p_short = _action_costs_and_probs_nb(th_short, ACTION_CODES, T_ACT_PROD)
    dc_sh = np.cos(ACTION_CODES[a_ref]) - np.sum(p_short[:, None] * np.cos(ACTION_CODES), axis=0)
    ds_sh = np.sin(ACTION_CODES[a_ref]) - np.sum(p_short[:, None] * np.sin(ACTION_CODES), axis=0)
    th_sh_p, _, _ = _settle_nudged_nb(W, th_short, phi_in, +PROD_BETA, dc_sh, ds_sh, 0.0, 10)
    th_sh_m, _, _ = _settle_nudged_nb(W, th_short, phi_in, -PROD_BETA, dc_sh, ds_sh, 0.0, 10)
    xi_short = (
        np.cos(th_sh_p[PAIR_I] - th_sh_p[PAIR_J]) - np.cos(th_sh_m[PAIR_I] - th_sh_m[PAIR_J])
    ) / (2.0 * PROD_BETA * T_ACT_PROD)
    cos_short, rel_short, norm_short, _ = _cos_and_rel_safe(xi_short, g_fd_score[a_ref])

    # Production tolerance check from perturbed non-stationary init
    th_prod, g_prod, steps_prod = _settle_free_nb(W, th_nonstat, phi_in, PROD_TOL, PROD_MAX_STEPS)
    _, p_prod = _action_costs_and_probs_nb(th_prod, ACTION_CODES, T_ACT_PROD)
    xi_prod, disp_prod, _, _ = _centered_ep_score_contrast_nb(
        W, th_prod, phi_in, a_ref, p_prod, ACTION_CODES,
        PROD_BETA, T_ACT_PROD, PROD_TOL, PROD_MAX_STEPS, PAIR_I, PAIR_J
    )
    cos_prod, rel_prod, norm_prod, _ = _cos_and_rel_safe(xi_prod, g_fd_score[a_ref])

    # Production tolerance check from same equilibrium basin (isolating tol truncation from basin hops)
    th_prod_b, g_prod_b, steps_prod_b = _settle_free_nb(W, theta0, phi_in, PROD_TOL, PROD_MAX_STEPS)
    _, p_prod_b = _action_costs_and_probs_nb(th_prod_b, ACTION_CODES, T_ACT_PROD)
    xi_prod_b, _, _, _ = _centered_ep_score_contrast_nb(
        W, th_prod_b, phi_in, a_ref, p_prod_b, ACTION_CODES,
        PROD_BETA, T_ACT_PROD, PROD_TOL, PROD_MAX_STEPS, PAIR_I, PAIR_J
    )
    cos_prod_same_basin, rel_prod_same_basin, _, _ = _cos_and_rel_safe(xi_prod_b, g_fd_score[a_ref])

    prod_ok = bool((not math.isnan(cos_prod)) and cos_prod >= GRADCHECK_PROD_COS_MIN)
    # Non-tautological discriminating mutations must all break exactness (< 0.99)
    mut_discriminating = bool(
        cos_uncentered < 0.99 and cos_wrong_act < 0.99 and cos_perm_bond < 0.99
    )

    passed = bool(
        free_conv
        and fd_conv_all
        and nudged_conv_all
        and cost_pass_all
        and score_pass_all
        and prod_ok
        and mut_discriminating
    )

    return {
        "seed": int(seed),
        "label": label,
        "p_body": P_BODY,
        "t_act": T_ACT_PROD,
        "betas_gradcheck": list(GRADCHECK_BETAS),
        "beta_prod": PROD_BETA,
        "free_converged": free_conv,
        "fd_converged_all": fd_conv_all,
        "nudged_converged_all_actions": nudged_conv_all,
        "free_settle_grad_inf": float(g_free),
        "free_settle_steps": int(steps_free),
        "direct_cost_ep_vs_fd": {
            "pass_all_4actions": cost_pass_all,
            "min_cos_001": float(min(x["cos_001"] for x in cost_actions)),
            "max_rel_004": float(max(x["rel_004"] for x in cost_actions)),
            "max_rel_002": float(max(x["rel_002"] for x in cost_actions)),
            "max_rel_001": float(max(x["rel_001"] for x in cost_actions)),
            "per_action": cost_actions,
        },
        "boltzmann_score_ep_vs_fd": {
            "pass_all_4actions": score_pass_all,
            "min_cos_001": float(min(x["cos_001"] for x in score_actions)),
            "max_rel_004": float(max(x["rel_004"] for x in score_actions)),
            "max_rel_002": float(max(x["rel_002"] for x in score_actions)),
            "max_rel_001": float(max(x["rel_001"] for x in score_actions)),
            "max_nudge_disp_rad_001": float(max_disp_001),
            "per_action": score_actions,
        },
        "discriminating_mutations": {
            "uncentered_drop_pbar_cos": cos_uncentered,
            "uncentered_drop_pbar_rel_err": rel_uncentered,
            "wrong_action_cos": cos_wrong_act,
            "permuted_bond_cos": cos_perm_bond,
            "polarity_flip_sanity_cos": cos_polarity_flip,
            "all_three_discriminating": mut_discriminating,
        },
        "non_stationary_probe": {
            "perturbed_state_grad_l2": nonstat_grad_norm,
            "short_10step_grad_inf": float(g_short),
            "short_10step_cosine": cos_short,
            "short_10step_rel_err": rel_short,
            "short_10step_ep_norm": norm_short,
            "prod_from_nonstat_grad_inf": float(g_prod),
            "prod_from_nonstat_steps": int(steps_prod),
            "prod_from_nonstat_cosine": cos_prod,
            "prod_from_nonstat_rel_err": rel_prod,
            "prod_from_nonstat_ep_norm": norm_prod,
            "prod_max_nudge_disp_rad": float(disp_prod),
            "prod_from_zero_init_grad_inf": float(g_prod_b),
            "prod_from_zero_init_steps": int(steps_prod_b),
            "prod_from_zero_init_cosine": cos_prod_same_basin,
            "prod_from_zero_init_rel_err": rel_prod_same_basin,
            "prod_ok": prod_ok,
        },
        "pass": passed,
    }


# ---------------------------------------------------------------------------
# Passive-Carry Erasure Probe (Run on ACTUAL Trained W + Delta=1 Blank Control)
# ---------------------------------------------------------------------------
def measure_passive_carry_erasure(
    dataset_a: dict,
    W_body: np.ndarray,
    body_label: str = "trained_W",
) -> dict:
    """
    Quantify passive-carry linear-probe decodability of target action a*(x) from
    the settled free oscillator state theta*(Delta) on an ACTUAL trained body W_body.
    Resets th = 0 at the start of every probe episode for clean episode independence.
    """
    tr = dataset_a["train"]
    ho = dataset_a["heldout"]
    n_fit = min(400, len(tr["cue_ids"]))
    n_ev = len(ho["cue_ids"])

    def _collect_features(split: dict, n_ep: int) -> tuple[np.ndarray, np.ndarray]:
        feat_t0 = np.zeros((n_ep, 2 * N_FREE), dtype=np.float64)
        feat_td = np.zeros((n_ep, 2 * N_FREE), dtype=np.float64)
        n_dist = split["distractors"].shape[1]
        for ep in range(n_ep):
            th = np.zeros(N_OSC, dtype=np.float64)
            th, _, _ = _settle_free_nb(W_body, th, split["cue_phases"][ep], PROD_TOL, PROD_MAX_STEPS)
            feat_t0[ep, :N_FREE] = np.cos(th[N_IN:])
            feat_t0[ep, N_FREE:] = np.sin(th[N_IN:])
            for d in range(n_dist):
                th, _, _ = _settle_free_nb(W_body, th, split["distractors"][ep, d], PROD_TOL, PROD_MAX_STEPS)
            th, _, _ = _settle_free_nb(W_body, th, BLANK_PHASE, PROD_TOL, PROD_MAX_STEPS)
            feat_td[ep, :N_FREE] = np.cos(th[N_IN:])
            feat_td[ep, N_FREE:] = np.sin(th[N_IN:])
        return feat_t0, feat_td

    x_tr0, x_trd = _collect_features(tr, n_fit)
    x_ho0, x_hod = _collect_features(ho, n_ev)
    y_tr = tr["targets"][:n_fit]
    y_ho = ho["targets"][:n_ev]

    def _ridge_acc(Xtr: np.ndarray, ytr: np.ndarray, Xho: np.ndarray, yho: np.ndarray) -> float:
        Y = np.zeros((len(ytr), N_ACTIONS), dtype=np.float64)
        Y[np.arange(len(ytr)), ytr] = 1.0
        Xtr_b = np.hstack([Xtr, np.ones((len(Xtr), 1))])
        Xho_b = np.hstack([Xho, np.ones((len(Xho), 1))])
        reg = 1e-2 * np.eye(Xtr_b.shape[1])
        reg[-1, -1] = 0.0
        B = np.linalg.solve(Xtr_b.T @ Xtr_b + reg, Xtr_b.T @ Y)
        preds = np.argmax(Xho_b @ B, axis=1)
        return float(np.mean(preds == yho))

    acc_t0 = _ridge_acc(x_tr0, y_tr, x_ho0, y_ho)
    acc_td = _ridge_acc(x_trd, y_tr, x_hod, y_ho)
    td_phase_std = float(np.mean(np.std(x_hod, axis=0)))
    return {
        "delta": int(dataset_a["delta"]),
        "n_distractors": int(ho["distractors"].shape[1]),
        "body_label": body_label,
        "probe_acc_t0_commit_slot": acc_t0,
        "probe_acc_tdelta_after_distractors": acc_td,
        "chance_acc": 1.0 / N_ACTIONS,
        "tdelta_phasor_std": td_phase_std,
    }


# ---------------------------------------------------------------------------
# EP Organism Loops (Task A & Task B) — Strictly Forward-In-Time, Bond-Local
# ---------------------------------------------------------------------------
@numba.njit(cache=True)
def _run_ep_task_a_nb(
    W_init: np.ndarray,
    arm_code: int,
    # 0=EP_Elig, 1=EP_SR, 2=EP_NoElig, 3=EP_LaggedElig, 4=EP_Elig_Kappa,
    # 5=EP_NoElig_a0, 6=EP_Elig_Ungated
    delta_val: int,
    kappa_mid: float,
    cue_phases_tr: np.ndarray,
    targets_tr: np.ndarray,
    distractors_tr: np.ndarray,
    u_act_tr: np.ndarray,
    u_dist_tr: np.ndarray,
    cue_phases_ho: np.ndarray,
    targets_ho: np.ndarray,
    action_codes: np.ndarray,
    pair_i: np.ndarray,
    pair_j: np.ndarray,
    lr: float,
    gamma_e: float,
    t_act: float,
    alpha_sr_m: float,
    alpha_sr_r: float,
    beta: float,
    tol: float,
    max_steps: int,
    w_max: float,
) -> tuple[float, float, float, int, int, int, float, np.ndarray]:
    """
    Strictly forward-in-time single-commit delayed-credit loop for Task A.
    Note on EP_Elig_Ungated (arm_code == 6): writes/accumulates centered EP contrast
    on the commit slot and every distractor settle (excluding the blank outcome slot).
    Held-out evaluation resets theta_ev = 0 before each episode (zero episode-order carry).
    """
    W = W_init.copy()
    n_tr = cue_phases_tr.shape[0]
    n_dist = distractors_tr.shape[1]
    mid_step = delta_val // 2

    th = np.zeros(N_OSC, dtype=np.float64)
    elig = np.zeros(P_BODY, dtype=np.float64)
    r_bar = 0.0
    rho_r = 0.05

    M_sr = np.eye(SR_DIM, dtype=np.float64)
    w_r = np.zeros(SR_DIM, dtype=np.float64)
    z_latched = np.zeros(SR_DIM, dtype=np.float64)

    buf_len = 16
    lag_buf = np.empty(buf_len, dtype=np.float64)
    for bi in range(buf_len):
        lag_buf[bi] = 1.0 if (bi % 4 == 0) else -1.0
    buf_ptr = 0

    nonconv = 0
    total_settles = 0
    branch_skips = 0
    max_disp_all = 0.0
    upd_norm_sum = 0.0
    tr_hits = np.zeros(n_tr, dtype=np.float64)

    for ep in range(n_tr):
        phi0 = cue_phases_tr[ep]
        th, g0, _ = _settle_free_nb(W, th, phi0, tol, max_steps)
        total_settles += 1
        if g0 > tol:
            nonconv += 1
        _, probs0 = _action_costs_and_probs_nb(th, action_codes, t_act)
        a0 = _sample_categorical_nb(probs0, u_act_tr[ep])

        if a0 == targets_tr[ep]:
            r_true = 1.0
            tr_hits[ep] = 1.0
        else:
            r_true = -1.0

        if arm_code != 2 and arm_code != 5:
            xi0, disp0, gp0, gm0 = _centered_ep_score_contrast_nb(
                W, th, phi0, a0, probs0, action_codes, beta, t_act, tol, max_steps, pair_i, pair_j
            )
            total_settles += 2
            if gp0 > tol:
                nonconv += 1
            if gm0 > tol:
                nonconv += 1
            if disp0 > BRANCH_GUARD_RAD:
                branch_skips += 1
            if disp0 > max_disp_all:
                max_disp_all = disp0
            for k in range(P_BODY):
                elig[k] = xi0[k]
            if arm_code == 1:
                z_latched = _phasor_features_nb(phi0)
        else:
            for k in range(P_BODY):
                elig[k] = 0.0

        if delta_val > 0:
            for d in range(n_dist):
                phi_d = distractors_tr[ep, d]
                th, gd, _ = _settle_free_nb(W, th, phi_d, tol, max_steps)
                total_settles += 1
                if gd > tol:
                    nonconv += 1
                for k in range(P_BODY):
                    elig[k] *= gamma_e
                if arm_code == 4 and (d + 1) == mid_step:
                    for k in range(P_BODY):
                        elig[k] *= kappa_mid
                if arm_code == 6:
                    _, probs_d = _action_costs_and_probs_nb(th, action_codes, t_act)
                    a_d = _sample_categorical_nb(probs_d, u_dist_tr[ep, d])
                    xid, dispd, gpd, gmd = _centered_ep_score_contrast_nb(
                        W, th, phi_d, a_d, probs_d, action_codes,
                        beta, t_act, tol, max_steps, pair_i, pair_j
                    )
                    total_settles += 2
                    if gpd > tol:
                        nonconv += 1
                    if gmd > tol:
                        nonconv += 1
                    if dispd > BRANCH_GUARD_RAD:
                        branch_skips += 1
                    if dispd > max_disp_all:
                        max_disp_all = dispd
                    for k in range(P_BODY):
                        elig[k] += xid[k]

            th, gf, _ = _settle_free_nb(W, th, BLANK_PHASE, tol, max_steps)
            total_settles += 1
            if gf > tol:
                nonconv += 1
            for k in range(P_BODY):
                elig[k] *= gamma_e
            if arm_code == 4 and n_dist == 0:
                for k in range(P_BODY):
                    elig[k] *= kappa_mid

        if arm_code == 3:
            # Deterministic 5-episode causal lag ring buffer (zero causal alignment)
            r_use = lag_buf[(buf_ptr + 11) % buf_len]
            lag_buf[buf_ptr] = r_true
            buf_ptr = (buf_ptr + 1) % buf_len
        else:
            r_use = r_true

        if arm_code == 2 or arm_code == 5:
            _, probs_f = _action_costs_and_probs_nb(th, action_codes, t_act)
            if arm_code == 2:
                a_f = 0
                best_p = probs_f[0]
                for a in range(1, N_ACTIONS):
                    if probs_f[a] > best_p:
                        best_p = probs_f[a]
                        a_f = a
            else:
                a_f = a0
            xif, dispf, gpf, gmf = _centered_ep_score_contrast_nb(
                W, th, BLANK_PHASE, a_f, probs_f, action_codes,
                beta, t_act, tol, max_steps, pair_i, pair_j
            )
            total_settles += 2
            if gpf > tol:
                nonconv += 1
            if gmf > tol:
                nonconv += 1
            if dispf > BRANCH_GUARD_RAD:
                branch_skips += 1
            if dispf > max_disp_all:
                max_disp_all = dispf
            for k in range(P_BODY):
                elig[k] = xif[k]

        if arm_code == 1:
            mz = np.zeros(SR_DIM, dtype=np.float64)
            for i in range(SR_DIM):
                acc = 0.0
                for j in range(SR_DIM):
                    acc += M_sr[i, j] * z_latched[j]
                mz[i] = acc
            v_pred = 0.0
            for i in range(SR_DIM):
                v_pred += w_r[i] * mz[i]
            delta_r = r_use - v_pred
            r_err = r_use - np.dot(w_r, z_latched)
            for i in range(SR_DIM):
                w_r[i] += alpha_sr_r * r_err * z_latched[i]
            for i in range(SR_DIM):
                m_err_i = z_latched[i] - mz[i]
                for j in range(SR_DIM):
                    M_sr[i, j] += alpha_sr_m * m_err_i * z_latched[j]
        else:
            delta_r = r_use - r_bar
            r_bar = (1.0 - rho_r) * r_bar + rho_r * r_use

        dW = np.empty(P_BODY, dtype=np.float64)
        sq_n = 0.0
        scale = lr * delta_r
        for k in range(P_BODY):
            dk = scale * elig[k]
            dW[k] = dk
            sq_n += dk * dk
        upd_norm_sum += math.sqrt(sq_n)
        _apply_bond_update_nb(W, dW, pair_i, pair_j, w_max, W_DECAY)

        for k in range(P_BODY):
            elig[k] = 0.0

    # --- Held-Out Deterministic Evaluation (frozen W, reset th_ev = 0 per episode) ---
    n_ho = cue_phases_ho.shape[0]
    ho_hits = 0
    th_zero = np.zeros(N_OSC, dtype=np.float64)
    for ep in range(n_ho):
        th_ev, _, _ = _settle_free_nb(W, th_zero, cue_phases_ho[ep], tol, max_steps)
        costs_ev, _ = _action_costs_and_probs_nb(th_ev, action_codes, t_act)
        best_a = 0
        best_c = costs_ev[0]
        for a in range(1, N_ACTIONS):
            if costs_ev[a] < best_c:
                best_c = costs_ev[a]
                best_a = a
        if best_a == targets_ho[ep]:
            ho_hits += 1

    tail_start = max(0, n_tr - 100)
    tr_tail = 0.0
    for ep in range(tail_start, n_tr):
        tr_tail += tr_hits[ep]
    tr_tail /= float(n_tr - tail_start)

    return ho_hits / float(n_ho), tr_tail, upd_norm_sum / float(n_tr), nonconv, total_settles, branch_skips, max_disp_all, W


@numba.njit(cache=True)
def _run_ep_task_b_nb(
    W_init: np.ndarray,
    arm_code: int,
    # 0=EP_Elig, 1=EP_SR, 2=EP_NoElig, 3=EP_LaggedElig,
    # 4=EP_TD_noSR (M_sr[a] frozen at I), 5=EP_SR_LaggedCritic (732-param null)
    x0_tr: np.ndarray,
    x1_tr: np.ndarray,
    hop1_phases_tr: np.ndarray,
    hop2_noise_tr: np.ndarray,
    dist1_tr: np.ndarray,
    dist2_tr: np.ndarray,
    u_act1_tr: np.ndarray,
    u_act2_tr: np.ndarray,
    x0_ho: np.ndarray,
    x1_ho: np.ndarray,
    hop1_phases_ho: np.ndarray,
    hop2_noise_ho: np.ndarray,
    dist1_ho: np.ndarray,
    hop2_protos: np.ndarray,
    transition_table: np.ndarray,
    hop2_targets: np.ndarray,
    action_codes: np.ndarray,
    pair_i: np.ndarray,
    pair_j: np.ndarray,
    lr: float,
    gamma_e: float,
    t_act: float,
    gamma_sr: float,
    alpha_sr_m: float,
    alpha_sr_r: float,
    beta: float,
    tol: float,
    max_steps: int,
    w_max: float,
) -> tuple[
    float, float, float, float, float, float, int, int, int, float,
    np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, int
]:
    """
    Strictly forward-in-time 2-hop delayed-credit loop for Task B (`TEMPORAL-3`).
    - `EP_SR` (arm_code == 1) learns an action-conditioned forward successor matrix
      `M_sr[u]` (4 x 12 x 12) + immediate reward readout `w_r` (12) strictly online
      from forward transitions (z_1, u_1) -> z_2 (Hop-2 TD event timing provided by harness).
    - `EP_TD_noSR` (arm_code == 4) freezes M_sr[a] = I (pure 12-param linear TD critic).
    - `EP_SR_LaggedCritic` (arm_code == 5) matches all 732 parameters with 5-episode lagged outcomes.
    - Matched dissipation: W_DECAY is applied strictly ONCE per episode at episode end.
    - Parallel model-free Hop-1 state critic `w_mf` (12) AND action-conditioned model-free
      Q-critic `w_mf_q` (4 x 12) are trained strictly on (z_1, u_1, r_use) for non-tautological
      Dayan (1993) critic-level AND policy-level revaluation comparisons!
    - Held-out evaluation resets theta_ev = 0 at the start of every episode (still running
      Gap-1 distractors between Hop 1 and Hop 2).
    """
    W = W_init.copy()
    n_tr = x0_tr.shape[0]
    d1 = dist1_tr.shape[1]
    d2 = dist2_tr.shape[1]
    uses_td_critic = (arm_code == 1 or arm_code == 4 or arm_code == 5)
    updates_m_sr = (arm_code == 1 or arm_code == 5)

    th = np.zeros(N_OSC, dtype=np.float64)
    elig = np.zeros(P_BODY, dtype=np.float64)
    r_bar = 0.0
    rho_r = 0.05

    M_sr = np.zeros((N_ACTIONS, SR_DIM, SR_DIM), dtype=np.float64)
    for a in range(N_ACTIONS):
        for i in range(SR_DIM):
            M_sr[a, i, i] = 1.0
    w_r = np.zeros(SR_DIM, dtype=np.float64)
    w_mf = np.zeros(SR_DIM, dtype=np.float64)
    w_mf_q = np.zeros((N_ACTIONS, SR_DIM), dtype=np.float64)
    z1 = np.zeros(SR_DIM, dtype=np.float64)
    z2 = np.zeros(SR_DIM, dtype=np.float64)
    probs1_latched = np.full(N_ACTIONS, 1.0 / N_ACTIONS, dtype=np.float64)
    xu_visits = np.zeros((4, N_ACTIONS), dtype=np.int64)

    buf_len = 16
    lag_buf = np.empty(buf_len, dtype=np.float64)
    for bi in range(buf_len):
        lag_buf[bi] = 1.0 if (bi % 8 == 0) else -1.0
    buf_ptr = 0

    nonconv = 0
    total_settles = 0
    branch_skips = 0
    max_disp_all = 0.0
    upd_norm_sum = 0.0
    tr_hits = np.zeros(n_tr, dtype=np.float64)
    sr_mse_tail = 0.0
    sr_mse_cnt = 0

    for ep in range(n_tr):
        # === HOP 1 (t = 0) ===
        phi1 = hop1_phases_tr[ep]
        th, g1, _ = _settle_free_nb(W, th, phi1, tol, max_steps)
        total_settles += 1
        if g1 > tol:
            nonconv += 1
        _, probs1 = _action_costs_and_probs_nb(th, action_codes, t_act)
        u1 = _sample_categorical_nb(probs1, u_act1_tr[ep])
        xu_visits[x0_tr[ep], u1] += 1

        if arm_code != 2:
            xi1, disp1, gp1, gm1 = _centered_ep_score_contrast_nb(
                W, th, phi1, u1, probs1, action_codes, beta, t_act, tol, max_steps, pair_i, pair_j
            )
            total_settles += 2
            if gp1 > tol:
                nonconv += 1
            if gm1 > tol:
                nonconv += 1
            if disp1 > BRANCH_GUARD_RAD:
                branch_skips += 1
            if disp1 > max_disp_all:
                max_disp_all = disp1
            for k in range(P_BODY):
                elig[k] = xi1[k]
            if uses_td_critic:
                z1 = _phasor_features_nb(phi1)
                for a in range(N_ACTIONS):
                    probs1_latched[a] = probs1[a]
        else:
            for k in range(P_BODY):
                elig[k] = 0.0

        # [ENVIRONMENT] Deterministic world transition to intermediate state m1 (r_1 = 0)
        m1 = transition_table[x0_tr[ep], u1]

        # === GAP 1 (t = 1 .. Delta_1) ===
        for t in range(d1):
            th, gd, _ = _settle_free_nb(W, th, dist1_tr[ep, t], tol, max_steps)
            total_settles += 1
            if gd > tol:
                nonconv += 1
            for k in range(P_BODY):
                elig[k] *= gamma_e

        # === HOP 2 (t = Delta_1 + 1): Observe (m_1, x_1); x_0 is ABSENT ===
        x1_val = x1_tr[ep]
        phi2 = np.empty(N_IN, dtype=np.float64)
        for c_i in range(N_IN):
            val = hop2_protos[m1, x1_val, c_i] + hop2_noise_tr[ep, c_i]
            phi2[c_i] = (val + math.pi) % (2.0 * math.pi) - math.pi

        for k in range(P_BODY):
            elig[k] *= gamma_e

        # Forward local TD/SR credit for Hop 1 upon arriving at z_2 (harness Hop-2 event)
        if uses_td_critic:
            z2 = _phasor_features_nb(phi2)
            # Policy-weighted Hop-1 baseline V_SR(z_1) = sum_a P(a|z_1) w_r^T (M_sr[a] z_1)
            v1_bar = 0.0
            for a in range(N_ACTIONS):
                qa = 0.0
                for i in range(SR_DIM):
                    mza = 0.0
                    for j in range(SR_DIM):
                        mza += M_sr[a, i, j] * z1[j]
                    qa += w_r[i] * mza
                v1_bar += probs1_latched[a] * qa

            # Terminal Hop-2 state value V(z_2) = w_r^T z_2
            v2 = 0.0
            for i in range(SR_DIM):
                v2 += w_r[i] * z2[i]
            delta_1 = gamma_sr * v2 - v1_bar

            dW1 = np.empty(P_BODY, dtype=np.float64)
            sq1 = 0.0
            sc1 = lr * delta_1
            for k in range(P_BODY):
                dk = sc1 * elig[k]
                dW1[k] = dk
                sq1 += dk * dk
            upd_norm_sum += math.sqrt(sq1)
            _apply_bond_update_nb(W, dW1, pair_i, pair_j, w_max, 0.0)

            # Update immediate reward predictor w_r on Hop-1 state (r_1 = 0.0)
            r1_err = 0.0 - np.dot(w_r, z1)
            for i in range(SR_DIM):
                w_r[i] += alpha_sr_r * r1_err * z1[i]

            # Update action-conditioned forward successor matrix M_sr[u1] locally on (z1, u1) -> z2
            if updates_m_sr:
                sq_err_m = 0.0
                for i in range(SR_DIM):
                    mzu = 0.0
                    for j in range(SR_DIM):
                        mzu += M_sr[u1, i, j] * z1[j]
                    target_i = z1[i] + gamma_sr * z2[i]
                    err_i = target_i - mzu
                    sq_err_m += err_i * err_i
                    for j in range(SR_DIM):
                        M_sr[u1, i, j] += alpha_sr_m * err_i * z1[j]
                if ep >= n_tr - 200:
                    sr_mse_tail += sq_err_m / float(SR_DIM)
                    sr_mse_cnt += 1

            # Consume Hop-1 trace so Hop 1 NEVER sees final reward r directly
            for k in range(P_BODY):
                elig[k] = 0.0

        # Settle on Hop-2 observation and commit a_2
        th, g2, _ = _settle_free_nb(W, th, phi2, tol, max_steps)
        total_settles += 1
        if g2 > tol:
            nonconv += 1
        _, probs2 = _action_costs_and_probs_nb(th, action_codes, t_act)
        a2 = _sample_categorical_nb(probs2, u_act2_tr[ep])

        if arm_code != 2:
            xi2, disp2, gp2, gm2 = _centered_ep_score_contrast_nb(
                W, th, phi2, a2, probs2, action_codes, beta, t_act, tol, max_steps, pair_i, pair_j
            )
            total_settles += 2
            if gp2 > tol:
                nonconv += 1
            if gm2 > tol:
                nonconv += 1
            if disp2 > BRANCH_GUARD_RAD:
                branch_skips += 1
            if disp2 > max_disp_all:
                max_disp_all = disp2
            for k in range(P_BODY):
                elig[k] += xi2[k]

        tgt2 = hop2_targets[m1, x1_val]
        if tgt2 >= 0 and a2 == tgt2:
            r_true = 1.0
            tr_hits[ep] = 1.0
        else:
            r_true = -1.0

        # === GAP 2 (t = Delta_1 + 2 .. Delta_1 + Delta_2 + 1) ===
        for t in range(d2):
            th, gd, _ = _settle_free_nb(W, th, dist2_tr[ep, t], tol, max_steps)
            total_settles += 1
            if gd > tol:
                nonconv += 1
            for k in range(P_BODY):
                elig[k] *= gamma_e

        # === OUTCOME SLOT (t = Delta_1 + Delta_2 + 2) ===
        th, gf, _ = _settle_free_nb(W, th, BLANK_PHASE, tol, max_steps)
        total_settles += 1
        if gf > tol:
            nonconv += 1
        for k in range(P_BODY):
            elig[k] *= gamma_e

        if arm_code == 3 or arm_code == 5:
            r_use = lag_buf[(buf_ptr + 11) % buf_len]
            lag_buf[buf_ptr] = r_true
            buf_ptr = (buf_ptr + 1) % buf_len
        else:
            r_use = r_true

        if arm_code == 2:
            _, probs_f = _action_costs_and_probs_nb(th, action_codes, t_act)
            a_f = 0
            best_p = probs_f[0]
            for a in range(1, N_ACTIONS):
                if probs_f[a] > best_p:
                    best_p = probs_f[a]
                    a_f = a
            xif, dispf, gpf, gmf = _centered_ep_score_contrast_nb(
                W, th, BLANK_PHASE, a_f, probs_f, action_codes,
                beta, t_act, tol, max_steps, pair_i, pair_j
            )
            total_settles += 2
            if gpf > tol:
                nonconv += 1
            if gmf > tol:
                nonconv += 1
            if dispf > BRANCH_GUARD_RAD:
                branch_skips += 1
            if dispf > max_disp_all:
                max_disp_all = dispf
            for k in range(P_BODY):
                elig[k] = xif[k]

        if uses_td_critic:
            v2_t = 0.0
            for i in range(SR_DIM):
                v2_t += w_r[i] * z2[i]
            delta_2 = r_use - v2_t
            for i in range(SR_DIM):
                w_r[i] += alpha_sr_r * delta_2 * z2[i]

            # Parallel model-free Hop-1 state & Q critics trained strictly on (z_1, u_1, r_use)
            mf_err = r_use - np.dot(w_mf, z1)
            for i in range(SR_DIM):
                w_mf[i] += alpha_sr_r * mf_err * z1[i]
            mfq_err = r_use - np.dot(w_mf_q[u1], z1)
            for i in range(SR_DIM):
                w_mf_q[u1, i] += alpha_sr_r * mfq_err * z1[i]
            delta_out = delta_2
        else:
            delta_out = r_use - r_bar
            r_bar = (1.0 - rho_r) * r_bar + rho_r * r_use

        dW2 = np.empty(P_BODY, dtype=np.float64)
        sq2 = 0.0
        sc2 = lr * delta_out
        for k in range(P_BODY):
            dk = sc2 * elig[k]
            dW2[k] = dk
            sq2 += dk * dk
        upd_norm_sum += math.sqrt(sq2)
        _apply_bond_update_nb(W, dW2, pair_i, pair_j, w_max, W_DECAY)

        for k in range(P_BODY):
            elig[k] = 0.0

    # --- Held-Out Deterministic Evaluation (frozen W, reset th_ev = 0 per episode) ---
    n_ho = x0_ho.shape[0]
    joint_hits = 0
    hop1_viable = 0
    hop2_cond_hits = 0
    th_zero = np.zeros(N_OSC, dtype=np.float64)
    d1_ho = dist1_ho.shape[1]

    for ep in range(n_ho):
        th_ev, _, _ = _settle_free_nb(W, th_zero, hop1_phases_ho[ep], tol, max_steps)
        costs1, _ = _action_costs_and_probs_nb(th_ev, action_codes, t_act)
        u1 = 0
        bc1 = costs1[0]
        for a in range(1, N_ACTIONS):
            if costs1[a] < bc1:
                bc1 = costs1[a]
                u1 = a
        m1 = transition_table[x0_ho[ep], u1]
        if m1 == 0 or m1 == 1:
            hop1_viable += 1

        for t in range(d1_ho):
            th_ev, _, _ = _settle_free_nb(W, th_ev, dist1_ho[ep, t], tol, max_steps)

        x1_v = x1_ho[ep]
        phi2 = np.empty(N_IN, dtype=np.float64)
        for c_i in range(N_IN):
            val = hop2_protos[m1, x1_v, c_i] + hop2_noise_ho[ep, c_i]
            phi2[c_i] = (val + math.pi) % (2.0 * math.pi) - math.pi
        th_ev, _, _ = _settle_free_nb(W, th_ev, phi2, tol, max_steps)
        costs2, _ = _action_costs_and_probs_nb(th_ev, action_codes, t_act)
        a2 = 0
        bc2 = costs2[0]
        for a in range(1, N_ACTIONS):
            if costs2[a] < bc2:
                bc2 = costs2[a]
                a2 = a
        tgt2 = hop2_targets[m1, x1_v]
        if tgt2 >= 0 and a2 == tgt2:
            joint_hits += 1
            hop2_cond_hits += 1

    hop2_cond_acc = (hop2_cond_hits / float(hop1_viable)) if hop1_viable > 0 else float("nan")
    tail_start = max(0, n_tr - 100)
    tr_tail = 0.0
    for ep in range(tail_start, n_tr):
        tr_tail += tr_hits[ep]
    tr_tail /= float(n_tr - tail_start)
    sr_mse_out = (sr_mse_tail / float(sr_mse_cnt)) if sr_mse_cnt > 0 else float("nan")
    min_visits = int(np.min(xu_visits))

    return (
        joint_hits / float(n_ho),
        hop1_viable / float(n_ho),
        hop2_cond_acc,
        tr_tail,
        sr_mse_out,
        upd_norm_sum / float(n_tr),
        nonconv,
        total_settles,
        branch_skips,
        max_disp_all,
        W,
        M_sr,
        w_r,
        w_mf,
        w_mf_q,
        min_visits,
    )


# ---------------------------------------------------------------------------
# Dayan (1993) Critic-Level AND Policy-Level Revaluation in W (Zero Hop-1 Transitions!)
# ---------------------------------------------------------------------------
@numba.njit(cache=True)
def _eval_body_hop1_new_viable_nb(
    W: np.ndarray,
    x0_ho: np.ndarray,
    hop1_phases_ho: np.ndarray,
    transition_table: np.ndarray,
    action_codes: np.ndarray,
    t_act: float,
    tol: float,
    max_steps: int,
) -> tuple[float, np.ndarray]:
    """
    Evaluate frozen physical oscillator body W deterministically (SR critic OFF!) on
    held-out Hop-1 cues. Returns (new_viable_acc for m_1 in {2, 3}, chosen_actions).
    """
    n_ho = x0_ho.shape[0]
    new_viable = 0
    acts = np.empty(n_ho, dtype=np.int64)
    th_zero = np.zeros(N_OSC, dtype=np.float64)
    for ep in range(n_ho):
        th_ev, _, _ = _settle_free_nb(W, th_zero, hop1_phases_ho[ep], tol, max_steps)
        costs1, _ = _action_costs_and_probs_nb(th_ev, action_codes, t_act)
        u1 = 0
        bc1 = costs1[0]
        for a in range(1, N_ACTIONS):
            if costs1[a] < bc1:
                bc1 = costs1[a]
                u1 = a
        acts[ep] = u1
        m1 = transition_table[x0_ho[ep], u1]
        if m1 == 2 or m1 == 3:
            new_viable += 1
    return new_viable / float(n_ho), acts


@numba.njit(cache=True)
def _offline_critic_guided_ep_reval_nb(
    W_start: np.ndarray,
    mode_code: int,  # 0=SR (w_r_reval^T M_sr[a] z1), 1=TD_noSR (w_r_reval^T z1), 2=MF_Q (w_mf_q[a]^T z1)
    M_sr: np.ndarray,
    w_r_reval: np.ndarray,
    w_mf_q: np.ndarray,
    reval_hop1_phases: np.ndarray,
    reval_u_act: np.ndarray,
    action_codes: np.ndarray,
    pair_i: np.ndarray,
    pair_j: np.ndarray,
    lr_reval: float,
    t_act: float,
    beta: float,
    tol: float,
    max_steps: int,
    w_max: float,
) -> tuple[np.ndarray, float, int, int]:
    """
    Offline internal-critic-guided centered EP consolidation of physical body W on Hop-1
    cues ONLY: ZERO Hop-1->Hop-2 environment transitions and ZERO Hop-1 external rewards!
    On each internal cue settle:
      1. Settle physical body W on phi_1 -> sample u_1 ~ P_W(. | theta*(W)).
      2. Compute exact bond-local centered EP score contrast xi_1.
      3. Modulate xi_1 locally by internal critic advantage A_int = Q_int(z_1, u_1) - V_int(z_1).
      4. Update reciprocal bonds W symmetrically with W_DECAY.
    """
    W = W_start.copy()
    n_ep = reval_hop1_phases.shape[0]
    th_zero = np.zeros(N_OSC, dtype=np.float64)
    upd_norm_sum = 0.0
    nonconv = 0
    total_settles = 0

    for ep in range(n_ep):
        phi1 = reval_hop1_phases[ep]
        th, g1, _ = _settle_free_nb(W, th_zero, phi1, tol, max_steps)
        total_settles += 1
        if g1 > tol:
            nonconv += 1
        _, probs1 = _action_costs_and_probs_nb(th, action_codes, t_act)
        u1 = _sample_categorical_nb(probs1, reval_u_act[ep])

        xi1, _, gp1, gm1 = _centered_ep_score_contrast_nb(
            W, th, phi1, u1, probs1, action_codes, beta, t_act, tol, max_steps, pair_i, pair_j
        )
        total_settles += 2
        if gp1 > tol:
            nonconv += 1
        if gm1 > tol:
            nonconv += 1

        z1 = _phasor_features_nb(phi1)
        q_vals = np.empty(N_ACTIONS, dtype=np.float64)
        if mode_code == 0:
            for a in range(N_ACTIONS):
                qa = 0.0
                for i in range(SR_DIM):
                    mza = 0.0
                    for j in range(SR_DIM):
                        mza += M_sr[a, i, j] * z1[j]
                    qa += w_r_reval[i] * mza
                q_vals[a] = qa
        elif mode_code == 1:
            v0 = 0.0
            for i in range(SR_DIM):
                v0 += w_r_reval[i] * z1[i]
            for a in range(N_ACTIONS):
                q_vals[a] = v0
        else:
            for a in range(N_ACTIONS):
                qa = 0.0
                for i in range(SR_DIM):
                    qa += w_mf_q[a, i] * z1[i]
                q_vals[a] = qa

        v_bar = 0.0
        for a in range(N_ACTIONS):
            v_bar += probs1[a] * q_vals[a]
        adv_int = q_vals[u1] - v_bar

        dW = np.empty(P_BODY, dtype=np.float64)
        sq = 0.0
        sc = lr_reval * adv_int
        for k in range(P_BODY):
            dk = sc * xi1[k]
            dW[k] = dk
            sq += dk * dk
        upd_norm_sum += math.sqrt(sq)
        _apply_bond_update_nb(W, dW, pair_i, pair_j, w_max, W_DECAY)

    return W, upd_norm_sum / float(n_ep), nonconv, total_settles


def retrain_hop2_reward_readout(
    w_r_init: np.ndarray,
    codebooks: dict,
    seed: int,
    alpha_r: float = 0.14,
) -> np.ndarray:
    """
    Phase R1: Retrain ONLY immediate-reward readout w_R on 400 Hop-2-only observations
    with FLIPPED reward signs (m_1 in {0, 1} -> -1.0, m_1 in {2, 3} -> +1.0; r_1 = 0.0 on z_1).
    ZERO updates to M_sr, ZERO updates to W, ZERO Hop-1 -> Hop-2 transitions.
    """
    rng = np.random.default_rng(seed * 90001 + 77)
    hop1_p = codebooks["hop1_protos"]
    hop2_p = codebooks["hop2_protos"]
    z1_all = np.array([_phasor_features_nb(hop1_p[i]) for i in range(hop1_p.shape[0])])

    w_r_reval = w_r_init.copy()
    for step in range(400):
        m1 = int(step % 4)
        x1 = int((step // 4) % 2)
        noise = np.zeros(N_IN, dtype=np.float64)
        noise[:4] = rng.normal(0.0, 0.20, size=4)
        phi2 = wrap_angle(hop2_p[m1, x1] + noise)
        z2 = _phasor_features_nb(phi2)
        r_flip = -1.0 if m1 in (0, 1) else +1.0
        w_r_reval += alpha_r * (r_flip - float(np.dot(w_r_reval, z2))) * z2
        x0 = int(step % 4)
        z1_k = z1_all[x0]
        w_r_reval += alpha_r * (0.0 - float(np.dot(w_r_reval, z1_k))) * z1_k
    return w_r_reval


def evaluate_revaluation_suite(
    W_sr: np.ndarray,
    M_sr: np.ndarray,
    w_r_sr: np.ndarray,
    w_mf: np.ndarray,
    w_mf_q: np.ndarray,
    W_td_nosr: np.ndarray,
    w_r_nosr: np.ndarray,
    W_lagged_sr: np.ndarray,
    M_sr_lagged: np.ndarray,
    w_r_lagged: np.ndarray,
    dataset_b: dict,
    seed: int,
    cfg_sr: dict,
    max_steps_override: int | None = None,
) -> dict:
    """
    Complete, strictly separated Dayan (1993) Critic-Level AND Policy-Level Revaluation Suite:
      - Phase R1: Hop-2-only reward-sign flip updates ONLY w_R -> w_R_reval (400 Hop-2 steps).
      - Phase R2 (CRITIC-LEVEL):
          * Policy-weighted V_SR(z_1) shift vs V_MF(z_1) vs V_noSR(z_1).
          * Zero-shot critic-gated Hop-1 choice: argmax_u Q_SR_reval(z_1, u) vs argmax_u Q_MF(z_1, u).
      - Phase R3 (POLICY-LEVEL IN PHYSICAL BODY W — CRITIC TURNED OFF AT EVAL!):
          * Offline internal-critic-guided centered EP consolidation on 400 fresh Hop-1 cues ONLY
            (ZERO environment transitions, ZERO Hop-1 rewards) for:
              1. `EP_SR` (learned M_sr[u] + w_r_reval),
              2. `EP_TD_noSR` (M = I + w_r_reval -> action-blind internal critic),
              3. `EP_MF_Q` (identical W_sr start, non-zero-update-norm model-free Q_MF[u] critic!),
              4. `EP_SR_LaggedCritic` (732-param matched null with lagged M_sr + w_r_reval).
          * Evaluate each rewired physical body W_reval deterministically on held-out Hop-1 cues
            with the critic COMPLETELY OFF.
    """
    cb = dataset_b["codebooks"]
    ho = dataset_b["heldout"]
    rv = dataset_b["reval_offline"]
    tt = cb["transition_table"]
    alpha_r = float(cfg_sr.get("alpha_sr_r", 0.14))
    lr_reval = float(cfg_sr["lr"]) * 2.0  # brisk offline consolidation rate (identical across all arms!)
    t_act = float(cfg_sr["t_act"])
    m_steps = PROD_MAX_STEPS if max_steps_override is None else int(max_steps_override)

    # Phase R1: Hop-2-only reward-sign flip
    w_r_sr_reval = retrain_hop2_reward_readout(w_r_sr, cb, seed, alpha_r=alpha_r)
    w_r_nosr_reval = retrain_hop2_reward_readout(w_r_nosr, cb, seed, alpha_r=alpha_r)
    w_r_lagged_reval = retrain_hop2_reward_readout(w_r_lagged, cb, seed, alpha_r=alpha_r)

    # Phase R2: Critic-level revaluation diagnostics (policy-weighted V_SR on Hop-1 prototypes)
    hop1_p = cb["hop1_protos"]
    hop2_p = cb["hop2_protos"]
    z1_all = np.array([_phasor_features_nb(hop1_p[i]) for i in range(hop1_p.shape[0])])
    z2_viable = np.array([_phasor_features_nb(hop2_p[m, x]) for m in (0, 1) for x in (0, 1)])
    z2_trap = np.array([_phasor_features_nb(hop2_p[m, x]) for m in (2, 3) for x in (0, 1)])

    v2_viable_before = float(np.mean(z2_viable @ w_r_sr))
    v2_trap_before = float(np.mean(z2_trap @ w_r_sr))
    v2_viable_after = float(np.mean(z2_viable @ w_r_sr_reval))
    v2_trap_after = float(np.mean(z2_trap @ w_r_sr_reval))

    th_zero = np.zeros(N_OSC, dtype=np.float64)
    v1_sr_before = np.zeros(4, dtype=np.float64)
    v1_sr_after = np.zeros(4, dtype=np.float64)
    for x0 in range(4):
        th_x, _, _ = _settle_free_nb(W_sr, th_zero, hop1_p[x0], PROD_TOL, m_steps)
        _, p_x = _action_costs_and_probs_nb(th_x, ACTION_CODES, t_act)
        for a in range(N_ACTIONS):
            mza = M_sr[a] @ z1_all[x0]
            v1_sr_before[x0] += p_x[a] * float(np.dot(w_r_sr, mza))
            v1_sr_after[x0] += p_x[a] * float(np.dot(w_r_sr_reval, mza))

    v1_mf_before = z1_all @ w_mf
    v1_mf_after = z1_all @ w_mf  # unchanged (zero Hop-1 experience under new reward)
    v1_nosr_before = z1_all @ w_r_nosr
    v1_nosr_after = z1_all @ w_r_nosr_reval

    shift_sr = float(np.mean(v1_sr_after - v1_sr_before))
    shift_mf = float(np.mean(v1_mf_after - v1_mf_before))
    shift_nosr = float(np.mean(v1_nosr_after - v1_nosr_before))
    sr_critic_flipped = bool(float(np.mean(v1_sr_before)) > 0.0 and float(np.mean(v1_sr_after)) < 0.0)

    # Zero-shot critic-gated Hop-1 accuracy on held-out cues (critic ON)
    n_ho = len(ho["x0"])
    zs_sr_hits = 0
    zs_mfq_hits = 0
    for ep in range(n_ho):
        z1_ep = _phasor_features_nb(ho["hop1_phases"][ep])
        q_sr = np.array([float(np.dot(w_r_sr_reval, M_sr[a] @ z1_ep)) for a in range(N_ACTIONS)])
        q_mf = np.array([float(np.dot(w_mf_q[a], z1_ep)) for a in range(N_ACTIONS)])
        if int(tt[ho["x0"][ep], int(np.argmax(q_sr))]) in (2, 3):
            zs_sr_hits += 1
        if int(tt[ho["x0"][ep], int(np.argmax(q_mf))]) in (2, 3):
            zs_mfq_hits += 1
    zs_sr_acc = zs_sr_hits / float(n_ho)
    zs_mfq_acc = zs_mfq_hits / float(n_ho)

    # Phase R3: Policy-level revaluation IN PHYSICAL BODY W (critic OFF at eval!)
    pre_sr, acts_pre_sr = _eval_body_hop1_new_viable_nb(
        W_sr, ho["x0"], ho["hop1_phases"], tt, ACTION_CODES, t_act, PROD_TOL, m_steps
    )
    pre_nosr, acts_pre_nosr = _eval_body_hop1_new_viable_nb(
        W_td_nosr, ho["x0"], ho["hop1_phases"], tt, ACTION_CODES, t_act, PROD_TOL, m_steps
    )
    pre_lagged, acts_pre_lagged = _eval_body_hop1_new_viable_nb(
        W_lagged_sr, ho["x0"], ho["hop1_phases"], tt, ACTION_CODES, t_act, PROD_TOL, m_steps
    )

    dummy_m = np.zeros((N_ACTIONS, SR_DIM, SR_DIM), dtype=np.float64)
    dummy_q = np.zeros((N_ACTIONS, SR_DIM), dtype=np.float64)

    W_sr_post, upd_sr, nc_sr, tot_sr = _offline_critic_guided_ep_reval_nb(
        W_sr, 0, M_sr, w_r_sr_reval, dummy_q,
        rv["hop1_phases"], rv["u_act"], ACTION_CODES, PAIR_I, PAIR_J,
        lr_reval, t_act, PROD_BETA, PROD_TOL, m_steps, W_MAX,
    )
    W_nosr_post, upd_nosr, nc_nosr, tot_nosr = _offline_critic_guided_ep_reval_nb(
        W_td_nosr, 1, dummy_m, w_r_nosr_reval, dummy_q,
        rv["hop1_phases"], rv["u_act"], ACTION_CODES, PAIR_I, PAIR_J,
        lr_reval, t_act, PROD_BETA, PROD_TOL, m_steps, W_MAX,
    )
    W_mfq_post, upd_mfq, nc_mfq, tot_mfq = _offline_critic_guided_ep_reval_nb(
        W_sr, 2, dummy_m, w_r_sr_reval, w_mf_q,
        rv["hop1_phases"], rv["u_act"], ACTION_CODES, PAIR_I, PAIR_J,
        lr_reval, t_act, PROD_BETA, PROD_TOL, m_steps, W_MAX,
    )
    W_lagged_post, upd_lagged, nc_lagged, tot_lagged = _offline_critic_guided_ep_reval_nb(
        W_lagged_sr, 0, M_sr_lagged, w_r_lagged_reval, dummy_q,
        rv["hop1_phases"], rv["u_act"], ACTION_CODES, PAIR_I, PAIR_J,
        lr_reval, t_act, PROD_BETA, PROD_TOL, m_steps, W_MAX,
    )
    # Exact norm- & parameter-matched transition-misaligned null: cyclically permute M_sr action axis (u+1)%4
    M_sr_perm = np.roll(M_sr, shift=-1, axis=0).copy()
    W_perm_post, upd_perm, nc_perm, tot_perm = _offline_critic_guided_ep_reval_nb(
        W_sr, 0, M_sr_perm, w_r_sr_reval, dummy_q,
        rv["hop1_phases"], rv["u_act"], ACTION_CODES, PAIR_I, PAIR_J,
        lr_reval, t_act, PROD_BETA, PROD_TOL, m_steps, W_MAX,
    )

    post_sr, acts_post_sr = _eval_body_hop1_new_viable_nb(
        W_sr_post, ho["x0"], ho["hop1_phases"], tt, ACTION_CODES, t_act, PROD_TOL, m_steps
    )
    post_nosr, acts_post_nosr = _eval_body_hop1_new_viable_nb(
        W_nosr_post, ho["x0"], ho["hop1_phases"], tt, ACTION_CODES, t_act, PROD_TOL, m_steps
    )
    post_mfq, acts_post_mfq = _eval_body_hop1_new_viable_nb(
        W_mfq_post, ho["x0"], ho["hop1_phases"], tt, ACTION_CODES, t_act, PROD_TOL, m_steps
    )
    post_lagged, acts_post_lagged = _eval_body_hop1_new_viable_nb(
        W_lagged_post, ho["x0"], ho["hop1_phases"], tt, ACTION_CODES, t_act, PROD_TOL, m_steps
    )
    post_perm, acts_post_perm = _eval_body_hop1_new_viable_nb(
        W_perm_post, ho["x0"], ho["hop1_phases"], tt, ACTION_CODES, t_act, PROD_TOL, m_steps
    )

    return {
        # Critic-level (Dayan 1993)
        "v2_viable_minus_trap_before": v2_viable_before - v2_trap_before,
        "v2_viable_minus_trap_after": v2_viable_after - v2_trap_after,
        "v1_sr_mean_before": float(np.mean(v1_sr_before)),
        "v1_sr_mean_after": float(np.mean(v1_sr_after)),
        "v1_sr_reval_shift": shift_sr,
        "v1_mf_reval_shift": shift_mf,
        "v1_nosr_reval_shift": shift_nosr,
        "sr_critic_flipped_pos_to_neg": sr_critic_flipped,
        "zeroshot_critic_gated_sr_new_viable_acc": float(zs_sr_acc),
        "zeroshot_critic_gated_mfq_new_viable_acc": float(zs_mfq_acc),
        # Policy-level in physical body W (critic OFF at held-out eval)
        "policy_w_sr_pre_new_viable_acc": float(pre_sr),
        "policy_w_sr_post_new_viable_acc": float(post_sr),
        "policy_w_sr_switch_gain": float(post_sr - pre_sr),
        "policy_w_sr_action_change_rate": float(np.mean(acts_post_sr != acts_pre_sr)),
        "policy_w_sr_reval_upd_norm": float(upd_sr),
        "policy_w_sr_reval_nonconv_rate": float(nc_sr / max(tot_sr, 1)),
        "policy_w_td_nosr_pre_new_viable_acc": float(pre_nosr),
        "policy_w_td_nosr_post_new_viable_acc": float(post_nosr),
        "policy_w_td_nosr_switch_gain": float(post_nosr - pre_nosr),
        "policy_w_td_nosr_action_change_rate": float(np.mean(acts_post_nosr != acts_pre_nosr)),
        "policy_w_td_nosr_reval_upd_norm": float(upd_nosr),
        "policy_w_mfq_pre_new_viable_acc": float(pre_sr),
        "policy_w_mfq_post_new_viable_acc": float(post_mfq),
        "policy_w_mfq_switch_gain": float(post_mfq - pre_sr),
        "policy_w_mfq_action_change_rate": float(np.mean(acts_post_mfq != acts_pre_sr)),
        "policy_w_mfq_reval_upd_norm": float(upd_mfq),
        "policy_w_permuted_m_pre_new_viable_acc": float(pre_sr),
        "policy_w_permuted_m_post_new_viable_acc": float(post_perm),
        "policy_w_permuted_m_switch_gain": float(post_perm - pre_sr),
        "policy_w_permuted_m_action_change_rate": float(np.mean(acts_post_perm != acts_pre_sr)),
        "policy_w_permuted_m_reval_upd_norm": float(upd_perm),
        "policy_w_lagged_sr_pre_new_viable_acc": float(pre_lagged),
        "policy_w_lagged_sr_post_new_viable_acc": float(post_lagged),
        "policy_w_lagged_sr_switch_gain": float(post_lagged - pre_lagged),
        "policy_w_lagged_sr_reval_upd_norm": float(upd_lagged),
    }


# ---------------------------------------------------------------------------
# Arm 5: `BPTT_Ref` — Exact 144-Parameter Non-Physical Recurrent BPTT Reference
# ---------------------------------------------------------------------------
def init_bptt_params(
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Exact 144-parameter recurrent tanh policy-value reference."""
    Wxh = rng.normal(0.0, 0.35, size=(BPTT_HID_DIM, BPTT_IN_DIM))
    Whh = rng.normal(0.0, 0.25, size=(BPTT_HID_DIM, BPTT_HID_DIM))
    bh = np.zeros(BPTT_HID_DIM, dtype=np.float64)
    Wha = rng.normal(0.0, 0.35, size=(N_ACTIONS, BPTT_HID_DIM))
    Whv = rng.normal(0.0, 0.25, size=(BPTT_HID_DIM,))
    n_tot = Wxh.size + Whh.size + bh.size + Wha.size + Whv.size
    _require(n_tot == P_BODY, f"BPTT param count {n_tot} != P_BODY {P_BODY}")
    return Wxh, Whh, bh, Wha, Whv


@numba.njit(cache=True)
def _bptt_episode_grad_nb(
    Wxh: np.ndarray,
    Whh: np.ndarray,
    bh: np.ndarray,
    Wha: np.ndarray,
    Whv: np.ndarray,
    xs: np.ndarray,
    commit_steps: np.ndarray,
    commit_acts: np.ndarray,
    reward: float,
    val_coef: float,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, float]:
    T = xs.shape[0]
    hs = np.zeros((T + 1, BPTT_HID_DIM), dtype=np.float64)
    for t in range(T):
        for i in range(BPTT_HID_DIM):
            acc = bh[i]
            for j in range(BPTT_IN_DIM):
                acc += Wxh[i, j] * xs[t, j]
            for j in range(BPTT_HID_DIM):
                acc += Whh[i, j] * hs[t, j]
            hs[t + 1, i] = math.tanh(acc)

    gWxh = np.zeros_like(Wxh)
    gWhh = np.zeros_like(Whh)
    gbh = np.zeros_like(bh)
    gWha = np.zeros_like(Wha)
    gWhv = np.zeros_like(Whv)
    dh_next = np.zeros(BPTT_HID_DIM, dtype=np.float64)
    loss = 0.0

    for t in range(T - 1, -1, -1):
        h = hs[t + 1]
        dh = dh_next.copy()

        if t == T - 1:
            v_end = 0.0
            for i in range(BPTT_HID_DIM):
                v_end += Whv[i] * h[i]
            dv = val_coef * (v_end - reward)
            loss += 0.5 * val_coef * (v_end - reward) * (v_end - reward)
            for i in range(BPTT_HID_DIM):
                gWhv[i] += dv * h[i]
                dh[i] += dv * Whv[i]

        for ci in range(commit_steps.shape[0]):
            if commit_steps[ci] == t:
                act = commit_acts[ci]
                logits = np.empty(N_ACTIONS, dtype=np.float64)
                max_l = -1e9
                for a in range(N_ACTIONS):
                    la = 0.0
                    for i in range(BPTT_HID_DIM):
                        la += Wha[a, i] * h[i]
                    logits[a] = la
                    if la > max_l:
                        max_l = la
                probs = np.empty(N_ACTIONS, dtype=np.float64)
                z = 0.0
                for a in range(N_ACTIONS):
                    v = math.exp(logits[a] - max_l)
                    probs[a] = v
                    z += v
                for a in range(N_ACTIONS):
                    probs[a] /= z

                v_c = 0.0
                for i in range(BPTT_HID_DIM):
                    v_c += Whv[i] * h[i]
                adv = reward - v_c
                loss += -adv * math.log(max(probs[act], 1e-12))
                loss += 0.5 * val_coef * (v_c - reward) * (v_c - reward)

                for a in range(N_ACTIONS):
                    dlogit = adv * (probs[a] - (1.0 if a == act else 0.0))
                    for i in range(BPTT_HID_DIM):
                        gWha[a, i] += dlogit * h[i]
                        dh[i] += dlogit * Wha[a, i]

                dv_c = val_coef * (v_c - reward)
                for i in range(BPTT_HID_DIM):
                    gWhv[i] += dv_c * h[i]
                    dh[i] += dv_c * Whv[i]

        dh_prev = np.zeros(BPTT_HID_DIM, dtype=np.float64)
        for i in range(BPTT_HID_DIM):
            dtanh = dh[i] * (1.0 - h[i] * h[i])
            gbh[i] += dtanh
            for j in range(BPTT_IN_DIM):
                gWxh[i, j] += dtanh * xs[t, j]
            for j in range(BPTT_HID_DIM):
                gWhh[i, j] += dtanh * hs[t, j]
                dh_prev[j] += Whh[i, j] * dtanh
        dh_next = dh_prev

    return gWxh, gWhh, gbh, gWha, gWhv, loss


def verify_bptt_gradcheck(seed: int = 101) -> dict:
    """Verify exact reverse-time BPTT gradient matches finite differences (cos >= 0.999999)."""
    rng = np.random.default_rng(seed * 4099 + 3)
    Wxh, Whh, bh, Wha, Whv = init_bptt_params(rng)
    T = 6
    xs = rng.normal(0.0, 0.5, size=(T, BPTT_IN_DIM))
    c_steps = np.array([0, 3], dtype=np.int64)
    c_acts = np.array([2, 1], dtype=np.int64)
    reward = 1.0
    val_coef = 0.5

    hs0 = np.zeros((T + 1, BPTT_HID_DIM), dtype=np.float64)
    for t in range(T):
        hs0[t + 1] = np.tanh(Wxh @ xs[t] + Whh @ hs0[t] + bh)
    adv_fixed = np.array([reward - float(Whv @ hs0[c_steps[ci] + 1]) for ci in range(len(c_steps))])

    gWxh, gWhh, gbh, gWha, gWhv, _ = _bptt_episode_grad_nb(
        Wxh, Whh, bh, Wha, Whv, xs, c_steps, c_acts, reward, val_coef
    )
    g_ana = np.concatenate([gWxh.ravel(), gWhh.ravel(), gbh.ravel(), gWha.ravel(), gWhv.ravel()])

    def _eval_loss_fixed_adv(Wxh_, Whh_, bh_, Wha_, Whv_) -> float:
        hs = np.zeros((T + 1, BPTT_HID_DIM), dtype=np.float64)
        for t in range(T):
            hs[t + 1] = np.tanh(Wxh_ @ xs[t] + Whh_ @ hs[t] + bh_)
        L = 0.5 * val_coef * (float(Whv_ @ hs[T]) - reward) ** 2
        for ci in range(len(c_steps)):
            h = hs[c_steps[ci] + 1]
            logits = Wha_ @ h
            logits = logits - np.max(logits)
            probs = np.exp(logits) / np.sum(np.exp(logits))
            L += -adv_fixed[ci] * math.log(max(float(probs[c_acts[ci]]), 1e-12))
            L += 0.5 * val_coef * (float(Whv_ @ h) - reward) ** 2
        return L

    eps = 1e-6
    g_fd = np.zeros_like(g_ana)
    mats = [Wxh.copy(), Whh.copy(), bh.copy(), Wha.copy(), Whv.copy()]
    idx = 0
    for mat in mats:
        flat = mat.ravel()
        for k in range(flat.size):
            old = flat[k]
            flat[k] = old + eps
            lp = _eval_loss_fixed_adv(*mats)
            flat[k] = old - eps
            lm = _eval_loss_fixed_adv(*mats)
            flat[k] = old
            g_fd[idx] = (lp - lm) / (2.0 * eps)
            idx += 1

    cos, rel, na, nb = _cos_and_rel_safe(g_ana, g_fd)
    ok = bool((not math.isnan(cos)) and cos >= 0.999999 and rel <= 1e-5)
    return {"cosine": cos, "rel_err": rel, "norm_ana": na, "norm_fd": nb, "pass": ok}


@numba.njit(cache=True)
def _run_bptt_task_a_nb(
    Wxh_init: np.ndarray,
    Whh_init: np.ndarray,
    bh_init: np.ndarray,
    Wha_init: np.ndarray,
    Whv_init: np.ndarray,
    cue_phases_tr: np.ndarray,
    targets_tr: np.ndarray,
    distractors_tr: np.ndarray,
    u_act_tr: np.ndarray,
    cue_phases_ho: np.ndarray,
    targets_ho: np.ndarray,
    lr: float,
    val_coef: float,
    grad_clip: float,
) -> tuple[float, float, float]:
    Wxh = Wxh_init.copy()
    Whh = Whh_init.copy()
    bh = bh_init.copy()
    Wha = Wha_init.copy()
    Whv = Whv_init.copy()
    n_tr = cue_phases_tr.shape[0]
    n_dist = distractors_tr.shape[1]
    T = n_dist + 2

    tr_hits = np.zeros(n_tr, dtype=np.float64)
    upd_norm_sum = 0.0
    xs = np.empty((T, BPTT_IN_DIM), dtype=np.float64)
    c_steps = np.array([0], dtype=np.int64)
    c_acts = np.empty(1, dtype=np.int64)
    z_blank = _phasor_features_nb(BLANK_PHASE)

    for ep in range(n_tr):
        xs[0] = _phasor_features_nb(cue_phases_tr[ep])
        for d in range(n_dist):
            xs[1 + d] = _phasor_features_nb(distractors_tr[ep, d])
        xs[T - 1] = z_blank

        h1 = np.empty(BPTT_HID_DIM, dtype=np.float64)
        for i in range(BPTT_HID_DIM):
            acc = bh[i]
            for j in range(BPTT_IN_DIM):
                acc += Wxh[i, j] * xs[0, j]
            h1[i] = math.tanh(acc)
        logits = np.empty(N_ACTIONS, dtype=np.float64)
        max_l = -1e9
        for a in range(N_ACTIONS):
            la = 0.0
            for i in range(BPTT_HID_DIM):
                la += Wha[a, i] * h1[i]
            logits[a] = la
            if la > max_l:
                max_l = la
        probs = np.empty(N_ACTIONS, dtype=np.float64)
        z = 0.0
        for a in range(N_ACTIONS):
            v = math.exp(logits[a] - max_l)
            probs[a] = v
            z += v
        for a in range(N_ACTIONS):
            probs[a] /= z
        a0 = _sample_categorical_nb(probs, u_act_tr[ep])
        c_acts[0] = a0
        if a0 == targets_tr[ep]:
            reward = 1.0
            tr_hits[ep] = 1.0
        else:
            reward = -1.0

        gWxh, gWhh, gbh, gWha, gWhv, _ = _bptt_episode_grad_nb(
            Wxh, Whh, bh, Wha, Whv, xs, c_steps, c_acts, reward, val_coef
        )
        sq = (
            np.sum(gWxh * gWxh)
            + np.sum(gWhh * gWhh)
            + np.sum(gbh * gbh)
            + np.sum(gWha * gWha)
            + np.sum(gWhv * gWhv)
        )
        gn = math.sqrt(sq)
        sc = lr
        if gn > grad_clip:
            sc = lr * (grad_clip / gn)
        Wxh -= sc * gWxh
        Whh -= sc * gWhh
        bh -= sc * gbh
        Wha -= sc * gWha
        Whv -= sc * gWhv
        upd_norm_sum += sc * gn

    n_ho = cue_phases_ho.shape[0]
    ho_hits = 0
    for ep in range(n_ho):
        z0 = _phasor_features_nb(cue_phases_ho[ep])
        h1 = np.empty(BPTT_HID_DIM, dtype=np.float64)
        for i in range(BPTT_HID_DIM):
            acc = bh[i]
            for j in range(BPTT_IN_DIM):
                acc += Wxh[i, j] * z0[j]
            h1[i] = math.tanh(acc)
        best_a = 0
        best_l = -1e9
        for a in range(N_ACTIONS):
            la = 0.0
            for i in range(BPTT_HID_DIM):
                la += Wha[a, i] * h1[i]
            if la > best_l:
                best_l = la
                best_a = a
        if best_a == targets_ho[ep]:
            ho_hits += 1

    tail_start = max(0, n_tr - 100)
    tr_tail = float(np.mean(tr_hits[tail_start:]))
    return ho_hits / float(n_ho), tr_tail, upd_norm_sum / float(n_tr)


@numba.njit(cache=True)
def _run_bptt_task_b_nb(
    Wxh_init: np.ndarray,
    Whh_init: np.ndarray,
    bh_init: np.ndarray,
    Wha_init: np.ndarray,
    Whv_init: np.ndarray,
    x0_tr: np.ndarray,
    x1_tr: np.ndarray,
    hop1_phases_tr: np.ndarray,
    hop2_noise_tr: np.ndarray,
    dist1_tr: np.ndarray,
    dist2_tr: np.ndarray,
    u_act1_tr: np.ndarray,
    u_act2_tr: np.ndarray,
    x0_ho: np.ndarray,
    x1_ho: np.ndarray,
    hop1_phases_ho: np.ndarray,
    hop2_noise_ho: np.ndarray,
    dist1_ho: np.ndarray,
    hop2_protos: np.ndarray,
    transition_table: np.ndarray,
    hop2_targets: np.ndarray,
    lr: float,
    val_coef: float,
    grad_clip: float,
) -> tuple[float, float, float, float, float]:
    Wxh = Wxh_init.copy()
    Whh = Whh_init.copy()
    bh = bh_init.copy()
    Wha = Wha_init.copy()
    Whv = Whv_init.copy()
    n_tr = x0_tr.shape[0]
    d1 = dist1_tr.shape[1]
    d2 = dist2_tr.shape[1]
    t2_idx = 1 + d1
    T = 1 + d1 + 1 + d2 + 1

    xs = np.empty((T, BPTT_IN_DIM), dtype=np.float64)
    c_steps = np.array([0, t2_idx], dtype=np.int64)
    c_acts = np.empty(2, dtype=np.int64)
    z_blank = _phasor_features_nb(BLANK_PHASE)
    tr_hits = np.zeros(n_tr, dtype=np.float64)
    upd_norm_sum = 0.0

    for ep in range(n_tr):
        xs[0] = _phasor_features_nb(hop1_phases_tr[ep])
        h = np.empty(BPTT_HID_DIM, dtype=np.float64)
        for i in range(BPTT_HID_DIM):
            acc = bh[i]
            for j in range(BPTT_IN_DIM):
                acc += Wxh[i, j] * xs[0, j]
            h[i] = math.tanh(acc)

        logits = np.empty(N_ACTIONS, dtype=np.float64)
        max_l = -1e9
        for a in range(N_ACTIONS):
            la = 0.0
            for i in range(BPTT_HID_DIM):
                la += Wha[a, i] * h[i]
            logits[a] = la
            if la > max_l:
                max_l = la
        probs = np.empty(N_ACTIONS, dtype=np.float64)
        z = 0.0
        for a in range(N_ACTIONS):
            v = math.exp(logits[a] - max_l)
            probs[a] = v
            z += v
        for a in range(N_ACTIONS):
            probs[a] /= z
        u1 = _sample_categorical_nb(probs, u_act1_tr[ep])
        c_acts[0] = u1
        m1 = transition_table[x0_tr[ep], u1]

        for t in range(d1):
            xs[1 + t] = _phasor_features_nb(dist1_tr[ep, t])
            h_next = np.empty(BPTT_HID_DIM, dtype=np.float64)
            for i in range(BPTT_HID_DIM):
                acc = bh[i]
                for j in range(BPTT_IN_DIM):
                    acc += Wxh[i, j] * xs[1 + t, j]
                for j in range(BPTT_HID_DIM):
                    acc += Whh[i, j] * h[j]
                h_next[i] = math.tanh(acc)
            h = h_next

        x1_v = x1_tr[ep]
        phi2 = np.empty(N_IN, dtype=np.float64)
        for c_i in range(N_IN):
            val = hop2_protos[m1, x1_v, c_i] + hop2_noise_tr[ep, c_i]
            phi2[c_i] = (val + math.pi) % (2.0 * math.pi) - math.pi
        xs[t2_idx] = _phasor_features_nb(phi2)
        h_next = np.empty(BPTT_HID_DIM, dtype=np.float64)
        for i in range(BPTT_HID_DIM):
            acc = bh[i]
            for j in range(BPTT_IN_DIM):
                acc += Wxh[i, j] * xs[t2_idx, j]
            for j in range(BPTT_HID_DIM):
                acc += Whh[i, j] * h[j]
            h_next[i] = math.tanh(acc)
        h = h_next

        max_l = -1e9
        for a in range(N_ACTIONS):
            la = 0.0
            for i in range(BPTT_HID_DIM):
                la += Wha[a, i] * h[i]
            logits[a] = la
            if la > max_l:
                max_l = la
        z = 0.0
        for a in range(N_ACTIONS):
            v = math.exp(logits[a] - max_l)
            probs[a] = v
            z += v
        for a in range(N_ACTIONS):
            probs[a] /= z
        a2 = _sample_categorical_nb(probs, u_act2_tr[ep])
        c_acts[1] = a2

        for t in range(d2):
            xs[t2_idx + 1 + t] = _phasor_features_nb(dist2_tr[ep, t])
        xs[T - 1] = z_blank

        tgt2 = hop2_targets[m1, x1_v]
        if tgt2 >= 0 and a2 == tgt2:
            reward = 1.0
            tr_hits[ep] = 1.0
        else:
            reward = -1.0

        gWxh, gWhh, gbh, gWha, gWhv, _ = _bptt_episode_grad_nb(
            Wxh, Whh, bh, Wha, Whv, xs, c_steps, c_acts, reward, val_coef
        )
        sq = (
            np.sum(gWxh * gWxh)
            + np.sum(gWhh * gWhh)
            + np.sum(gbh * gbh)
            + np.sum(gWha * gWha)
            + np.sum(gWhv * gWhv)
        )
        gn = math.sqrt(sq)
        sc = lr
        if gn > grad_clip:
            sc = lr * (grad_clip / gn)
        Wxh -= sc * gWxh
        Whh -= sc * gWhh
        bh -= sc * gbh
        Wha -= sc * gWha
        Whv -= sc * gWhv
        upd_norm_sum += sc * gn

    n_ho = x0_ho.shape[0]
    joint_hits = 0
    hop1_viable = 0
    hop2_cond_hits = 0
    d1_ho = dist1_ho.shape[1]
    for ep in range(n_ho):
        z0 = _phasor_features_nb(hop1_phases_ho[ep])
        h = np.empty(BPTT_HID_DIM, dtype=np.float64)
        for i in range(BPTT_HID_DIM):
            acc = bh[i]
            for j in range(BPTT_IN_DIM):
                acc += Wxh[i, j] * z0[j]
            h[i] = math.tanh(acc)
        u1 = 0
        bl1 = -1e9
        for a in range(N_ACTIONS):
            la = 0.0
            for i in range(BPTT_HID_DIM):
                la += Wha[a, i] * h[i]
            if la > bl1:
                bl1 = la
                u1 = a
        m1 = transition_table[x0_ho[ep], u1]
        if m1 == 0 or m1 == 1:
            hop1_viable += 1
        for t in range(d1_ho):
            zd = _phasor_features_nb(dist1_ho[ep, t])
            h_next = np.empty(BPTT_HID_DIM, dtype=np.float64)
            for i in range(BPTT_HID_DIM):
                acc = bh[i]
                for j in range(BPTT_IN_DIM):
                    acc += Wxh[i, j] * zd[j]
                for j in range(BPTT_HID_DIM):
                    acc += Whh[i, j] * h[j]
                h_next[i] = math.tanh(acc)
            h = h_next
        x1_v = x1_ho[ep]
        phi2 = np.empty(N_IN, dtype=np.float64)
        for c_i in range(N_IN):
            val = hop2_protos[m1, x1_v, c_i] + hop2_noise_ho[ep, c_i]
            phi2[c_i] = (val + math.pi) % (2.0 * math.pi) - math.pi
        z2 = _phasor_features_nb(phi2)
        h_next = np.empty(BPTT_HID_DIM, dtype=np.float64)
        for i in range(BPTT_HID_DIM):
            acc = bh[i]
            for j in range(BPTT_IN_DIM):
                acc += Wxh[i, j] * z2[j]
            for j in range(BPTT_HID_DIM):
                acc += Whh[i, j] * h[j]
            h_next[i] = math.tanh(acc)
        h = h_next
        a2 = 0
        bl2 = -1e9
        for a in range(N_ACTIONS):
            la = 0.0
            for i in range(BPTT_HID_DIM):
                la += Wha[a, i] * h[i]
            if la > bl2:
                bl2 = la
                a2 = a
        tgt2 = hop2_targets[m1, x1_v]
        if tgt2 >= 0 and a2 == tgt2:
            joint_hits += 1
            hop2_cond_hits += 1

    hop2_cond_acc = (hop2_cond_hits / float(hop1_viable)) if hop1_viable > 0 else float("nan")
    tail_start = max(0, n_tr - 100)
    tr_tail = float(np.mean(tr_hits[tail_start:]))
    return (
        joint_hits / float(n_ho),
        hop1_viable / float(n_ho),
        hop2_cond_acc,
        tr_tail,
        upd_norm_sum / float(n_tr),
    )


# ---------------------------------------------------------------------------
# Clean High-Level Runners (Shared Init & Matched Randomness Across Arms)
# ---------------------------------------------------------------------------
def run_arm_task_a(
    arm: str,
    dataset_a: dict,
    seed: int,
    cfg: dict,
    kappa_mid: float = 1.0,
    lr_override: float | None = None,
    max_steps_override: int | None = None,
    return_weights: bool = False,
) -> dict:
    """
    Run one arm on Task A. Note (N8 fix): W0 is keyed purely on `seed` (independent
    of `delta`) so every Delta condition on a seed shares the exact same initial body W0.
    """
    tr = dataset_a["train"]
    ho = dataset_a["heldout"]
    n_tr = len(tr["cue_ids"])
    delta_val = int(dataset_a["delta"])

    rng_init = np.random.default_rng(seed * 50021 + 7)
    W0 = init_reciprocal_weights(rng_init)
    rng_act = np.random.default_rng(seed * 50021 + delta_val * 131 + 19)
    u_act = rng_act.uniform(0.0, 1.0, size=n_tr)
    n_dist = max(tr["distractors"].shape[1], 1)
    rng_dist_act = np.random.default_rng(seed * 50021 + delta_val * 131 + 37)
    u_dist = rng_dist_act.uniform(0.0, 1.0, size=(n_tr, n_dist))

    lr_use = float(cfg["lr"]) if lr_override is None else float(lr_override)

    if arm == "BPTT_Ref":
        rng_bptt = np.random.default_rng(seed * 50021 + 29)
        Wxh0, Whh0, bh0, Wha0, Whv0 = init_bptt_params(rng_bptt)
        ho_acc, tr_tail, upd_norm = _run_bptt_task_a_nb(
            Wxh0, Whh0, bh0, Wha0, Whv0,
            tr["cue_phases"], tr["targets"], tr["distractors"], u_act,
            ho["cue_phases"], ho["targets"],
            lr_use, float(cfg["val_coef"]), float(cfg["grad_clip"]),
        )
        return {
            "arm": arm,
            "delta": delta_val,
            "ho_acc": float(ho_acc),
            "tr_last100_acc": float(tr_tail),
            "mean_upd_norm": float(upd_norm),
            "nonconv_count": 0,
            "total_settles": 0,
            "nonconv_rate": 0.0,
            "branch_guard_skips": 0,
            "max_nudge_disp_rad": 0.0,
        }

    arm_map = {
        "EP_Elig": 0,
        "EP_SR": 1,
        "EP_NoElig": 2,
        "EP_LaggedElig": 3,
        "EP_Elig_TraceZero": 4,
        "EP_Elig_Kappa": 4,
        "EP_NoElig_a0": 5,
        "EP_Elig_Ungated": 6,
    }
    _require(arm in arm_map, f"Unknown arm: {arm}")
    k_val = 0.0 if arm == "EP_Elig_TraceZero" else float(kappa_mid)
    m_steps = PROD_MAX_STEPS if max_steps_override is None else int(max_steps_override)
    ho_acc, tr_tail, upd_norm, nonconv, total_settles, branch_skips, max_disp, W_fin = _run_ep_task_a_nb(
        W0, arm_map[arm], delta_val, k_val,
        tr["cue_phases"], tr["targets"], tr["distractors"], u_act, u_dist,
        ho["cue_phases"], ho["targets"],
        ACTION_CODES, PAIR_I, PAIR_J,
        lr_use, float(cfg["gamma_e"]), float(cfg["t_act"]),
        float(cfg.get("alpha_sr_m", 0.14)), float(cfg.get("alpha_sr_r", 0.14)),
        PROD_BETA, PROD_TOL, m_steps, W_MAX,
    )
    out = {
        "arm": arm,
        "delta": delta_val,
        "kappa_mid": k_val,
        "lr_used": lr_use,
        "ho_acc": float(ho_acc),
        "tr_last100_acc": float(tr_tail),
        "mean_upd_norm": float(upd_norm),
        "nonconv_count": int(nonconv),
        "total_settles": int(total_settles),
        "nonconv_rate": float(nonconv / max(total_settles, 1)),
        "branch_guard_skips": int(branch_skips),
        "max_nudge_disp_rad": float(max_disp),
    }
    if return_weights:
        out["_W_final"] = W_fin
    return out


def run_arm_task_b(
    arm: str,
    dataset_b: dict,
    seed: int,
    cfg: dict,
    max_steps_override: int | None = None,
    return_state: bool = False,
) -> dict:
    """Run one arm on Task B (2-hop) with matched initialization and action draws."""
    tr = dataset_b["train"]
    ho = dataset_b["heldout"]
    cb = dataset_b["codebooks"]
    n_tr = len(tr["x0"])

    rng_init = np.random.default_rng(seed * 60013 + 41)
    W0 = init_reciprocal_weights(rng_init)
    rng_act = np.random.default_rng(seed * 60013 + 53)
    u1 = rng_act.uniform(0.0, 1.0, size=n_tr)
    u2 = rng_act.uniform(0.0, 1.0, size=n_tr)

    if arm == "BPTT_Ref":
        rng_bptt = np.random.default_rng(seed * 60013 + 67)
        Wxh0, Whh0, bh0, Wha0, Whv0 = init_bptt_params(rng_bptt)
        j_acc, h1_acc, h2_acc, tr_tail, upd_norm = _run_bptt_task_b_nb(
            Wxh0, Whh0, bh0, Wha0, Whv0,
            tr["x0"], tr["x1"], tr["hop1_phases"], tr["hop2_noise"],
            tr["dist1"], tr["dist2"], u1, u2,
            ho["x0"], ho["x1"], ho["hop1_phases"], ho["hop2_noise"], ho["dist1"],
            cb["hop2_protos"], cb["transition_table"], cb["hop2_targets"],
            float(cfg["lr"]), float(cfg["val_coef"]), float(cfg["grad_clip"]),
        )
        return {
            "arm": arm,
            "joint_acc": float(j_acc),
            "hop1_viable_acc": float(h1_acc),
            "hop2_cond_acc": float(h2_acc),
            "tr_last100_acc": float(tr_tail),
            "mean_upd_norm": float(upd_norm),
            "nonconv_count": 0,
            "total_settles": 0,
            "nonconv_rate": 0.0,
            "branch_guard_skips": 0,
            "max_nudge_disp_rad": 0.0,
        }

    arm_map = {
        "EP_Elig": 0,
        "EP_SR": 1,
        "EP_NoElig": 2,
        "EP_LaggedElig": 3,
        "EP_TD_noSR": 4,
        "EP_SR_LaggedCritic": 5,
    }
    _require(arm in arm_map, f"Unknown arm for Task B: {arm}")
    m_steps = PROD_MAX_STEPS if max_steps_override is None else int(max_steps_override)
    (
        j_acc, h1_acc, h2_acc, tr_tail, sr_mse, upd_norm,
        nonconv, total_settles, branch_skips, max_disp,
        W_fin, M_sr, w_r, w_mf, w_mf_q, min_visits
    ) = _run_ep_task_b_nb(
        W0, arm_map[arm],
        tr["x0"], tr["x1"], tr["hop1_phases"], tr["hop2_noise"],
        tr["dist1"], tr["dist2"], u1, u2,
        ho["x0"], ho["x1"], ho["hop1_phases"], ho["hop2_noise"], ho["dist1"],
        cb["hop2_protos"], cb["transition_table"], cb["hop2_targets"],
        ACTION_CODES, PAIR_I, PAIR_J,
        float(cfg["lr"]), float(cfg["gamma_e"]), float(cfg["t_act"]),
        float(cfg.get("gamma_sr", 0.95)),
        float(cfg.get("alpha_sr_m", 0.14)),
        float(cfg.get("alpha_sr_r", 0.14)),
        PROD_BETA, PROD_TOL, m_steps, W_MAX,
    )
    out = {
        "arm": arm,
        "joint_acc": float(j_acc),
        "hop1_viable_acc": float(h1_acc),
        "hop2_cond_acc": float(h2_acc),
        "tr_last100_acc": float(tr_tail),
        "mean_upd_norm": float(upd_norm),
        "nonconv_count": int(nonconv),
        "total_settles": int(total_settles),
        "nonconv_rate": float(nonconv / max(total_settles, 1)),
        "branch_guard_skips": int(branch_skips),
        "max_nudge_disp_rad": float(max_disp),
        "min_x0_u1_visits": int(min_visits),
    }
    if arm == "EP_SR":
        out["sr_pred_mse_tail"] = float(sr_mse)
    if return_state:
        out["_state"] = {
            "W_final": W_fin,
            "M_sr": M_sr,
            "w_r": w_r,
            "w_mf": w_mf,
            "w_mf_q": w_mf_q,
        }
    return out

"""Living 16-node multi-pathway coupled-oscillator lattice (K4 Core + 3 K4 Modules).

Pure canonical physics:
- Phases follow S^1 CliffordMotherPrimitive Kuramoto dynamics with zero external oracle.
- All 27 edges (3 hub bridges + 18 module internal + 6 core internal) evolve under living
  bulk CliffordCLR integrated strictly in log-coupling space (l = log K):
    dl/dt = eta * (c * (R0(K)/K) - 2/r),  K = exp(l) > 0,
  eliminating artificial coupling floors down to K ~ 1e-300 while matching exact
  exponential decay dl/dt = -2*eta/r.
- Hub contact shares g_m = eps/3 + (1 - eps) * x_m conserve sum(g_m) = 1 via the
  variational simplex-CLR replicator flow descending
    F = sum_m [U_r(K_m) - g_m K_m cos(dphi_m)] + tau * sum_m x_m log(x_m),
  proved in Tools/ProspectiveCapacity.lean (`hubFreeEnergy_deriv_nonpos`).
- Causal routing interventions preserve linearized stability and reciprocal restoring:
    * `rival_swap`: physically cross-wires the two non-incumbent downstream 2-hop modules
      S_{r1} <-> S_{r2} onto interfaces u_{r2}, u_{r1} (exact reciprocal restoring `-4K`).
    * `rival_sign_sham`: negates ONLY the hidden 2-hop detuning signs of the two rival
      modules S_{r1}, S_{r2} (exact reciprocal restoring `-4K`, matched detuning magnitudes,
      preserves consonant vs. frustrated rival identity).
    * `no_outgoing`: suppresses ONLY hub->u_m phase torque (distinguishes remote phase-
      mediated steering from an outgoing-perturbation-dependent echo).
"""
from __future__ import annotations

import importlib.util
from pathlib import Path
import sys
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import i0e, i1e

ROOT = Path(__file__).resolve().parents[1]
METRIC_PATH = ROOT / "experiments/lm_core/nursery_gate_v0/v03/canon_metrics.py"
_spec = importlib.util.spec_from_file_location("wave_probing_canon_metrics", METRIC_PATH)
cm = importlib.util.module_from_spec(_spec)
sys.modules[_spec.name] = cm
_spec.loader.exec_module(cm)

# Fixed 16-node topology:
#   Nodes 0..3: K4 Coherent Core (hub port at node 0)
#   Branch m in {0, 1, 2}: nodes (4+4m, 5+4m, 6+4m, 7+4m) = (u_m, v_m, a_m, b_m) forming K4
# Edges (27 total):
#   0..2:   3 hub bridges (0, u_m)
#   3..20: 18 branch internal edges (6 per K4 module; first 3 of each are u_m-to-{v_m,a_m,b_m})
#   21..26: 6 core internal edges
N_NODES = 16
N_BRANCHES = 3


def _build_edges():
    bridges = [(0, 4 + 4 * m) for m in range(N_BRANCHES)]
    branch_edges = []
    u_inc_indices = []  # edge indices of (u_m, v_m), (u_m, a_m), (u_m, b_m)
    for m in range(N_BRANCHES):
        u, v, a, b = 4 + 4 * m, 5 + 4 * m, 6 + 4 * m, 7 + 4 * m
        start = len(bridges) + len(branch_edges)
        branch_edges.extend([(u, v), (u, a), (u, b), (v, a), (v, b), (a, b)])
        u_inc_indices.append((start, start + 1, start + 2))
    core_edges = [(i, j) for i in range(4) for j in range(i + 1, 4)]
    all_edges = bridges + branch_edges + core_edges
    return all_edges, u_inc_indices


EDGES, U_INC_IDX = _build_edges()
N_EDGES = len(EDGES)  # 27
SRC = np.array([e[0] for e in EDGES], dtype=np.int64)
DST = np.array([e[1] for e in EDGES], dtype=np.int64)
U_NODES = np.array([4 + 4 * m for m in range(N_BRANCHES)], dtype=np.int64)


def _make_incidence(src_arr: np.ndarray, dst_arr: np.ndarray, no_outgoing: bool = False) -> np.ndarray:
    inc = np.zeros((N_NODES, N_EDGES), dtype=np.float64)
    for e_idx in range(N_EDGES):
        i, j = int(src_arr[e_idx]), int(dst_arr[e_idx])
        inc[i, e_idx] = 1.0
        inc[j, e_idx] = 0.0 if (no_outgoing and e_idx < N_BRANCHES) else -1.0
    return inc


INC_FULL = _make_incidence(SRC, DST, no_outgoing=False)
INC_NO_OUTGOING = _make_incidence(SRC, DST, no_outgoing=True)

# Precompute physically cross-wired (SRC, DST, INC) tables for each incumbent in {0, 1, 2}.
# When incumbent = inc, rivals are r1 = (inc+1)%3 and r2 = (inc+2)%3.
# Cross-wiring connects u_{r1} reciprocally to {v_{r2}, a_{r2}, b_{r2}} and
# u_{r2} reciprocally to {v_{r1}, a_{r1}, b_{r1}} on the 6 interface-to-interior edges,
# leaving bridges (0..2), interior triangles (v,a,b), core (21..26), and incumbent untouched.
SWAP_TABLES = {}
for _inc in range(N_BRANCHES):
    _r1, _r2 = (_inc + 1) % N_BRANCHES, (_inc + 2) % N_BRANCHES
    _src = SRC.copy()
    _dst = DST.copy()
    for _e1 in U_INC_IDX[_r1]:
        _src[_e1] = U_NODES[_r2]  # (u_{r2}, {v_{r1}, a_{r1}, b_{r1}})
    for _e2 in U_INC_IDX[_r2]:
        _src[_e2] = U_NODES[_r1]  # (u_{r1}, {v_{r2}, a_{r2}, b_{r2}})
    SWAP_TABLES[_inc] = (_src, _dst, _make_incidence(_src, _dst, no_outgoing=False))

# Default canonical physical parameters (fixed before panel execution)
ETA = 0.5
ETA_INT = 0.5
R_INT = 24.0
GAMMA = 0.5
TAU = 0.30
POWER_P = 2.0  # Robustness comparison exponent (above p_crit ~ 1.913 at r=24, eps=0.6)
LOG_K_MIN = -650.0  # exp(-650) ~ 5e-283: strictly positive, avoids float underflow without biasing decay
LOG_K_MAX = 50.0
X_MIN = 1e-300


def R0(k: np.ndarray) -> np.ndarray:
    """Canonical Bessel ratio I_1(K) / I_0(K) via exponentially scaled functions."""
    return i1e(k) / i0e(k)


def R0_over_K(k: np.ndarray) -> np.ndarray:
    """Smooth, underflow-free evaluation of R_0(K)/K for all K > 0.
    Uses exact small-K Taylor expansion 1/2 - K^2/16 + K^4/96 for K < 1e-4 (error < 1e-22)."""
    k_arr = np.asarray(k, dtype=np.float64)
    small = k_arr < 1e-4
    out = np.empty_like(k_arr)
    if np.any(small):
        ks = k_arr[small]
        ks2 = ks * ks
        out[small] = 0.5 - ks2 / 16.0 + (ks2 * ks2) / 96.0
    if np.any(~small):
        kl = k_arr[~small]
        out[~small] = (i1e(kl) / i0e(kl)) / kl
    return out


def k_equilibrium(r: float, c: float) -> float:
    """Exact positive bulk CLR equilibrium K*(r, c) for c > 4/r, else 0.0."""
    if c <= 4.0 / r:
        return 0.0
    return float(brentq(lambda k: c * float(R0(k)) - 2.0 * k / r, 1e-12, r * c))


def clr_cost_scalar(r: float, k: float) -> float:
    """Exact CLR cost potential U_r(k) = integral_1^k (2u / (r R_0(u))) du."""
    val, _ = quad(lambda u: (2.0 * u) / (r * float(R0(u))), 1.0, float(k), epsabs=1e-11, epsrel=1e-11)
    return float(val)


def make_omega(d_branches: np.ndarray) -> np.ndarray:
    """Construct intrinsic frequencies (B, 16) placing detuning strictly on hidden 2-hop nodes v,a,b.
    Core nodes (0..3) and all 1-hop interface nodes u_m (4,8,12) ALWAYS have omega = 0."""
    d_branches = np.asarray(d_branches, dtype=np.float64)
    om = np.zeros((len(d_branches), N_NODES), dtype=np.float64)
    for m in range(N_BRANCHES):
        om[:, 5 + 4 * m : 8 + 4 * m] = d_branches[:, m : m + 1]
    return om


def apply_rival_sign_sham_omega(omega: np.ndarray, incumbent: np.ndarray) -> np.ndarray:
    """Negate ONLY the hidden 2-hop detuning signs of the two non-incumbent rival modules.
    Preserves exact reciprocal linear stability (-4K) and detuning magnitudes while leaving
    the incumbent and consonant/frustrated rival identity intact."""
    om = omega.copy()
    inc_arr = np.asarray(incumbent, dtype=np.int64)
    for row in range(len(inc_arr)):
        inc = int(inc_arr[row])
        for m in ((inc + 1) % N_BRANCHES, (inc + 2) % N_BRANCHES):
            om[row, 5 + 4 * m : 8 + 4 * m] *= -1.0
    return om


def compute_gates(K_br: np.ndarray, x: np.ndarray, eps: float,
                  gate_mode: str = "variational", forced: int | None = None) -> np.ndarray:
    """Compute conserved unit-sum hub contact gates g (B, 3)."""
    B = K_br.shape[0]
    if forced is not None:
        if forced == -1:  # equal static sharing
            return np.full((B, N_BRANCHES), 1.0 / N_BRANCHES, dtype=np.float64)
        g = np.full((B, N_BRANCHES), eps / N_BRANCHES, dtype=np.float64)
        g[:, forced] += 1.0 - eps
        return g
    if gate_mode == "variational":
        return (eps / N_BRANCHES) + (1.0 - eps) * x
    if gate_mode == "power":
        # Compute normalized K^p stably via log-K
        log_kp = POWER_P * np.log(np.maximum(K_br, np.exp(LOG_K_MIN)))
        log_kp -= np.max(log_kp, axis=1, keepdims=True)
        kp = np.exp(log_kp)
        shares = kp / np.sum(kp, axis=1, keepdims=True)
        return (eps / N_BRANCHES) + (1.0 - eps) * shares
    if gate_mode == "equal":
        return np.full((B, N_BRANCHES), 1.0 / N_BRANCHES, dtype=np.float64)
    raise ValueError(f"unknown gate_mode: {gate_mode}")


def pack_state(phi: np.ndarray, K: np.ndarray, x: np.ndarray) -> np.ndarray:
    """Pack physical state (phi, K, x) into (B, 46) array."""
    return np.concatenate([phi, K, x], axis=1)


def unpack_state(state: np.ndarray):
    phi = state[:, :N_NODES]
    K = state[:, N_NODES : N_NODES + N_EDGES]
    x = state[:, N_NODES + N_EDGES :]
    return phi, K, x


def pack_log_state(phi: np.ndarray, logK: np.ndarray, x: np.ndarray) -> np.ndarray:
    return np.concatenate([phi, logK, x], axis=1)


def state_to_log_state(state: np.ndarray) -> np.ndarray:
    phi, K, x = unpack_state(state)
    return pack_log_state(phi, np.log(np.maximum(K, np.exp(LOG_K_MIN))), x)


def log_state_to_state(log_state: np.ndarray) -> np.ndarray:
    phi, logK, x = unpack_state(log_state)
    return pack_state(phi, np.exp(np.clip(logK, LOG_K_MIN, LOG_K_MAX)), x)


def field_log(
    log_state: np.ndarray,
    omega: np.ndarray,
    r: float,
    eps: float,
    gate_mode: str = "variational",
    freeze_mode: str = "none",
    route_mode: str = "intact",
    incumbent: np.ndarray | None = None,
    forced: int | None = None,
    r_int: float = R_INT,
    tau: float = TAU,
    eta: float = ETA,
    eta_int: float = ETA_INT,
    gamma: float = GAMMA,
) -> np.ndarray:
    """Vectorized time derivative in log-coupling coordinates (phi(16), logK(27), x(3)).

    Exact canonical equations:
      dphi_i = omega_i + sum_j W_ij sin(phi_j - phi_i)
      d(log K_e) = eta * (c_e * (R0(K_e) / K_e) - 2 / r)
      dx_m = gamma * x_m * (s_m - sum_j x_j s_j)
    """
    phi, logK, x = unpack_state(log_state)
    K = np.exp(np.clip(logK, LOG_K_MIN, LOG_K_MAX))
    x_safe = np.maximum(x, X_MIN)
    x_safe = x_safe / np.sum(x_safe, axis=1, keepdims=True)

    g = compute_gates(K[:, :N_BRANCHES], x_safe, eps, gate_mode=gate_mode, forced=forced)
    w = K.copy()
    w[:, :N_BRANCHES] *= g

    om_eff = omega
    if route_mode == "rival_sign_sham":
        if incumbent is None:
            raise ValueError("incumbent required for rival_sign_sham")
        om_eff = apply_rival_sign_sham_omega(omega, incumbent)

    if route_mode == "rival_swap":
        if incumbent is None:
            raise ValueError("incumbent required for rival_swap")
        inc_arr = np.asarray(incumbent, dtype=np.int64)
        dphi = np.empty_like(phi)
        cos_d = np.empty_like(K)
        for inc_val in (0, 1, 2):
            mask = inc_arr == inc_val
            if not np.any(mask):
                continue
            src_s, dst_s, inc_s = SWAP_TABLES[inc_val]
            diff_m = phi[mask][:, dst_s] - phi[mask][:, src_s]
            cos_d[mask] = np.cos(diff_m)
            et_m = w[mask] * np.sin(diff_m)
            dphi[mask] = om_eff[mask] + et_m @ inc_s.T
    else:
        diff = phi[:, DST] - phi[:, SRC]
        cos_d = np.cos(diff)
        edge_torque = w * np.sin(diff)
        inc_mat = INC_NO_OUTGOING if route_mode == "no_outgoing" else INC_FULL
        dphi = om_eff + edge_torque @ inc_mat.T

    # Living CliffordCLR in exact log-space: d(log K)/dt = eta * (c * R0(K)/K - 2/r)
    dlogK = np.zeros_like(logK)
    if freeze_mode != "all":
        r0k = R0_over_K(K)
        if freeze_mode != "bridge":
            dlogK[:, :N_BRANCHES] = eta * (g * cos_d[:, :N_BRANCHES] * r0k[:, :N_BRANCHES] - 2.0 / r)
        dlogK[:, N_BRANCHES:] = eta_int * (cos_d[:, N_BRANCHES:] * r0k[:, N_BRANCHES:] - 2.0 / r_int)

    # Variational simplex replicator flow on x
    if gate_mode == "variational" and forced is None:
        scores = (1.0 - eps) * K[:, :N_BRANCHES] * cos_d[:, :N_BRANCHES] - tau * np.log(x_safe)
        sbar = np.sum(x_safe * scores, axis=1, keepdims=True)
        dx = gamma * x_safe * (scores - sbar)
    else:
        dx = np.zeros_like(x_safe)

    return pack_log_state(dphi, dlogK, dx)


def field(state: np.ndarray, **kwargs) -> np.ndarray:
    """Convenience derivative in linear (phi, K, x) coordinates (exact dK = K * dlogK)."""
    log_s = state_to_log_state(state)
    dlog = field_log(log_s, **kwargs)
    dphi, dlogK, dx = unpack_state(dlog)
    K = np.exp(np.clip(log_s[:, N_NODES : N_NODES + N_EDGES], LOG_K_MIN, LOG_K_MAX))
    return pack_state(dphi, K * dlogK, dx)


def midpoint_step_log(log_state: np.ndarray, dt: float, **kwargs) -> np.ndarray:
    """Explicit RK2 midpoint step in (phi, logK, x) coordinates."""
    d1 = field_log(log_state, **kwargs)
    mid = log_state + 0.5 * dt * d1
    mid[:, N_NODES : N_NODES + N_EDGES] = np.clip(mid[:, N_NODES : N_NODES + N_EDGES], LOG_K_MIN, LOG_K_MAX)
    xm = np.maximum(mid[:, N_NODES + N_EDGES :], X_MIN)
    mid[:, N_NODES + N_EDGES :] = xm / np.sum(xm, axis=1, keepdims=True)

    d2 = field_log(mid, **kwargs)
    nxt = log_state + dt * d2
    nxt[:, N_NODES : N_NODES + N_EDGES] = np.clip(nxt[:, N_NODES : N_NODES + N_EDGES], LOG_K_MIN, LOG_K_MAX)
    xn = np.maximum(nxt[:, N_NODES + N_EDGES :], X_MIN)
    nxt[:, N_NODES + N_EDGES :] = xn / np.sum(xn, axis=1, keepdims=True)
    return nxt


def classify_stability_window(
    window_states: np.ndarray,
    eps: float,
    gate_mode: str = "variational",
    forced: int | None = None,
) -> tuple[np.ndarray, np.ndarray]:
    """Classify stability over a sequence of states of shape (B, W, 46) sampled across the final 10 units.
    Requires the same unique branch w to satisfy g_w K_w >= 1.5 * second_max(g K) and K_w > 1.0
    at every frame in the window."""
    B, W, _ = window_states.shape
    stab_winner = None
    stab_intact = np.ones(B, dtype=bool)
    rows = np.arange(B)
    for t_idx in range(W):
        _, K_c, x_c = unpack_state(window_states[:, t_idx, :])
        g_c = compute_gates(K_c[:, :N_BRANCHES], x_c, eps, gate_mode=gate_mode, forced=forced)
        eff = g_c * K_c[:, :N_BRANCHES]
        top = np.argmax(eff, axis=1)
        part = np.sort(eff, axis=1)
        clear = (part[:, -1] >= 1.5 * np.maximum(part[:, -2], 1e-300)) & (K_c[rows, top] > 1.0)
        if stab_winner is None:
            stab_winner = top.copy()
        stab_intact &= clear & (top == stab_winner)
    winner = np.where(stab_intact, stab_winner, -1)
    return stab_intact, winner


def simulate(
    start: np.ndarray,
    omega_prep: np.ndarray,
    omega_post: np.ndarray | None,
    r: float,
    eps: float,
    t_flip: float,
    t_end: float,
    dt: float = 0.025,
    sample_times: tuple[float, ...] = (),
    gate_mode: str = "variational",
    freeze_mode: str = "none",
    freeze_after_flip: bool = False,
    route_mode: str = "intact",
    incumbent: np.ndarray | None = None,
    forced_after_flip: int | None = None,
    forced_always: int | None = None,
    r_int: float = R_INT,
    tau: float = TAU,
) -> dict:
    """Integrate a batch of trajectories from t=0 to t_end in exact log-K coordinates."""
    ticks = int(round(1.0 / dt))
    if abs(ticks * dt - 1.0) > 1e-12:
        raise ValueError(f"1/dt must be an integer, got dt={dt}")
    n_steps = int(round(t_end * ticks))
    flip_step = int(round(t_flip * ticks))
    save_steps = {int(round(t * ticks)): float(t) for t in sample_times}
    save_steps[0] = 0.0
    save_steps[n_steps] = float(t_end)

    ls = state_to_log_state(np.array(start, dtype=np.float64, copy=True))
    saved = {0.0: log_state_to_state(ls)}

    # Stability window: final 10 time units sampled every 0.5 time units (21 frames inclusive),
    # identical between midpoint and DOP853 verification!
    stab_steps = set(int(round((t_end - 10.0 + 0.5 * k) * ticks)) for k in range(21) if t_end - 10.0 + 0.5 * k >= 0.0)
    stab_frames = []
    min_logK = float(ls[:, N_NODES : N_NODES + N_EDGES].min())

    if 0 in stab_steps:
        stab_frames.append(log_state_to_state(ls))

    for step in range(n_steps):
        after = step >= flip_step
        om = omega_post if (after and omega_post is not None) else omega_prep
        fmode = freeze_mode if (not freeze_after_flip or after) else "none"
        rmode = route_mode if after else "intact"
        forced = forced_always if forced_always is not None else (forced_after_flip if after else None)
        ls = midpoint_step_log(
            ls, dt,
            omega=om, r=r, eps=eps, gate_mode=gate_mode,
            freeze_mode=fmode, route_mode=rmode, incumbent=incumbent,
            forced=forced, r_int=r_int, tau=tau,
        )
        cur_step = step + 1
        min_logK = min(min_logK, float(ls[:, N_NODES : N_NODES + N_EDGES].min()))
        if cur_step in save_steps or cur_step in stab_steps:
            st_cur = log_state_to_state(ls)
            if cur_step in save_steps:
                saved[save_steps[cur_step]] = st_cur
            if cur_step in stab_steps:
                stab_frames.append(st_cur)

    if not all(np.isfinite(v).all() for v in saved.values()):
        raise ValueError("non-finite state encountered")
    ordered_times = sorted(saved.keys())
    final_forced = forced_always if forced_always is not None else forced_after_flip
    stab_intact, winner = classify_stability_window(
        np.stack(stab_frames, axis=1), eps=eps, gate_mode=gate_mode, forced=final_forced
    )
    return dict(
        times=ordered_times,
        states=np.stack([saved[t] for t in ordered_times], axis=1),
        stable=stab_intact,
        winner=winner,
        min_logK=min_logK,
        dt=dt,
    )


def evaluate_state_metrics(
    state: np.ndarray,
    r: float,
    eps: float,
    gate_mode: str = "variational",
    forced: int | None = None,
    stable: np.ndarray | None = None,
    winner: np.ndarray | None = None,
    committed_branch: np.ndarray | None = None,
    route_mode: str = "intact",
    incumbent: np.ndarray | None = None,
) -> dict:
    """Compute strictly consistent canonical LT-01 Coherence Capital and hub energy metrics.

    Topology-aware: when `route_mode == 'rival_swap'`, builds adjacency/weights and active
    module masks on the actual physically cross-wired graph (`SWAP_TABLES[inc]`) so swapped
    trajectories are evaluated on their true connected modules.

    Reports BOTH:
      1. Common whole-graph metrics (identical definition across every arm):
         C_all_trans, C_all_stored, I_all, B_all_trans, H_bridge.
      2. Commitment-conditioned subgraph capital (`C_committed`, `C_committed_per_K`,
         `I_committed`, `B_committed`): evaluates Core + committed module ONLY when stably
         committed (and matching `forced` when a forced branch is commanded), else strictly 0.0.
      3. Unconditioned top-branch diagnostic (`C_top_branch`): Core + argmax(gK) regardless
         of stability, retained purely as a transparent diagnostic.
    """
    phi, K, x = unpack_state(state)
    B = state.shape[0]
    g = compute_gates(K[:, :N_BRANCHES], x, eps, gate_mode=gate_mode, forced=forced)
    diff_br = phi[:, DST[:N_BRANCHES]] - phi[:, SRC[:N_BRANCHES]]
    cos_br = np.cos(diff_br)
    H_br = np.sum(g * K[:, :N_BRANCHES] * cos_br, axis=1)

    c_comm = np.zeros(B)
    c_comm_per_k = np.zeros(B)
    i_comm = np.zeros(B)
    b_comm = np.zeros(B)
    kbar_comm = np.zeros(B)
    c_top = np.empty(B)
    c_all_t = np.empty(B)
    c_all_s = np.empty(B)
    i_all = np.empty(B)
    b_all_t = np.empty(B)

    top_idx = np.argmax(g * K[:, :N_BRANCHES], axis=1)
    ones = np.ones(N_NODES, dtype=np.float64)
    inc_arr = np.asarray(incumbent, dtype=np.int64) if incumbent is not None else None

    def _module_mask(branch_idx: int, row_i: int) -> np.ndarray:
        mask = np.zeros(N_NODES, dtype=bool)
        mask[:4] = True
        mask[U_NODES[branch_idx]] = True
        # Interior nodes {v, a, b} wired to interface u_{branch_idx}
        int_branch = branch_idx
        if route_mode == "rival_swap" and inc_arr is not None:
            inc_v = int(inc_arr[row_i])
            r1, r2 = (inc_v + 1) % N_BRANCHES, (inc_v + 2) % N_BRANCHES
            if branch_idx == r1:
                int_branch = r2
            elif branch_idx == r2:
                int_branch = r1
        mask[5 + 4 * int_branch : 8 + 4 * int_branch] = True
        return mask

    for row in range(B):
        W_t = np.zeros((N_NODES, N_NODES), dtype=np.float64)
        W_s = np.zeros((N_NODES, N_NODES), dtype=np.float64)
        w_row = K[row].copy()
        w_row[:N_BRANCHES] *= g[row]
        if route_mode == "rival_swap" and inc_arr is not None:
            src_row, dst_row, _ = SWAP_TABLES[int(inc_arr[row])]
        else:
            src_row, dst_row = SRC, DST
        for eidx in range(N_EDGES):
            i, j = int(src_row[eidx]), int(dst_row[eidx])
            W_t[i, j] = W_t[j, i] = w_row[eidx]
            W_s[i, j] = W_s[j, i] = K[row, eidx]
        adj = W_s > 0.0
        m_all_t = cm.compute_all_canon_metrics(phi[row], ones, W_t, adj)
        m_all_s = cm.compute_all_canon_metrics(phi[row], ones, W_s, adj)
        c_all_t[row] = m_all_t.C
        c_all_s[row] = m_all_s.C
        i_all[row] = m_all_t.I_phase
        b_all_t[row] = m_all_t.B_fb

        # Diagnostic unconditioned top-branch subgraph
        t_win = int(top_idx[row])
        mask_top = _module_mask(t_win, row)
        m_top = cm.compute_all_canon_metrics(phi[row], ones, W_t, adj, active_mask=mask_top)
        c_top[row] = m_top.C

        # Commitment-conditioned branch: strictly requires stable commitment (0.0 if unsettled!)
        c_branch = -1
        if committed_branch is not None:
            c_branch = int(committed_branch[row])
        elif stable is not None and winner is not None:
            if bool(stable[row]):
                w_val = int(winner[row])
                if forced is None:
                    c_branch = w_val
                elif forced >= 0 and w_val == int(forced):
                    c_branch = w_val
        elif forced is not None and forced >= 0:
            c_branch = int(forced)

        if c_branch >= 0:
            if c_branch == t_win:
                m_c = m_top
            else:
                mask_c = _module_mask(c_branch, row)
                m_c = cm.compute_all_canon_metrics(phi[row], ones, W_t, adj, active_mask=mask_c)
            c_comm[row] = m_c.C
            c_comm_per_k[row] = m_c.C / max(m_c.K_bar, 1e-12)
            i_comm[row] = m_c.I_phase
            b_comm[row] = m_c.B_fb
            kbar_comm[row] = m_c.K_bar

    return dict(
        C_committed=c_comm,
        C_committed_per_K=c_comm_per_k,
        I_committed=i_comm,
        B_committed=b_comm,
        Kbar_committed=kbar_comm,
        C_top_branch=c_top,
        C_all_trans=c_all_t,
        C_all_stored=c_all_s,
        I_all=i_all,
        B_all_trans=b_all_t,
        H_bridge=H_br,
        K_bridges=K[:, :N_BRANCHES],
        gates=g,
        cos_bridges=cos_br,
        top_idx=top_idx,
    )


def hub_free_energy_batch(state: np.ndarray, r: float, eps: float, tau: float = TAU) -> np.ndarray:
    """Exact variational hub free energy F_hub (ProspectiveCapacity.hubFreeEnergy) for a batch."""
    phi, K, x = unpack_state(state)
    g = compute_gates(K[:, :N_BRANCHES], x, eps, gate_mode="variational")
    cos_br = np.cos(phi[:, DST[:N_BRANCHES]] - phi[:, SRC[:N_BRANCHES]])
    out = np.empty(state.shape[0], dtype=np.float64)
    for row in range(state.shape[0]):
        total = 0.0
        for m in range(N_BRANCHES):
            km = float(K[row, m])
            xm = float(max(x[row, m], X_MIN))
            total += clr_cost_scalar(r, km) - float(g[row, m]) * km * float(cos_br[row, m]) + tau * xm * np.log(xm)
        out[row] = total
    return out

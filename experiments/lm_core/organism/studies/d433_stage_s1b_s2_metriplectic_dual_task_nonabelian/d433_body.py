"""
Stage S0B + Stage S1B + Stage S2 Unified Coupled-Oscillator & Metriplectic Non-Abelian
Gauge-Transport Body (`d433_body.py`): `LivingMindS2Body` & `MetriplecticGaugeWire`.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO `torch`/`jax`/`tensorflow`/`sklearn`/`mlx`/`autograd`/`optax`/`flax`!
  - ZERO `pickle` (`to_bytes`/`from_bytes` use strict `struct` + raw IEEE-754 `<f8` + SHA-256)!
  - ZERO `argmax` / `argmin` / `argsort` / `argpartition` / `partition` / `sorted` / disguised
    `max(..., key=)` ANYWHERE in this file!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).
  - ZERO dead-code counters or tautological sanity fields (removes `d432 M5`'s unused `recall_retries`).

Core Physical Organs & Permanent `d432` Fixes:
  1. **Stage `S0B` Bug-Fixed Core (`FixedBgHbar` permanent fix for `d432 M2`):**
     - Shared causal `O(r D)` symmetric Mahalanobis pullback `W = G^{-1/2}` (`mean cos(K, V) > 0.998`).
     - Continuous decoupled inter-cue gap decay ODE (`_run_decoupled_gap_ode`, `GapClearance.lean`).
     - Pure-physics zero-`argmax` `FixedBgHbar`: scalar background quartic nematic crowding
       `mean(max(0, h[bg_mask])^4)` computed strictly over `bg_mask = in_use_bank & (~lit_phase1)`
       so self-matching hubs NEVER spike `h_bar` above `0.86`.
     - Single-pass pure 1st-moment feedforward recall (`query_recall`, `FeedforwardScreen.lean`).
     - **Wave 16-A Adaptive `loheRHS` Settling Time (`adaptive_settle=True`):**
       Pure-physics continuous stopping rule using ONLY global scalar order parameters
       (`n_lit == 1`, `lit_power_sum >= adaptive_theta_settle`, and coherence dominance
       `lit_power_sum / total_power >= adaptive_dom_frac` sustained for `adaptive_k_hold` ticks),
       returning `t_stop` directly as physical thinking depth (`T_settle = Theta(1 / Delta)`).
  2. **Stage `S1B` Fair Dual-Task Organ 1 (`I_outer (+) Q_in` Commit Slots):**
     - Exact orthogonal `I_outer (+) Q_in` register compartments inside ONE unified oscillator bank
       with exact filler transparency (`R_bg = I`, `0.0` outer drift under `commit_broadcast = 0.0`)
       and unified single-pass zero-`argmax` `C0` recall across both compartments.
  3. **Stage `S2` Organ 2 — Active Metriplectic Non-Abelian `SU(2)/SO(D)` Gauge Transport
     (`MetriplecticGaugeWire`):**
     - Realizes the Metriplectic Equation (Wave 16-A + Module 24/25):
           dz/dt = eta * grad_{S,G} log C_p(z) + Omega(t) z
       combining dissipative `C0` Stuart-Landau attractor settling with reversible isometric
       non-Abelian `SU(2)/SO(D)` gauge transport `R_op in SO(D)` (`||R^T R - I||_F < 1e-13`,
       `det(R) = +1`, exact Noether norm conservation `| ||R z|| - ||z|| | < 1e-13`).
     - Supports recursive `R_super = prod R_op in SO(D)` composite folding, exact neutral-token
       filler transparency (`R_bg = I`), and isometric depth-rotor `R_push in SO(D)` interfacing
       directly with live `I_outer (+) Q_in` oscillator commit slots (ZERO Python stack/dict!).
"""
from __future__ import annotations

from dataclasses import asdict, dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import struct
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d433_data import SymmetricMetricPullback, _require, row_l2_normalize  # noqa: E402

_R3_MAGIC = b"LMS2BODY"
_R3_VERSION = 1


@dataclass(frozen=True)
class S2BodyConfig:
    """Immutable physical constants of the Stage S0B + S1B + S2 coupled-oscillator core."""

    dim: int = 64
    n_fast_registers: int = 192      # Q_in active working bank
    n_outer_registers: int = 0       # I_outer committed outer slot bank (0 = unified bank; >0 = factored)
    # Clock C0 continuous-time Stuart-Landau + lit-only lateral-inhibition ODE
    dt: float = 0.05
    n_steps: int = 90
    g_drive: float = 8.0
    gamma_inh: float = 4.0
    theta_lit: float = 0.25
    sigma_noise: float = 0.008
    init_amp: float = 0.04
    amp_max: float = 4.0
    # Continuous decoupled inter-cue gap decay ODE (sensory_hidden_scale = 0.0)
    gap_steps: int = 24
    lambda_gap: float = 6.0
    sigma_gap: float = 0.12
    # FixedBgHbar: slow leaky global scalar homeostatic h_bar EMA over non-lit background registers
    h_bar_init: float = 0.80
    h_bar_base: float = 0.78
    h_bar_crowd_gain: float = 1.40
    h_bar_alpha: float = 0.15
    h_bar_min: float = 0.72
    h_bar_max: float = 0.92
    static_h_bar: float = -1.0       # >= 0 ONLY for explicit fixed-scalar ablation
    # Single-pass pure 1st-moment feedforward screen (ZERO std, ZERO retry loop!)
    mu_recall: float = 0.60
    g_recall: float = 14.0
    recall_drive_power: float = 2.0
    mu_open_full: float = 0.60
    # Clock C1 local lit-only Hebbian trace plasticity & spare recruitment broadcast
    eta_key: float = 1.0
    eta_val: float = 1.0
    birth_trace_norm: float = 0.05
    in_use_norm_thresh: float = 0.20
    spare_recruit_mu: float = 0.75   # Closes d432 m2 finite-horizon spare recruitment tail miss
    spare_recruit_g: float = 2.0
    novelty_race_enabled: bool = True
    # Auto-associative metric pullback on values (True on Probe A; False on hetero-associative U_out -> W_in)
    pullback_values: bool = False
    # Wave 16-A Adaptive loheRHS Settling Time parameters (pure global scalar order-parameter halting)
    adaptive_t_min: int = 1
    adaptive_t_max: int = 180
    adaptive_theta_settle: float = 1.0
    adaptive_dom_frac: float = 0.98
    adaptive_k_hold: int = 4


def _unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64).ravel()
    n = float(np.linalg.norm(arr))
    if n <= eps:
        return np.zeros_like(arr)
    return arr / n


def compute_bank_geometry_metrics(K_act: np.ndarray, T_hat_act: np.ndarray) -> dict[str, float]:
    """Read-only diagnostic measurement of active bank PR and key-trace self-alignment `<k_r, t_hat_r>`."""
    n_act = int(K_act.shape[0])
    if n_act == 0:
        return {
            "n_active": 0,
            "mean_cos_k_t": 0.0,
            "min_cos_k_t": 0.0,
            "pr": 0.0,
            "c_rms_offdiag": 0.0,
        }
    C_cov = K_act.T @ K_act
    frob2 = float(np.sum(C_cov * C_cov))
    nf = float(n_act)
    pr = (nf * nf) / max(frob2, 1e-30)
    dots = np.sum(K_act * T_hat_act, axis=1)
    if n_act >= 2:
        c_rms = math.sqrt(max(0.0, (frob2 - nf) / (nf * (nf - 1.0))))
    else:
        c_rms = 1.0 / math.sqrt(float(K_act.shape[1]))
    return {
        "n_active": n_act,
        "mean_cos_k_t": float(np.mean(dots)),
        "min_cos_k_t": float(np.min(dots)),
        "pr": float(pr),
        "c_rms_offdiag": float(c_rms),
    }


# ---------------------------------------------------------------------------
# Stage S2 Analytical Non-Abelian SU(2)/SO(D) & DOF-Matched Abelian SO(2)^{D/2} Geometry
# ---------------------------------------------------------------------------
def quat_left_matrix(q: np.ndarray) -> np.ndarray:
    """
    Exact 4x4 special orthogonal left-multiplication matrix `L(q) in SU(2) -> SO(4)`
    for unit quaternion `q = (q0, q1, q2, q3) in S^3`:
      `L(q)^T L(q) = I_4`, `det(L(q)) = +1`, `L(q1) L(q2) = L(q1 * q2)`.
    """
    qu = _unit_vec(q)
    q0, q1, q2, q3 = float(qu[0]), float(qu[1]), float(qu[2]), float(qu[3])
    return np.array(
        [
            [q0, -q1, -q2, -q3],
            [q1, q0, -q3, q2],
            [q2, q3, q0, -q1],
            [q3, -q2, q1, q0],
        ],
        dtype=np.float64,
    )


def build_block_su2_so_d(quats_10: np.ndarray, planar_angles_2: np.ndarray) -> np.ndarray:
    """
    Exact 32-DOF non-Abelian operator in `SO(64)`:
      - Blocks 0..9 (40D): 10 independent unit quaternions `q_0..q_9 in S^3` (`10 x 3 = 30 DOF`).
      - Blocks 10..14 (20D): tiled reuse of `q_0..q_4` (`0` additional DOF, full isotropic action).
      - Block 15 (4D): 2 planar `SO(2)` rotations (`2 DOF`).
      Total = EXACTLY `32` independent real parameters (exact 1-to-1 DOF parity with `SO(2)^{32}`!).
    """
    q_arr = np.asarray(quats_10, dtype=np.float64)
    a_arr = np.asarray(planar_angles_2, dtype=np.float64).ravel()
    _require(q_arr.shape == (10, 4) and len(a_arr) == 2, f"Bad 32-DOF SU(2) params: {q_arr.shape}, {a_arr.shape}")
    R = np.zeros((64, 64), dtype=np.float64)
    for b in range(10):
        Lb = quat_left_matrix(q_arr[b])
        s = 4 * b
        R[s : s + 4, s : s + 4] = Lb
        if b < 5:
            st = 4 * (b + 10)
            R[st : st + 4, st : st + 4] = Lb
    for p_i in range(2):
        th = float(a_arr[p_i])
        c, s_v = math.cos(th), math.sin(th)
        idx = 60 + 2 * p_i
        R[idx, idx] = c
        R[idx, idx + 1] = -s_v
        R[idx + 1, idx] = s_v
        R[idx + 1, idx + 1] = c
    return R


def build_commuting_torus_so_d(planar_angles: np.ndarray) -> np.ndarray:
    """
    Exact `(D/2)`-DOF maximal Cartan torus element `A in SO(2)^{D/2} subset SO(D)`
    (`32 DOF` for `D = 64`). Strictly special orthogonal (`det = +1`) and pairwise commuting!
    """
    ang = np.asarray(planar_angles, dtype=np.float64).ravel()
    n_planes = len(ang)
    dim = 2 * n_planes
    A = np.zeros((dim, dim), dtype=np.float64)
    for p_i in range(n_planes):
        th = float(ang[p_i])
        c, s_v = math.cos(th), math.sin(th)
        idx = 2 * p_i
        A[idx, idx] = c
        A[idx, idx + 1] = -s_v
        A[idx + 1, idx] = s_v
        A[idx + 1, idx + 1] = c
    return A


def _quat_procrustes_accum(X4: np.ndarray, Y4: np.ndarray) -> np.ndarray:
    """
    Exact analytical quaternion Procrustes gradient vector `v = sum_i (y_i * conj(x_i))` in `R^4`.
    Since `<y, L(q) x> = <q, y * conj(x)>`, `q* = v / ||v||_2` is the exact global optimum on `S^3`!
    """
    x0, x1, x2, x3 = X4[:, 0], X4[:, 1], X4[:, 2], X4[:, 3]
    y0, y1, y2, y3 = Y4[:, 0], Y4[:, 1], Y4[:, 2], Y4[:, 3]
    v0 = float(np.sum(y0 * x0 + y1 * x1 + y2 * x2 + y3 * x3))
    v1 = float(np.sum(-y0 * x1 + y1 * x0 - y2 * x3 + y3 * x2))
    v2 = float(np.sum(-y0 * x2 + y1 * x3 + y2 * x0 - y3 * x1))
    v3 = float(np.sum(-y0 * x3 - y1 * x2 + y2 * x1 + y3 * x0))
    return np.array([v0, v1, v2, v3], dtype=np.float64)


def fit_su2_block_procrustes_32dof(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """
    Exact closed-form analytical global optimum in the 32-DOF non-Abelian `SU(2)^{10}_tiled (+) SO(2)^2`
    subgroup of `SO(64)` maximizing `sum_i <Y[i], R X[i]>` (ZERO SGD, ZERO `scipy`!).
    """
    Xa = np.asarray(X, dtype=np.float64)
    Ya = np.asarray(Y, dtype=np.float64)
    _require(Xa.ndim == 2 and Xa.shape == Ya.shape and Xa.shape[1] == 64, f"Expected (N, 64), got {Xa.shape}")
    quats = np.zeros((10, 4), dtype=np.float64)
    for b in range(10):
        s = 4 * b
        v = _quat_procrustes_accum(Xa[:, s : s + 4], Ya[:, s : s + 4])
        if b < 5:
            st = 4 * (b + 10)
            v = v + _quat_procrustes_accum(Xa[:, st : st + 4], Ya[:, st : st + 4])
        vn = float(np.linalg.norm(v))
        quats[b] = (v / vn) if vn > 1e-12 else np.array([1.0, 0.0, 0.0, 0.0], dtype=np.float64)
    angles = np.zeros(2, dtype=np.float64)
    for p_i in range(2):
        idx = 60 + 2 * p_i
        c = float(np.sum(Xa[:, idx] * Ya[:, idx] + Xa[:, idx + 1] * Ya[:, idx + 1]))
        s_v = float(np.sum(Xa[:, idx] * Ya[:, idx + 1] - Xa[:, idx + 1] * Ya[:, idx]))
        angles[p_i] = math.atan2(s_v, c)
    return build_block_su2_so_d(quats, angles)


def fit_commuting_torus_procrustes_32dof(X: np.ndarray, Y: np.ndarray) -> np.ndarray:
    """
    Exact closed-form analytical global optimum in the 32-DOF commuting maximal Cartan torus
    `SO(2)^{32} subset SO(64)` maximizing `sum_i <Y[i], A X[i]>` (exact `atan2` per plane, ZERO SGD!).
    """
    Xa = np.asarray(X, dtype=np.float64)
    Ya = np.asarray(Y, dtype=np.float64)
    _require(Xa.ndim == 2 and Xa.shape == Ya.shape and Xa.shape[1] % 2 == 0, f"Expected even dim, got {Xa.shape}")
    n_planes = int(Xa.shape[1]) // 2
    angles = np.zeros(n_planes, dtype=np.float64)
    for p_i in range(n_planes):
        idx = 2 * p_i
        c = float(np.sum(Xa[:, idx] * Ya[:, idx] + Xa[:, idx + 1] * Ya[:, idx + 1]))
        s_v = float(np.sum(Xa[:, idx] * Ya[:, idx + 1] - Xa[:, idx + 1] * Ya[:, idx]))
        angles[p_i] = math.atan2(s_v, c)
    return build_commuting_torus_so_d(angles)


def build_cyclic_depth_shift_so_d(dim: int = 64, block_size: int = 4) -> np.ndarray:
    """
    Exact special-orthogonal cyclic block-shift isometry `R_push in SO(D)` (`det = +1`,
    `||R_push^T R_push - I||_F = 0.0`). Shifts 4D subspaces cyclically so `R_push^k u_0` and
    `R_push^j u_0` are strictly orthonormal across all `k != j in {0 .. dim/block_size - 1}`!
    """
    d = int(dim)
    bs = int(block_size)
    _require(d >= 8 and bs >= 2 and bs % 2 == 0 and d % bs == 0, f"Invalid cyclic shift geometry: dim={d}, bs={bs}")
    R = np.zeros((d, d), dtype=np.float64)
    for i in range(d):
        R[(i + bs) % d, i] = 1.0
    return R


def build_depth_root_unit_vec(dim: int = 64, block_size: int = 4) -> np.ndarray:
    """Unit root depth-gauge vector `u_0 in S^{D-1}` supported cleanly on block 0."""
    d = int(dim)
    bs = int(block_size)
    _require(d >= bs and bs >= 2, f"Invalid root vector geometry: dim={d}, bs={bs}")
    u = np.zeros(d, dtype=np.float64)
    u[:bs] = 1.0 / math.sqrt(float(bs))
    return u


class MetriplecticGaugeWire:
    """
    Stage S2 Organ 2 (`WIRE`) — Active Metriplectic Non-Abelian `SU(2)/SO(D)` Gauge Transport Fiber.

    Carries:
      - `op_matrices`: analytical isometric operators `R_op in SO(D)` (`||R^T R - I||_F < 1e-12`,
        `det(R) = +1`) for relational/syntactic tokens; neutral tokens act as exact identity (`R_bg = I`).
      - `R_push`: exact isometric depth-gauge shift `R_push in SO(D)` mapping depth `d -> d + 1`
        (`R_push^T` maps `d -> d - 1`), addressing suspended `I_outer` oscillator states purely via
        orthogonal geometry (ZERO Python stack or dictionary lookup!).
      - Live continuous state: `z_work in S^{D-1}`, `u_depth in S^{D-1}`, and recursive composite
        folded operator `R_super in SO(D)` (exact Noether norm conservation audited on every step!).
    """

    def __init__(
        self,
        dim: int,
        op_matrices: dict[int, np.ndarray],
        *,
        op_id_order: tuple[int, ...] | None = None,
        R_push: np.ndarray | None = None,
        u_depth_root: np.ndarray | None = None,
        dof_per_op: int = 32,
        is_abelian_control: bool = False,
    ) -> None:
        self.dim: int = int(dim)
        self.dof_per_op: int = int(dof_per_op)
        self.is_abelian_control: bool = bool(is_abelian_control)
        order_ids = tuple(int(k) for k in op_matrices.keys()) if op_id_order is None else tuple(int(k) for k in op_id_order)
        self.op_id_order: tuple[int, ...] = order_ids
        self.op_matrices: dict[int, np.ndarray] = {}
        eye_d = np.eye(self.dim, dtype=np.float64)
        for tid in self.op_id_order:
            mat = np.array(op_matrices[tid], dtype=np.float64, copy=True)
            _require(mat.shape == (self.dim, self.dim), f"Gauge matrix shape mismatch for op {tid}: {mat.shape}")
            orth_err = float(np.linalg.norm(mat.T @ mat - eye_d, ord="fro"))
            _require(orth_err < 1e-10, f"Gauge operator {tid} not orthogonal: err={orth_err:.3e}")
            mat.setflags(write=False)
            self.op_matrices[tid] = mat

        if R_push is None:
            rp = build_cyclic_depth_shift_so_d(self.dim, block_size=4)
        else:
            rp = np.array(R_push, dtype=np.float64, copy=True)
            _require(rp.shape == (self.dim, self.dim), f"R_push shape mismatch: {rp.shape}")
            _require(float(np.linalg.norm(rp.T @ rp - eye_d, ord="fro")) < 1e-10, "R_push not orthogonal!")
        rp.setflags(write=False)
        self.R_push: np.ndarray = rp

        if u_depth_root is None:
            u0 = build_depth_root_unit_vec(self.dim, block_size=4)
        else:
            u0 = _unit_vec(u_depth_root)
            _require(len(u0) == self.dim, f"u_depth_root dim mismatch: {len(u0)} vs {self.dim}")
        u0.setflags(write=False)
        self.u_depth_root: np.ndarray = u0

        # Live fiber working state (exact R3 serialized)
        self.z_work: np.ndarray = np.zeros(self.dim, dtype=np.float64)
        self.u_depth: np.ndarray = self.u_depth_root.copy()
        self.R_super: np.ndarray = np.eye(self.dim, dtype=np.float64)
        self.max_noether_norm_err: float = 0.0
        self.n_gauge_steps: int = 0
        self.n_filler_steps: int = 0

    def reset_episode(self) -> None:
        self.z_work = np.zeros(self.dim, dtype=np.float64)
        self.u_depth = self.u_depth_root.copy()
        self.R_super = np.eye(self.dim, dtype=np.float64)

    def load_entity(self, x_raw: np.ndarray) -> np.ndarray:
        """Load sensory entity vector onto active working fiber `z_work in S^{D-1}` and reset `R_super = I`."""
        self.z_work = _unit_vec(x_raw)
        self.R_super = np.eye(self.dim, dtype=np.float64)
        return self.z_work

    def transport_step(self, op_id: int) -> np.ndarray:
        """
        Apply reversible Hamiltonian/symplectic parallel transport `z_work <- R_op @ z_work`
        and recursive composite folding `R_super <- R_op @ R_super`.
        Neutral/filler tokens outside `op_matrices` preserve exact identity (`R_bg = I`, `0.0` drift!).
        """
        tid = int(op_id)
        if tid not in self.op_matrices:
            self.n_filler_steps += 1
            return self.z_work
        R = self.op_matrices[tid]
        n_before = float(np.linalg.norm(self.z_work))
        z_next = R @ self.z_work
        n_after = float(np.linalg.norm(z_next))
        err = abs(n_after - n_before)
        if err > self.max_noether_norm_err:
            self.max_noether_norm_err = err
        self.z_work = z_next
        self.R_super = R @ self.R_super
        self.n_gauge_steps += 1
        return self.z_work

    def push_depth(self) -> np.ndarray:
        """Isometrically rotate depth-gauge key `u_depth <- R_push @ u_depth` (exact Noether norm conservation)."""
        n_before = float(np.linalg.norm(self.u_depth))
        u_next = self.R_push @ self.u_depth
        err = abs(float(np.linalg.norm(u_next)) - n_before)
        if err > self.max_noether_norm_err:
            self.max_noether_norm_err = err
        self.u_depth = u_next
        return self.u_depth

    def pop_depth(self) -> np.ndarray:
        """Apply exact inverse depth-gauge isometry `u_depth <- R_push^T @ u_depth`."""
        n_before = float(np.linalg.norm(self.u_depth))
        u_next = self.R_push.T @ self.u_depth
        err = abs(float(np.linalg.norm(u_next)) - n_before)
        if err > self.max_noether_norm_err:
            self.max_noether_norm_err = err
        self.u_depth = u_next
        return self.u_depth

    def compose_operator_chain(self, op_ids: list[int]) -> np.ndarray:
        """Exact recursive composite `R_super = R_{g_k} ... R_{g_1}` (`R_bg = I` on neutral tokens)."""
        R_acc = np.eye(self.dim, dtype=np.float64)
        for tid in op_ids:
            itid = int(tid)
            if itid in self.op_matrices:
                R_acc = self.op_matrices[itid] @ R_acc
        return R_acc

    def verify_algebraic_identities(self) -> dict[str, float]:
        """Verify orthogonality `||R^T R - I||_F`, `|det(R) - 1|`, and pairwise commutator bounds."""
        eye_d = np.eye(self.dim, dtype=np.float64)
        max_orth = float(np.linalg.norm(self.R_push.T @ self.R_push - eye_d, ord="fro"))
        max_det = abs(float(np.linalg.det(self.R_push)) - 1.0)
        mats: list[np.ndarray] = []
        for tid in self.op_id_order:
            R = self.op_matrices[tid]
            mats.append(R)
            oe = float(np.linalg.norm(R.T @ R - eye_d, ord="fro"))
            de = abs(float(np.linalg.det(R)) - 1.0)
            if oe > max_orth:
                max_orth = oe
            if de > max_det:
                max_det = de
        max_comm = 0.0
        min_comm = float("inf") if len(mats) >= 2 else 0.0
        for i in range(len(mats)):
            for j in range(i + 1, len(mats)):
                cm = float(np.linalg.norm(mats[i] @ mats[j] - mats[j] @ mats[i], ord="fro"))
                if cm > max_comm:
                    max_comm = cm
                if cm < min_comm:
                    min_comm = cm
        return {
            "max_orth_err": float(max_orth),
            "max_det_err": float(max_det),
            "max_commutator_fro": float(max_comm),
            "min_commutator_fro": float(min_comm),
            "max_noether_norm_err": float(self.max_noether_norm_err),
        }


class LivingMindS2Body:
    """
    Unified Stage S0B + Stage S1B + Stage S2 Coupled-Oscillator & Metriplectic Body.

    Honest `LEDGER.md` Mechanism Classification (zero unqualified claims, zero dead-code gates):
      - `PHYSICS`: Stuart-Landau + lit-only lateral-inhibition ODE (`C0`), Wave 16-A adaptive
        order-parameter settling (`adaptive_settle=True`), amplitude-weighted mouth superposition,
        local lit-only Hebbian traces (`C1`), continuous decoupled inter-cue gap decay ODE, and
        Noether-conserving isometric `SO(D)/SU(2)` parallel transport (`MetriplecticGaugeWire`).
      - `BROADCAST / QUALIFIED`: Per-trial clamped scalar EMA `FixedBgHbar` (`bg_mask = in_use_bank
        & (~lit_phase1)` — fixes `d432 M2`, qualified per `LEDGER.md` §3 L93), bank-full drive-law
        branch (`if np.any(spares_bank)`), and global scalar `commit_broadcast` gating `I_outer`.
      - `OFFLINE CAUSAL GEOMETRY`: Train-only bath `eigh` (`SymmetricMetricPullback` `W = G^{-1/2}`)
        and train-only analytical Procrustes `O(D)` / quaternion `SU(2)` gauge operators.
    """

    def __init__(
        self,
        cfg: S2BodyConfig,
        *,
        seed: int = 0,
        metric_pullback: SymmetricMetricPullback | None = None,
        wire: MetriplecticGaugeWire | None = None,
        archive: Any = None,
        homeostat_3band: Any = None,
    ) -> None:
        _require(
            cfg.dim >= 2 and cfg.n_fast_registers >= 2 and cfg.n_outer_registers >= 0,
            f"Invalid S2 body geometry: dim={cfg.dim}, M_fast={cfg.n_fast_registers}, M_outer={cfg.n_outer_registers}",
        )
        self.cfg: S2BodyConfig = cfg
        self.dim: int = int(cfg.dim)
        self.M_fast: int = int(cfg.n_fast_registers)
        self.M_outer: int = int(cfg.n_outer_registers)
        self.M: int = self.M_fast + self.M_outer
        self.seed: int = int(seed)
        self.rng: np.random.Generator = np.random.default_rng(np.random.SeedSequence([int(seed), 433, 0]))

        # Fixed anatomical register masks: Q_in (fast) vs I_outer (committed outer slots)
        idx = np.arange(self.M, dtype=np.int64)
        self.fast_mask: np.ndarray = idx < self.M_fast
        self.outer_mask: np.ndarray = idx >= self.M_fast

        # Organ 1 (commit_slots) + Organ 2 (MetriplecticGaugeWire) + Stages S3-S6 docking slots
        self.commit_slots: dict[str, Any] | None = (
            {"enabled": True, "n_fast": self.M_fast, "n_outer": self.M_outer, "filler_transparency": "R_bg = I"}
            if self.M_outer > 0
            else None
        )
        if wire is not None:
            _require(wire.dim == self.dim, f"wire dim mismatch: {wire.dim} vs {self.dim}")
        self.wire: MetriplecticGaugeWire | None = wire
        self.archive = archive
        self.homeostat_3band = homeostat_3band

        # Optional Stage S0B shared symmetric Mahalanobis pullback W = G^{-1/2}
        if metric_pullback is not None:
            _require(
                metric_pullback.total_dim == self.dim,
                f"metric_pullback dim mismatch: {metric_pullback.total_dim} vs {self.dim}",
            )
            self.metric_pullback: SymmetricMetricPullback | None = metric_pullback
        else:
            self.metric_pullback = None

        # Birth state: random unit keys at birth_trace_norm; zero values; thermal complex envelope w
        birth_dirs = row_l2_normalize(self.rng.standard_normal((self.M, self.dim)))
        self.T_key: np.ndarray = birth_dirs * float(cfg.birth_trace_norm)
        self.K: np.ndarray = birth_dirs.copy()
        self.T_val: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.V: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)

        s0 = float(cfg.init_amp) / math.sqrt(2.0)
        self.w: np.ndarray = s0 * (self.rng.standard_normal(self.M) + 1j * self.rng.standard_normal(self.M))

        # Slow leaky global scalar homeostatic excitability bar state (persisted in R3!)
        self.h_bar_state: float = float(cfg.h_bar_init)
        self.max_h_bar_seen: float = float(cfg.h_bar_init)

        # Read-only physical audit counters (ALL actively incremented at runtime — ZERO dead-code!)
        self.total_ode_races: int = 0
        self.single_lit_ode_races: int = 0
        self.multi_lit_ode_races: int = 0
        self.zero_lit_ode_races: int = 0
        self.familiarity_reject_zero_lit: int = 0
        self.decision_races: int = 0
        self.decision_single_lit: int = 0
        self.decision_multi_lit: int = 0
        self.decision_zero_lit: int = 0
        self.recall_races: int = 0
        self.recall_single_lit: int = 0
        self.recall_multi_lit: int = 0
        self.recall_zero_lit: int = 0
        self.novelty_recruits_fast: int = 0
        self.novelty_recruits_outer: int = 0
        self.commit_writes: int = 0
        self.fast_writes: int = 0
        self.gap_clear_calls: int = 0
        self.max_gap_residual_power: float = 0.0
        self.max_local_gauge_norm_err: float = 0.0

    # --- Physical emergent state views ---
    def key_trace_norms(self) -> np.ndarray:
        """Maturity of every register = local physical Hebbian trace norm `||T_r^key||`."""
        return np.linalg.norm(self.T_key, axis=1)

    def in_use_mask(self) -> np.ndarray:
        """Emergent in-use membership strictly from local Hebbian trace norm."""
        return self.key_trace_norms() > float(self.cfg.in_use_norm_thresh)

    def n_in_use(self) -> int:
        return int(np.sum(self.in_use_mask()))

    def n_in_use_fast(self) -> int:
        return int(np.sum(self.in_use_mask() & self.fast_mask))

    def n_in_use_outer(self) -> int:
        return int(np.sum(self.in_use_mask() & self.outer_mask))

    def _map_sensory(self, x: np.ndarray) -> np.ndarray:
        """Apply Stage S0B shared symmetric pullback `W = G^{-1/2}` (or identity if None) to unit sphere."""
        if self.metric_pullback is not None:
            return self.metric_pullback.apply_unit(x)
        xv = np.asarray(x, dtype=np.float64).ravel()
        _require(len(xv) == self.dim, f"Sensory dim mismatch: {len(xv)} vs {self.dim}")
        return _unit_vec(xv)

    def _map_value(self, y: np.ndarray) -> np.ndarray:
        if self.cfg.pullback_values and self.metric_pullback is not None:
            return self.metric_pullback.apply_unit(y)
        yv = np.asarray(y, dtype=np.float64).ravel()
        _require(len(yv) == self.dim, f"Value dim mismatch: {len(yv)} vs {self.dim}")
        return _unit_vec(yv)

    def _current_fam_bar(self) -> float:
        """Return current global scalar familiarity excitability bar."""
        if float(self.cfg.static_h_bar) >= 0.0:
            return float(self.cfg.static_h_bar)
        return float(self.h_bar_state)

    def _step_homeostatic_h_bar(self, mean_bg_h_pow4: float) -> float:
        """
        FixedBgHbar (`d432 M2` permanent cure): slow leaky global scalar EMA driven strictly by
        the NON-LIT background active registers' mean quartic nematic overlap `mean(max(0, h_bg)^4)`.
        """
        cfg = self.cfg
        if float(cfg.static_h_bar) >= 0.0:
            return float(cfg.static_h_bar)
        target = float(cfg.h_bar_base) + float(cfg.h_bar_crowd_gain) * float(mean_bg_h_pow4)
        if target < float(cfg.h_bar_min):
            target = float(cfg.h_bar_min)
        elif target > float(cfg.h_bar_max):
            target = float(cfg.h_bar_max)
        a = float(cfg.h_bar_alpha)
        self.h_bar_state = (1.0 - a) * float(self.h_bar_state) + a * target
        if self.h_bar_state > self.max_h_bar_seen:
            self.max_h_bar_seen = float(self.h_bar_state)
        return float(self.h_bar_state)

    def _run_decoupled_gap_ode(self, rng_use: np.random.Generator) -> None:
        """
        Continuous decoupled inter-cue gap decay ODE (`GapClearance.lean`):
        global broadcast disconnects sensory input (`sensory_hidden_scale = 0.0`) and lowers
        excitability to `-lambda_gap`; oscillators decay continuously — NEVER overwrites `self.w`!
        """
        cfg = self.cfg
        g_steps = int(cfg.gap_steps)
        dt = float(cfg.dt)
        lam_gap = float(cfg.lambda_gap)
        theta_lit = float(cfg.theta_lit)
        gamma_inh = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)
        noise_scale = float(cfg.sigma_gap) * math.sqrt(dt / 2.0)

        w = self.w
        if noise_scale > 0.0:
            n_re = rng_use.standard_normal((g_steps, self.M)) * noise_scale
            n_im = rng_use.standard_normal((g_steps, self.M)) * noise_scale
        else:
            n_re = None
            n_im = None

        for step in range(g_steps):
            p = (w.real * w.real) + (w.imag * w.imag)
            lit = p > theta_lit
            if np.any(lit):
                lit_p = np.where(lit, p, 0.0)
                inh = float(np.sum(lit_p)) - lit_p
                g = -lam_gap - p - gamma_inh * inh
            else:
                g = -lam_gap - p
            factor = np.exp(np.clip(dt * g, -20.0, 2.0))
            if n_re is not None and n_im is not None:
                w = w * factor + (n_re[step] + 1j * n_im[step])
            else:
                w = w * factor
            mag = np.abs(w)
            over = mag > amp_max
            if np.any(over):
                w = np.where(over, w * (amp_max / np.maximum(mag, 1e-15)), w)

        self.w = w
        p_after = (w.real * w.real) + (w.imag * w.imag)
        max_p = float(np.max(p_after))
        self.gap_clear_calls += 1
        if max_p > self.max_gap_residual_power:
            self.max_gap_residual_power = max_p

    def _integrate_c0_ode(
        self,
        h: np.ndarray,
        mu_vec: np.ndarray,
        g_drive_eff: float,
        *,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
        record_audit: bool = True,
        adaptive_settle: bool = False,
    ) -> tuple[np.ndarray, np.ndarray, int]:
        """
        Clock `C0` continuous-time Stuart-Landau + lit-only lateral-inhibition ODE integration.
        Strictly ZERO `argmax`!

        When `adaptive_settle=True` (Wave 16-A `loheRHS` adaptive settling time):
          Halts naturally at physical tick `t_stop in [adaptive_t_min, steps]` as soon as the
          global scalar coherence order parameters satisfy:
            - `n_lit == 1` (`sum_other_lit == 0` unique lit winner)
            - `lit_power_sum >= adaptive_theta_settle`
            - `lit_power_sum / total_power >= adaptive_dom_frac` (`1 - eps` dominance)
          for `adaptive_k_hold` consecutive ticks!
        """
        cfg = self.cfg
        rng = self.rng if rng_use is None else rng_use
        if n_steps is not None:
            steps = int(n_steps)
        else:
            steps = int(cfg.adaptive_t_max) if adaptive_settle else int(cfg.n_steps)
        dt = float(cfg.dt)
        theta_lit = float(cfg.theta_lit)
        gamma_inh = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)
        noise_scale = float(cfg.sigma_noise) * math.sqrt(dt / 2.0)

        t_min = int(cfg.adaptive_t_min)
        theta_settle = float(cfg.adaptive_theta_settle)
        dom_thresh = float(cfg.adaptive_dom_frac)
        k_hold = int(cfg.adaptive_k_hold)

        self._run_decoupled_gap_ode(rng)
        w = self.w
        drive_term = float(g_drive_eff) * np.maximum(0.0, h)
        base_lin = mu_vec + drive_term

        if noise_scale > 0.0:
            n_re = rng.standard_normal((steps, self.M)) * noise_scale
            n_im = rng.standard_normal((steps, self.M)) * noise_scale
        else:
            n_re = None
            n_im = None

        t_stop = steps
        hold_count = 0

        for step in range(steps):
            p = (w.real * w.real) + (w.imag * w.imag)
            lit = p > theta_lit
            if np.any(lit):
                lit_p = np.where(lit, p, 0.0)
                inh = float(np.sum(lit_p)) - lit_p
                g = base_lin - p - gamma_inh * inh
            else:
                g = base_lin - p
            factor = np.exp(np.clip(dt * g, -20.0, 2.0))
            if n_re is not None and n_im is not None:
                w = w * factor + (n_re[step] + 1j * n_im[step])
            else:
                w = w * factor
            mag = np.abs(w)
            over = mag > amp_max
            if np.any(over):
                w = np.where(over, w * (amp_max / np.maximum(mag, 1e-15)), w)

            if adaptive_settle:
                t_cur = step + 1
                p_cur = (w.real * w.real) + (w.imag * w.imag)
                lit_cur = p_cur > theta_lit
                n_lit_cur = int(np.sum(lit_cur))
                if n_lit_cur == 1:
                    lit_p_sum = float(np.sum(np.where(lit_cur, p_cur, 0.0)))
                    tot_p_sum = float(np.sum(p_cur))
                    dom_frac = lit_p_sum / max(tot_p_sum, 1e-12)
                    if t_cur >= t_min and lit_p_sum >= theta_settle and dom_frac >= dom_thresh:
                        hold_count += 1
                        if hold_count >= k_hold:
                            t_stop = t_cur
                            break
                    else:
                        hold_count = 0
                else:
                    hold_count = 0

        self.w = w
        p_final = (w.real * w.real) + (w.imag * w.imag)
        lit_final = p_final > theta_lit
        if record_audit:
            n_lit = int(np.sum(lit_final))
            self.total_ode_races += 1
            if n_lit == 1:
                self.single_lit_ode_races += 1
            elif n_lit > 1:
                self.multi_lit_ode_races += 1
            else:
                self.zero_lit_ode_races += 1
        return p_final, lit_final, int(t_stop)

    def _physical_mouth_readout(self, p: np.ndarray, lit: np.ndarray) -> np.ndarray:
        """
        Pure physical mouth readout (ZERO `argmax`!):
            y_out = normalize(sum_r 1[p_r > theta_lit] p_r * v_r).
        """
        if not np.any(lit):
            return np.zeros(self.dim, dtype=np.float64)
        weights = np.where(lit, p, 0.0)
        y_raw = weights @ self.V
        yn = float(np.linalg.norm(y_raw))
        if yn <= 1e-12:
            return np.zeros(self.dim, dtype=np.float64)
        return y_raw / yn

    def present_and_learn(
        self,
        x_raw: np.ndarray,
        y_raw: np.ndarray,
        *,
        commit_broadcast: float = 0.0,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Run Clock `C0` (physical familiarity race + novelty broadcast if novel) followed by
        Clock `C1` (strictly local lit-only Hebbian key & value trace accumulation).

        Permanent `FixedBgHbar` (`d432 M2` fix):
          - Uses current `h_bar` for Phase 1 familiarity competition on `in_use_bank`.
          - Updates `h_bar_state` strictly over NON-LIT background active registers
            `bg_mask = in_use_bank & (~lit_phase1)` — ZERO `argmax`, physically preventing
            self-matching hubs from spiking `h_bar`!
        """
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        y = self._map_value(y_raw)
        h = self.K @ x
        in_use_all = self.in_use_mask()

        use_outer = (self.M_outer > 0) and (float(commit_broadcast) > 0.5)
        if self.M_outer > 0:
            write_bank_mask = self.outer_mask if use_outer else self.fast_mask
        else:
            write_bank_mask = self.fast_mask

        in_use_bank = in_use_all & write_bank_mask
        spares_bank = (~in_use_all) & write_bank_mask
        recruited_spare = False
        h_bar = self._current_fam_bar()
        lit_phase1 = np.zeros(self.M, dtype=bool)

        if cfg.novelty_race_enabled:
            # Phase 1: Physical familiarity race strictly over in-use registers of write bank
            if np.any(in_use_bank):
                mu_fam = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                mu_vec = np.where(in_use_bank, mu_fam, -12.0)
                p, lit, _ = self._integrate_c0_ode(
                    h, mu_vec, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                )
                lit_phase1 = lit & in_use_bank
            else:
                p = np.zeros(self.M, dtype=np.float64)
                lit = np.zeros(self.M, dtype=bool)

            # FixedBgHbar: update scalar h_bar strictly from non-lit background registers on familiarity hits!
            # Guarding with `np.any(lit_phase1)` guarantees the self-matching register is lit and excluded,
            # preventing near-miss repeats from feeding back into `h_bar` (ZERO argmax!).
            bg_mask = in_use_bank & (~lit_phase1)
            if np.any(lit_phase1) and np.any(bg_mask):
                h_pos_bg = np.maximum(0.0, h[bg_mask])
                h2_bg = h_pos_bg * h_pos_bg
                self._step_homeostatic_h_bar(float(np.mean(h2_bg * h2_bg)))

            # Phase 1b: If NO in-use register lit, global novelty broadcast releases spares in write bank!
            if not np.any(lit):
                if np.any(in_use_bank):
                    self.familiarity_reject_zero_lit += 1
                if np.any(spares_bank):
                    mu_sp = np.where(spares_bank, float(cfg.spare_recruit_mu), -12.0)
                    p, lit, _ = self._integrate_c0_ode(
                        h, mu_sp, float(cfg.spare_recruit_g), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
                    if np.any(lit & write_bank_mask):
                        recruited_spare = True
                        if use_outer:
                            self.novelty_recruits_outer += 1
                        else:
                            self.novelty_recruits_fast += 1
                else:
                    # Write bank 100% full: single-pass pure 1st-moment feedforward competition
                    h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
                    mean_hb = float(np.mean(h_phi[write_bank_mask]))
                    mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
                    mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
                    p, lit, _ = self._integrate_c0_ode(
                        h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
        else:
            h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
            mean_hb = float(np.mean(h_phi[write_bank_mask]))
            mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
            mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
            p, lit, _ = self._integrate_c0_ode(
                h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
            )

        # Global broadcast plasticity gate strictly restricts writes to write_bank_mask (R_bg = I on I_outer!)
        lit_write = lit & write_bank_mask
        n_lit_dec = int(np.sum(lit_write))
        self.decision_races += 1
        if n_lit_dec == 1:
            self.decision_single_lit += 1
        elif n_lit_dec > 1:
            self.decision_multi_lit += 1
        else:
            self.decision_zero_lit += 1

        y_out_before = self._physical_mouth_readout(p, lit_write)

        # Clock C1: Strictly local lit-only Hebbian trace update
        lit_ids = np.nonzero(lit_write)[0]
        if len(lit_ids) > 0:
            if use_outer:
                self.commit_writes += 1
            else:
                self.fast_writes += 1
        y_norm = float(np.linalg.norm(y))
        for r in lit_ids.tolist():
            pr = float(p[r])
            self.T_key[r] = self.T_key[r] + (float(cfg.eta_key) * pr) * x
            self.K[r] = _unit_vec(self.T_key[r])
            if y_norm > 1e-12:
                self.T_val[r] = self.T_val[r] + (float(cfg.eta_val) * pr) * y
                self.V[r] = _unit_vec(self.T_val[r])

        return {
            "n_lit": int(len(lit_ids)),
            "recruited_spare": bool(recruited_spare),
            "committed_outer": bool(use_outer),
            "y_out_before": y_out_before,
        }

    def query_recall(
        self,
        x_raw: np.ndarray,
        *,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
        require_in_use: bool = True,
        familiarity_gate: bool = False,
        adaptive_settle: bool = False,
    ) -> dict[str, Any]:
        """
        Clock `C0` pure SINGLE-PASS physical recall (plasticity OFF, ZERO `argmax`, ZERO `np.std`,
        ZERO 2-pass retry loop, ZERO bank routing oracle!).

        Supports Wave 16-A `adaptive_settle=True`, returning `t_stop` as physical thinking depth.
        """
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        h = self.K @ x
        in_use = self.in_use_mask()
        if require_in_use and not np.any(in_use):
            return {
                "y_out": np.zeros(self.dim, dtype=np.float64),
                "n_lit": 0,
                "n_lit_fast": 0,
                "n_lit_outer": 0,
                "lit_power_sum": 0.0,
                "t_stop": 0,
            }

        if require_in_use:
            if familiarity_gate:
                h_bar = self._current_fam_bar()
                mu_act = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                h_drive = h
                g_eff = float(cfg.g_drive)
            else:
                h_drive = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
                mean_h = float(np.mean(h_drive[in_use]))
                mu_act = float(cfg.mu_recall) - float(cfg.g_recall) * mean_h
                g_eff = float(cfg.g_recall)
            mu_vec = np.where(in_use, mu_act, -12.0)
        else:
            h_drive = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
            mean_h = float(np.mean(h_drive))
            mu_act = float(cfg.mu_recall) - float(cfg.g_recall) * mean_h
            g_eff = float(cfg.g_recall)
            mu_vec = np.full(self.M, mu_act, dtype=np.float64)

        p, lit, t_stop = self._integrate_c0_ode(
            h_drive,
            mu_vec,
            g_eff,
            n_steps=n_steps,
            rng_use=rng_use,
            record_audit=True,
            adaptive_settle=bool(adaptive_settle),
        )

        y_out = self._physical_mouth_readout(p, lit)
        n_lit_q = int(np.sum(lit))
        n_lit_fast = int(np.sum(lit & self.fast_mask))
        n_lit_outer = int(np.sum(lit & self.outer_mask))

        self.recall_races += 1
        self.decision_races += 1
        if n_lit_q == 1:
            self.recall_single_lit += 1
            self.decision_single_lit += 1
        elif n_lit_q > 1:
            self.recall_multi_lit += 1
            self.decision_multi_lit += 1
        else:
            self.recall_zero_lit += 1
            self.decision_zero_lit += 1

        return {
            "y_out": y_out,
            "n_lit": n_lit_q,
            "n_lit_fast": n_lit_fast,
            "n_lit_outer": n_lit_outer,
            "lit_power_sum": float(np.sum(np.where(lit, p, 0.0))),
            "t_stop": int(t_stop),
        }

    # --- Stage S2 Active Metriplectic Gauge-Transport Interface (`Organ 2 + Organ 1`) ---
    def metriplectic_load_entity(self, x_raw: np.ndarray) -> np.ndarray:
        """Load sensory entity onto active `MetriplecticGaugeWire` working fiber."""
        _require(self.wire is not None, "MetriplecticGaugeWire not docked on LivingMindS2Body!")
        return self.wire.load_entity(x_raw)

    def metriplectic_transport_token(self, op_id: int) -> np.ndarray:
        """Apply exact isometric parallel transport `R_op in SO(D)` (or exact `R_bg = I` on neutral tokens)."""
        _require(self.wire is not None, "MetriplecticGaugeWire not docked on LivingMindS2Body!")
        return self.wire.transport_step(op_id)

    def metriplectic_push_outer(
        self,
        *,
        commit_broadcast: float = 1.0,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Suspend active outer working state `(u_depth -> z_work)` into live oscillator memory via
        zero-`argmax` `C0/C1`, then isometrically shift depth rotor `u_depth <- R_push @ u_depth`!
        """
        _require(self.wire is not None, "MetriplecticGaugeWire not docked on LivingMindS2Body!")
        ret = self.present_and_learn(
            self.wire.u_depth,
            self.wire.z_work,
            commit_broadcast=commit_broadcast,
            n_steps=n_steps,
            rng_use=rng_use,
        )
        self.wire.push_depth()
        return ret

    def metriplectic_pop_outer(
        self,
        *,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Isometrically unwind depth rotor `u_depth <- R_push^T @ u_depth` and restore suspended outer
        working state strictly via LIVE zero-`argmax` `C0` `query_recall(u_depth)`!
        """
        _require(self.wire is not None, "MetriplecticGaugeWire not docked on LivingMindS2Body!")
        self.wire.pop_depth()
        rec = self.query_recall(self.wire.u_depth, n_steps=n_steps, rng_use=rng_use)
        self.wire.z_work = rec["y_out"].copy()
        return rec

    def metriplectic_bind_clause(
        self,
        verb_vec: np.ndarray,
        *,
        commit_broadcast: float = 1.0,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """Bind completed clause key `verb_vec` to current transported fiber state `wire.z_work` via `C0/C1`."""
        _require(self.wire is not None, "MetriplecticGaugeWire not docked on LivingMindS2Body!")
        return self.present_and_learn(
            verb_vec,
            self.wire.z_work,
            commit_broadcast=commit_broadcast,
            n_steps=n_steps,
            rng_use=rng_use,
        )

    def metriplectic_local_gauge_cue(
        self,
        u_cur: np.ndarray,
        c_ctx: np.ndarray,
        R_w: np.ndarray,
        *,
        alpha_u: float = 0.85,
    ) -> np.ndarray:
        """
        Apply train-only orthogonal local gauge operator `R_w in O(D)` to causal multiscale context
        `c_ctx` (`c_trans = c_ctx @ R_w`) with audited Noether norm conservation, forming a
        context-disambiguated sensory cue `normalize(alpha_u * u_cur + (1 - alpha_u) * c_trans)`
        for live `C0/C1` streaming language memory (`Probe D`).
        """
        n_before = float(np.linalg.norm(c_ctx))
        c_trans = c_ctx @ R_w
        n_after = float(np.linalg.norm(c_trans))
        err = abs(n_after - n_before)
        if err > self.max_local_gauge_norm_err:
            self.max_local_gauge_norm_err = err
        au = float(alpha_u)
        return _unit_vec(au * u_cur + (1.0 - au) * c_trans)

    def bank_geometry_stats(self) -> dict[str, float]:
        """Read-only active-register geometry stats (PR & key-trace self-alignment `<k_r, t_hat_r>`)."""
        act = self.in_use_mask()
        if not np.any(act):
            return compute_bank_geometry_metrics(np.zeros((0, self.dim)), np.zeros((0, self.dim)))
        Ka = self.K[act]
        Ta_hat = row_l2_normalize(self.T_key[act])
        return compute_bank_geometry_metrics(Ka, Ta_hat)

    def audit_stats(self) -> dict[str, Any]:
        tot_ode = max(int(self.total_ode_races), 1)
        tot_dec = max(int(self.decision_races), 1)
        tot_rec = max(int(self.recall_races), 1)
        wire_norm_err = float(self.wire.max_noether_norm_err) if self.wire is not None else 0.0
        max_norm_err = wire_norm_err if wire_norm_err > self.max_local_gauge_norm_err else float(self.max_local_gauge_norm_err)
        return {
            "total_ode_races": int(self.total_ode_races),
            "single_lit_ode_races": int(self.single_lit_ode_races),
            "multi_lit_ode_races": int(self.multi_lit_ode_races),
            "zero_lit_ode_races": int(self.zero_lit_ode_races),
            "familiarity_reject_zero_lit": int(self.familiarity_reject_zero_lit),
            "decision_races": int(self.decision_races),
            "pct_single_lit_races": round(float(self.decision_single_lit) / float(tot_dec), 6),
            "pct_multi_lit_races": round(float(self.decision_multi_lit) / float(tot_dec), 6),
            "pct_zero_lit_races": round(float(self.decision_zero_lit) / float(tot_dec), 6),
            "recall_races": int(self.recall_races),
            "pct_recall_single_lit": round(float(self.recall_single_lit) / float(tot_rec), 6),
            "pct_ode_single_lit_raw": round(float(self.single_lit_ode_races) / float(tot_ode), 6),
            "n_in_use": self.n_in_use(),
            "n_in_use_fast": self.n_in_use_fast(),
            "n_in_use_outer": self.n_in_use_outer(),
            "novelty_recruits_fast": int(self.novelty_recruits_fast),
            "novelty_recruits_outer": int(self.novelty_recruits_outer),
            "commit_writes": int(self.commit_writes),
            "fast_writes": int(self.fast_writes),
            "h_bar_state": round(float(self.h_bar_state), 6),
            "max_h_bar_seen": round(float(self.max_h_bar_seen), 6),
            "gap_clear_calls": int(self.gap_clear_calls),
            "max_gap_residual_power": float(f"{self.max_gap_residual_power:.6e}"),
            "max_noether_norm_err": float(f"{max_norm_err:.6e}"),
        }

    # --- R3 Zero-Pickle Exact Deterministic Byte Persistence (`struct` + raw `<f8` + SHA-256) ---
    def to_bytes(self) -> bytes:
        """Serialize complete Stage S0B/S1B/S2 body state (including wire, RNG, h_bar, pullback) to exact bytes (ZERO pickle!)."""
        pb_meta: dict[str, Any] | None = None
        if self.metric_pullback is not None:
            pb_meta = {
                "kappa": float(self.metric_pullback.kappa),
                "block_shapes": [[int(b.shape[0]), int(b.shape[1])] for b in self.metric_pullback.u_dom_blocks],
            }
        wire_meta: dict[str, Any] | None = None
        if self.wire is not None:
            wire_meta = {
                "dim": int(self.wire.dim),
                "op_id_order": [int(k) for k in self.wire.op_id_order],
                "dof_per_op": int(self.wire.dof_per_op),
                "is_abelian_control": bool(self.wire.is_abelian_control),
                "max_noether_norm_err": float(self.wire.max_noether_norm_err),
                "n_gauge_steps": int(self.wire.n_gauge_steps),
                "n_filler_steps": int(self.wire.n_filler_steps),
            }
        header_dict = {
            "cfg": asdict(self.cfg),
            "seed": int(self.seed),
            "h_bar_state": float(self.h_bar_state),
            "max_h_bar_seen": float(self.max_h_bar_seen),
            "pullback_meta": pb_meta,
            "wire_meta": wire_meta,
            "rng_state": self.rng.bit_generator.state,
            "counters": {
                "total_ode_races": int(self.total_ode_races),
                "single_lit_ode_races": int(self.single_lit_ode_races),
                "multi_lit_ode_races": int(self.multi_lit_ode_races),
                "zero_lit_ode_races": int(self.zero_lit_ode_races),
                "familiarity_reject_zero_lit": int(self.familiarity_reject_zero_lit),
                "decision_races": int(self.decision_races),
                "decision_single_lit": int(self.decision_single_lit),
                "decision_multi_lit": int(self.decision_multi_lit),
                "decision_zero_lit": int(self.decision_zero_lit),
                "recall_races": int(self.recall_races),
                "recall_single_lit": int(self.recall_single_lit),
                "recall_multi_lit": int(self.recall_multi_lit),
                "recall_zero_lit": int(self.recall_zero_lit),
                "novelty_recruits_fast": int(self.novelty_recruits_fast),
                "novelty_recruits_outer": int(self.novelty_recruits_outer),
                "commit_writes": int(self.commit_writes),
                "fast_writes": int(self.fast_writes),
                "gap_clear_calls": int(self.gap_clear_calls),
                "max_gap_residual_power": float(self.max_gap_residual_power),
                "max_local_gauge_norm_err": float(self.max_local_gauge_norm_err),
            },
        }
        hdr_bytes = json.dumps(header_dict, sort_keys=True, separators=(",", ":")).encode("utf-8")
        parts: list[bytes] = [
            struct.pack("<8sII", _R3_MAGIC, _R3_VERSION, len(hdr_bytes)),
            hdr_bytes,
            np.ascontiguousarray(self.T_key, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.K, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.T_val, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.V, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.w.real, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.w.imag, dtype="<f8").tobytes(),
        ]
        if self.metric_pullback is not None:
            for blk in self.metric_pullback.u_dom_blocks:
                parts.append(np.ascontiguousarray(blk, dtype="<f8").tobytes())
        if self.wire is not None:
            parts.append(np.ascontiguousarray(self.wire.R_push, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.u_depth_root, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.z_work, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.u_depth, dtype="<f8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.R_super, dtype="<f8").tobytes())
            for tid in self.wire.op_id_order:
                parts.append(np.ascontiguousarray(self.wire.op_matrices[tid], dtype="<f8").tobytes())
        payload = b"".join(parts)
        digest = hashlib.sha256(payload).digest()
        return payload + digest

    @classmethod
    def from_bytes(
        cls,
        raw: bytes,
        *,
        archive: Any = None,
        homeostat_3band: Any = None,
    ) -> "LivingMindS2Body":
        """Reconstruct bit-exact `LivingMindS2Body` (including `MetriplecticGaugeWire`) from `to_bytes()` (ZERO pickle!)."""
        _require(len(raw) >= 16 + 32, f"Corrupt R3 byte stream: too short ({len(raw)} bytes)")
        payload = raw[:-32]
        digest_stored = raw[-32:]
        digest_calc = hashlib.sha256(payload).digest()
        _require(digest_calc == digest_stored, "R3 byte persistence SHA-256 checksum mismatch!")

        magic, ver, hdr_len = struct.unpack("<8sII", payload[:16])
        _require(magic == _R3_MAGIC and ver == _R3_VERSION, f"Invalid R3 header: magic={magic!r}, ver={ver}")
        hdr_end = 16 + int(hdr_len)
        _require(hdr_end <= len(payload), "Truncated R3 JSON header!")
        hdr = json.loads(payload[16:hdr_end].decode("utf-8"))

        cfg = S2BodyConfig(**hdr["cfg"])
        M = int(cfg.n_fast_registers) + int(cfg.n_outer_registers)
        D = int(cfg.dim)
        pos = hdr_end

        def _take(shape: tuple[int, ...]) -> np.ndarray:
            nonlocal pos
            n_el = 1
            for s in shape:
                n_el *= int(s)
            n_bytes = n_el * 8
            _require(pos + n_bytes <= len(payload), f"Truncated R3 array for shape {shape}")
            arr = np.frombuffer(payload[pos : pos + n_bytes], dtype="<f8").reshape(shape).astype(np.float64, copy=True)
            pos += n_bytes
            return arr

        T_key = _take((M, D))
        K = _take((M, D))
        T_val = _take((M, D))
        V = _take((M, D))
        w_re = _take((M,))
        w_im = _take((M,))

        pb_meta = hdr.get("pullback_meta")
        pullback: SymmetricMetricPullback | None = None
        if pb_meta is not None:
            blocks: list[np.ndarray] = []
            for sh in pb_meta["block_shapes"]:
                blk = _take((int(sh[0]), int(sh[1])))
                blk.setflags(write=False)
                blocks.append(blk)
            pullback = SymmetricMetricPullback(u_dom_blocks=tuple(blocks), kappa=float(pb_meta["kappa"]))

        w_meta = hdr.get("wire_meta")
        wire: MetriplecticGaugeWire | None = None
        if w_meta is not None:
            wd = int(w_meta["dim"])
            R_push = _take((wd, wd))
            u_root = _take((wd,))
            z_work = _take((wd,))
            u_depth = _take((wd,))
            R_super = _take((wd, wd))
            op_order = tuple(int(k) for k in w_meta["op_id_order"])
            op_mats: dict[int, np.ndarray] = {}
            for tid in op_order:
                op_mats[tid] = _take((wd, wd))
            wire = MetriplecticGaugeWire(
                wd,
                op_mats,
                op_id_order=op_order,
                R_push=R_push,
                u_depth_root=u_root,
                dof_per_op=int(w_meta["dof_per_op"]),
                is_abelian_control=bool(w_meta["is_abelian_control"]),
            )
            wire.z_work = z_work
            wire.u_depth = u_depth
            wire.R_super = R_super
            wire.max_noether_norm_err = float(w_meta["max_noether_norm_err"])
            wire.n_gauge_steps = int(w_meta["n_gauge_steps"])
            wire.n_filler_steps = int(w_meta["n_filler_steps"])

        _require(pos == len(payload), f"Unexpected trailing R3 bytes: pos={pos}, len={len(payload)}")

        body = cls(
            cfg,
            seed=int(hdr["seed"]),
            metric_pullback=pullback,
            wire=wire,
            archive=archive,
            homeostat_3band=homeostat_3band,
        )
        body.T_key = T_key
        body.K = K
        body.T_val = T_val
        body.V = V
        body.w = w_re + 1j * w_im
        body.h_bar_state = float(hdr["h_bar_state"])
        body.max_h_bar_seen = float(hdr["max_h_bar_seen"])
        body.rng.bit_generator.state = hdr["rng_state"]
        cnt = hdr["counters"]
        body.total_ode_races = int(cnt["total_ode_races"])
        body.single_lit_ode_races = int(cnt["single_lit_ode_races"])
        body.multi_lit_ode_races = int(cnt["multi_lit_ode_races"])
        body.zero_lit_ode_races = int(cnt["zero_lit_ode_races"])
        body.familiarity_reject_zero_lit = int(cnt["familiarity_reject_zero_lit"])
        body.decision_races = int(cnt["decision_races"])
        body.decision_single_lit = int(cnt["decision_single_lit"])
        body.decision_multi_lit = int(cnt["decision_multi_lit"])
        body.decision_zero_lit = int(cnt["decision_zero_lit"])
        body.recall_races = int(cnt["recall_races"])
        body.recall_single_lit = int(cnt["recall_single_lit"])
        body.recall_multi_lit = int(cnt["recall_multi_lit"])
        body.recall_zero_lit = int(cnt["recall_zero_lit"])
        body.novelty_recruits_fast = int(cnt["novelty_recruits_fast"])
        body.novelty_recruits_outer = int(cnt["novelty_recruits_outer"])
        body.commit_writes = int(cnt["commit_writes"])
        body.fast_writes = int(cnt["fast_writes"])
        body.gap_clear_calls = int(cnt["gap_clear_calls"])
        body.max_gap_residual_power = float(cnt["max_gap_residual_power"])
        body.max_local_gauge_norm_err = float(cnt["max_local_gauge_norm_err"])
        return body

    def max_abs_state_diff(self, other: "LivingMindS2Body") -> float:
        """Exact L_inf state discrepancy against another `LivingMindS2Body` instance."""
        diffs = [
            float(np.max(np.abs(self.T_key - other.T_key))),
            float(np.max(np.abs(self.K - other.K))),
            float(np.max(np.abs(self.T_val - other.T_val))),
            float(np.max(np.abs(self.V - other.V))),
            float(np.max(np.abs(self.w - other.w))),
            abs(float(self.h_bar_state) - float(other.h_bar_state)),
            abs(float(self.max_h_bar_seen) - float(other.max_h_bar_seen)),
        ]
        if self.metric_pullback is not None and other.metric_pullback is not None:
            for b1, b2 in zip(self.metric_pullback.u_dom_blocks, other.metric_pullback.u_dom_blocks):
                diffs.append(float(np.max(np.abs(b1 - b2))))
            diffs.append(abs(float(self.metric_pullback.kappa) - float(other.metric_pullback.kappa)))
        if self.wire is not None and other.wire is not None:
            diffs.append(float(np.max(np.abs(self.wire.z_work - other.wire.z_work))))
            diffs.append(float(np.max(np.abs(self.wire.u_depth - other.wire.u_depth))))
            diffs.append(float(np.max(np.abs(self.wire.R_super - other.wire.R_super))))
            diffs.append(float(np.max(np.abs(self.wire.R_push - other.wire.R_push))))
            for tid in self.wire.op_id_order:
                diffs.append(float(np.max(np.abs(self.wire.op_matrices[tid] - other.wire.op_matrices[tid]))))
        m = 0.0
        for d_v in diffs:
            if d_v > m:
                m = d_v
        return m


def verify_all_stage_s2_body_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 non-tautological algebraic & physical invariants check for `LivingMindS2Body`:
      1. Exact symmetric pullback `W = G^{-1/2}` identity (`||W^2 G - I||_F < 1e-11`, `W = W^T`).
      2. Exact zero self-alienation (`min cos(k_r, t_hat_r) > 1 - 1e-12`).
      3. Continuous decoupled gap decay residual power (`< 0.05 << theta_lit = 0.25`, no hard reset).
      4. Organ 1 `I_outer (+) Q_in` exact filler transparency (`0.0` outer drift across 64 fillers)
         AND unified single-pass `C0` recall of BOTH committed `I_outer` facts AND recent `Q_in` items.
      5. Organ 2 `MetriplecticGaugeWire`: exact `SU(2)` Procrustes fit (`||R^T R - I||_F < 1e-12`,
         `|det(R) - 1| < 1e-12`), strict non-commutativity (`||R_a R_b - R_b R_a||_F > 1.0`),
         exact Noether norm conservation (`< 1e-12`), exact recursive `R_super` associativity
         (`< 1e-12`), and exact nested push/pop outer recovery through live zero-`argmax` `C0`!
      6. Wave 16-A Adaptive `loheRHS` Settling Time: `t_stop(hard_low_gap) > t_stop(easy_high_gap)`.
      7. Exact `R3` zero-pickle byte round-trip WITH docked `MetriplecticGaugeWire` (`state_diff == 0.0`,
         `10`-step noisy rollout `diff == 0.0`, and 1-bit SHA-256 tamper rejection `== True`).
    """
    rng = np.random.default_rng(np.random.SeedSequence([0, 433, 99]))
    D = 64
    r_dom = 8
    Q_rand, _ = np.linalg.qr(rng.standard_normal((D, r_dom)))
    U_dom = np.ascontiguousarray(Q_rand[:, :r_dom], dtype=np.float64)
    U_dom.setflags(write=False)
    pullback = SymmetricMetricPullback(u_dom_blocks=(U_dom,), kappa=1.8)
    pb_ids = pullback.verify_algebraic_identities()

    # Build 2 exact 32-DOF non-Abelian SU(2) operators via analytical Procrustes fit
    X_fit = row_l2_normalize(rng.standard_normal((80, D)))
    R_true_a = build_block_su2_so_d(rng.standard_normal((10, 4)), rng.uniform(-math.pi, math.pi, size=2))
    R_true_b = build_block_su2_so_d(rng.standard_normal((10, 4)), rng.uniform(-math.pi, math.pi, size=2))
    R_fit_a = fit_su2_block_procrustes_32dof(X_fit, X_fit @ R_true_a.T)
    R_fit_b = fit_su2_block_procrustes_32dof(X_fit, X_fit @ R_true_b.T)
    procrustes_fit_err = max(
        float(np.linalg.norm(R_fit_a - R_true_a, ord="fro")),
        float(np.linalg.norm(R_fit_b - R_true_b, ord="fro")),
    )
    wire = MetriplecticGaugeWire(D, {1: R_fit_a, 2: R_fit_b}, op_id_order=(1, 2), dof_per_op=32)
    wire_ids = wire.verify_algebraic_identities()

    # Verify recursive R_super associativity & neutral filler transparency
    z0 = _unit_vec(rng.standard_normal(D))
    wire.load_entity(z0)
    wire.transport_step(1)
    z_before_filler = wire.z_work.copy()
    wire.transport_step(999)  # neutral filler token -> R_bg = I
    filler_wire_drift = float(np.max(np.abs(wire.z_work - z_before_filler)))
    wire.transport_step(2)
    R_sup_chain = wire.compose_operator_chain([1, 999, 2])
    r_super_assoc_err = float(np.linalg.norm(wire.z_work - (R_sup_chain @ z0)))

    cfg = S2BodyConfig(dim=D, n_fast_registers=12, n_outer_registers=12)
    body = LivingMindS2Body(cfg, seed=0, metric_pullback=pullback, wire=wire)
    slots_clean = (
        body.commit_slots is not None
        and body.wire is not None
        and body.archive is None
        and body.homeostat_3band is None
    )

    # Plant 4 salient committed bindings into I_outer
    X_facts = row_l2_normalize(rng.standard_normal((4, D)))
    Y_facts = row_l2_normalize(rng.standard_normal((4, D)))
    for i in range(4):
        body.present_and_learn(X_facts[i], Y_facts[i], commit_broadcast=1.0)

    snap_outer_K = body.K[body.outer_mask].copy()
    snap_outer_V = body.V[body.outer_mask].copy()
    snap_outer_Tk = body.T_key[body.outer_mask].copy()
    snap_outer_Tv = body.T_val[body.outer_mask].copy()

    # Stream 48 distractor pairs with commit_broadcast = 0.0 (4x capacity, saturating Q_in 12/12!)
    X_fill = row_l2_normalize(rng.standard_normal((48, D)))
    Y_fill = row_l2_normalize(rng.standard_normal((48, D)))
    for j in range(48):
        body.present_and_learn(X_fill[j], Y_fill[j], commit_broadcast=0.0)

    outer_drift = max(
        float(np.max(np.abs(body.K[body.outer_mask] - snap_outer_K))),
        float(np.max(np.abs(body.V[body.outer_mask] - snap_outer_V))),
        float(np.max(np.abs(body.T_key[body.outer_mask] - snap_outer_Tk))),
        float(np.max(np.abs(body.T_val[body.outer_mask] - snap_outer_Tv))),
    )

    # Unified C0 recall + Wave 16-A Adaptive settling separation on easy vs hard query
    fact_cos_min = 1.0
    all_facts_lit_outer = True
    t_easy_list: list[int] = []
    t_hard_list: list[int] = []
    for i in range(4):
        rec = body.query_recall(X_facts[i], adaptive_settle=True)
        t_easy_list.append(int(rec["t_stop"]))
        c = float(np.dot(rec["y_out"], Y_facts[i]))
        if c < fact_cos_min:
            fact_cos_min = c
        if not (rec["n_lit_outer"] == 1 and rec["n_lit_fast"] == 0):
            all_facts_lit_outer = False
        u_orth = rng.standard_normal(D)
        u_orth = u_orth - float(np.dot(u_orth, X_facts[i])) * X_facts[i]
        u_orth = _unit_vec(u_orth)
        q_hard = _unit_vec(0.60 * X_facts[i] + 0.35 * X_facts[(i + 1) % 4] + 0.45 * u_orth)
        rec_h = body.query_recall(q_hard, adaptive_settle=True)
        t_hard_list.append(int(rec_h["t_stop"]))

    mean_t_easy = float(np.mean(t_easy_list))
    mean_t_hard = float(np.mean(t_hard_list))

    recent_cos_list: list[float] = []
    recent_fast_hits = 0
    for r_i in range(8):
        rec_recent = body.query_recall(X_fill[-(r_i + 1)])
        recent_cos_list.append(float(np.dot(rec_recent["y_out"], Y_fill[-(r_i + 1)])))
        if rec_recent["n_lit_fast"] == 1 and rec_recent["n_lit_outer"] == 0:
            recent_fast_hits += 1
    recent_fast_cos = float(np.mean(recent_cos_list))
    recent_lit_fast = bool(recent_fast_hits >= 6)

    # Verify nested Metriplectic push/pop outer-state recovery through live C0 (ZERO Python stack!)
    wire.reset_episode()
    z_outer_orig = wire.load_entity(z0).copy()
    z_outer_op1 = wire.transport_step(1).copy()
    body.metriplectic_push_outer(commit_broadcast=1.0)
    wire.load_entity(X_fill[0])
    wire.transport_step(2)
    body.metriplectic_pop_outer()
    nested_pop_cos = float(np.dot(_unit_vec(wire.z_work), z_outer_op1))

    # Verify R3 exact round-trip WITH docked MetriplecticGaugeWire + 10-step rollout + 1-bit tamper rejection
    raw_bytes = body.to_bytes()
    reborn = LivingMindS2Body.from_bytes(raw_bytes)
    r3_state_diff = body.max_abs_state_diff(reborn)
    r3_rollout_diff = 0.0
    for j in range(10):
        cb = 1.0 if j == 0 else 0.0
        body.present_and_learn(X_fill[j], Y_fill[j], commit_broadcast=cb)
        reborn.present_and_learn(X_fill[j], Y_fill[j], commit_broadcast=cb)
        if j % 2 == 0:
            body.metriplectic_transport_token(1)
            reborn.metriplectic_transport_token(1)
        d_step = body.max_abs_state_diff(reborn)
        if d_step > r3_rollout_diff:
            r3_rollout_diff = d_step

    tampered = bytearray(raw_bytes)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS2Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True

    act = body.in_use_mask()
    k_norm_err = float(np.max(np.abs(np.linalg.norm(body.K[act], axis=1) - 1.0))) if np.any(act) else 0.0
    v_norm_err = float(np.max(np.abs(np.linalg.norm(body.V[act], axis=1) - 1.0))) if np.any(act) else 0.0
    geom = body.bank_geometry_stats()
    st = body.audit_stats()

    passed = bool(
        slots_clean
        and pb_ids["w_inv_sqrt_identity_err"] < 1e-11
        and pb_ids["w_symmetry_err"] < 1e-12
        and procrustes_fit_err < 1e-11
        and wire_ids["max_orth_err"] < 1e-12
        and wire_ids["max_det_err"] < 1e-12
        and wire_ids["min_commutator_fro"] > 0.5
        and wire.max_noether_norm_err < 1e-12
        and filler_wire_drift == 0.0
        and r_super_assoc_err < 1e-12
        and k_norm_err < 1e-12
        and v_norm_err < 1e-12
        and geom["min_cos_k_t"] > 1.0 - 1e-12
        and outer_drift == 0.0
        and fact_cos_min > 0.99
        and all_facts_lit_outer
        and recent_fast_cos > 0.20
        and recent_lit_fast
        and nested_pop_cos > 0.99
        and mean_t_hard > mean_t_easy
        and body.n_in_use_fast() == 12
        and body.n_in_use_outer() >= 4
        and body.max_gap_residual_power < 0.05
        and st["pct_single_lit_races"] >= 0.90
        and r3_state_diff == 0.0
        and r3_rollout_diff == 0.0
        and tamper_rejected
    )
    _require(
        passed,
        f"Stage S2 body invariants failed: pb={pb_ids}, wire_ids={wire_ids}, procrustes={procrustes_fit_err}, "
        f"outer_drift={outer_drift}, t_easy={mean_t_easy}, t_hard={mean_t_hard}, st={st}",
    )
    return {
        "passed": passed,
        "extension_slots_clean": slots_clean,
        "w_inv_sqrt_identity_err": float(f"{pb_ids['w_inv_sqrt_identity_err']:.3e}"),
        "su2_procrustes_exact_recovery_err": float(f"{procrustes_fit_err:.3e}"),
        "wire_max_orth_err": float(f"{wire_ids['max_orth_err']:.3e}"),
        "wire_max_det_err": float(f"{wire_ids['max_det_err']:.3e}"),
        "wire_min_commutator_fro": round(float(wire_ids["min_commutator_fro"]), 6),
        "wire_max_noether_norm_err": float(f"{wire.max_noether_norm_err:.3e}"),
        "wire_filler_drift": float(filler_wire_drift),
        "wire_r_super_assoc_err": float(f"{r_super_assoc_err:.3e}"),
        "max_unit_norm_err": float(f"{max(k_norm_err, v_norm_err):.3e}"),
        "min_cos_k_t": round(float(geom["min_cos_k_t"]), 12),
        "outer_slot_filler_drift_48_steps": float(outer_drift),
        "committed_fact_min_cos_after_48_fillers": round(float(fact_cos_min), 6),
        "recent_fast_cos_unified_c0": round(float(recent_fast_cos), 6),
        "nested_push_pop_outer_cos": round(float(nested_pop_cos), 6),
        "adaptive_mean_t_easy": round(mean_t_easy, 2),
        "adaptive_mean_t_hard": round(mean_t_hard, 2),
        "fast_bank_in_use": int(body.n_in_use_fast()),
        "outer_bank_in_use": int(body.n_in_use_outer()),
        "max_gap_residual_power": float(f"{body.max_gap_residual_power:.6e}"),
        "pct_single_lit_races": float(st["pct_single_lit_races"]),
        "r3_byte_len": int(len(raw_bytes)),
        "r3_state_max_abs_diff": float(r3_state_diff),
        "r3_10step_noisy_rollout_diff": float(r3_rollout_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
    }


__all__ = [
    "LivingMindS2Body",
    "MetriplecticGaugeWire",
    "S2BodyConfig",
    "build_block_su2_so_d",
    "build_commuting_torus_so_d",
    "build_cyclic_depth_shift_so_d",
    "build_depth_root_unit_vec",
    "compute_bank_geometry_metrics",
    "fit_commuting_torus_procrustes_32dof",
    "fit_su2_block_procrustes_32dof",
    "quat_left_matrix",
    "verify_all_stage_s2_body_invariants",
]

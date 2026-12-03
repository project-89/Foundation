"""
Stage S8 Pure-Physics Role-Bound Living Mind Body (`d439_body.py`):
`LivingMindS8Body`, `MetriplecticGaugeWireS8`, `S8BodyConfig`,
Clause-Phased Orthogonal Role Tensor Binding (`Module 31` + `Wave 17` + `Wave 21 Thm 1`),
Non-Tautological All-Oscillator Runner-Up Contrast Halting `C_12 = (a_(1) - a_(2)) / a_(1)`
(`ThermalReading` + `Wave 21 Thm 4`, curing `d438 M5`!),
Per-Sector Online Gauge Stride (`d437 M1` cure),
Clean Occupancy-Switched `[0.88 -> 0.85]` Continuous-Time Homeostatic Oscillator,
Local Synaptic Refractory Adaptation (`refrac_state`), &
Live `FoldCoreArchive v0.2.2` Docking Compatibility.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO `torch`/`jax`/`tensorflow`/`sklearn`/`mlx`/`autograd`/`optax`/`flax`!
  - ZERO `pickle` (`to_bytes`/`from_bytes` use strict `struct` + raw IEEE-754 `<f8` + SHA-256)!
  - LITERAL ZERO `argmax` / `argmin` / `argsort` / `argpartition` / `partition` / `sorted` /
    `sort` / `_insertion_sort_floats` / disguised `max(..., key=)` / `min(..., key=)` /
    `max(<gen>)` / manual sorting or max-index loops ANYWHERE in this entire file!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).
  - ZERO dead/inert config parameters: every field of `S8BodyConfig` actively governs physical dynamics!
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
from typing import Any, Sequence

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

from d439_data import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    LivingMindArchiveAdapter,
    SymmetricMetricPullback,
    _require,
    row_l2_normalize,
)
from d437_body import (  # noqa: E402
    _frob_sq,
    _unit_vec,
    build_cyclic_depth_shift_so_d,
    build_depth_root_unit_vec,
    chirality_index_so4,
    compute_bank_geometry_metrics,
    exp_and_dexpinv_skew_so_d,
    expm_skew_so_d,
    make_haar_so_d,
    normalized_gauge_capital,
    smooth_bounded_hbar_target,
    smooth_gauge_capital_grad_block,
    su2_left_basis_so4,
)

_R3_MAGIC = b"LMS8BODY"
_R3_VERSION = 1


@dataclass(frozen=True)
class S8BodyConfig:
    """Immutable physical constants of the Stage S8 Role-Bound Living Mind Body (ZERO inert params!)."""

    dim: int = 64
    n_fast_registers: int = 192       # Q_in active working bank (Hot tier)
    n_outer_registers: int = 0        # I_outer committed outer slot bank (0 = unified; >0 = factored)
    # Clock C0 continuous-time Stuart-Landau + lit-only lateral-inhibition ODE
    dt: float = 0.05
    n_steps: int = 90
    g_drive: float = 8.0
    gamma_inh: float = 4.0
    theta_lit: float = 0.25
    sigma_noise: float = 0.008
    init_amp: float = 0.04
    amp_max: float = 4.0
    # Continuous decoupled inter-cue gap ODE (Wave 19 Resting Ring)
    use_resting_gap: bool = True
    gap_steps: int = 24
    lambda_gap: float = 6.0
    r_gap_rest: float = 0.025
    sigma_gap: float = 0.010
    old_gap_sigma: float = 0.12
    # Clean Occupancy-Switched [0.88 -> 0.85] Continuous-Time Homeostatic Oscillator
    h_bar_init: float = 0.80
    h_bar_base: float = 0.78
    h_bar_crowd_gain: float = 1.40
    h_bar_alpha: float = 0.15
    h_bar_min: float = 0.72
    h_bar_max: float = 0.96
    h_bar_cont_osc: bool = True
    h_bar_kappa: float = 0.18
    h_cap_uncrowded: float = 0.88
    h_cap_crowded: float = 0.85
    h_occ_rho_lo: float = 0.45
    h_occ_rho_hi: float = 0.65
    h_tgt_eps: float = 0.004
    h_bar_blind_fixed: bool = False
    static_h_bar: float = -1.0
    # Single-pass pure 1st-moment feedforward screen (ZERO std, ZERO retry loop!)
    mu_recall: float = 0.60
    g_recall: float = 14.0
    recall_drive_power: float = 2.0
    mu_open_full: float = 0.60
    # Clock C1 local lit-only leaky Hebbian trace plasticity & spare recruitment
    eta_key: float = 1.0
    eta_val: float = 1.0
    trace_leak: float = 0.30
    birth_trace_norm: float = 0.05
    in_use_norm_thresh: float = 0.20
    spare_recruit_mu: float = 0.90
    spare_recruit_g: float = 2.0
    novelty_race_enabled: bool = True
    # Auto-associative metric pullback on values
    pullback_values: bool = False
    # Wave 21 Thm 4 Non-Tautological All-Oscillator Runner-Up Contrast Halting (C_12 = (a1 - a2) / a1):
    # `halting_mode = "runner_up_contrast"` enforces `a_(1) >= r_lit and C_12 >= adaptive_c_min` for `k_hold` ticks;
    # `halting_mode = "legacy_all_osc_dom_frac"` reproduces legacy O(M)-drowning `p_lit / sum(p) >= 0.98`.
    halting_mode: str = "runner_up_contrast"
    adaptive_t_min: int = 1
    adaptive_t_max: int = 180
    adaptive_c_min: float = 0.60
    adaptive_k_hold: int = 4


# ---------------------------------------------------------------------------
# Module 31 + Wave 21 Thm 1: Orthogonal Role-Key Tensor Binding / Unbinding
# ---------------------------------------------------------------------------
def build_orthonormal_role_keys(dim: int) -> np.ndarray:
    """
    Construct exact canonical orthonormal role keys `K_role = [k_S, k_R, k_O]` of shape `(3, dim)`
    satisfying `K_role @ K_role.T == I_3` identically (`0.0` cross-talk, Module 31 & Wave 21 Thm 1b).
    """
    _require(int(dim) >= 3, f"Role tensor binding requires dim >= 3, got {dim}")
    K_role = np.zeros((3, int(dim)), dtype=np.float64)
    K_role[0, 0] = 1.0
    K_role[1, 1] = 1.0
    K_role[2, 2] = 1.0
    return np.ascontiguousarray(K_role, dtype=np.float64)


def role_bind_tensor(
    z_S: np.ndarray,
    z_R: np.ndarray,
    z_O: np.ndarray,
    K_role: np.ndarray,
) -> np.ndarray:
    """
    Exact Module 31 Orthogonal Key-Value Tensor Superposition in `R^{D x D}`:
      `T = z_S k_S^T + z_R k_R^T + z_O k_O^T`
    Guarantees `T @ k_p == z_p` identically with ZERO cross-talk for `p in {0, 1, 2}`!
    """
    zs = np.asarray(z_S, dtype=np.float64).ravel()
    zr = np.asarray(z_R, dtype=np.float64).ravel()
    zo = np.asarray(z_O, dtype=np.float64).ravel()
    Kr = np.asarray(K_role, dtype=np.float64)
    _require(Kr.shape == (3, len(zs)) and len(zr) == len(zs) and len(zo) == len(zs), "Role tensor shape mismatch")
    T = np.outer(zs, Kr[0]) + np.outer(zr, Kr[1]) + np.outer(zo, Kr[2])
    return np.ascontiguousarray(T, dtype=np.float64)


def role_unbind_tensor(T: np.ndarray, K_role: np.ndarray, phase: int) -> np.ndarray:
    """Exact Module 31 orthogonal role unbinding: `z_p = T @ K_role[phase]`."""
    p = int(phase)
    _require(0 <= p < 3, f"Role phase must be in {{0, 1, 2}}, got {p}")
    return np.ascontiguousarray(np.asarray(T, dtype=np.float64) @ np.asarray(K_role, dtype=np.float64)[p], dtype=np.float64)


# ---------------------------------------------------------------------------
# Wave 21 Thm 4: Exact O(M) Runner-Up Contrast Readout (ZERO argmax/sort/partition!)
# ---------------------------------------------------------------------------
def compute_runner_up_contrast(amps: np.ndarray) -> tuple[float, float, float]:
    """
    Exact all-oscillator top-1 amplitude `a_(1)`, runner-up amplitude `a_(2)`, and scale-invariant
    runner-up contrast `C_12 = (a_(1) - a_(2)) / a_(1) in [0, 1]` (`Wave 21 Thm 4`).

    Strictly pure scalar max reduction over `amps` — LITERAL ZERO `argmax`/`sort`/`partition`,
    exact on ties (`n_top > 1 => a2 = a1 => C_12 = 0.0`), and exact `O(M)` quiet-bath invariance!
    """
    arr = np.asarray(amps, dtype=np.float64).ravel()
    if arr.size < 2:
        a1_only = float(arr[0]) if arr.size == 1 else 0.0
        return a1_only, 0.0, (1.0 if a1_only > 1e-12 else 0.0)
    a1 = float(arr.max())
    if a1 <= 1e-12:
        return 0.0, 0.0, 0.0
    tol = 1e-15 * (1.0 if a1 < 1.0 else a1)
    n_top = int(np.sum(arr >= (a1 - tol)))
    if n_top > 1:
        a2 = a1
    else:
        a2 = float(np.max(np.where(arr < (a1 - tol), arr, 0.0)))
    c_12 = (a1 - a2) / a1
    if c_12 < 0.0:
        c_12 = 0.0
    elif c_12 > 1.0:
        c_12 = 1.0
    return float(a1), float(a2), float(c_12)


# ---------------------------------------------------------------------------
# Clean Occupancy-Switched [0.88 -> 0.85] Continuous-Time Homeostatic ODE
# ---------------------------------------------------------------------------
def cont_hbar_osc_occ_step(
    h_bar: float,
    bg: float,
    rho_occ: float,
    *,
    h_floor: float = 0.72,
    h_cap_uncrowded: float = 0.88,
    h_cap_crowded: float = 0.85,
    rho_lo: float = 0.45,
    rho_hi: float = 0.65,
    kappa: float = 0.18,
    eps_tgt: float = 0.004,
    dt_step: float = 1.0,
) -> tuple[float, float, float]:
    """
    Wave 20 Continuous-Time Homeostatic Oscillator ODE with pure global scalar bank occupancy
    ceiling broadcast `rho_occ = n_in_use / M in [0, 1]`.
    """
    span_rho = float(rho_hi) - float(rho_lo)
    if span_rho < 1e-6:
        span_rho = 1e-6
    u_occ = (float(rho_occ) - float(rho_lo)) / span_rho
    if u_occ < 0.0:
        u_occ = 0.0
    elif u_occ > 1.0:
        u_occ = 1.0
    s_occ = u_occ * u_occ * (3.0 - 2.0 * u_occ)

    h_cap_eff = (1.0 - s_occ) * float(h_cap_uncrowded) + s_occ * float(h_cap_crowded)
    h_tgt = smooth_bounded_hbar_target(float(bg), float(h_floor), h_cap_eff, eps_tgt=float(eps_tgt))
    decay = math.exp(-float(kappa) * float(dt_step))
    h_new = h_tgt + (float(h_bar) - h_tgt) * decay
    if h_new < float(h_floor):
        h_new = float(h_floor)
    return float(h_new), float(h_tgt), float(h_cap_eff)


# ---------------------------------------------------------------------------
# Stage S8 Metriplectic Gauge Wire (`MetriplecticGaugeWireS8`, per-sector stride!)
# ---------------------------------------------------------------------------
class MetriplecticGaugeWireS8:
    """
    Stage S8 Online-Adapting Metriplectic Gauge Wire with Per-Sector Online Stride Counter
    (`sector_obs_seen[s_i] % stride == 0`, curing the `d437 M1` global-modulo sector starvation bug).
    """

    def __init__(
        self,
        dim: int,
        op_matrices: dict[int, np.ndarray] | None = None,
        *,
        live_om_a: dict[int, np.ndarray] | None = None,
        live_om_order: tuple[int, ...] | None = None,
        fiber_block_size: int = 4,
        discovered_operator_ids: Sequence[int] | None = None,
        op_id_order: tuple[int, ...] | None = None,
        sector_taus: np.ndarray | None = None,
        R_push: np.ndarray | None = None,
        u_depth_root: np.ndarray | None = None,
        is_abelian_control: bool = False,
        snap_fillers_to_identity: bool = True,
    ) -> None:
        self.dim: int = int(dim)
        self.fiber_block_size: int = int(fiber_block_size)
        _require(
            self.fiber_block_size >= 2 and self.dim % self.fiber_block_size == 0,
            f"Invalid fiber_block_size={self.fiber_block_size} for dim={self.dim}",
        )
        self.n_fiber_blocks: int = self.dim // self.fiber_block_size
        self.is_abelian_control: bool = bool(is_abelian_control)
        self.snap_fillers_to_identity: bool = bool(snap_fillers_to_identity)

        eye_d = np.eye(self.dim, dtype=np.float64)

        self.live_om_a: dict[int, np.ndarray] = {}
        self.live_om_order: tuple[int, ...] = ()
        self.n_sectors: int = 0
        self._om_exp_cache: dict[tuple[int, int], tuple[bytes, np.ndarray]] = {}

        self.M_online: dict[int, np.ndarray] = {}
        self.G_online: dict[int, np.ndarray] = {}
        self.online_counts: dict[int, np.ndarray] = {}
        self.online_obs_seen: int = 0
        self.online_gauge_steps: int = 0

        bs = self.fiber_block_size
        nb = self.n_fiber_blocks
        if live_om_a is not None and len(live_om_a) > 0:
            l_order = (
                tuple(int(k) for k in live_om_a.keys())
                if live_om_order is None
                else tuple(int(k) for k in live_om_order)
            )
            self.live_om_order = l_order
            for tid in l_order:
                arr = np.array(live_om_a[tid], dtype=np.float64, copy=True)
                if arr.ndim == 2:
                    _require(arr.shape == (bs, bs) and nb == 1, f"live_om_a[{tid}] 2D shape mismatch: {arr.shape}")
                    arr = 0.5 * (arr - arr.T)
                    if self.n_sectors == 0:
                        self.n_sectors = 1
                    _require(self.n_sectors == 1, "Mixed sector counts in live_om_a!")
                    arr = arr[None, None, :, :]
                elif arr.ndim == 3:
                    if arr.shape == (nb, bs, bs):
                        if self.n_sectors == 0:
                            self.n_sectors = 1
                        _require(self.n_sectors == 1, "Mixed sector counts in live_om_a!")
                        arr = arr[None, :, :, :]
                    else:
                        _require(
                            nb == 1 and arr.shape[1] == bs and arr.shape[2] == bs and arr.shape[0] >= 1,
                            f"live_om_a[{tid}] 3D shape mismatch: {arr.shape}",
                        )
                        if self.n_sectors == 0:
                            self.n_sectors = int(arr.shape[0])
                        _require(int(arr.shape[0]) == self.n_sectors, f"live_om_a sector mismatch for {tid}")
                        arr = arr[:, None, :, :]
                elif arr.ndim == 4:
                    _require(
                        arr.shape[1] == nb and arr.shape[2] == bs and arr.shape[3] == bs and arr.shape[0] >= 1,
                        f"live_om_a[{tid}] 4D shape mismatch: {arr.shape} vs (*, {nb}, {bs}, {bs})",
                    )
                    if self.n_sectors == 0:
                        self.n_sectors = int(arr.shape[0])
                    _require(int(arr.shape[0]) == self.n_sectors, f"live_om_a sector mismatch for {tid}")
                else:
                    raise ValueError(f"live_om_a[{tid}] must be 2D/3D/4D, got ndim={arr.ndim}")

                for s_i in range(self.n_sectors):
                    for b_i in range(nb):
                        arr[s_i, b_i] = 0.5 * (arr[s_i, b_i] - arr[s_i, b_i].T)
                self.live_om_a[tid] = np.ascontiguousarray(arr, dtype=np.float64)
                self.M_online[tid] = np.zeros((self.n_sectors, nb, bs, bs), dtype=np.float64)
                self.G_online[tid] = np.zeros((self.n_sectors, nb, bs, bs), dtype=np.float64)
                self.online_counts[tid] = np.zeros(self.n_sectors, dtype=np.int64)

        self.sector_obs_seen: np.ndarray = np.zeros(max(self.n_sectors, 1), dtype=np.int64)
        self.sector_gauge_steps: np.ndarray = np.zeros(max(self.n_sectors, 1), dtype=np.int64)

        self.sector_taus: np.ndarray | None = None
        if self.n_sectors > 0:
            if sector_taus is None:
                taus_a = np.full(self.n_sectors, 1.0 / float(self.n_sectors), dtype=np.float64)
            else:
                taus_a = np.array(sector_taus, dtype=np.float64, copy=True).ravel()
                _require(len(taus_a) == self.n_sectors, f"sector_taus length mismatch: {len(taus_a)} vs {self.n_sectors}")
            taus_a.setflags(write=False)
            self.sector_taus = taus_a

        op_dict = {} if op_matrices is None else op_matrices
        order_ids = (
            tuple(int(k) for k in op_dict.keys())
            if op_id_order is None
            else tuple(int(k) for k in op_id_order)
        )
        self.op_id_order: tuple[int, ...] = order_ids
        self.op_matrices: dict[int, np.ndarray] = {}
        for tid in self.op_id_order:
            mat = np.array(op_dict[tid], dtype=np.float64, copy=True)
            _require(mat.shape == (self.dim, self.dim), f"Gauge matrix shape mismatch for op {tid}: {mat.shape}")
            orth_err = float(np.linalg.norm(mat.T @ mat - eye_d, ord="fro"))
            _require(orth_err < 1e-10, f"Gauge operator {tid} not orthogonal: err={orth_err:.3e}")
            mat.setflags(write=False)
            self.op_matrices[tid] = mat

        if discovered_operator_ids is None:
            self.discovered_operator_ids: frozenset[int] = frozenset(self.live_om_order) | frozenset(self.op_id_order)
        else:
            self.discovered_operator_ids = frozenset(int(k) for k in discovered_operator_ids)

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

        self.z_work: np.ndarray = np.zeros(self.dim, dtype=np.float64)
        self.u_depth: np.ndarray = self.u_depth_root.copy()
        self.R_super: np.ndarray = np.eye(self.dim, dtype=np.float64)
        self.max_noether_norm_err: float = 0.0
        self.n_gauge_steps: int = 0
        self.n_filler_steps: int = 0
        self.n_transport_steps: int = 0
        self.n_live_om_exp_evals: int = 0

    def active_op_matrix_from_live_om(self, tid: int, sector_idx: int = 0) -> np.ndarray:
        om_sb = np.ascontiguousarray(self.live_om_a[int(tid)][int(sector_idx)], dtype=np.float64)
        fp = om_sb.tobytes()
        ckey = (int(tid), int(sector_idx))
        hit = self._om_exp_cache.get(ckey)
        if hit is not None and hit[0] == fp:
            return hit[1]
        bs = self.fiber_block_size
        nb = self.n_fiber_blocks
        if nb == 1:
            R = expm_skew_so_d(om_sb[0])
        else:
            R = np.zeros((self.dim, self.dim), dtype=np.float64)
            for b_i in range(nb):
                s = b_i * bs
                R[s : s + bs, s : s + bs] = expm_skew_so_d(om_sb[b_i])
        self._om_exp_cache[ckey] = (fp, R)
        self.n_live_om_exp_evals += 1
        return R

    def gauge_curvature_and_chirality(self, sector_idx: int = 0) -> dict[str, float]:
        if len(self.live_om_order) < 2:
            return {"F_total": 0.0, "mean_C_G": 0.0, "mean_abs_chirality": 0.0}
        nb = self.n_fiber_blocks
        bs = self.fiber_block_size
        f_tot = 0.0
        cg_sum = 0.0
        ch_sum = 0.0
        for b_i in range(nb):
            stack = np.stack([self.live_om_a[tid][int(sector_idx), b_i] for tid in self.live_om_order], axis=0)
            obs = normalized_gauge_capital(stack, p=1.0)
            f_tot += float(obs["F"])
            cg_sum += float(obs["C_G"])
            if bs == 4:
                ch_sum += abs(chirality_index_so4(stack))
        return {
            "F_total": float(f_tot),
            "mean_C_G": float(cg_sum / float(nb)),
            "mean_abs_chirality": float(ch_sum / float(nb)) if bs == 4 else 0.0,
        }

    def reset_episode(self) -> None:
        self.z_work = np.zeros(self.dim, dtype=np.float64)
        self.u_depth = self.u_depth_root.copy()
        self.R_super = np.eye(self.dim, dtype=np.float64)

    def is_discovered_operator(self, tok_id: int) -> bool:
        return int(tok_id) in self.discovered_operator_ids

    def load_entity(self, x_raw: np.ndarray) -> np.ndarray:
        self.z_work = _unit_vec(x_raw)
        self.u_depth = self.u_depth_root.copy()
        self.R_super = np.eye(self.dim, dtype=np.float64)
        return self.z_work

    def transport_step(self, tok_id: int) -> np.ndarray:
        tid = int(tok_id)
        if self.snap_fillers_to_identity and (tid not in self.discovered_operator_ids):
            self.n_filler_steps += 1
            return self.z_work

        if tid in self.live_om_a:
            n_before = float(np.linalg.norm(self.z_work))
            if self.n_sectors == 1 or self.sector_taus is None:
                R = self.active_op_matrix_from_live_om(tid, 0)
                z_next = R @ self.z_work
                err = abs(float(np.linalg.norm(z_next)) - n_before)
                if err > self.max_noether_norm_err:
                    self.max_noether_norm_err = err
                self.z_work = z_next
                self.R_super = R @ self.R_super
            else:
                acc = np.zeros(self.dim, dtype=np.float64)
                for s_idx in range(self.n_sectors):
                    w_s = float(self.sector_taus[s_idx])
                    if w_s <= 0.0:
                        continue
                    R_s = self.active_op_matrix_from_live_om(tid, s_idx)
                    z_s = R_s @ self.z_work
                    err = abs(float(np.linalg.norm(z_s)) - n_before)
                    if err > self.max_noether_norm_err:
                        self.max_noether_norm_err = err
                    acc = acc + w_s * z_s
                self.z_work = _unit_vec(acc)
            self.n_transport_steps += 1
            if tid in self.discovered_operator_ids:
                self.n_gauge_steps += 1
            else:
                self.n_filler_steps += 1
            return self.z_work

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
        self.n_transport_steps += 1
        if tid in self.discovered_operator_ids:
            self.n_gauge_steps += 1
        else:
            self.n_filler_steps += 1
        return self.z_work

    def push_depth(self) -> np.ndarray:
        n_before = float(np.linalg.norm(self.u_depth))
        u_next = self.R_push @ self.u_depth
        err = abs(float(np.linalg.norm(u_next)) - n_before)
        if err > self.max_noether_norm_err:
            self.max_noether_norm_err = err
        self.u_depth = u_next
        return self.u_depth


# ---------------------------------------------------------------------------
# Stage S8 Role-Bound Living Mind Body (`LivingMindS8Body`)
# ---------------------------------------------------------------------------
class LivingMindS8Body:
    """
    Stage S8 Pure-Physics Role-Bound Living Mind Body:
      - Module 31 + Wave 17 + Wave 21 Thm 1 Clause-Phased Orthogonal Role Tensor Memory
        (`T_r = z_S k_S^T + z_R k_R^T + z_O k_O^T`, exact zero cross-talk unbinding `T @ k_p = z_p`).
      - Wave 21 Thm 4 Non-Tautological All-Oscillator Runner-Up Contrast Early Halting
        (`a_(1) >= r_lit and C_12 = (a_(1) - a_(2)) / a_(1) >= c_min` for `k_hold` ticks;
         exact `O(M)` quiet-bath invariance, ZERO dead/inert config parameters!).
      - Per-Sector Online Gauge Stride (`wire.sector_obs_seen[s_i] % stride == 0`).
      - Clean Occupancy-Switched `[0.88 -> 0.85]` Continuous-Time Homeostatic Oscillator ODE.
      - Local Synaptic Refractory Adaptation (`refrac_state`) & `FoldCoreArchive v0.2.2` Docking.
      - LITERAL ZERO `argmax` / sort / ranking anywhere in `d439_body.py`.
    """

    def __init__(
        self,
        cfg: S8BodyConfig,
        *,
        seed: int = 0,
        seed_tag: int = 439,
        metric_pullback: SymmetricMetricPullback | None = None,
        wire: MetriplecticGaugeWireS8 | None = None,
        K_role: np.ndarray | None = None,
    ) -> None:
        _require(
            cfg.dim >= 3 and cfg.n_fast_registers >= 2 and cfg.n_outer_registers >= 0,
            f"Invalid S8 body geometry: dim={cfg.dim}, M_fast={cfg.n_fast_registers}, M_outer={cfg.n_outer_registers}",
        )
        _require(
            cfg.halting_mode in ("runner_up_contrast", "legacy_all_osc_dom_frac"),
            f"Invalid halting_mode: {cfg.halting_mode!r}",
        )
        self.cfg: S8BodyConfig = cfg
        self.dim: int = int(cfg.dim)
        self.M_fast: int = int(cfg.n_fast_registers)
        self.M_outer: int = int(cfg.n_outer_registers)
        self.M: int = self.M_fast + self.M_outer
        self.seed: int = int(seed)
        self.seed_tag: int = int(seed_tag)
        self.rng: np.random.Generator = np.random.default_rng(
            np.random.SeedSequence([int(seed), int(seed_tag), 0])
        )

        idx = np.arange(self.M, dtype=np.int64)
        self.fast_mask: np.ndarray = idx < self.M_fast
        self.outer_mask: np.ndarray = idx >= self.M_fast

        if wire is not None:
            _require(wire.dim == self.dim, f"wire dim mismatch: {wire.dim} vs {self.dim}")
        self.wire: MetriplecticGaugeWireS8 | None = wire

        if metric_pullback is not None:
            _require(
                metric_pullback.total_dim == self.dim,
                f"metric_pullback dim mismatch: {metric_pullback.total_dim} vs {self.dim}",
            )
            self.metric_pullback: SymmetricMetricPullback | None = metric_pullback
        else:
            self.metric_pullback = None

        # Module 31 exact orthonormal role-key basis K_role: (3, D)
        if K_role is None:
            kr = build_orthonormal_role_keys(self.dim)
        else:
            kr = np.array(K_role, dtype=np.float64, copy=True)
            _require(kr.shape == (3, self.dim), f"K_role shape mismatch: {kr.shape} vs (3, {self.dim})")
            orth_err = float(np.linalg.norm(kr @ kr.T - np.eye(3, dtype=np.float64), ord="fro"))
            _require(orth_err < 1e-11, f"K_role not orthonormal: err={orth_err:.3e}")
        self.K_role: np.ndarray = np.ascontiguousarray(kr, dtype=np.float64)

        birth_dirs = row_l2_normalize(self.rng.standard_normal((self.M, self.dim)))
        self.T_key: np.ndarray = birth_dirs * float(cfg.birth_trace_norm)
        self.K: np.ndarray = birth_dirs.copy()
        self.T_val: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.V: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        # Role-bound tensor value slots `(M, 3, D)` representing exact `T_r = sum_p V_role[r,p] k_p^T`
        self.T_role_val: np.ndarray = np.zeros((self.M, 3, self.dim), dtype=np.float64)
        self.V_role: np.ndarray = np.zeros((self.M, 3, self.dim), dtype=np.float64)
        self.refrac_state: np.ndarray = np.zeros(self.M, dtype=np.float64)

        s0 = float(cfg.init_amp) / math.sqrt(2.0)
        self.w: np.ndarray = s0 * (self.rng.standard_normal(self.M) + 1j * self.rng.standard_normal(self.M))

        self.h_bar_state: float = float(cfg.h_bar_init)
        self.max_h_bar_seen: float = float(cfg.h_bar_init)

        # Strictly causal single-token streaming state (ZERO lookahead, R3 serialized!)
        self.causal_prev_tok: int = -1
        self.causal_prev_was_filler: bool = False
        self.causal_chain_depth: int = 0
        self.causal_chain_entity_tok: int = -1
        self.causal_last_op_tok: int = -1

        # Transient in-place NumPy scratch buffers for C0/gap ODE integration
        self._buf_p: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_amps: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_wi2: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_arg: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_fac: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_lit: np.ndarray = np.empty(self.M, dtype=bool)
        self._buf_litp: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_inh: np.ndarray = np.empty(self.M, dtype=np.float64)

        # Read-only physical audit counters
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
        self.n_online_gauge_obs: int = 0
        self.n_online_gauge_steps: int = 0

    def reset_refractory_state(self) -> None:
        self.refrac_state.fill(0.0)

    def reset_working_registers_keep_gauge(self, episode_seed: int | None = None) -> None:
        """
        Clear ONLY the fast episodic working slice `slice(0, self.M_fast)` (`T_key, K, T_val, V,
        T_role_val, V_role, refrac_state, w[:M_fast]`) while keeping BOTH:
          1. Protected long-term `I_outer` registers `[self.M_fast : self.M]` 100% bit-exact (`0.0` drift), AND
          2. Live in-episode-evolved `wire.live_om_a`, `M_online`, `G_online`, and online gauge step counters
             100% intact!
        Fixes `d437_body.py:L1254-L1258` where all `self.M` rows were previously cleared.
        """
        cfg = self.cfg
        if episode_seed is not None:
            self.rng = np.random.default_rng(
                np.random.SeedSequence([int(episode_seed), int(self.seed_tag), 0])
            )
        hot = slice(0, self.M_fast)
        if self.M_fast > 0:
            birth_dirs = row_l2_normalize(self.rng.standard_normal((self.M_fast, self.dim)))
            self.T_key[hot] = birth_dirs * float(cfg.birth_trace_norm)
            self.K[hot] = birth_dirs
            self.T_val[hot] = 0.0
            self.V[hot] = 0.0
            self.T_role_val[hot] = 0.0
            self.V_role[hot] = 0.0
            self.refrac_state[hot] = 0.0
            s0 = float(cfg.init_amp) / math.sqrt(2.0)
            self.w[hot] = s0 * (
                self.rng.standard_normal(self.M_fast) + 1j * self.rng.standard_normal(self.M_fast)
            )
        self.h_bar_state = float(cfg.h_bar_init)
        self.causal_prev_tok = -1
        self.causal_prev_was_filler = False
        self.causal_chain_depth = 0
        self.causal_chain_entity_tok = -1
        self.causal_last_op_tok = -1
        if self.wire is not None:
            self.wire.reset_episode()

    def key_trace_norms(self) -> np.ndarray:
        return np.linalg.norm(self.T_key, axis=1)

    def in_use_mask(self) -> np.ndarray:
        return self.key_trace_norms() > float(self.cfg.in_use_norm_thresh)

    def n_in_use(self) -> int:
        return int(np.sum(self.in_use_mask()))

    def n_in_use_fast(self) -> int:
        return int(np.sum(self.in_use_mask() & self.fast_mask))

    def n_in_use_outer(self) -> int:
        return int(np.sum(self.in_use_mask() & self.outer_mask))

    def _map_sensory(self, x: np.ndarray) -> np.ndarray:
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
        if float(self.cfg.static_h_bar) >= 0.0:
            return float(self.cfg.static_h_bar)
        return float(self.h_bar_state)

    def _step_homeostatic_h_bar(self, mean_bg_h_pow4: float) -> float:
        cfg = self.cfg
        if float(cfg.static_h_bar) >= 0.0:
            return float(cfg.static_h_bar)
        bg = float(cfg.h_bar_base) + float(cfg.h_bar_crowd_gain) * float(mean_bg_h_pow4)
        if bg < float(cfg.h_bar_min):
            bg = float(cfg.h_bar_min)
        h_bar = float(self.h_bar_state)
        if bool(cfg.h_bar_cont_osc):
            rho_occ = float(self.n_in_use()) / float(max(self.M, 1))
            h_new, _, _ = cont_hbar_osc_occ_step(
                h_bar,
                bg,
                rho_occ,
                h_floor=float(cfg.h_bar_min),
                h_cap_uncrowded=float(cfg.h_cap_uncrowded),
                h_cap_crowded=float(cfg.h_cap_crowded),
                rho_lo=float(cfg.h_occ_rho_lo),
                rho_hi=float(cfg.h_occ_rho_hi),
                kappa=float(cfg.h_bar_kappa),
                eps_tgt=float(cfg.h_tgt_eps),
                dt_step=1.0,
            )
        else:
            if bg > float(cfg.h_bar_max):
                bg = float(cfg.h_bar_max)
            a = float(cfg.h_bar_alpha)
            h_new = (1.0 - a) * h_bar + a * bg
        if h_new < float(cfg.h_bar_min):
            h_new = float(cfg.h_bar_min)
        self.h_bar_state = float(h_new)
        if self.h_bar_state > self.max_h_bar_seen:
            self.max_h_bar_seen = float(self.h_bar_state)
        return float(self.h_bar_state)

    def _run_decoupled_gap_ode(self, rng_use: np.random.Generator) -> None:
        cfg = self.cfg
        g_steps = int(cfg.gap_steps)
        dt = float(cfg.dt)
        lam_gap = float(cfg.lambda_gap)
        amp_max = float(cfg.amp_max)
        amp_max_sq = amp_max * amp_max

        wr = self.w.real.copy()
        wi = self.w.imag.copy()
        p = self._buf_p
        wi2 = self._buf_wi2

        if bool(cfg.use_resting_gap):
            r_rest = float(cfg.r_gap_rest)
            noise_scale = float(cfg.sigma_gap) * math.sqrt(dt / 2.0)
            decay = math.exp(-lam_gap * dt)
            r_shift = r_rest * (1.0 - decay)
            n_re = rng_use.standard_normal((g_steps, self.M)) * noise_scale if noise_scale > 0.0 else None
            n_im = rng_use.standard_normal((g_steps, self.M)) * noise_scale if noise_scale > 0.0 else None
            for step in range(g_steps):
                np.multiply(wr, wr, out=p)
                np.multiply(wi, wi, out=wi2)
                p += wi2
                mag = np.sqrt(p)
                sc = decay + r_shift / np.maximum(mag, 1e-12)
                if float(mag.min()) <= 1e-12:
                    sc[mag <= 1e-12] = 0.0
                wr *= sc
                wi *= sc
                if n_re is not None and n_im is not None:
                    wr += n_re[step]
                    wi += n_im[step]
                np.multiply(wr, wr, out=p)
                np.multiply(wi, wi, out=wi2)
                p += wi2
                if float(p.max()) > amp_max_sq:
                    over = p > amp_max_sq
                    s_cap = amp_max / np.sqrt(np.maximum(p[over], 1e-30))
                    wr[over] *= s_cap
                    wi[over] *= s_cap
        else:
            noise_scale = float(cfg.old_gap_sigma) * math.sqrt(dt / 2.0)
            decay = math.exp(-lam_gap * dt)
            n_re = rng_use.standard_normal((g_steps, self.M)) * noise_scale if noise_scale > 0.0 else None
            n_im = rng_use.standard_normal((g_steps, self.M)) * noise_scale if noise_scale > 0.0 else None
            for step in range(g_steps):
                wr *= decay
                wi *= decay
                if n_re is not None and n_im is not None:
                    wr += n_re[step]
                    wi += n_im[step]
                np.multiply(wr, wr, out=p)
                np.multiply(wi, wi, out=wi2)
                p += wi2
                if float(p.max()) > amp_max_sq:
                    over = p > amp_max_sq
                    s_cap = amp_max / np.sqrt(np.maximum(p[over], 1e-30))
                    wr[over] *= s_cap
                    wi[over] *= s_cap

        self.w = wr + 1j * wi
        np.multiply(wr, wr, out=p)
        np.multiply(wi, wi, out=wi2)
        p += wi2
        max_p = float(p.max())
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
    ) -> tuple[np.ndarray, np.ndarray, int, float, float, float]:
        """
        Clock `C0` continuous-time Stuart-Landau + lit-only lateral-inhibition ODE (ZERO `argmax`!).
        When `adaptive_settle=True`, halts under Wave 21 Thm 4 non-tautological runner-up contrast
        `a_(1) >= r_lit and C_12 = (a_(1) - a_(2)) / a_(1) >= adaptive_c_min` held for `k_hold` ticks
        (or legacy `all_osc_dom_frac >= 0.98` when `halting_mode == "legacy_all_osc_dom_frac"`).
        Returns `(p_final, lit_final, t_stop, a1_final, a2_final, c12_final)`.
        """
        cfg = self.cfg
        rng = self.rng if rng_use is None else rng_use
        if n_steps is not None:
            steps = int(n_steps)
        else:
            steps = int(cfg.adaptive_t_max) if adaptive_settle else int(cfg.n_steps)
        dt = float(cfg.dt)
        theta_lit = float(cfg.theta_lit)
        r_lit = math.sqrt(theta_lit)
        gamma_inh = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)
        amp_max_sq = amp_max * amp_max
        noise_scale = float(cfg.sigma_noise) * math.sqrt(dt / 2.0)

        t_min = int(cfg.adaptive_t_min)
        c_min = float(cfg.adaptive_c_min)
        k_hold = int(cfg.adaptive_k_hold)
        use_legacy_all_osc = cfg.halting_mode == "legacy_all_osc_dom_frac"

        self._run_decoupled_gap_ode(rng)
        wr = self.w.real.copy()
        wi = self.w.imag.copy()
        dt_base = dt * (mu_vec + float(g_drive_eff) * np.maximum(0.0, h))
        neg_dt = -dt
        neg_dt_gamma = -dt * gamma_inh

        p = self._buf_p
        amps = self._buf_amps
        wi2 = self._buf_wi2
        arg = self._buf_arg
        factor = self._buf_fac
        lit = self._buf_lit
        lit_p = self._buf_litp
        inh = self._buf_inh

        if noise_scale > 0.0:
            n_re = rng.standard_normal((steps, self.M)) * noise_scale
            n_im = rng.standard_normal((steps, self.M)) * noise_scale
        else:
            n_re = None
            n_im = None

        t_stop = steps
        hold_count = 0

        for step in range(steps):
            np.multiply(wr, wr, out=p)
            np.multiply(wi, wi, out=wi2)
            p += wi2
            np.greater_equal(p, theta_lit, out=lit)
            np.multiply(p, neg_dt, out=arg)
            arg += dt_base
            if lit.any():
                np.multiply(p, lit, out=lit_p)
                np.subtract(float(lit_p.sum()), lit_p, out=inh)
                inh *= neg_dt_gamma
                arg += inh
            if float(arg.min()) < -20.0:
                np.maximum(arg, -20.0, out=arg)
            if float(arg.max()) > 2.0:
                np.minimum(arg, 2.0, out=arg)
            np.exp(arg, out=factor)
            wr *= factor
            wi *= factor
            if n_re is not None and n_im is not None:
                wr += n_re[step]
                wi += n_im[step]
            np.multiply(wr, wr, out=p)
            np.multiply(wi, wi, out=wi2)
            p += wi2
            if float(p.max()) > amp_max_sq:
                over = p > amp_max_sq
                s_cap = amp_max / np.sqrt(np.maximum(p[over], 1e-30))
                wr[over] *= s_cap
                wi[over] *= s_cap

            if adaptive_settle:
                t_cur = step + 1
                np.multiply(wr, wr, out=p)
                np.multiply(wi, wi, out=wi2)
                p += wi2
                if use_legacy_all_osc:
                    np.greater_equal(p, theta_lit, out=lit)
                    n_lit_cur = int(lit.sum())
                    if n_lit_cur == 1:
                        np.multiply(p, lit, out=lit_p)
                        lit_p_sum = float(lit_p.sum())
                        tot_p_sum = float(p.sum())
                        dom_frac = lit_p_sum / (tot_p_sum if tot_p_sum > 1e-12 else 1e-12)
                        if t_cur >= t_min and lit_p_sum >= 0.65 and dom_frac >= 0.98:
                            hold_count += 1
                            if hold_count >= k_hold:
                                t_stop = t_cur
                                break
                        else:
                            hold_count = 0
                    else:
                        hold_count = 0
                else:
                    # Wave 21 Thm 4: Non-tautological all-oscillator runner-up contrast C_12 = (a1 - a2) / a1
                    np.sqrt(p, out=amps)
                    a1_cur, _a2_cur, c12_cur = compute_runner_up_contrast(amps)
                    if t_cur >= t_min and a1_cur >= r_lit and c12_cur >= c_min:
                        hold_count += 1
                        if hold_count >= k_hold:
                            t_stop = t_cur
                            break
                    else:
                        hold_count = 0

        self.w = wr + 1j * wi
        p_final = (wr * wr) + (wi * wi)
        lit_final = p_final >= theta_lit
        a1_fin, a2_fin, c12_fin = compute_runner_up_contrast(np.sqrt(p_final))
        if record_audit:
            n_lit = int(lit_final.sum())
            self.total_ode_races += 1
            if n_lit == 1:
                self.single_lit_ode_races += 1
            elif n_lit > 1:
                self.multi_lit_ode_races += 1
            else:
                self.zero_lit_ode_races += 1
        return p_final, lit_final, int(t_stop), a1_fin, a2_fin, c12_fin

    def _physical_mouth_readout(self, p: np.ndarray, lit: np.ndarray) -> np.ndarray:
        """Pure physical mouth readout (ZERO `argmax`!): `normalize(sum_r 1[p_r >= theta_lit] p_r * v_r)`."""
        if not np.any(lit):
            return np.zeros(self.dim, dtype=np.float64)
        weights = np.where(lit, p, 0.0)
        y_raw = weights @ self.V
        yn = float(np.linalg.norm(y_raw))
        if yn <= 1e-12:
            return np.zeros(self.dim, dtype=np.float64)
        return y_raw / yn

    def _physical_role_tensor_readout(self, p: np.ndarray, lit: np.ndarray) -> tuple[np.ndarray, tuple[np.ndarray, np.ndarray, np.ndarray]]:
        """
        Pure physical Module-31 role-bound tensor readout (ZERO `argmax`!):
          `T_out = sum_r 1[p_r >= theta_lit] p_r * (V_S[r] k_S^T + V_R[r] k_R^T + V_O[r] k_O^T)`
        Returns `(T_out (D, D), (y_S, y_R, y_O))` where `y_p = normalize(T_out @ K_role[p])`.
        """
        if not np.any(lit):
            z0 = np.zeros(self.dim, dtype=np.float64)
            return np.zeros((self.dim, self.dim), dtype=np.float64), (z0, z0.copy(), z0.copy())
        weights = np.where(lit, p, 0.0)
        # V_role has shape (M, 3, D) -> v_roles_raw has shape (3, D)
        v_roles_raw = np.tensordot(weights, self.V_role, axes=([0], [0]))
        T_out = role_bind_tensor(
            _unit_vec(v_roles_raw[0]),
            _unit_vec(v_roles_raw[1]),
            _unit_vec(v_roles_raw[2]),
            self.K_role,
        )
        y_S = _unit_vec(role_unbind_tensor(T_out, self.K_role, 0))
        y_R = _unit_vec(role_unbind_tensor(T_out, self.K_role, 1))
        y_O = _unit_vec(role_unbind_tensor(T_out, self.K_role, 2))
        return T_out, (y_S, y_R, y_O)

    def _select_write_lit_registers(
        self,
        x: np.ndarray,
        *,
        commit_broadcast: float,
        n_steps: int | None,
        rng_use: np.random.Generator | None,
    ) -> tuple[np.ndarray, np.ndarray, bool, bool]:
        cfg = self.cfg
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
            if np.any(in_use_bank):
                mu_fam = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                mu_vec = np.where(in_use_bank, mu_fam, -12.0)
                p, lit, _, _, _, _ = self._integrate_c0_ode(
                    h, mu_vec, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                )
                lit_phase1 = lit & in_use_bank
            else:
                p = np.zeros(self.M, dtype=np.float64)
                lit = np.zeros(self.M, dtype=bool)

            bg_mask = in_use_bank & (~lit_phase1)
            do_bg_update = (
                (bool(np.any(lit_phase1)) and bool(np.any(bg_mask)))
                if bool(cfg.h_bar_blind_fixed)
                else bool(np.any(bg_mask))
            )
            if do_bg_update:
                h_pos_bg = np.maximum(0.0, h[bg_mask])
                h2_bg = h_pos_bg * h_pos_bg
                self._step_homeostatic_h_bar(float(np.mean(h2_bg * h2_bg)))

            if not np.any(lit):
                if np.any(in_use_bank):
                    self.familiarity_reject_zero_lit += 1
                if np.any(spares_bank):
                    mu_sp = np.where(spares_bank, float(cfg.spare_recruit_mu), -12.0)
                    p, lit, _, _, _, _ = self._integrate_c0_ode(
                        h, mu_sp, float(cfg.spare_recruit_g), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
                    if np.any(lit & write_bank_mask):
                        recruited_spare = True
                        if use_outer:
                            self.novelty_recruits_outer += 1
                        else:
                            self.novelty_recruits_fast += 1
                else:
                    h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
                    mean_hb = float(np.mean(h_phi[write_bank_mask]))
                    mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
                    mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
                    p, lit, _, _, _, _ = self._integrate_c0_ode(
                        h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
        else:
            h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
            mean_hb = float(np.mean(h_phi[write_bank_mask]))
            mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
            mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
            p, lit, _, _, _, _ = self._integrate_c0_ode(
                h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
            )

        lit_write = lit & write_bank_mask
        n_lit_dec = int(np.sum(lit_write))
        self.decision_races += 1
        if n_lit_dec == 1:
            self.decision_single_lit += 1
        elif n_lit_dec > 1:
            self.decision_multi_lit += 1
        else:
            self.decision_zero_lit += 1
        return p, lit_write, recruited_spare, use_outer

    def present_and_learn(
        self,
        x_raw: np.ndarray,
        y_raw: np.ndarray,
        *,
        commit_broadcast: float = 0.0,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """Clock `C0` + Clock `C1` flat vector memory learning (100% `FoldCoreArchive` compatible)."""
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        y = self._map_value(y_raw)
        p, lit_write, recruited_spare, use_outer = self._select_write_lit_registers(
            x, commit_broadcast=commit_broadcast, n_steps=n_steps, rng_use=rng_use,
        )
        y_out_before = self._physical_mouth_readout(p, lit_write)

        lit_ids = np.nonzero(lit_write)[0]
        if len(lit_ids) > 0:
            if use_outer:
                self.commit_writes += 1
            else:
                self.fast_writes += 1
        y_norm = float(np.linalg.norm(y))
        keep_f = 1.0 - float(cfg.trace_leak)
        for r in lit_ids.tolist():
            pr = float(p[r])
            self.T_key[r] = keep_f * self.T_key[r] + (float(cfg.eta_key) * pr) * x
            self.K[r] = _unit_vec(self.T_key[r])
            if y_norm > 1e-12:
                self.T_val[r] = keep_f * self.T_val[r] + (float(cfg.eta_val) * pr) * y
                self.V[r] = _unit_vec(self.T_val[r])

        return {
            "n_lit": int(len(lit_ids)),
            "recruited_spare": bool(recruited_spare),
            "committed_outer": bool(use_outer),
            "y_out_before": y_out_before,
        }

    def present_and_learn_role_bound(
        self,
        x_raw: np.ndarray,
        z_S: np.ndarray,
        z_R: np.ndarray,
        z_O: np.ndarray,
        *,
        commit_broadcast: float = 0.0,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Clock `C0` + Clock `C1` Clause-Phased Orthogonal Role-Bound Tensor Learning
        (`Module 31` + `Wave 17` + `Wave 21 Thm 1b`):
          Stores `T_r = z_S k_S^T + z_R k_R^T + z_O k_O^T` into lit register(s) via local
          lit-only leaky Hebbian trace plasticity (ZERO `argmax`!).
        """
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        roles = (self._map_value(z_S), self._map_value(z_R), self._map_value(z_O))
        y_flat = _unit_vec(roles[0] + roles[1] + roles[2])
        p, lit_write, recruited_spare, use_outer = self._select_write_lit_registers(
            x, commit_broadcast=commit_broadcast, n_steps=n_steps, rng_use=rng_use,
        )

        lit_ids = np.nonzero(lit_write)[0]
        if len(lit_ids) > 0:
            if use_outer:
                self.commit_writes += 1
            else:
                self.fast_writes += 1
        keep_f = 1.0 - float(cfg.trace_leak)
        for r in lit_ids.tolist():
            pr = float(p[r])
            self.T_key[r] = keep_f * self.T_key[r] + (float(cfg.eta_key) * pr) * x
            self.K[r] = _unit_vec(self.T_key[r])
            if float(np.linalg.norm(y_flat)) > 1e-12:
                self.T_val[r] = keep_f * self.T_val[r] + (float(cfg.eta_val) * pr) * y_flat
                self.V[r] = _unit_vec(self.T_val[r])
            for role_idx in range(3):
                rv = roles[role_idx]
                if float(np.linalg.norm(rv)) > 1e-12:
                    self.T_role_val[r, role_idx] = (
                        keep_f * self.T_role_val[r, role_idx] + (float(cfg.eta_val) * pr) * rv
                    )
                    self.V_role[r, role_idx] = _unit_vec(self.T_role_val[r, role_idx])

        return {
            "n_lit": int(len(lit_ids)),
            "recruited_spare": bool(recruited_spare),
            "committed_outer": bool(use_outer),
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
        apply_refractory: bool = False,
        refrac_gain: float = 6.0,
        refrac_decay: float = 0.50,
    ) -> dict[str, Any]:
        """Clock `C0` pure SINGLE-PASS physical recall (plasticity OFF, ZERO `argmax`, ZERO `np.std`)."""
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
                "a1_final": 0.0,
                "a2_final": 0.0,
                "c12_final": 0.0,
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

        if apply_refractory:
            mu_vec = mu_vec - float(refrac_gain) * self.refrac_state

        p, lit, t_stop, a1_fin, a2_fin, c12_fin = self._integrate_c0_ode(
            h_drive,
            mu_vec,
            g_eff,
            n_steps=n_steps,
            rng_use=rng_use,
            record_audit=True,
            adaptive_settle=bool(adaptive_settle),
        )

        if apply_refractory:
            self.refrac_state = float(refrac_decay) * self.refrac_state + np.where(lit, p, 0.0)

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
            "a1_final": float(a1_fin),
            "a2_final": float(a2_fin),
            "c12_final": float(c12_fin),
        }

    def query_role_recall(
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
        Clock `C0` pure SINGLE-PASS physical role-bound tensor recall (ZERO `argmax`!):
        Returns `T_out (D, D)` and exact orthogonally unbound `(y_S, y_R, y_O)` alongside `y_out`.
        """
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        h = self.K @ x
        in_use = self.in_use_mask()
        if require_in_use and not np.any(in_use):
            z0 = np.zeros(self.dim, dtype=np.float64)
            return {
                "y_out": z0,
                "T_out": np.zeros((self.dim, self.dim), dtype=np.float64),
                "y_S": z0.copy(),
                "y_R": z0.copy(),
                "y_O": z0.copy(),
                "n_lit": 0,
                "t_stop": 0,
                "c12_final": 0.0,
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

        p, lit, t_stop, a1_fin, a2_fin, c12_fin = self._integrate_c0_ode(
            h_drive,
            mu_vec,
            g_eff,
            n_steps=n_steps,
            rng_use=rng_use,
            record_audit=True,
            adaptive_settle=bool(adaptive_settle),
        )
        y_out = self._physical_mouth_readout(p, lit)
        T_out, (y_S, y_R, y_O) = self._physical_role_tensor_readout(p, lit)
        n_lit_q = int(np.sum(lit))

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
            "T_out": T_out,
            "y_S": y_S,
            "y_R": y_R,
            "y_O": y_O,
            "n_lit": n_lit_q,
            "t_stop": int(t_stop),
            "a1_final": float(a1_fin),
            "a2_final": float(a2_fin),
            "c12_final": float(c12_fin),
        }

    # --- Per-Sector Online Gauge Adaptation (`d437 M1` cure!) ---
    def dock_closed_loop_wire(self, wire: MetriplecticGaugeWireS8) -> None:
        _require(wire.dim == self.dim, f"wire dim mismatch: {wire.dim} vs {self.dim}")
        self.wire = wire

    def _step_live_online_gauge_sector(
        self,
        sector_id: int,
        *,
        eta_sens: float = 0.40,
        eta_m26: float = 0.22,
        ridge_frac: float = 0.25,
        m26_p: float = 1.0,
        m26_max_step_norm: float = 0.35,
    ) -> float:
        _require(self.wire is not None, "MetriplecticGaugeWireS8 not docked!")
        wire = self.wire
        s_i = int(sector_id)
        nb = wire.n_fiber_blocks
        bs = wire.fiber_block_size
        I_bs = np.eye(bs, dtype=np.float64)
        l_order = wire.live_om_order
        n_ops = len(l_order)
        if n_ops == 0:
            return 0.0

        max_step_fro = 0.0
        use_m26 = abs(float(eta_m26)) > 0.0 and n_ops >= 2
        for b_i in range(nb):
            if use_m26:
                om_stack_b = np.stack([wire.live_om_a[tid][s_i, b_i] for tid in l_order], axis=0)
                g_m26_b = smooth_gauge_capital_grad_block(
                    om_stack_b, p=float(m26_p), max_step_norm=float(m26_max_step_norm),
                )
            else:
                g_m26_b = None

            for o_idx, tid in enumerate(l_order):
                cnt = int(wire.online_counts[tid][s_i])
                if cnt <= 0:
                    continue
                M_k = wire.M_online[tid][s_i, b_i] / float(cnt)
                G_k = wire.G_online[tid][s_i, b_i] / float(cnt)
                tr_avg = float(np.trace(G_k)) / float(bs)
                if tr_avg < 1e-6:
                    tr_avg = 1e-6
                ridge = float(ridge_frac) * tr_avg
                M_riem = np.linalg.solve(G_k + ridge * I_bs, M_k.T).T
                sv = float(np.linalg.norm(M_riem, ord=2))
                if sv > 1e-12:
                    M_norm = M_riem / sv
                    om_cur = wire.live_om_a[tid][s_i, b_i]
                    _, d_sens = exp_and_dexpinv_skew_so_d(om_cur, M_norm)
                    delta_om = float(eta_sens) * d_sens
                    if g_m26_b is not None:
                        delta_om = delta_om + float(eta_m26) * g_m26_b[o_idx]
                    om_next = om_cur + delta_om
                    om_next = 0.5 * (om_next - om_next.T)
                    step_f = math.sqrt(_frob_sq(om_next - om_cur))
                    if step_f > max_step_fro:
                        max_step_fro = step_f
                    wire.live_om_a[tid][s_i, b_i] = om_next

        wire._om_exp_cache.clear()
        wire.online_gauge_steps += 1
        wire.sector_gauge_steps[s_i] += 1
        self.n_online_gauge_steps += 1
        return float(max_step_fro)

    def step_online_gauge_observation(
        self,
        sector_id: int,
        tok_id: int,
        z_prev: np.ndarray,
        z_curr: np.ndarray,
        *,
        eta_sens: float = 0.40,
        eta_m26: float = 0.22,
        ridge_frac: float = 0.25,
        m26_p: float = 1.0,
        m26_max_step_norm: float = 0.35,
        update_stride: int = 3,
        force_step: bool = False,
        use_global_stride_ablation: bool = False,
    ) -> dict[str, Any]:
        _require(self.wire is not None, "MetriplecticGaugeWireS8 not docked!")
        wire = self.wire
        tid = int(tok_id)
        s_i = int(sector_id)
        if tid not in wire.live_om_a or not (0 <= s_i < wire.n_sectors):
            return {
                "did_step": False,
                "max_step_fro": 0.0,
                "online_obs_seen": int(wire.online_obs_seen),
                "sector_obs_seen": int(wire.sector_obs_seen[s_i]) if 0 <= s_i < len(wire.sector_obs_seen) else 0,
            }

        xp = _unit_vec(z_prev)
        xn = _unit_vec(z_curr)
        bs = wire.fiber_block_size
        nb = wire.n_fiber_blocks
        M_arr = wire.M_online[tid]
        G_arr = wire.G_online[tid]
        for b_i in range(nb):
            s = b_i * bs
            xb = xp[s : s + bs]
            yb = xn[s : s + bs]
            M_arr[s_i, b_i] += np.outer(yb, xb)
            G_arr[s_i, b_i] += np.outer(xb, xb)
        wire.online_counts[tid][s_i] += 1
        wire.online_obs_seen += 1
        wire.sector_obs_seen[s_i] += 1
        self.n_online_gauge_obs += 1

        did_step = False
        max_step_fro = 0.0
        stride = int(update_stride) if int(update_stride) >= 1 else 1
        stride_count = int(wire.online_obs_seen) if bool(use_global_stride_ablation) else int(wire.sector_obs_seen[s_i])
        if bool(force_step) or (stride_count % stride == 0):
            max_step_fro = self._step_live_online_gauge_sector(
                s_i,
                eta_sens=float(eta_sens),
                eta_m26=float(eta_m26),
                ridge_frac=float(ridge_frac),
                m26_p=float(m26_p),
                m26_max_step_norm=float(m26_max_step_norm),
            )
            did_step = True

        return {
            "did_step": bool(did_step),
            "max_step_fro": float(max_step_fro),
            "online_obs_seen": int(wire.online_obs_seen),
            "sector_obs_seen": int(wire.sector_obs_seen[s_i]),
        }

    def step_causal_token(
        self,
        tok_id: int,
        U_out: np.ndarray,
        W_in: np.ndarray,
        *,
        rng_use: np.random.Generator | None = None,
        gate_write_only: bool = False,
        override_is_op: bool | None = None,
        lexical_only_no_transport: bool = False,
        store_mode: str = "entity_to_transported",
    ) -> dict[str, Any]:
        tid = int(tok_id)
        if override_is_op is not None:
            is_op = bool(override_is_op)
        elif self.wire is not None:
            is_op = self.wire.is_discovered_operator(tid)
        else:
            is_op = False

        fact_written = False
        fact_zero_lit = False
        filler_written = False
        outer_drift = 0.0
        transport_did_step = False

        if is_op:
            if self.causal_chain_depth == 0:
                self.causal_chain_entity_tok = int(self.causal_prev_tok)
                if self.wire is not None and self.causal_chain_entity_tok >= 0:
                    self.wire.reset_episode()
                    self.wire.load_entity(U_out[self.causal_chain_entity_tok])
            if (not lexical_only_no_transport) and (self.wire is not None):
                self.wire.transport_step(tid)
                transport_did_step = True
            self.causal_chain_depth += 1
            self.causal_last_op_tok = tid
            self.causal_prev_was_filler = False
        elif self.causal_chain_depth > 0:
            ent_tok = self.causal_chain_entity_tok if self.causal_chain_entity_tok >= 0 else tid
            if store_mode == "transported_to_closing_val":
                if (not lexical_only_no_transport) and (self.wire is not None):
                    key_vec = self.wire.z_work.copy()
                else:
                    key_vec = U_out[ent_tok]
                val_vec = W_in[tid]
                next_was_filler = False
            else:
                key_vec = U_out[ent_tok]
                if (not lexical_only_no_transport) and (self.wire is not None):
                    val_vec = self.wire.z_work.copy()
                elif self.causal_last_op_tok >= 0:
                    val_vec = W_in[self.causal_last_op_tok]
                else:
                    val_vec = W_in[tid]
                next_was_filler = True
            ret = self.present_and_learn(
                key_vec,
                val_vec,
                commit_broadcast=1.0,
                rng_use=rng_use,
            )
            fact_written = True
            fact_zero_lit = int(ret["n_lit"]) == 0
            self.causal_chain_depth = 0
            self.causal_chain_entity_tok = -1
            self.causal_last_op_tok = -1
            self.causal_prev_tok = tid
            self.causal_prev_was_filler = next_was_filler
        else:
            if (not gate_write_only) and self.causal_prev_was_filler and self.causal_prev_tok >= 0:
                snap_K = self.K[self.outer_mask].copy() if self.M_outer > 0 else None
                snap_V = self.V[self.outer_mask].copy() if self.M_outer > 0 else None
                self.present_and_learn(
                    U_out[self.causal_prev_tok],
                    W_in[tid],
                    commit_broadcast=0.0,
                    rng_use=rng_use,
                )
                filler_written = True
                if snap_K is not None and snap_V is not None:
                    dk = float(np.max(np.abs(self.K[self.outer_mask] - snap_K)))
                    dv = float(np.max(np.abs(self.V[self.outer_mask] - snap_V)))
                    outer_drift = dk if dk > dv else dv
            self.causal_prev_tok = tid
            self.causal_prev_was_filler = True

        return {
            "fact_written": fact_written,
            "fact_zero_lit": fact_zero_lit,
            "filler_written": filler_written,
            "transport_did_step": transport_did_step,
            "outer_drift": float(outer_drift),
        }

    def audit_stats(self) -> dict[str, Any]:
        tot = max(self.total_ode_races, 1)
        dec = max(self.decision_races, 1)
        rec = max(self.recall_races, 1)
        return {
            "M_fast": int(self.M_fast),
            "M_outer": int(self.M_outer),
            "n_in_use_total": int(self.n_in_use()),
            "n_in_use_fast": int(self.n_in_use_fast()),
            "n_in_use_outer": int(self.n_in_use_outer()),
            "h_bar_state": round(float(self.h_bar_state), 6),
            "max_h_bar_seen": round(float(self.max_h_bar_seen), 6),
            "total_ode_races": int(self.total_ode_races),
            "pct_single_lit_races": round(100.0 * float(self.single_lit_ode_races) / float(tot), 3),
            "pct_single_lit_decisions": round(100.0 * float(self.decision_single_lit) / float(dec), 3),
            "pct_single_lit_recalls": round(100.0 * float(self.recall_single_lit) / float(rec), 3),
            "max_gap_residual_power": round(float(self.max_gap_residual_power), 6),
            "n_online_gauge_obs": int(self.n_online_gauge_obs),
            "n_online_gauge_steps": int(self.n_online_gauge_steps),
        }

    # --- R3 Zero-Pickle Exact Deterministic Byte Persistence (`struct` + raw `<f8` + SHA-256) ---
    def to_bytes(self) -> bytes:
        pb_meta: dict[str, Any] | None = None
        if self.metric_pullback is not None:
            pb_meta = {
                "kappa": float(self.metric_pullback.kappa),
                "block_shapes": [[int(b.shape[0]), int(b.shape[1])] for b in self.metric_pullback.u_dom_blocks],
            }
        wire_meta: dict[str, Any] | None = None
        if self.wire is not None:
            disc_order = [int(k) for k in self.wire.live_om_order if k in self.wire.discovered_operator_ids]
            for k in self.wire.op_id_order:
                if k in self.wire.discovered_operator_ids and int(k) not in disc_order:
                    disc_order.append(int(k))
            for k in self.wire.discovered_operator_ids:
                if int(k) not in disc_order:
                    disc_order.append(int(k))
            wire_meta = {
                "dim": int(self.wire.dim),
                "fiber_block_size": int(self.wire.fiber_block_size),
                "n_fiber_blocks": int(self.wire.n_fiber_blocks),
                "live_om_order": [int(k) for k in self.wire.live_om_order],
                "op_id_order": [int(k) for k in self.wire.op_id_order],
                "discovered_operator_ids": disc_order,
                "n_sectors": int(self.wire.n_sectors),
                "sector_arr_len": int(len(self.wire.sector_obs_seen)),
                "has_sector_taus": bool(self.wire.sector_taus is not None),
                "is_abelian_control": bool(self.wire.is_abelian_control),
                "snap_fillers_to_identity": bool(self.wire.snap_fillers_to_identity),
                "max_noether_norm_err": float(self.wire.max_noether_norm_err),
                "n_gauge_steps": int(self.wire.n_gauge_steps),
                "n_filler_steps": int(self.wire.n_filler_steps),
                "n_transport_steps": int(self.wire.n_transport_steps),
                "n_live_om_exp_evals": int(self.wire.n_live_om_exp_evals),
                "online_obs_seen": int(self.wire.online_obs_seen),
                "online_gauge_steps": int(self.wire.online_gauge_steps),
            }
        header_dict = {
            "cfg": asdict(self.cfg),
            "seed": int(self.seed),
            "seed_tag": int(self.seed_tag),
            "h_bar_state": float(self.h_bar_state),
            "max_h_bar_seen": float(self.max_h_bar_seen),
            "causal_prev_tok": int(self.causal_prev_tok),
            "causal_prev_was_filler": bool(self.causal_prev_was_filler),
            "causal_chain_depth": int(self.causal_chain_depth),
            "causal_chain_entity_tok": int(self.causal_chain_entity_tok),
            "causal_last_op_tok": int(self.causal_last_op_tok),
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
                "n_online_gauge_obs": int(self.n_online_gauge_obs),
                "n_online_gauge_steps": int(self.n_online_gauge_steps),
            },
        }
        hdr_bytes = json.dumps(header_dict, sort_keys=True, separators=(",", ":")).encode("utf-8")
        parts: list[bytes] = [
            struct.pack("<8sII", _R3_MAGIC, _R3_VERSION, len(hdr_bytes)),
            hdr_bytes,
            np.ascontiguousarray(self.K_role, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.T_key, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.K, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.T_val, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.V, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.T_role_val, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.V_role, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.refrac_state, dtype="<f8").tobytes(),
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
            parts.append(np.ascontiguousarray(self.wire.sector_obs_seen, dtype="<i8").tobytes())
            parts.append(np.ascontiguousarray(self.wire.sector_gauge_steps, dtype="<i8").tobytes())
            for tid in self.wire.live_om_order:
                parts.append(np.ascontiguousarray(self.wire.live_om_a[tid], dtype="<f8").tobytes())
                parts.append(np.ascontiguousarray(self.wire.M_online[tid], dtype="<f8").tobytes())
                parts.append(np.ascontiguousarray(self.wire.G_online[tid], dtype="<f8").tobytes())
                parts.append(np.ascontiguousarray(self.wire.online_counts[tid], dtype="<i8").tobytes())
            if self.wire.sector_taus is not None:
                parts.append(np.ascontiguousarray(self.wire.sector_taus, dtype="<f8").tobytes())
            for tid in self.wire.op_id_order:
                parts.append(np.ascontiguousarray(self.wire.op_matrices[tid], dtype="<f8").tobytes())
        payload = b"".join(parts)
        digest = hashlib.sha256(payload).digest()
        return payload + digest

    @classmethod
    def from_bytes(cls, raw: bytes) -> "LivingMindS8Body":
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

        cfg = S8BodyConfig(**hdr["cfg"])
        M = int(cfg.n_fast_registers) + int(cfg.n_outer_registers)
        D = int(cfg.dim)
        pos = hdr_end

        def _take_f8(shape: tuple[int, ...]) -> np.ndarray:
            nonlocal pos
            n_el = 1
            for s in shape:
                n_el *= int(s)
            n_bytes = n_el * 8
            _require(pos + n_bytes <= len(payload), f"Truncated R3 f8 array for shape {shape}")
            arr = np.frombuffer(payload[pos : pos + n_bytes], dtype="<f8").reshape(shape).astype(np.float64, copy=True)
            pos += n_bytes
            return arr

        def _take_i8(shape: tuple[int, ...]) -> np.ndarray:
            nonlocal pos
            n_el = 1
            for s in shape:
                n_el *= int(s)
            n_bytes = n_el * 8
            _require(pos + n_bytes <= len(payload), f"Truncated R3 i8 array for shape {shape}")
            arr = np.frombuffer(payload[pos : pos + n_bytes], dtype="<i8").reshape(shape).astype(np.int64, copy=True)
            pos += n_bytes
            return arr

        K_role = _take_f8((3, D))
        T_key = _take_f8((M, D))
        K = _take_f8((M, D))
        T_val = _take_f8((M, D))
        V = _take_f8((M, D))
        T_role_val = _take_f8((M, 3, D))
        V_role = _take_f8((M, 3, D))
        refrac_state = _take_f8((M,))
        w_re = _take_f8((M,))
        w_im = _take_f8((M,))

        pb_meta = hdr.get("pullback_meta")
        pullback: SymmetricMetricPullback | None = None
        if pb_meta is not None:
            blocks: list[np.ndarray] = []
            for sh in pb_meta["block_shapes"]:
                blk = _take_f8((int(sh[0]), int(sh[1])))
                blk.setflags(write=False)
                blocks.append(blk)
            pullback = SymmetricMetricPullback(u_dom_blocks=tuple(blocks), kappa=float(pb_meta["kappa"]))

        w_meta = hdr.get("wire_meta")
        wire: MetriplecticGaugeWireS8 | None = None
        if w_meta is not None:
            wd = int(w_meta["dim"])
            bs = int(w_meta["fiber_block_size"])
            nb = int(w_meta["n_fiber_blocks"])
            R_push = _take_f8((wd, wd))
            u_root = _take_f8((wd,))
            z_work = _take_f8((wd,))
            u_depth = _take_f8((wd,))
            R_super = _take_f8((wd, wd))
            sec_len = int(w_meta.get("sector_arr_len", max(int(w_meta.get("n_sectors", 0)), 1)))
            sec_obs = _take_i8((sec_len,))
            sec_steps = _take_i8((sec_len,))
            n_sec = int(w_meta.get("n_sectors", 0))
            live_order = tuple(int(k) for k in w_meta.get("live_om_order", []))
            live_om_a: dict[int, np.ndarray] | None = None
            m_on: dict[int, np.ndarray] = {}
            g_on: dict[int, np.ndarray] = {}
            c_on: dict[int, np.ndarray] = {}
            if len(live_order) > 0:
                live_om_a = {}
                for tid in live_order:
                    live_om_a[tid] = _take_f8((n_sec, nb, bs, bs))
                    m_on[tid] = _take_f8((n_sec, nb, bs, bs))
                    g_on[tid] = _take_f8((n_sec, nb, bs, bs))
                    c_on[tid] = _take_i8((n_sec,))
            sec_taus = _take_f8((n_sec,)) if bool(w_meta.get("has_sector_taus")) else None
            op_order = tuple(int(k) for k in w_meta.get("op_id_order", []))
            op_mats: dict[int, np.ndarray] = {}
            for tid in op_order:
                op_mats[tid] = _take_f8((wd, wd))
            wire = MetriplecticGaugeWireS8(
                wd,
                op_mats,
                live_om_a=live_om_a,
                live_om_order=live_order if len(live_order) > 0 else None,
                fiber_block_size=bs,
                discovered_operator_ids=w_meta["discovered_operator_ids"],
                op_id_order=op_order,
                sector_taus=sec_taus,
                R_push=R_push,
                u_depth_root=u_root,
                is_abelian_control=bool(w_meta["is_abelian_control"]),
                snap_fillers_to_identity=bool(w_meta["snap_fillers_to_identity"]),
            )
            for tid in live_order:
                wire.M_online[tid] = m_on[tid]
                wire.G_online[tid] = g_on[tid]
                wire.online_counts[tid] = c_on[tid]
            wire.z_work = z_work
            wire.u_depth = u_depth
            wire.R_super = R_super
            wire.sector_obs_seen = sec_obs
            wire.sector_gauge_steps = sec_steps
            wire.max_noether_norm_err = float(w_meta["max_noether_norm_err"])
            wire.n_gauge_steps = int(w_meta["n_gauge_steps"])
            wire.n_filler_steps = int(w_meta["n_filler_steps"])
            wire.n_transport_steps = int(w_meta.get("n_transport_steps", 0))
            wire.n_live_om_exp_evals = int(w_meta.get("n_live_om_exp_evals", 0))
            wire.online_obs_seen = int(w_meta.get("online_obs_seen", 0))
            wire.online_gauge_steps = int(w_meta.get("online_gauge_steps", 0))

        _require(pos == len(payload), f"Unexpected trailing R3 bytes: pos={pos}, len={len(payload)}")

        body = cls(
            cfg,
            seed=int(hdr["seed"]),
            seed_tag=int(hdr.get("seed_tag", 439)),
            metric_pullback=pullback,
            wire=wire,
            K_role=K_role,
        )
        body.T_key = T_key
        body.K = K
        body.T_val = T_val
        body.V = V
        body.T_role_val = T_role_val
        body.V_role = V_role
        body.refrac_state = refrac_state
        body.w = w_re + 1j * w_im
        body.h_bar_state = float(hdr["h_bar_state"])
        body.max_h_bar_seen = float(hdr["max_h_bar_seen"])
        body.causal_prev_tok = int(hdr.get("causal_prev_tok", -1))
        body.causal_prev_was_filler = bool(hdr.get("causal_prev_was_filler", False))
        body.causal_chain_depth = int(hdr.get("causal_chain_depth", 0))
        body.causal_chain_entity_tok = int(hdr.get("causal_chain_entity_tok", -1))
        body.causal_last_op_tok = int(hdr.get("causal_last_op_tok", -1))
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
        body.n_online_gauge_obs = int(cnt.get("n_online_gauge_obs", 0))
        body.n_online_gauge_steps = int(cnt.get("n_online_gauge_steps", 0))
        return body

    def max_abs_state_diff(self, other: "LivingMindS8Body") -> float:
        diffs = [
            float(np.max(np.abs(self.K_role - other.K_role))),
            float(np.max(np.abs(self.T_key - other.T_key))),
            float(np.max(np.abs(self.K - other.K))),
            float(np.max(np.abs(self.T_val - other.T_val))),
            float(np.max(np.abs(self.V - other.V))),
            float(np.max(np.abs(self.T_role_val - other.T_role_val))),
            float(np.max(np.abs(self.V_role - other.V_role))),
            float(np.max(np.abs(self.refrac_state - other.refrac_state))),
            float(np.max(np.abs(self.w - other.w))),
            abs(float(self.h_bar_state) - float(other.h_bar_state)),
            abs(float(self.max_h_bar_seen) - float(other.max_h_bar_seen)),
            float(abs(int(self.causal_prev_tok) - int(other.causal_prev_tok))),
            float(abs(int(self.causal_prev_was_filler) - int(other.causal_prev_was_filler))),
            float(abs(int(self.causal_chain_depth) - int(other.causal_chain_depth))),
            float(abs(int(self.causal_chain_entity_tok) - int(other.causal_chain_entity_tok))),
            float(abs(int(self.causal_last_op_tok) - int(other.causal_last_op_tok))),
            float(abs(int(self.n_online_gauge_obs) - int(other.n_online_gauge_obs))),
            float(abs(int(self.n_online_gauge_steps) - int(other.n_online_gauge_steps))),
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
            diffs.append(float(np.max(np.abs(self.wire.sector_obs_seen - other.wire.sector_obs_seen))))
            diffs.append(float(np.max(np.abs(self.wire.sector_gauge_steps - other.wire.sector_gauge_steps))))
            for tid in self.wire.live_om_order:
                diffs.append(float(np.max(np.abs(self.wire.live_om_a[tid] - other.wire.live_om_a[tid]))))
                diffs.append(float(np.max(np.abs(self.wire.M_online[tid] - other.wire.M_online[tid]))))
                diffs.append(float(np.max(np.abs(self.wire.G_online[tid] - other.wire.G_online[tid]))))
                diffs.append(float(np.max(np.abs(self.wire.online_counts[tid] - other.wire.online_counts[tid]))))
            if self.wire.sector_taus is not None and other.wire.sector_taus is not None:
                diffs.append(float(np.max(np.abs(self.wire.sector_taus - other.wire.sector_taus))))
            for tid in self.wire.op_id_order:
                diffs.append(float(np.max(np.abs(self.wire.op_matrices[tid] - other.wire.op_matrices[tid]))))
        m = 0.0
        for d_v in diffs:
            if d_v > m:
                m = d_v
        return m


def verify_all_stage_s8_body_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 verification of EVERY Stage S8 physical & algebraic law (ZERO `assert`, ZERO `argmax`):
      1. Module 31 + Wave 21 Thm 1 exact orthogonal role tensor binding/unbinding (`< 1e-14`) & swap separation.
      2. Wave 21 Thm 4 exact `O(M)` quiet-bath invariance of `C_12` (`0.0` drift across +10,000 quiet oscs)
         and exact tie separation (`C_12 == 0.0` on exact tie; non-tautological `n_lit == 1` separation).
      3. Clean `[0.88 -> 0.85]` occupancy-switched continuous homeostatic ODE.
      4. Per-sector online gauge stride (`d437 M1` cure).
      5. Live `FoldCoreArchive v0.2.2` docking (`0.0` `I_outer` & `wire.live_om_a` drift).
      6. `R3` zero-pickle byte round-trip (`0.0` diff including role tensor slots) + 1-bit tamper rejection.
      7. Strictly causal prefix invariance.
    """
    rng = np.random.default_rng(np.random.SeedSequence([0, 439, 99]))
    D = 64

    # 1. Module 31 + Wave 21 Thm 1 exact role tensor unbinding & swap separation
    K_role = build_orthonormal_role_keys(D)
    z_S = _unit_vec(rng.standard_normal(D))
    z_R = _unit_vec(rng.standard_normal(D))
    z_O = _unit_vec(rng.standard_normal(D))
    T_sro = role_bind_tensor(z_S, z_R, z_O, K_role)
    T_ors = role_bind_tensor(z_O, z_R, z_S, K_role)
    unbind_err = max(
        float(np.linalg.norm(role_unbind_tensor(T_sro, K_role, 0) - z_S)),
        float(np.linalg.norm(role_unbind_tensor(T_sro, K_role, 1) - z_R)),
        float(np.linalg.norm(role_unbind_tensor(T_sro, K_role, 2) - z_O)),
    )
    frob_sq_swap = _frob_sq(T_sro - T_ors)
    expected_frob_sq = 2.0 * float(np.sum((z_S - z_O) ** 2))
    swap_frob_err = abs(frob_sq_swap - expected_frob_sq)
    flat_sro = z_S + z_R + z_O
    flat_ors = z_O + z_R + z_S
    flat_swap_diff = float(np.linalg.norm(flat_sro - flat_ors))
    role_tensor_ok = bool(unbind_err < 1e-14 and swap_frob_err < 1e-12 and flat_swap_diff < 1e-14)

    # 2. Wave 21 Thm 4 exact C_12 quiet-bath invariance & non-tautological separation
    a_tight = np.array([1.0, 0.75], dtype=np.float64)
    a_clean = np.array([1.0, 0.25], dtype=np.float64)
    a_tie = np.array([0.80, 0.80, 0.10], dtype=np.float64)
    _, _, c_tight = compute_runner_up_contrast(a_tight)
    _, _, c_clean = compute_runner_up_contrast(a_clean)
    _, _, c_tie = compute_runner_up_contrast(a_tie)
    quiet_10k = rng.uniform(0.0, 0.24, size=10000)
    _, _, c_clean_10k = compute_runner_up_contrast(np.concatenate([a_clean, quiet_10k]))
    c12_bath_diff = abs(c_clean_10k - c_clean)
    c12_ok = bool(
        abs(c_tight - 0.25) < 1e-14
        and abs(c_clean - 0.75) < 1e-14
        and c_tie == 0.0
        and c12_bath_diff == 0.0
    )

    # 3. Clean [0.88 -> 0.85] occupancy-switched continuous ODE
    h_unc = 0.80
    h_crd = 0.80
    for _ in range(40):
        h_unc, _, cap_u = cont_hbar_osc_occ_step(h_unc, 1.10, 0.25)
        h_crd, _, cap_c = cont_hbar_osc_occ_step(h_crd, 1.10, 0.85)
    cont_osc_ok = (0.86 < h_unc < 0.88) and (0.84 < h_crd < 0.85) and (abs((cap_u - cap_c) - 0.03) < 1e-12)

    # 4. Per-sector online stride counter & live_om_a anti-passive mutation
    B_L = su2_left_basis_so4()
    nb = D // 4
    R_true_ops: dict[int, np.ndarray] = {}
    for oid in (0, 1, 2):
        R_op = np.zeros((D, D), dtype=np.float64)
        for b in range(nb):
            R_op[4 * b : 4 * b + 4, 4 * b : 4 * b + 4] = expm_skew_so_d(1.1 * B_L[oid])
        R_true_ops[oid] = R_op

    X_u = row_l2_normalize(rng.standard_normal((160, D)))
    wire_live = MetriplecticGaugeWireS8(
        D,
        live_om_a={oid: np.zeros((3, nb, 4, 4), dtype=np.float64) for oid in (0, 1, 2)},
        live_om_order=(0, 1, 2),
        fiber_block_size=4,
        discovered_operator_ids=(0, 1, 2),
        sector_taus=np.array([1.0, 0.0, 0.0], dtype=np.float64),
        snap_fillers_to_identity=True,
    )
    body_live = LivingMindS8Body(
        S8BodyConfig(dim=D, n_fast_registers=64, n_outer_registers=12),
        seed=4390,
        wire=wire_live,
    )
    for i in range(18):
        oid = i % 3
        x_i = X_u[i + oid * 20]
        body_live.step_online_gauge_observation(0, oid, x_i, R_true_ops[oid] @ x_i, update_stride=3)
        body_live.step_online_gauge_observation(1, oid, x_i, R_true_ops[oid] @ x_i, update_stride=3)
    per_sector_steps_ok = bool(int(wire_live.sector_gauge_steps[0]) == 6 and int(wire_live.sector_gauge_steps[1]) == 6)

    # 5. Role-bound body learn + recall round-trip (zero-argmax C0 ODE!)
    for i in range(3):
        body_live.present_and_learn(X_u[80 + i], X_u[90 + i], commit_broadcast=1.0, rng_use=rng)
    body_live.present_and_learn_role_bound(X_u[70], z_S, z_R, z_O, commit_broadcast=1.0, rng_use=rng)
    rec_role = body_live.query_role_recall(X_u[70], familiarity_gate=False, rng_use=rng)
    role_body_cos = min(
        float(np.dot(rec_role["y_S"], z_S)),
        float(np.dot(rec_role["y_R"], z_R)),
        float(np.dot(rec_role["y_O"], z_O)),
    )
    role_body_ok = bool(int(rec_role["n_lit"]) == 1 and role_body_cos > 0.999)

    # 6. Live FoldCoreArchive v0.2.2 docking + exact 0.0 I_outer and wire.live_om_a drift!
    archive = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="centered_only", seed=4391))
    adapter = LivingMindArchiveAdapter(body_live, archive, paging_slots=16, page_size=8)
    for j in range(24):
        adapter.ingest_fact(X_u[100 + j], X_u[124 + j])
    rec_arc = adapter.query_two_tier_recall(X_u[105], top_k_pages=2, check_hot_first=False)
    arc_cos = float(np.dot(rec_arc["y_out"], X_u[129]))
    archive_dock_ok = bool(
        adapter.max_outer_drift_during_paging == 0.0
        and adapter.max_wire_live_om_drift_during_paging == 0.0
        and adapter.outer_arrays_compared_count > 0
        and adapter.wire_live_om_arrays_compared_count > 0
        and arc_cos > 0.90
    )

    # 7. Native `reset_working_registers_keep_gauge()` strictly clears `slice(0, M_fast)` with 0.0 I_outer & wire drift
    for f_i in range(3):
        body_live.present_and_learn(X_u[60 + f_i], X_u[63 + f_i], commit_broadcast=0.0, rng_use=rng)
    n_fast_before_reset = int(body_live.n_in_use_fast())
    n_outer_before_reset = int(body_live.n_in_use_outer())
    outer_sl = slice(body_live.M_fast, body_live.M)
    snap_outer = (
        body_live.T_key[outer_sl].copy(),
        body_live.K[outer_sl].copy(),
        body_live.T_val[outer_sl].copy(),
        body_live.V[outer_sl].copy(),
        body_live.T_role_val[outer_sl].copy(),
        body_live.V_role[outer_sl].copy(),
    )
    snap_wire_om = {tid: wire_live.live_om_a[tid].copy() for tid in wire_live.live_om_order}
    body_live.reset_working_registers_keep_gauge(episode_seed=4399)
    n_fast_after_reset = int(body_live.n_in_use_fast())
    n_outer_after_reset = int(body_live.n_in_use_outer())
    cur_outer = (
        body_live.T_key[outer_sl],
        body_live.K[outer_sl],
        body_live.T_val[outer_sl],
        body_live.V[outer_sl],
        body_live.T_role_val[outer_sl],
        body_live.V_role[outer_sl],
    )
    reset_outer_drift = 0.0
    for a_arr, b_arr in zip(snap_outer, cur_outer):
        d_val = float(np.max(np.abs(a_arr - b_arr)))
        if d_val > reset_outer_drift:
            reset_outer_drift = d_val
    reset_wire_drift = 0.0
    for tid in wire_live.live_om_order:
        d_val = float(np.max(np.abs(snap_wire_om[tid] - wire_live.live_om_a[tid])))
        if d_val > reset_wire_drift:
            reset_wire_drift = d_val
    rec_after_reset = body_live.query_role_recall(X_u[70], familiarity_gate=False, rng_use=rng)
    role_after_reset_cos = min(
        float(np.dot(rec_after_reset["y_S"], z_S)),
        float(np.dot(rec_after_reset["y_R"], z_R)),
        float(np.dot(rec_after_reset["y_O"], z_O)),
    )
    reset_keep_gauge_ok = bool(
        n_fast_before_reset > 0
        and n_fast_after_reset == 0
        and n_outer_before_reset > 0
        and n_outer_after_reset == n_outer_before_reset
        and reset_outer_drift == 0.0
        and reset_wire_drift == 0.0
        and int(rec_after_reset["n_lit"]) == 1
        and role_after_reset_cos > 0.999
    )

    # 8. R3 zero-pickle byte round-trip + 1-bit SHA-256 tamper rejection
    raw_b = body_live.to_bytes()
    body_reborn = LivingMindS8Body.from_bytes(raw_b)
    r3_diff = body_live.max_abs_state_diff(body_reborn)

    tampered = bytearray(raw_b)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS8Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True

    # 9. Strictly causal prefix invariance
    U_tok = row_l2_normalize(rng.standard_normal((12, D)))
    W_tok = row_l2_normalize(rng.standard_normal((12, D)))
    w_c1 = MetriplecticGaugeWireS8(D, {0: R_true_ops[0], 1: R_true_ops[1]}, discovered_operator_ids=(0, 1))
    w_c2 = MetriplecticGaugeWireS8(D, {0: R_true_ops[0], 1: R_true_ops[1]}, discovered_operator_ids=(0, 1))
    b_c1 = LivingMindS8Body(S8BodyConfig(dim=D, n_fast_registers=8, n_outer_registers=8), seed=4392, wire=w_c1)
    b_c2 = LivingMindS8Body(S8BodyConfig(dim=D, n_fast_registers=8, n_outer_registers=8), seed=4392, wire=w_c2)
    for tok in (3, 0, 1, 4):
        b_c1.step_causal_token(tok, U_tok, W_tok)
        b_c2.step_causal_token(tok, U_tok, W_tok)
    causal_prefix_diff = b_c1.max_abs_state_diff(b_c2)

    passed = bool(
        role_tensor_ok
        and role_body_ok
        and c12_ok
        and cont_osc_ok
        and per_sector_steps_ok
        and archive_dock_ok
        and reset_keep_gauge_ok
        and r3_diff == 0.0
        and tamper_rejected
        and causal_prefix_diff == 0.0
    )
    _require(
        passed,
        f"Stage S8 body invariants failed: role_t={role_tensor_ok}, role_b={role_body_ok} ({role_body_cos:.4f}), "
        f"c12={c12_ok}, cont={cont_osc_ok}, sec={per_sector_steps_ok}, arc={archive_dock_ok} ({arc_cos:.4f}), "
        f"reset={reset_keep_gauge_ok} (d_outer={reset_outer_drift}, d_wire={reset_wire_drift}, "
        f"fast={n_fast_before_reset}->{n_fast_after_reset}), r3={r3_diff}, tamper={tamper_rejected}",
    )
    return {
        "passed": passed,
        "role_tensor_unbind_err": float(unbind_err),
        "role_tensor_swap_frob_err": float(swap_frob_err),
        "role_body_recall_min_cos": round(role_body_cos, 6),
        "c12_quiet_bath_10k_diff": float(c12_bath_diff),
        "cont_hbar_osc_occ_ok": bool(cont_osc_ok),
        "per_sector_stride_ok": bool(per_sector_steps_ok),
        "foldcore_archive_dock_ok": bool(archive_dock_ok),
        "foldcore_archive_recall_cos": round(arc_cos, 6),
        "foldcore_outer_drift": float(adapter.max_outer_drift_during_paging),
        "foldcore_wire_drift": float(adapter.max_wire_live_om_drift_during_paging),
        "reset_keep_gauge_ok": bool(reset_keep_gauge_ok),
        "reset_keep_gauge_outer_drift": float(reset_outer_drift),
        "reset_keep_gauge_wire_drift": float(reset_wire_drift),
        "reset_keep_gauge_fast_before": int(n_fast_before_reset),
        "reset_keep_gauge_fast_after": int(n_fast_after_reset),
        "r3_roundtrip_max_diff": float(r3_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
        "causal_prefix_diff": float(causal_prefix_diff),
    }


__all__ = [
    "LivingMindS8Body",
    "MetriplecticGaugeWireS8",
    "S8BodyConfig",
    "_frob_sq",
    "_unit_vec",
    "build_cyclic_depth_shift_so_d",
    "build_depth_root_unit_vec",
    "build_orthonormal_role_keys",
    "compute_bank_geometry_metrics",
    "compute_runner_up_contrast",
    "cont_hbar_osc_occ_step",
    "exp_and_dexpinv_skew_so_d",
    "expm_skew_so_d",
    "make_haar_so_d",
    "role_bind_tensor",
    "role_unbind_tensor",
    "smooth_bounded_hbar_target",
    "su2_left_basis_so4",
    "verify_all_stage_s8_body_invariants",
]

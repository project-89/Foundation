"""
Stage S9 Pure-Physics Factual, Curious, & Sleeping Living Mind Body (`d440_body.py`):
`LivingMindS9Body`, `MetriplecticGaugeWireS9`, `S9BodyConfig`, `S9ArchiveDock`,
Native Lossless Role-Tensor & Lexical-Fact Storage (ZERO external side-dicts, curing `d439 M1`!),
Continuous-Time Stuart-Landau Voluntary Mouth & Curiosity Gate ODE (`ASSERT / ASK / ABSTAIN`),
Multi-Day `FoldCoreArchive v0.2.2` Sleep Consolidation (`sleep_consolidate_hot_to_cold`),
Wave 21 Thm 4 Non-Tautological Runner-Up Contrast `C_12` Halting,
Per-Sector Online Gauge Stride, & Clean `[0.88 -> 0.85]` Continuous Homeostatic Oscillator.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `FoldCoreArchive v0.2.2`):
  - ZERO `scipy`, ZERO `torch`/`jax`/`tensorflow`/`sklearn`/`mlx`/`autograd`/`optax`/`flax`!
  - ZERO `pickle` (`to_bytes`/`from_bytes` use strict `struct` + raw IEEE-754 `<f8` + SHA-256)!
  - LITERAL ZERO `argmax` / `argmin` / `argsort` / `argpartition` / `partition` / `sorted` /
    `sort` / `_insertion_sort_floats` / disguised `max(..., key=)` / `min(..., key=)` /
    `max(<gen>)` / manual sorting or max-index loops ANYWHERE in this entire file!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).
  - ZERO external Python side-dicts (`page_roles_by_id` is completely eliminated!).
  - ZERO dead/inert config parameters: every field of `S9BodyConfig` actively governs physical dynamics!
"""
from __future__ import annotations

from collections.abc import Mapping as AbcMapping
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

from d440_data import (  # noqa: E402
    ArchivePageDescriptor,
    FoldCoreArchive,
    FoldCoreArchiveConfig,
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

_R3_MAGIC = b"LMS9BODY"
_R3_VERSION = 1

# Native 5-row lossless trailer layout appended to each `FoldCoreArchive v0.2.2` cold page:
#   row -5: z_S (Subject role vector in R^D; exact zero vector if missing/unknown)
#   row -4: z_R (Relation role vector in R^D; exact zero vector if missing/unknown)
#   row -3: z_O (Object role vector in R^D; exact zero vector if missing/unknown)
#   row -2: packed lossless role-tagged lexical fact tokens (up to D exact entries in IEEE-754 <f8)
#   row -1: packed lossless episode unigram counts (up to D exact entries in IEEE-754 <f8)
TRAILER_ROWS: int = 5

_LEX_WEIGHT_SCALE: float = 10.0
_LEX_Q_MAX: int = 4095
_UNI_SCALE: float = 16.0
_UNI_Q_MAX: int = 4095
_VALID_BIT: int = 1 << 30


@dataclass(frozen=True)
class S9BodyConfig:
    """Immutable physical constants of the Stage S9 Living Mind Body (ZERO inert params!)."""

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
    # Wave 21 Thm 4 Non-Tautological All-Oscillator Runner-Up Contrast Halting (C_12 = (a1 - a2) / a1)
    halting_mode: str = "runner_up_contrast"
    adaptive_t_min: int = 1
    adaptive_t_max: int = 180
    adaptive_c_min: float = 0.60
    adaptive_k_hold: int = 4
    # Continuous-Time Stuart-Landau Voluntary Mouth & Curiosity Gate ODE (ASSERT vs ASK vs ABSTAIN)
    mouth_mu_gate: float = -0.35
    mouth_g_gate: float = 2.00
    mouth_gamma_inh: float = 4.0
    mouth_theta_lit: float = 0.25
    mouth_c_assert: float = 0.45
    mouth_slot_present_thresh: float = 0.35
    mouth_dt: float = 0.06
    mouth_n_steps: int = 75
    mouth_init_amp: float = 0.04
    mouth_noise_std: float = 0.002


# ---------------------------------------------------------------------------
# Native Lossless Packed Lexical-Fact & Episode-Unigram Row Codec (ZERO sort/argmax!)
# ---------------------------------------------------------------------------
def pack_role_lex_row(
    entries: Sequence[tuple[int, int, float]],
    dim: int = 64,
) -> np.ndarray:
    """
    Pack up to `dim` role-tagged lexical fact entries `(tok_id, role_id in {0, 1, 2}, weight)`
    losslessly into an IEEE-754 `float64` vector of length `dim` (exact integer < 2^31 << 2^53).
    """
    D = int(dim)
    row = np.zeros(D, dtype=np.float64)
    lim = D if len(entries) > D else len(entries)
    for idx in range(lim):
        tid_raw, role_raw, w_raw = entries[idx]
        tid = int(tid_raw)
        rid = int(role_raw)
        if tid < 0 or tid > 65535 or rid < 0 or rid > 2:
            continue
        wf = float(w_raw)
        if wf <= 0.0:
            continue
        scaled = wf / _LEX_WEIGHT_SCALE
        if scaled > 1.0:
            scaled = 1.0
        wq = int(round(scaled * float(_LEX_Q_MAX)))
        if wq < 1:
            wq = 1
        code = tid | (rid << 16) | (wq << 18) | _VALID_BIT
        row[idx] = float(code)
    return np.ascontiguousarray(row, dtype=np.float64)


def unpack_role_lex_row(row: np.ndarray) -> tuple[dict[int, float], dict[int, float], dict[int, float]]:
    """Unpack a native lossless role-tagged lexical row into `(lex_S, lex_R, lex_O)` dicts."""
    arr = np.asarray(row, dtype=np.float64).ravel()
    out_s: dict[int, float] = {}
    out_r: dict[int, float] = {}
    out_o: dict[int, float] = {}
    scale = _LEX_WEIGHT_SCALE / float(_LEX_Q_MAX)
    for val in arr.tolist():
        if val <= 0.5:
            continue
        code = int(round(val))
        if (code & _VALID_BIT) == 0:
            continue
        tid = code & 0xFFFF
        rid = (code >> 16) & 0x3
        wq = (code >> 18) & 0xFFF
        w = float(wq) * scale
        if rid == 0:
            prev = out_s.get(tid, 0.0)
            out_s[tid] = w if w > prev else prev
        elif rid == 1:
            prev = out_r.get(tid, 0.0)
            out_r[tid] = w if w > prev else prev
        elif rid == 2:
            prev = out_o.get(tid, 0.0)
            out_o[tid] = w if w > prev else prev
    return out_s, out_r, out_o


def merge_packed_role_lex_rows(existing: np.ndarray, incoming: np.ndarray) -> np.ndarray:
    """
    Merge two lossless role-tagged lexical rows while preserving existing non-overlapping entries
    (used for closed-loop partial-memory answer updates `ASK -> EAR -> Memory -> ASSERT`).
    ZERO `sort` / `argmax`!
    """
    ex = np.asarray(existing, dtype=np.float64).ravel()
    inc = np.asarray(incoming, dtype=np.float64).ravel()
    D = int(ex.shape[0])
    _require(int(inc.shape[0]) == D, f"merge_packed_role_lex_rows dim mismatch: {inc.shape[0]} vs {D}")
    merged: list[tuple[int, int, float]] = []
    seen_keys: dict[tuple[int, int], int] = {}

    def _add_from(arr: np.ndarray) -> None:
        scale = _LEX_WEIGHT_SCALE / float(_LEX_Q_MAX)
        for val in arr.tolist():
            if val <= 0.5:
                continue
            code = int(round(val))
            if (code & _VALID_BIT) == 0:
                continue
            tid = code & 0xFFFF
            rid = (code >> 16) & 0x3
            wq = (code >> 18) & 0xFFF
            w = float(wq) * scale
            if rid > 2:
                continue
            key = (tid, rid)
            if key in seen_keys:
                pos = seen_keys[key]
                old_w = merged[pos][2]
                if w > old_w:
                    merged[pos] = (tid, rid, w)
            elif len(merged) < D:
                seen_keys[key] = len(merged)
                merged.append((tid, rid, w))

    _add_from(ex)
    _add_from(inc)
    return pack_role_lex_row(merged, dim=D)


def pack_uni_bag_row(entries: Sequence[tuple[int, float]], dim: int = 64) -> np.ndarray:
    """Pack up to `dim` lossless episode `(tok_id, count)` entries into a float64 vector of length `dim`."""
    D = int(dim)
    row = np.zeros(D, dtype=np.float64)
    lim = D if len(entries) > D else len(entries)
    for idx in range(lim):
        tid_raw, cnt_raw = entries[idx]
        tid = int(tid_raw)
        cf = float(cnt_raw)
        if tid < 0 or tid > 65535 or cf <= 0.0:
            continue
        cq = int(round(cf * _UNI_SCALE))
        if cq < 1:
            cq = 1
        elif cq > _UNI_Q_MAX:
            cq = _UNI_Q_MAX
        code = tid | (cq << 16) | _VALID_BIT
        row[idx] = float(code)
    return np.ascontiguousarray(row, dtype=np.float64)


def unpack_uni_bag_row(row: np.ndarray) -> dict[int, float]:
    """Unpack a native lossless episode unigram row into `{tok_id: count}`."""
    arr = np.asarray(row, dtype=np.float64).ravel()
    out: dict[int, float] = {}
    inv_sc = 1.0 / _UNI_SCALE
    for val in arr.tolist():
        if val <= 0.5:
            continue
        code = int(round(val))
        if (code & _VALID_BIT) == 0:
            continue
        tid = code & 0xFFFF
        cq = (code >> 16) & 0xFFF
        c = float(cq) * inv_sc
        out[tid] = out.get(tid, 0.0) + c
    return out


# ---------------------------------------------------------------------------
# Module 31 + Wave 21 Thm 1: Orthogonal Role-Key Tensor Binding / Unbinding
# ---------------------------------------------------------------------------
def build_orthonormal_role_keys(dim: int) -> np.ndarray:
    """Construct exact canonical orthonormal role keys `K_role = [k_S, k_R, k_O]` of shape `(3, dim)`."""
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
    """Exact Module 31 orthogonal tensor superposition `T = z_S k_S^T + z_R k_R^T + z_O k_O^T`."""
    zs = np.asarray(z_S, dtype=np.float64).ravel()
    zr = np.asarray(z_R, dtype=np.float64).ravel()
    zo = np.asarray(z_O, dtype=np.float64).ravel()
    Kr = np.asarray(K_role, dtype=np.float64)
    _require(Kr.shape == (3, len(zs)) and len(zr) == len(zs) and len(zo) == len(zs), "Role tensor shape mismatch")
    T = np.outer(zs, Kr[0]) + np.outer(zr, Kr[1]) + np.outer(zo, Kr[2])
    return np.ascontiguousarray(T, dtype=np.float64)


def role_unbind_tensor(T: np.ndarray, K_role: np.ndarray, phase: int) -> np.ndarray:
    """Exact Module 31 orthogonal role unbinding `z_p = T @ K_role[phase]`."""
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
    Strictly pure scalar max reduction over `amps` — LITERAL ZERO `argmax`/`sort`/`partition`!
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
# Continuous-Time Stuart-Landau Voluntary Mouth & Curiosity Gate ODE (ZERO argmax!)
# ---------------------------------------------------------------------------
def voluntary_curiosity_gate_ode(
    n_lit: int,
    lit_power_sum: float,
    c12_final: float,
    g_S: float,
    g_R: float,
    g_O: float,
    cfg: S9BodyConfig | None = None,
    *,
    rng_use: np.random.Generator | None = None,
) -> dict[str, Any]:
    """
    Continuous-time 2-channel competing Stuart-Landau Voluntary Mouth & Curiosity Gate ODE
    (pure stdlib + NumPy, LITERAL ZERO `argmax`/sort/ranking!):
      Channel 0 (`ASSERT`): driven by 1-lit resonance x complete Subject/Object grounding x high C_12.
      Channel 1 (`ASK`):    driven by lit resonance x partial role-slot gap (|g_S - g_O| high) OR
                            low runner-up contrast ambiguity (C_12 < c_assert).
      Neither lit (`0-lit` OOD): both channels decay strictly below `theta_lit` -> `ABSTAIN` (Silence!).
    """
    c = S9BodyConfig() if cfg is None else cfg
    th = float(c.mouth_theta_lit)
    mu = float(c.mouth_mu_gate)
    g_gain = float(c.mouth_g_gate)
    gamma = float(c.mouth_gamma_inh)
    c_ass = float(c.mouth_c_assert)
    slot_th = float(c.mouth_slot_present_thresh)
    dt = float(c.mouth_dt)
    steps = int(c.mouth_n_steps)
    r0 = float(c.mouth_init_amp)
    noise_std = float(c.mouth_noise_std)

    gs = float(g_S)
    gr = float(g_R)
    go = float(g_O)
    if gs < 0.0:
        gs = 0.0
    elif gs > 1.0:
        gs = 1.0
    if gr < 0.0:
        gr = 0.0
    elif gr > 1.0:
        gr = 1.0
    if go < 0.0:
        go = 0.0
    elif go > 1.0:
        go = 1.0

    g_min = gs if gs <= go else go
    g_max = gs if gs >= go else go
    p_pos = float(lit_power_sum) if float(lit_power_sum) > 0.0 else 0.0
    has_hit = 1.0 if (int(n_lit) >= 1 and p_pos >= float(c.theta_lit)) else 0.0
    p_sat = p_pos / (p_pos + 0.5)
    c12_cl = float(c12_final)
    if c12_cl < 0.0:
        c12_cl = 0.0
    elif c12_cl > 1.0:
        c12_cl = 1.0

    # Completeness requires BOTH Subject & Object grounded and sharp contrast C_12
    c_ratio = (c12_cl / c_ass) if c_ass > 1e-6 else 1.0
    if c_ratio > 1.0:
        c_ratio = 1.0
    is_single = 1.0 if int(n_lit) == 1 else 0.0
    d_assert = has_hit * is_single * p_sat * g_min * c_ratio

    # Curiosity energy fires on a grounded partial memory with a missing entity slot OR competing rivals
    gap_energy = g_max - g_min
    if gap_energy < 0.0:
        gap_energy = 0.0
    ambig_gap = (c_ass - c12_cl) / (c_ass if c_ass > 1e-6 else 1.0)
    if ambig_gap < 0.0:
        ambig_gap = 0.0
    if int(n_lit) > 1:
        ambig_gap = 1.0
    curio_raw = 1.15 * gap_energy + 1.15 * ambig_gap
    if curio_raw > 1.0:
        curio_raw = 1.0
    d_ask = has_hit * p_sat * curio_raw

    drives = np.array([d_assert, d_ask], dtype=np.float64)
    r = np.array([r0, r0], dtype=np.float64)
    if rng_use is not None and noise_std > 0.0:
        r = r + noise_std * rng_use.standard_normal(2)
        np.maximum(r, 1e-4, out=r)

    base = mu + g_gain * drives
    for _ in range(steps):
        p = r * r
        lit_p = np.where(p >= th, p, 0.0)
        p_sum = float(lit_p[0] + lit_p[1])
        inh = p_sum - lit_p
        r = r + dt * (base - p - gamma * inh) * r
        np.clip(r, 1e-5, 3.0, out=r)

    p_assert = float(r[0] * r[0])
    p_ask = float(r[1] * r[1])
    assert_lit = p_assert >= th
    ask_lit = p_ask >= th

    if assert_lit and (not ask_lit):
        action = "ASSERT"
    elif ask_lit and (not assert_lit):
        action = "ASK"
    elif assert_lit and ask_lit:
        action = "ASK" if p_ask > p_assert else "ASSERT"
    else:
        action = "ABSTAIN"

    missing_role = "none"
    if action == "ASK":
        if gs >= slot_th and go < slot_th:
            missing_role = "object"
        elif go >= slot_th and gs < slot_th:
            missing_role = "subject"
        elif gr < slot_th and gs >= slot_th and go >= slot_th:
            missing_role = "relation"
        else:
            missing_role = "disambiguate"

    return {
        "action": action,
        "missing_role": missing_role,
        "p_assert": round(p_assert, 6),
        "p_ask": round(p_ask, 6),
        "d_assert": round(float(d_assert), 6),
        "d_ask": round(float(d_ask), 6),
        "g_S": round(gs, 6),
        "g_R": round(gr, 6),
        "g_O": round(go, 6),
    }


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
# Stage S9 Metriplectic Gauge Wire (`MetriplecticGaugeWireS9`, per-sector stride!)
# ---------------------------------------------------------------------------
class MetriplecticGaugeWireS9:
    """Stage S9 Online-Adapting Metriplectic Gauge Wire with Per-Sector Online Stride Counter."""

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
# Stage S9 Living Mind Body (`LivingMindS9Body`) — Native Roles + Lossless Lex + Curiosity Gate
# ---------------------------------------------------------------------------
class LivingMindS9Body:
    """
    Stage S9 Pure-Physics Living Mind Body:
      - Native Module-31 Orthogonal Role Tensor Memory (`T_role_val, V_role`) AND
        Native Lossless Lexical-Fact & Unigram Slot Buffers (`slot_lex_packed, slot_uni_packed`)
        with ZERO external side-dicts (`page_roles_by_id` permanently eliminated!).
      - Continuous-Time Stuart-Landau Voluntary Mouth & Curiosity Gate ODE (`ASSERT / ASK / ABSTAIN`).
      - Wave 21 Thm 4 Non-Tautological Runner-Up Contrast `C_12` Halting (`0/320` violations).
      - Per-Sector Online Gauge Stride & Clean `[0.88 -> 0.85]` Continuous Homeostatic Oscillator.
      - LITERAL ZERO `argmax` / sort / ranking anywhere in `d440_body.py`.
    """

    def __init__(
        self,
        cfg: S9BodyConfig,
        *,
        seed: int = 0,
        seed_tag: int = 440,
        metric_pullback: SymmetricMetricPullback | None = None,
        wire: MetriplecticGaugeWireS9 | None = None,
        K_role: np.ndarray | None = None,
    ) -> None:
        _require(
            cfg.dim >= 3 and cfg.n_fast_registers >= 2 and cfg.n_outer_registers >= 0,
            f"Invalid S9 body geometry: dim={cfg.dim}, M_fast={cfg.n_fast_registers}, M_outer={cfg.n_outer_registers}",
        )
        _require(
            cfg.halting_mode in ("runner_up_contrast", "legacy_all_osc_dom_frac"),
            f"Invalid halting_mode: {cfg.halting_mode!r}",
        )
        self.cfg: S9BodyConfig = cfg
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
        self.wire: MetriplecticGaugeWireS9 | None = wire

        if metric_pullback is not None:
            _require(
                metric_pullback.total_dim == self.dim,
                f"metric_pullback dim mismatch: {metric_pullback.total_dim} vs {self.dim}",
            )
            self.metric_pullback: SymmetricMetricPullback | None = metric_pullback
        else:
            self.metric_pullback = None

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
        # Native Module-31 role tensor slots `(M, 3, D)`
        self.T_role_val: np.ndarray = np.zeros((self.M, 3, self.dim), dtype=np.float64)
        self.V_role: np.ndarray = np.zeros((self.M, 3, self.dim), dtype=np.float64)
        # Native lossless role-tagged lexical fact & episode unigram slots `(M, D)`
        self.slot_lex_packed: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.slot_uni_packed: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.refrac_state: np.ndarray = np.zeros(self.M, dtype=np.float64)

        s0 = float(cfg.init_amp) / math.sqrt(2.0)
        self.w: np.ndarray = s0 * (self.rng.standard_normal(self.M) + 1j * self.rng.standard_normal(self.M))

        self.h_bar_state: float = float(cfg.h_bar_init)
        self.max_h_bar_seen: float = float(cfg.h_bar_init)

        self.causal_prev_tok: int = -1
        self.causal_prev_was_filler: bool = False
        self.causal_chain_depth: int = 0
        self.causal_chain_entity_tok: int = -1
        self.causal_last_op_tok: int = -1

        self._buf_p: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_amps: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_wi2: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_arg: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_fac: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_lit: np.ndarray = np.empty(self.M, dtype=bool)
        self._buf_litp: np.ndarray = np.empty(self.M, dtype=np.float64)
        self._buf_inh: np.ndarray = np.empty(self.M, dtype=np.float64)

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
        self.max_v_role_norm_on_recall: float = 0.0

    def reset_refractory_state(self) -> None:
        self.refrac_state.fill(0.0)

    def reset_working_registers_keep_gauge(self, episode_seed: int | None = None) -> None:
        """
        Clear ONLY `slice(0, self.M_fast)` (`T_key, K, T_val, V, T_role_val, V_role,
        slot_lex_packed, slot_uni_packed, refrac_state, w[:M_fast]`) while keeping BOTH
        `I_outer` `[M_fast:M]` AND live `wire.live_om_a` 100% bit-exact (`0.0` drift!).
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
            self.slot_lex_packed[hot] = 0.0
            self.slot_uni_packed[hot] = 0.0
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
        yv = np.asarray(y, dtype=np.float64).ravel()
        _require(len(yv) == self.dim, f"Value dim mismatch: {len(yv)} vs {self.dim}")
        if float(np.linalg.norm(yv)) <= 1e-12:
            return np.zeros(self.dim, dtype=np.float64)
        if self.cfg.pullback_values and self.metric_pullback is not None:
            return self.metric_pullback.apply_unit(yv)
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
        """Clock `C0` continuous-time Stuart-Landau + lit-only lateral-inhibition ODE (ZERO `argmax`!)."""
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

    def _physical_role_lex_readout(
        self,
        p: np.ndarray,
        lit: np.ndarray,
    ) -> tuple[
        np.ndarray,
        tuple[np.ndarray, np.ndarray, np.ndarray],
        tuple[float, float, float],
        tuple[dict[int, float], dict[int, float], dict[int, float]],
        dict[int, float],
    ]:
        """
        Pure physical Module-31 role-tensor + unnormalized grounding-amplitude + native lossless
        lexical/unigram readout strictly from physically lit oscillators (LITERAL ZERO `argmax`/sort!):
          - `g_p = ||sum_r w_r V_role[r, p]|| in [0, 1]` (NEVER hides missing role slots!)
          - `T_out = role_bind_tensor(y_S, y_R, y_O, K_role)`
          - `(lex_S, lex_R, lex_O)` & `uni_bag` superposed linearly over `lit_ids = np.nonzero(lit)[0]`
            weighted by `w_r = p_r / sum(p_lit)`!
        """
        z0 = np.zeros(self.dim, dtype=np.float64)
        if not np.any(lit):
            return (
                np.zeros((self.dim, self.dim), dtype=np.float64),
                (z0, z0.copy(), z0.copy()),
                (0.0, 0.0, 0.0),
                ({}, {}, {}),
                {},
            )
        weights = np.where(lit, p, 0.0)
        w_sum = float(np.sum(weights))
        if w_sum <= 1e-12:
            return (
                np.zeros((self.dim, self.dim), dtype=np.float64),
                (z0, z0.copy(), z0.copy()),
                (0.0, 0.0, 0.0),
                ({}, {}, {}),
                {},
            )
        w_norm = weights / w_sum
        v_roles_avg = np.tensordot(w_norm, self.V_role, axes=([0], [0]))  # (3, D)
        g_S = float(np.linalg.norm(v_roles_avg[0]))
        g_R = float(np.linalg.norm(v_roles_avg[1]))
        g_O = float(np.linalg.norm(v_roles_avg[2]))
        g_max_cur = g_S
        if g_R > g_max_cur:
            g_max_cur = g_R
        if g_O > g_max_cur:
            g_max_cur = g_O
        if g_max_cur > self.max_v_role_norm_on_recall:
            self.max_v_role_norm_on_recall = g_max_cur

        y_S_in = (v_roles_avg[0] / g_S) if g_S > 1e-12 else z0.copy()
        y_R_in = (v_roles_avg[1] / g_R) if g_R > 1e-12 else z0.copy()
        y_O_in = (v_roles_avg[2] / g_O) if g_O > 1e-12 else z0.copy()
        T_out = role_bind_tensor(y_S_in, y_R_in, y_O_in, self.K_role)
        y_S = role_unbind_tensor(T_out, self.K_role, 0)
        y_R = role_unbind_tensor(T_out, self.K_role, 1)
        y_O = role_unbind_tensor(T_out, self.K_role, 2)

        lex_s: dict[int, float] = {}
        lex_r: dict[int, float] = {}
        lex_o: dict[int, float] = {}
        uni_bag: dict[int, float] = {}
        lit_ids = np.nonzero(lit)[0]
        for r_idx in lit_ids.tolist():
            wr = float(w_norm[r_idx])
            if wr <= 1e-12:
                continue
            ls, lr, lo = unpack_role_lex_row(self.slot_lex_packed[r_idx])
            for tid, wv in ls.items():
                lex_s[tid] = lex_s.get(tid, 0.0) + wr * wv
            for tid, wv in lr.items():
                lex_r[tid] = lex_r.get(tid, 0.0) + wr * wv
            for tid, wv in lo.items():
                lex_o[tid] = lex_o.get(tid, 0.0) + wr * wv
            ub = unpack_uni_bag_row(self.slot_uni_packed[r_idx])
            for tid, cv in ub.items():
                uni_bag[tid] = uni_bag.get(tid, 0.0) + wr * cv

        return T_out, (y_S, y_R, y_O), (g_S, g_R, g_O), (lex_s, lex_r, lex_o), uni_bag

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
        lex_row: np.ndarray | None = None,
        uni_row: np.ndarray | None = None,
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
            if lex_row is not None:
                self.slot_lex_packed[r] = np.asarray(lex_row, dtype=np.float64).ravel()
            if uni_row is not None:
                self.slot_uni_packed[r] = np.asarray(uni_row, dtype=np.float64).ravel()

        return {
            "n_lit": int(len(lit_ids)),
            "recruited_spare": bool(recruited_spare),
            "committed_outer": bool(use_outer),
            "y_out_before": y_out_before,
        }

    def present_and_learn_role_bound_lex(
        self,
        x_raw: np.ndarray,
        z_S: np.ndarray,
        z_R: np.ndarray,
        z_O: np.ndarray,
        *,
        y_flat_override: np.ndarray | None = None,
        lex_row: np.ndarray | None = None,
        uni_row: np.ndarray | None = None,
        merge_existing_lex: bool = False,
        commit_broadcast: float = 0.0,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Clock `C0` + Clock `C1` Clause-Phased Orthogonal Role-Bound + Native Lossless Lexical Learning
        (`Module 31` + `Wave 17` + `Wave 21 Thm 1b`, ZERO `argmax`!):
          - Preserves exact zero-norm missing role slots (`||z_p|| == 0`) so partial memories stay genuinely
            partial until filled by closed-loop answer learning!
          - When `merge_existing_lex=True` (post-answer slot completion), merges newly learned role
            vectors & lexical tokens cleanly onto an existing lit trace!
        """
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        roles = (self._map_value(z_S), self._map_value(z_R), self._map_value(z_O))
        if y_flat_override is not None:
            y_flat = self._map_value(y_flat_override)
        else:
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
            is_fresh_overwrite = (not merge_existing_lex)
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
                elif is_fresh_overwrite:
                    # Explicitly zero missing role slot on fresh/overwrite write so partial memory has g_p == 0!
                    self.T_role_val[r, role_idx] = 0.0
                    self.V_role[r, role_idx] = 0.0
            if lex_row is not None:
                lr_arr = np.asarray(lex_row, dtype=np.float64).ravel()
                if merge_existing_lex and not recruited_spare:
                    self.slot_lex_packed[r] = merge_packed_role_lex_rows(self.slot_lex_packed[r], lr_arr)
                else:
                    self.slot_lex_packed[r] = lr_arr.copy()
            elif is_fresh_overwrite:
                self.slot_lex_packed[r] = 0.0
            if uni_row is not None:
                self.slot_uni_packed[r] = np.asarray(uni_row, dtype=np.float64).ravel().copy()
            elif is_fresh_overwrite:
                self.slot_uni_packed[r] = 0.0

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

    def query_role_lex_recall(
        self,
        x_raw: np.ndarray,
        *,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
        require_in_use: bool = True,
        familiarity_gate: bool = False,
        adaptive_settle: bool = False,
        run_voluntary_gate: bool = True,
    ) -> dict[str, Any]:
        """
        Clock `C0` pure SINGLE-PASS physical role-bound + lossless lexical recall (ZERO `argmax`!):
        Returns `y_out`, `T_out`, `(y_S, y_R, y_O)`, unnormalized grounding `(g_S, g_R, g_O)`,
        lossless unfolded `(lex_S, lex_R, lex_O)`, `uni_bag`, `c12_final`, AND continuous-time
        Stuart-Landau Voluntary Mouth & Curiosity Gate decision (`ASSERT / ASK / ABSTAIN`)!
        """
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        h = self.K @ x
        in_use = self.in_use_mask()
        if require_in_use and not np.any(in_use):
            z0 = np.zeros(self.dim, dtype=np.float64)
            gate = (
                voluntary_curiosity_gate_ode(0, 0.0, 0.0, 0.0, 0.0, 0.0, cfg, rng_use=rng_use)
                if run_voluntary_gate
                else None
            )
            return {
                "y_out": z0,
                "T_out": np.zeros((self.dim, self.dim), dtype=np.float64),
                "y_S": z0.copy(),
                "y_R": z0.copy(),
                "y_O": z0.copy(),
                "g_S": 0.0,
                "g_R": 0.0,
                "g_O": 0.0,
                "lex_S": {},
                "lex_R": {},
                "lex_O": {},
                "uni_bag": {},
                "n_lit": 0,
                "n_lit_fast": 0,
                "n_lit_outer": 0,
                "lit_power_sum": 0.0,
                "t_stop": 0,
                "a1_final": 0.0,
                "a2_final": 0.0,
                "c12_final": 0.0,
                "mouth_gate": gate,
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
        T_out, (y_S, y_R, y_O), (g_S, g_R, g_O), (lex_S, lex_R, lex_O), uni_bag = self._physical_role_lex_readout(p, lit)
        n_lit_q = int(np.sum(lit))
        n_lit_fast = int(np.sum(lit & self.fast_mask))
        n_lit_outer = int(np.sum(lit & self.outer_mask))
        lit_p_sum = float(np.sum(np.where(lit, p, 0.0)))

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

        gate = (
            voluntary_curiosity_gate_ode(n_lit_q, lit_p_sum, c12_fin, g_S, g_R, g_O, cfg, rng_use=rng_use)
            if run_voluntary_gate
            else None
        )
        return {
            "y_out": y_out,
            "T_out": T_out,
            "y_S": y_S,
            "y_R": y_R,
            "y_O": y_O,
            "g_S": float(g_S),
            "g_R": float(g_R),
            "g_O": float(g_O),
            "lex_S": lex_S,
            "lex_R": lex_R,
            "lex_O": lex_O,
            "uni_bag": uni_bag,
            "n_lit": n_lit_q,
            "n_lit_fast": n_lit_fast,
            "n_lit_outer": n_lit_outer,
            "lit_power_sum": float(lit_p_sum),
            "t_stop": int(t_stop),
            "a1_final": float(a1_fin),
            "a2_final": float(a2_fin),
            "c12_final": float(c12_fin),
            "mouth_gate": gate,
        }

    # --- Per-Sector Online Gauge Adaptation ---
    def dock_closed_loop_wire(self, wire: MetriplecticGaugeWireS9) -> None:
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
        _require(self.wire is not None, "MetriplecticGaugeWireS9 not docked!")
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
        _require(self.wire is not None, "MetriplecticGaugeWireS9 not docked!")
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
                "max_v_role_norm_on_recall": float(self.max_v_role_norm_on_recall),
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
            np.ascontiguousarray(self.slot_lex_packed, dtype="<f8").tobytes(),
            np.ascontiguousarray(self.slot_uni_packed, dtype="<f8").tobytes(),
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
    def from_bytes(cls, raw: bytes) -> "LivingMindS9Body":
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

        cfg = S9BodyConfig(**hdr["cfg"])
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
        slot_lex_packed = _take_f8((M, D))
        slot_uni_packed = _take_f8((M, D))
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
        wire: MetriplecticGaugeWireS9 | None = None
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
            wire = MetriplecticGaugeWireS9(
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
            seed_tag=int(hdr.get("seed_tag", 440)),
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
        body.slot_lex_packed = slot_lex_packed
        body.slot_uni_packed = slot_uni_packed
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
        body.max_v_role_norm_on_recall = float(cnt.get("max_v_role_norm_on_recall", 0.0))
        return body

    def max_abs_state_diff(self, other: "LivingMindS9Body") -> float:
        diffs = [
            float(np.max(np.abs(self.K_role - other.K_role))),
            float(np.max(np.abs(self.T_key - other.T_key))),
            float(np.max(np.abs(self.K - other.K))),
            float(np.max(np.abs(self.T_val - other.T_val))),
            float(np.max(np.abs(self.V - other.V))),
            float(np.max(np.abs(self.T_role_val - other.T_role_val))),
            float(np.max(np.abs(self.V_role - other.V_role))),
            float(np.max(np.abs(self.slot_lex_packed - other.slot_lex_packed))),
            float(np.max(np.abs(self.slot_uni_packed - other.slot_uni_packed))),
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


# ---------------------------------------------------------------------------
# Stage S9 Native Lossless Role + Lex Archive Dock (`S9ArchiveDock`, ZERO side-dicts!)
# ---------------------------------------------------------------------------
class S9ArchiveDock:
    """
    Native Two-Tier Hot/Cold Virtual-Memory & Sleep-Consolidation Dock coupling `LivingMindS9Body`
    to unmodified read-only `FoldCoreArchive v0.2.2` with ZERO external Python side-dicts!

    Every cold page natively stores `(K_content, V_content)` PLUS the 5-row trailer
    `[z_S, z_R, z_O, slot_lex_packed, slot_uni_packed]` directly inside `FoldCoreArchive`'s
    lossless IEEE-754 `<f8` `values` array. On cold recall, unfolded pages mount DIRECTLY into
    `body.K, body.V, body.V_role, body.T_role_val, body.slot_lex_packed, body.slot_uni_packed`
    under a strict eviction barrier and settle inside `body.query_role_lex_recall()` (ZERO `argmax`!),
    while verifying exact `0.0` drift on `I_outer` and `wire.live_om_a`!
    """

    def __init__(
        self,
        body: LivingMindS9Body,
        archive: FoldCoreArchive,
        *,
        paging_slots: int = 64,
    ) -> None:
        self.body: LivingMindS9Body = body
        self.archive: FoldCoreArchive = archive
        self.dim: int = int(body.dim)
        _require(self.dim == archive.dim, f"body dim {self.dim} != archive dim {archive.dim}")
        self.M_fast: int = int(body.M_fast)
        self.paging_slots: int = int(paging_slots)
        _require(1 <= self.paging_slots <= self.M_fast, f"Invalid paging_slots={self.paging_slots} vs M_fast={self.M_fast}")
        self.working_slots: int = self.M_fast - self.paging_slots
        self._page_slice: slice = slice(self.working_slots, self.M_fast)

        self.hot_hits: int = 0
        self.cold_unfold_recalls: int = 0
        self.sleep_cycles_run: int = 0
        self.sleep_pages_consolidated: int = 0
        self.max_outer_drift_during_paging: float = 0.0
        self.max_wire_live_om_drift_during_paging: float = 0.0
        self.outer_arrays_compared_count: int = 0
        self.wire_live_om_arrays_compared_count: int = 0

    def _snapshot_outer(self) -> tuple[np.ndarray, ...] | None:
        if int(self.body.M_outer) <= 0:
            return None
        sl_o = slice(self.M_fast, None)
        return (
            self.body.K[sl_o].copy(),
            self.body.T_key[sl_o].copy(),
            self.body.V[sl_o].copy(),
            self.body.T_val[sl_o].copy(),
            self.body.V_role[sl_o].copy(),
            self.body.T_role_val[sl_o].copy(),
            self.body.slot_lex_packed[sl_o].copy(),
            self.body.slot_uni_packed[sl_o].copy(),
        )

    def _check_outer_drift(self, snap: tuple[np.ndarray, ...] | None) -> float:
        if snap is None:
            return 0.0
        sl_o = slice(self.M_fast, None)
        cur = (
            self.body.K[sl_o],
            self.body.T_key[sl_o],
            self.body.V[sl_o],
            self.body.T_val[sl_o],
            self.body.V_role[sl_o],
            self.body.T_role_val[sl_o],
            self.body.slot_lex_packed[sl_o],
            self.body.slot_uni_packed[sl_o],
        )
        drift = 0.0
        for ca, oa in zip(cur, snap):
            self.outer_arrays_compared_count += 1
            if ca.shape != oa.shape:
                drift = math.inf
                break
            if oa.size > 0:
                da = np.abs(ca - oa)
                if not bool(np.all(np.isfinite(da))):
                    drift = math.inf
                    break
                dn = float(np.max(da))
                if dn > drift:
                    drift = dn
        if (not math.isfinite(drift)) or drift > self.max_outer_drift_during_paging:
            self.max_outer_drift_during_paging = drift
        return drift

    def _snapshot_wire_live_om(self) -> dict[Any, np.ndarray] | None:
        wire = self.body.wire
        if wire is None or not isinstance(wire.live_om_a, AbcMapping):
            return None
        return {tid: np.asarray(arr, dtype=np.float64).copy() for tid, arr in wire.live_om_a.items()}

    def _check_wire_live_om_drift(self, snap: dict[Any, np.ndarray] | None) -> float:
        if snap is None:
            return 0.0
        wire = self.body.wire
        if wire is None or set(wire.live_om_a.keys()) != set(snap.keys()):
            self.max_wire_live_om_drift_during_paging = math.inf
            return math.inf
        drift = 0.0
        for tid, oa in snap.items():
            ca = np.asarray(wire.live_om_a[tid], dtype=np.float64)
            self.wire_live_om_arrays_compared_count += 1
            if ca.shape != oa.shape:
                drift = math.inf
                break
            if oa.size > 0:
                da = np.abs(ca - oa)
                if not bool(np.all(np.isfinite(da))):
                    drift = math.inf
                    break
                dn = float(np.max(da))
                if dn > drift:
                    drift = dn
        if (not math.isfinite(drift)) or drift > self.max_wire_live_om_drift_during_paging:
            self.max_wire_live_om_drift_during_paging = drift
        return drift

    def _clear_hot_slice(self, sl: slice, rng_use: np.random.Generator) -> None:
        n_clr = int(sl.stop - sl.start)
        birth_dirs = row_l2_normalize(rng_use.standard_normal((n_clr, self.dim)))
        b_norm = float(self.body.cfg.birth_trace_norm)
        self.body.T_key[sl] = birth_dirs * b_norm
        self.body.K[sl] = birth_dirs
        self.body.T_val[sl] = 0.0
        self.body.V[sl] = 0.0
        self.body.T_role_val[sl] = 0.0
        self.body.V_role[sl] = 0.0
        self.body.slot_lex_packed[sl] = 0.0
        self.body.slot_uni_packed[sl] = 0.0

    def fold_role_lex_page(
        self,
        keys_content: np.ndarray,
        vals_content: np.ndarray,
        *,
        z_S: np.ndarray | None = None,
        z_R: np.ndarray | None = None,
        z_O: np.ndarray | None = None,
        lex_row: np.ndarray | None = None,
        uni_row: np.ndarray | None = None,
        gauge_fold_op: np.ndarray | None = None,
        content_frame_pos: int = 0,
    ) -> ArchivePageDescriptor:
        """
        Fold an episode's content `(keys_content, vals_content)` PLUS its native 5-row lossless trailer
        `[z_S, z_R, z_O, lex_row, uni_row]` directly into `FoldCoreArchive v0.2.2` (ZERO side-dict!).
        Trailer keys equal the normalized episode key centroid so Cold-Index Coherence Capital is pure.
        """
        K_c = np.ascontiguousarray(np.asarray(keys_content, dtype=np.float64))
        V_c = np.ascontiguousarray(np.asarray(vals_content, dtype=np.float64))
        if K_c.ndim == 1:
            K_c = K_c[None, :]
        if V_c.ndim == 1:
            V_c = V_c[None, :]
        _require(K_c.shape == V_c.shape and K_c.shape[0] >= 1 and K_c.shape[1] == self.dim,
                 f"Invalid content K/V shape: {K_c.shape}, {V_c.shape}")

        z0 = np.zeros(self.dim, dtype=np.float64)
        zs_v = _unit_vec(z_S) if (z_S is not None and float(np.linalg.norm(z_S)) > 1e-12) else z0.copy()
        zr_v = _unit_vec(z_R) if (z_R is not None and float(np.linalg.norm(z_R)) > 1e-12) else z0.copy()
        zo_v = _unit_vec(z_O) if (z_O is not None and float(np.linalg.norm(z_O)) > 1e-12) else z0.copy()
        lr_v = np.ascontiguousarray(np.asarray(lex_row, dtype=np.float64).ravel()) if lex_row is not None else z0.copy()
        ur_v = np.ascontiguousarray(np.asarray(uni_row, dtype=np.float64).ravel()) if uni_row is not None else z0.copy()
        _require(len(lr_v) == self.dim and len(ur_v) == self.dim, "Trailer lex/uni row dim mismatch")

        key_anchor = _unit_vec(np.mean(K_c, axis=0))
        if float(np.linalg.norm(key_anchor)) <= 1e-12:
            key_anchor = _unit_vec(K_c[0])
        K_trailer = np.tile(key_anchor[None, :], (TRAILER_ROWS, 1))
        V_trailer = np.vstack([zs_v, zr_v, zo_v, lr_v, ur_v])
        K_full = np.ascontiguousarray(np.vstack([K_c, K_trailer]), dtype=np.float64)
        V_full = np.ascontiguousarray(np.vstack([V_c, V_trailer]), dtype=np.float64)

        outer_snap = self._snapshot_outer()
        wire_snap = self._snapshot_wire_live_om()
        desc = self.archive.fold_episode_page(
            K_full,
            V_full,
            gauge_fold_op=gauge_fold_op,
            content_frame_pos=int(content_frame_pos),
        )
        self._check_outer_drift(outer_snap)
        self._check_wire_live_om_drift(wire_snap)
        return desc

    def sleep_consolidate_hot_to_cold(
        self,
        *,
        episode_seed: int | None = None,
    ) -> dict[str, Any]:
        """
        True Multi-Day Sleep Consolidation (Stage S9 `FCS-4`):
          1. Reads EVERY active Hot working-memory oscillator (`in_use_mask & fast_mask`, strictly
             inside `slice(0, M_fast)` — ZERO external cache of the day's facts!).
          2. Folds each active Hot trace `(K[r], V[r], V_role[r, 0..2], slot_lex_packed[r], slot_uni_packed[r])`
             natively into `FoldCoreArchive v0.2.2` under an eviction barrier.
          3. Calls `body.reset_working_registers_keep_gauge()` clearing ONLY `slice(0, M_fast)`
             while verifying EXACT `0.0` `I_outer` and `wire.live_om_a` drift!
          4. Runs Clock `C3` Cold-Index Coherence Capital consolidation (`archive.cold_index_pr`).
        """
        outer_snap = self._snapshot_outer()
        wire_snap = self._snapshot_wire_live_om()
        active_fast = np.nonzero(self.body.in_use_mask() & self.body.fast_mask)[0]
        n_before = int(len(active_fast))

        self.archive.begin_eviction_barrier()
        n_folded = 0
        try:
            for r_idx in active_fast.tolist():
                k_r = self.body.K[r_idx : r_idx + 1].copy()
                v_r = self.body.V[r_idx : r_idx + 1].copy()
                # If raw body had metric_pullback applied to K, K[r] is already unit in sensory space
                if float(np.linalg.norm(v_r)) <= 1e-12:
                    v_r = k_r.copy()
                self.fold_role_lex_page(
                    k_r,
                    v_r,
                    z_S=self.body.V_role[r_idx, 0].copy(),
                    z_R=self.body.V_role[r_idx, 1].copy(),
                    z_O=self.body.V_role[r_idx, 2].copy(),
                    lex_row=self.body.slot_lex_packed[r_idx].copy(),
                    uni_row=self.body.slot_uni_packed[r_idx].copy(),
                    content_frame_pos=self.archive.n_retained_pages,
                )
                n_folded += 1
        finally:
            self.archive.end_eviction_barrier()

        self.body.reset_working_registers_keep_gauge(episode_seed=episode_seed)
        outer_drift = self._check_outer_drift(outer_snap)
        wire_drift = self._check_wire_live_om_drift(wire_snap)
        self.sleep_cycles_run += 1
        self.sleep_pages_consolidated += n_folded
        return {
            "n_hot_before": n_before,
            "n_hot_after": int(self.body.n_in_use_fast()),
            "n_pages_folded": int(n_folded),
            "total_cold_pages": int(self.archive.n_retained_pages),
            "cold_index_pr": float(self.archive.cold_index_pr),
            "outer_drift": float(outer_drift),
            "wire_drift": float(wire_drift),
        }

    def query_two_tier_role_lex_recall(
        self,
        query_raw: np.ndarray,
        *,
        top_k_pages: int = 2,
        check_hot_first: bool = True,
        familiarity_gate: bool = False,
        adaptive_settle: bool = False,
        u_mind_rank: int = 0,
        run_voluntary_gate: bool = True,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        True two-tier physical `C0` role + lossless-lexical recall (LITERAL ZERO `argmax`, ZERO side-dicts!):
          1. Optionally checks Hot `LivingMindS9Body` first (`check_hot_first=True`) with familiarity gate.
          2. On Hot miss, runs `FoldCoreArchive` zero-`argmax` `C0` Cold-Index radar.
          3. Unfolds selected cold pages under an eviction barrier, strips the native 5-row trailer
             `[z_S, z_R, z_O, lex_row, uni_row]` of each page, mounts `(K_c, V_c, V_role, slot_lex_packed,
             slot_uni_packed)` DIRECTLY into `body`'s paging slab, and executes `body.query_role_lex_recall()`!
          4. Restores the paging slab, ends barrier, refolds pages, and verifies exact `0.0` `I_outer` & `wire` drift!
        """
        q_raw = np.asarray(query_raw, dtype=np.float64).ravel()
        _require(int(q_raw.shape[0]) == self.dim, f"query_raw dim mismatch: {q_raw.shape[0]} vs {self.dim}")
        raw_norm = float(np.linalg.norm(q_raw))
        q_u = (q_raw / raw_norm) if raw_norm > 1e-12 else np.zeros(self.dim, dtype=np.float64)
        rng = self.archive.rng if rng_use is None else rng_use

        if check_hot_first and raw_norm > float(self.archive.cfg.min_query_norm_gate) and int(self.body.n_in_use()) > 0:
            hot_res = self.body.query_role_lex_recall(
                q_u,
                require_in_use=True,
                familiarity_gate=True,
                adaptive_settle=bool(adaptive_settle),
                run_voluntary_gate=bool(run_voluntary_gate),
                rng_use=rng,
            )
            if int(hot_res["n_lit"]) >= 1:
                self.hot_hits += 1
                return {
                    **hot_res,
                    "source": "hot",
                    "selected_page_ids": [],
                    "unfolded_n_tokens": 0,
                    "radar_raw_energy_peak": 1.0,
                    "U_mind": None,
                }

        def _empty_result(src_label: str, rad_peak: float) -> dict[str, Any]:
            z0 = np.zeros(self.dim, dtype=np.float64)
            gate = (
                voluntary_curiosity_gate_ode(0, 0.0, 0.0, 0.0, 0.0, 0.0, self.body.cfg, rng_use=rng)
                if run_voluntary_gate
                else None
            )
            return {
                "y_out": z0,
                "T_out": np.zeros((self.dim, self.dim), dtype=np.float64),
                "y_S": z0.copy(),
                "y_R": z0.copy(),
                "y_O": z0.copy(),
                "g_S": 0.0,
                "g_R": 0.0,
                "g_O": 0.0,
                "lex_S": {},
                "lex_R": {},
                "lex_O": {},
                "uni_bag": {},
                "n_lit": 0,
                "n_lit_fast": 0,
                "n_lit_outer": 0,
                "lit_power_sum": 0.0,
                "t_stop": 0,
                "a1_final": 0.0,
                "a2_final": 0.0,
                "c12_final": 0.0,
                "mouth_gate": gate,
                "source": src_label,
                "selected_page_ids": [],
                "unfolded_n_tokens": 0,
                "radar_raw_energy_peak": float(rad_peak),
                "U_mind": None,
            }

        if self.archive.n_retained_pages == 0:
            return _empty_result("empty_archive", 0.0)

        # If body has metric_pullback, radar runs in the same raw sensory space K_c was folded in
        descs = self.archive.radar_select_pages(q_raw, top_k=int(top_k_pages), rng_use=rng)
        rad_peak = float(self.archive.last_radar_raw_energy_peak)
        sel_ids = [int(d.page_id) for d in descs]
        if len(sel_ids) == 0:
            return _empty_result("radar_abstained", rad_peak)

        sl = self._page_slice
        unfolded_ids: list[int] = []
        saved_slice: tuple[np.ndarray, ...] | None = None
        barrier_entered = False
        body_exc = False
        outer_snap = None
        wire_snap = None
        n_unf_content = 0
        U_mind_out: np.ndarray | None = None

        try:
            page_blocks: list[tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = []
            for pid in sel_ids:
                Kp, Vp = self.archive.unfold_pages_exact([pid])
                unfolded_ids.append(pid)
                _require(int(Kp.shape[0]) > TRAILER_ROWS, f"Cold page {pid} has {Kp.shape[0]} rows <= TRAILER_ROWS={TRAILER_ROWS}")
                n_c = int(Kp.shape[0]) - TRAILER_ROWS
                if n_unf_content + n_c > self.paging_slots:
                    break
                Kc = Kp[:n_c]
                Vc = Vp[:n_c]
                z_S_p = Vp[n_c]
                z_R_p = Vp[n_c + 1]
                z_O_p = Vp[n_c + 2]
                lex_p = Vp[n_c + 3]
                uni_p = Vp[n_c + 4]
                page_blocks.append((Kc, Vc, z_S_p, z_R_p, z_O_p, lex_p, uni_p))
                n_unf_content += n_c

            _require(len(page_blocks) >= 1 and n_unf_content >= 1, "paging_slots too small to mount unfolded page")

            if int(u_mind_rank) > 0:
                V_top = page_blocks[0][1]
                if int(V_top.shape[0]) >= 1:
                    _, _, Vt = np.linalg.svd(V_top, full_matrices=False)
                    r_eff = int(u_mind_rank) if int(u_mind_rank) <= int(Vt.shape[0]) else int(Vt.shape[0])
                    U_mind_out = np.ascontiguousarray(Vt[:r_eff].T, dtype=np.float64)

            saved_slice = (
                self.body.T_key[sl].copy(),
                self.body.K[sl].copy(),
                self.body.T_val[sl].copy(),
                self.body.V[sl].copy(),
                self.body.T_role_val[sl].copy(),
                self.body.V_role[sl].copy(),
                self.body.slot_lex_packed[sl].copy(),
                self.body.slot_uni_packed[sl].copy(),
            )
            outer_snap = self._snapshot_outer()
            wire_snap = self._snapshot_wire_live_om()

            self.archive.begin_eviction_barrier()
            barrier_entered = True
            self._clear_hot_slice(sl, rng)

            cursor = sl.start
            for Kc, Vc, z_S_p, z_R_p, z_O_p, lex_p, uni_p in page_blocks:
                n_c = int(Kc.shape[0])
                m_sl = slice(cursor, cursor + n_c)
                if self.body.metric_pullback is not None:
                    K_m = np.vstack([self.body.metric_pullback.apply_unit(Kc[i]) for i in range(n_c)])
                else:
                    K_m = row_l2_normalize(Kc)
                if self.body.metric_pullback is not None and bool(self.body.cfg.pullback_values):
                    V_m = np.vstack([self.body.metric_pullback.apply_unit(Vc[i]) for i in range(n_c)])
                else:
                    V_m = row_l2_normalize(Vc)

                self.body.T_key[m_sl] = K_m * 2.0
                self.body.K[m_sl] = K_m
                self.body.T_val[m_sl] = V_m * 2.0
                self.body.V[m_sl] = V_m
                # Mount native Module-31 role tensor + lossless lexical/unigram rows DIRECTLY into `body`!
                self.body.T_role_val[m_sl, 0, :] = z_S_p * 2.0
                self.body.V_role[m_sl, 0, :] = z_S_p
                self.body.T_role_val[m_sl, 1, :] = z_R_p * 2.0
                self.body.V_role[m_sl, 1, :] = z_R_p
                self.body.T_role_val[m_sl, 2, :] = z_O_p * 2.0
                self.body.V_role[m_sl, 2, :] = z_O_p
                self.body.slot_lex_packed[m_sl] = lex_p
                self.body.slot_uni_packed[m_sl] = uni_p
                cursor += n_c

            rec = self.body.query_role_lex_recall(
                q_u,
                require_in_use=True,
                familiarity_gate=bool(familiarity_gate),
                adaptive_settle=bool(adaptive_settle),
                run_voluntary_gate=bool(run_voluntary_gate),
                rng_use=rng,
            )
            self.cold_unfold_recalls += 1
        except Exception:
            body_exc = True
            raise
        finally:
            if barrier_entered:
                self.archive.end_eviction_barrier()
            if saved_slice is not None:
                self.body.T_key[sl] = saved_slice[0]
                self.body.K[sl] = saved_slice[1]
                self.body.T_val[sl] = saved_slice[2]
                self.body.V[sl] = saved_slice[3]
                self.body.T_role_val[sl] = saved_slice[4]
                self.body.V_role[sl] = saved_slice[5]
                self.body.slot_lex_packed[sl] = saved_slice[6]
                self.body.slot_uni_packed[sl] = saved_slice[7]
            if unfolded_ids and (not self.archive.eviction_barrier_active):
                if body_exc:
                    try:
                        self.archive.refold_pages(unfolded_ids)
                    except Exception:
                        pass
                else:
                    self.archive.refold_pages(unfolded_ids)

        self._check_outer_drift(outer_snap)
        self._check_wire_live_om_drift(wire_snap)

        return {
            **rec,
            "source": "cold_unfold",
            "selected_page_ids": sel_ids,
            "unfolded_n_tokens": int(n_unf_content),
            "radar_raw_energy_peak": float(rad_peak),
            "U_mind": U_mind_out,
        }


# ---------------------------------------------------------------------------
# Comprehensive Seed-0 Stage S9 Body Invariants (ZERO assert, ZERO argmax, REAL future mutation!)
# ---------------------------------------------------------------------------
def verify_all_stage_s9_body_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 verification of EVERY Stage S9 physical & algebraic law:
      1. Module 31 + Wave 21 Thm 1 exact orthogonal role tensor binding/unbinding (`< 1e-14`) & swap separation.
      2. Wave 21 Thm 4 exact `O(M)` quiet-bath invariance of `C_12` (`0.0` drift across +10,000 quiet oscs).
      3. Clean `[0.88 -> 0.85]` occupancy-switched continuous homeostatic ODE.
      4. Per-sector online gauge stride (`d437 M1` cure).
      5. Native lossless packed role-lex & unigram codec round-trip + merge exactness.
      6. Continuous-time Stuart-Landau Voluntary Mouth & Curiosity Gate ODE (`ASSERT / ASK(obj/subj/disambig) / ABSTAIN`).
      7. `S9ArchiveDock` native cold-page unfold (ZERO external side-dict!), non-zero `body.V_role` during unfold,
         exact `0.0` `I_outer` & `wire.live_om_a` drift, AND bit-exact zero-pickle vault round-trip (`0.000e+00`)!
      8. Multi-day Sleep Consolidation (`sleep_consolidate_hot_to_cold`): `0.0` `I_outer` & `wire` drift, hot cleared
         `> 0 -> 0`, post-sleep cold recall recovers role vectors (`cos > 0.999`) AND exact lossless lexical tokens!
      9. REAL future-mutated causality check (`d439 m1` cure!): length-12 streams sharing prefix `(3,0,1,4)` with
         mutated 8-token futures -> `prefix_diff == 0.000e+00` at `t=3` AND genuine downstream `final_diff > 0.0`!
    """
    rng = np.random.default_rng(np.random.SeedSequence([0, 440, 99]))
    D = 64
    I_D = np.eye(D, dtype=np.float64)

    # 1. Module 31 exact role tensor unbinding & swap separation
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
    role_tensor_ok = bool(unbind_err < 1e-14 and swap_frob_err < 1e-12)

    # 2. Wave 21 Thm 4 exact C_12 quiet-bath invariance
    a_clean = np.array([1.0, 0.25], dtype=np.float64)
    a_tie = np.array([0.80, 0.80, 0.10], dtype=np.float64)
    _, _, c_clean = compute_runner_up_contrast(a_clean)
    _, _, c_tie = compute_runner_up_contrast(a_tie)
    quiet_10k = rng.uniform(0.0, 0.24, size=10000)
    _, _, c_clean_10k = compute_runner_up_contrast(np.concatenate([a_clean, quiet_10k]))
    c12_bath_diff = abs(c_clean_10k - c_clean)
    c12_ok = bool(abs(c_clean - 0.75) < 1e-14 and c_tie == 0.0 and c12_bath_diff == 0.0)

    # 3. Clean [0.88 -> 0.85] occupancy-switched continuous ODE
    h_unc = 0.80
    h_crd = 0.80
    cap_u = 0.88
    cap_c = 0.85
    for _ in range(40):
        h_unc, _, cap_u = cont_hbar_osc_occ_step(h_unc, 1.10, 0.25)
        h_crd, _, cap_c = cont_hbar_osc_occ_step(h_crd, 1.10, 0.85)
    cont_osc_ok = (0.86 < h_unc < 0.88) and (0.84 < h_crd < 0.85) and (abs((cap_u - cap_c) - 0.03) < 1e-12)

    # 4. Per-sector online gauge stride
    B_L = su2_left_basis_so4()
    nb = D // 4
    R_true_ops: dict[int, np.ndarray] = {}
    for oid in (0, 1, 2):
        R_op = np.zeros((D, D), dtype=np.float64)
        for b in range(nb):
            R_op[4 * b : 4 * b + 4, 4 * b : 4 * b + 4] = expm_skew_so_d(1.1 * B_L[oid])
        R_true_ops[oid] = R_op

    X_u = row_l2_normalize(rng.standard_normal((160, D)))
    wire_live = MetriplecticGaugeWireS9(
        D,
        live_om_a={oid: np.zeros((3, nb, 4, 4), dtype=np.float64) for oid in (0, 1, 2)},
        live_om_order=(0, 1, 2),
        fiber_block_size=4,
        discovered_operator_ids=(0, 1, 2),
        sector_taus=np.array([1.0, 0.0, 0.0], dtype=np.float64),
        snap_fillers_to_identity=True,
    )
    body_live = LivingMindS9Body(
        S9BodyConfig(dim=D, n_fast_registers=64, n_outer_registers=12),
        seed=4400,
        wire=wire_live,
    )
    for i in range(18):
        oid = i % 3
        x_i = X_u[i + oid * 20]
        body_live.step_online_gauge_observation(0, oid, x_i, R_true_ops[oid] @ x_i, update_stride=3)
        body_live.step_online_gauge_observation(1, oid, x_i, R_true_ops[oid] @ x_i, update_stride=3)
    per_sector_steps_ok = bool(int(wire_live.sector_gauge_steps[0]) == 6 and int(wire_live.sector_gauge_steps[1]) == 6)

    # 5. Native lossless packed lexical + unigram codec round-trip & merge
    lex_part = pack_role_lex_row([(101, 0, 5.25), (202, 1, 3.50)], dim=D)
    lex_ans = pack_role_lex_row([(303, 2, 6.75)], dim=D)
    lex_m = merge_packed_role_lex_rows(lex_part, lex_ans)
    u_s, u_r, u_o = unpack_role_lex_row(lex_m)
    uni_r = pack_uni_bag_row([(101, 4.0), (303, 2.5)], dim=D)
    u_bag = unpack_uni_bag_row(uni_r)
    codec_ok = bool(
        101 in u_s and 202 in u_r and 303 in u_o
        and abs(u_s[101] - 5.25) < 0.01
        and abs(u_o[303] - 6.75) < 0.01
        and abs(u_bag.get(101, 0.0) - 4.0) < 1e-6
        and abs(u_bag.get(303, 0.0) - 2.5) < 1e-6
    )

    # 6. Continuous-time Stuart-Landau Voluntary Mouth & Curiosity Gate ODE
    g_assert = voluntary_curiosity_gate_ode(1, 2.5, 0.90, 1.0, 1.0, 1.0, body_live.cfg)
    g_ask_obj = voluntary_curiosity_gate_ode(1, 2.5, 0.90, 1.0, 1.0, 0.0, body_live.cfg)
    g_ask_subj = voluntary_curiosity_gate_ode(1, 2.5, 0.90, 0.0, 1.0, 1.0, body_live.cfg)
    g_ask_amb = voluntary_curiosity_gate_ode(1, 2.5, 0.08, 1.0, 1.0, 1.0, body_live.cfg)
    g_abstain = voluntary_curiosity_gate_ode(0, 0.0, 0.0, 0.0, 0.0, 0.0, body_live.cfg)
    mouth_gate_ok = bool(
        g_assert["action"] == "ASSERT"
        and g_ask_obj["action"] == "ASK" and g_ask_obj["missing_role"] == "object"
        and g_ask_subj["action"] == "ASK" and g_ask_subj["missing_role"] == "subject"
        and g_ask_amb["action"] == "ASK" and g_ask_amb["missing_role"] == "disambiguate"
        and g_abstain["action"] == "ABSTAIN"
    )

    # 7. Native S9ArchiveDock cold-page unfold + zero-pickle vault round-trip (ZERO side-dicts!)
    for i in range(3):
        body_live.present_and_learn(X_u[80 + i], X_u[90 + i], commit_broadcast=1.0, rng_use=rng)
    archive = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=4401))
    dock = S9ArchiveDock(body_live, archive, paging_slots=24)
    dock.fold_role_lex_page(
        X_u[100:104], X_u[120:124], z_S=z_S, z_R=z_R, z_O=z_O, lex_row=lex_m, uni_row=uni_r,
    )
    dock.fold_role_lex_page(
        X_u[104:108], X_u[124:128], z_S=z_O, z_R=z_R, z_O=z_S, lex_row=lex_part, uni_row=uni_r,
    )
    body_b = body_live.to_bytes()
    _, vault_b = archive.export_portable_vault(I_D)
    body_reborn = LivingMindS9Body.from_bytes(body_b)
    archive_reborn = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=4401))
    archive_reborn.import_portable_vault(vault_b, I_D)
    dock_reborn = S9ArchiveDock(body_reborn, archive_reborn, paging_slots=24)

    r_live = dock.query_two_tier_role_lex_recall(
        X_u[101], top_k_pages=1, check_hot_first=False, rng_use=np.random.default_rng(4407),
    )
    r_reb = dock_reborn.query_two_tier_role_lex_recall(
        X_u[101], top_k_pages=1, check_hot_first=False, rng_use=np.random.default_rng(4407),
    )
    vault_role_diff = max(
        float(np.max(np.abs(r_live["y_out"] - r_reb["y_out"]))),
        float(np.max(np.abs(r_live["y_S"] - r_reb["y_S"]))),
        float(np.max(np.abs(r_live["y_R"] - r_reb["y_R"]))),
        float(np.max(np.abs(r_live["y_O"] - r_reb["y_O"]))),
    )
    vault_lex_exact = bool(
        r_live["lex_S"] == r_reb["lex_S"]
        and r_live["lex_R"] == r_reb["lex_R"]
        and r_live["lex_O"] == r_reb["lex_O"]
        and r_live["uni_bag"] == r_reb["uni_bag"]
        and 101 in r_reb["lex_S"]
        and 303 in r_reb["lex_O"]
    )
    dock_role_cos = min(
        float(np.dot(r_live["y_S"], z_S)),
        float(np.dot(r_live["y_R"], z_R)),
        float(np.dot(r_live["y_O"], z_O)),
    )
    dock_ok = bool(
        dock.max_outer_drift_during_paging == 0.0
        and dock.max_wire_live_om_drift_during_paging == 0.0
        and dock.outer_arrays_compared_count > 0
        and dock.wire_live_om_arrays_compared_count > 0
        and body_live.max_v_role_norm_on_recall > 0.99
        and dock_role_cos > 0.999
        and vault_role_diff == 0.0
        and vault_lex_exact
    )

    # 8. Multi-day Sleep Consolidation (`sleep_consolidate_hot_to_cold`): 0.0 I_outer & wire drift + post-sleep recall!
    body_live.present_and_learn_role_bound_lex(
        X_u[70], z_S, z_R, z_O, lex_row=lex_m, uni_row=uni_r, commit_broadcast=0.0, rng_use=rng,
    )
    sleep_res = dock.sleep_consolidate_hot_to_cold(episode_seed=4409)
    r_post_sleep = dock.query_two_tier_role_lex_recall(
        X_u[70], top_k_pages=1, check_hot_first=True, rng_use=np.random.default_rng(4410),
    )
    post_sleep_cos = min(
        float(np.dot(r_post_sleep["y_S"], z_S)),
        float(np.dot(r_post_sleep["y_R"], z_R)),
        float(np.dot(r_post_sleep["y_O"], z_O)),
    )
    sleep_ok = bool(
        sleep_res["n_hot_before"] > 0
        and sleep_res["n_hot_after"] == 0
        and sleep_res["outer_drift"] == 0.0
        and sleep_res["wire_drift"] == 0.0
        and r_post_sleep["source"] == "cold_unfold"
        and post_sleep_cos > 0.999
        and 101 in r_post_sleep["lex_S"]
        and 303 in r_post_sleep["lex_O"]
    )

    # 8b. R3 1-bit SHA-256 tamper rejection
    r3_diff = body_live.max_abs_state_diff(LivingMindS9Body.from_bytes(body_live.to_bytes()))
    tampered = bytearray(body_b)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS9Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True

    # 9. REAL Future-Mutated Causality Check (`d439 m1` cure!): length-12 streams sharing prefix (3,0,1,4)
    U_tok = row_l2_normalize(rng.standard_normal((12, D)))
    W_tok = row_l2_normalize(rng.standard_normal((12, D)))
    w_c1 = MetriplecticGaugeWireS9(D, {0: R_true_ops[0], 1: R_true_ops[1]}, discovered_operator_ids=(0, 1))
    w_c2 = MetriplecticGaugeWireS9(D, {0: R_true_ops[0], 1: R_true_ops[1]}, discovered_operator_ids=(0, 1))
    b_c1 = LivingMindS9Body(S9BodyConfig(dim=D, n_fast_registers=8, n_outer_registers=8), seed=4402, wire=w_c1)
    b_c2 = LivingMindS9Body(S9BodyConfig(dim=D, n_fast_registers=8, n_outer_registers=8), seed=4402, wire=w_c2)
    stream_a = (3, 0, 1, 4, 5, 6, 0, 7, 8, 1, 9, 10)
    stream_b = (3, 0, 1, 4, 11, 10, 1, 9, 2, 0, 5, 6)
    snap_a_pre = b""
    snap_b_pre = b""
    for step_t in range(len(stream_a)):
        b_c1.step_causal_token(stream_a[step_t], U_tok, W_tok)
        b_c2.step_causal_token(stream_b[step_t], U_tok, W_tok)
        if step_t == 3:
            snap_a_pre = b_c1.to_bytes()
            snap_b_pre = b_c2.to_bytes()
    causal_prefix_diff = LivingMindS9Body.from_bytes(snap_a_pre).max_abs_state_diff(
        LivingMindS9Body.from_bytes(snap_b_pre)
    )
    causal_final_diff = b_c1.max_abs_state_diff(b_c2)
    causal_ok = bool(causal_prefix_diff == 0.0 and snap_a_pre == snap_b_pre and causal_final_diff > 0.1)

    passed = bool(
        role_tensor_ok
        and c12_ok
        and cont_osc_ok
        and per_sector_steps_ok
        and codec_ok
        and mouth_gate_ok
        and dock_ok
        and sleep_ok
        and r3_diff == 0.0
        and tamper_rejected
        and causal_ok
    )
    _require(
        passed,
        f"Stage S9 body invariants failed: role={role_tensor_ok}, c12={c12_ok}, cont={cont_osc_ok}, "
        f"sec={per_sector_steps_ok}, codec={codec_ok}, gate={mouth_gate_ok}, dock={dock_ok}, "
        f"sleep={sleep_ok}, r3={r3_diff}, tamper={tamper_rejected}, causal={causal_ok} "
        f"(pre={causal_prefix_diff}, fin={causal_final_diff})",
    )
    return {
        "passed": passed,
        "role_tensor_unbind_err": float(unbind_err),
        "role_tensor_swap_frob_err": float(swap_frob_err),
        "c12_quiet_bath_10k_diff": float(c12_bath_diff),
        "cont_hbar_osc_occ_ok": bool(cont_osc_ok),
        "per_sector_stride_ok": bool(per_sector_steps_ok),
        "lossless_codec_ok": bool(codec_ok),
        "voluntary_curiosity_gate_ok": bool(mouth_gate_ok),
        "native_dock_ok": bool(dock_ok),
        "native_dock_role_min_cos": round(dock_role_cos, 6),
        "native_dock_v_role_max_norm": round(float(body_live.max_v_role_norm_on_recall), 6),
        "native_vault_role_diff": float(vault_role_diff),
        "native_vault_lex_exact": bool(vault_lex_exact),
        "native_dock_outer_drift": float(dock.max_outer_drift_during_paging),
        "native_dock_wire_drift": float(dock.max_wire_live_om_drift_during_paging),
        "sleep_consolidate_ok": bool(sleep_ok),
        "sleep_outer_drift": float(sleep_res["outer_drift"]),
        "sleep_wire_drift": float(sleep_res["wire_drift"]),
        "sleep_post_recall_cos": round(post_sleep_cos, 6),
        "r3_roundtrip_max_diff": float(r3_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
        "causal_prefix_diff": float(causal_prefix_diff),
        "causal_final_diff": round(float(causal_final_diff), 6),
    }


__all__ = [
    "LivingMindS9Body",
    "MetriplecticGaugeWireS9",
    "S9ArchiveDock",
    "S9BodyConfig",
    "TRAILER_ROWS",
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
    "merge_packed_role_lex_rows",
    "pack_role_lex_row",
    "pack_uni_bag_row",
    "role_bind_tensor",
    "role_unbind_tensor",
    "smooth_bounded_hbar_target",
    "su2_left_basis_so4",
    "unpack_role_lex_row",
    "unpack_uni_bag_row",
    "verify_all_stage_s9_body_invariants",
    "voluntary_curiosity_gate_ode",
]

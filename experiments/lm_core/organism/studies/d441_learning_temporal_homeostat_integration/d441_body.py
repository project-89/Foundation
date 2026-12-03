"""
Stage S10 Unified Single-Spine Living Mind Organism (`d441_body.py`):
`LivingMindS10Body`, `MetriplecticGaugeWireS10`, `S10BodyConfig`, `HomeostatParamsS10`.

Progressively integrates 5 core `LM-ARCH-V3` Living Mind organs onto ONE unified coupled-oscillator spine:
  1. `LEARNING` (#3, `C1`): Reciprocal `C0` Stuart-Landau/Lohe energy network (`K_fast = K_fast^T`,
     hollow `diag = 0`), exact Centered `+/-beta` Equilibrium Propagation with Hard-Off Global
     Invariant #2 Scheduler (`directedOverlayActive = False`, `wire_gain = 0.0`, `homeostat_frozen = True`),
     plus `RegularizedProtectedInnovation` orthogonal complement projection for continual learning.
  2. `TEMPORAL` (#11, `C1/C2`): Active non-Abelian `SO(D)` `MetriplecticGaugeWireS10` (`||R - I||_F > 2.0`,
     `||[R_0, R_1]||_F > 1.0`) with exact `I_outer (+) Q_in` block-orthogonal commit-slot factoring
     (`0.0` `I_outer` drift under active `Q_in` distractors), symmetric local forward eligibility traces,
     and regime-partitioned multi-stage traces (`CausalSequenceChaining.lean`, ZERO reverse BPTT!).
  3. `HOMEOSTAT` (#13, `C4`): Endogenous Multiphase Operating-Point Selector mapping ONLY local
     oscillator observables `(coherence_R, familiarity_margin, bg_pressure)` (ZERO oracle task/regime IDs!)
     to `(T_noise, h_bar, mu)` across `Cold_Recall`, `Critical_Retention`, and `Hot_Exploration`
     (`ExplorationHeat.lean` + Wave 20 ceiling), frozen during `C1` EP!
  4. `ARCHIVE` (#12, `C3`): Equal-Capacity Sleep Replay Consolidation into `ProductBundleFoldCoreArchive`
     via offline `C0` resonant denoising + Coherence Capital Gram orthogonalization (`(K K^T - I) K`),
     with fail-closed active non-identity wire & `I_outer` drift certification (curing `d440 B3` & `Neon M1`!).
  5. `MOUTH` (#8, `C0/C1/C5`): EP-Legal Physical Mouth (`J_mouth` inside reciprocal energy with physical
     reciprocal back-action `+g_mouth J_mouth^T y` into hidden oscillators!), obeying `ReciprocalBackAction`
     scale `g* = kappa / (b * sqrt(6))`, `AnswerHomeostasis` per-unit column norm cap `kappa`, and
     `FillerLoop` sub-unit closed-loop gain `< 0.95` + Wave 21 `C_12` non-tautological halting.
  6. Hollow (`j != i`) Lateral Inhibition on associative `C0` recall (directly curing `d440 B1`!).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO ML/autograd libraries, ZERO `pickle`, ZERO bare `assert`s!
  - LITERAL ZERO `argmax` / `argmin` / `argsort` / `argpartition` / `partition` / `sort` / `sorted` /
    `svd` / disguised `max(..., key=)` / `min(..., key=)` / `max(<gen>)` ANYWHERE in this file!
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

from d441_vault import (  # noqa: E402
    ProductBundleFoldCoreArchive,
    _require,
    expm_skew_so_d,
    row_l2_normalize,
    su2_left_basis_so4,
    unit_vec,
)

_S10_MAGIC: bytes = b"LMS10BDY"
_S10_VERSION: int = 1


# ---------------------------------------------------------------------------
# Pure Scalar Order-Parameter & Norm Utilities (LITERAL ZERO argmax/sort/svd!)
# ---------------------------------------------------------------------------
def compute_runner_up_contrast(amps: np.ndarray) -> tuple[float, float, float]:
    """
    Exact all-oscillator top-1 amplitude `a_(1)`, runner-up `a_(2)`, and runner-up contrast
    `C_12 = (a_(1) - a_(2)) / a_(1) in [0, 1]` (`Wave 21 Thm 4`).
    Strictly pure scalar max reductions — LITERAL ZERO `argmax` / `sort` / `partition`!
    """
    arr = np.asarray(amps, dtype=np.float64).ravel()
    if arr.size == 0:
        return 0.0, 0.0, 0.0
    a1 = float(np.max(arr))
    if a1 <= 1e-12:
        return 0.0, 0.0, 0.0
    if arr.size == 1:
        return a1, 0.0, 1.0
    is_top = arr >= (a1 - 1e-15)
    n_top = int(np.sum(is_top))
    if n_top >= 2:
        a2 = a1
    else:
        other = np.where(is_top, 0.0, arr)
        a2 = float(np.max(other))
    c12 = (a1 - a2) / a1
    if c12 < 0.0:
        c12 = 0.0
    elif c12 > 1.0:
        c12 = 1.0
    return float(a1), float(a2), float(c12)


def spectral_norm_power_iter(M: np.ndarray, n_iters: int = 20) -> float:
    """
    Deterministic pure-NumPy spectral norm `||M||_2` via symmetric power iteration on `M^T M`
    (ZERO `svd`, ZERO `argmax`, ZERO `sort`!).
    """
    A = np.asarray(M, dtype=np.float64)
    if A.size == 0:
        return 0.0
    frob = float(np.linalg.norm(A, ord="fro"))
    if frob <= 1e-15:
        return 0.0
    m, n = A.shape
    # Deterministic non-degenerate starting vector
    if m <= n:
        G = A @ A.T
        v = np.linspace(1.0, 2.0, m, dtype=np.float64)
    else:
        G = A.T @ A
        v = np.linspace(1.0, 2.0, n, dtype=np.float64)
    vn = float(np.linalg.norm(v))
    v = v / (vn if vn > 1e-15 else 1.0)
    lam = 0.0
    for _ in range(int(n_iters)):
        w = G @ v
        wn = float(np.linalg.norm(w))
        if wn <= 1e-30:
            return 0.0
        v = w / wn
        lam = float(np.dot(v, G @ v))
    return math.sqrt(lam) if lam > 0.0 else 0.0


def _sigmoid(x: float) -> float:
    xf = float(x)
    if xf >= 35.0:
        return 1.0
    if xf <= -35.0:
        return 0.0
    return 1.0 / (1.0 + math.exp(-xf))


def _smoothstep(u: float) -> float:
    x = float(u)
    if x <= 0.0:
        return 0.0
    if x >= 1.0:
        return 1.0
    return x * x * (3.0 - 2.0 * x)


# ---------------------------------------------------------------------------
# Frozen Physical Configurations (ZERO inert parameters!)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class HomeostatParamsS10:
    """
    Endogenous `C4` Multiphase Operating-Point Selector parameters (`HOMEOSTAT-1/2/3`).
    Calibrated strictly on dev (`M = 64`) and frozen out-of-sample across fresh tasks & `M = 256`.
    Maps ONLY endogenous `(coherence_R, familiarity_margin, bg_pressure)` -> `(T_noise, h_bar, mu)`.
    """
    # Cold_Recall operating point (low thermal noise, crisp single-winner retrieval)
    t_cold: float = 0.005
    h_bar_cold: float = 0.72
    mu_cold: float = 0.45
    # Critical_Retention operating point (crowded bank ceiling, suppresses false neighbors)
    t_crit: float = 0.012
    h_bar_crit: float = 0.885
    mu_crit: float = 0.25
    # Hot_Exploration operating point (ExplorationHeat: excited mu - g*h_bar > 0 + high T escapes decoy leaks
    # while thermally destabilizing single-winner Cold_Recall & Critical_Retention!)
    t_hot: float = 2.35
    h_bar_hot: float = 0.08
    mu_hot: float = 1.25
    # Smooth endogenous transition gates (scale-invariant across M = 64 -> 256!)
    fam_margin_thresh: float = 0.38
    fam_margin_width: float = 0.06
    crowd_rho_lo: float = 0.38
    crowd_rho_hi: float = 0.56


@dataclass(frozen=True)
class S10BodyConfig:
    """Immutable physical constants of the Stage S10 Unified Living Mind Body."""

    dim: int = 64
    d_outer: int = 16                 # I_outer commit-slot subspace dimension (multiple of 4)
    n_fast_registers: int = 64        # Q_in active associative working bank
    n_outer_registers: int = 8        # I_outer protected associative commit slots
    # Reciprocal Coupled-Oscillator Energy Network (LEARNING-1/2 & MOUTH-1/3)
    ep_in_dim: int = 16
    ep_hidden_dim: int = 24
    ep_out_dim: int = 6
    ep_alpha_h: float = 1.45          # Linear confinement on hidden oscillators
    ep_lambda4_h: float = 0.45        # Quartic Stuart-Landau confinement (cubic damping -lambda4 h^3)
    ep_alpha_y: float = 1.35          # Linear confinement on mouth oscillators
    ep_lambda4_y: float = 0.35        # Quartic Stuart-Landau confinement on mouth
    ep_dt: float = 0.08
    ep_settle_steps: int = 90
    ep_beta: float = 0.45             # Finite-T centered +/-beta nudge
    ep_beta_fd: float = 0.02          # Small beta for exact finite-difference gradcheck
    ep_weight_decay_r: float = 120.0  # FiniteNudge decay time-constant r (-theta / r)
    # Physical Mouth ReciprocalBackAction / AnswerHomeostasis / FillerLoop bounds
    mouth_kappa_clamp: float = 1.0    # Clamp stiffness kappa_clamp for g* = kappa / (b * sqrt(6))
    mouth_b_scale: float = 1.0        # Back-action coupling factor b
    mouth_g_scale: float = 0.36       # Legal g_mouth <= g* = 1/sqrt(6) ~= 0.40825
    mouth_col_cap_kappa: float = 0.85 # AnswerHomeostasis per-unit column norm cap ||J[:, k]||_2 <= kappa
    mouth_max_loop_gain: float = 0.90 # FillerLoop strictly sub-unit gain < 0.95
    # Associative C0 Stuart-Landau + Hollow (j != i) Lateral-Inhibition ODE
    dt: float = 0.05
    n_steps: int = 90
    g_drive: float = 8.0
    gamma_inh: float = 4.2
    theta_lit: float = 0.25
    sigma_noise: float = 0.008
    init_amp: float = 0.04
    amp_max: float = 4.0
    mu_recall: float = 0.60
    g_recall: float = 14.0
    recall_drive_power: float = 2.0
    # Continuous Inter-Cue RestingGap ODE (Wave 19 positive floor r_gap_rest > 0)
    gap_steps: int = 20
    lambda_gap: float = 6.0
    r_gap_rest: float = 0.025
    # Wave 21 Thm 4 Non-Tautological C_12 Halting
    adaptive_t_min: int = 2
    adaptive_t_max: int = 180
    adaptive_c_min: float = 0.65
    adaptive_k_hold: int = 4
    # C1 Associative Trace Plasticity
    birth_trace_norm: float = 0.05
    in_use_norm_thresh: float = 0.20
    # C3 Offline Sleep Replay Consolidation
    sleep_replay_h_bar: float = 0.72
    sleep_orth_steps: int = 6
    sleep_orth_eta: float = 0.14
    # C4 Endogenous Multiphase Homeostat
    homeostat: HomeostatParamsS10 = HomeostatParamsS10()


# ---------------------------------------------------------------------------
# Active Non-Abelian SO(D) MetriplecticGaugeWire (`I_outer (+) Q_in` Factored)
# ---------------------------------------------------------------------------
class MetriplecticGaugeWireS10:
    """
    Active Non-Abelian `SO(D)` Gauge Wire (`C2`) with exact `I_outer (+) Q_in` subspace factoring:
      - Acts as exact identity `I_{d_outer}` on coordinates `[0 : d_outer]` (`I_outer` commit slots).
      - Acts as active chiral quaternionic `SO(4)^{d_inner / 4}` non-Abelian rotations on
        coordinates `[d_outer : dim]` (`Q_in` working subspace), guaranteeing:
          * `||R_op - I||_F > 2.0` (strictly non-identity!)
          * `||[R_0, R_1]||_F > 1.0` (strictly non-Abelian!)
          * `||R_op^T R_op - I||_F < 1e-13`, `|det(R_op) - 1| < 1e-13` (exact `SO(D)` Noether norm!)
          * Exact `0.0` drift on `I_outer` under arbitrary `Q_in` transport sequences!
    """

    def __init__(self, dim: int = 64, d_outer: int = 16, *, seed: int = 101) -> None:
        self.dim: int = int(dim)
        self.d_outer: int = int(d_outer)
        self.d_inner: int = self.dim - self.d_outer
        _require(self.d_outer >= 4 and self.d_outer % 4 == 0, f"d_outer must be positive multiple of 4, got {d_outer}")
        _require(self.d_inner >= 8 and self.d_inner % 4 == 0, f"d_inner must be >= 8 multiple of 4, got {self.d_inner}")
        self.n_inner_blocks: int = self.d_inner // 4
        self.live_om_order: tuple[int, ...] = (0, 1)

        rng = np.random.default_rng(np.random.SeedSequence([int(seed), 441, 202]))
        su2 = su2_left_basis_so4()  # (3, 4, 4)

        # Build two genuinely non-commuting, large-angle chiral so(4)^{n_inner_blocks} generators
        self.live_om_a: dict[int, np.ndarray] = {}
        for op_id in self.live_om_order:
            blocks = np.zeros((self.n_inner_blocks, 4, 4), dtype=np.float64)
            for b in range(self.n_inner_blocks):
                if op_id == 0:
                    angles = np.array([1.35 + 0.12 * rng.standard_normal(), 0.25 * rng.standard_normal(), 0.15 * rng.standard_normal()])
                else:
                    angles = np.array([0.20 * rng.standard_normal(), 1.35 + 0.12 * rng.standard_normal(), 0.55 + 0.10 * rng.standard_normal()])
                om_b = angles[0] * su2[0] + angles[1] * su2[1] + angles[2] * su2[2]
                blocks[b] = 0.5 * (om_b - om_b.T)
            self.live_om_a[op_id] = np.ascontiguousarray(blocks, dtype=np.float64)

        # Also maintain a full hidden-space skew generator Omega_ep in so(N_h) built from the same wire
        self._r_cache: dict[int, tuple[bytes, np.ndarray]] = {}
        self.step_phase: int = 0

    def full_operator(self, op_id: int) -> np.ndarray:
        """Exact `dim x dim` block-orthogonal matrix `diag(I_{d_outer}, Q_in(op_id)) in SO(dim)`."""
        oid = int(op_id)
        _require(oid in self.live_om_a, f"Unknown wire op_id: {oid}")
        om_blocks = self.live_om_a[oid]
        fp = om_blocks.tobytes()
        cached = self._r_cache.get(oid)
        if cached is not None and cached[0] == fp:
            return cached[1]
        R = np.eye(self.dim, dtype=np.float64)
        for b in range(self.n_inner_blocks):
            sl = slice(self.d_outer + 4 * b, self.d_outer + 4 * (b + 1))
            R[sl, sl] = expm_skew_so_d(om_blocks[b])
        R = np.ascontiguousarray(R, dtype=np.float64)
        self._r_cache[oid] = (fp, R)
        return R

    def inner_operator(self, op_id: int) -> np.ndarray:
        """Exact `d_inner x d_inner` inner block `Q_in(op_id) in SO(d_inner)`."""
        return np.ascontiguousarray(self.full_operator(op_id)[self.d_outer :, self.d_outer :], dtype=np.float64)

    def hidden_skew_overlay(self, n_hidden: int, phase_idx: int = 0) -> np.ndarray:
        """
        Skew-symmetric non-reciprocal overlay `Omega in so(n_hidden)` derived from live wire blocks
        (used strictly for `OverlayOn_Mutation` testing `EPRhythmLeak.lean` when Invariant #2 is broken!).
        """
        nh = int(n_hidden)
        Om = np.zeros((nh, nh), dtype=np.float64)
        n_blk = nh // 4
        om0 = self.live_om_a[0]
        om1 = self.live_om_a[1]
        c_ang = math.cos(0.75 * float(phase_idx))
        s_ang = math.sin(0.75 * float(phase_idx))
        for b in range(n_blk):
            src = b % self.n_inner_blocks
            blk = c_ang * om0[src] + s_ang * om1[src]
            sl = slice(4 * b, 4 * (b + 1))
            Om[sl, sl] = 0.5 * (blk - blk.T)
        return np.ascontiguousarray(Om, dtype=np.float64)

    def transport_vector(self, v: np.ndarray, op_id: int) -> np.ndarray:
        """Apply exact isometric `I_outer (+) Q_in` transport `R(op_id) @ v` (`0.0` `I_outer` drift!)."""
        R = self.full_operator(op_id)
        return np.ascontiguousarray(R @ np.asarray(v, dtype=np.float64).ravel(), dtype=np.float64)

    def diagnostics(self) -> dict[str, float]:
        """Compute non-identity Frobenius distance, commutator norm, and Noether orthogonality error."""
        I_d = np.eye(self.dim, dtype=np.float64)
        R0 = self.full_operator(0)
        R1 = self.full_operator(1)
        d0 = float(np.linalg.norm(R0 - I_d, ord="fro"))
        d1 = float(np.linalg.norm(R1 - I_d, ord="fro"))
        min_nonid = d0 if d0 < d1 else d1
        comm = float(np.linalg.norm(R0 @ R1 - R1 @ R0, ord="fro"))
        orth0 = float(np.linalg.norm(R0.T @ R0 - I_d, ord="fro"))
        orth1 = float(np.linalg.norm(R1.T @ R1 - I_d, ord="fro"))
        max_orth = orth0 if orth0 > orth1 else orth1
        outer_err0 = float(np.linalg.norm(R0[: self.d_outer, : self.d_outer] - np.eye(self.d_outer), ord="fro"))
        outer_err1 = float(np.linalg.norm(R1[: self.d_outer, : self.d_outer] - np.eye(self.d_outer), ord="fro"))
        return {
            "min_nonidentity_fro": float(min_nonid),
            "commutator_fro": float(comm),
            "max_orth_err": float(max_orth),
            "max_outer_block_err": float(outer_err0 if outer_err0 > outer_err1 else outer_err1),
        }

    def snapshot_live_om(self) -> dict[int, np.ndarray]:
        return {oid: self.live_om_a[oid].copy() for oid in self.live_om_order}

    def check_live_om_drift(self, snap: dict[int, np.ndarray]) -> tuple[float, float, int]:
        """Fail-closed wire drift check returning `(max_drift, min_nonidentity_fro, n_arrays_compared)`."""
        _require(snap is not None and len(snap) == len(self.live_om_order), "Invalid wire snapshot!")
        drift = 0.0
        n_cmp = 0
        for oid in self.live_om_order:
            _require(oid in snap and oid in self.live_om_a, f"Missing wire op_id {oid} in drift check!")
            ca = self.live_om_a[oid]
            oa = snap[oid]
            _require(ca.shape == oa.shape, f"Wire shape mismatch for op {oid}: {ca.shape} vs {oa.shape}")
            n_cmp += 1
            da = np.abs(ca - oa)
            _require(bool(np.all(np.isfinite(da))), "Non-finite wire generator entries!")
            dn = float(np.max(da))
            if dn > drift:
                drift = dn
        diag = self.diagnostics()
        return float(drift), float(diag["min_nonidentity_fro"]), int(n_cmp)


# ---------------------------------------------------------------------------
# Unified Single-Spine Stage S10 Living Mind Organism (`LivingMindS10Body`)
# ---------------------------------------------------------------------------
class LivingMindS10Body:
    """
    Unified Single-Spine Coupled-Oscillator Living Mind Organism integrating:
      - `C0` Reciprocal Stuart-Landau/Lohe energy network + Hollow (`j != i`) associative bank,
      - `C1` Centered `+/-beta` Equilibrium Propagation + Hard-Off Global Invariant #2 Scheduler
        + `RegularizedProtectedInnovation` continual subspace protection,
      - `C2` Active non-Abelian `SO(D)` `MetriplecticGaugeWireS10` (`I_outer (+) Q_in`, NEVER `None`!)
        + write-gated commit-slot + symmetric local forward & regime-partitioned eligibility traces,
      - `C3` Equal-capacity offline resonant sleep replay + Coherence Capital Gram orthogonalization,
      - `C4` Endogenous Multiphase Homeostat (`Cold_Recall`, `Critical_Retention`, `Hot_Exploration`),
      - `C5` EP-Legal Physical Mouth (`J_mouth` inside reciprocal energy with `ReciprocalBackAction`,
        `AnswerHomeostasis`, and `FillerLoop` guarantees).
    """

    def __init__(self, cfg: S10BodyConfig | None = None, *, seed: int = 44101) -> None:
        self.cfg: S10BodyConfig = cfg if cfg is not None else S10BodyConfig()
        self.seed: int = int(seed)
        self.dim: int = int(self.cfg.dim)
        self.d_outer: int = int(self.cfg.d_outer)
        self.d_inner: int = self.dim - self.d_outer
        self.M_fast: int = int(self.cfg.n_fast_registers)
        self.M_outer: int = int(self.cfg.n_outer_registers)
        self.M: int = self.M_fast + self.M_outer

        rng = np.random.default_rng(np.random.SeedSequence([self.seed, 441, 1]))

        # --- Active Non-Abelian SO(D) MetriplecticGaugeWire (NEVER None!) ---
        self.wire: MetriplecticGaugeWireS10 = MetriplecticGaugeWireS10(
            dim=self.dim, d_outer=self.d_outer, seed=self.seed + 777
        )

        # --- Global Invariant #2 Scheduler State ---
        self.directed_overlay_active: bool = False
        self.wire_gain: float = 0.0
        self.homeostat_frozen: bool = False

        # --- Organ 1 & 5: Reciprocal C0 Energy Network + EP-Legal Physical Mouth ---
        self.ep_in_dim: int = int(self.cfg.ep_in_dim)
        self.ep_h_dim: int = int(self.cfg.ep_hidden_dim)
        self.ep_y_dim: int = int(self.cfg.ep_out_dim)
        self.ep_alpha_h_live: float = float(self.cfg.ep_alpha_h)
        self.ep_alpha_y_live: float = float(self.cfg.ep_alpha_y)

        raw_k = rng.standard_normal((self.ep_h_dim, self.ep_h_dim)) * (0.14 / math.sqrt(float(self.ep_h_dim)))
        K_sym = 0.5 * (raw_k + raw_k.T)
        np.fill_diagonal(K_sym, 0.0)
        self.K_fast: np.ndarray = np.ascontiguousarray(K_sym, dtype=np.float64)
        self.W_ear: np.ndarray = np.ascontiguousarray(
            rng.standard_normal((self.ep_h_dim, self.ep_in_dim)) * (0.45 / math.sqrt(float(self.ep_in_dim))),
            dtype=np.float64,
        )
        self.J_mouth: np.ndarray = np.ascontiguousarray(
            rng.standard_normal((self.ep_y_dim, self.ep_h_dim)) * (0.40 / math.sqrt(float(self.ep_h_dim))),
            dtype=np.float64,
        )
        self.b_h: np.ndarray = np.zeros(self.ep_h_dim, dtype=np.float64)
        self.b_y: np.ndarray = np.zeros(self.ep_y_dim, dtype=np.float64)
        self.enforce_answer_homeostasis_cap()

        # Orthonormal protected-innovation basis for continual C1 EP (LEARNING-3)
        self.protected_basis: list[np.ndarray] = []

        # --- Organ 2 & 4: Associative Stuart-Landau Bank (`M_fast` in Q_in + `M_outer` in I_outer) ---
        self.fast_mask: np.ndarray = np.zeros(self.M, dtype=bool)
        self.fast_mask[: self.M_fast] = True
        self.outer_mask: np.ndarray = ~self.fast_mask

        birth_dirs = row_l2_normalize(rng.standard_normal((self.M, self.dim)))
        self.T_key: np.ndarray = np.ascontiguousarray(birth_dirs * float(self.cfg.birth_trace_norm), dtype=np.float64)
        self.K: np.ndarray = np.ascontiguousarray(birth_dirs, dtype=np.float64)
        self.T_val: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.V: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.amps: np.ndarray = np.full(self.M, float(self.cfg.init_amp), dtype=np.float64)

        # --- Organ 2 (TEMPORAL): Write-Gated I_outer (+) Q_in Working State & Forward Eligibility ---
        self.working_state: np.ndarray = np.zeros(self.dim, dtype=np.float64)
        self.regime_elig_traces: dict[int, np.ndarray] = {}

        # --- Organ 3 (HOMEOSTAT): Live C4 Operating Point State ---
        hp = self.cfg.homeostat
        self.live_T_noise: float = float(hp.t_cold)
        self.live_h_bar: float = float(hp.h_bar_cold)
        self.live_mu: float = float(hp.mu_cold)

    # =========================================================================
    # Physical Law Helpers: ReciprocalBackAction, AnswerHomeostasis, FillerLoop
    # =========================================================================
    def reciprocal_backaction_g_star(self) -> float:
        """Exact `ReciprocalBackAction.lean` optimal coupling scale `g* = kappa / (b * sqrt(6))`."""
        return float(self.cfg.mouth_kappa_clamp) / (float(self.cfg.mouth_b_scale) * math.sqrt(6.0))

    def enforce_answer_homeostasis_cap(self, kappa: float | None = None) -> float:
        """
        Enforce `AnswerHomeostasis.lean` per-unit column norm cap `||J_mouth[:, k]||_2 <= kappa`
        preserving phase/direction on every hidden-to-mouth column. Returns max column norm after cap.
        """
        cap = float(self.cfg.mouth_col_cap_kappa if kappa is None else kappa)
        _require(cap > 0.0, f"AnswerHomeostasis cap must be > 0, got {cap}")
        col_norms = np.linalg.norm(self.J_mouth, axis=0)
        scales = np.where(col_norms > cap, cap / np.maximum(col_norms, 1e-15), 1.0)
        self.J_mouth = np.ascontiguousarray(self.J_mouth * scales[None, :], dtype=np.float64)
        after = np.linalg.norm(self.J_mouth, axis=0)
        return float(np.max(after)) if after.size > 0 else 0.0

    def compute_mouth_loop_gain(self, g_mouth: float | None = None) -> float:
        """
        Compute exact `FillerLoop.lean` hidden-mouth closed-loop gain:
            `g_loop = (g_mouth^2 * ||J_mouth||_2^2) / (alpha_h * alpha_y)`
        Guaranteed `< 0.95` under legal `ReciprocalBackAction` + `AnswerHomeostasis` operation!
        """
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        sn = spectral_norm_power_iter(self.J_mouth, n_iters=20)
        denom = float(self.ep_alpha_h_live) * float(self.ep_alpha_y_live)
        _require(denom > 1e-12, "Non-positive confinement denominator in compute_mouth_loop_gain")
        return float((gm * gm * sn * sn) / denom)

    def check_mouth_physical_bounds(self, g_mouth: float | None = None) -> dict[str, Any]:
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        g_star = self.reciprocal_backaction_g_star()
        col_norms = np.linalg.norm(self.J_mouth, axis=0)
        max_col = float(np.max(col_norms)) if col_norms.size > 0 else 0.0
        g_loop = self.compute_mouth_loop_gain(g_mouth=gm)
        kappa = float(self.cfg.mouth_col_cap_kappa)
        ok = bool(gm <= g_star + 1e-12 and max_col <= kappa + 1e-12 and g_loop < 0.95)
        return {
            "g_mouth": gm,
            "g_star": g_star,
            "max_col_norm": max_col,
            "kappa_cap": kappa,
            "filler_loop_gain": g_loop,
            "all_bounds_satisfied": ok,
        }

    # =========================================================================
    # Organ 1 & 5: Reciprocal C0 Energy + C1 Centered +/-beta EP + Hard-Off Gate
    # =========================================================================
    def ep_total_energy(
        self,
        h: np.ndarray,
        y: np.ndarray,
        x: np.ndarray,
        *,
        y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        g_mouth: float | None = None,
    ) -> float:
        """
        Exact reciprocal Stuart-Landau total energy `F_beta(h, y; x) = E(h, y; x) + (beta/2)||y - y_tgt||^2`.
        `J_mouth` sits strictly INSIDE `E`, enforcing physical reciprocal back-action (`Mouth.lean`).
        """
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        ah = float(self.ep_alpha_h_live)
        ay = float(self.ep_alpha_y_live)
        l4h = float(self.cfg.ep_lambda4_h)
        l4y = float(self.cfg.ep_lambda4_y)

        e_h = 0.5 * ah * float(np.dot(h, h)) + 0.25 * l4h * float(np.sum(h * h * h * h))
        e_y = 0.5 * ay * float(np.dot(y, y)) + 0.25 * l4y * float(np.sum(y * y * y * y))
        e_kk = -0.5 * float(h @ (self.K_fast @ h))
        e_ear = -float(h @ (self.W_ear @ x)) - float(np.dot(self.b_h, h))
        e_mouth = -gm * float(y @ (self.J_mouth @ h)) - float(np.dot(self.b_y, y))
        e_tot = e_h + e_y + e_kk + e_ear + e_mouth
        if y_tgt is not None and abs(float(beta)) > 0.0:
            diff = y - y_tgt
            e_tot += 0.5 * float(beta) * float(np.dot(diff, diff))
        return float(e_tot)

    def settle_reciprocal_ep(
        self,
        x: np.ndarray,
        *,
        y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        g_mouth: float | None = None,
        n_steps: int | None = None,
        dt: float | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        overlay_skew_eps: float = 0.0,
        overlay_phase_idx: int = 0,
        h_init: np.ndarray | None = None,
        y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray, float]:
        """
        Continuous-time coupled-oscillator relaxation minimizing `F_beta(h, y; x)`:
            dh/dt = -alpha_h h - lambda4_h h^3 + K_fast h + W_ear x + b_h + g_mouth J_mouth^T y [+ eps Omega h]
            dy/dt = -alpha_y y - lambda4_y y^3 + g_mouth J_mouth h + b_y - beta (y - y_tgt)
        When Global Invariant #2 is enforced, `overlay_skew_eps == 0.0` strictly.
        Returns `(h_settled, y_settled, residual_grad_norm)`.
        """
        xv = np.asarray(x, dtype=np.float64).ravel()
        _require(xv.shape[0] == self.ep_in_dim, f"Expected x dim {self.ep_in_dim}, got {xv.shape[0]}")
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        steps = int(self.cfg.ep_settle_steps if n_steps is None else n_steps)
        step_dt = float(self.cfg.ep_dt if dt is None else dt)
        ah = float(self.ep_alpha_h_live)
        ay = float(self.ep_alpha_y_live)
        l4h = float(self.cfg.ep_lambda4_h)
        l4y = float(self.cfg.ep_lambda4_y)
        bf = float(beta)
        eps_ov = float(overlay_skew_eps)

        h = np.zeros(self.ep_h_dim, dtype=np.float64) if h_init is None else np.asarray(h_init, dtype=np.float64).copy()
        y = np.zeros(self.ep_y_dim, dtype=np.float64) if y_init is None else np.asarray(y_init, dtype=np.float64).copy()
        ear_drive = self.W_ear @ xv + self.b_h
        Om_ov = self.wire.hidden_skew_overlay(self.ep_h_dim, phase_idx=overlay_phase_idx) if abs(eps_ov) > 0.0 else None

        use_noise = float(thermal_sigma) > 0.0 and rng_use is not None
        noise_scale = float(thermal_sigma) * math.sqrt(step_dt) if use_noise else 0.0

        for _ in range(steps):
            dh = -ah * h - l4h * (h * h * h) + (self.K_fast @ h) + ear_drive + gm * (self.J_mouth.T @ y)
            if Om_ov is not None:
                dh = dh + eps_ov * (Om_ov @ h)
            dy = -ay * y - l4y * (y * y * y) + gm * (self.J_mouth @ h) + self.b_y
            if y_tgt is not None and abs(bf) > 0.0:
                dy = dy - bf * (y - y_tgt)

            if use_noise:
                h = h + step_dt * dh + noise_scale * rng_use.standard_normal(self.ep_h_dim)
                y = y + step_dt * dy + noise_scale * rng_use.standard_normal(self.ep_y_dim)
            else:
                h = h + step_dt * dh
                y = y + step_dt * dy
            # Guard finite dynamics only under deliberately unstable Unbounded_NoCap_Mouth mutant
            h = np.clip(h, -8.0, 8.0)
            y = np.clip(y, -8.0, 8.0)

        # Final equilibrium residual norm
        dh_f = -ah * h - l4h * (h * h * h) + (self.K_fast @ h) + ear_drive + gm * (self.J_mouth.T @ y)
        if Om_ov is not None:
            dh_f = dh_f + eps_ov * (Om_ov @ h)
        dy_f = -ay * y - l4y * (y * y * y) + gm * (self.J_mouth @ h) + self.b_y
        if y_tgt is not None and abs(bf) > 0.0:
            dy_f = dy_f - bf * (y - y_tgt)
        res_norm = math.sqrt(float(np.dot(dh_f, dh_f) + np.dot(dy_f, dy_f)))
        return h, y, float(res_norm)

    def compute_c1_ep_gradients(
        self,
        x: np.ndarray,
        y_tgt: np.ndarray,
        *,
        beta: float | None = None,
        mode: str = "centered",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        allow_overlay_leak_eps: float = 0.0,
        overlay_phase_advance: int = 1,
        allow_homeostat_drift_rate: float = 0.0,
    ) -> dict[str, Any]:
        """
        Clock `C1` Equilibrium Propagation gradient estimator with Hard-Off Global Invariant #2 Scheduler:
          - Default legal mode (`allow_overlay_leak_eps == 0.0`, `allow_homeostat_drift_rate == 0.0`):
            sets `directed_overlay_active = False`, `wire_gain = 0.0`, `homeostat_frozen = True`
            across ALL free / `+beta` / `-beta` settles, canceling `O(beta)` bias (`NudgeNoise.lean`)!
          - `mode = "centered"`: `(dE(+beta) - dE(-beta)) / (2 * beta)` (O(beta^2) exact!).
          - `mode = "uncentered"`: `(dE(+beta) - dE(0)) / beta` (retains O(beta) curvature bias!).
          - `allow_overlay_leak_eps > 0.0`: explicitly violates Global Invariant #2 (`OverlayOn_Mutation`)
            by leaving `MetriplecticGaugeWireS10`'s non-reciprocal skew field active during `C1`.
          - `allow_homeostat_drift_rate > 0.0`: explicitly violates `epMeasurementState_safe`
            (`HomeostatDrift_Mutation`) by allowing `ep_alpha_h_live` to drift between `+beta` and `-beta`.
        """
        bf = float(self.cfg.ep_beta if beta is None else beta)
        _require(bf > 0.0, f"EP beta must be > 0, got {bf}")
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        eps_ov = float(allow_overlay_leak_eps)
        drift_rate = float(allow_homeostat_drift_rate)

        # Enforce Hard-Off Global Invariant #2 Scheduler
        self.directed_overlay_active = bool(abs(eps_ov) > 0.0)
        self.wire_gain = eps_ov
        self.homeostat_frozen = bool(abs(drift_rate) == 0.0)
        saved_alpha_h = float(self.ep_alpha_h_live)

        try:
            ph0 = int(self.wire.step_phase)
            h_free, y_free, res_0 = self.settle_reciprocal_ep(
                x,
                y_tgt=None,
                beta=0.0,
                g_mouth=gm,
                n_steps=n_steps,
                thermal_sigma=thermal_sigma,
                rng_use=rng_use,
                overlay_skew_eps=eps_ov,
                overlay_phase_idx=ph0,
            )

            ph_pos = ph0 + (int(overlay_phase_advance) if abs(eps_ov) > 0.0 else 0)
            h_pos, y_pos, res_p = self.settle_reciprocal_ep(
                x,
                y_tgt=y_tgt,
                beta=bf,
                g_mouth=gm,
                n_steps=n_steps,
                thermal_sigma=thermal_sigma,
                rng_use=rng_use,
                overlay_skew_eps=eps_ov,
                overlay_phase_idx=ph_pos,
                h_init=h_free,
                y_init=y_free,
            )

            if mode == "centered":
                # If Homeostat is illegally un-frozen during C1, adapt alpha_h from +beta activity energy
                if not self.homeostat_frozen:
                    act_energy = float(np.mean(h_pos * h_pos))
                    self.ep_alpha_h_live = saved_alpha_h + drift_rate * (act_energy + 0.25)

                ph_neg = ph_pos + (int(overlay_phase_advance) if abs(eps_ov) > 0.0 else 0)
                h_neg, y_neg, res_m = self.settle_reciprocal_ep(
                    x,
                    y_tgt=y_tgt,
                    beta=-bf,
                    g_mouth=gm,
                    n_steps=n_steps,
                    thermal_sigma=thermal_sigma,
                    rng_use=rng_use,
                    overlay_skew_eps=eps_ov,
                    overlay_phase_idx=ph_neg,
                    h_init=h_free,
                    y_init=y_free,
                )
                inv_denom = 1.0 / (2.0 * bf)
                h_ref, y_ref = h_neg, y_neg
                if abs(eps_ov) > 0.0:
                    self.wire.step_phase = ph_neg + 1
            elif mode == "uncentered":
                inv_denom = 1.0 / bf
                h_ref, y_ref = h_free, y_free
                res_m = res_0
            else:
                raise ValueError(f"Unknown EP mode: {mode}")

            # Exact local partial derivatives of E(h, y; x) with respect to reciprocal parameters:
            #   dE/dK_fast = -(1/2) (h h^T)_hollow  (Frobenius gradient on symmetric hollow K_fast)
            #   dE/dW_ear  = - h x^T
            #   dE/dJ_mouth = - g_mouth * y h^T
            #   dE/db_h    = - h
            #   dE/db_y    = - y
            xv = np.asarray(x, dtype=np.float64).ravel()
            d_hh = np.outer(h_pos, h_pos) - np.outer(h_ref, h_ref)
            d_hh = 0.5 * (d_hh + d_hh.T)
            np.fill_diagonal(d_hh, 0.0)
            g_K = -0.5 * inv_denom * d_hh
            g_W = -inv_denom * np.outer(h_pos - h_ref, xv)
            g_J = -(gm * inv_denom) * (np.outer(y_pos, h_pos) - np.outer(y_ref, h_ref))
            g_bh = -inv_denom * (h_pos - h_ref)
            g_by = -inv_denom * (y_pos - y_ref)

            loss_free = 0.5 * float(np.sum((y_free - y_tgt) ** 2))
            return {
                "g_K": np.ascontiguousarray(g_K, dtype=np.float64),
                "g_W": np.ascontiguousarray(g_W, dtype=np.float64),
                "g_J": np.ascontiguousarray(g_J, dtype=np.float64),
                "g_bh": np.ascontiguousarray(g_bh, dtype=np.float64),
                "g_by": np.ascontiguousarray(g_by, dtype=np.float64),
                "h_free": h_free,
                "y_free": y_free,
                "loss_free": float(loss_free),
                "max_settle_res": float(max(res_0, res_p, res_m)),
                "invariant2_hard_off": bool((not self.directed_overlay_active) and self.homeostat_frozen),
            }
        finally:
            self.ep_alpha_h_live = saved_alpha_h
            self.directed_overlay_active = False
            self.wire_gain = 0.0
            self.homeostat_frozen = False

    def settle_reciprocal_ep_batch(
        self,
        X: np.ndarray,
        *,
        Y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        g_mouth: float | None = None,
        n_steps: int | None = None,
        dt: float | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        overlay_skew_eps: float = 0.0,
        overlay_phase_idx: int = 0,
        H_init: np.ndarray | None = None,
        Y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Vectorized mini-batch continuous-time reciprocal Stuart-Landau settling (ZERO argmax/sort/svd!)."""
        Xm = np.asarray(X, dtype=np.float64)
        B = int(Xm.shape[0])
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        steps = int(self.cfg.ep_settle_steps if n_steps is None else n_steps)
        step_dt = float(self.cfg.ep_dt if dt is None else dt)
        ah = float(self.ep_alpha_h_live)
        ay = float(self.ep_alpha_y_live)
        l4h = float(self.cfg.ep_lambda4_h)
        l4y = float(self.cfg.ep_lambda4_y)
        bf = float(beta)
        eps_ov = float(overlay_skew_eps)

        H = np.zeros((B, self.ep_h_dim), dtype=np.float64) if H_init is None else np.asarray(H_init, dtype=np.float64).copy()
        Y = np.zeros((B, self.ep_y_dim), dtype=np.float64) if Y_init is None else np.asarray(Y_init, dtype=np.float64).copy()
        ear_drive = Xm @ self.W_ear.T + self.b_h[None, :]
        Om_T = self.wire.hidden_skew_overlay(self.ep_h_dim, phase_idx=overlay_phase_idx).T if abs(eps_ov) > 0.0 else None
        K_T = self.K_fast
        J_m = self.J_mouth
        J_T = J_m.T
        by_row = self.b_y[None, :]

        use_noise = float(thermal_sigma) > 0.0 and rng_use is not None
        noise_scale = float(thermal_sigma) * math.sqrt(step_dt) if use_noise else 0.0

        for _ in range(steps):
            dH = -ah * H - l4h * (H * H * H) + (H @ K_T) + ear_drive + gm * (Y @ J_m)
            if Om_T is not None:
                dH = dH + eps_ov * (H @ Om_T)
            dY = -ay * Y - l4y * (Y * Y * Y) + gm * (H @ J_T) + by_row
            if Y_tgt is not None and abs(bf) > 0.0:
                dY = dY - bf * (Y - Y_tgt)
            if use_noise:
                H = H + step_dt * dH + noise_scale * rng_use.standard_normal((B, self.ep_h_dim))
                Y = Y + step_dt * dY + noise_scale * rng_use.standard_normal((B, self.ep_y_dim))
            else:
                H = H + step_dt * dH
                Y = Y + step_dt * dY
            H = np.clip(H, -8.0, 8.0)
            Y = np.clip(Y, -8.0, 8.0)
        return H, Y

    def compute_c1_ep_gradients_batch(
        self,
        X: np.ndarray,
        Y_tgt: np.ndarray,
        *,
        beta: float | None = None,
        mode: str = "centered",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        allow_overlay_leak_eps: float = 0.0,
        overlay_phase_advance: int = 1,
        allow_homeostat_drift_rate: float = 0.0,
    ) -> dict[str, Any]:
        """Vectorized mini-batch `C1` EP gradient estimator with Hard-Off Global Invariant #2 Scheduler."""
        Xm = np.asarray(X, dtype=np.float64)
        Ym = np.asarray(Y_tgt, dtype=np.float64)
        B = int(Xm.shape[0])
        bf = float(self.cfg.ep_beta if beta is None else beta)
        _require(bf > 0.0, f"EP beta must be > 0, got {bf}")
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        eps_ov = float(allow_overlay_leak_eps)
        drift_rate = float(allow_homeostat_drift_rate)

        self.directed_overlay_active = bool(abs(eps_ov) > 0.0)
        self.wire_gain = eps_ov
        self.homeostat_frozen = bool(abs(drift_rate) == 0.0)
        saved_alpha_h = float(self.ep_alpha_h_live)

        try:
            ph0 = int(self.wire.step_phase)
            H_free, Y_free = self.settle_reciprocal_ep_batch(
                Xm, Y_tgt=None, beta=0.0, g_mouth=gm, n_steps=n_steps,
                thermal_sigma=thermal_sigma, rng_use=rng_use,
                overlay_skew_eps=eps_ov, overlay_phase_idx=ph0,
            )
            ph_pos = ph0 + (int(overlay_phase_advance) if abs(eps_ov) > 0.0 else 0)
            H_pos, Y_pos = self.settle_reciprocal_ep_batch(
                Xm, Y_tgt=Ym, beta=bf, g_mouth=gm, n_steps=n_steps,
                thermal_sigma=thermal_sigma, rng_use=rng_use,
                overlay_skew_eps=eps_ov, overlay_phase_idx=ph_pos,
                H_init=H_free, Y_init=Y_free,
            )
            if mode == "centered":
                if not self.homeostat_frozen:
                    act_energy = float(np.mean(H_pos * H_pos))
                    self.ep_alpha_h_live = saved_alpha_h + drift_rate * (act_energy + 0.25)
                ph_neg = ph_pos + (int(overlay_phase_advance) if abs(eps_ov) > 0.0 else 0)
                H_neg, Y_neg = self.settle_reciprocal_ep_batch(
                    Xm, Y_tgt=Ym, beta=-bf, g_mouth=gm, n_steps=n_steps,
                    thermal_sigma=thermal_sigma, rng_use=rng_use,
                    overlay_skew_eps=eps_ov, overlay_phase_idx=ph_neg,
                    H_init=H_free, Y_init=Y_free,
                )
                inv_denom = 1.0 / (2.0 * bf * float(B))
                H_ref, Y_ref = H_neg, Y_neg
                if abs(eps_ov) > 0.0:
                    self.wire.step_phase = ph_neg + 1
            elif mode == "uncentered":
                inv_denom = 1.0 / (bf * float(B))
                H_ref, Y_ref = H_free, Y_free
            else:
                raise ValueError(f"Unknown EP mode: {mode}")

            d_hh = (H_pos.T @ H_pos) - (H_ref.T @ H_ref)
            d_hh = 0.5 * (d_hh + d_hh.T)
            np.fill_diagonal(d_hh, 0.0)
            g_K = -0.5 * inv_denom * d_hh
            g_W = -inv_denom * ((H_pos - H_ref).T @ Xm)
            g_J = -(gm * inv_denom) * ((Y_pos.T @ H_pos) - (Y_ref.T @ H_ref))
            g_bh = -inv_denom * np.sum(H_pos - H_ref, axis=0)
            g_by = -inv_denom * np.sum(Y_pos - Y_ref, axis=0)
            return {
                "g_K": np.ascontiguousarray(g_K, dtype=np.float64),
                "g_W": np.ascontiguousarray(g_W, dtype=np.float64),
                "g_J": np.ascontiguousarray(g_J, dtype=np.float64),
                "g_bh": np.ascontiguousarray(g_bh, dtype=np.float64),
                "g_by": np.ascontiguousarray(g_by, dtype=np.float64),
            }
        finally:
            self.ep_alpha_h_live = saved_alpha_h
            self.directed_overlay_active = False
            self.wire_gain = 0.0
            self.homeostat_frozen = False

    def register_protected_input_direction(self, x_dir: np.ndarray, *, tol: float = 1e-6) -> bool:
        """
        Pure-NumPy incremental Gram-Schmidt (`RegularizedProtectedInnovation.lean`, ZERO `svd`/`argmax`!):
        adds the orthogonal innovation component of `x_dir` into `self.protected_basis`.
        """
        v = np.asarray(x_dir, dtype=np.float64).ravel().copy()
        for q in self.protected_basis:
            v = v - float(np.dot(v, q)) * q
        vn = float(np.linalg.norm(v))
        if vn > float(tol):
            self.protected_basis.append(np.ascontiguousarray(v / vn, dtype=np.float64))
            return True
        return False

    def project_onto_protected_complement(self, vec: np.ndarray) -> np.ndarray:
        """Exact orthogonal complement projection `p_perp = vec - sum_i <vec, q_i> q_i`."""
        v = np.asarray(vec, dtype=np.float64).ravel().copy()
        for q in self.protected_basis:
            v = v - float(np.dot(v, q)) * q
        return np.ascontiguousarray(v, dtype=np.float64)

    def apply_c1_ep_step(
        self,
        grads: dict[str, Any],
        *,
        eta: float = 0.06,
        sign: float = 1.0,
        update_K: bool = True,
        update_W: bool = True,
        update_J: bool = True,
        update_biases: bool = True,
        protect_subspace: bool = False,
        innov_lambda: float = 0.25,
        enforce_mouth_caps: bool = True,
        weight_decay: bool = True,
        max_k_spec: float = 0.65,
    ) -> dict[str, float]:
        """
        Apply a `C1` EP parameter update preserving:
          - Exact symmetry & hollowness of `K_fast` (`K_fast == K_fast^T`, `diag == 0`),
          - `FiniteNudge` weight decay `-theta / r`,
          - Optional `RegularizedProtectedInnovation` projection on `W_ear` (`Delta W_prot = Delta W P_perp`),
          - `AnswerHomeostasis` per-unit column norm cap `kappa` on `J_mouth`.
        """
        step = float(eta) * float(sign)
        inv_r = (1.0 / float(self.cfg.ep_weight_decay_r)) if weight_decay else 0.0

        if update_K:
            gK = grads["g_K"]
            # Symmetric step matches Frobenius inner product on K_fast
            self.K_fast = self.K_fast - step * gK - float(eta) * inv_r * self.K_fast
            self.K_fast = 0.5 * (self.K_fast + self.K_fast.T)
            np.fill_diagonal(self.K_fast, 0.0)
            # Keep strongly monotone well strictly coercive (spectral norm < max_k_spec < alpha_h)
            ksn = spectral_norm_power_iter(self.K_fast, n_iters=15)
            if ksn > float(max_k_spec):
                self.K_fast = self.K_fast * (float(max_k_spec) / ksn)

        if update_W:
            gW = np.asarray(grads["g_W"], dtype=np.float64)
            if protect_subspace and len(self.protected_basis) > 0:
                # Project columns (input axis) onto orthogonal complement of protected stage basis!
                # Every prior protected cue c_i satisfies (gW_prot @ c_i) == 0.0 identically!
                Q_prot = np.stack(self.protected_basis, axis=1)  # (ep_in_dim, r)
                gW_eff = gW - (gW @ Q_prot) @ Q_prot.T
                # RegularizedProtectedInnovation boost: compensate reduced innovation norm
                n_raw = float(np.linalg.norm(gW, ord="fro"))
                n_eff = float(np.linalg.norm(gW_eff, ord="fro"))
                if n_eff > 1e-12 and n_raw > 1e-12:
                    frac = n_eff / n_raw
                    gain = 1.0 / (frac * frac + float(innov_lambda))
                    if gain > 1.8:
                        gain = 1.8
                    gW_eff = gW_eff * gain
                if weight_decay:
                    # Apply the exact same FiniteNudge decay (1/r) strictly inside the innovation subspace P_perp
                    # (exact 0.0 decay/drift on prior protected basis Q_prot!)
                    W_perp = self.W_ear - (self.W_ear @ Q_prot) @ Q_prot.T
                    self.W_ear = self.W_ear - step * gW_eff - (float(eta) * inv_r) * W_perp
                else:
                    self.W_ear = self.W_ear - step * gW_eff
            else:
                self.W_ear = self.W_ear - step * gW - float(eta) * inv_r * self.W_ear

        if update_J:
            gJ = np.asarray(grads["g_J"], dtype=np.float64)
            self.J_mouth = self.J_mouth - step * gJ - float(eta) * inv_r * self.J_mouth
            if enforce_mouth_caps:
                self.enforce_answer_homeostasis_cap()

        if update_biases:
            self.b_h = self.b_h - step * grads["g_bh"] - float(eta) * inv_r * self.b_h
            self.b_y = self.b_y - step * grads["g_by"] - float(eta) * inv_r * self.b_y

        return {
            "k_sym_err": float(np.max(np.abs(self.K_fast - self.K_fast.T))),
            "k_diag_max": float(np.max(np.abs(np.diag(self.K_fast)))),
            "mouth_max_col_norm": float(np.max(np.linalg.norm(self.J_mouth, axis=0))),
        }

    # =========================================================================
    # Organ 2 & 4: Hollow-Inhibition C0 Associative Bank + C4 Homeostat + C_12
    # =========================================================================
    def in_use_mask(self) -> np.ndarray:
        return np.linalg.norm(self.T_key, axis=1) >= float(self.cfg.in_use_norm_thresh)

    def n_in_use(self) -> int:
        return int(np.sum(self.in_use_mask()))

    def n_in_use_fast(self) -> int:
        return int(np.sum(self.in_use_mask() & self.fast_mask))

    def n_in_use_outer(self) -> int:
        return int(np.sum(self.in_use_mask() & self.outer_mask))

    def write_associative_slot(
        self,
        slot_idx: int,
        key_vec: np.ndarray,
        val_vec: np.ndarray,
        *,
        trace_strength: float = 1.0,
    ) -> None:
        """Write normalized key/value trace directly into register `slot_idx`."""
        idx = int(slot_idx)
        _require(0 <= idx < self.M, f"slot_idx out of range: {idx} vs M={self.M}")
        ku = unit_vec(key_vec)
        vu = unit_vec(val_vec)
        st = float(trace_strength)
        self.T_key[idx] = ku * st
        self.K[idx] = ku
        self.T_val[idx] = vu * st
        self.V[idx] = vu

    def snapshot_outer_and_wire(self) -> dict[str, Any]:
        """Fail-closed snapshot of BOTH `I_outer` registers AND active non-identity `MetriplecticGaugeWire`."""
        _require(self.wire is not None, "MetriplecticGaugeWireS10 must NEVER be None!")
        sl_o = slice(self.M_fast, self.M)
        return {
            "outer_K": self.K[sl_o].copy(),
            "outer_T_key": self.T_key[sl_o].copy(),
            "outer_V": self.V[sl_o].copy(),
            "outer_T_val": self.T_val[sl_o].copy(),
            "outer_working": self.working_state[: self.d_outer].copy(),
            "wire_om": self.wire.snapshot_live_om(),
        }

    def check_outer_and_wire_drift(self, snap: dict[str, Any]) -> dict[str, Any]:
        """Fail-closed non-vacuous drift check for `I_outer` + active non-identity `SO(D)` wire."""
        _require(self.wire is not None, "MetriplecticGaugeWireS10 must NEVER be None!")
        sl_o = slice(self.M_fast, self.M)
        pairs = (
            (self.K[sl_o], snap["outer_K"]),
            (self.T_key[sl_o], snap["outer_T_key"]),
            (self.V[sl_o], snap["outer_V"]),
            (self.T_val[sl_o], snap["outer_T_val"]),
            (self.working_state[: self.d_outer], snap["outer_working"]),
        )
        outer_drift = 0.0
        for ca, oa in pairs:
            if oa.size > 0:
                dn = float(np.max(np.abs(ca - oa)))
                if dn > outer_drift:
                    outer_drift = dn
        wire_drift, min_nonid, n_wire_cmp = self.wire.check_live_om_drift(snap["wire_om"])
        return {
            "outer_drift": float(outer_drift),
            "wire_drift": float(wire_drift),
            "min_wire_nonidentity_fro": float(min_nonid),
            "wire_arrays_compared": int(n_wire_cmp),
        }

    def reset_fast_registers_keep_outer_and_wire(self, *, reset_seed: int = 0) -> None:
        """Clear ONLY `Q_in` fast working registers (`0..M_fast`), leaving `I_outer` & `wire` untouched."""
        rng = np.random.default_rng(np.random.SeedSequence([self.seed, int(reset_seed), 909]))
        sl = slice(0, self.M_fast)
        birth_dirs = row_l2_normalize(rng.standard_normal((self.M_fast, self.dim)))
        self.T_key[sl] = birth_dirs * float(self.cfg.birth_trace_norm)
        self.K[sl] = birth_dirs
        self.T_val[sl] = 0.0
        self.V[sl] = 0.0
        self.amps[sl] = float(self.cfg.init_amp)

    def run_resting_gap(self, *, rng_use: np.random.Generator | None = None) -> None:
        """Wave 19 inter-cue decoupled `RestingGap` ODE with strictly positive resting ring `r_gap_rest > 0`."""
        cfg = self.cfg
        a = self.amps.copy()
        r_rest = float(cfg.r_gap_rest)
        lam = float(cfg.lambda_gap)
        dt = float(cfg.dt)
        for _ in range(int(cfg.gap_steps)):
            da = -lam * (a - r_rest)
            a = a + dt * da
            if rng_use is not None:
                a = a + 0.002 * math.sqrt(dt) * rng_use.standard_normal(self.M)
            a = np.clip(a, 1e-4, float(cfg.amp_max))
        self.amps = a

    def sense_endogenous_observables(self, x_query: np.ndarray) -> dict[str, float]:
        """
        Compute strictly local endogenous oscillator observables (ZERO oracle task/regime tags,
        ZERO `argmax`, scale-invariant across `M = 64 -> 256`!):
          - `familiarity_margin`: `max_active(h) - mean_active(h)` (high on familiar recall, low on novel exploration)
          - `coherence_R`: normalized positive-match concentration ratio `max_pos / (sqrt(mean_pos_sq) + max_pos)`
          - `bg_pressure`: dimensionless bank occupancy `rho_occ = n_in_use_fast / M_fast`
          - `top_match`: scalar `max_active(h)`
        """
        qu = unit_vec(x_query)
        in_use = self.in_use_mask()
        n_act = int(np.sum(in_use))
        rho_occ = float(self.n_in_use_fast()) / float(max(1, self.M_fast))
        if n_act == 0:
            return {
                "coherence_R": 0.0,
                "familiarity_margin": 0.0,
                "bg_pressure": float(rho_occ),
                "top_match": 0.0,
            }
        h = self.K @ qu
        h_act = h[in_use]
        top_h = float(np.max(h_act))
        mean_h = float(np.mean(h_act))
        fam_margin = top_h - mean_h
        pos_h = np.maximum(0.0, h_act)
        rms_pos = math.sqrt(float(np.mean(pos_h * pos_h)))
        coherence_r = top_h / (top_h + rms_pos + 1e-9) if top_h > 0.0 else 0.0
        return {
            "coherence_R": float(coherence_r),
            "familiarity_margin": float(fam_margin),
            "bg_pressure": float(rho_occ),
            "top_match": float(top_h),
        }

    def select_multiphase_operating_point(
        self,
        obs: dict[str, float],
        *,
        params: HomeostatParamsS10 | None = None,
    ) -> dict[str, float]:
        """
        Endogenous `C4` Multiphase Homeostat (`HOMEOSTAT-1/2/3`):
        Smoothly maps local endogenous observables `(coherence_R, familiarity_margin, bg_pressure)`
        -> `(T_noise, h_bar, mu)` using `ExplorationHeat` confidence-graded temperature + Wave 20
        crowded ceiling (ZERO oracle regime tags, ZERO `argmax`, frozen when `homeostat_frozen=True`!).
        """
        hp = self.cfg.homeostat if params is None else params
        if self.homeostat_frozen:
            return {
                "T_noise": float(self.live_T_noise),
                "h_bar": float(self.live_h_bar),
                "mu": float(self.live_mu),
                "w_cold": 0.0,
                "w_crit": 0.0,
                "w_hot": 0.0,
            }
        fam_m = float(obs["familiarity_margin"])
        rho_occ = float(obs["bg_pressure"])

        # Confidence gate: 1 when familiar, 0 when unfamiliar/ambiguous -> ExplorationHeat!
        c_conf = _sigmoid((fam_m - float(hp.fam_margin_thresh)) / float(hp.fam_margin_width))
        # Crowding gate: 0 when uncrowded, 1 when crowded -> Wave 20 protective ceiling!
        u_crowd = (rho_occ - float(hp.crowd_rho_lo)) / max(1e-6, float(hp.crowd_rho_hi) - float(hp.crowd_rho_lo))
        s_crowd = _smoothstep(u_crowd)

        w_hot = 1.0 - c_conf
        w_crit = c_conf * s_crowd
        w_cold = c_conf * (1.0 - s_crowd)

        t_eff = w_cold * float(hp.t_cold) + w_crit * float(hp.t_crit) + w_hot * float(hp.t_hot)
        h_eff = w_cold * float(hp.h_bar_cold) + w_crit * float(hp.h_bar_crit) + w_hot * float(hp.h_bar_hot)
        mu_eff = w_cold * float(hp.mu_cold) + w_crit * float(hp.mu_crit) + w_hot * float(hp.mu_hot)

        self.live_T_noise = float(t_eff)
        self.live_h_bar = float(h_eff)
        self.live_mu = float(mu_eff)
        return {
            "T_noise": float(t_eff),
            "h_bar": float(h_eff),
            "mu": float(mu_eff),
            "w_cold": float(w_cold),
            "w_crit": float(w_crit),
            "w_hot": float(w_hot),
        }

    def query_associative_recall(
        self,
        x_query: np.ndarray,
        *,
        familiarity_gate: bool = False,
        h_bar_override: float | None = None,
        mu_override: float | None = None,
        sigma_noise_override: float | None = None,
        g_recall_override: float | None = None,
        dt_override: float | None = None,
        hollow_inhibition: bool = True,
        adaptive_halt: bool = False,
        c_min: float | None = None,
        n_steps: int | None = None,
        extra_bias: np.ndarray | None = None,
        active_mask_override: np.ndarray | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Clock `C0` Continuous-Time Stuart-Landau Associative Recall ODE with **HOLLOW (`j != i`)
        Lateral Inhibition** (DIRECT CURE of `d440 B1` self-inhibition when `n_active == 1`!).

        Set `hollow_inhibition=False` ONLY to reproduce the exact `d440 B1` mutant in Gate #13.
        LITERAL ZERO `argmax` / `sort` / `svd`!
        """
        cfg = self.cfg
        qu = unit_vec(x_query)
        in_use = self.in_use_mask() if active_mask_override is None else np.asarray(active_mask_override, dtype=bool)
        n_act = int(np.sum(in_use))
        if n_act == 0:
            return {
                "y_out": np.zeros(self.dim, dtype=np.float64),
                "amps": np.zeros(self.M, dtype=np.float64),
                "lit_mask": np.zeros(self.M, dtype=bool),
                "n_lit": 0,
                "t_stop": 0,
                "a1_final": 0.0,
                "a2_final": 0.0,
                "c12_final": 0.0,
                "halted_early": False,
            }

        h_raw = self.K @ qu
        if extra_bias is not None:
            h_raw = h_raw + np.asarray(extra_bias, dtype=np.float64).ravel()

        if familiarity_gate:
            h_bar = float(self.live_h_bar if h_bar_override is None else h_bar_override)
            mu_base = float(cfg.theta_lit if mu_override is None else mu_override)
            mu_act_vec = np.full(self.M, mu_base - float(cfg.g_drive) * h_bar, dtype=np.float64)
            h_drive = h_raw
            g_eff = float(cfg.g_drive)
        else:
            h_drive = np.power(np.maximum(0.0, h_raw), float(cfg.recall_drive_power))
            mu_rec = float(cfg.mu_recall if mu_override is None else mu_override)
            g_rec = float(cfg.g_recall if g_recall_override is None else g_recall_override)
            if hollow_inhibition:
                # EXACT HOLLOW (j != i) LATERAL MEAN: excludes oscillator i itself!
                # When n_act == 1, lateral background = 0.0 so lone active register recruits cleanly!
                sum_act = float(np.sum(h_drive[in_use]))
                if n_act >= 2:
                    mean_other = (sum_act - h_drive) / float(n_act - 1)
                else:
                    mean_other = np.zeros(self.M, dtype=np.float64)
                mu_act_vec = mu_rec - g_rec * mean_other
            else:
                # Explicit d440 B1 self-inclusive mutant (ONLY for negative-control gate verification!)
                mean_all = float(np.mean(h_drive[in_use]))
                mu_act_vec = np.full(self.M, mu_rec - g_rec * mean_all, dtype=np.float64)
            g_eff = g_rec

        mu_vec = np.where(in_use, mu_act_vec, -12.0)
        lin_drive = mu_vec + g_eff * h_drive

        sig = float(cfg.sigma_noise if sigma_noise_override is None else sigma_noise_override)
        dt = float(cfg.dt if dt_override is None else dt_override)
        max_steps = int(
            (cfg.adaptive_t_max if adaptive_halt else cfg.n_steps) if n_steps is None else n_steps
        )
        c_thresh = float(cfg.adaptive_c_min if c_min is None else c_min)
        k_hold = int(cfg.adaptive_k_hold)
        t_min = int(cfg.adaptive_t_min)
        th_lit = float(cfg.theta_lit)       # Canonical power threshold p = a^2 >= theta_lit (r_lit = sqrt(theta_lit))
        r_lit = math.sqrt(th_lit)
        gam = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)

        # Start from canonical Wave 19 positive resting-ring floor r_gap_rest > 0
        a = np.where(in_use, float(cfg.r_gap_rest), 0.0)
        noise_scale = sig * math.sqrt(dt)
        hold_cnt = 0
        t_stop = max_steps
        halted_early = False

        for step_idx in range(1, max_steps + 1):
            p = a * a
            lit_cur = (p >= th_lit) & in_use
            lit_p = np.where(lit_cur, p, 0.0)
            lit_sum = float(np.sum(lit_p))
            # Strictly hollow (j != i) lit-only lateral inhibition
            inh_other = lit_sum - lit_p
            arg = np.clip(dt * (lin_drive - p - gam * inh_other), -20.0, 2.0)
            a = a * np.exp(arg)
            if sig > 0.0 and rng_use is not None:
                xi = rng_use.standard_normal(self.M)
                a = a + np.where(in_use, noise_scale * xi, 0.0)
            a = np.where(in_use, np.clip(np.abs(a), 1e-5, amp_max), 0.0)

            if adaptive_halt and step_idx >= t_min:
                a1_c, _, c12_c = compute_runner_up_contrast(a)
                n_lit_c = int(np.sum(((a * a) >= th_lit) & in_use))
                if n_lit_c == 1 and a1_c >= r_lit and c12_c >= c_thresh:
                    hold_cnt += 1
                    if hold_cnt >= k_hold:
                        t_stop = step_idx
                        halted_early = True
                        break
                else:
                    hold_cnt = 0

        self.amps = a.copy()
        p_fin = a * a
        lit_fin = (p_fin >= th_lit) & in_use
        n_lit_fin = int(np.sum(lit_fin))
        a1_fin, a2_fin, c12_fin = compute_runner_up_contrast(a)

        w_lit = np.where(lit_fin, p_fin, 0.0)
        w_sum = float(np.sum(w_lit))
        if w_sum > 1e-12:
            y_out = unit_vec((w_lit / w_sum) @ self.V)
        else:
            y_out = np.zeros(self.dim, dtype=np.float64)

        return {
            "y_out": y_out,
            "amps": a,
            "lit_mask": lit_fin,
            "n_lit": n_lit_fin,
            "t_stop": int(t_stop),
            "a1_final": float(a1_fin),
            "a2_final": float(a2_fin),
            "c12_final": float(c12_fin),
            "halted_early": bool(halted_early),
        }

    # =========================================================================
    # Organ 2 (TEMPORAL): Write-Gated I_outer (+) Q_in Commit Slot & Forward Traces
    # =========================================================================
    def reset_temporal_episode(self) -> None:
        self.working_state = np.zeros(self.dim, dtype=np.float64)
        self.regime_elig_traces = {}

    def commit_working_context(self, ctx_vec_outer: np.ndarray, *, write_gate: bool = True) -> None:
        """Write context into `I_outer` (`working_state[:d_outer]`) ONLY when `write_gate=True`."""
        if not write_gate:
            return
        cu = unit_vec(ctx_vec_outer)
        _require(cu.shape[0] == self.d_outer, f"Expected outer context dim {self.d_outer}, got {cu.shape[0]}")
        self.working_state[: self.d_outer] = cu

    def step_distractor_transport_c2(self, distractor_inner: np.ndarray, *, wire_op_id: int = 0, mix: float = 0.45) -> None:
        """
        Apply an active non-Abelian `C2` `MetriplecticGaugeWireS10` rotation + distractor injection
        strictly in `Q_in`, guaranteeing **EXACT `0.0` drift** on `I_outer` (`working_state[:d_outer]`)!
        """
        du = unit_vec(distractor_inner)
        _require(du.shape[0] == self.d_inner, f"Expected inner distractor dim {self.d_inner}, got {du.shape[0]}")
        # Transport full vector via block-orthogonal diag(I_outer, Q_in)
        self.working_state = self.wire.transport_vector(self.working_state, int(wire_op_id))
        # Inject distractor strictly into Q_in slice [d_outer:]
        q_cur = self.working_state[self.d_outer :]
        self.working_state[self.d_outer :] = unit_vec((1.0 - float(mix)) * q_cur + float(mix) * du)

    def ablate_i_outer_mid_delay(self) -> None:
        """Causal intervention gate (`WorkingContextDelayedCredit.mid_delay_causal_ablation_collapse`): ctx := 0."""
        self.working_state[: self.d_outer] = 0.0

    def accumulate_regime_forward_trace(
        self,
        regime_id: int,
        sym_grad: np.ndarray,
        *,
        gamma: float = 0.96,
    ) -> None:
        """
        Symmetric local forward eligibility trace (`CausalSequenceChaining.lean`):
            `e^(r)_{t+1} = gamma * e^(r)_t + g_sym_t`
        Maintains separate forward traces per causal regime `r` (ZERO reverse BPTT traversal!).
        """
        rid = int(regime_id)
        g = np.asarray(sym_grad, dtype=np.float64)
        # Decay all existing regime traces forward in time
        for k in list(self.regime_elig_traces.keys()):
            self.regime_elig_traces[k] = float(gamma) * self.regime_elig_traces[k]
        if rid not in self.regime_elig_traces:
            self.regime_elig_traces[rid] = g.copy()
        else:
            self.regime_elig_traces[rid] = self.regime_elig_traces[rid] + g

    # =========================================================================
    # Organ 4 (ARCHIVE-2/3): Equal-Capacity Offline C3 Sleep Replay Consolidation
    # =========================================================================
    def sleep_replay_consolidate_hot_to_archive(
        self,
        pb_archive: ProductBundleFoldCoreArchive,
        *,
        replay_h_bar: float | None = None,
        orth_steps: int | None = None,
        orth_eta: float | None = None,
        reset_seed: int = 0,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        True Offline `C3` Resonant Sleep Replay Consolidation (`LTH-5`, curing `d440 B3`!):
          1. Snapshots BOTH `I_outer` AND active non-identity `MetriplecticGaugeWireS10` (fail-closed!).
          2. Iterates strictly over active Hot registers (`0..M_fast`). For each unclustered trace,
             replays its key through `self.query_associative_recall(..., familiarity_gate=True)`
             at lowered offline resonance threshold `replay_h_bar` (ZERO oracle concept IDs, ZERO `argmax`!)
             so noisy exposures of the same concept mutually resonate and fuse into ONE denoised
             `(k_proto, v_proto)` prototype (`sigma_eff ~= sigma_obs / sqrt(3)`!).
          3. Runs Coherence Capital Gram orthogonalization `K <- RowNorm(K - eta * (K K^T - I) K)`
             across ALL consolidated cold prototypes (ZERO `svd`, ZERO `argmax`!).
          4. Folds clean consolidated prototypes into `ProductBundleFoldCoreArchive`, clears Hot
             working registers (`0..M_fast`), and verifies EXACT `0.0` `I_outer` & active wire drift!
        """
        snap = self.snapshot_outer_and_wire()
        h_rep = float(self.cfg.sleep_replay_h_bar if replay_h_bar is None else replay_h_bar)
        o_steps = int(self.cfg.sleep_orth_steps if orth_steps is None else orth_steps)
        o_eta = float(self.cfg.sleep_orth_eta if orth_eta is None else orth_eta)

        active_fast_mask = self.in_use_mask() & self.fast_mask
        active_indices = np.nonzero(active_fast_mask)[0].tolist()
        n_hot_before = len(active_indices)
        assigned = np.zeros(self.M, dtype=bool)

        proto_keys: list[np.ndarray] = []
        proto_vals: list[np.ndarray] = []
        cluster_sizes: list[int] = []

        for r_idx in active_indices:
            if assigned[r_idx]:
                continue
            # Replay hot episodic trace (K[r_idx], V[r_idx]) against remaining unassigned hot traces
            # via joint key-value C0 Stuart-Landau resonance (ZERO oracle labels, ZERO argmax!)
            cand_mask = active_fast_mask & (~assigned)
            h_k = self.K @ self.K[r_idx]
            h_v = self.V @ self.V[r_idx]
            h_vec = 0.5 * (h_k + h_v)
            co_mask = cand_mask & (h_vec >= h_rep)
            # Run C0 Stuart-Landau cooperative settling on the candidate pool to obtain smooth resonance weights
            a_rep = np.where(cand_mask, float(self.cfg.r_gap_rest), 0.0)
            lin_rep = np.where(cand_mask, float(self.cfg.theta_lit) + float(self.cfg.g_drive) * (h_vec - h_rep), -12.0)
            dt = float(self.cfg.dt)
            for _ in range(45):
                p_rep = a_rep * a_rep
                arg_rep = np.clip(dt * (lin_rep - p_rep), -20.0, 2.0)
                a_rep = np.where(cand_mask, np.clip(a_rep * np.exp(arg_rep), 1e-5, float(self.cfg.amp_max)), 0.0)
            lit_rep = ((a_rep * a_rep) >= float(self.cfg.theta_lit)) & cand_mask
            if not bool(lit_rep[r_idx]):
                lit_rep[r_idx] = True
            weights = np.where(lit_rep, a_rep * a_rep, 0.0)
            w_sum = float(np.sum(weights))
            if w_sum <= 1e-12:
                k_den = self.K[r_idx].copy()
                v_den = self.V[r_idx].copy()
                c_sz = 1
            else:
                k_den = unit_vec((weights / w_sum) @ self.K)
                v_den = unit_vec((weights / w_sum) @ self.V)
                c_sz = int(np.sum(lit_rep))
            # Second-pass C0 prototype refinement: re-check unassigned exposures against denoised (k_den, v_den)
            h_ref = 0.5 * ((self.K @ k_den) + (self.V @ v_den))
            lit_ref = lit_rep | (cand_mask & (h_ref >= h_rep))
            if int(np.sum(lit_ref)) > c_sz:
                w2 = np.where(lit_ref, np.maximum(0.0, h_ref), 0.0)
                w2_sum = float(np.sum(w2))
                if w2_sum > 1e-12:
                    k_den = unit_vec((w2 / w2_sum) @ self.K)
                    v_den = unit_vec((w2 / w2_sum) @ self.V)
                    c_sz = int(np.sum(lit_ref))
                lit_rep = lit_ref
            assigned = assigned | lit_rep | co_mask
            proto_keys.append(k_den)
            proto_vals.append(v_den)
            cluster_sizes.append(c_sz)

        # Fold newly consolidated prototypes into ProductBundleFoldCoreArchive
        n_folded = 0
        for idx_p, (kp, vp) in enumerate(zip(proto_keys, proto_vals)):
            pb_archive.fold_product_page(
                kp[None, :],
                vp[None, :],
                symbolic_fiber={
                    "kind": "sleep_consolidated_prototype",
                    "cluster_size": int(cluster_sizes[idx_p]),
                },
                content_frame_pos=pb_archive.n_retained_pages,
            )
            n_folded += 1

        # Cross-night C3 Coherence Capital Gram consolidation across ALL retained cold prototypes
        # (gradient descent on (1/4)||K K^T - I||_F^2, ZERO svd, ZERO argmax!)
        n_ret = pb_archive.n_retained_pages
        if n_ret >= 2 and o_steps > 0 and o_eta > 0.0:
            all_pids = list(range(n_ret))
            uf_all = pb_archive.unfold_product_pages(all_pids)
            K_all = np.stack([u["keys_geom"][0] for u in uf_all], axis=0)
            I_all = np.eye(K_all.shape[0], dtype=np.float64)
            # Gentle anchored Coherence Capital repulsion: preserves alignment to denoised key while separating rivals!
            K_orig = K_all.copy()
            for _ in range(o_steps):
                G_off = (K_all @ K_all.T) - I_all
                K_all = row_l2_normalize(K_all - o_eta * (G_off @ K_all) + 0.35 * o_eta * (K_orig - K_all))
            pb_archive.update_consolidated_keys(all_pids, K_all)

        self.reset_fast_registers_keep_outer_and_wire(reset_seed=reset_seed)
        drift_rec = self.check_outer_and_wire_drift(snap)
        return {
            "n_hot_before": int(n_hot_before),
            "n_prototypes_consolidated": int(n_folded),
            "mean_cluster_size": float(np.mean(cluster_sizes)) if cluster_sizes else 0.0,
            "total_cold_pages": int(pb_archive.n_retained_pages),
            **drift_rec,
        }

    # =========================================================================
    # Zero-Pickle Bit-Exact Binary Serialization (`to_bytes` / `from_bytes`)
    # =========================================================================
    def to_bytes(self) -> bytes:
        """Deterministic zero-`pickle` binary serialization with IEEE-754 `<f8` + trailing `SHA-256`."""
        arrays: list[tuple[str, np.ndarray]] = [
            ("K_fast", self.K_fast),
            ("W_ear", self.W_ear),
            ("J_mouth", self.J_mouth),
            ("b_h", self.b_h),
            ("b_y", self.b_y),
            ("K", self.K),
            ("T_key", self.T_key),
            ("V", self.V),
            ("T_val", self.T_val),
            ("amps", self.amps),
            ("working_state", self.working_state),
            ("wire_om_0", self.wire.live_om_a[0]),
            ("wire_om_1", self.wire.live_om_a[1]),
        ]
        meta = {
            "seed": int(self.seed),
            "cfg": asdict(self.cfg),
            "ep_alpha_h_live": float(self.ep_alpha_h_live),
            "ep_alpha_y_live": float(self.ep_alpha_y_live),
            "live_T_noise": float(self.live_T_noise),
            "live_h_bar": float(self.live_h_bar),
            "live_mu": float(self.live_mu),
            "wire_step_phase": int(self.wire.step_phase),
            "n_protected_basis": len(self.protected_basis),
            "arrays": [{"name": nm, "shape": list(arr.shape)} for nm, arr in arrays],
        }
        hdr_bytes = json.dumps(meta, sort_keys=True, separators=(",", ":")).encode("utf-8")
        blobs = [np.ascontiguousarray(arr, dtype="<f8").tobytes() for _, arr in arrays]
        for q in self.protected_basis:
            blobs.append(np.ascontiguousarray(q, dtype="<f8").tobytes())
        payload = b"".join([
            struct.pack("<8sII", _S10_MAGIC, _S10_VERSION, len(hdr_bytes)),
            hdr_bytes,
            *blobs,
        ])
        return payload + hashlib.sha256(payload).digest()

    @classmethod
    def from_bytes(cls, raw_bytes: bytes) -> "LivingMindS10Body":
        """Fail-closed zero-`pickle` deserializer verifying magic, version, and trailing `SHA-256`."""
        raw = bytes(raw_bytes)
        _require(len(raw) >= 16 + 32, f"Truncated LMS10BDY payload: {len(raw)} bytes")
        payload = raw[:-32]
        _require(hashlib.sha256(payload).digest() == raw[-32:], "LMS10BDY SHA-256 tamper/corruption detected!")
        magic, ver, hdr_len = struct.unpack("<8sII", payload[:16])
        _require(magic == _S10_MAGIC and ver == _S10_VERSION, f"Invalid LMS10BDY header: {magic!r}, v={ver}")
        hdr_end = 16 + int(hdr_len)
        meta = json.loads(payload[16:hdr_end].decode("utf-8"))
        cfg_d = dict(meta["cfg"])
        cfg_d["homeostat"] = HomeostatParamsS10(**cfg_d["homeostat"])
        cfg = S10BodyConfig(**cfg_d)
        body = cls(cfg=cfg, seed=int(meta["seed"]))
        pos = hdr_end

        def _take(shape: Sequence[int]) -> np.ndarray:
            nonlocal pos
            n_el = 1
            for s in shape:
                n_el *= int(s)
            n_b = n_el * 8
            _require(pos + n_b <= len(payload), f"Truncated array for shape {shape}")
            arr = np.frombuffer(payload[pos : pos + n_b], dtype="<f8").reshape(tuple(int(s) for s in shape)).astype(np.float64, copy=True)
            pos += n_b
            return arr

        loaded: dict[str, np.ndarray] = {}
        for item in meta["arrays"]:
            loaded[str(item["name"])] = _take(item["shape"])

        body.K_fast = loaded["K_fast"]
        body.W_ear = loaded["W_ear"]
        body.J_mouth = loaded["J_mouth"]
        body.b_h = loaded["b_h"]
        body.b_y = loaded["b_y"]
        body.K = loaded["K"]
        body.T_key = loaded["T_key"]
        body.V = loaded["V"]
        body.T_val = loaded["T_val"]
        body.amps = loaded["amps"]
        body.working_state = loaded["working_state"]
        body.wire.live_om_a[0] = loaded["wire_om_0"]
        body.wire.live_om_a[1] = loaded["wire_om_1"]
        body.wire._r_cache.clear()
        body.wire.step_phase = int(meta["wire_step_phase"])
        body.ep_alpha_h_live = float(meta["ep_alpha_h_live"])
        body.ep_alpha_y_live = float(meta["ep_alpha_y_live"])
        body.live_T_noise = float(meta["live_T_noise"])
        body.live_h_bar = float(meta["live_h_bar"])
        body.live_mu = float(meta["live_mu"])

        n_pb = int(meta["n_protected_basis"])
        body.protected_basis = [_take((body.ep_in_dim,)) for _ in range(n_pb)]
        _require(pos == len(payload), f"Unexpected trailing bytes in LMS10BDY: {pos} != {len(payload)}")
        return body


def verify_all_stage_s10_body_invariants(seed: int = 44101) -> dict[str, Any]:
    """
    Self-contained non-tautological unit-invariant check on `LivingMindS10Body`:
      1. Active non-identity non-Abelian `SO(64)` wire (`||R - I||_F > 2.0`, `||[R_0, R_1]||_F > 1.0`).
      2. Exact `0.0` `I_outer` drift across `Q_in` distractor transports.
      3. Hollow `j != i` inhibition recruits cleanly at `n_active == 1` (`familiarity_gate=False`)
         while self-inclusive `d440 B1` mutant fails (`n_lit == 0`).
      4. Mouth `ReciprocalBackAction`, `AnswerHomeostasis`, and `FillerLoop` bounds satisfied.
      5. Zero-pickle bit-exact `to_bytes` / `from_bytes` round-trip AND 1-bit tamper rejection.
    """
    body = LivingMindS10Body(S10BodyConfig(), seed=int(seed))
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 441, 999]))

    # 1. Wire non-identity + non-Abelian + Noether orthogonality
    w_diag = body.wire.diagnostics()
    wire_ok = bool(
        w_diag["min_nonidentity_fro"] > 2.0
        and w_diag["commutator_fro"] > 1.0
        and w_diag["max_orth_err"] < 1e-12
        and w_diag["max_outer_block_err"] < 1e-14
    )

    # 2. Exact 0.0 I_outer drift across 16 active Q_in distractor transports
    ctx0 = unit_vec(rng.standard_normal(body.d_outer))
    body.commit_working_context(ctx0, write_gate=True)
    snap = body.snapshot_outer_and_wire()
    for t in range(16):
        body.step_distractor_transport_c2(rng.standard_normal(body.d_inner), wire_op_id=t % 2)
    drift_rec = body.check_outer_and_wire_drift(snap)
    outer_ok = bool(
        drift_rec["outer_drift"] == 0.0
        and drift_rec["wire_drift"] == 0.0
        and drift_rec["min_wire_nonidentity_fro"] > 2.0
        and drift_rec["wire_arrays_compared"] == 2
    )

    # 3. Hollow inhibition n_active == 1 cure vs d440 B1 self-inclusive mutant
    k0 = unit_vec(rng.standard_normal(body.dim))
    v0 = unit_vec(rng.standard_normal(body.dim))
    body.write_associative_slot(0, k0, v0)
    res_hollow = body.query_associative_recall(k0, familiarity_gate=False, hollow_inhibition=True, rng_use=rng)
    res_mutant = body.query_associative_recall(k0, familiarity_gate=False, hollow_inhibition=False, rng_use=rng)
    hollow_ok = bool(
        res_hollow["n_lit"] == 1
        and float(np.dot(res_hollow["y_out"], v0)) > 0.99
        and res_mutant["n_lit"] == 0
    )

    # 4. Physical mouth bounds
    m_bounds = body.check_mouth_physical_bounds()
    mouth_ok = bool(m_bounds["all_bounds_satisfied"])

    # 5. Bit-exact serialization + 1-bit tamper rejection
    raw_b = body.to_bytes()
    body2 = LivingMindS10Body.from_bytes(raw_b)
    raw_b2 = body2.to_bytes()
    roundtrip_ok = bool(raw_b == raw_b2)
    tampered = bytearray(raw_b)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS10Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True

    passed = bool(wire_ok and outer_ok and hollow_ok and mouth_ok and roundtrip_ok and tamper_rejected)
    return {
        "passed": passed,
        "wire_ok": wire_ok,
        "wire_diagnostics": w_diag,
        "outer_and_wire_drift_ok": outer_ok,
        "drift_receipt": drift_rec,
        "hollow_n1_cure_ok": hollow_ok,
        "hollow_n1_lit": int(res_hollow["n_lit"]),
        "d440_b1_mutant_lit": int(res_mutant["n_lit"]),
        "mouth_bounds_ok": mouth_ok,
        "mouth_bounds": m_bounds,
        "serialization_roundtrip_bit_exact": roundtrip_ok,
        "serialization_1bit_tamper_rejected": tamper_rejected,
    }


__all__ = [
    "HomeostatParamsS10",
    "LivingMindS10Body",
    "MetriplecticGaugeWireS10",
    "S10BodyConfig",
    "compute_runner_up_contrast",
    "spectral_norm_power_iter",
    "verify_all_stage_s10_body_invariants",
]

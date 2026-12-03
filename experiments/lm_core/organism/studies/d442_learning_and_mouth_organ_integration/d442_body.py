"""
Stage S10-A Unified Single-Spine Living Mind Organism (`d442_body.py`):
`LivingMindS10ABody`, `MetriplecticGaugeWireS10A`, `S10ABodyConfig`.

Integrates ONLY two tightly coupled `LM-ARCH-V3` organs onto one unified coupled-oscillator spine:
  1. `LEARNING` (#3, `C1` — `LEARNING-1..3`): Reciprocal `C0` Stuart-Landau/Lohe energy network
     (`K_fast = K_fast^T`, hollow `diag = 0`), exact Centered `+/-beta` Equilibrium Propagation
     with Hard-Off Global Invariant #2 Scheduler (`directed_overlay_active = False`, `wire_gain = 0.0`,
     `homeostat_frozen = True`), stationary nonreciprocal skew overlay testing (`EPRhythmLeak.lean`),
     pure orthogonal complement projection (`RegularizedProtectedInnovation.lean`, zero gain-boost),
     and subcritical (`mu_recall = -0.25 < 0`) hollow (`j != i`) associative `C0` recall.
  2. `MOUTH` (#8, `C0/C1/C5` — `MOUTH-1,3`): EP-Legal Physical Mouth (`J_mouth` inside reciprocal
     energy with physical back-action `+g_mouth J_mouth^T y` into hidden oscillators, supporting
     both MSE and `FiniteNudge` alignment nudges), enforcing `AnswerHomeostasis` per-unit column
     norm cap `||J[:, k]||_2 <= kappa` and `FillerLoop` sub-unit closed-loop gain `g_loop < 0.95`,
     plus Wave 21 `C_12` non-tautological adaptive settling halting.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO ML/autograd libraries, ZERO `pickle`, ZERO bare `assert`s.
  - Strictly continuous-time oscillator ODEs and scalar reductions with ZERO discrete
    index-ranking, ordering, or factorized decomposition operators anywhere in this module.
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

from d442_vault import (  # noqa: E402
    _require,
    expm_skew_so_d,
    row_l2_normalize,
    su2_left_basis_so4,
    unit_vec,
)

_S10A_MAGIC: bytes = b"LMS10ABD"
_S10A_VERSION: int = 1


# ---------------------------------------------------------------------------
# Pure Scalar Order-Parameter & Norm Utilities (Continuous-Physics Only)
# ---------------------------------------------------------------------------
def compute_runner_up_contrast(amps: np.ndarray) -> tuple[float, float, float]:
    """
    Exact all-oscillator peak amplitude `a_(1)`, runner-up `a_(2)`, and runner-up contrast
    `C_12 = (a_(1) - a_(2)) / a_(1) in [0, 1]` (`Wave 21 Thm 4`), using pure scalar reductions.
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
    """Deterministic pure-NumPy spectral norm `||M||_2` via symmetric power iteration on `M^T M`."""
    A = np.asarray(M, dtype=np.float64)
    if A.size == 0:
        return 0.0
    frob = float(np.linalg.norm(A, ord="fro"))
    if frob <= 1e-15:
        return 0.0
    m, n = A.shape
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


# ---------------------------------------------------------------------------
# Frozen Physical Configuration (ZERO Inert Parameters)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class S10ABodyConfig:
    """Immutable physical constants of the Stage S10-A LEARNING + MOUTH Living Mind Body."""

    dim: int = 64
    d_outer: int = 16                 # I_outer commit-slot subspace dimension (multiple of 4)
    n_fast_registers: int = 24        # Q_in active associative working bank
    n_outer_registers: int = 8        # I_outer protected associative slots
    # Reciprocal Coupled-Oscillator Energy Network (LEARNING-1..3 & MOUTH-1,3)
    ep_in_dim: int = 16
    ep_hidden_dim: int = 24
    ep_out_dim: int = 6
    ep_alpha_h: float = 1.35          # Linear confinement on hidden oscillators
    ep_lambda4_h: float = 0.35        # Quartic Stuart-Landau confinement on hidden oscillators
    ep_alpha_y: float = 1.25          # Linear confinement on mouth oscillators
    ep_lambda4_y: float = 0.30        # Quartic Stuart-Landau confinement on mouth oscillators
    ep_dt: float = 0.06
    ep_settle_steps: int = 75
    ep_beta: float = 0.45
    ep_weight_decay_r: float = 120.0  # FiniteNudge decay time-constant r (-theta / r)
    # Physical Mouth AnswerHomeostasis & FillerLoop bounds
    mouth_g_scale: float = 1.00       # Primary reciprocal mouth coupling g_mouth
    mouth_col_cap_kappa: float = 0.36 # AnswerHomeostasis per-unit column norm cap ||J[:, k]||_2 <= kappa
    mouth_max_loop_gain: float = 0.85 # FillerLoop strictly sub-unit gain < 0.95
    # Subcritical Hollow (j != i) Associative C0 Stuart-Landau ODE (Wave 22 Thm 1(d))
    dt: float = 0.05
    n_steps: int = 200                # Integrates past adaptive_t_max = 180 (zero truncation artifact!)
    gamma_inh: float = 4.2
    theta_lit: float = 0.25
    sigma_noise: float = 0.008
    init_amp: float = 0.04
    amp_max: float = 4.0
    mu_recall: float = -0.25          # Strictly subcritical (< 0) bare linear drive!
    g_recall: float = 14.0
    recall_drive_power: float = 2.0
    r_gap_rest: float = 0.025         # Wave 19 positive resting-ring floor
    # Wave 21 Thm 4 Non-Tautological C_12 Halting
    adaptive_t_min: int = 2
    adaptive_t_max: int = 180
    adaptive_c_min: float = 0.80
    adaptive_k_hold: int = 4
    # Associative trace bookkeeping
    birth_trace_norm: float = 0.05
    in_use_norm_thresh: float = 0.20


# ---------------------------------------------------------------------------
# Active Non-Abelian SO(D) MetriplecticGaugeWire (`I_outer (+) Q_in` Factored)
# ---------------------------------------------------------------------------
class MetriplecticGaugeWireS10A:
    """
    Active Non-Abelian `SO(D)` Gauge Wire (`C2`) with exact `I_outer (+) Q_in` block factoring:
      - Exact identity `I_{d_outer}` on `[0 : d_outer]`.
      - Chiral quaternionic `SO(4)^{d_inner / 4}` rotations on `[d_outer : dim]`.
      - Supplies a genuine **stationary** skew-symmetric nonreciprocal field `Omega in so(N_h)`
        when Global Invariant #2 is deliberately broken in `LM-1` (`StaticOverlay_On`, zero phase-jump!).
    """

    def __init__(self, dim: int = 64, d_outer: int = 16, *, seed: int = 101) -> None:
        self.dim: int = int(dim)
        self.d_outer: int = int(d_outer)
        self.d_inner: int = self.dim - self.d_outer
        _require(self.d_outer >= 4 and self.d_outer % 4 == 0, f"d_outer must be positive multiple of 4, got {d_outer}")
        _require(self.d_inner >= 8 and self.d_inner % 4 == 0, f"d_inner must be >= 8 multiple of 4, got {self.d_inner}")
        self.n_inner_blocks: int = self.d_inner // 4
        self.live_om_order: tuple[int, ...] = (0, 1)

        rng = np.random.default_rng(np.random.SeedSequence([int(seed), 442, 202]))
        su2 = su2_left_basis_so4()

        self.live_om_a: dict[int, np.ndarray] = {}
        for op_id in self.live_om_order:
            blocks = np.zeros((self.n_inner_blocks, 4, 4), dtype=np.float64)
            for b in range(self.n_inner_blocks):
                if op_id == 0:
                    angles = np.array([
                        1.45 + 0.10 * rng.standard_normal(),
                        0.35 * rng.standard_normal(),
                        0.25 * rng.standard_normal(),
                    ])
                else:
                    angles = np.array([
                        0.25 * rng.standard_normal(),
                        1.45 + 0.10 * rng.standard_normal(),
                        0.55 + 0.10 * rng.standard_normal(),
                    ])
                om_b = angles[0] * su2[0] + angles[1] * su2[1] + angles[2] * su2[2]
                blocks[b] = 0.5 * (om_b - om_b.T)
            self.live_om_a[op_id] = np.ascontiguousarray(blocks, dtype=np.float64)

        self._r_cache: dict[int, tuple[bytes, np.ndarray]] = {}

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

    def hidden_skew_overlay(self, n_hidden: int) -> np.ndarray:
        """
        Genuine **stationary** skew-symmetric nonreciprocal overlay `Omega in so(n_hidden)`
        derived directly from live `su(2)_L` wire blocks (`phase_advance = 0` strictly!).
        """
        nh = int(n_hidden)
        Om = np.zeros((nh, nh), dtype=np.float64)
        n_blk = nh // 4
        om0 = self.live_om_a[0]
        for b in range(n_blk):
            src = b % self.n_inner_blocks
            blk = om0[src]
            sl = slice(4 * b, 4 * (b + 1))
            Om[sl, sl] = 0.5 * (blk - blk.T)
        return np.ascontiguousarray(Om, dtype=np.float64)

    def diagnostics(self) -> dict[str, float]:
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


# ---------------------------------------------------------------------------
# Unified Stage S10-A LEARNING + MOUTH Living Mind Body (`LivingMindS10ABody`)
# ---------------------------------------------------------------------------
class LivingMindS10ABody:
    """
    Unified Single-Spine Coupled-Oscillator Living Mind Body integrating `LEARNING` (#3)
    and `MOUTH` (#8):
      - `C0` Reciprocal Stuart-Landau energy network + Subcritical Hollow (`j != i`) associative bank
        with Wave 21 `C_12` runner-up contrast adaptive halting.
      - `C1` Exact Centered `+/-beta` Equilibrium Propagation with Hard-Off Global Invariant #2
        Scheduler + Pure Orthogonal-Complement Continual Protection (`RegularizedProtectedInnovation`).
      - `C5` EP-Legal Physical Mouth (`J_mouth` inside reciprocal energy with physical back-action
        `+g_mouth J_mouth^T y`, `AnswerHomeostasis` per-unit column cap `kappa`, and `FillerLoop`
        sub-unit closed-loop gain `< 0.95`).
    """

    def __init__(self, cfg: S10ABodyConfig | None = None, *, seed: int = 44201) -> None:
        self.cfg: S10ABodyConfig = cfg if cfg is not None else S10ABodyConfig()
        self.seed: int = int(seed)
        self.dim: int = int(self.cfg.dim)
        self.d_outer: int = int(self.cfg.d_outer)
        self.d_inner: int = self.dim - self.d_outer
        self.M_fast: int = int(self.cfg.n_fast_registers)
        self.M_outer: int = int(self.cfg.n_outer_registers)
        self.M: int = self.M_fast + self.M_outer

        rng = np.random.default_rng(np.random.SeedSequence([self.seed, 442, 1]))

        # Active Non-Abelian SO(D) Gauge Wire
        self.wire: MetriplecticGaugeWireS10A = MetriplecticGaugeWireS10A(
            dim=self.dim, d_outer=self.d_outer, seed=self.seed + 777
        )

        # Global Invariant #2 Scheduler State
        self.directed_overlay_active: bool = False
        self.wire_gain: float = 0.0
        self.homeostat_frozen: bool = False

        # Reciprocal C0 Energy Network + EP-Legal Physical Mouth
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
            rng.standard_normal((self.ep_y_dim, self.ep_h_dim)) * (0.25 / math.sqrt(float(self.ep_h_dim))),
            dtype=np.float64,
        )
        self.b_h: np.ndarray = np.zeros(self.ep_h_dim, dtype=np.float64)
        self.b_y: np.ndarray = np.zeros(self.ep_y_dim, dtype=np.float64)
        self.enforce_mouth_caps(g_mouth=float(self.cfg.mouth_g_scale))

        # Orthonormal protected-innovation basis for continual C1 EP (LEARNING-3)
        self.protected_basis: list[np.ndarray] = []

        # Subcritical Hollow (j != i) Associative Stuart-Landau Bank
        birth_dirs = row_l2_normalize(rng.standard_normal((self.M, self.dim)))
        self.T_key: np.ndarray = np.ascontiguousarray(birth_dirs * float(self.cfg.birth_trace_norm), dtype=np.float64)
        self.K: np.ndarray = np.ascontiguousarray(birth_dirs, dtype=np.float64)
        self.T_val: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.V: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.amps: np.ndarray = np.full(self.M, float(self.cfg.init_amp), dtype=np.float64)

    # =========================================================================
    # Physical Mouth Laws: AnswerHomeostasis & FillerLoop
    # =========================================================================
    def enforce_answer_homeostasis_cap(self, kappa: float | None = None) -> float:
        """
        Enforce `AnswerHomeostasis.lean` per-unit column norm cap `||J_mouth[:, k]||_2 <= kappa`,
        preserving column direction/phase on every hidden-to-mouth column.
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
        """
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        sn = spectral_norm_power_iter(self.J_mouth, n_iters=20)
        denom = float(self.ep_alpha_h_live) * float(self.ep_alpha_y_live)
        _require(denom > 1e-12, "Non-positive confinement denominator in compute_mouth_loop_gain")
        return float((gm * gm * sn * sn) / denom)

    def enforce_mouth_caps(
        self,
        *,
        g_mouth: float | None = None,
        kappa: float | None = None,
        loop_cap: float | None = None,
    ) -> dict[str, float]:
        """
        Enforce BOTH `AnswerHomeostasis` (`||J[:, k]||_2 <= kappa`) AND `FillerLoop`
        sub-unit closed-loop gain (`g_loop <= loop_cap < 0.95`).
        """
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        max_col = self.enforce_answer_homeostasis_cap(kappa=kappa)
        l_cap = float(self.cfg.mouth_max_loop_gain if loop_cap is None else loop_cap)
        _require(0.0 < l_cap < 0.95, f"FillerLoop cap must lie in (0, 0.95), got {l_cap}")
        sn = spectral_norm_power_iter(self.J_mouth, n_iters=20)
        if gm > 1e-12 and sn > 1e-12:
            max_sn = math.sqrt(l_cap * float(self.ep_alpha_h_live) * float(self.ep_alpha_y_live)) / gm
            if sn > max_sn:
                self.J_mouth = np.ascontiguousarray(self.J_mouth * (max_sn / sn), dtype=np.float64)
                after = np.linalg.norm(self.J_mouth, axis=0)
                max_col = float(np.max(after)) if after.size > 0 else 0.0
        g_loop = self.compute_mouth_loop_gain(g_mouth=gm)
        return {"max_col_norm": float(max_col), "filler_loop_gain": float(g_loop)}

    def check_mouth_physical_bounds(
        self,
        g_mouth: float | None = None,
        *,
        kappa: float | None = None,
    ) -> dict[str, Any]:
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        cap = float(self.cfg.mouth_col_cap_kappa if kappa is None else kappa)
        col_norms = np.linalg.norm(self.J_mouth, axis=0)
        max_col = float(np.max(col_norms)) if col_norms.size > 0 else 0.0
        g_loop = self.compute_mouth_loop_gain(g_mouth=gm)
        ok = bool(max_col <= cap + 1e-9 and g_loop < 0.95)
        return {
            "g_mouth": gm,
            "max_col_norm": max_col,
            "kappa_cap": cap,
            "filler_loop_gain": g_loop,
            "all_bounds_satisfied": ok,
        }

    # =========================================================================
    # Reciprocal C0 Energy + C1 Centered +/-beta EP + Hard-Off Invariant #2
    # =========================================================================
    def ep_total_energy(
        self,
        h: np.ndarray,
        y: np.ndarray,
        x: np.ndarray,
        *,
        y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        loss_type: str = "mse",
        g_mouth: float | None = None,
    ) -> float:
        """
        Exact reciprocal Stuart-Landau total energy `F_beta(h, y; x) = E(h, y; x) + beta * L(y, y_tgt)`.
        `J_mouth` sits strictly INSIDE `E`, enforcing physical reciprocal back-action (`Mouth.lean`).
          - `loss_type == "mse"`: `L(y, y_tgt) = (1/2) ||y - y_tgt||^2`
          - `loss_type == "reward"`: `L(y, y_tgt) = - (y . y_tgt)` (`FiniteNudge.lean` linear reward!)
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
            if loss_type == "mse":
                diff = y - y_tgt
                e_tot += 0.5 * float(beta) * float(np.dot(diff, diff))
            elif loss_type == "reward":
                e_tot -= float(beta) * float(np.dot(y, y_tgt))
            else:
                raise ValueError(f"Unknown loss_type: {loss_type}")
        return float(e_tot)

    def settle_reciprocal_ep(
        self,
        x: np.ndarray,
        *,
        y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        loss_type: str = "mse",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        dt: float | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        overlay_skew_eps: float = 0.0,
        h_init: np.ndarray | None = None,
        y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray, float]:
        """
        Continuous-time coupled-oscillator relaxation minimizing `F_beta(h, y; x)`:
            dh/dt = -alpha_h h - lambda4_h h^3 + K_fast h + W_ear x + b_h + g_mouth J_mouth^T y [+ eps Omega h]
            dy/dt = -alpha_y y - lambda4_y y^3 + g_mouth J_mouth h + b_y - beta * dL/dy
        When `overlay_skew_eps != 0.0`, `Omega` is strictly STATIONARY (zero phase-jump!).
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
        Om_ov = self.wire.hidden_skew_overlay(self.ep_h_dim) if abs(eps_ov) > 0.0 else None

        use_noise = float(thermal_sigma) > 0.0 and rng_use is not None
        noise_scale = float(thermal_sigma) * math.sqrt(step_dt) if use_noise else 0.0
        is_reward = loss_type == "reward"
        if loss_type not in ("mse", "reward"):
            raise ValueError(f"Unknown loss_type: {loss_type}")

        for _ in range(steps):
            dh = -ah * h - l4h * (h * h * h) + (self.K_fast @ h) + ear_drive + gm * (self.J_mouth.T @ y)
            if Om_ov is not None:
                dh = dh + eps_ov * (Om_ov @ h)
            dy = -ay * y - l4y * (y * y * y) + gm * (self.J_mouth @ h) + self.b_y
            if y_tgt is not None and abs(bf) > 0.0:
                dy = (dy + bf * y_tgt) if is_reward else (dy - bf * (y - y_tgt))
            if use_noise:
                h = h + step_dt * dh + noise_scale * rng_use.standard_normal(self.ep_h_dim)
                y = y + step_dt * dy + noise_scale * rng_use.standard_normal(self.ep_y_dim)
            else:
                h = h + step_dt * dh
                y = y + step_dt * dy
            h = np.clip(h, -8.0, 8.0)
            y = np.clip(y, -8.0, 8.0)

        dh_f = -ah * h - l4h * (h * h * h) + (self.K_fast @ h) + ear_drive + gm * (self.J_mouth.T @ y)
        if Om_ov is not None:
            dh_f = dh_f + eps_ov * (Om_ov @ h)
        dy_f = -ay * y - l4y * (y * y * y) + gm * (self.J_mouth @ h) + self.b_y
        if y_tgt is not None and abs(bf) > 0.0:
            dy_f = (dy_f + bf * y_tgt) if is_reward else (dy_f - bf * (y - y_tgt))
        res_norm = math.sqrt(float(np.dot(dh_f, dh_f) + np.dot(dy_f, dy_f)))
        return h, y, float(res_norm)

    def compute_c1_ep_gradients(
        self,
        x: np.ndarray,
        y_tgt: np.ndarray,
        *,
        beta: float | None = None,
        mode: str = "centered",
        loss_type: str = "mse",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        allow_overlay_leak_eps: float = 0.0,
    ) -> dict[str, Any]:
        """
        Clock `C1` Equilibrium Propagation gradient estimator with Hard-Off Global Invariant #2 Scheduler:
          - Legal default (`allow_overlay_leak_eps == 0.0`): sets `directed_overlay_active = False`,
            `wire_gain = 0.0`, `homeostat_frozen = True` across all settles.
          - Stationary skew leak (`allow_overlay_leak_eps > 0.0`): leaves the EXACT SAME stationary
            nonreciprocal skew matrix `eps * Omega` ON across free / `+beta` / `-beta` settles
            (strictly `phase_advance = 0`, honoring `EPRhythmLeak.linear_contrast_bias_le`).
        """
        bf = float(self.cfg.ep_beta if beta is None else beta)
        _require(bf > 0.0, f"EP beta must be > 0, got {bf}")
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        eps_ov = float(allow_overlay_leak_eps)

        self.directed_overlay_active = bool(abs(eps_ov) > 0.0)
        self.wire_gain = eps_ov
        self.homeostat_frozen = True

        try:
            h_free, y_free, res_0 = self.settle_reciprocal_ep(
                x, y_tgt=None, beta=0.0, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
            )
            h_pos, y_pos, res_p = self.settle_reciprocal_ep(
                x, y_tgt=y_tgt, beta=bf, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
                h_init=h_free, y_init=y_free,
            )
            if mode == "centered":
                h_neg, y_neg, res_m = self.settle_reciprocal_ep(
                    x, y_tgt=y_tgt, beta=-bf, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                    thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
                    h_init=h_free, y_init=y_free,
                )
                inv_denom = 1.0 / (2.0 * bf)
                h_ref, y_ref = h_neg, y_neg
            elif mode == "uncentered":
                inv_denom = 1.0 / bf
                h_ref, y_ref = h_free, y_free
                res_m = res_0
            else:
                raise ValueError(f"Unknown EP mode: {mode}")

            xv = np.asarray(x, dtype=np.float64).ravel()
            d_hh = np.outer(h_pos, h_pos) - np.outer(h_ref, h_ref)
            d_hh = 0.5 * (d_hh + d_hh.T)
            np.fill_diagonal(d_hh, 0.0)
            g_K = -0.5 * inv_denom * d_hh
            g_W = -inv_denom * np.outer(h_pos - h_ref, xv)
            g_J = -(gm * inv_denom) * (np.outer(y_pos, h_pos) - np.outer(y_ref, h_ref))
            g_bh = -inv_denom * (h_pos - h_ref)
            g_by = -inv_denom * (y_pos - y_ref)

            return {
                "g_K": np.ascontiguousarray(g_K, dtype=np.float64),
                "g_W": np.ascontiguousarray(g_W, dtype=np.float64),
                "g_J": np.ascontiguousarray(g_J, dtype=np.float64),
                "g_bh": np.ascontiguousarray(g_bh, dtype=np.float64),
                "g_by": np.ascontiguousarray(g_by, dtype=np.float64),
                "h_free": h_free,
                "y_free": y_free,
                "max_settle_res": float(max(res_0, res_p, res_m)),
                "invariant2_hard_off": bool((not self.directed_overlay_active) and self.homeostat_frozen),
            }
        finally:
            self.directed_overlay_active = False
            self.wire_gain = 0.0
            self.homeostat_frozen = False

    def settle_reciprocal_ep_batch(
        self,
        X: np.ndarray,
        *,
        Y_tgt: np.ndarray | None = None,
        beta: float = 0.0,
        loss_type: str = "mse",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        dt: float | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        overlay_skew_eps: float = 0.0,
        H_init: np.ndarray | None = None,
        Y_init: np.ndarray | None = None,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Vectorized mini-batch continuous-time reciprocal Stuart-Landau settling."""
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
        Om_T = self.wire.hidden_skew_overlay(self.ep_h_dim).T if abs(eps_ov) > 0.0 else None
        K_T = self.K_fast
        J_m = self.J_mouth
        J_T = J_m.T
        by_row = self.b_y[None, :]

        use_noise = float(thermal_sigma) > 0.0 and rng_use is not None
        noise_scale = float(thermal_sigma) * math.sqrt(step_dt) if use_noise else 0.0
        is_reward = loss_type == "reward"
        if loss_type not in ("mse", "reward"):
            raise ValueError(f"Unknown loss_type: {loss_type}")

        for _ in range(steps):
            dH = -ah * H - l4h * (H * H * H) + (H @ K_T) + ear_drive + gm * (Y @ J_m)
            if Om_T is not None:
                dH = dH + eps_ov * (H @ Om_T)
            dY = -ay * Y - l4y * (Y * Y * Y) + gm * (H @ J_T) + by_row
            if Y_tgt is not None and abs(bf) > 0.0:
                dY = (dY + bf * Y_tgt) if is_reward else (dY - bf * (Y - Y_tgt))
            if use_noise:
                H = H + step_dt * dH + noise_scale * rng_use.standard_normal((B, self.ep_h_dim))
                Y = Y + step_dt * dY + noise_scale * rng_use.standard_normal((B, self.ep_y_dim))
            else:
                H = H + step_dt * dH
                Y = Y + step_dt * dY
            np.clip(H, -8.0, 8.0, out=H)
            np.clip(Y, -8.0, 8.0, out=Y)
        return H, Y

    def compute_c1_ep_gradients_batch(
        self,
        X: np.ndarray,
        Y_tgt: np.ndarray,
        *,
        beta: float | None = None,
        mode: str = "centered",
        loss_type: str = "mse",
        g_mouth: float | None = None,
        n_steps: int | None = None,
        thermal_sigma: float = 0.0,
        rng_use: np.random.Generator | None = None,
        allow_overlay_leak_eps: float = 0.0,
    ) -> dict[str, Any]:
        """Vectorized mini-batch `C1` EP gradient estimator with Hard-Off Global Invariant #2 Scheduler."""
        Xm = np.asarray(X, dtype=np.float64)
        Ym = np.asarray(Y_tgt, dtype=np.float64)
        B = int(Xm.shape[0])
        bf = float(self.cfg.ep_beta if beta is None else beta)
        _require(bf > 0.0, f"EP beta must be > 0, got {bf}")
        gm = float(self.cfg.mouth_g_scale if g_mouth is None else g_mouth)
        eps_ov = float(allow_overlay_leak_eps)

        self.directed_overlay_active = bool(abs(eps_ov) > 0.0)
        self.wire_gain = eps_ov
        self.homeostat_frozen = True

        try:
            H_free, Y_free = self.settle_reciprocal_ep_batch(
                Xm, Y_tgt=None, beta=0.0, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
            )
            H_pos, Y_pos = self.settle_reciprocal_ep_batch(
                Xm, Y_tgt=Ym, beta=bf, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
                H_init=H_free, Y_init=Y_free,
            )
            if mode == "centered":
                H_neg, Y_neg = self.settle_reciprocal_ep_batch(
                    Xm, Y_tgt=Ym, beta=-bf, loss_type=loss_type, g_mouth=gm, n_steps=n_steps,
                    thermal_sigma=thermal_sigma, rng_use=rng_use, overlay_skew_eps=eps_ov,
                    H_init=H_free, Y_init=Y_free,
                )
                inv_denom = 1.0 / (2.0 * bf * float(B))
                H_ref, Y_ref = H_neg, Y_neg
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
                "H_free": H_free,
                "Y_free": Y_free,
            }
        finally:
            self.directed_overlay_active = False
            self.wire_gain = 0.0
            self.homeostat_frozen = False

    def register_protected_input_direction(
        self,
        x_dir: np.ndarray,
        *,
        tol: float = 0.25,
        max_basis_vecs: int = 4,
    ) -> bool:
        """
        Pure-NumPy incremental Gram-Schmidt (`RegularizedProtectedInnovation.lean`):
        adds the orthogonal innovation component of `x_dir` into `self.protected_basis`
        up to `max_basis_vecs` (default `r = 4` vectors = `4 * D * 8` bytes!).
        """
        if len(self.protected_basis) >= int(max_basis_vecs):
            return False
        v = np.asarray(x_dir, dtype=np.float64).ravel().copy()
        for q in self.protected_basis:
            v = v - float(np.dot(v, q)) * q
        vn = float(np.linalg.norm(v))
        if vn > float(tol):
            self.protected_basis.append(np.ascontiguousarray(v / vn, dtype=np.float64))
            return True
        return False

    def protected_basis_bytes(self) -> int:
        """Exact IEEE-754 float64 byte footprint of `self.protected_basis` (`r * ep_in_dim * 8`)."""
        return int(len(self.protected_basis) * self.ep_in_dim * 8)

    def apply_c1_ep_step(
        self,
        grads: dict[str, Any],
        *,
        eta: float = 0.06,
        sign: float = 1.0,
        update_K: bool = True,
        update_W: bool = True,
        update_J: bool = True,
        update_bh: bool = True,
        update_by: bool = True,
        protect_subspace: bool = False,
        enforce_mouth_caps: bool = True,
        g_mouth: float | None = None,
        mouth_kappa: float | None = None,
        mouth_loop_cap: float | None = None,
        weight_decay: bool = True,
        weight_decay_r: float | None = None,
        max_k_spec: float = 0.65,
    ) -> dict[str, float]:
        """
        Apply a `C1` EP parameter update preserving:
          - Exact symmetry & hollowness of `K_fast`,
          - `FiniteNudge` weight decay `-theta / r`,
          - Optional pure orthogonal complement projection `gW_eff = gW - (gW @ Q_prot) @ Q_prot.T`
            (STRICTLY ZERO artificial gain multiplier!),
          - Optional `AnswerHomeostasis` + `FillerLoop` physical mouth caps on `J_mouth`.
        """
        step = float(eta) * float(sign)
        wd_r = float(self.cfg.ep_weight_decay_r if weight_decay_r is None else weight_decay_r)
        inv_r = (1.0 / wd_r) if (weight_decay and wd_r > 0.0) else 0.0

        if update_K:
            gK = grads["g_K"]
            self.K_fast = self.K_fast - step * gK - float(eta) * inv_r * self.K_fast
            self.K_fast = 0.5 * (self.K_fast + self.K_fast.T)
            np.fill_diagonal(self.K_fast, 0.0)
            ksn = spectral_norm_power_iter(self.K_fast, n_iters=15)
            if ksn > float(max_k_spec):
                self.K_fast = self.K_fast * (float(max_k_spec) / ksn)

        if update_W:
            gW = np.asarray(grads["g_W"], dtype=np.float64)
            if protect_subspace and len(self.protected_basis) > 0:
                Q_prot = np.stack(self.protected_basis, axis=1)  # (ep_in_dim, r)
                gW_eff = gW - (gW @ Q_prot) @ Q_prot.T
                if inv_r > 0.0:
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
                self.enforce_mouth_caps(g_mouth=g_mouth, kappa=mouth_kappa, loop_cap=mouth_loop_cap)

        if update_bh:
            self.b_h = self.b_h - step * grads["g_bh"] - float(eta) * inv_r * self.b_h
        if update_by:
            self.b_y = self.b_y - step * grads["g_by"] - float(eta) * inv_r * self.b_y

        return {
            "k_sym_err": float(np.max(np.abs(self.K_fast - self.K_fast.T))),
            "k_diag_max": float(np.max(np.abs(np.diag(self.K_fast)))),
            "mouth_max_col_norm": float(np.max(np.linalg.norm(self.J_mouth, axis=0))),
        }

    # =========================================================================
    # Subcritical Hollow (j != i) Associative C0 Bank & C_12 Adaptive Halting
    # =========================================================================
    def in_use_mask(self) -> np.ndarray:
        return np.linalg.norm(self.T_key, axis=1) >= float(self.cfg.in_use_norm_thresh)

    def write_associative_slot(
        self,
        slot_idx: int,
        key_vec: np.ndarray,
        val_vec: np.ndarray,
        *,
        trace_strength: float = 1.0,
    ) -> None:
        idx = int(slot_idx)
        _require(0 <= idx < self.M, f"slot_idx out of range: {idx} vs M={self.M}")
        ku = unit_vec(key_vec)
        vu = unit_vec(val_vec)
        st = float(trace_strength)
        self.T_key[idx] = ku * st
        self.K[idx] = ku
        self.T_val[idx] = vu * st
        self.V[idx] = vu

    def query_associative_recall(
        self,
        x_query: np.ndarray,
        *,
        mu_override: float | None = None,
        sigma_noise_override: float | None = None,
        g_recall_override: float | None = None,
        dt_override: float | None = None,
        hollow_inhibition: bool = True,
        adaptive_halt: bool = False,
        c_min: float | None = None,
        n_steps: int | None = None,
        active_mask_override: np.ndarray | None = None,
        rng_use: np.random.Generator | None = None,
    ) -> dict[str, Any]:
        """
        Clock `C0` Continuous-Time Stuart-Landau Associative Recall ODE with **Subcritical**
        (`mu_recall = -0.25 < 0`) **Hollow (`j != i`) Lateral Inhibition**:
          - When `hollow_inhibition=True`: excludes self (`j != i`), so `hollowDrive = -0.25 + g * h_0 > 0`
            recruits cleanly across `n_act in {1, 2, 8}` (`n_lit == 1` at `n_act = 1`).
          - When `hollow_inhibition=False` (explicit `d440` self-inclusive negative-control mutant):
            at `n_act == 1`, `selfInclDrive = mu_recall = -0.25 < 0`, so `a* = 0` is globally
            attractive for ALL `t -> inf` (zero positive fixed point!).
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
        h_drive = np.power(np.maximum(0.0, h_raw), float(cfg.recall_drive_power))
        mu_rec = float(cfg.mu_recall if mu_override is None else mu_override)
        g_rec = float(cfg.g_recall if g_recall_override is None else g_recall_override)

        if hollow_inhibition:
            sum_act = float(np.sum(h_drive[in_use]))
            if n_act >= 2:
                mean_other = (sum_act - h_drive) / float(n_act - 1)
            else:
                mean_other = np.zeros(self.M, dtype=np.float64)
            mu_act_vec = mu_rec - g_rec * mean_other
        else:
            mean_all = float(np.mean(h_drive[in_use]))
            mu_act_vec = np.full(self.M, mu_rec - g_rec * mean_all, dtype=np.float64)

        mu_vec = np.where(in_use, mu_act_vec, -12.0)
        lin_drive = mu_vec + g_rec * h_drive

        sig = float(cfg.sigma_noise if sigma_noise_override is None else sigma_noise_override)
        dt = float(cfg.dt if dt_override is None else dt_override)
        max_steps = int(
            (cfg.adaptive_t_max if adaptive_halt else cfg.n_steps) if n_steps is None else n_steps
        )
        c_thresh = float(cfg.adaptive_c_min if c_min is None else c_min)
        k_hold = int(cfg.adaptive_k_hold)
        t_min = int(cfg.adaptive_t_min)
        th_lit = float(cfg.theta_lit)
        r_lit = math.sqrt(th_lit)
        gam = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)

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
            ("wire_om_0", self.wire.live_om_a[0]),
            ("wire_om_1", self.wire.live_om_a[1]),
        ]
        meta = {
            "seed": int(self.seed),
            "cfg": asdict(self.cfg),
            "ep_alpha_h_live": float(self.ep_alpha_h_live),
            "ep_alpha_y_live": float(self.ep_alpha_y_live),
            "n_protected_basis": len(self.protected_basis),
            "arrays": [{"name": nm, "shape": list(arr.shape)} for nm, arr in arrays],
        }
        hdr_bytes = json.dumps(meta, sort_keys=True, separators=(",", ":")).encode("utf-8")
        blobs = [np.ascontiguousarray(arr, dtype="<f8").tobytes() for _, arr in arrays]
        for q in self.protected_basis:
            blobs.append(np.ascontiguousarray(q, dtype="<f8").tobytes())
        payload = b"".join([
            struct.pack("<8sII", _S10A_MAGIC, _S10A_VERSION, len(hdr_bytes)),
            hdr_bytes,
            *blobs,
        ])
        return payload + hashlib.sha256(payload).digest()

    @classmethod
    def from_bytes(cls, raw_bytes: bytes) -> "LivingMindS10ABody":
        """Fail-closed zero-`pickle` deserializer verifying magic, version, and trailing `SHA-256`."""
        raw = bytes(raw_bytes)
        _require(len(raw) >= 16 + 32, f"Truncated LMS10ABD payload: {len(raw)} bytes")
        payload = raw[:-32]
        _require(hashlib.sha256(payload).digest() == raw[-32:], "LMS10ABD SHA-256 tamper/corruption detected!")
        magic, ver, hdr_len = struct.unpack("<8sII", payload[:16])
        _require(magic == _S10A_MAGIC and ver == _S10A_VERSION, f"Invalid LMS10ABD header: {magic!r}, v={ver}")
        hdr_end = 16 + int(hdr_len)
        meta = json.loads(payload[16:hdr_end].decode("utf-8"))
        cfg = S10ABodyConfig(**dict(meta["cfg"]))
        body = cls(cfg=cfg, seed=int(meta["seed"]))
        pos = hdr_end

        def _take(shape: Sequence[int]) -> np.ndarray:
            nonlocal pos
            n_el = 1
            for s in shape:
                n_el *= int(s)
            n_b = n_el * 8
            _require(pos + n_b <= len(payload), f"Truncated array for shape {shape}")
            arr = (
                np.frombuffer(payload[pos : pos + n_b], dtype="<f8")
                .reshape(tuple(int(s) for s in shape))
                .astype(np.float64, copy=True)
            )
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
        body.wire.live_om_a[0] = loaded["wire_om_0"]
        body.wire.live_om_a[1] = loaded["wire_om_1"]
        body.wire._r_cache.clear()
        body.ep_alpha_h_live = float(meta["ep_alpha_h_live"])
        body.ep_alpha_y_live = float(meta["ep_alpha_y_live"])

        n_pb = int(meta["n_protected_basis"])
        body.protected_basis = [_take((body.ep_in_dim,)) for _ in range(n_pb)]
        _require(pos == len(payload), f"Unexpected trailing bytes in LMS10ABD: {pos} != {len(payload)}")
        return body


def verify_s10a_body_unit_checks(seed: int = 44201) -> dict[str, Any]:
    """
    Deterministic construction unit checks on `LivingMindS10ABody` (kept strictly separate
    from empirical physical-law gates in `results["unit_checks"]`!):
      1. Active non-identity non-Abelian `SO(64)` wire (`||R - I||_F > 2.0`, `||[R_0, R_1]||_F > 1.0`).
      2. Exact symmetry & hollowness of `K_fast` (`K_fast == K_fast^T`, `diag == 0`).
      3. Initial physical mouth `AnswerHomeostasis` & `FillerLoop` bounds satisfied.
      4. Zero-pickle bit-exact `to_bytes` / `from_bytes` round-trip AND 1-bit tamper rejection.
    """
    body = LivingMindS10ABody(S10ABodyConfig(), seed=int(seed))
    w_diag = body.wire.diagnostics()
    wire_ok = bool(
        w_diag["min_nonidentity_fro"] > 2.0
        and w_diag["commutator_fro"] > 1.0
        and w_diag["max_orth_err"] < 1e-12
        and w_diag["max_outer_block_err"] < 1e-14
    )
    k_sym_ok = bool(
        float(np.max(np.abs(body.K_fast - body.K_fast.T))) == 0.0
        and float(np.max(np.abs(np.diag(body.K_fast)))) == 0.0
    )
    m_bounds = body.check_mouth_physical_bounds()
    mouth_init_ok = bool(m_bounds["all_bounds_satisfied"])

    raw_b = body.to_bytes()
    body2 = LivingMindS10ABody.from_bytes(raw_b)
    raw_b2 = body2.to_bytes()
    roundtrip_ok = bool(raw_b == raw_b2)
    tampered = bytearray(raw_b)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS10ABody.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True

    passed = bool(wire_ok and k_sym_ok and mouth_init_ok and roundtrip_ok and tamper_rejected)
    return {
        "passed": passed,
        "wire_ok": wire_ok,
        "wire_diagnostics": w_diag,
        "k_fast_sym_hollow_ok": k_sym_ok,
        "mouth_init_bounds_ok": mouth_init_ok,
        "mouth_init_bounds": m_bounds,
        "serialization_roundtrip_bit_exact": roundtrip_ok,
        "serialization_1bit_tamper_rejected": tamper_rejected,
    }


__all__ = [
    "LivingMindS10ABody",
    "MetriplecticGaugeWireS10A",
    "S10ABodyConfig",
    "compute_runner_up_contrast",
    "spectral_norm_power_iter",
    "verify_s10a_body_unit_checks",
]

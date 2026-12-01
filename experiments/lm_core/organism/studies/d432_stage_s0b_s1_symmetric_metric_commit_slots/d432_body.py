"""
Stage S0B + Stage S1 Unified LEDGER-Closed Oscillator Core (`d432_body.py`): `LivingMindS1Body`.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO `torch`/`jax`/`tensorflow`/`sklearn`/`mlx`/`autograd`/`optax`/`flax`!
  - ZERO `pickle` (`to_bytes`/`from_bytes` use strict `struct` + raw IEEE-754 `<f8` + SHA-256)!
  - ZERO `argmax` / `argmin` / `argsort` / `argpartition` / `sorted` / `key=` ANYWHERE in this file!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).
  - ZERO `COMPUTED` shortcuts in default Stage `S0B`/`S1` mode (full `LEDGER.md` physics closure!):
      1. Continuous Decoupled Gap Decay ODE (`_run_decoupled_gap_ode`, `sensory_hidden_scale = 0.0`)
         replaces `d431`'s hard `self.w = rng.normal(...)` state overwrite (`GapClearance.lean`).
      2. Slow Leaky Global Scalar Homeostatic `h_bar` ODE (`_step_homeostatic_h_bar`) driven strictly
         by the scalar mean quartic nematic overlap `mean(max(0, h_act)^4)` replaces `d431`'s Python
         covariance Frobenius norm `||K_act^T K_act||_F^2`.
      3. Single-Pass Continuous `C0` Recall (`query_recall`, `recall_retries == 0` hard invariant!)
         using pure 1st-moment global feedforward screen over local quadratic nematic resonance power
         `phi(h) = max(0, h)^2` (`mu_act = mu_recall - g_recall * mean(phi(h_act))`) replaces
         `d431`'s `mean + 1.5*std` + 2-pass Python retry loop (`FeedforwardScreen.lean`).
      4. Shared Causal Symmetric Mahalanobis Pullback `W = G^{-1/2} = I + (kappa^{-1/2} - 1) U_dom U_dom^T`
         (exact `O(r D)` Stage `S0B` metric compatibility, ZERO matrix inversion, exact self-alignment
         `<k_r, t_hat_r> = 1.0`) replaces `d431`'s asymmetric CC key repulsion & 8-step backtracking!

Organ 1 — Subspace-Factored Commit Slots `I_outer (+) Q_in` + Filler Transparency `R_bg = I` (Stage S1):
  - Two orthogonal anatomical register populations inside ONE unified oscillator bank (`M = M_fast + M_outer`):
      * Fast Active Working Bank `Q_in` (`0 .. M_fast - 1`): continuously processes streaming cues
        and distractors via `C0/C1`.
      * Committed Outer Slot Bank `I_outer` (`M_fast .. M_fast + M_outer - 1`):
          - Under normal background/filler ticks (`commit_broadcast = 0.0`), global broadcast gates
            `I_outer` plasticity to `0.0` and quenches `I_outer` write excitability -> EXACT filler
            transparency (`R_bg = I`, `0.0` weight drift across arbitrary distractor lags `L`),
            while `Q_in` stays fully alive and plastic!
          - Under salient binding ticks (`commit_broadcast = 1.0`, global scalar neuromodulator
            broadcast, ZERO register-index routing!), `I_outer` spare/familiarity registers compete
            via the exact same zero-`argmax` `C0` lateral-inhibition ODE and update locally (`C1`).
          - During `query_recall`, BOTH `I_outer` and `Q_in` in-use registers compete simultaneously
            inside ONE unified single-pass zero-`argmax` `C0` ODE and output one amplitude-weighted
            physical mouth superposition (`y_out = normalize(sum_r 1[p_r > theta_lit] p_r v_r)`).
  - Extension slots (`wire`, `archive`, `homeostat_3band`) remain cleanly exposed for Stages `S2 -> S6`.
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

from d432_data import SymmetricMetricPullback, _require, row_l2_normalize  # noqa: E402

_R3_MAGIC = b"LMS1BODY"
_R3_VERSION = 1


@dataclass(frozen=True)
class S1BodyConfig:
    """Immutable physical constants of the LEDGER-closed Stage S0B + S1 coupled-oscillator core."""

    dim: int = 64
    n_fast_registers: int = 192      # Q_in active working bank
    n_outer_registers: int = 0       # I_outer committed outer slot bank (0 = S0B single-bank; >0 = S1 factored)
    # Clock C0 continuous-time Stuart-Landau + lit-only lateral-inhibition ODE
    dt: float = 0.05
    n_steps: int = 90
    g_drive: float = 8.0
    gamma_inh: float = 4.0
    theta_lit: float = 0.25
    sigma_noise: float = 0.008
    init_amp: float = 0.04
    amp_max: float = 4.0
    # LEDGER Fix 1: Continuous decoupled inter-cue gap decay ODE (sensory_hidden_scale = 0.0)
    gap_steps: int = 24
    lambda_gap: float = 6.0
    sigma_gap: float = 0.12
    # LEDGER Fix 2: Slow leaky global scalar homeostatic h_bar ODE (ZERO matrix Frobenius norm!)
    # Driven strictly by the global scalar quartic nematic sensory overlap mean(max(0, h_act)^4),
    # which stays tiny (~0.015) on dispersed concepts and rises smoothly (~0.07) on tight clusters!
    h_bar_init: float = 0.80
    h_bar_base: float = 0.78
    h_bar_crowd_gain: float = 1.40
    h_bar_alpha: float = 0.15
    h_bar_min: float = 0.72
    h_bar_max: float = 0.92
    static_h_bar: float = -1.0       # >= 0 ONLY for explicit fixed-scalar ablation
    # LEDGER Fix 3: Single-pass pure 1st-moment feedforward screen (ZERO std, ZERO retry loop!)
    # Uses exact quadratic nematic resonance power phi(h) = max(0, h)^2!
    mu_recall: float = 0.60
    g_recall: float = 14.0
    recall_drive_power: float = 2.0
    mu_open_full: float = 0.60
    # Clock C1 local lit-only Hebbian trace plasticity & spare recruitment broadcast
    eta_key: float = 1.0
    eta_val: float = 1.0
    birth_trace_norm: float = 0.05
    in_use_norm_thresh: float = 0.20
    spare_recruit_mu: float = 0.65
    spare_recruit_g: float = 2.0
    novelty_race_enabled: bool = True
    # Auto-associative metric pullback on values (True on Probe A; False on hetero-associative U_out -> W_in)
    pullback_values: bool = False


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


class LivingMindS1Body:
    """
    Unified LEDGER-Closed Stage S0B + Stage S1 Coupled-Oscillator Body (`Clocks C0 & C1` + Organ 1).

    Every single mechanism in this class is strictly `PHYSICS` or `BROADCAST` (`0` `COMPUTED` shortcuts!):
      - `C0`: Continuous-time Stuart-Landau + lit-only lateral-inhibition ODE (single pass, ZERO `argmax`,
        ZERO 2nd-pass retries, ZERO `np.std`).
      - Inter-cue clearance: Continuous decoupled gap decay ODE (`sensory_hidden_scale = 0.0`), never hard reset.
      - Excitability homeostasis: Slow leaky global scalar ODE driven strictly by mean positive drive.
      - Metric compatibility (`Stage S0B`): Shared symmetric pullback `W = G^{-1/2}` (`O(r D)`) applied
        symmetrically to incoming sensory cues and stored keys (exact zero self-alienation `<k_r, t_hat_r> = 1`).
      - Organ 1 (`Stage S1`): Subspace-factored `I_outer (+) Q_in` register populations with exact filler
        transparency (`R_bg = I`, `0.0` drift under `commit_broadcast = 0.0`) and ONE unified `C0` recall!
    """

    def __init__(
        self,
        cfg: S1BodyConfig,
        *,
        seed: int = 0,
        metric_pullback: SymmetricMetricPullback | None = None,
        wire: Any = None,
        archive: Any = None,
        homeostat_3band: Any = None,
    ) -> None:
        _require(cfg.dim >= 2 and cfg.n_fast_registers >= 2 and cfg.n_outer_registers >= 0,
                 f"Invalid S1 body geometry: dim={cfg.dim}, M_fast={cfg.n_fast_registers}, M_outer={cfg.n_outer_registers}")
        self.cfg: S1BodyConfig = cfg
        self.dim: int = int(cfg.dim)
        self.M_fast: int = int(cfg.n_fast_registers)
        self.M_outer: int = int(cfg.n_outer_registers)
        self.M: int = self.M_fast + self.M_outer
        self.seed: int = int(seed)
        self.rng: np.random.Generator = np.random.default_rng(np.random.SeedSequence([int(seed), 432, 0]))

        # Fixed anatomical register masks: Q_in (fast) vs I_outer (committed outer slots)
        idx = np.arange(self.M, dtype=np.int64)
        self.fast_mask: np.ndarray = idx < self.M_fast
        self.outer_mask: np.ndarray = idx >= self.M_fast

        # Organ 1 active flag + Stages S2-S6 extension docking slots
        self.commit_slots: dict[str, Any] | None = (
            {"enabled": True, "n_fast": self.M_fast, "n_outer": self.M_outer, "filler_transparency": "R_bg = I"}
            if self.M_outer > 0
            else None
        )
        self.wire = wire
        self.archive = archive
        self.homeostat_3band = homeostat_3band

        # Optional Stage S0B shared symmetric Mahalanobis pullback W = G^{-1/2}
        if metric_pullback is not None:
            _require(metric_pullback.total_dim == self.dim,
                     f"metric_pullback dim mismatch: {metric_pullback.total_dim} vs {self.dim}")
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

        # Read-only physical audit counters (zero influence on dynamics!)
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
        self.recall_retries: int = 0  # Hard LEDGER invariant: strictly 0 in single-pass C0!
        self.novelty_recruits_fast: int = 0
        self.novelty_recruits_outer: int = 0
        self.commit_writes: int = 0
        self.fast_writes: int = 0
        self.gap_clear_calls: int = 0
        self.max_gap_residual_power: float = 0.0

    # --- Physical emergent state views (ZERO explicit presentation counter!) ---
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
        """Return current global scalar familiarity excitability bar (BROADCAST, zero matrix Frobenius!)."""
        if float(self.cfg.static_h_bar) >= 0.0:
            return float(self.cfg.static_h_bar)
        return float(self.h_bar_state)

    def _step_homeostatic_h_bar(self, mean_h_pow4: float) -> float:
        """
        LEDGER Fix 2: Slow leaky global scalar homeostatic ODE driven strictly by the scalar
        mean quartic nematic resonance overlap `mean(max(0, h_act)^4)` across active registers.
        """
        cfg = self.cfg
        if float(cfg.static_h_bar) >= 0.0:
            return float(cfg.static_h_bar)
        target = float(cfg.h_bar_base) + float(cfg.h_bar_crowd_gain) * float(mean_h_pow4)
        if target < float(cfg.h_bar_min):
            target = float(cfg.h_bar_min)
        elif target > float(cfg.h_bar_max):
            target = float(cfg.h_bar_max)
        a = float(cfg.h_bar_alpha)
        self.h_bar_state = (1.0 - a) * float(self.h_bar_state) + a * target
        return float(self.h_bar_state)

    def _run_decoupled_gap_ode(self, rng_use: np.random.Generator) -> None:
        """
        LEDGER Fix 1: Continuous decoupled inter-cue gap decay ODE (`GapClearance.lean`).
        Global broadcast sets `sensory_hidden_scale = 0.0` and lowers excitability to `-lambda_gap`;
        oscillators relax continuously into thermal equilibrium — NEVER overwrites `self.w`!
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
    ) -> tuple[np.ndarray, np.ndarray]:
        """
        Clock `C0` continuous-time Stuart-Landau + lit-only lateral-inhibition ODE integration.
        Strictly ZERO `argmax`! Begins with continuous decoupled gap decay ODE (`_run_decoupled_gap_ode`).
        """
        cfg = self.cfg
        rng = self.rng if rng_use is None else rng_use
        steps = int(cfg.n_steps) if n_steps is None else int(n_steps)
        dt = float(cfg.dt)
        theta_lit = float(cfg.theta_lit)
        gamma_inh = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)
        noise_scale = float(cfg.sigma_noise) * math.sqrt(dt / 2.0)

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
        return p_final, lit_final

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
        Clock `C1` (strictly local lit-only Hebbian key & value trace accumulation in shared
        symmetric `W = G^{-1/2}` space).

        Organ 1 (`I_outer (+) Q_in` + Filler Transparency `R_bg = I`):
          - If `M_outer > 0` and `commit_broadcast <= 0.5`:
              Global filler broadcast gates `I_outer` OFF (plasticity = 0.0, exact `0.0` drift!)
              while `Q_in` competes and learns normally.
          - If `M_outer > 0` and `commit_broadcast > 0.5`:
              Global salience commit broadcast opens `I_outer` (zero register-index routing!)
              so `I_outer` spare/in-use registers compete via zero-`argmax` `C0` and write locally!
          - If `M_outer == 0` (Stage S0B / unfactored control):
              All registers belong to one unified active bank (`fast_mask = all True`).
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

        # Update slow scalar homeostatic bar from global scalar quartic nematic overlap mean(max(0, h_act)^4)
        if np.any(in_use_bank):
            h_pos_act = np.maximum(0.0, h[in_use_bank])
            h2_act = h_pos_act * h_pos_act
            mean_h_pow4 = float(np.mean(h2_act * h2_act))
            h_bar = self._step_homeostatic_h_bar(mean_h_pow4)
        else:
            h_bar = self._current_fam_bar()

        if cfg.novelty_race_enabled:
            # Phase 1: Physical familiarity race strictly over in-use registers of write bank
            if np.any(in_use_bank):
                mu_fam = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                mu_vec = np.where(in_use_bank, mu_fam, -12.0)
                p, lit = self._integrate_c0_ode(
                    h, mu_vec, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                )
            else:
                p = np.zeros(self.M, dtype=np.float64)
                lit = np.zeros(self.M, dtype=bool)

            # Phase 1b: If NO in-use register lit, global novelty broadcast releases spares in write bank!
            if not np.any(lit):
                if np.any(in_use_bank):
                    self.familiarity_reject_zero_lit += 1
                if np.any(spares_bank):
                    mu_sp = np.where(spares_bank, float(cfg.spare_recruit_mu), -12.0)
                    p, lit = self._integrate_c0_ode(
                        h, mu_sp, float(cfg.spare_recruit_g), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
                    if np.any(lit & write_bank_mask):
                        recruited_spare = True
                        if use_outer:
                            self.novelty_recruits_outer += 1
                        else:
                            self.novelty_recruits_fast += 1
                else:
                    # Write bank 100% full: single-pass pure 1st-moment feedforward competition over write bank
                    h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
                    mean_hb = float(np.mean(h_phi[write_bank_mask]))
                    mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
                    mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
                    p, lit = self._integrate_c0_ode(
                        h_phi, mu_open, float(cfg.g_recall), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
        else:
            # Open competition ablation (no novelty race)
            h_phi = np.power(np.maximum(0.0, h), float(cfg.recall_drive_power))
            mean_hb = float(np.mean(h_phi[write_bank_mask]))
            mu_open_val = float(cfg.mu_open_full) - float(cfg.g_recall) * mean_hb
            mu_open = np.where(write_bank_mask, mu_open_val, -12.0)
            p, lit = self._integrate_c0_ode(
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

        # Clock C1: Strictly local lit-only Hebbian trace update (ZERO asymmetric key repulsion!)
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
    ) -> dict[str, Any]:
        """
        Clock `C0` pure SINGLE-PASS physical recall (plasticity OFF, ZERO `argmax`, ZERO `np.std`,
        ZERO 2-pass retry loop, ZERO bank routing oracle!).

    - `query_recall`: BOTH `I_outer` and `Q_in` in-use registers compete simultaneously in ONE unified
      single-pass `C0` ODE pass using local quadratic nematic resonance power `phi(h) = max(0, h)^2`
      + pure 1st-moment global feedforward screen (`mu_act = mu_recall - g_recall * mean(phi(h_act))`).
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
            }

        if require_in_use:
            if familiarity_gate:
                h_bar = self._current_fam_bar()
                mu_act = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                h_drive = h
                g_eff = float(cfg.g_drive)
            else:
                # LEDGER Fix 3: Pure 1st-moment global feedforward screen (`FeedforwardScreen.lean`)
                # with local supralinear nematic resonance drive phi(h) = max(0, h)^p:
                #   g_r = mu_recall + g_recall * (phi(h_r) - mean(phi(h_act)))
                # Mathematically guarantees g_{r*} >= mu_recall > theta_lit in ONE single continuous pass!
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

        p, lit = self._integrate_c0_ode(
            h_drive, mu_vec, g_eff, n_steps=n_steps, rng_use=rng_use, record_audit=True,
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
        }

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
            "recall_retries": int(self.recall_retries),
            "n_in_use": self.n_in_use(),
            "n_in_use_fast": self.n_in_use_fast(),
            "n_in_use_outer": self.n_in_use_outer(),
            "novelty_recruits_fast": int(self.novelty_recruits_fast),
            "novelty_recruits_outer": int(self.novelty_recruits_outer),
            "commit_writes": int(self.commit_writes),
            "fast_writes": int(self.fast_writes),
            "h_bar_state": round(float(self.h_bar_state), 6),
            "gap_clear_calls": int(self.gap_clear_calls),
            "max_gap_residual_power": float(f"{self.max_gap_residual_power:.6e}"),
        }

    # --- R3 Zero-Pickle Exact Deterministic Byte Persistence (`struct` + raw `<f8` + SHA-256) ---
    def to_bytes(self) -> bytes:
        """Serialize complete Stage S0B/S1 body state (including RNG, h_bar, pullback) to exact bytes (ZERO pickle!)."""
        pb_meta: dict[str, Any] | None = None
        if self.metric_pullback is not None:
            pb_meta = {
                "kappa": float(self.metric_pullback.kappa),
                "block_shapes": [[int(b.shape[0]), int(b.shape[1])] for b in self.metric_pullback.u_dom_blocks],
            }
        header_dict = {
            "cfg": asdict(self.cfg),
            "seed": int(self.seed),
            "h_bar_state": float(self.h_bar_state),
            "pullback_meta": pb_meta,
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
                "recall_retries": int(self.recall_retries),
                "novelty_recruits_fast": int(self.novelty_recruits_fast),
                "novelty_recruits_outer": int(self.novelty_recruits_outer),
                "commit_writes": int(self.commit_writes),
                "fast_writes": int(self.fast_writes),
                "gap_clear_calls": int(self.gap_clear_calls),
                "max_gap_residual_power": float(self.max_gap_residual_power),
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
        payload = b"".join(parts)
        digest = hashlib.sha256(payload).digest()
        return payload + digest

    @classmethod
    def from_bytes(
        cls,
        raw: bytes,
        *,
        wire: Any = None,
        archive: Any = None,
        homeostat_3band: Any = None,
    ) -> "LivingMindS1Body":
        """Reconstruct bit-exact `LivingMindS1Body` from `to_bytes()` payload (ZERO pickle!)."""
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

        cfg = S1BodyConfig(**hdr["cfg"])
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
        body.recall_retries = int(cnt["recall_retries"])
        body.novelty_recruits_fast = int(cnt["novelty_recruits_fast"])
        body.novelty_recruits_outer = int(cnt["novelty_recruits_outer"])
        body.commit_writes = int(cnt["commit_writes"])
        body.fast_writes = int(cnt["fast_writes"])
        body.gap_clear_calls = int(cnt["gap_clear_calls"])
        body.max_gap_residual_power = float(cnt["max_gap_residual_power"])
        return body

    def max_abs_state_diff(self, other: "LivingMindS1Body") -> float:
        """Exact L_inf state discrepancy against another `LivingMindS1Body` instance."""
        diffs = [
            float(np.max(np.abs(self.T_key - other.T_key))),
            float(np.max(np.abs(self.K - other.K))),
            float(np.max(np.abs(self.T_val - other.T_val))),
            float(np.max(np.abs(self.V - other.V))),
            float(np.max(np.abs(self.w - other.w))),
            abs(float(self.h_bar_state) - float(other.h_bar_state)),
        ]
        if self.metric_pullback is not None and other.metric_pullback is not None:
            for b1, b2 in zip(self.metric_pullback.u_dom_blocks, other.metric_pullback.u_dom_blocks):
                diffs.append(float(np.max(np.abs(b1 - b2))))
            diffs.append(abs(float(self.metric_pullback.kappa) - float(other.metric_pullback.kappa)))
        m = 0.0
        for d_v in diffs:
            if d_v > m:
                m = d_v
        return m


def verify_all_stage_s1_body_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 non-tautological algebraic & physical invariants check for `LivingMindS1Body`:
      1. Exact symmetric pullback `W = G^{-1/2}` identity (`||W^2 G - I||_F < 1e-11`, `W = W^T`).
      2. Exact zero self-alienation (`min cos(k_r, t_hat_r) > 1 - 1e-12`).
      3. Continuous decoupled gap decay residual power (`< 0.05 << theta_lit = 0.25`, no hard reset).
      4. Single-pass zero-retry `C0` WTA (`recall_retries == 0`, `pct_single_lit >= 0.90`).
      5. Organ 1 `I_outer (+) Q_in` exact filler transparency (`R_bg = I`, `0.0` outer drift across 64 fillers)
         AND unified single-pass `C0` recall of BOTH committed `I_outer` facts AND recent `Q_in` items!
      6. Exact `R3` zero-pickle byte round-trip (`state_diff == 0.0`, `10-step noisy rollout_diff == 0.0`,
         and 1-bit SHA-256 tamper rejection `== True`).
      7. Extension slots (`wire`, `archive`, `homeostat_3band`) cleanly `None` (`commit_slots` active!).
    """
    rng = np.random.default_rng(np.random.SeedSequence([0, 432, 99]))
    D = 64
    r_dom = 8
    Q_rand, _ = np.linalg.qr(rng.standard_normal((D, r_dom)))
    U_dom = np.ascontiguousarray(Q_rand[:, :r_dom], dtype=np.float64)
    U_dom.setflags(write=False)
    pullback = SymmetricMetricPullback(u_dom_blocks=(U_dom,), kappa=1.8)
    pb_ids = pullback.verify_algebraic_identities()

    cfg = S1BodyConfig(dim=D, n_fast_registers=12, n_outer_registers=12)
    body = LivingMindS1Body(cfg, seed=0, metric_pullback=pullback)
    slots_clean = (
        body.commit_slots is not None
        and body.wire is None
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

    # Stream 64 distractor pairs with commit_broadcast = 0.0 (saturating Q_in 12/12!)
    X_fill = row_l2_normalize(rng.standard_normal((64, D)))
    Y_fill = row_l2_normalize(rng.standard_normal((64, D)))
    for j in range(64):
        body.present_and_learn(X_fill[j], Y_fill[j], commit_broadcast=0.0)

    outer_drift = max(
        float(np.max(np.abs(body.K[body.outer_mask] - snap_outer_K))),
        float(np.max(np.abs(body.V[body.outer_mask] - snap_outer_V))),
        float(np.max(np.abs(body.T_key[body.outer_mask] - snap_outer_Tk))),
        float(np.max(np.abs(body.T_val[body.outer_mask] - snap_outer_Tv))),
    )

    # Unified C0 recall (NO routing oracle!) must recall BOTH committed facts (via I_outer)
    # AND recent saturated Q_in items (via Q_in, where ~5 items share each fast register -> cos ~ 1/sqrt(5) ~ 0.45)!
    fact_cos_min = 1.0
    all_facts_lit_outer = True
    for i in range(4):
        rec = body.query_recall(X_facts[i])
        c = float(np.dot(rec["y_out"], Y_facts[i]))
        if c < fact_cos_min:
            fact_cos_min = c
        if not (rec["n_lit_outer"] == 1 and rec["n_lit_fast"] == 0):
            all_facts_lit_outer = False
    rec_recent = body.query_recall(X_fill[-1])
    recent_fast_cos = float(np.dot(rec_recent["y_out"], Y_fill[-1]))
    recent_lit_fast = bool(rec_recent["n_lit_fast"] == 1 and rec_recent["n_lit_outer"] == 0)

    # Verify R3 exact round-trip + 10-step noisy rollout + 1-bit SHA-256 tamper rejection
    raw_bytes = body.to_bytes()
    reborn = LivingMindS1Body.from_bytes(raw_bytes)
    r3_state_diff = body.max_abs_state_diff(reborn)
    r3_rollout_diff = 0.0
    for j in range(10):
        cb = 1.0 if j == 0 else 0.0
        body.present_and_learn(X_fill[j], Y_fill[j], commit_broadcast=cb)
        reborn.present_and_learn(X_fill[j], Y_fill[j], commit_broadcast=cb)
        d_step = body.max_abs_state_diff(reborn)
        if d_step > r3_rollout_diff:
            r3_rollout_diff = d_step

    tampered = bytearray(raw_bytes)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS1Body.from_bytes(bytes(tampered))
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
        and k_norm_err < 1e-12
        and v_norm_err < 1e-12
        and geom["min_cos_k_t"] > 1.0 - 1e-12
        and outer_drift == 0.0
        and fact_cos_min > 0.99
        and all_facts_lit_outer
        and recent_fast_cos > 0.30
        and recent_lit_fast
        and body.n_in_use_fast() == 12
        and body.n_in_use_outer() >= 4
        and st["recall_retries"] == 0
        and body.max_gap_residual_power < 0.05
        and st["pct_single_lit_races"] >= 0.90
        and r3_state_diff == 0.0
        and r3_rollout_diff == 0.0
        and tamper_rejected
    )
    _require(
        passed,
        f"Stage S1 body invariants failed: pb={pb_ids}, outer_drift={outer_drift}, fact_cos={fact_cos_min}, "
        f"recent_fast_cos={recent_fast_cos}, gap_p={body.max_gap_residual_power}, st={st}",
    )
    return {
        "passed": passed,
        "extension_slots_clean": slots_clean,
        "w_inv_sqrt_identity_err": float(f"{pb_ids['w_inv_sqrt_identity_err']:.3e}"),
        "max_unit_norm_err": float(f"{max(k_norm_err, v_norm_err):.3e}"),
        "min_cos_k_t": round(float(geom["min_cos_k_t"]), 12),
        "outer_slot_filler_drift_64_steps": float(outer_drift),
        "committed_fact_min_cos_after_64_fillers": round(float(fact_cos_min), 6),
        "recent_fast_cos_unified_c0": round(float(recent_fast_cos), 6),
        "fast_bank_in_use": int(body.n_in_use_fast()),
        "outer_bank_in_use": int(body.n_in_use_outer()),
        "recall_retries": int(st["recall_retries"]),
        "max_gap_residual_power": float(f"{body.max_gap_residual_power:.6e}"),
        "pct_single_lit_races": float(st["pct_single_lit_races"]),
        "r3_byte_len": int(len(raw_bytes)),
        "r3_state_max_abs_diff": float(r3_state_diff),
        "r3_10step_noisy_rollout_diff": float(r3_rollout_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
    }


__all__ = [
    "LivingMindS1Body",
    "S1BodyConfig",
    "compute_bank_geometry_metrics",
    "verify_all_stage_s1_body_invariants",
]

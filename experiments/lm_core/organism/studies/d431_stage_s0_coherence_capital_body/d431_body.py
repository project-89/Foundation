"""
Stage S0 Unified Single-Spine Oscillator Core (`d431_body.py`): `LivingMindS0Body`.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy`, ZERO `torch`/`jax`/`tensorflow`/`sklearn`/`mlx`/`autograd`/`optax`/`flax`!
  - ZERO `pickle` (`to_bytes`/`from_bytes` use strict `struct` + raw IEEE-754 `float64` + SHA-256)!
  - ZERO `argmax` / `argmin` / `argsort` / `argpartition` ANYWHERE in this module!
  - ZERO presentation counter (maturity is strictly physical Hebbian trace norm `||T_r^key||`)!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

Physical Architecture (Clocks `C0` & `C1`, with explicit extension slots for Stages `S1-S6`):
  - `M` oscillator registers on the unit hypersphere `S^{D-1}` (`D = 64` default):
      * Complex oscillator envelope `w_r in C` (`a_r = |w_r| >= 0`, power `p_r = |w_r|^2`)
      * Local Hebbian key trace `T_r^key in R^D` (maturity = `||T_r^key||`) & unit key `k_r in S^{D-1}`
      * Local Hebbian value trace `T_r^val in R^D` & unit value `v_r in S^{D-1}`
  - Clock `C0` (Physical Resonance Competition, ZERO computed `argmax`):
      Continuous-time Stuart-Landau + lit-only lateral-inhibition ODE integrated via the exact
      exponential rate-step (canonical `organism/dynamics.py:42-97`):
          g_r = mu_r + g_drive * max(0, <x, k_r>) - |w_r|^2 - gamma_inh * sum_{s != r} 1[|w_s|^2 > theta_lit] |w_s|^2
          w_r <- w_r * exp(dt * g_r) + sigma_noise * sqrt(dt) * (xi_re + i * xi_im)
      Physical mouth readout is the amplitude-weighted coherent superposition of lit registers:
          y_out = normalize(sum_r 1[|w_r|^2 > theta_lit] |w_r|^2 v_r).
      Physical novelty recruitment (`familiarity="race"`): in-use registers compete under the
      self-consistent bank excitability bar derived from bank coherence `c_bar(PR)`; if ZERO
      in-use registers light, a global novelty broadcast quenches in-use registers and releases
      spare registers to compete physically via lateral inhibition!
  - Clock `C1` (Local Two-Phase Hebbian Plasticity + Zero-Knob Coherence Capital Anti-Collapse):
      Strictly ONLY physically lit registers (`|w_r|^2 > theta_lit`) update locally:
          T_r^key <- T_r^key + eta_k * |w_r|^2 * x
          T_r^val <- T_r^val + eta_v * |w_r|^2 * y,   v_r = T_r^val / ||T_r^val||
      When Coherence Capital (`C_p = I_phi * PR^p`, `p = 0.5`) is enabled, lit register key `k_r`
      relaxes on `S^{D-1}` via certified `CapitalLegal` Riemannian ascent of `log C_p` against the
      active bank covariance `C_bank = K_act^T K_act` (ZERO dataset-specific coupling knob, exact
      `0.0` drift on all unlit registers!).
  - Extension Slots (`commit_slots`, `wire`, `archive`, `homeostat_3band`) default to `None` in
    Stage S0 and provide the permanent single-spine docking interface for Stages `S1 -> S6`.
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

from d431_data import _require, row_l2_normalize  # noqa: E402

_R3_MAGIC = b"LMS0BODY"
_R3_VERSION = 1


@dataclass(frozen=True)
class BodyConfig:
    """Immutable physical constants of the Stage S0 coupled-oscillator core."""

    dim: int = 64
    n_registers: int = 192
    dt: float = 0.05
    n_steps: int = 90
    mu_base: float = -0.35
    g_drive: float = 8.0
    g_ff: float = 4.0
    gamma_inh: float = 4.0
    theta_lit: float = 0.25
    sigma_noise: float = 0.008
    init_amp: float = 0.04
    amp_max: float = 4.0
    eta_key: float = 1.0
    eta_val: float = 1.0
    birth_trace_norm: float = 0.05
    in_use_norm_thresh: float = 0.20
    fam_margin_alpha: float = 0.22
    fam_bar_min: float = 0.68
    fam_bar_max: float = 0.94
    spare_recruit_mu: float = 0.65
    spare_recruit_g: float = 2.0
    cc_enabled: bool = True
    pr_bar_enabled: bool = True
    cc_p: float = 0.20
    cc_steps: int = 6
    cc_step_eta: float = 0.20
    novelty_race_enabled: bool = True
    # Control-only ablation knobs (strictly -1.0 / 0.0 in canonical S0_PhysicalBody_CC!)
    static_fam_threshold: float = -1.0    # >= 0 ONLY for fixed-threshold static filing baseline
    ema_overwrite_alpha: float = 0.0      # > 0 ONLY for Unprotected_FastOverwrite control


def _unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64).ravel()
    n = float(np.linalg.norm(arr))
    if n <= eps:
        return np.zeros_like(arr)
    return arr / n


def compute_bank_coherence_capital(
    K_act: np.ndarray,
    T_hat_act: np.ndarray,
    *,
    p: float = 0.20,
) -> dict[str, float]:
    """
    Compute exact quadratic Nematic Coherence Capital `C_p = I_phi * PR^p` for an active register
    bank on `S^{D-1}`:
      - `I_phi = sum_s <k_s, t_hat_s>^2` (quadratic nematic phase alignment with Hebbian traces)
      - `PR = N^2 / ||K^T K||_F^2`       (spectral participation ratio)
      - `C_p = I_phi * PR^p`
      - `gamma_cc = p * I_phi / PR`      (canonical Crown Jewel scale; virial ratio = 2 p)
      - `mean_cos_k_t`: mean `<k_s, t_hat_s>` across active registers
      - `c_rms_offdiag`: root-mean-square off-diagonal pairwise cosine across active registers
    """
    n_act = int(K_act.shape[0])
    if n_act == 0:
        return {
            "n_active": 0,
            "I_phi": 0.0,
            "mean_cos_k_t": 0.0,
            "pr": 0.0,
            "capital": 0.0,
            "log_capital": float("-inf"),
            "gamma_cc": 0.0,
            "c_rms_offdiag": 0.0,
        }
    C_cov = K_act.T @ K_act
    frob2 = float(np.sum(C_cov * C_cov))
    n_f = float(n_act)
    pr = (n_f * n_f) / max(frob2, 1e-30)
    dots = np.sum(K_act * T_hat_act, axis=1)
    I_phi = float(np.sum(dots * dots))
    mean_cos = float(np.mean(dots))
    if I_phi > 1e-15:
        log_c = math.log(I_phi) + float(p) * math.log(max(pr, 1e-30))
        cap = math.exp(min(log_c, 700.0))
        gamma_cc = float(p) * I_phi / max(pr, 1e-30)
    else:
        log_c = float("-inf")
        cap = 0.0
        gamma_cc = 0.0
    if n_act >= 2:
        off_sq = max(0.0, (frob2 - n_f) / (n_f * (n_f - 1.0)))
        c_rms = math.sqrt(off_sq)
    else:
        c_rms = 1.0 / math.sqrt(float(K_act.shape[1]))
    return {
        "n_active": n_act,
        "I_phi": float(I_phi),
        "mean_cos_k_t": float(mean_cos),
        "pr": float(pr),
        "capital": float(cap),
        "log_capital": float(log_c),
        "gamma_cc": float(gamma_cc),
        "c_rms_offdiag": float(c_rms),
    }


class LivingMindS0Body:
    """
    Unified Single-Spine Stage S0 Coupled-Oscillator `BODY + LEARNING` Core (`Clocks C0 & C1`).

    Strictly ZERO `argmax` anywhere in the body; strictly local trace-norm Hebbian learning on
    physically lit registers; zero-free-parameter Coherence Capital (`C_p = I_phi * PR^p`)
    homeostatic anti-collapse; exact zero-pickle `R3` byte persistence (`to_bytes` / `from_bytes`);
    and permanent docking slots (`commit_slots`, `wire`, `archive`, `homeostat_3band`) for `S1-S6`.
    """

    def __init__(
        self,
        cfg: BodyConfig,
        *,
        seed: int = 0,
        metric_W: np.ndarray | None = None,
        commit_slots: Any = None,
        wire: Any = None,
        archive: Any = None,
        homeostat_3band: Any = None,
    ) -> None:
        _require(cfg.dim >= 2 and cfg.n_registers >= 2, f"Invalid body geometry: dim={cfg.dim}, M={cfg.n_registers}")
        self.cfg: BodyConfig = cfg
        self.dim: int = int(cfg.dim)
        self.M: int = int(cfg.n_registers)
        self.seed: int = int(seed)
        self.rng: np.random.Generator = np.random.default_rng(np.random.SeedSequence([int(seed), 431, 0]))

        # Stage S1-S6 extension docking slots (explicitly None in Stage S0!)
        self.commit_slots = commit_slots
        self.wire = wire
        self.archive = archive
        self.homeostat_3band = homeostat_3band

        # Optional immutable symmetric Mahalanobis pullback W = G^{-1/2}
        if metric_W is not None:
            Wm = np.asarray(metric_W, dtype=np.float64).copy()
            _require(Wm.shape == (self.dim, self.dim), f"metric_W shape mismatch: {Wm.shape} vs ({self.dim}, {self.dim})")
            self.metric_W: np.ndarray | None = Wm
        else:
            self.metric_W = None

        # Birth state: small random unit keys with trace norm == birth_trace_norm; zero values!
        birth_dirs = row_l2_normalize(self.rng.standard_normal((self.M, self.dim)))
        self.T_key: np.ndarray = birth_dirs * float(cfg.birth_trace_norm)
        self.K: np.ndarray = birth_dirs.copy()
        self.T_val: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.V: np.ndarray = np.zeros((self.M, self.dim), dtype=np.float64)
        self.w: np.ndarray = np.zeros(self.M, dtype=np.complex128)

        # Physical audit counters (zero influence on dynamics!)
        self.total_races: int = 0
        self.single_lit_races: int = 0
        self.multi_lit_races: int = 0
        self.zero_lit_races: int = 0
        self.familiarity_reject_zero_lit: int = 0
        self.decision_races: int = 0
        self.decision_single_lit: int = 0
        self.decision_multi_lit: int = 0
        self.decision_zero_lit: int = 0
        self.recall_races: int = 0
        self.recall_single_lit: int = 0
        self.recall_multi_lit: int = 0
        self.recall_zero_lit: int = 0
        self.novelty_recruits: int = 0
        self.cc_steps_accepted: int = 0
        self.cc_steps_rejected: int = 0
        self.cc_monotone_violations: int = 0

    # --- Physical emergent state views (ZERO explicit presentation counter!) ---
    def key_trace_norms(self) -> np.ndarray:
        """Maturity of every register = physical Hebbian trace norm `||T_r^key||`."""
        return np.linalg.norm(self.T_key, axis=1)

    def in_use_mask(self) -> np.ndarray:
        """Emergent in-use status strictly from physical Hebbian trace norm."""
        return self.key_trace_norms() > float(self.cfg.in_use_norm_thresh)

    def n_in_use(self) -> int:
        return int(np.sum(self.in_use_mask()))

    def _map_sensory(self, x: np.ndarray) -> np.ndarray:
        xv = np.asarray(x, dtype=np.float64).ravel()
        _require(len(xv) == self.dim, f"Sensory vector dim mismatch: {len(xv)} vs {self.dim}")
        if self.metric_W is not None:
            xv = self.metric_W @ xv
        return _unit_vec(xv)

    def _self_consistent_fam_bar(self, active_mask: np.ndarray) -> float:
        """
        Physical self-consistent excitability bar derived from active bank Coherence Capital `PR`
        (when `pr_bar_enabled=True`), or plain Euclidean `1 / sqrt(D)` dimension baseline when OFF!
        """
        if float(self.cfg.static_fam_threshold) >= 0.0:
            return float(self.cfg.static_fam_threshold)
        n_act = int(np.sum(active_mask))
        if (not self.cfg.pr_bar_enabled) or n_act < 2:
            c_rms = 1.0 / math.sqrt(float(self.dim))
        else:
            Ka = self.K[active_mask]
            C_cov = Ka.T @ Ka
            frob2 = float(np.sum(C_cov * C_cov))
            nf = float(n_act)
            c_rms = math.sqrt(max(0.0, (frob2 - nf) / (nf * (nf - 1.0))))
        bar = 1.0 - float(self.cfg.fam_margin_alpha) * (1.0 - c_rms)
        return max(float(self.cfg.fam_bar_min), min(float(self.cfg.fam_bar_max), bar))

    def _clear_gap(self, rng_use: np.random.Generator) -> None:
        """Exact decoupled inter-cue gap clear: oscillators relax to small unlit thermal amplitude."""
        s = float(self.cfg.init_amp) / math.sqrt(2.0)
        self.w = s * (rng_use.standard_normal(self.M) + 1j * rng_use.standard_normal(self.M))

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
        Strictly ZERO `argmax`! Returns `(power_vec, lit_mask)`.
        """
        cfg = self.cfg
        rng = self.rng if rng_use is None else rng_use
        steps = int(cfg.n_steps) if n_steps is None else int(n_steps)
        dt = float(cfg.dt)
        theta_lit = float(cfg.theta_lit)
        gamma_inh = float(cfg.gamma_inh)
        amp_max = float(cfg.amp_max)
        noise_scale = float(cfg.sigma_noise) * math.sqrt(dt / 2.0)

        self._clear_gap(rng)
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
            lit_p = np.where(lit, p, 0.0)
            tot_lit = float(np.sum(lit_p))
            inh = tot_lit - lit_p
            g = base_lin - p - gamma_inh * inh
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
            self.total_races += 1
            if n_lit == 1:
                self.single_lit_races += 1
            elif n_lit > 1:
                self.multi_lit_races += 1
            else:
                self.zero_lit_races += 1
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

    def _cc_consolidate_lit_registers(self, lit_mask: np.ndarray) -> None:
        """
        Zero-free-parameter Coherence Capital (`C_p = I_phi * PR^p`) local key relaxation on `S^{D-1}`.
        Strictly updates ONLY physically lit registers against the frozen active bank covariance
        `C_bank`, enforcing certified `CapitalLegal` monotonicity (`log C_p(new) >= log C_p(old)`)
        and exact `0.0` drift on all unlit registers!
        """
        if not self.cfg.cc_enabled:
            return
        act_mask = self.in_use_mask()
        n_act = int(np.sum(act_mask))
        if n_act < 2:
            return
        lit_ids = np.nonzero(lit_mask & act_mask)[0]
        if len(lit_ids) == 0:
            return

        p_exp = float(self.cfg.cc_p)
        K_act = self.K[act_mask]
        T_act = self.T_key[act_mask]
        T_hat_act = row_l2_normalize(T_act)

        C_bank = K_act.T @ K_act
        frob2 = float(np.sum(C_bank * C_bank))
        dots_all = np.sum(K_act * T_hat_act, axis=1)
        I_phi = float(np.sum(dots_all * dots_all))
        if I_phi <= 1e-12 or frob2 <= 1e-30:
            return
        nf = float(n_act)
        log_n2 = 2.0 * math.log(nf)
        logC = math.log(I_phi) + p_exp * (log_n2 - math.log(frob2))

        for r in lit_ids.tolist():
            t_hat_r = _unit_vec(self.T_key[r])
            k_r = self.K[r].copy()
            eta = float(self.cfg.cc_step_eta)
            for _ in range(int(self.cfg.cc_steps)):
                # Exact Riemannian tangent gradient of log C_p(K_act) = log(sum <k_s, t_hat_s>^2) + p log PR:
                #   grad_{k_r} log C_p = (2/I_phi) * (<k_r, t_hat_r> t_hat_r - (2 p I_phi / ||C||_F^2) C_bank k_r)
                al = float(np.dot(k_r, t_hat_r))
                scale_rep = (2.0 * p_exp * I_phi) / max(frob2, 1e-30)
                g_euc = al * t_hat_r - scale_rep * (C_bank @ k_r)
                g_tan = g_euc - float(np.dot(g_euc, k_r)) * k_r
                gn = float(np.linalg.norm(g_tan))
                if gn <= 1e-9:
                    break
                d_tan = g_tan / (gn + 0.1)

                # Rank-1 O(D^2) certified CapitalLegal backtracking!
                C_minus = C_bank - np.outer(k_r, k_r)
                I_minus = I_phi - (al * al)
                accepted = False
                eta_try = eta
                for _bt in range(8):
                    k_cand = _unit_vec(k_r + eta_try * d_tan)
                    al_c = float(np.dot(k_cand, t_hat_r))
                    I_cand = I_minus + (al_c * al_c)
                    if I_cand > 1e-12:
                        C_cand = C_minus + np.outer(k_cand, k_cand)
                        f2_cand = float(np.sum(C_cand * C_cand))
                        logC_cand = math.log(I_cand) + p_exp * (log_n2 - math.log(max(f2_cand, 1e-30)))
                        if logC_cand >= logC - 1e-15:
                            if logC_cand < logC - 1e-12:
                                self.cc_monotone_violations += 1
                            k_r = k_cand
                            C_bank = C_cand
                            frob2 = f2_cand
                            I_phi = I_cand
                            logC = logC_cand
                            accepted = True
                            self.cc_steps_accepted += 1
                            eta = min(eta_try * 1.2, 0.4)
                            break
                    eta_try *= 0.5
                if not accepted:
                    self.cc_steps_rejected += 1
                    eta = max(eta * 0.5, 1e-4)
                    break
            self.K[r] = k_r

    def present_and_learn(
        self,
        x_raw: np.ndarray,
        y_raw: np.ndarray,
        *,
        n_steps: int | None = None,
        rng_use: np.random.Generator | None = None,
        skip_cc: bool = False,
    ) -> dict[str, Any]:
        """
        Run Clock `C0` (physical familiarity race + novelty broadcast if novel) followed by
        Clock `C1` (local Hebbian key & value trace accumulation + Coherence Capital balance)
        strictly on physically lit registers!
        """
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        y = _unit_vec(y_raw)
        h = self.K @ x
        in_use = self.in_use_mask()
        recruited_spare = False

        if cfg.novelty_race_enabled:
            # Phase 1: Physical familiarity race strictly over in-use registers (spares quenched!)
            if np.any(in_use):
                h_bar = self._self_consistent_fam_bar(in_use)
                mu_fam = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
                mu_vec = np.where(in_use, mu_fam, -12.0)
                p, lit = self._integrate_c0_ode(
                    h, mu_vec, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                )
            else:
                p = np.zeros(self.M, dtype=np.float64)
                lit = np.zeros(self.M, dtype=bool)

            # Phase 1b: If NO in-use register lit, physical novelty broadcast releases spare registers!
            if not np.any(lit):
                if np.any(in_use):
                    self.familiarity_reject_zero_lit += 1
                spares = ~in_use
                if np.any(spares):
                    mu_sp = np.where(spares, float(cfg.spare_recruit_mu), -12.0)
                    p, lit = self._integrate_c0_ode(
                        h, mu_sp, float(cfg.spare_recruit_g), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
                    if np.any(lit):
                        recruited_spare = True
                        self.novelty_recruits += 1
                else:
                    # Bank full: open recall race across all in-use registers (feedforward homeostatic shift)
                    h_pos = np.maximum(0.0, h)
                    mean_h = float(np.mean(h_pos))
                    mu_open = np.full(self.M, float(cfg.mu_base) - float(cfg.g_ff) * mean_h, dtype=np.float64)
                    p, lit = self._integrate_c0_ode(
                        h, mu_open, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
                    )
        else:
            # Control mode (no novelty race): all registers compete in open race from start!
            h_pos = np.maximum(0.0, h)
            mean_h = float(np.mean(h_pos))
            mu_open = np.full(self.M, float(cfg.mu_base) - float(cfg.g_ff) * mean_h, dtype=np.float64)
            p, lit = self._integrate_c0_ode(
                h, mu_open, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
            )

        n_lit_dec = int(np.sum(lit))
        self.decision_races += 1
        if n_lit_dec == 1:
            self.decision_single_lit += 1
        elif n_lit_dec > 1:
            self.decision_multi_lit += 1
        else:
            self.decision_zero_lit += 1

        y_out_before = self._physical_mouth_readout(p, lit)

        # Clock C1: Strictly local Hebbian update ONLY on physically lit register(s)!
        lit_ids = np.nonzero(lit)[0]
        ema_a = float(cfg.ema_overwrite_alpha)
        for r in lit_ids.tolist():
            pr = float(p[r])
            if ema_a > 0.0:
                # Control-only unprotected fixed-rate EMA overwrite (no trace-norm maturity!)
                t_old = _unit_vec(self.T_key[r])
                v_old = _unit_vec(self.T_val[r]) if float(np.linalg.norm(self.T_val[r])) > 1e-12 else y
                self.T_key[r] = (1.0 - ema_a) * t_old + ema_a * x
                self.T_val[r] = (1.0 - ema_a) * v_old + ema_a * y
                self.K[r] = _unit_vec(self.T_key[r])
                self.V[r] = _unit_vec(self.T_val[r])
            else:
                # Canonical physical Hebbian trace accumulation (maturity = ||T_r^key||!)
                self.T_key[r] = self.T_key[r] + (float(cfg.eta_key) * pr) * x
                self.K[r] = _unit_vec(self.T_key[r])
                if float(np.linalg.norm(y)) > 1e-12:
                    self.T_val[r] = self.T_val[r] + (float(cfg.eta_val) * pr) * y
                    self.V[r] = _unit_vec(self.T_val[r])

        if (not skip_cc) and cfg.cc_enabled and ema_a <= 0.0 and len(lit_ids) > 0:
            self._cc_consolidate_lit_registers(lit)

        return {
            "n_lit": int(len(lit_ids)),
            "recruited_spare": bool(recruited_spare),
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
        Clock `C0` pure physical recall (plasticity OFF, ZERO `argmax`!).
        In-use registers compete under feedforward homeostatic inhibition + lit-only lateral
        inhibition; mouth output is the physical amplitude-weighted superposition of lit registers.
        """
        cfg = self.cfg
        x = self._map_sensory(x_raw)
        h = self.K @ x
        in_use = self.in_use_mask()
        if require_in_use and not np.any(in_use):
            return {"y_out": np.zeros(self.dim, dtype=np.float64), "n_lit": 0, "lit_power_sum": 0.0}

        if require_in_use:
            h_act = h[in_use]
            if familiarity_gate:
                h_bar = self._self_consistent_fam_bar(in_use)
                mu_act = float(cfg.theta_lit) - float(cfg.g_drive) * h_bar
            else:
                # Physical feedforward screen (FeedforwardScreen.lean): mean + std of active drives
                # shifts the background crowd below threshold while keeping top resonant registers lit!
                h_pos = np.maximum(0.0, h_act)
                mu_bar = float(np.mean(h_pos)) + 1.5 * float(np.std(h_pos))
                # Cap shift so a genuine resonant cue (h ~ 0.6..1.0) always excites smoothly
                h_floor = min(0.75, mu_bar)
                mu_act = float(cfg.theta_lit) - float(cfg.g_drive) * h_floor + 0.35
            mu_vec = np.where(in_use, mu_act, -12.0)
        else:
            h_pos = np.maximum(0.0, h)
            h_floor = min(0.75, float(np.mean(h_pos)) + 1.5 * float(np.std(h_pos)))
            mu_vec = np.full(self.M, float(cfg.theta_lit) - float(cfg.g_drive) * h_floor + 0.35, dtype=np.float64)

        p, lit = self._integrate_c0_ode(
            h, mu_vec, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
        )
        # Fallback if a very low-similarity noisy cue missed threshold on first pass (never argmax!):
        if (not familiarity_gate) and (not np.any(lit)) and (not require_in_use or np.any(in_use)):
            mu_soft = float(cfg.theta_lit) + 0.40
            mu_vec2 = np.where(in_use, mu_soft, -12.0) if require_in_use else np.full(self.M, mu_soft, dtype=np.float64)
            p, lit = self._integrate_c0_ode(
                h, mu_vec2, float(cfg.g_drive), n_steps=n_steps, rng_use=rng_use, record_audit=True,
            )

        y_out = self._physical_mouth_readout(p, lit)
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
            "n_lit": n_lit_q,
            "lit_power_sum": float(np.sum(np.where(lit, p, 0.0))),
        }

    def bank_coherence_capital(self) -> dict[str, float]:
        """Measure live active-register Coherence Capital `C_p = I_phi * PR^p`."""
        act = self.in_use_mask()
        if not np.any(act):
            return compute_bank_coherence_capital(np.zeros((0, self.dim)), np.zeros((0, self.dim)), p=self.cfg.cc_p)
        Ka = self.K[act]
        Ta_hat = row_l2_normalize(self.T_key[act])
        return compute_bank_coherence_capital(Ka, Ta_hat, p=float(self.cfg.cc_p))

    def audit_stats(self) -> dict[str, Any]:
        tot_ode = max(int(self.total_races), 1)
        tot_dec = max(int(self.decision_races), 1)
        tot_rec = max(int(self.recall_races), 1)
        return {
            "total_ode_races": int(self.total_races),
            "single_lit_ode_races": int(self.single_lit_races),
            "multi_lit_ode_races": int(self.multi_lit_races),
            "zero_lit_ode_races": int(self.zero_lit_races),
            "familiarity_reject_zero_lit": int(self.familiarity_reject_zero_lit),
            "decision_races": int(self.decision_races),
            "pct_single_lit_races": round(float(self.decision_single_lit) / float(tot_dec), 6),
            "pct_multi_lit_races": round(float(self.decision_multi_lit) / float(tot_dec), 6),
            "pct_zero_lit_races": round(float(self.decision_zero_lit) / float(tot_dec), 6),
            "recall_races": int(self.recall_races),
            "pct_recall_single_lit": round(float(self.recall_single_lit) / float(tot_rec), 6),
            "pct_ode_single_lit_raw": round(float(self.single_lit_races) / float(tot_ode), 6),
            "n_in_use": self.n_in_use(),
            "novelty_recruits": int(self.novelty_recruits),
            "cc_steps_accepted": int(self.cc_steps_accepted),
            "cc_steps_rejected": int(self.cc_steps_rejected),
            "cc_monotone_violations": int(self.cc_monotone_violations),
        }

    # --- R3 Zero-Pickle Exact Deterministic Byte Persistence (`struct` + raw `float64`) ---
    def to_bytes(self) -> bytes:
        """Serialize complete body state (including RNG state) to exact deterministic bytes (ZERO pickle!)."""
        header_dict = {
            "cfg": asdict(self.cfg),
            "seed": int(self.seed),
            "has_metric_W": self.metric_W is not None,
            "rng_state": self.rng.bit_generator.state,
            "counters": {
                "total_races": int(self.total_races),
                "single_lit_races": int(self.single_lit_races),
                "multi_lit_races": int(self.multi_lit_races),
                "zero_lit_races": int(self.zero_lit_races),
                "familiarity_reject_zero_lit": int(self.familiarity_reject_zero_lit),
                "decision_races": int(self.decision_races),
                "decision_single_lit": int(self.decision_single_lit),
                "decision_multi_lit": int(self.decision_multi_lit),
                "decision_zero_lit": int(self.decision_zero_lit),
                "recall_races": int(self.recall_races),
                "recall_single_lit": int(self.recall_single_lit),
                "recall_multi_lit": int(self.recall_multi_lit),
                "recall_zero_lit": int(self.recall_zero_lit),
                "novelty_recruits": int(self.novelty_recruits),
                "cc_steps_accepted": int(self.cc_steps_accepted),
                "cc_steps_rejected": int(self.cc_steps_rejected),
                "cc_monotone_violations": int(self.cc_monotone_violations),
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
        if self.metric_W is not None:
            parts.append(np.ascontiguousarray(self.metric_W, dtype="<f8").tobytes())
        payload = b"".join(parts)
        digest = hashlib.sha256(payload).digest()
        return payload + digest

    @classmethod
    def from_bytes(
        cls,
        raw: bytes,
        *,
        commit_slots: Any = None,
        wire: Any = None,
        archive: Any = None,
        homeostat_3band: Any = None,
    ) -> "LivingMindS0Body":
        """Reconstruct bit-exact `LivingMindS0Body` from `to_bytes()` payload (ZERO pickle!)."""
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

        cfg = BodyConfig(**hdr["cfg"])
        M, D = int(cfg.n_registers), int(cfg.dim)
        has_W = bool(hdr["has_metric_W"])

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
        metric_W = _take((D, D)) if has_W else None
        _require(pos == len(payload), f"Unexpected trailing R3 bytes: pos={pos}, len={len(payload)}")

        body = cls(
            cfg,
            seed=int(hdr["seed"]),
            metric_W=metric_W,
            commit_slots=commit_slots,
            wire=wire,
            archive=archive,
            homeostat_3band=homeostat_3band,
        )
        body.T_key = T_key
        body.K = K
        body.T_val = T_val
        body.V = V
        body.w = w_re + 1j * w_im
        body.rng.bit_generator.state = hdr["rng_state"]
        cnt = hdr["counters"]
        body.total_races = int(cnt["total_races"])
        body.single_lit_races = int(cnt["single_lit_races"])
        body.multi_lit_races = int(cnt["multi_lit_races"])
        body.zero_lit_races = int(cnt["zero_lit_races"])
        body.familiarity_reject_zero_lit = int(cnt["familiarity_reject_zero_lit"])
        body.decision_races = int(cnt["decision_races"])
        body.decision_single_lit = int(cnt["decision_single_lit"])
        body.decision_multi_lit = int(cnt["decision_multi_lit"])
        body.decision_zero_lit = int(cnt["decision_zero_lit"])
        body.recall_races = int(cnt["recall_races"])
        body.recall_single_lit = int(cnt["recall_single_lit"])
        body.recall_multi_lit = int(cnt["recall_multi_lit"])
        body.recall_zero_lit = int(cnt["recall_zero_lit"])
        body.novelty_recruits = int(cnt["novelty_recruits"])
        body.cc_steps_accepted = int(cnt["cc_steps_accepted"])
        body.cc_steps_rejected = int(cnt["cc_steps_rejected"])
        body.cc_monotone_violations = int(cnt["cc_monotone_violations"])
        return body

    def max_abs_state_diff(self, other: "LivingMindS0Body") -> float:
        """Exact L_inf state discrepancy against another `LivingMindS0Body` instance."""
        diffs = [
            float(np.max(np.abs(self.T_key - other.T_key))),
            float(np.max(np.abs(self.K - other.K))),
            float(np.max(np.abs(self.T_val - other.T_val))),
            float(np.max(np.abs(self.V - other.V))),
            float(np.max(np.abs(self.w - other.w))),
        ]
        if self.metric_W is not None and other.metric_W is not None:
            diffs.append(float(np.max(np.abs(self.metric_W - other.metric_W))))
        return max(diffs)


def verify_all_stage_s0_body_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 algebraic & physical invariants check for `LivingMindS0Body`:
      1. Unit-sphere normalization of active keys/values (`< 1e-12`).
      2. Physical single-lit winner-take-all without `argmax` (`pct_single_lit >= 0.90`).
      3. Hebbian trace-norm maturity shift bound (`||k_after - k_before||` shrinks strictly with `||T_key||`).
      4. Zero Coherence Capital `CapitalLegal` monotonicity violations (`== 0`).
      5. Exact `R3` byte kill-and-restart bit-identity (`max_abs_diff == 0.0` AND identical post-restart rollout).
      6. Explicit Stage `S1-S6` extension slots cleanly exposed (`commit_slots/wire/archive/homeostat_3band is None`).
    """
    rng = np.random.default_rng(np.random.SeedSequence([0, 431, 99]))
    cfg = BodyConfig(dim=64, n_registers=48, cc_enabled=True)
    body = LivingMindS0Body(cfg, seed=0)
    slots_clean = (
        body.commit_slots is None
        and body.wire is None
        and body.archive is None
        and body.homeostat_3band is None
    )

    X = row_l2_normalize(rng.standard_normal((16, 64)))
    Y = row_l2_normalize(rng.standard_normal((16, 64)))
    for _ in range(2):
        for i in range(16):
            body.present_and_learn(X[i], Y[i])

    # Verify trace-norm maturity protection: perturbing a mature register shifts k_r less than a young one
    pert = _unit_vec(rng.standard_normal(64))
    b_young = LivingMindS0Body(BodyConfig(dim=64, n_registers=16, cc_enabled=False), seed=1)
    b_mature = LivingMindS0Body(BodyConfig(dim=64, n_registers=16, cc_enabled=False), seed=1)
    b_young.present_and_learn(X[0], Y[0])
    for _ in range(10):
        b_mature.present_and_learn(X[0], Y[0])
    y_norm_before = float(np.max(b_young.key_trace_norms()))
    m_norm_before = float(np.max(b_mature.key_trace_norms()))
    k_y0 = b_young.K[b_young.in_use_mask()][0].copy()
    k_m0 = b_mature.K[b_mature.in_use_mask()][0].copy()
    x_pert = _unit_vec(0.95 * X[0] + 0.312 * pert)
    b_young.present_and_learn(x_pert, Y[0])
    b_mature.present_and_learn(x_pert, Y[0])
    k_y1 = b_young.K[b_young.in_use_mask()][0].copy()
    k_m1 = b_mature.K[b_mature.in_use_mask()][0].copy()
    shift_young = float(np.linalg.norm(k_y1 - k_y0))
    shift_mature = float(np.linalg.norm(k_m1 - k_m0))

    # Verify R3 zero-pickle byte kill-and-restart bit-exact identity!
    raw_bytes = body.to_bytes()
    body_reborn = LivingMindS0Body.from_bytes(raw_bytes)
    r3_state_diff = body.max_abs_state_diff(body_reborn)
    q0 = body.query_recall(X[0])["y_out"]
    q1 = body_reborn.query_recall(X[0])["y_out"]
    r3_rollout_diff = float(np.max(np.abs(q0 - q1)))

    act = body.in_use_mask()
    k_norm_err = float(np.max(np.abs(np.linalg.norm(body.K[act], axis=1) - 1.0))) if np.any(act) else 0.0
    v_norm_err = float(np.max(np.abs(np.linalg.norm(body.V[act], axis=1) - 1.0))) if np.any(act) else 0.0
    st = body.audit_stats()
    cc_m = body.bank_coherence_capital()

    passed = bool(
        slots_clean
        and k_norm_err < 1e-12
        and v_norm_err < 1e-12
        and r3_state_diff == 0.0
        and r3_rollout_diff == 0.0
        and st["cc_monotone_violations"] == 0
        and st["pct_single_lit_races"] >= 0.90
        and m_norm_before > y_norm_before
        and shift_mature < shift_young
        and cc_m["pr"] > 1.0
    )
    _require(passed, f"Stage S0 body invariants failed: k_err={k_norm_err}, r3={r3_state_diff}/{r3_rollout_diff}, st={st}")
    return {
        "passed": passed,
        "extension_slots_clean": slots_clean,
        "max_unit_norm_err": float(f"{max(k_norm_err, v_norm_err):.3e}"),
        "r3_state_max_abs_diff": float(r3_state_diff),
        "r3_post_restart_rollout_diff": float(r3_rollout_diff),
        "r3_byte_len": int(len(raw_bytes)),
        "maturity_trace_norm_young": round(y_norm_before, 4),
        "maturity_trace_norm_mature": round(m_norm_before, 4),
        "maturity_shift_young": round(shift_young, 6),
        "maturity_shift_mature": round(shift_mature, 6),
        "pct_single_lit_races": float(st["pct_single_lit_races"]),
        "cc_monotone_violations": int(st["cc_monotone_violations"]),
        "bank_pr": round(float(cc_m["pr"]), 4),
    }


__all__ = [
    "BodyConfig",
    "LivingMindS0Body",
    "compute_bank_coherence_capital",
    "verify_all_stage_s0_body_invariants",
]

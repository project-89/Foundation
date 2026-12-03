"""
Stage S10-B2 (`d445_cured_temporal_and_homeostat_integration`) Benchmark Harness (`d445_probes.py`):
4 Pre-Registered Primary Confirmatory Rungs (`CTH-1..CTH-4`, Holm `m = 4`, `alpha = 0.05`),
6 Strictly Non-Duplicate Secondary Mechanistic Contrasts (`S1..S6`, Directional BH-FDR `m = 6`, `q = 0.05`),
and Exhaustive Locked Reproducible Dev Hyperparameter Grid Search (`run_dev_hyperparam_grid_search`).

Satisfies ALL 5 Mandatory Physical-Causality Laws:
  1. ZERO scripted arm/regime/drift branches in physics or plasticity updates (`CTH-4` executes
     one identical smooth ODE + Hebbian plasticity law across every arm, phase, and slot).
  2. Causal `SO(64)` wire kill-tests (`>= 25 pp` drop!) in BOTH `CTH-2` (`CommutingWire_I_Ablation`)
     AND `CTH-4` (`WireFrozen_Identity_Ablation`).
  3. Identical uniform `[-pi, pi]` initial oscillator phases across ALL 6 `CTH-3` cells and `CTH-4`
     initialization, with `(R_probe, nov)` emerging dynamically from the Kuramoto resonance-purity
     bifurcation and surviving the adversarial Phase-Swap Robustness Gate (`S4`).
  4. Strict equal-norm (`||x_t|| == 1.000000` on EVERY cue and distractor!) endogenous `C0`
     subspace-resonance gating in `CTH-1` and `CTH-2`, with `TrueEMA_WithBaseline` swept up to
     `rho = 1.0` (exact un-decayed sum) x wide `eta` x `{no_baseline, reward_baseline}`, plus
     explicit `NormPow8_EqualNorm_Null` proving zero norm shortcut.
  5. True `2x2` (`WorkingMemory x Credit`) factorial + true non-Abelian `S_3` 2-generator
     order sensitivity `(A,B)/(B,A)/(A,A)/(B,B)` in `CTH-2`, plus genuine full-episode reverse-mode
     `BPTT_Oracle_Ref` and `BPTT_2Hop_Oracle_Ref`.

Pure Python stdlib + NumPy ONLY (ZERO `scipy`, ZERO ML/autograd, ZERO `pickle`, ZERO bare `assert`s).
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
import hashlib
import json
import math
import os
from pathlib import Path
import sys
import time
from typing import Any, Sequence

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import numpy as np  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d445_body import (  # noqa: E402
    LivingMindS10B2Body,
    S10B2BodyConfig,
    apply_answer_homeostasis_cap,
    apply_satcap_hbar,
    boltzmann_probs,
    calibrate_unsupervised_1d_threshold,
    require,
    row_unit_normalize,
    sample_boltzmann_actions,
    select_homeo_point,
    smooth_damped_hbar_step,
    unit_vec,
    vec_norm,
    verify_s10b2_body_unit_checks,
)

DEV_SEEDS: list[int] = [44501, 44502, 44503, 44504, 44505]
FRESH_SEEDS: list[int] = list(range(44511, 44531))

# Exact closed-form two-sided 95% Student-t critical values t_{0.975, df} (ZERO scipy!)
STUDENT_T_975_BY_DF: dict[int, float] = {
    1: 12.706204736432095,
    2: 4.302652729911275,
    3: 3.182446305284263,
    4: 2.7764451051977987,
    5: 2.5705818366147395,
    6: 2.4469118487916806,
    7: 2.3646242510102993,
    8: 2.3060041350333704,
    9: 2.2621571627409915,
    10: 2.2281388519649385,
    11: 2.200985160082949,
    12: 2.1788128296634177,
    13: 2.1603686564610127,
    14: 2.1447866879169273,
    15: 2.131449545559323,
    16: 2.1199052992210112,
    17: 2.1098155778331806,
    18: 2.10092204024096,
    19: 2.093024054408263,
    20: 2.0859634472658364,
}

# 4 Pre-Registered Primary Confirmatory Contrasts (Holm-Bonferroni m = 4, alpha = 0.05)
PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("CTH_1_ResonanceCommitSlot_vs_BestBaseline_EqualNormCreditAcc", "CTH-1", "positive", "wilcoxon"),
    ("CTH_2_GatedWireGatedCredit_vs_Best2x2Baseline_NonAbelianAcc", "CTH-2", "positive", "wilcoxon"),
    ("CTH_3_EndogenousC4_vs_81ptBestStatic_UniformInitScaleTransfer", "CTH-3", "positive", "wilcoxon"),
    ("CTH_4_EndogenousMultiphase_vs_BestComparator_JointLifeScore", "CTH-4", "positive", "wilcoxon"),
)

# 6 Strictly Non-Duplicate Secondary Contrasts (Directional BH-FDR m = 6, q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_CTH1_NoisyResonanceOverlap_vs_TrueEMA_Lag32Acc", "CTH-1", "positive"),
    ("S2_CTH2_GatedWireGatedCredit_vs_GatedWireEMACredit_MatchedWM", "CTH-2", "positive"),
    ("S3_CTH2_GatedWireGatedCredit_vs_CommutingWireI_WireCausality", "CTH-2", "positive"),
    ("S4_CTH3_PhaseSwapRobustness_Endogenous_vs_BestStatic", "CTH-3", "positive"),
    ("S5_CTH3_WorstCellMinRegime_M256_ZeroRetuneTransfer", "CTH-3", "positive"),
    ("S6_CTH4_PhysicalThermalErosionProtection_Day1Ret_vs_AlwaysHot", "CTH-4", "positive"),
)


@dataclass(frozen=True)
class D445Config:
    """Task geometry and locked symmetric dev hyperparameter grids for Stage S10-B2 (`d445`)."""

    dim: int = 64
    d_outer: int = 16
    k_sub: int = 8

    # CTH-1: Equal-Norm (||x_t|| == 1.0) Resonance-Gated Delayed Consequence Credit
    cth1_n_classes: int = 4
    cth1_pre_dist: int = 8
    cth1_lags: tuple[int, ...] = (8, 16, 32)
    cth1_n_train_batches: int = 5
    cth1_batch_size: int = 20          # 100 episodes/lag
    cth1_n_test_episodes: int = 120    # 120 held-out test episodes/lag
    cth1_n_test_grid: int = 80         # Crisp test episodes during dev grid search
    cth1_cue_in_noise: float = 0.80
    cth1_cue_out_ratio: float = 0.36
    cth1_cue_out_std: float = 0.07
    cth1_dist_in_ratio: float = 0.38
    cth1_dist_in_std: float = 0.10
    # CTH-1 Noisy Resonance-Overlap Stress Test (S1, L = 32, STRICTLY ||x_t|| == 1.0!): F1 ~0.82-0.88
    cth1_noisy_cue_out_ratio: float = 0.56
    cth1_noisy_cue_out_std: float = 0.08
    cth1_noisy_dist_in_ratio: float = 0.48
    cth1_noisy_dist_in_std: float = 0.10
    # CTH-1 Dev Grids (including exact rho = 1.0 un-decayed sum AND reward baseline!)
    cth1_ema_rhos: tuple[float, ...] = (0.50, 0.80, 0.90, 0.95, 0.98, 0.995, 0.999, 1.0)
    cth1_ema_etas: tuple[float, ...] = (8.0, 32.0, 128.0, 450.0, 1500.0)
    cth1_normpow8_rhos: tuple[float, ...] = (0.995, 1.0)
    cth1_normpow8_etas: tuple[float, ...] = (32.0, 128.0, 450.0)
    cth1_grid_etas: tuple[float, ...] = (4.0, 16.0, 64.0, 220.0, 600.0)

    # CTH-2: Equal-Norm (||x_t|| == 1.0) 2x2 Factorial + Non-Abelian S_3 2-Hop Delayed Credit
    cth2_n_classes: int = 4            # (A,B)->0, (B,A)->1, (A,A)->2, (B,B)->3
    cth2_pre_dist: int = 4
    cth2_mid_dist: int = 6
    cth2_post_dist: int = 12           # T_ep = 24
    cth2_n_train_batches: int = 6
    cth2_batch_size: int = 20          # 120 episodes
    cth2_n_test_episodes: int = 160
    cth2_n_test_grid: int = 100
    cth2_cue_in_noise: float = 0.34
    cth2_cue_out_ratio: float = 0.32
    cth2_cue_out_std: float = 0.06
    cth2_dist_in_ratio: float = 0.36
    cth2_dist_in_std: float = 0.09
    # CTH-2 Dev Grids (GatedWire_EMACredit swept to rho = 1.0 x wide eta x baseline!)
    cth2_ema_rho_e: tuple[float, ...] = (0.50, 0.80, 0.90, 0.95, 0.98, 0.995, 0.999, 1.0)
    cth2_ema_etas: tuple[float, ...] = (4.0, 16.0, 64.0, 250.0, 1000.0)
    cth2_emawm_rho_s: tuple[float, ...] = (0.50, 0.72, 0.86, 0.94, 0.98)
    cth2_grid_etas: tuple[float, ...] = (4.0, 16.0, 64.0, 220.0)

    # CTH-3: 2x3 Factorial Occupancy x Regime (IDENTICAL Uniform [-pi, pi] Phases!) + M=64->256 + Phase-Swap
    cth3_occupancies: tuple[float, ...] = (0.25, 0.75)
    cth3_regimes: tuple[str, ...] = ("Cold_Consolidation", "Critical_Recall", "Hot_Exploration")
    cth3_m_dev: int = 64
    cth3_m_transfer: int = 256
    cth3_trials_per_cell: int = 20
    cth3_trials_per_cell_grid: int = 12
    cth3_trials_phase_swap: int = 16
    cth3_cold_echo_scale: float = 0.28
    cth3_cold_cue_noise: float = 0.08
    cth3_crit_rival_cos: float = 0.56
    cth3_crit_probe_rival_base: float = 0.58
    cth3_crit_probe_rival_amp: float = 0.16
    cth3_crit_main_rival_mix: float = 0.22
    cth3_crit_cue_noise: float = 0.14
    # Exhaustive 9 x 9 = 81-point 2D (T, h_bar) static grid (T=0.0 is physical absolute zero!)
    cth3_grid_T: tuple[float, ...] = (0.0, 0.02, 0.06, 0.14, 0.26, 0.40, 0.56, 0.72, 0.90)
    cth3_grid_hbar: tuple[float, ...] = (0.08, 0.18, 0.28, 0.40, 0.52, 0.64, 0.74, 0.84, 0.94)

    # CTH-4: 100% Physical Non-Destructive Multiphase Life + Live SO(64) Wire + Scored Day-2 Writes
    cth4_m_bank: int = 48
    cth4_n_day1: int = 12
    cth4_cycles: int = 2
    cth4_trials_per_phase: int = 8     # 8 phases x 8 trials = 64 trials; 2 Hot phases = 16 Day-2 concepts!
    cth4_imm_seed_norm: float = 0.04
    cth4_day2_cos_thresh: float = 0.75
    cth4_day1_eval_repeats: int = 2


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> bool:
    if seed in DEV_SEEDS:
        return False
    if seed in FRESH_SEEDS:
        return True
    raise ValueError(f"Unregistered seed {seed}: must belong to DEV_SEEDS or FRESH_SEEDS!")


def _add_unit_noise(v: np.ndarray, sigma: float, rng: np.random.Generator) -> np.ndarray:
    vu = unit_vec(v)
    if sigma <= 0.0:
        return vu
    u = unit_vec(rng.standard_normal(len(vu)))
    return unit_vec(vu + float(sigma) * u)


def _add_unit_noise_batch(v: np.ndarray, n_steps: int, sigma: float, rng: np.random.Generator) -> np.ndarray:
    vu = unit_vec(v)
    if sigma <= 0.0:
        return np.repeat(vu[None, :], int(n_steps), axis=0)
    u = row_unit_normalize(rng.standard_normal((int(n_steps), len(vu))))
    return row_unit_normalize(vu[None, :] + float(sigma) * u)


def _calibrate_c0_theta_unsupervised_on_dev(
    dev_seeds: list[int],
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
) -> float:
    """
    100% UNSUPERVISED 1D 2-means calibration of `C0` resonator threshold `theta_res` on pooled
    UNLABELED equal-norm sensory stream amplitudes `||r*(x_t)||` across `DEV_SEEDS`!
    ZERO cue/distractor labels are used!
    """
    amp_pool: list[np.ndarray] = []
    n_train = cfg.cth1_n_train_batches * cfg.cth1_batch_size
    for sd in dev_seeds:
        rng_init = _make_rng(sd, 100, 0)
        body = LivingMindS10B2Body(bcfg, y_dim=cfg.cth1_n_classes, rng=rng_init)
        protos = body.U_sens[: cfg.cth1_n_classes, :].copy()
        rng_ds = _make_rng(sd, 101, 0)
        x_tr, _, _ = _generate_cth1_equal_norm_stream(
            protos, body.U_sens, body.U_orth, n_train, cfg.cth1_pre_dist, cfg.cth1_lags[0],
            cfg.cth1_cue_in_noise, cfg.cth1_cue_out_ratio, cfg.cth1_cue_out_std,
            cfg.cth1_dist_in_ratio, cfg.cth1_dist_in_std, rng_ds,
        )
        _, amps = body.settle_c0_resonator(x_tr.reshape(-1, cfg.dim))
        amp_pool.append(amps)
    pooled = np.concatenate(amp_pool, axis=0)
    return round(float(calibrate_unsupervised_1d_threshold(pooled)), 6)


def _canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


# =============================================================================
# RUNG CTH-1 (TEMPORAL-1/2): Equal-Norm (||x_t|| == 1.0) Resonance-Gated Credit
# =============================================================================
def _generate_cth1_equal_norm_stream(
    protos: np.ndarray,
    u_sens: np.ndarray,
    u_orth: np.ndarray,
    n_episodes: int,
    pre_dist: int,
    post_dist: int,
    cue_in_noise: float,
    cue_out_ratio: float,
    cue_out_std: float,
    dist_in_ratio: float,
    dist_in_std: float,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, float]:
    """
    Generate shared 64-D Ear sequences `X_seq (n_episodes, T_ep, 64)` where EVERY SINGLE TICK
    (every pre-distractor, every commit cue at `t = pre_dist`, every post-distractor) is
    STRICTLY unit-normalized `||x_t||_2 == 1.000000` (ZERO norm advantage for cues!).
    Returns `(x_seq, lbls, max_unit_norm_err)`.
    """
    k_cls, _ = protos.shape
    k_sub = u_sens.shape[0]
    d_orth = u_orth.shape[0]
    t_ep = int(pre_dist) + 1 + int(post_dist)

    lbls = np.tile(np.arange(k_cls, dtype=np.int64), (n_episodes + k_cls - 1) // k_cls)[:n_episodes]
    for start in range(0, n_episodes, 20):
        end = min(start + 20, n_episodes)
        lbls[start:end] = lbls[start:end][rng.permutation(end - start)]

    # Equal-norm background distractors: isotropic random directions with modest sensory-manifold projection
    c_in = row_unit_normalize(rng.standard_normal((n_episodes, t_ep, k_sub)))
    c_out = row_unit_normalize(rng.standard_normal((n_episodes, t_ep, d_orth)))
    r_in = np.clip(rng.normal(float(dist_in_ratio), float(dist_in_std), size=(n_episodes, t_ep, 1)), 0.05, 0.96)
    r_out = np.sqrt(np.maximum(1.0 - r_in * r_in, 0.0))
    x_seq = row_unit_normalize(r_in * (c_in @ u_sens) + r_out * (c_out @ u_orth))

    # Equal-norm commit cues at t = pre_dist (aligned with sensory manifold U_sens, ||x_cue|| == 1.0!)
    v_in = row_unit_normalize(rng.standard_normal((n_episodes, k_sub))) @ u_sens
    v_out = row_unit_normalize(rng.standard_normal((n_episodes, d_orth))) @ u_orth
    cue_in_dir = row_unit_normalize(protos[lbls] + float(cue_in_noise) * v_in)
    c_r_out = np.clip(rng.normal(float(cue_out_ratio), float(cue_out_std), size=(n_episodes, 1)), 0.05, 0.95)
    c_r_in = np.sqrt(np.maximum(1.0 - c_r_out * c_r_out, 0.0))
    x_seq[:, int(pre_dist), :] = row_unit_normalize(c_r_in * cue_in_dir + c_r_out * v_out)

    norms = np.sqrt(np.sum(x_seq * x_seq, axis=-1))
    max_norm_err = float(np.max(np.abs(norms - 1.0)))
    return x_seq, lbls, max_norm_err


def _run_cth1_arm_single_lag(
    base_body: LivingMindS10B2Body,
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    *,
    arm: str,
    eta: float,
    rho: float,
    use_baseline: bool,
    theta_res: float,
    pre_dist: int,
    batch_size: int,
    rng: np.random.Generator,
) -> dict[str, float]:
    """
    Train and evaluate one `CTH-1` arm on lag `L` with strictly equal-norm inputs `||x_t|| == 1.0`,
    action emitted at `t = pre_dist`, and delayed scalar consequence `r_L in {+1, -1}` ONLY at `t = T_ep - 1`.
    """
    bcfg = base_body.cfg
    body = base_body.clone()

    n_ep, t_ep, _ = x_train.shape
    t_cue = int(pre_dist)
    gamma = float(bcfg.commit_elig_gamma)
    wd = float(bcfg.ep_weight_decay)
    carry = float(bcfg.ep_tick_carry)

    tp_gate = 0.0
    fp_gate = 0.0
    fn_gate = 0.0

    for b_start in range(0, n_ep, batch_size):
        xb = x_train[b_start : b_start + batch_size]
        yb = y_train[b_start : b_start + batch_size]
        bsz = xb.shape[0]
        e_trace = np.zeros((bsz, body.h_dim, body.in_dim), dtype=np.float64)
        e_norm_den = np.zeros(bsz, dtype=np.float64)
        e_null = np.zeros(bsz, dtype=np.float64)
        h_carry = np.zeros((bsz, body.h_dim), dtype=np.float64)
        y_carry = np.zeros((bsz, body.y_dim), dtype=np.float64)
        a_decision = np.zeros(bsz, dtype=np.int64)
        p_decision = np.zeros((bsz, body.y_dim), dtype=np.float64)

        ep_tapes: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]] = []

        for t in range(t_ep):
            xt = xb[:, t, :]
            if arm == "BPTT_Oracle_Ref":
                h_carry, y_carry, tick_tape = body.settle_ep_batch_with_tape(
                    xt, h_init=carry * h_carry, y_init=carry * y_carry
                )
                ep_tapes.append((xt, tick_tape))
                probs = boltzmann_probs(y_carry, bcfg.ep_act_temp)
                acts = sample_boltzmann_actions(probs, rng)
                if t == t_cue:
                    a_decision = acts
                    p_decision = probs
                continue

            h_carry, y_carry, acts, phi_t, _ = body.compute_local_ep_eligibility_batch(
                xt, rng, h_init=carry * h_carry, y_init=carry * y_carry
            )
            if t == t_cue:
                a_decision = acts

            if arm in ("CommitSlot_ResonanceGated_EP", "CommitSlot_NoisyOverlap", "ShuffledOutcome_Null"):
                g_t, _, _ = body.endogenous_resonance_gate(xt, theta_res=theta_res)
                fired = g_t >= 0.5
                if t == t_cue:
                    tp_gate += float(np.sum(fired))
                    fn_gate += float(np.sum(~fired))
                else:
                    fp_gate += float(np.sum(fired))
                g3 = g_t[:, None, None]
                e_trace = (1.0 - g3) * gamma * e_trace + g3 * phi_t
            elif arm == "TrueEMA_WithBaseline_DevGridWinner":
                if float(rho) >= 1.0:
                    e_trace = e_trace + phi_t
                else:
                    e_trace = float(rho) * e_trace + (1.0 - float(rho)) * phi_t
            elif arm == "NormPow8_EqualNorm_Null":
                # Opus d443 norm-salience attack: w_t = ||x_t||_2^8 (equals 1.0 identically at equal norm!)
                w_pow8 = np.sum(xt * xt, axis=1) ** 4
                if float(rho) >= 1.0:
                    e_trace = e_trace + w_pow8[:, None, None] * phi_t
                    e_norm_den = e_norm_den + w_pow8
                else:
                    e_trace = float(rho) * e_trace + w_pow8[:, None, None] * phi_t
                    e_norm_den = float(rho) * e_norm_den + w_pow8
            elif arm == "OneStep_Elig_Null":
                e_trace = phi_t
            elif arm == "NullBroadcast_GlobalScalar":
                g_t, _, _ = body.endogenous_resonance_gate(xt, theta_res=theta_res)
                s_global = np.mean(phi_t, axis=(1, 2))
                e_null = (1.0 - g_t) * gamma * e_null + g_t * s_global
            else:
                raise ValueError(f"Unknown CTH-1 arm: {arm}")

        # Delayed scalar consequence r_L in {+1, -1} arrives ONLY at t = T_ep - 1!
        r_l = np.where(a_decision == yb, 1.0, -1.0)
        if arm == "ShuffledOutcome_Null":
            r_l = r_l[rng.permutation(bsz)]
        if use_baseline:
            r_l = r_l - float(np.mean(r_l))

        if arm == "BPTT_Oracle_Ref":
            # Genuine FULL-EPISODE reverse-mode BPTT from t = T_ep - 1 back through t = 0!
            one_hot = np.zeros((bsz, body.y_dim), dtype=np.float64)
            one_hot[np.arange(bsz), a_decision] = 1.0
            u_c = (one_hot - p_decision) / max(float(bcfg.ep_act_temp), 1e-6)
            g_bptt = body.bptt_full_episode_grad_w_ear(ep_tapes, t_decision=t_cue, d_obj_dy_dec=u_c)
            grad_w = np.mean(r_l[:, None, None] * g_bptt, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "TrueEMA_WithBaseline_DevGridWinner":
            if float(rho) >= 1.0:
                e_hat = e_trace / float(t_ep)
            else:
                z_ema = max(1.0 - (float(rho) ** float(t_ep)), 1e-12)
                e_hat = e_trace / z_ema
            grad_w = np.mean(r_l[:, None, None] * e_hat, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "NormPow8_EqualNorm_Null":
            e_hat = e_trace / np.maximum(e_norm_den[:, None, None], 1e-12)
            grad_w = np.mean(r_l[:, None, None] * e_hat, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "NullBroadcast_GlobalScalar":
            scalar_upd = float(np.mean(r_l * e_null))
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * scalar_upd
        else:
            grad_w = np.mean(r_l[:, None, None] * e_trace, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w

        body.W_ear = apply_answer_homeostasis_cap(body.W_ear, 2.0)

    # Held-out test evaluation running the online pre-distractor + cue stream with carry-over!
    n_te = x_test.shape[0]
    h_te = np.zeros((n_te, body.h_dim), dtype=np.float64)
    y_te = np.zeros((n_te, body.y_dim), dtype=np.float64)
    for t in range(t_cue + 1):
        h_te, y_te = body.settle_ep_batch(
            x_test[:, t, :],
            n_steps=bcfg.ep_train_settle_steps + (8 if t == t_cue else 0),
            h_init=carry * h_te,
            y_init=carry * y_te,
        )
    preds = np.argmax(y_te, axis=1)
    test_acc = float(np.mean(preds == y_test))

    prec = tp_gate / max(tp_gate + fp_gate, 1.0)
    rec = tp_gate / max(tp_gate + fn_gate, 1.0)
    f1 = 2.0 * prec * rec / max(prec + rec, 1e-12)
    return {
        "test_acc": test_acc,
        "gate_precision": float(prec),
        "gate_recall": float(rec),
        "gate_f1": float(f1),
    }


def evaluate_cth1_seed(
    seed: int,
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
    hp_cth1: dict[str, Any],
) -> dict[str, Any]:
    rng_init = _make_rng(seed, 100, 0)
    base_body = LivingMindS10B2Body(bcfg, y_dim=cfg.cth1_n_classes, rng=rng_init)
    protos = base_body.U_sens[: cfg.cth1_n_classes, :].copy()

    n_train = cfg.cth1_n_train_batches * cfg.cth1_batch_size
    lag_streams: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = {}
    max_unit_norm_err = 0.0
    for lag_idx, lag in enumerate(cfg.cth1_lags):
        rng_ds = _make_rng(seed, 101, lag_idx)
        x_tr, y_tr, e1 = _generate_cth1_equal_norm_stream(
            protos, base_body.U_sens, base_body.U_orth, n_train, cfg.cth1_pre_dist, lag,
            cfg.cth1_cue_in_noise, cfg.cth1_cue_out_ratio, cfg.cth1_cue_out_std,
            cfg.cth1_dist_in_ratio, cfg.cth1_dist_in_std, rng_ds,
        )
        x_te, y_te, e2 = _generate_cth1_equal_norm_stream(
            protos, base_body.U_sens, base_body.U_orth, cfg.cth1_n_test_episodes, cfg.cth1_pre_dist, lag,
            cfg.cth1_cue_in_noise, cfg.cth1_cue_out_ratio, cfg.cth1_cue_out_std,
            cfg.cth1_dist_in_ratio, cfg.cth1_dist_in_std, rng_ds,
        )
        max_unit_norm_err = max(max_unit_norm_err, e1, e2)
        lag_streams[lag] = (x_tr, y_tr, x_te, y_te)

    # Noisy resonance-overlap stress test stream at L = 32 (S1, STRICTLY ||x_t|| == 1.0!)
    rng_noisy = _make_rng(seed, 102, 32)
    x_tr_n, y_tr_n, e3 = _generate_cth1_equal_norm_stream(
        protos, base_body.U_sens, base_body.U_orth, n_train, cfg.cth1_pre_dist, 32,
        cfg.cth1_cue_in_noise, cfg.cth1_noisy_cue_out_ratio, cfg.cth1_noisy_cue_out_std,
        cfg.cth1_noisy_dist_in_ratio, cfg.cth1_noisy_dist_in_std, rng_noisy,
    )
    x_te_n, y_te_n, e4 = _generate_cth1_equal_norm_stream(
        protos, base_body.U_sens, base_body.U_orth, cfg.cth1_n_test_episodes, cfg.cth1_pre_dist, 32,
        cfg.cth1_cue_in_noise, cfg.cth1_noisy_cue_out_ratio, cfg.cth1_noisy_cue_out_std,
        cfg.cth1_noisy_dist_in_ratio, cfg.cth1_noisy_dist_in_std, rng_noisy,
    )
    max_unit_norm_err = max(max_unit_norm_err, e3, e4)

    theta_locked = float(hp_cth1["CommitSlot_ResonanceGated_EP"]["theta_res"])
    arm_names = (
        "CommitSlot_ResonanceGated_EP",
        "TrueEMA_WithBaseline_DevGridWinner",
        "NormPow8_EqualNorm_Null",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    )
    arms_out: dict[str, dict[str, float]] = {}
    for a_idx, aname in enumerate(arm_names):
        ap = hp_cth1[aname]
        eta_a = float(ap["eta"])
        rho_a = float(ap.get("rho", 0.0))
        base_a = bool(ap.get("use_baseline", False))
        lag_res: dict[int, dict[str, float]] = {}
        for lag_idx, lag in enumerate(cfg.cth1_lags):
            x_tr, y_tr, x_te, y_te = lag_streams[lag]
            rng_arm = _make_rng(seed, 110 + a_idx, lag_idx)
            lag_res[lag] = _run_cth1_arm_single_lag(
                base_body, x_tr, y_tr, x_te, y_te,
                arm=aname, eta=eta_a, rho=rho_a, use_baseline=base_a, theta_res=theta_locked,
                pre_dist=cfg.cth1_pre_dist, batch_size=cfg.cth1_batch_size, rng=rng_arm,
            )
        mean_acc = float(np.mean([lag_res[lg]["test_acc"] for lg in cfg.cth1_lags]))
        row_a = {
            "acc_L8": lag_res[8]["test_acc"],
            "acc_L16": lag_res[16]["test_acc"],
            "acc_L32": lag_res[32]["test_acc"],
            "mean_acc": mean_acc,
        }
        if aname == "CommitSlot_ResonanceGated_EP":
            row_a["gate_precision"] = float(np.mean([lag_res[lg]["gate_precision"] for lg in cfg.cth1_lags]))
            row_a["gate_recall"] = float(np.mean([lag_res[lg]["gate_recall"] for lg in cfg.cth1_lags]))
            row_a["gate_f1"] = float(np.mean([lag_res[lg]["gate_f1"] for lg in cfg.cth1_lags]))
        arms_out[aname] = row_a

    # S1: Matched noisy resonance-overlap stream at L = 32 (equal norm ||x_t|| == 1.0!)
    ng_res = _run_cth1_arm_single_lag(
        base_body, x_tr_n, y_tr_n, x_te_n, y_te_n,
        arm="CommitSlot_NoisyOverlap",
        eta=float(hp_cth1["CommitSlot_ResonanceGated_EP"]["eta"]),
        rho=0.0,
        use_baseline=False,
        theta_res=theta_locked,
        pre_dist=cfg.cth1_pre_dist,
        batch_size=cfg.cth1_batch_size,
        rng=_make_rng(seed, 120, 32),
    )
    ema_hp = hp_cth1["TrueEMA_WithBaseline_DevGridWinner"]
    ng_ema_res = _run_cth1_arm_single_lag(
        base_body, x_tr_n, y_tr_n, x_te_n, y_te_n,
        arm="TrueEMA_WithBaseline_DevGridWinner",
        eta=float(ema_hp["eta"]),
        rho=float(ema_hp["rho"]),
        use_baseline=bool(ema_hp["use_baseline"]),
        theta_res=theta_locked,
        pre_dist=cfg.cth1_pre_dist,
        batch_size=cfg.cth1_batch_size,
        rng=_make_rng(seed, 121, 32),
    )
    arms_out["CommitSlot_NoisyOverlap_L32"] = {
        "acc_L32": ng_res["test_acc"],
        "gate_precision": ng_res["gate_precision"],
        "gate_recall": ng_res["gate_recall"],
        "gate_f1": ng_res["gate_f1"],
    }
    arms_out["TrueEMA_NoisyOverlap_L32"] = {
        "acc_L32": ng_ema_res["test_acc"],
    }

    best_base_mean = max(
        arms_out["TrueEMA_WithBaseline_DevGridWinner"]["mean_acc"],
        arms_out["NormPow8_EqualNorm_Null"]["mean_acc"],
        arms_out["OneStep_Elig_Null"]["mean_acc"],
        arms_out["NullBroadcast_GlobalScalar"]["mean_acc"],
        arms_out["ShuffledOutcome_Null"]["mean_acc"],
    )
    return {
        "arms": arms_out,
        "max_unit_norm_err": float(max_unit_norm_err),
        "best_baseline_mean_acc": float(best_base_mean),
        "primary_diff": float(arms_out["CommitSlot_ResonanceGated_EP"]["mean_acc"] - best_base_mean),
        "s1_noisy_overlap_l32_diff": float(
            arms_out["CommitSlot_NoisyOverlap_L32"]["acc_L32"] - arms_out["TrueEMA_NoisyOverlap_L32"]["acc_L32"]
        ),
    }


# =============================================================================
# RUNG CTH-2 (TEMPORAL-3): 2x2 Factorial & Non-Abelian S_3 2-Hop Delayed Credit
# =============================================================================
def _generate_cth2_equal_norm_stream(
    p_a: np.ndarray,
    p_b: np.ndarray,
    u_sens: np.ndarray,
    u_orth: np.ndarray,
    n_episodes: int,
    cfg: D445Config,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, float]:
    """
    Generate equal-norm (`||x_t|| == 1.000000`) 2-hop non-Abelian `S_3` sequence episodes:
      `pre_dist = 4` -> `Cue_1 in {A, B}` -> `mid_dist = 6` -> `Cue_2 in {A, B}` -> `post_dist = 12` -> `r_23`.
    Target action depends on EXACT temporal order:
      `(A, B) -> 0`, `(B, A) -> 1`, `(A, A) -> 2`, `(B, B) -> 3`.
    """
    k_sub = u_sens.shape[0]
    d_orth = u_orth.shape[0]
    t_ep = cfg.cth2_pre_dist + 1 + cfg.cth2_mid_dist + 1 + cfg.cth2_post_dist
    t_c1 = cfg.cth2_pre_dist
    t_c2 = cfg.cth2_pre_dist + 1 + cfg.cth2_mid_dist

    pair_map = ((0, 1), (1, 0), (0, 0), (1, 1))
    lbls = np.tile(np.arange(4, dtype=np.int64), (n_episodes + 3) // 4)[:n_episodes]
    for start in range(0, n_episodes, 20):
        end = min(start + 20, n_episodes)
        lbls[start:end] = lbls[start:end][rng.permutation(end - start)]
    c1_idx = np.array([pair_map[int(y)][0] for y in lbls], dtype=np.int64)
    c2_idx = np.array([pair_map[int(y)][1] for y in lbls], dtype=np.int64)
    cues = np.stack([p_a, p_b], axis=0)

    c_in = row_unit_normalize(rng.standard_normal((n_episodes, t_ep, k_sub)))
    c_out = row_unit_normalize(rng.standard_normal((n_episodes, t_ep, d_orth)))
    r_in = np.clip(rng.normal(cfg.cth2_dist_in_ratio, cfg.cth2_dist_in_std, size=(n_episodes, t_ep, 1)), 0.05, 0.90)
    r_out = np.sqrt(np.maximum(1.0 - r_in * r_in, 0.0))
    x_seq = row_unit_normalize(r_in * (c_in @ u_sens) + r_out * (c_out @ u_orth))

    for t_pos, idx_arr in ((t_c1, c1_idx), (t_c2, c2_idx)):
        v_in = row_unit_normalize(rng.standard_normal((n_episodes, k_sub))) @ u_sens
        v_out = row_unit_normalize(rng.standard_normal((n_episodes, d_orth))) @ u_orth
        c_dir = row_unit_normalize(cues[idx_arr] + float(cfg.cth2_cue_in_noise) * v_in)
        co = np.clip(rng.normal(cfg.cth2_cue_out_ratio, cfg.cth2_cue_out_std, size=(n_episodes, 1)), 0.05, 0.85)
        ci = np.sqrt(np.maximum(1.0 - co * co, 0.0))
        x_seq[:, t_pos, :] = row_unit_normalize(ci * c_dir + co * v_out)

    norms = np.sqrt(np.sum(x_seq * x_seq, axis=-1))
    max_norm_err = float(np.max(np.abs(norms - 1.0)))
    return x_seq, lbls, max_norm_err


def _run_cth2_arm(
    base_body: LivingMindS10B2Body,
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    *,
    arm: str,
    eta: float,
    rho_s: float,
    rho_e: float,
    use_baseline: bool,
    theta_res: float,
    cfg: D445Config,
    rng: np.random.Generator,
) -> dict[str, float]:
    """
    Execute one `CTH-2` arm in the explicit `2x2` (`WorkingMemory x Credit`) factorial +
    non-Abelian `SO(64)` wire causality controls + genuine full-episode reverse-mode BPTT.
    """
    bcfg = base_body.cfg
    body = base_body.clone()

    if arm == "CommutingWire_I_Ablation":
        body.wire.set_mode("identity")
    elif arm == "AbelianNonIdWire_Diag":
        body.wire.set_mode("abelian")
    else:
        body.wire.set_mode("nonabelian")

    n_ep, t_ep, _ = x_train.shape
    t_c1 = cfg.cth2_pre_dist
    t_c2 = cfg.cth2_pre_dist + 1 + cfg.cth2_mid_dist
    gamma = float(bcfg.commit_elig_gamma)
    wd = float(bcfg.ep_weight_decay)
    carry = float(bcfg.ep_tick_carry)
    bsz_cfg = cfg.cth2_batch_size

    w1_tp = 0.0
    w1_fp = 0.0
    w2_tp = 0.0
    w2_fp = 0.0
    max_outer_drift = 0.0

    for b_start in range(0, n_ep, bsz_cfg):
        xb = x_train[b_start : b_start + bsz_cfg]
        yb = y_train[b_start : b_start + bsz_cfg]
        bsz = xb.shape[0]

        z_work = np.tile(body.z_work_init[None, :], (bsz, 1))
        outer_init = z_work[:, : bcfg.d_outer].copy()
        s_ema = np.zeros((bsz, bcfg.dim), dtype=np.float64)
        cue_cnt = np.zeros(bsz, dtype=np.float64)
        e_trace = np.zeros((bsz, body.h_dim, body.in_dim), dtype=np.float64)
        h_carry = np.zeros((bsz, body.h_dim), dtype=np.float64)
        y_carry = np.zeros((bsz, body.y_dim), dtype=np.float64)
        a_decision = np.zeros(bsz, dtype=np.int64)
        p_decision = np.zeros((bsz, body.y_dim), dtype=np.float64)
        ep_tapes: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]] = []

        for t in range(t_ep):
            xt = xb[:, t, :]
            g_t, r_star, _ = body.endogenous_resonance_gate(xt, theta_res=theta_res)
            occ_t = body.endogenous_cue_counter_gate(cue_cnt)
            w1_t = g_t * (1.0 - occ_t)
            w2_t = g_t * occ_t
            cue_cnt = cue_cnt + g_t

            if arm == "GatedWire_GatedCredit":
                if t == t_c1:
                    w1_tp += float(np.sum(w1_t >= 0.5))
                else:
                    w1_fp += float(np.sum(w1_t >= 0.5))
                if t == t_c2:
                    w2_tp += float(np.sum(w2_t >= 0.5))
                else:
                    w2_fp += float(np.sum(w2_t >= 0.5))

            if arm in (
                "GatedWire_GatedCredit",
                "GatedWire_EMACredit",
                "CommutingWire_I_Ablation",
                "AbelianNonIdWire_Diag",
                "BPTT_2Hop_Oracle_Ref",
            ):
                # Causal SO(64) working-state transport (strictly read into W_ear with ZERO x_t bypass!)
                z_work = body.wire.transport_resonator_batch(z_work, g_t[:, None] * r_star)
                drift = float(np.max(np.abs(z_work[:, : bcfg.d_outer] - outer_init)))
                if drift > max_outer_drift:
                    max_outer_drift = drift
                z_ear = z_work
            elif arm == "EMAWM_GatedCredit":
                # Un-gated convex EMA working memory, matched gated credit!
                s_ema = float(rho_s) * s_ema + (1.0 - float(rho_s)) * xt
                z_ear = 1.35 * s_ema
            elif arm == "OneStep_Elig_Null":
                z_ear = xt
            else:
                raise ValueError(f"Unknown CTH-2 arm: {arm}")

            if arm == "BPTT_2Hop_Oracle_Ref":
                h_carry, y_carry, tick_tape = body.settle_ep_batch_with_tape(
                    z_ear, h_init=carry * h_carry, y_init=carry * y_carry
                )
                ep_tapes.append((z_ear, tick_tape))
                probs = boltzmann_probs(y_carry, bcfg.ep_act_temp)
                acts = sample_boltzmann_actions(probs, rng)
                if t == t_c2:
                    a_decision = acts
                    p_decision = probs
                continue

            h_carry, y_carry, acts, phi_t, _ = body.compute_local_ep_eligibility_batch(
                z_ear, rng, h_init=carry * h_carry, y_init=carry * y_carry
            )
            if t == t_c2:
                a_decision = acts

            if arm in ("GatedWire_GatedCredit", "EMAWM_GatedCredit", "CommutingWire_I_Ablation", "AbelianNonIdWire_Diag"):
                w2_3 = w2_t[:, None, None]
                e_trace = (1.0 - w2_3) * gamma * e_trace + w2_3 * phi_t
            elif arm == "GatedWire_EMACredit":
                if float(rho_e) >= 1.0:
                    e_trace = e_trace + phi_t
                else:
                    e_trace = float(rho_e) * e_trace + (1.0 - float(rho_e)) * phi_t
            elif arm == "OneStep_Elig_Null":
                e_trace = phi_t

        # Delayed scalar reward arrives ONLY at t = T_ep - 1 (after 12 post-distractors!)
        r_l = np.where(a_decision == yb, 1.0, -1.0)
        if use_baseline:
            r_l = r_l - float(np.mean(r_l))

        if arm == "BPTT_2Hop_Oracle_Ref":
            one_hot = np.zeros((bsz, body.y_dim), dtype=np.float64)
            one_hot[np.arange(bsz), a_decision] = 1.0
            u_c2 = (one_hot - p_decision) / max(float(bcfg.ep_act_temp), 1e-6)
            g_bptt = body.bptt_full_episode_grad_w_ear(ep_tapes, t_decision=t_c2, d_obj_dy_dec=u_c2)
            grad_w = np.mean(r_l[:, None, None] * g_bptt, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "GatedWire_EMACredit":
            if float(rho_e) >= 1.0:
                e_hat = e_trace / float(t_ep)
            else:
                z_e = max(1.0 - (float(rho_e) ** float(t_ep)), 1e-12)
                e_hat = e_trace / z_e
            grad_w = np.mean(r_l[:, None, None] * e_hat, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        else:
            grad_w = np.mean(r_l[:, None, None] * e_trace, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w

        # Symmetric AnswerHomeostasis cap across ALL CTH-2 arms (curing d443 Neon m4!)
        body.W_ear = apply_answer_homeostasis_cap(body.W_ear, 2.0)

    # Held-out test evaluation through the EXACT SAME full online episode stream!
    n_te = x_test.shape[0]
    z_te = np.tile(body.z_work_init[None, :], (n_te, 1))
    s_ema_te = np.zeros((n_te, bcfg.dim), dtype=np.float64)
    h_te = np.zeros((n_te, body.h_dim), dtype=np.float64)
    y_te = np.zeros((n_te, body.y_dim), dtype=np.float64)

    for t in range(t_c2 + 1):
        xt = x_test[:, t, :]
        g_t, r_star, _ = body.endogenous_resonance_gate(xt, theta_res=theta_res)
        if arm in (
            "GatedWire_GatedCredit",
            "GatedWire_EMACredit",
            "CommutingWire_I_Ablation",
            "AbelianNonIdWire_Diag",
            "BPTT_2Hop_Oracle_Ref",
        ):
            z_te = body.wire.transport_resonator_batch(z_te, g_t[:, None] * r_star)
            z_ear = z_te
        elif arm == "EMAWM_GatedCredit":
            s_ema_te = float(rho_s) * s_ema_te + (1.0 - float(rho_s)) * xt
            z_ear = 1.35 * s_ema_te
        else:
            z_ear = xt
        h_te, y_te = body.settle_ep_batch(
            z_ear,
            n_steps=bcfg.ep_train_settle_steps + (8 if t == t_c2 else 0),
            h_init=carry * h_te,
            y_init=carry * y_te,
        )

    preds = np.argmax(y_te, axis=1)
    test_acc = float(np.mean(preds == y_test))
    mask_ab = (y_test == 0) | (y_test == 1)
    ab_ba_acc = float(np.mean(preds[mask_ab] == y_test[mask_ab]))
    return {
        "test_acc": test_acc,
        "order_pair_ab_ba_acc": ab_ba_acc,
        "w1_recall": float(w1_tp / max(float(n_ep), 1.0)),
        "w1_precision": float(w1_tp / max(w1_tp + w1_fp, 1.0)),
        "w2_recall": float(w2_tp / max(float(n_ep), 1.0)),
        "w2_precision": float(w2_tp / max(w2_tp + w2_fp, 1.0)),
        "i_outer_max_drift": float(max_outer_drift),
    }


def evaluate_cth2_seed(
    seed: int,
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
    hp_cth1: dict[str, Any],
    hp_cth2: dict[str, Any],
) -> dict[str, Any]:
    rng_init = _make_rng(seed, 200, 0)
    base_body = LivingMindS10B2Body(bcfg, y_dim=cfg.cth2_n_classes, rng=rng_init)
    p_a = base_body.U_sens[0].copy()
    p_b = base_body.U_sens[1].copy()

    rng_ds = _make_rng(seed, 201, 0)
    n_train = cfg.cth2_n_train_batches * cfg.cth2_batch_size
    x_tr, y_tr, e1 = _generate_cth2_equal_norm_stream(p_a, p_b, base_body.U_sens, base_body.U_orth, n_train, cfg, rng_ds)
    x_te, y_te, e2 = _generate_cth2_equal_norm_stream(
        p_a, p_b, base_body.U_sens, base_body.U_orth, cfg.cth2_n_test_episodes, cfg, rng_ds
    )
    max_norm_err = max(e1, e2)
    theta_locked = float(hp_cth1["CommitSlot_ResonanceGated_EP"]["theta_res"])

    arm_names = (
        "GatedWire_GatedCredit",
        "GatedWire_EMACredit",
        "EMAWM_GatedCredit",
        "CommutingWire_I_Ablation",
        "OneStep_Elig_Null",
        "BPTT_2Hop_Oracle_Ref",
        "AbelianNonIdWire_Diag",
    )
    arms_out: dict[str, dict[str, float]] = {}
    for a_idx, aname in enumerate(arm_names):
        ap = hp_cth2[aname] if aname in hp_cth2 else hp_cth2["GatedWire_GatedCredit"]
        rng_arm = _make_rng(seed, 210 + a_idx, 0)
        arms_out[aname] = _run_cth2_arm(
            base_body, x_tr, y_tr, x_te, y_te,
            arm=aname,
            eta=float(ap.get("eta", 24.0)),
            rho_s=float(ap.get("rho_s", 0.0)),
            rho_e=float(ap.get("rho_e", 0.0)),
            use_baseline=bool(ap.get("use_baseline", False)),
            theta_res=theta_locked,
            cfg=cfg,
            rng=rng_arm,
        )

    best_base = max(
        arms_out["GatedWire_EMACredit"]["test_acc"],
        arms_out["EMAWM_GatedCredit"]["test_acc"],
        arms_out["CommutingWire_I_Ablation"]["test_acc"],
        arms_out["OneStep_Elig_Null"]["test_acc"],
    )
    full_acc = arms_out["GatedWire_GatedCredit"]["test_acc"]
    return {
        "arms": arms_out,
        "max_unit_norm_err": float(max_norm_err),
        "best_baseline_acc": float(best_base),
        "primary_diff": float(full_acc - best_base),
        "s2_matched_wm_credit_diff": float(full_acc - arms_out["GatedWire_EMACredit"]["test_acc"]),
        "s3_wire_causality_diff": float(full_acc - arms_out["CommutingWire_I_Ablation"]["test_acc"]),
        "pure_wm_matched_credit_diff": float(full_acc - arms_out["EMAWM_GatedCredit"]["test_acc"]),
    }


# =============================================================================
# RUNG CTH-3 (HOMEOSTAT-2): 2x3 Factorial With IDENTICAL Uniform Initial Phases
# =============================================================================
def _build_homeo_bank(
    m_tot: int,
    occ: float,
    rival_cos: float,
    dim: int,
    rng: np.random.Generator,
) -> tuple[np.ndarray, int, list[tuple[int, int]]]:
    n_occ = int(round(float(occ) * int(m_tot)))
    k_bank = np.zeros((int(m_tot), int(dim)), dtype=np.float64)
    n_pairs = min(n_occ // 2, 12)
    pairs: list[tuple[int, int]] = []
    sin_c = math.sqrt(max(1.0 - float(rival_cos) * float(rival_cos), 0.0))
    for p in range(n_pairs):
        i0 = 2 * p
        i1 = 2 * p + 1
        k0 = unit_vec(rng.standard_normal(dim))
        u_perp = rng.standard_normal(dim)
        u_perp = u_perp - float(np.dot(u_perp, k0)) * k0
        u_perp = unit_vec(u_perp)
        k1 = unit_vec(float(rival_cos) * k0 + sin_c * u_perp)
        k_bank[i0] = k0
        k_bank[i1] = k1
        pairs.append((i0, i1))
    for m in range(2 * n_pairs, n_occ):
        k_bank[m] = unit_vec(rng.standard_normal(dim))
    return k_bank, n_occ, pairs


def _prepare_cth3_trial(
    regime: str,
    m_tot: int,
    k_bank: np.ndarray,
    n_occ: int,
    pairs: list[tuple[int, int]],
    trial_idx: int,
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
    rng: np.random.Generator,
    *,
    swap_phases: bool = False,
) -> dict[str, Any]:
    """
    Construct a `CTH-3` trial.
    Under standard operation (`swap_phases = False`), EVERY SINGLE CELL (Cold, Crit, Hot x occ 0.25, 0.75)
    starts from IDENTICAL uniform `[-pi, pi]` random initial oscillator phases!
    Under the adversarial Phase-Swap Robustness Gate (`swap_phases = True`), `Critical_Recall` and
    `Hot_Exploration` are initialized with tightly synchronized `N(0, 0.16)` phases (`R_init ~ 0.99`)
    while `Cold_Consolidation` starts with uniform `[-pi, pi]` phases (`R_init ~ 0.12`).
    """
    dim = k_bank.shape[1]
    k_probe = int(bcfg.homeo_probe_steps)
    k_main = int(bcfg.homeo_main_steps)

    if not swap_phases:
        phases = rng.uniform(-math.pi, math.pi, size=m_tot)
    elif regime == "Cold_Consolidation":
        phases = rng.uniform(-math.pi, math.pi, size=m_tot)
    else:
        theta0 = float(rng.uniform(-math.pi, math.pi))
        phases = theta0 + rng.normal(0.0, 0.16, size=m_tot)

    if regime == "Cold_Consolidation":
        target_idx = int(trial_idx % n_occ)
        amps = np.full(m_tot, 0.03, dtype=np.float64)
        amps[target_idx] = 1.05
        base_dir = k_bank[target_idx]
        probe_stream = np.stack(
            [float(cfg.cth3_cold_echo_scale) * _add_unit_noise(base_dir, cfg.cth3_cold_cue_noise, rng) for _ in range(k_probe)],
            axis=0,
        )
        main_stream = np.stack(
            [float(cfg.cth3_cold_echo_scale) * _add_unit_noise(base_dir, cfg.cth3_cold_cue_noise, rng) for _ in range(k_main)],
            axis=0,
        )
        return {
            "amp": amps,
            "theta": phases,
            "probe_stream": probe_stream,
            "main_stream": main_stream,
            "target_idx": target_idx,
            "stale_idx": -1,
        }

    if regime == "Critical_Recall":
        p_a, p_b = pairs[int(trial_idx % len(pairs))]
        target_idx = p_a if (trial_idx % 2 == 0) else p_b
        rival_idx = p_b if target_idx == p_a else p_a
        amps = np.full(m_tot, 0.18, dtype=np.float64)
        # Dual-attractor ambiguous sensory stream during probe; noisy rival cue during main recall
        p_list: list[np.ndarray] = []
        for s in range(k_probe):
            w_riv = float(cfg.cth3_crit_probe_rival_base) + float(cfg.cth3_crit_probe_rival_amp) * math.sin(0.7 * float(s) + float(trial_idx))
            u_n = unit_vec(rng.standard_normal(dim))
            p_list.append(unit_vec(k_bank[target_idx] + w_riv * k_bank[rival_idx] + float(cfg.cth3_crit_cue_noise) * u_n))
        probe_stream = np.stack(p_list, axis=0)
        u_main = unit_vec(rng.standard_normal(dim))
        x_main = unit_vec(k_bank[target_idx] + float(cfg.cth3_crit_main_rival_mix) * k_bank[rival_idx] + float(cfg.cth3_crit_cue_noise) * u_main)
        main_stream = np.repeat(x_main[None, :], k_main, axis=0)
        return {
            "amp": amps,
            "theta": phases,
            "probe_stream": probe_stream,
            "main_stream": main_stream,
            "target_idx": target_idx,
            "stale_idx": -1,
        }

    if regime == "Hot_Exploration":
        stale_idx = int(trial_idx % n_occ)
        amps = np.full(m_tot, 0.03, dtype=np.float64)
        amps[stale_idx] = 1.05
        # Rapidly shifting novel stream during probe; novel cue during main window
        probe_stream = row_unit_normalize(rng.standard_normal((k_probe, dim)))
        x_m = unit_vec(rng.standard_normal(dim))
        main_stream = np.repeat(x_m[None, :], k_main, axis=0)
        return {
            "amp": amps,
            "theta": phases,
            "probe_stream": probe_stream,
            "main_stream": main_stream,
            "target_idx": -1,
            "stale_idx": stale_idx,
        }

    raise ValueError(f"Unknown regime: {regime}")


def _score_cth3_outcome(
    regime: str,
    out: dict[str, Any],
    n_occ: int,
    target_idx: int,
    stale_idx: int,
    bcfg: S10B2BodyConfig,
) -> float:
    occ_p = out["powers"][:n_occ]
    theta_lit = float(bcfg.homeo_theta_lit)
    if regime == "Cold_Consolidation":
        tgt_lit = bool(occ_p[target_idx] >= theta_lit)
        n_lit = int(np.sum(occ_p >= theta_lit))
        coh_ok = bool(out["coherence_R"] >= bcfg.homeo_cold_R_min)
        return 1.0 if (tgt_lit and n_lit == 1 and coh_ok) else 0.0
    if regime == "Critical_Recall":
        tgt_lit = bool(occ_p[target_idx] >= theta_lit)
        n_lit = int(np.sum(occ_p >= theta_lit))
        return 1.0 if (tgt_lit and n_lit == 1) else 0.0
    if regime == "Hot_Exploration":
        escaped = bool(occ_p[stale_idx] < theta_lit)
        explored = bool(out["explore_energy"] >= bcfg.homeo_hot_explore_min)
        return 1.0 if (escaped and explored) else 0.0
    raise ValueError(f"Unknown regime: {regime}")


def _eval_cth3_scale(
    seed: int,
    m_tot: int,
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
    hp_cth3: dict[str, Any],
    n_trials: int,
    *,
    swap_phases: bool = False,
) -> dict[str, Any]:
    stream_salt = 1000 if swap_phases else 0
    body = LivingMindS10B2Body(bcfg, y_dim=2, rng=_make_rng(seed, 300, m_tot))
    best_st = hp_cth3["BestStatic_DevGridWinner"]
    sel_params = hp_cth3["Endogenous_C4_Selector"]
    oracle_pts = sel_params["operating_points"]

    arm_cells: dict[str, dict[str, float]] = {
        "Endogenous_C4_Selector": {},
        "BestStatic_DevGridWinner": {},
        "OracleRegime_UpperBound": {},
    }
    obs_summary: dict[str, dict[str, float]] = {}
    correct_sel = 0
    total_sel = 0

    for occ_idx, occ in enumerate(cfg.cth3_occupancies):
        rng_bank = _make_rng(seed, 301 + m_tot, occ_idx)
        k_bank, n_occ, pairs = _build_homeo_bank(m_tot, occ, cfg.cth3_crit_rival_cos, cfg.dim, rng_bank)
        for reg_idx, regime in enumerate(cfg.cth3_regimes):
            cell_key = f"occ{int(round(occ * 100))}_{regime}"
            s_endo = 0.0
            s_stat = 0.0
            s_orac = 0.0
            r_init_vals: list[float] = []
            r_probe_vals: list[float] = []
            nov_probe_vals: list[float] = []
            for ti in range(n_trials):
                rng_t = _make_rng(seed, 310 + stream_salt + m_tot + 10 * occ_idx + reg_idx, ti)
                trial = _prepare_cth3_trial(
                    regime, m_tot, k_bank, n_occ, pairs, ti, cfg, bcfg, rng_t, swap_phases=swap_phases
                )
                r_init_vals.append(body.compute_phase_coherence(trial["theta"]))

                # Probe phase (strictly identical initial state -> (R_probe, nov_probe) emerges dynamically!)
                rng_probe = _make_rng(seed, 330 + stream_salt + m_tot + 10 * occ_idx + reg_idx, ti)
                r_p, nov_p, th_after_probe = body.sense_homeo_observables(
                    trial["amp"], trial["theta"], trial["probe_stream"], k_bank, n_occ, rng_probe
                )
                r_probe_vals.append(r_p)
                nov_probe_vals.append(nov_p)
                t_e, h_e, chosen_name = select_homeo_point(r_p, nov_p, sel_params)
                if chosen_name == regime:
                    correct_sel += 1
                total_sel += 1

                # Common Random Numbers (CRN) across all 3 arms on matched trials (cures d443 Neon m2!)
                crn_tag = 350 + stream_salt + m_tot + 10 * occ_idx + reg_idx
                out_e = body.run_homeo_oscillators(
                    trial["amp"], th_after_probe, trial["main_stream"], k_bank, n_occ,
                    T_noise=t_e, h_bar=h_e, rng=_make_rng(seed, crn_tag, ti),
                )
                s_endo += _score_cth3_outcome(regime, out_e, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)

                out_s = body.run_homeo_oscillators(
                    trial["amp"], th_after_probe, trial["main_stream"], k_bank, n_occ,
                    T_noise=float(best_st["T"]), h_bar=float(best_st["h_bar"]), rng=_make_rng(seed, crn_tag, ti),
                )
                s_stat += _score_cth3_outcome(regime, out_s, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)

                opt_r = oracle_pts[regime]
                out_o = body.run_homeo_oscillators(
                    trial["amp"], th_after_probe, trial["main_stream"], k_bank, n_occ,
                    T_noise=float(opt_r["T"]), h_bar=float(opt_r["h_bar"]), rng=_make_rng(seed, crn_tag, ti),
                )
                s_orac += _score_cth3_outcome(regime, out_o, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)

            arm_cells["Endogenous_C4_Selector"][cell_key] = s_endo / float(n_trials)
            arm_cells["BestStatic_DevGridWinner"][cell_key] = s_stat / float(n_trials)
            arm_cells["OracleRegime_UpperBound"][cell_key] = s_orac / float(n_trials)
            obs_summary[cell_key] = {
                "mean_R_init": float(np.mean(r_init_vals)),
                "mean_R_probe": float(np.mean(r_probe_vals)),
                "mean_nov_probe": float(np.mean(nov_probe_vals)),
            }

    arms_agg: dict[str, dict[str, float]] = {}
    for aname, cmap in arm_cells.items():
        vals_all = list(cmap.values())
        vals_25 = [v for k, v in cmap.items() if k.startswith("occ25_")]
        vals_75 = [v for k, v in cmap.items() if k.startswith("occ75_")]
        reg_means = {
            reg: float(np.mean([cmap[f"occ25_{reg}"], cmap[f"occ75_{reg}"]]))
            for reg in cfg.cth3_regimes
        }
        arms_agg[aname] = {
            "mean_6cells": float(np.mean(vals_all)),
            "occ25_mean": float(np.mean(vals_25)),
            "occ75_mean": float(np.mean(vals_75)),
            "min_6cells": float(min(vals_all)),
            "min_regime": float(min(reg_means.values())),
            "max_regime": float(max(reg_means.values())),
            "Cold_Consolidation": reg_means["Cold_Consolidation"],
            "Critical_Recall": reg_means["Critical_Recall"],
            "Hot_Exploration": reg_means["Hot_Exploration"],
            **cmap,
        }

    return {
        "M": int(m_tot),
        "swap_phases": bool(swap_phases),
        "arms": arms_agg,
        "selector_regime_acc": float(correct_sel / max(total_sel, 1)),
        "observables": obs_summary,
    }


def evaluate_cth3_seed(
    seed: int,
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
    hp_cth3: dict[str, Any],
) -> dict[str, Any]:
    r64 = _eval_cth3_scale(seed, cfg.cth3_m_dev, cfg, bcfg, hp_cth3, cfg.cth3_trials_per_cell, swap_phases=False)
    r256 = _eval_cth3_scale(seed, cfg.cth3_m_transfer, cfg, bcfg, hp_cth3, cfg.cth3_trials_per_cell, swap_phases=False)
    r_swap = _eval_cth3_scale(seed, cfg.cth3_m_dev, cfg, bcfg, hp_cth3, cfg.cth3_trials_phase_swap, swap_phases=True)

    e64 = r64["arms"]["Endogenous_C4_Selector"]
    s64 = r64["arms"]["BestStatic_DevGridWinner"]
    o64 = r64["arms"]["OracleRegime_UpperBound"]
    e256 = r256["arms"]["Endogenous_C4_Selector"]
    s256 = r256["arms"]["BestStatic_DevGridWinner"]
    o256 = r256["arms"]["OracleRegime_UpperBound"]
    esw = r_swap["arms"]["Endogenous_C4_Selector"]
    ssw = r_swap["arms"]["BestStatic_DevGridWinner"]

    endo_joint = 0.5 * (e64["mean_6cells"] + e256["mean_6cells"])
    stat_joint = 0.5 * (s64["mean_6cells"] + s256["mean_6cells"])
    orac_joint = 0.5 * (o64["mean_6cells"] + o256["mean_6cells"])

    max_r_init_m64 = max(v["mean_R_init"] for v in r64["observables"].values())
    max_r_init_m256 = max(v["mean_R_init"] for v in r256["observables"].values())

    arms_combined = {
        "Endogenous_C4_Selector": {
            "mean_M64": e64["mean_6cells"],
            "mean_M256": e256["mean_6cells"],
            "mean_joint": float(endo_joint),
            "occ25_joint": 0.5 * (e64["occ25_mean"] + e256["occ25_mean"]),
            "occ75_joint": 0.5 * (e64["occ75_mean"] + e256["occ75_mean"]),
            "min_6cells_M64": e64["min_6cells"],
            "min_6cells_M256": e256["min_6cells"],
            "phase_swap_mean_M64": esw["mean_6cells"],
            "phase_swap_crit_M64": esw["Critical_Recall"],
            "phase_swap_sel_acc": r_swap["selector_regime_acc"],
        },
        "BestStatic_DevGridWinner": {
            "mean_M64": s64["mean_6cells"],
            "mean_M256": s256["mean_6cells"],
            "mean_joint": float(stat_joint),
            "occ25_joint": 0.5 * (s64["occ25_mean"] + s256["occ25_mean"]),
            "occ75_joint": 0.5 * (s64["occ75_mean"] + s256["occ75_mean"]),
            "min_6cells_M64": s64["min_6cells"],
            "min_6cells_M256": s256["min_6cells"],
            "min_regime_M64": s64["min_regime"],
            "max_regime_M64": s64["max_regime"],
            "phase_swap_mean_M64": ssw["mean_6cells"],
        },
        "OracleRegime_UpperBound": {
            "mean_M64": o64["mean_6cells"],
            "mean_M256": o256["mean_6cells"],
            "mean_joint": float(orac_joint),
            "occ25_joint": 0.5 * (o64["occ25_mean"] + o256["occ25_mean"]),
            "occ75_joint": 0.5 * (o64["occ75_mean"] + o256["occ75_mean"]),
            "min_6cells_M64": o64["min_6cells"],
            "min_6cells_M256": o256["min_6cells"],
        },
    }

    return {
        "M64": r64,
        "M256": r256,
        "PhaseSwap_M64": r_swap,
        "arms": arms_combined,
        "max_uniform_R_init_M64": float(max_r_init_m64),
        "max_uniform_R_init_M256": float(max_r_init_m256),
        "primary_diff": float(endo_joint - stat_joint),
        "s4_phase_swap_diff": float(esw["mean_6cells"] - ssw["mean_6cells"]),
        "s5_worst_cell_m256_diff": float(e256["min_6cells"] - s256["min_6cells"]),
        "occ25_diff": float(arms_combined["Endogenous_C4_Selector"]["occ25_joint"] - arms_combined["BestStatic_DevGridWinner"]["occ25_joint"]),
        "occ75_diff": float(arms_combined["Endogenous_C4_Selector"]["occ75_joint"] - arms_combined["BestStatic_DevGridWinner"]["occ75_joint"]),
        "m64_diff": float(e64["mean_6cells"] - s64["mean_6cells"]),
        "m256_diff": float(e256["mean_6cells"] - s256["mean_6cells"]),
        "oracle_capture_ratio": float(endo_joint / max(orac_joint, 1e-12)),
    }


# =============================================================================
# RUNG CTH-4 (HOMEOSTAT-3): 100% Physical Non-Destructive Multiphase Life
# =============================================================================
def _run_cth4_arm(
    seed: int,
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
    sel_params: dict[str, Any],
    *,
    fixed_point: tuple[float, float] | None,
    wire_frozen: bool = False,
    use_answer_homeo_cap: bool = True,
) -> dict[str, float]:
    """
    Execute 2 live continual cycles (`Cold -> Crit -> Hot -> Cold` x 2 = 8 phases) with:
    - ZERO arm-name parameter! ZERO `if arm == ...`, ZERO `if regime == ...` inside plasticity,
      ZERO `if mean_T >= ...` drift rules!
    - Persistent continuous oscillator state `(amp, theta)` carried across all phases (initialized
      from identical uniform `[-pi, pi]` random phases!).
    - Live causal `SO(64)` gauge wire (`body.wire.step(1.0)` every phase, parallel-transporting
      phase-rotated sensory streams back to canonical memory coordinates; when `wire_frozen = True`,
      `body.wire.set_mode("identity")` sets `Q_in = I_48`, causing catastrophic causal collapse!).
    - SINGLE uniform smooth `run_unified_life_oscillators` + `apply_uniform_hebbian_plasticity`
      producing BOTH live Day-2 concept imprinting AND purely physical thermal-Hebbian Day-1
      erosion under permanent high `T`!
    - Final neutral canonical evaluation scoring BOTH Day-1 Retention AND Day-2 Recall!
    """
    m_tot = cfg.cth4_m_bank
    n_d1 = cfg.cth4_n_day1
    dim = cfg.dim
    k_probe = int(bcfg.homeo_probe_steps)
    k_main = int(bcfg.homeo_main_steps)

    rng_init = _make_rng(seed, 400, 0)
    body = LivingMindS10B2Body(bcfg, y_dim=2, rng=rng_init)
    if wire_frozen:
        body.wire.set_mode("identity")

    # Initial Day-1 bank (12 slots = 6 close-rival pairs) + 36 immature exploratory slots (norm 0.04)
    k_bank, _, d1_pairs = _build_homeo_bank(m_tot, float(n_d1) / float(m_tot), cfg.cth3_crit_rival_cos, dim, rng_init)
    for m in range(n_d1, m_tot):
        k_bank[m] = float(cfg.cth4_imm_seed_norm) * unit_vec(rng_init.standard_normal(dim))
    k_day1_orig = k_bank[:n_d1].copy()

    # Pre-generate 16 distinct novel Day-2 concepts (8 per Hot phase x 2 cycles)
    rng_d2 = _make_rng(seed, 401, 0)
    d2_concepts = [unit_vec(rng_d2.standard_normal(dim)) for _ in range(cfg.cth4_cycles * cfg.cth4_trials_per_phase)]
    d2_cursor = 0

    # Persistent continuous oscillator state initialized from uniform [-pi, pi] phases!
    amp = np.full(m_tot, 0.12, dtype=np.float64)
    theta = rng_init.uniform(-math.pi, math.pi, size=m_tot)

    # Track live I_outer invariance across wire steps
    z_probe_outer = rng_init.standard_normal(dim)
    z_outer_init = z_probe_outer[: bcfg.d_outer].copy()
    max_outer_drift = 0.0
    min_wire_nonid = float("inf")

    phase_schedule = ["Cold_Consolidation", "Critical_Recall", "Hot_Exploration", "Cold_Consolidation"] * cfg.cth4_cycles
    phase_utilities: list[float] = []
    hbar_cur = float(sel_params["operating_points"]["Cold_Consolidation"]["h_bar"])
    max_hbar_seen = hbar_cur
    max_raw_norm_before_cap = float(np.max(np.sqrt(np.sum(k_bank * k_bank, axis=1))))
    max_capped_norm_seen = max_raw_norm_before_cap
    n_immature_imprints = 0

    for p_idx, regime in enumerate(phase_schedule):
        # 1. Step live SO(64) gauge wire on EVERY phase!
        body.wire.step(1.0)
        q_env = body.wire.eval_env_q_in(body.wire.t_phase)
        z_probe_outer = body.wire.transport(z_probe_outer)
        drift = vec_norm(z_probe_outer[: bcfg.d_outer] - z_outer_init)
        if drift > max_outer_drift:
            max_outer_drift = drift
        nid = body.wire.nonidentity_fro()
        if nid < min_wire_nonid:
            min_wire_nonid = nid

        u_sum = 0.0
        for ti in range(cfg.cth4_trials_per_phase):
            rng_tr = _make_rng(seed, 410 + p_idx, ti)
            if regime == "Cold_Consolidation":
                tgt = int(ti % n_d1)
                stale = -1
                base_dir = k_day1_orig[tgt]
                amp_tr = 0.15 * amp + 0.02
                amp_tr[tgt] = max(float(amp_tr[tgt]), 1.05)
                raw_p = float(cfg.cth3_cold_echo_scale) * _add_unit_noise_batch(base_dir, k_probe, cfg.cth3_cold_cue_noise, rng_tr)
                raw_m = float(cfg.cth3_cold_echo_scale) * _add_unit_noise_batch(base_dir, k_main, cfg.cth3_cold_cue_noise, rng_tr)
            elif regime == "Critical_Recall":
                p_a, p_b = d1_pairs[int(ti % len(d1_pairs))]
                tgt = p_a if (ti % 2 == 0) else p_b
                riv = p_b if tgt == p_a else p_a
                stale = -1
                amp_tr = 0.15 * amp + 0.14
                s_idx = np.arange(k_probe, dtype=np.float64)
                w_riv = float(cfg.cth3_crit_probe_rival_base) + float(cfg.cth3_crit_probe_rival_amp) * np.sin(0.7 * s_idx + float(ti))
                u_p = row_unit_normalize(rng_tr.standard_normal((k_probe, dim)))
                raw_p = row_unit_normalize(k_day1_orig[tgt][None, :] + w_riv[:, None] * k_day1_orig[riv][None, :] + float(cfg.cth3_crit_cue_noise) * u_p)
                u_m = unit_vec(rng_tr.standard_normal(dim))
                xm = unit_vec(k_day1_orig[tgt] + float(cfg.cth3_crit_main_rival_mix) * k_day1_orig[riv] + float(cfg.cth3_crit_cue_noise) * u_m)
                raw_m = np.repeat(xm[None, :], k_main, axis=0)
            else:
                # Novel Day-2 concept presented during exploratory stream
                d2_vec = d2_concepts[d2_cursor]
                d2_cursor += 1
                tgt = -1
                stale = int(ti % n_d1)
                amp_tr = 0.15 * amp + 0.02
                amp_tr[stale] = max(float(amp_tr[stale]), 1.05)
                raw_p = _add_unit_noise_batch(d2_vec, k_probe, 0.08, rng_tr)
                raw_m = _add_unit_noise_batch(d2_vec, k_main, 0.05, rng_tr)

            # World emits sensory stream in rotated gauge frame Q_env(t_p); body parallel-transports back via live SO(64) wire!
            z_m = body.wire.transport_inverse(body.wire.transport_with_matrix(raw_m, q_env))

            rng_probe = _make_rng(seed, 430 + p_idx, ti)
            rng_main = _make_rng(seed, 450 + p_idx, ti)

            if fixed_point is None:
                z_p = body.wire.transport_inverse(body.wire.transport_with_matrix(raw_p, q_env))
                pr = body.run_unified_life_oscillators(
                    amp_tr, theta, z_p, k_bank, T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar, rng=rng_probe
                )
                t_tgt, h_tgt, _ = select_homeo_point(pr["coherence_R"], pr["novelty"], sel_params)
                h_step = smooth_damped_hbar_step(hbar_cur, h_tgt, bcfg.satcap_damp_alpha, bcfg.satcap_hbar_max)
                h_step = smooth_damped_hbar_step(h_step, h_tgt, bcfg.satcap_damp_alpha, bcfg.satcap_hbar_max)
                hbar_cur = h_step
                t_live = t_tgt
                h_live = h_step
                th_start = pr["theta"]
            else:
                t_live = float(fixed_point[0])
                h_live = apply_satcap_hbar(float(fixed_point[1]), bcfg.satcap_hbar_max)
                hbar_cur = h_live
                th_start = theta

            if h_live > max_hbar_seen:
                max_hbar_seen = h_live

            # EXACT SAME unified Langevin oscillator ODE across ALL arms!
            out = body.run_unified_life_oscillators(amp_tr, th_start, z_m, k_bank, T_noise=t_live, h_bar=h_live, rng=rng_main)
            amp = out["amp"]
            theta = out["theta"]
            p_m = out["powers"]

            # Score live multiphase utility
            theta_lit = float(bcfg.homeo_theta_lit)
            if regime == "Cold_Consolidation":
                ok = bool(p_m[tgt] >= theta_lit and int(np.sum(p_m[:n_d1] >= theta_lit)) == 1 and out["coherence_R"] >= bcfg.homeo_cold_R_min)
            elif regime == "Critical_Recall":
                ok = bool(p_m[tgt] >= theta_lit and int(np.sum(p_m[:n_d1] >= theta_lit)) == 1)
            else:
                ok = bool(p_m[stale] < theta_lit and out["explore_energy"] >= bcfg.life_hot_explore_min)
            u_sum += 1.0 if ok else 0.0

            # SINGLE UNIFORM LOCAL HEBBIAN PLASTICITY LAW (ZERO if regime, ZERO if arm, ZERO if T >= thresh!)
            k_bank, raw_max, n_imm = body.apply_uniform_hebbian_plasticity(
                k_bank, p_m, z_m[-1], use_answer_homeo_cap=use_answer_homeo_cap
            )
            n_immature_imprints += n_imm
            if raw_max > max_raw_norm_before_cap:
                max_raw_norm_before_cap = raw_max
            cap_now = float(np.max(np.sqrt(np.sum(k_bank * k_bank, axis=1))))
            if cap_now > max_capped_norm_seen:
                max_capped_norm_seen = cap_now

        phase_utilities.append(u_sum / float(cfg.cth4_trials_per_phase))

    # Final Neutral Canonical Evaluation: BOTH Day-1 Retention AND Day-2 Recall!
    crit_pt = sel_params["operating_points"]["Critical_Recall"]
    eval_T = float(crit_pt["T"])
    eval_h = float(crit_pt["h_bar"])
    theta_lit = float(bcfg.homeo_theta_lit)

    d1_hits = 0.0
    d1_tot = 0
    for rep in range(cfg.cth4_day1_eval_repeats):
        for m in range(n_d1):
            rng_ev = _make_rng(seed, 490 + rep, m)
            p_a, p_b = d1_pairs[m // 2]
            riv = p_b if m == p_a else p_a
            u_n = unit_vec(rng_ev.standard_normal(dim))
            x_q = unit_vec(k_day1_orig[m] + float(cfg.cth3_crit_main_rival_mix) * k_day1_orig[riv] + float(cfg.cth3_crit_cue_noise) * u_n)
            out_r = body.run_unified_life_oscillators(
                np.full(m_tot, 0.18, dtype=np.float64),
                rng_ev.uniform(-math.pi, math.pi, size=m_tot),
                np.repeat(x_q[None, :], k_main, axis=0),
                k_bank,
                T_noise=eval_T,
                h_bar=eval_h,
                rng=_make_rng(seed, 495 + rep, m),
            )
            pm = out_r["powers"]
            if pm[m] >= theta_lit and int(np.sum(pm >= theta_lit)) == 1:
                d1_hits += 1.0
            d1_tot += 1
    final_d1_ret = float(d1_hits / max(d1_tot, 1))

    d2_hits = 0.0
    for c_i, d2_vec in enumerate(d2_concepts):
        rng_ev2 = _make_rng(seed, 510, c_i)
        u_n = unit_vec(rng_ev2.standard_normal(dim))
        x_q = unit_vec(d2_vec + float(cfg.cth3_crit_cue_noise) * u_n)
        out_r2 = body.run_unified_life_oscillators(
            np.full(m_tot, 0.18, dtype=np.float64),
            rng_ev2.uniform(-math.pi, math.pi, size=m_tot),
            np.repeat(x_q[None, :], k_main, axis=0),
            k_bank,
            T_noise=eval_T,
            h_bar=eval_h,
            rng=_make_rng(seed, 515, c_i),
        )
        pm = out_r2["powers"]
        lit_d2 = np.where(pm[n_d1:] >= theta_lit)[0] + n_d1
        if len(lit_d2) >= 1 and int(np.sum(pm[:n_d1] >= theta_lit)) == 0:
            cos_best = max(float(np.dot(unit_vec(k_bank[idx]), d2_vec)) for idx in lit_d2)
            if cos_best >= float(cfg.cth4_day2_cos_thresh):
                d2_hits += 1.0
    final_d2_rec = float(d2_hits / max(len(d2_concepts), 1))

    mean_util = float(np.mean(phase_utilities))
    joint_score = (mean_util + final_d1_ret + final_d2_rec) / 3.0
    return {
        "mean_multiphase_utility": mean_util,
        "final_day1_retention": final_d1_ret,
        "final_day2_recall": final_d2_rec,
        "joint_life_score": float(joint_score),
        "n_wire_steps": float(body.wire.n_steps_taken),
        "wire_min_nonid_fro": float(min_wire_nonid),
        "i_outer_max_drift": float(max_outer_drift),
        "n_immature_imprints": float(n_immature_imprints),
        "max_hbar_seen": float(max_hbar_seen),
        "max_raw_norm_before_cap": float(max_raw_norm_before_cap),
        "max_capped_norm_seen": float(max_capped_norm_seen),
    }


def evaluate_cth4_seed(
    seed: int,
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
    hp_cth3: dict[str, Any],
    hp_cth4: dict[str, Any],
) -> dict[str, Any]:
    sel_params = hp_cth3["Endogenous_C4_Selector"]
    arms_out: dict[str, dict[str, float]] = {
        "Endogenous_Multiphase_Switching": _run_cth4_arm(
            seed, cfg, bcfg, sel_params, fixed_point=None, wire_frozen=False, use_answer_homeo_cap=True
        ),
        "BestStatic_TH4_DevGridWinner": _run_cth4_arm(
            seed, cfg, bcfg, sel_params,
            fixed_point=(float(hp_cth4["BestStatic_TH4_DevGridWinner"]["T"]), float(hp_cth4["BestStatic_TH4_DevGridWinner"]["h_bar"])),
            wire_frozen=False, use_answer_homeo_cap=True,
        ),
        "AlwaysCold_DevTuned": _run_cth4_arm(
            seed, cfg, bcfg, sel_params,
            fixed_point=(float(hp_cth4["AlwaysCold_DevTuned"]["T"]), float(hp_cth4["AlwaysCold_DevTuned"]["h_bar"])),
            wire_frozen=False, use_answer_homeo_cap=True,
        ),
        "AlwaysCritical_DevTuned": _run_cth4_arm(
            seed, cfg, bcfg, sel_params,
            fixed_point=(float(hp_cth4["AlwaysCritical_DevTuned"]["T"]), float(hp_cth4["AlwaysCritical_DevTuned"]["h_bar"])),
            wire_frozen=False, use_answer_homeo_cap=True,
        ),
        "AlwaysHot_DevTuned": _run_cth4_arm(
            seed, cfg, bcfg, sel_params,
            fixed_point=(float(hp_cth4["AlwaysHot_DevTuned"]["T"]), float(hp_cth4["AlwaysHot_DevTuned"]["h_bar"])),
            wire_frozen=False, use_answer_homeo_cap=True,
        ),
        "WireFrozen_Identity_Ablation": _run_cth4_arm(
            seed, cfg, bcfg, sel_params, fixed_point=None, wire_frozen=True, use_answer_homeo_cap=True
        ),
        "Endogenous_NoCap_Diag": _run_cth4_arm(
            seed, cfg, bcfg, sel_params, fixed_point=None, wire_frozen=False, use_answer_homeo_cap=False
        ),
    }

    best_comp = max(
        arms_out["BestStatic_TH4_DevGridWinner"]["joint_life_score"],
        arms_out["AlwaysCold_DevTuned"]["joint_life_score"],
        arms_out["AlwaysCritical_DevTuned"]["joint_life_score"],
        arms_out["AlwaysHot_DevTuned"]["joint_life_score"],
        arms_out["WireFrozen_Identity_Ablation"]["joint_life_score"],
    )
    endo = arms_out["Endogenous_Multiphase_Switching"]
    return {
        "arms": arms_out,
        "best_comparator_joint": float(best_comp),
        "primary_diff": float(endo["joint_life_score"] - best_comp),
        "wire_killtest_diff": float(endo["joint_life_score"] - arms_out["WireFrozen_Identity_Ablation"]["joint_life_score"]),
        "s6_thermal_erosion_protection_diff": float(
            endo["final_day1_retention"] - arms_out["AlwaysHot_DevTuned"]["final_day1_retention"]
        ),
    }


# =============================================================================
# Reproducible Locked Dev Hyperparameter Grid Search (STRICTLY DEV_SEEDS ONLY!)
# =============================================================================
def _split_chunks(items: list[Any], n_chunks: int) -> list[list[Any]]:
    k = max(1, min(int(n_chunks), len(items)))
    return [items[i::k] for i in range(k)]


def _dev_grid_cth1_chunk_worker(args: tuple[list[tuple[str, float, float, bool, float]], list[int]]) -> list[dict[str, Any]]:
    chunk, dev_seeds = args
    cfg = D445Config()
    bcfg = S10B2BodyConfig()
    n_train = cfg.cth1_n_train_batches * cfg.cth1_batch_size
    # Build dev-seed bodies and equal-norm streams ONCE per worker chunk!
    seed_cache: list[tuple[int, LivingMindS10B2Body, list[tuple[int, np.ndarray, np.ndarray, np.ndarray, np.ndarray]]]] = []
    for sd in dev_seeds:
        rng_init = _make_rng(sd, 100, 0)
        base_body = LivingMindS10B2Body(bcfg, y_dim=cfg.cth1_n_classes, rng=rng_init)
        protos = base_body.U_sens[: cfg.cth1_n_classes, :].copy()
        lags_data: list[tuple[int, np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = []
        for lag_idx, lag in enumerate(cfg.cth1_lags):
            rng_ds = _make_rng(sd, 101, lag_idx)
            x_tr, y_tr, _ = _generate_cth1_equal_norm_stream(
                protos, base_body.U_sens, base_body.U_orth, n_train, cfg.cth1_pre_dist, lag,
                cfg.cth1_cue_in_noise, cfg.cth1_cue_out_ratio, cfg.cth1_cue_out_std,
                cfg.cth1_dist_in_ratio, cfg.cth1_dist_in_std, rng_ds,
            )
            x_te, y_te, _ = _generate_cth1_equal_norm_stream(
                protos, base_body.U_sens, base_body.U_orth, cfg.cth1_n_test_grid, cfg.cth1_pre_dist, lag,
                cfg.cth1_cue_in_noise, cfg.cth1_cue_out_ratio, cfg.cth1_cue_out_std,
                cfg.cth1_dist_in_ratio, cfg.cth1_dist_in_std, rng_ds,
            )
            lags_data.append((lag_idx, x_tr, y_tr, x_te, y_te))
        seed_cache.append((sd, base_body, lags_data))

    out_rows: list[dict[str, Any]] = []
    for arm, eta, rho, use_b, theta_r in chunk:
        accs: list[float] = []
        for sd, base_body, lags_data in seed_cache:
            seed_accs: list[float] = []
            for lag_idx, x_tr, y_tr, x_te, y_te in lags_data:
                res = _run_cth1_arm_single_lag(
                    base_body, x_tr, y_tr, x_te, y_te,
                    arm=arm, eta=eta, rho=rho, use_baseline=use_b, theta_res=theta_r,
                    pre_dist=cfg.cth1_pre_dist, batch_size=cfg.cth1_batch_size,
                    rng=_make_rng(sd, 150, lag_idx),
                )
                seed_accs.append(res["test_acc"])
            accs.append(float(np.mean(seed_accs)))
        out_rows.append({
            "arm": arm,
            "eta": float(eta),
            "rho": float(rho),
            "use_baseline": bool(use_b),
            "theta_res": float(theta_r),
            "dev_score": round(float(np.mean(accs)), 6),
        })
    return out_rows


def _dev_grid_cth2_chunk_worker(args: tuple[list[tuple[str, float, float, float, bool, float]], list[int]]) -> list[dict[str, Any]]:
    chunk, dev_seeds = args
    cfg = D445Config()
    bcfg = S10B2BodyConfig()
    n_train = cfg.cth2_n_train_batches * cfg.cth2_batch_size
    seed_cache: list[tuple[int, LivingMindS10B2Body, np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = []
    for sd in dev_seeds:
        rng_init = _make_rng(sd, 200, 0)
        base_body = LivingMindS10B2Body(bcfg, y_dim=cfg.cth2_n_classes, rng=rng_init)
        p_a = base_body.U_sens[0].copy()
        p_b = base_body.U_sens[1].copy()
        rng_ds = _make_rng(sd, 201, 0)
        x_tr, y_tr, _ = _generate_cth2_equal_norm_stream(p_a, p_b, base_body.U_sens, base_body.U_orth, n_train, cfg, rng_ds)
        x_te, y_te, _ = _generate_cth2_equal_norm_stream(
            p_a, p_b, base_body.U_sens, base_body.U_orth, cfg.cth2_n_test_grid, cfg, rng_ds
        )
        seed_cache.append((sd, base_body, x_tr, y_tr, x_te, y_te))

    out_rows: list[dict[str, Any]] = []
    for arm, eta, rho_s, rho_e, use_b, theta_r in chunk:
        accs: list[float] = []
        for sd, base_body, x_tr, y_tr, x_te, y_te in seed_cache:
            res = _run_cth2_arm(
                base_body, x_tr, y_tr, x_te, y_te,
                arm=arm, eta=eta, rho_s=rho_s, rho_e=rho_e, use_baseline=use_b, theta_res=theta_r,
                cfg=cfg, rng=_make_rng(sd, 250, 0),
            )
            accs.append(res["test_acc"])
        out_rows.append({
            "arm": arm,
            "eta": float(eta),
            "rho_s": float(rho_s),
            "rho_e": float(rho_e),
            "use_baseline": bool(use_b),
            "dev_score": round(float(np.mean(accs)), 6),
        })
    return out_rows


def _dev_grid_cth3_chunk_worker(args: tuple[list[tuple[float, float]], list[int]]) -> list[dict[str, Any]]:
    chunk, dev_seeds = args
    cfg = D445Config()
    bcfg = S10B2BodyConfig()
    m_tot = cfg.cth3_m_dev
    n_tr = cfg.cth3_trials_per_cell_grid
    # Pre-probe trials ONCE per worker chunk (th_after from neutral probe is identical across all 81 static points!)
    cached_cells: list[tuple[int, LivingMindS10B2Body, int, np.ndarray, int, int, str, list[tuple[int, dict[str, Any], np.ndarray]]]] = []
    for sd in dev_seeds:
        body = LivingMindS10B2Body(bcfg, y_dim=2, rng=_make_rng(sd, 300, m_tot))
        for occ_idx, occ in enumerate(cfg.cth3_occupancies):
            rng_bank = _make_rng(sd, 301 + m_tot, occ_idx)
            k_bank, n_occ, pairs = _build_homeo_bank(m_tot, occ, cfg.cth3_crit_rival_cos, cfg.dim, rng_bank)
            for reg_idx, regime in enumerate(cfg.cth3_regimes):
                trials_list: list[tuple[int, dict[str, Any], np.ndarray]] = []
                for ti in range(n_tr):
                    rng_t = _make_rng(sd, 310 + m_tot + 10 * occ_idx + reg_idx, ti)
                    trial = _prepare_cth3_trial(regime, m_tot, k_bank, n_occ, pairs, ti, cfg, bcfg, rng_t, swap_phases=False)
                    rng_p = _make_rng(sd, 330 + m_tot + 10 * occ_idx + reg_idx, ti)
                    _, _, th_after = body.sense_homeo_observables(
                        trial["amp"], trial["theta"], trial["probe_stream"], k_bank, n_occ, rng_p
                    )
                    trials_list.append((ti, trial, th_after))
                cached_cells.append((sd, body, occ_idx, k_bank, n_occ, reg_idx, regime, trials_list))

    out_rows: list[dict[str, Any]] = []
    for t_val, h_val in chunk:
        reg_scores: dict[str, list[float]] = {r: [] for r in cfg.cth3_regimes}
        all_scores: list[float] = []
        for sd, body, occ_idx, k_bank, n_occ, reg_idx, regime, trials_list in cached_cells:
            sc = 0.0
            for ti, trial, th_after in trials_list:
                out = body.run_homeo_oscillators(
                    trial["amp"], th_after, trial["main_stream"], k_bank, n_occ,
                    T_noise=t_val, h_bar=h_val, rng=_make_rng(sd, 360 + m_tot + 10 * occ_idx + reg_idx, ti),
                )
                sc += _score_cth3_outcome(regime, out, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)
            cell_acc = sc / float(n_tr)
            reg_scores[regime].append(cell_acc)
            all_scores.append(cell_acc)
        out_rows.append({
            "T": float(t_val),
            "h_bar": float(h_val),
            "mean_6cells": round(float(np.mean(all_scores)), 6),
            "Cold_Consolidation": round(float(np.mean(reg_scores["Cold_Consolidation"])), 6),
            "Critical_Recall": round(float(np.mean(reg_scores["Critical_Recall"])), 6),
            "Hot_Exploration": round(float(np.mean(reg_scores["Hot_Exploration"])), 6),
        })
    return out_rows


def _dev_grid_cth4_chunk_worker(args: tuple[list[tuple[float, float]], dict[str, Any], list[int]]) -> list[dict[str, Any]]:
    chunk, sel_params, dev_seeds = args
    cfg = D445Config()
    bcfg = S10B2BodyConfig()
    out_rows: list[dict[str, Any]] = []
    for t_val, h_val in chunk:
        joints: list[float] = []
        utils: list[float] = []
        d1s: list[float] = []
        d2s: list[float] = []
        for sd in dev_seeds:
            res = _run_cth4_arm(
                sd, cfg, bcfg, sel_params, fixed_point=(t_val, h_val), wire_frozen=False, use_answer_homeo_cap=True
            )
            joints.append(res["joint_life_score"])
            utils.append(res["mean_multiphase_utility"])
            d1s.append(res["final_day1_retention"])
            d2s.append(res["final_day2_recall"])
        out_rows.append({
            "T": float(t_val),
            "h_bar": float(h_val),
            "joint_score": round(float(np.mean(joints)), 6),
            "mean_utility": round(float(np.mean(utils)), 6),
            "final_day1_retention": round(float(np.mean(d1s)), 6),
            "final_day2_recall": round(float(np.mean(d2s)), 6),
        })
    return out_rows


def _calibrate_c4_thresholds_unsupervised_on_dev(
    dev_seeds: list[int],
    cfg: D445Config,
    bcfg: S10B2BodyConfig,
) -> dict[str, float]:
    """
    100% UNSUPERVISED threshold calibration on pooled UNLABELED `(R_probe, nov_probe)`
    measurements strictly on `DEV_SEEDS` at `M = 64` using Lloyd 1D 2-means!
    ZERO regime labels are passed into threshold estimation!
    """
    m_tot = cfg.cth3_m_dev
    r_pool: list[float] = []
    nov_pool: list[float] = []
    r_by_reg: dict[str, list[float]] = {r: [] for r in cfg.cth3_regimes}
    nov_by_reg: dict[str, list[float]] = {r: [] for r in cfg.cth3_regimes}
    for sd in dev_seeds:
        body = LivingMindS10B2Body(bcfg, y_dim=2, rng=_make_rng(sd, 300, m_tot))
        for occ_idx, occ in enumerate(cfg.cth3_occupancies):
            rng_bank = _make_rng(sd, 301 + m_tot, occ_idx)
            k_bank, n_occ, pairs = _build_homeo_bank(m_tot, occ, cfg.cth3_crit_rival_cos, cfg.dim, rng_bank)
            for reg_idx, regime in enumerate(cfg.cth3_regimes):
                for ti in range(cfg.cth3_trials_per_cell_grid):
                    rng_t = _make_rng(sd, 310 + m_tot + 10 * occ_idx + reg_idx, ti)
                    trial = _prepare_cth3_trial(regime, m_tot, k_bank, n_occ, pairs, ti, cfg, bcfg, rng_t, swap_phases=False)
                    r_p, nov_p, _ = body.sense_homeo_observables(
                        trial["amp"], trial["theta"], trial["probe_stream"], k_bank, n_occ,
                        _make_rng(sd, 330 + m_tot + 10 * occ_idx + reg_idx, ti),
                    )
                    r_pool.append(r_p)
                    nov_pool.append(nov_p)
                    r_by_reg[regime].append(r_p)
                    nov_by_reg[regime].append(nov_p)

    # Purely unsupervised 1D 2-means on pooled unlabeled observations!
    r_thresh = calibrate_unsupervised_1d_threshold(np.asarray(r_pool, dtype=np.float64))
    nov_thresh = calibrate_unsupervised_1d_threshold(np.asarray(nov_pool, dtype=np.float64))

    return {
        "calibration_method": "unsupervised_1d_2means_pooled_unlabeled",
        "R_thresh": round(float(r_thresh), 6),
        "nov_thresh": round(float(nov_thresh), 6),
        "dev_R_cold": round(float(np.mean(r_by_reg["Cold_Consolidation"])), 6),
        "dev_R_crit": round(float(np.mean(r_by_reg["Critical_Recall"])), 6),
        "dev_R_hot": round(float(np.mean(r_by_reg["Hot_Exploration"])), 6),
        "dev_nov_cold": round(float(np.mean(nov_by_reg["Cold_Consolidation"])), 6),
        "dev_nov_crit": round(float(np.mean(nov_by_reg["Critical_Recall"])), 6),
        "dev_nov_hot": round(float(np.mean(nov_by_reg["Hot_Exploration"])), 6),
    }


def run_dev_hyperparam_grid_search(
    dev_seeds: list[int],
    cfg: D445Config,
    workers: int = 4,
) -> dict[str, Any]:
    """
    Reproducible, strictly dev-only hyperparameter grid search covering ALL arms across CTH-1..CTH-4.
    Never accesses `FRESH_SEEDS`. Produces canonical `selection_sha256` independent of `workers`.
    """
    require(list(dev_seeds) == list(DEV_SEEDS), "Grid search MUST run strictly on DEV_SEEDS!")
    require(1 <= int(workers) <= 4, f"workers must be in [1, 4], got {workers}")
    t0 = time.perf_counter()
    bcfg = S10B2BodyConfig()

    def _map_chunks(fn: Any, chunk_args: list[Any]) -> list[dict[str, Any]]:
        if int(workers) == 1:
            nested = [fn(ca) for ca in chunk_args]
        else:
            with ProcessPoolExecutor(max_workers=int(workers)) as pool:
                nested = list(pool.map(fn, chunk_args))
        flat: list[dict[str, Any]] = []
        for rows in nested:
            flat.extend(rows)
        return flat

    # --- CTH-1 Grid: Unsupervised 1D 2-means C0 theta_res + TrueEMA (8x5x2=80) + NormPow8 (2x3x2=12) + 5 arms (5x5=25) ---
    theta_unsupervised = _calibrate_c0_theta_unsupervised_on_dev(list(dev_seeds), cfg, bcfg)
    cth1_items: list[tuple[str, float, float, bool, float]] = []
    for rho in cfg.cth1_ema_rhos:
        for eta in cfg.cth1_ema_etas:
            for ub in (False, True):
                cth1_items.append(("TrueEMA_WithBaseline_DevGridWinner", float(eta), float(rho), ub, theta_unsupervised))
    for rho in cfg.cth1_normpow8_rhos:
        for eta in cfg.cth1_normpow8_etas:
            for ub in (False, True):
                cth1_items.append(("NormPow8_EqualNorm_Null", float(eta), float(rho), ub, theta_unsupervised))
    for arm in (
        "CommitSlot_ResonanceGated_EP",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    ):
        for eta in cfg.cth1_grid_etas:
            cth1_items.append((arm, float(eta), 0.0, False, theta_unsupervised))
    cth1_rows = _map_chunks(
        _dev_grid_cth1_chunk_worker,
        [(ch, list(dev_seeds)) for ch in _split_chunks(cth1_items, int(workers))],
    )

    cth1_selected: dict[str, dict[str, Any]] = {}
    for arm in (
        "CommitSlot_ResonanceGated_EP",
        "TrueEMA_WithBaseline_DevGridWinner",
        "NormPow8_EqualNorm_Null",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    ):
        sub = [r for r in cth1_rows if r["arm"] == arm]
        best = sorted(sub, key=lambda r: (-r["dev_score"], r["eta"], r["rho"], int(r["use_baseline"]), r["theta_res"]))[0]
        cth1_selected[arm] = {
            "eta": float(best["eta"]),
            "rho": float(best["rho"]),
            "use_baseline": bool(best["use_baseline"]),
            "theta_res": float(theta_unsupervised),
            "theta_calibration": "unsupervised_1d_2means_pooled_c0_amplitudes",
            "dev_score": float(best["dev_score"]),
        }
    theta_locked = float(theta_unsupervised)

    # --- CTH-2 Grid: GatedWire_EMACredit (8x6x2=96) + EMAWM_GatedCredit (5x5=25) + 4 arms (4x5=20) ---
    cth2_items: list[tuple[str, float, float, float, bool, float]] = []
    for re in cfg.cth2_ema_rho_e:
        for eta in cfg.cth2_ema_etas:
            for ub in (False, True):
                cth2_items.append(("GatedWire_EMACredit", float(eta), 0.0, float(re), ub, theta_locked))
    for rs in cfg.cth2_emawm_rho_s:
        for eta in cfg.cth2_grid_etas:
            cth2_items.append(("EMAWM_GatedCredit", float(eta), float(rs), 0.0, False, theta_locked))
    for arm in ("GatedWire_GatedCredit", "CommutingWire_I_Ablation", "OneStep_Elig_Null", "BPTT_2Hop_Oracle_Ref"):
        for eta in cfg.cth2_grid_etas:
            cth2_items.append((arm, float(eta), 0.0, 0.0, False, theta_locked))
    cth2_rows = _map_chunks(
        _dev_grid_cth2_chunk_worker,
        [(ch, list(dev_seeds)) for ch in _split_chunks(cth2_items, int(workers))],
    )

    cth2_selected: dict[str, dict[str, Any]] = {}
    for arm in (
        "GatedWire_GatedCredit",
        "GatedWire_EMACredit",
        "EMAWM_GatedCredit",
        "CommutingWire_I_Ablation",
        "OneStep_Elig_Null",
        "BPTT_2Hop_Oracle_Ref",
    ):
        sub = [r for r in cth2_rows if r["arm"] == arm]
        best = sorted(sub, key=lambda r: (-r["dev_score"], r["eta"], r["rho_s"], r["rho_e"], int(r["use_baseline"])))[0]
        cth2_selected[arm] = {
            "eta": float(best["eta"]),
            "rho_s": float(best["rho_s"]),
            "rho_e": float(best["rho_e"]),
            "use_baseline": bool(best["use_baseline"]),
            "dev_score": float(best["dev_score"]),
        }

    # --- CTH-3 Grid: Exhaustive 9 x 9 = 81-point 2D (T, h_bar) grid on M = 64 dev seeds ---
    cth3_items = [(float(tv), float(hv)) for tv in cfg.cth3_grid_T for hv in cfg.cth3_grid_hbar]
    cth3_rows = _map_chunks(
        _dev_grid_cth3_chunk_worker,
        [(ch, list(dev_seeds)) for ch in _split_chunks(cth3_items, int(workers))],
    )
    cth3_rows.sort(key=lambda r: (r["T"], r["h_bar"]))
    best_static_cth3 = sorted(cth3_rows, key=lambda r: (-r["mean_6cells"], r["T"], r["h_bar"]))[0]

    # Select regime operating points with deterministic interior-friendly tie-break
    op_centers = {
        "Cold_Consolidation": (0.02, 0.28),
        "Critical_Recall": (0.02, 0.74),
        "Hot_Exploration": (0.72, 0.84),
    }
    op_points: dict[str, dict[str, float]] = {}
    for regime in cfg.cth3_regimes:
        tc, hc = op_centers[regime]
        best_r = sorted(
            cth3_rows,
            key=lambda r: (-r[regime], abs(r["T"] - tc) + abs(r["h_bar"] - hc), r["T"], r["h_bar"]),
        )[0]
        op_points[regime] = {
            "T": float(best_r["T"]),
            "h_bar": float(best_r["h_bar"]),
            "dev_regime_score": float(best_r[regime]),
        }
    c4_cal = _calibrate_c4_thresholds_unsupervised_on_dev(list(dev_seeds), cfg, bcfg)
    cth3_selected = {
        "BestStatic_DevGridWinner": {
            "T": float(best_static_cth3["T"]),
            "h_bar": float(best_static_cth3["h_bar"]),
            "dev_mean_6cells": float(best_static_cth3["mean_6cells"]),
            "dev_Cold": float(best_static_cth3["Cold_Consolidation"]),
            "dev_Crit": float(best_static_cth3["Critical_Recall"]),
            "dev_Hot": float(best_static_cth3["Hot_Exploration"]),
        },
        "Endogenous_C4_Selector": {
            "R_thresh": float(c4_cal["R_thresh"]),
            "nov_thresh": float(c4_cal["nov_thresh"]),
            "calibration_method": str(c4_cal["calibration_method"]),
            "operating_points": op_points,
            "dev_probe_observables": c4_cal,
        },
    }

    # --- CTH-4 Grid: Exhaustive 9 x 9 = 81-point unified (T, h_bar) static grid on CTH-4 joint life score ---
    cth4_rows = _map_chunks(
        _dev_grid_cth4_chunk_worker,
        [(ch, cth3_selected["Endogenous_C4_Selector"], list(dev_seeds)) for ch in _split_chunks(cth3_items, int(workers))],
    )
    cth4_rows.sort(key=lambda r: (r["T"], r["h_bar"]))

    def _pick_cth4(rows: list[dict[str, Any]]) -> dict[str, float]:
        b = sorted(rows, key=lambda r: (-r["joint_score"], r["T"], r["h_bar"]))[0]
        return {
            "T": float(b["T"]),
            "h_bar": float(b["h_bar"]),
            "dev_joint_score": float(b["joint_score"]),
            "dev_mean_utility": float(b["mean_utility"]),
            "dev_final_day1_retention": float(b["final_day1_retention"]),
            "dev_final_day2_recall": float(b["final_day2_recall"]),
        }

    cth4_selected = {
        "BestStatic_TH4_DevGridWinner": _pick_cth4(cth4_rows),
        "AlwaysCold_DevTuned": _pick_cth4([r for r in cth4_rows if r["T"] <= 0.14 and r["h_bar"] <= 0.40]),
        "AlwaysCritical_DevTuned": _pick_cth4([r for r in cth4_rows if r["T"] <= 0.14 and r["h_bar"] >= 0.52]),
        "AlwaysHot_DevTuned": _pick_cth4([r for r in cth4_rows if r["T"] >= 0.56 and r["h_bar"] >= 0.64]),
    }

    selected_payload = {
        "dev_seeds": list(dev_seeds),
        "cth1": cth1_selected,
        "cth2": cth2_selected,
        "cth3": cth3_selected,
        "cth4": cth4_selected,
    }
    sel_sha = _canonical_sha256(selected_payload)

    return {
        "dev_seeds": list(dev_seeds),
        "selection_sha256": sel_sha,
        "grid_search_wall_time_s": round(time.perf_counter() - t0, 3),
        "selected": selected_payload,
        "cth1": cth1_selected,
        "cth2": cth2_selected,
        "cth3": cth3_selected,
        "cth4": cth4_selected,
        "grids": {
            "cth1_n_points": len(cth1_rows),
            "cth1_true_ema_top10": sorted(
                [r for r in cth1_rows if r["arm"] == "TrueEMA_WithBaseline_DevGridWinner"],
                key=lambda r: (-r["dev_score"], r["eta"], r["rho"]),
            )[:10],
            "cth1_commit_grid": [r for r in cth1_rows if r["arm"] == "CommitSlot_ResonanceGated_EP"],
            "cth2_n_points": len(cth2_rows),
            "cth2_gatedwire_emacredit_top10": sorted(
                [r for r in cth2_rows if r["arm"] == "GatedWire_EMACredit"],
                key=lambda r: (-r["dev_score"], r["eta"], r["rho_e"]),
            )[:10],
            "cth3_n_points": len(cth3_rows),
            "cth3_static_81pt_grid": cth3_rows,
            "cth4_n_points": len(cth4_rows),
            "cth4_static_81pt_grid": cth4_rows,
        },
    }


# =============================================================================
# Single-Seed Full Evaluation Entrypoint
# =============================================================================
def evaluate_single_seed(
    seed: int,
    hp_doc: dict[str, Any],
    cfg: D445Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(int(seed))
    t0 = time.perf_counter()
    bcfg = S10B2BodyConfig()

    cth1 = evaluate_cth1_seed(int(seed), cfg, bcfg, hp_doc["cth1"])
    cth2 = evaluate_cth2_seed(int(seed), cfg, bcfg, hp_doc["cth1"], hp_doc["cth2"])
    cth3 = evaluate_cth3_seed(int(seed), cfg, bcfg, hp_doc["cth3"])
    cth4 = evaluate_cth4_seed(int(seed), cfg, bcfg, hp_doc["cth3"], hp_doc["cth4"])

    contrasts = {
        "CTH_1_ResonanceCommitSlot_vs_BestBaseline_EqualNormCreditAcc": float(cth1["primary_diff"]),
        "CTH_2_GatedWireGatedCredit_vs_Best2x2Baseline_NonAbelianAcc": float(cth2["primary_diff"]),
        "CTH_3_EndogenousC4_vs_81ptBestStatic_UniformInitScaleTransfer": float(cth3["primary_diff"]),
        "CTH_4_EndogenousMultiphase_vs_BestComparator_JointLifeScore": float(cth4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_CTH1_NoisyResonanceOverlap_vs_TrueEMA_Lag32Acc": float(cth1["s1_noisy_overlap_l32_diff"]),
        "S2_CTH2_GatedWireGatedCredit_vs_GatedWireEMACredit_MatchedWM": float(cth2["s2_matched_wm_credit_diff"]),
        "S3_CTH2_GatedWireGatedCredit_vs_CommutingWireI_WireCausality": float(cth2["s3_wire_causality_diff"]),
        "S4_CTH3_PhaseSwapRobustness_Endogenous_vs_BestStatic": float(cth3["s4_phase_swap_diff"]),
        "S5_CTH3_WorstCellMinRegime_M256_ZeroRetuneTransfer": float(cth3["s5_worst_cell_m256_diff"]),
        "S6_CTH4_PhysicalThermalErosionProtection_Day1Ret_vs_AlwaysHot": float(cth4["s6_thermal_erosion_protection_diff"]),
    }

    body_uc = verify_s10b2_body_unit_checks(int(seed)) if run_unit_checks else None
    if body_uc is not None:
        # Independently verify det(Q) == +1 on BOTH clock wire and resonator wire (outside d445_body.py!)
        b_test = LivingMindS10B2Body(bcfg, y_dim=4, rng=_make_rng(int(seed), 999, 0))
        det_clock = float(np.linalg.det(b_test.wire.full_matrix()))
        r_a, _ = b_test.settle_c0_resonator(b_test.U_sens[0][None, :])
        det_res = float(np.linalg.det(b_test.wire.resonator_operator_matrix(r_a[0])))
        body_uc["so64_det_clock"] = det_clock
        body_uc["so64_det_res"] = det_res
        body_uc["so64_det_ok"] = bool(abs(det_clock - 1.0) < 1e-12 and abs(det_res - 1.0) < 1e-12)
        body_uc["passed"] = bool(body_uc["passed"] and body_uc["so64_det_ok"])

    return {
        "seed": int(seed),
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "body_unit_checks": body_uc,
        "CTH_1_EqualNormDelayedCredit": cth1,
        "CTH_2_NonAbelian2x2CompositionalCredit": cth2,
        "CTH_3_UniformInitFactorialHomeostat": cth3,
        "CTH_4_PhysicalMultiphaseLife": cth4,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# =============================================================================
# Exact Pure-NumPy Nonparametric Inference (2^m DP Wilcoxon, Holm, BH-FDR)
# =============================================================================
def exact_student_t_975(df: int) -> float:
    d = int(df)
    require(d >= 1, f"df must be >= 1, got {d}")
    if d in STUDENT_T_975_BY_DF:
        return float(STUDENT_T_975_BY_DF[d])
    z = 1.959963984540054
    z3 = z * z * z
    z5 = z3 * z * z
    return float(z + (z3 + z) / (4.0 * d) + (5.0 * z5 + 16.0 * z3 + 3.0 * z) / (96.0 * d * d))


def exact_wilcoxon_signed_rank_detail(diffs: np.ndarray) -> dict[str, Any]:
    """Exact two-sided `2^m` DP Wilcoxon signed-rank test (round 12, zeros dropped, ZERO scipy!)."""
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return {"n_nz": 0, "num": 1, "den": 1, "p": 1.0}
    abs_nz = np.abs(np.round(nz, 12))
    order = np.argsort(abs_nz)
    ranks = np.empty(m, dtype=np.float64)
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs_nz[order[j + 1]] - abs_nz[order[i]]) <= 1e-12:
            j += 1
        avg_rank = 0.5 * (i + j) + 1.0
        for k in range(i, j + 1):
            ranks[order[k]] = avg_rank
        i = j + 1

    r2 = [int(round(2.0 * float(r))) for r in ranks]
    s_tot = sum(r2)
    w_obs2 = sum(r2[idx] for idx in range(m) if nz[idx] > 0.0)
    dist_obs2 = abs(2 * w_obs2 - s_tot)

    dp = [0] * (s_tot + 1)
    dp[0] = 1
    cur_max = 0
    for w in r2:
        cur_max += w
        for s in range(cur_max, w - 1, -1):
            dp[s] += dp[s - w]

    extreme = 0
    for s, cnt in enumerate(dp):
        if cnt and abs(2 * s - s_tot) >= dist_obs2:
            extreme += cnt
    den = 1 << m
    return {"n_nz": int(m), "num": int(extreme), "den": int(den), "p": float(extreme) / float(den)}


def dp_wilcoxon_unit_check() -> dict[str, Any]:
    sample = np.array([0.0, 1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    d = exact_wilcoxon_signed_rank_detail(sample)
    nz = np.array([1.0, 1.0, -2.0, 3.0, 4.0, 5.0, -5.0, 6.0, 7.0], dtype=np.float64)
    ranks = np.array([1.5, 1.5, 3.0, 4.0, 5.0, 6.5, 6.5, 8.0, 9.0], dtype=np.float64)
    s_tot = float(np.sum(ranks))
    w_obs = float(np.sum(ranks[nz > 0]))
    dist_obs = abs(2.0 * w_obs - s_tot) - 1e-12
    bf_extreme = 0
    for mask in range(1 << len(nz)):
        w_cur = sum(ranks[b] for b in range(len(nz)) if (mask >> b) & 1)
        if abs(2.0 * w_cur - s_tot) >= dist_obs:
            bf_extreme += 1
    ok = bool(d["n_nz"] == 9 and d["num"] == bf_extreme and d["den"] == 512 and abs(d["p"] - bf_extreme / 512.0) <= 1e-15)
    require(ok, f"DP Wilcoxon unit check failed: dp={d}, bf={bf_extreme}")
    return {"verified": ok, **d}


def summarize_paired_diffs(diffs: Sequence[float], expected_direction: str = "positive") -> dict[str, Any]:
    arr = np.asarray(diffs, dtype=np.float64)
    n = int(len(arr))
    require(n >= 2, f"Need >= 2 paired diffs, got {n}")
    mean_d = float(np.mean(arr))
    med_d = float(np.median(arr))
    sd_d = float(np.std(arr, ddof=1))
    se_d = sd_d / math.sqrt(float(n))
    t_crit = exact_student_t_975(n - 1)
    ci_lo = mean_d - t_crit * se_d
    ci_hi = mean_d + t_crit * se_d
    if expected_direction == "positive":
        wins = int(np.sum(arr > 1e-12))
        losses = int(np.sum(arr < -1e-12))
        dir_ok = bool(mean_d > 0.0)
    else:
        wins = int(np.sum(arr < -1e-12))
        losses = int(np.sum(arr > 1e-12))
        dir_ok = bool(mean_d < 0.0)
    ties = n - wins - losses
    w_det = exact_wilcoxon_signed_rank_detail(arr)
    return {
        "n": n,
        "expected_direction": str(expected_direction),
        "direction_matched": dir_ok,
        "mean_diff": round(mean_d, 6),
        "median_diff": round(med_d, 6),
        "sd_diff_ddof1": round(sd_d, 6),
        "student_t_ci95_low": round(ci_lo, 6),
        "student_t_ci95_high": round(ci_hi, 6),
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "exact_wilcoxon_p_exact": float(w_det["p"]),
        "exact_wilcoxon_num": int(w_det["num"]),
        "exact_wilcoxon_den": int(w_det["den"]),
    }


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: (float(kv[1]), kv[0]))
    m = len(items)
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    for rank, (k, p_raw) in enumerate(items):
        adj = min(1.0, float(p_raw) * float(m - rank))
        if adj > running_max:
            running_max = adj
        out[k] = {
            "raw_p": float(p_raw),
            "holm_adj_p": float(running_max),
            "rank": int(rank + 1),
            "significant_at_0_05": bool(running_max < float(alpha)),
        }
    return out


def benjamini_hochberg_directional(
    p_map: dict[str, float],
    dir_map: dict[str, bool],
    q: float = 0.05,
) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: (float(kv[1]), kv[0]))
    m = len(items)
    raw_q = [min(1.0, float(p) * float(m) / float(rank + 1)) for rank, (_, p) in enumerate(items)]
    adj_q = list(raw_q)
    for i in range(m - 2, -1, -1):
        if adj_q[i] > adj_q[i + 1]:
            adj_q[i] = adj_q[i + 1]
    out: dict[str, dict[str, Any]] = {}
    for rank, (k, p_raw) in enumerate(items):
        q_val = float(adj_q[rank])
        sig = bool(q_val < float(q))
        d_ok = bool(dir_map[k])
        if sig and d_ok:
            status = "CONFIRMED"
        elif sig and (not d_ok):
            status = "REVERSAL"
        else:
            status = "UNCONFIRMED"
        out[k] = {
            "raw_p": float(p_raw),
            "bh_q": q_val,
            "direction_matched": d_ok,
            "confirmed_directional": bool(sig and d_ok),
            "significant_reversal": bool(sig and (not d_ok)),
            "status": status,
        }
    return out


__all__ = [
    "D445Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "evaluate_single_seed",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "run_dev_hyperparam_grid_search",
    "summarize_paired_diffs",
]

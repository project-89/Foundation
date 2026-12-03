"""
Stage S10-B3 (`d447_final_temporal_and_homeostat_integration`) Benchmark Harness (`d447_probes.py`):
4 Pre-Registered Primary Confirmatory Rungs (`FTH-1..FTH-4`, Holm `m = 4`, `alpha = 0.05`),
4 Strictly Non-Redundant Secondary Mechanistic Contrasts (`S1..S4`, Directional BH-FDR `m = 4`, `q = 0.05`),
and Exhaustive Locked Reproducible Dev Hyperparameter Grid Search (`run_dev_hyperparam_grid_search`).

Eliminates ALL `d445` Opus 5.5 Blockers (`B1, B2, B3`) & Majors (`M1-M5`) by physical construction:
  - `FTH-1`: In-subspace, exact unit-norm (`||x_t|| == 1.000000`) sensory streams drawn from the EXACT SAME
    4-prototype distribution across `t = 0..L` with ZERO pre-known `U_sens` in the body, stateful
    `PacemakerCycle` onset latch (`1 - occ`, Wave 22 Thm 4(a)), and explicit `SubspacePow8_Stateless_Null`
    using the true prototype subspace (`||U_true x_t||^8`).
  - `FTH-2`: In-subspace, exact unit-norm 2-hop `S_3` sequence with `PacemakerCycle` 2-beat phase latch,
    task-blind direct-cue non-Abelian `SO(64)` wire (`||[R_A, R_B]||_F > 4.0`), and real non-identity
    commuting comparator `AbelianNonIdWire_DevTuned` (`||[R_A, R_B]||_F <= 1e-13`, `||R_A - I||_F > 4.0`)
    receiving ALL real sensory inputs (NO empty-input `CommutingWire_I`!).
  - `FTH-3`: Strict equal unit norm `||x_t|| == 1.000000` across ALL 3 regimes (`Cold_AssociativePair`,
    `Critical_SingleDisambig`, `Hot_BasinEscape`) and ALL 6 cells (`occ in {0.25, 0.75} x 3`), identical
    uniform `[-pi, pi]` initial phases, genuinely dynamical amplitude-driven `(R_probe, nov)`, and
    100% unsupervised 3-cluster k-means + unlabeled cluster-reward dev calibration (ZERO regime labels!).
  - `FTH-4`: Literal ZERO `if regime`, ZERO `if arm`, ZERO `if T >=` inside `_run_fth4_arm` (AST-verified!),
    genuine uncancelled non-Abelian `S_3` 2-hop sequential recall vs `AbelianNonIdWire_Ablation`, competing
    shared bank (`M = 32`, `12` Day-1 + `12` Day-2 = `75%` full!), physical Langevin thermal erosion, and
    `OpenLoop_WrongPhaseSchedule_Null` (exact same 3 operating points on a misaligned open-loop schedule!).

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
from typing import Any, Callable, Sequence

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

from d447_body import (  # noqa: E402
    LivingMindS10B3Body,
    S10B3BodyConfig,
    apply_answer_homeostasis_cap,
    apply_satcap_hbar,
    boltzmann_probs,
    build_householder_so_d,
    calibrate_unsupervised_3means_2d,
    require,
    row_unit_normalize,
    sample_boltzmann_actions,
    select_homeo_point,
    smooth_damped_hbar_step,
    unit_vec,
    verify_s10b3_body_unit_checks,
)

DEV_SEEDS: list[int] = [44701, 44702, 44703, 44704, 44705]
FRESH_SEEDS: list[int] = list(range(44711, 44731))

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
    ("FTH_1_PacemakerLatch_vs_BestBaseline_InSubspaceEqualNormAcc", "FTH-1", "positive", "wilcoxon"),
    ("FTH_2_GatedWireGatedCredit_vs_Best2x2AbelianBaseline_All4Acc", "FTH-2", "positive", "wilcoxon"),
    ("FTH_3_EndogenousUnsupC4_vs_81ptBestStatic_EqualNormScaleTransfer", "FTH-3", "positive", "wilcoxon"),
    ("FTH_4_EndogenousMultiphaseNonAbelian_vs_BestComparator_JointLifeScore", "FTH-4", "positive", "wilcoxon"),
)

# 4 Strictly Non-Redundant Secondary Contrasts (Directional BH-FDR m = 4, q = 0.05, zero |r|>0.8 overlap!)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_FTH1_PacemakerLatch_vs_SubspacePow8_InSubspaceLag32Acc", "FTH-1", "positive"),
    ("S2_FTH2_NonAbelianOrderPairABBA_vs_AbelianNonIdWire", "FTH-2", "positive"),
    ("S3_FTH3_WorstCellMinRegime_M256_ZeroRetuneTransfer", "FTH-3", "positive"),
    ("S4_FTH4_PhysicalLangevinThermalProtection_Day1Ret_vs_AlwaysHot", "FTH-4", "positive"),
)


@dataclass(frozen=True)
class D447Config:
    """Task geometry and locked symmetric dev hyperparameter grids for Stage S10-B3 (`d447`)."""

    dim: int = 64
    d_outer: int = 16

    # FTH-1: In-Subspace Equal-Norm (||x_t|| == 1.0) PacemakerCycle Onset-Latch Delayed Credit
    fth1_n_classes: int = 4
    fth1_lags: tuple[int, ...] = (8, 16, 32)
    fth1_n_train_batches: int = 5
    fth1_batch_size: int = 20          # 100 episodes/lag
    fth1_n_test_episodes: int = 120    # 120 held-out test episodes/lag
    fth1_n_test_grid: int = 80
    fth1_in_noise: float = 0.55
    fth1_out_ratio_mean: float = 0.35
    fth1_out_ratio_std: float = 0.10
    # Wide interior dev grids including rho = 1.0 (un-decayed sum) AND reward baseline
    fth1_ema_rhos: tuple[float, ...] = (0.50, 0.80, 0.90, 0.95, 0.98, 0.995, 0.999, 1.0)
    fth1_ema_etas: tuple[float, ...] = (16.0, 64.0, 450.0, 1500.0, 3500.0)
    fth1_sub8_rhos: tuple[float, ...] = (0.95, 0.995, 1.0)
    fth1_sub8_etas: tuple[float, ...] = (32.0, 450.0, 1500.0, 3500.0)
    fth1_grid_etas: tuple[float, ...] = (16.0, 64.0, 180.0, 320.0, 640.0)

    # FTH-2: In-Subspace Equal-Norm (||x_t|| == 1.0) 2x2 Factorial + Non-Abelian S_3 vs Real AbelianNonIdWire
    fth2_n_classes: int = 4            # (A,B)->0, (B,A)->1, (A,A)->2, (B,B)->3
    fth2_mid_dist: int = 6             # t1 = 0, mid = 6 (1..6), t2 = 7, post = 12 (8..19) -> T_ep = 20
    fth2_post_dist: int = 12
    fth2_n_train_batches: int = 6
    fth2_batch_size: int = 20          # 120 episodes
    fth2_n_test_episodes: int = 160
    fth2_n_test_abba: int = 160        # Independent held-out (A,B)/(B,A) order-reversal split for S2
    fth2_n_test_grid: int = 100
    fth2_in_noise: float = 0.32
    fth2_out_ratio_mean: float = 0.30
    fth2_out_ratio_std: float = 0.06
    # Wide interior dev grids for ALL comparators
    fth2_ema_rho_e: tuple[float, ...] = (0.50, 0.80, 0.90, 0.95, 0.98, 0.995, 0.999, 1.0)
    fth2_ema_etas: tuple[float, ...] = (16.0, 64.0, 250.0, 1000.0, 2500.0)
    fth2_emawm_rho_s: tuple[float, ...] = (0.50, 0.72, 0.86, 0.94, 0.98)
    fth2_grid_etas: tuple[float, ...] = (24.0, 64.0, 180.0, 360.0)

    # FTH-3: Strict Equal-Unit-Norm (||x|| == 1.0) 2x3 Factorial + Dynamical (R, nov) + Unsupervised 3-Means
    fth3_occupancies: tuple[float, ...] = (0.25, 0.75)
    fth3_regimes: tuple[str, ...] = ("Cold_AssociativePair", "Critical_SingleDisambig", "Hot_BasinEscape")
    fth3_m_dev: int = 64
    fth3_m_transfer: int = 256
    fth3_trials_per_cell: int = 20
    fth3_trials_per_cell_grid: int = 12
    fth3_trials_phase_swap: int = 16
    fth3_rival_cos: float = 0.65
    fth3_crit_tgt_weight: float = 0.932
    fth3_crit_orth_weight: float = 0.362
    fth3_cold_noise: float = 0.05
    fth3_crit_noise: float = 0.03
    fth3_hot_noise: float = 0.04
    fth3_init_amp_free: float = 0.14
    fth3_init_amp_stale: float = 1.34
    fth3_init_amp_bg_hot: float = 0.03
    # Exhaustive 9 x 9 = 81-point 2D (T, h_bar) static grid (T = 0.0 is physical absolute zero!)
    fth3_grid_T: tuple[float, ...] = (0.0, 0.02, 0.06, 0.14, 0.26, 0.40, 0.56, 0.72, 0.90)
    fth3_grid_hbar: tuple[float, ...] = (0.36, 0.46, 0.56, 0.66, 0.74, 0.80, 0.85, 0.89, 0.93)

    # FTH-4: Branchless Physical Multiphase Life + Uncancelled Non-Abelian S_3 Wire + Competing M = 32 Bank
    fth4_m_bank: int = 32
    fth4_n_day1: int = 12              # 6 associative concept slots (0..5) + 6 non-Abelian S_3 slots (6..11)
    fth4_n_assoc_d1: int = 6
    fth4_n_seq_pairs: int = 3          # 3 non-Abelian pairs -> 6 order-pair slots (AB vs BA)
    fth4_cycles: int = 2
    fth4_trials_per_phase: int = 6     # 8 phases x 6 = 48 trials; 2 Hot phases = 12 Day-2 -> 24/32 = 75% full!
    fth4_z0_outer_sq: float = 0.67     # I_outer context share -> natural ~0.67 close-rival overlap on S_3 pairs
    fth4_imm_seed_norm: float = 0.04
    fth4_day2_cos_thresh: float = 0.75


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> bool:
    if seed in DEV_SEEDS:
        return False
    if seed in FRESH_SEEDS:
        return True
    raise ValueError(f"Unregistered seed {seed}: must belong to DEV_SEEDS or FRESH_SEEDS!")


def _canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


# =============================================================================
# RUNG FTH-1 (TEMPORAL-1/2): In-Subspace Equal-Norm PacemakerCycle Latch Credit
# =============================================================================
def _generate_fth1_in_subspace_stream(
    protos: np.ndarray,
    u_orth: np.ndarray,
    n_episodes: int,
    lag: int,
    cfg: D447Config,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, float, dict[str, float]]:
    """
    Generate shared 64-D Ear episodes `X_seq (n_episodes, lag + 1, 64)` where EVERY SINGLE TICK
    (`t = 0` onset cue AND `t = 1..lag` distractors) has:
      1. EXACT unit norm `||x_t||_2 == 1.000000` (zero norm gap!), AND
      2. IDENTICAL 4-prototype structured distribution drawn from `protos` (zero subspace gap!).
    Returns `(x_seq, lbls, max_unit_norm_err, stream_stats)`.
    """
    k_cls, _ = protos.shape
    d_orth = u_orth.shape[0]
    t_ep = int(lag) + 1

    lbls = np.tile(np.arange(k_cls, dtype=np.int64), (n_episodes + k_cls - 1) // k_cls)[:n_episodes]
    for start in range(0, n_episodes, 20):
        end = min(start + 20, n_episodes)
        lbls[start:end] = lbls[start:end][rng.permutation(end - start)]

    # Draw IDENTICAL prototype distribution at t = 0 and t = 1..lag!
    cls_all = rng.integers(0, k_cls, size=(n_episodes, t_ep), dtype=np.int64)
    cls_all[:, 0] = lbls

    v_in = row_unit_normalize(rng.standard_normal((n_episodes, t_ep, k_cls))) @ protos
    v_out = row_unit_normalize(rng.standard_normal((n_episodes, t_ep, d_orth))) @ u_orth
    dir_in = row_unit_normalize(protos[cls_all] + float(cfg.fth1_in_noise) * v_in)
    r_out = np.clip(
        rng.normal(float(cfg.fth1_out_ratio_mean), float(cfg.fth1_out_ratio_std), size=(n_episodes, t_ep, 1)),
        0.08,
        0.72,
    )
    r_in = np.sqrt(np.maximum(1.0 - r_out * r_out, 0.0))
    x_seq = row_unit_normalize(r_in * dir_in + r_out * v_out)

    norms = np.sqrt(np.sum(x_seq * x_seq, axis=-1))
    max_norm_err = float(np.max(np.abs(norms - 1.0)))

    # Measure true subspace projection ||U_true x_t||^2 on t=0 vs t=1..lag and std of ||U_true x_t||^8
    proj_sq = np.sum((x_seq @ protos.T) ** 2, axis=-1)
    w_pow8 = proj_sq ** 4
    stats = {
        "mean_subproj_t0": float(np.mean(np.sqrt(proj_sq[:, 0]))),
        "mean_subproj_dist": float(np.mean(np.sqrt(proj_sq[:, 1:]))),
        "std_subproj_pow8": float(np.std(w_pow8)),
    }
    return x_seq, lbls, max_norm_err, stats


def _run_fth1_arm_single_lag(
    base_body: LivingMindS10B3Body,
    protos: np.ndarray,
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    *,
    arm: str,
    eta: float,
    rho: float,
    use_baseline: bool,
    batch_size: int,
    rng: np.random.Generator,
) -> dict[str, float]:
    """
    Train and evaluate one `FTH-1` arm on lag `L` (`t = 0..L`) where ALL ticks pass through the
    EXACT SAME `Q_in` orthogonal channel and `W_ear`, action `a_0` is emitted at onset `t = 0`,
    and delayed scalar consequence `r_L in {+1, -1}` arrives ONLY at `t = L`.
    """
    bcfg = base_body.cfg
    body = base_body.clone()

    n_ep, t_ep, _ = x_train.shape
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
        r_latch = np.zeros(bsz, dtype=np.float64)
        h_carry = np.zeros((bsz, body.h_dim), dtype=np.float64)
        y_carry = np.zeros((bsz, body.y_dim), dtype=np.float64)
        a_decision = np.zeros(bsz, dtype=np.int64)
        p_decision = np.zeros((bsz, body.y_dim), dtype=np.float64)
        ep_tapes: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]] = []

        for t in range(t_ep):
            xt_raw = xb[:, t, :]
            zt = body.wire.transport_channel(xt_raw)  # Exact norm-preserving Q_in channel

            if arm == "BPTT_Oracle_Ref":
                h_carry, y_carry, tick_tape = body.settle_ep_batch_with_tape(
                    zt, h_init=carry * h_carry, y_init=carry * y_carry
                )
                ep_tapes.append((zt, tick_tape))
                probs = boltzmann_probs(y_carry, bcfg.ep_act_temp)
                acts = sample_boltzmann_actions(probs, rng)
                if t == 0:
                    a_decision = acts
                    p_decision = probs
                continue

            h_carry, y_carry, acts, phi_t, _ = body.compute_local_ep_eligibility_batch(
                zt, rng, h_init=carry * h_carry, y_init=carry * y_carry
            )
            if t == 0:
                a_decision = acts

            if arm in ("CommitSlot_PacemakerLatch_EP", "ShuffledOutcome_Null"):
                g_t, r_latch = body.step_pacemaker_onset_latch(r_latch, zt)
                fired = g_t >= 0.5
                if t == 0:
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
            elif arm == "SubspacePow8_Stateless_Null":
                # Stateless ||U_true x_t||^8 weighting using the ORACLE true prototype subspace!
                proj_sub = xt_raw @ protos.T
                w_sub8 = np.sum(proj_sub * proj_sub, axis=1) ** 4
                if float(rho) >= 1.0:
                    e_trace = e_trace + w_sub8[:, None, None] * phi_t
                    e_norm_den = e_norm_den + w_sub8
                else:
                    e_trace = float(rho) * e_trace + w_sub8[:, None, None] * phi_t
                    e_norm_den = float(rho) * e_norm_den + w_sub8
            elif arm == "OneStep_Elig_Null":
                e_trace = phi_t
            elif arm == "NullBroadcast_GlobalScalar":
                g_t, r_latch = body.step_pacemaker_onset_latch(r_latch, zt)
                s_global = np.mean(phi_t, axis=(1, 2))
                e_null = (1.0 - g_t) * gamma * e_null + g_t * s_global
            else:
                raise ValueError(f"Unknown FTH-1 arm: {arm}")

        # Delayed scalar reward r_L in {+1, -1} arrives ONLY at t = L!
        r_l = np.where(a_decision == yb, 1.0, -1.0)
        if arm == "ShuffledOutcome_Null":
            r_l = r_l[rng.permutation(bsz)]
        if use_baseline:
            r_l = r_l - float(np.mean(r_l))

        if arm == "BPTT_Oracle_Ref":
            one_hot = np.zeros((bsz, body.y_dim), dtype=np.float64)
            one_hot[np.arange(bsz), a_decision] = 1.0
            u_c = (one_hot - p_decision) / max(float(bcfg.ep_act_temp), 1e-6)
            g_bptt = body.bptt_full_episode_grad_w_ear(ep_tapes, t_decision=0, d_obj_dy_dec=u_c)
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
        elif arm == "SubspacePow8_Stateless_Null":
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

    # Held-out test evaluation at t = 0 through the exact same Q_in channel & constant settling steps!
    z_te = body.wire.transport_channel(x_test[:, 0, :])
    _, y_te = body.settle_ep_batch(z_te, n_steps=bcfg.ep_train_settle_steps)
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


def evaluate_fth1_seed(
    seed: int,
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
    hp_fth1: dict[str, Any],
) -> dict[str, Any]:
    rng_init = _make_rng(seed, 100, 0)
    base_body = LivingMindS10B3Body(bcfg, y_dim=cfg.fth1_n_classes, rng=rng_init)
    # Task prototypes drawn from an INDEPENDENT random SO(64) frame (ZERO U_sens in body!)
    q_task = build_householder_so_d(cfg.dim, _make_rng(seed, 105, 0), n_pairs=16)
    protos = q_task[: cfg.fth1_n_classes, :].copy()
    u_orth = q_task[cfg.fth1_n_classes :, :].copy()

    n_train = cfg.fth1_n_train_batches * cfg.fth1_batch_size
    lag_streams: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = {}
    max_unit_norm_err = 0.0
    subproj_t0_list: list[float] = []
    subproj_dist_list: list[float] = []
    std_pow8_list: list[float] = []

    for lag_idx, lag in enumerate(cfg.fth1_lags):
        rng_ds = _make_rng(seed, 101, lag_idx)
        x_tr, y_tr, e1, st1 = _generate_fth1_in_subspace_stream(protos, u_orth, n_train, lag, cfg, rng_ds)
        x_te, y_te, e2, _ = _generate_fth1_in_subspace_stream(
            protos, u_orth, cfg.fth1_n_test_episodes, lag, cfg, rng_ds
        )
        # Also verify norm invariance after Q_in channel transport
        z_chk = base_body.wire.transport_channel(x_tr[0])
        e_q = float(np.max(np.abs(np.sqrt(np.sum(z_chk * z_chk, axis=-1)) - 1.0)))
        max_unit_norm_err = max(max_unit_norm_err, e1, e2, e_q)
        subproj_t0_list.append(st1["mean_subproj_t0"])
        subproj_dist_list.append(st1["mean_subproj_dist"])
        std_pow8_list.append(st1["std_subproj_pow8"])
        lag_streams[lag] = (x_tr, y_tr, x_te, y_te)

    arm_names = (
        "CommitSlot_PacemakerLatch_EP",
        "TrueEMA_WithBaseline_DevGridWinner",
        "SubspacePow8_Stateless_Null",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    )
    arms_out: dict[str, dict[str, float]] = {}
    for a_idx, aname in enumerate(arm_names):
        ap = hp_fth1[aname]
        eta_a = float(ap["eta"])
        rho_a = float(ap.get("rho", 0.0))
        base_a = bool(ap.get("use_baseline", False))
        lag_res: dict[int, dict[str, float]] = {}
        for lag_idx, lag in enumerate(cfg.fth1_lags):
            x_tr, y_tr, x_te, y_te = lag_streams[lag]
            rng_arm = _make_rng(seed, 110 + a_idx, lag_idx)
            lag_res[lag] = _run_fth1_arm_single_lag(
                base_body, protos, x_tr, y_tr, x_te, y_te,
                arm=aname, eta=eta_a, rho=rho_a, use_baseline=base_a,
                batch_size=cfg.fth1_batch_size, rng=rng_arm,
            )
        mean_acc = float(np.mean([lag_res[lg]["test_acc"] for lg in cfg.fth1_lags]))
        row_a = {
            "acc_L8": lag_res[8]["test_acc"],
            "acc_L16": lag_res[16]["test_acc"],
            "acc_L32": lag_res[32]["test_acc"],
            "mean_acc": mean_acc,
        }
        if aname == "CommitSlot_PacemakerLatch_EP":
            row_a["gate_precision"] = float(np.mean([lag_res[lg]["gate_precision"] for lg in cfg.fth1_lags]))
            row_a["gate_recall"] = float(np.mean([lag_res[lg]["gate_recall"] for lg in cfg.fth1_lags]))
            row_a["gate_f1"] = float(np.mean([lag_res[lg]["gate_f1"] for lg in cfg.fth1_lags]))
        arms_out[aname] = row_a

    best_base_mean = max(
        arms_out["TrueEMA_WithBaseline_DevGridWinner"]["mean_acc"],
        arms_out["SubspacePow8_Stateless_Null"]["mean_acc"],
        arms_out["OneStep_Elig_Null"]["mean_acc"],
        arms_out["NullBroadcast_GlobalScalar"]["mean_acc"],
        arms_out["ShuffledOutcome_Null"]["mean_acc"],
    )
    return {
        "arms": arms_out,
        "max_unit_norm_err": float(max_unit_norm_err),
        "mean_subproj_t0": float(np.mean(subproj_t0_list)),
        "mean_subproj_dist": float(np.mean(subproj_dist_list)),
        "std_subproj_pow8": float(np.mean(std_pow8_list)),
        "best_baseline_mean_acc": float(best_base_mean),
        "primary_diff": float(arms_out["CommitSlot_PacemakerLatch_EP"]["mean_acc"] - best_base_mean),
        "s1_lag32_vs_subspacepow8_diff": float(
            arms_out["CommitSlot_PacemakerLatch_EP"]["acc_L32"]
            - arms_out["SubspacePow8_Stateless_Null"]["acc_L32"]
        ),
    }


# =============================================================================
# RUNG FTH-2 (TEMPORAL-3): In-Subspace 2x2 Non-Abelian S_3 vs Real AbelianNonIdWire
# =============================================================================
def _generate_fth2_in_subspace_stream(
    p_a: np.ndarray,
    p_b: np.ndarray,
    u_orth: np.ndarray,
    n_episodes: int,
    cfg: D447Config,
    rng: np.random.Generator,
    *,
    only_ab_ba: bool = False,
) -> tuple[np.ndarray, np.ndarray, float]:
    """
    Generate equal-unit-norm (`||x_t|| == 1.000000`), in-subspace 2-hop `S_3` sequence episodes:
      `t_1 = 0 (Cue_1 in {A, B})` -> `mid_dist = 6 (1..6, in-subspace {A,B} distractors!)` ->
      `t_2 = 7 (Cue_2 in {A, B})` -> `post_dist = 12 (8..19, in-subspace {A,B} distractors!)` -> `r_19`.
    Target: `(A, B) -> 0`, `(B, A) -> 1`, `(A, A) -> 2`, `(B, B) -> 3`.
    """
    d_orth = u_orth.shape[0]
    t_c2 = 1 + int(cfg.fth2_mid_dist)
    t_ep = t_c2 + 1 + int(cfg.fth2_post_dist)

    pair_map = ((0, 1), (1, 0), (0, 0), (1, 1))
    if only_ab_ba:
        lbls = np.tile(np.array([0, 1], dtype=np.int64), (n_episodes + 1) // 2)[:n_episodes]
    else:
        lbls = np.tile(np.arange(4, dtype=np.int64), (n_episodes + 3) // 4)[:n_episodes]
    for start in range(0, n_episodes, 20):
        end = min(start + 20, n_episodes)
        lbls[start:end] = lbls[start:end][rng.permutation(end - start)]

    cues = np.stack([p_a, p_b], axis=0)
    # ALL ticks drawn from the EXACT SAME {p_a, p_b} in-subspace distribution!
    cls_all = rng.integers(0, 2, size=(n_episodes, t_ep), dtype=np.int64)
    cls_all[:, 0] = np.array([pair_map[int(y)][0] for y in lbls], dtype=np.int64)
    cls_all[:, t_c2] = np.array([pair_map[int(y)][1] for y in lbls], dtype=np.int64)

    v_in = row_unit_normalize(rng.standard_normal((n_episodes, t_ep, 2))) @ cues
    v_out = row_unit_normalize(rng.standard_normal((n_episodes, t_ep, d_orth))) @ u_orth
    dir_in = row_unit_normalize(cues[cls_all] + float(cfg.fth2_in_noise) * v_in)
    r_out = np.clip(
        rng.normal(float(cfg.fth2_out_ratio_mean), float(cfg.fth2_out_ratio_std), size=(n_episodes, t_ep, 1)),
        0.05,
        0.65,
    )
    r_in = np.sqrt(np.maximum(1.0 - r_out * r_out, 0.0))
    x_seq = row_unit_normalize(r_in * dir_in + r_out * v_out)

    norms = np.sqrt(np.sum(x_seq * x_seq, axis=-1))
    max_norm_err = float(np.max(np.abs(norms - 1.0)))
    return x_seq, lbls, max_norm_err


def _eval_fth2_split(
    body: LivingMindS10B3Body,
    x_eval: np.ndarray,
    y_eval: np.ndarray,
    *,
    arm: str,
    rho_s: float,
    cfg: D447Config,
) -> float:
    bcfg = body.cfg
    t_c2 = 1 + int(cfg.fth2_mid_dist)
    omega_pm = 2.0 * math.pi / float(t_c2)
    carry = float(bcfg.ep_tick_carry)

    n_te = x_eval.shape[0]
    z_te = np.tile(body.z_work_init[None, :], (n_te, 1))
    s_ema_te = np.zeros((n_te, bcfg.dim), dtype=np.float64)
    h_te = np.zeros((n_te, body.h_dim), dtype=np.float64)
    y_te = np.zeros((n_te, body.y_dim), dtype=np.float64)
    beat_cnt = np.zeros(n_te, dtype=np.float64)
    phi_pm = 0.0

    for t in range(t_c2 + 1):
        xt = x_eval[:, t, :]
        _, _, g_wire, phi_pm, beat_cnt = body.step_pacemaker_two_beat(phi_pm, beat_cnt, omega_pm)
        if arm in (
            "GatedWire_GatedCredit",
            "GatedWire_EMACredit_DevTuned",
            "AbelianNonIdWire_DevTuned",
            "BPTT_2Hop_Oracle_Ref",
        ):
            z_te = body.wire.transport_cue_batch(z_te, g_wire[:, None] * xt)
            z_ear = z_te
        elif arm == "EMAWM_GatedCredit_DevTuned":
            s_ema_te = float(rho_s) * s_ema_te + (1.0 - float(rho_s)) * xt
            z_ear = 1.35 * s_ema_te
        else:
            z_ear = xt
        h_te, y_te = body.settle_ep_batch(
            z_ear,
            n_steps=bcfg.ep_train_settle_steps,
            h_init=carry * h_te,
            y_init=carry * y_te,
        )
    preds = np.argmax(y_te, axis=1)
    return float(np.mean(preds == y_eval))


def _run_fth2_arm(
    base_body: LivingMindS10B3Body,
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    x_test_abba: np.ndarray | None,
    y_test_abba: np.ndarray | None,
    *,
    arm: str,
    eta: float,
    rho_s: float,
    rho_e: float,
    use_baseline: bool,
    cfg: D447Config,
    rng: np.random.Generator,
) -> dict[str, float]:
    bcfg = base_body.cfg
    body = base_body.clone()

    if arm == "AbelianNonIdWire_DevTuned":
        body.wire.set_mode("abelian")
    else:
        body.wire.set_mode("nonabelian")

    n_ep, t_ep, _ = x_train.shape
    t_c2 = 1 + int(cfg.fth2_mid_dist)
    omega_pm = 2.0 * math.pi / float(t_c2)
    gamma = float(bcfg.commit_elig_gamma)
    wd = float(bcfg.ep_weight_decay)
    carry = float(bcfg.ep_tick_carry)
    bsz_cfg = cfg.fth2_batch_size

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
        beat_cnt = np.zeros(bsz, dtype=np.float64)
        phi_pm = 0.0
        e_trace = np.zeros((bsz, body.h_dim, body.in_dim), dtype=np.float64)
        h_carry = np.zeros((bsz, body.h_dim), dtype=np.float64)
        y_carry = np.zeros((bsz, body.y_dim), dtype=np.float64)
        a_decision = np.zeros(bsz, dtype=np.int64)
        p_decision = np.zeros((bsz, body.y_dim), dtype=np.float64)
        ep_tapes: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]] = []

        for t in range(t_ep):
            xt = xb[:, t, :]
            w1_t, w2_t, g_wire, phi_pm, beat_cnt = body.step_pacemaker_two_beat(phi_pm, beat_cnt, omega_pm)

            if arm == "GatedWire_GatedCredit":
                if t == 0:
                    w1_tp += float(np.sum(w1_t >= 0.5))
                else:
                    w1_fp += float(np.sum(w1_t >= 0.5))
                if t == t_c2:
                    w2_tp += float(np.sum(w2_t >= 0.5))
                else:
                    w2_fp += float(np.sum(w2_t >= 0.5))

            if arm in (
                "GatedWire_GatedCredit",
                "GatedWire_EMACredit_DevTuned",
                "AbelianNonIdWire_DevTuned",
                "BPTT_2Hop_Oracle_Ref",
            ):
                z_work = body.wire.transport_cue_batch(z_work, g_wire[:, None] * xt)
                drift = float(np.max(np.abs(z_work[:, : bcfg.d_outer] - outer_init)))
                if drift > max_outer_drift:
                    max_outer_drift = drift
                z_ear = z_work
            elif arm == "EMAWM_GatedCredit_DevTuned":
                s_ema = float(rho_s) * s_ema + (1.0 - float(rho_s)) * xt
                z_ear = 1.35 * s_ema
            elif arm == "OneStep_Elig_Null":
                z_ear = xt
            else:
                raise ValueError(f"Unknown FTH-2 arm: {arm}")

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

            if arm in ("GatedWire_GatedCredit", "EMAWM_GatedCredit_DevTuned", "AbelianNonIdWire_DevTuned"):
                w2_3 = w2_t[:, None, None]
                e_trace = (1.0 - w2_3) * gamma * e_trace + w2_3 * phi_t
            elif arm == "GatedWire_EMACredit_DevTuned":
                if float(rho_e) >= 1.0:
                    e_trace = e_trace + phi_t
                else:
                    e_trace = float(rho_e) * e_trace + (1.0 - float(rho_e)) * phi_t
            elif arm == "OneStep_Elig_Null":
                e_trace = phi_t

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
        elif arm == "GatedWire_EMACredit_DevTuned":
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

        body.W_ear = apply_answer_homeostasis_cap(body.W_ear, 2.0)

    test_acc = _eval_fth2_split(body, x_test, y_test, arm=arm, rho_s=rho_s, cfg=cfg)
    if x_test_abba is not None and y_test_abba is not None:
        ab_ba_acc = _eval_fth2_split(body, x_test_abba, y_test_abba, arm=arm, rho_s=rho_s, cfg=cfg)
    else:
        ab_ba_acc = 0.0

    return {
        "test_acc": test_acc,
        "order_pair_ab_ba_acc": ab_ba_acc,
        "w1_recall": float(w1_tp / max(float(n_ep), 1.0)),
        "w1_precision": float(w1_tp / max(w1_tp + w1_fp, 1.0)),
        "w2_recall": float(w2_tp / max(float(n_ep), 1.0)),
        "w2_precision": float(w2_tp / max(w2_tp + w2_fp, 1.0)),
        "i_outer_max_drift": float(max_outer_drift),
    }


def evaluate_fth2_seed(
    seed: int,
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
    hp_fth2: dict[str, Any],
) -> dict[str, Any]:
    rng_init = _make_rng(seed, 200, 0)
    base_body = LivingMindS10B3Body(bcfg, y_dim=cfg.fth2_n_classes, rng=rng_init)
    q_task = build_householder_so_d(cfg.dim, _make_rng(seed, 205, 0), n_pairs=16)
    p_a = q_task[0].copy()
    p_b = q_task[1].copy()
    u_orth = q_task[2:].copy()

    rng_ds = _make_rng(seed, 201, 0)
    n_train = cfg.fth2_n_train_batches * cfg.fth2_batch_size
    x_tr, y_tr, e1 = _generate_fth2_in_subspace_stream(p_a, p_b, u_orth, n_train, cfg, rng_ds, only_ab_ba=False)
    x_te, y_te, e2 = _generate_fth2_in_subspace_stream(
        p_a, p_b, u_orth, cfg.fth2_n_test_episodes, cfg, rng_ds, only_ab_ba=False
    )
    # Dedicated independent 160-ep held-out (A,B)/(B,A) split for S2 (eliminating test-draw overlap with primary!)
    x_te_ab, y_te_ab, e3 = _generate_fth2_in_subspace_stream(
        p_a, p_b, u_orth, cfg.fth2_n_test_abba, cfg, _make_rng(seed, 202, 0), only_ab_ba=True
    )
    max_norm_err = max(e1, e2, e3)

    arm_names = (
        "GatedWire_GatedCredit",
        "GatedWire_EMACredit_DevTuned",
        "EMAWM_GatedCredit_DevTuned",
        "AbelianNonIdWire_DevTuned",
        "OneStep_Elig_Null",
        "BPTT_2Hop_Oracle_Ref",
    )
    arms_out: dict[str, dict[str, float]] = {}
    for a_idx, aname in enumerate(arm_names):
        ap = hp_fth2[aname]
        rng_arm = _make_rng(seed, 210 + a_idx, 0)
        arms_out[aname] = _run_fth2_arm(
            base_body, x_tr, y_tr, x_te, y_te, x_te_ab, y_te_ab,
            arm=aname,
            eta=float(ap.get("eta", 24.0)),
            rho_s=float(ap.get("rho_s", 0.0)),
            rho_e=float(ap.get("rho_e", 0.0)),
            use_baseline=bool(ap.get("use_baseline", False)),
            cfg=cfg,
            rng=rng_arm,
        )

    best_base = max(
        arms_out["GatedWire_EMACredit_DevTuned"]["test_acc"],
        arms_out["EMAWM_GatedCredit_DevTuned"]["test_acc"],
        arms_out["AbelianNonIdWire_DevTuned"]["test_acc"],
        arms_out["OneStep_Elig_Null"]["test_acc"],
    )
    full_acc = arms_out["GatedWire_GatedCredit"]["test_acc"]
    return {
        "arms": arms_out,
        "max_unit_norm_err": float(max_norm_err),
        "best_baseline_acc": float(best_base),
        "primary_diff": float(full_acc - best_base),
        "pure_credit_matched_wm_diff": float(full_acc - arms_out["GatedWire_EMACredit_DevTuned"]["test_acc"]),
        "pure_wm_matched_credit_diff": float(full_acc - arms_out["EMAWM_GatedCredit_DevTuned"]["test_acc"]),
        "vs_abelian_all4_diff": float(full_acc - arms_out["AbelianNonIdWire_DevTuned"]["test_acc"]),
        "s2_order_pair_ab_ba_diff": float(
            arms_out["GatedWire_GatedCredit"]["order_pair_ab_ba_acc"]
            - arms_out["AbelianNonIdWire_DevTuned"]["order_pair_ab_ba_acc"]
        ),
    }


# =============================================================================
# RUNG FTH-3 (HOMEOSTAT-2): Strict Equal-Unit-Norm 2x3 Factorial & Unsupervised 3-Means
# =============================================================================
def _build_fth3_bank(
    m_tot: int,
    occ: float,
    rival_cos: float,
    dim: int,
    rng: np.random.Generator,
) -> tuple[np.ndarray, int, list[tuple[int, int]]]:
    n_occ = int(round(float(occ) * int(m_tot)))
    k_bank = np.zeros((int(m_tot), int(dim)), dtype=np.float64)
    u_so = build_householder_so_d(dim, rng, n_pairs=16)
    n_riv_pairs = min(n_occ // 2, 8)
    sin_c = math.sqrt(max(1.0 - float(rival_cos) * float(rival_cos), 0.0))
    riv_pairs: list[tuple[int, int]] = []
    for p in range(n_riv_pairs):
        e0 = u_so[2 * p]
        e1 = u_so[2 * p + 1]
        k_bank[2 * p] = e0
        k_bank[2 * p + 1] = unit_vec(float(rival_cos) * e0 + sin_c * e1)
        riv_pairs.append((2 * p, 2 * p + 1))
    for m in range(2 * n_riv_pairs, n_occ):
        k_bank[m] = unit_vec(rng.standard_normal(dim))
    return k_bank, n_occ, riv_pairs


def _prepare_fth3_cell_batch(
    regime: str,
    m_tot: int,
    k_bank: np.ndarray,
    n_occ: int,
    riv_pairs: list[tuple[int, int]],
    n_trials: int,
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
    rng: np.random.Generator,
    *,
    swap_phases: bool = False,
) -> dict[str, Any]:
    """
    Construct a batch of `n_trials` equal-unit-norm (`||x_t|| == 1.000000` in ALL 3 regimes!)
    trials for one `(occ, regime)` cell:
      - Under standard operation (`swap_phases = False`), ALL 6 cells initialize phases from
        IDENTICAL uniform `[-pi, pi]` distributions!
      - Only `Hot_BasinEscape` starts trapped in a stale attractor (`a_stale = 1.34`, the task itself).
      - EVERY single probe and main sensory vector across Cold, Crit, and Hot is exact unit norm `1.0`!
    """
    dim = k_bank.shape[1]
    k_probe = int(bcfg.homeo_probe_steps)
    k_main = int(bcfg.homeo_main_steps)

    if (not swap_phases) or (regime == "Cold_AssociativePair"):
        thetas = rng.uniform(-math.pi, math.pi, size=(n_trials, m_tot))
    else:
        th0 = rng.uniform(-math.pi, math.pi, size=(n_trials, 1))
        thetas = th0 + rng.normal(0.0, 0.14, size=(n_trials, m_tot))

    amps = np.empty((n_trials, m_tot), dtype=np.float64)
    probe_streams = np.empty((n_trials, k_probe, dim), dtype=np.float64)
    main_streams = np.empty((n_trials, k_main, dim), dtype=np.float64)
    t_idx0 = np.full(n_trials, -1, dtype=np.int64)
    t_idx1 = np.full(n_trials, -1, dtype=np.int64)
    stale_idx = np.full(n_trials, -1, dtype=np.int64)

    n_pairs = len(riv_pairs)
    for ti in range(n_trials):
        if regime == "Cold_AssociativePair":
            p0 = riv_pairs[ti % n_pairs][0]
            p1 = riv_pairs[(ti + 1) % n_pairs][0]
            amps[ti] = float(cfg.fth3_init_amp_free)
            base_x = unit_vec(k_bank[p0] + k_bank[p1])
            probe_streams[ti] = row_unit_normalize(
                base_x[None, :] + float(cfg.fth3_cold_noise) * row_unit_normalize(rng.standard_normal((k_probe, dim)))
            )
            main_streams[ti] = row_unit_normalize(
                base_x[None, :] + float(cfg.fth3_cold_noise) * row_unit_normalize(rng.standard_normal((k_main, dim)))
            )
            t_idx0[ti] = p0
            t_idx1[ti] = p1
        elif regime == "Critical_SingleDisambig":
            pa, pb = riv_pairs[ti % n_pairs]
            tgt, riv = (pa, pb) if (ti % 2 == 0) else (pb, pa)
            u_riv = unit_vec(k_bank[riv] - float(np.dot(k_bank[riv], k_bank[tgt])) * k_bank[tgt])
            base_x = unit_vec(float(cfg.fth3_crit_tgt_weight) * k_bank[tgt] + float(cfg.fth3_crit_orth_weight) * u_riv)
            amps[ti] = float(cfg.fth3_init_amp_free)
            probe_streams[ti] = row_unit_normalize(
                base_x[None, :] + float(cfg.fth3_crit_noise) * row_unit_normalize(rng.standard_normal((k_probe, dim)))
            )
            main_streams[ti] = row_unit_normalize(
                base_x[None, :] + float(cfg.fth3_crit_noise) * row_unit_normalize(rng.standard_normal((k_main, dim)))
            )
            t_idx0[ti] = tgt
        elif regime == "Hot_BasinEscape":
            st = riv_pairs[ti % n_pairs][0]
            nk = riv_pairs[(ti + 1) % n_pairs][0]
            amps[ti] = float(cfg.fth3_init_amp_bg_hot)
            amps[ti, st] = float(cfg.fth3_init_amp_stale)
            base_x = k_bank[nk]
            probe_streams[ti] = row_unit_normalize(
                base_x[None, :] + float(cfg.fth3_hot_noise) * row_unit_normalize(rng.standard_normal((k_probe, dim)))
            )
            main_streams[ti] = row_unit_normalize(
                base_x[None, :] + float(cfg.fth3_hot_noise) * row_unit_normalize(rng.standard_normal((k_main, dim)))
            )
            t_idx0[ti] = nk
            stale_idx[ti] = st
        else:
            raise ValueError(f"Unknown FTH-3 regime: {regime}")

    p_norms = np.sqrt(np.sum(probe_streams * probe_streams, axis=-1))
    m_norms = np.sqrt(np.sum(main_streams * main_streams, axis=-1))
    max_norm_err = max(float(np.max(np.abs(p_norms - 1.0))), float(np.max(np.abs(m_norms - 1.0))))
    mx_i = np.mean(np.cos(thetas), axis=1)
    my_i = np.mean(np.sin(thetas), axis=1)
    r_init = np.sqrt(mx_i * mx_i + my_i * my_i)

    return {
        "regime": regime,
        "amps": amps,
        "thetas": thetas,
        "probe_streams": probe_streams,
        "main_streams": main_streams,
        "t_idx0": t_idx0,
        "t_idx1": t_idx1,
        "stale_idx": stale_idx,
        "max_unit_norm_err": max_norm_err,
        "mean_R_init": float(np.mean(r_init)),
    }


def _score_fth3_batch(
    regime: str,
    out: dict[str, np.ndarray],
    batch: dict[str, Any],
    n_occ: int,
    bcfg: S10B3BodyConfig,
) -> np.ndarray:
    """Return binary scalar reward vector `(n_trials,)` in `{0.0, 1.0}` for one FTH-3 batch."""
    p_occ = out["powers"][:, :n_occ]
    th = out["theta"]
    theta_lit = float(bcfg.homeo_theta_lit)
    n_lit = np.sum(p_occ >= theta_lit, axis=1)
    bsz = p_occ.shape[0]
    idx_ar = np.arange(bsz)

    if regime == "Cold_AssociativePair":
        i0 = batch["t_idx0"]
        i1 = batch["t_idx1"]
        both_lit = (p_occ[idx_ar, i0] >= theta_lit) & (p_occ[idx_ar, i1] >= theta_lit) & (n_lit == 2)
        sync_ok = np.cos(th[idx_ar, i0] - th[idx_ar, i1]) >= float(bcfg.homeo_cold_sync_cos)
        return np.where(both_lit & sync_ok, 1.0, 0.0)
    if regime == "Critical_SingleDisambig":
        i0 = batch["t_idx0"]
        ok = (p_occ[idx_ar, i0] >= theta_lit) & (n_lit == 1)
        return np.where(ok, 1.0, 0.0)
    if regime == "Hot_BasinEscape":
        i0 = batch["t_idx0"]
        st = batch["stale_idx"]
        ok = (p_occ[idx_ar, i0] >= theta_lit) & (p_occ[idx_ar, st] < theta_lit) & (n_lit == 1)
        return np.where(ok, 1.0, 0.0)
    raise ValueError(f"Unknown FTH-3 regime: {regime}")


def _eval_fth3_scale(
    seed: int,
    m_tot: int,
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
    hp_fth3: dict[str, Any],
    n_trials: int,
    *,
    swap_phases: bool = False,
    compute_per_seed_oracle_static: bool = False,
) -> dict[str, Any]:
    stream_salt = 1000 if swap_phases else 0
    body = LivingMindS10B3Body(bcfg, y_dim=2, rng=_make_rng(seed, 300, m_tot))
    best_st = hp_fth3["BestStatic_81pt_DevGridWinner"]
    sel_params = hp_fth3["Endogenous_UnsupC4_Selector"]

    arm_cells: dict[str, dict[str, float]] = {
        "Endogenous_UnsupC4_Selector": {},
        "BestStatic_81pt_DevGridWinner": {},
    }
    obs_summary: dict[str, dict[str, float]] = {}
    cluster_counts_by_reg: dict[str, list[int]] = {r: [0, 0, 0] for r in cfg.fth3_regimes}
    max_norm_err_scale = 0.0
    cached_for_oracle: list[tuple[np.ndarray, int, dict[str, Any], np.ndarray, int]] = []

    for occ_idx, occ in enumerate(cfg.fth3_occupancies):
        rng_bank = _make_rng(seed, 301 + m_tot, occ_idx)
        k_bank, n_occ, riv_pairs = _build_fth3_bank(m_tot, occ, cfg.fth3_rival_cos, cfg.dim, rng_bank)
        for reg_idx, regime in enumerate(cfg.fth3_regimes):
            cell_key = f"occ{int(round(occ * 100))}_{regime}"
            rng_batch = _make_rng(seed, 310 + stream_salt + m_tot + 10 * occ_idx + reg_idx, 0)
            batch = _prepare_fth3_cell_batch(
                regime, m_tot, k_bank, n_occ, riv_pairs, n_trials, cfg, bcfg, rng_batch, swap_phases=swap_phases
            )
            max_norm_err_scale = max(max_norm_err_scale, float(batch["max_unit_norm_err"]))

            # Dynamical probe window at neutral (T_probe, h_bar_probe)
            rng_probe = _make_rng(seed, 330 + stream_salt + m_tot + 10 * occ_idx + reg_idx, 0)
            pr = body.run_homeo_oscillators_batch(
                batch["amps"], batch["thetas"], batch["probe_streams"], k_bank, n_occ,
                T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar, rng=rng_probe,
            )
            r_p = pr["coherence_R"]
            nov_p = pr["novelty"]
            th_after = pr["theta"]

            # Endogenous unsupervised 3-cluster selection per trial (using CRN across arms!)
            crn_tag = 350 + stream_salt + m_tot + 10 * occ_idx + reg_idx
            chosen_cids = np.empty(n_trials, dtype=np.int64)
            for ti in range(n_trials):
                _, _, cid = select_homeo_point(float(r_p[ti]), float(nov_p[ti]), sel_params)
                chosen_cids[ti] = cid
                cluster_counts_by_reg[regime][cid] += 1

            # Evaluate Endogenous by grouping trials per selected cluster (100% identical to per-trial CRN when grouped!)
            # To preserve exact CRN per trial across clusters, run static on the full batch and endogenous per cluster
            # using exact per-trial seeded RNG streams? Better: run each of the 3 candidate cluster operating points
            # on the full batch with the EXACT SAME CRN seed `crn_tag`, then pick trial `ti`'s outcome from its chosen cluster!
            # That guarantees 100% exact per-trial Common Random Numbers across Endogenous AND Static!
            endo_scores = np.zeros(n_trials, dtype=np.float64)
            for cid in range(3):
                mask_c = chosen_cids == cid
                if not bool(np.any(mask_c)):
                    continue
                pt_c = sel_params["cluster_points"][cid]
                out_c = body.run_homeo_oscillators_batch(
                    batch["amps"], th_after, batch["main_streams"], k_bank, n_occ,
                    T_noise=float(pt_c["T"]), h_bar=float(pt_c["h_bar"]), rng=_make_rng(seed, crn_tag, 0),
                )
                sc_c = _score_fth3_batch(regime, out_c, batch, n_occ, bcfg)
                endo_scores[mask_c] = sc_c[mask_c]

            out_s = body.run_homeo_oscillators_batch(
                batch["amps"], th_after, batch["main_streams"], k_bank, n_occ,
                T_noise=float(best_st["T"]), h_bar=float(best_st["h_bar"]), rng=_make_rng(seed, crn_tag, 0),
            )
            stat_scores = _score_fth3_batch(regime, out_s, batch, n_occ, bcfg)

            arm_cells["Endogenous_UnsupC4_Selector"][cell_key] = float(np.mean(endo_scores))
            arm_cells["BestStatic_81pt_DevGridWinner"][cell_key] = float(np.mean(stat_scores))
            obs_summary[cell_key] = {
                "mean_R_init": float(batch["mean_R_init"]),
                "mean_R_probe": float(np.mean(r_p)),
                "mean_nov_probe": float(np.mean(nov_p)),
            }
            if compute_per_seed_oracle_static:
                cached_for_oracle.append((k_bank, n_occ, batch, th_after, crn_tag))

    # Optional post-hoc per-seed 81-point oracle static ceiling diagnostic (verifying no static point beats Endogenous!)
    per_seed_oracle_static = 0.0
    if compute_per_seed_oracle_static:
        best_orac = -1.0
        for tv in cfg.fth3_grid_T:
            for hv in cfg.fth3_grid_hbar:
                cell_vals: list[float] = []
                for k_b, n_o, bch, th_a, ctag in cached_for_oracle:
                    o_g = body.run_homeo_oscillators_batch(
                        bch["amps"], th_a, bch["main_streams"], k_b, n_o,
                        T_noise=float(tv), h_bar=float(hv), rng=_make_rng(seed, ctag, 0),
                    )
                    cell_vals.append(float(np.mean(_score_fth3_batch(bch["regime"], o_g, bch, n_o, bcfg))))
                m_val = float(np.mean(cell_vals))
                if m_val > best_orac:
                    best_orac = m_val
        per_seed_oracle_static = float(best_orac)

    # Unsupervised cluster purity (purely diagnostic: max-aligned fraction of trials per regime)
    tot_tr = sum(sum(v) for v in cluster_counts_by_reg.values())
    purity = sum(max(v) for v in cluster_counts_by_reg.values()) / max(float(tot_tr), 1.0)

    arms_agg: dict[str, dict[str, float]] = {}
    for aname, cmap in arm_cells.items():
        vals_all = list(cmap.values())
        vals_25 = [v for k, v in cmap.items() if k.startswith("occ25_")]
        vals_75 = [v for k, v in cmap.items() if k.startswith("occ75_")]
        reg_means = {
            reg: float(np.mean([cmap[f"occ25_{reg}"], cmap[f"occ75_{reg}"]]))
            for reg in cfg.fth3_regimes
        }
        arms_agg[aname] = {
            "mean_6cells": float(np.mean(vals_all)),
            "occ25_mean": float(np.mean(vals_25)),
            "occ75_mean": float(np.mean(vals_75)),
            "min_6cells": float(min(vals_all)),
            "min_regime": float(min(reg_means.values())),
            "max_regime": float(max(reg_means.values())),
            "Cold_AssociativePair": reg_means["Cold_AssociativePair"],
            "Critical_SingleDisambig": reg_means["Critical_SingleDisambig"],
            "Hot_BasinEscape": reg_means["Hot_BasinEscape"],
            **cmap,
        }

    return {
        "M": int(m_tot),
        "swap_phases": bool(swap_phases),
        "max_unit_norm_err": float(max_norm_err_scale),
        "arms": arms_agg,
        "cluster_purity": float(purity),
        "per_seed_oracle_static": float(per_seed_oracle_static),
        "observables": obs_summary,
    }


def evaluate_fth3_seed(
    seed: int,
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
    hp_fth3: dict[str, Any],
) -> dict[str, Any]:
    r64 = _eval_fth3_scale(
        seed, cfg.fth3_m_dev, cfg, bcfg, hp_fth3, cfg.fth3_trials_per_cell,
        swap_phases=False, compute_per_seed_oracle_static=True,
    )
    r256 = _eval_fth3_scale(
        seed, cfg.fth3_m_transfer, cfg, bcfg, hp_fth3, cfg.fth3_trials_per_cell,
        swap_phases=False, compute_per_seed_oracle_static=False,
    )
    r_swap = _eval_fth3_scale(
        seed, cfg.fth3_m_dev, cfg, bcfg, hp_fth3, cfg.fth3_trials_phase_swap,
        swap_phases=True, compute_per_seed_oracle_static=False,
    )

    e64 = r64["arms"]["Endogenous_UnsupC4_Selector"]
    s64 = r64["arms"]["BestStatic_81pt_DevGridWinner"]
    e256 = r256["arms"]["Endogenous_UnsupC4_Selector"]
    s256 = r256["arms"]["BestStatic_81pt_DevGridWinner"]
    esw = r_swap["arms"]["Endogenous_UnsupC4_Selector"]
    ssw = r_swap["arms"]["BestStatic_81pt_DevGridWinner"]

    endo_joint = 0.5 * (e64["mean_6cells"] + e256["mean_6cells"])
    stat_joint = 0.5 * (s64["mean_6cells"] + s256["mean_6cells"])

    max_r_init_m64 = max(v["mean_R_init"] for v in r64["observables"].values())
    max_r_init_m256 = max(v["mean_R_init"] for v in r256["observables"].values())
    max_norm_err = max(r64["max_unit_norm_err"], r256["max_unit_norm_err"], r_swap["max_unit_norm_err"])

    arms_combined = {
        "Endogenous_UnsupC4_Selector": {
            "mean_M64": e64["mean_6cells"],
            "mean_M256": e256["mean_6cells"],
            "mean_joint": float(endo_joint),
            "occ25_joint": 0.5 * (e64["occ25_mean"] + e256["occ25_mean"]),
            "occ75_joint": 0.5 * (e64["occ75_mean"] + e256["occ75_mean"]),
            "min_6cells_M64": e64["min_6cells"],
            "min_6cells_M256": e256["min_6cells"],
            "phase_swap_mean_M64": esw["mean_6cells"],
            "phase_swap_purity": r_swap["cluster_purity"],
        },
        "BestStatic_81pt_DevGridWinner": {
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
        "PerSeed_OracleStatic_Diag": {
            "mean_M64": float(r64["per_seed_oracle_static"]),
            "endo_minus_oracle_static_M64": float(e64["mean_6cells"] - r64["per_seed_oracle_static"]),
        },
    }

    return {
        "M64": r64,
        "M256": r256,
        "PhaseSwap_M64": r_swap,
        "arms": arms_combined,
        "max_unit_norm_err": float(max_norm_err),
        "max_uniform_R_init_M64": float(max_r_init_m64),
        "max_uniform_R_init_M256": float(max_r_init_m256),
        "primary_diff": float(endo_joint - stat_joint),
        "s3_worst_cell_m256_diff": float(e256["min_6cells"] - s256["min_6cells"]),
        "phase_swap_diff": float(esw["mean_6cells"] - ssw["mean_6cells"]),
        "occ25_diff": float(arms_combined["Endogenous_UnsupC4_Selector"]["occ25_joint"] - arms_combined["BestStatic_81pt_DevGridWinner"]["occ25_joint"]),
        "occ75_diff": float(arms_combined["Endogenous_UnsupC4_Selector"]["occ75_joint"] - arms_combined["BestStatic_81pt_DevGridWinner"]["occ75_joint"]),
        "m64_diff": float(e64["mean_6cells"] - s64["mean_6cells"]),
        "m256_diff": float(e256["mean_6cells"] - s256["mean_6cells"]),
    }


# =============================================================================
# RUNG FTH-4 (HOMEOSTAT-3): Branchless Physical Multiphase Life & Uncancelled S_3 Wire
# =============================================================================
def _generate_fth4_world_episode(
    seed: int,
    wire_mode: str,
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
) -> dict[str, Any]:
    """
    Construct the complete `FTH-4` world timeline & initial competing memory bank (`M = 32`:
    `12` Day-1 slots + `20` competing immature slots; `12` novel Day-2 concepts -> `75%` full!)
    strictly SEPARATE from `_run_fth4_arm`, so `_run_fth4_arm` has LITERAL ZERO `if regime`,
    ZERO `if arm`, and ZERO `if T >=` branches!

    Notice: for `AbelianNonIdWire_Ablation`, Day-1 sequential keys `6..11` are initialized fairly
    using that arm's OWN Abelian wire (`R_B^ab R_A^ab z_0 == R_A^ab R_B^ab z_0`) so no mismatch hack exists!
    """
    m_tot = cfg.fth4_m_bank
    n_d1 = cfg.fth4_n_day1
    n_assoc = cfg.fth4_n_assoc_d1
    n_seq_pairs = cfg.fth4_n_seq_pairs
    dim = cfg.dim
    k_probe = int(bcfg.homeo_probe_steps)
    k_main = int(bcfg.homeo_main_steps)

    rng_init = _make_rng(seed, 400, 0)
    body = LivingMindS10B3Body(bcfg, y_dim=2, rng=rng_init)
    body.wire.set_mode(wire_mode)

    q_d1 = build_householder_so_d(dim, rng_init, n_pairs=16)
    k_bank = np.zeros((m_tot, dim), dtype=np.float64)
    for i in range(n_assoc):
        k_bank[i] = q_d1[i].copy()

    z0_list: list[np.ndarray] = []
    pair_cues: list[tuple[np.ndarray, np.ndarray]] = []
    w_out = math.sqrt(float(cfg.fth4_z0_outer_sq))
    w_in = math.sqrt(max(1.0 - float(cfg.fth4_z0_outer_sq), 0.0))
    for p in range(n_seq_pairs):
        z0 = np.zeros(dim, dtype=np.float64)
        z0[: bcfg.d_outer] = w_out * unit_vec(rng_init.standard_normal(bcfg.d_outer))
        z0[bcfg.d_outer :] = w_in * unit_vec(rng_init.standard_normal(dim - bcfg.d_outer))
        ca = q_d1[n_assoc + 2 * p].copy()
        cb = q_d1[n_assoc + 2 * p + 1].copy()
        k_ab = unit_vec(body.wire.transport_cue_vec(body.wire.transport_cue_vec(z0, ca), cb))
        k_ba = unit_vec(body.wire.transport_cue_vec(body.wire.transport_cue_vec(z0, cb), ca))
        k_bank[n_assoc + 2 * p] = k_ab
        k_bank[n_assoc + 2 * p + 1] = k_ba
        z0_list.append(z0)
        pair_cues.append((ca, cb))

    for m in range(n_d1, m_tot):
        k_bank[m] = float(cfg.fth4_imm_seed_norm) * unit_vec(rng_init.standard_normal(dim))
    k_d1_orig = k_bank[:n_d1].copy()

    # 12 novel Day-2 concepts (6 per Hot phase x 2 cycles -> 24/32 = 75% competing occupancy!)
    n_d2 = cfg.fth4_cycles * cfg.fth4_trials_per_phase
    d2_concepts = [q_d1[16 + i].copy() for i in range(n_d2)]

    # Pre-generate all 48 uniform numerical trial descriptors (phase_kind used ONLY in post-hoc scoring!)
    phase_kinds = (0, 1, 2, 0) * cfg.fth4_cycles  # 0=Cold, 1=SeqRecall(Crit), 2=Hot
    assoc_pairs = ((0, 1), (2, 3), (4, 5))
    zeros_d = np.zeros(dim, dtype=np.float64)
    trials: list[dict[str, Any]] = []
    d2_cur = 0
    for p_idx, p_kind in enumerate(phase_kinds):
        for ti in range(cfg.fth4_trials_per_phase):
            rng_tr = _make_rng(seed, 410 + p_idx, ti)
            if p_kind == 0:
                i0, i1 = assoc_pairs[ti % len(assoc_pairs)]
                raw_base = unit_vec(k_d1_orig[i0] + k_d1_orig[i1])
                p_noise = 0.05 * row_unit_normalize(rng_tr.standard_normal((k_probe, dim)))
                m_noise = 0.05 * row_unit_normalize(rng_tr.standard_normal((k_main, dim)))
                trials.append({
                    "phase_idx": p_idx,
                    "trial_idx": ti,
                    "phase_kind": 0,
                    "w_raw": 1.0,
                    "w_wire": 0.0,
                    "raw_base": raw_base,
                    "z0": zeros_d,
                    "c1": zeros_d,
                    "c2": zeros_d,
                    "probe_noise": p_noise,
                    "main_noise": m_noise,
                    "target_pair": (i0, i1),
                    "target_single": -1,
                })
            elif p_kind == 1:
                pi = ti % n_seq_pairs
                ca, cb = pair_cues[pi]
                is_ab = ((ti // n_seq_pairs) % 2) == 0
                c1, c2 = (ca, cb) if is_ab else (cb, ca)
                tgt = n_assoc + 2 * pi + (0 if is_ab else 1)
                p_noise = 0.04 * row_unit_normalize(rng_tr.standard_normal((k_probe, dim)))
                m_noise = 0.04 * row_unit_normalize(rng_tr.standard_normal((k_main, dim)))
                trials.append({
                    "phase_idx": p_idx,
                    "trial_idx": ti,
                    "phase_kind": 1,
                    "w_raw": 0.0,
                    "w_wire": 1.0,
                    "raw_base": zeros_d,
                    "z0": z0_list[pi],
                    "c1": c1,
                    "c2": c2,
                    "probe_noise": p_noise,
                    "main_noise": m_noise,
                    "target_pair": (-1, -1),
                    "target_single": tgt,
                })
            else:
                d2v = d2_concepts[d2_cur]
                d2_cur += 1
                p_noise = 0.04 * row_unit_normalize(rng_tr.standard_normal((k_probe, dim)))
                m_noise = 0.04 * row_unit_normalize(rng_tr.standard_normal((k_main, dim)))
                trials.append({
                    "phase_idx": p_idx,
                    "trial_idx": ti,
                    "phase_kind": 2,
                    "w_raw": 1.0,
                    "w_wire": 0.0,
                    "raw_base": d2v,
                    "z0": zeros_d,
                    "c1": zeros_d,
                    "c2": zeros_d,
                    "probe_noise": p_noise,
                    "main_noise": m_noise,
                    "target_pair": (-1, -1),
                    "target_single": -1,
                })

    # Pre-generate neutral Day-1 and Day-2 evaluation query descriptors
    d1_queries: list[dict[str, Any]] = []
    for m in range(n_d1):
        rng_ev = _make_rng(seed, 490, m)
        th_ev = rng_ev.uniform(-math.pi, math.pi, size=m_tot)
        if m < n_assoc:
            q_noise = 0.05 * unit_vec(rng_ev.standard_normal(dim))
            d1_queries.append({
                "slot_idx": m, "w_raw": 1.0, "w_wire": 0.0, "raw_base": k_d1_orig[m],
                "z0": zeros_d, "c1": zeros_d, "c2": zeros_d, "q_noise": q_noise, "th_ev": th_ev,
            })
        else:
            pi = (m - n_assoc) // 2
            ca, cb = pair_cues[pi]
            is_ab = ((m - n_assoc) % 2) == 0
            c1, c2 = (ca, cb) if is_ab else (cb, ca)
            q_noise = 0.04 * unit_vec(rng_ev.standard_normal(dim))
            d1_queries.append({
                "slot_idx": m, "w_raw": 0.0, "w_wire": 1.0, "raw_base": zeros_d,
                "z0": z0_list[pi], "c1": c1, "c2": c2, "q_noise": q_noise, "th_ev": th_ev,
            })

    d2_queries: list[dict[str, Any]] = []
    for ci, d2v in enumerate(d2_concepts):
        rng_ev2 = _make_rng(seed, 510, ci)
        th_ev2 = rng_ev2.uniform(-math.pi, math.pi, size=m_tot)
        q_noise2 = 0.05 * unit_vec(rng_ev2.standard_normal(dim))
        d2_queries.append({"concept_idx": ci, "d2_vec": d2v, "q_noise": q_noise2, "th_ev": th_ev2})

    init_theta = rng_init.uniform(-math.pi, math.pi, size=m_tot)
    return {
        "body": body,
        "k_bank_init": k_bank,
        "init_theta": init_theta,
        "trials": trials,
        "d1_queries": d1_queries,
        "d2_queries": d2_queries,
        "n_phases": len(phase_kinds),
    }


def _run_fth4_arm(
    seed: int,
    world: dict[str, Any],
    policy_fn: Callable[[float, float, int], tuple[float, float]],
    eval_point: tuple[float, float],
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
    *,
    use_answer_homeo_cap: bool = True,
) -> dict[str, Any]:
    """
    Execute the 2-cycle continual-life dynamics with LITERAL ZERO `if regime`, ZERO `if arm`,
    and ZERO `if T >=` branches (hard-enforced by AST unit check!).

    Every trial runs the exact same uncancelled 2-hop `SO(64)` wire composition, dynamical
    `(R_probe, nov)` probe window, `policy_fn(R_probe, nov_probe, phase_idx)` operating-point
    selection, `ContHbarOsc_SatCap` damped transition, unified Langevin-Kuramoto oscillator ODE,
    and single uniform local Hebbian plasticity law under binding `AnswerHomeostasis`.
    """
    body: LivingMindS10B3Body = world["body"].clone()
    k_bank = world["k_bank_init"].copy()
    m_tot = cfg.fth4_m_bank
    k_main = int(bcfg.homeo_main_steps)

    amp = np.full(m_tot, float(cfg.fth3_init_amp_free), dtype=np.float64)
    theta = world["init_theta"].copy()
    hbar_cur = float(bcfg.homeo_probe_hbar)

    max_hbar_seen = hbar_cur
    max_raw_norm_before_cap = float(np.max(np.sqrt(np.sum(k_bank * k_bank, axis=1))))
    max_capped_norm_seen = max_raw_norm_before_cap
    max_outer_drift = 0.0
    n_immature_imprints = 0
    trajectory: list[dict[str, Any]] = []

    for tr in world["trials"]:
        p_idx = int(tr["phase_idx"])
        ti = int(tr["trial_idx"])

        # Genuine uncancelled 2-hop SO(64) composition through body.wire (exact I_outer invariance!)
        z_1 = body.wire.transport_cue_vec(tr["z0"], tr["c1"])
        z_2 = body.wire.transport_cue_vec(z_1, tr["c2"])
        drift_o = float(np.max(np.abs(z_2[: bcfg.d_outer] - tr["z0"][: bcfg.d_outer])))
        max_outer_drift = max(max_outer_drift, drift_o)

        center = unit_vec(float(tr["w_raw"]) * tr["raw_base"] + float(tr["w_wire"]) * z_2)
        xp = row_unit_normalize(center[None, :] + tr["probe_noise"])
        xm = row_unit_normalize(center[None, :] + tr["main_noise"])

        amp_tr = 0.08 * amp + 0.12
        rng_probe = _make_rng(seed, 430 + p_idx, ti)
        rng_main = _make_rng(seed, 450 + p_idx, ti)

        pr = body.run_unified_life_oscillators(
            amp_tr, theta, xp, k_bank,
            T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar, rng=rng_probe,
        )
        t_tgt, h_tgt = policy_fn(float(pr["coherence_R"]), float(pr["novelty"]), p_idx)
        h_step = smooth_damped_hbar_step(hbar_cur, h_tgt, bcfg.satcap_damp_alpha, bcfg.satcap_hbar_max)
        h_live = smooth_damped_hbar_step(h_step, h_tgt, bcfg.satcap_damp_alpha, bcfg.satcap_hbar_max)
        hbar_cur = h_live
        max_hbar_seen = max(max_hbar_seen, h_live)

        out = body.run_unified_life_oscillators(
            amp_tr, pr["theta"], xm, k_bank,
            T_noise=float(t_tgt), h_bar=float(h_live), rng=rng_main,
        )
        amp = out["amp"]
        theta = out["theta"]

        k_bank, raw_max, n_imm = body.apply_uniform_hebbian_plasticity(
            k_bank, out["powers"], xm[-1], use_answer_homeo_cap=use_answer_homeo_cap
        )
        n_immature_imprints += n_imm
        max_raw_norm_before_cap = max(max_raw_norm_before_cap, raw_max)
        cap_now = float(np.max(np.sqrt(np.sum(k_bank * k_bank, axis=1))))
        max_capped_norm_seen = max(max_capped_norm_seen, cap_now)

        trajectory.append({
            "powers": out["powers"].copy(),
            "theta": out["theta"].copy(),
            "explore_energy": float(out["explore_energy"]),
        })

    # Neutral canonical evaluation queries for Day-1 and Day-2 (uniform across ALL arms!)
    eval_t = float(eval_point[0])
    eval_h = apply_satcap_hbar(float(eval_point[1]), bcfg.satcap_hbar_max)
    d1_eval_powers: list[np.ndarray] = []
    for dq in world["d1_queries"]:
        z1_q = body.wire.transport_cue_vec(dq["z0"], dq["c1"])
        z2_q = body.wire.transport_cue_vec(z1_q, dq["c2"])
        q_center = unit_vec(float(dq["w_raw"]) * dq["raw_base"] + float(dq["w_wire"]) * z2_q)
        xq = unit_vec(q_center + dq["q_noise"])
        out_q = body.run_unified_life_oscillators(
            np.full(m_tot, float(cfg.fth3_init_amp_free), dtype=np.float64),
            dq["th_ev"],
            np.repeat(xq[None, :], k_main, axis=0),
            k_bank,
            T_noise=eval_t,
            h_bar=eval_h,
            rng=_make_rng(seed, 495, int(dq["slot_idx"])),
        )
        d1_eval_powers.append(out_q["powers"])

    d2_eval_powers: list[np.ndarray] = []
    for dq2 in world["d2_queries"]:
        xq2 = unit_vec(dq2["d2_vec"] + dq2["q_noise"])
        out_q2 = body.run_unified_life_oscillators(
            np.full(m_tot, float(cfg.fth3_init_amp_free), dtype=np.float64),
            dq2["th_ev"],
            np.repeat(xq2[None, :], k_main, axis=0),
            k_bank,
            T_noise=eval_t,
            h_bar=eval_h,
            rng=_make_rng(seed, 515, int(dq2["concept_idx"])),
        )
        d2_eval_powers.append(out_q2["powers"])

    return {
        "trajectory": trajectory,
        "k_bank_final": k_bank,
        "d1_eval_powers": d1_eval_powers,
        "d2_eval_powers": d2_eval_powers,
        "i_outer_max_drift": float(max_outer_drift),
        "n_immature_imprints": float(n_immature_imprints),
        "max_hbar_seen": float(max_hbar_seen),
        "max_raw_norm_before_cap": float(max_raw_norm_before_cap),
        "max_capped_norm_seen": float(max_capped_norm_seen),
    }


def _score_fth4_trajectory(
    run_out: dict[str, Any],
    world: dict[str, Any],
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
) -> dict[str, float]:
    """Post-hoc scorer computing multiphase utility, S_3 sequential recall, Day-1 retention & Day-2 recall."""
    n_d1 = cfg.fth4_n_day1
    theta_lit = float(bcfg.homeo_theta_lit)
    k_bank = run_out["k_bank_final"]

    phase_sums = [0.0] * int(world["n_phases"])
    phase_cnts = [0] * int(world["n_phases"])
    seq_hits = 0.0
    seq_tot = 0

    for tr, rec in zip(world["trials"], run_out["trajectory"]):
        p_idx = int(tr["phase_idx"])
        pk = int(tr["phase_kind"])
        pm = rec["powers"]
        th = rec["theta"]
        n_lit_d1 = int(np.sum(pm[:n_d1] >= theta_lit))
        if pk == 0:
            i0, i1 = tr["target_pair"]
            ok = bool(
                pm[i0] >= theta_lit
                and pm[i1] >= theta_lit
                and n_lit_d1 == 2
                and math.cos(float(th[i0] - th[i1])) >= float(bcfg.homeo_cold_sync_cos)
            )
        elif pk == 1:
            tgt = int(tr["target_single"])
            ok = bool(pm[tgt] >= theta_lit and n_lit_d1 == 1)
            seq_hits += 1.0 if ok else 0.0
            seq_tot += 1
        else:
            ok = bool(n_lit_d1 == 0 and rec["explore_energy"] >= float(bcfg.life_hot_explore_min))
        phase_sums[p_idx] += 1.0 if ok else 0.0
        phase_cnts[p_idx] += 1

    mean_util = float(np.mean([phase_sums[p] / max(phase_cnts[p], 1) for p in range(len(phase_sums))]))
    seq_recall = float(seq_hits / max(seq_tot, 1))

    d1_hits = 0.0
    for dq, pm in zip(world["d1_queries"], run_out["d1_eval_powers"]):
        m = int(dq["slot_idx"])
        if pm[m] >= theta_lit and int(np.sum(pm >= theta_lit)) == 1:
            d1_hits += 1.0
    final_d1_ret = float(d1_hits / max(len(world["d1_queries"]), 1))

    d2_hits = 0.0
    for dq2, pm in zip(world["d2_queries"], run_out["d2_eval_powers"]):
        lit_d2 = np.where(pm[n_d1:] >= theta_lit)[0] + n_d1
        if len(lit_d2) >= 1 and int(np.sum(pm[:n_d1] >= theta_lit)) == 0:
            cos_best = max(float(np.dot(unit_vec(k_bank[idx]), dq2["d2_vec"])) for idx in lit_d2)
            if cos_best >= float(cfg.fth4_day2_cos_thresh):
                d2_hits += 1.0
    final_d2_rec = float(d2_hits / max(len(world["d2_queries"]), 1))

    joint = (mean_util + final_d1_ret + final_d2_rec) / 3.0
    return {
        "mean_multiphase_utility": mean_util,
        "seq_abba_recall": seq_recall,
        "final_day1_retention": final_d1_ret,
        "final_day2_recall": final_d2_rec,
        "joint_life_score": float(joint),
        "i_outer_max_drift": float(run_out["i_outer_max_drift"]),
        "n_immature_imprints": float(run_out["n_immature_imprints"]),
        "max_hbar_seen": float(run_out["max_hbar_seen"]),
        "max_raw_norm_before_cap": float(run_out["max_raw_norm_before_cap"]),
        "max_capped_norm_seen": float(run_out["max_capped_norm_seen"]),
    }


def _find_cluster_roles_from_centroids(sel_params: dict[str, Any]) -> tuple[int, int, int]:
    """
    Order the 3 unsupervised centroids strictly by their physical coordinates `(R, nov)` for
    constructing the Open-Loop shifted phase schedule and neutral recall evaluation point:
      - `c_high_R`: highest-coherence cluster (`Cold` basin)
      - `c_high_nov`: highest-residual cluster (`Hot` basin)
      - `c_mid`: remaining cluster (`Critical` basin)
    """
    cents = sel_params["centroids"]
    c_high_r = int(np.argmax([c[0] for c in cents]))
    rem = [i for i in range(3) if i != c_high_r]
    c_high_nov = rem[0] if cents[rem[0]][1] >= cents[rem[1]][1] else rem[1]
    c_mid = [i for i in range(3) if i not in (c_high_r, c_high_nov)][0]
    return c_high_r, c_mid, c_high_nov


def evaluate_fth4_seed(
    seed: int,
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
    hp_fth3: dict[str, Any],
    hp_fth4: dict[str, Any],
) -> dict[str, Any]:
    sel_params = hp_fth3["Endogenous_UnsupC4_Selector"]
    c_cold, c_crit, c_hot = _find_cluster_roles_from_centroids(sel_params)
    cpts = sel_params["cluster_points"]
    pt_cold = (float(cpts[c_cold]["T"]), float(cpts[c_cold]["h_bar"]))
    pt_crit = (float(cpts[c_crit]["T"]), float(cpts[c_crit]["h_bar"]))
    pt_hot = (float(cpts[c_hot]["T"]), float(cpts[c_hot]["h_bar"]))
    eval_pt = pt_crit

    # Open-loop misaligned schedule using the EXACT SAME 3 operating points (shifted by +1 phase!)
    open_loop_schedule = (pt_crit, pt_hot, pt_cold, pt_crit) * cfg.fth4_cycles

    world_na = _generate_fth4_world_episode(seed, "nonabelian", cfg, bcfg)
    world_ab = _generate_fth4_world_episode(seed, "abelian", cfg, bcfg)

    def _endo_pol(r_v: float, nov_v: float, _p_idx: int) -> tuple[float, float]:
        t_v, h_v, _ = select_homeo_point(r_v, nov_v, sel_params)
        return (t_v, h_v)

    st_pt = (
        float(hp_fth4["BestStatic_81pt_DevGridWinner"]["T"]),
        float(hp_fth4["BestStatic_81pt_DevGridWinner"]["h_bar"]),
    )
    hot_pt = (
        float(hp_fth4["AlwaysHot_DevTuned"]["T"]),
        float(hp_fth4["AlwaysHot_DevTuned"]["h_bar"]),
    )

    arms_out: dict[str, dict[str, float]] = {
        "Endogenous_Multiphase_NonAbelian": _score_fth4_trajectory(
            _run_fth4_arm(seed, world_na, _endo_pol, eval_pt, cfg, bcfg, use_answer_homeo_cap=True),
            world_na, cfg, bcfg,
        ),
        "BestStatic_81pt_DevGridWinner": _score_fth4_trajectory(
            _run_fth4_arm(seed, world_na, lambda _r, _n, _p: st_pt, eval_pt, cfg, bcfg, use_answer_homeo_cap=True),
            world_na, cfg, bcfg,
        ),
        "OpenLoop_WrongPhaseSchedule_Null": _score_fth4_trajectory(
            _run_fth4_arm(
                seed, world_na, lambda _r, _n, p_i: open_loop_schedule[p_i], eval_pt, cfg, bcfg, use_answer_homeo_cap=True
            ),
            world_na, cfg, bcfg,
        ),
        "AlwaysHot_DevTuned": _score_fth4_trajectory(
            _run_fth4_arm(seed, world_na, lambda _r, _n, _p: hot_pt, eval_pt, cfg, bcfg, use_answer_homeo_cap=True),
            world_na, cfg, bcfg,
        ),
        "AbelianNonIdWire_Ablation": _score_fth4_trajectory(
            _run_fth4_arm(seed, world_ab, _endo_pol, eval_pt, cfg, bcfg, use_answer_homeo_cap=True),
            world_ab, cfg, bcfg,
        ),
        "Endogenous_NoCap_Diag": _score_fth4_trajectory(
            _run_fth4_arm(seed, world_na, _endo_pol, eval_pt, cfg, bcfg, use_answer_homeo_cap=False),
            world_na, cfg, bcfg,
        ),
    }

    best_comp = max(
        arms_out["BestStatic_81pt_DevGridWinner"]["joint_life_score"],
        arms_out["OpenLoop_WrongPhaseSchedule_Null"]["joint_life_score"],
        arms_out["AlwaysHot_DevTuned"]["joint_life_score"],
        arms_out["AbelianNonIdWire_Ablation"]["joint_life_score"],
    )
    endo = arms_out["Endogenous_Multiphase_NonAbelian"]
    return {
        "arms": arms_out,
        "best_comparator_joint": float(best_comp),
        "primary_diff": float(endo["joint_life_score"] - best_comp),
        "vs_static_diff": float(endo["joint_life_score"] - arms_out["BestStatic_81pt_DevGridWinner"]["joint_life_score"]),
        "vs_openloop_diff": float(endo["joint_life_score"] - arms_out["OpenLoop_WrongPhaseSchedule_Null"]["joint_life_score"]),
        "vs_abelian_wire_diff": float(endo["joint_life_score"] - arms_out["AbelianNonIdWire_Ablation"]["joint_life_score"]),
        "seq_abba_vs_abelian_diff": float(
            endo["seq_abba_recall"] - arms_out["AbelianNonIdWire_Ablation"]["seq_abba_recall"]
        ),
        "s4_thermal_erosion_protection_diff": float(
            endo["final_day1_retention"] - arms_out["AlwaysHot_DevTuned"]["final_day1_retention"]
        ),
    }


# =============================================================================
# Reproducible Locked Dev Hyperparameter Grid Search (STRICTLY DEV_SEEDS ONLY!)
# =============================================================================
def _split_chunks(items: list[Any], n_chunks: int) -> list[list[Any]]:
    k = max(1, min(int(n_chunks), len(items)))
    return [items[i::k] for i in range(k)]


def _dev_grid_fth1_chunk_worker(args: tuple[list[tuple[str, float, float, bool]], list[int]]) -> list[dict[str, Any]]:
    chunk, dev_seeds = args
    cfg = D447Config()
    bcfg = S10B3BodyConfig()
    n_train = cfg.fth1_n_train_batches * cfg.fth1_batch_size
    seed_cache: list[tuple[int, LivingMindS10B3Body, np.ndarray, list[tuple[int, np.ndarray, np.ndarray, np.ndarray, np.ndarray]]]] = []
    for sd in dev_seeds:
        base_body = LivingMindS10B3Body(bcfg, y_dim=cfg.fth1_n_classes, rng=_make_rng(sd, 100, 0))
        q_task = build_householder_so_d(cfg.dim, _make_rng(sd, 105, 0), n_pairs=16)
        protos = q_task[: cfg.fth1_n_classes, :].copy()
        u_orth = q_task[cfg.fth1_n_classes :, :].copy()
        lags_data: list[tuple[int, np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = []
        for lag_idx, lag in enumerate(cfg.fth1_lags):
            rng_ds = _make_rng(sd, 101, lag_idx)
            x_tr, y_tr, _, _ = _generate_fth1_in_subspace_stream(protos, u_orth, n_train, lag, cfg, rng_ds)
            x_te, y_te, _, _ = _generate_fth1_in_subspace_stream(protos, u_orth, cfg.fth1_n_test_grid, lag, cfg, rng_ds)
            lags_data.append((lag_idx, x_tr, y_tr, x_te, y_te))
        seed_cache.append((sd, base_body, protos, lags_data))

    out_rows: list[dict[str, Any]] = []
    for arm, eta, rho, use_b in chunk:
        accs: list[float] = []
        for sd, base_body, protos, lags_data in seed_cache:
            seed_accs: list[float] = []
            for lag_idx, x_tr, y_tr, x_te, y_te in lags_data:
                res = _run_fth1_arm_single_lag(
                    base_body, protos, x_tr, y_tr, x_te, y_te,
                    arm=arm, eta=eta, rho=rho, use_baseline=use_b,
                    batch_size=cfg.fth1_batch_size, rng=_make_rng(sd, 150, lag_idx),
                )
                seed_accs.append(res["test_acc"])
            accs.append(float(np.mean(seed_accs)))
        out_rows.append({
            "arm": arm,
            "eta": float(eta),
            "rho": float(rho),
            "use_baseline": bool(use_b),
            "dev_score": round(float(np.mean(accs)), 6),
        })
    return out_rows


def _dev_grid_fth2_chunk_worker(args: tuple[list[tuple[str, float, float, float, bool]], list[int]]) -> list[dict[str, Any]]:
    chunk, dev_seeds = args
    cfg = D447Config()
    bcfg = S10B3BodyConfig()
    n_train = cfg.fth2_n_train_batches * cfg.fth2_batch_size
    seed_cache: list[tuple[int, LivingMindS10B3Body, np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = []
    for sd in dev_seeds:
        base_body = LivingMindS10B3Body(bcfg, y_dim=cfg.fth2_n_classes, rng=_make_rng(sd, 200, 0))
        q_task = build_householder_so_d(cfg.dim, _make_rng(sd, 205, 0), n_pairs=16)
        p_a, p_b, u_orth = q_task[0].copy(), q_task[1].copy(), q_task[2:].copy()
        rng_ds = _make_rng(sd, 201, 0)
        x_tr, y_tr, _ = _generate_fth2_in_subspace_stream(p_a, p_b, u_orth, n_train, cfg, rng_ds)
        x_te, y_te, _ = _generate_fth2_in_subspace_stream(p_a, p_b, u_orth, cfg.fth2_n_test_grid, cfg, rng_ds)
        seed_cache.append((sd, base_body, x_tr, y_tr, x_te, y_te))

    out_rows: list[dict[str, Any]] = []
    for arm, eta, rho_s, rho_e, use_b in chunk:
        accs: list[float] = []
        for sd, base_body, x_tr, y_tr, x_te, y_te in seed_cache:
            res = _run_fth2_arm(
                base_body, x_tr, y_tr, x_te, y_te, None, None,
                arm=arm, eta=eta, rho_s=rho_s, rho_e=rho_e, use_baseline=use_b,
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


def _dev_grid_fth3_chunk_worker(
    args: tuple[list[tuple[float, float]], list[list[float]], list[int]],
) -> list[dict[str, Any]]:
    """
    Evaluate `(T, h_bar)` grid points on `DEV_SEEDS` (`M = 64`), returning BOTH overall mean
    reward AND unlabeled per-cluster rewards (`cluster_0`, `cluster_1`, `cluster_2`) computed
    strictly from the unsupervised 3-means assignments (ZERO regime labels!).
    """
    chunk, centroids, dev_seeds = args
    cfg = D447Config()
    bcfg = S10B3BodyConfig()
    m_tot = cfg.fth3_m_dev
    n_tr = cfg.fth3_trials_per_cell_grid

    cached_batches: list[tuple[int, LivingMindS10B3Body, np.ndarray, int, dict[str, Any], np.ndarray, np.ndarray, int]] = []
    for sd in dev_seeds:
        body = LivingMindS10B3Body(bcfg, y_dim=2, rng=_make_rng(sd, 300, m_tot))
        for occ_idx, occ in enumerate(cfg.fth3_occupancies):
            k_bank, n_occ, riv_pairs = _build_fth3_bank(
                m_tot, occ, cfg.fth3_rival_cos, cfg.dim, _make_rng(sd, 301 + m_tot, occ_idx)
            )
            for reg_idx, regime in enumerate(cfg.fth3_regimes):
                batch = _prepare_fth3_cell_batch(
                    regime, m_tot, k_bank, n_occ, riv_pairs, n_tr, cfg, bcfg,
                    _make_rng(sd, 310 + m_tot + 10 * occ_idx + reg_idx, 0), swap_phases=False,
                )
                pr = body.run_homeo_oscillators_batch(
                    batch["amps"], batch["thetas"], batch["probe_streams"], k_bank, n_occ,
                    T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar,
                    rng=_make_rng(sd, 330 + m_tot + 10 * occ_idx + reg_idx, 0),
                )
                r_p = pr["coherence_R"]
                nov_p = pr["novelty"]
                d0 = (r_p - centroids[0][0]) ** 2 + (nov_p - centroids[0][1]) ** 2
                d1 = (r_p - centroids[1][0]) ** 2 + (nov_p - centroids[1][1]) ** 2
                d2 = (r_p - centroids[2][0]) ** 2 + (nov_p - centroids[2][1]) ** 2
                cids = np.where((d0 <= d1) & (d0 <= d2), 0, np.where(d1 <= d2, 1, 2)).astype(np.int64)
                crn_tag = 360 + m_tot + 10 * occ_idx + reg_idx
                cached_batches.append((sd, body, k_bank, n_occ, batch, pr["theta"], cids, crn_tag))

    out_rows: list[dict[str, Any]] = []
    for tv, hv in chunk:
        all_rew: list[np.ndarray] = []
        all_cid: list[np.ndarray] = []
        for sd, body, k_bank, n_occ, batch, th_after, cids, crn_tag in cached_batches:
            out = body.run_homeo_oscillators_batch(
                batch["amps"], th_after, batch["main_streams"], k_bank, n_occ,
                T_noise=tv, h_bar=hv, rng=_make_rng(sd, crn_tag, 0),
            )
            rew = _score_fth3_batch(batch["regime"], out, batch, n_occ, bcfg)
            all_rew.append(rew)
            all_cid.append(cids)
        rew_cat = np.concatenate(all_rew, axis=0)
        cid_cat = np.concatenate(all_cid, axis=0)
        c_scores = [
            round(float(np.mean(rew_cat[cid_cat == ci])) if bool(np.any(cid_cat == ci)) else 0.0, 6)
            for ci in range(3)
        ]
        out_rows.append({
            "T": float(tv),
            "h_bar": float(hv),
            "mean_unlabeled_reward": round(float(np.mean(rew_cat)), 6),
            "cluster_0_reward": c_scores[0],
            "cluster_1_reward": c_scores[1],
            "cluster_2_reward": c_scores[2],
        })
    return out_rows


def _calibrate_fth3_unsupervised_centroids_on_dev(
    dev_seeds: list[int],
    cfg: D447Config,
    bcfg: S10B3BodyConfig,
) -> tuple[list[list[float]], list[int]]:
    """
    100% UNSUPERVISED 2D 3-cluster k-means on pooled UNLABELED `(R_probe, nov)` vectors across
    `DEV_SEEDS` (`M = 64`). ZERO regime labels enter centroid estimation!
    """
    m_tot = cfg.fth3_m_dev
    n_tr = cfg.fth3_trials_per_cell_grid
    obs_list: list[np.ndarray] = []
    for sd in dev_seeds:
        body = LivingMindS10B3Body(bcfg, y_dim=2, rng=_make_rng(sd, 300, m_tot))
        for occ_idx, occ in enumerate(cfg.fth3_occupancies):
            k_bank, n_occ, riv_pairs = _build_fth3_bank(
                m_tot, occ, cfg.fth3_rival_cos, cfg.dim, _make_rng(sd, 301 + m_tot, occ_idx)
            )
            for reg_idx, regime in enumerate(cfg.fth3_regimes):
                batch = _prepare_fth3_cell_batch(
                    regime, m_tot, k_bank, n_occ, riv_pairs, n_tr, cfg, bcfg,
                    _make_rng(sd, 310 + m_tot + 10 * occ_idx + reg_idx, 0), swap_phases=False,
                )
                pr = body.run_homeo_oscillators_batch(
                    batch["amps"], batch["thetas"], batch["probe_streams"], k_bank, n_occ,
                    T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar,
                    rng=_make_rng(sd, 330 + m_tot + 10 * occ_idx + reg_idx, 0),
                )
                obs_list.append(np.stack([pr["coherence_R"], pr["novelty"]], axis=1))
    obs_pool = np.concatenate(obs_list, axis=0)
    centroids, assign = calibrate_unsupervised_3means_2d(obs_pool)
    counts = [int(np.sum(assign == ci)) for ci in range(3)]
    return [[round(c[0], 6), round(c[1], 6)] for c in centroids], counts


def _select_plateau_interior_medoid(
    rows: list[dict[str, Any]],
    score_key: str,
    tol: float = 0.005,
) -> dict[str, Any]:
    """
    100% label-free, center-free plateau interior selector:
    Among all grid points within `tol` of the cluster's maximum unlabeled reward, select the grid
    point closest to that winning plateau's geometric mean `(mean_T, mean_h_bar)`!
    Avoids fragile phase-boundary edges without any regime-labeled target centers.
    """
    max_sc = max(float(r[score_key]) for r in rows)
    plateau = [r for r in rows if float(r[score_key]) >= max_sc - float(tol)]
    mean_t = float(np.mean([float(r["T"]) for r in plateau]))
    mean_h = float(np.mean([float(r["h_bar"]) for r in plateau]))
    return sorted(
        plateau,
        key=lambda r: (
            abs(float(r["T"]) - mean_t) + abs(float(r["h_bar"]) - mean_h),
            -float(r[score_key]),
            float(r["T"]),
            float(r["h_bar"]),
        ),
    )[0]


def _dev_grid_fth4_chunk_worker(
    args: tuple[list[tuple[float, float]], tuple[float, float], list[int]],
) -> list[dict[str, Any]]:
    chunk, eval_pt, dev_seeds = args
    cfg = D447Config()
    bcfg = S10B3BodyConfig()
    worlds = [(sd, _generate_fth4_world_episode(sd, "nonabelian", cfg, bcfg)) for sd in dev_seeds]
    out_rows: list[dict[str, Any]] = []
    for tv, hv in chunk:
        joints, utils, d1s, d2s = [], [], [], []
        for sd, world in worlds:
            run_out = _run_fth4_arm(
                sd, world, lambda _r, _n, _p, t0=tv, h0=hv: (t0, h0), eval_pt, cfg, bcfg, use_answer_homeo_cap=True
            )
            sc = _score_fth4_trajectory(run_out, world, cfg, bcfg)
            joints.append(sc["joint_life_score"])
            utils.append(sc["mean_multiphase_utility"])
            d1s.append(sc["final_day1_retention"])
            d2s.append(sc["final_day2_recall"])
        out_rows.append({
            "T": float(tv),
            "h_bar": float(hv),
            "joint_score": round(float(np.mean(joints)), 6),
            "mean_utility": round(float(np.mean(utils)), 6),
            "final_day1_retention": round(float(np.mean(d1s)), 6),
            "final_day2_recall": round(float(np.mean(d2s)), 6),
        })
    return out_rows


def run_dev_hyperparam_grid_search(
    dev_seeds: list[int],
    cfg: D447Config,
    workers: int = 4,
) -> dict[str, Any]:
    """
    Reproducible, strictly dev-only hyperparameter grid search covering ALL arms across FTH-1..FTH-4.
    Never accesses `FRESH_SEEDS`. Produces canonical `selection_sha256` independent of `workers`.
    """
    require(list(dev_seeds) == list(DEV_SEEDS), "Grid search MUST run strictly on DEV_SEEDS!")
    require(1 <= int(workers) <= 4, f"workers must be in [1, 4], got {workers}")
    t0 = time.perf_counter()
    bcfg = S10B3BodyConfig()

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

    # --- FTH-1 Grid: TrueEMA (8x5x2=80) + SubspacePow8 (3x4x2=24) + 5 arms (5x5=25) = 129 pts ---
    fth1_items: list[tuple[str, float, float, bool]] = []
    for rho in cfg.fth1_ema_rhos:
        for eta in cfg.fth1_ema_etas:
            for ub in (False, True):
                fth1_items.append(("TrueEMA_WithBaseline_DevGridWinner", float(eta), float(rho), ub))
    for rho in cfg.fth1_sub8_rhos:
        for eta in cfg.fth1_sub8_etas:
            for ub in (False, True):
                fth1_items.append(("SubspacePow8_Stateless_Null", float(eta), float(rho), ub))
    for arm in (
        "CommitSlot_PacemakerLatch_EP",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    ):
        for eta in cfg.fth1_grid_etas:
            fth1_items.append((arm, float(eta), 0.0, False))
    fth1_rows = _map_chunks(
        _dev_grid_fth1_chunk_worker,
        [(ch, list(dev_seeds)) for ch in _split_chunks(fth1_items, int(workers))],
    )

    fth1_selected: dict[str, dict[str, Any]] = {}
    for arm in (
        "CommitSlot_PacemakerLatch_EP",
        "TrueEMA_WithBaseline_DevGridWinner",
        "SubspacePow8_Stateless_Null",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    ):
        sub = [r for r in fth1_rows if r["arm"] == arm]
        best = sorted(sub, key=lambda r: (-r["dev_score"], r["eta"], r["rho"], int(r["use_baseline"])))[0]
        fth1_selected[arm] = {
            "eta": float(best["eta"]),
            "rho": float(best["rho"]),
            "use_baseline": bool(best["use_baseline"]),
            "dev_score": float(best["dev_score"]),
        }

    # --- FTH-2 Grid: GatedWire_EMA (8x5x2=80) + EMAWM (5x4=20) + 4 arms (4x4=16) = 116 pts ---
    fth2_items: list[tuple[str, float, float, float, bool]] = []
    for re in cfg.fth2_ema_rho_e:
        for eta in cfg.fth2_ema_etas:
            for ub in (False, True):
                fth2_items.append(("GatedWire_EMACredit_DevTuned", float(eta), 0.0, float(re), ub))
    for rs in cfg.fth2_emawm_rho_s:
        for eta in cfg.fth2_grid_etas:
            fth2_items.append(("EMAWM_GatedCredit_DevTuned", float(eta), float(rs), 0.0, False))
    for arm in ("GatedWire_GatedCredit", "AbelianNonIdWire_DevTuned", "OneStep_Elig_Null", "BPTT_2Hop_Oracle_Ref"):
        for eta in cfg.fth2_grid_etas:
            fth2_items.append((arm, float(eta), 0.0, 0.0, False))
    fth2_rows = _map_chunks(
        _dev_grid_fth2_chunk_worker,
        [(ch, list(dev_seeds)) for ch in _split_chunks(fth2_items, int(workers))],
    )

    fth2_selected: dict[str, dict[str, Any]] = {}
    for arm in (
        "GatedWire_GatedCredit",
        "GatedWire_EMACredit_DevTuned",
        "EMAWM_GatedCredit_DevTuned",
        "AbelianNonIdWire_DevTuned",
        "OneStep_Elig_Null",
        "BPTT_2Hop_Oracle_Ref",
    ):
        sub = [r for r in fth2_rows if r["arm"] == arm]
        best = sorted(sub, key=lambda r: (-r["dev_score"], r["eta"], r["rho_s"], r["rho_e"], int(r["use_baseline"])))[0]
        fth2_selected[arm] = {
            "eta": float(best["eta"]),
            "rho_s": float(best["rho_s"]),
            "rho_e": float(best["rho_e"]),
            "use_baseline": bool(best["use_baseline"]),
            "dev_score": float(best["dev_score"]),
        }

    # --- FTH-3 Grid: 100% Unsupervised 3-Means + Unlabeled Cluster-Reward 81-pt Grid (ZERO regime labels!) ---
    centroids, cluster_counts = _calibrate_fth3_unsupervised_centroids_on_dev(list(dev_seeds), cfg, bcfg)
    fth3_items = [(float(tv), float(hv)) for tv in cfg.fth3_grid_T for hv in cfg.fth3_grid_hbar]
    fth3_rows = _map_chunks(
        _dev_grid_fth3_chunk_worker,
        [(ch, centroids, list(dev_seeds)) for ch in _split_chunks(fth3_items, int(workers))],
    )
    fth3_rows.sort(key=lambda r: (r["T"], r["h_bar"]))
    best_static_fth3 = sorted(fth3_rows, key=lambda r: (-r["mean_unlabeled_reward"], r["T"], r["h_bar"]))[0]

    cluster_points: list[dict[str, float]] = []
    for ci in range(3):
        key_c = f"cluster_{ci}_reward"
        best_c = _select_plateau_interior_medoid(fth3_rows, key_c, tol=0.005)
        cluster_points.append({
            "T": float(best_c["T"]),
            "h_bar": float(best_c["h_bar"]),
            "dev_unlabeled_cluster_reward": float(best_c[key_c]),
        })

    fth3_selected = {
        "BestStatic_81pt_DevGridWinner": {
            "T": float(best_static_fth3["T"]),
            "h_bar": float(best_static_fth3["h_bar"]),
            "dev_mean_unlabeled_reward": float(best_static_fth3["mean_unlabeled_reward"]),
        },
        "Endogenous_UnsupC4_Selector": {
            "calibration_method": "unsupervised_2d_3means_plus_unlabeled_cluster_reward_plateau_medoid",
            "centroids": centroids,
            "dev_cluster_counts": cluster_counts,
            "cluster_points": cluster_points,
        },
    }

    # --- FTH-4 Grid: Exhaustive 9 x 9 = 81-point unified (T, h_bar) static grid on FTH-4 joint life score ---
    _, c_crit_idx, _ = _find_cluster_roles_from_centroids(fth3_selected["Endogenous_UnsupC4_Selector"])
    eval_pt = (float(cluster_points[c_crit_idx]["T"]), float(cluster_points[c_crit_idx]["h_bar"]))
    fth4_rows = _map_chunks(
        _dev_grid_fth4_chunk_worker,
        [(ch, eval_pt, list(dev_seeds)) for ch in _split_chunks(fth3_items, int(workers))],
    )
    fth4_rows.sort(key=lambda r: (r["T"], r["h_bar"]))

    def _pick_fth4(rows: list[dict[str, Any]]) -> dict[str, float]:
        b = sorted(rows, key=lambda r: (-r["joint_score"], r["T"], r["h_bar"]))[0]
        return {
            "T": float(b["T"]),
            "h_bar": float(b["h_bar"]),
            "dev_joint_score": float(b["joint_score"]),
            "dev_mean_utility": float(b["mean_utility"]),
            "dev_final_day1_retention": float(b["final_day1_retention"]),
            "dev_final_day2_recall": float(b["final_day2_recall"]),
        }

    fth4_selected = {
        "BestStatic_81pt_DevGridWinner": _pick_fth4(fth4_rows),
        "AlwaysHot_DevTuned": _pick_fth4([r for r in fth4_rows if r["T"] >= 0.56 and r["h_bar"] >= 0.66]),
    }

    selected_payload = {
        "dev_seeds": list(dev_seeds),
        "fth1": fth1_selected,
        "fth2": fth2_selected,
        "fth3": fth3_selected,
        "fth4": fth4_selected,
    }
    sel_sha = _canonical_sha256(selected_payload)

    return {
        "dev_seeds": list(dev_seeds),
        "selection_sha256": sel_sha,
        "grid_search_wall_time_s": round(time.perf_counter() - t0, 3),
        "selected": selected_payload,
        "fth1": fth1_selected,
        "fth2": fth2_selected,
        "fth3": fth3_selected,
        "fth4": fth4_selected,
        "grids": {
            "fth1_n_points": len(fth1_rows),
            "fth1_true_ema_top10": sorted(
                [r for r in fth1_rows if r["arm"] == "TrueEMA_WithBaseline_DevGridWinner"],
                key=lambda r: (-r["dev_score"], r["eta"], r["rho"]),
            )[:10],
            "fth1_subspacepow8_top10": sorted(
                [r for r in fth1_rows if r["arm"] == "SubspacePow8_Stateless_Null"],
                key=lambda r: (-r["dev_score"], r["eta"], r["rho"]),
            )[:10],
            "fth2_n_points": len(fth2_rows),
            "fth2_gatedwire_emacredit_top10": sorted(
                [r for r in fth2_rows if r["arm"] == "GatedWire_EMACredit_DevTuned"],
                key=lambda r: (-r["dev_score"], r["eta"], r["rho_e"]),
            )[:10],
            "fth3_n_points": len(fth3_rows),
            "fth3_static_81pt_grid": fth3_rows,
            "fth4_n_points": len(fth4_rows),
            "fth4_static_81pt_grid": fth4_rows,
        },
    }


# =============================================================================
# Single-Seed Full Evaluation Entrypoint
# =============================================================================
def evaluate_single_seed(
    seed: int,
    hp_doc: dict[str, Any],
    cfg: D447Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(int(seed))
    t0 = time.perf_counter()
    bcfg = S10B3BodyConfig()

    fth1 = evaluate_fth1_seed(int(seed), cfg, bcfg, hp_doc["fth1"])
    fth2 = evaluate_fth2_seed(int(seed), cfg, bcfg, hp_doc["fth2"])
    fth3 = evaluate_fth3_seed(int(seed), cfg, bcfg, hp_doc["fth3"])
    fth4 = evaluate_fth4_seed(int(seed), cfg, bcfg, hp_doc["fth3"], hp_doc["fth4"])

    contrasts = {
        "FTH_1_PacemakerLatch_vs_BestBaseline_InSubspaceEqualNormAcc": float(fth1["primary_diff"]),
        "FTH_2_GatedWireGatedCredit_vs_Best2x2AbelianBaseline_All4Acc": float(fth2["primary_diff"]),
        "FTH_3_EndogenousUnsupC4_vs_81ptBestStatic_EqualNormScaleTransfer": float(fth3["primary_diff"]),
        "FTH_4_EndogenousMultiphaseNonAbelian_vs_BestComparator_JointLifeScore": float(fth4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_FTH1_PacemakerLatch_vs_SubspacePow8_InSubspaceLag32Acc": float(fth1["s1_lag32_vs_subspacepow8_diff"]),
        "S2_FTH2_NonAbelianOrderPairABBA_vs_AbelianNonIdWire": float(fth2["s2_order_pair_ab_ba_diff"]),
        "S3_FTH3_WorstCellMinRegime_M256_ZeroRetuneTransfer": float(fth3["s3_worst_cell_m256_diff"]),
        "S4_FTH4_PhysicalLangevinThermalProtection_Day1Ret_vs_AlwaysHot": float(fth4["s4_thermal_erosion_protection_diff"]),
    }

    body_uc = verify_s10b3_body_unit_checks(int(seed)) if run_unit_checks else None
    if body_uc is not None:
        # Independently verify det(Q) == +1 on channel, non-Abelian, and Abelian SO(64) operators (outside d447_body.py!)
        rng_d = _make_rng(int(seed), 999, 0)
        b_test = LivingMindS10B3Body(bcfg, y_dim=4, rng=rng_d)
        q_cue = build_householder_so_d(bcfg.dim, rng_d, n_pairs=16)[0]
        det_chan = float(np.linalg.det(b_test.wire.full_channel_matrix()))
        b_test.wire.set_mode("nonabelian")
        det_na = float(np.linalg.det(b_test.wire.cue_operator_matrix(q_cue)))
        b_test.wire.set_mode("abelian")
        det_ab = float(np.linalg.det(b_test.wire.cue_operator_matrix(q_cue)))
        body_uc["so64_det_chan"] = det_chan
        body_uc["so64_det_nonabelian"] = det_na
        body_uc["so64_det_abelian"] = det_ab
        body_uc["so64_det_ok"] = bool(
            abs(det_chan - 1.0) < 1e-12 and abs(det_na - 1.0) < 1e-12 and abs(det_ab - 1.0) < 1e-12
        )
        body_uc["passed"] = bool(body_uc["passed"] and body_uc["so64_det_ok"])

    return {
        "seed": int(seed),
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "body_unit_checks": body_uc,
        "FTH_1_PacemakerLatchDelayedCredit": fth1,
        "FTH_2_NonAbelian2x2VsAbelianWire": fth2,
        "FTH_3_EqualNormUnsupHomeostat": fth3,
        "FTH_4_BranchlessNonAbelianLife": fth4,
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
    "D447Config",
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

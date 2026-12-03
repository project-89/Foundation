"""
Stage S10-B (`d443_temporal_and_homeostat_integration`) Benchmark Harness (`d443_probes.py`):
4 Pre-Registered Primary Confirmatory Rungs (`TH-1..TH-4`, Holm `m = 4`, `alpha = 0.05`),
6 Strictly Non-Duplicate Secondary Mechanistic Contrasts (`S1..S6`, Directional BH-FDR `m = 6`, `q = 0.05`),
and Exhaustive Locked Reproducible Dev Hyperparameter Grid Search (`run_dev_hyperparam_grid_search`).

Integrates strictly `TEMPORAL` (#11) + `HOMEOSTAT` (#13) onto `LivingMindS10BBody`:
  - `TH-1` (`TEMPORAL-1/2`): Shared-Ear (`64`-D `W_ear`) delayed consequence credit across
    `pre_dist = 8` pre-distractors, commit cue & action at `t = 0`, `post_dist = L in {8, 16, 32}`,
    and delayed scalar consequence `r_L in {+1, -1}` ONLY at `t = L`. Endogenous physical salience
    gate (ZERO oracle `write_gate` flag!), local 3-factor EP eligibility (`CommitSlot_Elig_EP`) vs.
    `max(TrueEMA_DevGridWinner [12x5 = 60-pt grid], OneStep_Elig_Null, NullBroadcast_GlobalScalar,
    ShuffledOutcome_Null)`, plus genuine reverse-mode `BPTT_Oracle_Ref` ceiling and noisy-gate
    stress test (`S1`).
  - `TH-2` (`TEMPORAL-3`): 2-hop non-Abelian XOR compositional delayed credit (`pre_dist = 4`,
    `Cue_1 in {A, B}` latched endogenously in `I_outer`, `mid_dist = 8`, `Cue_2 in {X, Y}` bound
    via `SO(8)` non-Abelian `I_outer (x) Q_in -> R^64`, `post_dist = 8`, single scalar `r_18` at
    `t = 18`). `TwoHop_CommitSlot_Elig` vs. `max(TrueEMA_2Hop_DevGridWinner [3D grid],
    OneStep_Elig_2Hop, OpenLoop_NoCredit_Null)`, plus genuine reverse-mode `BPTT_2Hop_Oracle_Ref`.
  - `TH-3` (`HOMEOSTAT-2`): Full 2x3 factorial `occ in {0.25, 0.75}` x `{Cold_Consolidation,
    Critical_Recall, Hot_Exploration}` at `M = 64` AND zero-retuning `4x` scale transfer `M = 256`!
    `Endogenous_C4_Selector` (`select_homeo_point(R, nov)` — ZERO occupancy or regime argument!)
    vs. `BestStatic_DevGridWinner` (exhaustive 7x7 = 49-pt 2D dev grid), plus `OracleRegime_UpperBound`.
  - `TH-4` (`HOMEOSTAT-3`): 2 live continual cycles (`Cold -> Crit -> Hot -> Cold` x 2) with
    8 live `SO(64)` wire steps (`||Q - I||_F > 8.0`, `0.0` `I_outer` drift), endogenous smooth-damped
    switching, and live Day-2 writes under `AnswerHomeostasis` + `ContHbarOsc_SatCap`.
    `Endogenous_Multiphase_Switching` vs. `max(AlwaysCold_DevTuned, AlwaysCritical_DevTuned,
    AlwaysHot_DevTuned)` + `AbruptReset_NoHomeostat_Null`.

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

from d443_body import (  # noqa: E402
    LivingMindS10BBody,
    S10BBodyConfig,
    apply_answer_homeostasis_cap,
    apply_satcap_hbar,
    boltzmann_probs,
    require,
    sample_boltzmann_actions,
    select_homeo_point,
    smooth_damped_hbar_step,
    unit_vec,
    vec_norm,
    verify_s10b_body_unit_checks,
)

DEV_SEEDS: list[int] = [44301, 44302, 44303, 44304, 44305]
FRESH_SEEDS: list[int] = list(range(44311, 44331))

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
    ("TH_1_CommitSlot_vs_BestBaseline_DelayedCreditAcc", "TH-1", "positive", "wilcoxon"),
    ("TH_2_TwoHopCommitSlot_vs_BestBaseline_CompositionalAcc", "TH-2", "positive", "wilcoxon"),
    ("TH_3_EndogenousC4_vs_BestStatic_Factorial2x3ScaleTransfer", "TH-3", "positive", "wilcoxon"),
    ("TH_4_EndogenousMultiphase_vs_BestStaticPhase_JointLifeScore", "TH-4", "positive", "wilcoxon"),
)

# 6 Strictly Non-Duplicate Secondary Contrasts (Directional BH-FDR m = 6, q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_TH1_NoisyGateCommitSlot_vs_TrueEMA_Lag32Acc", "TH-1", "positive"),
    ("S2_TH1_CommitSlot_vs_TrueEMA_Lag32Acc", "TH-1", "positive"),
    ("S3_TH2_TwoHopCommitSlot_vs_SingleCueMarginalCeiling050", "TH-2", "positive"),
    ("S4_TH3_EndogenousC4_vs_BestStatic_HeldOutScaleM256", "TH-3", "positive"),
    ("S5_TH3_EndogenousC4_vs_BestStatic_WorstCellMinRegime", "TH-3", "positive"),
    ("S6_TH4_EndogenousMultiphase_vs_AlwaysHot_FinalDay1Retention", "TH-4", "positive"),
)


@dataclass(frozen=True)
class D443Config:
    """Task geometry and locked symmetric dev hyperparameter search grids for Stage S10-B (`d443`)."""

    dim: int = 64
    d_outer: int = 16
    # TH-1: Shared-Ear Pre- & Post-Distractor Delayed Consequence Credit
    th1_n_classes: int = 4
    th1_pre_dist: int = 8
    th1_lags: tuple[int, ...] = (8, 16, 32)
    th1_n_train_batches: int = 5
    th1_batch_size: int = 20          # 100 episodes/lag
    th1_n_test_episodes: int = 120    # 120 held-out test episodes/lag
    th1_cue_noise: float = 0.92
    th1_dist_proto_mix: float = 0.85
    th1_dist_norm_mean: float = 0.90
    th1_dist_norm_std: float = 0.10
    th1_cue_norm_mean: float = 1.56
    th1_cue_norm_std: float = 0.10
    # TH-1 Noisy-Gate Stress Test (S1): genuine norm overlap -> ~87% prec, ~92% rec, F1 ~0.90 < 0.96
    th1_noisy_dist_norm_mean: float = 0.86
    th1_noisy_dist_norm_std: float = 0.15
    th1_noisy_cue_norm_mean: float = 1.45
    th1_noisy_cue_norm_std: float = 0.15
    # Exhaustive 12 x 5 = 60-point TrueEMA dev grid + 5-point eta grids for all other TH-1 arms
    th1_ema_rhos: tuple[float, ...] = (
        0.50, 0.70, 0.80, 0.85, 0.90, 0.93, 0.95, 0.97, 0.985, 0.992, 0.996, 0.999
    )
    th1_ema_etas: tuple[float, ...] = (0.50, 2.20, 9.00, 32.0, 110.0)
    th1_grid_etas: tuple[float, ...] = (0.50, 2.00, 8.00, 28.0, 90.0)

    # TH-2: 2-Hop Non-Abelian XOR Compositional Delayed Credit
    th2_pre_dist: int = 4
    th2_mid_dist: int = 8
    th2_post_dist: int = 8
    th2_n_train_batches: int = 8
    th2_batch_size: int = 20          # 160 episodes
    th2_n_test_episodes: int = 160
    th2_cue_noise: float = 0.45
    th2_dist_proto_mix: float = 0.65
    th2_dist_norm_mean: float = 0.82
    th2_dist_norm_std: float = 0.11
    th2_cue_norm_mean: float = 1.60
    th2_cue_norm_std: float = 0.11
    th2_bind_scale: float = 4.20
    # 3D TrueEMA_2Hop grid (5 x 5 x 4 = 100 points) + eta grid for CommitSlot / OneStep / BPTT
    th2_ema_rho_s: tuple[float, ...] = (0.55, 0.75, 0.88, 0.96, 0.99)
    th2_ema_rho_e: tuple[float, ...] = (0.55, 0.75, 0.88, 0.96, 0.99)
    th2_grid_etas: tuple[float, ...] = (0.50, 2.50, 10.0, 40.0, 140.0)
    th2_ema_etas: tuple[float, ...] = (10.0, 55.0, 200.0, 800.0)

    # TH-3: True 2x3 Factorial Occupancy x Regime Selector & M = 64 -> 256 Scale Transfer
    th3_occupancies: tuple[float, ...] = (0.25, 0.75)
    th3_regimes: tuple[str, ...] = ("Cold_Consolidation", "Critical_Recall", "Hot_Exploration")
    th3_m_dev: int = 64
    th3_m_transfer: int = 256
    th3_trials_per_cell: int = 24
    th3_trials_per_cell_grid: int = 16
    th3_cold_echo_scale: float = 0.27
    th3_cold_cue_noise: float = 0.16
    th3_crit_rival_cos: float = 0.56
    th3_crit_cue_noise: float = 0.15
    # Exhaustive 7 x 7 = 49-point 2D (T, h_bar) static grid
    th3_grid_T: tuple[float, ...] = (0.02, 0.06, 0.14, 0.28, 0.45, 0.65, 0.88)
    th3_grid_hbar: tuple[float, ...] = (0.16, 0.30, 0.48, 0.60, 0.72, 0.84, 0.94)

    # TH-4: Non-Destructive Multiphase Switching Across 2 Live Cycles With Live SO(64) Wire & Writes
    th4_m_bank: int = 64
    th4_n_day1: int = 16
    th4_n_writes_per_hot: int = 6
    th4_cycles: int = 2
    th4_trials_per_phase: int = 12
    th4_hot_plastic_T_thresh: float = 0.35
    th4_uncooled_thermal_drift: float = 0.46
    th4_day1_eval_repeats: int = 2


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


def _canonical_sha256(obj: Any) -> str:
    payload = json.dumps(obj, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


# =============================================================================
# RUNG TH-1 (TEMPORAL-1/2): Shared-Ear Pre- & Post-Distractor Delayed Credit
# =============================================================================
def _generate_th1_stream(
    protos: np.ndarray,
    n_episodes: int,
    pre_dist: int,
    post_dist: int,
    cue_noise: float,
    dist_proto_mix: float,
    dist_norm_mean: float,
    dist_norm_std: float,
    cue_norm_mean: float,
    cue_norm_std: float,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Generate shared 64-D Ear input sequences `X_seq` of shape `(n_episodes, T_ep, 64)`
    and balanced class labels `y_lbl` of shape `(n_episodes,)`.
    Every tick (pre-distractors, salient commit cue at `t = pre_dist`, post-distractors)
    lives in the same 64-D sensory space and enters the exact same `W_ear`.
    """
    k_cls, dim = protos.shape
    t_ep = int(pre_dist) + 1 + int(post_dist)
    # Balanced class labels per block of 20
    lbls = np.tile(np.arange(k_cls, dtype=np.int64), (n_episodes + k_cls - 1) // k_cls)[:n_episodes]
    for start in range(0, n_episodes, 20):
        end = min(start + 20, n_episodes)
        lbls[start:end] = lbls[start:end][rng.permutation(end - start)]

    # Background distractors drawn from same sensory prototype subspace + isotropic background
    raw_noise = rng.standard_normal((n_episodes, t_ep, dim))
    raw_noise /= np.maximum(np.sqrt(np.sum(raw_noise * raw_noise, axis=-1, keepdims=True)), 1e-12)
    rand_p_idx = rng.integers(0, k_cls, size=(n_episodes, t_ep))
    mix_p = float(dist_proto_mix)
    mix_n = math.sqrt(max(1.0 - mix_p * mix_p, 0.0))
    dist_dirs = mix_p * protos[rand_p_idx] + mix_n * raw_noise
    dist_dirs /= np.maximum(np.sqrt(np.sum(dist_dirs * dist_dirs, axis=-1, keepdims=True)), 1e-12)
    dist_norms = np.clip(rng.normal(dist_norm_mean, dist_norm_std, size=(n_episodes, t_ep, 1)), 0.20, 2.80)
    x_seq = dist_dirs * dist_norms

    # Salient commit cues at t = pre_dist (unknown to organism!)
    cue_noise_vec = rng.standard_normal((n_episodes, dim))
    cue_noise_vec /= np.maximum(np.sqrt(np.sum(cue_noise_vec * cue_noise_vec, axis=-1, keepdims=True)), 1e-12)
    cue_dirs = protos[lbls] + float(cue_noise) * cue_noise_vec
    cue_dirs /= np.maximum(np.sqrt(np.sum(cue_dirs * cue_dirs, axis=-1, keepdims=True)), 1e-12)
    cue_norms = np.clip(rng.normal(cue_norm_mean, cue_norm_std, size=(n_episodes, 1)), 0.20, 2.80)
    x_seq[:, int(pre_dist), :] = cue_dirs * cue_norms
    return x_seq, lbls


def _run_th1_arm_single_lag(
    base_body: LivingMindS10BBody,
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    *,
    arm: str,
    eta: float,
    rho: float,
    pre_dist: int,
    batch_size: int,
    rng: np.random.Generator,
) -> dict[str, float]:
    """
    Train and evaluate a single TH-1 arm on one lag `L` with strictly delayed scalar
    consequence `r_L in {+1, -1}` arriving ONLY at `t = T_ep - 1` (`t_rel = L`).
    """
    bcfg = base_body.cfg
    body = LivingMindS10BBody(bcfg, y_dim=base_body.y_dim, rng=_make_rng(1, 1, 1))
    body.clone_weights_only(base_body)

    n_ep, t_ep, _ = x_train.shape
    t_cue = int(pre_dist)
    gamma = float(bcfg.commit_elig_gamma)
    wd = float(bcfg.ep_weight_decay)

    tp_gate = 0.0
    fp_gate = 0.0
    fn_gate = 0.0
    z_in_state = np.zeros((batch_size, bcfg.dim - bcfg.d_outer), dtype=np.float64)

    for b_start in range(0, n_ep, batch_size):
        xb = x_train[b_start : b_start + batch_size]
        yb = y_train[b_start : b_start + batch_size]
        bsz = xb.shape[0]
        e_trace = np.zeros((bsz, body.h_dim, body.in_dim), dtype=np.float64)
        e_null = np.zeros(bsz, dtype=np.float64)
        a_decision = np.zeros(bsz, dtype=np.int64)

        # Saved episode trajectory tape strictly for BPTT_Oracle_Ref
        tape_store: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]], np.ndarray, np.ndarray]] = []

        for t in range(t_ep):
            xt = xb[:, t, :]
            # Active Q_in wire transport on background stream (leaving I_outer invariant!)
            z_in_state[:bsz] = 0.70 * body.wire.transport_in(z_in_state[:bsz]) + 0.30 * xt[:, bcfg.d_outer :]

            if arm == "BPTT_Oracle_Ref":
                _, y0, tape_t = body.settle_ep_batch_with_tape(xt)
                probs = boltzmann_probs(y0, bcfg.ep_act_temp)
                acts = sample_boltzmann_actions(probs, rng)
                tape_store.append((xt, tape_t, probs, acts))
                if t == t_cue:
                    a_decision = acts
                continue

            _, acts, _, phi_t, _ = body.compute_local_ep_eligibility_batch(xt, rng)
            if t == t_cue:
                a_decision = acts

            if arm in ("CommitSlot_Elig_EP", "CommitSlot_NoisyGate", "ShuffledOutcome_Null"):
                g_t = body.endogenous_salience_gate(xt)
                fired = g_t >= 0.5
                if t == t_cue:
                    tp_gate += float(np.sum(fired))
                    fn_gate += float(np.sum(~fired))
                else:
                    fp_gate += float(np.sum(fired))
                g3 = g_t[:, None, None]
                e_trace = (1.0 - g3) * gamma * e_trace + g3 * phi_t
            elif arm == "TrueEMA_DevGridWinner":
                e_trace = float(rho) * e_trace + (1.0 - float(rho)) * phi_t
            elif arm == "OneStep_Elig_Null":
                e_trace = phi_t
            elif arm == "NullBroadcast_GlobalScalar":
                g_t = body.endogenous_salience_gate(xt)
                s_global = np.mean(phi_t, axis=(1, 2))
                e_null = (1.0 - g_t) * gamma * e_null + g_t * s_global
            else:
                raise ValueError(f"Unknown TH-1 arm: {arm}")

        # Delayed scalar consequence r_L in {+1, -1} arrives ONLY at t = T_ep - 1!
        r_l = np.where(a_decision == yb, 1.0, -1.0)
        if arm == "ShuffledOutcome_Null":
            r_l = r_l[rng.permutation(bsz)]

        if arm == "BPTT_Oracle_Ref":
            # Reverse-mode traversal from t = T_ep - 1 back to decision tick t = t_cue
            x_c, tape_c, p_c, a_c = tape_store[t_cue]
            one_hot = np.zeros((bsz, body.y_dim), dtype=np.float64)
            one_hot[np.arange(bsz), a_c] = 1.0
            u_c = (one_hot - p_c) / max(float(bcfg.ep_act_temp), 1e-6)
            g_bptt = body.bptt_reverse_grad_w_ear(x_c, tape_c, u_c)
            grad_w = np.mean(r_l[:, None, None] * g_bptt, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "TrueEMA_DevGridWinner":
            z_ema = max(1.0 - (float(rho) ** float(t_ep)), 1e-12)
            e_hat = e_trace / z_ema
            grad_w = np.mean(r_l[:, None, None] * e_hat, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "NullBroadcast_GlobalScalar":
            scalar_upd = float(np.mean(r_l * e_null))
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * scalar_upd
        else:
            grad_w = np.mean(r_l[:, None, None] * e_trace, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        # Symmetric AnswerHomeostasis cap across ALL TH-1 arms
        body.W_ear = apply_answer_homeostasis_cap(body.W_ear, 2.0)

    # Held-out test evaluation on noisy cues through W_ear
    x_test_cues = x_test[:, t_cue, :]
    _, y_out = body.settle_ep_batch(x_test_cues, n_steps=bcfg.ep_train_settle_steps + 10)
    preds = np.argmax(y_out, axis=1)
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


def evaluate_th1_seed(
    seed: int,
    cfg: D443Config,
    bcfg: S10BBodyConfig,
    hp_th1: dict[str, Any],
) -> dict[str, Any]:
    rng_init = _make_rng(seed, 100, 0)
    protos = rng_init.standard_normal((cfg.th1_n_classes, cfg.dim))
    protos /= np.maximum(np.sqrt(np.sum(protos * protos, axis=1, keepdims=True)), 1e-12)
    base_body = LivingMindS10BBody(bcfg, y_dim=cfg.th1_n_classes, rng=rng_init)

    n_train = cfg.th1_n_train_batches * cfg.th1_batch_size
    lag_streams: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = {}
    for lag_idx, lag in enumerate(cfg.th1_lags):
        rng_ds = _make_rng(seed, 101, lag_idx)
        x_tr, y_tr = _generate_th1_stream(
            protos, n_train, cfg.th1_pre_dist, lag, cfg.th1_cue_noise,
            cfg.th1_dist_proto_mix, cfg.th1_dist_norm_mean, cfg.th1_dist_norm_std,
            cfg.th1_cue_norm_mean, cfg.th1_cue_norm_std, rng_ds,
        )
        x_te, y_te = _generate_th1_stream(
            protos, cfg.th1_n_test_episodes, cfg.th1_pre_dist, lag, cfg.th1_cue_noise,
            cfg.th1_dist_proto_mix, cfg.th1_dist_norm_mean, cfg.th1_dist_norm_std,
            cfg.th1_cue_norm_mean, cfg.th1_cue_norm_std, rng_ds,
        )
        lag_streams[lag] = (x_tr, y_tr, x_te, y_te)

    # Noisy-gate stress test dataset at hardest lag L = 32 (S1)
    rng_noisy = _make_rng(seed, 102, 32)
    x_tr_n, y_tr_n = _generate_th1_stream(
        protos, n_train, cfg.th1_pre_dist, 32, cfg.th1_cue_noise,
        cfg.th1_dist_proto_mix, cfg.th1_noisy_dist_norm_mean, cfg.th1_noisy_dist_norm_std,
        cfg.th1_noisy_cue_norm_mean, cfg.th1_noisy_cue_norm_std, rng_noisy,
    )
    x_te_n, y_te_n = _generate_th1_stream(
        protos, cfg.th1_n_test_episodes, cfg.th1_pre_dist, 32, cfg.th1_cue_noise,
        cfg.th1_dist_proto_mix, cfg.th1_noisy_dist_norm_mean, cfg.th1_noisy_dist_norm_std,
        cfg.th1_noisy_cue_norm_mean, cfg.th1_noisy_cue_norm_std, rng_noisy,
    )

    arm_names = (
        "CommitSlot_Elig_EP",
        "TrueEMA_DevGridWinner",
        "OneStep_Elig_Null",
        "NullBroadcast_GlobalScalar",
        "ShuffledOutcome_Null",
        "BPTT_Oracle_Ref",
    )
    arms_out: dict[str, dict[str, float]] = {}
    for a_idx, aname in enumerate(arm_names):
        ap = hp_th1[aname]
        eta_a = float(ap["eta"])
        rho_a = float(ap.get("rho", 0.0))
        lag_res: dict[int, dict[str, float]] = {}
        for lag_idx, lag in enumerate(cfg.th1_lags):
            x_tr, y_tr, x_te, y_te = lag_streams[lag]
            rng_arm = _make_rng(seed, 110 + a_idx, lag_idx)
            lag_res[lag] = _run_th1_arm_single_lag(
                base_body, x_tr, y_tr, x_te, y_te,
                arm=aname, eta=eta_a, rho=rho_a,
                pre_dist=cfg.th1_pre_dist, batch_size=cfg.th1_batch_size, rng=rng_arm,
            )
        mean_acc = float(np.mean([lag_res[lg]["test_acc"] for lg in cfg.th1_lags]))
        row_a = {
            "acc_L8": lag_res[8]["test_acc"],
            "acc_L16": lag_res[16]["test_acc"],
            "acc_L32": lag_res[32]["test_acc"],
            "mean_acc": mean_acc,
        }
        if aname == "CommitSlot_Elig_EP":
            row_a["gate_precision"] = float(np.mean([lag_res[lg]["gate_precision"] for lg in cfg.th1_lags]))
            row_a["gate_recall"] = float(np.mean([lag_res[lg]["gate_recall"] for lg in cfg.th1_lags]))
            row_a["gate_f1"] = float(np.mean([lag_res[lg]["gate_f1"] for lg in cfg.th1_lags]))
        arms_out[aname] = row_a

    # Noisy-gate stress test arm AND matched-stream TrueEMA at L = 32 (S1)
    rng_ng = _make_rng(seed, 120, 32)
    ng_res = _run_th1_arm_single_lag(
        base_body, x_tr_n, y_tr_n, x_te_n, y_te_n,
        arm="CommitSlot_NoisyGate",
        eta=float(hp_th1["CommitSlot_Elig_EP"]["eta"]),
        rho=0.0,
        pre_dist=cfg.th1_pre_dist,
        batch_size=cfg.th1_batch_size,
        rng=rng_ng,
    )
    rng_ng_ema = _make_rng(seed, 121, 32)
    ng_ema_res = _run_th1_arm_single_lag(
        base_body, x_tr_n, y_tr_n, x_te_n, y_te_n,
        arm="TrueEMA_DevGridWinner",
        eta=float(hp_th1["TrueEMA_DevGridWinner"]["eta"]),
        rho=float(hp_th1["TrueEMA_DevGridWinner"]["rho"]),
        pre_dist=cfg.th1_pre_dist,
        batch_size=cfg.th1_batch_size,
        rng=rng_ng_ema,
    )
    arms_out["CommitSlot_NoisyGate_L32"] = {
        "acc_L32": ng_res["test_acc"],
        "gate_precision": ng_res["gate_precision"],
        "gate_recall": ng_res["gate_recall"],
        "gate_f1": ng_res["gate_f1"],
    }
    arms_out["TrueEMA_NoisyStream_L32"] = {
        "acc_L32": ng_ema_res["test_acc"],
    }

    best_base_mean = max(
        arms_out["TrueEMA_DevGridWinner"]["mean_acc"],
        arms_out["OneStep_Elig_Null"]["mean_acc"],
        arms_out["NullBroadcast_GlobalScalar"]["mean_acc"],
        arms_out["ShuffledOutcome_Null"]["mean_acc"],
    )
    return {
        "arms": arms_out,
        "best_baseline_mean_acc": float(best_base_mean),
        "primary_diff": float(arms_out["CommitSlot_Elig_EP"]["mean_acc"] - best_base_mean),
        "s1_noisy_gate_l32_diff": float(
            arms_out["CommitSlot_NoisyGate_L32"]["acc_L32"] - arms_out["TrueEMA_NoisyStream_L32"]["acc_L32"]
        ),
        "s2_commit_vs_ema_l32_diff": float(
            arms_out["CommitSlot_Elig_EP"]["acc_L32"] - arms_out["TrueEMA_DevGridWinner"]["acc_L32"]
        ),
    }


# =============================================================================
# RUNG TH-2 (TEMPORAL-3): 2-Hop Non-Abelian XOR Compositional Delayed Credit
# =============================================================================
def _generate_th2_stream(
    cues_1: np.ndarray,
    cues_2: np.ndarray,
    n_episodes: int,
    cfg: D443Config,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Generate 2-hop episodes `(pre_dist=4, Cue_1, mid_dist=8, Cue_2, post_dist=8)` -> `T_ep = 22`.
    XOR target: `(0,0)->0, (1,1)->0, (0,1)->1, (1,0)->1`, strictly balanced across all 4 pairs.
    """
    dim = cues_1.shape[1]
    t_ep = cfg.th2_pre_dist + 1 + cfg.th2_mid_dist + 1 + cfg.th2_post_dist
    t_c1 = cfg.th2_pre_dist
    t_c2 = cfg.th2_pre_dist + 1 + cfg.th2_mid_dist

    pair_ids = np.tile(np.arange(4, dtype=np.int64), (n_episodes + 3) // 4)[:n_episodes]
    for start in range(0, n_episodes, 20):
        end = min(start + 20, n_episodes)
        pair_ids[start:end] = pair_ids[start:end][rng.permutation(end - start)]
    c1_idx = pair_ids // 2
    c2_idx = pair_ids % 2
    y_xor = (c1_idx ^ c2_idx).astype(np.int64)

    all_protos = np.concatenate([cues_1, cues_2], axis=0)  # (4, 64)
    raw_noise = rng.standard_normal((n_episodes, t_ep, dim))
    raw_noise /= np.maximum(np.sqrt(np.sum(raw_noise * raw_noise, axis=-1, keepdims=True)), 1e-12)
    rp = rng.integers(0, 4, size=(n_episodes, t_ep))
    mp = float(cfg.th2_dist_proto_mix)
    mn = math.sqrt(max(1.0 - mp * mp, 0.0))
    d_dirs = mp * all_protos[rp] + mn * raw_noise
    d_dirs /= np.maximum(np.sqrt(np.sum(d_dirs * d_dirs, axis=-1, keepdims=True)), 1e-12)
    d_norms = np.clip(rng.normal(cfg.th2_dist_norm_mean, cfg.th2_dist_norm_std, size=(n_episodes, t_ep, 1)), 0.20, 2.80)
    x_seq = d_dirs * d_norms

    # Salient Cue_1 at t_c1 and salient Cue_2 at t_c2
    for t_pos, proto_src, idx_arr in ((t_c1, cues_1, c1_idx), (t_c2, cues_2, c2_idx)):
        cn = rng.standard_normal((n_episodes, dim))
        cn /= np.maximum(np.sqrt(np.sum(cn * cn, axis=-1, keepdims=True)), 1e-12)
        c_dir = proto_src[idx_arr] + float(cfg.th2_cue_noise) * cn
        c_dir /= np.maximum(np.sqrt(np.sum(c_dir * c_dir, axis=-1, keepdims=True)), 1e-12)
        c_norm = np.clip(rng.normal(cfg.th2_cue_norm_mean, cfg.th2_cue_norm_std, size=(n_episodes, 1)), 0.20, 2.80)
        x_seq[:, t_pos, :] = c_dir * c_norm

    return x_seq, y_xor


def _run_th2_arm(
    base_body: LivingMindS10BBody,
    x_train: np.ndarray,
    y_train: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    *,
    arm: str,
    eta: float,
    rho_s: float,
    rho_e: float,
    cfg: D443Config,
    rng: np.random.Generator,
) -> dict[str, float]:
    bcfg = base_body.cfg
    body = LivingMindS10BBody(bcfg, y_dim=2, rng=_make_rng(2, 2, 2))
    body.clone_weights_only(base_body)

    n_ep, t_ep, _ = x_train.shape
    t_c1 = cfg.th2_pre_dist
    t_c2 = cfg.th2_pre_dist + 1 + cfg.th2_mid_dist
    gamma = float(bcfg.commit_elig_gamma)
    wd = float(bcfg.ep_weight_decay)
    bscale = float(cfg.th2_bind_scale)
    bsz_cfg = cfg.th2_batch_size

    w1_tp = 0.0
    w1_fp = 0.0
    w2_tp = 0.0
    w2_fp = 0.0

    for b_start in range(0, n_ep, bsz_cfg):
        xb = x_train[b_start : b_start + bsz_cfg]
        yb = y_train[b_start : b_start + bsz_cfg]
        bsz = xb.shape[0]
        slot_1 = np.zeros((bsz, bcfg.d_outer), dtype=np.float64)
        s_ema = np.zeros((bsz, bcfg.d_outer), dtype=np.float64)
        e_trace = np.zeros((bsz, body.h_dim, body.in_dim), dtype=np.float64)
        a_decision = np.zeros(bsz, dtype=np.int64)
        tape_store: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]], np.ndarray, np.ndarray]] = []

        for t in range(t_ep):
            xt = xb[:, t, :]
            p_xt = xt @ body.P_outer.T  # (B, 16)

            if arm in ("TwoHop_CommitSlot_Elig", "OpenLoop_NoCredit_Null", "BPTT_2Hop_Oracle_Ref"):
                g_t = body.endogenous_salience_gate(xt)
                occ_t = body.endogenous_slot_occupancy_gate(slot_1)
                w1_t = g_t * (1.0 - occ_t)
                w2_t = g_t * occ_t
                if arm == "TwoHop_CommitSlot_Elig":
                    if t == t_c1:
                        w1_tp += float(np.sum(w1_t >= 0.5))
                    else:
                        w1_fp += float(np.sum(w1_t >= 0.5))
                    if t == t_c2:
                        w2_tp += float(np.sum(w2_t >= 0.5))
                    else:
                        w2_fp += float(np.sum(w2_t >= 0.5))
                z_in_ear = bscale * body.bilinear_nonabelian_bind(slot_1, xt)
                # Latch Slot 1 AFTER computing z_in_ear so Cue_1 doesn't self-bind with itself!
                slot_1 = slot_1 + w1_t[:, None] * p_xt

                if arm == "BPTT_2Hop_Oracle_Ref":
                    _, y0, tape_t = body.settle_ep_batch_with_tape(z_in_ear)
                    probs = boltzmann_probs(y0, bcfg.ep_act_temp)
                    acts = sample_boltzmann_actions(probs, rng)
                    tape_store.append((z_in_ear, tape_t, probs, acts))
                    if t == t_c2:
                        a_decision = acts
                    continue

                _, acts, _, phi_t, _ = body.compute_local_ep_eligibility_batch(z_in_ear, rng)
                if t == t_c2:
                    a_decision = acts
                w2_3 = w2_t[:, None, None]
                e_trace = (1.0 - w2_3) * gamma * e_trace + w2_3 * phi_t

            elif arm == "TrueEMA_2Hop_DevGridWinner":
                # Un-gated bias-corrected convex EMA working state + exact same bilinear binding!
                denom_s = max(1.0 - (float(rho_s) ** float(max(t, 1))), 1e-12)
                s_hat = s_ema / denom_s if t > 0 else s_ema
                z_in_ear = bscale * body.bilinear_nonabelian_bind(s_hat, xt)
                s_ema = float(rho_s) * s_ema + (1.0 - float(rho_s)) * p_xt
                _, acts, _, phi_t, _ = body.compute_local_ep_eligibility_batch(z_in_ear, rng)
                if t == t_c2:
                    a_decision = acts
                e_trace = float(rho_e) * e_trace + (1.0 - float(rho_e)) * phi_t

            elif arm == "OneStep_Elig_2Hop":
                # Single-step current input only (no Slot-1 carry, rho = 0)
                _, acts, _, phi_t, _ = body.compute_local_ep_eligibility_batch(xt, rng)
                if t == t_c2:
                    a_decision = acts
                e_trace = phi_t
            else:
                raise ValueError(f"Unknown TH-2 arm: {arm}")

        # Delayed scalar XOR reward r_18 in {+1, -1} arrives ONLY at t = t_ep - 1!
        r_18 = np.where(a_decision == yb, 1.0, -1.0)
        if arm == "OpenLoop_NoCredit_Null":
            # Open-loop control: zero delayed consequence feedback
            continue
        if arm == "BPTT_2Hop_Oracle_Ref":
            z_c2, tape_c2, p_c2, a_c2 = tape_store[t_c2]
            one_hot = np.zeros((bsz, 2), dtype=np.float64)
            one_hot[np.arange(bsz), a_c2] = 1.0
            u_c2 = (one_hot - p_c2) / max(float(bcfg.ep_act_temp), 1e-6)
            g_bptt = body.bptt_reverse_grad_w_ear(z_c2, tape_c2, u_c2)
            grad_w = np.mean(r_18[:, None, None] * g_bptt, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "TrueEMA_2Hop_DevGridWinner":
            z_e = max(1.0 - (float(rho_e) ** float(t_ep)), 1e-12)
            grad_w = np.mean(r_18[:, None, None] * (e_trace / z_e), axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        else:
            grad_w = np.mean(r_18[:, None, None] * e_trace, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w

    # Held-out test evaluation through the EXACT SAME full online episode stream (NO oracle timing!)
    n_te = x_test.shape[0]
    slot_te = np.zeros((n_te, bcfg.d_outer), dtype=np.float64)
    s_ema_te = np.zeros((n_te, bcfg.d_outer), dtype=np.float64)
    y_dec_te = np.zeros((n_te, 2), dtype=np.float64)

    for t in range(t_c2 + 1):
        xt = x_test[:, t, :]
        p_xt = xt @ body.P_outer.T
        if arm in ("TwoHop_CommitSlot_Elig", "OpenLoop_NoCredit_Null", "BPTT_2Hop_Oracle_Ref"):
            g_t = body.endogenous_salience_gate(xt)
            occ_t = body.endogenous_slot_occupancy_gate(slot_te)
            w1_t = g_t * (1.0 - occ_t)
            if t == t_c2:
                z_ear = bscale * body.bilinear_nonabelian_bind(slot_te, xt)
                _, y_dec_te = body.settle_ep_batch(z_ear, n_steps=bcfg.ep_train_settle_steps + 10)
            slot_te = slot_te + w1_t[:, None] * p_xt
        elif arm == "TrueEMA_2Hop_DevGridWinner":
            denom_s = max(1.0 - (float(rho_s) ** float(max(t, 1))), 1e-12)
            s_hat = s_ema_te / denom_s if t > 0 else s_ema_te
            if t == t_c2:
                z_ear = bscale * body.bilinear_nonabelian_bind(s_hat, xt)
                _, y_dec_te = body.settle_ep_batch(z_ear, n_steps=bcfg.ep_train_settle_steps + 10)
            s_ema_te = float(rho_s) * s_ema_te + (1.0 - float(rho_s)) * p_xt
        else:
            if t == t_c2:
                _, y_dec_te = body.settle_ep_batch(xt, n_steps=bcfg.ep_train_settle_steps + 10)

    test_acc = float(np.mean(np.argmax(y_dec_te, axis=1) == y_test))
    return {
        "test_acc": test_acc,
        "w1_recall": float(w1_tp / max(float(n_ep), 1.0)),
        "w1_precision": float(w1_tp / max(w1_tp + w1_fp, 1.0)),
        "w2_recall": float(w2_tp / max(float(n_ep), 1.0)),
        "w2_precision": float(w2_tp / max(w2_tp + w2_fp, 1.0)),
    }


def evaluate_th2_seed(
    seed: int,
    cfg: D443Config,
    bcfg: S10BBodyConfig,
    hp_th2: dict[str, Any],
) -> dict[str, Any]:
    rng_init = _make_rng(seed, 200, 0)
    cues_1 = rng_init.standard_normal((2, cfg.dim))
    cues_1 /= np.maximum(np.sqrt(np.sum(cues_1 * cues_1, axis=1, keepdims=True)), 1e-12)
    cues_2 = rng_init.standard_normal((2, cfg.dim))
    cues_2 /= np.maximum(np.sqrt(np.sum(cues_2 * cues_2, axis=1, keepdims=True)), 1e-12)
    base_body = LivingMindS10BBody(bcfg, y_dim=2, rng=rng_init)

    rng_ds = _make_rng(seed, 201, 0)
    n_train = cfg.th2_n_train_batches * cfg.th2_batch_size
    x_tr, y_tr = _generate_th2_stream(cues_1, cues_2, n_train, cfg, rng_ds)
    x_te, y_te = _generate_th2_stream(cues_1, cues_2, cfg.th2_n_test_episodes, cfg, rng_ds)

    arm_names = (
        "TwoHop_CommitSlot_Elig",
        "TrueEMA_2Hop_DevGridWinner",
        "OneStep_Elig_2Hop",
        "OpenLoop_NoCredit_Null",
        "BPTT_2Hop_Oracle_Ref",
    )
    arms_out: dict[str, dict[str, float]] = {}
    for a_idx, aname in enumerate(arm_names):
        ap = hp_th2[aname]
        rng_arm = _make_rng(seed, 210 + a_idx, 0)
        res = _run_th2_arm(
            base_body, x_tr, y_tr, x_te, y_te,
            arm=aname,
            eta=float(ap.get("eta", 0.0)),
            rho_s=float(ap.get("rho_s", 0.0)),
            rho_e=float(ap.get("rho_e", 0.0)),
            cfg=cfg,
            rng=rng_arm,
        )
        arms_out[aname] = res

    best_base = max(
        arms_out["TrueEMA_2Hop_DevGridWinner"]["test_acc"],
        arms_out["OneStep_Elig_2Hop"]["test_acc"],
        arms_out["OpenLoop_NoCredit_Null"]["test_acc"],
    )
    return {
        "arms": arms_out,
        "best_baseline_acc": float(best_base),
        "primary_diff": float(arms_out["TwoHop_CommitSlot_Elig"]["test_acc"] - best_base),
        "s3_above_marginal_050": float(arms_out["TwoHop_CommitSlot_Elig"]["test_acc"] - 0.50),
    }


# =============================================================================
# RUNG TH-3 (HOMEOSTAT-2): True 2x3 Factorial Occupancy x Regime + M=64->256 Transfer
# =============================================================================
def _build_homeo_bank(m_tot: int, occ: float, rival_cos: float, dim: int, rng: np.random.Generator) -> tuple[np.ndarray, int, list[tuple[int, int]]]:
    """
    Build `M`-oscillator memory bank with `n_occ = round(occ * M)` unit keys in `R^64`.
    First `n_pairs` pairs are close-rival memory pairs with exact cosine `rival_cos`;
    remaining occupied slots are i.i.d. random unit keys in `R^64`.
    """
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


def _prepare_homeo_trial(
    regime: str,
    m_tot: int,
    k_bank: np.ndarray,
    n_occ: int,
    pairs: list[tuple[int, int]],
    trial_idx: int,
    cfg: D443Config,
    rng: np.random.Generator,
) -> dict[str, Any]:
    """Construct physical polar initial state `(amp, theta)` and sensory cue `x_cue` for a regime trial."""
    dim = k_bank.shape[1]
    if regime == "Cold_Consolidation":
        target_idx = int(trial_idx % n_occ)
        theta0 = float(rng.uniform(0.0, 2.0 * math.pi))
        phases = theta0 + rng.normal(0.0, 0.16, size=m_tot)
        amps = np.full(m_tot, 0.03, dtype=np.float64)
        amps[target_idx] = 1.05
        x_dir = _add_unit_noise(k_bank[target_idx], cfg.th3_cold_cue_noise, rng)
        x_cue = float(cfg.th3_cold_echo_scale) * x_dir
        return {"amp": amps, "theta": phases, "x_cue": x_cue, "target_idx": target_idx, "stale_idx": -1}

    if regime == "Critical_Recall":
        p_a, p_b = pairs[int(trial_idx % len(pairs))]
        target_idx = p_a if (trial_idx % 2 == 0) else p_b
        rival_idx = p_b if target_idx == p_a else p_a
        phases = rng.uniform(0.0, 2.0 * math.pi, size=m_tot)
        amps = np.full(m_tot, 0.18, dtype=np.float64)
        u_rand = unit_vec(rng.standard_normal(dim))
        x_cue = unit_vec(k_bank[target_idx] + 0.12 * k_bank[rival_idx] + float(cfg.th3_crit_cue_noise) * u_rand)
        return {"amp": amps, "theta": phases, "x_cue": x_cue, "target_idx": target_idx, "stale_idx": -1}

    if regime == "Hot_Exploration":
        stale_idx = int(trial_idx % n_occ)
        phases = rng.uniform(0.0, 2.0 * math.pi, size=m_tot)
        amps = np.full(m_tot, 0.03, dtype=np.float64)
        amps[stale_idx] = 1.05
        x_cue = unit_vec(rng.standard_normal(dim))
        return {"amp": amps, "theta": phases, "x_cue": x_cue, "target_idx": -1, "stale_idx": stale_idx}

    raise ValueError(f"Unknown regime: {regime}")


def _score_homeo_outcome(
    regime: str,
    out: dict[str, Any],
    n_occ: int,
    target_idx: int,
    stale_idx: int,
    bcfg: S10BBodyConfig,
) -> float:
    """Evaluate physical task success for each regime on the unified oscillator bank output."""
    powers = out["powers"]
    occ_p = powers[:n_occ]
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


def _eval_th3_scale(
    seed: int,
    m_tot: int,
    cfg: D443Config,
    bcfg: S10BBodyConfig,
    hp_th3: dict[str, Any],
    n_trials: int,
) -> dict[str, Any]:
    body = LivingMindS10BBody(bcfg, y_dim=2, rng=_make_rng(seed, 300, m_tot))
    best_st = hp_th3["BestStatic_DevGridWinner"]
    sel_params = hp_th3["Endogenous_C4_Selector"]
    oracle_pts = sel_params["operating_points"]

    arm_cells: dict[str, dict[str, float]] = {
        "Endogenous_C4_Selector": {},
        "BestStatic_DevGridWinner": {},
        "OracleRegime_UpperBound": {},
    }
    obs_summary: dict[str, dict[str, float]] = {}
    correct_sel = 0
    total_sel = 0

    for occ_idx, occ in enumerate(cfg.th3_occupancies):
        rng_bank = _make_rng(seed, 301 + m_tot, occ_idx)
        k_bank, n_occ, pairs = _build_homeo_bank(m_tot, occ, cfg.th3_crit_rival_cos, cfg.dim, rng_bank)
        for reg_idx, regime in enumerate(cfg.th3_regimes):
            cell_key = f"occ{int(round(occ * 100))}_{regime}"
            s_endo = 0.0
            s_stat = 0.0
            s_orac = 0.0
            r_vals: list[float] = []
            nov_vals: list[float] = []
            for ti in range(n_trials):
                rng_t = _make_rng(seed, 310 + m_tot + 10 * occ_idx + reg_idx, ti)
                trial = _prepare_homeo_trial(regime, m_tot, k_bank, n_occ, pairs, ti, cfg, rng_t)

                # 1. Endogenous C4 Selector: probe (R, nov) ONLY -> select_homeo_point(R, nov)
                rng_probe = _make_rng(seed, 330 + m_tot + 10 * occ_idx + reg_idx, ti)
                r_p, nov_p = body.sense_homeo_observables(
                    trial["amp"], trial["theta"], trial["x_cue"], k_bank, n_occ, rng_probe
                )
                r_vals.append(r_p)
                nov_vals.append(nov_p)
                t_e, h_e, chosen_name = select_homeo_point(r_p, nov_p, sel_params)
                if chosen_name == regime:
                    correct_sel += 1
                total_sel += 1
                out_e = body.run_homeo_oscillators(
                    trial["amp"], trial["theta"], trial["x_cue"], k_bank, n_occ,
                    T_noise=t_e, h_bar=h_e,
                    rng=_make_rng(seed, 350 + m_tot + 10 * occ_idx + reg_idx, ti),
                )
                s_endo += _score_homeo_outcome(regime, out_e, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)

                # 2. BestStatic Dev Grid Winner
                out_s = body.run_homeo_oscillators(
                    trial["amp"], trial["theta"], trial["x_cue"], k_bank, n_occ,
                    T_noise=float(best_st["T"]), h_bar=float(best_st["h_bar"]),
                    rng=_make_rng(seed, 370 + m_tot + 10 * occ_idx + reg_idx, ti),
                )
                s_stat += _score_homeo_outcome(regime, out_s, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)

                # 3. Oracle Regime Upper Bound (reference ceiling)
                opt_r = oracle_pts[regime]
                out_o = body.run_homeo_oscillators(
                    trial["amp"], trial["theta"], trial["x_cue"], k_bank, n_occ,
                    T_noise=float(opt_r["T"]), h_bar=float(opt_r["h_bar"]),
                    rng=_make_rng(seed, 390 + m_tot + 10 * occ_idx + reg_idx, ti),
                )
                s_orac += _score_homeo_outcome(regime, out_o, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)

            arm_cells["Endogenous_C4_Selector"][cell_key] = s_endo / float(n_trials)
            arm_cells["BestStatic_DevGridWinner"][cell_key] = s_stat / float(n_trials)
            arm_cells["OracleRegime_UpperBound"][cell_key] = s_orac / float(n_trials)
            obs_summary[cell_key] = {
                "mean_R_probe": float(np.mean(r_vals)),
                "mean_nov_probe": float(np.mean(nov_vals)),
            }

    arms_agg: dict[str, dict[str, float]] = {}
    for aname, cmap in arm_cells.items():
        vals_all = list(cmap.values())
        vals_25 = [v for k, v in cmap.items() if k.startswith("occ25_")]
        vals_75 = [v for k, v in cmap.items() if k.startswith("occ75_")]
        reg_means = {
            reg: float(np.mean([cmap[f"occ25_{reg}"], cmap[f"occ75_{reg}"]]))
            for reg in cfg.th3_regimes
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
        "arms": arms_agg,
        "selector_regime_acc": float(correct_sel / max(total_sel, 1)),
        "observables": obs_summary,
    }


def evaluate_th3_seed(
    seed: int,
    cfg: D443Config,
    bcfg: S10BBodyConfig,
    hp_th3: dict[str, Any],
) -> dict[str, Any]:
    r64 = _eval_th3_scale(seed, cfg.th3_m_dev, cfg, bcfg, hp_th3, cfg.th3_trials_per_cell)
    r256 = _eval_th3_scale(seed, cfg.th3_m_transfer, cfg, bcfg, hp_th3, cfg.th3_trials_per_cell)

    e64 = r64["arms"]["Endogenous_C4_Selector"]
    s64 = r64["arms"]["BestStatic_DevGridWinner"]
    o64 = r64["arms"]["OracleRegime_UpperBound"]
    e256 = r256["arms"]["Endogenous_C4_Selector"]
    s256 = r256["arms"]["BestStatic_DevGridWinner"]
    o256 = r256["arms"]["OracleRegime_UpperBound"]

    endo_joint = 0.5 * (e64["mean_6cells"] + e256["mean_6cells"])
    stat_joint = 0.5 * (s64["mean_6cells"] + s256["mean_6cells"])
    orac_joint = 0.5 * (o64["mean_6cells"] + o256["mean_6cells"])

    endo_worst = 0.5 * (e64["min_6cells"] + e256["min_6cells"])
    stat_worst = 0.5 * (s64["min_6cells"] + s256["min_6cells"])

    arms_combined = {
        "Endogenous_C4_Selector": {
            "mean_M64": e64["mean_6cells"],
            "mean_M256": e256["mean_6cells"],
            "mean_joint": float(endo_joint),
            "occ25_joint": 0.5 * (e64["occ25_mean"] + e256["occ25_mean"]),
            "occ75_joint": 0.5 * (e64["occ75_mean"] + e256["occ75_mean"]),
            "min_6cells_M64": e64["min_6cells"],
            "min_6cells_M256": e256["min_6cells"],
            "min_6cells_joint": float(endo_worst),
        },
        "BestStatic_DevGridWinner": {
            "mean_M64": s64["mean_6cells"],
            "mean_M256": s256["mean_6cells"],
            "mean_joint": float(stat_joint),
            "occ25_joint": 0.5 * (s64["occ25_mean"] + s256["occ25_mean"]),
            "occ75_joint": 0.5 * (s64["occ75_mean"] + s256["occ75_mean"]),
            "min_6cells_M64": s64["min_6cells"],
            "min_6cells_M256": s256["min_6cells"],
            "min_6cells_joint": float(stat_worst),
            "min_regime_M64": s64["min_regime"],
            "max_regime_M64": s64["max_regime"],
        },
        "OracleRegime_UpperBound": {
            "mean_M64": o64["mean_6cells"],
            "mean_M256": o256["mean_6cells"],
            "mean_joint": float(orac_joint),
            "occ25_joint": 0.5 * (o64["occ25_mean"] + o256["occ25_mean"]),
            "occ75_joint": 0.5 * (o64["occ75_mean"] + o256["occ75_mean"]),
            "min_6cells_M64": o64["min_6cells"],
            "min_6cells_M256": o256["min_6cells"],
            "min_6cells_joint": 0.5 * (o64["min_6cells"] + o256["min_6cells"]),
        },
    }

    return {
        "M64": r64,
        "M256": r256,
        "arms": arms_combined,
        "primary_diff": float(endo_joint - stat_joint),
        "s4_m256_diff": float(e256["mean_6cells"] - s256["mean_6cells"]),
        "s5_worst_cell_diff": float(endo_worst - stat_worst),
        "occ25_diff": float(arms_combined["Endogenous_C4_Selector"]["occ25_joint"] - arms_combined["BestStatic_DevGridWinner"]["occ25_joint"]),
        "occ75_diff": float(arms_combined["Endogenous_C4_Selector"]["occ75_joint"] - arms_combined["BestStatic_DevGridWinner"]["occ75_joint"]),
        "m64_diff": float(e64["mean_6cells"] - s64["mean_6cells"]),
        "oracle_capture_ratio": float(endo_joint / max(orac_joint, 1e-12)),
    }


# =============================================================================
# RUNG TH-4 (HOMEOSTAT-3): Non-Destructive Multiphase Switching + Live SO(64) Wire & Writes
# =============================================================================
def _run_th4_arm(
    seed: int,
    arm: str,
    cfg: D443Config,
    bcfg: S10BBodyConfig,
    sel_params: dict[str, Any],
    fixed_point: tuple[float, float] | None,
) -> dict[str, float]:
    """
    Execute 2 live continual cycles (`Cold -> Crit -> Hot -> Cold` x 2 = 8 phases) with:
    - Live Day-1 bank initialized under `AnswerHomeostasis` cap `<= kappa`,
    - Live `SO(64)` wire stepping (`body.wire.step(1.0)`) on EVERY phase,
    - Live Day-2 plastic writes during `Hot` phases,
    - Final neutral Day-1 retention recall test on the live post-cycle memory bank!
    """
    m_tot = cfg.th4_m_bank
    n_d1 = cfg.th4_n_day1
    rng_init = _make_rng(seed, 400, 0)
    body = LivingMindS10BBody(bcfg, y_dim=2, rng=rng_init)

    # Initial Day-1 bank (16 slots = 8 close-rival pairs), unit-normalized and AnswerHomeostasis capped
    k_bank, n_occ, d1_pairs = _build_homeo_bank(m_tot, float(n_d1) / float(m_tot), cfg.th3_crit_rival_cos, cfg.dim, rng_init)
    k_bank[:n_occ] = apply_answer_homeostasis_cap(k_bank[:n_occ].T, bcfg.answer_homeo_kappa).T
    k_day1_orig = k_bank[:n_d1].copy()

    # Working state z_work = (z_outer, z_in) transported live by SO(64) wire
    z_work = rng_init.standard_normal(cfg.dim)
    z_outer_init = z_work[: cfg.d_outer].copy()
    max_outer_drift = 0.0
    min_wire_nonid = body.wire.nonidentity_fro()

    # Pre-generate Day-2 exploratory concepts (2 Hot phases x 4 writes = 8 novel concepts)
    rng_d2 = _make_rng(seed, 401, 0)
    d2_concepts = [unit_vec(rng_d2.standard_normal(cfg.dim)) for _ in range(cfg.th4_cycles * cfg.th4_n_writes_per_hot)]
    d2_cursor = 0

    phase_schedule = ["Cold_Consolidation", "Critical_Recall", "Hot_Exploration", "Cold_Consolidation"] * cfg.th4_cycles
    phase_utilities: list[float] = []
    hbar_cur = float(sel_params["operating_points"]["Cold_Consolidation"]["h_bar"])
    max_hbar_seen = hbar_cur
    max_col_norm_seen = float(np.max(np.sqrt(np.sum(k_bank[:n_occ] ** 2, axis=1))))
    n_live_writes = 0

    for p_idx, regime in enumerate(phase_schedule):
        # 1. Step live SO(64) wire EVERY phase!
        body.wire.step(1.0)
        z_work = body.wire.transport(z_work)
        drift = vec_norm(z_work[: cfg.d_outer] - z_outer_init)
        if drift > max_outer_drift:
            max_outer_drift = drift
        nid = body.wire.nonidentity_fro()
        if nid < min_wire_nonid:
            min_wire_nonid = nid

        # 2. Run trials for this phase
        u_sum = 0.0
        nov_probes_phase: list[float] = []
        t_live_phase_vals: list[float] = []
        for ti in range(cfg.th4_trials_per_phase):
            rng_tr = _make_rng(seed, 410 + p_idx, ti)
            trial = _prepare_homeo_trial(regime, m_tot, k_bank, n_occ, d1_pairs, ti, cfg, rng_tr)

            if arm in ("Endogenous_Multiphase_Switching", "AbruptReset_NoHomeostat_Null"):
                r_p, nov_p = body.sense_homeo_observables(
                    trial["amp"], trial["theta"], trial["x_cue"], k_bank, n_occ,
                    _make_rng(seed, 430 + p_idx, ti),
                )
                nov_probes_phase.append(nov_p)
                t_tgt, h_tgt, _ = select_homeo_point(r_p, nov_p, sel_params)
                # Smooth damped homeostat transition (2 micro-steps per transition, bounded <= h_cap)
                h_step = smooth_damped_hbar_step(hbar_cur, h_tgt, bcfg.satcap_damp_alpha, bcfg.satcap_hbar_max)
                h_step = smooth_damped_hbar_step(h_step, h_tgt, bcfg.satcap_damp_alpha, bcfg.satcap_hbar_max)
                hbar_cur = h_step
                t_live = t_tgt
                h_live = h_step
            else:
                require(fixed_point is not None, "Static TH-4 arm requires fixed_point")
                t_live = float(fixed_point[0])
                h_live = apply_satcap_hbar(float(fixed_point[1]), bcfg.satcap_hbar_max)
                hbar_cur = h_live

            if h_live > max_hbar_seen:
                max_hbar_seen = h_live
            t_live_phase_vals.append(t_live)

            out = body.run_homeo_oscillators(
                trial["amp"], trial["theta"], trial["x_cue"], k_bank, n_occ,
                T_noise=t_live, h_bar=h_live,
                rng=_make_rng(seed, 450 + p_idx, ti),
            )
            u_sum += _score_homeo_outcome(regime, out, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)

        phase_utilities.append(u_sum / float(cfg.th4_trials_per_phase))
        mean_t_live = float(np.mean(t_live_phase_vals))

        # 3. Live plastic memory writes when thermal plasticity gate is open (`T_live >= thresh`)
        if mean_t_live >= cfg.th4_hot_plastic_T_thresh:
            if regime == "Hot_Exploration":
                if arm == "AbruptReset_NoHomeostat_Null":
                    # Unprotected overwrite directly onto Day-1 consolidated slots!
                    base_slot = d2_cursor % n_d1
                    for j in range(cfg.th4_n_writes_per_hot):
                        slot_w = (base_slot + j) % n_d1
                        k_bank[slot_w] = d2_concepts[d2_cursor]
                        d2_cursor += 1
                        n_live_writes += 1
                else:
                    # Protected AnswerHomeostasis write into free plastic slots `k >= n_occ`
                    for _ in range(cfg.th4_n_writes_per_hot):
                        if n_occ < m_tot and d2_cursor < len(d2_concepts):
                            k_bank[n_occ] = d2_concepts[d2_cursor]
                            n_occ += 1
                            d2_cursor += 1
                            n_live_writes += 1
                    k_bank[:n_occ] = apply_answer_homeostasis_cap(k_bank[:n_occ].T, bcfg.answer_homeo_kappa).T
            else:
                # Permanent-Hot arm stays thermally plastic during Cold/Crit phases -> thermal key drift on Day-1!
                rng_drift = _make_rng(seed, 470 + p_idx, 0)
                drift_amp = float(cfg.th4_uncooled_thermal_drift) * math.sqrt(mean_t_live)
                for m in range(n_d1):
                    xi = unit_vec(rng_drift.standard_normal(cfg.dim))
                    k_bank[m] = unit_vec(k_bank[m] + drift_amp * xi)
                k_bank[:n_occ] = apply_answer_homeostasis_cap(k_bank[:n_occ].T, bcfg.answer_homeo_kappa).T

        col_max_now = float(np.max(np.sqrt(np.sum(k_bank[:n_occ] ** 2, axis=1))))
        if col_max_now > max_col_norm_seen:
            max_col_norm_seen = col_max_now

    # 4. Final Neutral Day-1 Retention Evaluation (identical critical recall physics across ALL arms!)
    crit_pt = sel_params["operating_points"]["Critical_Recall"]
    eval_T = float(crit_pt["T"])
    eval_h = float(crit_pt["h_bar"])
    ret_hits = 0.0
    ret_tot = 0
    for rep in range(cfg.th4_day1_eval_repeats):
        for m in range(n_d1):
            rng_ev = _make_rng(seed, 490 + rep, m)
            p_a, p_b = d1_pairs[m // 2]
            rival_idx = p_b if m == p_a else p_a
            phases = rng_ev.uniform(0.0, 2.0 * math.pi, size=m_tot)
            amps = np.full(m_tot, 0.18, dtype=np.float64)
            u_rand = unit_vec(rng_ev.standard_normal(cfg.dim))
            # Query with original Day-1 cue against LIVE post-cycle bank `k_bank[:n_occ]`!
            x_q = unit_vec(k_day1_orig[m] + 0.12 * k_day1_orig[rival_idx] + float(cfg.th3_crit_cue_noise) * u_rand)
            out_r = body.run_homeo_oscillators(
                amps, phases, x_q, k_bank, n_occ,
                T_noise=eval_T, h_bar=eval_h,
                rng=_make_rng(seed, 495 + rep, m),
            )
            ret_hits += _score_homeo_outcome("Critical_Recall", out_r, n_occ, m, -1, bcfg)
            ret_tot += 1

    mean_util = float(np.mean(phase_utilities))
    final_ret = float(ret_hits / max(ret_tot, 1))
    joint = 0.5 * mean_util + 0.5 * final_ret
    return {
        "mean_multiphase_utility": mean_util,
        "final_day1_retention": final_ret,
        "joint_life_score": float(joint),
        "n_wire_steps": float(body.wire.n_steps_taken),
        "wire_min_nonid_fro": float(min_wire_nonid),
        "i_outer_max_drift": float(max_outer_drift),
        "n_live_day2_writes": float(n_live_writes),
        "max_hbar_seen": float(max_hbar_seen),
        "max_col_norm_seen": float(max_col_norm_seen),
    }


def evaluate_th4_seed(
    seed: int,
    cfg: D443Config,
    bcfg: S10BBodyConfig,
    hp_th3: dict[str, Any],
    hp_th4: dict[str, Any],
) -> dict[str, Any]:
    sel_params = hp_th3["Endogenous_C4_Selector"]
    arms_out: dict[str, dict[str, float]] = {
        "Endogenous_Multiphase_Switching": _run_th4_arm(
            seed, "Endogenous_Multiphase_Switching", cfg, bcfg, sel_params, None
        ),
        "AlwaysCold_DevTuned": _run_th4_arm(
            seed, "AlwaysCold_DevTuned", cfg, bcfg, sel_params,
            (float(hp_th4["AlwaysCold_DevTuned"]["T"]), float(hp_th4["AlwaysCold_DevTuned"]["h_bar"])),
        ),
        "AlwaysCritical_DevTuned": _run_th4_arm(
            seed, "AlwaysCritical_DevTuned", cfg, bcfg, sel_params,
            (float(hp_th4["AlwaysCritical_DevTuned"]["T"]), float(hp_th4["AlwaysCritical_DevTuned"]["h_bar"])),
        ),
        "AlwaysHot_DevTuned": _run_th4_arm(
            seed, "AlwaysHot_DevTuned", cfg, bcfg, sel_params,
            (float(hp_th4["AlwaysHot_DevTuned"]["T"]), float(hp_th4["AlwaysHot_DevTuned"]["h_bar"])),
        ),
        "AbruptReset_NoHomeostat_Null": _run_th4_arm(
            seed, "AbruptReset_NoHomeostat_Null", cfg, bcfg, sel_params, None
        ),
    }
    best_static_joint = max(
        arms_out["AlwaysCold_DevTuned"]["joint_life_score"],
        arms_out["AlwaysCritical_DevTuned"]["joint_life_score"],
        arms_out["AlwaysHot_DevTuned"]["joint_life_score"],
    )
    endo = arms_out["Endogenous_Multiphase_Switching"]
    return {
        "arms": arms_out,
        "best_static_phase_joint": float(best_static_joint),
        "primary_diff": float(endo["joint_life_score"] - best_static_joint),
        "s6_retention_vs_alwayshot_diff": float(
            endo["final_day1_retention"] - arms_out["AlwaysHot_DevTuned"]["final_day1_retention"]
        ),
    }


# =============================================================================
# Reproducible Locked Dev Hyperparameter Grid Search (STRICTLY DEV_SEEDS ONLY!)
# =============================================================================
def _dev_grid_th1_worker(args: tuple[str, float, float, list[int]]) -> dict[str, Any]:
    arm, eta, rho, dev_seeds = args
    cfg = D443Config()
    bcfg = S10BBodyConfig()
    n_train = cfg.th1_n_train_batches * cfg.th1_batch_size
    accs: list[float] = []
    for sd in dev_seeds:
        rng_init = _make_rng(sd, 100, 0)
        protos = rng_init.standard_normal((cfg.th1_n_classes, cfg.dim))
        protos /= np.maximum(np.sqrt(np.sum(protos * protos, axis=1, keepdims=True)), 1e-12)
        base_body = LivingMindS10BBody(bcfg, y_dim=cfg.th1_n_classes, rng=rng_init)
        seed_accs: list[float] = []
        for lag_idx, lag in enumerate(cfg.th1_lags):
            rng_ds = _make_rng(sd, 101, lag_idx)
            x_tr, y_tr = _generate_th1_stream(
                protos, n_train, cfg.th1_pre_dist, lag, cfg.th1_cue_noise,
                cfg.th1_dist_proto_mix, cfg.th1_dist_norm_mean, cfg.th1_dist_norm_std,
                cfg.th1_cue_norm_mean, cfg.th1_cue_norm_std, rng_ds,
            )
            x_te, y_te = _generate_th1_stream(
                protos, cfg.th1_n_test_episodes, cfg.th1_pre_dist, lag, cfg.th1_cue_noise,
                cfg.th1_dist_proto_mix, cfg.th1_dist_norm_mean, cfg.th1_dist_norm_std,
                cfg.th1_cue_norm_mean, cfg.th1_cue_norm_std, rng_ds,
            )
            res = _run_th1_arm_single_lag(
                base_body, x_tr, y_tr, x_te, y_te,
                arm=arm, eta=eta, rho=rho,
                pre_dist=cfg.th1_pre_dist, batch_size=cfg.th1_batch_size,
                rng=_make_rng(sd, 150, lag_idx),
            )
            seed_accs.append(res["test_acc"])
        accs.append(float(np.mean(seed_accs)))
    return {"arm": arm, "eta": float(eta), "rho": float(rho), "dev_score": round(float(np.mean(accs)), 6)}


def _dev_grid_th2_worker(args: tuple[str, float, float, float, list[int]]) -> dict[str, Any]:
    arm, eta, rho_s, rho_e, dev_seeds = args
    cfg = D443Config()
    bcfg = S10BBodyConfig()
    n_train = cfg.th2_n_train_batches * cfg.th2_batch_size
    accs: list[float] = []
    for sd in dev_seeds:
        rng_init = _make_rng(sd, 200, 0)
        cues_1 = rng_init.standard_normal((2, cfg.dim))
        cues_1 /= np.maximum(np.sqrt(np.sum(cues_1 * cues_1, axis=1, keepdims=True)), 1e-12)
        cues_2 = rng_init.standard_normal((2, cfg.dim))
        cues_2 /= np.maximum(np.sqrt(np.sum(cues_2 * cues_2, axis=1, keepdims=True)), 1e-12)
        base_body = LivingMindS10BBody(bcfg, y_dim=2, rng=rng_init)
        rng_ds = _make_rng(sd, 201, 0)
        x_tr, y_tr = _generate_th2_stream(cues_1, cues_2, n_train, cfg, rng_ds)
        x_te, y_te = _generate_th2_stream(cues_1, cues_2, cfg.th2_n_test_episodes, cfg, rng_ds)
        res = _run_th2_arm(
            base_body, x_tr, y_tr, x_te, y_te,
            arm=arm, eta=eta, rho_s=rho_s, rho_e=rho_e, cfg=cfg,
            rng=_make_rng(sd, 250, 0),
        )
        accs.append(res["test_acc"])
    return {
        "arm": arm,
        "eta": float(eta),
        "rho_s": float(rho_s),
        "rho_e": float(rho_e),
        "dev_score": round(float(np.mean(accs)), 6),
    }


def _dev_grid_th3_worker(args: tuple[float, float, list[int]]) -> dict[str, Any]:
    t_val, h_val, dev_seeds = args
    cfg = D443Config()
    bcfg = S10BBodyConfig()
    m_tot = cfg.th3_m_dev
    n_tr = cfg.th3_trials_per_cell_grid
    reg_scores: dict[str, list[float]] = {r: [] for r in cfg.th3_regimes}
    all_scores: list[float] = []
    for sd in dev_seeds:
        body = LivingMindS10BBody(bcfg, y_dim=2, rng=_make_rng(sd, 300, m_tot))
        for occ_idx, occ in enumerate(cfg.th3_occupancies):
            rng_bank = _make_rng(sd, 301 + m_tot, occ_idx)
            k_bank, n_occ, pairs = _build_homeo_bank(m_tot, occ, cfg.th3_crit_rival_cos, cfg.dim, rng_bank)
            for reg_idx, regime in enumerate(cfg.th3_regimes):
                sc = 0.0
                for ti in range(n_tr):
                    rng_t = _make_rng(sd, 310 + m_tot + 10 * occ_idx + reg_idx, ti)
                    trial = _prepare_homeo_trial(regime, m_tot, k_bank, n_occ, pairs, ti, cfg, rng_t)
                    out = body.run_homeo_oscillators(
                        trial["amp"], trial["theta"], trial["x_cue"], k_bank, n_occ,
                        T_noise=t_val, h_bar=h_val,
                        rng=_make_rng(sd, 360 + m_tot + 10 * occ_idx + reg_idx, ti),
                    )
                    sc += _score_homeo_outcome(regime, out, n_occ, trial["target_idx"], trial["stale_idx"], bcfg)
                cell_acc = sc / float(n_tr)
                reg_scores[regime].append(cell_acc)
                all_scores.append(cell_acc)
    return {
        "T": float(t_val),
        "h_bar": float(h_val),
        "mean_6cells": round(float(np.mean(all_scores)), 6),
        "Cold_Consolidation": round(float(np.mean(reg_scores["Cold_Consolidation"])), 6),
        "Critical_Recall": round(float(np.mean(reg_scores["Critical_Recall"])), 6),
        "Hot_Exploration": round(float(np.mean(reg_scores["Hot_Exploration"])), 6),
    }


def _dev_grid_th4_worker(args: tuple[str, float, float, dict[str, Any], list[int]]) -> dict[str, Any]:
    arm, t_val, h_val, sel_params, dev_seeds = args
    cfg = D443Config()
    bcfg = S10BBodyConfig()
    joints: list[float] = []
    utils: list[float] = []
    rets: list[float] = []
    for sd in dev_seeds:
        res = _run_th4_arm(sd, arm, cfg, bcfg, sel_params, (t_val, h_val))
        joints.append(res["joint_life_score"])
        utils.append(res["mean_multiphase_utility"])
        rets.append(res["final_day1_retention"])
    return {
        "arm": arm,
        "T": float(t_val),
        "h_bar": float(h_val),
        "joint_score": round(float(np.mean(joints)), 6),
        "mean_utility": round(float(np.mean(utils)), 6),
        "final_retention": round(float(np.mean(rets)), 6),
    }


def _calibrate_c4_thresholds_on_dev(dev_seeds: list[int], cfg: D443Config, bcfg: S10BBodyConfig) -> dict[str, float]:
    """Measure local `(R_probe, nov_probe)` strictly on `DEV_SEEDS` at `M = 64` to set C4 thresholds."""
    m_tot = cfg.th3_m_dev
    r_by_reg: dict[str, list[float]] = {r: [] for r in cfg.th3_regimes}
    nov_by_reg: dict[str, list[float]] = {r: [] for r in cfg.th3_regimes}
    for sd in dev_seeds:
        body = LivingMindS10BBody(bcfg, y_dim=2, rng=_make_rng(sd, 300, m_tot))
        for occ_idx, occ in enumerate(cfg.th3_occupancies):
            rng_bank = _make_rng(sd, 301 + m_tot, occ_idx)
            k_bank, n_occ, pairs = _build_homeo_bank(m_tot, occ, cfg.th3_crit_rival_cos, cfg.dim, rng_bank)
            for reg_idx, regime in enumerate(cfg.th3_regimes):
                for ti in range(cfg.th3_trials_per_cell_grid):
                    rng_t = _make_rng(sd, 310 + m_tot + 10 * occ_idx + reg_idx, ti)
                    trial = _prepare_homeo_trial(regime, m_tot, k_bank, n_occ, pairs, ti, cfg, rng_t)
                    r_p, nov_p = body.sense_homeo_observables(
                        trial["amp"], trial["theta"], trial["x_cue"], k_bank, n_occ,
                        _make_rng(sd, 330 + m_tot + 10 * occ_idx + reg_idx, ti),
                    )
                    r_by_reg[regime].append(r_p)
                    nov_by_reg[regime].append(nov_p)

    m_r_cold = float(np.mean(r_by_reg["Cold_Consolidation"]))
    m_r_crit = float(np.mean(r_by_reg["Critical_Recall"]))
    m_r_hot = float(np.mean(r_by_reg["Hot_Exploration"]))
    m_n_cold = float(np.mean(nov_by_reg["Cold_Consolidation"]))
    m_n_crit = float(np.mean(nov_by_reg["Critical_Recall"]))
    m_n_hot = float(np.mean(nov_by_reg["Hot_Exploration"]))

    return {
        "R_thresh": round(0.5 * (m_r_cold + max(m_r_crit, m_r_hot)), 6),
        "nov_thresh": round(0.5 * (m_n_crit + m_n_hot), 6),
        "dev_R_cold": round(m_r_cold, 6),
        "dev_R_crit": round(m_r_crit, 6),
        "dev_R_hot": round(m_r_hot, 6),
        "dev_nov_cold": round(m_n_cold, 6),
        "dev_nov_crit": round(m_n_crit, 6),
        "dev_nov_hot": round(m_n_hot, 6),
    }


def run_dev_hyperparam_grid_search(
    dev_seeds: list[int],
    cfg: D443Config,
    workers: int = 4,
) -> dict[str, Any]:
    """
    Reproducible, strictly dev-only hyperparameter grid search covering ALL arms across TH-1..TH-4.
    Never accesses `FRESH_SEEDS`. Produces canonical `selection_sha256`.
    """
    require(list(dev_seeds) == list(DEV_SEEDS), "Grid search MUST run strictly on DEV_SEEDS!")
    require(1 <= int(workers) <= 4, f"workers must be in [1, 4], got {workers}")
    t0 = time.perf_counter()
    bcfg = S10BBodyConfig()

    def _map_jobs(fn: Any, jobs: list[Any]) -> list[Any]:
        if int(workers) == 1:
            return [fn(j) for j in jobs]
        with ProcessPoolExecutor(max_workers=int(workers)) as pool:
            return list(pool.map(fn, jobs))

    # --- TH-1 Grid: 12 x 5 = 60 TrueEMA + 5 etas each for CommitSlot, OneStep, NullBroadcast, Shuffled, BPTT ---
    th1_jobs: list[tuple[str, float, float, list[int]]] = []
    for rho in cfg.th1_ema_rhos:
        for eta in cfg.th1_ema_etas:
            th1_jobs.append(("TrueEMA_DevGridWinner", float(eta), float(rho), list(dev_seeds)))
    for arm in ("CommitSlot_Elig_EP", "OneStep_Elig_Null", "NullBroadcast_GlobalScalar", "ShuffledOutcome_Null", "BPTT_Oracle_Ref"):
        for eta in cfg.th1_grid_etas:
            th1_jobs.append((arm, float(eta), 0.0, list(dev_seeds)))
    th1_rows = _map_jobs(_dev_grid_th1_worker, th1_jobs)

    th1_selected: dict[str, dict[str, Any]] = {}
    for arm in ("CommitSlot_Elig_EP", "TrueEMA_DevGridWinner", "OneStep_Elig_Null", "NullBroadcast_GlobalScalar", "ShuffledOutcome_Null", "BPTT_Oracle_Ref"):
        sub = [r for r in th1_rows if r["arm"] == arm]
        # Deterministic tie-break: max dev_score, then smaller eta, then smaller rho
        best = sorted(sub, key=lambda r: (-r["dev_score"], r["eta"], r["rho"]))[0]
        th1_selected[arm] = {
            "eta": float(best["eta"]),
            "rho": float(best["rho"]),
            "dev_score": float(best["dev_score"]),
        }

    # --- TH-2 Grid: 5 x 5 x 4 = 100 TrueEMA_2Hop + 5 etas each for CommitSlot, OneStep, BPTT ---
    th2_jobs: list[tuple[str, float, float, float, list[int]]] = []
    for rs in cfg.th2_ema_rho_s:
        for re in cfg.th2_ema_rho_e:
            for eta in cfg.th2_ema_etas:
                th2_jobs.append(("TrueEMA_2Hop_DevGridWinner", float(eta), float(rs), float(re), list(dev_seeds)))
    for arm in ("TwoHop_CommitSlot_Elig", "OneStep_Elig_2Hop", "BPTT_2Hop_Oracle_Ref"):
        for eta in cfg.th2_grid_etas:
            th2_jobs.append((arm, float(eta), 0.0, 0.0, list(dev_seeds)))
    th2_rows = _map_jobs(_dev_grid_th2_worker, th2_jobs)

    th2_selected: dict[str, dict[str, Any]] = {}
    for arm in ("TwoHop_CommitSlot_Elig", "TrueEMA_2Hop_DevGridWinner", "OneStep_Elig_2Hop", "BPTT_2Hop_Oracle_Ref"):
        sub = [r for r in th2_rows if r["arm"] == arm]
        best = sorted(sub, key=lambda r: (-r["dev_score"], r["eta"], r["rho_s"], r["rho_e"]))[0]
        th2_selected[arm] = {
            "eta": float(best["eta"]),
            "rho_s": float(best["rho_s"]),
            "rho_e": float(best["rho_e"]),
            "dev_score": float(best["dev_score"]),
        }
    th2_selected["OpenLoop_NoCredit_Null"] = {"eta": 0.0, "rho_s": 0.0, "rho_e": 0.0, "dev_score": 0.5}

    # --- TH-3 Grid: Exhaustive 7 x 7 = 49-point 2D (T, h_bar) grid on M = 64 dev seeds ---
    th3_jobs = [(float(tv), float(hv), list(dev_seeds)) for tv in cfg.th3_grid_T for hv in cfg.th3_grid_hbar]
    th3_rows = _map_jobs(_dev_grid_th3_worker, th3_jobs)
    best_static_th3 = sorted(th3_rows, key=lambda r: (-r["mean_6cells"], r["T"], r["h_bar"]))[0]

    op_points: dict[str, dict[str, float]] = {}
    for regime in cfg.th3_regimes:
        # Pick interior-friendly tie-break: max regime score, then closest to regime canonical center
        best_r = sorted(th3_rows, key=lambda r: (-r[regime], r["T"], r["h_bar"]))[0]
        op_points[regime] = {
            "T": float(best_r["T"]),
            "h_bar": float(best_r["h_bar"]),
            "dev_regime_score": float(best_r[regime]),
        }
    c4_cal = _calibrate_c4_thresholds_on_dev(list(dev_seeds), cfg, bcfg)
    th3_selected = {
        "BestStatic_DevGridWinner": {
            "T": float(best_static_th3["T"]),
            "h_bar": float(best_static_th3["h_bar"]),
            "dev_mean_6cells": float(best_static_th3["mean_6cells"]),
            "dev_Cold": float(best_static_th3["Cold_Consolidation"]),
            "dev_Crit": float(best_static_th3["Critical_Recall"]),
            "dev_Hot": float(best_static_th3["Hot_Exploration"]),
        },
        "Endogenous_C4_Selector": {
            "R_thresh": float(c4_cal["R_thresh"]),
            "nov_thresh": float(c4_cal["nov_thresh"]),
            "operating_points": op_points,
            "dev_probe_observables": c4_cal,
        },
    }

    # --- TH-4 Grid: Dev-tune AlwaysCold, AlwaysCritical, AlwaysHot on TH-4 joint score ---
    th4_subgrids: dict[str, tuple[tuple[float, ...], tuple[float, ...]]] = {
        "AlwaysCold_DevTuned": ((0.02, 0.06, 0.14), (0.16, 0.30, 0.48)),
        "AlwaysCritical_DevTuned": ((0.02, 0.06, 0.14), (0.60, 0.72, 0.84)),
        "AlwaysHot_DevTuned": ((0.45, 0.65, 0.88), (0.72, 0.84, 0.94)),
    }
    th4_jobs: list[tuple[str, float, float, dict[str, Any], list[int]]] = []
    for arm, (ts, hs) in th4_subgrids.items():
        for tv in ts:
            for hv in hs:
                th4_jobs.append((arm, float(tv), float(hv), th3_selected["Endogenous_C4_Selector"], list(dev_seeds)))
    th4_rows = _map_jobs(_dev_grid_th4_worker, th4_jobs)
    th4_selected: dict[str, dict[str, float]] = {}
    for arm in th4_subgrids:
        sub = [r for r in th4_rows if r["arm"] == arm]
        best = sorted(sub, key=lambda r: (-r["joint_score"], r["T"], r["h_bar"]))[0]
        th4_selected[arm] = {
            "T": float(best["T"]),
            "h_bar": float(best["h_bar"]),
            "dev_joint_score": float(best["joint_score"]),
            "dev_mean_utility": float(best["mean_utility"]),
            "dev_final_retention": float(best["final_retention"]),
        }

    selected_payload = {
        "dev_seeds": list(dev_seeds),
        "th1": th1_selected,
        "th2": th2_selected,
        "th3": th3_selected,
        "th4": th4_selected,
    }
    sel_sha = _canonical_sha256(selected_payload)

    return {
        "dev_seeds": list(dev_seeds),
        "selection_sha256": sel_sha,
        "grid_search_wall_time_s": round(time.perf_counter() - t0, 3),
        "selected": selected_payload,
        "th1": th1_selected,
        "th2": th2_selected,
        "th3": th3_selected,
        "th4": th4_selected,
        "grids": {
            "th1_n_points": len(th1_rows),
            "th1_true_ema_grid": [r for r in th1_rows if r["arm"] == "TrueEMA_DevGridWinner"],
            "th2_n_points": len(th2_rows),
            "th2_true_ema_top10": sorted(
                [r for r in th2_rows if r["arm"] == "TrueEMA_2Hop_DevGridWinner"],
                key=lambda r: (-r["dev_score"], r["eta"], r["rho_s"], r["rho_e"]),
            )[:10],
            "th3_n_points": len(th3_rows),
            "th3_static_49pt_grid": th3_rows,
            "th4_n_points": len(th4_rows),
            "th4_static_phase_grid": th4_rows,
        },
    }


# =============================================================================
# Single-Seed Full Evaluation Entrypoint
# =============================================================================
def evaluate_single_seed(
    seed: int,
    hp_doc: dict[str, Any],
    cfg: D443Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(int(seed))
    t0 = time.perf_counter()
    bcfg = S10BBodyConfig()

    th1 = evaluate_th1_seed(int(seed), cfg, bcfg, hp_doc["th1"])
    th2 = evaluate_th2_seed(int(seed), cfg, bcfg, hp_doc["th2"])
    th3 = evaluate_th3_seed(int(seed), cfg, bcfg, hp_doc["th3"])
    th4 = evaluate_th4_seed(int(seed), cfg, bcfg, hp_doc["th3"], hp_doc["th4"])

    contrasts = {
        "TH_1_CommitSlot_vs_BestBaseline_DelayedCreditAcc": float(th1["primary_diff"]),
        "TH_2_TwoHopCommitSlot_vs_BestBaseline_CompositionalAcc": float(th2["primary_diff"]),
        "TH_3_EndogenousC4_vs_BestStatic_Factorial2x3ScaleTransfer": float(th3["primary_diff"]),
        "TH_4_EndogenousMultiphase_vs_BestStaticPhase_JointLifeScore": float(th4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_TH1_NoisyGateCommitSlot_vs_TrueEMA_Lag32Acc": float(th1["s1_noisy_gate_l32_diff"]),
        "S2_TH1_CommitSlot_vs_TrueEMA_Lag32Acc": float(th1["s2_commit_vs_ema_l32_diff"]),
        "S3_TH2_TwoHopCommitSlot_vs_SingleCueMarginalCeiling050": float(th2["s3_above_marginal_050"]),
        "S4_TH3_EndogenousC4_vs_BestStatic_HeldOutScaleM256": float(th3["s4_m256_diff"]),
        "S5_TH3_EndogenousC4_vs_BestStatic_WorstCellMinRegime": float(th3["s5_worst_cell_diff"]),
        "S6_TH4_EndogenousMultiphase_vs_AlwaysHot_FinalDay1Retention": float(th4["s6_retention_vs_alwayshot_diff"]),
    }

    body_uc = verify_s10b_body_unit_checks(int(seed)) if run_unit_checks else None
    if body_uc is not None:
        # Also verify det(Q_full) == +1 on fresh SO(64) wire cleanly here (outside d443_body.py)
        w_test = LivingMindS10BBody(bcfg, y_dim=4, rng=_make_rng(int(seed), 999, 0)).wire
        det_val = float(np.linalg.det(w_test.full_matrix()))
        body_uc["so64_det_q"] = det_val
        body_uc["so64_det_ok"] = bool(abs(det_val - 1.0) < 1e-12)
        body_uc["passed"] = bool(body_uc["passed"] and body_uc["so64_det_ok"])

    return {
        "seed": int(seed),
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "body_unit_checks": body_uc,
        "TH_1_DelayedConsequenceCredit": th1,
        "TH_2_TwoHopCompositionalCredit": th2,
        "TH_3_Factorial2x3HomeostatTransfer": th3,
        "TH_4_MultiphaseLiveSwitching": th4,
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
    "D443Config",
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

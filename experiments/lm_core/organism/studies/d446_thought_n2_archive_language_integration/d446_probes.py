"""
Stage S11 (`d446_thought_n2_archive_language_integration`) Benchmark Harness (`d446_probes.py`):
4 Pre-Registered Primary Confirmatory Rungs (`TNAL-1..TNAL-4`, Holm `m = 4`, `alpha = 0.05`),
6 Strictly Non-Duplicate Secondary Mechanistic Contrasts (`S1..S6`, Directional BH-FDR `m = 6`, `q = 0.05`),
and Exhaustive Locked Reproducible Dev Hyperparameter Grid Search (`run_dev_hyperparam_grid_search`).

Integrates `THOUGHT` (#14) + `N2` (#10) + Equal-Budget `ARCHIVE` (#12) + Grounded `LANGUAGE` (#16)
directly realizing Wave 22 Lean 4 Theorems 1, 3, and 4 with ZERO self-inverse `Q^T Q` wire tricks,
ZERO scripted arm/regime branches, strictly unit-normalized inputs, and causal `SO(64)` wire kill-tests
(`>= 25 pp` drop) in `TNAL-1`, `TNAL-2`, and `TNAL-3`.

Pure Python stdlib + NumPy + read-only `FoldCoreArchive` ONLY (ZERO `scipy`, ZERO ML/autograd,
ZERO `pickle`, ZERO bare `assert`s).
"""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
import hashlib
import itertools
import json
import math
import os
from pathlib import Path
import re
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

from d446_body import (  # noqa: E402
    NonAbelianSO64Wire,
    PacemakerOscillator,
    S11BodyConfig,
    StrictMinPotentialS1x3,
    TwoRegisterThoughtState,
    banned_step_d440,
    build_householder_so_d,
    c0_associative_recall_lohe,
    d4_group_apply,
    d4_regular_rep_48,
    fit_spd_whitener_ns,
    interrog_step_4phase,
    learn_ridge_operator_ns,
    learn_so_transition_ns,
    lohe_2way_compete,
    lohe_decode_token,
    lohe_nway_compete,
    lohe_z2_polarity_compete,
    make_so_d_givens_householder,
    mat_frob_norm,
    newton_schulz_polar,
    offline_sleep_orth_page_ns,
    per_token_poe_step_probs,
    pol_quat,
    precompute_c0_positive_gram,
    readout_threshold_lit,
    require,
    row_unit_normalize,
    spd_lohe_polysemy_decide,
    unit_vec,
    vec_norm,
    verify_s11_body_unit_checks,
)
from d446_vault import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    ProductBundleFoldCoreArchive,
    fit_optimal_commuting_so_pair,
    verify_haar_payload_fiber_vault_invariance,
    verify_matrix_is_sym_spd,
    verify_n2_hessians_spd,
    verify_so_det_plus_one,
)

DEV_SEEDS: list[int] = [44601, 44602, 44603, 44604, 44605]
FRESH_SEEDS: list[int] = list(range(44611, 44631))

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
    ("TNAL_1_PacemakerFreeRoll_vs_BestComparator_DecisionAcc", "TNAL-1", "positive", "wilcoxon"),
    ("TNAL_2_StrictMinNonAbelianN2_vs_BestComparator_MultiHopAcc", "TNAL-2", "positive", "wilcoxon"),
    ("TNAL_3_SleepOrthArchive_vs_BestEqualCap72Comparator_4DayAcc", "TNAL-3", "positive", "wilcoxon"),
    ("TNAL_4_FullGroundedLang_vs_BestSingleFactorAblation_UnifiedScore", "TNAL-4", "positive", "wilcoxon"),
)

# 6 Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR m = 6, q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_TNAL1_PacemakerFreeRoll_vs_AblateCtxMidRoll_CausalDrop", "TNAL-1", "positive"),
    ("S2_TNAL2_NonAbelianN2_vs_AbelianCommuting_DeepHopsL34", "TNAL-2", "positive"),
    ("S3_TNAL3_SleepOrth_vs_SleepNoOrth_PureOfflineOrthGain", "TNAL-3", "positive"),
    ("S4_TNAL3_SleepOrth_vs_SleepWireFrozen_ActiveSO64WireCausality", "TNAL-3", "positive"),
    ("S5_TNAL4_SPDLohe_vs_EuclideanLohe_PolysemyRescue", "TNAL-4", "positive"),
    ("S6_TNAL4_PerTokenPoEZ2_vs_SentenceGateNoZ2_GroundingAcc", "TNAL-4", "positive"),
)


@dataclass(frozen=True)
class D446Config:
    """Task geometry and locked symmetric dev hyperparameter search grids for Stage S11 (`d446`)."""

    dim: int = 64
    d_outer: int = 16
    d_in: int = 48

    # TNAL-1: PacemakerCycle-Gated Observation-Off Free-Roll Thought (K_free = 8)
    tnal1_k_free: int = 8
    tnal1_n_trans_train: int = 220
    tnal1_trans_noise_norm: float = 0.24
    tnal1_n_goal_train: int = 20
    tnal1_goal_noise_norm: float = 1.65
    tnal1_n_episodes: int = 160
    tnal1_deceptive_prob: float = 0.56
    tnal1_ctx_obs_noise_norm: float = 0.28
    tnal1_s0_noise_norm: float = 1.45
    tnal1_lam_goal_grid: tuple[float, ...] = (1e-4, 1e-3, 1e-2, 0.05, 0.25, 1.0, 4.0, 20.0, 100.0)
    tnal1_myopic_sign_grid: tuple[float, ...] = (1.0, -1.0)

    # TNAL-2: Strict-Minimum Multi-Hop Non-Abelian D_4 Predictive Steering (L in {2, 3, 4})
    tnal2_horizons: tuple[int, ...] = (2, 3, 4)
    tnal2_episodes_per_horizon: int = 32
    tnal2_n_trans_per_state_hi: int = 20
    tnal2_n_trans_per_state_lo: int = 2
    tnal2_trans_noise_norm: float = 1.35
    tnal2_corr_noise_scale: float = 0.44
    tnal2_p_slip_hop0: float = 0.36
    tnal2_phase_pert_std: float = 0.16
    tnal2_lam_trans_grid: tuple[float, ...] = (1e-4, 1e-3, 1e-2, 0.08, 0.40, 2.0, 10.0, 50.0, 400.0)

    # TNAL-3: Honest No-Eviction Equal-Capacity M_total = 72 4-Day Sleep Consolidation
    tnal3_n_days: int = 4
    tnal3_concepts_per_day: int = 18
    tnal3_m_total: int = 72
    tnal3_k_exposures: int = 6
    tnal3_queries_per_concept: int = 5
    tnal3_n_wire_train: int = 220
    tnal3_wire_noise_norm: float = 0.24
    tnal3_exp_iso_noise_norm: float = 0.72
    tnal3_exp_topic_noise: float = 0.42
    tnal3_exp_glob_noise: float = 0.28
    tnal3_q_iso_noise_norm: float = 0.56
    tnal3_q_topic_noise: float = 0.78
    tnal3_q_glob_noise: float = 0.50
    tnal3_day_exp_noise_norm: float = 0.52
    tnal3_day_q_noise_norm: float = 0.52
    tnal3_c0_gamma_lat: float = 0.012
    tnal3_lam_orth_grid: tuple[float, ...] = (1e-4, 1e-3, 1e-2, 0.04, 0.12, 0.40, 1.50, 6.0, 30.0)
    tnal3_w_ctx_grid: tuple[float, ...] = (0.0, 0.10, 0.25, 0.55, 1.10, 2.20, 4.50, 9.0, 18.0)

    # TNAL-4: Grounded Language (4A: SPD Polysemy, 4B: PoE + Z_2 Polarity, 4C: 4-Phase Interrogative)
    tnal4_poly_dim: int = 20
    tnal4_poly_n_words: int = 12
    tnal4_poly_n_train_per_sense: int = 18
    tnal4_poly_n_test_per_sense: int = 16
    tnal4_poly_nuis_dims: int = 12
    tnal4_poly_nuis_std: float = 2.60
    tnal4_poly_disc_std: float = 0.40
    tnal4_poly_sep: float = 0.92
    tnal4_lam_spd_grid: tuple[float, ...] = (1e-4, 1e-3, 1e-2, 0.05, 0.20, 0.80, 3.50, 18.0, 100.0)

    tnal4_n_poe_queries: int = 64
    tnal4_poe_cue_noise: float = 0.72
    tnal4_n_z2_queries: int = 64
    tnal4_z2_quat_noise: float = 0.40
    tnal4_sg_n_samples: int = 4
    tnal4_sg_temp_grid: tuple[float, ...] = (0.12, 0.30, 0.60, 1.00, 1.65, 2.80, 4.80)
    tnal4_sg_theta_grid: tuple[float, ...] = (0.50, 0.65, 0.78, 0.88, 0.96, 1.00)
    tnal4_er_canonical_thresh: float = 0.50

    tnal4_n_interrog_queries: int = 48
    tnal4_interrog_cue_noise: float = 0.68
    tnal4_unconst_bias_grid: tuple[float, ...] = (-0.80, -0.30, 0.0, 0.15, 0.30, 0.45, 0.70, 1.20)


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> None:
    require(isinstance(seed, int) and not isinstance(seed, bool) and seed > 0, f"Invalid seed: {seed!r}")


# =============================================================================
# RUNG TNAL-1: PacemakerCycle-Gated Observation-Off Free-Roll Thought
# =============================================================================
def _build_tnal1_world(seed: int, cfg: D446Config) -> dict[str, Any]:
    rng = _make_rng(seed, 1, 10)
    d_in = cfg.d_in
    d_out = cfg.d_outer

    # True non-Abelian world operators T_A, T_B in SO(48) (NEVER given to mind directly!)
    t_a = make_so_d_givens_householder(d_in, rng, angle_low=0.95, angle_high=2.45)
    t_b = make_so_d_givens_householder(d_in, rng, angle_low=0.95, angle_high=2.45)
    comm_fro = mat_frob_norm((t_a @ t_b) - (t_b @ t_a))

    # Noisy 1-step training pairs for learning R_hat_A, R_hat_B
    sig_tr = cfg.tnal1_trans_noise_norm / math.sqrt(float(d_in))
    x_tr_a = row_unit_normalize(rng.standard_normal((cfg.tnal1_n_trans_train, d_in)))
    y_tr_a = row_unit_normalize((x_tr_a @ t_a.T) + sig_tr * rng.standard_normal((cfg.tnal1_n_trans_train, d_in)))
    x_tr_b = row_unit_normalize(rng.standard_normal((cfg.tnal1_n_trans_train, d_in)))
    y_tr_b = row_unit_normalize((x_tr_b @ t_b.T) + sig_tr * rng.standard_normal((cfg.tnal1_n_trans_train, d_in)))

    # Correlated context-to-goal coupling M_true (48 x 16) learned from noisy correlated pairs
    m_true = newton_schulz_polar(rng.standard_normal((d_in, d_out))) * math.sqrt(float(d_out))
    # Build genuinely ill-conditioned context covariance (condition ~ 45) for interior ridge U-curve
    u_ctx = build_householder_so_d(d_out, rng)
    ctx_scales = np.geomspace(2.2, 0.16, d_out)
    a_corr = (u_ctx * ctx_scales[None, :]) @ u_ctx.T

    sig_g = cfg.tnal1_goal_noise_norm / math.sqrt(float(d_in))
    x_goal_tr = row_unit_normalize(rng.standard_normal((cfg.tnal1_n_goal_train, d_out)) @ a_corr.T)
    y_goal_clean = row_unit_normalize(x_goal_tr @ m_true.T)
    y_goal_tr = y_goal_clean + sig_g * rng.standard_normal((cfg.tnal1_n_goal_train, d_in))

    # Precompute true 8-step non-Abelian branch operators:
    # Branch 0: (A, B, A, B, A, B, A, B), Branch 1: (B, A, B, A, B, A, B, A)
    # Exact same multiset {4 A, 4 B} -> pure non-Abelian composition, ZERO Q^T Q self-inverse!
    w0_true = np.eye(d_in, dtype=np.float64)
    w1_true = np.eye(d_in, dtype=np.float64)
    for k in range(cfg.tnal1_k_free):
        w0_true = (t_a if (k % 2 == 0) else t_b) @ w0_true
        w1_true = (t_b if (k % 2 == 0) else t_a) @ w1_true

    sig_ctx = cfg.tnal1_ctx_obs_noise_norm / math.sqrt(float(d_out))
    sig_s0 = cfg.tnal1_s0_noise_norm / math.sqrt(float(d_in))
    episodes: list[dict[str, Any]] = []
    for ep_i in range(cfg.tnal1_n_episodes):
        c_raw = unit_vec(a_corr @ rng.standard_normal(d_out))
        x_outer_obs = unit_vec(c_raw + sig_ctx * rng.standard_normal(d_out))
        g_tgt = unit_vec(m_true @ c_raw)
        b_star = int(rng.integers(0, 2))
        deceptive = bool(rng.random() < cfg.tnal1_deceptive_prob)
        w_win, w_los = (w0_true, w1_true) if b_star == 0 else (w1_true, w0_true)
        t1_win, t1_los = (t_a, t_b) if b_star == 0 else (t_b, t_a)
        u_w8 = w_win.T @ g_tgt
        u_l8 = w_los.T @ g_tgt
        u_w1 = t1_win.T @ g_tgt
        u_l1 = t1_los.T @ g_tgt
        step1_term = (u_l1 - u_w1) if deceptive else (u_w1 - u_l1)
        s0_obs = unit_vec(1.0 * (u_w8 - u_l8) + 0.90 * step1_term + sig_s0 * rng.standard_normal(d_in))
        x0_64 = np.concatenate([x_outer_obs, s0_obs])
        episodes.append({
            "ep_id": ep_i,
            "x0_64": x0_64,
            "b_star": b_star,
            "deceptive": deceptive,
        })

    # Fit learned non-Abelian R_hat_A, R_hat_B once (shared across all learning arms)
    r_hat_a = learn_so_transition_ns(x_tr_a, y_tr_a, lam_ridge=0.0)
    r_hat_b = learn_so_transition_ns(x_tr_b, y_tr_b, lam_ridge=0.0)
    # Random untrained ops for RandomDrive_FreeRoll_Null
    rng_rand = _make_rng(seed, 1, 99)
    r_rand_a = make_so_d_givens_householder(d_in, rng_rand)
    r_rand_b = make_so_d_givens_householder(d_in, rng_rand)
    # Optimal commuting SO(48) wire diagnostic
    r_ab_a, r_ab_b, ab_stats = fit_optimal_commuting_so_pair(r_hat_a, r_hat_b, seed=seed)

    return {
        "comm_fro": float(comm_fro),
        "r_hat_a": r_hat_a,
        "r_hat_b": r_hat_b,
        "r_rand_a": r_rand_a,
        "r_rand_b": r_rand_b,
        "r_ab_a": r_ab_a,
        "r_ab_b": r_ab_b,
        "ab_stats": ab_stats,
        "x_goal_tr": x_goal_tr,
        "y_goal_tr": y_goal_tr,
        "episodes": episodes,
    }


def _eval_tnal1_arm(
    world: dict[str, Any],
    seed: int,
    cfg: D446Config,
    bcfg: S11BodyConfig,
    *,
    lam_goal: float,
    op_a: np.ndarray,
    op_b: np.ndarray,
    k_steps: int,
    wire_frozen: bool = False,
    ablate_ctx_midroll: bool = False,
    undriven_settle: bool = False,
    value_sign: float = 1.0,
    stream_tag: int = 1,
) -> dict[str, float]:
    """Uniform physical PacemakerCycle-gated counterfactual free-roll evaluator (ZERO arm-name branches!)."""
    m_hat = learn_ridge_operator_ns(world["x_goal_tr"], world["y_goal_tr"], lam=float(lam_goal), n_iter=bcfg.ns_isq_iters)
    pm = PacemakerOscillator(
        mu=bcfg.pacemaker_mu, g=bcfg.pacemaker_g, s=bcfg.pacemaker_s,
        omega=bcfg.pacemaker_omega, c=bcfg.pacemaker_c,
    )
    rng_w = _make_rng(seed, 1, 200 + int(stream_tag))
    rng_tie = _make_rng(seed, 1, 500 + int(stream_tag))
    wire = NonAbelianSO64Wire(bcfg.dim, bcfg.d_outer, rng_w, frozen=bool(wire_frozen))
    state = TwoRegisterThoughtState(bcfg.d_outer, bcfg.d_in)
    x_off = np.zeros(bcfg.dim, dtype=np.float64)
    dt_tick = pm.period / float(cfg.tnal1_k_free + 1)

    n_ok = 0
    n_dec_ok = 0
    n_dec_tot = 0
    max_outer_drift = 0.0
    max_inter_gate_open = 0
    wire_nonid_sum = 0.0
    n_wire_evals = 0

    for ep in world["episodes"]:
        pm.reset_onset()
        gate_t0 = pm.onset_gate()
        state.pacemaker_gated_commit(ep["x0_64"], gate_open=gate_t0)
        outer_snap = state.z_outer.copy()
        s0_saved = state.z_in.copy()

        branch_vals = [0.0, 0.0]
        for b_idx in (0, 1):
            state.restore_inner(s0_saved)
            if ablate_ctx_midroll:
                # Restore outer before running branch b so both branches experience exact mid-roll ablation at k=4
                state.z[: bcfg.d_outer] = outer_snap
            pm.reset_onset()
            wire.reset_identity()
            z_inner_undriven = s0_saved.copy()

            for step_k in range(1, int(k_steps) + 1):
                pm.rk4_step(dt_tick, n_substeps=6)
                gate_k = pm.onset_gate()
                if gate_k:
                    max_inter_gate_open += 1
                # External input strictly OFF (x_off == 0) AND pacemaker gate automatically closed
                state.pacemaker_gated_commit(x_off, gate_open=gate_k)
                if ablate_ctx_midroll and step_k == (cfg.tnal1_k_free // 2):
                    state.ablate_ctx()
                if undriven_settle:
                    z_inner_undriven = 0.85 * z_inner_undriven
                else:
                    use_a = ((step_k - 1) % 2 == 0) if b_idx == 0 else ((step_k - 1) % 2 == 1)
                    wire.step_operator(op_a if use_a else op_b)

            if undriven_settle:
                z_term_in = z_inner_undriven
                z_term_out = state.z_outer
            else:
                z_term = wire.transport(state.z)
                z_term_out = z_term[: bcfg.d_outer]
                z_term_in = z_term[bcfg.d_outer :]
                wire_nonid_sum += wire.nonidentity_fro()
                n_wire_evals += 1

            if not ablate_ctx_midroll:
                drift = vec_norm(z_term_out - outer_snap)
                if drift > max_outer_drift:
                    max_outer_drift = drift

            g_vec = m_hat @ z_term_out
            branch_vals[b_idx] = float(value_sign) * float(np.dot(z_term_in, g_vec))

        q0, q1 = lohe_2way_compete(
            branch_vals[0], branch_vals[1],
            tau=bcfg.lohe_tau_2way, n_steps=bcfg.lohe_steps_2way, gain=2.0,
        )
        chosen = readout_threshold_lit(np.array([q0 * q0, q1 * q1], dtype=np.float64), thresh=0.5)
        if chosen < 0:
            chosen = int(rng_tie.integers(0, 2))
        if chosen == ep["b_star"]:
            n_ok += 1
            if ep["deceptive"]:
                n_dec_ok += 1
        if ep["deceptive"]:
            n_dec_tot += 1

    n_ep = len(world["episodes"])
    return {
        "decision_acc": float(n_ok) / float(n_ep),
        "deceptive_acc": float(n_dec_ok) / float(max(n_dec_tot, 1)),
        "i_outer_max_drift": float(max_outer_drift),
        "inter_onset_gate_opens": float(max_inter_gate_open),
        "mean_wire_nonid_fro": float(wire_nonid_sum / max(n_wire_evals, 1)),
    }


def evaluate_tnal1_seed(seed: int, cfg: D446Config, bcfg: S11BodyConfig, hp1: dict[str, Any]) -> dict[str, Any]:
    world = _build_tnal1_world(seed, cfg)
    arms: dict[str, dict[str, float]] = {
        "Pacemaker_Counterfactual_FreeRoll": _eval_tnal1_arm(
            world, seed, cfg, bcfg,
            lam_goal=float(hp1["Pacemaker_Counterfactual_FreeRoll"]["lam_goal"]),
            op_a=world["r_hat_a"], op_b=world["r_hat_b"], k_steps=cfg.tnal1_k_free,
            wire_frozen=False, ablate_ctx_midroll=False, undriven_settle=False, stream_tag=1,
        ),
        "AblateCtx_MidRoll_Null": _eval_tnal1_arm(
            world, seed, cfg, bcfg,
            lam_goal=float(hp1["AblateCtx_MidRoll_Null"]["lam_goal"]),
            op_a=world["r_hat_a"], op_b=world["r_hat_b"], k_steps=cfg.tnal1_k_free,
            wire_frozen=False, ablate_ctx_midroll=True, undriven_settle=False, stream_tag=2,
        ),
        "SinglePath_Myopic_Null": _eval_tnal1_arm(
            world, seed, cfg, bcfg,
            lam_goal=float(hp1["SinglePath_Myopic_Null"]["lam_goal"]),
            op_a=world["r_hat_a"], op_b=world["r_hat_b"], k_steps=1,
            wire_frozen=False, ablate_ctx_midroll=False, undriven_settle=False,
            value_sign=float(hp1["SinglePath_Myopic_Null"]["value_sign"]), stream_tag=3,
        ),
        "UndrivenSettle_Null": _eval_tnal1_arm(
            world, seed, cfg, bcfg,
            lam_goal=float(hp1["UndrivenSettle_Null"]["lam_goal"]),
            op_a=world["r_hat_a"], op_b=world["r_hat_b"], k_steps=cfg.tnal1_k_free,
            wire_frozen=False, ablate_ctx_midroll=False, undriven_settle=True, stream_tag=4,
        ),
        "RandomDrive_FreeRoll_Null": _eval_tnal1_arm(
            world, seed, cfg, bcfg,
            lam_goal=float(hp1["RandomDrive_FreeRoll_Null"]["lam_goal"]),
            op_a=world["r_rand_a"], op_b=world["r_rand_b"], k_steps=cfg.tnal1_k_free,
            wire_frozen=False, ablate_ctx_midroll=False, undriven_settle=False, stream_tag=5,
        ),
        "WireFrozen_Identity_Ablation": _eval_tnal1_arm(
            world, seed, cfg, bcfg,
            lam_goal=float(hp1["WireFrozen_Identity_Ablation"]["lam_goal"]),
            op_a=world["r_hat_a"], op_b=world["r_hat_b"], k_steps=cfg.tnal1_k_free,
            wire_frozen=True, ablate_ctx_midroll=False, undriven_settle=False, stream_tag=6,
        ),
        "AbelianCommutingWire_Diag": _eval_tnal1_arm(
            world, seed, cfg, bcfg,
            lam_goal=float(hp1["Pacemaker_Counterfactual_FreeRoll"]["lam_goal"]),
            op_a=world["r_ab_a"], op_b=world["r_ab_b"], k_steps=cfg.tnal1_k_free,
            wire_frozen=False, ablate_ctx_midroll=False, undriven_settle=False, stream_tag=7,
        ),
    }

    main_acc = arms["Pacemaker_Counterfactual_FreeRoll"]["decision_acc"]
    comp_keys = (
        "AblateCtx_MidRoll_Null",
        "SinglePath_Myopic_Null",
        "UndrivenSettle_Null",
        "RandomDrive_FreeRoll_Null",
        "WireFrozen_Identity_Ablation",
    )
    best_comp = max(arms[k]["decision_acc"] for k in comp_keys)
    return {
        "arms": arms,
        "world_commutator_fro": float(world["comm_fro"]),
        "abelian_diag_comm_fro": float(world["ab_stats"]["commutator_fro"]),
        "primary_diff": float(main_acc - best_comp),
        "s1_ablate_ctx_drop": float(main_acc - arms["AblateCtx_MidRoll_Null"]["decision_acc"]),
        "wire_kill_drop": float(main_acc - arms["WireFrozen_Identity_Ablation"]["decision_acc"]),
    }


# =============================================================================
# RUNG TNAL-2: Analytically Grounded Strict-Minimum Multi-Hop Non-Abelian N2 Steering
# =============================================================================
def _build_tnal2_world(seed: int, cfg: D446Config, bcfg: S11BodyConfig) -> dict[str, Any]:
    rng = _make_rng(seed, 2, 10)
    pot = StrictMinPotentialS1x3(alpha_2=bcfg.n2_alpha_2, kappa_c=bcfg.n2_kappa_c)
    u_frame = build_householder_so_d(cfg.d_in, rng)
    r_r_true, r_f_true, e_basis = d4_regular_rep_48(u_frame)
    comm_fro = mat_frob_norm((r_r_true @ r_f_true) - (r_f_true @ r_r_true))

    # Realistic imbalanced correlated 1-step transition exploration (NEVER shown multi-hop paths!):
    # States 0..3 visited hi times, states 4..7 visited lo times + correlated sensor noise subspace
    u_noise = build_householder_so_d(cfg.d_in, rng)[:12]
    sig_tr = cfg.tnal2_trans_noise_norm / math.sqrt(float(cfg.d_in))
    x_tr: list[list[np.ndarray]] = [[], []]
    y_tr: list[list[np.ndarray]] = [[], []]
    for op_idx in (0, 1):
        for s in range(8):
            cnt = cfg.tnal2_n_trans_per_state_hi if (s < 4) else cfg.tnal2_n_trans_per_state_lo
            s_nxt = d4_group_apply(op_idx, s)
            for _ in range(cnt):
                c_n = (rng.standard_normal(12) * cfg.tnal2_corr_noise_scale) @ u_noise
                x_tr[op_idx].append(unit_vec(e_basis[s] + c_n + sig_tr * rng.standard_normal(cfg.d_in)))
                y_tr[op_idx].append(unit_vec(e_basis[s_nxt] + 0.5 * c_n + sig_tr * rng.standard_normal(cfg.d_in)))

    x_tr_arr = [np.asarray(x_tr[0], dtype=np.float64), np.asarray(x_tr[1], dtype=np.float64)]
    y_tr_arr = [np.asarray(y_tr[0], dtype=np.float64), np.asarray(y_tr[1], dtype=np.float64)]

    # Precompute reachable non-trivial targets for each (s0, L)
    reach_map: dict[tuple[int, int], list[int]] = {}
    for L in cfg.tnal2_horizons:
        for s0 in range(8):
            tgts: set[int] = set()
            for seq in itertools.product((0, 1), repeat=L):
                st = s0
                for a in seq:
                    st = d4_group_apply(a, st)
                tgts.add(st)
            if L == 2 and s0 in tgts:
                tgts.remove(s0)
            reach_map[(s0, L)] = sorted(tgts)

    episodes: list[dict[str, Any]] = []
    for L in cfg.tnal2_horizons:
        for ep_i in range(cfg.tnal2_episodes_per_horizon):
            s0 = int(rng.integers(0, 8))
            tgts = reach_map[(s0, L)]
            sg = int(tgts[int(rng.integers(0, len(tgts)))])
            slip_hop0 = bool(rng.random() < cfg.tnal2_p_slip_hop0)
            init_pert = rng.uniform(-cfg.tnal2_phase_pert_std, cfg.tnal2_phase_pert_std, size=3)
            hop_perts = rng.uniform(-cfg.tnal2_phase_pert_std, cfg.tnal2_phase_pert_std, size=(L, 3))
            episodes.append({
                "L": int(L),
                "ep_id": int(ep_i),
                "s0": s0,
                "sg": sg,
                "slip_hop0": slip_hop0,
                "init_pert": init_pert,
                "hop_perts": hop_perts,
            })

    rng_un = _make_rng(seed, 2, 99)
    r_un_r = make_so_d_givens_householder(cfg.d_in, rng_un)
    r_un_f = make_so_d_givens_householder(cfg.d_in, rng_un)

    return {
        "pot": pot,
        "e_basis": e_basis,
        "comm_fro": float(comm_fro),
        "x_tr": x_tr_arr,
        "y_tr": y_tr_arr,
        "r_un_r": r_un_r,
        "r_un_f": r_un_f,
        "episodes": episodes,
    }


def _eval_tnal2_arm(
    world: dict[str, Any],
    seed: int,
    cfg: D446Config,
    bcfg: S11BodyConfig,
    *,
    op_pair: tuple[np.ndarray, np.ndarray],
    planning_mode: str,  # "closed_loop", "open_loop", "one_step"
    wire_frozen: bool = False,
    stream_tag: int = 1,
) -> dict[str, float]:
    """Uniform physical strict-minimum multi-hop N2 steerer using live SO(64) wire + loheRHS."""
    pot: StrictMinPotentialS1x3 = world["pot"]
    e_basis: np.ndarray = world["e_basis"]
    rng_w = _make_rng(seed, 2, 200 + int(stream_tag))
    rng_tie = _make_rng(seed, 2, 500 + int(stream_tag))
    wire = NonAbelianSO64Wire(bcfg.dim, bcfg.d_outer, rng_w, frozen=bool(wire_frozen))

    # Precompute all candidate word sequences for horizon k in 1..4
    word_cache: dict[int, list[tuple[int, ...]]] = {
        k: list(itertools.product((0, 1), repeat=k)) for k in (1, 2, 3, 4)
    }

    def _plan_word(z_cur: np.ndarray, z_goal: np.ndarray, horizon: int) -> tuple[int, ...]:
        cands = word_cache[int(horizon)]
        scores = np.zeros(len(cands), dtype=np.float64)
        for idx, seq in enumerate(cands):
            wire.reset_identity()
            for a in seq:
                wire.step_operator(op_pair[a])
            z_pred = wire.transport_in(z_cur)
            scores[idx] = float(np.dot(z_pred, z_goal))
        energies = lohe_nway_compete(scores, tau=bcfg.lohe_tau_nway, n_steps=bcfg.lohe_steps_nway, gain=3.0)
        lit = readout_threshold_lit(energies, thresh=0.5)
        if lit < 0:
            lit = int(rng_tie.integers(0, len(cands)))
        return cands[lit]

    hits_by_L: dict[int, int] = {L: 0 for L in cfg.tnal2_horizons}
    tots_by_L: dict[int, int] = {L: 0 for L in cfg.tnal2_horizons}
    wire_nonid_sum = 0.0
    n_wire_steps = 0

    for ep in world["episodes"]:
        L = ep["L"]
        s_cur = ep["s0"]
        sg = ep["sg"]
        z_goal = e_basis[sg]
        theta_cur = pot.relax_rk4(pot.root_thetas[s_cur] + ep["init_pert"], dt=bcfg.n2_relax_dt, n_steps=bcfg.n2_relax_steps)

        open_plan: tuple[int, ...] | None = None
        if planning_mode == "open_loop":
            z_start = unit_vec(pot.basis_weights_phi(theta_cur) @ e_basis)
            open_plan = _plan_word(z_start, z_goal, L)

        for hop in range(L):
            if planning_mode == "open_loop":
                require(open_plan is not None, "Missing open-loop plan")
                a_cmd = int(open_plan[hop])
            elif planning_mode == "one_step":
                z_cur = unit_vec(pot.basis_weights_phi(theta_cur) @ e_basis)
                a_cmd = int(_plan_word(z_cur, z_goal, 1)[0])
            else:
                z_cur = unit_vec(pot.basis_weights_phi(theta_cur) @ e_basis)
                a_cmd = int(_plan_word(z_cur, z_goal, L - hop)[0])
            wire_nonid_sum += wire.nonidentity_fro()
            n_wire_steps += 1

            # Physical execution with actuator slip at hop 0 + continuous strict-minimum relaxation
            a_exec = (1 - a_cmd) if (hop == 0 and ep["slip_hop0"]) else a_cmd
            s_cur = d4_group_apply(a_exec, s_cur)
            theta_pert = pot.root_thetas[s_cur] + ep["hop_perts"][hop]
            theta_cur = pot.relax_rk4(theta_pert, dt=bcfg.n2_relax_dt, n_steps=bcfg.n2_relax_steps)

        arrived = bool(pot.basin_distance(theta_cur, sg) < 0.05)
        tots_by_L[L] += 1
        if arrived:
            hits_by_L[L] += 1

    acc_l2 = float(hits_by_L[2]) / float(tots_by_L[2])
    acc_l3 = float(hits_by_L[3]) / float(tots_by_L[3])
    acc_l4 = float(hits_by_L[4]) / float(tots_by_L[4])
    acc_all = float(sum(hits_by_L.values())) / float(sum(tots_by_L.values()))
    acc_l34 = float(hits_by_L[3] + hits_by_L[4]) / float(tots_by_L[3] + tots_by_L[4])
    return {
        "acc_all": acc_all,
        "acc_L2": acc_l2,
        "acc_L3": acc_l3,
        "acc_L4": acc_l4,
        "acc_L34": acc_l34,
        "mean_wire_nonid_fro": float(wire_nonid_sum / max(n_wire_steps, 1)),
    }


def _fit_tnal2_ops(world: dict[str, Any], lam_trans: float, bcfg: S11BodyConfig) -> tuple[np.ndarray, np.ndarray]:
    r_r = learn_so_transition_ns(world["x_tr"][0], world["y_tr"][0], lam_ridge=float(lam_trans), n_iter_isq=bcfg.ns_isq_iters, n_iter_polar=bcfg.ns_polar_iters)
    r_f = learn_so_transition_ns(world["x_tr"][1], world["y_tr"][1], lam_ridge=float(lam_trans), n_iter_isq=bcfg.ns_isq_iters, n_iter_polar=bcfg.ns_polar_iters)
    return r_r, r_f


def evaluate_tnal2_seed(seed: int, cfg: D446Config, bcfg: S11BodyConfig, hp2: dict[str, Any]) -> dict[str, Any]:
    world = _build_tnal2_world(seed, cfg, bcfg)
    ops_main = _fit_tnal2_ops(world, float(hp2["StrictMin_NonAbelian_N2_Steerer"]["lam_trans"]), bcfg)
    ops_1s = _fit_tnal2_ops(world, float(hp2["OneStepLookup_Null"]["lam_trans"]), bcfg)
    ops_ab_base = _fit_tnal2_ops(world, float(hp2["AbelianCommutingWire_Null"]["lam_trans"]), bcfg)
    r_ab_r, r_ab_f, ab_stats = fit_optimal_commuting_so_pair(ops_ab_base[0], ops_ab_base[1], seed=seed)
    ops_cc = _fit_tnal2_ops(world, float(hp2["CycleCut_MechanismAblation"]["lam_trans"]), bcfg)

    arms: dict[str, dict[str, float]] = {
        "StrictMin_NonAbelian_N2_Steerer": _eval_tnal2_arm(
            world, seed, cfg, bcfg, op_pair=ops_main, planning_mode="closed_loop", wire_frozen=False, stream_tag=1,
        ),
        "OneStepLookup_Null": _eval_tnal2_arm(
            world, seed, cfg, bcfg, op_pair=ops_1s, planning_mode="one_step", wire_frozen=False, stream_tag=2,
        ),
        "AbelianCommutingWire_Null": _eval_tnal2_arm(
            world, seed, cfg, bcfg, op_pair=(r_ab_r, r_ab_f), planning_mode="closed_loop", wire_frozen=False, stream_tag=3,
        ),
        "UntrainedWire_Null": _eval_tnal2_arm(
            world, seed, cfg, bcfg, op_pair=(world["r_un_r"], world["r_un_f"]), planning_mode="closed_loop", wire_frozen=False, stream_tag=4,
        ),
        "CycleCut_MechanismAblation": _eval_tnal2_arm(
            world, seed, cfg, bcfg, op_pair=ops_cc, planning_mode="open_loop", wire_frozen=False, stream_tag=5,
        ),
        "WireFrozen_Identity_Ablation": _eval_tnal2_arm(
            world, seed, cfg, bcfg, op_pair=ops_main, planning_mode="closed_loop", wire_frozen=True, stream_tag=6,
        ),
    }

    main_all = arms["StrictMin_NonAbelian_N2_Steerer"]["acc_all"]
    comp_keys = (
        "OneStepLookup_Null",
        "AbelianCommutingWire_Null",
        "UntrainedWire_Null",
        "CycleCut_MechanismAblation",
    )
    best_comp = max(arms[k]["acc_all"] for k in comp_keys)
    return {
        "arms": arms,
        "world_commutator_fro": float(world["comm_fro"]),
        "learned_commutator_fro": float(mat_frob_norm((ops_main[0] @ ops_main[1]) - (ops_main[1] @ ops_main[0]))),
        "abelian_commutator_fro": float(ab_stats["commutator_fro"]),
        "abelian_nonid_r_fro": float(ab_stats["nonid_a_fro"]),
        "abelian_nonid_f_fro": float(ab_stats["nonid_b_fro"]),
        "primary_diff": float(main_all - best_comp),
        "s2_deep_hop_nonabelian_diff": float(
            arms["StrictMin_NonAbelian_N2_Steerer"]["acc_L34"] - arms["AbelianCommutingWire_Null"]["acc_L34"]
        ),
        "wire_kill_drop": float(main_all - arms["WireFrozen_Identity_Ablation"]["acc_all"]),
    }


# =============================================================================
# RUNG TNAL-3: Honest No-Eviction Equal-Capacity M_total = 72 4-Day Sleep Consolidation
# =============================================================================
_TNAL3_DAY_WORDS: tuple[tuple[int, int], ...] = (
    (0, 1),  # Day 1: A B
    (1, 0),  # Day 2: B A  (order-swapped non-Abelian!)
    (0, 0),  # Day 3: A A
    (1, 1),  # Day 4: B B
)


def _compose_day_anchors_via_wire(
    wire: NonAbelianSO64Wire,
    op_pair: tuple[np.ndarray, np.ndarray],
    c0: np.ndarray,
) -> np.ndarray:
    """Compose 4 day-context anchors via forward live SO(64) wire words {AB, BA, AA, BB} (ZERO Q^T Q!)."""
    anchors = np.zeros((4, c0.size), dtype=np.float64)
    for d_idx, word in enumerate(_TNAL3_DAY_WORDS):
        wire.reset_identity()
        for op_i in word:
            wire.step_operator(op_pair[op_i])
        anchors[d_idx] = wire.transport_in(c0)
    return anchors


def _build_tnal3_world(seed: int, cfg: D446Config, bcfg: S11BodyConfig) -> dict[str, Any]:
    rng = _make_rng(seed, 3, 10)
    d_sem = cfg.d_in
    n_days = cfg.tnal3_n_days
    n_per = cfg.tnal3_concepts_per_day

    # 1. Forward non-Abelian day-sequence operators T_A, T_B in SO(48) (ZERO Q^T Q self-inverse!)
    t_a = make_so_d_givens_householder(d_sem, rng, angle_low=0.95, angle_high=2.45)
    t_b = make_so_d_givens_householder(d_sem, rng, angle_low=0.95, angle_high=2.45)
    c0 = unit_vec(rng.standard_normal(d_sem))
    c_world = np.zeros((n_days, d_sem), dtype=np.float64)
    for d_idx, (o1, o2) in enumerate(_TNAL3_DAY_WORDS):
        z = (t_a if o1 == 0 else t_b) @ c0
        z = (t_a if o2 == 0 else t_b) @ z
        c_world[d_idx] = unit_vec(z)

    # Learn R_hat_A, R_hat_B from noisy 1-step sensory transitions
    sig_w = cfg.tnal3_wire_noise_norm / math.sqrt(float(d_sem))
    xa = row_unit_normalize(rng.standard_normal((cfg.tnal3_n_wire_train, d_sem)))
    ya = row_unit_normalize((xa @ t_a.T) + sig_w * rng.standard_normal((cfg.tnal3_n_wire_train, d_sem)))
    xb = row_unit_normalize(rng.standard_normal((cfg.tnal3_n_wire_train, d_sem)))
    yb = row_unit_normalize((xb @ t_b.T) + sig_w * rng.standard_normal((cfg.tnal3_n_wire_train, d_sem)))
    r_hat_a = learn_so_transition_ns(xa, ya, lam_ridge=0.0, n_iter_polar=bcfg.ns_polar_iters)
    r_hat_b = learn_so_transition_ns(xb, yb, lam_ridge=0.0, n_iter_polar=bcfg.ns_polar_iters)
    r_ab_a, r_ab_b, ab_stats = fit_optimal_commuting_so_pair(r_hat_a, r_hat_b, seed=seed)

    # 2. 72 realistic overlapping concepts in R^48 (72 > 48!) with global + hierarchical sub-topic hub overlap
    u_glob_frame = build_householder_so_d(d_sem, rng)
    u_glob = u_glob_frame[0]
    u_topics = u_glob_frame[1:4]
    mus = np.zeros((n_days, n_per, d_sem), dtype=np.float64)
    sub_hubs_all = np.zeros((n_days, 3, d_sem), dtype=np.float64)
    for d in range(n_days):
        u_d = build_householder_so_d(d_sem, rng)
        sub_hubs = row_unit_normalize(0.65 * u_topics + 0.76 * u_d[:3])
        sub_hubs_all[d] = sub_hubs
        spec = u_d[3 : 3 + n_per]
        for i in range(n_per):
            sub_idx = i % 3
            if i % 6 == 0:
                w_g, w_sub, w_sp = 0.50, 0.82, 0.28
            elif i % 6 in (1, 2):
                w_g, w_sub, w_sp = 0.45, 0.74, 0.49
            else:
                w_g, w_sub, w_sp = 0.38, 0.54, 0.75
            mus[d, i] = unit_vec(w_g * u_glob + w_sub * sub_hubs[sub_idx] + w_sp * spec[i])

    # 3. K = 6 noisy exposures per concept (all unit-normalized!)
    sig_iso_e = cfg.tnal3_exp_iso_noise_norm / math.sqrt(float(d_sem))
    sig_day_e = cfg.tnal3_day_exp_noise_norm / math.sqrt(float(d_sem))
    k_mean = np.zeros((n_days, n_per, d_sem), dtype=np.float64)
    k_last = np.zeros((n_days, n_per, d_sem), dtype=np.float64)
    c_mean = np.zeros((n_days, n_per, d_sem), dtype=np.float64)
    c_last = np.zeros((n_days, n_per, d_sem), dtype=np.float64)
    for d in range(n_days):
        for i in range(n_per):
            sub_idx = i % 3
            exps = np.zeros((cfg.tnal3_k_exposures, d_sem), dtype=np.float64)
            c_exps = np.zeros((cfg.tnal3_k_exposures, d_sem), dtype=np.float64)
            for k in range(cfg.tnal3_k_exposures):
                noise = (
                    sig_iso_e * rng.standard_normal(d_sem)
                    + cfg.tnal3_exp_topic_noise * float(rng.standard_normal()) * sub_hubs_all[d, sub_idx]
                    + cfg.tnal3_exp_glob_noise * float(rng.standard_normal()) * u_glob
                )
                exps[k] = unit_vec(mus[d, i] + noise)
                c_exps[k] = unit_vec(c_world[d] + sig_day_e * rng.standard_normal(d_sem))
            k_mean[d, i] = unit_vec(np.mean(exps, axis=0))
            k_last[d, i] = exps[-1]
            c_mean[d, i] = unit_vec(np.mean(c_exps, axis=0))
            c_last[d, i] = c_exps[-1]

    # 4. Symmetric 4-day evaluation queries (18 concepts/day x 5 queries = 90/day = 360 total, ALL unit-norm!)
    sig_iso_q = cfg.tnal3_q_iso_noise_norm / math.sqrt(float(d_sem))
    sig_day_q = cfg.tnal3_day_q_noise_norm / math.sqrt(float(d_sem))
    queries: list[dict[str, Any]] = []
    for d in range(n_days):
        for i in range(n_per):
            sub_idx = i % 3
            for r in range(cfg.tnal3_queries_per_concept):
                q_noise = (
                    sig_iso_q * rng.standard_normal(d_sem)
                    + cfg.tnal3_q_topic_noise * float(rng.standard_normal()) * sub_hubs_all[d, sub_idx]
                    + cfg.tnal3_q_glob_noise * float(rng.standard_normal()) * u_glob
                )
                q_sem = unit_vec(mus[d, i] + q_noise)
                q_day = unit_vec(c_world[d] + sig_day_q * rng.standard_normal(d_sem))
                queries.append({"day": d, "concept": i, "global_id": d * n_per + i, "q_sem": q_sem, "q_day": q_day})

    g0 = mus[0] @ mus[0].T
    mean_within_cos = float(np.mean(g0[~np.eye(n_per, dtype=bool)]))
    return {
        "c0": c0,
        "c_world": c_world,
        "r_hat_a": r_hat_a,
        "r_hat_b": r_hat_b,
        "r_ab_a": r_ab_a,
        "r_ab_b": r_ab_b,
        "ab_stats": ab_stats,
        "k_mean": k_mean,
        "k_last": k_last,
        "c_mean": c_mean,
        "c_last": c_last,
        "queries": queries,
        "mean_within_day_cos": mean_within_cos,
    }


def _eval_tnal3_sleep_arm(
    world: dict[str, Any],
    seed: int,
    cfg: D446Config,
    bcfg: S11BodyConfig,
    *,
    op_pair: tuple[np.ndarray, np.ndarray],
    apply_orth: bool,
    lam_orth: float,
    wire_frozen: bool,
    use_real_vault: bool = True,
    stream_tag: int = 1,
) -> dict[str, Any]:
    """
    Equal-capacity `M_total = 72` (`18` hot Day-4 + `54` cold `ProductBundleFoldCoreArchive` Days 1..3,
    ZERO eviction, exact `36,864` key bytes = `72 * 64 * 8` B!) sleep consolidation arm.
    """
    n_days = cfg.tnal3_n_days
    n_per = cfg.tnal3_concepts_per_day
    rng_w = _make_rng(seed, 3, 200 + int(stream_tag))
    rng_tie = _make_rng(seed, 3, 500 + int(stream_tag))
    wire = NonAbelianSO64Wire(bcfg.dim, bcfg.d_outer, rng_w, frozen=bool(wire_frozen))
    c_hat = _compose_day_anchors_via_wire(wire, op_pair, world["c0"])

    # Consolidate each day's 18-slot page (with or without pure-physics Newton-Schulz orthogonalization)
    pages_sem = np.zeros((n_days, n_per, cfg.d_in), dtype=np.float64)
    for d in range(n_days):
        if apply_orth:
            pages_sem[d] = offline_sleep_orth_page_ns(world["k_mean"][d], lam_orth=float(lam_orth), n_iter=bcfg.ns_isq_iters)
        else:
            pages_sem[d] = world["k_mean"][d].copy()

    # Actually fold Days 0, 1, 2 (54 slots) into real ProductBundleFoldCoreArchive (keep Day 3 = 18 hot slots)
    hot_day3_keys = pages_sem[3].copy()
    hot_slots = int(hot_day3_keys.shape[0])
    cold_slots = 0
    pbv: ProductBundleFoldCoreArchive | None = None
    if use_real_vault:
        pbv = ProductBundleFoldCoreArchive(FoldCoreArchive(FoldCoreArchiveConfig(dim=cfg.dim, radar_mode="coherence_capital")))
        for d in range(3):
            # Embed 48-D semantic key + 16-D day tag summary into 64-D geometric fiber (exact 64 float64/slot)
            day_tag16 = np.tile(c_hat[d][:16], (n_per, 1))
            keys64 = np.ascontiguousarray(np.concatenate([day_tag16, pages_sem[d]], axis=1), dtype=np.float64)
            pbv.fold_product_page(
                keys64, keys64,
                symbolic_fiber={"day": d, "concept_ids": list(range(d * n_per, (d + 1) * n_per))},
            )
            cold_slots += n_per
    else:
        cold_slots = 3 * n_per

    # Pre-unfold cache from real vault so we verify exact vault round-trip without redundant disk/copy work
    unfolded_pages: dict[int, np.ndarray] = {3: hot_day3_keys}
    if pbv is not None:
        for d in range(3):
            unfolded = pbv.unfold_product_pages([d])[0]
            unfolded_pages[d] = unfolded["keys_geom"][:, cfg.d_outer :]
    else:
        for d in range(3):
            unfolded_pages[d] = pages_sem[d]

    g_pos_by_day: dict[int, np.ndarray] = {
        d: precompute_c0_positive_gram(unfolded_pages[d]) for d in range(n_days)
    }

    hits_day = [0, 0, 0, 0]
    tots_day = [0, 0, 0, 0]
    page_route_ok = 0
    for q in world["queries"]:
        d_true = q["day"]
        i_true = q["concept"]
        tots_day[d_true] += 1
        # Zero-ranking page resonance via lohe_nway_compete on wire-composed day anchors
        p_page = lohe_nway_compete(c_hat @ q["q_day"], tau=bcfg.lohe_tau_nway, n_steps=bcfg.lohe_steps_nway, gain=3.0)
        d_hat = readout_threshold_lit(p_page, thresh=0.5)
        if d_hat < 0:
            d_hat = int(rng_tie.integers(0, n_days))
        if d_hat == d_true:
            page_route_ok += 1
        # Unfold ONLY matching 18-slot page into active C0 bank and run uniform C0 associative settle
        lit_i, _ = c0_associative_recall_lohe(
            unfolded_pages[d_hat], q["q_sem"],
            gamma_lat=cfg.tnal3_c0_gamma_lat,
            lohe_tau=bcfg.lohe_tau_nway, lohe_steps=bcfg.lohe_steps_nway,
            precomputed_g_pos=g_pos_by_day[d_hat],
        )
        if lit_i < 0:
            lit_i = int(rng_tie.integers(0, n_per))
        if d_hat == d_true and lit_i == i_true:
            hits_day[d_true] += 1

    day_accs = [float(hits_day[d]) / float(tots_day[d]) for d in range(n_days)]
    total_slots = hot_slots + cold_slots
    return {
        "acc_4day": float(sum(hits_day)) / float(sum(tots_day)),
        "day1_acc": day_accs[0],
        "day2_acc": day_accs[1],
        "day3_acc": day_accs[2],
        "day4_acc": day_accs[3],
        "min_day_acc": float(min(day_accs)),
        "page_route_acc": float(page_route_ok) / float(len(world["queries"])),
        "n_hot_slots": float(hot_slots),
        "n_cold_slots": float(cold_slots),
        "n_total_slots": float(total_slots),
        "n_evictions": 0.0,
        "key_bytes": float(total_slots * cfg.dim * 8),
        "eval_counts_equal": 1.0 if all(t == tots_day[0] for t in tots_day) else 0.0,
    }


def _eval_tnal3_flat_arm(
    world: dict[str, Any],
    seed: int,
    cfg: D446Config,
    bcfg: S11BodyConfig,
    *,
    keys_4x18: np.ndarray,
    ctx_4x18: np.ndarray,
    w_ctx: float,
    recent_only_day4: bool = False,
    stream_tag: int = 10,
) -> dict[str, Any]:
    """Equal-capacity `M_total = 72` flat `C0` arm (ZERO eviction!) or `RecentOnly` Day-4 null."""
    n_days = cfg.tnal3_n_days
    n_per = cfg.tnal3_concepts_per_day
    rng_tie = _make_rng(seed, 3, 500 + int(stream_tag))

    if recent_only_day4:
        k_act = keys_4x18[3]
        c_act = ctx_4x18[3]
        id_offset = 3 * n_per
        n_hot = n_per
    else:
        k_act = keys_4x18.reshape(n_days * n_per, cfg.d_in)
        c_act = ctx_4x18.reshape(n_days * n_per, cfg.d_in)
        id_offset = 0
        n_hot = n_days * n_per

    g_pos_flat = precompute_c0_positive_gram(k_act)
    hits_day = [0, 0, 0, 0]
    tots_day = [0, 0, 0, 0]
    for q in world["queries"]:
        d_true = q["day"]
        g_true = q["global_id"]
        tots_day[d_true] += 1
        lit_idx, _ = c0_associative_recall_lohe(
            k_act, q["q_sem"],
            ctx_keys=c_act, query_ctx=q["q_day"], w_ctx=float(w_ctx),
            gamma_lat=cfg.tnal3_c0_gamma_lat,
            lohe_tau=bcfg.lohe_tau_nway, lohe_steps=bcfg.lohe_steps_nway,
            precomputed_g_pos=g_pos_flat,
        )
        if lit_idx < 0:
            lit_idx = int(rng_tie.integers(0, k_act.shape[0]))
        if (lit_idx + id_offset) == g_true:
            hits_day[d_true] += 1

    day_accs = [float(hits_day[d]) / float(tots_day[d]) for d in range(n_days)]
    return {
        "acc_4day": float(sum(hits_day)) / float(sum(tots_day)),
        "day1_acc": day_accs[0],
        "day2_acc": day_accs[1],
        "day3_acc": day_accs[2],
        "day4_acc": day_accs[3],
        "min_day_acc": float(min(day_accs)),
        "n_hot_slots": float(n_hot),
        "n_cold_slots": 0.0,
        "n_total_slots": float(n_hot),
        "n_evictions": float(54.0 if recent_only_day4 else 0.0),
        "key_bytes": float(n_hot * cfg.dim * 8),
        "eval_counts_equal": 1.0 if all(t == tots_day[0] for t in tots_day) else 0.0,
    }


def evaluate_tnal3_seed(seed: int, cfg: D446Config, bcfg: S11BodyConfig, hp3: dict[str, Any]) -> dict[str, Any]:
    world = _build_tnal3_world(seed, cfg, bcfg)
    lam_orth = float(hp3["Sleep_OrthDenoise_Archive"]["lam_orth"])
    w_ctx_merge = float(hp3["AwakeOnlineMerge_EqualCap72"]["w_ctx"])
    w_ctx_stay = float(hp3["StayAwake_EqualCap72_NoEvict"]["w_ctx"])

    # Note: AwakeOnlineMerge and StayAwake ALSO get live wire-aligned day context mixed with per-concept
    # noisy day observations (exact same active SO(64) wire information, zero handicap!).
    rng_wa = _make_rng(seed, 3, 211)
    wire_a = NonAbelianSO64Wire(bcfg.dim, bcfg.d_outer, rng_wa, frozen=False)
    c_hat_wire = _compose_day_anchors_via_wire(wire_a, (world["r_hat_a"], world["r_hat_b"]), world["c0"])
    c_merge_ctx = row_unit_normalize(0.5 * world["c_mean"] + 0.5 * c_hat_wire[:, None, :])
    c_stay_ctx = row_unit_normalize(0.5 * world["c_last"] + 0.5 * c_hat_wire[:, None, :])

    arms: dict[str, dict[str, Any]] = {
        "Sleep_OrthDenoise_Archive": _eval_tnal3_sleep_arm(
            world, seed, cfg, bcfg, op_pair=(world["r_hat_a"], world["r_hat_b"]),
            apply_orth=True, lam_orth=lam_orth, wire_frozen=False, use_real_vault=True, stream_tag=1,
        ),
        "AwakeOnlineMerge_EqualCap72": _eval_tnal3_flat_arm(
            world, seed, cfg, bcfg, keys_4x18=world["k_mean"], ctx_4x18=c_merge_ctx,
            w_ctx=w_ctx_merge, recent_only_day4=False, stream_tag=2,
        ),
        "StayAwake_EqualCap72_NoEvict": _eval_tnal3_flat_arm(
            world, seed, cfg, bcfg, keys_4x18=world["k_last"], ctx_4x18=c_stay_ctx,
            w_ctx=w_ctx_stay, recent_only_day4=False, stream_tag=3,
        ),
        "Sleep_NoOrth_Ablation": _eval_tnal3_sleep_arm(
            world, seed, cfg, bcfg, op_pair=(world["r_hat_a"], world["r_hat_b"]),
            apply_orth=False, lam_orth=lam_orth, wire_frozen=False, use_real_vault=True, stream_tag=4,
        ),
        "Sleep_WireFrozen_Ablation": _eval_tnal3_sleep_arm(
            world, seed, cfg, bcfg, op_pair=(world["r_hat_a"], world["r_hat_b"]),
            apply_orth=True, lam_orth=lam_orth, wire_frozen=True, use_real_vault=True, stream_tag=5,
        ),
        "RecentOnly_NoArchive_Null": _eval_tnal3_flat_arm(
            world, seed, cfg, bcfg, keys_4x18=world["k_mean"], ctx_4x18=c_merge_ctx,
            w_ctx=0.0, recent_only_day4=True, stream_tag=6,
        ),
        "Sleep_AbelianWire_Diag": _eval_tnal3_sleep_arm(
            world, seed, cfg, bcfg, op_pair=(world["r_ab_a"], world["r_ab_b"]),
            apply_orth=True, lam_orth=lam_orth, wire_frozen=False, use_real_vault=False, stream_tag=7,
        ),
    }

    main_acc = arms["Sleep_OrthDenoise_Archive"]["acc_4day"]
    comp_keys = (
        "AwakeOnlineMerge_EqualCap72",
        "StayAwake_EqualCap72_NoEvict",
        "Sleep_NoOrth_Ablation",
        "Sleep_WireFrozen_Ablation",
        "RecentOnly_NoArchive_Null",
    )
    best_comp = max(arms[k]["acc_4day"] for k in comp_keys)
    equal_cap_arms = (
        "Sleep_OrthDenoise_Archive",
        "AwakeOnlineMerge_EqualCap72",
        "StayAwake_EqualCap72_NoEvict",
        "Sleep_NoOrth_Ablation",
        "Sleep_WireFrozen_Ablation",
    )
    cap_ok = bool(
        all(
            int(arms[k]["n_total_slots"]) == cfg.tnal3_m_total
            and int(arms[k]["key_bytes"]) == cfg.tnal3_m_total * cfg.dim * 8
            and arms[k]["n_evictions"] == 0.0
            and arms[k]["eval_counts_equal"] == 1.0
            for k in equal_cap_arms
        )
    )
    return {
        "arms": arms,
        "mean_within_day_cos": float(world["mean_within_day_cos"]),
        "equal_cap_m72_verified": cap_ok,
        "primary_diff": float(main_acc - best_comp),
        "s3_pure_orth_gain": float(main_acc - arms["Sleep_NoOrth_Ablation"]["acc_4day"]),
        "s4_wire_causality_drop": float(main_acc - arms["Sleep_WireFrozen_Ablation"]["acc_4day"]),
        "abelian_wire_drop": float(main_acc - arms["Sleep_AbelianWire_Diag"]["acc_4day"]),
    }


# =============================================================================
# RUNG TNAL-4: Grounded Language (4A: SPD Polysemy, 4B: PoE + Z_2, 4C: 4-Phase Clause)
# =============================================================================
# Clean English factual + interrogative vocabulary (48 tokens, disjoint categories)
_LANG_VOCAB: tuple[str, ...] = (
    # 0..7: Function / Glue (Func = True)
    "the", "is", "was", "not", "in", "by", "of", "?",
    # 8..11: Wh-words (Func = True, cat = wh)
    "what", "where", "who", "which",
    # 12..15: Auxiliaries (Func = True, cat = aux)
    "did", "does", "was_aux", "has",
    # 16..23: Subject / Person Entities (Ent, cat = subj)
    "curie", "einstein", "newton", "darwin", "noether", "kepler", "faraday", "gauss",
    # 24..31: Main Verbs (Func = True, cat = mainVerb)
    "discover", "formulate", "publish", "isolate", "prove", "derive", "invent", "observe",
    # 32..39: Grounded Object / Concept Entities (Ent, cat = obj)
    "radium", "relativity", "optics", "evolution", "symmetry", "orbits", "induction", "primes",
    # 40..47: High-IDF Spurious Trap Entities / Dates (Ent, cat = obj; ungrounded distractors!)
    "1947", "1999", "pluto", "london", "krypton", "ether", "phlogiston", "atlantis",
)
_TOK_TO_ID: dict[str, int] = {tok: idx for idx, tok in enumerate(_LANG_VOCAB)}
_FUNC_MASK_ARR: np.ndarray = np.array(
    [1.0 if (i < 16 or (24 <= i < 32)) else 0.0 for i in range(len(_LANG_VOCAB))],
    dtype=np.float64,
)
_TOK_CATS: tuple[str, ...] = tuple(
    "wh" if 8 <= i < 12
    else "aux" if 12 <= i < 16
    else "subj" if 16 <= i < 24
    else "mainVerb" if 24 <= i < 32
    else "obj" if 32 <= i < 48
    else "other"
    for i in range(len(_LANG_VOCAB))
)
_FACT_DB: tuple[tuple[str, str, str, str], ...] = (
    ("curie", "discover", "radium", "what"),
    ("einstein", "formulate", "relativity", "what"),
    ("newton", "publish", "optics", "what"),
    ("darwin", "publish", "evolution", "what"),
    ("noether", "prove", "symmetry", "what"),
    ("kepler", "derive", "orbits", "what"),
    ("faraday", "invent", "induction", "what"),
    ("gauss", "prove", "primes", "what"),
)
_TRAP_ENTITIES: tuple[str, ...] = ("1947", "1999", "pluto", "london", "krypton", "ether", "phlogiston", "atlantis")

# Independent regex syntactic auditor over token categories (Wave 22 Theorem 1(c) exact regular language!)
_INTERROG_CAT_REGEX = re.compile(r"^wh aux subj mainVerb(?: (?:obj|other))*$")


def audit_interrogative_syntax_regex(tok_ids: Sequence[int]) -> bool:
    """Independent regex check verifying exact Wave 22 `Wh -> Aux -> Subj -> MainVerb -> [Obj|Other]*`."""
    cats = [_TOK_CATS[int(tid)] for tid in tok_ids]
    return bool(_INTERROG_CAT_REGEX.match(" ".join(cats)))


def _build_tnal4_world(seed: int, cfg: D446Config) -> dict[str, Any]:
    rng = _make_rng(seed, 4, 10)
    # --- 4A: Anisotropic 2-Sense Polysemy (unit-normalized queries!) ---
    d_p = cfg.tnal4_poly_dim
    n_nuis = cfg.tnal4_poly_nuis_dims
    n_disc = d_p - n_nuis
    scales = np.array([cfg.tnal4_poly_nuis_std] * n_nuis + [cfg.tnal4_poly_disc_std] * n_disc, dtype=np.float64)
    poly_words: list[dict[str, Any]] = []
    for w_i in range(cfg.tnal4_poly_n_words):
        u_w = build_householder_so_d(d_p, rng)
        d_dir = unit_vec(rng.standard_normal(n_disc))
        mu0_loc = np.zeros(d_p, dtype=np.float64)
        mu1_loc = np.zeros(d_p, dtype=np.float64)
        mu0_loc[n_nuis:] = +cfg.tnal4_poly_sep * d_dir
        mu1_loc[n_nuis:] = -cfg.tnal4_poly_sep * d_dir
        mu0 = u_w @ mu0_loc
        mu1 = u_w @ mu1_loc

        def _samp(mu: np.ndarray, n: int) -> np.ndarray:
            z = rng.standard_normal((n, d_p)) * scales[None, :]
            return mu[None, :] + (z @ u_w.T)

        x0_tr = _samp(mu0, cfg.tnal4_poly_n_train_per_sense)
        x1_tr = _samp(mu1, cfg.tnal4_poly_n_train_per_sense)
        # Strictly unit-normalize ALL test queries (`||q|| = 1.0`, Anti-Trap #3!)
        x0_te = row_unit_normalize(_samp(mu0, cfg.tnal4_poly_n_test_per_sense))
        x1_te = row_unit_normalize(_samp(mu1, cfg.tnal4_poly_n_test_per_sense))
        poly_words.append({"x0_tr": x0_tr, "x1_tr": x1_tr, "x0_te": x0_te, "x1_te": x1_te})

    # --- 4B: Prefix-Conditioned Factual Generation (PoE) + Z_2 Antipodal Polarity ---
    # Fact embeddings in R^16 for noisy memory retrieval (so even Full arm is genuinely empirical!)
    fact_embs = build_householder_so_d(16, rng)[: len(_FACT_DB)]
    poe_queries: list[dict[str, Any]] = []
    for q_i in range(cfg.tnal4_n_poe_queries):
        f_idx = int(q_i % len(_FACT_DB))
        subj_tok, verb_tok, obj_tok, _wh = _FACT_DB[f_idx]
        # Noisy semantic cue to retrieve active grounded fact from memory
        q_cue = unit_vec(fact_embs[f_idx] + (cfg.tnal4_poe_cue_noise / math.sqrt(16.0)) * rng.standard_normal(16))
        # High-IDF ungrounded trap preference weight (genuine prefix-conditioned LM prior!)
        trap_tok = _TRAP_ENTITIES[int(rng.integers(0, len(_TRAP_ENTITIES)))]
        trap_strength = float(rng.uniform(0.50, 0.72))  # fluent spurious trap competes strongly at slot 3!
        poe_queries.append({
            "f_idx": f_idx,
            "subj_id": _TOK_TO_ID[subj_tok],
            "verb_id": _TOK_TO_ID[verb_tok],
            "obj_id": _TOK_TO_ID[obj_tok],
            "trap_id": _TOK_TO_ID[trap_tok],
            "trap_strength": trap_strength,
            "q_cue": q_cue,
        })

    z2_queries: list[dict[str, Any]] = []
    for q_i in range(cfg.tnal4_n_z2_queries):
        f_idx = int(q_i % len(_FACT_DB))
        z_base = unit_vec(rng.standard_normal(4))
        pol_stored = bool(rng.integers(0, 2) == 1)
        same_pol = bool(q_i % 2 == 0)  # Exact 50/50 balanced entailment vs contradiction
        pol_query = pol_stored if same_pol else (not pol_stored)
        z_stored = pol_quat(z_base, pol_stored)
        z_query = unit_vec(pol_quat(z_base, pol_query) + cfg.tnal4_z2_quat_noise * rng.standard_normal(4))
        # Entity-relation bag-of-words overlap (with realistic small noise on non-matching pairs)
        er_overlap = float(rng.uniform(0.75, 0.98))
        z2_queries.append({
            "f_idx": f_idx,
            "same_pol": same_pol,
            "z_stored": z_stored,
            "z_query": z_query,
            "er_overlap": er_overlap,
        })

    # --- 4C: Prefix-Conditioned 4-Phase Interrogative Queries (ZERO canned fallback!) ---
    interrog_queries: list[dict[str, Any]] = []
    for q_i in range(cfg.tnal4_n_interrog_queries):
        f_idx = int(q_i % len(_FACT_DB))
        subj_tok, verb_tok, _obj_tok, wh_tok = _FACT_DB[f_idx]
        q_cue = unit_vec(fact_embs[f_idx] + (cfg.tnal4_interrog_cue_noise / math.sqrt(16.0)) * rng.standard_normal(16))
        # Realistic mixed-corpus omission bias: varying omission strength across queries so a
        # phase-blind static aux/verb bias can rescue moderate queries but hijacks wh/subj slots if over-boosted!
        if rng.random() < 0.75:
            drop_aux_bias = float(rng.uniform(0.45, 0.72))
            drop_verb_bias = float(rng.uniform(0.45, 0.72))
        else:
            drop_aux_bias = float(rng.uniform(0.18, 0.34))
            drop_verb_bias = float(rng.uniform(0.18, 0.34))
        interrog_queries.append({
            "f_idx": f_idx,
            "wh_id": _TOK_TO_ID[wh_tok],
            "subj_id": _TOK_TO_ID[subj_tok],
            "verb_id": _TOK_TO_ID[verb_tok],
            "q_cue": q_cue,
            "drop_aux_bias": drop_aux_bias,
            "drop_verb_bias": drop_verb_bias,
        })

    return {
        "poly_words": poly_words,
        "fact_embs": fact_embs,
        "poe_queries": poe_queries,
        "z2_queries": z2_queries,
        "interrog_queries": interrog_queries,
    }


def _eval_tnal4a_polysemy(
    world: dict[str, Any],
    bcfg: S11BodyConfig,
    *,
    use_spd: bool,
    lam_spd: float,
    euc_shrink: float = 0.0,
) -> dict[str, Any]:
    n_ok = 0
    n_tot = 0
    sample_m_spd: np.ndarray | None = None
    for w_item in world["poly_words"]:
        if use_spd:
            w_mat, m0, m1 = fit_spd_whitener_ns(w_item["x0_tr"], w_item["x1_tr"], lam_spd=float(lam_spd), n_iter=bcfg.ns_isq_iters)
            if sample_m_spd is None:
                sample_m_spd = w_mat.T @ w_mat
        else:
            d = w_item["x0_tr"].shape[1]
            w_mat = np.eye(d, dtype=np.float64)
            m0_raw = np.mean(w_item["x0_tr"], axis=0)
            m1_raw = np.mean(w_item["x1_tr"], axis=0)
            grand = 0.5 * (m0_raw + m1_raw)
            m0 = (1.0 - float(euc_shrink)) * m0_raw + float(euc_shrink) * grand
            m1 = (1.0 - float(euc_shrink)) * m1_raw + float(euc_shrink) * grand

        for lbl, x_te in ((0, w_item["x0_te"]), (1, w_item["x1_te"])):
            for q_u in x_te:
                pred, _ = spd_lohe_polysemy_decide(
                    q_u, m0, m1, w_mat,
                    tau=bcfg.lohe_tau_2way, n_steps=bcfg.lohe_steps_2way,
                )
                if pred == lbl:
                    n_ok += 1
                n_tot += 1
    return {"acc": float(n_ok) / float(n_tot), "sample_m_spd": sample_m_spd}


def _prefix_factual_next_token_probs(
    prefix: list[int],
    subj_id: int,
    verb_id: int,
    obj_id: int,
    trap_id: int,
    trap_strength: float,
) -> np.ndarray:
    """Genuine prefix-conditioned autoregressive transition kernel `P(w_t | w_<t)` over 48-token vocab."""
    v = len(_LANG_VOCAB)
    p = np.full(v, 1e-4, dtype=np.float64)
    step = len(prefix)
    if step == 0:
        p[subj_id] += 0.85
        p[_TOK_TO_ID["the"]] += 0.08
    elif step == 1:
        # Prefix-dependent: if prefix[0] was "the", emit subject; else emit auxiliary "was"/"did"
        if prefix[0] == _TOK_TO_ID["the"]:
            p[subj_id] += 0.85
        else:
            p[_TOK_TO_ID["did"]] += 0.82
            p[_TOK_TO_ID["was"]] += 0.12
    elif step == 2:
        # After auxiliary, emit main verb
        if prefix[-1] in (_TOK_TO_ID["did"], _TOK_TO_ID["was"]):
            p[verb_id] += 0.86
        else:
            p[_TOK_TO_ID["did"]] += 0.80
    elif step == 3:
        # Critical grounded object slot: base LM puts strong fluent prior mass on ungrounded trap entity!
        if prefix[-1] == verb_id:
            p[trap_id] += float(trap_strength)
            p[obj_id] += max(1.0 - float(trap_strength) - 0.06, 0.12)
            p[_TOK_TO_ID["the"]] += 0.04
        else:
            p[verb_id] += 0.80
    else:
        # Closing glue / terminal punctuation
        p[_TOK_TO_ID["in"]] += 0.15 if step == 4 else 0.02
        p[_TOK_TO_ID["?"]] += 0.02
        p[_TOK_TO_ID["the"]] += 0.78 if step == 4 else 0.90
    return p / float(np.sum(p))


def _sample_temp_token(probs: np.ndarray, temp: float, rng: np.random.Generator) -> int:
    log_p = np.log(np.maximum(probs, 1e-15)) / max(float(temp), 1e-3)
    log_p = log_p - float(np.max(log_p))
    ex = np.exp(log_p)
    p_t = ex / float(np.sum(ex))
    u = float(rng.random())
    cdf = np.cumsum(p_t)
    for k in range(p_t.size):
        if u <= float(cdf[k]):
            return int(k)
    return int(p_t.size - 1)


def _eval_tnal4b_poe_and_z2(
    world: dict[str, Any],
    seed: int,
    cfg: D446Config,
    bcfg: S11BodyConfig,
    *,
    use_per_token_poe: bool,
    use_z2_polarity: bool,
    sg_temp: float = 0.60,
    sg_theta: float = 0.88,
    er_thresh: float = 0.60,
    stream_tag: int = 1,
) -> dict[str, float]:
    rng = _make_rng(seed, 4, 300 + int(stream_tag))
    fact_embs = world["fact_embs"]
    v_size = len(_LANG_VOCAB)

    # Part 1: Factual Generation Grounding (Per-Token PoE vs Multi-Sample SentenceThresholdGate)
    poe_ok = 0
    n_leak = 0
    for q in world["poe_queries"]:
        # Retrieve active fact memory via zero-ranking lohe_nway_compete on noisy cue
        p_mem = lohe_nway_compete(fact_embs @ q["q_cue"], tau=bcfg.lohe_tau_nway, n_steps=bcfg.lohe_steps_nway, gain=3.0)
        f_hat = readout_threshold_lit(p_mem, thresh=0.5)
        if f_hat < 0:
            f_hat = int(rng.integers(0, len(_FACT_DB)))
        s_hat, v_hat, o_hat, _ = _FACT_DB[f_hat]
        s_id, v_id, o_id = _TOK_TO_ID[s_hat], _TOK_TO_ID[v_hat], _TOK_TO_ID[o_hat]
        allowed_mask = _FUNC_MASK_ARR.copy()
        allowed_mask[s_id] = 1.0
        allowed_mask[o_id] = 1.0

        seq_len = 5
        emitted: list[int] | None = None
        if use_per_token_poe:
            pref: list[int] = []
            for _t in range(seq_len):
                p_base = _prefix_factual_next_token_probs(pref, s_id, v_id, o_id, q["trap_id"], q["trap_strength"])
                p_poe = per_token_poe_step_probs(p_base, allowed_mask)
                tok = lohe_decode_token(p_poe, tau=bcfg.lohe_tau_nway, n_steps=bcfg.lohe_steps_nway)
                if tok < 0:
                    tok = _sample_temp_token(p_poe, 0.1, rng)
                pref.append(tok)
            emitted = pref
        else:
            # Fair multi-sample SentenceThresholdGate (Wave 22 sentenceThresholdGate)
            for _cand in range(cfg.tnal4_sg_n_samples):
                pref = []
                for _t in range(seq_len):
                    p_base = _prefix_factual_next_token_probs(pref, s_id, v_id, o_id, q["trap_id"], q["trap_strength"])
                    tok = _sample_temp_token(p_base, sg_temp, rng)
                    pref.append(tok)
                g_cnt = sum(1 for tid in pref if allowed_mask[tid] > 0.5)
                if (float(g_cnt) / float(seq_len)) >= float(sg_theta) - 1e-12:
                    emitted = pref
                    break

        if emitted is not None:
            has_ungrounded = any(allowed_mask[tid] < 0.5 for tid in emitted)
            if has_ungrounded:
                n_leak += 1
            if (not has_ungrounded) and (q["obj_id"] in emitted) and (q["subj_id"] in emitted):
                poe_ok += 1

    poe_acc = float(poe_ok) / float(len(world["poe_queries"]))
    leak_rate = float(n_leak) / float(len(world["poe_queries"]))

    # Part 2: Z_2 Antipodal Polarity Entailment vs Contradiction
    z2_ok = 0
    for q in world["z2_queries"]:
        if use_z2_polarity:
            pred_same, _ = lohe_z2_polarity_compete(
                q["z_query"], q["z_stored"],
                tau=bcfg.lohe_tau_2way, n_steps=bcfg.lohe_steps_2way,
            )
        else:
            # Wave 22 erOverlap: blind to Z_2 polarity sign
            pred_same = bool(q["er_overlap"] >= float(er_thresh))
        if pred_same == q["same_pol"]:
            z2_ok += 1

    z2_acc = float(z2_ok) / float(len(world["z2_queries"]))
    return {
        "poe_grounding_acc": poe_acc,
        "ungrounded_leak_rate": leak_rate,
        "z2_polarity_acc": z2_acc,
        "poe_z2_combined_acc": 0.5 * (poe_acc + z2_acc),
    }


def _prefix_interrogative_probs(
    prefix: list[int],
    wh_id: int,
    subj_id: int,
    verb_id: int,
    drop_aux_bias: float,
    drop_verb_bias: float,
) -> np.ndarray:
    """
    Prefix-conditioned mixed-corpus interrogative distribution `P_q(w_t | w_<t, cue)` (ZERO canned fallback!):
    reflects genuine multi-clause competition at every position (declarative/yes-no competition at step 0,
    aux omission at step 1, premature verb competition at step 2, main-verb omission at step 3, and
    double-verb/aux continuation competition at step 4 — Wave 22 Theorem 1(c)).
    """
    v = len(_LANG_VOCAB)
    p = np.full(v, 1e-4, dtype=np.float64)
    step = len(prefix)
    if step == 0:
        p[wh_id] += 0.56
        p[_TOK_TO_ID["did"]] += 0.26
        p[subj_id] += 0.14
    elif step == 1:
        p[subj_id] += float(drop_aux_bias)
        p[_TOK_TO_ID["did"]] += max(0.88 - float(drop_aux_bias), 0.15)
        p[_TOK_TO_ID["does"]] += 0.04
    elif step == 2:
        if prefix[-1] == subj_id:
            p[verb_id] += 0.55
            p[_TOK_TO_ID["of"]] += 0.35
        else:
            p[subj_id] += 0.56
            p[verb_id] += 0.30
            p[_TOK_TO_ID["of"]] += 0.08
    elif step == 3:
        p[_TOK_TO_ID["of"]] += float(drop_verb_bias)
        p[_TOK_TO_ID["in"]] += 0.08
        p[verb_id] += max(0.86 - float(drop_verb_bias), 0.15)
    else:
        p[_TOK_TO_ID["?"]] += 0.58
        p[verb_id] += 0.28
        p[_TOK_TO_ID["did"]] += 0.08
    return p / float(np.sum(p))


def _eval_tnal4c_interrogative(
    world: dict[str, Any],
    seed: int,
    bcfg: S11BodyConfig,
    *,
    clause_mode: str,  # "4phase", "unconstrained", "banned_d440"
    unconst_av_bias: float = 0.0,
    stream_tag: int = 1,
) -> dict[str, float]:
    """
    Prefix-conditioned interrogative generation (ZERO literal string fallback!) evaluated by:
      1. Independent regex syntactic completeness (`Wh -> Aux -> Subj -> MainVerb -> [Obj|Other]*`), AND
      2. Query-grounded subject & verb accuracy from noisy `q_cue`.
    """
    rng = _make_rng(seed, 4, 600 + int(stream_tag))
    fact_embs = world["fact_embs"]
    v_size = len(_LANG_VOCAB)
    av_mask = np.array([1.0 if _TOK_CATS[tid] in ("aux", "mainVerb") else 0.0 for tid in range(v_size)], dtype=np.float64)
    n_syntax_ok = 0
    n_full_ok = 0

    for q in world["interrog_queries"]:
        p_mem = lohe_nway_compete(fact_embs @ q["q_cue"], tau=bcfg.lohe_tau_nway, n_steps=bcfg.lohe_steps_nway, gain=3.0)
        f_hat = readout_threshold_lit(p_mem, thresh=0.5)
        if f_hat < 0:
            f_hat = int(rng.integers(0, len(_FACT_DB)))
        s_hat, v_hat, _o_hat, wh_hat = _FACT_DB[f_hat]
        s_id, v_id, wh_id = _TOK_TO_ID[s_hat], _TOK_TO_ID[v_hat], _TOK_TO_ID[wh_hat]

        pref: list[int] = []
        ph_4: str | None = "p0_wh"
        in_wh_ban: bool | None = False

        for _step in range(5):
            p_base = _prefix_interrogative_probs(pref, wh_id, s_id, v_id, q["drop_aux_bias"], q["drop_verb_bias"])
            if clause_mode == "4phase":
                mask = np.array(
                    [1.0 if (ph_4 is not None and interrog_step_4phase(ph_4, _TOK_CATS[tid]) is not None) else 0.0 for tid in range(v_size)],
                    dtype=np.float64,
                )
                p_eff = per_token_poe_step_probs(p_base, mask)
                tok = lohe_decode_token(p_eff, tau=bcfg.lohe_tau_nway, n_steps=bcfg.lohe_steps_nway)
                if tok < 0:
                    tok = _sample_temp_token(p_eff, 0.1, rng)
                if ph_4 is not None:
                    ph_4 = interrog_step_4phase(ph_4, _TOK_CATS[tok])
            elif clause_mode == "banned_d440":
                mask = np.array(
                    [1.0 if (in_wh_ban is not None and banned_step_d440(in_wh_ban, _TOK_CATS[tid]) is not None) else 0.0 for tid in range(v_size)],
                    dtype=np.float64,
                )
                p_eff = per_token_poe_step_probs(p_base, mask)
                tok = lohe_decode_token(p_eff, tau=bcfg.lohe_tau_nway, n_steps=bcfg.lohe_steps_nway)
                if tok < 0:
                    tok = _sample_temp_token(p_eff, 0.1, rng)
                if in_wh_ban is not None:
                    in_wh_ban = banned_step_d440(in_wh_ban, _TOK_CATS[tok])
            else:
                # Phase-blind static aux/verb logit boost (ZERO artificial ban, SAME lohe_decode_token!)
                log_p = np.log(np.maximum(p_base, 1e-15)) + float(unconst_av_bias) * av_mask
                log_p = log_p - float(np.max(log_p))
                ex = np.exp(log_p)
                p_eff = ex / float(np.sum(ex))
                tok = lohe_decode_token(p_eff, tau=bcfg.lohe_tau_nway, n_steps=bcfg.lohe_steps_nway)
                if tok < 0:
                    tok = _sample_temp_token(p_eff, 0.1, rng)
            pref.append(tok)

        syn_ok = audit_interrogative_syntax_regex(pref)
        if syn_ok:
            n_syntax_ok += 1
        grounded_ok = bool((q["subj_id"] in pref) and (q["verb_id"] in pref))
        if syn_ok and grounded_ok:
            n_full_ok += 1

    n_q = len(world["interrog_queries"])
    return {
        "syntax_completeness_acc": float(n_syntax_ok) / float(n_q),
        "grounded_interrogative_acc": float(n_full_ok) / float(n_q),
    }


def evaluate_tnal4_seed(seed: int, cfg: D446Config, bcfg: S11BodyConfig, hp4: dict[str, Any]) -> dict[str, Any]:
    world = _build_tnal4_world(seed, cfg)
    r_4a_spd = _eval_tnal4a_polysemy(world, bcfg, use_spd=True, lam_spd=float(hp4["polysemy_spd"]["lam_spd"]))
    r_4a_euc = _eval_tnal4a_polysemy(world, bcfg, use_spd=False, lam_spd=1.0, euc_shrink=0.0)

    r_4b_poe = _eval_tnal4b_poe_and_z2(
        world, seed, cfg, bcfg, use_per_token_poe=True, use_z2_polarity=True, stream_tag=1,
    )
    r_4b_sg = _eval_tnal4b_poe_and_z2(
        world, seed, cfg, bcfg, use_per_token_poe=False, use_z2_polarity=False,
        sg_temp=float(hp4["sentence_gate_noz2"]["sg_temp"]),
        sg_theta=float(hp4["sentence_gate_noz2"]["sg_theta"]),
        er_thresh=float(cfg.tnal4_er_canonical_thresh),
        stream_tag=2,
    )

    r_4c_4ph = _eval_tnal4c_interrogative(world, seed, bcfg, clause_mode="4phase", stream_tag=1)
    r_4c_unc = _eval_tnal4c_interrogative(
        world, seed, bcfg, clause_mode="unconstrained",
        unconst_av_bias=float(hp4["interrog_unconstrained"]["unconst_av_bias"]), stream_tag=2,
    )
    r_4c_ban = _eval_tnal4c_interrogative(world, seed, bcfg, clause_mode="banned_d440", stream_tag=3)

    def _pack(a_acc: float, b_acc: float, c_acc: float) -> dict[str, float]:
        return {
            "polysemy_acc": float(a_acc),
            "poe_z2_factual_acc": float(b_acc),
            "interrogative_completeness_acc": float(c_acc),
            "unified_score": float((a_acc + b_acc + c_acc) / 3.0),
        }

    arms: dict[str, dict[str, float]] = {
        "Full_Grounded_PoE_Z2_SPD_4Phase": _pack(r_4a_spd["acc"], r_4b_poe["poe_z2_combined_acc"], r_4c_4ph["grounded_interrogative_acc"]),
        "Ablate_EuclideanPolysemy_Only": _pack(r_4a_euc["acc"], r_4b_poe["poe_z2_combined_acc"], r_4c_4ph["grounded_interrogative_acc"]),
        "Ablate_SentenceGateAndNoZ2_Only": _pack(r_4a_spd["acc"], r_4b_sg["poe_z2_combined_acc"], r_4c_4ph["grounded_interrogative_acc"]),
        "Ablate_UnconstrainedNo4Phase_Only": _pack(r_4a_spd["acc"], r_4b_poe["poe_z2_combined_acc"], r_4c_unc["grounded_interrogative_acc"]),
        "Ablate_BannedMainVerb_Only": _pack(r_4a_spd["acc"], r_4b_poe["poe_z2_combined_acc"], r_4c_ban["grounded_interrogative_acc"]),
        "Euclidean_SentenceGate_NoZ2_No4Phase": _pack(r_4a_euc["acc"], r_4b_sg["poe_z2_combined_acc"], r_4c_ban["grounded_interrogative_acc"]),
    }
    full_u = arms["Full_Grounded_PoE_Z2_SPD_4Phase"]["unified_score"]
    comp_keys = (
        "Ablate_EuclideanPolysemy_Only",
        "Ablate_SentenceGateAndNoZ2_Only",
        "Ablate_UnconstrainedNo4Phase_Only",
        "Ablate_BannedMainVerb_Only",
        "Euclidean_SentenceGate_NoZ2_No4Phase",
    )
    best_comp = max(arms[k]["unified_score"] for k in comp_keys)
    spd_check = verify_matrix_is_sym_spd(r_4a_spd["sample_m_spd"])
    return {
        "arms": arms,
        "subscores": {
            "spd_polysemy_acc": float(r_4a_spd["acc"]),
            "euc_polysemy_acc": float(r_4a_euc["acc"]),
            "poe_grounding_acc": float(r_4b_poe["poe_grounding_acc"]),
            "poe_ungrounded_leak_rate": float(r_4b_poe["ungrounded_leak_rate"]),
            "poe_z2_polarity_acc": float(r_4b_poe["z2_polarity_acc"]),
            "sg_grounding_acc": float(r_4b_sg["poe_grounding_acc"]),
            "sg_ungrounded_leak_rate": float(r_4b_sg["ungrounded_leak_rate"]),
            "sg_z2_polarity_acc": float(r_4b_sg["z2_polarity_acc"]),
            "interrog_4phase_syntax_acc": float(r_4c_4ph["syntax_completeness_acc"]),
            "interrog_4phase_grounded_acc": float(r_4c_4ph["grounded_interrogative_acc"]),
            "interrog_unconst_grounded_acc": float(r_4c_unc["grounded_interrogative_acc"]),
            "interrog_banned_d440_syntax_acc": float(r_4c_ban["syntax_completeness_acc"]),
        },
        "spd_matrix_unit_check": spd_check,
        "primary_diff": float(full_u - best_comp),
        "s5_spd_polysemy_rescue": float(r_4a_spd["acc"] - r_4a_euc["acc"]),
        "s6_poe_z2_grounding_gain": float(r_4b_poe["poe_z2_combined_acc"] - r_4b_sg["poe_z2_combined_acc"]),
    }


# =============================================================================
# Reproducible Exhaustive Dev Hyperparameter Grid Search (Strictly Interiority-Audited!)
# =============================================================================
def _pick_best_grid(grid_scores: list[tuple[Any, float]], grid_values: Sequence[Any]) -> dict[str, Any]:
    """Select dev-grid argmax (harness-only!) and record exact interiority status."""
    best_i = 0
    best_val = -1e18
    for idx, (_param, sc) in enumerate(grid_scores):
        if float(sc) > best_val + 1e-12:
            best_val = float(sc)
            best_i = idx
    n_g = len(grid_values)
    is_interior = bool(n_g >= 3 and 0 < best_i < (n_g - 1))
    return {
        "best_idx": int(best_i),
        "best_param": grid_values[best_i],
        "best_score": round(float(best_val), 6),
        "n_grid": int(n_g),
        "strictly_interior": is_interior,
        "grid_table": [(p, round(float(s), 6)) for p, s in grid_scores],
    }


def _dev_grid_seed_bundle(args_pair: tuple[int, D446Config]) -> dict[str, Any]:
    seed, cfg = args_pair
    bcfg = S11BodyConfig()
    out: dict[str, Any] = {"seed": int(seed)}

    # --- TNAL-1 grid ---
    w1 = _build_tnal1_world(seed, cfg)
    out["t1_main"] = [
        _eval_tnal1_arm(
            w1, seed, cfg, bcfg, lam_goal=lam, op_a=w1["r_hat_a"], op_b=w1["r_hat_b"],
            k_steps=cfg.tnal1_k_free, stream_tag=1,
        )["decision_acc"]
        for lam in cfg.tnal1_lam_goal_grid
    ]
    out["t1_myopic"] = [
        _eval_tnal1_arm(
            w1, seed, cfg, bcfg, lam_goal=lam, op_a=w1["r_hat_a"], op_b=w1["r_hat_b"],
            k_steps=1, value_sign=sgn, stream_tag=3,
        )["decision_acc"]
        for lam in cfg.tnal1_lam_goal_grid
        for sgn in cfg.tnal1_myopic_sign_grid
    ]
    out["t1_rand"] = [
        _eval_tnal1_arm(
            w1, seed, cfg, bcfg, lam_goal=lam, op_a=w1["r_rand_a"], op_b=w1["r_rand_b"],
            k_steps=cfg.tnal1_k_free, stream_tag=5,
        )["decision_acc"]
        for lam in cfg.tnal1_lam_goal_grid
    ]

    # --- TNAL-2 grid ---
    w2 = _build_tnal2_world(seed, cfg, bcfg)
    t2_main: list[float] = []
    t2_1s: list[float] = []
    t2_ab: list[float] = []
    t2_cc: list[float] = []
    for lam in cfg.tnal2_lam_trans_grid:
        ops = _fit_tnal2_ops(w2, lam, bcfg)
        rab_r, rab_f, _ = fit_optimal_commuting_so_pair(ops[0], ops[1], seed=seed)
        t2_main.append(_eval_tnal2_arm(w2, seed, cfg, bcfg, op_pair=ops, planning_mode="closed_loop", stream_tag=1)["acc_all"])
        t2_1s.append(_eval_tnal2_arm(w2, seed, cfg, bcfg, op_pair=ops, planning_mode="one_step", stream_tag=2)["acc_all"])
        t2_ab.append(_eval_tnal2_arm(w2, seed, cfg, bcfg, op_pair=(rab_r, rab_f), planning_mode="closed_loop", stream_tag=3)["acc_all"])
        t2_cc.append(_eval_tnal2_arm(w2, seed, cfg, bcfg, op_pair=ops, planning_mode="open_loop", stream_tag=5)["acc_all"])
    out["t2_main"] = t2_main
    out["t2_1s"] = t2_1s
    out["t2_ab"] = t2_ab
    out["t2_cc"] = t2_cc

    # --- TNAL-3 grid ---
    w3 = _build_tnal3_world(seed, cfg, bcfg)
    rng_wa = _make_rng(seed, 3, 211)
    wire_a = NonAbelianSO64Wire(bcfg.dim, bcfg.d_outer, rng_wa, frozen=False)
    c_hat_wire = _compose_day_anchors_via_wire(wire_a, (w3["r_hat_a"], w3["r_hat_b"]), w3["c0"])
    c_merge_ctx = row_unit_normalize(0.5 * w3["c_mean"] + 0.5 * c_hat_wire[:, None, :])
    c_stay_ctx = row_unit_normalize(0.5 * w3["c_last"] + 0.5 * c_hat_wire[:, None, :])

    out["t3_sleep"] = [
        _eval_tnal3_sleep_arm(
            w3, seed, cfg, bcfg, op_pair=(w3["r_hat_a"], w3["r_hat_b"]),
            apply_orth=True, lam_orth=lam, wire_frozen=False, use_real_vault=False, stream_tag=1,
        )["acc_4day"]
        for lam in cfg.tnal3_lam_orth_grid
    ]
    out["t3_merge"] = [
        _eval_tnal3_flat_arm(
            w3, seed, cfg, bcfg, keys_4x18=w3["k_mean"], ctx_4x18=c_merge_ctx,
            w_ctx=wc, recent_only_day4=False, stream_tag=2,
        )["acc_4day"]
        for wc in cfg.tnal3_w_ctx_grid
    ]
    out["t3_stay"] = [
        _eval_tnal3_flat_arm(
            w3, seed, cfg, bcfg, keys_4x18=w3["k_last"], ctx_4x18=c_stay_ctx,
            w_ctx=wc, recent_only_day4=False, stream_tag=3,
        )["acc_4day"]
        for wc in cfg.tnal3_w_ctx_grid
    ]

    # --- TNAL-4 grid ---
    w4 = _build_tnal4_world(seed, cfg)
    out["t4_spd"] = [
        _eval_tnal4a_polysemy(w4, bcfg, use_spd=True, lam_spd=lam)["acc"]
        for lam in cfg.tnal4_lam_spd_grid
    ]
    sg_pairs = [(t, th) for t in cfg.tnal4_sg_temp_grid for th in cfg.tnal4_sg_theta_grid]
    out["t4_sg"] = [
        _eval_tnal4b_poe_and_z2(
            w4, seed, cfg, bcfg, use_per_token_poe=False, use_z2_polarity=False,
            sg_temp=t, sg_theta=th, er_thresh=float(cfg.tnal4_er_canonical_thresh), stream_tag=2,
        )["poe_grounding_acc"]
        for (t, th) in sg_pairs
    ]
    out["t4_unc"] = [
        _eval_tnal4c_interrogative(w4, seed, bcfg, clause_mode="unconstrained", unconst_av_bias=ub, stream_tag=2)["grounded_interrogative_acc"]
        for ub in cfg.tnal4_unconst_bias_grid
    ]
    return out


def run_dev_hyperparam_grid_search(
    dev_seeds: Sequence[int],
    cfg: D446Config,
    *,
    workers: int = 4,
) -> dict[str, Any]:
    """Reproducible locked dev hyperparameter search strictly on `DEV_SEEDS` (`44601..44605`)."""
    t0 = time.perf_counter()
    jobs = [(int(sd), cfg) for sd in dev_seeds]
    if int(workers) == 1:
        rows = [_dev_grid_seed_bundle(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=int(workers)) as pool:
            rows = list(pool.map(_dev_grid_seed_bundle, jobs))

    def _mean_col(key: str) -> list[float]:
        mat = np.asarray([r[key] for r in rows], dtype=np.float64)
        return [float(x) for x in np.mean(mat, axis=0)]

    # TNAL-1 selections
    t1_main_m = _mean_col("t1_main")
    p_t1_main = _pick_best_grid(list(zip(cfg.tnal1_lam_goal_grid, t1_main_m)), cfg.tnal1_lam_goal_grid)

    myo_pairs = [(lam, sgn) for lam in cfg.tnal1_lam_goal_grid for sgn in cfg.tnal1_myopic_sign_grid]
    t1_myo_m = _mean_col("t1_myopic")
    p_t1_myo_raw = _pick_best_grid(list(zip(myo_pairs, t1_myo_m)), myo_pairs)
    myo_lam, myo_sgn = p_t1_myo_raw["best_param"]
    myo_lam_idx = list(cfg.tnal1_lam_goal_grid).index(myo_lam)
    myo_lam_interior = bool(0 < myo_lam_idx < len(cfg.tnal1_lam_goal_grid) - 1)

    t1_rand_m = _mean_col("t1_rand")
    p_t1_rand = _pick_best_grid(list(zip(cfg.tnal1_lam_goal_grid, t1_rand_m)), cfg.tnal1_lam_goal_grid)

    # TNAL-2 selections
    p_t2_main = _pick_best_grid(list(zip(cfg.tnal2_lam_trans_grid, _mean_col("t2_main"))), cfg.tnal2_lam_trans_grid)
    p_t2_1s = _pick_best_grid(list(zip(cfg.tnal2_lam_trans_grid, _mean_col("t2_1s"))), cfg.tnal2_lam_trans_grid)
    p_t2_ab = _pick_best_grid(list(zip(cfg.tnal2_lam_trans_grid, _mean_col("t2_ab"))), cfg.tnal2_lam_trans_grid)
    p_t2_cc = _pick_best_grid(list(zip(cfg.tnal2_lam_trans_grid, _mean_col("t2_cc"))), cfg.tnal2_lam_trans_grid)

    # TNAL-3 selections
    p_t3_sleep = _pick_best_grid(list(zip(cfg.tnal3_lam_orth_grid, _mean_col("t3_sleep"))), cfg.tnal3_lam_orth_grid)
    p_t3_merge = _pick_best_grid(list(zip(cfg.tnal3_w_ctx_grid, _mean_col("t3_merge"))), cfg.tnal3_w_ctx_grid)
    p_t3_stay = _pick_best_grid(list(zip(cfg.tnal3_w_ctx_grid, _mean_col("t3_stay"))), cfg.tnal3_w_ctx_grid)

    # TNAL-4 selections
    p_t4_spd = _pick_best_grid(list(zip(cfg.tnal4_lam_spd_grid, _mean_col("t4_spd"))), cfg.tnal4_lam_spd_grid)

    sg_pairs = [(t, th) for t in cfg.tnal4_sg_temp_grid for th in cfg.tnal4_sg_theta_grid]
    p_t4_sg_raw = _pick_best_grid(list(zip(sg_pairs, _mean_col("t4_sg"))), sg_pairs)
    sg_temp_best, sg_theta_best = p_t4_sg_raw["best_param"]
    sg_temp_idx = list(cfg.tnal4_sg_temp_grid).index(sg_temp_best)
    sg_theta_idx = list(cfg.tnal4_sg_theta_grid).index(sg_theta_best)

    p_t4_unc = _pick_best_grid(list(zip(cfg.tnal4_unconst_bias_grid, _mean_col("t4_unc"))), cfg.tnal4_unconst_bias_grid)

    selected: dict[str, Any] = {
        "tnal1": {
            "Pacemaker_Counterfactual_FreeRoll": {"lam_goal": float(p_t1_main["best_param"])},
            "AblateCtx_MidRoll_Null": {"lam_goal": float(p_t1_main["best_param"])},
            "SinglePath_Myopic_Null": {"lam_goal": float(myo_lam), "value_sign": float(myo_sgn)},
            "UndrivenSettle_Null": {"lam_goal": float(p_t1_main["best_param"])},
            "RandomDrive_FreeRoll_Null": {"lam_goal": float(p_t1_rand["best_param"])},
            "WireFrozen_Identity_Ablation": {"lam_goal": float(p_t1_main["best_param"])},
        },
        "tnal2": {
            "StrictMin_NonAbelian_N2_Steerer": {"lam_trans": float(p_t2_main["best_param"])},
            "OneStepLookup_Null": {"lam_trans": float(p_t2_1s["best_param"])},
            "AbelianCommutingWire_Null": {"lam_trans": float(p_t2_ab["best_param"])},
            # Mechanism ablation of trained main steerer (cuts closed-loop feedback on the exact trained wire!)
            "CycleCut_MechanismAblation": {"lam_trans": float(p_t2_main["best_param"])},
        },
        "tnal3": {
            "Sleep_OrthDenoise_Archive": {"lam_orth": float(p_t3_sleep["best_param"])},
            "AwakeOnlineMerge_EqualCap72": {"w_ctx": float(p_t3_merge["best_param"])},
            "StayAwake_EqualCap72_NoEvict": {"w_ctx": float(p_t3_stay["best_param"])},
        },
        "tnal4": {
            "polysemy_spd": {"lam_spd": float(p_t4_spd["best_param"])},
            "sentence_gate_noz2": {
                "sg_temp": float(sg_temp_best),
                "sg_theta": float(sg_theta_best),
                "er_thresh": float(cfg.tnal4_er_canonical_thresh),
            },
            "interrog_unconstrained": {"unconst_av_bias": float(p_t4_unc["best_param"])},
        },
    }

    interiority: dict[str, bool] = {
        "tnal1_main_lam_goal": bool(p_t1_main["strictly_interior"]),
        "tnal1_myopic_lam_goal": bool(myo_lam_interior),
        "tnal2_main_lam_trans": bool(p_t2_main["strictly_interior"]),
        "tnal2_onestep_lam_trans": bool(p_t2_1s["strictly_interior"]),
        "tnal2_abelian_lam_trans": bool(p_t2_ab["strictly_interior"]),
        "tnal3_sleep_lam_orth": bool(p_t3_sleep["strictly_interior"]),
        "tnal3_awake_merge_w_ctx": bool(p_t3_merge["strictly_interior"]),
        "tnal3_stay_awake_w_ctx": bool(p_t3_stay["strictly_interior"]),
        "tnal4_spd_lam_spd": bool(p_t4_spd["strictly_interior"]),
        "tnal4_sg_temp": bool(0 < sg_temp_idx < len(cfg.tnal4_sg_temp_grid) - 1),
        "tnal4_sg_theta": bool(0 < sg_theta_idx < len(cfg.tnal4_sg_theta_grid) - 1),
        "tnal4_unconst_av_bias": bool(p_t4_unc["strictly_interior"]),
    }

    sel_sha = hashlib.sha256(json.dumps(selected, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()
    return {
        "dev_seeds": [int(s) for s in dev_seeds],
        "selection_sha256": sel_sha,
        "grid_search_wall_time_s": round(time.perf_counter() - t0, 3),
        "selected": selected,
        "tnal1": selected["tnal1"],
        "tnal2": selected["tnal2"],
        "tnal3": selected["tnal3"],
        "tnal4": selected["tnal4"],
        "interiority": interiority,
        "all_core_hyperparams_strictly_interior": bool(all(interiority.values())),
        "grid_diagnostics": {
            "tnal1_main": p_t1_main,
            "tnal1_myopic": {"best_param": [float(myo_lam), float(myo_sgn)], "best_score": p_t1_myo_raw["best_score"], "lam_interior": myo_lam_interior},
            "tnal2_main": p_t2_main,
            "tnal2_1s": p_t2_1s,
            "tnal2_ab": p_t2_ab,
            "tnal2_cc": p_t2_cc,
            "tnal3_sleep": p_t3_sleep,
            "tnal3_merge": p_t3_merge,
            "tnal3_stay": p_t3_stay,
            "tnal4_spd": p_t4_spd,
            "tnal4_sg": {"best_temp": float(sg_temp_best), "best_theta": float(sg_theta_best), "best_score": p_t4_sg_raw["best_score"]},
            "tnal4_unc": p_t4_unc,
        },
    }


# =============================================================================
# Single-Seed Full Evaluation Entrypoint
# =============================================================================
def evaluate_single_seed(
    seed: int,
    hp_doc: dict[str, Any],
    cfg: D446Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(int(seed))
    t0 = time.perf_counter()
    bcfg = S11BodyConfig()

    t1 = evaluate_tnal1_seed(int(seed), cfg, bcfg, hp_doc["tnal1"])
    t2 = evaluate_tnal2_seed(int(seed), cfg, bcfg, hp_doc["tnal2"])
    t3 = evaluate_tnal3_seed(int(seed), cfg, bcfg, hp_doc["tnal3"])
    t4 = evaluate_tnal4_seed(int(seed), cfg, bcfg, hp_doc["tnal4"])

    contrasts = {
        "TNAL_1_PacemakerFreeRoll_vs_BestComparator_DecisionAcc": float(t1["primary_diff"]),
        "TNAL_2_StrictMinNonAbelianN2_vs_BestComparator_MultiHopAcc": float(t2["primary_diff"]),
        "TNAL_3_SleepOrthArchive_vs_BestEqualCap72Comparator_4DayAcc": float(t3["primary_diff"]),
        "TNAL_4_FullGroundedLang_vs_BestSingleFactorAblation_UnifiedScore": float(t4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_TNAL1_PacemakerFreeRoll_vs_AblateCtxMidRoll_CausalDrop": float(t1["s1_ablate_ctx_drop"]),
        "S2_TNAL2_NonAbelianN2_vs_AbelianCommuting_DeepHopsL34": float(t2["s2_deep_hop_nonabelian_diff"]),
        "S3_TNAL3_SleepOrth_vs_SleepNoOrth_PureOfflineOrthGain": float(t3["s3_pure_orth_gain"]),
        "S4_TNAL3_SleepOrth_vs_SleepWireFrozen_ActiveSO64WireCausality": float(t3["s4_wire_causality_drop"]),
        "S5_TNAL4_SPDLohe_vs_EuclideanLohe_PolysemyRescue": float(t4["s5_spd_polysemy_rescue"]),
        "S6_TNAL4_PerTokenPoEZ2_vs_SentenceGateNoZ2_GroundingAcc": float(t4["s6_poe_z2_grounding_gain"]),
    }

    body_uc: dict[str, Any] | None = None
    if run_unit_checks:
        body_uc = verify_s11_body_unit_checks(int(seed))
        # External spectral / determinant / Haar PayloadFiber vault verifications (strictly outside d446_body.py!)
        hess_check = verify_n2_hessians_spd(body_uc.pop("n2_hessians_list"), min_eig_floor=0.5)
        w_rng = _make_rng(int(seed), 999, 0)
        w_test = NonAbelianSO64Wire(bcfg.dim, bcfg.d_outer, w_rng)
        w_test.step_operator(make_so_d_givens_householder(bcfg.d_in, w_rng))
        so64_det = verify_so_det_plus_one(w_test.full_matrix())
        haar_vault = verify_haar_payload_fiber_vault_invariance(int(seed))
        regex_ok = bool(
            audit_interrogative_syntax_regex([_TOK_TO_ID["what"], _TOK_TO_ID["did"], _TOK_TO_ID["curie"], _TOK_TO_ID["discover"], _TOK_TO_ID["?"]])
            and (not audit_interrogative_syntax_regex([_TOK_TO_ID["what"], _TOK_TO_ID["did"], _TOK_TO_ID["curie"], _TOK_TO_ID["?"]]))
            and (not audit_interrogative_syntax_regex([_TOK_TO_ID["what"], _TOK_TO_ID["curie"], _TOK_TO_ID["discover"], _TOK_TO_ID["?"]]))
        )
        body_uc["n2_hessian_spd_check"] = hess_check
        body_uc["so64_det_check"] = so64_det
        body_uc["haar_payload_vault_check"] = haar_vault
        body_uc["interrog_regex_check"] = regex_ok
        body_uc["passed"] = bool(
            body_uc["passed"]
            and hess_check["ok"]
            and so64_det["ok"]
            and haar_vault["ok"]
            and regex_ok
        )

    return {
        "seed": int(seed),
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "body_unit_checks": body_uc,
        "TNAL_1_PacemakerFreeRollThought": t1,
        "TNAL_2_StrictMinNonAbelianN2": t2,
        "TNAL_3_EqualCap72SleepArchive": t3,
        "TNAL_4_GroundedLanguageIntegration": t4,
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
    "D446Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "audit_interrogative_syntax_regex",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "evaluate_single_seed",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "run_dev_hyperparam_grid_search",
    "summarize_paired_diffs",
]

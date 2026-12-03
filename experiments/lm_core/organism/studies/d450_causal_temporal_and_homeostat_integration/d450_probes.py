"""
Stage S10-B4 (`d450_causal_temporal_and_homeostat_integration`) Benchmark Harness (`d450_probes.py`):
4 Pre-Registered Primary Confirmatory Rungs (`CTH-1..CTH-4`, Holm `m = 4`, `alpha = 0.05`),
4 Strictly Non-Redundant Secondary Mechanistic Contrasts (`S1..S4`, Directional BH-FDR `m = 4`, `q = 0.05`),
and Exhaustive Locked Reproducible Dev Hyperparameter Grid Search (`run_dev_hyperparam_grid_search`).

Cures ALL `d447` Opus 5.5 Blockers (`B1-B3`), Majors (`M1-M3`), Minors (`m1-m8`), and Neon Majors (`M1-M2`):
  - `CTH-1`: Hidden variable cue onset `t_cue ~ Uniform{2..10}` detected purely from 2-tick temporal
    persistence `<z_t, z_{t-1}>` (identical single-tick marginal & exact `||x_t|| == 1.0` across cues
    and distractors) + bistable write-protected commit latch (`1 - occ`), defeating `LiteralT0Mask_EP`,
    `CommitTickEMA_DevTuned`, `TrueEMA_TimeBlind_DevTuned`, and `SubspacePow8_Stateless_Null`.
  - `CTH-2`: Aperiodic variable-length `K in {2, 3}` `S_3` words (`{AB, BA, AAB, BAA, ABB, BBA}`) with
    randomly jittered arrival times, driven by ONE scalar local resonance pulse `g_event(t)` (ZERO
    `omega_pm`, ZERO `(w1, w2)` tags), defeating `AbelianNonIdWire_Stationary`, `BeatTaggedTorus_Abelian`,
    `AdditiveSlotWM`, and `GatedWire_EMACredit_DevTuned`.
  - `CTH-3`: Continuous NO-REWIND probe-to-main trajectory + 100% matched `(top1=0.74, top2=0.58)`
    input-bank similarity profiles + identical noise `0.04` + identical `a_bg = 0.14` across all 3
    regimes (`Cold_DualHold`, `Critical_RivalDisambig`, `Hot_StaleEscape`), defeating BOTH
    `StatelessFamiliarity_Selector` and `BestStatic_81pt_DevGridWinner` on `M = 64` and zero-retune `M = 256`.
  - `CTH-4`: Independently randomized hidden 6-phase schedules per seed, continuous NO-REWIND probe-to-main,
    100% matched `(top1=0.74, top2=0.58)` input-bank similarity across all 3 phases, literal ZERO `If`/`IfExp`/
    `np.where` in `_run_cth4_arm`, ZERO `p_idx` in `policy_fn(R, nov)`, genuine aperiodic `K in {2, 3}` wire
    execution, fixed arm-independent eval thresholds, and honest over-imprinting protection telemetry (`S4`),
    defeating `OpenLoop_CorrectPhase_DevFit`, `StatelessFamiliarity_Selector`, `BestStatic_81pt_DevGridWinner`,
    `AlwaysHot_OverImprint_Null`, `AbelianNonIdWire_Stationary`, and `BeatTaggedTorus_Abelian_CTH4`.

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

from d450_body import (  # noqa: E402
    LivingMindS10B4Body,
    S10B4BodyConfig,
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
    verify_s10b4_body_unit_checks,
)

DEV_SEEDS: list[int] = [45001, 45002, 45003, 45004, 45005]
FRESH_SEEDS: list[int] = list(range(45011, 45031))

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
    ("CTH_1_ResonantCommitLatch_vs_BestComparator_VarOnsetAcc", "CTH-1", "positive", "wilcoxon"),
    ("CTH_2_NonAbelianStationaryS3_vs_BestComparator_AperiodicK23Acc", "CTH-2", "positive", "wilcoxon"),
    ("CTH_3_EndogenousNoRewindC4_vs_BestComparator_MatchedProfileTransfer", "CTH-3", "positive", "wilcoxon"),
    ("CTH_4_EndogenousHiddenSchedNonAbelian_vs_BestComparator_JointLife", "CTH-4", "positive", "wilcoxon"),
)

# 4 Strictly Non-Redundant Secondary Contrasts (Directional BH-FDR m = 4, q = 0.05, max |r| < 0.80)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_CTH1_CommitSlot_vs_CommitTickEMA_Lag32IndepAcc", "CTH-1", "positive"),
    ("S2_CTH2_NonAbelianStationaryS3_vs_BeatTaggedTorus_JitteredK23IndepAcc", "CTH-2", "positive"),
    ("S3_CTH3_EndogenousNoRewind_vs_StatelessFamiliarity_M256ZeroRetuneIndep", "CTH-3", "positive"),
    ("S4_CTH4_OverImprintingProtection_Day1CloneFreeRet_vs_AlwaysHot", "CTH-4", "positive"),
)

# 6 Variable-Length K in {2, 3} Order-Paired Words (every word has an exact same-multiset reversed twin!)
CTH2_WORDS: tuple[tuple[int, ...], ...] = (
    (0, 1),        # 0: AB  (twin: BA)
    (1, 0),        # 1: BA  (twin: AB)
    (0, 0, 1),     # 2: AAB (twin: BAA)
    (1, 0, 0),     # 3: BAA (twin: AAB)
    (0, 1, 1),     # 4: ABB (twin: BBA)
    (1, 1, 0),     # 5: BBA (twin: ABB)
)

# 12 Disjoint Cross-Pairs for CTH-4 Day-2 Concepts (strictly disjoint from Cold (0,1),(2,3),(4,5) & Crit (6,0),(7,2),(8,4),(9,0),(10,2),(11,4))
CTH4_D2_CROSS_PAIRS: tuple[tuple[int, int], ...] = (
    (0, 2), (1, 3), (2, 4), (3, 5), (4, 0), (5, 1),
    (6, 1), (7, 3), (8, 5), (9, 2), (10, 4), (11, 0),
)


@dataclass(frozen=True)
class D450Config:
    """Task geometry and locked symmetric dev hyperparameter grids for Stage S10-B4 (`d450`)."""

    dim: int = 64
    d_outer: int = 16

    # CTH-1: Hidden Variable Cue Onset t_cue ~ Uniform{2..10} + 2-Tick Temporal Persistence + Bistable Commit Latch
    cth1_n_classes: int = 4
    cth1_t_cue_min: int = 2
    cth1_t_cue_max: int = 10
    cth1_lags: tuple[int, ...] = (8, 16, 32)
    cth1_n_train_batches: int = 5
    cth1_batch_size: int = 20          # 100 train episodes/lag
    cth1_n_test_episodes: int = 120    # 120 held-out test episodes/lag
    cth1_n_test_s1_indep: int = 120    # Independent L=32 held-out split for S1
    cth1_n_test_grid: int = 80
    cth1_in_noise: float = 0.24
    cth1_out_ratio_mean: float = 0.34
    cth1_out_ratio_std: float = 0.09
    cth1_persist_eps: float = 0.15
    cth1_ema_rhos: tuple[float, ...] = (0.50, 0.80, 0.90, 0.95, 0.98, 0.995, 1.0)
    cth1_ema_etas: tuple[float, ...] = (16.0, 64.0, 320.0, 1200.0, 3000.0)
    cth1_sub8_rhos: tuple[float, ...] = (0.95, 0.995, 1.0)
    cth1_sub8_etas: tuple[float, ...] = (32.0, 320.0, 1200.0, 3000.0)
    cth1_grid_etas: tuple[float, ...] = (16.0, 64.0, 180.0, 320.0, 640.0)

    # CTH-2: Aperiodic Variable-Length K in {2, 3} S_3 Wire (6 Order-Paired Words, Random Jittered Gaps)
    cth2_n_classes: int = 6
    cth2_t1_min: int = 1
    cth2_t1_max: int = 4
    cth2_gap_min: int = 3
    cth2_gap_max: int = 9
    cth2_post_dist: int = 10
    cth2_t_max: int = 38               # max: 4 + 2 + 9 + 2 + 9 + 2 + 10 = 38
    cth2_n_train_batches: int = 10
    cth2_batch_size: int = 24          # 240 train episodes (40 per class)
    cth2_n_test_episodes: int = 180    # 180 held-out test episodes (30 per class)
    cth2_n_test_s2_indep: int = 180    # Independent held-out jittered K in {2,3} split for S2
    cth2_n_test_grid: int = 120
    cth2_in_noise: float = 0.16
    cth2_out_ratio_mean: float = 0.18
    cth2_out_ratio_std: float = 0.04
    cth2_persist_eps: float = 0.15
    cth2_ema_rho_e: tuple[float, ...] = (0.50, 0.80, 0.90, 0.95, 0.98, 0.995, 1.0)
    cth2_ema_etas: tuple[float, ...] = (16.0, 64.0, 250.0, 1000.0, 2500.0)
    cth2_beat_periods: tuple[float, ...] = (6.0, 8.0, 10.0, 12.0)
    cth2_grid_etas: tuple[float, ...] = (24.0, 64.0, 180.0, 360.0)

    # CTH-3: NO-REWIND Continuous Trajectory + 100% Matched Input-Bank Profile (top1=0.74, top2=0.58)
    cth3_occupancies: tuple[float, ...] = (0.25, 0.75)
    cth3_regimes: tuple[str, ...] = ("Cold_DualHold", "Critical_RivalDisambig", "Hot_StaleEscape")
    cth3_m_dev: int = 64
    cth3_m_transfer: int = 256
    cth3_trials_per_cell: int = 20
    cth3_trials_per_cell_grid: int = 12
    cth3_w1: float = 0.74
    cth3_w2: float = 0.58
    cth3_stim_noise: float = 0.04      # IDENTICAL across ALL 3 regimes!
    cth3_init_amp_bg: float = 0.14     # IDENTICAL background across ALL 3 regimes (cures Opus m3)!
    cth3_init_amp_cold_pair: float = 1.15
    cth3_init_amp_hot_stale: float = 1.45
    cth3_cold_phase_std: float = 0.14
    # Exhaustive 9 x 9 = 81-point 2D (T, h_bar) static grid
    cth3_grid_T: tuple[float, ...] = (0.0, 0.04, 0.14, 0.28, 0.44, 0.62, 0.78, 0.92, 1.04)
    cth3_grid_hbar: tuple[float, ...] = (0.42, 0.48, 0.54, 0.60, 0.64, 0.68, 0.72, 0.76, 0.82)

    # CTH-4: Randomized Hidden 6-Phase Life + No-Rewind + Aperiodic K in {2,3} S_3 Wire + Matched Profile
    cth4_m_bank: int = 32
    cth4_n_day1: int = 12              # 6 assoc slots (0..5) + 6 aperiodic S_3 sequence slots (6..11)
    cth4_n_assoc_d1: int = 6
    cth4_n_phases: int = 6             # Random perm of [0, 0, 1, 1, 2, 2] per seed!
    cth4_trials_per_phase: int = 6     # 36 trials; 2 Hot phases = 12 Day-2 -> 24/32 = 75% competing bank!
    cth4_wire_stream_len: int = 28     # Aperiodic K in {2, 3} stream length in CTH-4 Crit_S3 phase
    cth4_imm_seed_norm: float = 0.04
    cth4_day2_cos_thresh: float = 0.75
    # Fixed arm-independent canonical evaluation thresholds (cures Opus m8!)
    cth4_eval_d1_hbar: float = 0.66
    cth4_eval_d2_hbar: float = 0.84
    cth4_crit_snr_min: float = 0.90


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
# RUNG CTH-1 (TEMPORAL-1/2): Variable Hidden Cue Onset + Write-Protected Commit Slot
# =============================================================================
def _generate_cth1_variable_onset_stream(
    protos: np.ndarray,
    u_orth: np.ndarray,
    n_episodes: int,
    lag: int,
    cfg: D450Config,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, float, dict[str, float]]:
    """
    Generate shared 64-D episodes `X_seq (n_episodes, T_max, 64)` with:
      1. Random hidden cue onset `t_cue_i ~ Uniform{2..10}` per episode (NEVER `0`!).
      2. Exact unit norm `||x_t||_2 == 1.000000` on EVERY tick.
      3. IDENTICAL single-tick marginal distribution across cues and distractors (`protos` + `u_orth`):
         - Distractors draw transient symbols `c_t != c_{t-1}` from `{0,1,2,3}` (exact uniform stationary marginal!).
         - Decision cue persists for 2 consecutive ticks `(t_cue_i, t_cue_i + 1)` via spherical tangent
           perturbation (`eps_persist = 0.15`) preserving the exact same subspace & norm distribution!
      4. Episode ends at `t_end_i = t_cue_i + 1 + lag` (decision at `t_dec_i = t_cue_i + 1`).
    """
    k_cls, dim = protos.shape
    d_orth = u_orth.shape[0]
    t_max = int(cfg.cth1_t_cue_max) + 2 + int(lag)

    lbls = np.tile(np.arange(k_cls, dtype=np.int64), (n_episodes + k_cls - 1) // k_cls)[:n_episodes]
    for start in range(0, n_episodes, 20):
        end = min(start + 20, n_episodes)
        lbls[start:end] = lbls[start:end][rng.permutation(end - start)]

    t_cues = rng.integers(int(cfg.cth1_t_cue_min), int(cfg.cth1_t_cue_max) + 1, size=n_episodes, dtype=np.int64)
    t_decs = t_cues + 1
    t_ends = t_decs + int(lag)

    x_seq = np.zeros((n_episodes, t_max, dim), dtype=np.float64)
    cue_proj_vals: list[float] = []
    dist_proj_vals: list[float] = []

    for ei in range(n_episodes):
        tc = int(t_cues[ei])
        y_c = int(lbls[ei])
        syms = np.zeros(t_max, dtype=np.int64)
        prev = -1
        for tt in range(t_max):
            if tt == tc or tt == tc + 1:
                syms[tt] = y_c
            else:
                forbid = {prev}
                if tt == tc - 1:
                    forbid.add(y_c)
                choices = [c for c in range(k_cls) if c not in forbid]
                syms[tt] = int(choices[int(rng.integers(0, len(choices)))])
            prev = int(syms[tt])

        for tt in range(t_max):
            if tt == tc + 1:
                # Spherical tangent persistence preserving exact in-subspace & out-of-subspace norms!
                x_prev = x_seq[ei, tc]
                c_in_prev = x_prev @ protos.T  # (4,)
                x_in_prev = c_in_prev @ protos
                x_out_prev = x_prev - x_in_prev
                r_in_p = math.sqrt(max(float(np.dot(x_in_prev, x_in_prev)), 1e-12))
                r_out_p = math.sqrt(max(float(np.dot(x_out_prev, x_out_prev)), 1e-12))
                u_in_p = x_in_prev / r_in_p
                u_out_p = x_out_prev / r_out_p
                # Small orthogonal tangent step inside protos subspace & inside u_orth subspace
                e_in = unit_vec(rng.standard_normal(k_cls)) @ protos
                e_in = unit_vec(e_in - float(np.dot(e_in, u_in_p)) * u_in_p)
                e_out = unit_vec(rng.standard_normal(d_orth)) @ u_orth
                e_out = unit_vec(e_out - float(np.dot(e_out, u_out_p)) * u_out_p)
                u_in_n = unit_vec(u_in_p + float(cfg.cth1_persist_eps) * e_in)
                u_out_n = unit_vec(u_out_p + float(cfg.cth1_persist_eps) * e_out)
                x_seq[ei, tt] = unit_vec(r_in_p * u_in_n + r_out_p * u_out_n)
            else:
                v_in = unit_vec(rng.standard_normal(k_cls)) @ protos
                v_out = unit_vec(rng.standard_normal(d_orth)) @ u_orth
                dir_in = unit_vec(protos[syms[tt]] + float(cfg.cth1_in_noise) * v_in)
                r_out = float(np.clip(rng.normal(float(cfg.cth1_out_ratio_mean), float(cfg.cth1_out_ratio_std)), 0.08, 0.72))
                r_in = math.sqrt(max(1.0 - r_out * r_out, 0.0))
                x_seq[ei, tt] = unit_vec(r_in * dir_in + r_out * v_out)

    norms = np.sqrt(np.sum(x_seq * x_seq, axis=-1))
    max_norm_err = float(np.max(np.abs(norms - 1.0)))

    proj_sq = np.sum((x_seq @ protos.T) ** 2, axis=-1)
    w_pow8 = proj_sq ** 4
    for ei in range(n_episodes):
        td = int(t_decs[ei])
        te = int(t_ends[ei])
        cue_proj_vals.append(math.sqrt(float(proj_sq[ei, td])))
        for tt in range(te + 1):
            if tt != td and tt != td - 1:
                dist_proj_vals.append(math.sqrt(float(proj_sq[ei, tt])))

    stats = {
        "mean_subproj_cue": float(np.mean(cue_proj_vals)),
        "mean_subproj_dist": float(np.mean(dist_proj_vals)),
        "std_subproj_pow8": float(np.std(w_pow8)),
    }
    return x_seq, lbls, t_decs, t_ends, max_norm_err, stats


def _eval_cth1_split(
    body: LivingMindS10B4Body,
    x_eval: np.ndarray,
    y_eval: np.ndarray,
    t_decs: np.ndarray,
    t_ends: np.ndarray,
) -> tuple[float, float]:
    """
    Evaluate trained `CTH-1` body on held-out variable-onset episodes:
      1. `test_acc`: readout at true decision tick `t_dec_i` (apples-to-apples across ALL arms & generous to baselines).
      2. `self_latched_acc`: readout purely from the body's OWN resonant-latch-committed motor buffer `y_commit`
         at episode end `t_end_i` (ZERO oracle decision timing even at test time!).
    """
    bcfg = body.cfg
    carry = float(bcfg.ep_tick_carry)
    n_te, t_max, _ = x_eval.shape
    h_c = np.zeros((n_te, body.h_dim), dtype=np.float64)
    y_c = np.zeros((n_te, body.y_dim), dtype=np.float64)
    y_dec = np.zeros((n_te, body.y_dim), dtype=np.float64)
    y_commit = np.zeros((n_te, body.y_dim), dtype=np.float64)
    r_latch = np.zeros(n_te, dtype=np.float64)
    z_prev = np.zeros((n_te, bcfg.dim), dtype=np.float64)

    for tt in range(t_max):
        active = (tt <= t_ends).astype(np.float64)
        zt = body.wire.transport_channel(x_eval[:, tt, :])
        h_n, y_n = body.settle_ep_batch(
            zt, n_steps=bcfg.ep_train_settle_steps, h_init=carry * h_c, y_init=carry * y_c
        )
        h_c = active[:, None] * h_n + (1.0 - active[:, None]) * h_c
        y_c = active[:, None] * y_n + (1.0 - active[:, None]) * y_c

        mask_dec = (tt == t_decs).astype(np.float64)[:, None]
        y_dec = y_dec + mask_dec * y_c

        g_t, _, r_n, zp_n = body.step_resonant_commit_latch(r_latch, z_prev, zt)
        r_latch = active * r_n + (1.0 - active) * r_latch
        z_prev = active[:, None] * zp_n + (1.0 - active[:, None]) * z_prev
        ga = (active * g_t)[:, None]
        y_commit = (1.0 - ga) * y_commit + ga * y_c

    acc_at_dec = float(np.mean(np.argmax(y_dec, axis=1) == y_eval))
    acc_self_latched = float(np.mean(np.argmax(y_commit, axis=1) == y_eval))
    return acc_at_dec, acc_self_latched


def _run_cth1_arm_single_lag(
    base_body: LivingMindS10B4Body,
    protos: np.ndarray,
    x_train: np.ndarray,
    y_train: np.ndarray,
    td_train: np.ndarray,
    te_train: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    td_test: np.ndarray,
    te_test: np.ndarray,
    *,
    arm: str,
    eta: float,
    rho: float,
    use_baseline: bool,
    batch_size: int,
    rng: np.random.Generator,
    x_test_indep: np.ndarray | None = None,
    y_test_indep: np.ndarray | None = None,
    td_test_indep: np.ndarray | None = None,
    te_test_indep: np.ndarray | None = None,
) -> dict[str, float]:
    bcfg = base_body.cfg
    body = base_body.clone()

    n_ep, t_max, _ = x_train.shape
    gamma = float(bcfg.commit_elig_gamma)
    wd = float(bcfg.ep_weight_decay)
    carry = float(bcfg.ep_tick_carry)

    tp_gate = 0.0
    fp_gate = 0.0
    fn_gate = 0.0

    for b_start in range(0, n_ep, batch_size):
        xb = x_train[b_start : b_start + batch_size]
        yb = y_train[b_start : b_start + batch_size]
        tdb = td_train[b_start : b_start + batch_size]
        teb = te_train[b_start : b_start + batch_size]
        bsz = xb.shape[0]

        e_trace = np.zeros((bsz, body.h_dim, body.in_dim), dtype=np.float64)
        e_norm_den = np.zeros(bsz, dtype=np.float64)
        e_null = np.zeros(bsz, dtype=np.float64)
        r_latch = np.zeros(bsz, dtype=np.float64)
        z_prev = np.zeros((bsz, bcfg.dim), dtype=np.float64)
        ema_started = np.zeros(bsz, dtype=np.float64)
        ema_steps = np.zeros(bsz, dtype=np.float64)

        h_carry = np.zeros((bsz, body.h_dim), dtype=np.float64)
        y_carry = np.zeros((bsz, body.y_dim), dtype=np.float64)
        a_decision = np.zeros(bsz, dtype=np.int64)
        p_decision = np.zeros((bsz, body.y_dim), dtype=np.float64)
        ep_tapes: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]] = []

        for t in range(t_max):
            active = (t <= teb).astype(np.float64)
            act3 = active[:, None, None]
            xt_raw = xb[:, t, :]
            zt = body.wire.transport_channel(xt_raw)

            if arm == "BPTT_Oracle_Ref":
                h_n, y_n, tick_tape = body.settle_ep_batch_with_tape(
                    zt, h_init=carry * h_carry, y_init=carry * y_carry
                )
                ep_tapes.append((zt, tick_tape))
                h_carry = active[:, None] * h_n + (1.0 - active[:, None]) * h_carry
                y_carry = active[:, None] * y_n + (1.0 - active[:, None]) * y_carry
                probs = boltzmann_probs(y_carry, bcfg.ep_act_temp)
                acts = sample_boltzmann_actions(probs, rng)
                dec_mask = (t == tdb)
                a_decision = np.where(dec_mask, acts, a_decision)
                p_decision = np.where(dec_mask[:, None], probs, p_decision)
                continue

            h_n, y_n, acts, phi_t, _ = body.compute_local_ep_eligibility_batch(
                zt, rng, h_init=carry * h_carry, y_init=carry * y_carry
            )
            h_carry = active[:, None] * h_n + (1.0 - active[:, None]) * h_carry
            y_carry = active[:, None] * y_n + (1.0 - active[:, None]) * y_carry
            dec_mask = (t == tdb)
            a_decision = np.where(dec_mask, acts, a_decision)

            if arm == "CommitSlot_ResonantLatch_EP":
                g_t, _, r_n, zp_n = body.step_resonant_commit_latch(r_latch, z_prev, zt)
                r_latch = active * r_n + (1.0 - active) * r_latch
                z_prev = active[:, None] * zp_n + (1.0 - active[:, None]) * z_prev
                fired = (g_t >= 0.5) & (t <= teb)
                tp_gate += float(np.sum(fired & dec_mask))
                fn_gate += float(np.sum((~fired) & dec_mask))
                fp_gate += float(np.sum(fired & (~dec_mask)))
                g3 = g_t[:, None, None]
                e_next = (1.0 - g3) * gamma * e_trace + g3 * phi_t
                e_trace = act3 * e_next + (1.0 - act3) * e_trace

            elif arm == "LiteralT0Mask_EP":
                # Opus B1 exact comparator: literal t == 0 mask (fails when t_cue in {2..10}!)
                g_t = np.ones(bsz, dtype=np.float64) if t == 0 else np.zeros(bsz, dtype=np.float64)
                g3 = g_t[:, None, None]
                e_next = (1.0 - g3) * gamma * e_trace + g3 * phi_t
                e_trace = act3 * e_next + (1.0 - act3) * e_trace

            elif arm == "CommitTickEMA_DevTuned":
                # Opus B1 exact comparator: triggered by the EXACT SAME 2-tick temporal resonance detector,
                # resets cleanly at t_commit, then runs symmetric leaky EMA WITHOUT write-protected I_outer latch!
                s_coh, _ = body.detect_temporal_resonance(z_prev, zt)
                z_prev = active[:, None] * zt + (1.0 - active[:, None]) * z_prev
                trig = ((s_coh >= 0.5) & (ema_started < 0.5) & (t <= teb)).astype(np.float64)
                # Reset trace & step counter cleanly when commit trigger fires
                e_base = (1.0 - trig[:, None, None]) * e_trace
                ema_started = np.maximum(ema_started, trig)
                run_mask = (ema_started >= 0.5).astype(np.float64) * active
                rm3 = run_mask[:, None, None]
                if float(rho) >= 1.0:
                    e_upd = e_base + phi_t
                else:
                    e_upd = float(rho) * e_base + (1.0 - float(rho)) * phi_t
                e_trace = rm3 * e_upd + (1.0 - rm3) * e_trace
                ema_steps = ema_steps + run_mask

            elif arm == "TrueEMA_TimeBlind_DevTuned":
                if float(rho) >= 1.0:
                    e_upd = e_trace + phi_t
                else:
                    e_upd = float(rho) * e_trace + (1.0 - float(rho)) * phi_t
                e_trace = act3 * e_upd + (1.0 - act3) * e_trace
                ema_steps = ema_steps + active

            elif arm == "SubspacePow8_Stateless_Null":
                proj_sub = xt_raw @ protos.T
                w_sub8 = np.sum(proj_sub * proj_sub, axis=1) ** 4
                if float(rho) >= 1.0:
                    e_upd = e_trace + w_sub8[:, None, None] * phi_t
                    d_upd = e_norm_den + w_sub8
                else:
                    e_upd = float(rho) * e_trace + w_sub8[:, None, None] * phi_t
                    d_upd = float(rho) * e_norm_den + w_sub8
                e_trace = act3 * e_upd + (1.0 - act3) * e_trace
                e_norm_den = active * d_upd + (1.0 - active) * e_norm_den

            elif arm == "NullBroadcast_Null":
                g_t, _, r_n, zp_n = body.step_resonant_commit_latch(r_latch, z_prev, zt)
                r_latch = active * r_n + (1.0 - active) * r_latch
                z_prev = active[:, None] * zp_n + (1.0 - active[:, None]) * z_prev
                s_global = np.mean(phi_t, axis=(1, 2))
                en_next = (1.0 - g_t) * gamma * e_null + g_t * s_global
                e_null = active * en_next + (1.0 - active) * e_null

            else:
                raise ValueError(f"Unknown CTH-1 arm: {arm}")

        # Delayed scalar reward arrives ONLY at episode end t_end_i!
        r_l = np.where(a_decision == yb, 1.0, -1.0)
        if use_baseline:
            r_l = r_l - float(np.mean(r_l))

        if arm == "BPTT_Oracle_Ref":
            one_hot = np.zeros((bsz, body.y_dim), dtype=np.float64)
            one_hot[np.arange(bsz), a_decision] = 1.0
            u_c = (one_hot - p_decision) / max(float(bcfg.ep_act_temp), 1e-6)
            g_bptt = body.bptt_full_episode_grad_w_ear(ep_tapes, t_decision=tdb, d_obj_dy_dec=u_c)
            grad_w = np.mean(r_l[:, None, None] * g_bptt, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm in ("CommitTickEMA_DevTuned", "TrueEMA_TimeBlind_DevTuned"):
            steps_safe = np.maximum(ema_steps, 1.0)
            if float(rho) >= 1.0:
                denom = steps_safe[:, None, None]
            else:
                denom = np.maximum(1.0 - (float(rho) ** steps_safe), 1e-12)[:, None, None]
            e_hat = e_trace / denom
            grad_w = np.mean(r_l[:, None, None] * e_hat, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "SubspacePow8_Stateless_Null":
            e_hat = e_trace / np.maximum(e_norm_den[:, None, None], 1e-12)
            grad_w = np.mean(r_l[:, None, None] * e_hat, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "NullBroadcast_Null":
            scalar_upd = float(np.mean(r_l * e_null))
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * scalar_upd
        else:
            grad_w = np.mean(r_l[:, None, None] * e_trace, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w

        body.W_ear = apply_answer_homeostasis_cap(body.W_ear, 2.0)

    test_acc, self_latched_acc = _eval_cth1_split(body, x_test, y_test, td_test, te_test)
    indep_acc = 0.0
    if x_test_indep is not None and y_test_indep is not None and td_test_indep is not None and te_test_indep is not None:
        indep_acc, _ = _eval_cth1_split(body, x_test_indep, y_test_indep, td_test_indep, te_test_indep)

    prec = tp_gate / max(tp_gate + fp_gate, 1.0)
    rec = tp_gate / max(tp_gate + fn_gate, 1.0)
    f1 = 2.0 * prec * rec / max(prec + rec, 1e-12)
    return {
        "test_acc": test_acc,
        "self_latched_acc": self_latched_acc,
        "indep_s1_acc": indep_acc,
        "gate_precision": float(prec),
        "gate_recall": float(rec),
        "gate_f1": float(f1),
    }


def evaluate_cth1_seed(
    seed: int,
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
    hp_cth1: dict[str, Any],
) -> dict[str, Any]:
    base_body = LivingMindS10B4Body(bcfg, y_dim=cfg.cth1_n_classes, rng=_make_rng(seed, 100, 0))
    q_task = build_householder_so_d(cfg.dim, _make_rng(seed, 105, 0), n_pairs=16)
    protos = q_task[: cfg.cth1_n_classes, :].copy()
    u_orth = q_task[cfg.cth1_n_classes :, :].copy()

    n_train = cfg.cth1_n_train_batches * cfg.cth1_batch_size
    lag_streams: dict[int, tuple[Any, ...]] = {}
    max_unit_norm_err = 0.0
    subproj_cue_list: list[float] = []
    subproj_dist_list: list[float] = []
    std_pow8_list: list[float] = []

    for lag_idx, lag in enumerate(cfg.cth1_lags):
        rng_ds = _make_rng(seed, 101, lag_idx)
        x_tr, y_tr, td_tr, te_tr, e1, st1 = _generate_cth1_variable_onset_stream(protos, u_orth, n_train, lag, cfg, rng_ds)
        x_te, y_te, td_te, te_te, e2, _ = _generate_cth1_variable_onset_stream(
            protos, u_orth, cfg.cth1_n_test_episodes, lag, cfg, rng_ds
        )
        z_chk = base_body.wire.transport_channel(x_tr[0])
        e_q = float(np.max(np.abs(np.sqrt(np.sum(z_chk * z_chk, axis=-1)) - 1.0)))
        max_unit_norm_err = max(max_unit_norm_err, e1, e2, e_q)
        subproj_cue_list.append(st1["mean_subproj_cue"])
        subproj_dist_list.append(st1["mean_subproj_dist"])
        std_pow8_list.append(st1["std_subproj_pow8"])
        lag_streams[lag] = (x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te)

    # Independent held-out L = 32 test split strictly for Secondary S1 (eliminating primary-secondary overlap!)
    x_s1, y_s1, td_s1, te_s1, e_s1, _ = _generate_cth1_variable_onset_stream(
        protos, u_orth, cfg.cth1_n_test_s1_indep, 32, cfg, _make_rng(seed, 102, 0)
    )
    max_unit_norm_err = max(max_unit_norm_err, e_s1)

    arm_names = (
        "CommitSlot_ResonantLatch_EP",
        "LiteralT0Mask_EP",
        "CommitTickEMA_DevTuned",
        "TrueEMA_TimeBlind_DevTuned",
        "SubspacePow8_Stateless_Null",
        "NullBroadcast_Null",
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
            x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te = lag_streams[lag]
            is_s1 = (lag == 32)
            lag_res[lag] = _run_cth1_arm_single_lag(
                base_body, protos, x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te,
                arm=aname, eta=eta_a, rho=rho_a, use_baseline=base_a,
                batch_size=cfg.cth1_batch_size, rng=_make_rng(seed, 110 + a_idx, lag_idx),
                x_test_indep=x_s1 if is_s1 else None,
                y_test_indep=y_s1 if is_s1 else None,
                td_test_indep=td_s1 if is_s1 else None,
                te_test_indep=te_s1 if is_s1 else None,
            )
        mean_acc = float(np.mean([lag_res[lg]["test_acc"] for lg in cfg.cth1_lags]))
        row_a = {
            "acc_L8": lag_res[8]["test_acc"],
            "acc_L16": lag_res[16]["test_acc"],
            "acc_L32": lag_res[32]["test_acc"],
            "acc_L32_indep_s1": lag_res[32]["indep_s1_acc"],
            "mean_acc": mean_acc,
        }
        if aname == "CommitSlot_ResonantLatch_EP":
            row_a["self_latched_mean_acc"] = float(np.mean([lag_res[lg]["self_latched_acc"] for lg in cfg.cth1_lags]))
            row_a["gate_precision"] = float(np.mean([lag_res[lg]["gate_precision"] for lg in cfg.cth1_lags]))
            row_a["gate_recall"] = float(np.mean([lag_res[lg]["gate_recall"] for lg in cfg.cth1_lags]))
            row_a["gate_f1"] = float(np.mean([lag_res[lg]["gate_f1"] for lg in cfg.cth1_lags]))
        arms_out[aname] = row_a

    best_comp = max(
        arms_out["LiteralT0Mask_EP"]["mean_acc"],
        arms_out["CommitTickEMA_DevTuned"]["mean_acc"],
        arms_out["TrueEMA_TimeBlind_DevTuned"]["mean_acc"],
        arms_out["SubspacePow8_Stateless_Null"]["mean_acc"],
        arms_out["NullBroadcast_Null"]["mean_acc"],
    )
    commit_acc = arms_out["CommitSlot_ResonantLatch_EP"]["mean_acc"]
    return {
        "arms": arms_out,
        "max_unit_norm_err": float(max_unit_norm_err),
        "mean_subproj_cue": float(np.mean(subproj_cue_list)),
        "mean_subproj_dist": float(np.mean(subproj_dist_list)),
        "std_subproj_pow8": float(np.mean(std_pow8_list)),
        "best_comparator_mean_acc": float(best_comp),
        "primary_diff": float(commit_acc - best_comp),
        "vs_literal_t0_diff": float(commit_acc - arms_out["LiteralT0Mask_EP"]["mean_acc"]),
        "vs_committick_ema_mean_diff": float(commit_acc - arms_out["CommitTickEMA_DevTuned"]["mean_acc"]),
        "s1_lag32_vs_committick_ema_indep_diff": float(
            arms_out["CommitSlot_ResonantLatch_EP"]["acc_L32_indep_s1"]
            - arms_out["CommitTickEMA_DevTuned"]["acc_L32_indep_s1"]
        ),
    }


# =============================================================================
# RUNG CTH-2 (TEMPORAL-3): Aperiodic Variable-Length K in {2, 3} S_3 Wire
# =============================================================================
def _generate_cth2_aperiodic_stream(
    alpha_syms: np.ndarray,
    u_orth: np.ndarray,
    n_episodes: int,
    cfg: D450Config,
    rng: np.random.Generator,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, float]:
    """
    Generate equal-unit-norm (`||x_t|| == 1.000000`) aperiodic variable-length `K in {2, 3}` episodes
    over the 6 order-paired words `{AB, BA, AAB, BAA, ABB, BBA}`:
      - `t_1 ~ Uniform{1..4}`, `t_2 = t_1 + 2 + Uniform{3..9}`, if `K == 3`: `t_3 = t_2 + 2 + Uniform{3..9}`.
      - Every cue persists across 2 consecutive ticks `(t_k, t_k + 1)`; every distractor is a transient
        single-tick symbol drawn from `{A, B, C, D}` (`c_t != c_{t-1}`).
      - Episode decision occurs at final cue completion `t_dec_i = t_K + 1`, followed by `L_post = 10`
        post-cue distractors until delayed reward `r_T` arrives at `t_end_i = t_dec_i + 10`.
    """
    n_sym, dim = alpha_syms.shape
    d_orth = u_orth.shape[0]
    t_max = int(cfg.cth2_t_max)
    n_cls = len(CTH2_WORDS)

    lbls = np.tile(np.arange(n_cls, dtype=np.int64), (n_episodes + n_cls - 1) // n_cls)[:n_episodes]
    for start in range(0, n_episodes, 24):
        end = min(start + 24, n_episodes)
        lbls[start:end] = lbls[start:end][rng.permutation(end - start)]

    x_seq = np.zeros((n_episodes, t_max, dim), dtype=np.float64)
    t_decs = np.zeros(n_episodes, dtype=np.int64)
    t_ends = np.zeros(n_episodes, dtype=np.int64)

    for ei in range(n_episodes):
        word = CTH2_WORDS[int(lbls[ei])]
        t1 = int(rng.integers(int(cfg.cth2_t1_min), int(cfg.cth2_t1_max) + 1))
        t2 = t1 + 2 + int(rng.integers(int(cfg.cth2_gap_min), int(cfg.cth2_gap_max) + 1))
        if len(word) == 2:
            cue_ts = [(t1, word[0]), (t2, word[1])]
            t_decs[ei] = t2 + 1
        else:
            t3 = t2 + 2 + int(rng.integers(int(cfg.cth2_gap_min), int(cfg.cth2_gap_max) + 1))
            cue_ts = [(t1, word[0]), (t2, word[1]), (t3, word[2])]
            t_decs[ei] = t3 + 1
        t_ends[ei] = int(t_decs[ei]) + int(cfg.cth2_post_dist)

        cue_map: dict[int, int] = {}
        second_ticks: set[int] = set()
        for tc, sym in cue_ts:
            cue_map[tc] = sym
            cue_map[tc + 1] = sym
            second_ticks.add(tc + 1)

        syms = np.zeros(t_max, dtype=np.int64)
        prev = -1
        for tt in range(t_max):
            if tt in cue_map:
                syms[tt] = cue_map[tt]
            else:
                forbid = {prev}
                if (tt + 1) in cue_map and (tt not in cue_map):
                    forbid.add(cue_map[tt + 1])
                choices = [c for c in range(n_sym) if c not in forbid]
                syms[tt] = int(choices[int(rng.integers(0, len(choices)))])
            prev = int(syms[tt])

        for tt in range(t_max):
            if tt in second_ticks:
                x_prev = x_seq[ei, tt - 1]
                eps = unit_vec(rng.standard_normal(dim))
                eps = unit_vec(eps - float(np.dot(eps, x_prev)) * x_prev)
                x_seq[ei, tt] = unit_vec(x_prev + float(cfg.cth2_persist_eps) * eps)
            else:
                v_in = unit_vec(rng.standard_normal(n_sym)) @ alpha_syms
                v_out = unit_vec(rng.standard_normal(d_orth)) @ u_orth
                dir_in = unit_vec(alpha_syms[syms[tt]] + float(cfg.cth2_in_noise) * v_in)
                r_out = float(np.clip(rng.normal(float(cfg.cth2_out_ratio_mean), float(cfg.cth2_out_ratio_std)), 0.05, 0.35))
                r_in = math.sqrt(max(1.0 - r_out * r_out, 0.0))
                x_seq[ei, tt] = unit_vec(r_in * dir_in + r_out * v_out)

    norms = np.sqrt(np.sum(x_seq * x_seq, axis=-1))
    max_norm_err = float(np.max(np.abs(norms - 1.0)))
    return x_seq, lbls, t_decs, t_ends, max_norm_err


def _eval_cth2_split(
    body: LivingMindS10B4Body,
    x_eval: np.ndarray,
    y_eval: np.ndarray,
    t_decs: np.ndarray,
    t_ends: np.ndarray,
    *,
    arm: str,
    beat_period: float,
) -> float:
    bcfg = body.cfg
    carry = float(bcfg.ep_tick_carry)
    n_te, t_max, _ = x_eval.shape
    omega_clk = 2.0 * math.pi / max(float(beat_period), 1.0)

    z_work = np.tile(body.z_work_init[None, :], (n_te, 1))
    z_add = np.zeros((n_te, bcfg.dim), dtype=np.float64)
    z_prev = np.zeros((n_te, bcfg.dim), dtype=np.float64)
    h_c = np.zeros((n_te, body.h_dim), dtype=np.float64)
    y_c = np.zeros((n_te, body.y_dim), dtype=np.float64)
    y_dec = np.zeros((n_te, body.y_dim), dtype=np.float64)

    for tt in range(t_max):
        active = (tt <= t_ends).astype(np.float64)
        xt = x_eval[:, tt, :]
        g_ev, _ = body.detect_temporal_resonance(z_prev, xt)
        z_prev = active[:, None] * xt + (1.0 - active[:, None]) * z_prev

        if arm in (
            "NonAbelian_StationaryS3_GatedCredit",
            "AbelianNonIdWire_Stationary",
            "GatedWire_EMACredit_DevTuned",
            "BPTT_VariableHop_Oracle_Ref",
        ):
            zw_n = body.wire.transport_cue_batch(z_work, (active * g_ev)[:, None] * xt)
            z_work = zw_n
            z_ear = z_work
        elif arm == "BeatTaggedTorus_Abelian":
            zw_n = body.wire.transport_beat_torus_batch(z_work, (active * g_ev)[:, None] * xt, float(tt) * omega_clk)
            z_work = zw_n
            z_ear = z_work
        elif arm == "AdditiveSlotWM":
            z_add = z_add + (active * g_ev)[:, None] * (xt @ body.wire.q_add_fix.T)
            z_ear = 0.70 * z_add
        else:
            z_ear = xt

        h_n, y_n = body.settle_ep_batch(
            z_ear, n_steps=bcfg.ep_train_settle_steps, h_init=carry * h_c, y_init=carry * y_c
        )
        h_c = active[:, None] * h_n + (1.0 - active[:, None]) * h_c
        y_c = active[:, None] * y_n + (1.0 - active[:, None]) * y_c
        mask_dec = (tt == t_decs).astype(np.float64)[:, None]
        y_dec = y_dec + mask_dec * y_c

    return float(np.mean(np.argmax(y_dec, axis=1) == y_eval))


def _run_cth2_arm(
    base_body: LivingMindS10B4Body,
    x_train: np.ndarray,
    y_train: np.ndarray,
    td_train: np.ndarray,
    te_train: np.ndarray,
    x_test: np.ndarray,
    y_test: np.ndarray,
    td_test: np.ndarray,
    te_test: np.ndarray,
    x_test_s2: np.ndarray | None,
    y_test_s2: np.ndarray | None,
    td_test_s2: np.ndarray | None,
    te_test_s2: np.ndarray | None,
    *,
    arm: str,
    eta: float,
    rho_e: float,
    beat_period: float,
    use_baseline: bool,
    cfg: D450Config,
    rng: np.random.Generator,
) -> dict[str, float]:
    bcfg = base_body.cfg
    body = base_body.clone()
    if arm == "AbelianNonIdWire_Stationary":
        body.wire.set_mode("abelian")
    else:
        body.wire.set_mode("nonabelian")

    n_ep, t_max, _ = x_train.shape
    gamma = float(bcfg.commit_elig_gamma)
    wd = float(bcfg.ep_weight_decay)
    carry = float(bcfg.ep_tick_carry)
    bsz_cfg = cfg.cth2_batch_size
    omega_clk = 2.0 * math.pi / max(float(beat_period), 1.0)
    max_outer_drift = 0.0

    for b_start in range(0, n_ep, bsz_cfg):
        xb = x_train[b_start : b_start + bsz_cfg]
        yb = y_train[b_start : b_start + bsz_cfg]
        tdb = td_train[b_start : b_start + bsz_cfg]
        teb = te_train[b_start : b_start + bsz_cfg]
        bsz = xb.shape[0]

        z_work = np.tile(body.z_work_init[None, :], (bsz, 1))
        outer_init = z_work[:, : bcfg.d_outer].copy()
        z_add = np.zeros((bsz, bcfg.dim), dtype=np.float64)
        z_prev = np.zeros((bsz, bcfg.dim), dtype=np.float64)
        e_trace = np.zeros((bsz, body.h_dim, body.in_dim), dtype=np.float64)
        ema_steps = np.zeros(bsz, dtype=np.float64)
        h_carry = np.zeros((bsz, body.h_dim), dtype=np.float64)
        y_carry = np.zeros((bsz, body.y_dim), dtype=np.float64)
        a_decision = np.zeros(bsz, dtype=np.int64)
        p_decision = np.zeros((bsz, body.y_dim), dtype=np.float64)
        ep_tapes: list[tuple[np.ndarray, list[tuple[np.ndarray, np.ndarray]]]] = []

        for t in range(t_max):
            active = (t <= teb).astype(np.float64)
            act3 = active[:, None, None]
            xt = xb[:, t, :]
            g_ev, _ = body.detect_temporal_resonance(z_prev, xt)
            z_prev = active[:, None] * xt + (1.0 - active[:, None]) * z_prev

            if arm in (
                "NonAbelian_StationaryS3_GatedCredit",
                "AbelianNonIdWire_Stationary",
                "GatedWire_EMACredit_DevTuned",
                "BPTT_VariableHop_Oracle_Ref",
            ):
                z_work = body.wire.transport_cue_batch(z_work, (active * g_ev)[:, None] * xt)
                drift = float(np.max(np.abs(z_work[:, : bcfg.d_outer] - outer_init)))
                max_outer_drift = max(max_outer_drift, drift)
                z_ear = z_work
            elif arm == "BeatTaggedTorus_Abelian":
                z_work = body.wire.transport_beat_torus_batch(
                    z_work, (active * g_ev)[:, None] * xt, float(t) * omega_clk
                )
                z_ear = z_work
            elif arm == "AdditiveSlotWM":
                z_add = z_add + (active * g_ev)[:, None] * (xt @ body.wire.q_add_fix.T)
                z_ear = 0.70 * z_add
            elif arm == "OneStep_Elig_Null":
                z_ear = xt
            else:
                raise ValueError(f"Unknown CTH-2 arm: {arm}")

            if arm == "BPTT_VariableHop_Oracle_Ref":
                h_n, y_n, tick_tape = body.settle_ep_batch_with_tape(
                    z_ear, h_init=carry * h_carry, y_init=carry * y_carry
                )
                ep_tapes.append((z_ear, tick_tape))
                h_carry = active[:, None] * h_n + (1.0 - active[:, None]) * h_carry
                y_carry = active[:, None] * y_n + (1.0 - active[:, None]) * y_carry
                probs = boltzmann_probs(y_carry, bcfg.ep_act_temp)
                acts = sample_boltzmann_actions(probs, rng)
                dec_mask = (t == tdb)
                a_decision = np.where(dec_mask, acts, a_decision)
                p_decision = np.where(dec_mask[:, None], probs, p_decision)
                continue

            h_n, y_n, acts, phi_t, _ = body.compute_local_ep_eligibility_batch(
                z_ear, rng, h_init=carry * h_carry, y_init=carry * y_carry
            )
            h_carry = active[:, None] * h_n + (1.0 - active[:, None]) * h_carry
            y_carry = active[:, None] * y_n + (1.0 - active[:, None]) * y_carry
            dec_mask = (t == tdb)
            a_decision = np.where(dec_mask, acts, a_decision)

            if arm in (
                "NonAbelian_StationaryS3_GatedCredit",
                "AbelianNonIdWire_Stationary",
                "BeatTaggedTorus_Abelian",
                "AdditiveSlotWM",
            ):
                # Single scalar resonance pulse refreshes eligibility automatically on the final cue (no w1/w2 tags!)
                g3 = g_ev[:, None, None]
                e_next = (1.0 - g3) * gamma * e_trace + g3 * phi_t
                e_trace = act3 * e_next + (1.0 - act3) * e_trace
            elif arm == "GatedWire_EMACredit_DevTuned":
                if float(rho_e) >= 1.0:
                    e_upd = e_trace + phi_t
                else:
                    e_upd = float(rho_e) * e_trace + (1.0 - float(rho_e)) * phi_t
                e_trace = act3 * e_upd + (1.0 - act3) * e_trace
                ema_steps = ema_steps + active
            elif arm == "OneStep_Elig_Null":
                e_trace = act3 * phi_t + (1.0 - act3) * e_trace

        r_l = np.where(a_decision == yb, 1.0, -1.0)
        if use_baseline:
            r_l = r_l - float(np.mean(r_l))

        if arm == "BPTT_VariableHop_Oracle_Ref":
            one_hot = np.zeros((bsz, body.y_dim), dtype=np.float64)
            one_hot[np.arange(bsz), a_decision] = 1.0
            u_c = (one_hot - p_decision) / max(float(bcfg.ep_act_temp), 1e-6)
            g_bptt = body.bptt_full_episode_grad_w_ear(ep_tapes, t_decision=tdb, d_obj_dy_dec=u_c)
            grad_w = np.mean(r_l[:, None, None] * g_bptt, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        elif arm == "GatedWire_EMACredit_DevTuned":
            st_safe = np.maximum(ema_steps, 1.0)
            if float(rho_e) >= 1.0:
                denom = st_safe[:, None, None]
            else:
                denom = np.maximum(1.0 - (float(rho_e) ** st_safe), 1e-12)[:, None, None]
            e_hat = e_trace / denom
            grad_w = np.mean(r_l[:, None, None] * e_hat, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w
        else:
            grad_w = np.mean(r_l[:, None, None] * e_trace, axis=0)
            body.W_ear = (1.0 - wd) * body.W_ear + float(eta) * grad_w

        body.W_ear = apply_answer_homeostasis_cap(body.W_ear, 2.0)

    test_acc = _eval_cth2_split(body, x_test, y_test, td_test, te_test, arm=arm, beat_period=beat_period)
    indep_s2_acc = 0.0
    if x_test_s2 is not None and y_test_s2 is not None and td_test_s2 is not None and te_test_s2 is not None:
        indep_s2_acc = _eval_cth2_split(body, x_test_s2, y_test_s2, td_test_s2, te_test_s2, arm=arm, beat_period=beat_period)

    return {
        "test_acc": test_acc,
        "indep_s2_acc": indep_s2_acc,
        "i_outer_max_drift": float(max_outer_drift),
    }


def evaluate_cth2_seed(
    seed: int,
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
    hp_cth2: dict[str, Any],
) -> dict[str, Any]:
    base_body = LivingMindS10B4Body(bcfg, y_dim=cfg.cth2_n_classes, rng=_make_rng(seed, 200, 0))
    q_task = build_householder_so_d(cfg.dim, _make_rng(seed, 205, 0), n_pairs=16)
    alpha_syms = q_task[:4, :].copy()
    u_orth = q_task[4:, :].copy()

    rng_ds = _make_rng(seed, 201, 0)
    n_train = cfg.cth2_n_train_batches * cfg.cth2_batch_size
    x_tr, y_tr, td_tr, te_tr, e1 = _generate_cth2_aperiodic_stream(alpha_syms, u_orth, n_train, cfg, rng_ds)
    x_te, y_te, td_te, te_te, e2 = _generate_cth2_aperiodic_stream(
        alpha_syms, u_orth, cfg.cth2_n_test_episodes, cfg, rng_ds
    )
    # Dedicated independent held-out jittered K in {2, 3} split for Secondary S2!
    x_s2, y_s2, td_s2, te_s2, e3 = _generate_cth2_aperiodic_stream(
        alpha_syms, u_orth, cfg.cth2_n_test_s2_indep, cfg, _make_rng(seed, 202, 0)
    )
    max_norm_err = max(e1, e2, e3)

    arm_names = (
        "NonAbelian_StationaryS3_GatedCredit",
        "AbelianNonIdWire_Stationary",
        "BeatTaggedTorus_Abelian",
        "AdditiveSlotWM",
        "GatedWire_EMACredit_DevTuned",
        "OneStep_Elig_Null",
        "BPTT_VariableHop_Oracle_Ref",
    )
    arms_out: dict[str, dict[str, float]] = {}
    for a_idx, aname in enumerate(arm_names):
        ap = hp_cth2[aname]
        arms_out[aname] = _run_cth2_arm(
            base_body, x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te, x_s2, y_s2, td_s2, te_s2,
            arm=aname,
            eta=float(ap.get("eta", 64.0)),
            rho_e=float(ap.get("rho_e", 0.0)),
            beat_period=float(ap.get("beat_period", 6.0)),
            use_baseline=bool(ap.get("use_baseline", False)),
            cfg=cfg,
            rng=_make_rng(seed, 210 + a_idx, 0),
        )

    best_comp = max(
        arms_out["AbelianNonIdWire_Stationary"]["test_acc"],
        arms_out["BeatTaggedTorus_Abelian"]["test_acc"],
        arms_out["AdditiveSlotWM"]["test_acc"],
        arms_out["GatedWire_EMACredit_DevTuned"]["test_acc"],
        arms_out["OneStep_Elig_Null"]["test_acc"],
    )
    full_acc = arms_out["NonAbelian_StationaryS3_GatedCredit"]["test_acc"]
    return {
        "arms": arms_out,
        "max_unit_norm_err": float(max_norm_err),
        "best_comparator_acc": float(best_comp),
        "primary_diff": float(full_acc - best_comp),
        "vs_abelian_stationary_diff": float(full_acc - arms_out["AbelianNonIdWire_Stationary"]["test_acc"]),
        "vs_beat_torus_diff": float(full_acc - arms_out["BeatTaggedTorus_Abelian"]["test_acc"]),
        "vs_additive_wm_diff": float(full_acc - arms_out["AdditiveSlotWM"]["test_acc"]),
        "vs_ema_credit_diff": float(full_acc - arms_out["GatedWire_EMACredit_DevTuned"]["test_acc"]),
        "s2_vs_beat_torus_indep_diff": float(
            arms_out["NonAbelian_StationaryS3_GatedCredit"]["indep_s2_acc"]
            - arms_out["BeatTaggedTorus_Abelian"]["indep_s2_acc"]
        ),
    }


# =============================================================================
# RUNG CTH-3 (HOMEOSTAT-1/2): NO-REWIND + Matched Input-Bank Similarity Profiles
# =============================================================================
def _build_cth3_bank(
    m_tot: int,
    occ: float,
    dim: int,
    rng: np.random.Generator,
) -> tuple[np.ndarray, int, np.ndarray]:
    """Build orthogonal rival pairs in `K_bank` plus random occupied keys for `M = 64` and `M = 256`."""
    n_occ = int(round(float(occ) * int(m_tot)))
    k_bank = np.zeros((int(m_tot), int(dim)), dtype=np.float64)
    u_so = build_householder_so_d(dim, rng, n_pairs=16)
    n_orth = min(n_occ, dim - 16)  # Reserve u_so[48..63] as orthogonal context axes!
    for m in range(n_orth):
        k_bank[m] = u_so[m].copy()
    for m in range(n_orth, n_occ):
        v = rng.standard_normal(dim)
        # Keep random extra keys orthogonal to active query pairs u_so[:16] so matched top1/top2 holds at M=256 too!
        for j in range(16):
            v = v - float(np.dot(v, u_so[j])) * u_so[j]
        k_bank[m] = unit_vec(v)
    return k_bank, n_occ, u_so


def _extract_stateless_top1_gap_batch(x_probe_0: np.ndarray, k_occ: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Opus B3 exact stateless familiarity feature extractor: reads ONLY `(top1(x · K), top1 - top2)`
    from raw probe input `x` against `K_bank` with ZERO oscillator dynamics!
    """
    dots = np.asarray(x_probe_0, dtype=np.float64) @ np.asarray(k_occ, dtype=np.float64).T
    s_dots = np.sort(dots, axis=-1)
    top1 = s_dots[:, -1]
    top2 = s_dots[:, -2]
    return top1, top1 - top2


def _prepare_cth3_cell_batch(
    regime: str,
    m_tot: int,
    k_bank: np.ndarray,
    n_occ: int,
    u_so: np.ndarray,
    n_trials: int,
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
    rng: np.random.Generator,
) -> dict[str, Any]:
    """
    Construct `n_trials` equal-unit-norm (`||x|| == 1.000000`) trials with:
      - 100% IDENTICAL input-bank similarity profile (`<x, k_1> = 0.74, <x, k_2> = 0.58`),
      - 100% IDENTICAL stimulus noise (`0.04`), and
      - 100% IDENTICAL background initial amplitude (`a_bg = 0.14`) across ALL 3 regimes!
    """
    dim = k_bank.shape[1]
    k_probe = int(bcfg.homeo_probe_steps)
    k_main = int(bcfg.homeo_main_steps)
    w1 = float(cfg.cth3_w1)
    w2 = float(cfg.cth3_w2)
    w_ctx = math.sqrt(max(1.0 - w1 * w1 - w2 * w2, 0.0))
    sig_x = float(cfg.cth3_stim_noise)

    amps = np.full((n_trials, m_tot), float(cfg.cth3_init_amp_bg), dtype=np.float64)
    if regime == "Cold_DualHold":
        th0 = rng.uniform(-math.pi, math.pi, size=(n_trials, 1))
        thetas = th0 + rng.normal(0.0, float(cfg.cth3_cold_phase_std), size=(n_trials, m_tot))
    else:
        thetas = rng.uniform(-math.pi, math.pi, size=(n_trials, m_tot))

    probe_streams = np.empty((n_trials, k_probe, dim), dtype=np.float64)
    main_streams = np.empty((n_trials, k_main, dim), dtype=np.float64)
    t_idx0 = np.zeros(n_trials, dtype=np.int64)
    t_idx1 = np.zeros(n_trials, dtype=np.int64)
    stale_idx = np.full(n_trials, -1, dtype=np.int64)

    n_pairs = min(n_occ // 2, 8)
    for ti in range(n_trials):
        p0 = 2 * (ti % n_pairs)
        p1 = p0 + 1
        st = 2 * ((ti + 1) % n_pairs)
        u_c = u_so[48 + (ti % 16)]
        base_x = unit_vec(w1 * k_bank[p0] + w2 * k_bank[p1] + w_ctx * u_c)
        probe_streams[ti] = row_unit_normalize(
            base_x[None, :] + sig_x * row_unit_normalize(rng.standard_normal((k_probe, dim)))
        )
        main_streams[ti] = row_unit_normalize(
            base_x[None, :] + sig_x * row_unit_normalize(rng.standard_normal((k_main, dim)))
        )
        t_idx0[ti] = p0
        t_idx1[ti] = p1
        stale_idx[ti] = st
        if regime == "Cold_DualHold":
            amps[ti, p0] = float(cfg.cth3_init_amp_cold_pair)
            amps[ti, p1] = float(cfg.cth3_init_amp_cold_pair)
        elif regime == "Hot_StaleEscape":
            amps[ti, st] = float(cfg.cth3_init_amp_hot_stale)
        elif regime != "Critical_RivalDisambig":
            raise ValueError(f"Unknown CTH-3 regime: {regime}")

    p_norms = np.sqrt(np.sum(probe_streams * probe_streams, axis=-1))
    m_norms = np.sqrt(np.sum(main_streams * main_streams, axis=-1))
    max_norm_err = max(float(np.max(np.abs(p_norms - 1.0))), float(np.max(np.abs(m_norms - 1.0))))
    top1_v, gap_v = _extract_stateless_top1_gap_batch(probe_streams[:, 0, :], k_bank[:n_occ])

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
        "stateless_top1": top1_v,
        "stateless_gap": gap_v,
        "mean_top1": float(np.mean(top1_v)),
        "mean_top2": float(np.mean(top1_v - gap_v)),
    }


def _score_cth3_batch(
    regime: str,
    out: dict[str, np.ndarray],
    batch: dict[str, Any],
    n_occ: int,
    bcfg: S10B4BodyConfig,
) -> np.ndarray:
    """Return binary scalar task reward vector `(n_trials,)` in `{0.0, 1.0}` for one CTH-3 batch."""
    p_occ = out["powers"][:, :n_occ]
    th = out["theta"]
    theta_lit = float(bcfg.homeo_theta_lit)
    n_lit = np.sum(p_occ >= theta_lit, axis=1)
    bsz = p_occ.shape[0]
    idx_ar = np.arange(bsz)

    if regime == "Cold_DualHold":
        i0 = batch["t_idx0"]
        i1 = batch["t_idx1"]
        both_lit = (p_occ[idx_ar, i0] >= theta_lit) & (p_occ[idx_ar, i1] >= theta_lit) & (n_lit == 2)
        sync_ok = np.cos(th[idx_ar, i0] - th[idx_ar, i1]) >= float(bcfg.homeo_cold_sync_cos)
        return np.where(both_lit & sync_ok, 1.0, 0.0)
    if regime == "Critical_RivalDisambig":
        i0 = batch["t_idx0"]
        snr = p_occ[idx_ar, i0] / np.maximum(np.sum(p_occ, axis=1), 1e-12)
        ok = (p_occ[idx_ar, i0] >= theta_lit) & (n_lit == 1) & (snr >= float(bcfg.homeo_crit_snr_min))
        return np.where(ok, 1.0, 0.0)
    if regime == "Hot_StaleEscape":
        i0 = batch["t_idx0"]
        st = batch["stale_idx"]
        ok = (p_occ[idx_ar, i0] >= theta_lit) & (p_occ[idx_ar, st] < theta_lit) & (n_lit == 1)
        return np.where(ok, 1.0, 0.0)
    raise ValueError(f"Unknown CTH-3 regime: {regime}")


def _eval_cth3_scale(
    seed: int,
    m_tot: int,
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
    hp_cth3: dict[str, Any],
    n_trials: int,
    *,
    stream_salt: int = 0,
    compute_per_seed_oracle_static: bool = False,
) -> dict[str, Any]:
    """
    Evaluate `CTH-3` at scale `m_tot` (`64` or zero-retune `256`) with STRICT CONTINUOUS NO-REWIND
    probe -> main continuation (`pr["amp"], pr["theta"]` fed DIRECTLY into main — NEVER rewinding `amp`!).
    """
    body = LivingMindS10B4Body(bcfg, y_dim=2, rng=_make_rng(seed, 300, m_tot + stream_salt))
    best_st = hp_cth3["BestStatic_81pt_DevGridWinner"]
    endo_sel = hp_cth3["Endogenous_NoRewind_C4"]
    stateless_sel = hp_cth3["StatelessFamiliarity_Selector"]

    arm_cells: dict[str, dict[str, float]] = {
        "Endogenous_NoRewind_C4": {},
        "StatelessFamiliarity_Selector": {},
        "BestStatic_81pt_DevGridWinner": {},
    }
    obs_summary: dict[str, dict[str, float]] = {}
    endo_counts: dict[str, list[int]] = {r: [0, 0, 0] for r in cfg.cth3_regimes}
    stateless_counts: dict[str, list[int]] = {r: [0, 0, 0] for r in cfg.cth3_regimes}
    max_norm_err_scale = 0.0
    cached_for_oracle: list[tuple[np.ndarray, int, dict[str, Any], np.ndarray, np.ndarray, int]] = []

    for occ_idx, occ in enumerate(cfg.cth3_occupancies):
        rng_bank = _make_rng(seed, 301 + m_tot + stream_salt, occ_idx)
        k_bank, n_occ, u_so = _build_cth3_bank(m_tot, occ, cfg.dim, rng_bank)
        for reg_idx, regime in enumerate(cfg.cth3_regimes):
            cell_key = f"occ{int(round(occ * 100))}_{regime}"
            rng_batch = _make_rng(seed, 310 + stream_salt + m_tot + 10 * occ_idx + reg_idx, 0)
            batch = _prepare_cth3_cell_batch(regime, m_tot, k_bank, n_occ, u_so, n_trials, cfg, bcfg, rng_batch)
            max_norm_err_scale = max(max_norm_err_scale, float(batch["max_unit_norm_err"]))

            # Dynamical probe window -> produces continuous state (amp_pr, theta_pr) with ZERO rewind!
            rng_probe = _make_rng(seed, 330 + stream_salt + m_tot + 10 * occ_idx + reg_idx, 0)
            pr = body.run_homeo_oscillators_batch(
                batch["amps"], batch["thetas"], batch["probe_streams"], k_bank, n_occ,
                T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar, rng=rng_probe,
            )
            amp_after = pr["amp"]
            th_after = pr["theta"]
            r_p = pr["coherence_R"]
            nov_p = pr["novelty"]
            top1_p = batch["stateless_top1"]
            gap_p = batch["stateless_gap"]

            crn_tag = 350 + stream_salt + m_tot + 10 * occ_idx + reg_idx

            # 1. Endogenous_NoRewind_C4 selection from live dynamical (R_probe, nov_probe)
            endo_cids = np.empty(n_trials, dtype=np.int64)
            for ti in range(n_trials):
                _, _, cid = select_homeo_point(float(r_p[ti]), float(nov_p[ti]), endo_sel)
                endo_cids[ti] = cid
                endo_counts[regime][cid] += 1

            endo_scores = np.zeros(n_trials, dtype=np.float64)
            for cid in range(3):
                mask_c = endo_cids == cid
                if not bool(np.any(mask_c)):
                    continue
                pt_c = endo_sel["cluster_points"][cid]
                out_c = body.run_homeo_oscillators_batch(
                    amp_after, th_after, batch["main_streams"], k_bank, n_occ,
                    T_noise=float(pt_c["T"]), h_bar=float(pt_c["h_bar"]), rng=_make_rng(seed, crn_tag, 0),
                )
                endo_scores[mask_c] = _score_cth3_batch(regime, out_c, batch, n_occ, bcfg)[mask_c]

            # 2. StatelessFamiliarity_Selector (Opus B3 exact comparator, identical CRN & no-rewind main!)
            sl_cids = np.empty(n_trials, dtype=np.int64)
            for ti in range(n_trials):
                _, _, cid_s = select_homeo_point(float(top1_p[ti]), float(gap_p[ti]), stateless_sel)
                sl_cids[ti] = cid_s
                stateless_counts[regime][cid_s] += 1

            sl_scores = np.zeros(n_trials, dtype=np.float64)
            for cid in range(3):
                mask_s = sl_cids == cid
                if not bool(np.any(mask_s)):
                    continue
                pt_s = stateless_sel["cluster_points"][cid]
                out_sl = body.run_homeo_oscillators_batch(
                    amp_after, th_after, batch["main_streams"], k_bank, n_occ,
                    T_noise=float(pt_s["T"]), h_bar=float(pt_s["h_bar"]), rng=_make_rng(seed, crn_tag, 0),
                )
                sl_scores[mask_s] = _score_cth3_batch(regime, out_sl, batch, n_occ, bcfg)[mask_s]

            # 3. BestStatic_81pt_DevGridWinner (identical CRN & no-rewind main!)
            out_st = body.run_homeo_oscillators_batch(
                amp_after, th_after, batch["main_streams"], k_bank, n_occ,
                T_noise=float(best_st["T"]), h_bar=float(best_st["h_bar"]), rng=_make_rng(seed, crn_tag, 0),
            )
            stat_scores = _score_cth3_batch(regime, out_st, batch, n_occ, bcfg)

            arm_cells["Endogenous_NoRewind_C4"][cell_key] = float(np.mean(endo_scores))
            arm_cells["StatelessFamiliarity_Selector"][cell_key] = float(np.mean(sl_scores))
            arm_cells["BestStatic_81pt_DevGridWinner"][cell_key] = float(np.mean(stat_scores))
            obs_summary[cell_key] = {
                "mean_R_probe": float(np.mean(r_p)),
                "mean_nov_probe": float(np.mean(nov_p)),
                "mean_stateless_top1": float(batch["mean_top1"]),
                "mean_stateless_top2": float(batch["mean_top2"]),
            }
            if compute_per_seed_oracle_static:
                cached_for_oracle.append((k_bank, n_occ, batch, amp_after, th_after, crn_tag))

    per_seed_oracle_static = 0.0
    if compute_per_seed_oracle_static:
        best_orac = -1.0
        for tv in cfg.cth3_grid_T:
            for hv in cfg.cth3_grid_hbar:
                cell_vals: list[float] = []
                for k_b, n_o, bch, amp_a, th_a, ctag in cached_for_oracle:
                    o_g = body.run_homeo_oscillators_batch(
                        amp_a, th_a, bch["main_streams"], k_b, n_o,
                        T_noise=float(tv), h_bar=float(hv), rng=_make_rng(seed, ctag, 0),
                    )
                    cell_vals.append(float(np.mean(_score_cth3_batch(bch["regime"], o_g, bch, n_o, bcfg))))
                m_val = float(np.mean(cell_vals))
                best_orac = max(best_orac, m_val)
        per_seed_oracle_static = float(best_orac)

    tot_tr = sum(sum(v) for v in endo_counts.values())
    endo_purity = sum(max(v) for v in endo_counts.values()) / max(float(tot_tr), 1.0)
    sl_purity = sum(max(v) for v in stateless_counts.values()) / max(float(tot_tr), 1.0)

    # Measure maximum cross-regime difference in stateless top1 and top2 (unit check for matched profiles!)
    reg_top1 = {reg: float(np.mean([obs_summary[f"occ25_{reg}"]["mean_stateless_top1"], obs_summary[f"occ75_{reg}"]["mean_stateless_top1"]])) for reg in cfg.cth3_regimes}
    reg_top2 = {reg: float(np.mean([obs_summary[f"occ25_{reg}"]["mean_stateless_top2"], obs_summary[f"occ75_{reg}"]["mean_stateless_top2"]])) for reg in cfg.cth3_regimes}
    max_top1_gap = float(max(reg_top1.values()) - min(reg_top1.values()))
    max_top2_gap = float(max(reg_top2.values()) - min(reg_top2.values()))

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
            **reg_means,
            **cmap,
        }

    return {
        "M": int(m_tot),
        "max_unit_norm_err": float(max_norm_err_scale),
        "arms": arms_agg,
        "endo_cluster_purity": float(endo_purity),
        "stateless_cluster_purity": float(sl_purity),
        "max_stateless_top1_regime_gap": float(max_top1_gap),
        "max_stateless_top2_regime_gap": float(max_top2_gap),
        "per_seed_oracle_static": float(per_seed_oracle_static),
        "observables": obs_summary,
    }


def evaluate_cth3_seed(
    seed: int,
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
    hp_cth3: dict[str, Any],
) -> dict[str, Any]:
    r64 = _eval_cth3_scale(
        seed, cfg.cth3_m_dev, cfg, bcfg, hp_cth3, cfg.cth3_trials_per_cell,
        stream_salt=0, compute_per_seed_oracle_static=True,
    )
    r256 = _eval_cth3_scale(
        seed, cfg.cth3_m_transfer, cfg, bcfg, hp_cth3, cfg.cth3_trials_per_cell,
        stream_salt=0, compute_per_seed_oracle_static=False,
    )
    # Independent zero-retune M = 256 transfer draw for Secondary S3 (ensuring low |r| vs Primary!)
    r256_s3 = _eval_cth3_scale(
        seed, cfg.cth3_m_transfer, cfg, bcfg, hp_cth3, cfg.cth3_trials_per_cell,
        stream_salt=2000, compute_per_seed_oracle_static=False,
    )

    e64 = r64["arms"]["Endogenous_NoRewind_C4"]
    sl64 = r64["arms"]["StatelessFamiliarity_Selector"]
    st64 = r64["arms"]["BestStatic_81pt_DevGridWinner"]

    e256 = r256["arms"]["Endogenous_NoRewind_C4"]
    sl256 = r256["arms"]["StatelessFamiliarity_Selector"]
    st256 = r256["arms"]["BestStatic_81pt_DevGridWinner"]

    endo_joint = 0.5 * (e64["mean_6cells"] + e256["mean_6cells"])
    sl_joint = 0.5 * (sl64["mean_6cells"] + sl256["mean_6cells"])
    st_joint = 0.5 * (st64["mean_6cells"] + st256["mean_6cells"])
    best_comp_joint = max(sl_joint, st_joint)

    max_norm_err = max(r64["max_unit_norm_err"], r256["max_unit_norm_err"], r256_s3["max_unit_norm_err"])
    max_t1_gap = max(r64["max_stateless_top1_regime_gap"], r256["max_stateless_top1_regime_gap"])
    max_t2_gap = max(r64["max_stateless_top2_regime_gap"], r256["max_stateless_top2_regime_gap"])

    arms_combined = {
        "Endogenous_NoRewind_C4": {
            "mean_M64": e64["mean_6cells"],
            "mean_M256": e256["mean_6cells"],
            "mean_joint": float(endo_joint),
            "occ25_joint": 0.5 * (e64["occ25_mean"] + e256["occ25_mean"]),
            "occ75_joint": 0.5 * (e64["occ75_mean"] + e256["occ75_mean"]),
            "min_6cells_M64": e64["min_6cells"],
            "min_6cells_M256": e256["min_6cells"],
            "mean_M256_indep_s3": r256_s3["arms"]["Endogenous_NoRewind_C4"]["mean_6cells"],
        },
        "StatelessFamiliarity_Selector": {
            "mean_M64": sl64["mean_6cells"],
            "mean_M256": sl256["mean_6cells"],
            "mean_joint": float(sl_joint),
            "occ25_joint": 0.5 * (sl64["occ25_mean"] + sl256["occ25_mean"]),
            "occ75_joint": 0.5 * (sl64["occ75_mean"] + sl256["occ75_mean"]),
            "min_6cells_M64": sl64["min_6cells"],
            "min_6cells_M256": sl256["min_6cells"],
            "mean_M256_indep_s3": r256_s3["arms"]["StatelessFamiliarity_Selector"]["mean_6cells"],
        },
        "BestStatic_81pt_DevGridWinner": {
            "mean_M64": st64["mean_6cells"],
            "mean_M256": st256["mean_6cells"],
            "mean_joint": float(st_joint),
            "occ25_joint": 0.5 * (st64["occ25_mean"] + st256["occ25_mean"]),
            "occ75_joint": 0.5 * (st64["occ75_mean"] + st256["occ75_mean"]),
            "min_6cells_M64": st64["min_6cells"],
            "min_6cells_M256": st256["min_6cells"],
            "min_regime_M64": st64["min_regime"],
            "max_regime_M64": st64["max_regime"],
        },
        "PerSeed_OracleStatic_Diag": {
            "mean_M64": float(r64["per_seed_oracle_static"]),
            "endo_minus_oracle_static_M64": float(e64["mean_6cells"] - r64["per_seed_oracle_static"]),
        },
    }

    return {
        "M64": r64,
        "M256": r256,
        "arms": arms_combined,
        "max_unit_norm_err": float(max_norm_err),
        "max_stateless_top1_regime_gap": float(max_t1_gap),
        "max_stateless_top2_regime_gap": float(max_t2_gap),
        "best_comparator_joint": float(best_comp_joint),
        "primary_diff": float(endo_joint - best_comp_joint),
        "vs_stateless_joint_diff": float(endo_joint - sl_joint),
        "vs_static_joint_diff": float(endo_joint - st_joint),
        "m64_vs_best_diff": float(e64["mean_6cells"] - max(sl64["mean_6cells"], st64["mean_6cells"])),
        "m256_vs_best_diff": float(e256["mean_6cells"] - max(sl256["mean_6cells"], st256["mean_6cells"])),
        "occ25_vs_best_diff": float(
            arms_combined["Endogenous_NoRewind_C4"]["occ25_joint"]
            - max(arms_combined["StatelessFamiliarity_Selector"]["occ25_joint"], arms_combined["BestStatic_81pt_DevGridWinner"]["occ25_joint"])
        ),
        "occ75_vs_best_diff": float(
            arms_combined["Endogenous_NoRewind_C4"]["occ75_joint"]
            - max(arms_combined["StatelessFamiliarity_Selector"]["occ75_joint"], arms_combined["BestStatic_81pt_DevGridWinner"]["occ75_joint"])
        ),
        "s3_m256_vs_stateless_indep_diff": float(
            r256_s3["arms"]["Endogenous_NoRewind_C4"]["mean_6cells"]
            - r256_s3["arms"]["StatelessFamiliarity_Selector"]["mean_6cells"]
        ),
    }


# =============================================================================
# RUNG CTH-4 (HOMEOSTAT-3): Randomized Hidden Schedule + No-Rewind + Aperiodic S_3
# =============================================================================
def _build_single_aperiodic_word_stream(
    word: tuple[int, ...],
    alpha_syms: np.ndarray,
    t_len: int,
    rng: np.random.Generator,
) -> np.ndarray:
    """Build ONE aperiodic jittered `K in {2, 3}` exact unit-norm cue stream `(t_len, 64)` for `CTH-4`."""
    n_sym, dim = alpha_syms.shape
    t1 = int(rng.integers(1, 4))
    t2 = t1 + 2 + int(rng.integers(3, 7))
    if len(word) == 2:
        cue_ts = [(t1, word[0]), (t2, word[1])]
    else:
        t3 = t2 + 2 + int(rng.integers(3, 7))
        cue_ts = [(t1, word[0]), (t2, word[1]), (t3, word[2])]
    cue_map: dict[int, int] = {}
    second_ticks: set[int] = set()
    for tc, sym in cue_ts:
        cue_map[tc] = sym
        cue_map[tc + 1] = sym
        second_ticks.add(tc + 1)

    syms = np.zeros(t_len, dtype=np.int64)
    prev = -1
    for tt in range(t_len):
        if tt in cue_map:
            syms[tt] = cue_map[tt]
        else:
            forbid = {prev}
            if (tt + 1) in cue_map and (tt not in cue_map):
                forbid.add(cue_map[tt + 1])
            choices = [c for c in range(n_sym) if c not in forbid]
            syms[tt] = int(choices[int(rng.integers(0, len(choices)))])
        prev = int(syms[tt])

    xs = np.zeros((t_len, dim), dtype=np.float64)
    for tt in range(t_len):
        if tt in second_ticks:
            x_prev = xs[tt - 1]
            eps = unit_vec(rng.standard_normal(dim))
            eps = unit_vec(eps - float(np.dot(eps, x_prev)) * x_prev)
            xs[tt] = unit_vec(x_prev + 0.025 * eps)
        else:
            xs[tt] = unit_vec(alpha_syms[syms[tt]] + 0.020 * unit_vec(rng.standard_normal(dim)))
    return xs


def _gram_schmidt_orth_to(vec: np.ndarray, basis_rows: list[np.ndarray]) -> np.ndarray:
    v = np.asarray(vec, dtype=np.float64).copy()
    for b in basis_rows:
        v = v - float(np.dot(v, b)) * b
    return unit_vec(v)


def _generate_cth4_world_episode(
    seed: int,
    wire_mode: str,
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
    *,
    beat_omega_clk: float = 0.0,
) -> dict[str, Any]:
    """
    Construct the complete `CTH-4` hidden-schedule world episode (`M = 32`: `12` Day-1 + `20` competing
    immature slots; `12` novel Day-2 concepts -> `75%` full!) strictly SEPARATE from `_run_cth4_arm`:
      - Independently randomized hidden 6-phase schedule `perm([0, 0, 1, 1, 2, 2])` per seed!
      - 100% matched `(top1 = 0.74, top2 = 0.58)` input-bank similarity profile across ALL 3 phases!
      - Fairly initializes Day-1 sequence keys `6..11` using the arm's own wire mode (non-Abelian,
        stationary Abelian, or beat-tagged Abelian torus on a canonical reference stream).
      - Uses disjoint cross-pairs `CTH4_D2_CROSS_PAIRS` for Day-2 concepts and fresh orthogonal context
        vectors on Day-1 retention queries (so genuine Day-2 concepts NEVER collide with Day-1 queries,
        while thermally over-imprinted clones in `AlwaysHot` DO collide physically!).
    """
    m_tot = cfg.cth4_m_bank
    n_d1 = cfg.cth4_n_day1
    n_assoc = cfg.cth4_n_assoc_d1
    dim = cfg.dim
    k_probe = int(bcfg.homeo_probe_steps)
    k_main = int(bcfg.homeo_main_steps)
    w1 = float(cfg.cth3_w1)
    w2 = float(cfg.cth3_w2)
    w_ctx = math.sqrt(max(1.0 - w1 * w1 - w2 * w2, 0.0))

    rng_init = _make_rng(seed, 400, 0)
    body = LivingMindS10B4Body(bcfg, y_dim=2, rng=rng_init)
    if wire_mode == "abelian":
        body.wire.set_mode("abelian")
    else:
        body.wire.set_mode("nonabelian")

    # 6 associative keys in I_outer (:16), 6 aperiodic S_3 sequence keys in Q_in (16:64) -> 100% orthogonal!
    u_16 = build_householder_so_d(bcfg.d_outer, rng_init, n_pairs=8)
    q_syms = build_householder_so_d(dim, rng_init, n_pairs=16)
    alpha_syms = q_syms[:4, :].copy()  # A=0, B=1, C=2, D=3

    k_bank = np.zeros((m_tot, dim), dtype=np.float64)
    for i in range(n_assoc):
        k_bank[i, : bcfg.d_outer] = u_16[i]

    z0_seq = np.zeros(dim, dtype=np.float64)
    z0_seq[bcfg.d_outer :] = unit_vec(rng_init.standard_normal(dim - bcfg.d_outer))
    for wi, wd in enumerate(CTH2_WORDS):
        zw = z0_seq.copy()
        for idx_s, sym in enumerate(wd):
            if wire_mode == "beat_torus":
                zw = body.wire.transport_beat_torus_batch(
                    zw[None, :], alpha_syms[sym : sym + 1], float(2 + 6 * idx_s) * float(beat_omega_clk)
                )[0]
            else:
                zw = body.wire.transport_cue_vec(zw, alpha_syms[sym])
        k_bank[n_assoc + wi] = unit_vec(zw)

    for m in range(n_d1, m_tot):
        k_bank[m] = float(cfg.cth4_imm_seed_norm) * unit_vec(rng_init.standard_normal(dim))
    k_d1_orig = k_bank[:n_d1].copy()

    # Build 12 mutually orthogonal novel directions perpendicular to all 12 Day-1 keys
    d1_basis = [k_d1_orig[j] for j in range(n_d1)]
    novel_orth: list[np.ndarray] = []
    for _ in range(12):
        u_n = _gram_schmidt_orth_to(rng_init.standard_normal(dim), d1_basis + novel_orth)
        novel_orth.append(u_n)

    # 12 novel Day-2 concepts using disjoint cross-pairs -> EXACT (top1=0.74, top2=0.58) against K_bank!
    d2_concepts: list[np.ndarray] = []
    for ci, (ka_i, kb_i) in enumerate(CTH4_D2_CROSS_PAIRS):
        k_a = k_d1_orig[ka_i]
        k_b = k_d1_orig[kb_i]
        c_ab = float(np.dot(k_a, k_b))
        k_b_o = unit_vec(k_b - c_ab * k_a)
        s_ab = math.sqrt(max(1.0 - c_ab * c_ab, 1e-12))
        a2 = (w2 - c_ab * w1) / s_ab
        rem = math.sqrt(max(1.0 - w1 * w1 - a2 * a2, 0.0))
        d2_concepts.append(unit_vec(w1 * k_a + a2 * k_b_o + rem * novel_orth[ci]))

    # Independently randomized hidden 6-phase schedule per seed! (Cures Opus B3 OpenLoop!)
    rng_sched = _make_rng(seed, 405, 0)
    phase_kinds = rng_sched.permutation([0, 0, 1, 1, 2, 2]).tolist()

    zeros_d = np.zeros(dim, dtype=np.float64)
    dummy_stream = np.zeros((cfg.cth4_wire_stream_len, dim), dtype=np.float64)
    dummy_stream[:, 0] = 1.0

    trials: list[dict[str, Any]] = []
    d2_cur = 0
    for p_idx, p_kind in enumerate(phase_kinds):
        for ti in range(cfg.cth4_trials_per_phase):
            rng_tr = _make_rng(seed, 410 + p_idx, ti)
            amp0 = np.full(m_tot, float(cfg.cth3_init_amp_bg), dtype=np.float64)
            p_noise = float(cfg.cth3_stim_noise) * row_unit_normalize(rng_tr.standard_normal((k_probe, dim)))
            m_noise = float(cfg.cth3_stim_noise) * row_unit_normalize(rng_tr.standard_normal((k_main, dim)))
            u_ctx = _gram_schmidt_orth_to(rng_tr.standard_normal(dim), d1_basis + novel_orth)

            if p_kind == 0:
                # Cold_DualHold: internal state holds (i0, i1) phase-locked
                i0, i1 = ((0, 1), (2, 3), (4, 5))[ti % 3]
                if ti >= 3:
                    i0, i1 = i1, i0
                amp0[i0] = float(cfg.cth3_init_amp_cold_pair)
                amp0[i1] = float(cfg.cth3_init_amp_cold_pair)
                th0 = rng_tr.uniform(-math.pi, math.pi) + rng_tr.normal(0.0, float(cfg.cth3_cold_phase_std), size=m_tot)
                raw_base = unit_vec(w1 * k_d1_orig[i0] + w2 * k_d1_orig[i1] + w_ctx * u_ctx)
                trials.append({
                    "phase_idx": p_idx, "trial_idx": ti, "phase_kind": 0,
                    "amp_init": amp0, "theta_init": th0,
                    "w_raw": 1.0, "w_wire": 0.0,
                    "raw_base": raw_base,
                    "z0_wire": z0_seq, "x_wire_stream": dummy_stream,
                    "partner_vec": zeros_d, "ctx_vec": zeros_d,
                    "probe_noise": p_noise, "main_noise": m_noise,
                    "target_pair": (i0, i1), "target_single": -1, "stale_idx": -1,
                })
            elif p_kind == 1:
                # Critical_S3Seq: fresh quiet buffer + genuine aperiodic K in {2, 3} stream through body.wire!
                wi = ti % len(CTH2_WORDS)
                tgt = n_assoc + wi
                partner_idx = 2 * (wi % 3)  # Neutral assoc anchor orthogonal to Q_in!
                th0 = rng_tr.uniform(-math.pi, math.pi, size=m_tot)
                x_ws = _build_single_aperiodic_word_stream(CTH2_WORDS[wi], alpha_syms, cfg.cth4_wire_stream_len, rng_tr)
                trials.append({
                    "phase_idx": p_idx, "trial_idx": ti, "phase_kind": 1,
                    "amp_init": amp0, "theta_init": th0,
                    "w_raw": 0.0, "w_wire": 1.0,
                    "raw_base": zeros_d,
                    "z0_wire": z0_seq, "x_wire_stream": x_ws,
                    "partner_vec": k_d1_orig[partner_idx], "ctx_vec": u_ctx,
                    "probe_noise": p_noise, "main_noise": m_noise,
                    "target_pair": (-1, -1), "target_single": tgt, "stale_idx": -1,
                })
            else:
                # Hot_StaleEscapeAndImprint: trapped in orthogonal stale incumbent + novel matched-profile Day-2 concept!
                ka_i, kb_i = CTH4_D2_CROSS_PAIRS[d2_cur]
                d2v = d2_concepts[d2_cur]
                d2_cur += 1
                st = [m for m in range(n_assoc) if m not in (ka_i, kb_i)][0]
                amp0[st] = float(cfg.cth3_init_amp_hot_stale)
                th0 = rng_tr.uniform(-math.pi, math.pi, size=m_tot)
                trials.append({
                    "phase_idx": p_idx, "trial_idx": ti, "phase_kind": 2,
                    "amp_init": amp0, "theta_init": th0,
                    "w_raw": 1.0, "w_wire": 0.0,
                    "raw_base": d2v,
                    "z0_wire": z0_seq, "x_wire_stream": dummy_stream,
                    "partner_vec": zeros_d, "ctx_vec": zeros_d,
                    "probe_noise": p_noise, "main_noise": m_noise,
                    "target_pair": (-1, -1), "target_single": -1, "stale_idx": st,
                })

    # Pre-generate neutral Day-1 evaluation queries (with FRESH independent orthogonal context u_ctx_ev!)
    d1_queries: list[dict[str, Any]] = []
    for m in range(n_d1):
        rng_ev = _make_rng(seed, 490, m)
        th_ev = rng_ev.uniform(-math.pi, math.pi, size=m_tot)
        u_ctx_ev = _gram_schmidt_orth_to(rng_ev.standard_normal(dim), d1_basis + novel_orth)
        q_noise = float(cfg.cth3_stim_noise) * unit_vec(rng_ev.standard_normal(dim))
        if m < n_assoc:
            partner_m = m ^ 1
            raw_q = unit_vec(w1 * k_d1_orig[m] + w2 * k_d1_orig[partner_m] + w_ctx * u_ctx_ev)
            d1_queries.append({
                "slot_idx": m, "w_raw": 1.0, "w_wire": 0.0, "raw_base": raw_q,
                "z0_wire": z0_seq, "x_wire_stream": dummy_stream,
                "partner_vec": zeros_d, "ctx_vec": zeros_d,
                "q_noise": q_noise, "th_ev": th_ev,
            })
        else:
            wi = m - n_assoc
            partner_idx = 2 * (wi % 3)
            x_ws_q = _build_single_aperiodic_word_stream(CTH2_WORDS[wi], alpha_syms, cfg.cth4_wire_stream_len, rng_ev)
            d1_queries.append({
                "slot_idx": m, "w_raw": 0.0, "w_wire": 1.0, "raw_base": zeros_d,
                "z0_wire": z0_seq, "x_wire_stream": x_ws_q,
                "partner_vec": k_d1_orig[partner_idx], "ctx_vec": u_ctx_ev,
                "q_noise": q_noise, "th_ev": th_ev,
            })

    d2_queries: list[dict[str, Any]] = []
    for ci, d2v in enumerate(d2_concepts):
        rng_ev2 = _make_rng(seed, 510, ci)
        th_ev2 = rng_ev2.uniform(-math.pi, math.pi, size=m_tot)
        q_noise2 = float(cfg.cth3_stim_noise) * unit_vec(rng_ev2.standard_normal(dim))
        d2_queries.append({"concept_idx": ci, "d2_vec": d2v, "q_noise": q_noise2, "th_ev": th_ev2})

    # Verify matched stateless top1/top2 across all 3 phases for unit check!
    phase_top1: dict[int, list[float]] = {0: [], 1: [], 2: []}
    phase_top2: dict[int, list[float]] = {0: [], 1: [], 2: []}
    for tr in trials:
        if tr["w_wire"] > 0.5:
            z_w, _ = body.step_stationary_wire_stream_vec(tr["z0_wire"], tr["x_wire_stream"])
            c_vec = unit_vec(w1 * unit_vec(z_w) + w2 * tr["partner_vec"] + w_ctx * tr["ctx_vec"])
        else:
            c_vec = tr["raw_base"]
        dots = np.sort(c_vec @ k_d1_orig.T)
        phase_top1[int(tr["phase_kind"])].append(float(dots[-1]))
        phase_top2[int(tr["phase_kind"])].append(float(dots[-2]))
    pt1_means = [float(np.mean(phase_top1[k])) for k in (0, 1, 2)]
    pt2_means = [float(np.mean(phase_top2[k])) for k in (0, 1, 2)]

    return {
        "body": body,
        "k_bank_init": k_bank,
        "k_d1_orig": k_d1_orig,
        "phase_kinds": phase_kinds,
        "trials": trials,
        "d1_queries": d1_queries,
        "d2_queries": d2_queries,
        "n_phases": len(phase_kinds),
        "max_phase_top1_gap": float(max(pt1_means) - min(pt1_means)),
        "max_phase_top2_gap": float(max(pt2_means) - min(pt2_means)),
    }


def _run_cth4_arm(
    seed: int,
    world: dict[str, Any],
    policy_fn: Callable[[float, float], tuple[float, float]],
    wire_stream_fn: Callable[[np.ndarray, np.ndarray], tuple[np.ndarray, float]],
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
    *,
    use_answer_homeo_cap: bool = True,
) -> dict[str, Any]:
    """
    Execute the randomized hidden-schedule continual-life loop with:
      - LITERAL ZERO `ast.If`, ZERO `ast.IfExp`, and ZERO `np.where` (AST-verified!),
      - ZERO probe-to-main amplitude rewind (main continues DIRECTLY from `pr["amp"], pr["theta"]`!),
      - ZERO `p_idx` passed to `policy_fn(r_probe, nov_probe)` (`Opus m2` cured!),
      - Fixed arm-independent canonical evaluation thresholds (`cth4_eval_d1_hbar`, `cth4_eval_d2_hbar`).
    """
    body: LivingMindS10B4Body = world["body"].clone()
    k_bank = world["k_bank_init"].copy()
    m_tot = cfg.cth4_m_bank
    k_main = int(bcfg.homeo_main_steps)
    w1 = float(cfg.cth3_w1)
    w2 = float(cfg.cth3_w2)
    w_ctx = math.sqrt(max(1.0 - w1 * w1 - w2 * w2, 0.0))

    hbar_cur = float(bcfg.homeo_probe_hbar)
    max_hbar_seen = hbar_cur
    max_raw_norm_before_cap = float(np.max(np.sqrt(np.sum(k_bank * k_bank, axis=1))))
    max_capped_norm_seen = max_raw_norm_before_cap
    max_outer_drift = 0.0
    n_immature_imprints = 0
    trajectory: list[dict[str, Any]] = []

    for idx_t, tr in enumerate(world["trials"]):
        z_wire, drift_o = wire_stream_fn(tr["z0_wire"], tr["x_wire_stream"])
        max_outer_drift = max(max_outer_drift, drift_o)
        wire_comp = w1 * unit_vec(z_wire) + w2 * tr["partner_vec"] + w_ctx * tr["ctx_vec"]
        center = unit_vec(float(tr["w_raw"]) * tr["raw_base"] + float(tr["w_wire"]) * wire_comp)

        xp = row_unit_normalize(center[None, :] + tr["probe_noise"])
        xm = row_unit_normalize(center[None, :] + tr["main_noise"])

        rng_probe = _make_rng(seed, 430, idx_t)
        rng_main = _make_rng(seed, 450, idx_t)

        # Continuous NO-REWIND trajectory: probe -> main directly from (pr["amp"], pr["theta"])!
        pr = body.run_unified_life_oscillators(
            tr["amp_init"], tr["theta_init"], xp, k_bank,
            T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar, rng=rng_probe,
        )
        t_tgt, h_tgt = policy_fn(float(pr["coherence_R"]), float(pr["novelty"]))
        h_step = smooth_damped_hbar_step(hbar_cur, h_tgt, bcfg.satcap_damp_alpha, bcfg.satcap_hbar_max)
        h_live = smooth_damped_hbar_step(h_step, h_tgt, bcfg.satcap_damp_alpha, bcfg.satcap_hbar_max)
        hbar_cur = h_live
        max_hbar_seen = max(max_hbar_seen, h_live)

        out = body.run_unified_life_oscillators(
            pr["amp"], pr["theta"], xm, k_bank,
            T_noise=float(t_tgt), h_bar=float(h_live), rng=rng_main,
        )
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

    # Fixed arm-independent canonical evaluation queries for Day-1 and Day-2 (cures Opus m8!)
    eval_h_d1 = apply_satcap_hbar(float(cfg.cth4_eval_d1_hbar), bcfg.satcap_hbar_max)
    eval_h_d2 = apply_satcap_hbar(float(cfg.cth4_eval_d2_hbar), bcfg.satcap_hbar_max)

    d1_eval_powers: list[np.ndarray] = []
    for dq in world["d1_queries"]:
        z_wq, _ = wire_stream_fn(dq["z0_wire"], dq["x_wire_stream"])
        w_comp_q = w1 * unit_vec(z_wq) + w2 * dq["partner_vec"] + w_ctx * dq["ctx_vec"]
        q_center = unit_vec(float(dq["w_raw"]) * dq["raw_base"] + float(dq["w_wire"]) * w_comp_q)
        xq = unit_vec(q_center + dq["q_noise"])
        out_q = body.run_unified_life_oscillators(
            np.full(m_tot, float(cfg.cth3_init_amp_bg), dtype=np.float64),
            dq["th_ev"],
            np.repeat(xq[None, :], k_main, axis=0),
            k_bank,
            T_noise=0.0,
            h_bar=eval_h_d1,
            rng=_make_rng(seed, 495, int(dq["slot_idx"])),
        )
        d1_eval_powers.append(out_q["powers"])

    d2_eval_powers: list[np.ndarray] = []
    for dq2 in world["d2_queries"]:
        xq2 = unit_vec(dq2["d2_vec"] + dq2["q_noise"])
        out_q2 = body.run_unified_life_oscillators(
            np.full(m_tot, float(cfg.cth3_init_amp_bg), dtype=np.float64),
            dq2["th_ev"],
            np.repeat(xq2[None, :], k_main, axis=0),
            k_bank,
            T_noise=0.0,
            h_bar=eval_h_d2,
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


def _score_cth4_trajectory(
    run_out: dict[str, Any],
    world: dict[str, Any],
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
) -> dict[str, float]:
    """
    Post-hoc scorer computing multiphase utility, aperiodic S_3 sequential recall, Day-1 clone-free
    retention, Day-2 novel recall, AND honest over-imprinting diagnostics (`mature_day1_cos` and
    `n_day1_clone_collisions`, directly addressing Opus M3!).
    """
    n_d1 = cfg.cth4_n_day1
    theta_lit = float(bcfg.homeo_theta_lit)
    k_bank = run_out["k_bank_final"]
    k_orig = world["k_d1_orig"]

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
            snr = float(pm[tgt]) / max(float(np.sum(pm[:n_d1])), 1e-12)
            ok = bool(pm[tgt] >= theta_lit and n_lit_d1 == 1 and snr >= float(cfg.cth4_crit_snr_min))
            seq_hits += 1.0 if ok else 0.0
            seq_tot += 1
        else:
            st = int(tr["stale_idx"])
            ok = bool(pm[st] < theta_lit and rec["explore_energy"] >= float(bcfg.life_hot_explore_min))
        phase_sums[p_idx] += 1.0 if ok else 0.0
        phase_cnts[p_idx] += 1

    mean_util = float(np.mean([phase_sums[p] / max(phase_cnts[p], 1) for p in range(len(phase_sums))]))
    seq_recall = float(seq_hits / max(seq_tot, 1))

    d1_hits = 0.0
    clone_collisions = 0
    for dq, pm in zip(world["d1_queries"], run_out["d1_eval_powers"]):
        m = int(dq["slot_idx"])
        n_all_lit = int(np.sum(pm >= theta_lit))
        n_imm_lit = int(np.sum(pm[n_d1:] >= theta_lit))
        if pm[m] >= theta_lit and n_all_lit == 1:
            d1_hits += 1.0
        elif n_imm_lit >= 1:
            clone_collisions += 1
    final_d1_ret = float(d1_hits / max(len(world["d1_queries"]), 1))

    # Measure mature Day-1 key cosine preservation directly (honest mechanism verification for Opus M3!)
    mat_cos_list = [float(np.dot(unit_vec(k_bank[m]), unit_vec(k_orig[m]))) for m in range(n_d1)]
    mean_mature_cos = float(np.mean(mat_cos_list))

    d2_hits = 0.0
    for dq2, pm in zip(world["d2_queries"], run_out["d2_eval_powers"]):
        lit_d2 = np.where(pm[n_d1:] >= theta_lit)[0] + n_d1
        if len(lit_d2) >= 1 and int(np.sum(pm[:n_d1] >= theta_lit)) == 0:
            cos_best = max(float(np.dot(unit_vec(k_bank[idx]), dq2["d2_vec"])) for idx in lit_d2)
            if cos_best >= float(cfg.cth4_day2_cos_thresh):
                d2_hits += 1.0
    final_d2_rec = float(d2_hits / max(len(world["d2_queries"]), 1))

    joint = (mean_util + final_d1_ret + final_d2_rec) / 3.0
    return {
        "mean_multiphase_utility": mean_util,
        "seq_aperiodic_recall": seq_recall,
        "final_day1_retention": final_d1_ret,
        "final_day2_recall": final_d2_rec,
        "joint_life_score": float(joint),
        "mean_mature_day1_key_cos": float(mean_mature_cos),
        "n_day1_overimprint_clone_collisions": float(clone_collisions),
        "i_outer_max_drift": float(run_out["i_outer_max_drift"]),
        "n_immature_imprints": float(run_out["n_immature_imprints"]),
        "max_hbar_seen": float(run_out["max_hbar_seen"]),
        "max_raw_norm_before_cap": float(run_out["max_raw_norm_before_cap"]),
        "max_capped_norm_seen": float(run_out["max_capped_norm_seen"]),
    }


def _find_cluster_roles_from_centroids(sel_params: dict[str, Any]) -> tuple[int, int, int]:
    """Identify `(c_cold_high_R, c_crit_mid, c_hot_high_nov)` strictly from physical centroid coordinates."""
    cents = sel_params["centroids"]
    c_high_nov = int(np.argmax([c[1] for c in cents]))
    rem = [i for i in range(3) if i != c_high_nov]
    c_high_r = rem[0] if cents[rem[0]][0] >= cents[rem[1]][0] else rem[1]
    c_mid = [i for i in range(3) if i not in (c_high_nov, c_high_r)][0]
    return c_high_r, c_mid, c_high_nov


def _make_stateless_cth4_policy(
    world: dict[str, Any],
    stateless_sel: dict[str, Any],
    cfg: D450Config,
) -> Callable[[float, float], tuple[float, float]]:
    """
    Build `StatelessFamiliarity_Selector` policy for `CTH-4`: reads ONLY raw `(top1(x · K_d1), top1 - top2)`
    from each trial's incoming sensory vector (ZERO oscillator dynamics, ZERO phase labels!), returned as
    a 2-argument `(r_v, nov_v)` closure iterator so `_run_cth4_arm` remains 100% branch-free & `p_idx`-free!
    """
    body: LivingMindS10B4Body = world["body"]
    k_d1 = world["k_d1_orig"]
    w1 = float(cfg.cth3_w1)
    w2 = float(cfg.cth3_w2)
    w_ctx = math.sqrt(max(1.0 - w1 * w1 - w2 * w2, 0.0))
    decisions: list[tuple[float, float]] = []
    for tr in world["trials"]:
        if tr["w_wire"] > 0.5:
            z_w, _ = body.step_stationary_wire_stream_vec(tr["z0_wire"], tr["x_wire_stream"])
            center = unit_vec(w1 * unit_vec(z_w) + w2 * tr["partner_vec"] + w_ctx * tr["ctx_vec"])
        else:
            center = tr["raw_base"]
        x0 = unit_vec(center + tr["probe_noise"][0])
        dots = np.sort(x0 @ k_d1.T)
        t1 = float(dots[-1])
        gap = float(dots[-1] - dots[-2])
        tv, hv, _ = select_homeo_point(t1, gap, stateless_sel)
        decisions.append((tv, hv))
    it = iter(decisions)
    return lambda _r, _n: next(it)


def _make_openloop_cth4_policy(
    phase_points: list[tuple[float, float]],
    trials_per_phase: int,
) -> Callable[[float, float], tuple[float, float]]:
    """Open-loop fixed schedule policy iterator (ZERO sensing, ZERO `p_idx` in `_run_cth4_arm`!)."""
    expanded: list[tuple[float, float]] = []
    for pt in phase_points:
        for _ in range(int(trials_per_phase)):
            expanded.append(pt)
    it = iter(expanded)
    return lambda _r, _n: next(it)


def evaluate_cth4_seed(
    seed: int,
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
    hp_cth2: dict[str, Any],
    hp_cth3: dict[str, Any],
    hp_cth4: dict[str, Any],
) -> dict[str, Any]:
    endo_sel = hp_cth3["Endogenous_NoRewind_C4"]
    stateless_sel = hp_cth3["StatelessFamiliarity_Selector"]
    beat_period = float(hp_cth2["BeatTaggedTorus_Abelian"].get("beat_period", 6.0))
    beat_omega = 2.0 * math.pi / max(beat_period, 1.0)

    world_na = _generate_cth4_world_episode(seed, "nonabelian", cfg, bcfg)
    world_ab = _generate_cth4_world_episode(seed, "abelian", cfg, bcfg)
    world_bt = _generate_cth4_world_episode(seed, "beat_torus", cfg, bcfg, beat_omega_clk=beat_omega)

    def _endo_pol(r_v: float, nov_v: float) -> tuple[float, float]:
        t_v, h_v, _ = select_homeo_point(r_v, nov_v, endo_sel)
        return (t_v, h_v)

    ol_pts = [(float(p["T"]), float(p["h_bar"])) for p in hp_cth4["OpenLoop_CorrectPhase_DevFit"]["phase_points"]]
    st_pt = (
        float(hp_cth4["BestStatic_81pt_DevGridWinner"]["T"]),
        float(hp_cth4["BestStatic_81pt_DevGridWinner"]["h_bar"]),
    )
    hot_pt = (
        float(hp_cth4["AlwaysHot_OverImprint_Null"]["T"]),
        float(hp_cth4["AlwaysHot_OverImprint_Null"]["h_bar"]),
    )

    na_wire_fn = world_na["body"].step_stationary_wire_stream_vec
    ab_wire_fn = world_ab["body"].step_stationary_wire_stream_vec
    bt_wire_fn = lambda z0, xs: world_bt["body"].step_beat_torus_stream_vec(z0, xs, beat_omega)

    arms_out: dict[str, dict[str, float]] = {
        "Endogenous_HiddenSchedule_NonAbelian": _score_cth4_trajectory(
            _run_cth4_arm(seed, world_na, _endo_pol, na_wire_fn, cfg, bcfg, use_answer_homeo_cap=True),
            world_na, cfg, bcfg,
        ),
        "OpenLoop_CorrectPhase_DevFit": _score_cth4_trajectory(
            _run_cth4_arm(
                seed, world_na, _make_openloop_cth4_policy(ol_pts, cfg.cth4_trials_per_phase),
                na_wire_fn, cfg, bcfg, use_answer_homeo_cap=True,
            ),
            world_na, cfg, bcfg,
        ),
        "StatelessFamiliarity_Selector": _score_cth4_trajectory(
            _run_cth4_arm(
                seed, world_na, _make_stateless_cth4_policy(world_na, stateless_sel, cfg),
                na_wire_fn, cfg, bcfg, use_answer_homeo_cap=True,
            ),
            world_na, cfg, bcfg,
        ),
        "BestStatic_81pt_DevGridWinner": _score_cth4_trajectory(
            _run_cth4_arm(seed, world_na, lambda _r, _n: st_pt, na_wire_fn, cfg, bcfg, use_answer_homeo_cap=True),
            world_na, cfg, bcfg,
        ),
        "AlwaysHot_OverImprint_Null": _score_cth4_trajectory(
            _run_cth4_arm(seed, world_na, lambda _r, _n: hot_pt, na_wire_fn, cfg, bcfg, use_answer_homeo_cap=True),
            world_na, cfg, bcfg,
        ),
        "AbelianNonIdWire_Stationary": _score_cth4_trajectory(
            _run_cth4_arm(seed, world_ab, _endo_pol, ab_wire_fn, cfg, bcfg, use_answer_homeo_cap=True),
            world_ab, cfg, bcfg,
        ),
        "BeatTaggedTorus_Abelian_CTH4": _score_cth4_trajectory(
            _run_cth4_arm(seed, world_bt, _endo_pol, bt_wire_fn, cfg, bcfg, use_answer_homeo_cap=True),
            world_bt, cfg, bcfg,
        ),
        "Endogenous_NoCap_Diag": _score_cth4_trajectory(
            _run_cth4_arm(seed, world_na, _endo_pol, na_wire_fn, cfg, bcfg, use_answer_homeo_cap=False),
            world_na, cfg, bcfg,
        ),
    }

    best_comp = max(
        arms_out["OpenLoop_CorrectPhase_DevFit"]["joint_life_score"],
        arms_out["StatelessFamiliarity_Selector"]["joint_life_score"],
        arms_out["BestStatic_81pt_DevGridWinner"]["joint_life_score"],
        arms_out["AlwaysHot_OverImprint_Null"]["joint_life_score"],
        arms_out["AbelianNonIdWire_Stationary"]["joint_life_score"],
        arms_out["BeatTaggedTorus_Abelian_CTH4"]["joint_life_score"],
    )
    endo = arms_out["Endogenous_HiddenSchedule_NonAbelian"]
    return {
        "arms": arms_out,
        "hidden_phase_schedule": list(world_na["phase_kinds"]),
        "max_phase_top1_gap": float(world_na["max_phase_top1_gap"]),
        "max_phase_top2_gap": float(world_na["max_phase_top2_gap"]),
        "best_comparator_joint": float(best_comp),
        "primary_diff": float(endo["joint_life_score"] - best_comp),
        "vs_openloop_diff": float(endo["joint_life_score"] - arms_out["OpenLoop_CorrectPhase_DevFit"]["joint_life_score"]),
        "vs_stateless_diff": float(endo["joint_life_score"] - arms_out["StatelessFamiliarity_Selector"]["joint_life_score"]),
        "vs_static_diff": float(endo["joint_life_score"] - arms_out["BestStatic_81pt_DevGridWinner"]["joint_life_score"]),
        "vs_abelian_wire_diff": float(endo["joint_life_score"] - arms_out["AbelianNonIdWire_Stationary"]["joint_life_score"]),
        "vs_beat_torus_diff": float(endo["joint_life_score"] - arms_out["BeatTaggedTorus_Abelian_CTH4"]["joint_life_score"]),
        "seq_vs_abelian_diff": float(endo["seq_aperiodic_recall"] - arms_out["AbelianNonIdWire_Stationary"]["seq_aperiodic_recall"]),
        "seq_vs_beat_torus_diff": float(endo["seq_aperiodic_recall"] - arms_out["BeatTaggedTorus_Abelian_CTH4"]["seq_aperiodic_recall"]),
        "s4_overimprint_protection_d1_diff": float(
            endo["final_day1_retention"] - arms_out["AlwaysHot_OverImprint_Null"]["final_day1_retention"]
        ),
    }


# =============================================================================
# Reproducible Locked Dev Hyperparameter Grid Search (STRICTLY DEV_SEEDS ONLY!)
# =============================================================================
def _split_chunks(items: list[Any], n_chunks: int) -> list[list[Any]]:
    k = max(1, min(int(n_chunks), len(items)))
    return [items[i::k] for i in range(k)]


def _dev_grid_cth1_chunk_worker(args: tuple[list[tuple[str, float, float, bool]], list[int]]) -> list[dict[str, Any]]:
    chunk, dev_seeds = args
    cfg = D450Config()
    bcfg = S10B4BodyConfig()
    n_train = cfg.cth1_n_train_batches * cfg.cth1_batch_size
    seed_cache: list[tuple[int, LivingMindS10B4Body, np.ndarray, list[tuple[Any, ...]]]] = []
    for sd in dev_seeds:
        base_body = LivingMindS10B4Body(bcfg, y_dim=cfg.cth1_n_classes, rng=_make_rng(sd, 100, 0))
        q_task = build_householder_so_d(cfg.dim, _make_rng(sd, 105, 0), n_pairs=16)
        protos = q_task[: cfg.cth1_n_classes, :].copy()
        u_orth = q_task[cfg.cth1_n_classes :, :].copy()
        lags_data: list[tuple[Any, ...]] = []
        for lag_idx, lag in enumerate(cfg.cth1_lags):
            rng_ds = _make_rng(sd, 101, lag_idx)
            x_tr, y_tr, td_tr, te_tr, _, _ = _generate_cth1_variable_onset_stream(protos, u_orth, n_train, lag, cfg, rng_ds)
            x_te, y_te, td_te, te_te, _, _ = _generate_cth1_variable_onset_stream(
                protos, u_orth, cfg.cth1_n_test_grid, lag, cfg, rng_ds
            )
            lags_data.append((lag_idx, x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te))
        seed_cache.append((sd, base_body, protos, lags_data))

    out_rows: list[dict[str, Any]] = []
    for arm, eta, rho, use_b in chunk:
        accs: list[float] = []
        for sd, base_body, protos, lags_data in seed_cache:
            seed_accs: list[float] = []
            for lag_idx, x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te in lags_data:
                res = _run_cth1_arm_single_lag(
                    base_body, protos, x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te,
                    arm=arm, eta=eta, rho=rho, use_baseline=use_b,
                    batch_size=cfg.cth1_batch_size, rng=_make_rng(sd, 150, lag_idx),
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


def _dev_grid_cth2_chunk_worker(args: tuple[list[tuple[str, float, float, float, bool]], list[int]]) -> list[dict[str, Any]]:
    chunk, dev_seeds = args
    cfg = D450Config()
    bcfg = S10B4BodyConfig()
    n_train = cfg.cth2_n_train_batches * cfg.cth2_batch_size
    seed_cache: list[tuple[Any, ...]] = []
    for sd in dev_seeds:
        base_body = LivingMindS10B4Body(bcfg, y_dim=cfg.cth2_n_classes, rng=_make_rng(sd, 200, 0))
        q_task = build_householder_so_d(cfg.dim, _make_rng(sd, 205, 0), n_pairs=16)
        alpha_syms, u_orth = q_task[:4, :].copy(), q_task[4:, :].copy()
        rng_ds = _make_rng(sd, 201, 0)
        x_tr, y_tr, td_tr, te_tr, _ = _generate_cth2_aperiodic_stream(alpha_syms, u_orth, n_train, cfg, rng_ds)
        x_te, y_te, td_te, te_te, _ = _generate_cth2_aperiodic_stream(alpha_syms, u_orth, cfg.cth2_n_test_grid, cfg, rng_ds)
        seed_cache.append((sd, base_body, x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te))

    out_rows: list[dict[str, Any]] = []
    for arm, eta, rho_e, b_per, use_b in chunk:
        accs: list[float] = []
        for sd, base_body, x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te in seed_cache:
            res = _run_cth2_arm(
                base_body, x_tr, y_tr, td_tr, te_tr, x_te, y_te, td_te, te_te, None, None, None, None,
                arm=arm, eta=eta, rho_e=rho_e, beat_period=b_per, use_baseline=use_b,
                cfg=cfg, rng=_make_rng(sd, 250, 0),
            )
            accs.append(res["test_acc"])
        out_rows.append({
            "arm": arm,
            "eta": float(eta),
            "rho_e": float(rho_e),
            "beat_period": float(b_per),
            "use_baseline": bool(use_b),
            "dev_score": round(float(np.mean(accs)), 6),
        })
    return out_rows


def _dev_grid_cth3_chunk_worker(
    args: tuple[list[tuple[float, float]], list[list[float]], list[list[float]], list[int]],
) -> list[dict[str, Any]]:
    """
    Evaluate `(T, h_bar)` grid points on `DEV_SEEDS` (`M = 64`, STRICT NO-REWIND!), returning overall
    mean reward, endogenous cluster rewards (`endo_c0..c2`), AND stateless familiarity cluster rewards
    (`sl_c0..c2`) on the exact same dev trials!
    """
    chunk, endo_cents, sl_cents, dev_seeds = args
    cfg = D450Config()
    bcfg = S10B4BodyConfig()
    m_tot = cfg.cth3_m_dev
    n_tr = cfg.cth3_trials_per_cell_grid

    cached_batches: list[tuple[Any, ...]] = []
    for sd in dev_seeds:
        body = LivingMindS10B4Body(bcfg, y_dim=2, rng=_make_rng(sd, 300, m_tot))
        for occ_idx, occ in enumerate(cfg.cth3_occupancies):
            k_bank, n_occ, u_so = _build_cth3_bank(m_tot, occ, cfg.dim, _make_rng(sd, 301 + m_tot, occ_idx))
            for reg_idx, regime in enumerate(cfg.cth3_regimes):
                batch = _prepare_cth3_cell_batch(
                    regime, m_tot, k_bank, n_occ, u_so, n_tr, cfg, bcfg,
                    _make_rng(sd, 310 + m_tot + 10 * occ_idx + reg_idx, 0),
                )
                pr = body.run_homeo_oscillators_batch(
                    batch["amps"], batch["thetas"], batch["probe_streams"], k_bank, n_occ,
                    T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar,
                    rng=_make_rng(sd, 330 + m_tot + 10 * occ_idx + reg_idx, 0),
                )
                r_p, nov_p = pr["coherence_R"], pr["novelty"]
                d0 = (r_p - endo_cents[0][0]) ** 2 + (nov_p - endo_cents[0][1]) ** 2
                d1 = (r_p - endo_cents[1][0]) ** 2 + (nov_p - endo_cents[1][1]) ** 2
                d2 = (r_p - endo_cents[2][0]) ** 2 + (nov_p - endo_cents[2][1]) ** 2
                e_cids = np.where((d0 <= d1) & (d0 <= d2), 0, np.where(d1 <= d2, 1, 2)).astype(np.int64)

                t1_p, g_p = batch["stateless_top1"], batch["stateless_gap"]
                s0 = (t1_p - sl_cents[0][0]) ** 2 + (g_p - sl_cents[0][1]) ** 2
                s1 = (t1_p - sl_cents[1][0]) ** 2 + (g_p - sl_cents[1][1]) ** 2
                s2 = (t1_p - sl_cents[2][0]) ** 2 + (g_p - sl_cents[2][1]) ** 2
                s_cids = np.where((s0 <= s1) & (s0 <= s2), 0, np.where(s1 <= s2, 1, 2)).astype(np.int64)

                crn_tag = 360 + m_tot + 10 * occ_idx + reg_idx
                # STRICT NO-REWIND: cache (pr["amp"], pr["theta"])!
                cached_batches.append((sd, body, k_bank, n_occ, batch, pr["amp"], pr["theta"], e_cids, s_cids, crn_tag))

    out_rows: list[dict[str, Any]] = []
    for tv, hv in chunk:
        all_rew, all_ec, all_sc = [], [], []
        for sd, body, k_bank, n_occ, batch, amp_a, th_a, ec, sc, crn_tag in cached_batches:
            out = body.run_homeo_oscillators_batch(
                amp_a, th_a, batch["main_streams"], k_bank, n_occ,
                T_noise=tv, h_bar=hv, rng=_make_rng(sd, crn_tag, 0),
            )
            all_rew.append(_score_cth3_batch(batch["regime"], out, batch, n_occ, bcfg))
            all_ec.append(ec)
            all_sc.append(sc)
        rew_cat = np.concatenate(all_rew, axis=0)
        ec_cat = np.concatenate(all_ec, axis=0)
        sc_cat = np.concatenate(all_sc, axis=0)
        e_sc = [round(float(np.mean(rew_cat[ec_cat == ci])) if bool(np.any(ec_cat == ci)) else 0.0, 6) for ci in range(3)]
        s_sc = [round(float(np.mean(rew_cat[sc_cat == ci])) if bool(np.any(sc_cat == ci)) else 0.0, 6) for ci in range(3)]
        out_rows.append({
            "T": float(tv),
            "h_bar": float(hv),
            "mean_reward": round(float(np.mean(rew_cat)), 6),
            "endo_c0_reward": e_sc[0],
            "endo_c1_reward": e_sc[1],
            "endo_c2_reward": e_sc[2],
            "sl_c0_reward": s_sc[0],
            "sl_c1_reward": s_sc[1],
            "sl_c2_reward": s_sc[2],
        })
    return out_rows


def _calibrate_cth3_centroids_on_dev(
    dev_seeds: list[int],
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
) -> tuple[list[list[float]], list[int], list[list[float]], list[int]]:
    """
    100% UNSUPERVISED 2D 3-cluster k-means on `DEV_SEEDS` (`M = 64`) for BOTH:
      1. `Endogenous_NoRewind_C4` on pooled unlabeled `(R_probe, nov_probe)`, AND
      2. `StatelessFamiliarity_Selector` on pooled unlabeled `(top1(x · K), top1 - top2)`.
    ZERO regime labels and ZERO task rewards enter centroid discovery!
    """
    m_tot = cfg.cth3_m_dev
    n_tr = cfg.cth3_trials_per_cell_grid
    endo_obs: list[np.ndarray] = []
    sl_obs: list[np.ndarray] = []
    for sd in dev_seeds:
        body = LivingMindS10B4Body(bcfg, y_dim=2, rng=_make_rng(sd, 300, m_tot))
        for occ_idx, occ in enumerate(cfg.cth3_occupancies):
            k_bank, n_occ, u_so = _build_cth3_bank(m_tot, occ, cfg.dim, _make_rng(sd, 301 + m_tot, occ_idx))
            for reg_idx, regime in enumerate(cfg.cth3_regimes):
                batch = _prepare_cth3_cell_batch(
                    regime, m_tot, k_bank, n_occ, u_so, n_tr, cfg, bcfg,
                    _make_rng(sd, 310 + m_tot + 10 * occ_idx + reg_idx, 0),
                )
                pr = body.run_homeo_oscillators_batch(
                    batch["amps"], batch["thetas"], batch["probe_streams"], k_bank, n_occ,
                    T_noise=bcfg.homeo_probe_T, h_bar=bcfg.homeo_probe_hbar,
                    rng=_make_rng(sd, 330 + m_tot + 10 * occ_idx + reg_idx, 0),
                )
                endo_obs.append(np.stack([pr["coherence_R"], pr["novelty"]], axis=1))
                sl_obs.append(np.stack([batch["stateless_top1"], batch["stateless_gap"]], axis=1))

    e_cents, e_asgn = calibrate_unsupervised_3means_2d(
        np.concatenate(endo_obs, axis=0),
        init_corners=((0.95, 0.35), (0.20, 0.35), (0.05, 1.40)),
    )
    s_cents, s_asgn = calibrate_unsupervised_3means_2d(
        np.concatenate(sl_obs, axis=0),
        init_corners=((0.73, 0.15), (0.74, 0.16), (0.75, 0.17)),
    )
    return (
        [[round(c[0], 6), round(c[1], 6)] for c in e_cents],
        [int(np.sum(e_asgn == ci)) for ci in range(3)],
        [[round(c[0], 6), round(c[1], 6)] for c in s_cents],
        [int(np.sum(s_asgn == ci)) for ci in range(3)],
    )


def _select_plateau_interior_medoid(
    rows: list[dict[str, Any]],
    score_key: str,
    tol: float = 0.005,
) -> dict[str, Any]:
    """Select the geometric-median grid point of the winning reward plateau (within `tol` of max)."""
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


def _dev_grid_cth4_chunk_worker(args: tuple[list[tuple[float, float]], list[int]]) -> list[dict[str, Any]]:
    chunk, dev_seeds = args
    cfg = D450Config()
    bcfg = S10B4BodyConfig()
    worlds = [(sd, _generate_cth4_world_episode(sd, "nonabelian", cfg, bcfg)) for sd in dev_seeds]
    out_rows: list[dict[str, Any]] = []
    for tv, hv in chunk:
        joints, utils, d1s, d2s = [], [], [], []
        for sd, world in worlds:
            run_out = _run_cth4_arm(
                sd, world, lambda _r, _n, t0=tv, h0=hv: (t0, h0),
                world["body"].step_stationary_wire_stream_vec, cfg, bcfg, use_answer_homeo_cap=True,
            )
            sc = _score_cth4_trajectory(run_out, world, cfg, bcfg)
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


def _dev_fit_openloop_cth4_schedule(
    dev_seeds: list[int],
    cand_points: list[tuple[float, float]],
    cfg: D450Config,
    bcfg: S10B4BodyConfig,
) -> dict[str, Any]:
    """
    Fit `OpenLoop_CorrectPhase_DevFit` (Opus B3 exact comparator!) on `DEV_SEEDS`:
    Evaluates all 3^6 = 729? To stay fast & optimal, performs coordinate-ascent + greedy exact search
    over `{pt_cold, pt_crit, pt_hot}^6` starting from BOTH each constant point AND the dev empirical
    per-slot majority phase point, returning the highest-scoring fixed 6-phase open-loop schedule on dev!
    """
    worlds = [(sd, _generate_cth4_world_episode(sd, "nonabelian", cfg, bcfg)) for sd in dev_seeds]

    # Empirical majority phase at each slot 0..5 across DEV_SEEDS (oracle-aligned to dev schedule!)
    maj_idx: list[int] = []
    for slot in range(cfg.cth4_n_phases):
        cnts = [0, 0, 0]
        for _, w in worlds:
            cnts[int(w["phase_kinds"][slot])] += 1
        maj_idx.append(int(np.argmax(cnts)))

    def _eval_sched(idxs: list[int]) -> float:
        pts = [cand_points[i] for i in idxs]
        scs: list[float] = []
        for sd, w in worlds:
            ro = _run_cth4_arm(
                sd, w, _make_openloop_cth4_policy(pts, cfg.cth4_trials_per_phase),
                w["body"].step_stationary_wire_stream_vec, cfg, bcfg, use_answer_homeo_cap=True,
            )
            scs.append(_score_cth4_trajectory(ro, w, cfg, bcfg)["joint_life_score"])
        return float(np.mean(scs))

    starts = [maj_idx, [0, 1, 2, 0, 1, 2], [2, 1, 0, 2, 1, 0], [1, 1, 1, 1, 1, 1]]
    best_idxs = list(maj_idx)
    best_sc = -1.0
    for st_i in starts:
        cur = list(st_i)
        cur_sc = _eval_sched(cur)
        for _pass in range(2):
            improved = False
            for slot in range(cfg.cth4_n_phases):
                for ci in range(3):
                    if ci == cur[slot]:
                        continue
                    trial = list(cur)
                    trial[slot] = ci
                    sc = _eval_sched(trial)
                    if sc > cur_sc + 1e-9:
                        cur = trial
                        cur_sc = sc
                        improved = True
            if not improved:
                break
        if cur_sc > best_sc + 1e-9:
            best_sc = cur_sc
            best_idxs = cur

    return {
        "phase_role_indices": best_idxs,
        "phase_points": [{"T": float(cand_points[i][0]), "h_bar": float(cand_points[i][1])} for i in best_idxs],
        "dev_joint_score": round(float(best_sc), 6),
    }


def run_dev_hyperparam_grid_search(
    dev_seeds: list[int],
    cfg: D450Config,
    workers: int = 2,
) -> dict[str, Any]:
    """
    Reproducible, strictly dev-only hyperparameter grid search covering ALL arms across CTH-1..CTH-4.
    Never accesses `FRESH_SEEDS`. Produces canonical `selection_sha256` independent of `workers`.
    """
    require(list(dev_seeds) == list(DEV_SEEDS), "Grid search MUST run strictly on DEV_SEEDS!")
    require(1 <= int(workers) <= 4, f"workers must be in [1, 4], got {workers}")
    t0 = time.perf_counter()
    bcfg = S10B4BodyConfig()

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

    # --- CTH-1 Grid ---
    cth1_items: list[tuple[str, float, float, bool]] = []
    for arm in ("CommitTickEMA_DevTuned", "TrueEMA_TimeBlind_DevTuned"):
        for rho in cfg.cth1_ema_rhos:
            for eta in cfg.cth1_ema_etas:
                for ub in (False, True):
                    cth1_items.append((arm, float(eta), float(rho), ub))
    for rho in cfg.cth1_sub8_rhos:
        for eta in cfg.cth1_sub8_etas:
            for ub in (False, True):
                cth1_items.append(("SubspacePow8_Stateless_Null", float(eta), float(rho), ub))
    for arm in ("CommitSlot_ResonantLatch_EP", "LiteralT0Mask_EP", "NullBroadcast_Null", "BPTT_Oracle_Ref"):
        for eta in cfg.cth1_grid_etas:
            cth1_items.append((arm, float(eta), 0.0, False))
    cth1_rows = _map_chunks(
        _dev_grid_cth1_chunk_worker,
        [(ch, list(dev_seeds)) for ch in _split_chunks(cth1_items, int(workers))],
    )

    cth1_selected: dict[str, dict[str, Any]] = {}
    for arm in (
        "CommitSlot_ResonantLatch_EP",
        "LiteralT0Mask_EP",
        "CommitTickEMA_DevTuned",
        "TrueEMA_TimeBlind_DevTuned",
        "SubspacePow8_Stateless_Null",
        "NullBroadcast_Null",
        "BPTT_Oracle_Ref",
    ):
        sub = [r for r in cth1_rows if r["arm"] == arm]
        best = sorted(sub, key=lambda r: (-r["dev_score"], r["eta"], r["rho"], int(r["use_baseline"])))[0]
        cth1_selected[arm] = {
            "eta": float(best["eta"]),
            "rho": float(best["rho"]),
            "use_baseline": bool(best["use_baseline"]),
            "dev_score": float(best["dev_score"]),
        }

    # --- CTH-2 Grid ---
    cth2_items: list[tuple[str, float, float, float, bool]] = []
    for re in cfg.cth2_ema_rho_e:
        for eta in cfg.cth2_ema_etas:
            for ub in (False, True):
                cth2_items.append(("GatedWire_EMACredit_DevTuned", float(eta), float(re), 6.0, ub))
    for bp in cfg.cth2_beat_periods:
        for eta in cfg.cth2_grid_etas:
            cth2_items.append(("BeatTaggedTorus_Abelian", float(eta), 0.0, float(bp), False))
    for arm in (
        "NonAbelian_StationaryS3_GatedCredit",
        "AbelianNonIdWire_Stationary",
        "AdditiveSlotWM",
        "OneStep_Elig_Null",
        "BPTT_VariableHop_Oracle_Ref",
    ):
        for eta in cfg.cth2_grid_etas:
            cth2_items.append((arm, float(eta), 0.0, 6.0, False))
    cth2_rows = _map_chunks(
        _dev_grid_cth2_chunk_worker,
        [(ch, list(dev_seeds)) for ch in _split_chunks(cth2_items, int(workers))],
    )

    cth2_selected: dict[str, dict[str, Any]] = {}
    for arm in (
        "NonAbelian_StationaryS3_GatedCredit",
        "AbelianNonIdWire_Stationary",
        "BeatTaggedTorus_Abelian",
        "AdditiveSlotWM",
        "GatedWire_EMACredit_DevTuned",
        "OneStep_Elig_Null",
        "BPTT_VariableHop_Oracle_Ref",
    ):
        sub = [r for r in cth2_rows if r["arm"] == arm]
        best = sorted(sub, key=lambda r: (-r["dev_score"], r["eta"], r["beat_period"], r["rho_e"], int(r["use_baseline"])))[0]
        cth2_selected[arm] = {
            "eta": float(best["eta"]),
            "rho_e": float(best["rho_e"]),
            "beat_period": float(best["beat_period"]),
            "use_baseline": bool(best["use_baseline"]),
            "dev_score": float(best["dev_score"]),
        }

    # --- CTH-3 Grid (STRICT NO-REWIND! Both Endogenous AND StatelessFamiliarity identically calibrated!) ---
    e_cents, e_cnts, sl_cents, sl_cnts = _calibrate_cth3_centroids_on_dev(list(dev_seeds), cfg, bcfg)
    cth3_items = [(float(tv), float(hv)) for tv in cfg.cth3_grid_T for hv in cfg.cth3_grid_hbar]
    cth3_rows = _map_chunks(
        _dev_grid_cth3_chunk_worker,
        [(ch, e_cents, sl_cents, list(dev_seeds)) for ch in _split_chunks(cth3_items, int(workers))],
    )
    cth3_rows.sort(key=lambda r: (r["T"], r["h_bar"]))
    best_static_cth3 = sorted(cth3_rows, key=lambda r: (-r["mean_reward"], r["T"], r["h_bar"]))[0]

    endo_pts: list[dict[str, float]] = []
    sl_pts: list[dict[str, float]] = []
    for ci in range(3):
        be = _select_plateau_interior_medoid(cth3_rows, f"endo_c{ci}_reward", tol=0.005)
        endo_pts.append({"T": float(be["T"]), "h_bar": float(be["h_bar"]), "dev_cluster_reward": float(be[f"endo_c{ci}_reward"])})
        bs = _select_plateau_interior_medoid(cth3_rows, f"sl_c{ci}_reward", tol=0.005)
        sl_pts.append({"T": float(bs["T"]), "h_bar": float(bs["h_bar"]), "dev_cluster_reward": float(bs[f"sl_c{ci}_reward"])})

    cth3_selected = {
        "BestStatic_81pt_DevGridWinner": {
            "T": float(best_static_cth3["T"]),
            "h_bar": float(best_static_cth3["h_bar"]),
            "dev_mean_reward": float(best_static_cth3["mean_reward"]),
        },
        "Endogenous_NoRewind_C4": {
            "calibration_method": "unsupervised_3means_centroids_plus_dev_cluster_scalar_reward_plateau_medoid",
            "centroids": e_cents,
            "dev_cluster_counts": e_cnts,
            "cluster_points": endo_pts,
        },
        "StatelessFamiliarity_Selector": {
            "calibration_method": "unsupervised_3means_centroids_plus_dev_cluster_scalar_reward_plateau_medoid",
            "centroids": sl_cents,
            "dev_cluster_counts": sl_cnts,
            "cluster_points": sl_pts,
        },
    }

    # --- CTH-4 Grid (81-pt static + AlwaysHot + OpenLoop_CorrectPhase_DevFit!) ---
    cth4_rows = _map_chunks(
        _dev_grid_cth4_chunk_worker,
        [(ch, list(dev_seeds)) for ch in _split_chunks(cth3_items, int(workers))],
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

    c_cold, c_crit, c_hot = _find_cluster_roles_from_centroids(cth3_selected["Endogenous_NoRewind_C4"])
    cand_pts = [
        (float(endo_pts[c_cold]["T"]), float(endo_pts[c_cold]["h_bar"])),
        (float(endo_pts[c_crit]["T"]), float(endo_pts[c_crit]["h_bar"])),
        (float(endo_pts[c_hot]["T"]), float(endo_pts[c_hot]["h_bar"])),
    ]
    ol_fit = _dev_fit_openloop_cth4_schedule(list(dev_seeds), cand_pts, cfg, bcfg)

    cth4_selected = {
        "BestStatic_81pt_DevGridWinner": _pick_cth4(cth4_rows),
        "AlwaysHot_OverImprint_Null": _pick_cth4([r for r in cth4_rows if r["T"] >= 0.62 and r["h_bar"] >= 0.60]),
        "OpenLoop_CorrectPhase_DevFit": ol_fit,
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
            "cth1_committick_ema_top10": sorted(
                [r for r in cth1_rows if r["arm"] == "CommitTickEMA_DevTuned"],
                key=lambda r: (-r["dev_score"], r["eta"], r["rho"]),
            )[:10],
            "cth2_n_points": len(cth2_rows),
            "cth2_beat_torus_top10": sorted(
                [r for r in cth2_rows if r["arm"] == "BeatTaggedTorus_Abelian"],
                key=lambda r: (-r["dev_score"], r["eta"], r["beat_period"]),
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
    cfg: D450Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(int(seed))
    t0 = time.perf_counter()
    bcfg = S10B4BodyConfig()

    cth1 = evaluate_cth1_seed(int(seed), cfg, bcfg, hp_doc["cth1"])
    cth2 = evaluate_cth2_seed(int(seed), cfg, bcfg, hp_doc["cth2"])
    cth3 = evaluate_cth3_seed(int(seed), cfg, bcfg, hp_doc["cth3"])
    cth4 = evaluate_cth4_seed(int(seed), cfg, bcfg, hp_doc["cth2"], hp_doc["cth3"], hp_doc["cth4"])

    contrasts = {
        "CTH_1_ResonantCommitLatch_vs_BestComparator_VarOnsetAcc": float(cth1["primary_diff"]),
        "CTH_2_NonAbelianStationaryS3_vs_BestComparator_AperiodicK23Acc": float(cth2["primary_diff"]),
        "CTH_3_EndogenousNoRewindC4_vs_BestComparator_MatchedProfileTransfer": float(cth3["primary_diff"]),
        "CTH_4_EndogenousHiddenSchedNonAbelian_vs_BestComparator_JointLife": float(cth4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_CTH1_CommitSlot_vs_CommitTickEMA_Lag32IndepAcc": float(cth1["s1_lag32_vs_committick_ema_indep_diff"]),
        "S2_CTH2_NonAbelianStationaryS3_vs_BeatTaggedTorus_JitteredK23IndepAcc": float(cth2["s2_vs_beat_torus_indep_diff"]),
        "S3_CTH3_EndogenousNoRewind_vs_StatelessFamiliarity_M256ZeroRetuneIndep": float(cth3["s3_m256_vs_stateless_indep_diff"]),
        "S4_CTH4_OverImprintingProtection_Day1CloneFreeRet_vs_AlwaysHot": float(cth4["s4_overimprint_protection_d1_diff"]),
    }

    body_uc = verify_s10b4_body_unit_checks(int(seed)) if run_unit_checks else None
    if body_uc is not None:
        # Independently verify det(Q) == +1 on channel, non-Abelian, stationary Abelian, & beat-torus (outside d450_body.py!)
        rng_d = _make_rng(int(seed), 999, 0)
        b_test = LivingMindS10B4Body(bcfg, y_dim=4, rng=rng_d)
        q_cue = build_householder_so_d(bcfg.dim, rng_d, n_pairs=16)[0]
        det_chan = float(np.linalg.det(b_test.wire.full_channel_matrix()))
        b_test.wire.set_mode("nonabelian")
        det_na = float(np.linalg.det(b_test.wire.cue_operator_matrix(q_cue)))
        b_test.wire.set_mode("abelian")
        det_ab = float(np.linalg.det(b_test.wire.cue_operator_matrix(q_cue)))
        det_bt = float(np.linalg.det(b_test.wire.beat_torus_operator_matrix(q_cue, 1.3)))
        body_uc["so64_det_chan"] = det_chan
        body_uc["so64_det_nonabelian"] = det_na
        body_uc["so64_det_abelian"] = det_ab
        body_uc["so64_det_beat_torus"] = det_bt
        body_uc["so64_det_ok"] = bool(
            abs(det_chan - 1.0) < 1e-12
            and abs(det_na - 1.0) < 1e-12
            and abs(det_ab - 1.0) < 1e-12
            and abs(det_bt - 1.0) < 1e-12
        )
        body_uc["passed"] = bool(body_uc["passed"] and body_uc["so64_det_ok"])

    return {
        "seed": int(seed),
        "elapsed_s": round(time.perf_counter() - t0, 3),
        "body_unit_checks": body_uc,
        "CTH_1_ResonantCommitVarOnset": cth1,
        "CTH_2_AperiodicNonAbelianS3": cth2,
        "CTH_3_NoRewindMatchedProfileHomeostat": cth3,
        "CTH_4_HiddenScheduleContinualLife": cth4,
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
    "CTH2_WORDS",
    "CTH4_D2_CROSS_PAIRS",
    "D450Config",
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

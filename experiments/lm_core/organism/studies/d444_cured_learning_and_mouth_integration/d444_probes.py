"""
Stage S10-A2 (`d444_cured_learning_and_mouth_integration`) Benchmark Harness (`d444_probes.py`):
4 Pre-Registered Primary Confirmatory Rungs (`CLM-1..CLM-4`, Holm `m = 4`, `alpha = 0.05`),
6 Strictly Non-Duplicate Secondary Mechanistic Contrasts (`S1..S6`, Directional BH-FDR `m = 6`, `q = 0.05`),
Fully Reproducible Symmetric Dev Hyperparameter Grid Search (`run_dev_hyperparam_grid_search`),
and Deterministic Analytic / Construction Unit Checks (`run_analytic_unit_checks`).

Directly realizes Wave 23 Lean 4 Theorems 1, 2, & 3 (`LearningMouthAndAdaptiveHaltingLaws.lean`)
while eliminating every `d442` Blocker (`B1, B2`), Major (`M1-M6`), and Minor (`m1-m6`):
  - `CLM-1` (`LEARNING-1/2`, cures `d442 M3 & M4`): Exact settle-compute-matched Centered `+/-beta` EP
    (`14` epochs x `3` settles = `42` batch-settles) vs. `Uncentered_ComputeMatched_EP` (`21` epochs x `2`
    settles = `42` batch-settles), both tuned on a wide `6 x 6 = 36`-point `(beta, eta)` grid, PLUS
    an honest 5-point stationary `eps in {0.0, 0.3, 0.8, 1.6, 2.4}` dose-response sweep (`phase_advance=0`)
    and independently dev-tuned `StaticOverlay_DevTuned(eps=1.6)` (`S1`).
  - `CLM-2` (`LEARNING-3`, Wave 23 Thm 2, cures `d442 B2 + M5 + m6`): Continuous-target `64 -> 64`
    rank-`r = 8` `W_ear`-only MSE-EP with unlabeled pure-physics Oja/Stiefel manifold flow (`4,096 B` X,
    `0 B` Y, ZERO `svd`/`eigh`/`qr`, ZERO antipodal hard-coding) and IDENTICAL uniform isotropic weight
    decay `(1 - eta * lam) W_ear` across ALL arms, vs. total-byte-matched (`4,096 B` for `X + Y` combined =
    `4` exact denoised `(x, y)` pairs!) `Replay_Centroid_MatchedBytes` tuned on a wide `(eta, rf)` grid
    (`rf in {0.10, 0.25, 0.50, 0.67, 0.80, 0.90}`) with full extra replay compute (plus compute-matched
    variant, raw exemplar replay, naive EP, and `8,192 B` `2x`-byte Oracle ceiling!). `S2` isolates the
    4-D replay-blind complement `ker(Phi) subset U`; `S6` verifies Day-2 `U^perp` plasticity!
  - `CLM-3` (`MOUTH-1/3`, Wave 23 Thm 1, cures `d442 B1`): `6x` Zipf-skewed 2-block recurrent
    reverberation mouth (`J_fill, J_rare` under identical global-clock isotropic decay `exp(-eta * wd)`)
    scored on joint `(Zero-Input Silence x Sustained Rare-Word Reverberation Accuracy)` comparing
    `LocalSpecCap_EP_Mouth` (local per-row Gershgorin cap `<= 0.82 < 1.0`, ZERO `eigh`/`svd`) vs.
    `Uncapped_DevGrid_EtaWd` tuned across the exact same dense `7 x 10 = 70`-point `(eta, wd)` grid,
    PLUS `S3` rare-word reverberation at matched subcritical filler stability (`max_g_fill <= 0.82`),
    PLUS honest feedforward `Feedforward_MSE_EP_Mouth` calibration confirming MSE-EP self-limits when
    recurrent reverberation is not required!
  - `CLM-4` (Wave 23 Thm 3, cures `d442 M1 + M2`): Continuous hollow-inhibited `loheRHS` sphere
    competition (ZERO `n_lit = 2` trough!) on a `75%` Easy (`Delta=0.80`) + `25%` Hard (`Delta=0.10`)
    query stream (`p = 0.25 < pCrit`) with noisy rival head-starts (`r_rival/r_target in [1.8, 2.5]`)
    and IDENTICAL raw max-amplitude readout across ALL 4 arms (`Adaptive_LeaderContrast(c_min=0.72)` vs.
    `max(BestFixedT_DevSelected_MaxAmp, ZeroContrast_Cmin0_Ablation, FixedBudget_MeanT_MaxAmp)`), with
    independent RNG streams per arm and exhaustive dev sweep over every integer `t in [1, ceil(mean_t)]`!

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy — ZERO `scipy`, ZERO ML/autograd,
ZERO `pickle`, ZERO bare `assert`s).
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
from typing import Any, Mapping, Sequence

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

from d444_body import (  # noqa: E402
    LivingMindS10A2Body,
    S10A2BodyConfig,
    enforce_local_gershgorin_cap,
    verify_s10a2_body_unit_checks,
)
from d444_vault import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    ProductBundleFoldCoreArchive,
    _require,
    make_haar_so_d,
    pack_symbols_into_euclidean_mutant,
    row_l2_normalize,
    unit_vec,
    unpack_symbols_from_euclidean_mutant,
)

DEV_SEEDS: list[int] = [44401, 44402, 44403, 44404, 44405]
FRESH_SEEDS: list[int] = list(range(44411, 44431))

# Exact closed-form two-sided 95% Student-t critical values t_{0.975, df} (ZERO scipy.stats!)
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
    ("CLM_1_CenteredEP_vs_ComputeMatchedUncenteredEP_TestAcc", "CLM-1", "positive", "wilcoxon"),
    ("CLM_2_ProtectedOjaEP_vs_BestByteMatchedReplay_ContinualHMean", "CLM-2", "positive", "wilcoxon"),
    ("CLM_3_LocalSpecCapMouth_vs_UncappedDevGrid_JointSilenceReverb", "CLM-3", "positive", "wilcoxon"),
    ("CLM_4_AdaptiveLeaderContrast_vs_BestFixedOrZeroContrast_OverallAcc", "CLM-4", "positive", "wilcoxon"),
)

# 6 Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR m = 6, q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_CLM1_HardOff_vs_StaticOverlayEps16_TestAcc", "CLM-1", "positive"),
    ("S2_CLM2_ProtectedOja_vs_ReplayCentroid_KerPhiDay1Cos", "CLM-2", "positive"),
    ("S3_CLM3_LocalSpecCap_vs_UncappedBestSilent_RareReverbAcc", "CLM-3", "positive"),
    ("S4_CLM4_AdaptiveLeaderContrast_vs_BestFixedT_HardAcc", "CLM-4", "positive"),
    ("S5_CLM4_AdaptiveLeaderContrast_vs_ZeroContrastCmin0_OverallAcc", "CLM-4", "positive"),
    ("S6_CLM2_ProtectedOja_vs_ReplayCentroid_Day2UperpPlasticityCos", "CLM-2", "positive"),
)


@dataclass(frozen=True)
class D444Config:
    """Task geometry and symmetric dev search grids for Stage S10-A2 (`d444`)."""

    dim: int = 64
    d_outer: int = 16
    # CLM-1: Exact Compute-Matched Centered (14x3=42) vs Uncentered (21x2=42) + Honest 5-pt eps Sweep
    clm1_n_classes: int = 6
    clm1_in_dim: int = 16
    clm1_h_dim: int = 24
    clm1_modes_per_class: int = 3
    clm1_n_train: int = 180
    clm1_n_test: int = 240
    clm1_epochs_centered: int = 14        # 14 x 3 settles/batch = 42 batch-settles
    clm1_epochs_uncentered: int = 21      # 21 x 2 settles/batch = 42 exact matched batch-settles!
    clm1_batch_size: int = 18             # 10 batches/epoch
    clm1_obs_sigma: float = 0.25
    clm1_thermal_sigma: float = 0.18
    clm1_eps_sweep: tuple[float, ...] = (0.0, 0.3, 0.8, 1.6, 2.4)
    clm1_s1_overlay_eps: float = 1.60
    clm1_alpha_h: float = 1.25
    clm1_lambda4_h: float = 1.35
    clm1_alpha_y: float = 1.15
    clm1_lambda4_y: float = 1.35
    clm1_g_mouth: float = 0.42
    clm1_dt: float = 0.06
    clm1_train_settle_steps: int = 45
    clm1_test_settle_steps: int = 70
    clm1_fd_betas: tuple[float, ...] = (0.05, 0.10, 0.25, 0.50)
    clm1_grid_betas: tuple[float, ...] = (0.15, 0.30, 0.55, 0.90, 1.40, 2.20)
    clm1_grid_etas: tuple[float, ...] = (0.08, 0.18, 0.38, 0.70, 1.15, 1.85)
    # CLM-2: Wave 23 Thm 2 — 64->64 Rank-8 Oja/Stiefel vs Total-Byte-Matched (4,096 B X+Y) 4-Centroid Replay
    clm2_dim: int = 64
    clm2_rank: int = 8                    # Protected stores 8x64x8 = 4,096 B (X only); Replay stores 4x(64+64)x8 = 4,096 B (X+Y)!
    clm2_replay_pairs: int = 4            # Exact m = 4 < r = 8 (2*m = r, Rank-Nullity ker(Phi) dim = 4!)
    clm2_sig_x: float = 1.60
    clm2_sig_y: float = 0.85
    clm2_obs_sigma: float = 0.08
    clm2_mix_alpha: float = 0.70          # Wave 23 Thm 2(d) mixed update x_2 = alpha*u_par + beta*z_perp
    clm2_conflict_coeff: float = 0.70     # Conflicting Day-2 target weight on -V_d1 (unit-norm with +V_d2)
    clm2_d1_train_per_axis: int = 25
    clm2_d1_test_per_axis: int = 20
    clm2_d2_mix_train_per_axis: int = 16
    clm2_d2_pure_train_per_axis: int = 8
    clm2_d2_test_per_axis: int = 16
    clm2_batch_size: int = 16
    clm2_d1_epochs: int = 12
    clm2_d1_eta: float = 0.55
    clm2_d2_epochs: int = 12
    clm2_ep_beta: float = 0.25
    clm2_ep_dt: float = 0.10
    clm2_ep_steps: int = 18
    clm2_ep_g_mouth: float = 0.60
    clm2_wd_lambda: float = 0.006         # IDENTICAL uniform isotropic decay on ENTIRE W_ear across ALL arms!
    clm2_grid_etas: tuple[float, ...] = (0.08, 0.25, 0.55, 0.80, 1.80, 4.00, 6.00)
    clm2_grid_rfs: tuple[float, ...] = (0.02, 0.05, 0.15, 0.25, 0.50, 0.67, 0.80, 0.90)
    # CLM-3: Wave 23 Thm 1 — 6x Zipf-Skewed 2-Block Recurrent Reverberation vs Local Gershgorin Cap
    clm3_block_dim: int = 16
    clm3_n_words_per_block: int = 4
    clm3_zipf_skew: int = 6               # S = f_fill / f_rare = 6.0 > g_crit / g_min = 1.0 / 0.50 = 2.0!
    clm3_epochs: int = 30
    clm3_g_max: float = 0.82              # Local Gershgorin cap < g_crit = 1.0!
    clm3_train_noise: float = 0.45
    clm3_n_sil_trials: int = 20
    clm3_sil_steps: int = 240
    clm3_sil_thresh: float = 0.20
    clm3_n_rare_trials: int = 60
    clm3_imp_steps: int = 6
    clm3_rev_steps: int = 18
    clm3_rev_norm_thresh: float = 0.30
    clm3_rev_cos_thresh: float = 0.55
    clm3_grid_etas: tuple[float, ...] = (0.02, 0.05, 0.10, 0.20, 0.38, 0.70, 1.30)
    clm3_grid_wds: tuple[float, ...] = (0.008, 0.02, 0.05, 0.10, 0.20, 0.35, 0.55, 0.85, 1.30, 2.20, 4.00)
    # CLM-4: Wave 23 Thm 3 — Weighted 75/25 Easy/Hard Noisy Rival Head-Start Hollow loheRHS Halting
    clm4_k_osc: int = 8
    clm4_n_easy: int = 90                 # 75% Easy
    clm4_n_hard: int = 30                 # 25% Hard (exact p = 0.25 < pCrit!)
    clm4_delta_easy: float = 0.80
    clm4_delta_hard: float = 0.10
    clm4_h_rival: float = 0.20
    clm4_headstart_lo: float = 1.80
    clm4_headstart_hi: float = 2.50
    clm4_c_min_fixed: float = 0.72        # Fixed blind threshold (1 - 1/2.5 = 0.60 < 0.72!)
    clm4_dt: float = 0.15
    clm4_t_max: int = 260
    clm4_sigma_noise: float = 0.012
    # Analytic Unit Check Constants (carried forward cleanly into unit_checks!)
    uc_hollow_trials: int = 12
    uc_hollow_n_act_list: tuple[int, ...] = (1, 2, 8)
    uc_vault_n_pages: int = 8
    uc_vault_rows_per_page: int = 4
    uc_vault_query_sigma: float = 0.12


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> bool:
    if seed in DEV_SEEDS:
        return False
    if seed in FRESH_SEEDS:
        return True
    raise ValueError(f"Unregistered seed {seed}: must belong to DEV_SEEDS or FRESH_SEEDS!")


def _add_sphere_noise(x: np.ndarray, sigma: float, rng: np.random.Generator) -> np.ndarray:
    xu = unit_vec(x)
    if sigma <= 0.0:
        return xu
    u = rng.standard_normal(len(xu))
    u = u - float(np.dot(u, xu)) * xu
    un = float(np.linalg.norm(u))
    if un <= 1e-12:
        return xu
    return unit_vec(xu + float(sigma) * (u / un))


def _cos_sim(a: np.ndarray, b: np.ndarray) -> float:
    aa = np.asarray(a, dtype=np.float64).ravel()
    bb = np.asarray(b, dtype=np.float64).ravel()
    na = float(np.linalg.norm(aa))
    nb = float(np.linalg.norm(bb))
    if na <= 1e-15 or nb <= 1e-15:
        return 0.0
    return float(np.dot(aa, bb) / (na * nb))


def _one_hot_target(label: int, n_classes: int, scale: float = 1.05) -> np.ndarray:
    v = np.full(int(n_classes), -0.15 * float(scale), dtype=np.float64)
    v[int(label)] = float(scale)
    return v


def compute_selection_sha256(selected_payload: Mapping[str, Any]) -> str:
    """Canonical SHA-256 of the locked dev-selected hyperparameter payload (non-vacuously recomputable)."""
    canon = json.dumps(selected_payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(canon).hexdigest()


# =============================================================================
# RUNG CLM-1: Compute-Matched Centered +/-beta Finite-T EP & Honest eps Sweep
# =============================================================================
def _build_clm1_dataset(seed: int, cfg: D444Config) -> dict[str, Any]:
    rng_data = _make_rng(seed, 1, 10)
    rng_test = _make_rng(seed, 1, 20)
    C = int(cfg.clm1_n_classes)
    D = int(cfg.clm1_in_dim)
    M = int(cfg.clm1_modes_per_class)
    protos = row_l2_normalize(rng_data.standard_normal((M * C, D))) * 1.55

    X_tr, Y_tr, L_tr = [], [], []
    per_tr = cfg.clm1_n_train // C
    for c in range(C):
        for i in range(per_tr):
            X_tr.append(protos[M * c + (i % M)] + cfg.clm1_obs_sigma * rng_data.standard_normal(D))
            Y_tr.append(_one_hot_target(c, C, scale=1.05))
            L_tr.append(c)

    X_te, Y_te, L_te = [], [], []
    per_te = cfg.clm1_n_test // C
    for c in range(C):
        for i in range(per_te):
            X_te.append(protos[M * c + (i % M)] + cfg.clm1_obs_sigma * rng_test.standard_normal(D))
            Y_te.append(_one_hot_target(c, C, scale=1.05))
            L_te.append(c)

    max_ep = max(int(cfg.clm1_epochs_centered), int(cfg.clm1_epochs_uncentered))
    perm_order = [rng_data.permutation(len(X_tr)).tolist() for _ in range(max_ep)]
    bcfg = S10A2BodyConfig(
        dim=cfg.dim,
        d_outer=cfg.d_outer,
        ep_in_dim=D,
        ep_hidden_dim=cfg.clm1_h_dim,
        ep_out_dim=C,
        ep_alpha_h=cfg.clm1_alpha_h,
        ep_lambda4_h=cfg.clm1_lambda4_h,
        ep_alpha_y=cfg.clm1_alpha_y,
        ep_lambda4_y=cfg.clm1_lambda4_y,
        ep_dt=cfg.clm1_dt,
        ep_settle_steps=cfg.clm1_train_settle_steps,
        mouth_g_scale=cfg.clm1_g_mouth,
        mouth_col_cap_kappa=0.85,
        mouth_max_loop_gain=0.90,
    )
    init_bytes = LivingMindS10A2Body(bcfg, seed=seed + 101).to_bytes()
    return {
        "bcfg": bcfg,
        "init_bytes": init_bytes,
        "X_tr": np.stack(X_tr, axis=0),
        "Y_tr": np.stack(Y_tr, axis=0),
        "L_tr": np.asarray(L_tr, dtype=np.int64),
        "X_te": np.stack(X_te, axis=0),
        "Y_te": np.stack(Y_te, axis=0),
        "L_te": np.asarray(L_te, dtype=np.int64),
        "perm_order": perm_order,
    }


def _train_clm1_arm(
    ds: Mapping[str, Any],
    seed: int,
    cfg: D444Config,
    *,
    arm_stream_id: int,
    mode: str,
    n_epochs: int,
    overlay_eps: float,
    beta: float,
    eta: float,
    sign: float = 1.0,
) -> dict[str, float]:
    body = LivingMindS10A2Body.from_bytes(ds["init_bytes"])
    rng_arm = _make_rng(seed, 1, 100 + int(arm_stream_id))
    bs = int(cfg.clm1_batch_size)
    X_tr, Y_tr = ds["X_tr"], ds["Y_tr"]
    n_batch_settles = 0
    settles_per_batch = 3 if mode == "centered" else 2
    for ep in range(int(n_epochs)):
        order = ds["perm_order"][ep]
        for b0 in range(0, len(order), bs):
            bids = order[b0 : b0 + bs]
            g_b = body.compute_c1_ep_gradients_batch(
                X_tr[bids],
                Y_tr[bids],
                beta=float(beta),
                mode=mode,
                loss_type="mse",
                g_mouth=cfg.clm1_g_mouth,
                n_steps=cfg.clm1_train_settle_steps,
                dt=cfg.clm1_dt,
                thermal_sigma=cfg.clm1_thermal_sigma,
                rng_use=rng_arm,
                allow_overlay_leak_eps=float(overlay_eps),
            )
            n_batch_settles += settles_per_batch
            body.apply_c1_ep_step(
                g_b,
                eta=float(eta),
                sign=float(sign),
                enforce_mouth_caps=True,
                g_mouth=cfg.clm1_g_mouth,
                mouth_kappa=0.85,
                mouth_loop_cap=0.90,
            )

    _, Y_hat = body.settle_reciprocal_ep_batch(
        ds["X_te"],
        Y_tgt=None,
        g_mouth=cfg.clm1_g_mouth,
        n_steps=cfg.clm1_test_settle_steps,
        dt=cfg.clm1_dt,
        overlay_skew_eps=0.0,
    )
    preds = np.argmax(Y_hat, axis=1)
    test_acc = float(np.mean(preds == ds["L_te"]))
    test_mse = float(np.mean(np.sum((Y_hat - ds["Y_te"]) ** 2, axis=1)))
    return {
        "test_acc": test_acc,
        "test_mse": test_mse,
        "n_epochs": float(n_epochs),
        "total_batch_settles": float(n_batch_settles),
    }


def _exact_fd_ep_gradients(
    body: LivingMindS10A2Body,
    x: np.ndarray,
    y_tgt: np.ndarray,
    *,
    loss_type: str = "mse",
    g_mouth: float | None = None,
    eps_fd: float = 1e-5,
    settle_steps: int = 200,
) -> dict[str, np.ndarray]:
    """Exact central finite-difference gradient of `L(y*_0(theta), y_tgt)`."""

    def _loss_at() -> float:
        _, y0, _ = body.settle_reciprocal_ep(x, y_tgt=None, beta=0.0, g_mouth=g_mouth, n_steps=settle_steps, dt=0.06)
        if loss_type == "reward":
            return -float(np.dot(y0, y_tgt))
        return 0.5 * float(np.sum((y0 - y_tgt) ** 2))

    fd_K_ut = []
    for i in range(body.ep_h_dim):
        for j in range(i + 1, body.ep_h_dim):
            orig = float(body.K_fast[i, j])
            body.K_fast[i, j] = orig + eps_fd
            body.K_fast[j, i] = orig + eps_fd
            lp = _loss_at()
            body.K_fast[i, j] = orig - eps_fd
            body.K_fast[j, i] = orig - eps_fd
            lm = _loss_at()
            body.K_fast[i, j] = orig
            body.K_fast[j, i] = orig
            fd_K_ut.append((lp - lm) / (2.0 * eps_fd))

    fd_W = np.zeros_like(body.W_ear)
    for r in range(body.ep_h_dim):
        for c in range(body.ep_in_dim):
            orig = float(body.W_ear[r, c])
            body.W_ear[r, c] = orig + eps_fd
            lp = _loss_at()
            body.W_ear[r, c] = orig - eps_fd
            lm = _loss_at()
            body.W_ear[r, c] = orig
            fd_W[r, c] = (lp - lm) / (2.0 * eps_fd)

    fd_J = np.zeros_like(body.J_mouth)
    for r in range(body.ep_y_dim):
        for c in range(body.ep_h_dim):
            orig = float(body.J_mouth[r, c])
            body.J_mouth[r, c] = orig + eps_fd
            lp = _loss_at()
            body.J_mouth[r, c] = orig - eps_fd
            lm = _loss_at()
            body.J_mouth[r, c] = orig
            fd_J[r, c] = (lp - lm) / (2.0 * eps_fd)

    fd_bh = np.zeros_like(body.b_h)
    for r in range(body.ep_h_dim):
        orig = float(body.b_h[r])
        body.b_h[r] = orig + eps_fd
        lp = _loss_at()
        body.b_h[r] = orig - eps_fd
        lm = _loss_at()
        body.b_h[r] = orig
        fd_bh[r] = (lp - lm) / (2.0 * eps_fd)

    fd_by = np.zeros_like(body.b_y)
    for r in range(body.ep_y_dim):
        orig = float(body.b_y[r])
        body.b_y[r] = orig + eps_fd
        lp = _loss_at()
        body.b_y[r] = orig - eps_fd
        lm = _loss_at()
        body.b_y[r] = orig
        fd_by[r] = (lp - lm) / (2.0 * eps_fd)

    return {
        "fd_K_ut": np.asarray(fd_K_ut, dtype=np.float64),
        "fd_W": fd_W,
        "fd_J": fd_J,
        "fd_bh": fd_bh,
        "fd_by": fd_by,
    }


def _pack_ep_grad_vec(grads: Mapping[str, Any], h_dim: int) -> np.ndarray:
    gK = grads["g_K"]
    ut = [2.0 * float(gK[i, j]) for i in range(h_dim) for j in range(i + 1, h_dim)]
    return np.concatenate([
        np.asarray(ut, dtype=np.float64),
        np.asarray(grads["g_W"], dtype=np.float64).ravel(),
        np.asarray(grads["g_J"], dtype=np.float64).ravel(),
        np.asarray(grads["g_bh"], dtype=np.float64).ravel(),
        np.asarray(grads["g_by"], dtype=np.float64).ravel(),
    ])


def _pack_fd_grad_vec(fd: Mapping[str, np.ndarray]) -> np.ndarray:
    return np.concatenate([
        fd["fd_K_ut"].ravel(),
        fd["fd_W"].ravel(),
        fd["fd_J"].ravel(),
        fd["fd_bh"].ravel(),
        fd["fd_by"].ravel(),
    ])


def eval_clm1_centered_ep(seed: int, cfg: D444Config, hp_clm1: Mapping[str, Any]) -> dict[str, Any]:
    ds = _build_clm1_dataset(seed, cfg)
    # 1. Empirical O(beta^2) vs O(beta) scaling on this seed's body (genuine empirical physics check)
    body_g = LivingMindS10A2Body.from_bytes(ds["init_bytes"])
    x0, y0 = ds["X_tr"][0], ds["Y_tr"][0]
    fd = _exact_fd_ep_gradients(body_g, x0, y0, loss_type="mse", g_mouth=cfg.clm1_g_mouth, settle_steps=200)
    v_fd = _pack_fd_grad_vec(fd)
    fd_norm = max(1e-12, float(np.linalg.norm(v_fd)))

    beta_scaling: dict[str, dict[str, float]] = {}
    log_b, log_ec, log_eu = [], [], []
    for bf in cfg.clm1_fd_betas:
        gc = body_g.compute_c1_ep_gradients(x0, y0, beta=bf, mode="centered", g_mouth=cfg.clm1_g_mouth, n_steps=200)
        gu = body_g.compute_c1_ep_gradients(x0, y0, beta=bf, mode="uncentered", g_mouth=cfg.clm1_g_mouth, n_steps=200)
        vc = _pack_ep_grad_vec(gc, body_g.ep_h_dim)
        vu = _pack_ep_grad_vec(gu, body_g.ep_h_dim)
        ec = float(np.linalg.norm(vc - v_fd) / fd_norm)
        eu = float(np.linalg.norm(vu - v_fd) / fd_norm)
        beta_scaling[f"{bf:.2f}"] = {
            "centered_rel_err": ec,
            "uncentered_rel_err": eu,
            "centered_cos": _cos_sim(vc, v_fd),
            "uncentered_cos": _cos_sim(vu, v_fd),
        }
        log_b.append(math.log(bf))
        log_ec.append(math.log(max(ec, 1e-15)))
        log_eu.append(math.log(max(eu, 1e-15)))

    lb = np.asarray(log_b, dtype=np.float64)
    lb_c = lb - float(np.mean(lb))
    denom_lb = max(1e-12, float(np.dot(lb_c, lb_c)))
    slope_c = float(np.dot(lb_c, np.asarray(log_ec) - float(np.mean(log_ec))) / denom_lb)
    slope_u = float(np.dot(lb_c, np.asarray(log_eu) - float(np.mean(log_eu))) / denom_lb)
    ratio_010 = float(
        beta_scaling["0.10"]["uncentered_rel_err"] / max(1e-12, beta_scaling["0.10"]["centered_rel_err"])
    )

    # 2. Primary compute-matched arms (exact 420 total batch-settles = 42 settles/pass x 10 batches)
    bc, ec_eta = float(hp_clm1["HardOff_CenteredEP"]["beta"]), float(hp_clm1["HardOff_CenteredEP"]["eta"])
    bu, eu_eta = float(hp_clm1["Uncentered_ComputeMatched_EP"]["beta"]), float(hp_clm1["Uncentered_ComputeMatched_EP"]["eta"])
    bo, eo_eta = float(hp_clm1["StaticOverlay_DevTuned_Eps16"]["beta"]), float(hp_clm1["StaticOverlay_DevTuned_Eps16"]["eta"])

    arms = {
        "HardOff_CenteredEP": _train_clm1_arm(
            ds, seed, cfg, arm_stream_id=0, mode="centered", n_epochs=cfg.clm1_epochs_centered,
            overlay_eps=0.0, beta=bc, eta=ec_eta,
        ),
        "Uncentered_ComputeMatched_EP": _train_clm1_arm(
            ds, seed, cfg, arm_stream_id=1, mode="uncentered", n_epochs=cfg.clm1_epochs_uncentered,
            overlay_eps=0.0, beta=bu, eta=eu_eta,
        ),
        "StaticOverlay_DevTuned_Eps16": _train_clm1_arm(
            ds, seed, cfg, arm_stream_id=2, mode="centered", n_epochs=cfg.clm1_epochs_centered,
            overlay_eps=cfg.clm1_s1_overlay_eps, beta=bo, eta=eo_eta,
        ),
        "SignMutation_Null": _train_clm1_arm(
            ds, seed, cfg, arm_stream_id=3, mode="centered", n_epochs=cfg.clm1_epochs_centered,
            overlay_eps=0.0, beta=bc, eta=ec_eta, sign=-1.0,
        ),
    }

    # 3. Honest 5-point stationary eps dose-response sweep (phase_advance = 0, matched Centered beta, eta)
    eps_dose_response: dict[str, dict[str, float]] = {}
    for idx_e, eps_val in enumerate(cfg.clm1_eps_sweep):
        ek = f"{eps_val:.1f}"
        if abs(eps_val) < 1e-12:
            r_e = arms["HardOff_CenteredEP"]
        else:
            r_e = _train_clm1_arm(
                ds, seed, cfg, arm_stream_id=20 + idx_e, mode="centered", n_epochs=cfg.clm1_epochs_centered,
                overlay_eps=float(eps_val), beta=bc, eta=ec_eta,
            )
        # Also measure deterministic gradient cosine at beta = 0.25 for this eps
        ge = body_g.compute_c1_ep_gradients(
            x0, y0, beta=0.25, mode="centered", g_mouth=cfg.clm1_g_mouth, n_steps=160,
            allow_overlay_leak_eps=float(eps_val),
        )
        det_cos = _cos_sim(_pack_ep_grad_vec(ge, body_g.ep_h_dim), v_fd)
        eps_dose_response[ek] = {
            "eps": float(eps_val),
            "test_acc": float(r_e["test_acc"]),
            "test_mse": float(r_e["test_mse"]),
            "det_grad_cos_b025": float(det_cos),
        }

    return {
        "arms": arms,
        "eps_dose_response": eps_dose_response,
        "beta_scaling": beta_scaling,
        "slope_centered_obeta2": float(slope_c),
        "slope_uncentered_obeta1": float(slope_u),
        "ratio_unc_over_cent_010": float(ratio_010),
        "primary_diff": float(
            arms["HardOff_CenteredEP"]["test_acc"] - arms["Uncentered_ComputeMatched_EP"]["test_acc"]
        ),
        "s1_hardoff_vs_overlay16": float(
            arms["HardOff_CenteredEP"]["test_acc"] - eps_dose_response["1.6"]["test_acc"]
        ),
        "s1_hardoff_vs_overlay16_devtuned_ref": float(
            arms["HardOff_CenteredEP"]["test_acc"] - arms["StaticOverlay_DevTuned_Eps16"]["test_acc"]
        ),
    }


# =============================================================================
# RUNG CLM-2: Wave 23 Thm 2 — 64->64 Rank-8 Oja/Stiefel vs Total-Byte-Matched Replay
# =============================================================================
def _build_clm2_dataset(seed: int, cfg: D444Config) -> dict[str, Any]:
    rng = _make_rng(seed, 2, 10)
    D = int(cfg.clm2_dim)
    r = int(cfg.clm2_rank)
    m_rep = int(cfg.clm2_replay_pairs)
    Q_in = make_haar_so_d(D, rng)
    Q_out = make_haar_so_d(D, rng)

    U_true = Q_in[:, :r]               # 64 x 8 Day-1 subspace U
    U_perp = Q_in[:, r : 2 * r]        # 64 x 8 Day-2 mixed orthogonal subspace
    U_perp2 = Q_in[:, 2 * r : 3 * r]   # 64 x 8 Day-2 pure U^perp subspace
    V_d1 = Q_out[:, :r]                # 64 x 8 Day-1 continuous targets
    V_d2 = Q_out[:, r : 2 * r]         # 64 x 8 Day-2 mixed targets
    V_d2_pure = Q_out[:, 2 * r : 3 * r]

    sx, sy, sig_x = float(cfg.clm2_sig_x), float(cfg.clm2_sig_y), float(cfg.clm2_obs_sigma)
    X1_tr, Y1_tr, C1_tr = [], [], []
    X1_te, Y1_te, C1_te = [], [], []
    for k in range(r):
        for _ in range(cfg.clm2_d1_train_per_axis):
            X1_tr.append(sx * U_true[:, k] + sig_x * rng.standard_normal(D))
            Y1_tr.append(sy * V_d1[:, k])
            C1_tr.append(k)
        for _ in range(cfg.clm2_d1_test_per_axis):
            X1_te.append(sx * U_true[:, k] + sig_x * rng.standard_normal(D))
            Y1_te.append(sy * V_d1[:, k])
            C1_te.append(k)

    a_mix = float(cfg.clm2_mix_alpha)
    b_mix = math.sqrt(max(0.0, 1.0 - a_mix * a_mix))
    c_conf = float(cfg.clm2_conflict_coeff)
    c_nov = math.sqrt(max(0.0, 1.0 - c_conf * c_conf))
    X2_tr, Y2_tr = [], []
    X2_te, Y2_te = [], []
    X2p_te, Y2p_te = [], []
    for k in range(r):
        t_mix = sy * (-c_conf * V_d1[:, k] + c_nov * V_d2[:, k])
        t_pure = sy * V_d2_pure[:, k]
        for _ in range(cfg.clm2_d2_mix_train_per_axis):
            X2_tr.append(sx * (a_mix * U_true[:, k] + b_mix * U_perp[:, k]) + sig_x * rng.standard_normal(D))
            Y2_tr.append(t_mix)
        for _ in range(cfg.clm2_d2_pure_train_per_axis):
            X2_tr.append(sx * U_perp2[:, k] + sig_x * rng.standard_normal(D))
            Y2_tr.append(t_pure)
        for _ in range(cfg.clm2_d2_test_per_axis):
            X2_te.append(sx * (a_mix * U_true[:, k] + b_mix * U_perp[:, k]) + sig_x * rng.standard_normal(D))
            Y2_te.append(t_mix)
            X2p_te.append(sx * U_perp2[:, k] + sig_x * rng.standard_normal(D))
            Y2p_te.append(t_pure)

    X1_tr_m = np.ascontiguousarray(np.stack(X1_tr, axis=0), dtype=np.float64)
    Y1_tr_m = np.ascontiguousarray(np.stack(Y1_tr, axis=0), dtype=np.float64)
    C1_tr_v = np.asarray(C1_tr, dtype=np.int64)
    X1_te_m = np.ascontiguousarray(np.stack(X1_te, axis=0), dtype=np.float64)
    Y1_te_m = np.ascontiguousarray(np.stack(Y1_te, axis=0), dtype=np.float64)
    C1_te_v = np.asarray(C1_te, dtype=np.int64)
    X2_tr_m = np.ascontiguousarray(np.stack(X2_tr, axis=0), dtype=np.float64)
    Y2_tr_m = np.ascontiguousarray(np.stack(Y2_tr, axis=0), dtype=np.float64)
    X2_te_m = np.ascontiguousarray(np.stack(X2_te, axis=0), dtype=np.float64)
    Y2_te_m = np.ascontiguousarray(np.stack(Y2_te, axis=0), dtype=np.float64)
    X2p_te_m = np.ascontiguousarray(np.stack(X2p_te, axis=0), dtype=np.float64)
    Y2p_te_m = np.ascontiguousarray(np.stack(Y2p_te, axis=0), dtype=np.float64)

    # Reciprocal EP spine configured for 64 -> 64 -> 64 (W_ear-ONLY updates across ALL arms!)
    bcfg = S10A2BodyConfig(
        dim=D,
        d_outer=cfg.d_outer,
        ep_in_dim=D,
        ep_hidden_dim=D,
        ep_out_dim=D,
        ep_alpha_h=1.35,
        ep_lambda4_h=0.20,
        ep_alpha_y=1.25,
        ep_lambda4_y=0.20,
        ep_dt=cfg.clm2_ep_dt,
        ep_settle_steps=cfg.clm2_ep_steps,
        ep_beta=cfg.clm2_ep_beta,
        mouth_g_scale=cfg.clm2_ep_g_mouth,
        mouth_col_cap_kappa=2.0,
        mouth_max_loop_gain=0.90,
    )
    body = LivingMindS10A2Body(bcfg, seed=seed + 201)
    body.K_fast = np.zeros((D, D), dtype=np.float64)
    body.J_mouth = np.eye(D, dtype=np.float64)
    body.b_h = np.zeros(D, dtype=np.float64)
    body.b_y = np.zeros(D, dtype=np.float64)
    rng_w = _make_rng(seed, 2, 11)
    body.W_ear = np.ascontiguousarray(rng_w.standard_normal((D, D)) * (0.15 / math.sqrt(float(D))), dtype=np.float64)

    # Shared Day-1 MSE-EP training (W_ear ONLY!)
    rng_d1 = _make_rng(seed, 2, 12)
    bs = int(cfg.clm2_batch_size)
    for _ in range(cfg.clm2_d1_epochs):
        perm = rng_d1.permutation(len(X1_tr_m))
        for b0 in range(0, len(perm), bs):
            idx = perm[b0 : b0 + bs]
            g1 = body.compute_c1_ep_gradients_batch(
                X1_tr_m[idx], Y1_tr_m[idx], beta=cfg.clm2_ep_beta, mode="centered",
                loss_type="mse", g_mouth=cfg.clm2_ep_g_mouth, n_steps=cfg.clm2_ep_steps, dt=cfg.clm2_ep_dt,
            )
            body.apply_c1_ep_step(
                g1, eta=cfg.clm2_d1_eta, update_K=False, update_W=True, update_J=False,
                update_bh=False, update_by=False, protect_subspace=False, enforce_mouth_caps=False,
                weight_decay=True, weight_decay_lambda=cfg.clm2_wd_lambda,
            )

    # Unlabeled structure-agnostic Oja/Stiefel subspace learning (ZERO labels, ZERO svd/eigh/qr!)
    oja_info = body.fit_oja_protected_subspace(X1_tr_m, rank=r, seed=seed, n_steps=240, dt=0.18)
    U_hat = body.protected_U.copy()
    oja_rel_proj_err = float(
        np.linalg.norm((U_hat @ U_hat.T) - (U_true @ U_true.T), ord="fro") / math.sqrt(float(r))
    )

    # Exact denoised Day-1 (x, y) centroids: 4 pairs = 4 * (64+64) * 8 = 4,096 B (EXACT total-byte match!)
    n_pa = int(cfg.clm2_d1_train_per_axis)
    X_cen4 = np.ascontiguousarray(
        np.stack([np.mean(X1_tr_m[n_pa * k : n_pa * (k + 1)], axis=0) for k in range(m_rep)], axis=0),
        dtype=np.float64,
    )
    Y_cen4 = np.ascontiguousarray(
        np.stack([np.mean(Y1_tr_m[n_pa * k : n_pa * (k + 1)], axis=0) for k in range(m_rep)], axis=0),
        dtype=np.float64,
    )
    X_ex4 = np.ascontiguousarray(
        np.stack([X1_tr_m[n_pa * k] for k in range(m_rep)], axis=0),
        dtype=np.float64,
    )
    Y_ex4 = np.ascontiguousarray(
        np.stack([Y1_tr_m[n_pa * k] for k in range(m_rep)], axis=0),
        dtype=np.float64,
    )
    X_ora8 = np.ascontiguousarray(
        np.stack([np.mean(X1_tr_m[n_pa * k : n_pa * (k + 1)], axis=0) for k in range(r)], axis=0),
        dtype=np.float64,
    )
    Y_ora8 = np.ascontiguousarray(
        np.stack([np.mean(Y1_tr_m[n_pa * k : n_pa * (k + 1)], axis=0) for k in range(r)], axis=0),
        dtype=np.float64,
    )

    # Fixed Day-2 permutations for fair arm comparison
    rng_p = _make_rng(seed, 2, 30)
    d2_perms = [rng_p.permutation(len(X2_tr_m)).tolist() for _ in range(cfg.clm2_d2_epochs)]

    return {
        "d1_bytes": body.to_bytes(),
        "V_d1": V_d1,
        "oja_orth_err": float(oja_info["orth_err"]),
        "oja_rel_proj_err": oja_rel_proj_err,
        "prot_bytes_total": int(body.protected_basis_bytes()),
        "cen4_bytes_x": int(X_cen4.nbytes),
        "cen4_bytes_y": int(Y_cen4.nbytes),
        "cen4_bytes_total": int(X_cen4.nbytes + Y_cen4.nbytes),
        "ex4_bytes_total": int(X_ex4.nbytes + Y_ex4.nbytes),
        "ora8_bytes_total": int(X_ora8.nbytes + Y_ora8.nbytes),
        "X1_te": X1_te_m,
        "Y1_te": Y1_te_m,
        "C1_te": C1_te_v,
        "X2_tr": X2_tr_m,
        "Y2_tr": Y2_tr_m,
        "X2_te": X2_te_m,
        "Y2_te": Y2_te_m,
        "X2p_te": X2p_te_m,
        "Y2p_te": Y2p_te_m,
        "X_cen4": X_cen4,
        "Y_cen4": Y_cen4,
        "X_ex4": X_ex4,
        "Y_ex4": Y_ex4,
        "X_ora8": X_ora8,
        "Y_ora8": Y_ora8,
        "d2_perms": d2_perms,
    }


def _run_clm2_arm(
    ds: Mapping[str, Any],
    seed: int,
    cfg: D444Config,
    *,
    mode: str,
    eta: float,
    rf: float = 0.0,
) -> dict[str, float]:
    body = LivingMindS10A2Body.from_bytes(ds["d1_bytes"])
    X2_tr, Y2_tr = ds["X2_tr"], ds["Y2_tr"]
    bs = int(cfg.clm2_batch_size)
    rng_cm = _make_rng(seed, 2, 90)
    n_settle_batches = 0

    for ep in range(cfg.clm2_d2_epochs):
        order = ds["d2_perms"][ep]
        for b0 in range(0, len(order), bs):
            idx = order[b0 : b0 + bs]
            if mode == "prot":
                g_step = body.compute_c1_ep_gradients_batch(
                    X2_tr[idx], Y2_tr[idx], beta=cfg.clm2_ep_beta, mode="centered",
                    loss_type="mse", g_mouth=cfg.clm2_ep_g_mouth, n_steps=cfg.clm2_ep_steps, dt=cfg.clm2_ep_dt,
                )
                n_settle_batches += 1
                body.apply_c1_ep_step(
                    g_step, eta=float(eta), update_K=False, update_W=True, update_J=False,
                    update_bh=False, update_by=False, protect_subspace=True, enforce_mouth_caps=False,
                    weight_decay=True, weight_decay_lambda=cfg.clm2_wd_lambda,
                )
            elif mode == "naive":
                g_step = body.compute_c1_ep_gradients_batch(
                    X2_tr[idx], Y2_tr[idx], beta=cfg.clm2_ep_beta, mode="centered",
                    loss_type="mse", g_mouth=cfg.clm2_ep_g_mouth, n_steps=cfg.clm2_ep_steps, dt=cfg.clm2_ep_dt,
                )
                n_settle_batches += 1
                body.apply_c1_ep_step(
                    g_step, eta=float(eta), update_K=False, update_W=True, update_J=False,
                    update_bh=False, update_by=False, protect_subspace=False, enforce_mouth_caps=False,
                    weight_decay=True, weight_decay_lambda=cfg.clm2_wd_lambda,
                )
            elif mode in ("cen4", "ex4", "ora8"):
                # Full extra replay compute: Day-2 batch EP pass + full replay buffer EP pass!
                Xr = ds["X_cen4"] if mode == "cen4" else (ds["X_ex4"] if mode == "ex4" else ds["X_ora8"])
                Yr = ds["Y_cen4"] if mode == "cen4" else (ds["Y_ex4"] if mode == "ex4" else ds["Y_ora8"])
                g2 = body.compute_c1_ep_gradients_batch(
                    X2_tr[idx], Y2_tr[idx], beta=cfg.clm2_ep_beta, mode="centered",
                    loss_type="mse", g_mouth=cfg.clm2_ep_g_mouth, n_steps=cfg.clm2_ep_steps, dt=cfg.clm2_ep_dt,
                )
                gr = body.compute_c1_ep_gradients_batch(
                    Xr, Yr, beta=cfg.clm2_ep_beta, mode="centered",
                    loss_type="mse", g_mouth=cfg.clm2_ep_g_mouth, n_steps=cfg.clm2_ep_steps, dt=cfg.clm2_ep_dt,
                )
                n_settle_batches += 2
                g_mix = dict(g2)
                g_mix["g_W"] = (1.0 - float(rf)) * g2["g_W"] + float(rf) * gr["g_W"]
                body.apply_c1_ep_step(
                    g_mix, eta=float(eta), update_K=False, update_W=True, update_J=False,
                    update_bh=False, update_by=False, protect_subspace=False, enforce_mouth_caps=False,
                    weight_decay=True, weight_decay_lambda=cfg.clm2_wd_lambda,
                )
            elif mode == "cen4_cm":
                # Compute-matched single-pass replay: mixes Day-2 and replay samples inside one batch of size bs
                n_rep_b = max(1, min(bs - 1, int(round(float(rf) * bs))))
                n_d2_b = bs - n_rep_b
                d2_sub = idx[:n_d2_b]
                rep_ids = rng_cm.integers(0, len(ds["X_cen4"]), size=n_rep_b)
                X_comb = np.concatenate([X2_tr[d2_sub], ds["X_cen4"][rep_ids]], axis=0)
                Y_comb = np.concatenate([Y2_tr[d2_sub], ds["Y_cen4"][rep_ids]], axis=0)
                g_step = body.compute_c1_ep_gradients_batch(
                    X_comb, Y_comb, beta=cfg.clm2_ep_beta, mode="centered",
                    loss_type="mse", g_mouth=cfg.clm2_ep_g_mouth, n_steps=cfg.clm2_ep_steps, dt=cfg.clm2_ep_dt,
                )
                n_settle_batches += 1
                body.apply_c1_ep_step(
                    g_step, eta=float(eta), update_K=False, update_W=True, update_J=False,
                    update_bh=False, update_by=False, protect_subspace=False, enforce_mouth_caps=False,
                    weight_decay=True, weight_decay_lambda=cfg.clm2_wd_lambda,
                )
            else:
                raise ValueError(f"Unknown CLM-2 mode: {mode}")

    def _mean_cos(X: np.ndarray, Y_true: np.ndarray) -> float:
        _, Y_hat = body.settle_reciprocal_ep_batch(
            X, g_mouth=cfg.clm2_ep_g_mouth, n_steps=cfg.clm2_ep_steps + 6, dt=cfg.clm2_ep_dt
        )
        num = np.sum(Y_hat * Y_true, axis=1)
        den = np.linalg.norm(Y_hat, axis=1) * np.linalg.norm(Y_true, axis=1)
        return float(np.mean(num / np.maximum(den, 1e-12)))

    _, Y1_hat = body.settle_reciprocal_ep_batch(
        ds["X1_te"], g_mouth=cfg.clm2_ep_g_mouth, n_steps=cfg.clm2_ep_steps + 6, dt=cfg.clm2_ep_dt
    )
    # Scale-invariant 8-way continuous prototype retrieval accuracy on Day 1
    proto_scores = Y1_hat @ ds["V_d1"]  # (N_test, 8)
    d1_ret_acc = float(np.mean(np.argmax(proto_scores, axis=1) == ds["C1_te"]))

    d1_cos = _mean_cos(ds["X1_te"], ds["Y1_te"])
    m_rep = int(cfg.clm2_replay_pairs)
    ker_mask = ds["C1_te"] >= m_rep
    rep_mask = ds["C1_te"] < m_rep
    d1_rep_cos = _mean_cos(ds["X1_te"][rep_mask], ds["Y1_te"][rep_mask])
    d1_ker_cos = _mean_cos(ds["X1_te"][ker_mask], ds["Y1_te"][ker_mask])
    d2_cos = _mean_cos(ds["X2_te"], ds["Y2_te"])
    d2_perp_cos = _mean_cos(ds["X2p_te"], ds["Y2p_te"])

    c1_pos = max(0.0, d1_cos)
    c2_pos = max(0.0, d2_cos)
    hmean = float(2.0 * c1_pos * c2_pos / max(c1_pos + c2_pos, 1e-12))

    aux_bytes = (
        ds["prot_bytes_total"] if mode == "prot"
        else (0 if mode == "naive" else (ds["ora8_bytes_total"] if mode == "ora8" else ds["cen4_bytes_total"]))
    )
    return {
        "aux_total_bytes": float(aux_bytes),
        "d1_cos": d1_cos,
        "d1_rep_subspace_cos": d1_rep_cos,
        "d1_ker_phi_cos": d1_ker_cos,
        "d1_8way_retrieval_acc": d1_ret_acc,
        "d2_cos": d2_cos,
        "d2_uperp_plasticity_cos": d2_perp_cos,
        "harmonic_mean": hmean,
        "n_settle_batches": float(n_settle_batches),
    }


def eval_clm2_protected_oja_vs_replay(seed: int, cfg: D444Config, hp_clm2: Mapping[str, Any]) -> dict[str, Any]:
    ds = _build_clm2_dataset(seed, cfg)
    arms = {
        "Protected_Orth_EP": _run_clm2_arm(
            ds, seed, cfg, mode="prot", eta=float(hp_clm2["Protected_Orth_EP"]["eta"]),
        ),
        "Replay_Centroid_MatchedBytes": _run_clm2_arm(
            ds, seed, cfg, mode="cen4",
            eta=float(hp_clm2["Replay_Centroid_MatchedBytes"]["eta"]),
            rf=float(hp_clm2["Replay_Centroid_MatchedBytes"]["rf"]),
        ),
        "Replay_Centroid_ComputeMatched": _run_clm2_arm(
            ds, seed, cfg, mode="cen4_cm",
            eta=float(hp_clm2["Replay_Centroid_ComputeMatched"]["eta"]),
            rf=float(hp_clm2["Replay_Centroid_ComputeMatched"]["rf"]),
        ),
        "Replay_Exemplar_MatchedBytes": _run_clm2_arm(
            ds, seed, cfg, mode="ex4",
            eta=float(hp_clm2["Replay_Exemplar_MatchedBytes"]["eta"]),
            rf=float(hp_clm2["Replay_Exemplar_MatchedBytes"]["rf"]),
        ),
        "Naive_EP_DevTuned": _run_clm2_arm(
            ds, seed, cfg, mode="naive", eta=float(hp_clm2["Naive_EP_DevTuned"]["eta"]),
        ),
        "Replay_OracleFullSubspace_Ref": _run_clm2_arm(
            ds, seed, cfg, mode="ora8",
            eta=float(hp_clm2["Replay_OracleFullSubspace_Ref"]["eta"]),
            rf=float(hp_clm2["Replay_OracleFullSubspace_Ref"]["rf"]),
        ),
    }
    best_baseline_hm = max(
        arms["Replay_Centroid_MatchedBytes"]["harmonic_mean"],
        arms["Replay_Exemplar_MatchedBytes"]["harmonic_mean"],
        arms["Naive_EP_DevTuned"]["harmonic_mean"],
    )
    return {
        "oja_orth_err": float(ds["oja_orth_err"]),
        "oja_rel_proj_err": float(ds["oja_rel_proj_err"]),
        "byte_budget_receipt": {
            "protected_total_bytes": int(ds["prot_bytes_total"]),
            "protected_x_bytes": int(ds["prot_bytes_total"]),
            "protected_y_bytes": 0,
            "replay_centroid_x_bytes": int(ds["cen4_bytes_x"]),
            "replay_centroid_y_bytes": int(ds["cen4_bytes_y"]),
            "replay_centroid_total_bytes": int(ds["cen4_bytes_total"]),
            "replay_exemplar_total_bytes": int(ds["ex4_bytes_total"]),
            "oracle_8centroid_total_bytes": int(ds["ora8_bytes_total"]),
        },
        "arms": arms,
        "best_baseline_hmean": float(best_baseline_hm),
        "primary_diff": float(arms["Protected_Orth_EP"]["harmonic_mean"] - best_baseline_hm),
        "s2_ker_phi_diff": float(
            arms["Protected_Orth_EP"]["d1_ker_phi_cos"] - arms["Replay_Centroid_MatchedBytes"]["d1_ker_phi_cos"]
        ),
        "s6_uperp_plasticity_diff": float(
            arms["Protected_Orth_EP"]["d2_uperp_plasticity_cos"]
            - arms["Replay_Centroid_MatchedBytes"]["d2_uperp_plasticity_cos"]
        ),
    }


# =============================================================================
# RUNG CLM-3: Wave 23 Thm 1 — 6x Zipf-Skewed Recurrent Reverberation vs Local Cap
# =============================================================================
def _build_clm3_patterns(seed: int, cfg: D444Config) -> dict[str, Any]:
    rng = _make_rng(seed, 3, 1)
    Nb = int(cfg.clm3_block_dim)
    Kw = int(cfg.clm3_n_words_per_block)
    per_w = Nb // Kw

    def _mk(r: np.random.Generator) -> np.ndarray:
        perm = r.permutation(Nb)
        signs = r.choice([-1.0, 1.0], size=Nb)
        P = np.zeros((Kw, Nb), dtype=np.float64)
        inv_s = 1.0 / math.sqrt(float(per_w))
        for k in range(Kw):
            idx = perm[per_w * k : per_w * (k + 1)]
            P[k, idx] = signs[idx] * inv_s
        return np.ascontiguousarray(P, dtype=np.float64)

    P_fill = _mk(rng)
    P_rare = _mk(rng)
    P_fill_skew = np.ascontiguousarray(np.tile(P_fill, (int(cfg.clm3_zipf_skew), 1)), dtype=np.float64)
    return {"P_fill": P_fill, "P_rare": P_rare, "P_fill_skew": P_fill_skew}


def _run_clm3_recurrent_arm(
    pats: Mapping[str, Any],
    seed: int,
    cfg: D444Config,
    *,
    eta: float,
    wd: float,
    apply_local_cap: bool,
    sign: float = 1.0,
) -> dict[str, float]:
    bcfg = S10A2BodyConfig(
        rec_block_dim=cfg.clm3_block_dim,
        rec_g_max=cfg.clm3_g_max,
    )
    body = LivingMindS10A2Body(bcfg, seed=seed + 301)
    P_fill_skew = pats["P_fill_skew"]
    P_rare = pats["P_rare"]
    Nb = int(cfg.clm3_block_dim)
    Kw = float(cfg.clm3_n_words_per_block)

    rng_tr = _make_rng(seed, 3, 2)
    max_rl1_f = 0.0
    max_rl1_r = 0.0
    for _ in range(cfg.clm3_epochs):
        Xf = 0.90 * P_fill_skew + cfg.clm3_train_noise * rng_tr.standard_normal(P_fill_skew.shape)
        Xr = 0.90 * P_rare + cfg.clm3_train_noise * rng_tr.standard_normal(P_rare.shape)
        gf = body.compute_recurrent_block_ep_grad_batch(body.J_fill, Xf, P_fill_skew, norm_denom=Kw)
        gr = body.compute_recurrent_block_ep_grad_batch(body.J_rare, Xr, P_rare, norm_denom=Kw)
        st = body.step_recurrent_mouth_zipf(
            gf, gr, eta=float(eta), wd=float(wd), sign=float(sign),
            apply_local_cap=bool(apply_local_cap), g_max=cfg.clm3_g_max,
        )
        max_rl1_f = max(max_rl1_f, st["fill_max_row_l1"])
        max_rl1_r = max(max_rl1_r, st["rare_max_row_l1"])

    # Exact spectral radius diagnostic (strictly outside d444_body.py!)
    g_fill = float(np.max(np.linalg.eigvalsh(body.J_fill)))
    g_rare = float(np.max(np.linalg.eigvalsh(body.J_rare)))

    # 1. Zero-input silence test (x = 0, tiny 0.05 perturbation, settle 240 steps)
    rng_ev = _make_rng(seed, 3, 3)
    n_sil = int(cfg.clm3_n_sil_trials)
    V0 = rng_ev.standard_normal((n_sil, Nb))
    V0 = 0.05 * V0 / np.maximum(np.linalg.norm(V0, axis=1, keepdims=True), 1e-12)
    Hf = body.settle_recurrent_block_batch(
        body.J_fill, np.zeros((n_sil, Nb), dtype=np.float64), n_steps=cfg.clm3_sil_steps, H_init=V0
    )
    sil_norms = np.linalg.norm(Hf, axis=1)
    sil_score = float(np.mean(sil_norms < cfg.clm3_sil_thresh))
    mean_sil_norm = float(np.mean(sil_norms))

    # 2. Sustained rare-word reverberation recall test: brief noisy impulse (6 steps), then x = 0 (18 steps)
    n_rare = int(cfg.clm3_n_rare_trials)
    ks = np.arange(n_rare) % int(cfg.clm3_n_words_per_block)
    X_imp = 1.75 * P_rare[ks] + 0.42 * rng_ev.standard_normal((n_rare, Nb))
    Hr = body.settle_recurrent_block_batch(
        body.J_rare, X_imp, n_steps=cfg.clm3_imp_steps, thermal_sigma=0.05, rng_use=rng_ev
    )
    Hr = body.settle_recurrent_block_batch(
        body.J_rare, np.zeros((n_rare, Nb), dtype=np.float64), n_steps=cfg.clm3_rev_steps,
        H_init=Hr, thermal_sigma=0.04, rng_use=rng_ev,
    )
    h_norms = np.linalg.norm(Hr, axis=1)
    projs = Hr @ P_rare.T
    wins = np.argmax(projs, axis=1)
    cos_true = projs[np.arange(n_rare), ks] / np.maximum(h_norms, 1e-12)
    rare_acc = float(
        np.mean((h_norms >= cfg.clm3_rev_norm_thresh) & (wins == ks) & (cos_true > cfg.clm3_rev_cos_thresh))
    )
    joint_score = float(sil_score * rare_acc)

    return {
        "silence_score": sil_score,
        "mean_zero_input_fill_norm": mean_sil_norm,
        "rare_reverb_acc": rare_acc,
        "joint_silence_reverb": joint_score,
        "g_fill_eigmax": g_fill,
        "g_rare_eigmax": g_rare,
        "fill_max_row_l1": max_rl1_f,
        "rare_max_row_l1": max_rl1_r,
    }


def _run_clm3_feedforward_mse_calibration(seed: int, cfg: D444Config) -> dict[str, dict[str, float]]:
    """
    Honest EP-legal MSE calibration (Wave 23 Thm 1(c), cures d442 Opus B1/Neon M3!):
    confirms that when recurrent reverberation is NOT required (feedforward classification under 6x
    Zipf skew), EP-legal `loss_type="mse"` self-limits naturally to ~0.99+ without caps!
    """
    rng = _make_rng(seed, 3, 40)
    C, D, H = 6, 16, 24
    Q_cal = make_haar_so_d(D, rng)
    protos = Q_cal[:, :C].T * 1.85
    X_tr, Y_tr = [], []
    # Class 0 = 6x recurring filler (60 samples), classes 1..5 = rare targets (10 samples each)
    for _ in range(60):
        X_tr.append(protos[0] + 0.22 * rng.standard_normal(D))
        Y_tr.append(_one_hot_target(0, C, scale=1.0))
    for c in range(1, C):
        for _ in range(10):
            X_tr.append(protos[c] + 0.22 * rng.standard_normal(D))
            Y_tr.append(_one_hot_target(c, C, scale=1.0))
    X_te, L_te = [], []
    for c in range(1, C):
        for _ in range(24):
            X_te.append(protos[c] + 0.22 * rng.standard_normal(D))
            L_te.append(c)
    X_tr_m, Y_tr_m = np.stack(X_tr), np.stack(Y_tr)
    X_te_m, L_te_v = np.stack(X_te), np.asarray(L_te, dtype=np.int64)
    perms = [rng.permutation(len(X_tr_m)).tolist() for _ in range(20)]

    bcfg = S10A2BodyConfig(
        ep_in_dim=D, ep_hidden_dim=H, ep_out_dim=C,
        ep_dt=0.06, ep_settle_steps=38, mouth_g_scale=1.00,
        mouth_col_cap_kappa=0.36, mouth_max_loop_gain=0.85,
    )
    init_b = LivingMindS10A2Body(bcfg, seed=seed + 350).to_bytes()
    out: dict[str, dict[str, float]] = {}
    for label, capped in (("Feedforward_MSE_EP_Capped", True), ("Feedforward_MSE_EP_Uncapped", False)):
        body = LivingMindS10A2Body.from_bytes(init_b)
        max_gl = 0.0
        for ep in range(20):
            order = perms[ep]
            for b0 in range(0, len(order), 11):
                ids = order[b0 : b0 + 11]
                g = body.compute_c1_ep_gradients_batch(
                    X_tr_m[ids], Y_tr_m[ids], beta=0.25, mode="centered", loss_type="mse",
                    g_mouth=1.00, n_steps=38, dt=0.06,
                )
                body.apply_c1_ep_step(
                    g, eta=0.35, update_K=False, update_W=True, update_J=True,
                    update_bh=True, update_by=True, enforce_mouth_caps=capped,
                    g_mouth=1.00, mouth_kappa=0.36, mouth_loop_cap=0.85,
                    weight_decay=True, weight_decay_r=40.0,
                )
                max_gl = max(max_gl, body.compute_mouth_loop_gain(g_mouth=1.00))
        _, Yh = body.settle_reciprocal_ep_batch(X_te_m, g_mouth=1.00, n_steps=55, dt=0.06)
        acc = float(np.mean(np.argmax(Yh, axis=1) == L_te_v))
        out[label] = {"rare_test_acc": acc, "max_loop_gain": max_gl}
    return out


def eval_clm3_skewed_recurrent_mouth(seed: int, cfg: D444Config, hp_clm3: Mapping[str, Any]) -> dict[str, Any]:
    pats = _build_clm3_patterns(seed, cfg)
    c_hp = hp_clm3["LocalSpecCap_EP_Mouth"]
    u_hp = hp_clm3["Uncapped_DevGrid_EtaWd"]
    us_hp = hp_clm3["Uncapped_BestSilent_DevGrid"]

    arms = {
        "LocalSpecCap_EP_Mouth": _run_clm3_recurrent_arm(
            pats, seed, cfg, eta=float(c_hp["eta"]), wd=float(c_hp["wd"]), apply_local_cap=True,
        ),
        "Uncapped_DevGrid_EtaWd": _run_clm3_recurrent_arm(
            pats, seed, cfg, eta=float(u_hp["eta"]), wd=float(u_hp["wd"]), apply_local_cap=False,
        ),
        "Uncapped_BestSilent_DevGrid": _run_clm3_recurrent_arm(
            pats, seed, cfg, eta=float(us_hp["eta"]), wd=float(us_hp["wd"]), apply_local_cap=False,
        ),
        "SignMutation_Null": _run_clm3_recurrent_arm(
            pats, seed, cfg, eta=float(c_hp["eta"]), wd=float(c_hp["wd"]), apply_local_cap=True, sign=-1.0,
        ),
    }
    mse_cal = _run_clm3_feedforward_mse_calibration(seed, cfg)
    return {
        "arms": arms,
        "feedforward_mse_calibration": mse_cal,
        "primary_diff": float(
            arms["LocalSpecCap_EP_Mouth"]["joint_silence_reverb"]
            - arms["Uncapped_DevGrid_EtaWd"]["joint_silence_reverb"]
        ),
        "s3_rare_reverb_vs_best_silent": float(
            arms["LocalSpecCap_EP_Mouth"]["rare_reverb_acc"]
            - arms["Uncapped_BestSilent_DevGrid"]["rare_reverb_acc"]
        ),
    }


# =============================================================================
# RUNG CLM-4: Wave 23 Thm 3 — Noisy Rival Head-Start Weighted-Mixture Halting
# =============================================================================
def _build_clm4_queries(seed: int, cfg: D444Config) -> list[dict[str, Any]]:
    rng = _make_rng(seed, 4, 1)
    K = int(cfg.clm4_k_osc)
    n_easy = int(cfg.clm4_n_easy)
    n_hard = int(cfg.clm4_n_hard)
    queries: list[dict[str, Any]] = []
    for qi in range(n_easy + n_hard):
        is_hard = qi >= n_easy
        perm = rng.permutation(K)
        tgt, riv = int(perm[0]), int(perm[1])
        h = np.zeros(K, dtype=np.float64)
        h[riv] = float(cfg.clm4_h_rival)
        h[tgt] = float(cfg.clm4_h_rival + (cfg.clm4_delta_hard if is_hard else cfg.clm4_delta_easy))
        ratio = float(rng.uniform(cfg.clm4_headstart_lo, cfg.clm4_headstart_hi))
        a0 = rng.uniform(0.02, 0.04, size=K)
        a0[tgt] = 1.0
        a0[riv] = ratio
        a0 = a0 / float(np.linalg.norm(a0))
        queries.append({
            "is_hard": bool(is_hard),
            "drives": np.ascontiguousarray(h, dtype=np.float64),
            "a0": np.ascontiguousarray(a0, dtype=np.float64),
            "tgt": tgt,
            "riv": riv,
        })
    return queries


def _run_clm4_arm(
    queries: Sequence[Mapping[str, Any]],
    seed: int,
    cfg: D444Config,
    *,
    arm_stream_id: int,
    adaptive_halt: bool,
    c_min: float = 0.72,
    t_fixed: int | None = None,
) -> dict[str, float]:
    bcfg = S10A2BodyConfig(
        lohe_dt=cfg.clm4_dt,
        lohe_c_min=cfg.clm4_c_min_fixed,
        lohe_t_max=cfg.clm4_t_max,
        lohe_sigma_noise=cfg.clm4_sigma_noise,
    )
    body = LivingMindS10A2Body(bcfg, seed=seed + 401)
    rng_arm = _make_rng(seed, 4, 100 + int(arm_stream_id))

    easy_ok = 0
    hard_ok = 0
    n_easy = 0
    n_hard = 0
    easy_ticks: list[int] = []
    hard_ticks: list[int] = []

    for q in queries:
        res = body.settle_lohe_competition(
            q["drives"],
            q["a0"],
            adaptive_halt=bool(adaptive_halt),
            c_min=float(c_min),
            t_fixed=t_fixed,
            t_max=cfg.clm4_t_max,
            dt=cfg.clm4_dt,
            sigma_noise=cfg.clm4_sigma_noise,
            rng_use=rng_arm,
        )
        # IDENTICAL raw max-amplitude winner readout for EVERY arm (ZERO halting-predicate bias!)
        amps = res["amps"]
        ok = int(int(np.argmax(amps)) == int(q["tgt"]))
        t_stop = int(res["t_stop"])
        if q["is_hard"]:
            n_hard += 1
            hard_ok += ok
            hard_ticks.append(t_stop)
        else:
            n_easy += 1
            easy_ok += ok
            easy_ticks.append(t_stop)

    all_ticks = easy_ticks + hard_ticks
    return {
        "easy_acc": float(easy_ok) / float(max(1, n_easy)),
        "hard_acc": float(hard_ok) / float(max(1, n_hard)),
        "overall_acc": float(easy_ok + hard_ok) / float(max(1, n_easy + n_hard)),
        "mean_t_easy": float(np.mean(easy_ticks)),
        "mean_t_hard": float(np.mean(hard_ticks)),
        "mean_ticks": float(np.mean(all_ticks)),
        "t_hard_minus_t_easy": float(np.mean(hard_ticks) - np.mean(easy_ticks)),
    }


def eval_clm4_noisy_halting(seed: int, cfg: D444Config, hp_clm4: Mapping[str, Any]) -> dict[str, Any]:
    queries = _build_clm4_queries(seed, cfg)
    t_best_dev = int(hp_clm4["t_best_fixed_dev"])
    t_mean_dev = int(hp_clm4["t_mean_ceil_dev"])

    # Strictly independent RNG stream per arm!
    arms = {
        "Adaptive_LeaderContrast": _run_clm4_arm(
            queries, seed, cfg, arm_stream_id=0, adaptive_halt=True, c_min=cfg.clm4_c_min_fixed,
        ),
        "ZeroContrast_Cmin0_Ablation": _run_clm4_arm(
            queries, seed, cfg, arm_stream_id=1, adaptive_halt=True, c_min=0.0,
        ),
        "BestFixedT_DevSelected_MaxAmp": _run_clm4_arm(
            queries, seed, cfg, arm_stream_id=2, adaptive_halt=False, t_fixed=t_best_dev,
        ),
        "FixedBudget_MeanT_MaxAmp": _run_clm4_arm(
            queries, seed, cfg, arm_stream_id=3, adaptive_halt=False, t_fixed=t_mean_dev,
        ),
    }
    best_comp = max(
        arms["BestFixedT_DevSelected_MaxAmp"]["overall_acc"],
        arms["ZeroContrast_Cmin0_Ablation"]["overall_acc"],
        arms["FixedBudget_MeanT_MaxAmp"]["overall_acc"],
    )
    return {
        "t_best_fixed_dev": t_best_dev,
        "t_mean_ceil_dev": t_mean_dev,
        "arms": arms,
        "best_comparator_acc": float(best_comp),
        "primary_diff": float(arms["Adaptive_LeaderContrast"]["overall_acc"] - best_comp),
        "s4_hard_vs_best_fixed": float(
            arms["Adaptive_LeaderContrast"]["hard_acc"] - arms["BestFixedT_DevSelected_MaxAmp"]["hard_acc"]
        ),
        "s5_overall_vs_cmin0": float(
            arms["Adaptive_LeaderContrast"]["overall_acc"] - arms["ZeroContrast_Cmin0_Ablation"]["overall_acc"]
        ),
    }


# =============================================================================
# Deterministic Analytic & Construction Unit Checks (`unit_checks` ONLY!)
# =============================================================================
def run_analytic_unit_checks(seed: int, cfg: D444Config | None = None) -> dict[str, Any]:
    """
    Deterministic analytic & construction checks (strictly kept in `unit_checks`, NEVER `empirical_gates` —
    cures `d442 Opus M6`!):
      1. 5-block reciprocal EP central FD gradcheck + sign-mutation cosine, AND recurrent mouth FD gradcheck.
      2. Subcritical (`mu_recall = -0.25`) hollow (`j != i`) vs self-inclusive mutant at `n_act = 1`
         (and hollow across `n_act in {1, 2, 8}` at BOTH `n_steps = 200` and `500`).
      3. Noiseless Procrustes Haar `SO(64)` product-bundle vault equivariance + `Q_true`/`Q_wrong` + mutant.
      4. Local Gershgorin cap exact eigenvalue bound (`eigvalsh <= g_max = 0.82 < 1.0`).
    """
    c = cfg if cfg is not None else D444Config()
    body_uc = verify_s10a2_body_unit_checks(seed)

    # 1A. Exact 5-block reciprocal EP central FD gradcheck (beta = 0.01)
    ds1 = _build_clm1_dataset(seed, c)
    b1 = LivingMindS10A2Body.from_bytes(ds1["init_bytes"])
    x0, y0 = ds1["X_tr"][0], ds1["Y_tr"][0]
    fd5 = _exact_fd_ep_gradients(b1, x0, y0, loss_type="mse", g_mouth=c.clm1_g_mouth, settle_steps=220)
    ep5 = b1.compute_c1_ep_gradients(x0, y0, beta=0.01, mode="centered", g_mouth=c.clm1_g_mouth, n_steps=220)
    v_fd5 = _pack_fd_grad_vec(fd5)
    v_ep5 = _pack_ep_grad_vec(ep5, b1.ep_h_dim)
    ep5_cos = _cos_sim(v_ep5, v_fd5)
    ep5_sign_cos = _cos_sim(-v_ep5, v_fd5)

    # 1B. Exact recurrent mouth block central FD gradcheck (beta = 0.01)
    pats3 = _build_clm3_patterns(seed, c)
    b3 = LivingMindS10A2Body(S10A2BodyConfig(rec_block_dim=c.clm3_block_dim), seed=seed + 311)
    rng_j = _make_rng(seed, 3, 77)
    J_init = rng_j.standard_normal((c.clm3_block_dim, c.clm3_block_dim)) * 0.08
    J_init = 0.5 * (J_init + J_init.T)
    np.fill_diagonal(J_init, 0.0)
    p0 = pats3["P_rare"][0:1]
    x_r = 0.90 * p0
    ep_rec = b3.compute_recurrent_block_ep_grad_batch(
        J_init, x_r, p0, beta=0.01, n_steps_free=180, n_steps_nudge=180, norm_denom=1.0
    )
    eps_fd = 1e-5
    fd_rec_ut = []
    ep_rec_ut = []
    for i in range(c.clm3_block_dim):
        for j in range(i + 1, c.clm3_block_dim):
            Jp = J_init.copy()
            Jm = J_init.copy()
            Jp[i, j] += eps_fd
            Jp[j, i] += eps_fd
            Jm[i, j] -= eps_fd
            Jm[j, i] -= eps_fd
            hp = b3.settle_recurrent_block_batch(Jp, x_r, n_steps=180)[0]
            hm = b3.settle_recurrent_block_batch(Jm, x_r, n_steps=180)[0]
            lp = -float(np.dot(hp, p0[0]))
            lm = -float(np.dot(hm, p0[0]))
            fd_rec_ut.append((lp - lm) / (2.0 * eps_fd))
            ep_rec_ut.append(2.0 * float(ep_rec[i, j]))
    rec_fd_cos = _cos_sim(np.asarray(ep_rec_ut), np.asarray(fd_rec_ut))
    rec_sign_cos = _cos_sim(-np.asarray(ep_rec_ut), np.asarray(fd_rec_ut))

    # 2. Subcritical (mu_recall = -0.25) hollow vs self-inclusive mutant at n_act=1 (n_steps=200 & 500)
    rng_h = _make_rng(seed, 9, 1)
    Q_h = make_haar_so_d(c.dim, rng_h)
    hollow_rates: dict[str, float] = {}
    mut_n1_rate_200 = 0.0
    mut_n1_rate_500 = 0.0
    mut_n1_max_pow = 0.0
    for n_steps_chk in (200, 500):
        for n_act in c.uc_hollow_n_act_list:
            bh = LivingMindS10A2Body(S10A2BodyConfig(dim=c.dim, mu_recall=-0.25, n_steps=n_steps_chk), seed=seed + 900)
            for s_i in range(n_act):
                bh.write_associative_slot(s_i, Q_h[:, s_i], Q_h[:, 16 + s_i], trace_strength=1.0)
            ok_h = 0
            for ti in range(c.uc_hollow_trials):
                tgt = ti % n_act
                q = _add_sphere_noise(Q_h[:, tgt], 0.05, rng_h)
                r_h = bh.query_associative_recall(q, hollow_inhibition=True, n_steps=n_steps_chk, rng_use=rng_h)
                if r_h["n_lit"] == 1 and _cos_sim(r_h["y_out"], Q_h[:, 16 + tgt]) > 0.90:
                    ok_h += 1
            hollow_rates[f"s{n_steps_chk}_n{n_act}"] = float(ok_h) / float(c.uc_hollow_trials)
            if n_act == 1:
                ok_m = 0
                for _ in range(c.uc_hollow_trials):
                    q = _add_sphere_noise(Q_h[:, 0], 0.05, rng_h)
                    r_m = bh.query_associative_recall(q, hollow_inhibition=False, n_steps=n_steps_chk, rng_use=rng_h)
                    mut_n1_max_pow = max(mut_n1_max_pow, float(r_m["amps"][0] ** 2))
                    if r_m["n_lit"] == 1:
                        ok_m += 1
                if n_steps_chk == 200:
                    mut_n1_rate_200 = float(ok_m) / float(c.uc_hollow_trials)
                else:
                    mut_n1_rate_500 = float(ok_m) / float(c.uc_hollow_trials)

    # 3. Haar SO(64) product-bundle vault unit check (noiseless Procrustes + Q_true vs Q_wrong + bitpacked mutant)
    rng_v = _make_rng(seed, 9, 2)
    D = c.dim
    Q_true = make_haar_so_d(D, rng_v)
    Q_wrong = make_haar_so_d(D, rng_v)
    q_true_fro = float(np.linalg.norm(Q_true - np.eye(D), ord="fro"))
    q_wrong_diff_fro = float(np.linalg.norm(Q_wrong - Q_true, ord="fro"))
    anchors_A = make_haar_so_d(D, rng_v)
    anchors_B = (Q_true @ anchors_A.T).T

    arc_A = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital"))
    pbv_A = ProductBundleFoldCoreArchive(arc_A)
    page_keys_A = make_haar_so_d(D, rng_v)[:, : c.uc_vault_n_pages].T
    page_vals_A = make_haar_so_d(D, rng_v)[:, : c.uc_vault_n_pages].T
    pids = []
    for p_i in range(c.uc_vault_n_pages):
        K_p = np.tile(page_keys_A[p_i : p_i + 1], (c.uc_vault_rows_per_page, 1))
        V_p = np.tile(page_vals_A[p_i : p_i + 1], (c.uc_vault_rows_per_page, 1))
        desc = pbv_A.fold_product_page(
            K_p, V_p, symbolic_fiber={"concept_id": int(p_i), "token_ids": [100 + p_i, 200 + p_i]}
        )
        pids.append(int(desc.page_id))

    _, vbytes = pbv_A.export_product_vault(anchors_A)
    pbv_B, _ = ProductBundleFoldCoreArchive.import_product_vault(vbytes, anchors_B, proper_rotation_only=True)
    unfolded_B = pbv_B.unfold_product_pages(pids)

    max_geom_err = 0.0
    body_B = LivingMindS10A2Body(S10A2BodyConfig(dim=D, mu_recall=-0.25, n_steps=200), seed=seed + 950)
    for idx_p, item in enumerate(unfolded_B):
        v_exp = Q_true @ page_vals_A[idx_p]
        v_got = item["vals_geom"][0]
        max_geom_err = max(max_geom_err, float(np.linalg.norm(v_got - v_exp)))
        body_B.write_associative_slot(idx_p, item["keys_geom"][0], item["vals_geom"][0], trace_strength=1.0)

    true_ok = 0
    wrong_ok = 0
    mut_ok = 0
    for idx_p in range(c.uc_vault_n_pages):
        q_A = _add_sphere_noise(page_keys_A[idx_p], c.uc_vault_query_sigma, rng_v)
        r_t = body_B.query_associative_recall(Q_true @ q_A, hollow_inhibition=True, n_steps=200, rng_use=rng_v)
        win_t = int(np.argmax(r_t["amps"][: c.uc_vault_n_pages]))
        if unfolded_B[win_t]["symbolic_fiber"]["concept_id"] == idx_p:
            true_ok += 1
        r_w = body_B.query_associative_recall(Q_wrong @ q_A, hollow_inhibition=True, n_steps=200, rng_use=rng_v)
        win_w = int(np.argmax(r_w["amps"][: c.uc_vault_n_pages]))
        if unfolded_B[win_w]["symbolic_fiber"]["concept_id"] == idx_p:
            wrong_ok += 1
        # Bit-packed mutant fails under SO(64) rotation
        toks = [100 + idx_p, 200 + idx_p]
        packed = pack_symbols_into_euclidean_mutant(toks, dim=D)
        if unpack_symbols_from_euclidean_mutant(Q_true @ packed) == toks:
            mut_ok += 1

    # 4. Local Gershgorin cap exact eigenvalue bound check
    rng_g = _make_rng(seed, 9, 3)
    J_test = rng_g.standard_normal((c.clm3_block_dim, c.clm3_block_dim)) * 2.5
    J_cap, max_rl1 = enforce_local_gershgorin_cap(J_test, g_max=c.clm3_g_max)
    max_abs_eig = float(np.max(np.abs(np.linalg.eigvalsh(J_cap))))

    return {
        "body_unit_checks": body_uc,
        "fd_gradcheck": {
            "ep5_cos": float(ep5_cos),
            "ep5_sign_cos": float(ep5_sign_cos),
            "rec_mouth_cos": float(rec_fd_cos),
            "rec_mouth_sign_cos": float(rec_sign_cos),
            "passed": bool(
                ep5_cos > 0.9999 and ep5_sign_cos < -0.9999 and rec_fd_cos > 0.9999 and rec_sign_cos < -0.9999
            ),
        },
        "hollow_n_act_check": {
            "hollow_rates": hollow_rates,
            "hollow_min_rate": float(min(hollow_rates.values())),
            "mutant_n1_rate_200": float(mut_n1_rate_200),
            "mutant_n1_rate_500": float(mut_n1_rate_500),
            "mutant_n1_max_power": float(mut_n1_max_pow),
            "passed": bool(
                min(hollow_rates.values()) == 1.0
                and mut_n1_rate_200 == 0.0
                and mut_n1_rate_500 == 0.0
                and mut_n1_max_pow < 0.01
            ),
        },
        "haar_so64_vault_check": {
            "q_true_nonidentity_fro": q_true_fro,
            "q_wrong_minus_true_fro": q_wrong_diff_fro,
            "max_geom_equivariance_err": max_geom_err,
            "q_true_lookup_acc": float(true_ok) / float(c.uc_vault_n_pages),
            "q_wrong_lookup_acc": float(wrong_ok) / float(c.uc_vault_n_pages),
            "bitpacked_mutant_acc": float(mut_ok) / float(c.uc_vault_n_pages),
            "passed": bool(
                q_true_fro > 5.0
                and q_wrong_diff_fro > 5.0
                and max_geom_err < 1e-12
                and true_ok == c.uc_vault_n_pages
                and (float(wrong_ok) / float(c.uc_vault_n_pages)) <= 0.25
                and mut_ok == 0
            ),
        },
        "gershgorin_cap_check": {
            "g_max": float(c.clm3_g_max),
            "max_row_l1": float(max_rl1),
            "max_abs_eigval": float(max_abs_eig),
            "passed": bool(max_rl1 <= c.clm3_g_max + 1e-12 and max_abs_eig <= c.clm3_g_max + 1e-12),
        },
    }


# =============================================================================
# Fully Reproducible Symmetric Dev Hyperparameter Grid Search
# =============================================================================
def _dev_grid_worker_task(task: tuple[str, int, D444Config, int]) -> dict[str, Any]:
    kind, seed, cfg, chunk = task
    if kind == "clm1":
        ds1 = _build_clm1_dataset(seed, cfg)
        betas = cfg.clm1_grid_betas[:3] if chunk == 0 else cfg.clm1_grid_betas[3:]
        g1_cent: dict[str, float] = {}
        g1_unc: dict[str, float] = {}
        g1_ov16: dict[str, float] = {}
        for b in betas:
            for e in cfg.clm1_grid_etas:
                k = f"{b:.2f}|{e:.2f}"
                g1_cent[k] = _train_clm1_arm(
                    ds1, seed, cfg, arm_stream_id=0, mode="centered", n_epochs=cfg.clm1_epochs_centered,
                    overlay_eps=0.0, beta=b, eta=e,
                )["test_acc"]
                g1_unc[k] = _train_clm1_arm(
                    ds1, seed, cfg, arm_stream_id=1, mode="uncentered", n_epochs=cfg.clm1_epochs_uncentered,
                    overlay_eps=0.0, beta=b, eta=e,
                )["test_acc"]
                g1_ov16[k] = _train_clm1_arm(
                    ds1, seed, cfg, arm_stream_id=2, mode="centered", n_epochs=cfg.clm1_epochs_centered,
                    overlay_eps=cfg.clm1_s1_overlay_eps, beta=b, eta=e,
                )["test_acc"]
        return {"kind": "clm1", "seed": int(seed), "g1_cent": g1_cent, "g1_unc": g1_unc, "g1_ov16": g1_ov16}

    if kind == "clm2":
        ds2 = _build_clm2_dataset(seed, cfg)
        etas = cfg.clm2_grid_etas[:4] if chunk == 0 else cfg.clm2_grid_etas[4:]
        g2_prot: dict[str, float] = {}
        g2_naive: dict[str, float] = {}
        g2_cen4: dict[str, float] = {}
        g2_cen4_cm: dict[str, float] = {}
        g2_ex4: dict[str, float] = {}
        g2_ora8: dict[str, float] = {}
        for e in etas:
            ek = f"{e:.3f}"
            g2_prot[ek] = _run_clm2_arm(ds2, seed, cfg, mode="prot", eta=e)["harmonic_mean"]
            g2_naive[ek] = _run_clm2_arm(ds2, seed, cfg, mode="naive", eta=e)["harmonic_mean"]
            for rf in cfg.clm2_grid_rfs:
                rk = f"{e:.3f}|{rf:.2f}"
                g2_cen4[rk] = _run_clm2_arm(ds2, seed, cfg, mode="cen4", eta=e, rf=rf)["harmonic_mean"]
                g2_cen4_cm[rk] = _run_clm2_arm(ds2, seed, cfg, mode="cen4_cm", eta=e, rf=rf)["harmonic_mean"]
                g2_ex4[rk] = _run_clm2_arm(ds2, seed, cfg, mode="ex4", eta=e, rf=rf)["harmonic_mean"]
                g2_ora8[rk] = _run_clm2_arm(ds2, seed, cfg, mode="ora8", eta=e, rf=rf)["harmonic_mean"]
        return {
            "kind": "clm2", "seed": int(seed),
            "g2_prot": g2_prot, "g2_naive": g2_naive,
            "g2_cen4": g2_cen4, "g2_cen4_cm": g2_cen4_cm, "g2_ex4": g2_ex4, "g2_ora8": g2_ora8,
        }

    if kind == "clm34":
        pats3 = _build_clm3_patterns(seed, cfg)
        g3_cap: dict[str, float] = {}
        g3_unc_joint: dict[str, float] = {}
        g3_unc_rare: dict[str, float] = {}
        g3_unc_gfill: dict[str, float] = {}
        for e in cfg.clm3_grid_etas:
            for wd in cfg.clm3_grid_wds:
                k = f"{e:.3f}|{wd:.3f}"
                rc = _run_clm3_recurrent_arm(pats3, seed, cfg, eta=e, wd=wd, apply_local_cap=True)
                ru = _run_clm3_recurrent_arm(pats3, seed, cfg, eta=e, wd=wd, apply_local_cap=False)
                g3_cap[k] = float(rc["joint_silence_reverb"])
                g3_unc_joint[k] = float(ru["joint_silence_reverb"])
                g3_unc_rare[k] = float(ru["rare_reverb_acc"])
                g3_unc_gfill[k] = float(ru["g_fill_eigmax"])
        q4 = _build_clm4_queries(seed, cfg)
        ad4 = _run_clm4_arm(q4, seed, cfg, arm_stream_id=0, adaptive_halt=True, c_min=cfg.clm4_c_min_fixed)
        return {
            "kind": "clm34", "seed": int(seed),
            "g3_cap": g3_cap, "g3_unc_joint": g3_unc_joint,
            "g3_unc_rare": g3_unc_rare, "g3_unc_gfill": g3_unc_gfill,
            "clm4_mean_t": float(ad4["mean_ticks"]),
        }

    raise ValueError(f"Unknown dev grid task kind: {kind}")


def _dev_clm4_fixed_sweep_seed(args_triple: tuple[int, D444Config, int]) -> dict[int, float]:
    seed, cfg, t_cap = args_triple
    q4 = _build_clm4_queries(seed, cfg)
    out: dict[int, float] = {}
    for tf in range(1, int(t_cap) + 1):
        out[tf] = _run_clm4_arm(q4, seed, cfg, arm_stream_id=2, adaptive_halt=False, t_fixed=tf)["overall_acc"]
    return out


def run_dev_hyperparam_grid_search(
    dev_seeds: Sequence[int] = DEV_SEEDS,
    cfg: D444Config | None = None,
    *,
    workers: int = 4,
) -> dict[str, Any]:
    """Reproducible symmetric dev hyperparameter grid search locked into `dev_selected_hyperparams.json`."""
    c = cfg if cfg is not None else D444Config()
    seeds = [int(s) for s in dev_seeds]
    _require(all(s in DEV_SEEDS for s in seeds), f"Dev grid search must use DEV_SEEDS only, got {seeds}")
    t0 = time.perf_counter()

    # 25 fine-grained balanced tasks across workers (zero 5th-seed tail straggler!)
    tasks: list[tuple[str, int, D444Config, int]] = []
    for sd in seeds:
        tasks.append(("clm1", sd, c, 0))
        tasks.append(("clm1", sd, c, 1))
        tasks.append(("clm2", sd, c, 0))
        tasks.append(("clm2", sd, c, 1))
        tasks.append(("clm34", sd, c, 0))

    if int(workers) == 1:
        partials = [_dev_grid_worker_task(t) for t in tasks]
    else:
        with ProcessPoolExecutor(max_workers=int(workers)) as pool:
            partials = list(pool.map(_dev_grid_worker_task, tasks))

    by_seed: dict[int, dict[str, Any]] = {
        sd: {
            "seed": sd,
            "g1_cent": {}, "g1_unc": {}, "g1_ov16": {},
            "g2_prot": {}, "g2_naive": {}, "g2_cen4": {}, "g2_cen4_cm": {}, "g2_ex4": {}, "g2_ora8": {},
            "g3_cap": {}, "g3_unc_joint": {}, "g3_unc_rare": {}, "g3_unc_gfill": {},
            "clm4_mean_t": 0.0,
        }
        for sd in seeds
    }
    for part in partials:
        row = by_seed[int(part["seed"])]
        for k, v in part.items():
            if k in ("kind", "seed"):
                continue
            if isinstance(v, dict):
                row[k].update(v)
            else:
                row[k] = v
    rows = [by_seed[sd] for sd in seeds]

    def _pick_best_2d(
        key_name: str,
        axis_a: Sequence[float],
        axis_b: Sequence[float],
        fmt_a: str,
        fmt_b: str,
        prefer_larger_b_on_tie: bool = False,
    ) -> dict[str, Any]:
        best_score = -1.0
        best_a = float(axis_a[0])
        best_b = float(axis_b[0])
        for a in axis_a:
            for b in axis_b:
                k = f"{a:{fmt_a}}|{b:{fmt_b}}"
                sc = float(np.mean([r[key_name][k] for r in rows]))
                is_better = sc > best_score + 1e-12
                is_tie_pref = (
                    prefer_larger_b_on_tie and abs(sc - best_score) <= 1e-12 and float(b) > best_b
                )
                if is_better or is_tie_pref:
                    best_score = sc
                    best_a = float(a)
                    best_b = float(b)
        return {"a": best_a, "b": best_b, "dev_score": round(best_score, 6)}

    def _pick_best_1d(key_name: str, axis_a: Sequence[float], fmt_a: str) -> dict[str, Any]:
        best_score = -1.0
        best_a = float(axis_a[0])
        for a in axis_a:
            k = f"{a:{fmt_a}}"
            sc = float(np.mean([r[key_name][k] for r in rows]))
            if sc > best_score + 1e-12:
                best_score = sc
                best_a = float(a)
        return {"eta": best_a, "dev_score": round(best_score, 6)}

    # CLM-1 selections
    p1_c = _pick_best_2d("g1_cent", c.clm1_grid_betas, c.clm1_grid_etas, ".2f", ".2f")
    p1_u = _pick_best_2d("g1_unc", c.clm1_grid_betas, c.clm1_grid_etas, ".2f", ".2f")
    p1_o = _pick_best_2d("g1_ov16", c.clm1_grid_betas, c.clm1_grid_etas, ".2f", ".2f")
    clm1_sel = {
        "HardOff_CenteredEP": {"beta": p1_c["a"], "eta": p1_c["b"], "dev_acc": p1_c["dev_score"]},
        "Uncentered_ComputeMatched_EP": {"beta": p1_u["a"], "eta": p1_u["b"], "dev_acc": p1_u["dev_score"]},
        "StaticOverlay_DevTuned_Eps16": {"beta": p1_o["a"], "eta": p1_o["b"], "dev_acc": p1_o["dev_score"]},
    }

    # CLM-2 selections
    p2_p = _pick_best_1d("g2_prot", c.clm2_grid_etas, ".3f")
    p2_n = _pick_best_1d("g2_naive", c.clm2_grid_etas, ".3f")
    p2_c = _pick_best_2d("g2_cen4", c.clm2_grid_etas, c.clm2_grid_rfs, ".3f", ".2f")
    p2_cm = _pick_best_2d("g2_cen4_cm", c.clm2_grid_etas, c.clm2_grid_rfs, ".3f", ".2f")
    p2_e = _pick_best_2d("g2_ex4", c.clm2_grid_etas, c.clm2_grid_rfs, ".3f", ".2f")
    p2_o = _pick_best_2d("g2_ora8", c.clm2_grid_etas, c.clm2_grid_rfs, ".3f", ".2f")
    clm2_sel = {
        "Protected_Orth_EP": {"eta": p2_p["eta"], "dev_hmean": p2_p["dev_score"]},
        "Naive_EP_DevTuned": {"eta": p2_n["eta"], "dev_hmean": p2_n["dev_score"]},
        "Replay_Centroid_MatchedBytes": {"eta": p2_c["a"], "rf": p2_c["b"], "dev_hmean": p2_c["dev_score"]},
        "Replay_Centroid_ComputeMatched": {"eta": p2_cm["a"], "rf": p2_cm["b"], "dev_hmean": p2_cm["dev_score"]},
        "Replay_Exemplar_MatchedBytes": {"eta": p2_e["a"], "rf": p2_e["b"], "dev_hmean": p2_e["dev_score"]},
        "Replay_OracleFullSubspace_Ref": {"eta": p2_o["a"], "rf": p2_o["b"], "dev_hmean": p2_o["dev_score"]},
    }

    # CLM-3 selections (70-point dense (eta, wd) grid!)
    p3_cap = _pick_best_2d("g3_cap", c.clm3_grid_etas, c.clm3_grid_wds, ".3f", ".3f", prefer_larger_b_on_tie=True)
    p3_unc = _pick_best_2d("g3_unc_joint", c.clm3_grid_etas, c.clm3_grid_wds, ".3f", ".3f", prefer_larger_b_on_tie=True)
    # Best uncapped keeping matched subcritical filler stability (max_g_fill <= g_max = 0.82 across all dev seeds!)
    best_us_score = -1.0
    best_us_eta = float(c.clm3_grid_etas[0])
    best_us_wd = float(c.clm3_grid_wds[-1])
    best_us_max_gf = 0.0
    for e in c.clm3_grid_etas:
        for wd in c.clm3_grid_wds:
            k = f"{e:.3f}|{wd:.3f}"
            max_gf = max(r["g3_unc_gfill"][k] for r in rows)
            if max_gf <= float(c.clm3_g_max):
                sc = float(np.mean([r["g3_unc_rare"][k] for r in rows]))
                if sc > best_us_score + 1e-12 or (abs(sc - best_us_score) <= 1e-12 and float(wd) > best_us_wd):
                    best_us_score = sc
                    best_us_eta = float(e)
                    best_us_wd = float(wd)
                    best_us_max_gf = float(max_gf)

    clm3_sel = {
        "LocalSpecCap_EP_Mouth": {"eta": p3_cap["a"], "wd": p3_cap["b"], "dev_joint": p3_cap["dev_score"]},
        "Uncapped_DevGrid_EtaWd": {"eta": p3_unc["a"], "wd": p3_unc["b"], "dev_joint": p3_unc["dev_score"]},
        "Uncapped_BestSilent_DevGrid": {
            "eta": best_us_eta,
            "wd": best_us_wd,
            "dev_rare_acc": round(best_us_score, 6),
            "dev_max_g_fill": round(best_us_max_gf, 6),
        },
    }

    # CLM-4 exhaustive integer sweep over EVERY t in [1, ceil(dev_mean_t_adaptive)]
    dev_mean_t = float(np.mean([r["clm4_mean_t"] for r in rows]))
    t_mean_ceil = int(math.ceil(dev_mean_t))
    sw_jobs = [(sd, c, t_mean_ceil) for sd in seeds]
    if int(workers) == 1:
        sw_rows = [_dev_clm4_fixed_sweep_seed(j) for j in sw_jobs]
    else:
        with ProcessPoolExecutor(max_workers=min(int(workers), len(sw_jobs))) as pool:
            sw_rows = list(pool.map(_dev_clm4_fixed_sweep_seed, sw_jobs))

    best_tf = 1
    best_tf_acc = -1.0
    for tf in range(1, t_mean_ceil + 1):
        sc = float(np.mean([sr[tf] for sr in sw_rows]))
        if sc > best_tf_acc + 1e-12:
            best_tf_acc = sc
            best_tf = int(tf)

    clm4_sel = {
        "dev_mean_t_adaptive": round(dev_mean_t, 4),
        "t_mean_ceil_dev": int(t_mean_ceil),
        "t_best_fixed_dev": int(best_tf),
        "dev_best_fixed_acc": round(best_tf_acc, 6),
    }

    selected = {
        "dev_seeds": seeds,
        "clm1": clm1_sel,
        "clm2": clm2_sel,
        "clm3": clm3_sel,
        "clm4": clm4_sel,
    }
    return {
        "dev_seeds": seeds,
        "clm1": clm1_sel,
        "clm2": clm2_sel,
        "clm3": clm3_sel,
        "clm4": clm4_sel,
        "selected_canonical_payload": selected,
        "selection_sha256": compute_selection_sha256(selected),
        "grid_search_wall_time_s": round(time.perf_counter() - t0, 3),
    }


def evaluate_single_seed(
    seed: int,
    selected_hyperparams: Mapping[str, Any],
    cfg: D444Config | None = None,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    is_fresh = _validate_seed(int(seed))
    c = cfg if cfg is not None else D444Config()
    t0 = time.perf_counter()

    clm1 = eval_clm1_centered_ep(seed, c, selected_hyperparams["clm1"])
    clm2 = eval_clm2_protected_oja_vs_replay(seed, c, selected_hyperparams["clm2"])
    clm3 = eval_clm3_skewed_recurrent_mouth(seed, c, selected_hyperparams["clm3"])
    clm4 = eval_clm4_noisy_halting(seed, c, selected_hyperparams["clm4"])

    contrasts = {
        "CLM_1_CenteredEP_vs_ComputeMatchedUncenteredEP_TestAcc": float(clm1["primary_diff"]),
        "CLM_2_ProtectedOjaEP_vs_BestByteMatchedReplay_ContinualHMean": float(clm2["primary_diff"]),
        "CLM_3_LocalSpecCapMouth_vs_UncappedDevGrid_JointSilenceReverb": float(clm3["primary_diff"]),
        "CLM_4_AdaptiveLeaderContrast_vs_BestFixedOrZeroContrast_OverallAcc": float(clm4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_CLM1_HardOff_vs_StaticOverlayEps16_TestAcc": float(clm1["s1_hardoff_vs_overlay16"]),
        "S2_CLM2_ProtectedOja_vs_ReplayCentroid_KerPhiDay1Cos": float(clm2["s2_ker_phi_diff"]),
        "S3_CLM3_LocalSpecCap_vs_UncappedBestSilent_RareReverbAcc": float(clm3["s3_rare_reverb_vs_best_silent"]),
        "S4_CLM4_AdaptiveLeaderContrast_vs_BestFixedT_HardAcc": float(clm4["s4_hard_vs_best_fixed"]),
        "S5_CLM4_AdaptiveLeaderContrast_vs_ZeroContrastCmin0_OverallAcc": float(clm4["s5_overall_vs_cmin0"]),
        "S6_CLM2_ProtectedOja_vs_ReplayCentroid_Day2UperpPlasticityCos": float(clm2["s6_uperp_plasticity_diff"]),
    }

    return {
        "seed": int(seed),
        "is_fresh": bool(is_fresh),
        "runtime_metrics": {"elapsed_s": round(time.perf_counter() - t0, 3)},
        "analytic_unit_checks": run_analytic_unit_checks(seed, c) if run_unit_checks else None,
        "CLM_1_ComputeMatchedEP": clm1,
        "CLM_2_ProtectedOjaVsReplay": clm2,
        "CLM_3_SkewedRecurrentMouth": clm3,
        "CLM_4_NoisyHaltingMixture": clm4,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# =============================================================================
# Exact Pure-NumPy Nonparametric Inference (2^m DP Wilcoxon, Holm, BH-FDR)
# =============================================================================
def exact_student_t_975(df: int) -> float:
    d = int(df)
    _require(d >= 1, f"df must be >= 1, got {d}")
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
    _require(ok, f"DP Wilcoxon unit check failed: dp={d}, bf={bf_extreme}")
    return {"verified": ok, **d}


def summarize_paired_diffs(diffs: Sequence[float], expected_direction: str = "positive") -> dict[str, Any]:
    arr = np.asarray(diffs, dtype=np.float64)
    n = int(len(arr))
    _require(n >= 2, f"Need >= 2 paired diffs, got {n}")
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
    "D444Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "benjamini_hochberg_directional",
    "compute_selection_sha256",
    "dp_wilcoxon_unit_check",
    "evaluate_single_seed",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "run_analytic_unit_checks",
    "run_dev_hyperparam_grid_search",
    "summarize_paired_diffs",
]

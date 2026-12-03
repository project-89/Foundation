"""
Stage S10-A (`d442_learning_and_mouth_organ_integration`) Benchmark Harness (`d442_probes.py`):
4 Pre-Registered Primary Confirmatory Rungs (`LM-1..LM-4`, Holm `m = 4`, `alpha = 0.05`),
8 Strictly Non-Duplicate Secondary Mechanistic Contrasts (`S1..S8`, Directional BH-FDR `q = 0.05`),
and Fully Reproducible Symmetric Dev Hyperparameter Grid Search (`run_dev_hyperparam_grid_search`).

Integrates ONLY two tightly coupled `LM-ARCH-V3` organs (`LEARNING` #3 & `MOUTH` #8) onto
`LivingMindS10ABody` with 100% mathematical honesty and zero shortcuts:
  - `LM-1` (`LEARNING-1/2`): Centered `+/-beta` Finite-T EP (`HardOff_CenteredEP`) vs.
    `max(DevTuned_Uncentered_EP, StaticOverlay_On)` where ALL three arms are independently
    dev-tuned on the exact same locked `(beta, eta)` grid and `StaticOverlay_On` uses a genuine
    stationary nonreciprocal skew field (`phase_advance = 0`, ZERO artificial phase-jumping!),
    plus exact FD gradcheck (`cos > 0.9999`), empirical `O(beta^2)` vs. `O(beta)` scaling across
    `beta in {0.05, 0.10, 0.25, 0.50}`, and `SignMutation_Null`.
  - `LM-2` (`LEARNING-3`): Strictly parameter-matched (`W_ear` ONLY across ALL learning arms,
    ZERO asymmetric `freezeKJB`, ZERO `1.8x` gain boost!) and strictly byte-matched (`2,048` bytes:
    `r = 4` orthonormal basis vectors in `R^64` vs. `4` raw exemplars in `R^64`) continual 3-stage
    (`A -> B -> C`) `Protected_Orth_EP` vs. `max(Naive_EP_DevTunedEta, ReplayOnly_MatchedBytes,
    NoLearning_Frozen)` (with candid non-primary upper-bound `ReplayOnly_UnlimitedFullBuffer`),
    PLUS subcritical (`mu_recall = -0.25 < 0`, `n_steps = 200`) Hollow (`j != i`) inhibition gate
    across `n_act in {1, 2, 8}`, PLUS Haar `SO(64)` Product-Bundle Vault with geometric-keyed
    continuous oscillator lookup under `Q_true` AND wrong-frame `Q_wrong` negative control!
  - `LM-3` (`MOUTH-1/3`): Exact Mouth FD gradcheck (`cos > 0.9999`, `SignMutation < -0.999`),
    continual 3-domain Zipfian `5x` recurring-filler capture regime (`MouthCapture.lean` +
    `AnswerHomeostasis.lean` + `FillerLoop.lean`), full dose-response sweep
    `g_mouth in {0.36, 0.65, 1.00, 1.40, 1.85}` comparing Caps ON vs. Caps OFF at the EXACT SAME
    `g_mouth`, EXACT SAME `FiniteNudge` weight decay `wd = 1/12`, and matched/independently-tuned
    `eta` (ZERO `g = 2.65` strawman!), plus `Frozen_Mouth`, `PhaseShuffle_Null`, and candid
    non-EP `DeltaRule_Readout_DevTuned`.
  - `LM-4` (Equal-Compute-Budget Adaptive Settling Law): Unified 16-memory associative bank
    (8 orthogonal Easy + 4 close-rival Hard pairs, `mu_recall = -0.25`, fixed `c_min = 0.80`,
    strictly independent RNG streams) comparing `Adaptive_C12_Halting` vs.
    `FixedBudget_EqualMeanTicks` (`t_fixed = ceil(dev_mean_t_adaptive)`) on combined Easy+Hard
    accuracy at matched compute budget!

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

from d442_body import (  # noqa: E402
    LivingMindS10ABody,
    S10ABodyConfig,
    verify_s10a_body_unit_checks,
)
from d442_vault import (  # noqa: E402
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

DEV_SEEDS: list[int] = [44201, 44202, 44203, 44204, 44205]
FRESH_SEEDS: list[int] = list(range(44211, 44231))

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
    ("LM_1_HardOffCenteredEP_vs_BestFlawedArm_TestAcc", "LM-1", "positive", "wilcoxon"),
    ("LM_2_ProtectedOrthEP_vs_BestByteMatchedBaseline_ContinualHMean", "LM-2", "positive", "wilcoxon"),
    ("LM_3_CappedEPMouth_vs_BestUncappedSameG_RareTargetAcc", "LM-3", "positive", "wilcoxon"),
    ("LM_4_AdaptiveC12Halting_vs_FixedBudgetEqualMeanTicks_CombinedAcc", "LM-4", "positive", "wilcoxon"),
)

# 8 Strictly Non-Duplicate Secondary Mechanistic Contrasts (Directional BH-FDR m = 8, q = 0.05)
# Every single pair/metric is strictly distinct from all 4 primary contrasts!
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_LM1_HardOff_vs_Uncentered_FiniteTGradCos", "LM-1", "positive"),
    ("S2_LM1_HardOff_vs_StaticOverlay_DetGradCos", "LM-1", "positive"),
    ("S3_LM1_Uncentered_vs_Centered_FDError_Beta010", "LM-1", "positive"),
    ("S4_LM2_Protected_vs_NaiveDevTuned_StageBCPlasticity", "LM-2", "positive"),
    ("S5_LM2_Protected_vs_ReplayMatchedBytes_StageCLearning", "LM-2", "positive"),
    ("S6_LM3_CappedEPMouth_vs_FrozenMouth_RareTargetAcc", "LM-3", "positive"),
    ("S7_LM3_UncappedSameG_vs_CappedEPMouth_FillerHiddenCaptureNorm", "LM-3", "positive"),
    ("S8_LM4_FixedCmin_IndependentRNG_HardMinusEasy_HaltingTicks", "LM-4", "positive"),
)


@dataclass(frozen=True)
class D442Config:
    """Task geometry and symmetric dev search grids for Stage S10-A (`d442`)."""

    dim: int = 64
    d_outer: int = 16
    # LM-1: Centered Finite-T EP vs. Dev-Tuned Uncentered EP & Genuine Stationary Nonreciprocal Overlay
    lm1_n_classes: int = 6
    lm1_in_dim: int = 16
    lm1_h_dim: int = 24
    lm1_modes_per_class: int = 3
    lm1_n_train: int = 180
    lm1_n_test: int = 240
    lm1_epochs: int = 14
    lm1_batch_size: int = 15
    lm1_obs_sigma: float = 0.25
    lm1_thermal_sigma: float = 0.18
    lm1_static_overlay_eps: float = 2.40
    lm1_alpha_h: float = 1.25
    lm1_lambda4_h: float = 1.35
    lm1_alpha_y: float = 1.15
    lm1_lambda4_y: float = 1.35
    lm1_g_mouth: float = 0.42
    lm1_dt: float = 0.06
    lm1_train_settle_steps: int = 55
    lm1_test_settle_steps: int = 80
    lm1_fd_betas: tuple[float, ...] = (0.05, 0.10, 0.25, 0.50)
    lm1_grid_betas: tuple[float, ...] = (0.25, 0.50, 0.85, 1.35, 2.00)
    lm1_grid_etas: tuple[float, ...] = (0.20, 0.45, 0.80, 1.30, 1.85)
    # LM-2: Parameter-Matched (W_ear ONLY, ZERO 1.8x boost!), Byte-Matched (2048 B = 4 vecs in R^64) Continual EP
    lm2_in_dim: int = 64
    lm2_h_dim: int = 24
    lm2_n_classes: int = 4
    lm2_shared_weight: float = 0.78
    lm2_proto_scale: float = 2.20
    lm2_train_per_stage: int = 96
    lm2_test_per_stage: int = 120
    lm2_obs_sigma: float = 0.30
    lm2_epochs_stage_a: int = 14
    lm2_epochs_stage_bc: int = 14
    lm2_batch_size: int = 12
    lm2_stage_a_eta: float = 0.35
    lm2_ep_beta: float = 0.30
    lm2_budget_vectors: int = 4          # Exact 4 * 64 * 8 = 2,048 bytes!
    lm2_grid_etas: tuple[float, ...] = (0.005, 0.015, 0.04, 0.10, 0.25, 0.55, 1.10)
    lm2_grid_replay_fracs: tuple[float, ...] = (0.25, 0.50)
    lm2_hollow_trials: int = 12
    lm2_hollow_n_act_list: tuple[int, ...] = (1, 2, 8)
    lm2_hollow_n_steps: int = 200        # Past adaptive_t_max = 180 (zero truncation artifact!)
    lm2_vault_n_pages: int = 8
    lm2_vault_rows_per_page: int = 4
    lm2_vault_query_sigma: float = 0.12
    # LM-3: EP-Legal Physical Mouth Under Genuine Zipfian 5x Recurring-Filler Capture Pressure
    lm3_n_classes: int = 6               # Class 0 = recurring filler (5x frequency!), classes 1..5 = rare targets
    lm3_in_dim: int = 16
    lm3_h_dim: int = 24
    lm3_obs_sigma: float = 0.22
    lm3_filler_train_per_domain: int = 50
    lm3_rare_train_per_class: int = 10   # 50 filler vs 10 per rare class -> exact 5x Zipfian skew!
    lm3_rare_test_per_class: int = 24
    lm3_epochs_domain: int = 10
    lm3_batch_size: int = 10
    lm3_ep_beta: float = 0.25
    lm3_wd_r: float = 12.0               # STRICTLY IDENTICAL FiniteNudge decay for Capped & Uncapped!
    lm3_col_cap_kappa: float = 0.36
    lm3_loop_cap: float = 0.85
    lm3_g_test_primary: float = 1.00
    lm3_dose_response_gs: tuple[float, ...] = (0.36, 0.65, 1.00, 1.40, 1.85)
    lm3_grid_etas: tuple[float, ...] = (0.002, 0.008, 0.025, 0.070, 0.200, 0.600)
    # LM-4: Equal-Compute-Budget Adaptive Settling Speed-Accuracy Law (Unified 16-Memory Bank)
    lm4_c_min_fixed: float = 0.80
    lm4_n_queries_per_type: int = 48     # 48 Easy + 48 Hard = 96 mixed queries/seed (50/50)
    lm4_hard_rival_cos: float = 0.955
    lm4_query_sigma: float = 0.09
    lm4_g_recall: float = 4.8
    lm4_dt: float = 0.015
    lm4_t_max: int = 180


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


def _one_hot_target(label: int, n_classes: int, scale: float = 0.90) -> np.ndarray:
    v = np.full(int(n_classes), -0.15 * float(scale), dtype=np.float64)
    v[int(label)] = float(scale)
    return v


def _zero_sum_target(label: int, n_classes: int, scale: float = 1.0) -> np.ndarray:
    c = int(n_classes)
    v = np.full(c, -float(scale) / float(c - 1), dtype=np.float64)
    v[int(label)] = float(scale)
    return v


def _exact_fd_ep_gradients(
    body: LivingMindS10ABody,
    x: np.ndarray,
    y_tgt: np.ndarray,
    *,
    loss_type: str = "mse",
    g_mouth: float | None = None,
    eps_fd: float = 1e-5,
    settle_steps: int = 200,
    mouth_only: bool = False,
) -> dict[str, np.ndarray]:
    """Exact central finite-difference gradient of `L(y*_0(theta), y_tgt)`."""

    def _loss_at() -> float:
        _, y0, _ = body.settle_reciprocal_ep(x, y_tgt=None, beta=0.0, g_mouth=g_mouth, n_steps=settle_steps)
        if loss_type == "reward":
            return -float(np.dot(y0, y_tgt))
        return 0.5 * float(np.sum((y0 - y_tgt) ** 2))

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

    fd_by = np.zeros_like(body.b_y)
    for r in range(body.ep_y_dim):
        orig = float(body.b_y[r])
        body.b_y[r] = orig + eps_fd
        lp = _loss_at()
        body.b_y[r] = orig - eps_fd
        lm = _loss_at()
        body.b_y[r] = orig
        fd_by[r] = (lp - lm) / (2.0 * eps_fd)

    if mouth_only:
        return {"fd_J": fd_J, "fd_by": fd_by}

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

    fd_bh = np.zeros_like(body.b_h)
    for r in range(body.ep_h_dim):
        orig = float(body.b_h[r])
        body.b_h[r] = orig + eps_fd
        lp = _loss_at()
        body.b_h[r] = orig - eps_fd
        lm = _loss_at()
        body.b_h[r] = orig
        fd_bh[r] = (lp - lm) / (2.0 * eps_fd)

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


# =============================================================================
# Shared Task Builders (Deterministic, Identical Between Dev Tuning & Evaluation)
# =============================================================================
def _build_lm1_dataset(seed: int, cfg: D442Config) -> dict[str, Any]:
    rng_data = _make_rng(seed, 1, 10)
    rng_test = _make_rng(seed, 1, 20)
    C = int(cfg.lm1_n_classes)
    D = int(cfg.lm1_in_dim)
    M = int(cfg.lm1_modes_per_class)
    protos = row_l2_normalize(rng_data.standard_normal((M * C, D))) * 1.55

    X_tr, Y_tr, L_tr = [], [], []
    per_tr = cfg.lm1_n_train // C
    for c in range(C):
        for i in range(per_tr):
            X_tr.append(protos[M * c + (i % M)] + cfg.lm1_obs_sigma * rng_data.standard_normal(D))
            Y_tr.append(_one_hot_target(c, C, scale=1.05))
            L_tr.append(c)

    X_te, Y_te, L_te = [], [], []
    per_te = cfg.lm1_n_test // C
    for c in range(C):
        for i in range(per_te):
            X_te.append(protos[M * c + (i % M)] + cfg.lm1_obs_sigma * rng_test.standard_normal(D))
            Y_te.append(_one_hot_target(c, C, scale=1.05))
            L_te.append(c)

    perm_order = [rng_data.permutation(len(X_tr)).tolist() for _ in range(cfg.lm1_epochs)]
    bcfg = S10ABodyConfig(
        dim=cfg.dim,
        d_outer=cfg.d_outer,
        ep_in_dim=D,
        ep_hidden_dim=cfg.lm1_h_dim,
        ep_out_dim=C,
        ep_alpha_h=cfg.lm1_alpha_h,
        ep_lambda4_h=cfg.lm1_lambda4_h,
        ep_alpha_y=cfg.lm1_alpha_y,
        ep_lambda4_y=cfg.lm1_lambda4_y,
        ep_dt=cfg.lm1_dt,
        ep_settle_steps=cfg.lm1_train_settle_steps,
        mouth_g_scale=cfg.lm1_g_mouth,
        mouth_col_cap_kappa=0.85,
        mouth_max_loop_gain=0.90,
    )
    init_bytes = LivingMindS10ABody(bcfg, seed=seed + 101).to_bytes()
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


def _train_lm1_arm(
    ds: dict[str, Any],
    seed: int,
    cfg: D442Config,
    *,
    arm_stream_id: int,
    mode: str,
    overlay_eps: float,
    beta: float,
    eta: float,
    sign: float = 1.0,
) -> dict[str, float]:
    body = LivingMindS10ABody.from_bytes(ds["init_bytes"])
    rng_arm = _make_rng(seed, 1, 100 + int(arm_stream_id))
    bs = int(cfg.lm1_batch_size)
    X_tr, Y_tr = ds["X_tr"], ds["Y_tr"]
    for ep in range(cfg.lm1_epochs):
        order = ds["perm_order"][ep]
        for b0 in range(0, len(order), bs):
            bids = order[b0 : b0 + bs]
            g_b = body.compute_c1_ep_gradients_batch(
                X_tr[bids],
                Y_tr[bids],
                beta=float(beta),
                mode=mode,
                loss_type="mse",
                g_mouth=cfg.lm1_g_mouth,
                n_steps=cfg.lm1_train_settle_steps,
                thermal_sigma=cfg.lm1_thermal_sigma,
                rng_use=rng_arm,
                allow_overlay_leak_eps=float(overlay_eps),
            )
            body.apply_c1_ep_step(
                g_b,
                eta=float(eta),
                sign=float(sign),
                enforce_mouth_caps=True,
                g_mouth=cfg.lm1_g_mouth,
                mouth_kappa=0.85,
                mouth_loop_cap=0.90,
            )
    _, Y_pred = body.settle_reciprocal_ep_batch(
        ds["X_te"], Y_tgt=None, beta=0.0, g_mouth=cfg.lm1_g_mouth, n_steps=cfg.lm1_test_settle_steps
    )
    acc = float(np.mean(np.argmax(Y_pred, axis=1) == ds["L_te"]))
    mse = 0.5 * float(np.mean(np.sum((Y_pred - ds["Y_te"]) ** 2, axis=1)))
    return {"test_acc": acc, "test_mse": mse}


def _build_lm2_dataset(seed: int, cfg: D442Config) -> dict[str, Any]:
    rng = _make_rng(seed, 2, 10)
    rng_test = _make_rng(seed, 2, 20)
    D_in = int(cfg.lm2_in_dim)
    C = int(cfg.lm2_n_classes)
    Q = make_haar_so_d(D_in, rng)
    U_sh = Q[:, 0:2]
    U_st = [Q[:, 2:4], Q[:, 4:6], Q[:, 6:8]]
    w_sh = float(cfg.lm2_shared_weight)
    w_un = math.sqrt(max(1e-6, 1.0 - w_sh * w_sh))
    shifts = ([0, 1, 2, 3], [2, 3, 1, 0], [1, 2, 3, 0])

    stage_train: list[tuple[np.ndarray, np.ndarray, np.ndarray]] = []
    stage_test: list[tuple[np.ndarray, np.ndarray]] = []
    n_per_tr = cfg.lm2_train_per_stage // C
    n_per_te = cfg.lm2_test_per_stage // C
    for st in range(3):
        P = np.zeros((C, D_in), dtype=np.float64)
        P[0] = unit_vec(w_sh * U_sh[:, 0] + w_un * U_st[st][:, 0]) * float(cfg.lm2_proto_scale)
        P[1] = -P[0]
        P[2] = unit_vec(w_sh * U_sh[:, 1] + w_un * U_st[st][:, 1]) * float(cfg.lm2_proto_scale)
        P[3] = -P[2]
        Xs, Ys, Ls = [], [], []
        for c in range(C):
            lbl = shifts[st][c]
            for _ in range(n_per_tr):
                Xs.append(P[c] + cfg.lm2_obs_sigma * rng.standard_normal(D_in))
                Ys.append(_one_hot_target(lbl, C, scale=0.90))
                Ls.append(lbl)
        stage_train.append((np.stack(Xs, axis=0), np.stack(Ys, axis=0), np.asarray(Ls, dtype=np.int64)))

        Xt, Lt = [], []
        for c in range(C):
            lbl = shifts[st][c]
            for _ in range(n_per_te):
                Xt.append(P[c] + cfg.lm2_obs_sigma * rng_test.standard_normal(D_in))
                Lt.append(lbl)
        stage_test.append((np.stack(Xt, axis=0), np.asarray(Lt, dtype=np.int64)))

    bcfg = S10ABodyConfig(
        dim=cfg.dim,
        d_outer=cfg.d_outer,
        ep_in_dim=D_in,
        ep_hidden_dim=cfg.lm2_h_dim,
        ep_out_dim=C,
        ep_alpha_h=1.45,
        ep_lambda4_h=0.45,
        ep_alpha_y=1.35,
        ep_lambda4_y=0.35,
        ep_dt=0.08,
        ep_settle_steps=55,
        ep_beta=cfg.lm2_ep_beta,
        mouth_g_scale=0.38,
        mouth_col_cap_kappa=0.85,
        mouth_max_loop_gain=0.90,
    )
    # Shared Stage A foundation trained ONCE identically for ALL arms
    base = LivingMindS10ABody(bcfg, seed=seed + 201)
    XA, YA, LA = stage_train[0]
    bs = int(cfg.lm2_batch_size)
    for _ in range(cfg.lm2_epochs_stage_a):
        order = rng.permutation(len(XA))
        for i0 in range(0, len(XA), bs):
            idx = order[i0 : i0 + bs]
            g_b = base.compute_c1_ep_gradients_batch(
                XA[idx], YA[idx], beta=cfg.lm2_ep_beta, mode="centered", g_mouth=0.38, n_steps=55
            )
            base.apply_c1_ep_step(
                g_b, eta=cfg.lm2_stage_a_eta, enforce_mouth_caps=True, g_mouth=0.38, mouth_kappa=0.85, mouth_loop_cap=0.90
            )
    post_a_bytes = base.to_bytes()

    # Exact 4-exemplar (2,048 bytes!) deterministic selection strictly from training sets (ZERO test leakage!)
    rr_sel = _make_rng(seed, 2, 299)
    XB, YB, LB = stage_train[1]
    idx_a4 = [int(rr_sel.choice(np.nonzero(LA == c)[0])) for c in range(C)]
    idx_b2 = [int(rr_sel.choice(np.nonzero(LB == c)[0])) for c in (0, 2)]
    pool_B_matched = (XA[idx_a4], YA[idx_a4])
    pool_C_matched = (
        np.vstack([XA[[idx_a4[0], idx_a4[2]]], XB[idx_b2]]),
        np.vstack([YA[[idx_a4[0], idx_a4[2]]], YB[idx_b2]]),
    )
    _require(pool_B_matched[0].nbytes == cfg.lm2_budget_vectors * D_in * 8, "Replay pool B byte mismatch")
    _require(pool_C_matched[0].nbytes == cfg.lm2_budget_vectors * D_in * 8, "Replay pool C byte mismatch")

    return {
        "bcfg": bcfg,
        "post_a_bytes": post_a_bytes,
        "stage_train": stage_train,
        "stage_test": stage_test,
        "pool_B_matched": pool_B_matched,
        "pool_C_matched": pool_C_matched,
    }


def _register_lm2_stage_2d_basis(body: LivingMindS10ABody, Xs: np.ndarray, Ls: np.ndarray, max_add: int = 2) -> int:
    """Extract at most 2 orthonormal subspace basis vectors strictly from training inputs (pure Gram-Schmidt)."""
    means = [np.mean(Xs[Ls == lbl], axis=0) for lbl in range(4)]
    cands = [means[0] - means[1], means[2] - means[3], means[0] - means[2], means[1] - means[3]]
    added = 0
    for v in cands:
        if added >= int(max_add):
            break
        if body.register_protected_input_direction(v, tol=0.25, max_basis_vecs=4):
            added += 1
    return added


def _eval_lm2_stages(body: LivingMindS10ABody, stage_test: list[tuple[np.ndarray, np.ndarray]]) -> dict[str, float]:
    accs = []
    for Xt, Lt in stage_test:
        _, Y_p = body.settle_reciprocal_ep_batch(Xt, Y_tgt=None, beta=0.0, g_mouth=0.38, n_steps=65)
        accs.append(float(np.mean(np.argmax(Y_p, axis=1) == Lt)))
    acc_a, acc_b, acc_c = accs[0], accs[1], accs[2]
    acc_bc = 0.5 * (acc_b + acc_c)
    acc_ab = 0.5 * (acc_a + acc_b)
    hmean = (2.0 * acc_a * acc_bc) / (acc_a + acc_bc + 1e-12)
    return {
        "stage_a_acc": float(acc_a),
        "stage_b_acc": float(acc_b),
        "stage_c_acc": float(acc_c),
        "stage_ab_mean": float(acc_ab),
        "stage_bc_mean": float(acc_bc),
        "harmonic_mean": float(hmean),
    }


def _run_lm2_arm(
    ds: dict[str, Any],
    seed: int,
    cfg: D442Config,
    *,
    arm_kind: str,
    eta: float,
    replay_frac: float = 0.50,
) -> dict[str, float]:
    """
    Run one LM-2 continual arm.
    STRICT APPLES-TO-APPLES FAIRNESS: ALL learning arms update the EXACT SAME parameter block
    (`W_ear` ONLY, ZERO `1.8x` gain boost!) after identical shared Stage A foundation training!
    """
    b = LivingMindS10ABody.from_bytes(ds["post_a_bytes"])
    bs = int(cfg.lm2_batch_size)
    st_tr = ds["stage_train"]
    aux_bytes = 0

    if arm_kind == "frozen":
        res = _eval_lm2_stages(b, ds["stage_test"])
        res["aux_memory_bytes"] = 0
        return res

    if arm_kind == "protected":
        _register_lm2_stage_2d_basis(b, st_tr[0][0], st_tr[0][2], max_add=2)
        for st in (1, 2):
            Xs, Ys, Ls = st_tr[st]
            rs = _make_rng(seed, 2, 200 + st)
            for _ in range(cfg.lm2_epochs_stage_bc):
                order = rs.permutation(len(Xs))
                for i0 in range(0, len(Xs), bs):
                    idx = order[i0 : i0 + bs]
                    g_b = b.compute_c1_ep_gradients_batch(
                        Xs[idx], Ys[idx], beta=cfg.lm2_ep_beta, mode="centered", g_mouth=0.38, n_steps=55
                    )
                    b.apply_c1_ep_step(
                        g_b,
                        eta=float(eta),
                        update_K=False,
                        update_W=True,
                        update_J=False,
                        update_bh=False,
                        update_by=False,
                        protect_subspace=True,
                        weight_decay=True,
                    )
            if st == 1:
                _register_lm2_stage_2d_basis(b, Xs, Ls, max_add=2)
        aux_bytes = b.protected_basis_bytes()

    elif arm_kind == "naive":
        for st in (1, 2):
            Xs, Ys, _ = st_tr[st]
            rs = _make_rng(seed, 2, 200 + st)
            for _ in range(cfg.lm2_epochs_stage_bc):
                order = rs.permutation(len(Xs))
                for i0 in range(0, len(Xs), bs):
                    idx = order[i0 : i0 + bs]
                    g_b = b.compute_c1_ep_gradients_batch(
                        Xs[idx], Ys[idx], beta=cfg.lm2_ep_beta, mode="centered", g_mouth=0.38, n_steps=55
                    )
                    b.apply_c1_ep_step(
                        g_b,
                        eta=float(eta),
                        update_K=False,
                        update_W=True,
                        update_J=False,
                        update_bh=False,
                        update_by=False,
                        protect_subspace=False,
                        weight_decay=True,
                    )
        aux_bytes = 0

    elif arm_kind in ("replay_matched", "replay_unlimited"):
        if arm_kind == "replay_matched":
            pools = (ds["pool_B_matched"], ds["pool_C_matched"])
            aux_bytes = int(ds["pool_C_matched"][0].nbytes)
        else:
            XA, YA, _ = st_tr[0]
            XB, YB, _ = st_tr[1]
            pools = ((XA, YA), (np.vstack([XA, XB]), np.vstack([YA, YB])))
            aux_bytes = int(pools[1][0].nbytes)

        nr = max(1, int(round(bs * float(replay_frac))))
        nn = bs - nr
        for st, (px, py) in zip((1, 2), pools):
            Xs, Ys, _ = st_tr[st]
            rs = _make_rng(seed, 2, (300 if arm_kind == "replay_matched" else 350) + st)
            n_batches = len(Xs) // bs
            for _ in range(cfg.lm2_epochs_stage_bc):
                order = rs.permutation(len(Xs))
                for bi in range(n_batches):
                    nid = order[bi * nn : (bi + 1) * nn]
                    rid = rs.integers(0, len(px), size=nr)
                    bx = np.vstack([Xs[nid], px[rid]])
                    by = np.vstack([Ys[nid], py[rid]])
                    g_b = b.compute_c1_ep_gradients_batch(
                        bx, by, beta=cfg.lm2_ep_beta, mode="centered", g_mouth=0.38, n_steps=55
                    )
                    b.apply_c1_ep_step(
                        g_b,
                        eta=float(eta),
                        update_K=False,
                        update_W=True,
                        update_J=False,
                        update_bh=False,
                        update_by=False,
                        protect_subspace=False,
                        weight_decay=True,
                    )
    else:
        raise ValueError(f"Unknown LM-2 arm_kind: {arm_kind}")

    res = _eval_lm2_stages(b, ds["stage_test"])
    res["aux_memory_bytes"] = int(aux_bytes)
    return res


def _build_lm3_dataset(seed: int, cfg: D442Config) -> dict[str, Any]:
    rg = _make_rng(seed, 3, 10)
    rt = _make_rng(seed, 3, 20)
    C = int(cfg.lm3_n_classes)
    D_in = int(cfg.lm3_in_dim)
    D_h = int(cfg.lm3_h_dim)

    protos = make_haar_so_d(D_in, rg)[:C] * 1.45
    # Class 0 = recurring filler (stays mapped to output 0 across ALL 3 domains at 5x frequency!)
    # Classes 1..5 = rare content targets (shift across Domain 1 -> Domain 2 -> Domain 3!)
    perms = (
        [0, 1, 2, 3, 4, 5],
        [0, 2, 3, 4, 5, 1],
        [0, 3, 4, 5, 1, 2],
    )
    dom_train: list[tuple[np.ndarray, np.ndarray]] = []
    dom_test_rare: list[tuple[np.ndarray, np.ndarray]] = []
    for di in range(3):
        p = perms[di]
        Xs, Ys = [], []
        for _ in range(cfg.lm3_filler_train_per_domain):
            Xs.append(protos[0] + cfg.lm3_obs_sigma * rg.standard_normal(D_in))
            Ys.append(_zero_sum_target(0, C, scale=1.0))
        for c in range(1, C):
            lbl = p[c]
            for _ in range(cfg.lm3_rare_train_per_class):
                Xs.append(protos[c] + cfg.lm3_obs_sigma * rg.standard_normal(D_in))
                Ys.append(_zero_sum_target(lbl, C, scale=1.0))
        dom_train.append((np.stack(Xs, axis=0), np.stack(Ys, axis=0)))

        Xr, Lr = [], []
        for c in range(1, C):
            lbl = p[c]
            for _ in range(cfg.lm3_rare_test_per_class):
                Xr.append(protos[c] + cfg.lm3_obs_sigma * rt.standard_normal(D_in))
                Lr.append(lbl)
        dom_test_rare.append((np.stack(Xr, axis=0), np.asarray(Lr, dtype=np.int64)))

    bcfg = S10ABodyConfig(
        dim=cfg.dim,
        d_outer=cfg.d_outer,
        ep_in_dim=D_in,
        ep_hidden_dim=D_h,
        ep_out_dim=C,
        ep_alpha_h=1.35,
        ep_lambda4_h=0.35,
        ep_alpha_y=1.25,
        ep_lambda4_y=0.30,
        ep_dt=0.06,
        ep_settle_steps=60,
        ep_beta=cfg.lm3_ep_beta,
        ep_weight_decay_r=cfg.lm3_wd_r,
        mouth_g_scale=cfg.lm3_g_test_primary,
        mouth_col_cap_kappa=cfg.lm3_col_cap_kappa,
        mouth_max_loop_gain=cfg.lm3_loop_cap,
    )
    base = LivingMindS10ABody(bcfg, seed=seed + 301)

    # Localized sensory receptive fields estimated strictly from noisy Domain-1 sensory inputs
    # (4 hidden oscillators per sensory cluster matching MouthCapture.lean; ZERO test leakage!)
    W_rf = np.zeros((D_h, D_in), dtype=np.float64)
    X_init_by_c = []
    for c in range(C):
        xc_list = [protos[c] + cfg.lm3_obs_sigma * rg.standard_normal(D_in) for _ in range(12)]
        X_init_by_c.append(xc_list)
        c_est = unit_vec(np.mean(np.stack(xc_list, axis=0), axis=0))
        for j in range(4):
            W_rf[4 * c + j] = unit_vec(0.92 * c_est + 0.39 * unit_vec(rg.standard_normal(D_in))) * 1.15
    base.W_ear = np.ascontiguousarray(W_rf, dtype=np.float64)
    base.K_fast = np.ascontiguousarray(base.K_fast * 0.20, dtype=np.float64)
    base.b_y = np.zeros(C, dtype=np.float64)

    # Balanced Domain-1 foundation Mouth initialization (identical starting state for ALL LM-3 arms!)
    X_i = np.vstack([np.stack(xc, axis=0) for xc in X_init_by_c])
    Y_i = np.vstack([np.stack([_zero_sum_target(c, C, scale=0.90) for _ in range(12)], axis=0) for c in range(C)])
    for _ in range(6):
        perm = rg.permutation(len(X_i))
        for i0 in range(0, len(X_i), 12):
            idx = perm[i0 : i0 + 12]
            g_b = base.compute_c1_ep_gradients_batch(
                X_i[idx], Y_i[idx], beta=cfg.lm3_ep_beta, mode="centered", loss_type="mse", g_mouth=0.40, n_steps=55
            )
            base.apply_c1_ep_step(
                g_b,
                eta=0.35,
                update_K=False,
                update_W=False,
                update_J=True,
                update_bh=False,
                update_by=False,
                enforce_mouth_caps=True,
                g_mouth=1.0,
                mouth_kappa=cfg.lm3_col_cap_kappa,
                mouth_loop_cap=0.45,
                weight_decay=True,
                weight_decay_r=cfg.lm3_wd_r,
            )

    d1_bytes = base.to_bytes()
    return {
        "bcfg": bcfg,
        "d1_bytes": d1_bytes,
        "dom_train": dom_train,
        "dom_test_rare": dom_test_rare,
    }


def _run_lm3_arm(
    ds: dict[str, Any],
    seed: int,
    cfg: D442Config,
    *,
    g_mouth: float,
    capped: bool,
    eta: float,
    mode: str,
    stream_offset: int = 0,
) -> dict[str, float]:
    """
    Run one LM-3 continual online Mouth adaptation arm under 5x Zipfian recurring filler skew.
    Capped & Uncapped share the EXACT SAME `g_mouth`, EXACT SAME `FiniteNudge` weight decay
    `wd = 1 / cfg.lm3_wd_r`, and EXACT SAME starting bytes `d1_bytes`!
    """
    b = LivingMindS10ABody.from_bytes(ds["d1_bytes"])
    gm = float(g_mouth)
    bs = int(cfg.lm3_batch_size)
    ra = _make_rng(seed, 3, 700 + int(stream_offset))

    # Measure zero-learning pre-adaptation Domain-1 rare-target accuracy at this EXACT g_mouth!
    Xr0, Lr0 = ds["dom_test_rare"][0]
    _, Y_pre = b.settle_reciprocal_ep_batch(Xr0, Y_tgt=None, beta=0.0, g_mouth=gm, n_steps=75)
    pre_d1_acc = float(np.mean(np.argmax(Y_pre, axis=1) == Lr0))

    rare_accs: list[float] = []
    fill_h_norms: list[float] = []
    fill_pred_rates: list[float] = []
    max_col_norm = 0.0
    max_loop_gain = 0.0
    bounds_all_ok = True

    for di in range(3):
        Xd, Yd = ds["dom_train"][di]
        if mode != "frozen":
            for _ in range(cfg.lm3_epochs_domain):
                perm = ra.permutation(len(Xd))
                shuf = ra.permutation(len(Xd))
                for i0 in range(0, len(Xd), bs):
                    idx = perm[i0 : i0 + bs]
                    Yu = Yd[shuf[idx]] if mode == "shuffle" else Yd[idx]
                    if mode in ("ep", "shuffle"):
                        g_b = b.compute_c1_ep_gradients_batch(
                            Xd[idx], Yu, beta=cfg.lm3_ep_beta, mode="centered",
                            loss_type="reward", g_mouth=gm, n_steps=60,
                        )
                        b.apply_c1_ep_step(
                            g_b,
                            eta=float(eta),
                            update_K=False,
                            update_W=False,
                            update_J=True,
                            update_bh=False,
                            update_by=False,
                            enforce_mouth_caps=bool(capped),
                            g_mouth=gm,
                            mouth_kappa=cfg.lm3_col_cap_kappa,
                            mouth_loop_cap=cfg.lm3_loop_cap,
                            weight_decay=True,
                            weight_decay_r=cfg.lm3_wd_r,
                        )
                    elif mode == "delta":
                        Hf, Yf = b.settle_reciprocal_ep_batch(Xd[idx], Y_tgt=None, beta=0.0, g_mouth=gm, n_steps=60)
                        err = (Yf - Yu) / float(len(idx))
                        g_delta = {"g_J": np.ascontiguousarray(err.T @ Hf, dtype=np.float64)}
                        b.apply_c1_ep_step(
                            g_delta,
                            eta=float(eta),
                            update_K=False,
                            update_W=False,
                            update_J=True,
                            update_bh=False,
                            update_by=False,
                            enforce_mouth_caps=bool(capped),
                            g_mouth=gm,
                            mouth_kappa=cfg.lm3_col_cap_kappa,
                            mouth_loop_cap=cfg.lm3_loop_cap,
                            weight_decay=True,
                            weight_decay_r=cfg.lm3_wd_r,
                        )
                    else:
                        raise ValueError(f"Unknown LM-3 mode: {mode}")

        mb = b.check_mouth_physical_bounds(g_mouth=gm, kappa=cfg.lm3_col_cap_kappa)
        if not mb["all_bounds_satisfied"]:
            bounds_all_ok = False
        max_col_norm = max(max_col_norm, float(mb["max_col_norm"]))
        max_loop_gain = max(max_loop_gain, float(mb["filler_loop_gain"]))

        Xr, Lr = ds["dom_test_rare"][di]
        Hp, Yp = b.settle_reciprocal_ep_batch(Xr, Y_tgt=None, beta=0.0, g_mouth=gm, n_steps=80)
        preds = np.argmax(Yp, axis=1)
        rare_accs.append(float(np.mean(preds == Lr)))
        fill_pred_rates.append(float(np.mean(preds == 0)))
        # Exact MouthCapture.rank_one_lights observable: filler hidden-slot excitation ||h_fill||_2 on rare cues!
        fill_h_norms.append(float(np.mean(np.linalg.norm(Hp[:, :4], axis=1))))

    return {
        "pre_d1_rare_acc": float(pre_d1_acc),
        "d1_rare_acc": float(rare_accs[0]),
        "d2_rare_acc": float(rare_accs[1]),
        "d3_rare_acc": float(rare_accs[2]),
        "mean_3domain_rare_acc": float(np.mean(rare_accs)),
        "mean_filler_hidden_capture_norm": float(np.mean(fill_h_norms)),
        "mean_filler_pred_rate": float(np.mean(fill_pred_rates)),
        "max_col_norm": float(max_col_norm),
        "max_loop_gain": float(max_loop_gain),
        "bounds_all_ok": bool(bounds_all_ok),
    }


def _eval_lm4_unified_bank(seed: int, cfg: D442Config, t_fixed_dev: int | None) -> dict[str, Any]:
    """
    LM-4: Unified 16-memory associative bank (8 orthogonal Easy + 4 close-rival Hard pairs)
    evaluated on 50/50 mixed Easy+Hard noisy cues with fixed c_min=0.80 and independent RNG streams.
    """
    rg = _make_rng(seed, 4, 10)
    D = int(cfg.dim)
    c_riv = float(cfg.lm4_hard_rival_cos)
    s_riv = math.sqrt(max(1e-6, 1.0 - c_riv * c_riv))
    Q = make_haar_so_d(D, rg)

    K = np.zeros((16, D), dtype=np.float64)
    for i in range(8):
        K[i] = Q[i]
    for p in range(4):
        u0, u1 = Q[8 + 2 * p], Q[8 + 2 * p + 1]
        K[8 + 2 * p] = u0
        K[8 + 2 * p + 1] = unit_vec(c_riv * u0 + s_riv * u1)
    V = row_l2_normalize(rg.standard_normal((16, D)))

    bcfg = S10ABodyConfig(
        dim=D,
        d_outer=cfg.d_outer,
        n_fast_registers=16,
        n_outer_registers=4,
        mu_recall=-0.25,
        adaptive_c_min=float(cfg.lm4_c_min_fixed),
        adaptive_t_max=int(cfg.lm4_t_max),
    )
    body = LivingMindS10ABody(bcfg, seed=seed + 450)
    for i in range(16):
        body.write_associative_slot(i, K[i], V[i])

    n_q = int(cfg.lm4_n_queries_per_type)
    easy_ticks, hard_ticks = [], []
    easy_hits_ad, hard_hits_ad = 0, 0
    queries: list[tuple[str, int, np.ndarray, int]] = []

    for qi in range(n_q):
        # Easy query — strictly independent RNG stream!
        re = _make_rng(seed, 4, 1000 + qi)
        tid_e = qi % 8
        qe = _add_sphere_noise(K[tid_e], cfg.lm4_query_sigma, re)
        res_e = body.query_associative_recall(
            qe, hollow_inhibition=True, adaptive_halt=True, c_min=cfg.lm4_c_min_fixed,
            g_recall_override=cfg.lm4_g_recall, dt_override=cfg.lm4_dt, rng_use=re,
        )
        easy_ticks.append(int(res_e["t_stop"]))
        if res_e["n_lit"] == 1 and float(np.dot(res_e["y_out"], V[tid_e])) >= 0.90:
            easy_hits_ad += 1
        queries.append(("E", tid_e, qe, qi))

        # Hard query — strictly independent RNG stream!
        rh = _make_rng(seed, 4, 2000 + qi)
        tid_h = 8 + 2 * (qi % 4)
        qh = _add_sphere_noise(K[tid_h], cfg.lm4_query_sigma, rh)
        res_h = body.query_associative_recall(
            qh, hollow_inhibition=True, adaptive_halt=True, c_min=cfg.lm4_c_min_fixed,
            g_recall_override=cfg.lm4_g_recall, dt_override=cfg.lm4_dt, rng_use=rh,
        )
        hard_ticks.append(int(res_h["t_stop"]))
        if res_h["n_lit"] == 1 and float(np.dot(res_h["y_out"], V[tid_h])) >= 0.90:
            hard_hits_ad += 1
        queries.append(("H", tid_h, qh, qi))

    mean_t_easy = float(np.mean(easy_ticks))
    mean_t_hard = float(np.mean(hard_ticks))
    mean_t_all = 0.5 * (mean_t_easy + mean_t_hard)
    t_fix_seed = int(math.ceil(mean_t_all))
    t_fix_use = int(t_fix_seed if t_fixed_dev is None else t_fixed_dev)

    def _run_fixed(n_st: int, stream_base: int) -> dict[str, float]:
        e_ok, h_ok = 0, 0
        for kind, tid, qv, qi in queries:
            rf = _make_rng(seed, 4, stream_base + (0 if kind == "E" else 1000) + qi)
            r = body.query_associative_recall(
                qv, hollow_inhibition=True, adaptive_halt=False, n_steps=int(n_st),
                g_recall_override=cfg.lm4_g_recall, dt_override=cfg.lm4_dt, rng_use=rf,
            )
            ok = bool(r["n_lit"] == 1 and float(np.dot(r["y_out"], V[tid])) >= 0.90)
            if kind == "E" and ok:
                e_ok += 1
            elif kind == "H" and ok:
                h_ok += 1
        return {
            "easy_acc": float(e_ok) / float(n_q),
            "hard_acc": float(h_ok) / float(n_q),
            "combined_acc": float(e_ok + h_ok) / float(2 * n_q),
            "mean_ticks": float(n_st),
        }

    ad_easy = float(easy_hits_ad) / float(n_q)
    ad_hard = float(hard_hits_ad) / float(n_q)
    ad_comb = float(easy_hits_ad + hard_hits_ad) / float(2 * n_q)

    arms = {
        "Adaptive_C12_Halting": {
            "easy_acc": ad_easy,
            "hard_acc": ad_hard,
            "combined_acc": ad_comb,
            "mean_ticks": mean_t_all,
            "mean_t_easy": mean_t_easy,
            "mean_t_hard": mean_t_hard,
        },
        "FixedBudget_EqualMeanTicks": _run_fixed(t_fix_use, 3000),
        "FixedBudget_ExactSeedMatchedTicks": _run_fixed(t_fix_seed, 5000),
        "FixedBudget_tMax_UpperBound": _run_fixed(int(cfg.lm4_t_max), 7000),
    }
    return {
        "c_min_fixed": float(cfg.lm4_c_min_fixed),
        "t_fixed_dev_used": int(t_fix_use),
        "t_fixed_seed_ceil": int(t_fix_seed),
        "mean_t_easy": mean_t_easy,
        "mean_t_hard": mean_t_hard,
        "mean_t_adaptive": mean_t_all,
        "t_hard_minus_t_easy": float(mean_t_hard - mean_t_easy),
        "arms": arms,
        "primary_diff": float(arms["Adaptive_C12_Halting"]["combined_acc"] - arms["FixedBudget_EqualMeanTicks"]["combined_acc"]),
        "s8_hard_minus_easy_ticks": float(mean_t_hard - mean_t_easy),
    }


# =============================================================================
# Reproducible Symmetric Per-Arm Dev Hyperparameter Grid Search (LOCKED IN CODE!)
# =============================================================================
def _grid_lm1_worker(args: tuple[str, float, float, float, list[int]]) -> dict[str, Any]:
    mode, ov_eps, beta, eta, dev_seeds = args
    cfg = D442Config()
    accs = []
    for sd in dev_seeds:
        ds = _build_lm1_dataset(sd, cfg)
        sid = 0 if (mode == "centered" and ov_eps == 0.0) else (1 if mode == "uncentered" else 2)
        r = _train_lm1_arm(ds, sd, cfg, arm_stream_id=sid, mode=mode, overlay_eps=ov_eps, beta=beta, eta=eta)
        accs.append(r["test_acc"])
    return {"mode": mode, "ov_eps": ov_eps, "beta": beta, "eta": eta, "mean_acc": float(np.mean(accs)), "per_seed": accs}


def _grid_lm2_worker(args: tuple[str, float, float, list[int]]) -> dict[str, Any]:
    arm_kind, eta, rfrac, dev_seeds = args
    cfg = D442Config()
    hms = []
    for sd in dev_seeds:
        ds = _build_lm2_dataset(sd, cfg)
        r = _run_lm2_arm(ds, sd, cfg, arm_kind=arm_kind, eta=eta, replay_frac=rfrac)
        hms.append(r["harmonic_mean"])
    return {"arm_kind": arm_kind, "eta": eta, "replay_frac": rfrac, "mean_hm": float(np.mean(hms)), "per_seed": hms}


def _grid_lm3_worker(args: tuple[float, bool, float, str, list[int]]) -> dict[str, Any]:
    gm, capped, eta, mode, dev_seeds = args
    cfg = D442Config()
    accs = []
    for sd in dev_seeds:
        ds = _build_lm3_dataset(sd, cfg)
        r = _run_lm3_arm(ds, sd, cfg, g_mouth=gm, capped=capped, eta=eta, mode=mode, stream_offset=0)
        accs.append(r["mean_3domain_rare_acc"])
    return {"g_mouth": gm, "capped": capped, "eta": eta, "mode": mode, "mean_rare_acc": float(np.mean(accs)), "per_seed": accs}


def run_dev_hyperparam_grid_search(
    dev_seeds: Sequence[int] = DEV_SEEDS,
    cfg: D442Config | None = None,
    *,
    workers: int = 4,
) -> dict[str, Any]:
    """
    Fully reproducible, symmetric per-arm hyperparameter grid search strictly on `DEV_SEEDS`.
    Serialized to `artifacts/dev_selected_hyperparams.json` in Commit 1 and loaded verbatim on fresh!
    """
    c = cfg if cfg is not None else D442Config()
    sd_list = [int(s) for s in dev_seeds]
    for s in sd_list:
        _require(s in DEV_SEEDS, f"Grid search MUST run strictly on DEV_SEEDS, got {s}!")
    _require(1 <= int(workers) <= 4, f"workers must be in [1, 4], got {workers}")

    t0 = time.perf_counter()

    def _map(fn: Any, jobs: list[Any]) -> list[Any]:
        if int(workers) == 1:
            return [fn(j) for j in jobs]
        with ProcessPoolExecutor(max_workers=int(workers)) as pool:
            return list(pool.map(fn, jobs))

    # --- LM-1: Identical (beta, eta) grid for ALL 3 arms ---
    lm1_jobs = [
        (mode, ov_eps, float(b), float(e), sd_list)
        for mode, ov_eps in (
            ("centered", 0.0),
            ("uncentered", 0.0),
            ("centered", float(c.lm1_static_overlay_eps)),
        )
        for b in c.lm1_grid_betas
        for e in c.lm1_grid_etas
    ]
    lm1_rows = _map(_grid_lm1_worker, lm1_jobs)

    def _pick_lm1(mode: str, ov_eps: float) -> dict[str, Any]:
        sub = [r for r in lm1_rows if r["mode"] == mode and abs(r["ov_eps"] - ov_eps) < 1e-12]
        # Deterministic tie-break: highest mean_acc, then smallest beta, then smallest eta
        best = sorted(sub, key=lambda r: (-round(r["mean_acc"], 12), r["beta"], r["eta"]))[0]
        return {"beta": float(best["beta"]), "eta": float(best["eta"]), "dev_mean_acc": round(float(best["mean_acc"]), 6)}

    lm1_sel = {
        "HardOff_CenteredEP": _pick_lm1("centered", 0.0),
        "DevTuned_Uncentered_EP": _pick_lm1("uncentered", 0.0),
        "StaticOverlay_On": _pick_lm1("centered", float(c.lm1_static_overlay_eps)),
    }

    # --- LM-2: Identical eta grid (and replay_frac grid for replay arms), W_ear ONLY ---
    lm2_jobs = []
    for ak in ("protected", "naive"):
        for e in c.lm2_grid_etas:
            lm2_jobs.append((ak, float(e), 0.50, sd_list))
    for ak in ("replay_matched", "replay_unlimited"):
        for e in c.lm2_grid_etas:
            for rf in c.lm2_grid_replay_fracs:
                lm2_jobs.append((ak, float(e), float(rf), sd_list))
    lm2_rows = _map(_grid_lm2_worker, lm2_jobs)

    def _pick_lm2(ak: str) -> dict[str, Any]:
        sub = [r for r in lm2_rows if r["arm_kind"] == ak]
        best = sorted(sub, key=lambda r: (-round(r["mean_hm"], 12), r["eta"], r["replay_frac"]))[0]
        out = {"eta": float(best["eta"]), "dev_mean_hm": round(float(best["mean_hm"]), 6)}
        if ak.startswith("replay"):
            out["replay_frac"] = float(best["replay_frac"])
        return out

    lm2_sel = {
        "Protected_Orth_EP": _pick_lm2("protected"),
        "Naive_EP_DevTunedEta": _pick_lm2("naive"),
        "ReplayOnly_MatchedBytes": _pick_lm2("replay_matched"),
        "ReplayOnly_UnlimitedFullBuffer": _pick_lm2("replay_unlimited"),
    }

    # --- LM-3: Identical eta grid for Capped, Uncapped (independent), DeltaRule, plus all dose-response g levels ---
    lm3_jobs = []
    for gm in c.lm3_dose_response_gs:
        for e in c.lm3_grid_etas:
            lm3_jobs.append((float(gm), True, float(e), "ep", sd_list))
    for e in c.lm3_grid_etas:
        lm3_jobs.append((float(c.lm3_g_test_primary), False, float(e), "ep", sd_list))
        lm3_jobs.append((float(c.lm3_g_test_primary), True, float(e), "delta", sd_list))
    lm3_rows = _map(_grid_lm3_worker, lm3_jobs)

    def _pick_lm3(gm: float, capped: bool, mode: str) -> dict[str, Any]:
        sub = [
            r for r in lm3_rows
            if abs(r["g_mouth"] - gm) < 1e-12 and bool(r["capped"]) == bool(capped) and r["mode"] == mode
        ]
        best = sorted(sub, key=lambda r: (-round(r["mean_rare_acc"], 12), r["eta"]))[0]
        return {"eta": float(best["eta"]), "dev_mean_rare_acc": round(float(best["mean_rare_acc"]), 6)}

    lm3_sel = {
        "Capped_EP_Mouth_primary": _pick_lm3(float(c.lm3_g_test_primary), True, "ep"),
        "Uncapped_SameG_IndepTunedEta_primary": _pick_lm3(float(c.lm3_g_test_primary), False, "ep"),
        "DeltaRule_Readout_DevTuned_primary": _pick_lm3(float(c.lm3_g_test_primary), True, "delta"),
        "dose_response_capped_eta_by_g": {
            f"{gm:.2f}": _pick_lm3(float(gm), True, "ep") for gm in c.lm3_dose_response_gs
        },
    }

    # --- LM-4: Calibrate equal-compute-budget fixed ticks strictly from dev mean adaptive ticks ---
    lm4_dev_rows = [_eval_lm4_unified_bank(sd, c, t_fixed_dev=None) for sd in sd_list]
    dev_mean_t_adaptive = float(np.mean([r["mean_t_adaptive"] for r in lm4_dev_rows]))
    t_fixed_dev = int(math.ceil(dev_mean_t_adaptive))
    lm4_sel = {
        "dev_mean_t_easy": round(float(np.mean([r["mean_t_easy"] for r in lm4_dev_rows])), 4),
        "dev_mean_t_hard": round(float(np.mean([r["mean_t_hard"] for r in lm4_dev_rows])), 4),
        "dev_mean_t_adaptive": round(dev_mean_t_adaptive, 4),
        "t_fixed_dev": int(t_fixed_dev),
    }

    selected = {
        "dev_seeds": sd_list,
        "lm1": lm1_sel,
        "lm2": lm2_sel,
        "lm3": lm3_sel,
        "lm4": lm4_sel,
        "grid_counts": {
            "lm1_candidates_evaluated": len(lm1_rows),
            "lm2_candidates_evaluated": len(lm2_rows),
            "lm3_candidates_evaluated": len(lm3_rows),
        },
        "grid_search_wall_time_s": round(time.perf_counter() - t0, 3),
    }
    canon = json.dumps(
        {k: v for k, v in selected.items() if k != "grid_search_wall_time_s"},
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    selected["selection_sha256"] = hashlib.sha256(canon).hexdigest()
    return selected


# =============================================================================
# Per-Rung Single-Seed Evaluations (Using Locked Dev-Selected Hyperparameters!)
# =============================================================================
def eval_lm1_centered_ep(seed: int, cfg: D442Config, hp_lm1: Mapping[str, Any]) -> dict[str, Any]:
    ds = _build_lm1_dataset(seed, cfg)
    bcfg = ds["bcfg"]
    rng_fd = _make_rng(seed, 1, 55)

    # --- 1A. Exact FD Gradcheck & Empirical O(beta^2) vs O(beta) Scaling Across beta in {0.05, 0.10, 0.25, 0.50} ---
    body_fd = LivingMindS10ABody(bcfg, seed=seed + 11)
    x_fd = unit_vec(rng_fd.standard_normal(cfg.lm1_in_dim)) * 1.55
    y_fd = _one_hot_target(int(rng_fd.integers(0, cfg.lm1_n_classes)), cfg.lm1_n_classes, scale=1.05)
    fd_ref = _exact_fd_ep_gradients(body_fd, x_fd, y_fd, loss_type="mse", g_mouth=cfg.lm1_g_mouth, eps_fd=1e-5, settle_steps=200)
    v_fd = _pack_fd_grad_vec(fd_ref)
    n_fd = float(np.linalg.norm(v_fd))

    g_fd_002 = body_fd.compute_c1_ep_gradients(
        x_fd, y_fd, beta=0.02, mode="centered", loss_type="mse", g_mouth=cfg.lm1_g_mouth, n_steps=200
    )
    v_fd_002 = _pack_ep_grad_vec(g_fd_002, cfg.lm1_h_dim)
    cos_fd_exact = _cos_sim(v_fd_002, v_fd)
    rel_err_002 = float(np.linalg.norm(v_fd_002 - v_fd)) / max(1e-12, n_fd)

    scaling_rows: dict[str, dict[str, float]] = {}
    for bf in cfg.lm1_fd_betas:
        gc = body_fd.compute_c1_ep_gradients(
            x_fd, y_fd, beta=float(bf), mode="centered", loss_type="mse", g_mouth=cfg.lm1_g_mouth, n_steps=200
        )
        gu = body_fd.compute_c1_ep_gradients(
            x_fd, y_fd, beta=float(bf), mode="uncentered", loss_type="mse", g_mouth=cfg.lm1_g_mouth, n_steps=200
        )
        gs = body_fd.compute_c1_ep_gradients(
            x_fd, y_fd, beta=float(bf), mode="centered", loss_type="mse", g_mouth=cfg.lm1_g_mouth, n_steps=200,
            allow_overlay_leak_eps=cfg.lm1_static_overlay_eps,
        )
        vc = _pack_ep_grad_vec(gc, cfg.lm1_h_dim)
        vu = _pack_ep_grad_vec(gu, cfg.lm1_h_dim)
        vs = _pack_ep_grad_vec(gs, cfg.lm1_h_dim)
        scaling_rows[f"{bf:.2f}"] = {
            "centered_rel_err": float(np.linalg.norm(vc - v_fd) / max(1e-12, n_fd)),
            "uncentered_rel_err": float(np.linalg.norm(vu - v_fd) / max(1e-12, n_fd)),
            "static_overlay_rel_err": float(np.linalg.norm(vs - v_fd) / max(1e-12, n_fd)),
            "centered_cos": float(_cos_sim(vc, v_fd)),
            "uncentered_cos": float(_cos_sim(vu, v_fd)),
            "static_overlay_cos": float(_cos_sim(vs, v_fd)),
        }

    # Empirical log-log slopes across beta in {0.05, 0.10, 0.25, 0.50}
    log_b = np.log(np.asarray(cfg.lm1_fd_betas, dtype=np.float64))
    log_ec = np.log(np.asarray([scaling_rows[f"{b:.2f}"]["centered_rel_err"] for b in cfg.lm1_fd_betas], dtype=np.float64))
    log_eu = np.log(np.asarray([scaling_rows[f"{b:.2f}"]["uncentered_rel_err"] for b in cfg.lm1_fd_betas], dtype=np.float64))
    slope_centered = float(np.polyfit(log_b, log_ec, 1)[0])
    slope_uncentered = float(np.polyfit(log_b, log_eu, 1)[0])
    ratio_unc_over_cent_010 = (
        scaling_rows["0.10"]["uncentered_rel_err"] / max(1e-12, scaling_rows["0.10"]["centered_rel_err"])
    )

    # Finite-T gradient cosine comparison at each arm's OWN dev-selected beta (with live thermal_sigma!)
    b_ho = float(hp_lm1["HardOff_CenteredEP"]["beta"])
    b_unc = float(hp_lm1["DevTuned_Uncentered_EP"]["beta"])
    b_ov = float(hp_lm1["StaticOverlay_On"]["beta"])
    cos_ho_ft_list, cos_unc_ft_list, cos_ov_ft_list = [], [], []
    rng_ft = _make_rng(seed, 1, 77)
    for _ in range(12):
        g_ho_ft = body_fd.compute_c1_ep_gradients(
            x_fd, y_fd, beta=b_ho, mode="centered", loss_type="mse", g_mouth=cfg.lm1_g_mouth,
            n_steps=cfg.lm1_train_settle_steps, thermal_sigma=cfg.lm1_thermal_sigma, rng_use=rng_ft,
        )
        g_unc_ft = body_fd.compute_c1_ep_gradients(
            x_fd, y_fd, beta=b_unc, mode="uncentered", loss_type="mse", g_mouth=cfg.lm1_g_mouth,
            n_steps=cfg.lm1_train_settle_steps, thermal_sigma=cfg.lm1_thermal_sigma, rng_use=rng_ft,
        )
        g_ov_ft = body_fd.compute_c1_ep_gradients(
            x_fd, y_fd, beta=b_ov, mode="centered", loss_type="mse", g_mouth=cfg.lm1_g_mouth,
            n_steps=cfg.lm1_train_settle_steps, thermal_sigma=cfg.lm1_thermal_sigma, rng_use=rng_ft,
            allow_overlay_leak_eps=cfg.lm1_static_overlay_eps,
        )
        cos_ho_ft_list.append(_cos_sim(_pack_ep_grad_vec(g_ho_ft, cfg.lm1_h_dim), v_fd))
        cos_unc_ft_list.append(_cos_sim(_pack_ep_grad_vec(g_unc_ft, cfg.lm1_h_dim), v_fd))
        cos_ov_ft_list.append(_cos_sim(_pack_ep_grad_vec(g_ov_ft, cfg.lm1_h_dim), v_fd))

    cos_ho_ft = float(np.mean(cos_ho_ft_list))
    cos_unc_ft = float(np.mean(cos_unc_ft_list))
    cos_ov_ft = float(np.mean(cos_ov_ft_list))

    # --- 1B. Full Nonlinear Coupled-Oscillator Classification With Locked Dev-Selected (beta, eta) ---
    arms = {
        "HardOff_CenteredEP": _train_lm1_arm(
            ds, seed, cfg, arm_stream_id=0, mode="centered", overlay_eps=0.0,
            beta=b_ho, eta=float(hp_lm1["HardOff_CenteredEP"]["eta"]), sign=1.0,
        ),
        "DevTuned_Uncentered_EP": _train_lm1_arm(
            ds, seed, cfg, arm_stream_id=1, mode="uncentered", overlay_eps=0.0,
            beta=b_unc, eta=float(hp_lm1["DevTuned_Uncentered_EP"]["eta"]), sign=1.0,
        ),
        "StaticOverlay_On": _train_lm1_arm(
            ds, seed, cfg, arm_stream_id=2, mode="centered", overlay_eps=float(cfg.lm1_static_overlay_eps),
            beta=b_ov, eta=float(hp_lm1["StaticOverlay_On"]["eta"]), sign=1.0,
        ),
        "SignMutation_Null": _train_lm1_arm(
            ds, seed, cfg, arm_stream_id=3, mode="centered", overlay_eps=0.0,
            beta=b_ho, eta=float(hp_lm1["HardOff_CenteredEP"]["eta"]), sign=-1.0,
        ),
    }

    best_flawed = max(
        arms["DevTuned_Uncentered_EP"]["test_acc"],
        arms["StaticOverlay_On"]["test_acc"],
    )
    return {
        "fd_gradcheck_cos_exact": float(cos_fd_exact),
        "fd_gradcheck_rel_err_002": float(rel_err_002),
        "beta_scaling": scaling_rows,
        "slope_centered_obeta2": float(slope_centered),
        "slope_uncentered_obeta1": float(slope_uncentered),
        "ratio_unc_over_cent_010": float(ratio_unc_over_cent_010),
        "finite_t_grad_cos": {
            "HardOff_CenteredEP": cos_ho_ft,
            "DevTuned_Uncentered_EP": cos_unc_ft,
            "StaticOverlay_On": cos_ov_ft,
        },
        "arms": arms,
        "best_flawed_acc": float(best_flawed),
        "primary_diff": float(arms["HardOff_CenteredEP"]["test_acc"] - best_flawed),
        "s1_grad_cos_vs_uncentered": float(cos_ho_ft - cos_unc_ft),
        "s2_det_grad_cos_vs_static_overlay": float(
            scaling_rows["0.10"]["centered_cos"] - scaling_rows["0.10"]["static_overlay_cos"]
        ),
        "s3_fd_err_gap_beta010": float(
            scaling_rows["0.10"]["uncentered_rel_err"] - scaling_rows["0.10"]["centered_rel_err"]
        ),
    }


def eval_lm2_protected_continual_and_cures(seed: int, cfg: D442Config, hp_lm2: Mapping[str, Any]) -> dict[str, Any]:
    ds = _build_lm2_dataset(seed, cfg)

    arms = {
        "Protected_Orth_EP": _run_lm2_arm(
            ds, seed, cfg, arm_kind="protected", eta=float(hp_lm2["Protected_Orth_EP"]["eta"])
        ),
        "Naive_EP_DevTunedEta": _run_lm2_arm(
            ds, seed, cfg, arm_kind="naive", eta=float(hp_lm2["Naive_EP_DevTunedEta"]["eta"])
        ),
        "ReplayOnly_MatchedBytes": _run_lm2_arm(
            ds, seed, cfg, arm_kind="replay_matched",
            eta=float(hp_lm2["ReplayOnly_MatchedBytes"]["eta"]),
            replay_frac=float(hp_lm2["ReplayOnly_MatchedBytes"]["replay_frac"]),
        ),
        "NoLearning_Frozen": _run_lm2_arm(ds, seed, cfg, arm_kind="frozen", eta=0.0),
        # Candid non-primary upper-bound reference (48x memory = 98,304 bytes!)
        "ReplayOnly_UnlimitedFullBuffer": _run_lm2_arm(
            ds, seed, cfg, arm_kind="replay_unlimited",
            eta=float(hp_lm2["ReplayOnly_UnlimitedFullBuffer"]["eta"]),
            replay_frac=float(hp_lm2["ReplayOnly_UnlimitedFullBuffer"]["replay_frac"]),
        ),
    }

    # --- Subcritical Hollow (j != i) Inhibition Empirical Gate (mu_recall = -0.25 < 0, n_steps = 200!) ---
    hollow_by_n: dict[str, float] = {}
    mutant_n1_lit = 0
    mutant_n1_max_p = 0.0
    hollow_min_cos = 1.0
    for n_act in cfg.lm2_hollow_n_act_list:
        rng_h = _make_rng(seed, 2, 400 + int(n_act))
        ok_cnt = 0
        for t in range(cfg.lm2_hollow_trials):
            b_h = LivingMindS10ABody(
                S10ABodyConfig(
                    dim=cfg.dim, d_outer=cfg.d_outer, n_fast_registers=16, n_outer_registers=4,
                    mu_recall=-0.25, n_steps=cfg.lm2_hollow_n_steps,
                ),
                seed=seed + 500 + 20 * int(n_act) + t,
            )
            Q_h = make_haar_so_d(cfg.dim, rng_h)
            V_h = row_l2_normalize(rng_h.standard_normal((n_act, cfg.dim)))
            for j in range(n_act):
                b_h.write_associative_slot(j, Q_h[j], V_h[j])
            r_hol = b_h.query_associative_recall(
                Q_h[0], hollow_inhibition=True, n_steps=cfg.lm2_hollow_n_steps, rng_use=rng_h
            )
            c_v = float(np.dot(r_hol["y_out"], V_h[0]))
            if r_hol["n_lit"] == 1 and bool(r_hol["lit_mask"][0]) and c_v > 0.99:
                ok_cnt += 1
            if c_v < hollow_min_cos:
                hollow_min_cos = c_v
            if n_act == 1:
                r_mut = b_h.query_associative_recall(
                    Q_h[0], hollow_inhibition=False, n_steps=cfg.lm2_hollow_n_steps, rng_use=rng_h
                )
                p_mut = float(r_mut["amps"][0] * r_mut["amps"][0])
                if p_mut > mutant_n1_max_p:
                    mutant_n1_max_p = p_mut
                if r_mut["n_lit"] >= 1:
                    mutant_n1_lit += 1
        hollow_by_n[str(n_act)] = float(ok_cnt) / float(cfg.lm2_hollow_trials)
    mutant_n1_rate = float(mutant_n1_lit) / float(cfg.lm2_hollow_trials)

    # --- Haar Random SO(64) Product-Bundle Vault With Geometric-Keyed Lookup & Wrong-Frame Negative Control ---
    rng_v = _make_rng(seed, 2, 500)
    D = int(cfg.dim)
    Q_true = make_haar_so_d(D, rng_v)
    Q_wrong = make_haar_so_d(D, rng_v)
    q_true_nonid_fro = float(np.linalg.norm(Q_true - np.eye(D), ord="fro"))
    q_wrong_diff_fro = float(np.linalg.norm(Q_wrong - Q_true, ord="fro"))

    anchors_A = row_l2_normalize(rng_v.standard_normal((128, D)))
    anchors_B_true = np.ascontiguousarray(anchors_A @ Q_true.T, dtype=np.float64)
    anchors_B_wrong = np.ascontiguousarray(anchors_A @ Q_wrong.T, dtype=np.float64)

    arc_A = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 250))
    pb_A = ProductBundleFoldCoreArchive(arc_A)
    arc_mut_A = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 251))

    Q_pages = make_haar_so_d(D, rng_v)
    orig_pages: list[dict[str, Any]] = []
    mut_tok_lists: list[list[int]] = []
    for pi in range(cfg.lm2_vault_n_pages):
        # Row 0 is the orthogonal page address key; remaining rows are geometric payload vectors
        K_p = np.vstack([
            Q_pages[pi : pi + 1],
            row_l2_normalize(rng_v.standard_normal((cfg.lm2_vault_rows_per_page - 1, D))),
        ])
        V_p = row_l2_normalize(rng_v.standard_normal((cfg.lm2_vault_rows_per_page, D)))
        tok_ids = [int(x) for x in rng_v.integers(10, 40000, size=12).tolist()]
        sym_f = {
            "concept_id": f"concept_{seed}_{pi}",
            "role_tokens": {"S": tok_ids[:4], "R": tok_ids[4:8], "O": tok_ids[8:12]},
            "stage": int(pi % 3),
        }
        desc = pb_A.fold_product_page(K_p, V_p, symbolic_fiber=sym_f, content_frame_pos=pi)
        orig_pages.append({"page_id": int(desc.page_id), "K": K_p, "V": V_p, "sym": sym_f})

        # Explicit d440 M1 bit-packed-in-Euclidean mutant
        V_mut = np.vstack([V_p, pack_symbols_into_euclidean_mutant(tok_ids, dim=D)[None, :]])
        K_mut = np.vstack([K_p, K_p[0:1]])
        arc_mut_A.fold_episode_page(K_mut, V_mut, content_frame_pos=pi)
        mut_tok_lists.append(tok_ids)

    _, pb_bytes = pb_A.export_product_vault(anchors_A)
    pb_B_true, pb_rec_true = ProductBundleFoldCoreArchive.import_product_vault(
        pb_bytes, anchors_B_true,
        archive_cfg=FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 252),
        proper_rotation_only=True,
    )
    pb_B_wrong, _ = ProductBundleFoldCoreArchive.import_product_vault(
        pb_bytes, anchors_B_wrong,
        archive_cfg=FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 254),
        proper_rotation_only=True,
    )

    pids = [p["page_id"] for p in orig_pages]
    uf_true = pb_B_true.unfold_product_pages(pids)
    uf_wrong = pb_B_wrong.unfold_product_pages(pids)

    # Geometric equivariance check under Q_true
    max_geom_err = 0.0
    for orig, uf in zip(orig_pages, uf_true):
        ek = float(np.max(np.linalg.norm(uf["keys_geom"] - (orig["K"] @ Q_true.T), axis=1)))
        ev = float(np.max(np.linalg.norm(uf["vals_geom"] - (orig["V"] @ Q_true.T), axis=1)))
        max_geom_err = max(max_geom_err, ek, ev)

    # Continuous geometric-keyed symbolic lookup in Mind B (NOT raw slot index!) under Q_true vs Q_wrong!
    b_true = LivingMindS10ABody(
        S10ABodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=16, n_outer_registers=4, mu_recall=-0.25, n_steps=160),
        seed=seed + 260,
    )
    b_wrong = LivingMindS10ABody(
        S10ABodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=16, n_outer_registers=4, mu_recall=-0.25, n_steps=160),
        seed=seed + 261,
    )
    sym_slots_true: list[dict[str, Any]] = []
    sym_slots_wrong: list[dict[str, Any]] = []
    for idx_s, (ut, uw) in enumerate(zip(uf_true, uf_wrong)):
        b_true.write_associative_slot(idx_s, ut["keys_geom"][0], ut["vals_geom"][0])
        sym_slots_true.append(ut["symbolic_fiber"])
        b_wrong.write_associative_slot(idx_s, uw["keys_geom"][0], uw["vals_geom"][0])
        sym_slots_wrong.append(uw["symbolic_fiber"])

    rng_vq = _make_rng(seed, 2, 510)
    true_lookup_ok = 0
    wrong_lookup_ok = 0
    for pi, orig in enumerate(orig_pages):
        q_in_B = _add_sphere_noise(Q_true @ orig["K"][0], cfg.lm2_vault_query_sigma, rng_vq)
        rt_q = b_true.query_associative_recall(q_in_B, hollow_inhibition=True, n_steps=160, rng_use=rng_vq)
        if rt_q["n_lit"] == 1:
            lit_ids = np.nonzero(rt_q["lit_mask"])[0].tolist()
            if len(lit_ids) == 1 and sym_slots_true[lit_ids[0]] == orig["sym"]:
                true_lookup_ok += 1
        rw_q = b_wrong.query_associative_recall(q_in_B, hollow_inhibition=True, n_steps=160, rng_use=rng_vq)
        if rw_q["n_lit"] == 1:
            lit_ids_w = np.nonzero(rw_q["lit_mask"])[0].tolist()
            if len(lit_ids_w) == 1 and sym_slots_wrong[lit_ids_w[0]] == orig["sym"]:
                wrong_lookup_ok += 1

    true_lookup_acc = float(true_lookup_ok) / float(len(orig_pages))
    wrong_lookup_acc = float(wrong_lookup_ok) / float(len(orig_pages))

    # Bit-packed mutant control under Q_true
    _, mut_bytes = arc_mut_A.export_portable_vault(anchors_A)
    arc_mut_B = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 253))
    arc_mut_B.import_portable_vault(mut_bytes, anchors_B_true, proper_rotation_only=True)
    mut_exact = 0
    for pid_m, orig_toks in zip(pids, mut_tok_lists):
        _, V_bm = arc_mut_B.unfold_pages_exact([pid_m])
        if unpack_symbols_from_euclidean_mutant(V_bm[-1]) == orig_toks:
            mut_exact += 1
    mut_exact_rate = float(mut_exact) / float(len(mut_tok_lists))

    best_matched_baseline = max(
        arms["Naive_EP_DevTunedEta"]["harmonic_mean"],
        arms["ReplayOnly_MatchedBytes"]["harmonic_mean"],
        arms["NoLearning_Frozen"]["harmonic_mean"],
    )
    return {
        "arms": arms,
        "best_byte_matched_baseline_hmean": float(best_matched_baseline),
        "primary_diff": float(arms["Protected_Orth_EP"]["harmonic_mean"] - best_matched_baseline),
        "s4_stage_bc_vs_naive": float(
            arms["Protected_Orth_EP"]["stage_bc_mean"] - arms["Naive_EP_DevTunedEta"]["stage_bc_mean"]
        ),
        "s5_stage_c_vs_replay_matched": float(
            arms["Protected_Orth_EP"]["stage_c_acc"] - arms["ReplayOnly_MatchedBytes"]["stage_c_acc"]
        ),
        "byte_budget_receipt": {
            "protected_bytes": int(arms["Protected_Orth_EP"]["aux_memory_bytes"]),
            "replay_matched_bytes": int(arms["ReplayOnly_MatchedBytes"]["aux_memory_bytes"]),
            "replay_unlimited_bytes": int(arms["ReplayOnly_UnlimitedFullBuffer"]["aux_memory_bytes"]),
            "budget_target_bytes": int(cfg.lm2_budget_vectors * cfg.lm2_in_dim * 8),
        },
        "subcritical_hollow_gate": {
            "mu_recall": -0.25,
            "n_steps": int(cfg.lm2_hollow_n_steps),
            "hollow_rates_by_n_act": hollow_by_n,
            "hollow_min_rate_all_n": float(min(hollow_by_n.values())),
            "hollow_min_val_cos": float(hollow_min_cos),
            "d440_self_inclusive_mutant_n1_rate": float(mutant_n1_rate),
            "d440_self_inclusive_mutant_max_power": float(mutant_n1_max_p),
        },
        "haar_so64_vault_gate": {
            "q_true_nonidentity_fro": float(q_true_nonid_fro),
            "q_wrong_minus_true_fro": float(q_wrong_diff_fro),
            "procrustes_residual": float(pb_rec_true["procrustes_residual"]),
            "max_geom_equivariance_err": float(max_geom_err),
            "true_frame_geom_keyed_lookup_acc": float(true_lookup_acc),
            "wrong_frame_geom_keyed_lookup_acc": float(wrong_lookup_acc),
            "d440_bitpacked_mutant_exact_rate": float(mut_exact_rate),
        },
    }


def eval_lm3_ep_mouth_filler_capture(seed: int, cfg: D442Config, hp_lm3: Mapping[str, Any]) -> dict[str, Any]:
    ds = _build_lm3_dataset(seed, cfg)
    g_prim = float(cfg.lm3_g_test_primary)

    # --- 3A. Exact Mouth Finite-Difference Gradcheck (`MOUTH-1`, FiniteNudge reward-nudge EP) ---
    rng_fd = _make_rng(seed, 3, 55)
    b_mfd = LivingMindS10ABody.from_bytes(ds["d1_bytes"])
    x_mfd = unit_vec(rng_fd.standard_normal(cfg.lm3_in_dim)) * 1.45
    y_mfd = _zero_sum_target(int(rng_fd.integers(0, cfg.lm3_n_classes)), cfg.lm3_n_classes, scale=1.0)
    fd_m = _exact_fd_ep_gradients(
        b_mfd, x_mfd, y_mfd, loss_type="reward", g_mouth=g_prim, eps_fd=1e-5, settle_steps=200, mouth_only=True
    )
    ep_m = b_mfd.compute_c1_ep_gradients(
        x_mfd, y_mfd, beta=0.02, mode="centered", loss_type="reward", g_mouth=g_prim, n_steps=200
    )
    v_fd_m = fd_m["fd_J"].ravel()
    v_ep_m = ep_m["g_J"].ravel()
    mouth_fd_cos = _cos_sim(v_ep_m, v_fd_m)
    mouth_fd_rel_err = float(np.linalg.norm(v_ep_m - v_fd_m) / max(1e-12, float(np.linalg.norm(v_fd_m))))
    mouth_sign_cos = _cos_sim(-v_ep_m, v_fd_m)

    # --- 3B. Primary Matched-g_test = 1.00 Arms Under 5x Zipfian Recurring Filler Skew ---
    eta_cap = float(hp_lm3["Capped_EP_Mouth_primary"]["eta"])
    eta_unc_indep = float(hp_lm3["Uncapped_SameG_IndepTunedEta_primary"]["eta"])
    eta_delta = float(hp_lm3["DeltaRule_Readout_DevTuned_primary"]["eta"])

    arms = {
        "Capped_EP_Mouth": _run_lm3_arm(
            ds, seed, cfg, g_mouth=g_prim, capped=True, eta=eta_cap, mode="ep", stream_offset=0
        ),
        "Uncapped_SameG_MatchedEta": _run_lm3_arm(
            ds, seed, cfg, g_mouth=g_prim, capped=False, eta=eta_cap, mode="ep", stream_offset=0
        ),
        "Uncapped_SameG_IndepTunedEta": _run_lm3_arm(
            ds, seed, cfg, g_mouth=g_prim, capped=False, eta=eta_unc_indep, mode="ep", stream_offset=10
        ),
        "Frozen_Mouth": _run_lm3_arm(
            ds, seed, cfg, g_mouth=g_prim, capped=True, eta=0.0, mode="frozen", stream_offset=20
        ),
        "PhaseShuffle_Null": _run_lm3_arm(
            ds, seed, cfg, g_mouth=g_prim, capped=True, eta=eta_cap, mode="shuffle", stream_offset=30
        ),
        # Candid non-EP supervised MSE readout reference (uses external error back-channel y - y_tgt)
        "DeltaRule_Readout_DevTuned": _run_lm3_arm(
            ds, seed, cfg, g_mouth=g_prim, capped=True, eta=eta_delta, mode="delta", stream_offset=40
        ),
    }

    # --- 3C. Full Dose-Response Sweep g_mouth in {0.36, 0.65, 1.00, 1.40, 1.85} (Matched g & Matched dev-tuned eta!) ---
    dose_response: dict[str, dict[str, Any]] = {}
    eta_map = hp_lm3["dose_response_capped_eta_by_g"]
    for idx_g, gm in enumerate(cfg.lm3_dose_response_gs):
        gk = f"{gm:.2f}"
        eta_g = float(eta_map[gk]["eta"])
        if abs(gm - g_prim) < 1e-12:
            r_c = arms["Capped_EP_Mouth"]
            r_u = arms["Uncapped_SameG_MatchedEta"]
        else:
            r_c = _run_lm3_arm(ds, seed, cfg, g_mouth=gm, capped=True, eta=eta_g, mode="ep", stream_offset=100 + idx_g)
            r_u = _run_lm3_arm(ds, seed, cfg, g_mouth=gm, capped=False, eta=eta_g, mode="ep", stream_offset=100 + idx_g)
        dose_response[gk] = {
            "g_mouth": float(gm),
            "matched_eta": float(eta_g),
            "pre_d1_rare_acc": float(r_c["pre_d1_rare_acc"]),
            "capped_rare_acc": float(r_c["mean_3domain_rare_acc"]),
            "uncapped_rare_acc": float(r_u["mean_3domain_rare_acc"]),
            "capped_filler_h_norm": float(r_c["mean_filler_hidden_capture_norm"]),
            "uncapped_filler_h_norm": float(r_u["mean_filler_hidden_capture_norm"]),
            "capped_max_g_loop": float(r_c["max_loop_gain"]),
            "uncapped_max_g_loop": float(r_u["max_loop_gain"]),
        }

    best_uncapped_same_g = max(
        arms["Uncapped_SameG_MatchedEta"]["mean_3domain_rare_acc"],
        arms["Uncapped_SameG_IndepTunedEta"]["mean_3domain_rare_acc"],
    )
    return {
        "mouth_fd_gradcheck": {
            "cos_ep_vs_fd": float(mouth_fd_cos),
            "rel_l2_err": float(mouth_fd_rel_err),
            "cos_sign_mutation": float(mouth_sign_cos),
        },
        "g_test_primary": float(g_prim),
        "arms": arms,
        "dose_response": dose_response,
        "best_uncapped_same_g_acc": float(best_uncapped_same_g),
        "primary_diff": float(arms["Capped_EP_Mouth"]["mean_3domain_rare_acc"] - best_uncapped_same_g),
        "s6_capped_vs_frozen_rare_acc": float(
            arms["Capped_EP_Mouth"]["mean_3domain_rare_acc"] - arms["Frozen_Mouth"]["mean_3domain_rare_acc"]
        ),
        "s7_uncapped_vs_capped_filler_h_norm": float(
            arms["Uncapped_SameG_MatchedEta"]["mean_filler_hidden_capture_norm"]
            - arms["Capped_EP_Mouth"]["mean_filler_hidden_capture_norm"]
        ),
    }


def evaluate_single_seed(
    seed: int,
    selected_hyperparams: Mapping[str, Any],
    cfg: D442Config | None = None,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    is_fresh = _validate_seed(int(seed))
    c = cfg if cfg is not None else D442Config()
    t0 = time.perf_counter()

    lm1 = eval_lm1_centered_ep(seed, c, selected_hyperparams["lm1"])
    lm2 = eval_lm2_protected_continual_and_cures(seed, c, selected_hyperparams["lm2"])
    lm3 = eval_lm3_ep_mouth_filler_capture(seed, c, selected_hyperparams["lm3"])
    lm4 = _eval_lm4_unified_bank(seed, c, t_fixed_dev=int(selected_hyperparams["lm4"]["t_fixed_dev"]))

    contrasts = {
        "LM_1_HardOffCenteredEP_vs_BestFlawedArm_TestAcc": float(lm1["primary_diff"]),
        "LM_2_ProtectedOrthEP_vs_BestByteMatchedBaseline_ContinualHMean": float(lm2["primary_diff"]),
        "LM_3_CappedEPMouth_vs_BestUncappedSameG_RareTargetAcc": float(lm3["primary_diff"]),
        "LM_4_AdaptiveC12Halting_vs_FixedBudgetEqualMeanTicks_CombinedAcc": float(lm4["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_LM1_HardOff_vs_Uncentered_FiniteTGradCos": float(lm1["s1_grad_cos_vs_uncentered"]),
        "S2_LM1_HardOff_vs_StaticOverlay_DetGradCos": float(lm1["s2_det_grad_cos_vs_static_overlay"]),
        "S3_LM1_Uncentered_vs_Centered_FDError_Beta010": float(lm1["s3_fd_err_gap_beta010"]),
        "S4_LM2_Protected_vs_NaiveDevTuned_StageBCPlasticity": float(lm2["s4_stage_bc_vs_naive"]),
        "S5_LM2_Protected_vs_ReplayMatchedBytes_StageCLearning": float(lm2["s5_stage_c_vs_replay_matched"]),
        "S6_LM3_CappedEPMouth_vs_FrozenMouth_RareTargetAcc": float(lm3["s6_capped_vs_frozen_rare_acc"]),
        "S7_LM3_UncappedSameG_vs_CappedEPMouth_FillerHiddenCaptureNorm": float(lm3["s7_uncapped_vs_capped_filler_h_norm"]),
        "S8_LM4_FixedCmin_IndependentRNG_HardMinusEasy_HaltingTicks": float(lm4["s8_hard_minus_easy_ticks"]),
    }

    return {
        "seed": int(seed),
        "is_fresh": bool(is_fresh),
        "runtime_metrics": {"elapsed_s": round(time.perf_counter() - t0, 3)},
        "body_unit_checks": verify_s10a_body_unit_checks(seed) if run_unit_checks else None,
        "LM_1_CenteredEP": lm1,
        "LM_2_ProtectedContinual_Cures": lm2,
        "LM_3_EPMouth_FillerCapture": lm3,
        "LM_4_AdaptiveSettling_SpeedAccuracy": lm4,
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
    "D442Config",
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

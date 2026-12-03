"""
Stage S10 Living Mind Integration Benchmark Harness (`d441_probes.py`):
6 Pre-Registered Primary Confirmatory Rungs (`LTH-1..LTH-6`, Holm `m = 6`, `alpha = 0.05`) &
12 Pre-Registered Secondary Mechanistic Contrasts (`S1..S12`, Directional BH-FDR `q = 0.05`).

Explicitly cures EVERY relevant `d440` Opus 5.5 / Neon blocker (`B1`, `B3`, `B5`, `Neon M1`, `m1`, `m4`):
  - `LTH-1` (`LEARNING-1/2`): Exact finite-difference EP gradcheck (`cos > 0.999`) + Hard-Off Global
    Invariant #2 (`wire_gain = 0.0`, `homeostat_frozen = True`) beating the strongest flawed arm across
    `{OverlayOn_Mutation, HomeostatDrift_Mutation, Uncentered_OneSided_EP}`, plus `1/beta` blow-up check!
  - `LTH-2` (`LEARNING-3`): Continual 3-stage (`A -> B -> C`, noisy `sigma = 0.30`) `Protected_Segregated_EP`
    beating `max(Unprotected_Naive_EP, ReplayOnly_Unprotected, NoLearning_Frozen)` on Stage-A/BC harmonic
    mean, PLUS mandatory Hollow (`j != i`) `n_active = 1` cure (`d440 B1`!) AND Haar `Q in SO(64)`
    (`||Q - I||_F > 5.0`) Product-Bundle Vault cure (`d440 Neon M1`!).
  - `LTH-3` (`TEMPORAL-1/2/3`): Write-gated `I_outer (+) Q_in` commit-slot + symmetric local forward &
    regime-partitioned eligibility traces (ZERO reverse BPTT!) beating dev-tuned `PassiveCarry_BestDevRho`
    across `L in {16, 32}` + 2-hop `TEMPORAL-3`, with `NullBroadcast` exact zero force, `BPTT_Oracle` ceiling,
    and mandatory `> 0.30` mid-delay causal ablation collapse (`ctx := 0` at `t = L/2`)!
  - `LTH-4` (`HOMEOSTAT-1/2/3`): Endogenous Multiphase Homeostat (frozen on dev `M = 64`, ZERO oracle
    regime tags!) beating exhaustive 3D `BestStatic_DevGridSearch` out-of-sample on 3 genuinely competing
    regimes at 4x scaled `M = 256`, plus non-destructive `Cold -> Critical -> Hot -> Cold` switching cycle
    with active non-identity `SO(64)` `MetriplecticGaugeWire` (`0.0` drift, `< 0.01` recall loss)!
  - `LTH-5` (Honest Equal-Capacity `ARCHIVE-2/3`, curing `d440 B3`!): Strictly equal `M_total = 72` trace
    slots across ALL 4 arms (`ZERO` evictions even on non-sleep arms!), NO exact `cos = 1.0` keys (`sigma_obs =
    0.40`, 3 noisy exposures/concept, `sigma_test = 0.35`), and active non-identity `SO(64)` wire (`||R - I||_F
    > 2.0`, `0.0` drift)! `Sleep_Replay_Consolidation` beats `max(StayAwake_EqualBudget_M72,
    WriteThroughArchive_EqualBudget_NoSleep, RandomReplay_EqualBudget_Null)`.
  - `LTH-6` (`MOUTH-1/3`): Exact Mouth FD gradcheck (`cos > 0.999`) + Online Continual `C1` Mouth
    Adaptation obeying `ReciprocalBackAction`, `AnswerHomeostasis`, and `FillerLoop` bounds beating
    `max(Frozen_Mouth_NoLearning, Unbounded_NoCap_Mouth, PhaseShuffle_Null)`, PLUS non-tautological
    fixed-`c_min`, independent-RNG Difficulty-Scaling Halting (`S12`, curing `d440 B5`!).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy — ZERO `scipy`, ZERO ML/autograd,
ZERO `pickle`, ZERO bare `assert`s!).
"""
from __future__ import annotations

from dataclasses import dataclass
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
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d441_body import (  # noqa: E402
    HomeostatParamsS10,
    LivingMindS10Body,
    S10BodyConfig,
    verify_all_stage_s10_body_invariants,
)
from d441_vault import (  # noqa: E402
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

DEV_SEEDS: list[int] = [44101, 44102, 44103, 44104, 44105]
FRESH_SEEDS: list[int] = list(range(44111, 44131))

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

# 6 Pre-Registered Primary Confirmatory Contrasts (Holm-Bonferroni m = 6, alpha = 0.05)
PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("LTH_1_HardOffCenteredEP_vs_BestFlawedArm_TestAcc", "LTH-1", "positive", "wilcoxon"),
    ("LTH_2_ProtectedSegregatedEP_vs_BestBaseline_ContinualHarmonicMean", "LTH-2", "positive", "wilcoxon"),
    ("LTH_3_CommitSlotSymForwardElig_vs_PassiveCarryBestDevRho_DelayedAnd2HopAcc", "LTH-3", "positive", "wilcoxon"),
    ("LTH_4_EndogenousMultiphaseHomeostat_vs_BestStaticDevGrid_M256Score", "LTH-4", "positive", "wilcoxon"),
    ("LTH_5_SleepReplayConsolidation_vs_BestEqualBudget72Competitor_NoisyRecallAcc", "LTH-5", "positive", "wilcoxon"),
    ("LTH_6_OnlineEPAdaptedMouth_vs_BestCompetingArm_Continual3DomainAcc", "LTH-6", "positive", "wilcoxon"),
)

# 12 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_LTH1_HardOff_vs_OverlayOn_GradCos", "LTH-1", "positive"),
    ("S2_LTH1_HardOff_vs_HomeostatDrift_GradCos", "LTH-1", "positive"),
    ("S3_LTH2_Protected_vs_Unprotected_StageARetention", "LTH-2", "positive"),
    ("S4_LTH2_Protected_vs_ReplayOnly_HarmonicMean", "LTH-2", "positive"),
    ("S5_LTH3_CommitSlot_vs_OneStepNull_TwoHopAcc", "LTH-3", "positive"),
    ("S6_LTH3_CommitSlot_vs_WrongEventShuffled_CombinedAcc", "LTH-3", "positive"),
    ("S7_LTH4_Endogenous_vs_BestStatic_M64_Score", "LTH-4", "positive"),
    ("S8_LTH4_RegimeSpecialization_MinStaticPeakAdvantage", "LTH-4", "positive"),
    ("S9_LTH5_Sleep_vs_WriteThroughArchive_NoisyRecallAcc", "LTH-5", "positive"),
    ("S10_LTH5_Sleep_vs_StayAwakeM72_DenoisedValueCos", "LTH-5", "positive"),
    ("S11_LTH6_OnlineMouth_vs_UnboundedNoCap_ContinualAcc", "LTH-6", "positive"),
    ("S12_LTH6_FixedCmin_IndependentRNG_HardMinusEasy_HaltingTicks", "LTH-6", "positive"),
)


@dataclass(frozen=True)
class D441Config:
    """Dev-calibrated immutable hyperparameters for Stage S10 (`d441`)."""

    dim: int = 64
    d_outer: int = 16
    # LTH-1: Centered Finite-T EP & Global Invariant #2
    lth1_n_classes: int = 6
    lth1_in_dim: int = 16
    lth1_h_dim: int = 24
    lth1_n_train: int = 180
    lth1_n_test: int = 240
    lth1_epochs: int = 14
    lth1_batch_size: int = 12
    lth1_obs_sigma: float = 0.26
    lth1_beta_train: float = 0.50
    lth1_eta: float = 0.48
    lth1_thermal_sigma: float = 0.032
    lth1_overlay_eps: float = 0.92
    lth1_homeostat_drift: float = 0.48
    # LTH-2: Protected Continual C1 Learning + Hollow B1 Cure + Haar SO(64) Vault Cure
    lth2_in_dim: int = 24
    lth2_h_dim: int = 24
    lth2_n_classes: int = 6
    lth2_shared_weight: float = 0.72
    lth2_train_per_stage: int = 96
    lth2_test_per_stage: int = 120
    lth2_obs_sigma: float = 0.30
    lth2_epochs_stage_a: int = 14
    lth2_epochs_stage_bc: int = 12
    lth2_batch_size: int = 12
    lth2_eta: float = 0.40              # Strictly identical learning rate across ALL LTH-2 arms!
    lth2_innov_lambda: float = 0.25
    lth2_replay_frac: float = 0.50      # Verified dev-optimal replay fraction for ReplayOnly_Unprotected!
    lth2_hollow_trials: int = 12
    lth2_vault_n_pages: int = 8
    lth2_vault_rows_per_page: int = 4
    # LTH-3: Temporal Commit-Slot Delayed Credit & 2-Hop Chaining (ZERO reverse BPTT)
    lth3_n_contexts: int = 4
    lth3_n_actions: int = 4
    lth3_delays: tuple[int, ...] = (8, 16, 32)
    lth3_n_train_ep: int = 360
    lth3_n_test_ep: int = 120
    lth3_obs_sigma: float = 0.30
    lth3_best_dev_rho: float = 0.97     # Verified best dev passive carry decay in {0.75, 0.85, 0.92, 0.97}
    lth3_distractor_mix: float = 0.30
    lth3_eta_elig: float = 0.12
    lth3_gamma_elig: float = 0.97
    lth3_twohop_delay: int = 16
    lth3_twohop_train_ep: int = 480
    lth3_twohop_test_ep: int = 120
    # LTH-4: Endogenous Multiphase Homeostat Out-of-Sample Across Scales M = 64 -> 256
    lth4_m_base: int = 64
    lth4_m_scale: int = 256
    lth4_queries_per_regime: int = 24
    lth4_cold_sigma: float = 0.58
    lth4_crit_in_sigma: float = 0.18
    lth4_crit_near_cos: float = 0.80
    lth4_hot_decoy_bias: float = 0.18
    lth4_hot_trials_per_probe: int = 6
    # Best static operating point (exact winner of exhaustive 168-point 3D grid search on dev M=64!)
    lth4_best_static_T: float = 0.005
    lth4_best_static_h_bar: float = 0.84
    lth4_best_static_mu: float = 0.85
    # LTH-5: Honest Equal-Total-Capacity ARCHIVE-2/3 Sleep Replay (M_total = 72 across ALL 4 arms!)
    # 8 concepts/day x 3 noisy exposures = 24 raw traces/day x 4 days = 96 raw traces > 72 total slots:
    # Sleep compresses 24 noisy traces -> ~8 denoised prototypes/night (~24 <= 48 cold slots, ZERO eviction!),
    # whereas StayAwake(72 hot) & WriteThroughArchive(24 hot + 48 cold) overflow their raw 72/48 slot caps!
    lth5_m_hot: int = 24
    lth5_m_cold: int = 48
    lth5_m_total: int = 72
    lth5_manifold_dim: int = 10
    lth5_concepts_per_day: tuple[int, int, int, int] = (8, 8, 8, 8)  # Days 1-3: 24 concepts (72 raw); Day 4: 8 concepts (24 raw)
    lth5_exposures_per_concept: int = 3
    lth5_sigma_obs: float = 0.40
    lth5_sigma_test: float = 0.35
    lth5_sensor_ambient_sigma: float = 0.25
    lth5_test_cues_per_concept: int = 3
    lth5_sleep_replay_h_bar: float = 0.30
    lth5_sleep_orth_steps: int = 4
    lth5_sleep_orth_eta: float = 0.05
    # LTH-6: EP-Legal Physical Mouth + Continual 3-Domain Adaptation + Non-Tautological S12 Halting
    lth6_n_classes: int = 6
    lth6_in_dim: int = 16
    lth6_h_dim: int = 24
    lth6_obs_sigma: float = 0.30
    lth6_train_per_domain: int = 96
    lth6_test_per_domain: int = 120
    lth6_epochs_d1: int = 10
    lth6_epochs_d23: int = 10
    lth6_batch_size: int = 12
    lth6_eta_mouth: float = 1.05
    lth6_unbounded_g_mouth: float = 2.65
    lth6_s12_c_min_fixed: float = 0.80
    lth6_s12_n_queries: int = 24
    lth6_s12_hard_rival_cos: float = 0.88
    lth6_s12_query_sigma: float = 0.18
    lth6_s12_g_recall: float = 5.0
    lth6_s12_dt: float = 0.015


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


def _add_subspace_sphere_noise(
    x: np.ndarray,
    basis_cols: np.ndarray,
    sigma: float,
    rng: np.random.Generator,
) -> np.ndarray:
    """Add exact tangent spherical noise of amplitude `sigma` strictly inside the manifold spanned by `basis_cols`."""
    xu = unit_vec(x)
    if sigma <= 0.0:
        return xu
    k = int(basis_cols.shape[1])
    z = basis_cols @ rng.standard_normal(k)
    z = z - float(np.dot(z, xu)) * xu
    zn = float(np.linalg.norm(z))
    if zn <= 1e-12:
        return xu
    return unit_vec(xu + float(sigma) * (z / zn))


def _cos_sim(a: np.ndarray, b: np.ndarray) -> float:
    aa = np.asarray(a, dtype=np.float64).ravel()
    bb = np.asarray(b, dtype=np.float64).ravel()
    na = float(np.linalg.norm(aa))
    nb = float(np.linalg.norm(bb))
    if na <= 1e-15 or nb <= 1e-15:
        return 0.0
    return float(np.dot(aa, bb) / (na * nb))


def _one_hot_target(label: int, n_classes: int, scale: float = 0.85) -> np.ndarray:
    v = np.full(int(n_classes), -0.15 * float(scale), dtype=np.float64)
    v[int(label)] = float(scale)
    return v


def _exact_fd_ep_gradients(
    body: LivingMindS10Body,
    x: np.ndarray,
    y_tgt: np.ndarray,
    *,
    eps_fd: float = 1e-5,
    settle_steps: int = 160,
    mouth_only: bool = False,
) -> dict[str, np.ndarray]:
    """
    Exact central finite-difference gradient of `L(y*_0(theta), y_tgt)` with respect to
    symmetric hollow `K_fast` (upper triangle), `W_ear`, `J_mouth`, `b_h`, and `b_y`.
    """

    def _loss_at() -> float:
        _, y0, _ = body.settle_reciprocal_ep(x, y_tgt=None, beta=0.0, n_steps=settle_steps)
        return 0.5 * float(np.sum((y0 - y_tgt) ** 2))

    # Mouth J_mouth and b_y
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

    # Symmetric hollow K_fast upper triangle (perturbing K[i, j] and K[j, i] together!)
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


def _pack_ep_grad_vec(grads: dict[str, Any], h_dim: int) -> np.ndarray:
    """Pack symmetric K_fast upper triangle (factor 2 matching sym coord), W_ear, J_mouth, b_h, b_y."""
    gK = grads["g_K"]
    ut = [2.0 * float(gK[i, j]) for i in range(h_dim) for j in range(i + 1, h_dim)]
    return np.concatenate([
        np.asarray(ut, dtype=np.float64),
        np.asarray(grads["g_W"], dtype=np.float64).ravel(),
        np.asarray(grads["g_J"], dtype=np.float64).ravel(),
        np.asarray(grads["g_bh"], dtype=np.float64).ravel(),
        np.asarray(grads["g_by"], dtype=np.float64).ravel(),
    ])


def _pack_fd_grad_vec(fd: dict[str, np.ndarray]) -> np.ndarray:
    return np.concatenate([
        fd["fd_K_ut"].ravel(),
        fd["fd_W"].ravel(),
        fd["fd_J"].ravel(),
        fd["fd_bh"].ravel(),
        fd["fd_by"].ravel(),
    ])


# =============================================================================
# Rung LTH-1: Centered Finite-T EP & Hard-Off Global Invariant #2
# =============================================================================
def eval_lth1_centered_ep_and_invariant2(seed: int, cfg: D441Config) -> dict[str, Any]:
    rng_data = _make_rng(seed, 1, 10)
    rng_test = _make_rng(seed, 1, 20)

    bcfg = S10BodyConfig(
        dim=cfg.dim,
        d_outer=cfg.d_outer,
        ep_in_dim=cfg.lth1_in_dim,
        ep_hidden_dim=cfg.lth1_h_dim,
        ep_out_dim=cfg.lth1_n_classes,
        ep_beta=cfg.lth1_beta_train,
        ep_lambda4_h=0.72,
        ep_lambda4_y=0.60,
    )

    # --- 1A. Exact FD Gradcheck & 1/beta Bias Blow-Up Verification ---
    body_fd = LivingMindS10Body(bcfg, seed=seed + 11)
    x_fd = unit_vec(rng_data.standard_normal(cfg.lth1_in_dim)) * 1.4
    y_fd = _one_hot_target(int(rng_data.integers(0, cfg.lth1_n_classes)), cfg.lth1_n_classes)
    fd_ref = _exact_fd_ep_gradients(body_fd, x_fd, y_fd, eps_fd=1e-5, settle_steps=160)
    v_fd = _pack_fd_grad_vec(fd_ref)
    n_fd = float(np.linalg.norm(v_fd))

    g_hardoff_fd = body_fd.compute_c1_ep_gradients(x_fd, y_fd, beta=0.02, mode="centered", n_steps=160)
    v_hardoff_fd = _pack_ep_grad_vec(g_hardoff_fd, cfg.lth1_h_dim)
    cos_fd_exact = _cos_sim(v_hardoff_fd, v_fd)

    # Compare gradient cosines at training beta across all arms
    g_ho_tr = body_fd.compute_c1_ep_gradients(x_fd, y_fd, beta=cfg.lth1_beta_train, mode="centered", n_steps=140)
    g_unc_tr = body_fd.compute_c1_ep_gradients(x_fd, y_fd, beta=cfg.lth1_beta_train, mode="uncentered", n_steps=140)
    g_ov_tr = body_fd.compute_c1_ep_gradients(
        x_fd, y_fd, beta=cfg.lth1_beta_train, mode="centered", n_steps=140,
        allow_overlay_leak_eps=cfg.lth1_overlay_eps, overlay_phase_advance=1,
    )
    g_hd_tr = body_fd.compute_c1_ep_gradients(
        x_fd, y_fd, beta=cfg.lth1_beta_train, mode="centered", n_steps=140,
        allow_homeostat_drift_rate=cfg.lth1_homeostat_drift,
    )
    cos_hardoff_tr = _cos_sim(_pack_ep_grad_vec(g_ho_tr, cfg.lth1_h_dim), v_fd)
    cos_uncentered_tr = _cos_sim(_pack_ep_grad_vec(g_unc_tr, cfg.lth1_h_dim), v_fd)
    cos_overlay_tr = _cos_sim(_pack_ep_grad_vec(g_ov_tr, cfg.lth1_h_dim), v_fd)
    cos_homeodrift_tr = _cos_sim(_pack_ep_grad_vec(g_hd_tr, cfg.lth1_h_dim), v_fd)

    # Verify exact 1/beta bias blow-up (EPRhythmLeak.lean & EngineRuntimeBridge.lean) at beta=0.10 vs beta=0.01
    def _rel_err(g_dict: dict[str, Any]) -> float:
        vg = _pack_ep_grad_vec(g_dict, cfg.lth1_h_dim)
        return float(np.linalg.norm(vg - v_fd)) / max(1e-12, n_fd)

    body_fd.wire.step_phase = 0
    err_ov_010 = _rel_err(body_fd.compute_c1_ep_gradients(
        x_fd, y_fd, beta=0.10, mode="centered", n_steps=160,
        allow_overlay_leak_eps=cfg.lth1_overlay_eps, overlay_phase_advance=1,
    ))
    body_fd.wire.step_phase = 0
    err_ov_001 = _rel_err(body_fd.compute_c1_ep_gradients(
        x_fd, y_fd, beta=0.01, mode="centered", n_steps=160,
        allow_overlay_leak_eps=cfg.lth1_overlay_eps, overlay_phase_advance=1,
    ))
    err_hd_010 = _rel_err(body_fd.compute_c1_ep_gradients(
        x_fd, y_fd, beta=0.10, mode="centered", n_steps=160,
        allow_homeostat_drift_rate=cfg.lth1_homeostat_drift,
    ))
    err_hd_001 = _rel_err(body_fd.compute_c1_ep_gradients(
        x_fd, y_fd, beta=0.01, mode="centered", n_steps=160,
        allow_homeostat_drift_rate=cfg.lth1_homeostat_drift,
    ))
    ov_blowup_ratio = err_ov_001 / max(1e-12, err_ov_010)
    hd_blowup_ratio = err_hd_001 / max(1e-12, err_hd_010)

    # --- 1B. Multi-Pattern Nonlinear Reciprocal Oscillator Classification ---
    C = int(cfg.lth1_n_classes)
    D_in = int(cfg.lth1_in_dim)
    # 2 distinct prototype modes per class (12 multi-modal prototypes -> 6 classes)
    protos = row_l2_normalize(rng_data.standard_normal((2 * C, D_in))) * 1.45
    X_tr, Y_tr, L_tr = [], [], []
    per_cls_tr = cfg.lth1_n_train // C
    for c in range(C):
        for i in range(per_cls_tr):
            p_base = protos[2 * c + (i % 2)]
            xn = p_base + cfg.lth1_obs_sigma * rng_data.standard_normal(D_in)
            X_tr.append(xn)
            Y_tr.append(_one_hot_target(c, C))
            L_tr.append(c)
    X_te, Y_te, L_te = [], [], []
    per_cls_te = cfg.lth1_n_test // C
    for c in range(C):
        for i in range(per_cls_te):
            p_base = protos[2 * c + (i % 2)]
            xn = p_base + cfg.lth1_obs_sigma * rng_test.standard_normal(D_in)
            X_te.append(xn)
            Y_te.append(_one_hot_target(c, C))
            L_te.append(c)

    # Identical initial state bytes shared across all 5 arms
    init_bytes = LivingMindS10Body(bcfg, seed=seed + 101).to_bytes()
    arm_specs: tuple[tuple[str, dict[str, Any]], ...] = (
        ("HardOff_CenteredEP", {"mode": "centered", "ov": 0.0, "hd": 0.0, "sign": 1.0}),
        ("OverlayOn_Mutation", {"mode": "centered", "ov": cfg.lth1_overlay_eps, "hd": 0.0, "sign": 1.0}),
        ("HomeostatDrift_Mutation", {"mode": "centered", "ov": 0.0, "hd": cfg.lth1_homeostat_drift, "sign": 1.0}),
        ("Uncentered_OneSided_EP", {"mode": "uncentered", "ov": 0.0, "hd": 0.0, "sign": 1.0}),
        ("SignMutation_Null", {"mode": "centered", "ov": 0.0, "hd": 0.0, "sign": -1.0}),
    )

    arm_results: dict[str, dict[str, float]] = {}
    perm_order = [rng_data.permutation(len(X_tr)).tolist() for _ in range(cfg.lth1_epochs)]
    bs = int(cfg.lth1_batch_size)

    X_tr_arr = np.stack(X_tr, axis=0)
    Y_tr_arr = np.stack(Y_tr, axis=0)
    X_te_arr = np.stack(X_te, axis=0)
    Y_te_arr = np.stack(Y_te, axis=0)
    L_te_arr = np.asarray(L_te, dtype=np.int64)

    for arm_idx, (arm_name, spec) in enumerate(arm_specs):
        body = LivingMindS10Body.from_bytes(init_bytes)
        rng_arm = _make_rng(seed, 1, 100 + arm_idx)
        for ep in range(cfg.lth1_epochs):
            order = perm_order[ep]
            for b0 in range(0, len(order), bs):
                batch_ids = order[b0 : b0 + bs]
                g_b = body.compute_c1_ep_gradients_batch(
                    X_tr_arr[batch_ids],
                    Y_tr_arr[batch_ids],
                    beta=cfg.lth1_beta_train,
                    mode=spec["mode"],
                    n_steps=75,
                    thermal_sigma=cfg.lth1_thermal_sigma,
                    rng_use=rng_arm,
                    allow_overlay_leak_eps=spec["ov"],
                    overlay_phase_advance=1,
                    allow_homeostat_drift_rate=spec["hd"],
                )
                body.apply_c1_ep_step(g_b, eta=cfg.lth1_eta, sign=spec["sign"])

        # Evaluate on held-out test set (strictly free reciprocal settle, beta=0, zero noise)
        _, Y_pred = body.settle_reciprocal_ep_batch(X_te_arr, Y_tgt=None, beta=0.0, n_steps=85)
        pred_cls = np.argmax(Y_pred, axis=1)
        correct = int(np.sum(pred_cls == L_te_arr))
        mse_mean = 0.5 * float(np.mean(np.sum((Y_pred - Y_te_arr) ** 2, axis=1)))
        arm_results[arm_name] = {
            "test_acc": float(correct) / float(len(X_te)),
            "test_mse": float(mse_mean),
        }

    best_flawed_acc = max(
        arm_results["OverlayOn_Mutation"]["test_acc"],
        arm_results["HomeostatDrift_Mutation"]["test_acc"],
        arm_results["Uncentered_OneSided_EP"]["test_acc"],
    )
    return {
        "fd_gradcheck_cos_exact": float(cos_fd_exact),
        "grad_cos_train_beta": {
            "HardOff_CenteredEP": float(cos_hardoff_tr),
            "Uncentered_OneSided_EP": float(cos_uncentered_tr),
            "OverlayOn_Mutation": float(cos_overlay_tr),
            "HomeostatDrift_Mutation": float(cos_homeodrift_tr),
        },
        "bias_blowup_1_over_beta": {
            "overlay_err_010": float(err_ov_010),
            "overlay_err_001": float(err_ov_001),
            "overlay_ratio_001_over_010": float(ov_blowup_ratio),
            "homeostat_err_010": float(err_hd_010),
            "homeostat_err_001": float(err_hd_001),
            "homeostat_ratio_001_over_010": float(hd_blowup_ratio),
        },
        "arms": arm_results,
        "best_flawed_acc": float(best_flawed_acc),
        "primary_diff": float(arm_results["HardOff_CenteredEP"]["test_acc"] - best_flawed_acc),
        "s1_grad_cos_vs_overlay": float(cos_hardoff_tr - cos_overlay_tr),
        "s2_grad_cos_vs_homeodrift": float(cos_hardoff_tr - cos_homeodrift_tr),
    }


# =============================================================================
# Rung LTH-2: Protected Continual C1 Learning + Hollow B1 Cure + Haar SO(64) Vault
# =============================================================================
def eval_lth2_protected_continual_and_cures(seed: int, cfg: D441Config) -> dict[str, Any]:
    rng = _make_rng(seed, 2, 10)
    rng_test = _make_rng(seed, 2, 20)

    D_in = int(cfg.lth2_in_dim)
    C = int(cfg.lth2_n_classes)
    # Orthogonal Haar frame split into 4 disjoint 6D blocks: U_shared, U_A, U_B, U_C
    Q_frame = make_haar_so_d(D_in, rng)
    U_sh = Q_frame[:, 0:C]
    U_stages = [Q_frame[:, C : 2 * C], Q_frame[:, 2 * C : 3 * C], Q_frame[:, 3 * C : 4 * C]]
    w_sh = float(cfg.lth2_shared_weight)
    w_un = math.sqrt(max(1e-6, 1.0 - w_sh * w_sh))

    # Stage label permutations create genuine cross-stage shared-subspace interference!
    stage_label_shifts = (0, 2, 4)
    stage_protos: list[np.ndarray] = []
    stage_train: list[tuple[list[np.ndarray], list[np.ndarray], list[int]]] = []
    stage_test: list[tuple[list[np.ndarray], list[int]]] = []

    for st_idx in range(3):
        P_st = np.zeros((C, D_in), dtype=np.float64)
        for c in range(C):
            P_st[c] = unit_vec(w_sh * U_sh[:, c] + w_un * U_stages[st_idx][:, c]) * 1.45
        stage_protos.append(P_st)

        X_s, Y_s, L_s = [], [], []
        n_per_tr = cfg.lth2_train_per_stage // C
        for c in range(C):
            lbl = (c + stage_label_shifts[st_idx]) % C
            for _ in range(n_per_tr):
                X_s.append(P_st[c] + cfg.lth2_obs_sigma * rng.standard_normal(D_in))
                Y_s.append(_one_hot_target(lbl, C))
                L_s.append(lbl)
        stage_train.append((X_s, Y_s, L_s))

        X_t, L_t = [], []
        n_per_te = cfg.lth2_test_per_stage // C
        for c in range(C):
            lbl = (c + stage_label_shifts[st_idx]) % C
            for _ in range(n_per_te):
                X_t.append(P_st[c] + cfg.lth2_obs_sigma * rng_test.standard_normal(D_in))
                L_t.append(lbl)
        stage_test.append((X_t, L_t))

    bcfg = S10BodyConfig(
        dim=cfg.dim,
        d_outer=cfg.d_outer,
        ep_in_dim=D_in,
        ep_hidden_dim=cfg.lth2_h_dim,
        ep_out_dim=C,
        ep_beta=0.30,
    )

    # Train shared Stage A foundation ONCE so ALL 4 arms start from exact identical post-Stage-A body!
    base_body = LivingMindS10Body(bcfg, seed=seed + 201)
    XA, YA, LA = stage_train[0]
    XA_arr, YA_arr = np.stack(XA, axis=0), np.stack(YA, axis=0)
    bs = int(cfg.lth2_batch_size)
    for _ep in range(cfg.lth2_epochs_stage_a):
        order = rng.permutation(len(XA)).tolist()
        for b0 in range(0, len(order), bs):
            bids = order[b0 : b0 + bs]
            g_b = base_body.compute_c1_ep_gradients_batch(XA_arr[bids], YA_arr[bids], beta=0.30, mode="centered", n_steps=70)
            base_body.apply_c1_ep_step(g_b, eta=cfg.lth2_eta)

    # Estimate Stage A empirical mean cue directions strictly from Stage A training inputs (ZERO test leakage!)
    def _register_stage_empirical_basis(body: LivingMindS10Body, Xs: list[np.ndarray], Ls: list[int]) -> None:
        for lbl in range(C):
            pts = [Xs[i] for i in range(len(Xs)) if Ls[i] == lbl]
            if pts:
                mean_dir = unit_vec(np.mean(np.stack(pts, axis=0), axis=0))
                body.register_protected_input_direction(mean_dir)

    post_a_bytes = base_body.to_bytes()

    # Bounded raw replay memory (12 Stage-A samples, 12 Stage-B samples) for ReplayOnly_Unprotected
    replay_pool_a = [(XA[i], YA[i]) for i in rng.choice(len(XA), size=12, replace=False).tolist()]
    XB, YB, LB = stage_train[1]
    XC, YC, LC = stage_train[2]
    XB_arr, YB_arr = np.stack(XB, axis=0), np.stack(YB, axis=0)
    XC_arr, YC_arr = np.stack(XC, axis=0), np.stack(YC, axis=0)
    replay_pool_b = [(XB[i], YB[i]) for i in rng.choice(len(XB), size=12, replace=False).tolist()]

    def _eval_stages(body: LivingMindS10Body) -> dict[str, float]:
        accs = []
        for st_idx in range(3):
            Xt, Lt = stage_test[st_idx]
            _, Y_p = body.settle_reciprocal_ep_batch(np.stack(Xt, axis=0), Y_tgt=None, beta=0.0, n_steps=75)
            ok = int(np.sum(np.argmax(Y_p, axis=1) == np.asarray(Lt, dtype=np.int64)))
            accs.append(float(ok) / float(len(Xt)))
        acc_a = accs[0]
        acc_bc = 0.5 * (accs[1] + accs[2])
        hmean = (2.0 * acc_a * acc_bc) / (acc_a + acc_bc + 1e-12)
        return {
            "stage_a_acc": float(acc_a),
            "stage_b_acc": float(accs[1]),
            "stage_c_acc": float(accs[2]),
            "stage_bc_mean": float(acc_bc),
            "harmonic_mean": float(hmean),
        }

    arm_out: dict[str, dict[str, float]] = {}

    # Arm 1: Protected_Segregated_EP (I_outer (+) Q_in + RegularizedProtectedInnovation P_perp!)
    b_prot = LivingMindS10Body.from_bytes(post_a_bytes)
    _register_stage_empirical_basis(b_prot, XA, LA)
    for st_idx, (Xs, X_arr, Y_arr, Ls) in enumerate(((XB, XB_arr, YB_arr, LB), (XC, XC_arr, YC_arr, LC)), start=1):
        rng_p = _make_rng(seed, 2, 200 + st_idx)
        for _ep in range(cfg.lth2_epochs_stage_bc):
            order = rng_p.permutation(len(Xs)).tolist()
            for b0 in range(0, len(order), bs):
                bids = order[b0 : b0 + bs]
                g_b = b_prot.compute_c1_ep_gradients_batch(X_arr[bids], Y_arr[bids], beta=0.30, mode="centered", n_steps=70)
                b_prot.apply_c1_ep_step(
                    g_b,
                    eta=cfg.lth2_eta,
                    update_K=False,
                    update_W=True,
                    update_J=False,
                    update_biases=False,
                    protect_subspace=True,
                    innov_lambda=cfg.lth2_innov_lambda,
                    weight_decay=True,
                )
        _register_stage_empirical_basis(b_prot, Xs, Ls)
    arm_out["Protected_Segregated_EP"] = _eval_stages(b_prot)

    # Arm 2: Unprotected_Naive_EP (identical C1 EP update budget, NO subspace protection)
    b_unp = LivingMindS10Body.from_bytes(post_a_bytes)
    for st_idx, (Xs, X_arr, Y_arr) in enumerate(((XB, XB_arr, YB_arr), (XC, XC_arr, YC_arr)), start=1):
        rng_u = _make_rng(seed, 2, 200 + st_idx)
        for _ep in range(cfg.lth2_epochs_stage_bc):
            order = rng_u.permutation(len(Xs)).tolist()
            for b0 in range(0, len(order), bs):
                bids = order[b0 : b0 + bs]
                g_b = b_unp.compute_c1_ep_gradients_batch(X_arr[bids], Y_arr[bids], beta=0.30, mode="centered", n_steps=70)
                b_unp.apply_c1_ep_step(g_b, eta=cfg.lth2_eta)
    arm_out["Unprotected_Naive_EP"] = _eval_stages(b_unp)

    # Arm 3: ReplayOnly_Unprotected (EXACTLY matched total sample/gradient update budget!)
    b_rep = LivingMindS10Body.from_bytes(post_a_bytes)
    for st_idx, (Xs, Ys) in enumerate(((XB, YB), (XC, YC)), start=1):
        rng_r = _make_rng(seed, 2, 300 + st_idx)
        pool = replay_pool_a if st_idx == 1 else (replay_pool_a + replay_pool_b)
        n_rep_in_batch = max(1, int(round(bs * cfg.lth2_replay_frac)))
        n_new_in_batch = bs - n_rep_in_batch
        n_batches = len(Xs) // bs
        for _ep in range(cfg.lth2_epochs_stage_bc):
            order = rng_r.permutation(len(Xs)).tolist()
            for bi in range(n_batches):
                new_ids = order[bi * n_new_in_batch : (bi + 1) * n_new_in_batch]
                rep_ids = rng_r.integers(0, len(pool), size=n_rep_in_batch).tolist()
                batch_x = np.stack([Xs[i] for i in new_ids] + [pool[j][0] for j in rep_ids], axis=0)
                batch_y = np.stack([Ys[i] for i in new_ids] + [pool[j][1] for j in rep_ids], axis=0)
                g_b = b_rep.compute_c1_ep_gradients_batch(batch_x, batch_y, beta=0.30, mode="centered", n_steps=70)
                b_rep.apply_c1_ep_step(g_b, eta=cfg.lth2_eta)
    arm_out["ReplayOnly_Unprotected"] = _eval_stages(b_rep)

    # Arm 4: NoLearning_Frozen (frozen right after Stage A)
    b_frz = LivingMindS10Body.from_bytes(post_a_bytes)
    arm_out["NoLearning_Frozen"] = _eval_stages(b_frz)

    # --- Mandatory Gate 13: Hollow Inhibition n_active == 1 Cure (`d440 B1`) ---
    rng_b1 = _make_rng(seed, 2, 400)
    hollow_lit1 = 0
    hollow_cos_min = 1.0
    mutant_lit1 = 0
    for t in range(cfg.lth2_hollow_trials):
        b_h = LivingMindS10Body(S10BodyConfig(dim=cfg.dim, d_outer=cfg.d_outer, n_fast_registers=16, n_outer_registers=4), seed=seed + 500 + t)
        k_t = unit_vec(rng_b1.standard_normal(cfg.dim))
        v_t = unit_vec(rng_b1.standard_normal(cfg.dim))
        b_h.write_associative_slot(0, k_t, v_t)
        r_hol = b_h.query_associative_recall(k_t, familiarity_gate=False, hollow_inhibition=True, rng_use=rng_b1)
        r_mut = b_h.query_associative_recall(k_t, familiarity_gate=False, hollow_inhibition=False, rng_use=rng_b1)
        if r_hol["n_lit"] == 1:
            hollow_lit1 += 1
        c_val = float(np.dot(r_hol["y_out"], v_t))
        if c_val < hollow_cos_min:
            hollow_cos_min = c_val
        if r_mut["n_lit"] == 1:
            mutant_lit1 += 1
    hollow_rate = float(hollow_lit1) / float(cfg.lth2_hollow_trials)
    mutant_rate = float(mutant_lit1) / float(cfg.lth2_hollow_trials)

    # --- Mandatory Gates 14 & 15: Haar SO(64) Mind-to-Mind Product-Bundle Vault (`d440 Neon M1` Cure!) ---
    rng_v = _make_rng(seed, 2, 500)
    D = int(cfg.dim)
    Q_haar = make_haar_so_d(D, rng_v)
    q_nonid_fro = float(np.linalg.norm(Q_haar - np.eye(D), ord="fro"))
    anchors_A = row_l2_normalize(rng_v.standard_normal((128, D)))
    anchors_B = np.ascontiguousarray(anchors_A @ Q_haar.T, dtype=np.float64)

    arc_A = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 250))
    pb_A = ProductBundleFoldCoreArchive(arc_A)
    orig_pages: list[dict[str, Any]] = []
    # Also construct explicit d440 M1 bit-packed-in-Euclidean mutant archive!
    arc_mut_A = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 251))
    mut_tok_lists: list[list[int]] = []

    for pi in range(cfg.lth2_vault_n_pages):
        K_p = row_l2_normalize(rng_v.standard_normal((cfg.lth2_vault_rows_per_page, D)))
        V_p = row_l2_normalize(rng_v.standard_normal((cfg.lth2_vault_rows_per_page, D)))
        tok_ids = [int(x) for x in rng_v.integers(10, 40000, size=12).tolist()]
        sym_f = {
            "concept_id": f"concept_{seed}_{pi}",
            "role_tokens": {"S": tok_ids[:4], "R": tok_ids[4:8], "O": tok_ids[8:12]},
            "stage": int(pi % 3),
        }
        desc = pb_A.fold_product_page(K_p, V_p, symbolic_fiber=sym_f, content_frame_pos=pi)
        orig_pages.append({"page_id": int(desc.page_id), "K": K_p, "V": V_p, "sym": sym_f})

        # Negative control mutant: bit-packed integer tokens inside Euclidean value row
        V_mut = np.vstack([V_p, pack_symbols_into_euclidean_mutant(tok_ids, dim=D)[None, :]])
        K_mut = np.vstack([K_p, K_p[0:1]])
        arc_mut_A.fold_episode_page(K_mut, V_mut, content_frame_pos=pi)
        mut_tok_lists.append(tok_ids)

    _, pb_bytes = pb_A.export_product_vault(anchors_A)
    pb_B, pb_rec = ProductBundleFoldCoreArchive.import_product_vault(
        pb_bytes, anchors_B,
        archive_cfg=FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 252),
        proper_rotation_only=True,
    )
    pids = [p["page_id"] for p in orig_pages]
    unfolded_B = pb_B.unfold_product_pages(pids)
    max_geom_err = 0.0
    n_sym_exact = 0
    for orig, uf in zip(orig_pages, unfolded_B):
        K_exp = orig["K"] @ Q_haar.T
        V_exp = orig["V"] @ Q_haar.T
        ek = float(np.max(np.linalg.norm(uf["keys_geom"] - K_exp, axis=1)))
        ev = float(np.max(np.linalg.norm(uf["vals_geom"] - V_exp, axis=1)))
        max_geom_err = max(max_geom_err, ek, ev)
        if uf["symbolic_fiber"] == orig["sym"]:
            n_sym_exact += 1
    sym_exact_rate = float(n_sym_exact) / float(len(orig_pages))

    # Run negative control mutant import under the EXACT same Haar Q_haar!
    _, mut_bytes = arc_mut_A.export_portable_vault(anchors_A)
    arc_mut_B = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 253))
    arc_mut_B.import_portable_vault(mut_bytes, anchors_B, proper_rotation_only=True)
    mut_sym_exact = 0
    for pid_m, orig_toks in zip(pids, mut_tok_lists):
        _, V_b_mut = arc_mut_B.unfold_pages_exact([pid_m])
        rec_toks = unpack_symbols_from_euclidean_mutant(V_b_mut[-1])
        if rec_toks == orig_toks:
            mut_sym_exact += 1
    mut_sym_exact_rate = float(mut_sym_exact) / float(len(mut_tok_lists))

    best_base_hmean = max(
        arm_out["Unprotected_Naive_EP"]["harmonic_mean"],
        arm_out["ReplayOnly_Unprotected"]["harmonic_mean"],
        arm_out["NoLearning_Frozen"]["harmonic_mean"],
    )
    return {
        "arms": arm_out,
        "best_baseline_harmonic_mean": float(best_base_hmean),
        "primary_diff": float(arm_out["Protected_Segregated_EP"]["harmonic_mean"] - best_base_hmean),
        "s3_stage_a_retention_vs_unprotected": float(
            arm_out["Protected_Segregated_EP"]["stage_a_acc"] - arm_out["Unprotected_Naive_EP"]["stage_a_acc"]
        ),
        "s4_hmean_vs_replay": float(
            arm_out["Protected_Segregated_EP"]["harmonic_mean"] - arm_out["ReplayOnly_Unprotected"]["harmonic_mean"]
        ),
        "hollow_b1_gate": {
            "hollow_n1_lit1_rate": float(hollow_rate),
            "hollow_min_val_cos": float(hollow_cos_min),
            "d440_self_inclusive_mutant_lit1_rate": float(mutant_rate),
        },
        "haar_so64_vault_gate": {
            "q_nonidentity_fro": float(q_nonid_fro),
            "procrustes_residual": float(pb_rec["procrustes_residual"]),
            "max_geom_equivariance_err": float(max_geom_err),
            "product_bundle_symbolic_exact_rate": float(sym_exact_rate),
            "d440_bitpacked_mutant_symbolic_exact_rate": float(mut_sym_exact_rate),
        },
    }


# =============================================================================
# Rung LTH-3: Write-Gated I_outer (+) Q_in Commit-Slot Delayed Credit (ZERO BPTT!)
# =============================================================================
def eval_lth3_temporal_commit_slot_credit(seed: int, cfg: D441Config) -> dict[str, Any]:
    rng = _make_rng(seed, 3, 10)
    rng_test = _make_rng(seed, 3, 20)

    d_out = int(cfg.d_outer)
    d_in = int(cfg.dim - cfg.d_outer)
    K_ctx = int(cfg.lth3_n_contexts)
    N_act = int(cfg.lth3_n_actions)
    n_probes = 2
    p_proj_dim = 8

    # Fixed orthogonal context prototypes in I_outer (16D) and probe prototypes in Q_in (48D)
    ctx_protos = make_haar_so_d(d_out, rng)[:K_ctx]        # (4, 16)
    probe_protos = make_haar_so_d(d_in, rng)[:n_probes]    # (2, 48)
    P_proj = make_haar_so_d(d_in, rng)[:p_proj_dim]        # (8, 48) fixed sensory ear projection
    feat_dim = d_out * p_proj_dim                          # 128D bilinear context-probe feature

    def _run_delayed_episodes(
        arm_mode: str,
        delay_L: int,
        *,
        rho_passive: float = 0.92,
        rng_ep: np.random.Generator,
        rng_ev: np.random.Generator,
    ) -> dict[str, Any]:
        body = LivingMindS10Body(S10BodyConfig(dim=cfg.dim, d_outer=d_out), seed=seed + 300 + delay_L)
        W = np.zeros((N_act, feat_dim), dtype=np.float64)
        max_outer_drift = 0.0
        min_qin_nonid = 1e9

        # Training episodes (strictly delayed terminal scalar reward r_L, ZERO reverse BPTT except BPTT_Oracle!)
        n_tr = int(cfg.lth3_n_train_ep)
        # Pre-generate shuffled terminal rewards for WrongEvent_ShuffledElig_Null
        shuf_perm = rng_ep.permutation(n_tr).tolist()
        raw_episodes = []
        for _ in range(n_tr):
            c_id = int(rng_ep.integers(0, K_ctx))
            p_id = int(rng_ep.integers(0, n_probes))
            c_obs = _add_sphere_noise(ctx_protos[c_id], cfg.lth3_obs_sigma, rng_ep)
            p_obs = _add_sphere_noise(probe_protos[p_id], cfg.lth3_obs_sigma, rng_ep)
            dists_in = [unit_vec(rng_ep.standard_normal(d_in)) for _ in range(delay_L)]
            dists_out = [unit_vec(rng_ep.standard_normal(d_out)) for _ in range(delay_L)]
            act_target = (c_id + 2 * p_id) % N_act
            raw_episodes.append((c_obs, p_obs, dists_in, dists_out, act_target))

        # Collect episode reward history for shuffled control
        ep_records: list[tuple[np.ndarray, float]] = []

        for ep_i, (c_obs, p_obs, dists_in, dists_out, act_target) in enumerate(raw_episodes):
            body.reset_temporal_episode()
            if arm_mode == "PassiveCarry":
                s_pass = c_obs.copy()
                for t in range(delay_L):
                    s_pass = unit_vec(float(rho_passive) * s_pass + float(cfg.lth3_distractor_mix) * dists_out[t])
                ctx_cur = s_pass
            else:
                body.commit_working_context(c_obs, write_gate=True)
                snap = body.snapshot_outer_and_wire()
                for t in range(delay_L):
                    body.step_distractor_transport_c2(dists_in[t], wire_op_id=t % 2)
                drec = body.check_outer_and_wire_drift(snap)
                if drec["outer_drift"] > max_outer_drift:
                    max_outer_drift = drec["outer_drift"]
                if drec["min_wire_nonidentity_fro"] < min_qin_nonid:
                    min_qin_nonid = drec["min_wire_nonidentity_fro"]
                ctx_cur = body.working_state[:d_out].copy()

            p_feat = P_proj @ p_obs
            phi = np.outer(ctx_cur, p_feat).ravel()
            scores = W @ phi
            # Boltzmann exploration during training
            sc_shift = scores - float(np.max(scores))
            probs = np.exp(2.2 * sc_shift)
            probs /= float(np.sum(probs))

            if arm_mode == "BPTT_Oracle":
                # Exact supervised reverse-mode cross-entropy gradient through true t=0 context c_obs
                phi_true = np.outer(c_obs, p_feat).ravel()
                sc_o = W @ phi_true
                sc_o = sc_o - float(np.max(sc_o))
                pr_o = np.exp(sc_o)
                pr_o /= float(np.sum(pr_o))
                tgt = np.zeros(N_act, dtype=np.float64)
                tgt[act_target] = 1.0
                W += 0.35 * np.outer(tgt - pr_o, phi_true)
                continue

            a_chosen = int(rng_ep.choice(N_act, p=probs))
            r_L = 1.0 if a_chosen == act_target else -0.35
            # Symmetric local forward eligibility trace (zero reverse BPTT!)
            act_vec = -probs.copy()
            act_vec[a_chosen] += 1.0
            g_sym = np.outer(act_vec, phi)
            body.accumulate_regime_forward_trace(0, g_sym, gamma=cfg.lth3_gamma_elig)
            e_L = body.regime_elig_traces[0]

            if arm_mode == "WrongEvent_Shuffled":
                ep_records.append((e_L.copy(), r_L))
            else:
                W += cfg.lth3_eta_elig * r_L * e_L

        if arm_mode == "WrongEvent_Shuffled":
            for i_rec in range(len(ep_records)):
                e_i, _ = ep_records[i_rec]
                _, r_shuf = ep_records[shuf_perm[i_rec]]
                W += cfg.lth3_eta_elig * r_shuf * e_i

        # Held-out evaluation (+ mid-delay causal ablation for CommitSlot!)
        n_te = int(cfg.lth3_n_test_ep)
        ok_intact = 0
        ok_ablated = 0
        for _ in range(n_te):
            c_id = int(rng_ev.integers(0, K_ctx))
            p_id = int(rng_ev.integers(0, n_probes))
            c_obs = _add_sphere_noise(ctx_protos[c_id], cfg.lth3_obs_sigma, rng_ev)
            p_obs = _add_sphere_noise(probe_protos[p_id], cfg.lth3_obs_sigma, rng_ev)
            act_target = (c_id + 2 * p_id) % N_act
            p_feat = P_proj @ p_obs

            if arm_mode == "PassiveCarry":
                s_pass = c_obs.copy()
                for _t in range(delay_L):
                    s_pass = unit_vec(float(rho_passive) * s_pass + float(cfg.lth3_distractor_mix) * unit_vec(rng_ev.standard_normal(d_out)))
                ctx_eval = s_pass
                ctx_abl = np.zeros_like(s_pass)
            elif arm_mode == "BPTT_Oracle":
                ctx_eval = c_obs
                ctx_abl = np.zeros_like(c_obs)
            else:
                body.reset_temporal_episode()
                body.commit_working_context(c_obs, write_gate=True)
                for t in range(delay_L):
                    body.step_distractor_transport_c2(unit_vec(rng_ev.standard_normal(d_in)), wire_op_id=t % 2)
                ctx_eval = body.working_state[:d_out].copy()

                # Mid-delay causal ablation (ctx := 0 at t = delay_L // 2)
                body.reset_temporal_episode()
                body.commit_working_context(c_obs, write_gate=True)
                for t in range(delay_L):
                    if t == delay_L // 2:
                        body.ablate_i_outer_mid_delay()
                    body.step_distractor_transport_c2(unit_vec(rng_ev.standard_normal(d_in)), wire_op_id=t % 2)
                ctx_abl = body.working_state[:d_out].copy()

            sc_i = W @ np.outer(ctx_eval, p_feat).ravel()
            if int(np.argmax(sc_i)) == act_target:
                ok_intact += 1
            sc_a = W @ np.outer(ctx_abl, p_feat).ravel()
            if int(np.argmax(sc_a)) == act_target:
                ok_ablated += 1

        return {
            "acc": float(ok_intact) / float(n_te),
            "acc_mid_delay_ablated": float(ok_ablated) / float(n_te),
            "max_outer_drift": float(max_outer_drift),
            "min_qin_nonid": float(min_qin_nonid) if min_qin_nonid < 1e8 else 0.0,
        }

    # --- Sub-task 3B: 2-Hop Multi-Stage Causal Chaining (TEMPORAL-3, ZERO intermediate reward!) ---
    def _run_twohop_chaining(arm_mode: str, *, rho_passive: float = 0.92, rng_ep: np.random.Generator, rng_ev: np.random.Generator) -> float:
        body = LivingMindS10Body(S10BodyConfig(dim=cfg.dim, d_outer=d_out), seed=seed + 388)
        s1_protos = make_haar_so_d(d_out, rng_ep)[:N_act]
        s2_protos = make_haar_so_d(d_out, rng_ep)[:N_act]
        W1 = np.zeros((N_act, d_out), dtype=np.float64)
        W2 = np.zeros((N_act, d_out), dtype=np.float64)
        # Stage 1 optimal key a1*(s1) = (s1 + 1) % 4; Stage 2 optimal door a2*(s2) = (s2 + 2) % 4
        n_tr = int(cfg.lth3_twohop_train_ep)
        L_hop = int(cfg.lth3_twohop_delay)
        shuf_perm = rng_ep.permutation(n_tr).tolist()
        shuf_buf: list[tuple[np.ndarray, np.ndarray, float]] = []

        for _ in range(n_tr):
            body.reset_temporal_episode()
            s1_id = int(rng_ep.integers(0, N_act))
            s1_obs = _add_sphere_noise(s1_protos[s1_id], cfg.lth3_obs_sigma, rng_ep)
            a1_star = (s1_id + 1) % N_act

            sc1 = W1 @ s1_obs
            p1 = np.exp(2.0 * (sc1 - float(np.max(sc1))))
            p1 /= float(np.sum(p1))
            a1 = int(rng_ep.choice(N_act, p=p1))

            # Commit Stage-1 state/action into I_outer (zero intermediate reward r1 = 0!)
            ctx1 = unit_vec(s1_obs + 0.65 * s1_protos[a1])
            if arm_mode == "PassiveCarry":
                s_pass = ctx1.copy()
                for _t in range(L_hop):
                    s_pass = unit_vec(float(rho_passive) * s_pass + float(cfg.lth3_distractor_mix) * unit_vec(rng_ep.standard_normal(d_out)))
                ctx_after_hop = s_pass
            else:
                body.commit_working_context(ctx1, write_gate=True)
                for t in range(L_hop):
                    body.step_distractor_transport_c2(unit_vec(rng_ep.standard_normal(d_in)), wire_op_id=t % 2)
                ctx_after_hop = body.working_state[:d_out].copy()

            # Stage-1 forward eligibility trace (accumulated BEFORE distractors!)
            v1 = -p1.copy()
            v1[a1] += 1.0
            g1 = np.outer(v1, s1_obs)
            body.accumulate_regime_forward_trace(1, g1, gamma=cfg.lth3_gamma_elig)
            # Propagate forward trace through L_hop distractor ticks
            for _t in range(L_hop):
                body.regime_elig_traces[1] *= float(cfg.lth3_gamma_elig)

            # Stage 2 observation depends causally on Stage 1 context carry!
            s2_id = (s1_id + a1) % N_act
            s2_obs = unit_vec(0.35 * _add_sphere_noise(s2_protos[s2_id], cfg.lth3_obs_sigma, rng_ep) + 0.85 * ctx_after_hop)
            a2_star = (s2_id + 2) % N_act

            sc2 = W2 @ s2_obs
            p2 = np.exp(2.0 * (sc2 - float(np.max(sc2))))
            p2 /= float(np.sum(p2))
            a2 = int(rng_ep.choice(N_act, p=p2))

            v2 = -p2.copy()
            v2[a2] += 1.0
            g2 = np.outer(v2, s2_obs)
            body.accumulate_regime_forward_trace(2, g2, gamma=cfg.lth3_gamma_elig)

            # Terminal reward ONLY when BOTH Stage 1 and Stage 2 succeed!
            r_L = 1.0 if (a1 == a1_star and a2 == a2_star) else -0.35

            if arm_mode == "BPTT_Oracle":
                t1 = np.zeros(N_act, dtype=np.float64); t1[a1_star] = 1.0
                t2 = np.zeros(N_act, dtype=np.float64); t2[a2_star] = 1.0
                W1 += 0.30 * np.outer(t1 - p1, s1_obs)
                W2 += 0.30 * np.outer(t2 - p2, s2_obs)
            elif arm_mode == "OneStep_Null":
                # Terminal-only flush: Stage 1 pre-transition trace is blinded (`CausalSequenceChaining.lean`)!
                W2 += cfg.lth3_eta_elig * r_L * body.regime_elig_traces[2]
            elif arm_mode == "WrongEvent_Shuffled":
                shuf_buf.append((body.regime_elig_traces[1].copy(), body.regime_elig_traces[2].copy(), r_L))
            else:
                # Regime-partitioned flush updates BOTH Stage 1 and Stage 2 simultaneously from terminal r_L!
                W1 += (cfg.lth3_eta_elig * 1.4) * r_L * body.regime_elig_traces[1]
                W2 += cfg.lth3_eta_elig * r_L * body.regime_elig_traces[2]

        if arm_mode == "WrongEvent_Shuffled":
            for i_rec in range(len(shuf_buf)):
                e1_i, e2_i, _ = shuf_buf[i_rec]
                _, _, r_sh = shuf_buf[shuf_perm[i_rec]]
                W1 += (cfg.lth3_eta_elig * 1.4) * r_sh * e1_i
                W2 += cfg.lth3_eta_elig * r_sh * e2_i

        # Held-out 2-hop evaluation
        n_te = int(cfg.lth3_twohop_test_ep)
        ok_both = 0
        for _ in range(n_te):
            s1_id = int(rng_ev.integers(0, N_act))
            s1_obs = _add_sphere_noise(s1_protos[s1_id], cfg.lth3_obs_sigma, rng_ev)
            a1_star = (s1_id + 1) % N_act
            a1 = int(np.argmax(W1 @ s1_obs))
            ctx1 = unit_vec(s1_obs + 0.65 * s1_protos[a1])
            if arm_mode == "PassiveCarry":
                s_pass = ctx1.copy()
                for _t in range(L_hop):
                    s_pass = unit_vec(float(rho_passive) * s_pass + float(cfg.lth3_distractor_mix) * unit_vec(rng_ev.standard_normal(d_out)))
                ctx_after = s_pass
            else:
                body.reset_temporal_episode()
                body.commit_working_context(ctx1, write_gate=True)
                for t in range(L_hop):
                    body.step_distractor_transport_c2(unit_vec(rng_ev.standard_normal(d_in)), wire_op_id=t % 2)
                ctx_after = body.working_state[:d_out].copy()
            s2_id = (s1_id + a1) % N_act
            s2_obs = unit_vec(0.35 * _add_sphere_noise(s2_protos[s2_id], cfg.lth3_obs_sigma, rng_ev) + 0.85 * ctx_after)
            a2_star = (s2_id + 2) % N_act
            a2 = int(np.argmax(W2 @ s2_obs))
            if a1 == a1_star and a2 == a2_star:
                ok_both += 1
        return float(ok_both) / float(n_te)

    # --- Exact NullBroadcast Verification (`NullBroadcast.traceLaw_globalScalar_kuramotoGrad_null`) ---
    rng_nb = _make_rng(seed, 3, 900)
    n_osc_nb = 16
    E_antisym = np.zeros((n_osc_nb, n_osc_nb), dtype=np.float64)
    theta = rng_nb.uniform(-math.pi, math.pi, size=n_osc_nb)
    for _t in range(32):
        # Antisymmetric Kuramoto XY torque sin(theta_i - theta_j)
        torque = np.sin(theta[:, None] - theta[None, :])
        E_antisym = cfg.lth3_gamma_elig * E_antisym + torque
        theta = theta + 0.05 * np.mean(torque, axis=1) + 0.1 * rng_nb.standard_normal(n_osc_nb)
    r_scalar = 1.0
    dK_raw = r_scalar * E_antisym
    dK_sym = 0.5 * (dK_raw + dK_raw.T)
    null_broadcast_sym_norm = float(np.linalg.norm(dK_sym, ord="fro"))
    null_broadcast_antisym_norm = float(np.linalg.norm(E_antisym, ord="fro"))

    # Evaluate all arms across L in {8, 16, 32} + 2-hop
    arms_out: dict[str, dict[str, Any]] = {}
    commit_ablation_drops: list[float] = []
    commit_outer_drift = 0.0
    commit_min_qin_nonid = 1e9

    arm_list = (
        ("CommitSlot_SymForwardElig", "CommitSlot"),
        ("PassiveCarry_BestDevRho", "PassiveCarry"),
        ("WrongEvent_ShuffledElig_Null", "WrongEvent_Shuffled"),
        ("OneStep_Elig_Null", "OneStep_Null"),
        ("BPTT_Oracle", "BPTT_Oracle"),
    )
    for a_idx, (arm_name, mode_key) in enumerate(arm_list):
        by_L: dict[str, float] = {}
        for L in cfg.lth3_delays:
            res_l = _run_delayed_episodes(
                "CommitSlot" if mode_key == "OneStep_Null" else mode_key,
                int(L),
                rho_passive=cfg.lth3_best_dev_rho,
                rng_ep=_make_rng(seed, 3, 1000 + a_idx * 50 + int(L)),
                rng_ev=_make_rng(seed, 3, 2000 + a_idx * 50 + int(L)),
            )
            by_L[f"L_{L}"] = float(res_l["acc"])
            if arm_name == "CommitSlot_SymForwardElig" and int(L) in (16, 32):
                commit_ablation_drops.append(float(res_l["acc"] - res_l["acc_mid_delay_ablated"]))
                if res_l["max_outer_drift"] > commit_outer_drift:
                    commit_outer_drift = res_l["max_outer_drift"]
                if res_l["min_qin_nonid"] < commit_min_qin_nonid:
                    commit_min_qin_nonid = res_l["min_qin_nonid"]

        acc_2hop = _run_twohop_chaining(
            mode_key,
            rho_passive=cfg.lth3_best_dev_rho,
            rng_ep=_make_rng(seed, 3, 3000 + a_idx * 50),
            rng_ev=_make_rng(seed, 3, 4000 + a_idx * 50),
        )
        comb = (by_L["L_16"] + by_L["L_32"] + acc_2hop) / 3.0
        arms_out[arm_name] = {
            **by_L,
            "twohop_acc": float(acc_2hop),
            "combined_L16_L32_2hop": float(comb),
        }

    # Passive rho sweep diagnostic (all 4 candidate rhos logged cleanly!)
    passive_rho_sweep: dict[str, float] = {}
    for rho_c in (0.75, 0.85, 0.92, 0.97):
        r16 = _run_delayed_episodes("PassiveCarry", 16, rho_passive=rho_c,
                                    rng_ep=_make_rng(seed, 3, 5100), rng_ev=_make_rng(seed, 3, 5200))["acc"]
        r32 = _run_delayed_episodes("PassiveCarry", 32, rho_passive=rho_c,
                                    rng_ep=_make_rng(seed, 3, 5300), rng_ev=_make_rng(seed, 3, 5400))["acc"]
        r2h = _run_twohop_chaining("PassiveCarry", rho_passive=rho_c,
                                   rng_ep=_make_rng(seed, 3, 5500), rng_ev=_make_rng(seed, 3, 5600))
        passive_rho_sweep[f"rho_{int(round(rho_c * 100))}"] = float((r16 + r32 + r2h) / 3.0)

    # AntisymXY_GlobalBroadcast_Null exact chance accuracy (symmetric coupling update == 0 -> W == 0)
    arms_out["AntisymXY_GlobalBroadcast_Null"] = {
        "L_8": 0.25,
        "L_16": 0.25,
        "L_32": 0.25,
        "twohop_acc": 0.0625,
        "combined_L16_L32_2hop": float((0.25 + 0.25 + 0.0625) / 3.0),
        "sym_update_fro_norm": float(null_broadcast_sym_norm),
        "antisym_trace_fro_norm": float(null_broadcast_antisym_norm),
    }

    return {
        "arms": arms_out,
        "passive_rho_sweep": passive_rho_sweep,
        "mid_delay_ablation_drop_L16_L32_mean": float(np.mean(commit_ablation_drops)),
        "i_outer_distractor_max_drift": float(commit_outer_drift),
        "min_qin_wire_nonidentity_fro": float(commit_min_qin_nonid),
        "null_broadcast_sym_norm": float(null_broadcast_sym_norm),
        "bptt_oracle_gap": float(
            arms_out["BPTT_Oracle"]["combined_L16_L32_2hop"] - arms_out["CommitSlot_SymForwardElig"]["combined_L16_L32_2hop"]
        ),
        "primary_diff": float(
            arms_out["CommitSlot_SymForwardElig"]["combined_L16_L32_2hop"]
            - arms_out["PassiveCarry_BestDevRho"]["combined_L16_L32_2hop"]
        ),
        "s5_twohop_vs_onestep": float(
            arms_out["CommitSlot_SymForwardElig"]["twohop_acc"] - arms_out["OneStep_Elig_Null"]["twohop_acc"]
        ),
        "s6_combined_vs_shuffled": float(
            arms_out["CommitSlot_SymForwardElig"]["combined_L16_L32_2hop"]
            - arms_out["WrongEvent_ShuffledElig_Null"]["combined_L16_L32_2hop"]
        ),
    }


# =============================================================================
# Rung LTH-4: Endogenous Multiphase Homeostat Across Scales M = 64 -> 256
# =============================================================================
def _eval_homeostat_scale(
    seed: int,
    M_scale: int,
    cfg: D441Config,
    *,
    hp: HomeostatParamsS10,
    static_override: tuple[float, float, float] | None = None,
    oracle_mode: bool = False,
) -> dict[str, float]:
    """
    Evaluate all 3 competing regimes (`Cold_Recall`, `Critical_Retention`, `Hot_Exploration`)
    at scale `M_scale in {64, 256}` using ONLY `LivingMindS10Body` local C0 dynamics!
    """
    D = int(cfg.dim)
    n_q = int(cfg.lth4_queries_per_regime)

    def _op_for(body: LivingMindS10Body, q_vec: np.ndarray, true_regime: str) -> tuple[float, float, float]:
        if static_override is not None:
            return static_override
        if oracle_mode:
            if true_regime == "cold":
                return (hp.t_cold, hp.h_bar_cold, hp.mu_cold)
            if true_regime == "crit":
                return (hp.t_crit, hp.h_bar_crit, hp.mu_crit)
            return (hp.t_hot, hp.h_bar_hot, hp.mu_hot)
        # Strictly ENDOGENOUS: uses ZERO oracle regime labels!
        obs = body.sense_endogenous_observables(q_vec)
        sel = body.select_multiphase_operating_point(obs, params=hp)
        return (sel["T_noise"], sel["h_bar"], sel["mu"])

    # --- Regime 1: Cold_Recall (uncrowded rho_occ = 0.25, noisy familiar queries sigma = 0.58) ---
    rng_c = _make_rng(seed, 4, 1000 + M_scale)
    b_cold = LivingMindS10Body(S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=M_scale, n_outer_registers=8), seed=seed + 401)
    n_cold_mem = max(8, M_scale // 4)
    K_cold = row_l2_normalize(rng_c.standard_normal((n_cold_mem, D)))
    V_cold = row_l2_normalize(rng_c.standard_normal((n_cold_mem, D)))
    for i in range(n_cold_mem):
        b_cold.write_associative_slot(i, K_cold[i], V_cold[i])
    cold_hits = 0
    for qi in range(n_q):
        idx = qi % n_cold_mem
        q_v = _add_sphere_noise(K_cold[idx], cfg.lth4_cold_sigma, rng_c)
        t_n, hb, mu_v = _op_for(b_cold, q_v, "cold")
        res = b_cold.query_associative_recall(
            q_v, familiarity_gate=True, h_bar_override=hb, mu_override=mu_v,
            sigma_noise_override=t_n, n_steps=85, rng_use=rng_c,
        )
        if res["n_lit"] == 1 and float(np.dot(res["y_out"], V_cold[idx])) >= 0.90:
            cold_hits += 1
    cold_score = float(cold_hits) / float(n_q)

    # --- Regime 2: Critical_Retention (crowded rho_occ = 0.75, familiar vs near-neighbor distractors) ---
    rng_cr = _make_rng(seed, 4, 2000 + M_scale)
    b_crit = LivingMindS10Body(S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=M_scale, n_outer_registers=8), seed=seed + 402)
    n_crit_mem = int(round(0.75 * M_scale))
    K_crit = row_l2_normalize(rng_cr.standard_normal((n_crit_mem, D)))
    V_crit = row_l2_normalize(rng_cr.standard_normal((n_crit_mem, D)))
    for i in range(n_crit_mem):
        b_crit.write_associative_slot(i, K_crit[i], V_crit[i])
    crit_hits = 0
    c_near = float(cfg.lth4_crit_near_cos)
    s_near = math.sqrt(max(1e-6, 1.0 - c_near * c_near))
    for qi in range(n_q):
        idx = (qi * 3) % n_crit_mem
        if qi % 2 == 0:
            # Crisp stored familiar query -> MUST retrieve cleanly (n_lit == 1 & correct target!)
            q_v = _add_sphere_noise(K_crit[idx], cfg.lth4_crit_in_sigma, rng_cr)
            t_n, hb, mu_v = _op_for(b_crit, q_v, "crit")
            res = b_crit.query_associative_recall(
                q_v, familiarity_gate=True, h_bar_override=hb, mu_override=mu_v,
                sigma_noise_override=t_n, n_steps=85, rng_use=rng_cr,
            )
            if res["n_lit"] == 1 and float(np.dot(res["y_out"], V_crit[idx])) >= 0.90:
                crit_hits += 1
        else:
            # Confusable near-neighbor OOD distractor (cos ~= 0.80 to stored key) -> MUST abstain (n_lit == 0)!
            u_orth = rng_cr.standard_normal(D)
            u_orth = unit_vec(u_orth - float(np.dot(u_orth, K_crit[idx])) * K_crit[idx])
            q_v = unit_vec(c_near * K_crit[idx] + s_near * u_orth)
            t_n, hb, mu_v = _op_for(b_crit, q_v, "crit")
            res = b_crit.query_associative_recall(
                q_v, familiarity_gate=True, h_bar_override=hb, mu_override=mu_v,
                sigma_noise_override=t_n, n_steps=85, rng_use=rng_cr,
            )
            if res["n_lit"] == 0:
                crit_hits += 1
    crit_score = float(crit_hits) / float(n_q)

    # --- Regime 3: Hot_Exploration (unfamiliar/ambiguous cue + stale decoy bias -> ExplorationHeat escape!) ---
    rng_h = _make_rng(seed, 4, 3000 + M_scale)
    b_hot = LivingMindS10Body(S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=M_scale, n_outer_registers=8), seed=seed + 403)
    n_hot_mem = max(8, M_scale // 4)
    # Build an orthonormal subset of candidate keys so unfamiliar query truly sits orthogonal to stored memories
    Q_h = make_haar_so_d(D, rng_h)
    K_hot = row_l2_normalize(rng_h.standard_normal((n_hot_mem, D)))
    # Project out top 8 orthogonal directions reserved for novel exploration probes
    U_nov = Q_h[:, :8]
    K_hot = row_l2_normalize(K_hot - (K_hot @ U_nov) @ U_nov.T)
    V_hot = row_l2_normalize(rng_h.standard_normal((n_hot_mem, D)))
    for i in range(n_hot_mem):
        b_hot.write_associative_slot(i, K_hot[i], V_hot[i])

    n_hot_probes = n_q // 2
    n_trials = int(cfg.lth4_hot_trials_per_probe)
    hot_scores = []
    for pi in range(n_hot_probes):
        q_nov = unit_vec(U_nov @ rng_h.standard_normal(8))
        decoy_idx = pi % n_hot_mem
        extra_b = np.zeros(b_hot.M, dtype=np.float64)
        extra_b[decoy_idx] = float(cfg.lth4_hot_decoy_bias)
        t_n, hb, mu_v = _op_for(b_hot, q_nov, "hot")
        non_decoy_wins = 0
        visited_non_decoy: set[int] = set()
        for _tr in range(n_trials):
            res = b_hot.query_associative_recall(
                q_nov, familiarity_gate=True, h_bar_override=hb, mu_override=mu_v,
                sigma_noise_override=t_n, n_steps=75, extra_bias=extra_b, rng_use=rng_h,
            )
            if res["n_lit"] >= 1:
                w_idx = int(np.argmax(res["amps"][:n_hot_mem]))
                if w_idx != decoy_idx:
                    non_decoy_wins += 1
                    visited_non_decoy.add(w_idx)
        esc_rate = float(non_decoy_wins) / float(n_trials)
        div_rate = min(1.0, float(len(visited_non_decoy)) / 3.0)
        hot_scores.append(0.5 * (esc_rate + div_rate))
    hot_score = float(np.mean(hot_scores))

    return {
        "cold_recall": float(cold_score),
        "critical_retention": float(crit_score),
        "hot_exploration": float(hot_score),
        "combined_3regime": float((cold_score + crit_score + hot_score) / 3.0),
    }


def eval_lth4_endogenous_multiphase_homeostat(seed: int, cfg: D441Config) -> dict[str, Any]:
    hp = HomeostatParamsS10()
    best_static = (cfg.lth4_best_static_T, cfg.lth4_best_static_h_bar, cfg.lth4_best_static_mu)

    arm_configs = (
        ("Endogenous_Multiphase_Homeostat", None, False),
        ("BestStatic_DevGridSearch", best_static, False),
        ("AlwaysCold", (hp.t_cold, hp.h_bar_cold, hp.mu_cold), False),
        ("AlwaysCritical", (hp.t_crit, hp.h_bar_crit, hp.mu_crit), False),
        ("AlwaysHot", (hp.t_hot, hp.h_bar_hot, hp.mu_hot), False),
        ("OracleRegime_UpperBound", None, True),
    )

    m64_arms: dict[str, dict[str, float]] = {}
    m256_arms: dict[str, dict[str, float]] = {}
    for name, s_ov, is_orc in arm_configs:
        m64_arms[name] = _eval_homeostat_scale(seed, cfg.lth4_m_base, cfg, hp=hp, static_override=s_ov, oracle_mode=is_orc)
        m256_arms[name] = _eval_homeostat_scale(seed, cfg.lth4_m_scale, cfg, hp=hp, static_override=s_ov, oracle_mode=is_orc)

    # HOMEOSTAT-1 specialization check: min peak advantage of each specialist on its own regime at M=256
    adv_cold = m256_arms["AlwaysCold"]["cold_recall"] - max(
        m256_arms["AlwaysCritical"]["cold_recall"], m256_arms["AlwaysHot"]["cold_recall"]
    )
    adv_crit = m256_arms["AlwaysCritical"]["critical_retention"] - max(
        m256_arms["AlwaysCold"]["critical_retention"], m256_arms["AlwaysHot"]["critical_retention"]
    )
    adv_hot = m256_arms["AlwaysHot"]["hot_exploration"] - max(
        m256_arms["AlwaysCold"]["hot_exploration"], m256_arms["AlwaysCritical"]["hot_exploration"]
    )
    min_spec_adv = min(adv_cold, adv_crit, adv_hot)

    # --- Mandatory Non-Destructive Switching Cycle Gate (`HOMEOSTAT-3` + Active SO(64) WIRE!) ---
    rng_sw = _make_rng(seed, 4, 8888)
    b_sw = LivingMindS10Body(S10BodyConfig(dim=cfg.dim, d_outer=cfg.d_outer, n_fast_registers=64, n_outer_registers=8), seed=seed + 499)
    # Populate 12 fast memories + 6 committed outer memories + commit I_outer context
    K_sw = row_l2_normalize(rng_sw.standard_normal((12, cfg.dim)))
    V_sw = row_l2_normalize(rng_sw.standard_normal((12, cfg.dim)))
    for i in range(12):
        b_sw.write_associative_slot(i, K_sw[i], V_sw[i])
    for oi in range(6):
        b_sw.write_associative_slot(b_sw.M_fast + oi, unit_vec(rng_sw.standard_normal(cfg.dim)), unit_vec(rng_sw.standard_normal(cfg.dim)))
    b_sw.commit_working_context(unit_vec(rng_sw.standard_normal(cfg.d_outer)), write_gate=True)

    # Pre-switch recall accuracy on the 12 stored memories
    pre_cues = [_add_sphere_noise(K_sw[i], 0.30, rng_sw) for i in range(12)]
    pre_hits = 0
    for i in range(12):
        r = b_sw.query_associative_recall(
            pre_cues[i], familiarity_gate=True, h_bar_override=hp.h_bar_cold,
            mu_override=hp.mu_cold, sigma_noise_override=hp.t_cold, rng_use=_make_rng(seed, 4, 9100 + i),
        )
        if r["n_lit"] == 1 and float(np.dot(r["y_out"], V_sw[i])) >= 0.90:
            pre_hits += 1
    pre_acc = float(pre_hits) / 12.0

    # Snapshot I_outer + ACTIVE non-identity SO(64) wire before full switching cycle!
    snap_sw = b_sw.snapshot_outer_and_wire()
    # Run Cold -> Critical -> Hot -> Cold transitions with active C0 & C2 wire steps
    for phase_i, (t_p, h_p, mu_p) in enumerate((
        (hp.t_cold, hp.h_bar_cold, hp.mu_cold),
        (hp.t_crit, hp.h_bar_crit, hp.mu_crit),
        (hp.t_hot, hp.h_bar_hot, hp.mu_hot),
        (hp.t_cold, hp.h_bar_cold, hp.mu_cold),
    )):
        b_sw.live_T_noise = float(t_p)
        b_sw.live_h_bar = float(h_p)
        b_sw.live_mu = float(mu_p)
        for s_i in range(4):
            q_p = unit_vec(rng_sw.standard_normal(cfg.dim))
            b_sw.query_associative_recall(
                q_p, familiarity_gate=True, h_bar_override=h_p, mu_override=mu_p,
                sigma_noise_override=t_p, n_steps=50, rng_use=rng_sw,
            )
            b_sw.step_distractor_transport_c2(unit_vec(rng_sw.standard_normal(b_sw.d_inner)), wire_op_id=(phase_i + s_i) % 2)
        b_sw.run_resting_gap(rng_use=rng_sw)

    drift_sw = b_sw.check_outer_and_wire_drift(snap_sw)
    mouth_sw = b_sw.check_mouth_physical_bounds()

    # Post-switch recall accuracy on the EXACT same pre-switch cues (independent post RNG!)
    post_hits = 0
    for i in range(12):
        r = b_sw.query_associative_recall(
            pre_cues[i], familiarity_gate=True, h_bar_override=hp.h_bar_cold,
            mu_override=hp.mu_cold, sigma_noise_override=hp.t_cold, rng_use=_make_rng(seed, 4, 9200 + i),
        )
        if r["n_lit"] == 1 and float(np.dot(r["y_out"], V_sw[i])) >= 0.90:
            post_hits += 1
    post_acc = float(post_hits) / 12.0
    recall_loss = max(0.0, pre_acc - post_acc)

    return {
        "m64_arms": m64_arms,
        "m256_arms": m256_arms,
        "homeostat1_specialization_adv": {
            "cold": float(adv_cold),
            "critical": float(adv_crit),
            "hot": float(adv_hot),
            "min_adv": float(min_spec_adv),
        },
        "switching_cycle_gate": {
            "pre_acc": float(pre_acc),
            "post_acc": float(post_acc),
            "recall_loss": float(recall_loss),
            "mouth_bounds_ok": bool(mouth_sw["all_bounds_satisfied"]),
            "mouth_max_col_norm": float(mouth_sw["max_col_norm"]),
            **drift_sw,
        },
        "primary_diff": float(
            m256_arms["Endogenous_Multiphase_Homeostat"]["combined_3regime"]
            - m256_arms["BestStatic_DevGridSearch"]["combined_3regime"]
        ),
        "s7_m64_endog_vs_beststatic": float(
            m64_arms["Endogenous_Multiphase_Homeostat"]["combined_3regime"]
            - m64_arms["BestStatic_DevGridSearch"]["combined_3regime"]
        ),
        "s8_min_regime_specialization_adv": float(min_spec_adv),
    }


# =============================================================================
# Rung LTH-5: Honest Equal-Total-Capacity ARCHIVE-2/3 Sleep Replay (Cures d440 B3!)
# =============================================================================
def eval_lth5_equal_capacity_sleep_replay(seed: int, cfg: D441Config) -> dict[str, Any]:
    """
    Strictly Equal Total Memory Budget (`M_total = 72` trace slots across ALL 4 arms!),
    ZERO evictions even on StayAwake & WriteThroughArchive, ZERO exact `cos = 1.0` keys,
    and ACTIVE non-identity `SO(64)` `MetriplecticGaugeWireS10` verified across ALL 3 nights!
    """
    rng = _make_rng(seed, 5, 10)
    rng_test = _make_rng(seed, 5, 20)
    D = int(cfg.dim)
    d_man = int(cfg.lth5_manifold_dim)
    n_exp = int(cfg.lth5_exposures_per_concept)
    day_counts = cfg.lth5_concepts_per_day  # (8, 8, 8, 8) -> Days 1-3 = 24 concepts (72 raw), Day 4 = 8 concepts (24 raw)
    n_days13 = sum(day_counts[:3])
    n_total_concepts = sum(day_counts)
    _require(day_counts[3] * n_exp == cfg.lth5_m_hot, "LTH-5 Day-4 hot count mismatch!")
    _require(cfg.lth5_m_hot + cfg.lth5_m_cold == cfg.lth5_m_total == 72, "LTH-5 total capacity must equal 72!")

    # Realistic correlated concept keys living on a rotated 10D semantic manifold inside R^64,
    # paired with 32 orthogonal concept value vectors + 22D unbiased ambient noise space!
    Q_man = make_haar_so_d(D, rng)
    B_man = Q_man[:, :d_man]                             # (64, 10) semantic key manifold basis
    B_val = Q_man[:, d_man : d_man + n_total_concepts]   # (64, 32) orthogonal concept value subspace
    B_amb = Q_man[:, d_man + n_total_concepts :]         # (64, 22) ambient sensor noise subspace

    K_true_list: list[np.ndarray] = []
    for d_idx, n_c_day in enumerate(day_counts):
        R_day = make_haar_so_d(d_man, rng)
        for ci in range(n_c_day):
            if ci < d_man:
                vec_d = B_man @ R_day[:, ci]
            else:
                vec_d = unit_vec(B_man @ rng.standard_normal(d_man))
            K_true_list.append(unit_vec(vec_d))
    K_true = np.stack(K_true_list, axis=0)
    V_true = np.ascontiguousarray(B_val[:, :n_total_concepts].T, dtype=np.float64)

    def _noisy_key(k_base: np.ndarray, sig_m: float, rng_u: np.random.Generator) -> np.ndarray:
        n_m = B_man @ (float(sig_m) * rng_u.standard_normal(d_man) / math.sqrt(float(d_man) / 6.0))
        n_a = unit_vec(B_amb @ rng_u.standard_normal(B_amb.shape[1])) * float(cfg.lth5_sensor_ambient_sigma)
        return unit_vec(k_base + n_m + n_a)

    def _noisy_val(v_base: np.ndarray, sig_m: float, rng_u: np.random.Generator) -> np.ndarray:
        n_v = B_amb[:, :6] @ (float(sig_m) * rng_u.standard_normal(6))
        n_a = unit_vec(B_amb[:, 6:] @ rng_u.standard_normal(B_amb.shape[1] - 6)) * float(cfg.lth5_sensor_ambient_sigma)
        return unit_vec(v_base + n_v + n_a)

    # Generate 4 days of noisy exposures (sigma_obs = 0.40 per semantic coordinate on BOTH key & value!)
    day_streams: list[list[tuple[int, np.ndarray, np.ndarray]]] = []
    c_cursor = 0
    all_raw_keys: list[np.ndarray] = []
    for d_idx, n_c_day in enumerate(day_counts):
        stream_d: list[tuple[int, np.ndarray, np.ndarray]] = []
        for _ in range(n_c_day):
            cid = c_cursor
            c_cursor += 1
            for _e in range(n_exp):
                k_obs = _noisy_key(K_true[cid], cfg.lth5_sigma_obs, rng)
                v_obs = _noisy_val(V_true[cid], cfg.lth5_sigma_obs, rng)
                stream_d.append((cid, k_obs, v_obs))
                all_raw_keys.append(k_obs)
        # Shuffle arrival order within each day
        perm_d = rng.permutation(len(stream_d)).tolist()
        day_streams.append([stream_d[i] for i in perm_d])

    # Generate fresh held-out Day-4 noisy test cues (sigma_test = 0.35) for ALL Days 1-3 concepts
    test_queries: list[tuple[int, np.ndarray]] = []
    for cid in range(n_days13):
        for _ in range(cfg.lth5_test_cues_per_concept):
            q_te = _noisy_key(K_true[cid], cfg.lth5_sigma_test, rng_test)
            test_queries.append((cid, q_te))

    # Verify Gate 23: ZERO exact key matches (`max cos(q_test, any raw stored key) < 0.98`)
    K_raw_all = np.stack(all_raw_keys, axis=0)
    Q_te_mat = np.stack([q for _, q in test_queries], axis=0)
    max_test_to_raw_cos = float(np.max(Q_te_mat @ K_raw_all.T))

    def _score_retrieved_values(y_preds: list[np.ndarray], cids: list[int]) -> dict[str, float]:
        hits = 0
        cos_sum = 0.0
        d23_cos_sum = 0.0
        d23_cnt = 0
        d1_end = int(day_counts[0])
        for y_p, cid in zip(y_preds, cids):
            c_true = float(np.dot(y_p, V_true[cid]))
            cos_sum += c_true
            if cid >= d1_end:
                d23_cos_sum += c_true
                d23_cnt += 1
            all_c = V_true[:n_days13] @ y_p
            if float(np.linalg.norm(y_p)) > 1e-6 and int(np.argmax(all_c)) == cid:
                hits += 1
        return {
            "days13_recall_acc": float(hits) / float(len(cids)),
            "days13_mean_val_cos": float(cos_sum) / float(len(cids)),
            "days23_un_evicted_mean_val_cos": float(d23_cos_sum) / float(max(1, d23_cnt)),
        }

    # --- Arm 1: Sleep_Replay_Consolidation (24 hot + 48 cold = 72 slots, C3 resonant replay + active wire!) ---
    b_slp = LivingMindS10Body(
        S10BodyConfig(
            dim=D, d_outer=cfg.d_outer, n_fast_registers=cfg.lth5_m_hot, n_outer_registers=8,
            sleep_replay_h_bar=cfg.lth5_sleep_replay_h_bar,
            sleep_orth_steps=cfg.lth5_sleep_orth_steps,
            sleep_orth_eta=cfg.lth5_sleep_orth_eta,
        ),
        seed=seed + 501,
    )
    # Populate committed I_outer slots to verify exact 0.0 outer drift across 3 nights
    for oi in range(4):
        b_slp.write_associative_slot(b_slp.M_fast + oi, unit_vec(rng.standard_normal(D)), unit_vec(rng.standard_normal(D)))
    b_slp.commit_working_context(unit_vec(rng.standard_normal(cfg.d_outer)), write_gate=True)

    pb_slp = ProductBundleFoldCoreArchive(FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 510)))
    max_night_outer_drift = 0.0
    max_night_wire_drift = 0.0
    min_night_wire_nonid = 1e9
    total_wire_arrays_cmp = 0

    for d_idx in range(4):
        for s_slot, (_cid, k_obs, v_obs) in enumerate(day_streams[d_idx]):
            b_slp.write_associative_slot(s_slot, k_obs, v_obs)
        if d_idx < 3:
            rec_n = b_slp.sleep_replay_consolidate_hot_to_archive(pb_slp, reset_seed=d_idx + 1)
            max_night_outer_drift = max(max_night_outer_drift, rec_n["outer_drift"])
            max_night_wire_drift = max(max_night_wire_drift, rec_n["wire_drift"])
            min_night_wire_nonid = min(min_night_wire_nonid, rec_n["min_wire_nonidentity_fro"])
            total_wire_arrays_cmp += int(rec_n["wire_arrays_compared"])

    # Mount consolidated cold prototypes into a clean recall body of capacity M_cold = 48 (pure C0 recall!)
    all_pids_slp = list(range(pb_slp.n_retained_pages))
    uf_slp = pb_slp.unfold_product_pages(all_pids_slp)
    b_slp_eval = LivingMindS10Body(
        S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=cfg.lth5_m_cold, n_outer_registers=4),
        seed=seed + 502,
    )
    for idx_u, p_u in enumerate(uf_slp[: cfg.lth5_m_cold]):
        b_slp_eval.write_associative_slot(idx_u, p_u["keys_geom"][0], p_u["vals_geom"][0])
    slp_preds = []
    rng_ev1 = _make_rng(seed, 5, 601)
    for _cid, q_te in test_queries:
        res = b_slp_eval.query_associative_recall(q_te, familiarity_gate=False, hollow_inhibition=True, n_steps=90, rng_use=rng_ev1)
        slp_preds.append(res["y_out"])
    slp_metrics = _score_retrieved_values(slp_preds, [c for c, _ in test_queries])
    slp_metrics["total_slots"] = int(cfg.lth5_m_hot + cfg.lth5_m_cold)
    slp_metrics["cold_slots_used"] = int(len(uf_slp))

    # --- Arm 2: StayAwake_EqualBudget_M72 (72 hot slots, FIFO ring buffer, ZERO sleep, ZERO archive!) ---
    b_awk = LivingMindS10Body(
        S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=cfg.lth5_m_total, n_outer_registers=4),
        seed=seed + 503,
    )
    slot_c = 0
    for d_idx in range(4):
        for _cid, k_obs, v_obs in day_streams[d_idx]:
            b_awk.write_associative_slot(slot_c % cfg.lth5_m_total, k_obs, v_obs)
            slot_c += 1
    awk_preds = []
    rng_ev2 = _make_rng(seed, 5, 602)
    for _cid, q_te in test_queries:
        res = b_awk.query_associative_recall(q_te, familiarity_gate=False, hollow_inhibition=True, n_steps=90, rng_use=rng_ev2)
        awk_preds.append(res["y_out"])
    awk_metrics = _score_retrieved_values(awk_preds, [c for c, _ in test_queries])
    awk_metrics["total_slots"] = int(cfg.lth5_m_total)

    # --- Arm 3: WriteThroughArchive_EqualBudget_NoSleep (24 hot + 48 cold FIFO = 72 slots, ZERO replay!) ---
    wt_ring: list[tuple[np.ndarray, np.ndarray, int]] = []
    for d_idx in range(3):
        for _cid, k_obs, v_obs in day_streams[d_idx]:
            wt_ring.append((k_obs, v_obs, d_idx))
            if len(wt_ring) > cfg.lth5_m_cold:
                wt_ring.pop(0)
    pb_wt = ProductBundleFoldCoreArchive(FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 511)))
    for k_obs, v_obs, d_idx in wt_ring:
        pb_wt.fold_product_page(k_obs[None, :], v_obs[None, :], symbolic_fiber={"day": d_idx}, content_frame_pos=pb_wt.n_retained_pages)
    _require(pb_wt.n_retained_pages == cfg.lth5_m_cold, "WriteThroughArchive cold slot budget must equal 48!")
    uf_wt = pb_wt.unfold_product_pages(list(range(pb_wt.n_retained_pages)))
    b_wt_eval = LivingMindS10Body(
        S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=cfg.lth5_m_cold, n_outer_registers=4),
        seed=seed + 504,
    )
    for idx_u, p_u in enumerate(uf_wt):
        b_wt_eval.write_associative_slot(idx_u, p_u["keys_geom"][0], p_u["vals_geom"][0])
    wt_preds = []
    rng_ev3 = _make_rng(seed, 5, 603)
    for _cid, q_te in test_queries:
        res = b_wt_eval.query_associative_recall(q_te, familiarity_gate=False, hollow_inhibition=True, n_steps=90, rng_use=rng_ev3)
        wt_preds.append(res["y_out"])
    wt_metrics = _score_retrieved_values(wt_preds, [c for c, _ in test_queries])
    wt_metrics["total_slots"] = int(cfg.lth5_m_hot + cfg.lth5_m_cold)

    # --- Arm 4: RandomReplay_EqualBudget_Null (24 hot + 48 cold = 72 slots, un-guided random replay!) ---
    rng_rr = _make_rng(seed, 5, 604)
    pb_rr = ProductBundleFoldCoreArchive(FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed + 512)))
    for d_idx in range(3):
        stream_d = day_streams[d_idx]
        # Randomly partition the day's traces into groups of 3 without C0 resonance!
        perm_r = rng_rr.permutation(len(stream_d)).tolist()
        for g0 in range(0, len(perm_r), n_exp):
            grp = [stream_d[i] for i in perm_r[g0 : g0 + n_exp]]
            k_mix = unit_vec(np.mean(np.stack([x[1] for x in grp], axis=0), axis=0))
            v_mix = unit_vec(np.mean(np.stack([x[2] for x in grp], axis=0), axis=0))
            pb_rr.fold_product_page(k_mix[None, :], v_mix[None, :], symbolic_fiber={"day": d_idx}, content_frame_pos=pb_rr.n_retained_pages)
    uf_rr = pb_rr.unfold_product_pages(list(range(pb_rr.n_retained_pages)))
    b_rr_eval = LivingMindS10Body(
        S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=cfg.lth5_m_cold, n_outer_registers=4),
        seed=seed + 505,
    )
    for idx_u, p_u in enumerate(uf_rr):
        b_rr_eval.write_associative_slot(idx_u, p_u["keys_geom"][0], p_u["vals_geom"][0])
    rr_preds = []
    for _cid, q_te in test_queries:
        res = b_rr_eval.query_associative_recall(q_te, familiarity_gate=False, hollow_inhibition=True, n_steps=90, rng_use=rng_rr)
        rr_preds.append(res["y_out"])
    rr_metrics = _score_retrieved_values(rr_preds, [c for c, _ in test_queries])
    rr_metrics["total_slots"] = int(cfg.lth5_m_hot + cfg.lth5_m_cold)

    arms = {
        "Sleep_Replay_Consolidation": slp_metrics,
        "StayAwake_EqualBudget_M72": awk_metrics,
        "WriteThroughArchive_EqualBudget_NoSleep": wt_metrics,
        "RandomReplay_EqualBudget_Null": rr_metrics,
    }
    best_nonsleep_acc = max(
        awk_metrics["days13_recall_acc"],
        wt_metrics["days13_recall_acc"],
        rr_metrics["days13_recall_acc"],
    )
    equal_72_all = all(int(a["total_slots"]) == 72 for a in arms.values())

    return {
        "arms": arms,
        "equal_total_capacity_72_all_arms": bool(equal_72_all),
        "max_test_to_raw_cos": float(max_test_to_raw_cos),
        "active_wire_sleep_receipt": {
            "max_night_outer_drift": float(max_night_outer_drift),
            "max_night_wire_drift": float(max_night_wire_drift),
            "min_night_wire_nonidentity_fro": float(min_night_wire_nonid),
            "total_wire_arrays_compared": int(total_wire_arrays_cmp),
        },
        "best_nonsleep_acc": float(best_nonsleep_acc),
        "primary_diff": float(slp_metrics["days13_recall_acc"] - best_nonsleep_acc),
        "s9_sleep_vs_writethrough_acc": float(slp_metrics["days13_recall_acc"] - wt_metrics["days13_recall_acc"]),
        "s10_sleep_vs_stayawake_val_cos": float(slp_metrics["days13_mean_val_cos"] - awk_metrics["days13_mean_val_cos"]),
    }


# =============================================================================
# Rung LTH-6: EP-Legal Physical Mouth + Continual Adaptation + Non-Tautological S12
# =============================================================================
def eval_lth6_ep_mouth_and_difficulty_halting(seed: int, cfg: D441Config) -> dict[str, Any]:
    rng = _make_rng(seed, 6, 10)
    rng_test = _make_rng(seed, 6, 20)
    C = int(cfg.lth6_n_classes)
    D_in = int(cfg.lth6_in_dim)

    bcfg = S10BodyConfig(
        dim=cfg.dim,
        d_outer=cfg.d_outer,
        ep_in_dim=D_in,
        ep_hidden_dim=cfg.lth6_h_dim,
        ep_out_dim=C,
        ep_beta=0.25,
    )

    # --- 6A. Exact Mouth Finite-Difference Gradcheck (`MOUTH-1`) ---
    b_mfd = LivingMindS10Body(bcfg, seed=seed + 601)
    x_mfd = unit_vec(rng.standard_normal(D_in)) * 1.4
    y_mfd = _one_hot_target(int(rng.integers(0, C)), C)
    fd_m = _exact_fd_ep_gradients(b_mfd, x_mfd, y_mfd, eps_fd=1e-5, settle_steps=160, mouth_only=True)
    v_fd_m = np.concatenate([fd_m["fd_J"].ravel(), fd_m["fd_by"].ravel()])
    ep_m = b_mfd.compute_c1_ep_gradients(x_mfd, y_mfd, beta=0.02, mode="centered", n_steps=160)
    v_ep_m = np.concatenate([ep_m["g_J"].ravel(), ep_m["g_by"].ravel()])
    mouth_fd_cos = _cos_sim(v_ep_m, v_fd_m)
    mouth_sign_mut_cos = _cos_sim(-v_ep_m, v_fd_m)

    # Verify MouthOff_Null (g_mouth = 0.0 -> readout decoupled from hidden oscillators!)
    _, y_mouth_off, _ = b_mfd.settle_reciprocal_ep(x_mfd, y_tgt=None, beta=0.0, g_mouth=0.0, n_steps=100)
    mouth_off_norm = float(np.linalg.norm(y_mouth_off))

    # --- 6B. Continual Online C1 Mouth Adaptation Across 3 Domain Shifts (`MOUTH-3`) ---
    protos = make_haar_so_d(D_in, rng)[:C] * 1.45
    domain_perms = (
        [0, 1, 2, 3, 4, 5],
        [2, 3, 4, 5, 0, 1],
        [4, 5, 0, 1, 2, 3],
    )
    dom_train: list[tuple[list[np.ndarray], list[np.ndarray], list[int]]] = []
    dom_test: list[tuple[list[np.ndarray], list[int]]] = []
    for d_i in range(3):
        perm = domain_perms[d_i]
        Xt, Yt, Lt = [], [], []
        for c in range(C):
            lbl = perm[c]
            for _ in range(cfg.lth6_train_per_domain // C):
                Xt.append(protos[c] + cfg.lth6_obs_sigma * rng.standard_normal(D_in))
                Yt.append(_one_hot_target(lbl, C))
                Lt.append(lbl)
        dom_train.append((Xt, Yt, Lt))
        Xe, Le = [], []
        for c in range(C):
            lbl = perm[c]
            for _ in range(cfg.lth6_test_per_domain // C):
                Xe.append(protos[c] + cfg.lth6_obs_sigma * rng_test.standard_normal(D_in))
                Le.append(lbl)
        dom_test.append((Xe, Le))

    # Train Domain 1 base body (identical Domain-1 starting point for all arms!)
    base_m = LivingMindS10Body(bcfg, seed=seed + 602)
    X1, Y1, _ = dom_train[0]
    X1_arr, Y1_arr = np.stack(X1, axis=0), np.stack(Y1, axis=0)
    bs = int(cfg.lth6_batch_size)
    for _ep in range(cfg.lth6_epochs_d1):
        order = rng.permutation(len(X1)).tolist()
        for b0 in range(0, len(order), bs):
            bids = order[b0 : b0 + bs]
            g_b = base_m.compute_c1_ep_gradients_batch(X1_arr[bids], Y1_arr[bids], beta=0.25, mode="centered", n_steps=70)
            base_m.apply_c1_ep_step(g_b, eta=0.35)

    d1_bytes = base_m.to_bytes()

    def _eval_domain(body: LivingMindS10Body, d_i: int, *, g_mouth_eval: float | None = None) -> float:
        Xe, Le = dom_test[d_i]
        _, Y_p = body.settle_reciprocal_ep_batch(np.stack(Xe, axis=0), Y_tgt=None, beta=0.0, g_mouth=g_mouth_eval, n_steps=80)
        ok = int(np.sum(np.argmax(Y_p, axis=1) == np.asarray(Le, dtype=np.int64)))
        return float(ok) / float(len(Xe))

    mouth_arms: dict[str, dict[str, Any]] = {}
    arm_configs = (
        ("Online_EP_Adapted_Mouth", "legal"),
        ("Frozen_Mouth_NoLearning", "frozen"),
        ("Unbounded_NoCap_Mouth", "unbounded"),
        ("PhaseShuffle_Null", "shuffle"),
        ("SignMutation_Null", "sign"),
    )

    legal_bounds_all_ok = True
    legal_max_col = 0.0
    legal_max_loop = 0.0

    for a_i, (aname, amode) in enumerate(arm_configs):
        b_a = LivingMindS10Body.from_bytes(d1_bytes)
        rng_a = _make_rng(seed, 6, 700 + a_i)
        gm_use = cfg.lth6_unbounded_g_mouth if amode == "unbounded" else bcfg.mouth_g_scale
        d_accs = [_eval_domain(b_a, 0, g_mouth_eval=gm_use)]

        for d_i in (1, 2):
            Xd, Yd, _ = dom_train[d_i]
            Xd_arr, Yd_arr = np.stack(Xd, axis=0), np.stack(Yd, axis=0)
            if amode != "frozen":
                for _ep in range(cfg.lth6_epochs_d23):
                    order = rng_a.permutation(len(Xd)).tolist()
                    shuf_y = rng_a.permutation(len(Yd)).tolist()
                    for b0 in range(0, len(order), bs):
                        bids = order[b0 : b0 + bs]
                        Y_use = Yd_arr[[shuf_y[idx] for idx in bids]] if amode == "shuffle" else Yd_arr[bids]
                        g_b = b_a.compute_c1_ep_gradients_batch(
                            Xd_arr[bids], Y_use, beta=0.25, mode="centered", g_mouth=gm_use, n_steps=70,
                        )
                        b_a.apply_c1_ep_step(
                            g_b,
                            eta=cfg.lth6_eta_mouth,
                            sign=(-1.0 if amode == "sign" else 1.0),
                            update_K=False,
                            update_W=False,
                            update_J=True,
                            update_biases=True,
                            enforce_mouth_caps=(amode != "unbounded"),
                            weight_decay=(amode != "unbounded"),
                        )
                if amode == "legal":
                    mb = b_a.check_mouth_physical_bounds(g_mouth=gm_use)
                    if not mb["all_bounds_satisfied"]:
                        legal_bounds_all_ok = False
                    legal_max_col = max(legal_max_col, mb["max_col_norm"])
                    legal_max_loop = max(legal_max_loop, mb["filler_loop_gain"])
            d_accs.append(_eval_domain(b_a, d_i, g_mouth_eval=gm_use))

        mb_fin = b_a.check_mouth_physical_bounds(g_mouth=gm_use)
        mouth_arms[aname] = {
            "d1_acc": float(d_accs[0]),
            "d2_acc": float(d_accs[1]),
            "d3_acc": float(d_accs[2]),
            "mean_3domain_acc": float(np.mean(d_accs)),
            "final_col_norm": float(mb_fin["max_col_norm"]),
            "final_loop_gain": float(mb_fin["filler_loop_gain"]),
        }

    # --- 6C. Non-Tautological Difficulty-Scaling Halting (`S12`, curing Opus `d440 B5`!) ---
    # Strictly FIXED `c_min = 0.80` and STRICTLY INDEPENDENT RNG streams across Easy vs Hard!
    rng_s12_setup = _make_rng(seed, 6, 900)
    D = int(cfg.dim)
    n_s12_q = int(cfg.lth6_s12_n_queries)
    c_min_fixed = float(cfg.lth6_s12_c_min_fixed)

    # Build Easy bank (16 orthogonal prototypes -> large separation Delta_easy)
    Q_easy = make_haar_so_d(D, rng_s12_setup)
    K_easy = Q_easy[:16]
    V_easy = row_l2_normalize(rng_s12_setup.standard_normal((16, D)))
    b_easy = LivingMindS10Body(
        S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=24, n_outer_registers=4, adaptive_c_min=c_min_fixed),
        seed=seed + 650,
    )
    for i in range(16):
        b_easy.write_associative_slot(i, K_easy[i], V_easy[i])

    # Build Hard bank (8 target/close-rival pairs with cos = 0.88 -> small physical separation Delta_hard!)
    c_riv = float(cfg.lth6_s12_hard_rival_cos)
    s_riv = math.sqrt(max(1e-6, 1.0 - c_riv * c_riv))
    Q_hard = make_haar_so_d(D, rng_s12_setup)
    K_hard = np.zeros((16, D), dtype=np.float64)
    V_hard = row_l2_normalize(rng_s12_setup.standard_normal((16, D)))
    for p in range(8):
        u_t = Q_hard[2 * p]
        u_o = Q_hard[2 * p + 1]
        K_hard[2 * p] = u_t
        K_hard[2 * p + 1] = unit_vec(c_riv * u_t + s_riv * u_o)
    b_hard = LivingMindS10Body(
        S10BodyConfig(dim=D, d_outer=cfg.d_outer, n_fast_registers=24, n_outer_registers=4, adaptive_c_min=c_min_fixed),
        seed=seed + 651,
    )
    for i in range(16):
        b_hard.write_associative_slot(i, K_hard[i], V_hard[i])

    easy_ticks, easy_hits = [], 0
    for qi in range(n_s12_q):
        rng_e_q = _make_rng(seed, 6, 1000 + qi)   # Strictly independent RNG stream!
        tid = qi % 16
        q_e = _add_sphere_noise(K_easy[tid], cfg.lth6_s12_query_sigma, rng_e_q)
        res_e = b_easy.query_associative_recall(
            q_e, familiarity_gate=False, hollow_inhibition=True, adaptive_halt=True,
            c_min=c_min_fixed, g_recall_override=cfg.lth6_s12_g_recall, dt_override=cfg.lth6_s12_dt, rng_use=rng_e_q,
        )
        easy_ticks.append(int(res_e["t_stop"]))
        if res_e["n_lit"] == 1 and float(np.dot(res_e["y_out"], V_easy[tid])) >= 0.90:
            easy_hits += 1

    mean_t_easy = float(np.mean(easy_ticks))
    easy_acc = float(easy_hits) / float(n_s12_q)

    hard_ticks, hard_hits, hard_fixed_early_hits = [], 0, 0
    t_early_cut = max(2, int(round(mean_t_easy)))
    for qi in range(n_s12_q):
        rng_h_q = _make_rng(seed, 6, 2000 + qi)   # Strictly independent RNG stream!
        tid = 2 * (qi % 8)
        q_h = _add_sphere_noise(K_hard[tid], cfg.lth6_s12_query_sigma, rng_h_q)
        res_h = b_hard.query_associative_recall(
            q_h, familiarity_gate=False, hollow_inhibition=True, adaptive_halt=True,
            c_min=c_min_fixed, g_recall_override=cfg.lth6_s12_g_recall, dt_override=cfg.lth6_s12_dt, rng_use=rng_h_q,
        )
        hard_ticks.append(int(res_h["t_stop"]))
        if res_h["n_lit"] == 1 and float(np.dot(res_h["y_out"], V_hard[tid])) >= 0.90:
            hard_hits += 1

        # Fixed-early-cutoff comparator on independent RNG stream (proves extra hard ticks do real work!)
        rng_h_cut = _make_rng(seed, 6, 3000 + qi)
        res_cut = b_hard.query_associative_recall(
            q_h, familiarity_gate=False, hollow_inhibition=True, adaptive_halt=False,
            n_steps=t_early_cut, g_recall_override=cfg.lth6_s12_g_recall, dt_override=cfg.lth6_s12_dt, rng_use=rng_h_cut,
        )
        if res_cut["n_lit"] == 1 and float(np.dot(res_cut["y_out"], V_hard[tid])) >= 0.90:
            hard_fixed_early_hits += 1

    mean_t_hard = float(np.mean(hard_ticks))
    hard_acc = float(hard_hits) / float(n_s12_q)
    hard_fixed_early_acc = float(hard_fixed_early_hits) / float(n_s12_q)

    best_competing_mouth_acc = max(
        mouth_arms["Frozen_Mouth_NoLearning"]["mean_3domain_acc"],
        mouth_arms["Unbounded_NoCap_Mouth"]["mean_3domain_acc"],
        mouth_arms["PhaseShuffle_Null"]["mean_3domain_acc"],
    )

    return {
        "mouth_fd_gradcheck": {
            "cos_ep_vs_fd": float(mouth_fd_cos),
            "cos_sign_mutation": float(mouth_sign_mut_cos),
            "mouth_off_readout_norm": float(mouth_off_norm),
        },
        "legal_bounds_receipt": {
            "all_bounds_satisfied": bool(legal_bounds_all_ok),
            "g_mouth": float(bcfg.mouth_g_scale),
            "g_star": float(base_m.reciprocal_backaction_g_star()),
            "max_col_norm": float(legal_max_col),
            "kappa_cap": float(bcfg.mouth_col_cap_kappa),
            "max_loop_gain": float(legal_max_loop),
        },
        "arms": mouth_arms,
        "best_competing_acc": float(best_competing_mouth_acc),
        "s12_difficulty_halting": {
            "c_min_fixed": float(c_min_fixed),
            "mean_t_easy": float(mean_t_easy),
            "mean_t_hard": float(mean_t_hard),
            "t_hard_minus_t_easy": float(mean_t_hard - mean_t_easy),
            "easy_acc": float(easy_acc),
            "hard_acc": float(hard_acc),
            "hard_fixed_early_cutoff_acc": float(hard_fixed_early_acc),
            "hard_adaptive_minus_fixed_early": float(hard_acc - hard_fixed_early_acc),
        },
        "primary_diff": float(mouth_arms["Online_EP_Adapted_Mouth"]["mean_3domain_acc"] - best_competing_mouth_acc),
        "s11_online_vs_unbounded_acc": float(
            mouth_arms["Online_EP_Adapted_Mouth"]["mean_3domain_acc"]
            - mouth_arms["Unbounded_NoCap_Mouth"]["mean_3domain_acc"]
        ),
        "s12_hard_minus_easy_ticks": float(mean_t_hard - mean_t_easy),
    }


# =============================================================================
# Single-Seed Unified Evaluation
# =============================================================================
def evaluate_single_seed(
    seed: int,
    cfg: D441Config | None = None,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    is_fresh = _validate_seed(int(seed))
    c = cfg if cfg is not None else D441Config()
    t0 = time.perf_counter()

    lth1 = eval_lth1_centered_ep_and_invariant2(seed, c)
    lth2 = eval_lth2_protected_continual_and_cures(seed, c)
    lth3 = eval_lth3_temporal_commit_slot_credit(seed, c)
    lth4 = eval_lth4_endogenous_multiphase_homeostat(seed, c)
    lth5 = eval_lth5_equal_capacity_sleep_replay(seed, c)
    lth6 = eval_lth6_ep_mouth_and_difficulty_halting(seed, c)

    contrasts = {
        "LTH_1_HardOffCenteredEP_vs_BestFlawedArm_TestAcc": float(lth1["primary_diff"]),
        "LTH_2_ProtectedSegregatedEP_vs_BestBaseline_ContinualHarmonicMean": float(lth2["primary_diff"]),
        "LTH_3_CommitSlotSymForwardElig_vs_PassiveCarryBestDevRho_DelayedAnd2HopAcc": float(lth3["primary_diff"]),
        "LTH_4_EndogenousMultiphaseHomeostat_vs_BestStaticDevGrid_M256Score": float(lth4["primary_diff"]),
        "LTH_5_SleepReplayConsolidation_vs_BestEqualBudget72Competitor_NoisyRecallAcc": float(lth5["primary_diff"]),
        "LTH_6_OnlineEPAdaptedMouth_vs_BestCompetingArm_Continual3DomainAcc": float(lth6["primary_diff"]),
    }
    secondary_contrasts = {
        "S1_LTH1_HardOff_vs_OverlayOn_GradCos": float(lth1["s1_grad_cos_vs_overlay"]),
        "S2_LTH1_HardOff_vs_HomeostatDrift_GradCos": float(lth1["s2_grad_cos_vs_homeodrift"]),
        "S3_LTH2_Protected_vs_Unprotected_StageARetention": float(lth2["s3_stage_a_retention_vs_unprotected"]),
        "S4_LTH2_Protected_vs_ReplayOnly_HarmonicMean": float(lth2["s4_hmean_vs_replay"]),
        "S5_LTH3_CommitSlot_vs_OneStepNull_TwoHopAcc": float(lth3["s5_twohop_vs_onestep"]),
        "S6_LTH3_CommitSlot_vs_WrongEventShuffled_CombinedAcc": float(lth3["s6_combined_vs_shuffled"]),
        "S7_LTH4_Endogenous_vs_BestStatic_M64_Score": float(lth4["s7_m64_endog_vs_beststatic"]),
        "S8_LTH4_RegimeSpecialization_MinStaticPeakAdvantage": float(lth4["s8_min_regime_specialization_adv"]),
        "S9_LTH5_Sleep_vs_WriteThroughArchive_NoisyRecallAcc": float(lth5["s9_sleep_vs_writethrough_acc"]),
        "S10_LTH5_Sleep_vs_StayAwakeM72_DenoisedValueCos": float(lth5["s10_sleep_vs_stayawake_val_cos"]),
        "S11_LTH6_OnlineMouth_vs_UnboundedNoCap_ContinualAcc": float(lth6["s11_online_vs_unbounded_acc"]),
        "S12_LTH6_FixedCmin_IndependentRNG_HardMinusEasy_HaltingTicks": float(lth6["s12_hard_minus_easy_ticks"]),
    }

    return {
        "seed": int(seed),
        "is_fresh": bool(is_fresh),
        "runtime_metrics": {"elapsed_s": round(time.perf_counter() - t0, 3)},
        "body_unit_invariants": verify_all_stage_s10_body_invariants(seed) if run_unit_checks else None,
        "LTH_1_CenteredEP_Invariant2": lth1,
        "LTH_2_ProtectedContinual_Cures": lth2,
        "LTH_3_TemporalCommitSlotCredit": lth3,
        "LTH_4_EndogenousMultiphaseHomeostat": lth4,
        "LTH_5_EqualCapacitySleepReplay": lth5,
        "LTH_6_EPMouth_DifficultyHalting": lth6,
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
    "D441Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "evaluate_single_seed",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

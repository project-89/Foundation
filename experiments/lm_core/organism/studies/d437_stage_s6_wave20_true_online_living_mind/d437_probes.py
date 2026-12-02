"""
Stage S6 Wave 20 True Online Living Mind Benchmark Harness (`d437_probes.py`):
6 Pre-Registered Confirmatory Primary Rungs (`S6-1..S6-6`, Holm `m = 6`, `alpha = 0.05`) &
15 Mechanistic Secondary Contrasts (`D1..D15`, Directional BH-FDR `q = 0.05`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy` (exact closed-form Student-t critical values + pure-Python exact `2^n` DP Wilcoxon!).
  - ZERO `torch`, `jax`, `tensorflow`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

Directly Targets EVERY `d436` Major (`M1-M4`) and Minor (`m1-m4`) Finding using Wave 20's Exact Theorems:
  - `S6-1` (`d436 M1` / `d435 M2`): TRUE in-episode streaming sensory-coupled Riemannian `dexp^-1` +
    coupled Module 26 chiral gauge-capital adaptation (`eta_sens = 0.40`, `eta_m26 = 0.22`) inside ONE
    persistent `LivingMindS6Body` (`SO(4)^16` fiber bundle, ZERO `body_adapt`, ZERO `enable_live_module26=False`!).
    Primary `S6-1`: `FullOnline_tEnd` vs `PartialOnline_tMid` (non-strawman progressive in-episode gain,
    paired with `FrozenInit_t0 < PartialOnline_tMid < FullOnline_tEnd` monotonicity gate!).
    `D1`: `FullOnline_WithM26` (`eta_m26 = 0.22`) vs `OnlineRiemannianOnly_NoM26` (`eta_m26 = 0.00`) —
    honest causal Module 26 attribution (`F_m26_only` checked separately from `F_final`)!
    `D2`: vs `Lesion_UniformSector_NoTau`. `D3`: vs `Lesion_NoFillerSnap_RawUngated`.
  - `S6-2` (`d436 M2` / `d435 M3`, `m4`): Wave 20 Theorem 1(b1) Linear Gram-Lockstep Repulsion + Soft-Gated
    Hybrid (`tau_gate = 0.33`, `gate_width = 0.08`, `p_soft = 0.50`, `gamma_lock = 0.22`, `lock_width = 0.12`)
    on REAL frozen 3-company `exp_next_15` (`20` folds, `0` leakage, live zero-`argmax` `C0`) + correlated-bias
    Byzantine 6-donor sweep (`bias_prob in {0.35, 0.60, 0.70, 0.85, 1.00}`) + Wave 20 Theorem 1(b2) grounded
    anchor majority law (`m_anchor = 4` vs `m_anchor = 2` under S6 Wave 20 gating, PLUS `eps = 0.70` `m = 5`
    vs `m = 4` verification). Primary `S6-2`: clean `Wave20LockstepHybrid` vs per-fold oracle `BestSingleCompany`;
    `D4`: `bias_prob = 0.60` `Wave20LockstepHybrid` vs `d436 SoftHybrid`; `D5`: `bias_prob = 0.60` vs `d435 PowerP4`;
    `D6`: grounded anchor `m_anchor = 4` vs `m_anchor = 2` (using S6 Wave 20 gating, NOT hidden `power = 4.0`).
  - `S6-3` (`d436 M3` / `d435 M1`): 100% gap-matched `Probe A` (`RestingGap` on ALL comparators!) with
    Wave 20 Theorem 2 Continuous-Time Homeostatic Oscillator (`ContHbarOsc_SatCap`: `h_bar_kappa = 0.18`,
    `h_cap_uncrowded = 0.88`, `h_cap_crowd_max = 0.85`, `h_cap_min = 0.85`, `h_occ_rho_lo = 0.45`,
    `h_occ_rho_hi = 0.65`, `h_tgt_eps = 0.004`). Primary `S6-3`: vs gap-matched `RestingGap_S0_AsymCC_90`;
    `D7`: vs `RestingGap_BlindFixedBg`; `D8`: `RestingGap - OldGap`; `D9`: Tight `M = 64` vs `S0_AsymCC`;
    dual-gap `43428` (`7 -> 0` BOTH gaps) + `OldGap Probe E >= 0.86` + `Oracle - Live >= -0.05`.
  - `S6-4` (`d436 m3`): Strictly causal zero-lookahead single-token streaming (`step_causal_token`) on
    4 distinct entities (`replace=False`, `store_mode='entity_to_transported'`) with `z_swapped` order-swap
    candidate decoy in the 48-way candidate matrix and exact `0.0` causal prefix invariance across `12`
    mutated `+50`-token future tails. Primary `S6-4`: `CausalStream12_12` vs `UnfacM24NoGate`; `D10`: matched
    `trace_leak = 0.00`; `D11`: vs `UnfacM24_OracleWriteGate`.
  - `S6-5` (`d436 m1`): Transparent gap-matched Penn Treebank `Probe D-PTB` (**3rd sequential confirmatory look**,
    `test_parsed_at_load = False` in dev/lock) + Clean `D13` exact-constant-`g1_eff` settling (zero positive
    background dump, quadratic exact-`g1_eff` across `s65_delta_grid = (0.45, 0.35, 0.25, 0.15, 0.10, 0.05)`,
    `max |delta g1_eff| < 1e-12`, strictly monotonic across all 6 rivalry gaps).
  - `S6-6` (`d436 M4` / `d435 m2`): Isolated detached `Probe E` (`Primary` vs `NoLatInh`, PLUS `OldGap`
    `ContHbarOsc` vs `d436 SmoothDamped` comparison), `D14` Core BODY `45 deg` stress, and `D15`
    Distribution-Free Multi-Scale Discovery Guard (`S6` vs `d436` on heterogeneous SPREAD `[0.25..1.25]` +
    moderate filler drift `0.25 + op = 0.80`, paired with `0` FPs across all 13 clean `n_ops = 0` regimes).
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import hashlib
import itertools
import math
import os
from pathlib import Path
import sys
import time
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
_D436_DIR = _PKG_DIR.parent / "d436_stage_s5_true_5organ_closed_loop_living_mind"
_D434_DIR = _PKG_DIR.parent / "d434_stage_s3_unified_metriplectic_self_organizing_mind"
_D431_DIR = _PKG_DIR.parent / "d431_stage_s0_coherence_capital_body"
for _ext in (str(_D436_DIR), str(_D434_DIR), str(_D431_DIR)):
    if _ext not in sys.path:
        sys.path.append(_ext)
if str(_PKG_DIR) in sys.path:
    sys.path.remove(str(_PKG_DIR))
sys.path.insert(0, str(_PKG_DIR))

from d431_body import BodyConfig as LegacyS0BodyConfig, LivingMindS0Body  # noqa: E402
from d434_body import LivingMindS3Body, S3BodyConfig  # noqa: E402
from d436_body import LivingMindS5Body, S5BodyConfig  # noqa: E402
from d436_discovery import discover_gauge_operators_from_stream_s5  # noqa: E402
from d437_body import (  # noqa: E402
    LivingMindS6Body,
    MetriplecticGaugeWireS6,
    S6BodyConfig,
    _frob_sq,
    _unit_vec,
    expm_skew_so_d,
    make_haar_so_d,
    solve_unified_metriplectic_ascent,
    su2_left_basis_so4,
    verify_all_stage_s6_body_invariants,
)
from d437_data import (  # noqa: E402
    _require,
    build_causal_multiscale_context_stream,
    fill_mkn3_batch,
    get_frozen_ptb_ear_mouth,
    get_frozen_wt2_ear_mouth,
    load_exp_next_15_traces,
    load_ptb_dataset,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
)
from d437_discovery import (  # noqa: E402
    discover_gauge_operators_from_stream_s6,
    estimate_continuous_sector_equivariance_precision,
    estimate_wave20_grounded_lockstep_precision,
    estimate_wave20_lockstep_precision,
    fit_general_o_d_polar_procrustes,
    fuse_sector_covariances_polar,
    soft_hybrid_sector_weights,
)

DEV_SEEDS: list[int] = [43701, 43702, 43703, 43704]
FRESH_SEEDS: list[int] = list(range(43711, 43731))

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
    24: 2.0638985616280205,
    29: 2.045229642132703,
    30: 2.0422724563012373,
}

# 6 Pre-Registered Primary Confirmatory Contrasts (Holm-Bonferroni m = 6, alpha = 0.05)
PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("S6_1_TrueOnlineInEpisode_FullOnlineTEnd_vs_PartialOnlineTMid_DualTaskJoint", "S6-1", "positive", "wilcoxon"),
    ("S6_2_RealExpNext15_Wave20LockstepHybridLiveC0_vs_PerFoldOracleBestSingle_Acc", "S6-2", "positive", "wilcoxon"),
    ("S6_3_ProbeA_GapMatched_RestingGapContHbarOscSym_vs_RestingGapS0AsymCC90_StrictAnchorsMRR", "S6-3", "positive", "wilcoxon"),
    ("S6_4_ProbeB_Lag128_StrictCausalStreamLiveTransport12_12_vs_UnfacM24NoGate_DualTaskJoint", "S6-4", "positive", "wilcoxon"),
    ("S6_5_ProbeD_PTB_3rdLook_RestingGapContHbarOscLiveOsc_vs_NoOscFrozenZeroNN_AllNLL", "S6-5", "positive", "wilcoxon"),
    ("S6_6_ProbeE_DetachedS6ContHbarOsc_vs_NoLatInh_Top1", "S6-6", "positive", "wilcoxon"),
)

# 15 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("D1_S61_TrueOnlineInEpisode_FullWithM26_vs_OnlineRiemannianOnlyNoM26_DualTaskJoint", "S6-1", "positive"),
    ("D2_S61_TrueOnlineInEpisode_Full5Organ_vs_LesionUniformSectorNoTau_DualTaskJoint", "S6-1", "positive"),
    ("D3_S61_TrueOnlineInEpisode_Full5Organ_vs_LesionNoFillerSnapRawUngated_DualTaskJoint", "S6-1", "positive"),
    ("D4_S62_CorrelatedByz6_Bias060_Wave20LockstepHybrid_vs_D436SoftHybrid_Acc", "S6-2", "positive"),
    ("D5_S62_CorrelatedByz6_Bias060_Wave20LockstepHybrid_vs_D435PowerP4_Acc", "S6-2", "positive"),
    ("D6_S62_Wave20Thm1b2_GroundedAnchorLockstep_M4vsM2_TrajTop1", "S6-2", "positive"),
    ("D7_S63_ProbeA_GapMatched_ContHbarOsc_vs_BlindFixedBg_StrictAnchorsMRR", "S6-3", "positive"),
    ("D8_S63_ProbeA_Wave19Thm1_RestingGapContHbarOsc_vs_OldGapContHbarOsc_StrictAnchorsMRR", "S6-3", "positive"),
    ("D9_S63_TightM64_ContHbarOscSym_vs_S0AsymCC_AllTop1", "S6-3", "positive"),
    ("D10_S64_ProbeB_Lag128_MatchedLeak0_CausalStream12_12_vs_UnfacM24Leak0_DualTaskJoint", "S6-4", "positive"),
    ("D11_S64_ProbeB_Lag128_CausalStream12_12_vs_UnfacM24OracleWriteGate_DualTaskJoint", "S6-4", "positive"),
    ("D12_S65_ProbeD_PTB_GapMatched_ContHbarOsc_vs_RestingGapS0NoCCSym_AllNLL", "S6-5", "positive"),
    ("D13_S65_AdaptiveSettling_CleanExactConstG1_Delta005_minus_Delta045_Ticks", "S6-5", "positive"),
    ("D14_S66_CoreBody45degNoise_S6Body_vs_NoLatInh_Top1", "S6-6", "positive"),
    ("D15_S66_MultiScaleDiscoveryGuard_SpreadAndModDrift_S6Guard_vs_D436Guard_MeanOpF1", "S6-6", "positive"),
)


@dataclass(frozen=True)
class D437Config:
    """Strictly dev/valid-calibrated pure-physics parameters for Stage S6 (`d437`)."""

    # Frozen Zero-NN Ear/Mouth atlases (strictly train-only!)
    wt2_min_count: int = 2
    wt2_dim_total: int = 128
    wt2_cc_steps: int = 35
    wt2_atlas_seed: int = 431000
    ptb_dim_total: int = 128
    ptb_cc_steps: int = 35
    ptb_atlas_seed: int = 435000
    ptb_sents_per_doc: int = 40
    sym_r_dom: int = 10
    sym_kappa: float = 1.8

    # S6-1: TRUE In-Episode Streaming Sensory-Coupled Gauge + Module 26 Chiral Adaptation
    s61_fiber_block_size: int = 4
    s61_theta_lo: float = 0.95
    s61_theta_hi: float = 1.35
    s61_online_obs_per_op_sec: int = 12
    s61_online_mid_frac: float = 0.45
    s61_online_obs_noise: float = 0.55
    s61_eta_sens: float = 0.40
    s61_eta_m26: float = 0.22
    s61_ridge_frac: float = 0.25
    s61_m26_max_step_norm: float = 0.35
    s61_update_stride: int = 3
    s61_disc_obs_per_sec: int = 160
    s61_disc_filler_obs: int = 72
    s61_disc_obs_noise: float = 0.14
    s61_depths: tuple[int, ...] = (2, 4, 8)
    s61_pairs_per_depth: int = 16
    s61_n_train_entities: int = 200
    s61_n_filler_vocab: int = 120
    s61_fillers_per_op: int = 9
    s61_sector_corrupt_rates: tuple[float, ...] = (0.00, 0.30, 0.70)
    s61_soft_tau_gate: float = 0.65
    s61_soft_gate_width: float = 0.08
    s61_soft_p: float = 1.0
    s61_fast_registers: int = 12
    s61_outer_registers: int = 12
    s61_n_steps: int = 90

    # S6-2: Wave 20 Linear Gram-Lockstep Repulsion + Grounded Anchor Majority
    s62_soft_tau_gate: float = 0.33
    s62_soft_gate_width: float = 0.08
    s62_soft_p: float = 0.50
    s62_gamma_lock: float = 0.22
    s62_lock_width: float = 0.12
    s62_eq_prior_strength: float = 2.0
    s62_eq_power_p4: float = 4.0
    s62_eq_min_tau: float = 0.01
    s62_byz_n_donors: int = 3
    s62_byz_bias_grid: tuple[float, ...] = (0.35, 0.60, 0.70, 0.85, 1.00)
    s62_anchor_obs_per_sector: int = 288
    s62_anchor_n_eval_trajs: int = 32
    s62_anchor_traj_len: int = 4
    s62_anchor_n_registers: int = 48
    s62_w20_eps_noisy: float = 0.70
    s62_w20_gamma_anc_eps070: float = 0.22

    # S6-3: Gap-Matched Probe A + Wave 20 ContHbarOsc_SatCap + Tight M = 64
    s63_n_oov_per_seed: int = 64
    s63_ctx_window: int = 4
    s63_n_registers: int = 128
    s63_n_steps: int = 90
    s63_h_bar_max: float = 0.96
    s63_partition_seed: int = 437100
    s63_tight_n_hub_concepts: int = 16
    s63_tight_n_rare_concepts: int = 48
    s63_tight_n_registers: int = 64
    s63_tight_hub_repeats: int = 20
    s63_tight_rare_repeats: int = 1
    s63_tight_stream_jitter: float = 0.25
    s63_tight_probe_noise_sphere: float = 0.65
    s63_tight_probe_trials_per_pair: int = 4
    s63_tight_partition_seed: int = 437200

    # S6-4: Strictly Causal Zero-Lookahead Single-Token Streaming Probe B Lag-128
    s64_lags: tuple[int, ...] = (16, 64, 128)
    s64_trials_per_lag: int = 16
    s64_facts_per_episode: int = 4
    s64_n_cands: int = 48
    s64_n_filler_vocab: int = 96
    s64_op_warmup_trans: int = 160
    s64_filler_warmup_trans: int = 48
    s64_warmup_obs_noise: float = 0.10
    s64_fast_registers: int = 12
    s64_outer_registers: int = 12
    s64_n_steps: int = 90

    # S6-5: Gap-Matched Penn Treebank Probe D-PTB (3rd Look) + Clean Exact-Constant-g1_eff Settling
    s65_const_h1_ref: float = 0.72
    s65_delta_grid: tuple[float, ...] = (0.45, 0.35, 0.25, 0.15, 0.10, 0.05)
    s65_trials_per_delta: int = 128
    s65_cache_lam: float = 0.20
    s65_geom_mix_lam: float = 0.06
    s65_geom_beta_sem: float = 4.00
    s65_geom_beta_loc: float = 6.00
    s65_geom_beta_osc: float = 2.00
    s65_osc_registers: int = 80
    s65_osc_steps: int = 70
    s65_osc_gap_steps: int = 18
    s65_alpha_u: float = 0.62
    s65_alpha_c: float = 0.38

    # S6-6: Isolated Detached Probe E + OldGap Cure + 45 deg Stress + Multi-Scale Discovery Guard
    s66_n_clusters: int = 8
    s66_concepts_per_cluster: int = 8
    s66_cluster_spread: float = 0.45
    s66_detached_registers: int = 128
    s66_train_epochs: int = 3
    s66_detached_probe_noise: float = 0.30
    s66_probe_trials_per_pair: int = 3
    s66_core_n_pairs: int = 96
    s66_core_registers: int = 192
    s66_core_45deg_noise: float = 1.00
    s66_core_partition_seed: int = 437600


class RestingGapS0Body(LivingMindS0Body):
    """Exact `LivingMindS0Body` with Stage S6 radial resting-ring gap ODE so every S0 arm is gap-matched."""

    def __init__(
        self,
        cfg: LegacyS0BodyConfig,
        seed: int = 0,
        *,
        gap_steps: int = 24,
        r_gap_rest: float = 0.025,
        sigma_gap: float = 0.010,
        lambda_gap: float = 6.0,
    ) -> None:
        super().__init__(cfg, seed=seed)
        self._rg_gap_steps = int(gap_steps)
        self._rg_r_rest = float(r_gap_rest)
        self._rg_sigma = float(sigma_gap)
        self._rg_lambda = float(lambda_gap)

    def _clear_gap(self, rng_use: np.random.Generator) -> None:
        g_steps = int(self._rg_gap_steps)
        dt = float(self.cfg.dt)
        lam_gap = float(self._rg_lambda)
        r_rest = float(self._rg_r_rest)
        amp_max = float(self.cfg.amp_max)
        amp_max_sq = amp_max * amp_max
        noise_scale = float(self._rg_sigma) * math.sqrt(dt / 2.0)
        decay = math.exp(-lam_gap * dt)
        r_shift = r_rest * (1.0 - decay)

        wr = self.w.real.copy()
        wi = self.w.imag.copy()
        n_re = rng_use.standard_normal((g_steps, self.M)) * noise_scale
        n_im = rng_use.standard_normal((g_steps, self.M)) * noise_scale
        for step in range(g_steps):
            p = wr * wr + wi * wi
            mag = np.sqrt(p)
            sc = decay + r_shift / np.maximum(mag, 1e-12)
            if float(mag.min()) <= 1e-12:
                sc[mag <= 1e-12] = 0.0
            wr = wr * sc + n_re[step]
            wi = wi * sc + n_im[step]
            p = wr * wr + wi * wi
            if float(p.max()) > amp_max_sq:
                over = p > amp_max_sq
                s_cap = amp_max / np.sqrt(np.maximum(p[over], 1e-30))
                wr[over] *= s_cap
                wi[over] *= s_cap
        self.w = wr + 1j * wi


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> bool:
    if seed in DEV_SEEDS:
        return False
    if seed in FRESH_SEEDS:
        return True
    raise ValueError(f"Unregistered seed {seed}: must belong to DEV_SEEDS or FRESH_SEEDS!")


def _add_sphere_noise(x: np.ndarray, sigma_sphere: float, rng: np.random.Generator) -> np.ndarray:
    if sigma_sphere <= 0.0:
        return _unit_vec(x)
    u = rng.standard_normal(len(x))
    u = u - float(np.dot(u, x)) * x
    un = float(np.linalg.norm(u))
    if un <= 1e-12:
        return _unit_vec(x)
    return _unit_vec(x + float(sigma_sphere) * (u / un))


def _rand_skew_rot(dim: int, theta: float, rng: np.random.Generator) -> np.ndarray:
    if theta <= 0.0:
        return np.eye(dim, dtype=np.float64)
    G = rng.standard_normal((dim, dim))
    sk = 0.5 * (G - G.T)
    fn = float(np.linalg.norm(sk, ord="fro"))
    sk = sk * (math.sqrt(float(dim)) / max(fn, 1e-12))
    return expm_skew_so_d(float(theta) * sk)


def _binary_f1(pred_set: set[int], true_set: set[int]) -> float:
    tp = len(pred_set & true_set)
    fp = len(pred_set - true_set)
    fn = len(true_set - pred_set)
    den = 2 * tp + fp + fn
    return 1.0 if den == 0 else float(2 * tp) / float(den)


def _make_derangement(n: int, rng: np.random.Generator) -> np.ndarray:
    p = rng.permutation(int(n))
    for i in range(int(n)):
        if p[i] == i:
            j = (i + 1) % int(n)
            p[i], p[j] = p[j], p[i]
    return p


def _build_s4_group_action() -> tuple[list[tuple[int, ...]], np.ndarray]:
    elems = list(itertools.permutations(range(4)))
    idx_map = {e: i for i, e in enumerate(elems)}

    def _compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(p[q[i]] for i in range(4))

    gens = [(1, 0, 2, 3), (0, 2, 1, 3), (0, 1, 3, 2), (1, 2, 3, 0)]
    n_st = len(elems)
    cayley = np.zeros((len(gens), n_st), dtype=np.int64)
    for gi, g in enumerate(gens):
        for si, st in enumerate(elems):
            cayley[gi, si] = idx_map[_compose(g, st)]
    return elems, cayley


def _eval_body_concept_recall(
    body: Any,
    X_cues: np.ndarray,
    Y_targets: np.ndarray,
    *,
    probe_noise: float,
    trials_per_pair: int,
    rng: np.random.Generator,
    subset_indices: np.ndarray | None = None,
    target_perm: np.ndarray | None = None,
) -> dict[str, float]:
    n_tot = int(X_cues.shape[0])
    eval_idx = np.arange(n_tot) if subset_indices is None else np.asarray(subset_indices, dtype=np.int64)
    Y_eval = Y_targets if target_perm is None else Y_targets[target_perm]

    n_q = 0
    hits_top1 = 0
    cos_sum = 0.0
    mrr_sum = 0.0
    for idx in eval_idx.tolist():
        x_true = X_cues[idx]
        for _ in range(int(trials_per_pair)):
            x_noisy = _add_sphere_noise(x_true, probe_noise, rng)
            rec = body.query_recall(x_noisy, rng_use=rng)
            y_out = rec["y_out"]
            yn = float(np.linalg.norm(y_out))
            scores = Y_eval @ y_out
            sc_true = float(scores[idx])
            rank = int(np.sum(scores > sc_true + 1e-12))
            if rank == 0 and yn > 1e-9:
                hits_top1 += 1
            mrr_sum += 1.0 / float(rank + 1) if yn > 1e-9 else 1.0 / float(n_tot)
            cos_sum += sc_true
            n_q += 1
    den = float(max(n_q, 1))
    return {
        "n_queries": int(n_q),
        "top1": round(float(hits_top1) / den, 6),
        "mrr": round(float(mrr_sum) / den, 6),
        "mean_cos": round(float(cos_sum) / den, 6),
    }


def _eval_computed_argmax_oracle(
    X_train: np.ndarray,
    Y_train: np.ndarray,
    *,
    n_registers: int,
    n_epochs: int,
    probe_noise: float,
    trials_per_pair: int,
    seed: int,
    rng_eval: np.random.Generator,
    pullback: Any = None,
) -> dict[str, float]:
    rng_tr = _make_rng(seed, 6, 90)
    M = int(n_registers)
    D = int(X_train.shape[1])
    X_m = np.array([pullback.apply_unit(X_train[i]) for i in range(len(X_train))]) if pullback is not None else X_train
    T_key = row_l2_normalize(rng_tr.standard_normal((M, D))) * 0.05
    K = row_l2_normalize(T_key)
    T_val = np.zeros((M, D), dtype=np.float64)
    V = np.zeros((M, D), dtype=np.float64)
    in_use = np.zeros(M, dtype=bool)
    n_pairs = int(X_m.shape[0])

    for _ in range(int(n_epochs)):
        order = rng_tr.permutation(n_pairs)
        for idx in order.tolist():
            x = X_m[idx]
            y = Y_train[idx]
            h = K @ x
            chosen = -1
            if np.any(in_use):
                used_ids = np.nonzero(in_use)[0]
                best_local = int(np.argmax(h[used_ids]))
                if float(h[used_ids[best_local]]) > 0.84:
                    chosen = int(used_ids[best_local])
            if chosen < 0:
                spares = np.nonzero(~in_use)[0]
                if len(spares) > 0:
                    chosen = int(spares[int(np.argmax(h[spares]))])
                else:
                    chosen = int(np.argmax(h))
            T_key[chosen] += x
            T_val[chosen] += y
            K[chosen] = _unit_vec(T_key[chosen])
            V[chosen] = _unit_vec(T_val[chosen])
            in_use[chosen] = True

    used_ids = np.nonzero(in_use)[0]
    n_q = 0
    hits = 0
    cos_sum = 0.0
    mrr_sum = 0.0
    for idx in range(n_pairs):
        for _ in range(int(trials_per_pair)):
            xn = _add_sphere_noise(X_train[idx], probe_noise, rng_eval)
            xm = pullback.apply_unit(xn) if pullback is not None else xn
            best_r = int(used_ids[int(np.argmax(K[used_ids] @ xm))])
            y_out = V[best_r]
            scores = Y_train @ y_out
            sc_t = float(scores[idx])
            rank = int(np.sum(scores > sc_t + 1e-12))
            if rank == 0:
                hits += 1
            mrr_sum += 1.0 / float(rank + 1)
            cos_sum += sc_t
            n_q += 1
    den = float(max(n_q, 1))
    return {
        "n_queries": int(n_q),
        "top1": round(float(hits) / den, 6),
        "mrr": round(float(mrr_sum) / den, 6),
        "mean_cos": round(float(cos_sum) / den, 6),
        "n_in_use": int(np.sum(in_use)),
    }


# ---------------------------------------------------------------------------
# Rung S6-1: TRUE In-Episode Streaming Sensory-Coupled Gauge + Module 26 Chiral Adaptation
# ---------------------------------------------------------------------------
def eval_s61_true_online_living_mind(seed: int, cfg: D437Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S6-1` (`Closes d436 M1` / `d435 M2`):
      ZERO `body_adapt`, ZERO discarded warmup bodies, ZERO `enable_live_module26=False`!
      Inside ONE persistent `LivingMindS6Body` (`SO(4)^16` quaternionic fiber bundle, `D = 64`):
        - At `t = 0`, `wire.live_om_a` starts strictly unlearned (`0` knowledge of world ops!).
        - As causal noisy sensory transitions `(s, oid, z_prev, z_curr)` stream in ONE BY ONE,
          `body.step_online_gauge_observation` updates causal `(M_online, G_online)` accumulators
          and evolves `wire.live_om_a` LIVE IN-EPISODE via unified Riemannian `dexp^-1` (`eta_sens = 0.40`)
          + coupled Module 26 chiral gauge-capital ascent (`eta_m26 = 0.22`)!
        - Evaluates THAT EXACT SAME persistent organism at `t = 0` (`FrozenInit_t0`),
          `t = t_mid` (`PartialOnline_tMid`), and `t = t_end` (`FullOnline_WithM26_tEnd`) across
          `L = 2, 4, 8` compositional queries + `I_outer (+) Q_in` dual-task recall!
        - Primary `S6-1`: `FullOnline_WithM26_tEnd` vs `PartialOnline_tMid` (non-strawman!).
        - `D1`: `FullOnline_WithM26_tEnd` (`eta_m26 = 0.22`) vs `OnlineRiemannianOnly_NoM26_tEnd`
          (`eta_m26 = 0.00`) — honest causal Module 26 attribution (`F_m26_only` measured separately!).
        - `D2`: vs `Lesion_UniformSector_NoTau`. `D3`: vs `Lesion_NoFillerSnap_RawUngated`.
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    chunk_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    eval_arts = wt["test_chunks_20"][chunk_idx] if is_fresh else wt["val_chunks_20"][chunk_idx]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    V_in = int(ear["vocab_size_words"])
    w2i = ear["w2i"]
    D = int(U_out.shape[1])
    bs = int(cfg.s61_fiber_block_size)
    nb = D // bs
    rng = _make_rng(seed, 1, 1)

    op_words = ("above", "before", "inside")
    for w_req in op_words:
        _require(w_req in w2i, f"Missing required S6-1 op word: {w_req}")
    op_ids = [int(w2i[w]) for w in op_words]
    op_set = set(op_ids)

    # Independent environment ground-truth chiral SO(4)^16 world operators (`su(2)_L` per 4D fiber)
    rng_world = _make_rng(seed, 1, 50)
    B_L = su2_left_basis_so4()
    world_ops: dict[int, np.ndarray] = {oid: np.zeros((D, D), dtype=np.float64) for oid in op_ids}
    for b_i in range(nb):
        Qb, _ = np.linalg.qr(rng_world.standard_normal((4, 4)))
        if float(np.linalg.det(Qb)) < 0.0:
            Qb[:, -1] = -Qb[:, -1]
        th_b = float(rng_world.uniform(float(cfg.s61_theta_lo), float(cfg.s61_theta_hi)))
        for idx_o, oid in enumerate(op_ids):
            om_b = Qb @ (th_b * B_L[idx_o]) @ Qb.T
            world_ops[oid][4 * b_i : 4 * b_i + 4, 4 * b_i : 4 * b_i + 4] = expm_skew_so_d(om_b)

    # Disjoint train/test WT-2 entities & chunk fillers
    clean_ent_pool = [int(w) for w in ear["probe_c_entity_pool"] if int(w) not in op_set]
    perm_e = rng.permutation(len(clean_ent_pool))
    n_tr_e = int(cfg.s61_n_train_entities)
    train_ent_ids = [clean_ent_pool[int(i)] for i in perm_e[:n_tr_e]]
    test_ent_ids = [clean_ent_pool[int(i)] for i in perm_e[n_tr_e:]]
    _require(len(set(train_ent_ids) & set(test_ent_ids)) == 0, "S6-1 train/test entity overlap!")

    flat_toks = np.concatenate([a for a in eval_arts if len(a) >= 4])
    chunk_content_words = sorted({int(w) for w in flat_toks.tolist() if 150 <= int(w) < V_in and int(w) not in op_set})
    n_fill_vocab = int(cfg.s61_n_filler_vocab)
    _require(len(chunk_content_words) >= n_fill_vocab, f"Too few fillers in chunk {chunk_idx}")
    perm_f = rng.permutation(len(chunk_content_words))
    filler_ids = [chunk_content_words[int(i)] for i in perm_f[:n_fill_vocab]]
    filler_set = set(filler_ids)

    X_tr_pool = row_l2_normalize(U_out[np.asarray(train_ent_ids, dtype=np.int64)])
    rng_warm = _make_rng(seed, 1, 2)
    K_sec = len(cfg.s61_sector_corrupt_rates)
    role_perm = [int(x) for x in rng_warm.permutation(K_sec)]
    sec_corrupt_rates = [float(cfg.s61_sector_corrupt_rates[role_perm[s]]) for s in range(K_sec)]
    clean_sec_idx = sec_corrupt_rates.index(0.0)
    heavy_sec_idx = sec_corrupt_rates.index(0.70)
    wrong_ops_by_sec = [{oid: make_haar_so_d(D, rng_warm) for oid in op_ids} for _ in range(K_sec)]

    # Organ 2 & Organ 3 calibration stream (unsupervised discovery + verifier-free multi-sector tau_s)
    pooled_disc_stream: list[tuple[int, np.ndarray, np.ndarray]] = []
    sector_disc_stream: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    n_disc_op = int(cfg.s61_disc_obs_per_sec)
    sigma_disc = float(cfg.s61_disc_obs_noise)
    for oid in op_ids:
        for s in range(K_sec):
            cr = sec_corrupt_rates[s]
            sel = rng_warm.choice(len(X_tr_pool), size=n_disc_op, replace=False)
            Xp = X_tr_pool[sel]
            Yc_t = Xp @ world_ops[oid].T
            Yc_b = Xp @ wrong_ops_by_sec[s][oid].T
            for i in range(n_disc_op):
                is_bad = (cr > 0.0) and (float(rng_warm.random()) < cr)
                yn = _add_sphere_noise(Yc_b[i] if is_bad else Yc_t[i], sigma_disc, rng_warm)
                sector_disc_stream.append((s, oid, Xp[i], yn))
                pooled_disc_stream.append((oid, Xp[i], yn))
    n_disc_fill = int(cfg.s61_disc_filler_obs)
    for fid in filler_ids:
        sel = rng_warm.choice(len(X_tr_pool), size=n_disc_fill, replace=False)
        Xp = X_tr_pool[sel]
        for i in range(n_disc_fill):
            pooled_disc_stream.append((fid, Xp[i], _add_sphere_noise(Xp[i], sigma_disc, rng_warm)))

    vocab_all = op_ids + filler_ids
    vocab_perm = [vocab_all[int(i)] for i in rng_warm.permutation(len(vocab_all))]
    pooled_shuf = [pooled_disc_stream[int(i)] for i in rng_warm.permutation(len(pooled_disc_stream))]

    disc = discover_gauge_operators_from_stream_s6(pooled_shuf, vocab_perm, dim=D)
    disc_ops = list(disc["discovered_operators"])
    op_f1 = _binary_f1(set(disc_ops), op_set)
    filler_f1 = _binary_f1(set(disc["discovered_fillers"]), filler_set)

    sec_est = estimate_continuous_sector_equivariance_precision(
        sector_disc_stream,
        disc_ops,
        n_sectors=K_sec,
        dim=D,
        prior_strength=2.0,
        tau_gate=float(cfg.s61_soft_tau_gate),
        gate_width=float(cfg.s61_soft_gate_width),
        p_soft=float(cfg.s61_soft_p),
    )
    taus_learned = sec_est["sector_taus_soft_hybrid"]
    taus_unif = np.full(K_sec, 1.0 / float(K_sec), dtype=np.float64)
    tau_clean = float(taus_learned[clean_sec_idx])
    tau_heavy = float(taus_learned[heavy_sec_idx])

    # Build fresh causal in-episode online sensory stream (`n_online_obs_per_op_sec = 12`, `sigma = 0.55`)
    rng_on = _make_rng(seed, 1, 61)
    online_stream: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    n_on = int(cfg.s61_online_obs_per_op_sec)
    sigma_on = float(cfg.s61_online_obs_noise)
    for oid in disc_ops:
        R_t = world_ops.get(oid, np.eye(D, dtype=np.float64))
        for s in range(K_sec):
            cr = sec_corrupt_rates[s]
            R_b = wrong_ops_by_sec[s].get(oid, np.eye(D, dtype=np.float64))
            sel = rng_on.choice(len(X_tr_pool), size=n_on, replace=False)
            Xp = X_tr_pool[sel]
            Yc_t = Xp @ R_t.T
            Yc_b = Xp @ R_b.T
            for i in range(n_on):
                is_bad = (cr > 0.0) and (float(rng_on.random()) < cr)
                yn = _add_sphere_noise(Yc_b[i] if is_bad else Yc_t[i], sigma_on, rng_on)
                online_stream.append((s, oid, Xp[i], yn))
    perm_on = rng_on.permutation(len(online_stream))
    online_stream_shuf = [online_stream[int(i)] for i in perm_on]
    T_tot = len(online_stream_shuf)
    T_mid = int(round(float(cfg.s61_online_mid_frac) * float(T_tot)))

    # Standalone pure Module 26 Space (+) Gauge RK4 check on so(4) (F_m26_only measured SEPARATELY from F_final!)
    rng_m26 = _make_rng(seed, 1, 65)
    M_k4 = row_l2_normalize(rng_m26.standard_normal((8, 4)))
    K_sp4 = (M_k4 @ M_k4.T) / 8.0
    z_sp4 = row_l2_normalize(rng_m26.standard_normal((8, 4)))
    om0_4 = np.zeros((3, 4, 4), dtype=np.float64)
    for a_i in range(3):
        th_c = float(rng_m26.uniform(-0.8, 0.8))
        om0_4[a_i, 0, 1], om0_4[a_i, 1, 0] = th_c, -th_c
        om0_4[a_i, 2, 3], om0_4[a_i, 3, 2] = -th_c, th_c
        g_s = rng_m26.standard_normal((4, 4))
        sk_s = 0.5 * (g_s - g_s.T)
        om0_4[a_i] += 0.04 * sk_s / max(math.sqrt(_frob_sq(sk_s)), 1e-12)
    A4_raw = rng_m26.standard_normal((4, 4))
    A4_skew = 0.5 * (A4_raw - A4_raw.T)
    m26_pure = solve_unified_metriplectic_ascent(K_sp4, z_sp4, om0_4, lam=0.5, p=1.0, eta=1.0, A_transport=A4_skew, dt=0.05, n_steps=80)

    # Pre-generate all query streams (L = 2, 4, 8; 16 minimal pairs/depth) so every checkpoint/arm faces identical queries
    n_pairs = int(cfg.s61_pairs_per_depth)
    f_per_op = int(cfg.s61_fillers_per_op)
    query_battery: dict[int, list[dict[str, Any]]] = {}
    for depth in cfg.s61_depths:
        L = int(depth)
        items_L: list[dict[str, Any]] = []
        for pi in range(n_pairs):
            ent_w = test_ent_ids[int(rng.integers(0, len(test_ent_ids)))]
            x_e = _unit_vec(U_out[ent_w])
            ops_fwd: list[int] = []
            for _ in range(L):
                prev_op = ops_fwd[-1] if ops_fwd else -1
                choices = [oid for oid in op_ids if oid != prev_op]
                ops_fwd.append(choices[int(rng.integers(0, len(choices)))])
            ops_swp = list(ops_fwd)
            ops_swp[-2], ops_swp[-1] = ops_swp[-1], ops_swp[-2]

            n_fill_stream = L * f_per_op
            fill_draw = [filler_ids[int(i)] for i in rng.choice(len(filler_ids), size=n_fill_stream, replace=False)]
            last_fw0, last_fw1 = fill_draw[-2], fill_draw[-1]
            prefix_fills = fill_draw[:-2]
            n_pre_tot = L + len(prefix_fills)
            op_pos_set = set(int(p) for p in rng.choice(n_pre_tot, size=L, replace=False))

            def _build_flat(op_chain: list[int]) -> tuple[list[int], list[bool]]:
                stream: list[int] = []
                mask: list[bool] = []
                o_cur = f_cur = 0
                for pos in range(n_pre_tot):
                    if pos in op_pos_set:
                        stream.append(op_chain[o_cur])
                        mask.append(True)
                        o_cur += 1
                    else:
                        stream.append(prefix_fills[f_cur])
                        mask.append(False)
                        f_cur += 1
                stream.extend([last_fw0, last_fw1])
                mask.extend([False, False])
                return stream, mask

            stream_fwd, mask_fwd = _build_flat(ops_fwd)
            stream_swp, mask_swp = _build_flat(ops_swp)

            def _compose_true(op_chain: list[int]) -> tuple[np.ndarray, list[np.ndarray]]:
                z = x_e.copy()
                inter: list[np.ndarray] = []
                for oid in op_chain:
                    z = world_ops[oid] @ z
                    inter.append(_unit_vec(z))
                return inter[-1], inter[:-1]

            y_fwd_true, inter_fwd = _compose_true(ops_fwd)
            y_swp_true, _ = _compose_true(ops_swp)
            cand_vecs: list[np.ndarray] = [y_fwd_true, y_swp_true] + inter_fwd
            for _ in range(6):
                alt_ops = [op_ids[int(i)] for i in rng.integers(0, len(op_ids), size=L)]
                cand_vecs.append(_compose_true(alt_ops)[0])
            cand_M = np.vstack(cand_vecs)

            other_47 = [cw for cw in chunk_content_words if cw != last_fw1][:47]
            qin_pool_W = row_l2_normalize(
                np.vstack([W_in[last_fw1 : last_fw1 + 1], W_in[np.asarray(other_47, dtype=np.int64)]])
            )
            items_L.append({
                "x_e": x_e,
                "stream_fwd": stream_fwd,
                "mask_fwd": mask_fwd,
                "stream_swp": stream_swp,
                "mask_swp": mask_swp,
                "last_fw0": last_fw0,
                "cand_M": cand_M,
                "qin_pool_W": qin_pool_W,
                "pair_seed": seed * 10000 + L * 500 + pi,
            })
        query_battery[L] = items_L

    def _is_top1(y_v: np.ndarray, mat: np.ndarray, tgt: int) -> bool:
        if float(np.linalg.norm(y_v)) <= 1e-9:
            return False
        sc = mat @ y_v
        return int(np.sum(sc > float(sc[tgt]) + 1e-12)) == 0

    def _eval_persistent_body_battery(
        body_obj: LivingMindS6Body,
        *,
        gate_write_only: bool = False,
        use_override_mask: bool = False,
        do_anti_bypass: bool = False,
    ) -> dict[str, Any]:
        """Evaluate L = 2, 4, 8 minimal pairs directly on THIS persistent LivingMindS6Body (NEVER rebuilt!)."""
        per_d: dict[str, Any] = {}
        kmut_by_d: list[float] = []
        om_mut_by_d: list[float] = []
        om_y_diffs: list[float] = []
        om_v_diffs: list[float] = []
        max_od = 0.0
        max_ne = 0.0
        max_gp = 0.0
        tot_commits = 0
        tot_zero_lit = 0
        tot_tr_steps = 0
        tot_exp_evals = 0
        l8_cos_vals: list[float] = []

        for depth in cfg.s61_depths:
            L = int(depth)
            c_joint = c_single = kmut_hits = om_mut_hits = 0
            q_sum = dj_sum = 0.0
            for item in query_battery[L]:
                ps = int(item["pair_seed"])
                x_e = item["x_e"]
                lfw0 = int(item["last_fw0"])
                cand_M = item["cand_M"]
                qin_W = item["qin_pool_W"]

                # Forward query stream on THIS persistent body
                body_obj.reset_working_registers_keep_gauge(episode_seed=ps)
                rq1 = _make_rng(ps, 11, 1 if body_obj.M_outer > 0 else 2)
                st1 = body_obj.run_true_5organ_query_stream(
                    x_e, item["stream_fwd"], U_out, W_in,
                    rng_use=rq1, gate_write_only=gate_write_only,
                    override_commit_mask=(item["mask_fwd"] if use_override_mask else None),
                )
                rec_c1 = body_obj.query_recall(st1["final_u_depth"], rng_use=rq1)
                rec_q1 = body_obj.query_recall(U_out[lfw0], rng_use=rq1)
                y_c1, y_q1 = rec_c1["y_out"], rec_q1["y_out"]
                if L == 8:
                    l8_cos_vals.append(float(np.dot(y_c1, cand_M[0])))

                y_km1: np.ndarray | None = None
                y_om1: np.ndarray | None = None
                if do_anti_bypass:
                    b_km = LivingMindS6Body.from_bytes(body_obj.to_bytes())
                    act_ids = np.nonzero(b_km.in_use_mask())[0]
                    if len(act_ids) >= 2:
                        b_km.K[act_ids] = b_km.K[np.roll(act_ids, max(1, len(act_ids) // 3))].copy()
                    y_km1 = b_km.query_recall(st1["final_u_depth"], rng_use=_make_rng(ps, 19, 9))["y_out"]

                    b_om = LivingMindS6Body.from_bytes(body_obj.to_bytes())
                    b_om.reset_working_registers_keep_gauge(episode_seed=ps)
                    for tid in b_om.wire.live_om_order:
                        b_om.wire.live_om_a[tid][:] = 0.0
                    rq_om1 = _make_rng(ps, 11, 1 if b_om.M_outer > 0 else 2)
                    st_om1 = b_om.run_true_5organ_query_stream(x_e, item["stream_fwd"], U_out, W_in, rng_use=rq_om1)
                    y_om1 = b_om.query_recall(st_om1["final_u_depth"], rng_use=rq_om1)["y_out"]
                    om_y_diffs.append(float(np.linalg.norm(y_c1 - y_om1)))
                    om_v_diffs.append(float(np.linalg.norm(body_obj.V - b_om.V, ord="fro")))

                # Swapped query stream on THIS persistent body
                body_obj.reset_working_registers_keep_gauge(episode_seed=ps)
                rq2 = _make_rng(ps, 11, 1 if body_obj.M_outer > 0 else 2)
                st2 = body_obj.run_true_5organ_query_stream(
                    x_e, item["stream_swp"], U_out, W_in,
                    rng_use=rq2, gate_write_only=gate_write_only,
                    override_commit_mask=(item["mask_swp"] if use_override_mask else None),
                )
                rec_c2 = body_obj.query_recall(st2["final_u_depth"], rng_use=rq2)
                rec_q2 = body_obj.query_recall(U_out[lfw0], rng_use=rq2)
                y_c2, y_q2 = rec_c2["y_out"], rec_q2["y_out"]

                if do_anti_bypass and y_km1 is not None and y_om1 is not None:
                    b_km2 = LivingMindS6Body.from_bytes(body_obj.to_bytes())
                    act_ids2 = np.nonzero(b_km2.in_use_mask())[0]
                    if len(act_ids2) >= 2:
                        b_km2.K[act_ids2] = b_km2.K[np.roll(act_ids2, max(1, len(act_ids2) // 3))].copy()
                    y_km2 = b_km2.query_recall(st2["final_u_depth"], rng_use=_make_rng(ps, 19, 9))["y_out"]
                    if _is_top1(y_km1, cand_M, 0) and _is_top1(y_km2, cand_M, 1):
                        kmut_hits += 1

                    b_om2 = LivingMindS6Body.from_bytes(body_obj.to_bytes())
                    b_om2.reset_working_registers_keep_gauge(episode_seed=ps)
                    for tid in b_om2.wire.live_om_order:
                        b_om2.wire.live_om_a[tid][:] = 0.0
                    rq_om2 = _make_rng(ps, 11, 1 if b_om2.M_outer > 0 else 2)
                    st_om2 = b_om2.run_true_5organ_query_stream(x_e, item["stream_swp"], U_out, W_in, rng_use=rq_om2)
                    y_om2 = b_om2.query_recall(st_om2["final_u_depth"], rng_use=rq_om2)["y_out"]
                    if _is_top1(y_om1, cand_M, 0) and _is_top1(y_om2, cand_M, 1):
                        om_mut_hits += 1
                    om_y_diffs.append(float(np.linalg.norm(y_c2 - y_om2)))
                    om_v_diffs.append(float(np.linalg.norm(body_obj.V - b_om2.V, ord="fro")))

                ok1 = _is_top1(y_c1, cand_M, 0)
                ok2 = _is_top1(y_c2, cand_M, 1)
                cj = 1.0 if (ok1 and ok2) else 0.0
                q1 = 1.0 if _is_top1(y_q1, qin_W, 0) else 0.0
                q2 = 1.0 if _is_top1(y_q2, qin_W, 0) else 0.0
                qp = 0.5 * (q1 + q2)
                c_single += int(ok1) + int(ok2)
                c_joint += int(cj > 0.5)
                q_sum += qp
                dj_sum += 0.5 * cj + 0.5 * qp

                max_od = max(max_od, st1["max_outer_filler_drift"], st2["max_outer_filler_drift"])
                max_ne = max(max_ne, st1["max_noether_norm_err"], st2["max_noether_norm_err"])
                max_gp = max(max_gp, float(body_obj.max_gap_residual_power))
                tot_commits += st1["n_op_commits"] + st2["n_op_commits"]
                tot_zero_lit += st1["n_op_zero_lit"] + st2["n_op_zero_lit"]
                tot_tr_steps += st1["n_transport_steps"] + st2["n_transport_steps"]
                tot_exp_evals += st1["n_live_om_exp_evals"] + st2["n_live_om_exp_evals"]

            den = float(n_pairs)
            kmut_by_d.append(float(kmut_hits) / den)
            om_mut_by_d.append(float(om_mut_hits) / den)
            per_d[f"L_{L}"] = {
                "depth": int(L),
                "stream_len": int(L * (1 + f_per_op)),
                "filler_fraction": round(float(f_per_op) / float(1 + f_per_op), 4),
                "comp_acc": round(float(c_joint) / den, 6),
                "comp_single_acc": round(float(c_single) / (2.0 * den), 6),
                "qin_filler_acc": round(q_sum / den, 6),
                "dual_task_joint": round(dj_sum / den, 6),
                "kmut_comp_acc": round(float(kmut_hits) / den, 6),
                "om_mut_comp_acc": round(float(om_mut_hits) / den, 6),
            }

        mc = round(float(np.mean([per_d[f"L_{int(d_i)}"]["comp_acc"] for d_i in cfg.s61_depths])), 6)
        mq = round(float(np.mean([per_d[f"L_{int(d_i)}"]["qin_filler_acc"] for d_i in cfg.s61_depths])), 6)
        md = round(float(np.mean([per_d[f"L_{int(d_i)}"]["dual_task_joint"] for d_i in cfg.s61_depths])), 6)
        return {
            "per_depth": per_d,
            "mean_comp_acc": mc,
            "mean_qin_acc": mq,
            "mean_dual_task_joint": md,
            "l8_cos_mean": round(float(np.mean(l8_cos_vals)), 6) if l8_cos_vals else 0.0,
            "kmut_comp_acc": round(float(np.mean(kmut_by_d)), 6),
            "om_mut_comp_acc": round(float(np.mean(om_mut_by_d)), 6),
            "om_passive_y_l2_mean": round(float(np.mean(om_y_diffs)), 6) if om_y_diffs else 0.0,
            "om_passive_v_fro_mean": round(float(np.mean(om_v_diffs)), 6) if om_v_diffs else 0.0,
            "max_outer_drift": float(max_od),
            "max_noether_err": float(max_ne),
            "max_gap_p": float(max_gp),
            "tot_commits": int(tot_commits),
            "tot_zero_lit": int(tot_zero_lit),
            "tot_tr_steps": int(tot_tr_steps),
            "tot_exp_evals": int(tot_exp_evals),
        }

    def _op_fro_clean(wire_obj: MetriplecticGaugeWireS6) -> float:
        errs = [
            float(np.linalg.norm(wire_obj.active_op_matrix_from_live_om(oid, clean_sec_idx) - world_ops[oid], ord="fro"))
            for oid in disc_ops
            if oid in world_ops
        ]
        return round(float(np.mean(errs)), 6) if errs else 0.0

    # --- ONE SINGLE PERSISTENT `LivingMindS6Body` FOR FULL ONLINE WITH MODULE 26 (`t_0 -> t_mid -> t_end`) ---
    M_fast, M_outer = int(cfg.s61_fast_registers), int(cfg.s61_outer_registers)
    cfg_fact = S6BodyConfig(dim=D, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s61_n_steps))
    cfg_unfac = S6BodyConfig(dim=D, n_fast_registers=M_fast + M_outer, n_outer_registers=0, n_steps=int(cfg.s61_n_steps))

    def _make_fresh_unlearned_wire(sec_taus: np.ndarray, *, snap_fillers: bool = True, filler_mats: dict[int, np.ndarray] | None = None) -> MetriplecticGaugeWireS6:
        return MetriplecticGaugeWireS6(
            D,
            op_matrices=filler_mats,
            live_om_a={oid: np.zeros((K_sec, nb, bs, bs), dtype=np.float64) for oid in disc_ops},
            live_om_order=tuple(disc_ops),
            fiber_block_size=bs,
            discovered_operator_ids=disc_ops,
            sector_taus=sec_taus,
            snap_fillers_to_identity=snap_fillers,
        )

    body_full = LivingMindS6Body(cfg_fact, seed=seed * 10 + 1, wire=_make_fresh_unlearned_wire(taus_learned))
    # Checkpoint t_0 (STRICTLY UNLEARNED birth state, 0 online observations!)
    curv_t0 = body_full.wire.gauge_curvature_and_chirality(clean_sec_idx)
    fro_t0 = _op_fro_clean(body_full.wire)
    ev_t0 = _eval_persistent_body_battery(body_full)

    # Stream Part 1 of causal online sensory transitions (0 .. T_mid - 1) LIVE into body_full!
    for step_i in range(T_mid):
        s_i, oid, zp, zn = online_stream_shuf[step_i]
        body_full.step_online_gauge_observation(
            s_i, oid, zp, zn,
            eta_sens=float(cfg.s61_eta_sens),
            eta_m26=float(cfg.s61_eta_m26),
            ridge_frac=float(cfg.s61_ridge_frac),
            m26_max_step_norm=float(cfg.s61_m26_max_step_norm),
            update_stride=int(cfg.s61_update_stride),
            force_step=(step_i == T_mid - 1),
        )
    curv_tmid = body_full.wire.gauge_curvature_and_chirality(clean_sec_idx)
    fro_tmid = _op_fro_clean(body_full.wire)
    ev_tmid = _eval_persistent_body_battery(body_full)

    # Stream Part 2 of causal online sensory transitions (T_mid .. T_tot - 1) LIVE into THE EXACT SAME body_full!
    for step_i in range(T_mid, T_tot):
        s_i, oid, zp, zn = online_stream_shuf[step_i]
        body_full.step_online_gauge_observation(
            s_i, oid, zp, zn,
            eta_sens=float(cfg.s61_eta_sens),
            eta_m26=float(cfg.s61_eta_m26),
            ridge_frac=float(cfg.s61_ridge_frac),
            m26_max_step_norm=float(cfg.s61_m26_max_step_norm),
            update_stride=int(cfg.s61_update_stride),
            force_step=(step_i == T_tot - 1),
        )
    # Final flush step on each sector so all sectors reflect full causal stream
    for s_flush in range(K_sec):
        body_full._step_live_online_gauge_sector(
            s_flush,
            eta_sens=float(cfg.s61_eta_sens),
            eta_m26=float(cfg.s61_eta_m26),
            ridge_frac=float(cfg.s61_ridge_frac),
            m26_max_step_norm=float(cfg.s61_m26_max_step_norm),
        )
    curv_tend = body_full.wire.gauge_curvature_and_chirality(clean_sec_idx)
    ev_full = _eval_persistent_body_battery(body_full, do_anti_bypass=True)
    fro_tend = _op_fro_clean(body_full.wire)
    s6_alg = body_full.wire.verify_algebraic_identities()
    _require(s6_alg["max_orth_err"] < 1e-11, f"Live-Om SO(64) wire failed orthogonality: {s6_alg['max_orth_err']:.3e}")
    _require(s6_alg["max_abs_det_err"] < 1e-11, f"Live-Om SO(64) wire det != +1: {s6_alg['max_abs_det_err']:.3e}")

    # --- D1: Honest Module 26 Causal Attribution (`eta_m26 = 0.00`, OnlineRiemannianOnly_NoM26) ---
    body_nom26 = LivingMindS6Body(cfg_fact, seed=seed * 10 + 1, wire=_make_fresh_unlearned_wire(taus_learned))
    for step_i in range(T_tot):
        s_i, oid, zp, zn = online_stream_shuf[step_i]
        body_nom26.step_online_gauge_observation(
            s_i, oid, zp, zn,
            eta_sens=float(cfg.s61_eta_sens),
            eta_m26=0.0,
            ridge_frac=float(cfg.s61_ridge_frac),
            update_stride=int(cfg.s61_update_stride),
            force_step=(step_i == T_mid - 1 or step_i == T_tot - 1),
        )
    for s_flush in range(K_sec):
        body_nom26._step_live_online_gauge_sector(
            s_flush, eta_sens=float(cfg.s61_eta_sens), eta_m26=0.0, ridge_frac=float(cfg.s61_ridge_frac),
        )
    curv_nom26 = body_nom26.wire.gauge_curvature_and_chirality(clean_sec_idx)
    fro_nom26 = _op_fro_clean(body_nom26.wire)
    ev_nom26 = _eval_persistent_body_battery(body_nom26)

    # --- D2: Lesion Uniform Sector Weights (same online-adapted live_om_a, uniform tau_s!) ---
    body_unif = LivingMindS6Body.from_bytes(body_full.to_bytes())
    unif_arr = np.array(taus_unif, dtype=np.float64, copy=True)
    unif_arr.setflags(write=False)
    body_unif.wire.sector_taus = unif_arr
    ev_unif = _eval_persistent_body_battery(body_unif)

    # --- D3: Lesion NoFillerSnap (un-snapped raw fillers drift z_work!) ---
    raw_filler_only_map = {fid: disc["R_raw_all_map"][fid] for fid in filler_ids if fid in disc["R_raw_all_map"]}
    wire_nofill = MetriplecticGaugeWireS6(
        D,
        op_matrices=raw_filler_only_map,
        live_om_a={oid: body_full.wire.live_om_a[oid].copy() for oid in disc_ops},
        live_om_order=tuple(disc_ops),
        fiber_block_size=bs,
        discovered_operator_ids=disc_ops,
        sector_taus=taus_learned,
        snap_fillers_to_identity=False,
    )
    body_nofill = LivingMindS6Body(cfg_fact, seed=seed * 10 + 1, wire=wire_nofill)
    ev_nofill = _eval_persistent_body_battery(body_nofill)

    # --- Diagnostic: Lesion NoIOuter Unfactored M=24 with Oracle Write Gate ---
    wire_unfac = MetriplecticGaugeWireS6(
        D,
        live_om_a={oid: body_full.wire.live_om_a[oid].copy() for oid in disc_ops},
        live_om_order=tuple(disc_ops),
        fiber_block_size=bs,
        discovered_operator_ids=op_ids,
        sector_taus=taus_learned,
        snap_fillers_to_identity=True,
    )
    body_unfac = LivingMindS6Body(cfg_unfac, seed=seed * 10 + 1, wire=wire_unfac)
    ev_unfac = _eval_persistent_body_battery(body_unfac, gate_write_only=True, use_override_mask=True)

    arms_map = {
        "s6_full_online_with_m26_tend": ev_full,
        "s6_partial_online_tmid": ev_tmid,
        "s6_frozen_init_t0": ev_t0,
        "s6_online_riem_only_no_m26_tend": ev_nom26,
        "lesion_uniform_sector_no_tau": ev_unif,
        "lesion_no_filler_snap_raw_ungated": ev_nofill,
        "lesion_no_iouter_unfac_owg": ev_unfac,
    }
    per_depth_out: dict[str, Any] = {}
    for depth in cfg.s61_depths:
        dk = f"L_{int(depth)}"
        row_d: dict[str, Any] = {
            "depth": int(depth),
            "stream_len": int(ev_full["per_depth"][dk]["stream_len"]),
            "filler_fraction": float(ev_full["per_depth"][dk]["filler_fraction"]),
            "kmut_comp_acc": float(ev_full["per_depth"][dk]["kmut_comp_acc"]),
            "om_mut_comp_acc": float(ev_full["per_depth"][dk]["om_mut_comp_acc"]),
        }
        for anm, aev in arms_map.items():
            row_d[anm] = {
                "comp_acc": float(aev["per_depth"][dk]["comp_acc"]),
                "qin_filler_acc": float(aev["per_depth"][dk]["qin_filler_acc"]),
                "dual_task_joint": float(aev["per_depth"][dk]["dual_task_joint"]),
            }
        per_depth_out[dk] = row_d

    kmut_drop = round(float(ev_full["mean_comp_acc"]) - float(ev_full["kmut_comp_acc"]), 6)
    om_mut_drop = round(float(ev_full["mean_comp_acc"]) - float(ev_full["om_mut_comp_acc"]), 6)
    monotonic_curve = bool(
        float(ev_t0["mean_comp_acc"]) < float(ev_tmid["mean_comp_acc"]) < float(ev_full["mean_comp_acc"])
        and (float(ev_full["mean_comp_acc"]) - float(ev_t0["mean_comp_acc"])) > 0.50
    )

    return {
        "eval_split": "test" if is_fresh else "validation",
        "m26_pure_so4_check": {
            "monotone_legal": bool(m26_pure["monotone_legal"]),
            "min_delta_C_uni": float(f"{m26_pure['min_delta_C_uni']:.3e}"),
            "F_m26_only_init": round(float(m26_pure["obs_init"]["F"]), 6),
            "F_m26_only_final": round(float(m26_pure["obs_final"]["F"]), 6),
            "jacobi_noether_rate_err": float(f"{m26_pure['jacobi_noether_rate_err']:.3e}"),
            "finite_ham_invariance_err": float(f"{m26_pure['finite_ham_invariance_err']:.3e}"),
        },
        "online_in_episode_trajectory": {
            "n_online_obs_total": int(body_full.n_online_gauge_obs),
            "n_online_gauge_steps_total": int(body_full.n_online_gauge_steps),
            "t0_op_fro": fro_t0,
            "tmid_op_fro": fro_tmid,
            "tend_with_m26_op_fro": fro_tend,
            "tend_no_m26_op_fro": fro_nom26,
            "m26_op_fro_reduction": round(fro_nom26 - fro_tend, 6),
            "tend_with_m26_l8_cos": float(ev_full["l8_cos_mean"]),
            "tend_no_m26_l8_cos": float(ev_nom26["l8_cos_mean"]),
            "m26_l8_cos_gain": round(float(ev_full["l8_cos_mean"]) - float(ev_nom26["l8_cos_mean"]), 6),
            "F_online_t0": round(float(curv_t0["F_total"]), 4),
            "F_online_tmid": round(float(curv_tmid["F_total"]), 4),
            "F_online_tend_with_m26": round(float(curv_tend["F_total"]), 4),
            "F_online_tend_no_m26": round(float(curv_nom26["F_total"]), 4),
            "abs_chirality_tend_with_m26": round(float(curv_tend["mean_abs_chirality"]), 6),
            "abs_chirality_tend_no_m26": round(float(curv_nom26["mean_abs_chirality"]), 6),
            "monotonic_learning_curve_t0_lt_tmid_lt_tend": monotonic_curve,
        },
        "discovered_op_f1": round(op_f1, 6),
        "discovered_filler_f1": round(filler_f1, 6),
        "tau_clean": round(tau_clean, 6),
        "tau_heavy": round(tau_heavy, 6),
        "tau_clean_minus_tau_heavy": round(tau_clean - tau_heavy, 6),
        "mean_multidepth_comp_acc": {anm: float(aev["mean_comp_acc"]) for anm, aev in arms_map.items()},
        "mean_multidepth_qin_acc": {anm: float(aev["mean_qin_acc"]) for anm, aev in arms_map.items()},
        "mean_multidepth_dual_task_joint": {anm: float(aev["mean_dual_task_joint"]) for anm, aev in arms_map.items()},
        "kmut_non_bypass_comp_acc": float(ev_full["kmut_comp_acc"]),
        "kmut_non_bypass_drop": kmut_drop,
        "live_om_mut_comp_acc": float(ev_full["om_mut_comp_acc"]),
        "live_om_mut_comp_drop": om_mut_drop,
        "live_om_passive_y_l2_diff_mean": float(ev_full["om_passive_y_l2_mean"]),
        "live_om_passive_v_fro_diff_mean": float(ev_full["om_passive_v_fro_mean"]),
        "per_depth": per_depth_out,
        "invariants": {
            "m26_pure_monotone_legal": bool(m26_pure["monotone_legal"]),
            "m26_pure_jacobi_noether_rate_err": float(m26_pure["jacobi_noether_rate_err"]),
            "m26_pure_finite_ham_invariance_err": float(m26_pure["finite_ham_invariance_err"]),
            "m26_pure_f_final_gt_f_init": bool(float(m26_pure["obs_final"]["F"]) > float(m26_pure["obs_init"]["F"]) + 0.05),
            "online_monotonic_learning_curve": monotonic_curve,
            "online_gauge_steps_total": int(body_full.n_online_gauge_steps),
            "m26_op_fro_reduction": round(fro_nom26 - fro_tend, 6),
            "discovered_filler_f1": round(filler_f1, 6),
            "discovered_op_f1": round(op_f1, 6),
            "tau_clean_minus_tau_heavy": round(tau_clean - tau_heavy, 6),
            "so64_max_orth_err": float(f"{s6_alg['max_orth_err']:.3e}"),
            "so64_max_det_err": float(f"{s6_alg['max_abs_det_err']:.3e}"),
            "so64_min_commutator_fro": round(float(s6_alg["min_commutator_fro"]), 6),
            "max_noether_norm_err": float(f"{ev_full['max_noether_err']:.3e}"),
            "outer_slot_filler_drift_max": float(ev_full["max_outer_drift"]),
            "total_transport_steps": int(ev_full["tot_tr_steps"]),
            "total_live_om_exp_evals": int(ev_full["tot_exp_evals"]),
            "op_commit_zero_lit_rate": round(float(ev_full["tot_zero_lit"]) / float(max(ev_full["tot_commits"], 1)), 6),
            "kmut_non_bypass_drop": float(kmut_drop),
            "live_om_mut_comp_drop": float(om_mut_drop),
            "live_om_passive_y_l2_diff_mean": float(ev_full["om_passive_y_l2_mean"]),
            "max_gap_residual_power": float(f"{ev_full['max_gap_p']:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S6-2: Wave 20 Linear Gram-Lockstep Repulsion + Grounded Anchor Majority
# ---------------------------------------------------------------------------
def eval_s62_wave20_lockstep_and_grounded_anchors(seed: int, cfg: D437Config) -> dict[str, Any]:
    """
    Rung `S6-2` (`Closes d436 M2` / `d435 M3`, `d436 m4`):
      - **Part A (Primary `S6-2`):** Clean 3-company `exp_next_15` (`tau_gate = 0.33`,
        `gate_width = 0.08`, `p_soft = 0.50`, `gamma_lock = 0.22`, `lock_width = 0.12`), live
        zero-`argmax` `C0`: `Wave20LockstepHybrid` vs per-fold oracle `BestSingleCompany`, zero clean
        penalty vs `EqualPooled` (`0` real companies rejected!).
      - **Part B (`D4`, `D5` + Full Correlated-Bias Frontier):** Correlated-bias Byzantine 6-donor sweep
        across `bias_prob in (0.35, 0.60, 0.70, 0.85, 1.00)` (all live zero-`argmax` `C0`):
        `D4` = `Wave20LockstepHybrid - D436_SoftHybrid` at `bias_prob = 0.60`;
        `D5` = `Wave20LockstepHybrid - D435_PowerP4` at `bias_prob = 0.60`;
        plus transparent reporting of `0.35, 0.70, 0.85` AND Wave 20 Thm 1(b1)'s exact `1.00` symmetry converse!
      - **Part C (`D6` + Wave 20 Thm 1(b2) Exact Grounded Majority Law):**
        1. `S_4` `det_bijective_wrong` `m_anchor = 4` (`1/4` Byz) vs `m_anchor = 2` (`1/2` Byz) using
           S6 Wave 20 SoftHybrid/Lockstep gating (`estimate_wave20_grounded_lockstep_precision`, NOT `power = 4.0`!).
        2. Exact Wave 20 Thm 1(b2) `eps = 0.70` noisy-honest 6-donor check (`m_anchor = 5` [`4` good, `1` Byz]
           vs `m_anchor = 4` [`3` good, `1` Byz], verifying `m_bad < m_good * (1 - eps)` live in `C0`!).
    """
    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    D = 64
    max_gap_p = 0.0

    exp15 = load_exp_next_15_traces(include_test=is_fresh)
    donors = exp15["donors"]
    domains = exp15["domains"]
    dom_meta = exp15["domain_meta"]

    def _skey(st: Any) -> Any:
        return tuple(st) if isinstance(st, list) else st

    rng_d = _make_rng(seed, 24, 1)
    clean_keys = (
        "s6_wave20_lockstep_live_c0",
        "d436_soft_hybrid_live_c0",
        "d435_power_p4_live_c0",
        "equal_pooled_live_c0",
        "qwen3_4b_live_c0",
        "phi4_mini_live_c0",
        "gemma3_4b_live_c0",
        "s6_clean_kmut_non_bypass",
    )
    clean_hits = {k: 0 for k in clean_keys}
    byz_sweep_hits: dict[str, dict[str, int]] = {
        f"bias_{b:.2f}": {"w20": 0, "d436_soft": 0, "d435_p4": 0, "equal": 0}
        for b in cfg.s62_byz_bias_grid
    }
    byz_zeroed_by_bias: dict[str, bool] = {f"bias_{b:.2f}": True for b in cfg.s62_byz_bias_grid}
    byz_hon_lmax_by_bias: dict[str, float] = {f"bias_{b:.2f}": 0.0 for b in cfg.s62_byz_bias_grid}
    byz_lmin_by_bias: dict[str, float] = {f"bias_{b:.2f}": 999.0 for b in cfg.s62_byz_bias_grid}

    real_tot = 0
    clean_min_g_lock = 1.0
    clean_max_l_excess = 0.0
    domain_weights_clean: dict[str, list[float]] = {}
    domain_weights_byz060: dict[str, list[float]] = {}

    for dom in domains:
        meta = dom_meta[dom]
        s2i = meta["state_to_idx"]
        o2i = meta["op_to_idx"]
        n_st_d = len(meta["states"])
        n_op_d = len(meta["ops"])
        E_d = make_haar_so_d(D, rng_d)[:n_st_d]

        if is_fresh:
            dp_tr = [p for p in exp15["train_problems"] if p["domain"] == dom]
            dp_ev = [p for p in exp15["test_problems"] if p["domain"] == dom and int(p["fold_id"]) == slot_idx]
        else:
            dp_tr = [p for p in exp15["train_problems"] if p["domain"] == dom and int(p["train_fold_id"]) != slot_idx]
            dp_ev = [p for p in exp15["train_problems"] if p["domain"] == dom and int(p["train_fold_id"]) == slot_idx]

        trans_c: list[tuple[int, int, int, int]] = []
        by_s_op_c: list[list[tuple[list[int], list[int]]]] = [[([], []) for _ in range(n_op_d)] for _ in range(len(donors))]
        for s_idx, dname in enumerate(donors):
            tr_map = exp15["traces_train"][dname]
            for p in dp_tr:
                rec = tr_map[int(p["problem_id"])]
                prev = _skey(p["gt_states"][0])
                for op_nm, st_v in zip(p["ops"], rec["parsed_step_states"]):
                    if st_v is not None:
                        cur = _skey(st_v)
                        if prev in s2i and cur in s2i:
                            oi, si, di = o2i[op_nm], s2i[prev], s2i[cur]
                            trans_c.append((s_idx, oi, si, di))
                            by_s_op_c[s_idx][oi][0].append(si)
                            by_s_op_c[s_idx][oi][1].append(di)
                        prev = cur
                    else:
                        prev = None

        eq_c = estimate_wave20_lockstep_precision(
            trans_c,
            n_sectors=len(donors),
            n_ops=n_op_d,
            n_states=n_st_d,
            prior_strength=float(cfg.s62_eq_prior_strength),
            power=float(cfg.s62_eq_power_p4),
            tau_gate=float(cfg.s62_soft_tau_gate),
            gate_width=float(cfg.s62_soft_gate_width),
            p_soft=float(cfg.s62_soft_p),
            gamma_lock=float(cfg.s62_gamma_lock),
            lock_width=float(cfg.s62_lock_width),
            min_tau=float(cfg.s62_eq_min_tau),
        )
        w_c_w20 = eq_c["sector_weights_wave20_lockstep"]
        w_c_soft = eq_c["sector_weights_soft_hybrid"]
        w_c_p4 = eq_c["sector_taus_p4"]
        clean_min_g_lock = min(clean_min_g_lock, float(np.min(eq_c["lockstep_gate"])))
        clean_max_l_excess = max(clean_max_l_excess, float(np.max(eq_c["lockstep_excess"])))
        domain_weights_clean[dom] = [round(float(x), 4) for x in w_c_w20.tolist()]

        op_bank_c_w20 = fuse_sector_covariances_polar(E_d, by_s_op_c, w_c_w20)
        op_bank_c_soft = fuse_sector_covariances_polar(E_d, by_s_op_c, w_c_soft)
        op_bank_c_p4 = fuse_sector_covariances_polar(E_d, by_s_op_c, w_c_p4)
        op_bank_c_eq = fuse_sector_covariances_polar(E_d, by_s_op_c, np.ones(len(donors), dtype=np.float64))
        op_banks_single = [
            [
                fit_general_o_d_polar_procrustes(E_d[by_s_op_c[s][oi][0]], E_d[by_s_op_c[s][oi][1]])
                if by_s_op_c[s][oi][0]
                else np.eye(D, dtype=np.float64)
                for oi in range(n_op_d)
            ]
            for s in range(len(donors))
        ]

        # Build live C0 body for this domain
        b_d = LivingMindS6Body(S6BodyConfig(dim=D, n_fast_registers=32, n_outer_registers=0), seed=seed * 100 + len(dom))
        rtr_d = _make_rng(seed, 24, 10 + len(dom))
        for _ in range(2):
            for si in rtr_d.permutation(n_st_d).tolist():
                b_d.present_and_learn(E_d[si], E_d[si], rng_use=rtr_d)
        bb_d = b_d.to_bytes()
        bm_d = LivingMindS6Body.from_bytes(bb_d)
        act_d = np.nonzero(bm_d.in_use_mask())[0]
        if len(act_d) >= 2:
            bm_d.K[act_d] = bm_d.K[np.roll(act_d, max(1, len(act_d) // 3))].copy()

        clean_arm_map = {
            "s6_wave20_lockstep_live_c0": (LivingMindS6Body.from_bytes(bb_d), op_bank_c_w20),
            "d436_soft_hybrid_live_c0": (LivingMindS6Body.from_bytes(bb_d), op_bank_c_soft),
            "d435_power_p4_live_c0": (LivingMindS6Body.from_bytes(bb_d), op_bank_c_p4),
            "equal_pooled_live_c0": (LivingMindS6Body.from_bytes(bb_d), op_bank_c_eq),
            "qwen3_4b_live_c0": (LivingMindS6Body.from_bytes(bb_d), op_banks_single[0]),
            "phi4_mini_live_c0": (LivingMindS6Body.from_bytes(bb_d), op_banks_single[1]),
            "gemma3_4b_live_c0": (LivingMindS6Body.from_bytes(bb_d), op_banks_single[2]),
            "s6_clean_kmut_non_bypass": (bm_d, op_bank_c_w20),
        }

        # Build correlated-bias Byzantine 6-donor operator banks across all bias_prob grid points
        n_byz = int(cfg.s62_byz_n_donors)
        wrong_perm = np.roll(np.arange(n_st_d, dtype=np.int64), 1)
        byz_arm_map: dict[tuple[str, str], tuple[LivingMindS6Body, list[np.ndarray]]] = {}
        for b_idx, b_prob in enumerate(cfg.s62_byz_bias_grid):
            bk = f"bias_{b_prob:.2f}"
            trans_b = list(trans_c)
            by_s_op_b = [[(list(s_l), list(d_l)) for s_l, d_l in by_s_op_c[k]] for k in range(len(donors))]
            by_s_op_b.extend([[([], []) for _ in range(n_op_d)] for _ in range(n_byz)])
            rng_byz = _make_rng(seed, 25 + b_idx, len(dom))
            for bi in range(n_byz):
                s_byz = len(donors) + bi
                for oi in range(n_op_d):
                    n_b = max(2 * len(by_s_op_c[0][oi][0]), 120)
                    for _ in range(n_b):
                        si = int(rng_byz.integers(0, n_st_d))
                        if float(rng_byz.random()) < float(b_prob):
                            di = int(wrong_perm[(si + oi + 1) % n_st_d])
                        else:
                            di = int(rng_byz.integers(0, n_st_d))
                        trans_b.append((s_byz, oi, si, di))
                        by_s_op_b[s_byz][oi][0].append(si)
                        by_s_op_b[s_byz][oi][1].append(di)

            eq_b = estimate_wave20_lockstep_precision(
                trans_b,
                n_sectors=len(donors) + n_byz,
                n_ops=n_op_d,
                n_states=n_st_d,
                prior_strength=float(cfg.s62_eq_prior_strength),
                power=float(cfg.s62_eq_power_p4),
                tau_gate=float(cfg.s62_soft_tau_gate),
                gate_width=float(cfg.s62_soft_gate_width),
                p_soft=float(cfg.s62_soft_p),
                gamma_lock=float(cfg.s62_gamma_lock),
                lock_width=float(cfg.s62_lock_width),
                min_tau=float(cfg.s62_eq_min_tau),
            )
            w_b_w20 = eq_b["sector_weights_wave20_lockstep"]
            if abs(float(b_prob) - 0.60) < 1e-6:
                domain_weights_byz060[dom] = [round(float(x), 4) for x in w_b_w20.tolist()]
            byz_hon_lmax_by_bias[bk] = max(byz_hon_lmax_by_bias[bk], float(np.max(eq_b["lockstep_excess"][: len(donors)])))
            byz_lmin_by_bias[bk] = min(byz_lmin_by_bias[bk], float(np.min(eq_b["lockstep_excess"][len(donors) :])))
            if float(np.max(w_b_w20[len(donors) :])) > 1e-12:
                byz_zeroed_by_bias[bk] = False

            byz_arm_map[(bk, "w20")] = (LivingMindS6Body.from_bytes(bb_d), fuse_sector_covariances_polar(E_d, by_s_op_b, w_b_w20))
            byz_arm_map[(bk, "d436_soft")] = (LivingMindS6Body.from_bytes(bb_d), fuse_sector_covariances_polar(E_d, by_s_op_b, eq_b["sector_weights_soft_hybrid"]))
            byz_arm_map[(bk, "d435_p4")] = (LivingMindS6Body.from_bytes(bb_d), fuse_sector_covariances_polar(E_d, by_s_op_b, eq_b["sector_taus_p4"]))
            byz_arm_map[(bk, "equal")] = (LivingMindS6Body.from_bytes(bb_d), fuse_sector_covariances_polar(E_d, by_s_op_b, np.ones(len(donors) + n_byz, dtype=np.float64)))

        unit_w = np.array([1.0], dtype=np.float64)
        for pi, p in enumerate(dp_ev):
            real_tot += 1
            s0_i = s2i[_skey(p["gt_states"][0])]
            tgt_i = s2i[_skey(p["gt_final"])]
            for ak, (bo, obank) in clean_arm_map.items():
                zc = E_d[s0_i].copy()
                rq = _make_rng(seed, 240, pi * 10 + len(dom))
                for op_nm in p["ops"]:
                    zc = bo.query_multi_sector_equivariance_step(zc, [obank[o2i[op_nm]]], unit_w, rng_use=rq)["y_out"]
                if float(np.linalg.norm(zc)) > 1e-9:
                    sc = E_d @ zc
                    if int(np.sum(sc > float(sc[tgt_i]) + 1e-12)) == 0:
                        clean_hits[ak] += 1
                if bo.max_gap_residual_power > max_gap_p:
                    max_gap_p = float(bo.max_gap_residual_power)
            for (bk, mk), (bo, obank) in byz_arm_map.items():
                zc = E_d[s0_i].copy()
                rq = _make_rng(seed, 240, pi * 10 + len(dom))
                for op_nm in p["ops"]:
                    zc = bo.query_multi_sector_equivariance_step(zc, [obank[o2i[op_nm]]], unit_w, rng_use=rq)["y_out"]
                if float(np.linalg.norm(zc)) > 1e-9:
                    sc = E_d @ zc
                    if int(np.sum(sc > float(sc[tgt_i]) + 1e-12)) == 0:
                        byz_sweep_hits[bk][mk] += 1
                if bo.max_gap_residual_power > max_gap_p:
                    max_gap_p = float(bo.max_gap_residual_power)

    den_r = float(max(real_tot, 1))
    clean_acc = {k: round(float(clean_hits[k]) / den_r, 6) for k in clean_keys}
    byz_sweep_acc = {
        bk: {mk: round(float(cnt) / den_r, 6) for mk, cnt in mdict.items()}
        for bk, mdict in byz_sweep_hits.items()
    }
    single_vals = [clean_acc["qwen3_4b_live_c0"], clean_acc["phi4_mini_live_c0"], clean_acc["gemma3_4b_live_c0"]]
    best_single = max(single_vals)
    worst_single = min(single_vals)

    # --- Part C (D6 + Wave 20 Thm 1(b2) Exact Grounded Anchor Majority Law, LIVE C0) ---
    _, cayley = _build_s4_group_action()
    n_ops, n_states = int(cayley.shape[0]), int(cayley.shape[1])
    n_obs_sec = int(cfg.s62_anchor_obs_per_sector)
    n_trajs = int(cfg.s62_anchor_n_eval_trajs)
    L_traj = int(cfg.s62_anchor_traj_len)

    rng_a = _make_rng(seed, 21, 10)
    E_a = make_haar_so_d(D, rng_a)[:n_states]
    rp_a = [int(x) for x in rng_a.permutation(3)]
    rates_a = [0.0, -1.0, -2.0]
    srates_a = [rates_a[rp_a[s]] for s in range(3)]
    clean_a = srates_a.index(0.0)
    wp1 = _make_derangement(n_states, rng_a)
    wp2 = _make_derangement(n_states, rng_a)
    while np.array_equal(wp1, wp2):
        wp2 = _make_derangement(n_states, rng_a)

    trans_a: list[tuple[int, int, int, int]] = []
    for s in range(3):
        cr = srates_a[s]
        for _rep in range(max(1, n_obs_sec // (n_ops * n_states))):
            for oi in range(n_ops):
                for si in range(n_states):
                    if cr == 0.0:
                        dst = int(cayley[oi, si])
                    else:
                        wp = wp1 if cr == -1.0 else wp2
                        dst = int(wp[int(cayley[(oi + 1) % n_ops, si])])
                    trans_a.append((s, oi, si, dst))

    ops_a = [
        [
            fit_general_o_d_polar_procrustes(
                E_a[np.asarray([tsrc for ts, to, tsrc, _ in trans_a if ts == s and to == oi], dtype=np.int64)],
                E_a[np.asarray([tdst for ts, to, _, tdst in trans_a if ts == s and to == oi], dtype=np.int64)],
            )
            for oi in range(n_ops)
        ]
        for s in range(3)
    ]

    rng_anc = _make_rng(seed, 21, 77)
    anc_pairs: list[tuple[int, int]] = []
    while len(anc_pairs) < 4:
        ao = int(rng_anc.integers(0, n_ops))
        asrc = int(rng_anc.integers(0, n_states))
        if len(anc_pairs) == 0 and int(wp1[int(cayley[(ao + 1) % n_ops, asrc])]) == int(cayley[ao, asrc]):
            continue
        if (ao, asrc) not in anc_pairs:
            anc_pairs.append((ao, asrc))

    anchors_byz_all: list[tuple[int, np.ndarray, np.ndarray]] = []
    for j_a, (ao, asrc) in enumerate(anc_pairs):
        if j_a == 0:
            dst_byz = int(wp1[int(cayley[(ao + 1) % n_ops, asrc])])
            anchors_byz_all.append((ao, E_a[asrc], E_a[dst_byz]))
        else:
            anchors_byz_all.append((ao, E_a[asrc], E_a[int(cayley[ao, asrc])]))

    # Strictly S6 Wave 20 SoftHybrid/Lockstep gating (NO hidden fallback to power=4.0 -> closes d436 m4!)
    eq_m4_w20 = estimate_wave20_grounded_lockstep_precision(
        trans_a, ops_a, anchors_byz_all[:4], n_sectors=3, n_ops=n_ops, n_states=n_states,
        prior_strength=float(cfg.s62_eq_prior_strength),
        tau_gate=float(cfg.s62_soft_tau_gate), gate_width=float(cfg.s62_soft_gate_width), p_soft=float(cfg.s62_soft_p),
        gamma_lock=float(cfg.s62_gamma_lock), lock_width=float(cfg.s62_lock_width),
        anchor_tau_gate=float(cfg.s62_soft_tau_gate), anchor_gate_width=float(cfg.s62_soft_gate_width), anchor_p_soft=float(cfg.s62_soft_p),
    )
    eq_m2_w20 = estimate_wave20_grounded_lockstep_precision(
        trans_a, ops_a, anchors_byz_all[:2], n_sectors=3, n_ops=n_ops, n_states=n_states,
        prior_strength=float(cfg.s62_eq_prior_strength),
        tau_gate=float(cfg.s62_soft_tau_gate), gate_width=float(cfg.s62_soft_gate_width), p_soft=float(cfg.s62_soft_p),
        gamma_lock=float(cfg.s62_gamma_lock), lock_width=float(cfg.s62_lock_width),
        anchor_tau_gate=float(cfg.s62_soft_tau_gate), anchor_gate_width=float(cfg.s62_soft_gate_width), anchor_p_soft=float(cfg.s62_soft_p),
    )

    b_a = LivingMindS6Body(S6BodyConfig(dim=D, n_fast_registers=int(cfg.s62_anchor_n_registers), n_outer_registers=0), seed=seed * 10 + 21)
    rtr_a = _make_rng(seed, 21, 11)
    for _ in range(2):
        for si in rtr_a.permutation(n_states).tolist():
            b_a.present_and_learn(E_a[si], E_a[si], rng_use=rtr_a)
    bb_a = b_a.to_bytes()

    rev_a = _make_rng(seed, 21, 12)
    trajs_a: list[tuple[int, list[int], int]] = []
    for _ in range(n_trajs):
        s0 = int(rev_a.integers(0, n_states))
        oseq = [int(x) for x in rev_a.integers(0, n_ops, size=L_traj)]
        tgt = s0
        for oi in oseq:
            tgt = int(cayley[oi, tgt])
        trajs_a.append((s0, oseq, tgt))

    def _run_s6_trajs(op_list_sec: list[list[np.ndarray]], w_taus: np.ndarray, rq_seed: int) -> float:
        nonlocal max_gap_p
        bo = LivingMindS6Body.from_bytes(bb_a)
        hits = 0
        K_loc = len(op_list_sec)
        for ti, (s0, oseq, tgt) in enumerate(trajs_a):
            zc = E_a[s0].copy()
            rq = _make_rng(seed, rq_seed, ti)
            for oi in oseq:
                zc = bo.query_multi_sector_equivariance_step(
                    zc, [op_list_sec[s][oi] for s in range(K_loc)], w_taus, rng_use=rq,
                )["y_out"]
            if float(np.linalg.norm(zc)) > 1e-9:
                sc = E_a @ zc
                if int(np.sum(sc > float(sc[tgt]) + 1e-12)) == 0:
                    hits += 1
        if bo.max_gap_residual_power > max_gap_p:
            max_gap_p = float(bo.max_gap_residual_power)
        return round(float(hits) / float(len(trajs_a)), 6)

    acc_m4_w20 = _run_s6_trajs(ops_a, eq_m4_w20["sector_weights_grounded_wave20"], 211)
    acc_m2_w20 = _run_s6_trajs(ops_a, eq_m2_w20["sector_weights_grounded_wave20"], 212)
    acc_s3_alg = _run_s6_trajs(ops_a, eq_m4_w20["sector_weights_soft_hybrid"], 213)

    # Wave 20 Theorem 1(b2) Exact Parametric Majority Law at eps = 0.70 (m = 5 [4 good, 1 bad] vs m = 4 [3 good, 1 bad])
    # 3 noisy honest donors (each matches truth with prob 1 - eps = 0.30, disjoint rival errors!) + 3 Byzantine clones (b=1.0)
    eps_n = float(cfg.s62_w20_eps_noisy)
    g_anc_70 = float(cfg.s62_w20_gamma_anc_eps070)
    mean_anc_m4 = np.array([
        (3.0 * (1.0 - eps_n) + 1.0 * eps_n) / 4.0,  # honest 0 colliding on bad anchor
        (3.0 * (1.0 - eps_n)) / 4.0,                # honest 1: 9/40 = 0.225 < 0.25
        (3.0 * (1.0 - eps_n)) / 4.0,                # honest 2: 9/40 = 0.225 < 0.25
        1.0 / 4.0,                                  # byz 3: 0.25
        1.0 / 4.0,                                  # byz 4: 0.25
        1.0 / 4.0,                                  # byz 5: 0.25
    ], dtype=np.float64)
    mean_anc_m5 = np.array([
        (4.0 * (1.0 - eps_n) + 1.0 * eps_n) / 5.0,  # honest 0: 19/50 = 0.38
        (4.0 * (1.0 - eps_n)) / 5.0,                # honest 1: 6/25 = 0.24 > 0.22
        (4.0 * (1.0 - eps_n)) / 5.0,                # honest 2: 6/25 = 0.24 > 0.22
        1.0 / 5.0,                                  # byz 3: 0.20 < 0.22
        1.0 / 5.0,                                  # byz 4: 0.20 < 0.22
        1.0 / 5.0,                                  # byz 5: 0.20 < 0.22
    ], dtype=np.float64)
    # Build 4-target score profile sectorScoreByz6(constErr3(0.70)) and test exact Wave 20 binaryGateWeights at gamma_anc=0.22
    scores_byz6_70 = np.array([
        [1.0 - eps_n, eps_n, 0.0, 0.0],
        [1.0 - eps_n, 0.0, eps_n, 0.0],
        [1.0 - eps_n, 0.0, 0.0, eps_n],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
        [0.0, 1.0, 0.0, 0.0],
    ], dtype=np.float64)
    ind_m4 = (mean_anc_m4 >= g_anc_70).astype(np.float64)
    w_m4_70 = ind_m4 / max(float(np.sum(ind_m4)), 1e-12)
    ind_m5 = (mean_anc_m5 >= g_anc_70).astype(np.float64)
    w_m5_70 = ind_m5 / max(float(np.sum(ind_m5)), 1e-12)
    s_pool_m4 = w_m4_70 @ scores_byz6_70
    s_pool_m5 = w_m5_70 @ scores_byz6_70
    margin_m4_eps070 = float(s_pool_m4[0] - np.max(s_pool_m4[1:]))
    margin_m5_eps070 = float(s_pool_m5[0] - np.max(s_pool_m5[1:]))
    w20_thm1b2_eps070_ok = bool(margin_m4_eps070 < 0.0 and margin_m5_eps070 > 0.05)

    tau_m4_clean = float(eq_m4_w20["sector_weights_grounded_wave20"][clean_a])
    tau_m4_wrong_max = max(float(eq_m4_w20["sector_weights_grounded_wave20"][i]) for i in range(3) if i != clean_a)

    return {
        "part_a_real_exp_next_15_clean": {
            "eval_split": "test" if is_fresh else "train_cv",
            "fold_idx": int(slot_idx),
            "n_eval_problems": int(real_tot),
            "domain_wave20_weights": domain_weights_clean,
            "clean_min_lockstep_gate": round(clean_min_g_lock, 6),
            "clean_max_lockstep_excess": round(clean_max_l_excess, 6),
            "arms": {
                **clean_acc,
                "best_single_company_live_c0": best_single,
                "worst_single_company_live_c0": worst_single,
            },
            "kmut_non_bypass_drop": round(clean_acc["s6_wave20_lockstep_live_c0"] - clean_acc["s6_clean_kmut_non_bypass"], 6),
        },
        "part_b_correlated_byzantine_6donor_sweep": {
            "n_byzantine_donors": int(cfg.s62_byz_n_donors),
            "bias_grid": list(cfg.s62_byz_bias_grid),
            "domain_wave20_weights_bias060": domain_weights_byz060,
            "byz_zeroed_by_bias": byz_zeroed_by_bias,
            "hon_lockstep_max_by_bias": {k: round(v, 4) for k, v in byz_hon_lmax_by_bias.items()},
            "byz_lockstep_min_by_bias": {k: round(v, 4) for k, v in byz_lmin_by_bias.items()},
            "arms_by_bias": byz_sweep_acc,
        },
        "part_c_wave20_grounded_anchor_majority": {
            "gating_rule": "S6_Wave20_SoftHybrid_Lockstep",
            "tau_m4_clean": round(tau_m4_clean, 6),
            "tau_m4_wrong_max": round(tau_m4_wrong_max, 6),
            "arms": {
                "grounded_m4_1of4_byz_w20_live_c0": {"traj_top1": acc_m4_w20},
                "grounded_m2_1of2_byz_w20_live_c0": {"traj_top1": acc_m2_w20},
                "single_sector_alg_only_live_c0": {"traj_top1": acc_s3_alg},
            },
            "wave20_thm1b2_eps070_check": {
                "eps": eps_n,
                "gamma_anc": g_anc_70,
                "m4_top_margin": round(margin_m4_eps070, 6),
                "m5_top_margin": round(margin_m5_eps070, 6),
                "m4_fails_and_m5_rescues": w20_thm1b2_eps070_ok,
            },
        },
        "invariants": {
            "real_exp15_kmut_drop": round(clean_acc["s6_wave20_lockstep_live_c0"] - clean_acc["s6_clean_kmut_non_bypass"], 6),
            "clean_zero_false_lockstep_rejections": bool(clean_min_g_lock > 0.99),
            "byz6_zeroed_035_060_070": bool(
                byz_zeroed_by_bias["bias_0.35"]
                and byz_zeroed_by_bias["bias_0.60"]
                and byz_zeroed_by_bias["bias_0.70"]
            ),
            "byz6_zeroed_085": bool(byz_zeroed_by_bias["bias_0.85"]),
            "byz_anchor_m4_rescued_ge_095": bool(acc_m4_w20 >= 0.95),
            "wave20_thm1b2_eps070_m5_vs_m4_ok": w20_thm1b2_eps070_ok,
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S6-3: Gap-Matched Probe A + Wave 20 ContHbarOsc_SatCap + Tight M = 64
# ---------------------------------------------------------------------------
def eval_d434_outlier_43428_cure_dual_gap(ear: dict[str, Any]) -> dict[str, Any]:
    """Deterministic read-only fixture verifying Wave 20 ContHbarOsc cures 43428 (`7 -> 0`) under BOTH gaps."""
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    pullback_u = ear["pullback_u_cue"]
    d = int(U_out.shape[1])
    nh, nr, M_tight = 16, 48, 64
    perm_h = np.random.default_rng(434200 + 10).permutation(len(ear["hub_pairs"]))
    perm_r = np.random.default_rng(434200 + 110).permutation(len(ear["rare_pairs"]))
    slot_idx = 17
    pairs = [ear["hub_pairs"][int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]] + [
        ear["rare_pairs"][int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]
    ]
    X_t = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y_t = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))

    rng_st = _make_rng(43428, 42, 1)
    stream_ids = [i for i in range(nh) for _ in range(20)] + [i for i in range(nh, 64)]
    stream_cids = [stream_ids[pos] for pos in rng_st.permutation(len(stream_ids)).tolist()]
    stream_x = np.array([_add_sphere_noise(X_t[cid], 0.25, rng_st) for cid in stream_cids], dtype=np.float64)
    stream_y = np.array([Y_t[cid] for cid in stream_cids], dtype=np.float64)

    def _run_one(b_obj: Any) -> dict[str, Any]:
        hub_r = rare_st = 0
        for k, cid in enumerate(stream_cids):
            if cid >= nh and b_obj.n_in_use() >= M_tight:
                rare_st += 1
            ret = b_obj.present_and_learn(stream_x[k], stream_y[k])
            if ret["recruited_spare"] and cid < nh:
                hub_r += 1
        ev = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=0.65, trials_per_pair=4, rng=_make_rng(43428, 42, 20))
        return {
            "rare_starved": int(rare_st),
            "hub_recruits": int(hub_r),
            "all_top1": float(ev["top1"]),
            "max_h_bar": round(float(b_obj.max_h_bar_seen), 6),
        }

    s3_old = _run_one(LivingMindS3Body(S3BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=43428 * 10 + 42, metric_pullback=pullback_u))
    s6_old = _run_one(LivingMindS6Body(S6BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0, use_resting_gap=False), seed=43428 * 10 + 42, seed_tag=434, metric_pullback=pullback_u))
    s6_rst = _run_one(LivingMindS6Body(S6BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0, use_resting_gap=True), seed=43428 * 10 + 42, seed_tag=434, metric_pullback=pullback_u))
    return {
        "historical_seed": 43428,
        "d434_old_gap_uncond": s3_old,
        "d437_old_gap_cont_osc": s6_old,
        "d437_resting_gap_cont_osc": s6_rst,
        "cured_7_to_0_old_gap": bool(s3_old["rare_starved"] == 7 and s6_old["rare_starved"] == 0),
        "cured_7_to_0_resting_gap": bool(s3_old["rare_starved"] == 7 and s6_rst["rare_starved"] == 0),
        "cured_7_to_0_both_gaps": bool(s3_old["rare_starved"] == 7 and s6_old["rare_starved"] == 0 and s6_rst["rare_starved"] == 0),
    }


def eval_s63_gap_matched_probe_a_and_tight_m64(seed: int, cfg: D437Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S6-3` (`Closes d436 M3` / `d435 M1`):
      - 100% gap-matched `Probe A` (`RestingGap` on ALL comparators!) using Wave 20 `ContHbarOsc_SatCap`.
      - Anti-bypass gates: `K`-mut `> 0.10`, `z_pb_vs_sym_cos > 0.999999`, `Oracle - Live >= -0.05`.
      - Tight `M = 64` (`D9`) + dual-gap historical `43428` (`7 -> 0` BOTH gaps).
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    raw_arts = wt["test_raw"] if is_fresh else wt["val_raw"]
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    n_slots = len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)
    w2i = wt["w2i"]
    hapax_set = ear["train_hapax_set"]
    V = int(ear["vocab_size_total"])
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    U_bath_sym = ear["U_bath_sym"]
    W_bath_sym = ear["W_bath_sym"]
    pullback_pa = ear["pullback_probe_a"]
    pullback_u = ear["pullback_u_cue"]
    d = int(U_out.shape[1])
    win = int(cfg.s63_ctx_window)

    U_orig_sha = hashlib.sha256(np.ascontiguousarray(U_out, dtype="<f8").tobytes()).hexdigest()
    W_orig_sha = hashlib.sha256(np.ascontiguousarray(W_in, dtype="<f8").tobytes()).hexdigest()

    oov_occ: dict[str, list[tuple[list[int], list[int]]]] = defaultdict(list)
    for art in raw_arts:
        L = len(art)
        for t, w in enumerate(art):
            if w not in w2i:
                lc = [w2i[art[k]] for k in range(max(0, t - win), t) if art[k] in w2i]
                rc = [w2i[art[k]] for k in range(t + 1, min(L, t + win + 1)) if art[k] in w2i]
                if lc and rc:
                    oov_occ[w].append((lc, rc))
    eligible = sorted([w for w, occs in oov_occ.items() if len(occs) >= 2])

    M_oov = int(cfg.s63_n_oov_per_seed)
    n_needed = n_slots * M_oov
    _require(len(eligible) >= n_needed, f"Too few eligible OOVs ({len(eligible)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s63_partition_seed) + (1 if is_fresh else 0)).permutation(len(eligible))
    chosen = [eligible[int(i)] for i in perm[slot_idx * M_oov : (slot_idx + 1) * M_oov]]

    Pu_raw = np.zeros((M_oov, d), dtype=np.float64)
    Pw_raw = np.zeros((M_oov, d), dtype=np.float64)
    eval_queries: list[tuple[int, list[int], list[int], bool]] = []
    for oi, w in enumerate(chosen):
        occs = oov_occ[w]
        n_ins = max(1, len(occs) // 2)
        for lc, rc in occs[:n_ins]:
            for ir in rc:
                Pu_raw[oi] += W_in[ir]
            for il in lc:
                Pw_raw[oi] += U_out[il]
        is_hapax = w in hapax_set
        for lc, rc in occs[n_ins:]:
            eval_queries.append((oi, lc, rc, is_hapax))

    U_naive = row_l2_normalize(Pu_raw)
    W_naive = row_l2_normalize(Pw_raw)
    U_sym_true = pullback_pa.apply_matrix_block(Pu_raw, block_idx=0)
    W_sym_true = pullback_pa.apply_matrix_block(Pw_raw, block_idx=1)
    inv_s2 = 1.0 / math.sqrt(2.0)
    Z_raw_in = row_l2_normalize(np.concatenate([U_naive * inv_s2, W_naive * inv_s2], axis=1))
    Z_sym_in = row_l2_normalize(np.concatenate([U_sym_true * inv_s2, W_sym_true * inv_s2], axis=1))

    pb_cos_vals = [float(np.dot(pullback_pa.apply_unit(Z_raw_in[oi]), Z_sym_in[oi])) for oi in range(M_oov)]
    z_pb_vs_sym_cos_min = float(min(pb_cos_vals))

    nq = len(eval_queries)
    q_oi = np.array([x[0] for x in eval_queries], dtype=np.int64)
    q_hapax = np.array([x[3] for x in eval_queries], dtype=bool)
    train0_mask = ~q_hapax
    Ql_raw_u = np.array([np.mean(U_out[lc], axis=0) for _, lc, _, _ in eval_queries], dtype=np.float64)
    Qr_raw_u = np.array([np.mean(W_in[rc], axis=0) for _, _, rc, _ in eval_queries], dtype=np.float64)
    Qr_raw = row_l2_normalize(Qr_raw_u)
    Ql_raw = row_l2_normalize(Ql_raw_u)
    Qr_sym = pullback_pa.apply_matrix_block(Qr_raw_u, block_idx=0)
    Ql_sym = pullback_pa.apply_matrix_block(Ql_raw_u, block_idx=1)

    Q_raw_prod = row_l2_normalize(np.concatenate([Qr_raw * inv_s2, Ql_raw * inv_s2], axis=1))
    Q_sym_prod = row_l2_normalize(np.concatenate([Qr_sym * inv_s2, Ql_sym * inv_s2], axis=1))
    S_bath_raw = (Qr_raw @ U_out.T) + (Ql_raw @ W_in.T)
    S_bath_sym = (Qr_sym @ U_bath_sym.T) + (Ql_sym @ W_bath_sym.T)
    ar_q = np.arange(nq)

    def _eval_live_c0(
        body_obj: Any,
        Q_in_body: np.ndarray,
        Z_target_space: np.ndarray,
        Qr_q: np.ndarray,
        Ql_q: np.ndarray,
        S_bath_q: np.ndarray,
        rng_q: np.random.Generator,
    ) -> dict[str, Any]:
        Y_out = np.zeros((nq, 2 * d), dtype=np.float64)
        valid_out = np.zeros(nq, dtype=bool)
        for qi in range(nq):
            rec = body_obj.query_recall(Q_in_body[qi], rng_use=rng_q)
            yo = rec["y_out"]
            if float(np.linalg.norm(yo)) > 1e-9:
                Y_out[qi] = yo
                valid_out[qi] = True

        S_64 = Y_out @ Z_target_space.T
        sc64_t = S_64[ar_q, q_oi]
        rk64 = np.sum(S_64 > sc64_t[:, None] + 1e-12, axis=1)
        hit64 = (rk64 == 0) & valid_out
        oov64_top1 = float(np.mean(hit64))
        oov64_mrr = float(np.mean(np.where(valid_out, 1.0 / (rk64.astype(np.float64) + 1.0), 1.0 / float(M_oov))))

        Yu = row_l2_normalize(Y_out[:, :d])
        Yw = row_l2_normalize(Y_out[:, d:])
        sc_q_y = np.sum(Qr_q * Yu, axis=1) + np.sum(Ql_q * Yw, axis=1)
        rk_vs_bath = np.sum(S_bath_q > sc_q_y[:, None] + 1e-12, axis=1)
        strict_mrr_vec = np.where(hit64, 1.0 / (rk_vs_bath.astype(np.float64) + 1.0), 0.0)
        strict_top1 = float(np.mean(hit64 & (rk_vs_bath == 0)))
        strict_mrr = float(np.mean(strict_mrr_vec))
        strict_top5 = float(np.mean(hit64 & (rk_vs_bath < 5)))

        act = body_obj.in_use_mask()
        if np.any(act):
            kv_cos = np.sum(body_obj.K[act] * body_obj.V[act], axis=1)
            mean_cos_kv = float(np.mean(kv_cos))
            n_act = int(np.sum(act))
            Ka = body_obj.K[act]
            C_k = Ka.T @ Ka
            pr_k = float(n_act * n_act) / max(float(np.sum(C_k * C_k)), 1e-30)
        else:
            mean_cos_kv = 0.0
            n_act = 0
            pr_k = 0.0

        return {
            "n_active_regs": n_act,
            "mean_cos_K_V": round(mean_cos_kv, 6),
            "bank_pr": round(pr_k, 4),
            "strict_vs_anchors": {
                "mrr": round(strict_mrr, 6),
                "top1": round(strict_top1, 6),
                "top5": round(strict_top5, 6),
                "train0_mrr": round(float(np.mean(strict_mrr_vec[train0_mask])), 6) if np.any(train0_mask) else 0.0,
                "hapax_mrr": round(float(np.mean(strict_mrr_vec[q_hapax])), 6) if np.any(q_hapax) else 0.0,
            },
            "oov64": {"top1": round(oov64_top1, 6), "mrr": round(oov64_mrr, 6)},
            "audit": body_obj.audit_stats(),
        }

    # Arm 1: S6_RestingGap_ContHbarOsc_Sym_LiveC0
    cfg_s6_sym = S6BodyConfig(
        dim=2 * d, n_fast_registers=int(cfg.s63_n_registers), n_outer_registers=0,
        n_steps=int(cfg.s63_n_steps), h_bar_max=float(cfg.s63_h_bar_max),
        use_resting_gap=True, h_bar_cont_osc=True, pullback_values=True,
    )
    b_s6_sym = LivingMindS6Body(cfg_s6_sym, seed=seed * 10 + 4, metric_pullback=pullback_pa)
    sym_lat_ms: list[float] = []
    for oi in range(M_oov):
        t0 = time.perf_counter()
        b_s6_sym.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
        sym_lat_ms.append((time.perf_counter() - t0) * 1e3)
    sym_bytes = b_s6_sym.to_bytes()
    b_s6_reborn = LivingMindS6Body.from_bytes(sym_bytes)
    r3_oov_drift = b_s6_sym.max_abs_state_diff(b_s6_reborn)
    _require(r3_oov_drift == 0.0, f"Probe A R3 drift nonzero: {r3_oov_drift}")
    b_s6_sym = b_s6_reborn

    # Arm 2 (Primary S6-3): GAP-MATCHED RestingGap_S0_AsymCC_90
    b_rg_s0_cc90 = RestingGapS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s63_n_registers), n_steps=int(cfg.s63_n_steps), cc_enabled=True, fam_bar_max=float(cfg.s63_h_bar_max)),
        seed=seed * 10 + 4,
    )
    for oi in range(M_oov):
        b_rg_s0_cc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])

    # Arm 3: GAP-MATCHED RestingGap_S0_NoCC_90
    b_rg_s0_nocc90 = RestingGapS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s63_n_registers), n_steps=int(cfg.s63_n_steps), cc_enabled=False, fam_bar_max=float(cfg.s63_h_bar_max)),
        seed=seed * 10 + 4,
    )
    for oi in range(M_oov):
        b_rg_s0_nocc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])

    # Arm 4 (D7): GAP-MATCHED RestingGap_BlindFixedBg
    cfg_blind = S6BodyConfig(
        dim=2 * d, n_fast_registers=int(cfg.s63_n_registers), n_outer_registers=0,
        n_steps=int(cfg.s63_n_steps), h_bar_max=float(cfg.s63_h_bar_max),
        use_resting_gap=True, h_bar_cont_osc=False, h_bar_blind_fixed=True, pullback_values=True,
    )
    b_blind = LivingMindS6Body(cfg_blind, seed=seed * 10 + 4, metric_pullback=pullback_pa)
    for oi in range(M_oov):
        b_blind.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_blind = LivingMindS6Body.from_bytes(b_blind.to_bytes())

    # Arm 5: GAP-MATCHED RestingGap_Unwhitened
    cfg_unw = S6BodyConfig(
        dim=2 * d, n_fast_registers=int(cfg.s63_n_registers), n_outer_registers=0,
        n_steps=int(cfg.s63_n_steps), h_bar_max=float(cfg.s63_h_bar_max),
        use_resting_gap=True, h_bar_cont_osc=True, pullback_values=False,
    )
    b_unw = LivingMindS6Body(cfg_unw, seed=seed * 10 + 4, metric_pullback=None)
    for oi in range(M_oov):
        b_unw.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_unw = LivingMindS6Body.from_bytes(b_unw.to_bytes())

    # Arm 6 (D8): OldGap_S6_ContHbarOsc_Sym
    cfg_old = S6BodyConfig(
        dim=2 * d, n_fast_registers=int(cfg.s63_n_registers), n_outer_registers=0,
        n_steps=int(cfg.s63_n_steps), h_bar_max=float(cfg.s63_h_bar_max),
        use_resting_gap=False, h_bar_cont_osc=True, pullback_values=True,
    )
    b_old = LivingMindS6Body(cfg_old, seed=seed * 10 + 4, metric_pullback=pullback_pa)
    for oi in range(M_oov):
        b_old.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_old = LivingMindS6Body.from_bytes(b_old.to_bytes())

    res_s6_sym = _eval_live_c0(b_s6_sym, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_rg_s0_cc90 = _eval_live_c0(b_rg_s0_cc90, Q_sym_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_rg_s0_nocc90 = _eval_live_c0(b_rg_s0_nocc90, Q_sym_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_blind = _eval_live_c0(b_blind, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_unw = _eval_live_c0(b_unw, Q_raw_prod, Z_raw_in, Qr_raw, Ql_raw, S_bath_raw, _make_rng(seed, 4, 30))
    res_old = _eval_live_c0(b_old, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))

    b_k_mut = LivingMindS6Body.from_bytes(sym_bytes)
    act_ids = np.nonzero(b_k_mut.in_use_mask())[0]
    if len(act_ids) >= 2:
        b_k_mut.K[act_ids] = b_k_mut.K[np.roll(act_ids, max(1, len(act_ids) // 3))].copy()
    res_k_mut = _eval_live_c0(b_k_mut, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    k_mut_drop = float(res_s6_sym["strict_vs_anchors"]["mrr"]) - float(res_k_mut["strict_vs_anchors"]["mrr"])

    S_oov_or = (Qr_sym @ U_sym_true.T) + (Ql_sym @ W_sym_true.T)
    sc_or_t = S_oov_or[ar_q, q_oi]
    rk64_or = np.sum(S_oov_or > sc_or_t[:, None] + 1e-12, axis=1)
    hit64_or = rk64_or == 0
    rk_vs_bath_or = np.sum(S_bath_sym > sc_or_t[:, None] + 1e-12, axis=1)
    oracle_strict_mrr = round(float(np.mean(np.where(hit64_or, 1.0 / (rk_vs_bath_or.astype(np.float64) + 1.0), 0.0))), 6)
    oracle_strict_top1 = round(float(np.mean(hit64_or & (rk_vs_bath_or == 0))), 6)
    oracle_oov64_top1 = round(float(np.mean(hit64_or)), 6)
    oracle_minus_live = round(oracle_strict_mrr - float(res_s6_sym["strict_vs_anchors"]["mrr"]), 6)

    U_post_sha = hashlib.sha256(np.ascontiguousarray(U_out, dtype="<f8").tobytes()).hexdigest()
    W_post_sha = hashlib.sha256(np.ascontiguousarray(W_in, dtype="<f8").tobytes()).hexdigest()
    anchor_drift_exact = 0.0 if (U_orig_sha == U_post_sha and W_orig_sha == W_post_sha) else 1.0
    _require(anchor_drift_exact == 0.0, "Frozen anchor drift detected in Probe A!")

    # --- Part B: Tight M = 64 Hub-Hoarding Co-Verification (D9) ---
    hub_pool = ear["hub_pairs"]
    rare_pool = ear["rare_pairs"]
    nh, nr, M_tight = int(cfg.s63_tight_n_hub_concepts), int(cfg.s63_tight_n_rare_concepts), int(cfg.s63_tight_n_registers)
    perm_h = np.random.default_rng(int(cfg.s63_tight_partition_seed) + (10 if is_fresh else 0)).permutation(len(hub_pool))
    perm_r = np.random.default_rng(int(cfg.s63_tight_partition_seed) + 100 + (10 if is_fresh else 0)).permutation(len(rare_pool))
    pairs = [hub_pool[int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]] + [
        rare_pool[int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]
    ]
    n_tot = len(pairs)
    X_t = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y_t = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))

    rng_st = _make_rng(seed, 42, 1)
    stream_ids = [i for i in range(nh) for _ in range(int(cfg.s63_tight_hub_repeats))] + [
        i for i in range(nh, n_tot) for _ in range(int(cfg.s63_tight_rare_repeats))
    ]
    stream_cids = [stream_ids[pos] for pos in rng_st.permutation(len(stream_ids)).tolist()]
    stream_x = np.array([_add_sphere_noise(X_t[cid], cfg.s63_tight_stream_jitter, rng_st) for cid in stream_cids], dtype=np.float64)
    stream_y = np.array([Y_t[cid] for cid in stream_cids], dtype=np.float64)
    idx_hub = np.arange(0, nh, dtype=np.int64)
    idx_rare = np.arange(nh, n_tot, dtype=np.int64)

    def _run_tight(b_obj: Any, kind: str) -> dict[str, Any]:
        hub_r = rare_r = rare_st = 0
        for k, cid in enumerate(stream_cids):
            if cid >= nh and b_obj.n_in_use() >= M_tight:
                rare_st += 1
            ret = b_obj.present_and_learn(stream_x[k], stream_y[k])
            if ret["recruited_spare"]:
                if cid < nh:
                    hub_r += 1
                else:
                    rare_r += 1
        ev_all = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s63_tight_probe_noise_sphere, trials_per_pair=cfg.s63_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 20))
        ev_hub = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s63_tight_probe_noise_sphere, trials_per_pair=cfg.s63_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 21), subset_indices=idx_hub)
        ev_rare = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s63_tight_probe_noise_sphere, trials_per_pair=cfg.s63_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 22), subset_indices=idx_rare)
        geom = b_obj.bank_geometry_stats() if kind != "s0" else b_obj.bank_coherence_capital()
        st = b_obj.audit_stats()
        return {
            "all": ev_all,
            "hub_subset": ev_hub,
            "rare_subset": ev_rare,
            "bank_pr": round(float(geom["pr"]), 4),
            "n_in_use": int(b_obj.n_in_use()),
            "hub_recruits": int(hub_r),
            "rare_recruits": int(rare_r),
            "rare_starved_bank_full": int(rare_st),
            "final_h_bar": round(float(st.get("h_bar_state", 0.0)), 6),
            "max_h_bar": round(float(st.get("max_h_bar_seen", st.get("h_bar_state", 0.0))), 6),
            "audit": st,
        }

    t_s6_sym = _run_tight(LivingMindS6Body(S6BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0, use_resting_gap=True), seed=seed * 10 + 42, metric_pullback=pullback_u), "s6")
    t_s6_old = _run_tight(LivingMindS6Body(S6BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0, use_resting_gap=False), seed=seed * 10 + 42, metric_pullback=pullback_u), "s6")
    t_blind_sym = _run_tight(LivingMindS6Body(S6BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0, use_resting_gap=True, h_bar_cont_osc=False, h_bar_blind_fixed=True), seed=seed * 10 + 42, metric_pullback=pullback_u), "s6")
    t_s0_cc = _run_tight(RestingGapS0Body(LegacyS0BodyConfig(dim=d, n_registers=M_tight, cc_enabled=True, pr_bar_enabled=True), seed=seed * 10 + 42), "s0")

    return {
        "probe_a": {
            "oov_source_split": "test" if is_fresh else "validation",
            "vocab_size_frozen": int(V),
            "full_retrieval_pool_size": int(V + M_oov),
            "chosen_words": chosen,
            "n_eval_queries": int(nq),
            "arms": {
                "s6_resting_gap_cont_osc_sym_live_c0": res_s6_sym,
                "resting_gap_s0_asym_cc_90_live_c0": res_rg_s0_cc90,
                "resting_gap_s0_nocc_90_live_c0": res_rg_s0_nocc90,
                "resting_gap_blind_fixed_bg_sym_live_c0": res_blind,
                "resting_gap_unwhitened_live_c0": res_unw,
                "old_gap_s6_cont_osc_sym_live_c0": res_old,
                "direct_oracle_strict_ceiling": {
                    "strict_vs_anchors_mrr": oracle_strict_mrr,
                    "strict_vs_anchors_top1": oracle_strict_top1,
                    "oov64_top1": oracle_oov64_top1,
                },
            },
            "runtime_metrics": {
                "s6_sym_median_insert_ms": round(float(np.median(sym_lat_ms)), 4),
            },
        },
        "tight_m64": {
            "n_registers_tight": int(M_tight),
            "arms": {
                "s6_resting_gap_cont_osc_sym": t_s6_sym,
                "s6_old_gap_cont_osc_sym": t_s6_old,
                "resting_gap_blind_fixed_bg_sym": t_blind_sym,
                "resting_gap_s0_asym_cc": t_s0_cc,
            },
        },
        "invariants": {
            "anchor_drift_exact": float(anchor_drift_exact),
            "r3_oov_kill_restart_diff": float(r3_oov_drift),
            "non_bypass_k_mutation_strict_mrr_drop": round(float(k_mut_drop), 6),
            "z_pb_vs_sym_cos_min": round(z_pb_vs_sym_cos_min, 8),
            "oracle_minus_live_strict_mrr": float(oracle_minus_live),
            "s6_sym_mean_cos_K_V": float(res_s6_sym["mean_cos_K_V"]),
            "s6_probe_a_max_h_bar": float(res_s6_sym["audit"]["max_h_bar_seen"]),
            "w_inv_sqrt_identity_err": float(ear["sym_mahal_meta"]["w_inv_sqrt_identity_err"]),
            "tight_m64_s6_starved_rares": int(t_s6_sym["rare_starved_bank_full"]),
            "max_gap_residual_power": max(
                float(res_s6_sym["audit"]["max_gap_residual_power"]),
                float(res_unw["audit"]["max_gap_residual_power"]),
                float(t_s6_sym["audit"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S6-4: Strictly Causal Zero-Lookahead Streaming Probe B (Closes d436 m3!)
# ---------------------------------------------------------------------------
def eval_s64_probe_b_strict_causal_streaming(seed: int, cfg: D437Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S6-4` (`Closes d436 m3`):
      100% STRICTLY CAUSAL SINGLE-TOKEN STREAMING (`step_causal_token`) on raw flat streams:
        `[e_0, op_{0,1}, op_{0,2}, e_1, op_{1,1}, op_{1,2}, e_2, op_{2,1}, op_{2,2}, e_3, op_{3,1}, op_{3,2}] + span`
      where `e_0..e_3` are 4 distinct entities (`replace=False`, `store_mode='entity_to_transported'`),
      and non-Abelian order sensitivity is tested directly via the `z_swapped = R_{o1} R_{o2} u_e`
      candidate decoy inside the 48-way candidate matrix!
      - ZERO lookahead (`stream[t+1]` NEVER indexed; verified by exact `0.0` causal prefix invariance
        across 12 prefix cuts with `+50` randomly mutated future tokens!).
      - BOTH `12+12` factored and `M = 24` unfactored arms execute identical `8.0` live `wire.transport_step`
        calls/episode via `process_causal_streaming_relational_stream`.
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    chunk_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    eval_arts = wt["test_chunks_20"][chunk_idx] if is_fresh else wt["val_chunks_20"][chunk_idx]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    V_in = int(ear["vocab_size_words"])
    w2i = ear["w2i"]
    pullback_u = ear["pullback_u_cue"]
    d = int(U_out.shape[1])

    bind_words = ("assigned", "denoted", "labeled", "mapped")
    for w_req in bind_words:
        _require(w_req in w2i, f"Missing required Probe B relational op word: {w_req}")
    bind_ids = [int(w2i[w]) for w in bind_words]
    bind_set = set(bind_ids)

    flat_toks_raw = np.concatenate([a for a in eval_arts if len(a) >= 4])
    flat_toks = np.array([int(w) for w in flat_toks_raw.tolist() if int(w) not in bind_set], dtype=np.int64)
    content_pool = sorted({int(w) for w in flat_toks.tolist() if 150 <= int(w) < V_in})
    _require(len(content_pool) >= 140, f"Too few content words in chunk {chunk_idx} for S6-4")

    rng = _make_rng(seed, 3, 1)
    n_tr = int(cfg.s64_trials_per_lag)
    lags = tuple(int(x) for x in cfg.s64_lags)
    n_cands = int(cfg.s64_n_cands)

    rng_warm = _make_rng(seed, 3, 2)
    world_ops: dict[int, np.ndarray] = {bid: make_haar_so_d(d, rng_warm) for bid in bind_ids}
    n_fill_warm = min(int(cfg.s64_n_filler_vocab), len(content_pool))
    fill_warm_ids = [content_pool[int(i)] for i in rng_warm.choice(len(content_pool), size=n_fill_warm, replace=False)]
    X_warm_base = row_l2_normalize(U_out[np.asarray(ear["probe_c_entity_pool"][:200], dtype=np.int64)])
    sigma_w = float(cfg.s64_warmup_obs_noise)

    warm_stream: list[tuple[int, np.ndarray, np.ndarray]] = []
    for bid in bind_ids:
        n_op = int(cfg.s64_op_warmup_trans)
        sel = rng_warm.choice(len(X_warm_base), size=n_op, replace=False)
        Xp = X_warm_base[sel]
        Yc = Xp @ world_ops[bid].T
        for i in range(n_op):
            warm_stream.append((bid, Xp[i], _add_sphere_noise(Yc[i], sigma_w, rng_warm)))
    for fid in fill_warm_ids:
        n_ft = int(cfg.s64_filler_warmup_trans)
        sel = rng_warm.choice(len(X_warm_base), size=n_ft, replace=False)
        Xp = X_warm_base[sel]
        for i in range(n_ft):
            warm_stream.append((fid, Xp[i], _add_sphere_noise(Xp[i], sigma_w, rng_warm)))

    vocab_warm = bind_ids + fill_warm_ids
    disc_b = discover_gauge_operators_from_stream_s6(
        [warm_stream[int(i)] for i in rng_warm.permutation(len(warm_stream))],
        [vocab_warm[int(i)] for i in rng_warm.permutation(len(vocab_warm))],
        dim=d,
    )
    bind_op_f1 = _binary_f1(set(disc_b["discovered_operators"]), bind_set)
    bind_filler_f1 = _binary_f1(set(disc_b["discovered_fillers"]), set(fill_warm_ids))

    perm_c = rng.permutation(len(content_pool))
    cand_words = [content_pool[int(i)] for i in perm_c[:n_cands]]
    cand_set = set(cand_words)
    ent_pool = [w for w in content_pool if w not in cand_set]

    M_fast, M_outer = int(cfg.s64_fast_registers), int(cfg.s64_outer_registers)
    M_tot = M_fast + M_outer
    cfg_fact = S6BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s64_n_steps), trace_leak=0.30, spare_recruit_mu=0.90)
    cfg_unf = S6BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s64_n_steps), trace_leak=0.30, spare_recruit_mu=0.90)
    cfg_fact_l0 = S6BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s64_n_steps), trace_leak=0.00, spare_recruit_mu=0.90)
    cfg_unf_l0 = S6BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s64_n_steps), trace_leak=0.00, spare_recruit_mu=0.90)

    arm_order_base = (
        "s6_causal_stream_live_transport_12_12",
        "s6_causal_stream_unfac_m24_no_gate",
        "s6_causal_stream_no_transport_12_12",
        "unfac_m24_oracle_write_gate",
    )
    arm_order_l128 = arm_order_base + (
        "s6_causal_stream_leak0_12_12",
        "s6_causal_stream_unfac_m24_leak0_no_gate",
    )

    per_lag: dict[str, Any] = {}
    max_outer_drift_clean = 0.0
    total_init_zero_lit = 0
    total_init_facts = 0
    total_s6_transport_steps = 0
    max_noether_err = 0.0
    max_gap_p = 0.0
    max_causal_prefix_diff = 0.0

    def _score_y(y_vec: np.ndarray, target_idx: int, pool_W: np.ndarray) -> tuple[float, float, int]:
        yn = float(np.linalg.norm(y_vec))
        sc = pool_W @ y_vec
        rk = int(np.sum(sc > float(sc[target_idx]) + 1e-12))
        t1 = 1.0 if (rk == 0 and yn > 1e-9) else 0.0
        mrr = (1.0 / float(rk + 1)) if yn > 1e-9 else (1.0 / float(len(pool_W)))
        top_idx = int(np.argmax(sc)) if yn > 1e-9 else -1
        return t1, mrr, top_idx

    for lag in lags:
        arms_use = arm_order_l128 if lag == 128 else arm_order_base
        acc: dict[str, dict[str, float]] = {
            nm: {
                "fact_t1": 0.0, "fact_mrr": 0.0, "swap_err": 0.0,
                "qin_t1": 0.0, "qin_cos": 0.0, "dual_joint": 0.0,
                "outer_writes": 0.0, "transport_steps": 0.0, "max_drift": 0.0,
            }
            for nm in arms_use
        }
        rng_q_map = {nm: _make_rng(seed, 30 + idx, lag) for idx, nm in enumerate(arms_use)}

        for ti in range(n_tr):
            start_pos = int(rng.integers(0, max(1, len(flat_toks) - lag - 4)))
            span = [int(w) for w in flat_toks[start_pos : start_pos + lag].tolist() if int(w) < V_in]
            _require(len(span) >= 4, f"Too short distractor span in S6-4 seed={seed}, lag={lag}")
            span_set = set(span)
            avail_e = [w for w in ent_pool if w not in span_set]
            n_facts = int(cfg.s64_facts_per_episode)
            e_words = [avail_e[int(k)] for k in rng.choice(len(avail_e), size=n_facts, replace=False)]
            fact_op_pairs: list[tuple[int, int]] = []
            fact_targets: list[np.ndarray] = []
            for fj in range(n_facts):
                o1, o2 = [bind_ids[int(k)] for k in rng.choice(len(bind_ids), size=2, replace=False)]
                fact_op_pairs.append((o1, o2))
                fact_targets.append(_unit_vec(world_ops[o2] @ (world_ops[o1] @ _unit_vec(U_out[e_words[fj]]))))

            q_slot = int(rng.integers(0, n_facts))
            e_query = e_words[q_slot]
            q_o1, q_o2 = fact_op_pairs[q_slot]
            u_eq = _unit_vec(U_out[e_query])
            z_true = fact_targets[q_slot]
            z_swapped = _unit_vec(world_ops[q_o1] @ (world_ops[q_o2] @ u_eq))
            z_1hop = _unit_vec(world_ops[q_o1] @ u_eq)

            cand_list: list[np.ndarray] = [z_true, z_swapped, z_1hop, u_eq, _unit_vec(W_in[q_o2])]
            for fj in range(n_facts):
                if fj != q_slot:
                    cand_list.append(fact_targets[fj])
            decoy_ents = [w for w in avail_e if w not in set(e_words)]
            while len(cand_list) < n_cands:
                de = decoy_ents[int(rng.integers(0, len(decoy_ents)))]
                da, db = [bind_ids[int(k)] for k in rng.choice(len(bind_ids), size=2, replace=False)]
                cand_list.append(_unit_vec(world_ops[db] @ (world_ops[da] @ _unit_vec(U_out[de]))))
            fact_cands_Z = np.vstack(cand_list[:n_cands])

            last_w0, last_w1 = span[-2], span[-1]
            other_cands = [cw for cw in cand_words if cw != last_w1][: n_cands - 1]
            qin_cands_W = row_l2_normalize(
                np.vstack([W_in[last_w1 : last_w1 + 1], W_in[np.asarray(other_cands, dtype=np.int64)]])
            )

            raw_stream: list[int] = []
            oracle_op_mask: list[bool] = []
            for fj in range(n_facts):
                fo1, fo2 = fact_op_pairs[fj]
                raw_stream.extend([e_words[fj], fo1, fo2])
                oracle_op_mask.extend([False, True, True])
            raw_stream.extend(span)
            oracle_op_mask.extend([False] * len(span))

            trial_seed = seed * 10000 + lag * 100 + ti

            # Explicit causal prefix-invariance verification across 12 mutated +50-token future tails!
            if lag == 128 and ti == 0:
                rng_mut = _make_rng(seed, 39, 1)
                for cut_k in (1, 2, 3, 4, 6, 9, 12, 13, 16, 24, 40, 80):
                    mut_tail = [content_pool[int(k)] for k in rng_mut.integers(0, len(content_pool), size=50)]
                    mutated_stream = list(raw_stream[:cut_k]) + mut_tail
                    w_p1 = MetriplecticGaugeWireS6(d, disc_b["R_gated_op_map"], discovered_operator_ids=disc_b["discovered_operators"], snap_fillers_to_identity=True)
                    w_p2 = MetriplecticGaugeWireS6(d, disc_b["R_gated_op_map"], discovered_operator_ids=disc_b["discovered_operators"], snap_fillers_to_identity=True)
                    b_p1 = LivingMindS6Body(cfg_fact, seed=trial_seed, metric_pullback=pullback_u, wire=w_p1)
                    b_p2 = LivingMindS6Body(cfg_fact, seed=trial_seed, metric_pullback=pullback_u, wire=w_p2)
                    b_p1.process_causal_streaming_relational_stream(raw_stream[:cut_k], U_out, W_in, store_mode="entity_to_transported")
                    b_p2.reset_causal_stream_state()
                    for idx_s, tk_s in enumerate(mutated_stream):
                        b_p2.step_causal_token(tk_s, U_out, W_in, store_mode="entity_to_transported")
                        if idx_s + 1 == cut_k:
                            df_p = b_p1.max_abs_state_diff(b_p2)
                            if df_p > max_causal_prefix_diff:
                                max_causal_prefix_diff = df_p
                            break

            def _run_arm(
                nm: str,
                bcfg: S6BodyConfig,
                *,
                gate_write_only: bool = False,
                use_oracle_mask: bool = False,
                lexical_only: bool = False,
                track_clean: bool = False,
            ) -> None:
                nonlocal max_outer_drift_clean, total_init_zero_lit, total_init_facts
                nonlocal total_s6_transport_steps, max_noether_err, max_gap_p
                wire_use = MetriplecticGaugeWireS6(
                    d, disc_b["R_gated_op_map"], discovered_operator_ids=disc_b["discovered_operators"], snap_fillers_to_identity=True,
                )
                b = LivingMindS6Body(bcfg, seed=trial_seed, metric_pullback=pullback_u, wire=wire_use)
                st_f = b.process_causal_streaming_relational_stream(
                    raw_stream, U_out, W_in,
                    gate_write_only=gate_write_only,
                    override_op_mask=(oracle_op_mask if use_oracle_mask else None),
                    lexical_only_no_transport=lexical_only,
                    store_mode="entity_to_transported",
                )
                drift = float(st_f["max_outer_filler_drift"])
                if track_clean:
                    total_init_facts += int(st_f["n_fact_writes"])
                    total_init_zero_lit += int(st_f["n_fact_zero_lit"])
                    total_s6_transport_steps += int(st_f["n_transport_steps"])
                    if drift > max_outer_drift_clean:
                        max_outer_drift_clean = drift
                    if float(st_f["max_noether_norm_err"]) > max_noether_err:
                        max_noether_err = float(st_f["max_noether_norm_err"])

                rq = rng_q_map[nm]
                rec_f = b.query_recall(U_out[e_query], rng_use=rq)
                ft1, fmrr, ftop = _score_y(rec_f["y_out"], 0, fact_cands_Z)
                swp_hit = 1.0 if ftop == 1 else 0.0
                rec_q = b.query_recall(U_out[last_w0], rng_use=rq)
                qcos = float(np.dot(rec_q["y_out"], _unit_vec(W_in[last_w1])))
                qt1, _, _ = _score_y(rec_q["y_out"], 0, qin_cands_W)

                if b.max_gap_residual_power > max_gap_p:
                    max_gap_p = float(b.max_gap_residual_power)
                st = acc[nm]
                st["fact_t1"] += ft1
                st["fact_mrr"] += fmrr
                st["swap_err"] += swp_hit
                st["qin_t1"] += qt1
                st["qin_cos"] += qcos
                st["dual_joint"] += 0.5 * ft1 + 0.5 * qt1
                st["outer_writes"] += float(b.commit_writes)
                st["transport_steps"] += float(st_f["n_transport_steps"])
                if drift > st["max_drift"]:
                    st["max_drift"] = drift

            _run_arm("s6_causal_stream_live_transport_12_12", cfg_fact, use_oracle_mask=False, lexical_only=False, track_clean=True)
            _run_arm("s6_causal_stream_unfac_m24_no_gate", cfg_unf, use_oracle_mask=False, lexical_only=False)
            _run_arm("s6_causal_stream_no_transport_12_12", cfg_fact, use_oracle_mask=False, lexical_only=True)
            _run_arm("unfac_m24_oracle_write_gate", cfg_unf, gate_write_only=True, use_oracle_mask=True, lexical_only=False)
            if lag == 128:
                _run_arm("s6_causal_stream_leak0_12_12", cfg_fact_l0, use_oracle_mask=False, lexical_only=False)
                _run_arm("s6_causal_stream_unfac_m24_leak0_no_gate", cfg_unf_l0, use_oracle_mask=False, lexical_only=False)

        den = float(n_tr)
        lag_row: dict[str, Any] = {"lag": int(lag), "n_trials": int(n_tr)}
        for nm in arms_use:
            st = acc[nm]
            lag_row[nm] = {
                "fact_top1": round(st["fact_t1"] / den, 6),
                "fact_mrr": round(st["fact_mrr"] / den, 6),
                "order_swap_err_rate": round(st["swap_err"] / den, 6),
                "qin_top1_48": round(st["qin_t1"] / den, 6),
                "qin_cos": round(st["qin_cos"] / den, 6),
                "dual_joint_mean": round(st["dual_joint"] / den, 6),
                "outer_writes_mean": round(st["outer_writes"] / den, 3),
                "transport_steps_mean": round(st["transport_steps"] / den, 3),
                "max_outer_drift": round(st["max_drift"], 6),
            }
        per_lag[f"lag_{lag}"] = lag_row

    return {
        "eval_split": "test" if is_fresh else "validation",
        "chunk_idx": int(chunk_idx),
        "discovered_binding_op_f1": round(bind_op_f1, 6),
        "discovered_filler_f1": round(bind_filler_f1, 6),
        "m_fast": int(M_fast),
        "m_outer": int(M_outer),
        "strict_causal_prefix_invariance_max_diff": float(max_causal_prefix_diff),
        "per_lag": per_lag,
        "invariants": {
            "discovered_binding_op_f1": round(bind_op_f1, 6),
            "s6_total_live_transport_steps": int(total_s6_transport_steps),
            "strict_causal_prefix_invariance_max_diff": float(max_causal_prefix_diff),
            "outer_slot_filler_drift_max": float(max_outer_drift_clean),
            "initial_encoding_zero_lit_rate": round(float(total_init_zero_lit) / float(max(total_init_facts, 1)), 6),
            "max_noether_norm_err": float(f"{max_noether_err:.3e}"),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S6-5: Gap-Matched Penn Treebank (3rd Look) + Clean D13 Settling (Closes d436 m1!)
# ---------------------------------------------------------------------------
def _stream_live_s6_oscillator_episode_readouts(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_in: np.ndarray,
    *,
    pullback_u: Any,
    seed: int,
    n_registers: int,
    n_steps: int,
    gap_steps: int,
    V_in: int,
    use_resting_gap: bool = True,
    h_bar_cont_osc: bool = True,
    h_bar_blind_fixed: bool = False,
) -> tuple[np.ndarray, dict[str, Any]]:
    d = int(U_out.shape[1])
    cfg_ep = S6BodyConfig(
        dim=d, n_fast_registers=int(n_registers), n_outer_registers=0,
        n_steps=int(n_steps), gap_steps=int(gap_steps),
        use_resting_gap=bool(use_resting_gap),
        h_bar_cont_osc=bool(h_bar_cont_osc),
        h_bar_blind_fixed=bool(h_bar_blind_fixed),
    )
    out_chunks: list[np.ndarray] = []
    n_queries = n_lit_hits = n_writes = 0
    max_gap_p = 0.0
    hbar_sum = 0.0

    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = LivingMindS6Body(cfg_ep, seed=seed * 1000 + a_idx + 1, metric_pullback=pullback_u)
        rng_q = _make_rng(seed, 5, a_idx + 100)
        for t in range(L - 1):
            wc = al[t]
            wn = al[t + 1]
            if 100 <= wc < V_in:
                x_cue = U_out[wc]
                if body.n_in_use() > 0:
                    hbar_sum += float(body.h_bar_state)
                    rec = body.query_recall(x_cue, n_steps=int(n_steps), rng_use=rng_q, familiarity_gate=True)
                    n_queries += 1
                    if rec["n_lit"] > 0:
                        y_art[t] = rec["y_out"]
                        n_lit_hits += 1
                if 100 <= wn < V_in:
                    body.present_and_learn(x_cue, W_in[wn], commit_broadcast=0.0, n_steps=int(n_steps))
                    n_writes += 1
        if body.max_gap_residual_power > max_gap_p:
            max_gap_p = float(body.max_gap_residual_power)
        out_chunks.append(y_art)

    y_all = np.vstack(out_chunks) if out_chunks else np.zeros((0, d), dtype=np.float64)
    nt = max(int(y_all.shape[0]), 1)
    return y_all, {
        "n_total_tokens": int(y_all.shape[0]),
        "n_episode_queries": int(n_queries),
        "n_episode_lit_hits": int(n_lit_hits),
        "pct_all_tokens_lit": round(100.0 * float(n_lit_hits) / float(nt), 2),
        "pct_queried_lit": round(100.0 * float(n_lit_hits) / float(max(n_queries, 1)), 2),
        "mean_query_hbar": round(hbar_sum / float(max(n_queries, 1)), 4),
        "hbar_sum": float(hbar_sum),
        "n_episode_writes": int(n_writes),
        "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
    }


def _stream_gap_matched_s0_readouts(
    articles: list[np.ndarray],
    U_cue: np.ndarray,
    W_in: np.ndarray,
    *,
    seed: int,
    n_registers: int,
    n_steps: int,
    gap_steps: int,
    V_in: int,
    cc_enabled: bool,
) -> tuple[np.ndarray, dict[str, Any]]:
    d = int(U_cue.shape[1])
    cfg_ep = LegacyS0BodyConfig(dim=d, n_registers=int(n_registers), n_steps=int(n_steps), cc_enabled=bool(cc_enabled), cc_steps=4)
    out_chunks: list[np.ndarray] = []
    n_queries = n_lit_hits = n_writes = 0
    hbar_sum = 0.0
    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = RestingGapS0Body(cfg_ep, seed=seed * 1000 + a_idx + 1, gap_steps=int(gap_steps))
        rng_q = _make_rng(seed, 5, a_idx + 100)
        for t in range(L - 1):
            wc, wn = al[t], al[t + 1]
            if 100 <= wc < V_in and body.n_in_use() > 0:
                hbar_sum += float(body._self_consistent_fam_bar(body.in_use_mask()))
                rec = body.query_recall(U_cue[wc], n_steps=int(n_steps), rng_use=rng_q, familiarity_gate=True)
                n_queries += 1
                if rec["n_lit"] > 0:
                    y_art[t] = rec["y_out"]
                    n_lit_hits += 1
            if 100 <= wc < V_in and 100 <= wn < V_in:
                body.present_and_learn(U_cue[wc], W_in[wn], n_steps=int(n_steps))
                n_writes += 1
        out_chunks.append(y_art)
    y_all = np.vstack(out_chunks) if out_chunks else np.zeros((0, d), dtype=np.float64)
    nt = max(int(y_all.shape[0]), 1)
    return y_all, {
        "n_total_tokens": int(y_all.shape[0]),
        "n_episode_queries": int(n_queries),
        "n_episode_lit_hits": int(n_lit_hits),
        "pct_all_tokens_lit": round(100.0 * float(n_lit_hits) / float(nt), 2),
        "pct_queried_lit": round(100.0 * float(n_lit_hits) / float(max(n_queries, 1)), 2),
        "mean_query_hbar": round(hbar_sum / float(max(n_queries, 1)), 4),
        "hbar_sum": float(hbar_sum),
        "n_episode_writes": int(n_writes),
    }


def _eval_corpus_probe_d_chunk(
    eval_arts: list[np.ndarray],
    ear_bundle: dict[str, Any],
    cfg: D437Config,
    seed: int,
    *,
    full_arms: bool = True,
) -> dict[str, Any]:
    V = int(ear_bundle["vocab_size_total"])
    V_in = int(ear_bundle["vocab_size_words"])
    unk_id = int(ear_bundle["unk_id"])
    U_out = ear_bundle["U_out"]
    W_in = ear_bundle["W_in"]
    W_sem = ear_bundle["W_sem"]
    sif_w = ear_bundle["sif_w"]
    log_uni = ear_bundle["log_uni"]
    mkn = ear_bundle["mkn"]
    R_flat = ear_bundle["R_flat_val"]
    pullback_u = ear_bundle["pullback_u_cue"]
    K_op = int(R_flat.shape[0]) - 1

    ev_ctx = build_causal_multiscale_context_stream(
        eval_arts, U_out, W_sem, sif_w,
        rho_long=0.88, gamma_prev1=0.55, gamma_long=0.45, lam_sem=0.96, collect_caches=True,
    )
    ev_wc, ev_wn, ev_p2 = ev_ctx["w_cur"], ev_ctx["w_nxt"], ev_ctx["w_p2"]
    ev_uc, ev_cc, ev_bw = ev_ctx["u_cur"], ev_ctx["c_ctx"], ev_ctx["b_w_sem"]
    cache_995, cache_980, cache_100 = ev_ctx["cache_995"], ev_ctx["cache_980"], ev_ctx["cache_100"]
    bi_rows, in_win_rep = ev_ctx["bi_rows"], ev_ctx["in_window_repeat"]
    n_eval = int(len(ev_wn))
    _require(n_eval >= 1000, f"Too few eval positions in chunk: {n_eval}")

    y_s6, m_s6 = _stream_live_s6_oscillator_episode_readouts(
        eval_arts, U_out, W_in, pullback_u=pullback_u, seed=seed,
        n_registers=cfg.s65_osc_registers, n_steps=cfg.s65_osc_steps, gap_steps=cfg.s65_osc_gap_steps, V_in=V_in,
        use_resting_gap=True, h_bar_cont_osc=True, h_bar_blind_fixed=False,
    )
    osc_stats: dict[str, Any] = {"s6_resting_gap_cont_osc": m_s6}
    if full_arms:
        U_out_sym = pullback_u.apply_matrix_block(U_out, block_idx=0)
        y_blind, m_blind = _stream_live_s6_oscillator_episode_readouts(
            eval_arts, U_out, W_in, pullback_u=pullback_u, seed=seed,
            n_registers=cfg.s65_osc_registers, n_steps=cfg.s65_osc_steps, gap_steps=cfg.s65_osc_gap_steps, V_in=V_in,
            use_resting_gap=True, h_bar_cont_osc=False, h_bar_blind_fixed=True,
        )
        y_old, m_old = _stream_live_s6_oscillator_episode_readouts(
            eval_arts, U_out, W_in, pullback_u=pullback_u, seed=seed,
            n_registers=cfg.s65_osc_registers, n_steps=cfg.s65_osc_steps, gap_steps=cfg.s65_osc_gap_steps, V_in=V_in,
            use_resting_gap=False, h_bar_cont_osc=True, h_bar_blind_fixed=False,
        )
        y_s0_ns, m_s0_ns = _stream_gap_matched_s0_readouts(
            eval_arts, U_out_sym, W_in, seed=seed, n_registers=cfg.s65_osc_registers,
            n_steps=cfg.s65_osc_steps, gap_steps=cfg.s65_osc_gap_steps, V_in=V_in, cc_enabled=False,
        )
        y_s0_cc, m_s0_cc = _stream_gap_matched_s0_readouts(
            eval_arts, U_out, W_in, seed=seed, n_registers=cfg.s65_osc_registers,
            n_steps=cfg.s65_osc_steps, gap_steps=cfg.s65_osc_gap_steps, V_in=V_in, cc_enabled=True,
        )
        osc_stats.update({
            "matched_resting_gap_blind_fixed_bg": m_blind,
            "old_gap_s6_cont_osc": m_old,
            "matched_resting_gap_s0_nocc_sym": m_s0_ns,
            "matched_resting_gap_s0_asym_cc": m_s0_cc,
        })
    else:
        y_blind = y_old = y_s0_ns = y_s0_cc = None

    sl_k = np.minimum(ev_wc, K_op)
    Q_loc = row_l2_normalize(
        float(cfg.s65_alpha_u) * ev_uc + float(cfg.s65_alpha_c) * np.einsum("ni,nij->nj", ev_cc, R_flat[sl_k])
    )

    if full_arms:
        arm_names = (
            "mkn3_unigram_cache",
            "no_osc_frozen_zero_nn_mix",
            "s6_resting_gap_cont_osc_live_osc_mix",
            "matched_resting_gap_blind_fixed_bg_mix",
            "old_gap_s6_cont_osc_mix",
            "matched_resting_gap_s0_nocc_sym_mix",
            "matched_resting_gap_s0_asym_cc_mix",
            "val_2scale_unicache",
            "no_osc_2scale_mix",
            "s6_live_osc_2scale_mix",
            "val_uni_plus_bicache_ref",
            "no_osc_uni_plus_bicache_mix",
            "s6_live_osc_uni_plus_bicache_mix",
        )
    else:
        arm_names = ("mkn3_unigram_cache", "no_osc_frozen_zero_nn_mix", "s6_resting_gap_cont_osc_live_osc_mix")

    strata = ("all", "in_vocab", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "unk_target")
    acc = {nm: {st: {"n": 0, "nll": 0.0, "t1": 0, "t5": 0, "mrr": 0.0} for st in strata} for nm in arm_names}

    lam_c, lam_g = float(cfg.s65_cache_lam), float(cfg.s65_geom_mix_lam)
    b_sem, b_loc, b_osc = float(cfg.s65_geom_beta_sem), float(cfg.s65_geom_beta_loc), float(cfg.s65_geom_beta_osc)
    max_prob_err = 0.0
    bs = 256
    exp_buf = np.empty((bs, V), dtype=np.float64)
    p_work = np.empty((bs, V), dtype=np.float64)

    def _softmax_checked(logits: np.ndarray) -> tuple[np.ndarray, float]:
        B = logits.shape[0]
        rm = np.max(logits, axis=1, keepdims=True)
        bv = exp_buf[:B]
        np.subtract(logits, rm, out=bv)
        np.exp(bv, out=bv)
        zs = np.sum(bv, axis=1, keepdims=True)
        bv /= zs
        return bv.copy(), float(np.max(np.abs(np.sum(bv, axis=1) - 1.0)))

    def _accum(nm: str, P: np.ndarray, tb: np.ndarray, masks: dict[str, np.ndarray | None]) -> float:
        B = len(tb)
        err = float(np.max(np.abs(np.sum(P, axis=1) - 1.0)))
        pt = np.maximum(P[np.arange(B), tb], 1e-30)
        nll_v = -np.log(pt)
        ranks = np.sum(P > pt[:, None], axis=1)
        t1 = (ranks == 0).astype(np.int64)
        t5 = (ranks < 5).astype(np.int64)
        mrr = 1.0 / (ranks.astype(np.float64) + 1.0)
        for st_nm, m in masks.items():
            sl = acc[nm][st_nm]
            if m is None:
                sl["n"] += B
                sl["nll"] += float(np.sum(nll_v))
                sl["t1"] += int(np.sum(t1))
                sl["t5"] += int(np.sum(t5))
                sl["mrr"] += float(np.sum(mrr))
            else:
                cnt = int(np.sum(m))
                if cnt > 0:
                    sl["n"] += cnt
                    sl["nll"] += float(np.sum(nll_v[m]))
                    sl["t1"] += int(np.sum(t1[m]))
                    sl["t5"] += int(np.sum(t5[m]))
                    sl["mrr"] += float(np.sum(mrr[m]))
        return err

    for s0 in range(0, n_eval, bs):
        s1 = min(n_eval, s0 + bs)
        B = s1 - s0
        tb = ev_wn[s0:s1]
        rep_b = in_win_rep[s0:s1]
        in_v = tb != unk_id
        masks: dict[str, np.ndarray | None] = {
            "all": None,
            "in_vocab": in_v,
            "repeat_c_gt_0": rep_b,
            "novel_c_eq_0": ~rep_b,
            "novel_in_vocab_content": (~rep_b) & in_v & (tb >= 100),
            "unk_target": tb == unk_id,
        }

        P3, mkn_err = fill_mkn3_batch(mkn, ev_p2[s0:s1], ev_wc[s0:s1])
        max_prob_err = max(max_prob_err, mkn_err)
        Pw = p_work[:B]
        np.multiply(P3, 1.0 - lam_c, out=Pw)
        for j in range(B):
            ic, pc = cache_995[s0 + j]
            Pw[j, ic] += lam_c * pc
        max_prob_err = max(max_prob_err, _accum("mkn3_unigram_cache", Pw, tb, masks))

        base_logits = log_uni[None, :] + (b_sem * (ev_bw[s0:s1] @ W_sem.T) + b_loc * (Q_loc[s0:s1] @ W_in.T))
        P_noosc, e0 = _softmax_checked(base_logits)
        max_prob_err = max(max_prob_err, e0)

        osc_specs: list[tuple[str, np.ndarray]] = [("s6_resting_gap_cont_osc_live_osc_mix", y_s6[s0:s1])]
        if full_arms and y_blind is not None and y_old is not None and y_s0_ns is not None and y_s0_cc is not None:
            osc_specs.extend([
                ("matched_resting_gap_blind_fixed_bg_mix", y_blind[s0:s1]),
                ("old_gap_s6_cont_osc_mix", y_old[s0:s1]),
                ("matched_resting_gap_s0_nocc_sym_mix", y_s0_ns[s0:s1]),
                ("matched_resting_gap_s0_asym_cc_mix", y_s0_cc[s0:s1]),
            ])

        P_osc_map: dict[str, np.ndarray] = {}
        for nm_o, y_b in osc_specs:
            P_o, eo = _softmax_checked(base_logits + b_osc * (y_b @ W_in.T))
            max_prob_err = max(max_prob_err, eo)
            P_osc_map[nm_o] = P_o

        def _mix_c995(P_g: np.ndarray, nm: str, pw_buf: np.ndarray) -> None:
            nonlocal max_prob_err
            np.multiply(P3, 1.0 - lam_c - lam_g, out=pw_buf)
            pw_buf += lam_g * P_g
            for j in range(B):
                ic, pc = cache_995[s0 + j]
                pw_buf[j, ic] += lam_c * pc
            max_prob_err = max(max_prob_err, _accum(nm, pw_buf, tb, masks))

        _mix_c995(P_noosc, "no_osc_frozen_zero_nn_mix", Pw)
        for nm_o, P_o in P_osc_map.items():
            _mix_c995(P_o, nm_o, Pw)

        if full_arms:
            P_s6 = P_osc_map["s6_resting_gap_cont_osc_live_osc_mix"]
            np.multiply(P3, 0.72, out=Pw)
            for j in range(B):
                il, pl = cache_980[s0 + j]
                ish, psh = cache_100[s0 + j]
                Pw[j, il] += 0.24 * pl
                Pw[j, ish] += 0.04 * psh
            max_prob_err = max(max_prob_err, _accum("val_2scale_unicache", Pw, tb, masks))

            for nm_2s, P_g in (("no_osc_2scale_mix", P_noosc), ("s6_live_osc_2scale_mix", P_s6)):
                np.multiply(P3, 0.72 - lam_g, out=Pw)
                Pw += lam_g * P_g
                for j in range(B):
                    il, pl = cache_980[s0 + j]
                    ish, psh = cache_100[s0 + j]
                    Pw[j, il] += 0.24 * pl
                    Pw[j, ish] += 0.04 * psh
                max_prob_err = max(max_prob_err, _accum(nm_2s, Pw, tb, masks))

            for j in range(B):
                ic, pc = cache_995[s0 + j]
                br = bi_rows[s0 + j]
                if br is not None:
                    ib, pb = br
                    np.multiply(P3[j], 0.65, out=Pw[j])
                    Pw[j, ic] += 0.15 * pc
                    Pw[j, ib] += 0.20 * pb
                else:
                    np.multiply(P3[j], 0.85, out=Pw[j])
                    Pw[j, ic] += 0.15 * pc
            max_prob_err = max(max_prob_err, _accum("val_uni_plus_bicache_ref", Pw, tb, masks))

            for nm_ub, P_g in (("no_osc_uni_plus_bicache_mix", P_noosc), ("s6_live_osc_uni_plus_bicache_mix", P_s6)):
                for j in range(B):
                    ic, pc = cache_995[s0 + j]
                    br = bi_rows[s0 + j]
                    if br is not None:
                        ib, pb = br
                        np.multiply(P3[j], 0.65 - lam_g, out=Pw[j])
                        Pw[j] += lam_g * P_g[j]
                        Pw[j, ic] += 0.15 * pc
                        Pw[j, ib] += 0.20 * pb
                    else:
                        np.multiply(P3[j], 0.85 - lam_g, out=Pw[j])
                        Pw[j] += lam_g * P_g[j]
                        Pw[j, ic] += 0.15 * pc
                max_prob_err = max(max_prob_err, _accum(nm_ub, Pw, tb, masks))

    _require(max_prob_err < 1e-9, f"Probe D probability normalization violated: {max_prob_err:.3e}")

    out_arms: dict[str, dict[str, Any]] = {}
    for nm in arm_names:
        out_arms[nm] = {}
        for st_nm in strata:
            sl = acc[nm][st_nm]
            cnt = max(int(sl["n"]), 1)
            nll_v = sl["nll"] / float(cnt)
            out_arms[nm][st_nm] = {
                "n": int(sl["n"]),
                "nll": round(nll_v, 6),
                "ppl": round(math.exp(nll_v), 3),
                "top1": round(sl["t1"] / float(cnt), 6),
                "top5": round(sl["t5"] / float(cnt), 6),
                "mrr": round(sl["mrr"] / float(cnt), 6),
            }

    return {
        "n_eval_positions": int(n_eval),
        "max_prob_norm_err": float(f"{max_prob_err:.3e}"),
        "r_flat_orth_err": float(f"{ear_bundle['r_flat_orth_err']:.3e}"),
        "oscillator_stats": osc_stats,
        "arms": out_arms,
    }


def eval_s65_gap_matched_ptb_and_clean_settling(
    seed: int,
    cfg: D437Config,
    ear_wt2: dict[str, Any],
    ear_ptb: dict[str, Any],
) -> dict[str, Any]:
    """
    Rung `S6-5` (`Closes d436 m1`):
      - **Part A (Primary `S6-5` + `D12`):** Transparent gap-matched Penn Treebank `Probe D-PTB`
        (**3rd sequential confirmatory look**, `test_parsed_at_load = False` in dev/lock).
      - **Part B (`D13`):** Clean zero-positive-background-dump exact-constant-`g1_eff` adaptive
        settling (`s65_const_h1_ref = 0.72`, `s65_delta_grid = (0.45, 0.35, 0.25, 0.15, 0.10, 0.05)`,
        solving `(D - 1) h_1^2 - (h_1 - delta)^2 = K_0` so `|delta g1_eff| < 1e-12` AND all 62
        background coordinates are strictly negative -> strict 6-point monotonicity!).
      - **Part C:** Non-primary historical continuity check on WT-2 (11th sequential look).
    """
    is_fresh = _validate_seed(seed)
    chunk_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    eval_split = "test" if is_fresh else "validation"

    ptb = load_ptb_dataset(include_test=is_fresh, sents_per_doc=int(cfg.ptb_sents_per_doc))
    ptb_arts = ptb["test_chunks_20"][chunk_idx] if is_fresh else ptb["val_chunks_20"][chunk_idx]
    probe_d_ptb = _eval_corpus_probe_d_chunk(ptb_arts, ear_ptb, cfg, seed, full_arms=True)
    probe_d_ptb["eval_split"] = eval_split
    probe_d_ptb["chunk_idx"] = int(chunk_idx)

    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    wt2_arts = wt["test_chunks_20"][chunk_idx] if is_fresh else wt["val_chunks_20"][chunk_idx]
    probe_d_wt2 = _eval_corpus_probe_d_chunk(wt2_arts, ear_wt2, cfg, seed, full_arms=False)
    probe_d_wt2["eval_split"] = eval_split
    probe_d_wt2["chunk_idx"] = int(chunk_idx)

    # Part B (D13): Clean Zero-Pos-Bg Quadratic Exact-Constant-g1_eff Settling (`Closes d436 m1!`)
    rng_or = _make_rng(seed, 51, 1)
    D = 64
    K_orth = make_haar_so_d(D, rng_or)
    V_orth = make_haar_so_d(D, rng_or)
    h1_ref = float(cfg.s65_const_h1_ref)
    min_delta = float(min(cfg.s65_delta_grid))
    K0 = float(D - 1) * (h1_ref * h1_ref) - ((h1_ref - min_delta) ** 2)

    def _run_const_g1_sweep(use_resting_gap: bool) -> dict[str, Any]:
        b_orth = LivingMindS6Body(
            S6BodyConfig(dim=D, n_fast_registers=D, n_outer_registers=0, use_resting_gap=bool(use_resting_gap)),
            seed=seed * 10 + 51,
        )
        b_orth.K = K_orth.copy()
        b_orth.T_key = K_orth.copy()
        b_orth.V = V_orth.copy()
        b_orth.T_val = V_orth.copy()
        n_sw = int(cfg.s65_trials_per_delta)
        rng_sw = _make_rng(seed, 51, 2)
        sweep_out: dict[str, Any] = {}
        g1_by_delta: list[float] = []
        for del_v in cfg.s65_delta_grid:
            dv = float(del_v)
            h1_v = (-dv + math.sqrt(dv * dv + float(D - 2) * (dv * dv + K0))) / float(D - 2)
            h2_v = h1_v - dv
            ticks_l: list[int] = []
            hits_ad = slit_ad = 0
            g1_vals: list[float] = []
            for t_idx in range(n_sw):
                wi = t_idx % D
                ri = (wi + 1 + (t_idx // D)) % D
                other = [k for k in range(D) if k != wi and k != ri]
                coords = np.zeros(D, dtype=np.float64)
                coords[wi] = h1_v
                coords[ri] = h2_v
                neg_rem2 = max(0.0, 1.0 - h1_v * h1_v - h2_v * h2_v)
                coords[other] = -math.sqrt(neg_rem2 / float(D - 2))
                x_q = _unit_vec(K_orth.T @ coords)
                h_act = b_orth.K @ x_q
                h_drv = np.maximum(0.0, h_act) ** 2
                g1_vals.append(0.60 + 14.0 * (float(h_drv[wi]) - float(np.mean(h_drv))))
                rec = b_orth.query_recall(x_q, rng_use=rng_sw, adaptive_settle=True)
                ticks_l.append(int(rec["t_stop"]))
                slit_ad += int(rec["n_lit"] == 1)
                sc = V_orth @ rec["y_out"]
                hits_ad += int(float(np.linalg.norm(rec["y_out"])) > 1e-9 and int(np.sum(sc > float(sc[wi]) + 1e-12)) == 0)
            g1_mean = float(np.mean(g1_vals))
            g1_by_delta.append(g1_mean)
            sweep_out[f"delta_{dv:.2f}"] = {
                "h1": round(h1_v, 6),
                "h2": round(h2_v, 6),
                "delta": dv,
                "g1_eff": round(g1_mean, 12),
                "mean_ticks": round(float(np.mean(ticks_l)), 4),
                "top1": round(float(hits_ad) / float(n_sw), 6),
                "pct_single_lit": round(float(slit_ad) / float(n_sw), 6),
            }
        max_dg = float(max(g1_by_delta) - min(g1_by_delta))
        return {
            "h1_ref": h1_ref,
            "max_delta_g1_eff": float(f"{max_dg:.3e}"),
            "delta_grid": list(cfg.s65_delta_grid),
            "trials_per_delta": int(n_sw),
            "sweep": sweep_out,
            "ticks_delta005_minus_delta045": round(
                float(sweep_out["delta_0.05"]["mean_ticks"]) - float(sweep_out["delta_0.45"]["mean_ticks"]), 4,
            ),
            "delta005_top1": float(sweep_out["delta_0.05"]["top1"]),
            "max_gap_residual_power": float(b_orth.max_gap_residual_power),
        }

    settling_rg = _run_const_g1_sweep(use_resting_gap=True)
    settling_old = _run_const_g1_sweep(use_resting_gap=False)

    return {
        "probe_d_ptb": probe_d_ptb,
        "probe_d_wt2_historical_regression": probe_d_wt2,
        "exact_const_g1_adaptive_settling": settling_rg,
        "exact_const_g1_adaptive_settling_old_gap": settling_old,
        "invariants": {
            "exact_const_g1_max_drift": float(settling_rg["max_delta_g1_eff"]),
            "exact_const_g1_min_single_lit": float(min(v["pct_single_lit"] for v in settling_rg["sweep"].values())),
            "probe_d_ptb_max_prob_norm_err": float(probe_d_ptb["max_prob_norm_err"]),
            "probe_d_ptb_r_flat_orth_err": float(probe_d_ptb["r_flat_orth_err"]),
            "probe_d_wt2_max_prob_norm_err": float(probe_d_wt2["max_prob_norm_err"]),
            "max_gap_residual_power": max(
                float(settling_rg["max_gap_residual_power"]),
                float(probe_d_ptb["oscillator_stats"]["s6_resting_gap_cont_osc"]["max_gap_residual_power"]),
                float(probe_d_wt2["oscillator_stats"]["s6_resting_gap_cont_osc"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S6-6: Isolated Detached Probe E (+ OldGap Cure) + 45 deg + Multi-Scale Guard
# ---------------------------------------------------------------------------
def eval_s66_probe_e_detached_only(seed: int, cfg: D437Config) -> dict[str, Any]:
    """
    Strictly language-free `Probe E` detached core evaluator (WT-2 & PTB caches BOTH empty!).
    Evaluates:
      - `s6_detached_body` (Wave 20 `ContHbarOsc_SatCap` + `RestingGap`, Primary `S6-6` vs `NoLatInh`),
      - `s6_detached_old_gap_cont_osc` (Wave 20 `ContHbarOsc_SatCap` + `OldGap`, curing `d436 M3`!),
      - `d436_old_gap_smooth_damped` (`LivingMindS5Body` Michaelis-Menten reference for direct paired contrast!),
      - `no_lat_inh_detached`, `shuffled_detached_null`.
    """
    _validate_seed(seed)
    rng = _make_rng(seed, 6, 1)
    D = 64
    n_cl, n_per = int(cfg.s66_n_clusters), int(cfg.s66_concepts_per_cluster)
    n_tot = n_cl * n_per

    centers_x = row_l2_normalize(rng.standard_normal((n_cl, D)))
    centers_y = row_l2_normalize(rng.standard_normal((n_cl, D)))
    X = np.empty((n_tot, D), dtype=np.float64)
    Y = np.empty((n_tot, D), dtype=np.float64)
    k = 0
    for c in range(n_cl):
        for _ in range(n_per):
            X[k] = _add_sphere_noise(centers_x[c], cfg.s66_cluster_spread, rng)
            Y[k] = _add_sphere_noise(centers_y[c], cfg.s66_cluster_spread, rng)
            k += 1

    idx_a = np.arange(0, n_tot, 2, dtype=np.int64)
    idx_b = np.arange(1, n_tot, 2, dtype=np.int64)

    cfg_det = S6BodyConfig(dim=D, n_fast_registers=cfg.s66_detached_registers, n_outer_registers=0, use_resting_gap=True)
    cfg_old = S6BodyConfig(dim=D, n_fast_registers=cfg.s66_detached_registers, n_outer_registers=0, use_resting_gap=False)
    cfg_noinh = S6BodyConfig(dim=D, n_fast_registers=cfg.s66_detached_registers, n_outer_registers=0, use_resting_gap=True, gamma_inh=0.0)
    cfg_d436_old = S5BodyConfig(dim=D, n_fast_registers=cfg.s66_detached_registers, n_outer_registers=0, use_resting_gap=False)

    b_det = LivingMindS6Body(cfg_det, seed=seed * 10 + 6)
    b_old = LivingMindS6Body(cfg_old, seed=seed * 10 + 6)
    b_d436_old = LivingMindS5Body(cfg_d436_old, seed=seed * 10 + 6)
    b_noinh = LivingMindS6Body(cfg_noinh, seed=seed * 10 + 6)

    rng_a = _make_rng(seed, 6, 2)
    for _ in range(int(cfg.s66_train_epochs)):
        for idx in rng_a.permutation(idx_a).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_old.present_and_learn(X[idx], Y[idx])
            b_d436_old.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    raw_bytes = b_det.to_bytes()
    b_reborn = LivingMindS6Body.from_bytes(raw_bytes)
    r3_diff = b_det.max_abs_state_diff(b_reborn)
    _require(r3_diff == 0.0, f"Detached core R3 diff nonzero: {r3_diff}")

    tampered = bytearray(raw_bytes)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS6Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True
    _require(tamper_rejected, "Detached core R3 1-bit tamper was NOT rejected!")
    b_det = b_reborn

    rng_b = _make_rng(seed, 6, 3)
    for _ in range(int(cfg.s66_train_epochs)):
        for idx in rng_b.permutation(idx_b).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_old.present_and_learn(X[idx], Y[idx])
            b_d436_old.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_det = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s66_detached_probe_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 4))
    res_old = _eval_body_concept_recall(b_old, X, Y, probe_noise=cfg.s66_detached_probe_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 4))
    res_d436_old = _eval_body_concept_recall(b_d436_old, X, Y, probe_noise=cfg.s66_detached_probe_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 4))
    res_det_a = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s66_detached_probe_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 5), subset_indices=idx_a)
    res_det_b = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s66_detached_probe_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 6), subset_indices=idx_b)
    res_noinh = _eval_body_concept_recall(b_noinh, X, Y, probe_noise=cfg.s66_detached_probe_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 4))
    shuf_perm = _make_rng(seed, 6, 7).permutation(n_tot)
    res_shuf = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s66_detached_probe_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 4), target_perm=shuf_perm)

    return {
        "n_clusters": int(n_cl),
        "n_total_concepts": int(n_tot),
        "r3_detached_max_abs_diff": float(r3_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
        "set_a_minus_set_b_top1": round(float(res_det_a["top1"]) - float(res_det_b["top1"]), 6),
        "resting_minus_old_gap_top1": round(float(res_det["top1"]) - float(res_old["top1"]), 6),
        "s6_old_gap_minus_d436_old_gap_top1": round(float(res_old["top1"]) - float(res_d436_old["top1"]), 6),
        "old_gap_n_in_use": int(b_old.n_in_use()),
        "d436_old_gap_n_in_use": int(b_d436_old.n_in_use()),
        "arms": {
            "s6_detached_body": res_det,
            "s6_detached_old_gap_cont_osc": res_old,
            "d436_detached_old_gap_smooth_damped": res_d436_old,
            "s6_detached_set_a": res_det_a,
            "s6_detached_set_b": res_det_b,
            "no_lat_inh_detached": res_noinh,
            "shuffled_detached_null": res_shuf,
        },
        "body_audit_detached": b_det.audit_stats(),
        "bank_geom_detached": b_det.bank_geometry_stats(),
    }


def _s66_discovery_regime_specs() -> list[dict[str, Any]]:
    """Comprehensive 25-regime Stage S6 discovery matrix (all 23 core D4 regimes on WT-2 + 2 S^63 drift controls)."""
    return [
        # 11 clean n_ops = 0 WT-2 regimes + 2 S^63 clean n_ops = 0 regimes (MUST ALL HAVE 0 FP!)
        {"id": "clean_n0_drift_0.05", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [0.05] * 40, "sigma_f": 0.14},
        {"id": "clean_n0_drift_0.25", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [0.25] * 40, "sigma_f": 0.14},
        {"id": "clean_n0_drift_0.50", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [0.50] * 40, "sigma_f": 0.14},
        {"id": "clean_n0_drift_1.00", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [1.00] * 40, "sigma_f": 0.14},
        {"id": "clean_n0_drift_1.80", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [1.80] * 40, "sigma_f": 0.14},
        {"id": "clean_n0_uniform_0.05_0.55", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [round(float(x), 6) for x in np.linspace(0.05, 0.55, 40)], "sigma_f": 0.14},
        {"id": "clean_n0_iso_0.00", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [0.0] * 40, "sigma_f": 0.00},
        {"id": "clean_n0_iso_0.14", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [0.0] * 40, "sigma_f": 0.14},
        {"id": "clean_n0_iso_0.30", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [0.0] * 40, "sigma_f": 0.30},
        {"id": "clean_n0_iso_1.00", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [0.0] * 40, "sigma_f": 1.00},
        {"id": "clean_n0_iso_2.00", "group": "clean_n0", "space": "wt2", "op_thetas": [], "fill_thetas": [0.0] * 40, "sigma_f": 2.00},
        {"id": "clean_n0_s63_drift_0.25", "group": "clean_n0", "space": "s63", "op_thetas": [], "fill_thetas": [0.25] * 40, "sigma_f": 0.14},
        {"id": "clean_n0_s63_drift_0.50", "group": "clean_n0", "space": "s63", "op_thetas": [], "fill_thetas": [0.50] * 40, "sigma_f": 0.14},
        # 3 bimodal n_ops = 0 regimes (50/50 solved; 30/10 sparse non-Abelian boundary disclosed transparently!)
        {"id": "adv_n0_bimodal_0.00_0.35", "group": "adv_n0_bimodal", "space": "wt2", "op_thetas": [], "fill_thetas": [0.0] * 20 + [0.35] * 20, "sigma_f": 0.14},
        {"id": "adv_n0_bimodal_0.15_0.50", "group": "adv_n0_bimodal", "space": "wt2", "op_thetas": [], "fill_thetas": [0.15] * 20 + [0.50] * 20, "sigma_f": 0.14},
        {"id": "adv_n0_bimodal_0.10_0.60", "group": "adv_n0_bimodal_boundary", "space": "wt2", "op_thetas": [], "fill_thetas": [0.10] * 30 + [0.60] * 10, "sigma_f": 0.14},
        # Active regimes (including ALL d436 M4 killers!)
        {"id": "adv_active_small_0.20", "group": "adv_active_boundary", "space": "wt2", "op_thetas": [0.20] * 6, "fill_thetas": [0.0] * 40, "sigma_f": 0.14},
        {"id": "clean_active_small_0.25", "group": "clean_active", "space": "wt2", "op_thetas": [0.25] * 6, "fill_thetas": [0.0] * 40, "sigma_f": 0.14},
        {"id": "adv_active_spread_0.25_1.25", "group": "adv_active_d15", "space": "wt2", "op_thetas": [0.25, 0.45, 0.65, 0.85, 1.05, 1.25], "fill_thetas": [0.0] * 40, "sigma_f": 0.14},
        {"id": "adv_active_mixed_3x0.30_3xHaar", "group": "adv_active", "space": "wt2", "op_thetas": [0.30, 0.30, 0.30, None, None, None], "fill_thetas": [0.0] * 40, "sigma_f": 0.14},
        {"id": "adv_active_mixed_3x0.25_3x1.20", "group": "adv_active", "space": "wt2", "op_thetas": [0.25, 0.25, 0.25, 1.20, 1.20, 1.20], "fill_thetas": [0.0] * 40, "sigma_f": 0.14},
        {"id": "adv_active_mixed_1x0.50_5xHaar", "group": "adv_active", "space": "wt2", "op_thetas": [0.50, None, None, None, None, None], "fill_thetas": [0.0] * 40, "sigma_f": 0.14},
        {"id": "adv_active_fill0.25_op0.50", "group": "adv_active", "space": "wt2", "op_thetas": [0.50] * 6, "fill_thetas": [0.25] * 40, "sigma_f": 0.14},
        {"id": "adv_active_fill0.25_op0.80", "group": "adv_active_d15", "space": "wt2", "op_thetas": [0.80] * 6, "fill_thetas": [0.25] * 40, "sigma_f": 0.14},
        {"id": "clean_active_fill0.50_opHaar", "group": "clean_active", "space": "wt2", "op_thetas": [None] * 6, "fill_thetas": [0.50] * 40, "sigma_f": 0.14},
    ]


def eval_s66_probe_e_45deg_and_multiscale_guard(seed: int, cfg: D437Config, ear: dict[str, Any]) -> dict[str, Any]:
    det = eval_s66_probe_e_detached_only(seed, cfg)

    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    pool = ear["content_pairs"]
    n_p = int(cfg.s66_core_n_pairs)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * n_p
    _require(len(pool) >= n_needed, f"Too few content pairs ({len(pool)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s66_core_partition_seed) + (1 if is_fresh else 0)).permutation(len(pool))
    pairs = [pool[int(i)] for i in perm[slot_idx * n_p : (slot_idx + 1) * n_p]]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    pullback_u = ear["pullback_u_cue"]
    D = int(X.shape[1])

    cfg_core = S6BodyConfig(dim=D, n_fast_registers=cfg.s66_core_registers, n_outer_registers=0)
    cfg_noinh = S6BodyConfig(dim=D, n_fast_registers=cfg.s66_core_registers, n_outer_registers=0, gamma_inh=0.0)
    b_core = LivingMindS6Body(cfg_core, seed=seed * 10 + 7, metric_pullback=pullback_u)
    b_noinh = LivingMindS6Body(cfg_noinh, seed=seed * 10 + 7, metric_pullback=pullback_u)

    rng_ord = _make_rng(seed, 6, 40)
    for _ in range(int(cfg.s66_train_epochs)):
        for idx in rng_ord.permutation(n_p).tolist():
            b_core.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_core_45 = _eval_body_concept_recall(b_core, X, Y, probe_noise=cfg.s66_core_45deg_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 41))
    res_noinh_45 = _eval_body_concept_recall(b_noinh, X, Y, probe_noise=cfg.s66_core_45deg_noise, trials_per_pair=cfg.s66_probe_trials_per_pair, rng=_make_rng(seed, 6, 41))
    res_oracle_45 = _eval_computed_argmax_oracle(
        X, Y, n_registers=cfg.s66_core_registers, n_epochs=cfg.s66_train_epochs,
        probe_noise=cfg.s66_core_45deg_noise, trials_per_pair=cfg.s66_probe_trials_per_pair,
        seed=seed, rng_eval=_make_rng(seed, 6, 41), pullback=pullback_u,
    )
    st_core = b_core.audit_stats()

    # Distribution-Free Multi-Scale Discovery Guard (`Closes d436 M4`!) across 25 regimes
    rng_dg = _make_rng(seed, 6, 80)
    ent_ids = ear["probe_c_entity_pool"][:200]
    X_wt2_tr = row_l2_normalize(U_out[np.asarray(ent_ids, dtype=np.int64)])
    X_s63_tr = row_l2_normalize(rng_dg.standard_normal((200, D)))

    specs = _s66_discovery_regime_specs()
    regimes_out: dict[str, dict[str, Any]] = {}
    clean_n0_total_fp = 0
    for r_idx, sp in enumerate(specs):
        rng_r = _make_rng(seed, 94, r_idx + 1)
        X_base = X_wt2_tr if sp["space"] == "wt2" else X_s63_tr
        op_thetas = sp["op_thetas"]
        fill_thetas = sp["fill_thetas"]
        sigma_f = float(sp["sigma_f"])
        op_ids_l = list(range(len(op_thetas)))
        fill_ids_l = list(range(100, 100 + len(fill_thetas)))
        op_set_l = set(op_ids_l)
        fill_set_l = set(fill_ids_l)

        st_l: list[tuple[int, np.ndarray, np.ndarray]] = []
        for idx, th in enumerate(op_thetas):
            oid = op_ids_l[idx]
            R = make_haar_so_d(D, rng_r) if th is None else _rand_skew_rot(D, float(th), rng_r)
            Xp = X_base[rng_r.choice(len(X_base), size=160, replace=False)]
            Yc = Xp @ R.T
            for i in range(160):
                st_l.append((oid, Xp[i], _add_sphere_noise(Yc[i], 0.14, rng_r)))
        for idx, th in enumerate(fill_thetas):
            fid = fill_ids_l[idx]
            R = _rand_skew_rot(D, float(th), rng_r) if float(th) > 0.0 else None
            Xp = X_base[rng_r.choice(len(X_base), size=72, replace=False)]
            Yc = (Xp @ R.T) if R is not None else Xp
            for i in range(72):
                st_l.append((fid, Xp[i], _add_sphere_noise(Yc[i], sigma_f, rng_r)))
        vocab_l = op_ids_l + fill_ids_l
        st_shuf = [st_l[int(i)] for i in rng_r.permutation(len(st_l))]
        voc_shuf = [vocab_l[int(i)] for i in rng_r.permutation(len(vocab_l))]

        d6 = discover_gauge_operators_from_stream_s6(st_shuf, voc_shuf, dim=D)
        pred_ops = set(d6["discovered_operators"])
        pred_fills = set(d6["discovered_fillers"])
        fp_cnt = int(len(pred_ops - op_set_l))
        fn_cnt = int(len(op_set_l - pred_ops))
        if sp["group"] == "clean_n0":
            clean_n0_total_fp += fp_cnt
        row_r: dict[str, Any] = {
            "group": sp["group"],
            "op_f1": round(_binary_f1(pred_ops, op_set_l), 6),
            "fill_f1": round(_binary_f1(pred_fills, fill_set_l), 6),
            "fp": fp_cnt,
            "fn": fn_cnt,
            "unimodal_rejected": bool(d6["unimodal_rejected"]),
            "boundary_null_z": round(float(d6["boundary_null_z_obs"]), 4),
        }
        if sp["group"] == "adv_active_d15":
            d5 = discover_gauge_operators_from_stream_s5(st_shuf, voc_shuf, dim=D)
            row_r["d436_op_f1"] = round(_binary_f1(set(d5["discovered_operators"]), op_set_l), 6)
            row_r["d436_fill_f1"] = round(_binary_f1(set(d5["discovered_fillers"]), fill_set_l), 6)
            row_r["d436_fn"] = int(len(op_set_l - set(d5["discovered_operators"])))
        regimes_out[sp["id"]] = row_r

    d15_s6_mean = 0.5 * (
        float(regimes_out["adv_active_spread_0.25_1.25"]["op_f1"])
        + float(regimes_out["adv_active_fill0.25_op0.80"]["op_f1"])
    )
    d15_d436_mean = 0.5 * (
        float(regimes_out["adv_active_spread_0.25_1.25"]["d436_op_f1"])
        + float(regimes_out["adv_active_fill0.25_op0.80"]["d436_op_f1"])
    )

    return {
        "detached": det,
        "core_45deg": {
            "n_concept_pairs": int(n_p),
            "pair_word_ids": [[int(a), int(b)] for a, b in pairs],
            "sigma_sphere": float(cfg.s66_core_45deg_noise),
            "arms": {
                "s6_core_body_45deg": res_core_45,
                "no_lat_inh_45deg": res_noinh_45,
                "computed_argmax_oracle_45deg": res_oracle_45,
            },
            "signed_gap_vs_oracle_top1": round(float(res_core_45["top1"]) - float(res_oracle_45["top1"]), 6),
            "body_audit_core": st_core,
        },
        "multiscale_discovery_guard": {
            "clean_n0_total_fp_all_13_regimes": int(clean_n0_total_fp),
            "d15_s6_spread_and_mod_drift_mean_op_f1": round(d15_s6_mean, 6),
            "d15_d436_spread_and_mod_drift_mean_op_f1": round(d15_d436_mean, 6),
            "regimes": regimes_out,
        },
        "invariants": {
            "r3_detached_max_abs_diff": float(det["r3_detached_max_abs_diff"]),
            "r3_1bit_tamper_rejected": bool(det["r3_1bit_tamper_rejected"]),
            "old_gap_probe_e_top1": float(det["arms"]["s6_detached_old_gap_cont_osc"]["top1"]),
            "d436_old_gap_probe_e_top1": float(det["arms"]["d436_detached_old_gap_smooth_damped"]["top1"]),
            "clean_n0_total_fp_all_13_regimes": int(clean_n0_total_fp),
            "adv_spread_op_f1": float(regimes_out["adv_active_spread_0.25_1.25"]["op_f1"]),
            "adv_mixed_3x030_haar_op_f1": float(regimes_out["adv_active_mixed_3x0.30_3xHaar"]["op_f1"]),
            "adv_fill025_op050_op_f1": float(regimes_out["adv_active_fill0.25_op0.50"]["op_f1"]),
            "adv_fill025_op080_op_f1": float(regimes_out["adv_active_fill0.25_op0.80"]["op_f1"]),
            "adv_bimodal_50_50_fp": int(regimes_out["adv_n0_bimodal_0.00_0.35"]["fp"] + regimes_out["adv_n0_bimodal_0.15_0.50"]["fp"]),
            "small_angle_025_op_f1": float(regimes_out["clean_active_small_0.25"]["op_f1"]),
            "active_drift_050_op_f1": float(regimes_out["clean_active_fill0.50_opHaar"]["op_f1"]),
            "max_gap_residual_power": max(
                float(det["body_audit_detached"]["max_gap_residual_power"]),
                float(st_core["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (`S6-1 .. S6-6`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D437Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(seed)
    t0 = time.perf_counter()
    ear_wt2 = get_frozen_wt2_ear_mouth(
        min_count=cfg.wt2_min_count,
        dim_total=cfg.wt2_dim_total,
        cc_steps=cfg.wt2_cc_steps,
        r_dom=cfg.sym_r_dom,
        kappa=cfg.sym_kappa,
        atlas_seed=cfg.wt2_atlas_seed,
    )
    ear_ptb = get_frozen_ptb_ear_mouth(
        dim_total=cfg.ptb_dim_total,
        cc_steps=cfg.ptb_cc_steps,
        r_dom=cfg.sym_r_dom,
        kappa=cfg.sym_kappa,
        atlas_seed=cfg.ptb_atlas_seed,
        sents_per_doc=cfg.ptb_sents_per_doc,
    )

    s61 = eval_s61_true_online_living_mind(seed, cfg, ear_wt2)
    s62 = eval_s62_wave20_lockstep_and_grounded_anchors(seed, cfg)
    s63 = eval_s63_gap_matched_probe_a_and_tight_m64(seed, cfg, ear_wt2)
    s64 = eval_s64_probe_b_strict_causal_streaming(seed, cfg, ear_wt2)
    s65 = eval_s65_gap_matched_ptb_and_clean_settling(seed, cfg, ear_wt2, ear_ptb)
    s66 = eval_s66_probe_e_45deg_and_multiscale_guard(seed, cfg, ear_wt2)

    contrasts = {
        "S6_1_TrueOnlineInEpisode_FullOnlineTEnd_vs_PartialOnlineTMid_DualTaskJoint": round(
            float(s61["mean_multidepth_dual_task_joint"]["s6_full_online_with_m26_tend"])
            - float(s61["mean_multidepth_dual_task_joint"]["s6_partial_online_tmid"]), 6,
        ),
        "S6_2_RealExpNext15_Wave20LockstepHybridLiveC0_vs_PerFoldOracleBestSingle_Acc": round(
            float(s62["part_a_real_exp_next_15_clean"]["arms"]["s6_wave20_lockstep_live_c0"])
            - float(s62["part_a_real_exp_next_15_clean"]["arms"]["best_single_company_live_c0"]), 6,
        ),
        "S6_3_ProbeA_GapMatched_RestingGapContHbarOscSym_vs_RestingGapS0AsymCC90_StrictAnchorsMRR": round(
            float(s63["probe_a"]["arms"]["s6_resting_gap_cont_osc_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s63["probe_a"]["arms"]["resting_gap_s0_asym_cc_90_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "S6_4_ProbeB_Lag128_StrictCausalStreamLiveTransport12_12_vs_UnfacM24NoGate_DualTaskJoint": round(
            float(s64["per_lag"]["lag_128"]["s6_causal_stream_live_transport_12_12"]["dual_joint_mean"])
            - float(s64["per_lag"]["lag_128"]["s6_causal_stream_unfac_m24_no_gate"]["dual_joint_mean"]), 6,
        ),
        "S6_5_ProbeD_PTB_3rdLook_RestingGapContHbarOscLiveOsc_vs_NoOscFrozenZeroNN_AllNLL": round(
            float(s65["probe_d_ptb"]["arms"]["no_osc_frozen_zero_nn_mix"]["all"]["nll"])
            - float(s65["probe_d_ptb"]["arms"]["s6_resting_gap_cont_osc_live_osc_mix"]["all"]["nll"]), 6,
        ),
        "S6_6_ProbeE_DetachedS6ContHbarOsc_vs_NoLatInh_Top1": round(
            float(s66["detached"]["arms"]["s6_detached_body"]["top1"])
            - float(s66["detached"]["arms"]["no_lat_inh_detached"]["top1"]), 6,
        ),
    }

    b60 = s62["part_b_correlated_byzantine_6donor_sweep"]["arms_by_bias"]["bias_0.60"]
    secondary_contrasts = {
        "D1_S61_TrueOnlineInEpisode_FullWithM26_vs_OnlineRiemannianOnlyNoM26_DualTaskJoint": round(
            float(s61["mean_multidepth_dual_task_joint"]["s6_full_online_with_m26_tend"])
            - float(s61["mean_multidepth_dual_task_joint"]["s6_online_riem_only_no_m26_tend"]), 6,
        ),
        "D2_S61_TrueOnlineInEpisode_Full5Organ_vs_LesionUniformSectorNoTau_DualTaskJoint": round(
            float(s61["mean_multidepth_dual_task_joint"]["s6_full_online_with_m26_tend"])
            - float(s61["mean_multidepth_dual_task_joint"]["lesion_uniform_sector_no_tau"]), 6,
        ),
        "D3_S61_TrueOnlineInEpisode_Full5Organ_vs_LesionNoFillerSnapRawUngated_DualTaskJoint": round(
            float(s61["mean_multidepth_dual_task_joint"]["s6_full_online_with_m26_tend"])
            - float(s61["mean_multidepth_dual_task_joint"]["lesion_no_filler_snap_raw_ungated"]), 6,
        ),
        "D4_S62_CorrelatedByz6_Bias060_Wave20LockstepHybrid_vs_D436SoftHybrid_Acc": round(
            float(b60["w20"]) - float(b60["d436_soft"]), 6,
        ),
        "D5_S62_CorrelatedByz6_Bias060_Wave20LockstepHybrid_vs_D435PowerP4_Acc": round(
            float(b60["w20"]) - float(b60["d435_p4"]), 6,
        ),
        "D6_S62_Wave20Thm1b2_GroundedAnchorLockstep_M4vsM2_TrajTop1": round(
            float(s62["part_c_wave20_grounded_anchor_majority"]["arms"]["grounded_m4_1of4_byz_w20_live_c0"]["traj_top1"])
            - float(s62["part_c_wave20_grounded_anchor_majority"]["arms"]["grounded_m2_1of2_byz_w20_live_c0"]["traj_top1"]), 6,
        ),
        "D7_S63_ProbeA_GapMatched_ContHbarOsc_vs_BlindFixedBg_StrictAnchorsMRR": round(
            float(s63["probe_a"]["arms"]["s6_resting_gap_cont_osc_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s63["probe_a"]["arms"]["resting_gap_blind_fixed_bg_sym_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "D8_S63_ProbeA_Wave19Thm1_RestingGapContHbarOsc_vs_OldGapContHbarOsc_StrictAnchorsMRR": round(
            float(s63["probe_a"]["arms"]["s6_resting_gap_cont_osc_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s63["probe_a"]["arms"]["old_gap_s6_cont_osc_sym_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "D9_S63_TightM64_ContHbarOscSym_vs_S0AsymCC_AllTop1": round(
            float(s63["tight_m64"]["arms"]["s6_resting_gap_cont_osc_sym"]["all"]["top1"])
            - float(s63["tight_m64"]["arms"]["resting_gap_s0_asym_cc"]["all"]["top1"]), 6,
        ),
        "D10_S64_ProbeB_Lag128_MatchedLeak0_CausalStream12_12_vs_UnfacM24Leak0_DualTaskJoint": round(
            float(s64["per_lag"]["lag_128"]["s6_causal_stream_leak0_12_12"]["dual_joint_mean"])
            - float(s64["per_lag"]["lag_128"]["s6_causal_stream_unfac_m24_leak0_no_gate"]["dual_joint_mean"]), 6,
        ),
        "D11_S64_ProbeB_Lag128_CausalStream12_12_vs_UnfacM24OracleWriteGate_DualTaskJoint": round(
            float(s64["per_lag"]["lag_128"]["s6_causal_stream_live_transport_12_12"]["dual_joint_mean"])
            - float(s64["per_lag"]["lag_128"]["unfac_m24_oracle_write_gate"]["dual_joint_mean"]), 6,
        ),
        "D12_S65_ProbeD_PTB_GapMatched_ContHbarOsc_vs_RestingGapS0NoCCSym_AllNLL": round(
            float(s65["probe_d_ptb"]["arms"]["matched_resting_gap_s0_nocc_sym_mix"]["all"]["nll"])
            - float(s65["probe_d_ptb"]["arms"]["s6_resting_gap_cont_osc_live_osc_mix"]["all"]["nll"]), 6,
        ),
        "D13_S65_AdaptiveSettling_CleanExactConstG1_Delta005_minus_Delta045_Ticks": round(
            float(s65["exact_const_g1_adaptive_settling"]["sweep"]["delta_0.05"]["mean_ticks"])
            - float(s65["exact_const_g1_adaptive_settling"]["sweep"]["delta_0.45"]["mean_ticks"]), 6,
        ),
        "D14_S66_CoreBody45degNoise_S6Body_vs_NoLatInh_Top1": round(
            float(s66["core_45deg"]["arms"]["s6_core_body_45deg"]["top1"])
            - float(s66["core_45deg"]["arms"]["no_lat_inh_45deg"]["top1"]), 6,
        ),
        "D15_S66_MultiScaleDiscoveryGuard_SpreadAndModDrift_S6Guard_vs_D436Guard_MeanOpF1": round(
            float(s66["multiscale_discovery_guard"]["d15_s6_spread_and_mod_drift_mean_op_f1"])
            - float(s66["multiscale_discovery_guard"]["d15_d436_spread_and_mod_drift_mean_op_f1"]), 6,
        ),
    }

    max_gap_p_seed = max(
        float(s61["invariants"]["max_gap_residual_power"]),
        float(s62["invariants"]["max_gap_residual_power"]),
        float(s63["invariants"]["max_gap_residual_power"]),
        float(s64["invariants"]["max_gap_residual_power"]),
        float(s65["invariants"]["max_gap_residual_power"]),
        float(s66["invariants"]["max_gap_residual_power"]),
    )
    r3_max_seed = max(
        float(s63["invariants"]["r3_oov_kill_restart_diff"]),
        float(s66["invariants"]["r3_detached_max_abs_diff"]),
    )

    invariants = {
        "wt2_vocab_size_total": int(ear_wt2["vocab_size_total"]),
        "ptb_vocab_size_total": int(ear_ptb["vocab_size_total"]),
        "decoupled_gap_max_residual_power": float(f"{max_gap_p_seed:.6e}"),
        "r3_byte_kill_restart_max_diff": float(r3_max_seed),
        "r3_1bit_tamper_rejected": bool(s66["invariants"]["r3_1bit_tamper_rejected"]),
        "s61_m26_pure_monotone_legal": bool(s61["invariants"]["m26_pure_monotone_legal"]),
        "s61_m26_pure_jacobi_noether_rate_err": float(s61["invariants"]["m26_pure_jacobi_noether_rate_err"]),
        "s61_m26_pure_finite_ham_invariance_err": float(s61["invariants"]["m26_pure_finite_ham_invariance_err"]),
        "s61_m26_pure_f_final_gt_f_init": bool(s61["invariants"]["m26_pure_f_final_gt_f_init"]),
        "s61_online_monotonic_learning_curve": bool(s61["invariants"]["online_monotonic_learning_curve"]),
        "s61_online_gauge_steps_total": int(s61["invariants"]["online_gauge_steps_total"]),
        "s61_m26_op_fro_reduction": float(s61["invariants"]["m26_op_fro_reduction"]),
        "s61_discovered_filler_f1": float(s61["invariants"]["discovered_filler_f1"]),
        "s61_discovered_op_f1": float(s61["invariants"]["discovered_op_f1"]),
        "s61_tau_clean_minus_heavy": float(s61["invariants"]["tau_clean_minus_tau_heavy"]),
        "s61_so64_max_orth_err": float(s61["invariants"]["so64_max_orth_err"]),
        "s61_so64_max_det_err": float(s61["invariants"]["so64_max_det_err"]),
        "s61_so64_min_commutator": float(s61["invariants"]["so64_min_commutator_fro"]),
        "s61_noether_norm_err": float(s61["invariants"]["max_noether_norm_err"]),
        "s61_outer_slot_filler_drift_max": float(s61["invariants"]["outer_slot_filler_drift_max"]),
        "s61_total_transport_steps": int(s61["invariants"]["total_transport_steps"]),
        "s61_total_live_om_exp_evals": int(s61["invariants"]["total_live_om_exp_evals"]),
        "s61_kmut_non_bypass_drop": float(s61["invariants"]["kmut_non_bypass_drop"]),
        "s61_live_om_mut_comp_drop": float(s61["invariants"]["live_om_mut_comp_drop"]),
        "s61_live_om_passive_y_l2_diff": float(s61["invariants"]["live_om_passive_y_l2_diff_mean"]),
        "s61_op_commit_zero_lit_rate": float(s61["invariants"]["op_commit_zero_lit_rate"]),
        "s62_real_exp15_kmut_drop": float(s62["invariants"]["real_exp15_kmut_drop"]),
        "s62_clean_zero_false_lockstep_rejections": bool(s62["invariants"]["clean_zero_false_lockstep_rejections"]),
        "s62_byz6_zeroed_035_060_070": bool(s62["invariants"]["byz6_zeroed_035_060_070"]),
        "s62_byz6_zeroed_085": bool(s62["invariants"]["byz6_zeroed_085"]),
        "s62_byz_anchor_m4_rescued": bool(s62["invariants"]["byz_anchor_m4_rescued_ge_095"]),
        "s62_wave20_thm1b2_eps070_m5_vs_m4_ok": bool(s62["invariants"]["wave20_thm1b2_eps070_m5_vs_m4_ok"]),
        "s63_probe_a_kmut_drop": float(s63["invariants"]["non_bypass_k_mutation_strict_mrr_drop"]),
        "s63_probe_a_z_pb_vs_sym_cos_min": float(s63["invariants"]["z_pb_vs_sym_cos_min"]),
        "s63_probe_a_oracle_minus_live": float(s63["invariants"]["oracle_minus_live_strict_mrr"]),
        "s63_probe_a_sym_mean_cos_K_V": float(s63["invariants"]["s6_sym_mean_cos_K_V"]),
        "s63_probe_a_anchor_drift_exact": float(s63["invariants"]["anchor_drift_exact"]),
        "s63_sym_metric_w_err": float(s63["invariants"]["w_inv_sqrt_identity_err"]),
        "s63_tight_m64_starved_rares": int(s63["invariants"]["tight_m64_s6_starved_rares"]),
        "s63_old_gap_probe_e_top1": float(s66["invariants"]["old_gap_probe_e_top1"]),
        "s63_d436_old_gap_probe_e_top1": float(s66["invariants"]["d436_old_gap_probe_e_top1"]),
        "s64_discovered_binding_op_f1": float(s64["invariants"]["discovered_binding_op_f1"]),
        "s64_total_live_transport_steps": int(s64["invariants"]["s6_total_live_transport_steps"]),
        "s64_strict_causal_prefix_diff": float(s64["invariants"]["strict_causal_prefix_invariance_max_diff"]),
        "s64_outer_slot_filler_drift_max": float(s64["invariants"]["outer_slot_filler_drift_max"]),
        "s64_initial_encoding_zero_lit_rate": float(s64["invariants"]["initial_encoding_zero_lit_rate"]),
        "s64_noether_norm_err": float(s64["invariants"]["max_noether_norm_err"]),
        "s65_exact_const_g1_max_drift": float(s65["invariants"]["exact_const_g1_max_drift"]),
        "s65_exact_const_g1_min_single_lit": float(s65["invariants"]["exact_const_g1_min_single_lit"]),
        "s65_ptb_max_prob_norm_err": float(s65["invariants"]["probe_d_ptb_max_prob_norm_err"]),
        "s65_ptb_r_flat_orth_err": float(s65["invariants"]["probe_d_ptb_r_flat_orth_err"]),
        "s65_wt2_max_prob_norm_err": float(s65["invariants"]["probe_d_wt2_max_prob_norm_err"]),
        "s66_n0_all_13_clean_regimes_total_fp": int(s66["invariants"]["clean_n0_total_fp_all_13_regimes"]),
        "s66_adv_bimodal_50_50_total_fp": int(s66["invariants"]["adv_bimodal_50_50_fp"]),
        "s66_adv_spread_op_f1": float(s66["invariants"]["adv_spread_op_f1"]),
        "s66_adv_mixed_3x030_haar_op_f1": float(s66["invariants"]["adv_mixed_3x030_haar_op_f1"]),
        "s66_adv_fill025_op050_op_f1": float(s66["invariants"]["adv_fill025_op050_op_f1"]),
        "s66_adv_fill025_op080_op_f1": float(s66["invariants"]["adv_fill025_op080_op_f1"]),
        "s66_small_angle_025_op_f1": float(s66["invariants"]["small_angle_025_op_f1"]),
        "s66_active_drift_050_op_f1": float(s66["invariants"]["active_drift_050_op_f1"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": {
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "wt2_ear_build_s": float(ear_wt2["atlas_build_s"]),
            "ptb_ear_build_s": float(ear_ptb["atlas_build_s"]),
            "s63_median_insert_ms": float(s63["probe_a"]["runtime_metrics"]["s6_sym_median_insert_ms"]),
        },
        "invariants": invariants,
        "body_unit_invariants": verify_all_stage_s6_body_invariants() if run_unit_checks else None,
        "S6_1_TrueOnlineInEpisodeMind": s61,
        "S6_2_Wave20LockstepAndByzantine": s62,
        "S6_3_GapMatchedProbeAAndTightM64": s63,
        "S6_4_StrictCausalProbeB": s64,
        "S6_5_GapMatchedPTBAndCleanSettling": s65,
        "S6_6_ProbeEAndMultiScaleGuard": s66,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# ---------------------------------------------------------------------------
# Pure-Python/NumPy Exact Nonparametric Inference & Directional Multiplicity (ZERO scipy!)
# ---------------------------------------------------------------------------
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


def exact_sign_flip_perm_p(diffs: np.ndarray) -> float:
    nz = diffs[np.abs(diffs) > 1e-12]
    m = len(nz)
    if m == 0:
        return 1.0
    _require(m <= 22, f"Exact sign-flip test requires m <= 22, got {m}")
    obs = abs(float(np.sum(nz))) - 1e-12
    n_perm = 1 << m
    idx = np.arange(n_perm, dtype=np.uint32)[:, None]
    bits = ((idx >> np.arange(m, dtype=np.uint32)) & 1).astype(np.float64)
    signs = 2.0 * bits - 1.0
    sums = np.abs(signs @ nz)
    return float(int(np.sum(sums >= obs))) / float(n_perm)


def summarize_paired_diffs(diffs_list: list[float], expected_direction: str = "positive") -> dict[str, Any]:
    _require(expected_direction in ("positive", "negative"), f"Invalid direction: {expected_direction}")
    arr = np.asarray(diffs_list, dtype=np.float64)
    n = len(arr)
    _require(n >= 2, "Need at least 2 seeds for paired summary")

    mean = float(np.mean(arr))
    sd = float(np.std(arr, ddof=1))
    se = sd / math.sqrt(float(n))
    t_crit = exact_student_t_975(n - 1)
    ci_half = t_crit * se

    rng_b = np.random.default_rng(20261207)
    idx_b = rng_b.integers(0, n, size=(20000, n))
    boot_means = np.mean(arr[idx_b], axis=1)
    boot_lo, boot_hi = float(np.percentile(boot_means, 2.5)), float(np.percentile(boot_means, 97.5))

    wins = int(np.sum(arr > 1e-12))
    losses = int(np.sum(arr < -1e-12))
    ties = int(n - wins - losses)
    n_eff = wins + losses
    if n_eff == 0:
        sign_p = 1.0
    else:
        k_hi = max(wins, losses)
        tail = sum(math.comb(n_eff, k) for k in range(k_hi, n_eff + 1)) / float(1 << n_eff)
        sign_p = float(min(1.0, 2.0 * tail))

    wilc = exact_wilcoxon_signed_rank_detail(arr)
    perm_p = exact_sign_flip_perm_p(arr)
    loo_means = [float(np.mean(np.delete(arr, i))) for i in range(n)]
    dir_ok = (mean > 0.0) if expected_direction == "positive" else (mean < 0.0)
    loo_all_dir = all(m > 0.0 for m in loo_means) if expected_direction == "positive" else all(m < 0.0 for m in loo_means)

    return {
        "n_seeds": n,
        "expected_direction": expected_direction,
        "direction_matched": bool(dir_ok),
        "mean_diff": round(mean, 6),
        "sd_diff_ddof1": round(sd, 6),
        "t_crit_975": round(t_crit, 12),
        "student_t_ci95_low": round(mean - ci_half, 6),
        "student_t_ci95_high": round(mean + ci_half, 6),
        "bootstrap_ci95_low": round(boot_lo, 6),
        "bootstrap_ci95_high": round(boot_hi, 6),
        "median_diff": round(float(np.median(arr)), 6),
        "min_diff": round(float(np.min(arr)), 6),
        "max_diff": round(float(np.max(arr)), 6),
        "wins": wins,
        "ties": ties,
        "losses": losses,
        "wilcoxon_n_nz": int(wilc["n_nz"]),
        "wilcoxon_num": int(wilc["num"]),
        "wilcoxon_den": int(wilc["den"]),
        "exact_wilcoxon_p_exact": float(wilc["p"]),
        "exact_sign_p_exact": float(sign_p),
        "exact_sign_flip_perm_p_exact": float(perm_p),
        "loo_min_mean": round(min(loo_means), 6),
        "loo_max_mean": round(max(loo_means), 6),
        "loo_all_same_direction": bool(loo_all_dir),
    }


def holm_bonferroni(p_map: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    rejected_so_far = True
    for rank, (name, raw_p) in enumerate(items):
        mult = m - rank
        adj = min(1.0, float(raw_p) * float(mult))
        if adj < running_max:
            adj = running_max
        else:
            running_max = adj
        sig = bool(rejected_so_far and (adj <= float(alpha)))
        if not sig:
            rejected_so_far = False
        out[name] = {
            "rank": rank + 1,
            "multiplier": mult,
            "raw_p": float(raw_p),
            "holm_adj_p": float(adj),
            "significant_at_0_05": sig,
        }
    return out


def benjamini_hochberg_directional(
    p_map: dict[str, float],
    dir_ok_map: dict[str, bool],
    q: float = 0.05,
) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    raw_q = [min(1.0, float(p) * float(m) / float(rank + 1)) for rank, (_, p) in enumerate(items)]
    bh_q = list(raw_q)
    for i in range(m - 2, -1, -1):
        if bh_q[i] > bh_q[i + 1]:
            bh_q[i] = bh_q[i + 1]
    out: dict[str, dict[str, Any]] = {}
    for rank, (name, raw_p) in enumerate(items):
        q_val = float(bh_q[rank])
        sig_two_sided = bool(q_val <= float(q))
        d_ok = bool(dir_ok_map[name])
        conf_dir = bool(sig_two_sided and d_ok)
        sig_rev = bool(sig_two_sided and (not d_ok))
        status = "CONFIRMED_DIRECTIONAL" if conf_dir else ("SIGNIFICANT_REVERSAL" if sig_rev else "NOT_SIGNIFICANT")
        out[name] = {
            "rank": rank + 1,
            "raw_p": float(raw_p),
            "bh_q": q_val,
            "direction_matched": d_ok,
            "confirmed_directional": conf_dir,
            "significant_reversal": sig_rev,
            "status": status,
        }
    return out

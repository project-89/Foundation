"""
Stage S3 Unified Metriplectic Self-Organizing Mind Benchmark Harness (`d434_probes.py`):
6 Pre-Registered Confirmatory Primary Rungs (`S3-1..S3-6`, Holm `m = 6`, `alpha = 0.05`) &
15 Mechanistic Secondary Contrasts (`D1..D15`, Directional BH-FDR `q = 0.05`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy` (NOT EVEN `scipy.stats`! Exact closed-form Student-t critical values + pure-Python
    exact `2^n` DP Wilcoxon signed-rank test!).
  - ZERO `torch`, `jax`, `tensorflow`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

All 3 Training Wheels Removed + All `d433` Forensic Cures Baked In:
  - `S3-1` (`Probe C` — ZERO-ORACLE Raw-Stream Haar-Random `SO(64)` Non-Abelian Composition
    `L = 2, 4, 8` with `90%` Anonymous Fillers): `S3_SelfDiscovered_O64` vs optimal rotated
    `DOFMatched_Commuting_Abelian` (`Q_rot SO(2)^{32} Q_rot^T`) on Mean Multi-Depth Dual-Task Joint
    Accuracy (`0.5 * comp_acc + 0.5 * Q_in_filler_acc`), plus `D1` (`d433_SU2_Tiled_Ansatz`),
    `D2` (`S3_RawUngated_NoFillerSnap`), `D3` (`Unfac_OWG` with oracle write gate!), and `body.K`
    permutation non-bypass check (`> 0.50` crash on all 20 seeds!).
  - `S3-2` (`Probe B` — ZERO-ORACLE Curvature-Gated Dual-Task `Fact + Q_in` Working Memory Across
    Lag `L = 128`): `S3_CurvatureGated_12_12` (NO teacher's bell!) vs `S1_UnfacM24_NoGate` on
    Lag-128 Dual-Task Joint Mean, plus `D4` (`UnfacM24_OracleWriteGate`), `D5` (`S0B_M12_NoGate`),
    `D6` (`S2_EndogFreqHeuristic`, `w0 >= 2500`).
  - `S3-3` (Live Space (+) Gauge Metriplectic Co-Evolution + Verifier-Free Algebraic Equivariance
    Trust `tau_s`): Part A verifies Module 26 Thm 2b monotone legal ascent, Jacobi-Noether err
    `< 1e-12`, spontaneous chiral `su(2)_{L/R}` crystal emergence (`|chi| > 0.9999`), & `D7`
    (crystallized `su(2)` vs Cartan `so(2) (+) so(2)` in live `C0`); Part B verifies verifier-free
    multi-sector `tau_s` in live `C0` (`S3_EquivarianceWeighted_LiveC0` vs `S3_UniformUnweighted_LiveC0`
    primary, plus `D8` vs `S3_RandomSectorPick` and `tau_clean - tau_heavy > 0`!).
  - `S3-4` (`Probe A` Permanent `UnconditionalBgHbar` Cure on Honest `strict_vs_anchors` Live `C0`
    + Tight `M = 64` Co-Verification): `S3_UncondBgHbar_Sym_LiveC0` vs step-matched `S0_AsymCC_90`
    primary, plus `D9` (vs `d433_BlindFixedBgHbar_Sym`), `D10` (vs `Unwhitened`), `D11` (Tight `M=64`).
  - `S3-5` (De-Confounded Constant-`h_1 = 0.65` Wave 16-A Adaptive Settling + Real WT-2 `Probe D`
    `20` Chunks, 8th Look Disclosed): Primary `T_settle(Delta=0.05, h_1=0.65) - T_settle(Delta=0.60, h_1=0.65)`,
    plus `D12` (vs `NoOsc`), `D13` (vs `S0_80_70_AsymCC`), `D14` (vs `S0_80_70_NoCC_Sym`).
  - `S3-6` (`Probe E` Isolated Detached Non-Linguistic Modality + `45 deg` Stress + `R3`):
    Primary `S3_Detached_Body` vs `NoLatInh_Detached`, plus `D15` (`45 deg` Core BODY vs `NoLatInh`).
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
_D433_DIR = _PKG_DIR.parent / "d433_stage_s1b_s2_metriplectic_dual_task_nonabelian"
_D432_DIR = _PKG_DIR.parent / "d432_stage_s0b_s1_symmetric_metric_commit_slots"
_D431_DIR = _PKG_DIR.parent / "d431_stage_s0_coherence_capital_body"
for _ext in (str(_D433_DIR), str(_D432_DIR), str(_D431_DIR)):
    if _ext not in sys.path:
        sys.path.append(_ext)
if str(_PKG_DIR) in sys.path:
    sys.path.remove(str(_PKG_DIR))
sys.path.insert(0, str(_PKG_DIR))

from d431_body import BodyConfig as LegacyS0BodyConfig, LivingMindS0Body  # noqa: E402
from d433_body import (  # noqa: E402
    LivingMindS2Body as LegacyD433Body,
    S2BodyConfig as LegacyD433BodyConfig,
    fit_commuting_torus_procrustes_32dof,
    fit_su2_block_procrustes_32dof,
)
from d434_body import (  # noqa: E402
    LivingMindS3Body,
    MetriplecticGaugeWireS3,
    S3BodyConfig,
    _frob_sq,
    _unit_vec,
    chirality_index_so4,
    discover_gauge_operators_from_stream,
    estimate_algebraic_equivariance_precision,
    filter_transitions_by_equivariance,
    fit_general_o_d_polar_procrustes,
    lift_so4_generator_to_so_d,
    make_haar_so_d,
    solve_unified_metriplectic_ascent,
    verify_all_stage_s3_body_invariants,
)
from d434_data import (  # noqa: E402
    _require,
    build_causal_multiscale_context_stream,
    fill_mkn3_batch,
    get_frozen_wt2_ear_mouth,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
)

DEV_SEEDS: list[int] = [43401, 43402, 43403, 43404]
FRESH_SEEDS: list[int] = list(range(43411, 43431))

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
    ("S3_1_ProbeC_RawStream_HaarSO64_SelfDiscoveredO64_vs_RotatedCommutingAbelian_DualTaskJoint", "S3-1", "positive", "wilcoxon"),
    ("S3_2_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_UnfacM24NoGate_DualTaskJoint", "S3-2", "positive", "wilcoxon"),
    ("S3_3_EquivarianceTrust_WeightedLiveC0_vs_UniformUnweightedLiveC0_TrajTop1", "S3-3", "positive", "wilcoxon"),
    ("S3_4_ProbeA_UncondBgHbarSym_vs_StepMatchedS0AsymCC90_StrictAnchorsMRR", "S3-4", "positive", "wilcoxon"),
    ("S3_5_AdaptiveSettling_ConstH1_065_Delta005_minus_Delta060_Ticks", "S3-5", "positive", "wilcoxon"),
    ("S3_6_ProbeE_DetachedS3Body_vs_NoLatInh_Top1", "S3-6", "positive", "wilcoxon"),
)

# 15 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("D1_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_d433SU2TiledAnsatz_CompAcc", "S3-1", "positive"),
    ("D2_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_RawUngatedNoFillerSnap_CompAcc", "S3-1", "positive"),
    ("D3_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_UnfacOracleWriteGate_DualTaskJoint", "S3-1", "positive"),
    ("D4_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_UnfacM24OracleWriteGate_DualTaskJoint", "S3-2", "positive"),
    ("D5_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_S0BM12NoGate_DualTaskJoint", "S3-2", "positive"),
    ("D6_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_S2EndogFreqHeuristic_DualTaskJoint", "S3-2", "positive"),
    ("D7_S33_CrystallizedSU2_vs_CommutingCartan_LiveC0OrderSepAcc", "S3-3", "positive"),
    ("D8_S33_EquivarianceWeighted_vs_RandomSectorPick_TrajTop1", "S3-3", "positive"),
    ("D9_S34_ProbeA_UncondBgHbarSym_vs_d433BlindFixedBgHbarSym_StrictAnchorsMRR", "S3-4", "positive"),
    ("D10_S34_ProbeA_UncondBgHbarSym_vs_Unwhitened_StrictAnchorsMRR", "S3-4", "positive"),
    ("D11_S34_TightM64_UncondBgHbarSym_vs_S0AsymCC_AllTop1", "S3-4", "positive"),
    ("D12_S35_ProbeD_S3UncondBgLiveOsc_vs_NoOscFrozenZeroNN_AllNLL", "S3-5", "positive"),
    ("D13_S35_ProbeD_BudgetMatched_S3UncondBgLiveOsc_vs_S0_80_70_AsymCC_AllNLL", "S3-5", "positive"),
    ("D14_S35_ProbeD_BudgetMatched_S3UncondBgLiveOsc_vs_S0_80_70_NoCC_Sym_AllNLL", "S3-5", "positive"),
    ("D15_S36_CoreBody45degNoise_S3Body_vs_NoLatInh_Top1", "S3-6", "positive"),
)


@dataclass(frozen=True)
class D434Config:
    """Strictly dev/val-calibrated pure-physics parameters for Stage S3 (`d434`)."""

    # Frozen Zero-NN Ear/Mouth atlas (identical train-only WT-2 atlas to d431/d432/d433!)
    wt2_min_count: int = 2
    wt2_dim_total: int = 128
    wt2_cc_steps: int = 35
    wt2_atlas_seed: int = 431000
    sym_r_dom: int = 10
    sym_kappa: float = 1.8

    # S3-1 (Probe C): ZERO-ORACLE Raw-Stream Haar SO(64) Composition (L = 2, 4, 8) + 90% Fillers
    s31_depths: tuple[int, ...] = (2, 4, 8)
    s31_pairs_per_depth: int = 16
    s31_n_train_entities: int = 200
    s31_n_filler_vocab: int = 120          # 120 fillers x 72 = 8,640 (90.0%) vs 6 ops x 160 = 960 (10.0%)
    s31_op_warmup_trans: int = 160
    s31_filler_warmup_trans: int = 72
    s31_warmup_obs_noise: float = 0.14
    s31_fillers_per_op: int = 9            # Exact 90.0% fillers in every raw test stream!
    s31_min_disp_floor: float = 0.12
    s31_fast_registers: int = 12
    s31_outer_registers: int = 12          # Total M = 24 (exact match to Unfac_OWG M = 24!)
    s31_n_steps: int = 90

    # S3-2 (Probe B): ZERO-ORACLE Curvature-Gated Dual-Task Fact + Q_in Working Memory (Lag 16, 64, 128)
    s32_lags: tuple[int, ...] = (16, 64, 128)
    s32_trials_per_lag: int = 16
    s32_facts_per_episode: int = 4
    s32_n_cands: int = 48
    s32_n_filler_vocab: int = 96
    s32_op_warmup_trans: int = 140
    s32_filler_warmup_trans: int = 32
    s32_warmup_obs_noise: float = 0.10
    s32_min_disp_floor: float = 0.12
    s32_fast_registers: int = 12
    s32_outer_registers: int = 12
    s32_n_steps: int = 90
    s32_freq_heuristic_thresh: int = 2500

    # S3-3: Module 26 Live Space (+) Gauge Co-Evolution + Verifier-Free Algebraic Equivariance Trust tau_s
    s33_m26_n_nodes: int = 8
    s33_m26_lam: float = 0.5
    s33_m26_p: float = 1.0
    s33_m26_dt: float = 0.15
    s33_m26_n_steps: int = 320
    s33_d7_n_pairs: int = 16
    s33_eq_n_sectors: int = 3
    s33_eq_corrupt_rates: tuple[float, ...] = (0.00, 0.30, 0.70)
    s33_eq_obs_per_sector: int = 288       # ~3 draws per (op, src) across 4 ops x 24 S_4 states
    s33_eq_prior_strength: float = 2.0
    s33_eq_power: float = 4.0
    s33_eq_min_tau: float = 0.01
    s33_eq_n_eval_trajs: int = 32
    s33_eq_traj_len: int = 4
    s33_eq_n_registers: int = 48

    # S3-4 (Probe A + Tight M = 64): Permanent UnconditionalBgHbar Cure
    s34_n_oov_per_seed: int = 64
    s34_ctx_window: int = 4
    s34_n_registers: int = 128
    s34_n_steps: int = 90
    s34_h_bar_max: float = 0.96
    s34_partition_seed: int = 434100
    s34_tight_n_hub_concepts: int = 16
    s34_tight_n_rare_concepts: int = 48
    s34_tight_n_registers: int = 64
    s34_tight_hub_repeats: int = 20
    s34_tight_rare_repeats: int = 1
    s34_tight_stream_jitter: float = 0.25
    s34_tight_probe_noise_sphere: float = 0.65
    s34_tight_probe_trials_per_pair: int = 4
    s34_tight_partition_seed: int = 434200

    # S3-5: Constant-h_1 = 0.65 Pure-Gap Adaptive Settling + Real WT-2 Probe D (20 Chunks, 8th Look)
    s35_const_h1: float = 0.65
    s35_delta_grid: tuple[float, ...] = (0.60, 0.45, 0.30, 0.20, 0.10, 0.05)
    s35_trials_per_delta: int = 128
    s35_cache_lam: float = 0.20
    s35_geom_mix_lam: float = 0.06
    s35_geom_beta_sem: float = 4.00
    s35_geom_beta_loc: float = 6.00
    s35_geom_beta_osc: float = 2.00
    s35_osc_registers: int = 80
    s35_osc_steps: int = 70
    s35_osc_gap_steps: int = 18
    s35_alpha_u: float = 0.62
    s35_alpha_c: float = 0.38

    # S3-6 (Probe E): Detached Non-Linguistic Modality + Core BODY 45-deg Noise Stress + R3
    s36_n_clusters: int = 8
    s36_concepts_per_cluster: int = 8
    s36_cluster_spread: float = 0.45
    s36_detached_registers: int = 128
    s36_train_epochs: int = 3
    s36_detached_probe_noise: float = 0.30
    s36_probe_trials_per_pair: int = 3
    s36_core_n_pairs: int = 96
    s36_core_registers: int = 192
    s36_core_45deg_noise: float = 1.00
    s36_core_partition_seed: int = 434600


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


def _extract_real_invariant_basis_so_d(R0: np.ndarray) -> np.ndarray:
    """Exact orthonormal real 2D invariant-plane basis `Q_rot` of `R0 in SO(D)` (pure NumPy, for rotated Abelian comparator)."""
    dim = int(R0.shape[0])
    evals, evecs = np.linalg.eig(R0)
    cols: list[np.ndarray] = []
    used = np.zeros(dim, dtype=bool)
    order = np.argsort(-np.abs(evals.imag))
    for idx in order.tolist():
        if used[idx]:
            continue
        lam = evals[idx]
        if abs(lam.imag) > 1e-9:
            partner = -1
            best_dist = 1e9
            for j in range(dim):
                if j != idx and not used[j]:
                    dist = abs(evals[j] - np.conj(lam))
                    if dist < best_dist:
                        best_dist = dist
                        partner = j
            used[idx] = True
            if partner >= 0:
                used[partner] = True
            v = evecs[:, idx]
            a = np.real(v).astype(np.float64)
            b = np.imag(v).astype(np.float64)
            for c_prev in cols:
                a = a - float(np.dot(a, c_prev)) * c_prev
            a = _unit_vec(a)
            for c_prev in cols:
                b = b - float(np.dot(b, c_prev)) * c_prev
            b = b - float(np.dot(b, a)) * a
            b = _unit_vec(b)
            cols.append(a)
            cols.append(b)
    for idx in range(dim):
        if not used[idx]:
            used[idx] = True
            a = np.real(evecs[:, idx]).astype(np.float64)
            for c_prev in cols:
                a = a - float(np.dot(a, c_prev)) * c_prev
            cols.append(_unit_vec(a))
    Q = np.column_stack(cols)
    orth_err = float(np.linalg.norm(Q.T @ Q - np.eye(dim, dtype=np.float64), ord="fro"))
    _require(orth_err < 1e-10, f"Rotated torus basis not orthogonal: {orth_err:.3e}")
    return np.ascontiguousarray(Q, dtype=np.float64)


def _binary_f1(pred_set: set[int], true_set: set[int]) -> float:
    tp = len(pred_set & true_set)
    fp = len(pred_set - true_set)
    fn = len(true_set - pred_set)
    den = 2 * tp + fp + fn
    return 1.0 if den == 0 else float(2 * tp) / float(den)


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
# Rung S3-1 (`Probe C`): ZERO-ORACLE Raw-Stream Haar SO(64) Composition (L = 2, 4, 8) + 90% Fillers
# ---------------------------------------------------------------------------
def eval_s31_probe_c_zero_oracle_haar_raw_stream(seed: int, cfg: D434Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S3-1` (`Probe C`):
      - ZERO pre-parsed clause tuples, ZERO oracle `commit_broadcast`, ZERO `SU(2)^{10}` block ansatz!
      - World generates 6 arbitrary Haar-random `SO(64)` non-Abelian operators (`min_comm >> 1`)
        interleaved with `90%` anonymous background filler tokens (`R*_bg = I_64`).
      - `S3_SelfDiscovered_O64` discovers fillers vs active `O(64)` operators strictly unsupervised
        from unlabeled warmup transitions (`discover_gauge_operators_from_stream`), processes raw flat
        token streams token-by-token (`process_raw_gauge_stream`), and reads out both composed state
        and `Q_in` filler awareness via live zero-`argmax` `C0` oscillators!
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    chunk_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    eval_arts = wt["test_chunks_20"][chunk_idx] if is_fresh else wt["val_chunks_20"][chunk_idx]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    V_in = int(ear["vocab_size_words"])
    w2i = ear["w2i"]
    d = int(U_out.shape[1])
    rng = _make_rng(seed, 1, 1)

    op_words = ("above", "below", "before", "after", "inside", "outside")
    for w_req in op_words:
        _require(w_req in w2i, f"Missing required Probe C op word: {w_req}")
    op_ids = [int(w2i[w]) for w in op_words]
    op_set = set(op_ids)

    # Disjoint train vs test entities (ZERO entity overlap!)
    clean_ent_pool = [int(w) for w in ear["probe_c_entity_pool"] if int(w) not in op_set]
    _require(len(clean_ent_pool) >= int(cfg.s31_n_train_entities) + 200, f"Too few Probe C entities: {len(clean_ent_pool)}")
    perm_e = rng.permutation(len(clean_ent_pool))
    n_tr_e = int(cfg.s31_n_train_entities)
    train_ent_ids = [clean_ent_pool[int(i)] for i in perm_e[:n_tr_e]]
    test_ent_ids = [clean_ent_pool[int(i)] for i in perm_e[n_tr_e:]]
    _require(len(set(train_ent_ids) & set(test_ent_ids)) == 0, "Probe C train/test entity overlap!")

    # Distinct real WT-2 filler tokens from the seed's chunk (disjoint from ops & entities)
    flat_toks = np.concatenate([a for a in eval_arts if len(a) >= 4])
    chunk_content_words = sorted({
        int(w) for w in flat_toks.tolist()
        if 150 <= int(w) < V_in and int(w) not in op_set
    })
    n_fill_vocab = int(cfg.s31_n_filler_vocab)
    _require(len(chunk_content_words) >= n_fill_vocab, f"Too few filler words in chunk {chunk_idx}: {len(chunk_content_words)}")
    perm_f = rng.permutation(len(chunk_content_words))
    filler_ids = [chunk_content_words[int(i)] for i in perm_f[:n_fill_vocab]]
    filler_set = set(filler_ids)

    # Arbitrary Haar-random SO(64) world operators (ZERO block structure!)
    world_ops: dict[int, np.ndarray] = {oid: make_haar_so_d(d, rng) for oid in op_ids}
    Q_rot_ab = _extract_real_invariant_basis_so_d(world_ops[op_ids[0]])

    # Build anonymous unlabeled warmup transition stream (exact 90.0% fillers, 10.0% operators!)
    X_tr_pool = row_l2_normalize(U_out[np.asarray(train_ent_ids, dtype=np.int64)])
    rng_warm = _make_rng(seed, 1, 2)
    sigma_w = float(cfg.s31_warmup_obs_noise)
    warmup_transitions: list[tuple[int, np.ndarray, np.ndarray]] = []
    op_fit_pairs: dict[int, tuple[np.ndarray, np.ndarray]] = {}

    for oid in op_ids:
        n_op_tr = int(cfg.s31_op_warmup_trans)
        sel = rng_warm.choice(len(X_tr_pool), size=n_op_tr, replace=False)
        Xp = X_tr_pool[sel]
        Yc = Xp @ world_ops[oid].T
        Yn = np.array([_add_sphere_noise(Yc[i], sigma_w, rng_warm) for i in range(n_op_tr)], dtype=np.float64)
        op_fit_pairs[oid] = (Xp, Yn)
        for i in range(n_op_tr):
            warmup_transitions.append((oid, Xp[i], Yn[i]))

    n_fill_tr = int(cfg.s31_filler_warmup_trans)
    for fid in filler_ids:
        sel = rng_warm.choice(len(X_tr_pool), size=n_fill_tr, replace=False)
        Xp = X_tr_pool[sel]
        for i in range(n_fill_tr):
            Yn_i = _add_sphere_noise(Xp[i], sigma_w, rng_warm)
            warmup_transitions.append((fid, Xp[i], Yn_i))

    # Shuffle warmup transitions & token_vocab so token order leaks ZERO information!
    vocab_all = op_ids + filler_ids
    vocab_perm = [vocab_all[int(i)] for i in rng_warm.permutation(len(vocab_all))]
    tr_perm_idx = rng_warm.permutation(len(warmup_transitions))
    anon_stream = [warmup_transitions[int(i)] for i in tr_perm_idx]

    # ZERO-ORACLE unsupervised filler-vs-operator discovery (Module 25 Thms 3 & 4a)
    disc = discover_gauge_operators_from_stream(
        anon_stream, vocab_perm, dim=d, min_disp_floor=float(cfg.s31_min_disp_floor),
    )
    disc_op_set = set(disc["discovered_operators"])
    disc_filler_set = set(disc["discovered_fillers"])
    op_f1 = _binary_f1(disc_op_set, op_set)
    filler_f1 = _binary_f1(disc_filler_set, filler_set)

    # Fit comparator operator banks strictly on the EXACT SAME warmup transitions!
    fitted_o64_gated = disc["R_gated_op_map"]
    fitted_raw_all = disc["R_raw_all_map"]
    fitted_su2_tiled: dict[int, np.ndarray] = {}
    fitted_ab_rot: dict[int, np.ndarray] = {}

    X_te_chk = row_l2_normalize(U_out[np.asarray(test_ent_ids[:64], dtype=np.int64)])
    cos_1hop = {"s3_o64": [], "ab_rot": [], "su2_tiled": []}
    for oid in op_ids:
        Xp, Yn = op_fit_pairs[oid]
        R_su2 = fit_su2_block_procrustes_32dof(Xp, Yn)
        A_rot = fit_commuting_torus_procrustes_32dof(Xp @ Q_rot_ab, Yn @ Q_rot_ab)
        R_ab = np.ascontiguousarray(Q_rot_ab @ A_rot @ Q_rot_ab.T, dtype=np.float64)
        fitted_su2_tiled[oid] = R_su2
        fitted_ab_rot[oid] = R_ab

        Y_te_true = X_te_chk @ world_ops[oid].T
        R_s3 = fitted_o64_gated.get(oid, np.eye(d, dtype=np.float64))
        cos_1hop["s3_o64"].append(float(np.mean(np.sum((X_te_chk @ R_s3.T) * Y_te_true, axis=1))))
        cos_1hop["ab_rot"].append(float(np.mean(np.sum((X_te_chk @ R_ab.T) * Y_te_true, axis=1))))
        cos_1hop["su2_tiled"].append(float(np.mean(np.sum((X_te_chk @ R_su2.T) * Y_te_true, axis=1))))

    # Verify algebraic invariants of discovered O(64) wire & rotated commuting Abelian wire
    wire_s3_chk = MetriplecticGaugeWireS3(
        d, fitted_o64_gated, discovered_operator_ids=disc["discovered_operators"], snap_fillers_to_identity=True,
    )
    wire_ab_chk = MetriplecticGaugeWireS3(
        d, fitted_ab_rot, discovered_operator_ids=op_ids, is_abelian_control=True, snap_fillers_to_identity=True,
    )
    s3_alg = wire_s3_chk.verify_algebraic_identities()
    ab_alg = wire_ab_chk.verify_algebraic_identities()
    _require(ab_alg["max_commutator_fro"] < 1e-11, f"Rotated Abelian failed commutativity: {ab_alg['max_commutator_fro']:.3e}")
    _require(s3_alg["max_orth_err"] < 1e-11, f"Discovered O(64) failed orthogonality: {s3_alg['max_orth_err']:.3e}")

    M_fast = int(cfg.s31_fast_registers)
    M_outer = int(cfg.s31_outer_registers)
    M_tot = M_fast + M_outer
    cfg_fact = S3BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s31_n_steps))
    cfg_unfac = S3BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s31_n_steps))

    arm_names = (
        "s3_self_discovered_o64",
        "dof_matched_commuting_abelian",
        "d433_su2_tiled_ansatz",
        "s3_raw_ungated_no_filler_snap",
        "unfac_owg",
    )
    n_pairs = int(cfg.s31_pairs_per_depth)
    f_per_op = int(cfg.s31_fillers_per_op)
    max_outer_drift = 0.0
    max_noether_err = 0.0
    max_gap_p = 0.0
    total_s3_op_zero_lit = 0
    total_s3_op_commits = 0

    def _run_raw_stream_arm(
        x_init: np.ndarray,
        raw_stream: list[int],
        last_fw0: int,
        op_map: dict[int, np.ndarray],
        disc_ids: Sequence[int],
        *,
        b_cfg: S3BodyConfig,
        snap_fillers: bool,
        is_abelian: bool,
        gate_write_only: bool,
        override_mask: list[bool] | None,
        trial_seed: int,
        also_k_mut: bool = False,
    ) -> dict[str, Any]:
        wire = MetriplecticGaugeWireS3(
            d, op_map, discovered_operator_ids=disc_ids,
            is_abelian_control=is_abelian, snap_fillers_to_identity=snap_fillers,
        )
        body = LivingMindS3Body(b_cfg, seed=trial_seed, metric_pullback=None, wire=wire)
        rng_q = _make_rng(trial_seed, 11, 1 if b_cfg.n_outer_registers > 0 else 2)
        st_res = body.process_raw_gauge_stream(
            x_init, raw_stream, U_out, W_in,
            rng_use=rng_q, gate_write_only=gate_write_only, override_commit_mask=override_mask,
        )
        rec_comp = body.query_recall(st_res["final_u_depth"], rng_use=rng_q)
        rec_qin = body.query_recall(U_out[last_fw0], rng_use=rng_q)

        y_kmut: np.ndarray | None = None
        if also_k_mut:
            b_mut = LivingMindS3Body.from_bytes(body.to_bytes())
            act_ids = np.nonzero(b_mut.in_use_mask())[0]
            if len(act_ids) >= 2:
                rolled = np.roll(act_ids, max(1, len(act_ids) // 3))
                b_mut.K[act_ids] = b_mut.K[rolled].copy()
            y_kmut = b_mut.query_recall(st_res["final_u_depth"], rng_use=_make_rng(trial_seed, 19, 9))["y_out"]

        return {
            "y_comp": rec_comp["y_out"],
            "y_qin": rec_qin["y_out"],
            "y_kmut": y_kmut,
            "outer_drift": float(st_res["max_outer_filler_drift"]),
            "noether_err": float(st_res["max_noether_norm_err"]),
            "gap_p": float(body.max_gap_residual_power),
            "n_op_commits": int(st_res["n_op_commits"]),
            "n_op_zero_lit": int(st_res["n_op_zero_lit"]),
        }

    per_depth: dict[str, Any] = {}
    kmut_comp_acc_by_depth: list[float] = []

    for depth in cfg.s31_depths:
        L = int(depth)
        acc = {nm: {"comp_joint": 0, "comp_single": 0, "qin_top1": 0.0, "dual_joint": 0.0} for nm in arm_names}
        kmut_joint_hits = 0

        for pi in range(n_pairs):
            ent_w = test_ent_ids[int(rng.integers(0, len(test_ent_ids)))]
            x_e = _unit_vec(U_out[ent_w])

            # Draw L-hop non-Abelian operator chain with distinct last two ops for exact AB != BA swap
            ops_fwd: list[int] = []
            for step_i in range(L):
                prev_op = ops_fwd[-1] if ops_fwd else -1
                choices = [oid for oid in op_ids if oid != prev_op]
                ops_fwd.append(choices[int(rng.integers(0, len(choices)))])
            ops_swp = list(ops_fwd)
            ops_swp[-2], ops_swp[-1] = ops_swp[-1], ops_swp[-2]

            # Build raw flat token streams of length 10*L (exact 90.0% fillers, 10.0% operators!)
            # Trailing 2 tokens are consecutive fillers (last_fw0, last_fw1) for Q_in awareness test
            n_fill_stream = L * f_per_op
            fill_draw = [filler_ids[int(i)] for i in rng.choice(len(filler_ids), size=n_fill_stream, replace=False)]
            last_fw0, last_fw1 = fill_draw[-2], fill_draw[-1]
            prefix_fills = fill_draw[:-2]
            # Place L operators at L distinct slots inside the first (10*L - 2) positions
            n_pre_tot = L + len(prefix_fills)
            op_positions = sorted(int(p) for p in rng.choice(n_pre_tot, size=L, replace=False))
            op_pos_set = set(op_positions)

            def _build_flat_stream(op_chain: list[int]) -> tuple[list[int], list[bool]]:
                stream: list[int] = []
                mask: list[bool] = []
                o_cur = 0
                f_cur = 0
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

            stream_fwd, mask_fwd = _build_flat_stream(ops_fwd)
            stream_swp, mask_swp = _build_flat_stream(ops_swp)

            # Build true composed targets & rich candidate pool (y_fwd, y_swp, intermediates, alt chains)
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
                y_alt, _ = _compose_true(alt_ops)
                cand_vecs.append(y_alt)
            cand_M = np.vstack(cand_vecs)

            other_47 = [cw for cw in chunk_content_words if cw != last_fw1][:47]
            qin_pool_W = row_l2_normalize(
                np.vstack([W_in[last_fw1 : last_fw1 + 1], W_in[np.asarray(other_47, dtype=np.int64)]])
            )

            pair_seed = seed * 10000 + L * 500 + pi

            def _is_top1(y_v: np.ndarray, mat: np.ndarray, tgt: int) -> bool:
                if float(np.linalg.norm(y_v)) <= 1e-9:
                    return False
                sc = mat @ y_v
                return int(np.sum(sc > float(sc[tgt]) + 1e-12)) == 0

            def _record(nm: str, r1: dict[str, Any], r2: dict[str, Any]) -> None:
                ok_c1 = _is_top1(r1["y_comp"], cand_M, 0)
                ok_c2 = _is_top1(r2["y_comp"], cand_M, 1)
                c_joint = 1.0 if (ok_c1 and ok_c2) else 0.0
                q1 = 1.0 if _is_top1(r1["y_qin"], qin_pool_W, 0) else 0.0
                q2 = 1.0 if _is_top1(r2["y_qin"], qin_pool_W, 0) else 0.0
                q_pair = 0.5 * (q1 + q2)
                st = acc[nm]
                st["comp_single"] += int(ok_c1) + int(ok_c2)
                st["comp_joint"] += int(c_joint > 0.5)
                st["qin_top1"] += q_pair
                st["dual_joint"] += 0.5 * c_joint + 0.5 * q_pair

            # Arm 1: S3_SelfDiscovered_O64 (ZERO oracle, general O(64), filler snap R=I, I_outer (+) Q_in!)
            r1 = _run_raw_stream_arm(
                x_e, stream_fwd, last_fw0, fitted_o64_gated, disc["discovered_operators"],
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed, also_k_mut=True,
            )
            r2 = _run_raw_stream_arm(
                x_e, stream_swp, last_fw0, fitted_o64_gated, disc["discovered_operators"],
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed, also_k_mut=True,
            )
            _record("s3_self_discovered_o64", r1, r2)
            max_outer_drift = max(max_outer_drift, r1["outer_drift"], r2["outer_drift"])
            max_noether_err = max(max_noether_err, r1["noether_err"], r2["noether_err"])
            max_gap_p = max(max_gap_p, r1["gap_p"], r2["gap_p"])
            total_s3_op_commits += r1["n_op_commits"] + r2["n_op_commits"]
            total_s3_op_zero_lit += r1["n_op_zero_lit"] + r2["n_op_zero_lit"]
            if r1["y_kmut"] is not None and r2["y_kmut"] is not None:
                if _is_top1(r1["y_kmut"], cand_M, 0) and _is_top1(r2["y_kmut"], cand_M, 1):
                    kmut_joint_hits += 1

            # Arm 2: Optimal Rotated DOFMatched_Commuting_Abelian (Q_rot SO(2)^{32} Q_rot^T)
            r1 = _run_raw_stream_arm(
                x_e, stream_fwd, last_fw0, fitted_ab_rot, op_ids,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=True, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            r2 = _run_raw_stream_arm(
                x_e, stream_swp, last_fw0, fitted_ab_rot, op_ids,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=True, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            _record("dof_matched_commuting_abelian", r1, r2)
            max_gap_p = max(max_gap_p, r1["gap_p"], r2["gap_p"])

            # Arm 3: d433_SU2_Tiled_Ansatz on Haar SO(64) (D1)
            r1 = _run_raw_stream_arm(
                x_e, stream_fwd, last_fw0, fitted_su2_tiled, op_ids,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            r2 = _run_raw_stream_arm(
                x_e, stream_swp, last_fw0, fitted_su2_tiled, op_ids,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            _record("d433_su2_tiled_ansatz", r1, r2)
            max_gap_p = max(max_gap_p, r1["gap_p"], r2["gap_p"])

            # Arm 4: S3_RawUngated_NoFillerSnap (D2: identical bank routing, NO R_bg = I filler snap!)
            r1 = _run_raw_stream_arm(
                x_e, stream_fwd, last_fw0, fitted_raw_all, disc["discovered_operators"],
                b_cfg=cfg_fact, snap_fillers=False, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            r2 = _run_raw_stream_arm(
                x_e, stream_swp, last_fw0, fitted_raw_all, disc["discovered_operators"],
                b_cfg=cfg_fact, snap_fillers=False, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            _record("s3_raw_ungated_no_filler_snap", r1, r2)
            max_gap_p = max(max_gap_p, r1["gap_p"], r2["gap_p"])

            # Arm 5: Unfac_OWG (D3: single M = 24 bank WITH ORACLE write gate!)
            r1 = _run_raw_stream_arm(
                x_e, stream_fwd, last_fw0, fitted_o64_gated, op_ids,
                b_cfg=cfg_unfac, snap_fillers=True, is_abelian=False, gate_write_only=True,
                override_mask=mask_fwd, trial_seed=pair_seed,
            )
            r2 = _run_raw_stream_arm(
                x_e, stream_swp, last_fw0, fitted_o64_gated, op_ids,
                b_cfg=cfg_unfac, snap_fillers=True, is_abelian=False, gate_write_only=True,
                override_mask=mask_swp, trial_seed=pair_seed,
            )
            _record("unfac_owg", r1, r2)
            max_gap_p = max(max_gap_p, r1["gap_p"], r2["gap_p"])

        den = float(n_pairs)
        kmut_comp_acc_by_depth.append(float(kmut_joint_hits) / den)
        row_d: dict[str, Any] = {
            "depth": int(L),
            "stream_len": int(L * (1 + f_per_op)),
            "filler_fraction": round(float(f_per_op) / float(1 + f_per_op), 4),
            "n_minimal_pairs": int(n_pairs),
            "kmut_comp_acc": round(float(kmut_joint_hits) / den, 6),
        }
        for nm in arm_names:
            st = acc[nm]
            row_d[nm] = {
                "comp_acc": round(float(st["comp_joint"]) / den, 6),
                "comp_single_acc": round(float(st["comp_single"]) / (2.0 * den), 6),
                "qin_filler_acc": round(float(st["qin_top1"]) / den, 6),
                "dual_task_joint": round(float(st["dual_joint"]) / den, 6),
            }
        per_depth[f"L_{L}"] = row_d

    mean_comp: dict[str, float] = {}
    mean_dual: dict[str, float] = {}
    mean_qin: dict[str, float] = {}
    for nm in arm_names:
        mean_comp[nm] = round(float(np.mean([per_depth[f"L_{int(dep)}"][nm]["comp_acc"] for dep in cfg.s31_depths])), 6)
        mean_qin[nm] = round(float(np.mean([per_depth[f"L_{int(dep)}"][nm]["qin_filler_acc"] for dep in cfg.s31_depths])), 6)
        mean_dual[nm] = round(float(np.mean([per_depth[f"L_{int(dep)}"][nm]["dual_task_joint"] for dep in cfg.s31_depths])), 6)

    kmut_mean_comp = round(float(np.mean(kmut_comp_acc_by_depth)), 6)
    kmut_drop = round(float(mean_comp["s3_self_discovered_o64"]) - kmut_mean_comp, 6)

    return {
        "eval_split": "test" if is_fresh else "validation",
        "discovered_op_f1": round(op_f1, 6),
        "discovered_filler_f1": round(filler_f1, 6),
        "discovery_threshold": round(float(disc["threshold_used"]), 6),
        "n_discovered_ops": int(len(disc["discovered_operators"])),
        "n_true_ops": int(len(op_ids)),
        "single_hop_test_cos": {k: round(float(np.mean(v)), 6) for k, v in cos_1hop.items()},
        "mean_multidepth_comp_acc": mean_comp,
        "mean_multidepth_qin_acc": mean_qin,
        "mean_multidepth_dual_task_joint": mean_dual,
        "kmut_non_bypass_comp_acc": kmut_mean_comp,
        "kmut_non_bypass_drop": kmut_drop,
        "per_depth": per_depth,
        "invariants": {
            "discovered_filler_f1": round(filler_f1, 6),
            "discovered_op_f1": round(op_f1, 6),
            "o64_max_orth_err": float(f"{s3_alg['max_orth_err']:.3e}"),
            "abelian_max_commutator_fro": float(f"{ab_alg['max_commutator_fro']:.3e}"),
            "o64_min_commutator_fro": round(float(s3_alg["min_commutator_fro"]), 6),
            "max_noether_norm_err": float(f"{max_noether_err:.3e}"),
            "outer_slot_filler_drift_max": float(max_outer_drift),
            "op_commit_zero_lit_rate": round(float(total_s3_op_zero_lit) / float(max(total_s3_op_commits, 1)), 6),
            "kmut_non_bypass_drop": float(kmut_drop),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S3-2 (`Probe B`): ZERO-ORACLE Curvature-Gated Dual-Task `Fact + Q_in` (Lag 16, 64, 128)
# ---------------------------------------------------------------------------
def eval_s32_probe_b_zero_oracle_curvature_gated(seed: int, cfg: D434Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S3-2` (`Probe B` — NO TEACHER'S BELL!):
      - Structural binding cues (`assigned, denoted, labeled, mapped`) carry non-Abelian `SO(64)`
        state-transforming operators discovered purely from an unlabeled warmup stream via
        `discover_gauge_operators_from_stream`; distractors carry identity action `R*_bg = I_64`.
      - At test time, every episode is a RAW FLAT TOKEN STREAM `[e_0, rel_0, v_0, ..., d_0, ..., d_{L-1}]`
        processed token-by-token by `process_raw_fact_distractor_stream` with ZERO external
        `commit_broadcast` label for `S3_CurvatureGated_12_12`!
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
        _require(w_req in w2i, f"Missing required Probe B binding word: {w_req}")
    bind_ids = [int(w2i[w]) for w in bind_words]
    bind_set = set(bind_ids)

    flat_toks_raw = np.concatenate([a for a in eval_arts if len(a) >= 4])
    # Identity-action filler distractor stream (excluding the 4 curved binding operators)
    flat_toks = np.array([int(w) for w in flat_toks_raw.tolist() if int(w) not in bind_set], dtype=np.int64)
    content_pool = sorted({int(w) for w in flat_toks.tolist() if 150 <= int(w) < V_in})
    _require(len(content_pool) >= 120, f"Too few content words in chunk {chunk_idx} for Probe B")

    rng = _make_rng(seed, 2, 1)
    n_tr = int(cfg.s32_trials_per_lag)
    lags = tuple(int(x) for x in cfg.s32_lags)
    n_cands = int(cfg.s32_n_cands)
    n_facts = int(cfg.s32_facts_per_episode)
    freq_thresh = int(cfg.s32_freq_heuristic_thresh)

    # Unsupervised warmup discovery of curved binding cue tokens vs identity filler tokens
    rng_warm = _make_rng(seed, 2, 2)
    world_bind_ops: dict[int, np.ndarray] = {bid: make_haar_so_d(d, rng_warm) for bid in bind_ids}
    n_fill_warm = min(int(cfg.s32_n_filler_vocab), len(content_pool))
    fill_warm_ids = [content_pool[int(i)] for i in rng_warm.choice(len(content_pool), size=n_fill_warm, replace=False)]
    X_warm_base = row_l2_normalize(U_out[np.asarray(ear["probe_c_entity_pool"][:200], dtype=np.int64)])
    sigma_w = float(cfg.s32_warmup_obs_noise)

    warm_stream: list[tuple[int, np.ndarray, np.ndarray]] = []
    for bid in bind_ids:
        n_op = int(cfg.s32_op_warmup_trans)
        sel = rng_warm.choice(len(X_warm_base), size=n_op, replace=False)
        Xp = X_warm_base[sel]
        Yc = Xp @ world_bind_ops[bid].T
        for i in range(n_op):
            warm_stream.append((bid, Xp[i], _add_sphere_noise(Yc[i], sigma_w, rng_warm)))
    for fid in fill_warm_ids:
        n_ft = int(cfg.s32_filler_warmup_trans)
        sel = rng_warm.choice(len(X_warm_base), size=n_ft, replace=False)
        Xp = X_warm_base[sel]
        for i in range(n_ft):
            warm_stream.append((fid, Xp[i], _add_sphere_noise(Xp[i], sigma_w, rng_warm)))

    vocab_warm = bind_ids + fill_warm_ids
    vocab_warm_shuf = [vocab_warm[int(i)] for i in rng_warm.permutation(len(vocab_warm))]
    warm_shuf = [warm_stream[int(i)] for i in rng_warm.permutation(len(warm_stream))]
    disc_b = discover_gauge_operators_from_stream(
        warm_shuf, vocab_warm_shuf, dim=d, min_disp_floor=float(cfg.s32_min_disp_floor),
    )
    bind_op_f1 = _binary_f1(set(disc_b["discovered_operators"]), bind_set)
    bind_filler_f1 = _binary_f1(set(disc_b["discovered_fillers"]), set(fill_warm_ids))

    perm_c = rng.permutation(len(content_pool))
    cand_words = [content_pool[int(i)] for i in perm_c[:n_cands]]
    cand_set = set(cand_words)
    ent_pool = [w for w in content_pool if w not in cand_set]
    cand_W = row_l2_normalize(W_in[np.asarray(cand_words, dtype=np.int64)])

    M_fast = int(cfg.s32_fast_registers)
    M_outer = int(cfg.s32_outer_registers)
    M_tot = M_fast + M_outer

    cfg_fact = S3BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s32_n_steps))
    cfg_s0b = S3BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=0, n_steps=int(cfg.s32_n_steps))
    cfg_unf = S3BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s32_n_steps))

    arm_order = (
        "s3_curvature_gated_12_12",
        "s1_unfac_m24_no_gate",
        "unfac_m24_oracle_write_gate",
        "s0b_m12_no_gate",
        "s2_endog_freq_heuristic",
        "query_cond_bigram_cache",
    )

    per_lag: dict[str, Any] = {}
    max_outer_drift_clean = 0.0
    total_init_zero_lit = 0
    total_init_facts = 0
    max_gap_p = 0.0

    def _score_y(y_vec: np.ndarray, target_idx: int, pool_W: np.ndarray) -> tuple[float, float]:
        yn = float(np.linalg.norm(y_vec))
        sc = pool_W @ y_vec
        rk = int(np.sum(sc > float(sc[target_idx]) + 1e-12))
        t1 = 1.0 if (rk == 0 and yn > 1e-9) else 0.0
        mrr = (1.0 / float(rk + 1)) if yn > 1e-9 else (1.0 / float(len(pool_W)))
        return t1, mrr

    for lag in lags:
        acc: dict[str, dict[str, float]] = {
            nm: {
                "fact_t1": 0.0,
                "fact_mrr": 0.0,
                "qin_t1": 0.0,
                "qin_cos": 0.0,
                "dual_joint": 0.0,
                "fast_full": 0.0,
                "outer_writes": 0.0,
                "max_drift": 0.0,
            }
            for nm in arm_order
        }
        rng_q_map = {nm: _make_rng(seed, 20 + idx, lag) for idx, nm in enumerate(arm_order)}

        for ti in range(n_tr):
            start_pos = int(rng.integers(0, max(1, len(flat_toks) - lag - 4)))
            span = [int(w) for w in flat_toks[start_pos : start_pos + lag].tolist() if int(w) < V_in]
            _require(len(span) >= 4, f"Too short distractor span in Probe B seed={seed}, lag={lag}, ti={ti}")
            span_set = set(span)
            avail_v = [idx for idx, cw in enumerate(cand_words) if cw not in span_set]
            v_indices = [avail_v[int(k)] for k in rng.choice(len(avail_v), size=n_facts, replace=False)]
            v_words = [cand_words[idx] for idx in v_indices]
            v_set = set(v_words)
            avail_e = [w for w in ent_pool if w not in span_set and w not in v_set]
            e_words = [avail_e[int(k)] for k in rng.choice(len(avail_e), size=n_facts, replace=False)]
            q_slot = int(rng.integers(0, n_facts))
            e_query = e_words[q_slot]
            v_idx = v_indices[q_slot]

            last_w0, last_w1 = span[-2], span[-1]
            other_cands = [cw for cw in cand_words if cw != last_w1][: n_cands - 1]
            qin_cands_W = row_l2_normalize(
                np.vstack([W_in[last_w1 : last_w1 + 1], W_in[np.asarray(other_cands, dtype=np.int64)]])
            )

            # Construct ONE RAW FLAT TOKEN STREAM: [e_0, rel_0, v_0, ..., e_3, rel_3, v_3] + distractor_span
            raw_stream: list[int] = []
            oracle_op_mask: list[bool] = []
            for fj in range(n_facts):
                rel_tok = bind_ids[fj % len(bind_ids)]
                raw_stream.extend([e_words[fj], rel_tok, v_words[fj]])
                oracle_op_mask.extend([False, True, False])
            raw_stream.extend(span)
            oracle_op_mask.extend([False] * len(span))

            trial_seed = seed * 10000 + lag * 100 + ti

            def _run_osc(
                nm: str,
                bcfg: S3BodyConfig,
                *,
                attach_wire: bool,
                gate_write_only: bool = False,
                freq_h: int = -1,
                use_oracle_mask: bool = False,
                track_clean_drift: bool = False,
                count_init_zl: bool = False,
            ) -> None:
                nonlocal max_outer_drift_clean, total_init_zero_lit, total_init_facts, max_gap_p
                wire_use = (
                    MetriplecticGaugeWireS3(
                        d, disc_b["R_gated_op_map"],
                        discovered_operator_ids=disc_b["discovered_operators"],
                        snap_fillers_to_identity=True,
                    )
                    if attach_wire
                    else None
                )
                b = LivingMindS3Body(bcfg, seed=trial_seed, metric_pullback=pullback_u, wire=wire_use)
                st_f = b.process_raw_fact_distractor_stream(
                    raw_stream, U_out, W_in,
                    gate_write_only=gate_write_only,
                    freq_heuristic_thresh=freq_h,
                    override_op_mask=(oracle_op_mask if use_oracle_mask else None),
                )
                if count_init_zl:
                    total_init_facts += int(st_f["n_fact_writes"])
                    total_init_zero_lit += int(st_f["n_fact_zero_lit"])
                drift = float(st_f["max_outer_filler_drift"])
                if track_clean_drift and drift > max_outer_drift_clean:
                    max_outer_drift_clean = drift

                rq = rng_q_map[nm]
                rec_f = b.query_recall(U_out[e_query], rng_use=rq)
                ft1, fmrr = _score_y(rec_f["y_out"], v_idx, cand_W)
                rec_q = b.query_recall(U_out[last_w0], rng_use=rq)
                qcos = float(np.dot(rec_q["y_out"], _unit_vec(W_in[last_w1])))
                qt1, _ = _score_y(rec_q["y_out"], 0, qin_cands_W)

                if b.max_gap_residual_power > max_gap_p:
                    max_gap_p = float(b.max_gap_residual_power)
                st = acc[nm]
                st["fact_t1"] += ft1
                st["fact_mrr"] += fmrr
                st["qin_t1"] += qt1
                st["qin_cos"] += qcos
                st["dual_joint"] += 0.5 * ft1 + 0.5 * qt1
                st["fast_full"] += float(int(b.n_in_use_fast() >= b.M_fast))
                st["outer_writes"] += float(b.commit_writes)
                if drift > st["max_drift"]:
                    st["max_drift"] = drift

            # Arm 1: ZERO-ORACLE S3_CurvatureGated_12_12 (NO oracle_op_mask!)
            _run_osc(
                "s3_curvature_gated_12_12", cfg_fact,
                attach_wire=True, gate_write_only=False, freq_h=-1, use_oracle_mask=False,
                track_clean_drift=True, count_init_zl=True,
            )
            # Arm 2: S1_UnfacM24_NoGate (single M = 24 bank, NO gate; parses facts via oracle_op_mask but writes ALL to single bank!)
            _run_osc(
                "s1_unfac_m24_no_gate", cfg_unf,
                attach_wire=False, gate_write_only=False, freq_h=-1, use_oracle_mask=True, count_init_zl=True,
            )
            # Arm 3: UnfacM24_OracleWriteGate (D4: single M = 24 bank WITH ORACLE write gate!)
            _run_osc(
                "unfac_m24_oracle_write_gate", cfg_unf,
                attach_wire=False, gate_write_only=True, freq_h=-1, use_oracle_mask=True, count_init_zl=True,
            )
            # Arm 4: S0B_M12_NoGate (D5: single M = 12 bank, NO gate!)
            _run_osc(
                "s0b_m12_no_gate", cfg_s0b,
                attach_wire=False, gate_write_only=False, freq_h=-1, use_oracle_mask=True, count_init_zl=True,
            )
            # Arm 5: S2_EndogFreqHeuristic (D6: factored 12+12 using naive frequency heuristic w0 >= 2500!)
            _run_osc(
                "s2_endog_freq_heuristic", cfg_fact,
                attach_wire=False, gate_write_only=False, freq_h=freq_thresh, use_oracle_mask=True,
            )

            # Arm 6: Query-Conditioned Unbounded Symbolic Bigram Cache Ceiling
            bi_all: dict[int, dict[int, float]] = {}
            valid_pairs = [(span[j], span[j + 1]) for j in range(len(span) - 1)]
            for u_t, v_t in list(zip(e_words, v_words)) + valid_pairs:
                row_b = bi_all.setdefault(u_t, {})
                for kb in row_b:
                    row_b[kb] *= 0.98
                row_b[v_t] = row_b.get(v_t, 0.0) + 1.0

            def _score_bi(q_w: int, cand_list: list[int], tgt_idx: int) -> tuple[float, float]:
                row_b = bi_all.get(q_w, {})
                tot_b = sum(row_b.values())
                sc_b = np.array([row_b.get(cw, 0.0) / max(tot_b, 1e-12) for cw in cand_list], dtype=np.float64)
                rk_b = int(np.sum(sc_b > float(sc_b[tgt_idx]) + 1e-12))
                return (1.0 if (rk_b == 0 and tot_b > 0.0) else 0.0), (1.0 / float(rk_b + 1))

            b_ft1, b_fmrr = _score_bi(e_query, cand_words, v_idx)
            b_qt1, _ = _score_bi(last_w0, [last_w1] + other_cands, 0)
            sb = acc["query_cond_bigram_cache"]
            sb["fact_t1"] += b_ft1
            sb["fact_mrr"] += b_fmrr
            sb["qin_t1"] += b_qt1
            sb["dual_joint"] += 0.5 * b_ft1 + 0.5 * b_qt1

        den = float(n_tr)
        lag_row: dict[str, Any] = {"lag": int(lag), "n_trials": int(n_tr)}
        for nm in arm_order:
            st = acc[nm]
            lag_row[nm] = {
                "fact_top1": round(st["fact_t1"] / den, 6),
                "fact_mrr": round(st["fact_mrr"] / den, 6),
                "qin_top1_48": round(st["qin_t1"] / den, 6),
                "qin_cos": round(st["qin_cos"] / den, 6),
                "dual_joint_mean": round(st["dual_joint"] / den, 6),
                "pct_fast_bank_full": round(100.0 * st["fast_full"] / den, 2),
                "outer_writes_mean": round(st["outer_writes"] / den, 3),
                "max_outer_drift": round(st["max_drift"], 6),
            }
        per_lag[f"lag_{lag}"] = lag_row

    init_zero_lit_rate = float(total_init_zero_lit) / float(max(total_init_facts, 1))
    return {
        "eval_split": "test" if is_fresh else "validation",
        "chunk_idx": int(chunk_idx),
        "discovered_binding_op_f1": round(bind_op_f1, 6),
        "discovered_filler_f1": round(bind_filler_f1, 6),
        "discovery_threshold": round(float(disc_b["threshold_used"]), 6),
        "m_fast": int(M_fast),
        "m_outer": int(M_outer),
        "per_lag": per_lag,
        "invariants": {
            "discovered_binding_op_f1": round(bind_op_f1, 6),
            "outer_slot_filler_drift_max": float(max_outer_drift_clean),
            "initial_encoding_zero_lit_rate": round(init_zero_lit_rate, 6),
            "s0b_nogate_lag128_pct_fast_bank_full": float(per_lag["lag_128"]["s0b_m12_no_gate"]["pct_fast_bank_full"]),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S3-3: Live Space (+) Gauge Metriplectic Co-Evolution + Verifier-Free Equivariance Trust tau_s
# ---------------------------------------------------------------------------
def _build_s4_group_action() -> tuple[list[tuple[int, ...]], np.ndarray]:
    """Exact non-Abelian symmetric group `S_4` (`24` states, `4` non-Abelian generators)."""
    elems = list(itertools.permutations(range(4)))
    idx_map = {e: i for i, e in enumerate(elems)}

    def _compose(p: tuple[int, ...], q: tuple[int, ...]) -> tuple[int, ...]:
        return tuple(p[q[i]] for i in range(4))

    gens = [
        (1, 0, 2, 3),  # swap (0 1)
        (0, 2, 1, 3),  # swap (1 2)
        (0, 1, 3, 2),  # swap (2 3)
        (1, 2, 3, 0),  # 4-cycle (0 1 2 3)
    ]
    n_st = len(elems)
    cayley = np.zeros((len(gens), n_st), dtype=np.int64)
    for gi, g in enumerate(gens):
        for si, st in enumerate(elems):
            cayley[gi, si] = idx_map[_compose(g, st)]
    return elems, cayley


def eval_s33_metriplectic_coevolution_and_equivariance(seed: int, cfg: D434Config) -> dict[str, Any]:
    """
    Rung `S3-3`:
      - **Part A (Training Wheel #2 — Module 26 Live Co-Evolution + Chiral Crystal + `D7`):**
        Integrates the exact coupled Space (+) Gauge metriplectic ODE under nontrivial shared skew
        transport `A != 0`, verifies monotone ascent (`min_delta_C_uni >= -1e-9`), exact
        Jacobi-Noether cancellation (`< 1e-12`), spontaneous chiral `su(2)_{L/R}` emergence
        (`|chi| > 0.9999`), AND proves the crystallized `su(2)` generators lifted to `SO(64)` beat
        commuting Cartan `so(2) (+) so(2)` generators on `AB != BA` order separation inside live
        zero-`argmax` `C0` oscillators (`D7`)!
      - **Part B (Training Wheel #3 — Verifier-Free Multi-Sector Equivariance Precision `tau_s`):**
        `K = 3` shuffled parallel sectors (`0%`, `30%`, `70%` corruption) observed from ONE
        single-pass anonymous `S_4` transition stream (ZERO ground-truth labels, ZERO extra queries!).
        Endogenous `tau_s` + equivariance filtering drives continuous multi-sector superposition into
        live zero-`argmax` `C0` oscillators across 4-hop held-out trajectories (`S3-3` Primary Holm vs
        `S3_UniformUnweighted_LiveC0`, `D8` vs `S3_RandomSectorPick`, plus `tau_clean - tau_heavy > 0`!).
    """
    _validate_seed(seed)
    rng_a = _make_rng(seed, 3, 1)
    D = 64

    # --- Part A: Module 26 Live Space (+) Gauge Metriplectic Co-Evolution ---
    n_nodes = int(cfg.s33_m26_n_nodes)
    M_k = row_l2_normalize(rng_a.standard_normal((n_nodes, 4)))
    K_sp = (M_k @ M_k.T) / float(n_nodes)
    z_init = row_l2_normalize(rng_a.standard_normal((n_nodes, 4)))
    Om_init = np.zeros((3, 4, 4), dtype=np.float64)
    for a in range(3):
        G = rng_a.standard_normal((4, 4))
        sk = 0.5 * (G - G.T)
        Om_init[a] = sk * (2.0 / math.sqrt(_frob_sq(sk)))
    A_raw = rng_a.standard_normal((4, 4))
    A_skew = 0.5 * (A_raw - A_raw.T)
    A_skew = A_skew * (1.5 / math.sqrt(max(_frob_sq(A_skew), 1e-12)))

    chi_init = chirality_index_so4(Om_init)
    m26 = solve_unified_metriplectic_ascent(
        K_sp, z_init, Om_init,
        lam=float(cfg.s33_m26_lam), p=float(cfg.s33_m26_p), eta=1.0,
        A_transport=A_skew, dt=float(cfg.s33_m26_dt), n_steps=int(cfg.s33_m26_n_steps),
    )
    Om_final = m26["Om_final"]
    chi_final = chirality_index_so4(Om_final)
    abs_chi_final = abs(chi_final)

    # D7: Crystallized non-Abelian su(2) vs Commuting Cartan so(2) (+) so(2) in Live Zero-Argmax C0!
    block_angles = rng_a.uniform(0.35, 1.35, size=D // 4)
    R_cryst = [lift_so4_generator_to_so_d(Om_final[a], block_angles) for a in range(3)]
    # Commuting maximal Cartan generators J_12 & J_34 in so(2) (+) so(2) subset so(4)
    J12 = np.array([[0, -1, 0, 0], [1, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, 0]], dtype=np.float64)
    J34 = np.array([[0, 0, 0, 0], [0, 0, 0, 0], [0, 0, 0, -1], [0, 0, 1, 0]], dtype=np.float64)
    cartan_raw = [
        math.sqrt(2.0) * (math.cos(0.3) * J12 + math.sin(0.3) * J34),
        math.sqrt(2.0) * (math.cos(1.1) * J12 + math.sin(1.1) * J34),
        math.sqrt(2.0) * (math.cos(2.0) * J12 + math.sin(2.0) * J34),
    ]
    R_cartan = [lift_so4_generator_to_so_d(C4, block_angles) for C4 in cartan_raw]
    cartan_max_comm = max(
        float(np.linalg.norm(R_cartan[i] @ R_cartan[j] - R_cartan[j] @ R_cartan[i], ord="fro"))
        for i in range(3) for j in range(i + 1, 3)
    )
    cryst_min_comm = min(
        float(np.linalg.norm(R_cryst[i] @ R_cryst[j] - R_cryst[j] @ R_cryst[i], ord="fro"))
        for i in range(3) for j in range(i + 1, 3)
    )

    n_d7 = int(cfg.s33_d7_n_pairs)
    rng_d7 = _make_rng(seed, 3, 2)
    cryst_joint_hits = 0
    cartan_joint_hits = 0
    cryst_kmut_hits = 0
    max_gap_p = 0.0

    for pi in range(n_d7):
        x_e = _unit_vec(rng_d7.standard_normal(D))
        u_fwd = _unit_vec(rng_d7.standard_normal(D))
        u_swp = _unit_vec(rng_d7.standard_normal(D))
        a_i, b_i = [int(k) for k in rng_d7.choice(3, size=2, replace=False)]

        # 6 ordered 2-op product candidates under crystallized su(2)
        cands_cryst = [
            _unit_vec(R_cryst[j] @ (R_cryst[i] @ x_e))
            for i in range(3) for j in range(3) if i != j
        ]
        pair_order = [(i, j) for i in range(3) for j in range(3) if i != j]
        idx_fwd = pair_order.index((a_i, b_i))
        idx_swp = pair_order.index((b_i, a_i))
        C_cryst = np.vstack(cands_cryst)

        cands_cartan = [
            _unit_vec(R_cartan[j] @ (R_cartan[i] @ x_e))
            for i in range(3) for j in range(3) if i != j
        ]
        C_cartan = np.vstack(cands_cartan)

        def _eval_pair_live_c0(R_list: list[np.ndarray], C_mat: np.ndarray, pseed: int, do_kmut: bool) -> tuple[bool, bool, float]:
            b = LivingMindS3Body(S3BodyConfig(dim=D, n_fast_registers=16, n_outer_registers=0), seed=pseed)
            rq = _make_rng(pseed, 33, 1)
            y_f = _unit_vec(R_list[b_i] @ (R_list[a_i] @ x_e))
            y_s = _unit_vec(R_list[a_i] @ (R_list[b_i] @ x_e))
            b.present_and_learn(u_fwd, y_f, rng_use=rq)
            b.present_and_learn(u_swp, y_s, rng_use=rq)
            rf = b.query_recall(u_fwd, rng_use=rq)["y_out"]
            rs = b.query_recall(u_swp, rng_use=rq)["y_out"]
            sc_f = C_mat @ rf
            sc_s = C_mat @ rs
            # Strict tie-free AB != BA order separation: target MUST uniquely beat every rival (including swapped order!)
            ok_f = float(np.linalg.norm(rf)) > 1e-9 and int(np.sum(sc_f >= float(sc_f[idx_fwd]) - 1e-9)) == 1
            ok_s = float(np.linalg.norm(rs)) > 1e-9 and int(np.sum(sc_s >= float(sc_s[idx_swp]) - 1e-9)) == 1
            km_ok = False
            if do_kmut:
                bm = LivingMindS3Body.from_bytes(b.to_bytes())
                act = np.nonzero(bm.in_use_mask())[0]
                if len(act) >= 2:
                    bm.K[act] = bm.K[np.roll(act, 1)].copy()
                rfm = bm.query_recall(u_fwd, rng_use=_make_rng(pseed, 33, 9))["y_out"]
                rsm = bm.query_recall(u_swp, rng_use=_make_rng(pseed, 33, 9))["y_out"]
                scf = C_mat @ rfm
                scs = C_mat @ rsm
                km_f = float(np.linalg.norm(rfm)) > 1e-9 and int(np.sum(scf >= float(scf[idx_fwd]) - 1e-9)) == 1
                km_s = float(np.linalg.norm(rsm)) > 1e-9 and int(np.sum(scs >= float(scs[idx_swp]) - 1e-9)) == 1
                km_ok = km_f and km_s
            return (ok_f and ok_s), km_ok, float(b.max_gap_residual_power)

        pseed = seed * 1000 + pi
        ok_cr, km_cr, gp1 = _eval_pair_live_c0(R_cryst, C_cryst, pseed, True)
        ok_ca, _, gp2 = _eval_pair_live_c0(R_cartan, C_cartan, pseed, False)
        cryst_joint_hits += int(ok_cr)
        cryst_kmut_hits += int(km_cr)
        cartan_joint_hits += int(ok_ca)
        max_gap_p = max(max_gap_p, gp1, gp2)

    d7_cryst_acc = round(float(cryst_joint_hits) / float(n_d7), 6)
    d7_cartan_acc = round(float(cartan_joint_hits) / float(n_d7), 6)
    d7_kmut_acc = round(float(cryst_kmut_hits) / float(n_d7), 6)

    # --- Part B: Training Wheel #3 — Verifier-Free Multi-Sector Equivariance Trust tau_s ---
    rng_b = _make_rng(seed, 3, 10)
    _, cayley = _build_s4_group_action()
    n_ops, n_states = int(cayley.shape[0]), int(cayley.shape[1])
    # Haar-random orthonormal state manifold E in R^{24 x 64}
    E_states = make_haar_so_d(D, rng_b)[:n_states]  # (24, 64), exact orthonormal rows

    K_sec = int(cfg.s33_eq_n_sectors)
    corrupt_rates_base = list(cfg.s33_eq_corrupt_rates)
    # Shuffle sector roles per seed so sector IDs carry ZERO ground-truth leakage!
    role_perm = [int(x) for x in rng_b.permutation(K_sec)]
    sector_corrupt_rate = [corrupt_rates_base[role_perm[s]] for s in range(K_sec)]
    clean_sec_idx = sector_corrupt_rate.index(0.0)
    mod_sec_idx = sector_corrupt_rate.index(0.30)
    heavy_sec_idx = sector_corrupt_rate.index(0.70)

    # Generate ONE single-pass anonymous transition stream (ZERO ground-truth verifier, ZERO extra queries!)
    # State-dependent non-deterministic / non-bijective misconception corruption:
    #   - Clean sector: 0% corruption
    #   - Moderate sector: 37.5% of (op, src) pairs corrupted at 80% systematic wrong-op/hub rate -> 30.0% effective corruption
    #   - Heavy sector: 87.5% of (op, src) pairs corrupted at 80% systematic wrong-op/hub rate -> 70.0% effective corruption
    n_obs_sec = int(cfg.s33_eq_obs_per_sector)
    all_op_src = [(o, st) for o in range(n_ops) for st in range(n_states)]
    pair_order = [all_op_src[int(i)] for i in rng_b.permutation(len(all_op_src))]
    bad_mod_set = set(pair_order[: int(round(0.375 * len(pair_order)))])
    bad_heavy_set = set(pair_order[: int(round(0.875 * len(pair_order)))])
    hub_st = int(rng_b.integers(0, n_states))

    all_transitions: list[tuple[int, int, int, int]] = []
    for s in range(K_sec):
        cr = float(sector_corrupt_rate[s])
        bad_set = set() if cr == 0.0 else (bad_mod_set if cr <= 0.35 else bad_heavy_set)
        pairs_flat = [(op_i, st_i) for _rep in range(max(1, n_obs_sec // (n_ops * n_states))) for op_i in range(n_ops) for st_i in range(n_states)]
        if len(pairs_flat) < n_obs_sec:
            extra = n_obs_sec - len(pairs_flat)
            for _ in range(extra):
                pairs_flat.append((int(rng_b.integers(0, n_ops)), int(rng_b.integers(0, n_states))))
        pairs_flat = pairs_flat[:n_obs_sec]
        for op_i, src_i in pairs_flat:
            dst_true = int(cayley[op_i, src_i])
            if (op_i, src_i) in bad_set and float(rng_b.random()) < 0.80:
                dst_obs = int(cayley[(op_i + 1) % n_ops, src_i])
                if dst_obs == dst_true:
                    dst_obs = hub_st
            else:
                dst_obs = dst_true
            all_transitions.append((s, op_i, src_i, dst_obs))

    # 100% VERIFIER-FREE endogenous equivariance precision & consistency filtering!
    eq_est = estimate_algebraic_equivariance_precision(
        all_transitions,
        n_sectors=K_sec,
        prior_strength=float(cfg.s33_eq_prior_strength),
        power=float(cfg.s33_eq_power),
        min_tau=float(cfg.s33_eq_min_tau),
    )
    taus = eq_est["sector_taus"]
    eq_filt = filter_transitions_by_equivariance(all_transitions, min_pair_support=2, majority_thresh=0.5)
    keep_idx_set = set(eq_filt["consistent_indices"]) | set(eq_filt["singleton_indices"])

    # Fit per-sector O(64) operators (filtered for S3_EquivarianceWeighted; unfiltered for Uniform & Random)
    def _fit_sector_ops(use_filtered: bool) -> list[list[np.ndarray]]:
        mats: list[list[np.ndarray]] = []
        for s in range(K_sec):
            sec_ops: list[np.ndarray] = []
            for op_i in range(n_ops):
                srcs: list[int] = []
                dsts: list[int] = []
                for idx_t, (ts, to, tsrc, tdst) in enumerate(all_transitions):
                    if ts == s and to == op_i:
                        if (not use_filtered) or (idx_t in keep_idx_set):
                            srcs.append(tsrc)
                            dsts.append(tdst)
                if len(srcs) > 0:
                    Xp = E_states[np.asarray(srcs, dtype=np.int64)]
                    Yn = E_states[np.asarray(dsts, dtype=np.int64)]
                    sec_ops.append(fit_general_o_d_polar_procrustes(Xp, Yn))
                else:
                    sec_ops.append(np.eye(D, dtype=np.float64))
            mats.append(sec_ops)
        return mats

    ops_filt = _fit_sector_ops(use_filtered=True)
    ops_unfilt = _fit_sector_ops(use_filtered=False)

    # Plant all 24 state attractors into live zero-argmax C0 oscillator bank
    b_eq = LivingMindS3Body(S3BodyConfig(dim=D, n_fast_registers=int(cfg.s33_eq_n_registers), n_outer_registers=0), seed=seed * 10 + 33)
    rng_eq_tr = _make_rng(seed, 3, 11)
    for _ep in range(2):
        for st_i in rng_eq_tr.permutation(n_states).tolist():
            b_eq.present_and_learn(E_states[st_i], E_states[st_i], rng_use=rng_eq_tr)
    b_eq_bytes = b_eq.to_bytes()

    # Non-bypass K-mutated clone
    b_eq_kmut = LivingMindS3Body.from_bytes(b_eq_bytes)
    act_eq = np.nonzero(b_eq_kmut.in_use_mask())[0]
    if len(act_eq) >= 2:
        b_eq_kmut.K[act_eq] = b_eq_kmut.K[np.roll(act_eq, max(1, len(act_eq) // 3))].copy()

    # Evaluate 32 held-out L_traj=4-step trajectories through LIVE zero-argmax C0!
    n_trajs = int(cfg.s33_eq_n_eval_trajs)
    L_traj = int(cfg.s33_eq_traj_len)
    rng_eval = _make_rng(seed, 3, 12)
    taus_unif = np.full(K_sec, 1.0 / float(K_sec), dtype=np.float64)

    hits_eq = hits_unif = hits_rand = hits_kmut = 0
    b_w = LivingMindS3Body.from_bytes(b_eq_bytes)
    b_u = LivingMindS3Body.from_bytes(b_eq_bytes)
    b_r = LivingMindS3Body.from_bytes(b_eq_bytes)

    def _run_traj(
        b_obj: LivingMindS3Body,
        src0: int,
        op_seq: list[int],
        sec_ops: list[list[np.ndarray]],
        w_taus: np.ndarray,
        rq: np.random.Generator,
    ) -> np.ndarray:
        z_cur = E_states[src0].copy()
        for op_i in op_seq:
            mats_op = [sec_ops[s][op_i] for s in range(K_sec)]
            rec = b_obj.query_multi_sector_equivariance_step(z_cur, mats_op, w_taus, rng_use=rq)
            z_cur = rec["y_out"]
        return z_cur

    def _hit_state(z_v: np.ndarray, tgt_st: int) -> bool:
        if float(np.linalg.norm(z_v)) <= 1e-9:
            return False
        sc = E_states @ z_v
        return int(np.sum(sc > float(sc[tgt_st]) + 1e-12)) == 0

    for ti in range(n_trajs):
        src0 = int(rng_eval.integers(0, n_states))
        op_seq = [int(x) for x in rng_eval.integers(0, n_ops, size=L_traj)]
        tgt = src0
        for op_i in op_seq:
            tgt = int(cayley[op_i, tgt])

        z_w = _run_traj(b_w, src0, op_seq, ops_filt, taus, _make_rng(seed, 31, ti))
        z_u = _run_traj(b_u, src0, op_seq, ops_unfilt, taus_unif, _make_rng(seed, 32, ti))
        pick_s = int(rng_eval.integers(0, K_sec))
        taus_one = np.zeros(K_sec, dtype=np.float64)
        taus_one[pick_s] = 1.0
        z_r = _run_traj(b_r, src0, op_seq, ops_unfilt, taus_one, _make_rng(seed, 33, ti))
        z_km = _run_traj(b_eq_kmut, src0, op_seq, ops_filt, taus, _make_rng(seed, 34, ti))

        hits_eq += int(_hit_state(z_w, tgt))
        hits_unif += int(_hit_state(z_u, tgt))
        hits_rand += int(_hit_state(z_r, tgt))
        hits_kmut += int(_hit_state(z_km, tgt))

    max_gap_p = max(max_gap_p, float(b_w.max_gap_residual_power), float(b_u.max_gap_residual_power), float(b_r.max_gap_residual_power))
    den_t = float(n_trajs)
    acc_eq = round(float(hits_eq) / den_t, 6)
    acc_unif = round(float(hits_unif) / den_t, 6)
    acc_rand = round(float(hits_rand) / den_t, 6)
    acc_kmut = round(float(hits_kmut) / den_t, 6)

    tau_clean = float(taus[clean_sec_idx])
    tau_mod = float(taus[mod_sec_idx])
    tau_heavy = float(taus[heavy_sec_idx])

    return {
        "part_a_m26_coevolution": {
            "monotone_legal": bool(m26["monotone_legal"]),
            "min_delta_C_uni": float(f"{m26['min_delta_C_uni']:.3e}"),
            "C_uni_init": round(float(m26["obs_init"]["C_uni"]), 6),
            "C_uni_final": round(float(m26["obs_final"]["C_uni"]), 6),
            "C_uni_gain": round(float(m26["obs_final"]["C_uni"]) - float(m26["obs_init"]["C_uni"]), 6),
            "jacobi_noether_rate_err": float(f"{m26['jacobi_noether_rate_err']:.3e}"),
            "finite_ham_invariance_err": float(f"{m26['finite_ham_invariance_err']:.3e}"),
            "chi_init": round(chi_init, 6),
            "chi_final": round(chi_final, 8),
            "abs_chi_final": round(abs_chi_final, 8),
            "cryst_min_commutator_fro": round(cryst_min_comm, 6),
            "cartan_max_commutator_fro": float(f"{cartan_max_comm:.3e}"),
            "d7_crystallized_su2_order_sep_acc": d7_cryst_acc,
            "d7_commuting_cartan_order_sep_acc": d7_cartan_acc,
            "d7_kmut_non_bypass_acc": d7_kmut_acc,
        },
        "part_b_equivariance_trust": {
            "sector_role_corrupt_rates": sector_corrupt_rate,
            "tau_clean": round(tau_clean, 6),
            "tau_moderate": round(tau_mod, 6),
            "tau_heavy": round(tau_heavy, 6),
            "tau_clean_minus_tau_heavy": round(tau_clean - tau_heavy, 6),
            "det_clean": round(float(eq_est["sector_det_raw"][clean_sec_idx]), 6),
            "det_heavy": round(float(eq_est["sector_det_raw"][heavy_sec_idx]), 6),
            "bij_clean": round(float(eq_est["sector_bij_raw"][clean_sec_idx]), 6),
            "bij_heavy": round(float(eq_est["sector_bij_raw"][heavy_sec_idx]), 6),
            "n_inconsistent_filtered": int(eq_filt["n_inconsistent"]),
            "n_eval_trajs": int(n_trajs),
            "traj_len": int(L_traj),
            "arms": {
                "s3_equivariance_weighted_live_c0": {"traj_top1": acc_eq},
                "s3_uniform_unweighted_live_c0": {"traj_top1": acc_unif},
                "s3_random_sector_pick_live_c0": {"traj_top1": acc_rand},
                "s3_equiv_kmut_non_bypass": {"traj_top1": acc_kmut},
            },
            "kmut_non_bypass_drop": round(acc_eq - acc_kmut, 6),
        },
        "invariants": {
            "m26_monotone_legal": bool(m26["monotone_legal"]),
            "m26_jacobi_noether_rate_err": float(m26["jacobi_noether_rate_err"]),
            "m26_finite_ham_invariance_err": float(m26["finite_ham_invariance_err"]),
            "m26_abs_chi_final": float(abs_chi_final),
            "cartan_max_commutator_fro": float(cartan_max_comm),
            "tau_clean_minus_tau_heavy": round(tau_clean - tau_heavy, 6),
            "equiv_kmut_drop": round(acc_eq - acc_kmut, 6),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S3-4 (`Probe A` + Tight `M = 64`): Permanent `UnconditionalBgHbar` Cure
# ---------------------------------------------------------------------------
def eval_s34_probe_a_and_tight_m64(seed: int, cfg: D434Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S3-4`:
      - **Part A (`Probe A`, Honest `strict_vs_anchors` MRR, `38,494`-way OOV):**
        Verifies permanent 1-line `UnconditionalBgHbar` (`S3_UncondBgHbar_Sym_LiveC0`) beats
        step-matched `S0_AsymCC_90` (Primary Holm `S3-4`), cures `d433_BlindFixedBgHbar_Sym` (`D9`),
        and beats `Unwhitened_LiveC0` (`D10`) — while keeping `h_bar_max = 0.96` genuinely active!
      - **Part B (Tight `M = 64` Co-Verification):**
        Verifies `S3_UncondBgHbar_Sym` preserves `~0.978` Top-1 (`~0.1` starved rares) and beats
        `S0_AsymCC` (`D11`), proving ZERO trade-off between `Probe A` and Tight `M = 64`!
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
    win = int(cfg.s34_ctx_window)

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

    M_oov = int(cfg.s34_n_oov_per_seed)
    n_needed = n_slots * M_oov
    _require(len(eligible) >= n_needed, f"Too few eligible OOVs ({len(eligible)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s34_partition_seed) + (1 if is_fresh else 0)).permutation(len(eligible))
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
        n_hit_anchor_beats = int(np.sum(hit64 & (rk_vs_bath > 0)))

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
                "n_hit_anchor_beats": n_hit_anchor_beats,
            },
            "oov64": {"top1": round(oov64_top1, 6), "mrr": round(oov64_mrr, 6)},
            "audit": body_obj.audit_stats(),
        }

    # Arm 1: S3_UncondBgHbar_Sym_LiveC0 (UnconditionalBgHbar + W = G^{-1/2} + h_bar_max = 0.96 + mu = 0.90)
    cfg_s3_sym = S3BodyConfig(
        dim=2 * d, n_fast_registers=int(cfg.s34_n_registers), n_outer_registers=0,
        n_steps=int(cfg.s34_n_steps), h_bar_max=float(cfg.s34_h_bar_max), pullback_values=True,
    )
    b_s3_sym = LivingMindS3Body(cfg_s3_sym, seed=seed * 10 + 4, metric_pullback=pullback_pa)
    sym_lat_ms: list[float] = []
    for oi in range(M_oov):
        t0 = time.perf_counter()
        b_s3_sym.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
        sym_lat_ms.append((time.perf_counter() - t0) * 1e3)
    sym_bytes = b_s3_sym.to_bytes()
    b_s3_reborn = LivingMindS3Body.from_bytes(sym_bytes)
    r3_oov_drift = b_s3_sym.max_abs_state_diff(b_s3_reborn)
    _require(r3_oov_drift == 0.0, f"Probe A R3 drift nonzero: {r3_oov_drift}")
    b_s3_sym = b_s3_reborn

    # Arm 2: Step-Matched S0_AsymCC_90 (unmodified d431 LivingMindS0Body)
    b_s0_cc90 = LivingMindS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s34_n_registers), n_steps=int(cfg.s34_n_steps), cc_enabled=True, fam_bar_max=float(cfg.s34_h_bar_max)),
        seed=seed * 10 + 4,
    )
    for oi in range(M_oov):
        b_s0_cc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])
    b_s0_cc90 = LivingMindS0Body.from_bytes(b_s0_cc90.to_bytes())

    # Arm 3: Unmodified d433_BlindFixedBgHbar_Sym_LiveC0 (D9 comparator!)
    b_d433_blind = LegacyD433Body(
        LegacyD433BodyConfig(dim=2 * d, n_fast_registers=int(cfg.s34_n_registers), n_outer_registers=0, n_steps=int(cfg.s34_n_steps), h_bar_max=float(cfg.s34_h_bar_max), pullback_values=True),
        seed=seed * 10 + 4, metric_pullback=pullback_pa,
    )
    for oi in range(M_oov):
        b_d433_blind.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_d433_blind = LegacyD433Body.from_bytes(b_d433_blind.to_bytes())

    # Arm 4: Unwhitened_LiveC0 (D10 comparator!)
    b_s3_unw = LivingMindS3Body(
        S3BodyConfig(dim=2 * d, n_fast_registers=int(cfg.s34_n_registers), n_outer_registers=0, n_steps=int(cfg.s34_n_steps), h_bar_max=float(cfg.s34_h_bar_max), pullback_values=False),
        seed=seed * 10 + 4, metric_pullback=None,
    )
    for oi in range(M_oov):
        b_s3_unw.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_s3_unw = LivingMindS3Body.from_bytes(b_s3_unw.to_bytes())

    # Arm 5: Step-Matched S0_NoCC_90 (transparent diagnostic comparator!)
    b_s0_nocc90 = LivingMindS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s34_n_registers), n_steps=int(cfg.s34_n_steps), cc_enabled=False, fam_bar_max=float(cfg.s34_h_bar_max)),
        seed=seed * 10 + 4,
    )
    for oi in range(M_oov):
        b_s0_nocc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])
    b_s0_nocc90 = LivingMindS0Body.from_bytes(b_s0_nocc90.to_bytes())

    res_s3_sym = _eval_live_c0(b_s3_sym, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_s0_cc90 = _eval_live_c0(b_s0_cc90, Q_sym_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_d433_bl = _eval_live_c0(b_d433_blind, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_s3_unw = _eval_live_c0(b_s3_unw, Q_raw_prod, Z_raw_in, Qr_raw, Ql_raw, S_bath_raw, _make_rng(seed, 4, 30))
    res_s0_nocc90 = _eval_live_c0(b_s0_nocc90, Q_sym_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))

    # Non-bypass K-mutation sanity check
    b_k_mut = LivingMindS3Body.from_bytes(sym_bytes)
    act_ids = np.nonzero(b_k_mut.in_use_mask())[0]
    if len(act_ids) >= 2:
        b_k_mut.K[act_ids] = b_k_mut.K[np.roll(act_ids, max(1, len(act_ids) // 3))].copy()
    res_k_mut = _eval_live_c0(b_k_mut, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    k_mut_diff = abs(float(res_s3_sym["strict_vs_anchors"]["mrr"]) - float(res_k_mut["strict_vs_anchors"]["mrr"]))

    # Honest DirectOracle ceiling on strict_vs_anchors
    S_oov_or = (Qr_sym @ U_sym_true.T) + (Ql_sym @ W_sym_true.T)
    sc_or_t = S_oov_or[ar_q, q_oi]
    rk64_or = np.sum(S_oov_or > sc_or_t[:, None] + 1e-12, axis=1)
    hit64_or = rk64_or == 0
    rk_vs_bath_or = np.sum(S_bath_sym > sc_or_t[:, None] + 1e-12, axis=1)
    oracle_strict_mrr = round(float(np.mean(np.where(hit64_or, 1.0 / (rk_vs_bath_or.astype(np.float64) + 1.0), 0.0))), 6)
    oracle_strict_top1 = round(float(np.mean(hit64_or & (rk_vs_bath_or == 0))), 6)
    oracle_oov64_top1 = round(float(np.mean(hit64_or)), 6)
    oracle_minus_live = round(oracle_strict_mrr - float(res_s3_sym["strict_vs_anchors"]["mrr"]), 6)

    U_post_sha = hashlib.sha256(np.ascontiguousarray(U_out, dtype="<f8").tobytes()).hexdigest()
    W_post_sha = hashlib.sha256(np.ascontiguousarray(W_in, dtype="<f8").tobytes()).hexdigest()
    anchor_drift_exact = 0.0 if (U_orig_sha == U_post_sha and W_orig_sha == W_post_sha) else 1.0
    _require(anchor_drift_exact == 0.0, "Frozen anchor drift detected in Probe A!")

    # --- Part B: Tight M = 64 Hub-Hoarding Co-Verification (D11) ---
    hub_pool = ear["hub_pairs"]
    rare_pool = ear["rare_pairs"]
    nh = int(cfg.s34_tight_n_hub_concepts)
    nr = int(cfg.s34_tight_n_rare_concepts)
    _require(len(hub_pool) >= n_slots * nh and len(rare_pool) >= n_slots * nr, "Too few hub/rare pairs for Tight M=64!")
    perm_h = np.random.default_rng(int(cfg.s34_tight_partition_seed) + (10 if is_fresh else 0)).permutation(len(hub_pool))
    perm_r = np.random.default_rng(int(cfg.s34_tight_partition_seed) + 100 + (10 if is_fresh else 0)).permutation(len(rare_pool))
    pairs = [hub_pool[int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]] + [
        rare_pool[int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]
    ]
    n_tot = len(pairs)
    X_t = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y_t = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))

    rng_st = _make_rng(seed, 42, 1)
    stream_ids = [i for i in range(nh) for _ in range(int(cfg.s34_tight_hub_repeats))] + [
        i for i in range(nh, n_tot) for _ in range(int(cfg.s34_tight_rare_repeats))
    ]
    stream_cids = [stream_ids[pos] for pos in rng_st.permutation(len(stream_ids)).tolist()]
    stream_x = np.array([_add_sphere_noise(X_t[cid], cfg.s34_tight_stream_jitter, rng_st) for cid in stream_cids], dtype=np.float64)
    stream_y = np.array([Y_t[cid] for cid in stream_cids], dtype=np.float64)
    M_tight = int(cfg.s34_tight_n_registers)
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
        ev_all = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s34_tight_probe_noise_sphere, trials_per_pair=cfg.s34_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 20))
        ev_hub = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s34_tight_probe_noise_sphere, trials_per_pair=cfg.s34_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 21), subset_indices=idx_hub)
        ev_rare = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s34_tight_probe_noise_sphere, trials_per_pair=cfg.s34_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 22), subset_indices=idx_rare)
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

    t_s3_sym = _run_tight(LivingMindS3Body(S3BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 42, metric_pullback=pullback_u), "s3")
    t_d433_sym = _run_tight(LegacyD433Body(LegacyD433BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 42, metric_pullback=pullback_u), "d433")
    t_s0_cc = _run_tight(LivingMindS0Body(LegacyS0BodyConfig(dim=d, n_registers=M_tight, cc_enabled=True, pr_bar_enabled=True), seed=seed * 10 + 42), "s0")
    t_s3_unw = _run_tight(LivingMindS3Body(S3BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 42, metric_pullback=None), "s3")

    return {
        "probe_a": {
            "oov_source_split": "test" if is_fresh else "validation",
            "vocab_size_frozen": int(V),
            "full_retrieval_pool_size": int(V + M_oov),
            "chosen_words": chosen,
            "n_eval_queries": int(nq),
            "arms": {
                "s3_uncond_bg_hbar_sym_live_c0": res_s3_sym,
                "s0_asym_cc_90_live_c0": res_s0_cc90,
                "d433_blind_fixed_bg_hbar_sym_live_c0": res_d433_bl,
                "unwhitened_live_c0": res_s3_unw,
                "s0_nocc_90_live_c0": res_s0_nocc90,
                "direct_oracle_strict_ceiling": {
                    "strict_vs_anchors_mrr": oracle_strict_mrr,
                    "strict_vs_anchors_top1": oracle_strict_top1,
                    "oov64_top1": oracle_oov64_top1,
                },
            },
            "runtime_metrics": {
                "s3_sym_median_insert_ms": round(float(np.median(sym_lat_ms)), 4),
            },
        },
        "tight_m64": {
            "n_registers_tight": int(M_tight),
            "arms": {
                "s3_uncond_bg_hbar_sym": t_s3_sym,
                "d433_blind_fixed_bg_hbar_sym": t_d433_sym,
                "s0_asym_cc": t_s0_cc,
                "s3_uncond_bg_hbar_unw": t_s3_unw,
            },
        },
        "invariants": {
            "anchor_drift_exact": float(anchor_drift_exact),
            "r3_oov_kill_restart_diff": float(r3_oov_drift),
            "non_bypass_k_mutation_strict_mrr_diff": round(float(k_mut_diff), 6),
            "oracle_minus_live_strict_mrr": float(oracle_minus_live),
            "s3_sym_mean_cos_K_V": float(res_s3_sym["mean_cos_K_V"]),
            "s3_probe_a_max_h_bar": float(res_s3_sym["audit"]["max_h_bar_seen"]),
            "w_inv_sqrt_identity_err": float(ear["sym_mahal_meta"]["w_inv_sqrt_identity_err"]),
            "tight_m64_s3_starved_rares": int(t_s3_sym["rare_starved_bank_full"]),
            "max_gap_residual_power": max(
                float(res_s3_sym["audit"]["max_gap_residual_power"]),
                float(res_s3_unw["audit"]["max_gap_residual_power"]),
                float(t_s3_sym["audit"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S3-5: Constant-`h_1 = 0.65` Adaptive Settling + Real WT-2 `Probe D` (20 Chunks, 8th Look)
# ---------------------------------------------------------------------------
def _stream_live_s3_oscillator_episode_readouts(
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
) -> tuple[np.ndarray, dict[str, Any]]:
    """Strictly causal article-scoped live `LivingMindS3Body` (`80+0` unified bank, `UnconditionalBgHbar`, `W = G^{-1/2}`)."""
    d = int(U_out.shape[1])
    cfg_ep = S3BodyConfig(
        dim=d, n_fast_registers=int(n_registers), n_outer_registers=0,
        n_steps=int(n_steps), gap_steps=int(gap_steps),
    )
    out_chunks: list[np.ndarray] = []
    n_queries = n_lit_hits = n_writes = 0
    max_gap_p = 0.0

    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = LivingMindS3Body(cfg_ep, seed=seed * 1000 + a_idx + 1, metric_pullback=pullback_u)
        rng_q = _make_rng(seed, 5, a_idx + 100)
        for t in range(L - 1):
            wc = al[t]
            wn = al[t + 1]
            if 100 <= wc < V_in:
                x_cue = U_out[wc]
                if body.n_in_use() > 0:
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
        "n_episode_writes": int(n_writes),
        "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
    }


def _stream_budget_matched_s0_readouts(
    articles: list[np.ndarray],
    U_cue: np.ndarray,
    W_in: np.ndarray,
    *,
    seed: int,
    n_registers: int,
    n_steps: int,
    V_in: int,
    cc_enabled: bool,
) -> tuple[np.ndarray, dict[str, Any]]:
    d = int(U_cue.shape[1])
    cfg_ep = LegacyS0BodyConfig(dim=d, n_registers=int(n_registers), n_steps=int(n_steps), cc_enabled=bool(cc_enabled), cc_steps=4)
    out_chunks: list[np.ndarray] = []
    n_queries = n_lit_hits = n_writes = 0
    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = LivingMindS0Body(cfg_ep, seed=seed * 1000 + a_idx + 1)
        rng_q = _make_rng(seed, 5, a_idx + 100)
        for t in range(L - 1):
            wc, wn = al[t], al[t + 1]
            if 100 <= wc < V_in and body.n_in_use() > 0:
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
        "n_episode_writes": int(n_writes),
    }


def eval_s35_const_h1_settling_and_probe_d(seed: int, cfg: D434Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S3-5`:
      - **Part A (Primary Holm `S3-5`, Closing `d433 B1/M3` permanently!):**
        Strictly constant-`h_1 = 0.65` equal-amplitude pure spectral-gap sweep across
        `Delta in (0.60, 0.45, 0.30, 0.20, 0.10, 0.05)` inside live zero-`argmax` `C0` (`LivingMindS3Body`).
      - **Part B (`Probe D`, 20 Disjoint WT-2 Chunks, 8th Sequential Look Transparently Disclosed!):**
        Unified `80+0` `LivingMindS3Body` (`UnconditionalBgHbar`, `W = G^{-1/2}`) vs `NoOsc` (`D12`),
        budget-matched `S0_80_70_AsymCC` (`D13`), and budget-matched `S0_80_70_NoCC_Sym` (`D14`),
        with complete all-strata tables & de-bundled `2-scale` / `Uni+BiCache` shares!
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    if is_fresh:
        eval_split = "test"
        chunk_idx = FRESH_SEEDS.index(seed)
        eval_arts = wt["test_chunks_20"][chunk_idx]
    else:
        eval_split = "validation"
        chunk_idx = DEV_SEEDS.index(seed)
        eval_arts = wt["val_chunks_20"][chunk_idx]

    # --- Part A: De-Confounded Constant-h_1 = 0.65 Wave 16-A Adaptive Settling ---
    rng_or = _make_rng(seed, 51, 1)
    K_orth = make_haar_so_d(64, rng_or)
    V_orth = make_haar_so_d(64, rng_or)
    b_orth = LivingMindS3Body(S3BodyConfig(dim=64, n_fast_registers=64, n_outer_registers=0), seed=seed * 10 + 51)
    b_orth.K = K_orth.copy()
    b_orth.T_key = K_orth.copy()
    b_orth.V = V_orth.copy()
    b_orth.T_val = V_orth.copy()

    def _make_exact_h1_h2_cue(h1_v: float, h2_v: float, win_i: int, riv_i: int) -> np.ndarray:
        rem2 = max(0.0, 1.0 - h1_v * h1_v - h2_v * h2_v)
        c_bg = -math.sqrt(rem2 / 62.0)
        coords = np.full(64, c_bg, dtype=np.float64)
        coords[win_i] = h1_v
        coords[riv_i] = h2_v
        return _unit_vec(K_orth.T @ coords)

    h1_fix = float(cfg.s35_const_h1)
    n_sw = int(cfg.s35_trials_per_delta)
    rng_sw = _make_rng(seed, 51, 2)
    sweep_out: dict[str, Any] = {}
    for del_v in cfg.s35_delta_grid:
        h2_v = round(h1_fix - float(del_v), 4)
        mean_h2 = (h1_fix * h1_fix + h2_v * h2_v) / 64.0
        g1_eff = 0.60 + 14.0 * (h1_fix * h1_fix - mean_h2)
        ticks_l: list[int] = []
        hits_ad = slit_ad = 0
        for t_idx in range(n_sw):
            wi = t_idx % 64
            ri = (wi + 1 + (t_idx // 64)) % 64
            x_q = _make_exact_h1_h2_cue(h1_fix, h2_v, wi, ri)
            rec = b_orth.query_recall(x_q, rng_use=rng_sw, adaptive_settle=True)
            ticks_l.append(int(rec["t_stop"]))
            slit_ad += int(rec["n_lit"] == 1)
            sc = V_orth @ rec["y_out"]
            hits_ad += int(float(np.linalg.norm(rec["y_out"])) > 1e-9 and int(np.sum(sc > float(sc[wi]) + 1e-12)) == 0)
        sweep_out[f"delta_{del_v:.2f}"] = {
            "h1": h1_fix,
            "h2": h2_v,
            "delta": float(del_v),
            "g1_eff": round(g1_eff, 4),
            "mean_ticks": round(float(np.mean(ticks_l)), 4),
            "top1": round(float(hits_ad) / float(n_sw), 6),
            "pct_single_lit": round(float(slit_ad) / float(n_sw), 6),
        }

    # --- Part B: Real WT-2 Probe D (Unified 80+0, Budget-Matched M = 80, n_steps = 70) ---
    V = int(ear["vocab_size_total"])
    V_in = int(ear["vocab_size_words"])
    unk_id = int(ear["unk_id"])
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    W_sem = ear["W_sem"]
    sif_w = ear["sif_w"]
    log_uni = ear["log_uni"]
    mkn = ear["mkn"]
    R_flat = ear["R_flat_val"]
    pullback_u = ear["pullback_u_cue"]
    U_out_sym = pullback_u.apply_matrix_block(U_out, block_idx=0)
    K_op = int(R_flat.shape[0]) - 1

    ev_ctx = build_causal_multiscale_context_stream(
        eval_arts, U_out, W_sem, sif_w,
        rho_long=0.88, gamma_prev1=0.55, gamma_long=0.45, lam_sem=0.96, collect_caches=True,
    )
    ev_wc = ev_ctx["w_cur"]
    ev_wn = ev_ctx["w_nxt"]
    ev_p2 = ev_ctx["w_p2"]
    ev_uc = ev_ctx["u_cur"]
    ev_cc = ev_ctx["c_ctx"]
    ev_bw = ev_ctx["b_w_sem"]
    cache_995 = ev_ctx["cache_995"]
    cache_980 = ev_ctx["cache_980"]
    cache_100 = ev_ctx["cache_100"]
    bi_rows = ev_ctx["bi_rows"]
    in_win_rep = ev_ctx["in_window_repeat"]
    n_eval = int(len(ev_wn))
    _require(n_eval >= 2000, f"Too few eval positions in chunk {chunk_idx}: {n_eval}")

    y_s3_osc, m_s3_osc = _stream_live_s3_oscillator_episode_readouts(
        eval_arts, U_out, W_in,
        pullback_u=pullback_u, seed=seed,
        n_registers=cfg.s35_osc_registers, n_steps=cfg.s35_osc_steps, gap_steps=cfg.s35_osc_gap_steps, V_in=V_in,
    )
    y_s0_cc, m_s0_cc = _stream_budget_matched_s0_readouts(
        eval_arts, U_out, W_in,
        seed=seed, n_registers=cfg.s35_osc_registers, n_steps=cfg.s35_osc_steps, V_in=V_in, cc_enabled=True,
    )
    y_s0_nocc_sym, m_s0_nocc_sym = _stream_budget_matched_s0_readouts(
        eval_arts, U_out_sym, W_in,
        seed=seed, n_registers=cfg.s35_osc_registers, n_steps=cfg.s35_osc_steps, V_in=V_in, cc_enabled=False,
    )

    sl_k = np.minimum(ev_wc, K_op)
    Q_loc = row_l2_normalize(
        float(cfg.s35_alpha_u) * ev_uc + float(cfg.s35_alpha_c) * np.einsum("ni,nij->nj", ev_cc, R_flat[sl_k])
    )

    arm_names = (
        "mkn3_unigram_cache",
        "no_osc_frozen_zero_nn_mix",
        "s0_80_70_asym_cc_mix",
        "s0_80_70_nocc_sym_mix",
        "s3_80_0_70_uncond_bg_live_osc_mix",
        "val_2scale_unicache",
        "no_osc_2scale_mix",
        "s3_live_osc_2scale_mix",
        "val_uni_plus_bicache_ref",
        "no_osc_uni_plus_bicache_mix",
        "s3_live_osc_uni_plus_bicache_mix",
    )
    strata = ("all", "in_vocab", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "unk_target")
    acc = {nm: {st: {"n": 0, "nll": 0.0, "t1": 0, "t5": 0, "mrr": 0.0} for st in strata} for nm in arm_names}

    lam_c = float(cfg.s35_cache_lam)
    lam_g = float(cfg.s35_geom_mix_lam)
    b_sem = float(cfg.s35_geom_beta_sem)
    b_loc = float(cfg.s35_geom_beta_loc)
    b_osc = float(cfg.s35_geom_beta_osc)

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
        err = float(np.max(np.abs(np.sum(bv, axis=1) - 1.0)))
        return bv.copy(), err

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
        m_rep = in_win_rep[s0:s1]
        m_nov = ~m_rep
        m_unk = tb == unk_id
        m_inv = ~m_unk
        masks = {
            "all": None,
            "in_vocab": m_inv,
            "repeat_c_gt_0": m_rep,
            "novel_c_eq_0": m_nov,
            "novel_in_vocab_content": m_nov & m_inv & (tb >= 100),
            "unk_target": m_unk,
        }
        P3, mkn_err = fill_mkn3_batch(mkn, ev_p2[s0:s1], ev_wc[s0:s1])
        max_prob_err = max(max_prob_err, mkn_err)
        Pw = p_work[:B]

        np.multiply(P3, 1.0 - lam_c, out=Pw)
        for j in range(B):
            ic, pc = cache_995[s0 + j]
            Pw[j, ic] += lam_c * pc
        max_prob_err = max(max_prob_err, _accum("mkn3_unigram_cache", Pw, tb, masks))

        np.multiply(P3, 0.76, out=Pw)
        for j in range(B):
            i1, p1 = cache_980[s0 + j]
            i2, p2 = cache_100[s0 + j]
            Pw[j, i1] += 0.08 * p1
            Pw[j, i2] += 0.16 * p2
        max_prob_err = max(max_prob_err, _accum("val_2scale_unicache", Pw, tb, masks))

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

        base_logits = b_sem * (ev_bw[s0:s1] @ W_sem.T) + b_loc * (Q_loc[s0:s1] @ W_in.T) + log_uni[None, :]
        P_g0, eg0 = _softmax_checked(base_logits)
        P_s0cc, eg_s0cc = _softmax_checked(base_logits + b_osc * (y_s0_cc[s0:s1] @ W_in.T))
        P_s0ns, eg_s0ns = _softmax_checked(base_logits + b_osc * (y_s0_nocc_sym[s0:s1] @ W_in.T))
        P_s3, eg_s3 = _softmax_checked(base_logits + b_osc * (y_s3_osc[s0:s1] @ W_in.T))
        max_prob_err = max(max_prob_err, eg0, eg_s0cc, eg_s0ns, eg_s3)

        for nm_m, P_g in (
            ("no_osc_frozen_zero_nn_mix", P_g0),
            ("s0_80_70_asym_cc_mix", P_s0cc),
            ("s0_80_70_nocc_sym_mix", P_s0ns),
            ("s3_80_0_70_uncond_bg_live_osc_mix", P_s3),
        ):
            np.multiply(P3, 1.0 - lam_c - lam_g, out=Pw)
            Pw += lam_g * P_g
            for j in range(B):
                ic, pc = cache_995[s0 + j]
                Pw[j, ic] += lam_c * pc
            max_prob_err = max(max_prob_err, _accum(nm_m, Pw, tb, masks))

        for nm_2s, P_g in (("no_osc_2scale_mix", P_g0), ("s3_live_osc_2scale_mix", P_s3)):
            np.multiply(P3, 0.76 - lam_g, out=Pw)
            Pw += lam_g * P_g
            for j in range(B):
                i1, p1 = cache_980[s0 + j]
                i2, p2 = cache_100[s0 + j]
                Pw[j, i1] += 0.08 * p1
                Pw[j, i2] += 0.16 * p2
            max_prob_err = max(max_prob_err, _accum(nm_2s, Pw, tb, masks))

        for nm_ub, P_g in (("no_osc_uni_plus_bicache_mix", P_g0), ("s3_live_osc_uni_plus_bicache_mix", P_s3)):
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
        "const_h1_adaptive_settling": {
            "h1_fixed": h1_fix,
            "delta_grid": list(cfg.s35_delta_grid),
            "trials_per_delta": int(n_sw),
            "sweep": sweep_out,
            "ticks_delta005_minus_delta060": round(
                float(sweep_out["delta_0.05"]["mean_ticks"]) - float(sweep_out["delta_0.60"]["mean_ticks"]), 4,
            ),
        },
        "probe_d": {
            "eval_split": eval_split,
            "chunk_idx": int(chunk_idx),
            "n_eval_positions": int(n_eval),
            "oscillator_stats": {
                "s3_80_0_70_uncond_bg": m_s3_osc,
                "s0_80_70_asym_cc": m_s0_cc,
                "s0_80_70_nocc_sym": m_s0_nocc_sym,
            },
            "arms": out_arms,
        },
        "invariants": {
            "const_h1_delta060_top1": float(sweep_out["delta_0.60"]["top1"]),
            "const_h1_min_single_lit": float(min(v["pct_single_lit"] for v in sweep_out.values())),
            "probe_d_max_prob_norm_err": float(f"{max_prob_err:.3e}"),
            "probe_d_r_flat_orth_err": float(f"{ear['r_flat_orth_err']:.3e}"),
            "max_gap_residual_power": max(
                float(b_orth.max_gap_residual_power),
                float(m_s3_osc["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S3-6 (`Probe E` Detached Non-Linguistic + Core BODY 45-deg Stress + R3)
# ---------------------------------------------------------------------------
def eval_s36_probe_e_detached_only(seed: int, cfg: D434Config) -> dict[str, Any]:
    """Strictly language-free `Probe E` detached core evaluator (`_FROZEN_EAR_MOUTH_CACHE == {}`!)."""
    _validate_seed(seed)
    rng = _make_rng(seed, 6, 1)
    D = 64
    n_cl = int(cfg.s36_n_clusters)
    n_per = int(cfg.s36_concepts_per_cluster)
    n_tot = n_cl * n_per

    centers_x = row_l2_normalize(rng.standard_normal((n_cl, D)))
    centers_y = row_l2_normalize(rng.standard_normal((n_cl, D)))
    X = np.empty((n_tot, D), dtype=np.float64)
    Y = np.empty((n_tot, D), dtype=np.float64)
    k = 0
    for c in range(n_cl):
        for _ in range(n_per):
            X[k] = _add_sphere_noise(centers_x[c], cfg.s36_cluster_spread, rng)
            Y[k] = _add_sphere_noise(centers_y[c], cfg.s36_cluster_spread, rng)
            k += 1

    idx_a = np.arange(0, n_tot, 2, dtype=np.int64)
    idx_b = np.arange(1, n_tot, 2, dtype=np.int64)

    cfg_det = S3BodyConfig(dim=D, n_fast_registers=cfg.s36_detached_registers, n_outer_registers=0)
    cfg_noinh = S3BodyConfig(dim=D, n_fast_registers=cfg.s36_detached_registers, n_outer_registers=0, gamma_inh=0.0)
    b_det = LivingMindS3Body(cfg_det, seed=seed * 10 + 6)
    b_noinh = LivingMindS3Body(cfg_noinh, seed=seed * 10 + 6)

    rng_a = _make_rng(seed, 6, 2)
    for _ in range(int(cfg.s36_train_epochs)):
        for idx in rng_a.permutation(idx_a).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    raw_bytes = b_det.to_bytes()
    b_reborn = LivingMindS3Body.from_bytes(raw_bytes)
    r3_diff = b_det.max_abs_state_diff(b_reborn)
    _require(r3_diff == 0.0, f"Detached core R3 diff nonzero: {r3_diff}")

    tampered = bytearray(raw_bytes)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS3Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True
    _require(tamper_rejected, "Detached core R3 1-bit tamper was NOT rejected!")
    b_det = b_reborn

    rng_b = _make_rng(seed, 6, 3)
    for _ in range(int(cfg.s36_train_epochs)):
        for idx in rng_b.permutation(idx_b).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_det = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s36_detached_probe_noise, trials_per_pair=cfg.s36_probe_trials_per_pair, rng=_make_rng(seed, 6, 4))
    res_det_a = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s36_detached_probe_noise, trials_per_pair=cfg.s36_probe_trials_per_pair, rng=_make_rng(seed, 6, 5), subset_indices=idx_a)
    res_det_b = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s36_detached_probe_noise, trials_per_pair=cfg.s36_probe_trials_per_pair, rng=_make_rng(seed, 6, 6), subset_indices=idx_b)
    res_noinh = _eval_body_concept_recall(b_noinh, X, Y, probe_noise=cfg.s36_detached_probe_noise, trials_per_pair=cfg.s36_probe_trials_per_pair, rng=_make_rng(seed, 6, 4))
    shuf_perm = _make_rng(seed, 6, 7).permutation(n_tot)
    res_shuf = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s36_detached_probe_noise, trials_per_pair=cfg.s36_probe_trials_per_pair, rng=_make_rng(seed, 6, 4), target_perm=shuf_perm)

    return {
        "n_clusters": int(n_cl),
        "n_total_concepts": int(n_tot),
        "r3_detached_max_abs_diff": float(r3_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
        "set_a_minus_set_b_top1": round(float(res_det_a["top1"]) - float(res_det_b["top1"]), 6),
        "arms": {
            "s3_detached_body": res_det,
            "s3_detached_set_a": res_det_a,
            "s3_detached_set_b": res_det_b,
            "no_lat_inh_detached": res_noinh,
            "shuffled_detached_null": res_shuf,
        },
        "body_audit_detached": b_det.audit_stats(),
        "bank_geom_detached": b_det.bank_geometry_stats(),
    }


def eval_s36_probe_e_and_45deg_stress(seed: int, cfg: D434Config, ear: dict[str, Any]) -> dict[str, Any]:
    det = eval_s36_probe_e_detached_only(seed, cfg)

    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    pool = ear["content_pairs"]
    n_p = int(cfg.s36_core_n_pairs)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * n_p
    _require(len(pool) >= n_needed, f"Too few content pairs ({len(pool)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s36_core_partition_seed) + (1 if is_fresh else 0)).permutation(len(pool))
    pairs = [pool[int(i)] for i in perm[slot_idx * n_p : (slot_idx + 1) * n_p]]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    pullback_u = ear["pullback_u_cue"]

    cfg_core = S3BodyConfig(dim=X.shape[1], n_fast_registers=cfg.s36_core_registers, n_outer_registers=0)
    cfg_noinh = S3BodyConfig(dim=X.shape[1], n_fast_registers=cfg.s36_core_registers, n_outer_registers=0, gamma_inh=0.0)
    b_core = LivingMindS3Body(cfg_core, seed=seed * 10 + 7, metric_pullback=pullback_u)
    b_noinh = LivingMindS3Body(cfg_noinh, seed=seed * 10 + 7, metric_pullback=pullback_u)

    rng_ord = _make_rng(seed, 6, 40)
    for _ in range(int(cfg.s36_train_epochs)):
        for idx in rng_ord.permutation(n_p).tolist():
            b_core.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_core_45 = _eval_body_concept_recall(b_core, X, Y, probe_noise=cfg.s36_core_45deg_noise, trials_per_pair=cfg.s36_probe_trials_per_pair, rng=_make_rng(seed, 6, 41))
    res_noinh_45 = _eval_body_concept_recall(b_noinh, X, Y, probe_noise=cfg.s36_core_45deg_noise, trials_per_pair=cfg.s36_probe_trials_per_pair, rng=_make_rng(seed, 6, 41))
    res_oracle_45 = _eval_computed_argmax_oracle(
        X, Y, n_registers=cfg.s36_core_registers, n_epochs=cfg.s36_train_epochs,
        probe_noise=cfg.s36_core_45deg_noise, trials_per_pair=cfg.s36_probe_trials_per_pair,
        seed=seed, rng_eval=_make_rng(seed, 6, 41), pullback=pullback_u,
    )
    st_core = b_core.audit_stats()
    return {
        "detached": det,
        "core_45deg": {
            "n_concept_pairs": int(n_p),
            "pair_word_ids": [[int(a), int(b)] for a, b in pairs],
            "sigma_sphere": float(cfg.s36_core_45deg_noise),
            "arms": {
                "s3_core_body_45deg": res_core_45,
                "no_lat_inh_45deg": res_noinh_45,
                "computed_argmax_oracle_45deg": res_oracle_45,
            },
            "signed_gap_vs_oracle_top1": round(float(res_core_45["top1"]) - float(res_oracle_45["top1"]), 6),
            "body_audit_core": st_core,
        },
        "invariants": {
            "r3_detached_max_abs_diff": float(det["r3_detached_max_abs_diff"]),
            "r3_1bit_tamper_rejected": bool(det["r3_1bit_tamper_rejected"]),
            "max_gap_residual_power": max(
                float(det["body_audit_detached"]["max_gap_residual_power"]),
                float(st_core["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (`S3-1 .. S3-6`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D434Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(seed)
    t0 = time.perf_counter()
    ear = get_frozen_wt2_ear_mouth(
        min_count=cfg.wt2_min_count,
        dim_total=cfg.wt2_dim_total,
        cc_steps=cfg.wt2_cc_steps,
        r_dom=cfg.sym_r_dom,
        kappa=cfg.sym_kappa,
        atlas_seed=cfg.wt2_atlas_seed,
    )

    s31 = eval_s31_probe_c_zero_oracle_haar_raw_stream(seed, cfg, ear)
    s32 = eval_s32_probe_b_zero_oracle_curvature_gated(seed, cfg, ear)
    s33 = eval_s33_metriplectic_coevolution_and_equivariance(seed, cfg)
    s34 = eval_s34_probe_a_and_tight_m64(seed, cfg, ear)
    s35 = eval_s35_const_h1_settling_and_probe_d(seed, cfg, ear)
    s36 = eval_s36_probe_e_and_45deg_stress(seed, cfg, ear)

    # 6 Pre-Registered Primary Contrasts (Holm-Bonferroni m = 6, alpha = 0.05)
    contrasts = {
        "S3_1_ProbeC_RawStream_HaarSO64_SelfDiscoveredO64_vs_RotatedCommutingAbelian_DualTaskJoint": round(
            float(s31["mean_multidepth_dual_task_joint"]["s3_self_discovered_o64"])
            - float(s31["mean_multidepth_dual_task_joint"]["dof_matched_commuting_abelian"]), 6,
        ),
        "S3_2_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_UnfacM24NoGate_DualTaskJoint": round(
            float(s32["per_lag"]["lag_128"]["s3_curvature_gated_12_12"]["dual_joint_mean"])
            - float(s32["per_lag"]["lag_128"]["s1_unfac_m24_no_gate"]["dual_joint_mean"]), 6,
        ),
        "S3_3_EquivarianceTrust_WeightedLiveC0_vs_UniformUnweightedLiveC0_TrajTop1": round(
            float(s33["part_b_equivariance_trust"]["arms"]["s3_equivariance_weighted_live_c0"]["traj_top1"])
            - float(s33["part_b_equivariance_trust"]["arms"]["s3_uniform_unweighted_live_c0"]["traj_top1"]), 6,
        ),
        "S3_4_ProbeA_UncondBgHbarSym_vs_StepMatchedS0AsymCC90_StrictAnchorsMRR": round(
            float(s34["probe_a"]["arms"]["s3_uncond_bg_hbar_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s34["probe_a"]["arms"]["s0_asym_cc_90_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "S3_5_AdaptiveSettling_ConstH1_065_Delta005_minus_Delta060_Ticks": round(
            float(s35["const_h1_adaptive_settling"]["sweep"]["delta_0.05"]["mean_ticks"])
            - float(s35["const_h1_adaptive_settling"]["sweep"]["delta_0.60"]["mean_ticks"]), 6,
        ),
        "S3_6_ProbeE_DetachedS3Body_vs_NoLatInh_Top1": round(
            float(s36["detached"]["arms"]["s3_detached_body"]["top1"])
            - float(s36["detached"]["arms"]["no_lat_inh_detached"]["top1"]), 6,
        ),
    }

    # 15 Pre-Registered Secondary Contrasts (Directional BH-FDR q = 0.05)
    secondary_contrasts = {
        "D1_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_d433SU2TiledAnsatz_CompAcc": round(
            float(s31["mean_multidepth_comp_acc"]["s3_self_discovered_o64"])
            - float(s31["mean_multidepth_comp_acc"]["d433_su2_tiled_ansatz"]), 6,
        ),
        "D2_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_RawUngatedNoFillerSnap_CompAcc": round(
            float(s31["mean_multidepth_comp_acc"]["s3_self_discovered_o64"])
            - float(s31["mean_multidepth_comp_acc"]["s3_raw_ungated_no_filler_snap"]), 6,
        ),
        "D3_S31_ProbeC_HaarSO64_SelfDiscoveredO64_vs_UnfacOracleWriteGate_DualTaskJoint": round(
            float(s31["mean_multidepth_dual_task_joint"]["s3_self_discovered_o64"])
            - float(s31["mean_multidepth_dual_task_joint"]["unfac_owg"]), 6,
        ),
        "D4_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_UnfacM24OracleWriteGate_DualTaskJoint": round(
            float(s32["per_lag"]["lag_128"]["s3_curvature_gated_12_12"]["dual_joint_mean"])
            - float(s32["per_lag"]["lag_128"]["unfac_m24_oracle_write_gate"]["dual_joint_mean"]), 6,
        ),
        "D5_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_S0BM12NoGate_DualTaskJoint": round(
            float(s32["per_lag"]["lag_128"]["s3_curvature_gated_12_12"]["dual_joint_mean"])
            - float(s32["per_lag"]["lag_128"]["s0b_m12_no_gate"]["dual_joint_mean"]), 6,
        ),
        "D6_S32_ProbeB_Lag128_ZeroOracleCurvatureGated_vs_S2EndogFreqHeuristic_DualTaskJoint": round(
            float(s32["per_lag"]["lag_128"]["s3_curvature_gated_12_12"]["dual_joint_mean"])
            - float(s32["per_lag"]["lag_128"]["s2_endog_freq_heuristic"]["dual_joint_mean"]), 6,
        ),
        "D7_S33_CrystallizedSU2_vs_CommutingCartan_LiveC0OrderSepAcc": round(
            float(s33["part_a_m26_coevolution"]["d7_crystallized_su2_order_sep_acc"])
            - float(s33["part_a_m26_coevolution"]["d7_commuting_cartan_order_sep_acc"]), 6,
        ),
        "D8_S33_EquivarianceWeighted_vs_RandomSectorPick_TrajTop1": round(
            float(s33["part_b_equivariance_trust"]["arms"]["s3_equivariance_weighted_live_c0"]["traj_top1"])
            - float(s33["part_b_equivariance_trust"]["arms"]["s3_random_sector_pick_live_c0"]["traj_top1"]), 6,
        ),
        "D9_S34_ProbeA_UncondBgHbarSym_vs_d433BlindFixedBgHbarSym_StrictAnchorsMRR": round(
            float(s34["probe_a"]["arms"]["s3_uncond_bg_hbar_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s34["probe_a"]["arms"]["d433_blind_fixed_bg_hbar_sym_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "D10_S34_ProbeA_UncondBgHbarSym_vs_Unwhitened_StrictAnchorsMRR": round(
            float(s34["probe_a"]["arms"]["s3_uncond_bg_hbar_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s34["probe_a"]["arms"]["unwhitened_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "D11_S34_TightM64_UncondBgHbarSym_vs_S0AsymCC_AllTop1": round(
            float(s34["tight_m64"]["arms"]["s3_uncond_bg_hbar_sym"]["all"]["top1"])
            - float(s34["tight_m64"]["arms"]["s0_asym_cc"]["all"]["top1"]), 6,
        ),
        "D12_S35_ProbeD_S3UncondBgLiveOsc_vs_NoOscFrozenZeroNN_AllNLL": round(
            float(s35["probe_d"]["arms"]["no_osc_frozen_zero_nn_mix"]["all"]["nll"])
            - float(s35["probe_d"]["arms"]["s3_80_0_70_uncond_bg_live_osc_mix"]["all"]["nll"]), 6,
        ),
        "D13_S35_ProbeD_BudgetMatched_S3UncondBgLiveOsc_vs_S0_80_70_AsymCC_AllNLL": round(
            float(s35["probe_d"]["arms"]["s0_80_70_asym_cc_mix"]["all"]["nll"])
            - float(s35["probe_d"]["arms"]["s3_80_0_70_uncond_bg_live_osc_mix"]["all"]["nll"]), 6,
        ),
        "D14_S35_ProbeD_BudgetMatched_S3UncondBgLiveOsc_vs_S0_80_70_NoCC_Sym_AllNLL": round(
            float(s35["probe_d"]["arms"]["s0_80_70_nocc_sym_mix"]["all"]["nll"])
            - float(s35["probe_d"]["arms"]["s3_80_0_70_uncond_bg_live_osc_mix"]["all"]["nll"]), 6,
        ),
        "D15_S36_CoreBody45degNoise_S3Body_vs_NoLatInh_Top1": round(
            float(s36["core_45deg"]["arms"]["s3_core_body_45deg"]["top1"])
            - float(s36["core_45deg"]["arms"]["no_lat_inh_45deg"]["top1"]), 6,
        ),
    }

    max_gap_p_seed = max(
        float(s31["invariants"]["max_gap_residual_power"]),
        float(s32["invariants"]["max_gap_residual_power"]),
        float(s33["invariants"]["max_gap_residual_power"]),
        float(s34["invariants"]["max_gap_residual_power"]),
        float(s35["invariants"]["max_gap_residual_power"]),
        float(s36["invariants"]["max_gap_residual_power"]),
    )
    r3_max_seed = max(
        float(s34["invariants"]["r3_oov_kill_restart_diff"]),
        float(s36["invariants"]["r3_detached_max_abs_diff"]),
    )

    invariants = {
        "vocab_size_total": int(ear["vocab_size_total"]),
        "decoupled_gap_max_residual_power": float(f"{max_gap_p_seed:.6e}"),
        "r3_byte_kill_restart_max_diff": float(r3_max_seed),
        "r3_1bit_tamper_rejected": bool(s36["invariants"]["r3_1bit_tamper_rejected"]),
        "probe_c_discovered_filler_f1": float(s31["invariants"]["discovered_filler_f1"]),
        "probe_c_o64_max_orth_err": float(s31["invariants"]["o64_max_orth_err"]),
        "probe_c_abelian_max_commutator": float(s31["invariants"]["abelian_max_commutator_fro"]),
        "probe_c_o64_min_commutator": float(s31["invariants"]["o64_min_commutator_fro"]),
        "probe_c_noether_norm_err": float(s31["invariants"]["max_noether_norm_err"]),
        "probe_c_outer_slot_filler_drift_max": float(s31["invariants"]["outer_slot_filler_drift_max"]),
        "probe_c_kmut_non_bypass_drop": float(s31["invariants"]["kmut_non_bypass_drop"]),
        "probe_c_op_commit_zero_lit_rate": float(s31["invariants"]["op_commit_zero_lit_rate"]),
        "probe_b_discovered_binding_op_f1": float(s32["invariants"]["discovered_binding_op_f1"]),
        "probe_b_outer_slot_filler_drift_max": float(s32["invariants"]["outer_slot_filler_drift_max"]),
        "probe_b_initial_encoding_zero_lit_rate": float(s32["invariants"]["initial_encoding_zero_lit_rate"]),
        "probe_b_s0b_nogate_lag128_pct_fast_bank_full": float(s32["invariants"]["s0b_nogate_lag128_pct_fast_bank_full"]),
        "s33_m26_monotone_legal": bool(s33["invariants"]["m26_monotone_legal"]),
        "s33_m26_jacobi_noether_rate_err": float(s33["invariants"]["m26_jacobi_noether_rate_err"]),
        "s33_m26_finite_ham_invariance_err": float(s33["invariants"]["m26_finite_ham_invariance_err"]),
        "s33_m26_abs_chi_final": float(s33["invariants"]["m26_abs_chi_final"]),
        "s33_tau_clean_minus_tau_heavy": float(s33["invariants"]["tau_clean_minus_tau_heavy"]),
        "s33_equiv_kmut_drop": float(s33["invariants"]["equiv_kmut_drop"]),
        "probe_a_non_bypass_k_mutation_strict_mrr_diff": float(s34["invariants"]["non_bypass_k_mutation_strict_mrr_diff"]),
        "probe_a_oracle_minus_live_strict_mrr": float(s34["invariants"]["oracle_minus_live_strict_mrr"]),
        "probe_a_sym_mean_cos_K_V": float(s34["invariants"]["s3_sym_mean_cos_K_V"]),
        "probe_a_anchor_drift_exact": float(s34["invariants"]["anchor_drift_exact"]),
        "sym_metric_w_inv_sqrt_identity_err": float(s34["invariants"]["w_inv_sqrt_identity_err"]),
        "s34_tight_m64_starved_rares": int(s34["invariants"]["tight_m64_s3_starved_rares"]),
        "s35_const_h1_min_single_lit": float(s35["invariants"]["const_h1_min_single_lit"]),
        "probe_d_max_prob_norm_err": float(s35["invariants"]["probe_d_max_prob_norm_err"]),
        "probe_d_r_flat_orth_err": float(s35["invariants"]["probe_d_r_flat_orth_err"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": {
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "ear_atlas_build_s": float(ear["atlas_build_s"]),
            "s34_median_insert_ms": float(s34["probe_a"]["runtime_metrics"]["s3_sym_median_insert_ms"]),
        },
        "invariants": invariants,
        "body_unit_invariants": verify_all_stage_s3_body_invariants() if run_unit_checks else None,
        "S3_1_ProbeC": s31,
        "S3_2_ProbeB": s32,
        "S3_3_MetriplecticAndEquivariance": s33,
        "S3_4_ProbeA_And_TightM64": s34,
        "S3_5_ConstH1_And_ProbeD": s35,
        "S3_6_ProbeE_45deg": s36,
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

    rng_b = np.random.default_rng(20261204)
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
        running_max = adj
        thresh = alpha / float(mult)
        sig = rejected_so_far and (float(raw_p) <= thresh)
        if not sig:
            rejected_so_far = False
        out[name] = {
            "raw_p": float(raw_p),
            "holm_adj_p": float(adj),
            "step_rank": rank + 1,
            "multiplier": mult,
            "threshold": round(thresh, 6),
            "significant_at_0_05": bool(sig),
        }
    return out


def benjamini_hochberg_directional(
    p_map: dict[str, float],
    dir_matched_map: dict[str, bool],
    q: float = 0.05,
) -> dict[str, dict[str, Any]]:
    items = sorted(p_map.items(), key=lambda kv: kv[1])
    m = len(items)
    q_vals = [0.0] * m
    running_min = 1.0
    for idx in range(m - 1, -1, -1):
        raw_p = float(items[idx][1])
        val = min(1.0, raw_p * float(m) / float(idx + 1))
        if val < running_min:
            running_min = val
        q_vals[idx] = running_min
    out: dict[str, dict[str, Any]] = {}
    for idx, (name, raw_p) in enumerate(items):
        sig_q = bool(q_vals[idx] <= q)
        dm = bool(dir_matched_map[name])
        status = (
            "CONFIRMED_POSITIVE"
            if (sig_q and dm)
            else ("SIGNIFICANT_REVERSAL" if (sig_q and not dm) else "NOT_SIGNIFICANT")
        )
        out[name] = {
            "raw_p": float(raw_p),
            "bh_q": float(q_vals[idx]),
            "rank": idx + 1,
            "significant_at_q_0_05": sig_q,
            "direction_matched": dm,
            "confirmed_directional": bool(sig_q and dm),
            "significant_reversal": bool(sig_q and not dm),
            "status": status,
        }
    return out


__all__ = [
    "D434Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "STUDENT_T_975_BY_DF",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "eval_s31_probe_c_zero_oracle_haar_raw_stream",
    "eval_s32_probe_b_zero_oracle_curvature_gated",
    "eval_s33_metriplectic_coevolution_and_equivariance",
    "eval_s34_probe_a_and_tight_m64",
    "eval_s35_const_h1_settling_and_probe_d",
    "eval_s36_probe_e_and_45deg_stress",
    "eval_s36_probe_e_detached_only",
    "evaluate_single_seed",
    "exact_sign_flip_perm_p",
    "exact_student_t_975",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

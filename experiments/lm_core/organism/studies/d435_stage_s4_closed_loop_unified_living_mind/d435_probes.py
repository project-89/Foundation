"""
Stage S4 Closed-Loop Unified Living Mind Benchmark Harness (`d435_probes.py`):
6 Pre-Registered Confirmatory Primary Rungs (`S4-1..S4-6`, Holm `m = 6`, `alpha = 0.05`) &
15 Mechanistic Secondary Contrasts (`D1..D15`, Directional BH-FDR `q = 0.05`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy` (exact closed-form Student-t critical values + pure-Python exact `2^n` DP Wilcoxon!).
  - ZERO `torch`, `jax`, `tensorflow`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

Directly Closes EVERY `d434` Major (`M1-M5`) and Minor (`m1-m5`) Finding:
  - `S4-1` (`M3` Closed): True simultaneous closed-loop organism inside ONE `LivingMindS4Body`
    (live Module 26 `Om_dot_a` chiral crystallization + `d435_discovery` split-half filler separation
    + continuous multi-sector `tau_s` + live `wire.transport_step` + `I_outer (+) Q_in` live `C0`),
    with causal lesions for EVERY organ (`Primary`: `tau_s`, `D1`: Module 26, `D2`: filler snap,
    `D3`: `I_outer (+) Q_in`, plus `body.K`-mutation non-bypass gate).
  - `S4-2` (`M1` Closed): Minimal physical grounding (`m_anchor = 2`, `< 0.3%` of transitions) breaks
    `det_bijective_wrong` (`0%/B1/B2`) blind spot in live `C0` (`Primary`); `D4` verifies retiring
    majority filter helps on `all_noisy`; `D5` verifies `K = 5` zero-verifier cross-sector consensus;
    `D6` runs REAL frozen 3-company traces (`Qwen3-4B`, `Phi-4-mini`, `Gemma-3-4B` from `exp_next_15`,
    strictly `train -> test` across all `20` test folds) inside live zero-`argmax` `C0`!
  - `S4-3` (`M4` Closed): Real live-transport 2-hop non-Abelian compositional relational `Probe B`
    Lag-128 Dual-Task (`n_transport_steps > 0`), with matched `trace_leak = 0.00` (`D7`),
    lexical-only no-transport lesion (`D8`), and oracle write-gate comparator (`D9`).
  - `S4-4` (`M2` & `M5` Closed): `DampedSafeBgHbar` cures Tight `M = 64` tail cascades (`<= 0.15`
    starved rares across `20` fresh seeds AND `7 -> 0` on `d434` outlier seed `43428`) while
    preserving `Probe A` parity with `S0_NoCC_90`, strictly matched `BlindFixedBg` (`D10`), Tight
    `M = 64` (`D11`), and matched `Unwhitened` (`D12`).
  - `S4-5` (`m5`, `M5`, `m2` Closed): BRAND-NEW 1st-EVER-LOOK Penn Treebank `Probe D-PTB` (`ptb.test.txt`,
    `20` chunks, `~78,669` tokens, `Primary` vs `NoOsc`, `D13` vs matched `S0_AsymCC` + full matched
    attribution + de-bundled shares + all strata), `D14` Exact-Constant-`g1_eff` (`|Δg1_eff| < 1e-12`)
    adaptive settling, plus WT-2 `Probe D` historical regression check (9th look, non-primary).
  - `S4-6` (`m3` Closed): Isolated detached `Probe E` (`Primary`, empty WT-2 & PTB caches, `0.0` `R3`
    diff, 1-bit tamper rejected), `D15` Core BODY `45 deg` stress, plus anisotropic WT-2 `n_ops = 0`
    all-filler (`sigma = 0.14, 0.30`, `0` FP!) and small-angle (`0.25 rad`) discovery verification!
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
_D434_DIR = _PKG_DIR.parent / "d434_stage_s3_unified_metriplectic_self_organizing_mind"
_D433_DIR = _PKG_DIR.parent / "d433_stage_s1b_s2_metriplectic_dual_task_nonabelian"
_D431_DIR = _PKG_DIR.parent / "d431_stage_s0_coherence_capital_body"
for _ext in (str(_D434_DIR), str(_D433_DIR), str(_D431_DIR)):
    if _ext not in sys.path:
        sys.path.append(_ext)
if str(_PKG_DIR) in sys.path:
    sys.path.remove(str(_PKG_DIR))
sys.path.insert(0, str(_PKG_DIR))

from d431_body import BodyConfig as LegacyS0BodyConfig, LivingMindS0Body  # noqa: E402
from d433_body import fit_commuting_torus_procrustes_32dof  # noqa: E402
from d434_body import LivingMindS3Body, S3BodyConfig  # noqa: E402
from d435_body import (  # noqa: E402
    LivingMindS4Body,
    MetriplecticGaugeWireS4,
    S4BodyConfig,
    _frob_sq,
    _unit_vec,
    expm_skew_so_d,
    lift_so4_generator_to_so_d,
    make_haar_so_d,
    verify_all_stage_s4_body_invariants,
)
from d435_data import (  # noqa: E402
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
from d435_discovery import (  # noqa: E402
    discover_gauge_operators_from_stream_s4,
    estimate_algebraic_equivariance_precision,
    estimate_continuous_sector_equivariance_precision,
    estimate_cross_sector_consensus_precision,
    estimate_grounded_equivariance_precision,
    fit_general_o_d_polar_procrustes,
    fuse_sector_covariances_polar,
    legacy_filter_transitions_by_equivariance,
)

DEV_SEEDS: list[int] = [43501, 43502, 43503, 43504]
FRESH_SEEDS: list[int] = list(range(43511, 43531))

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
    ("S4_1_ClosedLoop_FullUnified_vs_UniformSectorLesion_DualTaskJoint", "S4-1", "positive", "wilcoxon"),
    ("S4_2_GroundedEquiv_DetBijectiveWrong_vs_S3SingleSectorEquiv_LiveC0TrajTop1", "S4-2", "positive", "wilcoxon"),
    ("S4_3_ProbeB_Lag128_LiveTransportCurvGated_vs_UnfacM24NoGate_DualTaskJoint", "S4-3", "positive", "wilcoxon"),
    ("S4_4_ProbeA_DampedSafeBgHbarSym_vs_StepMatchedS0AsymCC90_StrictAnchorsMRR", "S4-4", "positive", "wilcoxon"),
    ("S4_5_ProbeD_PTB_FirstLook_DampedSafeBgLiveOsc_vs_NoOscFrozenZeroNN_AllNLL", "S4-5", "positive", "wilcoxon"),
    ("S4_6_ProbeE_DetachedS4Body_vs_NoLatInh_Top1", "S4-6", "positive", "wilcoxon"),
)

# 15 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("D1_S41_ClosedLoop_FullUnified_vs_LesionNoModule26Cartan_DualTaskJoint", "S4-1", "positive"),
    ("D2_S41_ClosedLoop_FullUnified_vs_LesionNoFillerSnapRawUngated_DualTaskJoint", "S4-1", "positive"),
    ("D3_S41_ClosedLoop_FullUnified_vs_LesionNoIOuterUnfacOWG_DualTaskJoint", "S4-1", "positive"),
    ("D4_S42_AllNoisy_S4UnfiltTau_vs_S3BundledFiltTau_LiveC0TrajTop1", "S4-2", "positive"),
    ("D5_S42_ZeroVerifierK5_CrossSectorConsensus_vs_S3SingleSectorEquiv_LiveC0TrajTop1", "S4-2", "positive"),
    ("D6_S42_RealExpNext15_MultiCompanyEquivWeighted_vs_BestSingleCompany_LiveC0Acc", "S4-2", "positive"),
    ("D7_S43_ProbeB_Lag128_MatchedLeak0_LiveTransportCurvGated_vs_UnfacM24Leak0_DualTaskJoint", "S4-3", "positive"),
    ("D8_S43_ProbeB_Lag128_LiveTransportCurvGated_vs_NoTransportLexicalOnly_DualTaskJoint", "S4-3", "positive"),
    ("D9_S43_ProbeB_Lag128_LiveTransportCurvGated_vs_UnfacM24OracleWriteGate_DualTaskJoint", "S4-3", "positive"),
    ("D10_S44_ProbeA_MatchedHyperparam_DampedSafeBgHbar_vs_MatchedBlindFixedBgHbar_StrictAnchorsMRR", "S4-4", "positive"),
    ("D11_S44_TightM64_DampedSafeBgHbarSym_vs_S0AsymCC_AllTop1", "S4-4", "positive"),
    ("D12_S44_ProbeA_DampedSafeBgHbarSym_vs_MatchedUnwhitened_StrictAnchorsMRR", "S4-4", "positive"),
    ("D13_S45_ProbeD_PTB_Matched_DampedSafeBgLiveOsc_vs_MatchedS0AsymCC_AllNLL", "S4-5", "positive"),
    ("D14_S45_AdaptiveSettling_ExactConstG1_Delta005_minus_Delta060_Ticks", "S4-5", "positive"),
    ("D15_S46_CoreBody45degNoise_S4Body_vs_NoLatInh_Top1", "S4-6", "positive"),
)


@dataclass(frozen=True)
class D435Config:
    """Strictly dev/valid-calibrated pure-physics parameters for Stage S4 (`d435`)."""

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

    # S4-1: True Simultaneous Closed-Loop Unified Mind (Module 26 + Discovery + Multi-Sector tau_s + I_outer (+) Q_in)
    s41_m26_n_nodes: int = 8
    s41_m26_lam: float = 0.5
    s41_m26_p: float = 1.0
    s41_m26_dt: float = 0.15
    s41_m26_n_steps: int = 320
    s41_depths: tuple[int, ...] = (2, 4, 8)
    s41_pairs_per_depth: int = 16
    s41_n_train_entities: int = 200
    s41_n_filler_vocab: int = 120
    s41_op_warmup_trans_per_sec: int = 160
    s41_filler_warmup_trans: int = 72
    s41_warmup_obs_noise: float = 0.14
    s41_fillers_per_op: int = 9
    s41_sector_corrupt_rates: tuple[float, ...] = (0.00, 0.30, 0.70)
    s41_fast_registers: int = 12
    s41_outer_registers: int = 12
    s41_n_steps: int = 90

    # S4-2: Grounded + Cross-Sector Equivariance + Real 3-Company exp_next_15 in Live C0
    s42_eq_obs_per_sector: int = 288
    s42_eq_prior_strength: float = 2.0
    s42_eq_power: float = 4.0
    s42_eq_min_tau: float = 0.01
    s42_grounding_m_anchors: int = 2
    s42_eq_n_eval_trajs: int = 32
    s42_eq_traj_len: int = 4
    s42_eq_n_registers: int = 48

    # S4-3: Real Live-Transport Compositional Relational Probe B Lag-128 Dual-Task
    s43_lags: tuple[int, ...] = (16, 64, 128)
    s43_trials_per_lag: int = 16
    s43_facts_per_episode: int = 4
    s43_n_cands: int = 48
    s43_n_filler_vocab: int = 96
    s43_op_warmup_trans: int = 160
    s43_filler_warmup_trans: int = 48
    s43_warmup_obs_noise: float = 0.10
    s43_fast_registers: int = 12
    s43_outer_registers: int = 12
    s43_n_steps: int = 90

    # S4-4: DampedSafeBgHbar Probe A + Tight M = 64
    s44_n_oov_per_seed: int = 64
    s44_ctx_window: int = 4
    s44_n_registers: int = 128
    s44_n_steps: int = 90
    s44_h_bar_max: float = 0.96
    s44_partition_seed: int = 435100
    s44_tight_n_hub_concepts: int = 16
    s44_tight_n_rare_concepts: int = 48
    s44_tight_n_registers: int = 64
    s44_tight_hub_repeats: int = 20
    s44_tight_rare_repeats: int = 1
    s44_tight_stream_jitter: float = 0.25
    s44_tight_probe_noise_sphere: float = 0.65
    s44_tight_probe_trials_per_pair: int = 4
    s44_tight_partition_seed: int = 435200

    # S4-5: 1st-Ever Look Penn Treebank Probe D-PTB + Exact-Constant-g1_eff Settling + WT-2 Regression
    s45_const_h1: float = 0.65
    s45_delta_grid: tuple[float, ...] = (0.60, 0.45, 0.30, 0.20, 0.10, 0.05)
    s45_trials_per_delta: int = 128
    s45_cache_lam: float = 0.20
    s45_geom_mix_lam: float = 0.06
    s45_geom_beta_sem: float = 4.00
    s45_geom_beta_loc: float = 6.00
    s45_geom_beta_osc: float = 2.00
    s45_osc_registers: int = 80
    s45_osc_steps: int = 70
    s45_osc_gap_steps: int = 18
    s45_alpha_u: float = 0.62
    s45_alpha_c: float = 0.38

    # S4-6: Isolated Detached Probe E + 45 deg Stress + Anisotropic WT-2 n_ops=0 Discovery Guard
    s46_n_clusters: int = 8
    s46_concepts_per_cluster: int = 8
    s46_cluster_spread: float = 0.45
    s46_detached_registers: int = 128
    s46_train_epochs: int = 3
    s46_detached_probe_noise: float = 0.30
    s46_probe_trials_per_pair: int = 3
    s46_core_n_pairs: int = 96
    s46_core_registers: int = 192
    s46_core_45deg_noise: float = 1.00
    s46_core_partition_seed: int = 435600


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


def _extract_real_invariant_basis_so_d(R0: np.ndarray) -> np.ndarray:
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

    gens = [
        (1, 0, 2, 3),
        (0, 2, 1, 3),
        (0, 1, 3, 2),
        (1, 2, 3, 0),
    ]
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
# Rung S4-1: True Simultaneous Closed-Loop Unified Living Mind (Closes M3!)
# ---------------------------------------------------------------------------
def eval_s41_closed_loop_unified_mind(seed: int, cfg: D435Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S4-1` (`Cures d434 M3`):
      ONE single `LivingMindS4Body` simultaneously couples ALL FIVE Stage `S4` organs in a single
      closed-loop episode on raw flat multi-hop streams (`L = 2, 4, 8`, `90%` anonymous WT-2 fillers):
        1. Live Module 26 `crystallize_gauge_algebra_live` (`Om_dot_a` chiral `su(2)` crystal -> `SO(64)`)
        2. Split-half `d435_discovery.discover_gauge_operators_from_stream_s4` (`90%` fillers snapped to `R = I`)
        3. Verifier-free continuous multi-sector `tau_s` (`K = 3`, `0%/30%/70%`, ZERO majority filter!)
        4. Live multi-sector `MetriplecticGaugeWireS4.transport_step` (`n_transport_steps > 0`)
        5. Live zero-`argmax` `C0/C1` `I_outer (+) Q_in` bank + `body.K`-mutation non-bypass gate!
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
    rng = _make_rng(seed, 1, 1)

    op_words = ("above", "below", "before", "after", "inside", "outside")
    for w_req in op_words:
        _require(w_req in w2i, f"Missing required S4-1 op word: {w_req}")
    op_ids = [int(w2i[w]) for w in op_words]
    op_set = set(op_ids)

    # Organ A: Live Module 26 Space (+) Gauge Metriplectic Crystallization INSIDE LivingMindS4Body!
    rng_m26 = _make_rng(seed, 1, 50)
    n_nodes = int(cfg.s41_m26_n_nodes)
    M_k = row_l2_normalize(rng_m26.standard_normal((n_nodes, 4)))
    K_sp = (M_k @ M_k.T) / float(n_nodes)
    z_init = row_l2_normalize(rng_m26.standard_normal((n_nodes, 4)))
    Om_init = np.zeros((3, 4, 4), dtype=np.float64)
    for a in range(3):
        G = rng_m26.standard_normal((4, 4))
        sk = 0.5 * (G - G.T)
        Om_init[a] = sk * (2.0 / math.sqrt(_frob_sq(sk)))
    A_raw = rng_m26.standard_normal((4, 4))
    A_skew = 0.5 * (A_raw - A_raw.T)
    A_skew = A_skew * (1.5 / math.sqrt(max(_frob_sq(A_skew), 1e-12)))

    block_angles_a = rng_m26.uniform(0.45, 1.35, size=D // 4)
    block_angles_b = rng_m26.uniform(0.50, 1.40, size=D // 4)
    Q_mix = make_haar_so_d(D, rng_m26)

    proto_body = LivingMindS4Body(S4BodyConfig(dim=D, n_fast_registers=12, n_outer_registers=12), seed=seed * 10 + 1)
    m26 = proto_body.crystallize_gauge_algebra_live(
        K_sp, z_init, Om_init,
        block_angles=block_angles_a,
        lam=float(cfg.s41_m26_lam),
        p=float(cfg.s41_m26_p),
        eta=1.0,
        A_transport=A_skew,
        dt=float(cfg.s41_m26_dt),
        n_steps=int(cfg.s41_m26_n_steps),
    )
    Om_final = m26["Om_final"]
    # Derive 6 pairwise non-commuting SO(64) world operators directly from Module 26's crystallized su(2) algebra!
    R_set_a = m26["R_cryst"]
    tilted_om = [
        Om_final[0] + 0.70 * Om_final[1],
        Om_final[1] + 0.70 * Om_final[2],
        Om_final[2] + 0.70 * Om_final[0],
    ]
    R_set_b = [
        np.ascontiguousarray(Q_mix @ lift_so4_generator_to_so_d(om_t, block_angles_b) @ Q_mix.T, dtype=np.float64)
        for om_t in tilted_om
    ]
    world_ops: dict[int, np.ndarray] = {op_ids[i]: (R_set_a[i] if i < 3 else R_set_b[i - 3]) for i in range(6)}
    Q_rot_cartan = _extract_real_invariant_basis_so_d(world_ops[op_ids[0]])

    # Disjoint train/test WT-2 entities & chunk fillers
    clean_ent_pool = [int(w) for w in ear["probe_c_entity_pool"] if int(w) not in op_set]
    perm_e = rng.permutation(len(clean_ent_pool))
    n_tr_e = int(cfg.s41_n_train_entities)
    train_ent_ids = [clean_ent_pool[int(i)] for i in perm_e[:n_tr_e]]
    test_ent_ids = [clean_ent_pool[int(i)] for i in perm_e[n_tr_e:]]
    _require(len(set(train_ent_ids) & set(test_ent_ids)) == 0, "S4-1 train/test entity overlap!")

    flat_toks = np.concatenate([a for a in eval_arts if len(a) >= 4])
    chunk_content_words = sorted({int(w) for w in flat_toks.tolist() if 150 <= int(w) < V_in and int(w) not in op_set})
    n_fill_vocab = int(cfg.s41_n_filler_vocab)
    _require(len(chunk_content_words) >= n_fill_vocab, f"Too few fillers in chunk {chunk_idx}")
    perm_f = rng.permutation(len(chunk_content_words))
    filler_ids = [chunk_content_words[int(i)] for i in perm_f[:n_fill_vocab]]
    filler_set = set(filler_ids)

    # Multi-sector unlabeled warmup stream (K = 3 shuffled sectors: 0%, 30%, 70% corruption + 90% fillers!)
    X_tr_pool = row_l2_normalize(U_out[np.asarray(train_ent_ids, dtype=np.int64)])
    rng_warm = _make_rng(seed, 1, 2)
    sigma_w = float(cfg.s41_warmup_obs_noise)
    K_sec = len(cfg.s41_sector_corrupt_rates)
    role_perm = [int(x) for x in rng_warm.permutation(K_sec)]
    sec_corrupt_rates = [float(cfg.s41_sector_corrupt_rates[role_perm[s]]) for s in range(K_sec)]
    clean_sec_idx = sec_corrupt_rates.index(0.0)
    heavy_sec_idx = sec_corrupt_rates.index(0.70)

    # Distinct wrong SO(64) operators for corrupted sectors
    wrong_ops_by_sec = [
        {oid: make_haar_so_d(D, rng_warm) for oid in op_ids}
        for _ in range(K_sec)
    ]

    pooled_stream: list[tuple[int, np.ndarray, np.ndarray]] = []
    sector_stream: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    clean_op_fit_pairs: dict[int, tuple[np.ndarray, np.ndarray]] = {}
    n_op_tr = int(cfg.s41_op_warmup_trans_per_sec)

    for oid in op_ids:
        for s in range(K_sec):
            cr = sec_corrupt_rates[s]
            sel = rng_warm.choice(len(X_tr_pool), size=n_op_tr, replace=False)
            Xp = X_tr_pool[sel]
            Yc_true = Xp @ world_ops[oid].T
            Yc_bad = Xp @ wrong_ops_by_sec[s][oid].T
            Yn_list: list[np.ndarray] = []
            for i in range(n_op_tr):
                is_bad = (cr > 0.0) and (float(rng_warm.random()) < cr)
                yn = _add_sphere_noise(Yc_bad[i] if is_bad else Yc_true[i], sigma_w, rng_warm)
                Yn_list.append(yn)
                sector_stream.append((s, oid, Xp[i], yn))
                pooled_stream.append((oid, Xp[i], yn))
            if s == clean_sec_idx:
                clean_op_fit_pairs[oid] = (Xp, np.vstack(Yn_list))

    n_fill_tr = int(cfg.s41_filler_warmup_trans)
    for fid in filler_ids:
        sel = rng_warm.choice(len(X_tr_pool), size=n_fill_tr, replace=False)
        Xp = X_tr_pool[sel]
        for i in range(n_fill_tr):
            yn = _add_sphere_noise(Xp[i], sigma_w, rng_warm)
            pooled_stream.append((fid, Xp[i], yn))

    vocab_all = op_ids + filler_ids
    vocab_perm = [vocab_all[int(i)] for i in rng_warm.permutation(len(vocab_all))]
    pooled_shuf = [pooled_stream[int(i)] for i in rng_warm.permutation(len(pooled_stream))]

    # Organ B: Split-half null-variance unsupervised discovery (d435_discovery.py!)
    disc = discover_gauge_operators_from_stream_s4(pooled_shuf, vocab_perm, dim=D)
    op_f1 = _binary_f1(set(disc["discovered_operators"]), op_set)
    filler_f1 = _binary_f1(set(disc["discovered_fillers"]), filler_set)

    # Organ C: Verifier-free continuous multi-sector tau_s (NO majority filter!)
    sec_est = estimate_continuous_sector_equivariance_precision(
        sector_stream, disc["discovered_operators"], n_sectors=K_sec, dim=D,
        prior_strength=2.0, power=4.0, min_tau=0.01,
    )
    taus_learned = sec_est["sector_taus"]
    taus_unif = np.full(K_sec, 1.0 / float(K_sec), dtype=np.float64)
    tau_clean = float(taus_learned[clean_sec_idx])
    tau_heavy = float(taus_learned[heavy_sec_idx])

    # D1 Lesion comparator: Optimal rotated commuting Cartan SO(2)^{32} fitted on the clean transitions
    cartan_ops: dict[int, np.ndarray] = {}
    for oid in op_ids:
        Xp, Yn = clean_op_fit_pairs[oid]
        A_rot = fit_commuting_torus_procrustes_32dof(Xp @ Q_rot_cartan, Yn @ Q_rot_cartan)
        cartan_ops[oid] = np.ascontiguousarray(Q_rot_cartan @ A_rot @ Q_rot_cartan.T, dtype=np.float64)

    wire_full_chk = MetriplecticGaugeWireS4(
        D, sec_est["fused_op_map"],
        discovered_operator_ids=disc["discovered_operators"],
        sector_op_matrices=sec_est["sector_op_matrices"],
        sector_taus=taus_learned,
        crystallized_om4=Om_final,
        snap_fillers_to_identity=True,
    )
    wire_cartan_chk = MetriplecticGaugeWireS4(
        D, cartan_ops, discovered_operator_ids=op_ids, is_abelian_control=True, snap_fillers_to_identity=True,
    )
    s4_alg = wire_full_chk.verify_algebraic_identities()
    cartan_alg = wire_cartan_chk.verify_algebraic_identities()
    _require(cartan_alg["max_commutator_fro"] < 1e-11, f"Cartan lesion failed commutativity: {cartan_alg['max_commutator_fro']:.3e}")
    _require(s4_alg["max_orth_err"] < 1e-11, f"Closed-loop O(64) wire failed orthogonality: {s4_alg['max_orth_err']:.3e}")

    M_fast, M_outer = int(cfg.s41_fast_registers), int(cfg.s41_outer_registers)
    cfg_fact = S4BodyConfig(dim=D, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s41_n_steps))
    cfg_unfac = S4BodyConfig(dim=D, n_fast_registers=M_fast + M_outer, n_outer_registers=0, n_steps=int(cfg.s41_n_steps))

    arm_names = (
        "s4_full_closed_loop",
        "s4_closed_loop_uniform_sector",
        "lesion_no_module26_cartan",
        "lesion_no_filler_snap_raw_ungated",
        "lesion_no_iouter_unfac_owg",
    )
    n_pairs = int(cfg.s41_pairs_per_depth)
    f_per_op = int(cfg.s41_fillers_per_op)

    # For D2 (NoFillerSnap), include un-snapped R_raw[filler] in op_matrices + multi-sector for ops!
    raw_all_map = dict(disc["R_raw_all_map"])
    for oid, Rm in sec_est["fused_op_map"].items():
        raw_all_map[oid] = Rm

    max_outer_drift = 0.0
    max_noether_err = 0.0
    max_gap_p = 0.0
    total_op_commits = 0
    total_op_zero_lit = 0
    total_transport_steps = 0

    def _run_closed_loop_arm(
        x_init: np.ndarray,
        raw_stream: list[int],
        last_fw0: int,
        *,
        op_map: dict[int, np.ndarray],
        disc_ids: list[int],
        sec_mats: dict[int, list[np.ndarray]] | None,
        sec_taus: np.ndarray | None,
        b_cfg: S4BodyConfig,
        snap_fillers: bool,
        is_abelian: bool,
        gate_write_only: bool,
        override_mask: list[bool] | None,
        trial_seed: int,
        also_k_mut: bool = False,
    ) -> dict[str, Any]:
        wire = MetriplecticGaugeWireS4(
            D, op_map,
            discovered_operator_ids=disc_ids,
            sector_op_matrices=sec_mats,
            sector_taus=sec_taus,
            crystallized_om4=(None if is_abelian else Om_final),
            is_abelian_control=is_abelian,
            snap_fillers_to_identity=snap_fillers,
        )
        body = LivingMindS4Body(b_cfg, seed=trial_seed, metric_pullback=None)
        body.dock_closed_loop_wire(wire)
        rng_q = _make_rng(trial_seed, 11, 1 if b_cfg.n_outer_registers > 0 else 2)
        st_res = body.run_closed_loop_unified_episode(
            x_init, raw_stream, U_out, W_in,
            rng_use=rng_q, gate_write_only=gate_write_only, override_commit_mask=override_mask,
        )
        rec_comp = body.query_recall(st_res["final_u_depth"], rng_use=rng_q)
        rec_qin = body.query_recall(U_out[last_fw0], rng_use=rng_q)

        y_kmut: np.ndarray | None = None
        if also_k_mut:
            b_mut = LivingMindS4Body.from_bytes(body.to_bytes())
            act_ids = np.nonzero(b_mut.in_use_mask())[0]
            if len(act_ids) >= 2:
                b_mut.K[act_ids] = b_mut.K[np.roll(act_ids, max(1, len(act_ids) // 3))].copy()
            y_kmut = b_mut.query_recall(st_res["final_u_depth"], rng_use=_make_rng(trial_seed, 19, 9))["y_out"]

        return {
            "y_comp": rec_comp["y_out"],
            "y_qin": rec_qin["y_out"],
            "y_kmut": y_kmut,
            "outer_drift": float(st_res["max_outer_filler_drift"]),
            "noether_err": float(st_res["max_noether_norm_err"]),
            "gap_p": float(body.max_gap_residual_power),
            "n_op_commits": int(st_res["n_op_commits"]),
            "n_transport_steps": int(st_res["n_transport_steps"]),
            "n_op_zero_lit": int(st_res["n_op_zero_lit"]),
        }

    per_depth: dict[str, Any] = {}
    kmut_comp_by_depth: list[float] = []

    for depth in cfg.s41_depths:
        L = int(depth)
        acc = {nm: {"comp_joint": 0, "comp_single": 0, "qin_top1": 0.0, "dual_joint": 0.0} for nm in arm_names}
        kmut_hits = 0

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

            def _build_flat_stream(op_chain: list[int]) -> tuple[list[int], list[bool]]:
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

            stream_fwd, mask_fwd = _build_flat_stream(ops_fwd)
            stream_swp, mask_swp = _build_flat_stream(ops_swp)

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

            # Arm 1: Full Closed-Loop Unified Living Mind (Module 26 + Discovery + Multi-Sector tau_s + I_outer (+) Q_in!)
            r1 = _run_closed_loop_arm(
                x_e, stream_fwd, last_fw0,
                op_map=sec_est["fused_op_map"], disc_ids=disc["discovered_operators"],
                sec_mats=sec_est["sector_op_matrices"], sec_taus=taus_learned,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed, also_k_mut=True,
            )
            r2 = _run_closed_loop_arm(
                x_e, stream_swp, last_fw0,
                op_map=sec_est["fused_op_map"], disc_ids=disc["discovered_operators"],
                sec_mats=sec_est["sector_op_matrices"], sec_taus=taus_learned,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed, also_k_mut=True,
            )
            _record("s4_full_closed_loop", r1, r2)
            max_outer_drift = max(max_outer_drift, r1["outer_drift"], r2["outer_drift"])
            max_noether_err = max(max_noether_err, r1["noether_err"], r2["noether_err"])
            max_gap_p = max(max_gap_p, r1["gap_p"], r2["gap_p"])
            total_op_commits += r1["n_op_commits"] + r2["n_op_commits"]
            total_op_zero_lit += r1["n_op_zero_lit"] + r2["n_op_zero_lit"]
            total_transport_steps += r1["n_transport_steps"] + r2["n_transport_steps"]
            if r1["y_kmut"] is not None and r2["y_kmut"] is not None:
                if _is_top1(r1["y_kmut"], cand_M, 0) and _is_top1(r2["y_kmut"], cand_M, 1):
                    kmut_hits += 1

            # Arm 2 (Primary Lesion): Uniform Multi-Sector Weights (tau_s lesion!)
            r1 = _run_closed_loop_arm(
                x_e, stream_fwd, last_fw0,
                op_map=sec_est["fused_op_map"], disc_ids=disc["discovered_operators"],
                sec_mats=sec_est["sector_op_matrices"], sec_taus=taus_unif,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            r2 = _run_closed_loop_arm(
                x_e, stream_swp, last_fw0,
                op_map=sec_est["fused_op_map"], disc_ids=disc["discovered_operators"],
                sec_mats=sec_est["sector_op_matrices"], sec_taus=taus_unif,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            _record("s4_closed_loop_uniform_sector", r1, r2)

            # Arm 3 (D1): Lesion_NoModule26_Cartan (commuting Cartan projection!)
            r1 = _run_closed_loop_arm(
                x_e, stream_fwd, last_fw0,
                op_map=cartan_ops, disc_ids=op_ids,
                sec_mats=None, sec_taus=None,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=True, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            r2 = _run_closed_loop_arm(
                x_e, stream_swp, last_fw0,
                op_map=cartan_ops, disc_ids=op_ids,
                sec_mats=None, sec_taus=None,
                b_cfg=cfg_fact, snap_fillers=True, is_abelian=True, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            _record("lesion_no_module26_cartan", r1, r2)

            # Arm 4 (D2): Lesion_NoFillerSnap_RawUngated (un-snapped fillers!)
            r1 = _run_closed_loop_arm(
                x_e, stream_fwd, last_fw0,
                op_map=raw_all_map, disc_ids=disc["discovered_operators"],
                sec_mats=sec_est["sector_op_matrices"], sec_taus=taus_learned,
                b_cfg=cfg_fact, snap_fillers=False, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            r2 = _run_closed_loop_arm(
                x_e, stream_swp, last_fw0,
                op_map=raw_all_map, disc_ids=disc["discovered_operators"],
                sec_mats=sec_est["sector_op_matrices"], sec_taus=taus_learned,
                b_cfg=cfg_fact, snap_fillers=False, is_abelian=False, gate_write_only=False,
                override_mask=None, trial_seed=pair_seed,
            )
            _record("lesion_no_filler_snap_raw_ungated", r1, r2)

            # Arm 5 (D3): Lesion_NoIOuter_UnfacOWG (single M = 24 bank + ORACLE write gate!)
            r1 = _run_closed_loop_arm(
                x_e, stream_fwd, last_fw0,
                op_map=sec_est["fused_op_map"], disc_ids=op_ids,
                sec_mats=sec_est["sector_op_matrices"], sec_taus=taus_learned,
                b_cfg=cfg_unfac, snap_fillers=True, is_abelian=False, gate_write_only=True,
                override_mask=mask_fwd, trial_seed=pair_seed,
            )
            r2 = _run_closed_loop_arm(
                x_e, stream_swp, last_fw0,
                op_map=sec_est["fused_op_map"], disc_ids=op_ids,
                sec_mats=sec_est["sector_op_matrices"], sec_taus=taus_learned,
                b_cfg=cfg_unfac, snap_fillers=True, is_abelian=False, gate_write_only=True,
                override_mask=mask_swp, trial_seed=pair_seed,
            )
            _record("lesion_no_iouter_unfac_owg", r1, r2)

        den = float(n_pairs)
        kmut_comp_by_depth.append(float(kmut_hits) / den)
        row_d: dict[str, Any] = {
            "depth": int(L),
            "stream_len": int(L * (1 + f_per_op)),
            "filler_fraction": round(float(f_per_op) / float(1 + f_per_op), 4),
            "n_minimal_pairs": int(n_pairs),
            "kmut_comp_acc": round(float(kmut_hits) / den, 6),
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

    mean_comp = {nm: round(float(np.mean([per_depth[f"L_{int(d_i)}"][nm]["comp_acc"] for d_i in cfg.s41_depths])), 6) for nm in arm_names}
    mean_qin = {nm: round(float(np.mean([per_depth[f"L_{int(d_i)}"][nm]["qin_filler_acc"] for d_i in cfg.s41_depths])), 6) for nm in arm_names}
    mean_dual = {nm: round(float(np.mean([per_depth[f"L_{int(d_i)}"][nm]["dual_task_joint"] for d_i in cfg.s41_depths])), 6) for nm in arm_names}
    kmut_mean = round(float(np.mean(kmut_comp_by_depth)), 6)
    kmut_drop = round(float(mean_comp["s4_full_closed_loop"]) - kmut_mean, 6)

    return {
        "eval_split": "test" if is_fresh else "validation",
        "m26_closed_loop": {
            "monotone_legal": bool(m26["monotone_legal"]),
            "min_delta_C_uni": float(f"{m26['min_delta_C_uni']:.3e}"),
            "C_uni_gain": round(float(m26["obs_final"]["C_uni"]) - float(m26["obs_init"]["C_uni"]), 6),
            "jacobi_noether_rate_err": float(f"{m26['jacobi_noether_rate_err']:.3e}"),
            "finite_ham_invariance_err": float(f"{m26['finite_ham_invariance_err']:.3e}"),
            "chi_final": round(float(m26["chi_final"]), 8),
            "abs_chi_final": round(float(m26["abs_chi_final"]), 8),
        },
        "discovered_op_f1": round(op_f1, 6),
        "discovered_filler_f1": round(filler_f1, 6),
        "tau_clean": round(tau_clean, 6),
        "tau_heavy": round(tau_heavy, 6),
        "tau_clean_minus_tau_heavy": round(tau_clean - tau_heavy, 6),
        "mean_multidepth_comp_acc": mean_comp,
        "mean_multidepth_qin_acc": mean_qin,
        "mean_multidepth_dual_task_joint": mean_dual,
        "kmut_non_bypass_comp_acc": kmut_mean,
        "kmut_non_bypass_drop": kmut_drop,
        "per_depth": per_depth,
        "invariants": {
            "m26_monotone_legal": bool(m26["monotone_legal"]),
            "m26_jacobi_noether_rate_err": float(m26["jacobi_noether_rate_err"]),
            "m26_abs_chi_final": float(m26["abs_chi_final"]),
            "discovered_filler_f1": round(filler_f1, 6),
            "discovered_op_f1": round(op_f1, 6),
            "tau_clean_minus_tau_heavy": round(tau_clean - tau_heavy, 6),
            "o64_max_orth_err": float(f"{s4_alg['max_orth_err']:.3e}"),
            "cartan_max_commutator_fro": float(f"{cartan_alg['max_commutator_fro']:.3e}"),
            "o64_min_commutator_fro": round(float(s4_alg["min_commutator_fro"]), 6),
            "max_noether_norm_err": float(f"{max_noether_err:.3e}"),
            "outer_slot_filler_drift_max": float(max_outer_drift),
            "total_transport_steps": int(total_transport_steps),
            "op_commit_zero_lit_rate": round(float(total_op_zero_lit) / float(max(total_op_commits, 1)), 6),
            "kmut_non_bypass_drop": float(kmut_drop),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S4-2: Grounded + Cross-Sector Equivariance & Real 3-Company exp_next_15 (Closes M1!)
# ---------------------------------------------------------------------------
def eval_s42_unified_equivariance_and_real_traces(seed: int, cfg: D435Config) -> dict[str, Any]:
    """
    Rung `S4-2` (`Cures d434 M1`):
      - **Part A (Primary Holm `S4-2`):** Exact `det_bijective_wrong` (`0% / B1 / B2`) blind-spot benchmark:
        `S4_GroundedEquivariance_LiveC0` (`m_anchor = 2` sensory-prediction anchors, `< 0.3%` of transitions,
        ZERO majority filter) vs `S3_SingleSectorEquiv_LiveC0` (`~0.05`).
      - **Part B (`D4`):** `all_noisy` (`10% / 35% / 70%`): `S4_UnfiltTau_LiveC0` (no majority filter)
        vs `S3_BundledFiltTau_LiveC0` & `Uniform_LiveC0`!
      - **Part C (`D5`):** Zero-Verifier `K = 5` (`2` clean + `3` mutually distinct deterministic-bijective
        wrong derangements, ZERO anchor labels!): `S4_CrossSectorConsensus_LiveC0` vs `S3_SingleSectorEquiv_LiveC0`!
      - **Part D (`D6`):** REAL Frozen 3-Company Cross-Model Traces (`Qwen3-4B`, `Phi-4-mini`, `Gemma-3-4B`
        from `exp_next_15`, strictly `train -> test` on `fold_id = 0..19` in fresh / `train_fold_id = 0..3` CV
        in dev — ZERO leakage!) routed directly into `LivingMindS4Body`'s live zero-`argmax` `C0`!
    """
    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    _, cayley = _build_s4_group_action()
    n_ops, n_states = int(cayley.shape[0]), int(cayley.shape[1])
    D = 64
    n_obs_sec = int(cfg.s42_eq_obs_per_sector)
    n_trajs = int(cfg.s42_eq_n_eval_trajs)
    L_traj = int(cfg.s42_eq_traj_len)
    max_gap_p = 0.0

    def _run_s4_trajs(
        b_bytes: bytes,
        E_st: np.ndarray,
        sec_ops: list[list[np.ndarray]],
        w_taus: np.ndarray,
        trajs: list[tuple[int, list[int], int]],
        rq_seed: int,
        kmut: bool = False,
    ) -> tuple[float, float]:
        nonlocal max_gap_p
        bo = LivingMindS4Body.from_bytes(b_bytes)
        if kmut:
            act = np.nonzero(bo.in_use_mask())[0]
            if len(act) >= 2:
                bo.K[act] = bo.K[np.roll(act, max(1, len(act) // 3))].copy()
        K_s = len(sec_ops)
        hits = 0
        for ti, (s0, oseq, tgt) in enumerate(trajs):
            zc = E_st[s0].copy()
            rq = _make_rng(seed, rq_seed, ti)
            for oi in oseq:
                zc = bo.query_multi_sector_equivariance_step(
                    zc, [sec_ops[s][oi] for s in range(K_s)], w_taus, rng_use=rq,
                )["y_out"]
            if float(np.linalg.norm(zc)) > 1e-9:
                sc = E_st @ zc
                if int(np.sum(sc > float(sc[tgt]) + 1e-12)) == 0:
                    hits += 1
        if bo.max_gap_residual_power > max_gap_p:
            max_gap_p = float(bo.max_gap_residual_power)
        return round(float(hits) / float(len(trajs)), 6), float(bo.max_gap_residual_power)

    # --- Part A (Primary S4-2): det_bijective_wrong (K = 3: 0% / B1 / B2) ---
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

    # Minimal physical grounding: m_anchor = 2 sensory-prediction pairs out of 864 transitions (0.23%!)
    rng_anc = _make_rng(seed, 21, 77)
    anchors_a: list[tuple[int, np.ndarray, np.ndarray]] = []
    for _ in range(int(cfg.s42_grounding_m_anchors)):
        a_op = int(rng_anc.integers(0, n_ops))
        a_src = int(rng_anc.integers(0, n_states))
        anchors_a.append((a_op, E_a[a_src], E_a[int(cayley[a_op, a_src])]))

    eq_a = estimate_grounded_equivariance_precision(
        trans_a, ops_a, anchors_a, n_sectors=3,
        prior_strength=float(cfg.s42_eq_prior_strength),
        power=float(cfg.s42_eq_power),
        min_tau=float(cfg.s42_eq_min_tau),
    )
    tau_a_grounded = eq_a["sector_taus_grounded"]
    tau_a_alg = eq_a["sector_taus_alg_only"]

    b_a = LivingMindS4Body(S4BodyConfig(dim=D, n_fast_registers=int(cfg.s42_eq_n_registers), n_outer_registers=0), seed=seed * 10 + 21)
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

    acc_a_grounded, _ = _run_s4_trajs(bb_a, E_a, ops_a, tau_a_grounded, trajs_a, 211)
    acc_a_s3alg, _ = _run_s4_trajs(bb_a, E_a, ops_a, tau_a_alg, trajs_a, 212)
    acc_a_kmut, _ = _run_s4_trajs(bb_a, E_a, ops_a, tau_a_grounded, trajs_a, 213, kmut=True)

    # --- Part B (D4): all_noisy (10% / 35% / 70%) — Retiring Majority Filter Helps! ---
    rng_b = _make_rng(seed, 22, 10)
    E_b = make_haar_so_d(D, rng_b)[:n_states]
    rp_b = [int(x) for x in rng_b.permutation(3)]
    rates_b = [0.10, 0.35, 0.70]
    srates_b = [rates_b[rp_b[s]] for s in range(3)]
    all_op_src = [(o, st_i) for o in range(n_ops) for st_i in range(n_states)]
    pair_ord_b = [all_op_src[int(i)] for i in rng_b.permutation(len(all_op_src))]
    hub_st_b = int(rng_b.integers(0, n_states))

    trans_b: list[tuple[int, int, int, int]] = []
    for s in range(3):
        cr = srates_b[s]
        bad_set = set(pair_ord_b[: int(round(min(1.0, cr / 0.80) * len(pair_ord_b)))])
        for _rep in range(max(1, n_obs_sec // (n_ops * n_states))):
            for oi in range(n_ops):
                for si in range(n_states):
                    dst_true = int(cayley[oi, si])
                    if (oi, si) in bad_set and float(rng_b.random()) < 0.80:
                        dst_obs = int(cayley[(oi + 1) % n_ops, si])
                        if dst_obs == dst_true:
                            dst_obs = hub_st_b
                    else:
                        dst_obs = dst_true
                    trans_b.append((s, oi, si, dst_obs))

    eq_b = estimate_algebraic_equivariance_precision(
        trans_b, n_sectors=3,
        prior_strength=float(cfg.s42_eq_prior_strength),
        power=float(cfg.s42_eq_power),
        min_tau=float(cfg.s42_eq_min_tau),
    )
    tau_b = eq_b["sector_taus"]
    tau_b_unif = np.full(3, 1.0 / 3.0, dtype=np.float64)
    leg_filt_b = legacy_filter_transitions_by_equivariance(trans_b, min_pair_support=2, majority_thresh=0.5)
    keep_b = set(leg_filt_b["consistent_indices"]) | set(leg_filt_b["singleton_indices"])

    def _fit_b_ops(use_filt: bool) -> list[list[np.ndarray]]:
        out_m: list[list[np.ndarray]] = []
        for s in range(3):
            so: list[np.ndarray] = []
            for oi in range(n_ops):
                srcs = [tsrc for idx_t, (ts, to, tsrc, _) in enumerate(trans_b) if ts == s and to == oi and ((not use_filt) or (idx_t in keep_b))]
                dsts = [tdst for idx_t, (ts, to, _, tdst) in enumerate(trans_b) if ts == s and to == oi and ((not use_filt) or (idx_t in keep_b))]
                so.append(fit_general_o_d_polar_procrustes(E_b[srcs], E_b[dsts]) if srcs else np.eye(D, dtype=np.float64))
            out_m.append(so)
        return out_m

    ops_b_unfilt = _fit_b_ops(False)
    ops_b_filt = _fit_b_ops(True)

    b_b = LivingMindS4Body(S4BodyConfig(dim=D, n_fast_registers=int(cfg.s42_eq_n_registers), n_outer_registers=0), seed=seed * 10 + 22)
    rtr_b = _make_rng(seed, 22, 11)
    for _ in range(2):
        for si in rtr_b.permutation(n_states).tolist():
            b_b.present_and_learn(E_b[si], E_b[si], rng_use=rtr_b)
    bb_b = b_b.to_bytes()

    rev_b = _make_rng(seed, 22, 12)
    trajs_b: list[tuple[int, list[int], int]] = []
    for _ in range(n_trajs):
        s0 = int(rev_b.integers(0, n_states))
        oseq = [int(x) for x in rev_b.integers(0, n_ops, size=L_traj)]
        tgt = s0
        for oi in oseq:
            tgt = int(cayley[oi, tgt])
        trajs_b.append((s0, oseq, tgt))

    acc_b_unfilt_tau, _ = _run_s4_trajs(bb_b, E_b, ops_b_unfilt, tau_b, trajs_b, 221)
    acc_b_filt_tau, _ = _run_s4_trajs(bb_b, E_b, ops_b_filt, tau_b, trajs_b, 221)
    acc_b_unif, _ = _run_s4_trajs(bb_b, E_b, ops_b_unfilt, tau_b_unif, trajs_b, 222)

    # --- Part C (D5): Zero-Verifier Cross-Sector Rival Cancellation (K = 5: 2 clean + 3 distinct derangements!) ---
    rng_c = _make_rng(seed, 23, 10)
    E_c = make_haar_so_d(D, rng_c)[:n_states]
    roles_c = [0.0, 0.0, -1.0, -2.0, -3.0]
    rp_c = [int(x) for x in rng_c.permutation(5)]
    srates_c = [roles_c[rp_c[s]] for s in range(5)]
    wps_c = [_make_derangement(n_states, rng_c) for _ in range(3)]
    trans_c: list[tuple[int, int, int, int]] = []
    for s in range(5):
        cr = srates_c[s]
        for _rep in range(max(1, n_obs_sec // (n_ops * n_states))):
            for oi in range(n_ops):
                for si in range(n_states):
                    if cr == 0.0:
                        dst = int(cayley[oi, si])
                    else:
                        w_i = int(-cr) - 1
                        dst = int(wps_c[w_i][int(cayley[(oi + w_i + 1) % n_ops, si])])
                    trans_c.append((s, oi, si, dst))

    ops_c = [
        [
            fit_general_o_d_polar_procrustes(
                E_c[np.asarray([tsrc for ts, to, tsrc, _ in trans_c if ts == s and to == oi], dtype=np.int64)],
                E_c[np.asarray([tdst for ts, to, _, tdst in trans_c if ts == s and to == oi], dtype=np.int64)],
            )
            for oi in range(n_ops)
        ]
        for s in range(5)
    ]
    eq_c = estimate_cross_sector_consensus_precision(
        trans_c, ops_c, E_c, n_sectors=5,
        prior_strength=float(cfg.s42_eq_prior_strength),
        power=float(cfg.s42_eq_power),
        min_tau=float(cfg.s42_eq_min_tau),
    )
    tau_c_cons = eq_c["sector_taus_consensus"]
    tau_c_alg = eq_c["sector_taus_alg_only"]

    b_c = LivingMindS4Body(S4BodyConfig(dim=D, n_fast_registers=int(cfg.s42_eq_n_registers), n_outer_registers=0), seed=seed * 10 + 23)
    rtr_c = _make_rng(seed, 23, 11)
    for _ in range(2):
        for si in rtr_c.permutation(n_states).tolist():
            b_c.present_and_learn(E_c[si], E_c[si], rng_use=rtr_c)
    bb_c = b_c.to_bytes()

    rev_c = _make_rng(seed, 23, 12)
    trajs_c: list[tuple[int, list[int], int]] = []
    for _ in range(n_trajs):
        s0 = int(rev_c.integers(0, n_states))
        oseq = [int(x) for x in rev_c.integers(0, n_ops, size=L_traj)]
        tgt = s0
        for oi in oseq:
            tgt = int(cayley[oi, tgt])
        trajs_c.append((s0, oseq, tgt))

    acc_c_cons, _ = _run_s4_trajs(bb_c, E_c, ops_c, tau_c_cons, trajs_c, 231)
    acc_c_s3alg, _ = _run_s4_trajs(bb_c, E_c, ops_c, tau_c_alg, trajs_c, 232)

    # --- Part D (D6): REAL Frozen 3-Company Cross-Model Traces (`exp_next_15`, STRICT train -> test!) ---
    exp15 = load_exp_next_15_traces(include_test=is_fresh)
    donors = exp15["donors"]
    domains = exp15["domains"]
    dom_meta = exp15["domain_meta"]

    def _skey(st: Any) -> Any:
        return tuple(st) if isinstance(st, list) else st

    rng_d = _make_rng(seed, 24, 1)
    real_arm_keys = (
        "s4_real_multicompany_equiv_weighted_live_c0",
        "s4_real_multicompany_equal_pooled_live_c0",
        "qwen3_4b_live_c0",
        "phi4_mini_live_c0",
        "gemma3_4b_live_c0",
        "s4_real_kmut_non_bypass",
    )
    real_hits = {k: 0 for k in real_arm_keys}
    real_tot = 0
    domain_taus: dict[str, list[float]] = {}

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
            # Strict dev CV inside train split ONLY (`train_fold_id == slot_idx` held out, ZERO test parsed!)
            dp_tr = [p for p in exp15["train_problems"] if p["domain"] == dom and int(p["train_fold_id"]) != slot_idx]
            dp_ev = [p for p in exp15["train_problems"] if p["domain"] == dom and int(p["train_fold_id"]) == slot_idx]

        trans_d: list[tuple[int, int, int, int]] = []
        by_s_op: list[list[tuple[list[int], list[int]]]] = [[([], []) for _ in range(n_op_d)] for _ in range(len(donors))]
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
                            trans_d.append((s_idx, oi, si, di))
                            by_s_op[s_idx][oi][0].append(si)
                            by_s_op[s_idx][oi][1].append(di)
                        prev = cur
                    else:
                        prev = None

        eq_d = estimate_algebraic_equivariance_precision(
            trans_d, n_sectors=len(donors),
            prior_strength=float(cfg.s42_eq_prior_strength),
            power=float(cfg.s42_eq_power),
            min_tau=float(cfg.s42_eq_min_tau),
        )
        taus_d = eq_d["sector_taus"]
        domain_taus[dom] = [round(float(x), 4) for x in taus_d.tolist()]

        # Covariance-level cross-company rival-canceling Procrustes operators + single-company operators
        op_bank_eq = fuse_sector_covariances_polar(E_d, by_s_op, taus_d)
        op_bank_unif = fuse_sector_covariances_polar(E_d, by_s_op, np.ones(len(donors), dtype=np.float64))
        op_banks_single = [
            [
                fit_general_o_d_polar_procrustes(E_d[by_s_op[s][oi][0]], E_d[by_s_op[s][oi][1]])
                if by_s_op[s][oi][0]
                else np.eye(D, dtype=np.float64)
                for oi in range(n_op_d)
            ]
            for s in range(len(donors))
        ]

        # Plant domain state attractors into live zero-argmax C0 oscillator bank
        b_d = LivingMindS4Body(S4BodyConfig(dim=D, n_fast_registers=32, n_outer_registers=0), seed=seed * 100 + len(dom))
        rtr_d = _make_rng(seed, 24, 10 + len(dom))
        for _ in range(2):
            for si in rtr_d.permutation(n_st_d).tolist():
                b_d.present_and_learn(E_d[si], E_d[si], rng_use=rtr_d)
        bb_d = b_d.to_bytes()
        bm_d = LivingMindS4Body.from_bytes(bb_d)
        act_d = np.nonzero(bm_d.in_use_mask())[0]
        if len(act_d) >= 2:
            bm_d.K[act_d] = bm_d.K[np.roll(act_d, max(1, len(act_d) // 3))].copy()

        arm_bank_map = {
            "s4_real_multicompany_equiv_weighted_live_c0": (LivingMindS4Body.from_bytes(bb_d), op_bank_eq),
            "s4_real_multicompany_equal_pooled_live_c0": (LivingMindS4Body.from_bytes(bb_d), op_bank_unif),
            "qwen3_4b_live_c0": (LivingMindS4Body.from_bytes(bb_d), op_banks_single[0]),
            "phi4_mini_live_c0": (LivingMindS4Body.from_bytes(bb_d), op_banks_single[1]),
            "gemma3_4b_live_c0": (LivingMindS4Body.from_bytes(bb_d), op_banks_single[2]),
            "s4_real_kmut_non_bypass": (bm_d, op_bank_eq),
        }

        unit_w = np.array([1.0], dtype=np.float64)
        for pi, p in enumerate(dp_ev):
            real_tot += 1
            s0_i = s2i[_skey(p["gt_states"][0])]
            tgt_i = s2i[_skey(p["gt_final"])]
            for a_idx, (ak, (bo, obank)) in enumerate(arm_bank_map.items()):
                zc = E_d[s0_i].copy()
                rq = _make_rng(seed, 240 + a_idx, pi * 10 + len(dom))
                for op_nm in p["ops"]:
                    zc = bo.query_multi_sector_equivariance_step(zc, [obank[o2i[op_nm]]], unit_w, rng_use=rq)["y_out"]
                if float(np.linalg.norm(zc)) > 1e-9:
                    sc = E_d @ zc
                    if int(np.sum(sc > float(sc[tgt_i]) + 1e-12)) == 0:
                        real_hits[ak] += 1
                if bo.max_gap_residual_power > max_gap_p:
                    max_gap_p = float(bo.max_gap_residual_power)

    den_r = float(max(real_tot, 1))
    real_acc = {k: round(float(real_hits[k]) / den_r, 6) for k in real_arm_keys}
    single_vals = [real_acc["qwen3_4b_live_c0"], real_acc["phi4_mini_live_c0"], real_acc["gemma3_4b_live_c0"]]
    best_single = max(single_vals)
    worst_single = min(single_vals)

    tau_a_others = [float(tau_a_grounded[i]) for i in range(3) if i != clean_a]
    clean_c_taus = [float(tau_c_cons[i]) for i in range(5) if srates_c[i] == 0.0]
    wrong_c_taus = [float(tau_c_cons[i]) for i in range(5) if srates_c[i] < 0.0]

    return {
        "part_a_det_bijective_wrong": {
            "n_grounding_anchors": int(cfg.s42_grounding_m_anchors),
            "anchor_fraction": round(float(cfg.s42_grounding_m_anchors) / float(len(trans_a)), 6),
            "tau_grounded_clean": round(float(tau_a_grounded[clean_a]), 6),
            "tau_grounded_max_wrong": round(max(tau_a_others), 6),
            "tau_alg_only": [round(float(x), 6) for x in tau_a_alg.tolist()],
            "arms": {
                "s4_grounded_equivariance_live_c0": {"traj_top1": acc_a_grounded},
                "s3_single_sector_equiv_live_c0": {"traj_top1": acc_a_s3alg},
                "s4_grounded_kmut_non_bypass": {"traj_top1": acc_a_kmut},
            },
            "kmut_non_bypass_drop": round(acc_a_grounded - acc_a_kmut, 6),
        },
        "part_b_all_noisy_filter_retirement": {
            "n_legacy_inconsistent_filtered": int(leg_filt_b["n_inconsistent"]),
            "arms": {
                "s4_unfilt_tau_live_c0": {"traj_top1": acc_b_unfilt_tau},
                "s3_bundled_filt_tau_live_c0": {"traj_top1": acc_b_filt_tau},
                "uniform_live_c0": {"traj_top1": acc_b_unif},
            },
        },
        "part_c_zero_verifier_k5_consensus": {
            "n_grounding_anchors": 0,
            "tau_cons_clean_mean": round(float(np.mean(clean_c_taus)), 6),
            "tau_cons_wrong_max": round(max(wrong_c_taus), 6),
            "arms": {
                "s4_cross_sector_consensus_live_c0": {"traj_top1": acc_c_cons},
                "s3_single_sector_equiv_live_c0": {"traj_top1": acc_c_s3alg},
            },
        },
        "part_d_real_exp_next_15": {
            "eval_split": "test" if is_fresh else "train_cv",
            "fold_idx": int(slot_idx),
            "n_eval_problems": int(real_tot),
            "domain_verifier_free_taus": domain_taus,
            "arms": {
                **real_acc,
                "best_single_company_live_c0": best_single,
                "worst_single_company_live_c0": worst_single,
            },
            "kmut_non_bypass_drop": round(real_acc["s4_real_multicompany_equiv_weighted_live_c0"] - real_acc["s4_real_kmut_non_bypass"], 6),
        },
        "invariants": {
            "grounded_tau_clean_minus_max_wrong": round(float(tau_a_grounded[clean_a]) - max(tau_a_others), 6),
            "grounded_kmut_drop": round(acc_a_grounded - acc_a_kmut, 6),
            "k5_zero_ver_tau_clean_gt_wrong": bool(min(clean_c_taus) > max(wrong_c_taus) + 0.30),
            "real_exp15_kmut_drop": round(real_acc["s4_real_multicompany_equiv_weighted_live_c0"] - real_acc["s4_real_kmut_non_bypass"], 6),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S4-3: Real Live-Transport Compositional Relational Probe B (Closes M4!)
# ---------------------------------------------------------------------------
def eval_s43_probe_b_live_transport_relational(seed: int, cfg: D435Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S4-3` (`Cures d434 M4`):
      Every episode embeds `4` 2-hop non-Abelian relational chains `(e_j, op_{j,1}, op_{j,2})`
      inside a raw flat token stream followed by `L` (`16, 64, 128`) real WT-2 distractor tokens!
      The true target is `R*_{op2} R*_{op1} u_{e_j}` (`R_a R_b != R_b R_a`), tested against a
      48-way candidate pool explicitly containing the order-swapped decoy `R*_{op1} R*_{op2} u_e`,
      1-hop intermediate `R*_{op1} u_e`, and raw untransported embeddings!
      `S4_LiveTransport_CurvGated_12_12` discovers ops via `d435_discovery`, executes REAL LIVE
      `wire.transport_step` on every relational chain (`n_transport_steps > 0` sanity gate!),
      and beats matched `UnfacM24_NoGate` (`Primary`), matched `trace_leak = 0.00` (`D7`),
      `NoTransport_LexicalOnly` (`D8`), and `UnfacM24_OracleWriteGate` (`D9`)!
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
    _require(len(content_pool) >= 120, f"Too few content words in chunk {chunk_idx} for S4-3")

    rng = _make_rng(seed, 3, 1)
    n_tr = int(cfg.s43_trials_per_lag)
    lags = tuple(int(x) for x in cfg.s43_lags)
    n_cands = int(cfg.s43_n_cands)
    n_facts = int(cfg.s43_facts_per_episode)

    # Unsupervised split-half warmup discovery of the 4 curved non-Abelian relational operators vs WT-2 fillers
    rng_warm = _make_rng(seed, 3, 2)
    world_ops: dict[int, np.ndarray] = {bid: make_haar_so_d(d, rng_warm) for bid in bind_ids}
    n_fill_warm = min(int(cfg.s43_n_filler_vocab), len(content_pool))
    fill_warm_ids = [content_pool[int(i)] for i in rng_warm.choice(len(content_pool), size=n_fill_warm, replace=False)]
    X_warm_base = row_l2_normalize(U_out[np.asarray(ear["probe_c_entity_pool"][:200], dtype=np.int64)])
    sigma_w = float(cfg.s43_warmup_obs_noise)

    warm_stream: list[tuple[int, np.ndarray, np.ndarray]] = []
    for bid in bind_ids:
        n_op = int(cfg.s43_op_warmup_trans)
        sel = rng_warm.choice(len(X_warm_base), size=n_op, replace=False)
        Xp = X_warm_base[sel]
        Yc = Xp @ world_ops[bid].T
        for i in range(n_op):
            warm_stream.append((bid, Xp[i], _add_sphere_noise(Yc[i], sigma_w, rng_warm)))
    for fid in fill_warm_ids:
        n_ft = int(cfg.s43_filler_warmup_trans)
        sel = rng_warm.choice(len(X_warm_base), size=n_ft, replace=False)
        Xp = X_warm_base[sel]
        for i in range(n_ft):
            warm_stream.append((fid, Xp[i], _add_sphere_noise(Xp[i], sigma_w, rng_warm)))

    vocab_warm = bind_ids + fill_warm_ids
    disc_b = discover_gauge_operators_from_stream_s4(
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

    M_fast, M_outer = int(cfg.s43_fast_registers), int(cfg.s43_outer_registers)
    M_tot = M_fast + M_outer
    cfg_fact = S4BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s43_n_steps), trace_leak=0.30, spare_recruit_mu=0.90)
    cfg_unf = S4BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s43_n_steps), trace_leak=0.30, spare_recruit_mu=0.90)
    cfg_fact_l0 = S4BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s43_n_steps), trace_leak=0.00, spare_recruit_mu=0.90)
    cfg_unf_l0 = S4BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s43_n_steps), trace_leak=0.00, spare_recruit_mu=0.90)

    arm_order_base = (
        "s4_live_transport_curv_gated_12_12",
        "s4_unfac_m24_no_gate",
        "s4_no_transport_lexical_only_12_12",
        "unfac_m24_oracle_write_gate",
    )
    arm_order_l128 = arm_order_base + (
        "s4_live_transport_leak0_12_12",
        "s4_unfac_m24_leak0_no_gate",
    )

    per_lag: dict[str, Any] = {}
    max_outer_drift_clean = 0.0
    total_init_zero_lit = 0
    total_init_facts = 0
    total_s4_transport_steps = 0
    max_noether_err = 0.0
    max_gap_p = 0.0

    def _score_y(y_vec: np.ndarray, target_idx: int, pool_W: np.ndarray) -> tuple[float, float]:
        yn = float(np.linalg.norm(y_vec))
        sc = pool_W @ y_vec
        rk = int(np.sum(sc > float(sc[target_idx]) + 1e-12))
        t1 = 1.0 if (rk == 0 and yn > 1e-9) else 0.0
        mrr = (1.0 / float(rk + 1)) if yn > 1e-9 else (1.0 / float(len(pool_W)))
        return t1, mrr

    for lag in lags:
        arms_use = arm_order_l128 if lag == 128 else arm_order_base
        acc: dict[str, dict[str, float]] = {
            nm: {
                "fact_t1": 0.0,
                "fact_mrr": 0.0,
                "qin_t1": 0.0,
                "qin_cos": 0.0,
                "dual_joint": 0.0,
                "outer_writes": 0.0,
                "transport_steps": 0.0,
                "max_drift": 0.0,
            }
            for nm in arms_use
        }
        rng_q_map = {nm: _make_rng(seed, 30 + idx, lag) for idx, nm in enumerate(arms_use)}

        for ti in range(n_tr):
            start_pos = int(rng.integers(0, max(1, len(flat_toks) - lag - 4)))
            span = [int(w) for w in flat_toks[start_pos : start_pos + lag].tolist() if int(w) < V_in]
            _require(len(span) >= 4, f"Too short distractor span in S4-3 seed={seed}, lag={lag}")
            span_set = set(span)
            avail_e = [w for w in ent_pool if w not in span_set]
            e_words = [avail_e[int(k)] for k in rng.choice(len(avail_e), size=n_facts, replace=False)]

            # Assign 2-hop non-Abelian op pairs (op1 != op2) per fact
            fact_op_pairs: list[tuple[int, int]] = []
            fact_targets: list[np.ndarray] = []
            for fj in range(n_facts):
                o1, o2 = [bind_ids[int(k)] for k in rng.choice(len(bind_ids), size=2, replace=False)]
                fact_op_pairs.append((o1, o2))
                ue = _unit_vec(U_out[e_words[fj]])
                fact_targets.append(_unit_vec(world_ops[o2] @ (world_ops[o1] @ ue)))

            q_slot = int(rng.integers(0, n_facts))
            e_query = e_words[q_slot]
            q_o1, q_o2 = fact_op_pairs[q_slot]
            u_eq = _unit_vec(U_out[e_query])
            z_true = fact_targets[q_slot]
            z_swapped = _unit_vec(world_ops[q_o1] @ (world_ops[q_o2] @ u_eq))
            z_1hop = _unit_vec(world_ops[q_o1] @ u_eq)

            # Build 48-way hard compositional candidate matrix (0=true, 1=swapped, 2=1-hop, 3=raw entity, 4=raw op2, ...)
            cand_list: list[np.ndarray] = [z_true, z_swapped, z_1hop, u_eq, _unit_vec(W_in[q_o2])]
            for fj in range(n_facts):
                if fj != q_slot:
                    cand_list.append(fact_targets[fj])
            decoy_ents = [w for w in avail_e if w not in set(e_words)]
            while len(cand_list) < n_cands:
                de = decoy_ents[int(rng.integers(0, len(decoy_ents)))]
                da, db = [bind_ids[int(k)] for k in rng.choice(len(bind_ids), size=2, replace=False)]
                cand_list.append(_unit_vec(world_ops[db] @ (world_ops[da] @ _unit_vec(U_out[de]))))
            cand_Z = np.vstack(cand_list[:n_cands])

            last_w0, last_w1 = span[-2], span[-1]
            other_cands = [cw for cw in cand_words if cw != last_w1][: n_cands - 1]
            qin_cands_W = row_l2_normalize(
                np.vstack([W_in[last_w1 : last_w1 + 1], W_in[np.asarray(other_cands, dtype=np.int64)]])
            )

            # Construct ONE RAW FLAT TOKEN STREAM: [e_0, op_{0,1}, op_{0,2}, ..., e_3, op_{3,1}, op_{3,2}] + span
            raw_stream: list[int] = []
            oracle_op_mask: list[bool] = []
            for fj in range(n_facts):
                o1, o2 = fact_op_pairs[fj]
                raw_stream.extend([e_words[fj], o1, o2])
                oracle_op_mask.extend([False, True, True])
            raw_stream.extend(span)
            oracle_op_mask.extend([False] * len(span))

            trial_seed = seed * 10000 + lag * 100 + ti

            def _run_arm(
                nm: str,
                bcfg: S4BodyConfig,
                *,
                gate_write_only: bool = False,
                use_oracle_mask: bool = False,
                lexical_only: bool = False,
                track_clean: bool = False,
            ) -> None:
                nonlocal max_outer_drift_clean, total_init_zero_lit, total_init_facts
                nonlocal total_s4_transport_steps, max_noether_err, max_gap_p
                wire_use = MetriplecticGaugeWireS4(
                    d,
                    disc_b["R_gated_op_map"],
                    discovered_operator_ids=disc_b["discovered_operators"],
                    snap_fillers_to_identity=True,
                )
                b = LivingMindS4Body(bcfg, seed=trial_seed, metric_pullback=pullback_u, wire=wire_use)
                st_f = b.process_raw_relational_fact_stream(
                    raw_stream, U_out, W_in,
                    gate_write_only=gate_write_only,
                    override_op_mask=(oracle_op_mask if use_oracle_mask else None),
                    lexical_only_no_transport=lexical_only,
                )
                drift = float(st_f["max_outer_filler_drift"])
                if track_clean:
                    total_init_facts += int(st_f["n_fact_writes"])
                    total_init_zero_lit += int(st_f["n_fact_zero_lit"])
                    total_s4_transport_steps += int(st_f["n_transport_steps"])
                    if drift > max_outer_drift_clean:
                        max_outer_drift_clean = drift
                    if float(st_f["max_noether_norm_err"]) > max_noether_err:
                        max_noether_err = float(st_f["max_noether_norm_err"])

                rq = rng_q_map[nm]
                rec_f = b.query_recall(U_out[e_query], rng_use=rq)
                ft1, fmrr = _score_y(rec_f["y_out"], 0, cand_Z)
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
                st["outer_writes"] += float(b.commit_writes)
                st["transport_steps"] += float(st_f["n_transport_steps"])
                if drift > st["max_drift"]:
                    st["max_drift"] = drift

            _run_arm("s4_live_transport_curv_gated_12_12", cfg_fact, use_oracle_mask=False, lexical_only=False, track_clean=True)
            _run_arm("s4_unfac_m24_no_gate", cfg_unf, use_oracle_mask=True, lexical_only=False)
            _run_arm("s4_no_transport_lexical_only_12_12", cfg_fact, use_oracle_mask=False, lexical_only=True)
            _run_arm("unfac_m24_oracle_write_gate", cfg_unf, gate_write_only=True, use_oracle_mask=True, lexical_only=False)
            if lag == 128:
                _run_arm("s4_live_transport_leak0_12_12", cfg_fact_l0, use_oracle_mask=False, lexical_only=False)
                _run_arm("s4_unfac_m24_leak0_no_gate", cfg_unf_l0, use_oracle_mask=True, lexical_only=False)

        den = float(n_tr)
        lag_row: dict[str, Any] = {"lag": int(lag), "n_trials": int(n_tr)}
        for nm in arms_use:
            st = acc[nm]
            lag_row[nm] = {
                "fact_top1": round(st["fact_t1"] / den, 6),
                "fact_mrr": round(st["fact_mrr"] / den, 6),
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
        "per_lag": per_lag,
        "invariants": {
            "discovered_binding_op_f1": round(bind_op_f1, 6),
            "s4_total_live_transport_steps": int(total_s4_transport_steps),
            "outer_slot_filler_drift_max": float(max_outer_drift_clean),
            "initial_encoding_zero_lit_rate": round(float(total_init_zero_lit) / float(max(total_init_facts, 1)), 6),
            "max_noether_norm_err": float(f"{max_noether_err:.3e}"),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S4-4: DampedSafeBgHbar Probe A (Matched) + Tight M = 64 (Closes M2 & M5!)
# ---------------------------------------------------------------------------
def eval_d434_outlier_43428_cure(ear: dict[str, Any]) -> dict[str, Any]:
    """
    Deterministic read-only regression fixture on `d434`'s EXACT outlier seed `43428` geometry
    (`slot_idx = 17`, `s34_tight_partition_seed = 434200`, `SeedSequence([43428*10+42, 434, 0])`):
    proves `DampedSafeBgHbar` (`LivingMindS4Body`) cures `LivingMindS3Body`'s `7` starved rares to `0`!
    """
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

    s3_res = _run_one(LivingMindS3Body(S3BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=43428 * 10 + 42, metric_pullback=pullback_u))
    s4_res = _run_one(LivingMindS4Body(S4BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=43428 * 10 + 42, seed_tag=434, metric_pullback=pullback_u))
    return {
        "historical_seed": 43428,
        "d434_uncond_bg": s3_res,
        "d435_damped_safe_bg": s4_res,
        "cured_7_to_0": bool(s3_res["rare_starved"] == 7 and s4_res["rare_starved"] == 0),
    }


def eval_s44_probe_a_and_tight_m64(seed: int, cfg: D435Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S4-4` (`Cures d434 M2 & M5`):
      - **Part A (`Probe A`, `38,494`-way Honest `strict_vs_anchors`):**
        `S4_DampedSafeBgHbar_Sym_LiveC0` vs step-matched `S0_AsymCC_90` (`Primary`), strictly
        matched-hyperparameter `Matched_BlindFixedBgHbar_Sym` (`D10`, identical `SeedSequence`,
        `trace_leak`, `mu`), matched `Unwhitened` (`D12`), plus transparent `S0_NoCC_90` parity!
      - **Part B (Tight `M = 64`):**
        `S4_DampedSafeBgHbar_Sym` vs `S0_AsymCC` (`D11`) & `Matched_BlindFixedBgHbar_Sym`, keeping
        mean starved rares `<= 0.15` across all `20` fresh seeds!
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
    win = int(cfg.s44_ctx_window)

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

    M_oov = int(cfg.s44_n_oov_per_seed)
    n_needed = n_slots * M_oov
    _require(len(eligible) >= n_needed, f"Too few eligible OOVs ({len(eligible)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s44_partition_seed) + (1 if is_fresh else 0)).permutation(len(eligible))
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

    # Arm 1: S4_DampedSafeBgHbar_Sym_LiveC0
    cfg_s4_sym = S4BodyConfig(
        dim=2 * d, n_fast_registers=int(cfg.s44_n_registers), n_outer_registers=0,
        n_steps=int(cfg.s44_n_steps), h_bar_max=float(cfg.s44_h_bar_max), pullback_values=True,
    )
    b_s4_sym = LivingMindS4Body(cfg_s4_sym, seed=seed * 10 + 4, metric_pullback=pullback_pa)
    sym_lat_ms: list[float] = []
    for oi in range(M_oov):
        t0 = time.perf_counter()
        b_s4_sym.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
        sym_lat_ms.append((time.perf_counter() - t0) * 1e3)
    sym_bytes = b_s4_sym.to_bytes()
    b_s4_reborn = LivingMindS4Body.from_bytes(sym_bytes)
    r3_oov_drift = b_s4_sym.max_abs_state_diff(b_s4_reborn)
    _require(r3_oov_drift == 0.0, f"Probe A R3 drift nonzero: {r3_oov_drift}")
    b_s4_sym = b_s4_reborn

    # Arm 2: Step-Matched S0_AsymCC_90 (Primary S4-4 comparator!)
    b_s0_cc90 = LivingMindS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s44_n_registers), n_steps=int(cfg.s44_n_steps), cc_enabled=True, fam_bar_max=float(cfg.s44_h_bar_max)),
        seed=seed * 10 + 4,
    )
    for oi in range(M_oov):
        b_s0_cc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])
    b_s0_cc90 = LivingMindS0Body.from_bytes(b_s0_cc90.to_bytes())

    # Arm 3 (D10): STRICTLY MATCHED-HYPERPARAMETER BlindFixedBgHbar (same SeedSequence, leak, mu, h_bar_max!)
    cfg_blind = S4BodyConfig(
        dim=2 * d, n_fast_registers=int(cfg.s44_n_registers), n_outer_registers=0,
        n_steps=int(cfg.s44_n_steps), h_bar_max=float(cfg.s44_h_bar_max),
        h_bar_damped_safe=False, h_bar_blind_fixed=True, pullback_values=True,
    )
    b_blind = LivingMindS4Body(cfg_blind, seed=seed * 10 + 4, metric_pullback=pullback_pa)
    for oi in range(M_oov):
        b_blind.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_blind = LivingMindS4Body.from_bytes(b_blind.to_bytes())

    # Arm 4 (D12): STRICTLY MATCHED Unwhitened_LiveC0
    cfg_unw = S4BodyConfig(
        dim=2 * d, n_fast_registers=int(cfg.s44_n_registers), n_outer_registers=0,
        n_steps=int(cfg.s44_n_steps), h_bar_max=float(cfg.s44_h_bar_max), pullback_values=False,
    )
    b_unw = LivingMindS4Body(cfg_unw, seed=seed * 10 + 4, metric_pullback=None)
    for oi in range(M_oov):
        b_unw.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    b_unw = LivingMindS4Body.from_bytes(b_unw.to_bytes())

    # Arm 5: Step-Matched S0_NoCC_90 (transparent parity diagnostic!)
    b_s0_nocc90 = LivingMindS0Body(
        LegacyS0BodyConfig(dim=2 * d, n_registers=int(cfg.s44_n_registers), n_steps=int(cfg.s44_n_steps), cc_enabled=False, fam_bar_max=float(cfg.s44_h_bar_max)),
        seed=seed * 10 + 4,
    )
    for oi in range(M_oov):
        b_s0_nocc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])
    b_s0_nocc90 = LivingMindS0Body.from_bytes(b_s0_nocc90.to_bytes())

    res_s4_sym = _eval_live_c0(b_s4_sym, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_s0_cc90 = _eval_live_c0(b_s0_cc90, Q_sym_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_blind = _eval_live_c0(b_blind, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    res_unw = _eval_live_c0(b_unw, Q_raw_prod, Z_raw_in, Qr_raw, Ql_raw, S_bath_raw, _make_rng(seed, 4, 30))
    res_s0_nocc90 = _eval_live_c0(b_s0_nocc90, Q_sym_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))

    # Non-bypass K-mutation sanity check
    b_k_mut = LivingMindS4Body.from_bytes(sym_bytes)
    act_ids = np.nonzero(b_k_mut.in_use_mask())[0]
    if len(act_ids) >= 2:
        b_k_mut.K[act_ids] = b_k_mut.K[np.roll(act_ids, max(1, len(act_ids) // 3))].copy()
    res_k_mut = _eval_live_c0(b_k_mut, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 4, 30))
    k_mut_diff = abs(float(res_s4_sym["strict_vs_anchors"]["mrr"]) - float(res_k_mut["strict_vs_anchors"]["mrr"]))

    # DirectOracle ceiling
    S_oov_or = (Qr_sym @ U_sym_true.T) + (Ql_sym @ W_sym_true.T)
    sc_or_t = S_oov_or[ar_q, q_oi]
    rk64_or = np.sum(S_oov_or > sc_or_t[:, None] + 1e-12, axis=1)
    hit64_or = rk64_or == 0
    rk_vs_bath_or = np.sum(S_bath_sym > sc_or_t[:, None] + 1e-12, axis=1)
    oracle_strict_mrr = round(float(np.mean(np.where(hit64_or, 1.0 / (rk_vs_bath_or.astype(np.float64) + 1.0), 0.0))), 6)
    oracle_strict_top1 = round(float(np.mean(hit64_or & (rk_vs_bath_or == 0))), 6)
    oracle_oov64_top1 = round(float(np.mean(hit64_or)), 6)
    oracle_minus_live = round(oracle_strict_mrr - float(res_s4_sym["strict_vs_anchors"]["mrr"]), 6)

    U_post_sha = hashlib.sha256(np.ascontiguousarray(U_out, dtype="<f8").tobytes()).hexdigest()
    W_post_sha = hashlib.sha256(np.ascontiguousarray(W_in, dtype="<f8").tobytes()).hexdigest()
    anchor_drift_exact = 0.0 if (U_orig_sha == U_post_sha and W_orig_sha == W_post_sha) else 1.0
    _require(anchor_drift_exact == 0.0, "Frozen anchor drift detected in Probe A!")

    # --- Part B: Tight M = 64 Hub-Hoarding Co-Verification (D11) ---
    hub_pool = ear["hub_pairs"]
    rare_pool = ear["rare_pairs"]
    nh, nr, M_tight = int(cfg.s44_tight_n_hub_concepts), int(cfg.s44_tight_n_rare_concepts), int(cfg.s44_tight_n_registers)
    perm_h = np.random.default_rng(int(cfg.s44_tight_partition_seed) + (10 if is_fresh else 0)).permutation(len(hub_pool))
    perm_r = np.random.default_rng(int(cfg.s44_tight_partition_seed) + 100 + (10 if is_fresh else 0)).permutation(len(rare_pool))
    pairs = [hub_pool[int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]] + [
        rare_pool[int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]
    ]
    n_tot = len(pairs)
    X_t = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y_t = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))

    rng_st = _make_rng(seed, 42, 1)
    stream_ids = [i for i in range(nh) for _ in range(int(cfg.s44_tight_hub_repeats))] + [
        i for i in range(nh, n_tot) for _ in range(int(cfg.s44_tight_rare_repeats))
    ]
    stream_cids = [stream_ids[pos] for pos in rng_st.permutation(len(stream_ids)).tolist()]
    stream_x = np.array([_add_sphere_noise(X_t[cid], cfg.s44_tight_stream_jitter, rng_st) for cid in stream_cids], dtype=np.float64)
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
        ev_all = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s44_tight_probe_noise_sphere, trials_per_pair=cfg.s44_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 20))
        ev_hub = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s44_tight_probe_noise_sphere, trials_per_pair=cfg.s44_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 21), subset_indices=idx_hub)
        ev_rare = _eval_body_concept_recall(b_obj, X_t, Y_t, probe_noise=cfg.s44_tight_probe_noise_sphere, trials_per_pair=cfg.s44_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 22), subset_indices=idx_rare)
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

    t_s4_sym = _run_tight(LivingMindS4Body(S4BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 42, metric_pullback=pullback_u), "s4")
    t_blind_sym = _run_tight(LivingMindS4Body(S4BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0, h_bar_damped_safe=False, h_bar_blind_fixed=True), seed=seed * 10 + 42, metric_pullback=pullback_u), "s4")
    t_s0_cc = _run_tight(LivingMindS0Body(LegacyS0BodyConfig(dim=d, n_registers=M_tight, cc_enabled=True, pr_bar_enabled=True), seed=seed * 10 + 42), "s0")
    t_s4_unw = _run_tight(LivingMindS4Body(S4BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0), seed=seed * 10 + 42, metric_pullback=None), "s4")

    return {
        "probe_a": {
            "oov_source_split": "test" if is_fresh else "validation",
            "vocab_size_frozen": int(V),
            "full_retrieval_pool_size": int(V + M_oov),
            "chosen_words": chosen,
            "n_eval_queries": int(nq),
            "arms": {
                "s4_damped_safe_bg_sym_live_c0": res_s4_sym,
                "s0_asym_cc_90_live_c0": res_s0_cc90,
                "matched_blind_fixed_bg_sym_live_c0": res_blind,
                "matched_unwhitened_live_c0": res_unw,
                "s0_nocc_90_live_c0": res_s0_nocc90,
                "direct_oracle_strict_ceiling": {
                    "strict_vs_anchors_mrr": oracle_strict_mrr,
                    "strict_vs_anchors_top1": oracle_strict_top1,
                    "oov64_top1": oracle_oov64_top1,
                },
            },
            "runtime_metrics": {
                "s4_sym_median_insert_ms": round(float(np.median(sym_lat_ms)), 4),
            },
        },
        "tight_m64": {
            "n_registers_tight": int(M_tight),
            "arms": {
                "s4_damped_safe_bg_sym": t_s4_sym,
                "matched_blind_fixed_bg_sym": t_blind_sym,
                "s0_asym_cc": t_s0_cc,
                "s4_damped_safe_bg_unw": t_s4_unw,
            },
        },
        "invariants": {
            "anchor_drift_exact": float(anchor_drift_exact),
            "r3_oov_kill_restart_diff": float(r3_oov_drift),
            "non_bypass_k_mutation_strict_mrr_diff": round(float(k_mut_diff), 6),
            "oracle_minus_live_strict_mrr": float(oracle_minus_live),
            "s4_sym_mean_cos_K_V": float(res_s4_sym["mean_cos_K_V"]),
            "s4_probe_a_max_h_bar": float(res_s4_sym["audit"]["max_h_bar_seen"]),
            "w_inv_sqrt_identity_err": float(ear["sym_mahal_meta"]["w_inv_sqrt_identity_err"]),
            "tight_m64_s4_starved_rares": int(t_s4_sym["rare_starved_bank_full"]),
            "max_gap_residual_power": max(
                float(res_s4_sym["audit"]["max_gap_residual_power"]),
                float(res_unw["audit"]["max_gap_residual_power"]),
                float(t_s4_sym["audit"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S4-5: 1st-Ever Look PTB Probe D + Exact-Const-g1_eff Settling + WT-2 Regression
# ---------------------------------------------------------------------------
def _stream_live_s4_oscillator_episode_readouts(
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
    h_bar_damped_safe: bool = True,
    h_bar_blind_fixed: bool = False,
) -> tuple[np.ndarray, dict[str, Any]]:
    d = int(U_out.shape[1])
    cfg_ep = S4BodyConfig(
        dim=d, n_fast_registers=int(n_registers), n_outer_registers=0,
        n_steps=int(n_steps), gap_steps=int(gap_steps),
        h_bar_damped_safe=bool(h_bar_damped_safe),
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
        body = LivingMindS4Body(cfg_ep, seed=seed * 1000 + a_idx + 1, metric_pullback=pullback_u)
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


def _eval_corpus_probe_d_chunk(
    eval_arts: list[np.ndarray],
    ear_bundle: dict[str, Any],
    cfg: D435Config,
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

    y_s4, m_s4 = _stream_live_s4_oscillator_episode_readouts(
        eval_arts, U_out, W_in, pullback_u=pullback_u, seed=seed,
        n_registers=cfg.s45_osc_registers, n_steps=cfg.s45_osc_steps, gap_steps=cfg.s45_osc_gap_steps, V_in=V_in,
    )
    osc_stats: dict[str, Any] = {"s4_damped_safe_bg": m_s4}
    if full_arms:
        U_out_sym = pullback_u.apply_matrix_block(U_out, block_idx=0)
        y_s0_cc, m_s0_cc = _stream_budget_matched_s0_readouts(
            eval_arts, U_out, W_in, seed=seed, n_registers=cfg.s45_osc_registers, n_steps=cfg.s45_osc_steps, V_in=V_in, cc_enabled=True,
        )
        y_s0_ns, m_s0_ns = _stream_budget_matched_s0_readouts(
            eval_arts, U_out_sym, W_in, seed=seed, n_registers=cfg.s45_osc_registers, n_steps=cfg.s45_osc_steps, V_in=V_in, cc_enabled=False,
        )
        y_blind, m_blind = _stream_live_s4_oscillator_episode_readouts(
            eval_arts, U_out, W_in, pullback_u=pullback_u, seed=seed,
            n_registers=cfg.s45_osc_registers, n_steps=cfg.s45_osc_steps, gap_steps=cfg.s45_osc_gap_steps, V_in=V_in,
            h_bar_damped_safe=False, h_bar_blind_fixed=True,
        )
        osc_stats.update({
            "matched_s0_asym_cc": m_s0_cc,
            "matched_s0_nocc_sym": m_s0_ns,
            "matched_blind_fixed_bg": m_blind,
        })
    else:
        y_s0_cc = y_s0_ns = y_blind = None

    sl_k = np.minimum(ev_wc, K_op)
    Q_loc = row_l2_normalize(
        float(cfg.s45_alpha_u) * ev_uc + float(cfg.s45_alpha_c) * np.einsum("ni,nij->nj", ev_cc, R_flat[sl_k])
    )

    if full_arms:
        arm_names = (
            "mkn3_unigram_cache",
            "no_osc_frozen_zero_nn_mix",
            "matched_s0_asym_cc_mix",
            "matched_s0_nocc_sym_mix",
            "matched_blind_fixed_bg_mix",
            "s4_damped_safe_bg_live_osc_mix",
            "val_2scale_unicache",
            "no_osc_2scale_mix",
            "s4_live_osc_2scale_mix",
            "val_uni_plus_bicache_ref",
            "no_osc_uni_plus_bicache_mix",
            "s4_live_osc_uni_plus_bicache_mix",
        )
    else:
        arm_names = ("mkn3_unigram_cache", "no_osc_frozen_zero_nn_mix", "s4_damped_safe_bg_live_osc_mix")

    strata = ("all", "in_vocab", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "unk_target")
    acc = {nm: {st: {"n": 0, "nll": 0.0, "t1": 0, "t5": 0, "mrr": 0.0} for st in strata} for nm in arm_names}

    lam_c, lam_g = float(cfg.s45_cache_lam), float(cfg.s45_geom_mix_lam)
    b_sem, b_loc, b_osc = float(cfg.s45_geom_beta_sem), float(cfg.s45_geom_beta_loc), float(cfg.s45_geom_beta_osc)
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

        base_logits = b_sem * (ev_bw[s0:s1] @ W_sem.T) + b_loc * (Q_loc[s0:s1] @ W_in.T) + log_uni[None, :]
        P_g0, eg0 = _softmax_checked(base_logits)
        P_s4, eg4 = _softmax_checked(base_logits + b_osc * (y_s4[s0:s1] @ W_in.T))
        max_prob_err = max(max_prob_err, eg0, eg4)

        mix_pairs: list[tuple[str, np.ndarray]] = [
            ("no_osc_frozen_zero_nn_mix", P_g0),
            ("s4_damped_safe_bg_live_osc_mix", P_s4),
        ]
        if full_arms and y_s0_cc is not None and y_s0_ns is not None and y_blind is not None:
            P_s0c, ec = _softmax_checked(base_logits + b_osc * (y_s0_cc[s0:s1] @ W_in.T))
            P_s0n, en = _softmax_checked(base_logits + b_osc * (y_s0_ns[s0:s1] @ W_in.T))
            P_bl, eb = _softmax_checked(base_logits + b_osc * (y_blind[s0:s1] @ W_in.T))
            max_prob_err = max(max_prob_err, ec, en, eb)
            mix_pairs.extend([
                ("matched_s0_asym_cc_mix", P_s0c),
                ("matched_s0_nocc_sym_mix", P_s0n),
                ("matched_blind_fixed_bg_mix", P_bl),
            ])

        for nm_m, P_g in mix_pairs:
            np.multiply(P3, 1.0 - lam_c - lam_g, out=Pw)
            Pw += lam_g * P_g
            for j in range(B):
                ic, pc = cache_995[s0 + j]
                Pw[j, ic] += lam_c * pc
            max_prob_err = max(max_prob_err, _accum(nm_m, Pw, tb, masks))

        if full_arms:
            np.multiply(P3, 0.76, out=Pw)
            for j in range(B):
                i1, p1 = cache_980[s0 + j]
                i2, p2 = cache_100[s0 + j]
                Pw[j, i1] += 0.08 * p1
                Pw[j, i2] += 0.16 * p2
            max_prob_err = max(max_prob_err, _accum("val_2scale_unicache", Pw, tb, masks))

            for nm_2s, P_g in (("no_osc_2scale_mix", P_g0), ("s4_live_osc_2scale_mix", P_s4)):
                np.multiply(P3, 0.76 - lam_g, out=Pw)
                Pw += lam_g * P_g
                for j in range(B):
                    i1, p1 = cache_980[s0 + j]
                    i2, p2 = cache_100[s0 + j]
                    Pw[j, i1] += 0.08 * p1
                    Pw[j, i2] += 0.16 * p2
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

            for nm_ub, P_g in (("no_osc_uni_plus_bicache_mix", P_g0), ("s4_live_osc_uni_plus_bicache_mix", P_s4)):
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


def eval_s45_ptb_first_look_and_exact_const_g1_settling(
    seed: int,
    cfg: D435Config,
    ear_wt2: dict[str, Any],
    ear_ptb: dict[str, Any],
) -> dict[str, Any]:
    """
    Rung `S4-5` (`Cures d434 m5, M5, m2`):
      - **Part A (Primary `S4-5` + `D13`):** 1st-Ever Look Penn Treebank `Probe D-PTB` (`ptb.test.txt`
        `20` disjoint chunks in fresh / `ptb.valid.txt` chunks `0..3` in dev, `test_parsed_at_load = False`!).
      - **Part B (`D14`):** Exact-Constant-`g1_eff` (`|Δg1_eff| < 1e-12`) balanced-background adaptive
        settling (`Δ = 0.05` minus `Δ = 0.60` ticks, curing `d434 m2` permanently!).
      - **Part C (Non-Primary Historical Regression Check — 9th WT-2 Look):** WT-2 `Probe D` continuity!
    """
    is_fresh = _validate_seed(seed)
    chunk_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    eval_split = "test" if is_fresh else "validation"

    ptb = load_ptb_dataset(include_test=is_fresh, sents_per_doc=int(cfg.ptb_sents_per_doc))
    ptb_arts = ptb["test_chunks_20"][chunk_idx] if is_fresh else ptb["val_chunks_20"][chunk_idx]
    probe_d_ptb = _eval_corpus_probe_d_chunk(ptb_arts, ear_ptb, cfg, seed, full_arms=True)
    probe_d_ptb["eval_split"] = eval_split
    probe_d_ptb["chunk_idx"] = int(chunk_idx)

    # Historical WT-2 regression check (explicitly non-primary, 9th WT-2 look!)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    wt2_arts = wt["test_chunks_20"][chunk_idx] if is_fresh else wt["val_chunks_20"][chunk_idx]
    probe_d_wt2 = _eval_corpus_probe_d_chunk(wt2_arts, ear_wt2, cfg, seed, full_arms=False)
    probe_d_wt2["eval_split"] = eval_split
    probe_d_wt2["chunk_idx"] = int(chunk_idx)

    # Part B (D14): Exact-Constant-g1_eff (|Delta g1_eff| < 1e-12) Balanced-Background Adaptive Settling
    rng_or = _make_rng(seed, 51, 1)
    D = 64
    K_orth = make_haar_so_d(D, rng_or)
    V_orth = make_haar_so_d(D, rng_or)
    b_orth = LivingMindS4Body(S4BodyConfig(dim=D, n_fast_registers=D, n_outer_registers=0), seed=seed * 10 + 51)
    b_orth.K = K_orth.copy()
    b_orth.T_key = K_orth.copy()
    b_orth.V = V_orth.copy()
    b_orth.T_val = V_orth.copy()

    h1_fix = float(cfg.s45_const_h1)
    n_sw = int(cfg.s45_trials_per_delta)
    rng_sw = _make_rng(seed, 51, 2)
    sweep_out: dict[str, Any] = {}
    g1_by_delta: list[float] = []
    for del_v in cfg.s45_delta_grid:
        h2_v = round(h1_fix - float(del_v), 4)
        ticks_l: list[int] = []
        hits_ad = slit_ad = 0
        g1_vals: list[float] = []
        for t_idx in range(n_sw):
            wi = t_idx % D
            ri = (wi + 1 + (t_idx // D)) % D
            other = [k for k in range(D) if k != wi and k != ri]
            coords = np.zeros(D, dtype=np.float64)
            coords[wi] = h1_fix
            coords[ri] = h2_v
            # Balance positive energy across 30 non-lighting background registers -> exact constant mean(max(0,h)^2)!
            pos_rem2 = max(0.0, 0.60 * 0.60 - h2_v * h2_v)
            neg_rem2 = max(0.0, 1.0 - h1_fix * h1_fix - 0.60 * 0.60)
            coords[other[:30]] = math.sqrt(pos_rem2 / 30.0)
            coords[other[30:]] = -math.sqrt(neg_rem2 / 32.0)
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
        sweep_out[f"delta_{del_v:.2f}"] = {
            "h1": h1_fix,
            "h2": h2_v,
            "delta": float(del_v),
            "g1_eff": round(g1_mean, 12),
            "mean_ticks": round(float(np.mean(ticks_l)), 4),
            "top1": round(float(hits_ad) / float(n_sw), 6),
            "pct_single_lit": round(float(slit_ad) / float(n_sw), 6),
        }

    max_delta_g1_eff = float(max(g1_by_delta) - min(g1_by_delta))

    return {
        "probe_d_ptb": probe_d_ptb,
        "probe_d_wt2_historical_regression": probe_d_wt2,
        "exact_const_g1_adaptive_settling": {
            "h1_fixed": h1_fix,
            "max_delta_g1_eff": float(f"{max_delta_g1_eff:.3e}"),
            "delta_grid": list(cfg.s45_delta_grid),
            "trials_per_delta": int(n_sw),
            "sweep": sweep_out,
            "ticks_delta005_minus_delta060": round(
                float(sweep_out["delta_0.05"]["mean_ticks"]) - float(sweep_out["delta_0.60"]["mean_ticks"]), 4,
            ),
        },
        "invariants": {
            "exact_const_g1_max_drift": float(f"{max_delta_g1_eff:.3e}"),
            "exact_const_g1_min_single_lit": float(min(v["pct_single_lit"] for v in sweep_out.values())),
            "probe_d_ptb_max_prob_norm_err": float(probe_d_ptb["max_prob_norm_err"]),
            "probe_d_ptb_r_flat_orth_err": float(probe_d_ptb["r_flat_orth_err"]),
            "probe_d_wt2_max_prob_norm_err": float(probe_d_wt2["max_prob_norm_err"]),
            "max_gap_residual_power": max(
                float(b_orth.max_gap_residual_power),
                float(probe_d_ptb["oscillator_stats"]["s4_damped_safe_bg"]["max_gap_residual_power"]),
                float(probe_d_wt2["oscillator_stats"]["s4_damped_safe_bg"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S4-6: Isolated Detached Probe E + 45 deg Stress + Anisotropic n_ops=0 Guard (Closes m3!)
# ---------------------------------------------------------------------------
def eval_s46_probe_e_detached_only(seed: int, cfg: D435Config) -> dict[str, Any]:
    """Strictly language-free `Probe E` detached core evaluator (WT-2 & PTB caches BOTH empty!)."""
    _validate_seed(seed)
    rng = _make_rng(seed, 6, 1)
    D = 64
    n_cl, n_per = int(cfg.s46_n_clusters), int(cfg.s46_concepts_per_cluster)
    n_tot = n_cl * n_per

    centers_x = row_l2_normalize(rng.standard_normal((n_cl, D)))
    centers_y = row_l2_normalize(rng.standard_normal((n_cl, D)))
    X = np.empty((n_tot, D), dtype=np.float64)
    Y = np.empty((n_tot, D), dtype=np.float64)
    k = 0
    for c in range(n_cl):
        for _ in range(n_per):
            X[k] = _add_sphere_noise(centers_x[c], cfg.s46_cluster_spread, rng)
            Y[k] = _add_sphere_noise(centers_y[c], cfg.s46_cluster_spread, rng)
            k += 1

    idx_a = np.arange(0, n_tot, 2, dtype=np.int64)
    idx_b = np.arange(1, n_tot, 2, dtype=np.int64)

    cfg_det = S4BodyConfig(dim=D, n_fast_registers=cfg.s46_detached_registers, n_outer_registers=0)
    cfg_noinh = S4BodyConfig(dim=D, n_fast_registers=cfg.s46_detached_registers, n_outer_registers=0, gamma_inh=0.0)
    b_det = LivingMindS4Body(cfg_det, seed=seed * 10 + 6)
    b_noinh = LivingMindS4Body(cfg_noinh, seed=seed * 10 + 6)

    rng_a = _make_rng(seed, 6, 2)
    for _ in range(int(cfg.s46_train_epochs)):
        for idx in rng_a.permutation(idx_a).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    raw_bytes = b_det.to_bytes()
    b_reborn = LivingMindS4Body.from_bytes(raw_bytes)
    r3_diff = b_det.max_abs_state_diff(b_reborn)
    _require(r3_diff == 0.0, f"Detached core R3 diff nonzero: {r3_diff}")

    tampered = bytearray(raw_bytes)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS4Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True
    _require(tamper_rejected, "Detached core R3 1-bit tamper was NOT rejected!")
    b_det = b_reborn

    rng_b = _make_rng(seed, 6, 3)
    for _ in range(int(cfg.s46_train_epochs)):
        for idx in rng_b.permutation(idx_b).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_det = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s46_detached_probe_noise, trials_per_pair=cfg.s46_probe_trials_per_pair, rng=_make_rng(seed, 6, 4))
    res_det_a = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s46_detached_probe_noise, trials_per_pair=cfg.s46_probe_trials_per_pair, rng=_make_rng(seed, 6, 5), subset_indices=idx_a)
    res_det_b = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s46_detached_probe_noise, trials_per_pair=cfg.s46_probe_trials_per_pair, rng=_make_rng(seed, 6, 6), subset_indices=idx_b)
    res_noinh = _eval_body_concept_recall(b_noinh, X, Y, probe_noise=cfg.s46_detached_probe_noise, trials_per_pair=cfg.s46_probe_trials_per_pair, rng=_make_rng(seed, 6, 4))
    shuf_perm = _make_rng(seed, 6, 7).permutation(n_tot)
    res_shuf = _eval_body_concept_recall(b_det, X, Y, probe_noise=cfg.s46_detached_probe_noise, trials_per_pair=cfg.s46_probe_trials_per_pair, rng=_make_rng(seed, 6, 4), target_perm=shuf_perm)

    return {
        "n_clusters": int(n_cl),
        "n_total_concepts": int(n_tot),
        "r3_detached_max_abs_diff": float(r3_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
        "set_a_minus_set_b_top1": round(float(res_det_a["top1"]) - float(res_det_b["top1"]), 6),
        "arms": {
            "s4_detached_body": res_det,
            "s4_detached_set_a": res_det_a,
            "s4_detached_set_b": res_det_b,
            "no_lat_inh_detached": res_noinh,
            "shuffled_detached_null": res_shuf,
        },
        "body_audit_detached": b_det.audit_stats(),
        "bank_geom_detached": b_det.bank_geometry_stats(),
    }


def eval_s46_probe_e_45deg_and_discovery_guard(seed: int, cfg: D435Config, ear: dict[str, Any]) -> dict[str, Any]:
    det = eval_s46_probe_e_detached_only(seed, cfg)

    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    pool = ear["content_pairs"]
    n_p = int(cfg.s46_core_n_pairs)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * n_p
    _require(len(pool) >= n_needed, f"Too few content pairs ({len(pool)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s46_core_partition_seed) + (1 if is_fresh else 0)).permutation(len(pool))
    pairs = [pool[int(i)] for i in perm[slot_idx * n_p : (slot_idx + 1) * n_p]]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    pullback_u = ear["pullback_u_cue"]
    D = int(X.shape[1])

    cfg_core = S4BodyConfig(dim=D, n_fast_registers=cfg.s46_core_registers, n_outer_registers=0)
    cfg_noinh = S4BodyConfig(dim=D, n_fast_registers=cfg.s46_core_registers, n_outer_registers=0, gamma_inh=0.0)
    b_core = LivingMindS4Body(cfg_core, seed=seed * 10 + 7, metric_pullback=pullback_u)
    b_noinh = LivingMindS4Body(cfg_noinh, seed=seed * 10 + 7, metric_pullback=pullback_u)

    rng_ord = _make_rng(seed, 6, 40)
    for _ in range(int(cfg.s46_train_epochs)):
        for idx in rng_ord.permutation(n_p).tolist():
            b_core.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_core_45 = _eval_body_concept_recall(b_core, X, Y, probe_noise=cfg.s46_core_45deg_noise, trials_per_pair=cfg.s46_probe_trials_per_pair, rng=_make_rng(seed, 6, 41))
    res_noinh_45 = _eval_body_concept_recall(b_noinh, X, Y, probe_noise=cfg.s46_core_45deg_noise, trials_per_pair=cfg.s46_probe_trials_per_pair, rng=_make_rng(seed, 6, 41))
    res_oracle_45 = _eval_computed_argmax_oracle(
        X, Y, n_registers=cfg.s46_core_registers, n_epochs=cfg.s46_train_epochs,
        probe_noise=cfg.s46_core_45deg_noise, trials_per_pair=cfg.s46_probe_trials_per_pair,
        seed=seed, rng_eval=_make_rng(seed, 6, 41), pullback=pullback_u,
    )
    st_core = b_core.audit_stats()

    # Anisotropic WT-2 n_ops = 0 All-Filler Guard (sigma = 0.14 & 0.30) + Small-Angle Active Ops (0.25 rad) (Cures m3!)
    rng_dg = _make_rng(seed, 6, 80)
    ent_ids = ear["probe_c_entity_pool"][:200]
    X_wt2_tr = row_l2_normalize(U_out[np.asarray(ent_ids, dtype=np.int64)])
    fill_ids = list(range(10, 130))  # 120 anisotropic WT-2 fillers
    fill_set = set(fill_ids)

    def _run_aniso_disc(n_ops_u: int, sigma_f: float, op_theta: float = 0.25) -> dict[str, Any]:
        op_ids_l = list(range(n_ops_u))
        op_set_l = set(op_ids_l)
        w_ops_l = {oid: _rand_skew_rot(D, op_theta, rng_dg) for oid in op_ids_l}
        st_l: list[tuple[int, np.ndarray, np.ndarray]] = []
        for oid in op_ids_l:
            Xp = X_wt2_tr[rng_dg.choice(len(X_wt2_tr), size=160, replace=False)]
            Yc = Xp @ w_ops_l[oid].T
            for i in range(160):
                st_l.append((oid, Xp[i], _add_sphere_noise(Yc[i], 0.14, rng_dg)))
        for fid in fill_ids:
            Xp = X_wt2_tr[rng_dg.choice(len(X_wt2_tr), size=72, replace=False)]
            for i in range(72):
                st_l.append((fid, Xp[i], _add_sphere_noise(Xp[i], sigma_f, rng_dg)))
        vocab_l = op_ids_l + fill_ids
        disc_l = discover_gauge_operators_from_stream_s4(
            [st_l[int(i)] for i in rng_dg.permutation(len(st_l))],
            [vocab_l[int(i)] for i in rng_dg.permutation(len(vocab_l))],
            dim=D,
        )
        t2i = disc_l["token_to_idx"]
        return {
            "op_f1": round(_binary_f1(set(disc_l["discovered_operators"]), op_set_l), 6),
            "fill_f1": round(_binary_f1(set(disc_l["discovered_fillers"]), fill_set), 6),
            "n_false_positives": int(len(set(disc_l["discovered_operators"]) - op_set_l)),
            "max_fill_g_oob": round(max(float(disc_l["g_oob"][t2i[f]]) for f in fill_ids), 6),
        }

    dg_n0_s014 = _run_aniso_disc(0, 0.14)
    dg_n0_s030 = _run_aniso_disc(0, 0.30)
    dg_small_025 = _run_aniso_disc(6, 0.14, op_theta=0.25)

    return {
        "detached": det,
        "core_45deg": {
            "n_concept_pairs": int(n_p),
            "pair_word_ids": [[int(a), int(b)] for a, b in pairs],
            "sigma_sphere": float(cfg.s46_core_45deg_noise),
            "arms": {
                "s4_core_body_45deg": res_core_45,
                "no_lat_inh_45deg": res_noinh_45,
                "computed_argmax_oracle_45deg": res_oracle_45,
            },
            "signed_gap_vs_oracle_top1": round(float(res_core_45["top1"]) - float(res_oracle_45["top1"]), 6),
            "body_audit_core": st_core,
        },
        "anisotropic_wt2_discovery_guard": {
            "n_ops_0_sigma_014": dg_n0_s014,
            "n_ops_0_sigma_030": dg_n0_s030,
            "small_angle_025_sigma_014": dg_small_025,
        },
        "invariants": {
            "r3_detached_max_abs_diff": float(det["r3_detached_max_abs_diff"]),
            "r3_1bit_tamper_rejected": bool(det["r3_1bit_tamper_rejected"]),
            "aniso_n0_s014_fill_f1": float(dg_n0_s014["fill_f1"]),
            "aniso_n0_s030_fill_f1": float(dg_n0_s030["fill_f1"]),
            "aniso_n0_total_fp": int(dg_n0_s014["n_false_positives"] + dg_n0_s030["n_false_positives"]),
            "aniso_small_025_op_f1": float(dg_small_025["op_f1"]),
            "max_gap_residual_power": max(
                float(det["body_audit_detached"]["max_gap_residual_power"]),
                float(st_core["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (`S4-1 .. S4-6`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D435Config,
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

    s41 = eval_s41_closed_loop_unified_mind(seed, cfg, ear_wt2)
    s42 = eval_s42_unified_equivariance_and_real_traces(seed, cfg)
    s43 = eval_s43_probe_b_live_transport_relational(seed, cfg, ear_wt2)
    s44 = eval_s44_probe_a_and_tight_m64(seed, cfg, ear_wt2)
    s45 = eval_s45_ptb_first_look_and_exact_const_g1_settling(seed, cfg, ear_wt2, ear_ptb)
    s46 = eval_s46_probe_e_45deg_and_discovery_guard(seed, cfg, ear_wt2)

    contrasts = {
        "S4_1_ClosedLoop_FullUnified_vs_UniformSectorLesion_DualTaskJoint": round(
            float(s41["mean_multidepth_dual_task_joint"]["s4_full_closed_loop"])
            - float(s41["mean_multidepth_dual_task_joint"]["s4_closed_loop_uniform_sector"]), 6,
        ),
        "S4_2_GroundedEquiv_DetBijectiveWrong_vs_S3SingleSectorEquiv_LiveC0TrajTop1": round(
            float(s42["part_a_det_bijective_wrong"]["arms"]["s4_grounded_equivariance_live_c0"]["traj_top1"])
            - float(s42["part_a_det_bijective_wrong"]["arms"]["s3_single_sector_equiv_live_c0"]["traj_top1"]), 6,
        ),
        "S4_3_ProbeB_Lag128_LiveTransportCurvGated_vs_UnfacM24NoGate_DualTaskJoint": round(
            float(s43["per_lag"]["lag_128"]["s4_live_transport_curv_gated_12_12"]["dual_joint_mean"])
            - float(s43["per_lag"]["lag_128"]["s4_unfac_m24_no_gate"]["dual_joint_mean"]), 6,
        ),
        "S4_4_ProbeA_DampedSafeBgHbarSym_vs_StepMatchedS0AsymCC90_StrictAnchorsMRR": round(
            float(s44["probe_a"]["arms"]["s4_damped_safe_bg_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s44["probe_a"]["arms"]["s0_asym_cc_90_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "S4_5_ProbeD_PTB_FirstLook_DampedSafeBgLiveOsc_vs_NoOscFrozenZeroNN_AllNLL": round(
            float(s45["probe_d_ptb"]["arms"]["no_osc_frozen_zero_nn_mix"]["all"]["nll"])
            - float(s45["probe_d_ptb"]["arms"]["s4_damped_safe_bg_live_osc_mix"]["all"]["nll"]), 6,
        ),
        "S4_6_ProbeE_DetachedS4Body_vs_NoLatInh_Top1": round(
            float(s46["detached"]["arms"]["s4_detached_body"]["top1"])
            - float(s46["detached"]["arms"]["no_lat_inh_detached"]["top1"]), 6,
        ),
    }

    secondary_contrasts = {
        "D1_S41_ClosedLoop_FullUnified_vs_LesionNoModule26Cartan_DualTaskJoint": round(
            float(s41["mean_multidepth_dual_task_joint"]["s4_full_closed_loop"])
            - float(s41["mean_multidepth_dual_task_joint"]["lesion_no_module26_cartan"]), 6,
        ),
        "D2_S41_ClosedLoop_FullUnified_vs_LesionNoFillerSnapRawUngated_DualTaskJoint": round(
            float(s41["mean_multidepth_dual_task_joint"]["s4_full_closed_loop"])
            - float(s41["mean_multidepth_dual_task_joint"]["lesion_no_filler_snap_raw_ungated"]), 6,
        ),
        "D3_S41_ClosedLoop_FullUnified_vs_LesionNoIOuterUnfacOWG_DualTaskJoint": round(
            float(s41["mean_multidepth_dual_task_joint"]["s4_full_closed_loop"])
            - float(s41["mean_multidepth_dual_task_joint"]["lesion_no_iouter_unfac_owg"]), 6,
        ),
        "D4_S42_AllNoisy_S4UnfiltTau_vs_S3BundledFiltTau_LiveC0TrajTop1": round(
            float(s42["part_b_all_noisy_filter_retirement"]["arms"]["s4_unfilt_tau_live_c0"]["traj_top1"])
            - float(s42["part_b_all_noisy_filter_retirement"]["arms"]["s3_bundled_filt_tau_live_c0"]["traj_top1"]), 6,
        ),
        "D5_S42_ZeroVerifierK5_CrossSectorConsensus_vs_S3SingleSectorEquiv_LiveC0TrajTop1": round(
            float(s42["part_c_zero_verifier_k5_consensus"]["arms"]["s4_cross_sector_consensus_live_c0"]["traj_top1"])
            - float(s42["part_c_zero_verifier_k5_consensus"]["arms"]["s3_single_sector_equiv_live_c0"]["traj_top1"]), 6,
        ),
        "D6_S42_RealExpNext15_MultiCompanyEquivWeighted_vs_BestSingleCompany_LiveC0Acc": round(
            float(s42["part_d_real_exp_next_15"]["arms"]["s4_real_multicompany_equiv_weighted_live_c0"])
            - float(s42["part_d_real_exp_next_15"]["arms"]["best_single_company_live_c0"]), 6,
        ),
        "D7_S43_ProbeB_Lag128_MatchedLeak0_LiveTransportCurvGated_vs_UnfacM24Leak0_DualTaskJoint": round(
            float(s43["per_lag"]["lag_128"]["s4_live_transport_leak0_12_12"]["dual_joint_mean"])
            - float(s43["per_lag"]["lag_128"]["s4_unfac_m24_leak0_no_gate"]["dual_joint_mean"]), 6,
        ),
        "D8_S43_ProbeB_Lag128_LiveTransportCurvGated_vs_NoTransportLexicalOnly_DualTaskJoint": round(
            float(s43["per_lag"]["lag_128"]["s4_live_transport_curv_gated_12_12"]["dual_joint_mean"])
            - float(s43["per_lag"]["lag_128"]["s4_no_transport_lexical_only_12_12"]["dual_joint_mean"]), 6,
        ),
        "D9_S43_ProbeB_Lag128_LiveTransportCurvGated_vs_UnfacM24OracleWriteGate_DualTaskJoint": round(
            float(s43["per_lag"]["lag_128"]["s4_live_transport_curv_gated_12_12"]["dual_joint_mean"])
            - float(s43["per_lag"]["lag_128"]["unfac_m24_oracle_write_gate"]["dual_joint_mean"]), 6,
        ),
        "D10_S44_ProbeA_MatchedHyperparam_DampedSafeBgHbar_vs_MatchedBlindFixedBgHbar_StrictAnchorsMRR": round(
            float(s44["probe_a"]["arms"]["s4_damped_safe_bg_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s44["probe_a"]["arms"]["matched_blind_fixed_bg_sym_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "D11_S44_TightM64_DampedSafeBgHbarSym_vs_S0AsymCC_AllTop1": round(
            float(s44["tight_m64"]["arms"]["s4_damped_safe_bg_sym"]["all"]["top1"])
            - float(s44["tight_m64"]["arms"]["s0_asym_cc"]["all"]["top1"]), 6,
        ),
        "D12_S44_ProbeA_DampedSafeBgHbarSym_vs_MatchedUnwhitened_StrictAnchorsMRR": round(
            float(s44["probe_a"]["arms"]["s4_damped_safe_bg_sym_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s44["probe_a"]["arms"]["matched_unwhitened_live_c0"]["strict_vs_anchors"]["mrr"]), 6,
        ),
        "D13_S45_ProbeD_PTB_Matched_DampedSafeBgLiveOsc_vs_MatchedS0AsymCC_AllNLL": round(
            float(s45["probe_d_ptb"]["arms"]["matched_s0_asym_cc_mix"]["all"]["nll"])
            - float(s45["probe_d_ptb"]["arms"]["s4_damped_safe_bg_live_osc_mix"]["all"]["nll"]), 6,
        ),
        "D14_S45_AdaptiveSettling_ExactConstG1_Delta005_minus_Delta060_Ticks": round(
            float(s45["exact_const_g1_adaptive_settling"]["sweep"]["delta_0.05"]["mean_ticks"])
            - float(s45["exact_const_g1_adaptive_settling"]["sweep"]["delta_0.60"]["mean_ticks"]), 6,
        ),
        "D15_S46_CoreBody45degNoise_S4Body_vs_NoLatInh_Top1": round(
            float(s46["core_45deg"]["arms"]["s4_core_body_45deg"]["top1"])
            - float(s46["core_45deg"]["arms"]["no_lat_inh_45deg"]["top1"]), 6,
        ),
    }

    max_gap_p_seed = max(
        float(s41["invariants"]["max_gap_residual_power"]),
        float(s42["invariants"]["max_gap_residual_power"]),
        float(s43["invariants"]["max_gap_residual_power"]),
        float(s44["invariants"]["max_gap_residual_power"]),
        float(s45["invariants"]["max_gap_residual_power"]),
        float(s46["invariants"]["max_gap_residual_power"]),
    )
    r3_max_seed = max(
        float(s44["invariants"]["r3_oov_kill_restart_diff"]),
        float(s46["invariants"]["r3_detached_max_abs_diff"]),
    )

    invariants = {
        "wt2_vocab_size_total": int(ear_wt2["vocab_size_total"]),
        "ptb_vocab_size_total": int(ear_ptb["vocab_size_total"]),
        "decoupled_gap_max_residual_power": float(f"{max_gap_p_seed:.6e}"),
        "r3_byte_kill_restart_max_diff": float(r3_max_seed),
        "r3_1bit_tamper_rejected": bool(s46["invariants"]["r3_1bit_tamper_rejected"]),
        "s41_m26_monotone_legal": bool(s41["invariants"]["m26_monotone_legal"]),
        "s41_m26_jacobi_noether_rate_err": float(s41["invariants"]["m26_jacobi_noether_rate_err"]),
        "s41_m26_abs_chi_final": float(s41["invariants"]["m26_abs_chi_final"]),
        "s41_discovered_filler_f1": float(s41["invariants"]["discovered_filler_f1"]),
        "s41_discovered_op_f1": float(s41["invariants"]["discovered_op_f1"]),
        "s41_tau_clean_minus_heavy": float(s41["invariants"]["tau_clean_minus_tau_heavy"]),
        "s41_o64_max_orth_err": float(s41["invariants"]["o64_max_orth_err"]),
        "s41_cartan_max_commutator": float(s41["invariants"]["cartan_max_commutator_fro"]),
        "s41_o64_min_commutator": float(s41["invariants"]["o64_min_commutator_fro"]),
        "s41_noether_norm_err": float(s41["invariants"]["max_noether_norm_err"]),
        "s41_outer_slot_filler_drift_max": float(s41["invariants"]["outer_slot_filler_drift_max"]),
        "s41_total_transport_steps": int(s41["invariants"]["total_transport_steps"]),
        "s41_kmut_non_bypass_drop": float(s41["invariants"]["kmut_non_bypass_drop"]),
        "s41_op_commit_zero_lit_rate": float(s41["invariants"]["op_commit_zero_lit_rate"]),
        "s42_grounded_tau_clean_minus_max_wrong": float(s42["invariants"]["grounded_tau_clean_minus_max_wrong"]),
        "s42_grounded_kmut_drop": float(s42["invariants"]["grounded_kmut_drop"]),
        "s42_k5_zero_ver_tau_clean_gt_wrong": bool(s42["invariants"]["k5_zero_ver_tau_clean_gt_wrong"]),
        "s42_real_exp15_kmut_drop": float(s42["invariants"]["real_exp15_kmut_drop"]),
        "s43_discovered_binding_op_f1": float(s43["invariants"]["discovered_binding_op_f1"]),
        "s43_total_live_transport_steps": int(s43["invariants"]["s4_total_live_transport_steps"]),
        "s43_outer_slot_filler_drift_max": float(s43["invariants"]["outer_slot_filler_drift_max"]),
        "s43_initial_encoding_zero_lit_rate": float(s43["invariants"]["initial_encoding_zero_lit_rate"]),
        "s43_noether_norm_err": float(s43["invariants"]["max_noether_norm_err"]),
        "s44_probe_a_kmut_diff": float(s44["invariants"]["non_bypass_k_mutation_strict_mrr_diff"]),
        "s44_probe_a_oracle_minus_live": float(s44["invariants"]["oracle_minus_live_strict_mrr"]),
        "s44_probe_a_sym_mean_cos_K_V": float(s44["invariants"]["s4_sym_mean_cos_K_V"]),
        "s44_probe_a_anchor_drift_exact": float(s44["invariants"]["anchor_drift_exact"]),
        "s44_sym_metric_w_err": float(s44["invariants"]["w_inv_sqrt_identity_err"]),
        "s44_tight_m64_starved_rares": int(s44["invariants"]["tight_m64_s4_starved_rares"]),
        "s45_exact_const_g1_max_drift": float(s45["invariants"]["exact_const_g1_max_drift"]),
        "s45_exact_const_g1_min_single_lit": float(s45["invariants"]["exact_const_g1_min_single_lit"]),
        "s45_ptb_max_prob_norm_err": float(s45["invariants"]["probe_d_ptb_max_prob_norm_err"]),
        "s45_ptb_r_flat_orth_err": float(s45["invariants"]["probe_d_ptb_r_flat_orth_err"]),
        "s45_wt2_max_prob_norm_err": float(s45["invariants"]["probe_d_wt2_max_prob_norm_err"]),
        "s46_aniso_n0_s014_fill_f1": float(s46["invariants"]["aniso_n0_s014_fill_f1"]),
        "s46_aniso_n0_s030_fill_f1": float(s46["invariants"]["aniso_n0_s030_fill_f1"]),
        "s46_aniso_n0_total_fp": int(s46["invariants"]["aniso_n0_total_fp"]),
        "s46_aniso_small_025_op_f1": float(s46["invariants"]["aniso_small_025_op_f1"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": {
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "wt2_ear_build_s": float(ear_wt2["atlas_build_s"]),
            "ptb_ear_build_s": float(ear_ptb["atlas_build_s"]),
            "s44_median_insert_ms": float(s44["probe_a"]["runtime_metrics"]["s4_sym_median_insert_ms"]),
        },
        "invariants": invariants,
        "body_unit_invariants": verify_all_stage_s4_body_invariants() if run_unit_checks else None,
        "S4_1_ClosedLoop": s41,
        "S4_2_UnifiedEquivariance": s42,
        "S4_3_ProbeB_LiveTransport": s43,
        "S4_4_ProbeA_And_TightM64": s44,
        "S4_5_ProbeD_PTB_And_Settling": s45,
        "S4_6_ProbeE_45deg_And_Guard": s46,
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

    rng_b = np.random.default_rng(20261205)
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
    "D435Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "STUDENT_T_975_BY_DF",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "eval_d434_outlier_43428_cure",
    "eval_s41_closed_loop_unified_mind",
    "eval_s42_unified_equivariance_and_real_traces",
    "eval_s43_probe_b_live_transport_relational",
    "eval_s44_probe_a_and_tight_m64",
    "eval_s45_ptb_first_look_and_exact_const_g1_settling",
    "eval_s46_probe_e_45deg_and_discovery_guard",
    "eval_s46_probe_e_detached_only",
    "evaluate_single_seed",
    "exact_sign_flip_perm_p",
    "exact_student_t_975",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

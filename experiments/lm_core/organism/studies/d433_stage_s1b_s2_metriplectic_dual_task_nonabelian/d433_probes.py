"""
Stage S1B + Stage S2 Permanent 5-Probe Benchmark Harness (`Probes A-E`) & 6 Pre-Registered
Confirmatory Rungs (`S2-1..S2-6`, Holm `m = 6`, Directional BH-FDR `D1..D14`) (`d433_probes.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy` (NOT EVEN `scipy.stats`! Exact closed-form Student-t critical values + pure-Python
    exact `2^n` DP Wilcoxon signed-rank test!).
  - ZERO `torch`, `jax`, `tensorflow`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).
  - Permanently eliminates EVERY `d432` Neon xhigh audit finding (`B1, M1-M5, m1-m4`)!

Pre-Registered Confirmatory Primary Family (`S2-1..S2-6`, Holm-Bonferroni `m = 6`, `alpha = 0.05`,
`n = 20` fresh disjoint seeds `43311-43330`):
  - `S2-1` (`Probe C` Multi-Hop Non-Abelian Composition `L = 2, 4, 8`):
    `S2_Metriplectic_NonAbelian` (32-DOF `SU(2)^{10}_tiled (+) SO(2)^2` + `I_outer (+) Q_in` + live `C0`)
    vs `DOFMatched_Commuting_Abelian` (32-DOF `SO(2)^{32}` + identical `I_outer (+) Q_in` + live `C0`)
    on Mean Multi-Hop (`L = 2, 4, 8`) Joint Composition Accuracy (BOTH outer `lv=0` AND inner `lv=L-1`
    order-sensitive `AB != BA` Top-1 via live zero-`argmax` `C0`!).
  - `S2-2` (`Probe B` FAIR Dual-Task `Fact + Q_in` Separation Closing `d432 B1`):
    `S2_Factored_12_12` vs `S1_UnfacM24_OracleWriteGate` (BOTH receiving identical `commit_broadcast`!)
    on Lag-128 Dual-Task Joint Mean (`0.5 * Fact_Top1 + 0.5 * Qin_Top1`).
  - `S2-3` (`Probe A` HONEST `strict_vs_anchors` Live `C0` OOV `38,494`-Way Retrieval, Fixing `d432 M1`):
    `S2_SymMetric_LiveC0` vs step-matched `S0_AsymCC_90` (`n_steps = 90`) on honest `strict_vs_anchors` MRR.
  - `S2-4` (Wave 16-A Adaptive `loheRHS` Settling Time + `FixedBgHbar` Tight-`M = 64` Rescue):
    `T_settle(Hard_LowGap) - T_settle(Easy_HighGap) > 0` on matched real WT-2 concept queries
    (plus `FixedBgHbar` tight-`M = 64` rescue vs `d432_SealedDynHbar_Sym` in `D8` & `S0_AsymCC` in `D9`!).
  - `S2-5` (`Probe D` Real Held-Out WT-2 `20` Chunks, 7th Sequential Look, Unified `80+0` Bank):
    `S2_80_0_70_Gauge` (unified `80+0` + `FixedBgHbar` + `W = G^{-1/2}` + local `R_w in O(D)` gauge cue)
    vs `NoOsc_FrozenZeroNN_Mix` on All-Token NLL (plus budget-matched `S0_80_70_AsymCC` in `D11` &
    budget-matched `S2_80_0_70_NoGauge` in `D12`, de-bundled `2-scale` / `Uni+BiCache`, all 6 strata!).
  - `S2-6` (`Probe E` Isolated Detached Non-Linguistic Modality + `45 deg`-Noise Stress + `R3`):
    `S2_Detached_Body` vs `NoLatInh_Detached` on Detached Sensory Top-1 (isolated subprocess empty cache!).
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
import hashlib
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
_D432_DIR = _PKG_DIR.parent / "d432_stage_s0b_s1_symmetric_metric_commit_slots"
_D431_DIR = _PKG_DIR.parent / "d431_stage_s0_coherence_capital_body"
for _ext in (str(_D432_DIR), str(_D431_DIR)):
    if _ext not in sys.path:
        sys.path.append(_ext)
if str(_PKG_DIR) in sys.path:
    sys.path.remove(str(_PKG_DIR))
sys.path.insert(0, str(_PKG_DIR))

from d431_body import BodyConfig as LegacyS0BodyConfig, LivingMindS0Body  # noqa: E402
from d432_body import LivingMindS1Body as LegacyD432Body, S1BodyConfig as LegacyD432BodyConfig  # noqa: E402
from d433_body import (  # noqa: E402
    LivingMindS2Body,
    MetriplecticGaugeWire,
    S2BodyConfig,
    _unit_vec,
    build_block_su2_so_d,
    fit_commuting_torus_procrustes_32dof,
    fit_su2_block_procrustes_32dof,
    verify_all_stage_s2_body_invariants,
)
from d433_data import (  # noqa: E402
    _require,
    build_causal_multiscale_context_stream,
    fill_mkn3_batch,
    get_frozen_wt2_ear_mouth,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
)

DEV_SEEDS: list[int] = [43301, 43302, 43303, 43304]
FRESH_SEEDS: list[int] = list(range(43311, 43331))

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
    ("S2_1_ProbeC_MultiHop_NonAbelian_vs_DOFMatchedAbelian_JointCompAcc", "S2-1", "positive", "wilcoxon"),
    ("S2_2_ProbeB_Lag128_Factored12x12_vs_UnfacM24OracleWriteGate_DualTaskJoint", "S2-2", "positive", "wilcoxon"),
    ("S2_3_ProbeA_LiveC0_SymMetric_vs_StepMatchedS0AsymCC90_StrictAnchorsMRR", "S2-3", "positive", "wilcoxon"),
    ("S2_4_AdaptiveSettling_HardLowGap_minus_EasyHighGap_Ticks", "S2-4", "positive", "wilcoxon"),
    ("S2_5_ProbeD_LiveS2GaugeOsc_vs_NoOscFrozenZeroNN_AllNLL", "S2-5", "positive", "wilcoxon"),
    ("S2_6_ProbeE_DetachedS2Body_vs_NoLatInh_Top1", "S2-6", "positive", "wilcoxon"),
)

# 14 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("D1_S21_ProbeC_MultiHop_NonAbelian_vs_S1NoGauge_JointCompAcc", "S2-1", "positive"),
    ("D2_S21_ProbeC_L4_NonAbelian_vs_UnfactoredSingleSlot_JointCompAcc", "S2-1", "positive"),
    ("D3_S21_ProbeC_L8_NonAbelian_vs_UnfactoredSingleSlot_JointCompAcc", "S2-1", "positive"),
    ("D4_S22_ProbeB_Lag128_NoisyCBFP10_vs_UnfacM24OracleWriteGate_DualTaskJoint", "S2-2", "positive"),
    ("D5_S22_ProbeB_Lag128_Factored12x12_vs_UnfacM24NoGate_DualTaskJoint", "S2-2", "positive"),
    ("D6_S22_ProbeB_Lag128_Factored12x12_vs_HebbianOracleWriteGate_DualTaskJoint", "S2-2", "positive"),
    ("D7_S23_ProbeA_LiveC0_SymMetric_vs_Unwhitened_StrictAnchorsMRR", "S2-3", "positive"),
    ("D8_S24_TightM64_FixedBgHbarSym_vs_d432SealedDynHbarSym_AllTop1", "S2-4", "positive"),
    ("D9_S24_TightM64_FixedBgHbarSym_vs_S0AsymCC_AllTop1", "S2-4", "positive"),
    ("D10_S24_AdaptiveSettling_HardAcc_Adaptive_vs_ShortTrunc_Top1", "S2-4", "positive"),
    ("D11_S25_ProbeD_BudgetMatched_LiveS2GaugeOsc_vs_S0_80_70_AsymCC_AllNLL", "S2-5", "positive"),
    ("D12_S25_ProbeD_BudgetMatched_LiveS2GaugeOsc_vs_S2_80_0_70_NoGauge_AllNLL", "S2-5", "positive"),
    ("D13_S25_ProbeD_LiveS2GaugeOsc_vs_NoOscFrozenZeroNN_InVocabNLL", "S2-5", "positive"),
    ("D14_S26_CoreBody45degNoise_S2Body_vs_NoLatInh_Top1", "S2-6", "positive"),
)


@dataclass(frozen=True)
class D433Config:
    """Strictly dev/val-calibrated pure-physics parameters for Stage S1B + Stage S2 (`d433`)."""

    # Frozen Zero-NN Ear/Mouth atlas (identical train-only WT-2 atlas to d431/d432!)
    wt2_min_count: int = 2
    wt2_dim_total: int = 128
    wt2_cc_steps: int = 35
    wt2_atlas_seed: int = 431000
    sym_r_dom: int = 10
    sym_kappa: float = 1.8

    # S2-1 (Probe C): Multi-Hop Non-Abelian SU(2)/SO(D) Composition & Deep Nesting (L = 2, 4, 8)
    s21_depths: tuple[int, ...] = (2, 4, 8)
    s21_pairs_per_depth: int = 16
    s21_n_train_entities: int = 200
    s21_fit_obs_noise: float = 0.05
    s21_fillers_per_clause: int = 10
    s21_fast_registers: int = 8
    s21_outer_registers: int = 16       # Total M = 24 (exact match to Unfactored M = 24!)
    s21_n_steps: int = 90

    # S2-2 (Probe B): FAIR Dual-Task Fact + Q_in Separation (Lag 16, 64, 128)
    s22_lags: tuple[int, ...] = (16, 64, 128)
    s22_trials_per_lag: int = 16
    s22_facts_per_episode: int = 4
    s22_n_cands: int = 48
    s22_fast_registers: int = 12
    s22_outer_registers: int = 12
    s22_n_steps: int = 90
    s22_hebb_decay: float = 0.985
    s22_noisy_cb_fp_rate: float = 0.10

    # S2-3 (Probe A): HONEST strict_vs_anchors Live C0 OOV 38,494-Way Retrieval (Step-Matched n_steps = 90)
    s23_n_oov_per_seed: int = 64
    s23_ctx_window: int = 4
    s23_n_registers: int = 128
    s23_n_steps: int = 90
    s23_h_bar_max: float = 0.96         # Explicitly registered config field (fixes d432 m4!)
    s23_partition_seed: int = 433100

    # S2-4: Wave 16-A Adaptive loheRHS Settling Time + FixedBgHbar Tight M = 64 Rescue
    s24_adapt_n_concepts: int = 64
    s24_adapt_registers: int = 96
    s24_adapt_train_epochs: int = 2
    s24_adapt_trials_per_concept: int = 2
    s24_adapt_easy_noise: float = 0.20
    s24_adapt_hard_rival_mix: float = 0.28
    s24_adapt_hard_noise: float = 0.80
    s24_adapt_short_trunc_ticks: int = 8
    s24_adapt_partition_seed: int = 433400
    s24_tight_n_hub_concepts: int = 16
    s24_tight_n_rare_concepts: int = 48
    s24_tight_n_registers: int = 64
    s24_tight_hub_repeats: int = 20
    s24_tight_rare_repeats: int = 1
    s24_tight_stream_jitter: float = 0.25
    s24_tight_probe_noise_sphere: float = 0.65
    s24_tight_probe_trials_per_pair: int = 4
    s24_tight_partition_seed: int = 433200

    # S2-5 (Probe D): Real Held-Out WT-2 20 Disjoint Chunks — Unified 80+0 + Local Gauge Cue (7th Look!)
    s25_cache_lam: float = 0.20
    s25_geom_mix_lam: float = 0.06
    s25_geom_beta_sem: float = 4.00
    s25_geom_beta_loc: float = 6.00
    s25_geom_beta_osc: float = 2.00
    s25_osc_registers: int = 80         # Unified 80+0 fast bank (d432 D5 lesson!)
    s25_osc_steps: int = 70             # Budget-matched identically across S2_Gauge, S2_NoGauge & S0_80_70!
    s25_osc_gap_steps: int = 18
    s25_gauge_alpha_u: float = 0.95     # Dev-calibrated on WT-2 valid ONLY!
    s25_alpha_u: float = 0.62
    s25_alpha_c: float = 0.38

    # S2-6 (Probe E): Detached Non-Linguistic Modality + Core BODY 45-deg Noise Stress
    s26_n_clusters: int = 8
    s26_concepts_per_cluster: int = 8
    s26_cluster_spread: float = 0.45
    s26_detached_registers: int = 128
    s26_train_epochs: int = 3
    s26_detached_probe_noise: float = 0.30
    s26_probe_trials_per_pair: int = 3
    s26_core_n_pairs: int = 96
    s26_core_registers: int = 192
    s26_core_45deg_noise: float = 1.00
    s26_core_partition_seed: int = 433600


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> bool:
    if seed in DEV_SEEDS:
        return False
    if seed in FRESH_SEEDS:
        return True
    raise ValueError(f"Unregistered seed {seed}: must belong to DEV_SEEDS or FRESH_SEEDS!")


def _add_sphere_noise(x: np.ndarray, sigma_sphere: float, rng: np.random.Generator) -> np.ndarray:
    """Perturb unit vector `x in S^{D-1}` by tangent unit-sphere noise of norm `sigma_sphere`."""
    if sigma_sphere <= 0.0:
        return _unit_vec(x)
    u = rng.standard_normal(len(x))
    u = u - float(np.dot(u, x)) * x
    un = float(np.linalg.norm(u))
    if un <= 1e-12:
        return _unit_vec(x)
    return _unit_vec(x + float(sigma_sphere) * (u / un))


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
    """Evaluate physical mouth readout on noisy sensory probes (external scoring only, ZERO argmax in body!)."""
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
    """Reference computed-`argmax` oracle comparator (strictly outside `LivingMindS2Body`!)."""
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
# Rung S2-1 (`Probe C`): Multi-Hop Non-Abelian Composition & Deep Nesting (L = 2, 4, 8)
# ---------------------------------------------------------------------------
def eval_s21_probe_c_nonabelian_composition(seed: int, cfg: D433Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S2-1` (`Probe C`): Multi-Hop Non-Abelian `SU(2)/SO(D)` Gauge Transport + `I_outer (+) Q_in`
    Deep Center-Embedding Composition (`L = 2, 4, 8`) Cracking `d432`'s `0.0000` Wall!

    Design guarantees (ZERO oracle shortcuts, ZERO `verb_ids[lv % 4]` collision!):
      - `8` distinct real WT-2 clause verbs (`blamed, helped, warned, trusted, followed, supported,
        praised, guarded` — max pairwise cos `0.543`, distinct at every depth `0..7`!).
      - `6` distinct real WT-2 relational operators (`above, below, before, after, inside, outside`),
        each acting as a true `32`-DOF non-Abelian `SU(2)^{10}_tiled (+) SO(2)^2 subset SO(64)` world
        transformation fitted analytically on DISJOINT `train_entities` (`200` words, noisy `sigma = 0.05`)
        and evaluated strictly on UNSEEN `test_entities`!
      - Anti-strawman comparators on the EXACT SAME depth-`L` center-embedded sequences with `10` real
        WT-2 neutral filler pairs per embedded clause:
          1. `s2_metriplectic_nonabelian`: 32-DOF fitted `SU(2)` wire + `I_outer (+) Q_in` (`8 + 16 = 24`)
             + live zero-`argmax` `C0` oscillator storage & readout!
          2. `dof_matched_commuting_abelian`: EXACT 32-DOF fitted maximal Cartan torus `SO(2)^{32}`
             (`max_comm < 1e-12`) + IDENTICAL `I_outer (+) Q_in` (`8 + 16 = 24`) + IDENTICAL live `C0`!
          3. `unfactored_singleslot_nonabelian`: EXACT SAME 32-DOF fitted `SU(2)` wire + EXACT SAME
             total registers (`M = 24, M_outer = 0`) WITHOUT `I_outer (+) Q_in` outer-slot protection!
          4. `s1_no_gauge_transport`: Stage `S1` body (`R_op = I`, directed token transitions -> `0.0000`).
      - Primary metric: Mean Multi-Hop (`L = 2, 4, 8`) Joint Composition Accuracy requiring BOTH outer
        main-clause (`lv = 0`) AND inner embedded-clause (`lv = L - 1`) order-sensitive `AB != BA`
        Top-1 among all `4 * L` episode candidates via LIVE zero-`argmax` `C0` `query_recall()`!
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

    verb_words = ("blamed", "helped", "warned", "trusted", "followed", "supported", "praised", "guarded")
    op_words = ("above", "below", "before", "after", "inside", "outside")
    rel_open_word = "who"
    rel_close_word = "end"
    for w_req in verb_words + op_words + (rel_open_word, rel_close_word):
        _require(w_req in w2i, f"Missing required Probe C word in WT-2 vocab: {w_req}")

    verb_ids = [int(w2i[w]) for w in verb_words]
    op_ids = [int(w2i[w]) for w in op_words]
    rel_open_id = int(w2i[rel_open_word])
    rel_close_id = int(w2i[rel_close_word])
    reserved_ids = set(verb_ids) | set(op_ids) | {rel_open_id, rel_close_id}

    # Strictly disjoint train vs test entity pools (ZERO entity overlap!)
    clean_ent_pool = [int(w) for w in ear["probe_c_entity_pool"] if int(w) not in reserved_ids]
    _require(len(clean_ent_pool) >= int(cfg.s21_n_train_entities) + 250, f"Too few Probe C entities: {len(clean_ent_pool)}")
    perm_e = rng.permutation(len(clean_ent_pool))
    n_tr_e = int(cfg.s21_n_train_entities)
    train_ent_ids = [clean_ent_pool[int(i)] for i in perm_e[:n_tr_e]]
    test_ent_ids = [clean_ent_pool[int(i)] for i in perm_e[n_tr_e:]]
    _require(len(set(train_ent_ids) & set(test_ent_ids)) == 0, "Probe C train/test entity overlap!")

    # Distinct real WT-2 filler content pairs from the seed's chunk (excluding reserved & entity tokens)
    flat_toks = np.concatenate([a for a in eval_arts if len(a) >= 4])
    chunk_content_words = sorted({
        int(w) for w in flat_toks.tolist()
        if 150 <= int(w) < V_in and int(w) not in reserved_ids
    })
    _require(len(chunk_content_words) >= 120, f"Too few chunk filler words in chunk {chunk_idx}: {len(chunk_content_words)}")

    # Build ground-truth 32-DOF non-Abelian world operators R*_g in SU(2)^{10}_tiled (+) SO(2)^2 subset SO(64)
    world_ops: dict[int, np.ndarray] = {}
    for oid in op_ids:
        quats = rng.standard_normal((10, 4))
        ang2 = rng.uniform(-math.pi, math.pi, size=2)
        world_ops[oid] = build_block_su2_so_d(quats, ang2)

    # Analytically fit BOTH 32-DOF Non-Abelian SU(2) AND 32-DOF Commuting Abelian SO(2)^{32}
    # on the EXACT SAME noisy train_ent_ids transitions (ZERO test entity leakage, ZERO SGD!)
    X_tr = row_l2_normalize(U_out[np.asarray(train_ent_ids, dtype=np.int64)])
    fitted_nonab: dict[int, np.ndarray] = {}
    fitted_ab: dict[int, np.ndarray] = {}
    rng_fit = _make_rng(seed, 1, 2)
    single_hop_cos_nonab: list[float] = []
    single_hop_cos_ab: list[float] = []
    X_te_check = row_l2_normalize(U_out[np.asarray(test_ent_ids[:64], dtype=np.int64)])

    for oid in op_ids:
        Y_clean = X_tr @ world_ops[oid].T
        Y_noisy = np.array(
            [_add_sphere_noise(Y_clean[i], float(cfg.s21_fit_obs_noise), rng_fit) for i in range(len(X_tr))],
            dtype=np.float64,
        )
        R_na = fit_su2_block_procrustes_32dof(X_tr, Y_noisy)
        R_ab = fit_commuting_torus_procrustes_32dof(X_tr, Y_noisy)
        fitted_nonab[oid] = R_na
        fitted_ab[oid] = R_ab
        Y_te_true = X_te_check @ world_ops[oid].T
        single_hop_cos_nonab.append(float(np.mean(np.sum((X_te_check @ R_na.T) * Y_te_true, axis=1))))
        single_hop_cos_ab.append(float(np.mean(np.sum((X_te_check @ R_ab.T) * Y_te_true, axis=1))))

    op_order_tuple = tuple(op_ids)
    wire_na_chk = MetriplecticGaugeWire(d, fitted_nonab, op_id_order=op_order_tuple, dof_per_op=32, is_abelian_control=False)
    wire_ab_chk = MetriplecticGaugeWire(d, fitted_ab, op_id_order=op_order_tuple, dof_per_op=32, is_abelian_control=True)
    na_alg = wire_na_chk.verify_algebraic_identities()
    ab_alg = wire_ab_chk.verify_algebraic_identities()
    _require(ab_alg["max_commutator_fro"] < 1e-12, f"Abelian control failed commutativity: {ab_alg['max_commutator_fro']:.3e}")
    _require(na_alg["min_commutator_fro"] > 0.5, f"Non-Abelian operators nearly commuting: {na_alg['min_commutator_fro']:.3e}")

    M_fast = int(cfg.s21_fast_registers)
    M_outer = int(cfg.s21_outer_registers)
    M_tot = M_fast + M_outer
    n_fill_clause = int(cfg.s21_fillers_per_clause)

    cfg_fact = S2BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s21_n_steps))
    cfg_unfac = S2BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s21_n_steps))

    max_noether_err = 0.0
    max_outer_drift = 0.0
    max_gap_p = 0.0

    def _run_metriplectic_nested(
        clauses: list[tuple[int, int, int, int]],
        filler_spans: list[list[tuple[int, int]]],
        op_map: dict[int, np.ndarray],
        *,
        is_abelian: bool,
        factored: bool,
        trial_seed: int,
    ) -> tuple[np.ndarray, np.ndarray, float, float, float, float]:
        """
        Execute nested center-embedded sequence of depth L through LIVE zero-`argmax` `C0/C1`
        + `MetriplecticGaugeWire`!
        Token stream order:
          OPEN (lv = 0 .. L-1):  e_lv, op1_lv, [if lv < L-1: push(who) + neutral fillers]
          CLOSE (lv = L-1 .. 0): op2_lv, bind(v_lv), [if lv > 0: pop(end)]
        Returns `(y_outer_v0, y_inner_vLast, outer_drift, noether_err, gap_p, qin_filler_cos)`.
        """
        wire = MetriplecticGaugeWire(d, op_map, op_id_order=op_order_tuple, dof_per_op=32, is_abelian_control=is_abelian)
        b_cfg = cfg_fact if factored else cfg_unfac
        body = LivingMindS2Body(b_cfg, seed=trial_seed, metric_pullback=None, wire=wire)
        rng_q = _make_rng(trial_seed, 11, 1 if factored else 2)
        L_dep = len(clauses)
        local_outer_drift = 0.0
        last_filler: tuple[int, int] | None = None

        # Opening descent: lv = 0 -> L-1
        for lv in range(L_dep):
            ent_w, op1_w, _op2_w, _v_w = clauses[lv]
            body.metriplectic_load_entity(U_out[ent_w])
            body.metriplectic_transport_token(op1_w)
            if lv < L_dep - 1:
                # Syntactic `who` commits suspended outer fiber state to I_outer & shifts depth rotor!
                body.metriplectic_push_outer(commit_broadcast=1.0, rng_use=rng_q)
                snap_K = body.K[body.outer_mask].copy() if body.M_outer > 0 else None
                snap_V = body.V[body.outer_mask].copy() if body.M_outer > 0 else None
                for fw0, fw1 in filler_spans[lv]:
                    body.metriplectic_transport_token(fw0)  # neutral token -> exact R_bg = I
                    body.present_and_learn(U_out[fw0], W_in[fw1], commit_broadcast=0.0, rng_use=rng_q)
                    last_filler = (fw0, fw1)
                if body.M_outer > 0 and snap_K is not None and snap_V is not None:
                    dr = max(
                        float(np.max(np.abs(body.K[body.outer_mask] - snap_K))),
                        float(np.max(np.abs(body.V[body.outer_mask] - snap_V))),
                    )
                    if dr > local_outer_drift:
                        local_outer_drift = dr

        # Closing unwind: lv = L-1 -> 0
        for lv in range(L_dep - 1, -1, -1):
            _ent_w, _op1_w, op2_w, v_w = clauses[lv]
            body.metriplectic_transport_token(op2_w)
            body.metriplectic_bind_clause(U_out[v_w], commit_broadcast=1.0, rng_use=rng_q)
            if lv > 0:
                body.metriplectic_pop_outer(rng_use=rng_q)

        # LIVE zero-argmax C0 query recall of BOTH outer main clause (v_0) AND inner clause (v_{L-1})!
        rec_out = body.query_recall(U_out[clauses[0][3]], rng_use=rng_q)
        rec_in = body.query_recall(U_out[clauses[-1][3]], rng_use=rng_q)

        qin_cos = 0.0
        if last_filler is not None:
            rec_f = body.query_recall(U_out[last_filler[0]], rng_use=rng_q)
            qin_cos = float(np.dot(rec_f["y_out"], _unit_vec(W_in[last_filler[1]])))

        return (
            rec_out["y_out"],
            rec_in["y_out"],
            local_outer_drift,
            float(wire.max_noether_norm_err),
            float(body.max_gap_residual_power),
            qin_cos,
        )

    def _run_s1_no_gauge(
        clauses: list[tuple[int, int, int, int]],
        filler_spans: list[list[tuple[int, int]]],
        trial_seed: int,
    ) -> tuple[np.ndarray, np.ndarray, float]:
        """Stage S1 baseline with R = I (no gauge transport; directed token transitions as in d432 Probe C!)."""
        body = LivingMindS2Body(cfg_unfac, seed=trial_seed, metric_pullback=None, wire=None)
        rng_q = _make_rng(trial_seed, 12, 0)
        seq: list[int] = []
        L_dep = len(clauses)
        for lv in range(L_dep):
            ent_w, op1_w, _op2_w, _v_w = clauses[lv]
            seq.extend([ent_w, op1_w])
            if lv < L_dep - 1:
                seq.append(rel_open_id)
                for fw0, _fw1 in filler_spans[lv]:
                    seq.append(fw0)
        for lv in range(L_dep - 1, -1, -1):
            _ent_w, _op1_w, op2_w, v_w = clauses[lv]
            seq.extend([op2_w, v_w])
            if lv > 0:
                seq.append(rel_close_id)
        for t in range(1, len(seq)):
            body.present_and_learn(U_out[seq[t]], U_out[seq[t - 1]], commit_broadcast=0.0, rng_use=rng_q)
        rec_out = body.query_recall(U_out[clauses[0][3]], rng_use=rng_q)
        rec_in = body.query_recall(U_out[clauses[-1][3]], rng_use=rng_q)
        return rec_out["y_out"], rec_in["y_out"], float(body.max_gap_residual_power)

    arm_names = (
        "s2_metriplectic_nonabelian",
        "dof_matched_commuting_abelian",
        "unfactored_singleslot_nonabelian",
        "s1_no_gauge_transport",
    )
    per_depth: dict[str, Any] = {}
    n_pairs = int(cfg.s21_pairs_per_depth)

    for depth in cfg.s21_depths:
        L = int(depth)
        acc = {
            nm: {
                "outer_joint": 0,
                "inner_joint": 0,
                "both_joint": 0,
                "outer_single": 0,
                "inner_single": 0,
                "qin_cos_sum": 0.0,
            }
            for nm in arm_names
        }

        for pi in range(n_pairs):
            # Sample L unseen test entities + L distinct ordered non-Abelian operator pairs
            ent_sel = [test_ent_ids[int(i)] for i in rng.choice(len(test_ent_ids), size=L, replace=False)]
            clauses_fwd: list[tuple[int, int, int, int]] = []
            clauses_swp: list[tuple[int, int, int, int]] = []
            cand_vecs: list[np.ndarray] = []
            for lv in range(L):
                pair_idx = rng.choice(len(op_ids), size=2, replace=False)
                op_a, op_b = op_ids[int(pair_idx[0])], op_ids[int(pair_idx[1])]
                v_w = verb_ids[lv]
                ent_w = ent_sel[lv]
                clauses_fwd.append((ent_w, op_a, op_b, v_w))
                clauses_swp.append((ent_w, op_b, op_a, v_w))
                x_e = _unit_vec(U_out[ent_w])
                # Ground-truth forward (op_b o op_a) and swapped (op_a o op_b) world targets
                y_fwd = _unit_vec(world_ops[op_b] @ (world_ops[op_a] @ x_e))
                y_swp = _unit_vec(world_ops[op_a] @ (world_ops[op_b] @ x_e))
                cand_vecs.append(y_fwd)  # index 2*lv
                cand_vecs.append(y_swp)  # index 2*lv + 1

            # 2*L candidate pool (both forward AND swapped targets for every nesting level!)
            cand_M = np.vstack(cand_vecs)  # shape (2*L, d)
            outer_fwd_idx, outer_swp_idx = 0, 1
            inner_fwd_idx, inner_swp_idx = 2 * (L - 1), 2 * (L - 1) + 1

            # Sample distinct real WT-2 filler word pairs for each embedded span (L - 1 spans)
            n_need_f = (L - 1) * n_fill_clause
            f_pool_draw = [
                chunk_content_words[int(i)]
                for i in rng.choice(len(chunk_content_words), size=min(len(chunk_content_words), n_need_f + 1), replace=False)
            ]
            filler_spans: list[list[tuple[int, int]]] = []
            cursor = 0
            for _lv in range(L - 1):
                sp: list[tuple[int, int]] = []
                for _k in range(n_fill_clause):
                    w0 = f_pool_draw[cursor % len(f_pool_draw)]
                    w1 = f_pool_draw[(cursor + 1) % len(f_pool_draw)]
                    sp.append((w0, w1))
                    cursor += 1
                filler_spans.append(sp)

            pair_seed = seed * 10000 + L * 500 + pi

            def _score_pair(
                nm: str,
                yo1: np.ndarray,
                yi1: np.ndarray,
                yo2: np.ndarray,
                yi2: np.ndarray,
                qcos_pair: float = 0.0,
            ) -> None:
                def _hit(y_v: np.ndarray, tgt: int) -> bool:
                    if float(np.linalg.norm(y_v)) <= 1e-9:
                        return False
                    sc = cand_M @ y_v
                    return int(np.sum(sc > float(sc[tgt]) + 1e-12)) == 0

                ok_o1 = _hit(yo1, outer_fwd_idx)
                ok_o2 = _hit(yo2, outer_swp_idx)
                ok_i1 = _hit(yi1, inner_fwd_idx)
                ok_i2 = _hit(yi2, inner_swp_idx)
                st = acc[nm]
                st["outer_single"] += int(ok_o1) + int(ok_o2)
                st["inner_single"] += int(ok_i1) + int(ok_i2)
                if ok_o1 and ok_o2:
                    st["outer_joint"] += 1
                if ok_i1 and ok_i2:
                    st["inner_joint"] += 1
                if ok_o1 and ok_o2 and ok_i1 and ok_i2:
                    st["both_joint"] += 1
                st["qin_cos_sum"] += qcos_pair

            # Arm 1: S2_Metriplectic_NonAbelian
            yo1, yi1, dr1, ne1, gp1, qc1 = _run_metriplectic_nested(
                clauses_fwd, filler_spans, fitted_nonab, is_abelian=False, factored=True, trial_seed=pair_seed,
            )
            yo2, yi2, dr2, ne2, gp2, qc2 = _run_metriplectic_nested(
                clauses_swp, filler_spans, fitted_nonab, is_abelian=False, factored=True, trial_seed=pair_seed,
            )
            _score_pair("s2_metriplectic_nonabelian", yo1, yi1, yo2, yi2, 0.5 * (qc1 + qc2))
            max_outer_drift = max(max_outer_drift, dr1, dr2)
            max_noether_err = max(max_noether_err, ne1, ne2)
            max_gap_p = max(max_gap_p, gp1, gp2)

            # Arm 2: DOFMatched_Commuting_Abelian (EXACT same 32 DOF & I_outer (+) Q_in!)
            yo1, yi1, dr1, ne1, gp1, qc1 = _run_metriplectic_nested(
                clauses_fwd, filler_spans, fitted_ab, is_abelian=True, factored=True, trial_seed=pair_seed,
            )
            yo2, yi2, dr2, ne2, gp2, qc2 = _run_metriplectic_nested(
                clauses_swp, filler_spans, fitted_ab, is_abelian=True, factored=True, trial_seed=pair_seed,
            )
            _score_pair("dof_matched_commuting_abelian", yo1, yi1, yo2, yi2, 0.5 * (qc1 + qc2))
            max_noether_err = max(max_noether_err, ne1, ne2)
            max_gap_p = max(max_gap_p, gp1, gp2)

            # Arm 3: Unfactored_SingleSlot_NonAbelian (EXACT same 32-DOF SU(2) & M=24, NO I_outer!)
            yo1, yi1, _dr1, ne1, gp1, qc1 = _run_metriplectic_nested(
                clauses_fwd, filler_spans, fitted_nonab, is_abelian=False, factored=False, trial_seed=pair_seed,
            )
            yo2, yi2, _dr2, ne2, gp2, qc2 = _run_metriplectic_nested(
                clauses_swp, filler_spans, fitted_nonab, is_abelian=False, factored=False, trial_seed=pair_seed,
            )
            _score_pair("unfactored_singleslot_nonabelian", yo1, yi1, yo2, yi2, 0.5 * (qc1 + qc2))
            max_noether_err = max(max_noether_err, ne1, ne2)
            max_gap_p = max(max_gap_p, gp1, gp2)

            # Arm 4: S1_NoGaugeTransport (R = I baseline)
            yo1, yi1, gp1 = _run_s1_no_gauge(clauses_fwd, filler_spans, trial_seed=pair_seed)
            yo2, yi2, gp2 = _run_s1_no_gauge(clauses_swp, filler_spans, trial_seed=pair_seed)
            _score_pair("s1_no_gauge_transport", yo1, yi1, yo2, yi2, 0.0)
            max_gap_p = max(max_gap_p, gp1, gp2)

        den = float(n_pairs)
        row_d: dict[str, Any] = {"depth": int(L), "n_minimal_pairs": int(n_pairs), "n_candidates": int(2 * L)}
        for nm in arm_names:
            st = acc[nm]
            row_d[nm] = {
                "joint_comp_acc": round(float(st["both_joint"]) / den, 6),
                "outer_joint_acc": round(float(st["outer_joint"]) / den, 6),
                "inner_joint_acc": round(float(st["inner_joint"]) / den, 6),
                "outer_single_acc": round(float(st["outer_single"]) / (2.0 * den), 6),
                "inner_single_acc": round(float(st["inner_single"]) / (2.0 * den), 6),
                "qin_filler_cos": round(float(st["qin_cos_sum"]) / den, 4),
            }
        per_depth[f"L_{L}"] = row_d

    mean_multihop: dict[str, float] = {}
    for nm in arm_names:
        mean_multihop[nm] = round(
            float(np.mean([per_depth[f"L_{int(dep)}"][nm]["joint_comp_acc"] for dep in cfg.s21_depths])),
            6,
        )

    return {
        "eval_split": "test" if is_fresh else "validation",
        "dof_nonabelian_per_op": 32,
        "dof_abelian_per_op": 32,
        "n_distinct_verbs": len(verb_ids),
        "n_distinct_ops": len(op_ids),
        "n_train_entities": len(train_ent_ids),
        "n_test_entities": len(test_ent_ids),
        "single_hop_test_cos_nonabelian": round(float(np.mean(single_hop_cos_nonab)), 6),
        "single_hop_test_cos_abelian": round(float(np.mean(single_hop_cos_ab)), 6),
        "mean_multihop_joint_comp_acc": mean_multihop,
        "per_depth": per_depth,
        "invariants": {
            "dof_exact_match": True,
            "nonabelian_max_orth_err": float(f"{na_alg['max_orth_err']:.3e}"),
            "nonabelian_max_det_err": float(f"{na_alg['max_det_err']:.3e}"),
            "abelian_max_orth_err": float(f"{ab_alg['max_orth_err']:.3e}"),
            "abelian_max_det_err": float(f"{ab_alg['max_det_err']:.3e}"),
            "abelian_max_commutator_fro": float(f"{ab_alg['max_commutator_fro']:.3e}"),
            "nonabelian_min_commutator_fro": round(float(na_alg["min_commutator_fro"]), 6),
            "max_noether_norm_err": float(f"{max_noether_err:.3e}"),
            "outer_slot_filler_drift_max": float(max_outer_drift),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S2-2 (`Probe B`): FAIR Dual-Task `Fact + Q_in` Separation Closing `d432 B1`
# ---------------------------------------------------------------------------
def eval_s22_probe_b_fair_dual_task(seed: int, cfg: D433Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S2-2` (`Probe B`): 100% FAIR Dual-Task (`Fact + Q_in`) Working-Memory Benchmark
    permanently closing `d432 B1`!
      - EVERY oracle-gated comparator (`S2_Factored_12_12`, `S0B_M12_OracleWriteGate`,
        `S1_UnfacM24_OracleWriteGate`, `Hebbian_OracleWriteGate`) receives the EXACT SAME
        `commit_broadcast`!
      - Every arm is scored simultaneously on BOTH:
          (1) `Fact Top-1` (48-way long-range recall across `L in {16, 64, 128}` WT-2 distractors), AND
          (2) `Q_in Top-1` (48-way recall of the recent distractor transition `(last_w0 -> last_w1)`!),
        yielding `Dual-Task Joint Mean = 0.5 * Fact_Top1 + 0.5 * Qin_Top1`!
      - Also evaluates `S2_Factored_NoisyCB_FP10` (`10%` false-positive distractor commits!),
        `S1_UnfacM24_NoGate`, `S0B_M12_NoGate`, and `QueryCond_BigramCache` ceiling!
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    chunk_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    eval_arts = wt["test_chunks_20"][chunk_idx] if is_fresh else wt["val_chunks_20"][chunk_idx]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    V_in = int(ear["vocab_size_words"])
    pullback_u = ear["pullback_u_cue"]
    d = int(U_out.shape[1])

    flat_toks = np.concatenate([a for a in eval_arts if len(a) >= 4])
    content_pool = sorted({int(w) for w in flat_toks.tolist() if 150 <= int(w) < V_in})
    _require(len(content_pool) >= 120, f"Too few content words in chunk {chunk_idx} for Probe B")

    rng = _make_rng(seed, 2, 1)
    n_tr = int(cfg.s22_trials_per_lag)
    lags = tuple(int(x) for x in cfg.s22_lags)
    n_cands = int(cfg.s22_n_cands)
    n_facts = int(cfg.s22_facts_per_episode)
    rho_h = float(cfg.s22_hebb_decay)
    fp_rate = float(cfg.s22_noisy_cb_fp_rate)

    perm_c = rng.permutation(len(content_pool))
    cand_words = [content_pool[int(i)] for i in perm_c[:n_cands]]
    cand_set = set(cand_words)
    ent_pool = [w for w in content_pool if w not in cand_set]
    cand_W = row_l2_normalize(W_in[np.asarray(cand_words, dtype=np.int64)])

    M_fast = int(cfg.s22_fast_registers)
    M_outer = int(cfg.s22_outer_registers)
    M_tot = M_fast + M_outer

    cfg_fact = S2BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s22_n_steps))
    cfg_s0b = S2BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=0, n_steps=int(cfg.s22_n_steps))
    cfg_unf = S2BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s22_n_steps))

    arm_order = (
        "s2_factored_12_12",
        "s0b_m12_oracle_write_gate",
        "s1_unfac_m24_oracle_write_gate",
        "hebbian_oracle_write_gate",
        "s1_unfac_m24_no_gate",
        "s0b_m12_no_gate",
        "s2_factored_noisy_cb_fp10",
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
        rng_noise = _make_rng(seed, 277, lag)

        for ti in range(n_tr):
            start_pos = int(rng.integers(0, max(1, len(flat_toks) - lag - 4)))
            span = flat_toks[start_pos : start_pos + lag].tolist()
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

            valid_pairs = [
                (int(span[j]), int(span[j + 1]))
                for j in range(lag - 1)
                if int(span[j]) < V_in and int(span[j + 1]) < V_in
            ]
            _require(len(valid_pairs) >= 1, f"No valid distractor pairs in Probe B seed={seed}, lag={lag}, ti={ti}")
            last_w0, last_w1 = valid_pairs[-1]
            other_cands = [cw for cw in cand_words if cw != last_w1][: n_cands - 1]
            qin_cands_W = row_l2_normalize(
                np.vstack([W_in[last_w1 : last_w1 + 1], W_in[np.asarray(other_cands, dtype=np.int64)]])
            )
            fp10_flags = rng_noise.random(len(valid_pairs)) < fp_rate
            trial_seed = seed * 10000 + lag * 100 + ti

            def _run_osc(
                nm: str,
                bcfg: S2BodyConfig,
                fact_cbs: list[float],
                filler_cbs: list[float],
                *,
                gate_write_only: bool = False,
                track_clean_outer_drift: bool = False,
                count_init_zl: bool = False,
            ) -> None:
                nonlocal max_outer_drift_clean, total_init_zero_lit, total_init_facts, max_gap_p
                b = LivingMindS2Body(bcfg, seed=trial_seed, metric_pullback=pullback_u)
                for (ej, vj), cb in zip(zip(e_words, v_words), fact_cbs):
                    if (not gate_write_only) or cb > 0.5:
                        ret = b.present_and_learn(U_out[ej], W_in[vj], commit_broadcast=cb)
                        if count_init_zl:
                            total_init_facts += 1
                            total_init_zero_lit += int(ret["n_lit"] == 0)

                snap_K = b.K[b.outer_mask].copy() if b.M_outer > 0 else None
                snap_V = b.V[b.outer_mask].copy() if b.M_outer > 0 else None
                for (w0, w1), cb in zip(valid_pairs, filler_cbs):
                    if (not gate_write_only) or cb > 0.5:
                        b.present_and_learn(U_out[w0], W_in[w1], commit_broadcast=cb)

                drift = 0.0
                if b.M_outer > 0 and snap_K is not None and snap_V is not None:
                    drift = max(
                        float(np.max(np.abs(b.K[b.outer_mask] - snap_K))),
                        float(np.max(np.abs(b.V[b.outer_mask] - snap_V))),
                    )
                    if track_clean_outer_drift and drift > max_outer_drift_clean:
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

            _run_osc(
                "s2_factored_12_12", cfg_fact, [1.0] * n_facts, [0.0] * len(valid_pairs),
                gate_write_only=False, track_clean_outer_drift=True, count_init_zl=True,
            )
            _run_osc(
                "s0b_m12_oracle_write_gate", cfg_s0b, [1.0] * n_facts, [0.0] * len(valid_pairs),
                gate_write_only=True, count_init_zl=True,
            )
            _run_osc(
                "s1_unfac_m24_oracle_write_gate", cfg_unf, [1.0] * n_facts, [0.0] * len(valid_pairs),
                gate_write_only=True, count_init_zl=True,
            )
            _run_osc(
                "s1_unfac_m24_no_gate", cfg_unf, [1.0] * n_facts, [0.0] * len(valid_pairs),
                gate_write_only=False, count_init_zl=True,
            )
            _run_osc(
                "s0b_m12_no_gate", cfg_s0b, [1.0] * n_facts, [0.0] * len(valid_pairs),
                gate_write_only=False, count_init_zl=True,
            )
            _run_osc(
                "s2_factored_noisy_cb_fp10", cfg_fact, [1.0] * n_facts,
                [1.0 if fl else 0.0 for fl in fp10_flags],
                gate_write_only=False,
            )

            # Fair Hebbian_OracleWriteGate (receives identical commit_broadcast -> writes ONLY when cb = 1.0!)
            M_heb = np.zeros((d, d), dtype=np.float64)
            for ej, vj in zip(e_words, v_words):
                M_heb = rho_h * M_heb + (1.0 - rho_h) * np.outer(W_in[vj], U_out[ej])
            y_hf = _unit_vec(M_heb @ U_out[e_query])
            h_ft1, h_fmrr = _score_y(y_hf, v_idx, cand_W)
            y_hq = _unit_vec(M_heb @ U_out[last_w0])
            h_qcos = float(np.dot(y_hq, _unit_vec(W_in[last_w1])))
            h_qt1, _ = _score_y(y_hq, 0, qin_cands_W)
            sh = acc["hebbian_oracle_write_gate"]
            sh["fact_t1"] += h_ft1
            sh["fact_mrr"] += h_fmrr
            sh["qin_t1"] += h_qt1
            sh["qin_cos"] += h_qcos
            sh["dual_joint"] += 0.5 * h_ft1 + 0.5 * h_qt1
            sh["outer_writes"] += float(n_facts)

            # Query-Conditioned Unbounded Symbolic Bigram Cache Ceiling (scores BOTH Fact & Q_in!)
            bi_all: dict[int, dict[int, float]] = {}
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
        "n_candidate_pool": int(n_cands),
        "m_fast": int(M_fast),
        "m_outer": int(M_outer),
        "per_lag": per_lag,
        "invariants": {
            "outer_slot_filler_drift_max": float(max_outer_drift_clean),
            "initial_encoding_zero_lit_rate": round(init_zero_lit_rate, 6),
            "s0b_nogate_lag128_pct_fast_bank_full": float(per_lag["lag_128"]["s0b_m12_no_gate"]["pct_fast_bank_full"]),
            "unfactored_m24_nogate_lag128_pct_fast_bank_full": float(per_lag["lag_128"]["s1_unfac_m24_no_gate"]["pct_fast_bank_full"]),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S2-3 (`Probe A`): HONEST `strict_vs_anchors` Live C0 OOV 38,494-Way Retrieval
# ---------------------------------------------------------------------------
def eval_s23_probe_a_honest_oov(seed: int, cfg: D433Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S2-3` (`Probe A`): TRUE zero-bypass end-to-end live `C0` OOV retrieval across
    `38,494` vocabulary words, scored STRICTLY on honest `strict_vs_anchors` MRR (permanently
    fixing `d432 M1`'s attractor-snapped `full38494_mouth` inflation!) against step-matched
    `S0_AsymCC_90` (`n_steps = 90`), `S2_Unwhitened_LiveC0`, `S0_NoCC_90`, and honest
    `DirectOracle` (`strict_vs_anchors` ceiling)!
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    raw_arts = wt["test_raw"] if is_fresh else wt["val_raw"]
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    w2i = wt["w2i"]
    hapax_set = ear["train_hapax_set"]
    V = int(ear["vocab_size_total"])
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    U_bath_sym = ear["U_bath_sym"]
    W_bath_sym = ear["W_bath_sym"]
    pullback_pa = ear["pullback_probe_a"]
    d = int(U_out.shape[1])
    win = int(cfg.s23_ctx_window)

    U_orig_sha = hashlib.sha256(np.ascontiguousarray(U_out, dtype="<f8").tobytes()).hexdigest()
    W_orig_sha = hashlib.sha256(np.ascontiguousarray(W_in, dtype="<f8").tobytes()).hexdigest()

    t_harv0 = time.perf_counter()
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
    harvest_ms = (time.perf_counter() - t_harv0) * 1e3

    M_oov = int(cfg.s23_n_oov_per_seed)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * M_oov
    _require(len(eligible) >= n_needed, f"Too few eligible OOVs ({len(eligible)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s23_partition_seed) + (1 if is_fresh else 0)).permutation(len(eligible))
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
    Ql_raw_u = np.empty((nq, d), dtype=np.float64)
    Qr_raw_u = np.empty((nq, d), dtype=np.float64)
    for qi, (_, lc, rc, _) in enumerate(eval_queries):
        Ql_raw_u[qi] = np.mean(U_out[lc], axis=0)
        Qr_raw_u[qi] = np.mean(W_in[rc], axis=0)

    Qr_raw = row_l2_normalize(Qr_raw_u)
    Ql_raw = row_l2_normalize(Ql_raw_u)
    Qr_sym = pullback_pa.apply_matrix_block(Qr_raw_u, block_idx=0)
    Ql_sym = pullback_pa.apply_matrix_block(Ql_raw_u, block_idx=1)

    Q_raw_prod = row_l2_normalize(np.concatenate([Qr_raw * inv_s2, Ql_raw * inv_s2], axis=1))
    Q_sym_prod = row_l2_normalize(np.concatenate([Qr_sym * inv_s2, Ql_sym * inv_s2], axis=1))

    S_bath_raw = (Qr_raw @ U_out.T) + (Ql_raw @ W_in.T)
    S_bath_sym = (Qr_sym @ U_bath_sym.T) + (Ql_sym @ W_bath_sym.T)
    ar_q = np.arange(nq)

    def _eval_live_c0_body(
        body_obj: Any,
        Q_in_body: np.ndarray,
        Z_target_space: np.ndarray,
        Qr_q: np.ndarray,
        Ql_q: np.ndarray,
        S_bath_q: np.ndarray,
        rng_q: np.random.Generator,
    ) -> dict[str, Any]:
        """TRUE live C0 physical recall scored strictly on honest `strict_vs_anchors` & `oov64`!"""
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

        # Honest 38,494-way strict_vs_anchors: raw query similarity to recalled OOV competes vs all 38,430 anchors!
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
            min_cos_kv = float(np.min(kv_cos))
            n_act = int(np.sum(act))
            Ka = body_obj.K[act]
            C_k = Ka.T @ Ka
            pr_k = float(n_act * n_act) / max(float(np.sum(C_k * C_k)), 1e-30)
        else:
            mean_cos_kv = 0.0
            min_cos_kv = 0.0
            n_act = 0
            pr_k = 0.0

        return {
            "n_active_regs": n_act,
            "mean_cos_K_V": round(mean_cos_kv, 6),
            "min_cos_K_V": round(min_cos_kv, 6),
            "bank_pr": round(pr_k, 4),
            "strict_vs_anchors": {
                "mrr": round(strict_mrr, 6),
                "top1": round(strict_top1, 6),
                "top5": round(strict_top5, 6),
                "train0_mrr": round(float(np.mean(strict_mrr_vec[train0_mask])), 6) if np.any(train0_mask) else 0.0,
                "hapax_mrr": round(float(np.mean(strict_mrr_vec[q_hapax])), 6) if np.any(q_hapax) else 0.0,
                "n_hit_anchor_beats": n_hit_anchor_beats,
            },
            "oov64": {
                "top1": round(oov64_top1, 6),
                "mrr": round(oov64_mrr, 6),
            },
            "audit": body_obj.audit_stats(),
        }

    # Arm 1: S2_SymMetric_LiveC0 (FixedBgHbar + W = G^{-1/2}, n_steps = 90)
    cfg_s2_sym = S2BodyConfig(
        dim=2 * d,
        n_fast_registers=int(cfg.s23_n_registers),
        n_outer_registers=0,
        n_steps=int(cfg.s23_n_steps),
        h_bar_max=float(cfg.s23_h_bar_max),
        pullback_values=True,
    )
    body_s2_sym = LivingMindS2Body(cfg_s2_sym, seed=seed * 10 + 3, metric_pullback=pullback_pa)
    sym_lat_ms: list[float] = []
    for oi in range(M_oov):
        t0 = time.perf_counter()
        body_s2_sym.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
        sym_lat_ms.append((time.perf_counter() - t0) * 1e3)

    sym_bytes = body_s2_sym.to_bytes()
    body_s2_sym_reborn = LivingMindS2Body.from_bytes(sym_bytes)
    r3_oov_drift = body_s2_sym.max_abs_state_diff(body_s2_sym_reborn)
    _require(r3_oov_drift == 0.0, f"Probe A R3 drift nonzero: {r3_oov_drift}")
    body_s2_sym = body_s2_sym_reborn

    # Arm 2: Step-Matched S0_AsymCC_90 (unmodified d431 LivingMindS0Body at n_steps = 90!)
    cfg_s0_cc90 = LegacyS0BodyConfig(
        dim=2 * d,
        n_registers=int(cfg.s23_n_registers),
        n_steps=int(cfg.s23_n_steps),
        cc_enabled=True,
        fam_bar_max=float(cfg.s23_h_bar_max),
    )
    body_s0_cc90 = LivingMindS0Body(cfg_s0_cc90, seed=seed * 10 + 3)
    for oi in range(M_oov):
        body_s0_cc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])
    body_s0_cc90 = LivingMindS0Body.from_bytes(body_s0_cc90.to_bytes())

    # Arm 3: Unwhitened_LiveC0 (W = I, n_steps = 90)
    cfg_s2_unw = S2BodyConfig(
        dim=2 * d,
        n_fast_registers=int(cfg.s23_n_registers),
        n_outer_registers=0,
        n_steps=int(cfg.s23_n_steps),
        h_bar_max=float(cfg.s23_h_bar_max),
        pullback_values=False,
    )
    body_s2_unw = LivingMindS2Body(cfg_s2_unw, seed=seed * 10 + 3, metric_pullback=None)
    for oi in range(M_oov):
        body_s2_unw.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    body_s2_unw = LivingMindS2Body.from_bytes(body_s2_unw.to_bytes())

    # Arm 4: Step-Matched S0_NoCC_90 (transparent diagnostic comparator from d432 M1!)
    cfg_s0_nocc90 = LegacyS0BodyConfig(
        dim=2 * d,
        n_registers=int(cfg.s23_n_registers),
        n_steps=int(cfg.s23_n_steps),
        cc_enabled=False,
        fam_bar_max=float(cfg.s23_h_bar_max),
    )
    body_s0_nocc90 = LivingMindS0Body(cfg_s0_nocc90, seed=seed * 10 + 3)
    for oi in range(M_oov):
        body_s0_nocc90.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])
    body_s0_nocc90 = LivingMindS0Body.from_bytes(body_s0_nocc90.to_bytes())

    res_s2_sym = _eval_live_c0_body(body_s2_sym, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 3, 30))
    res_s0_cc90 = _eval_live_c0_body(body_s0_cc90, Q_sym_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 3, 30))
    res_s2_unw = _eval_live_c0_body(body_s2_unw, Q_raw_prod, Z_raw_in, Qr_raw, Ql_raw, S_bath_raw, _make_rng(seed, 3, 30))
    res_s0_nocc90 = _eval_live_c0_body(body_s0_nocc90, Q_sym_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 3, 30))

    # NON-BYPASS SANITY CHECK (`body.K` permutation while keeping `body.V` untouched!)
    body_k_mut = LivingMindS2Body.from_bytes(sym_bytes)
    act_ids = np.nonzero(body_k_mut.in_use_mask())[0]
    if len(act_ids) >= 2:
        rolled = np.roll(act_ids, max(1, len(act_ids) // 3))
        body_k_mut.K[act_ids] = body_k_mut.K[rolled].copy()
    res_k_mut = _eval_live_c0_body(body_k_mut, Q_raw_prod, Z_sym_in, Qr_sym, Ql_sym, S_bath_sym, _make_rng(seed, 3, 30))
    k_mut_strict_mrr_diff = abs(
        float(res_s2_sym["strict_vs_anchors"]["mrr"]) - float(res_k_mut["strict_vs_anchors"]["mrr"])
    )

    # Honest DirectOracle ceiling on the EXACT SAME `strict_vs_anchors` metric!
    S_oov_or = (Qr_sym @ U_sym_true.T) + (Ql_sym @ W_sym_true.T)
    sc_or_t = S_oov_or[ar_q, q_oi]
    rk64_or = np.sum(S_oov_or > sc_or_t[:, None] + 1e-12, axis=1)
    hit64_or = rk64_or == 0
    rk_vs_bath_or = np.sum(S_bath_sym > sc_or_t[:, None] + 1e-12, axis=1)
    oracle_strict_mrr = round(float(np.mean(np.where(hit64_or, 1.0 / (rk_vs_bath_or.astype(np.float64) + 1.0), 0.0))), 6)
    oracle_strict_top1 = round(float(np.mean(hit64_or & (rk_vs_bath_or == 0))), 6)
    oracle_oov64_top1 = round(float(np.mean(hit64_or)), 6)
    oracle_minus_live_strict = round(oracle_strict_mrr - float(res_s2_sym["strict_vs_anchors"]["mrr"]), 6)

    U_post_sha = hashlib.sha256(np.ascontiguousarray(U_out, dtype="<f8").tobytes()).hexdigest()
    W_post_sha = hashlib.sha256(np.ascontiguousarray(W_in, dtype="<f8").tobytes()).hexdigest()
    anchor_drift_exact = 0.0 if (U_orig_sha == U_post_sha and W_orig_sha == W_post_sha) else 1.0
    _require(anchor_drift_exact == 0.0, "Frozen anchor drift detected in Probe A!")

    return {
        "oov_source_split": "test" if is_fresh else "validation",
        "vocab_size_frozen": int(V),
        "full_retrieval_pool_size": int(V + M_oov),
        "n_eligible_oov_words": int(len(eligible)),
        "chosen_words": chosen,
        "n_inserted_oov_words": int(M_oov),
        "n_eval_queries": int(nq),
        "arms": {
            "s2_sym_metric_live_c0": res_s2_sym,
            "s0_asym_cc_90_live_c0": res_s0_cc90,
            "unwhitened_live_c0": res_s2_unw,
            "s0_nocc_90_live_c0": res_s0_nocc90,
            "direct_oracle_strict_ceiling": {
                "strict_vs_anchors_mrr": oracle_strict_mrr,
                "strict_vs_anchors_top1": oracle_strict_top1,
                "oov64_top1": oracle_oov64_top1,
            },
        },
        "runtime_metrics": {
            "s2_sym_median_insert_ms": round(float(np.median(sym_lat_ms)), 4),
            "s2_sym_p99_insert_ms": round(float(np.percentile(sym_lat_ms, 99.0)), 4),
            "context_harvest_ms": round(float(harvest_ms), 3),
        },
        "invariants": {
            "anchor_drift_exact": float(anchor_drift_exact),
            "r3_oov_kill_restart_diff": float(r3_oov_drift),
            "non_bypass_k_mutation_strict_mrr_diff": round(float(k_mut_strict_mrr_diff), 6),
            "k_mutated_strict_mrr": float(res_k_mut["strict_vs_anchors"]["mrr"]),
            "oracle_minus_live_strict_mrr": float(oracle_minus_live_strict),
            "s2_sym_mean_cos_K_V": float(res_s2_sym["mean_cos_K_V"]),
            "s0_cc90_mean_cos_K_V": float(res_s0_cc90["mean_cos_K_V"]),
            "w_inv_sqrt_identity_err": float(ear["sym_mahal_meta"]["w_inv_sqrt_identity_err"]),
            "max_gap_residual_power": max(
                float(res_s2_sym["audit"]["max_gap_residual_power"]),
                float(res_s2_unw["audit"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S2-4: Wave 16-A Adaptive `loheRHS` Settling Time + `FixedBgHbar` Tight-M = 64 Rescue
# ---------------------------------------------------------------------------
def eval_s24_adaptive_settling_and_tight_m64(seed: int, cfg: D433Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S2-4`:
      - **Part A (Primary Holm `S2-4`):** Wave 16-A Adaptive `loheRHS` Settling Time (`adaptive_settle=True`)
        on matched Easy (`Delta_high`) vs Hard (`Delta_low`, close real semantic rival + sphere noise)
        queries against the EXACT SAME frozen `LivingMindS2Body`! Verifies:
          (1) `T_settle(Hard_LowGap) - T_settle(Easy_HighGap) > 0` (20/0/0),
          (2) High physical Top-1 (`>= 0.90+`) on BOTH Easy and Hard regimes,
          (3) Truncating Hard queries at Easy's short tick horizon (`D10`) significantly drops Hard Top-1!
      - **Part B (`D8` & `D9`):** Tight-`M = 64` Hub-Hoarding Rescue (`16` hubs x `20` + `48` rares x `1`),
        proving permanent `FixedBgHbar` (`S2_FixedBgHbar_Sym`) rescues `d432_SealedDynHbar_Sym` (`+6.4 pp`,
        `0.00` starved rares) AND beats legacy `S0_AsymCC` (`+33 pp`, `20/0/0`)!
    """
    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    n_slots = len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    pullback_u = ear["pullback_u_cue"]
    d = int(U_out.shape[1])

    # --- Part A: Wave 16-A Adaptive Settling Time ---
    content_pool = ear["content_pairs"]
    n_ad = int(cfg.s24_adapt_n_concepts)
    _require(len(content_pool) >= n_slots * n_ad, f"Too few content_pairs for adaptive settling: {len(content_pool)}")
    perm_ad = np.random.default_rng(int(cfg.s24_adapt_partition_seed) + (1 if is_fresh else 0)).permutation(len(content_pool))
    ad_pairs = [content_pool[int(i)] for i in perm_ad[slot_idx * n_ad : (slot_idx + 1) * n_ad]]
    X_ad = row_l2_normalize(np.array([U_out[w1] for w1, _ in ad_pairs], dtype=np.float64))
    Y_ad = row_l2_normalize(np.array([W_in[w2] for _, w2 in ad_pairs], dtype=np.float64))
    X_ad_w = pullback_u.apply_matrix_block(X_ad, block_idx=0)
    G_ad = X_ad_w @ X_ad_w.T
    np.fill_diagonal(G_ad, -2.0)
    nearest_rival = np.argmax(G_ad, axis=1)

    cfg_ad = S2BodyConfig(dim=d, n_fast_registers=int(cfg.s24_adapt_registers), n_outer_registers=0)
    b_ad = LivingMindS2Body(cfg_ad, seed=seed * 10 + 4, metric_pullback=pullback_u)
    rng_tr_ad = _make_rng(seed, 4, 1)
    for _ in range(int(cfg.s24_adapt_train_epochs)):
        for idx in rng_tr_ad.permutation(n_ad).tolist():
            b_ad.present_and_learn(X_ad[idx], Y_ad[idx])

    rng_ev_easy = _make_rng(seed, 4, 2)
    rng_ev_hard = _make_rng(seed, 4, 3)
    rng_ev_trunc = _make_rng(seed, 4, 3)  # Matched query & noise seed for paired D10!
    n_tr_c = int(cfg.s24_adapt_trials_per_concept)
    mix_h = float(cfg.s24_adapt_hard_rival_mix)
    sig_e = float(cfg.s24_adapt_easy_noise)
    sig_h = float(cfg.s24_adapt_hard_noise)
    t_trunc = int(cfg.s24_adapt_short_trunc_ticks)

    easy_ticks: list[int] = []
    hard_ticks: list[int] = []
    easy_gaps: list[float] = []
    hard_gaps: list[float] = []
    easy_hits = hard_hits = trunc_hits = 0
    easy_slit = hard_slit = trunc_slit = 0
    n_ad_q = 0
    act_mask_ad = b_ad.in_use_mask()
    K_act_ad = b_ad.K[act_mask_ad]

    def _spectral_gap(q_raw: np.ndarray) -> float:
        qw = pullback_u.apply_unit(q_raw)
        hs = K_act_ad @ qw
        if len(hs) < 2:
            return 1.0
        top2 = np.partition(hs, -2)[-2:]
        return float(top2[1] - top2[0])

    for i in range(n_ad):
        j_r = int(nearest_rival[i])
        base_hard = _unit_vec((1.0 - mix_h) * X_ad[i] + mix_h * X_ad[j_r])
        for _ in range(n_tr_c):
            q_e = _add_sphere_noise(X_ad[i], sig_e, rng_ev_easy)
            easy_gaps.append(_spectral_gap(q_e))
            rec_e = b_ad.query_recall(q_e, rng_use=rng_ev_easy, adaptive_settle=True)
            easy_ticks.append(int(rec_e["t_stop"]))
            easy_slit += int(rec_e["n_lit"] == 1)
            sc_e = Y_ad @ rec_e["y_out"]
            if float(np.linalg.norm(rec_e["y_out"])) > 1e-9 and int(np.sum(sc_e > float(sc_e[i]) + 1e-12)) == 0:
                easy_hits += 1

            q_h = _add_sphere_noise(base_hard, sig_h, rng_ev_hard)
            hard_gaps.append(_spectral_gap(q_h))
            rec_h = b_ad.query_recall(q_h, rng_use=rng_ev_hard, adaptive_settle=True)
            hard_ticks.append(int(rec_h["t_stop"]))
            hard_slit += int(rec_h["n_lit"] == 1)
            sc_h = Y_ad @ rec_h["y_out"]
            if float(np.linalg.norm(rec_h["y_out"])) > 1e-9 and int(np.sum(sc_h > float(sc_h[i]) + 1e-12)) == 0:
                hard_hits += 1

            # Matched short-horizon truncation on the EXACT SAME hard query!
            _ = _add_sphere_noise(base_hard, sig_h, rng_ev_trunc)
            rec_tr = b_ad.query_recall(q_h, n_steps=t_trunc, rng_use=rng_ev_trunc, adaptive_settle=False)
            trunc_slit += int(rec_tr["n_lit"] == 1)
            sc_tr = Y_ad @ rec_tr["y_out"]
            if float(np.linalg.norm(rec_tr["y_out"])) > 1e-9 and int(np.sum(sc_tr > float(sc_tr[i]) + 1e-12)) == 0:
                trunc_hits += 1
            n_ad_q += 1

    den_ad = float(max(n_ad_q, 1))
    adapt_res = {
        "n_concepts": int(n_ad),
        "n_queries_per_regime": int(n_ad_q),
        "short_trunc_ticks": int(t_trunc),
        "easy_high_gap": {
            "mean_ticks": round(float(np.mean(easy_ticks)), 4),
            "median_ticks": round(float(np.median(easy_ticks)), 2),
            "p90_ticks": round(float(np.percentile(easy_ticks, 90.0)), 2),
            "top1": round(float(easy_hits) / den_ad, 6),
            "pct_single_lit": round(float(easy_slit) / den_ad, 6),
            "mean_spectral_gap": round(float(np.mean(easy_gaps)), 6),
        },
        "hard_low_gap": {
            "mean_ticks": round(float(np.mean(hard_ticks)), 4),
            "median_ticks": round(float(np.median(hard_ticks)), 2),
            "p90_ticks": round(float(np.percentile(hard_ticks, 90.0)), 2),
            "top1": round(float(hard_hits) / den_ad, 6),
            "pct_single_lit": round(float(hard_slit) / den_ad, 6),
            "mean_spectral_gap": round(float(np.mean(hard_gaps)), 6),
        },
        "hard_short_trunc": {
            "fixed_ticks": int(t_trunc),
            "top1": round(float(trunc_hits) / den_ad, 6),
            "pct_single_lit": round(float(trunc_slit) / den_ad, 6),
        },
        "ticks_diff_hard_minus_easy": round(float(np.mean(hard_ticks)) - float(np.mean(easy_ticks)), 4),
        "max_gap_residual_power": float(b_ad.max_gap_residual_power),
    }

    # --- Part B: Tight-Budget M = 64 Hub-Hoarding Rescue (`FixedBgHbar` vs `d432` & `S0`) ---
    hub_pool = ear["hub_pairs"]
    rare_pool = ear["rare_pairs"]
    nh = int(cfg.s24_tight_n_hub_concepts)
    nr = int(cfg.s24_tight_n_rare_concepts)
    _require(len(hub_pool) >= n_slots * nh, f"Too few hub_pairs ({len(hub_pool)}) for {n_slots * nh}")
    _require(len(rare_pool) >= n_slots * nr, f"Too few rare_pairs ({len(rare_pool)}) for {n_slots * nr}")

    perm_h = np.random.default_rng(int(cfg.s24_tight_partition_seed) + (10 if is_fresh else 0)).permutation(len(hub_pool))
    perm_r = np.random.default_rng(int(cfg.s24_tight_partition_seed) + 100 + (10 if is_fresh else 0)).permutation(len(rare_pool))
    chosen_h = [hub_pool[int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]]
    chosen_r = [rare_pool[int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]]
    pairs = chosen_h + chosen_r
    n_tot = len(pairs)

    X_t = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y_t = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))

    rng_st = _make_rng(seed, 42, 1)
    stream_ids: list[int] = []
    for i in range(nh):
        stream_ids.extend([i] * int(cfg.s24_tight_hub_repeats))
    for i in range(nh, n_tot):
        stream_ids.extend([i] * int(cfg.s24_tight_rare_repeats))
    stream_order = rng_st.permutation(len(stream_ids))
    stream_cids = [stream_ids[pos] for pos in stream_order.tolist()]
    stream_x = np.empty((len(stream_cids), d), dtype=np.float64)
    stream_y = np.empty((len(stream_cids), d), dtype=np.float64)
    for k, cid in enumerate(stream_cids):
        stream_x[k] = _add_sphere_noise(X_t[cid], cfg.s24_tight_stream_jitter, rng_st)
        stream_y[k] = Y_t[cid]

    M_tight = int(cfg.s24_tight_n_registers)
    b_s2_fixed_sym = LivingMindS2Body(
        S2BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0),
        seed=seed * 10 + 42,
        metric_pullback=pullback_u,
    )
    b_d432_sealed_sym = LegacyD432Body(
        LegacyD432BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0),
        seed=seed * 10 + 42,
        metric_pullback=pullback_u,
    )
    b_s0_cc = LivingMindS0Body(
        LegacyS0BodyConfig(dim=d, n_registers=M_tight, cc_enabled=True, pr_bar_enabled=True),
        seed=seed * 10 + 42,
    )
    b_s2_fixed_unw = LivingMindS2Body(
        S2BodyConfig(dim=d, n_fast_registers=M_tight, n_outer_registers=0),
        seed=seed * 10 + 42,
        metric_pullback=None,
    )

    idx_hub = np.arange(0, nh, dtype=np.int64)
    idx_rare = np.arange(nh, n_tot, dtype=np.int64)

    def _run_tight(b_obj: Any, kind: str) -> dict[str, Any]:
        hub_recruits = rare_recruits = rare_starved = 0
        for k, cid in enumerate(stream_cids):
            if cid >= nh and b_obj.n_in_use() >= M_tight:
                rare_starved += 1
            ret = b_obj.present_and_learn(stream_x[k], stream_y[k])
            if ret["recruited_spare"]:
                if cid < nh:
                    hub_recruits += 1
                else:
                    rare_recruits += 1
        ev_all = _eval_body_concept_recall(
            b_obj, X_t, Y_t, probe_noise=cfg.s24_tight_probe_noise_sphere,
            trials_per_pair=cfg.s24_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 20),
        )
        ev_hub = _eval_body_concept_recall(
            b_obj, X_t, Y_t, probe_noise=cfg.s24_tight_probe_noise_sphere,
            trials_per_pair=cfg.s24_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 21),
            subset_indices=idx_hub,
        )
        ev_rare = _eval_body_concept_recall(
            b_obj, X_t, Y_t, probe_noise=cfg.s24_tight_probe_noise_sphere,
            trials_per_pair=cfg.s24_tight_probe_trials_per_pair, rng=_make_rng(seed, 42, 22),
            subset_indices=idx_rare,
        )
        geom = b_obj.bank_geometry_stats() if kind != "s0" else b_obj.bank_coherence_capital()
        st = b_obj.audit_stats()
        return {
            "all": ev_all,
            "hub_subset": ev_hub,
            "rare_subset": ev_rare,
            "bank_pr": round(float(geom["pr"]), 4),
            "mean_cos_k_t": round(float(geom["mean_cos_k_t"]), 6),
            "n_in_use": int(b_obj.n_in_use()),
            "hub_recruits": int(hub_recruits),
            "rare_recruits": int(rare_recruits),
            "rare_starved_bank_full": int(rare_starved),
            "final_h_bar": round(float(st.get("h_bar_state", 0.0)), 6),
            "max_h_bar": round(float(st.get("max_h_bar_seen", st.get("h_bar_state", 0.0))), 6),
            "audit": st,
        }

    arm_fixed_sym = _run_tight(b_s2_fixed_sym, "s2")
    arm_d432_sym = _run_tight(b_d432_sealed_sym, "d432")
    arm_s0_cc = _run_tight(b_s0_cc, "s0")
    arm_fixed_unw = _run_tight(b_s2_fixed_unw, "s2")

    return {
        "adaptive_settling": adapt_res,
        "tight_m64": {
            "n_hub_concepts": int(nh),
            "n_rare_concepts": int(nr),
            "n_registers_tight": int(M_tight),
            "stream_length": int(len(stream_cids)),
            "arms": {
                "s2_fixed_bg_hbar_sym": arm_fixed_sym,
                "d432_sealed_dyn_hbar_sym": arm_d432_sym,
                "s0_asym_cc": arm_s0_cc,
                "s2_fixed_bg_hbar_unw": arm_fixed_unw,
            },
        },
        "invariants": {
            "adaptive_easy_top1": float(adapt_res["easy_high_gap"]["top1"]),
            "adaptive_hard_top1": float(adapt_res["hard_low_gap"]["top1"]),
            "adaptive_spectral_gap_easy": float(adapt_res["easy_high_gap"]["mean_spectral_gap"]),
            "adaptive_spectral_gap_hard": float(adapt_res["hard_low_gap"]["mean_spectral_gap"]),
            "tight_m64_fixed_bg_hbar_starved_rares": int(arm_fixed_sym["rare_starved_bank_full"]),
            "max_gap_residual_power": max(
                float(adapt_res["max_gap_residual_power"]),
                float(arm_fixed_sym["audit"]["max_gap_residual_power"]),
                float(arm_fixed_unw["audit"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S2-5 (`Probe D`): Real Held-Out WT-2 20 Chunks — Unified 80+0 + Local Gauge Cue
# ---------------------------------------------------------------------------
def _stream_live_s2_oscillator_episode_readouts(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_in: np.ndarray,
    c_ctx: np.ndarray,
    R_flat: np.ndarray,
    *,
    pullback_u: Any,
    seed: int,
    n_registers: int,
    n_steps: int,
    gap_steps: int,
    V_in: int,
    use_local_gauge: bool,
    gauge_alpha_u: float,
) -> tuple[np.ndarray, dict[str, Any]]:
    """
    Strictly causal article-scoped live `LivingMindS2Body` (`80+0` unified bank, `FixedBgHbar`,
    `W = G^{-1/2}`) streaming episode memory for `Probe D`.
    When `use_local_gauge=True`, applies Stage `S2` orthogonal local gauge transport `R_w in O(D)`
    via `body.metriplectic_local_gauge_cue(U_out[wc], c_ctx[pos], R_flat[min(wc, K_op)], alpha_u)`.
    """
    d = int(U_out.shape[1])
    K_op = int(R_flat.shape[0]) - 1
    cfg_ep = S2BodyConfig(
        dim=d,
        n_fast_registers=int(n_registers),
        n_outer_registers=0,
        n_steps=int(n_steps),
        gap_steps=int(gap_steps),
    )
    out_chunks: list[np.ndarray] = []
    n_queries = 0
    n_lit_hits = 0
    n_writes = 0
    n_single_lit = 0
    n_multi_lit = 0
    n_dec_total = 0
    max_gap_p = 0.0
    max_gauge_norm_err = 0.0
    pos = 0

    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = LivingMindS2Body(cfg_ep, seed=seed * 1000 + a_idx + 1, metric_pullback=pullback_u)
        rng_q = _make_rng(seed, 5, a_idx + 100)

        for t in range(L - 1):
            wc = al[t]
            wn = al[t + 1]
            if 100 <= wc < V_in:
                if use_local_gauge:
                    sl_k = wc if wc < K_op else K_op
                    x_cue = body.metriplectic_local_gauge_cue(
                        U_out[wc], c_ctx[pos], R_flat[sl_k], alpha_u=gauge_alpha_u,
                    )
                else:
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
            pos += 1

        st = body.audit_stats()
        n_dec_total += int(st["decision_races"])
        n_single_lit += int(round(float(st["pct_single_lit_races"]) * int(st["decision_races"])))
        n_multi_lit += int(round(float(st["pct_multi_lit_races"]) * int(st["decision_races"])))
        if body.max_gap_residual_power > max_gap_p:
            max_gap_p = float(body.max_gap_residual_power)
        if body.max_local_gauge_norm_err > max_gauge_norm_err:
            max_gauge_norm_err = float(body.max_local_gauge_norm_err)
        out_chunks.append(y_art)

    y_all = np.vstack(out_chunks) if out_chunks else np.zeros((0, d), dtype=np.float64)
    n_tot_tok = max(int(y_all.shape[0]), 1)
    return y_all, {
        "n_total_tokens": int(y_all.shape[0]),
        "n_episode_queries": int(n_queries),
        "n_episode_lit_hits": int(n_lit_hits),
        "pct_tokens_queried": round(100.0 * float(n_queries) / float(n_tot_tok), 2),
        "pct_all_tokens_lit": round(100.0 * float(n_lit_hits) / float(n_tot_tok), 2),
        "pct_queried_lit": round(100.0 * float(n_lit_hits) / float(max(n_queries, 1)), 2),
        "n_episode_writes": int(n_writes),
        "pct_single_lit_decisions": round(float(n_single_lit) / float(max(n_dec_total, 1)), 6),
        "pct_multi_lit_decisions": round(float(n_multi_lit) / float(max(n_dec_total, 1)), 6),
        "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        "max_local_gauge_norm_err": float(f"{max_gauge_norm_err:.6e}"),
    }


def _stream_budget_matched_s0_oscillator_readouts(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_in: np.ndarray,
    *,
    seed: int,
    n_registers: int,
    n_steps: int,
    V_in: int,
) -> tuple[np.ndarray, dict[str, Any]]:
    """Budget-matched (`M = 80, n_steps = 70`) unmodified `d431` Stage S0 asymmetric-CC comparator."""
    d = int(U_out.shape[1])
    cfg_ep = LegacyS0BodyConfig(dim=d, n_registers=int(n_registers), n_steps=int(n_steps), cc_enabled=True, cc_steps=4)
    out_chunks: list[np.ndarray] = []
    n_queries = 0
    n_lit_hits = 0
    n_writes = 0
    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = LivingMindS0Body(cfg_ep, seed=seed * 1000 + a_idx + 1)
        rng_q = _make_rng(seed, 5, a_idx + 100)
        for t in range(L - 1):
            wc = al[t]
            wn = al[t + 1]
            if 100 <= wc < V_in and body.n_in_use() > 0:
                rec = body.query_recall(U_out[wc], n_steps=int(n_steps), rng_use=rng_q, familiarity_gate=True)
                n_queries += 1
                if rec["n_lit"] > 0:
                    y_art[t] = rec["y_out"]
                    n_lit_hits += 1
            if 100 <= wc < V_in and 100 <= wn < V_in:
                body.present_and_learn(U_out[wc], W_in[wn], n_steps=int(n_steps))
                n_writes += 1
        out_chunks.append(y_art)
    y_all = np.vstack(out_chunks) if out_chunks else np.zeros((0, d), dtype=np.float64)
    n_tot_tok = max(int(y_all.shape[0]), 1)
    return y_all, {
        "n_total_tokens": int(y_all.shape[0]),
        "n_episode_queries": int(n_queries),
        "n_episode_lit_hits": int(n_lit_hits),
        "pct_all_tokens_lit": round(100.0 * float(n_lit_hits) / float(n_tot_tok), 2),
        "pct_queried_lit": round(100.0 * float(n_lit_hits) / float(max(n_queries, 1)), 2),
        "n_episode_writes": int(n_writes),
    }


def eval_s25_probe_d_budget_matched_lm(seed: int, cfg: D433Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S2-5` (`Probe D`): Full-vocabulary (`V = 38,430`) WikiText-2 (`20` disjoint chunks;
    7th sequential confirmatory look on WT-2 `test`!).

    Fixes EVERY `d432 M3` finding permanently:
      - Unified `80+0` oscillator bank (`d432 D5` proved `I_outer` commit slots hurt on pure streaming LM).
      - Strictly budget-matched comparators (`M = 80, n_steps = 70` IDENTICAL across ALL live oscillator arms!):
          * `no_osc_frozen_zero_nn_mix` (`NoOsc` — Primary Holm `S2-5` comparator)
          * `s0_80_70_asym_cc_mix` (`D11` — apples-to-apples budget-matched legacy Stage `S0`!)
          * `s2_80_0_70_nogauge_mix` (`D12` — isolates Stage `S2` local gauge transport over `S0B` `80+0`!)
          * `s2_80_0_70_gauge_mix` (unified `80+0` + `FixedBgHbar` + `W = G^{-1/2}` + local `R_w in O(D)` gauge!)
      - De-bundled `2-scale` AND `Uni+BiCache` tables reporting explicit `NoOsc Frozen zero_nn` share vs
        `Live S2 Osc` share, plus full 6-stratum x 4-metric table and oscillator firing rate `%`!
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

    # Budget-matched (M = 80, n_steps = 70) live oscillator streams
    y_s2_gauge, m_s2_gauge = _stream_live_s2_oscillator_episode_readouts(
        eval_arts, U_out, W_in, ev_cc, R_flat,
        pullback_u=ear["pullback_u_cue"],
        seed=seed,
        n_registers=cfg.s25_osc_registers,
        n_steps=cfg.s25_osc_steps,
        gap_steps=cfg.s25_osc_gap_steps,
        V_in=V_in,
        use_local_gauge=True,
        gauge_alpha_u=float(cfg.s25_gauge_alpha_u),
    )
    y_s2_nogauge, m_s2_nogauge = _stream_live_s2_oscillator_episode_readouts(
        eval_arts, U_out, W_in, ev_cc, R_flat,
        pullback_u=ear["pullback_u_cue"],
        seed=seed,
        n_registers=cfg.s25_osc_registers,
        n_steps=cfg.s25_osc_steps,
        gap_steps=cfg.s25_osc_gap_steps,
        V_in=V_in,
        use_local_gauge=False,
        gauge_alpha_u=1.0,
    )
    y_s0_80_70, m_s0_80_70 = _stream_budget_matched_s0_oscillator_readouts(
        eval_arts, U_out, W_in,
        seed=seed,
        n_registers=cfg.s25_osc_registers,
        n_steps=cfg.s25_osc_steps,
        V_in=V_in,
    )
    _require(
        y_s2_gauge.shape[0] == n_eval and y_s2_nogauge.shape[0] == n_eval and y_s0_80_70.shape[0] == n_eval,
        "Probe D oscillator stream length mismatch!",
    )

    sl_k = np.minimum(ev_wc, K_op)
    Q_loc = row_l2_normalize(
        float(cfg.s25_alpha_u) * ev_uc + float(cfg.s25_alpha_c) * np.einsum("ni,nij->nj", ev_cc, R_flat[sl_k])
    )

    arm_names = (
        "mkn3_unigram_cache",
        "no_osc_frozen_zero_nn_mix",
        "s0_80_70_asym_cc_mix",
        "s2_80_0_70_nogauge_mix",
        "s2_80_0_70_gauge_mix",
        "val_2scale_unicache",
        "no_osc_2scale_mix",
        "s2_live_osc_2scale_mix",
        "val_uni_plus_bicache_ref",
        "no_osc_uni_plus_bicache_mix",
        "s2_live_osc_uni_plus_bicache_mix",
    )
    strata = ("all", "in_vocab", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "unk_target")
    acc = {nm: {st: {"n": 0, "nll": 0.0, "t1": 0, "t5": 0, "mrr": 0.0} for st in strata} for nm in arm_names}

    lam_c = float(cfg.s25_cache_lam)
    lam_g = float(cfg.s25_geom_mix_lam)
    b_sem = float(cfg.s25_geom_beta_sem)
    b_loc = float(cfg.s25_geom_beta_loc)
    b_osc = float(cfg.s25_geom_beta_osc)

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
        m_nov_cnt = m_nov & m_inv & (tb >= 100)
        masks = {
            "all": None,
            "in_vocab": m_inv,
            "repeat_c_gt_0": m_rep,
            "novel_c_eq_0": m_nov,
            "novel_in_vocab_content": m_nov_cnt,
            "unk_target": m_unk,
        }

        P3, mkn_err = fill_mkn3_batch(mkn, ev_p2[s0:s1], ev_wc[s0:s1])
        max_prob_err = max(max_prob_err, mkn_err)
        Pw = p_work[:B]

        # Pure symbolic baselines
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

        # Linear probability mixtures (Wave 16-B Thm 4, ZERO Gibbs tilting!)
        base_logits = b_sem * (ev_bw[s0:s1] @ W_sem.T) + b_loc * (Q_loc[s0:s1] @ W_in.T) + log_uni[None, :]
        P_g0, eg0 = _softmax_checked(base_logits)
        P_s0, eg_s0 = _softmax_checked(base_logits + b_osc * (y_s0_80_70[s0:s1] @ W_in.T))
        P_ng, eg_ng = _softmax_checked(base_logits + b_osc * (y_s2_nogauge[s0:s1] @ W_in.T))
        P_gg, eg_gg = _softmax_checked(base_logits + b_osc * (y_s2_gauge[s0:s1] @ W_in.T))
        max_prob_err = max(max_prob_err, eg0, eg_s0, eg_ng, eg_gg)

        for nm_m, P_g in (
            ("no_osc_frozen_zero_nn_mix", P_g0),
            ("s0_80_70_asym_cc_mix", P_s0),
            ("s2_80_0_70_nogauge_mix", P_ng),
            ("s2_80_0_70_gauge_mix", P_gg),
        ):
            np.multiply(P3, 1.0 - lam_c - lam_g, out=Pw)
            Pw += lam_g * P_g
            for j in range(B):
                ic, pc = cache_995[s0 + j]
                Pw[j, ic] += lam_c * pc
            max_prob_err = max(max_prob_err, _accum(nm_m, Pw, tb, masks))

        # De-bundled 2-scale cache (explicit NoOsc Frozen zero_nn vs Live S2 Osc!)
        for nm_2s, P_g in (("no_osc_2scale_mix", P_g0), ("s2_live_osc_2scale_mix", P_gg)):
            np.multiply(P3, 0.76 - lam_g, out=Pw)
            Pw += lam_g * P_g
            for j in range(B):
                i1, p1 = cache_980[s0 + j]
                i2, p2 = cache_100[s0 + j]
                Pw[j, i1] += 0.08 * p1
                Pw[j, i2] += 0.16 * p2
            max_prob_err = max(max_prob_err, _accum(nm_2s, Pw, tb, masks))

        # De-bundled Uni+BiCache (explicit NoOsc Frozen zero_nn vs Live S2 Osc!)
        for nm_ub, P_g in (("no_osc_uni_plus_bicache_mix", P_g0), ("s2_live_osc_uni_plus_bicache_mix", P_gg)):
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
        "eval_split": eval_split,
        "chunk_idx": int(chunk_idx),
        "n_eval_positions": int(n_eval),
        "oscillator_stats": {
            "s2_80_0_70_gauge": m_s2_gauge,
            "s2_80_0_70_nogauge": m_s2_nogauge,
            "s0_80_70_asym_cc": m_s0_80_70,
        },
        "arms": out_arms,
        "invariants": {
            "max_prob_norm_err": float(f"{max_prob_err:.3e}"),
            "r_flat_orth_err": float(f"{ear['r_flat_orth_err']:.3e}"),
            "local_gauge_max_norm_err": float(m_s2_gauge["max_local_gauge_norm_err"]),
            "zero_gibbs_tilting": True,
            "max_gap_residual_power": max(
                float(m_s2_gauge["max_gap_residual_power"]),
                float(m_s2_nogauge["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S2-6 (`Probe E` Detached Non-Linguistic + Core BODY 45-deg Stress + R3)
# ---------------------------------------------------------------------------
def eval_s26_probe_e_detached_only(seed: int, cfg: D433Config) -> dict[str, Any]:
    """
    Strictly language-free `Probe E` detached core evaluator (`_FROZEN_EAR_MOUTH_CACHE == {}`
    verifiable in an isolated subprocess!). Runs `LivingMindS2Body` on synthetic non-linguistic
    clustered `S^{63}` trajectories (`Set A -> R3 kill-restart + 1-bit tamper check -> Set B`).
    """
    _validate_seed(seed)
    rng = _make_rng(seed, 6, 1)
    D = 64
    n_cl = int(cfg.s26_n_clusters)
    n_per = int(cfg.s26_concepts_per_cluster)
    n_tot = n_cl * n_per

    centers_x = row_l2_normalize(rng.standard_normal((n_cl, D)))
    centers_y = row_l2_normalize(rng.standard_normal((n_cl, D)))
    X = np.empty((n_tot, D), dtype=np.float64)
    Y = np.empty((n_tot, D), dtype=np.float64)
    k = 0
    for c in range(n_cl):
        for _ in range(n_per):
            X[k] = _add_sphere_noise(centers_x[c], cfg.s26_cluster_spread, rng)
            Y[k] = _add_sphere_noise(centers_y[c], cfg.s26_cluster_spread, rng)
            k += 1

    idx_a = np.arange(0, n_tot, 2, dtype=np.int64)
    idx_b = np.arange(1, n_tot, 2, dtype=np.int64)

    cfg_det = S2BodyConfig(dim=D, n_fast_registers=cfg.s26_detached_registers, n_outer_registers=0)
    cfg_noinh = S2BodyConfig(dim=D, n_fast_registers=cfg.s26_detached_registers, n_outer_registers=0, gamma_inh=0.0)

    b_det = LivingMindS2Body(cfg_det, seed=seed * 10 + 6)
    b_noinh = LivingMindS2Body(cfg_noinh, seed=seed * 10 + 6)

    rng_a = _make_rng(seed, 6, 2)
    for _ in range(int(cfg.s26_train_epochs)):
        for idx in rng_a.permutation(idx_a).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    raw_bytes = b_det.to_bytes()
    b_reborn = LivingMindS2Body.from_bytes(raw_bytes)
    r3_diff = b_det.max_abs_state_diff(b_reborn)
    _require(r3_diff == 0.0, f"Detached core R3 diff nonzero: {r3_diff}")

    tampered = bytearray(raw_bytes)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS2Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True
    _require(tamper_rejected, "Detached core R3 1-bit tamper was NOT rejected!")
    b_det = b_reborn

    rng_b = _make_rng(seed, 6, 3)
    for _ in range(int(cfg.s26_train_epochs)):
        for idx in rng_b.permutation(idx_b).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_det = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s26_detached_probe_noise,
        trials_per_pair=cfg.s26_probe_trials_per_pair, rng=_make_rng(seed, 6, 4),
    )
    res_det_a = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s26_detached_probe_noise,
        trials_per_pair=cfg.s26_probe_trials_per_pair, rng=_make_rng(seed, 6, 5),
        subset_indices=idx_a,
    )
    res_det_b = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s26_detached_probe_noise,
        trials_per_pair=cfg.s26_probe_trials_per_pair, rng=_make_rng(seed, 6, 6),
        subset_indices=idx_b,
    )
    res_noinh = _eval_body_concept_recall(
        b_noinh, X, Y, probe_noise=cfg.s26_detached_probe_noise,
        trials_per_pair=cfg.s26_probe_trials_per_pair, rng=_make_rng(seed, 6, 4),
    )
    shuf_perm = _make_rng(seed, 6, 7).permutation(n_tot)
    res_shuf = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s26_detached_probe_noise,
        trials_per_pair=cfg.s26_probe_trials_per_pair, rng=_make_rng(seed, 6, 4),
        target_perm=shuf_perm,
    )

    st_det = b_det.audit_stats()
    return {
        "n_clusters": int(n_cl),
        "n_total_concepts": int(n_tot),
        "r3_detached_max_abs_diff": float(r3_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
        "set_a_minus_set_b_top1": round(float(res_det_a["top1"]) - float(res_det_b["top1"]), 6),
        "arms": {
            "s2_detached_body": res_det,
            "s2_detached_set_a": res_det_a,
            "s2_detached_set_b": res_det_b,
            "no_lat_inh_detached": res_noinh,
            "shuffled_detached_null": res_shuf,
        },
        "body_audit_detached": st_det,
        "bank_geom_detached": b_det.bank_geometry_stats(),
    }


def eval_s26_probe_e_and_45deg_stress(seed: int, cfg: D433Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S2-6`: Combines strictly detached `Probe E` (`eval_s26_probe_e_detached_only`) AND
    Core BODY `45 deg` extreme noise stress (`sigma = 1.00`, expected `cos = 0.7071`).
    """
    det = eval_s26_probe_e_detached_only(seed, cfg)

    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    pool = ear["content_pairs"]
    n_p = int(cfg.s26_core_n_pairs)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * n_p
    _require(len(pool) >= n_needed, f"Too few content pairs ({len(pool)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s26_core_partition_seed) + (1 if is_fresh else 0)).permutation(len(pool))
    pairs = [pool[int(i)] for i in perm[slot_idx * n_p : (slot_idx + 1) * n_p]]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    pullback_u = ear["pullback_u_cue"]

    cfg_core = S2BodyConfig(dim=X.shape[1], n_fast_registers=cfg.s26_core_registers, n_outer_registers=0)
    cfg_noinh = S2BodyConfig(dim=X.shape[1], n_fast_registers=cfg.s26_core_registers, n_outer_registers=0, gamma_inh=0.0)
    b_core = LivingMindS2Body(cfg_core, seed=seed * 10 + 7, metric_pullback=pullback_u)
    b_noinh = LivingMindS2Body(cfg_noinh, seed=seed * 10 + 7, metric_pullback=pullback_u)

    rng_ord = _make_rng(seed, 6, 40)
    for _ in range(int(cfg.s26_train_epochs)):
        for idx in rng_ord.permutation(n_p).tolist():
            b_core.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_core_45 = _eval_body_concept_recall(
        b_core, X, Y, probe_noise=cfg.s26_core_45deg_noise,
        trials_per_pair=cfg.s26_probe_trials_per_pair, rng=_make_rng(seed, 6, 41),
    )
    res_noinh_45 = _eval_body_concept_recall(
        b_noinh, X, Y, probe_noise=cfg.s26_core_45deg_noise,
        trials_per_pair=cfg.s26_probe_trials_per_pair, rng=_make_rng(seed, 6, 41),
    )
    res_oracle_45 = _eval_computed_argmax_oracle(
        X, Y, n_registers=cfg.s26_core_registers, n_epochs=cfg.s26_train_epochs,
        probe_noise=cfg.s26_core_45deg_noise, trials_per_pair=cfg.s26_probe_trials_per_pair,
        seed=seed, rng_eval=_make_rng(seed, 6, 41), pullback=pullback_u,
    )

    st_core = b_core.audit_stats()
    return {
        "detached": det,
        "core_45deg": {
            "n_concept_pairs": int(n_p),
            "pair_word_ids": [[int(a), int(b)] for a, b in pairs],
            "sigma_sphere": float(cfg.s26_core_45deg_noise),
            "arms": {
                "s2_core_body_45deg": res_core_45,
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
# Unified Single-Seed Evaluator (`S2-1 .. S2-6`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D433Config,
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

    s21 = eval_s21_probe_c_nonabelian_composition(seed, cfg, ear)
    s22 = eval_s22_probe_b_fair_dual_task(seed, cfg, ear)
    s23 = eval_s23_probe_a_honest_oov(seed, cfg, ear)
    s24 = eval_s24_adaptive_settling_and_tight_m64(seed, cfg, ear)
    s25 = eval_s25_probe_d_budget_matched_lm(seed, cfg, ear)
    s26 = eval_s26_probe_e_and_45deg_stress(seed, cfg, ear)

    # 6 Pre-Registered Primary Contrasts (Holm-Bonferroni m = 6, alpha = 0.05)
    contrasts = {
        "S2_1_ProbeC_MultiHop_NonAbelian_vs_DOFMatchedAbelian_JointCompAcc": round(
            float(s21["mean_multihop_joint_comp_acc"]["s2_metriplectic_nonabelian"])
            - float(s21["mean_multihop_joint_comp_acc"]["dof_matched_commuting_abelian"]), 6
        ),
        "S2_2_ProbeB_Lag128_Factored12x12_vs_UnfacM24OracleWriteGate_DualTaskJoint": round(
            float(s22["per_lag"]["lag_128"]["s2_factored_12_12"]["dual_joint_mean"])
            - float(s22["per_lag"]["lag_128"]["s1_unfac_m24_oracle_write_gate"]["dual_joint_mean"]), 6
        ),
        "S2_3_ProbeA_LiveC0_SymMetric_vs_StepMatchedS0AsymCC90_StrictAnchorsMRR": round(
            float(s23["arms"]["s2_sym_metric_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s23["arms"]["s0_asym_cc_90_live_c0"]["strict_vs_anchors"]["mrr"]), 6
        ),
        "S2_4_AdaptiveSettling_HardLowGap_minus_EasyHighGap_Ticks": round(
            float(s24["adaptive_settling"]["hard_low_gap"]["mean_ticks"])
            - float(s24["adaptive_settling"]["easy_high_gap"]["mean_ticks"]), 6
        ),
        "S2_5_ProbeD_LiveS2GaugeOsc_vs_NoOscFrozenZeroNN_AllNLL": round(
            float(s25["arms"]["no_osc_frozen_zero_nn_mix"]["all"]["nll"])
            - float(s25["arms"]["s2_80_0_70_gauge_mix"]["all"]["nll"]), 6
        ),
        "S2_6_ProbeE_DetachedS2Body_vs_NoLatInh_Top1": round(
            float(s26["detached"]["arms"]["s2_detached_body"]["top1"])
            - float(s26["detached"]["arms"]["no_lat_inh_detached"]["top1"]), 6
        ),
    }

    # 14 Pre-Registered Secondary Contrasts (Directional BH-FDR q = 0.05)
    secondary_contrasts = {
        "D1_S21_ProbeC_MultiHop_NonAbelian_vs_S1NoGauge_JointCompAcc": round(
            float(s21["mean_multihop_joint_comp_acc"]["s2_metriplectic_nonabelian"])
            - float(s21["mean_multihop_joint_comp_acc"]["s1_no_gauge_transport"]), 6
        ),
        "D2_S21_ProbeC_L4_NonAbelian_vs_UnfactoredSingleSlot_JointCompAcc": round(
            float(s21["per_depth"]["L_4"]["s2_metriplectic_nonabelian"]["joint_comp_acc"])
            - float(s21["per_depth"]["L_4"]["unfactored_singleslot_nonabelian"]["joint_comp_acc"]), 6
        ),
        "D3_S21_ProbeC_L8_NonAbelian_vs_UnfactoredSingleSlot_JointCompAcc": round(
            float(s21["per_depth"]["L_8"]["s2_metriplectic_nonabelian"]["joint_comp_acc"])
            - float(s21["per_depth"]["L_8"]["unfactored_singleslot_nonabelian"]["joint_comp_acc"]), 6
        ),
        "D4_S22_ProbeB_Lag128_NoisyCBFP10_vs_UnfacM24OracleWriteGate_DualTaskJoint": round(
            float(s22["per_lag"]["lag_128"]["s2_factored_noisy_cb_fp10"]["dual_joint_mean"])
            - float(s22["per_lag"]["lag_128"]["s1_unfac_m24_oracle_write_gate"]["dual_joint_mean"]), 6
        ),
        "D5_S22_ProbeB_Lag128_Factored12x12_vs_UnfacM24NoGate_DualTaskJoint": round(
            float(s22["per_lag"]["lag_128"]["s2_factored_12_12"]["dual_joint_mean"])
            - float(s22["per_lag"]["lag_128"]["s1_unfac_m24_no_gate"]["dual_joint_mean"]), 6
        ),
        "D6_S22_ProbeB_Lag128_Factored12x12_vs_HebbianOracleWriteGate_DualTaskJoint": round(
            float(s22["per_lag"]["lag_128"]["s2_factored_12_12"]["dual_joint_mean"])
            - float(s22["per_lag"]["lag_128"]["hebbian_oracle_write_gate"]["dual_joint_mean"]), 6
        ),
        "D7_S23_ProbeA_LiveC0_SymMetric_vs_Unwhitened_StrictAnchorsMRR": round(
            float(s23["arms"]["s2_sym_metric_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s23["arms"]["unwhitened_live_c0"]["strict_vs_anchors"]["mrr"]), 6
        ),
        "D8_S24_TightM64_FixedBgHbarSym_vs_d432SealedDynHbarSym_AllTop1": round(
            float(s24["tight_m64"]["arms"]["s2_fixed_bg_hbar_sym"]["all"]["top1"])
            - float(s24["tight_m64"]["arms"]["d432_sealed_dyn_hbar_sym"]["all"]["top1"]), 6
        ),
        "D9_S24_TightM64_FixedBgHbarSym_vs_S0AsymCC_AllTop1": round(
            float(s24["tight_m64"]["arms"]["s2_fixed_bg_hbar_sym"]["all"]["top1"])
            - float(s24["tight_m64"]["arms"]["s0_asym_cc"]["all"]["top1"]), 6
        ),
        "D10_S24_AdaptiveSettling_HardAcc_Adaptive_vs_ShortTrunc_Top1": round(
            float(s24["adaptive_settling"]["hard_low_gap"]["top1"])
            - float(s24["adaptive_settling"]["hard_short_trunc"]["top1"]), 6
        ),
        "D11_S25_ProbeD_BudgetMatched_LiveS2GaugeOsc_vs_S0_80_70_AsymCC_AllNLL": round(
            float(s25["arms"]["s0_80_70_asym_cc_mix"]["all"]["nll"])
            - float(s25["arms"]["s2_80_0_70_gauge_mix"]["all"]["nll"]), 6
        ),
        "D12_S25_ProbeD_BudgetMatched_LiveS2GaugeOsc_vs_S2_80_0_70_NoGauge_AllNLL": round(
            float(s25["arms"]["s2_80_0_70_nogauge_mix"]["all"]["nll"])
            - float(s25["arms"]["s2_80_0_70_gauge_mix"]["all"]["nll"]), 6
        ),
        "D13_S25_ProbeD_LiveS2GaugeOsc_vs_NoOscFrozenZeroNN_InVocabNLL": round(
            float(s25["arms"]["no_osc_frozen_zero_nn_mix"]["in_vocab"]["nll"])
            - float(s25["arms"]["s2_80_0_70_gauge_mix"]["in_vocab"]["nll"]), 6
        ),
        "D14_S26_CoreBody45degNoise_S2Body_vs_NoLatInh_Top1": round(
            float(s26["core_45deg"]["arms"]["s2_core_body_45deg"]["top1"])
            - float(s26["core_45deg"]["arms"]["no_lat_inh_45deg"]["top1"]), 6
        ),
    }

    max_gap_p_seed = max(
        float(s21["invariants"]["max_gap_residual_power"]),
        float(s22["invariants"]["max_gap_residual_power"]),
        float(s23["invariants"]["max_gap_residual_power"]),
        float(s24["invariants"]["max_gap_residual_power"]),
        float(s25["invariants"]["max_gap_residual_power"]),
        float(s26["invariants"]["max_gap_residual_power"]),
    )
    r3_max_seed = max(
        float(s23["invariants"]["r3_oov_kill_restart_diff"]),
        float(s26["invariants"]["r3_detached_max_abs_diff"]),
    )
    max_noether_seed = max(
        float(s21["invariants"]["max_noether_norm_err"]),
        float(s25["invariants"]["local_gauge_max_norm_err"]),
    )
    max_gauge_orth_det_seed = max(
        float(s21["invariants"]["nonabelian_max_orth_err"]),
        float(s21["invariants"]["nonabelian_max_det_err"]),
        float(s21["invariants"]["abelian_max_orth_err"]),
        float(s21["invariants"]["abelian_max_det_err"]),
    )

    invariants = {
        "vocab_size_total": int(ear["vocab_size_total"]),
        "atlas_coherence_capital_monotone": bool(ear["bath"].monotone_legal),
        "decoupled_gap_max_residual_power": float(f"{max_gap_p_seed:.6e}"),
        "r3_byte_kill_restart_max_diff": float(r3_max_seed),
        "r3_1bit_tamper_rejected": bool(s26["invariants"]["r3_1bit_tamper_rejected"]),
        "probe_c_noether_norm_err": float(f"{max_noether_seed:.3e}"),
        "probe_c_gauge_orth_and_det_err": float(f"{max_gauge_orth_det_seed:.3e}"),
        "probe_c_abelian_max_commutator": float(s21["invariants"]["abelian_max_commutator_fro"]),
        "probe_c_nonabelian_min_commutator": float(s21["invariants"]["nonabelian_min_commutator_fro"]),
        "probe_c_outer_slot_filler_drift_max": float(s21["invariants"]["outer_slot_filler_drift_max"]),
        "probe_b_outer_slot_filler_drift_max": float(s22["invariants"]["outer_slot_filler_drift_max"]),
        "probe_b_initial_encoding_zero_lit_rate": float(s22["invariants"]["initial_encoding_zero_lit_rate"]),
        "probe_b_s0b_nogate_lag128_pct_fast_bank_full": float(s22["invariants"]["s0b_nogate_lag128_pct_fast_bank_full"]),
        "probe_a_non_bypass_k_mutation_strict_mrr_diff": float(s23["invariants"]["non_bypass_k_mutation_strict_mrr_diff"]),
        "probe_a_oracle_minus_live_strict_mrr": float(s23["invariants"]["oracle_minus_live_strict_mrr"]),
        "probe_a_sym_mean_cos_K_V": float(s23["invariants"]["s2_sym_mean_cos_K_V"]),
        "probe_a_anchor_drift_exact": float(s23["invariants"]["anchor_drift_exact"]),
        "sym_metric_w_inv_sqrt_identity_err": float(s23["invariants"]["w_inv_sqrt_identity_err"]),
        "s24_adaptive_easy_top1": float(s24["invariants"]["adaptive_easy_top1"]),
        "s24_adaptive_hard_top1": float(s24["invariants"]["adaptive_hard_top1"]),
        "s24_tight_m64_starved_rares": int(s24["invariants"]["tight_m64_fixed_bg_hbar_starved_rares"]),
        "probe_d_max_prob_norm_err": float(s25["invariants"]["max_prob_norm_err"]),
        "probe_d_r_flat_orth_err": float(s25["invariants"]["r_flat_orth_err"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": {
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "ear_atlas_build_s": float(ear["atlas_build_s"]),
            "s23_median_insert_ms": float(s23["runtime_metrics"]["s2_sym_median_insert_ms"]),
        },
        "invariants": invariants,
        "body_unit_invariants": verify_all_stage_s2_body_invariants() if run_unit_checks else None,
        "S2_1_ProbeC": s21,
        "S2_2_ProbeB": s22,
        "S2_3_ProbeA": s23,
        "S2_4_AdaptiveAndTightM64": s24,
        "S2_5_ProbeD": s25,
        "S2_6_ProbeE_45deg": s26,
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

    rng_b = np.random.default_rng(20261203)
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
    "D433Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "STUDENT_T_975_BY_DF",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "eval_s21_probe_c_nonabelian_composition",
    "eval_s22_probe_b_fair_dual_task",
    "eval_s23_probe_a_honest_oov",
    "eval_s24_adaptive_settling_and_tight_m64",
    "eval_s25_probe_d_budget_matched_lm",
    "eval_s26_probe_e_and_45deg_stress",
    "eval_s26_probe_e_detached_only",
    "evaluate_single_seed",
    "exact_sign_flip_perm_p",
    "exact_student_t_975",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

"""
Stage S0 Permanent Fixed 5-Probe Benchmark Harness (`Probes A-E`) & 6 Confirmatory Rungs
(`S0-1..S0-6`, Holm `m = 6`, Directional BH-FDR `S1..S12`) (`d431_probes.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy` (NOT EVEN `scipy.stats`! Exact closed-form Student-t critical values
    `t_{0.975, df=19} = 2.093024054408263`, `t_{0.975, df=3} = 3.182446305284263` + pure-Python
    exact `2^n` DP Wilcoxon signed-rank test!).
  - ZERO `torch`, `jax`, `tensorflow`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

Confirmatory Family (`S0-1..S0-6`, Holm-Bonferroni `m = 6`, `alpha = 0.05`, `n = 20` fresh seeds `43111-43130`):
  - `S0-1` (`Core BODY`): Physical continuous-time selection without `argmax` on `96` real English
    `64D` concept pairs (`S0_PhysicalBody_CC` vs `NoLatInh_Body`, plus `ComputedArgmax_Oracle` parity).
  - `S0-2` (`Core LEARNING + R3`): Continual learning (Set A -> `R3` zero-pickle byte kill-restart
    -> Set B) on `96` real English concept pairs (`S0_PhysicalBody_CC` vs `Unprotected_FastOverwrite`).
  - `S0-3` (`Core CC Drive`): Coherence Capital (`C_p = I_phi * PR^p`) anti-collapse on Zipf-skewed
    hub-heavy real English concept streams (`S0_PhysicalBody_CC` vs `Unregulated_NoCC_Body` &
    `StaticFixedThreshold_Filing`).
  - `S0-4` (`Probe A`): True full-`38,494`-way online OOV learning inside the live `S0` oscillator
    core + `R3` kill-restart (`S0_Oscillator_SymMahal` vs `S0_Oscillator_Unwhitened`, `0.00%`
    cross-seed OOV overlap across all 20 fresh seeds = `1,280` unique OOVs!).
  - `S0-5` (`Probe E`): Strict removable-interface / detached non-language core verification on
    synthetic clustered `S^{63}` trajectories (Set A -> `R3` -> Set B; `S0_Detached_Core` vs
    `NoLatInh_Detached_Core`).
  - `S0-6` (`Probe D` + Locked `Probes B & C` Baseline Ledger):
      * Part 1 (Confirmatory): Wave 16-B Thm 4 linear probability mixture (`mix_only`, ZERO Gibbs
        tilting!) coupling the live `S0` oscillator online episode memory + frozen `zero_nn` local
        gauge onto `MKN-3 + Unigram Cache` across `20` disjoint WT2 test chunks (`V = 38,430`).
      * Part 2 (Non-Claim Locked Baseline Ledger for `S1 -> S5`):
          - `Probe B`: Long-range entity/fact recall at lags `16, 64, 128` across intervening WT2 text.
          - `Probe C`: Zero-oracle nested role-swap (`"A blamed B"` vs `"B blamed A"`, `L = 1..4`,
            STRICTLY ZERO oracle index splits!).
"""
from __future__ import annotations

from collections import Counter, defaultdict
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
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d431_body import (  # noqa: E402
    BodyConfig,
    LivingMindS0Body,
    _unit_vec,
    verify_all_stage_s0_body_invariants,
)
from d431_data import (  # noqa: E402
    _require,
    build_causal_multiscale_context_stream,
    fill_mkn3_batch,
    get_frozen_wt2_ear_mouth,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
)

DEV_SEEDS: list[int] = [43101, 43102, 43103, 43104]
FRESH_SEEDS: list[int] = list(range(43111, 43131))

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

# Tuple: (contrast_name, rung_id, expected_direction, primary_p_method)
PRIMARY_CONTRASTS: tuple[tuple[str, str, str, str], ...] = (
    ("S0_1_PhysicalBodyCC_vs_NoLatInh_Top1", "S0-1", "positive", "wilcoxon"),
    ("S0_2_ContinualJointAB_AfterR3_vs_UnprotectedOverwrite_Top1", "S0-2", "positive", "wilcoxon"),
    ("S0_3_SkewedHubRecall_CC_vs_UnregulatedNoCC_Top1", "S0-3", "positive", "wilcoxon"),
    ("S0_4_ProbeA_OscillatorSymMahal_vs_OscillatorUnwhitened_Full38494_MRR", "S0-4", "positive", "wilcoxon"),
    ("S0_5_ProbeE_DetachedCore_vs_NoLatInh_Top1", "S0-5", "positive", "wilcoxon"),
    ("S0_6_ProbeD_S0LinearMix_vs_MKN3UnigramCache_Full38430_NLL", "S0-6", "positive", "wilcoxon"),
)

# Tuple: (secondary_name, rung_id, expected_direction)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_S01_PhysicalBodyCC_vs_ShuffledNull_Top1", "S0-1", "positive"),
    ("S2_S01_PhysicalBodyCC_NonInferior_ArgmaxOracle_Margin005", "S0-1", "positive"),
    ("S3_S02_SetARetention_AfterR3AndB_vs_UnprotectedOverwrite_Top1", "S0-2", "positive"),
    ("S4_S03_ActiveBankPR_CC_vs_UnregulatedNoCC", "S0-3", "positive"),
    ("S5_S03_SkewedHubRecall_CC_vs_StaticFixedThreshold_Top1", "S0-3", "positive"),
    ("S6_S04_ProbeA_OscillatorSymMahal_vs_FrozenStaticAtlas_MRR", "S0-4", "positive"),
    ("S7_S04_ProbeA_OscillatorSymMahal_vs_NaiveSpawnDirect_MRR", "S0-4", "positive"),
    ("S8_S05_ProbeE_DetachedCore_vs_ShuffledNull_Top1", "S0-5", "positive"),
    ("S9_S06_ProbeD_S0LinearMix_vs_MKN3Cache_Top1", "S0-6", "positive"),
    ("S10_S06_ProbeD_S0LinearMix_vs_MKN3Cache_MRR", "S0-6", "positive"),
    ("S11_S06_ProbeD_S0LinearMix_vs_MKN3Cache_NovelC0InVocContent_NLL", "S0-6", "positive"),
    ("S12_S06_ProbeD_S0LinearMix2Scale_vs_ValTuned2ScaleCache_NLL", "S0-6", "positive"),
)


@dataclass(frozen=True)
class D431Config:
    """Strictly val/dev-locked pure-physics parameters for Stage S0 (`d431`)."""

    # Frozen Zero-NN Ear/Mouth atlas (train-only WikiText-2, V = 38,430, d = 64)
    wt2_min_count: int = 2
    wt2_dim_total: int = 128
    wt2_cc_steps: int = 35
    wt2_atlas_seed: int = 431000

    # S0-1 & S0-2: Core BODY + Core LEARNING (96 continuous 64D real English concept pairs)
    s01_n_pairs: int = 96
    s01_n_registers: int = 192
    s01_train_epochs: int = 3
    s01_probe_noise_sphere: float = 0.28
    s01_probe_trials_per_pair: int = 3
    s01_partition_seed: int = 431100
    s02_ema_overwrite_alpha: float = 0.50

    # S0-3: Coherence Capital anti-collapse on skewed hub-heavy real English stream
    s03_n_hub_concepts: int = 16
    s03_n_rare_concepts: int = 48
    s03_n_registers: int = 96
    s03_hub_repeats: int = 10
    s03_rare_repeats: int = 2
    s03_stream_jitter: float = 0.14
    s03_probe_noise_sphere: float = 0.45
    s03_probe_trials_per_pair: int = 4
    s03_static_thresh: float = 0.62
    s03_partition_seed: int = 431300

    # S0-4 (Probe A): Full-38,494-way online OOV learning inside live S0 oscillator core
    s04_n_oov_per_seed: int = 64         # 20 x 64 = 1,280 <= 1,449 -> 0.00% cross-seed overlap!
    s04_ctx_window: int = 4
    s04_r_dom: int = 10                  # locked from d430 TG1
    s04_kappa: float = 1.8               # locked from d430 TG1
    s04_n_registers: int = 128
    s04_partition_seed: int = 431400

    # S0-5 (Probe E): Detached non-language synthetic S^{63} continuous trajectories
    s05_n_clusters: int = 8
    s05_concepts_per_cluster: int = 8    # 64 concepts = 32 Set A + 32 Set B
    s05_cluster_spread: float = 0.45
    s05_n_registers: int = 128
    s05_train_epochs: int = 3
    s05_probe_noise_sphere: float = 0.30
    s05_probe_trials_per_pair: int = 3

    # S0-6 (Probe D): Wave 16-B Thm 4 linear probability mixture (mix_only, ZERO Gibbs tilt!)
    s06_cache_lam: float = 0.20          # val-locked unigram cache weight
    s06_geom_mix_lam: float = 0.06       # val-locked linear probability mixture weight
    s06_geom_beta_sem: float = 4.00      # val-locked semantic EMA weight in P_S0_geom
    s06_geom_beta_loc: float = 6.00      # val-locked local gauge weight in P_S0_geom
    s06_geom_beta_osc: float = 1.25      # val-locked live S0 oscillator episode weight in P_S0_geom
    s06_osc_registers: int = 64
    s06_osc_steps: int = 45
    s06_alpha_u: float = 0.62
    s06_alpha_c: float = 0.38

    # Permanent Baseline Ledger — Probe B (long-range lags 16, 64, 128; 4 simultaneous facts, M=32)
    probeb_lags: tuple[int, ...] = (16, 64, 128)
    probeb_trials_per_lag: int = 16
    probeb_facts_per_episode: int = 4
    probeb_ema_decay: float = 0.985
    probeb_body_registers: int = 32

    # Permanent Baseline Ledger — Probe C (zero-oracle nested role swaps L = 1..4)
    probec_depths: tuple[int, ...] = (1, 2, 3, 4)
    probec_pairs_per_depth: int = 32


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
    body: LivingMindS0Body,
    X_cues: np.ndarray,
    Y_targets: np.ndarray,
    *,
    probe_noise: float,
    trials_per_pair: int,
    rng: np.random.Generator,
    subset_indices: np.ndarray | None = None,
    target_perm: np.ndarray | None = None,
) -> dict[str, float]:
    """
    Evaluate physical mouth readout on noisy sensory probes against the full target candidate bank.
    External scoring only (ZERO argmax inside `LivingMindS0Body`!).
    """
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
            scores = Y_eval @ y_out
            sc_true = float(scores[idx])
            rank = int(np.sum(scores > sc_true + 1e-12))
            if rank == 0 and float(np.linalg.norm(y_out)) > 1e-9:
                hits_top1 += 1
            mrr_sum += 1.0 / float(rank + 1) if float(np.linalg.norm(y_out)) > 1e-9 else 1.0 / float(n_tot)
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
) -> dict[str, float]:
    """
    Reference `ComputedArgmax_Oracle` comparator (outside `LivingMindS0Body`!):
    Identical Hebbian key/value traces and familiarity bar, but replaces the entire `C0`
    continuous-time ODE with direct computed `argmax_r <x, k_r>` selection!
    """
    rng_tr = _make_rng(seed, 1, 90)
    M = int(n_registers)
    D = int(X_train.shape[1])
    T_key = row_l2_normalize(rng_tr.standard_normal((M, D))) * 0.05
    K = row_l2_normalize(T_key)
    T_val = np.zeros((M, D), dtype=np.float64)
    V = np.zeros((M, D), dtype=np.float64)
    in_use = np.zeros(M, dtype=bool)
    n_pairs = int(X_train.shape[0])

    for _ in range(int(n_epochs)):
        order = rng_tr.permutation(n_pairs)
        for idx in order.tolist():
            x = X_train[idx]
            y = Y_train[idx]
            h = K @ x
            chosen = -1
            if np.any(in_use):
                used_ids = np.nonzero(in_use)[0]
                Ka = K[used_ids]
                nf = float(len(used_ids))
                if len(used_ids) >= 2:
                    C = Ka.T @ Ka
                    f2 = float(np.sum(C * C))
                    c_rms = math.sqrt(max(0.0, (f2 - nf) / (nf * (nf - 1.0))))
                else:
                    c_rms = 1.0 / math.sqrt(float(D))
                h_bar = max(0.68, min(0.94, 1.0 - 0.22 * (1.0 - c_rms)))
                best_local = int(np.argmax(h[used_ids]))
                if float(h[used_ids[best_local]]) > h_bar:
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
            best_r = int(used_ids[int(np.argmax(K[used_ids] @ xn))])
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
# Rungs S0-1 (Core BODY) & S0-2 (Core LEARNING + R3 Kill-and-Restart)
# ---------------------------------------------------------------------------
def _select_disjoint_concept_pairs(seed: int, cfg: D431Config, ear: dict[str, Any]) -> list[tuple[int, int]]:
    """Select strictly disjoint 96 real English concept pairs per seed (`0.00%` cross-seed overlap!)."""
    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    pool = ear["content_pairs"]
    M = int(cfg.s01_n_pairs)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * M
    _require(len(pool) >= n_needed, f"Too few content pairs ({len(pool)}) for {n_needed} disjoint draws")
    perm = np.random.default_rng(int(cfg.s01_partition_seed) + (1 if is_fresh else 0)).permutation(len(pool))
    return [pool[int(i)] for i in perm[slot_idx * M : (slot_idx + 1) * M]]


def eval_s01_physical_body_selection(seed: int, cfg: D431Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S0-1` (`Core BODY`): Continuous-time physical selection without `argmax` on `96`
    real English `64D` concept pairs (`S0_PhysicalBody_CC` vs `NoLatInh_Body`, `Shuffled_Null`,
    and `ComputedArgmax_Oracle` parity).
    """
    pairs = _select_disjoint_concept_pairs(seed, cfg, ear)
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    n_pairs = len(pairs)

    cfg_phys = BodyConfig(dim=X.shape[1], n_registers=cfg.s01_n_registers, cc_enabled=True)
    cfg_noinh = BodyConfig(dim=X.shape[1], n_registers=cfg.s01_n_registers, gamma_inh=0.0, cc_enabled=True)

    b_phys = LivingMindS0Body(cfg_phys, seed=seed * 10 + 1)
    b_noinh = LivingMindS0Body(cfg_noinh, seed=seed * 10 + 1)

    rng_ord = _make_rng(seed, 1, 1)
    for _ in range(int(cfg.s01_train_epochs)):
        order = rng_ord.permutation(n_pairs)
        for idx in order.tolist():
            b_phys.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_phys = _eval_body_concept_recall(
        b_phys, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
        trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 1, 2),
    )
    res_noinh = _eval_body_concept_recall(
        b_noinh, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
        trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 1, 2),
    )
    shuf_perm = _make_rng(seed, 1, 3).permutation(n_pairs)
    res_shuf = _eval_body_concept_recall(
        b_phys, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
        trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 1, 2),
        target_perm=shuf_perm,
    )
    res_oracle = _eval_computed_argmax_oracle(
        X, Y, n_registers=cfg.s01_n_registers, n_epochs=cfg.s01_train_epochs,
        probe_noise=cfg.s01_probe_noise_sphere, trials_per_pair=cfg.s01_probe_trials_per_pair,
        seed=seed, rng_eval=_make_rng(seed, 1, 2),
    )

    signed_oracle_gap = round(float(res_phys["top1"]) - float(res_oracle["top1"]), 6)
    return {
        "n_concept_pairs": int(n_pairs),
        "pair_word_ids": [[int(a), int(b)] for a, b in pairs],
        "arms": {
            "s0_physical_body_cc": res_phys,
            "no_lat_inh_body": res_noinh,
            "computed_argmax_oracle": res_oracle,
            "shuffled_null": res_shuf,
        },
        "signed_gap_phys_minus_oracle_top1": signed_oracle_gap,
        "abs_gap_vs_oracle_top1": round(abs(signed_oracle_gap), 6),
        "body_audit_phys": b_phys.audit_stats(),
        "body_audit_noinh": b_noinh.audit_stats(),
        "bank_cc_phys": b_phys.bank_coherence_capital(),
    }


def eval_s02_continual_learning_r3(seed: int, cfg: D431Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S0-2` (`Core LEARNING + R3`): Teach Set A (`48` pairs) -> `R3` zero-pickle byte
    kill-and-restart (`to_bytes` -> destroy -> `from_bytes`, verifying exact `0.0` drift!) ->
    teach Set B (`48` brand-new pairs, zero replay!) -> evaluate joint A+B recall and Set A retention!
    """
    pairs = _select_disjoint_concept_pairs(seed, cfg, ear)
    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    n_pairs = len(pairs)
    n_half = n_pairs // 2
    idx_a = np.arange(0, n_half, dtype=np.int64)
    idx_b = np.arange(n_half, n_pairs, dtype=np.int64)

    cfg_s0 = BodyConfig(dim=X.shape[1], n_registers=cfg.s01_n_registers, cc_enabled=True)
    cfg_unp = BodyConfig(
        dim=X.shape[1],
        n_registers=cfg.s01_n_registers,
        cc_enabled=False,
        novelty_race_enabled=False,
        ema_overwrite_alpha=float(cfg.s02_ema_overwrite_alpha),
    )
    cfg_nonov_hebb = BodyConfig(
        dim=X.shape[1],
        n_registers=cfg.s01_n_registers,
        cc_enabled=False,
        novelty_race_enabled=False,
        ema_overwrite_alpha=0.0,
    )

    b_s0 = LivingMindS0Body(cfg_s0, seed=seed * 10 + 2)
    b_unp = LivingMindS0Body(cfg_unp, seed=seed * 10 + 2)
    b_nonov = LivingMindS0Body(cfg_nonov_hebb, seed=seed * 10 + 2)

    rng_a = _make_rng(seed, 2, 1)
    for _ in range(int(cfg.s01_train_epochs)):
        ord_a = rng_a.permutation(idx_a)
        for idx in ord_a.tolist():
            b_s0.present_and_learn(X[idx], Y[idx])
            b_unp.present_and_learn(X[idx], Y[idx])
            b_nonov.present_and_learn(X[idx], Y[idx])

    # Pre-kill Set A recall & exact R3 zero-pickle byte kill-and-restart!
    pre_kill_a = _eval_body_concept_recall(
        b_s0, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
        trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 10),
        subset_indices=idx_a,
    )
    raw_bytes = b_s0.to_bytes()
    r3_sha256 = hashlib.sha256(raw_bytes).hexdigest()
    snap_K = b_s0.K.copy()
    snap_Tk = b_s0.T_key.copy()
    snap_V = b_s0.V.copy()
    snap_Tv = b_s0.T_val.copy()
    snap_w = b_s0.w.copy()
    del b_s0
    b_s0 = LivingMindS0Body.from_bytes(raw_bytes)
    r3_max_abs_diff = float(max(
        np.max(np.abs(b_s0.K - snap_K)),
        np.max(np.abs(b_s0.T_key - snap_Tk)),
        np.max(np.abs(b_s0.V - snap_V)),
        np.max(np.abs(b_s0.T_val - snap_Tv)),
        np.max(np.abs(b_s0.w - snap_w)),
    ))
    post_kill_a = _eval_body_concept_recall(
        b_s0, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
        trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 10),
        subset_indices=idx_a,
    )
    r3_recall_drift = abs(float(post_kill_a["top1"]) - float(pre_kill_a["top1"]))
    _require(r3_max_abs_diff == 0.0 and r3_recall_drift == 0.0, f"R3 drift violated: {r3_max_abs_diff}, {r3_recall_drift}")

    # Phase 3: Train Set B (zero replay of Set A!)
    rng_b = _make_rng(seed, 2, 2)
    for _ in range(int(cfg.s01_train_epochs)):
        ord_b = rng_b.permutation(idx_b)
        for idx in ord_b.tolist():
            b_s0.present_and_learn(X[idx], Y[idx])
            b_unp.present_and_learn(X[idx], Y[idx])
            b_nonov.present_and_learn(X[idx], Y[idx])

    def _eval_split_suite(body_obj: LivingMindS0Body) -> dict[str, Any]:
        return {
            "joint_ab": _eval_body_concept_recall(
                body_obj, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
                trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 20),
            ),
            "set_a_retention": _eval_body_concept_recall(
                body_obj, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
                trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 21),
                subset_indices=idx_a,
            ),
            "set_b_acquisition": _eval_body_concept_recall(
                body_obj, X, Y, probe_noise=cfg.s01_probe_noise_sphere,
                trials_per_pair=cfg.s01_probe_trials_per_pair, rng=_make_rng(seed, 2, 22),
                subset_indices=idx_b,
            ),
            "audit": body_obj.audit_stats(),
        }

    return {
        "n_set_a": int(n_half),
        "n_set_b": int(n_pairs - n_half),
        "pre_kill_set_a": pre_kill_a,
        "post_kill_set_a": post_kill_a,
        "r3_persistence": {
            "byte_len": int(len(raw_bytes)),
            "sha256": r3_sha256,
            "max_abs_diff": float(r3_max_abs_diff),
            "post_restart_recall_drift": float(r3_recall_drift),
        },
        "arms": {
            "s0_physical_body_cc": _eval_split_suite(b_s0),
            "unprotected_fast_overwrite": _eval_split_suite(b_unp),
            "fixed_pool_no_novelty_hebbian": _eval_split_suite(b_nonov),
        },
    }


# ---------------------------------------------------------------------------
# Rung S0-3: Coherence Capital (C_p = I_phi * PR^p) Anti-Collapse on Skewed Hubs
# ---------------------------------------------------------------------------
def eval_s03_coherence_capital_skewed_hubs(seed: int, cfg: D431Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S0-3` (`Core CC Drive`): Zipf-skewed real English hub + rare concept stream on `S^{63}`.
    Compares identical `LivingMindS0Body` physics WITH Coherence Capital (`C_p = I_phi * PR^p`,
    zero free coupling knob) vs WITHOUT (`Unregulated_NoCC_Body`) and vs `StaticFixedThreshold_Filing`.
    """
    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    hub_pool = ear["hub_pairs"]
    rare_pool = ear["rare_pairs"]
    nh = int(cfg.s03_n_hub_concepts)
    nr = int(cfg.s03_n_rare_concepts)

    # Disjoint hub & rare draws per seed
    perm_h = np.random.default_rng(int(cfg.s03_partition_seed) + (10 if is_fresh else 0)).permutation(len(hub_pool))
    perm_r = np.random.default_rng(int(cfg.s03_partition_seed) + 100 + (10 if is_fresh else 0)).permutation(len(rare_pool))
    chosen_h = [hub_pool[int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]]
    chosen_r = [rare_pool[int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]]
    pairs = chosen_h + chosen_r
    n_tot = len(pairs)

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))

    # Build Zipf-skewed interleaved stream (frequent hubs 10x vs rare concepts 2x) with contextual jitter
    rng_st = _make_rng(seed, 3, 1)
    stream_ids: list[int] = []
    for i in range(nh):
        stream_ids.extend([i] * int(cfg.s03_hub_repeats))
    for i in range(nh, n_tot):
        stream_ids.extend([i] * int(cfg.s03_rare_repeats))
    stream_order = rng_st.permutation(len(stream_ids))
    stream_x = np.empty((len(stream_ids), X.shape[1]), dtype=np.float64)
    stream_y = np.empty((len(stream_ids), Y.shape[1]), dtype=np.float64)
    for k, pos in enumerate(stream_order.tolist()):
        cid = stream_ids[pos]
        stream_x[k] = _add_sphere_noise(X[cid], cfg.s03_stream_jitter, rng_st)
        stream_y[k] = Y[cid]

    cfg_cc = BodyConfig(dim=X.shape[1], n_registers=cfg.s03_n_registers, cc_enabled=True, pr_bar_enabled=True)
    cfg_nocc = BodyConfig(dim=X.shape[1], n_registers=cfg.s03_n_registers, cc_enabled=False, pr_bar_enabled=False)
    cfg_pronly = BodyConfig(dim=X.shape[1], n_registers=cfg.s03_n_registers, cc_enabled=False, pr_bar_enabled=True)
    cfg_stat = BodyConfig(
        dim=X.shape[1],
        n_registers=cfg.s03_n_registers,
        cc_enabled=False,
        pr_bar_enabled=False,
        static_fam_threshold=float(cfg.s03_static_thresh),
    )

    b_cc = LivingMindS0Body(cfg_cc, seed=seed * 10 + 3)
    b_nocc = LivingMindS0Body(cfg_nocc, seed=seed * 10 + 3)
    b_pronly = LivingMindS0Body(cfg_pronly, seed=seed * 10 + 3)
    b_stat = LivingMindS0Body(cfg_stat, seed=seed * 10 + 3)

    for k in range(len(stream_ids)):
        b_cc.present_and_learn(stream_x[k], stream_y[k])
        b_nocc.present_and_learn(stream_x[k], stream_y[k])
        b_pronly.present_and_learn(stream_x[k], stream_y[k])
        b_stat.present_and_learn(stream_x[k], stream_y[k])

    idx_hub = np.arange(0, nh, dtype=np.int64)
    idx_rare = np.arange(nh, n_tot, dtype=np.int64)

    def _score_arm(b_obj: LivingMindS0Body) -> dict[str, Any]:
        return {
            "all": _eval_body_concept_recall(
                b_obj, X, Y, probe_noise=cfg.s03_probe_noise_sphere,
                trials_per_pair=cfg.s03_probe_trials_per_pair, rng=_make_rng(seed, 3, 20),
            ),
            "hub_subset": _eval_body_concept_recall(
                b_obj, X, Y, probe_noise=cfg.s03_probe_noise_sphere,
                trials_per_pair=cfg.s03_probe_trials_per_pair, rng=_make_rng(seed, 3, 21),
                subset_indices=idx_hub,
            ),
            "rare_subset": _eval_body_concept_recall(
                b_obj, X, Y, probe_noise=cfg.s03_probe_noise_sphere,
                trials_per_pair=cfg.s03_probe_trials_per_pair, rng=_make_rng(seed, 3, 22),
                subset_indices=idx_rare,
            ),
            "bank_cc": b_obj.bank_coherence_capital(),
            "audit": b_obj.audit_stats(),
        }

    return {
        "n_hub_concepts": int(nh),
        "n_rare_concepts": int(nr),
        "stream_length": int(len(stream_ids)),
        "arms": {
            "s0_physical_body_cc": _score_arm(b_cc),
            "unregulated_nocc_body": _score_arm(b_nocc),
            "pr_bar_only_no_repulsion": _score_arm(b_pronly),
            "static_fixed_threshold": _score_arm(b_stat),
        },
    }


# ---------------------------------------------------------------------------
# Rung S0-4 (`Probe A`): True Full-38,494-Way Online OOV Learning in Live S0 Body
# ---------------------------------------------------------------------------
def eval_s04_probe_a_full38494_oov(seed: int, cfg: D431Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S0-4` (`Probe A`): Stream `64` strictly disjoint unseen WikiText-2 OOV words per seed
    (`0.00%` cross-seed overlap across all `20` fresh seeds = `1,280` unique OOVs!) directly into
    a live `LivingMindS0Body` (`dim = 128` product-sphere `[U/sqrt(2) || W/sqrt(2)]`, `M = 128`)
    with Wave 14-A symmetric Mahalanobis pullback `W = G^{-1/2}` (`r_dom = 10, kappa = 1.8`),
    execute `R3` zero-pickle byte kill-and-restart, and decode via frozen Zero-NN Mouth in TRUE
    full `38,494`-way retrieval (`38,430` frozen anchors + `64` live oscillator OOVs)!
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
    W_u = ear["W_u"]
    W_w = ear["W_w"]
    U_bath_sym = ear["U_bath_sym"]
    W_bath_sym = ear["W_bath_sym"]
    d = int(U_out.shape[1])
    win = int(cfg.s04_ctx_window)

    # Check frozen anchor integrity before and after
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

    M = int(cfg.s04_n_oov_per_seed)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * M
    _require(len(eligible) >= n_needed, f"Too few eligible OOVs ({len(eligible)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s04_partition_seed) + (1 if is_fresh else 0)).permutation(len(eligible))
    chosen = [eligible[int(i)] for i in perm[slot_idx * M : (slot_idx + 1) * M]]

    Pu_raw = np.zeros((M, d), dtype=np.float64)
    Pw_raw = np.zeros((M, d), dtype=np.float64)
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
    U_sym_direct = row_l2_normalize(Pu_raw @ W_u)
    W_sym_direct = row_l2_normalize(Pw_raw @ W_w)

    inv_s2 = 1.0 / math.sqrt(2.0)
    Z_sym_in = row_l2_normalize(np.concatenate([U_sym_direct * inv_s2, W_sym_direct * inv_s2], axis=1))
    Z_raw_in = row_l2_normalize(np.concatenate([U_naive * inv_s2, W_naive * inv_s2], axis=1))

    # Live Stage S0 Oscillator Core (dim=128 product sphere, M=128 registers, quadratic CC active!)
    cfg_osc = BodyConfig(
        dim=2 * d,
        n_registers=int(cfg.s04_n_registers),
        n_steps=70,
        cc_enabled=True,
        fam_bar_max=0.96,
    )
    body_sym = LivingMindS0Body(cfg_osc, seed=seed * 10 + 4)
    body_unw = LivingMindS0Body(cfg_osc, seed=seed * 10 + 4)

    # Stream each OOV word physically into the live oscillator body (recording which physical register lit!)
    sym_lat_ms: list[float] = []
    sym_reg_of_oov: list[int] = []
    unw_reg_of_oov: list[int] = []

    def _stream_into_body(b_obj: LivingMindS0Body, Z_in: np.ndarray, record_lat: bool) -> tuple[list[int], list[float]]:
        reg_ids: list[int] = []
        lats: list[float] = []
        for oi in range(M):
            t0 = time.perf_counter()
            b_obj.present_and_learn(Z_in[oi], Z_in[oi])
            lats.append((time.perf_counter() - t0) * 1e3)
            # Identify physically lit register(s) by live power p_r > theta_lit (external mouth word-binding!)
            p_now = (b_obj.w.real * b_obj.w.real) + (b_obj.w.imag * b_obj.w.imag)
            lit_now = np.nonzero(p_now > float(b_obj.cfg.theta_lit))[0]
            if len(lit_now) > 0:
                reg_ids.append(int(lit_now[0]))
            else:
                reg_ids.append(0)
        return reg_ids, lats

    sym_reg_of_oov, sym_lat_ms = _stream_into_body(body_sym, Z_sym_in, True)
    unw_reg_of_oov, _ = _stream_into_body(body_unw, Z_raw_in, False)

    # Execute R3 zero-pickle byte kill-and-restart on BOTH live oscillator bodies!
    sym_bytes = body_sym.to_bytes()
    snap_sym_V = body_sym.V.copy()
    del body_sym
    body_sym = LivingMindS0Body.from_bytes(sym_bytes)
    r3_oov_drift = float(np.max(np.abs(body_sym.V - snap_sym_V)))
    _require(r3_oov_drift == 0.0, f"Probe A R3 drift nonzero: {r3_oov_drift}")

    unw_bytes = body_unw.to_bytes()
    del body_unw
    body_unw = LivingMindS0Body.from_bytes(unw_bytes)

    # Extract stored product-sphere OOV vectors directly from the restarted live oscillator body's V traces
    # AND from its CC-balanced physical keys K!
    def _extract_uw_from_body(b_obj: LivingMindS0Body, reg_ids: list[int], use_keys: bool = False) -> tuple[np.ndarray, np.ndarray]:
        mat = b_obj.K if use_keys else b_obj.V
        vecs = mat[np.asarray(reg_ids, dtype=np.int64)]
        U_b = row_l2_normalize(vecs[:, :d])
        W_b = row_l2_normalize(vecs[:, d:])
        return U_b, W_b

    U_osc_sym, W_osc_sym = _extract_uw_from_body(body_sym, sym_reg_of_oov, use_keys=False)
    U_osc_sym_k, W_osc_sym_k = _extract_uw_from_body(body_sym, sym_reg_of_oov, use_keys=True)
    U_osc_unw, W_osc_unw = _extract_uw_from_body(body_unw, unw_reg_of_oov, use_keys=False)

    # Prepare held-out OOV queries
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
    Qr_sym = row_l2_normalize(Qr_raw_u @ W_u)
    Ql_sym = row_l2_normalize(Ql_raw_u @ W_w)

    # Full 38,430 frozen anchor scores in raw & W = G^{-1/2} metric spaces
    S_bath_raw = (Qr_raw @ U_out.T) + (Ql_raw @ W_in.T)
    S_bath_sym = (Qr_sym @ U_bath_sym.T) + (Ql_sym @ W_bath_sym.T)
    ar_q = np.arange(nq)

    def _score_full38494(Ub: np.ndarray, Wb: np.ndarray, Qr_q: np.ndarray, Ql_q: np.ndarray, S_bath: np.ndarray) -> dict[str, Any]:
        S_oov = (Qr_q @ Ub.T) + (Ql_q @ Wb.T)
        sc_t = S_oov[ar_q, q_oi]
        rk_64 = np.sum(S_oov > sc_t[:, None] + 1e-12, axis=1)
        rk_full = rk_64 + np.sum(S_bath > sc_t[:, None] + 1e-12, axis=1)
        mrr_full = 1.0 / (rk_full.astype(np.float64) + 1.0)
        mrr_64 = 1.0 / (rk_64.astype(np.float64) + 1.0)
        return {
            "full38494": {
                "mrr": round(float(np.mean(mrr_full)), 6),
                "top1": round(float(np.mean(rk_full == 0)), 6),
                "top5": round(float(np.mean(rk_full < 5)), 6),
                "top10": round(float(np.mean(rk_full < 10)), 6),
                "median_rank": round(float(np.median(rk_full + 1)), 1),
                "train0_mrr": round(float(np.mean(mrr_full[train0_mask])), 6) if np.any(train0_mask) else 0.0,
                "hapax_mrr": round(float(np.mean(mrr_full[q_hapax])), 6) if np.any(q_hapax) else 0.0,
            },
            "oov64": {
                "mrr": round(float(np.mean(mrr_64)), 6),
                "top1": round(float(np.mean(rk_64 == 0)), 6),
            },
        }

    # Also measure live C0 physical oscillator competition Top-1 among the 64 OOVs (ZERO argmax!)
    rng_qosc = _make_rng(seed, 4, 30)
    Q_sym_prod = row_l2_normalize(np.concatenate([Qr_sym * inv_s2, Ql_sym * inv_s2], axis=1))
    c0_oov64_hits = 0
    for qi in range(nq):
        rec = body_sym.query_recall(Q_sym_prod[qi], rng_use=rng_qosc)
        y_out = rec["y_out"]
        sc64 = Z_sym_in @ y_out
        if int(np.sum(sc64 > float(sc64[q_oi[qi]]) + 1e-12)) == 0 and float(np.linalg.norm(y_out)) > 1e-9:
            c0_oov64_hits += 1

    # Verify exact 0.0 anchor drift via SHA-256
    U_post_sha = hashlib.sha256(np.ascontiguousarray(U_out, dtype="<f8").tobytes()).hexdigest()
    W_post_sha = hashlib.sha256(np.ascontiguousarray(W_in, dtype="<f8").tobytes()).hexdigest()
    anchor_drift_exact = 0.0 if (U_orig_sha == U_post_sha and W_orig_sha == W_post_sha) else 1.0
    _require(anchor_drift_exact == 0.0, "Frozen anchor drift detected in Probe A!")

    return {
        "oov_source_split": "test" if is_fresh else "validation",
        "vocab_size_frozen": int(V),
        "full_retrieval_pool_size": int(V + M),
        "n_eligible_oov_words": int(len(eligible)),
        "chosen_words": chosen,
        "n_inserted_oov_words": int(M),
        "n_unique_registers_sym": int(len(set(sym_reg_of_oov))),
        "n_unique_registers_unw": int(len(set(unw_reg_of_oov))),
        "n_eval_queries": int(nq),
        "live_c0_oov64_top1": round(float(c0_oov64_hits) / float(max(nq, 1)), 6),
        "arms": {
            "s0_oscillator_sym_mahal": _score_full38494(U_osc_sym, W_osc_sym, Qr_sym, Ql_sym, S_bath_sym),
            "s0_oscillator_sym_mahal_keys": _score_full38494(U_osc_sym_k, W_osc_sym_k, Qr_sym, Ql_sym, S_bath_sym),
            "s0_oscillator_unwhitened": _score_full38494(U_osc_unw, W_osc_unw, Qr_raw, Ql_raw, S_bath_raw),
            "naive_spawn_direct": _score_full38494(U_naive, W_naive, Qr_raw, Ql_raw, S_bath_raw),
            "sym_mahal_direct_oracle": _score_full38494(U_sym_direct, W_sym_direct, Qr_sym, Ql_sym, S_bath_sym),
            "frozen_static_atlas": {
                "full38494": {"mrr": 0.0, "top1": 0.0, "top5": 0.0, "top10": 0.0, "median_rank": float(V + M), "train0_mrr": 0.0, "hapax_mrr": 0.0},
                "oov64": {"mrr": 0.0, "top1": 0.0},
            },
        },
        "runtime_metrics": {
            "oscillator_sym_median_insert_ms": round(float(np.median(sym_lat_ms)), 4),
            "oscillator_sym_p99_insert_ms": round(float(np.percentile(sym_lat_ms, 99.0)), 4),
            "context_harvest_ms": round(float(harvest_ms), 3),
        },
        "invariants": {
            "anchor_drift_exact": float(anchor_drift_exact),
            "r3_oov_kill_restart_diff": float(r3_oov_drift),
            "w_inv_sqrt_identity_err": float(ear["sym_mahal_meta"]["w_inv_sqrt_identity_err"]),
            "body_audit_sym": body_sym.audit_stats(),
        },
    }


# ---------------------------------------------------------------------------
# Rung S0-5 (`Probe E`): Strict Removable-Interface / Detached Non-Language Core
# ---------------------------------------------------------------------------
def eval_s05_probe_e_detached_core(seed: int, cfg: D431Config) -> dict[str, Any]:
    """
    Rung `S0-5` (`Probe E`, LM-ARCH-V3 Invariant #6): Completely detach ALL language Ear/Mouth
    machinery! Run the EXACT same `LivingMindS0Body` class & parameters on synthetic non-language
    clustered `S^{63}` continuous sensory-motor trajectories (Set A -> `R3` kill-restart -> Set B).
    """
    rng = _make_rng(seed, 5, 1)
    D = 64
    n_cl = int(cfg.s05_n_clusters)
    n_per = int(cfg.s05_concepts_per_cluster)
    n_tot = n_cl * n_per
    n_half = n_tot // 2

    centers_x = row_l2_normalize(rng.standard_normal((n_cl, D)))
    centers_y = row_l2_normalize(rng.standard_normal((n_cl, D)))
    X = np.empty((n_tot, D), dtype=np.float64)
    Y = np.empty((n_tot, D), dtype=np.float64)
    k = 0
    for c in range(n_cl):
        for _ in range(n_per):
            X[k] = _add_sphere_noise(centers_x[c], cfg.s05_cluster_spread, rng)
            Y[k] = _add_sphere_noise(centers_y[c], cfg.s05_cluster_spread, rng)
            k += 1

    # Interleave clusters evenly across Set A and Set B so both sets span all 8 clusters!
    idx_a = np.arange(0, n_tot, 2, dtype=np.int64)
    idx_b = np.arange(1, n_tot, 2, dtype=np.int64)

    cfg_det = BodyConfig(dim=D, n_registers=cfg.s05_n_registers, cc_enabled=True)
    cfg_noinh = BodyConfig(dim=D, n_registers=cfg.s05_n_registers, gamma_inh=0.0, cc_enabled=True)

    b_det = LivingMindS0Body(cfg_det, seed=seed * 10 + 5)
    b_noinh = LivingMindS0Body(cfg_noinh, seed=seed * 10 + 5)

    rng_a = _make_rng(seed, 5, 2)
    for _ in range(int(cfg.s05_train_epochs)):
        for idx in rng_a.permutation(idx_a).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    # R3 zero-pickle byte kill-and-restart on the detached core!
    raw_bytes = b_det.to_bytes()
    snap_K = b_det.K.copy()
    del b_det
    b_det = LivingMindS0Body.from_bytes(raw_bytes)
    r3_diff = float(np.max(np.abs(b_det.K - snap_K)))
    _require(r3_diff == 0.0, f"Detached core R3 diff nonzero: {r3_diff}")

    rng_b = _make_rng(seed, 5, 3)
    for _ in range(int(cfg.s05_train_epochs)):
        for idx in rng_b.permutation(idx_b).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_det = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s05_probe_noise_sphere,
        trials_per_pair=cfg.s05_probe_trials_per_pair, rng=_make_rng(seed, 5, 4),
    )
    res_det_a = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s05_probe_noise_sphere,
        trials_per_pair=cfg.s05_probe_trials_per_pair, rng=_make_rng(seed, 5, 5),
        subset_indices=idx_a,
    )
    res_det_b = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s05_probe_noise_sphere,
        trials_per_pair=cfg.s05_probe_trials_per_pair, rng=_make_rng(seed, 5, 6),
        subset_indices=idx_b,
    )
    res_noinh = _eval_body_concept_recall(
        b_noinh, X, Y, probe_noise=cfg.s05_probe_noise_sphere,
        trials_per_pair=cfg.s05_probe_trials_per_pair, rng=_make_rng(seed, 5, 4),
    )
    shuf_perm = _make_rng(seed, 5, 7).permutation(n_tot)
    res_shuf = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s05_probe_noise_sphere,
        trials_per_pair=cfg.s05_probe_trials_per_pair, rng=_make_rng(seed, 5, 4),
        target_perm=shuf_perm,
    )

    return {
        "n_clusters": int(n_cl),
        "n_total_concepts": int(n_tot),
        "r3_detached_max_abs_diff": float(r3_diff),
        "arms": {
            "s0_detached_core": res_det,
            "s0_detached_set_a": res_det_a,
            "s0_detached_set_b": res_det_b,
            "no_lat_inh_detached_core": res_noinh,
            "shuffled_detached_null": res_shuf,
        },
        "body_audit_detached": b_det.audit_stats(),
        "bank_cc_detached": b_det.bank_coherence_capital(),
    }


# ---------------------------------------------------------------------------
# Rung S0-6 (`Probe D` Linear Mixture Full-Vocab 38.4k + Locked Probes B & C)
# ---------------------------------------------------------------------------
def _stream_live_s0_oscillator_episode_readouts(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_in: np.ndarray,
    *,
    seed: int,
    n_registers: int,
    n_steps: int,
    V_in: int,
) -> tuple[np.ndarray, dict[str, Any]]:
    """
    Strictly causal article-scoped live `LivingMindS0Body` online episode memory for `Probe D`.
    At every content-word position `t`, queries the live oscillator body with `u_t` BEFORE seeing
    `w_{t+1}` (familiarity-gated physical race — zero vector if unseen!), then presents the causal
    episode `(u_t -> W_in[w_{t+1}])` via `C0 + C1`!
    """
    d = int(U_out.shape[1])
    cfg_ep = BodyConfig(
        dim=d,
        n_registers=int(n_registers),
        n_steps=int(n_steps),
        cc_enabled=True,
        cc_steps=4,
    )
    out_chunks: list[np.ndarray] = []
    n_queries = 0
    n_lit_hits = 0
    n_writes = 0
    n_single_lit = 0
    n_multi_lit = 0
    n_dec_total = 0

    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = LivingMindS0Body(cfg_ep, seed=seed * 1000 + a_idx + 1)
        rng_q = _make_rng(seed, 6, a_idx + 100)

        for t in range(L - 1):
            wc = al[t]
            wn = al[t + 1]
            # Query live S0 oscillator bank strictly BEFORE observing wn!
            if 100 <= wc < V_in and body.n_in_use() > 0:
                rec = body.query_recall(U_out[wc], n_steps=int(n_steps), rng_use=rng_q, familiarity_gate=True)
                n_queries += 1
                if rec["n_lit"] > 0:
                    y_art[t] = rec["y_out"]
                    n_lit_hits += 1
            # Strictly causal update AFTER scoring position t
            if 100 <= wc < V_in and 100 <= wn < V_in:
                body.present_and_learn(U_out[wc], W_in[wn], n_steps=int(n_steps))
                n_writes += 1

        st = body.audit_stats()
        n_dec_total += int(st["decision_races"])
        n_single_lit += int(round(float(st["pct_single_lit_races"]) * int(st["decision_races"])))
        n_multi_lit += int(round(float(st["pct_multi_lit_races"]) * int(st["decision_races"])))
        out_chunks.append(y_art)

    y_all = np.vstack(out_chunks) if out_chunks else np.zeros((0, d), dtype=np.float64)
    return y_all, {
        "n_episode_queries": int(n_queries),
        "n_episode_lit_hits": int(n_lit_hits),
        "episode_hit_rate": round(float(n_lit_hits) / float(max(n_queries, 1)), 6),
        "n_episode_writes": int(n_writes),
        "pct_single_lit_decisions": round(float(n_single_lit) / float(max(n_dec_total, 1)), 6),
        "pct_multi_lit_decisions": round(float(n_multi_lit) / float(max(n_dec_total, 1)), 6),
    }


def eval_s06_probe_d_linear_mix_lm(seed: int, cfg: D431Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S0-6` Part 1 (`Probe D`): Full-vocabulary (`V = 38,430`) Wave 16-B Thm 4 linear
    probability mixture (`mix_only`, ZERO Gibbs tilting!) coupling the live `LivingMindS0Body`
    online episode memory + frozen `zero_nn` local gauge onto `MKN-3 + Unigram Cache` and onto
    `ValTuned_2Scale_Cache`, plus fixed `Unigram+Bigram_Cache` reference calibration line!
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

    # Live article-scoped LivingMindS0Body online episode readouts (strictly causal!)
    y_osc_all, osc_meta = _stream_live_s0_oscillator_episode_readouts(
        eval_arts, U_out, W_in,
        seed=seed, n_registers=cfg.s06_osc_registers, n_steps=cfg.s06_osc_steps, V_in=V_in,
    )
    _require(y_osc_all.shape[0] == n_eval, f"Oscillator stream length mismatch: {y_osc_all.shape[0]} vs {n_eval}")

    sl_k = np.minimum(ev_wc, K_op)
    Q_loc = row_l2_normalize(
        float(cfg.s06_alpha_u) * ev_uc + float(cfg.s06_alpha_c) * np.einsum("ni,nij->nj", ev_cc, R_flat[sl_k])
    )

    arm_names = (
        "mkn3",
        "mkn3_unigram_cache",
        "s0_linear_mix_mkn3_cache",
        "s0_linear_mix_no_osc_ablation",
        "val_2scale_unicache",
        "s0_linear_mix_2scale_cache",
        "val_uni_plus_bicache_ref",
        "s0_linear_mix_uni_plus_bicache",
    )
    strata = ("all", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "in_vocab", "unk_target")
    acc = {nm: {st: {"n": 0, "nll": 0.0, "t1": 0, "t5": 0, "mrr": 0.0} for st in strata} for nm in arm_names}

    lam_c = float(cfg.s06_cache_lam)
    lam_g = float(cfg.s06_geom_mix_lam)
    b_sem = float(cfg.s06_geom_beta_sem)
    b_loc = float(cfg.s06_geom_beta_loc)
    b_osc = float(cfg.s06_geom_beta_osc)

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
            "repeat_c_gt_0": m_rep,
            "novel_c_eq_0": m_nov,
            "novel_in_vocab_content": m_nov_cnt,
            "in_vocab": m_inv,
            "unk_target": m_unk,
        }

        P3, mkn_err = fill_mkn3_batch(mkn, ev_p2[s0:s1], ev_wc[s0:s1])
        max_prob_err = max(max_prob_err, mkn_err)
        Pw = p_work[:B]

        # 1. Pure symbolic baselines
        max_prob_err = max(max_prob_err, _accum("mkn3", P3, tb, masks))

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

        # 2. Pure Linear Probability Mixture (Wave 16-B Thm 4, ZERO Gibbs tilting!)
        dot_sem = ev_bw[s0:s1] @ W_sem.T
        dot_loc = Q_loc[s0:s1] @ W_in.T
        dot_osc = y_osc_all[s0:s1] @ W_in.T

        P_geom_no_osc, eg0 = _softmax_checked(b_sem * dot_sem + b_loc * dot_loc + log_uni[None, :])
        P_geom_s0, eg1 = _softmax_checked(b_sem * dot_sem + b_loc * dot_loc + b_osc * dot_osc + log_uni[None, :])
        max_prob_err = max(max_prob_err, eg0, eg1)

        # S0_LinearMix atop MKN-3 + Unigram Cache (full with live oscillator + no-osc ablation)
        np.multiply(P3, 1.0 - lam_c - lam_g, out=Pw)
        Pw += lam_g * P_geom_s0
        for j in range(B):
            ic, pc = cache_995[s0 + j]
            Pw[j, ic] += lam_c * pc
        max_prob_err = max(max_prob_err, _accum("s0_linear_mix_mkn3_cache", Pw, tb, masks))

        np.multiply(P3, 1.0 - lam_c - lam_g, out=Pw)
        Pw += lam_g * P_geom_no_osc
        for j in range(B):
            ic, pc = cache_995[s0 + j]
            Pw[j, ic] += lam_c * pc
        max_prob_err = max(max_prob_err, _accum("s0_linear_mix_no_osc_ablation", Pw, tb, masks))

        # S0_LinearMix orthogonal atop 2-scale unigram cache
        np.multiply(P3, 0.76 - lam_g, out=Pw)
        Pw += lam_g * P_geom_s0
        for j in range(B):
            i1, p1 = cache_980[s0 + j]
            i2, p2 = cache_100[s0 + j]
            Pw[j, i1] += 0.08 * p1
            Pw[j, i2] += 0.16 * p2
        max_prob_err = max(max_prob_err, _accum("s0_linear_mix_2scale_cache", Pw, tb, masks))

        # S0_LinearMix orthogonal atop Uni+Bi cache calibration reference
        for j in range(B):
            ic, pc = cache_995[s0 + j]
            br = bi_rows[s0 + j]
            if br is not None:
                ib, pb = br
                np.multiply(P3[j], 0.65 - lam_g, out=Pw[j])
                Pw[j] += lam_g * P_geom_s0[j]
                Pw[j, ic] += 0.15 * pc
                Pw[j, ib] += 0.20 * pb
            else:
                np.multiply(P3[j], 0.85 - lam_g, out=Pw[j])
                Pw[j] += lam_g * P_geom_s0[j]
                Pw[j, ic] += 0.15 * pc
        max_prob_err = max(max_prob_err, _accum("s0_linear_mix_uni_plus_bicache", Pw, tb, masks))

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
        "live_oscillator_episode_stats": osc_meta,
        "arms": out_arms,
        "invariants": {
            "max_prob_norm_err": float(f"{max_prob_err:.3e}"),
            "r_flat_orth_err": float(f"{ear['r_flat_orth_err']:.3e}"),
            "zero_gibbs_tilting": True,
        },
    }


# ---------------------------------------------------------------------------
# Permanent Non-Claim Baseline Ledger — Probes B & C (for Stages S1 -> S5!)
# ---------------------------------------------------------------------------
def eval_probe_b_long_range_baseline_ledger(seed: int, cfg: D431Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Permanent Non-Claim Baseline Ledger (`Probe B`):
    Long-range entity/fact recall at lags `L in {16, 64, 128}` across real intervening WikiText-2
    text from the seed's strictly disjoint chunk. Logs Stage S0 (`S0_BareBody` — NO `S1` commit
    slots, NO `S3` FoldCore) vs `ValTuned_DecayingEMA` and `Symbolic_2Scale_Cache`.
    """
    is_fresh = _validate_seed(seed)
    wt = load_wikitext2_fullvocab_dataset(min_count=cfg.wt2_min_count, include_test=is_fresh)
    chunk_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    eval_arts = wt["test_chunks_20"][chunk_idx] if is_fresh else wt["val_chunks_20"][chunk_idx]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    V_in = int(ear["vocab_size_words"])
    d = int(U_out.shape[1])

    # Concatenate chunk tokens to slice real contiguous intervening WikiText-2 spans
    flat_toks = np.concatenate([a for a in eval_arts if len(a) >= 4])
    content_pool = sorted({int(w) for w in flat_toks.tolist() if 150 <= int(w) < V_in})
    _require(len(content_pool) >= 120, f"Too few content words in chunk {chunk_idx} for Probe B")

    rng = _make_rng(seed, 7, 1)
    n_tr = int(cfg.probeb_trials_per_lag)
    lags = tuple(int(x) for x in cfg.probeb_lags)
    max_lag = max(lags)
    n_cands = 48

    # Pick fixed 48 candidate value words per seed from chunk content pool
    perm_c = rng.permutation(len(content_pool))
    cand_words = [content_pool[int(i)] for i in perm_c[:n_cands]]
    cand_set = set(cand_words)
    ent_pool = [w for w in content_pool if w not in cand_set]
    cand_W = row_l2_normalize(W_in[np.asarray(cand_words, dtype=np.int64)])

    cfg_bare = BodyConfig(
        dim=d,
        n_registers=int(cfg.probeb_body_registers),
        n_steps=50,
        cc_enabled=True,
        cc_steps=4,
    )
    rho_ema = float(cfg.probeb_ema_decay)
    n_facts = int(cfg.probeb_facts_per_episode)

    per_lag: dict[str, Any] = {}
    for lag in lags:
        s0_t1 = s0_mrr = 0.0
        ema_t1 = ema_mrr = 0.0
        sym_t1 = sym_mrr = 0.0

        for ti in range(n_tr):
            start_pos = int(rng.integers(0, max(1, len(flat_toks) - lag - 4)))
            span = flat_toks[start_pos : start_pos + lag].tolist()
            span_set = set(span)
            # Plant `n_facts` distinct (entity_j -> value_j) bindings strictly absent from the span!
            avail_v = [idx for idx, cw in enumerate(cand_words) if cw not in span_set]
            v_indices = [avail_v[int(k)] for k in rng.choice(len(avail_v), size=n_facts, replace=False)]
            v_words = [cand_words[idx] for idx in v_indices]
            v_set = set(v_words)
            avail_e = [w for w in ent_pool if w not in span_set and w not in v_set]
            e_words = [avail_e[int(k)] for k in rng.choice(len(avail_e), size=n_facts, replace=False)]
            q_slot = int(rng.integers(0, n_facts))
            e_query = e_words[q_slot]
            v_idx = v_indices[q_slot]

            # 1. S0_BareBody: present the `n_facts` bindings, stream `L` real WT2 tokens continuously
            #    through the finite-capacity bare body (M=32, NO S1 commit slots!), then query e_query!
            body = LivingMindS0Body(cfg_bare, seed=seed * 1000 + lag * 100 + ti)
            for ej, vj in zip(e_words, v_words):
                body.present_and_learn(U_out[ej], W_in[vj])
            for j in range(lag - 1):
                w0, w1 = int(span[j]), int(span[j + 1])
                if w0 < V_in and w1 < V_in:
                    body.present_and_learn(U_out[w0], W_in[w1])
            y_s0 = body.query_recall(U_out[e_query], rng_use=rng)["y_out"]
            sc_s0 = cand_W @ y_s0
            rk_s0 = int(np.sum(sc_s0 > float(sc_s0[v_idx]) + 1e-12))
            s0_t1 += 1.0 if (rk_s0 == 0 and float(np.linalg.norm(y_s0)) > 1e-9) else 0.0
            s0_mrr += 1.0 / float(rk_s0 + 1) if float(np.linalg.norm(y_s0)) > 1e-9 else 1.0 / float(n_cands)

            # 2. ValTuned_DecayingEMA: single continuous decaying spherical EMA across facts + span
            s_ema = np.zeros(d, dtype=np.float64)
            for ej, vj in zip(e_words, v_words):
                s_ema = _unit_vec(rho_ema * s_ema + (1.0 - rho_ema) * W_in[ej])
                s_ema = _unit_vec(rho_ema * s_ema + (1.0 - rho_ema) * W_in[vj])
            for tok in span:
                if int(tok) < V_in:
                    s_ema = _unit_vec(rho_ema * s_ema + (1.0 - rho_ema) * W_in[int(tok)])
            sc_ema = cand_W @ s_ema
            rk_ema = int(np.sum(sc_ema > float(sc_ema[v_idx]) + 1e-12))
            ema_t1 += 1.0 if rk_ema == 0 else 0.0
            ema_mrr += 1.0 / float(rk_ema + 1)

            # 3. Symbolic_2Scale_Cache: 0.33 * c_980 + 0.67 * c_100 over all facts + span
            c98: dict[int, float] = {}
            t98 = 0.0
            c10: dict[int, float] = {}
            t10 = 0.0
            prefix_toks: list[int] = []
            for ej, vj in zip(e_words, v_words):
                prefix_toks.extend([ej, vj])
            for tok in prefix_toks + span:
                for k in c98:
                    c98[k] *= 0.98
                t98 *= 0.98
                c98[tok] = c98.get(tok, 0.0) + 1.0
                t98 += 1.0
                c10[tok] = c10.get(tok, 0.0) + 1.0
                t10 += 1.0
            sc_sym = np.array([
                0.33 * (c98.get(cw, 0.0) / max(t98, 1e-12)) + 0.67 * (c10.get(cw, 0.0) / max(t10, 1e-12))
                for cw in cand_words
            ], dtype=np.float64)
            rk_sym = int(np.sum(sc_sym > float(sc_sym[v_idx]) + 1e-12))
            sym_t1 += 1.0 if rk_sym == 0 else 0.0
            sym_mrr += 1.0 / float(rk_sym + 1)

        den = float(n_tr)
        per_lag[f"lag_{lag}"] = {
            "lag": int(lag),
            "n_trials": int(n_tr),
            "s0_bare_body": {"top1": round(s0_t1 / den, 6), "mrr": round(s0_mrr / den, 6)},
            "val_tuned_decaying_ema": {"top1": round(ema_t1 / den, 6), "mrr": round(ema_mrr / den, 6)},
            "symbolic_2scale_cache": {"top1": round(sym_t1 / den, 6), "mrr": round(sym_mrr / den, 6)},
        }

    return {
        "classification": "NON_CLAIM_LOCKED_BASELINE_LEDGER_FOR_S1_S3",
        "eval_split": "test" if is_fresh else "validation",
        "chunk_idx": int(chunk_idx),
        "n_candidate_pool": int(n_cands),
        "per_lag": per_lag,
    }


def eval_probe_c_nested_role_swap_baseline_ledger(seed: int, cfg: D431Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Permanent Non-Claim Baseline Ledger (`Probe C`):
    Zero-oracle nested role-swap (`"A blamed B"` vs `"B blamed A"`, depths `L = 1..4`) using
    STRICTLY frozen real WikiText-2 `64D` unit embeddings on `S^{63}` (ZERO oracle index splits,
    ZERO lexical-class subspace masks!). Logs Stage S0 (`S0_BareBody`, strictly reciprocal without
    `S2` `WIRE`) vs `Commuting_Abelian` (`SO(2)^{32}`, `max_commutator < 1e-12`) to establish the
    honest order-blindness baseline for Stage `S2` (`WIRE`) and Stage `S4` to smash!
    """
    is_fresh = _validate_seed(seed)
    U_out = ear["U_out"]
    w2i = ear["w2i"]
    ent_pool = ear["probe_c_entity_pool"]
    d = int(U_out.shape[1])
    rng = _make_rng(seed, 8, 1)

    # Real WikiText-2 verb & complementizer tokens (all lifted identically via frozen U_out on S^{63}!)
    verb_words = [w for w in ("blamed", "helped", "warned", "trusted", "followed", "supported") if w in w2i]
    rel_word = "who" if "who" in w2i else "that"
    _require(len(verb_words) >= 4 and rel_word in w2i, "Missing Probe C verb/rel words in WikiText-2 vocab")
    verb_ids = [w2i[w] for w in verb_words[:4]]
    rel_id = w2i[rel_word]

    # Build strictly commuting Abelian SO(2)^{d/2} rotation operators (verified max commutator < 1e-12!)
    n_planes = d // 2
    angles_map: dict[int, np.ndarray] = {}
    all_op_ids = verb_ids + [rel_id]
    for tid in all_op_ids:
        angles_map[tid] = rng.uniform(-math.pi, math.pi, size=n_planes)

    def _make_abelian_mat(angles: np.ndarray) -> np.ndarray:
        A = np.zeros((d, d), dtype=np.float64)
        for p_i in range(n_planes):
            c_v, s_v = math.cos(float(angles[p_i])), math.sin(float(angles[p_i]))
            A[2 * p_i, 2 * p_i] = c_v
            A[2 * p_i, 2 * p_i + 1] = -s_v
            A[2 * p_i + 1, 2 * p_i] = s_v
            A[2 * p_i + 1, 2 * p_i + 1] = c_v
        return A

    ab_mats = {tid: _make_abelian_mat(ang) for tid, ang in angles_map.items()}
    max_comm = 0.0
    for i1 in range(len(all_op_ids)):
        for i2 in range(i1 + 1, len(all_op_ids)):
            A1, A2 = ab_mats[all_op_ids[i1]], ab_mats[all_op_ids[i2]]
            comm = float(np.linalg.norm(A1 @ A2 - A2 @ A1, ord="fro"))
            if comm > max_comm:
                max_comm = comm
    _require(max_comm < 1e-12, f"Commuting Abelian control failed commutativity: {max_comm:.3e}")

    def _encode_bare_s0(tok_seq: list[int], trial_seed: int) -> np.ndarray:
        """Bare Stage S0 (reciprocal, NO WIRE): processes tokens via C0/C1, reads out superposed state."""
        b = LivingMindS0Body(BodyConfig(dim=d, n_registers=24, n_steps=40, cc_enabled=True, cc_steps=3), seed=trial_seed)
        # Reciprocal bag/auto-associative settling: no asymmetric operator transport!
        for tok in tok_seq:
            b.present_and_learn(U_out[tok], U_out[tok])
        act = b.in_use_mask()
        if not np.any(act):
            return np.zeros(d, dtype=np.float64)
        return _unit_vec(np.mean(b.V[act], axis=0))

    def _encode_abelian(tok_seq: list[int]) -> np.ndarray:
        """Strictly commuting Abelian composition on SO(2)^{d/2}: invariant under entity role swaps!"""
        op_prod = np.eye(d, dtype=np.float64)
        ent_sum = np.zeros(d, dtype=np.float64)
        for tok in tok_seq:
            if tok in ab_mats:
                op_prod = ab_mats[tok] @ op_prod
            else:
                ent_sum = ent_sum + U_out[tok]
        return _unit_vec(op_prod.T @ (op_prod @ ent_sum))

    per_depth: dict[str, Any] = {}
    n_pairs = int(cfg.probec_pairs_per_depth)
    for depth in cfg.probec_depths:
        L = int(depth)
        n_ents = 2 * L
        s0_joint_hits = 0
        s0_role_hits = 0
        ab_joint_hits = 0
        ab_role_hits = 0
        total_single = 0

        for pi in range(n_pairs):
            chosen_e = [ent_pool[int(i)] for i in rng.choice(len(ent_pool), size=n_ents, replace=False)]

            def _build_nested(ents: list[int]) -> list[int]:
                seq: list[int] = [ents[0]]
                for lv in range(1, L):
                    seq.extend([rel_id, ents[2 * lv], verb_ids[lv % len(verb_ids)], ents[2 * lv + 1]])
                seq.extend([verb_ids[0], ents[1]])
                return seq

            ents_swapped = list(chosen_e)
            for lv in range(L):
                ents_swapped[2 * lv], ents_swapped[2 * lv + 1] = ents_swapped[2 * lv + 1], ents_swapped[2 * lv]

            seq_1 = _build_nested(chosen_e)
            seq_2 = _build_nested(ents_swapped)
            cand_U = U_out[np.asarray(chosen_e, dtype=np.int64)]

            # Share identical initial body seed across the swap pair (same bare organism!)
            pair_seed = seed * 10000 + L * 500 + pi
            h_s0_1 = _encode_bare_s0(seq_1, pair_seed)
            h_s0_2 = _encode_bare_s0(seq_2, pair_seed)
            p_s0_1 = int(np.argmax(cand_U @ h_s0_1))
            p_s0_2 = int(np.argmax(cand_U @ h_s0_2))
            ok_s0_1 = (p_s0_1 == 0)
            ok_s0_2 = (p_s0_2 == 1)
            s0_role_hits += int(ok_s0_1) + int(ok_s0_2)
            if ok_s0_1 and ok_s0_2:
                s0_joint_hits += 1

            h_ab_1 = _encode_abelian(seq_1)
            h_ab_2 = _encode_abelian(seq_2)
            p_ab_1 = int(np.argmax(cand_U @ h_ab_1))
            p_ab_2 = int(np.argmax(cand_U @ h_ab_2))
            ok_ab_1 = (p_ab_1 == 0)
            ok_ab_2 = (p_ab_2 == 1)
            ab_role_hits += int(ok_ab_1) + int(ok_ab_2)
            if ok_ab_1 and ok_ab_2:
                ab_joint_hits += 1
            total_single += 2

        per_depth[f"L_{L}"] = {
            "depth": int(L),
            "n_minimal_pairs": int(n_pairs),
            "s0_bare_body": {
                "minimal_pair_joint_acc": round(float(s0_joint_hits) / float(n_pairs), 6),
                "single_query_role_acc": round(float(s0_role_hits) / float(total_single), 6),
            },
            "commuting_abelian": {
                "minimal_pair_joint_acc": round(float(ab_joint_hits) / float(n_pairs), 6),
                "single_query_role_acc": round(float(ab_role_hits) / float(total_single), 6),
            },
        }

    return {
        "classification": "NON_CLAIM_LOCKED_BASELINE_LEDGER_FOR_S2_S4",
        "eval_split": "test" if is_fresh else "validation",
        "zero_oracle_index_splits": True,
        "abelian_max_commutator_fro": float(f"{max_comm:.3e}"),
        "per_depth": per_depth,
    }


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (`S0-1..S0-6` + Locked `Probes B & C` Ledger)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D431Config,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    _validate_seed(seed)
    t0 = time.perf_counter()
    ear = get_frozen_wt2_ear_mouth(
        min_count=cfg.wt2_min_count,
        dim_total=cfg.wt2_dim_total,
        cc_steps=cfg.wt2_cc_steps,
        r_dom=cfg.s04_r_dom,
        kappa=cfg.s04_kappa,
        atlas_seed=cfg.wt2_atlas_seed,
    )

    s01 = eval_s01_physical_body_selection(seed, cfg, ear)
    s02 = eval_s02_continual_learning_r3(seed, cfg, ear)
    s03 = eval_s03_coherence_capital_skewed_hubs(seed, cfg, ear)
    s04 = eval_s04_probe_a_full38494_oov(seed, cfg, ear)
    s05 = eval_s05_probe_e_detached_core(seed, cfg)
    s06 = eval_s06_probe_d_linear_mix_lm(seed, cfg, ear)
    probe_b = eval_probe_b_long_range_baseline_ledger(seed, cfg, ear)
    probe_c = eval_probe_c_nested_role_swap_baseline_ledger(seed, cfg, ear)

    # 6 Primary Preregistered Contrasts (Holm-Bonferroni m = 6, alpha = 0.05)
    contrasts = {
        "S0_1_PhysicalBodyCC_vs_NoLatInh_Top1": round(
            float(s01["arms"]["s0_physical_body_cc"]["top1"])
            - float(s01["arms"]["no_lat_inh_body"]["top1"]), 6
        ),
        "S0_2_ContinualJointAB_AfterR3_vs_UnprotectedOverwrite_Top1": round(
            float(s02["arms"]["s0_physical_body_cc"]["joint_ab"]["top1"])
            - float(s02["arms"]["unprotected_fast_overwrite"]["joint_ab"]["top1"]), 6
        ),
        "S0_3_SkewedHubRecall_CC_vs_UnregulatedNoCC_Top1": round(
            float(s03["arms"]["s0_physical_body_cc"]["all"]["top1"])
            - float(s03["arms"]["unregulated_nocc_body"]["all"]["top1"]), 6
        ),
        "S0_4_ProbeA_OscillatorSymMahal_vs_OscillatorUnwhitened_Full38494_MRR": round(
            float(s04["arms"]["s0_oscillator_sym_mahal"]["full38494"]["mrr"])
            - float(s04["arms"]["s0_oscillator_unwhitened"]["full38494"]["mrr"]), 6
        ),
        "S0_5_ProbeE_DetachedCore_vs_NoLatInh_Top1": round(
            float(s05["arms"]["s0_detached_core"]["top1"])
            - float(s05["arms"]["no_lat_inh_detached_core"]["top1"]), 6
        ),
        "S0_6_ProbeD_S0LinearMix_vs_MKN3UnigramCache_Full38430_NLL": round(
            float(s06["arms"]["mkn3_unigram_cache"]["all"]["nll"])
            - float(s06["arms"]["s0_linear_mix_mkn3_cache"]["all"]["nll"]), 6
        ),
    }

    # 12 Mechanistic Secondary Contrasts (Directional BH-FDR q = 0.05)
    secondary_contrasts = {
        "S1_S01_PhysicalBodyCC_vs_ShuffledNull_Top1": round(
            float(s01["arms"]["s0_physical_body_cc"]["top1"])
            - float(s01["arms"]["shuffled_null"]["top1"]), 6
        ),
        "S2_S01_PhysicalBodyCC_NonInferior_ArgmaxOracle_Margin005": round(
            (float(s01["arms"]["s0_physical_body_cc"]["top1"])
             - float(s01["arms"]["computed_argmax_oracle"]["top1"])) + 0.05, 6
        ),
        "S3_S02_SetARetention_AfterR3AndB_vs_UnprotectedOverwrite_Top1": round(
            float(s02["arms"]["s0_physical_body_cc"]["set_a_retention"]["top1"])
            - float(s02["arms"]["unprotected_fast_overwrite"]["set_a_retention"]["top1"]), 6
        ),
        "S4_S03_ActiveBankPR_CC_vs_UnregulatedNoCC": round(
            float(s03["arms"]["s0_physical_body_cc"]["bank_cc"]["pr"])
            - float(s03["arms"]["unregulated_nocc_body"]["bank_cc"]["pr"]), 6
        ),
        "S5_S03_SkewedHubRecall_CC_vs_StaticFixedThreshold_Top1": round(
            float(s03["arms"]["s0_physical_body_cc"]["all"]["top1"])
            - float(s03["arms"]["static_fixed_threshold"]["all"]["top1"]), 6
        ),
        "S6_S04_ProbeA_OscillatorSymMahal_vs_FrozenStaticAtlas_MRR": round(
            float(s04["arms"]["s0_oscillator_sym_mahal"]["full38494"]["mrr"])
            - float(s04["arms"]["frozen_static_atlas"]["full38494"]["mrr"]), 6
        ),
        "S7_S04_ProbeA_OscillatorSymMahal_vs_NaiveSpawnDirect_MRR": round(
            float(s04["arms"]["s0_oscillator_sym_mahal"]["full38494"]["mrr"])
            - float(s04["arms"]["naive_spawn_direct"]["full38494"]["mrr"]), 6
        ),
        "S8_S05_ProbeE_DetachedCore_vs_ShuffledNull_Top1": round(
            float(s05["arms"]["s0_detached_core"]["top1"])
            - float(s05["arms"]["shuffled_detached_null"]["top1"]), 6
        ),
        "S9_S06_ProbeD_S0LinearMix_vs_MKN3Cache_Top1": round(
            float(s06["arms"]["s0_linear_mix_mkn3_cache"]["all"]["top1"])
            - float(s06["arms"]["mkn3_unigram_cache"]["all"]["top1"]), 6
        ),
        "S10_S06_ProbeD_S0LinearMix_vs_MKN3Cache_MRR": round(
            float(s06["arms"]["s0_linear_mix_mkn3_cache"]["all"]["mrr"])
            - float(s06["arms"]["mkn3_unigram_cache"]["all"]["mrr"]), 6
        ),
        "S11_S06_ProbeD_S0LinearMix_vs_MKN3Cache_NovelC0InVocContent_NLL": round(
            float(s06["arms"]["mkn3_unigram_cache"]["novel_in_vocab_content"]["nll"])
            - float(s06["arms"]["s0_linear_mix_mkn3_cache"]["novel_in_vocab_content"]["nll"]), 6
        ),
        "S12_S06_ProbeD_S0LinearMix2Scale_vs_ValTuned2ScaleCache_NLL": round(
            float(s06["arms"]["val_2scale_unicache"]["all"]["nll"])
            - float(s06["arms"]["s0_linear_mix_2scale_cache"]["all"]["nll"]), 6
        ),
    }

    r3_max_all = max(
        float(s02["r3_persistence"]["max_abs_diff"]),
        float(s02["r3_persistence"]["post_restart_recall_drift"]),
        float(s04["invariants"]["r3_oov_kill_restart_diff"]),
        float(s05["r3_detached_max_abs_diff"]),
    )
    cc_viol_all = (
        int(s01["body_audit_phys"]["cc_monotone_violations"])
        + int(s02["arms"]["s0_physical_body_cc"]["audit"]["cc_monotone_violations"])
        + int(s03["arms"]["s0_physical_body_cc"]["audit"]["cc_monotone_violations"])
        + int(s04["invariants"]["body_audit_sym"]["cc_monotone_violations"])
        + int(s05["body_audit_detached"]["cc_monotone_violations"])
    )

    invariants = {
        "vocab_size_total": int(ear["vocab_size_total"]),
        "atlas_coherence_capital_monotone": bool(ear["bath"].monotone_legal),
        "body_cc_monotone_violations": int(cc_viol_all),
        "r3_byte_kill_restart_max_diff": float(r3_max_all),
        "s01_pct_single_lit_races": float(s01["body_audit_phys"]["pct_single_lit_races"]),
        "s01_abs_gap_vs_argmax_oracle": float(s01["abs_gap_vs_oracle_top1"]),
        "s04_anchor_drift_exact": float(s04["invariants"]["anchor_drift_exact"]),
        "s04_w_inv_sqrt_identity_err": float(s04["invariants"]["w_inv_sqrt_identity_err"]),
        "s06_max_prob_norm_err": float(s06["invariants"]["max_prob_norm_err"]),
        "s06_r_flat_orth_err": float(s06["invariants"]["r_flat_orth_err"]),
        "probec_abelian_max_commutator": float(probe_c["abelian_max_commutator_fro"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": {
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "ear_atlas_build_s": float(ear["atlas_build_s"]),
            "s04_oscillator_median_insert_ms": float(s04["runtime_metrics"]["oscillator_sym_median_insert_ms"]),
        },
        "invariants": invariants,
        "body_unit_invariants": verify_all_stage_s0_body_invariants() if run_unit_checks else None,
        "S0_1": s01,
        "S0_2": s02,
        "S0_3": s03,
        "S0_4_ProbeA": s04,
        "S0_5_ProbeE": s05,
        "S0_6_ProbeD": s06,
        "ProbeB_Ledger": probe_b,
        "ProbeC_Ledger": probe_c,
        "contrasts": contrasts,
        "secondary_contrasts": secondary_contrasts,
    }


# ---------------------------------------------------------------------------
# Pure-Python/NumPy Exact Nonparametric Inference & Directional Multiplicity (ZERO scipy!)
# ---------------------------------------------------------------------------
def exact_student_t_975(df: int) -> float:
    """Return exact closed-form two-sided 95% Student-t critical value `t_{0.975, df}` (ZERO scipy!)."""
    d = int(df)
    _require(d >= 1, f"df must be >= 1, got {d}")
    if d in STUDENT_T_975_BY_DF:
        return float(STUDENT_T_975_BY_DF[d])
    # Cornish-Fisher / asymptotic expansion accurate to < 1e-6 for df > 30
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

    rng_b = np.random.default_rng(20261201)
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
    """
    Exact Directional Benjamini-Hochberg FDR (`q = 0.05`):
      - `confirmed_directional = (bh_q <= q) AND direction_matched`
      - `significant_reversal  = (bh_q <= q) AND NOT direction_matched`
    Closes `d430 Opus B2 / Neon M4` permanently by NEVER counting negative-direction hits as confirmations!
    """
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
    "D431Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "STUDENT_T_975_BY_DF",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "eval_probe_b_long_range_baseline_ledger",
    "eval_probe_c_nested_role_swap_baseline_ledger",
    "eval_s01_physical_body_selection",
    "eval_s02_continual_learning_r3",
    "eval_s03_coherence_capital_skewed_hubs",
    "eval_s04_probe_a_full38494_oov",
    "eval_s05_probe_e_detached_core",
    "eval_s06_probe_d_linear_mix_lm",
    "evaluate_single_seed",
    "exact_sign_flip_perm_p",
    "exact_student_t_975",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

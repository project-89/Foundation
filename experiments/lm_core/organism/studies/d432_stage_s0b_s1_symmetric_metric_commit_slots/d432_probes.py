"""
Stage S0B + Stage S1 Permanent 5-Probe Benchmark Harness (`Probes A-E`) & 6 Pre-Registered
Confirmatory Rungs (`S1-1..S1-6`, Holm `m = 6`, Directional BH-FDR `D1..D12`) (`d432_probes.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy` (NOT EVEN `scipy.stats`! Exact closed-form Student-t critical values + pure-Python
    exact `2^n` DP Wilcoxon signed-rank test!).
  - ZERO `torch`, `jax`, `tensorflow`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).
  - ZERO `C0` / `body.K` bypass on `Probe A` (`S1-1`)! Every query executes live single-pass `C0`
    `body.query_recall()` with explicit `body.K`-mutation non-bypass gate!
  - Unmodified `d431_body.LivingMindS0Body` imported strictly read-only ONLY for head-to-head
    Stage `S0` asymmetric-CC comparison arms (`S1-1`, `S1-2`, `S1-5`).

Pre-Registered Confirmatory Primary Family (`S1-1..S1-6`, Holm-Bonferroni `m = 6`, `alpha = 0.05`,
`n = 20` fresh disjoint seeds `43211-43230`):
  - `S1-1` (`Probe A`): TRUE Zero-Bypass Live `C0` `38,494`-Way OOV Retrieval — `S1_SymMetric_LiveC0`
    vs `S0_AsymCC_LiveC0` on Full-`38,494` Mouth MRR.
  - `S1-2` (Tight-Budget `M = 64` Hub-Hoarding Stress, `d431 D3` killer): `S1_SymMetric` vs
    `S0_AsymCC` on All-Concept Top-1 (`16` hubs x `20` + `48` rares x `1`, `jit = 0.25`, `pnoise = 0.65`).
  - `S1-3` (`Probe B` Saturated `M_fast = 12, M_outer = 12, n_steps = 90` Working-Memory Wall):
    `S1_Factored_Iouter_Qin` vs `S0B_NoCommitSlots` (`M = 12`) on Lag-128 Query-Recall Top-1
    (plus parameter-matched `S1_UnfactoredCoupled` `M = 24` in `D6`/`D7` & `QueryCond_Hebbian` in `D8`!).
  - `S1-4` (`Probe C` Clean Zero-Oracle Directed `AB != BA` Order Sensitivity):
    `S1_DirectedBody` vs `Commuting_Abelian` (`SO(2)^32`, `max_comm < 1e-12`) at `L = 1`
    (plus `Symmetric_Bag_Body` in `D9` and full `L = 1, 2, 3, 4, 8` center-embedding ledger for `S2`!).
  - `S1-5` (`Probe D` Real Held-Out WikiText-2 `20` Disjoint Chunks, De-Bundled):
    `S1_LiveOsc_Mix` vs `NoOsc_FrozenZeroNN_Mix` directly isolating live `S1` oscillator All-Token NLL
    (plus head-to-head `S1_LiveOsc` vs `S0_AsymCC_LiveOsc` in `D10` and `in_vocab` NLL in `D11`!).
  - `S1-6` (`Probe E` Detached Non-Linguistic Modality + Core BODY `45 deg`-Noise Stress):
    `S1_Detached_Body` vs `NoLatInh_Detached` on Detached Sensory Top-1 (verified in isolated fresh
    subprocess with `_FROZEN_EAR_MOUTH_CACHE == {}`!), plus Core BODY `45 deg` (`sigma = 1.00`) in `D12`!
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
_D431_DIR = _PKG_DIR.parent / "d431_stage_s0_coherence_capital_body"
if str(_D431_DIR) not in sys.path:
    sys.path.append(str(_D431_DIR))
if str(_PKG_DIR) in sys.path:
    sys.path.remove(str(_PKG_DIR))
sys.path.insert(0, str(_PKG_DIR))

from d431_body import BodyConfig as LegacyS0BodyConfig, LivingMindS0Body  # noqa: E402
from d432_body import (  # noqa: E402
    LivingMindS1Body,
    S1BodyConfig,
    _unit_vec,
    verify_all_stage_s1_body_invariants,
)
from d432_data import (  # noqa: E402
    _require,
    build_causal_multiscale_context_stream,
    fill_mkn3_batch,
    get_frozen_wt2_ear_mouth,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
)

DEV_SEEDS: list[int] = [43201, 43202, 43203, 43204]
FRESH_SEEDS: list[int] = list(range(43211, 43231))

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
    ("S1_1_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_Full38494_MouthMRR", "S1-1", "positive", "wilcoxon"),
    ("S1_2_TightM64_HubStress_SymMetric_vs_S0AsymCC_AllTop1", "S1-2", "positive", "wilcoxon"),
    ("S1_3_ProbeB_Lag128_FactoredCommitSlots_vs_S0BNoCommitSlots_Top1", "S1-3", "positive", "wilcoxon"),
    ("S1_4_ProbeC_L1_DirectedS1Body_vs_CommutingAbelian_JointAcc", "S1-4", "positive", "wilcoxon"),
    ("S1_5_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_AllNLL", "S1-5", "positive", "wilcoxon"),
    ("S1_6_ProbeE_DetachedS1Body_vs_NoLatInh_Top1", "S1-6", "positive", "wilcoxon"),
)

# 12 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("D1_S11_ProbeA_LiveC0_SymMetric_vs_Unwhitened_Full38494_MouthMRR", "S1-1", "positive"),
    ("D2_S11_ProbeA_LiveC0_SymMetric_vs_Unwhitened_OOV64_Top1", "S1-1", "positive"),
    ("D3_S11_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_StrictAnchors_MRR", "S1-1", "positive"),
    ("D4_S12_TightM64_HubStress_SymMetric_vs_S0AsymCC_RareTop1", "S1-2", "positive"),
    ("D5_S12_TightM64_HubStress_SymMetric_vs_Unwhitened_AllTop1", "S1-2", "positive"),
    ("D6_S13_ProbeB_Lag128_FactoredCommitSlots_vs_ParamMatchedUnfactoredM24_Top1", "S1-3", "positive"),
    ("D7_S13_ProbeB_Lag64_FactoredCommitSlots_vs_ParamMatchedUnfactoredM24_Top1", "S1-3", "positive"),
    ("D8_S13_ProbeB_Lag128_FactoredCommitSlots_vs_QueryCondHebbian_Top1", "S1-3", "positive"),
    ("D9_S14_ProbeC_L1_DirectedS1Body_vs_SymmetricBagBody_JointAcc", "S1-4", "positive"),
    ("D10_S15_ProbeD_LiveS1Osc_vs_LiveS0AsymCCOsc_AllNLL", "S1-5", "positive"),
    ("D11_S15_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_InVocabNLL", "S1-5", "positive"),
    ("D12_S16_CoreBody45degNoise_S1Body_vs_NoLatInh_Top1", "S1-6", "positive"),
)


@dataclass(frozen=True)
class D432Config:
    """Strictly val/dev-locked pure-physics parameters for Stage S0B + Stage S1 (`d432`)."""

    # Frozen Zero-NN Ear/Mouth atlas (identical train-only WT-2 atlas to d431 for apples-to-apples comparison)
    wt2_min_count: int = 2
    wt2_dim_total: int = 128
    wt2_cc_steps: int = 35
    wt2_atlas_seed: int = 431000
    sym_r_dom: int = 10                  # Wave 14-A / Wave 16-B Goldilocks band
    sym_kappa: float = 1.8               # Calibrated strictly on dev / Wave 14-A

    # S1-1 (Probe A): TRUE Zero-Bypass Live C0 OOV 38,494-Way Retrieval
    s11_n_oov_per_seed: int = 64         # 20 x 64 = 1,280 <= 1,449 -> 0.00% cross-seed overlap!
    s11_ctx_window: int = 4
    s11_n_registers: int = 128
    s11_partition_seed: int = 432100

    # S1-2: Tight-Budget M = 64 Hub-Hoarding Stress (Exact d431 D3 Killer Regime)
    s12_n_hub_concepts: int = 16
    s12_n_rare_concepts: int = 48
    s12_n_registers: int = 64
    s12_hub_repeats: int = 20
    s12_rare_repeats: int = 1
    s12_stream_jitter: float = 0.25
    s12_probe_noise_sphere: float = 0.65
    s12_probe_trials_per_pair: int = 4
    s12_partition_seed: int = 432200

    # S1-3 (Probe B): Saturated M_fast = 12, M_outer = 12, n_steps = 90 Lag-16/64/128 Wall
    s13_lags: tuple[int, ...] = (16, 64, 128)
    s13_trials_per_lag: int = 16
    s13_facts_per_episode: int = 4
    s13_n_cands: int = 48
    s13_fast_registers: int = 12
    s13_outer_registers: int = 12
    s13_n_steps: int = 90
    s13_hebb_decay: float = 0.985

    # S1-4 (Probe C): Zero-Oracle Directed AB != BA & Nested Center-Embedding Ledger
    s14_depths: tuple[int, ...] = (1, 2, 3, 4, 8)
    s14_pairs_per_depth: int = 32
    s14_body_registers: int = 48

    # S1-5 (Probe D): Real Held-Out WT-2 20 Disjoint Chunks — De-Bundled Live S1 Osc Lift
    s15_cache_lam: float = 0.20
    s15_geom_mix_lam: float = 0.06
    s15_geom_beta_sem: float = 4.00
    s15_geom_beta_loc: float = 6.00
    s15_geom_beta_osc: float = 2.00      # Validated strictly on WT-2 valid (dev seeds)!
    s15_osc_fast_registers: int = 56
    s15_osc_outer_registers: int = 24
    s15_osc_rare_commit_rank: int = 2500
    s15_osc_steps: int = 70
    s15_osc_gap_steps: int = 18
    s15_s0_osc_registers: int = 64
    s15_s0_osc_steps: int = 45
    s15_alpha_u: float = 0.62
    s15_alpha_c: float = 0.38

    # S1-6 (Probe E): Detached Non-Linguistic Modality + Core BODY 45-deg Noise Stress
    s16_n_clusters: int = 8
    s16_concepts_per_cluster: int = 8    # 64 concepts = 32 Set A + 32 Set B
    s16_cluster_spread: float = 0.45
    s16_detached_registers: int = 128
    s16_train_epochs: int = 3
    s16_detached_probe_noise: float = 0.30
    s16_probe_trials_per_pair: int = 3
    s16_core_n_pairs: int = 96
    s16_core_registers: int = 192
    s16_core_45deg_noise: float = 1.00   # Expected cos = 1/sqrt(2) = 0.7071 (45 degrees!)
    s16_core_partition_seed: int = 432600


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
    """Reference computed-`argmax` oracle comparator (strictly outside `LivingMindS1Body`!)."""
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
# Rung S1-1 (`Probe A`): TRUE Zero-Bypass Live C0 OOV 38,494-Way Retrieval
# ---------------------------------------------------------------------------
def eval_s11_probe_a_live_c0_oov(seed: int, cfg: D432Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S1-1` (`Probe A`): TRUE zero-bypass end-to-end live `C0` oscillator OOV retrieval across
    all `38,494` vocabulary words (`38,430` frozen anchors + `64` live oscillator OOVs)!

    Closes `d431 B1` permanently:
      - ZERO external `word_id -> reg_id` table!
      - ZERO direct `body.V[reg]` readout bypass!
      - EVERY query runs through `body.query_recall(z_query)` -> physical mouth superposition `y_out`!
      - Explicit NON-BYPASS gate: mutates `body.K` (keeping `body.V` frozen!) and verifies
        `abs(mrr_orig - mrr_mut_K) > 0.05` AND `abs(mrr_live_c0 - mrr_direct_oracle) > 0.005`!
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
    win = int(cfg.s11_ctx_window)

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

    M_oov = int(cfg.s11_n_oov_per_seed)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * M_oov
    _require(len(eligible) >= n_needed, f"Too few eligible OOVs ({len(eligible)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s11_partition_seed) + (1 if is_fresh else 0)).permutation(len(eligible))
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
        U_oov_true: np.ndarray,
        W_oov_true: np.ndarray,
        Qr_q: np.ndarray,
        Ql_q: np.ndarray,
        U_bath: np.ndarray,
        W_bath: np.ndarray,
        S_bath_q: np.ndarray,
        rng_q: np.random.Generator,
    ) -> dict[str, Any]:
        """TRUE live C0 physical recall & mouth decoding — ZERO word->reg table, ZERO V bypass!"""
        Y_out = np.zeros((nq, 2 * d), dtype=np.float64)
        valid_out = np.zeros(nq, dtype=bool)
        for qi in range(nq):
            rec = body_obj.query_recall(Q_in_body[qi], rng_use=rng_q)
            yo = rec["y_out"]
            if float(np.linalg.norm(yo)) > 1e-9:
                Y_out[qi] = yo
                valid_out[qi] = True

        # 1. Live C0 64-way OOV candidate scoring via physical mouth readout y_out
        S_64 = Y_out @ Z_target_space.T
        sc64_t = S_64[ar_q, q_oi]
        rk64 = np.sum(S_64 > sc64_t[:, None] + 1e-12, axis=1)
        hit64 = (rk64 == 0) & valid_out
        oov64_top1 = float(np.mean(hit64))
        oov64_mrr = float(np.mean(np.where(valid_out, 1.0 / (rk64.astype(np.float64) + 1.0), 1.0 / float(M_oov))))

        # 2. Live C0 Full-38,494 Mouth Decode (decode physical y_out directly against all 38,430 anchors + 64 OOVs!)
        Yu = row_l2_normalize(Y_out[:, :d])
        Yw = row_l2_normalize(Y_out[:, d:])
        S_m_oov = (Yu @ U_oov_true.T) + (Yw @ W_oov_true.T)
        S_m_bath = (Yu @ U_bath.T) + (Yw @ W_bath.T)
        sc_m_t = S_m_oov[ar_q, q_oi]
        rk_m_64 = np.sum(S_m_oov > sc_m_t[:, None] + 1e-12, axis=1)
        rk_m_full = rk_m_64 + np.sum(S_m_bath > sc_m_t[:, None] + 1e-12, axis=1)
        mrr_m_full_vec = np.where(valid_out, 1.0 / (rk_m_full.astype(np.float64) + 1.0), 1.0 / float(V + M_oov))

        # 3. Live C0 Strict-vs-Anchors Full-38,494 (wrong C0 register = miss; right register competes vs 38,430 anchors!)
        sc_q_y = np.sum(Qr_q * Yu, axis=1) + np.sum(Ql_q * Yw, axis=1)
        rk_vs_bath = np.sum(S_bath_q > sc_q_y[:, None] + 1e-12, axis=1)
        strict_top1 = float(np.mean(hit64 & (rk_vs_bath == 0)))
        strict_mrr = float(np.mean(np.where(hit64, 1.0 / (rk_vs_bath.astype(np.float64) + 1.0), 0.0)))

        # Active register key-value self-alignment cos(K, V) (computed strictly over body.in_use_mask()!)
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
            "full38494_mouth": {
                "mrr": round(float(np.mean(mrr_m_full_vec)), 6),
                "top1": round(float(np.mean((rk_m_full == 0) & valid_out)), 6),
                "top5": round(float(np.mean((rk_m_full < 5) & valid_out)), 6),
                "top10": round(float(np.mean((rk_m_full < 10) & valid_out)), 6),
                "train0_mrr": round(float(np.mean(mrr_m_full_vec[train0_mask])), 6) if np.any(train0_mask) else 0.0,
                "hapax_mrr": round(float(np.mean(mrr_m_full_vec[q_hapax])), 6) if np.any(q_hapax) else 0.0,
            },
            "oov64": {
                "top1": round(oov64_top1, 6),
                "mrr": round(oov64_mrr, 6),
            },
            "strict_vs_anchors": {
                "top1": round(strict_top1, 6),
                "mrr": round(strict_mrr, 6),
            },
            "audit": body_obj.audit_stats(),
        }

    # --- Arm 1: Stage S0B/S1 LEDGER-Closed Symmetric-Metric Live C0 Body ---
    cfg_s1_sym = S1BodyConfig(
        dim=2 * d,
        n_fast_registers=int(cfg.s11_n_registers),
        n_outer_registers=0,
        n_steps=90,
        h_bar_max=0.96,
        pullback_values=True,
    )
    body_s1_sym = LivingMindS1Body(cfg_s1_sym, seed=seed * 10 + 1, metric_pullback=pullback_pa)
    sym_lat_ms: list[float] = []
    for oi in range(M_oov):
        t0 = time.perf_counter()
        body_s1_sym.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
        sym_lat_ms.append((time.perf_counter() - t0) * 1e3)

    # R3 zero-pickle kill-and-restart on S1 symmetric-metric body!
    sym_bytes = body_s1_sym.to_bytes()
    body_s1_sym_reborn = LivingMindS1Body.from_bytes(sym_bytes)
    r3_oov_drift = body_s1_sym.max_abs_state_diff(body_s1_sym_reborn)
    _require(r3_oov_drift == 0.0, f"Probe A R3 drift nonzero: {r3_oov_drift}")
    body_s1_sym = body_s1_sym_reborn

    # --- Arm 2: Legacy Stage S0 Asymmetric CC Body (unmodified d431_body.LivingMindS0Body!) ---
    cfg_s0_cc = LegacyS0BodyConfig(
        dim=2 * d,
        n_registers=int(cfg.s11_n_registers),
        n_steps=70,
        cc_enabled=True,
        fam_bar_max=0.96,
    )
    body_s0_cc = LivingMindS0Body(cfg_s0_cc, seed=seed * 10 + 1)
    for oi in range(M_oov):
        body_s0_cc.present_and_learn(Z_sym_in[oi], Z_sym_in[oi])
    body_s0_cc = LivingMindS0Body.from_bytes(body_s0_cc.to_bytes())

    # --- Arm 3: LEDGER-Closed Unwhitened (W = I) Live C0 Body ---
    cfg_s1_unw = S1BodyConfig(
        dim=2 * d,
        n_fast_registers=int(cfg.s11_n_registers),
        n_outer_registers=0,
        n_steps=90,
        h_bar_max=0.96,
        pullback_values=False,
    )
    body_s1_unw = LivingMindS1Body(cfg_s1_unw, seed=seed * 10 + 1, metric_pullback=None)
    for oi in range(M_oov):
        body_s1_unw.present_and_learn(Z_raw_in[oi], Z_raw_in[oi])
    body_s1_unw = LivingMindS1Body.from_bytes(body_s1_unw.to_bytes())

    res_s1_sym = _eval_live_c0_body(
        body_s1_sym, Q_raw_prod, Z_sym_in, U_sym_true, W_sym_true, Qr_sym, Ql_sym,
        U_bath_sym, W_bath_sym, S_bath_sym, _make_rng(seed, 1, 30),
    )
    res_s0_cc = _eval_live_c0_body(
        body_s0_cc, Q_sym_prod, Z_sym_in, U_sym_true, W_sym_true, Qr_sym, Ql_sym,
        U_bath_sym, W_bath_sym, S_bath_sym, _make_rng(seed, 1, 30),
    )
    res_s1_unw = _eval_live_c0_body(
        body_s1_unw, Q_raw_prod, Z_raw_in, U_naive, W_naive, Qr_raw, Ql_raw,
        U_out, W_in, S_bath_raw, _make_rng(seed, 1, 30),
    )

    # --- NON-BYPASS SANITY CHECK (`body.K` mutation proves live C0 reads K, NOT bypassed V!) ---
    body_k_mut = LivingMindS1Body.from_bytes(sym_bytes)
    act_ids = np.nonzero(body_k_mut.in_use_mask())[0]
    rng_mut = _make_rng(seed, 1, 99)
    # Deterministic derangement/cyclic shift of active keys while leaving body_k_mut.V 100% untouched!
    if len(act_ids) >= 2:
        rolled = np.roll(act_ids, max(1, len(act_ids) // 3))
        body_k_mut.K[act_ids] = body_k_mut.K[rolled].copy()
    res_k_mut = _eval_live_c0_body(
        body_k_mut, Q_raw_prod, Z_sym_in, U_sym_true, W_sym_true, Qr_sym, Ql_sym,
        U_bath_sym, W_bath_sym, S_bath_sym, _make_rng(seed, 1, 30),
    )
    k_mut_mrr_diff = abs(
        float(res_s1_sym["full38494_mouth"]["mrr"]) - float(res_k_mut["full38494_mouth"]["mrr"])
    )

    # Analytical non-oscillator upper-bound oracle (verified strictly != s1_sym_metric_live_c0!)
    S_oov_or = (Qr_sym @ U_sym_true.T) + (Ql_sym @ W_sym_true.T)
    sc_or_t = S_oov_or[ar_q, q_oi]
    rk64_or = np.sum(S_oov_or > sc_or_t[:, None] + 1e-12, axis=1)
    rkfull_or = rk64_or + np.sum(S_bath_sym > sc_or_t[:, None] + 1e-12, axis=1)
    oracle_full_mrr = round(float(np.mean(1.0 / (rkfull_or.astype(np.float64) + 1.0))), 6)
    oracle_oov64_top1 = round(float(np.mean(rk64_or == 0)), 6)
    live_vs_oracle_abs_diff = abs(float(res_s1_sym["full38494_mouth"]["mrr"]) - oracle_full_mrr)

    # Verify exact 0.0 frozen anchor drift via SHA-256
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
            "s1_sym_metric_live_c0": res_s1_sym,
            "s0_asym_cc_live_c0": res_s0_cc,
            "s1_unwhitened_live_c0": res_s1_unw,
            "sym_mahal_direct_oracle_ref": {
                "full38494_mrr": oracle_full_mrr,
                "oov64_top1": oracle_oov64_top1,
            },
        },
        "runtime_metrics": {
            "s1_sym_median_insert_ms": round(float(np.median(sym_lat_ms)), 4),
            "s1_sym_p99_insert_ms": round(float(np.percentile(sym_lat_ms, 99.0)), 4),
            "context_harvest_ms": round(float(harvest_ms), 3),
        },
        "invariants": {
            "anchor_drift_exact": float(anchor_drift_exact),
            "r3_oov_kill_restart_diff": float(r3_oov_drift),
            "non_bypass_k_mutation_mrr_diff": round(float(k_mut_mrr_diff), 6),
            "k_mutated_mouth_mrr": float(res_k_mut["full38494_mouth"]["mrr"]),
            "live_c0_vs_direct_oracle_abs_diff": round(float(live_vs_oracle_abs_diff), 6),
            "s1_sym_mean_cos_K_V": float(res_s1_sym["mean_cos_K_V"]),
            "s0_cc_mean_cos_K_V": float(res_s0_cc["mean_cos_K_V"]),
            "w_inv_sqrt_identity_err": float(ear["sym_mahal_meta"]["w_inv_sqrt_identity_err"]),
            "recall_retries": int(res_s1_sym["audit"]["recall_retries"]) + int(res_s1_unw["audit"]["recall_retries"]),
            "max_gap_residual_power": max(
                float(res_s1_sym["audit"]["max_gap_residual_power"]),
                float(res_s1_unw["audit"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S1-2: Tight-Budget M = 64 Hub-Hoarding Stress (Exact d431 D3 Killer!)
# ---------------------------------------------------------------------------
def eval_s12_tight_m64_hub_stress(seed: int, cfg: D432Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S1-2`: Exact `d431 D3` tight-budget hub self-fragmentation killer regime:
    `M = 64` registers, `16` frequent hubs x `20` noisy repeats + `48` rares x `1` repeat,
    `stream_jitter = 0.25`, `probe_noise = 0.65`.

    Compares Stage `S0B/S1` shared symmetric metric (`S1_SymMetric`) vs unmodified Stage `S0`
    asymmetric CC (`S0_AsymCC`) and LEDGER-closed unwhitened (`S1_Unwhitened_NoCC`).
    """
    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    hub_pool = ear["hub_pairs"]
    rare_pool = ear["rare_pairs"]
    nh = int(cfg.s12_n_hub_concepts)
    nr = int(cfg.s12_n_rare_concepts)

    n_slots = len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)
    _require(len(hub_pool) >= n_slots * nh, f"Too few hub_pairs ({len(hub_pool)}) for {n_slots * nh}")
    _require(len(rare_pool) >= n_slots * nr, f"Too few rare_pairs ({len(rare_pool)}) for {n_slots * nr}")

    perm_h = np.random.default_rng(int(cfg.s12_partition_seed) + (10 if is_fresh else 0)).permutation(len(hub_pool))
    perm_r = np.random.default_rng(int(cfg.s12_partition_seed) + 100 + (10 if is_fresh else 0)).permutation(len(rare_pool))
    chosen_h = [hub_pool[int(i)] for i in perm_h[slot_idx * nh : (slot_idx + 1) * nh]]
    chosen_r = [rare_pool[int(i)] for i in perm_r[slot_idx * nr : (slot_idx + 1) * nr]]
    pairs = chosen_h + chosen_r
    n_tot = len(pairs)

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))

    rng_st = _make_rng(seed, 2, 1)
    stream_ids: list[int] = []
    for i in range(nh):
        stream_ids.extend([i] * int(cfg.s12_hub_repeats))
    for i in range(nh, n_tot):
        stream_ids.extend([i] * int(cfg.s12_rare_repeats))
    stream_order = rng_st.permutation(len(stream_ids))
    stream_cids = [stream_ids[pos] for pos in stream_order.tolist()]
    stream_x = np.empty((len(stream_cids), X.shape[1]), dtype=np.float64)
    stream_y = np.empty((len(stream_cids), Y.shape[1]), dtype=np.float64)
    for k, cid in enumerate(stream_cids):
        stream_x[k] = _add_sphere_noise(X[cid], cfg.s12_stream_jitter, rng_st)
        stream_y[k] = Y[cid]

    M_tight = int(cfg.s12_n_registers)
    b_s1_sym = LivingMindS1Body(
        S1BodyConfig(dim=X.shape[1], n_fast_registers=M_tight, n_outer_registers=0),
        seed=seed * 10 + 2,
        metric_pullback=ear["pullback_u_cue"],
    )
    b_s0_cc = LivingMindS0Body(
        LegacyS0BodyConfig(dim=X.shape[1], n_registers=M_tight, cc_enabled=True, pr_bar_enabled=True),
        seed=seed * 10 + 2,
    )
    b_s1_unw = LivingMindS1Body(
        S1BodyConfig(dim=X.shape[1], n_fast_registers=M_tight, n_outer_registers=0),
        seed=seed * 10 + 2,
        metric_pullback=None,
    )

    idx_hub = np.arange(0, nh, dtype=np.int64)
    idx_rare = np.arange(nh, n_tot, dtype=np.int64)

    def _run_and_score(b_obj: Any, is_s1: bool) -> dict[str, Any]:
        hub_recruits = 0
        rare_recruits = 0
        rare_starved = 0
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
            b_obj, X, Y, probe_noise=cfg.s12_probe_noise_sphere,
            trials_per_pair=cfg.s12_probe_trials_per_pair, rng=_make_rng(seed, 2, 20),
        )
        ev_hub = _eval_body_concept_recall(
            b_obj, X, Y, probe_noise=cfg.s12_probe_noise_sphere,
            trials_per_pair=cfg.s12_probe_trials_per_pair, rng=_make_rng(seed, 2, 21),
            subset_indices=idx_hub,
        )
        ev_rare = _eval_body_concept_recall(
            b_obj, X, Y, probe_noise=cfg.s12_probe_noise_sphere,
            trials_per_pair=cfg.s12_probe_trials_per_pair, rng=_make_rng(seed, 2, 22),
            subset_indices=idx_rare,
        )
        geom = b_obj.bank_geometry_stats() if is_s1 else b_obj.bank_coherence_capital()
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
            "audit": b_obj.audit_stats(),
        }

    arm_s1_sym = _run_and_score(b_s1_sym, True)
    arm_s0_cc = _run_and_score(b_s0_cc, False)
    arm_s1_unw = _run_and_score(b_s1_unw, True)

    return {
        "n_hub_concepts": int(nh),
        "n_rare_concepts": int(nr),
        "n_registers_tight": int(M_tight),
        "stream_length": int(len(stream_cids)),
        "arms": {
            "s1_sym_metric": arm_s1_sym,
            "s0_asym_cc": arm_s0_cc,
            "s1_unwhitened_nocc": arm_s1_unw,
        },
        "invariants": {
            "recall_retries": int(arm_s1_sym["audit"]["recall_retries"]) + int(arm_s1_unw["audit"]["recall_retries"]),
            "max_gap_residual_power": max(
                float(arm_s1_sym["audit"]["max_gap_residual_power"]),
                float(arm_s1_unw["audit"]["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Rung S1-3 (`Probe B`): Saturated Lag-16/64/128 Working-Memory Wall
# ---------------------------------------------------------------------------
def eval_s13_probe_b_commit_slots(seed: int, cfg: D432Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S1-3` (`Probe B`): Exact `d431 D6` saturated lag-16/64/128 working-memory wall:
      - `4` distinct `(entity_j -> value_j)` facts + `L in {16, 64, 128}` real WT-2 distractor tokens
      - Canonical `n_steps = 90` (`0.0%` initial zero-lit encoding loss!)
      - Compares:
          1. `s1_factored_iouter_qin` (`M_fast = 12, M_outer = 12`, `I_outer (+) Q_in`, `R_bg = I`)
          2. `s0b_no_commit_slots` (`M_fast = 12, M_outer = 0`, no commit slots)
          3. `s1_unfactored_coupled_m24` (Parameter-matched `M_fast = 24, M_outer = 0` — anti-strawman!)
          4. `query_cond_decaying_hebbian` (Distributed decaying associative matrix receiving `e_query`)
          5. `query_cond_bigram_cache` (Unbounded exact symbolic bigram lookup ceiling)
      - Verifies exact `0.0` outer-slot drift across all `L` distractor steps AND verifies `Q_in`
        remains genuinely alive on recent distractor queries through the SAME unified `C0` recall!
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

    rng = _make_rng(seed, 3, 1)
    n_tr = int(cfg.s13_trials_per_lag)
    lags = tuple(int(x) for x in cfg.s13_lags)
    n_cands = int(cfg.s13_n_cands)
    n_facts = int(cfg.s13_facts_per_episode)
    rho_h = float(cfg.s13_hebb_decay)

    perm_c = rng.permutation(len(content_pool))
    cand_words = [content_pool[int(i)] for i in perm_c[:n_cands]]
    cand_set = set(cand_words)
    ent_pool = [w for w in content_pool if w not in cand_set]
    cand_W = row_l2_normalize(W_in[np.asarray(cand_words, dtype=np.int64)])

    M_fast = int(cfg.s13_fast_registers)
    M_outer = int(cfg.s13_outer_registers)
    M_tot = M_fast + M_outer

    cfg_s1_fact = S1BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=M_outer, n_steps=int(cfg.s13_n_steps))
    cfg_s0b = S1BodyConfig(dim=d, n_fast_registers=M_fast, n_outer_registers=0, n_steps=int(cfg.s13_n_steps))
    cfg_unfac = S1BodyConfig(dim=d, n_fast_registers=M_tot, n_outer_registers=0, n_steps=int(cfg.s13_n_steps))

    per_lag: dict[str, Any] = {}
    max_outer_drift_all = 0.0
    total_init_zero_lit = 0
    total_init_facts = 0
    total_retries = 0
    max_gap_p = 0.0

    for lag in lags:
        acc_s1 = {"t1": 0.0, "mrr": 0.0, "fast_in_use": 0.0, "fast_full": 0, "outer_in_use": 0.0, "lit_outer": 0, "recent_qin_cos": 0.0, "recent_lit_fast": 0, "recent_n": 0}
        acc_s0b = {"t1": 0.0, "mrr": 0.0, "in_use": 0.0, "full": 0}
        acc_unf = {"t1": 0.0, "mrr": 0.0, "in_use": 0.0, "full": 0}
        acc_heb = {"t1": 0.0, "mrr": 0.0}
        acc_bi = {"t1": 0.0, "mrr": 0.0}

        rng_q_s1 = _make_rng(seed, 31, lag)
        rng_q_s0b = _make_rng(seed, 32, lag)
        rng_q_unf = _make_rng(seed, 33, lag)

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

            trial_seed = seed * 10000 + lag * 100 + ti
            b_s1 = LivingMindS1Body(cfg_s1_fact, seed=trial_seed, metric_pullback=pullback_u)
            b_s0b = LivingMindS1Body(cfg_s0b, seed=trial_seed, metric_pullback=pullback_u)
            b_unf = LivingMindS1Body(cfg_unfac, seed=trial_seed, metric_pullback=pullback_u)

            # 1. Present 4 salient facts (commit_broadcast = 1.0 identically to all 3 oscillator bodies!)
            for ej, vj in zip(e_words, v_words):
                r_s1 = b_s1.present_and_learn(U_out[ej], W_in[vj], commit_broadcast=1.0)
                r_s0b = b_s0b.present_and_learn(U_out[ej], W_in[vj], commit_broadcast=1.0)
                r_unf = b_unf.present_and_learn(U_out[ej], W_in[vj], commit_broadcast=1.0)
                total_init_facts += 3
                total_init_zero_lit += int(r_s1["n_lit"] == 0) + int(r_s0b["n_lit"] == 0) + int(r_unf["n_lit"] == 0)

            # Snapshot I_outer right before streaming L distractor tokens!
            snap_oK = b_s1.K[b_s1.outer_mask].copy()
            snap_oV = b_s1.V[b_s1.outer_mask].copy()
            snap_oTk = b_s1.T_key[b_s1.outer_mask].copy()
            snap_oTv = b_s1.T_val[b_s1.outer_mask].copy()

            # 2. Stream L real WikiText-2 distractor token pairs (commit_broadcast = 0.0!)
            last_valid_pair: tuple[int, int] | None = None
            for j in range(lag - 1):
                w0, w1 = int(span[j]), int(span[j + 1])
                if w0 < V_in and w1 < V_in:
                    b_s1.present_and_learn(U_out[w0], W_in[w1], commit_broadcast=0.0)
                    b_s0b.present_and_learn(U_out[w0], W_in[w1], commit_broadcast=0.0)
                    b_unf.present_and_learn(U_out[w0], W_in[w1], commit_broadcast=0.0)
                    last_valid_pair = (w0, w1)

            # Verify exact R_bg = I filler transparency on I_outer!
            o_drift = max(
                float(np.max(np.abs(b_s1.K[b_s1.outer_mask] - snap_oK))),
                float(np.max(np.abs(b_s1.V[b_s1.outer_mask] - snap_oV))),
                float(np.max(np.abs(b_s1.T_key[b_s1.outer_mask] - snap_oTk))),
                float(np.max(np.abs(b_s1.T_val[b_s1.outer_mask] - snap_oTv))),
            )
            if o_drift > max_outer_drift_all:
                max_outer_drift_all = o_drift

            # 3. Unified C0 Query Recall (ZERO routing oracle!)
            def _score_y(y_vec: np.ndarray) -> tuple[float, float]:
                yn = float(np.linalg.norm(y_vec))
                sc = cand_W @ y_vec
                rk = int(np.sum(sc > float(sc[v_idx]) + 1e-12))
                return (1.0 if (rk == 0 and yn > 1e-9) else 0.0), (1.0 / float(rk + 1) if yn > 1e-9 else 1.0 / float(n_cands))

            rec_s1 = b_s1.query_recall(U_out[e_query], rng_use=rng_q_s1)
            t1_s1, mrr_s1 = _score_y(rec_s1["y_out"])
            acc_s1["t1"] += t1_s1
            acc_s1["mrr"] += mrr_s1
            acc_s1["fast_in_use"] += float(b_s1.n_in_use_fast())
            acc_s1["fast_full"] += int(b_s1.n_in_use_fast() >= M_fast)
            acc_s1["outer_in_use"] += float(b_s1.n_in_use_outer())
            acc_s1["lit_outer"] += int(rec_s1["n_lit_outer"] >= 1 and rec_s1["n_lit_fast"] == 0)

            # Verify Q_in is also alive through the SAME unified C0 recall!
            if last_valid_pair is not None:
                rec_last = b_s1.query_recall(U_out[last_valid_pair[0]], rng_use=rng_q_s1)
                acc_s1["recent_qin_cos"] += float(np.dot(rec_last["y_out"], W_in[last_valid_pair[1]]))
                acc_s1["recent_lit_fast"] += int(rec_last["n_lit_fast"] >= 1)
                acc_s1["recent_n"] += 1

            rec_s0b = b_s0b.query_recall(U_out[e_query], rng_use=rng_q_s0b)
            t1_s0b, mrr_s0b = _score_y(rec_s0b["y_out"])
            acc_s0b["t1"] += t1_s0b
            acc_s0b["mrr"] += mrr_s0b
            acc_s0b["in_use"] += float(b_s0b.n_in_use())
            acc_s0b["full"] += int(b_s0b.n_in_use() >= M_fast)

            rec_unf = b_unf.query_recall(U_out[e_query], rng_use=rng_q_unf)
            t1_unf, mrr_unf = _score_y(rec_unf["y_out"])
            acc_unf["t1"] += t1_unf
            acc_unf["mrr"] += mrr_unf
            acc_unf["in_use"] += float(b_unf.n_in_use())
            acc_unf["full"] += int(b_unf.n_in_use() >= M_tot)

            for b_chk in (b_s1, b_s0b, b_unf):
                total_retries += int(b_chk.recall_retries)
                if b_chk.max_gap_residual_power > max_gap_p:
                    max_gap_p = float(b_chk.max_gap_residual_power)

            # 4. Query-Conditioned Decaying Hebbian Associative Matrix (receives e_query!)
            M_heb = np.zeros((d, d), dtype=np.float64)
            for ej, vj in zip(e_words, v_words):
                M_heb = rho_h * M_heb + (1.0 - rho_h) * np.outer(W_in[vj], U_out[ej])
            for j in range(lag - 1):
                w0, w1 = int(span[j]), int(span[j + 1])
                if w0 < V_in and w1 < V_in:
                    M_heb = rho_h * M_heb + (1.0 - rho_h) * np.outer(W_in[w1], U_out[w0])
            y_heb = _unit_vec(M_heb @ U_out[e_query])
            t1_h, mrr_h = _score_y(y_heb)
            acc_heb["t1"] += t1_h
            acc_heb["mrr"] += mrr_h

            # 5. Query-Conditioned 2-Scale Symbolic Bigram Cache Ceiling (unbounded dictionary!)
            bi98: dict[int, float] = {}
            tbi98 = 0.0
            bi10: dict[int, float] = {}
            tbi10 = 0.0
            ep_pairs: list[tuple[int, int]] = list(zip(e_words, v_words))
            for j in range(lag - 1):
                ep_pairs.append((int(span[j]), int(span[j + 1])))
            for u_t, v_t in ep_pairs:
                if u_t == e_query:
                    for kb in bi98:
                        bi98[kb] *= 0.98
                    tbi98 *= 0.98
                    bi98[v_t] = bi98.get(v_t, 0.0) + 1.0
                    tbi98 += 1.0
                    bi10[v_t] = bi10.get(v_t, 0.0) + 1.0
                    tbi10 += 1.0
            sc_bi = np.array([
                0.33 * (bi98.get(cw, 0.0) / max(tbi98, 1e-12)) + 0.67 * (bi10.get(cw, 0.0) / max(tbi10, 1e-12))
                for cw in cand_words
            ], dtype=np.float64)
            rk_bi = int(np.sum(sc_bi > float(sc_bi[v_idx]) + 1e-12))
            acc_bi["t1"] += 1.0 if rk_bi == 0 else 0.0
            acc_bi["mrr"] += 1.0 / float(rk_bi + 1)

        den = float(n_tr)
        rn = float(max(acc_s1["recent_n"], 1))
        per_lag[f"lag_{lag}"] = {
            "lag": int(lag),
            "n_trials": int(n_tr),
            "s1_factored_iouter_qin": {
                "top1": round(acc_s1["t1"] / den, 6),
                "mrr": round(acc_s1["mrr"] / den, 6),
                "mean_fast_in_use": round(acc_s1["fast_in_use"] / den, 3),
                "pct_fast_bank_full": round(100.0 * float(acc_s1["fast_full"]) / den, 2),
                "mean_outer_in_use": round(acc_s1["outer_in_use"] / den, 3),
                "pct_query_lit_outer_only": round(100.0 * float(acc_s1["lit_outer"]) / den, 2),
                "recent_qin_mean_cos": round(acc_s1["recent_qin_cos"] / rn, 4),
                "recent_qin_lit_fast_pct": round(100.0 * float(acc_s1["recent_lit_fast"]) / rn, 2),
            },
            "s0b_no_commit_slots": {
                "top1": round(acc_s0b["t1"] / den, 6),
                "mrr": round(acc_s0b["mrr"] / den, 6),
                "mean_in_use": round(acc_s0b["in_use"] / den, 3),
                "pct_bank_full": round(100.0 * float(acc_s0b["full"]) / den, 2),
            },
            "s1_unfactored_coupled_m24": {
                "top1": round(acc_unf["t1"] / den, 6),
                "mrr": round(acc_unf["mrr"] / den, 6),
                "mean_in_use": round(acc_unf["in_use"] / den, 3),
                "pct_bank_full": round(100.0 * float(acc_unf["full"]) / den, 2),
            },
            "query_cond_decaying_hebbian": {
                "top1": round(acc_heb["t1"] / den, 6),
                "mrr": round(acc_heb["mrr"] / den, 6),
            },
            "query_cond_bigram_cache": {
                "top1": round(acc_bi["t1"] / den, 6),
                "mrr": round(acc_bi["mrr"] / den, 6),
            },
        }

    init_zero_lit_rate = float(total_init_zero_lit) / float(max(total_init_facts, 1))
    return {
        "eval_split": "test" if is_fresh else "validation",
        "chunk_idx": int(chunk_idx),
        "n_candidate_pool": int(n_cands),
        "m_fast": int(M_fast),
        "m_outer": int(M_outer),
        "per_lag": per_lag,
        "invariants": {
            "outer_slot_filler_drift_max": float(max_outer_drift_all),
            "initial_encoding_zero_lit_rate": round(init_zero_lit_rate, 6),
            "s0b_lag128_pct_fast_bank_full": float(per_lag["lag_128"]["s0b_no_commit_slots"]["pct_bank_full"]),
            "unfactored_m24_lag128_pct_bank_full": float(per_lag["lag_128"]["s1_unfactored_coupled_m24"]["pct_bank_full"]),
            "recall_retries": int(total_retries),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S1-4 (`Probe C`): Clean Zero-Oracle Directed AB != BA & Center-Embedding Ledger
# ---------------------------------------------------------------------------
def eval_s14_probe_c_order_sensitivity(seed: int, cfg: D432Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S1-4` (`Probe C`): Permanent Zero-Oracle Role-Swap Harness (`L in {1, 2, 3, 4, 8}`,
    STRICTLY zero oracle index splits, strictly frozen real WikiText-2 `64D` unit embeddings on `S^{63}`!).

      - `s1_directed_body`: Presents causal directed token transitions `(U_out[seq[t]] -> U_out[seq[t-1]])`
        into `LivingMindS1Body` and queries main-clause `verb_0` (plus embedded `verb_lv` for `L >= 2`,
        closing `d431 m4`!) via live single-pass `C0` `query_recall()`.
      - `commuting_abelian`: Strictly commuting `SO(2)^{32}` control (`max_comm < 1e-12`, `0.0000` joint acc).
      - `s1_symmetric_bag_body`: Identical `LivingMindS1Body` running unordered auto-associative
        `(U_out[tok], U_out[tok])` + mean readout (honestly verifying `~0.00` without `d431`'s `n_steps=40` noise!).

    Primary `S1-4` tests clean `L = 1` (`"A blamed B"` vs `"B blamed A"`) `AB != BA` order sensitivity,
    while honestly logging the `L >= 2` nested center-embedding wall (`~0.00` main-clause joint acc)
    in `stage_s1_baseline_ledger.json` for Stage `S2` (`WIRE`) to smash!
    """
    is_fresh = _validate_seed(seed)
    U_out = ear["U_out"]
    w2i = ear["w2i"]
    ent_pool = ear["probe_c_entity_pool"]
    pullback_u = ear["pullback_u_cue"]
    d = int(U_out.shape[1])
    rng = _make_rng(seed, 4, 1)

    verb_words = [w for w in ("blamed", "helped", "warned", "trusted", "followed", "supported") if w in w2i]
    rel_word = "who" if "who" in w2i else "that"
    _require(len(verb_words) >= 4 and rel_word in w2i, "Missing Probe C verb/rel words in WikiText-2 vocab")
    verb_ids = [w2i[w] for w in verb_words[:4]]
    rel_id = w2i[rel_word]

    # Strictly commuting Abelian SO(2)^{d/2} rotation operators (verified max commutator < 1e-12!)
    n_planes = d // 2
    all_op_ids = verb_ids + [rel_id]
    ab_mats: dict[int, np.ndarray] = {}
    for tid in all_op_ids:
        ang = rng.uniform(-math.pi, math.pi, size=n_planes)
        A = np.zeros((d, d), dtype=np.float64)
        for p_i in range(n_planes):
            cv, sv = math.cos(float(ang[p_i])), math.sin(float(ang[p_i]))
            A[2 * p_i, 2 * p_i] = cv
            A[2 * p_i, 2 * p_i + 1] = -sv
            A[2 * p_i + 1, 2 * p_i] = sv
            A[2 * p_i + 1, 2 * p_i + 1] = cv
        ab_mats[tid] = A

    max_comm = 0.0
    for i1 in range(len(all_op_ids)):
        for i2 in range(i1 + 1, len(all_op_ids)):
            A1, A2 = ab_mats[all_op_ids[i1]], ab_mats[all_op_ids[i2]]
            comm = float(np.linalg.norm(A1 @ A2 - A2 @ A1, ord="fro"))
            if comm > max_comm:
                max_comm = comm
    _require(max_comm < 1e-12, f"Commuting Abelian control failed commutativity: {max_comm:.3e}")

    cfg_pc = S1BodyConfig(dim=d, n_fast_registers=int(cfg.s14_body_registers), n_outer_registers=0, n_steps=90)
    total_retries = 0
    max_gap_p = 0.0

    def _run_directed_s1(tok_seq: list[int], trial_seed: int, query_verbs: list[int]) -> list[np.ndarray]:
        nonlocal total_retries, max_gap_p
        b = LivingMindS1Body(cfg_pc, seed=trial_seed, metric_pullback=pullback_u)
        for t in range(1, len(tok_seq)):
            b.present_and_learn(U_out[tok_seq[t]], U_out[tok_seq[t - 1]])
        outs = [b.query_recall(U_out[qv])["y_out"] for qv in query_verbs]
        total_retries += int(b.recall_retries)
        if b.max_gap_residual_power > max_gap_p:
            max_gap_p = float(b.max_gap_residual_power)
        return outs

    def _run_sym_bag_s1(tok_seq: list[int], trial_seed: int) -> np.ndarray:
        nonlocal total_retries, max_gap_p
        b = LivingMindS1Body(cfg_pc, seed=trial_seed, metric_pullback=pullback_u)
        for tok in tok_seq:
            b.present_and_learn(U_out[tok], U_out[tok])
        total_retries += int(b.recall_retries)
        if b.max_gap_residual_power > max_gap_p:
            max_gap_p = float(b.max_gap_residual_power)
        act = b.in_use_mask()
        if not np.any(act):
            return np.zeros(d, dtype=np.float64)
        return _unit_vec(np.mean(b.V[act], axis=0))

    def _encode_abelian(tok_seq: list[int]) -> np.ndarray:
        op_prod = np.eye(d, dtype=np.float64)
        ent_sum = np.zeros(d, dtype=np.float64)
        for tok in tok_seq:
            if tok in ab_mats:
                op_prod = ab_mats[tok] @ op_prod
            else:
                ent_sum = ent_sum + U_out[tok]
        return _unit_vec(op_prod.T @ (op_prod @ ent_sum))

    per_depth: dict[str, Any] = {}
    n_pairs = int(cfg.s14_pairs_per_depth)
    for depth in cfg.s14_depths:
        L = int(depth)
        n_ents = 2 * L
        dir_joint = dir_role = 0
        emb_joint = emb_total = 0
        bag_joint = bag_role = 0
        ab_joint = ab_role = 0
        tot_single = 0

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
            # Query main-clause verb_0 plus first embedded verb (when L >= 2, closing d431 m4!)
            q_verbs = [verb_ids[0]] + ([verb_ids[1]] if L >= 2 else [])

            pair_seed = seed * 10000 + L * 500 + pi
            outs_1 = _run_directed_s1(seq_1, pair_seed, q_verbs)
            outs_2 = _run_directed_s1(seq_2, pair_seed, q_verbs)
            p1 = int(np.argmax(cand_U @ outs_1[0]))
            p2 = int(np.argmax(cand_U @ outs_2[0]))
            ok1, ok2 = (p1 == 0), (p2 == 1)
            dir_role += int(ok1) + int(ok2)
            if ok1 and ok2:
                dir_joint += 1

            if L >= 2:
                pe1 = int(np.argmax(cand_U @ outs_1[1]))
                pe2 = int(np.argmax(cand_U @ outs_2[1]))
                if pe1 == 2 and pe2 == 3:
                    emb_joint += 1
                emb_total += 1

            hb1 = _run_sym_bag_s1(seq_1, pair_seed)
            hb2 = _run_sym_bag_s1(seq_2, pair_seed)
            pb1 = int(np.argmax(cand_U @ hb1))
            pb2 = int(np.argmax(cand_U @ hb2))
            okb1, okb2 = (pb1 == 0), (pb2 == 1)
            bag_role += int(okb1) + int(okb2)
            if okb1 and okb2:
                bag_joint += 1

            ha1 = _encode_abelian(seq_1)
            ha2 = _encode_abelian(seq_2)
            pa1 = int(np.argmax(cand_U @ ha1))
            pa2 = int(np.argmax(cand_U @ ha2))
            oka1, oka2 = (pa1 == 0), (pa2 == 1)
            ab_role += int(oka1) + int(oka2)
            if oka1 and oka2:
                ab_joint += 1
            tot_single += 2

        per_depth[f"L_{L}"] = {
            "depth": int(L),
            "n_minimal_pairs": int(n_pairs),
            "s1_directed_body": {
                "minimal_pair_joint_acc": round(float(dir_joint) / float(n_pairs), 6),
                "single_query_role_acc": round(float(dir_role) / float(tot_single), 6),
                "embedded_clause_lv1_joint_acc": round(float(emb_joint) / float(emb_total), 6) if emb_total > 0 else None,
            },
            "s1_symmetric_bag_body": {
                "minimal_pair_joint_acc": round(float(bag_joint) / float(n_pairs), 6),
                "single_query_role_acc": round(float(bag_role) / float(tot_single), 6),
            },
            "commuting_abelian": {
                "minimal_pair_joint_acc": round(float(ab_joint) / float(n_pairs), 6),
                "single_query_role_acc": round(float(ab_role) / float(tot_single), 6),
            },
        }

    return {
        "eval_split": "test" if is_fresh else "validation",
        "zero_oracle_index_splits": True,
        "abelian_max_commutator_fro": float(f"{max_comm:.3e}"),
        "per_depth": per_depth,
        "invariants": {
            "recall_retries": int(total_retries),
            "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
        },
    }


# ---------------------------------------------------------------------------
# Rung S1-5 (`Probe D`): De-Bundled Live S1 Oscillator Lift Over NoOsc on WT-2
# ---------------------------------------------------------------------------
def _stream_live_s1_oscillator_episode_readouts(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_in: np.ndarray,
    *,
    pullback_u: Any,
    seed: int,
    n_fast: int,
    n_outer: int,
    rare_commit_rank: int,
    n_steps: int,
    gap_steps: int,
    V_in: int,
) -> tuple[np.ndarray, dict[str, Any]]:
    """
    Strictly causal article-scoped live `LivingMindS1Body` online episode memory for `Probe D`.
    Uses Stage `S0B` symmetric pullback `W = G^{-1/2}` + Stage `S1` `I_outer (+) Q_in` commit slots
    driven by strictly causal train-only word-rarity salience (`wc >= rare_commit_rank` commits to
    `I_outer`, protecting rare entity transitions from common-word churn in `Q_in`!).
    """
    d = int(U_out.shape[1])
    cfg_ep = S1BodyConfig(
        dim=d,
        n_fast_registers=int(n_fast),
        n_outer_registers=int(n_outer),
        n_steps=int(n_steps),
        gap_steps=int(gap_steps),
    )
    out_chunks: list[np.ndarray] = []
    n_queries = 0
    n_lit_hits = 0
    n_lit_outer_hits = 0
    n_lit_fast_hits = 0
    n_writes_fast = 0
    n_writes_outer = 0
    n_single_lit = 0
    n_multi_lit = 0
    n_dec_total = 0
    total_retries = 0
    max_gap_p = 0.0

    for a_idx, art in enumerate(articles):
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        y_art = np.zeros((L - 1, d), dtype=np.float64)
        body = LivingMindS1Body(cfg_ep, seed=seed * 1000 + a_idx + 1, metric_pullback=pullback_u)
        rng_q = _make_rng(seed, 5, a_idx + 100)

        for t in range(L - 1):
            wc = al[t]
            wn = al[t + 1]
            # Query unified I_outer (+) Q_in oscillator bank strictly BEFORE observing wn!
            if 100 <= wc < V_in and body.n_in_use() > 0:
                rec = body.query_recall(U_out[wc], n_steps=int(n_steps), rng_use=rng_q, familiarity_gate=True)
                n_queries += 1
                if rec["n_lit"] > 0:
                    y_art[t] = rec["y_out"]
                    n_lit_hits += 1
                    if rec["n_lit_outer"] > 0:
                        n_lit_outer_hits += 1
                    if rec["n_lit_fast"] > 0:
                        n_lit_fast_hits += 1
            # Strictly causal update AFTER scoring position t
            if 100 <= wc < V_in and 100 <= wn < V_in:
                cb = 1.0 if wc >= int(rare_commit_rank) else 0.0
                body.present_and_learn(U_out[wc], W_in[wn], commit_broadcast=cb, n_steps=int(n_steps))
                if cb > 0.5:
                    n_writes_outer += 1
                else:
                    n_writes_fast += 1

        st = body.audit_stats()
        n_dec_total += int(st["decision_races"])
        n_single_lit += int(round(float(st["pct_single_lit_races"]) * int(st["decision_races"])))
        n_multi_lit += int(round(float(st["pct_multi_lit_races"]) * int(st["decision_races"])))
        total_retries += int(st["recall_retries"])
        if body.max_gap_residual_power > max_gap_p:
            max_gap_p = float(body.max_gap_residual_power)
        out_chunks.append(y_art)

    y_all = np.vstack(out_chunks) if out_chunks else np.zeros((0, d), dtype=np.float64)
    return y_all, {
        "n_episode_queries": int(n_queries),
        "n_episode_lit_hits": int(n_lit_hits),
        "n_episode_lit_outer_hits": int(n_lit_outer_hits),
        "n_episode_lit_fast_hits": int(n_lit_fast_hits),
        "episode_hit_rate": round(float(n_lit_hits) / float(max(n_queries, 1)), 6),
        "n_episode_writes_fast": int(n_writes_fast),
        "n_episode_writes_outer": int(n_writes_outer),
        "n_episode_writes_total": int(n_writes_fast + n_writes_outer),
        "pct_single_lit_decisions": round(float(n_single_lit) / float(max(n_dec_total, 1)), 6),
        "pct_multi_lit_decisions": round(float(n_multi_lit) / float(max(n_dec_total, 1)), 6),
        "recall_retries": int(total_retries),
        "max_gap_residual_power": float(f"{max_gap_p:.6e}"),
    }


def _stream_legacy_s0_oscillator_episode_readouts(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_in: np.ndarray,
    *,
    seed: int,
    n_registers: int,
    n_steps: int,
    V_in: int,
) -> tuple[np.ndarray, dict[str, Any]]:
    """Exact unmodified `d431` Stage S0 asymmetric-CC live oscillator episode stream for head-to-head `D10`."""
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
    return y_all, {
        "n_episode_queries": int(n_queries),
        "n_episode_lit_hits": int(n_lit_hits),
        "episode_hit_rate": round(float(n_lit_hits) / float(max(n_queries, 1)), 6),
        "n_episode_writes": int(n_writes),
    }


def eval_s15_probe_d_debundled_lm(seed: int, cfg: D432Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S1-5` (`Probe D`): Full-vocabulary (`V = 38,430`) WikiText-2 (`20` disjoint chunks;
    6th sequential confirmatory look on WT-2 `test`!).

    HONEST DE-BUNDLED PRIMARY CONTRAST (`d431 M1` fix):
      Isolates `s1_live_osc_mix` DIRECTLY against `no_osc_frozen_zero_nn_mix` (exact live oscillator
      contribution, ZERO credit borrowed from frozen `zero_nn`!), AND head-to-head against
      `s0_asym_cc_live_osc_mix` (`D10`), with full transparent 6-stratum breakdown!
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

    # Live Stage S1 (symmetric W + I_outer (+) Q_in commit slots) vs Stage S0 (asymmetric CC)
    y_osc_s1, osc_s1_meta = _stream_live_s1_oscillator_episode_readouts(
        eval_arts, U_out, W_in,
        pullback_u=ear["pullback_u_cue"],
        seed=seed,
        n_fast=cfg.s15_osc_fast_registers,
        n_outer=cfg.s15_osc_outer_registers,
        rare_commit_rank=cfg.s15_osc_rare_commit_rank,
        n_steps=cfg.s15_osc_steps,
        gap_steps=cfg.s15_osc_gap_steps,
        V_in=V_in,
    )
    y_osc_s0, osc_s0_meta = _stream_legacy_s0_oscillator_episode_readouts(
        eval_arts, U_out, W_in,
        seed=seed,
        n_registers=cfg.s15_s0_osc_registers,
        n_steps=cfg.s15_s0_osc_steps,
        V_in=V_in,
    )
    _require(y_osc_s1.shape[0] == n_eval and y_osc_s0.shape[0] == n_eval, "Oscillator stream length mismatch!")

    sl_k = np.minimum(ev_wc, K_op)
    Q_loc = row_l2_normalize(
        float(cfg.s15_alpha_u) * ev_uc + float(cfg.s15_alpha_c) * np.einsum("ni,nij->nj", ev_cc, R_flat[sl_k])
    )

    arm_names = (
        "mkn3_unigram_cache",
        "no_osc_frozen_zero_nn_mix",
        "s0_asym_cc_live_osc_mix",
        "s1_live_osc_mix",
        "val_2scale_unicache",
        "s1_live_osc_2scale_mix",
        "val_uni_plus_bicache_ref",
        "s1_live_osc_uni_plus_bicache_mix",
    )
    strata = ("all", "repeat_c_gt_0", "novel_c_eq_0", "novel_in_vocab_content", "in_vocab", "unk_target")
    acc = {nm: {st: {"n": 0, "nll": 0.0, "t1": 0, "t5": 0, "mrr": 0.0} for st in strata} for nm in arm_names}

    lam_c = float(cfg.s15_cache_lam)
    lam_g = float(cfg.s15_geom_mix_lam)
    b_sem = float(cfg.s15_geom_beta_sem)
    b_loc = float(cfg.s15_geom_beta_loc)
    b_osc = float(cfg.s15_geom_beta_osc)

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
        dot_osc_s1 = y_osc_s1[s0:s1] @ W_in.T
        dot_osc_s0 = y_osc_s0[s0:s1] @ W_in.T

        P_geom_no_osc, eg0 = _softmax_checked(base_logits)
        P_geom_s0, eg_s0 = _softmax_checked(base_logits + b_osc * dot_osc_s0)
        P_geom_s1, eg_s1 = _softmax_checked(base_logits + b_osc * dot_osc_s1)
        max_prob_err = max(max_prob_err, eg0, eg_s0, eg_s1)

        for nm_m, P_g in (
            ("no_osc_frozen_zero_nn_mix", P_geom_no_osc),
            ("s0_asym_cc_live_osc_mix", P_geom_s0),
            ("s1_live_osc_mix", P_geom_s1),
        ):
            np.multiply(P3, 1.0 - lam_c - lam_g, out=Pw)
            Pw += lam_g * P_g
            for j in range(B):
                ic, pc = cache_995[s0 + j]
                Pw[j, ic] += lam_c * pc
            max_prob_err = max(max_prob_err, _accum(nm_m, Pw, tb, masks))

        np.multiply(P3, 0.76 - lam_g, out=Pw)
        Pw += lam_g * P_geom_s1
        for j in range(B):
            i1, p1 = cache_980[s0 + j]
            i2, p2 = cache_100[s0 + j]
            Pw[j, i1] += 0.08 * p1
            Pw[j, i2] += 0.16 * p2
        max_prob_err = max(max_prob_err, _accum("s1_live_osc_2scale_mix", Pw, tb, masks))

        for j in range(B):
            ic, pc = cache_995[s0 + j]
            br = bi_rows[s0 + j]
            if br is not None:
                ib, pb = br
                np.multiply(P3[j], 0.65 - lam_g, out=Pw[j])
                Pw[j] += lam_g * P_geom_s1[j]
                Pw[j, ic] += 0.15 * pc
                Pw[j, ib] += 0.20 * pb
            else:
                np.multiply(P3[j], 0.85 - lam_g, out=Pw[j])
                Pw[j] += lam_g * P_geom_s1[j]
                Pw[j, ic] += 0.15 * pc
        max_prob_err = max(max_prob_err, _accum("s1_live_osc_uni_plus_bicache_mix", Pw, tb, masks))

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
        "live_s1_oscillator_stats": osc_s1_meta,
        "live_s0_oscillator_stats": osc_s0_meta,
        "arms": out_arms,
        "invariants": {
            "max_prob_norm_err": float(f"{max_prob_err:.3e}"),
            "r_flat_orth_err": float(f"{ear['r_flat_orth_err']:.3e}"),
            "zero_gibbs_tilting": True,
            "recall_retries": int(osc_s1_meta["recall_retries"]),
            "max_gap_residual_power": float(osc_s1_meta["max_gap_residual_power"]),
        },
    }


# ---------------------------------------------------------------------------
# Rung S1-6 (`Probe E` Detached Non-Linguistic + Core BODY 45-deg Stress)
# ---------------------------------------------------------------------------
def eval_s16_probe_e_detached_only(seed: int, cfg: D432Config) -> dict[str, Any]:
    """
    Strictly language-free `Probe E` detached core evaluator (`_FROZEN_EAR_MOUTH_CACHE == {}`
    verifiable in an isolated subprocess!). Runs `LivingMindS1Body` on synthetic non-linguistic
    clustered `S^{63}` trajectories (`Set A -> R3 kill-restart + 1-bit tamper check -> Set B`).
    """
    _validate_seed(seed)
    rng = _make_rng(seed, 6, 1)
    D = 64
    n_cl = int(cfg.s16_n_clusters)
    n_per = int(cfg.s16_concepts_per_cluster)
    n_tot = n_cl * n_per

    centers_x = row_l2_normalize(rng.standard_normal((n_cl, D)))
    centers_y = row_l2_normalize(rng.standard_normal((n_cl, D)))
    X = np.empty((n_tot, D), dtype=np.float64)
    Y = np.empty((n_tot, D), dtype=np.float64)
    k = 0
    for c in range(n_cl):
        for _ in range(n_per):
            X[k] = _add_sphere_noise(centers_x[c], cfg.s16_cluster_spread, rng)
            Y[k] = _add_sphere_noise(centers_y[c], cfg.s16_cluster_spread, rng)
            k += 1

    idx_a = np.arange(0, n_tot, 2, dtype=np.int64)
    idx_b = np.arange(1, n_tot, 2, dtype=np.int64)

    cfg_det = S1BodyConfig(dim=D, n_fast_registers=cfg.s16_detached_registers, n_outer_registers=0)
    cfg_noinh = S1BodyConfig(dim=D, n_fast_registers=cfg.s16_detached_registers, n_outer_registers=0, gamma_inh=0.0)

    b_det = LivingMindS1Body(cfg_det, seed=seed * 10 + 6)
    b_noinh = LivingMindS1Body(cfg_noinh, seed=seed * 10 + 6)

    rng_a = _make_rng(seed, 6, 2)
    for _ in range(int(cfg.s16_train_epochs)):
        for idx in rng_a.permutation(idx_a).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    # R3 zero-pickle byte kill-and-restart + 1-bit SHA-256 tamper rejection!
    raw_bytes = b_det.to_bytes()
    b_reborn = LivingMindS1Body.from_bytes(raw_bytes)
    r3_diff = b_det.max_abs_state_diff(b_reborn)
    _require(r3_diff == 0.0, f"Detached core R3 diff nonzero: {r3_diff}")

    tampered = bytearray(raw_bytes)
    tampered[len(tampered) // 2] ^= 0x01
    tamper_rejected = False
    try:
        LivingMindS1Body.from_bytes(bytes(tampered))
    except ValueError:
        tamper_rejected = True
    _require(tamper_rejected, "Detached core R3 1-bit tamper was NOT rejected!")
    b_det = b_reborn

    rng_b = _make_rng(seed, 6, 3)
    for _ in range(int(cfg.s16_train_epochs)):
        for idx in rng_b.permutation(idx_b).tolist():
            b_det.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_det = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s16_detached_probe_noise,
        trials_per_pair=cfg.s16_probe_trials_per_pair, rng=_make_rng(seed, 6, 4),
    )
    res_det_a = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s16_detached_probe_noise,
        trials_per_pair=cfg.s16_probe_trials_per_pair, rng=_make_rng(seed, 6, 5),
        subset_indices=idx_a,
    )
    res_det_b = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s16_detached_probe_noise,
        trials_per_pair=cfg.s16_probe_trials_per_pair, rng=_make_rng(seed, 6, 6),
        subset_indices=idx_b,
    )
    res_noinh = _eval_body_concept_recall(
        b_noinh, X, Y, probe_noise=cfg.s16_detached_probe_noise,
        trials_per_pair=cfg.s16_probe_trials_per_pair, rng=_make_rng(seed, 6, 4),
    )
    shuf_perm = _make_rng(seed, 6, 7).permutation(n_tot)
    res_shuf = _eval_body_concept_recall(
        b_det, X, Y, probe_noise=cfg.s16_detached_probe_noise,
        trials_per_pair=cfg.s16_probe_trials_per_pair, rng=_make_rng(seed, 6, 4),
        target_perm=shuf_perm,
    )

    st_det = b_det.audit_stats()
    return {
        "n_clusters": int(n_cl),
        "n_total_concepts": int(n_tot),
        "r3_detached_max_abs_diff": float(r3_diff),
        "r3_1bit_tamper_rejected": bool(tamper_rejected),
        "arms": {
            "s1_detached_body": res_det,
            "s1_detached_set_a": res_det_a,
            "s1_detached_set_b": res_det_b,
            "no_lat_inh_detached": res_noinh,
            "shuffled_detached_null": res_shuf,
        },
        "body_audit_detached": st_det,
        "bank_geom_detached": b_det.bank_geometry_stats(),
    }


def eval_s16_probe_e_and_45deg_stress(seed: int, cfg: D432Config, ear: dict[str, Any]) -> dict[str, Any]:
    """
    Rung `S1-6`: Combines strictly detached `Probe E` (`eval_s16_probe_e_detached_only`) AND
    Core BODY `45 deg` extreme noise stress (`sigma = 1.00`, expected `cos = 0.7071`) proving
    single-pass LEDGER-closed `LivingMindS1Body` holds under extreme noise with `0` retries!
    """
    det = eval_s16_probe_e_detached_only(seed, cfg)

    is_fresh = _validate_seed(seed)
    slot_idx = FRESH_SEEDS.index(seed) if is_fresh else DEV_SEEDS.index(seed)
    pool = ear["content_pairs"]
    n_p = int(cfg.s16_core_n_pairs)
    n_needed = (len(FRESH_SEEDS) if is_fresh else len(DEV_SEEDS)) * n_p
    _require(len(pool) >= n_needed, f"Too few content pairs ({len(pool)}) for {n_needed}")
    perm = np.random.default_rng(int(cfg.s16_core_partition_seed) + (1 if is_fresh else 0)).permutation(len(pool))
    pairs = [pool[int(i)] for i in perm[slot_idx * n_p : (slot_idx + 1) * n_p]]

    U_out = ear["U_out"]
    W_in = ear["W_in"]
    X = row_l2_normalize(np.array([U_out[w1] for w1, _ in pairs], dtype=np.float64))
    Y = row_l2_normalize(np.array([W_in[w2] for _, w2 in pairs], dtype=np.float64))
    pullback_u = ear["pullback_u_cue"]

    cfg_core = S1BodyConfig(dim=X.shape[1], n_fast_registers=cfg.s16_core_registers, n_outer_registers=0)
    cfg_noinh = S1BodyConfig(dim=X.shape[1], n_fast_registers=cfg.s16_core_registers, n_outer_registers=0, gamma_inh=0.0)
    b_core = LivingMindS1Body(cfg_core, seed=seed * 10 + 7, metric_pullback=pullback_u)
    b_noinh = LivingMindS1Body(cfg_noinh, seed=seed * 10 + 7, metric_pullback=pullback_u)

    rng_ord = _make_rng(seed, 6, 40)
    for _ in range(int(cfg.s16_train_epochs)):
        for idx in rng_ord.permutation(n_p).tolist():
            b_core.present_and_learn(X[idx], Y[idx])
            b_noinh.present_and_learn(X[idx], Y[idx])

    res_core_45 = _eval_body_concept_recall(
        b_core, X, Y, probe_noise=cfg.s16_core_45deg_noise,
        trials_per_pair=cfg.s16_probe_trials_per_pair, rng=_make_rng(seed, 6, 41),
    )
    res_noinh_45 = _eval_body_concept_recall(
        b_noinh, X, Y, probe_noise=cfg.s16_core_45deg_noise,
        trials_per_pair=cfg.s16_probe_trials_per_pair, rng=_make_rng(seed, 6, 41),
    )
    res_oracle_45 = _eval_computed_argmax_oracle(
        X, Y, n_registers=cfg.s16_core_registers, n_epochs=cfg.s16_train_epochs,
        probe_noise=cfg.s16_core_45deg_noise, trials_per_pair=cfg.s16_probe_trials_per_pair,
        seed=seed, rng_eval=_make_rng(seed, 6, 41), pullback=pullback_u,
    )

    st_core = b_core.audit_stats()
    return {
        "detached": det,
        "core_45deg": {
            "n_concept_pairs": int(n_p),
            "pair_word_ids": [[int(a), int(b)] for a, b in pairs],
            "sigma_sphere": float(cfg.s16_core_45deg_noise),
            "arms": {
                "s1_core_body_45deg": res_core_45,
                "no_lat_inh_45deg": res_noinh_45,
                "computed_argmax_oracle_45deg": res_oracle_45,
            },
            "signed_gap_vs_oracle_top1": round(float(res_core_45["top1"]) - float(res_oracle_45["top1"]), 6),
            "body_audit_core": st_core,
        },
        "invariants": {
            "r3_detached_max_abs_diff": float(det["r3_detached_max_abs_diff"]),
            "r3_1bit_tamper_rejected": bool(det["r3_1bit_tamper_rejected"]),
            "recall_retries": int(det["body_audit_detached"]["recall_retries"]) + int(st_core["recall_retries"]),
            "max_gap_residual_power": max(
                float(det["body_audit_detached"]["max_gap_residual_power"]),
                float(st_core["max_gap_residual_power"]),
            ),
        },
    }


# ---------------------------------------------------------------------------
# Unified Single-Seed Evaluator (`S1-1 .. S1-6`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D432Config,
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

    s11 = eval_s11_probe_a_live_c0_oov(seed, cfg, ear)
    s12 = eval_s12_tight_m64_hub_stress(seed, cfg, ear)
    s13 = eval_s13_probe_b_commit_slots(seed, cfg, ear)
    s14 = eval_s14_probe_c_order_sensitivity(seed, cfg, ear)
    s15 = eval_s15_probe_d_debundled_lm(seed, cfg, ear)
    s16 = eval_s16_probe_e_and_45deg_stress(seed, cfg, ear)

    # 6 Pre-Registered Primary Contrasts (Holm-Bonferroni m = 6, alpha = 0.05)
    contrasts = {
        "S1_1_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_Full38494_MouthMRR": round(
            float(s11["arms"]["s1_sym_metric_live_c0"]["full38494_mouth"]["mrr"])
            - float(s11["arms"]["s0_asym_cc_live_c0"]["full38494_mouth"]["mrr"]), 6
        ),
        "S1_2_TightM64_HubStress_SymMetric_vs_S0AsymCC_AllTop1": round(
            float(s12["arms"]["s1_sym_metric"]["all"]["top1"])
            - float(s12["arms"]["s0_asym_cc"]["all"]["top1"]), 6
        ),
        "S1_3_ProbeB_Lag128_FactoredCommitSlots_vs_S0BNoCommitSlots_Top1": round(
            float(s13["per_lag"]["lag_128"]["s1_factored_iouter_qin"]["top1"])
            - float(s13["per_lag"]["lag_128"]["s0b_no_commit_slots"]["top1"]), 6
        ),
        "S1_4_ProbeC_L1_DirectedS1Body_vs_CommutingAbelian_JointAcc": round(
            float(s14["per_depth"]["L_1"]["s1_directed_body"]["minimal_pair_joint_acc"])
            - float(s14["per_depth"]["L_1"]["commuting_abelian"]["minimal_pair_joint_acc"]), 6
        ),
        "S1_5_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_AllNLL": round(
            float(s15["arms"]["no_osc_frozen_zero_nn_mix"]["all"]["nll"])
            - float(s15["arms"]["s1_live_osc_mix"]["all"]["nll"]), 6
        ),
        "S1_6_ProbeE_DetachedS1Body_vs_NoLatInh_Top1": round(
            float(s16["detached"]["arms"]["s1_detached_body"]["top1"])
            - float(s16["detached"]["arms"]["no_lat_inh_detached"]["top1"]), 6
        ),
    }

    # 12 Pre-Registered Secondary Contrasts (Directional BH-FDR q = 0.05)
    secondary_contrasts = {
        "D1_S11_ProbeA_LiveC0_SymMetric_vs_Unwhitened_Full38494_MouthMRR": round(
            float(s11["arms"]["s1_sym_metric_live_c0"]["full38494_mouth"]["mrr"])
            - float(s11["arms"]["s1_unwhitened_live_c0"]["full38494_mouth"]["mrr"]), 6
        ),
        "D2_S11_ProbeA_LiveC0_SymMetric_vs_Unwhitened_OOV64_Top1": round(
            float(s11["arms"]["s1_sym_metric_live_c0"]["oov64"]["top1"])
            - float(s11["arms"]["s1_unwhitened_live_c0"]["oov64"]["top1"]), 6
        ),
        "D3_S11_ProbeA_LiveC0_SymMetric_vs_S0AsymCC_StrictAnchors_MRR": round(
            float(s11["arms"]["s1_sym_metric_live_c0"]["strict_vs_anchors"]["mrr"])
            - float(s11["arms"]["s0_asym_cc_live_c0"]["strict_vs_anchors"]["mrr"]), 6
        ),
        "D4_S12_TightM64_HubStress_SymMetric_vs_S0AsymCC_RareTop1": round(
            float(s12["arms"]["s1_sym_metric"]["rare_subset"]["top1"])
            - float(s12["arms"]["s0_asym_cc"]["rare_subset"]["top1"]), 6
        ),
        "D5_S12_TightM64_HubStress_SymMetric_vs_Unwhitened_AllTop1": round(
            float(s12["arms"]["s1_sym_metric"]["all"]["top1"])
            - float(s12["arms"]["s1_unwhitened_nocc"]["all"]["top1"]), 6
        ),
        "D6_S13_ProbeB_Lag128_FactoredCommitSlots_vs_ParamMatchedUnfactoredM24_Top1": round(
            float(s13["per_lag"]["lag_128"]["s1_factored_iouter_qin"]["top1"])
            - float(s13["per_lag"]["lag_128"]["s1_unfactored_coupled_m24"]["top1"]), 6
        ),
        "D7_S13_ProbeB_Lag64_FactoredCommitSlots_vs_ParamMatchedUnfactoredM24_Top1": round(
            float(s13["per_lag"]["lag_64"]["s1_factored_iouter_qin"]["top1"])
            - float(s13["per_lag"]["lag_64"]["s1_unfactored_coupled_m24"]["top1"]), 6
        ),
        "D8_S13_ProbeB_Lag128_FactoredCommitSlots_vs_QueryCondHebbian_Top1": round(
            float(s13["per_lag"]["lag_128"]["s1_factored_iouter_qin"]["top1"])
            - float(s13["per_lag"]["lag_128"]["query_cond_decaying_hebbian"]["top1"]), 6
        ),
        "D9_S14_ProbeC_L1_DirectedS1Body_vs_SymmetricBagBody_JointAcc": round(
            float(s14["per_depth"]["L_1"]["s1_directed_body"]["minimal_pair_joint_acc"])
            - float(s14["per_depth"]["L_1"]["s1_symmetric_bag_body"]["minimal_pair_joint_acc"]), 6
        ),
        "D10_S15_ProbeD_LiveS1Osc_vs_LiveS0AsymCCOsc_AllNLL": round(
            float(s15["arms"]["s0_asym_cc_live_osc_mix"]["all"]["nll"])
            - float(s15["arms"]["s1_live_osc_mix"]["all"]["nll"]), 6
        ),
        "D11_S15_ProbeD_LiveS1Osc_vs_NoOscFrozenZeroNN_InVocabNLL": round(
            float(s15["arms"]["no_osc_frozen_zero_nn_mix"]["in_vocab"]["nll"])
            - float(s15["arms"]["s1_live_osc_mix"]["in_vocab"]["nll"]), 6
        ),
        "D12_S16_CoreBody45degNoise_S1Body_vs_NoLatInh_Top1": round(
            float(s16["core_45deg"]["arms"]["s1_core_body_45deg"]["top1"])
            - float(s16["core_45deg"]["arms"]["no_lat_inh_45deg"]["top1"]), 6
        ),
    }

    total_retries_seed = (
        int(s11["invariants"]["recall_retries"])
        + int(s12["invariants"]["recall_retries"])
        + int(s13["invariants"]["recall_retries"])
        + int(s14["invariants"]["recall_retries"])
        + int(s15["invariants"]["recall_retries"])
        + int(s16["invariants"]["recall_retries"])
    )
    max_gap_p_seed = max(
        float(s11["invariants"]["max_gap_residual_power"]),
        float(s12["invariants"]["max_gap_residual_power"]),
        float(s13["invariants"]["max_gap_residual_power"]),
        float(s14["invariants"]["max_gap_residual_power"]),
        float(s15["invariants"]["max_gap_residual_power"]),
        float(s16["invariants"]["max_gap_residual_power"]),
    )
    r3_max_seed = max(
        float(s11["invariants"]["r3_oov_kill_restart_diff"]),
        float(s16["invariants"]["r3_detached_max_abs_diff"]),
    )

    invariants = {
        "vocab_size_total": int(ear["vocab_size_total"]),
        "atlas_coherence_capital_monotone": bool(ear["bath"].monotone_legal),
        "recall_retries_total": int(total_retries_seed),
        "decoupled_gap_max_residual_power": float(f"{max_gap_p_seed:.6e}"),
        "r3_byte_kill_restart_max_diff": float(r3_max_seed),
        "r3_1bit_tamper_rejected": bool(s16["invariants"]["r3_1bit_tamper_rejected"]),
        "probe_a_non_bypass_k_mutation_mrr_diff": float(s11["invariants"]["non_bypass_k_mutation_mrr_diff"]),
        "probe_a_live_c0_vs_oracle_abs_diff": float(s11["invariants"]["live_c0_vs_direct_oracle_abs_diff"]),
        "probe_a_sym_mean_cos_K_V": float(s11["invariants"]["s1_sym_mean_cos_K_V"]),
        "probe_a_anchor_drift_exact": float(s11["invariants"]["anchor_drift_exact"]),
        "sym_metric_w_inv_sqrt_identity_err": float(s11["invariants"]["w_inv_sqrt_identity_err"]),
        "probe_b_outer_slot_filler_drift_max": float(s13["invariants"]["outer_slot_filler_drift_max"]),
        "probe_b_initial_encoding_zero_lit_rate": float(s13["invariants"]["initial_encoding_zero_lit_rate"]),
        "probe_b_s0b_lag128_pct_fast_bank_full": float(s13["invariants"]["s0b_lag128_pct_fast_bank_full"]),
        "probe_c_abelian_max_commutator": float(s14["abelian_max_commutator_fro"]),
        "probe_d_max_prob_norm_err": float(s15["invariants"]["max_prob_norm_err"]),
        "probe_d_r_flat_orth_err": float(s15["invariants"]["r_flat_orth_err"]),
    }

    return {
        "seed": int(seed),
        "runtime_metrics": {
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "ear_atlas_build_s": float(ear["atlas_build_s"]),
            "s11_median_insert_ms": float(s11["runtime_metrics"]["s1_sym_median_insert_ms"]),
        },
        "invariants": invariants,
        "body_unit_invariants": verify_all_stage_s1_body_invariants() if run_unit_checks else None,
        "S1_1_ProbeA": s11,
        "S1_2_TightM64": s12,
        "S1_3_ProbeB": s13,
        "S1_4_ProbeC": s14,
        "S1_5_ProbeD": s15,
        "S1_6_ProbeE_45deg": s16,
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

    rng_b = np.random.default_rng(20261202)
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
    "D432Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "STUDENT_T_975_BY_DF",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "eval_s11_probe_a_live_c0_oov",
    "eval_s12_tight_m64_hub_stress",
    "eval_s13_probe_b_commit_slots",
    "eval_s14_probe_c_order_sensitivity",
    "eval_s15_probe_d_debundled_lm",
    "eval_s16_probe_e_and_45deg_stress",
    "eval_s16_probe_e_detached_only",
    "evaluate_single_seed",
    "exact_sign_flip_perm_p",
    "exact_student_t_975",
    "exact_wilcoxon_signed_rank_detail",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

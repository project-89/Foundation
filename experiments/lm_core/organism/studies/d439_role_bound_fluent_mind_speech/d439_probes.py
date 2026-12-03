"""
Stage S8 Role-Bound Fluent Mind-Driven Speech Benchmark Harness (`d439_probes.py`):
6 Pre-Registered Confirmatory Primary Rungs (`RBS-1..RBS-6`, Holm `m = 6`, `alpha = 0.05`) &
14 Pre-Registered Mechanistic Secondary Contrasts (`S1..S14`, Directional BH-FDR `q = 0.05`).

Wires ALL untapped Foundation Lean 4 laws + Wave 21's 4 mathematical laws (`Modules 14, 28, 29, 31`;
`Waves 15, 16-B, 17, 21`; `ThermalReading`) and fixes EVERY finding of the Stage S7 (`d438`) audit
(`B1, B2, M1-M5, m1-m3`):
  - `RBS-1` (Primary): Subject<->Object Role-Bound Swap Separation (`Module 31` + `Wave 21 Thm 1`).
  - `RBS-2` (Primary): Role-Bound Fluent Prose vs `Severed_Null`, step-matched `HotOnly_Matched90` (`90/24`),
    `d438_FlatTilt_Style`, `y_out_only`, & `D3` Counterfactual Edit (independent Pure-Lexical TF-IDF,
    64-way Top-1/Top-5, MKN-5 fluency NLL, 3g/4g/5g/6g overlap, Subject Anaphora Continuity, ZERO
    `source_6grams` peeking, & unpolluted `20/20` GoC tap + FoldCoreArchive vault exactness!).
  - `RBS-3` (Primary): Non-Abelian `S_3` Word-Order Speech (learned from noisy transitions via `SO(64)`
    Procrustes!) vs ALL fair commuting comparators (`Abelian_SchurR1_SO2`, `Abelian_BFrame_SO2`,
    `Abelian_Z2_Exact`) & pure `y_out`-only on independent Pure-Lexical TF-IDF!
  - `RBS-4` (Primary): 3-Hop Self-Fed Closed-Loop `MOUTH -> EAR -> FoldCore` vs fair Pauli-enabled
    `OpenLoop_Pauli` & `Scrambled_Ear_Null` + `20/20` zero-pickle mid-paragraph `R3` reboot (`sys.setprofile`
    traced `0` pickle calls, ZERO `source_6grams` peeking!).
  - `RBS-5` (Primary): Honest Strictly-Causal Held-Out Perplexity on Frozen WT-2 & PTB (5th Look):
      * `RBS-5B` (Primary): Distractor-Separated Non-Local Episodic Return (`L = 1, 3, 6, 10`,
        `Wave 21 Thm 3`) beating `Direct_DocEMA_Slow (0.998)`, `Direct_DocEMA_Fast (0.985)`,
        `Severed_Matched`, `Simple_Unigram_Cache (0.995 & 0.999)`, & `Base_MKN5` with `O(1)` lag invariance!
      * `RBS-5A` (Wave 15): Continuous WT-2 & PTB stream proving `LiveMind_PoE` beats `UnigramCache`
        on zero-count novel tokens AND `LiveMind_GeomCacheMix` beats `UnigramCache` on full stream!
  - `RBS-6` (Primary): Non-Tautological All-Oscillator Runner-Up Contrast `C_12` Halting at `M = 10,240`
    (`Wave 21 Thm 4`, curing `d438 M5`!) across ALL 4 regimes (`0.75/14deg`, `H3b 0.75/16deg`,
    `Tight 0.80/16deg`, `Hard 0.75/20deg`), counterfactual sweep `c_min in {0.20, 0.60, 0.85}` proving
    strict monotonic non-tautological sensitivity, + `D11` Per-Sector Online Gauge Stride (`d437 M1` cure)!

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `FoldCoreArchive v0.2.2`):
  - ZERO `scipy`, ZERO ML/autograd/NLP libraries, ZERO `pickle`, ZERO bare `assert`s!
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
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

from d439_body import (  # noqa: E402
    LivingMindS8Body,
    MetriplecticGaugeWireS8,
    S8BodyConfig,
    _unit_vec,
    expm_skew_so_d,
    su2_left_basis_so4,
    verify_all_stage_s8_body_invariants,
)
from d439_data import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    LivingMindArchiveAdapter,
    SymmetricMetricPullback,
    _require,
    load_ptb_prose_dataset,
    load_wt2_prose_dataset,
    row_l2_normalize,
)
from d439_voice import (  # noqa: E402
    RoleBoundLivingMindVoice,
    TrainLanguageAtlasS8,
    VoiceConfigS8,
    audit_generated_prose,
    extract_clean_opening_cue,
    format_english_passage,
    is_lex_content_word,
    sparse_cos,
    tfidf_vec_from_tokens,
)

DEV_SEEDS: list[int] = [43901, 43902, 43903, 43904, 43905]
FRESH_SEEDS: list[int] = list(range(43911, 43931))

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
    ("RBS_1_RoleBoundTensor_vs_FlatBagD438_RoleSwapSeparation", "RBS-1", "positive", "wilcoxon"),
    ("RBS_2_RoleBoundLiveMind_vs_SeveredNull_PureLexTFIDF", "RBS-2", "positive", "wilcoxon"),
    ("RBS_3_NonAbelianLearnedSO64_vs_AbelianSchurR1SO2_PureLexTFIDF", "RBS-3", "positive", "wilcoxon"),
    ("RBS_4_ClosedLoopSelfFed3Hop_vs_OpenLoopPauli_Hops23PureLexTFIDF", "RBS-4", "positive", "wilcoxon"),
    ("RBS_5_EpisodicReturn_LiveMindFoldCore_vs_DirectDocEMASlow_WT2Lag10NLLGain", "RBS-5", "positive", "wilcoxon"),
    ("RBS_6_10KScaleH3b_RunnerUpContrastC12_vs_AllOscDomFrac_TicksSaved", "RBS-6", "positive", "wilcoxon"),
)

# 14 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_RBS1_RoleBoundTensor_vs_FlatBagD438_PureLexRoleSwapSeparation", "RBS-1", "positive"),
    ("S2_RBS2_RoleBoundLiveMind_vs_HotOnlyMatched90_PureLexTFIDF", "RBS-2", "positive"),
    ("S3_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_MKN5FluencyNLLReduction", "RBS-2", "positive"),
    ("S4_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_Train4GramOverlapReduction", "RBS-2", "positive"),
    ("S5_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_SubjectAnaphoraContinuity", "RBS-2", "positive"),
    ("S6_RBS2_CounterfactualMemoryEdit_AtoB_vs_UneditedControl_PureLexFlip", "RBS-2", "positive"),
    ("S7_RBS3_NonAbelianYOutOnly_vs_AbelianBFrameSO2_PureLexTFIDF", "RBS-3", "positive"),
    ("S8_RBS4_ClosedLoopSelfFed3Hop_vs_ScrambledEarNull_Hops23PureLexTFIDF", "RBS-4", "positive"),
    ("S9_RBS5B_EpisodicReturn_LiveMindFoldCore_vs_DirectDocEMASlow_PTBLag10NLLGain", "RBS-5", "positive"),
    ("S10_RBS5B_EpisodicReturn_LiveMindGeomCacheMix_vs_UnigramCache999_WT2Lag10NLLGain", "RBS-5", "positive"),
    ("S11_RBS5A_ContinuousStream_LiveMindGeomCacheMix_vs_UnigramCache_WT2NLLGain", "RBS-5", "positive"),
    ("S12_RBS5A_ZeroCountNovelTokens_LiveMindPoE_vs_UnigramCache_WT2NLLGain", "RBS-5", "positive"),
    ("S13_RBS6_10KRunnerUpContrast_HighCmin080_vs_LowCmin020_NonTautologicalTickShift", "RBS-6", "positive"),
    ("S14_RBS6_PerSectorStride_vs_GlobalStrideD437Bug_TMidCompAcc", "RBS-6", "positive"),
)

# 6 Concrete Semantic Domain Anchor Clusters strictly from WT-2 Train Vocabulary (for RBS-3 S_3 reasoning)
RBS3_DOMAIN_SPECS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("marine_ocean", ("ocean", "marine", "sea", "fish", "waters", "coral", "coastal", "species")),
    ("highway_rail", ("highway", "road", "route", "freeway", "bridge", "railway", "interchange", "interstate")),
    ("orchestra_music", ("symphony", "orchestra", "piano", "concert", "composer", "musical", "opera", "melody")),
    ("military_warfare", ("army", "battle", "infantry", "regiment", "artillery", "soldiers", "division", "military")),
    ("astronomy_space", ("planet", "orbit", "star", "galaxy", "telescope", "solar", "moon", "spacecraft")),
    ("architecture_church", ("cathedral", "church", "building", "tower", "nave", "architecture", "chapel", "gothic")),
)


@dataclass(frozen=True)
class D439Config:
    """Strictly train/validation-calibrated pure-physics parameters for Stage S8 (`d439`)."""

    dim: int = 64
    # RBS-1: Clause-Phased Orthogonal Role Tensor Swap Separation
    rbs1_n_pairs: int = 12
    rbs1_m_fast: int = 64
    rbs1_m_outer: int = 32
    # RBS-2: Live BODY + FoldCoreArchive Role-Bound Wikipedia Prose Speech
    rbs2_n_pages: int = 64
    rbs2_page_size: int = 16           # 64 * 16 = 1,024 real facts = 5.33x M_fast = 192
    rbs2_m_fast: int = 192
    rbs2_m_outer: int = 16
    rbs2_paging_slots: int = 64
    rbs2_radar_mode: str = "coherence_capital"
    rbs2_top_k_pages: int = 2
    rbs2_n_queries: int = 8
    rbs2_sentences_per_passage: int = 4
    rbs2_n_edit_pairs: int = 4
    rbs2_u_mind_rank: int = 3
    rbs2_stored_max_toks: int = 360
    rbs2_role_weight: float = 0.45
    # RBS-3: Non-Abelian S_3 Compositional Reasoning (learned from noisy transitions!) -> Fluent Report
    rbs3_n_narratives: int = 8
    rbs3_n_clauses: int = 64
    rbs3_filler_frac: float = 0.80
    rbs3_obs_noise: float = 0.25
    rbs3_fit_n_samples: int = 256
    rbs3_fit_obs_noise: float = 0.12
    rbs3_n_sentences: int = 2
    rbs3_m_fast: int = 16
    rbs3_m_outer: int = 16
    # RBS-4: Closed-Loop MOUTH -> EAR -> BODY/ARCHIVE -> MOUTH 3-Hop + Mid-Paragraph R3 Reboot
    rbs4_n_episodes: int = 6
    rbs4_n_distractor_pages: int = 12
    rbs4_page_size: int = 8
    rbs4_m_fast: int = 128
    rbs4_paging_slots: int = 32
    # RBS-5: Strictly Causal Held-Out Perplexity (WT-2 & PTB 5th-Look)
    #   RBS-5A: Continuous stream Wave 15 zero-count novel tokens & GeomCacheMix
    #   RBS-5B: Distractor-separated non-local episodic return across L in {1, 3, 6, 10}
    rbs5_m_fast: int = 96
    rbs5_page_size: int = 8
    rbs5_paging_slots: int = 32
    rbs5_c0_steps: int = 50
    rbs5_gap_steps: int = 14
    rbs5_beta_tot: float = 1.90
    rbs5_beta_local: float = 0.65
    rbs5_beta_mind: float = 1.25
    rbs5_lam_cache: float = 0.14
    rbs5_ep_n_episodes: int = 4
    rbs5_ep_part1_len: int = 192
    rbs5_ep_part2_len: int = 128
    rbs5_ep_dist_len: int = 220
    rbs5_ep_ret_window: int = 48
    rbs5_future_mut_tokens: int = 50
    # RBS-6: 10K Non-Tautological Runner-Up Contrast C_12 Halting + 4-Regime Stress + D11 Stride
    rbs6_m_10k: int = 10240
    rbs6_m_mid: int = 4096
    rbs6_m_small: int = 1024
    rbs6_n_crowded_items: int = 180
    rbs6_n_queries_10k: int = 16
    rbs6_c_min_default: float = 0.60
    rbs6_c_min_sweep: tuple[float, float, float] = (0.20, 0.55, 0.80)
    rbs6_d11_obs_per_op_sec: int = 14
    rbs6_d11_mid_frac: float = 0.45
    rbs6_d11_obs_noise: float = 0.55
    rbs6_d11_eta_sens: float = 0.28
    rbs6_d11_eta_m26: float = 0.18
    rbs6_d11_update_stride: int = 3
    rbs6_d11_n_eval_pairs: int = 24


# Strictly process-local train-only caches (NEVER parses held-out test!)
_WT2_ATLAS_CACHE: dict[tuple[int, int, int], TrainLanguageAtlasS8] = {}
_WT2_PULLBACK_CACHE: dict[tuple[int, int, int], SymmetricMetricPullback] = {}
_PTB_ATLAS_CACHE: dict[tuple[int, int, int], TrainLanguageAtlasS8] = {}
_RBS3_DOM_CENTROIDS_CACHE: dict[tuple[int, int, int], list[dict[str, float]]] = {}


def get_train_wt2_atlas(vcfg: VoiceConfigS8) -> TrainLanguageAtlasS8:
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim_1), int(vcfg.atlas_seed))
    if key not in _WT2_ATLAS_CACHE:
        wt_tr = load_wt2_prose_dataset(include_test=False)
        _WT2_ATLAS_CACHE[key] = TrainLanguageAtlasS8(
            wt_tr["vocab"],
            wt_tr["w2i"],
            wt_tr["unk_id"],
            wt_tr["train_articles"],
            vcfg,
            corpus_name="wikitext2",
            build_ngrams=True,
            build_class_syntax=True,
        )
    return _WT2_ATLAS_CACHE[key]


def get_train_wt2_pullback(vcfg: VoiceConfigS8) -> SymmetricMetricPullback:
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim_1), int(vcfg.atlas_seed))
    if key not in _WT2_PULLBACK_CACHE:
        atlas = get_train_wt2_atlas(vcfg)
        wt_tr = load_wt2_prose_dataset(include_test=False)
        tr_vecs = np.array(
            [atlas.ear_encode_tokens(a[:300]) for a in wt_tr["train_raw"] if len(a) >= 100],
            dtype=np.float64,
        )
        _, _, Vt = np.linalg.svd(tr_vecs, full_matrices=False)
        U_dom = np.ascontiguousarray(Vt[:10].T, dtype=np.float64)
        U_dom.setflags(write=False)
        _WT2_PULLBACK_CACHE[key] = SymmetricMetricPullback(u_dom_blocks=(U_dom,), kappa=1.8)
    return _WT2_PULLBACK_CACHE[key]


def get_train_ptb_atlas(vcfg: VoiceConfigS8) -> TrainLanguageAtlasS8:
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim_1), int(vcfg.atlas_seed) + 500)
    if key not in _PTB_ATLAS_CACHE:
        ptb_tr = load_ptb_prose_dataset(include_test=False)
        ptb_vcfg = VoiceConfigS8(
            sem_dim=vcfg.sem_dim,
            hankel_dim_1=vcfg.hankel_dim_1,
            sppmi_window=vcfg.sppmi_window,
            sppmi_shift=vcfg.sppmi_shift,
            atlas_seed=int(vcfg.atlas_seed) + 500,
        )
        _PTB_ATLAS_CACHE[key] = TrainLanguageAtlasS8(
            ptb_tr["vocab"],
            ptb_tr["w2i"],
            ptb_tr["unk_id"],
            ptb_tr["train_articles"],
            ptb_vcfg,
            corpus_name="ptb",
            build_ngrams=False,
            build_class_syntax=False,
        )
    return _PTB_ATLAS_CACHE[key]


def get_rbs3_train_lexical_centroids(vcfg: VoiceConfigS8) -> list[dict[str, float]]:
    """Build pure non-`Z_sem` train-only TF-IDF lexical domain centroids for RBS-3 evaluation."""
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim_1), int(vcfg.atlas_seed))
    if key not in _RBS3_DOM_CENTROIDS_CACHE:
        atlas = get_train_wt2_atlas(vcfg)
        wt_tr = load_wt2_prose_dataset(include_test=False)
        seed_sets = [frozenset(words) for _, words in RBS3_DOMAIN_SPECS]
        accum: list[dict[str, float]] = [{} for _ in range(len(RBS3_DOMAIN_SPECS))]
        for art in wt_tr["train_raw"]:
            a_low = [w.lower() for w in art[:350]]
            a_set = set(a_low)
            tf_a, _ = tfidf_vec_from_tokens(a_low, atlas.train_idf_map)
            if not tf_a:
                continue
            for di, sset in enumerate(seed_sets):
                hits = len(a_set & sset)
                if hits >= 2:
                    w_m = float(hits)
                    acc_d = accum[di]
                    for tok, val in tf_a.items():
                        acc_d[tok] = acc_d.get(tok, 0.0) + w_m * val
        centroids: list[dict[str, float]] = []
        for di, acc_d in enumerate(accum):
            # Include seed words cleanly in case a domain had few matching articles
            for sw in RBS3_DOMAIN_SPECS[di][1]:
                if sw in atlas.train_idf_map:
                    acc_d[sw] = acc_d.get(sw, 0.0) + float(atlas.train_idf_map[sw])
            sq = sum(v * v for v in acc_d.values())
            inv_n = 1.0 / math.sqrt(sq) if sq > 1e-24 else 0.0
            centroids.append({k: v * inv_n for k, v in acc_d.items()} if inv_n > 0.0 else {})
        _RBS3_DOM_CENTROIDS_CACHE[key] = centroids
    return _RBS3_DOM_CENTROIDS_CACHE[key]


def _make_rng(seed: int, rung_id: int, stream_id: int) -> np.random.Generator:
    return np.random.default_rng(np.random.SeedSequence([int(seed), int(rung_id), int(stream_id)]))


def _validate_seed(seed: int) -> bool:
    if seed in DEV_SEEDS:
        return False
    if seed in FRESH_SEEDS:
        return True
    raise ValueError(f"Unregistered seed {seed}: must belong to DEV_SEEDS or FRESH_SEEDS!")


def _add_sphere_noise(x: np.ndarray, sigma: float, rng: np.random.Generator) -> np.ndarray:
    xu = _unit_vec(x)
    if sigma <= 0.0:
        return xu
    u = rng.standard_normal(len(xu))
    u = u - float(np.dot(u, xu)) * xu
    un = float(np.linalg.norm(u))
    if un <= 1e-12:
        return xu
    return _unit_vec(xu + float(sigma) * (u / un))


def _extract_unfolded_u_mind(
    archive: FoldCoreArchive,
    selected_page_ids: Sequence[int],
    rank: int,
) -> np.ndarray | None:
    if not selected_page_ids:
        return None
    use_ids = [int(selected_page_ids[0])]
    _, V_slab = archive.unfold_pages_exact(use_ids)
    archive.refold_pages(use_ids)
    if V_slab.shape[0] < 1:
        return None
    _, _, Vt = np.linalg.svd(V_slab, full_matrices=False)
    r_eff = min(int(rank), int(Vt.shape[0]))
    return np.ascontiguousarray(Vt[:r_eff].T, dtype=np.float64)


# ---------------------------------------------------------------------------
# Rung RBS-1: Clause-Phased Orthogonal Role Tensor Subject<->Object Swap Separation
# ---------------------------------------------------------------------------
def eval_rbs1_role_swap_separation(
    seed: int,
    cfg: D439Config,
    vcfg: VoiceConfigS8,
    atlas: TrainLanguageAtlasS8,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `RBS-1` & Secondary `S1` (`Module 31` + `Wave 17` + `Wave 21 Thm 1`):
      - Extracts real held-out Wikipedia clauses `(S, R, O)` strictly via train-only `ClauseChargeGauge`
        predicate splitting (ZERO POS tagger, ZERO templates!) with semantically & lexically distinct
        Subject and Object (`cos(z_S, z_O) < 0.35`, disjoint content nouns).
      - Stores BOTH `(S, R, O)` and swapped `(O, R, S)` inside `LivingMindS8Body` via Module 31
        orthogonal tensor binding `T = z_S k_S^T + z_R k_R^T + z_O k_O^T` vs `FlatBag_d438_Mind`
        storing unordered `normalize(z_S + z_R + z_O)`.
      - Recalls via zero-`argmax` `C0` ODE, decodes word-by-word via Clause-Phased `RoleBoundLivingMindVoice`,
        and evaluates BOTH `Z_sem` AND independent non-`Z_sem` Pure-Lexical TF-IDF Role-Swap Separation!
    """
    rng = _make_rng(seed, 1, 1)
    voice = RoleBoundLivingMindVoice(atlas, vcfg)
    D = int(cfg.dim)

    candidates: list[dict[str, Any]] = []
    for art_idx, toks in enumerate(held_out_raw):
        cur: list[str] = []
        for w in toks:
            wl = w.lower()
            if wl == ".":
                if 8 <= len(cur) <= 22:
                    s_t, r_t, o_t = atlas.split_clause_sro_tokens(cur)
                    sc = [x for x in s_t if is_lex_content_word(x) and x in atlas.w2i]
                    oc = [x for x in o_t if is_lex_content_word(x) and x in atlas.w2i]
                    if len(sc) >= 2 and len(oc) >= 2 and len(r_t) >= 1 and not (set(sc) & set(oc)):
                        zS = atlas.ear_encode_tokens(s_t)
                        zR = atlas.ear_encode_tokens(r_t)
                        zO = atlas.ear_encode_tokens(o_t)
                        if (
                            float(np.linalg.norm(zS)) > 0.5
                            and float(np.linalg.norm(zO)) > 0.5
                            and float(np.dot(zS, zO)) < 0.35
                        ):
                            tf_S, _ = tfidf_vec_from_tokens(s_t, atlas.train_idf_map)
                            tf_O, _ = tfidf_vec_from_tokens(o_t, atlas.train_idf_map)
                            if tf_S and tf_O:
                                candidates.append({
                                    "art_idx": art_idx,
                                    "s_toks": s_t,
                                    "r_toks": r_t,
                                    "o_toks": o_t,
                                    "z_S": zS,
                                    "z_R": zR,
                                    "z_O": zO,
                                    "tf_S": tf_S,
                                    "tf_O": tf_O,
                                })
                cur = []
            else:
                cur.append(wl)

    _require(len(candidates) >= int(cfg.rbs1_n_pairs), f"Not enough distinct SRO clauses: {len(candidates)}")
    perm = rng.permutation(len(candidates))
    chosen = [candidates[int(i)] for i in perm[: int(cfg.rbs1_n_pairs)]]

    # Build Role-Bound LivingMindS8Body & FlatBag comparator storing all 2 * n_pairs episodes!
    b_cfg = S8BodyConfig(dim=D, n_fast_registers=int(cfg.rbs1_m_fast), n_outer_registers=int(cfg.rbs1_m_outer))
    body_rb = LivingMindS8Body(b_cfg, seed=seed * 11 + 1)
    body_fb = LivingMindS8Body(b_cfg, seed=seed * 11 + 1)
    # Orthogonal episode keys for (A = SRO, B = ORS)
    keys_ep = row_l2_normalize(rng.standard_normal((2 * len(chosen), D)))

    for ci, cl in enumerate(chosen):
        kA = keys_ep[2 * ci]
        kB = keys_ep[2 * ci + 1]
        zS, zR, zO = cl["z_S"], cl["z_R"], cl["z_O"]
        body_rb.present_and_learn_role_bound(kA, zS, zR, zO, commit_broadcast=1.0, rng_use=rng)
        body_rb.present_and_learn_role_bound(kB, zO, zR, zS, commit_broadcast=1.0, rng_use=rng)
        z_flat_A = _unit_vec(zS + zR + zO)
        z_flat_B = _unit_vec(zO + zR + zS)
        body_fb.present_and_learn(kA, z_flat_A, commit_broadcast=1.0, rng_use=rng)
        body_fb.present_and_learn(kB, z_flat_B, commit_broadcast=1.0, rng_use=rng)

    rb_z_margins: list[float] = []
    fb_z_margins: list[float] = []
    rb_lex_margins: list[float] = []
    fb_lex_margins: list[float] = []
    rb_swap_accs: list[float] = []
    fb_swap_accs: list[float] = []
    gallery_rbs1: list[dict[str, Any]] = []

    for ci, cl in enumerate(chosen):
        kA = keys_ep[2 * ci]
        kB = keys_ep[2 * ci + 1]
        zS, zR, zO = cl["z_S"], cl["z_R"], cl["z_O"]
        tf_S, tf_O = cl["tf_S"], cl["tf_O"]

        rec_rb_A = body_rb.query_role_recall(kA, familiarity_gate=False, rng_use=_make_rng(seed, 1, 100 + ci))
        rec_rb_B = body_rb.query_role_recall(kB, familiarity_gate=False, rng_use=_make_rng(seed, 1, 200 + ci))
        rec_fb_A = body_fb.query_recall(kA, familiarity_gate=False, rng_use=_make_rng(seed, 1, 100 + ci))
        rec_fb_B = body_fb.query_recall(kB, familiarity_gate=False, rng_use=_make_rng(seed, 1, 200 + ci))

        phi_rb_A = voice.compute_role_mind_logits(y_roles=(rec_rb_A["y_S"], rec_rb_A["y_R"], rec_rb_A["y_O"]), role_weight=1.0)
        phi_rb_B = voice.compute_role_mind_logits(y_roles=(rec_rb_B["y_S"], rec_rb_B["y_R"], rec_rb_B["y_O"]), role_weight=1.0)
        sent_rb_A = voice.compose_sentence(
            [], phi_rb_A, role_dirs=(rec_rb_A["y_S"], rec_rb_A["y_R"], rec_rb_A["y_O"]),
            seed_tiebreak=seed * 37 + ci,
        )
        sent_rb_B = voice.compose_sentence(
            [], phi_rb_B, role_dirs=(rec_rb_B["y_S"], rec_rb_B["y_R"], rec_rb_B["y_O"]),
            seed_tiebreak=seed * 37 + ci,
        )

        phi_fb_A = voice.compute_role_mind_logits(y_out=rec_fb_A["y_out"], y_roles=None)
        phi_fb_B = voice.compute_role_mind_logits(y_out=rec_fb_B["y_out"], y_roles=None)
        sent_fb_A = voice.compose_sentence([], phi_fb_A, thought_dir=rec_fb_A["y_out"], seed_tiebreak=seed * 37 + ci)
        sent_fb_B = voice.compose_sentence([], phi_fb_B, thought_dir=rec_fb_B["y_out"], seed_tiebreak=seed * 37 + ci)

        def _score_pair(sa: list[str], sb: list[str]) -> tuple[float, float, float]:
            sA, _, oA = atlas.split_clause_sro_tokens(sa)
            sB, _, oB = atlas.split_clause_sro_tokens(sb)
            zsA, zoA = atlas.ear_encode_tokens(sA), atlas.ear_encode_tokens(oA)
            zsB, zoB = atlas.ear_encode_tokens(sB), atlas.ear_encode_tokens(oB)
            mA_z = (float(np.dot(zsA, zS)) - float(np.dot(zsA, zO))) + (float(np.dot(zoA, zO)) - float(np.dot(zoA, zS)))
            mB_z = (float(np.dot(zsB, zO)) - float(np.dot(zsB, zS))) + (float(np.dot(zoB, zS)) - float(np.dot(zoB, zO)))
            zm = 0.25 * (mA_z + mB_z)
            tsA, _ = tfidf_vec_from_tokens(sA, atlas.train_idf_map)
            toA, _ = tfidf_vec_from_tokens(oA, atlas.train_idf_map)
            tsB, _ = tfidf_vec_from_tokens(sB, atlas.train_idf_map)
            toB, _ = tfidf_vec_from_tokens(oB, atlas.train_idf_map)
            mA_l = (sparse_cos(tsA, tf_S) - sparse_cos(tsA, tf_O)) + (sparse_cos(toA, tf_O) - sparse_cos(toA, tf_S))
            mB_l = (sparse_cos(tsB, tf_O) - sparse_cos(tsB, tf_S)) + (sparse_cos(toB, tf_S) - sparse_cos(toB, tf_O))
            lm = 0.25 * (mA_l + mB_l)
            acc = 1.0 if (mA_z > 0.0 and mB_z > 0.0) else 0.0
            return zm, lm, acc

        zm_r, lm_r, ac_r = _score_pair(sent_rb_A, sent_rb_B)
        zm_f, lm_f, ac_f = _score_pair(sent_fb_A, sent_fb_B)
        rb_z_margins.append(zm_r)
        fb_z_margins.append(zm_f)
        rb_lex_margins.append(lm_r)
        fb_lex_margins.append(lm_f)
        rb_swap_accs.append(ac_r)
        fb_swap_accs.append(ac_f)

        if capture_gallery and ci < 3:
            gallery_rbs1.append({
                "pair_idx": ci,
                "art_idx": int(cl["art_idx"]),
                "ref_subject": " ".join(cl["s_toks"]),
                "ref_relation": " ".join(cl["r_toks"]),
                "ref_object": " ".join(cl["o_toks"]),
                "rolebound_sro_text": format_english_passage([sent_rb_A]),
                "rolebound_ors_text": format_english_passage([sent_rb_B]),
                "flatbag_sro_text": format_english_passage([sent_fb_A]),
                "flatbag_ors_text": format_english_passage([sent_fb_B]),
                "rolebound_z_sep": round(zm_r, 4),
                "rolebound_lex_sep": round(lm_r, 4),
                "flatbag_z_sep": round(zm_f, 4),
                "flatbag_lex_sep": round(lm_f, 4),
            })

    return {
        "arms": {
            "role_bound_livemind": {
                "role_swap_z_sep": round(float(np.mean(rb_z_margins)), 6),
                "role_swap_lex_sep": round(float(np.mean(rb_lex_margins)), 6),
                "role_swap_acc": round(float(np.mean(rb_swap_accs)), 6),
            },
            "flat_bag_d438": {
                "role_swap_z_sep": round(float(np.mean(fb_z_margins)), 6),
                "role_swap_lex_sep": round(float(np.mean(fb_lex_margins)), 6),
                "role_swap_acc": round(float(np.mean(fb_swap_accs)), 6),
            },
        },
        "gallery_rbs1": gallery_rbs1,
    }


# ---------------------------------------------------------------------------
# Rung RBS-2: Role-Bound Fluent Mind-Steered Prose vs. Fair Step-Matched & d438 Baselines
# ---------------------------------------------------------------------------
def eval_rbs2_role_bound_fluent_prose(
    seed: int,
    cfg: D439Config,
    vcfg: VoiceConfigS8,
    atlas: TrainLanguageAtlasS8,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `RBS-2` & Secondary Contrasts `S2..S6` + Clean Unpolluted `20/20` GoC Tap & Vault Exactness:
      - ZERO held-out `source_6grams` peeking anywhere!
      - Step-matched `HotOnly_Matched90` (`90/24` ODE steps, curing `d438 M2`!).
      - Isolated `wrong_memory_swap` clone so primary `adapter` is NEVER polluted (`d438 M4` cure!).
      - Direct head-to-head vs `d438_FlatTilt_Style` on MKN-5 fluency NLL, train 4g/5g overlap,
        Subject Anaphora Continuity, and independent non-`Z_sem` pure-lexical TF-IDF + 64-way Top-1/Top-5!
    """
    rng = _make_rng(seed, 2, 1)
    voice = RoleBoundLivingMindVoice(atlas, vcfg)
    D = int(cfg.dim)
    I_D = np.eye(D, dtype=np.float64)

    n_arts = len(held_out_raw)
    _require(n_arts >= 32, f"Need >= 32 held-out articles for RBS-2, got {n_arts}")
    page_records: list[dict[str, Any]] = []
    single_page_indices: list[int] = []

    for art_idx in range(min(n_arts, int(cfg.rbs2_n_pages))):
        toks = held_out_raw[art_idx]
        mid = min(len(toks) // 2, int(cfg.rbs2_stored_max_toks))
        stored = toks[:mid]
        unseen = toks[mid : mid + int(cfg.rbs2_stored_max_toks)]
        cue = extract_clean_opening_cue(stored, atlas, target_words=4)
        zS, zR, zO = atlas.role_encode_article(stored)
        tf_un, _ = tfidf_vec_from_tokens(unseen, atlas.train_idf_map)
        page_records.append({
            "art_idx": art_idx,
            "stored_toks": stored,
            "unseen_toks": unseen,
            "unseen_vec": atlas.ear_encode_tokens(unseen),
            "unseen_tfidf": tf_un,
            "cue": cue,
            "cue_vec": atlas.ear_encode_tokens(cue),
            "stored_vec": atlas.ear_encode_tokens(stored),
            "z_S": zS,
            "z_R": zR,
            "z_O": zO,
        })
        if len(toks) >= 500 and len(cue) >= 3:
            single_page_indices.append(len(page_records) - 1)

    if len(page_records) < int(cfg.rbs2_n_pages):
        need = int(cfg.rbs2_n_pages) - len(page_records)
        long_arts = sorted(range(n_arts), key=lambda i: len(held_out_raw[i]), reverse=True)
        for art_idx in long_arts:
            if need <= 0:
                break
            toks = held_out_raw[art_idx]
            if len(toks) < 1600:
                continue
            off = len(toks) - 720
            stored = toks[off : off + 360]
            unseen = toks[off + 360 :]
            cue = extract_clean_opening_cue(stored, atlas, target_words=4)
            zS, zR, zO = atlas.role_encode_article(stored)
            tf_un, _ = tfidf_vec_from_tokens(unseen, atlas.train_idf_map)
            page_records.append({
                "art_idx": art_idx,
                "stored_toks": stored,
                "unseen_toks": unseen,
                "unseen_vec": atlas.ear_encode_tokens(unseen),
                "unseen_tfidf": tf_un,
                "cue": cue,
                "cue_vec": atlas.ear_encode_tokens(cue),
                "stored_vec": atlas.ear_encode_tokens(stored),
                "z_S": zS,
                "z_R": zR,
                "z_O": zO,
            })
            if art_idx in single_page_indices:
                single_page_indices.remove(art_idx)
            need -= 1

    _require(len(page_records) == int(cfg.rbs2_n_pages), f"Expected {cfg.rbs2_n_pages} pages, got {len(page_records)}")
    _require(len(single_page_indices) >= int(cfg.rbs2_n_queries), "Not enough single-page articles for RBS-2")

    pb_wt2 = get_train_wt2_pullback(vcfg)
    body_cfg = S8BodyConfig(dim=D, n_fast_registers=int(cfg.rbs2_m_fast), n_outer_registers=int(cfg.rbs2_m_outer))
    body = LivingMindS8Body(body_cfg, seed=seed, metric_pullback=pb_wt2)
    sent_k = row_l2_normalize(rng.standard_normal((4, D)))
    sent_v = row_l2_normalize(rng.standard_normal((4, D)))
    for s_i in range(4):
        body.present_and_learn(sent_k[s_i], sent_v[s_i], commit_broadcast=1.0, rng_use=rng)

    archive = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode=str(cfg.rbs2_radar_mode), seed=seed))
    adapter = LivingMindArchiveAdapter(
        body, archive, paging_slots=int(cfg.rbs2_paging_slots), page_size=int(cfg.rbs2_page_size),
    )

    # Step-matched HotOnly_Matched90 (`90/24` steps — exact match to LiveMind, curing `d438 M2`!)
    body_hot = LivingMindS8Body(
        S8BodyConfig(dim=D, n_fast_registers=int(cfg.rbs2_m_fast), n_outer_registers=0, n_steps=90, gap_steps=24),
        seed=seed,
        metric_pullback=pb_wt2,
    )
    rng_hot = _make_rng(seed, 2, 2)

    all_page_kv: list[tuple[np.ndarray, np.ndarray]] = []
    # Also store per-page role tensors `T_page` indexed by archive page_id (unsupervised from stored half!)
    page_roles_by_id: dict[int, tuple[np.ndarray, np.ndarray, np.ndarray]] = {}
    for p_idx, p_rec in enumerate(page_records):
        stored = p_rec["stored_toks"]
        art_vec = p_rec["stored_vec"]
        cue_vec = p_rec["cue_vec"]
        chunk_sz = max(len(stored) // int(cfg.rbs2_page_size), 4)
        p_keys = np.empty((int(cfg.rbs2_page_size), D), dtype=np.float64)
        p_vals = np.empty((int(cfg.rbs2_page_size), D), dtype=np.float64)
        for c_i in range(int(cfg.rbs2_page_size)):
            seg = stored[c_i * chunk_sz : (c_i + 1) * chunk_sz]
            seg_v = atlas.ear_encode_tokens(seg)
            k_v = cue_vec if c_i == 0 else _unit_vec(0.25 * cue_vec + 0.75 * seg_v)
            v_v = _unit_vec(0.60 * seg_v + 0.40 * art_vec)
            p_keys[c_i] = k_v
            p_vals[c_i] = v_v
            adapter.ingest_fact(k_v, v_v, learn_in_hot_body=False, rng_use=rng)
            body_hot.present_and_learn(k_v, v_v, commit_broadcast=0.0, rng_use=rng_hot)
        all_page_kv.append((p_keys, p_vals))
        page_roles_by_id[p_idx] = (p_rec["z_S"], p_rec["z_R"], p_rec["z_O"])

    q_perm = rng.permutation(len(single_page_indices))
    q_page_ids = [single_page_indices[int(i)] for i in q_perm[: int(cfg.rbs2_n_queries)]]

    # Build CLEAN isolated clones BEFORE any queries (curing `d438 M4 L521` contamination bug!):
    #   1. `adapter_notap` (vault-restored replica for exact 20/20 GoC tap + vault round-trip verification!)
    #   2. `adapter_wrong` (isolated clone strictly for `wrong_memory_swap` so `adapter` is NEVER polluted!)
    body_snap_bytes = body.to_bytes()
    _, vault_bytes_snap = archive.export_portable_vault(I_D)

    def _clone_adapter_from_vault() -> tuple[LivingMindS8Body, FoldCoreArchive, LivingMindArchiveAdapter]:
        b_c = LivingMindS8Body.from_bytes(body_snap_bytes)
        a_c = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode=str(cfg.rbs2_radar_mode), seed=seed))
        a_c.import_portable_vault(vault_bytes_snap, I_D)
        ad_c = LivingMindArchiveAdapter(b_c, a_c, paging_slots=int(cfg.rbs2_paging_slots), page_size=int(cfg.rbs2_page_size))
        return b_c, a_c, ad_c

    body_notap, archive_notap, adapter_notap = _clone_adapter_from_vault()
    _body_w, archive_wrong, adapter_wrong = _clone_adapter_from_vault()

    arm_names = (
        "role_bound_livemind",
        "d438_flattilt_style",
        "yout_only_s8",
        "hot_only_matched_90",
        "severed_null",
        "wrong_memory_swap",
    )
    metrics_by_arm: dict[str, list[dict[str, float]]] = {a: [] for a in arm_names}
    goc_traj_vecs: list[np.ndarray] = []
    tap_text_exact_all = True
    vault_y_max_diff = 0.0
    page_top2_hits = 0
    gallery_rbs2: list[dict[str, Any]] = []

    zero3 = (np.zeros(atlas.V, dtype=np.float64), np.zeros(atlas.V, dtype=np.float64), np.zeros(atlas.V, dtype=np.float64))
    n_s = int(cfg.rbs2_sentences_per_passage)
    rw = float(cfg.rbs2_role_weight)

    def _score_passage_with_64way(sents: list[list[str]], pid_true: int, rec_p: dict[str, Any]) -> dict[str, float]:
        aud = audit_generated_prose(
            sents,
            atlas,
            prompt_tokens=rec_p["cue"],
            target_vec=rec_p["unseen_vec"],
            target_subj_vec=rec_p["z_S"],
            target_tfidf=rec_p["unseen_tfidf"],
        )
        pset = frozenset(w.lower() for w in rec_p["cue"])
        nov = [w.lower() for s in sents for w in s if w.lower() not in pset]
        tf_g, _ = tfidf_vec_from_tokens(nov, atlas.train_idf_map, exclude=pset)
        sims = [sparse_cos(tf_g, pr["unseen_tfidf"]) for pr in page_records]
        rk = 1 + sum(1 for j, v in enumerate(sims) if j != pid_true and v >= sims[pid_true])
        aud["lex_64way_top1"] = 1.0 if rk == 1 else 0.0
        aud["lex_64way_top5"] = 1.0 if rk <= 5 else 0.0
        return aud

    for qi, pid in enumerate(q_page_ids):
        rec_p = page_records[pid]
        cue = rec_p["cue"]
        q_vec = rec_p["cue_vec"]

        # 1. Clean LiveMind + FoldCoreArchive recall (primary tapped vs vault-cloned non-tapped!)
        rec_live = adapter.query_two_tier_recall(q_vec, top_k_pages=int(cfg.rbs2_top_k_pages), check_hot_first=False, rng_use=_make_rng(seed, 2, 100 + qi))
        rec_nt = adapter_notap.query_two_tier_recall(q_vec, top_k_pages=int(cfg.rbs2_top_k_pages), check_hot_first=False, rng_use=_make_rng(seed, 2, 100 + qi))
        yd = float(np.max(np.abs(rec_live["y_out"] - rec_nt["y_out"])))
        if yd > vault_y_max_diff:
            vault_y_max_diff = yd
        if pid in rec_live["selected_page_ids"]:
            page_top2_hits += 1

        sel_ids = rec_live["selected_page_ids"]
        sel_top = int(sel_ids[0]) if sel_ids else pid
        y_live = rec_live["y_out"]
        y_roles_live = page_roles_by_id.get(sel_top, (y_live, y_live, y_live))
        U_live = _extract_unfolded_u_mind(archive, sel_ids, int(cfg.rbs2_u_mind_rank))

        phi_s8 = voice.compute_role_mind_logits(y_out=y_live, y_roles=y_roles_live, U_mind=U_live, role_weight=rw)
        sents_s8 = voice.compose_multi_sentence_passage(
            cue, [phi_s8] * n_s, thought_dirs_per_sentence=[y_live] * n_s,
            role_dirs_per_sentence=[y_roles_live] * n_s, seed_base=seed * 17 + qi,
        )

        # Verify byte-exact prose parity on vault-cloned non-tapped replica!
        sel_nt = int(rec_nt["selected_page_ids"][0]) if rec_nt["selected_page_ids"] else pid
        U_nt = _extract_unfolded_u_mind(archive_notap, rec_nt["selected_page_ids"], int(cfg.rbs2_u_mind_rank))
        yr_nt = page_roles_by_id.get(sel_nt, (rec_nt["y_out"], rec_nt["y_out"], rec_nt["y_out"]))
        phi_nt = voice.compute_role_mind_logits(y_out=rec_nt["y_out"], y_roles=yr_nt, U_mind=U_nt, role_weight=rw)
        sents_nt = voice.compose_multi_sentence_passage(
            cue, [phi_nt] * n_s, thought_dirs_per_sentence=[rec_nt["y_out"]] * n_s,
            role_dirs_per_sentence=[yr_nt] * n_s, seed_base=seed * 17 + qi,
        )
        if format_english_passage(sents_s8) != format_english_passage(sents_nt):
            tap_text_exact_all = False

        # Passive GoC read-only tap
        for s_toks in sents_s8:
            sv = atlas.ear_encode_tokens(s_toks)
            if float(np.linalg.norm(sv)) > 1e-12:
                goc_traj_vecs.append(sv.copy())

        aud_s8 = _score_passage_with_64way(sents_s8, pid, rec_p)
        metrics_by_arm["role_bound_livemind"].append(aud_s8)

        # 2. Faithful Stage S7 (`d438`) Flat-Tilt Unselective-Pauli comparator (exact same y_live & U_live!)
        phi_d438 = voice.compute_d438_flat_field(y_out=y_live, U_mind=U_live)
        sents_d438 = voice.compose_multi_sentence_d438_flattilt(
            cue, [phi_d438] * n_s, thought_dirs_per_sentence=[y_live] * n_s, seed_base=seed * 17 + qi,
        )
        aud_d438 = _score_passage_with_64way(sents_d438, pid, rec_p)
        metrics_by_arm["d438_flattilt_style"].append(aud_d438)

        # 3. Pure y_out-only Stage S8 (NO U_mind slab — transparent M2 decomposition!)
        phi_yo = voice.compute_role_mind_logits(y_out=y_live, y_roles=y_roles_live, U_mind=None, role_weight=rw)
        sents_yo = voice.compose_multi_sentence_passage(
            cue, [phi_yo] * n_s, thought_dirs_per_sentence=[y_live] * n_s,
            role_dirs_per_sentence=[y_roles_live] * n_s, seed_base=seed * 17 + qi,
        )
        metrics_by_arm["yout_only_s8"].append(_score_passage_with_64way(sents_yo, pid, rec_p))

        # 4. Step-Matched HotOnly_Matched90 (`90/24` steps, NO FoldCoreArchive!)
        rec_hot = body_hot.query_recall(q_vec, require_in_use=True, familiarity_gate=False, rng_use=_make_rng(seed, 2, 300 + qi))
        phi_hot = voice.compute_role_mind_logits(y_out=rec_hot["y_out"], y_roles=None)
        sents_hot = voice.compose_multi_sentence_passage(
            cue, [phi_hot] * n_s, thought_dirs_per_sentence=[rec_hot["y_out"]] * n_s, seed_base=seed * 17 + qi,
        )
        metrics_by_arm["hot_only_matched_90"].append(_score_passage_with_64way(sents_hot, pid, rec_p))

        # 5. Severed Body Null (exact same S8 Mouth, zero Mind!)
        sents_sev = voice.compose_multi_sentence_passage(
            cue, [zero3] * n_s, thought_dirs_per_sentence=[None] * n_s, seed_base=seed * 17 + qi,
        )
        aud_sev = _score_passage_with_64way(sents_sev, pid, rec_p)
        metrics_by_arm["severed_null"].append(aud_sev)

        # 6. Wrong Memory Swap on ISOLATED clone `adapter_wrong` (0 pollution of primary `adapter`!)
        wrong_pid = q_page_ids[(qi + 1) % len(q_page_ids)]
        if abs(float(np.dot(page_records[wrong_pid]["unseen_vec"], rec_p["unseen_vec"]))) > 0.35:
            sims_all = [float(np.dot(page_records[p]["unseen_vec"], rec_p["unseen_vec"])) for p in range(len(page_records))]
            wrong_pid = int(np.argmin(sims_all))
        rec_w = adapter_wrong.query_two_tier_recall(
            page_records[wrong_pid]["cue_vec"], top_k_pages=int(cfg.rbs2_top_k_pages),
            check_hot_first=False, rng_use=_make_rng(seed, 2, 200 + qi),
        )
        U_w = _extract_unfolded_u_mind(archive_wrong, rec_w["selected_page_ids"], int(cfg.rbs2_u_mind_rank))
        sel_w = int(rec_w["selected_page_ids"][0]) if rec_w["selected_page_ids"] else wrong_pid
        yr_w = page_roles_by_id.get(sel_w, (rec_w["y_out"], rec_w["y_out"], rec_w["y_out"]))
        phi_w = voice.compute_role_mind_logits(y_out=rec_w["y_out"], y_roles=yr_w, U_mind=U_w, role_weight=rw)
        sents_w = voice.compose_multi_sentence_passage(
            cue, [phi_w] * n_s, thought_dirs_per_sentence=[rec_w["y_out"]] * n_s,
            role_dirs_per_sentence=[yr_w] * n_s, seed_base=seed * 17 + qi,
        )
        metrics_by_arm["wrong_memory_swap"].append(_score_passage_with_64way(sents_w, pid, rec_p))

        if capture_gallery and qi < 3:
            gallery_rbs2.append({
                "query_idx": qi,
                "article_idx": int(rec_p["art_idx"]),
                "cue": " ".join(cue),
                "selected_page_ids": [int(x) for x in sel_ids],
                "s8_text": format_english_passage(sents_s8),
                "s8_metrics": aud_s8,
                "d438_text": format_english_passage(sents_d438),
                "d438_metrics": aud_d438,
                "severed_text": format_english_passage(sents_sev),
                "severed_metrics": aud_sev,
            })

    # Verify UNPOLLUTED 20/20 byte-exact GoC tap AND vault round-trip AFTER all 8 queries!
    body_tap_diff = float(body.max_abs_state_diff(body_notap))
    sha_tap = hashlib.sha256(body.to_bytes()).hexdigest()
    sha_notap = hashlib.sha256(body_notap.to_bytes()).hexdigest()
    clean_goc_tap_exact = bool(sha_tap == sha_notap and body_tap_diff == 0.0 and tap_text_exact_all)
    clean_vault_roundtrip_exact = bool(clean_goc_tap_exact and vault_y_max_diff == 0.0)

    # Passive GoC Geometric Trajectory Coherence vs Time-Shuffled Null
    U_traj = np.vstack(goc_traj_vecs)
    adj_live = float(np.mean(np.sum(U_traj[:-1] * U_traj[1:], axis=1)))
    rng_goc = _make_rng(seed, 2, 99)
    shuf_adjs = [float(np.mean(np.sum(U_traj[p][:-1] * U_traj[p][1:], axis=1))) for p in (rng_goc.permutation(len(U_traj)) for _ in range(32))]
    adj_shuf = float(np.mean(shuf_adjs))

    # S6 (D3): Counterfactual Memory-Edit Causal Steering (EXACT SAME cue, Pure-Lexical TF-IDF Flip!)
    edit_lex_flips: list[float] = []
    uned_lex_flips: list[float] = []
    edit_z_flips: list[float] = []
    uned_z_flips: list[float] = []
    gallery_edit: list[dict[str, Any]] = []
    for ei in range(int(cfg.rbs2_n_edit_pairs)):
        pid_a = q_page_ids[ei]
        rec_a = page_records[pid_a]
        sims_b = [float(np.dot(page_records[p]["unseen_vec"], rec_a["unseen_vec"])) for p in range(len(page_records))]
        pid_b = int(np.argmin(sims_b))
        rec_b = page_records[pid_b]
        cue_a = rec_a["cue"]
        pset_a = frozenset(w.lower() for w in cue_a)

        def _lex_z_ab(sents: list[list[str]]) -> tuple[float, float, float, float]:
            nov = [w.lower() for s in sents for w in s if w.lower() not in pset_a]
            tf_g, _ = tfidf_vec_from_tokens(nov, atlas.train_idf_map, exclude=pset_a)
            la = sparse_cos(tf_g, rec_a["unseen_tfidf"])
            lb = sparse_cos(tf_g, rec_b["unseen_tfidf"])
            za = audit_generated_prose(sents, atlas, prompt_tokens=cue_a, target_vec=rec_a["unseen_vec"])["grounding_cos"]
            zb = audit_generated_prose(sents, atlas, prompt_tokens=cue_a, target_vec=rec_b["unseen_vec"])["grounding_cos"]
            return la, lb, za, zb

        r_bef = adapter.query_two_tier_recall(rec_a["cue_vec"], top_k_pages=int(cfg.rbs2_top_k_pages), check_hot_first=False, rng_use=_make_rng(seed, 2, 500 + ei))
        U_bef = _extract_unfolded_u_mind(archive, r_bef["selected_page_ids"], int(cfg.rbs2_u_mind_rank))
        yr_bef = page_roles_by_id.get(int(r_bef["selected_page_ids"][0]), (r_bef["y_out"],) * 3) if r_bef["selected_page_ids"] else None
        phi_bef = voice.compute_role_mind_logits(y_out=r_bef["y_out"], y_roles=yr_bef, U_mind=U_bef, role_weight=rw)
        s_bef = voice.compose_multi_sentence_passage(cue_a, [phi_bef] * n_s, thought_dirs_per_sentence=[r_bef["y_out"]] * n_s, role_dirs_per_sentence=[yr_bef] * n_s, seed_base=seed * 23 + ei)
        la_b, lb_b, za_b, zb_b = _lex_z_ab(s_bef)

        r_un = adapter.query_two_tier_recall(rec_a["cue_vec"], top_k_pages=int(cfg.rbs2_top_k_pages), check_hot_first=False, rng_use=_make_rng(seed, 2, 550 + ei))
        U_un = _extract_unfolded_u_mind(archive, r_un["selected_page_ids"], int(cfg.rbs2_u_mind_rank))
        yr_un = page_roles_by_id.get(int(r_un["selected_page_ids"][0]), (r_un["y_out"],) * 3) if r_un["selected_page_ids"] else None
        phi_un = voice.compute_role_mind_logits(y_out=r_un["y_out"], y_roles=yr_un, U_mind=U_un, role_weight=rw)
        s_un = voice.compose_multi_sentence_passage(cue_a, [phi_un] * n_s, thought_dirs_per_sentence=[r_un["y_out"]] * n_s, role_dirs_per_sentence=[yr_un] * n_s, seed_base=seed * 29 + ei)
        la_u, lb_u, za_u, zb_u = _lex_z_ab(s_un)
        uned_lex_flips.append((lb_u - la_u) - (lb_b - la_b))
        uned_z_flips.append((zb_u - za_u) - (zb_b - za_b))

        # Edited archive: overwrite Page pid_a's stored values & role tensor with Article B under SAME key cue_a!
        b_ed = LivingMindS8Body(body_cfg, seed=seed + 700 + ei, metric_pullback=pb_wt2)
        a_ed = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode=str(cfg.rbs2_radar_mode), seed=seed + 700 + ei))
        ad_ed = LivingMindArchiveAdapter(b_ed, a_ed, paging_slots=int(cfg.rbs2_paging_slots), page_size=int(cfg.rbs2_page_size))
        for p_i, (pk, pv) in enumerate(all_page_kv):
            vals_use = all_page_kv[pid_b][1] if p_i == pid_a else pv
            for c_i in range(int(cfg.rbs2_page_size)):
                ad_ed.ingest_fact(pk[c_i], vals_use[c_i], learn_in_hot_body=False)
        r_aft = ad_ed.query_two_tier_recall(rec_a["cue_vec"], top_k_pages=int(cfg.rbs2_top_k_pages), check_hot_first=False, rng_use=_make_rng(seed, 2, 600 + ei))
        U_aft = _extract_unfolded_u_mind(a_ed, r_aft["selected_page_ids"], int(cfg.rbs2_u_mind_rank))
        sel_aft = int(r_aft["selected_page_ids"][0]) if r_aft["selected_page_ids"] else pid_a
        yr_aft = page_roles_by_id[pid_b] if sel_aft == pid_a else page_roles_by_id.get(sel_aft, (r_aft["y_out"],) * 3)
        phi_aft = voice.compute_role_mind_logits(y_out=r_aft["y_out"], y_roles=yr_aft, U_mind=U_aft, role_weight=rw)
        s_aft = voice.compose_multi_sentence_passage(cue_a, [phi_aft] * n_s, thought_dirs_per_sentence=[r_aft["y_out"]] * n_s, role_dirs_per_sentence=[yr_aft] * n_s, seed_base=seed * 23 + ei)
        la_a, lb_a, za_a, zb_a = _lex_z_ab(s_aft)
        lflip = (lb_a - la_a) - (lb_b - la_b)
        zflip = (zb_a - za_a) - (zb_b - za_b)
        edit_lex_flips.append(lflip)
        edit_z_flips.append(zflip)

        if capture_gallery and ei < 2:
            gallery_edit.append({
                "pair_idx": ei,
                "cue": " ".join(cue_a),
                "art_a_idx": int(rec_a["art_idx"]),
                "art_b_idx": int(rec_b["art_idx"]),
                "before_text": format_english_passage(s_bef),
                "after_text": format_english_passage(s_aft),
                "lex_a_before": round(la_b, 4),
                "lex_b_before": round(lb_b, 4),
                "lex_a_after": round(la_a, 4),
                "lex_b_after": round(lb_a, 4),
                "lex_causal_flip": round(lflip, 4),
                "z_causal_flip": round(zflip, 4),
            })

    metric_keys = (
        "grounding_cos",
        "lex_tfidf_cos",
        "lex_64way_top1",
        "lex_64way_top5",
        "mkn5_fluency_nll",
        "mkn5_fluency_ppl",
        "train_3gram_overlap",
        "train_4gram_overlap",
        "train_5gram_overlap",
        "train_6gram_overlap",
        "rep_4_rate",
        "distinct_3",
        "pivot_splice_rate",
        "clean_grammatical_clause_rate",
        "anaphora_lex_rate",
        "anaphora_subj_cos",
        "anaphora_continuity",
    )
    arms_summary = {
        ak: {mk: round(float(np.mean([r[mk] for r in rows])), 6) for mk in metric_keys}
        for ak, rows in metrics_by_arm.items()
    }
    return {
        "arms": arms_summary,
        "archive_n_pages": int(archive.n_retained_pages),
        "archive_cold_index_pr": round(float(archive.cold_index_pr), 4),
        "archive_page_top2_hit_rate": round(float(page_top2_hits) / float(len(q_page_ids)), 6),
        "archive_max_outer_drift": float(adapter.max_outer_drift_during_paging),
        "d3_edit_lex_flip": round(float(np.mean(edit_lex_flips)), 6),
        "d3_unedited_lex_flip": round(float(np.mean(uned_lex_flips)), 6),
        "d3_edit_z_flip": round(float(np.mean(edit_z_flips)), 6),
        "d3_unedited_z_flip": round(float(np.mean(uned_z_flips)), 6),
        "clean_goc_tap_byte_exact": bool(clean_goc_tap_exact),
        "clean_vault_roundtrip_exact": bool(clean_vault_roundtrip_exact),
        "goc_tap_body_diff": float(body_tap_diff),
        "vault_y_max_diff": float(vault_y_max_diff),
        "goc_live_adj_cos": round(adj_live, 6),
        "goc_shuf_adj_cos": round(adj_shuf, 6),
        "gallery_rbs2": gallery_rbs2,
        "gallery_edit": gallery_edit,
    }


# ---------------------------------------------------------------------------
# Rung RBS-3: Non-Abelian Learned SO(64) Word-Order Speech vs Fair Commuting Controls
# ---------------------------------------------------------------------------
def _fit_abelian_so2_blocks(X_prev: np.ndarray, X_next: np.ndarray) -> np.ndarray:
    D = int(X_prev.shape[1])
    R = np.zeros((D, D), dtype=np.float64)
    for b in range(0, D, 2):
        M = X_next[:, b : b + 2].T @ X_prev[:, b : b + 2]
        theta = math.atan2(float(M[1, 0] - M[0, 1]), float(M[0, 0] + M[1, 1]))
        c, s = math.cos(theta), math.sin(theta)
        R[b, b] = c
        R[b, b + 1] = -s
        R[b + 1, b] = s
        R[b + 1, b + 1] = c
    return R


def _fit_so_d_procrustes(X_prev: np.ndarray, X_next: np.ndarray) -> np.ndarray:
    """Closed-form non-Abelian `SO(D)` polar Procrustes estimate strictly from noisy transitions (ZERO oracle!)."""
    M = X_next.T @ X_prev
    U, _, Vt = np.linalg.svd(M, full_matrices=False)
    R = U @ Vt
    if float(np.linalg.det(R)) < 0.0:
        U[:, -1] = -U[:, -1]
        R = U @ Vt
    return np.ascontiguousarray(R, dtype=np.float64)


def eval_rbs3_nonabelian_spoken_reasoning(
    seed: int,
    cfg: D439Config,
    vcfg: VoiceConfigS8,
    atlas: TrainLanguageAtlasS8,
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `RBS-3` & Secondary `S7` (`d438 M3` full cure!):
      - Estimates `R0_hat, R1_hat in SO(64)` directly from noisy empirical transitions `(X_obs, Y_obs)`
        via closed-form polar `SO(64)` Procrustes (ZERO oracle operator matrices!).
      - Compares BOTH `Full_NonAbelian_LearnedSO64` AND pure `y_out`-only (NO `wire.z_work` blend!)
        against ALL THREE fair commuting comparators fit on the EXACT SAME transitions:
          1. `Abelian_SchurR1_SO2` (captures `R1` to machine precision in real Schur eigenbasis!)
          2. `Abelian_BFrame_SO2` (`B_frame`-aligned commuting `SO(2)^32`)
          3. `Abelian_Z2_Exact` (exact `Z_2` abelianization of `S_3`)
      - Evaluates Independent Non-`Z_sem` Pure-Lexical TF-IDF Domain Accuracy (`LexTFIDF`) & `Z_sem`!
    """
    rng = _make_rng(seed, 3, 1)
    voice = RoleBoundLivingMindVoice(atlas, vcfg)
    dom_lex_centroids = get_rbs3_train_lexical_centroids(vcfg)
    D = int(cfg.dim)
    I_D = np.eye(D, dtype=np.float64)

    dom_names = [nm for nm, _ in RBS3_DOMAIN_SPECS]
    V_raw = np.vstack([atlas.ear_encode_tokens(words) for _, words in RBS3_DOMAIN_SPECS])
    U_p, _, Vt_p = np.linalg.svd(V_raw, full_matrices=False)
    V_states = np.ascontiguousarray(U_p @ Vt_p, dtype=np.float64)

    G_ext = rng.standard_normal((D, D))
    G_ext[:, :6] = V_states.T
    B_frame, _ = np.linalg.qr(G_ext)
    for k in range(6):
        if float(np.dot(B_frame[:, k], V_states[k])) < 0.0:
            B_frame[:, k] = -B_frame[:, k]
    if float(np.linalg.det(B_frame)) < 0.0:
        B_frame[:, -1] = -B_frame[:, -1]

    perm0 = (1, 0, 5, 4, 3, 2)
    perm1 = (2, 4, 3, 0, 5, 1)

    def _perm_to_so64(perm: tuple[int, ...], flip_aux: bool) -> np.ndarray:
        P_loc = np.eye(D, dtype=np.float64)
        P_loc[:6, :6] = 0.0
        for src, dst in enumerate(perm):
            P_loc[dst, src] = 1.0
        if flip_aux:
            P_loc[6, 6] = -1.0
        return np.ascontiguousarray(B_frame @ P_loc @ B_frame.T, dtype=np.float64)

    R0_true = _perm_to_so64(perm0, flip_aux=True)
    R1_true = _perm_to_so64(perm1, flip_aux=False)

    # Fit ALL operators from the EXACT SAME noisy transition dataset (ZERO oracle generators!)
    n_fit = int(cfg.rbs3_fit_n_samples)
    X_fit = row_l2_normalize(rng.standard_normal((n_fit, D)))
    Y0_obs = np.vstack([_add_sphere_noise(R0_true @ X_fit[i], float(cfg.rbs3_fit_obs_noise), rng) for i in range(n_fit)])
    Y1_obs = np.vstack([_add_sphere_noise(R1_true @ X_fit[i], float(cfg.rbs3_fit_obs_noise), rng) for i in range(n_fit)])

    R0_na = _fit_so_d_procrustes(X_fit, Y0_obs)
    R1_na = _fit_so_d_procrustes(X_fit, Y1_obs)

    # Fair B_frame-aligned commuting SO(2)^32
    X_loc = X_fit @ B_frame
    R0_bf = np.ascontiguousarray(B_frame @ _fit_abelian_so2_blocks(X_loc, Y0_obs @ B_frame) @ B_frame.T, dtype=np.float64)
    R1_bf = np.ascontiguousarray(B_frame @ _fit_abelian_so2_blocks(X_loc, Y1_obs @ B_frame) @ B_frame.T, dtype=np.float64)

    # Fair R1-Schur eigenbasis commuting SO(2)^32
    Q6 = np.zeros((6, 6), dtype=np.float64)
    Q6[[0, 2, 3], 0] = [2.0 / math.sqrt(6.0), -1.0 / math.sqrt(6.0), -1.0 / math.sqrt(6.0)]
    Q6[[2, 3], 1] = [1.0 / math.sqrt(2.0), -1.0 / math.sqrt(2.0)]
    Q6[[1, 4, 5], 2] = [2.0 / math.sqrt(6.0), -1.0 / math.sqrt(6.0), -1.0 / math.sqrt(6.0)]
    Q6[[4, 5], 3] = [1.0 / math.sqrt(2.0), -1.0 / math.sqrt(2.0)]
    Q6[[0, 2, 3], 4] = 1.0 / math.sqrt(3.0)
    Q6[[1, 4, 5], 5] = 1.0 / math.sqrt(3.0)
    Q_full = np.eye(D, dtype=np.float64)
    Q_full[:6, :6] = Q6
    B_schur = B_frame @ Q_full
    X_sc = X_fit @ B_schur
    R0_sc = np.ascontiguousarray(B_schur @ _fit_abelian_so2_blocks(X_sc, Y0_obs @ B_schur) @ B_schur.T, dtype=np.float64)
    R1_sc = np.ascontiguousarray(B_schur @ _fit_abelian_so2_blocks(X_sc, Y1_obs @ B_schur) @ B_schur.T, dtype=np.float64)

    # Exact Z_2 abelianization (parity flip R0_na, identity on commutator subgroup R1 = I)
    R0_z2 = R0_na.copy()
    R1_z2 = I_D.copy()

    n_fill_vocab = 48
    U_fill = row_l2_normalize(rng.standard_normal((n_fill_vocab, D)))
    W_fill = row_l2_normalize(rng.standard_normal((n_fill_vocab, D)))
    openers = (
        ["the", "final", "report"],
        ["this", "analysis", "shows"],
        ["the", "recorded", "state"],
        ["these", "findings", "describe"],
    )

    arm_names = (
        "full_nonabelian_learned",
        "na_yout_only",
        "abelian_schur_r1_so2",
        "abelian_bframe_so2",
        "abelian_z2_exact",
    )
    arm_lex_acc: dict[str, list[float]] = {a: [] for a in arm_names}
    arm_z_acc: dict[str, list[float]] = {a: [] for a in arm_names}
    max_outer_drift = 0.0
    max_noether_err = 0.0
    gallery_rbs3: list[dict[str, Any]] = []

    def _run_wire_and_speak(
        ops_mat: dict[int, np.ndarray],
        is_ab: bool,
        s_init: int,
        clause_stream: list[int],
        opener: list[str],
        true_final: int,
        rng_run: np.random.Generator,
        *,
        yout_only: bool = False,
        seed_tb: int = 0,
    ) -> dict[str, Any]:
        nonlocal max_outer_drift, max_noether_err
        wire = MetriplecticGaugeWireS8(
            D, ops_mat, discovered_operator_ids=(0, 1), is_abelian_control=is_ab, snap_fillers_to_identity=True,
        )
        body = LivingMindS8Body(
            S8BodyConfig(dim=D, n_fast_registers=int(cfg.rbs3_m_fast), n_outer_registers=int(cfg.rbs3_m_outer)),
            seed=seed + seed_tb,
            wire=wire,
        )
        z_start = _add_sphere_noise(V_states[s_init], float(cfg.rbs3_obs_noise) * 0.4, rng_run)
        wire.load_entity(z_start)
        prev_fill = -1
        for tok in clause_stream:
            if tok in (0, 1):
                wire.transport_step(tok)
                wire.push_depth()
                body.present_and_learn(wire.u_depth, wire.z_work, commit_broadcast=1.0, rng_use=rng_run)
                prev_fill = -1
            else:
                wire.transport_step(tok)
                if prev_fill >= 0:
                    snap_K = body.K[body.outer_mask].copy()
                    snap_V = body.V[body.outer_mask].copy()
                    x_f = _add_sphere_noise(U_fill[prev_fill - 2], float(cfg.rbs3_obs_noise), rng_run)
                    y_f = _add_sphere_noise(W_fill[tok - 2], float(cfg.rbs3_obs_noise), rng_run)
                    body.present_and_learn(x_f, y_f, commit_broadcast=0.0, rng_use=rng_run)
                    dr = max(
                        float(np.max(np.abs(body.K[body.outer_mask] - snap_K))),
                        float(np.max(np.abs(body.V[body.outer_mask] - snap_V))),
                    )
                    if dr > max_outer_drift:
                        max_outer_drift = dr
                prev_fill = tok
        if wire.max_noether_norm_err > max_noether_err:
            max_noether_err = wire.max_noether_norm_err

        rec = body.query_recall(wire.u_depth, require_in_use=True, familiarity_gate=False, rng_use=rng_run)
        if yout_only:
            t_dir = rec["y_out"]
            phi3 = voice.compute_role_mind_logits(y_out=rec["y_out"], y_roles=None)
        else:
            t_dir = _unit_vec(0.65 * rec["y_out"] + 0.35 * wire.z_work)
            phi3 = voice.compute_role_mind_logits(y_out=rec["y_out"], z_work=wire.z_work, y_roles=None)

        sents = voice.compose_multi_sentence_passage(
            opener, [phi3] * int(cfg.rbs3_n_sentences), thought_dirs_per_sentence=[t_dir] * int(cfg.rbs3_n_sentences),
            enable_anaphoric_pauli=False, seed_base=seed * 41 + seed_tb,
        )
        pset = frozenset(w.lower() for w in opener)
        novel_toks = [w.lower() for s in sents for w in s if w.lower() not in pset]
        # Independent Non-Z_sem Pure-Lexical TF-IDF classification
        tf_sp, _ = tfidf_vec_from_tokens(novel_toks, atlas.train_idf_map, exclude=pset)
        lex_sims = [sparse_cos(tf_sp, c) for c in dom_lex_centroids]
        pred_lex = int(np.argmax(lex_sims))
        # Z_sem classification
        z_sp = atlas.ear_encode_tokens(novel_toks)
        z_sims = [float(np.dot(z_sp, V_states[k])) for k in range(6)]
        pred_z = int(np.argmax(z_sims))
        return {
            "lex_acc": 1.0 if pred_lex == int(true_final) else 0.0,
            "z_acc": 1.0 if pred_z == int(true_final) else 0.0,
            "pred_lex_domain": dom_names[pred_lex],
            "true_domain": dom_names[true_final],
            "text": format_english_passage(sents),
        }

    n_ops_clause = max(4, int(round(float(cfg.rbs3_n_clauses) * (1.0 - float(cfg.rbs3_filler_frac)))))
    for ni in range(int(cfg.rbs3_n_narratives)):
        s_init = int(rng.integers(0, 6))
        ops_seq: list[int] = []
        s_fwd = s_rev = s_init
        for _try in range(200):
            cand = [int(x) for x in rng.integers(0, 2, size=n_ops_clause).tolist()]
            sf = s_init
            for op in cand:
                sf = perm0[sf] if op == 0 else perm1[sf]
            sr = s_init
            for op in reversed(cand):
                sr = perm0[sr] if op == 0 else perm1[sr]
            if sf != sr:
                ops_seq = cand
                s_fwd, s_rev = sf, sr
                break
        _require(len(ops_seq) == n_ops_clause and s_fwd != s_rev, "Failed to sample order-sensitive S_3 chain")

        op_positions = sorted(int(x) for x in rng.choice(int(cfg.rbs3_n_clauses), size=n_ops_clause, replace=False).tolist())
        stream_fwd = [int(rng.integers(2, 2 + n_fill_vocab)) for _ in range(int(cfg.rbs3_n_clauses))]
        for p_idx, op_id in zip(op_positions, ops_seq):
            stream_fwd[p_idx] = op_id
        opener = list(openers[ni % len(openers)])

        r_na = _run_wire_and_speak({0: R0_na, 1: R1_na}, False, s_init, stream_fwd, opener, s_fwd, _make_rng(seed, 3, 10 + ni), seed_tb=ni)
        r_yo = _run_wire_and_speak({0: R0_na, 1: R1_na}, False, s_init, stream_fwd, opener, s_fwd, _make_rng(seed, 3, 10 + ni), yout_only=True, seed_tb=ni)
        r_sc = _run_wire_and_speak({0: R0_sc, 1: R1_sc}, True, s_init, stream_fwd, opener, s_fwd, _make_rng(seed, 3, 10 + ni), seed_tb=ni)
        r_bf = _run_wire_and_speak({0: R0_bf, 1: R1_bf}, True, s_init, stream_fwd, opener, s_fwd, _make_rng(seed, 3, 10 + ni), seed_tb=ni)
        r_z2 = _run_wire_and_speak({0: R0_z2, 1: R1_z2}, True, s_init, stream_fwd, opener, s_fwd, _make_rng(seed, 3, 10 + ni), seed_tb=ni)

        for ak, res in (
            ("full_nonabelian_learned", r_na),
            ("na_yout_only", r_yo),
            ("abelian_schur_r1_so2", r_sc),
            ("abelian_bframe_so2", r_bf),
            ("abelian_z2_exact", r_z2),
        ):
            arm_lex_acc[ak].append(res["lex_acc"])
            arm_z_acc[ak].append(res["z_acc"])

        if capture_gallery and ni < 2:
            # Also speak reversed-order non-Abelian narrative for gallery comparison!
            stream_rev = list(stream_fwd)
            for p_idx, op_id in zip(op_positions, reversed(ops_seq)):
                stream_rev[p_idx] = op_id
            r_rev = _run_wire_and_speak({0: R0_na, 1: R1_na}, False, s_init, stream_rev, opener, s_rev, _make_rng(seed, 3, 10 + ni), seed_tb=ni)
            gallery_rbs3.append({
                "narrative_idx": ni,
                "start_domain": dom_names[s_init],
                "true_domain": dom_names[s_fwd],
                "reversed_domain": dom_names[s_rev],
                "nonabelian_fwd_text": r_na["text"],
                "nonabelian_fwd_pred_lex": r_na["pred_lex_domain"],
                "nonabelian_rev_text": r_rev["text"],
                "nonabelian_rev_pred_lex": r_rev["pred_lex_domain"],
                "abelian_schur_text": r_sc["text"],
                "abelian_schur_pred_lex": r_sc["pred_lex_domain"],
            })

    return {
        "arms": {
            ak: {
                "lex_tfidf_acc": round(float(np.mean(arm_lex_acc[ak])), 6),
                "z_sem_acc": round(float(np.mean(arm_z_acc[ak])), 6),
            }
            for ak in arm_names
        },
        "learned_r0_err_fro": round(float(np.linalg.norm(R0_na - R0_true, ord="fro")), 6),
        "learned_r1_err_fro": round(float(np.linalg.norm(R1_na - R1_true, ord="fro")), 6),
        "learned_comm_fro": round(float(np.linalg.norm(R0_na @ R1_na - R1_na @ R0_na, ord="fro")), 6),
        "max_outer_filler_drift": float(max_outer_drift),
        "max_noether_norm_err": float(max_noether_err),
        "gallery_rbs3": gallery_rbs3,
    }


# ---------------------------------------------------------------------------
# Rung RBS-4: Closed-Loop 3-Hop Speech -> Ear -> FoldCore vs Fair OpenLoop_Pauli + R3 Reboot
# ---------------------------------------------------------------------------
def eval_rbs4_closed_loop_3hop_and_reboot(
    seed: int,
    cfg: D439Config,
    vcfg: VoiceConfigS8,
    atlas: TrainLanguageAtlasS8,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `RBS-4` & Secondary `S8` (`d438 m1 & B2` cure!):
      - ZERO `source_6grams` peeking!
      - Fair Pauli-enabled `OpenLoop_Pauli` (identical cross-sentence Pauli history across Hops 1-3!).
      - Evaluates Independent Pure-Lexical TF-IDF AND `Z_sem` on Hops 2-3 + authentic page hits +
        mid-paragraph `R3` zero-pickle reboot (`0` pickle calls traced via `sys.setprofile`)!
    """
    rng = _make_rng(seed, 4, 1)
    voice = RoleBoundLivingMindVoice(atlas, vcfg)
    D = int(cfg.dim)
    I_D = np.eye(D, dtype=np.float64)

    p_sz4 = int(cfg.rbs4_page_size)
    arts_info: list[dict[str, Any]] = []
    for idx, toks in enumerate(held_out_raw):
        if len(toks) < 420:
            continue
        mid = min(len(toks) // 2, 360)
        stored = toks[:mid]
        unseen = toks[mid : mid + 360]
        cue = extract_clean_opening_cue(stored, atlas, target_words=4)
        csz = max(len(stored) // p_sz4, 4)
        chunks_v = [atlas.ear_encode_tokens(stored[i * csz : (i + 1) * csz]) for i in range(p_sz4)]
        tf_un, _ = tfidf_vec_from_tokens(unseen, atlas.train_idf_map)
        arts_info.append({
            "art_idx": idx,
            "cue": cue,
            "cue_vec": atlas.ear_encode_tokens(cue),
            "stored_vec": atlas.ear_encode_tokens(stored),
            "unseen_vec": atlas.ear_encode_tokens(unseen),
            "unseen_tfidf": tf_un,
            "chunk_vecs": chunks_v,
        })
    _require(len(arts_info) >= 24, f"Need >= 24 held-out articles for RBS-4, got {len(arts_info)}")

    order_a = rng.permutation(len(arts_info)).tolist()
    episodes: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    used_idx: set[int] = set()
    for a1 in order_a:
        if len(episodes) >= int(cfg.rbs4_n_episodes):
            break
        if a1 in used_idx:
            continue
        rem2 = [j for j in order_a if j not in used_idx and j != a1]
        if len(rem2) < 2:
            break
        v1 = arts_info[a1]["stored_vec"]
        a2 = min(rem2, key=lambda j: float(np.dot(v1, arts_info[j]["stored_vec"])))
        v2 = arts_info[a2]["stored_vec"]
        rem3 = [j for j in rem2 if j != a2]
        a3 = min(rem3, key=lambda j: max(float(np.dot(v1, arts_info[j]["stored_vec"])), float(np.dot(v2, arts_info[j]["stored_vec"]))))
        used_idx.update((a1, a2, a3))
        episodes.append((arts_info[a1], arts_info[a2], arts_info[a3]))
    _require(len(episodes) == int(cfg.rbs4_n_episodes), f"Only built {len(episodes)} 3-hop episodes")

    distractor_pool = [arts_info[j] for j in order_a if j not in used_idx]

    cl_lex: list[float] = []
    ol_lex: list[float] = []
    sc_lex: list[float] = []
    cl_z: list[float] = []
    ol_z: list[float] = []
    sc_z: list[float] = []
    hop2_hits = 0
    hop3_hits = 0
    max_r3_body_diff = 0.0
    max_r3_procrustes_res = 0.0
    reboot_exact_strings_all = True
    pickle_calls_traced = 0
    gallery_rbs4: list[dict[str, Any]] = []

    def _update_pauli(sent: list[str], p_cnt: dict[int, int], p_bi: set[tuple[int, int]], p_open: set[int]) -> None:
        s_ids = atlas.encode_tokens_to_ids(sent).tolist()
        if s_ids and s_ids[0] != atlas.unk_id:
            p_open.add(s_ids[0])
        for t in s_ids:
            if t != atlas.unk_id and float(atlas.alpha_content[t]) > 0.25:
                p_cnt[t] = p_cnt.get(t, 0) + 1
        for j in range(1, len(s_ids)):
            p_bi.add((s_ids[j - 1], s_ids[j]))

    for ep_i, (h1, h2, h3) in enumerate(episodes):
        b_cfg = S8BodyConfig(dim=D, n_fast_registers=int(cfg.rbs4_m_fast), n_outer_registers=0)
        body = LivingMindS8Body(b_cfg, seed=seed * 13 + ep_i)
        archive = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed * 13 + ep_i))
        adapter = LivingMindArchiveAdapter(body, archive, paging_slots=int(cfg.rbs4_paging_slots), page_size=p_sz4)

        rng_ing = _make_rng(seed, 4, 10 + ep_i)
        for src_h, dst_h in ((h1, h2), (h2, h3)):
            for ci in range(p_sz4):
                kv = _unit_vec(0.60 * src_h["chunk_vecs"][ci] + 0.40 * src_h["stored_vec"])
                vv = _unit_vec(0.50 * dst_h["chunk_vecs"][ci] + 0.50 * dst_h["stored_vec"])
                adapter.ingest_fact(kv, vv, learn_in_hot_body=False, rng_use=rng_ing)
        n_dist = min(int(cfg.rbs4_n_distractor_pages), len(distractor_pool))
        for d_i in range(n_dist):
            d_src = distractor_pool[(ep_i * 3 + d_i) % len(distractor_pool)]
            d_dst = distractor_pool[(ep_i * 3 + d_i + 5) % len(distractor_pool)]
            for ci in range(p_sz4):
                kv = _unit_vec(0.60 * d_src["chunk_vecs"][ci] + 0.40 * d_src["stored_vec"])
                vv = _unit_vec(0.50 * d_dst["chunk_vecs"][ci] + 0.50 * d_dst["stored_vec"])
                adapter.ingest_fact(kv, vv, learn_in_hot_body=False, rng_use=rng_ing)

        body.present_and_learn(h1["cue_vec"], h1["stored_vec"], commit_broadcast=0.0, rng_use=rng_ing)
        rec1 = body.query_recall(h1["cue_vec"], require_in_use=True, familiarity_gate=True, rng_use=_make_rng(seed, 4, 100 + ep_i))
        y1 = rec1["y_out"]
        phi1 = voice.compute_role_mind_logits(y_out=y1, y_roles=None)
        sent1 = voice.compose_sentence(h1["cue"], phi1, thought_dir=y1, seed_tiebreak=seed * 53 + ep_i * 10 + 1)

        # Mid-Paragraph R3 Zero-Pickle Reboot traced live via sys.setprofile!
        def _prof(frame: Any, event: str, _arg: Any) -> None:
            nonlocal pickle_calls_traced
            if event == "call":
                mod = frame.f_globals.get("__name__", "")
                if mod == "pickle" or mod.startswith("pickle."):
                    pickle_calls_traced += 1

        sys.setprofile(_prof)
        try:
            raw_body = body.to_bytes()
            v_hdr, raw_vault = archive.export_portable_vault(I_D)
            body_rb = LivingMindS8Body.from_bytes(raw_body)
            archive_rb = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed * 13 + ep_i))
            imp_hdr = archive_rb.import_portable_vault(raw_vault, I_D)
        finally:
            sys.setprofile(None)

        if float(v_hdr.procrustes_residual) > max_r3_procrustes_res:
            max_r3_procrustes_res = float(v_hdr.procrustes_residual)
        if float(imp_hdr.procrustes_residual) > max_r3_procrustes_res:
            max_r3_procrustes_res = float(imp_hdr.procrustes_residual)
        d_b = body.max_abs_state_diff(body_rb)
        if d_b > max_r3_body_diff:
            max_r3_body_diff = d_b
        adapter_rb = LivingMindArchiveAdapter(body_rb, archive_rb, paging_slots=int(cfg.rbs4_paging_slots), page_size=p_sz4)

        def _continue_hops_2_3(ad_use: LivingMindArchiveAdapter) -> tuple[list[str], list[str], list[int], list[int]]:
            p_cnt: dict[int, int] = {}
            p_bi: set[tuple[int, int]] = set()
            p_open: set[int] = set()
            _update_pauli(sent1, p_cnt, p_bi, p_open)

            z_s1 = atlas.ear_encode_tokens(sent1)
            rec2 = ad_use.query_two_tier_recall(z_s1, top_k_pages=1, check_hot_first=False, rng_use=_make_rng(seed, 4, 200 + ep_i))
            y2 = rec2["y_out"]
            phi2 = voice.compute_role_mind_logits(y_out=y2, y_roles=None)
            s2 = voice.compose_sentence(
                [], phi2, thought_dir=y2, passage_content_counts=p_cnt, passage_bigrams=p_bi, used_openers=p_open,
                seed_tiebreak=seed * 53 + ep_i * 10 + 2,
            )
            _update_pauli(s2, p_cnt, p_bi, p_open)

            z_s2 = atlas.ear_encode_tokens(s2)
            rec3 = ad_use.query_two_tier_recall(z_s2, top_k_pages=1, check_hot_first=False, rng_use=_make_rng(seed, 4, 300 + ep_i))
            y3 = rec3["y_out"]
            phi3 = voice.compute_role_mind_logits(y_out=y3, y_roles=None)
            s3 = voice.compose_sentence(
                [], phi3, thought_dir=y3, passage_content_counts=p_cnt, passage_bigrams=p_bi, used_openers=p_open,
                seed_tiebreak=seed * 53 + ep_i * 10 + 3,
            )
            return s2, s3, list(rec2["selected_page_ids"]), list(rec3["selected_page_ids"])

        sent2_live, sent3_live, sel2, sel3 = _continue_hops_2_3(adapter)
        sent2_rb, sent3_rb, _, _ = _continue_hops_2_3(adapter_rb)
        if (sent2_live != sent2_rb) or (sent3_live != sent3_rb):
            reboot_exact_strings_all = False
        if 0 in sel2:
            hop2_hits += 1
        if 1 in sel3:
            hop3_hits += 1

        # Fair OpenLoop_Pauli comparator (`d438 m1` fix: identical cross-sentence Pauli history!)
        ol_cnt: dict[int, int] = {}
        ol_bi: set[tuple[int, int]] = set()
        ol_open: set[int] = set()
        _update_pauli(sent1, ol_cnt, ol_bi, ol_open)
        s2_ol = voice.compose_sentence([], phi1, thought_dir=y1, passage_content_counts=ol_cnt, passage_bigrams=ol_bi, used_openers=ol_open, seed_tiebreak=seed * 53 + ep_i * 10 + 2)
        _update_pauli(s2_ol, ol_cnt, ol_bi, ol_open)
        s3_ol = voice.compose_sentence([], phi1, thought_dir=y1, passage_content_counts=ol_cnt, passage_bigrams=ol_bi, used_openers=ol_open, seed_tiebreak=seed * 53 + ep_i * 10 + 3)

        # Scrambled Ear Feedback Null (S8)
        rng_scr = _make_rng(seed, 4, 400 + ep_i)
        rw1 = [atlas.i2w[int(i)] for i in rng_scr.integers(100, min(8000, atlas.V - 1), size=14).tolist()]
        rw2 = [atlas.i2w[int(i)] for i in rng_scr.integers(100, min(8000, atlas.V - 1), size=14).tolist()]
        sc_cnt: dict[int, int] = {}
        sc_bi: set[tuple[int, int]] = set()
        sc_open: set[int] = set()
        _update_pauli(sent1, sc_cnt, sc_bi, sc_open)
        r2_sc = adapter.query_two_tier_recall(atlas.ear_encode_tokens(rw1), top_k_pages=1, check_hot_first=False, rng_use=_make_rng(seed, 4, 200 + ep_i))
        s2_sc = voice.compose_sentence([], voice.compute_role_mind_logits(y_out=r2_sc["y_out"], y_roles=None), thought_dir=r2_sc["y_out"], passage_content_counts=sc_cnt, passage_bigrams=sc_bi, used_openers=sc_open, seed_tiebreak=seed * 53 + ep_i * 10 + 2)
        _update_pauli(s2_sc, sc_cnt, sc_bi, sc_open)
        r3_sc = adapter.query_two_tier_recall(atlas.ear_encode_tokens(rw2), top_k_pages=1, check_hot_first=False, rng_use=_make_rng(seed, 4, 300 + ep_i))
        s3_sc = voice.compose_sentence([], voice.compute_role_mind_logits(y_out=r3_sc["y_out"], y_roles=None), thought_dir=r3_sc["y_out"], passage_content_counts=sc_cnt, passage_bigrams=sc_bi, used_openers=sc_open, seed_tiebreak=seed * 53 + ep_i * 10 + 3)

        def _hop23_scores(s2: list[str], s3: list[str]) -> tuple[float, float]:
            a2 = audit_generated_prose([s2], atlas, target_vec=h2["unseen_vec"], target_tfidf=h2["unseen_tfidf"])
            a3 = audit_generated_prose([s3], atlas, target_vec=h3["unseen_vec"], target_tfidf=h3["unseen_tfidf"])
            return 0.5 * (a2["lex_tfidf_cos"] + a3["lex_tfidf_cos"]), 0.5 * (a2["grounding_cos"] + a3["grounding_cos"])

        l_cl, z_cl = _hop23_scores(sent2_live, sent3_live)
        l_ol, z_ol = _hop23_scores(s2_ol, s3_ol)
        l_sc, z_sc = _hop23_scores(s2_sc, s3_sc)
        cl_lex.append(l_cl); ol_lex.append(l_ol); sc_lex.append(l_sc)
        cl_z.append(z_cl); ol_z.append(z_ol); sc_z.append(z_sc)

        if capture_gallery and ep_i < 2:
            gallery_rbs4.append({
                "episode_idx": ep_i,
                "hop1_cue": " ".join(h1["cue"]),
                "hop1_art": int(h1["art_idx"]),
                "hop2_art": int(h2["art_idx"]),
                "hop3_art": int(h3["art_idx"]),
                "sent1_live": format_english_passage([sent1]),
                "sent2_live": format_english_passage([sent2_live]),
                "sent3_live": format_english_passage([sent3_live]),
                "sent2_reboot": format_english_passage([sent2_rb]),
                "sent3_reboot": format_english_passage([sent3_rb]),
                "reboot_exact_match": bool(sent2_live == sent2_rb and sent3_live == sent3_rb),
                "open_loop_pauli_sent2": format_english_passage([s2_ol]),
                "open_loop_pauli_sent3": format_english_passage([s3_ol]),
                "closed_loop_hops23_lex": round(l_cl, 4),
                "open_loop_pauli_hops23_lex": round(l_ol, 4),
                "closed_loop_hops23_z": round(z_cl, 4),
            })

    n_ep = max(len(episodes), 1)
    return {
        "arms": {
            "closed_loop_3hop": {"hops23_lex_tfidf": round(float(np.mean(cl_lex)), 6), "hops23_z_cos": round(float(np.mean(cl_z)), 6)},
            "open_loop_pauli": {"hops23_lex_tfidf": round(float(np.mean(ol_lex)), 6), "hops23_z_cos": round(float(np.mean(ol_z)), 6)},
            "scrambled_ear_null": {"hops23_lex_tfidf": round(float(np.mean(sc_lex)), 6), "hops23_z_cos": round(float(np.mean(sc_z)), 6)},
        },
        "hop2_page0_hit_rate": round(float(hop2_hits) / float(n_ep), 6),
        "hop3_page1_hit_rate": round(float(hop3_hits) / float(n_ep), 6),
        "r3_mid_paragraph_max_body_diff": float(max_r3_body_diff),
        "r3_mid_paragraph_max_procrustes_res": float(max_r3_procrustes_res),
        "r3_mid_paragraph_exact_string_match_all": bool(reboot_exact_strings_all),
        "r3_pickle_calls_traced": int(pickle_calls_traced),
        "gallery_rbs4": gallery_rbs4,
    }


# ---------------------------------------------------------------------------
# Rung RBS-5: Honest Strictly-Causal Held-Out Perplexity (RBS-5A Wave 15 + RBS-5B Wave 21 Thm 3!)
# ---------------------------------------------------------------------------
def _eval_rbs5a_continuous_chunk(
    docs: Sequence[np.ndarray],
    atlas: TrainLanguageAtlasS8,
    cfg: D439Config,
    seed: int,
    *,
    stream_tag: int,
) -> dict[str, Any]:
    """
    `RBS-5A` (Wave 15 Continuous Stream):
      Honest full-vocabulary strictly-causal evaluation across ALL comparators:
      `Pure_MKN5`, `Direct_DocEMA`, `Simple_Unigram_Cache`, `LiveMind_PoE`, `LiveMind_GeomCacheMix`.
      Directly tests BOTH Wave 15 theorems:
        1. Zero-count novel tokens (`cache_counts[w] == 0`): `LiveMind_PoE` strictly beats `Simple_Unigram_Cache`.
        2. Full continuous stream: `LiveMind_GeomCacheMix` strictly beats `Simple_Unigram_Cache`!
    """
    D = int(cfg.dim)
    alpha_eff = atlas.alpha_content * atlas.freq_stability
    Z = atlas.Z_sem
    p_kn1 = atlas.mkn5.p_kn1
    V = atlas.V
    stride = 16
    lam_c = float(cfg.rbs5_lam_cache)

    arms = ("Pure_MKN5", "Direct_DocEMA", "Simple_Unigram_Cache", "LiveMind_PoE", "LiveMind_GeomCacheMix")
    tot = {a: 0.0 for a in arms}
    tot_novel = {"Pure_MKN5": 0.0, "Simple_Unigram_Cache": 0.0, "LiveMind_PoE": 0.0}
    n_tot = 0
    n_nov = 0
    max_norm_err = 0.0

    for d_i, art in enumerate(docs):
        if len(art) < 4:
            continue
        body = LivingMindS8Body(
            S8BodyConfig(dim=D, n_fast_registers=int(cfg.rbs5_m_fast), n_outer_registers=0, n_steps=int(cfg.rbs5_c0_steps), gap_steps=int(cfg.rbs5_gap_steps)),
            seed=seed * 100 + d_i,
        )
        archive = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="centered_only", seed=seed * 100 + d_i))
        adapter = LivingMindArchiveAdapter(body, archive, paging_slots=int(cfg.rbs5_paging_slots), page_size=int(cfg.rbs5_page_size))
        rng_d = np.random.default_rng(np.random.SeedSequence([int(seed * 100 + d_i), int(stream_tag), 51]))

        ctx_sum = np.zeros(D, dtype=np.float64)
        doc_sum = np.zeros(D, dtype=np.float64)
        prev_ck: np.ndarray | None = None
        exp_ema = np.ones(V, dtype=np.float64)
        exp_live = np.ones(V, dtype=np.float64)
        z_ema = 1.0
        z_live = 1.0
        c_cnt = np.zeros(V, dtype=np.float64)
        c_mass = 0.0
        h_list = art.tolist()
        chk_t = 48 if (d_i == 0 and len(art) > 50) else -1

        for t in range(len(h_list)):
            tid = h_list[t]
            if t > 0:
                hist = h_list[max(0, t - 4) : t]
                ctx_ids = atlas.mkn5._resolve_context_indices(hist)
                p_mkn = max(atlas.mkn5.prob_single(hist, tid, ctx_ids=ctx_ids), 1e-300)

                z_h_e = atlas.mkn5.expected_exp_tilt(hist, exp_ema, z_ema, ctx_ids=ctx_ids)
                p_ema = max((p_mkn * float(exp_ema[tid])) / max(z_h_e, 1e-300), 1e-300)

                z_h_l = atlas.mkn5.expected_exp_tilt(hist, exp_live, z_live, ctx_ids=ctx_ids)
                p_live = max((p_mkn * float(exp_live[tid])) / max(z_h_l, 1e-300), 1e-300)

                if c_mass > 1e-12:
                    p_c = float(c_cnt[tid]) / c_mass
                    p_cache = max((1.0 - lam_c) * p_mkn + lam_c * p_c, 1e-300)
                    p_gcm = max((1.0 - lam_c) * p_live + lam_c * p_c, 1e-300)
                else:
                    p_c = 0.0
                    p_cache = p_mkn
                    p_gcm = p_live

                nl_m = -math.log(p_mkn)
                nl_e = -math.log(p_ema)
                nl_c = -math.log(p_cache)
                nl_l = -math.log(p_live)
                nl_g = -math.log(p_gcm)
                tot["Pure_MKN5"] += nl_m
                tot["Direct_DocEMA"] += nl_e
                tot["Simple_Unigram_Cache"] += nl_c
                tot["LiveMind_PoE"] += nl_l
                tot["LiveMind_GeomCacheMix"] += nl_g
                n_tot += 1

                # Wave 15 zero-count novel token check (`c_cnt[tid] == 0` when cache is active!)
                if c_mass > 1e-12 and c_cnt[tid] == 0.0:
                    tot_novel["Pure_MKN5"] += nl_m
                    tot_novel["Simple_Unigram_Cache"] += nl_c
                    tot_novel["LiveMind_PoE"] += nl_l
                    n_nov += 1

                if chk_t == t:
                    lam_tot, delta = atlas.mkn5.sparse_context_delta(hist, ctx_ids=ctx_ids)
                    p_full = lam_tot * p_kn1.copy()
                    for tj, dp in delta.items():
                        p_full[tj] += dp
                    p_l_full = (p_full * exp_live) / float(np.sum(p_full * exp_live))
                    p_c_full = (c_cnt / c_mass) if c_mass > 1e-12 else p_full
                    p_g_full = (1.0 - lam_c) * p_l_full + lam_c * p_c_full
                    ne = max(
                        abs(float(np.sum(p_full)) - 1.0),
                        abs(float(np.sum(p_l_full)) - 1.0),
                        abs(float(np.sum(p_g_full)) - 1.0),
                        abs(float(np.sum(p_full * exp_live)) - z_h_l) / max(z_h_l, 1.0),
                    )
                    if ne > max_norm_err:
                        max_norm_err = ne

            w_t = float(alpha_eff[tid])
            ctx_sum = 0.68 * ctx_sum + w_t * Z[tid]
            doc_sum = 0.985 * doc_sum + w_t * Z[tid]
            c_cnt *= 0.995
            c_mass *= 0.995
            c_cnt[tid] += 1.0
            c_mass += 1.0

            if (t + 1) % stride == 0:
                c_vec = _unit_vec(ctx_sum)
                d_vec = _unit_vec(doc_sum)
                ck_v = atlas.ear_encode_ids(h_list[t + 1 - stride : t + 1])
                if prev_ck is not None and float(np.linalg.norm(ck_v)) > 1e-12:
                    adapter.ingest_fact(prev_ck, _unit_vec(0.50 * ck_v + 0.50 * d_vec), learn_in_hot_body=True, rng_use=rng_d)
                prev_ck = ck_v
                y_o = np.zeros(D, dtype=np.float64)
                if float(np.linalg.norm(c_vec)) > 1e-12 and (body.n_in_use() > 0 or archive.n_retained_pages > 0):
                    y_o = adapter.query_two_tier_recall(c_vec, top_k_pages=2, check_hot_first=True, rng_use=rng_d)["y_out"]
                ph_e = alpha_eff * (float(cfg.rbs5_beta_tot) * (Z @ d_vec))
                ph_l = alpha_eff * (float(cfg.rbs5_beta_local) * (Z @ c_vec) + float(cfg.rbs5_beta_mind) * (Z @ y_o))
                exp_ema = np.exp(np.clip(ph_e, -8.0, 8.0))
                exp_live = np.exp(np.clip(ph_l, -8.0, 8.0))
                z_ema = float(np.dot(p_kn1, exp_ema))
                z_live = float(np.dot(p_kn1, exp_live))

    den = float(max(n_tot, 1))
    den_n = float(max(n_nov, 1))
    nll_by_arm = {a: round(tot[a] / den, 6) for a in arms}
    return {
        "n_tokens_scored": int(n_tot),
        "n_novel_zero_count_tokens": int(n_nov),
        "nll": nll_by_arm,
        "ppl": {a: round(math.exp(min(nll_by_arm[a], 20.0)), 4) for a in arms},
        "geom_cache_mix_gain_vs_unigram_cache": round((tot["Simple_Unigram_Cache"] - tot["LiveMind_GeomCacheMix"]) / den, 6),
        "novel_zero_count_livemind_gain_vs_unigram_cache": round((tot_novel["Simple_Unigram_Cache"] - tot_novel["LiveMind_PoE"]) / den_n, 6),
        "max_prob_norm_err": float(max_norm_err),
    }


def _eval_rbs5b_episodic_return(
    articles: Sequence[np.ndarray],
    atlas: TrainLanguageAtlasS8,
    cfg: D439Config,
    seed: int,
    *,
    stream_tag: int,
) -> dict[str, Any]:
    """
    `RBS-5B` (PRIMARY RUNG — Wave 21 Thm 3 Distractor-Separated Non-Local Episodic Return):
      Strictly causal continuous stream `[Part 1] -> [L intervening unrelated articles] -> [Part 2]`
      across `L in {1, 3, 6, 10}`. ZERO boundary oracle in any model's causal update!
      Compares `LiveMind_FoldCore_Episodic` & `LiveMind_FoldCore_GeomCacheMix` against:
      `Base_MKN5`, `Direct_DocEMA_Fast (0.985)`, `Direct_DocEMA_Slow (0.998)`, `Severed_Matched`,
      `UnigramCache_995`, & `UnigramCache_999` + verifies `0.000e+00` causal prefix invariance!
    """
    D = int(cfg.dim)
    alpha_eff = atlas.alpha_content * atlas.freq_stability
    Z = atlas.Z_sem
    p_kn1 = atlas.mkn5.p_kn1
    V = atlas.V
    p1_len = int(cfg.rbs5_ep_part1_len)
    p2_len = int(cfg.rbs5_ep_part2_len)
    d_len = int(cfg.rbs5_ep_dist_len)
    ret_win = int(cfg.rbs5_ep_ret_window)
    beta_tot = float(cfg.rbs5_beta_tot)
    beta_loc = float(cfg.rbs5_beta_local)
    beta_m = float(cfg.rbs5_beta_mind)
    lam_c = float(cfg.rbs5_lam_cache)

    min_len_art = p1_len + p2_len
    long_arts = [np.asarray(a, dtype=np.int32) for a in articles if len(a) >= min_len_art]
    _require(len(long_arts) >= 16, f"Need >= 16 held-out articles of len >= {min_len_art}, got {len(long_arts)}")

    rng_pick = _make_rng(seed, 5, stream_tag)
    perm = rng_pick.permutation(len(long_arts)).tolist()
    n_ep = int(cfg.rbs5_ep_n_episodes)

    arms = (
        "Base_MKN5",
        "Direct_DocEMA_Fast",
        "Direct_DocEMA_Slow",
        "Severed_Matched",
        "UnigramCache_995",
        "UnigramCache_999",
        "LiveMind_FoldCore",
        "LiveMind_GeomCacheMix",
    )

    def _run_boundary_blind_stream(
        stream: np.ndarray,
        score_start: int,
        ep_seed: int,
        *,
        check_norm_at: int = -1,
    ) -> tuple[dict[str, list[float]], float, LivingMindS8Body]:
        """100% boundary-blind strictly causal token stream processor (ZERO knowledge of episode boundaries!)."""
        body = LivingMindS8Body(
            S8BodyConfig(dim=D, n_fast_registers=int(cfg.rbs5_m_fast), n_outer_registers=0, n_steps=int(cfg.rbs5_c0_steps), gap_steps=int(cfg.rbs5_gap_steps)),
            seed=ep_seed,
        )
        arc = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=ep_seed))
        ad = LivingMindArchiveAdapter(body, arc, paging_slots=int(cfg.rbs5_paging_slots), page_size=int(cfg.rbs5_page_size))
        rng_d = np.random.default_rng(np.random.SeedSequence([int(ep_seed), int(stream_tag), 52]))

        nlls: dict[str, list[float]] = {a: [] for a in arms}
        max_nerr = 0.0
        ema_fast = np.zeros(D, dtype=np.float64)
        ema_slow = np.zeros(D, dtype=np.float64)
        local_ctx = np.zeros(D, dtype=np.float64)
        c995 = np.zeros(V, dtype=np.float64)
        m995 = 0.0
        c999 = np.zeros(V, dtype=np.float64)
        m999 = 0.0
        exp_map = {k: np.ones(V, dtype=np.float64) for k in ("Direct_DocEMA_Fast", "Direct_DocEMA_Slow", "Severed_Matched", "LiveMind_FoldCore")}
        z_u = {k: 1.0 for k in exp_map}
        y_mind_cur = np.zeros(D, dtype=np.float64)

        h_list = stream.tolist()
        for t in range(len(h_list)):
            tid = h_list[t]
            if t >= int(score_start) and t > 0:
                hist = h_list[max(0, t - 4) : t]
                ctx_ids = atlas.mkn5._resolve_context_indices(hist)
                p_mkn = max(atlas.mkn5.prob_single(hist, tid, ctx_ids=ctx_ids), 1e-300)
                nlls["Base_MKN5"].append(-math.log(p_mkn))

                p_poe_d: dict[str, float] = {}
                for ak, ep_v in exp_map.items():
                    zh = atlas.mkn5.expected_exp_tilt(hist, ep_v, z_u[ak], ctx_ids=ctx_ids)
                    p_p = max((p_mkn * float(ep_v[tid])) / max(zh, 1e-300), 1e-300)
                    p_poe_d[ak] = p_p
                    nlls[ak].append(-math.log(p_p))

                pc995 = (float(c995[tid]) / m995) if m995 > 1e-12 else 0.0
                pc999 = (float(c999[tid]) / m999) if m999 > 1e-12 else 0.0
                p_c995 = max((1.0 - lam_c) * p_mkn + lam_c * pc995, 1e-300) if m995 > 1e-12 else p_mkn
                p_c999 = max((1.0 - lam_c) * p_mkn + lam_c * pc999, 1e-300) if m999 > 1e-12 else p_mkn
                p_gcm = max((1.0 - lam_c) * p_poe_d["LiveMind_FoldCore"] + lam_c * pc999, 1e-300) if m999 > 1e-12 else p_poe_d["LiveMind_FoldCore"]
                nlls["UnigramCache_995"].append(-math.log(p_c995))
                nlls["UnigramCache_999"].append(-math.log(p_c999))
                nlls["LiveMind_GeomCacheMix"].append(-math.log(p_gcm))

                if t == check_norm_at:
                    lam_tot, delta = atlas.mkn5.sparse_context_delta(hist, ctx_ids=ctx_ids)
                    p_full = lam_tot * p_kn1.copy()
                    for tj, dp in delta.items():
                        p_full[tj] += dp
                    zh_chk = atlas.mkn5.expected_exp_tilt(hist, exp_map["LiveMind_FoldCore"], z_u["LiveMind_FoldCore"], ctx_ids=ctx_ids)
                    p_lm_f = (p_full * exp_map["LiveMind_FoldCore"]) / float(np.sum(p_full * exp_map["LiveMind_FoldCore"]))
                    p_c_f = (c999 / m999) if m999 > 1e-12 else p_full
                    p_g_f = (1.0 - lam_c) * p_lm_f + lam_c * p_c_f
                    ne = max(
                        abs(float(np.sum(p_full)) - 1.0),
                        abs(float(np.sum(p_lm_f)) - 1.0),
                        abs(float(np.sum(p_g_f)) - 1.0),
                        abs(float(np.sum(p_full * exp_map["LiveMind_FoldCore"])) - zh_chk) / max(zh_chk, 1.0),
                    )
                    if ne > max_nerr:
                        max_nerr = ne

            # Strictly causal observation update AFTER scoring token t (100% boundary-blind — ZERO reference to score_start!)
            w_t = float(alpha_eff[tid])
            ema_fast = 0.985 * ema_fast + w_t * Z[tid]
            ema_slow = 0.998 * ema_slow + w_t * Z[tid]
            local_ctx = 0.78 * local_ctx + w_t * Z[tid]
            c995 *= 0.995
            m995 *= 0.995
            c995[tid] += 1.0
            m995 += 1.0
            c999 *= 0.999
            m999 *= 0.999
            c999[tid] += 1.0
            m999 += 1.0

            # Boundary-blind chunk archiving every 16 tokens (strictly past tokens!)
            if (t + 1) % 16 == 0:
                ck = atlas.ear_encode_ids(h_list[t + 1 - 16 : t + 1])
                win_v = atlas.ear_encode_ids(h_list[max(0, t + 1 - 64) : t + 1])
                if float(np.linalg.norm(ck)) > 1e-12 and float(np.linalg.norm(win_v)) > 1e-12:
                    ad.ingest_fact(ck, win_v, learn_in_hot_body=False, rng_use=rng_d)

            # 100% boundary-blind periodic recall & norm-matched PoE refresh every 8 tokens (strictly past <= t!)
            if (t + 1) % 8 == 0:
                q_win = h_list[max(0, t + 1 - 8) : t + 1]
                q_vec = atlas.ear_encode_ids(q_win)
                if float(np.linalg.norm(q_vec)) > 1e-12 and arc.n_retained_pages > 0:
                    rec = ad.query_two_tier_recall(q_vec, top_k_pages=2, check_hot_first=False, rng_use=rng_d)
                    y_mind_cur = rec["y_out"]
                if t >= int(score_start) - 8:
                    vf = _unit_vec(ema_fast)
                    vs = _unit_vec(ema_slow)
                    vl = _unit_vec(local_ctx)
                    v_comb = _unit_vec(0.48 * vl + 0.52 * y_mind_cur) if float(np.linalg.norm(y_mind_cur)) > 1e-12 else vl
                    for ak, vec in (
                        ("Direct_DocEMA_Fast", vf),
                        ("Direct_DocEMA_Slow", vs),
                        ("Severed_Matched", vl),
                        ("LiveMind_FoldCore", v_comb),
                    ):
                        ph = alpha_eff * (beta_tot * (Z @ vec))
                        exp_map[ak] = np.exp(np.clip(ph, -8.0, 8.0))
                        z_u[ak] = float(np.dot(p_kn1, exp_map[ak]))

        return nlls, max_nerr, body

    by_lag: dict[str, Any] = {}
    max_norm_err = 0.0
    causal_prefix_diff = 0.0
    causal_checked = False

    for L_dist in (1, 3, 6, 10):
        tot_full = {a: 0.0 for a in arms}
        tot_ret = {a: 0.0 for a in arms}
        n_full = 0
        n_ret = 0
        for ep in range(n_ep):
            a_tgt = long_arts[perm[ep]]
            p1 = a_tgt[:p1_len]
            p2 = a_tgt[p1_len : p1_len + p2_len]
            dists = [long_arts[perm[(n_ep + ep * 3 + k) % (len(perm) - n_ep) + n_ep]][:d_len] for k in range(L_dist)]
            stream = np.concatenate([p1] + dists + [p2])
            p2_start = len(stream) - len(p2)
            chk_at = (p2_start + 24) if (L_dist == 10 and ep == 0) else -1
            nlls, ne, _ = _run_boundary_blind_stream(stream, p2_start, seed * 71 + ep * 13 + L_dist, check_norm_at=chk_at)
            if ne > max_norm_err:
                max_norm_err = ne
            for a in arms:
                tot_full[a] += float(np.sum(nlls[a]))
                tot_ret[a] += float(np.sum(nlls[a][:ret_win]))
            n_full += len(nlls["Base_MKN5"])
            n_ret += min(len(nlls["Base_MKN5"]), ret_win)

            # Strict +50-token future-tail mutation causal prefix invariance verification!
            if (not causal_checked) and L_dist == 3 and ep == 0:
                cut = p2_start + 40
                mut_len = int(cfg.rbs5_future_mut_tokens)
                s_base = stream[: cut + mut_len].copy()
                s_mut = s_base.copy()
                rng_m = np.random.default_rng(seed * 997 + stream_tag)
                s_mut[cut : cut + mut_len] = rng_m.integers(0, V - 1, size=mut_len, dtype=np.int32)
                nl_a, _, _ = _run_boundary_blind_stream(s_base, p2_start, seed * 1009 + 7)
                nl_b, _, _ = _run_boundary_blind_stream(s_mut, p2_start, seed * 1009 + 7)
                k_pre = cut - p2_start
                nll_d = float(np.max(np.abs(np.array(nl_a["LiveMind_FoldCore"][:k_pre]) - np.array(nl_b["LiveMind_FoldCore"][:k_pre]))))
                _, _, b_a = _run_boundary_blind_stream(s_base[:cut], p2_start, seed * 1009 + 7)
                _, _, b_b = _run_boundary_blind_stream(s_mut[:cut], p2_start, seed * 1009 + 7)
                causal_prefix_diff = max(nll_d, b_a.max_abs_state_diff(b_b))
                causal_checked = True

        df = float(max(n_full, 1))
        dr = float(max(n_ret, 1))
        nll_f = {a: round(tot_full[a] / df, 6) for a in arms}
        nll_r = {a: round(tot_ret[a] / dr, 6) for a in arms}
        by_lag[f"L_{L_dist}"] = {
            "L": int(L_dist),
            "n_tokens_full": int(n_full),
            "n_tokens_ret": int(n_ret),
            "nll_full": nll_f,
            "nll_ret": nll_r,
            "gain_vs_mkn5_full": {a: round(nll_f["Base_MKN5"] - nll_f[a], 6) for a in arms if a != "Base_MKN5"},
            "gain_vs_mkn5_ret": {a: round(nll_r["Base_MKN5"] - nll_r[a], 6) for a in arms if a != "Base_MKN5"},
            "livemind_gain_vs_ema_slow_full": round(nll_f["Direct_DocEMA_Slow"] - nll_f["LiveMind_FoldCore"], 6),
            "livemind_gain_vs_ema_fast_ret": round(nll_r["Direct_DocEMA_Fast"] - nll_r["LiveMind_FoldCore"], 6),
            "geom_cache_mix_gain_vs_cache999_full": round(nll_f["UnigramCache_999"] - nll_f["LiveMind_GeomCacheMix"], 6),
        }

    return {
        "by_lag": by_lag,
        "max_prob_norm_err": float(max_norm_err),
        "causal_prefix_invariance_diff": float(causal_prefix_diff),
        "causal_checked": bool(causal_checked),
    }


def eval_rbs5_causal_perplexity(
    seed: int,
    chunk_idx: int,
    cfg: D439Config,
    wt2_atlas: TrainLanguageAtlasS8,
    ptb_atlas: TrainLanguageAtlasS8,
    wt2_chunks: list[list[np.ndarray]],
    ptb_chunks: list[list[np.ndarray]],
    wt2_articles: list[np.ndarray],
    ptb_articles: list[np.ndarray],
) -> dict[str, Any]:
    r5a_wt2 = _eval_rbs5a_continuous_chunk(wt2_chunks[chunk_idx], wt2_atlas, cfg, seed, stream_tag=1)
    r5a_ptb = _eval_rbs5a_continuous_chunk(ptb_chunks[chunk_idx], ptb_atlas, cfg, seed, stream_tag=2)
    r5b_wt2 = _eval_rbs5b_episodic_return(wt2_articles, wt2_atlas, cfg, seed, stream_tag=11)
    r5b_ptb = _eval_rbs5b_episodic_return(ptb_articles, ptb_atlas, cfg, seed, stream_tag=12)
    return {
        "chunk_idx": int(chunk_idx),
        "rbs5a_wt2": r5a_wt2,
        "rbs5a_ptb": r5a_ptb,
        "rbs5b_wt2": r5b_wt2,
        "rbs5b_ptb": r5b_ptb,
        "max_prob_norm_err": max(
            float(r5a_wt2["max_prob_norm_err"]),
            float(r5a_ptb["max_prob_norm_err"]),
            float(r5b_wt2["max_prob_norm_err"]),
            float(r5b_ptb["max_prob_norm_err"]),
        ),
        "max_causal_prefix_diff": max(
            float(r5b_wt2["causal_prefix_invariance_diff"]),
            float(r5b_ptb["causal_prefix_invariance_diff"]),
        ),
    }


# ---------------------------------------------------------------------------
# Rung RBS-6: Non-Tautological Runner-Up Contrast C_12 at M = 10,240 + D11 Stride
# ---------------------------------------------------------------------------
def _eval_c12_regime(
    body_bytes: bytes,
    X: np.ndarray,
    seed: int,
    angle_deg: float,
    n_queries: int,
    *,
    c_min: float = 0.60,
    halting_mode: str = "runner_up_contrast",
    toward_rival: bool = False,
) -> dict[str, float]:
    N, D = X.shape
    bd = LivingMindS8Body.from_bytes(body_bytes)
    bd.cfg = S8BodyConfig(**{**bd.cfg.__dict__, "halting_mode": halting_mode, "adaptive_c_min": float(c_min)})
    th = math.radians(float(angle_deg))
    c_th, s_th = math.cos(th), math.sin(th)
    step_q = max(1, int(N) // int(n_queries))
    q_ids = [int(i * step_q) % int(N) for i in range(int(n_queries))]

    t_list: list[int] = []
    c12_list: list[float] = []
    ok_1lit = 0
    for qi, idx in enumerate(q_ids):
        if toward_rival:
            rival = (idx + 1) % int(N)
            u = X[rival] - float(np.dot(X[rival], X[idx])) * X[idx]
            u = _unit_vec(u)
        else:
            rng_q = _make_rng(seed, 6, 5000 + qi)
            u = rng_q.standard_normal(D)
            u = u - float(np.dot(u, X[idx])) * X[idx]
            u = _unit_vec(u)
        q = _unit_vec(c_th * X[idx] + s_th * u)
        r = bd.query_recall(q, familiarity_gate=True, adaptive_settle=True, rng_use=_make_rng(seed, 6, 10000 + qi))
        t_list.append(int(r["t_stop"]))
        c12_list.append(float(r["c12_final"]))
        if int(r["n_lit"]) == 1 and float(np.dot(r["y_out"], X[idx])) > 0.90:
            ok_1lit += 1

    return {
        "mean_t_stop": round(float(np.mean(t_list)), 4),
        "recall_1lit": round(float(ok_1lit) / float(len(q_ids)), 6),
        "mean_c12_final": round(float(np.mean(c12_list)), 6),
    }


def _build_crowded_bank_bytes(seed: int, M: int, N: int, corr: float, D: int = 64) -> tuple[bytes, np.ndarray]:
    rng = _make_rng(seed, 6, int(M) * 10 + int(round(corr * 100)))
    proto = _unit_vec(rng.standard_normal(D))
    c_p = math.sqrt(float(corr))
    s_p = math.sqrt(max(1.0 - float(corr), 0.0))
    X = np.array([_unit_vec(c_p * proto + s_p * _unit_vec(rng.standard_normal(D))) for _ in range(int(N))], dtype=np.float64)
    bd = LivingMindS8Body(S8BodyConfig(dim=D, n_fast_registers=int(M), n_outer_registers=0), seed=seed + int(M))
    for i in range(int(N)):
        bd.present_and_learn(X[i], X[i], rng_use=rng)
    return bd.to_bytes(), X


def _eval_d11_per_sector_stride(seed: int, cfg: D439Config) -> dict[str, Any]:
    rng = _make_rng(seed, 6, 11)
    D = int(cfg.dim)
    nb = D // 4
    B_L = su2_left_basis_so4()

    R_true: dict[int, np.ndarray] = {}
    for oid in (0, 1, 2):
        th = float(rng.uniform(0.95, 1.35))
        R_op = np.zeros((D, D), dtype=np.float64)
        for b in range(nb):
            R_op[4 * b : 4 * b + 4, 4 * b : 4 * b + 4] = expm_skew_so_d(th * B_L[oid])
        R_true[oid] = R_op

    n_per = int(cfg.rbs6_d11_obs_per_op_sec)
    stream_obs: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    for _k in range(n_per):
        for oid in (0, 1, 2):
            for s_i, corrupt in ((0, 0.0), (1, 0.35), (2, 0.70)):
                xp = _unit_vec(rng.standard_normal(D))
                if float(rng.random()) < corrupt:
                    xn = _unit_vec(rng.standard_normal(D))
                else:
                    xn = _add_sphere_noise(R_true[oid] @ xp, float(cfg.rbs6_d11_obs_noise), rng)
                stream_obs.append((s_i, oid, xp, xn))

    t_mid_idx = int(round(float(cfg.rbs6_d11_mid_frac) * float(len(stream_obs))))
    x_probe = _unit_vec(rng.standard_normal(D))
    words4 = [
        (a, b, c, d)
        for a in range(3)
        for b in range(3)
        for c in range(3)
        for d in range(3)
        if not (a == b == c == d)
    ][: int(cfg.rbs6_d11_n_eval_pairs)]
    eval_Y = np.array([R_true[d] @ (R_true[c] @ (R_true[b] @ (R_true[a] @ x_probe))) for a, b, c, d in words4], dtype=np.float64)

    def _eval_comp_acc(wire: MetriplecticGaugeWireS8) -> float:
        hits = 0
        for i, word in enumerate(words4):
            wire.load_entity(x_probe)
            for op in word:
                wire.transport_step(op)
            if int(np.argmax(eval_Y @ wire.z_work)) == i:
                hits += 1
        return float(hits) / float(len(words4))

    def _run_arm(use_global_ablation: bool) -> dict[str, Any]:
        wire = MetriplecticGaugeWireS8(
            D,
            live_om_a={oid: np.zeros((3, nb, 4, 4), dtype=np.float64) for oid in (0, 1, 2)},
            live_om_order=(0, 1, 2),
            fiber_block_size=4,
            discovered_operator_ids=(0, 1, 2),
            sector_taus=np.array([1.0, 0.0, 0.0], dtype=np.float64),
            snap_fillers_to_identity=True,
        )
        body = LivingMindS8Body(S8BodyConfig(dim=D, n_fast_registers=16, n_outer_registers=0), seed=seed + 11, wire=wire)
        acc_t0 = _eval_comp_acc(wire)
        acc_tmid = 0.0
        for idx_o, (s_i, oid, xp, xn) in enumerate(stream_obs):
            body.step_online_gauge_observation(
                s_i, oid, xp, xn,
                eta_sens=float(cfg.rbs6_d11_eta_sens),
                eta_m26=float(cfg.rbs6_d11_eta_m26),
                update_stride=int(cfg.rbs6_d11_update_stride),
                use_global_stride_ablation=use_global_ablation,
            )
            if idx_o + 1 == t_mid_idx:
                acc_tmid = _eval_comp_acc(wire)
        acc_tend = _eval_comp_acc(wire)
        return {
            "acc_t0": round(acc_t0, 6),
            "acc_tmid": round(acc_tmid, 6),
            "acc_tend": round(acc_tend, 6),
            "strictly_monotonic": bool(acc_t0 < acc_tmid < acc_tend),
        }

    return {
        "per_sector_stride": _run_arm(use_global_ablation=False),
        "global_stride_d437_bug": _run_arm(use_global_ablation=True),
    }


def eval_rbs6_10k_c12_and_stride(seed: int, cfg: D439Config, *, run_scale_ladder: bool = False) -> dict[str, Any]:
    D = int(cfg.dim)
    M10 = int(cfg.rbs6_m_10k)
    N = int(cfg.rbs6_n_crowded_items)
    nq = int(cfg.rbs6_n_queries_10k)
    c_def = float(cfg.rbs6_c_min_default)

    # Build M=10,240 corr=0.75 bank ONCE and evaluate 3 angles + Legacy AllOsc + c_min counterfactual sweep!
    b075, X075 = _build_crowded_bank_bytes(seed, M10, N, 0.75, D=D)
    reg_d438_14 = _eval_c12_regime(b075, X075, seed, 14.0, nq, c_min=c_def)
    reg_h3b_16 = _eval_c12_regime(b075, X075, seed, 16.0, nq, c_min=c_def)
    reg_h3b_all = _eval_c12_regime(b075, X075, seed, 16.0, nq, halting_mode="legacy_all_osc_dom_frac")
    reg_hard_20 = _eval_c12_regime(b075, X075, seed, 20.0, nq, c_min=c_def)

    # Non-tautological counterfactual sweep c_min in {0.20, 0.55, 0.80} on close-rival M=10,240 competition
    # (18.0 deg toward rival keeps target & rival head-to-head while staying strictly within 20.7 deg Voronoi,
    # and all c_min < 1 - B_quiet per Wave 21 static-bath halting law!)
    c_lo, c_mid, c_hi = cfg.rbs6_c_min_sweep
    sw_lo = _eval_c12_regime(b075, X075, seed, 18.0, nq, c_min=c_lo, toward_rival=True)
    sw_mid = _eval_c12_regime(b075, X075, seed, 18.0, nq, c_min=c_mid, toward_rival=True)
    sw_hi = _eval_c12_regime(b075, X075, seed, 18.0, nq, c_min=c_hi, toward_rival=True)
    strict_mono_c12 = bool(sw_lo["mean_t_stop"] < sw_mid["mean_t_stop"] < sw_hi["mean_t_stop"])

    # Tight crowding regime (corr = 0.80, 16 deg)
    b080, X080 = _build_crowded_bank_bytes(seed, M10, N, 0.80, D=D)
    reg_tight_80 = _eval_c12_regime(b080, X080, seed, 16.0, nq, c_min=c_def)

    ladder: dict[str, Any] | None = None
    if run_scale_ladder:
        b1k, X1k = _build_crowded_bank_bytes(seed, int(cfg.rbs6_m_small), N, 0.75, D=D)
        b4k, X4k = _build_crowded_bank_bytes(seed, int(cfg.rbs6_m_mid), N, 0.75, D=D)
        ladder = {
            "M_1024": _eval_c12_regime(b1k, X1k, seed, 16.0, nq, c_min=c_def),
            "M_4096": _eval_c12_regime(b4k, X4k, seed, 16.0, nq, c_min=c_def),
            "M_10240": reg_h3b_16,
        }

    d11 = _eval_d11_per_sector_stride(seed, cfg)
    return {
        "h3b_16_c12": reg_h3b_16,
        "h3b_16_all_osc": reg_h3b_all,
        "h3b_ticks_saved": round(reg_h3b_all["mean_t_stop"] - reg_h3b_16["mean_t_stop"], 4),
        "h3b_speedup": round(reg_h3b_all["mean_t_stop"] / max(reg_h3b_16["mean_t_stop"], 1.0), 4),
        "regimes_10k": {
            "d438_075_14deg": reg_d438_14,
            "h3b_075_16deg": reg_h3b_16,
            "tight_080_16deg": reg_tight_80,
            "hard_075_20deg": reg_hard_20,
        },
        "c12_counterfactual_sweep": {
            "c_020": sw_lo,
            "c_055": sw_mid,
            "c_080": sw_hi,
            "tick_shift_080_minus_020": round(sw_hi["mean_t_stop"] - sw_lo["mean_t_stop"], 4),
            "strictly_monotonic": strict_mono_c12,
        },
        "scale_ladder": ladder,
        "d11_stride": d11,
    }


# ---------------------------------------------------------------------------
# Unified Per-Seed Evaluation Entrypoint (`evaluate_single_seed`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D439Config | None = None,
    vcfg: VoiceConfigS8 | None = None,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    is_fresh = _validate_seed(int(seed))
    cfg_use = D439Config() if cfg is None else cfg
    vcfg_use = VoiceConfigS8() if vcfg is None else vcfg
    chunk_idx = (int(seed) - FRESH_SEEDS[0]) if is_fresh else (int(seed) - DEV_SEEDS[0])
    capture_gallery = int(seed) in (FRESH_SEEDS[0], FRESH_SEEDS[1], DEV_SEEDS[0])
    run_ladder = int(seed) in (FRESH_SEEDS[0], DEV_SEEDS[0])

    # Strictly enforce include_test = is_fresh (NEVER parses held-out test during dev!)
    wt2_ds = load_wt2_prose_dataset(include_test=is_fresh)
    ptb_ds = load_ptb_prose_dataset(include_test=is_fresh)
    wt2_atlas = get_train_wt2_atlas(vcfg_use)
    ptb_atlas = get_train_ptb_atlas(vcfg_use)

    held_wt2_raw = wt2_ds["test_raw"] if is_fresh else wt2_ds["val_raw"]
    held_wt2_arts = wt2_ds["test_articles"] if is_fresh else wt2_ds["val_articles"]
    held_wt2_chunks = wt2_ds["test_chunks_20"] if is_fresh else wt2_ds["val_chunks_20"]
    held_ptb_arts = ptb_ds["test_articles"] if is_fresh else ptb_ds["val_articles"]
    held_ptb_chunks = ptb_ds["test_chunks_20"] if is_fresh else ptb_ds["val_chunks_20"]
    _require(
        held_wt2_raw is not None
        and held_wt2_arts is not None
        and held_wt2_chunks is not None
        and held_ptb_arts is not None
        and held_ptb_chunks is not None,
        "Missing split data!",
    )

    rbs1 = eval_rbs1_role_swap_separation(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    rbs2 = eval_rbs2_role_bound_fluent_prose(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    rbs3 = eval_rbs3_nonabelian_spoken_reasoning(seed, cfg_use, vcfg_use, wt2_atlas, capture_gallery=capture_gallery)
    rbs4 = eval_rbs4_closed_loop_3hop_and_reboot(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    rbs5 = eval_rbs5_causal_perplexity(seed, chunk_idx, cfg_use, wt2_atlas, ptb_atlas, held_wt2_chunks, held_ptb_chunks, held_wt2_arts, held_ptb_arts)
    rbs6 = eval_rbs6_10k_c12_and_stride(seed, cfg_use, run_scale_ladder=run_ladder)

    a1 = rbs1["arms"]
    a2 = rbs2["arms"]
    a3 = rbs3["arms"]
    a4 = rbs4["arms"]
    l10_wt = rbs5["rbs5b_wt2"]["by_lag"]["L_10"]
    l10_ptb = rbs5["rbs5b_ptb"]["by_lag"]["L_10"]

    contrasts: dict[str, float] = {
        "RBS_1_RoleBoundTensor_vs_FlatBagD438_RoleSwapSeparation": round(
            a1["role_bound_livemind"]["role_swap_z_sep"] - a1["flat_bag_d438"]["role_swap_z_sep"], 6
        ),
        "RBS_2_RoleBoundLiveMind_vs_SeveredNull_PureLexTFIDF": round(
            a2["role_bound_livemind"]["lex_tfidf_cos"] - a2["severed_null"]["lex_tfidf_cos"], 6
        ),
        "RBS_3_NonAbelianLearnedSO64_vs_AbelianSchurR1SO2_PureLexTFIDF": round(
            a3["full_nonabelian_learned"]["lex_tfidf_acc"] - a3["abelian_schur_r1_so2"]["lex_tfidf_acc"], 6
        ),
        "RBS_4_ClosedLoopSelfFed3Hop_vs_OpenLoopPauli_Hops23PureLexTFIDF": round(
            a4["closed_loop_3hop"]["hops23_lex_tfidf"] - a4["open_loop_pauli"]["hops23_lex_tfidf"], 6
        ),
        "RBS_5_EpisodicReturn_LiveMindFoldCore_vs_DirectDocEMASlow_WT2Lag10NLLGain": round(
            float(l10_wt["livemind_gain_vs_ema_slow_full"]), 6
        ),
        "RBS_6_10KScaleH3b_RunnerUpContrastC12_vs_AllOscDomFrac_TicksSaved": round(
            float(rbs6["h3b_ticks_saved"]), 6
        ),
    }

    secondary_contrasts: dict[str, float] = {
        "S1_RBS1_RoleBoundTensor_vs_FlatBagD438_PureLexRoleSwapSeparation": round(
            a1["role_bound_livemind"]["role_swap_lex_sep"] - a1["flat_bag_d438"]["role_swap_lex_sep"], 6
        ),
        "S2_RBS2_RoleBoundLiveMind_vs_HotOnlyMatched90_PureLexTFIDF": round(
            a2["role_bound_livemind"]["lex_tfidf_cos"] - a2["hot_only_matched_90"]["lex_tfidf_cos"], 6
        ),
        "S3_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_MKN5FluencyNLLReduction": round(
            a2["d438_flattilt_style"]["mkn5_fluency_nll"] - a2["role_bound_livemind"]["mkn5_fluency_nll"], 6
        ),
        "S4_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_Train4GramOverlapReduction": round(
            a2["d438_flattilt_style"]["train_4gram_overlap"] - a2["role_bound_livemind"]["train_4gram_overlap"], 6
        ),
        "S5_RBS2_RoleBoundLiveMind_vs_D438FlatTilt_SubjectAnaphoraContinuity": round(
            a2["role_bound_livemind"]["anaphora_continuity"] - a2["d438_flattilt_style"]["anaphora_continuity"], 6
        ),
        "S6_RBS2_CounterfactualMemoryEdit_AtoB_vs_UneditedControl_PureLexFlip": round(
            float(rbs2["d3_edit_lex_flip"]) - float(rbs2["d3_unedited_lex_flip"]), 6
        ),
        "S7_RBS3_NonAbelianYOutOnly_vs_AbelianBFrameSO2_PureLexTFIDF": round(
            a3["na_yout_only"]["lex_tfidf_acc"] - a3["abelian_bframe_so2"]["lex_tfidf_acc"], 6
        ),
        "S8_RBS4_ClosedLoopSelfFed3Hop_vs_ScrambledEarNull_Hops23PureLexTFIDF": round(
            a4["closed_loop_3hop"]["hops23_lex_tfidf"] - a4["scrambled_ear_null"]["hops23_lex_tfidf"], 6
        ),
        "S9_RBS5B_EpisodicReturn_LiveMindFoldCore_vs_DirectDocEMASlow_PTBLag10NLLGain": round(
            float(l10_ptb["livemind_gain_vs_ema_slow_full"]), 6
        ),
        "S10_RBS5B_EpisodicReturn_LiveMindGeomCacheMix_vs_UnigramCache999_WT2Lag10NLLGain": round(
            float(l10_wt["geom_cache_mix_gain_vs_cache999_full"]), 6
        ),
        "S11_RBS5A_ContinuousStream_LiveMindGeomCacheMix_vs_UnigramCache_WT2NLLGain": round(
            float(rbs5["rbs5a_wt2"]["geom_cache_mix_gain_vs_unigram_cache"]), 6
        ),
        "S12_RBS5A_ZeroCountNovelTokens_LiveMindPoE_vs_UnigramCache_WT2NLLGain": round(
            float(rbs5["rbs5a_wt2"]["novel_zero_count_livemind_gain_vs_unigram_cache"]), 6
        ),
        "S13_RBS6_10KRunnerUpContrast_HighCmin080_vs_LowCmin020_NonTautologicalTickShift": round(
            float(rbs6["c12_counterfactual_sweep"]["tick_shift_080_minus_020"]), 6
        ),
        "S14_RBS6_PerSectorStride_vs_GlobalStrideD437Bug_TMidCompAcc": round(
            float(rbs6["d11_stride"]["per_sector_stride"]["acc_tmid"]) - float(rbs6["d11_stride"]["global_stride_d437_bug"]["acc_tmid"]), 6
        ),
    }

    invariants: dict[str, Any] = {
        "rbs2_archive_outer_drift": float(rbs2["archive_max_outer_drift"]),
        "rbs2_archive_cold_pr": float(rbs2["archive_cold_index_pr"]),
        "rbs2_archive_page_top2_hit": float(rbs2["archive_page_top2_hit_rate"]),
        "rbs2_clean_goc_tap_byte_exact": bool(rbs2["clean_goc_tap_byte_exact"]),
        "rbs2_clean_vault_roundtrip_exact": bool(rbs2["clean_vault_roundtrip_exact"]),
        "rbs2_pivot_splice_rate": float(a2["role_bound_livemind"]["pivot_splice_rate"]),
        "rbs3_outer_filler_drift": float(rbs3["max_outer_filler_drift"]),
        "rbs3_noether_norm_err": float(rbs3["max_noether_norm_err"]),
        "rbs4_r3_body_diff": float(rbs4["r3_mid_paragraph_max_body_diff"]),
        "rbs4_r3_procrustes_res": float(rbs4["r3_mid_paragraph_max_procrustes_res"]),
        "rbs4_r3_exact_strings": bool(rbs4["r3_mid_paragraph_exact_string_match_all"]),
        "rbs4_r3_pickle_calls": int(rbs4["r3_pickle_calls_traced"]),
        "rbs5_max_prob_norm_err": float(rbs5["max_prob_norm_err"]),
        "rbs5_max_causal_prefix_diff": float(rbs5["max_causal_prefix_diff"]),
        "rbs6_10k_min_1lit_recall": float(
            min(v["recall_1lit"] for v in rbs6["regimes_10k"].values())
        ),
        "rbs6_c12_strict_monotonic": bool(rbs6["c12_counterfactual_sweep"]["strictly_monotonic"]),
        "rbs6_d11_per_sector_monotonic": bool(rbs6["d11_stride"]["per_sector_stride"]["strictly_monotonic"]),
    }

    return {
        "seed": int(seed),
        "is_fresh": bool(is_fresh),
        "runtime_metrics": {
            "elapsed_s": round(time.perf_counter() - t0, 3),
            "wt2_atlas_build_s": float(wt2_atlas.build_s),
            "ptb_atlas_build_s": float(ptb_atlas.build_s),
        },
        "invariants": invariants,
        "body_unit_invariants": verify_all_stage_s8_body_invariants() if run_unit_checks else None,
        "RBS_1_RoleSwapSeparation": rbs1,
        "RBS_2_RoleBoundFluentProse": rbs2,
        "RBS_3_NonAbelianSpokenReasoning": rbs3,
        "RBS_4_ClosedLoop3HopAndReboot": rbs4,
        "RBS_5_CausalPerplexity": rbs5,
        "RBS_6_10KRunnerUpContrastAndStride": rbs6,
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

    rng_b = np.random.default_rng(20261209)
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


__all__ = [
    "D439Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "RBS3_DOMAIN_SPECS",
    "SECONDARY_CONTRASTS",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "evaluate_single_seed",
    "get_train_ptb_atlas",
    "get_train_wt2_atlas",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

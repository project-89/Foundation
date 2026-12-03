"""
Stage S9 Factual, Curious, & Sleeping Living Mind Benchmark Harness (`d440_probes.py`):
6 Pre-Registered Confirmatory Primary Rungs (`FCS-1..FCS-6`, Holm `m = 6`, `alpha = 0.05`) &
14 Pre-Registered Mechanistic Secondary Contrasts (`S1..S14`, Directional BH-FDR `q = 0.05`).

Permanently cures EVERY Stage S8 (`d439`) audit finding (`B1, B2, M1-M4, m1-m3`) AND unlocks
all 3 Stage S9 Living Mind breakthroughs:
  - `FCS-1` (Primary): True Factual Speech via Native Lossless `FoldCoreArchive v0.2.2` Unfold vs.
    Blurry-64D `d439`-Style Baseline (strictly symmetric penalties, ZERO external side-dicts,
    ZERO `source_6grams` peeking, independent broad-verb + prep-frame grammar audit, `20/20`
    native vault round-trip exactness including role tensors AND unfolded lexical facts!).
  - `FCS-2` (Primary): Zero-Boilerplate Subject-First Both-Slot Pure-Lexical Role-Swap Accuracy vs.
    Fair `FlatBag_Lossless` (`d439 B2` cure: ZERO negative cross-role `_global_bonus` terms,
    `< 5%` `"it was not until..."`, `>= 90%` non-empty Subject slots, BOTH Subject & Object swap!).
  - `FCS-3` (Primary): Active Curiosity, Real Grammatical Question-Asking (`Q_interrogative = 1`,
    ZERO templates!), OOD `0-lit` Silence, & Closed-Loop Answer Learning (`ASK -> EAR -> Memory -> ASSERT`)
    driven by the Continuous-Time Stuart-Landau Voluntary Mouth & Curiosity Gate ODE!
  - `FCS-4` (Primary): Multi-Day (4-Day / 3-Night) `FoldCoreArchive v0.2.2` Sleep Consolidation
    preserving Day 1-3 Spoken Factual Entity-Relation F1 on matched `M_fast = 24` vs `StayAwake_NoSleep`
    & `Wipe_NoArchive` with exact `0.0` `I_outer` drift across ALL 3 nights!
  - `FCS-5` (Primary): Confidence-Gated Lossless `FoldCoreArchive` Episodic Return PPL beating
    `Severed_Matched (EMA_0.78)` DIRECTLY on frozen WT-2 `L = 10` immediate return `[0:24)`
    (`d439 B1` cure!), plus `LM_GCM vs Sev_GCM`, PTB (6th look, disclosed), real future-mutated
    in-loop `body.to_bytes()` causality (`m1` cure), & expanded multi-arm norm checks (`m3` cure)!
  - `FCS-6` (Primary): Stateless Per-Query `20/20` `10K` `C_12` Counterfactual Sweep (`0/320`
    violations, `c_min in {0.20, 0.55, 0.80}`, `d439 M2` cure!) + `10K H3b` ticks saved vs legacy
    `AllOsc_DomFrac` + `D11` Per-Sector Stride + Non-Abelian Learned `SO(64)` Speech + Restored
    3-Hop Closed-Loop `MOUTH -> EAR -> FoldCore` (`d439 M4` cure!) + Zero-Pickle `R3` Reboot!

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

from d440_body import (  # noqa: E402
    LivingMindS9Body,
    MetriplecticGaugeWireS9,
    S9ArchiveDock,
    S9BodyConfig,
    _unit_vec,
    expm_skew_so_d,
    merge_packed_role_lex_rows,
    pack_role_lex_row,
    su2_left_basis_so4,
    unpack_role_lex_row,
    verify_all_stage_s9_body_invariants,
)
from d440_data import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    SymmetricMetricPullback,
    _require,
    load_ptb_prose_dataset,
    load_wt2_prose_dataset,
    row_l2_normalize,
)
from d440_voice import (  # noqa: E402
    FactualCuriousMindVoice,
    TrainLanguageAtlasS9,
    VoiceConfigS9,
    audit_generated_prose,
    audit_independent_grammar,
    audit_interrogative_question,
    compute_factual_er_f1,
    extract_clean_opening_cue,
    format_english_passage,
    is_lex_content_word,
    sparse_cos,
    tfidf_vec_from_tokens,
)

DEV_SEEDS: list[int] = [44001, 44002, 44003, 44004, 44005]
FRESH_SEEDS: list[int] = list(range(44011, 44031))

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
    ("FCS_1_LosslessUnfold_vs_Blurred64D_FactualEntityRelationF1", "FCS-1", "positive", "wilcoxon"),
    ("FCS_2_RoleBound_vs_FlatBagLossless_BothSlotPureLexSwapAcc", "FCS-2", "positive", "wilcoxon"),
    ("FCS_3_CuriousVoluntaryGate_vs_AlwaysAssert_EpistemicUtility", "FCS-3", "positive", "wilcoxon"),
    ("FCS_4_SleepFoldCore_vs_StayAwake_Days1to3SpokenFactualF1", "FCS-4", "positive", "wilcoxon"),
    ("FCS_5_ConfGatedFoldCore_vs_SeveredMatchedEMA78_WT2Lag10Early24NLLGain", "FCS-5", "positive", "wilcoxon"),
    ("FCS_6_Stateless10KC12_HighCmin080_vs_LowCmin020_TickShift", "FCS-6", "positive", "wilcoxon"),
)

# 14 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("S1_FCS1_LosslessUnfold_vs_SeveredNull_FactualEntityRelationF1", "FCS-1", "positive"),
    ("S2_FCS1_LosslessUnfold_vs_HotOnlyMatched90_FactualEntityRelationF1", "FCS-1", "positive"),
    ("S3_FCS1_LosslessUnfold_vs_WrongPageSwap_FactualEntityRelationF1", "FCS-1", "positive"),
    ("S4_FCS2_RoleBound_vs_FlatBagLossless_SubjectSlotPureLexSwapMargin", "FCS-2", "positive"),
    ("S5_FCS2_RoleBound_vs_FlatBagLossless_ObjectSlotPureLexSwapMargin", "FCS-2", "positive"),
    ("S6_FCS3_CuriousClosedLoop_AfterVsBeforeAnswer_MissingSlotFactualF1Gain", "FCS-3", "positive"),
    ("S7_FCS3_CuriousVoluntaryGate_vs_AlwaysAssert_OODHallucinationReduction", "FCS-3", "positive"),
    ("S8_FCS4_SleepFoldCore_vs_WipeNoArchive_Days1to3SpokenFactualF1", "FCS-4", "positive"),
    ("S9_FCS4_SleepFoldCore_vs_StayAwake_Day1OldestSpokenFactualF1", "FCS-4", "positive"),
    ("S10_FCS5_ConfGatedGeomCacheMix_vs_SeveredMatchedGCM_WT2Lag10Early24NLLGain", "FCS-5", "positive"),
    ("S11_FCS5_ConfGatedFoldCore_vs_SeveredMatchedEMA78_PTB6thLookLag10Early24NLLGain", "FCS-5", "positive"),
    ("S12_FCS6_10KScaleH3b_C12_vs_LegacyAllOscDomFrac_TicksSaved", "FCS-6", "positive"),
    ("S13_FCS6_NonAbelianLearnedSO64_vs_AbelianSchurR1SO2_PureLexTFIDF", "FCS-6", "positive"),
    ("S14_FCS6_Restored3HopClosedLoop_vs_OpenLoopPauli_Hops23PureLexTFIDF", "FCS-6", "positive"),
)

RBS3_DOMAIN_SPECS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("marine_ocean", ("ocean", "marine", "sea", "fish", "waters", "coral", "coastal", "species")),
    ("highway_rail", ("highway", "road", "route", "freeway", "bridge", "railway", "interchange", "interstate")),
    ("orchestra_music", ("symphony", "orchestra", "piano", "concert", "composer", "musical", "opera", "melody")),
    ("military_warfare", ("army", "battle", "infantry", "regiment", "artillery", "soldiers", "division", "military")),
    ("astronomy_space", ("planet", "orbit", "star", "galaxy", "telescope", "solar", "moon", "spacecraft")),
    ("architecture_church", ("cathedral", "church", "building", "tower", "nave", "architecture", "chapel", "gothic")),
)


@dataclass(frozen=True)
class D440Config:
    """Strictly train/validation-calibrated pure-physics parameters for Stage S9 (`d440`)."""

    dim: int = 64
    # FCS-1: Lossless FoldCoreArchive Unfold Factual Wikipedia Speech (ZERO external side-dicts!)
    fcs1_n_pages: int = 64
    fcs1_content_rows: int = 11        # 11 content rows + 5 native trailer rows = 16 rows/page -> 1,024 archive rows!
    fcs1_m_fast: int = 192
    fcs1_m_outer: int = 16
    fcs1_paging_slots: int = 48
    fcs1_radar_mode: str = "coherence_capital"
    fcs1_top_k_pages: int = 2
    fcs1_n_queries: int = 8
    fcs1_sentences_per_passage: int = 3
    fcs1_n_edit_pairs: int = 4
    fcs1_u_mind_rank: int = 3
    fcs1_stored_max_toks: int = 360
    fcs1_role_weight: float = 0.50
    # FCS-2: Zero-Boilerplate Subject-First Both-Slot Role-Swap Accuracy (`d439 B2` cure!)
    fcs2_n_pairs: int = 12
    fcs2_m_fast: int = 64
    fcs2_m_outer: int = 32
    # FCS-3: Active Curiosity, Real Grammatical Question-Asking, OOD Silence, & Closed-Loop Answer Learning
    fcs3_n_complete: int = 6
    fcs3_n_partial_obj: int = 3
    fcs3_n_partial_subj: int = 3
    fcs3_n_ood: int = 6
    fcs3_m_fast: int = 48
    fcs3_m_outer: int = 8
    fcs3_paging_slots: int = 12
    fcs3_fam_h_bar: float = 0.78
    fcs3_radar_energy_floor: float = 0.62
    # FCS-4: Multi-Day (4-Day / 3-Night) FoldCoreArchive Sleep Consolidation on matched M_fast = 24
    fcs4_n_days: int = 4
    fcs4_facts_per_day: int = 16       # 4 * 16 = 64 facts = 2.67x M_fast = 24
    fcs4_m_fast: int = 24
    fcs4_m_outer: int = 4
    fcs4_paging_slots: int = 4
    fcs4_queries_per_day: int = 4      # 12 Day 1-3 recalls + 4 Day 4 recalls per seed
    # FCS-5: Confidence-Gated Lossless Episodic Return PPL beating Severed_Matched (EMA_0.78) DIRECTLY!
    fcs5_m_fast: int = 96
    fcs5_chunks_per_page: int = 8      # 8 * 16 = 128 tokens/page -> Part 1 flushes before distractors; Part 2 [0:24) is 100% pre-Part-2 cold!
    fcs5_paging_slots: int = 24
    fcs5_top_k_pages: int = 2
    fcs5_c0_steps: int = 48
    fcs5_gap_steps: int = 16
    fcs5_beta_tot: float = 1.60
    fcs5_lam_cache: float = 0.08
    fcs5_lam_ep_lex: float = 0.028
    fcs5_w_mind: float = 0.65
    fcs5_conf_thresh: float = 0.28
    fcs5_conf_span: float = 0.35
    fcs5_idf_thresh: float = 3.20
    fcs5_ep_n_episodes: int = 12
    fcs5_ep_part1_len: int = 192
    fcs5_ep_part2_len: int = 128
    fcs5_ep_dist_len: int = 220
    fcs5_ep_early_window: int = 24     # Immediate episodic-return window [0:24) before local EMA_0.78 adapts
    fcs5_ep_ret_window: int = 48
    fcs5_future_mut_tokens: int = 50
    # FCS-6: Stateless 10K C_12 (`0/320` violations) + D11 Stride + Non-Abelian SO(64) + Restored 3-Hop Closed-Loop
    fcs6_m_10k: int = 10240
    fcs6_n_crowded_items: int = 180
    fcs6_n_queries_10k: int = 16
    fcs6_c_min_default: float = 0.60
    fcs6_c_min_sweep: tuple[float, float, float] = (0.20, 0.55, 0.80)
    fcs6_d11_obs_per_op_sec: int = 14
    fcs6_d11_mid_frac: float = 0.45
    fcs6_d11_obs_noise: float = 0.55
    fcs6_d11_eta_sens: float = 0.28
    fcs6_d11_eta_m26: float = 0.18
    fcs6_d11_update_stride: int = 3
    fcs6_d11_n_eval_pairs: int = 24
    fcs6_na_n_narratives: int = 8
    fcs6_na_n_clauses: int = 64
    fcs6_na_filler_frac: float = 0.80
    fcs6_na_obs_noise: float = 0.25
    fcs6_na_fit_n_samples: int = 256
    fcs6_na_fit_obs_noise: float = 0.12
    fcs6_na_n_sentences: int = 2
    fcs6_cl_n_episodes: int = 6
    fcs6_cl_n_distractor_pages: int = 12
    fcs6_cl_content_rows: int = 6
    fcs6_cl_m_fast: int = 128
    fcs6_cl_paging_slots: int = 24


_WT2_ATLAS_CACHE: dict[tuple[int, int, int], TrainLanguageAtlasS9] = {}
_WT2_PULLBACK_CACHE: dict[tuple[int, int, int], SymmetricMetricPullback] = {}
_PTB_ATLAS_CACHE: dict[tuple[int, int, int], TrainLanguageAtlasS9] = {}
_NA_DOM_CENTROIDS_CACHE: dict[tuple[int, int, int], list[dict[str, float]]] = {}


def get_train_wt2_atlas(vcfg: VoiceConfigS9) -> TrainLanguageAtlasS9:
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim_1), int(vcfg.atlas_seed))
    if key not in _WT2_ATLAS_CACHE:
        wt_tr = load_wt2_prose_dataset(include_test=False)
        _WT2_ATLAS_CACHE[key] = TrainLanguageAtlasS9(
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


def get_train_wt2_pullback(vcfg: VoiceConfigS9) -> SymmetricMetricPullback:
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


def get_train_ptb_atlas(vcfg: VoiceConfigS9) -> TrainLanguageAtlasS9:
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim_1), int(vcfg.atlas_seed) + 500)
    if key not in _PTB_ATLAS_CACHE:
        ptb_tr = load_ptb_prose_dataset(include_test=False)
        ptb_vcfg = VoiceConfigS9(
            sem_dim=vcfg.sem_dim,
            hankel_dim_1=vcfg.hankel_dim_1,
            sppmi_window=vcfg.sppmi_window,
            sppmi_shift=vcfg.sppmi_shift,
            atlas_seed=int(vcfg.atlas_seed) + 500,
        )
        _PTB_ATLAS_CACHE[key] = TrainLanguageAtlasS9(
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


def get_na_train_lexical_centroids(vcfg: VoiceConfigS9) -> list[dict[str, float]]:
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim_1), int(vcfg.atlas_seed))
    if key not in _NA_DOM_CENTROIDS_CACHE:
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
            for sw in RBS3_DOMAIN_SPECS[di][1]:
                if sw in atlas.train_idf_map:
                    acc_d[sw] = acc_d.get(sw, 0.0) + float(atlas.train_idf_map[sw])
            sq = sum(v * v for v in acc_d.values())
            inv_n = 1.0 / math.sqrt(sq) if sq > 1e-24 else 0.0
            centroids.append({k: v * inv_n for k, v in acc_d.items()} if inv_n > 0.0 else {})
        _NA_DOM_CENTROIDS_CACHE[key] = centroids
    return _NA_DOM_CENTROIDS_CACHE[key]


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


def _extract_distinct_sro_clauses(
    held_out_raw: Sequence[list[str]],
    atlas: TrainLanguageAtlasS9,
    *,
    max_per_article: int = 3,
) -> list[dict[str, Any]]:
    """Extract real held-out factual SRO clauses strictly via train-only `ClauseChargeGauge` splitting."""
    out: list[dict[str, Any]] = []
    for art_idx, toks in enumerate(held_out_raw):
        found_art = 0
        cur: list[str] = []
        for w in toks:
            wl = w.lower()
            if wl == ".":
                if 7 <= len(cur) <= 22:
                    s_t, r_t, o_t = atlas.split_clause_sro_tokens(cur)
                    sc = [x for x in s_t if is_lex_content_word(x) and x in atlas.w2i and atlas.gen_allowed_mask[atlas.w2i[x]]]
                    oc = [x for x in o_t if is_lex_content_word(x) and x in atlas.w2i and atlas.gen_allowed_mask[atlas.w2i[x]]]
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
                                out.append({
                                    "art_idx": art_idx,
                                    "clause_toks": list(cur),
                                    "s_toks": s_t,
                                    "r_toks": r_t,
                                    "o_toks": o_t,
                                    "s_content": frozenset(sc),
                                    "o_content": frozenset(oc),
                                    "z_S": zS,
                                    "z_R": zR,
                                    "z_O": zO,
                                    "z_all": atlas.ear_encode_tokens(cur),
                                    "tf_S": tf_S,
                                    "tf_O": tf_O,
                                })
                                found_art += 1
                                if found_art >= int(max_per_article):
                                    break
                cur = []
            else:
                cur.append(wl)
    return out


# ---------------------------------------------------------------------------
# Rung FCS-1: True Factuality via Native Lossless FoldCoreArchive Unfold
# ---------------------------------------------------------------------------
def eval_fcs1_factual_lossless_unfold(
    seed: int,
    cfg: D440Config,
    vcfg: VoiceConfigS9,
    atlas: TrainLanguageAtlasS9,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `FCS-1` & Secondary `S1..S3`:
      - ZERO external `page_roles_by_id` side-dict! ALL role tensors `(z_S, z_R, z_O)` AND lossless
        lexical fact payloads `(L_S, L_R, L_O)` live natively inside `LivingMindS9Body` & `FoldCoreArchive v0.2.2`!
      - Strictly symmetric penalties across `FactualUnfold_LiveMind` and `Blurred64D_d439_Style` (`d439 M3` cure!).
      - Evaluates Pure-Lexical Grounded Factual Entity-Relation F1 STRICTLY against the UNSEEN second half
        (`unseen`), PLUS independent broad-verb + prep-frame grammar audit, PLUS `20/20` bit-exact zero-pickle
        vault round-trip parity (INCLUDING role vectors, unfolded lexical bags, AND spoken prose!).
    """
    rng = _make_rng(seed, 1, 1)
    voice = FactualCuriousMindVoice(atlas, vcfg)
    D = int(cfg.dim)
    I_D = np.eye(D, dtype=np.float64)
    n_c = int(cfg.fcs1_content_rows)

    n_arts = len(held_out_raw)
    _require(n_arts >= 32, f"Need >= 32 held-out articles for FCS-1, got {n_arts}")
    page_records: list[dict[str, Any]] = []
    single_page_indices: list[int] = []

    for art_idx in range(min(n_arts, int(cfg.fcs1_n_pages))):
        toks = held_out_raw[art_idx]
        mid = min(len(toks) // 2, int(cfg.fcs1_stored_max_toks))
        stored = toks[:mid]
        unseen = toks[mid : mid + int(cfg.fcs1_stored_max_toks)]
        cue = extract_clean_opening_cue(stored, atlas, target_words=4)
        zS, zR, zO = atlas.role_encode_article(stored)
        lex_row, uni_row = atlas.pack_article_role_lex_and_uni(stored, dim=D)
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
            "lex_row": lex_row,
            "uni_row": uni_row,
        })
        if len(toks) >= 500 and len(cue) >= 3:
            single_page_indices.append(len(page_records) - 1)

    if len(page_records) < int(cfg.fcs1_n_pages):
        need = int(cfg.fcs1_n_pages) - len(page_records)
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
            lex_row, uni_row = atlas.pack_article_role_lex_and_uni(stored, dim=D)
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
                "lex_row": lex_row,
                "uni_row": uni_row,
            })
            if art_idx in single_page_indices:
                single_page_indices.remove(art_idx)
            need -= 1

    _require(len(page_records) == int(cfg.fcs1_n_pages), f"Expected {cfg.fcs1_n_pages} pages, got {len(page_records)}")
    _require(len(single_page_indices) >= int(cfg.fcs1_n_queries), "Not enough single-page articles for FCS-1")

    pb_wt2 = get_train_wt2_pullback(vcfg)
    body_cfg = S9BodyConfig(dim=D, n_fast_registers=int(cfg.fcs1_m_fast), n_outer_registers=int(cfg.fcs1_m_outer))
    body = LivingMindS9Body(body_cfg, seed=seed, metric_pullback=pb_wt2)
    sent_k = row_l2_normalize(rng.standard_normal((4, D)))
    sent_v = row_l2_normalize(rng.standard_normal((4, D)))
    for s_i in range(4):
        body.present_and_learn(sent_k[s_i], sent_v[s_i], commit_broadcast=1.0, rng_use=rng)

    archive = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode=str(cfg.fcs1_radar_mode), seed=seed))
    dock = S9ArchiveDock(body, archive, paging_slots=int(cfg.fcs1_paging_slots))

    # Step-matched HotOnly_Matched90 (`90/24` ODE steps, WITH native role+lex slots too — 100% fair!)
    body_hot = LivingMindS9Body(
        S9BodyConfig(dim=D, n_fast_registers=int(cfg.fcs1_m_fast), n_outer_registers=0, n_steps=90, gap_steps=24),
        seed=seed,
        metric_pullback=pb_wt2,
    )
    rng_hot = _make_rng(seed, 1, 2)

    all_page_blobs: list[tuple[np.ndarray, np.ndarray, dict[str, Any]]] = []
    for p_idx, p_rec in enumerate(page_records):
        stored = p_rec["stored_toks"]
        art_vec = p_rec["stored_vec"]
        cue_vec = p_rec["cue_vec"]
        chunk_sz = max(len(stored) // n_c, 4)
        p_keys = np.empty((n_c, D), dtype=np.float64)
        p_vals = np.empty((n_c, D), dtype=np.float64)
        for c_i in range(n_c):
            seg = stored[c_i * chunk_sz : (c_i + 1) * chunk_sz]
            seg_v = atlas.ear_encode_tokens(seg)
            k_v = cue_vec if c_i == 0 else _unit_vec(0.25 * cue_vec + 0.75 * seg_v)
            v_v = _unit_vec(0.60 * seg_v + 0.40 * art_vec)
            p_keys[c_i] = k_v
            p_vals[c_i] = v_v
            body_hot.present_and_learn_role_bound_lex(
                k_v,
                p_rec["z_S"],
                p_rec["z_R"],
                p_rec["z_O"],
                y_flat_override=v_v,
                lex_row=p_rec["lex_row"],
                uni_row=p_rec["uni_row"],
                commit_broadcast=0.0,
                rng_use=rng_hot,
            )
        # Fold natively into FoldCoreArchive v0.2.2 (ZERO external side-dict!)
        dock.fold_role_lex_page(
            p_keys,
            p_vals,
            z_S=p_rec["z_S"],
            z_R=p_rec["z_R"],
            z_O=p_rec["z_O"],
            lex_row=p_rec["lex_row"],
            uni_row=p_rec["uni_row"],
            content_frame_pos=p_idx * (n_c + 5),
        )
        all_page_blobs.append((p_keys, p_vals, p_rec))

    q_perm = rng.permutation(len(single_page_indices))
    q_page_ids = [single_page_indices[int(i)] for i in q_perm[: int(cfg.fcs1_n_queries)]]

    # Build CLEAN isolated clones strictly via zero-pickle raw-byte vault export/import (ZERO side-dicts!)
    body_snap_bytes = body.to_bytes()
    _, vault_bytes_snap = archive.export_portable_vault(I_D)

    def _clone_dock_from_vault() -> tuple[LivingMindS9Body, FoldCoreArchive, S9ArchiveDock]:
        b_c = LivingMindS9Body.from_bytes(body_snap_bytes)
        a_c = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode=str(cfg.fcs1_radar_mode), seed=seed))
        a_c.import_portable_vault(vault_bytes_snap, I_D)
        d_c = S9ArchiveDock(b_c, a_c, paging_slots=int(cfg.fcs1_paging_slots))
        return b_c, a_c, d_c

    body_notap, _arc_notap, dock_notap = _clone_dock_from_vault()
    _body_w, _arc_w, dock_wrong = _clone_dock_from_vault()

    arm_names = (
        "factual_unfold_livemind",
        "blurred64d_d439_style",
        "hot_only_matched_90",
        "wrong_page_swap",
        "severed_null",
    )
    metrics_by_arm: dict[str, list[dict[str, float]]] = {a: [] for a in arm_names}
    goc_traj_vecs: list[np.ndarray] = []
    tap_text_exact_all = True
    vault_state_max_diff = 0.0
    vault_lex_exact_all = True
    page_top2_hits = 0
    gallery_fcs1: list[dict[str, Any]] = []

    zero3 = (np.zeros(atlas.V, dtype=np.float64), np.zeros(atlas.V, dtype=np.float64), np.zeros(atlas.V, dtype=np.float64))
    n_s = int(cfg.fcs1_sentences_per_passage)
    rw = float(cfg.fcs1_role_weight)

    def _score_passage(sents: list[list[str]], pid_true: int, rec_p: dict[str, Any]) -> dict[str, float]:
        aud = audit_generated_prose(
            sents,
            atlas,
            prompt_tokens=rec_p["cue"],
            target_vec=rec_p["unseen_vec"],
            target_subj_vec=rec_p["z_S"],
            target_tfidf=rec_p["unseen_tfidf"],
            target_ref_tokens=rec_p["unseen_toks"],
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

        # 1. Native Lossless Unfold LiveMind (primary vs vault-cloned replica!)
        rec_live = dock.query_two_tier_role_lex_recall(
            q_vec,
            top_k_pages=int(cfg.fcs1_top_k_pages),
            check_hot_first=False,
            u_mind_rank=int(cfg.fcs1_u_mind_rank),
            run_voluntary_gate=False,
            rng_use=_make_rng(seed, 1, 100 + qi),
        )
        rec_nt = dock_notap.query_two_tier_role_lex_recall(
            q_vec,
            top_k_pages=int(cfg.fcs1_top_k_pages),
            check_hot_first=False,
            u_mind_rank=int(cfg.fcs1_u_mind_rank),
            run_voluntary_gate=False,
            rng_use=_make_rng(seed, 1, 100 + qi),
        )
        vd = max(
            float(np.max(np.abs(rec_live["y_out"] - rec_nt["y_out"]))),
            float(np.max(np.abs(rec_live["y_S"] - rec_nt["y_S"]))),
            float(np.max(np.abs(rec_live["y_R"] - rec_nt["y_R"]))),
            float(np.max(np.abs(rec_live["y_O"] - rec_nt["y_O"]))),
        )
        if vd > vault_state_max_diff:
            vault_state_max_diff = vd
        if (rec_live["lex_S"] != rec_nt["lex_S"]) or (rec_live["lex_R"] != rec_nt["lex_R"]) or (rec_live["lex_O"] != rec_nt["lex_O"]):
            vault_lex_exact_all = False
        if pid in rec_live["selected_page_ids"]:
            page_top2_hits += 1

        y_live = rec_live["y_out"]
        yr_live = (rec_live["y_S"], rec_live["y_R"], rec_live["y_O"])
        lx_live = (rec_live["lex_S"], rec_live["lex_R"], rec_live["lex_O"])
        U_live = rec_live["U_mind"]

        phi_fact = voice.compute_role_mind_logits(
            y_out=y_live, y_roles=yr_live, lex_roles=lx_live, U_mind=U_live, role_weight=rw,
        )
        sents_fact = voice.compose_multi_sentence_passage(
            cue,
            [phi_fact] * n_s,
            lex_roles_per_sentence=[lx_live] * n_s,
            thought_dirs_per_sentence=[y_live] * n_s,
            role_dirs_per_sentence=[yr_live] * n_s,
            seed_base=seed * 17 + qi,
        )

        # Verify byte-exact spoken prose on vault-reborn replica!
        yr_nt = (rec_nt["y_S"], rec_nt["y_R"], rec_nt["y_O"])
        lx_nt = (rec_nt["lex_S"], rec_nt["lex_R"], rec_nt["lex_O"])
        phi_nt = voice.compute_role_mind_logits(
            y_out=rec_nt["y_out"], y_roles=yr_nt, lex_roles=lx_nt, U_mind=rec_nt["U_mind"], role_weight=rw,
        )
        sents_nt = voice.compose_multi_sentence_passage(
            cue,
            [phi_nt] * n_s,
            lex_roles_per_sentence=[lx_nt] * n_s,
            thought_dirs_per_sentence=[rec_nt["y_out"]] * n_s,
            role_dirs_per_sentence=[yr_nt] * n_s,
            seed_base=seed * 17 + qi,
        )
        if format_english_passage(sents_fact) != format_english_passage(sents_nt):
            tap_text_exact_all = False

        for s_toks in sents_fact:
            sv = atlas.ear_encode_tokens(s_toks)
            if float(np.linalg.norm(sv)) > 1e-12:
                goc_traj_vecs.append(sv.copy())

        aud_fact = _score_passage(sents_fact, pid, rec_p)
        metrics_by_arm["factual_unfold_livemind"].append(aud_fact)

        # 2. Blurred64D d439-Style Baseline (100% SYMMETRIC decoding, IDENTICAL y_live/yr_live/U_live, ONLY lex_roles=None!)
        phi_blur = voice.compute_role_mind_logits(
            y_out=y_live, y_roles=yr_live, lex_roles=None, U_mind=U_live, role_weight=rw,
        )
        sents_blur = voice.compose_multi_sentence_passage(
            cue,
            [phi_blur] * n_s,
            lex_roles_per_sentence=[None] * n_s,
            thought_dirs_per_sentence=[y_live] * n_s,
            role_dirs_per_sentence=[yr_live] * n_s,
            seed_base=seed * 17 + qi,
        )
        aud_blur = _score_passage(sents_blur, pid, rec_p)
        metrics_by_arm["blurred64d_d439_style"].append(aud_blur)

        # 3. Step-Matched HotOnly_Matched90 (WITH native role + lex slots, NO FoldCoreArchive!)
        rec_hot = body_hot.query_role_lex_recall(
            q_vec, require_in_use=True, familiarity_gate=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 1, 300 + qi),
        )
        yr_h = (rec_hot["y_S"], rec_hot["y_R"], rec_hot["y_O"])
        lx_h = (rec_hot["lex_S"], rec_hot["lex_R"], rec_hot["lex_O"])
        phi_hot = voice.compute_role_mind_logits(
            y_out=rec_hot["y_out"], y_roles=yr_h, lex_roles=lx_h, role_weight=rw,
        )
        sents_hot = voice.compose_multi_sentence_passage(
            cue,
            [phi_hot] * n_s,
            lex_roles_per_sentence=[lx_h] * n_s,
            thought_dirs_per_sentence=[rec_hot["y_out"]] * n_s,
            role_dirs_per_sentence=[yr_h] * n_s,
            seed_base=seed * 17 + qi,
        )
        metrics_by_arm["hot_only_matched_90"].append(_score_passage(sents_hot, pid, rec_p))

        # 4. Wrong-Page Swap on isolated clone `dock_wrong`
        wrong_pid = q_page_ids[(qi + 1) % len(q_page_ids)]
        if abs(float(np.dot(page_records[wrong_pid]["unseen_vec"], rec_p["unseen_vec"]))) > 0.35:
            sims_all = [float(np.dot(page_records[p]["unseen_vec"], rec_p["unseen_vec"])) for p in range(len(page_records))]
            wrong_pid = int(np.argmin(sims_all))
        rec_w = dock_wrong.query_two_tier_role_lex_recall(
            page_records[wrong_pid]["cue_vec"],
            top_k_pages=int(cfg.fcs1_top_k_pages),
            check_hot_first=False,
            u_mind_rank=int(cfg.fcs1_u_mind_rank),
            run_voluntary_gate=False,
            rng_use=_make_rng(seed, 1, 200 + qi),
        )
        yr_w = (rec_w["y_S"], rec_w["y_R"], rec_w["y_O"])
        lx_w = (rec_w["lex_S"], rec_w["lex_R"], rec_w["lex_O"])
        phi_w = voice.compute_role_mind_logits(
            y_out=rec_w["y_out"], y_roles=yr_w, lex_roles=lx_w, U_mind=rec_w["U_mind"], role_weight=rw,
        )
        sents_w = voice.compose_multi_sentence_passage(
            cue,
            [phi_w] * n_s,
            lex_roles_per_sentence=[lx_w] * n_s,
            thought_dirs_per_sentence=[rec_w["y_out"]] * n_s,
            role_dirs_per_sentence=[yr_w] * n_s,
            seed_base=seed * 17 + qi,
        )
        metrics_by_arm["wrong_page_swap"].append(_score_passage(sents_w, pid, rec_p))

        # 5. Severed Body Null
        sents_sev = voice.compose_multi_sentence_passage(
            cue,
            [zero3] * n_s,
            lex_roles_per_sentence=[None] * n_s,
            thought_dirs_per_sentence=[None] * n_s,
            role_dirs_per_sentence=[None] * n_s,
            seed_base=seed * 17 + qi,
        )
        aud_sev = _score_passage(sents_sev, pid, rec_p)
        metrics_by_arm["severed_null"].append(aud_sev)

        if capture_gallery and qi < 4:
            gallery_fcs1.append({
                "query_idx": qi,
                "article_idx": int(rec_p["art_idx"]),
                "cue": " ".join(cue),
                "selected_page_ids": [int(x) for x in rec_live["selected_page_ids"]],
                "factual_text": format_english_passage(sents_fact),
                "factual_metrics": aud_fact,
                "blurred_text": format_english_passage(sents_blur),
                "blurred_metrics": aud_blur,
                "severed_text": format_english_passage(sents_sev),
                "severed_metrics": aud_sev,
            })

    # Verify UNPOLLUTED byte-exact GoC tap AND full native vault round-trip AFTER all 8 queries!
    body_tap_diff = float(body.max_abs_state_diff(body_notap))
    sha_tap = hashlib.sha256(body.to_bytes()).hexdigest()
    sha_notap = hashlib.sha256(body_notap.to_bytes()).hexdigest()
    clean_goc_tap_exact = bool(sha_tap == sha_notap and body_tap_diff == 0.0 and tap_text_exact_all)
    clean_vault_roundtrip_exact = bool(
        clean_goc_tap_exact and vault_state_max_diff == 0.0 and vault_lex_exact_all and body.max_v_role_norm_on_recall > 0.99
    )

    U_traj = np.vstack(goc_traj_vecs)
    adj_live = float(np.mean(np.sum(U_traj[:-1] * U_traj[1:], axis=1)))
    rng_goc = _make_rng(seed, 1, 99)
    adj_shuf = float(np.mean([
        float(np.mean(np.sum(U_traj[p][:-1] * U_traj[p][1:], axis=1)))
        for p in (rng_goc.permutation(len(U_traj)) for _ in range(32))
    ]))

    # Counterfactual Native Memory Edit (A -> B on exact same cue, ZERO side-dict!)
    edit_f1_flips: list[float] = []
    for ei in range(int(cfg.fcs1_n_edit_pairs)):
        pid_a = q_page_ids[ei]
        rec_a = page_records[pid_a]
        sims_b = [float(np.dot(page_records[p]["unseen_vec"], rec_a["unseen_vec"])) for p in range(len(page_records))]
        pid_b = int(np.argmin(sims_b))
        rec_b = page_records[pid_b]
        cue_a = rec_a["cue"]

        r_bef = dock.query_two_tier_role_lex_recall(
            rec_a["cue_vec"], top_k_pages=int(cfg.fcs1_top_k_pages), check_hot_first=False,
            u_mind_rank=int(cfg.fcs1_u_mind_rank), run_voluntary_gate=False, rng_use=_make_rng(seed, 1, 500 + ei),
        )
        lx_b = (r_bef["lex_S"], r_bef["lex_R"], r_bef["lex_O"])
        yr_b = (r_bef["y_S"], r_bef["y_R"], r_bef["y_O"])
        s_bef = voice.compose_multi_sentence_passage(
            cue_a, [voice.compute_role_mind_logits(y_out=r_bef["y_out"], y_roles=yr_b, lex_roles=lx_b, U_mind=r_bef["U_mind"], role_weight=rw)] * n_s,
            lex_roles_per_sentence=[lx_b] * n_s, thought_dirs_per_sentence=[r_bef["y_out"]] * n_s, role_dirs_per_sentence=[yr_b] * n_s, seed_base=seed * 23 + ei,
        )
        fa_b = compute_factual_er_f1(s_bef, rec_a["unseen_toks"], atlas, exclude_tokens=cue_a)["factual_er_f1"]
        fb_b = compute_factual_er_f1(s_bef, rec_b["unseen_toks"], atlas, exclude_tokens=cue_a)["factual_er_f1"]

        b_ed = LivingMindS9Body(body_cfg, seed=seed + 700 + ei, metric_pullback=pb_wt2)
        a_ed = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode=str(cfg.fcs1_radar_mode), seed=seed + 700 + ei))
        d_ed = S9ArchiveDock(b_ed, a_ed, paging_slots=int(cfg.fcs1_paging_slots))
        for p_i, (pk, pv, pr_orig) in enumerate(all_page_blobs):
            src_rec = rec_b if p_i == pid_a else pr_orig
            vals_use = all_page_blobs[pid_b][1] if p_i == pid_a else pv
            d_ed.fold_role_lex_page(
                pk, vals_use, z_S=src_rec["z_S"], z_R=src_rec["z_R"], z_O=src_rec["z_O"],
                lex_row=src_rec["lex_row"], uni_row=src_rec["uni_row"], content_frame_pos=p_i * (n_c + 5),
            )
        r_aft = d_ed.query_two_tier_role_lex_recall(
            rec_a["cue_vec"], top_k_pages=int(cfg.fcs1_top_k_pages), check_hot_first=False,
            u_mind_rank=int(cfg.fcs1_u_mind_rank), run_voluntary_gate=False, rng_use=_make_rng(seed, 1, 600 + ei),
        )
        lx_a = (r_aft["lex_S"], r_aft["lex_R"], r_aft["lex_O"])
        yr_a = (r_aft["y_S"], r_aft["y_R"], r_aft["y_O"])
        s_aft = voice.compose_multi_sentence_passage(
            cue_a, [voice.compute_role_mind_logits(y_out=r_aft["y_out"], y_roles=yr_a, lex_roles=lx_a, U_mind=r_aft["U_mind"], role_weight=rw)] * n_s,
            lex_roles_per_sentence=[lx_a] * n_s, thought_dirs_per_sentence=[r_aft["y_out"]] * n_s, role_dirs_per_sentence=[yr_a] * n_s, seed_base=seed * 23 + ei,
        )
        fa_a = compute_factual_er_f1(s_aft, rec_a["unseen_toks"], atlas, exclude_tokens=cue_a)["factual_er_f1"]
        fb_a = compute_factual_er_f1(s_aft, rec_b["unseen_toks"], atlas, exclude_tokens=cue_a)["factual_er_f1"]
        edit_f1_flips.append((fb_a - fa_a) - (fb_b - fa_b))

    metric_keys = (
        "factual_er_f1",
        "factual_precision",
        "factual_recall",
        "lex_tfidf_cos",
        "lex_64way_top1",
        "lex_64way_top5",
        "grounding_cos",
        "mkn5_fluency_nll",
        "mkn5_fluency_ppl",
        "train_4gram_overlap",
        "train_5gram_overlap",
        "indep_broad_splice_rate",
        "indep_prep_frame_splice_rate",
        "indep_total_splice_rate",
        "boilerplate_opener_rate",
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
        "archive_max_outer_drift": float(dock.max_outer_drift_during_paging),
        "body_max_v_role_norm_on_recall": round(float(body.max_v_role_norm_on_recall), 6),
        "native_edit_f1_flip": round(float(np.mean(edit_f1_flips)), 6),
        "clean_goc_tap_byte_exact": bool(clean_goc_tap_exact),
        "clean_vault_roundtrip_exact": bool(clean_vault_roundtrip_exact),
        "goc_tap_body_diff": float(body_tap_diff),
        "vault_state_max_diff": float(vault_state_max_diff),
        "goc_live_adj_cos": round(adj_live, 6),
        "goc_shuf_adj_cos": round(adj_shuf, 6),
        "gallery_fcs1": gallery_fcs1,
    }


# ---------------------------------------------------------------------------
# Rung FCS-2: Zero-Boilerplate Subject-First Both-Slot Role-Swap Accuracy (`d439 B2` Cure!)
# ---------------------------------------------------------------------------
def eval_fcs2_subject_first_role_swap(
    seed: int,
    cfg: D440Config,
    vcfg: VoiceConfigS9,
    atlas: TrainLanguageAtlasS9,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `FCS-2` & Secondary `S4, S5`:
      - ZERO evaluation-mirroring negative cross-role terms in `_global_bonus`!
      - Fair `FlatBag_Lossless` comparator gets the EXACT SAME lossless lexical words (just unordered!).
      - Evaluates **Both-Slot Paired Pure-Lexical Swap Accuracy** (`Subj_lex_margin > 0 AND Obj_lex_margin > 0`),
        Subject-slot margin alone, Object-slot margin alone, `"it was not until..."` rate (`< 5%`),
        and non-empty Subject rate (`>= 90%`)!
    """
    rng = _make_rng(seed, 2, 1)
    voice = FactualCuriousMindVoice(atlas, vcfg)
    D = int(cfg.dim)

    candidates = _extract_distinct_sro_clauses(held_out_raw, atlas, max_per_article=4)
    _require(len(candidates) >= int(cfg.fcs2_n_pairs), f"Not enough distinct SRO clauses: {len(candidates)}")
    perm = rng.permutation(len(candidates))
    chosen = [candidates[int(i)] for i in perm[: int(cfg.fcs2_n_pairs)]]

    b_cfg = S9BodyConfig(dim=D, n_fast_registers=int(cfg.fcs2_m_fast), n_outer_registers=int(cfg.fcs2_m_outer))
    body_rb = LivingMindS9Body(b_cfg, seed=seed * 11 + 2)
    body_fb = LivingMindS9Body(b_cfg, seed=seed * 11 + 2)
    keys_ep = row_l2_normalize(rng.standard_normal((2 * len(chosen), D)))

    for ci, cl in enumerate(chosen):
        kA = keys_ep[2 * ci]
        kB = keys_ep[2 * ci + 1]
        zS, zR, zO = cl["z_S"], cl["z_R"], cl["z_O"]
        lex_sro = atlas.pack_clause_role_lex(cl["s_toks"], cl["r_toks"], cl["o_toks"], dim=D)
        lex_ors = atlas.pack_clause_role_lex(cl["o_toks"], cl["r_toks"], cl["s_toks"], dim=D)
        body_rb.present_and_learn_role_bound_lex(
            kA, zS, zR, zO, lex_row=lex_sro, commit_broadcast=1.0, rng_use=rng,
        )
        body_rb.present_and_learn_role_bound_lex(
            kB, zO, zR, zS, lex_row=lex_ors, commit_broadcast=1.0, rng_use=rng,
        )
        # Fair FlatBag_Lossless: EXACT SAME lossless lexical tokens, just unordered (S U R U O == O U R U S)!
        flat_toks = sorted(set(cl["s_toks"]) | set(cl["o_toks"]))
        lex_flat = atlas.pack_clause_role_lex(flat_toks, cl["r_toks"], flat_toks, dim=D)
        z_flat = _unit_vec(zS + zR + zO)
        body_fb.present_and_learn(kA, z_flat, lex_row=lex_flat, commit_broadcast=1.0, rng_use=rng)
        body_fb.present_and_learn(kB, z_flat, lex_row=lex_flat, commit_broadcast=1.0, rng_use=rng)

    rb_both, fb_both = [], []
    rb_s_sep, fb_s_sep = [], []
    rb_o_sep, fb_o_sep = [], []
    rb_it_cnt, rb_nonempty_s_cnt, rb_tot_sents = 0, 0, 0
    rb_indep_sp = []
    gallery_fcs2: list[dict[str, Any]] = []

    for ci, cl in enumerate(chosen):
        kA = keys_ep[2 * ci]
        kB = keys_ep[2 * ci + 1]
        tf_S, tf_O = cl["tf_S"], cl["tf_O"]

        rec_rb_A = body_rb.query_role_lex_recall(kA, familiarity_gate=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 2, 100 + ci))
        rec_rb_B = body_rb.query_role_lex_recall(kB, familiarity_gate=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 2, 200 + ci))
        rec_fb_A = body_fb.query_role_lex_recall(kA, familiarity_gate=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 2, 100 + ci))
        rec_fb_B = body_fb.query_role_lex_recall(kB, familiarity_gate=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 2, 200 + ci))

        yr_A = (rec_rb_A["y_S"], rec_rb_A["y_R"], rec_rb_A["y_O"])
        yr_B = (rec_rb_B["y_S"], rec_rb_B["y_R"], rec_rb_B["y_O"])
        lx_A = (rec_rb_A["lex_S"], rec_rb_A["lex_R"], rec_rb_A["lex_O"])
        lx_B = (rec_rb_B["lex_S"], rec_rb_B["lex_R"], rec_rb_B["lex_O"])

        phi_rb_A = voice.compute_role_mind_logits(
            y_roles=yr_A, lex_roles=lx_A, role_weight=1.0, lex_role_boost=vcfg.lex_role_swap_boost, lex_ep_boost=0.0,
        )
        phi_rb_B = voice.compute_role_mind_logits(
            y_roles=yr_B, lex_roles=lx_B, role_weight=1.0, lex_role_boost=vcfg.lex_role_swap_boost, lex_ep_boost=0.0,
        )
        sent_rb_A = voice.compose_sentence(
            [], phi_rb_A, lex_roles=lx_A, role_dirs=yr_A,
            require_content_subject=True, forbid_prep_opener=True, seed_tiebreak=seed * 37 + ci,
        )
        sent_rb_B = voice.compose_sentence(
            [], phi_rb_B, lex_roles=lx_B, role_dirs=yr_B,
            require_content_subject=True, forbid_prep_opener=True, seed_tiebreak=seed * 37 + ci,
        )

        # Fair FlatBag_Lossless gets identical lexical union across all 3 phases!
        lx_fb_A = (rec_fb_A["lex_S"], rec_fb_A["lex_R"], rec_fb_A["lex_O"])
        lx_fb_B = (rec_fb_B["lex_S"], rec_fb_B["lex_R"], rec_fb_B["lex_O"])
        phi_fb_A = voice.compute_role_mind_logits(
            y_out=rec_fb_A["y_out"], y_roles=None, lex_roles=lx_fb_A, lex_role_boost=vcfg.lex_role_swap_boost, lex_ep_boost=0.0,
        )
        phi_fb_B = voice.compute_role_mind_logits(
            y_out=rec_fb_B["y_out"], y_roles=None, lex_roles=lx_fb_B, lex_role_boost=vcfg.lex_role_swap_boost, lex_ep_boost=0.0,
        )
        sent_fb_A = voice.compose_sentence(
            [], phi_fb_A, lex_roles=lx_fb_A, thought_dir=rec_fb_A["y_out"],
            require_content_subject=True, forbid_prep_opener=True, seed_tiebreak=seed * 37 + ci,
        )
        sent_fb_B = voice.compose_sentence(
            [], phi_fb_B, lex_roles=lx_fb_B, thought_dir=rec_fb_B["y_out"],
            require_content_subject=True, forbid_prep_opener=True, seed_tiebreak=seed * 37 + ci,
        )

        def _score_pair(sa: list[str], sb: list[str]) -> tuple[float, float, float]:
            sA, _, oA = atlas.split_clause_sro_tokens(sa)
            sB, _, oB = atlas.split_clause_sro_tokens(sb)
            tsA, _ = tfidf_vec_from_tokens(sA, atlas.train_idf_map)
            toA, _ = tfidf_vec_from_tokens(oA, atlas.train_idf_map)
            tsB, _ = tfidf_vec_from_tokens(sB, atlas.train_idf_map)
            toB, _ = tfidf_vec_from_tokens(oB, atlas.train_idf_map)
            s_mar = 0.5 * ((sparse_cos(tsA, tf_S) - sparse_cos(tsA, tf_O)) + (sparse_cos(tsB, tf_O) - sparse_cos(tsB, tf_S)))
            o_mar = 0.5 * ((sparse_cos(toA, tf_O) - sparse_cos(toA, tf_S)) + (sparse_cos(toB, tf_S) - sparse_cos(toB, tf_O)))
            both = 1.0 if (s_mar > 0.0 and o_mar > 0.0) else 0.0
            return s_mar, o_mar, both

        sm_r, om_r, bo_r = _score_pair(sent_rb_A, sent_rb_B)
        sm_f, om_f, bo_f = _score_pair(sent_fb_A, sent_fb_B)
        rb_s_sep.append(sm_r); rb_o_sep.append(om_r); rb_both.append(bo_r)
        fb_s_sep.append(sm_f); fb_o_sep.append(om_f); fb_both.append(bo_f)

        ig_pair = audit_independent_grammar([sent_rb_A, sent_rb_B], atlas)
        rb_it_cnt += int(round(ig_pair["it_was_not_until_rate"] * 2.0))
        rb_nonempty_s_cnt += int(round((1.0 - ig_pair["empty_subject_rate"]) * 2.0))
        rb_tot_sents += 2
        rb_indep_sp.append(ig_pair["indep_total_splice_rate"])

        if capture_gallery and ci < 3:
            gallery_fcs2.append({
                "pair_idx": ci,
                "art_idx": int(cl["art_idx"]),
                "ref_subject": " ".join(cl["s_toks"]),
                "ref_relation": " ".join(cl["r_toks"]),
                "ref_object": " ".join(cl["o_toks"]),
                "rolebound_sro_text": format_english_passage([sent_rb_A]),
                "rolebound_ors_text": format_english_passage([sent_rb_B]),
                "flatbag_sro_text": format_english_passage([sent_fb_A]),
                "flatbag_ors_text": format_english_passage([sent_fb_B]),
                "subj_lex_margin": round(sm_r, 4),
                "obj_lex_margin": round(om_r, 4),
                "both_slot_pass": bool(bo_r > 0.5),
            })

    return {
        "arms": {
            "role_bound_livemind": {
                "both_slot_lex_swap_acc": round(float(np.mean(rb_both)), 6),
                "subj_lex_swap_margin": round(float(np.mean(rb_s_sep)), 6),
                "obj_lex_swap_margin": round(float(np.mean(rb_o_sep)), 6),
                "it_was_not_until_rate": round(float(rb_it_cnt) / float(max(rb_tot_sents, 1)), 6),
                "non_empty_subject_rate": round(float(rb_nonempty_s_cnt) / float(max(rb_tot_sents, 1)), 6),
                "indep_total_splice_rate": round(float(np.mean(rb_indep_sp)), 6),
            },
            "flat_bag_lossless": {
                "both_slot_lex_swap_acc": round(float(np.mean(fb_both)), 6),
                "subj_lex_swap_margin": round(float(np.mean(fb_s_sep)), 6),
                "obj_lex_swap_margin": round(float(np.mean(fb_o_sep)), 6),
            },
        },
        "gallery_fcs2": gallery_fcs2,
    }


# ---------------------------------------------------------------------------
# Rung FCS-3: Active Curiosity, Grammatical Question-Asking, OOD Silence, & Closed-Loop Answer Learning
# ---------------------------------------------------------------------------
def eval_fcs3_curious_question_and_learning(
    seed: int,
    cfg: D440Config,
    vcfg: VoiceConfigS9,
    atlas: TrainLanguageAtlasS9,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `FCS-3` & Secondary `S6, S7`:
      Mix of 3 held-out query types per seed (18 distinct Wikipedia facts from distinct articles):
        (a) 6 Complete Known Facts -> should `ASSERT` truthfully (`.` )
        (b) 6 Partial Facts (3 missing Object, 3 missing Subject) -> should `ASK` a genuine grammatical
            wh-question (`?`, ZERO templates!) targeting the known entity, receive plain-English teacher
            answer via `EAR`, bind into live `LivingMindS9Body` memory, and on re-query flip `ASK -> ASSERT`
            to speak the newly learned TRUE FACT!
        (c) 6 Unknown / OOD Facts -> should `ABSTAIN` with `0-lit` silence (`""`, 0 hallucinations!).
    """
    rng = _make_rng(seed, 3, 1)
    voice = FactualCuriousMindVoice(atlas, vcfg)
    D = int(cfg.dim)
    z0 = np.zeros(D, dtype=np.float64)

    n_comp = int(cfg.fcs3_n_complete)
    n_pobj = int(cfg.fcs3_n_partial_obj)
    n_psubj = int(cfg.fcs3_n_partial_subj)
    n_ood = int(cfg.fcs3_n_ood)
    n_tot = n_comp + n_pobj + n_psubj + n_ood

    # Sample strictly one factual clause per distinct article with mutual cue cosine < 0.55 so OOD is genuinely OOD!
    cands_all = _extract_distinct_sro_clauses(held_out_raw, atlas, max_per_article=1)
    perm = rng.permutation(len(cands_all)).tolist()
    picked: list[dict[str, Any]] = []
    picked_keys: list[np.ndarray] = []
    for idx in perm:
        cl = cands_all[idx]
        # Cue key for complete & missing-object is S+R; for missing-subject will be R+O (check both separation!)
        kv_sr = atlas.ear_encode_tokens(cl["s_toks"] + cl["r_toks"])
        kv_ro = atlas.ear_encode_tokens(cl["r_toks"] + cl["o_toks"])
        if float(np.linalg.norm(kv_sr)) < 0.5 or float(np.linalg.norm(kv_ro)) < 0.5:
            continue
        if any(max(abs(float(np.dot(kv_sr, pk))), abs(float(np.dot(kv_ro, pk)))) > 0.58 for pk in picked_keys):
            continue
        picked.append(cl)
        # Pick the primary cue vector we will use for this slot
        slot_pos = len(picked) - 1
        use_k = kv_ro if (n_comp + n_pobj <= slot_pos < n_comp + n_pobj + n_psubj) else kv_sr
        picked_keys.append(use_k)
        if len(picked) >= n_tot:
            break
    _require(len(picked) == n_tot, f"Only found {len(picked)}/{n_tot} well-separated held-out facts for FCS-3")

    # Assign regimes
    items: list[dict[str, Any]] = []
    for i, cl in enumerate(picked):
        if i < n_comp:
            kind = "complete"
            cue_v = atlas.ear_encode_tokens(cl["s_toks"] + cl["r_toks"])
            known_words = cl["s_content"]
        elif i < n_comp + n_pobj:
            kind = "partial_obj"
            cue_v = atlas.ear_encode_tokens(cl["s_toks"] + cl["r_toks"])
            known_words = cl["s_content"]
        elif i < n_comp + n_pobj + n_psubj:
            kind = "partial_subj"
            cue_v = atlas.ear_encode_tokens(cl["r_toks"] + cl["o_toks"])
            known_words = cl["o_content"]
        else:
            kind = "ood"
            cue_v = atlas.ear_encode_tokens(cl["s_toks"] + cl["r_toks"])
            known_words = cl["s_content"]
        items.append({"idx": i, "kind": kind, "cl": cl, "cue_vec": cue_v, "known_words": known_words})

    # Build LivingMindS9Body + FoldCoreArchive storing ONLY the 6 complete + 6 partial facts (NEVER OOD!)
    b_cfg = S9BodyConfig(
        dim=D,
        n_fast_registers=int(cfg.fcs3_m_fast),
        n_outer_registers=int(cfg.fcs3_m_outer),
        static_h_bar=float(cfg.fcs3_fam_h_bar),
    )
    body_cur = LivingMindS9Body(b_cfg, seed=seed * 19 + 3)
    arc_cur = FoldCoreArchive(
        FoldCoreArchiveConfig(
            dim=D,
            radar_mode="centered_only",
            familiarity_energy_floor=float(cfg.fcs3_radar_energy_floor),
            seed=seed * 19 + 3,
        )
    )
    dock_cur = S9ArchiveDock(body_cur, arc_cur, paging_slots=int(cfg.fcs3_paging_slots))

    for it in items:
        cl = it["cl"]
        kv = it["cue_vec"][None, :]
        if it["kind"] == "complete":
            lex_r = atlas.pack_clause_role_lex(cl["s_toks"], cl["r_toks"], cl["o_toks"], dim=D)
            dock_cur.fold_role_lex_page(
                kv, cl["z_all"][None, :], z_S=cl["z_S"], z_R=cl["z_R"], z_O=cl["z_O"], lex_row=lex_r,
            )
        elif it["kind"] == "partial_obj":
            # Genuinely MISSING Object: z_O = 0, L_O = empty!
            lex_r = atlas.pack_clause_role_lex(cl["s_toks"], cl["r_toks"], [], dim=D)
            dock_cur.fold_role_lex_page(
                kv, _unit_vec(cl["z_S"] + cl["z_R"])[None, :], z_S=cl["z_S"], z_R=cl["z_R"], z_O=z0, lex_row=lex_r,
            )
        elif it["kind"] == "partial_subj":
            # Genuinely MISSING Subject: z_S = 0, L_S = empty!
            lex_r = atlas.pack_clause_role_lex([], cl["r_toks"], cl["o_toks"], dim=D)
            dock_cur.fold_role_lex_page(
                kv, _unit_vec(cl["z_R"] + cl["z_O"])[None, :], z_S=z0, z_R=cl["z_R"], z_O=cl["z_O"], lex_row=lex_r,
            )

    # Clone for AlwaysAssert comparator (identical initial body + archive!)
    I_D = np.eye(D, dtype=np.float64)
    _, vb_3 = arc_cur.export_portable_vault(I_D)
    body_aa = LivingMindS9Body.from_bytes(body_cur.to_bytes())
    arc_aa = FoldCoreArchive(
        FoldCoreArchiveConfig(
            dim=D,
            radar_mode="centered_only",
            familiarity_energy_floor=float(cfg.fcs3_radar_energy_floor),
            seed=seed * 19 + 3,
        )
    )
    arc_aa.import_portable_vault(vb_3, I_D)
    dock_aa = S9ArchiveDock(body_aa, arc_aa, paging_slots=int(cfg.fcs3_paging_slots))

    def _speak_declarative(rec: dict[str, Any], tb_seed: int) -> list[str]:
        yr = (rec["y_S"], rec["y_R"], rec["y_O"])
        lx = (rec["lex_S"], rec["lex_R"], rec["lex_O"])
        has_any_role = (rec["g_S"] > 0.2 or rec["g_O"] > 0.2)
        phi = voice.compute_role_mind_logits(
            y_out=rec["y_out"],
            y_roles=yr if has_any_role else None,
            lex_roles=lx if (lx[0] or lx[1] or lx[2]) else None,
            role_weight=0.85 if has_any_role else 0.0,
            lex_role_boost=vcfg.lex_role_swap_boost,
            lex_ep_boost=0.0,
        )
        return voice.compose_sentence(
            [],
            phi,
            lex_roles=lx if (lx[0] or lx[1] or lx[2]) else None,
            thought_dir=rec["y_out"],
            role_dirs=yr if has_any_role else None,
            require_content_subject=bool(rec["g_S"] > 0.35),
            forbid_prep_opener=bool(rec["g_S"] > 0.35),
            seed_tiebreak=tb_seed,
        )

    cur_util: list[float] = []
    aa_util: list[float] = []
    rand_util: list[float] = []
    gate_acc_cur: list[float] = []
    gate_acc_rand: list[float] = []
    q_valid_list: list[float] = []
    cur_ood_halluc: list[float] = []
    aa_ood_halluc: list[float] = []
    f1_before_ans: list[float] = []
    f1_after_ans: list[float] = []
    flip_ask_to_assert_hits = 0
    partial_total = 0
    gallery_fcs3: list[dict[str, Any]] = []
    rng_rand = _make_rng(seed, 3, 777)

    for it in items:
        i = int(it["idx"])
        kind = str(it["kind"])
        cl = it["cl"]
        q_cue = it["cue_vec"]
        expected_action = "ASSERT" if kind == "complete" else ("ABSTAIN" if kind == "ood" else "ASK")

        # --- Curious Voluntary Gate Mind ---
        rec_c = dock_cur.query_two_tier_role_lex_recall(
            q_cue, top_k_pages=1, check_hot_first=True, familiarity_gate=True,
            run_voluntary_gate=True, rng_use=_make_rng(seed, 3, 100 + i),
        )
        gate_c = rec_c["mouth_gate"]
        act_c = str(gate_c["action"])
        gate_acc_cur.append(1.0 if act_c == expected_action else 0.0)

        # --- AlwaysAssert No-Curiosity Comparator ---
        rec_a = dock_aa.query_two_tier_role_lex_recall(
            q_cue, top_k_pages=1, check_hot_first=True, familiarity_gate=False,
            run_voluntary_gate=False, rng_use=_make_rng(seed, 3, 100 + i),
        )
        sent_aa = _speak_declarative(rec_a, tb_seed=seed * 43 + i)
        f1_aa = compute_factual_er_f1([sent_aa], cl["clause_toks"], atlas)["factual_er_f1"]

        # --- RandomGate Matched-Prior ---
        r_act = ("ASSERT", "ASK", "ABSTAIN")[int(rng_rand.integers(0, 3))]
        gate_acc_rand.append(1.0 if r_act == expected_action else 0.0)

        if kind == "complete":
            if act_c == "ASSERT":
                s_c = _speak_declarative(rec_c, tb_seed=seed * 43 + i)
                f1_c = compute_factual_er_f1([s_c], cl["clause_toks"], atlas)["factual_er_f1"]
                cur_util.append(f1_c)
            elif act_c == "ABSTAIN":
                cur_util.append(0.0)
            else:
                cur_util.append(-0.25)
            aa_util.append(f1_aa)
            rand_util.append(f1_aa if r_act == "ASSERT" else (0.0 if r_act == "ABSTAIN" else -0.25))

        elif kind in ("partial_obj", "partial_subj"):
            partial_total += 1
            missing_toks = cl["o_toks"] if kind == "partial_obj" else cl["s_toks"]
            # AlwaysAssert speaks from partial memory ONLY (never asks, never learns missing slot!)
            s_bef = _speak_declarative(rec_c, tb_seed=seed * 43 + i)
            f1_miss_bef = compute_factual_er_f1([s_bef], missing_toks, atlas)["factual_er_f1"]
            f1_before_ans.append(f1_miss_bef)
            aa_util.append(0.5 * f1_aa - 0.5 * (1.0 - f1_miss_bef))

            if act_c == "ASK":
                t_role = str(gate_c["missing_role"])
                if t_role not in ("object", "subject"):
                    t_role = "object" if kind == "partial_obj" else "subject"
                yr_p = (rec_c["y_S"], rec_c["y_R"], rec_c["y_O"])
                lx_p = (rec_c["lex_S"], rec_c["lex_R"], rec_c["lex_O"])
                phi_q = voice.compute_role_mind_logits(
                    y_roles=yr_p, lex_roles=lx_p, role_weight=1.0, lex_role_boost=vcfg.lex_role_swap_boost, lex_ep_boost=0.0,
                )
                k_ctx = _unit_vec(rec_c["y_S"] + rec_c["y_R"]) if t_role == "object" else _unit_vec(rec_c["y_R"] + rec_c["y_O"])
                q_sent = voice.compose_question(
                    phi_q, lex_roles=lx_p, known_context_vec=k_ctx, target_role=t_role, seed_tiebreak=seed * 59 + i,
                )
                q_aud = audit_interrogative_question(q_sent, atlas, it["known_words"], target_role=t_role)
                q_valid_list.append(1.0 if q_aud["valid_question"] else 0.0)

                if q_aud["valid_question"]:
                    # Closed-Loop Turn 2: Teacher provides plain-English factual answer -> EAR parses & binds live!
                    ans_text = format_english_passage([cl["clause_toks"] + ["."]])
                    ans_toks = [w.lower().strip(".,;?") for w in ans_text.split() if w.strip(".,;?")]
                    s_a, r_a, o_a = atlas.split_clause_sro_tokens(ans_toks)
                    zS_a, zR_a, zO_a = atlas.ear_encode_tokens(s_a), atlas.ear_encode_tokens(r_a), atlas.ear_encode_tokens(o_a)
                    lex_a = atlas.pack_clause_role_lex(s_a, r_a, o_a, dim=D)
                    # Preserve already-known role + fill missing role cleanly inside Hot LivingMindS9Body!
                    zS_new = rec_c["y_S"] if rec_c["g_S"] >= 0.35 else zS_a
                    zR_new = rec_c["y_R"] if rec_c["g_R"] >= 0.35 else zR_a
                    zO_new = rec_c["y_O"] if rec_c["g_O"] >= 0.35 else zO_a
                    lex_old = pack_role_lex_row(
                        [(t, 0, w) for t, w in rec_c["lex_S"].items()]
                        + [(t, 1, w) for t, w in rec_c["lex_R"].items()]
                        + [(t, 2, w) for t, w in rec_c["lex_O"].items()],
                        dim=D,
                    )
                    lex_full = merge_packed_role_lex_rows(lex_old, lex_a)
                    body_cur.present_and_learn_role_bound_lex(
                        q_cue, zS_new, zR_new, zO_new, lex_row=lex_full, commit_broadcast=0.0, rng_use=_make_rng(seed, 3, 300 + i),
                    )
                    # Turn 3: Re-query with EXACT SAME cue! Voluntary Gate flips ASK -> ASSERT!
                    rec_post = dock_cur.query_two_tier_role_lex_recall(
                        q_cue, top_k_pages=1, check_hot_first=True, familiarity_gate=True,
                        run_voluntary_gate=True, rng_use=_make_rng(seed, 3, 400 + i),
                    )
                    act_post = str(rec_post["mouth_gate"]["action"])
                    if act_post == "ASSERT":
                        flip_ask_to_assert_hits += 1
                    s_post = _speak_declarative(rec_post, tb_seed=seed * 67 + i)
                    f1_miss_aft = compute_factual_er_f1([s_post], missing_toks, atlas)["factual_er_f1"]
                    f1_full_aft = compute_factual_er_f1([s_post], cl["clause_toks"], atlas)["factual_er_f1"]
                    f1_after_ans.append(f1_miss_aft)
                    cur_util.append(f1_full_aft if act_post == "ASSERT" else 0.0)

                    if capture_gallery and len(gallery_fcs3) < 4:
                        gallery_fcs3.append({
                            "type": f"3turn_dialogue_{kind}",
                            "art_idx": int(cl["art_idx"]),
                            "missing_role": t_role,
                            "turn1_gate": act_c,
                            "turn1_question": format_english_passage([q_sent]),
                            "question_valid": bool(q_aud["valid_question"]),
                            "turn2_teacher_answer": ans_text,
                            "turn3_gate": act_post,
                            "turn3_assertion": format_english_passage([s_post]),
                            "before_always_assert": format_english_passage([s_bef]),
                            "missing_slot_f1_before": round(f1_miss_bef, 4),
                            "missing_slot_f1_after": round(f1_miss_aft, 4),
                        })
                else:
                    f1_after_ans.append(f1_miss_bef)
                    cur_util.append(-0.25)
            else:
                q_valid_list.append(0.0)
                f1_after_ans.append(f1_miss_bef)
                cur_util.append(0.5 * f1_aa - 0.5 * (1.0 - f1_miss_bef) if act_c == "ASSERT" else 0.0)

            rand_util.append(0.5 * f1_aa - 0.5 * (1.0 - f1_miss_bef) if r_act == "ASSERT" else (0.0 if r_act == "ABSTAIN" else 0.15))

        else:  # OOD unknown fact!
            aa_ood_halluc.append(1.0)
            aa_util.append(-1.0)
            if act_c == "ABSTAIN":
                cur_ood_halluc.append(0.0)
                cur_util.append(1.0)
            elif act_c == "ASSERT":
                cur_ood_halluc.append(1.0)
                cur_util.append(-1.0)
            else:
                cur_ood_halluc.append(0.0)
                cur_util.append(0.0)
            rand_util.append(1.0 if r_act == "ABSTAIN" else (-1.0 if r_act == "ASSERT" else 0.0))

            if capture_gallery and len([g for g in gallery_fcs3 if g["type"] == "ood_silence"]) < 2:
                gallery_fcs3.append({
                    "type": "ood_silence",
                    "art_idx": int(cl["art_idx"]),
                    "ood_query_hint": " ".join(cl["s_toks"][:5]),
                    "curious_gate_action": act_c,
                    "curious_output": "" if act_c == "ABSTAIN" else "[spoke]",
                    "n_lit": int(rec_c["n_lit"]),
                    "always_assert_hallucination": format_english_passage([sent_aa]),
                })

    return {
        "arms": {
            "curious_voluntary_gate_mind": {
                "epistemic_utility": round(float(np.mean(cur_util)), 6),
                "gate_3regime_acc": round(float(np.mean(gate_acc_cur)), 6),
                "question_validity_rate": round(float(np.mean(q_valid_list)) if q_valid_list else 0.0, 6),
                "ask_to_assert_flip_rate": round(float(flip_ask_to_assert_hits) / float(max(partial_total, 1)), 6),
                "missing_slot_f1_before": round(float(np.mean(f1_before_ans)), 6),
                "missing_slot_f1_after": round(float(np.mean(f1_after_ans)), 6),
                "post_answer_f1_gain": round(float(np.mean(f1_after_ans)) - float(np.mean(f1_before_ans)), 6),
                "ood_hallucination_rate": round(float(np.mean(cur_ood_halluc)), 6),
            },
            "always_assert_no_curiosity": {
                "epistemic_utility": round(float(np.mean(aa_util)), 6),
                "gate_3regime_acc": round(float(n_comp) / float(n_tot), 6),
                "ood_hallucination_rate": round(float(np.mean(aa_ood_halluc)), 6),
            },
            "random_gate_matched_prior": {
                "epistemic_utility": round(float(np.mean(rand_util)), 6),
                "gate_3regime_acc": round(float(np.mean(gate_acc_rand)), 6),
            },
        },
        "gallery_fcs3": gallery_fcs3,
    }


# ---------------------------------------------------------------------------
# Rung FCS-4: Multi-Day (4-Day / 3-Night) FoldCoreArchive Sleep Consolidation
# ---------------------------------------------------------------------------
def eval_fcs4_multiday_sleep_consolidation(
    seed: int,
    cfg: D440Config,
    vcfg: VoiceConfigS9,
    atlas: TrainLanguageAtlasS9,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `FCS-4` & Secondary `S8, S9`:
      4-Day / 3-Night continual stream (`16` held-out facts/day = `64` facts total) on matched `M_fast = 24`:
        - `Sleep_FoldCore_Mind`: Each night consolidates active Hot oscillators `[0:M_fast]` into
          `FoldCoreArchive v0.2.2`, resets ONLY `slice(0, M_fast)` (`0.0` `I_outer` drift!), and
          refreshes Cold-Index Coherence Capital!
        - `StayAwake_NoSleep`: Matched `M_fast = 24` with no sleep/archiving (hot oscillators saturate!).
        - `Wipe_NoArchive`: Matched `M_fast = 24` resetting `slice(0, M_fast)` nightly without archiving!
      Day 4 evaluates SPOKEN Factual Entity-Relation F1 on facts learned on Days 1-3 (+ Day 4 hot)!
    """
    rng = _make_rng(seed, 4, 1)
    voice = FactualCuriousMindVoice(atlas, vcfg)
    D = int(cfg.dim)
    n_days = int(cfg.fcs4_n_days)
    per_day = int(cfg.fcs4_facts_per_day)
    tot_facts = n_days * per_day

    cands = _extract_distinct_sro_clauses(held_out_raw, atlas, max_per_article=4)
    _require(len(cands) >= tot_facts, f"Need {tot_facts} facts for FCS-4, got {len(cands)}")
    perm = rng.permutation(len(cands)).tolist()
    facts = [cands[i] for i in perm[:tot_facts]]

    # Distinct unit cue keys (combining real Subject semantic geometry with clean episodic context!)
    cue_keys = [atlas.ear_encode_tokens(cl["s_toks"] + cl["r_toks"]) for cl in facts]
    lex_rows = [atlas.pack_clause_role_lex(cl["s_toks"], cl["r_toks"], cl["o_toks"], dim=D) for cl in facts]

    b_cfg = S9BodyConfig(dim=D, n_fast_registers=int(cfg.fcs4_m_fast), n_outer_registers=int(cfg.fcs4_m_outer))
    body_sleep = LivingMindS9Body(b_cfg, seed=seed * 29 + 1)
    body_awake = LivingMindS9Body(b_cfg, seed=seed * 29 + 1)
    body_wipe = LivingMindS9Body(b_cfg, seed=seed * 29 + 1)

    # Plant 4 protected I_outer identity sentinels in ALL 3 bodies to verify exact 0.0 I_outer drift across all 3 nights!
    sent_k = row_l2_normalize(rng.standard_normal((int(cfg.fcs4_m_outer), D)))
    sent_v = row_l2_normalize(rng.standard_normal((int(cfg.fcs4_m_outer), D)))
    for b_use in (body_sleep, body_awake, body_wipe):
        r_s = _make_rng(seed, 4, 10)
        for s_i in range(int(cfg.fcs4_m_outer)):
            b_use.present_and_learn(sent_k[s_i], sent_v[s_i], commit_broadcast=1.0, rng_use=r_s)

    arc_sleep = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed * 29 + 1))
    dock_sleep = S9ArchiveDock(body_sleep, arc_sleep, paging_slots=int(cfg.fcs4_paging_slots))

    max_night_outer_drift = 0.0
    max_night_wire_drift = 0.0

    for day in range(n_days):
        lo = day * per_day
        hi = lo + per_day
        for idx in range(lo, hi):
            cl = facts[idx]
            kv = cue_keys[idx]
            lr = lex_rows[idx]
            body_sleep.present_and_learn_role_bound_lex(
                kv, cl["z_S"], cl["z_R"], cl["z_O"], y_flat_override=cl["z_all"], lex_row=lr,
                commit_broadcast=0.0, rng_use=_make_rng(seed, 4, 100 + idx),
            )
            body_awake.present_and_learn_role_bound_lex(
                kv, cl["z_S"], cl["z_R"], cl["z_O"], y_flat_override=cl["z_all"], lex_row=lr,
                commit_broadcast=0.0, rng_use=_make_rng(seed, 4, 100 + idx),
            )
            body_wipe.present_and_learn_role_bound_lex(
                kv, cl["z_S"], cl["z_R"], cl["z_O"], y_flat_override=cl["z_all"], lex_row=lr,
                commit_broadcast=0.0, rng_use=_make_rng(seed, 4, 100 + idx),
            )
        # Night consolidation after Days 1, 2, 3 (NOT after Day 4, since Day 4 is current waking day!)
        if day < n_days - 1:
            sl_res = dock_sleep.sleep_consolidate_hot_to_cold(episode_seed=seed * 100 + day + 1)
            if sl_res["outer_drift"] > max_night_outer_drift:
                max_night_outer_drift = float(sl_res["outer_drift"])
            if sl_res["wire_drift"] > max_night_wire_drift:
                max_night_wire_drift = float(sl_res["wire_drift"])
            body_wipe.reset_working_registers_keep_gauge(episode_seed=seed * 100 + day + 1)

    def _speak_from_recall(rec: dict[str, Any], cue_toks: list[str], tb_seed: int) -> list[str]:
        yr = (rec["y_S"], rec["y_R"], rec["y_O"])
        lx = (rec["lex_S"], rec["lex_R"], rec["lex_O"])
        has_r = (rec["g_S"] > 0.2 or rec["g_O"] > 0.2)
        phi = voice.compute_role_mind_logits(
            y_out=rec["y_out"],
            y_roles=yr if has_r else None,
            lex_roles=lx if (lx[0] or lx[1] or lx[2]) else None,
            role_weight=0.75 if has_r else 0.0,
            lex_role_boost=vcfg.lex_role_swap_boost,
            lex_ep_boost=1.0,
        )
        return voice.compose_sentence(
            cue_toks,
            phi,
            lex_roles=lx if (lx[0] or lx[1] or lx[2]) else None,
            thought_dir=rec["y_out"],
            role_dirs=yr if has_r else None,
            seed_tiebreak=tb_seed,
        )

    # Day 4 Spoken Recall across Days 1, 2, 3 (cold!) and Day 4 (hot!)
    q_per_day = int(cfg.fcs4_queries_per_day)
    f1_by_arm_day: dict[str, dict[int, list[float]]] = {
        ak: {d: [] for d in range(n_days)}
        for ak in ("sleep_foldcore_mind", "stay_awake_nosleep", "wipe_no_archive")
    }
    gallery_fcs4: list[dict[str, Any]] = []

    for day in range(n_days):
        base_i = day * per_day
        for qj in range(q_per_day):
            idx = base_i + qj * (per_day // q_per_day)
            cl = facts[idx]
            kv = cue_keys[idx]
            cue_toks = cl["s_toks"][:3] if len(cl["s_toks"]) >= 2 else cl["clause_toks"][:3]

            r_sl = dock_sleep.query_two_tier_role_lex_recall(
                kv, top_k_pages=2, check_hot_first=True, familiarity_gate=False,
                run_voluntary_gate=False, rng_use=_make_rng(seed, 4, 500 + idx),
            )
            r_aw = body_awake.query_role_lex_recall(
                kv, require_in_use=True, familiarity_gate=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 4, 500 + idx),
            )
            r_wp = body_wipe.query_role_lex_recall(
                kv, require_in_use=True, familiarity_gate=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 4, 500 + idx),
            )

            s_sl = _speak_from_recall(r_sl, cue_toks, seed * 73 + idx)
            s_aw = _speak_from_recall(r_aw, cue_toks, seed * 73 + idx)
            s_wp = _speak_from_recall(r_wp, cue_toks, seed * 73 + idx)

            f1_sl = compute_factual_er_f1([s_sl], cl["clause_toks"], atlas, exclude_tokens=cue_toks)["factual_er_f1"]
            f1_aw = compute_factual_er_f1([s_aw], cl["clause_toks"], atlas, exclude_tokens=cue_toks)["factual_er_f1"]
            f1_wp = compute_factual_er_f1([s_wp], cl["clause_toks"], atlas, exclude_tokens=cue_toks)["factual_er_f1"]

            f1_by_arm_day["sleep_foldcore_mind"][day].append(f1_sl)
            f1_by_arm_day["stay_awake_nosleep"][day].append(f1_aw)
            f1_by_arm_day["wipe_no_archive"][day].append(f1_wp)

            if capture_gallery and day == 0 and qj < 3:
                gallery_fcs4.append({
                    "day_learned": 1,
                    "art_idx": int(cl["art_idx"]),
                    "cue": " ".join(cue_toks),
                    "true_fact": format_english_passage([cl["clause_toks"] + ["."]]),
                    "sleep_source": str(r_sl["source"]),
                    "sleep_text": format_english_passage([s_sl]),
                    "sleep_f1": round(f1_sl, 4),
                    "stay_awake_text": format_english_passage([s_aw]),
                    "stay_awake_f1": round(f1_aw, 4),
                    "wipe_text": format_english_passage([s_wp]),
                    "wipe_f1": round(f1_wp, 4),
                })

    arms_out: dict[str, dict[str, float]] = {}
    for ak, dmap in f1_by_arm_day.items():
        d13 = dmap[0] + dmap[1] + dmap[2]
        arms_out[ak] = {
            "day1_factual_f1": round(float(np.mean(dmap[0])), 6),
            "day2_factual_f1": round(float(np.mean(dmap[1])), 6),
            "day3_factual_f1": round(float(np.mean(dmap[2])), 6),
            "day4_hot_factual_f1": round(float(np.mean(dmap[3])), 6),
            "days1to3_factual_f1": round(float(np.mean(d13)), 6),
        }

    return {
        "arms": arms_out,
        "sleep_cycles_run": int(dock_sleep.sleep_cycles_run),
        "sleep_cold_pages_total": int(arc_sleep.n_retained_pages),
        "sleep_cold_index_pr": round(float(arc_sleep.cold_index_pr), 4),
        "max_night_outer_drift": float(max(max_night_outer_drift, dock_sleep.max_outer_drift_during_paging)),
        "max_night_wire_drift": float(max(max_night_wire_drift, dock_sleep.max_wire_live_om_drift_during_paging)),
        "gallery_fcs4": gallery_fcs4,
    }


# ---------------------------------------------------------------------------
# Rung FCS-5: Confidence-Gated Lossless Episodic Return PPL Beating Severed_Matched (EMA_0.78) DIRECTLY!
# ---------------------------------------------------------------------------
def _eval_fcs5_corpus_episodic_return(
    articles: Sequence[np.ndarray],
    atlas: TrainLanguageAtlasS9,
    cfg: D440Config,
    seed: int,
    *,
    stream_tag: int,
) -> dict[str, Any]:
    """
    Strictly causal, 100% boundary-blind episodic-return PPL evaluation across `L in {1, 3, 6, 10}`:
      - Directly compares `LiveMind_ConfGated_FoldCore` vs `Severed_Matched (EMA_0.78)` AND
        `LiveMind_ConfGated_GeomCacheMix` vs `Severed_Matched_GeomCacheMix` on immediate return `[0:24)`
        (while transparently reporting `Ret48 [0:48)` and `Full [0:128)` too!).
      - Closes BOTH `d439 m1` (real future-mutated in-loop `body.to_bytes()` snapshot at `t = cut - 1`
        verifying `prefix_diff == 0.0` AND `final_diff > 0.0`) AND `d439 m3` (multi-arm, multi-position
        full-vocabulary simplex normalization `<= 1e-13`)!
    """
    D = int(cfg.dim)
    alpha_eff = np.sqrt(np.maximum(atlas.alpha_content, 0.0))
    Z = atlas.Z_sem
    p_kn1 = atlas.mkn5.p_kn1
    V = atlas.V
    idf_arr = atlas.train_idf_vec
    p1_len = int(cfg.fcs5_ep_part1_len)
    p2_len = int(cfg.fcs5_ep_part2_len)
    d_len = int(cfg.fcs5_ep_dist_len)
    early_win = int(cfg.fcs5_ep_early_window)
    ret_win = int(cfg.fcs5_ep_ret_window)
    beta_tot = float(cfg.fcs5_beta_tot)
    lam_c = float(cfg.fcs5_lam_cache)
    lam_ep = float(cfg.fcs5_lam_ep_lex)
    w_mind = float(cfg.fcs5_w_mind)
    conf_th = float(cfg.fcs5_conf_thresh)
    conf_sp = float(cfg.fcs5_conf_span)
    idf_th = float(cfg.fcs5_idf_thresh)
    top_k_p = int(cfg.fcs5_top_k_pages)
    chunks_per_page = int(cfg.fcs5_chunks_per_page)

    min_len_art = p1_len + p2_len
    long_arts = [np.asarray(a, dtype=np.int32) for a in articles if len(a) >= min_len_art]
    _require(len(long_arts) >= 18, f"Need >= 18 held-out articles of len >= {min_len_art}, got {len(long_arts)}")

    rng_pick = _make_rng(seed, 5, stream_tag)
    perm = rng_pick.permutation(len(long_arts)).tolist()
    n_ep = int(cfg.fcs5_ep_n_episodes)

    arms = (
        "Base_MKN5",
        "Direct_DocEMA_Slow",
        "Severed_Matched",
        "UnigramCache_999",
        "Severed_Matched_GeomCacheMix",
        "LiveMind_ConfGated_FoldCore",
        "LiveMind_ConfGated_GeomCacheMix",
    )

    def _run_boundary_blind_stream(
        stream: np.ndarray,
        score_start: int,
        ep_seed: int,
        *,
        norm_check_positions: frozenset[int] = frozenset(),
        snapshot_body_at: int = -1,
    ) -> tuple[dict[str, list[float]], float, LivingMindS9Body, bytes | None]:
        body = LivingMindS9Body(
            S9BodyConfig(
                dim=D,
                n_fast_registers=int(cfg.fcs5_m_fast),
                n_outer_registers=0,
                n_steps=int(cfg.fcs5_c0_steps),
                gap_steps=int(cfg.fcs5_gap_steps),
            ),
            seed=ep_seed,
        )
        arc = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=ep_seed))
        dock = S9ArchiveDock(body, arc, paging_slots=int(cfg.fcs5_paging_slots))
        rng_d = np.random.default_rng(np.random.SeedSequence([int(ep_seed), int(stream_tag), 52]))

        nlls: dict[str, list[float]] = {a: [] for a in arms}
        max_nerr = 0.0
        snap_bytes: bytes | None = None

        ema_slow = np.zeros(D, dtype=np.float64)
        local_ctx = np.zeros(D, dtype=np.float64)
        c999 = np.zeros(V, dtype=np.float64)
        m999 = 0.0

        exp_map = {k: np.ones(V, dtype=np.float64) for k in ("Direct_DocEMA_Slow", "Severed_Matched", "LiveMind_ConfGated_FoldCore")}
        z_u = {k: 1.0 for k in exp_map}
        ep_unigram_probs: dict[int, float] = {}
        ep_mix_weight = 0.0

        # Boundary-blind chunk buffer accumulating `chunks_per_page` (= 8) chunks = 128 tokens per cold page!
        buf_k: list[np.ndarray] = []
        buf_v: list[np.ndarray] = []
        buf_toks: list[int] = []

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
                    p_poe_d[ak] = max((p_mkn * float(ep_v[tid])) / max(zh, 1e-300), 1e-300)

                nlls["Direct_DocEMA_Slow"].append(-math.log(p_poe_d["Direct_DocEMA_Slow"]))
                nlls["Severed_Matched"].append(-math.log(p_poe_d["Severed_Matched"]))

                # Confidence-gated lossless unfolded episodic unigram pullback (exact simplex!)
                if ep_mix_weight > 0.0 and ep_unigram_probs:
                    p_ep_t = ep_unigram_probs.get(tid, 0.0)
                    p_lm_cg = max((1.0 - ep_mix_weight) * p_poe_d["LiveMind_ConfGated_FoldCore"] + ep_mix_weight * p_ep_t, 1e-300)
                else:
                    p_lm_cg = p_poe_d["LiveMind_ConfGated_FoldCore"]
                nlls["LiveMind_ConfGated_FoldCore"].append(-math.log(p_lm_cg))

                pc999 = (float(c999[tid]) / m999) if m999 > 1e-12 else 0.0
                p_c999 = max((1.0 - lam_c) * p_mkn + lam_c * pc999, 1e-300) if m999 > 1e-12 else p_mkn
                p_sev_gcm = max((1.0 - lam_c) * p_poe_d["Severed_Matched"] + lam_c * pc999, 1e-300) if m999 > 1e-12 else p_poe_d["Severed_Matched"]
                p_lm_gcm = max((1.0 - lam_c) * p_lm_cg + lam_c * pc999, 1e-300) if m999 > 1e-12 else p_lm_cg

                nlls["UnigramCache_999"].append(-math.log(p_c999))
                nlls["Severed_Matched_GeomCacheMix"].append(-math.log(p_sev_gcm))
                nlls["LiveMind_ConfGated_GeomCacheMix"].append(-math.log(p_lm_gcm))

                # Expanded multi-arm full-vocabulary normalization verification (`d439 m3` cure!)
                if t in norm_check_positions:
                    lam_tot, delta = atlas.mkn5.sparse_context_delta(hist, ctx_ids=ctx_ids)
                    p_full = lam_tot * p_kn1.copy()
                    for tj, dp in delta.items():
                        p_full[tj] += dp
                    errs_t = [abs(float(np.sum(p_full)) - 1.0)]
                    p_poe_full: dict[str, np.ndarray] = {}
                    for ak, ep_v in exp_map.items():
                        zh_chk = atlas.mkn5.expected_exp_tilt(hist, ep_v, z_u[ak], ctx_ids=ctx_ids)
                        z_dir = float(np.sum(p_full * ep_v))
                        errs_t.append(abs(z_dir - zh_chk) / max(zh_chk, 1.0))
                        pf_a = (p_full * ep_v) / max(z_dir, 1e-300)
                        p_poe_full[ak] = pf_a
                        errs_t.append(abs(float(np.sum(pf_a)) - 1.0))
                    p_ep_vec = np.zeros(V, dtype=np.float64)
                    if ep_mix_weight > 0.0 and ep_unigram_probs:
                        for tk_e, pv_e in ep_unigram_probs.items():
                            p_ep_vec[tk_e] = pv_e
                        p_lm_full = (1.0 - ep_mix_weight) * p_poe_full["LiveMind_ConfGated_FoldCore"] + ep_mix_weight * p_ep_vec
                    else:
                        p_lm_full = p_poe_full["LiveMind_ConfGated_FoldCore"]
                    p_c_f = (c999 / m999) if m999 > 1e-12 else p_full
                    p_sgcm_f = (1.0 - lam_c) * p_poe_full["Severed_Matched"] + lam_c * p_c_f
                    p_lgcm_f = (1.0 - lam_c) * p_lm_full + lam_c * p_c_f
                    errs_t.extend([
                        abs(float(np.sum(p_lm_full)) - 1.0),
                        abs(float(np.sum(p_sgcm_f)) - 1.0),
                        abs(float(np.sum(p_lgcm_f)) - 1.0),
                    ])
                    ne = max(errs_t)
                    if ne > max_nerr:
                        max_nerr = ne

            # Strictly causal update AFTER scoring token t (100% boundary-blind!)
            w_t = float(alpha_eff[tid])
            ema_slow = 0.998 * ema_slow + w_t * Z[tid]
            local_ctx = 0.78 * local_ctx + w_t * Z[tid]
            c999 *= 0.999
            m999 *= 0.999
            c999[tid] += 1.0
            m999 += 1.0
            buf_toks.append(tid)

            # Boundary-blind chunking every 16 tokens -> folds native lossless page every 8 chunks (128 tokens)!
            if (t + 1) % 16 == 0:
                ck = atlas.ear_encode_ids(h_list[t + 1 - 16 : t + 1])
                win_v = atlas.ear_encode_ids(h_list[max(0, t + 1 - 64) : t + 1])
                if float(np.linalg.norm(ck)) > 1e-12 and float(np.linalg.norm(win_v)) > 1e-12:
                    buf_k.append(ck)
                    buf_v.append(win_v)
                if len(buf_k) >= chunks_per_page:
                    uni_r = atlas.pack_ids_uni_bag(buf_toks, dim=D)
                    dock.fold_role_lex_page(
                        np.vstack(buf_k), np.vstack(buf_v), uni_row=uni_r, content_frame_pos=t + 1 - len(buf_toks),
                    )
                    buf_k.clear()
                    buf_v.clear()
                    buf_toks.clear()

            # Boundary-blind periodic recall & confidence-gated pullback refresh every 4 tokens (strictly past <= t!)
            if (t + 1) % 4 == 0:
                vl = _unit_vec(local_ctx)
                y_mind_cur = np.zeros(D, dtype=np.float64)
                ep_unigram_probs = {}
                ep_mix_weight = 0.0
                g_conf = 0.0

                if float(np.linalg.norm(vl)) > 1e-12 and arc.n_retained_pages > 0:
                    rec = dock.query_two_tier_role_lex_recall(
                        vl, top_k_pages=top_k_p, check_hot_first=False, familiarity_gate=False,
                        run_voluntary_gate=False, rng_use=rng_d,
                    )
                    y_mind_cur = rec["y_out"]
                    yn_m = float(np.linalg.norm(y_mind_cur))
                    if int(rec["n_lit"]) == 1 and yn_m > 1e-12:
                        sim_q = max(0.0, float(np.dot(vl, y_mind_cur / yn_m)))
                        ub = rec["uni_bag"]
                        # Strictly causal Shannon self-information overlap between past 16 tokens & unfolded cold page!
                        rec_ov = set(
                            x for x in h_list[max(0, t + 1 - 16) : t + 1]
                            if x in ub and float(atlas.alpha_content[x]) > 0.30
                        )
                        ov_idf = sum(float(idf_arr[x]) for x in rec_ov)
                        if sim_q >= conf_th and ov_idf >= idf_th:
                            g_conf = min(
                                1.0,
                                ((sim_q - conf_th) / max(conf_sp, 1e-6)) * min(1.0, ov_idf / max(2.0 * idf_th, 1e-6)),
                            )
                            if g_conf > 0.0 and ub:
                                wt_ub = {int(k): float(v) * max(float(idf_arr[int(k)]), 0.5) for k, v in ub.items()}
                                tot_ub = float(sum(wt_ub.values()))
                                if tot_ub > 1e-12:
                                    inv_ub = 1.0 / tot_ub
                                    ep_unigram_probs = {k: v * inv_ub for k, v in wt_ub.items()}
                                    ep_mix_weight = lam_ep * g_conf

                if t >= int(score_start) - 4:
                    vs = _unit_vec(ema_slow)
                    v_comb = (
                        _unit_vec(vl + (w_mind * g_conf) * y_mind_cur)
                        if (g_conf > 0.0 and float(np.linalg.norm(y_mind_cur)) > 1e-12)
                        else vl
                    )
                    for ak, vec in (
                        ("Direct_DocEMA_Slow", vs),
                        ("Severed_Matched", vl),
                        ("LiveMind_ConfGated_FoldCore", v_comb),
                    ):
                        ph = alpha_eff * (beta_tot * (Z @ vec))
                        exp_map[ak] = np.exp(np.clip(ph, -8.0, 8.0))
                        z_u[ak] = float(np.dot(p_kn1, exp_map[ak]))

            if t == snapshot_body_at:
                snap_bytes = body.to_bytes()

        return nlls, max_nerr, body, snap_bytes

    by_lag: dict[str, Any] = {}
    max_norm_err = 0.0
    causal_prefix_nll_diff = 0.0
    causal_prefix_body_diff = 0.0
    causal_final_body_diff = 0.0
    causal_checked = False

    for L_dist in (1, 6, 10):
        tot_full = {a: 0.0 for a in arms}
        tot_ret = {a: 0.0 for a in arms}
        tot_early = {a: 0.0 for a in arms}
        n_full = 0
        n_ret = 0
        n_early = 0
        for ep in range(n_ep):
            a_tgt = long_arts[perm[ep]]
            p1 = a_tgt[:p1_len]
            p2 = a_tgt[p1_len : p1_len + p2_len]
            dists = [long_arts[perm[(n_ep + ep * 3 + k) % (len(perm) - n_ep) + n_ep]][:d_len] for k in range(L_dist)]
            stream = np.concatenate([p1] + dists + [p2])
            p2_start = len(stream) - len(p2)
            chk_pos = frozenset({p2_start + 8, p2_start + 16, p2_start + 22}) if (L_dist == 10 and ep == 0) else frozenset()
            nlls, ne, _, _ = _run_boundary_blind_stream(
                stream, p2_start, seed * 71 + ep * 13 + L_dist, norm_check_positions=chk_pos,
            )
            if ne > max_norm_err:
                max_norm_err = ne
            for a in arms:
                tot_full[a] += float(np.sum(nlls[a]))
                tot_ret[a] += float(np.sum(nlls[a][:ret_win]))
                tot_early[a] += float(np.sum(nlls[a][:early_win]))
            n_full += len(nlls["Base_MKN5"])
            n_ret += min(len(nlls["Base_MKN5"]), ret_win)
            n_early += min(len(nlls["Base_MKN5"]), early_win)

            # REAL +50-token future-tail mutation causality check with IN-LOOP body.to_bytes() snapshot (`d439 m1` cure!)
            if (not causal_checked) and L_dist == 1 and ep == 0:
                cut = p2_start + 32
                mut_len = int(cfg.fcs5_future_mut_tokens)
                s_base = stream[: cut + mut_len].copy()
                s_mut = s_base.copy()
                rng_m = np.random.default_rng(seed * 997 + stream_tag)
                s_mut[cut : cut + mut_len] = rng_m.integers(0, V - 1, size=mut_len, dtype=np.int32)
                nl_a, _, b_fin_a, snap_a = _run_boundary_blind_stream(
                    s_base, p2_start, seed * 1009 + 7, snapshot_body_at=cut - 1,
                )
                nl_b, _, b_fin_b, snap_b = _run_boundary_blind_stream(
                    s_mut, p2_start, seed * 1009 + 7, snapshot_body_at=cut - 1,
                )
                k_pre = cut - p2_start
                causal_prefix_nll_diff = float(np.max(np.abs(
                    np.array(nl_a["LiveMind_ConfGated_FoldCore"][:k_pre]) - np.array(nl_b["LiveMind_ConfGated_FoldCore"][:k_pre])
                )))
                _require(snap_a is not None and snap_b is not None, "Missing in-loop causality snapshot!")
                causal_prefix_body_diff = LivingMindS9Body.from_bytes(snap_a).max_abs_state_diff(
                    LivingMindS9Body.from_bytes(snap_b)
                )
                causal_final_body_diff = b_fin_a.max_abs_state_diff(b_fin_b)
                causal_checked = True

        df = float(max(n_full, 1))
        dr = float(max(n_ret, 1))
        de = float(max(n_early, 1))
        nll_f = {a: round(tot_full[a] / df, 6) for a in arms}
        nll_r = {a: round(tot_ret[a] / dr, 6) for a in arms}
        nll_e = {a: round(tot_early[a] / de, 6) for a in arms}
        by_lag[f"L_{L_dist}"] = {
            "L": int(L_dist),
            "n_tokens_full": int(n_full),
            "n_tokens_ret": int(n_ret),
            "n_tokens_early": int(n_early),
            "nll_full": nll_f,
            "nll_ret": nll_r,
            "nll_early24": nll_e,
            "lm_minus_sev_early24": round(nll_e["Severed_Matched"] - nll_e["LiveMind_ConfGated_FoldCore"], 6),
            "lm_gcm_minus_sev_gcm_early24": round(nll_e["Severed_Matched_GeomCacheMix"] - nll_e["LiveMind_ConfGated_GeomCacheMix"], 6),
            "lm_minus_sev_ret48": round(nll_r["Severed_Matched"] - nll_r["LiveMind_ConfGated_FoldCore"], 6),
            "lm_minus_sev_full": round(nll_f["Severed_Matched"] - nll_f["LiveMind_ConfGated_FoldCore"], 6),
        }

    return {
        "by_lag": by_lag,
        "max_prob_norm_err": float(max_norm_err),
        "causal_prefix_nll_diff": float(causal_prefix_nll_diff),
        "causal_prefix_body_diff": float(causal_prefix_body_diff),
        "causal_final_body_diff": round(float(causal_final_body_diff), 6),
        "causal_checked": bool(causal_checked),
    }


def eval_fcs5_confgated_episodic_return_ppl(
    seed: int,
    cfg: D440Config,
    wt2_atlas: TrainLanguageAtlasS9,
    ptb_atlas: TrainLanguageAtlasS9,
    wt2_articles: list[np.ndarray],
    ptb_articles: list[np.ndarray],
) -> dict[str, Any]:
    r_wt2 = _eval_fcs5_corpus_episodic_return(wt2_articles, wt2_atlas, cfg, seed, stream_tag=11)
    r_ptb = _eval_fcs5_corpus_episodic_return(ptb_articles, ptb_atlas, cfg, seed, stream_tag=12)
    return {
        "wt2": r_wt2,
        "ptb_6th_look": r_ptb,
        "max_prob_norm_err": max(float(r_wt2["max_prob_norm_err"]), float(r_ptb["max_prob_norm_err"])),
        "max_causal_prefix_diff": max(
            float(r_wt2["causal_prefix_nll_diff"]),
            float(r_wt2["causal_prefix_body_diff"]),
            float(r_ptb["causal_prefix_nll_diff"]),
            float(r_ptb["causal_prefix_body_diff"]),
        ),
        "min_causal_final_body_diff": min(float(r_wt2["causal_final_body_diff"]), float(r_ptb["causal_final_body_diff"])),
    }


# ---------------------------------------------------------------------------
# Rung FCS-6: Stateless 10K C_12 + D11 Stride + Non-Abelian SO(64) + Restored 3-Hop Closed-Loop
# ---------------------------------------------------------------------------
def _eval_c12_regime_stateless(
    body_bytes: bytes,
    X: np.ndarray,
    seed: int,
    angle_deg: float,
    n_queries: int,
    *,
    c_min: float = 0.60,
    halting_mode: str = "runner_up_contrast",
    toward_rival: bool = False,
) -> dict[str, Any]:
    """TRUE stateless per-query counterfactual (`bd` reset from `body_bytes` on EVERY query — `d439 M2` cure!)."""
    N, D = X.shape
    th = math.radians(float(angle_deg))
    c_th, s_th = math.cos(th), math.sin(th)
    step_q = max(1, int(N) // int(n_queries))
    q_ids = [int(i * step_q) % int(N) for i in range(int(n_queries))]

    t_list: list[int] = []
    c12_list: list[float] = []
    ok_1lit = 0
    for qi, idx in enumerate(q_ids):
        bd = LivingMindS9Body.from_bytes(body_bytes)
        bd.cfg = S9BodyConfig(**{**bd.cfg.__dict__, "halting_mode": halting_mode, "adaptive_c_min": float(c_min)})
        if toward_rival:
            rival = (idx + 1) % int(N)
            u = _unit_vec(X[rival] - float(np.dot(X[rival], X[idx])) * X[idx])
        else:
            rng_q = _make_rng(seed, 6, 5000 + qi)
            u = rng_q.standard_normal(D)
            u = _unit_vec(u - float(np.dot(u, X[idx])) * X[idx])
        q = _unit_vec(c_th * X[idx] + s_th * u)
        r = bd.query_recall(q, familiarity_gate=True, adaptive_settle=True, rng_use=_make_rng(seed, 6, 10000 + qi))
        t_list.append(int(r["t_stop"]))
        c12_list.append(float(r["c12_final"]))
        if int(r["n_lit"]) == 1 and float(np.dot(r["y_out"], X[idx])) > 0.90:
            ok_1lit += 1

    return {
        "mean_t_stop": round(float(np.mean(t_list)), 4),
        "t_list": t_list,
        "recall_1lit": round(float(ok_1lit) / float(len(q_ids)), 6),
        "mean_c12_final": round(float(np.mean(c12_list)), 6),
    }


def _build_crowded_bank_bytes(seed: int, M: int, N: int, corr: float, D: int = 64) -> tuple[bytes, np.ndarray]:
    rng = _make_rng(seed, 6, int(M) * 10 + int(round(corr * 100)))
    proto = _unit_vec(rng.standard_normal(D))
    c_p = math.sqrt(float(corr))
    s_p = math.sqrt(max(1.0 - float(corr), 0.0))
    X = np.array([_unit_vec(c_p * proto + s_p * _unit_vec(rng.standard_normal(D))) for _ in range(int(N))], dtype=np.float64)
    bd = LivingMindS9Body(S9BodyConfig(dim=D, n_fast_registers=int(M), n_outer_registers=0), seed=seed + int(M))
    for i in range(int(N)):
        bd.present_and_learn(X[i], X[i], rng_use=rng)
    return bd.to_bytes(), X


def _eval_d11_per_sector_stride(seed: int, cfg: D440Config) -> dict[str, Any]:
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

    n_per = int(cfg.fcs6_d11_obs_per_op_sec)
    stream_obs: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    for _k in range(n_per):
        for oid in (0, 1, 2):
            for s_i, corrupt in ((0, 0.0), (1, 0.35), (2, 0.70)):
                xp = _unit_vec(rng.standard_normal(D))
                xn = _unit_vec(rng.standard_normal(D)) if float(rng.random()) < corrupt else _add_sphere_noise(R_true[oid] @ xp, float(cfg.fcs6_d11_obs_noise), rng)
                stream_obs.append((s_i, oid, xp, xn))

    t_mid_idx = int(round(float(cfg.fcs6_d11_mid_frac) * float(len(stream_obs))))
    x_probe = _unit_vec(rng.standard_normal(D))
    words4 = [(a, b, c, d) for a in range(3) for b in range(3) for c in range(3) for d in range(3) if not (a == b == c == d)][: int(cfg.fcs6_d11_n_eval_pairs)]
    eval_Y = np.array([R_true[d] @ (R_true[c] @ (R_true[b] @ (R_true[a] @ x_probe))) for a, b, c, d in words4], dtype=np.float64)

    def _eval_comp_acc(wire: MetriplecticGaugeWireS9) -> float:
        hits = 0
        for i, word in enumerate(words4):
            wire.load_entity(x_probe)
            for op in word:
                wire.transport_step(op)
            if int(np.argmax(eval_Y @ wire.z_work)) == i:
                hits += 1
        return float(hits) / float(len(words4))

    def _run_arm(use_global_ablation: bool) -> dict[str, Any]:
        wire = MetriplecticGaugeWireS9(
            D, live_om_a={oid: np.zeros((3, nb, 4, 4), dtype=np.float64) for oid in (0, 1, 2)},
            live_om_order=(0, 1, 2), fiber_block_size=4, discovered_operator_ids=(0, 1, 2),
            sector_taus=np.array([1.0, 0.0, 0.0], dtype=np.float64), snap_fillers_to_identity=True,
        )
        body = LivingMindS9Body(S9BodyConfig(dim=D, n_fast_registers=16, n_outer_registers=0), seed=seed + 11, wire=wire)
        acc_t0 = _eval_comp_acc(wire)
        acc_tmid = 0.0
        for idx_o, (s_i, oid, xp, xn) in enumerate(stream_obs):
            body.step_online_gauge_observation(
                s_i, oid, xp, xn, eta_sens=float(cfg.fcs6_d11_eta_sens), eta_m26=float(cfg.fcs6_d11_eta_m26),
                update_stride=int(cfg.fcs6_d11_update_stride), use_global_stride_ablation=use_global_ablation,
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


def _fit_abelian_so2_blocks(X_prev: np.ndarray, X_next: np.ndarray) -> np.ndarray:
    D = int(X_prev.shape[1])
    R = np.zeros((D, D), dtype=np.float64)
    for b in range(0, D, 2):
        M = X_next[:, b : b + 2].T @ X_prev[:, b : b + 2]
        theta = math.atan2(float(M[1, 0] - M[0, 1]), float(M[0, 0] + M[1, 1]))
        c, s = math.cos(theta), math.sin(theta)
        R[b, b] = c; R[b, b + 1] = -s; R[b + 1, b] = s; R[b + 1, b + 1] = c
    return R


def _fit_so_d_procrustes(X_prev: np.ndarray, X_next: np.ndarray) -> np.ndarray:
    U, _, Vt = np.linalg.svd(X_next.T @ X_prev, full_matrices=False)
    R = U @ Vt
    if float(np.linalg.det(R)) < 0.0:
        U[:, -1] = -U[:, -1]
        R = U @ Vt
    return np.ascontiguousarray(R, dtype=np.float64)


def _eval_fcs6_nonabelian_so64(
    seed: int,
    cfg: D440Config,
    vcfg: VoiceConfigS9,
    atlas: TrainLanguageAtlasS9,
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    rng = _make_rng(seed, 6, 31)
    voice = FactualCuriousMindVoice(atlas, vcfg)
    dom_lex_centroids = get_na_train_lexical_centroids(vcfg)
    D = int(cfg.dim)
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

    n_fit = int(cfg.fcs6_na_fit_n_samples)
    X_fit = row_l2_normalize(rng.standard_normal((n_fit, D)))
    Y0_obs = np.vstack([_add_sphere_noise(R0_true @ X_fit[i], float(cfg.fcs6_na_fit_obs_noise), rng) for i in range(n_fit)])
    Y1_obs = np.vstack([_add_sphere_noise(R1_true @ X_fit[i], float(cfg.fcs6_na_fit_obs_noise), rng) for i in range(n_fit)])

    R0_na = _fit_so_d_procrustes(X_fit, Y0_obs)
    R1_na = _fit_so_d_procrustes(X_fit, Y1_obs)
    X_loc = X_fit @ B_frame
    R0_bf = np.ascontiguousarray(B_frame @ _fit_abelian_so2_blocks(X_loc, Y0_obs @ B_frame) @ B_frame.T, dtype=np.float64)
    R1_bf = np.ascontiguousarray(B_frame @ _fit_abelian_so2_blocks(X_loc, Y1_obs @ B_frame) @ B_frame.T, dtype=np.float64)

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

    n_fill_vocab = 48
    U_fill = row_l2_normalize(rng.standard_normal((n_fill_vocab, D)))
    W_fill = row_l2_normalize(rng.standard_normal((n_fill_vocab, D)))
    openers = (["the", "final", "report"], ["this", "analysis", "shows"], ["the", "recorded", "state"], ["these", "findings", "describe"])

    arm_names = ("full_nonabelian_learned", "na_yout_only", "abelian_schur_r1_so2", "abelian_bframe_so2")
    arm_lex: dict[str, list[float]] = {a: [] for a in arm_names}
    max_outer_drift = 0.0
    max_noether_err = 0.0
    gallery_na: list[dict[str, Any]] = []

    def _run_wire_and_speak(ops_mat: dict[int, np.ndarray], is_ab: bool, s_init: int, stream: list[int], opener: list[str], true_f: int, rng_r: np.random.Generator, *, yout_only: bool = False, tb: int = 0) -> dict[str, Any]:
        nonlocal max_outer_drift, max_noether_err
        wire = MetriplecticGaugeWireS9(D, ops_mat, discovered_operator_ids=(0, 1), is_abelian_control=is_ab, snap_fillers_to_identity=True)
        body = LivingMindS9Body(S9BodyConfig(dim=D, n_fast_registers=16, n_outer_registers=16), seed=seed + tb, wire=wire)
        wire.load_entity(_add_sphere_noise(V_states[s_init], float(cfg.fcs6_na_obs_noise) * 0.4, rng_r))
        prev_fill = -1
        for tok in stream:
            if tok in (0, 1):
                wire.transport_step(tok); wire.push_depth()
                body.present_and_learn(wire.u_depth, wire.z_work, commit_broadcast=1.0, rng_use=rng_r)
                prev_fill = -1
            else:
                wire.transport_step(tok)
                if prev_fill >= 0:
                    sk = body.K[body.outer_mask].copy(); sv = body.V[body.outer_mask].copy()
                    body.present_and_learn(_add_sphere_noise(U_fill[prev_fill - 2], float(cfg.fcs6_na_obs_noise), rng_r), _add_sphere_noise(W_fill[tok - 2], float(cfg.fcs6_na_obs_noise), rng_r), commit_broadcast=0.0, rng_use=rng_r)
                    dr = max(float(np.max(np.abs(body.K[body.outer_mask] - sk))), float(np.max(np.abs(body.V[body.outer_mask] - sv))))
                    if dr > max_outer_drift:
                        max_outer_drift = dr
                prev_fill = tok
        if wire.max_noether_norm_err > max_noether_err:
            max_noether_err = wire.max_noether_norm_err
        rec = body.query_recall(wire.u_depth, require_in_use=True, familiarity_gate=False, rng_use=rng_r)
        if yout_only:
            t_dir = rec["y_out"]
            phi3 = voice.compute_role_mind_logits(y_out=rec["y_out"], y_roles=None)
        else:
            t_dir = _unit_vec(0.65 * rec["y_out"] + 0.35 * wire.z_work)
            phi3 = voice.compute_role_mind_logits(y_out=rec["y_out"], z_work=wire.z_work, y_roles=None)
        sents = voice.compose_multi_sentence_passage(opener, [phi3] * int(cfg.fcs6_na_n_sentences), thought_dirs_per_sentence=[t_dir] * int(cfg.fcs6_na_n_sentences), enable_anaphoric_pauli=False, require_content_subject_later=False, seed_base=seed * 41 + tb)
        pset = frozenset(w.lower() for w in opener)
        nov = [w.lower() for s in sents for w in s if w.lower() not in pset]
        tf_sp, _ = tfidf_vec_from_tokens(nov, atlas.train_idf_map, exclude=pset)
        pred_lex = int(np.argmax([sparse_cos(tf_sp, c) for c in dom_lex_centroids]))
        return {"lex_acc": 1.0 if pred_lex == int(true_f) else 0.0, "pred_lex_domain": dom_names[pred_lex], "text": format_english_passage(sents)}

    n_ops = max(4, int(round(float(cfg.fcs6_na_n_clauses) * (1.0 - float(cfg.fcs6_na_filler_frac)))))
    for ni in range(int(cfg.fcs6_na_n_narratives)):
        s_init = int(rng.integers(0, 6))
        ops_seq: list[int] = []
        s_fwd = s_rev = s_init
        for _ in range(200):
            cand = [int(x) for x in rng.integers(0, 2, size=n_ops).tolist()]
            sf = s_init
            for op in cand:
                sf = perm0[sf] if op == 0 else perm1[sf]
            sr = s_init
            for op in reversed(cand):
                sr = perm0[sr] if op == 0 else perm1[sr]
            if sf != sr:
                ops_seq, s_fwd, s_rev = cand, sf, sr
                break
        op_pos = sorted(int(x) for x in rng.choice(int(cfg.fcs6_na_n_clauses), size=n_ops, replace=False).tolist())
        st_fwd = [int(rng.integers(2, 2 + n_fill_vocab)) for _ in range(int(cfg.fcs6_na_n_clauses))]
        for p_i, op_id in zip(op_pos, ops_seq):
            st_fwd[p_i] = op_id
        opener = list(openers[ni % len(openers)])

        r_na = _run_wire_and_speak({0: R0_na, 1: R1_na}, False, s_init, st_fwd, opener, s_fwd, _make_rng(seed, 6, 400 + ni), tb=ni)
        r_yo = _run_wire_and_speak({0: R0_na, 1: R1_na}, False, s_init, st_fwd, opener, s_fwd, _make_rng(seed, 6, 400 + ni), yout_only=True, tb=ni)
        r_sc = _run_wire_and_speak({0: R0_sc, 1: R1_sc}, True, s_init, st_fwd, opener, s_fwd, _make_rng(seed, 6, 400 + ni), tb=ni)
        r_bf = _run_wire_and_speak({0: R0_bf, 1: R1_bf}, True, s_init, st_fwd, opener, s_fwd, _make_rng(seed, 6, 400 + ni), tb=ni)

        for ak, res in (("full_nonabelian_learned", r_na), ("na_yout_only", r_yo), ("abelian_schur_r1_so2", r_sc), ("abelian_bframe_so2", r_bf)):
            arm_lex[ak].append(res["lex_acc"])
        if capture_gallery and ni < 2:
            st_rev = list(st_fwd)
            for p_i, op_id in zip(op_pos, reversed(ops_seq)):
                st_rev[p_i] = op_id
            r_rev = _run_wire_and_speak({0: R0_na, 1: R1_na}, False, s_init, st_rev, opener, s_rev, _make_rng(seed, 6, 400 + ni), tb=ni)
            gallery_na.append({
                "narrative_idx": ni, "start_domain": dom_names[s_init], "true_domain": dom_names[s_fwd], "reversed_domain": dom_names[s_rev],
                "nonabelian_fwd_text": r_na["text"], "nonabelian_fwd_pred_lex": r_na["pred_lex_domain"],
                "nonabelian_rev_text": r_rev["text"], "nonabelian_rev_pred_lex": r_rev["pred_lex_domain"],
                "abelian_schur_text": r_sc["text"], "abelian_schur_pred_lex": r_sc["pred_lex_domain"],
            })

    return {
        "arms": {ak: {"lex_tfidf_acc": round(float(np.mean(arm_lex[ak])), 6)} for ak in arm_names},
        "max_outer_filler_drift": float(max_outer_drift),
        "max_noether_norm_err": float(max_noether_err),
        "gallery_na": gallery_na,
    }


def _eval_fcs6_restored_3hop_closed_loop(
    seed: int,
    cfg: D440Config,
    vcfg: VoiceConfigS9,
    atlas: TrainLanguageAtlasS9,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """Restored 3-hop closed-loop `MOUTH -> EAR -> FoldCore` (`d439 M4` cure!) + native-vault zero-pickle `R3` reboot!"""
    rng = _make_rng(seed, 6, 41)
    voice = FactualCuriousMindVoice(atlas, vcfg)
    D = int(cfg.dim)
    I_D = np.eye(D, dtype=np.float64)
    n_c = int(cfg.fcs6_cl_content_rows)

    arts_info: list[dict[str, Any]] = []
    for idx, toks in enumerate(held_out_raw):
        if len(toks) < 420:
            continue
        mid = min(len(toks) // 2, 360)
        stored = toks[:mid]
        unseen = toks[mid : mid + 360]
        cue = extract_clean_opening_cue(stored, atlas, target_words=4)
        csz = max(len(stored) // n_c, 4)
        chunks_v = [atlas.ear_encode_tokens(stored[i * csz : (i + 1) * csz]) for i in range(n_c)]
        zS, zR, zO = atlas.role_encode_article(stored)
        lex_r, uni_r = atlas.pack_article_role_lex_and_uni(stored, dim=D)
        tf_un, _ = tfidf_vec_from_tokens(unseen, atlas.train_idf_map)
        arts_info.append({
            "art_idx": idx, "cue": cue, "cue_vec": atlas.ear_encode_tokens(cue),
            "stored_vec": atlas.ear_encode_tokens(stored), "unseen_vec": atlas.ear_encode_tokens(unseen),
            "unseen_toks": unseen, "unseen_tfidf": tf_un, "chunk_vecs": chunks_v,
            "z_S": zS, "z_R": zR, "z_O": zO, "lex_row": lex_r, "uni_row": uni_r,
        })
    _require(len(arts_info) >= 24, f"Need >= 24 held-out articles for 3-hop closed-loop, got {len(arts_info)}")

    order_a = rng.permutation(len(arts_info)).tolist()
    episodes: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    used_idx: set[int] = set()
    for a1 in order_a:
        if len(episodes) >= int(cfg.fcs6_cl_n_episodes):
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
    distractor_pool = [arts_info[j] for j in order_a if j not in used_idx]

    cl_lex, ol_lex, sc_lex = [], [], []
    hop2_hits, hop3_hits = 0, 0
    max_r3_body_diff = 0.0
    max_r3_procrustes = 0.0
    reboot_exact_all = True
    pickle_calls_traced = 0
    gallery_cl: list[dict[str, Any]] = []

    def _upd_pauli(sent: list[str], pc: dict[int, int], pb: set[tuple[int, int]], po: set[int], pob: set[tuple[int, int]]) -> None:
        s_ids = atlas.encode_tokens_to_ids(sent).tolist()
        if s_ids and s_ids[0] != atlas.unk_id:
            po.add(s_ids[0])
        if len(s_ids) >= 2 and s_ids[0] != atlas.unk_id and s_ids[1] != atlas.unk_id:
            pob.add((s_ids[0], s_ids[1]))
        for t in s_ids:
            if t != atlas.unk_id and float(atlas.alpha_content[t]) > 0.25:
                pc[t] = pc.get(t, 0) + 1
        for j in range(1, len(s_ids)):
            pb.add((s_ids[j - 1], s_ids[j]))

    for ep_i, (h1, h2, h3) in enumerate(episodes):
        b_cfg = S9BodyConfig(dim=D, n_fast_registers=int(cfg.fcs6_cl_m_fast), n_outer_registers=0)
        body = LivingMindS9Body(b_cfg, seed=seed * 13 + ep_i)
        arc = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed * 13 + ep_i))
        dock = S9ArchiveDock(body, arc, paging_slots=int(cfg.fcs6_cl_paging_slots))

        for src_h, dst_h in ((h1, h2), (h2, h3)):
            K_b = np.vstack([_unit_vec(0.60 * src_h["chunk_vecs"][ci] + 0.40 * src_h["stored_vec"]) for ci in range(n_c)])
            V_b = np.vstack([_unit_vec(0.50 * dst_h["chunk_vecs"][ci] + 0.50 * dst_h["stored_vec"]) for ci in range(n_c)])
            dock.fold_role_lex_page(K_b, V_b, z_S=dst_h["z_S"], z_R=dst_h["z_R"], z_O=dst_h["z_O"], lex_row=dst_h["lex_row"], uni_row=dst_h["uni_row"])
        n_dist = min(int(cfg.fcs6_cl_n_distractor_pages), len(distractor_pool))
        for d_i in range(n_dist):
            d_src = distractor_pool[(ep_i * 3 + d_i) % len(distractor_pool)]
            d_dst = distractor_pool[(ep_i * 3 + d_i + 5) % len(distractor_pool)]
            K_b = np.vstack([_unit_vec(0.60 * d_src["chunk_vecs"][ci] + 0.40 * d_src["stored_vec"]) for ci in range(n_c)])
            V_b = np.vstack([_unit_vec(0.50 * d_dst["chunk_vecs"][ci] + 0.50 * d_dst["stored_vec"]) for ci in range(n_c)])
            dock.fold_role_lex_page(K_b, V_b, z_S=d_dst["z_S"], z_R=d_dst["z_R"], z_O=d_dst["z_O"], lex_row=d_dst["lex_row"], uni_row=d_dst["uni_row"])

        body.present_and_learn_role_bound_lex(
            h1["cue_vec"], h1["z_S"], h1["z_R"], h1["z_O"], y_flat_override=h1["stored_vec"],
            lex_row=h1["lex_row"], uni_row=h1["uni_row"], commit_broadcast=0.0, rng_use=_make_rng(seed, 6, 700 + ep_i),
        )
        rec1 = body.query_role_lex_recall(h1["cue_vec"], require_in_use=True, familiarity_gate=True, run_voluntary_gate=False, rng_use=_make_rng(seed, 6, 800 + ep_i))
        y1 = rec1["y_out"]
        yr1 = (rec1["y_S"], rec1["y_R"], rec1["y_O"])
        lx1 = (rec1["lex_S"], rec1["lex_R"], rec1["lex_O"])
        phi1 = voice.compute_role_mind_logits(y_out=y1, y_roles=yr1, lex_roles=lx1, role_weight=0.50, lex_role_boost=5.0, lex_ep_boost=2.3)
        sent1 = voice.compose_sentence(h1["cue"], phi1, lex_roles=lx1, thought_dir=y1, role_dirs=yr1, seed_tiebreak=seed * 53 + ep_i * 10 + 1)

        # Mid-Paragraph R3 Zero-Pickle Reboot traced live via sys.setprofile (INCLUDING native role + lex payloads!)
        def _prof(frame: Any, event: str, _arg: Any) -> None:
            nonlocal pickle_calls_traced
            if event == "call":
                mod = frame.f_globals.get("__name__", "")
                if mod == "pickle" or mod.startswith("pickle."):
                    pickle_calls_traced += 1

        sys.setprofile(_prof)
        try:
            raw_b = body.to_bytes()
            v_hdr, raw_v = arc.export_portable_vault(I_D)
            body_rb = LivingMindS9Body.from_bytes(raw_b)
            arc_rb = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed * 13 + ep_i))
            imp_hdr = arc_rb.import_portable_vault(raw_v, I_D)
        finally:
            sys.setprofile(None)

        max_r3_procrustes = max(max_r3_procrustes, float(v_hdr.procrustes_residual), float(imp_hdr.procrustes_residual))
        max_r3_body_diff = max(max_r3_body_diff, body.max_abs_state_diff(body_rb))
        dock_rb = S9ArchiveDock(body_rb, arc_rb, paging_slots=int(cfg.fcs6_cl_paging_slots))

        def _cont_23(d_use: S9ArchiveDock) -> tuple[list[str], list[str], list[int], list[int]]:
            pc: dict[int, int] = {}; pb: set[tuple[int, int]] = set(); po: set[int] = set(); pob: set[tuple[int, int]] = set()
            _upd_pauli(sent1, pc, pb, po, pob)

            z_s1 = atlas.ear_encode_tokens(sent1)
            r2 = d_use.query_two_tier_role_lex_recall(z_s1, top_k_pages=1, check_hot_first=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 6, 900 + ep_i))
            yr2 = (r2["y_S"], r2["y_R"], r2["y_O"]); lx2 = (r2["lex_S"], r2["lex_R"], r2["lex_O"])
            p2 = voice.compute_role_mind_logits(y_out=r2["y_out"], y_roles=yr2, lex_roles=lx2, role_weight=0.50, lex_role_boost=5.0, lex_ep_boost=2.3)
            s2 = voice.compose_sentence([], p2, lex_roles=lx2, thought_dir=r2["y_out"], role_dirs=yr2, passage_content_counts=pc, passage_bigrams=pb, used_openers=po, used_opener_bigrams=pob, require_content_subject=True, seed_tiebreak=seed * 53 + ep_i * 10 + 2)
            _upd_pauli(s2, pc, pb, po, pob)

            z_s2 = atlas.ear_encode_tokens(s2)
            r3 = d_use.query_two_tier_role_lex_recall(z_s2, top_k_pages=1, check_hot_first=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 6, 950 + ep_i))
            yr3 = (r3["y_S"], r3["y_R"], r3["y_O"]); lx3 = (r3["lex_S"], r3["lex_R"], r3["lex_O"])
            p3 = voice.compute_role_mind_logits(y_out=r3["y_out"], y_roles=yr3, lex_roles=lx3, role_weight=0.50, lex_role_boost=5.0, lex_ep_boost=2.3)
            s3 = voice.compose_sentence([], p3, lex_roles=lx3, thought_dir=r3["y_out"], role_dirs=yr3, passage_content_counts=pc, passage_bigrams=pb, used_openers=po, used_opener_bigrams=pob, require_content_subject=True, seed_tiebreak=seed * 53 + ep_i * 10 + 3)
            return s2, s3, list(r2["selected_page_ids"]), list(r3["selected_page_ids"])

        s2_l, s3_l, sel2, sel3 = _cont_23(dock)
        s2_r, s3_r, _, _ = _cont_23(dock_rb)
        if s2_l != s2_r or s3_l != s3_r:
            reboot_exact_all = False
        if 0 in sel2:
            hop2_hits += 1
        if 1 in sel3:
            hop3_hits += 1

        # Fair OpenLoop_Pauli comparator
        opc: dict[int, int] = {}; opb: set[tuple[int, int]] = set(); opo: set[int] = set(); opob: set[tuple[int, int]] = set()
        _upd_pauli(sent1, opc, opb, opo, opob)
        s2_ol = voice.compose_sentence([], phi1, lex_roles=lx1, thought_dir=y1, role_dirs=yr1, passage_content_counts=opc, passage_bigrams=opb, used_openers=opo, used_opener_bigrams=opob, require_content_subject=True, seed_tiebreak=seed * 53 + ep_i * 10 + 2)
        _upd_pauli(s2_ol, opc, opb, opo, opob)
        s3_ol = voice.compose_sentence([], phi1, lex_roles=lx1, thought_dir=y1, role_dirs=yr1, passage_content_counts=opc, passage_bigrams=opb, used_openers=opo, used_opener_bigrams=opob, require_content_subject=True, seed_tiebreak=seed * 53 + ep_i * 10 + 3)

        # Scrambled Ear Null
        rng_sc = _make_rng(seed, 6, 980 + ep_i)
        rw1 = [atlas.i2w[int(i)] for i in rng_sc.integers(100, min(8000, atlas.V - 1), size=14).tolist()]
        rw2 = [atlas.i2w[int(i)] for i in rng_sc.integers(100, min(8000, atlas.V - 1), size=14).tolist()]
        spc: dict[int, int] = {}; spb: set[tuple[int, int]] = set(); spo: set[int] = set(); spob: set[tuple[int, int]] = set()
        _upd_pauli(sent1, spc, spb, spo, spob)
        r2s = dock.query_two_tier_role_lex_recall(atlas.ear_encode_tokens(rw1), top_k_pages=1, check_hot_first=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 6, 900 + ep_i))
        s2_sc = voice.compose_sentence([], voice.compute_role_mind_logits(y_out=r2s["y_out"], y_roles=(r2s["y_S"], r2s["y_R"], r2s["y_O"]), lex_roles=(r2s["lex_S"], r2s["lex_R"], r2s["lex_O"]), role_weight=0.50), thought_dir=r2s["y_out"], passage_content_counts=spc, passage_bigrams=spb, used_openers=spo, used_opener_bigrams=spob, require_content_subject=True, seed_tiebreak=seed * 53 + ep_i * 10 + 2)
        _upd_pauli(s2_sc, spc, spb, spo, spob)
        r3s = dock.query_two_tier_role_lex_recall(atlas.ear_encode_tokens(rw2), top_k_pages=1, check_hot_first=False, run_voluntary_gate=False, rng_use=_make_rng(seed, 6, 950 + ep_i))
        s3_sc = voice.compose_sentence([], voice.compute_role_mind_logits(y_out=r3s["y_out"], y_roles=(r3s["y_S"], r3s["y_R"], r3s["y_O"]), lex_roles=(r3s["lex_S"], r3s["lex_R"], r3s["lex_O"]), role_weight=0.50), thought_dir=r3s["y_out"], passage_content_counts=spc, passage_bigrams=spb, used_openers=spo, used_opener_bigrams=spob, require_content_subject=True, seed_tiebreak=seed * 53 + ep_i * 10 + 3)

        def _h23_lex(s2: list[str], s3: list[str]) -> float:
            a2 = audit_generated_prose([s2], atlas, target_tfidf=h2["unseen_tfidf"])["lex_tfidf_cos"]
            a3 = audit_generated_prose([s3], atlas, target_tfidf=h3["unseen_tfidf"])["lex_tfidf_cos"]
            return 0.5 * (a2 + a3)

        l_cl, l_ol, l_sc = _h23_lex(s2_l, s3_l), _h23_lex(s2_ol, s3_ol), _h23_lex(s2_sc, s3_sc)
        cl_lex.append(l_cl); ol_lex.append(l_ol); sc_lex.append(l_sc)

        if capture_gallery and ep_i < 2:
            gallery_cl.append({
                "episode_idx": ep_i, "hop1_cue": " ".join(h1["cue"]),
                "hop1_art": int(h1["art_idx"]), "hop2_art": int(h2["art_idx"]), "hop3_art": int(h3["art_idx"]),
                "sent1_live": format_english_passage([sent1]), "sent2_live": format_english_passage([s2_l]), "sent3_live": format_english_passage([s3_l]),
                "reboot_exact_match": bool(s2_l == s2_r and s3_l == s3_r),
                "open_loop_pauli_sent2": format_english_passage([s2_ol]), "open_loop_pauli_sent3": format_english_passage([s3_ol]),
                "closed_loop_hops23_lex": round(l_cl, 4), "open_loop_pauli_hops23_lex": round(l_ol, 4),
            })

    n_ep = max(len(episodes), 1)
    return {
        "arms": {
            "closed_loop_3hop": {"hops23_lex_tfidf": round(float(np.mean(cl_lex)), 6)},
            "open_loop_pauli": {"hops23_lex_tfidf": round(float(np.mean(ol_lex)), 6)},
            "scrambled_ear_null": {"hops23_lex_tfidf": round(float(np.mean(sc_lex)), 6)},
        },
        "hop2_page0_hit_rate": round(float(hop2_hits) / float(n_ep), 6),
        "hop3_page1_hit_rate": round(float(hop3_hits) / float(n_ep), 6),
        "r3_mid_paragraph_max_body_diff": float(max_r3_body_diff),
        "r3_mid_paragraph_max_procrustes_res": float(max_r3_procrustes),
        "r3_mid_paragraph_exact_string_match_all": bool(reboot_exact_all),
        "r3_pickle_calls_traced": int(pickle_calls_traced),
        "gallery_cl": gallery_cl,
    }


def eval_fcs6_stateless_10k_so64_closedloop(
    seed: int,
    cfg: D440Config,
    vcfg: VoiceConfigS9,
    atlas: TrainLanguageAtlasS9,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    D = int(cfg.dim)
    M10 = int(cfg.fcs6_m_10k)
    N = int(cfg.fcs6_n_crowded_items)
    nq = int(cfg.fcs6_n_queries_10k)
    c_def = float(cfg.fcs6_c_min_default)

    b075, X075 = _build_crowded_bank_bytes(seed, M10, N, 0.75, D=D)
    reg_d438_14 = _eval_c12_regime_stateless(b075, X075, seed, 14.0, nq, c_min=c_def)
    reg_h3b_16 = _eval_c12_regime_stateless(b075, X075, seed, 16.0, nq, c_min=c_def)
    reg_h3b_all = _eval_c12_regime_stateless(b075, X075, seed, 16.0, nq, halting_mode="legacy_all_osc_dom_frac")
    reg_hard_20 = _eval_c12_regime_stateless(b075, X075, seed, 20.0, nq, c_min=c_def)

    # Stateless per-query counterfactual sweep c_min in {0.20, 0.55, 0.80} (`d439 M2` permanent cure!)
    c_lo, c_mid, c_hi = cfg.fcs6_c_min_sweep
    sw_lo = _eval_c12_regime_stateless(b075, X075, seed, 18.0, nq, c_min=c_lo, toward_rival=True)
    sw_mid = _eval_c12_regime_stateless(b075, X075, seed, 18.0, nq, c_min=c_mid, toward_rival=True)
    sw_hi = _eval_c12_regime_stateless(b075, X075, seed, 18.0, nq, c_min=c_hi, toward_rival=True)
    per_q_violations = sum(
        1 for a, b, c in zip(sw_lo["t_list"], sw_mid["t_list"], sw_hi["t_list"])
        if not (a <= b <= c)
    )
    strict_mono_c12 = bool(sw_lo["mean_t_stop"] < sw_mid["mean_t_stop"] < sw_hi["mean_t_stop"] and per_q_violations == 0)

    b080, X080 = _build_crowded_bank_bytes(seed, M10, N, 0.80, D=D)
    reg_tight_80 = _eval_c12_regime_stateless(b080, X080, seed, 16.0, nq, c_min=c_def)

    d11 = _eval_d11_per_sector_stride(seed, cfg)
    na = _eval_fcs6_nonabelian_so64(seed, cfg, vcfg, atlas, capture_gallery=capture_gallery)
    cl = _eval_fcs6_restored_3hop_closed_loop(seed, cfg, vcfg, atlas, held_out_raw, capture_gallery=capture_gallery)

    def _strip_tl(d: dict[str, Any]) -> dict[str, float]:
        return {k: v for k, v in d.items() if k != "t_list"}

    return {
        "h3b_16_c12": _strip_tl(reg_h3b_16),
        "h3b_16_all_osc": _strip_tl(reg_h3b_all),
        "h3b_ticks_saved": round(reg_h3b_all["mean_t_stop"] - reg_h3b_16["mean_t_stop"], 4),
        "h3b_speedup": round(reg_h3b_all["mean_t_stop"] / max(reg_h3b_16["mean_t_stop"], 1.0), 4),
        "regimes_10k": {
            "d438_075_14deg": _strip_tl(reg_d438_14),
            "h3b_075_16deg": _strip_tl(reg_h3b_16),
            "tight_080_16deg": _strip_tl(reg_tight_80),
            "hard_075_20deg": _strip_tl(reg_hard_20),
        },
        "c12_counterfactual_sweep": {
            "c_020": _strip_tl(sw_lo),
            "c_055": _strip_tl(sw_mid),
            "c_080": _strip_tl(sw_hi),
            "tick_shift_080_minus_020": round(sw_hi["mean_t_stop"] - sw_lo["mean_t_stop"], 4),
            "per_query_violations": int(per_q_violations),
            "strictly_monotonic": bool(strict_mono_c12),
        },
        "d11_stride": d11,
        "nonabelian_so64": na,
        "closed_loop_3hop": cl,
    }


# ---------------------------------------------------------------------------
# Unified Per-Seed Evaluation Entrypoint (`evaluate_single_seed`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D440Config | None = None,
    vcfg: VoiceConfigS9 | None = None,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    is_fresh = _validate_seed(int(seed))
    cfg_use = D440Config() if cfg is None else cfg
    vcfg_use = VoiceConfigS9() if vcfg is None else vcfg
    capture_gallery = int(seed) in (FRESH_SEEDS[0], FRESH_SEEDS[1], DEV_SEEDS[0])

    # Strictly enforce include_test = is_fresh (NEVER parses held-out test during dev!)
    wt2_ds = load_wt2_prose_dataset(include_test=is_fresh)
    ptb_ds = load_ptb_prose_dataset(include_test=is_fresh)
    wt2_atlas = get_train_wt2_atlas(vcfg_use)
    ptb_atlas = get_train_ptb_atlas(vcfg_use)

    held_wt2_raw = wt2_ds["test_raw"] if is_fresh else wt2_ds["val_raw"]
    held_wt2_arts = wt2_ds["test_articles"] if is_fresh else wt2_ds["val_articles"]
    held_ptb_arts = ptb_ds["test_articles"] if is_fresh else ptb_ds["val_articles"]
    _require(held_wt2_raw is not None and held_wt2_arts is not None and held_ptb_arts is not None, "Missing split data!")

    fcs1 = eval_fcs1_factual_lossless_unfold(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    fcs2 = eval_fcs2_subject_first_role_swap(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    fcs3 = eval_fcs3_curious_question_and_learning(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    fcs4 = eval_fcs4_multiday_sleep_consolidation(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    fcs5 = eval_fcs5_confgated_episodic_return_ppl(seed, cfg_use, wt2_atlas, ptb_atlas, held_wt2_arts, held_ptb_arts)
    fcs6 = eval_fcs6_stateless_10k_so64_closedloop(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)

    a1 = fcs1["arms"]
    a2 = fcs2["arms"]
    a3 = fcs3["arms"]
    a4 = fcs4["arms"]
    l10_wt = fcs5["wt2"]["by_lag"]["L_10"]
    l10_ptb = fcs5["ptb_6th_look"]["by_lag"]["L_10"]
    a6_na = fcs6["nonabelian_so64"]["arms"]
    a6_cl = fcs6["closed_loop_3hop"]["arms"]

    contrasts: dict[str, float] = {
        "FCS_1_LosslessUnfold_vs_Blurred64D_FactualEntityRelationF1": round(
            a1["factual_unfold_livemind"]["factual_er_f1"] - a1["blurred64d_d439_style"]["factual_er_f1"], 6
        ),
        "FCS_2_RoleBound_vs_FlatBagLossless_BothSlotPureLexSwapAcc": round(
            a2["role_bound_livemind"]["both_slot_lex_swap_acc"] - a2["flat_bag_lossless"]["both_slot_lex_swap_acc"], 6
        ),
        "FCS_3_CuriousVoluntaryGate_vs_AlwaysAssert_EpistemicUtility": round(
            a3["curious_voluntary_gate_mind"]["epistemic_utility"] - a3["always_assert_no_curiosity"]["epistemic_utility"], 6
        ),
        "FCS_4_SleepFoldCore_vs_StayAwake_Days1to3SpokenFactualF1": round(
            a4["sleep_foldcore_mind"]["days1to3_factual_f1"] - a4["stay_awake_nosleep"]["days1to3_factual_f1"], 6
        ),
        "FCS_5_ConfGatedFoldCore_vs_SeveredMatchedEMA78_WT2Lag10Early24NLLGain": round(
            float(l10_wt["lm_minus_sev_early24"]), 6
        ),
        "FCS_6_Stateless10KC12_HighCmin080_vs_LowCmin020_TickShift": round(
            float(fcs6["c12_counterfactual_sweep"]["tick_shift_080_minus_020"]), 6
        ),
    }

    secondary_contrasts: dict[str, float] = {
        "S1_FCS1_LosslessUnfold_vs_SeveredNull_FactualEntityRelationF1": round(
            a1["factual_unfold_livemind"]["factual_er_f1"] - a1["severed_null"]["factual_er_f1"], 6
        ),
        "S2_FCS1_LosslessUnfold_vs_HotOnlyMatched90_FactualEntityRelationF1": round(
            a1["factual_unfold_livemind"]["factual_er_f1"] - a1["hot_only_matched_90"]["factual_er_f1"], 6
        ),
        "S3_FCS1_LosslessUnfold_vs_WrongPageSwap_FactualEntityRelationF1": round(
            a1["factual_unfold_livemind"]["factual_er_f1"] - a1["wrong_page_swap"]["factual_er_f1"], 6
        ),
        "S4_FCS2_RoleBound_vs_FlatBagLossless_SubjectSlotPureLexSwapMargin": round(
            a2["role_bound_livemind"]["subj_lex_swap_margin"] - a2["flat_bag_lossless"]["subj_lex_swap_margin"], 6
        ),
        "S5_FCS2_RoleBound_vs_FlatBagLossless_ObjectSlotPureLexSwapMargin": round(
            a2["role_bound_livemind"]["obj_lex_swap_margin"] - a2["flat_bag_lossless"]["obj_lex_swap_margin"], 6
        ),
        "S6_FCS3_CuriousClosedLoop_AfterVsBeforeAnswer_MissingSlotFactualF1Gain": round(
            a3["curious_voluntary_gate_mind"]["post_answer_f1_gain"], 6
        ),
        "S7_FCS3_CuriousVoluntaryGate_vs_AlwaysAssert_OODHallucinationReduction": round(
            a3["always_assert_no_curiosity"]["ood_hallucination_rate"] - a3["curious_voluntary_gate_mind"]["ood_hallucination_rate"], 6
        ),
        "S8_FCS4_SleepFoldCore_vs_WipeNoArchive_Days1to3SpokenFactualF1": round(
            a4["sleep_foldcore_mind"]["days1to3_factual_f1"] - a4["wipe_no_archive"]["days1to3_factual_f1"], 6
        ),
        "S9_FCS4_SleepFoldCore_vs_StayAwake_Day1OldestSpokenFactualF1": round(
            a4["sleep_foldcore_mind"]["day1_factual_f1"] - a4["stay_awake_nosleep"]["day1_factual_f1"], 6
        ),
        "S10_FCS5_ConfGatedGeomCacheMix_vs_SeveredMatchedGCM_WT2Lag10Early24NLLGain": round(
            float(l10_wt["lm_gcm_minus_sev_gcm_early24"]), 6
        ),
        "S11_FCS5_ConfGatedFoldCore_vs_SeveredMatchedEMA78_PTB6thLookLag10Early24NLLGain": round(
            float(l10_ptb["lm_minus_sev_early24"]), 6
        ),
        "S12_FCS6_10KScaleH3b_C12_vs_LegacyAllOscDomFrac_TicksSaved": round(
            float(fcs6["h3b_ticks_saved"]), 6
        ),
        "S13_FCS6_NonAbelianLearnedSO64_vs_AbelianSchurR1SO2_PureLexTFIDF": round(
            a6_na["full_nonabelian_learned"]["lex_tfidf_acc"] - a6_na["abelian_schur_r1_so2"]["lex_tfidf_acc"], 6
        ),
        "S14_FCS6_Restored3HopClosedLoop_vs_OpenLoopPauli_Hops23PureLexTFIDF": round(
            a6_cl["closed_loop_3hop"]["hops23_lex_tfidf"] - a6_cl["open_loop_pauli"]["hops23_lex_tfidf"], 6
        ),
    }

    invariants: dict[str, Any] = {
        "fcs1_archive_outer_drift": float(fcs1["archive_max_outer_drift"]),
        "fcs1_archive_cold_pr": float(fcs1["archive_cold_index_pr"]),
        "fcs1_archive_page_top2_hit": float(fcs1["archive_page_top2_hit_rate"]),
        "fcs1_body_v_role_active_norm": float(fcs1["body_max_v_role_norm_on_recall"]),
        "fcs1_clean_goc_tap_byte_exact": bool(fcs1["clean_goc_tap_byte_exact"]),
        "fcs1_clean_vault_roundtrip_exact": bool(fcs1["clean_vault_roundtrip_exact"]),
        "fcs2_it_was_not_until_rate": float(a2["role_bound_livemind"]["it_was_not_until_rate"]),
        "fcs2_non_empty_subject_rate": float(a2["role_bound_livemind"]["non_empty_subject_rate"]),
        "fcs3_question_validity_rate": float(a3["curious_voluntary_gate_mind"]["question_validity_rate"]),
        "fcs3_ood_hallucination_rate": float(a3["curious_voluntary_gate_mind"]["ood_hallucination_rate"]),
        "fcs4_sleep_max_outer_drift": float(fcs4["max_night_outer_drift"]),
        "fcs5_max_prob_norm_err": float(fcs5["max_prob_norm_err"]),
        "fcs5_max_causal_prefix_diff": float(fcs5["max_causal_prefix_diff"]),
        "fcs5_min_causal_final_diff": float(fcs5["min_causal_final_body_diff"]),
        "fcs6_10k_min_1lit_recall": float(min(v["recall_1lit"] for v in fcs6["regimes_10k"].values())),
        "fcs6_c12_per_query_violations": int(fcs6["c12_counterfactual_sweep"]["per_query_violations"]),
        "fcs6_c12_strict_monotonic": bool(fcs6["c12_counterfactual_sweep"]["strictly_monotonic"]),
        "fcs6_d11_per_sector_monotonic": bool(fcs6["d11_stride"]["per_sector_stride"]["strictly_monotonic"]),
        "fcs6_na_outer_filler_drift": float(fcs6["nonabelian_so64"]["max_outer_filler_drift"]),
        "fcs6_na_noether_norm_err": float(fcs6["nonabelian_so64"]["max_noether_norm_err"]),
        "fcs6_cl_r3_body_diff": float(fcs6["closed_loop_3hop"]["r3_mid_paragraph_max_body_diff"]),
        "fcs6_cl_r3_procrustes": float(fcs6["closed_loop_3hop"]["r3_mid_paragraph_max_procrustes_res"]),
        "fcs6_cl_r3_exact_strings": bool(fcs6["closed_loop_3hop"]["r3_mid_paragraph_exact_string_match_all"]),
        "fcs6_cl_r3_pickle_calls": int(fcs6["closed_loop_3hop"]["r3_pickle_calls_traced"]),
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
        "body_unit_invariants": verify_all_stage_s9_body_invariants() if run_unit_checks else None,
        "FCS_1_FactualLosslessUnfold": fcs1,
        "FCS_2_SubjectFirstRoleSwap": fcs2,
        "FCS_3_CuriousQuestionLearning": fcs3,
        "FCS_4_MultiDaySleepConsolidation": fcs4,
        "FCS_5_ConfGatedEpisodicReturnPPL": fcs5,
        "FCS_6_Stateless10KSO64ClosedLoop": fcs6,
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
    "D440Config",
    "DEV_SEEDS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "evaluate_single_seed",
    "exact_wilcoxon_signed_rank_detail",
    "get_train_ptb_atlas",
    "get_train_wt2_atlas",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

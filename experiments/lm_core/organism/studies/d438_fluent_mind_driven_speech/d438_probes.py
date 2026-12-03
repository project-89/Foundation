"""
Stage S7 Fluent Mind-Driven Speech Benchmark Harness (`d438_probes.py`):
6 Pre-Registered Confirmatory Primary Rungs (`FMS-1..FMS-6`, Holm `m = 6`, `alpha = 0.05`) &
12 Mechanistic Secondary Contrasts (`D1..D12`, Directional BH-FDR `q = 0.05`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `FoldCoreArchive v0.2.2`):
  - ZERO `scipy` (exact closed-form Student-t critical values + pure-Python exact `2^n` DP Wilcoxon!).
  - ZERO neural networks, ZERO backpropagation, ZERO `torch`/`jax`/`sklearn`/`transformers`/`datasets`/`pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).
  - ZERO canned output templates; every spoken word across `FMS-1..FMS-4` is composed token-by-token
    by `LivingMindVoice` with hard `0.0%` verbatim 6-gram exclusion against BOTH `train` AND source text.
  - Strict `test_parsed_at_load = False` during dev (`43801..43804`) and pre-fresh lock.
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

from d438_body import (  # noqa: E402
    LivingMindS7Body,
    MetriplecticGaugeWireS7,
    S7BodyConfig,
    _unit_vec,
    expm_skew_so_d,
    su2_left_basis_so4,
    verify_all_stage_s7_body_invariants,
)
from d438_data import (  # noqa: E402
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    LivingMindArchiveAdapter,
    SymmetricMetricPullback,
    _require,
    load_ptb_prose_dataset,
    load_wt2_prose_dataset,
    row_l2_normalize,
)
from d438_voice import (  # noqa: E402
    Exact6GramTable,
    LivingMindVoice,
    TrainLanguageAtlas,
    VoiceConfig,
    audit_generated_prose,
    extract_clean_opening_cue,
    format_english_passage,
)

DEV_SEEDS: list[int] = [43801, 43802, 43803, 43804]
FRESH_SEEDS: list[int] = list(range(43811, 43831))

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
    ("FMS_1_LiveMindFoldCoreVoice_vs_SeveredBodyNull_HeldOutGroundingCos", "FMS-1", "positive", "wilcoxon"),
    ("FMS_2_LiveMindFoldCoreVoice_vs_PureMKN5NoMind_HeldOutGroundingCos", "FMS-2", "positive", "wilcoxon"),
    ("FMS_3_NonAbelianSO64MindVoice_vs_AbelianSO2MindVoice_JointSpokenAcc", "FMS-3", "positive", "wilcoxon"),
    ("FMS_4_ClosedLoopSelfFed3Hop_vs_OpenLoopStaticCue_Hops23GroundingCos", "FMS-4", "positive", "wilcoxon"),
    ("FMS_5_CausalLiveMindPoE_vs_PureMKN5_WT2HeldOutNLLGain", "FMS-5", "positive", "wilcoxon"),
    ("FMS_6_10KScale_LitOnlyDomFrac_vs_AllOscDomFrac_EarlyHaltingTicksSaved", "FMS-6", "positive", "wilcoxon"),
)

# 12 Pre-Registered Secondary Mechanistic Contrasts (Directional BH-FDR q = 0.05)
SECONDARY_CONTRASTS: tuple[tuple[str, str, str], ...] = (
    ("D1_FMS1_LiveMindVoice_vs_WrongMemorySwap_HeldOutGroundingCos", "FMS-1", "positive"),
    ("D2_FMS1_LiveMindFoldCore_vs_HotOnlyNoArchive5x33Overflow_HeldOutGroundingCos", "FMS-1", "positive"),
    ("D3_FMS1_CounterfactualMemoryEdit_AtoB_vs_UneditedControl_CausalFlip", "FMS-1", "positive"),
    ("D4_FMS2_LiveMindVoice_vs_NoClauseChargeAblation_CleanClauseRate", "FMS-2", "positive"),
    ("D5_FMS2_LiveMindVoice_vs_NoPauliAblation_AntiLoopNoveltyScore", "FMS-2", "positive"),
    ("D6_FMS3_NonAbelianMindVoice_vs_OrderShuffledNull_JointSpokenAcc", "FMS-3", "positive"),
    ("D7_FMS3_NonAbelianMindVoice_vs_SeveredWireNull_JointSpokenAcc", "FMS-3", "positive"),
    ("D8_FMS4_ClosedLoopSelfFed3Hop_vs_ScrambledEarFeedbackNull_Hops23GroundingCos", "FMS-4", "positive"),
    ("D9_FMS5_CausalLiveMindPoE_vs_SeveredBodyPoE_WT2HeldOutNLLGain", "FMS-5", "positive"),
    ("D10_FMS5_CausalLiveMindPoE_vs_PureMKN5_PTB4thLookHeldOutNLLGain", "FMS-5", "positive"),
    ("D11_FMS6_PerSectorStride_vs_GlobalStrideD437Bug_TMidCompAcc", "FMS-6", "positive"),
    ("D12_FMS6_PassiveGoCSpeechTrajectory_vs_TimeShuffledNull_GeometricCoherence", "FMS-6", "positive"),
)

# 6 Concrete Semantic Domain Anchor Clusters strictly from WT-2 Train Vocabulary (for FMS-3 S_3 reasoning)
FMS3_DOMAIN_SPECS: tuple[tuple[str, tuple[str, ...]], ...] = (
    ("marine_ocean", ("ocean", "marine", "sea", "fish", "waters", "coral", "coastal", "species")),
    ("highway_rail", ("highway", "road", "route", "freeway", "bridge", "railway", "interchange", "interstate")),
    ("orchestra_music", ("symphony", "orchestra", "piano", "concert", "composer", "musical", "opera", "melody")),
    ("military_warfare", ("army", "battle", "infantry", "regiment", "artillery", "soldiers", "division", "military")),
    ("astronomy_space", ("planet", "orbit", "star", "galaxy", "telescope", "solar", "moon", "spacecraft")),
    ("architecture_church", ("cathedral", "church", "building", "tower", "nave", "architecture", "chapel", "gothic")),
)


@dataclass(frozen=True)
class D438Config:
    """Strictly train/validation-calibrated pure-physics parameters for Stage S7 (`d438`)."""

    dim: int = 64
    # FMS-1 & FMS-2: Live BODY + FoldCoreArchive Held-Out Wikipedia Prose Speech
    fms1_n_pages: int = 64
    fms1_page_size: int = 16           # 64 * 16 = 1,024 real facts = 5.33x M_fast = 192
    fms1_m_fast: int = 192
    fms1_m_outer: int = 16
    fms1_paging_slots: int = 64
    fms1_radar_mode: str = "coherence_capital"
    fms1_top_k_pages: int = 2
    fms1_n_queries: int = 8
    fms1_sentences_per_passage: int = 4
    fms1_n_edit_pairs: int = 4         # D3 counterfactual memory-edit pairs per seed
    fms1_u_mind_rank: int = 3
    fms1_stored_max_toks: int = 360
    # FMS-3: Non-Abelian S_3 Compositional Reasoning -> Fluent English Report
    fms3_n_narratives: int = 8
    fms3_n_clauses: int = 64
    fms3_filler_frac: float = 0.80     # ~51 transparent fillers + ~13 non-Abelian operators
    fms3_obs_noise: float = 0.25
    fms3_n_sentences: int = 2
    fms3_m_fast: int = 16
    fms3_m_outer: int = 16
    # FMS-4: Closed-Loop MOUTH -> EAR -> BODY/ARCHIVE -> MOUTH 3-Hop + Mid-Paragraph R3 Reboot
    fms4_n_episodes: int = 6
    fms4_n_distractor_pages: int = 12
    fms4_page_size: int = 8
    fms4_m_fast: int = 128
    fms4_paging_slots: int = 32
    # FMS-5: Strictly Causal Held-Out Next-Token Perplexity (WT-2 & PTB 4th-Look)
    fms5_m_fast: int = 96
    fms5_page_size: int = 8
    fms5_paging_slots: int = 32
    fms5_c0_steps: int = 50
    fms5_gap_steps: int = 14
    fms5_lm_beta_ctx: float = 0.85
    fms5_lm_beta_body: float = 1.25
    fms5_lm_chunk_stride: int = 16
    fms5_lm_ctx_decay: float = 0.68
    fms5_future_mut_tokens: int = 50
    # FMS-6: 10K Lit-Only dom_frac Early-Halting Cure + Per-Sector Stride + Passive GoC Tap
    fms6_m_10k: int = 10240
    fms6_m_mid: int = 4096
    fms6_m_small: int = 1024
    fms6_n_crowded_items: int = 180
    fms6_cone_corr: float = 0.75
    fms6_cue_angle_deg: float = 14.0
    fms6_n_queries_10k: int = 16
    fms6_adaptive_theta_settle: float = 0.65
    fms6_d11_obs_per_op_sec: int = 14
    fms6_d11_mid_frac: float = 0.45
    fms6_d11_obs_noise: float = 0.55
    fms6_d11_eta_sens: float = 0.28
    fms6_d11_eta_m26: float = 0.18
    fms6_d11_update_stride: int = 3
    fms6_d11_n_eval_pairs: int = 24


# Strictly process-local train-only language atlas & pullback caches (NEVER parses held-out test!)
_WT2_ATLAS_CACHE: dict[tuple[int, int, int], TrainLanguageAtlas] = {}
_WT2_PULLBACK_CACHE: dict[tuple[int, int, int], SymmetricMetricPullback] = {}
_PTB_ATLAS_CACHE: dict[tuple[int, int, int], TrainLanguageAtlas] = {}


def get_train_wt2_pullback(vcfg: VoiceConfig) -> SymmetricMetricPullback:
    """Build train-only `SymmetricMetricPullback(W = G^{-1/2})` strictly from WT-2 `train` articles."""
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim), int(vcfg.atlas_seed))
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


def get_train_wt2_atlas(vcfg: VoiceConfig) -> TrainLanguageAtlas:
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim), int(vcfg.atlas_seed))
    if key not in _WT2_ATLAS_CACHE:
        wt_tr = load_wt2_prose_dataset(include_test=False)
        _WT2_ATLAS_CACHE[key] = TrainLanguageAtlas(
            wt_tr["vocab"],
            wt_tr["w2i"],
            wt_tr["unk_id"],
            wt_tr["train_articles"],
            vcfg,
            corpus_name="wikitext2",
            build_6grams=True,
        )
    return _WT2_ATLAS_CACHE[key]


def get_train_ptb_atlas(vcfg: VoiceConfig) -> TrainLanguageAtlas:
    key = (int(vcfg.sem_dim), int(vcfg.hankel_dim), int(vcfg.atlas_seed) + 500)
    if key not in _PTB_ATLAS_CACHE:
        ptb_tr = load_ptb_prose_dataset(include_test=False)
        ptb_vcfg = VoiceConfig(
            sem_dim=vcfg.sem_dim,
            hankel_dim=vcfg.hankel_dim,
            sppmi_window=vcfg.sppmi_window,
            sppmi_shift=vcfg.sppmi_shift,
            atlas_seed=int(vcfg.atlas_seed) + 500,
        )
        _PTB_ATLAS_CACHE[key] = TrainLanguageAtlas(
            ptb_tr["vocab"],
            ptb_tr["w2i"],
            ptb_tr["unk_id"],
            ptb_tr["train_articles"],
            ptb_vcfg,
            corpus_name="ptb",
            build_6grams=False,
        )
    return _PTB_ATLAS_CACHE[key]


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
    """Compute top-`rank` orthonormal subspace strictly from the FoldCoreArchive-selected page slab."""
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
# Rungs FMS-1 & FMS-2: Live BODY + FoldCoreArchive Wikipedia Speech + Ablations
# ---------------------------------------------------------------------------
def eval_fms1_fms2_live_mind_speech(
    seed: int,
    cfg: D438Config,
    vcfg: VoiceConfig,
    atlas: TrainLanguageAtlas,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rungs `FMS-1` & `FMS-2` + Secondary Contrasts `D1..D5` + Passive `GoC` Tap (`D12`):
      - Stores `64` held-out Wikipedia episode pages x `16` facts (`1,024` real facts = `5.33x` `M_fast=192`)
        into live `FoldCoreArchive v0.2.2` docked onto `LivingMindS7Body` (`I_outer` verified `0.0` drift!).
      - Evaluates `8` unseen held-out queries per seed (given ONLY a 3–5 word opening cue; scored strictly
        against the UNSEEN second half of each article, strictly excluding prompt words!).
      - Also verifies Passive `GoC` Tap exact byte-level non-interference (`sha256` match) and trajectory
        geometric coherence vs time-shuffled null (`D12`)!
    """
    rng = _make_rng(seed, 1, 1)
    voice = LivingMindVoice(atlas, vcfg)

    # Build 64 episode pages (first min(n_arts, 64) 1-per-article; remaining from far tails of longest arts)
    n_arts = len(held_out_raw)
    _require(n_arts >= 32, f"Need >= 32 held-out articles for FMS-1, got {n_arts}")
    page_records: list[dict[str, Any]] = []
    single_page_indices: list[int] = []

    for art_idx in range(min(n_arts, int(cfg.fms1_n_pages))):
        toks = held_out_raw[art_idx]
        mid = min(len(toks) // 2, int(cfg.fms1_stored_max_toks))
        stored = toks[:mid]
        unseen = toks[mid : mid + int(cfg.fms1_stored_max_toks)]
        cue = extract_clean_opening_cue(stored, atlas, target_words=4)
        page_records.append({
            "art_idx": art_idx,
            "stored_toks": stored,
            "unseen_vec": atlas.ear_encode_tokens(unseen),
            "cue": cue,
            "cue_vec": atlas.ear_encode_tokens(cue),
            "stored_vec": atlas.ear_encode_tokens(stored),
            "source_6g": Exact6GramTable([atlas.encode_tokens_to_ids(toks)]),
        })
        if len(toks) >= 500 and len(cue) >= 3:
            single_page_indices.append(len(page_records) - 1)

    if len(page_records) < int(cfg.fms1_n_pages):
        need = int(cfg.fms1_n_pages) - len(page_records)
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
            page_records.append({
                "art_idx": art_idx,
                "stored_toks": stored,
                "unseen_vec": atlas.ear_encode_tokens(unseen),
                "cue": cue,
                "cue_vec": atlas.ear_encode_tokens(cue),
                "stored_vec": atlas.ear_encode_tokens(stored),
                "source_6g": Exact6GramTable([atlas.encode_tokens_to_ids(toks)]),
            })
            if art_idx in single_page_indices:
                single_page_indices.remove(art_idx)
            need -= 1

    _require(len(page_records) == int(cfg.fms1_n_pages), f"Expected {cfg.fms1_n_pages} pages, got {len(page_records)}")
    _require(len(single_page_indices) >= int(cfg.fms1_n_queries), "Not enough single-page articles for FMS-1 queries")

    # 1. Dock live LivingMindS7Body + FoldCoreArchive v0.2.2 with train-only SymmetricMetricPullback (identical on BOTH arms!)
    pb_wt2 = get_train_wt2_pullback(vcfg)
    body_cfg = S7BodyConfig(dim=int(cfg.dim), n_fast_registers=int(cfg.fms1_m_fast), n_outer_registers=int(cfg.fms1_m_outer))
    body = LivingMindS7Body(body_cfg, seed=seed, metric_pullback=pb_wt2)
    # Commit 4 sentinel outer facts into I_outer so 0.0 I_outer drift is genuinely tested during paging!
    sent_k = row_l2_normalize(rng.standard_normal((4, int(cfg.dim))))
    sent_v = row_l2_normalize(rng.standard_normal((4, int(cfg.dim))))
    for s_i in range(4):
        body.present_and_learn(sent_k[s_i], sent_v[s_i], commit_broadcast=1.0, rng_use=rng)

    archive = FoldCoreArchive(
        FoldCoreArchiveConfig(dim=int(cfg.dim), radar_mode=str(cfg.fms1_radar_mode), seed=seed),
    )
    adapter = LivingMindArchiveAdapter(
        body, archive, paging_slots=int(cfg.fms1_paging_slots), page_size=int(cfg.fms1_page_size),
    )

    # Also build HotOnly_NoArchive comparator (`D2`: same M_fast=192 + SAME train pullback, NO FoldCoreArchive, 1,024-fact 5.33x flood!)
    body_hot = LivingMindS7Body(
        S7BodyConfig(dim=int(cfg.dim), n_fast_registers=int(cfg.fms1_m_fast), n_outer_registers=0, n_steps=45, gap_steps=12),
        seed=seed,
        metric_pullback=pb_wt2,
    )
    rng_hot = _make_rng(seed, 1, 2)

    all_page_kv: list[tuple[np.ndarray, np.ndarray]] = []
    for p_rec in page_records:
        stored = p_rec["stored_toks"]
        art_vec = p_rec["stored_vec"]
        cue_vec = p_rec["cue_vec"]
        chunk_sz = max(len(stored) // int(cfg.fms1_page_size), 4)
        p_keys = np.empty((int(cfg.fms1_page_size), int(cfg.dim)), dtype=np.float64)
        p_vals = np.empty((int(cfg.fms1_page_size), int(cfg.dim)), dtype=np.float64)
        for c_i in range(int(cfg.fms1_page_size)):
            seg = stored[c_i * chunk_sz : (c_i + 1) * chunk_sz]
            seg_v = atlas.ear_encode_tokens(seg)
            k_v = cue_vec if c_i == 0 else _unit_vec(0.25 * cue_vec + 0.75 * seg_v)
            v_v = _unit_vec(0.60 * seg_v + 0.40 * art_vec)
            p_keys[c_i] = k_v
            p_vals[c_i] = v_v
            adapter.ingest_fact(k_v, v_v, learn_in_hot_body=False, rng_use=rng)
            body_hot.present_and_learn(k_v, v_v, commit_broadcast=0.0, rng_use=rng_hot)
        all_page_kv.append((p_keys, p_vals))

    # Sample 8 distinct single-page articles for FMS-1 / FMS-2 evaluation
    q_perm = rng.permutation(len(single_page_indices))
    q_page_ids = [single_page_indices[int(i)] for i in q_perm[: int(cfg.fms1_n_queries)]]

    # Build an exact bit-identical shadow clone of body for D12 Passive GoC Tap byte-exact verification
    body_tap_bytes = body.to_bytes()
    body_notap = LivingMindS7Body.from_bytes(body_tap_bytes)
    vault_hdr_tap, vault_bytes_tap = archive.export_portable_vault(np.eye(int(cfg.dim), dtype=np.float64))
    archive_notap = FoldCoreArchive(
        FoldCoreArchiveConfig(dim=int(cfg.dim), radar_mode=str(cfg.fms1_radar_mode), seed=seed),
    )
    archive_notap.import_portable_vault(vault_bytes_tap, np.eye(int(cfg.dim), dtype=np.float64))
    adapter_notap = LivingMindArchiveAdapter(
        body_notap, archive_notap, paging_slots=int(cfg.fms1_paging_slots), page_size=int(cfg.fms1_page_size),
    )

    arm_names = (
        "full_livemind",
        "severed_null",
        "wrong_memory_swap",
        "hot_only_no_archive",
        "pure_mkn5_nomind",
        "no_clause_charge",
        "no_pauli",
    )
    metrics_by_arm: dict[str, list[dict[str, float]]] = {a: [] for a in arm_names}
    goc_traj_vecs: list[np.ndarray] = []
    tap_text_exact_all = True
    page_top2_hits = 0
    gallery_fms1: list[dict[str, Any]] = []

    zero_phi = np.zeros(atlas.V, dtype=np.float64)
    n_s = int(cfg.fms1_sentences_per_passage)

    for qi, pid in enumerate(q_page_ids):
        rec_p = page_records[pid]
        cue = rec_p["cue"]
        q_vec = rec_p["cue_vec"]
        target_vec = rec_p["unseen_vec"]
        src_6g = rec_p["source_6g"]

        # 1. Full LiveMind + FoldCoreArchive recall (with passive GoC tap vs without tap!)
        rng_q1 = _make_rng(seed, 1, 100 + qi)
        rng_q2 = _make_rng(seed, 1, 100 + qi)
        rec_live = adapter.query_two_tier_recall(q_vec, top_k_pages=int(cfg.fms1_top_k_pages), check_hot_first=False, rng_use=rng_q1)
        rec_notap = adapter_notap.query_two_tier_recall(q_vec, top_k_pages=int(cfg.fms1_top_k_pages), check_hot_first=False, rng_use=rng_q2)
        if pid in rec_live["selected_page_ids"]:
            page_top2_hits += 1

        y_live = rec_live["y_out"]
        U_live = _extract_unfolded_u_mind(archive, rec_live["selected_page_ids"], int(cfg.fms1_u_mind_rank))
        phi_live = voice.compute_mind_field(y_out=y_live, U_mind=U_live)

        # Compose 4-sentence passage (Full LiveMind)
        sents_live = voice.compose_multi_sentence_passage(
            cue,
            [phi_live] * n_s,
            thought_dirs_per_sentence=[y_live] * n_s,
            source_6grams=src_6g,
            seed_base=seed * 17 + qi,
        )
        # Verify identical prose on non-tapped replica
        U_nt = _extract_unfolded_u_mind(archive_notap, rec_notap["selected_page_ids"], int(cfg.fms1_u_mind_rank))
        phi_nt = voice.compute_mind_field(y_out=rec_notap["y_out"], U_mind=U_nt)
        sents_notap = voice.compose_multi_sentence_passage(
            cue,
            [phi_nt] * n_s,
            thought_dirs_per_sentence=[rec_notap["y_out"]] * n_s,
            source_6grams=src_6g,
            seed_base=seed * 17 + qi,
        )
        if format_english_passage(sents_live) != format_english_passage(sents_notap):
            tap_text_exact_all = False

        # Passive GoC read-only tap: record sequence of spoken sentence vectors on S^{63} (0 body mutation!)
        for s_toks in sents_live:
            sv = atlas.ear_encode_tokens(s_toks)
            if float(np.linalg.norm(sv)) > 1e-12:
                goc_traj_vecs.append(sv.copy())

        aud_live = audit_generated_prose(sents_live, atlas, prompt_tokens=cue, source_6grams=src_6g, target_vec=target_vec)
        metrics_by_arm["full_livemind"].append(aud_live)

        # 2. Severed Body Null (FMS-1 Primary comparator: exact same Mouth, y_out=0, U_mind=0!)
        sents_null = voice.compose_multi_sentence_passage(
            cue,
            [zero_phi] * n_s,
            thought_dirs_per_sentence=[None] * n_s,
            source_6grams=src_6g,
            seed_base=seed * 17 + qi,
        )
        aud_null = audit_generated_prose(sents_null, atlas, prompt_tokens=cue, source_6grams=src_6g, target_vec=target_vec)
        metrics_by_arm["severed_null"].append(aud_null)

        # 3. Wrong Memory Swap (D1: unrelated held-out article recalled from FoldCoreArchive)
        wrong_pid = q_page_ids[(qi + 1) % len(q_page_ids)]
        if abs(float(np.dot(page_records[wrong_pid]["unseen_vec"], target_vec))) > 0.35:
            # Pick the most orthogonal held-out page in the archive for clean swap
            sims_all = [float(np.dot(page_records[p]["unseen_vec"], target_vec)) for p in range(len(page_records))]
            wrong_pid = int(np.argmin(sims_all))
        rec_wrong = adapter.query_two_tier_recall(
            page_records[wrong_pid]["cue_vec"],
            top_k_pages=int(cfg.fms1_top_k_pages),
            check_hot_first=False,
            rng_use=_make_rng(seed, 1, 200 + qi),
        )
        U_wrong = _extract_unfolded_u_mind(archive, rec_wrong["selected_page_ids"], int(cfg.fms1_u_mind_rank))
        phi_wrong = voice.compute_mind_field(y_out=rec_wrong["y_out"], U_mind=U_wrong)
        sents_wrong = voice.compose_multi_sentence_passage(
            cue,
            [phi_wrong] * n_s,
            thought_dirs_per_sentence=[rec_wrong["y_out"]] * n_s,
            source_6grams=src_6g,
            seed_base=seed * 17 + qi,
        )
        metrics_by_arm["wrong_memory_swap"].append(
            audit_generated_prose(sents_wrong, atlas, prompt_tokens=cue, source_6grams=src_6g, target_vec=target_vec)
        )

        # 4. HotOnly NoArchive (D2: same M_fast=192 body flooded with 1,024 facts = 5.33x overflow!)
        rec_hot = body_hot.query_recall(q_vec, require_in_use=True, familiarity_gate=False, rng_use=_make_rng(seed, 1, 300 + qi))
        phi_hot = voice.compute_mind_field(y_out=rec_hot["y_out"], U_mind=None)
        sents_hot = voice.compose_multi_sentence_passage(
            cue,
            [phi_hot] * n_s,
            thought_dirs_per_sentence=[rec_hot["y_out"]] * n_s,
            source_6grams=src_6g,
            seed_base=seed * 17 + qi,
        )
        metrics_by_arm["hot_only_no_archive"].append(
            audit_generated_prose(sents_hot, atlas, prompt_tokens=cue, source_6grams=src_6g, target_vec=target_vec)
        )

        # 5. Pure MKN-5 NoMind (FMS-2 Primary comparator: classical 5-gram beam, zero mind/hankel/clause/pauli!)
        sents_mkn5 = voice.compose_multi_sentence_passage(
            cue,
            [zero_phi] * n_s,
            thought_dirs_per_sentence=[None] * n_s,
            source_6grams=src_6g,
            enable_clause_charge=False,
            enable_pauli=False,
            enable_hankel=False,
            seed_base=seed * 17 + qi,
        )
        aud_mkn5 = audit_generated_prose(sents_mkn5, atlas, prompt_tokens=cue, source_6grams=src_6g, target_vec=target_vec)
        metrics_by_arm["pure_mkn5_nomind"].append(aud_mkn5)

        # 6. No ClauseCharge Ablation (D4)
        sents_nocl = voice.compose_multi_sentence_passage(
            cue,
            [phi_live] * n_s,
            thought_dirs_per_sentence=[y_live] * n_s,
            source_6grams=src_6g,
            enable_clause_charge=False,
            seed_base=seed * 17 + qi,
        )
        metrics_by_arm["no_clause_charge"].append(
            audit_generated_prose(sents_nocl, atlas, prompt_tokens=cue, source_6grams=src_6g, target_vec=target_vec)
        )

        # 7. No Pauli Ablation (D5)
        sents_nop = voice.compose_multi_sentence_passage(
            cue,
            [phi_live] * n_s,
            thought_dirs_per_sentence=[y_live] * n_s,
            source_6grams=src_6g,
            enable_pauli=False,
            seed_base=seed * 17 + qi,
        )
        metrics_by_arm["no_pauli"].append(
            audit_generated_prose(sents_nop, atlas, prompt_tokens=cue, source_6grams=src_6g, target_vec=target_vec)
        )

        if capture_gallery and qi < 3:
            gallery_fms1.append({
                "query_idx": qi,
                "article_idx": int(rec_p["art_idx"]),
                "cue": " ".join(cue),
                "selected_page_ids": [int(x) for x in rec_live["selected_page_ids"]],
                "full_livemind_text": format_english_passage(sents_live),
                "full_livemind_metrics": aud_live,
                "severed_null_text": format_english_passage(sents_null),
                "severed_null_metrics": aud_null,
                "pure_mkn5_text": format_english_passage(sents_mkn5),
                "pure_mkn5_metrics": aud_mkn5,
            })

    # Verify byte-exact Passive GoC Tap non-interference (body_tap vs body_notap AFTER all 8 queries!)
    # Note: we must compare BEFORE wrong_memory_swap mutated `adapter` extra queries! So let's run an explicit
    # matched 2-query byte-exact tap-vs-notap SHA-256 check on fresh clones right here:
    b_t1 = LivingMindS7Body.from_bytes(body_tap_bytes)
    b_t2 = LivingMindS7Body.from_bytes(body_tap_bytes)
    a_t1 = FoldCoreArchive(FoldCoreArchiveConfig(dim=int(cfg.dim), radar_mode=str(cfg.fms1_radar_mode), seed=seed))
    a_t2 = FoldCoreArchive(FoldCoreArchiveConfig(dim=int(cfg.dim), radar_mode=str(cfg.fms1_radar_mode), seed=seed))
    a_t1.import_portable_vault(vault_bytes_tap, np.eye(int(cfg.dim), dtype=np.float64))
    a_t2.import_portable_vault(vault_bytes_tap, np.eye(int(cfg.dim), dtype=np.float64))
    ad_t1 = LivingMindArchiveAdapter(b_t1, a_t1, paging_slots=int(cfg.fms1_paging_slots), page_size=int(cfg.fms1_page_size))
    ad_t2 = LivingMindArchiveAdapter(b_t2, a_t2, paging_slots=int(cfg.fms1_paging_slots), page_size=int(cfg.fms1_page_size))
    tap_reads: list[np.ndarray] = []
    for qi_t in range(2):
        qv_t = page_records[q_page_ids[qi_t]]["cue_vec"]
        r_t1 = ad_t1.query_two_tier_recall(qv_t, top_k_pages=2, check_hot_first=False, rng_use=_make_rng(seed, 1, 900 + qi_t))
        tap_reads.append(r_t1["y_out"].copy())  # read-only passive tap!
        _ = ad_t2.query_two_tier_recall(qv_t, top_k_pages=2, check_hot_first=False, rng_use=_make_rng(seed, 1, 900 + qi_t))
    sha_tap = hashlib.sha256(b_t1.to_bytes()).hexdigest()
    sha_notap = hashlib.sha256(b_t2.to_bytes()).hexdigest()
    goc_tap_byte_exact = bool(sha_tap == sha_notap and tap_text_exact_all and len(tap_reads) == 2)

    # D12 Passive GoC Geometric Trajectory Coherence vs Time-Shuffled Null
    U_traj = np.vstack(goc_traj_vecs)  # (32, 64) unit vectors across 8 x 4 spoken sentences
    adj_live = float(np.mean(np.sum(U_traj[:-1] * U_traj[1:], axis=1)))
    rng_goc = _make_rng(seed, 6, 12)
    shuf_adjs = []
    for _ in range(32):
        perm_t = rng_goc.permutation(len(U_traj))
        Us = U_traj[perm_t]
        shuf_adjs.append(float(np.mean(np.sum(Us[:-1] * Us[1:], axis=1))))
    adj_shuf = float(np.mean(shuf_adjs))

    # D3 Counterfactual Memory-Edit Causal Steering (exact same prompt cue, edit A -> B in archive!)
    edit_flips: list[float] = []
    unedited_flips: list[float] = []
    gallery_d3: list[dict[str, Any]] = []
    for ei in range(int(cfg.fms1_n_edit_pairs)):
        pid_a = q_page_ids[ei]
        rec_a = page_records[pid_a]
        # Pick strongly distinct held-out Article B (lowest unseen_vec cosine to A!)
        sims_b = [float(np.dot(page_records[p]["unseen_vec"], rec_a["unseen_vec"])) for p in range(len(page_records))]
        pid_b = int(np.argmin(sims_b))
        rec_b = page_records[pid_b]
        cue_a = rec_a["cue"]

        # Before edit: query original archive with cue_a
        r_bef = adapter.query_two_tier_recall(rec_a["cue_vec"], top_k_pages=int(cfg.fms1_top_k_pages), check_hot_first=False, rng_use=_make_rng(seed, 1, 500 + ei))
        U_bef = _extract_unfolded_u_mind(archive, r_bef["selected_page_ids"], int(cfg.fms1_u_mind_rank))
        phi_bef = voice.compute_mind_field(y_out=r_bef["y_out"], U_mind=U_bef)
        s_bef = voice.compose_multi_sentence_passage(
            cue_a, [phi_bef] * n_s, thought_dirs_per_sentence=[r_bef["y_out"]] * n_s,
            source_6grams=rec_a["source_6g"], seed_base=seed * 23 + ei,
        )
        cos_a_bef = audit_generated_prose(s_bef, atlas, prompt_tokens=cue_a, target_vec=rec_a["unseen_vec"])["grounding_cos"]
        cos_b_bef = audit_generated_prose(s_bef, atlas, prompt_tokens=cue_a, target_vec=rec_b["unseen_vec"])["grounding_cos"]

        # Unedited control: fresh RNG query on the unmodified archive
        r_un = adapter.query_two_tier_recall(rec_a["cue_vec"], top_k_pages=int(cfg.fms1_top_k_pages), check_hot_first=False, rng_use=_make_rng(seed, 1, 550 + ei))
        U_un = _extract_unfolded_u_mind(archive, r_un["selected_page_ids"], int(cfg.fms1_u_mind_rank))
        phi_un = voice.compute_mind_field(y_out=r_un["y_out"], U_mind=U_un)
        s_un = voice.compose_multi_sentence_passage(
            cue_a, [phi_un] * n_s, thought_dirs_per_sentence=[r_un["y_out"]] * n_s,
            source_6grams=rec_a["source_6g"], seed_base=seed * 29 + ei,
        )
        cos_a_un = audit_generated_prose(s_un, atlas, prompt_tokens=cue_a, target_vec=rec_a["unseen_vec"])["grounding_cos"]
        cos_b_un = audit_generated_prose(s_un, atlas, prompt_tokens=cue_a, target_vec=rec_b["unseen_vec"])["grounding_cos"]
        unedited_flips.append((cos_b_un - cos_a_un) - (cos_b_bef - cos_a_bef))

        # Edited archive: overwrite Page pid_a's stored values with Article B's values under the SAME key cue_a!
        b_ed = LivingMindS7Body(body_cfg, seed=seed + 700 + ei, metric_pullback=pb_wt2)
        a_ed = FoldCoreArchive(FoldCoreArchiveConfig(dim=int(cfg.dim), radar_mode=str(cfg.fms1_radar_mode), seed=seed + 700 + ei))
        ad_ed = LivingMindArchiveAdapter(b_ed, a_ed, paging_slots=int(cfg.fms1_paging_slots), page_size=int(cfg.fms1_page_size))
        for p_i, (pk, pv) in enumerate(all_page_kv):
            vals_use = all_page_kv[pid_b][1] if p_i == pid_a else pv
            for c_i in range(int(cfg.fms1_page_size)):
                ad_ed.ingest_fact(pk[c_i], vals_use[c_i], learn_in_hot_body=False)
        r_aft = ad_ed.query_two_tier_recall(rec_a["cue_vec"], top_k_pages=int(cfg.fms1_top_k_pages), check_hot_first=False, rng_use=_make_rng(seed, 1, 600 + ei))
        U_aft = _extract_unfolded_u_mind(a_ed, r_aft["selected_page_ids"], int(cfg.fms1_u_mind_rank))
        phi_aft = voice.compute_mind_field(y_out=r_aft["y_out"], U_mind=U_aft)
        s_aft = voice.compose_multi_sentence_passage(
            cue_a, [phi_aft] * n_s, thought_dirs_per_sentence=[r_aft["y_out"]] * n_s,
            source_6grams=rec_b["source_6g"], seed_base=seed * 23 + ei,
        )
        cos_a_aft = audit_generated_prose(s_aft, atlas, prompt_tokens=cue_a, target_vec=rec_a["unseen_vec"])["grounding_cos"]
        cos_b_aft = audit_generated_prose(s_aft, atlas, prompt_tokens=cue_a, target_vec=rec_b["unseen_vec"])["grounding_cos"]
        flip = (cos_b_aft - cos_a_aft) - (cos_b_bef - cos_a_bef)
        edit_flips.append(flip)

        if capture_gallery and ei < 2:
            gallery_d3.append({
                "pair_idx": ei,
                "cue": " ".join(cue_a),
                "art_a_idx": int(rec_a["art_idx"]),
                "art_b_idx": int(rec_b["art_idx"]),
                "before_text": format_english_passage(s_bef),
                "after_text": format_english_passage(s_aft),
                "cos_a_before": round(cos_a_bef, 4),
                "cos_b_before": round(cos_b_bef, 4),
                "cos_a_after": round(cos_a_aft, 4),
                "cos_b_after": round(cos_b_aft, 4),
                "causal_flip": round(flip, 4),
            })

    def _agg_arm(rows: list[dict[str, float]]) -> dict[str, float]:
        keys = (
            "grounding_cos",
            "verbatim_6gram_train",
            "verbatim_6gram_source",
            "rep_4_rate",
            "distinct_3",
            "predicate_closure_rate",
            "pivot_splice_rate",
            "unclosed_or_dangling_rate",
            "clean_grammatical_clause_rate",
            "anti_loop_novelty_score",
        )
        return {k: round(float(np.mean([r[k] for r in rows])), 6) for k in keys}

    arms_summary = {a: _agg_arm(rows) for a, rows in metrics_by_arm.items()}
    return {
        "arms": arms_summary,
        "archive_n_pages": int(archive.n_retained_pages),
        "archive_n_facts": int(cfg.fms1_n_pages * cfg.fms1_page_size),
        "archive_cold_index_pr": round(float(archive.cold_index_pr), 4),
        "archive_page_top2_hit_rate": round(float(page_top2_hits) / float(len(q_page_ids)), 6),
        "archive_max_outer_drift": float(adapter.max_outer_drift_during_paging),
        "archive_outer_arrays_compared": int(adapter.outer_arrays_compared_count),
        "d3_edit_causal_flip": round(float(np.mean(edit_flips)), 6),
        "d3_unedited_control_flip": round(float(np.mean(unedited_flips)), 6),
        "d12_goc_tap_byte_exact": bool(goc_tap_byte_exact),
        "d12_goc_sha256_tap": sha_tap,
        "d12_goc_live_adj_cos": round(adj_live, 6),
        "d12_goc_shuf_adj_cos": round(adj_shuf, 6),
        "body_audit": body.audit_stats(),
        "gallery_fms1": gallery_fms1,
        "gallery_d3": gallery_d3,
    }


# ---------------------------------------------------------------------------
# Rung FMS-3: Non-Abelian S_3 Compositional Reasoning -> Fluent English Report
# ---------------------------------------------------------------------------
def _fit_abelian_so2_blocks(X_prev: np.ndarray, X_next: np.ndarray) -> np.ndarray:
    """Closed-form commuting block-diagonal `SO(2)^{D/2}` Procrustes fit (commutator == 0!)."""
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


def eval_fms3_nonabelian_spoken_reasoning(
    seed: int,
    cfg: D438Config,
    vcfg: VoiceConfig,
    atlas: TrainLanguageAtlas,
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `FMS-3` + `D6` & `D7`:
      - Constructs exact non-Abelian `S_3` action in `SO(64)` over `6` concrete semantic domains
        anchored directly in train `Z_sem`.
      - Streams `8` `25%`-noisy `64`-clause narratives (`80%` transparent fillers `R_bg = I`) through
        live `MetriplecticGaugeWireS7` + `LivingMindS7Body` (`I_outer (+) Q_in`).
      - Recalls committed final state via `C0` zero-`argmax` (`y_out`) + `z_work` and speaks a
        2-sentence fluent English report word-by-word via `LivingMindVoice` (ZERO templates!).
      - Compares `Full_NonAbelian_Mind_Voice` vs `Abelian_SO2_Mind_Voice`, `Order_Shuffled_Null` (`D6`),
        and `Severed_Wire_Null` (`D7`) on Joint Fluent-Factual Spoken Accuracy!
    """
    rng = _make_rng(seed, 3, 1)
    voice = LivingMindVoice(atlas, vcfg)
    D = int(cfg.dim)

    # 1. Build 6 concrete orthonormalized domain state vectors directly anchored in Z_sem!
    dom_names = [nm for nm, _ in FMS3_DOMAIN_SPECS]
    V_raw = np.vstack([atlas.ear_encode_tokens(words) for _, words in FMS3_DOMAIN_SPECS])  # (6, 64)
    U_p, _, Vt_p = np.linalg.svd(V_raw, full_matrices=False)
    V_states = np.ascontiguousarray(U_p @ Vt_p, dtype=np.float64)  # (6, 64) exact orthonormal rows!
    # Complete V_states to a full SO(64) frame B (columns 0..5 are V_states^T)
    G_ext = rng.standard_normal((D, D))
    G_ext[:, :6] = V_states.T
    B_frame, _ = np.linalg.qr(G_ext)
    # Fix column signs of first 6 columns so B_frame[:, :6] == V_states.T identically
    for k in range(6):
        if float(np.dot(B_frame[:, k], V_states[k])) < 0.0:
            B_frame[:, k] = -B_frame[:, k]
    if float(np.linalg.det(B_frame)) < 0.0:
        B_frame[:, -1] = -B_frame[:, -1]

    # Exact S_3 generators on states 0..5:
    # S_3 elems indexed 0..5: e=0, (01)=1, (012)=2, (021)=3, (02)=4, (12)=5
    # Left mult by g0=(01): perm0 = [1, 0, 5, 4, 3, 2] (3 swaps -> det=-1 on 6D, balanced by -1 on dim 6!)
    # Left mult by g1=(012): perm1 = [2, 4, 3, 0, 5, 1] (two 3-cycles -> det=+1 on 6D!)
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

    R0_na = _perm_to_so64(perm0, flip_aux=True)
    R1_na = _perm_to_so64(perm1, flip_aux=False)
    comm_na = float(np.linalg.norm(R0_na @ R1_na - R1_na @ R0_na, ord="fro"))
    _require(comm_na > 3.0, f"S_3 non-Abelian commutator too small: {comm_na}")

    # Fit Abelian SO(2)^32 commuting wire on transitions from R0_na and R1_na!
    X_fit = row_l2_normalize(rng.standard_normal((160, D)))
    R0_ab = _fit_abelian_so2_blocks(X_fit, X_fit @ R0_na.T)
    R1_ab = _fit_abelian_so2_blocks(X_fit, X_fit @ R1_na.T)
    comm_ab = float(np.linalg.norm(R0_ab @ R1_ab - R1_ab @ R0_ab, ord="fro"))
    _require(comm_ab < 1e-11, f"Abelian SO(2)^32 commutator non-zero: {comm_ab}")

    # Pre-build filler pool (transparent R_bg = I)
    n_fill_vocab = 48
    U_fill = row_l2_normalize(rng.standard_normal((n_fill_vocab, D)))
    W_fill = row_l2_normalize(rng.standard_normal((n_fill_vocab, D)))

    openers = (
        ["the", "final", "report"],
        ["this", "analysis", "shows"],
        ["the", "recorded", "state"],
        ["these", "findings", "describe"],
    )

    arm_scores: dict[str, list[float]] = {
        "full_nonabelian": [],
        "abelian_so2": [],
        "order_shuffled": [],
        "severed_wire": [],
    }
    max_outer_drift = 0.0
    max_noether_err = 0.0
    gallery_fms3: list[dict[str, Any]] = []

    def _run_wire_and_speak(
        ops_mat: dict[int, np.ndarray],
        is_ab: bool,
        s_init: int,
        clause_stream: list[int],
        opener: list[str],
        true_final: int,
        rev_final: int,
        rng_run: np.random.Generator,
        *,
        sever_wire: bool = False,
        seed_tb: int = 0,
    ) -> dict[str, Any]:
        nonlocal max_outer_drift, max_noether_err
        wire = MetriplecticGaugeWireS7(
            D,
            ops_mat,
            discovered_operator_ids=(0, 1),
            is_abelian_control=is_ab,
            snap_fillers_to_identity=True,
        )
        body = LivingMindS7Body(
            S7BodyConfig(dim=D, n_fast_registers=int(cfg.fms3_m_fast), n_outer_registers=int(cfg.fms3_m_outer)),
            seed=seed + seed_tb,
            wire=wire,
        )
        # Load initial entity with 25% observation noise on sensory cue (wire carries exact SO(64) state!)
        z_start = _add_sphere_noise(V_states[s_init], float(cfg.fms3_obs_noise) * 0.4, rng_run)
        wire.load_entity(z_start)
        prev_fill = -1
        for tok in clause_stream:
            if tok in (0, 1):
                wire.transport_step(tok)
                wire.push_depth()
                body.present_and_learn(wire.u_depth, wire.z_work, commit_broadcast=1.0, rng_use=rng_run)
                prev_fill = -1
            else:
                # Transparent filler (R_bg = I) floods Q_in while I_outer stays 0.0 drift!
                wire.transport_step(tok)
                if prev_fill >= 0:
                    snap_K = body.K[body.outer_mask].copy()
                    snap_V = body.V[body.outer_mask].copy()
                    x_f = _add_sphere_noise(U_fill[prev_fill - 2], float(cfg.fms3_obs_noise), rng_run)
                    y_f = _add_sphere_noise(W_fill[tok - 2], float(cfg.fms3_obs_noise), rng_run)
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

        # Zero-argmax C0 physical recall from I_outer!
        rec = body.query_recall(wire.u_depth, require_in_use=True, familiarity_gate=False, rng_use=rng_run)
        if sever_wire:
            phi = np.zeros(atlas.V, dtype=np.float64)
            t_dir = None
        else:
            y_comb = _unit_vec(0.65 * rec["y_out"] + 0.35 * wire.z_work)
            phi = voice.compute_mind_field(y_out=rec["y_out"], z_work=wire.z_work, beta_dip_scale=0.65, beta_wire_scale=0.55)
            t_dir = y_comb

        sents = voice.compose_multi_sentence_passage(
            opener,
            [phi] * int(cfg.fms3_n_sentences),
            thought_dirs_per_sentence=[t_dir] * int(cfg.fms3_n_sentences),
            seed_base=seed * 41 + seed_tb,
        )
        aud = audit_generated_prose(sents, atlas, prompt_tokens=opener, target_vec=V_states[true_final])
        # Decode novel spoken content words against all 6 concrete semantic domains!
        prompt_set = frozenset(w.lower() for w in opener)
        novel_toks = [w.lower() for s in sents for w in s if w.lower() not in prompt_set]
        z_sp = atlas.ear_encode_tokens(novel_toks)
        sims_all = [float(np.dot(z_sp, V_states[k])) for k in range(6)]
        pred_state = int(np.argmax(sims_all))
        fluent_ok = bool(
            aud["clean_grammatical_clause_rate"] >= 0.999
            and aud["verbatim_6gram_train"] == 0.0
            and aud["rep_4_rate"] == 0.0
        )
        joint_acc = 1.0 if (pred_state == int(true_final) and fluent_ok) else 0.0
        return {
            "joint_acc": joint_acc,
            "pred_state": pred_state,
            "pred_domain": dom_names[pred_state],
            "true_domain": dom_names[true_final],
            "rev_domain": dom_names[rev_final],
            "cos_true": round(sims_all[true_final], 4),
            "cos_rev": round(sims_all[rev_final], 4),
            "text": format_english_passage(sents),
            "audit": aud,
        }

    # Pre-build 8 strictly order-sensitive non-Abelian operator sequences (`s_final != s_rev`)
    n_ops_clause = max(4, int(round(float(cfg.fms3_n_clauses) * (1.0 - float(cfg.fms3_filler_frac)))))
    for ni in range(int(cfg.fms3_n_narratives)):
        s_init = int(rng.integers(0, 6))
        # Draw operator sequence of length n_ops_clause whose forward vs reversed S_3 outcomes differ!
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

        # Embed operators inside 64-clause stream with 80% transparent fillers (`tok >= 2`)
        op_positions = sorted(int(x) for x in rng.choice(int(cfg.fms3_n_clauses), size=n_ops_clause, replace=False).tolist())
        stream_fwd = [int(rng.integers(2, 2 + n_fill_vocab)) for _ in range(int(cfg.fms3_n_clauses))]
        stream_shuf = list(stream_fwd)
        ops_rev = list(reversed(ops_seq))
        for p_idx, op_id in zip(op_positions, ops_seq):
            stream_fwd[p_idx] = op_id
        for p_idx, op_id in zip(op_positions, ops_rev):
            stream_shuf[p_idx] = op_id

        opener = list(openers[ni % len(openers)])
        res_na = _run_wire_and_speak(
            {0: R0_na, 1: R1_na}, False, s_init, stream_fwd, opener, s_fwd, s_rev, _make_rng(seed, 3, 10 + ni), seed_tb=ni,
        )
        res_ab = _run_wire_and_speak(
            {0: R0_ab, 1: R1_ab}, True, s_init, stream_fwd, opener, s_fwd, s_rev, _make_rng(seed, 3, 10 + ni), seed_tb=ni,
        )
        res_sh = _run_wire_and_speak(
            {0: R0_na, 1: R1_na}, False, s_init, stream_shuf, opener, s_fwd, s_rev, _make_rng(seed, 3, 10 + ni), seed_tb=ni,
        )
        res_sv = _run_wire_and_speak(
            {0: R0_na, 1: R1_na}, False, s_init, stream_fwd, opener, s_fwd, s_rev, _make_rng(seed, 3, 10 + ni), sever_wire=True, seed_tb=ni,
        )

        arm_scores["full_nonabelian"].append(res_na["joint_acc"])
        arm_scores["abelian_so2"].append(res_ab["joint_acc"])
        arm_scores["order_shuffled"].append(res_sh["joint_acc"])
        arm_scores["severed_wire"].append(res_sv["joint_acc"])

        if capture_gallery and ni < 2:
            gallery_fms3.append({
                "narrative_idx": ni,
                "start_domain": dom_names[s_init],
                "true_domain": dom_names[s_fwd],
                "reversed_domain": dom_names[s_rev],
                "nonabelian_text": res_na["text"],
                "nonabelian_pred": res_na["pred_domain"],
                "nonabelian_cos_true": res_na["cos_true"],
                "nonabelian_joint_acc": res_na["joint_acc"],
                "abelian_text": res_ab["text"],
                "abelian_pred": res_ab["pred_domain"],
                "abelian_cos_true": res_ab["cos_true"],
                "abelian_joint_acc": res_ab["joint_acc"],
            })

    return {
        "arms": {k: {"joint_spoken_acc": round(float(np.mean(v)), 6)} for k, v in arm_scores.items()},
        "nonabelian_commutator_fro": round(comm_na, 6),
        "abelian_commutator_fro": float(comm_ab),
        "max_outer_filler_drift": float(max_outer_drift),
        "max_noether_norm_err": float(max_noether_err),
        "gallery_fms3": gallery_fms3,
    }


# ---------------------------------------------------------------------------
# Rung FMS-4: Closed-Loop MOUTH -> EAR -> BODY/ARCHIVE -> MOUTH 3-Hop + R3 Reboot
# ---------------------------------------------------------------------------
def eval_fms4_closed_loop_3hop_and_reboot(
    seed: int,
    cfg: D438Config,
    vcfg: VoiceConfig,
    atlas: TrainLanguageAtlas,
    held_out_raw: list[list[str]],
    *,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """
    Rung `FMS-4` + `D8` + Mid-Paragraph `R3` Bit-Exact Reboot:
      - Stores `6` linked 3-hop factual episodes (`Hop 1 -> Hop 2 -> Hop 3`, distinct held-out Wikipedia
        articles with inter-hop cosine < 0.35!) + `12` distractor pages inside live `LivingMindS7Body + FoldCoreArchive`.
      - Speaks Sentence 1 (from Hop 1 cue only), performs a full **Mid-Paragraph `R3` Zero-Pickle Reboot**
        (serializing BOTH `body.to_bytes()` AND `archive.export_portable_vault(I_64)`, destroying originals,
        and restoring into fresh instances), verifies `max_state_diff == 0.0` AND exact string identity of
        Sentences 2 & 3!
      - Feeds spoken Sentence 1 back through `EAR` -> wakes Hop 2 -> speaks Sentence 2 -> feeds Sentence 2
        back through `EAR` -> wakes Hop 3 -> speaks Sentence 3!
      - Compares `ClosedLoop_SelfFed_3Hop` vs `OpenLoop_Static_Cue` (`FMS-4`) and `Scrambled_Ear_Feedback_Null` (`D8`).
    """
    rng = _make_rng(seed, 4, 1)
    voice = LivingMindVoice(atlas, vcfg)
    D = int(cfg.dim)
    I_D = np.eye(D, dtype=np.float64)

    # Precompute article descriptors (stored first half sliced into distinct real chunks vs strictly unseen second half!)
    p_sz4 = int(cfg.fms4_page_size)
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
        arts_info.append({
            "art_idx": idx,
            "cue": cue,
            "cue_vec": atlas.ear_encode_tokens(cue),
            "stored_vec": atlas.ear_encode_tokens(stored),
            "unseen_vec": atlas.ear_encode_tokens(unseen),
            "chunk_vecs": chunks_v,
            "source_6g": Exact6GramTable([atlas.encode_tokens_to_ids(toks)]),
        })
    _require(len(arts_info) >= 24, f"Need >= 24 held-out articles for FMS-4, got {len(arts_info)}")

    # Sample 6 linked 3-hop episodes choosing maximally orthogonal unused articles for each hop!
    order_a = rng.permutation(len(arts_info)).tolist()
    episodes: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    used_idx: set[int] = set()
    for a1 in order_a:
        if len(episodes) >= int(cfg.fms4_n_episodes):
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
    _require(len(episodes) == int(cfg.fms4_n_episodes), f"Only built {len(episodes)} 3-hop episodes")

    distractor_pool = [arts_info[j] for j in order_a if j not in used_idx]

    cl_scores: list[float] = []
    ol_scores: list[float] = []
    sc_scores: list[float] = []
    max_r3_body_diff = 0.0
    max_r3_procrustes_res = 0.0
    reboot_exact_strings_all = True
    gallery_fms4: list[dict[str, Any]] = []

    for ep_i, (h1, h2, h3) in enumerate(episodes):
        # Build fresh LivingMindS7Body + FoldCoreArchive storing real-chunk 3-hop Cold transition pages + distractor pages!
        b_cfg = S7BodyConfig(dim=D, n_fast_registers=int(cfg.fms4_m_fast), n_outer_registers=0)
        body = LivingMindS7Body(b_cfg, seed=seed * 13 + ep_i)
        archive = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed * 13 + ep_i))
        adapter = LivingMindArchiveAdapter(body, archive, paging_slots=int(cfg.fms4_paging_slots), page_size=p_sz4)

        # Page 0: Hop 1 -> Hop 2 (8 genuinely distinct real Wikipedia chunks of Art 1 -> Art 2; ZERO cloned keys!)
        # Page 1: Hop 2 -> Hop 3 (8 genuinely distinct real Wikipedia chunks of Art 2 -> Art 3!)
        rng_ing = _make_rng(seed, 4, 10 + ep_i)
        for src_h, dst_h in ((h1, h2), (h2, h3)):
            for ci in range(p_sz4):
                kv = _unit_vec(0.60 * src_h["chunk_vecs"][ci] + 0.40 * src_h["stored_vec"])
                vv = _unit_vec(0.50 * dst_h["chunk_vecs"][ci] + 0.50 * dst_h["stored_vec"])
                adapter.ingest_fact(kv, vv, learn_in_hot_body=False, rng_use=rng_ing)
        # Plus 12 real distractor transition pages so FoldCoreArchive selects cleanly among 14 folded pages!
        n_dist = min(int(cfg.fms4_n_distractor_pages), len(distractor_pool))
        for d_i in range(n_dist):
            d_src = distractor_pool[(ep_i * 3 + d_i) % len(distractor_pool)]
            d_dst = distractor_pool[(ep_i * 3 + d_i + 5) % len(distractor_pool)]
            for ci in range(p_sz4):
                kv = _unit_vec(0.60 * d_src["chunk_vecs"][ci] + 0.40 * d_src["stored_vec"])
                vv = _unit_vec(0.50 * d_dst["chunk_vecs"][ci] + 0.50 * d_dst["stored_vec"])
                adapter.ingest_fact(kv, vv, learn_in_hot_body=False, rng_use=rng_ing)

        # Store initial Hot working-memory episode cue (cue_1 -> Hop 1) and recall via familiarity-gated C0!
        body.present_and_learn(h1["cue_vec"], h1["stored_vec"], commit_broadcast=0.0, rng_use=rng_ing)
        rec1 = body.query_recall(h1["cue_vec"], require_in_use=True, familiarity_gate=True, rng_use=_make_rng(seed, 4, 100 + ep_i))
        y1 = rec1["y_out"]
        phi1 = voice.compute_mind_field(y_out=y1)
        sent1 = voice.compose_sentence(
            h1["cue"], phi1, thought_dir=y1, source_6grams=h1["source_6g"], seed_tiebreak=seed * 53 + ep_i * 10 + 1,
        )

        # ---- Mid-Paragraph R3 Bit-Exact Reboot (serialize BOTH Body & Archive, destroy, restore!) ----
        raw_body = body.to_bytes()
        v_hdr, raw_vault = archive.export_portable_vault(I_D)
        if float(v_hdr.procrustes_residual) > max_r3_procrustes_res:
            max_r3_procrustes_res = float(v_hdr.procrustes_residual)

        body_rb = LivingMindS7Body.from_bytes(raw_body)
        d_b = body.max_abs_state_diff(body_rb)
        if d_b > max_r3_body_diff:
            max_r3_body_diff = d_b
        archive_rb = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital", seed=seed * 13 + ep_i))
        imp_hdr = archive_rb.import_portable_vault(raw_vault, I_D)
        if float(imp_hdr.procrustes_residual) > max_r3_procrustes_res:
            max_r3_procrustes_res = float(imp_hdr.procrustes_residual)
        adapter_rb = LivingMindArchiveAdapter(body_rb, archive_rb, paging_slots=int(cfg.fms4_paging_slots), page_size=p_sz4)

        # Helper executing Hops 2 & 3 purely via MOUTH -> EAR -> BODY/ARCHIVE -> MOUTH!
        def _continue_hops_2_3(ad_use: LivingMindArchiveAdapter) -> tuple[list[str], list[str]]:
            # Feed ONLY the spoken words of Sentence 1 back through EAR!
            z_s1 = atlas.ear_encode_tokens(sent1)
            rec2 = ad_use.query_two_tier_recall(z_s1, top_k_pages=1, check_hot_first=False, rng_use=_make_rng(seed, 4, 200 + ep_i))
            y2 = rec2["y_out"]
            phi2 = voice.compute_mind_field(y_out=y2)
            s2 = voice.compose_sentence(
                [], phi2, thought_dir=y2, source_6grams=h2["source_6g"], seed_tiebreak=seed * 53 + ep_i * 10 + 2,
            )
            # Feed ONLY the spoken words of Sentence 2 back through EAR!
            z_s2 = atlas.ear_encode_tokens(s2)
            rec3 = ad_use.query_two_tier_recall(z_s2, top_k_pages=1, check_hot_first=False, rng_use=_make_rng(seed, 4, 300 + ep_i))
            y3 = rec3["y_out"]
            phi3 = voice.compute_mind_field(y_out=y3)
            s3 = voice.compose_sentence(
                [], phi3, thought_dir=y3, source_6grams=h3["source_6g"], seed_tiebreak=seed * 53 + ep_i * 10 + 3,
            )
            return s2, s3

        sent2_live, sent3_live = _continue_hops_2_3(adapter)
        sent2_rb, sent3_rb = _continue_hops_2_3(adapter_rb)
        if (sent2_live != sent2_rb) or (sent3_live != sent3_rb):
            reboot_exact_strings_all = False

        # Score ClosedLoop_SelfFed_3Hop on Hops 2-3 strictly against UNSEEN continuations!
        c2_cl = audit_generated_prose([sent2_live], atlas, target_vec=h2["unseen_vec"])["grounding_cos"]
        c3_cl = audit_generated_prose([sent3_live], atlas, target_vec=h3["unseen_vec"])["grounding_cos"]
        cl_scores.append(0.5 * (c2_cl + c3_cl))

        # OpenLoop_Static_Cue comparator (never feeds spoken sentences back through EAR; stays on y1!)
        s2_ol = voice.compose_sentence([], phi1, thought_dir=y1, source_6grams=h2["source_6g"], seed_tiebreak=seed * 53 + ep_i * 10 + 2)
        s3_ol = voice.compose_sentence([], phi1, thought_dir=y1, source_6grams=h3["source_6g"], seed_tiebreak=seed * 53 + ep_i * 10 + 3)
        c2_ol = audit_generated_prose([s2_ol], atlas, target_vec=h2["unseen_vec"])["grounding_cos"]
        c3_ol = audit_generated_prose([s3_ol], atlas, target_vec=h3["unseen_vec"])["grounding_cos"]
        ol_scores.append(0.5 * (c2_ol + c3_ol))

        # Scrambled_Ear_Feedback_Null (D8: feeds random unrelated words back through EAR!)
        rng_scr = _make_rng(seed, 4, 400 + ep_i)
        rand_words1 = [atlas.i2w[int(i)] for i in rng_scr.integers(100, min(8000, atlas.V - 1), size=14).tolist()]
        rand_words2 = [atlas.i2w[int(i)] for i in rng_scr.integers(100, min(8000, atlas.V - 1), size=14).tolist()]
        r2_sc = adapter.query_two_tier_recall(atlas.ear_encode_tokens(rand_words1), top_k_pages=1, check_hot_first=False, rng_use=_make_rng(seed, 4, 200 + ep_i))
        s2_sc = voice.compose_sentence([], voice.compute_mind_field(y_out=r2_sc["y_out"]), thought_dir=r2_sc["y_out"], source_6grams=h2["source_6g"], seed_tiebreak=seed * 53 + ep_i * 10 + 2)
        r3_sc = adapter.query_two_tier_recall(atlas.ear_encode_tokens(rand_words2), top_k_pages=1, check_hot_first=False, rng_use=_make_rng(seed, 4, 300 + ep_i))
        s3_sc = voice.compose_sentence([], voice.compute_mind_field(y_out=r3_sc["y_out"]), thought_dir=r3_sc["y_out"], source_6grams=h3["source_6g"], seed_tiebreak=seed * 53 + ep_i * 10 + 3)
        c2_sc = audit_generated_prose([s2_sc], atlas, target_vec=h2["unseen_vec"])["grounding_cos"]
        c3_sc = audit_generated_prose([s3_sc], atlas, target_vec=h3["unseen_vec"])["grounding_cos"]
        sc_scores.append(0.5 * (c2_sc + c3_sc))

        if capture_gallery and ep_i < 2:
            gallery_fms4.append({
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
                "open_loop_sent2": format_english_passage([s2_ol]),
                "open_loop_sent3": format_english_passage([s3_ol]),
                "closed_loop_hops23_cos": round(0.5 * (c2_cl + c3_cl), 4),
                "open_loop_hops23_cos": round(0.5 * (c2_ol + c3_ol), 4),
            })

    return {
        "arms": {
            "closed_loop_3hop": {"hops23_grounding_cos": round(float(np.mean(cl_scores)), 6)},
            "open_loop_static": {"hops23_grounding_cos": round(float(np.mean(ol_scores)), 6)},
            "scrambled_ear_null": {"hops23_grounding_cos": round(float(np.mean(sc_scores)), 6)},
        },
        "r3_mid_paragraph_max_body_diff": float(max_r3_body_diff),
        "r3_mid_paragraph_max_procrustes_res": float(max_r3_procrustes_res),
        "r3_mid_paragraph_exact_string_match_all": bool(reboot_exact_strings_all),
        "gallery_fms4": gallery_fms4,
    }


# ---------------------------------------------------------------------------
# Rung FMS-5: Strictly Causal Held-Out Next-Token Perplexity (WT-2 & PTB)
# ---------------------------------------------------------------------------
def _eval_causal_poe_corpus_chunk(
    docs: Sequence[np.ndarray],
    atlas: TrainLanguageAtlas,
    cfg: D438Config,
    seed: int,
    *,
    stream_tag: int,
) -> dict[str, Any]:
    """
    Strictly causal token-by-token full-vocabulary Boltzmann PoE evaluation across a disjoint
    held-out chunk (ZERO lookahead; exact `sum_v P(v) = 1.0 +/- 1e-11`).
    """
    D = int(cfg.dim)
    stride = int(cfg.fms5_lm_chunk_stride)
    decay = float(cfg.fms5_lm_ctx_decay)
    beta_ctx = float(cfg.fms5_lm_beta_ctx)
    beta_body = float(cfg.fms5_lm_beta_body)
    alpha_eff = atlas.alpha_content * atlas.freq_stability
    Z = atlas.Z_sem
    p_kn1 = atlas.mkn5.p_kn1
    V = atlas.V

    def _run_doc_stream(art: np.ndarray, doc_seed: int, check_norm_step: int = -1) -> tuple[list[float], list[float], list[float], float, LivingMindS7Body]:
        body = LivingMindS7Body(
            S7BodyConfig(
                dim=D,
                n_fast_registers=int(cfg.fms5_m_fast),
                n_outer_registers=0,
                n_steps=int(cfg.fms5_c0_steps),
                gap_steps=int(cfg.fms5_gap_steps),
            ),
            seed=doc_seed,
        )
        archive = FoldCoreArchive(FoldCoreArchiveConfig(dim=D, radar_mode="centered_only", seed=doc_seed))
        adapter = LivingMindArchiveAdapter(body, archive, paging_slots=int(cfg.fms5_paging_slots), page_size=int(cfg.fms5_page_size))
        rng_d = np.random.default_rng(np.random.SeedSequence([int(doc_seed), int(stream_tag), 5]))

        nlls_live: list[float] = []
        nlls_sev: list[float] = []
        nlls_mkn: list[float] = []
        max_nerr = 0.0

        L = int(len(art))
        ctx_sum = np.zeros(D, dtype=np.float64)
        doc_topic_sum = np.zeros(D, dtype=np.float64)
        prev_chunk_vec: np.ndarray | None = None
        exp_phi_live = np.ones(V, dtype=np.float64)
        exp_phi_sev = np.ones(V, dtype=np.float64)
        z_uni_live = 1.0
        z_uni_sev = 1.0

        hist_list = art.tolist()
        for t in range(L):
            if t > 0:
                # Score token `t` STRICTLY using information from `0..t-1`!
                h_start = max(0, t - 4)
                hist = hist_list[h_start:t]
                do_chk = (check_norm_step == t)
                nl_l, nl_m, e1 = atlas.mkn5.sparse_poe_nll_and_norm(hist, hist_list[t], exp_phi_live, z_uni_live, check_full_norm=do_chk)
                nl_s, _, e2 = atlas.mkn5.sparse_poe_nll_and_norm(hist, hist_list[t], exp_phi_sev, z_uni_sev, check_full_norm=do_chk)
                nlls_live.append(nl_l)
                nlls_sev.append(nl_s)
                nlls_mkn.append(nl_m)
                if e1 > max_nerr:
                    max_nerr = e1
                if e2 > max_nerr:
                    max_nerr = e2

            # Causal observation update AFTER scoring token `t`!
            tid = hist_list[t]
            w_t = float(alpha_eff[tid])
            ctx_sum = decay * ctx_sum + w_t * Z[tid]
            doc_topic_sum = 0.985 * doc_topic_sum + w_t * Z[tid]

            # Update causal Boltzmann PoE potentials at every `stride`-token boundary (strictly past tokens `<= t`!)
            if (t + 1) % stride == 0:
                c_vec = _unit_vec(ctx_sum)
                chunk_vec = atlas.ear_encode_ids(hist_list[t + 1 - stride : t + 1])
                doc_vec = _unit_vec(doc_topic_sum)
                # Ingest completed past episodic transition `(prev_chunk -> curr_chunk + long-range doc topic)`
                if prev_chunk_vec is not None and float(np.linalg.norm(chunk_vec)) > 1e-12:
                    v_store = _unit_vec(0.50 * chunk_vec + 0.50 * doc_vec)
                    adapter.ingest_fact(prev_chunk_vec, v_store, learn_in_hot_body=True, rng_use=rng_d)
                prev_chunk_vec = chunk_vec

                # Live C0 zero-argmax recall from LivingMindS7Body + FoldCoreArchive!
                y_out = np.zeros(D, dtype=np.float64)
                if float(np.linalg.norm(c_vec)) > 1e-12 and (body.n_in_use() > 0 or archive.n_retained_pages > 0):
                    rec = adapter.query_two_tier_recall(c_vec, top_k_pages=2, check_hot_first=True, rng_use=rng_d)
                    y_out = rec["y_out"]

                phi_s = alpha_eff * (beta_ctx * (Z @ c_vec))
                phi_l = phi_s + alpha_eff * (beta_body * (Z @ y_out))
                exp_phi_sev = np.exp(np.clip(phi_s, -8.0, 8.0))
                exp_phi_live = np.exp(np.clip(phi_l, -8.0, 8.0))
                z_uni_sev = float(np.dot(p_kn1, exp_phi_sev))
                z_uni_live = float(np.dot(p_kn1, exp_phi_live))

        return nlls_live, nlls_sev, nlls_mkn, max_nerr, body

    tot_live = 0.0
    tot_sev = 0.0
    tot_mkn = 0.0
    n_scored = 0
    max_norm_err = 0.0
    causal_prefix_diff = 0.0
    causal_checked = False

    for d_i, art in enumerate(docs):
        if len(art) < 4:
            continue
        chk_step = 48 if (d_i == 0 and len(art) > 50) else -1
        nl_l, nl_s, nl_m, ne, _ = _run_doc_stream(art, seed * 100 + d_i, check_norm_step=chk_step)
        tot_live += float(np.sum(nl_l))
        tot_sev += float(np.sum(nl_s))
        tot_mkn += float(np.sum(nl_m))
        n_scored += len(nl_l)
        if ne > max_norm_err:
            max_norm_err = ne

        # Strict causal prefix invariance check under +50-token future-tail mutation!
        if (not causal_checked) and len(art) >= 120:
            cut = 64
            mut_len = int(cfg.fms5_future_mut_tokens)
            art_mut = art.copy()
            rng_m = np.random.default_rng(seed * 999 + stream_tag)
            art_mut[cut : cut + mut_len] = rng_m.integers(0, V - 1, size=mut_len, dtype=np.int32)
            nl_a, _, _, _, b_a = _run_doc_stream(art[: cut + mut_len], seed * 1000 + 7)
            nl_b, _, _, _, b_b = _run_doc_stream(art_mut[: cut + mut_len], seed * 1000 + 7)
            nll_diff = float(np.max(np.abs(np.array(nl_a[: cut - 1]) - np.array(nl_b[: cut - 1]))))
            # Also verify body states at exact cut are identical!
            _, _, _, _, b_cut_a = _run_doc_stream(art[:cut], seed * 1000 + 7)
            _, _, _, _, b_cut_b = _run_doc_stream(art_mut[:cut], seed * 1000 + 7)
            st_diff = b_cut_a.max_abs_state_diff(b_cut_b)
            causal_prefix_diff = max(nll_diff, st_diff)
            causal_checked = True

    den = float(max(n_scored, 1))
    mean_live = tot_live / den
    mean_sev = tot_sev / den
    mean_mkn = tot_mkn / den
    return {
        "n_tokens_scored": int(n_scored),
        "nll_live_poe": round(mean_live, 6),
        "nll_severed_poe": round(mean_sev, 6),
        "nll_mkn5": round(mean_mkn, 6),
        "ppl_live_poe": round(math.exp(min(mean_live, 20.0)), 4),
        "ppl_severed_poe": round(math.exp(min(mean_sev, 20.0)), 4),
        "ppl_mkn5": round(math.exp(min(mean_mkn, 20.0)), 4),
        "gain_vs_mkn5": round(mean_mkn - mean_live, 6),
        "gain_vs_severed": round(mean_sev - mean_live, 6),
        "max_prob_norm_err": float(max_norm_err),
        "causal_prefix_invariance_diff": float(causal_prefix_diff),
        "causal_checked": bool(causal_checked),
    }


def eval_fms5_causal_lm(
    seed: int,
    chunk_idx: int,
    cfg: D438Config,
    wt2_atlas: TrainLanguageAtlas,
    ptb_atlas: TrainLanguageAtlas,
    wt2_chunks: list[list[np.ndarray]],
    ptb_chunks: list[list[np.ndarray]],
) -> dict[str, Any]:
    wt2_res = _eval_causal_poe_corpus_chunk(wt2_chunks[chunk_idx], wt2_atlas, cfg, seed, stream_tag=1)
    ptb_res = _eval_causal_poe_corpus_chunk(ptb_chunks[chunk_idx], ptb_atlas, cfg, seed, stream_tag=2)
    return {
        "chunk_idx": int(chunk_idx),
        "wt2": wt2_res,
        "ptb": ptb_res,
    }


# ---------------------------------------------------------------------------
# Rung FMS-6: 10K Lit-Only dom_frac Early-Halting Cure + Per-Sector Stride (`D11`)
# ---------------------------------------------------------------------------
def _eval_dom_frac_scale(
    seed: int,
    M: int,
    N: int,
    corr: float,
    angle_deg: float,
    n_queries: int,
    theta_settle: float,
    D: int = 64,
) -> dict[str, float]:
    rng = _make_rng(seed, 6, M)
    proto = _unit_vec(rng.standard_normal(D))
    c_p = math.sqrt(float(corr))
    s_p = math.sqrt(max(1.0 - float(corr), 0.0))
    X = np.array([_unit_vec(c_p * proto + s_p * _unit_vec(rng.standard_normal(D))) for _ in range(int(N))], dtype=np.float64)

    b_lit = LivingMindS7Body(
        S7BodyConfig(
            dim=D,
            n_fast_registers=int(M),
            n_outer_registers=0,
            adaptive_theta_settle=float(theta_settle),
            all_osc_dom_frac_ablation=False,
        ),
        seed=seed + M,
    )
    for i in range(int(N)):
        b_lit.present_and_learn(X[i], X[i], rng_use=rng)

    b_all = LivingMindS7Body.from_bytes(b_lit.to_bytes())
    b_all.cfg = S7BodyConfig(**{**b_lit.cfg.__dict__, "all_osc_dom_frac_ablation": True})

    th = math.radians(float(angle_deg))
    c_th, s_th = math.cos(th), math.sin(th)
    step_q = max(1, int(N) // int(n_queries))
    q_ids = [int(i * step_q) % int(N) for i in range(int(n_queries))]

    t_lit_l: list[int] = []
    t_all_l: list[int] = []
    ok_lit = 0
    ok_all = 0
    for qi, idx in enumerate(q_ids):
        u = rng.standard_normal(D)
        u = u - float(np.dot(u, X[idx])) * X[idx]
        u = _unit_vec(u)
        q = _unit_vec(c_th * X[idx] + s_th * u)
        r1 = b_lit.query_recall(q, familiarity_gate=True, adaptive_settle=True, rng_use=_make_rng(seed, 6, 10000 + qi))
        r2 = b_all.query_recall(q, familiarity_gate=True, adaptive_settle=True, rng_use=_make_rng(seed, 6, 10000 + qi))
        t_lit_l.append(int(r1["t_stop"]))
        t_all_l.append(int(r2["t_stop"]))
        if int(r1["n_lit"]) == 1 and float(np.dot(r1["y_out"], X[idx])) > 0.90:
            ok_lit += 1
        if int(r2["n_lit"]) == 1 and float(np.dot(r2["y_out"], X[idx])) > 0.90:
            ok_all += 1

    mt_lit = float(np.mean(t_lit_l))
    mt_all = float(np.mean(t_all_l))
    return {
        "M": int(M),
        "h_bar_final": round(float(b_lit.h_bar_state), 6),
        "mean_t_stop_lit_only": round(mt_lit, 4),
        "mean_t_stop_all_osc": round(mt_all, 4),
        "ticks_saved": round(mt_all - mt_lit, 4),
        "speedup_ratio": round(mt_all / max(mt_lit, 1.0), 4),
        "recall_1lit_lit_only": round(float(ok_lit) / float(len(q_ids)), 6),
        "recall_1lit_all_osc": round(float(ok_all) / float(len(q_ids)), 6),
    }


def _eval_d11_per_sector_stride(seed: int, cfg: D438Config) -> dict[str, Any]:
    """
    Secondary Contrast `D11` (`d437 M1` cure):
    Compares `PerSectorStride` (`sector_obs_seen[s_i] % 3 == 0`) vs legacy `GlobalStride_d437Bug`
    (`online_obs_seen % 3 == 0`) on a 3-sector interleaved online chiral `SO(4)^{16}` stream!
    """
    rng = _make_rng(seed, 6, 11)
    D = int(cfg.dim)
    nb = D // 4
    B_L = su2_left_basis_so4()

    # 3 chiral su(2)_L non-Abelian operators across 16 SO(4) fiber blocks
    R_true: dict[int, np.ndarray] = {}
    for oid in (0, 1, 2):
        th = float(rng.uniform(0.95, 1.35))
        R_op = np.zeros((D, D), dtype=np.float64)
        for b in range(nb):
            R_op[4 * b : 4 * b + 4, 4 * b : 4 * b + 4] = expm_skew_so_d(th * B_L[oid])
        R_true[oid] = R_op

    # Build 3-sector arrival stream: sector 0 (clean) interleaved cyclically with sectors 1, 2 (noisy)
    # -> cycle length 3 exposes exact phase-lock starvation under global `% 3`, while per-sector `% 3`
    # steps every sector uniformly!
    n_per = int(cfg.fms6_d11_obs_per_op_sec)
    stream_obs: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    for k in range(n_per):
        for oid in (0, 1, 2):
            for s_i, corrupt in ((0, 0.0), (1, 0.35), (2, 0.70)):
                xp = _unit_vec(rng.standard_normal(D))
                if float(rng.random()) < corrupt:
                    xn = _unit_vec(rng.standard_normal(D))
                else:
                    xn = _add_sphere_noise(R_true[oid] @ xp, float(cfg.fms6_d11_obs_noise), rng)
                stream_obs.append((s_i, oid, xp, xn))

    t_mid_idx = int(round(float(cfg.fms6_d11_mid_frac) * float(len(stream_obs))))

    # Evaluation pairs: 24 distinct depth-4 non-Abelian compositions from the SAME starting probe entity x_probe
    # so unlearned R = I starts cleanly at chance (~1/24 = 0.042) and learns monotonically t_0 < t_mid < t_end!
    x_probe = _unit_vec(rng.standard_normal(D))
    words4 = [
        (a, b, c, d)
        for a in range(3)
        for b in range(3)
        for c in range(3)
        for d in range(3)
        if not (a == b == c == d)
    ][: int(cfg.fms6_d11_n_eval_pairs)]
    eval_Y = np.array(
        [R_true[d] @ (R_true[c] @ (R_true[b] @ (R_true[a] @ x_probe))) for a, b, c, d in words4],
        dtype=np.float64,
    )

    def _eval_comp_acc(wire: MetriplecticGaugeWireS7) -> float:
        hits = 0
        for i, word in enumerate(words4):
            wire.load_entity(x_probe)
            for op in word:
                wire.transport_step(op)
            scores = eval_Y @ wire.z_work
            if int(np.argmax(scores)) == i:
                hits += 1
        return float(hits) / float(len(words4))

    def _run_arm(use_global_ablation: bool) -> dict[str, Any]:
        wire = MetriplecticGaugeWireS7(
            D,
            live_om_a={oid: np.zeros((3, nb, 4, 4), dtype=np.float64) for oid in (0, 1, 2)},
            live_om_order=(0, 1, 2),
            fiber_block_size=4,
            discovered_operator_ids=(0, 1, 2),
            sector_taus=np.array([1.0, 0.0, 0.0], dtype=np.float64),
            snap_fillers_to_identity=True,
        )
        body = LivingMindS7Body(S7BodyConfig(dim=D, n_fast_registers=16, n_outer_registers=0), seed=seed + 11, wire=wire)
        acc_t0 = _eval_comp_acc(wire)
        acc_tmid = 0.0
        steps_s0_tmid = 0
        for idx_o, (s_i, oid, xp, xn) in enumerate(stream_obs):
            body.step_online_gauge_observation(
                s_i,
                oid,
                xp,
                xn,
                eta_sens=float(cfg.fms6_d11_eta_sens),
                eta_m26=float(cfg.fms6_d11_eta_m26),
                update_stride=int(cfg.fms6_d11_update_stride),
                use_global_stride_ablation=use_global_ablation,
            )
            if idx_o + 1 == t_mid_idx:
                acc_tmid = _eval_comp_acc(wire)
                steps_s0_tmid = int(wire.sector_gauge_steps[0])
        acc_tend = _eval_comp_acc(wire)
        steps_s0_tend = int(wire.sector_gauge_steps[0])
        return {
            "acc_t0": round(acc_t0, 6),
            "acc_tmid": round(acc_tmid, 6),
            "acc_tend": round(acc_tend, 6),
            "steps_s0_tmid": int(steps_s0_tmid),
            "steps_s0_tend": int(steps_s0_tend),
            "strictly_monotonic": bool(acc_t0 < acc_tmid < acc_tend),
        }

    res_per = _run_arm(use_global_ablation=False)
    res_glob = _run_arm(use_global_ablation=True)
    return {
        "per_sector_stride": res_per,
        "global_stride_d437_bug": res_glob,
    }


def eval_fms6_10k_and_strides(seed: int, cfg: D438Config, *, run_scale_ladder: bool = False) -> dict[str, Any]:
    scale_10k = _eval_dom_frac_scale(
        seed,
        int(cfg.fms6_m_10k),
        int(cfg.fms6_n_crowded_items),
        float(cfg.fms6_cone_corr),
        float(cfg.fms6_cue_angle_deg),
        int(cfg.fms6_n_queries_10k),
        float(cfg.fms6_adaptive_theta_settle),
        D=int(cfg.dim),
    )
    ladder: dict[str, Any] = {}
    if run_scale_ladder:
        ladder["M_1024"] = _eval_dom_frac_scale(
            seed, int(cfg.fms6_m_small), int(cfg.fms6_n_crowded_items), float(cfg.fms6_cone_corr),
            float(cfg.fms6_cue_angle_deg), int(cfg.fms6_n_queries_10k), float(cfg.fms6_adaptive_theta_settle), D=int(cfg.dim),
        )
        ladder["M_4096"] = _eval_dom_frac_scale(
            seed, int(cfg.fms6_m_mid), int(cfg.fms6_n_crowded_items), float(cfg.fms6_cone_corr),
            float(cfg.fms6_cue_angle_deg), int(cfg.fms6_n_queries_10k), float(cfg.fms6_adaptive_theta_settle), D=int(cfg.dim),
        )
        ladder["M_10240"] = scale_10k
    d11 = _eval_d11_per_sector_stride(seed, cfg)
    return {
        "scale_10k": scale_10k,
        "scale_ladder": ladder if run_scale_ladder else None,
        "d11_stride": d11,
    }


# ---------------------------------------------------------------------------
# Unified Per-Seed Evaluation Entrypoint (`evaluate_single_seed`)
# ---------------------------------------------------------------------------
def evaluate_single_seed(
    seed: int,
    cfg: D438Config | None = None,
    vcfg: VoiceConfig | None = None,
    *,
    run_unit_checks: bool = False,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    is_fresh = _validate_seed(int(seed))
    cfg_use = D438Config() if cfg is None else cfg
    vcfg_use = VoiceConfig() if vcfg is None else vcfg
    chunk_idx = (int(seed) - FRESH_SEEDS[0]) if is_fresh else (int(seed) - DEV_SEEDS[0])
    capture_gallery = (int(seed) in (FRESH_SEEDS[0], FRESH_SEEDS[1], DEV_SEEDS[0]))
    run_ladder = (int(seed) in (FRESH_SEEDS[0], DEV_SEEDS[0]))

    # Strictly enforce include_test = is_fresh (NEVER parses held-out test during dev!)
    wt2_ds = load_wt2_prose_dataset(include_test=is_fresh)
    ptb_ds = load_ptb_prose_dataset(include_test=is_fresh)
    wt2_atlas = get_train_wt2_atlas(vcfg_use)
    ptb_atlas = get_train_ptb_atlas(vcfg_use)

    held_wt2_raw = wt2_ds["test_raw"] if is_fresh else wt2_ds["val_raw"]
    held_wt2_chunks = wt2_ds["test_chunks_20"] if is_fresh else wt2_ds["val_chunks_20"]
    held_ptb_chunks = ptb_ds["test_chunks_20"] if is_fresh else ptb_ds["val_chunks_20"]
    _require(held_wt2_raw is not None and held_wt2_chunks is not None and held_ptb_chunks is not None, "Missing split data")

    fms12 = eval_fms1_fms2_live_mind_speech(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    fms3 = eval_fms3_nonabelian_spoken_reasoning(seed, cfg_use, vcfg_use, wt2_atlas, capture_gallery=capture_gallery)
    fms4 = eval_fms4_closed_loop_3hop_and_reboot(seed, cfg_use, vcfg_use, wt2_atlas, held_wt2_raw, capture_gallery=capture_gallery)
    fms5 = eval_fms5_causal_lm(seed, chunk_idx, cfg_use, wt2_atlas, ptb_atlas, held_wt2_chunks, held_ptb_chunks)
    fms6 = eval_fms6_10k_and_strides(seed, cfg_use, run_scale_ladder=run_ladder)

    a12 = fms12["arms"]
    contrasts: dict[str, float] = {
        "FMS_1_LiveMindFoldCoreVoice_vs_SeveredBodyNull_HeldOutGroundingCos": round(
            a12["full_livemind"]["grounding_cos"] - a12["severed_null"]["grounding_cos"], 6
        ),
        "FMS_2_LiveMindFoldCoreVoice_vs_PureMKN5NoMind_HeldOutGroundingCos": round(
            a12["full_livemind"]["grounding_cos"] - a12["pure_mkn5_nomind"]["grounding_cos"], 6
        ),
        "FMS_3_NonAbelianSO64MindVoice_vs_AbelianSO2MindVoice_JointSpokenAcc": round(
            fms3["arms"]["full_nonabelian"]["joint_spoken_acc"] - fms3["arms"]["abelian_so2"]["joint_spoken_acc"], 6
        ),
        "FMS_4_ClosedLoopSelfFed3Hop_vs_OpenLoopStaticCue_Hops23GroundingCos": round(
            fms4["arms"]["closed_loop_3hop"]["hops23_grounding_cos"] - fms4["arms"]["open_loop_static"]["hops23_grounding_cos"], 6
        ),
        "FMS_5_CausalLiveMindPoE_vs_PureMKN5_WT2HeldOutNLLGain": round(float(fms5["wt2"]["gain_vs_mkn5"]), 6),
        "FMS_6_10KScale_LitOnlyDomFrac_vs_AllOscDomFrac_EarlyHaltingTicksSaved": round(float(fms6["scale_10k"]["ticks_saved"]), 6),
    }

    secondary_contrasts: dict[str, float] = {
        "D1_FMS1_LiveMindVoice_vs_WrongMemorySwap_HeldOutGroundingCos": round(
            a12["full_livemind"]["grounding_cos"] - a12["wrong_memory_swap"]["grounding_cos"], 6
        ),
        "D2_FMS1_LiveMindFoldCore_vs_HotOnlyNoArchive5x33Overflow_HeldOutGroundingCos": round(
            a12["full_livemind"]["grounding_cos"] - a12["hot_only_no_archive"]["grounding_cos"], 6
        ),
        "D3_FMS1_CounterfactualMemoryEdit_AtoB_vs_UneditedControl_CausalFlip": round(
            float(fms12["d3_edit_causal_flip"]) - float(fms12["d3_unedited_control_flip"]), 6
        ),
        "D4_FMS2_LiveMindVoice_vs_NoClauseChargeAblation_CleanClauseRate": round(
            a12["full_livemind"]["clean_grammatical_clause_rate"] - a12["no_clause_charge"]["clean_grammatical_clause_rate"], 6
        ),
        "D5_FMS2_LiveMindVoice_vs_NoPauliAblation_AntiLoopNoveltyScore": round(
            a12["full_livemind"]["anti_loop_novelty_score"] - a12["no_pauli"]["anti_loop_novelty_score"], 6
        ),
        "D6_FMS3_NonAbelianMindVoice_vs_OrderShuffledNull_JointSpokenAcc": round(
            fms3["arms"]["full_nonabelian"]["joint_spoken_acc"] - fms3["arms"]["order_shuffled"]["joint_spoken_acc"], 6
        ),
        "D7_FMS3_NonAbelianMindVoice_vs_SeveredWireNull_JointSpokenAcc": round(
            fms3["arms"]["full_nonabelian"]["joint_spoken_acc"] - fms3["arms"]["severed_wire"]["joint_spoken_acc"], 6
        ),
        "D8_FMS4_ClosedLoopSelfFed3Hop_vs_ScrambledEarFeedbackNull_Hops23GroundingCos": round(
            fms4["arms"]["closed_loop_3hop"]["hops23_grounding_cos"] - fms4["arms"]["scrambled_ear_null"]["hops23_grounding_cos"], 6
        ),
        "D9_FMS5_CausalLiveMindPoE_vs_SeveredBodyPoE_WT2HeldOutNLLGain": round(float(fms5["wt2"]["gain_vs_severed"]), 6),
        "D10_FMS5_CausalLiveMindPoE_vs_PureMKN5_PTB4thLookHeldOutNLLGain": round(float(fms5["ptb"]["gain_vs_mkn5"]), 6),
        "D11_FMS6_PerSectorStride_vs_GlobalStrideD437Bug_TMidCompAcc": round(
            float(fms6["d11_stride"]["per_sector_stride"]["acc_tmid"]) - float(fms6["d11_stride"]["global_stride_d437_bug"]["acc_tmid"]), 6
        ),
        "D12_FMS6_PassiveGoCSpeechTrajectory_vs_TimeShuffledNull_GeometricCoherence": round(
            float(fms12["d12_goc_live_adj_cos"]) - float(fms12["d12_goc_shuf_adj_cos"]), 6
        ),
    }

    invariants: dict[str, Any] = {
        "fms1_verbatim_6gram_train": float(a12["full_livemind"]["verbatim_6gram_train"]),
        "fms1_verbatim_6gram_source": float(a12["full_livemind"]["verbatim_6gram_source"]),
        "fms1_rep4_rate": float(a12["full_livemind"]["rep_4_rate"]),
        "fms1_clean_clause_rate": float(a12["full_livemind"]["clean_grammatical_clause_rate"]),
        "fms1_archive_outer_drift": float(fms12["archive_max_outer_drift"]),
        "fms1_archive_cold_pr": float(fms12["archive_cold_index_pr"]),
        "fms1_archive_page_top2_hit": float(fms12["archive_page_top2_hit_rate"]),
        "fms3_nonabelian_comm_fro": float(fms3["nonabelian_commutator_fro"]),
        "fms3_abelian_comm_fro": float(fms3["abelian_commutator_fro"]),
        "fms3_outer_filler_drift": float(fms3["max_outer_filler_drift"]),
        "fms3_noether_norm_err": float(fms3["max_noether_norm_err"]),
        "fms4_r3_body_diff": float(fms4["r3_mid_paragraph_max_body_diff"]),
        "fms4_r3_procrustes_res": float(fms4["r3_mid_paragraph_max_procrustes_res"]),
        "fms4_r3_exact_strings": bool(fms4["r3_mid_paragraph_exact_string_match_all"]),
        "fms5_wt2_norm_err": float(fms5["wt2"]["max_prob_norm_err"]),
        "fms5_ptb_norm_err": float(fms5["ptb"]["max_prob_norm_err"]),
        "fms5_wt2_causal_diff": float(fms5["wt2"]["causal_prefix_invariance_diff"]),
        "fms5_ptb_causal_diff": float(fms5["ptb"]["causal_prefix_invariance_diff"]),
        "fms6_10k_1lit_recall_lit_only": float(fms6["scale_10k"]["recall_1lit_lit_only"]),
        "fms6_d11_per_sector_monotonic": bool(fms6["d11_stride"]["per_sector_stride"]["strictly_monotonic"]),
        "fms6_d12_goc_tap_byte_exact": bool(fms12["d12_goc_tap_byte_exact"]),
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
        "body_unit_invariants": verify_all_stage_s7_body_invariants() if run_unit_checks else None,
        "FMS_1_2_LiveMindSpeech": fms12,
        "FMS_3_NonAbelianSpokenReasoning": fms3,
        "FMS_4_ClosedLoop3HopAndReboot": fms4,
        "FMS_5_CausalPerplexity": fms5,
        "FMS_6_10KAndStrides": fms6,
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

    rng_b = np.random.default_rng(20261208)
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
    "D438Config",
    "DEV_SEEDS",
    "FMS3_DOMAIN_SPECS",
    "FRESH_SEEDS",
    "PRIMARY_CONTRASTS",
    "SECONDARY_CONTRASTS",
    "benjamini_hochberg_directional",
    "dp_wilcoxon_unit_check",
    "evaluate_single_seed",
    "get_train_ptb_atlas",
    "get_train_wt2_atlas",
    "holm_bonferroni",
    "summarize_paired_diffs",
]

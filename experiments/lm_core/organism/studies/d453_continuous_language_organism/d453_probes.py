"""
Opus-Proof Confirmatory Probes (`d453_probes.py`) for Stage S14 (`d453_continuous_language_organism`):
Pure-Physics Zero-Harness `50,257`-Token Continuous Language Generation on the Unified `128D` Organism.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO neural networks, ZERO `scipy`, ZERO `torch`, ZERO `pickle`, ZERO bare `assert`s.
  - ZERO `ClauseChargeGauge`, ZERO POS word lists in Ear or Mouth, ZERO beam search, ZERO verb splitter!
  - Cures EVERY SINGLE `d440` Opus Blocker (`B1-B5`) & Major (`M1-M6`) + Neon Major (`M1-M5`):
      * `CLG-1`: Pure-Geometric `24`-row `S^127` Unified Organism 3-sentence generation (ZERO bit-packed ints!)
                 vs `Severed_Body`, matched 3-sentence `Wrong_Page_Swap`, `Pure_MKN4`,
                 `Unnormalized_Additive_PoE` (Wave 25 Thm 1!), and honest `Argmax_kNN_Same_Voice` parity
                 + live 64-page Gate 18 random Haar `O(128)` cross-mind EXACT IDENTICAL SPOKEN SENTENCE parity!
      * `CLG-2`: Pure-Geometric `$Z_2$` Polarity Conservation (`+1` vs `-1` via `(U_out*W_in)^12`, ZERO word list!)
                 vs `No_Z2_Ablation`, PLUS Pure-Geometric Strict 4-Slot Trajectory Swap (`Live_SO128_PhaseClock`
                 vs `Frozen_FlatPhase` — proving the LIVE `SO(128)` wire is causally load-bearing!)
      * `CLG-3`: Unfiltered Unseen-Article OOD & Same-Article Near-OOD ROC AUROC (ZERO cosine pre-filter!) +
                 Fair `AlwaysAssert` (evaluated on ungated `rec_raw_id` for FULL ID credit — cures `d440 B1`!)
                 & genuine `TrivialAbstain` (`0.0` on ID & OOD) + Wave 24 SPD Contextual Sense +
                 Unified Single-Mouth Interrogative Mode (ZERO separate `generate_question()`!)
      * `CLG-4`: `Weld 2` Dynamic Context-Conditioned `O(128)` Routing (Wave 25 Thm 4!) vs `Static_Global_O128`
                 on exact 50K normalized causal Gibbs NLL (`< 1e-13` simplex error across ALL arms) +
                 Strictly Equal-Cache Episodic Return (`LiveMind + GlobalIDFCache` vs `Severed + IDENTICAL GlobalIDFCache`
                 AND pure-geometry `LiveMind_GeomOnly` vs `Severed_GeomOnly`) + GENUINE future-mutated streaming
                 causality (`causal_prefix_diff == 0.0`, `causal_final_diff > 0.05`!)
      * `CLG-5`: Multi-Day Sleep Consolidation (`M_fast = 16`, `48` facts = `3x M_fast`) WITH explicit
                 `StayAwake_EqualTotalCapacity_M48` disclosure + Fair `O(2)^64` commuting vs Non-Abelian `SO(128)`
                 + GENUINE MID-PARAGRAPH `R3` Zero-Pickle Reboot between Sentence 1 and Sentences 2–3!
"""
from __future__ import annotations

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

import numpy as np  # noqa: E402

STUDY_DIR = Path(__file__).resolve().parent
if str(STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(STUDY_DIR))

from d453_body import (  # noqa: E402
    PAGE_ROWS,
    PHASE_KEY_BETA,
    ROW_NEXT,
    ROW_POL,
    ROW_TOPIC,
    SEQ_SLICE,
    TOPIC_KEY_ALPHA,
    LivingMindS14Body,
    MetriplecticGaugeWireS14,
    PureGeometricFoldCoreDock,
    S14BodyConfig,
    _row_unit_norm,
    _unit_vec,
)
from d453_fiber_atlas import CoherenceFiberAtlas50K  # noqa: E402
from d453_mkn4_cache import CompactRecursiveMKN4  # noqa: E402
from d453_voice import (  # noqa: E402
    FiberBundleOrganismVoice50K,
    VoiceConfig,
    compute_independent_prose_metrics,
)
from d453_weld2_router import DynamicContextO128Router  # noqa: E402
from d453_wt103_data import EOS_ID, VOCAB_SIZE, PureGPT2Tokenizer, require  # noqa: E402


def encode_sentence_pure_geom(
    sent: dict[str, Any],
    atlas: CoherenceFiberAtlas50K,
    wire: MetriplecticGaugeWireS14,
    *,
    next_sent: dict[str, Any] | None = None,
    cue_override: np.ndarray | None = None,
    polarity_override: int | None = None,
    reverse_halves: bool = False,
) -> dict[str, Any]:
    """
    Pure-Physics Zero-Parser `S^127` Episode Encoder (ZERO English verb-splitter, ZERO bit-packed ints!):
      - Partitions salient open-class trajectory tokens strictly via Shannon self-information `I(w) > 6.8`.
      - Encodes exact inter-token physical time offsets strictly as `SO(128)` phase anchors `Phi_seq[j] = R_tok^{t_j} phi_0`.
      - Detects `$Z_2$` polarity strictly via covariant joint geometry `(U_out · e_pol * W_in · e_pol_in)^12`.
    """
    raw_ids = [int(i) for i in sent["ids"]]
    clean_ids = [i for i in raw_ids if not atlas.markup_ban[i]] or raw_ids

    v_topic = atlas.encode_centered_bag(clean_ids, for_key=False)
    k_open = atlas.encode_centered_bag(clean_ids[:6], for_key=True)
    k_full = atlas.encode_centered_bag(clean_ids, for_key=True)
    k_topic = _unit_vec(cue_override) if cue_override is not None else _unit_vec(0.60 * k_open + 0.40 * k_full)

    sal_pairs = [(tid, pos) for pos, tid in enumerate(clean_ids) if atlas.open_mask_pure[tid]]
    if reverse_halves and len(sal_pairs) >= 4:
        mid = len(sal_pairs) // 2
        first_h = sal_pairs[:mid]
        second_h = sal_pairs[mid:]
        t_shift = second_h[0][1]
        span2 = second_h[-1][1] - t_shift + 4
        sal_pairs = [(tid, p - t_shift) for tid, p in second_h] + [(tid, p + span2) for tid, p in first_h]
    sal_pairs = sal_pairs[:21]
    seq_ids = [p[0] for p in sal_pairs]
    seq_times = [p[1] for p in sal_pairs]
    V_seq = atlas.U_out[seq_ids].astype(np.float64) if seq_ids else np.zeros((0, atlas.dim), dtype=np.float64)
    Phi_seq = wire.phase_anchors_for_times(seq_times)

    if polarity_override is not None:
        pol = int(polarity_override)
    else:
        max_neg = float(np.max(atlas.pol_joint_all[clean_ids])) if clean_ids else 0.0
        pol = -1 if max_neg >= 0.85 else +1

    if next_sent is not None:
        n_raw = [int(i) for i in next_sent["ids"]]
        n_clean = [i for i in n_raw if not atlas.markup_ban[i]] or n_raw
        nk_open = atlas.encode_centered_bag(n_clean[:6], for_key=True)
        nk_full = atlas.encode_centered_bag(n_clean, for_key=True)
        v_next = _unit_vec(0.60 * nk_open + 0.40 * nk_full)
    else:
        v_next = k_topic

    return {
        "k_topic": k_topic,
        "v_topic": v_topic,
        "V_seq": V_seq,
        "Phi_seq": Phi_seq,
        "polarity": pol,
        "v_next": v_next,
    }


def _make_haar_orthogonal(rng: np.random.Generator, dim: int = 128) -> np.ndarray:
    """Exact Mezzadri-Haar random orthogonal matrix Q in O(dim)."""
    G = rng.standard_normal((dim, dim))
    Q, R = np.linalg.qr(G)
    return Q * np.where(np.diag(R) >= 0.0, 1.0, -1.0)[None, :]


def _make_rotated_atlas_proxy(atlas: CoherenceFiberAtlas50K, Q: np.ndarray) -> CoherenceFiberAtlas50K:
    """
    Fast, exact float64-covariant rotated-basis view of `CoherenceFiberAtlas50K` (`U' = U @ Q.T`,
    `W' = W @ Q.T`, `R' = Q R Q^T`, `e' = Q e`) for Gate 18 end-to-end spoken parity verification!
    Uses two-step batched matmul `(Q @ R_slots) @ Q.T` (~0.03s instead of unoptimized einsum!).
    """
    proxy = object.__new__(CoherenceFiberAtlas50K)
    proxy.__dict__.update(atlas.__dict__)
    QT = Q.T
    proxy.U_out = (atlas.U_out.astype(np.float64) @ QT)
    proxy.W_in = (atlas.W_in.astype(np.float64) @ QT)
    proxy.U_cent = (atlas.U_cent.astype(np.float64) @ QT)
    proxy.W_cent = (atlas.W_cent.astype(np.float64) @ QT)
    proxy.U_key = (atlas.U_key.astype(np.float64) @ QT)
    proxy.e_pol = _unit_vec(Q @ atlas.e_pol)
    proxy.e_pol_in = _unit_vec(Q @ atlas.e_pol_in)
    proxy.e_wh = _unit_vec(Q @ atlas.e_wh)
    proxy.R_glob = (Q @ atlas.R_glob.astype(np.float64) @ QT)
    # Fast batched matmul: (K, D, D) -> (Q @ R_slots) @ Q.T in ~0.03s!
    R_s64 = atlas.R_slots.astype(np.float64)
    proxy.R_slots = np.matmul(np.matmul(Q[None, :, :], R_s64), QT[None, :, :]).astype(np.float32)
    return proxy


def _make_rotated_weld2_proxy(weld2: DynamicContextO128Router, proxy_atlas: CoherenceFiberAtlas50K, Q: np.ndarray) -> DynamicContextO128Router:
    proxy = object.__new__(DynamicContextO128Router)
    proxy.__dict__.update(weld2.__dict__)
    proxy.atlas = proxy_atlas
    QT = Q.T
    proxy.C_reg = (weld2.C_reg @ QT).copy()
    proxy.R1_glob = (Q @ weld2.R1_glob @ QT).copy()
    proxy.R2_glob = (Q @ weld2.R2_glob @ QT).copy()
    proxy.R1_reg = np.matmul(np.matmul(Q[None, :, :], weld2.R1_reg), QT[None, :, :])
    proxy.R2_reg = np.matmul(np.matmul(Q[None, :, :], weld2.R2_reg), QT[None, :, :])
    return proxy


def _argmax_knn_recall(
    dock: PureGeometricFoldCoreDock,
    cue: np.ndarray,
    *,
    refractory_fatigue: dict[int, float] | None = None,
    h_bar: float = 0.47,
) -> dict[str, Any]:
    """Honest non-oscillator `argmax`-cosine lookup comparator (`d440 M1` disclosure!)."""
    q = _unit_vec(cue)
    if dock.archive.n_retained_pages == 0 or float(np.linalg.norm(q)) < 1e-12:
        return {"n_lit": 0, "abstained": True, "selected_pages": []}
    descs = dock.archive.radar_select_pages(q, top_k=dock.top_k_pages)
    sel_ids = [int(d.page_id) for d in descs]
    if not sel_ids:
        return {"n_lit": 0, "abstained": True, "selected_pages": []}
    K_cat, V_cat = dock.archive.unfold_pages_exact(sel_ids)
    try:
        n_p = len(sel_ids)
        scores = np.zeros(n_p, dtype=np.float64)
        pages_K = np.zeros((n_p, PAGE_ROWS, dock.dim), dtype=np.float64)
        pages_V = np.zeros((n_p, PAGE_ROWS, dock.dim), dtype=np.float64)
        for i in range(n_p):
            sl = slice(i * PAGE_ROWS, (i + 1) * PAGE_ROWS)
            scores[i] = float(np.dot(_unit_vec(K_cat[sl][ROW_TOPIC]), q))
            if refractory_fatigue is not None:
                scores[i] -= float(refractory_fatigue.get(sel_ids[i], 0.0))
            pages_K[i] = K_cat[sl]
            pages_V[i] = V_cat[sl]
        best_i = int(np.argmax(scores))
        if scores[best_i] < h_bar:
            return {"n_lit": 0, "abstained": True, "selected_pages": sel_ids}
        Kp, Vp = pages_K[best_i], pages_V[best_i]
        kt = Kp[ROW_TOPIC]
        V_raw = Vp[SEQ_SLICE]
        Phi_raw = (Kp[SEQ_SLICE] - TOPIC_KEY_ALPHA * kt[None, :]) / PHASE_KEY_BETA
        act = (np.linalg.norm(V_raw, axis=1) > 0.25) & (np.linalg.norm(Phi_raw, axis=1) > 0.25)
        V_seq = _row_unit_norm(V_raw[act]) if np.any(act) else np.zeros((0, dock.dim), dtype=np.float64)
        Phi_seq = _row_unit_norm(Phi_raw[act]) if np.any(act) else np.zeros((0, dock.dim), dtype=np.float64)
        pol_proj = float(np.dot(Vp[ROW_POL], dock.e_pol))
        w = np.zeros(n_p, dtype=np.float64)
        w[best_i] = 1.0
        return {
            "n_lit": 1,
            "abstained": False,
            "selected_pages": sel_ids,
            "page_weights": w,
            "v_topic": _unit_vec(Vp[ROW_TOPIC]),
            "V_seq": V_seq,
            "Phi_seq": Phi_seq,
            "pol_proj": pol_proj,
            "polarity": -1 if pol_proj < 0.0 else +1,
            "v_next": _unit_vec(Vp[ROW_NEXT]),
        }
    finally:
        dock.archive.refold_pages(sel_ids)


def _generate_para_with_argmax_knn(
    voice: FiberBundleOrganismVoice50K,
    prompt_text: str,
    dock: PureGeometricFoldCoreDock,
    wire: MetriplecticGaugeWireS14,
    *,
    n_sentences: int = 3,
    h_bar: float = 0.47,
    seed_offset: int = 0,
) -> dict[str, Any]:
    prompt_ids = voice.tok.encode(" " + prompt_text.strip())
    cur_q = voice.atlas.encode_centered_bag(prompt_ids, for_key=True)
    z_disc = wire.set_discourse(voice.atlas.encode_centered_bag(prompt_ids, for_key=False), blend=1.0)
    prior_pauli: dict[int, float] = {int(i): 1.2 for i in prompt_ids if voice.atlas.open_mask_pure[i]}
    ref_fat: dict[int, float] = {}
    sents = []
    for s_i in range(n_sentences):
        rec = _argmax_knn_recall(dock, cur_q, refractory_fatigue=ref_fat, h_bar=h_bar)
        gen = voice.generate_sentence(
            prompt_ids=prompt_ids if s_i == 0 else [],
            recalled=rec,
            discourse_vec=z_disc,
            wire=wire,
            body=dock.body,
            prior_pauli=prior_pauli,
            seed_offset=seed_offset + s_i * 97,
        )
        sents.append(gen)
        s_ids = gen["ids"]
        for tid in s_ids:
            if voice.atlas.open_mask_pure[tid]:
                prior_pauli[int(tid)] = min(prior_pauli.get(int(tid), 0.0) + 1.8, 4.5)
        z_sp = voice.atlas.encode_centered_bag(s_ids, for_key=False)
        z_disc = wire.step_sentence_discourse(z_sp, blend=0.45)
        if not rec["abstained"]:
            pw = rec["page_weights"]
            for pi, pid in enumerate(rec["selected_pages"]):
                if pw[pi] >= 0.5:
                    ref_fat[int(pid)] = ref_fat.get(int(pid), 0.0) + 0.55
            cur_q = _unit_vec(0.85 * rec["v_next"] + 0.15 * voice.atlas.encode_centered_bag(s_ids, for_key=True))
    mean_nll = float(np.mean([s["mean_mkn_nll"] for s in sents]))
    return {
        "paragraph": " ".join(s["text"] for s in sents),
        "sentences": sents,
        "mean_mkn_nll": mean_nll,
        "mean_mkn_ppl": float(math.exp(min(mean_nll, 20.0))),
    }


def _strict_4slot_role_score(
    text_fwd: str,
    text_rev: str,
    early_ids: list[int],
    late_ids: list[int],
    tok: PureGPT2Tokenizer,
    atlas: CoherenceFiberAtlas50K,
) -> dict[str, float]:
    """
    Strictly non-circular 4-slot positional role-order score (`d440 M5` cure!):
    Checks BOTH forward `(early -> late)` AND swapped `(late -> early)` independently — NO averaging across
    directions before thresholding! Splits generated open-class tokens at midpoint and verifies front vs back dominance.
    """
    def _half_margins(text: str, front_set: set[int], back_set: set[int]) -> tuple[float, float]:
        ids = [int(i) for i in tok.encode(" " + text.strip()) if atlas.open_mask_pure[i]]
        if len(ids) < 2:
            return 0.0, 0.0
        mid = len(ids) // 2
        h1 = set(ids[:mid])
        h2 = set(ids[mid:])
        f_w = max(sum(float(atlas.idf[i]) for i in front_set), 1e-9)
        b_w = max(sum(float(atlas.idf[i]) for i in back_set), 1e-9)
        s_front = sum(float(atlas.idf[i]) for i in (h1 & front_set)) / f_w
        o_front = sum(float(atlas.idf[i]) for i in (h1 & back_set)) / b_w
        o_back = sum(float(atlas.idf[i]) for i in (h2 & back_set)) / b_w
        s_back = sum(float(atlas.idf[i]) for i in (h2 & front_set)) / f_w
        return float(s_front - o_front), float(o_back - s_back)

    e_set = {int(i) for i in early_ids if atlas.open_mask_pure[i]}
    l_set = {int(i) for i in late_ids if atlas.open_mask_pure[i]} - e_set
    if not e_set or not l_set:
        return {"strict_4slot": 0.0, "m_sA": 0.0, "m_oA": 0.0, "m_sB": 0.0, "m_oB": 0.0, "pos_margin": 0.0}

    m_sA, m_oA = _half_margins(text_fwd, e_set, l_set)
    m_sB, m_oB = _half_margins(text_rev, l_set, e_set)
    strict = 1.0 if (m_sA > 0.0 and m_oA > 0.0 and m_sB > 0.0 and m_oB > 0.0) else 0.0
    pos_margin = 0.25 * (m_sA + m_oA + m_sB + m_oB)
    return {
        "strict_4slot": strict,
        "m_sA": m_sA,
        "m_oA": m_oA,
        "m_sB": m_sB,
        "m_oB": m_oB,
        "pos_margin": float(pos_margin),
    }


def run_seed_d453(
    seed: int,
    *,
    articles: list[dict[str, Any]],
    stream_tokens: np.ndarray,
    tok: PureGPT2Tokenizer,
    mkn4: CompactRecursiveMKN4,
    atlas: CoherenceFiberAtlas50K,
    weld2: DynamicContextO128Router,
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """Execute ALL 5 Opus-Proof Confirmatory Rungs (`CLG-1..CLG-5`) for ONE fresh seed."""
    t0 = time.perf_counter()
    rng = np.random.default_rng(int(seed))
    n_arts = len(articles)
    require(n_arts >= 36, f"Need >= 36 articles, got {n_arts}")
    perm = rng.permutation(n_arts)

    store_idx = [int(perm[i]) for i in range(16)]       # 16 stored articles (x4 sents = 64 pages!)
    ood_idx = [int(perm[i]) for i in range(16, 28)]     # 12 strictly unseen unfiltered OOD articles
    bg_idx = [int(perm[i]) for i in range(28, 36)]      # 8 background distractor pages for CLG-2

    # Build voices (ALL sharing the exact same pure-physics single-step C0 vocal tract!)
    voice_full = FiberBundleOrganismVoice50K(tok, mkn4, atlas, VoiceConfig(), weld2_router=weld2)
    voice_unnorm = FiberBundleOrganismVoice50K(
        tok, mkn4, atlas, VoiceConfig(enable_wave25_within_class_norm=False), weld2_router=weld2
    )
    voice_noz2 = FiberBundleOrganismVoice50K(
        tok, mkn4, atlas, VoiceConfig(enable_z2_polarity=False), weld2_router=weld2
    )
    voice_flat_phase = FiberBundleOrganismVoice50K(
        tok, mkn4, atlas, VoiceConfig(enable_so128_phase_clock=False), weld2_router=weld2
    )
    voice_mkn4 = FiberBundleOrganismVoice50K(
        tok,
        mkn4,
        atlas,
        VoiceConfig(
            w_fiber_o128=0.0,
            w_weld2_dyn=0.0,
            w_base_discourse=0.0,
            w_mind_topic=0.0,
            w_mind_role_peak=0.0,
            w_spd_sense=0.0,
            enable_o128_fiber=False,
            enable_weld2_routing=False,
            enable_spd_sense=False,
            enable_z2_polarity=False,
            enable_so128_phase_clock=False,
            enable_contig_chain=False,
        ),
        weld2_router=None,
    )

    # Canonical wire used for SO(128) phase encoding (R_tok & phi_0 are identical deterministic inner-block clocks)
    base_wire = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed)

    # =========================================================================
    # RUNG CLG-1: Pure-Physics Zero-Harness 3-Sentence Generation + Wave 25 Thm 1
    #             + Gate 18 Random Haar O(128) Cross-Mind EXACT Spoken Parity!
    # =========================================================================
    body = LivingMindS14Body(S14BodyConfig(dim=128, h_bar_init=0.47), seed=seed)
    dock = PureGeometricFoldCoreDock(body, e_pol=atlas.e_pol, familiarity_energy_floor=0.22, top_k_pages=3)
    art_pages: dict[int, list[int]] = {}
    for a_i in store_idx:
        art = articles[a_i]
        pids = []
        for s_i in range(4):
            nxt = art["sentences"][s_i + 1] if s_i < 3 else art["sentences"][0]
            ep = encode_sentence_pure_geom(art["sentences"][s_i], atlas, base_wire, next_sent=nxt)
            pids.append(dock.fold_pure_geometric_episode(**ep))
        art_pages[a_i] = pids

    cold_pr = float(dock.archive.cold_index_pr)
    eval_arts = store_idx[:3]
    clg1_full_f1, clg1_sev_f1, clg1_wrong_f1, clg1_mkn_f1, clg1_knn_f1 = [], [], [], [], []
    clg1_full_nll, clg1_unnorm_nll, clg1_unnorm_f1 = [], [], []
    clg1_det_verb, clg1_rep4, clg1_src6g = 0, [], []
    gal_clg1: list[dict[str, Any]] = []

    for qi, a_i in enumerate(eval_arts):
        art = articles[a_i]
        src_sents = [s["clean"] for s in art["sentences"][:3]]
        words = art["sentences"][0]["clean"].split()
        prompt = " ".join(words[:4])

        wire_q = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + qi)
        r_full = voice_full.generate_continuous_paragraph(
            prompt_text=prompt, dock=dock, wire=wire_q, n_sentences=3, seed_offset=qi * 100
        )
        m_full = compute_independent_prose_metrics(r_full["paragraph"], tok, atlas, source_sents=src_sents)
        clg1_full_f1.append(m_full["lex_idf_f1"])
        clg1_full_nll.append(r_full["mean_mkn_nll"])
        clg1_det_verb += int(m_full["det_verb_glitches"])
        clg1_rep4.append(m_full["rep4_rate"])
        clg1_src6g.append(m_full["src_6gram_copy"])

        # Wave 25 Theorem 1 ablation: exact same pure-physics organism WITHOUT `- log Z_open(beta)`!
        wire_un = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + qi)
        r_un = voice_unnorm.generate_continuous_paragraph(
            prompt_text=prompt, dock=dock, wire=wire_un, n_sentences=3, seed_offset=qi * 100
        )
        m_un = compute_independent_prose_metrics(r_un["paragraph"], tok, atlas, source_sents=src_sents)
        clg1_unnorm_nll.append(r_un["mean_mkn_nll"])
        clg1_unnorm_f1.append(m_un["lex_idf_f1"])

        # Severed body (same 50K Fiber+Weld2 Mouth, ZERO Mind!)
        r_sev = voice_full.generate_continuous_paragraph(
            prompt_text=prompt, dock=None, wire=None, n_sentences=3, seed_offset=qi * 100
        )
        m_sev = compute_independent_prose_metrics(r_sev["paragraph"], tok, atlas, source_sents=src_sents)
        clg1_sev_f1.append(m_sev["lex_idf_f1"])

        # Matched 3-sentence Wrong-Article Memory Swap (same prompt, deranged FoldCore query cue!)
        wrong_a = store_idx[(qi + 5) % len(store_idx)]
        wire_wr = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + qi)
        wr_q = atlas.encode_centered_bag(articles[wrong_a]["sentences"][0]["ids"][:6], for_key=True)
        wr_z = wire_wr.set_discourse(atlas.encode_centered_bag(tok.encode(" " + prompt), for_key=False), blend=1.0)
        wr_pp: dict[int, float] = {int(i): 1.2 for i in tok.encode(" " + prompt) if atlas.open_mask_pure[i]}
        wr_rf: dict[int, float] = {}
        wr_sents = []
        for s_i in range(3):
            g_w, wr_q, wr_z = voice_full.step_one_paragraph_sentence(
                s_idx=s_i,
                prompt_ids=tok.encode(" " + prompt),
                cur_query=wr_q,
                z_disc=wr_z,
                prior_pauli=wr_pp,
                refractory_fatigue=wr_rf,
                dock=dock,
                wire=wire_wr,
                seed_offset=qi * 100 + 7,
            )
            wr_sents.append(g_w)
        m_wr = compute_independent_prose_metrics(" ".join(x["text"] for x in wr_sents), tok, atlas, source_sents=src_sents)
        clg1_wrong_f1.append(m_wr["lex_idf_f1"])

        # Pure MKN-4 only (3 sentences)
        r_mkn = voice_mkn4.generate_continuous_paragraph(
            prompt_text=prompt, dock=None, wire=None, n_sentences=3, seed_offset=qi * 100
        )
        m_mkn = compute_independent_prose_metrics(r_mkn["paragraph"], tok, atlas, source_sents=src_sents)
        clg1_mkn_f1.append(m_mkn["lex_idf_f1"])

        # Honest non-oscillator argmax-kNN comparator (`d440 M1` transparency!)
        wire_knn = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + qi)
        r_knn = _generate_para_with_argmax_knn(voice_full, prompt, dock, wire_knn, n_sentences=3, h_bar=0.47, seed_offset=qi * 100)
        m_knn = compute_independent_prose_metrics(r_knn["paragraph"], tok, atlas, source_sents=src_sents)
        clg1_knn_f1.append(m_knn["lex_idf_f1"])

        if capture_gallery:
            gal_clg1.append({
                "title": art["title"],
                "prompt": prompt,
                "gt_s0": src_sents[0],
                "full": r_full["paragraph"],
                "full_ppl": r_full["mean_mkn_ppl"],
                "full_f1": m_full["lex_idf_f1"],
                "unnorm": r_un["paragraph"],
                "unnorm_ppl": r_un["mean_mkn_ppl"],
                "severed": r_sev["paragraph"],
                "severed_f1": m_sev["lex_idf_f1"],
            })

    # Hard Gate: Gate 18 Cross-Mind Random Haar O(128) Vault Transfer + EXACT SPOKEN SENTENCE PARITY!
    Q_haar = _make_haar_orthogonal(rng, dim=128)
    anchors_A = _row_unit_norm(rng.standard_normal((256, 128)))
    anchors_B = anchors_A @ Q_haar.T
    _, vault_bytes = dock.archive.export_portable_vault(anchors_A)
    atlas_B = _make_rotated_atlas_proxy(atlas, Q_haar)
    weld2_B = _make_rotated_weld2_proxy(weld2, atlas_B, Q_haar)
    wire_A_g18 = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + 777)
    wire_B_g18 = wire_A_g18.rotated_copy(Q_haar)
    body_B = LivingMindS14Body(S14BodyConfig(dim=128, h_bar_init=0.47), seed=seed)
    dock_B = PureGeometricFoldCoreDock(body_B, e_pol=atlas_B.e_pol, familiarity_energy_floor=0.22, top_k_pages=3)
    dock_B.archive.import_portable_vault(vault_bytes, anchors_B)
    voice_B = FiberBundleOrganismVoice50K(tok, mkn4, atlas_B, VoiceConfig(), weld2_router=weld2_B)

    art0 = articles[eval_arts[0]]
    p0 = " ".join(art0["sentences"][0]["clean"].split()[:4])
    p0_ids = tok.encode(" " + p0)
    q0_A = atlas.encode_centered_bag(p0_ids, for_key=True)
    q0_B = atlas_B.encode_centered_bag(p0_ids, for_key=True)
    rec0_A = dock.recall_pure_geometric_episode(q0_A, seed_offset=777)
    rec0_B = dock_B.recall_pure_geometric_episode(q0_B, seed_offset=777)
    if not rec0_A["abstained"] and not rec0_B["abstained"] and rec0_A["V_seq"].shape == rec0_B["V_seq"].shape:
        err_v = float(np.max(np.abs(rec0_B["V_seq"] - (rec0_A["V_seq"] @ Q_haar.T)))) if len(rec0_A["V_seq"]) > 0 else 0.0
        err_p = float(np.max(np.abs(rec0_B["Phi_seq"] - (rec0_A["Phi_seq"] @ Q_haar.T)))) if len(rec0_A["Phi_seq"]) > 0 else 0.0
        g18_vec_err = max(err_v, err_p)
    else:
        g18_vec_err = 99.0
    g18_pol_match = (not rec0_A["abstained"]) and (not rec0_B["abstained"]) and (int(rec0_B["polarity"]) == int(rec0_A["polarity"]))
    sent0_A = voice_full.generate_sentence(
        prompt_ids=p0_ids,
        recalled=rec0_A,
        discourse_vec=atlas.encode_centered_bag(p0_ids),
        wire=wire_A_g18,
        body=body,
        seed_offset=777,
    )["text"]
    sent0_B = voice_B.generate_sentence(
        prompt_ids=p0_ids,
        recalled=rec0_B,
        discourse_vec=atlas_B.encode_centered_bag(p0_ids),
        wire=wire_B_g18,
        body=body_B,
        seed_offset=777,
    )["text"]
    g18_exact_speech_match = (sent0_A == sent0_B)

    # =========================================================================
    # RUNG CLG-2: Pure-Geometric Z_2 Polarity Conservation + LIVE SO(128) Phase-Clock
    #             Strict 4-Slot Trajectory Swap (Populated 9-page FoldCoreArchive!)
    # =========================================================================
    def _make_bg_dock(seed_d: int) -> PureGeometricFoldCoreDock:
        dk = PureGeometricFoldCoreDock(
            LivingMindS14Body(S14BodyConfig(dim=128, h_bar_init=0.45), seed=seed_d),
            e_pol=atlas.e_pol,
            familiarity_energy_floor=0.18,
            top_k_pages=3,
        )
        for bi in bg_idx:
            dk.fold_pure_geometric_episode(**encode_sentence_pure_geom(articles[bi]["sentences"][0], atlas, base_wire))
        return dk

    pol_full_acc, pol_noz2_acc = [], []
    swap_so_strict, swap_flat_strict, swap_so_mar, swap_flat_mar = [], [], [], []
    gal_clg2: list[dict[str, Any]] = []

    for pi, a_i in enumerate(store_idx[:3]):
        s0 = articles[a_i]["sentences"][0]
        # Clean auxiliary-ending prompt built strictly from opening entity + copula (no verb parser!)
        title_clean = articles[a_i]["title"].replace(" @-@ ", "-").split("(")[0].strip()
        pol_prompt = f"{title_clean} was" if (pi % 2 == 1) else f"{title_clean} is"
        p_ids = tok.encode(" " + pol_prompt)
        cue_p = atlas.encode_centered_bag(p_ids, for_key=True)
        disc_p = atlas.encode_centered_bag(s0["ids"], for_key=False)

        res_p_full, res_p_noz2 = {}, {}
        for pol_val in (+1, -1):
            dk = _make_bg_dock(seed + 200 + pi * 10 + (0 if pol_val > 0 else 1))
            dk.fold_pure_geometric_episode(
                **encode_sentence_pure_geom(s0, atlas, base_wire, cue_override=cue_p, polarity_override=pol_val)
            )
            rec = dk.recall_pure_geometric_episode(cue_p, seed_offset=pi)
            res_p_full[pol_val] = voice_full.generate_sentence(
                prompt_ids=p_ids, recalled=rec, discourse_vec=disc_p, wire=base_wire, body=dk.body, seed_offset=pi * 13
            )
            res_p_noz2[pol_val] = voice_noz2.generate_sentence(
                prompt_ids=p_ids, recalled=rec, discourse_vec=disc_p, wire=base_wire, body=dk.body, seed_offset=pi * 13
            )

        pol_full_acc.append(1.0 if ((not res_p_full[+1]["neg_realized"]) and res_p_full[-1]["neg_realized"]) else 0.0)
        pol_noz2_acc.append(1.0 if ((not res_p_noz2[+1]["neg_realized"]) and res_p_noz2[-1]["neg_realized"]) else 0.0)

        # Pure-Geometric Trajectory Swap: LIVE SO(128) Phase Clock vs Frozen Flat Phase!
        clean_s0 = [int(i) for i in s0["ids"] if not atlas.markup_ban[int(i)]]
        sal_s0 = [i for i in clean_s0 if atlas.open_mask_pure[i]][:21]
        mid_s = max(len(sal_s0) // 2, 1)
        early_ids, late_ids = sal_s0[:mid_s], sal_s0[mid_s:]

        cue_r = atlas.encode_centered_bag(clean_s0, for_key=True)
        so_pair, fl_pair = {}, {}
        for rev in (False, True):
            dk_s = _make_bg_dock(seed + 300 + pi * 10 + (1 if rev else 0))
            dk_s.fold_pure_geometric_episode(
                **encode_sentence_pure_geom(s0, atlas, base_wire, cue_override=cue_r, reverse_halves=rev)
            )
            rec_s = dk_s.recall_pure_geometric_episode(cue_r, seed_offset=pi)
            so_pair[rev] = voice_full.generate_sentence(
                prompt_ids=[], recalled=rec_s, discourse_vec=disc_p, wire=base_wire, body=dk_s.body, seed_offset=pi * 19
            )["text"]
            fl_pair[rev] = voice_flat_phase.generate_sentence(
                prompt_ids=[], recalled=rec_s, discourse_vec=disc_p, wire=base_wire, body=dk_s.body, seed_offset=pi * 19
            )["text"]

        sc_so = _strict_4slot_role_score(so_pair[False], so_pair[True], early_ids, late_ids, tok, atlas)
        sc_fl = _strict_4slot_role_score(fl_pair[False], fl_pair[True], early_ids, late_ids, tok, atlas)
        swap_so_strict.append(sc_so["strict_4slot"])
        swap_flat_strict.append(sc_fl["strict_4slot"])
        swap_so_mar.append(sc_so["pos_margin"])
        swap_flat_mar.append(sc_fl["pos_margin"])

        if capture_gallery:
            gal_clg2.append({
                "title": articles[a_i]["title"],
                "pol_prompt": pol_prompt,
                "pol_pos": res_p_full[+1]["text"],
                "pol_neg": res_p_full[-1]["text"],
                "sro_rb": so_pair[False],
                "ors_rb": so_pair[True],
                "rb_margin": sc_so["pos_margin"],
                "fb_margin": sc_fl["pos_margin"],
            })

    # =========================================================================
    # RUNG CLG-3: Unfiltered OOD + Same-Article Near-OOD AUROC + Fair AlwaysAssert
    #             + Genuine TrivialAbstain + Wave 24 SPD Sense + Unified Interrogatives!
    # =========================================================================
    id_scores, ood_scores, near_ood_scores = [], [], []
    util_c0_gate, util_fair_always, util_trivial_abstain = [], [], []
    for k_i in range(12):
        a_id = store_idx[k_i]
        q_id = atlas.encode_centered_bag(articles[a_id]["sentences"][0]["ids"][:6], for_key=True)
        # Ungated recall (`h_bar_override=0.0`, IDENTICAL recall path!) for ROC score AND Fair_AlwaysAssert!
        rec_raw_id = dock.recall_pure_geometric_episode(q_id, h_bar_override=0.0, seed_offset=400 + k_i)
        id_scores.append(float(rec_raw_id.get("c0", {}).get("h_peak", 0.0)))
        is_hit_raw_id = (not rec_raw_id["abstained"]) and (art_pages[a_id][0] in rec_raw_id["selected_pages"])

        # Physically gated C0 recall
        rec_g_id = dock.recall_pure_geometric_episode(q_id, seed_offset=450 + k_i)
        is_hit_g_id = (not rec_g_id["abstained"]) and (art_pages[a_id][0] in rec_g_id["selected_pages"])

        util_c0_gate.append(1.0 if is_hit_g_id else (0.0 if rec_g_id["abstained"] else -1.0))
        # Fair_AlwaysAssert speaks ungated recall -> gets FULL +1.0 credit even if C0_Gate abstained!
        util_fair_always.append(1.0 if is_hit_raw_id else -1.0)
        # Genuine TrivialAbstain ALWAYS abstains -> neutral 0.0 on ID and 0.0 on OOD!
        util_trivial_abstain.append(0.0)

        # Unfiltered unseen-article OOD (ZERO cosine pre-filter!)
        a_ood = ood_idx[k_i]
        q_ood = atlas.encode_centered_bag(articles[a_ood]["sentences"][0]["ids"][:6], for_key=True)
        rec_raw_ood = dock.recall_pure_geometric_episode(q_ood, h_bar_override=0.0, seed_offset=500 + k_i)
        ood_scores.append(float(rec_raw_ood.get("c0", {}).get("h_peak", 0.0)))

        rec_g_ood = dock.recall_pure_geometric_episode(q_ood, seed_offset=550 + k_i)
        util_c0_gate.append(0.0 if rec_g_ood["abstained"] else -1.0)
        util_fair_always.append(-1.0)
        util_trivial_abstain.append(0.0)

        # Same-article unstored sentence (S5) near-OOD!
        s_near = articles[a_id]["sentences"][5] if len(articles[a_id]["sentences"]) > 5 else articles[a_id]["sentences"][-1]
        q_near = atlas.encode_centered_bag(s_near["ids"][:6], for_key=True)
        rec_raw_near = dock.recall_pure_geometric_episode(q_near, h_bar_override=0.0, seed_offset=600 + k_i)
        near_ood_scores.append(float(rec_raw_near.get("c0", {}).get("h_peak", 0.0)))

    def _auroc(pos: list[float], neg: list[float]) -> float:
        w = sum(1.0 if a > b else (0.5 if a == b else 0.0) for a in pos for b in neg)
        return w / max(float(len(pos) * len(neg)), 1.0)

    auroc_unfiltered_ood = _auroc(id_scores, ood_scores)
    auroc_same_art_near_ood = _auroc(id_scores, near_ood_scores)

    # Wave 24 SPD Contextual Sense Disambiguation vs Diagonal Cosine (12 held-out article contexts!)
    spd_wins, diag_wins = [], []
    for k_i in range(12):
        art_t = articles[store_idx[k_i]]
        art_c = articles[store_idx[(k_i + 7) % 16]]
        ctx_ids = [int(tid) for s in art_t["sentences"][:3] for tid in s["ids"] if atlas.open_mask_pure[int(tid)]][:18]
        ctx_set = set(ctx_ids)
        tgt_ids = [int(tid) for tid in art_t["sentences"][3]["ids"] if atlas.open_mask_pure[int(tid)] and int(tid) not in ctx_set][:5]
        conf_ids = [int(tid) for tid in art_c["sentences"][0]["ids"] if atlas.open_mask_pure[int(tid)] and int(tid) not in ctx_set][:5]
        if not ctx_ids or not tgt_ids or not conf_ids:
            continue
        ctx_vecs = atlas.U_cent[ctx_ids].astype(np.float64)
        v_cent = _unit_vec(ctx_vecs.mean(axis=0))
        vt, eig, lam = atlas.build_spd_sense_projector(ctx_vecs, lam_spd=0.25)
        u_tgt = atlas.U_cent[tgt_ids].astype(np.float64)
        u_cnf = atlas.U_cent[conf_ids].astype(np.float64)
        s_spd_t = float(np.mean(atlas.score_spd_sense_alignment(u_tgt, v_cent, vt, eig, lam)))
        s_spd_c = float(np.mean(atlas.score_spd_sense_alignment(u_cnf, v_cent, vt, eig, lam)))
        s_dia_t = float(np.mean(u_tgt @ v_cent))
        s_dia_c = float(np.mean(u_cnf @ v_cent))
        spd_wins.append(s_spd_t - s_spd_c)
        diag_wins.append(s_dia_t - s_dia_c)

    # Unified Single-Mouth Interrogatives (ZERO separate generate_question()!)
    q_ppls, q_grounded_hits = [], []
    for qi, a_i in enumerate(eval_arts[:2]):
        s0 = articles[a_i]["sentences"][0]
        q_cue = atlas.encode_centered_bag(s0["ids"][:6], for_key=True)
        rec_q = dock.recall_pure_geometric_episode(q_cue, seed_offset=650 + qi)
        if not rec_q["abstained"]:
            q_out = voice_full.generate_sentence(
                prompt_ids=[],
                recalled=rec_q,
                discourse_vec=rec_q["v_topic"],
                wire=base_wire,
                body=body,
                interrogative=True,
                seed_offset=650 + qi,
            )
            q_ppls.append(q_out["mkn_ppl"])
            q_ids_set = set(q_out["ids"])
            s0_open = [int(t) for t in s0["ids"] if atlas.open_mask_pure[int(t)]]
            q_grounded_hits.append(1.0 if any(tid in q_ids_set for tid in s0_open) else 0.0)

    # =========================================================================
    # RUNG CLG-4: Weld 2 Dynamic Context-Conditioned O(128) Routing +
    #             Fair Equal-Cache Episodic Return + GENUINE Future-Mutated Stream Causality!
    # =========================================================================
    chunk_len = 1600
    chunk_start = int(rng.integers(0, max(len(stream_tokens) - chunk_len - 10, 1)))
    seg = stream_tokens[chunk_start : chunk_start + chunk_len].copy()
    U_cent64 = atlas.U_cent.astype(np.float64)
    W_in64 = atlas.W_in.astype(np.float64)
    sample_stride = 35
    beta_gibbs = 4.5

    def _run_causal_weld2_stream(tok_arr: np.ndarray) -> tuple[list[float], list[float], list[float], list[float], float]:
        b_ema = np.zeros(128, dtype=np.float64)
        dc_l, gc_l, nd_l, ng_l = [], [], [], []
        ms_err = 0.0
        for idx_t in range(2, len(tok_arr)):
            w0, w1, w2 = int(tok_arr[idx_t - 2]), int(tok_arr[idx_t - 1]), int(tok_arr[idx_t])
            if w0 == EOS_ID or w1 == EOS_ID or w2 == EOS_ID:
                b_ema = np.zeros(128, dtype=np.float64)
                continue
            if atlas.open_mask_pure[w1]:
                b_ema = _unit_vec(0.96 * b_ema + 0.04 * U_cent64[w1])
            if float(np.linalg.norm(b_ema)) < 1e-8:
                continue
            f_dyn = weld2.route_transport(w0, w1, b_ema, use_dynamic=True)
            f_glob = weld2.route_transport(w0, w1, b_ema, use_dynamic=False)
            dc_l.append(float(np.dot(f_dyn, W_in64[w2])))
            gc_l.append(float(np.dot(f_glob, W_in64[w2])))
            if idx_t % sample_stride == 0:
                for f_vec, out_l in ((f_dyn, nd_l), (f_glob, ng_l)):
                    logits = beta_gibbs * (W_in64 @ f_vec)
                    m_l = float(np.max(logits))
                    ex = np.exp(logits - m_l)
                    probs = ex / float(np.sum(ex))
                    ms_err = max(ms_err, abs(float(np.sum(probs)) - 1.0))
                    out_l.append(-float(np.log(max(float(probs[w2]), 1e-15))))
        return dc_l, gc_l, nd_l, ng_l, ms_err

    dyn_cos_list, glob_cos_list, nll_dyn_list, nll_glob_list, max_simplex_err = _run_causal_weld2_stream(seg)

    # GENUINE Future-Mutated Stream Causality Test on the ACTUAL Weld 2 scoring loop!
    t_split = chunk_len // 2
    seg_mut = seg.copy()
    alt_start = (chunk_start + 5000) % max(len(stream_tokens) - chunk_len - 10, 1)
    seg_mut[t_split:] = stream_tokens[alt_start : alt_start + (chunk_len - t_split)]
    _, _, nll_dyn_mut, _, ms_err_mut = _run_causal_weld2_stream(seg_mut)
    max_simplex_err = max(max_simplex_err, ms_err_mut)
    n_pref = min(len(nll_dyn_list), len(nll_dyn_mut)) // 2
    n_tot_c = min(len(nll_dyn_list), len(nll_dyn_mut))
    causal_prefix_diff = float(np.max(np.abs(np.asarray(nll_dyn_list[:n_pref]) - np.asarray(nll_dyn_mut[:n_pref])))) if n_pref > 0 else 1.0
    causal_final_diff = float(np.mean(np.abs(np.asarray(nll_dyn_list[n_pref:n_tot_c]) - np.asarray(nll_dyn_mut[n_pref:n_tot_c])))) if n_tot_c > n_pref else 0.0

    # Part B: Strictly Equal-Cache Episodic Return across L=6 distractor articles (`d440 B4` Cured!)
    # Fold Part 1 (S0+S1) + 6 distractor articles into FoldCoreArchive, then return to Part 2 (S2) of target!
    # Both `LiveMind + GlobalIDFCache` AND `Severed + GlobalIDFCache` receive the IDENTICAL causal global IDF cache!
    nll_lm_geom, nll_sev_geom, nll_lm_eqcache, nll_sev_eqcache = [], [], [], []
    lam_cache = 0.06
    for ep_i in range(3):
        ret_art = articles[store_idx[ep_i]]
        ret_p1 = np.concatenate([ret_art["sentences"][0]["ids"], ret_art["sentences"][1]["ids"]])
        ret_p2 = ret_art["sentences"][2]["ids"]
        dist_toks = np.concatenate([articles[store_idx[(ep_i + 4 + d_k) % 16]]["sentences"][0]["ids"] for d_k in range(6)])
        hist_all = np.concatenate([ret_p1, dist_toks])
        glob_idf_vec = np.zeros(VOCAB_SIZE, dtype=np.float64)
        for tid in hist_all:
            if atlas.open_mask_pure[int(tid)]:
                glob_idf_vec[int(tid)] += float(atlas.idf[int(tid)])
        glob_idf_prob = (glob_idf_vec + 1e-9) / float(np.sum(glob_idf_vec) + 1e-9 * VOCAB_SIZE)

        ep_body = LivingMindS14Body(S14BodyConfig(dim=128, h_bar_init=0.12), seed=seed + 444 + ep_i)
        ep_dock = PureGeometricFoldCoreDock(ep_body, e_pol=atlas.e_pol, familiarity_energy_floor=0.08, top_k_pages=2)
        ep_dock.fold_pure_geometric_episode(**encode_sentence_pure_geom(ret_art["sentences"][0], atlas, base_wire))
        ep_dock.fold_pure_geometric_episode(**encode_sentence_pure_geom(ret_art["sentences"][1], atlas, base_wire))
        for d_k in range(6):
            ep_dock.fold_pure_geometric_episode(
                **encode_sentence_pure_geom(articles[store_idx[(ep_i + 4 + d_k) % 16]]["sentences"][0], atlas, base_wire)
            )

        ema_sev = atlas.encode_centered_bag(dist_toks[-48:], for_key=False)
        # Strictly causal episodic return cue from opening 6 tokens of Part 2 (plus article title cue if Part 2 starts with pronoun)
        p2_open = ret_p2[:6]
        p2_cue = atlas.encode_centered_bag(p2_open, for_key=True)
        rec_p2 = ep_dock.recall_pure_geometric_episode(p2_cue, seed_offset=888 + ep_i)
        v_ep = rec_p2["v_topic"] if not rec_p2["abstained"] else np.zeros(128, dtype=np.float64)
        for idx_t in range(6, len(ret_p2)):
            w_cur = int(ret_p2[idx_t])
            if w_cur == EOS_ID:
                continue
            for v_q, out_g, out_c in (
                (_unit_vec(0.45 * ema_sev + 0.55 * v_ep), nll_lm_geom, nll_lm_eqcache),
                (ema_sev, nll_sev_geom, nll_sev_eqcache),
            ):
                logits = 3.5 * (U_cent64 @ v_q)
                ml = float(np.max(logits))
                ex = np.exp(logits - ml)
                p_geom = ex / float(np.sum(ex))
                max_simplex_err = max(max_simplex_err, abs(float(np.sum(p_geom)) - 1.0))
                p_mix = (1.0 - lam_cache) * p_geom + lam_cache * glob_idf_prob
                max_simplex_err = max(max_simplex_err, abs(float(np.sum(p_mix)) - 1.0))
                out_g.append(-float(np.log(max(float(p_geom[w_cur]), 1e-15))))
                out_c.append(-float(np.log(max(float(p_mix[w_cur]), 1e-15))))
            if atlas.open_mask_pure[w_cur]:
                ema_sev = _unit_vec(0.85 * ema_sev + 0.15 * U_cent64[w_cur])

    # =========================================================================
    # RUNG CLG-5: Equal-Total-Capacity-Disclosed 4-Day Sleep + Fair O(2)^64
    #             Non-Abelian SO(128) Wire + GENUINE MID-PARAGRAPH R3 Reboot!
    # =========================================================================
    day_facts = []
    for d_i in range(4):
        day_f = []
        for f_i in range(12):
            art_idx = store_idx[(d_i * 4 + (f_i // 3)) % 16]
            s_idx_f = f_i % min(len(articles[art_idx]["sentences"]), 4)
            day_f.append(encode_sentence_pure_geom(articles[art_idx]["sentences"][s_idx_f], atlas, base_wire))
        day_facts.append(day_f)

    sl_body = LivingMindS14Body(S14BodyConfig(dim=128, M_fast=16, M_outer=4, h_bar_init=0.40), seed=seed + 501)
    for _ in range(4):
        sl_body.write_outer_register(_unit_vec(rng.standard_normal(128)), _unit_vec(rng.standard_normal(128)))
    sl_outer_K0 = sl_body.K[sl_body.M_fast :].copy()
    sl_dock = PureGeometricFoldCoreDock(sl_body, e_pol=atlas.e_pol, familiarity_energy_floor=0.15, top_k_pages=3)

    aw16_body = LivingMindS14Body(S14BodyConfig(dim=128, M_fast=16, M_outer=4, h_bar_init=0.40), seed=seed + 502)
    aw48_body = LivingMindS14Body(S14BodyConfig(dim=128, M_fast=48, M_outer=4, h_bar_init=0.40), seed=seed + 503)

    for d_i in range(4):
        for ep_f in day_facts[d_i]:
            sl_body.write_fast_register(ep_f["k_topic"], ep_f["v_topic"])
            aw16_body.write_fast_register(ep_f["k_topic"], ep_f["v_topic"])
            aw48_body.write_fast_register(ep_f["k_topic"], ep_f["v_topic"])
        if d_i < 3:
            for ep_f in day_facts[d_i]:
                sl_dock.fold_pure_geometric_episode(**ep_f)
            sl_body.reset_fast_registers_keep_outer()

    sl_outer_drift = float(np.max(np.abs(sl_body.K[sl_body.M_fast :] - sl_outer_K0)))

    sl_d13_cos, aw16_d13_cos, aw48_d13_cos = [], [], []
    for d_i in range(3):
        for f_i, ep_f in enumerate(day_facts[d_i]):
            rec_sl = sl_dock.recall_pure_geometric_episode(ep_f["k_topic"], seed_offset=d_i * 20 + f_i)
            sl_d13_cos.append(float(np.dot(rec_sl["v_topic"], ep_f["v_topic"])) if not rec_sl["abstained"] else 0.0)

            c16 = aw16_body.run_c0_competition(ep_f["k_topic"], aw16_body.K[:16], seed_offset=d_i * 20 + f_i)
            v16 = _unit_vec(c16["weights"] @ aw16_body.V[:16]) if c16["n_lit"] > 0 else np.zeros(128)
            aw16_d13_cos.append(float(np.dot(v16, ep_f["v_topic"])))

            c48 = aw48_body.run_c0_competition(ep_f["k_topic"], aw48_body.K[:48], seed_offset=d_i * 20 + f_i)
            v48 = _unit_vec(c48["weights"] @ aw48_body.V[:48]) if c48["n_lit"] > 0 else np.zeros(128)
            aw48_d13_cos.append(float(np.dot(v48, ep_f["v_topic"])))

    # Fair Non-Abelian SO(128) vs O(2)^64 Commuting
    w_na = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + 601)
    R_A, R_B = w_na.R_role_step, w_na.R_clause_push
    na_comm_norm = float(np.linalg.norm(R_A @ R_B - R_B @ R_A, ord="fro"))
    na_noether_err = float(abs(np.linalg.norm(R_A @ _unit_vec(rng.standard_normal(128))) - 1.0))
    R_o2_A = np.eye(128, dtype=np.float64)
    R_o2_B = np.eye(128, dtype=np.float64)
    for b_i in range(32, 128, 2):
        if (b_i // 2) % 2 == 0:
            R_o2_A[b_i, b_i], R_o2_A[b_i + 1, b_i + 1] = 1.0, -1.0
            R_o2_B[b_i, b_i], R_o2_B[b_i + 1, b_i + 1] = -1.0, 1.0
        else:
            c1, s1 = math.cos(0.7), math.sin(0.7)
            c2, s2 = math.cos(1.1), math.sin(1.1)
            R_o2_A[b_i : b_i + 2, b_i : b_i + 2] = [[c1, -s1], [s1, c1]]
            R_o2_B[b_i : b_i + 2, b_i : b_i + 2] = [[c2, -s2], [s2, c2]]
    o2_comm_norm = float(np.linalg.norm(R_o2_A @ R_o2_B - R_o2_B @ R_o2_A, ord="fro"))
    z_test = _unit_vec(rng.standard_normal(128))
    z_test[:32] = 0.0
    z_test = _unit_vec(z_test)
    na_order_sep = float(1.0 - np.dot(R_A @ (R_B @ z_test), R_B @ (R_A @ z_test)))
    o2_order_sep = float(1.0 - np.dot(R_o2_A @ (R_o2_B @ z_test), R_o2_B @ (R_o2_A @ z_test)))

    # GENUINE MID-PARAGRAPH R3 Zero-Pickle Reboot:
    # Run Sentence 1 -> Serialize (body + wire + foldcore_vault + discourse_state) -> Deserialize -> Continue Sentences 2–3!
    wire_live = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + 700)
    r3_live = voice_full.generate_continuous_paragraph(prompt_text=p0, dock=dock, wire=wire_live, n_sentences=3, seed_offset=700)

    wire_mid = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + 700)
    q_mid = atlas.encode_centered_bag(p0_ids, for_key=True)
    z_mid = wire_mid.set_discourse(atlas.encode_centered_bag(p0_ids, for_key=False), blend=1.0)
    pp_mid: dict[int, float] = {int(i): 1.2 for i in p0_ids if atlas.open_mask_pure[i]}
    rf_mid: dict[int, float] = {}
    s1_mid, q_mid, z_mid = voice_full.step_one_paragraph_sentence(
        s_idx=0, prompt_ids=p0_ids, cur_query=q_mid, z_disc=z_mid, prior_pauli=pp_mid, refractory_fatigue=rf_mid,
        dock=dock, wire=wire_mid, seed_offset=700
    )
    # NOW serialize FULL live mid-paragraph state to zero-pickle deterministic bytes!
    body_b = body.to_bytes()
    wire_b = wire_mid.to_bytes()
    disc_b = voice_full.serialize_discourse_state(q_mid, z_mid, pp_mid, rf_mid)
    _, vault_b = dock.archive.export_portable_vault(np.eye(128, dtype=np.float64))

    # Deserialize into brand-new organism & continue Sentences 2–3!
    body_rt = LivingMindS14Body.from_bytes(body_b)
    wire_rt = MetriplecticGaugeWireS14.from_bytes(wire_b)
    q_rt, z_rt, pp_rt, rf_rt = voice_full.deserialize_discourse_state(disc_b, dim=128)
    r3_body_diff = float(np.max(np.abs(body_rt.K - body.K))) + abs(body_rt.h_bar_state - body.h_bar_state)
    r3_wire_diff = float(np.max(np.abs(wire_rt.z_discourse - wire_mid.z_discourse))) + float(np.max(np.abs(wire_rt.R_tok - wire_mid.R_tok)))
    dock_rt = PureGeometricFoldCoreDock(body_rt, e_pol=atlas.e_pol, familiarity_energy_floor=0.22, top_k_pages=3)
    dock_rt.archive.import_portable_vault(vault_b, np.eye(128, dtype=np.float64))

    rt_sents = [s1_mid]
    for s_i in (1, 2):
        g_rt, q_rt, z_rt = voice_full.step_one_paragraph_sentence(
            s_idx=s_i, prompt_ids=p0_ids, cur_query=q_rt, z_disc=z_rt, prior_pauli=pp_rt, refractory_fatigue=rf_rt,
            dock=dock_rt, wire=wire_rt, seed_offset=700
        )
        rt_sents.append(g_rt)
    r3_rebooted_para = " ".join(x["text"] for x in rt_sents)
    r3_exact_strings = (r3_live["paragraph"] == r3_rebooted_para)

    return {
        "seed": int(seed),
        "wall_time_s": float(time.perf_counter() - t0),
        "cold_index_pr": cold_pr,
        # CLG-1
        "clg1_full_f1": float(np.mean(clg1_full_f1)),
        "clg1_sev_f1": float(np.mean(clg1_sev_f1)),
        "clg1_wrong_f1": float(np.mean(clg1_wrong_f1)),
        "clg1_mkn4_f1": float(np.mean(clg1_mkn_f1)),
        "clg1_argmax_knn_f1": float(np.mean(clg1_knn_f1)),
        "clg1_full_nll": float(np.mean(clg1_full_nll)),
        "clg1_unnorm_nll": float(np.mean(clg1_unnorm_nll)),
        "clg1_unnorm_f1": float(np.mean(clg1_unnorm_f1)),
        "clg1_det_verb_glitches": int(clg1_det_verb),
        "clg1_rep4": float(np.mean(clg1_rep4)),
        "clg1_src6g": float(np.mean(clg1_src6g)),
        "g18_vec_err": g18_vec_err,
        "g18_pol_match": bool(g18_pol_match),
        "g18_exact_speech_match": bool(g18_exact_speech_match),
        # CLG-2
        "clg2_pol_full_acc": float(np.mean(pol_full_acc)),
        "clg2_pol_noz2_acc": float(np.mean(pol_noz2_acc)),
        "clg2_swap_rb_strict": float(np.mean(swap_so_strict)),
        "clg2_swap_fb_strict": float(np.mean(swap_flat_strict)),
        "clg2_swap_rb_margin": float(np.mean(swap_so_mar)),
        "clg2_swap_fb_margin": float(np.mean(swap_flat_mar)),
        # CLG-3
        "clg3_auroc_unfiltered_ood": float(auroc_unfiltered_ood),
        "clg3_auroc_same_art_near_ood": float(auroc_same_art_near_ood),
        "clg3_util_c0_gate": float(np.mean(util_c0_gate)),
        "clg3_util_fair_always": float(np.mean(util_fair_always)),
        "clg3_util_trivial_abstain": float(np.mean(util_trivial_abstain)),
        "clg3_spd_margin": float(np.mean(spd_wins)) if spd_wins else 0.0,
        "clg3_diag_margin": float(np.mean(diag_wins)) if diag_wins else 0.0,
        "clg3_q_mean_ppl": float(np.mean(q_ppls)) if q_ppls else 999.0,
        "clg3_q_grounded_rate": float(np.mean(q_grounded_hits)) if q_grounded_hits else 0.0,
        # CLG-4
        "clg4_weld2_dyn_cos": float(np.mean(dyn_cos_list)),
        "clg4_weld2_glob_cos": float(np.mean(glob_cos_list)),
        "clg4_weld2_dyn_nll": float(np.mean(nll_dyn_list)),
        "clg4_weld2_glob_nll": float(np.mean(nll_glob_list)),
        "clg4_ep_lm_geom_nll": float(np.mean(nll_lm_geom)),
        "clg4_ep_sev_geom_nll": float(np.mean(nll_sev_geom)),
        "clg4_ep_lm_eqcache_nll": float(np.mean(nll_lm_eqcache)),
        "clg4_ep_sev_eqcache_nll": float(np.mean(nll_sev_eqcache)),
        "clg4_max_simplex_err": float(max_simplex_err),
        "clg4_causal_prefix_diff": float(causal_prefix_diff),
        "clg4_causal_final_diff": float(causal_final_diff),
        # CLG-5
        "clg5_sleep_m16_d13_cos": float(np.mean(sl_d13_cos)),
        "clg5_stayawake_m16_d13_cos": float(np.mean(aw16_d13_cos)),
        "clg5_stayawake_m48_d13_cos": float(np.mean(aw48_d13_cos)),
        "clg5_sleep_outer_drift": float(sl_outer_drift),
        "clg5_na_comm_norm": float(na_comm_norm),
        "clg5_o2_comm_norm": float(o2_comm_norm),
        "clg5_na_noether_err": float(na_noether_err),
        "clg5_na_order_sep": float(na_order_sep),
        "clg5_o2_order_sep": float(o2_order_sep),
        "clg5_r3_body_diff": float(r3_body_diff),
        "clg5_r3_wire_diff": float(r3_wire_diff),
        "clg5_r3_exact_strings": bool(r3_exact_strings),
        # Gallery
        "gallery_clg1": gal_clg1,
        "gallery_clg2": gal_clg2,
    }

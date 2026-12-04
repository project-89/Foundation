"""
Superseding Stage S14-v2 (`d454_continuous_language_organism_v2`) Probes (`d454_probes.py`).

ZERO changes to the pure-physics organism (`d453_body.py`, `d453_voice.py`, `d453_fiber_atlas.py`,
`d453_weld2_router.py`, `d453_mkn4_cache.py`, `d453_wt103_data.py` imported read-only from frozen `d453`).
Fixes ONLY the 3 probe-only bugs uncovered in frozen `d453` (`5/5` Primaries `20/0/0`, `8/8` Secondaries,
`18/22` Gates):
  1. Gate 18 cross-mind O(128) check queries `art0`'s actual stored episode key `k_topic` so both Mind A
     and Mind B actually unfold the stored page on 20/20 seeds (in `d453`, 2 seeds abstained identically
     on a generic 4-word prompt, causing `exact_speech == True` while defaulting `g18_vec_err = 99.0`).
  2. `CLG-4` future-mutated streaming causality aligns strictly by token index `idx_t < t_split` vs
     `idx_t >= t_split` (in `d453`, slicing by `min(len_a, len_b) // 2` spilled past `t_split` when
     `seg_mut` had fewer `EOS_ID` skips after `t_split`).
  3. External `Det -> FiniteVerb/Aux` auditor uses `UNAMBIGUOUS_FINITE_VERBS` (excluding plural-noun
     homographs like `"works"` in `"the works of art"` that caused the 2 false positives in `d453`).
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
D453_DIR = STUDY_DIR.parent / "d453_continuous_language_organism"
for _p in (str(STUDY_DIR), str(D453_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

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
from d453_probes import (  # noqa: E402
    _generate_para_with_argmax_knn,
    _make_haar_orthogonal,
    _make_rotated_atlas_proxy,
    _make_rotated_weld2_proxy,
    _strict_4slot_role_score,
    encode_sentence_pure_geom,
)
from d453_voice import (  # noqa: E402
    FiberBundleOrganismVoice50K,
    VoiceConfig,
    compute_independent_prose_metrics,
)
from d453_weld2_router import DynamicContextO128Router  # noqa: E402
from d453_wt103_data import EOS_ID, VOCAB_SIZE, PureGPT2Tokenizer, require  # noqa: E402

# Strictly unambiguous finite verbs & finite auxiliaries (excludes plural-noun / prenominal-participle
# homographs like "works" in "the works of art", "known" in "the known world", "states" in "the states")!
UNAMBIGUOUS_FINITE_VERBS_LOWER: frozenset[str] = frozenset({
    "is", "are", "was", "were", "has", "have", "had", "did", "does",
    "will", "would", "can", "could", "may", "might", "must", "shall", "should", "cannot",
    "became", "died", "failed", "began", "went", "came", "knew", "saw", "told",
    "fought", "wrote", "took", "gave", "brought", "thought", "spoke", "ran", "sat",
    "stood", "grew", "fell", "held", "kept", "built", "sent", "met", "paid",
    "heard", "felt", "won", "got", "occurred", "existed", "belonged", "consisted",
    "seemed", "appeared", "arrived", "happened", "survived", "remained", "continued",
    "succeeded", "competed", "participated", "graduated", "retired", "resigned", "reigned",
})


def count_unambiguous_det_verb_glitches(text: str, tok: PureGPT2Tokenizer, atlas: CoherenceFiberAtlas50K) -> int:
    """Strictly unambiguous external `Det -> FiniteVerb/Aux` auditor (zero noun/participle homographs)."""
    ids = tok.encode(" " + text.strip())
    cnt = 0
    for i in range(len(ids) - 1):
        if atlas.is_det[ids[i]]:
            nxt_s = tok.id2lower_strip[ids[i + 1]]
            if tok.starts_with_space[ids[i + 1]] and nxt_s in UNAMBIGUOUS_FINITE_VERBS_LOWER:
                cnt += 1
    return cnt


def run_seed_d454(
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

    store_idx = [int(perm[i]) for i in range(16)]
    ood_idx = [int(perm[i]) for i in range(16, 28)]
    bg_idx = [int(perm[i]) for i in range(28, 36)]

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

    base_wire = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed)

    # =========================================================================
    # RUNG CLG-1: Pure-Physics Zero-Harness 3-Sentence Generation + Wave 25 Thm 1
    #             + Gate 18 Random Haar O(128) Cross-Mind EXACT Spoken Parity!
    # =========================================================================
    body = LivingMindS14Body(S14BodyConfig(dim=128, h_bar_init=0.47), seed=seed)
    dock = PureGeometricFoldCoreDock(body, e_pol=atlas.e_pol, familiarity_energy_floor=0.22, top_k_pages=3)
    art_pages: dict[int, list[int]] = {}
    art_s0_keys: dict[int, np.ndarray] = {}
    for a_i in store_idx:
        art = articles[a_i]
        pids = []
        for s_i in range(4):
            nxt = art["sentences"][s_i + 1] if s_i < 3 else art["sentences"][0]
            ep = encode_sentence_pure_geom(art["sentences"][s_i], atlas, base_wire, next_sent=nxt)
            if s_i == 0:
                art_s0_keys[a_i] = ep["k_topic"].copy()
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
        clg1_det_verb += count_unambiguous_det_verb_glitches(r_full["paragraph"], tok, atlas)
        clg1_rep4.append(m_full["rep4_rate"])
        clg1_src6g.append(m_full["src_6gram_copy"])

        wire_un = MetriplecticGaugeWireS14(dim=128, outer_dim=32, seed=seed + qi)
        r_un = voice_unnorm.generate_continuous_paragraph(
            prompt_text=prompt, dock=dock, wire=wire_un, n_sentences=3, seed_offset=qi * 100
        )
        m_un = compute_independent_prose_metrics(r_un["paragraph"], tok, atlas, source_sents=src_sents)
        clg1_unnorm_nll.append(r_un["mean_mkn_nll"])
        clg1_unnorm_f1.append(m_un["lex_idf_f1"])

        r_sev = voice_full.generate_continuous_paragraph(
            prompt_text=prompt, dock=None, wire=None, n_sentences=3, seed_offset=qi * 100
        )
        m_sev = compute_independent_prose_metrics(r_sev["paragraph"], tok, atlas, source_sents=src_sents)
        clg1_sev_f1.append(m_sev["lex_idf_f1"])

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

        r_mkn = voice_mkn4.generate_continuous_paragraph(
            prompt_text=prompt, dock=None, wire=None, n_sentences=3, seed_offset=qi * 100
        )
        m_mkn = compute_independent_prose_metrics(r_mkn["paragraph"], tok, atlas, source_sents=src_sents)
        clg1_mkn_f1.append(m_mkn["lex_idf_f1"])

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

    # Hard Gate (Fix 1): Gate 18 Cross-Mind Random Haar O(128) Vault Transfer on art0's ACTUAL stored key!
    # Ensures BOTH Mind A and Mind B genuinely unfold the stored page (never silently abstaining!) AND
    # verifies exact <= 1e-13 vector/phase equivariance + exact identical spoken English sentence!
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
    q0_A = art_s0_keys[eval_arts[0]]
    q0_B = _unit_vec(Q_haar @ q0_A)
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
    #             Strict 4-Slot Trajectory Swap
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
    #             + Genuine TrivialAbstain + Wave 24 SPD Sense + Unified Interrogatives
    # =========================================================================
    id_scores, ood_scores, near_ood_scores = [], [], []
    util_c0_gate, util_fair_always, util_trivial_abstain = [], [], []
    for k_i in range(12):
        a_id = store_idx[k_i]
        q_id = atlas.encode_centered_bag(articles[a_id]["sentences"][0]["ids"][:6], for_key=True)
        rec_raw_id = dock.recall_pure_geometric_episode(q_id, h_bar_override=0.0, seed_offset=400 + k_i)
        id_scores.append(float(rec_raw_id.get("c0", {}).get("h_peak", 0.0)))
        is_hit_raw_id = (not rec_raw_id["abstained"]) and (art_pages[a_id][0] in rec_raw_id["selected_pages"])

        rec_g_id = dock.recall_pure_geometric_episode(q_id, seed_offset=450 + k_i)
        is_hit_g_id = (not rec_g_id["abstained"]) and (art_pages[a_id][0] in rec_g_id["selected_pages"])

        util_c0_gate.append(1.0 if is_hit_g_id else (0.0 if rec_g_id["abstained"] else -1.0))
        util_fair_always.append(1.0 if is_hit_raw_id else -1.0)
        util_trivial_abstain.append(0.0)

        a_ood = ood_idx[k_i]
        q_ood = atlas.encode_centered_bag(articles[a_ood]["sentences"][0]["ids"][:6], for_key=True)
        rec_raw_ood = dock.recall_pure_geometric_episode(q_ood, h_bar_override=0.0, seed_offset=500 + k_i)
        ood_scores.append(float(rec_raw_ood.get("c0", {}).get("h_peak", 0.0)))

        rec_g_ood = dock.recall_pure_geometric_episode(q_ood, seed_offset=550 + k_i)
        util_c0_gate.append(0.0 if rec_g_ood["abstained"] else -1.0)
        util_fair_always.append(-1.0)
        util_trivial_abstain.append(0.0)

        s_near = articles[a_id]["sentences"][5] if len(articles[a_id]["sentences"]) > 5 else articles[a_id]["sentences"][-1]
        q_near = atlas.encode_centered_bag(s_near["ids"][:6], for_key=True)
        rec_raw_near = dock.recall_pure_geometric_episode(q_near, h_bar_override=0.0, seed_offset=600 + k_i)
        near_ood_scores.append(float(rec_raw_near.get("c0", {}).get("h_peak", 0.0)))

    def _auroc(pos: list[float], neg: list[float]) -> float:
        w = sum(1.0 if a > b else (0.5 if a == b else 0.0) for a in pos for b in neg)
        return w / max(float(len(pos) * len(neg)), 1.0)

    auroc_unfiltered_ood = _auroc(id_scores, ood_scores)
    auroc_same_art_near_ood = _auroc(id_scores, near_ood_scores)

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
    # RUNG CLG-4: Weld 2 Dynamic O(128) Routing + Fix 2 Index-Aligned Causality
    #             + Fair Equal-Cache Episodic Return
    # =========================================================================
    chunk_len = 1600
    chunk_start = int(rng.integers(0, max(len(stream_tokens) - chunk_len - 10, 1)))
    seg = stream_tokens[chunk_start : chunk_start + chunk_len].copy()
    U_cent64 = atlas.U_cent.astype(np.float64)
    W_in64 = atlas.W_in.astype(np.float64)
    sample_stride = 35
    beta_gibbs = 4.5

    def _run_causal_weld2_stream(tok_arr: np.ndarray) -> tuple[list[float], list[float], dict[int, float], dict[int, float], float]:
        b_ema = np.zeros(128, dtype=np.float64)
        dc_l, gc_l = [], []
        nd_map: dict[int, float] = {}
        ng_map: dict[int, float] = {}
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
                for f_vec, out_m in ((f_dyn, nd_map), (f_glob, ng_map)):
                    logits = beta_gibbs * (W_in64 @ f_vec)
                    m_l = float(np.max(logits))
                    ex = np.exp(logits - m_l)
                    probs = ex / float(np.sum(ex))
                    ms_err = max(ms_err, abs(float(np.sum(probs)) - 1.0))
                    out_m[idx_t] = -float(np.log(max(float(probs[w2]), 1e-15)))
        return dc_l, gc_l, nd_map, ng_map, ms_err

    dyn_cos_list, glob_cos_list, nll_dyn_map, nll_glob_map, max_simplex_err = _run_causal_weld2_stream(seg)
    nll_dyn_list = list(nll_dyn_map.values())
    nll_glob_list = list(nll_glob_map.values())

    # Fix 2: Strict token-index alignment for future-mutated stream causality (`idx_t < t_split` vs `>= t_split`)!
    t_split = chunk_len // 2
    seg_mut = seg.copy()
    alt_start = (chunk_start + 5000) % max(len(stream_tokens) - chunk_len - 10, 1)
    seg_mut[t_split:] = stream_tokens[alt_start : alt_start + (chunk_len - t_split)]
    _, _, nll_dyn_mut_map, _, ms_err_mut = _run_causal_weld2_stream(seg_mut)
    max_simplex_err = max(max_simplex_err, ms_err_mut)

    pref_keys_orig = sorted(k for k in nll_dyn_map if k < t_split)
    pref_keys_mut = sorted(k for k in nll_dyn_mut_map if k < t_split)
    if pref_keys_orig == pref_keys_mut and len(pref_keys_orig) > 0:
        causal_prefix_diff = float(max(abs(nll_dyn_map[k] - nll_dyn_mut_map[k]) for k in pref_keys_orig))
    else:
        causal_prefix_diff = 1.0

    post_keys_common = sorted(k for k in nll_dyn_map if k >= t_split and k in nll_dyn_mut_map)
    if post_keys_common:
        causal_final_diff = float(np.mean([abs(nll_dyn_map[k] - nll_dyn_mut_map[k]) for k in post_keys_common]))
    else:
        causal_final_diff = 0.0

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
    # RUNG CLG-5: 4-Day Sleep + Fair O(2)^64 Wire + Mid-Paragraph R3 Reboot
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
    body_b = body.to_bytes()
    wire_b = wire_mid.to_bytes()
    disc_b = voice_full.serialize_discourse_state(q_mid, z_mid, pp_mid, rf_mid)
    _, vault_b = dock.archive.export_portable_vault(np.eye(128, dtype=np.float64))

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
        "clg2_pol_full_acc": float(np.mean(pol_full_acc)),
        "clg2_pol_noz2_acc": float(np.mean(pol_noz2_acc)),
        "clg2_swap_rb_strict": float(np.mean(swap_so_strict)),
        "clg2_swap_fb_strict": float(np.mean(swap_flat_strict)),
        "clg2_swap_rb_margin": float(np.mean(swap_so_mar)),
        "clg2_swap_fb_margin": float(np.mean(swap_flat_mar)),
        "clg3_auroc_unfiltered_ood": float(auroc_unfiltered_ood),
        "clg3_auroc_same_art_near_ood": float(auroc_same_art_near_ood),
        "clg3_util_c0_gate": float(np.mean(util_c0_gate)),
        "clg3_util_fair_always": float(np.mean(util_fair_always)),
        "clg3_util_trivial_abstain": float(np.mean(util_trivial_abstain)),
        "clg3_spd_margin": float(np.mean(spd_wins)) if spd_wins else 0.0,
        "clg3_diag_margin": float(np.mean(diag_wins)) if diag_wins else 0.0,
        "clg3_q_mean_ppl": float(np.mean(q_ppls)) if q_ppls else 999.0,
        "clg3_q_grounded_rate": float(np.mean(q_grounded_hits)) if q_grounded_hits else 0.0,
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
        "gallery_clg1": gal_clg1,
        "gallery_clg2": gal_clg2,
    }

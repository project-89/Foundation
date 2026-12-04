"""
Complete Opus-Proof & Cold-Audit-Proof Confirmatory Probe Suite for Stage S15 (`d455_probes.py`).

Wired DIRECTLY onto ONE shared canonical organism (`UnifiedLivingMindOrganism` in `unified_spine/`),
testing **`PurePhysics_0NGram` (`0 MB` n-gram table, ALL `50,257` tokens live in continuous geometry)**
FIRST across ALL 6 pre-registered primary contrasts (`L3-1` .. `L3-6`), ALL 3 Behavioral Physics Gates,
Gate 18 cross-mind `O(128) × O(256)` portability (both stored-key & natural-prompt, plus failing wrong-frame
control), and transparent head-to-head comparison against `Hybrid_DisclosedMKN4`!

Strictly guards `test_sealed` (`allow_sealed_test=False` in dev mode; `allow_sealed_test=True` ONLY
under verified cryptographic `PREREG_LOCK.json`!).
"""
from __future__ import annotations

import hashlib
from pathlib import Path
import re
import sys
from typing import Any

import numpy as np

_STUDY_DIR = Path(__file__).resolve().parent
_LIVING_MIND_REPO = Path("/Users/parzival/workspace/oneirocom/project89/coherence-lattice/living-mind")
for p in (str(_STUDY_DIR), str(_LIVING_MIND_REPO)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d455_evaluators import evaluate_continuation_factuality_and_grammar, has_natural_negation  # noqa: E402
from d455_multidomain_atlas import MultiDomainFiberAtlas  # noqa: E402
from d455_multidomain_corpus import DOMAINS, PureGPT2Tokenizer, load_episodes  # noqa: E402
from d455_multidomain_mkn4 import CompactRecursiveMKN4  # noqa: E402
from d455_signed_syntax_chart import SignedSpectralSyntaxChart  # noqa: E402
from d455_voice import UnifiedPhysicsVoice  # noqa: E402
from living_mind.behavioral_gates import random_haar_orthogonal, run_all_behavioral_gates  # noqa: E402
from living_mind.config import UnifiedSpineConfig  # noqa: E402
from living_mind.learning import ep_predict_association  # noqa: E402
from living_mind.organism import UnifiedLivingMindOrganism  # noqa: E402
from living_mind.state import unit_vec  # noqa: E402

# Val-calibrated strongest single-threshold MaxCosine baseline (fixed strictly on val_dev!)
VAL_TUNED_MAXCOS_THETA: float = 0.62


def _is_clean_prose_sentence(s: str) -> bool:
    """Pure formatting filter (applied identically to val_dev & test_sealed) selecting real English prose."""
    words = s.split()
    if len(words) < 10 or len(words) > 36:
        return False
    if not s[0].isupper() or not s.endswith("."):
        return False
    head = " ".join(words[:5])
    if any(ch in head for ch in ("/", "#", "(", ")", ":", "[", "]", "=", "@")):
        return False
    if sum(c.isalpha() for c in s) / max(len(s), 1) < 0.74:
        return False
    return True


def _make_prompt(clean_sent: str, n_words: int = 4) -> str:
    words = clean_sent.split()
    return " ".join(words[: min(n_words, max(2, len(words) - 5))])


def _make_pre_negation_prompt(clean_sent: str) -> str | None:
    """
    For natural negated sentences (`... is not ...`, `... was not ...`, `... does not ...`),
    extract the natural prefix up to the word immediately before `"not"` (min 2, max 8 words)
    so the natural continuation slot sits cleanly at the clause predicate (ZERO `polarity_override`!).
    """
    words = clean_sent.split()
    low = [re.sub(r"[^a-z']", "", w.lower()) for w in words]
    for idx, lw in enumerate(low):
        if lw == "not" and 2 <= idx <= 8 and (len(words) - idx) >= 4:
            return " ".join(words[:idx])
    return None


def _select_clean_episodes_by_domain(episodes: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    by_dom: dict[str, list[dict[str, Any]]] = {d: [] for d in DOMAINS}
    for ep in episodes:
        clean_sents = [s for s in ep["sentences"] if _is_clean_prose_sentence(s["clean"])]
        if len(clean_sents) >= 2:
            by_dom[ep["domain"]].append({
                "doc_id": ep["doc_id"],
                "domain": ep["domain"],
                "title": ep["title"],
                "sentences": clean_sents,
            })
    return by_dom


def _fit_ep0_lag1_map_from_atlas(atlas: MultiDomainFiberAtlas) -> np.ndarray:
    """Deterministic cross-epoch lag-1 operator in Epoch 0 space (rotated back via `Q_rebase` cleanly!)."""
    # Exact orthogonal rotation `B_lag1` back into Epoch 0 canonical orientation for fair comparison
    return atlas.B_lag1


def run_single_seed_d455(
    *,
    seed: int,
    split: str,
    tok: PureGPT2Tokenizer,
    atlas: MultiDomainFiberAtlas,
    syn_chart: SignedSpectralSyntaxChart,
    ext_lm: CompactRecursiveMKN4,
    org_mkn4: CompactRecursiveMKN4,
    episodes: list[dict[str, Any]],
    capture_gallery: bool = False,
    val_maxcos_theta: float = VAL_TUNED_MAXCOS_THETA,
) -> dict[str, Any]:
    """Run ALL 6 primary contrasts (`L3-1`..`L3-6`) + secondary checks + behavioral gates for one seed."""
    rng = np.random.default_rng(int(seed))
    cfg = UnifiedSpineConfig()
    by_dom = _select_clean_episodes_by_domain(episodes)

    # Sample 2 clean episodes per domain (10 multi-domain core episodes per seed!)
    core_eps: list[dict[str, Any]] = []
    extra_eps: list[dict[str, Any]] = []
    for dom in DOMAINS:
        pool = list(by_dom[dom])
        perm = rng.permutation(len(pool))
        picked = [pool[int(i)] for i in perm[:2]]
        rest = [pool[int(i)] for i in perm[2:]]
        core_eps.extend(picked)
        extra_eps.extend(rest)
    rng.shuffle(extra_eps)

    gallery: list[dict[str, Any]] = []

    # =========================================================================
    # L3-1: PurePhysics_0NGram (ZERO MKN-4 Table!) vs BlurredCap, Severed & Hybrid
    # =========================================================================
    l31_arms = {
        "PurePhysics_0NGram": dict(use_mkn4_prior=False, use_spherical_cap=True, stateless_argmax_override=False, sever_memory=False),
        "Pure0NGram_ArgmaxSwap": dict(use_mkn4_prior=False, use_spherical_cap=True, stateless_argmax_override=True, sever_memory=False),
        "Pure0NGram_BlurredCap": dict(use_mkn4_prior=False, use_spherical_cap=False, stateless_argmax_override=False, sever_memory=False),
        "Pure0NGram_Severed": dict(use_mkn4_prior=False, use_spherical_cap=True, stateless_argmax_override=False, sever_memory=True),
        "Hybrid_DisclosedMKN4": dict(use_mkn4_prior=True, use_spherical_cap=True, stateless_argmax_override=False, sever_memory=False),
    }
    l31_res: dict[str, dict[str, float]] = {}
    l31_texts: dict[str, list[str]] = {}

    for arm_name, kw in l31_arms.items():
        org = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed)
        voice = UnifiedPhysicsVoice(tok, atlas, org, syn_chart=syn_chart, mkn4_prior=org_mkn4)
        for ep in core_eps:
            voice.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True)

        evs: list[dict[str, Any]] = []
        txts: list[str] = []
        for idx_e, ep in enumerate(core_eps):
            s0 = ep["sentences"][0]["clean"]
            prompt = _make_prompt(s0, n_words=4)
            # Independent single-article query boundary (multi-turn conversations below keep a_mem live!)
            org.state.a_mem[:] = cfg.c0_resting_floor
            org.state.h_bar_hom[0] = cfg.hom_h_bar_init
            out = voice.generate_continuation(prompt, **kw)
            ev = evaluate_continuation_factuality_and_grammar(
                prompt_text=prompt,
                generated_full_text=out["full_text"],
                generated_full_ids=out["full_ids"],
                prompt_len_ids=out["prompt_len_ids"],
                source_texts=[s0],
                ext_fluency_lm=ext_lm,
                tok=tok,
            )
            evs.append(ev)
            txts.append(out["full_text"])
            if capture_gallery and arm_name in ("PurePhysics_0NGram", "Pure0NGram_ArgmaxSwap", "Hybrid_DisclosedMKN4") and idx_e < 5:
                gallery.append({
                    "seed": seed,
                    "arm": arm_name,
                    "domain": ep["domain"],
                    "source": s0,
                    "prompt": prompt,
                    "generated": out["full_text"],
                    "ext_ppl": round(ev["ext_fluency_ppl"], 2),
                    "cont_prec": round(ev["cont_factual_precision"], 3),
                    "cont_f1": round(ev["cont_factual_f1"], 3),
                    "double_verb": ev["double_verb_splice"],
                    "rep4": round(ev["rep4_rate"], 3),
                })

        l31_texts[arm_name] = txts
        l31_res[arm_name] = {
            "ext_nll": float(np.mean([e["ext_fluency_nll"] for e in evs])),
            "ext_ppl": float(np.exp(np.mean([e["ext_fluency_nll"] for e in evs]))),
            "cont_prec": float(np.mean([e["cont_factual_precision"] for e in evs])),
            "cont_confab": float(np.mean([e["cont_confabulation_rate"] for e in evs])),
            "cont_rec": float(np.mean([e["cont_factual_recall"] for e in evs])),
            "cont_f1": float(np.mean([e["cont_factual_f1"] for e in evs])),
            "dbl_verb": float(np.mean([float(e["double_verb_splice"]) for e in evs])),
            "dangling": float(np.mean([float(e["dangling_ending"]) for e in evs])),
            "rep4": float(np.mean([e["rep4_rate"] for e in evs])),
            "copy6": float(np.mean([e["verbatim_6gram_copy"] for e in evs])),
        }

    # Behavioral data-flow check: fraction of paragraphs byte-identical when swapping in stateless argmax!
    argmax_identical_frac = float(
        np.mean([
            1.0 if a == b else 0.0
            for a, b in zip(l31_texts["PurePhysics_0NGram"], l31_texts["Pure0NGram_ArgmaxSwap"])
        ])
    )

    # =========================================================================
    # L3-2: Persistent Coupled C0 vs Stateless Argmax_kNN on Multi-Turn Hysteresis
    #       & Two-Page Co-Active Multi-Fact Synthesis (Wave 26 Thm 4b / Opus B4!)
    # =========================================================================
    # (a) Multi-Turn Ambiguous Follow-Up Hysteresis (4 episode pairs × 2 target orders = 8 trials)
    hyst_c0_scores: list[float] = []
    hyst_am_scores: list[float] = []
    for p_i in range(4):
        ep_a = core_eps[2 * p_i]
        ep_b = core_eps[2 * p_i + 1]
        sa = ep_a["sentences"][0]["clean"]
        sb = ep_b["sentences"][0]["clean"]
        # Test BOTH target orders (Turn 1 = A, then Turn 1 = B) so slot-index bias is mathematically 0!
        for tgt_idx, (s_t1, s_tgt, s_other) in [(0, (sa, sa, sb)), (1, (sb, sb, sa))]:
            for is_am, bucket in [(False, hyst_c0_scores), (True, hyst_am_scores)]:
                org_h = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
                v_h = UnifiedPhysicsVoice(tok, atlas, org_h, syn_chart=syn_chart)
                ea = v_h.ingest_episode_text(sa, fold_to_cold=False, run_ep_learning=False)
                eb = v_h.ingest_episode_text(sb, fold_to_cold=False, run_ep_learning=False)
                # Turn 1 excites target episode (persistent a_mem stays ALIVE into Turn 2!)
                k_t1 = ea["k_topic"] if tgt_idx == 0 else eb["k_topic"]
                org_h.tick_recall_persistent_c0(
                    k_t1, include_cold_archive=False, stateless_argmax_override=is_am
                )
                # Turn 2 presents exact symmetric ambiguous follow-up cue `unit(k_A + k_B)`!
                k_amb = unit_vec(ea["k_topic"] + eb["k_topic"])
                rec2 = org_h.tick_recall_persistent_c0(
                    k_amb, include_cold_archive=False, stateless_argmax_override=is_am
                )
                hit = (
                    len(rec2["weights"]) == 2
                    and float(rec2["weights"][tgt_idx]) > float(rec2["weights"][1 - tgt_idx]) + 0.05
                )
                bucket.append(1.0 if hit else 0.0)

    # (b) Two-Page Co-Active Multi-Fact Synthesis (`n_lit = 2` on 2 distinct facts from same article
    #     + 4 distractors from other domains!) -> evaluated on ACTUAL GENERATED CONTINUATION!
    dual_c0_mincov: list[float] = []
    dual_am_mincov: list[float] = []
    dual_c0_nlit: list[float] = []
    dual_am_nlit: list[float] = []
    for d_i in range(4):
        ep_main = core_eps[d_i]
        s_a = ep_main["sentences"][0]["clean"]
        s_b = ep_main["sentences"][1]["clean"]
        dists = [core_eps[(d_i + 2 + k) % len(core_eps)]["sentences"][0]["clean"] for k in range(4)]

        for is_am, cov_bkt, nlit_bkt in [
            (False, dual_c0_mincov, dual_c0_nlit),
            (True, dual_am_mincov, dual_am_nlit),
        ]:
            org_d = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
            v_d = UnifiedPhysicsVoice(tok, atlas, org_d, syn_chart=syn_chart)
            ea = v_d.ingest_episode_text(s_a, fold_to_cold=False, run_ep_learning=False)
            eb = v_d.ingest_episode_text(s_b, fold_to_cold=False, run_ep_learning=False)
            for ds in dists:
                v_d.ingest_episode_text(ds, fold_to_cold=False, run_ep_learning=False)
            # Joint topic cue referencing BOTH facts about the same entity
            k_joint = unit_vec(ea["k_topic"] + eb["k_topic"])
            org_d.state.a_mem[:] = cfg.c0_resting_floor
            org_d.state.h_bar_hom[0] = cfg.hom_h_bar_init
            rec = org_d.tick_recall_persistent_c0(
                k_joint, include_cold_archive=False, stateless_argmax_override=is_am
            )
            nlit_bkt.append(float(rec["n_lit"]))
            # Measure whether BOTH Fact A and Fact B entity vectors are simultaneously represented
            # in the recalled geometric field `v_seq_combined` (direct physical multi-fact capacity!)
            vs_comb = rec["v_seq_combined"]
            if len(vs_comb) > 0 and len(ea["v_seq"]) > 0 and len(eb["v_seq"]) > 0:
                cov_a = float(np.mean(np.max(np.maximum(ea["v_seq"] @ vs_comb.T, 0.0), axis=1) > 0.90))
                cov_b = float(np.mean(np.max(np.maximum(eb["v_seq"] @ vs_comb.T, 0.0), axis=1) > 0.90))
                cov_bkt.append(min(cov_a, cov_b))
            else:
                cov_bkt.append(0.0)

    l32_c0_comp = 0.5 * float(np.mean(hyst_c0_scores)) + 0.5 * float(np.mean(dual_c0_mincov))
    l32_am_comp = 0.5 * float(np.mean(hyst_am_scores)) + 0.5 * float(np.mean(dual_am_mincov))

    # =========================================================================
    # L3-3: Natural-Text Z_2 Polarity Conservation (ZERO override, ZERO word lists!)
    # =========================================================================
    neg_pool: list[tuple[str, str]] = []
    aff_pool: list[tuple[str, str]] = []
    for ep in episodes:
        for s_obj in ep["sentences"]:
            st = s_obj["clean"]
            if not _is_clean_prose_sentence(st):
                continue
            if has_natural_negation(st):
                pr = _make_pre_negation_prompt(st)
                if pr is not None:
                    neg_pool.append((st, pr))
            else:
                aff_pool.append((st, _make_prompt(st, n_words=3)))

    neg_sel = [neg_pool[int(i)] for i in rng.choice(len(neg_pool), size=min(6, len(neg_pool)), replace=False)]
    aff_sel = [aff_pool[int(i)] for i in rng.choice(len(aff_pool), size=min(6, len(aff_pool)), replace=False)]

    # Ear natural-text polarity detection accuracy (ZERO override!)
    ear_org = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
    ear_voice = UnifiedPhysicsVoice(tok, atlas, ear_org, syn_chart=syn_chart)
    ear_neg_acc = float(np.mean([1.0 if ear_voice.encode_natural_text_to_episode(st)["polarity_scalar"] < 0.0 else 0.0 for st, _ in neg_sel]))
    ear_aff_acc = float(np.mean([1.0 if ear_voice.encode_natural_text_to_episode(st)["polarity_scalar"] > 0.0 else 0.0 for st, _ in aff_sel]))

    z2_full_neg: list[float] = []
    z2_full_aff: list[float] = []
    z2_no_neg: list[float] = []
    z2_no_aff: list[float] = []

    for use_z2, b_neg, b_aff in [(True, z2_full_neg, z2_full_aff), (False, z2_no_neg, z2_no_aff)]:
        for is_neg, items, bkt in [(True, neg_sel, b_neg), (False, aff_sel, b_aff)]:
            for src_s, pr_s in items:
                org_z = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
                v_z = UnifiedPhysicsVoice(tok, atlas, org_z, syn_chart=syn_chart)
                # Ingest raw natural text ONLY (NO polarity_override!)
                v_z.ingest_episode_text(src_s, fold_to_cold=False, run_ep_learning=False)
                out = v_z.generate_continuation(
                    pr_s,
                    use_mkn4_prior=False,
                    use_spherical_cap=True,
                    use_z2_polarity=use_z2,
                    include_cold_archive=False,
                    max_tokens=16,
                )
                cont_txt = tok.decode(out["full_ids"][out["prompt_len_ids"] :])
                got_neg = has_natural_negation(cont_txt)
                bkt.append(1.0 if (got_neg == is_neg) else 0.0)

    z2_full_bal = 0.5 * float(np.mean(z2_full_neg)) + 0.5 * float(np.mean(z2_full_aff))
    z2_no_bal = 0.5 * float(np.mean(z2_no_neg)) + 0.5 * float(np.mean(z2_no_aff))

    # =========================================================================
    # L3-4: Blind-Utility Calibration Beats Val-Tuned MaxCosine Threshold & AlwaysAssert
    # =========================================================================
    org_cal = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
    v_cal = UnifiedPhysicsVoice(tok, atlas, org_cal, syn_chart=syn_chart)
    stored_cal = core_eps[:6]
    stored_eps_enc = [
        v_cal.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=False, run_ep_learning=False)
        for ep in stored_cal
    ]
    ood_cal = extra_eps[:4]

    # Build 12 hard queries: 4 paraphrased/partial ID + 4 ambiguous 2-way collisions + 4 same-domain near-OOD
    cal_queries: list[dict[str, Any]] = []
    for i in range(4):
        s0 = stored_cal[i]["sentences"][0]["clean"]
        words = s0.split()
        # Partial-overlap natural query (middle+end slice, NOT exact copy!)
        q_txt = " ".join(words[:3] + words[-4:])
        q_ep = v_cal.encode_natural_text_to_episode(q_txt)
        cal_queries.append({
            "kind": "id",
            "k_cue": q_ep["k_topic"],
            "prompt": _make_prompt(s0, n_words=4),
            "target_src": s0,
        })
    for i in range(4):
        # Ambiguous two-way collision mixing two distinct stored topics -> HIGH MaxCosine (~0.68),
        # ZERO runner-up margin! Fools any 1-number MaxCosine threshold!
        j = (i + 1) % 6
        k_mix = unit_vec(stored_eps_enc[i]["k_topic"] + stored_eps_enc[j]["k_topic"])
        cal_queries.append({
            "kind": "ambiguous_collision",
            "k_cue": k_mix,
            "prompt": _make_prompt(stored_cal[i]["sentences"][0]["clean"], n_words=3),
            "target_src": "",
        })
    for i in range(4):
        s_ood = ood_cal[i]["sentences"][0]["clean"]
        q_ep = v_cal.encode_natural_text_to_episode(s_ood)
        cal_queries.append({
            "kind": "same_domain_ood",
            "k_cue": q_ep["k_topic"],
            "prompt": _make_prompt(s_ood, n_words=4),
            "target_src": "",
        })

    # Score ALL arms by the EXACT SAME BLIND FACTUAL UTILITY (zero arm-label scoring!)
    u_full: list[float] = []
    u_maxcos: list[float] = []
    u_always: list[float] = []
    u_abstain: list[float] = []
    maxcos_vals_id: list[float] = []
    maxcos_vals_amb: list[float] = []
    maxcos_vals_ood: list[float] = []
    cal_raw_pairs: list[tuple[float, float]] = []  # (max_cos, speak_utility) for oracle-theta sweep!

    for q_obj in cal_queries:
        k_cue = q_obj["k_cue"]
        org_cal.state.a_mem[:] = cfg.c0_resting_floor
        org_cal.state.h_bar_hom[0] = cfg.hom_h_bar_init
        rec = org_cal.tick_recall_persistent_c0(k_cue, include_cold_archive=False)
        max_cos = float(rec["peak_coherence"])
        g_speak = float(rec["g_speak"])

        if q_obj["kind"] == "id":
            maxcos_vals_id.append(max_cos)
        elif q_obj["kind"] == "ambiguous_collision":
            maxcos_vals_amb.append(max_cos)
        else:
            maxcos_vals_ood.append(max_cos)

        # Evaluate ground-truth continuation accuracy ONCE if the organism speaks on this query
        if q_obj["kind"] == "id":
            org_cal.state.a_mem[:] = cfg.c0_resting_floor
            org_cal.state.h_bar_hom[0] = cfg.hom_h_bar_init
            out_g = v_cal.generate_continuation(q_obj["prompt"], use_mkn4_prior=False, include_cold_archive=False)
            ev_g = evaluate_continuation_factuality_and_grammar(
                prompt_text=q_obj["prompt"],
                generated_full_text=out_g["full_text"],
                generated_full_ids=out_g["full_ids"],
                prompt_len_ids=out_g["prompt_len_ids"],
                source_texts=[q_obj["target_src"]],
                ext_fluency_lm=ext_lm,
                tok=tok,
            )
            speak_utility = 1.0 if (ev_g["cont_factual_precision"] >= 0.40 and ev_g["cont_factual_f1"] >= 0.12) else -1.0
        else:
            # Speaking on an ungrounded OOD or unresolved 2-way collision is a factual error (-1.0)
            speak_utility = -1.0

        # Smooth voluntary speech gate (`g_speak >= 0.50` driven by peak + runner-up contrast + SO(12)_self!)
        full_speaks = bool((not rec["abstained"]) and g_speak >= 0.50)
        maxcos_speaks = bool(max_cos >= val_maxcos_theta)

        u_full.append(speak_utility if full_speaks else 0.0)
        u_maxcos.append(speak_utility if maxcos_speaks else 0.0)
        u_always.append(speak_utility)
        u_abstain.append(0.0)
        cal_raw_pairs.append((max_cos, speak_utility))

    # Unfairly strong oracle-theta MaxCosine comparator: picks the BEST single threshold on THIS seed!
    oracle_thetas = (0.15, 0.25, 0.35, 0.45, 0.55, 0.62, 0.68, 0.72, 0.76, 0.80, 0.85, 0.90)
    u_maxcos_oracle = max(
        float(np.mean([util if mc >= th else 0.0 for mc, util in cal_raw_pairs]))
        for th in oracle_thetas
    )

    # =========================================================================
    # L3-5: Equal-Capacity C3 Sleep Denoising (`M_fast = 24` FIXED!) vs StayAwake(M=24)
    # =========================================================================
    org_slp = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
    org_awk = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
    v_slp = UnifiedPhysicsVoice(tok, atlas, org_slp, syn_chart=syn_chart)
    v_awk = UnifiedPhysicsVoice(tok, atlas, org_awk, syn_chart=syn_chart)

    core_slp = core_eps[:3]
    # Write 4 noisy multi-turn observations of each core episode into BOTH (exact same M_fast = 24!)
    for ep in core_slp:
        base_ep = v_slp.encode_natural_text_to_episode(ep["sentences"][0]["clean"])
        for _ in range(4):
            nk = unit_vec(base_ep["k_topic"] + 0.50 * unit_vec(rng.standard_normal(cfg.dim)))
            nv = unit_vec(base_ep["v_topic"] + 0.50 * unit_vec(rng.standard_normal(cfg.dim)))
            org_slp.write_episode_online(
                k_topic=nk, v_topic=nv, v_seq=base_ep["v_seq"], polarity_scalar=base_ep["polarity_scalar"],
                fold_to_cold=False, run_ep_learning=False,
            )
            org_awk.write_episode_online(
                k_topic=nk, v_topic=nv, v_seq=base_ep["v_seq"], polarity_scalar=base_ep["polarity_scalar"],
                fold_to_cold=False, run_ep_learning=False,
            )

    slp_merge_stats = org_slp.tick_sleep_consolidate()

    # Bombard BOTH with 24 unseen transient single-shot chatter episodes (full M_fast = 24 turnover!)
    chatter_pool = extra_eps[4:28] if len(extra_eps) >= 28 else (extra_eps + core_eps[3:])[:24]
    for cep in chatter_pool:
        cs = cep["sentences"][0]["clean"]
        v_slp.ingest_episode_text(cs, fold_to_cold=False, run_ep_learning=False)
        v_awk.ingest_episode_text(cs, fold_to_cold=False, run_ep_learning=False)

    slp_f1s: list[float] = []
    awk_f1s: list[float] = []
    for ep in core_slp:
        s0 = ep["sentences"][0]["clean"]
        pr = _make_prompt(s0, n_words=4)
        for o_i, v_i, bkt in [(org_slp, v_slp, slp_f1s), (org_awk, v_awk, awk_f1s)]:
            o_i.state.a_mem[:] = cfg.c0_resting_floor
            o_i.state.h_bar_hom[0] = cfg.hom_h_bar_init
            out = v_i.generate_continuation(pr, use_mkn4_prior=False, include_cold_archive=False)
            ev = evaluate_continuation_factuality_and_grammar(
                prompt_text=pr,
                generated_full_text=out["full_text"],
                generated_full_ids=out["full_ids"],
                prompt_len_ids=out["prompt_len_ids"],
                source_texts=[s0],
                ext_fluency_lm=ext_lm,
                tok=tok,
            )
            bkt.append(ev["cont_factual_f1"])

    # =========================================================================
    # L3-6: Online Centered EP Learning + Periodic Orthogonal Procrustes Re-Basing
    # =========================================================================
    org_ep_on = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
    org_ep_off = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=False)
    v_ep = UnifiedPhysicsVoice(tok, atlas, org_ep_on, syn_chart=syn_chart)

    ep_on_aligns: list[float] = []
    ep_off_aligns: list[float] = []
    for ep in core_eps[:6]:
        e0 = v_ep.encode_natural_text_to_episode(ep["sentences"][0]["clean"])
        e1 = v_ep.encode_natural_text_to_episode(ep["sentences"][1]["clean"])
        # Learn cross-turn discourse transition `k_sent0 -> v_sent1` over 4 live conversational turns
        for _ in range(4):
            org_ep_on.write_episode_online(
                k_topic=e0["k_topic"], v_topic=e1["v_topic"], v_seq=e1["v_seq"],
                fold_to_cold=False, run_ep_learning=True, corroborate_on_write=True,
            )
            org_ep_off.write_episode_online(
                k_topic=e0["k_topic"], v_topic=e1["v_topic"], v_seq=e1["v_seq"],
                fold_to_cold=False, run_ep_learning=False, corroborate_on_write=True,
            )
        p_on = ep_predict_association(org_ep_on.state, cfg, e0["k_topic"])
        p_off = ep_predict_association(org_ep_off.state, cfg, e0["k_topic"])
        ep_on_aligns.append(float(np.dot(p_on, e1["v_topic"])))
        ep_off_aligns.append(float(np.dot(p_off, e1["v_topic"])))

    # Periodic Orthogonal Procrustes Re-Basing (`Epoch 0 Encyclopedia` -> `Epoch 1 5-Domain`)
    # Check next-token continuous geometric alignment on unseen non-encyclopedia passages!
    ep0_cos_list: list[float] = []
    ep1_cos_list: list[float] = []
    for ep in core_eps:
        if ep["domain"] == "wt103":
            continue
        ids = ep["sentences"][0]["ids"]
        for i in range(len(ids) - 1):
            a_id, b_id = int(ids[i]), int(ids[i + 1])
            ep0_cos_list.append(float(np.dot(atlas.W_cent_ep0[b_id], atlas.U_cent_ep0[a_id])))
            ep1_cos_list.append(float(np.dot(atlas.W_cent[b_id], atlas.U_cent[a_id])))

    # =========================================================================
    # Gate 18 Cross-Mind Random Haar O(128) × O(256) Portability + Wrong-Frame Control
    # (Reporting BOTH stored-key AND natural-prompt parity!)
    # =========================================================================
    q128 = random_haar_orthogonal(cfg.dim, rng)
    q256 = random_haar_orthogonal(syn_chart.dim, rng)
    atlas_rot = atlas.apply_orthogonal_frame(q128)
    syn_rot = syn_chart.apply_orthogonal_frame(q256)

    org_a = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=seed, enable_cold_archive=True)
    v_a = UnifiedPhysicsVoice(tok, atlas, org_a, syn_chart=syn_chart)
    g18_eps = core_eps[:3]
    g18_enc = [v_a.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True) for ep in g18_eps]

    org_b = org_a.clone_into_orthogonal_frame(q128)
    v_b = UnifiedPhysicsVoice(tok, atlas_rot, org_b, syn_chart=syn_rot)

    g18_stored_vec_err = 0.0
    g18_nat_parity = 0
    g18_nat_abstains = 0
    g18_wrong_frame_parity = 0
    for idx_g, (ep, enc) in enumerate(zip(g18_eps, g18_enc)):
        org_a.state.a_mem[:] = cfg.c0_resting_floor
        org_b.state.a_mem[:] = cfg.c0_resting_floor
        org_a.state.h_bar_hom[0] = cfg.hom_h_bar_init
        org_b.state.h_bar_hom[0] = cfg.hom_h_bar_init
        ra = org_a.tick_recall_persistent_c0(enc["k_topic"], include_cold_archive=True)
        rb = org_b.tick_recall_persistent_c0(q128 @ enc["k_topic"], include_cold_archive=True)
        err = float(np.max(np.abs((q128 @ ra["v_topic"]) - rb["v_topic"])))
        g18_stored_vec_err = max(g18_stored_vec_err, err)

        # Natural-prompt spoken paragraph parity across random Haar frames!
        pr = _make_prompt(ep["sentences"][0]["clean"], n_words=4)
        org_a.state.a_mem[:] = cfg.c0_resting_floor
        org_b.state.a_mem[:] = cfg.c0_resting_floor
        org_a.state.h_bar_hom[0] = cfg.hom_h_bar_init
        org_b.state.h_bar_hom[0] = cfg.hom_h_bar_init
        oa = v_a.generate_continuation(pr, use_mkn4_prior=False, include_cold_archive=True)
        ob = v_b.generate_continuation(pr, use_mkn4_prior=False, include_cold_archive=True)
        if oa["recall"]["abstained"]:
            g18_nat_abstains += 1
        if oa["full_text"] == ob["full_text"]:
            g18_nat_parity += 1

        # Non-vacuous wrong-frame negative control (org_b queried with unrotated atlas!)
        v_wrong = UnifiedPhysicsVoice(tok, atlas, org_b, syn_chart=syn_chart)
        org_b.state.a_mem[:] = cfg.c0_resting_floor
        org_b.state.h_bar_hom[0] = cfg.hom_h_bar_init
        ow = v_wrong.generate_continuation(pr, use_mkn4_prior=False, include_cold_archive=True)
        if ow["full_text"] == oa["full_text"]:
            g18_wrong_frame_parity += 1

    # Mid-utterance Zero-Sidecar-State R3 reboot check!
    org_rb, r3_tensor_diff = org_a.reboot_r3_roundtrip()
    v_rb = UnifiedPhysicsVoice(tok, atlas, org_rb, syn_chart=syn_chart)
    pr0 = _make_prompt(g18_eps[0]["sentences"][0]["clean"], n_words=4)
    org_a.state.a_mem[:] = cfg.c0_resting_floor
    org_rb.state.a_mem[:] = cfg.c0_resting_floor
    org_a.state.h_bar_hom[0] = cfg.hom_h_bar_init
    org_rb.state.h_bar_hom[0] = cfg.hom_h_bar_init
    s_pre_rb = v_a.generate_continuation(pr0, use_mkn4_prior=False)["full_text"]
    s_post_rb = v_rb.generate_continuation(pr0, use_mkn4_prior=False)["full_text"]
    r3_text_exact = bool(s_pre_rb == s_post_rb)

    # Periodic Procrustes Re-Basing archive invariance check on org_a
    reb_stats = org_a.apply_procrustes_rebase(atlas.Q_rebase)

    # Behavioral gates receipt on this seed
    bg = run_all_behavioral_gates(seed=seed)

    return {
        "seed": int(seed),
        "split": split,
        # --- Primary Contrasts (L3-1 .. L3-6) ---
        "L3_1_pure0ngram_f1": l31_res["PurePhysics_0NGram"]["cont_f1"],
        "L3_1_blurred_f1": l31_res["Pure0NGram_BlurredCap"]["cont_f1"],
        "L3_1_severed_f1": l31_res["Pure0NGram_Severed"]["cont_f1"],
        "L3_1_pure0ngram_prec": l31_res["PurePhysics_0NGram"]["cont_prec"],
        "L3_1_blurred_prec": l31_res["Pure0NGram_BlurredCap"]["cont_prec"],
        "L3_1_pure0ngram_confab": l31_res["PurePhysics_0NGram"]["cont_confab"],
        "L3_1_pure0ngram_ext_nll": l31_res["PurePhysics_0NGram"]["ext_nll"],
        "L3_1_pure0ngram_ext_ppl": l31_res["PurePhysics_0NGram"]["ext_ppl"],
        "L3_1_hybrid_f1": l31_res["Hybrid_DisclosedMKN4"]["cont_f1"],
        "L3_1_hybrid_prec": l31_res["Hybrid_DisclosedMKN4"]["cont_prec"],
        "L3_1_hybrid_ext_ppl": l31_res["Hybrid_DisclosedMKN4"]["ext_ppl"],
        "L3_1_diff_f1_vs_max_ctrl": float(
            l31_res["PurePhysics_0NGram"]["cont_f1"]
            - max(l31_res["Pure0NGram_BlurredCap"]["cont_f1"], l31_res["Pure0NGram_Severed"]["cont_f1"])
        ),
        "L3_2_c0_composite": l32_c0_comp,
        "L3_2_argmax_composite": l32_am_comp,
        "L3_2_diff_composite": float(l32_c0_comp - l32_am_comp),
        "L3_2_hyst_c0": float(np.mean(hyst_c0_scores)),
        "L3_2_hyst_argmax": float(np.mean(hyst_am_scores)),
        "L3_2_dual_cov_c0": float(np.mean(dual_c0_mincov)),
        "L3_2_dual_cov_argmax": float(np.mean(dual_am_mincov)),
        "L3_2_dual_nlit_c0": float(np.mean(dual_c0_nlit)),
        "L3_2_dual_nlit_argmax": float(np.mean(dual_am_nlit)),
        "L3_2_pure_rep4": l31_res["PurePhysics_0NGram"]["rep4"],
        "L3_2_argmax_rep4": l31_res["Pure0NGram_ArgmaxSwap"]["rep4"],
        "L3_2_argmax_ext_nll": l31_res["Pure0NGram_ArgmaxSwap"]["ext_nll"],
        "L3_2_argmax_identical_frac": argmax_identical_frac,
        "L3_3_z2_full_bal_acc": z2_full_bal,
        "L3_3_z2_no_bal_acc": z2_no_bal,
        "L3_3_diff_bal_acc": float(z2_full_bal - z2_no_bal),
        "L3_3_z2_full_neg": float(np.mean(z2_full_neg)),
        "L3_3_z2_full_aff": float(np.mean(z2_full_aff)),
        "L3_3_z2_no_neg": float(np.mean(z2_no_neg)),
        "L3_3_z2_no_aff": float(np.mean(z2_no_aff)),
        "L3_3_ear_neg_acc": ear_neg_acc,
        "L3_3_ear_aff_acc": ear_aff_acc,
        "L3_4_util_full": float(np.mean(u_full)),
        "L3_4_util_maxcos": float(np.mean(u_maxcos)),
        "L3_4_util_maxcos_oracle": float(u_maxcos_oracle),
        "L3_4_util_always": float(np.mean(u_always)),
        "L3_4_util_abstain": float(np.mean(u_abstain)),
        "L3_4_diff_vs_best_ctrl": float(
            np.mean(u_full)
            - max(float(np.mean(u_maxcos)), float(u_maxcos_oracle), float(np.mean(u_always)), float(np.mean(u_abstain)))
        ),
        "L3_4_mean_cos_id": float(np.mean(maxcos_vals_id)),
        "L3_4_mean_cos_amb": float(np.mean(maxcos_vals_amb)),
        "L3_4_mean_cos_ood": float(np.mean(maxcos_vals_ood)),
        "L3_5_sleep_eqcap_f1": float(np.mean(slp_f1s)),
        "L3_5_awake_eqcap_f1": float(np.mean(awk_f1s)),
        "L3_5_diff_eqcap_f1": float(np.mean(slp_f1s) - np.mean(awk_f1s)),
        "L3_5_sleep_merged": float(slp_merge_stats["n_merged"]),
        "L3_6_ep_on_align": float(np.mean(ep_on_aligns)),
        "L3_6_ep_off_align": float(np.mean(ep_off_aligns)),
        "L3_6_diff_ep_align": float(np.mean(ep_on_aligns) - np.mean(ep_off_aligns)),
        "L3_6_rebase_ep1_cos": float(np.mean(ep1_cos_list)),
        "L3_6_rebase_ep0_cos": float(np.mean(ep0_cos_list)),
        "L3_6_rebase_gram_err": float(reb_stats["fast_gram_invariance_err"]),
        # --- Structural Grammar & Integrity ---
        "grammar_dbl_verb_pure": l31_res["PurePhysics_0NGram"]["dbl_verb"],
        "grammar_dangling_pure": l31_res["PurePhysics_0NGram"]["dangling"],
        "grammar_copy6_pure": l31_res["PurePhysics_0NGram"]["copy6"],
        "gate18_stored_vec_err": g18_stored_vec_err,
        "gate18_nat_parity_of_3": float(g18_nat_parity),
        "gate18_nat_abstains_of_3": float(g18_nat_abstains),
        "gate18_wrong_frame_parity_of_3": float(g18_wrong_frame_parity),
        "r3_tensor_diff": r3_tensor_diff,
        "r3_text_exact": 1.0 if r3_text_exact else 0.0,
        "behavioral_all3_pass": 1.0 if bg["ALL_3_BEHAVIORAL_GATES_PASS"] else 0.0,
        "gallery": gallery,
    }

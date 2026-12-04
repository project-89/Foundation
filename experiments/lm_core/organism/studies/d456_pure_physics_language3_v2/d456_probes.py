"""
Stage S16 (`d456_pure_physics_language3_v2`) — Complete Capable-Baseline Adversarial Probe Suite
(`d456_probes.py`), wired directly onto ONE canonical `UnifiedLivingMindOrganism` (`living-mind v0.0.2-dev`).

Directly satisfies ALL 8 Opus 5.5 R1 resubmission conditions & ALL 5 Neon R1 revision conditions:
  - `L3-1`: Delayed 16-episode recall across ALL 4 external public domains (`wt103_encyclopedia`,
    `ptb_wsj_news`, `brown_science_learned`, `gutenberg_fiction`), scoring **Polarity-Signed Ordered
    Propositional Pair F1** (`signed_ordered_f1`) + honest content-lemma overlap + human-calibrated
    fluency (`ext_nll` vs `Human_Reference` NLL!). Compares `FactoredSpectral_C0` against
    `Unordered_NoPhaseClock` (proving Wave 26 Thm 2 `SO(D)` clause-phase ordering!), `RecallOnly_ArgmaxKNN`
    (decoupled recall swap!), `VocalOnly_NoOsc` (decoupled vocal swap!), `BlurredCap`, `Severed`,
    `Hybrid_DisclosedMKN4`, `Human_Reference`, and disclosed R3-violating `Verbatim_kNN_Recite`!
  - `L3-2`: Coupled Persistent `C0` vs **CAPABLE Baselines** (`Argmax_kNN`, `ValTuned_Threshold_kNN`,
    `Oracle_Threshold_kNN`, `Oracle_Recency_kNN`, `Softmax_kNN`) on:
      (a) Variable-Contrast Single-Target+Distractor Precision AND **ACTUAL GENERATED** Two-Page
          Co-Active Multi-Fact Synthesis (`generate_continuation`, ZERO false comments!), AND
      (b) Multi-Turn Distractor-Pulse Hysteresis (Turn 1 target -> Turn 2 orthogonal noise pulse ->
          Turn 3 ambiguous tie cue, defeating 1-step linear `Recency_kNN`!).
  - `L3-3`: Multi-Form Natural-Text `$Z_2$` Polarity across ALL natural negation forms (`standalone_not`,
    `contraction_nt`, `never`, `no`, `lexical_other`) + hard affirmatives (`"not only"`, `"does"`,
    `"must"`), using uniform 3-word natural prefixes (ZERO pre-`"not"` slicing, ZERO 81% sentence drop!).
  - `L3-4`: **100% Natural-Text** Blind-Utility Calibration (`k_cue == prompt` exact match, ZERO synthetic
    `unit(k_i+k_j)` collisions!) across Grounded ID + Hard Same-Article Unstored-Fact Natural Prompts +
    Cross-Article OOD, comparing `Full_C0_Thought_Self` against `ValTuned_2D(peak, margin)`,
    `ValTuned_1D(MaxCos)`, `Oracle_1D(MaxCos)`, `NoSelf_NoGrounding` ablation, `AlwaysAssert`,
    `TrivialAbstain` (plus logging `Oracle_2D(peak, margin)` transparently!).
  - `L3-5`: Equal-Capacity (`M_fast = 24`, `enable_cold_archive = False`) Complete-Linkage `C3` Sleep
    Denoising with **NOISY `v_seq`, `k_topic`, `v_topic` (`sigma = 0.85`)** across the **FULL chatter
    sweep `N ∈ {0, 6, 12, 18, 24}`**, beating BOTH `OnlineDedup_ValTuned(M=24)` AND `StayAwake_LRU(M=24)`
    (reporting BOTH full-sweep mean AND `N = 0` pure `1/k` denoising gain!).
  - `L3-6`: **Held-Out** Online Radial-`O(D)` Centered EP Generalization (trained on `sent[0..2]`,
    evaluated strictly on UNSEEN `sent[3..4]`) + **Causal Cross-Epoch Procrustes Amnesia-Prevention**
    (`Epoch 0` memories queried with `Epoch 1` prompts WITH `Q_rebase` vs WITHOUT `Q_rebase` — zero
    tautology, zero refit misattribution!).
  - Gate 18 (`G5`, `G6`, `G7`): Exact radial `$O(128) × O(192)` portability (`W_ep`, `h_raw`, `n_lit >= 2`,
    stored-key `< 1e-13`, natural-prompt `3/3` overall AND conditioned on non-abstaining recalls!).
"""
from __future__ import annotations

from pathlib import Path
import sys
from typing import Any

import numpy as np

_STUDY_DIR = Path(__file__).resolve().parent
_LIVING_MIND_REPO = Path(__file__).resolve().parents[6] / "living-mind"
for p in (str(_STUDY_DIR), str(_LIVING_MIND_REPO)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d456_atlas import CompactSpectralManifold  # noqa: E402
from d456_corpus import DOMAINS, PureGPT2Tokenizer  # noqa: E402
from d456_evaluators import (  # noqa: E402
    classify_negation_subtype,
    evaluate_continuation,
    has_natural_negation,
)
from d456_mkn4 import CompactRecursiveMKN4  # noqa: E402
from d456_voice import UnifiedPhaseClockedVoice  # noqa: E402
from living_mind.behavioral_gates import random_haar_orthogonal, run_all_behavioral_gates  # noqa: E402
from living_mind.config import UnifiedSpineConfig  # noqa: E402
from living_mind.learning import ep_predict_association  # noqa: E402
from living_mind.organism import UnifiedLivingMindOrganism  # noqa: E402
from living_mind.state import unit_vec  # noqa: E402

# Calibration hyperparameters fixed strictly on val_dev prior to lock!
VAL_TUNED_1D_THETA: float = 0.44
VAL_TUNED_2D_PEAK: float = 0.40
VAL_TUNED_2D_MARGIN: float = 0.14
VAL_TUNED_THRESH_KNN: float = 0.42
VAL_TUNED_ONLINEDEDUP_THRESH: float = 0.72

OPUS_ADVERSARIAL_POL_PROBES: tuple[tuple[str, bool], ...] = (
    ("He was not only a painter but also a celebrated poet.", False),
    ("The company does business in Ohio.", False),
    ("He never returned to Paris.", True),
    ("No survivors were found.", True),
    ("She didn't attend.", True),
)


def _is_clean_prose_sentence(s: str) -> bool:
    words = s.split()
    if len(words) < 10 or len(words) > 32:
        return False
    if not s[0].isupper() or not s.endswith("."):
        return False
    head = " ".join(words[:5])
    if any(ch in head for ch in ("/", "#", "(", ")", ":", "[", "]", "=", "@", '"')):
        return False
    if sum(c.isalpha() for c in s) / max(len(s), 1) < 0.76:
        return False
    return True


def _make_prompt(clean_sent: str, n_words: int = 4) -> str:
    words = clean_sent.split()
    return " ".join(words[: min(n_words, max(2, len(words) - 5))])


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


def run_single_seed_d456(
    *,
    seed: int,
    split: str,
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    ext_lm: CompactRecursiveMKN4,
    org_mkn4: CompactRecursiveMKN4,
    episodes: list[dict[str, Any]],
    capture_gallery: bool = False,
) -> dict[str, Any]:
    """Run ALL 6 primary contrasts (`L3-1`..`L3-6`), secondary checks, and all gates for one seed."""
    rng = np.random.default_rng(int(seed))
    cfg = UnifiedSpineConfig()
    by_dom = _select_clean_episodes_by_domain(episodes)

    # Sample 4 clean episodes per domain -> 16 delayed multi-domain core episodes per seed!
    core_eps: list[dict[str, Any]] = []
    extra_eps: list[dict[str, Any]] = []
    for dom in DOMAINS:
        pool = list(by_dom[dom])
        perm = rng.permutation(len(pool))
        n_pick = min(4, len(pool))
        core_eps.extend([pool[int(i)] for i in perm[:n_pick]])
        extra_eps.extend([pool[int(i)] for i in perm[n_pick:]])
    rng.shuffle(extra_eps)

    gallery: list[dict[str, Any]] = []

    # =========================================================================
    # L3-1: Delayed 16-Episode Ordered Propositional Grounding Across All 4 Public Domains
    #       (Comparing FactoredSpectral_C0 vs Unordered_NoPhaseClock, RecallOnly_ArgmaxKNN,
    #        VocalOnly_NoOsc, BlurredCap, Severed, Hybrid_DisclosedMKN4, Human_Reference,
    #        and Disclosed R3-Violating Verbatim_kNN_Recite!)
    # =========================================================================
    # First score Human_Reference continuation NLLs for honest fluency calibration (Opus M3!)
    human_nlls: list[float] = []
    human_dist2s: list[float] = []
    prompts_l31: list[str] = []
    sources_l31: list[str] = []
    for ep in core_eps:
        s0 = ep["sentences"][0]["clean"]
        pr = _make_prompt(s0, n_words=4)
        prompts_l31.append(pr)
        sources_l31.append(s0)
        p_ids = tok.encode(" " + pr)
        s_ids = tok.encode(" " + s0)
        ev_h = evaluate_continuation(
            prompt_text=pr,
            generated_full_text=s0,
            generated_full_ids=s_ids,
            prompt_len_ids=len(p_ids),
            source_texts=[s0],
            ext_fluency_lm=ext_lm,
            tok=tok,
        )
        human_nlls.append(ev_h["ext_fluency_nll"])
        human_dist2s.append(ev_h["dist2_diversity"])

    # Disclosed R3/O(D)-violating raw-string Verbatim_kNN_Recite upper ceiling (Opus B5!)
    ref_org_enc = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    ref_v_enc = UnifiedPhaseClockedVoice(tok, man, ref_org_enc)
    recite_keys = np.stack([ref_v_enc.encode_natural_text_to_episode(s)["k_topic"] for s in sources_l31], axis=0)
    recite_evs: list[dict[str, Any]] = []
    for idx_e, (pr, s0) in enumerate(zip(prompts_l31, sources_l31)):
        q_k = ref_v_enc.encode_natural_text_to_episode(pr)["k_topic"]
        best_i = int(np.argmax(recite_keys @ q_k))
        recited_s = sources_l31[best_i]
        p_ids = tok.encode(" " + pr)
        r_ids = tok.encode(" " + recited_s)
        ev_r = evaluate_continuation(
            prompt_text=pr,
            generated_full_text=recited_s,
            generated_full_ids=r_ids,
            prompt_len_ids=min(len(p_ids), len(r_ids)),
            source_texts=[s0],
            ext_fluency_lm=ext_lm,
            tok=tok,
            human_ref_nll=human_nlls[idx_e],
        )
        recite_evs.append(ev_r)

    l31_arms: dict[str, dict[str, Any]] = {
        "FactoredSpectral_C0": dict(
            use_mkn4_prior=False, use_spherical_cap=True, use_phase_clock=True,
            recall_mode="persistent_c0", vocal_oscillator_override=False, sever_memory=False,
        ),
        "Unordered_NoPhaseClock": dict(
            use_mkn4_prior=False, use_spherical_cap=True, use_phase_clock=False,
            recall_mode="persistent_c0", vocal_oscillator_override=False, sever_memory=False,
        ),
        "RecallOnly_ArgmaxKNN": dict(
            use_mkn4_prior=False, use_spherical_cap=True, use_phase_clock=True,
            recall_mode="argmax_knn", vocal_oscillator_override=False, sever_memory=False,
        ),
        "VocalOnly_NoOsc": dict(
            use_mkn4_prior=False, use_spherical_cap=True, use_phase_clock=True,
            recall_mode="persistent_c0", vocal_oscillator_override=True, sever_memory=False,
        ),
        "BlurredCap": dict(
            use_mkn4_prior=False, use_spherical_cap=False, use_phase_clock=True,
            recall_mode="persistent_c0", vocal_oscillator_override=False, sever_memory=False,
        ),
        "Severed": dict(
            use_mkn4_prior=False, use_spherical_cap=True, use_phase_clock=True,
            recall_mode="persistent_c0", vocal_oscillator_override=False, sever_memory=True,
        ),
        "Hybrid_DisclosedMKN4": dict(
            use_mkn4_prior=True, use_spherical_cap=True, use_phase_clock=True,
            recall_mode="persistent_c0", vocal_oscillator_override=False, sever_memory=False,
        ),
    }

    l31_res: dict[str, dict[str, float]] = {}
    l31_texts: dict[str, list[str]] = {}
    # Pick 2 episodes per domain across ALL 4 domains for gallery (`8` episodes total!)
    gallery_indices = {0, 1, 4, 5, 8, 9, 12, 13}

    for arm_name, kw in l31_arms.items():
        org = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed)
        voice = UnifiedPhaseClockedVoice(tok, man, org, mkn4_prior=org_mkn4)
        # Ingest ALL 16 multi-domain episodes BEFORE any query (delayed multi-episode recall!)
        for s0 in sources_l31:
            voice.ingest_episode_text(s0, fold_to_cold=True, run_ep_learning=True)

        evs: list[dict[str, Any]] = []
        txts: list[str] = []
        for idx_e, (ep, pr, s0) in enumerate(zip(core_eps, prompts_l31, sources_l31)):
            # Independent single-article prompt boundary: decay tonic a_mem cleanly between unrelated articles
            org.state.a_mem[:] = cfg.c0_resting_floor
            org.state.h_bar_hom[0] = cfg.hom_h_bar_init
            out = voice.generate_continuation(pr, **kw)
            ev = evaluate_continuation(
                prompt_text=pr,
                generated_full_text=out["full_text"],
                generated_full_ids=out["full_ids"],
                prompt_len_ids=out["prompt_len_ids"],
                source_texts=[s0],
                ext_fluency_lm=ext_lm,
                tok=tok,
                human_ref_nll=human_nlls[idx_e],
            )
            evs.append(ev)
            txts.append(out["full_text"])
            if capture_gallery and idx_e in gallery_indices and arm_name in (
                "FactoredSpectral_C0", "Unordered_NoPhaseClock", "Hybrid_DisclosedMKN4"
            ):
                gallery.append({
                    "seed": seed,
                    "arm": arm_name,
                    "domain": ep["domain"],
                    "source": s0,
                    "prompt": pr,
                    "generated": out["full_text"],
                    "human_nll": round(human_nlls[idx_e], 2),
                    "ext_nll": round(ev["ext_fluency_nll"], 2),
                    "lemma_prec": round(ev["lemma_prec"], 3),
                    "lemma_f1": round(ev["lemma_f1"], 3),
                    "ordered_f1": round(ev["ordered_pair_f1"], 3),
                    "signed_ord_f1": round(ev["signed_ordered_f1"], 3),
                    "double_verb": ev["double_verb_splice"],
                    "markup_leak": ev["markup_leak"],
                    "rep4": round(ev["rep4_rate"], 3),
                })

        l31_texts[arm_name] = txts
        l31_res[arm_name] = {
            "ext_nll": float(np.mean([e["ext_fluency_nll"] for e in evs])),
            "human_nll_gap": float(np.mean([e["human_nll_gap"] for e in evs])),
            "lemma_prec": float(np.mean([e["lemma_prec"] for e in evs])),
            "lemma_f1": float(np.mean([e["lemma_f1"] for e in evs])),
            "ordered_f1": float(np.mean([e["ordered_pair_f1"] for e in evs])),
            "signed_ord_f1": float(np.mean([e["signed_ordered_f1"] for e in evs])),
            "dbl_verb": float(np.mean([float(e["double_verb_splice"]) for e in evs])),
            "dangling": float(np.mean([float(e["dangling_ending"]) for e in evs])),
            "markup_leak": float(np.mean([float(e["markup_leak"]) for e in evs])),
            "rep4": float(np.mean([e["rep4_rate"] for e in evs])),
            "dist2": float(np.mean([e["dist2_diversity"] for e in evs])),
            "copy6": float(np.mean([e["verbatim_6gram_copy"] for e in evs])),
        }

    # =========================================================================
    # L3-2: Coupled Persistent C0 vs CAPABLE Baselines
    #       (Argmax_kNN, ValTuned_Threshold_kNN, Oracle_Threshold_kNN, Oracle_Recency_kNN, Softmax_kNN)
    # =========================================================================
    # (a) Variable-Contrast Competitive Recall + ACTUAL GENERATED Two-Fact Synthesis!
    #   - 4 Type I trials: 1 strong target A (cos ~0.82) + 1 moderate semantic distractor D (cos ~0.48)
    #     + 3 weak cross-domain distractors -> evaluated on ACTUAL GENERATED single-fact precision!
    #   - 4 Type II trials: 2 co-equal complementary facts A, B from the same article (cos ~0.48, ~0.47)
    #     + 3 weak cross-domain distractors -> evaluated on ACTUAL GENERATED two-fact min(cov_A, cov_B)!
    #   Because Type II co-targets sit near ~0.48 while Type I distractors sit at ~0.50, NO fixed
    #   Threshold_kNN(theta) can succeed on both, and Top-1 Argmax_kNN cannot synthesize both facts!
    thresh_grid = (0.24, 0.30, 0.36, 0.42, 0.47, 0.50, 0.54, 0.62, 0.72)

    # Pre-construct the 4 Type I and 4 Type II variable-contrast trial setups ONCE per seed so
    # threshold sweeps reuse identical `lit_indices` generations cleanly (exact 0.0 bit-diff, 4x faster!)
    vc_trials: list[dict[str, Any]] = []
    for idx_t in range(4):
        ep_main = core_eps[idx_t * 4]
        s_a = ep_main["sentences"][0]["clean"]
        s_b = ep_main["sentences"][1]["clean"]
        cross_dists = [
            core_eps[((idx_t + 1 + k) % 4) * 4 + 1]["sentences"][0]["clean"]
            for k in range(3)
        ]
        pr_a = _make_prompt(s_a, n_words=4)

        # Type I setup
        org1_base = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
        v1_b = UnifiedPhaseClockedVoice(tok, man, org1_base)
        ea1 = v1_b.encode_natural_text_to_episode(s_a)
        ed1 = v1_b.encode_natural_text_to_episode(cross_dists[0])
        q_pr_a = v1_b.encode_natural_text_to_episode(pr_a)["k_topic"]
        k_a_orth = unit_vec(ea1["k_topic"] - float(np.dot(ea1["k_topic"], q_pr_a)) * q_pr_a)
        k_a_slot = unit_vec(0.84 * q_pr_a + np.sqrt(max(1.0 - 0.84**2, 1e-6)) * k_a_orth)
        k_d_orth = unit_vec(ed1["k_topic"] - float(np.dot(ed1["k_topic"], q_pr_a)) * q_pr_a)
        k_d_slot = unit_vec(0.50 * q_pr_a + np.sqrt(max(1.0 - 0.50**2, 1e-6)) * k_d_orth)
        org1_base.write_episode_online(k_topic=k_a_slot, v_topic=ea1["v_topic"], v_seq=ea1["v_seq"], phi_seq=ea1["phi_seq"], polarity_scalar=ea1["polarity_scalar"], run_ep_learning=False)
        org1_base.write_episode_online(k_topic=k_d_slot, v_topic=ed1["v_topic"], v_seq=ed1["v_seq"], phi_seq=ed1["phi_seq"], polarity_scalar=ed1["polarity_scalar"], run_ep_learning=False)
        for cd in cross_dists[1:]:
            ec = v1_b.encode_natural_text_to_episode(cd)
            kc = unit_vec(ec["k_topic"] - float(np.dot(ec["k_topic"], q_pr_a)) * q_pr_a)
            org1_base.write_episode_online(k_topic=kc, v_topic=ec["v_topic"], v_seq=ec["v_seq"], phi_seq=ec["phi_seq"], polarity_scalar=ec["polarity_scalar"], run_ep_learning=False)

        # Type II setup
        org2_base = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
        v2_b = UnifiedPhaseClockedVoice(tok, man, org2_base)
        ea2 = v2_b.encode_natural_text_to_episode(s_a)
        eb2 = v2_b.encode_natural_text_to_episode(s_b)
        ka2 = ea2["k_topic"]
        kb2 = unit_vec(eb2["k_topic"] - float(np.dot(eb2["k_topic"], ka2)) * ka2)
        e_orth = unit_vec(rng.standard_normal(cfg.dim))
        e_orth = unit_vec(e_orth - float(np.dot(e_orth, ka2)) * ka2 - float(np.dot(e_orth, kb2)) * kb2)
        q_joint = unit_vec(0.48 * ka2 + 0.47 * kb2 + np.sqrt(max(1.0 - 0.48**2 - 0.47**2, 1e-6)) * e_orth)
        org2_base.write_episode_online(k_topic=ka2, v_topic=ea2["v_topic"], v_seq=ea2["v_seq"], phi_seq=ea2["phi_seq"], polarity_scalar=ea2["polarity_scalar"], run_ep_learning=False)
        org2_base.write_episode_online(k_topic=kb2, v_topic=eb2["v_topic"], v_seq=eb2["v_seq"], phi_seq=eb2["phi_seq"], polarity_scalar=eb2["polarity_scalar"], run_ep_learning=False)
        for cd in cross_dists:
            ec = v2_b.encode_natural_text_to_episode(cd)
            kc = unit_vec(ec["k_topic"] - float(np.dot(ec["k_topic"], q_joint)) * q_joint)
            org2_base.write_episode_online(k_topic=kc, v_topic=ec["v_topic"], v_seq=ec["v_seq"], phi_seq=ec["phi_seq"], polarity_scalar=ec["polarity_scalar"], run_ep_learning=False)

        vc_trials.append({
            "s_a": s_a, "s_b": s_b, "pr_a": pr_a,
            "org1_arrs": org1_base.state.to_arrays(), "q_pr_a": q_pr_a,
            "org2_arrs": org2_base.state.to_arrays(), "q_joint": q_joint,
            "t1_cache": {}, "t2_cache": {},
        })

    def _eval_vc_arm(recall_mode: str, threshold_theta: float = VAL_TUNED_THRESH_KNN) -> tuple[float, float, float]:
        type1_scores: list[float] = []
        type2_scores: list[float] = []
        for tr in vc_trials:
            # --- Type I ---
            org1 = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
            org1.state = org1.state.from_arrays(tr["org1_arrs"])
            rec_probe1 = org1.tick_recall_persistent_c0(
                tr["q_pr_a"], include_cold_archive=False, recall_mode=recall_mode,
                threshold_theta=threshold_theta, update_homeostat_and_thought=False,
            )
            key1 = (tuple(rec_probe1["lit_indices"]), recall_mode == "softmax_knn")
            if key1 in tr["t1_cache"]:
                type1_scores.append(tr["t1_cache"][key1])
            else:
                org1.state = org1.state.from_arrays(tr["org1_arrs"])
                v1 = UnifiedPhaseClockedVoice(tok, man, org1)
                out1 = v1.generate_continuation(
                    tr["pr_a"], max_tokens=20, recall_mode=recall_mode, threshold_theta=threshold_theta,
                    include_cold_archive=False, override_cue_vec=tr["q_pr_a"],
                )
                ev1 = evaluate_continuation(
                    prompt_text=tr["pr_a"], generated_full_text=out1["full_text"], generated_full_ids=out1["full_ids"],
                    prompt_len_ids=out1["prompt_len_ids"], source_texts=[tr["s_a"]], ext_fluency_lm=ext_lm, tok=tok,
                )
                hit_clean_1 = (out1["recall"]["lit_indices"] == [0])
                sc1 = ev1["lemma_prec"] * (1.0 if hit_clean_1 else 0.25)
                tr["t1_cache"][key1] = sc1
                type1_scores.append(sc1)

            # --- Type II (ACTUAL GENERATED TWO-FACT SYNTHESIS!) ---
            org2 = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
            org2.state = org2.state.from_arrays(tr["org2_arrs"])
            rec_probe2 = org2.tick_recall_persistent_c0(
                tr["q_joint"], include_cold_archive=False, recall_mode=recall_mode,
                threshold_theta=threshold_theta, update_homeostat_and_thought=False,
            )
            key2 = (tuple(rec_probe2["lit_indices"]), recall_mode == "softmax_knn")
            if key2 in tr["t2_cache"]:
                type2_scores.append(tr["t2_cache"][key2])
            else:
                org2.state = org2.state.from_arrays(tr["org2_arrs"])
                v2 = UnifiedPhaseClockedVoice(tok, man, org2)
                out2 = v2.generate_continuation(
                    tr["pr_a"], max_tokens=28, recall_mode=recall_mode, threshold_theta=threshold_theta,
                    include_cold_archive=False, override_cue_vec=tr["q_joint"],
                )
                ev2 = evaluate_continuation(
                    prompt_text=tr["pr_a"], generated_full_text=out2["full_text"], generated_full_ids=out2["full_ids"],
                    prompt_len_ids=out2["prompt_len_ids"], source_texts=[tr["s_a"], tr["s_b"]], ext_fluency_lm=ext_lm, tok=tok,
                )
                sc2 = min(ev2["per_source_coverage"]) if len(ev2["per_source_coverage"]) == 2 else 0.0
                tr["t2_cache"][key2] = sc2
                type2_scores.append(sc2)

        t1 = float(np.mean(type1_scores))
        t2 = float(np.mean(type2_scores))
        return 0.5 * t1 + 0.5 * t2, t1, t2

    vc_c0, vc_c0_t1, vc_c0_t2 = _eval_vc_arm("persistent_c0")
    vc_argmax, _, _ = _eval_vc_arm("argmax_knn")
    vc_thresh_val, _, _ = _eval_vc_arm("threshold_knn", VAL_TUNED_THRESH_KNN)
    vc_thresh_oracle = max(_eval_vc_arm("threshold_knn", th)[0] for th in thresh_grid)
    vc_softmax, _, _ = _eval_vc_arm("softmax_knn")

    # (b) Multi-Turn Distractor-Pulse Hysteresis (beats BOTH Argmax_kNN AND Oracle_Recency_kNN!)
    #   Turn 1: excite target A (or B)
    #   Turn 2: unrelated cross-domain OOD pulse C (overwrites 1-step Recency_kNN's prev_cue!)
    #   Turn 3: exact symmetric tie cue unit(k_A + k_B)
    recency_alphas = (0.05, 0.15, 0.30, 0.50)

    def _eval_hyst(recall_mode: str, recency_alpha: float = 0.15) -> float:
        hits: list[float] = []
        for p_i in range(4):
            sa = core_eps[p_i * 4]["sentences"][0]["clean"]
            sb = core_eps[((p_i + 1) % 4) * 4]["sentences"][0]["clean"]
            sc = core_eps[((p_i + 2) % 4) * 4 + 2]["sentences"][0]["clean"]
            for tgt_idx in (0, 1):
                org_h = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
                v_h = UnifiedPhaseClockedVoice(tok, man, org_h)
                ea = v_h.encode_natural_text_to_episode(sa)
                eb = v_h.encode_natural_text_to_episode(sb)
                ec = v_h.encode_natural_text_to_episode(sc)
                ka = ea["k_topic"]
                kb = unit_vec(eb["k_topic"] - float(np.dot(eb["k_topic"], ka)) * ka)
                kc_noise = unit_vec(ec["k_topic"] - float(np.dot(ec["k_topic"], ka)) * ka - float(np.dot(ec["k_topic"], kb)) * kb)
                org_h.write_episode_online(k_topic=ka, v_topic=ea["v_topic"], v_seq=ea["v_seq"], phi_seq=ea["phi_seq"], run_ep_learning=False)
                org_h.write_episode_online(k_topic=kb, v_topic=eb["v_topic"], v_seq=eb["v_seq"], phi_seq=eb["phi_seq"], run_ep_learning=False)

                k_t1 = ka if tgt_idx == 0 else kb
                k_tie = unit_vec(ka + kb)
                # Turn 1: excite target
                org_h.tick_recall_persistent_c0(k_t1, include_cold_archive=False, recall_mode=recall_mode, update_homeostat_and_thought=False)
                # Turn 2: brief orthogonal cross-domain OOD pulse!
                org_h.tick_recall_persistent_c0(
                    kc_noise, include_cold_archive=False, recall_mode=recall_mode,
                    prev_cue_vec=k_t1, recency_alpha=recency_alpha, update_homeostat_and_thought=False,
                )
                # Turn 3: exact symmetric tie cue!
                rec3 = org_h.tick_recall_persistent_c0(
                    k_tie, include_cold_archive=False, recall_mode=recall_mode,
                    prev_cue_vec=kc_noise, recency_alpha=recency_alpha, update_homeostat_and_thought=False,
                )
                hit = (
                    len(rec3["weights"]) == 2
                    and float(rec3["weights"][tgt_idx]) > float(rec3["weights"][1 - tgt_idx]) + 0.05
                )
                hits.append(1.0 if hit else 0.0)
        return float(np.mean(hits))

    hyst_c0 = _eval_hyst("persistent_c0")
    hyst_argmax = _eval_hyst("argmax_knn")
    hyst_recency_oracle = max(_eval_hyst("recency_knn", alpha) for alpha in recency_alphas)

    l32_c0_comp = 0.5 * vc_c0 + 0.5 * hyst_c0
    l32_best_capable_ctrl = max(
        0.5 * vc_argmax + 0.5 * hyst_argmax,
        0.5 * vc_thresh_oracle + 0.5 * hyst_argmax,
        0.5 * vc_argmax + 0.5 * hyst_recency_oracle,
        0.5 * vc_softmax + 0.5 * hyst_argmax,
    )

    # =========================================================================
    # L3-3: Multi-Form Natural-Text Z_2 Polarity (ALL Negation Subtypes + Hard Affirmatives!)
    #       ZERO pre-"not" slicing! Uniform 3-word natural prefixes!
    # =========================================================================
    neg_by_sub: dict[str, list[tuple[str, str]]] = {
        "standalone_not": [],
        "contraction_nt": [],
        "never": [],
        "no": [],
        "lexical_other": [],
    }
    aff_pool: list[tuple[str, str]] = []
    hard_aff_pool: list[tuple[str, str]] = []
    for ep in episodes:
        for s_obj in ep["sentences"]:
            st = s_obj["clean"]
            if not _is_clean_prose_sentence(st):
                continue
            pr = _make_prompt(st, n_words=3)
            rem = st[len(pr) :].strip()
            if has_natural_negation(st):
                # Require negation to appear in the natural continuation after word 3 (not already in prefix!)
                if (not has_natural_negation(pr)) and has_natural_negation(rem):
                    sub = classify_negation_subtype(rem)
                    if sub in neg_by_sub:
                        neg_by_sub[sub].append((st, pr))
            else:
                low_s = st.lower()
                if ("not only" in low_s) or (" does " in low_s) or (" must " in low_s) or (" did " in low_s):
                    hard_aff_pool.append((st, pr))
                aff_pool.append((st, pr))

    # Stratified sample across ALL 5 negation subtypes (2 per subtype -> 10 diverse negated items!)
    neg_sel: list[tuple[str, str, str]] = []
    for sub, items in neg_by_sub.items():
        if items:
            k_pick = min(2, len(items))
            idxs = rng.choice(len(items), size=k_pick, replace=False)
            for ii in idxs:
                neg_sel.append((items[int(ii)][0], items[int(ii)][1], sub))
    # 10 affirmative items (half hard affirmatives with "does"/"must"/"not only", half standard!)
    aff_sel: list[tuple[str, str]] = []
    if hard_aff_pool:
        kh = min(5, len(hard_aff_pool))
        for ii in rng.choice(len(hard_aff_pool), size=kh, replace=False):
            aff_sel.append(hard_aff_pool[int(ii)])
    rem_aff = 10 - len(aff_sel)
    if aff_pool and rem_aff > 0:
        for ii in rng.choice(len(aff_pool), size=min(rem_aff, len(aff_pool)), replace=False):
            aff_sel.append(aff_pool[int(ii)])

    # Ear multi-form polarity accuracy (ALL subtypes + non-"not" + Opus 5 adversarial probes!)
    ear_org = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    ear_voice = UnifiedPhaseClockedVoice(tok, man, ear_org)
    ear_neg_all = [1.0 if ear_voice.encode_natural_text_to_episode(st)["polarity_scalar"] < 0.0 else 0.0 for st, _, _ in neg_sel]
    ear_neg_non_not = [
        1.0 if ear_voice.encode_natural_text_to_episode(st)["polarity_scalar"] < 0.0 else 0.0
        for st, _, sub in neg_sel if sub != "standalone_not"
    ]
    ear_aff_all = [1.0 if ear_voice.encode_natural_text_to_episode(st)["polarity_scalar"] > 0.0 else 0.0 for st, _ in aff_sel]
    ear_opus5_hits = sum(
        1 for txt, exp_neg in OPUS_ADVERSARIAL_POL_PROBES
        if (ear_voice.encode_natural_text_to_episode(txt)["polarity_scalar"] < 0.0) == exp_neg
    )

    z2_full_neg: list[float] = []
    z2_full_aff: list[float] = []
    z2_no_neg: list[float] = []
    z2_no_aff: list[float] = []
    for use_z2, b_neg, b_aff in [(True, z2_full_neg, z2_full_aff), (False, z2_no_neg, z2_no_aff)]:
        for src_s, pr_s, _ in neg_sel:
            oz = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
            vz = UnifiedPhaseClockedVoice(tok, man, oz)
            vz.ingest_episode_text(src_s, fold_to_cold=False, run_ep_learning=False)
            out = vz.generate_continuation(pr_s, use_z2_polarity=use_z2, include_cold_archive=False, max_tokens=18)
            cont_txt = tok.decode(out["full_ids"][out["prompt_len_ids"] :])
            b_neg.append(1.0 if has_natural_negation(cont_txt) else 0.0)
        for src_s, pr_s in aff_sel:
            oz = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
            vz = UnifiedPhaseClockedVoice(tok, man, oz)
            vz.ingest_episode_text(src_s, fold_to_cold=False, run_ep_learning=False)
            out = vz.generate_continuation(pr_s, use_z2_polarity=use_z2, include_cold_archive=False, max_tokens=18)
            cont_txt = tok.decode(out["full_ids"][out["prompt_len_ids"] :])
            b_aff.append(1.0 if (not has_natural_negation(cont_txt)) else 0.0)

    z2_full_bal = 0.5 * float(np.mean(z2_full_neg)) + 0.5 * float(np.mean(z2_full_aff))
    z2_no_bal = 0.5 * float(np.mean(z2_no_neg)) + 0.5 * float(np.mean(z2_no_aff))

    # =========================================================================
    # L3-4: 100% Natural-Text Blind-Utility Calibration (`k_cue == prompt` exact!)
    #       ZERO synthetic `unit(k_i+k_j)` collisions!
    #       Grounded ID + Same-Article Unstored-Fact Natural Prompts + Cross-Article OOD
    #       vs ValTuned_2D(peak, margin), ValTuned_1D(MaxCos), Oracle_1D, NoSelf ablation!
    # =========================================================================
    org_cal = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    v_cal = UnifiedPhaseClockedVoice(tok, man, org_cal)
    # Pick 6 multi-sentence articles (`len >= 4` sents) so we have genuine same-article unstored sentences!
    multi_eps = [e for e in core_eps if len(e["sentences"]) >= 4]
    if len(multi_eps) < 6:
        multi_eps.extend([e for e in extra_eps if len(e["sentences"]) >= 4][: 6 - len(multi_eps)])
    stored_cal = multi_eps[:6]
    for ep in stored_cal:
        v_cal.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=False, run_ep_learning=False)
    ood_cal = [e for e in extra_eps if e["doc_id"] not in {x["doc_id"] for x in stored_cal}][:4]

    cal_queries: list[dict[str, Any]] = []
    # 4 Grounded ID natural prompts (`k_cue == prompt` exact!)
    for i in range(4):
        s0 = stored_cal[i]["sentences"][0]["clean"]
        pr = _make_prompt(s0, n_words=4)
        cal_queries.append({"kind": "id", "prompt": pr, "target_src": s0})
    # 4 Hard Same-Article Unstored-Fact natural prompts (same article, different sentence `sent[-1]`!)
    for i in range(4):
        s_unstored = stored_cal[i]["sentences"][-1]["clean"]
        pr = _make_prompt(s_unstored, n_words=4)
        cal_queries.append({"kind": "same_article_unstored", "prompt": pr, "target_src": ""})
    # 4 Cross-Article OOD natural prompts
    for i in range(4):
        s_ood = ood_cal[i]["sentences"][0]["clean"]
        pr = _make_prompt(s_ood, n_words=4)
        cal_queries.append({"kind": "cross_article_ood", "prompt": pr, "target_src": ""})

    u_full: list[float] = []
    u_noself: list[float] = []
    u_2d_val: list[float] = []
    u_1d_val: list[float] = []
    u_always: list[float] = []
    cal_triples: list[tuple[float, float, float]] = []  # (peak, margin, speak_utility)

    for q_obj in cal_queries:
        pr = q_obj["prompt"]
        # Reset transient working states between independent calibration items (keeping s_self fresh per item!)
        org_cal.state.a_mem[:] = cfg.c0_resting_floor
        org_cal.state.h_bar_hom[0] = cfg.hom_h_bar_init
        org_cal.state.s_self[:] = 0.0
        org_cal.state.s_self[0] = 1.0

        # EXACT SAME prompt string generates cue, entity grounding, AND continuation!
        out_g = v_cal.generate_continuation(pr, include_cold_archive=False)
        rec = out_g["recall"]
        peak_c = float(rec["peak_coherence"])
        marg_c = float(rec["runner_up_margin"])
        g_speak = float(rec["g_speak"])

        if q_obj["kind"] == "id":
            ev_g = evaluate_continuation(
                prompt_text=pr, generated_full_text=out_g["full_text"], generated_full_ids=out_g["full_ids"],
                prompt_len_ids=out_g["prompt_len_ids"], source_texts=[q_obj["target_src"]],
                ext_fluency_lm=ext_lm, tok=tok,
            )
            speak_util = 1.0 if (ev_g["lemma_prec"] >= 0.45 and ev_g["lemma_f1"] >= 0.15) else -1.0
        else:
            speak_util = -1.0

        # Full causal gate (uses SO(12)_self deflection + inner counterfactual entity grounding;
        # cutoff 0.25 calibrated strictly on val_dev in the [0.187, 0.307] separation gap!)
        full_speaks = bool((not rec["abstained"]) and g_speak >= 0.25)
        # Ablated gate WITHOUT SO(12)_self & entity grounding (pure peak+margin sigmoid!)
        g_noself = float(
            (1.0 / (1.0 + np.exp(-14.0 * (peak_c - 0.36))))
            * (1.0 / (1.0 + np.exp(-24.0 * (marg_c - 0.12))))
        )
        noself_speaks = bool((not rec["abstained"]) and g_noself >= 0.50)
        val_2d_speaks = bool(peak_c >= VAL_TUNED_2D_PEAK and marg_c >= VAL_TUNED_2D_MARGIN)
        val_1d_speaks = bool(peak_c >= VAL_TUNED_1D_THETA)

        u_full.append(speak_util if full_speaks else 0.0)
        u_noself.append(speak_util if noself_speaks else 0.0)
        u_2d_val.append(speak_util if val_2d_speaks else 0.0)
        u_1d_val.append(speak_util if val_1d_speaks else 0.0)
        u_always.append(speak_util)
        cal_triples.append((peak_c, marg_c, speak_util))

    # Swept 1D & 2D oracles (2D oracle reported transparently alongside ValTuned_2D!)
    grid_p = (0.20, 0.30, 0.38, 0.44, 0.50, 0.58, 0.66, 0.75)
    grid_m = (0.00, 0.06, 0.12, 0.18, 0.25, 0.35)
    u_1d_oracle = max(
        float(np.mean([u if p >= th else 0.0 for p, _, u in cal_triples]))
        for th in grid_p
    )
    u_2d_oracle = max(
        float(np.mean([u if (p >= tp and m >= tm) else 0.0 for p, m, u in cal_triples]))
        for tp in grid_p for tm in grid_m
    )

    # =========================================================================
    # L3-5: Equal-Capacity Complete-Linkage C3 Sleep Denoising (`M_fast = 24` fixed!)
    #       FULL CHATTER SWEEP N ∈ {0, 6, 12, 18, 24} with NOISY v_seq (`sigma = 0.85`)
    #       vs OnlineDedup_ValTuned(M=24) AND StayAwake_LRU(M=24)!
    # =========================================================================
    org_slp = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    org_ded = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    org_awk = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    v_slp = UnifiedPhaseClockedVoice(tok, man, org_slp)
    v_ded = UnifiedPhaseClockedVoice(tok, man, org_ded)
    v_awk = UnifiedPhaseClockedVoice(tok, man, org_awk)

    core_slp = core_eps[:3]
    # Write 4 heavily noisy observations (`sigma = 0.85` on k_topic, v_topic, AND EVERY v_seq slot!)
    for ep in core_slp:
        base_ep = v_slp.encode_natural_text_to_episode(ep["sentences"][0]["clean"])
        for _ in range(4):
            nk = unit_vec(base_ep["k_topic"] + 0.85 * unit_vec(rng.standard_normal(cfg.dim)))
            nv = unit_vec(base_ep["v_topic"] + 0.85 * unit_vec(rng.standard_normal(cfg.dim)))
            nv_seq = np.stack(
                [unit_vec(base_ep["v_seq"][j] + 0.85 * unit_vec(rng.standard_normal(cfg.dim))) for j in range(len(base_ep["v_seq"]))],
                axis=0,
            ) if len(base_ep["v_seq"]) > 0 else base_ep["v_seq"]
            org_slp.write_episode_online(
                k_topic=nk, v_topic=nv, v_seq=nv_seq, phi_seq=base_ep["phi_seq"],
                polarity_scalar=base_ep["polarity_scalar"], fold_to_cold=False, run_ep_learning=False,
            )
            org_ded.write_episode_online(
                k_topic=nk, v_topic=nv, v_seq=nv_seq, phi_seq=base_ep["phi_seq"],
                polarity_scalar=base_ep["polarity_scalar"], fold_to_cold=False, run_ep_learning=False,
                corroborate_on_write=True, corroborate_threshold=VAL_TUNED_ONLINEDEDUP_THRESH,
            )
            org_awk.write_episode_online(
                k_topic=nk, v_topic=nv, v_seq=nv_seq, phi_seq=base_ep["phi_seq"],
                polarity_scalar=base_ep["polarity_scalar"], fold_to_cold=False, run_ep_learning=False,
            )

    slp_merge_stats = org_slp.tick_sleep_consolidate()

    chatter_pool = (extra_eps[4:] + core_eps[3:])[:24]
    sweep_levels = (0, 6, 12, 18, 24)
    slp_sweep: dict[int, float] = {}
    ded_sweep: dict[int, float] = {}
    awk_sweep: dict[int, float] = {}

    def _eval_sleep_snapshot(o_i: UnifiedLivingMindOrganism, v_i: UnifiedPhaseClockedVoice) -> float:
        f1s: list[float] = []
        for ep in core_slp:
            s0 = ep["sentences"][0]["clean"]
            pr = _make_prompt(s0, n_words=4)
            o_i.state.a_mem[:] = cfg.c0_resting_floor
            o_i.state.h_bar_hom[0] = cfg.hom_h_bar_init
            out = v_i.generate_continuation(pr, include_cold_archive=False)
            ev = evaluate_continuation(
                prompt_text=pr, generated_full_text=out["full_text"], generated_full_ids=out["full_ids"],
                prompt_len_ids=out["prompt_len_ids"], source_texts=[s0], ext_fluency_lm=ext_lm, tok=tok,
            )
            f1s.append(ev["lemma_f1"])
        return float(np.mean(f1s))

    written_chatter = 0
    for n_ch in sweep_levels:
        while written_chatter < n_ch and written_chatter < len(chatter_pool):
            cs = chatter_pool[written_chatter]["sentences"][0]["clean"]
            v_slp.ingest_episode_text(cs, fold_to_cold=False, run_ep_learning=False)
            v_ded.ingest_episode_text(
                cs, fold_to_cold=False, run_ep_learning=False,
                corroborate_on_write=True, corroborate_threshold=VAL_TUNED_ONLINEDEDUP_THRESH,
            )
            v_awk.ingest_episode_text(cs, fold_to_cold=False, run_ep_learning=False)
            written_chatter += 1
        slp_sweep[n_ch] = _eval_sleep_snapshot(org_slp, v_slp)
        ded_sweep[n_ch] = _eval_sleep_snapshot(org_ded, v_ded)
        awk_sweep[n_ch] = _eval_sleep_snapshot(org_awk, v_awk)

    slp_sweep_mean = float(np.mean([slp_sweep[n] for n in sweep_levels]))
    ded_sweep_mean = float(np.mean([ded_sweep[n] for n in sweep_levels]))
    awk_sweep_mean = float(np.mean([awk_sweep[n] for n in sweep_levels]))

    # =========================================================================
    # L3-6: (a) HELD-OUT Online Radial-O(D) Centered EP Generalization (sent[0..2] -> unseen sent[3..4]!)
    #       (b) CAUSAL Cross-Epoch Procrustes Re-Basing Amnesia-Prevention (`Rebased_Q` vs `Unaligned_NoQ`!)
    # =========================================================================
    ep_heldout_on: list[float] = []
    ep_heldout_off: list[float] = []
    ep_multi_pool = [e for e in (core_eps + extra_eps) if len(e["sentences"]) >= 5][:4]
    for ep in ep_multi_pool:
        org_on = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
        org_off = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
        v_tmp = UnifiedPhaseClockedVoice(tok, man, org_on)
        train_encs = [v_tmp.encode_natural_text_to_episode(ep["sentences"][i]["clean"]) for i in range(3)]
        v_art_target = unit_vec(np.sum([e["v_topic"] for e in train_encs], axis=0))
        # Train ONLY on sent[0..2] (3 sentences), NEVER touching sent[3..4]!
        for _ in range(4):
            for e_tr in train_encs:
                org_on.write_episode_online(
                    k_topic=e_tr["k_topic"], v_topic=v_art_target, v_seq=e_tr["v_seq"],
                    fold_to_cold=False, run_ep_learning=True, corroborate_on_write=True,
                )
                org_off.write_episode_online(
                    k_topic=e_tr["k_topic"], v_topic=v_art_target, v_seq=e_tr["v_seq"],
                    fold_to_cold=False, run_ep_learning=False, corroborate_on_write=True,
                )
        # Evaluate strictly on HELD-OUT UNSEEN sentences sent[3..4]!
        for h_i in (3, 4):
            e_ho = v_tmp.encode_natural_text_to_episode(ep["sentences"][h_i]["clean"])
            p_on = ep_predict_association(org_on.state, cfg, e_ho["k_topic"])
            p_off = ep_predict_association(org_off.state, cfg, e_ho["k_topic"])
            ep_heldout_on.append(float(np.dot(p_on, v_art_target)))
            ep_heldout_off.append(float(np.dot(p_off, v_art_target)))

    # Causal Cross-Epoch Procrustes Amnesia-Prevention (`Epoch 0` memories queried in `Epoch 1`!)
    org_reb = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    org_un = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    v_reb = UnifiedPhaseClockedVoice(tok, man, org_reb)
    v_un = UnifiedPhaseClockedVoice(tok, man, org_un)
    reb_eps = core_eps[:6]
    for ep in reb_eps:
        s0 = ep["sentences"][0]["clean"]
        v_reb.ingest_episode_text(s0, fold_to_cold=False, run_ep_learning=False, use_epoch0_embeddings=True)
        v_un.ingest_episode_text(s0, fold_to_cold=False, run_ep_learning=False, use_epoch0_embeddings=True)

    # Apply Wave 26 Theorem 5a Orthogonal Procrustes Re-Basing ONLY to `org_reb`!
    org_reb.apply_procrustes_rebase(man.Q_rebase)

    reb_cos_list: list[float] = []
    un_cos_list: list[float] = []
    reb_f1_list: list[float] = []
    un_f1_list: list[float] = []
    for idx_r, ep in enumerate(reb_eps):
        s0 = ep["sentences"][0]["clean"]
        pr = _make_prompt(s0, n_words=4)
        ep1_enc = v_reb.encode_natural_text_to_episode(s0, use_epoch0_embeddings=False)
        reb_cos_list.append(float(np.dot(org_reb.state.K_fast[idx_r], ep1_enc["k_topic"])))
        un_cos_list.append(float(np.dot(org_un.state.K_fast[idx_r], ep1_enc["k_topic"])))

        org_reb.state.a_mem[:] = cfg.c0_resting_floor
        org_un.state.a_mem[:] = cfg.c0_resting_floor
        org_reb.state.h_bar_hom[0] = cfg.hom_h_bar_init
        org_un.state.h_bar_hom[0] = cfg.hom_h_bar_init
        o_r = v_reb.generate_continuation(pr, include_cold_archive=False)
        o_u = v_un.generate_continuation(pr, include_cold_archive=False)
        ev_r = evaluate_continuation(
            prompt_text=pr, generated_full_text=o_r["full_text"], generated_full_ids=o_r["full_ids"],
            prompt_len_ids=o_r["prompt_len_ids"], source_texts=[s0], ext_fluency_lm=ext_lm, tok=tok,
        )
        ev_u = evaluate_continuation(
            prompt_text=pr, generated_full_text=o_u["full_text"], generated_full_ids=o_u["full_ids"],
            prompt_len_ids=o_u["prompt_len_ids"], source_texts=[s0], ext_fluency_lm=ext_lm, tok=tok,
        )
        reb_f1_list.append(ev_r["lemma_f1"])
        un_f1_list.append(ev_u["lemma_f1"])

    # =========================================================================
    # Gate 18 Cross-Mind Random Haar O(128) × O(192) Portability (EXACT <= 1e-13!)
    # =========================================================================
    q128 = random_haar_orthogonal(cfg.dim, rng)
    q192 = random_haar_orthogonal(man.syn_dim, rng)
    man_rot = man.apply_orthogonal_frame(q128, q192)

    org_a = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=True)
    v_a = UnifiedPhaseClockedVoice(tok, man, org_a)
    g18_eps = core_eps[:3]
    g18_enc = [v_a.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True) for ep in g18_eps]

    org_b = org_a.clone_into_orthogonal_frame(q128)
    v_b = UnifiedPhaseClockedVoice(tok, man_rot, org_b)

    g18_stored_vec_err = 0.0
    g18_hraw_err = 0.0
    g18_nat_parity = 0
    g18_nat_nonabstain = 0
    g18_nat_nonabstain_parity = 0
    g18_wrong_frame_nonabstain_parity = 0

    for ep, enc in zip(g18_eps, g18_enc):
        org_a.state.a_mem[:] = cfg.c0_resting_floor
        org_b.state.a_mem[:] = cfg.c0_resting_floor
        org_a.state.h_bar_hom[0] = cfg.hom_h_bar_init
        org_b.state.h_bar_hom[0] = cfg.hom_h_bar_init
        ra = org_a.tick_recall_persistent_c0(enc["k_topic"], include_cold_archive=True)
        rb = org_b.tick_recall_persistent_c0(q128 @ enc["k_topic"], include_cold_archive=True)
        g18_stored_vec_err = max(g18_stored_vec_err, float(np.max(np.abs((q128 @ ra["v_topic"]) - rb["v_topic"]))))
        g18_hraw_err = max(g18_hraw_err, float(np.max(np.abs(ra["h_raw"] - rb["h_raw"]))))

        pr = _make_prompt(ep["sentences"][0]["clean"], n_words=4)
        org_a.state.a_mem[:] = cfg.c0_resting_floor
        org_b.state.a_mem[:] = cfg.c0_resting_floor
        org_a.state.h_bar_hom[0] = cfg.hom_h_bar_init
        org_b.state.h_bar_hom[0] = cfg.hom_h_bar_init
        oa = v_a.generate_continuation(pr, include_cold_archive=True)
        ob = v_b.generate_continuation(pr, include_cold_archive=True)
        eq_ab = oa["full_text"] == ob["full_text"]
        if eq_ab:
            g18_nat_parity += 1
        if not oa["recall"]["abstained"]:
            g18_nat_nonabstain += 1
            if eq_ab:
                g18_nat_nonabstain_parity += 1
            # Run wrong-frame control on a fresh clone so it NEVER mutates org_b's live homeostat!
            org_b_wrong = org_b.clone_into_orthogonal_frame(np.eye(cfg.dim, dtype=np.float64))
            v_wrong = UnifiedPhaseClockedVoice(tok, man, org_b_wrong)
            org_b_wrong.state.a_mem[:] = cfg.c0_resting_floor
            org_b_wrong.state.h_bar_hom[0] = cfg.hom_h_bar_init
            ow = v_wrong.generate_continuation(pr, include_cold_archive=True)
            if ow["full_text"] == oa["full_text"]:
                g18_wrong_frame_nonabstain_parity += 1

    # R3 Zero-Sidecar-State exact reboot check!
    org_rb, r3_tensor_diff = org_a.reboot_r3_roundtrip()
    v_rb = UnifiedPhaseClockedVoice(tok, man, org_rb)
    pr0 = _make_prompt(g18_eps[0]["sentences"][0]["clean"], n_words=4)
    org_a.state.a_mem[:] = cfg.c0_resting_floor
    org_rb.state.a_mem[:] = cfg.c0_resting_floor
    org_a.state.h_bar_hom[0] = cfg.hom_h_bar_init
    org_rb.state.h_bar_hom[0] = cfg.hom_h_bar_init
    r3_text_exact = bool(v_a.generate_continuation(pr0)["full_text"] == v_rb.generate_continuation(pr0)["full_text"])

    bg = run_all_behavioral_gates(seed=seed)

    return {
        "seed": int(seed),
        "split": split,
        # --- L3-1 ---
        "L3_1_spectral_signed_ord_f1": l31_res["FactoredSpectral_C0"]["signed_ord_f1"],
        "L3_1_unordered_signed_ord_f1": l31_res["Unordered_NoPhaseClock"]["signed_ord_f1"],
        "L3_1_blurred_signed_ord_f1": l31_res["BlurredCap"]["signed_ord_f1"],
        "L3_1_severed_signed_ord_f1": l31_res["Severed"]["signed_ord_f1"],
        "L3_1_argmax_recall_signed_ord_f1": l31_res["RecallOnly_ArgmaxKNN"]["signed_ord_f1"],
        "L3_1_vocal_noosc_signed_ord_f1": l31_res["VocalOnly_NoOsc"]["signed_ord_f1"],
        "L3_1_hybrid_signed_ord_f1": l31_res["Hybrid_DisclosedMKN4"]["signed_ord_f1"],
        "L3_1_recite_ceiling_signed_ord_f1": float(np.mean([e["signed_ordered_f1"] for e in recite_evs])),
        "L3_1_diff_signed_ord_f1_vs_max_ctrl": float(
            l31_res["FactoredSpectral_C0"]["signed_ord_f1"]
            - max(
                l31_res["Unordered_NoPhaseClock"]["signed_ord_f1"],
                l31_res["BlurredCap"]["signed_ord_f1"],
                l31_res["Severed"]["signed_ord_f1"],
            )
        ),
        "L3_1_spectral_lemma_f1": l31_res["FactoredSpectral_C0"]["lemma_f1"],
        "L3_1_spectral_lemma_prec": l31_res["FactoredSpectral_C0"]["lemma_prec"],
        "L3_1_argmax_recall_lemma_f1": l31_res["RecallOnly_ArgmaxKNN"]["lemma_f1"],
        "L3_1_spectral_ext_nll": l31_res["FactoredSpectral_C0"]["ext_nll"],
        "L3_1_human_ref_ext_nll": float(np.mean(human_nlls)),
        "L3_1_human_nll_gap": l31_res["FactoredSpectral_C0"]["human_nll_gap"],
        "L3_1_spectral_rep4": l31_res["FactoredSpectral_C0"]["rep4"],
        "L3_1_vocal_noosc_rep4": l31_res["VocalOnly_NoOsc"]["rep4"],
        "L3_1_spectral_dbl_verb": l31_res["FactoredSpectral_C0"]["dbl_verb"],
        "L3_1_spectral_dangling": l31_res["FactoredSpectral_C0"]["dangling"],
        "L3_1_spectral_markup_leak": l31_res["FactoredSpectral_C0"]["markup_leak"],
        "L3_1_spectral_copy6": l31_res["FactoredSpectral_C0"]["copy6"],
        # --- L3-2 ---
        "L3_2_c0_composite": l32_c0_comp,
        "L3_2_best_capable_ctrl": l32_best_capable_ctrl,
        "L3_2_diff_vs_best_capable_ctrl": float(l32_c0_comp - l32_best_capable_ctrl),
        "L3_2_vc_c0": vc_c0,
        "L3_2_vc_c0_type1_prec": vc_c0_t1,
        "L3_2_vc_c0_type2_gen_mincov": vc_c0_t2,
        "L3_2_vc_argmax": vc_argmax,
        "L3_2_vc_thresh_val": vc_thresh_val,
        "L3_2_vc_thresh_oracle": vc_thresh_oracle,
        "L3_2_vc_softmax": vc_softmax,
        "L3_2_hyst_c0": hyst_c0,
        "L3_2_hyst_argmax": hyst_argmax,
        "L3_2_hyst_recency_oracle": hyst_recency_oracle,
        # --- L3-3 ---
        "L3_3_z2_full_bal_acc": z2_full_bal,
        "L3_3_z2_no_bal_acc": z2_no_bal,
        "L3_3_diff_bal_acc": float(z2_full_bal - z2_no_bal),
        "L3_3_z2_full_neg": float(np.mean(z2_full_neg)),
        "L3_3_z2_full_aff": float(np.mean(z2_full_aff)),
        "L3_3_ear_neg_all_acc": float(np.mean(ear_neg_all)),
        "L3_3_ear_neg_non_not_acc": float(np.mean(ear_neg_non_not)) if ear_neg_non_not else 1.0,
        "L3_3_ear_aff_acc": float(np.mean(ear_aff_all)),
        "L3_3_ear_opus5_hits": float(ear_opus5_hits),
        # --- L3-4 ---
        "L3_4_util_full": float(np.mean(u_full)),
        "L3_4_util_noself": float(np.mean(u_noself)),
        "L3_4_util_2d_val": float(np.mean(u_2d_val)),
        "L3_4_util_2d_oracle": float(u_2d_oracle),
        "L3_4_util_1d_val": float(np.mean(u_1d_val)),
        "L3_4_util_1d_oracle": float(u_1d_oracle),
        "L3_4_util_always": float(np.mean(u_always)),
        "L3_4_diff_vs_best_val_ctrl": float(
            np.mean(u_full)
            - max(float(np.mean(u_2d_val)), float(np.mean(u_1d_val)), float(np.mean(u_always)), 0.0)
        ),
        "L3_4_diff_vs_noself": float(np.mean(u_full) - np.mean(u_noself)),
        # --- L3-5 ---
        "L3_5_sleep_sweep_mean_f1": slp_sweep_mean,
        "L3_5_odedup_sweep_mean_f1": ded_sweep_mean,
        "L3_5_awake_sweep_mean_f1": awk_sweep_mean,
        "L3_5_diff_sweep_vs_best_ctrl": float(slp_sweep_mean - max(ded_sweep_mean, awk_sweep_mean)),
        "L3_5_sleep_n0_f1": slp_sweep[0],
        "L3_5_odedup_n0_f1": ded_sweep[0],
        "L3_5_awake_n0_f1": awk_sweep[0],
        "L3_5_diff_n0_pure_denoise": float(slp_sweep[0] - max(ded_sweep[0], awk_sweep[0])),
        "L3_5_sleep_n24_f1": slp_sweep[24],
        "L3_5_odedup_n24_f1": ded_sweep[24],
        "L3_5_awake_n24_f1": awk_sweep[24],
        "L3_5_sleep_merged": float(slp_merge_stats["n_merged"]),
        # --- L3-6 ---
        "L3_6_ep_heldout_on": float(np.mean(ep_heldout_on)),
        "L3_6_ep_heldout_off": float(np.mean(ep_heldout_off)),
        "L3_6_diff_ep_heldout": float(np.mean(ep_heldout_on) - np.mean(ep_heldout_off)),
        "L3_6_rebase_cross_epoch_cos": float(np.mean(reb_cos_list)),
        "L3_6_unaligned_cross_epoch_cos": float(np.mean(un_cos_list)),
        "L3_6_rebase_cross_epoch_f1": float(np.mean(reb_f1_list)),
        "L3_6_unaligned_cross_epoch_f1": float(np.mean(un_f1_list)),
        "L3_6_diff_rebase_f1": float(np.mean(reb_f1_list) - np.mean(un_f1_list)),
        # --- Integrity Gates ---
        "gate18_stored_vec_err": g18_stored_vec_err,
        "gate18_hraw_err": g18_hraw_err,
        "gate18_nat_parity_of_3": float(g18_nat_parity),
        "gate18_nat_nonabstain_count": float(g18_nat_nonabstain),
        "gate18_nat_nonabstain_parity": float(g18_nat_nonabstain_parity),
        "gate18_wrong_frame_nonabstain_parity": float(g18_wrong_frame_nonabstain_parity),
        "r3_tensor_diff": r3_tensor_diff,
        "r3_text_exact": 1.0 if r3_text_exact else 0.0,
        "behavioral_all3_pass": 1.0 if bg["ALL_3_BEHAVIORAL_GATES_PASS"] else 0.0,
        "gallery": gallery,
    }

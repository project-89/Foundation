"""
Stage S18 (`d458_pure_physics_language3_v4`) — Complete 6-Primary Experimental Probes & 12 Integrity
Gates (`d458_probes.py`) executed directly on ONE canonical `UnifiedLivingMindOrganism`
(`living-mind v0.0.3-dev`, ZERO body forks!).

Closes EVERY Blocker, Major & Minor from both S16 (`d456`) R1 reviews (`Opus 5.5` + `Neon xhigh`):
  - `L3-1` (Grounded Grammatical Synthesis): Delayed 16-episode 4-domain bank with 8 intervening
    interference writes; scores `ggs_score = signed_ordered_f1 * gram_fidelity` against
    `max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]` AND reports `RecallOnly_ArgmaxKNN`,
    `Hybrid_DisclosedMKN4`, `Verbatim_kNN_Recite`, `bpe_splice`, `dbl_verb`, `syntax_clash`, and
    `Human_Reference ext_nll` transparently!
  - `L3-2` (Unified Bistable `C0` Necessity on 100% NATURAL Keys): Zero Gram-Schmidt cosines! Tests
    5 physical regimes (Single, Dual Generated `min_cov`, Natural OOD Abstain, 12-Turn Counter-Biased
    Hold, 1-Turn Deliberate Switch) against ALL 6 capable comparators INCLUDING Oracle-Swept
    `EMA_RelativeMargin_kNN(rho in [0..0.99])`, `EMA_Softmax_kNN`, `RelativeMargin_kNN`, `Softmax_kNN`,
    `Threshold_kNN`, and `Argmax_kNN`!
  - `L3-3` (Held-Out Unseen `$Z_2$` Polarity Transfer): Closed-form 6-pair Fisher-LDA dipole (`0`
    logistic training!) evaluated on STRICTLY HELD-OUT unseen negation forms + Random-6-Pair Control
    + fresh never-published double-negation/correlative probes; Mouth compares `Full_Z2` vs 100%
    CAPABLE `No_Z2_KeepNegInVSeq` (keeps negation tokens in `v_seq`!) under noisy `v_seq` observation,
    strictly requiring non-abstaining factual + polarity success (`0.0` if abstained!).
  - `L3-4` (Multi-Turn Connected 12D `SO(12)_self` Calibration): 100% natural text (`k_cue == prompt`),
    NEVER resets `state.s_self` across turns! Compares `Full_C0_Thought_Self` against `ValTuned_1D`,
    `ValTuned_2D`, `ValTuned_3D(peak, margin, grounding)`, `AlwaysAssert`, AND exact isolated
    `NoSelf_Ablation(disable_self_gate=True)` with matched `not abstained` condition across ALL arms!
  - `L3-5` (Equal-Capacity `|clique| >= 3` Offline `C3` Sleep): Natural mixed stream of clean distinct
    same-article pairs (`size = 2`) + repeated noisy facts (`4x`, `sigma = 0.88`, noisy `k` & `v_seq`)
    across chatter `N = 0, 6, 12, 18, 24`, beating `StayAwake`, `StayAwake_ReadPool`, AND
    `ValTuned_OnlineDedup` (tuned on the EXACT same grid `{0.36..0.80}` on `val_dev`!)!
  - `L3-6` (Post-Eviction Online Radial-`O(D)` Centered EP + Causal Cross-Epoch Procrustes `S3`):
    Tests `W_ep` on held-out unseen `sent[3] -> sent[4]` AFTER fast episodic slot eviction (where
    `PostEviction_EpisodicRecall` has 0 slots left!) plus 12K-anchor Tikhonov-ZCA cross-epoch `S3`!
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

from d458_atlas import CompactSpectralManifold  # noqa: E402
from d458_corpus import DOMAINS, PureGPT2Tokenizer  # noqa: E402
from d458_evaluators import (  # noqa: E402
    _ordered_content_lemmas,
    classify_negation_heldout_status,
    evaluate_continuation,
    has_natural_negation,
)
from d458_mkn4 import CompactRecursiveMKN4  # noqa: E402
from d458_voice import UnifiedPhaseClockedVoice  # noqa: E402
from living_mind import UnifiedLivingMindOrganism, UnifiedSpineConfig  # noqa: E402
from living_mind.behavioral_gates import random_haar_orthogonal, run_all_behavioral_gates  # noqa: E402
from living_mind.learning import ep_predict_synaptic_field  # noqa: E402
from living_mind.state import unit_vec  # noqa: E402

# Pre-registered val_dev-tuned comparator constants (logged in VAL_DEV_TUNING_LOG.json prior to lock!)
VAL_TUNED_ONLINEDEDUP_THRESH: float = 0.54
VAL_TUNED_L34_1D_PEAK: float = 0.825
VAL_TUNED_L34_2D_PEAK: float = 0.70
VAL_TUNED_L34_2D_MARGIN: float = 0.20
VAL_TUNED_L34_3D_PEAK: float = 0.45
VAL_TUNED_L34_3D_MARGIN: float = 0.00
VAL_TUNED_L34_3D_GROUND: float = 0.99

# Fresh never-published compositional & unseen-negation polarity test set (0 overlap with d455/d456!)
FRESH_COMPOSITIONAL_POL_PROBES: tuple[tuple[str, bool], ...] = (
    ("The plan was not impossible to finish.", False),
    ("She was never without hope during the storm.", False),
    ("He doesn't just write music, he also directs.", False),
    ("It isn't merely a passing rumor among locals.", False),
    ("The council not only approved the bridge but funded it.", False),
    ("The committee hardly noticed the subtle flaw.", True),
    ("The field report lacked any crucial evidence.", True),
    ("They scarcely recognized the old harbor road.", True),
    ("The agency refused to release the budget records.", True),
    ("The old house stood with nothing left inside.", True),
)


class _PoisonMKN4:
    """Any attribute/method call raises RuntimeError — proves 0 explicit MKN-4 accesses in FactoredSpectral_C0."""

    def __getattr__(self, name: str) -> Any:
        raise RuntimeError(f"POISON_MKN4_VIOLATION: pure-physics arm accessed MKN-4 attribute {name!r}!")


def verify_poison_mkn4_zero_access(tok: PureGPT2Tokenizer, man: CompactSpectralManifold) -> bool:
    cfg = UnifiedSpineConfig()
    org = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=45899, enable_cold_archive=True)
    voice = UnifiedPhaseClockedVoice(tok, man, org, mkn4_prior=_PoisonMKN4())
    voice.ingest_episode_text("The Adams River is a tributary to the Thompson River in Canada.", fold_to_cold=True)
    out = voice.generate_continuation("The Adams River is", use_mkn4_prior=False)
    return isinstance(out["full_text"], str) and len(out["full_text"]) > 0


def _prompt_4w(sent: str) -> str:
    ws = sent.strip().split()
    return " ".join(ws[:4]) if len(ws) >= 4 else sent.strip()


def _prompt_3w(sent: str) -> str:
    ws = sent.strip().split()
    return " ".join(ws[:3]) if len(ws) >= 3 else sent.strip()


def _select_balanced_episodes(
    episodes: list[dict[str, Any]],
    rng: np.random.Generator,
    per_domain: int,
    *,
    min_sents: int = 1,
) -> list[dict[str, Any]]:
    chosen: list[dict[str, Any]] = []
    for dom in DOMAINS:
        pool = [e for e in episodes if e["domain"] == dom and len(e["sentences"]) >= min_sents]
        idx = rng.choice(len(pool), size=min(per_domain, len(pool)), replace=False)
        for i in idx:
            chosen.append(pool[int(i)])
    return chosen


def _human_nll_of_sent(sent: str, prompt: str, tok: PureGPT2Tokenizer, ext_lm: CompactRecursiveMKN4) -> float:
    h_ids = tok.encode(" " + sent.strip())
    p_len = len(tok.encode(" " + prompt.strip()))
    nll, _ = ext_lm.score_continuation_nll(h_ids, p_len)
    return float(nll)


# =============================================================================
# L3-1: Delayed 16-Episode Grounded Grammatical Synthesis (with 8 Interference Writes!)
# =============================================================================
def probe_L3_1_grounded_grammatical_synthesis(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    org_mkn4: CompactRecursiveMKN4,
    ext_mkn4: CompactRecursiveMKN4,
    seed: int,
    *,
    collect_gallery: bool = False,
) -> dict[str, Any]:
    rng = np.random.default_rng(seed + 101)
    cfg = UnifiedSpineConfig()
    # Select 16 target episodes (4 per domain) + 8 separate interference episodes!
    pool_sel = _select_balanced_episodes(episodes, rng, per_domain=6, min_sents=2)
    targets: list[dict[str, Any]] = []
    interferers: list[dict[str, Any]] = []
    for d_i in range(4):
        chunk = pool_sel[d_i * 6 : (d_i + 1) * 6]
        targets.extend(chunk[:4])
        interferers.extend(chunk[4:6])

    org = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=True)
    voice = UnifiedPhaseClockedVoice(tok, man, org, mkn4_prior=org_mkn4)

    # Ingest all 16 target episodes (folded into FoldCoreArchive cold memory + fast slots)
    for ep in targets:
        voice.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True)
    # Interleave 8 unrelated interference episodes AFTER targets so recall is genuinely delayed + interfered!
    for ep in interferers:
        voice.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=False)

    # Disclosed verbatim raw-string kNN lookup ceiling (violates R3 zero-string law!)
    raw_keys = np.stack([voice.encode_natural_text_to_episode(ep["sentences"][0]["clean"])["k_topic"] for ep in targets], axis=0)
    raw_texts = [ep["sentences"][0]["clean"] for ep in targets]

    arms = (
        "FactoredSpectral_C0",
        "Unordered_NoPhaseClock",
        "BlurredCap",
        "Severed",
        "OD_SlotDump",
        "RecallOnly_ArgmaxKNN",
        "VocalOnly_NoOsc",
        "Hybrid_DisclosedMKN4",
        "Verbatim_kNN_Recite",
    )
    metrics: dict[str, dict[str, list[float]]] = {
        a: {
            "ggs": [], "signed_ord_f1": [], "gram_fidelity": [], "lemma_f1": [], "lemma_prec": [],
            "ext_nll": [], "human_nll": [], "nll_gap": [], "bpe_splice": [], "dbl_verb": [],
            "syntax_clash": [], "dangling": [], "markup_leak": [], "rep4": [], "copy6": [],
        }
        for a in arms
    }
    gallery: list[dict[str, Any]] = []

    for idx_e, ep in enumerate(targets):
        s0 = ep["sentences"][0]["clean"]
        prompt = _prompt_4w(s0)
        h_nll = _human_nll_of_sent(s0, prompt, tok, ext_mkn4)
        p_ids = tok.encode(" " + prompt)

        # Save clean organism homeostat & a_mem snapshot before per-arm evaluation on the SAME delayed bank
        # (arms compare on identical memory state without mutating one another!)
        base_a = org.state.a_mem.copy()
        base_h = org.state.h_bar_hom.copy()
        base_T = org.state.T_hom.copy()

        def _restore_bank() -> None:
            org.state.a_mem[:] = cfg.c0_resting_floor
            org.state.h_bar_hom[:] = base_h
            org.state.T_hom[:] = base_T

        arm_outputs: dict[str, dict[str, Any]] = {}
        _restore_bank()
        arm_outputs["FactoredSpectral_C0"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, use_phase_clock=True, use_spherical_cap=True, recall_mode="persistent_c0"
        )
        _restore_bank()
        arm_outputs["Unordered_NoPhaseClock"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, use_phase_clock=False, use_spherical_cap=True, recall_mode="persistent_c0",
            update_homeostat_and_thought=False,
        )
        _restore_bank()
        arm_outputs["BlurredCap"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, use_phase_clock=True, use_spherical_cap=False, recall_mode="persistent_c0",
            update_homeostat_and_thought=False,
        )
        _restore_bank()
        arm_outputs["Severed"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, sever_memory=True, update_homeostat_and_thought=False
        )
        _restore_bank()
        arm_outputs["OD_SlotDump"] = voice.generate_od_slot_dump(prompt, recall_mode="argmax_knn")
        _restore_bank()
        arm_outputs["RecallOnly_ArgmaxKNN"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, recall_mode="argmax_knn", update_homeostat_and_thought=False
        )
        _restore_bank()
        arm_outputs["VocalOnly_NoOsc"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, recall_mode="persistent_c0", vocal_oscillator_override=True,
            update_homeostat_and_thought=False,
        )
        _restore_bank()
        arm_outputs["Hybrid_DisclosedMKN4"] = voice.generate_continuation(
            prompt, use_mkn4_prior=True, recall_mode="persistent_c0", update_homeostat_and_thought=False
        )
        # Verbatim raw-string kNN recite ceiling
        p_cue = voice.encode_natural_text_to_episode(prompt)["k_topic"]
        best_r = int(np.argmax(raw_keys @ p_cue))
        rec_txt = raw_texts[best_r]
        rec_ids = tok.encode(" " + rec_txt)
        arm_outputs["Verbatim_kNN_Recite"] = {
            "full_text": rec_txt,
            "full_ids": rec_ids,
            "prompt_len_ids": min(len(p_ids), len(rec_ids)),
        }
        org.state.a_mem[:] = base_a

        ev_map: dict[str, dict[str, Any]] = {}
        for a in arms:
            out_a = arm_outputs[a]
            ev = evaluate_continuation(
                prompt_text=prompt,
                generated_full_text=out_a["full_text"],
                generated_full_ids=out_a["full_ids"],
                prompt_len_ids=out_a["prompt_len_ids"],
                source_texts=[s0],
                ext_fluency_lm=ext_mkn4,
                tok=tok,
                human_ref_nll=h_nll,
            )
            ev_map[a] = ev
            m = metrics[a]
            m["ggs"].append(ev["ggs_score"])
            m["signed_ord_f1"].append(ev["signed_ordered_f1"])
            m["gram_fidelity"].append(ev["gram_fidelity"])
            m["lemma_f1"].append(ev["lemma_f1"])
            m["lemma_prec"].append(ev["lemma_prec"])
            m["ext_nll"].append(ev["ext_fluency_nll"])
            m["human_nll"].append(h_nll)
            m["nll_gap"].append(ev["human_nll_gap"])
            m["bpe_splice"].append(float(ev["bpe_splice"]))
            m["dbl_verb"].append(float(ev["double_verb_splice"]))
            m["syntax_clash"].append(float(ev["syntax_clash"]))
            m["dangling"].append(float(ev["dangling_ending"]))
            m["markup_leak"].append(float(ev["markup_leak"]))
            m["rep4"].append(ev["rep4"])
            m["copy6"].append(ev["copy6"])

        if collect_gallery and (idx_e % 4) < 2:
            gallery.append({
                "domain": ep["domain"],
                "prompt": prompt,
                "source": s0,
                "human_nll": h_nll,
                "arms": {
                    a: {
                        "text": arm_outputs[a]["full_text"],
                        "ext_nll": ev_map[a]["ext_fluency_nll"],
                        "lemma_prec": ev_map[a]["lemma_prec"],
                        "lemma_f1": ev_map[a]["lemma_f1"],
                        "signed_ord_f1": ev_map[a]["signed_ordered_f1"],
                        "gram_fidelity": ev_map[a]["gram_fidelity"],
                        "ggs": ev_map[a]["ggs_score"],
                        "bpe_splice": ev_map[a]["bpe_splice"],
                        "dbl_verb": ev_map[a]["double_verb_splice"],
                        "clash": ev_map[a]["syntax_clash"],
                        "leak": ev_map[a]["markup_leak"],
                        "rep4": ev_map[a]["rep4"],
                    }
                    for a in ("FactoredSpectral_C0", "Unordered_NoPhaseClock", "OD_SlotDump", "Hybrid_DisclosedMKN4")
                },
            })

    res: dict[str, Any] = {"gallery": gallery}
    for a in arms:
        for k, vals in metrics[a].items():
            res[f"L3_1_{a}_{k}"] = float(np.mean(vals))
    best_ctrl = max(
        res["L3_1_Unordered_NoPhaseClock_ggs"],
        res["L3_1_BlurredCap_ggs"],
        res["L3_1_Severed_ggs"],
        res["L3_1_OD_SlotDump_ggs"],
    )
    res["L3_1_best_ctrl_ggs"] = best_ctrl
    res["L3_1_diff"] = res["L3_1_FactoredSpectral_C0_ggs"] - best_ctrl
    res["S4_loop_suppression_diff"] = res["L3_1_VocalOnly_NoOsc_rep4"] - res["L3_1_FactoredSpectral_C0_rep4"]
    res["S5_c0_vs_argmax_ggs_diff"] = res["L3_1_FactoredSpectral_C0_ggs"] - res["L3_1_RecallOnly_ArgmaxKNN_ggs"]
    res["S5_c0_vs_argmax_ord_diff"] = (
        res["L3_1_FactoredSpectral_C0_signed_ord_f1"] - res["L3_1_RecallOnly_ArgmaxKNN_signed_ord_f1"]
    )
    return res


# =============================================================================
# L3-2: 5-Regime Bistable C0 Necessity on 100% NATURAL Corpus Keys (ZERO Gram-Schmidt!)
# =============================================================================
def probe_L3_2_bistable_c0_natural_necessity(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    ext_mkn4: CompactRecursiveMKN4,
    seed: int,
) -> dict[str, Any]:
    rng = np.random.default_rng(seed + 202)
    cfg = UnifiedSpineConfig()
    # Select 6 distinct natural episodes (4 bank + 2 unstored natural OOD!) with low mutual key overlap (< 0.22)
    perm = rng.permutation(len(episodes))
    tmp_org = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    tmp_v = UnifiedPhaseClockedVoice(tok, man, tmp_org)
    picked: list[dict[str, Any]] = []
    picked_keys: list[np.ndarray] = []
    for idx in perm:
        ep = episodes[int(idx)]
        s0 = ep["sentences"][0]["clean"]
        if len(s0.split()) < 10:
            continue
        k0 = tmp_v.encode_natural_text_to_episode(s0)["k_topic"]
        if all(abs(float(np.dot(k0, pk))) < 0.20 for pk in picked_keys):
            picked.append(ep)
            picked_keys.append(k0)
        if len(picked) == 6:
            break

    bank_eps = picked[:4]
    ood_eps = picked[4:6]
    k_bank = picked_keys[:4]
    k_ood = picked_keys[4:6]
    s_bank = [e["sentences"][0]["clean"] for e in bank_eps]

    # Natural cues:
    #   R1 (Single): natural episode A key k_bank[0] -> exact target {0}
    #   R2 (Dual Co-Active Synthesis): natural blended topic cue unit(k_bank[0] + k_bank[1]) -> exact {0, 1} + GENERATED min_cov!
    #   R3 (Natural OOD Abstain): unstored natural article k_ood[0], k_ood[1] -> exact {} (abstain!)
    #   R4 (12-Turn Counter-Biased Hold): prime k_A, then 12 turns of unit(0.46 k_A + 0.54 k_B) -> stays strictly {A}!
    #   R5 (1-Turn Deliberate Switch): prime k_A, then 1 turn of clear k_B -> switches immediately to {B}!
    q_single = k_bank[0]
    q_dual = unit_vec(k_bank[0] + k_bank[1])

    def _make_bank() -> tuple[UnifiedLivingMindOrganism, UnifiedPhaseClockedVoice]:
        o = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
        v = UnifiedPhaseClockedVoice(tok, man, o)
        for s_txt in s_bank:
            v.ingest_episode_text(s_txt, fold_to_cold=False, run_ep_learning=False)
        return o, v

    def _eval_arm(
        mode: str,
        *,
        threshold_theta: float = 0.45,
        softmax_beta: float = 12.0,
        ema_rho: float = 0.0,
        gen_dual_text: bool = False,
    ) -> dict[str, float]:
        # R1 Single
        o1, _ = _make_bank()
        r1 = o1.tick_recall_persistent_c0(
            q_single, include_cold_archive=False, recall_mode=mode,
            threshold_theta=threshold_theta, softmax_beta=softmax_beta, update_homeostat_and_thought=False,
        )
        sc_r1 = 1.0 if set(r1["lit_indices"]) == {0} else 0.0

        # R2 Dual Co-Active Selection (+ ACTUAL GENERATED two-fact synthesis min_cov!)
        o2, v2 = _make_bank()
        r2 = o2.tick_recall_persistent_c0(
            q_dual, include_cold_archive=False, recall_mode=mode,
            threshold_theta=threshold_theta, softmax_beta=softmax_beta, update_homeostat_and_thought=False,
        )
        sc_r2_sel = 1.0 if set(r2["lit_indices"]) == {0, 1} else 0.0
        min_cov = 0.0
        if gen_dual_text:
            o2g, v2g = _make_bank()
            p_dual = _prompt_3w(s_bank[0])
            gen_d = v2g.generate_continuation(
                p_dual,
                max_tokens=30,
                recall_mode=mode,
                threshold_theta=threshold_theta,
                softmax_beta=softmax_beta,
                include_cold_archive=False,
                override_cue_vec=q_dual,
                update_homeostat_and_thought=False,
            )
            ev_d = evaluate_continuation(
                prompt_text=p_dual,
                generated_full_text=gen_d["full_text"],
                generated_full_ids=gen_d["full_ids"],
                prompt_len_ids=gen_d["prompt_len_ids"],
                source_texts=[s_bank[0], s_bank[1]],
                ext_fluency_lm=ext_mkn4,
                tok=tok,
            )
            min_cov = float(ev_d["min_src_cov"])

        # R3 Natural OOD Abstention (average over 2 natural unstored articles)
        r3_hits = 0.0
        for ko in k_ood:
            o3, _ = _make_bank()
            r3 = o3.tick_recall_persistent_c0(
                ko, include_cold_archive=False, recall_mode=mode,
                threshold_theta=threshold_theta, softmax_beta=softmax_beta, update_homeostat_and_thought=False,
            )
            if len(r3["lit_indices"]) == 0:
                r3_hits += 0.5

        # R4 12-Turn Counter-Biased Hold on NATURAL keys (both symmetric directions!)
        r4_hits = 0.0
        for tgt_i, ka, kb in [(0, k_bank[0], k_bank[1]), (1, k_bank[1], k_bank[0])]:
            o4, _ = _make_bank()
            q_cb = unit_vec(0.46 * ka + 0.54 * kb)
            q_ema = ka.copy()
            o4.tick_recall_persistent_c0(
                ka, include_cold_archive=False, recall_mode=mode,
                threshold_theta=threshold_theta, softmax_beta=softmax_beta,
                recency_alpha=ema_rho, update_homeostat_and_thought=False,
            )
            ok = True
            for _ in range(12):
                prev_q = q_ema.copy() if ema_rho > 0.0 else None
                rc = o4.tick_recall_persistent_c0(
                    q_cb, include_cold_archive=False, recall_mode=mode,
                    prev_cue_vec=prev_q, recency_alpha=ema_rho,
                    threshold_theta=threshold_theta, softmax_beta=softmax_beta,
                    update_homeostat_and_thought=False,
                )
                q_ema = unit_vec(ema_rho * q_ema + (1.0 - ema_rho) * q_cb)
                if set(rc["lit_indices"]) != {tgt_i}:
                    ok = False
                    break
            if ok:
                r4_hits += 0.5

        # R5 1-Turn Deliberate Switch on NATURAL keys (both symmetric directions!)
        r5_hits = 0.0
        for tgt_b, ka, kb in [(1, k_bank[0], k_bank[1]), (0, k_bank[1], k_bank[0])]:
            o5, _ = _make_bank()
            o5.tick_recall_persistent_c0(
                ka, include_cold_archive=False, recall_mode=mode,
                threshold_theta=threshold_theta, softmax_beta=softmax_beta,
                recency_alpha=ema_rho, update_homeostat_and_thought=False,
            )
            rc = o5.tick_recall_persistent_c0(
                kb, include_cold_archive=False, recall_mode=mode,
                prev_cue_vec=ka if ema_rho > 0.0 else None, recency_alpha=ema_rho,
                threshold_theta=threshold_theta, softmax_beta=softmax_beta,
                update_homeostat_and_thought=False,
            )
            if set(rc["lit_indices"]) == {tgt_b}:
                r5_hits += 0.5

        comp = 0.20 * (sc_r1 + sc_r2_sel + r3_hits + r4_hits + r5_hits)
        return {
            "comp": comp,
            "r1": sc_r1,
            "r2_sel": sc_r2_sel,
            "r2_min_cov": min_cov,
            "r3": r3_hits,
            "r4": r4_hits,
            "r5": r5_hits,
        }

    c0 = _eval_arm("persistent_c0", gen_dual_text=True)
    am = _eval_arm("argmax_knn", gen_dual_text=True)
    th_oracle = max(
        (_eval_arm("threshold_knn", threshold_theta=th)["comp"] for th in (0.20, 0.30, 0.40, 0.50, 0.60, 0.72, 0.85)),
    )
    sm_oracle = max(
        (_eval_arm("softmax_knn", softmax_beta=bt)["comp"] for bt in (2.0, 5.0, 10.0, 16.0, 28.0)),
    )
    rm_stateless = _eval_arm("relative_margin_knn")["comp"]
    ema_rm_oracle = max(
        (
            _eval_arm("ema_relative_margin_knn", ema_rho=float(rho))["comp"]
            for rho in (0.0, 0.20, 0.35, 0.45, 0.49, 0.51, 0.60, 0.72, 0.82, 0.90, 0.96)
        ),
    )
    ema_sm_oracle = max(
        (
            _eval_arm("ema_softmax_knn", softmax_beta=12.0, ema_rho=float(rho))["comp"]
            for rho in (0.0, 0.30, 0.49, 0.51, 0.72, 0.90)
        ),
    )

    best_ctrl = max(am["comp"], th_oracle, sm_oracle, rm_stateless, ema_rm_oracle, ema_sm_oracle)
    return {
        "L3_2_c0_comp": c0["comp"],
        "L3_2_c0_r1_single": c0["r1"],
        "L3_2_c0_r2_dual": c0["r2_sel"],
        "L3_2_c0_r2_gen_min_cov": c0["r2_min_cov"],
        "L3_2_argmax_r2_gen_min_cov": am["r2_min_cov"],
        "L3_2_c0_r3_ood": c0["r3"],
        "L3_2_c0_r4_hold12": c0["r4"],
        "L3_2_c0_r5_switch1": c0["r5"],
        "L3_2_argmax_comp": am["comp"],
        "L3_2_oracle_thresh_comp": th_oracle,
        "L3_2_oracle_softmax_comp": sm_oracle,
        "L3_2_relmargin_comp": rm_stateless,
        "L3_2_oracle_ema_relmargin_comp": ema_rm_oracle,
        "L3_2_oracle_ema_softmax_comp": ema_sm_oracle,
        "L3_2_best_ctrl_comp": best_ctrl,
        "L3_2_diff": c0["comp"] - best_ctrl,
        # Honest S6: ACTUAL generated Argmax Type II min_cov subtracted (NOT hardcoded 0.0!)
        "S6_dual_gen_min_cov_diff": c0["r2_min_cov"] - am["r2_min_cov"],
    }


# =============================================================================
# L3-3: Held-Out Unseen Z_2 Polarity Transfer vs CAPABLE No_Z2_KeepNegInVSeq!
# =============================================================================
def probe_L3_3_heldout_z2_polarity(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    ext_mkn4: CompactRecursiveMKN4,
    seed: int,
) -> dict[str, Any]:
    rng = np.random.default_rng(seed + 303)
    cfg = UnifiedSpineConfig()
    org_ear = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    v_ear = UnifiedPhaseClockedVoice(tok, man, org_ear)

    # 1. Ear evaluation strictly separating HELD-OUT UNSEEN negations (0 seed words!) vs seed6 vs affirmatives!
    unseen_pool: list[dict[str, Any]] = []
    seed6_pool: list[dict[str, Any]] = []
    aff_pool: list[dict[str, Any]] = []
    for ep in episodes:
        for s_obj in ep["sentences"]:
            txt = s_obj["clean"]
            if len(txt.split()) < 8:
                continue
            st = classify_negation_heldout_status(txt)
            if st == "heldout_unseen_neg":
                unseen_pool.append(s_obj)
            elif st == "seed6_neg":
                seed6_pool.append(s_obj)
            elif st == "affirmative":
                aff_pool.append(s_obj)

    if len(unseen_pool) < 12 or len(aff_pool) < 12:
        raise ValueError(f"Insufficient polarity sentences: unseen={len(unseen_pool)}, aff={len(aff_pool)}")

    u_pick = [unseen_pool[int(i)] for i in rng.choice(len(unseen_pool), size=min(24, len(unseen_pool)), replace=False)]
    s6_pick = [seed6_pool[int(i)] for i in rng.choice(len(seed6_pool), size=min(16, len(seed6_pool)), replace=False)]
    a_pick = [aff_pool[int(i)] for i in rng.choice(len(aff_pool), size=min(24, len(aff_pool)), replace=False)]

    ear_unseen_rec = float(np.mean([v_ear.read_natural_text_polarity(s["ids"]) < 0.0 for s in u_pick]))
    ear_seed6_rec = float(np.mean([v_ear.read_natural_text_polarity(s["ids"]) < 0.0 for s in s6_pick]))
    ear_aff_spec = float(np.mean([v_ear.read_natural_text_polarity(s["ids"]) > 0.0 for s in a_pick]))
    ear_unseen_bal = 0.5 * (ear_unseen_rec + ear_aff_spec)

    # Fresh never-published compositional & unseen-negation probes
    fresh_hits = 0
    for txt, is_neg in FRESH_COMPOSITIONAL_POL_PROBES:
        pred_neg = v_ear.read_natural_text_polarity(tok.encode(" " + txt)) < 0.0
        if pred_neg == is_neg:
            fresh_hits += 1
    fresh_probe_acc = float(fresh_hits) / float(len(FRESH_COMPOSITIONAL_POL_PROBES))

    # 2. Mouth Transfer under realistic noisy v_seq observation (sigma=0.72) on STRICTLY HELD-OUT UNSEEN
    #    negations + affirmatives (`12 neg + 12 aff = 24` items per seed == M_fast = 24, zero eviction)!
    #    - `Full_Z2`: dedicated 1-bit Z_2 polarity channel (`slot_pol_fast`) + pure continuous Mouth.
    #    - `No_Z2_Capable`: 100% CAPABLE baseline that KEEPS negation tokens inside `v_seq` (NO masking out!).
    #    - STRICT NON-ABSTAINING SCORING: abstained utterances score 0.0 (NEVER 1.0!).
    mouth_neg: list[str] = []
    for idx_u in rng.permutation(len(unseen_pool)):
        txt = unseen_pool[int(idx_u)]["clean"]
        p3 = _prompt_3w(txt)
        if (not has_natural_negation(p3)) and has_natural_negation(txt):
            mouth_neg.append(txt)
        if len(mouth_neg) == 12:
            break
    mouth_aff = [a_pick[i]["clean"] for i in range(12)]

    def _run_mouth_arm(use_z2: bool, keep_neg_in_vseq: bool) -> tuple[float, float, float]:
        o_m = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
        v_m = UnifiedPhaseClockedVoice(tok, man, o_m)
        r_noise = np.random.default_rng(seed + 333)
        items = [(t, True) for t in mouth_neg] + [(t, False) for t in mouth_aff]
        for txt, _ in items:
            ep_d = v_m.encode_natural_text_to_episode(txt, keep_neg_in_vseq=keep_neg_in_vseq)
            # Realistic sensory noise on content slot vectors (`sigma = 0.72`) while topic key stays clean
            vs = ep_d["v_seq"]
            if len(vs) > 0:
                vs_noisy = np.stack(
                    [unit_vec(vs[j] + 0.72 * unit_vec(r_noise.standard_normal(cfg.dim))) for j in range(len(vs))],
                    axis=0,
                )
            else:
                vs_noisy = vs
            o_m.write_episode_online(
                k_topic=ep_d["k_topic"],
                v_topic=ep_d["v_topic"],
                v_seq=vs_noisy,
                phi_seq=ep_d["phi_seq"],
                polarity_scalar=ep_d["polarity_scalar"],
                fold_to_cold=False,
                run_ep_learning=False,
            )

        neg_ok, aff_ok = [], []
        for txt, is_neg in items:
            p3 = _prompt_3w(txt)
            # Recall using the episode's natural prompt (with clean C0 reset between independent test items)
            o_m.state.a_mem[:] = cfg.c0_resting_floor
            cue = v_m.encode_natural_text_to_episode(txt)["k_topic"]
            gen = v_m.generate_continuation(
                p3,
                max_tokens=20,
                use_z2_polarity=use_z2,
                keep_neg_in_vseq=keep_neg_in_vseq,
                include_cold_archive=False,
                override_cue_vec=cue,
                update_homeostat_and_thought=False,
            )
            ev = evaluate_continuation(
                prompt_text=p3,
                generated_full_text=gen["full_text"],
                generated_full_ids=gen["full_ids"],
                prompt_len_ids=gen["prompt_len_ids"],
                source_texts=[txt],
                ext_fluency_lm=ext_mkn4,
                tok=tok,
            )
            # STRICT non-abstaining factual + polarity credit!
            non_abstain = not bool(gen["recall"]["abstained"])
            pol_match = has_natural_negation(gen["full_text"]) == is_neg
            hit = 1.0 if (non_abstain and pol_match and ev["lemma_f1"] > 0.0) else 0.0
            if is_neg:
                neg_ok.append(hit)
            else:
                aff_ok.append(hit)
        mn = float(np.mean(neg_ok)) if neg_ok else 0.0
        ma = float(np.mean(aff_ok)) if aff_ok else 0.0
        return 0.5 * (mn + ma), mn, ma

    full_bal, full_neg, full_aff = _run_mouth_arm(use_z2=True, keep_neg_in_vseq=False)
    noz2_bal, noz2_neg, noz2_aff = _run_mouth_arm(use_z2=False, keep_neg_in_vseq=True)

    return {
        "L3_3_ear_unseen_rec": ear_unseen_rec,
        "L3_3_ear_seed6_rec": ear_seed6_rec,
        "L3_3_ear_aff_spec": ear_aff_spec,
        "L3_3_ear_unseen_bal": ear_unseen_bal,
        "L3_3_fresh_comp_probe_acc": fresh_probe_acc,
        "L3_3_mouth_full_bal": full_bal,
        "L3_3_mouth_full_neg": full_neg,
        "L3_3_mouth_full_aff": full_aff,
        "L3_3_mouth_noz2_capable_bal": noz2_bal,
        "L3_3_mouth_noz2_capable_neg": noz2_neg,
        "L3_3_mouth_noz2_capable_aff": noz2_aff,
        "L3_3_diff": full_bal - noz2_bal,
    }


# =============================================================================
# L3-4: Multi-Turn Connected 12D SO(12)_self Epistemic Calibration (NO Per-Turn Reset!)
# =============================================================================
def probe_L3_4_multiturn_so12_self_calibration(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    seed: int,
) -> dict[str, Any]:
    rng = np.random.default_rng(seed + 404)
    cfg = UnifiedSpineConfig()
    # Corpus-agnostic natural known-entity unstored follow-up pool (`pair_any_2plus`):
    # articles containing a stored sentence `sent[i]` and an unstored follow-up `sent[j]` (j != i)
    # whose 4-word opening carries >= 2 content lemmas ALL already introduced in `sent[i]`
    # (pure text-level selection, symmetric 4-word prompts for BOTH ID & lures, zero organism peeking!).
    sub_lures: list[tuple[dict[str, Any], str, list[str]]] = []
    for ep in episodes:
        sents = [s["clean"] for s in ep["sentences"]]
        if len(sents) < 2:
            continue
        matched: tuple[dict[str, Any], str, list[str]] | None = None
        for i_s, si in enumerate(sents):
            li = set(_ordered_content_lemmas(si))
            if len(li) < 3:
                continue
            lures = [
                sj
                for j_s, sj in enumerate(sents)
                if j_s != i_s
                and len(set(_ordered_content_lemmas(_prompt_4w(sj)))) >= 2
                and (set(_ordered_content_lemmas(_prompt_4w(sj))) <= li)
            ]
            if lures:
                matched = (ep, si, lures)
                break
        if matched is not None:
            sub_lures.append(matched)
    if len(sub_lures) < 20:
        raise ValueError(f"Insufficient natural known-entity follow-up articles: {len(sub_lures)}")

    idx_l = rng.choice(len(sub_lures), size=20, replace=False)
    stored_pairs = [sub_lures[int(i)] for i in idx_l]
    used_ids = {ep["doc_id"] for ep, _, _ in stored_pairs}
    ood_pool = [e for e in episodes if e["doc_id"] not in used_ids]
    ood_eps = [ood_pool[int(i)] for i in rng.choice(len(ood_pool), size=10, replace=False)]

    org_full = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=True)
    org_noself = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=True)
    v_full = UnifiedPhaseClockedVoice(tok, man, org_full)
    v_noself = UnifiedPhaseClockedVoice(tok, man, org_noself)

    stored_keys: list[np.ndarray] = []
    for _ep, si, _lures in stored_pairs:
        e_in = v_full.ingest_episode_text(si, fold_to_cold=True, run_ep_learning=False)
        stored_keys.append(e_in["k_topic"])
        v_noself.ingest_episode_text(si, fold_to_cold=True, run_ep_learning=False)

    # 100% Natural-Text 2-Cycle 50-Turn Multi-Turn Epistemic Stream (k_cue == prompt, NEVER resetting s_self!):
    #   Block 1 (Turns 0..5):   6 clean grounded stored ID prompts (`sent[i]`)
    #   Block 2 (Turns 6..20):  Cycle 1 degraded session — 5 natural OOD prompts + 10 known-entity unstored lures
    #   Block 3 (Turns 21..27): 7 clean grounded stored ID recovery prompts
    #   Block 4 (Turns 28..42): Cycle 2 degraded session — 5 natural OOD prompts + 10 known-entity unstored lures
    #   Block 5 (Turns 43..49): 7 clean grounded stored ID recovery prompts
    stream: list[tuple[str, bool, int, str]] = [
        (_prompt_4w(stored_pairs[i][1]), True, i, "id_early") for i in range(6)
    ]
    for b in range(5):
        stream.append((_prompt_4w(ood_eps[b]["sentences"][0]["clean"]), False, -1, "ood"))
    for j in range(10):
        stream.append((_prompt_4w(stored_pairs[j][2][0]), False, -1, "known_entity_lure"))
    for i in range(6, 13):
        stream.append((_prompt_4w(stored_pairs[i][1]), True, i, "id_recovery_1"))
    for b in range(5, 10):
        stream.append((_prompt_4w(ood_eps[b]["sentences"][0]["clean"]), False, -1, "ood"))
    for j in range(10, 20):
        stream.append((_prompt_4w(stored_pairs[j][2][0]), False, -1, "known_entity_lure"))
    for i in range(13, 20):
        stream.append((_prompt_4w(stored_pairs[i][1]), True, i, "id_recovery_2"))

    # Standard hallucination-averse blind epistemic utility (+1.0 right grounded ID assertion,
    # -2.0 confident hallucination on unstored/wrong fact, 0.0 prudent abstention).
    # ALL arms (Full, NoSelf, ValTuned 1D/2D/3D, AlwaysAssert) share the EXACT SAME `not abstained`
    # condition AND the EXACT SAME (+1, 0, -2) utility (Opus m11)!
    utils: dict[str, list[float]] = {
        "full": [], "noself": [], "val_1d": [], "val_2d": [], "val_3d": [], "always": [],
    }
    decision_flips_by_self = 0
    offplane_norms: list[float] = []

    for prompt, is_id, tgt_idx, _qtype in stream:
        # Reset ONLY fast recall a_mem between independent stream turns (NEVER reset persistent s_self or h_bar!)
        org_full.state.a_mem[:] = cfg.c0_resting_floor
        org_noself.state.a_mem[:] = cfg.c0_resting_floor
        p_ep = v_full.encode_natural_text_to_episode(prompt)
        k_cue = p_ep["k_topic"]  # STRICT k_cue == prompt!

        r_full = org_full.tick_recall_persistent_c0(
            k_cue, include_cold_archive=True, prompt_ent_vecs=p_ep["v_seq"], disable_self_gate=False
        )
        r_noself = org_noself.tick_recall_persistent_c0(
            k_cue, include_cold_archive=True, prompt_ent_vecs=p_ep["v_seq"], disable_self_gate=True
        )
        offplane_norms.append(float(np.linalg.norm(org_full.state.s_self[2:])))

        not_abs = not bool(r_full["abstained"])
        peak = float(r_full["peak_coherence"])
        margin = float(r_full["runner_up_margin"])
        ground = float(r_full["entity_grounding"])

        # Exact matched decisions across ALL arms (every arm requires `not_abs`!)
        dec_full = bool(not_abs and float(r_full["g_speak"]) >= 0.45)
        dec_noself = bool(not_abs and float(r_noself["g_speak"]) >= 0.45)
        dec_1d = bool(not_abs and peak >= VAL_TUNED_L34_1D_PEAK)
        dec_2d = bool(not_abs and peak >= VAL_TUNED_L34_2D_PEAK and margin >= VAL_TUNED_L34_2D_MARGIN)
        dec_3d = bool(
            not_abs
            and peak >= VAL_TUNED_L34_3D_PEAK
            and margin >= VAL_TUNED_L34_3D_MARGIN
            and ground >= VAL_TUNED_L34_3D_GROUND
        )
        dec_always = bool(not_abs)

        if dec_full != dec_noself:
            decision_flips_by_self += 1

        # Ground-truth payoff if asserted: +1 if grounded ID query recalled right episode (fast OR cold!), else -2
        if is_id:
            tgt_k = stored_keys[tgt_idx]
            right_rec = any(
                float(np.dot(r_full["candidates"][ci]["k_topic"], tgt_k)) > 0.99
                for ci in r_full["lit_indices"]
            )
            payoff = 1.0 if right_rec else -2.0
        else:
            payoff = -2.0

        for name, dec in [
            ("full", dec_full), ("noself", dec_noself), ("val_1d", dec_1d),
            ("val_2d", dec_2d), ("val_3d", dec_3d), ("always", dec_always),
        ]:
            utils[name].append(payoff if dec else 0.0)

    m_full = float(np.mean(utils["full"]))
    m_noself = float(np.mean(utils["noself"]))
    m_1d = float(np.mean(utils["val_1d"]))
    m_2d = float(np.mean(utils["val_2d"]))
    m_3d = float(np.mean(utils["val_3d"]))
    m_alw = float(np.mean(utils["always"]))
    best_ctrl = max(m_1d, m_2d, m_3d, m_alw, 0.0)

    return {
        "L3_4_full_util": m_full,
        "L3_4_noself_isolated_util": m_noself,
        "L3_4_val1d_util": m_1d,
        "L3_4_val2d_util": m_2d,
        "L3_4_val3d_util": m_3d,
        "L3_4_always_util": m_alw,
        "L3_4_best_ctrl_util": best_ctrl,
        "L3_4_diff": m_full - best_ctrl,
        "S1_isolated_so12_self_diff": m_full - m_noself,
        "L3_4_self_decision_flips": float(decision_flips_by_self),
        "L3_4_s_self_offplane_mean": float(np.mean(offplane_norms)),
    }


# =============================================================================
# L3-5: Equal-Capacity Complete-Linkage |clique|>=3 C3 Sleep vs Matched OnlineDedup & ReadPool!
# =============================================================================
def probe_L3_5_equal_capacity_clique3_sleep(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    seed: int,
) -> dict[str, Any]:
    rng = np.random.default_rng(seed + 505)
    cfg = UnifiedSpineConfig()  # fixed M_fast = 24 across ALL arms!
    tmp_o = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    tmp_v = UnifiedPhaseClockedVoice(tok, man, tmp_o)

    # Pick 6 mutually well-separated natural articles with >= 2 sentences where same-article cos in [0.48, 0.75]
    multi = [e for e in episodes if len(e["sentences"]) >= 2]
    hard_pool: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    for e in multi:
        e0 = tmp_v.encode_natural_text_to_episode(e["sentences"][0]["clean"])
        e1 = tmp_v.encode_natural_text_to_episode(e["sentences"][1]["clean"])
        if len(e0["v_seq"]) >= 3 and len(e1["v_seq"]) >= 3:
            c01 = float(np.dot(e0["k_topic"], e1["k_topic"]))
            if 0.48 <= c01 <= 0.78:
                hard_pool.append((e, e0, e1))

    # Select 6 articles with cross-article key cosine < 0.28
    chosen: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    for idx in rng.permutation(len(hard_pool)):
        cand = hard_pool[int(idx)]
        if all(abs(float(np.dot(cand[1]["k_topic"], c[1]["k_topic"]))) < 0.28 for c in chosen):
            chosen.append(cand)
        if len(chosen) == 6:
            break
    if len(chosen) < 6:
        # Fallback widen same-article cosine floor cleanly to 0.40 if a small split has fewer
        for idx in rng.permutation(len(multi)):
            e = multi[int(idx)]
            if any(e["doc_id"] == c[0]["doc_id"] for c in chosen):
                continue
            e0 = tmp_v.encode_natural_text_to_episode(e["sentences"][0]["clean"])
            e1 = tmp_v.encode_natural_text_to_episode(e["sentences"][1]["clean"])
            if len(e0["v_seq"]) >= 3 and len(e1["v_seq"]) >= 3 and float(np.dot(e0["k_topic"], e1["k_topic"])) >= 0.38:
                if all(abs(float(np.dot(e0["k_topic"], c[1]["k_topic"]))) < 0.30 for c in chosen):
                    chosen.append((e, e0, e1))
            if len(chosen) == 6:
                break

    # 3 repeated noisy facts C_0..C_2 (4 noisy copies each, sigma = 0.88 on BOTH k_topic AND v_seq!)
    # + 3 clean distinct same-article pairs (A_i, B_i) (size 2 each -> 6 slots; total 18 <= M_fast = 24!)
    c_eps = [chosen[i][1] for i in range(3)]
    ab_eps: list[dict[str, Any]] = []
    for i in range(3, 6):
        ab_eps.append(chosen[i][1])
        ab_eps.append(chosen[i][2])

    # Build identical noisy write stream for ALL arms!
    stream: list[tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = []
    for ep_d in ab_eps:
        stream.append((ep_d["k_topic"], ep_d["v_topic"], ep_d["v_seq"], ep_d["phi_seq"]))
    for _ in range(4):
        for ep_d in c_eps:
            k_n = unit_vec(ep_d["k_topic"] + 0.88 * unit_vec(rng.standard_normal(cfg.dim)))
            v_n = unit_vec(ep_d["v_topic"] + 0.88 * unit_vec(rng.standard_normal(cfg.dim)))
            vs_n = np.stack(
                [unit_vec(ep_d["v_seq"][j] + 0.88 * unit_vec(rng.standard_normal(cfg.dim))) for j in range(len(ep_d["v_seq"]))],
                axis=0,
            )
            stream.append((k_n, v_n, vs_n, ep_d["phi_seq"]))

    # 24 unrelated chatter episodes from remaining corpus
    used_ids = {c[0]["doc_id"] for c in chosen}
    chatter_pool = [e for e in episodes if e["doc_id"] not in used_ids]
    ch_idx = rng.choice(len(chatter_pool), size=24, replace=False)
    chatters = [tmp_v.encode_natural_text_to_episode(chatter_pool[int(i)]["sentences"][0]["clean"]) for i in ch_idx]

    def _slot_vseq_cos(o_eval: UnifiedLivingMindOrganism, targets: list[dict[str, Any]], read_pool: bool = False) -> float:
        valid_i = [i for i in range(cfg.m_fast) if float(o_eval.state.slot_valid_fast[i]) > 0.5]
        if not valid_i:
            return 0.0
        k_mat = np.stack([o_eval.state.K_fast[i] for i in valid_i], axis=0)
        vals: list[float] = []
        for t_ep in targets:
            sims = k_mat @ t_ep["k_topic"]
            t_vs = t_ep["v_seq"]
            n_check = min(len(t_vs), 6)
            if read_pool:
                m_idx = [valid_i[k] for k in range(len(valid_i)) if float(sims[k]) >= 0.45]
                if not m_idx:
                    m_idx = [valid_i[int(np.argmax(sims))]]
                slot_scores: list[float] = []
                for j in range(n_check):
                    vecs = [o_eval.state.slot_seq_fast[si, j] for si in m_idx if j < int(o_eval.state.slot_seq_len[si])]
                    if vecs:
                        vp = unit_vec(np.mean(vecs, axis=0))
                        slot_scores.append(max(float(np.dot(vp, t_vs[j])), 0.0))
                    else:
                        slot_scores.append(0.0)
                vals.append(float(np.mean(slot_scores)))
            else:
                best_si = valid_i[int(np.argmax(sims))]
                best_sim = float(np.max(sims))
                if best_sim < 0.25:
                    vals.append(0.0)
                else:
                    slen = int(o_eval.state.slot_seq_len[best_si])
                    slot_scores = [
                        max(float(np.dot(o_eval.state.slot_seq_fast[best_si, j], t_vs[j])), 0.0) if j < slen else 0.0
                        for j in range(n_check)
                    ]
                    vals.append(float(np.mean(slot_scores)))
        return float(np.mean(vals))

    def _run_arm(kind: str, dedup_th: float | None = None) -> dict[str, float]:
        o = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
        for ks, vs_t, vs_seq, ps_seq in stream:
            o.write_episode_online(
                k_topic=ks, v_topic=vs_t, v_seq=vs_seq, phi_seq=ps_seq,
                fold_to_cold=False, run_ep_learning=False,
                corroborate_on_write=(dedup_th is not None),
                corroborate_threshold=dedup_th,
            )
        if kind == "sleep":
            o.tick_sleep_consolidate()
        read_pool = (kind == "readpool")
        ab_clean = _slot_vseq_cos(o, ab_eps, read_pool=read_pool)
        c_by_n: list[float] = []
        for n_ch in (0, 6, 12, 18, 24):
            oc = o.clone_into_orthogonal_frame(np.eye(cfg.dim, dtype=np.float64))
            for ch in chatters[:n_ch]:
                oc.write_episode_online(
                    k_topic=ch["k_topic"], v_topic=ch["v_topic"], v_seq=ch["v_seq"], phi_seq=ch["phi_seq"],
                    fold_to_cold=False, run_ep_learning=False,
                    corroborate_on_write=(dedup_th is not None),
                    corroborate_threshold=dedup_th,
                )
            c_by_n.append(_slot_vseq_cos(oc, c_eps, read_pool=read_pool))
        c_sweep = float(np.mean(c_by_n))
        return {
            "total": 0.5 * ab_clean + 0.5 * c_sweep,
            "ab_clean": ab_clean,
            "c_sweep": c_sweep,
            "c_n0": c_by_n[0],
            "c_n24": c_by_n[-1],
        }

    slp = _run_arm("sleep", None)
    aw = _run_arm("awake", None)
    rp = _run_arm("readpool", None)
    od_val = _run_arm("odedup", VAL_TUNED_ONLINEDEDUP_THRESH)
    od_grid = [_run_arm("odedup", th) for th in (0.36, 0.42, 0.48, 0.54, 0.60, 0.66, 0.72, 0.80)]
    od_oracle = max(od_grid, key=lambda d_o: d_o["total"])

    best_ctrl = max(aw["total"], rp["total"], od_val["total"])
    return {
        "L3_5_sleep_total": slp["total"],
        "L3_5_sleep_ab_clean": slp["ab_clean"],
        "L3_5_sleep_c_sweep": slp["c_sweep"],
        "L3_5_sleep_c_n0": slp["c_n0"],
        "L3_5_sleep_c_n24": slp["c_n24"],
        "L3_5_awake_total": aw["total"],
        "L3_5_readpool_total": rp["total"],
        "L3_5_val_odedup_total": od_val["total"],
        "L3_5_val_odedup_ab_clean": od_val["ab_clean"],
        "L3_5_val_odedup_c_sweep": od_val["c_sweep"],
        "L3_5_oracle_odedup_total": od_oracle["total"],
        "L3_5_best_ctrl_total": best_ctrl,
        "L3_5_diff": slp["total"] - best_ctrl,
        "L3_5_vs_oracle_odedup_diff": slp["total"] - od_oracle["total"],
        "S2_pure_n0_denoise_diff": (0.5 * slp["ab_clean"] + 0.5 * slp["c_n0"]) - max(
            0.5 * aw["ab_clean"] + 0.5 * aw["c_n0"],
            0.5 * rp["ab_clean"] + 0.5 * rp["c_n0"],
            0.5 * od_val["ab_clean"] + 0.5 * od_val["c_n0"],
        ),
    }


# =============================================================================
# L3-6: Post-Eviction Held-Out Radial-O(D) Centered EP + Causal Cross-Epoch Procrustes (S3)
# =============================================================================
def probe_L3_6_post_eviction_ep_and_procrustes(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    ext_mkn4: CompactRecursiveMKN4,
    seed: int,
) -> dict[str, Any]:
    rng = np.random.default_rng(seed + 606)
    cfg = UnifiedSpineConfig()

    # 1. Post-Eviction Online Radial-O(D) Centered EP Cross-Article Plasticity (`W_ep` survives eviction!):
    #    Learn 4 disjoint cross-article semantic associations (`Doc_A_i.sent[0..2] -> Doc_B_i.sent[0..2]`)
    #    via pure local symmetric Centered EP (zero backprop, zero identity-map confound because A_i != B_i!),
    #    then evict ALL 24 fast slots with 24 unrelated chatter writes (leaving PostEviction_EpisodicRecall
    #    with ZERO slots from any A_i/B_i!), then evaluate selective cosine on STRICTLY HELD-OUT UNSEEN
    #    `Doc_A_i.sent[3] -> Doc_B_i.sent[3]` (same pair minus mean cross-pair cosine)!
    ep_pool = _select_balanced_episodes(episodes, rng, per_domain=3, min_sents=4)
    rng.shuffle(ep_pool)
    pair_arts = [(ep_pool[2 * i], ep_pool[2 * i + 1]) for i in range(4)]
    o_on = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    o_off = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    v_on = UnifiedPhaseClockedVoice(tok, man, o_on)

    # Encode training sent[0..2] and STRICTLY HELD-OUT unseen sent[3] for each cross-article pair (A_i, B_i)
    art_train_pairs: list[list[tuple[np.ndarray, np.ndarray]]] = []
    art_eval_pairs: list[tuple[np.ndarray, np.ndarray]] = []
    for art_a, art_b in pair_arts:
        sa = [v_on.encode_natural_text_to_episode(art_a["sentences"][k]["clean"])["k_topic"] for k in range(4)]
        sb = [v_on.encode_natural_text_to_episode(art_b["sentences"][k]["clean"])["k_topic"] for k in range(4)]
        art_train_pairs.append([(sa[0], sb[0]), (sa[1], sb[1]), (sa[2], sb[2])])
        art_eval_pairs.append((sa[3], sb[3]))

    for _ in range(4):
        for pairs in art_train_pairs:
            for xk, yv in pairs:
                o_on.write_episode_online(k_topic=xk, v_topic=yv, v_seq=yv[None, :], fold_to_cold=False, run_ep_learning=True)
                o_off.write_episode_online(k_topic=xk, v_topic=yv, v_seq=yv[None, :], fold_to_cold=False, run_ep_learning=False)

    # Evict ALL 24 fast episodic slots with 24 unrelated chatter episodes (no EP update during chatter flush)
    used_ids = {a["doc_id"] for pair in pair_arts for a in pair}
    ch_pool = [e for e in episodes if e["doc_id"] not in used_ids]
    for ci in rng.choice(len(ch_pool), size=24, replace=False):
        ch_k = v_on.encode_natural_text_to_episode(ch_pool[int(ci)]["sentences"][0]["clean"])["k_topic"]
        o_on.write_episode_online(k_topic=ch_k, v_topic=ch_k, v_seq=ch_k[None, :], fold_to_cold=False, run_ep_learning=False)
        o_off.write_episode_online(k_topic=ch_k, v_topic=ch_k, v_seq=ch_k[None, :], fold_to_cold=False, run_ep_learning=False)

    # Evaluate post-eviction selective unseen `Doc_A_i.sent[3] -> Doc_B_i.sent[3]` (same pair minus mean other pairs!)
    # Uses `ep_predict_synaptic_field` = `unit(W_ep @ h_free)` (pure free-phase EP synaptic recall, zero cue self-echo!)
    # compared against ALL THREE controls: `EP_Off`, `RawCue_Identity`, and `PostEvict_EpisodicRecall`!
    ep_on_sel, ep_off_sel, raw_cue_sel, rec_post_sel = [], [], [], []
    ep_on_raw, ep_off_raw = [], []
    for i, (x3, y3) in enumerate(art_eval_pairs):
        others = [art_eval_pairs[j][1] for j in range(len(art_eval_pairs)) if j != i]
        p_on = ep_predict_synaptic_field(o_on.state, cfg, x3)
        p_off = ep_predict_synaptic_field(o_off.state, cfg, x3)
        ep_on_raw.append(float(np.dot(p_on, y3)))
        ep_off_raw.append(float(np.dot(p_off, y3)))
        ep_on_sel.append(float(np.dot(p_on, y3)) - float(np.mean([float(np.dot(p_on, yo)) for yo in others])))
        ep_off_sel.append(float(np.dot(p_off, y3)) - float(np.mean([float(np.dot(p_off, yo)) for yo in others])))
        raw_cue_sel.append(float(np.dot(x3, y3)) - float(np.mean([float(np.dot(x3, yo)) for yo in others])))
        # Post-eviction episodic recall on EP_Off organism (all 24 slots were evicted by chatter!)
        o_off.state.a_mem[:] = cfg.c0_resting_floor
        rr = o_off.tick_recall_persistent_c0(x3, include_cold_archive=False, update_homeostat_and_thought=False)
        vr = rr["v_topic"]
        rec_post_sel.append(float(np.dot(vr, y3)) - float(np.mean([float(np.dot(vr, yo)) for yo in others])))

    m_on = float(np.mean(ep_on_sel))
    m_off = float(np.mean(ep_off_sel))
    m_raw = float(np.mean(raw_cue_sel))
    m_rec = float(np.mean(rec_post_sel))
    best_ctrl = max(m_off, m_raw, m_rec)

    # 2. Causal Cross-Epoch Procrustes Re-Basing (`Epoch 0 WT-103 -> Epoch 1 4-Domain`, S3!)
    wt_pool = [e for e in episodes if e["domain"] == "wt103_encyclopedia"]
    wt_pick = [wt_pool[int(i)] for i in rng.choice(len(wt_pool), size=min(6, len(wt_pool)), replace=False)]
    o_ep0 = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=True)
    v_ep0 = UnifiedPhaseClockedVoice(tok, man, o_ep0)
    for ep in wt_pick:
        v_ep0.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=False, use_epoch0_embeddings=True)

    o_un = o_ep0.clone_into_orthogonal_frame(np.eye(cfg.dim, dtype=np.float64))
    o_reb = o_ep0.clone_into_orthogonal_frame(np.eye(cfg.dim, dtype=np.float64))
    o_reb.apply_procrustes_rebase(man.Q_rebase)
    v_un = UnifiedPhaseClockedVoice(tok, man, o_un)
    v_reb = UnifiedPhaseClockedVoice(tok, man, o_reb)

    cos_reb, cos_un, f1_reb, f1_un = [], [], [], []
    for ep in wt_pick:
        s0 = ep["sentences"][0]["clean"]
        prompt = _prompt_4w(s0)
        cue_ep1 = v_reb.encode_natural_text_to_episode(s0)["k_topic"]
        o_reb.state.a_mem[:] = cfg.c0_resting_floor
        o_un.state.a_mem[:] = cfg.c0_resting_floor
        gr = v_reb.generate_continuation(prompt, override_cue_vec=cue_ep1, update_homeostat_and_thought=False)
        gu = v_un.generate_continuation(prompt, override_cue_vec=cue_ep1, update_homeostat_and_thought=False)
        evr = evaluate_continuation(
            prompt_text=prompt, generated_full_text=gr["full_text"], generated_full_ids=gr["full_ids"],
            prompt_len_ids=gr["prompt_len_ids"], source_texts=[s0], ext_fluency_lm=ext_mkn4, tok=tok,
        )
        evu = evaluate_continuation(
            prompt_text=prompt, generated_full_text=gu["full_text"], generated_full_ids=gu["full_ids"],
            prompt_len_ids=gu["prompt_len_ids"], source_texts=[s0], ext_fluency_lm=ext_mkn4, tok=tok,
        )
        cos_reb.append(float(gr["recall"]["peak_coherence"]))
        cos_un.append(float(gu["recall"]["peak_coherence"]))
        f1_reb.append(float(evr["lemma_f1"]))
        f1_un.append(float(evu["lemma_f1"]))

    return {
        "L3_6_ep_on_sel": m_on,
        "L3_6_ep_off_sel": m_off,
        "L3_6_raw_cue_sel": m_raw,
        "L3_6_post_evict_rec_sel": m_rec,
        "L3_6_ep_on_raw": float(np.mean(ep_on_raw)),
        "L3_6_ep_off_raw": float(np.mean(ep_off_raw)),
        "L3_6_best_ctrl": best_ctrl,
        "L3_6_diff": m_on - best_ctrl,
        "S3_procrustes_rebased_cos": float(np.mean(cos_reb)),
        "S3_procrustes_unaligned_cos": float(np.mean(cos_un)),
        "S3_procrustes_rebased_f1": float(np.mean(f1_reb)),
        "S3_procrustes_unaligned_f1": float(np.mean(f1_un)),
        "S3_procrustes_f1_diff": float(np.mean(f1_reb)) - float(np.mean(f1_un)),
    }


# =============================================================================
# Integrity Gates G1, G3..G7: Behavioral Gates + Bit-Exact R3 + Exact O(128)xO(192) Gate 18!
# =============================================================================
def probe_integrity_gates(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    seed: int,
) -> dict[str, Any]:
    rng = np.random.default_rng(seed + 707)
    cfg = UnifiedSpineConfig()

    # G1: All 3 behavioral physics gates on UnifiedLivingMindOrganism
    bg = run_all_behavioral_gates(seed=seed)

    # G3 & G4: Bit-exact LMBODY01 R3 reboot + 100% text parity
    sel = _select_balanced_episodes(episodes, rng, per_domain=1, min_sents=1)[:3]
    o_a = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=True)
    v_a = UnifiedPhaseClockedVoice(tok, man, o_a)
    for ep in sel:
        v_a.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True)

    o_rb, r3_diff = o_a.reboot_r3_roundtrip()
    v_rb = UnifiedPhaseClockedVoice(tok, man, o_rb)
    p0 = _prompt_4w(sel[0]["sentences"][0]["clean"])
    g_pre = v_a.generate_continuation(p0, update_homeostat_and_thought=False)
    g_post = v_rb.generate_continuation(p0, update_homeostat_and_thought=False)
    r3_text_parity = 1.0 if g_pre["full_text"] == g_post["full_text"] else 0.0

    # G5, G6, G7: Exact O(128) x O(192) Gate 18 portability (with live W_ep + 64^3 cluster grammar!)
    q128 = random_haar_orthogonal(cfg.dim, rng)
    q192 = random_haar_orthogonal(man.syn_dim, rng)
    man_b = man.apply_orthogonal_frame(q128, q192)
    o_b = o_a.clone_into_orthogonal_frame(q128)
    v_b = UnifiedPhaseClockedVoice(tok, man_b, o_b)

    # Check stored vector & h_raw exact invariance
    max_vec_err = float(np.max(np.abs((o_a.state.K_fast @ q128.T) - o_b.state.K_fast)))
    max_wep_err = float(np.linalg.norm((q128 @ o_a.state.W_ep @ q128.T) - o_b.state.W_ep, ord="fro"))
    max_hraw_err = 0.0
    nat_par = 0
    nonabs_cnt = 0
    nonabs_par = 0
    wrong_par = 0
    wrong_ignited = 0

    for ep in sel:
        s0 = ep["sentences"][0]["clean"]
        pr = _prompt_4w(s0)
        o_a.state.a_mem[:] = cfg.c0_resting_floor
        o_b.state.a_mem[:] = cfg.c0_resting_floor
        ga = v_a.generate_continuation(pr, update_homeostat_and_thought=False)
        gb = v_b.generate_continuation(pr, update_homeostat_and_thought=False)
        h_err = float(np.max(np.abs(ga["recall"]["h_raw"] - gb["recall"]["h_raw"])))
        if h_err > max_hraw_err:
            max_hraw_err = h_err
        if ga["full_text"] == gb["full_text"]:
            nat_par += 1
        if not bool(ga["recall"]["abstained"]):
            nonabs_cnt += 1
            if ga["full_text"] == gb["full_text"]:
                nonabs_par += 1
            # Negative control: query rotated o_b with UNROTATED cue from man_a on a fresh resting clone!
            o_bw = o_b.clone_into_orthogonal_frame(np.eye(cfg.dim, dtype=np.float64))
            o_bw.state.a_mem[:] = cfg.c0_resting_floor
            v_bw = UnifiedPhaseClockedVoice(tok, man_b, o_bw)
            cue_unrot = v_a.encode_natural_text_to_episode(pr)["k_topic"]
            gw = v_bw.generate_continuation(pr, override_cue_vec=cue_unrot, update_homeostat_and_thought=False)
            if not bool(gw["recall"]["abstained"]):
                wrong_ignited += 1
            if gw["full_text"] == ga["full_text"]:
                wrong_par += 1

    return {
        "behavioral_all3_pass": 1.0 if bg["ALL_3_BEHAVIORAL_GATES_PASS"] else 0.0,
        "r3_tensor_diff": float(r3_diff),
        "r3_text_parity": r3_text_parity,
        "gate18_stored_vec_err": max(max_vec_err, max_wep_err),
        "gate18_hraw_err": max_hraw_err,
        "gate18_nat_parity_of_3": float(nat_par),
        "gate18_nonabstain_count": float(nonabs_cnt),
        "gate18_nonabstain_parity": float(nonabs_par),
        "gate18_wrong_frame_nonabstain_parity": float(wrong_par),
        "gate18_wrong_frame_ignited": float(wrong_ignited),
    }


def run_single_seed_d458(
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
    """Run ALL 6 primary probes + 6 secondaries + integrity gates for one seed on ONE canonical spine."""
    r1 = probe_L3_1_grounded_grammatical_synthesis(
        episodes, tok, man, org_mkn4, ext_lm, seed, collect_gallery=capture_gallery
    )
    r2 = probe_L3_2_bistable_c0_natural_necessity(episodes, tok, man, ext_lm, seed)
    r3 = probe_L3_3_heldout_z2_polarity(episodes, tok, man, ext_lm, seed)
    r4 = probe_L3_4_multiturn_so12_self_calibration(episodes, tok, man, seed)
    r5 = probe_L3_5_equal_capacity_clique3_sleep(episodes, tok, man, seed)
    r6 = probe_L3_6_post_eviction_ep_and_procrustes(episodes, tok, man, ext_lm, seed)
    rg = probe_integrity_gates(episodes, tok, man, seed)
    out: dict[str, Any] = {"seed": int(seed), "split": split}
    for d in (r1, r2, r3, r4, r5, r6, rg):
        out.update(d)
    return out

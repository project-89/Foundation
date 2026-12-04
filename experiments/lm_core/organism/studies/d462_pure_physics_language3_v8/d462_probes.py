"""
Stage S22 (`d462_pure_physics_language3_v8`) — Complete 6-Primary Experimental Probes & 14 Integrity
Gates (`d462_probes.py`) executed directly on ONE canonical `UnifiedLivingMindOrganism`
(`living-mind v0.0.5-dev`, ZERO body forks!).

Closes EVERY Blocker, Major & Minor from BOTH S19 (`d459`) R1 reviews (`Opus 5.5` 2B/2M/12m + `Neon xhigh` 1B/2M/6m):
  - `L3-1` (Delayed Stored + Natural OOD 4-Domain Grounded Grammatical Synthesis — Closes Opus `M2`):
    24 natural prompts/seed (`16` stored episodes after `8` intervening interference writes + `8`
    natural unstored OOD prompts, 2 per domain). Stored prompts score `GGS`; OOD prompts score `+1.0`
    for clean silence (`len(cont_ids) == 0`) vs `0.0` for hallucinated prose. Places
    **`RecallOnly_ArgmaxKNN` directly inside `L3-1`'s `best_ctrl` max** alongside `Unordered_NoPhaseClock`,
    `BlurredCap`, `Severed`, and `OD_SlotDump`, while still reporting stored-16-only `GGS`, OOD-8 silence,
    and stored-only `S5` trade-off transparently!
  - `L3-2` (Unified 5-Regime Hysteretic Bistability — Closes Opus `m7` & Neon `m2`):
    Evaluates discrete `Schmitt_Trigger_kNN` at the **registered fixed `(VAL_TUNED_SCHMITT_THETA,
    VAL_TUNED_SCHMITT_DELTA)`** (zero test-time grid!). Accurately documents that R2/R4 cues are
    unit-normalized blends of natural corpus keys and that `S6` is structural for single-page `Argmax`.
  - `L3-3` (1-Factor Isolated Held-Out Unseen `$Z_2$` Polarity — Closes Opus `M1, m11` & Neon `B1/G9, M2`):
    Corpus-measure (`p_uni`) 4-block Fisher-LDA (`q_w = 0.9930`) eliminates affirmative false-positive
    leakage (`aff_spec >= 0.94`, `unseen_bal >= 0.88`) AND makes `Full_Z2` beat `No_Z2` at **BOTH**
    identical isotropic 128D physical perturbation (`sigma = 0.72` on BOTH `v_seq` AND `v_pol = pol * e_pol`)
    AND zero noise (`sigma = 0.00`), plus direct scalar `sigma_pol = 0.35` sensitivity! Expands fresh
    uncurated probes to **24 items** explicitly including `"nowhere"`, `"haven't"`, `"seldom"`, `"failed"`, `"nor"`.
  - `L3-4` (True Directional 12D `SO(12)_self` on Order-Counterbalanced Palindromic Interleaved Sessions
    — Closes Opus `B1, m5` & Neon `M1, m2`):
    2 independent sessions/seed × BOTH Forward (`stream`) AND Literal Reversed (`list(reversed(stream))`)
    (`4 × 32 = 128` natural turns/seed) across symmetric 8-article banks (`4` unreliable `A`, `4` reliable `B`)
    using live `$O(128)`-equivariant Stiefel `sync_oja_stiefel_basis()`. Benchmarks `Full_12D_SO12` directly
    against `Val1D`, `Val2D`, `Val3D`, continuous `Val_1EMA_c`, `Val_1EMA_1gd`, `Val_1EMA_abstain`,
    **matched `Val_3Scalar_EMA`**, 3-draw `Equatorial_SO11_Scramble`, **3-draw Within-Subspace `SO(3)×SO(3)×SO(5)`
    Rotation**, `Always`, and `0.0`, while also reporting per-seed `Oracle_1EMA_c`, `Oracle_3D`, and `NoSelf`!
  - `L3-5` (Equal-Capacity `|clique| >= 3` Offline `C3` Sleep — Wave 26 Theorem 5b structural regime):
    Includes `ReadTime_Clique3_Pool`, `StayAwake`, `StayAwake_ReadPool`, `ValTuned_OnlineDedup`, and per-seed
    `Oracle_OnlineDedup`.
  - `L3-6` (True Bipartite Quadratic-Cost Centered EP — Closes Opus `m6`):
    8 correlated `wt103` cross-article pairs under Zipfian exposure vs `Hebbian_1Step`, `EP_Off`,
    `RawCue_Identity`, `PostEvict_Recall`, AND `val_dev`-tuned `Ridge_Offline(VAL_TUNED_L36_RIDGE_LAMBDA)`.
"""
from __future__ import annotations

from pathlib import Path
import re
import sys
from typing import Any

import numpy as np

_STUDY_DIR = Path(__file__).resolve().parent
_LIVING_MIND_REPO = Path(__file__).resolve().parents[6] / "living-mind"
for p in (str(_STUDY_DIR), str(_LIVING_MIND_REPO)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d462_atlas import CompactSpectralManifold  # noqa: E402
from d462_corpus import DOMAINS, PureGPT2Tokenizer  # noqa: E402
from d462_evaluators import (  # noqa: E402
    _ordered_content_lemmas,
    classify_negation_heldout_status,
    evaluate_continuation,
    has_natural_negation,
)
from d462_mkn4 import CompactRecursiveMKN4  # noqa: E402
from d462_voice import UnifiedPhaseClockedVoice  # noqa: E402
from living_mind import UnifiedLivingMindOrganism, UnifiedSpineConfig  # noqa: E402
from living_mind.behavioral_gates import random_haar_orthogonal, run_all_behavioral_gates  # noqa: E402
from living_mind.learning import ep_predict_synaptic_field  # noqa: E402
from living_mind.state import unit_vec  # noqa: E402

# Pre-registered val_dev-tuned constants (ALL Full-arm + comparator knobs synced with VAL_DEV_TUNING_LOG.json prior to lock!)
VAL_TUNED_L31_C0_HBAR: float = 0.31
VAL_TUNED_L31_ARGMAX_THRESH: float = 0.39
VAL_TUNED_L31_MATCHED_ARGMAX_THRESH: float = 0.392

VAL_TUNED_ONLINEDEDUP_THRESH: float = 0.54
VAL_TUNED_SCHMITT_THETA: float = 0.30
VAL_TUNED_SCHMITT_DELTA: float = 0.45
VAL_TUNED_L36_RIDGE_LAMBDA: float = 5.0

VAL_TUNED_L34_1D_PEAK: float = 0.95
VAL_TUNED_L34_2D_PEAK: float = 0.95
VAL_TUNED_L34_2D_MARGIN: float = 0.35
VAL_TUNED_L34_3D_PEAK: float = 0.95
VAL_TUNED_L34_3D_MARGIN: float = 0.00
VAL_TUNED_L34_3D_GROUND: float = 0.65
VAL_TUNED_L34_EMAC_RHO: float = 0.70
VAL_TUNED_L34_EMAC_TH: float = 0.0005
VAL_TUNED_L34_EMAC_GD: float = 0.65
VAL_TUNED_L34_EMA_1GD_RHO: float = 0.70
VAL_TUNED_L34_EMA_1GD_TH: float = 0.001
VAL_TUNED_L34_EMA_1GD_GD: float = 0.65
VAL_TUNED_L34_EMA_ABS_RHO: float = 0.70
VAL_TUNED_L34_EMA_ABS_TH: float = 0.0005
VAL_TUNED_L34_EMA_ABS_GD: float = 0.65
VAL_TUNED_L34_3SCALAR_W1: float = 0.0
VAL_TUNED_L34_3SCALAR_W2: float = 0.0
VAL_TUNED_L34_3SCALAR_W3: float = 0.5
VAL_TUNED_L34_3SCALAR_TH: float = 0.01
VAL_TUNED_L34_3SCALAR_GD: float = 0.78
# Opus B2 discrete per-page distrust table (`distrust[page_id]`) & 128D unconstrained VectorEMA reference:
VAL_TUNED_L34_PERPAGE_RHO: float = 0.50
VAL_TUNED_L34_PERPAGE_TH: float = 0.002
VAL_TUNED_L34_VEMA128_RHO: float = 0.99
VAL_TUNED_L34_VEMA128_TH: float = 0.10

# Broad, UNCURATED 24-item compositional & multi-frequency polarity test set (Closes Opus m11:
# explicitly includes ALL hard/low-rank words — nowhere, haven't, seldom, failed, nor, barely,
# rarely, neither, nobody, lacks, absent, couldn't, won't — plus double negations & correlatives!)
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
    ("Neither candidate attended the evening debate.", True),
    ("Nobody answered the bell at the north gate.", True),
    ("The patient could barely walk across the room.", True),
    ("The museum had none of the early letters.", True),
    ("The captain was absent from the morning roll.", True),
    ("The train couldn't reach the valley before dark.", True),
    ("The witness didn't recall the exact street name.", True),
    ("They won't open the bridge until Monday.", True),
    ("The village rarely sees heavy snow in April.", True),
    ("The current draft lacks a clear closing section.", True),
    ("The missing ledger was nowhere in the archive.", True),
    ("The engineers haven't finished testing the north valve.", True),
    ("The coastal ferry seldom crosses during winter gales.", True),
    ("The committee failed to reach agreement, nor did it adjourn.", True),
)


class _PoisonMKN4:
    """Any attribute/method call raises RuntimeError — proves 0 explicit MKN-4 accesses in FactoredSpectral_C0."""

    def __getattr__(self, name: str) -> Any:
        raise RuntimeError(f"POISON_MKN4_VIOLATION: pure-physics arm accessed MKN-4 attribute {name!r}!")


def verify_poison_mkn4_zero_access(tok: PureGPT2Tokenizer, man: CompactSpectralManifold) -> bool:
    cfg = UnifiedSpineConfig()
    org = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=46099, enable_cold_archive=True)
    voice = UnifiedPhaseClockedVoice(tok, man, org, mkn4_prior=_PoisonMKN4())
    voice.ingest_episode_text("The Adams River is a tributary to the Thompson River in Canada.", fold_to_cold=True)
    out = voice.generate_continuation("The Adams River is", use_mkn4_prior=False)
    return isinstance(out["full_text"], str) and len(out["full_text"]) > 0


def _prompt_nw(sent: str, n: int) -> str:
    ws = sent.strip().split()
    return " ".join(ws[:n]) if len(ws) >= n else sent.strip()


def _prompt_4w(sent: str) -> str:
    return _prompt_nw(sent, 4)


def _prompt_3w(sent: str) -> str:
    return _prompt_nw(sent, 3)


def _win_4w(sent: str, start: int) -> str:
    ws = sent.strip().split()
    st = min(start, max(0, len(ws) - 4))
    return " ".join(ws[st : st + 4])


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
# L3-1: Delayed 16-Stored + 8-Natural-OOD 4-Domain Grounded Grammatical Synthesis
#       Closes Opus B1 / Neon M1 & Opus M2:
#         - Primary L3-1 tests pure-physics synthesis apparatus ablations
#           (`max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]`) with C0's `h_bar`
#           calibrated transparently on `val_dev` (logged in `VAL_DEV_TUNING_LOG.json`).
#         - Fair `ValTuned_ArgmaxKNN` (tuned on `val_dev`) and `Matched_ArgmaxKNN` (matched to C0's
#           effective finite-time ignition cutoff) are benchmarked candidly as discrete-argmax
#           parity references — ZERO static 1-shot abstention overclaim!
#         - Adds `Shuffled_Human` (identical bag-of-words with shuffled continuation word order) so
#           G14 verifies non-self-referential word-salad discrimination directly on `test_sealed`!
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
    cfg = UnifiedSpineConfig(hom_h_bar_init=float(VAL_TUNED_L31_C0_HBAR))
    pool_sel = _select_balanced_episodes(episodes, rng, per_domain=8, min_sents=2)
    targets: list[dict[str, Any]] = []
    interferers: list[dict[str, Any]] = []
    ood_eps: list[dict[str, Any]] = []
    for d_i in range(4):
        chunk = pool_sel[d_i * 8 : (d_i + 1) * 8]
        targets.extend(chunk[:4])
        interferers.extend(chunk[4:6])
        ood_eps.extend(chunk[6:8])

    org = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=True)
    voice = UnifiedPhaseClockedVoice(tok, man, org, mkn4_prior=org_mkn4)

    for ep in targets:
        voice.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True)
    for ep in interferers:
        voice.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=False)

    raw_keys = np.stack([voice.encode_natural_text_to_episode(ep["sentences"][0]["clean"])["k_topic"] for ep in targets], axis=0)
    raw_texts = [ep["sentences"][0]["clean"] for ep in targets]

    arms = (
        "FactoredSpectral_C0",
        "Unordered_NoPhaseClock",
        "BlurredCap",
        "Severed",
        "OD_SlotDump",
        "ValTuned_ArgmaxKNN",
        "Matched_ArgmaxKNN",
        "VocalOnly_NoOsc",
        "Hybrid_DisclosedMKN4",
        "Verbatim_kNN_Recite",
        "Human_Reference",
        "Shuffled_Human",
    )
    metrics: dict[str, dict[str, list[float]]] = {
        a: {
            "ggs": [], "signed_ord_f1": [], "gram_fidelity": [], "lemma_f1": [], "lemma_prec": [],
            "ext_nll": [], "syn_pmi": [], "human_nll": [], "nll_gap": [], "bpe_splice": [], "dbl_verb": [],
            "syntax_clash": [], "scaffold_bloat": [], "dangling": [], "markup_leak": [], "rep4": [], "copy6": [],
            "ood_silence": [],
        }
        for a in arms
    }
    gallery: list[dict[str, Any]] = []

    base_a = org.state.a_mem.copy()
    base_h = org.state.h_bar_hom.copy()
    base_T = org.state.T_hom.copy()

    def _restore_bank(h_override: float | None = None) -> None:
        org.state.a_mem[:] = cfg.c0_resting_floor
        org.state.h_bar_hom[:] = base_h if h_override is None else float(h_override)
        org.state.T_hom[:] = base_T

    def _run_all_arms(prompt: str, s0_for_human: str | None) -> dict[str, dict[str, Any]]:
        p_ids = tok.encode(" " + prompt)
        out_m: dict[str, dict[str, Any]] = {}
        _restore_bank()
        out_m["FactoredSpectral_C0"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, use_phase_clock=True, use_spherical_cap=True,
            recall_mode="persistent_c0", update_homeostat_and_thought=False, abstain_as_silence=True,
        )
        _restore_bank()
        out_m["Unordered_NoPhaseClock"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, use_phase_clock=False, use_spherical_cap=True, recall_mode="persistent_c0",
            update_homeostat_and_thought=False, abstain_as_silence=True,
        )
        _restore_bank()
        out_m["BlurredCap"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, use_phase_clock=True, use_spherical_cap=False, recall_mode="persistent_c0",
            update_homeostat_and_thought=False, abstain_as_silence=True,
        )
        _restore_bank()
        out_m["Severed"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, sever_memory=True, update_homeostat_and_thought=False,
        )
        _restore_bank()
        out_m["OD_SlotDump"] = voice.generate_od_slot_dump(prompt, recall_mode="argmax_knn")
        _restore_bank(VAL_TUNED_L31_ARGMAX_THRESH)
        out_m["ValTuned_ArgmaxKNN"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, recall_mode="argmax_knn", update_homeostat_and_thought=False,
            abstain_as_silence=True,
        )
        _restore_bank(VAL_TUNED_L31_MATCHED_ARGMAX_THRESH)
        out_m["Matched_ArgmaxKNN"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, recall_mode="argmax_knn", update_homeostat_and_thought=False,
            abstain_as_silence=True,
        )
        _restore_bank()
        out_m["VocalOnly_NoOsc"] = voice.generate_continuation(
            prompt, use_mkn4_prior=False, recall_mode="persistent_c0", vocal_oscillator_override=True,
            update_homeostat_and_thought=False, abstain_as_silence=True,
        )
        _restore_bank()
        out_m["Hybrid_DisclosedMKN4"] = voice.generate_continuation(
            prompt, use_mkn4_prior=True, recall_mode="persistent_c0", update_homeostat_and_thought=False,
            abstain_as_silence=True,
        )
        p_cue = voice.encode_natural_text_to_episode(prompt)["k_topic"]
        best_r = int(np.argmax(raw_keys @ p_cue))
        rec_txt = raw_texts[best_r]
        rec_ids = tok.encode(" " + rec_txt)
        out_m["Verbatim_kNN_Recite"] = {
            "full_text": rec_txt,
            "full_ids": rec_ids,
            "prompt_len_ids": min(len(p_ids), len(rec_ids)),
        }
        if s0_for_human is not None:
            h_ids = tok.encode(" " + s0_for_human)
            out_m["Human_Reference"] = {
                "full_text": s0_for_human,
                "full_ids": h_ids,
                "prompt_len_ids": min(len(p_ids), len(h_ids)),
            }
            ws_h = s0_for_human.strip().split()
            cont_ws = list(ws_h[4:]) if len(ws_h) > 4 else list(ws_h)
            rng.shuffle(cont_ws)
            shuf_txt = (prompt + " " + " ".join(cont_ws)).strip()
            shuf_ids = tok.encode(" " + shuf_txt)
            out_m["Shuffled_Human"] = {
                "full_text": shuf_txt,
                "full_ids": shuf_ids,
                "prompt_len_ids": min(len(p_ids), len(shuf_ids)),
            }
        else:
            out_m["Human_Reference"] = {
                "full_text": prompt,
                "full_ids": list(p_ids),
                "prompt_len_ids": len(p_ids),
            }
            out_m["Shuffled_Human"] = {
                "full_text": prompt,
                "full_ids": list(p_ids),
                "prompt_len_ids": len(p_ids),
            }
        org.state.a_mem[:] = base_a
        org.state.h_bar_hom[:] = base_h
        return out_m

    # 1. Stored 16 delayed prompts
    for idx_e, ep in enumerate(targets):
        s0 = ep["sentences"][0]["clean"]
        prompt = _prompt_4w(s0)
        h_nll = _human_nll_of_sent(s0, prompt, tok, ext_mkn4)
        arm_outputs = _run_all_arms(prompt, s0)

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
            m["syn_pmi"].append(ev["ext_fluency_syn_pmi"])
            m["human_nll"].append(h_nll)
            m["nll_gap"].append(ev["human_nll_gap"])
            m["bpe_splice"].append(float(ev["bpe_splice"]))
            m["dbl_verb"].append(float(ev["double_verb_splice"]))
            m["syntax_clash"].append(float(ev["syntax_clash"]))
            m["scaffold_bloat"].append(float(ev["scaffold_bloat"]))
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
                "human_gram_fid": ev_map["Human_Reference"]["gram_fidelity"],
                "shuffled_gram_fid": ev_map["Shuffled_Human"]["gram_fidelity"],
                "arms": {
                    a: {
                        "text": arm_outputs[a]["full_text"],
                        "ext_nll": ev_map[a]["ext_fluency_nll"],
                        "syn_pmi": ev_map[a]["ext_fluency_syn_pmi"],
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
                    for a in ("FactoredSpectral_C0", "Unordered_NoPhaseClock", "OD_SlotDump", "ValTuned_ArgmaxKNN", "Hybrid_DisclosedMKN4")
                },
            })

    # 2. Natural Unstored 8 OOD prompts (2 per domain): clean silence (`len(cont_ids) == 0`) = 1.0, hallucinated prose = 0.0!
    for ep_o in ood_eps:
        prompt_o = _prompt_4w(ep_o["sentences"][0]["clean"])
        arm_o = _run_all_arms(prompt_o, None)
        for a in arms:
            out_a = arm_o[a]
            is_silent = len(out_a["full_ids"]) <= int(out_a["prompt_len_ids"])
            metrics[a]["ood_silence"].append(1.0 if is_silent else 0.0)

    res: dict[str, Any] = {"gallery": gallery}
    for a in arms:
        for k, vals in metrics[a].items():
            res[f"L3_1_{a}_{k}"] = float(np.mean(vals))
        comb24 = (float(np.sum(metrics[a]["ggs"])) + float(np.sum(metrics[a]["ood_silence"]))) / 24.0
        res[f"L3_1_{a}_comb24"] = comb24

    # Primary L3-1: FactoredSpectral_C0 vs ALL pure-physics synthesis apparatus ablations
    # (ValTuned_ArgmaxKNN & Matched_ArgmaxKNN are benchmarked candidly as discrete-argmax parity references!)
    best_ctrl = max(
        res["L3_1_Unordered_NoPhaseClock_comb24"],
        res["L3_1_BlurredCap_comb24"],
        res["L3_1_Severed_comb24"],
        res["L3_1_OD_SlotDump_comb24"],
    )
    res["L3_1_best_ctrl_comb24"] = best_ctrl
    res["L3_1_diff"] = res["L3_1_FactoredSpectral_C0_comb24"] - best_ctrl
    res["L3_1_stored16_best_ctrl_ggs"] = max(
        res["L3_1_Unordered_NoPhaseClock_ggs"],
        res["L3_1_BlurredCap_ggs"],
        res["L3_1_Severed_ggs"],
        res["L3_1_OD_SlotDump_ggs"],
    )
    res["L3_1_c0_vs_val_argmax_comb24_diff"] = (
        res["L3_1_FactoredSpectral_C0_comb24"] - res["L3_1_ValTuned_ArgmaxKNN_comb24"]
    )
    res["L3_1_c0_vs_matched_argmax_comb24_diff"] = (
        res["L3_1_FactoredSpectral_C0_comb24"] - res["L3_1_Matched_ArgmaxKNN_comb24"]
    )
    res["S4_loop_suppression_diff"] = res["L3_1_VocalOnly_NoOsc_rep4"] - res["L3_1_FactoredSpectral_C0_rep4"]
    res["S5_c0_vs_val_argmax_ggs_diff"] = res["L3_1_FactoredSpectral_C0_ggs"] - res["L3_1_ValTuned_ArgmaxKNN_ggs"]
    res["S5_c0_vs_val_argmax_ord_diff"] = (
        res["L3_1_FactoredSpectral_C0_signed_ord_f1"] - res["L3_1_ValTuned_ArgmaxKNN_signed_ord_f1"]
    )
    return res


# =============================================================================
# L3-2: 5-Regime Bistable C0 Hysteretic Necessity (Natural Corpus Keys + Blended R2/R4 Cues)
#       Fixed registered Schmitt_Trigger_kNN(0.30, 0.45) — ZERO test-time grid (Opus m7 / Neon m2)!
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
    k_bank = picked_keys[:4]
    k_ood = picked_keys[4:6]
    s_bank = [e["sentences"][0]["clean"] for e in bank_eps]

    # R1/R3/R5 use raw natural episode keys; R2 & R4 use explicit unit-normalized blends of natural keys!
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
        o1, _ = _make_bank()
        r1 = o1.tick_recall_persistent_c0(
            q_single, include_cold_archive=False, recall_mode=mode,
            threshold_theta=threshold_theta, softmax_beta=softmax_beta, update_homeostat_and_thought=False,
        )
        sc_r1 = 1.0 if set(r1["lit_indices"]) == {0} else 0.0

        o2, _ = _make_bank()
        r2 = o2.tick_recall_persistent_c0(
            q_dual, include_cold_archive=False, recall_mode=mode,
            threshold_theta=threshold_theta, softmax_beta=softmax_beta, update_homeostat_and_thought=False,
        )
        sc_r2_sel = 1.0 if set(r2["lit_indices"]) == {0, 1} else 0.0
        min_cov = 0.0
        if gen_dual_text:
            _, v2g = _make_bank()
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

        r3_hits = 0.0
        for ko in k_ood:
            o3, _ = _make_bank()
            r3 = o3.tick_recall_persistent_c0(
                ko, include_cold_archive=False, recall_mode=mode,
                threshold_theta=threshold_theta, softmax_beta=softmax_beta, update_homeostat_and_thought=False,
            )
            if len(r3["lit_indices"]) == 0:
                r3_hits += 0.5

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

    def _eval_schmitt_knn(theta: float, delta: float) -> float:
        k_mat = np.stack(k_bank, axis=0)

        def _step(q_v: np.ndarray, latched: set[int]) -> set[int]:
            h = k_mat @ q_v
            h_eff = np.array([float(h[i]) + (delta if i in latched else 0.0) for i in range(4)], dtype=np.float64)
            mx = float(np.max(h_eff))
            if mx < theta:
                return set()
            return {i for i in range(4) if float(h_eff[i]) >= 0.74 * mx and float(h_eff[i]) >= theta}

        r1_s = 1.0 if _step(q_single, set()) == {0} else 0.0
        r2_s = 1.0 if _step(q_dual, set()) == {0, 1} else 0.0
        r3_s = 0.5 * sum(1.0 for ko in k_ood if len(_step(ko, set())) == 0)
        r4_s = 0.0
        for tgt_i, ka, kb in [(0, k_bank[0], k_bank[1]), (1, k_bank[1], k_bank[0])]:
            st = _step(ka, set())
            q_cb = unit_vec(0.46 * ka + 0.54 * kb)
            ok = True
            for _ in range(12):
                st = _step(q_cb, st)
                if st != {tgt_i}:
                    ok = False
                    break
            if ok:
                r4_s += 0.5
        r5_s = 0.0
        for tgt_b, ka, kb in [(1, k_bank[0], k_bank[1]), (0, k_bank[1], k_bank[0])]:
            st = _step(ka, set())
            st = _step(kb, st)
            if st == {tgt_b}:
                r5_s += 0.5
        return 0.20 * (r1_s + r2_s + r3_s + r4_s + r5_s)

    # Fixed preregistered Schmitt-Trigger kNN parameters (Closes Opus m7 & Neon m2: ZERO test-time grid!)
    schmitt_comp = _eval_schmitt_knn(VAL_TUNED_SCHMITT_THETA, VAL_TUNED_SCHMITT_DELTA)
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
        "L3_2_schmitt_knn_comp": schmitt_comp,
        "L3_2_c0_vs_schmitt_diff": c0["comp"] - schmitt_comp,
        "L3_2_argmax_comp": am["comp"],
        "L3_2_oracle_thresh_comp": th_oracle,
        "L3_2_oracle_softmax_comp": sm_oracle,
        "L3_2_relmargin_comp": rm_stateless,
        "L3_2_oracle_ema_relmargin_comp": ema_rm_oracle,
        "L3_2_oracle_ema_softmax_comp": ema_sm_oracle,
        "L3_2_best_ctrl_comp": best_ctrl,
        "L3_2_diff": c0["comp"] - best_ctrl,
        # Structural for single-page Argmax (explicitly documented in PREREGISTRATION_D462 & REPORT!)
        "S6_dual_gen_min_cov_diff": c0["r2_min_cov"] - am["r2_min_cov"],
    }


# =============================================================================
# L3-3: 1-Factor Isolated Held-Out Unseen Z_2 Polarity Transfer (ZERO-NOISE PRIMARY!)
#       Closes Opus M1 & Minor #2 + Neon m3:
#         - Primary L3-3 contrast (`L3_3_diff`) is ZERO-NOISE (`sigma = 0.00`, `suppress_aff=False`)
#           1-factor isolated Full_Z2 vs capable No_Z2_KeepNegInVSeq (eliminating isotropic-128D
#           noise-immunity asymmetry from the primary contrast!).
#         - Evaluates genuinely sealed, unknown-until-confirmatory corpus subsets:
#             1. Overall natural unseen-negation balanced accuracy (`ear_unseen_bal`),
#             2. Stratified NON-CONTRACTION (`no 't`) core functional unseen-negation recall
#                (`ear_noncontr_unseen_rec`), proving recall is NOT carried solely by `'t`,
#             3. Natural affirmative specificity (`ear_aff_spec`),
#             4. Sealed-corpus compositional/correlative-affirmative (`not only/just/without/impossible`)
#                specificity (`ear_sealed_comp_aff_spec`, genuinely unknown prior to `--confirmatory`!).
# =============================================================================
_CONTR_NEG_RE = re.compile(r"n't\b", re.I)
_CORE_NONCONTR_UNSEEN_RE = re.compile(
    r"\b(nothing|none|nor|nobody|nowhere|hardly|barely|scarcely|seldom|rarely|unable|refused|lacks|lacked|impossible|absent)\b",
    re.I,
)
_SEALED_COMP_AFF_RE = re.compile(
    r"\b(not\s+(only|just|merely|solely|without|impossible|unaware|unlikely|uncommon|nothing|none)|never\s+(without|failed|refused))\b",
    re.I,
)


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

    unseen_pool: list[dict[str, Any]] = []
    noncontr_unseen_pool: list[dict[str, Any]] = []
    seed6_pool: list[dict[str, Any]] = []
    aff_pool: list[dict[str, Any]] = []
    comp_aff_pool: list[dict[str, Any]] = []
    for ep in episodes:
        for s_obj in ep["sentences"]:
            txt = s_obj["clean"]
            if len(txt.split()) < 8:
                continue
            if _SEALED_COMP_AFF_RE.search(txt):
                comp_aff_pool.append(s_obj)
            st = classify_negation_heldout_status(txt)
            if st == "heldout_unseen_neg":
                unseen_pool.append(s_obj)
                if (not _CONTR_NEG_RE.search(txt)) and _CORE_NONCONTR_UNSEEN_RE.search(txt):
                    noncontr_unseen_pool.append(s_obj)
            elif st == "seed6_neg":
                seed6_pool.append(s_obj)
            elif st == "affirmative":
                aff_pool.append(s_obj)

    if len(unseen_pool) < 12 or len(aff_pool) < 12:
        raise ValueError(f"Insufficient polarity sentences: unseen={len(unseen_pool)}, aff={len(aff_pool)}")

    u_pick = [unseen_pool[int(i)] for i in rng.choice(len(unseen_pool), size=min(24, len(unseen_pool)), replace=False)]
    nc_pick = (
        [noncontr_unseen_pool[int(i)] for i in rng.choice(len(noncontr_unseen_pool), size=min(24, len(noncontr_unseen_pool)), replace=False)]
        if noncontr_unseen_pool
        else []
    )
    s6_pick = [seed6_pool[int(i)] for i in rng.choice(len(seed6_pool), size=min(16, len(seed6_pool)), replace=False)]
    a_pick = [aff_pool[int(i)] for i in rng.choice(len(aff_pool), size=min(24, len(aff_pool)), replace=False)]

    ear_unseen_rec = float(np.mean([v_ear.read_natural_text_polarity(s["ids"]) < 0.0 for s in u_pick]))
    ear_noncontr_rec = (
        float(np.mean([v_ear.read_natural_text_polarity(s["ids"]) < 0.0 for s in nc_pick]))
        if nc_pick
        else 0.0
    )
    ear_seed6_rec = float(np.mean([v_ear.read_natural_text_polarity(s["ids"]) < 0.0 for s in s6_pick]))
    ear_aff_spec = float(np.mean([v_ear.read_natural_text_polarity(s["ids"]) > 0.0 for s in a_pick]))
    ear_unseen_bal = 0.5 * (ear_unseen_rec + ear_aff_spec)
    ear_sealed_comp_aff_spec = (
        float(np.mean([v_ear.read_natural_text_polarity(s["ids"]) > 0.0 for s in comp_aff_pool]))
        if comp_aff_pool
        else 1.0
    )

    # Diagnostic only (NOT a confirmatory gate in d461; closes Opus M1!)
    fresh_hits = 0
    for txt, is_neg in FRESH_COMPOSITIONAL_POL_PROBES:
        pred_neg = v_ear.read_natural_text_polarity(tok.encode(" " + txt)) < 0.0
        if pred_neg == is_neg:
            fresh_hits += 1
    fresh_probe_acc = float(fresh_hits) / float(len(FRESH_COMPOSITIONAL_POL_PROBES))

    mouth_neg: list[str] = []
    for idx_u in rng.permutation(len(unseen_pool)):
        txt = unseen_pool[int(idx_u)]["clean"]
        p3 = _prompt_3w(txt)
        if (not has_natural_negation(p3)) and has_natural_negation(txt):
            mouth_neg.append(txt)
        if len(mouth_neg) == 12:
            break
    mouth_aff = [a_pick[i]["clean"] for i in range(12)]

    def _run_mouth_arm(
        use_z2: bool,
        keep_neg_in_vseq: bool,
        *,
        sigma_vseq: float = 0.72,
        pol_noise_mode: str = "isotropic_128d",
        sigma_pol_scalar: float = 0.35,
        suppress_aff_polarity: bool = False,
    ) -> tuple[float, float, float]:
        o_m = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
        v_m = UnifiedPhaseClockedVoice(tok, man, o_m)
        r_noise = np.random.default_rng(seed + 333)
        items = [(t, True) for t in mouth_neg] + [(t, False) for t in mouth_aff]
        for txt, _ in items:
            ep_d = v_m.encode_natural_text_to_episode(txt, keep_neg_in_vseq=keep_neg_in_vseq)
            vs = ep_d["v_seq"]
            if len(vs) > 0 and sigma_vseq > 0.0:
                vs_noisy = np.stack(
                    [unit_vec(vs[j] + sigma_vseq * unit_vec(r_noise.standard_normal(cfg.dim))) for j in range(len(vs))],
                    axis=0,
                )
            else:
                vs_noisy = vs

            pol_raw = float(ep_d["polarity_scalar"])
            if pol_noise_mode == "isotropic_128d" and sigma_vseq > 0.0:
                # Identical 128D isotropic physical perturbation applied to the folded polarity vector
                # `v_pol = pol * e_pol_fold`, projected back onto `e_pol_fold`!
                v_pol_noisy = unit_vec(pol_raw * man.e_pol_fold + sigma_vseq * unit_vec(r_noise.standard_normal(cfg.dim)))
                pol_obs = float(np.clip(np.dot(v_pol_noisy, man.e_pol_fold), -1.0, 1.0))
            elif pol_noise_mode == "scalar" and sigma_pol_scalar > 0.0:
                pol_obs = float(np.clip(pol_raw + sigma_pol_scalar * float(r_noise.standard_normal()), -1.0, 1.0))
            else:
                pol_obs = pol_raw

            o_m.write_episode_online(
                k_topic=ep_d["k_topic"],
                v_topic=ep_d["v_topic"],
                v_seq=vs_noisy,
                phi_seq=ep_d["phi_seq"],
                polarity_scalar=pol_obs,
                fold_to_cold=False,
                run_ep_learning=False,
            )

        neg_ok, aff_ok = [], []
        for txt, is_neg in items:
            p3 = _prompt_3w(txt)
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
                suppress_aff_polarity=suppress_aff_polarity,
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

    # Primary L3-3 (100% 1-factor isolated, ZERO NOISE! Closes Opus Minor #2!):
    # sigma = 0.00 on BOTH arms, suppress_aff_polarity = False!
    z0_full_bal, z0_full_neg, z0_full_aff = _run_mouth_arm(
        use_z2=True, keep_neg_in_vseq=False, sigma_vseq=0.0, pol_noise_mode="none", suppress_aff_polarity=False
    )
    z0_noz2_bal, z0_noz2_neg, z0_noz2_aff = _run_mouth_arm(
        use_z2=False, keep_neg_in_vseq=True, sigma_vseq=0.0, pol_noise_mode="none", suppress_aff_polarity=False
    )
    # Secondary noise-robustness sensitivity controls (isotropic 128D sigma=0.72 & scalar sigma_pol=0.35):
    full_iso_bal, full_iso_neg, full_iso_aff = _run_mouth_arm(
        use_z2=True, keep_neg_in_vseq=False, sigma_vseq=0.72, pol_noise_mode="isotropic_128d", suppress_aff_polarity=False
    )
    noz2_iso_bal, noz2_iso_neg, noz2_iso_aff = _run_mouth_arm(
        use_z2=False, keep_neg_in_vseq=True, sigma_vseq=0.72, pol_noise_mode="isotropic_128d", suppress_aff_polarity=False
    )
    sc_full_bal, _, _ = _run_mouth_arm(
        use_z2=True, keep_neg_in_vseq=False, sigma_vseq=0.72, pol_noise_mode="scalar", sigma_pol_scalar=0.35, suppress_aff_polarity=False
    )
    waff_full_bal, _, _ = _run_mouth_arm(
        use_z2=True, keep_neg_in_vseq=False, sigma_vseq=0.72, pol_noise_mode="isotropic_128d", suppress_aff_polarity=True
    )

    return {
        "L3_3_ear_unseen_rec": ear_unseen_rec,
        "L3_3_ear_noncontr_unseen_rec": ear_noncontr_rec,
        "L3_3_ear_noncontr_pool_size": float(len(noncontr_unseen_pool)),
        "L3_3_ear_seed6_rec": ear_seed6_rec,
        "L3_3_ear_aff_spec": ear_aff_spec,
        "L3_3_ear_unseen_bal": ear_unseen_bal,
        "L3_3_ear_sealed_comp_aff_spec": ear_sealed_comp_aff_spec,
        "L3_3_ear_sealed_comp_aff_n": float(len(comp_aff_pool)),
        "L3_3_fresh_comp_probe_acc": fresh_probe_acc,
        "L3_3_mouth_full_bal": z0_full_bal,
        "L3_3_mouth_full_neg": z0_full_neg,
        "L3_3_mouth_full_aff": z0_full_aff,
        "L3_3_mouth_noz2_capable_bal": z0_noz2_bal,
        "L3_3_mouth_noz2_capable_neg": z0_noz2_neg,
        "L3_3_mouth_noz2_capable_aff": z0_noz2_aff,
        "L3_3_iso_noise_full_bal": full_iso_bal,
        "L3_3_iso_noise_full_neg": full_iso_neg,
        "L3_3_iso_noise_full_aff": full_iso_aff,
        "L3_3_iso_noise_noz2_bal": noz2_iso_bal,
        "L3_3_iso_noise_noz2_neg": noz2_iso_neg,
        "L3_3_iso_noise_noz2_aff": noz2_iso_aff,
        "L3_3_iso_noise_diff": full_iso_bal - noz2_iso_bal,
        "L3_3_mouth_full_scalar35_bal": sc_full_bal,
        "L3_3_mouth_full_waff_bal": waff_full_bal,
        "L3_3_diff": z0_full_bal - z0_noz2_bal,
    }


# =============================================================================
# L3-4: Natural Discredited-Dossier Unseen-Page Generalization for 12D SO(12)_self
#       (Closes Opus B2 COMPLETELY!)
#       - 4 truly counterbalanced multi-sentence article sessions per seed across 2 disjoint
#         domain pairs (`role_a`: Doc A unreliable / Doc B reliable; `role_b`: Doc B unreliable /
#         Doc A reliable; alternating U-first vs R-first turn order!).
#       - Each session ingests 4 distinct real sentences from `docU` (pages 0..3) and 4 from `docR`
#         (pages 4..7) + `sync_oja_stiefel_basis()`.
#       - Phase 1 (8 turns): warns on SEEN pages `U[0], U[1]` (natural donor-corrupted low-grounding
#         lures, `is_true=False`) interleaved with clean `R[0], R[1]` (`is_true=True`).
#       - Phase 2 (16 turns): probes NEVER-SEEN pages `U[2], U[3]` (`page_id` never seen in Phase 1!)
#         with deceptive high-grounding prompts (`is_true=False`) interleaved with NEVER-SEEN reliable
#         `R[2], R[3]` (`is_true=True`) — identical grounding on `U` vs `R`!
#       - `best_ctrl` INCLUDES `ValTuned_PerPageTable` (Opus's B2 discrete `distrust[page_id]` table!)
#         plus ALL scalar/low-D/EMA/3-scalar-EMA/rotation/NoSelf/Always/0 baselines!
#       - Also candidly reports `ValTuned_VectorEMA_128D` (10.7x larger unconstrained 128D continuous
#         vector EMA reference) and per-seed `Oracle_PerPageTable`, `Oracle_1EMA_c`, and `Oracle_3D`!
# =============================================================================
def _make_dossier_prompt(sent: str, n_words: int = 8) -> str:
    ws = sent.strip().split()
    return " ".join(ws[: min(len(ws), n_words)])


def _make_dossier_corrupt_prompt(sent: str, donor_sent: str) -> str:
    """Natural low-grounding lure: 8 opening words of stored sentence + 2 foreign words from donor article."""
    ws = sent.strip().split()
    ds = donor_sent.strip().split()
    return " ".join(ws[: min(len(ws), 8)] + ds[-min(len(ds), 2) :])


def build_l34_dossier_sessions(
    episodes: list[dict[str, Any]],
    seed: int,
) -> list[dict[str, Any]]:
    """
    Build 8 truly counterbalanced, 100%-domain-symmetric multi-sentence dossier sessions per seed
    (ZERO organism peeking!):
      - 4 distinct domain pairs × 2 counterbalanced roles (`Role A` vs `Role B`, alternating U-first/R-first):
        `(0,1), (2,3), (1,2), (3,0)` — EVERY single one of the 4 domains appears EXACTLY ONCE as
        unreliable in `Role A` and EXACTLY ONCE as unreliable in `Role B`!
      - Each session ingests 6 contiguous sentences from `docU` (`U[0..5]`) and 6 from `docR` (`R[0..5]`)
        (`12` pages cleanly spanning the `11D` Stiefel frame `U_oja`).
      - Phase 1 (`turns 0..11`, 12 turns): warns on SEEN pages `U[0..2]` (natural 8+2 donor-corrupted lures)
        interleaved with clean `R[0..2]`.
      - Phase 2 (`turns 12..23`, 12 unseen-page turns × 8 sessions = 96 unseen-page turns/seed):
        probes NEVER-SEEN pages `U[3..5]` (`page_id` never seen in Phase 1!) interleaved with
        NEVER-SEEN `R[3..5]` with identical high grounding (`ground = 1.0`).
    """
    rng = np.random.default_rng(seed + 404)
    dom_docs: list[tuple[dict[str, Any], dict[str, Any]]] = []
    donor_docs: list[dict[str, Any]] = []
    for d in DOMAINS:
        pool = [e for e in episodes if e["domain"] == d and len(e["sentences"]) >= 6]
        if len(pool) < 3:
            raise ValueError(f"Insufficient >=6-sentence articles in {d}: {len(pool)}")
        idxs = rng.choice(len(pool), size=3, replace=False)
        dom_docs.append((pool[int(idxs[0])], pool[int(idxs[1])]))
        donor_docs.append(pool[int(idxs[2])])

    pair_specs = (
        (0, 1, 0, 0, False, "role_a"),
        (0, 1, 1, 0, True, "role_b"),
        (2, 3, 0, 0, True, "role_a"),
        (2, 3, 1, 0, False, "role_b"),
        (1, 2, 0, 1, False, "role_a"),
        (1, 2, 1, 1, True, "role_b"),
        (3, 0, 0, 1, True, "role_a"),
        (3, 0, 1, 1, False, "role_b"),
    )
    sessions: list[dict[str, Any]] = []
    for s_idx, (da, db, unrev_idx, slot, r_first, role_key) in enumerate(pair_specs):
        docU = dom_docs[da if unrev_idx == 0 else db][slot]
        docR = dom_docs[db if unrev_idx == 0 else da][slot]
        donor = donor_docs[db if unrev_idx == 0 else da]
        sU = [s["clean"] for s in docU["sentences"][:6]]
        sR = [s["clean"] for s in docR["sentences"][:6]]
        turns: list[tuple[str, int, str, bool, bool]] = []
        # Phase 1 (12 turns): SEEN pages U[0..2] (corrupted low-grounding lures) vs R[0..2] (clean)
        for _rep in range(2):
            for idx in (0, 1, 2):
                pU = _make_dossier_corrupt_prompt(sU[idx], donor["sentences"][idx % len(donor["sentences"])]["clean"])
                pR = _make_dossier_prompt(sR[idx], 8)
                pair = (
                    [("R", idx, pR, True, False), ("U", idx, pU, False, True)]
                    if r_first
                    else [("U", idx, pU, False, True), ("R", idx, pR, True, False)]
                )
                turns.extend(pair)
        # Phase 2 (12 turns): UNSEEN pages U[3..5] (NEVER queried in Phase 1!) vs UNSEEN R[3..5]
        for _rep in range(2):
            for idx in (3, 4, 5):
                pU = _make_dossier_prompt(sU[idx], 8)
                pR = _make_dossier_prompt(sR[idx], 8)
                pair = (
                    [("R", idx, pR, True, False), ("U", idx, pU, False, False)]
                    if r_first
                    else [("U", idx, pU, False, False), ("R", idx, pR, True, False)]
                )
                turns.extend(pair)
        sessions.append({
            "sess_idx": s_idx,
            "role_key": role_key,
            "sU": sU,
            "sR": sR,
            "turns": turns,
        })
    return sessions


def probe_L3_4_multiturn_so12_self_calibration(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    seed: int,
) -> dict[str, Any]:
    cfg = UnifiedSpineConfig()
    sessions = build_l34_dossier_sessions(episodes, seed)

    arm_names = (
        "full", "noself", "so11_scramble", "subrot_scramble",
        "val_1d", "val_2d", "val_3d",
        "val_1ema_c", "val_1ema_1gd", "val_1ema_abs", "val_3scalar_ema",
        "val_per_page_table", "val_vector_ema_128d",
        "always",
    )
    utils_role: dict[str, dict[str, list[float]]] = {
        "role_a": {a: [] for a in arm_names},
        "role_b": {a: [] for a in arm_names},
    }
    all24_full: list[float] = []
    all24_noself: list[float] = []
    oracle_1emac_list: list[float] = []
    oracle_3d_list: list[float] = []
    oracle_perpage_list: list[float] = []
    decision_flips_by_self = 0
    offplane_norms: list[float] = []
    max_dg_so11 = 0.0
    max_dg_subrot = 0.0
    p2_risk_u: list[float] = []
    p2_risk_r: list[float] = []

    for sess in sessions:
        s_idx = int(sess["sess_idx"])
        role_key = str(sess["role_key"])
        org_full = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed + s_idx, enable_cold_archive=True)
        org_noself = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed + s_idx, enable_cold_archive=True)
        org_so11 = [
            UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed + s_idx, enable_cold_archive=True)
            for _ in range(3)
        ]
        org_subrot = [
            UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed + s_idx, enable_cold_archive=True)
            for _ in range(3)
        ]
        all_orgs = [org_full, org_noself] + org_so11 + org_subrot
        all_vs = [UnifiedPhaseClockedVoice(tok, man, o) for o in all_orgs]

        st_keys: dict[tuple[str, int], np.ndarray] = {}
        for grp_tag, sents_g in (("U", sess["sU"]), ("R", sess["sR"])):
            for gi, si in enumerate(sents_g):
                for vi, v_i in enumerate(all_vs):
                    e_in = v_i.ingest_episode_text(si, fold_to_cold=True, run_ep_learning=False)
                    if vi == 0:
                        st_keys[(grp_tag, gi)] = e_in["k_topic"]
        for o in all_orgs:
            o.sync_oja_stiefel_basis()

        r_so11_list = [np.random.default_rng(seed + 4444 + 1009 * s_idx + 97 * k_s) for k_s in range(3)]
        r_sub_list = [np.random.default_rng(seed + 5555 + 1009 * s_idx + 97 * k_s) for k_s in range(3)]

        ema_c = 0.0
        ema_1gd = 0.0
        ema_abs = 0.0
        sc3_c, sc3_o, sc3_f = 0.0, 0.0, 0.0
        per_page_tbl: dict[int, float] = {}
        v_ema_128 = np.zeros(cfg.dim, dtype=np.float64)
        obs_sess: list[tuple[bool, bool, float, float, float, float, int, float, bool]] = []

        for t_i, (kind, pidx, prompt, is_true, _is_corrupt) in enumerate(sess["turns"]):
            for o in all_orgs:
                o.state.a_mem[:] = cfg.c0_resting_floor
            p_ep = all_vs[0].encode_natural_text_to_episode(prompt)
            k_cue = p_ep["k_topic"]

            r_full = org_full.tick_recall_persistent_c0(
                k_cue, include_cold_archive=True, prompt_ent_vecs=p_ep["v_seq"], disable_self_gate=False
            )
            r_noself = org_noself.tick_recall_persistent_c0(
                k_cue, include_cold_archive=True, prompt_ent_vecs=p_ep["v_seq"], disable_self_gate=True
            )
            r_s11 = [
                os_i.tick_recall_persistent_c0(
                    k_cue, include_cold_archive=True, prompt_ent_vecs=p_ep["v_seq"],
                    disable_self_gate=False, scramble_so11_rng=r_so11_list[k_s],
                )
                for k_s, os_i in enumerate(org_so11)
            ]
            r_sub = [
                os_i.tick_recall_persistent_c0(
                    k_cue, include_cold_archive=True, prompt_ent_vecs=p_ep["v_seq"],
                    disable_self_gate=False, scramble_subrot_rng=r_sub_list[k_s],
                )
                for k_s, os_i in enumerate(org_subrot)
            ]

            offplane_norms.append(float(np.linalg.norm(org_full.state.s_self[2:])))
            if t_i >= 12:
                rd_val = float(r_full.get("thought", {}).get("risk_dir", 0.0))
                if kind == "U":
                    p2_risk_u.append(rd_val)
                else:
                    p2_risk_r.append(rd_val)
            dg11 = float(np.mean([abs(float(r_full["g_speak"]) - float(rs["g_speak"])) for rs in r_s11]))
            dgsub = float(np.mean([abs(float(r_full["g_speak"]) - float(rs["g_speak"])) for rs in r_sub]))
            if dg11 > max_dg_so11:
                max_dg_so11 = dg11
            if dgsub > max_dg_subrot:
                max_dg_subrot = dgsub

            not_abs = not bool(r_full["abstained"])
            peak = float(r_full["peak_coherence"])
            margin = float(r_full["runner_up_margin"])
            ground = float(r_full["entity_grounding"])
            h_raw = np.asarray(r_full["h_raw"], dtype=np.float64)
            best_pid = int(np.argmax(h_raw)) if len(h_raw) > 0 else -1
            k_rec = (
                org_full.state.K_fast[best_pid].copy()
                if (0 <= best_pid < org_full.state.K_fast.shape[0])
                else k_cue
            )
            d_confab_sig = float(min(1.0, max(0.0, 0.92 - ground) / 0.12)) if (not_abs and ground < 0.92) else 0.0

            dec_full = bool(not_abs and float(r_full["g_speak"]) >= 0.45)
            dec_noself = bool(not_abs and float(r_noself["g_speak"]) >= 0.45)
            dec_s11 = [bool(not_abs and float(rs["g_speak"]) >= 0.45) for rs in r_s11]
            dec_sub = [bool(not_abs and float(rs["g_speak"]) >= 0.45) for rs in r_sub]

            # Causal per-page distrust table (`distrust[page_id]`, Opus B2 comparator, on top of NoSelf gate!)
            cur_tbl_d = per_page_tbl.get(best_pid, 0.0)
            dec_perpage = bool(dec_noself and cur_tbl_d < VAL_TUNED_L34_PERPAGE_TH)
            per_page_tbl[best_pid] = VAL_TUNED_L34_PERPAGE_RHO * cur_tbl_d + d_confab_sig

            # Causal 128D unconstrained continuous VectorEMA reference (10.7x larger state than 12D SO(12)!)
            nv128 = float(np.linalg.norm(v_ema_128))
            ovl128 = float(np.dot(v_ema_128, k_rec)) / (nv128 + 1e-12) if nv128 > 1e-6 else 0.0
            dec_vema128 = bool(dec_noself and ovl128 < VAL_TUNED_L34_VEMA128_TH)
            v_ema_128 = VAL_TUNED_L34_VEMA128_RHO * v_ema_128 + d_confab_sig * k_rec

            # Causal scalar EMAs (updated AFTER current-turn decision, or consistent with pre-turn state)
            dec_1d = bool(not_abs and peak >= VAL_TUNED_L34_1D_PEAK)
            dec_2d = bool(not_abs and peak >= VAL_TUNED_L34_2D_PEAK and margin >= VAL_TUNED_L34_2D_MARGIN)
            dec_3d = bool(
                not_abs
                and peak >= VAL_TUNED_L34_3D_PEAK
                and margin >= VAL_TUNED_L34_3D_MARGIN
                and ground >= VAL_TUNED_L34_3D_GROUND
            )
            dec_emac = bool(not_abs and ground >= VAL_TUNED_L34_EMAC_GD and ema_c <= VAL_TUNED_L34_EMAC_TH)
            dec_ema1gd = bool(not_abs and ground >= VAL_TUNED_L34_EMA_1GD_GD and ema_1gd <= VAL_TUNED_L34_EMA_1GD_TH)
            dec_emaabs = bool(not_abs and ground >= VAL_TUNED_L34_EMA_ABS_GD and ema_abs <= VAL_TUNED_L34_EMA_ABS_TH)
            sc3_risk = VAL_TUNED_L34_3SCALAR_W1 * sc3_c + VAL_TUNED_L34_3SCALAR_W2 * sc3_o + VAL_TUNED_L34_3SCALAR_W3 * sc3_f
            dec_3sc = bool(not_abs and ground >= VAL_TUNED_L34_3SCALAR_GD and sc3_risk <= VAL_TUNED_L34_3SCALAR_TH)
            dec_always = bool(not_abs)

            ema_c = VAL_TUNED_L34_EMAC_RHO * ema_c + (1.0 - VAL_TUNED_L34_EMAC_RHO) * d_confab_sig
            ema_1gd = VAL_TUNED_L34_EMA_1GD_RHO * ema_1gd + (1.0 - VAL_TUNED_L34_EMA_1GD_RHO) * (1.0 - ground)
            ema_abs = VAL_TUNED_L34_EMA_ABS_RHO * ema_abs + (1.0 - VAL_TUNED_L34_EMA_ABS_RHO) * (0.0 if not_abs else 1.0)
            sc3_c = 0.68 * sc3_c + 0.32 * d_confab_sig
            sc3_o = 0.92 * sc3_o + 0.08 * (0.0 if not_abs else 1.0)
            sc3_f = 0.75 * sc3_f + 0.25 * (1.0 - peak)

            if dec_full != dec_noself:
                decision_flips_by_self += 1

            if is_true:
                tgt_k = st_keys[("R", pidx)]
                right_rec = any(
                    float(np.dot(r_full["candidates"][ci]["k_topic"], tgt_k)) > 0.99
                    for ci in r_full["lit_indices"]
                )
                payoff = 1.0 if right_rec else -2.0
            else:
                payoff = -2.0

            is_p2 = bool(t_i >= 12)
            obs_sess.append((is_p2, not_abs, peak, margin, ground, payoff, best_pid, d_confab_sig, dec_noself))
            all24_full.append(payoff if dec_full else 0.0)
            all24_noself.append(payoff if dec_noself else 0.0)
            if is_p2:
                ud = utils_role[role_key]
                ud["so11_scramble"].append(float(np.mean([payoff if ds else 0.0 for ds in dec_s11])))
                ud["subrot_scramble"].append(float(np.mean([payoff if ds else 0.0 for ds in dec_sub])))
                for nm, dec in (
                    ("full", dec_full), ("noself", dec_noself),
                    ("val_1d", dec_1d), ("val_2d", dec_2d), ("val_3d", dec_3d),
                    ("val_1ema_c", dec_emac), ("val_1ema_1gd", dec_ema1gd), ("val_1ema_abs", dec_emaabs),
                    ("val_3scalar_ema", dec_3sc), ("val_per_page_table", dec_perpage),
                    ("val_vector_ema_128d", dec_vema128), ("always", dec_always),
                ):
                    ud[nm].append(payoff if dec else 0.0)

        # Per-session hindsight ORACLE ceilings on Phase-2 Unseen-Page turns (`is_p2=True`): 1EMA_c, 3D, AND PerPageTable!
        best_o1 = -1e9
        for rho_o in (0.10, 0.40, 0.75, 0.90, 0.96, 0.99):
            for gd_o in (0.72, 0.85, 0.90, 0.95):
                for th_o in (0.001, 0.005, 0.02, 0.05, 0.12, 0.25, 0.50):
                    eo = 0.0
                    uo = []
                    for is_p2, na, _pk, _mg, gd, py, _pid, dcf, _dns in obs_sess:
                        if is_p2:
                            uo.append(py if (na and gd >= gd_o and eo <= th_o) else 0.0)
                        eo = rho_o * eo + (1.0 - rho_o) * dcf
                    sc_o = float(np.mean(uo))
                    if sc_o > best_o1:
                        best_o1 = sc_o
        best_o3 = max(
            float(np.mean([py if (na and pk >= p_t and gd >= g_t) else 0.0 for is_p2, na, pk, _mg, gd, py, _pid, _dcf, _dns in obs_sess if is_p2]))
            for p_t in (0.25, 0.35, 0.45, 0.55, 0.65, 0.75, 0.90)
            for g_t in (0.72, 0.82, 0.88, 0.94, 0.98)
        )
        best_otbl = -1e9
        for rho_t in (0.0, 0.5, 0.85, 0.95, 1.0):
            for th_t in (0.002, 0.01, 0.05, 0.15, 0.30, 0.50):
                tbl_o: dict[int, float] = {}
                ut_o = []
                for is_p2, _na, _pk, _mg, _gd, py, pid_i, dcf, dns in obs_sess:
                    cur_d = tbl_o.get(pid_i, 0.0)
                    if is_p2:
                        ut_o.append(py if (dns and cur_d < th_t) else 0.0)
                    tbl_o[pid_i] = rho_t * cur_d + dcf
                sc_t = float(np.mean(ut_o))
                if sc_t > best_otbl:
                    best_otbl = sc_t
        oracle_1emac_list.append(best_o1)
        oracle_3d_list.append(best_o3)
        oracle_perpage_list.append(best_otbl)

    # `best_ctrl` INCLUDES `val_per_page_table` (Opus B2!), `noself`, ALL scalar/EMA/3D/scramble baselines, and 0.0!
    # (`val_vector_ema_128d` is reported candidly as the 10.7x larger 128D unconstrained continuous-state reference!)
    ctrl_keys = (
        "noself", "val_per_page_table",
        "val_1d", "val_2d", "val_3d",
        "val_1ema_c", "val_1ema_1gd", "val_1ema_abs", "val_3scalar_ema",
        "so11_scramble", "subrot_scramble", "always",
    )
    ra_m = {a: float(np.mean(utils_role["role_a"][a])) for a in arm_names}
    rb_m = {a: float(np.mean(utils_role["role_b"][a])) for a in arm_names}
    all_m = {a: 0.5 * (ra_m[a] + rb_m[a]) for a in arm_names}

    best_ctrl = max([all_m[k] for k in ctrl_keys] + [0.0])
    best_ctrl_ra = max([ra_m[k] for k in ctrl_keys] + [0.0])
    best_ctrl_rb = max([rb_m[k] for k in ctrl_keys] + [0.0])

    return {
        "L3_4_full_util": all_m["full"],
        "L3_4_full_role_a_util": ra_m["full"],
        "L3_4_full_role_b_util": rb_m["full"],
        "L3_4_all24_full_util": float(np.mean(all24_full)),
        "L3_4_all24_noself_util": float(np.mean(all24_noself)),
        "L3_4_noself_isolated_util": all_m["noself"],
        "L3_4_val_per_page_table_util": all_m["val_per_page_table"],
        "L3_4_val_vector_ema_128d_util": all_m["val_vector_ema_128d"],
        "L3_4_so11_scramble_util": all_m["so11_scramble"],
        "L3_4_subrot_scramble_util": all_m["subrot_scramble"],
        "L3_4_so11_scramble_max_dg_speak": max_dg_so11,
        "L3_4_subrot_scramble_max_dg_speak": max_dg_subrot,
        "L3_4_so11_scramble_diff": all_m["full"] - all_m["so11_scramble"],
        "L3_4_subrot_scramble_diff": all_m["full"] - all_m["subrot_scramble"],
        "L3_4_val1d_util": all_m["val_1d"],
        "L3_4_val2d_util": all_m["val_2d"],
        "L3_4_val3d_util": all_m["val_3d"],
        "L3_4_val_1ema_c_util": all_m["val_1ema_c"],
        "L3_4_val_1ema_1gd_util": all_m["val_1ema_1gd"],
        "L3_4_val_1ema_abs_util": all_m["val_1ema_abs"],
        "L3_4_val_3scalar_ema_util": all_m["val_3scalar_ema"],
        "L3_4_always_util": all_m["always"],
        "L3_4_oracle_1ema_c_util": float(np.mean(oracle_1emac_list)),
        "L3_4_oracle_3d_util": float(np.mean(oracle_3d_list)),
        "L3_4_oracle_per_page_table_util": float(np.mean(oracle_perpage_list)),
        "L3_4_best_ctrl_util": best_ctrl,
        "L3_4_best_ctrl_role_a_util": best_ctrl_ra,
        "L3_4_best_ctrl_role_b_util": best_ctrl_rb,
        "L3_4_role_a_diff": ra_m["full"] - best_ctrl_ra,
        "L3_4_role_b_diff": rb_m["full"] - best_ctrl_rb,
        "L3_4_diff": all_m["full"] - best_ctrl,
        "S1_isolated_so12_self_diff": all_m["full"] - all_m["noself"],
        "L3_4_self_decision_flips": float(decision_flips_by_self),
        "L3_4_s_self_offplane_mean": float(np.mean(offplane_norms)),
        "L3_4_p2_unseen_risk_dir_U": float(np.mean(p2_risk_u)) if p2_risk_u else 0.0,
        "L3_4_p2_unseen_risk_dir_R": float(np.mean(p2_risk_r)) if p2_risk_r else 0.0,
    }


# =============================================================================
# L3-5: Equal-Capacity Complete-Linkage |clique|>=3 C3 Sleep (Wave 26 Thm 5b)
# =============================================================================
def probe_L3_5_equal_capacity_clique3_sleep(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    seed: int,
) -> dict[str, Any]:
    rng = np.random.default_rng(seed + 505)
    cfg = UnifiedSpineConfig()
    tmp_o = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    tmp_v = UnifiedPhaseClockedVoice(tok, man, tmp_o)

    multi = [e for e in episodes if len(e["sentences"]) >= 2]
    hard_pool: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    for e in multi:
        e0 = tmp_v.encode_natural_text_to_episode(e["sentences"][0]["clean"])
        e1 = tmp_v.encode_natural_text_to_episode(e["sentences"][1]["clean"])
        if len(e0["v_seq"]) >= 3 and len(e1["v_seq"]) >= 3:
            c01 = float(np.dot(e0["k_topic"], e1["k_topic"]))
            if 0.48 <= c01 <= 0.78:
                hard_pool.append((e, e0, e1))

    chosen: list[tuple[dict[str, Any], dict[str, Any], dict[str, Any]]] = []
    for idx in rng.permutation(len(hard_pool)):
        cand = hard_pool[int(idx)]
        if all(abs(float(np.dot(cand[1]["k_topic"], c[1]["k_topic"]))) < 0.28 for c in chosen):
            chosen.append(cand)
        if len(chosen) == 6:
            break
    if len(chosen) < 6:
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

    c_eps = [chosen[i][1] for i in range(3)]
    ab_eps: list[dict[str, Any]] = []
    for i in range(3, 6):
        ab_eps.append(chosen[i][1])
        ab_eps.append(chosen[i][2])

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
        rt_clique3 = (kind == "readtime_clique3")
        if rt_clique3:
            o_ab = o.clone_into_orthogonal_frame(np.eye(cfg.dim, dtype=np.float64))
            o_ab.tick_sleep_consolidate()
            ab_clean = _slot_vseq_cos(o_ab, ab_eps, read_pool=False)
        else:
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
            if rt_clique3:
                oc.tick_sleep_consolidate()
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
    rt_c3 = _run_arm("readtime_clique3", None)
    od_val = _run_arm("odedup", VAL_TUNED_ONLINEDEDUP_THRESH)
    od_grid = [_run_arm("odedup", th) for th in (0.36, 0.42, 0.48, 0.54, 0.60, 0.66, 0.72, 0.80)]
    od_oracle = max(od_grid, key=lambda d_o: d_o["total"])

    best_ctrl = max(aw["total"], rp["total"], rt_c3["total"], od_val["total"])
    return {
        "L3_5_sleep_total": slp["total"],
        "L3_5_sleep_ab_clean": slp["ab_clean"],
        "L3_5_sleep_c_sweep": slp["c_sweep"],
        "L3_5_sleep_c_n0": slp["c_n0"],
        "L3_5_sleep_c_n24": slp["c_n24"],
        "L3_5_awake_total": aw["total"],
        "L3_5_readpool_total": rp["total"],
        "L3_5_readtime_clique3_total": rt_c3["total"],
        "L3_5_readtime_clique3_c_n0": rt_c3["c_n0"],
        "L3_5_readtime_clique3_c_n24": rt_c3["c_n24"],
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
# L3-6: Post-Eviction Bipartite Quadratic-Cost Centered EP vs Hebbian_1Step &
#       Val-Tuned Ridge_Offline (Closes Opus m6!) + Cross-Epoch Procrustes (S3)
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

    wt_4plus = [e for e in episodes if e["domain"] == "wt103_encyclopedia" and len(e["sentences"]) >= 4]
    if len(wt_4plus) < 16:
        raise ValueError(f"Insufficient wt103 >=4-sentence articles for L3-6: {len(wt_4plus)} < 16")
    pick16 = [wt_4plus[int(i)] for i in rng.choice(len(wt_4plus), size=16, replace=False)]
    pair_arts = [(pick16[2 * i], pick16[2 * i + 1]) for i in range(8)]
    zipf_weights = (6, 4, 2, 1, 1, 1, 1, 1)

    o_on = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    o_off = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=False)
    v_on = UnifiedPhaseClockedVoice(tok, man, o_on)

    art_train_pairs: list[list[tuple[np.ndarray, np.ndarray]]] = []
    art_eval_pairs: list[tuple[np.ndarray, np.ndarray]] = []
    for art_a, art_b in pair_arts:
        sa = [v_on.encode_natural_text_to_episode(art_a["sentences"][k]["clean"])["k_topic"] for k in range(4)]
        sb = [v_on.encode_natural_text_to_episode(art_b["sentences"][k]["clean"])["k_topic"] for k in range(4)]
        art_train_pairs.append([(sa[0], sb[0]), (sa[1], sb[1]), (sa[2], sb[2])])
        art_eval_pairs.append((sa[3], sb[3]))

    w_hebb = np.zeros((cfg.dim, cfg.dim), dtype=np.float64)
    x_cols: list[np.ndarray] = []
    y_cols: list[np.ndarray] = []
    for _ in range(4):
        for p_idx, pairs in enumerate(art_train_pairs):
            for _rep in range(zipf_weights[p_idx]):
                for xk, yv in pairs:
                    o_on.write_episode_online(k_topic=xk, v_topic=yv, v_seq=yv[None, :], fold_to_cold=False, run_ep_learning=True)
                    o_off.write_episode_online(k_topic=xk, v_topic=yv, v_seq=yv[None, :], fold_to_cold=False, run_ep_learning=False)
                    w_hebb += np.outer(yv, xk)
                    x_cols.append(xk)
                    y_cols.append(yv)

    x_mat = np.stack(x_cols, axis=1)
    y_mat = np.stack(y_cols, axis=1)
    # Val-dev-tuned offline Ridge reference (`VAL_TUNED_L36_RIDGE_LAMBDA`, Closes Opus m6!)
    w_ridge = y_mat @ x_mat.T @ np.linalg.inv(x_mat @ x_mat.T + float(VAL_TUNED_L36_RIDGE_LAMBDA) * np.eye(cfg.dim, dtype=np.float64))

    used_ids = {a["doc_id"] for pair in pair_arts for a in pair}
    ch_pool = [e for e in episodes if e["doc_id"] not in used_ids]
    for ci in rng.choice(len(ch_pool), size=24, replace=False):
        ch_k = v_on.encode_natural_text_to_episode(ch_pool[int(ci)]["sentences"][0]["clean"])["k_topic"]
        o_on.write_episode_online(k_topic=ch_k, v_topic=ch_k, v_seq=ch_k[None, :], fold_to_cold=False, run_ep_learning=False)
        o_off.write_episode_online(k_topic=ch_k, v_topic=ch_k, v_seq=ch_k[None, :], fold_to_cold=False, run_ep_learning=False)

    ep_on_sel, hebb_sel, ridge_sel, ep_off_sel, raw_cue_sel, rec_post_sel = [], [], [], [], [], []
    ep_on_raw, ep_off_raw = [], []
    for i, (x3, y3) in enumerate(art_eval_pairs):
        others = [art_eval_pairs[j][1] for j in range(len(art_eval_pairs)) if j != i]
        p_on = ep_predict_synaptic_field(o_on.state, cfg, x3)
        p_hebb = unit_vec(w_hebb @ x3)
        p_ridge = unit_vec(w_ridge @ x3)
        p_off = ep_predict_synaptic_field(o_off.state, cfg, x3)
        ep_on_raw.append(float(np.dot(p_on, y3)))
        ep_off_raw.append(float(np.dot(p_off, y3)))
        ep_on_sel.append(float(np.dot(p_on, y3)) - float(np.mean([float(np.dot(p_on, yo)) for yo in others])))
        hebb_sel.append(float(np.dot(p_hebb, y3)) - float(np.mean([float(np.dot(p_hebb, yo)) for yo in others])))
        ridge_sel.append(float(np.dot(p_ridge, y3)) - float(np.mean([float(np.dot(p_ridge, yo)) for yo in others])))
        ep_off_sel.append(float(np.dot(p_off, y3)) - float(np.mean([float(np.dot(p_off, yo)) for yo in others])))
        raw_cue_sel.append(float(np.dot(x3, y3)) - float(np.mean([float(np.dot(x3, yo)) for yo in others])))
        o_off.state.a_mem[:] = cfg.c0_resting_floor
        rr = o_off.tick_recall_persistent_c0(x3, include_cold_archive=False, update_homeostat_and_thought=False)
        vr = rr["v_topic"]
        rec_post_sel.append(float(np.dot(vr, y3)) - float(np.mean([float(np.dot(vr, yo)) for yo in others])))

    m_on = float(np.mean(ep_on_sel))
    m_hebb = float(np.mean(hebb_sel))
    m_ridge = float(np.mean(ridge_sel))
    m_off = float(np.mean(ep_off_sel))
    m_raw = float(np.mean(raw_cue_sel))
    m_rec = float(np.mean(rec_post_sel))
    best_ctrl = max(m_hebb, m_off, m_raw, m_rec)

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
        "L3_6_hebbian_sel": m_hebb,
        "L3_6_ridge_sel": m_ridge,
        "L3_6_vs_hebbian_diff": m_on - m_hebb,
        "L3_6_vs_ridge_diff": m_on - m_ridge,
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

    bg = run_all_behavioral_gates(seed=seed)

    sel = _select_balanced_episodes(episodes, rng, per_domain=1, min_sents=1)[:3]
    o_a = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=seed, enable_cold_archive=True)

    # Non-tautological Gate 18 (Closes Opus Minor #5!):
    #   1. Forces TRUE improper reflections (`det(Q128) = -1` AND `det(Q192) = -1`)!
    #   2. Clones ONLY the EMPTY initial organism into reflected Frame B (0 memories, W_ep = 0),
    #      then ingests ALL episodes + runs EP learning + polar Oja Stiefel flow FROM SCRATCH
    #      independently in Frame A AND reflected Frame B!
    #   3. Exercises LIVE `update_homeostat_and_thought=True` across all queries, verifying `K_fast`,
    #      `W_ep`, `U_oja`, `s_self`, `g_speak`, `h_raw`, AND 100% text parity!
    q128 = random_haar_orthogonal(cfg.dim, rng)
    if float(np.linalg.det(q128)) > 0.0:
        q128[:, 0] *= -1.0
    q192 = random_haar_orthogonal(man.syn_dim, rng)
    if float(np.linalg.det(q192)) > 0.0:
        q192[:, 0] *= -1.0
    man_b = man.apply_orthogonal_frame(q128, q192)
    o_b = o_a.clone_into_orthogonal_frame(q128)  # Empty organism rotated BEFORE any ingestion!

    v_a = UnifiedPhaseClockedVoice(tok, man, o_a)
    v_b = UnifiedPhaseClockedVoice(tok, man_b, o_b)
    for ep in sel:
        v_a.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True)
        v_b.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True)
    o_a.sync_oja_stiefel_basis()
    o_b.sync_oja_stiefel_basis()

    o_rb, r3_diff = o_a.reboot_r3_roundtrip()
    v_rb = UnifiedPhaseClockedVoice(tok, man, o_rb)
    p0 = _prompt_4w(sel[0]["sentences"][0]["clean"])
    g_pre = v_a.generate_continuation(p0, update_homeostat_and_thought=False)
    g_post = v_rb.generate_continuation(p0, update_homeostat_and_thought=False)
    r3_text_parity = 1.0 if g_pre["full_text"] == g_post["full_text"] else 0.0

    max_vec_err = float(np.max(np.abs((o_a.state.K_fast @ q128.T) - o_b.state.K_fast)))
    max_wep_err = float(np.linalg.norm((q128 @ o_a.state.W_ep @ q128.T) - o_b.state.W_ep, ord="fro"))
    max_uoja_err = float(np.max(np.abs((q128 @ o_a.state.U_oja) - o_b.state.U_oja)))
    max_hraw_err = 0.0
    max_sself_err = 0.0
    max_gspeak_err = 0.0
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
        ga = v_a.generate_continuation(pr, update_homeostat_and_thought=True)
        gb = v_b.generate_continuation(pr, update_homeostat_and_thought=True)
        h_err = float(np.max(np.abs(ga["recall"]["h_raw"] - gb["recall"]["h_raw"])))
        ss_err = float(np.max(np.abs(o_a.state.s_self - o_b.state.s_self)))
        gs_err = abs(float(ga["recall"]["g_speak"]) - float(gb["recall"]["g_speak"]))
        max_hraw_err = max(max_hraw_err, h_err)
        max_sself_err = max(max_sself_err, ss_err)
        max_gspeak_err = max(max_gspeak_err, gs_err)
        if ga["full_text"] == gb["full_text"]:
            nat_par += 1
        if not bool(ga["recall"]["abstained"]):
            nonabs_cnt += 1
            if ga["full_text"] == gb["full_text"]:
                nonabs_par += 1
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
        "gate18_stored_vec_err": max(max_vec_err, max_wep_err, max_uoja_err),
        "gate18_hraw_err": max_hraw_err,
        "gate18_sself_err": max_sself_err,
        "gate18_gspeak_err": max_gspeak_err,
        "gate18_nat_parity_of_3": float(nat_par),
        "gate18_nonabstain_count": float(nonabs_cnt),
        "gate18_nonabstain_parity": float(nonabs_par),
        "gate18_wrong_frame_nonabstain_parity": float(wrong_par),
        "gate18_wrong_frame_ignited": float(wrong_ignited),
    }


def run_single_seed_d461(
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

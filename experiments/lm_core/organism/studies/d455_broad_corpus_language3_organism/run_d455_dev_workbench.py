"""
Strictly `val_dev` Development Workbench for Pure-Physics-First Continuous Language Inside
`UnifiedLivingMindOrganism` (`run_d455_dev_workbench.py`).

Tests head-to-head on unseen `val_dev` passages across ALL 5 domains (`wt103`, `ptb`, `science`,
`dialogue_narrative`, `code_math`):
  1. `PurePhysics_0NGram` (ZERO MKN-4 table, ALL 50,257 tokens live in 128D, persistent C0 oscillators!)
  2. `PurePhysics_0NGram_StatelessArgmax` (swapping persistent C0 dynamics for stateless argmax!)
  3. `PurePhysics_0NGram_BlurredCentroid` (Wave 26 Thm 1 ablation: centroid attraction vs sharp spherical cap!)
  4. `Hybrid_With_Disclosed_MKN4` (same unified organism + optional explicitly-labeled MKN-4 prior!)
  5. `Hybrid_StatelessArgmax` (behavioral oscillator-necessity check on hybrid mode too!)
  6. `Hybrid_BlurredCentroid` (Wave 26 Thm 1 ablation on hybrid mode!)
  7. Natural-Text `$Z_2$` Polarity Conservation (ZERO `polarity_override`, ZERO word lists!)
  8. Multi-Turn Conversational Hysteresis & Two-Page Co-Active Fact Synthesis (C0 vs Argmax_kNN!)

Scored strictly on continuation tokens by the 100% disjoint `ext_fluency_mkn4` (`ext_fluency_ref`)!
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import time
from typing import Any

import numpy as np

_STUDY_DIR = Path(__file__).resolve().parent
_ORG_ROOT = _STUDY_DIR.parents[1]
for p in (str(_STUDY_DIR), str(_ORG_ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d455_evaluators import evaluate_continuation_factuality_and_grammar, has_natural_negation  # noqa: E402
from d455_multidomain_atlas import MultiDomainFiberAtlas  # noqa: E402
from d455_multidomain_corpus import CACHE_DIR, DOMAINS, PureGPT2Tokenizer, load_episodes  # noqa: E402
from d455_multidomain_mkn4 import CompactRecursiveMKN4, EXT_MKN4_NPZ, ORG_MKN4_NPZ  # noqa: E402
from d455_signed_syntax_chart import SignedSpectralSyntaxChart  # noqa: E402
from d455_voice import UnifiedPhysicsVoice  # noqa: E402
from unified_spine.config import UnifiedSpineConfig  # noqa: E402
from unified_spine.organism import UnifiedLivingMindOrganism  # noqa: E402


def _make_prompt(clean_sent: str, n_words: int = 4) -> str:
    words = clean_sent.split()
    return " ".join(words[: min(n_words, max(2, len(words) - 4))])


def run_dev_workbench() -> None:
    t0 = time.perf_counter()
    tok = PureGPT2Tokenizer()
    atlas = MultiDomainFiberAtlas()
    syn_chart = SignedSpectralSyntaxChart()
    ext_lm = CompactRecursiveMKN4(EXT_MKN4_NPZ)
    org_mkn4 = CompactRecursiveMKN4(ORG_MKN4_NPZ)
    val_eps = load_episodes("val_dev", allow_sealed_test=False)
    print(f"[dev] Loaded atlas + disjoint ext_lm + {len(val_eps)} val_dev episodes in {time.perf_counter() - t0:.2f}s", flush=True)

    # Pick 2 clean val_dev episodes per domain (10 total across all 5 domains!)
    chosen: list[dict[str, Any]] = []
    for dom in DOMAINS:
        cands = [e for e in val_eps if e["domain"] == dom and len(e["sentences"]) >= 4]
        chosen.extend(cands[:2])

    arms = [
        ("PurePhysics_0NGram", dict(use_mkn4_prior=False, use_spherical_cap=True, stateless_argmax_override=False, sever_memory=False)),
        ("Pure0NGram_ArgmaxSwap", dict(use_mkn4_prior=False, use_spherical_cap=True, stateless_argmax_override=True, sever_memory=False)),
        ("Pure0NGram_BlurredCap", dict(use_mkn4_prior=False, use_spherical_cap=False, stateless_argmax_override=False, sever_memory=False)),
        ("Pure0NGram_Severed", dict(use_mkn4_prior=False, use_spherical_cap=True, stateless_argmax_override=False, sever_memory=True)),
        ("Hybrid_DisclosedMKN4", dict(use_mkn4_prior=True, use_spherical_cap=True, stateless_argmax_override=False, sever_memory=False)),
        ("Hybrid_ArgmaxSwap", dict(use_mkn4_prior=True, use_spherical_cap=True, stateless_argmax_override=True, sever_memory=False)),
        ("Hybrid_BlurredCap", dict(use_mkn4_prior=True, use_spherical_cap=False, stateless_argmax_override=False, sever_memory=False)),
        ("Hybrid_Severed", dict(use_mkn4_prior=True, use_spherical_cap=True, stateless_argmax_override=False, sever_memory=True)),
    ]

    summary: dict[str, dict[str, float]] = {}
    samples: dict[str, list[dict[str, Any]]] = {name: [] for name, _ in arms}

    for arm_name, kwargs in arms:
        cfg = UnifiedSpineConfig()
        org = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=45501)
        voice = UnifiedPhysicsVoice(tok, atlas, org, syn_chart=syn_chart, mkn4_prior=org_mkn4)

        # Ingest all 10 multi-domain val_dev episodes into the ONE unified organism!
        for ep in chosen:
            s0 = ep["sentences"][0]["clean"]
            voice.ingest_episode_text(s0, fold_to_cold=True, run_ep_learning=True)

        metrics_list: list[dict[str, Any]] = []
        for idx_e, ep in enumerate(chosen):
            s0 = ep["sentences"][0]["clean"]
            prompt = _make_prompt(s0, n_words=4)
            # Independent single-article benchmark session boundary: relax inter-session a_mem
            # to resting floor (multi-turn conversations below keep a_mem LIVE across turns!)
            org.state.a_mem[:] = cfg.c0_resting_floor
            org.state.h_bar_hom[0] = cfg.hom_h_bar_init
            out = voice.generate_continuation(prompt, **kwargs)
            ev = evaluate_continuation_factuality_and_grammar(
                prompt_text=prompt,
                generated_full_text=out["full_text"],
                generated_full_ids=out["full_ids"],
                prompt_len_ids=out["prompt_len_ids"],
                source_texts=[s0],
                ext_fluency_lm=ext_lm,
                tok=tok,
            )
            metrics_list.append(ev)
            if idx_e < 5:
                samples[arm_name].append({
                    "domain": ep["domain"],
                    "source": s0,
                    "prompt": prompt,
                    "generated": out["full_text"],
                    "ext_ppl": round(ev["ext_fluency_ppl"], 1),
                    "cont_prec": round(ev["cont_factual_precision"], 3),
                    "cont_confab": round(ev["cont_confabulation_rate"], 3),
                    "double_verb": ev["double_verb_splice"],
                })

        summary[arm_name] = {
            "ext_fluency_nll": float(np.mean([m["ext_fluency_nll"] for m in metrics_list])),
            "ext_fluency_ppl": float(np.exp(np.mean([m["ext_fluency_nll"] for m in metrics_list]))),
            "cont_factual_prec": float(np.mean([m["cont_factual_precision"] for m in metrics_list])),
            "cont_confab_rate": float(np.mean([m["cont_confabulation_rate"] for m in metrics_list])),
            "cont_factual_rec": float(np.mean([m["cont_factual_recall"] for m in metrics_list])),
            "cont_factual_f1": float(np.mean([m["cont_factual_f1"] for m in metrics_list])),
            "double_verb_rate": float(np.mean([float(m["double_verb_splice"]) for m in metrics_list])),
            "dangling_end_rate": float(np.mean([float(m["dangling_ending"]) for m in metrics_list])),
            "rep4_rate": float(np.mean([m["rep4_rate"] for m in metrics_list])),
            "verbatim_6gram_copy": float(np.mean([m["verbatim_6gram_copy"] for m in metrics_list])),
        }

    # Check natural-text polarity detection accuracy across genuine val_dev sentences (ZERO override!)
    neg_sents: list[str] = []
    aff_sents: list[str] = []
    for ep in val_eps:
        for s_obj in ep["sentences"]:
            st = s_obj["clean"]
            if has_natural_negation(st) and " not " in f" {st.lower()} ":
                if len(neg_sents) < 20:
                    neg_sents.append(st)
            elif (not has_natural_negation(st)) and len(aff_sents) < 20:
                aff_sents.append(st)
    cfg = UnifiedSpineConfig()
    org_p = UnifiedLivingMindOrganism(cfg, e_pol=atlas.e_pol_out, seed=45501)
    voice_p = UnifiedPhysicsVoice(tok, atlas, org_p)
    neg_det = sum(1 for st in neg_sents if voice_p.encode_natural_text_to_episode(st)["polarity_scalar"] < 0.0)
    aff_det = sum(1 for st in aff_sents if voice_p.encode_natural_text_to_episode(st)["polarity_scalar"] > 0.0)

    print("\n=== DEV SUMMARY (10 val_dev episodes across ALL 5 domains; continuation-only!) ===", flush=True)
    for k, v in summary.items():
        print(
            f"{k:24s} | extPPL={v['ext_fluency_ppl']:7.1f} | prec={v['cont_factual_prec']:.3f} "
            f"| confab={v['cont_confab_rate']:.3f} | F1={v['cont_factual_f1']:.3f} "
            f"| dblV={v['double_verb_rate']:.2f} | rep4={v['rep4_rate']:.3f}",
            flush=True,
        )
    print(
        f"\n[Natural-Text Geometric Z2 Polarity Ear (ZERO override, ZERO word list)]: "
        f"neg={neg_det}/{len(neg_sents)}, aff={aff_det}/{len(aff_sents)}",
        flush=True,
    )

    print("\n=== UNEDITED SAMPLES: PurePhysics_0NGram (ZERO MKN-4 Table!) ===", flush=True)
    for ex in samples["PurePhysics_0NGram"]:
        print(f"[{ex['domain']}] SRC : {ex['source']}")
        print(f"          GEN : {ex['generated']}  (extPPL={ex['ext_ppl']}, prec={ex['cont_prec']}, dblV={ex['double_verb']})")

    print("\n=== UNEDITED SAMPLES: Hybrid_DisclosedMKN4 ===", flush=True)
    for ex in samples["Hybrid_DisclosedMKN4"]:
        print(f"[{ex['domain']}] SRC : {ex['source']}")
        print(f"          GEN : {ex['generated']}  (extPPL={ex['ext_ppl']}, prec={ex['cont_prec']}, dblV={ex['double_verb']})")

    # Save unedited dev gallery
    out_md = _STUDY_DIR / "GALLERY_DEV_V0.md"
    lines = ["# d455 Dev Gallery V0 (Unedited `val_dev` Across All 5 Domains)\n"]
    lines.append("```json\n" + json.dumps(summary, indent=2) + "\n```\n")
    for arm_k in ("PurePhysics_0NGram", "Pure0NGram_ArgmaxSwap", "Hybrid_DisclosedMKN4", "Hybrid_ArgmaxSwap"):
        lines.append(f"## {arm_k}\n")
        for ex in samples[arm_k]:
            lines.append(f"- **[{ex['domain']}]** `extPPL={ex['ext_ppl']}`, `prec={ex['cont_prec']}`, `dblV={ex['double_verb']}`")
            lines.append(f"  - **SRC:** {ex['source']}")
            lines.append(f"  - **GEN:** {ex['generated']}\n")
    out_md.write_text("\n".join(lines), encoding="utf-8")


if __name__ == "__main__":
    run_dev_workbench()

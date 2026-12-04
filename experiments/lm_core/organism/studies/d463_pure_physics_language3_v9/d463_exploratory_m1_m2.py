"""
Stage S23 (`d463_pure_physics_language3_v9`) — Strictly Additive Post-Audit Exploratory Sensitivity
Analysis (`d463_exploratory_m1_m2.py`) Addressing Opus 5.5 R1 Majors `M1` and `M2` (and Minor `m7`).

ZERO mutations to ANY locked file in `PREREG_LOCK.json`, `results_d463.json`, `REPORT.md`, or
`SPEECH_GALLERY.md`.

Clearly labelled EXPLORATORY POST-AUDIT SENSITIVITY (NOT PREREGISTERED):
  1. Verifies `PREREG_LOCK.json` custody intact before running.
  2. (`M2`) Computes exact `2^20` DP Wilcoxon paired contrasts on locked `results_d463.json`
     (`271` docs), explicitly including **`Full_12D_SO12 - ValTuned_VectorEMA_128D`** plus all
     parity/strong-baseline comparisons (`ValTuned_ArgmaxKNN`, `Matched_ArgmaxKNN`,
     `Schmitt_Trigger_kNN`, `Ridge_Offline`).
  3. (`M1`) Drops ALL `45` docs in `d463_test_episodes_SEALED.json` that share ANY `doc_id` OR
     exact sentence with ANY prior `d455..d462` eval/cal JSON (including `d455`/`d456` val+test
     and `d460_ext_human_cal.json`), leaving `226` strictly zero-overlap docs (`1,825` sentences),
     and re-evaluates all `n = 20` confirmatory seeds (`46311..46330`) using the exact locked
     `d463` organism and probes.
  4. (`m7`) Attaches a strict runtime MKN-4 access counter across ALL `20` seeds proving `0`
     MKN-4 accesses in `FactoredSpectral_C0` (and every non-hybrid arm) across all `480` turns.
"""
from __future__ import annotations

import json
from pathlib import Path
import sys
import time
from typing import Any

import numpy as np

STUDY_DIR = Path(__file__).resolve().parent
STUDIES_ROOT = STUDY_DIR.parent
CACHE_DIR = STUDY_DIR / "cache"
if str(STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(STUDY_DIR))

from d463_atlas import CompactSpectralManifold, MANIFOLD_META  # noqa: E402
from d463_corpus import PureGPT2Tokenizer, sha256_file  # noqa: E402
from d463_mkn4 import CompactRecursiveMKN4  # noqa: E402
from d463_probes import run_single_seed_d461  # noqa: E402
from run_d463 import (  # noqa: E402
    CONFIRMATORY_SEEDS,
    _summarize_and_score,
    exact_wilcoxon_signed_rank_two_sided,
    verify_prereg_lock,
)


class _AuditedMKN4Wrapper:
    """Wraps CompactRecursiveMKN4 to count all calls and verify zero access outside Hybrid_DisclosedMKN4."""

    def __init__(self, inner: CompactRecursiveMKN4) -> None:
        self._inner = inner
        self.total_calls: int = 0

    def log_probs_all_vocab(self, ctx: list[int]) -> np.ndarray:
        self.total_calls += 1
        return self._inner.log_probs_all_vocab(ctx)

    def __getattr__(self, name: str) -> Any:
        return getattr(self._inner, name)


def _paired_contrast(rows: list[dict[str, Any]], key_a: str, key_b: str, label: str) -> dict[str, Any]:
    diffs = [float(r[key_a]) - float(r[key_b]) for r in rows]
    w = exact_wilcoxon_signed_rank_two_sided(diffs)
    return {
        "label": label,
        "key_a": key_a,
        "key_b": key_b,
        "mean_a": float(np.mean([float(r[key_a]) for r in rows])),
        "mean_b": float(np.mean([float(r[key_b]) for r in rows])),
        "mean_diff": float(np.mean(diffs)),
        "std_diff": float(np.std(diffs, ddof=1)) if len(diffs) > 1 else 0.0,
        "min_diff": float(np.min(diffs)),
        "max_diff": float(np.max(diffs)),
        **w,
    }


def _filter_strict_d455_d462_overlap(
    test_eps: list[dict[str, Any]],
) -> tuple[list[dict[str, Any]], dict[str, Any]]:
    prior_doc_ids: set[str] = set()
    prior_sents: set[str] = set()
    by_file: dict[str, dict[str, int]] = {}

    test_doc_ids = {ep["doc_id"] for ep in test_eps}
    test_sents = {s["clean"].strip() for ep in test_eps for s in ep["sentences"]}

    prior_files = sorted(STUDIES_ROOT.glob("d45[5-9]*/cache/*.json")) + sorted(
        STUDIES_ROOT.glob("d46[0-2]*/cache/*.json")
    )
    scanned_files: list[str] = []
    for p in prior_files:
        if any(k in p.name for k in ("manifest", "meta", "lexicon")):
            continue
        scanned_files.append(f"{p.parent.parent.name}/{p.name}")
        data = json.loads(p.read_text(encoding="utf-8"))
        f_docs: set[str] = set()
        f_sents: set[str] = set()
        if isinstance(data, list):
            for item in data:
                if not isinstance(item, dict):
                    continue
                if "doc_id" in item:
                    f_docs.add(str(item["doc_id"]))
                if "sentences" in item and isinstance(item["sentences"], list):
                    for s in item["sentences"]:
                        txt = s["clean"] if isinstance(s, dict) and "clean" in s else str(s)
                        f_sents.add(txt.strip())
                elif "clean" in item:
                    f_sents.add(str(item["clean"]).strip())
                elif "text" in item:
                    f_sents.add(str(item["text"]).strip())
        prior_doc_ids |= f_docs
        prior_sents |= f_sents
        dh = len(f_docs & test_doc_ids)
        sh = len(f_sents & test_sents)
        if dh or sh:
            by_file[f"{p.parent.parent.name}/{p.name}"] = {"doc_id_hits": dh, "sent_hits": sh}

    dropped_ids: set[str] = set()
    for ep in test_eps:
        if ep["doc_id"] in prior_doc_ids or any(s["clean"].strip() in prior_sents for s in ep["sentences"]):
            dropped_ids.add(ep["doc_id"])

    clean_eps = [ep for ep in test_eps if ep["doc_id"] not in dropped_ids]
    # Verify zero overlap in clean_eps
    rem_doc_hits = sum(1 for ep in clean_eps if ep["doc_id"] in prior_doc_ids)
    rem_sent_hits = sum(
        1 for ep in clean_eps for s in ep["sentences"] if s["clean"].strip() in prior_sents
    )
    if rem_doc_hits != 0 or rem_sent_hits != 0:
        raise RuntimeError(f"Clean filter failed: rem_doc_hits={rem_doc_hits}, rem_sent_hits={rem_sent_hits}")

    domains = sorted({ep["domain"] for ep in test_eps})
    audit = {
        "n_prior_eval_cal_files_scanned": len(scanned_files),
        "n_prior_unique_doc_ids_d455_d462": len(prior_doc_ids),
        "n_prior_unique_sentences_d455_d462": len(prior_sents),
        "overlap_by_prior_file": by_file,
        "n_test_docs_original": len(test_eps),
        "n_test_docs_dropped": len(dropped_ids),
        "n_test_docs_clean": len(clean_eps),
        "n_test_sents_original": sum(len(ep["sentences"]) for ep in test_eps),
        "n_test_sents_clean": sum(len(ep["sentences"]) for ep in clean_eps),
        "dropped_by_domain": {
            d: sum(1 for ep in test_eps if ep["domain"] == d and ep["doc_id"] in dropped_ids) for d in domains
        },
        "clean_docs_by_domain": {
            d: sum(1 for ep in clean_eps if ep["domain"] == d) for d in domains
        },
        "clean_sents_by_domain": {
            d: sum(len(ep["sentences"]) for ep in clean_eps if ep["domain"] == d) for d in domains
        },
        "verified_remaining_doc_id_overlap": rem_doc_hits,
        "verified_remaining_sentence_overlap": rem_sent_hits,
        "dropped_doc_ids_sorted": sorted(dropped_ids),
    }
    return clean_eps, audit


def main() -> None:
    t0 = time.perf_counter()
    # 1. Verify cryptographic lock custody is 100% intact before running anything
    verify_prereg_lock(verify_sealed_file=True)

    # 2. Load locked confirmatory results (271 docs) and compute M2 exploratory contrasts
    locked_res_path = STUDY_DIR / "results_d463.json"
    locked_res = json.loads(locked_res_path.read_text(encoding="utf-8"))
    locked_rows = locked_res["rows"]

    m2_contrasts_locked_271 = [
        _paired_contrast(
            locked_rows,
            "L3_4_full_util",
            "L3_4_val_vector_ema_128d_util",
            "M2 Exploratory: Full_12D_SO12 vs 10.7x-larger unconstrained ValTuned_VectorEMA_128D",
        ),
        _paired_contrast(
            locked_rows,
            "L3_1_FactoredSpectral_C0_comb24",
            "L3_1_ValTuned_ArgmaxKNN_comb24",
            "Parity Exploratory: FactoredSpectral_C0 vs ValTuned_ArgmaxKNN (comb24)",
        ),
        _paired_contrast(
            locked_rows,
            "L3_1_FactoredSpectral_C0_comb24",
            "L3_1_Matched_ArgmaxKNN_comb24",
            "Parity Exploratory: FactoredSpectral_C0 vs Matched_ArgmaxKNN (comb24)",
        ),
        _paired_contrast(
            locked_rows,
            "L3_2_c0_comp",
            "L3_2_schmitt_knn_comp",
            "Parity Exploratory: Persistent_C0 vs fixed Schmitt_Trigger_kNN(0.30, 0.45)",
        ),
        _paired_contrast(
            locked_rows,
            "L3_6_ep_on_sel",
            "L3_6_ridge_sel",
            "Parity Exploratory: Bipartite_Centered_EP vs ValTuned Ridge_Offline(lambda=2.0)",
        ),
    ]

    # 3. Filter d463_test_episodes_SEALED.json to 226 strictly zero-overlap docs across d455..d462
    test_eps = json.loads((CACHE_DIR / "d463_test_episodes_SEALED.json").read_text(encoding="utf-8"))
    clean_eps, overlap_audit = _filter_strict_d455_d462_overlap(test_eps)

    # 4. Run exact locked d463 probes on all n=20 seeds on clean_226 + verify zero MKN-4 access in C0 across ALL 20 seeds!
    tok = PureGPT2Tokenizer()
    man = CompactSpectralManifold()
    man_meta = json.loads(MANIFOLD_META.read_text(encoding="utf-8"))
    ext_lm = CompactRecursiveMKN4(CACHE_DIR / "d463_ext_fluency_mkn4.npz")
    org_mkn4_raw = CompactRecursiveMKN4(CACHE_DIR / "d463_org_mkn4.npz")
    org_mkn4 = _AuditedMKN4Wrapper(org_mkn4_raw)

    # Also verify full 20-seed PoisonMKN4 guarantee directly inside generate_continuation whenever use_mkn4_prior=False!
    import d463_voice as _vmod

    orig_gen = _vmod.UnifiedPhaseClockedVoice.generate_continuation
    c0_mkn4_violations = [0]
    c0_calls_checked = [0]

    def _guarded_gen(self: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
        use_mkn4 = bool(kwargs.get("use_mkn4_prior", False))
        before = org_mkn4.total_calls
        out = orig_gen(self, *args, **kwargs)
        after = org_mkn4.total_calls
        if not use_mkn4:
            c0_calls_checked[0] += 1
            if after != before:
                c0_mkn4_violations[0] += after - before
                raise RuntimeError(f"MKN-4 accessed ({after - before}x) while use_mkn4_prior=False!")
        return out

    _vmod.UnifiedPhaseClockedVoice.generate_continuation = _guarded_gen  # type: ignore[method-assign]

    clean_rows: list[dict[str, Any]] = []
    try:
        for idx, sd in enumerate(CONFIRMATORY_SEEDS, start=1):
            ts = time.perf_counter()
            row = run_single_seed_d461(
                seed=sd,
                split="test_sealed_clean226_exploratory",
                tok=tok,
                man=man,
                ext_lm=ext_lm,
                org_mkn4=org_mkn4,  # type: ignore[arg-type]
                episodes=clean_eps,
                capture_gallery=False,
            )
            clean_rows.append(row)
            print(
                f"[d463-clean226] seed {sd} ({idx}/20) done in {time.perf_counter() - ts:.1f}s | "
                f"L31={row['L3_1_diff']:+.3f} L32={row['L3_2_diff']:+.2f} "
                f"L33={row['L3_3_diff']:+.3f} L34={row['L3_4_diff']:+.3f} "
                f"L35={row['L3_5_diff']:+.3f} L36={row['L3_6_diff']:+.3f} "
                f"g18={max(row['gate18_stored_vec_err'], row['gate18_hraw_err'], row['gate18_sself_err'], row['gate18_gspeak_err']):.2e}",
                flush=True,
            )
    finally:
        _vmod.UnifiedPhaseClockedVoice.generate_continuation = orig_gen  # type: ignore[method-assign]

    clean_summary = _summarize_and_score(clean_rows, man_meta, poison_ok=(c0_mkn4_violations[0] == 0))
    m2_contrasts_clean_226 = [
        _paired_contrast(
            clean_rows,
            "L3_4_full_util",
            "L3_4_val_vector_ema_128d_util",
            "M2 Exploratory (clean226): Full_12D_SO12 vs 10.7x-larger unconstrained ValTuned_VectorEMA_128D",
        ),
        _paired_contrast(
            clean_rows,
            "L3_1_FactoredSpectral_C0_comb24",
            "L3_1_ValTuned_ArgmaxKNN_comb24",
            "Parity Exploratory (clean226): FactoredSpectral_C0 vs ValTuned_ArgmaxKNN (comb24)",
        ),
        _paired_contrast(
            clean_rows,
            "L3_1_FactoredSpectral_C0_comb24",
            "L3_1_Matched_ArgmaxKNN_comb24",
            "Parity Exploratory (clean226): FactoredSpectral_C0 vs Matched_ArgmaxKNN (comb24)",
        ),
        _paired_contrast(
            clean_rows,
            "L3_2_c0_comp",
            "L3_2_schmitt_knn_comp",
            "Parity Exploratory (clean226): Persistent_C0 vs fixed Schmitt_Trigger_kNN(0.30, 0.45)",
        ),
        _paired_contrast(
            clean_rows,
            "L3_6_ep_on_sel",
            "L3_6_ridge_sel",
            "Parity Exploratory (clean226): Bipartite_Centered_EP vs ValTuned Ridge_Offline(lambda=2.0)",
        ),
    ]

    payload = {
        "analysis_type": "EXPLORATORY_POST_AUDIT_SENSITIVITY_NOT_PREREGISTERED",
        "purpose": "Addresses Claude Opus 5.5 R1 M1 (d455/d456/d460_ext_human_cal 45-doc overlap drop -> clean 226 docs), M2 (explicit Full_12D_SO12 vs ValTuned_VectorEMA_128D paired contrast), and m7 (full 20-seed runtime zero-MKN4 verification).",
        "locked_results_sha256": sha256_file(locked_res_path),
        "prereg_lock_verified_intact": True,
        "runtime_s": float(time.perf_counter() - t0),
        "m7_full_20seed_mkn4_audit": {
            "non_hybrid_generate_continuation_calls_checked": c0_calls_checked[0],
            "mkn4_access_violations_when_use_mkn4_prior_false": c0_mkn4_violations[0],
            "hybrid_disclosed_mkn4_total_calls": org_mkn4.total_calls,
        },
        "m1_overlap_audit": overlap_audit,
        "m2_exploratory_contrasts_locked_271_docs": m2_contrasts_locked_271,
        "m1_clean_226_docs_exploratory_summary": clean_summary,
        "m2_exploratory_contrasts_clean_226_docs": m2_contrasts_clean_226,
        "clean_226_rows": clean_rows,
    }
    out_path = STUDY_DIR / "results_d463_exploratory_m1_m2.json"
    out_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")

    n_prim = sum(1 for p in clean_summary["primaries"] if p["pass_holm_005"])
    n_gates = sum(1 for v in clean_summary["gates"].values() if v)
    print(
        f"EXPLORATORY CLEAN-226 DONE ({payload['runtime_s']:.1f}s): "
        f"{n_prim}/6 primaries, {n_gates}/14 gates, "
        f"m7_violations={c0_mkn4_violations[0]}/{c0_calls_checked[0]} calls | "
        f"M2 locked_271 Full-VectorEMA128D = {m2_contrasts_locked_271[0]['mean_diff']:+.4f} "
        f"({m2_contrasts_locked_271[0]['pos_neg_tie']}, p={m2_contrasts_locked_271[0]['p_exact']:.3e}) | "
        f"M2 clean_226 Full-VectorEMA128D = {m2_contrasts_clean_226[0]['mean_diff']:+.4f} "
        f"({m2_contrasts_clean_226[0]['pos_neg_tie']}, p={m2_contrasts_clean_226[0]['p_exact']:.3e})",
        flush=True,
    )


if __name__ == "__main__":
    main()

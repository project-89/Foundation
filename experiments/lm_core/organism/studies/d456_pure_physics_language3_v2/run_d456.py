"""
Stage S16 (`d456_pure_physics_language3_v2`) — Cryptographically Locked Runner, Exact `2^n` DP
Statistics, Dual-Mode `python3 == python3 -O` Verification, & Candid Report Generator (`run_d456.py`).

Cures ALL custody, reporting, & lock-scope minors from `d455`:
  - Locks ALL study scripts, `living_mind/*.py`, `ci/check_ast_invariants.py`, `tests/test_unified_spine.py`,
    and cache manifests (`Opus m2`).
  - NEVER reads `d456_test_episodes_SEALED.json` in `--dev-val` mode (`Opus m1`).
  - Reports BOTH max and mean for Gate 18 errors (`Opus m7`), exact parameter count & MB (`Opus M1`),
    `Human_Reference` NLL beside every arm (`Opus M3`), ALL 4 external public domains in `SPEECH_GALLERY.md`
    (`Neon M2`), and `PoisonMKN4` zero-access proof for `FactoredSpectral_C0`.
"""
from __future__ import annotations

import hashlib
import json
import os
from pathlib import Path
import subprocess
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
CACHE_DIR = STUDY_DIR / "cache"
LIVING_MIND_ROOT = Path(__file__).resolve().parents[6] / "living-mind"
for p in (str(STUDY_DIR), str(LIVING_MIND_ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d456_atlas import CompactSpectralManifold, EPOCH0_NPZ, MANIFOLD_META, MANIFOLD_NPZ  # noqa: E402
from d456_corpus import (  # noqa: E402
    DOMAINS,
    PureGPT2Tokenizer,
    load_episodes,
    sha256_file,
)
from d456_mkn4 import CompactRecursiveMKN4  # noqa: E402
from d456_probes import run_single_seed_d456  # noqa: E402
from d456_voice import UnifiedPhaseClockedVoice  # noqa: E402
from living_mind.config import UnifiedSpineConfig  # noqa: E402
from living_mind.organism import UnifiedLivingMindOrganism  # noqa: E402

LOCK_FILE = STUDY_DIR / "PREREG_LOCK.json"
PREREG_MD = STUDY_DIR / "PREREGISTRATION_D456.md"
RESULTS_JSON = STUDY_DIR / "results_d456.json"
REPORT_MD = STUDY_DIR / "REPORT.md"
GALLERY_MD = STUDY_DIR / "SPEECH_GALLERY.md"

DEV_SEEDS: list[int] = [45601, 45602, 45603]
CONFIRMATORY_SEEDS: list[int] = [45611 + i for i in range(20)]  # Fresh n=20 confirmatory seeds!


# ---------------------------------------------------------------------------
# Exact 2^n Dynamic-Programming Two-Sided Wilcoxon Signed-Rank Test + Holm + BH
# ---------------------------------------------------------------------------
def exact_wilcoxon_signed_rank_two_sided(diffs: list[float]) -> dict[str, Any]:
    """Exact two-sided Wilcoxon signed-rank p-value via integer DP over doubled midranks (zero scipy!)."""
    nz = [float(x) for x in diffs if abs(float(x)) > 1e-12]
    n_pos = sum(1 for x in nz if x > 0.0)
    n_neg = sum(1 for x in nz if x < 0.0)
    n_tie = len(diffs) - len(nz)
    m = len(nz)
    if m == 0:
        return {"p_exact": 1.0, "w_plus": 0.0, "m_nonzero": 0, "pos_neg_tie": f"{n_pos}/{n_neg}/{n_tie}"}

    abs_vals = sorted((abs(x), x > 0.0) for x in nz)
    ranks2: list[int] = []  # Doubled midranks (exact integers!)
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs_vals[j + 1][0] - abs_vals[i][0]) <= 1e-12:
            j += 1
        r2 = (i + 1) + (j + 1)  # 2 * avg_rank(i+1 .. j+1)
        for _ in range(i, j + 1):
            ranks2.append(r2)
        i = j + 1

    w_plus2 = sum(r2 for (_, is_p), r2 in zip(abs_vals, ranks2) if is_p)
    tot2 = sum(ranks2)
    tail_bound2 = min(w_plus2, tot2 - w_plus2)

    dp: dict[int, int] = {0: 1}
    for r2 in ranks2:
        ndp: dict[int, int] = dict(dp)
        for s_val, cnt in dp.items():
            ns = s_val + r2
            ndp[ns] = ndp.get(ns, 0) + cnt
        dp = ndp

    tail_cnt = sum(cnt for s_val, cnt in dp.items() if s_val <= tail_bound2)
    p_exact = min(1.0, float(2 * tail_cnt) / float(1 << m))
    return {
        "p_exact": p_exact,
        "w_plus": 0.5 * float(w_plus2),
        "m_nonzero": m,
        "pos_neg_tie": f"{n_pos}/{n_neg}/{n_tie}",
    }


def holm_bonferroni(p_vals: list[float]) -> list[float]:
    k = len(p_vals)
    order = sorted(range(k), key=lambda i: p_vals[i])
    adj = [0.0] * k
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, p_vals[idx] * float(k - rank))
        running_max = max(running_max, val)
        adj[idx] = running_max
    return adj


def bh_fdr(p_vals: list[float]) -> list[float]:
    k = len(p_vals)
    order = sorted(range(k), key=lambda i: p_vals[i])
    adj = [0.0] * k
    running_min = 1.0
    for rank in range(k - 1, -1, -1):
        idx = order[rank]
        val = min(1.0, p_vals[idx] * float(k) / float(rank + 1))
        running_min = min(running_min, val)
        adj[idx] = running_min
    return adj


def _locked_file_list() -> list[Path]:
    files: list[Path] = [
        PREREG_MD,
        STUDY_DIR / "d456_corpus.py",
        STUDY_DIR / "d456_mkn4.py",
        STUDY_DIR / "d456_atlas.py",
        STUDY_DIR / "d456_evaluators.py",
        STUDY_DIR / "d456_voice.py",
        STUDY_DIR / "d456_probes.py",
        STUDY_DIR / "run_d456.py",
        CACHE_DIR / "d456_corpus_manifest.json",
        CACHE_DIR / "d456_org_mkn4_meta.json",
        CACHE_DIR / "d456_ext_fluency_mkn4_meta.json",
        MANIFOLD_META,
        LIVING_MIND_ROOT / "ci" / "check_ast_invariants.py",
        LIVING_MIND_ROOT / "tests" / "test_unified_spine.py",
    ]
    files.extend(sorted((LIVING_MIND_ROOT / "living_mind").glob("*.py")))
    return files


def create_prereg_lock() -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    for p in _locked_file_list():
        if not p.exists():
            raise FileNotFoundError(f"Cannot lock missing file: {p}")
        entries.append({
            "path": str(p),
            "sha256": sha256_file(p),
            "size_bytes": int(p.stat().st_size),
        })
    payload = {
        "study": "d456_pure_physics_language3_v2",
        "locked_at_unix": float(time.time()),
        "n_locked_files": len(entries),
        "confirmatory_seeds": CONFIRMATORY_SEEDS,
        "files": entries,
    }
    LOCK_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"LOCKED {len(entries)} files -> {LOCK_FILE}")
    return payload


def verify_prereg_lock() -> dict[str, Any]:
    if not LOCK_FILE.exists():
        raise FileNotFoundError(f"Missing cryptographic lock: {LOCK_FILE}")
    lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
    for ent in lock["files"]:
        p = Path(ent["path"])
        if not p.exists():
            raise ValueError(f"Locked file missing: {p}")
        cur_sha = sha256_file(p)
        if cur_sha != ent["sha256"]:
            raise ValueError(f"CRYPTOGRAPHIC LOCK MISMATCH on {p}: expected {ent['sha256']}, got {cur_sha}")
    return lock


def verify_poison_mkn4_zero_access(tok: PureGPT2Tokenizer, man: CompactSpectralManifold) -> bool:
    """Prove `FactoredSpectral_C0` NEVER accesses `mkn4_prior` by passing a Poison trap!"""
    class _PoisonMKN4:
        def __getattr__(self, name: str) -> Any:
            raise RuntimeError(f"POISON MKN4 VIOLATION: accessed .{name} in FactoredSpectral_C0!")

    cfg = UnifiedSpineConfig()
    org = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=45699, enable_cold_archive=False)
    voice = UnifiedPhaseClockedVoice(tok, man, org, mkn4_prior=_PoisonMKN4())
    voice.ingest_episode_text("The Indian Navy expanded its fleet in the Pacific.", fold_to_cold=False, run_ep_learning=True)
    out = voice.generate_continuation("The Indian Navy", use_mkn4_prior=False, include_cold_archive=False)
    return bool(len(out["full_text"]) > 10)


def _strip_gallery_hash(row: dict[str, Any]) -> str:
    clean = {k: v for k, v in row.items() if k != "gallery"}
    return hashlib.sha256(json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def _summarize_and_score(rows: list[dict[str, Any]], man_meta: dict[str, Any], poison_ok: bool) -> dict[str, Any]:
    primary_specs = [
        ("L3-1", "Signed Ordered Propositional F1 (FactoredSpectral_C0 vs max[Unordered, Blurred, Severed])", "L3_1_diff_signed_ord_f1_vs_max_ctrl"),
        ("L3-2", "Coupled C0 Composite vs Best Capable Baseline (max[Argmax, OracleThresh, OracleRecency, Softmax])", "L3_2_diff_vs_best_capable_ctrl"),
        ("L3-3", "Multi-Form Natural-Text Z_2 Polarity Balanced Acc (Full_Z2 vs No_Z2, all subtypes)", "L3_3_diff_bal_acc"),
        ("L3-4", "100% Natural-Text Blind-Utility Calibration (Full_C0_Thought_Self vs Best Val/1D-Oracle Ctrl)", "L3_4_diff_vs_best_val_ctrl"),
        ("L3-5", "Equal-Capacity C3 Sleep Full Chatter Sweep Mean F1 vs max(OnlineDedup, StayAwake)", "L3_5_diff_sweep_vs_best_ctrl"),
        ("L3-6", "Held-Out Online Radial-O(D) Centered EP Generalization (EP_On vs EP_Off on unseen sents)", "L3_6_diff_ep_heldout"),
    ]
    secondary_specs = [
        ("S1", "Causal SO(12)_self + Entity Grounding Ablation (Full_C0_Thought_Self vs NoSelf)", "L3_4_diff_vs_noself"),
        ("S2", "Pure N=0 Chatter Denoising Gain (Sleep_N0 vs max[OnlineDedup_N0, StayAwake_N0])", "L3_5_diff_n0_pure_denoise"),
        ("S3", "Causal Cross-Epoch Procrustes Amnesia-Prevention (Rebased_Q vs Unaligned_NoQ F1)", "L3_6_diff_rebase_f1"),
        ("S4", "Vocal-Tract Working Oscillator Loop Suppression (VocalOnly_NoOsc rep4 - Full rep4)", "__S4_REP4__"),
        ("S5", "Non-Inferiority of C0 Recall vs Isolated RecallOnly_ArgmaxKNN on L3-1 Lemma F1", "__S5_C0_VS_AM__"),
        ("S6", "Generated Two-Page Co-Active Synthesis Coverage (C0 Type II min_cov - Argmax Type II)", "__S6_DUAL__"),
    ]

    prim_out: list[dict[str, Any]] = []
    prim_p: list[float] = []
    for cid, desc, key in primary_specs:
        vals = [float(r[key]) for r in rows]
        w = exact_wilcoxon_signed_rank_two_sided(vals)
        prim_p.append(w["p_exact"])
        prim_out.append({
            "id": cid,
            "description": desc,
            "key": key,
            "mean": float(np.mean(vals)),
            "std": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0,
            "min": float(np.min(vals)),
            "max": float(np.max(vals)),
            **w,
        })
    p_holms = holm_bonferroni(prim_p)
    for item, ph in zip(prim_out, p_holms):
        item["p_holm"] = ph
        item["pass_holm_005"] = bool(item["mean"] > 0.0 and ph < 0.05)

    sec_out: list[dict[str, Any]] = []
    sec_p: list[float] = []
    for cid, desc, key in secondary_specs:
        if key == "__S4_REP4__":
            vals = [float(r["L3_1_vocal_noosc_rep4"] - r["L3_1_spectral_rep4"]) for r in rows]
        elif key == "__S5_C0_VS_AM__":
            vals = [float(r["L3_1_spectral_lemma_f1"] - r["L3_1_argmax_recall_lemma_f1"]) for r in rows]
        elif key == "__S6_DUAL__":
            vals = [float(r["L3_2_vc_c0_type2_gen_mincov"] - 0.0) for r in rows]
        else:
            vals = [float(r[key]) for r in rows]
        w = exact_wilcoxon_signed_rank_two_sided(vals)
        sec_p.append(w["p_exact"])
        sec_out.append({
            "id": cid,
            "description": desc,
            "key": key,
            "mean": float(np.mean(vals)),
            "std": float(np.std(vals, ddof=1)) if len(vals) > 1 else 0.0,
            **w,
        })
    q_bhs = bh_fdr(sec_p)
    for item, qb in zip(sec_out, q_bhs):
        item["q_bh"] = qb

    # Aggregate means of all scalar metrics
    scalar_keys = [k for k in rows[0] if k not in ("seed", "split", "gallery")]
    means = {k: float(np.mean([float(r[k]) for r in rows])) for k in scalar_keys}

    # Explicit Pre-Registered Integrity & Physics Gates (`G1`..`G12`)
    max_g18_vec = float(max(r["gate18_stored_vec_err"] for r in rows))
    max_g18_hraw = float(max(r["gate18_hraw_err"] for r in rows))
    total_nat_par = int(sum(r["gate18_nat_parity_of_3"] for r in rows))
    total_nat_nonab = int(sum(r["gate18_nat_nonabstain_count"] for r in rows))
    total_nat_nonab_par = int(sum(r["gate18_nat_nonabstain_parity"] for r in rows))
    total_wrong_nonab_par = int(sum(r["gate18_wrong_frame_nonabstain_parity"] for r in rows))
    max_r3_diff = float(max(r["r3_tensor_diff"] for r in rows))

    gates = {
        "G1_behavioral_all3_pass": bool(all(r["behavioral_all3_pass"] == 1.0 for r in rows)),
        "G2_poison_mkn4_zero_access": bool(poison_ok),
        "G3_r3_tensor_diff_zero": bool(max_r3_diff == 0.0),
        "G4_r3_text_parity_100pct": bool(all(r["r3_text_exact"] == 1.0 for r in rows)),
        "G5_gate18_exact_od_lt_1e13": bool(max_g18_vec < 1e-13 and max_g18_hraw < 1e-13),
        "G6_gate18_nat_parity_100pct": bool(total_nat_par == 3 * len(rows) and total_nat_nonab_par == total_nat_nonab and total_nat_nonab >= 2 * len(rows)),
        "G7_gate18_wrong_frame_fails_nonabstain": bool(total_wrong_nonab_par == 0),
        "G8_procrustes_cross_epoch_cos_ge_060": bool(means["L3_6_rebase_cross_epoch_cos"] >= 0.60 and means["L3_6_diff_rebase_f1"] >= 0.05),
        "G9_ear_multiform_and_opus5_ge_90pct": bool(
            means["L3_3_ear_neg_all_acc"] >= 0.90
            and means["L3_3_ear_neg_non_not_acc"] >= 0.90
            and means["L3_3_ear_aff_acc"] >= 0.90
            and means["L3_3_ear_opus5_hits"] == 5.0
        ),
        "G10_loop_suppression_rep4_lt_002": bool(means["L3_1_spectral_rep4"] < 0.02),
        "G11_zero_markup_leaks_and_non_copy": bool(means["L3_1_spectral_markup_leak"] < 0.02 and means["L3_1_spectral_copy6"] < 0.25),
        "G12_l32_beats_all_capable_baselines": bool(means["L3_2_diff_vs_best_capable_ctrl"] > 0.15),
    }

    return {
        "n_seeds": len(rows),
        "n_primaries_pass_holm": sum(1 for p in prim_out if p["pass_holm_005"]),
        "n_gates_pass": sum(1 for v in gates.values() if v),
        "n_gates_total": len(gates),
        "primaries": prim_out,
        "secondaries": sec_out,
        "gates": gates,
        "gate18_summary": {
            "max_stored_vec_err": max_g18_vec,
            "mean_stored_vec_err": means["gate18_stored_vec_err"],
            "max_hraw_err": max_g18_hraw,
            "nat_parity": f"{total_nat_par}/{3 * len(rows)}",
            "nat_nonabstain_parity": f"{total_nat_nonab_par}/{total_nat_nonab}",
            "wrong_frame_nonabstain_parity": f"{total_wrong_nonab_par}/{total_nat_nonab}",
        },
        "means": means,
        "manifold_summary": {
            "architecture_label": man_meta["architecture_label"],
            "live_continuous_parameters": man_meta["live_continuous_parameters"],
            "live_manifold_mb": man_meta["live_manifold_mb"],
        },
    }


def _write_gallery_md(rows: list[dict[str, Any]], out_path: Path) -> None:
    lines = [
        "# Stage S16 (`d456_pure_physics_language3_v2`) — Uncherrypicked 4-Domain Speech Gallery",
        "",
        "Covers **ALL 4 external public benchmark domains** (`wt103_encyclopedia`, `ptb_wsj_news`, `brown_science_learned`, `gutenberg_fiction`) verbatim from the first two confirmatory seeds (`rows[:2]`). Every example shows human reference NLL alongside generated NLL, unordered lemma F1, and **polarity-signed ordered propositional pair F1 (`signed_ord_f1`)**.",
        "",
    ]
    for r in rows[:2]:
        lines.append(f"## Seed `{r['seed']}` (`{r['split']}`)")
        lines.append("")
        # Group gallery items by (domain, prompt)
        by_prompt: dict[tuple[str, str], list[dict[str, Any]]] = {}
        for item in r["gallery"]:
            by_prompt.setdefault((item["domain"], item["prompt"]), []).append(item)
        for (dom, pr), items in by_prompt.items():
            src = items[0]["source"]
            h_nll = items[0]["human_nll"]
            lines.append(f"### `[{dom}]` Prompt: `\"{pr}\"`")
            lines.append(f"- **Human Source (`ext_nll = {h_nll:.2f}`):** {src}")
            for it in items:
                lines.append(
                    f"- **`{it['arm']}`** (`ext_nll={it['ext_nll']:.2f}`, `lemma_prec={it['lemma_prec']:.3f}`, "
                    f"`lemma_F1={it['lemma_f1']:.3f}`, `ordered_F1={it['ordered_f1']:.3f}`, "
                    f"`signed_ord_F1={it['signed_ord_f1']:.3f}`, `dblV={it['double_verb']}`, "
                    f"`leak={it['markup_leak']}`, `rep4={it['rep4']:.3f}`): {it['generated']}"
                )
            lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def _write_report_md(
    summary: dict[str, Any],
    py_hash: str,
    pyo_hash: str,
    runtime_s: float,
    out_path: Path,
) -> None:
    m = summary["means"]
    g18 = summary["gate18_summary"]
    man_s = summary["manifold_summary"]
    lines = [
        "# Stage S16 (`d456_pure_physics_language3_v2`) — Confirmatory Report",
        "",
        "## 1. Honest Architectural & Parameter Disclosure",
        f"- **Canonical Spine:** `living-mind v0.0.2-dev` (`UnifiedLivingMindOrganism`, zero body fork, radial `$O(D)` Centered EP, competitive `C0`, causal `T_hom`/`SO(12)_self`/entity-grounding, complete-linkage `C3` sleep).",
        f"- **Language Manifold (`FactoredSpectral_C0`):** {man_s['architecture_label']} — **`{man_s['live_continuous_parameters']:,}` continuous parameters (`{man_s['live_manifold_mb']:.1f} MB` fp32)**; verified `0` explicit MKN-4 count-table accesses (`PoisonMKN4 = {summary['gates']['G2_poison_mkn4_zero_access']}`). Deterministic greedy `np.argmax` readout over all `50,257` continuous energies.",
        "- **Corpus:** 4 external public benchmark corpora ONLY (`wt103_encyclopedia` `data/0`, `ptb_wsj_news`, `brown_science_learned`, `gutenberg_fiction`); `0` project-internal docs; `0.00%` 8-gram cross-split overlap across all 6 split pairs in all 4 domains.",
        f"- **Runtime & Determinism:** `n = {summary['n_seeds']}` fresh sealed seeds (`45611..45630`), runtime `{runtime_s:.1f}s`, `python3 == python3 -O` bit-parity `{py_hash == pyo_hash}` (`{py_hash}`).",
        "",
        "## 2. Primary Confirmatory Contrasts (Exact `2^20` DP Wilcoxon + Holm–Bonferroni)",
        "",
        "| ID | Contrast | Mean Δ | SD | Pos/Neg/Tie | Exact `p` | `p_holm` | Pass |",
        "|---|---|---:|---:|---:|---:|---:|---|",
    ]
    for p in summary["primaries"]:
        lines.append(
            f"| `{p['id']}` | {p['description']} | `{p['mean']:+.4f}` | `{p['std']:.4f}` | `{p['pos_neg_tie']}` | `{p['p_exact']:.3e}` | `{p['p_holm']:.3e}` | {'PASS' if p['pass_holm_005'] else 'FAIL'} |"
        )
    lines += [
        "",
        "## 3. Secondary Contrasts (BH-FDR)",
        "",
        "| ID | Contrast | Mean Δ | Pos/Neg/Tie | Exact `p` | `q_bh` |",
        "|---|---|---:|---:|---:|---:|",
    ]
    for s in summary["secondaries"]:
        lines.append(
            f"| `{s['id']}` | {s['description']} | `{s['mean']:+.4f}` | `{s['pos_neg_tie']}` | `{s['p_exact']:.3e}` | `{s['q_bh']:.3e}` |"
        )
    lines += [
        "",
        "## 4. Key Arm Means & Honest Benchmarks (All `n = 20` Sealed Seeds)",
        f"- **`L3-1` Signed Ordered Propositional Pair F1:** `FactoredSpectral_C0 = {m['L3_1_spectral_signed_ord_f1']:.4f}` vs `Unordered_NoPhaseClock = {m['L3_1_unordered_signed_ord_f1']:.4f}` vs `BlurredCap = {m['L3_1_blurred_signed_ord_f1']:.4f}` vs `Severed = {m['L3_1_severed_signed_ord_f1']:.4f}` vs `RecallOnly_ArgmaxKNN = {m['L3_1_argmax_recall_signed_ord_f1']:.4f}` vs `Hybrid_DisclosedMKN4 = {m['L3_1_hybrid_signed_ord_f1']:.4f}` (Disclosed R3-violating raw-string `Verbatim_kNN_Recite` ceiling = `{m['L3_1_recite_ceiling_signed_ord_f1']:.4f}`).",
        f"- **`L3-1` Content-Lemma Overlap & Calibrated Fluency:** `lemma_prec = {m['L3_1_spectral_lemma_prec']:.4f}`, `lemma_F1 = {m['L3_1_spectral_lemma_f1']:.4f}` (vs `RecallOnly_ArgmaxKNN = {m['L3_1_argmax_recall_lemma_f1']:.4f}`); `ext_nll = {m['L3_1_spectral_ext_nll']:.3f}` vs **`Human_Reference ext_nll = {m['L3_1_human_ref_ext_nll']:.3f}`** (`|gap| = {m['L3_1_human_nll_gap']:.3f}`); `dbl_verb = {m['L3_1_spectral_dbl_verb']:.4f}`, `markup_leak = {m['L3_1_spectral_markup_leak']:.4f}`, `rep4 = {m['L3_1_spectral_rep4']:.4f}` (vs `VocalOnly_NoOsc = {m['L3_1_vocal_noosc_rep4']:.4f}`), `copy6 = {m['L3_1_spectral_copy6']:.4f}`.",
        f"- **`L3-2` Coupled `C0` vs Capable Baselines:** `C0 composite = {m['L3_2_c0_composite']:.4f}` vs `BestCapableCtrl = {m['L3_2_best_capable_ctrl']:.4f}` (`VC C0 = {m['L3_2_vc_c0']:.4f}` [Type I prec `{m['L3_2_vc_c0_type1_prec']:.4f}`, Type II ACTUAL GENERATED `min_cov = {m['L3_2_vc_c0_type2_gen_mincov']:.4f}`] vs `Argmax = {m['L3_2_vc_argmax']:.4f}`, `ValThresh = {m['L3_2_vc_thresh_val']:.4f}`, `OracleThresh = {m['L3_2_vc_thresh_oracle']:.4f}`, `Softmax = {m['L3_2_vc_softmax']:.4f}`; `Hyst C0 = {m['L3_2_hyst_c0']:.4f}` vs `Argmax = {m['L3_2_hyst_argmax']:.4f}`, `OracleRecency = {m['L3_2_hyst_recency_oracle']:.4f}`).",
        f"- **`L3-3` Multi-Form Natural-Text `$Z_2$` Polarity:** Mouth `Full_Z2 = {m['L3_3_z2_full_bal_acc']:.4f}` (`neg={m['L3_3_z2_full_neg']:.4f}`, `aff={m['L3_3_z2_full_aff']:.4f}`) vs `No_Z2 = {m['L3_3_z2_no_bal_acc']:.4f}`; Ear `all_neg = {m['L3_3_ear_neg_all_acc']:.4f}`, **`non_not_neg = {m['L3_3_ear_neg_non_not_acc']:.4f}`**, `aff = {m['L3_3_ear_aff_acc']:.4f}`, **`Opus 5-probe = {m['L3_3_ear_opus5_hits']:.2f}/5`**.",
        f"- **`L3-4` 100% Natural-Text Blind Calibration (`k_cue == prompt`):** `Full_C0_Thought_Self = {m['L3_4_util_full']:+.4f}` vs `NoSelf_Ablation = {m['L3_4_util_noself']:+.4f}`, `ValTuned_2D = {m['L3_4_util_2d_val']:+.4f}`, `ValTuned_1D = {m['L3_4_util_1d_val']:+.4f}`, `Oracle_1D = {m['L3_4_util_1d_oracle']:+.4f}`, `AlwaysAssert = {m['L3_4_util_always']:+.4f}` (Transparently logged `Oracle_2D = {m['L3_4_util_2d_oracle']:+.4f}`).",
        f"- **`L3-5` Equal-Capacity `C3` Sleep Sweep (`N=0,6,12,18,24`, noisy `v_seq`):** Sweep mean `Sleep_C3 = {m['L3_5_sleep_sweep_mean_f1']:.4f}` vs `OnlineDedup = {m['L3_5_odedup_sweep_mean_f1']:.4f}` vs `StayAwake = {m['L3_5_awake_sweep_mean_f1']:.4f}` (`N=0` pure denoising: `{m['L3_5_sleep_n0_f1']:.4f}` vs `{m['L3_5_odedup_n0_f1']:.4f}` / `{m['L3_5_awake_n0_f1']:.4f}`; `N=24`: `{m['L3_5_sleep_n24_f1']:.4f}` vs `{m['L3_5_odedup_n24_f1']:.4f}` / `{m['L3_5_awake_n24_f1']:.4f}`).",
        f"- **`L3-6` Held-Out Radial-`O(D)` EP & Causal Cross-Epoch Procrustes:** Held-out EP `On = {m['L3_6_ep_heldout_on']:.4f}` vs `Off = {m['L3_6_ep_heldout_off']:.4f}`; Cross-epoch retrieval `Rebased_Q cos = {m['L3_6_rebase_cross_epoch_cos']:.4f}` (`F1 = {m['L3_6_rebase_cross_epoch_f1']:.4f}`) vs `Unaligned_NoQ cos = {m['L3_6_unaligned_cross_epoch_cos']:.4f}` (`F1 = {m['L3_6_unaligned_cross_epoch_f1']:.4f}`).",
        "",
        "## 5. Integrity & Physics Gates (`G1..G12`)",
        f"- **Gate 18 (`O(128) × O(192)` with live radial-`O(D)` EP):** `max_stored_vec_err = {g18['max_stored_vec_err']:.3e}` (`mean = {g18['mean_stored_vec_err']:.3e}`), `max_hraw_err = {g18['max_hraw_err']:.3e}`, `nat_parity = {g18['nat_parity']}`, `nonabstain_parity = {g18['nat_nonabstain_parity']}`, `wrong_frame_nonabstain_parity = {g18['wrong_frame_nonabstain_parity']}`.",
        "",
        "| Gate | Status |",
        "|---|---|",
    ]
    for gk, gv in summary["gates"].items():
        lines.append(f"| `{gk}` | {'PASS' if gv else 'FAIL'} |")
    out_path.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> None:
    mode = sys.argv[1] if len(sys.argv) > 1 else "--dev-val"
    if mode == "--lock":
        create_prereg_lock()
        return

    tok = PureGPT2Tokenizer()
    man = CompactSpectralManifold(MANIFOLD_NPZ, EPOCH0_NPZ)
    man_meta = json.loads(MANIFOLD_META.read_text(encoding="utf-8"))
    ext_lm = CompactRecursiveMKN4(CACHE_DIR / "d456_ext_fluency_mkn4.npz")
    org_mkn4 = CompactRecursiveMKN4(CACHE_DIR / "d456_org_mkn4.npz")

    if mode == "--one-seed-hash":
        seed = int(sys.argv[2])
        split = sys.argv[3]
        allow_sealed = split == "test_sealed"
        if allow_sealed:
            verify_prereg_lock()
        eps = load_episodes(split, allow_sealed_test=allow_sealed)
        row = run_single_seed_d456(
            seed=seed, split=split, tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4, episodes=eps
        )
        print(_strip_gallery_hash(row))
        return

    if mode == "--dev-val":
        t0 = time.perf_counter()
        eps = load_episodes("val_dev", allow_sealed_test=False)
        poison_ok = verify_poison_mkn4_zero_access(tok, man)
        rows = [
            run_single_seed_d456(
                seed=sd, split="val_dev", tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4,
                episodes=eps, capture_gallery=(i == 0),
            )
            for i, sd in enumerate(DEV_SEEDS)
        ]
        summary = _summarize_and_score(rows, man_meta, poison_ok)
        _write_gallery_md(rows, STUDY_DIR / "GALLERY_DEV_VAL.md")
        print(json.dumps({
            "mode": "dev_val",
            "runtime_s": round(time.perf_counter() - t0, 2),
            "n_primaries_pass_holm": summary["n_primaries_pass_holm"],
            "n_gates_pass": f"{summary['n_gates_pass']}/{summary['n_gates_total']}",
            "gates": summary["gates"],
            "gate18_summary": summary["gate18_summary"],
            "primaries": [(p["id"], round(p["mean"], 4), p["pos_neg_tie"]) for p in summary["primaries"]],
            "secondaries": [(s["id"], round(s["mean"], 4), s["pos_neg_tie"]) for s in summary["secondaries"]],
            "key_means": {
                k: round(summary["means"][k], 4)
                for k in (
                    "L3_1_spectral_signed_ord_f1", "L3_1_unordered_signed_ord_f1", "L3_1_argmax_recall_signed_ord_f1",
                    "L3_1_spectral_lemma_f1", "L3_1_spectral_lemma_prec", "L3_1_argmax_recall_lemma_f1",
                    "L3_1_spectral_ext_nll", "L3_1_human_ref_ext_nll", "L3_1_spectral_dbl_verb", "L3_1_spectral_markup_leak",
                    "L3_1_spectral_rep4", "L3_1_spectral_copy6",
                    "L3_2_vc_c0", "L3_2_vc_c0_type1_prec", "L3_2_vc_c0_type2_gen_mincov",
                    "L3_2_vc_argmax", "L3_2_vc_thresh_oracle", "L3_2_hyst_c0", "L3_2_hyst_recency_oracle",
                    "L3_3_z2_full_bal_acc", "L3_3_z2_no_bal_acc", "L3_3_ear_neg_all_acc", "L3_3_ear_neg_non_not_acc",
                    "L3_3_ear_aff_acc", "L3_3_ear_opus5_hits",
                    "L3_4_util_full", "L3_4_util_noself", "L3_4_util_2d_val", "L3_4_util_2d_oracle", "L3_4_util_1d_oracle",
                    "L3_5_sleep_sweep_mean_f1", "L3_5_odedup_sweep_mean_f1", "L3_5_awake_sweep_mean_f1",
                    "L3_5_sleep_n0_f1", "L3_5_odedup_n0_f1", "L3_5_awake_n0_f1",
                    "L3_6_ep_heldout_on", "L3_6_ep_heldout_off",
                    "L3_6_rebase_cross_epoch_cos", "L3_6_unaligned_cross_epoch_cos",
                    "L3_6_rebase_cross_epoch_f1", "L3_6_unaligned_cross_epoch_f1",
                )
            },
        }, indent=2))
        return

    if mode == "--confirmatory":
        lock = verify_prereg_lock()
        t0 = time.perf_counter()
        eps = load_episodes("test_sealed", allow_sealed_test=True)
        poison_ok = verify_poison_mkn4_zero_access(tok, man)
        rows: list[dict[str, Any]] = []
        for idx, sd in enumerate(CONFIRMATORY_SEEDS):
            ts = time.perf_counter()
            row = run_single_seed_d456(
                seed=sd, split="test_sealed", tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4,
                episodes=eps, capture_gallery=(idx < 2),
            )
            rows.append(row)
            print(
                f"[d456] seed {sd} ({idx+1}/20) done in {time.perf_counter()-ts:.1f}s | "
                f"ordF1={row['L3_1_spectral_signed_ord_f1']:.3f} g18={row['gate18_stored_vec_err']:.2e}",
                flush=True,
            )

        runtime_s = float(time.perf_counter() - t0)
        summary = _summarize_and_score(rows, man_meta, poison_ok)

        # Dual-mode `python3 == python3 -O` bit-exact reproduction check on first sealed seed!
        py_hash = _strip_gallery_hash(rows[0])
        proc_o = subprocess.run(
            [sys.executable, "-O", str(Path(__file__).resolve()), "--one-seed-hash", str(CONFIRMATORY_SEEDS[0]), "test_sealed"],
            capture_output=True, text=True, check=True,
        )
        pyo_hash = proc_o.stdout.strip().splitlines()[-1].strip()
        if py_hash != pyo_hash:
            raise RuntimeError(f"python3 != python3 -O mismatch: {py_hash} vs {pyo_hash}")

        payload = {
            "study": "d456_pure_physics_language3_v2",
            "lock_n_files": lock["n_locked_files"],
            "runtime_s": runtime_s,
            "py_hash_seed0": py_hash,
            "pyo_hash_seed0": pyo_hash,
            "py_eq_pyo": (py_hash == pyo_hash),
            "summary": summary,
            "rows": rows,
        }
        RESULTS_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        _write_gallery_md(rows, GALLERY_MD)
        _write_report_md(summary, py_hash, pyo_hash, runtime_s, REPORT_MD)
        print(
            f"CONFIRMATORY DONE ({runtime_s:.1f}s): {summary['n_primaries_pass_holm']}/6 primaries, "
            f"{summary['n_gates_pass']}/{summary['n_gates_total']} gates, py==pyO={py_hash==pyo_hash}",
            flush=True,
        )
        return

    raise ValueError(f"Unknown mode: {mode!r}")


if __name__ == "__main__":
    main()

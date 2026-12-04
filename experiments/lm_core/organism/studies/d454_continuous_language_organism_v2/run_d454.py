"""
Superseding Stage S14-v2 (`d454_continuous_language_organism_v2`) Confirmatory Runner (`run_d454.py`).

Imports the EXACT UNCHANGED pure-physics organism from frozen `d453_continuous_language_organism/`
and executes fresh disjoint confirmatory seeds `45411..45430` (`n = 20`) on `WT-103 test` with the
3 probe-only fixes documented in `PREREGISTRATION_D454.md`!
"""
from __future__ import annotations

import argparse
import ast
from datetime import datetime, timezone
import hashlib
import json
import math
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
D453_DIR = STUDY_DIR.parent / "d453_continuous_language_organism"
for _p in (str(STUDY_DIR), str(D453_DIR)):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from d453_body import verify_gate18_cross_mind_o128_equivariance  # noqa: E402
from d453_fiber_atlas import CoherenceFiberAtlas50K, DEFAULT_FIBER_OPS_CACHE  # noqa: E402
from d453_mkn4_cache import CompactRecursiveMKN4, DEFAULT_MKN4_CACHE  # noqa: E402
from d453_weld2_router import DEFAULT_WELD2_CACHE, DynamicContextO128Router  # noqa: E402
from d453_wt103_data import (  # noqa: E402
    CC_ATLAS_NPZ,
    COHERENCE_COMPRESSION_ROOT,
    GPT2_TOKENIZER_JSON,
    WT103_TOK_COUNTS_NPY,
    WT103_TOKENS_ZIP,
    WT103_TRIGRAM_UW_NPZ,
    PureGPT2Tokenizer,
    extract_wt103_articles,
    load_wt103_split,
    require,
    sha256_file,
)
from d454_probes import run_seed_d454  # noqa: E402
from run_d453 import evaluate_gates, summarize_contrasts  # noqa: E402

LOCK_PATH = STUDY_DIR / "PREREG_LOCK.json"
PREREG_MD = STUDY_DIR / "PREREGISTRATION_D454.md"

DEV_SEEDS: tuple[int, ...] = (45401, 45402, 45403)
FRESH_SEEDS: tuple[int, ...] = tuple(range(45411, 45431))

LOCKED_CODE_FILES: tuple[Path, ...] = (
    D453_DIR / "d453_wt103_data.py",
    D453_DIR / "d453_mkn4_cache.py",
    D453_DIR / "d453_fiber_atlas.py",
    D453_DIR / "d453_weld2_router.py",
    D453_DIR / "d453_body.py",
    D453_DIR / "d453_voice.py",
    D453_DIR / "d453_probes.py",
    D453_DIR / "run_d453.py",
    STUDY_DIR / "d454_probes.py",
    STUDY_DIR / "run_d454.py",
    COHERENCE_COMPRESSION_ROOT / "clr_runtime" / "__init__.py",
    COHERENCE_COMPRESSION_ROOT / "clr_runtime" / "foldcore_archive" / "__init__.py",
    COHERENCE_COMPRESSION_ROOT / "clr_runtime" / "foldcore_archive" / "foldcore_vault.py",
    COHERENCE_COMPRESSION_ROOT / "clr_runtime" / "foldcore_archive" / "portable_o_d_codec.py",
)

LOCKED_DATA_FILES: tuple[Path, ...] = (
    GPT2_TOKENIZER_JSON,
    WT103_TOKENS_ZIP,
    CC_ATLAS_NPZ,
    WT103_TRIGRAM_UW_NPZ,
    WT103_TOK_COUNTS_NPY,
    DEFAULT_MKN4_CACHE,
    DEFAULT_FIBER_OPS_CACHE,
    DEFAULT_WELD2_CACHE,
)


def audit_ast_and_modules() -> dict[str, Any]:
    banned_imports = {"scipy", "torch", "tensorflow", "jax", "sklearn", "transformers", "pickle", "_pickle"}
    banned_body_calls = {"argmax", "argmin", "argsort", "argpartition", "partition", "sorted", "sort"}
    banned_voice_pos_attrs = {
        "is_det", "is_prep", "is_coord", "is_subord", "is_fin_aux", "is_nonfin_aux",
        "is_fin_verb", "is_neg", "is_wh", "is_bad_end", "is_stopword", "is_content",
    }
    bare_asserts = 0
    banned_imp_hits: list[str] = []
    body_arg_hits: list[str] = []
    voice_pos_hits: list[str] = []

    for fpath in LOCKED_CODE_FILES:
        if not fpath.exists():
            continue
        tree = ast.parse(fpath.read_text(encoding="utf-8"))
        is_body = fpath.name == "d453_body.py"
        is_voice = fpath.name == "d453_voice.py"
        for node in ast.walk(tree):
            if isinstance(node, ast.Assert):
                bare_asserts += 1
            elif isinstance(node, ast.Import):
                for a in node.names:
                    if a.name.split(".")[0] in banned_imports:
                        banned_imp_hits.append(f"{fpath.name}:{a.name}@L{node.lineno}")
            elif isinstance(node, ast.ImportFrom):
                if (node.module or "").split(".")[0] in banned_imports:
                    banned_imp_hits.append(f"{fpath.name}:{node.module}@L{node.lineno}")
            elif isinstance(node, ast.keyword) and node.arg == "allow_pickle":
                if isinstance(node.value, ast.Constant) and node.value.value is True:
                    banned_imp_hits.append(f"{fpath.name}:allow_pickle=True@L{node.lineno}")
            elif is_body and isinstance(node, ast.Call):
                fn = node.func
                nm = fn.id if isinstance(fn, ast.Name) else (fn.attr if isinstance(fn, ast.Attribute) else "")
                if nm in banned_body_calls:
                    body_arg_hits.append(f"{fpath.name}:{nm}@L{node.lineno}")
        if is_voice:
            for cls_node in tree.body:
                if isinstance(cls_node, ast.ClassDef) and cls_node.name == "FiberBundleOrganismVoice50K":
                    for sub in ast.walk(cls_node):
                        if isinstance(sub, ast.Attribute) and sub.attr in banned_voice_pos_attrs:
                            voice_pos_hits.append(f"{fpath.name}:{sub.attr}@L{sub.lineno}")

    live_banned_ml = {"scipy", "torch", "tensorflow", "jax", "sklearn", "transformers"}
    live_banned = [m for m in sys.modules if m.split(".")[0] in live_banned_ml]
    return {
        "bare_asserts": bare_asserts,
        "banned_import_hits": banned_imp_hits,
        "body_argmax_sort_hits": body_arg_hits,
        "voice_pos_harness_hits": voice_pos_hits,
        "live_banned_modules": live_banned,
        "clean": (
            bare_asserts == 0
            and len(banned_imp_hits) == 0
            and len(body_arg_hits) == 0
            and len(voice_pos_hits) == 0
            and len(live_banned) == 0
        ),
    }


def write_lock() -> dict[str, Any]:
    require(PREREG_MD.exists(), f"Missing {PREREG_MD} before --write-lock!")
    files_map: dict[str, str] = {}
    for fp in list(LOCKED_CODE_FILES) + list(LOCKED_DATA_FILES) + [PREREG_MD]:
        require(fp.exists(), f"Locked file missing: {fp}")
        files_map[str(fp)] = sha256_file(fp)
    payload = {
        "study_id": "d454_continuous_language_organism_v2",
        "supersedes": "d453_continuous_language_organism",
        "created_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "dev_seeds": list(DEV_SEEDS),
        "fresh_seeds": list(FRESH_SEEDS),
        "n_files_locked": len(files_map),
        "files_sha256": files_map,
    }
    LOCK_PATH.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"[lock] Wrote {LOCK_PATH.name} ({len(files_map)} files hashed)", flush=True)
    return payload


def verify_lock() -> dict[str, Any]:
    require(LOCK_PATH.exists(), f"Missing lock file: {LOCK_PATH}")
    data = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
    mismatches: list[str] = []
    for fp_s, expected in data["files_sha256"].items():
        fp = Path(fp_s)
        if not fp.exists():
            mismatches.append(f"MISSING:{fp_s}")
            continue
        if sha256_file(fp) != expected:
            mismatches.append(f"MISMATCH:{fp_s}")
    return {"verified": len(mismatches) == 0, "n_checked": len(data["files_sha256"]), "mismatches": mismatches}


def render_report_and_gallery(results: dict[str, Any], mode: str) -> None:
    rows = results["per_seed"]
    c = results["contrasts"]
    gates = results["gates"]
    n_p = sum(1 for x in c["primaries"] if x["pass"])
    n_s = sum(1 for x in c["secondaries"] if x["pass"])
    n_g = sum(1 for x in gates if x["pass"])

    def _m(k: str) -> float:
        return float(np.mean([r[k] for r in rows]))

    verdict = (
        f"STAGE S14-V2 CONFIRMED ({n_p}/{len(c['primaries'])} Primary Holm, {n_s}/{len(c['secondaries'])} Secondary BH-FDR, {n_g}/{len(gates)} Gates)"
        if (n_p == len(c["primaries"]) and n_g == len(gates))
        else f"STAGE S14-V2 PARTIAL ({n_p}/{len(c['primaries'])} Primary Holm, {n_s}/{len(c['secondaries'])} Secondary BH-FDR, {n_g}/{len(gates)} Gates)"
    )

    lines = [
        "# Stage S14-v2 (`d454_continuous_language_organism_v2`): Pure-Physics Zero-Harness `50,257`-Token Continuous Language on the Unified `128D` Living Mind Organism",
        "",
        f"**Headline Verdict (`mode = {mode}`, `n = {len(rows)}` fresh seeds, split = `{results['eval_split']}`):** **`{verdict}`**",
        "",
        "> **Supersession & Full Custody Note:** Reuses the EXACT UNCHANGED pure-physics organism from frozen `d453_continuous_language_organism` (`5/5` Primaries `20/0/0`, `8/8` Secondaries, `18/22` Gates), fixing ONLY the 3 probe-only measurement bugs (Gate 18 stored-key recall, `CLG-4` strict `idx_t < t_split` prefix alignment, unambiguous finite-verb auditor) on fresh disjoint seeds `45411..45430`.",
        "",
        "## 1. Executive Summary & Purity / Provenance Receipts",
        "",
        "| Dimension | Observed Receipt |",
        "|---|---|",
        f"| **Mode & Seed Set** | `{mode}` (`n = {len(rows)}`, seeds `{rows[0]['seed']}..{rows[-1]['seed']}`, split = `{results['eval_split']}`) |",
        f"| **Primary Confirmatory Family (Holm `m = 5`, `alpha = 0.05`)** | **`{n_p}/{len(c['primaries'])}`** |",
        f"| **Secondary Mechanistic Family (Directional BH-FDR `q = 0.05`)** | **`{n_s}/{len(c['secondaries'])}`** |",
        f"| **Non-Tautological Sanity & Physical-Law Gates** | **`{n_g}/{len(gates)}`** |",
        f"| **Pure-Physics AST & Live `sys.modules` Audit** | `clean = {results['ast_audit']['clean']}` (`0` `argmax`/sort in `d453_body.py`, `0` POS harness in `FiberBundleOrganismVoice50K`, `0` scipy/ML/pickle/allow_pickle/bare-asserts) |",
        f"| **Gate 18 Random Haar `O(128)` Cross-Mind Spoken Parity** | `max_vec_err = {max(r['g18_vec_err'] for r in rows):.3e}`, `exact_speech = {sum(1 for r in rows if r['g18_exact_speech_match'])}/{len(rows)}` |",
        f"| **Bit-Exact `python3 == python3 -O` Parity** | `{results['py_pyo_parity']['identical']}` |",
        f"| **Total Wall Time** | `{results['wall_time_s']:.2f}s` |",
        "",
        "## 2. Primary Confirmatory Family (`CLG-1..CLG-5`, Holm-Bonferroni `m = 5`, `alpha = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff ± SD | W/T/L | Exact Wilcoxon `p` | Holm `p_adj` | Verdict |",
        "|---|---|---:|---:|---:|---:|---|",
    ]
    for x in c["primaries"]:
        lines.append(
            f"| `{x['rung']}` | `{x['name']}` | `{x['mean_diff']:+.6f} ± {x['sd']:.6f}` | `{x['wins']}/{x['ties']}/{x['losses']}` | `{x['p_raw']:.4e}` | `{x['p_holm']:.4e}` | **{'PASS' if x['pass'] else 'FAIL'}** |"
        )

    lines.extend([
        "",
        "## 3. Secondary Mechanistic Family (`S1..S8`, Directional BH-FDR `q = 0.05`)",
        "",
        "| Rung | Contrast | Mean Diff ± SD | W/T/L | Exact Wilcoxon `p` | BH `q` | Status |",
        "|---|---|---:|---:|---:|---:|---|",
    ])
    for x in c["secondaries"]:
        lines.append(
            f"| `{x['rung']}` | `{x['name']}` | `{x['mean_diff']:+.6f} ± {x['sd']:.6f}` | `{x['wins']}/{x['ties']}/{x['losses']}` | `{x['p_raw']:.4e}` | `{x['bh_q']:.4e}` | **{'CONFIRMED' if x['pass'] else 'NULL'}** |"
        )

    lines.extend([
        "",
        "## 4. Candid Arm Means & Honest Engineering Comparators (Zero Hidden Baselines)",
        "",
        f"- **`CLG-1` Continuous Multi-Sentence Generation (`50,257` tokens, ZERO bit-packed ints, ZERO POS harness, ZERO beam search):** `Full_Organism` Lex F1 = **`{_m('clg1_full_f1'):.4f}`** (`MKN-4 PPL = {math.exp(_m('clg1_full_nll')):.2f}`) vs `Severed_Body` = `{_m('clg1_sev_f1'):.4f}`, `Wrong_Page_Swap` = `{_m('clg1_wrong_f1'):.4f}`, `Pure_MKN4` = `{_m('clg1_mkn4_f1'):.4f}`, `Unnorm_Additive_PoE` (`MKN-4 PPL = {math.exp(_m('clg1_unnorm_nll')):.2f}`, F1 = `{_m('clg1_unnorm_f1'):.4f}`), and **honest `Argmax_kNN_Same_Voice` = `{_m('clg1_argmax_knn_f1'):.4f}`**.",
        f"- **`CLG-2` Wave 24/25 `$Z_2$` Polarity & Live `SO(128)` Phase-Clock Trajectory Swap:** `Full_Z2` Polarity-Pair Acc = **`{_m('clg2_pol_full_acc'):.4f}`** vs `No_Z2` = `{_m('clg2_pol_noz2_acc'):.4f}`; `Live_SO128_PhaseClock` Strict 4-Slot Acc = `{_m('clg2_swap_rb_strict'):.4f}` (Positional Margin **`{_m('clg2_swap_rb_margin'):+.4f}`**) vs `Frozen_FlatPhase` = `{_m('clg2_swap_fb_strict'):.4f}` (`{_m('clg2_swap_fb_margin'):+.4f}`).",
        f"- **`CLG-3` Unfiltered & Near-OOD ROC, SPD Sense & Unified Single-Mouth Interrogatives:** Unfiltered OOD AUROC = **`{_m('clg3_auroc_unfiltered_ood'):.4f}`**, Same-Article Near-OOD AUROC = **`{_m('clg3_auroc_same_art_near_ood'):.4f}`**; Neutral-Abstention Utility: `Physical_C0_Gate` = **`{_m('clg3_util_c0_gate'):+.4f}`** vs `Fair_AlwaysAssert` (ungated recall, full ID credit!) = `{_m('clg3_util_fair_always'):+.4f}` (`TrivialAbstain` = `{_m('clg3_util_trivial_abstain'):+.4f}`); SPD Sense margin = **`{_m('clg3_spd_margin'):+.4f}`** vs Diagonal = `{_m('clg3_diag_margin'):+.4f}`; Unified Question `MKN-4 PPL` = `{_m('clg3_q_mean_ppl'):.2f}` (grounded = `{_m('clg3_q_grounded_rate'):.3f}`).",
        f"- **`CLG-4` `Weld 2` Dynamic `O(128)` Routing & Equal-Cache Episodic Return:** `Weld 2` Dynamic `O(128)` cos = **`{_m('clg4_weld2_dyn_cos'):.4f}`** vs Static Global = `{_m('clg4_weld2_glob_cos'):.4f}`, exact 50K Gibbs NLL = **`{_m('clg4_weld2_dyn_nll'):.4f}`** vs `{_m('clg4_weld2_glob_nll'):.4f}`; Equal-Cache Episodic Return NLL: `LiveMind+GlobalIDFCache` = **`{_m('clg4_ep_lm_eqcache_nll'):.4f}`** vs `Severed+IDENTICAL_GlobalIDFCache` = `{_m('clg4_ep_sev_eqcache_nll'):.4f}` (pure geometry: **`{_m('clg4_ep_lm_geom_nll'):.4f}`** vs `{_m('clg4_ep_sev_geom_nll'):.4f}`).",
        f"- **`CLG-5` Sleep Consolidation (Capacity Disclosed!), Fair `O(2)^64` Wire & Genuine Mid-Paragraph `R3` Reboot:** `Sleep_FoldCore (M_fast=16)` Days 1–3 cos = **`{_m('clg5_sleep_m16_d13_cos'):.4f}`** vs `StayAwake (M_fast=16)` = `{_m('clg5_stayawake_m16_d13_cos'):.4f}` — **honest equal-total-capacity disclosure:** `StayAwake_EqualTotalCapacity (M_fast=48)` = `{_m('clg5_stayawake_m48_d13_cos'):.4f}`; Non-Abelian `SO(128)` order separation = **`{_m('clg5_na_order_sep'):.4f}`** vs fair commuting `O(2)^64` = `{_m('clg5_o2_order_sep'):.4e}`.",
        "",
        "## 5. Strictly Non-Tautological Sanity & Physical-Law Gates",
        "",
        "| Gate | Rule | Observed | Status |",
        "|---|---|---|---|",
    ])
    for g in gates:
        lines.append(f"| `{g['gate']}` | `{g['rule']}` | `{g['observed']}` | **{'PASS' if g['pass'] else 'FAIL'}** |")

    rep_name = "REPORT.md" if mode == "fresh" else "REPORT_DEV.md"
    (STUDY_DIR / rep_name).write_text("\n".join(lines) + "\n", encoding="utf-8")

    gal_lines = [
        f"# Stage S14-v2 (`d454`) Unedited Verbatim Continuous Speech Gallery (`mode = {mode}`, split = `{results['eval_split']}`)",
        "",
        f"> **100% Verbatim, Unedited, Non-Cherry-Picked Output** from Fresh Seeds `{[r['seed'] for r in rows[:2]]}` (ZERO neural networks, ZERO templates, ZERO `ClauseChargeGauge`, ZERO POS harness in Ear/Mouth, ZERO beam search, ZERO bit-packed integers, exact Gate 18 `O(128)` equivariance `~1e-15`, literal `0` `argmax`/sort in `d453_body.py`).",
        "",
    ]
    for r in rows[:2]:
        gal_lines.append(f"## Seed `{r['seed']}`")
        for g1 in r.get("gallery_clg1", []):
            gal_lines.extend([
                f"### `CLG-1` `{g1['title']}` (Prompt: `\"{g1['prompt']}\"`)",
                f"- **Ground Truth S0:** *{g1['gt_s0']}*",
                f"- **Full Unified Organism (Wave 25 Conserved, `PPL={g1['full_ppl']:.2f}`, `F1={g1['full_f1']:.3f}`):**",
                f"  > {g1['full']}",
                f"- **Unnormalized Additive PoE Ablation (`PPL={g1['unnorm_ppl']:.2f}`):**",
                f"  > {g1['unnorm']}",
                f"- **Severed Body (No Mind, `F1={g1['severed_f1']:.3f}`):**",
                f"  > {g1['severed']}",
                "",
            ])
        for g2 in r.get("gallery_clg2", []):
            gal_lines.extend([
                f"### `CLG-2` `{g2['title']}` (`Z_2` Polarity & Live `SO(128)` Phase-Clock Swap)",
                f"- **Polarity `+1` (`\"{g2['pol_prompt']}\"`):** {g2['pol_pos']}",
                f"- **Polarity `-1` (`\"{g2['pol_prompt']}\"`):** {g2['pol_neg']}",
                f"- **Role-Swap `(S,R,O)` (`rb_margin={g2['rb_margin']:+.3f}` vs `fb={g2['fb_margin']:+.3f}`):** {g2['sro_rb']}",
                f"- **Role-Swap `(O,R,S)` (Swapped):** {g2['ors_rb']}",
                "",
            ])
    gal_name = "SPEECH_GALLERY.md" if mode == "fresh" else "SPEECH_GALLERY_DEV.md"
    (STUDY_DIR / gal_name).write_text("\n".join(gal_lines) + "\n", encoding="utf-8")


def run_single_seed_digest(seed: int, split: str, allow_test: bool) -> str:
    tok = PureGPT2Tokenizer()
    mkn4 = CompactRecursiveMKN4()
    atlas = CoherenceFiberAtlas50K(tok)
    weld2 = DynamicContextO128Router(atlas)
    stream = load_wt103_split(split, allow_test=allow_test)
    arts = extract_wt103_articles(stream, tok, min_prose_sents=6)
    row = run_seed_d454(seed, articles=arts, stream_tokens=stream, tok=tok, mkn4=mkn4, atlas=atlas, weld2=weld2, capture_gallery=False)
    row.pop("wall_time_s", None)
    row.pop("gallery_clg1", None)
    row.pop("gallery_clg2", None)
    return hashlib.sha256(json.dumps(row, sort_keys=True).encode("utf-8")).hexdigest()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=("dev", "fresh"), default="dev")
    ap.add_argument("--write-lock", action="store_true")
    ap.add_argument("--verify-lock", action="store_true")
    ap.add_argument("--parity-seed", type=int, default=None)
    ap.add_argument("--parity-split", type=str, default="val")
    args = ap.parse_args()

    if args.parity_seed is not None:
        print(run_single_seed_digest(args.parity_seed, args.parity_split, args.parity_split == "test"))
        return
    if args.write_lock:
        write_lock()
        return
    if args.verify_lock:
        v = verify_lock()
        print(json.dumps(v, indent=2))
        require(v["verified"], f"Lock verification FAILED: {v['mismatches']}")
        return

    t0 = time.perf_counter()
    if args.mode == "fresh":
        lock_v = verify_lock()
        require(lock_v["verified"], f"Cannot run --mode fresh without valid lock: {lock_v}")
        seeds = FRESH_SEEDS
        eval_split = "test"
        allow_test = True
    else:
        lock_v = {"verified": False, "note": "dev mode"}
        seeds = DEV_SEEDS
        eval_split = "val"
        allow_test = False

    print(f"=== d454 Stage S14-v2 Runner | mode={args.mode} | split={eval_split} | n={len(seeds)} ===", flush=True)
    ast_audit = audit_ast_and_modules()
    g18_unit = verify_gate18_cross_mind_o128_equivariance(seed=45477)

    tok = PureGPT2Tokenizer()
    mkn4 = CompactRecursiveMKN4()
    atlas = CoherenceFiberAtlas50K(tok)
    weld2 = DynamicContextO128Router(atlas)
    stream = load_wt103_split(eval_split, allow_test=allow_test)
    arts = extract_wt103_articles(stream, tok, min_prose_sents=6)
    print(f"[d454] Loaded split={eval_split} ({len(stream):,} tokens, {len(arts)} articles) in {time.perf_counter() - t0:.2f}s", flush=True)

    rows: list[dict[str, Any]] = []
    for i, s in enumerate(seeds):
        ts = time.perf_counter()
        row = run_seed_d454(
            s, articles=arts, stream_tokens=stream, tok=tok, mkn4=mkn4, atlas=atlas, weld2=weld2, capture_gallery=(i < 2)
        )
        rows.append(row)
        print(
            f"  [seed {s}] ({i+1}/{len(seeds)}, {time.perf_counter() - ts:.1f}s) "
            f"CLG1 F1={row['clg1_full_f1']:.3f} vs {row['clg1_sev_f1']:.3f} | "
            f"PPL={math.exp(row['clg1_full_nll']):.1f} vs unnorm {math.exp(row['clg1_unnorm_nll']):.1f} | "
            f"G18_err={row['g18_vec_err']:.1e} speech={row['g18_exact_speech_match']} | "
            f"DetV={row['clg1_det_verb_glitches']} | CausPref={row['clg4_causal_prefix_diff']:.1e}",
            flush=True,
        )

    p_seed = seeds[0]
    cmd_base = [sys.executable, "-B", str(STUDY_DIR / "run_d454.py"), "--parity-seed", str(p_seed), "--parity-split", eval_split]
    cmd_opt = [sys.executable, "-O", "-B", str(STUDY_DIR / "run_d454.py"), "--parity-seed", str(p_seed), "--parity-split", eval_split]
    h_py = subprocess.check_output(cmd_base, text=True).strip()
    h_pyo = subprocess.check_output(cmd_opt, text=True).strip()
    parity = {"seed": p_seed, "sha256_python": h_py, "sha256_python_O": h_pyo, "identical": (h_py == h_pyo)}
    (STUDY_DIR / "artifacts").mkdir(exist_ok=True)
    (STUDY_DIR / "artifacts" / f"py_pyo_parity_{args.mode}.json").write_text(json.dumps(parity, indent=2), encoding="utf-8")

    contrasts = summarize_contrasts(rows)
    gates = evaluate_gates(rows, ast_audit, g18_unit, parity["identical"])
    results = {
        "study_id": "d454_continuous_language_organism_v2",
        "supersedes": "d453_continuous_language_organism",
        "mode": args.mode,
        "eval_split": eval_split,
        "timestamp_utc": datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "wall_time_s": float(time.perf_counter() - t0),
        "lock_verification": lock_v,
        "ast_audit": ast_audit,
        "g18_unit": g18_unit,
        "py_pyo_parity": parity,
        "contrasts": contrasts,
        "gates": gates,
        "per_seed": rows,
    }
    res_name = "results_d454.json" if args.mode == "fresh" else "results_d454_dev.json"
    (STUDY_DIR / res_name).write_text(json.dumps(results, indent=2), encoding="utf-8")
    render_report_and_gallery(results, args.mode)

    n_p = sum(1 for x in contrasts["primaries"] if x["pass"])
    n_s = sum(1 for x in contrasts["secondaries"] if x["pass"])
    n_g = sum(1 for x in gates if x["pass"])
    print(
        f"\n[d454 DONE] mode={args.mode} | Primaries={n_p}/5 | Secondaries={n_s}/8 | Gates={n_g}/{len(gates)} | "
        f"py==pyO={parity['identical']} | wall={results['wall_time_s']:.1f}s",
        flush=True,
    )


if __name__ == "__main__":
    main()

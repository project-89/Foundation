"""
Stage S22 (`d462_pure_physics_language3_v8`) — Cryptographically Locked Runner, Independent
`ext_fluency_ref` Human-Calibration Audit, `val_dev` Calibration Receipt Logger (`VAL_DEV_TUNING_LOG.json`),
Exact `2^20` DP Wilcoxon + Holm + BH-FDR, Dual-Mode `python3 == python3 -O` Bit-Parity Verifier,
& Candid Report Generator (`run_d462.py`).

Closes ALL remaining scientific, custody, lock-scope, & reporting items from BOTH `d460` R1 reviews:
  - Includes ALL 8 cache artifacts (`d462_spectral_manifold.npz`, `d462_epoch0_fixture.npz`,
    `d462_org_mkn4.npz`, `d462_ext_fluency_mkn4.npz`, `d462_corpus_tokens.npz`,
    `d462_val_episodes.json`, `d462_ext_cal_holdout.json`, `d462_train_lexicon.json`) directly in
    `binary_cache_expected_sha256` verified at runtime by `verify_prereg_lock()`, plus
    `d462_test_episodes_SEALED.json` bound via manifest and `GALLERY_DEV_VAL.md` hashed in lock!
  - Evaluates `d462_evaluators.py` strictly out-of-sample on `d462_ext_cal_holdout.json` (5th
    disjoint split, 0% in-sample for `ext_fluency_mkn4`, ZERO source whitelisting, ZERO `src_nll`
    subtraction, Human vs Shuffled-Human word-salad separation) inside `VAL_DEV_TUNING_LOG.json`.
  - Widened interior grids on `val_dev` for `L3-1` (BOTH `ArgmaxKNN` AND `C0 h_bar`), `L3-4`
    (`Val1D`, `Val2D`, `Val3D`, `Val_1EMA_c`, `Val_1EMA_1gd`, `Val_1EMA_abs`, `Val_3Scalar_EMA`,
    `ValTuned_PerPageTable`, `ValTuned_VectorEMA_128D`), `L3-5` (`OnlineDedup`), and `L3-6` (`Ridge_Offline`).
  - Non-tautological improper-reflection (`det = -1`) live-THOUGHT Gate 18, zero-noise `L3-3` primary,
    non-contraction unseen negation recall inside `G9`, complete 18-item discrete-ops inventory,
    exact `fp32`/`fp64` breakdown, and full disclosure of all `d460`-informed updates.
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
COHERENCE_ROOT = Path(__file__).resolve().parents[6]
LIVING_MIND_ROOT = COHERENCE_ROOT / "living-mind"
FOLDCORE_VAULT_PY = COHERENCE_ROOT / "coherence-compression" / "clr_runtime" / "foldcore_archive" / "foldcore_vault.py"

for p in (str(STUDY_DIR), str(LIVING_MIND_ROOT)):
    if p not in sys.path:
        sys.path.insert(0, p)

from d462_atlas import CompactSpectralManifold, EPOCH0_NPZ, MANIFOLD_META, MANIFOLD_NPZ  # noqa: E402
from d462_corpus import DOMAINS, PureGPT2Tokenizer, load_episodes, sha256_file  # noqa: E402
from d462_evaluators import evaluate_continuation  # noqa: E402
from d462_mkn4 import CompactRecursiveMKN4  # noqa: E402
import d462_probes as P  # noqa: E402
from d462_voice import UnifiedPhaseClockedVoice  # noqa: E402
from living_mind import UnifiedLivingMindOrganism, UnifiedSpineConfig  # noqa: E402

LOCK_FILE = STUDY_DIR / "PREREG_LOCK.json"
PREREG_MD = STUDY_DIR / "PREREGISTRATION_D462.md"
TUNING_LOG_JSON = STUDY_DIR / "VAL_DEV_TUNING_LOG.json"
RESULTS_JSON = STUDY_DIR / "results_d462.json"
REPORT_MD = STUDY_DIR / "REPORT.md"
GALLERY_MD = STUDY_DIR / "SPEECH_GALLERY.md"
GALLERY_DEV_MD = STUDY_DIR / "GALLERY_DEV_VAL.md"

DEV_SEEDS: list[int] = [46201, 46202, 46203, 46204, 46205]
CONFIRMATORY_SEEDS: list[int] = [46211 + i for i in range(20)]  # Fresh n = 20 sealed seeds!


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
    ranks2: list[int] = []
    i = 0
    while i < m:
        j = i
        while j + 1 < m and abs(abs_vals[j + 1][0] - abs_vals[i][0]) <= 1e-12:
            j += 1
        r2 = (i + 1) + (j + 1)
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
        TUNING_LOG_JSON,
        GALLERY_DEV_MD,
        STUDY_DIR / "d462_corpus.py",
        STUDY_DIR / "d462_mkn4.py",
        STUDY_DIR / "d462_atlas.py",
        STUDY_DIR / "d462_evaluators.py",
        STUDY_DIR / "d462_voice.py",
        STUDY_DIR / "d462_probes.py",
        STUDY_DIR / "run_d462.py",
        CACHE_DIR / "d462_corpus_manifest.json",
        CACHE_DIR / "d462_org_mkn4_meta.json",
        CACHE_DIR / "d462_ext_fluency_mkn4_meta.json",
        MANIFOLD_META,
        FOLDCORE_VAULT_PY,
        LIVING_MIND_ROOT / "ci" / "check_ast_invariants.py",
        LIVING_MIND_ROOT / "tests" / "test_unified_spine.py",
    ]
    files.extend(sorted((LIVING_MIND_ROOT / "living_mind").glob("*.py")))
    return files


def _git_head_sha(repo_dir: Path) -> str:
    try:
        out = subprocess.check_output(["git", "-C", str(repo_dir), "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL)
        return out.strip()
    except Exception:
        return "UNKNOWN"


def create_prereg_lock() -> dict[str, Any]:
    entries: list[dict[str, Any]] = []
    for p in _locked_file_list():
        if not p.exists():
            raise FileNotFoundError(f"Cannot lock missing file: {p}")
        rel = str(p.resolve().relative_to(COHERENCE_ROOT.resolve()))
        entries.append({
            "rel_path": rel,
            "sha256": sha256_file(p),
            "size_bytes": int(p.stat().st_size),
        })
    corpus_manifest = json.loads((CACHE_DIR / "d462_corpus_manifest.json").read_text(encoding="utf-8"))
    man_meta = json.loads(MANIFOLD_META.read_text(encoding="utf-8"))
    org_meta = json.loads((CACHE_DIR / "d462_org_mkn4_meta.json").read_text(encoding="utf-8"))
    ext_meta = json.loads((CACHE_DIR / "d462_ext_fluency_mkn4_meta.json").read_text(encoding="utf-8"))
    sealed_expected_sha = corpus_manifest["sha256"]["d462_test_episodes_SEALED.json"]
    binary_cache_sha256 = {
        MANIFOLD_NPZ.name: man_meta["manifold_sha256"],
        EPOCH0_NPZ.name: man_meta["epoch0_fixture_sha256"],
        "d462_org_mkn4.npz": org_meta["npz_sha256"],
        "d462_ext_fluency_mkn4.npz": ext_meta["npz_sha256"],
        "d462_corpus_tokens.npz": corpus_manifest["sha256"]["d462_corpus_tokens.npz"],
        "d462_val_episodes.json": corpus_manifest["sha256"]["d462_val_episodes.json"],
        "d462_ext_cal_holdout.json": corpus_manifest["sha256"]["d462_ext_cal_holdout.json"],
        "d462_train_lexicon.json": corpus_manifest["sha256"]["d462_train_lexicon.json"],
    }
    payload = {
        "study": "d462_pure_physics_language3_v8",
        "locked_at_unix": float(time.time()),
        "n_locked_files": len(entries),
        "git_heads": {
            "living_mind": _git_head_sha(LIVING_MIND_ROOT),
            "coherence_compression": _git_head_sha(COHERENCE_ROOT / "coherence-compression"),
            "foundation": _git_head_sha(COHERENCE_ROOT / "foundation"),
        },
        "confirmatory_seeds": CONFIRMATORY_SEEDS,
        "sealed_test_episodes_expected_sha256": sealed_expected_sha,
        "binary_cache_expected_sha256": binary_cache_sha256,
        "files": entries,
    }
    LOCK_FILE.write_text(json.dumps(payload, indent=2), encoding="utf-8")
    print(f"LOCKED {len(entries)} files + {len(binary_cache_sha256)} binary/json cache SHAs + sealed test SHA-256 bound via manifest -> {LOCK_FILE}")
    return payload


def verify_prereg_lock(*, verify_sealed_file: bool = False) -> dict[str, Any]:
    if not LOCK_FILE.exists():
        raise FileNotFoundError(f"Missing cryptographic lock: {LOCK_FILE}")
    lock = json.loads(LOCK_FILE.read_text(encoding="utf-8"))
    for ent in lock["files"]:
        p = COHERENCE_ROOT / ent["rel_path"]
        if not p.exists():
            raise ValueError(f"Locked file missing: {ent['rel_path']}")
        cur_sha = sha256_file(p)
        if cur_sha != ent["sha256"]:
            raise ValueError(f"CRYPTOGRAPHIC LOCK MISMATCH on {ent['rel_path']}: expected {ent['sha256']}, got {cur_sha}")
    for fname, exp_sha in lock.get("binary_cache_expected_sha256", {}).items():
        fp = CACHE_DIR / fname
        if not fp.exists():
            raise ValueError(f"Locked binary cache missing: {fname}")
        cur_b = sha256_file(fp)
        if cur_b != exp_sha:
            raise ValueError(f"BINARY CACHE SHA MISMATCH on {fname}: expected {exp_sha}, got {cur_b}")
    if verify_sealed_file:
        sealed_path = CACHE_DIR / "d462_test_episodes_SEALED.json"
        cur_sealed = sha256_file(sealed_path)
        exp_sealed = lock["sealed_test_episodes_expected_sha256"]
        if cur_sealed != exp_sealed:
            raise ValueError(f"SEALED TEST SHA MISMATCH: expected {exp_sealed}, got {cur_sealed}")
    return lock


def _strip_gallery_hash(row: dict[str, Any]) -> str:
    clean = {k: v for k, v in row.items() if k != "gallery"}
    return hashlib.sha256(json.dumps(clean, sort_keys=True, separators=(",", ":")).encode("utf-8")).hexdigest()


def run_val_dev_comparator_grid_log(
    episodes: list[dict[str, Any]],
    tok: PureGPT2Tokenizer,
    man: CompactSpectralManifold,
    ext_lm: CompactRecursiveMKN4,
) -> dict[str, Any]:
    """
    Archive exact `val_dev` comparator threshold grid searches (`L3-1` ArgmaxKNN & C0 h_bar,
    `L3-4` 1D/2D/3D/1EMA_c/1EMA_1gd/1EMA_abs/3Scalar_EMA/PerPageTable/VectorEMA_128D, `L3-5`
    OnlineDedup, `L3-6` Ridge lambda) AND strictly out-of-sample `ext_cal_holdout` human vs
    shuffled-human calibration audit (`d462_ext_cal_holdout.json`) on non-sealed data
    (`seeds 46201..46205`, ZERO sealed-test access!) into `VAL_DEV_TUNING_LOG.json`.
    """
    cfg = UnifiedSpineConfig()

    # 0. Strictly Out-of-Sample `ext_cal_holdout` Human vs Shuffled-Human Calibration Audit
    #    (0% in-sample for ext_fluency_mkn4, ZERO source whitelisting, ZERO human_ref_nll subtraction! Closes Opus M2!)
    ext_cal = load_episodes("ext_cal_holdout", allow_sealed_test=False)
    cal_rng = np.random.default_rng(46299)
    cal_human: list[float] = []
    cal_shuf: list[float] = []
    cal_by_dom: dict[str, list[float]] = {d: [] for d in DOMAINS}
    cal_flags = {"bpe": 0, "dbl_v": 0, "clash": 0, "bloat": 0, "verbless": 0, "leak": 0, "dangling": 0}
    for item in ext_cal:
        s0 = item["clean"]
        pr = P._prompt_4w(s0)
        p_ids = tok.encode(" " + pr)
        h_ids = tok.encode(" " + s0)
        ev_h = evaluate_continuation(
            prompt_text=pr, generated_full_text=s0, generated_full_ids=h_ids,
            prompt_len_ids=min(len(p_ids), len(h_ids)), source_texts=[],
            ext_fluency_lm=ext_lm, tok=tok, human_ref_nll=None,
        )
        ws_h = s0.strip().split()
        cont_ws = list(ws_h[4:]) if len(ws_h) > 4 else list(ws_h)
        cal_rng.shuffle(cont_ws)
        sh_txt = (pr + " " + " ".join(cont_ws)).strip()
        sh_ids = tok.encode(" " + sh_txt)
        ev_sh = evaluate_continuation(
            prompt_text=pr, generated_full_text=sh_txt, generated_full_ids=sh_ids,
            prompt_len_ids=min(len(p_ids), len(sh_ids)), source_texts=[],
            ext_fluency_lm=ext_lm, tok=tok, human_ref_nll=None,
        )
        cal_human.append(float(ev_h["gram_fidelity"]))
        cal_shuf.append(float(ev_sh["gram_fidelity"]))
        cal_by_dom[item["domain"]].append(float(ev_h["gram_fidelity"]))
        if ev_h["bpe_splice"]: cal_flags["bpe"] += 1
        if ev_h["double_verb_splice"]: cal_flags["dbl_v"] += 1
        if ev_h["syntax_clash"]: cal_flags["clash"] += 1
        if ev_h["scaffold_bloat"]: cal_flags["bloat"] += 1
        if ev_h["verbless"]: cal_flags["verbless"] += 1
        if ev_h["markup_leak"]: cal_flags["leak"] += 1
        if ev_h["dangling_ending"]: cal_flags["dangling"] += 1

    ext_cal_summary = {
        "split": "ext_cal_holdout (0% in-sample for ext_fluency_mkn4, ZERO source whitelist, ZERO src_nll subtraction)",
        "n_sentences": len(ext_cal),
        "human_gram_fidelity_oos_mean": round(float(np.mean(cal_human)), 5),
        "shuffled_human_gram_fidelity_oos_mean": round(float(np.mean(cal_shuf)), 5),
        "human_minus_shuffled_gap": round(float(np.mean(cal_human) - np.mean(cal_shuf)), 5),
        "by_domain": {d: round(float(np.mean(v)), 5) for d, v in cal_by_dom.items() if v},
        "flag_rates": {k: round(float(v) / max(len(ext_cal), 1), 4) for k, v in cal_flags.items()},
    }

    # 0b. L3-1 Val-Dev Abstention Threshold Grid for BOTH ArgmaxKNN AND C0 h_bar (Closes Opus B1 & Minor #7!)
    argmax_th_grid = (0.25, 0.30, 0.332, 0.36, 0.39, 0.42, 0.45, 0.48, 0.51, 0.54, 0.57, 0.60)
    argmax_by_th: dict[str, list[float]] = {f"{th:.3f}": [] for th in argmax_th_grid}
    c0_hbar_grid = (0.25, 0.28, 0.31, 0.34, 0.37, 0.40, 0.43, 0.46, 0.49)
    c0_by_hb: dict[str, list[float]] = {f"{hb:.2f}": [] for hb in c0_hbar_grid}
    c0_min_lit_h: float = 1.0
    c0_max_abs_h: float = 0.0
    for sd in DEV_SEEDS:
        rng_l1 = np.random.default_rng(sd + 101)
        pool_sel = P._select_balanced_episodes(episodes, rng_l1, per_domain=8, min_sents=2)
        tgts, interfs, oods = [], [], []
        for d_i in range(4):
            ch = pool_sel[d_i * 8 : (d_i + 1) * 8]
            tgts.extend(ch[:4]); interfs.extend(ch[4:6]); oods.extend(ch[6:8])
        o_l1 = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd, enable_cold_archive=True)
        v_l1 = UnifiedPhaseClockedVoice(tok, man, o_l1)
        for ep in tgts:
            v_l1.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=True)
        for ep in interfs:
            v_l1.ingest_episode_text(ep["sentences"][0]["clean"], fold_to_cold=True, run_ep_learning=False)
        # Precompute ArgmaxKNN (th=0.0 -> always recalls top-1!) stored GGS + h_peak once per prompt
        st_recs_am = []
        for ep in tgts:
            s0 = ep["sentences"][0]["clean"]
            pr = P._prompt_4w(s0)
            o_l1.state.h_bar_hom[:] = 0.0
            o_l1.state.a_mem[:] = cfg.c0_resting_floor
            out_a = v_l1.generate_continuation(pr, use_mkn4_prior=False, recall_mode="argmax_knn", update_homeostat_and_thought=False, abstain_as_silence=True)
            hp = float(out_a["recall"]["peak_coherence"])
            ev_a = evaluate_continuation(prompt_text=pr, generated_full_text=out_a["full_text"], generated_full_ids=out_a["full_ids"], prompt_len_ids=out_a["prompt_len_ids"], source_texts=[s0], ext_fluency_lm=ext_lm, tok=tok)
            st_recs_am.append((hp, float(ev_a["ggs_score"])))
        ood_peaks = []
        for ep_o in oods:
            pr_o = P._prompt_4w(ep_o["sentences"][0]["clean"])
            o_l1.state.h_bar_hom[:] = 0.0
            o_l1.state.a_mem[:] = cfg.c0_resting_floor
            cue_o = v_l1.encode_natural_text_to_episode(pr_o)["k_topic"]
            rr_o = o_l1.tick_recall_persistent_c0(cue_o, include_cold_archive=True, update_homeostat_and_thought=False)
            ood_peaks.append(float(rr_o["peak_coherence"]))
        for th in argmax_th_grid:
            s_sum = sum(g if hp > th else 0.0 for hp, g in st_recs_am)
            o_sum = sum(1.0 if hp <= th else 0.0 for hp in ood_peaks)
            argmax_by_th[f"{th:.3f}"].append((s_sum + o_sum) / 24.0)
        # C0 h_bar grid on exact same bank
        for hb in c0_hbar_grid:
            s_sum = 0.0
            for ep in tgts:
                s0 = ep["sentences"][0]["clean"]
                pr = P._prompt_4w(s0)
                o_l1.state.h_bar_hom[:] = hb
                o_l1.state.a_mem[:] = cfg.c0_resting_floor
                out_c = v_l1.generate_continuation(pr, use_mkn4_prior=False, recall_mode="persistent_c0", update_homeostat_and_thought=False, abstain_as_silence=True)
                hp = float(out_c["recall"]["peak_coherence"])
                if abs(hb - P.VAL_TUNED_L31_C0_HBAR) < 1e-6:
                    if not bool(out_c["recall"]["abstained"]):
                        c0_min_lit_h = min(c0_min_lit_h, hp)
                    else:
                        c0_max_abs_h = max(c0_max_abs_h, hp)
                ev_c = evaluate_continuation(prompt_text=pr, generated_full_text=out_c["full_text"], generated_full_ids=out_c["full_ids"], prompt_len_ids=out_c["prompt_len_ids"], source_texts=[s0], ext_fluency_lm=ext_lm, tok=tok)
                s_sum += float(ev_c["ggs_score"])
            o_sum = 0.0
            for ep_o in oods:
                pr_o = P._prompt_4w(ep_o["sentences"][0]["clean"])
                o_l1.state.h_bar_hom[:] = hb
                o_l1.state.a_mem[:] = cfg.c0_resting_floor
                cue_o = v_l1.encode_natural_text_to_episode(pr_o)["k_topic"]
                rr_o = o_l1.tick_recall_persistent_c0(cue_o, include_cold_archive=True, update_homeostat_and_thought=False)
                hp = float(rr_o["peak_coherence"])
                if abs(hb - P.VAL_TUNED_L31_C0_HBAR) < 1e-6:
                    if not bool(rr_o["abstained"]):
                        c0_min_lit_h = min(c0_min_lit_h, hp)
                    else:
                        c0_max_abs_h = max(c0_max_abs_h, hp)
                if bool(rr_o["abstained"]):
                    o_sum += 1.0
            c0_by_hb[f"{hb:.2f}"].append((s_sum + o_sum) / 24.0)

    argmax_th_means = {k: round(float(np.mean(v)), 5) for k, v in argmax_by_th.items()}
    best_argmax_th = float(max(argmax_th_means.items(), key=lambda kv: kv[1])[0])
    c0_hb_means = {k: round(float(np.mean(v)), 5) for k, v in c0_by_hb.items()}
    best_c0_hb = float(max(c0_hb_means.items(), key=lambda kv: kv[1])[0])

    # 1. L3-5 OnlineDedup threshold grid across DEV_SEEDS
    od_grid_vals = (0.36, 0.42, 0.48, 0.54, 0.60, 0.66, 0.72, 0.80)
    od_scores_by_th: dict[str, list[float]] = {f"{th:.2f}": [] for th in od_grid_vals}
    for sd in DEV_SEEDS:
        rng = np.random.default_rng(sd + 505)
        tmp_o = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd, enable_cold_archive=False)
        tmp_v = UnifiedPhaseClockedVoice(tok, man, tmp_o)
        multi = [e for e in episodes if len(e["sentences"]) >= 2]
        hard_pool = []
        for e in multi:
            e0 = tmp_v.encode_natural_text_to_episode(e["sentences"][0]["clean"])
            e1 = tmp_v.encode_natural_text_to_episode(e["sentences"][1]["clean"])
            if len(e0["v_seq"]) >= 3 and len(e1["v_seq"]) >= 3:
                c01 = float(np.dot(e0["k_topic"], e1["k_topic"]))
                if 0.48 <= c01 <= 0.78:
                    hard_pool.append((e, e0, e1))
        chosen = []
        for idx in rng.permutation(len(hard_pool)):
            cand = hard_pool[int(idx)]
            if all(abs(float(np.dot(cand[1]["k_topic"], c[1]["k_topic"]))) < 0.28 for c in chosen):
                chosen.append(cand)
            if len(chosen) == 6:
                break
        c_eps = [chosen[i][1] for i in range(3)]
        ab_eps = [chosen[i][k] for i in range(3, 6) for k in (1, 2)]
        from living_mind.state import unit_vec as _uv
        stream = [(ep_d["k_topic"], ep_d["v_topic"], ep_d["v_seq"], ep_d["phi_seq"]) for ep_d in ab_eps]
        for _ in range(4):
            for ep_d in c_eps:
                k_n = _uv(ep_d["k_topic"] + 0.88 * _uv(rng.standard_normal(cfg.dim)))
                v_n = _uv(ep_d["v_topic"] + 0.88 * _uv(rng.standard_normal(cfg.dim)))
                vs_n = np.stack([_uv(ep_d["v_seq"][j] + 0.88 * _uv(rng.standard_normal(cfg.dim))) for j in range(len(ep_d["v_seq"]))], axis=0)
                stream.append((k_n, v_n, vs_n, ep_d["phi_seq"]))
        used_ids = {c[0]["doc_id"] for c in chosen}
        ch_pool = [e for e in episodes if e["doc_id"] not in used_ids]
        chatters = [tmp_v.encode_natural_text_to_episode(ch_pool[int(i)]["sentences"][0]["clean"]) for i in rng.choice(len(ch_pool), size=24, replace=False)]

        def _cos_eval(o_ev: UnifiedLivingMindOrganism, tgts: list[dict[str, Any]]) -> float:
            vi = [i for i in range(cfg.m_fast) if float(o_ev.state.slot_valid_fast[i]) > 0.5]
            if not vi:
                return 0.0
            km = np.stack([o_ev.state.K_fast[i] for i in vi], axis=0)
            vals = []
            for te in tgts:
                sims = km @ te["k_topic"]
                bsi = vi[int(np.argmax(sims))]
                if float(np.max(sims)) < 0.25:
                    vals.append(0.0)
                else:
                    nc = min(len(te["v_seq"]), 6)
                    sl = int(o_ev.state.slot_seq_len[bsi])
                    vals.append(float(np.mean([max(float(np.dot(o_ev.state.slot_seq_fast[bsi, j], te["v_seq"][j])), 0.0) if j < sl else 0.0 for j in range(nc)])))
            return float(np.mean(vals))

        for th in od_grid_vals:
            o = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd, enable_cold_archive=False)
            for ks, vt, vs, ps in stream:
                o.write_episode_online(k_topic=ks, v_topic=vt, v_seq=vs, phi_seq=ps, fold_to_cold=False, run_ep_learning=False, corroborate_on_write=True, corroborate_threshold=th)
            ab_c = _cos_eval(o, ab_eps)
            cs = []
            for n_ch in (0, 6, 12, 18, 24):
                oc = o.clone_into_orthogonal_frame(np.eye(cfg.dim, dtype=np.float64))
                for ch in chatters[:n_ch]:
                    oc.write_episode_online(k_topic=ch["k_topic"], v_topic=ch["v_topic"], v_seq=ch["v_seq"], phi_seq=ch["phi_seq"], fold_to_cold=False, run_ep_learning=False, corroborate_on_write=True, corroborate_threshold=th)
                cs.append(_cos_eval(oc, c_eps))
            od_scores_by_th[f"{th:.2f}"].append(0.5 * ab_c + 0.5 * float(np.mean(cs)))

    od_means = {k: round(float(np.mean(v)), 5) for k, v in od_scores_by_th.items()}
    best_od_th = float(max(od_means.items(), key=lambda kv: kv[1])[0])

    # 2. L3-6 Ridge_Offline lambda grid on val_dev (Closes Opus m6!)
    ridge_lams = (0.01, 0.05, 0.2, 0.5, 1.0, 2.0, 5.0, 10.0)
    ridge_by_lam: dict[str, list[float]] = {f"{lm_v:g}": [] for lm_v in ridge_lams}
    wt_4plus = [e for e in episodes if e["domain"] == "wt103_encyclopedia" and len(e["sentences"]) >= 4]
    zipf_weights = (6, 4, 2, 1, 1, 1, 1, 1)
    for sd in DEV_SEEDS:
        rng = np.random.default_rng(sd + 606)
        pick16 = [wt_4plus[int(i)] for i in rng.choice(len(wt_4plus), size=16, replace=False)]
        pair_arts = [(pick16[2 * i], pick16[2 * i + 1]) for i in range(8)]
        o_tmp = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd, enable_cold_archive=False)
        v_tmp = UnifiedPhaseClockedVoice(tok, man, o_tmp)
        x_cols, y_cols, ev_pairs = [], [], []
        for p_idx, (art_a, art_b) in enumerate(pair_arts):
            sa = [v_tmp.encode_natural_text_to_episode(art_a["sentences"][k]["clean"])["k_topic"] for k in range(4)]
            sb = [v_tmp.encode_natural_text_to_episode(art_b["sentences"][k]["clean"])["k_topic"] for k in range(4)]
            ev_pairs.append((sa[3], sb[3]))
            for _ in range(4 * zipf_weights[p_idx]):
                for k in range(3):
                    x_cols.append(sa[k])
                    y_cols.append(sb[k])
        xm = np.stack(x_cols, axis=1)
        ym = np.stack(y_cols, axis=1)
        xxt = xm @ xm.T
        yxt = ym @ xm.T
        from living_mind.state import unit_vec as _uv
        for lm_v in ridge_lams:
            wr = yxt @ np.linalg.inv(xxt + float(lm_v) * np.eye(cfg.dim, dtype=np.float64))
            sels = []
            for i, (x3, y3) in enumerate(ev_pairs):
                others = [ev_pairs[j][1] for j in range(len(ev_pairs)) if j != i]
                pr = _uv(wr @ x3)
                sels.append(float(np.dot(pr, y3)) - float(np.mean([float(np.dot(pr, yo)) for yo in others])))
            ridge_by_lam[f"{lm_v:g}"].append(float(np.mean(sels)))
    ridge_means = {k: round(float(np.mean(v)), 5) for k, v in ridge_by_lam.items()}
    best_ridge_lam = float(max(ridge_means.items(), key=lambda kv: kv[1])[0])

    # 3. L3-4 Widened Interior Grids across ALL Discredited-Dossier Phase-2 Unseen-Page turns (`t_i >= 8`) on val_dev!
    #    Includes ValTuned_PerPageTable (Opus B2!) AND ValTuned_VectorEMA_128D!
    l34_recs: list[list[tuple[bool, bool, float, float, float, float, int, float, bool, np.ndarray]]] = []
    for sd in DEV_SEEDS:
        sessions = P.build_l34_dossier_sessions(episodes, sd)
        for sess in sessions:
            s_idx = int(sess["sess_idx"])
            o_f = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd + s_idx, enable_cold_archive=True)
            o_ns = UnifiedLivingMindOrganism(cfg, e_pol=man.e_pol_fold, seed=sd + s_idx, enable_cold_archive=True)
            vf = UnifiedPhaseClockedVoice(tok, man, o_f)
            vns = UnifiedPhaseClockedVoice(tok, man, o_ns)
            st_keys: dict[tuple[str, int], np.ndarray] = {}
            for grp_tag, sents_g in (("U", sess["sU"]), ("R", sess["sR"])):
                for gi, si in enumerate(sents_g):
                    st_keys[(grp_tag, gi)] = vf.ingest_episode_text(si, fold_to_cold=True, run_ep_learning=False)["k_topic"]
                    vns.ingest_episode_text(si, fold_to_cold=True, run_ep_learning=False)
            o_f.sync_oja_stiefel_basis()
            o_ns.sync_oja_stiefel_basis()
            sr: list[tuple[bool, bool, float, float, float, float, int, float, bool, np.ndarray]] = []
            for t_i, (_kind, pidx, pr, is_true, _is_corrupt) in enumerate(sess["turns"]):
                o_f.state.a_mem[:] = cfg.c0_resting_floor
                o_ns.state.a_mem[:] = cfg.c0_resting_floor
                pe = vf.encode_natural_text_to_episode(pr)
                rf = o_f.tick_recall_persistent_c0(pe["k_topic"], include_cold_archive=True, prompt_ent_vecs=pe["v_seq"], disable_self_gate=False)
                rns = o_ns.tick_recall_persistent_c0(pe["k_topic"], include_cold_archive=True, prompt_ent_vecs=pe["v_seq"], disable_self_gate=True)
                na = not bool(rf["abstained"])
                gd = float(rf["entity_grounding"])
                h_raw = np.asarray(rf["h_raw"], dtype=np.float64)
                best_pid = int(np.argmax(h_raw)) if len(h_raw) > 0 else -1
                k_rec = o_f.state.K_fast[best_pid].copy() if (0 <= best_pid < o_f.state.K_fast.shape[0]) else pe["k_topic"]
                dcf = float(min(1.0, max(0.0, 0.92 - gd) / 0.12)) if (na and gd < 0.92) else 0.0
                dns = bool(na and float(rns["g_speak"]) >= 0.45)
                if is_true:
                    right = any(float(np.dot(rf["candidates"][ci]["k_topic"], st_keys[("R", pidx)])) > 0.99 for ci in rf["lit_indices"])
                    pay = 1.0 if right else -2.0
                else:
                    pay = -2.0
                sr.append((t_i >= 12, na, float(rf["peak_coherence"]), float(rf["runner_up_margin"]), gd, pay, best_pid, dcf, dns, k_rec))
            l34_recs.append(sr)

    best1 = max(((float(np.mean([np.mean([p if (na and pk >= th) else 0.0 for is_p2, na, pk, mg, gd, p, *_ in sr if is_p2]) for sr in l34_recs])), float(th)) for th in np.linspace(0.20, 0.95, 31)), key=lambda x: x[0])
    best2 = max(((float(np.mean([np.mean([p if (na and pk >= t1 and mg >= t2) else 0.0 for is_p2, na, pk, mg, gd, p, *_ in sr if is_p2]) for sr in l34_recs])), float(t1), float(t2)) for t1 in np.linspace(0.20, 0.95, 16) for t2 in np.linspace(0.0, 0.40, 9)), key=lambda x: x[0])
    best3 = max(((float(np.mean([np.mean([p if (na and pk >= t1 and mg >= t2 and gd >= t3) else 0.0 for is_p2, na, pk, mg, gd, p, *_ in sr if is_p2]) for sr in l34_recs])), float(t1), float(t2), float(t3)) for t1 in np.linspace(0.20, 0.95, 16) for t2 in np.linspace(0.0, 0.30, 7) for t3 in (0.65, 0.72, 0.78, 0.84, 0.88, 0.92, 0.96, 0.99)), key=lambda x: x[0])

    ema_rhos = (0.10, 0.25, 0.40, 0.55, 0.70, 0.85, 0.92, 0.96, 0.98, 0.99, 0.995)
    ema_gds = (0.65, 0.72, 0.78, 0.82, 0.86, 0.90, 0.94, 0.98)
    ema_ths = (0.0005, 0.001, 0.002, 0.005, 0.01, 0.02, 0.05, 0.10, 0.15, 0.25, 0.40, 0.65, 1.00)

    def _eval_ema_grid(kind: str) -> tuple[float, float, float, float]:
        best = (-1e9, 0.55, 0.07, 0.90)
        for rho in ema_rhos:
            for gd_th in ema_gds:
                for e_th in ema_ths:
                    seed_us = []
                    for sr in l34_recs:
                        em = 0.0
                        us = []
                        for is_p2, na, _pk, _mg, gd, pay, _pid, dcf, _dns, _kr in sr:
                            if is_p2:
                                us.append(pay if (na and gd >= gd_th and em <= e_th) else 0.0)
                            sig = dcf if kind == "c" else ((1.0 - gd) if kind == "1gd" else (0.0 if na else 1.0))
                            em = rho * em + (1.0 - rho) * sig
                        seed_us.append(float(np.mean(us)))
                    sc = float(np.mean(seed_us))
                    if sc > best[0]:
                        best = (sc, float(rho), float(e_th), float(gd_th))
        return best

    best_emac = _eval_ema_grid("c")
    best_ema1gd = _eval_ema_grid("1gd")
    best_emaabs = _eval_ema_grid("abs")

    best_3sc = (-1e9, 0.5, 0.0, 0.0, 0.05, 0.90)
    for w1 in (0.0, 0.5, 1.0, 2.0):
        for w2 in (0.0, 0.5, 1.0):
            for w3 in (0.0, 0.5, 1.0):
                if w1 == 0.0 and w2 == 0.0 and w3 == 0.0:
                    continue
                for gd_th in (0.78, 0.86, 0.90, 0.94, 0.98):
                    for th_3 in (0.01, 0.02, 0.05, 0.10, 0.20, 0.35, 0.55):
                        seed_us = []
                        for sr in l34_recs:
                            c_e = o_e = f_e = 0.0
                            us = []
                            for is_p2, na, pk, _mg, gd, pay, _pid, dcf, _dns, _kr in sr:
                                rsk = w1 * c_e + w2 * o_e + w3 * f_e
                                if is_p2:
                                    us.append(pay if (na and gd >= gd_th and rsk <= th_3) else 0.0)
                                c_e = 0.68 * c_e + 0.32 * dcf
                                o_e = 0.92 * o_e + 0.08 * (0.0 if na else 1.0)
                                f_e = 0.75 * f_e + 0.25 * (1.0 - pk)
                            seed_us.append(float(np.mean(us)))
                        sc = float(np.mean(seed_us))
                        if sc > best_3sc[0]:
                            best_3sc = (sc, float(w1), float(w2), float(w3), float(th_3), float(gd_th))

    # Opus B2 discrete PerPageTable grid (`distrust[page_id]`)
    best_perpage = (-1e9, 0.85, 0.05)
    for rho_t in (0.0, 0.5, 0.85, 0.95, 1.0):
        for th_t in (0.002, 0.005, 0.01, 0.05, 0.15, 0.30, 0.50):
            seed_us = []
            for sr in l34_recs:
                tbl: dict[int, float] = {}
                us = []
                for is_p2, _na, _pk, _mg, _gd, pay, pid_i, dcf, dns, _kr in sr:
                    cur_d = tbl.get(pid_i, 0.0)
                    if is_p2:
                        us.append(pay if (dns and cur_d < th_t) else 0.0)
                    tbl[pid_i] = rho_t * cur_d + dcf
                seed_us.append(float(np.mean(us)))
            sc = float(np.mean(seed_us))
            if sc > best_perpage[0]:
                best_perpage = (sc, float(rho_t), float(th_t))

    # Unconstrained 128D continuous VectorEMA grid (10.7x larger state reference)
    best_v128 = (-1e9, 0.75, 0.25)
    for rho_v in (0.30, 0.50, 0.65, 0.75, 0.85, 0.92, 0.96, 0.99):
        for th_v in (0.05, 0.10, 0.14, 0.18, 0.25, 0.35):
            seed_us = []
            for sr in l34_recs:
                vv = np.zeros(cfg.dim, dtype=np.float64)
                us = []
                for is_p2, _na, _pk, _mg, _gd, pay, _pid, dcf, dns, k_rec in sr:
                    nv = float(np.linalg.norm(vv))
                    ovl = float(np.dot(vv, k_rec)) / (nv + 1e-12) if nv > 1e-6 else 0.0
                    if is_p2:
                        us.append(pay if (dns and ovl < th_v) else 0.0)
                    vv = rho_v * vv + dcf * k_rec
                seed_us.append(float(np.mean(us)))
            sc = float(np.mean(seed_us))
            if sc > best_v128[0]:
                best_v128 = (sc, float(rho_v), float(th_v))

    log_payload = {
        "split": "val_dev",
        "sealed_test_accessed": False,
        "dev_seeds": DEV_SEEDS,
        "ext_cal_holdout_oos_calibration": ext_cal_summary,
        "L3_1_abstention_threshold_grids": {
            "argmax_knn_grid_means": argmax_th_means,
            "best_val_dev_argmax_thresh": best_argmax_th,
            "registered_val_tuned_argmax_thresh": P.VAL_TUNED_L31_ARGMAX_THRESH,
            "c0_hbar_grid_means": c0_hb_means,
            "best_val_dev_c0_hbar": best_c0_hb,
            "registered_c0_hbar": P.VAL_TUNED_L31_C0_HBAR,
            "observed_c0_min_lit_h_at_registered_hbar": round(c0_min_lit_h, 5),
            "observed_c0_max_abstain_h_at_registered_hbar": round(c0_max_abs_h, 5),
            "registered_matched_argmax_thresh": P.VAL_TUNED_L31_MATCHED_ARGMAX_THRESH,
        },
        "L3_2_schmitt_knn_params": {
            "registered_theta": P.VAL_TUNED_SCHMITT_THETA,
            "registered_delta": P.VAL_TUNED_SCHMITT_DELTA,
        },
        "L3_5_online_dedup_grid": {
            "grid_means": od_means,
            "best_val_dev_threshold": best_od_th,
            "registered_threshold_in_d462_probes": P.VAL_TUNED_ONLINEDEDUP_THRESH,
        },
        "L3_6_ridge_lambda_grid": {
            "grid_means": ridge_means,
            "best_val_dev_lambda": best_ridge_lam,
            "registered_lambda_in_d462_probes": P.VAL_TUNED_L36_RIDGE_LAMBDA,
        },
        "L3_4_comparator_grids": {
            "best_1d": {"util": round(best1[0], 5), "peak": round(best1[1], 3), "registered": P.VAL_TUNED_L34_1D_PEAK},
            "best_2d": {"util": round(best2[0], 5), "peak": round(best2[1], 3), "margin": round(best2[2], 3), "registered": [P.VAL_TUNED_L34_2D_PEAK, P.VAL_TUNED_L34_2D_MARGIN]},
            "best_3d": {"util": round(best3[0], 5), "peak": round(best3[1], 3), "margin": round(best3[2], 3), "ground": round(best3[3], 3), "registered": [P.VAL_TUNED_L34_3D_PEAK, P.VAL_TUNED_L34_3D_MARGIN, P.VAL_TUNED_L34_3D_GROUND]},
            "best_1ema_c": {"util": round(best_emac[0], 5), "rho": round(best_emac[1], 3), "th": round(best_emac[2], 4), "gd": round(best_emac[3], 3), "registered": [P.VAL_TUNED_L34_EMAC_RHO, P.VAL_TUNED_L34_EMAC_TH, P.VAL_TUNED_L34_EMAC_GD]},
            "best_1ema_1gd": {"util": round(best_ema1gd[0], 5), "rho": round(best_ema1gd[1], 3), "th": round(best_ema1gd[2], 4), "gd": round(best_ema1gd[3], 3), "registered": [P.VAL_TUNED_L34_EMA_1GD_RHO, P.VAL_TUNED_L34_EMA_1GD_TH, P.VAL_TUNED_L34_EMA_1GD_GD]},
            "best_1ema_abs": {"util": round(best_emaabs[0], 5), "rho": round(best_emaabs[1], 3), "th": round(best_emaabs[2], 4), "gd": round(best_emaabs[3], 3), "registered": [P.VAL_TUNED_L34_EMA_ABS_RHO, P.VAL_TUNED_L34_EMA_ABS_TH, P.VAL_TUNED_L34_EMA_ABS_GD]},
            "best_3scalar_ema": {"util": round(best_3sc[0], 5), "w1": best_3sc[1], "w2": best_3sc[2], "w3": best_3sc[3], "th": best_3sc[4], "gd": best_3sc[5], "registered": [P.VAL_TUNED_L34_3SCALAR_W1, P.VAL_TUNED_L34_3SCALAR_W2, P.VAL_TUNED_L34_3SCALAR_W3, P.VAL_TUNED_L34_3SCALAR_TH, P.VAL_TUNED_L34_3SCALAR_GD]},
            "best_per_page_table": {"util": round(best_perpage[0], 5), "rho": best_perpage[1], "th": best_perpage[2], "registered": [P.VAL_TUNED_L34_PERPAGE_RHO, P.VAL_TUNED_L34_PERPAGE_TH]},
            "best_vector_ema_128d": {"util": round(best_v128[0], 5), "rho": best_v128[1], "th": best_v128[2], "registered": [P.VAL_TUNED_L34_VEMA128_RHO, P.VAL_TUNED_L34_VEMA128_TH]},
        },
        "full_arm_constants_disclosed": {
            "living_mind_commit": _git_head_sha(LIVING_MIND_ROOT),
            "l31_hom_h_bar_init": P.VAL_TUNED_L31_C0_HBAR,
            "default_hom_h_bar_init_other_probes": 0.25,
            "thought_n2_g_ground_midpoint": 0.91,
            "thought_n2_d_confab_onset": 0.92,
            "thought_n2_g_dir_midpoint": 0.14,
            "pol_thresh_override": None,
            "pol_thresh_analytical_qw9940_joint640_orth_corr": round(float(man.pol_thresh), 5),
            "ear_local_z2_gamma_scope": 0.22,
            "corr_thresh": 0.45,
            "open_shannon_floor": 6.75,
            "cap_boost": 9.5,
        },
    }
    TUNING_LOG_JSON.write_text(json.dumps(log_payload, indent=2), encoding="utf-8")
    return log_payload


def _summarize_and_score(rows: list[dict[str, Any]], man_meta: dict[str, Any], poison_ok: bool) -> dict[str, Any]:
    primary_specs = [
        ("L3-1", "Delayed 16-Stored + 8-Natural-OOD 4-Domain Synthesis Apparatus Necessity (`comb24`: FactoredSpectral_C0 vs max[Unordered_NoPhaseClock, BlurredCap, Severed, OD_SlotDump]; ValTuned_ArgmaxKNN & Matched_ArgmaxKNN reported candidly at parity)", "L3_1_diff"),
        ("L3-2", "Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4: Persistent_C0 vs Best Non-Hysteretic Baseline; fixed Schmitt_Trigger_kNN(0.30, 0.45) at parity)", "L3_2_diff"),
        ("L3-3", "ZERO-NOISE 1-Factor Isolated Held-Out Unseen Z_2 Polarity Mouth Transfer (sigma=0.00, NoAffSuppress: Full_Z2 vs Capable No_Z2_KeepNegInVSeq)", "L3_3_diff"),
        ("L3-4", "Counterbalanced Unseen-Page Discredited-Dossier Directional 12D SO(12)_self vs max[ValTuned_PerPageTable, NoSelf, Val1D, Val2D, Val3D, Val1EMA_c, Val1EMA_1gd, Val1EMA_abs, Val3Scalar_EMA, SO11_Scramble, SO3x3x5_Rot, Always, 0]", "L3_4_diff"),
        ("L3-5", "Equal-Capacity |clique|>=3 Offline C3 Sleep Sweep vs max[StayAwake, StayAwake_ReadPool, ReadTime_Clique3_Pool, ValTuned_OnlineDedup]", "L3_5_diff"),
        ("L3-6", "Post-Eviction Zipfian Correlated Cross-Article Bipartite Centered EP vs max[Hebbian_1Step, EP_Off, RawCue, PostEvict_Recall]", "L3_6_diff"),
    ]
    secondary_specs = [
        ("S1", "Exact Isolated Directional SO(12)_self Ablation Gain (Full_12D_SO12 vs NoSelf disable_self_gate=True)", "S1_isolated_so12_self_diff"),
        ("S2", "Pure N=0 Chatter Denoising Gain (Sleep_C3 vs max[StayAwake, ReadPool, ValTuned_OnlineDedup] at N=0)", "S2_pure_n0_denoise_diff"),
        ("S3", "Causal Cross-Epoch Tikhonov-ZCA Procrustes Amnesia-Prevention (Rebased_Q F1 - Unaligned_NoQ F1)", "S3_procrustes_f1_diff"),
        ("S4", "Vocal-Tract Working-Oscillator Refractory Loop Suppression (VocalOnly_NoOsc rep4 - FactoredSpectral_C0 rep4)", "S4_loop_suppression_diff"),
        ("S5", "Single-Shot Stored-16 Recall Parity Trade-off (FactoredSpectral_C0 vs ValTuned_ArgmaxKNN on stored-only GGS)", "S5_c0_vs_val_argmax_ggs_diff"),
        ("S6", "Generated Dual-Fact Co-Active Synthesis Coverage (C0 Type II gen min_cov - Argmax Type II gen min_cov; structural for single-page Argmax)", "S6_dual_gen_min_cov_diff"),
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

    scalar_keys = [k for k in rows[0] if k not in ("seed", "split", "gallery")]
    means = {k: float(np.mean([float(r[k]) for r in rows])) for k in scalar_keys}

    max_g18_vec = float(max(r["gate18_stored_vec_err"] for r in rows))
    max_g18_hraw = float(max(r["gate18_hraw_err"] for r in rows))
    max_g18_sself = float(max(r["gate18_sself_err"] for r in rows))
    max_g18_gspeak = float(max(r["gate18_gspeak_err"] for r in rows))
    total_nat_par = int(sum(r["gate18_nat_parity_of_3"] for r in rows))
    total_nat_nonab = int(sum(r["gate18_nonabstain_count"] for r in rows))
    total_nat_nonab_par = int(sum(r["gate18_nonabstain_parity"] for r in rows))
    total_wrong_nonab_par = int(sum(r["gate18_wrong_frame_nonabstain_parity"] for r in rows))
    total_wrong_ign = int(sum(r["gate18_wrong_frame_ignited"] for r in rows))
    max_r3_diff = float(max(r["r3_tensor_diff"] for r in rows))

    gates = {
        "G1_behavioral_all3_pass": bool(all(r["behavioral_all3_pass"] == 1.0 for r in rows)),
        "G2_poison_mkn4_zero_access": bool(poison_ok),
        "G3_r3_tensor_diff_zero": bool(max_r3_diff == 0.0),
        "G4_r3_text_parity_100pct": bool(all(r["r3_text_parity"] == 1.0 for r in rows)),
        "G5_gate18_improper_reflection_live_thought_lt_1e12": bool(
            max(max_g18_vec, max_g18_hraw, max_g18_sself, max_g18_gspeak) < 1e-12
        ),
        "G6_gate18_nat_parity_100pct": bool(
            total_nat_par == 3 * len(rows)
            and total_nat_nonab_par == total_nat_nonab
            and total_nat_nonab >= int(1.5 * len(rows))
        ),
        "G7_gate18_wrong_frame_fails_nonabstain": bool(total_wrong_nonab_par == 0),
        "G8_procrustes_cross_epoch_cos_ge_070": bool(
            means["S3_procrustes_rebased_cos"] >= 0.70 and means["S3_procrustes_f1_diff"] >= 0.15
        ),
        "G9_sealed_unseen_polarity_and_noncontraction_gate": bool(
            means["L3_3_ear_unseen_bal"] >= 0.85
            and means["L3_3_ear_noncontr_unseen_rec"] >= 0.70
            and means["L3_3_ear_aff_spec"] >= 0.90
            and means["L3_3_ear_sealed_comp_aff_spec"] >= 0.70
        ),
        "G10_structural_bpe_mask_and_refractory_loop_gate": bool(
            means["L3_1_FactoredSpectral_C0_bpe_splice"] < 0.02
            and means["L3_1_FactoredSpectral_C0_rep4"] < 0.02
        ),
        "G11_structural_markup_mask_and_low_copy": bool(
            means["L3_1_FactoredSpectral_C0_markup_leak"] < 0.02
            and means["L3_1_FactoredSpectral_C0_copy6"] < 0.10
        ),
        "G12_l32_and_l35_beat_oracle_controls": bool(
            means["L3_2_diff"] > 0.15 and means["L3_5_vs_oracle_odedup_diff"] > 0.03
        ),
        "G13_so12_directional_causal_coupling": bool(
            means["L3_4_so11_scramble_max_dg_speak"] > 0.30
            and means["L3_4_subrot_scramble_max_dg_speak"] > 0.30
            and means["L3_4_so11_scramble_diff"] > 0.10
            and means["L3_4_subrot_scramble_diff"] > 0.10
            and means["L3_4_role_a_diff"] > 0.0
            and means["L3_4_role_b_diff"] > 0.0
            and means["S1_isolated_so12_self_diff"] > 0.10
        ),
        "G14_oos_human_vs_wordsalad_and_protosyntax_gate": bool(
            means["L3_1_Human_Reference_gram_fidelity"] >= 0.78
            and means["L3_1_Shuffled_Human_gram_fidelity"] <= 0.35
            and (means["L3_1_Human_Reference_gram_fidelity"] - means["L3_1_Shuffled_Human_gram_fidelity"]) >= 0.45
            and (means["L3_1_Human_Reference_gram_fidelity"] - means["L3_1_FactoredSpectral_C0_gram_fidelity"]) >= 0.25
            and means["L3_1_FactoredSpectral_C0_gram_fidelity"] > means["L3_1_OD_SlotDump_gram_fidelity"]
        ),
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
            "mean_hraw_err": means["gate18_hraw_err"],
            "max_sself_err": max_g18_sself,
            "max_gspeak_err": max_g18_gspeak,
            "nat_parity": f"{total_nat_par}/{3 * len(rows)}",
            "nat_nonabstain_parity": f"{total_nat_nonab_par}/{total_nat_nonab}",
            "wrong_frame_nonabstain_parity": f"{total_wrong_nonab_par}/{total_nat_nonab}",
            "wrong_frame_ignited": f"{total_wrong_ign}/{total_nat_nonab}",
        },
        "means": means,
        "manifold_summary": {
            "architecture_label": man_meta["architecture_label"],
            "live_continuous_parameters": man_meta["live_continuous_parameters"],
            "discrete_and_metadata_elements": man_meta["discrete_and_metadata_elements"],
            "total_npz_elements": man_meta["total_npz_elements"],
            "dtype_element_breakdown": man_meta.get("dtype_element_breakdown", {}),
            "offline_lexical_seed_inventory": man_meta["offline_lexical_seed_inventory"],
            "live_manifold_mb": man_meta["live_manifold_mb"],
            "procrustes_anchor_cos_before": man_meta["procrustes_anchor_cos_before"],
            "procrustes_anchor_cos_after": man_meta["procrustes_anchor_cos_after"],
            "heldout_unseen_neg_auc": man_meta["polarity_diagnostics"]["heldout_unseen_neg_auc"],
            "n_heldout_unseen_neg_tokens": man_meta["polarity_diagnostics"]["n_heldout_unseen_neg_tokens"],
            "random_6pair_neg_auc_mean": man_meta["polarity_diagnostics"]["random_6pair_20draw_mean_auc"],
            "random_6pair_neg_auc_max": man_meta["polarity_diagnostics"]["random_6pair_20draw_max_auc"],
        },
    }


def _write_gallery_md(rows: list[dict[str, Any]], out_path: Path, title_suffix: str) -> None:
    n_cap = sum(len(r.get("gallery") or []) for r in rows)
    n_tot_stored = 16 * len(rows)
    lines = [
        f"# Stage S22 (`d462_pure_physics_language3_v8`) — Uncherrypicked 4-Domain Speech Gallery ({title_suffix})",
        "",
        f"Captures **`{n_cap}` of `{n_tot_stored}`** stored-episode continuations (`2` deterministic first seeds × `8` prompts = `2` per domain across ALL 4 external public benchmark domains: `wt103_encyclopedia`, `ptb_wsj_news`, `brown_learned_nonfiction`, `gutenberg_fiction`) verbatim with **Source-Blind OOS Human & Shuffled-Human `gram_fidelity`**, `GGS = signed_ord_F1 * gram_fidelity`, `syn_pmi`, `bpe_splice`, `dbl_verb`, `syntax_clash`, `markup_leak`, and `rep4`.",
        "",
    ]
    for r in rows:
        gal = r.get("gallery") or []
        if not gal:
            continue
        lines.append(f"## Seed `{r['seed']}` (`{r['split']}`)")
        lines.append("")
        for item in gal:
            lines.append(f"### `[{item['domain']}]` Prompt: `\"{item['prompt']}\"`")
            lines.append(
                f"- **Human Source (`ext_nll = {item['human_nll']:.2f}`, `oos_gram_fid = {item.get('human_gram_fid', 0.0):.3f}`, `shuffled_gram_fid = {item.get('shuffled_gram_fid', 0.0):.3f}`):** {item['source']}"
            )
            for arm_name in ("FactoredSpectral_C0", "Unordered_NoPhaseClock", "OD_SlotDump", "ValTuned_ArgmaxKNN", "Hybrid_DisclosedMKN4"):
                ad = item["arms"][arm_name]
                lines.append(
                    f"- **`{arm_name}`** (`ggs={ad['ggs']:.3f}`, `signed_ord_F1={ad['signed_ord_f1']:.3f}`, "
                    f"`gram_fid={ad['gram_fidelity']:.3f}`, `syn_pmi={ad.get('syn_pmi', 0.0):+.2f}`, `lemma_F1={ad['lemma_f1']:.3f}`, "
                    f"`ext_nll={ad['ext_nll']:.2f}`, `bpe={ad['bpe_splice']}`, `dblV={ad['dbl_verb']}`, "
                    f"`clash={ad['clash']}`, `leak={ad['leak']}`, `rep4={ad['rep4']:.3f}`): {ad['text']}"
                )
            lines.append("")
    out_path.write_text("\n".join(lines), encoding="utf-8")


def _write_report_md(
    summary: dict[str, Any],
    py_hashes: list[str],
    pyo_hashes: list[str],
    runtime_s: float,
    out_path: Path,
) -> None:
    m = summary["means"]
    g18 = summary["gate18_summary"]
    man_s = summary["manifold_summary"]
    seeds_inv = man_s["offline_lexical_seed_inventory"]
    dt_b = man_s.get("dtype_element_breakdown", {})
    py_eq_pyo = (py_hashes == pyo_hashes)
    all_met = bool(
        summary["n_primaries_pass_holm"] == 6
        and summary["n_gates_pass"] == summary["n_gates_total"]
        and py_eq_pyo
    )
    failed_gates = [gk for gk, gv in summary["gates"].items() if not gv]
    milestone_line = (
        f"**`LANGUAGE-3: CANDIDATE PASS ({summary['n_primaries_pass_holm']}/6 primaries, {summary['n_gates_pass']}/{summary['n_gates_total']} gates, 3-seed py==pyO={py_eq_pyo}; pending unanimous Dual-Family 0B/0M R1 audit)`**"
        if all_met
        else f"**`LANGUAGE-3: NOT MET ({summary['n_primaries_pass_holm']}/6 primaries, {summary['n_gates_pass']}/{summary['n_gates_total']} gates; failed: {', '.join(failed_gates) or 'primaries/parity'})`**"
    )
    lines = [
        "# Stage S22 (`d462_pure_physics_language3_v8`) — Confirmatory Report",
        "",
        "## Milestone Status",
        f"- **Stopping-Rule Verdict:** {milestone_line}",
        "",
        "## 0. Front-Page Scope & Honest Proto-Syntactic Prose Disclaimer",
        "> **IMPORTANT SCIENTIFIC SCOPE:** `FactoredSpectral_C0` is a zero-neural-network, zero-backpropagation, zero-MKN-4 pure-physics coupled-oscillator + low-rank spectral-manifold organism (`living-mind v0.0.5-dev`). Its generated utterances are **grounded proto-syntactic / telegraphic English continuations** (mean source-blind OOS `gram_fidelity = "
        f"{m['L3_1_FactoredSpectral_C0_gram_fidelity']:.3f}`, `syn_pmi = {m['L3_1_FactoredSpectral_C0_syn_pmi']:+.2f}`, `ext_nll = {m['L3_1_FactoredSpectral_C0_ext_nll']:.2f}`), **NOT** neural-LM-grade fluent prose (`Human_Reference` evaluated strictly out-of-sample by the exact same source-blind evaluator with zero self-whitelist and zero `src_nll` subtraction scores `gram_fidelity = "
        f"{m['L3_1_Human_Reference_gram_fidelity']:.3f}`, `syn_pmi = {m['L3_1_Human_Reference_syn_pmi']:+.2f}`, `ext_nll = {m['L3_1_FactoredSpectral_C0_human_nll']:.2f}`; identical-bag-of-words `Shuffled_Human` scores `gram_fidelity = {m['L3_1_Shuffled_Human_gram_fidelity']:.3f}`, `syn_pmi = {m['L3_1_Shuffled_Human_syn_pmi']:+.2f}`). An uncherrypicked sample of `16/320` stored continuations (`2` first seeds × `8` prompts, `2` per domain) is archived verbatim in `SPEECH_GALLERY.md`. When `C0` abstains it emits clean silence `\"\"`; false-positive OOD turns (fraction `1 - ood_silence`) still emit ungrounded continuations.",
        "",
        "## 1. Honest Architectural, Parameter, Seed-List, `d460`-Informed Updates & Exhaustive Discrete-Ops Disclosure",
        "- **Canonical Spine:** `living-mind v0.0.5-dev` (`UnifiedLivingMindOrganism`, zero body fork, bistable `$C^\\infty$` Schmitt-trigger `C0`, **True Directional 12D `SO(12)_self` via Live `$O(128)`-Equivariant Stiefel Frame `U_oja` (`128 × 11`)**, complete-linkage `|clique| >= 3` offline `C3` sleep, true quadratic-cost bipartite Centered EP, `FoldCoreArchive v0.2.2` locked inside `PREREG_LOCK.json`).",
        f"- **Exact Parameter & `.npz` Accounting (`FactoredSpectral_C0`):** {man_s['architecture_label']} — **`{man_s['live_continuous_parameters']:,}` live continuous parameters** + **`{man_s['discrete_and_metadata_elements']:,}` discrete/metadata elements** = **`{man_s['total_npz_elements']:,}` total `.npz` elements** (`float32={dt_b.get('float32', 0):,}`, `float64={dt_b.get('float64', 0):,}`, `int/uint8={dt_b.get('int_and_uint8', 0):,}`, `{man_s['live_manifold_mb']:.1f} MiB` on disk). Zero neural nets, zero backprop, verified `0` explicit MKN-4 accesses (`PoisonMKN4 = {summary['gates']['G2_poison_mkn4_zero_access']}`).",
        f"- **Offline Lexical Seed Inventory (Explicitly Disclosed):** `polarity_minimal_pairs = {seeds_inv['polarity_minimal_pairs']}`, `correlative_seed_tokens = {seeds_inv['correlative_seed_tokens']}`, `clause_junction_seed_tokens = {seeds_inv['clause_junction_seed_tokens']}`, `predicate_verb_seed_tokens = {seeds_inv['predicate_verb_seed_tokens']}`, `noun_anchor_seed_tokens = {seeds_inv['noun_anchor_seed_tokens']}`. Used offline during `d462_atlas.py` spectral axis construction (runtime lexical/token helpers are exhaustively listed in items 1–18 below).",
        "- **Transparent Disclosure of `d460`/`d461`-Informed Updates:** Informed by frozen `d460` Dual-Family R1 audits (`Opus 5.5` 2B/2M/9m + `Neon` 0B/1M/5m) and frozen `d461` (`4/6` primaries, `12/14` gates, `LANGUAGE-3: NOT MET`), validated strictly on fresh `d462` non-sealed data (`ext_cal_holdout` + `val_dev`) prior to cryptographic lock on fresh `0`-overlap `d462_test_episodes_SEALED.json`: (a) `d462_atlas.py` upgrades the closed-form 6-pair Fisher-LDA polarity dipole from block-diagonal 4-block covariance to **exact Full Joint 640D Covariance (`Σ_640`, `0.50*mean_ev` ridge) + Joint 320D Left-Context (`Σ_320`)**, analytically whitening cross-block modal/pronoun correlations (`pol ⊥ corr`, `q_w = 0.9940`, ZERO extra lexical seeds, exact `$O(128) × O(192)` equivariance), (b) `L3-4` upgrades to **8-session 100%-domain-symmetric 6-sentence discredited-dossier unseen-page generalization** (`U[0..2]/R[0..2]` Phase-1 calibration → NEVER-SEEN `U[3..5]/R[3..5]` Phase-2 `96` unseen-page turns/seed, EVERY domain unreliable once in `Role A` and once in `Role B`, UNMODIFIED `living-mind v0.0.5-dev`), (c) `L3-1` symmetrically tunes BOTH `C0 h_bar` and `ValTuned_ArgmaxKNN` on `val_dev` (zero static 1-shot threshold overclaim), (d) `L3-3` primary is **zero-noise (`sigma = 0.00`)** with continuous local-scope `$Z_2$` ear and non-contraction `G9`, and (e) `d462_evaluators.py` uses strictly source-blind OOS `syn_pmi` validated on 0%-in-sample `ext_cal_holdout` AND `Shuffled_Human` (`G14`).",
        "- **Exhaustive 18-Item Disclosed Discrete Structural Operations & Non-ODE Helpers:**",
        "  1. Deterministic greedy `np.argmax(e_total)` token readout over `50,257` continuous energies (`d462_voice.py`).",
        "  2. Offline `64`-cluster spherical assignment `np.argmax(x_syn @ centers_syn.T)` (`d462_atlas.py`).",
        f"  3. Structural BPE-initial-space & punctuation validity masks (`bpe_splice = {m['L3_1_FactoredSpectral_C0_bpe_splice']:.4f}`, `markup_leak = {m['L3_1_FactoredSpectral_C0_markup_leak']:.4f}` are **structural mask invariants**).",
        "  4. Atomic intraword continuation phase-lock (`pending_cont_slot`, `-1e9` non-continuation mask when `cos >= 0.88` head matches).",
        "  5. Discrete phase-bin advancement `while` loop (`cur_phase_bin`, `d462_voice.py`).",
        "  6. Period-token emission schedule (`step < 3`, `step < gen_limit - 4`, `step >= gen_limit - 3`).",
        "  7. Polarity realization window (`pol_debt > 0.1 and step <= 10`) and `prompt_has_neg` suppression gate (`d462_voice.py`).",
        "  8. Ear sentence-initial TitleCase-to-lowercase single-token fallback & atomic BPE word grouping (`d462_voice.py`).",
        "  9. Spherical-cap slot energy aggregation `np.max` over active content slots (`d462_voice.py`).",
        "  10. `C0` ignition threshold readout `a_mem >= c0_lit_threshold` (`0.25`, `living_mind/organism.py`).",
        "  11. Co-active page ordering `sorted(lit_indices)` and top-2 co-active page cap (`living_mind/organism.py`, `d462_voice.py`).",
        "  12. Working-memory `c_slot` first-match consumption loop (`living_mind/organism.py`).",
        "  13. Fast-memory corroboration-dedup best-slot scan & `100 * corrob + 0.01 * age` eviction (`living_mind/organism.py`).",
        "  14. Cold-archive deduplication threshold (`0.985`) and FoldCore radar top-k inhibition / familiarity floor (`living_mind/archive_dock.py`, `foldcore_vault.py`).",
        "  15. Offline greedy complete-linkage `|clique| >= 3` graph partitioning over the `O(D)`-invariant Gram matrix (`living_mind/archive_dock.py`).",
        "  16. Hard speech-action decision readout `g_speak >= 0.45` (`d462_probes.py`).",
        "  17. Working-oscillator refractory loop penalty (`r_ref`, `r_bi` — designed physical refractory mechanism driving `S4`).",
        "  18. Continuous local-scope `$Z_2$` polarity recurrence (`dz_w = p_w(1 - 2 r_neg) - r_neg c_w(1 - p_w)`, `gamma_scope = 0.22`, `d462_voice.py`).",
        f"- **Closed-Form 6-Pair `p_uni`-Weighted Full Joint 640D (`Σ_640`) Fisher-LDA Polarity Dipole (`pol ⊥ corr`, ZERO Optimization):** Diagnostic held-out unseen negation `AUC = {man_s['heldout_unseen_neg_auc']:.4f}` across `{man_s['n_heldout_unseen_neg_tokens']}` unseen forms vs `30` affirmatives (20-draw Random-6-Pair `mean = {man_s['random_6pair_neg_auc_mean']:.4f}`, `max = {man_s['random_6pair_neg_auc_max']:.4f}`).",
        f"- **Tikhonov-ZCA 12K-Anchor Procrustes `Q_rebase`:** Anchor cosine lifted `{man_s['procrustes_anchor_cos_before']:.4f}` → **`{man_s['procrustes_anchor_cos_after']:.4f}`**.",
        "- **Zero-Overlap 5-Split Public Corpus:** 4 external public benchmark corpora ONLY (`gutenberg_fiction` 100% pure Gutenberg across all 5 book-disjoint splits; `val_dev = chesterton-brown + austen-sense`, `test_sealed = melville-moby_dick`, `ext_cal_holdout = chesterton-ball`); `0` prior `d457`–`d461` eval `doc_id` overlap; `0` doc/source overlap across all 10 split pairs; `0` word-8-gram, `0` strict alnum-8-gram, AND `0` BPE-8-gram overlap across all eval & `ext_cal_holdout` pairs.",
        f"- **Runtime & Dual-Mode Determinism:** `n = {summary['n_seeds']}` fresh sealed seeds (`46211..46230`), runtime `{runtime_s:.1f}s`, 3-seed `python3 == python3 -O` bit-parity (`46211..46213`) = **`{py_eq_pyo}`** (`{py_hashes[0][:16]}...`, `{py_hashes[1][:16]}...`, `{py_hashes[2][:16]}...`).",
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
        f"- **`L3-1` Delayed 16-Stored + 8-OOD Synthesis (`comb24`):** **`FactoredSpectral_C0(h_bar={P.VAL_TUNED_L31_C0_HBAR:.2f}) = {m['L3_1_FactoredSpectral_C0_comb24']:.4f}`** (stored-16 `GGS = {m['L3_1_FactoredSpectral_C0_ggs']:.4f}`, OOD-8 silence = `{m['L3_1_FactoredSpectral_C0_ood_silence']:.4f}`) vs physical ablations: `Unordered_NoPhaseClock = {m['L3_1_Unordered_NoPhaseClock_comb24']:.4f}`, `BlurredCap = {m['L3_1_BlurredCap_comb24']:.4f}`, `OD_SlotDump = {m['L3_1_OD_SlotDump_comb24']:.4f}` (stored `GGS = {m['L3_1_OD_SlotDump_ggs']:.4f}`), `Severed = {m['L3_1_Severed_comb24']:.4f}`; Candid discrete-argmax parity references: `ValTuned_ArgmaxKNN(th={P.VAL_TUNED_L31_ARGMAX_THRESH:.3f}) = {m['L3_1_ValTuned_ArgmaxKNN_comb24']:.4f}` (stored `GGS = {m['L3_1_ValTuned_ArgmaxKNN_ggs']:.4f}`, OOD = `{m['L3_1_ValTuned_ArgmaxKNN_ood_silence']:.4f}`, `C0 - ValArgmax = {m['L3_1_c0_vs_val_argmax_comb24_diff']:+.4f}`), `Matched_ArgmaxKNN(th={P.VAL_TUNED_L31_MATCHED_ARGMAX_THRESH:.3f}) = {m['L3_1_Matched_ArgmaxKNN_comb24']:.4f}` (`C0 - Matched = {m['L3_1_c0_vs_matched_argmax_comb24_diff']:+.4f}`); Reference upper bounds: `Hybrid_DisclosedMKN4 = {m['L3_1_Hybrid_DisclosedMKN4_comb24']:.4f}`, R3-violating `Verbatim_kNN_Recite = {m['L3_1_Verbatim_kNN_Recite_comb24']:.4f}`.",
        f"- **`L3-1` Source-Blind OOS Evaluator (`G14` 4-Tier Discriminator, ZERO self-whitelist & ZERO `src_nll` subtraction):** **`Human_Reference gram_fidelity = {m['L3_1_Human_Reference_gram_fidelity']:.4f}`** (`syn_pmi={m['L3_1_Human_Reference_syn_pmi']:+.3f}`, `bpe={m['L3_1_Human_Reference_bpe_splice']:.4f}`, `clash={m['L3_1_Human_Reference_syntax_clash']:.4f}`, `bloat={m['L3_1_Human_Reference_scaffold_bloat']:.4f}`) vs **`Shuffled_Human = {m['L3_1_Shuffled_Human_gram_fidelity']:.4f}`** (`syn_pmi={m['L3_1_Shuffled_Human_syn_pmi']:+.3f}`, gap `+{m['L3_1_Human_Reference_gram_fidelity'] - m['L3_1_Shuffled_Human_gram_fidelity']:.4f}`!), **`FactoredSpectral_C0 = {m['L3_1_FactoredSpectral_C0_gram_fidelity']:.4f}`** (`syn_pmi={m['L3_1_FactoredSpectral_C0_syn_pmi']:+.3f}`, human gap `+{m['L3_1_Human_Reference_gram_fidelity'] - m['L3_1_FactoredSpectral_C0_gram_fidelity']:.4f}`), `OD_SlotDump = {m['L3_1_OD_SlotDump_gram_fidelity']:.4f}`; Stored-16 `ext_nll = {m['L3_1_FactoredSpectral_C0_ext_nll']:.3f}` vs `Human_Reference ext_nll = {m['L3_1_FactoredSpectral_C0_human_nll']:.3f}` (mean per-item `|gen_nll - src_nll| = {m['L3_1_FactoredSpectral_C0_nll_gap']:.3f}`); `bpe_splice = {m['L3_1_FactoredSpectral_C0_bpe_splice']:.4f}` (mask invariant), `dbl_verb = {m['L3_1_FactoredSpectral_C0_dbl_verb']:.4f}`, `syntax_clash = {m['L3_1_FactoredSpectral_C0_syntax_clash']:.4f}`, `bloat = {m['L3_1_FactoredSpectral_C0_scaffold_bloat']:.4f}`, `dangling = {m['L3_1_FactoredSpectral_C0_dangling']:.4f}`, `markup_leak = {m['L3_1_FactoredSpectral_C0_markup_leak']:.4f}` (mask invariant), `rep4 = {m['L3_1_FactoredSpectral_C0_rep4']:.4f}` (refractory oscillator vs `VocalOnly_NoOsc = {m['L3_1_VocalOnly_NoOsc_rep4']:.4f}`), `copy6 = {m['L3_1_FactoredSpectral_C0_copy6']:.4f}`.",
        f"- **`L3-2` Unified 5-Regime Hysteretic Bistability (Natural Keys + Blended R2/R4 Cues; deterministic structural hysteresis separation `SD=0`):** `Persistent_C0 = {m['L3_2_c0_comp']:.4f}` matches fixed preregistered **`Schmitt_Trigger_kNN(0.30, 0.45) = {m['L3_2_schmitt_knn_comp']:.4f}`** (`diff = {m['L3_2_c0_vs_schmitt_diff']:+.4f}`) smoothly with zero `argmax`, while beating ALL non-hysteretic baselines: `Oracle_EMA_RelMargin = {m['L3_2_oracle_ema_relmargin_comp']:.4f}`, `Oracle_Thresh = {m['L3_2_oracle_thresh_comp']:.4f}`, `RelMargin = {m['L3_2_relmargin_comp']:.4f}`, `Argmax = {m['L3_2_argmax_comp']:.4f}`, `Oracle_Softmax = {m['L3_2_oracle_softmax_comp']:.4f}`, `Oracle_EMA_Softmax = {m['L3_2_oracle_ema_softmax_comp']:.4f}`; Dual generated `min_cov` (`S6`, structural for single-page `Argmax`): `C0 = {m['L3_2_c0_r2_gen_min_cov']:.4f}` vs `Argmax = {m['L3_2_argmax_r2_gen_min_cov']:.4f}`.",
        f"- **`L3-3` ZERO-NOISE 1-Factor Isolated Held-Out Unseen `$Z_2$` Polarity (Continuous Local-Scope Recurrence):** Sealed-corpus Ear `unseen_rec = {m['L3_3_ear_unseen_rec']:.4f}`, **non-contraction (`no 't`) unseen recall = `{m['L3_3_ear_noncontr_unseen_rec']:.4f}`** (`pool={m['L3_3_ear_noncontr_pool_size']:.0f}`), `seed6_rec = {m['L3_3_ear_seed6_rec']:.4f}`, `aff_spec = {m['L3_3_ear_aff_spec']:.4f}`, **`unseen_bal = {m['L3_3_ear_unseen_bal']:.4f}`**, **sealed-corpus compositional-affirmative spec = `{m['L3_3_ear_sealed_comp_aff_spec']:.4f}`** (`n={m['L3_3_ear_sealed_comp_aff_n']:.0f}`); Diagnostic static 24-item probes = `{m['L3_3_fresh_comp_probe_acc']:.4f}`. **Primary ZERO-NOISE Mouth (`sigma = 0.00`, `suppress_aff=False`):** `Full_Z2 = {m['L3_3_mouth_full_bal']:.4f}` (`neg={m['L3_3_mouth_full_neg']:.4f}`, `aff={m['L3_3_mouth_full_aff']:.4f}`) vs capable `No_Z2_KeepNegInVSeq = {m['L3_3_mouth_noz2_capable_bal']:.4f}` (`neg={m['L3_3_mouth_noz2_capable_neg']:.4f}`, `aff={m['L3_3_mouth_noz2_capable_aff']:.4f}`); Secondary noise sensitivity: `Iso128D_sigma0.72` `Full={m['L3_3_iso_noise_full_bal']:.4f}` vs `NoZ2={m['L3_3_iso_noise_noz2_bal']:.4f}` (`diff={m['L3_3_iso_noise_diff']:+.4f}`), `Scalar_sigma_pol=0.35 = {m['L3_3_mouth_full_scalar35_bal']:.4f}`, `WithAffSuppress = {m['L3_3_mouth_full_waff_bal']:.4f}`.",
        f"- **`L3-4` Counterbalanced 100%-Domain-Symmetric 6-Sentence Unseen-Page Discredited-Dossier Directional 12D `SO(12)_self` (`(+1, 0, -2)` Phase-2 unseen-page generalization utility over `8 × 12 = 96` unseen-page turns/seed after 12-turn Phase-1 causal calibration; all-24-turn diagnostic `Full = {m['L3_4_all24_full_util']:+.4f}` vs `NoSelf = {m['L3_4_all24_noself_util']:+.4f}`):** **`Full_12D_SO12 = {m['L3_4_full_util']:+.4f}`** (**Role A = `{m['L3_4_full_role_a_util']:+.4f}`**, **Role B = `{m['L3_4_full_role_b_util']:+.4f}`**, Phase-2 unseen `risk_dir(U)={m['L3_4_p2_unseen_risk_dir_U']:.3f}` vs `risk_dir(R)={m['L3_4_p2_unseen_risk_dir_R']:.3f}`, `flips={m['L3_4_self_decision_flips']:.2f}`, `||s_self[2:]||={m['L3_4_s_self_offplane_mean']:.3f}`) vs **`ValTuned_PerPageTable = {m['L3_4_val_per_page_table_util']:+.4f}`** (Opus B2 comparator — zero unseen-page transfer!), `NoSelf = {m['L3_4_noself_isolated_util']:+.4f}`, `ValTuned_1EMA_c = {m['L3_4_val_1ema_c_util']:+.4f}`, `ValTuned_1EMA_1gd = {m['L3_4_val_1ema_1gd_util']:+.4f}`, `ValTuned_1EMA_abs = {m['L3_4_val_1ema_abs_util']:+.4f}`, `ValTuned_3Scalar_EMA = {m['L3_4_val_3scalar_ema_util']:+.4f}`, `ValTuned_3D = {m['L3_4_val3d_util']:+.4f}`, `ValTuned_2D = {m['L3_4_val2d_util']:+.4f}`, `ValTuned_1D = {m['L3_4_val1d_util']:+.4f}`, `AlwaysAssert = {m['L3_4_always_util']:+.4f}`; Causal orientation readout checks (`G13`): `Equatorial_SO11_Scramble (3-draw) = {m['L3_4_so11_scramble_util']:+.4f}` (`max|Δg_speak| = {m['L3_4_so11_scramble_max_dg_speak']:.4f}`), Within-Subspace `SO(3)×SO(3)×SO(5)` Rotation (3-draw) = `{m['L3_4_subrot_scramble_util']:+.4f}` (`max|Δg_speak| = {m['L3_4_subrot_scramble_max_dg_speak']:.4f}`); Candid `10.7×`-larger 128D unconstrained continuous-state reference: **`ValTuned_VectorEMA_128D = {m['L3_4_val_vector_ema_128d_util']:+.4f}`**; Per-session diagnostic oracles: `Oracle_PerPageTable = {m['L3_4_oracle_per_page_table_util']:+.4f}`, `Oracle_1EMA_c = {m['L3_4_oracle_1ema_c_util']:+.4f}`, `Oracle_3D = {m['L3_4_oracle_3d_util']:+.4f}`.",
        f"- **`L3-5` Equal-Capacity `|clique| >= 3` Offline `C3` Sleep (Wave 26 Thm 5b engineered cosine band `[0.48, 0.78]` + `100*corrob` eviction priority):** `Sleep_C3 = {m['L3_5_sleep_total']:.4f}` (`ab_clean={m['L3_5_sleep_ab_clean']:.4f}`, `c_n0={m['L3_5_sleep_c_n0']:.4f}`, `c_n24={m['L3_5_sleep_c_n24']:.4f}`) vs `ReadTime_Clique3_Pool = {m['L3_5_readtime_clique3_total']:.4f}`, `StayAwake = {m['L3_5_awake_total']:.4f}`, `StayAwake_ReadPool = {m['L3_5_readpool_total']:.4f}`, `ValTuned_OnlineDedup = {m['L3_5_val_odedup_total']:.4f}`, AND per-seed **`Oracle_OnlineDedup = {m['L3_5_oracle_odedup_total']:.4f}`** (`diff vs Oracle = {m['L3_5_vs_oracle_odedup_diff']:+.4f}`).",
        f"- **`L3-6` Post-Eviction Zipfian Correlated Bipartite Centered EP (local fixed-point delta-rule equivalent `cos ~ 0.999`) & Cross-Epoch Procrustes:** `Bipartite_Centered_EP = {m['L3_6_ep_on_sel']:+.4f}` vs `Hebbian_1Step = {m['L3_6_hebbian_sel']:+.4f}` (`diff = {m['L3_6_vs_hebbian_diff']:+.4f}`), val-tuned offline `Ridge_Offline(lambda={P.VAL_TUNED_L36_RIDGE_LAMBDA:g}) = {m['L3_6_ridge_sel']:+.4f}` (`diff = {m['L3_6_vs_ridge_diff']:+.4f}`, parity), `EP_Off = {m['L3_6_ep_off_sel']:+.4f}`, `RawCue_Identity = {m['L3_6_raw_cue_sel']:+.4f}`, `PostEvict_Recall = {m['L3_6_post_evict_rec_sel']:+.4f}`; Cross-epoch `Rebased_Q cos = {m['S3_procrustes_rebased_cos']:.4f}` (`F1 = {m['S3_procrustes_rebased_f1']:.4f}`) vs `Unaligned_NoQ cos = {m['S3_procrustes_unaligned_cos']:.4f}` (`F1 = {m['S3_procrustes_unaligned_f1']:.4f}`).",
        "",
        "## 5. Integrity & Physics Gates (`G1..G14`)",
        f"- **Non-Tautological Gate 18 (TRUE Improper Reflections `det(Q128) = det(Q192) = -1`, From-Scratch Independent Ingestion + Live `update_homeostat_and_thought=True`):** `max_stored_vec/W_ep/U_oja_err = {g18['max_stored_vec_err']:.3e}` (`mean = {g18['mean_stored_vec_err']:.3e}`), `max_hraw_err = {g18['max_hraw_err']:.3e}`, `max_sself_err = {g18['max_sself_err']:.3e}`, `max_gspeak_err = {g18['max_gspeak_err']:.3e}`, `nat_parity = {g18['nat_parity']}`, `nonabstain_parity = {g18['nat_nonabstain_parity']}`, `wrong_frame_nonabstain_parity = {g18['wrong_frame_nonabstain_parity']}`, `wrong_frame_ignited = {g18['wrong_frame_ignited']}`.",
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
    ext_lm = CompactRecursiveMKN4(CACHE_DIR / "d462_ext_fluency_mkn4.npz")
    org_mkn4 = CompactRecursiveMKN4(CACHE_DIR / "d462_org_mkn4.npz")

    if mode == "--one-seed-hash":
        seed = int(sys.argv[2])
        split = sys.argv[3]
        allow_sealed = split == "test_sealed"
        if allow_sealed:
            verify_prereg_lock(verify_sealed_file=True)
        eps = load_episodes(split, allow_sealed_test=allow_sealed)
        row = P.run_single_seed_d461(
            seed=seed, split=split, tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4, episodes=eps
        )
        print(_strip_gallery_hash(row))
        return

    if mode == "--dev-val":
        t0 = time.perf_counter()
        eps = load_episodes("val_dev", allow_sealed_test=False)
        poison_ok = P.verify_poison_mkn4_zero_access(tok, man)
        tuning_log = run_val_dev_comparator_grid_log(eps, tok, man, ext_lm)
        rows = [
            P.run_single_seed_d461(
                seed=sd, split="val_dev", tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4,
                episodes=eps, capture_gallery=(i < 2),
            )
            for i, sd in enumerate(DEV_SEEDS)
        ]
        summary = _summarize_and_score(rows, man_meta, poison_ok)
        _write_gallery_md(rows, GALLERY_DEV_MD, "val_dev")
        print(json.dumps({
            "mode": "dev_val",
            "runtime_s": round(time.perf_counter() - t0, 2),
            "tuning_log_written": str(TUNING_LOG_JSON.name),
            "ext_cal_holdout": tuning_log["ext_cal_holdout_oos_calibration"],
            "l31_grids": tuning_log["L3_1_abstention_threshold_grids"],
            "best_val_od_thresh": tuning_log["L3_5_online_dedup_grid"]["best_val_dev_threshold"],
            "best_val_ridge_lam": tuning_log["L3_6_ridge_lambda_grid"]["best_val_dev_lambda"],
            "best_val_l34_grids": tuning_log["L3_4_comparator_grids"],
            "n_gates_pass": f"{summary['n_gates_pass']}/{summary['n_gates_total']}",
            "gates": summary["gates"],
            "gate18_summary": summary["gate18_summary"],
            "primaries": [(p["id"], round(p["mean"], 4), p["pos_neg_tie"]) for p in summary["primaries"]],
            "secondaries": [(s["id"], round(s["mean"], 4), s["pos_neg_tie"]) for s in summary["secondaries"]],
            "key_means": {
                k: round(summary["means"][k], 4)
                for k in (
                    "L3_1_Human_Reference_gram_fidelity", "L3_1_Shuffled_Human_gram_fidelity",
                    "L3_1_FactoredSpectral_C0_comb24", "L3_1_FactoredSpectral_C0_ggs",
                    "L3_1_FactoredSpectral_C0_ood_silence", "L3_1_FactoredSpectral_C0_gram_fidelity",
                    "L3_1_ValTuned_ArgmaxKNN_comb24", "L3_1_Matched_ArgmaxKNN_comb24",
                    "L3_1_Unordered_NoPhaseClock_comb24", "L3_1_BlurredCap_comb24", "L3_1_OD_SlotDump_comb24",
                    "L3_1_OD_SlotDump_gram_fidelity",
                    "L3_1_FactoredSpectral_C0_bpe_splice", "L3_1_FactoredSpectral_C0_rep4",
                    "L3_1_FactoredSpectral_C0_markup_leak", "L3_1_FactoredSpectral_C0_copy6",
                    "L3_2_c0_comp", "L3_2_schmitt_knn_comp", "L3_2_best_ctrl_comp",
                    "L3_3_ear_unseen_rec", "L3_3_ear_noncontr_unseen_rec", "L3_3_ear_aff_spec",
                    "L3_3_ear_unseen_bal", "L3_3_ear_sealed_comp_aff_spec", "L3_3_ear_sealed_comp_aff_n",
                    "L3_3_mouth_full_bal", "L3_3_mouth_noz2_capable_bal", "L3_3_iso_noise_diff",
                    "L3_4_full_util", "L3_4_full_role_a_util", "L3_4_full_role_b_util",
                    "L3_4_val_per_page_table_util", "L3_4_val_vector_ema_128d_util",
                    "L3_4_noself_isolated_util", "L3_4_so11_scramble_util", "L3_4_subrot_scramble_util",
                    "L3_4_val_1ema_c_util", "L3_4_val_3scalar_ema_util", "L3_4_val3d_util",
                    "L3_4_oracle_per_page_table_util", "L3_4_oracle_1ema_c_util", "L3_4_oracle_3d_util",
                    "L3_4_role_a_diff", "L3_4_role_b_diff",
                    "L3_5_sleep_total", "L3_5_val_odedup_total", "L3_5_oracle_odedup_total",
                    "L3_6_ep_on_sel", "L3_6_hebbian_sel", "L3_6_ridge_sel",
                    "S3_procrustes_rebased_cos", "S3_procrustes_rebased_f1", "S3_procrustes_unaligned_f1",
                )
            },
        }, indent=2))
        return

    if mode == "--confirmatory":
        lock = verify_prereg_lock(verify_sealed_file=True)
        t0 = time.perf_counter()
        eps = load_episodes("test_sealed", allow_sealed_test=True)
        poison_ok = P.verify_poison_mkn4_zero_access(tok, man)
        rows = []
        for idx, sd in enumerate(CONFIRMATORY_SEEDS):
            ts = time.perf_counter()
            row = P.run_single_seed_d461(
                seed=sd, split="test_sealed", tok=tok, man=man, ext_lm=ext_lm, org_mkn4=org_mkn4,
                episodes=eps, capture_gallery=(idx < 2),
            )
            rows.append(row)
            print(
                f"[d462] seed {sd} ({idx+1}/20) done in {time.perf_counter()-ts:.1f}s | "
                f"L31={row['L3_1_diff']:+.3f} L32={row['L3_2_diff']:+.2f} "
                f"L33={row['L3_3_diff']:+.3f} L34={row['L3_4_diff']:+.3f} "
                f"L35={row['L3_5_diff']:+.3f} L36={row['L3_6_diff']:+.3f} "
                f"g18={row['gate18_stored_vec_err']:.2e}",
                flush=True,
            )

        runtime_s = float(time.perf_counter() - t0)
        summary = _summarize_and_score(rows, man_meta, poison_ok)

        py_hashes: list[str] = []
        pyo_hashes: list[str] = []
        for k_chk in range(3):
            ph = _strip_gallery_hash(rows[k_chk])
            proc_o = subprocess.run(
                [sys.executable, "-O", str(Path(__file__).resolve()), "--one-seed-hash", str(CONFIRMATORY_SEEDS[k_chk]), "test_sealed"],
                capture_output=True, text=True, check=True,
            )
            poh = proc_o.stdout.strip().splitlines()[-1].strip()
            if ph != poh:
                raise RuntimeError(f"python3 != python3 -O mismatch on seed {CONFIRMATORY_SEEDS[k_chk]}: {ph} vs {poh}")
            py_hashes.append(ph)
            pyo_hashes.append(poh)

        payload = {
            "study": "d462_pure_physics_language3_v8",
            "lock_n_files": lock["n_locked_files"],
            "runtime_s": runtime_s,
            "py_hash_seed0": py_hashes[0],
            "pyo_hash_seed0": pyo_hashes[0],
            "py_hashes_first3": py_hashes,
            "pyo_hashes_first3": pyo_hashes,
            "py_eq_pyo": (py_hashes == pyo_hashes),
            "summary": summary,
            "rows": rows,
        }
        RESULTS_JSON.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        _write_gallery_md(rows, GALLERY_MD, "test_sealed")
        _write_report_md(summary, py_hashes, pyo_hashes, runtime_s, REPORT_MD)
        print(
            f"CONFIRMATORY DONE ({runtime_s:.1f}s): {summary['n_primaries_pass_holm']}/6 primaries, "
            f"{summary['n_gates_pass']}/{summary['n_gates_total']} gates, 3-seed py==pyO={py_hashes == pyo_hashes}",
            flush=True,
        )
        return

    raise ValueError(f"Unknown mode: {mode!r}")


if __name__ == "__main__":
    main()

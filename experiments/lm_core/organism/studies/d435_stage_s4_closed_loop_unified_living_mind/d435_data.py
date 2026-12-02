"""
Strictly Read-Only Frozen Zero-NN Ear/Mouth (WikiText-2 & Penn Treebank 1st-Look),
Real 3-Company Cross-Model Trace Loader (`exp_next_15`), & Symmetric Mahalanobis Pullback
(`W = G^{-1/2}`) Module (`d435_data.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy + read-only `zero_nn`):
  - ZERO `scipy`, ZERO ML/autograd/optimization libraries, ZERO `pickle`, ZERO bare `assert`s!
  - Strictly enforces `test_parsed_at_load = False` for ALL THREE held-out corpora during
    `--mode dev` and `--write-lock`:
      1. `ptb.test.txt` (1st-ever-look Penn Treebank held-out test set)
      2. `wikitext-test.arrow` (WikiText-2 historical regression check)
      3. `exp_next_15` `split == "test"` problems & 3-company traces (`fold_id = 0..19`)
  - Every frozen dataset file and every read-only external Python module is SHA-256 verified
    and locked in `PREREG_LOCK.json`.
"""
from __future__ import annotations

from collections import Counter
import json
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
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402

_STUDY_DIR = Path(__file__).resolve().parent
_D434_DIR = _STUDY_DIR.parent / "d434_stage_s3_unified_metriplectic_self_organizing_mind"
_D433_DIR = _STUDY_DIR.parent / "d433_stage_s1b_s2_metriplectic_dual_task_nonabelian"
_D432_DIR = _STUDY_DIR.parent / "d432_stage_s0b_s1_symmetric_metric_commit_slots"
_D431_DIR = _STUDY_DIR.parent / "d431_stage_s0_coherence_capital_body"
_D430_DIR = _STUDY_DIR.parent / "d430_organ4d_theorem_guided_lm"
_D425_DIR = _STUDY_DIR.parent / "d425_organ4_procrustes_gauge_npd"

for _ext_dir in (str(_D434_DIR), str(_D433_DIR), str(_D432_DIR), str(_D431_DIR)):
    if _ext_dir not in sys.path:
        sys.path.append(_ext_dir)

from d431_data import (  # noqa: E402
    build_centered_semantic_atlas_np,
    build_modified_kn3_archive,
    fit_train_flat_local_gauge_ops,
    solve_sparse_directed_coherence_capital_np,
)
from d434_data import (  # noqa: E402
    EXPECTED_V4_DATASET_SHA256,
    EXPECTED_V4_MANIFOLDS_SHA256,
    EXPECTED_WT2_SHA256,
    FROZEN_DATASET_FILES as _D434_FROZEN_DATASET_FILES,
    PLATONIC_ZERO_NN_DIR,
    SymmetricMetricPullback,
    WIKIDATA_CACHE_DIR,
    WIKITEXT2_DIR,
    _require,
    build_causal_multiscale_context_stream,
    build_two_subspace_dom_basis,
    file_sha256,
    fill_mkn3_batch,
    get_frozen_wt2_ear_mouth as _d434_get_frozen_wt2_ear_mouth,
    load_wikitext2_fullvocab_dataset,
    row_l2_normalize,
    verify_all_frozen_dataset_digests as _d434_verify_frozen_digests,
)

# Keep d435 study directory strictly at sys.path[0]
for _other_dir in (str(_D425_DIR), str(_D430_DIR), str(_D431_DIR), str(_D432_DIR), str(_D433_DIR), str(_D434_DIR)):
    if _other_dir in sys.path:
        sys.path.remove(_other_dir)
        sys.path.append(_other_dir)
if str(_STUDY_DIR) in sys.path:
    sys.path.remove(str(_STUDY_DIR))
sys.path.insert(0, str(_STUDY_DIR))

# ---------------------------------------------------------------------------
# Frozen Penn Treebank (1st-Ever Look!) & Real 3-Company exp_next_15 Paths & Digests
# ---------------------------------------------------------------------------
PTB_CACHE_DIR = Path("/Users/parzival/.cache/coherence_lattice_ptb")
EXPECTED_PTB_SHA256: dict[str, str] = {
    "ptb.train.txt": "fcea919f6cf83f35d4d00c6cbf08040d13d4155226340912e2fef9c9c4102cbf",
    "ptb.valid.txt": "c9fe6985fe0d4ccb578183407d7668fc6066c20700cb4cf87d8ff1cc34df1bf2",
    "ptb.test.txt": "dd65dff31e70846b2a6030a87482edcd5d199130cdcfa1f3dccbb033728deee0",
}

EXP_NEXT_15_CACHE_DIR = Path(
    "/Users/parzival/workspace/oneirocom/project89/coherence-lattice/"
    "platonic-manifolds/experiments/exp_next_15_multimodel_harvesting/cache"
)
EXP_NEXT_15_DONORS: tuple[str, ...] = ("qwen3_4b", "phi4_mini", "gemma3_4b")
EXPECTED_EXP_NEXT_15_SHA256: dict[str, str] = {
    "exp_next_15_problems.json": "6f03831031253f7c25ba85b38448bc0da60bccc5d58bf95fecb763f9be542c29",
    "exp_next_15_qwen3_4b_traces.jsonl": "c699070e4a9832daaf387e56fe24a992afe89eb29317c4e0999ca2ba8a25b90a",
    "exp_next_15_phi4_mini_traces.jsonl": "8ffe7df8078844d89a81c28adcf39a32c5fe1c008b247361465c247311b12e08",
    "exp_next_15_gemma3_4b_traces.jsonl": "1714f296a048ffab1c7a7c6d3d17766d9f6a8dd0891de40f778d174d0273883f",
}

FROZEN_DATASET_FILES: dict[str, Path] = {
    **_D434_FROZEN_DATASET_FILES,
    "ptb/ptb.train.txt": PTB_CACHE_DIR / "ptb.train.txt",
    "ptb/ptb.valid.txt": PTB_CACHE_DIR / "ptb.valid.txt",
    "ptb/ptb.test.txt": PTB_CACHE_DIR / "ptb.test.txt",
    "exp_next_15/exp_next_15_problems.json": EXP_NEXT_15_CACHE_DIR / "exp_next_15_problems.json",
    "exp_next_15/exp_next_15_qwen3_4b_traces.jsonl": EXP_NEXT_15_CACHE_DIR / "exp_next_15_qwen3_4b_traces.jsonl",
    "exp_next_15/exp_next_15_phi4_mini_traces.jsonl": EXP_NEXT_15_CACHE_DIR / "exp_next_15_phi4_mini_traces.jsonl",
    "exp_next_15/exp_next_15_gemma3_4b_traces.jsonl": EXP_NEXT_15_CACHE_DIR / "exp_next_15_gemma3_4b_traces.jsonl",
}

# Exact list of EVERY read-only external Python module executed by d435 (ALL locked & AST-audited; ZERO scipy!)
EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    "d425_data.py": _D425_DIR / "d425_data.py",
    "d430_data.py": _D430_DIR / "d430_data.py",
    "d431_data.py": _D431_DIR / "d431_data.py",
    "d431_body.py": _D431_DIR / "d431_body.py",
    "d432_data.py": _D432_DIR / "d432_data.py",
    "d432_body.py": _D432_DIR / "d432_body.py",
    "d433_data.py": _D433_DIR / "d433_data.py",
    "d433_body.py": _D433_DIR / "d433_body.py",
    "d434_data.py": _D434_DIR / "d434_data.py",
    "d434_body.py": _D434_DIR / "d434_body.py",
    "platonic_zero_nn/nematic_lohe.py": PLATONIC_ZERO_NN_DIR / "nematic_lohe.py",
    "platonic_zero_nn/causal_nematic.py": PLATONIC_ZERO_NN_DIR / "causal_nematic.py",
}

# Kept strictly inside `d435_data` so isolated `Probe E` subprocess verifies BOTH caches are `{}`!
_FROZEN_EAR_MOUTH_CACHE: dict[tuple[int, int, int, int, float, int], dict[str, Any]] = {}
_FROZEN_PTB_EAR_MOUTH_CACHE: dict[tuple[int, int, int, float, int, int], dict[str, Any]] = {}
_PTB_DATASET_CACHE: dict[tuple[bool, int], dict[str, Any]] = {}
_EXP_NEXT_15_CACHE: dict[bool, dict[str, Any]] = {}


def verify_all_frozen_dataset_digests() -> dict[str, str]:
    """Verify SHA-256 digests of ALL frozen datasets (WT-2, Wikidata v4, PTB, exp_next_15) without parsing test sets."""
    digests = dict(_d434_verify_frozen_digests())
    for fname, expected in EXPECTED_PTB_SHA256.items():
        fpath = PTB_CACHE_DIR / fname
        _require(fpath.is_file(), f"Missing frozen PTB file: {fpath}")
        actual = file_sha256(fpath)
        _require(actual == expected, f"Frozen PTB SHA-256 mismatch for {fname}: {actual} != {expected}")
        digests[f"ptb/{fname}"] = actual
    for fname, expected in EXPECTED_EXP_NEXT_15_SHA256.items():
        fpath = EXP_NEXT_15_CACHE_DIR / fname
        _require(fpath.is_file(), f"Missing frozen exp_next_15 file: {fpath}")
        actual = file_sha256(fpath)
        _require(actual == expected, f"Frozen exp_next_15 SHA-256 mismatch for {fname}: {actual} != {expected}")
        digests[f"exp_next_15/{fname}"] = actual
    return digests


def get_frozen_wt2_ear_mouth(
    *,
    min_count: int = 2,
    dim_total: int = 128,
    cc_steps: int = 35,
    r_dom: int = 10,
    kappa: float = 1.8,
    atlas_seed: int = 431000,
) -> dict[str, Any]:
    """
    Build and freeze the removable Zero-NN WT-2 Language Ear/Mouth strictly on WikiText-2 `train`
    (`include_test = False` — NEVER parses `wikitext-test.arrow`!).
    """
    cache_key = (int(min_count), int(dim_total), int(cc_steps), int(r_dom), float(kappa), int(atlas_seed))
    if cache_key in _FROZEN_EAR_MOUTH_CACHE:
        return _FROZEN_EAR_MOUTH_CACHE[cache_key]
    bundle = _d434_get_frozen_wt2_ear_mouth(
        min_count=int(min_count),
        dim_total=int(dim_total),
        cc_steps=int(cc_steps),
        r_dom=int(r_dom),
        kappa=float(kappa),
        atlas_seed=int(atlas_seed),
    )
    _FROZEN_EAR_MOUTH_CACHE[cache_key] = bundle
    return bundle


def _group_ptb_lines_to_docs(lines: list[list[str]], w2i: dict[str, int], unk_id: int, sents_per_doc: int) -> list[np.ndarray]:
    docs: list[np.ndarray] = []
    step = max(1, int(sents_per_doc))
    for i in range(0, len(lines), step):
        toks = [w2i.get(w, unk_id) for sent in lines[i : i + step] for w in sent]
        if len(toks) >= 2:
            docs.append(np.array(toks, dtype=np.int32))
    return docs


def _split_docs_20_contiguous(docs: list[np.ndarray]) -> list[list[np.ndarray]]:
    n_docs = len(docs)
    _require(n_docs >= 20, f"Need >= 20 PTB documents to form 20 contiguous chunks, got {n_docs}")
    return [docs[(i * n_docs) // 20 : ((i + 1) * n_docs) // 20] for i in range(20)]


def load_ptb_dataset(
    *,
    include_test: bool = False,
    sents_per_doc: int = 40,
) -> dict[str, Any]:
    """
    Load Mikolov Penn Treebank (`ptb.train.txt`, `ptb.valid.txt`, and ONLY when `include_test=True`,
    `ptb.test.txt`!) with strict SHA-256 verification and `test_parsed_at_load = False` enforcement.
    """
    cache_key = (bool(include_test), int(sents_per_doc))
    if cache_key in _PTB_DATASET_CACHE:
        return _PTB_DATASET_CACHE[cache_key]

    p_tr = PTB_CACHE_DIR / "ptb.train.txt"
    p_va = PTB_CACHE_DIR / "ptb.valid.txt"
    p_te = PTB_CACHE_DIR / "ptb.test.txt"
    sha_tr = file_sha256(p_tr)
    sha_va = file_sha256(p_va)
    sha_te = file_sha256(p_te)
    _require(sha_tr == EXPECTED_PTB_SHA256["ptb.train.txt"], "ptb.train.txt SHA-256 mismatch!")
    _require(sha_va == EXPECTED_PTB_SHA256["ptb.valid.txt"], "ptb.valid.txt SHA-256 mismatch!")
    _require(sha_te == EXPECTED_PTB_SHA256["ptb.test.txt"], "ptb.test.txt SHA-256 mismatch!")

    tr_lines = [ln.split() for ln in p_tr.read_text(encoding="utf-8").splitlines() if ln.strip()]
    va_lines = [ln.split() for ln in p_va.read_text(encoding="utf-8").splitlines() if ln.strip()]

    cnt = Counter(w for sent in tr_lines for w in sent)
    unk_tok = "<unk>"
    words_sorted = [w for w, _ in sorted(cnt.items(), key=lambda kv: (-kv[1], kv[0])) if w != unk_tok]
    vocab = words_sorted + [unk_tok]
    w2i = {w: idx for idx, w in enumerate(vocab)}
    V_in = len(words_sorted)
    unk_id = V_in
    V = len(vocab)

    tr_docs = _group_ptb_lines_to_docs(tr_lines, w2i, unk_id, sents_per_doc)
    va_docs = _group_ptb_lines_to_docs(va_lines, w2i, unk_id, sents_per_doc)
    val_chunks_20 = _split_docs_20_contiguous(va_docs)

    te_docs: list[np.ndarray] | None = None
    test_chunks_20: list[list[np.ndarray]] | None = None
    n_test_toks: int | None = None
    if include_test:
        te_lines = [ln.split() for ln in p_te.read_text(encoding="utf-8").splitlines() if ln.strip()]
        te_docs = _group_ptb_lines_to_docs(te_lines, w2i, unk_id, sents_per_doc)
        test_chunks_20 = _split_docs_20_contiguous(te_docs)
        n_test_toks = int(sum(len(a) for a in te_docs))

    out = {
        "vocab": vocab,
        "w2i": w2i,
        "vocab_size_total": int(V),
        "vocab_size_words": int(V_in),
        "unk_id": int(unk_id),
        "train_articles": tr_docs,
        "val_articles": va_docs,
        "val_chunks_20": val_chunks_20,
        "test_articles": te_docs,
        "test_chunks_20": test_chunks_20,
        "provenance": {
            "corpus": "Mikolov Penn Treebank (PTB)",
            "sequential_look_count": 1,
            "sents_per_doc": int(sents_per_doc),
            "test_parsed_at_load": bool(include_test),
            "vocab_size_total": int(V),
            "vocab_size_words": int(V_in),
            "n_train_tokens": int(sum(len(a) for a in tr_docs)),
            "n_val_tokens": int(sum(len(a) for a in va_docs)),
            "n_test_tokens": n_test_toks,
            "sha256": {
                "ptb.train.txt": sha_tr,
                "ptb.valid.txt": sha_va,
                "ptb.test.txt": sha_te,
            },
        },
    }
    _PTB_DATASET_CACHE[cache_key] = out
    return out


def get_frozen_ptb_ear_mouth(
    *,
    dim_total: int = 128,
    cc_steps: int = 35,
    r_dom: int = 10,
    kappa: float = 1.8,
    atlas_seed: int = 435000,
    sents_per_doc: int = 40,
) -> dict[str, Any]:
    """
    Build and freeze the removable Zero-NN Penn Treebank Ear/Mouth strictly on `ptb.train.txt`
    (`include_test = False` — NEVER parses `ptb.test.txt`!).
    """
    cache_key = (int(dim_total), int(cc_steps), int(r_dom), float(kappa), int(atlas_seed), int(sents_per_doc))
    if cache_key in _FROZEN_PTB_EAR_MOUTH_CACHE:
        return _FROZEN_PTB_EAR_MOUTH_CACHE[cache_key]

    t0 = time.perf_counter()
    ptb = load_ptb_dataset(include_test=False, sents_per_doc=int(sents_per_doc))
    V = int(ptb["vocab_size_total"])
    V_in = int(ptb["vocab_size_words"])
    tr_arts = ptb["train_articles"]

    mkn, uni_counts = build_modified_kn3_archive(tr_arts, V)

    u_all = np.concatenate([a[:-1] for a in tr_arts if len(a) >= 2]).astype(np.int64)
    v_all = np.concatenate([a[1:] for a in tr_arts if len(a) >= 2]).astype(np.int64)
    keys = u_all * V + v_all
    uk, cnts = np.unique(keys, return_counts=True)
    rows = (uk // V).astype(np.int64)
    cols = (uk % V).astype(np.int64)
    tot = float(len(u_all))
    rs = np.bincount(u_all, minlength=V).astype(np.float64)
    cs = np.bincount(v_all, minlength=V).astype(np.float64)
    pmi = np.log(np.maximum(cnts.astype(np.float64) * tot / np.maximum(rs[rows] * cs[cols], 1e-12), 1e-12))
    keep = pmi > 0.0
    rows_p, cols_p, vals_p = rows[keep], cols[keep], pmi[keep]

    t_cc0 = time.perf_counter()
    bath = solve_sparse_directed_coherence_capital_np(
        rows_p,
        cols_p,
        vals_p,
        vocab_size=V,
        dim=int(dim_total),
        p=0.5,
        steps=int(cc_steps),
        inner_steps=2,
        seed=int(atlas_seed),
        dtype=np.float32,
    )
    cc_build_s = time.perf_counter() - t_cc0
    _require(bool(bath.monotone_legal), "Frozen PTB Zero-NN Ear/Mouth Coherence Capital failed monotone_legal!")

    U_out = bath.U_out
    W_in = bath.W_in
    W_sem, sif_w = build_centered_semantic_atlas_np(W_in, uni_counts, sif_a=1e-3, center=True)
    log_uni = np.log((uni_counts.astype(np.float64) + 1.0) / float(uni_counts.sum() + V))
    log_uni.setflags(write=False)
    p_tok = uni_counts.astype(np.float64) / max(float(uni_counts.sum()), 1.0)
    p_tok.setflags(write=False)

    C_freq_u = (U_out.T * p_tok[None, :]) @ U_out
    U_dom_u, _ = build_two_subspace_dom_basis(C_freq_u, r_dom=int(r_dom))
    U_dom_u.setflags(write=False)
    pullback_u_cue = SymmetricMetricPullback(u_dom_blocks=(U_dom_u,), kappa=float(kappa))
    pb_ids = pullback_u_cue.verify_algebraic_identities()

    tr_ctx = build_causal_multiscale_context_stream(
        tr_arts, U_out, W_sem, sif_w,
        rho_long=0.88, gamma_prev1=0.55, gamma_long=0.45, lam_sem=0.96, collect_caches=False,
    )
    R_flat_val, r_flat_orth_err = fit_train_flat_local_gauge_ops(
        tr_ctx["c_ctx"], tr_ctx["w_cur"], tr_ctx["w_nxt"], W_in,
        k_ops=512, lam_glob=25.0, lam_val=2.0, min_count=40,
    )

    bundle = {
        "vocab": ptb["vocab"],
        "w2i": ptb["w2i"],
        "vocab_size_total": int(V),
        "vocab_size_words": int(V_in),
        "unk_id": int(ptb["unk_id"]),
        "mkn": mkn,
        "uni_counts": uni_counts,
        "p_tok": p_tok,
        "log_uni": log_uni,
        "sif_w": sif_w,
        "U_out": U_out,
        "W_in": W_in,
        "W_sem": W_sem,
        "pullback_u_cue": pullback_u_cue,
        "sym_mahal_meta": {
            "r_dom": int(r_dom),
            "kappa": float(kappa),
            "w_inv_sqrt_identity_err": float(f"{pb_ids['w_inv_sqrt_identity_err']:.3e}"),
        },
        "R_flat_val": R_flat_val,
        "r_flat_orth_err": float(r_flat_orth_err),
        "atlas_build_s": round(time.perf_counter() - t0, 3),
        "cc_build_s": round(cc_build_s, 3),
    }
    _FROZEN_PTB_EAR_MOUTH_CACHE[cache_key] = bundle
    return bundle


def load_exp_next_15_traces(*, include_test: bool = False) -> dict[str, Any]:
    """
    Load real frozen 3-company cross-model traces (`Qwen3-4B`, `Phi-4-mini`, `Gemma-3-4B`) from
    `exp_next_15`, verifying SHA-256 digests and enforcing strict train/test separation
    (`include_test = False` strips ALL `split == "test"` records so dev/lock NEVER sees test!).
    """
    key = bool(include_test)
    if key in _EXP_NEXT_15_CACHE:
        return _EXP_NEXT_15_CACHE[key]

    p_probs = EXP_NEXT_15_CACHE_DIR / "exp_next_15_problems.json"
    _require(
        file_sha256(p_probs) == EXPECTED_EXP_NEXT_15_SHA256["exp_next_15_problems.json"],
        "exp_next_15_problems.json SHA-256 mismatch!",
    )
    raw_probs: list[dict[str, Any]] = json.loads(p_probs.read_text(encoding="utf-8"))
    train_probs = [p for p in raw_probs if p.get("split") == "train"]
    test_probs = [p for p in raw_probs if p.get("split") == "test"] if include_test else []

    traces_train: dict[str, dict[int, dict[str, Any]]] = {}
    traces_test: dict[str, dict[int, dict[str, Any]]] = {}
    for donor in EXP_NEXT_15_DONORS:
        fname = f"exp_next_15_{donor}_traces.jsonl"
        fpath = EXP_NEXT_15_CACHE_DIR / fname
        _require(file_sha256(fpath) == EXPECTED_EXP_NEXT_15_SHA256[fname], f"{fname} SHA-256 mismatch!")
        d_tr: dict[int, dict[str, Any]] = {}
        d_te: dict[int, dict[str, Any]] = {}
        for ln in fpath.read_text(encoding="utf-8").splitlines():
            if not ln.strip():
                continue
            rec = json.loads(ln)
            sp = rec.get("split")
            pid = int(rec["problem_id"])
            if sp == "train":
                d_tr[pid] = rec
            elif sp == "test" and include_test:
                d_te[pid] = rec
        traces_train[donor] = d_tr
        traces_test[donor] = d_te

    # Build canonical domain state & operator tables strictly from `train` (covers all states/ops of the 3 finite groups!)
    domains = ("d1_s3_slots", "d2_aff_mod13", "d3_dihedral_d4")

    def _skey(st: Any) -> Any:
        return tuple(st) if isinstance(st, list) else st

    domain_meta: dict[str, dict[str, Any]] = {}
    for dom in domains:
        dp = [p for p in train_probs if p["domain"] == dom]
        states = sorted({_skey(s) for p in dp for s in p["gt_states"]}, key=lambda x: str(x))
        ops = sorted({str(op) for p in dp for op in p["ops"]})
        domain_meta[dom] = {
            "states": states,
            "state_to_idx": {s: i for i, s in enumerate(states)},
            "ops": ops,
            "op_to_idx": {o: i for i, o in enumerate(ops)},
        }

    out = {
        "donors": EXP_NEXT_15_DONORS,
        "domains": domains,
        "domain_meta": domain_meta,
        "train_problems": train_probs,
        "test_problems": test_probs,
        "traces_train": traces_train,
        "traces_test": traces_test,
        "provenance": {
            "test_parsed_at_load": bool(include_test),
            "n_train_problems": int(len(train_probs)),
            "n_test_problems": int(len(test_probs)),
            "donors": list(EXP_NEXT_15_DONORS),
        },
    }
    _EXP_NEXT_15_CACHE[key] = out
    return out


__all__ = [
    "EXPECTED_EXP_NEXT_15_SHA256",
    "EXPECTED_PTB_SHA256",
    "EXPECTED_V4_DATASET_SHA256",
    "EXPECTED_V4_MANIFOLDS_SHA256",
    "EXPECTED_WT2_SHA256",
    "EXP_NEXT_15_CACHE_DIR",
    "EXP_NEXT_15_DONORS",
    "EXTERNAL_READONLY_MODULES",
    "FROZEN_DATASET_FILES",
    "PLATONIC_ZERO_NN_DIR",
    "PTB_CACHE_DIR",
    "SymmetricMetricPullback",
    "WIKIDATA_CACHE_DIR",
    "WIKITEXT2_DIR",
    "_FROZEN_EAR_MOUTH_CACHE",
    "_FROZEN_PTB_EAR_MOUTH_CACHE",
    "_require",
    "build_causal_multiscale_context_stream",
    "build_two_subspace_dom_basis",
    "file_sha256",
    "fill_mkn3_batch",
    "get_frozen_ptb_ear_mouth",
    "get_frozen_wt2_ear_mouth",
    "load_exp_next_15_traces",
    "load_ptb_dataset",
    "load_wikitext2_fullvocab_dataset",
    "row_l2_normalize",
    "verify_all_frozen_dataset_digests",
]

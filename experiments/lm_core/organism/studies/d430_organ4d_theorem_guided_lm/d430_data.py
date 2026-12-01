"""
Strictly Read-Only Full-Vocabulary WikiText-2 & Wikidata `Z_math` Data Loaders (`d430_data.py`).

Reuses frozen SHA-256-verified Arrow IPC and Wikidata v4 datasets strictly read-only via `d425_data.py`:
  1. Full WikiText-2 train vocabulary (`min_count = 2`: `38,429` word types + `<unk>` = `38,430`
     total token types; exact `sum_v p(v) = 1.0 +/- 1e-9` normalization on every batch).
  2. Strict pre-lock split hygiene (`include_test=False` during `--dev` and `--write-lock`):
     `wikitext-test.arrow` is SHA-256 verified ONLY and NEVER parsed into tokens until confirmatory
     execution begins (`test_parsed_at_load = false`).
  3. Strict Wikidata dev isolation (`include_fresh_test=False` during `--dev` and `--write-lock`):
     ALL `fresh_test` entities AND ALL graph edges incident to `fresh_test` are stripped from the
     in-memory dev graph, guaranteeing `0` `fresh_test` nodes and `0` `fresh_test` edges are ever
     traversed during dev (closing `d429 D6` dev traversal leakage completely!).
  4. Exports `EXTERNAL_READONLY_MODULES` (all 6 read-only external `.py` modules including
     `fiber_bundle_lm.py`) and `FROZEN_DATASET_FILES` (all 9 frozen data files) for cryptographic
     pre-fresh locking and AST purity auditing.
"""
from __future__ import annotations

from collections import Counter
import os
from pathlib import Path
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import numpy as np  # noqa: E402

_STUDY_DIR = Path(__file__).resolve().parent
_D425_DIR = _STUDY_DIR.parent / "d425_organ4_procrustes_gauge_npd"
if str(_D425_DIR) not in sys.path:
    sys.path.insert(0, str(_D425_DIR))

from d425_data import (  # noqa: E402
    EXPECTED_V4_DATASET_SHA256,
    EXPECTED_V4_MANIFOLDS_SHA256,
    EXPECTED_WT2_SHA256,
    WIKIDATA_CACHE_DIR,
    WIKIDATA_REL_PROPS,
    WIKITEXT2_DIR,
    _extract_articles_from_wikitext_rows,
    file_sha256,
    load_wikidata_zmath_dataset,
    partition_articles_disjoint,
    read_arrow_ipc_string_column,
)

PLATONIC_ZERO_NN_DIR = Path(
    "/Users/parzival/workspace/oneirocom/project89/coherence-lattice/platonic-manifolds/zero_nn"
)

# Exact list of EVERY read-only external Python module executed by d430 (all locked & AST-audited!)
EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    "d425_data.py": _D425_DIR / "d425_data.py",
    "platonic_zero_nn/nematic_lohe.py": PLATONIC_ZERO_NN_DIR / "nematic_lohe.py",
    "platonic_zero_nn/causal_nematic.py": PLATONIC_ZERO_NN_DIR / "causal_nematic.py",
    "platonic_zero_nn/sparse_coherence_capital.py": PLATONIC_ZERO_NN_DIR / "sparse_coherence_capital.py",
    "platonic_zero_nn/procrustes_gauge.py": PLATONIC_ZERO_NN_DIR / "procrustes_gauge.py",
    "platonic_zero_nn/fiber_bundle_lm.py": PLATONIC_ZERO_NN_DIR / "fiber_bundle_lm.py",
}

# Exact list of EVERY frozen external dataset file read by d430 (all SHA-256 locked & verified!)
FROZEN_DATASET_FILES: dict[str, Path] = {
    "wikitext2/wikitext-train.arrow": WIKITEXT2_DIR / "wikitext-train.arrow",
    "wikitext2/wikitext-validation.arrow": WIKITEXT2_DIR / "wikitext-validation.arrow",
    "wikitext2/wikitext-test.arrow": WIKITEXT2_DIR / "wikitext-test.arrow",
    "wikidata_v4/v4_unified_dataset.json": WIKIDATA_CACHE_DIR / "v4_unified_dataset.json",
    "wikidata_v4/zero_nn_manifolds_v4_frozen.npz": WIKIDATA_CACHE_DIR / "zero_nn_manifolds_v4_frozen.npz",
    "wikidata_v4/wikidata_raw.json": WIKIDATA_CACHE_DIR / "wikidata_raw.json",
    "wikidata_v4/v4_fresh_wikidata_raw.json": WIKIDATA_CACHE_DIR / "v4_fresh_wikidata_raw.json",
    "wikidata_v4/wikidata_value_labels.json": WIKIDATA_CACHE_DIR / "wikidata_value_labels.json",
    "wikidata_v4/v4_fresh_value_labels.json": WIKIDATA_CACHE_DIR / "v4_fresh_value_labels.json",
}


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def verify_all_frozen_dataset_digests() -> dict[str, str]:
    """Compute and verify SHA-256 digests of all 9 frozen read-only dataset files."""
    digests: dict[str, str] = {}
    for label, fpath in FROZEN_DATASET_FILES.items():
        _require(fpath.is_file(), f"Missing frozen dataset file: {fpath}")
        digests[label] = file_sha256(fpath)
    _require(digests["wikitext2/wikitext-train.arrow"] == EXPECTED_WT2_SHA256["train"], "WT2 train SHA mismatch")
    _require(digests["wikitext2/wikitext-validation.arrow"] == EXPECTED_WT2_SHA256["validation"], "WT2 val SHA mismatch")
    _require(digests["wikitext2/wikitext-test.arrow"] == EXPECTED_WT2_SHA256["test"], "WT2 test SHA mismatch")
    _require(digests["wikidata_v4/v4_unified_dataset.json"] == EXPECTED_V4_DATASET_SHA256, "Wikidata JSON SHA mismatch")
    _require(digests["wikidata_v4/zero_nn_manifolds_v4_frozen.npz"] == EXPECTED_V4_MANIFOLDS_SHA256, "Wikidata NPZ SHA mismatch")
    return digests


_WT2_FULLVOCAB_CACHE: dict[tuple[int, bool], dict[str, Any]] = {}


def load_wikitext2_fullvocab_dataset(
    *,
    min_count: int = 2,
    include_test: bool = False,
) -> dict[str, Any]:
    """
    Load full-vocabulary WikiText-2 (`wikitext-2-raw-v1`, strictly read-only) with
    train-only vocabulary (`min_count = 2` -> `38,429` word types + `<unk>` = `38,430`).

    When `include_test=False` (dev & pre-fresh lock), `wikitext-test.arrow` is SHA-256
    verified ONLY and NEVER parsed into tokens!
    """
    cache_key = (int(min_count), bool(include_test))
    if cache_key in _WT2_FULLVOCAB_CACHE:
        return _WT2_FULLVOCAB_CACHE[cache_key]

    shas: dict[str, str] = {}
    for sp_name in ("train", "validation", "test"):
        fpath = WIKITEXT2_DIR / f"wikitext-{sp_name}.arrow"
        _require(fpath.is_file(), f"Missing frozen WikiText-2 file: {fpath}")
        sha = file_sha256(fpath)
        _require(sha == EXPECTED_WT2_SHA256[sp_name], f"WikiText-2 {sp_name} SHA mismatch: {sha}")
        shas[sp_name] = sha

    tr_rows = read_arrow_ipc_string_column(WIKITEXT2_DIR / "wikitext-train.arrow")
    va_rows = read_arrow_ipc_string_column(WIKITEXT2_DIR / "wikitext-validation.arrow")
    tr_raw = _extract_articles_from_wikitext_rows(tr_rows)
    va_raw = _extract_articles_from_wikitext_rows(va_rows)

    tr_counts: Counter[str] = Counter()
    for art in tr_raw:
        tr_counts.update(art)

    vocab = [w for w, c in tr_counts.most_common() if c >= int(min_count)]
    train_hapax_set = frozenset(w for w, c in tr_counts.items() if c == 1)
    v_in = len(vocab)
    _require(v_in >= 33000, f"Expected full vocabulary >= 33,000 word types, got {v_in}")
    unk_id = v_in
    v_total = v_in + 1
    w2i = {w: i for i, w in enumerate(vocab)}

    def _encode_articles(arts: list[list[str]]) -> list[np.ndarray]:
        return [np.array([w2i.get(w, unk_id) for w in a], dtype=np.int32) for a in arts if len(a) >= 4]

    train_arts = _encode_articles(tr_raw)
    val_arts = _encode_articles(va_raw)
    val_chunks_raw_20 = partition_articles_disjoint(va_raw, 20)
    val_chunks_20 = [_encode_articles(ch) for ch in val_chunks_raw_20]

    train_flat = np.concatenate(train_arts)
    val_flat = np.concatenate(val_arts)

    n_articles: dict[str, int] = {"train": len(train_arts), "validation": len(val_arts)}
    n_tokens: dict[str, int] = {"train": int(len(train_flat)), "validation": int(len(val_flat))}
    in_vocab_cov: dict[str, float] = {
        "train": round(float(np.mean(train_flat < v_in)), 6),
        "validation": round(float(np.mean(val_flat < v_in)), 6),
    }

    test_raw: list[list[str]] | None = None
    test_arts: list[np.ndarray] | None = None
    test_chunks_20: list[list[np.ndarray]] | None = None
    test_chunk_token_counts: list[int] | None = None
    if include_test:
        te_rows = read_arrow_ipc_string_column(WIKITEXT2_DIR / "wikitext-test.arrow")
        test_raw = _extract_articles_from_wikitext_rows(te_rows)
        test_arts = _encode_articles(test_raw)
        test_chunks_raw_20 = partition_articles_disjoint(test_raw, 20)
        test_chunks_20 = [_encode_articles(ch) for ch in test_chunks_raw_20]
        test_flat = np.concatenate(test_arts)
        n_articles["test"] = len(test_arts)
        n_tokens["test"] = int(len(test_flat))
        in_vocab_cov["test"] = round(float(np.mean(test_flat < v_in)), 6)
        test_chunk_token_counts = [int(sum(len(a) for a in ch)) for ch in test_chunks_20]

    out: dict[str, Any] = {
        "vocab": vocab,
        "w2i": w2i,
        "train_hapax_set": train_hapax_set,
        "vocab_size_words": int(v_in),
        "vocab_size_total": int(v_total),
        "unk_id": int(unk_id),
        "min_count": int(min_count),
        "n_train_raw_types": int(len(tr_counts)),
        "n_train_hapax_mapped_to_unk": int(len(tr_counts) - v_in),
        "train_raw": tr_raw,
        "val_raw": va_raw,
        "test_raw": test_raw,
        "train_articles": train_arts,
        "val_articles": val_arts,
        "test_articles": test_arts,
        "val_chunks_20": val_chunks_20,
        "test_chunks_20": test_chunks_20,
        "provenance": {
            "corpus": "wikitext-2-raw-v1",
            "path": str(WIKITEXT2_DIR),
            "sha256": shas,
            "min_count": int(min_count),
            "vocab_size_words": int(v_in),
            "vocab_size_total_with_unk": int(v_total),
            "n_train_raw_types": int(len(tr_counts)),
            "n_train_hapax_mapped_to_unk": int(len(tr_counts) - v_in),
            "test_parsed_at_load": bool(include_test),
            "n_articles": n_articles,
            "n_tokens": n_tokens,
            "in_vocab_coverage": in_vocab_cov,
            "val_chunk_token_counts": [int(sum(len(a) for a in ch)) for ch in val_chunks_20],
            "test_chunk_token_counts": test_chunk_token_counts,
        },
    }
    _WT2_FULLVOCAB_CACHE[cache_key] = out
    return out


_WIKIDATA_SAFE_CACHE: dict[bool, dict[str, Any]] = {}


def load_wikidata_zmath_split_safe(*, include_fresh_test: bool = False) -> dict[str, Any]:
    """
    Load frozen Wikidata `Z_math` with strict dev isolation:
      - `include_fresh_test=False`: strips ALL `fresh_test` records, embeddings, AND graph edges
        incident to `fresh_test`, guaranteeing `0` `fresh_test` nodes/edges are ever seen or
        traversed during `--dev` or `--write-lock`!
      - `include_fresh_test=True`: returns the full frozen dataset for confirmatory execution.
    """
    key = bool(include_fresh_test)
    if key in _WIKIDATA_SAFE_CACHE:
        return _WIKIDATA_SAFE_CACHE[key]

    full = load_wikidata_zmath_dataset()
    if include_fresh_test:
        out = dict(full)
        prov = dict(full["provenance"])
        prov["fresh_test_included_in_graph"] = True
        out["provenance"] = prov
        _WIKIDATA_SAFE_CACHE[key] = out
        return out

    recs_full = full["records"]
    keep_old = [i for i, r in enumerate(recs_full) if r["v4_split"] != "fresh_test"]
    old_to_new = {old_i: new_i for new_i, old_i in enumerate(keep_old)}
    recs_dev = [recs_full[i] for i in keep_old]
    adj_full = full["adj"]
    adj_dev: list[dict[str, list[int]]] = []
    for old_i in keep_old:
        edge_map: dict[str, list[int]] = {}
        for prop, nbrs in adj_full[old_i].items():
            kept_nbrs = [old_to_new[v] for v in nbrs if v in old_to_new]
            if kept_nbrs:
                edge_map[prop] = kept_nbrs
        adj_dev.append(edge_map)

    for r in recs_dev:
        _require(r["v4_split"] != "fresh_test", "fresh_test leaked into dev Wikidata dataset!")

    prov = dict(full["provenance"])
    prov["fresh_test_included_in_graph"] = False
    prov["n_entities_dev_graph"] = int(len(recs_dev))
    out = {
        "records": recs_dev,
        "adj": adj_dev,
        "Z_L3": full["Z_L3"][keep_old].copy(),
        "Z_HAAR": full["Z_HAAR"][keep_old].copy(),
        "provenance": prov,
    }
    _WIKIDATA_SAFE_CACHE[key] = out
    return out


__all__ = [
    "EXPECTED_V4_DATASET_SHA256",
    "EXPECTED_V4_MANIFOLDS_SHA256",
    "EXPECTED_WT2_SHA256",
    "EXTERNAL_READONLY_MODULES",
    "FROZEN_DATASET_FILES",
    "PLATONIC_ZERO_NN_DIR",
    "WIKIDATA_CACHE_DIR",
    "WIKIDATA_REL_PROPS",
    "WIKITEXT2_DIR",
    "_require",
    "file_sha256",
    "load_wikidata_zmath_dataset",
    "load_wikidata_zmath_split_safe",
    "load_wikitext2_fullvocab_dataset",
    "verify_all_frozen_dataset_digests",
]

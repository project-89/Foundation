"""
Read-only real Wikidata + Z_math data loader and zero-leakage entity splitter
for Stage 3B side experiment `d417_zmath_working_context_curiosity`.

Pure Python + NumPy only. Zero ML libraries. Zero bare `assert` statements.
Reads strictly READ-ONLY from the frozen Coherence Lattice v4 cache.
"""
from __future__ import annotations

import hashlib
import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

import numpy as np

CACHE_DIR = Path(
    "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/"
    "coherence_lattice/experiments/zero_nn_platonic_plm/cache"
)

EXPECTED_V4_DATASET_SHA256 = "409ad1223c8b87cb2b2fc7be76f15f8ad1d74f48f9d7ed1a3c038eebcf43da9e"
EXPECTED_V4_MANIFOLDS_SHA256 = "ee0a543f4fea76aeec8d16d0573b1a68790dddb79d41ea12e0e24a0e19eb8030"

# Exact Bridge v2 E3 non-country 10-probe pool (strictly excludes P27, P17, P495)
BRIDGE_V2_PROBE_PROPS: tuple[str, ...] = (
    "P31", "P106", "P1412", "P131", "P19", "P735", "P69", "P166", "P21", "P103"
)
# Language-excluded 8-probe diagnostic pool (excludes P1412, P103 in addition to country props)
NO_LANG_PROBE_PROPS: tuple[str, ...] = (
    "P31", "P106", "P131", "P19", "P735", "P69", "P166", "P21"
)
# Top-4 Wikidata languages for ZM3 balanced 2-hop selective revaluation
ZM3_TOP4_LANGS: tuple[str, ...] = ("Q150", "Q1860", "Q1412", "Q7737")


def _require(cond: bool, msg: str) -> None:
    """Explicit runtime invariant check immune to `python3 -O`."""
    if not cond:
        raise ValueError(msg)


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def l2_norm_rows(x: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    return x / np.maximum(np.linalg.norm(x, axis=-1, keepdims=True), eps)


def load_wikidata_zmath_dataset() -> dict[str, Any]:
    """
    Load real Wikidata entities and frozen Z_math (`Z_L3_fc_lohe_g10`) +
    matched Haar orthogonal null (`Z_NULL_haar_random`) strictly READ-ONLY.
    Deduplicates by unique Wikidata QID so no entity can ever span train & test.
    """
    ds_path = CACHE_DIR / "v4_unified_dataset.json"
    npz_path = CACHE_DIR / "zero_nn_manifolds_v4_frozen.npz"
    wd1_path = CACHE_DIR / "wikidata_raw.json"
    wd2_path = CACHE_DIR / "v4_fresh_wikidata_raw.json"
    vl1_path = CACHE_DIR / "wikidata_value_labels.json"
    vl2_path = CACHE_DIR / "v4_fresh_value_labels.json"

    for p in (ds_path, npz_path, wd1_path, wd2_path, vl1_path, vl2_path):
        _require(p.is_file(), f"Missing frozen read-only cache file: {p}")

    ds_sha = file_sha256(ds_path)
    npz_sha = file_sha256(npz_path)
    _require(ds_sha == EXPECTED_V4_DATASET_SHA256, f"Dataset SHA mismatch: {ds_sha}")
    _require(npz_sha == EXPECTED_V4_MANIFOLDS_SHA256, f"Manifolds NPZ SHA mismatch: {npz_sha}")

    with open(ds_path, "r", encoding="utf-8") as fh:
        items = json.load(fh)["items"]
    with open(wd1_path, "r", encoding="utf-8") as fh:
        wd1 = json.load(fh)
    with open(wd2_path, "r", encoding="utf-8") as fh:
        wd2 = json.load(fh)
    wd_all = {**wd1, **wd2}
    with open(vl1_path, "r", encoding="utf-8") as fh:
        vl1 = json.load(fh)
    with open(vl2_path, "r", encoding="utf-8") as fh:
        vl2 = json.load(fh)
    vlab = {**vl1, **vl2}

    with np.load(npz_path, allow_pickle=False) as npz:
        Z_L3 = np.array(npz["Z_L3_fc_lohe_g10"], dtype=np.float64, copy=True)
        Z_HAAR = np.array(npz["Z_NULL_haar_random"], dtype=np.float64, copy=True)

    _require(Z_L3.shape == (len(items), 256), f"Unexpected Z_L3 shape: {Z_L3.shape}")
    _require(Z_HAAR.shape == (len(items), 256), f"Unexpected Z_HAAR shape: {Z_HAAR.shape}")
    _require(bool(np.all(np.isfinite(Z_L3))) and bool(np.all(np.isfinite(Z_HAAR))), "Non-finite Z_math entries")

    lbl_to_qid = {v.get("label"): q for q, v in wd_all.items() if v.get("label")}
    records: list[dict[str, Any]] = []
    seen_qids: set[str] = set()
    for i, it in enumerate(items):
        q = it.get("qid") or lbl_to_qid.get(it["subject"])
        if not q or q not in wd_all or q in seen_qids:
            continue
        seen_qids.add(q)
        cl = wd_all[q].get("claims", {})
        country = None
        for p in ("P27", "P17"):
            vs = [v for v in cl.get(p, []) if isinstance(v, str) and v.startswith("Q")]
            if vs:
                country = vs[0]
                break
        lang = None
        for p in ("P1412", "P103", "P37"):
            vs = [v for v in cl.get(p, []) if isinstance(v, str) and v.startswith("Q")]
            if vs:
                lang = vs[0]
                break
        records.append({
            "orig_idx": int(i),
            "qid": str(q),
            "subject": str(it["subject"]),
            "v4_split": str(it["split"]),
            "country": country,
            "lang": lang,
            "claims": cl,
        })

    # Pre-identify canonical class lists from full dataset labels (class vocabulary only; zero Z values used!)
    c_all = Counter(r["country"] for r in records if r["country"] is not None)
    top8_countries = [c for c, _ in c_all.most_common(8)]

    l4_set = set(ZM3_TOP4_LANGS)
    c_twohop = Counter(r["country"] for r in records if r["country"] is not None and r["lang"] in l4_set)
    zm3_top8_countries = [c for c, _ in c_twohop.most_common(8)]

    split_counts = dict(Counter(r["v4_split"] for r in records))
    return {
        "records": records,
        "Z_L3": Z_L3,
        "Z_HAAR": Z_HAAR,
        "vlab": vlab,
        "top8_countries": top8_countries,
        "zm3_top8_countries": zm3_top8_countries,
        "zm3_top4_langs": list(ZM3_TOP4_LANGS),
        "provenance": {
            "v4_dataset_sha256": ds_sha,
            "v4_manifolds_npz_sha256": npz_sha,
            "wikidata_raw_sha256": file_sha256(wd1_path),
            "v4_fresh_wikidata_raw_sha256": file_sha256(wd2_path),
            "n_unique_wikidata_entities": len(records),
            "v4_split_counts": split_counts,
            "top8_countries": [(c, vlab.get(c, c), int(c_all[c])) for c in top8_countries],
            "zm3_top8_countries": [(c, vlab.get(c, c), int(c_twohop[c])) for c in zm3_top8_countries],
            "zm3_top4_langs": [(l, vlab.get(l, l)) for l in ZM3_TOP4_LANGS],
        },
    }


def make_stratified_split(
    records: list[dict[str, Any]],
    seed: int,
    label_key: str,
    valid_labels: set[str],
    extra_filter: tuple[str, set[str]] | None = None,
    test_frac: float = 0.50,
) -> tuple[list[int], list[int]]:
    """
    Zero-leakage entity split respecting Z_L3 manifold construction:
      - ALL v4_split == 'train' entities stay strictly in `train` (NEVER evaluated as test!).
      - Out-of-sample entities (`val`, `test`, `fresh_test`) matching valid_labels (and optional
        extra_filter) are stratified-split `50/50` by `label_key` into `(tr_oos, te_oos)`.
    """
    rng = np.random.default_rng(int(seed))
    tr_base: list[int] = []
    oos_by_lbl: dict[str, list[int]] = defaultdict(list)
    for idx, r in enumerate(records):
        lbl = r[label_key]
        if lbl not in valid_labels:
            continue
        if extra_filter is not None and r[extra_filter[0]] not in extra_filter[1]:
            continue
        if r["v4_split"] == "train":
            tr_base.append(idx)
        else:
            oos_by_lbl[lbl].append(idx)

    tr_oos: list[int] = []
    te_oos: list[int] = []
    for lbl in sorted(oos_by_lbl.keys()):
        arr = np.array(oos_by_lbl[lbl], dtype=np.int64)
        rng.shuffle(arr)
        n_te = max(1, int(round(len(arr) * test_frac)))
        te_oos.extend(arr[:n_te].tolist())
        tr_oos.extend(arr[n_te:].tolist())

    tr_all = sorted(tr_base + tr_oos)
    te_all = sorted(te_oos)
    _require(set(tr_all).isdisjoint(set(te_all)), "Fatal leakage: train and test entity sets overlap!")
    for idx in te_all:
        _require(records[idx]["v4_split"] != "train", "Fatal leakage: v4_train entity entered test set!")
    return tr_all, te_all


def make_canonical_fixed_split(
    records: list[dict[str, Any]],
    label_key: str,
    valid_labels: set[str],
    extra_filter: tuple[str, set[str]] | None = None,
) -> tuple[list[int], list[int]]:
    """
    Single fixed non-overlapping canonical split:
      - train = v4_split in ('train', 'val', 'test')
      - test  = v4_split == 'fresh_test' (100% unseen fresh Wikidata cohort!)
    Used alongside the 20-seed repeated splits for zero-overlap entity-level McNemar/bootstrap audits.
    """
    tr_all: list[int] = []
    te_all: list[int] = []
    for idx, r in enumerate(records):
        if r[label_key] not in valid_labels:
            continue
        if extra_filter is not None and r[extra_filter[0]] not in extra_filter[1]:
            continue
        if r["v4_split"] == "fresh_test":
            te_all.append(idx)
        else:
            tr_all.append(idx)
    _require(set(tr_all).isdisjoint(set(te_all)), "Canonical split overlap!")
    return sorted(tr_all), sorted(te_all)


def fit_train_pca_ols(
    Z_full: np.ndarray,
    records: list[dict[str, Any]],
    tr_idx: list[int],
    te_idx: list[int],
    labels: list[str],
    label_key: str,
    dim: int = 32,
    ridge: float = 0.10,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Analytical subspace projection strictly fit on TRAIN entities:
      1. Center + top-`dim` SVD basis on `Z_full[train]` ONLY.
      2. L2-normalize projected unit vectors for train and test.
      3. Closed-form analytical ridge OLS `W_ols = (X_tr^T X_tr + ridge I)^{-1} X_tr^T Y_tr`.
    Returns `(X_tr, X_te, W_ols)`.
    """
    lbl2i = {c: k for k, c in enumerate(labels)}
    K = len(labels)
    orig_tr = np.array([records[i]["orig_idx"] for i in tr_idx], dtype=np.int64)
    orig_te = np.array([records[i]["orig_idx"] for i in te_idx], dtype=np.int64)
    Z_tr_raw = Z_full[orig_tr]
    mu = Z_tr_raw.mean(axis=0, keepdims=True)
    _, _, Vt = np.linalg.svd(Z_tr_raw - mu, full_matrices=False)
    P = Vt[:dim]
    X_tr = l2_norm_rows((Z_tr_raw - mu) @ P.T)
    X_te = l2_norm_rows((Z_full[orig_te] - mu) @ P.T)

    y_tr = np.array([lbl2i[records[i][label_key]] for i in tr_idx], dtype=np.int64)
    Y_oh = np.zeros((len(tr_idx), K), dtype=np.float64)
    Y_oh[np.arange(len(tr_idx)), y_tr] = 1.0
    W_ols = np.linalg.solve(X_tr.T @ X_tr + ridge * np.eye(dim), X_tr.T @ Y_oh)
    return X_tr, X_te, W_ols

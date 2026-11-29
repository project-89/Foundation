"""
Strictly Read-Only Real Data Loaders (`d425_data.py`) for Organ 4 Study (`d425`).

Loads two frozen, cryptographically verified local real-world datasets using
pure Python + NumPy ONLY (zero ML libraries, zero pyarrow/datasets/torch,
zero pickle, zero bare `assert`s):
  1. Real WikiText-2 (`wikitext-2-raw-v1`: train, validation, test Apache Arrow IPC files)
     via a self-contained pure-Python Apache Arrow FlatBuffer stream reader.
  2. Real Wikidata `Z_math` (`Z_L3_fc_lohe_g10` and `Z_NULL_haar_random`, 3,106 unique QIDs)
     strictly read-only from the frozen Coherence Lattice v4 cache (matching `d417_data.py`).
"""
from __future__ import annotations

from collections import Counter, defaultdict
import hashlib
import json
import os
from pathlib import Path
import re
import struct
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import numpy as np  # noqa: E402

# ---------------------------------------------------------------------------
# Frozen Read-Only Dataset Paths & Cryptographic SHA-256 Digests
# ---------------------------------------------------------------------------
WIKITEXT2_DIR = Path(
    "/Users/parzival/.cache/huggingface/datasets/wikitext/wikitext-2-raw-v1/"
    "0.0.0/b08601e04326c79dfdd32d625aee71d232d685c3"
)

EXPECTED_WT2_SHA256: dict[str, str] = {
    "train": "57947bc7b58df4b19662c0609cc30651bc84328dab5fd588860b752072911789",
    "validation": "8e136ab7130c5fca602eb406ce2557967a974d901b53c4f2992f87b873e0fe5b",
    "test": "2b8a3efac7b468cbe6432edba5f55c21e435d93873acc6727431f08d5ed328ea",
}

WIKIDATA_CACHE_DIR = Path(
    "/Users/parzival/workspace/oneirocom/project89/wayfaring/06_intelligence/"
    "coherence_lattice/experiments/zero_nn_platonic_plm/cache"
)

EXPECTED_V4_DATASET_SHA256 = "409ad1223c8b87cb2b2fc7be76f15f8ad1d74f48f9d7ed1a3c038eebcf43da9e"
EXPECTED_V4_MANIFOLDS_SHA256 = "ee0a543f4fea76aeec8d16d0573b1a68790dddb79d41ea12e0e24a0e19eb8030"

TOK_PATTERN = re.compile(r"[A-Za-z]+(?:'[A-Za-z]+)?|[0-9]+|[.,;:!?()]")


def _require(cond: bool, msg: str) -> None:
    """Explicit runtime invariant check immune to `python3 -O`."""
    if not cond:
        raise ValueError(msg)


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_arrow_ipc_string_column(path: Path) -> list[str]:
    """
    Pure-Python zero-dependency reader for a single-column UTF-8 string
    Apache Arrow IPC stream file (e.g., HuggingFace cached `wikitext-*.arrow`).
    """
    _require(path.is_file(), f"Missing Arrow IPC file: {path}")
    data = path.read_bytes()
    pos = 0
    n = len(data)
    strings: list[str] = []

    while pos + 8 <= n:
        cont = struct.unpack_from("<I", data, pos)[0]
        if cont == 0xFFFFFFFF:
            meta_len = struct.unpack_from("<i", data, pos + 4)[0]
            pos += 8
        else:
            meta_len = struct.unpack_from("<i", data, pos)[0]
            pos += 4
        if meta_len == 0:
            break
        _require(meta_len > 0 and pos + meta_len <= n, f"Malformed Arrow metadata length {meta_len} at {pos}")
        fb = data[pos : pos + meta_len]
        pos += meta_len

        root_off = struct.unpack_from("<I", fb, 0)[0]
        vt_rel = struct.unpack_from("<i", fb, root_off)[0]
        vt_pos = root_off - vt_rel
        vt_len = struct.unpack_from("<H", fb, vt_pos)[0]

        def _msg_field(idx: int) -> int:
            off_in_vt = 4 + 2 * idx
            if off_in_vt >= vt_len:
                return 0
            fo = struct.unpack_from("<H", fb, vt_pos + off_in_vt)[0]
            return root_off + fo if fo else 0

        ht_off = _msg_field(1)
        header_type = fb[ht_off] if ht_off else 0
        bl_off = _msg_field(3)
        body_len = struct.unpack_from("<q", fb, bl_off)[0] if bl_off else 0
        _require(body_len >= 0 and pos + body_len <= n, f"Malformed Arrow body length {body_len} at {pos}")

        if header_type == 3:  # RecordBatch
            h_off = _msg_field(2)
            _require(h_off > 0, "RecordBatch missing header table")
            rb_root = h_off + struct.unpack_from("<I", fb, h_off)[0]
            rb_vt_rel = struct.unpack_from("<i", fb, rb_root)[0]
            rb_vt = rb_root - rb_vt_rel
            rb_vt_len = struct.unpack_from("<H", fb, rb_vt)[0]

            def _rb_field(idx: int) -> int:
                off_in_vt = 4 + 2 * idx
                if off_in_vt >= rb_vt_len:
                    return 0
                fo = struct.unpack_from("<H", fb, rb_vt + off_in_vt)[0]
                return rb_root + fo if fo else 0

            len_off = _rb_field(0)
            nrows = struct.unpack_from("<q", fb, len_off)[0] if len_off else 0
            buf_off = _rb_field(2)
            _require(buf_off > 0, "RecordBatch missing buffers vector")
            vec_pos = buf_off + struct.unpack_from("<I", fb, buf_off)[0]
            nbufs = struct.unpack_from("<I", fb, vec_pos)[0]
            _require(nbufs >= 3, f"Expected >= 3 buffers for UTF-8 string column, got {nbufs}")
            bufs = [struct.unpack_from("<qq", fb, vec_pos + 4 + 16 * bi) for bi in range(nbufs)]

            off_bo, off_bl = bufs[1]
            dat_bo, dat_bl = bufs[2]
            _require(off_bl >= 4 * (nrows + 1), f"Offset buffer too small: {off_bl} vs {4 * (nrows + 1)}")
            body = data[pos : pos + body_len]
            offs = struct.unpack_from(f"<{nrows + 1}i", body, off_bo)
            raw = body[dat_bo : dat_bo + dat_bl]
            for i in range(nrows):
                strings.append(raw[offs[i] : offs[i + 1]].decode("utf-8"))

        pos += body_len

    return strings


def _extract_articles_from_wikitext_rows(rows: list[str]) -> list[list[str]]:
    """
    Group WikiText-2 rows into top-level article token streams (splitting at
    level-1 headings `= Title =` so chunks never split mid-article).
    Heading lines themselves are excluded from language-modeling token streams.
    """
    articles: list[list[str]] = []
    cur: list[str] = []
    for row in rows:
        s = row.strip()
        if not s:
            continue
        if s.startswith("=") and s.endswith("="):
            # Top-level article header has single `=` (not `= =`)
            is_top_heading = not (s.startswith("= =") or s.startswith("=="))
            if is_top_heading and cur:
                articles.append(cur)
                cur = []
            continue
        toks = [t.lower() for t in TOK_PATTERN.findall(s)]
        if toks:
            cur.extend(toks)
    if cur:
        articles.append(cur)
    return articles


def partition_articles_disjoint(articles: list[list[str]], n_chunks: int) -> list[list[list[str]]]:
    """
    Deterministically partition ordered articles into `n_chunks` strictly
    article-disjoint contiguous chunks with balanced token counts.
    """
    _require(n_chunks >= 1 and len(articles) >= n_chunks, f"Cannot partition {len(articles)} articles into {n_chunks}")
    lens = [len(a) for a in articles]
    total = sum(lens)
    chunks: list[list[list[str]]] = []
    start = 0
    rem_tokens = total
    for c in range(n_chunks):
        rem_chunks = n_chunks - c
        if rem_chunks == 1:
            chunks.append(articles[start:])
            break
        target = rem_tokens / float(rem_chunks)
        acc = 0
        end = start
        max_end = len(articles) - (rem_chunks - 1)
        while end < max_end:
            if acc > 0 and abs((acc + lens[end]) - target) > abs(acc - target):
                break
            acc += lens[end]
            end += 1
        if end == start:
            acc += lens[end]
            end += 1
        chunks.append(articles[start:end])
        rem_tokens -= acc
        start = end
    _require(sum(len(ch) for ch in chunks) == len(articles), "Article partition count mismatch")
    return chunks


_WIKITEXT2_CACHE: dict[int, dict[str, Any]] = {}


def load_wikitext2_dataset(vocab_size: int = 2000) -> dict[str, Any]:
    """
    Load strictly read-only frozen `wikitext-2-raw-v1` (train, validation, test),
    verify exact SHA-256 digests, build closed train-only vocabulary of top
    `vocab_size` word types (+ `<unk>` at index `vocab_size`), and return
    encoded article streams + provenance.
    """
    if vocab_size in _WIKITEXT2_CACHE:
        return _WIKITEXT2_CACHE[vocab_size]

    shas: dict[str, str] = {}
    raw_articles: dict[str, list[list[str]]] = {}
    split_row_counts: dict[str, int] = {}
    for sp_name in ("train", "validation", "test"):
        fpath = WIKITEXT2_DIR / f"wikitext-{sp_name}.arrow"
        _require(fpath.is_file(), f"Missing frozen WikiText-2 file: {fpath}")
        sha = file_sha256(fpath)
        _require(
            sha == EXPECTED_WT2_SHA256[sp_name],
            f"WikiText-2 {sp_name} SHA-256 mismatch: got {sha}, expected {EXPECTED_WT2_SHA256[sp_name]}",
        )
        shas[sp_name] = sha
        rows = read_arrow_ipc_string_column(fpath)
        split_row_counts[sp_name] = len(rows)
        raw_articles[sp_name] = _extract_articles_from_wikitext_rows(rows)

    # Strictly train-only vocabulary!
    tr_counts: Counter[str] = Counter()
    for art in raw_articles["train"]:
        tr_counts.update(art)

    vocab = [w for w, _ in tr_counts.most_common(vocab_size)]
    _require(len(vocab) == vocab_size, f"Expected {vocab_size} vocab types, got {len(vocab)}")
    w2i = {w: i for i, w in enumerate(vocab)}
    unk_id = vocab_size

    def _encode_articles(arts: list[list[str]]) -> list[np.ndarray]:
        return [np.array([w2i.get(w, unk_id) for w in a], dtype=np.int32) for a in arts if len(a) >= 4]

    train_arts = _encode_articles(raw_articles["train"])
    val_arts = _encode_articles(raw_articles["validation"])
    test_arts = _encode_articles(raw_articles["test"])

    train_flat = np.concatenate(train_arts)
    val_flat = np.concatenate(val_arts)
    test_flat = np.concatenate(test_arts)

    val_chunks_raw = partition_articles_disjoint(raw_articles["validation"], 4)
    test_chunks_raw = partition_articles_disjoint(raw_articles["test"], 20)
    val_chunks = [_encode_articles(ch) for ch in val_chunks_raw]
    test_chunks = [_encode_articles(ch) for ch in test_chunks_raw]

    out = {
        "vocab": vocab,
        "w2i": w2i,
        "vocab_size": int(vocab_size),
        "unk_id": int(unk_id),
        "train_articles": train_arts,
        "val_articles": val_arts,
        "test_articles": test_arts,
        "train_flat": train_flat,
        "val_flat": val_flat,
        "test_flat": test_flat,
        "val_chunks_4": val_chunks,
        "test_chunks_20": test_chunks,
        "provenance": {
            "corpus": "wikitext-2-raw-v1",
            "path": str(WIKITEXT2_DIR),
            "sha256": shas,
            "arrow_rows": split_row_counts,
            "n_articles": {
                "train": len(train_arts),
                "validation": len(val_arts),
                "test": len(test_arts),
            },
            "n_tokens": {
                "train": int(len(train_flat)),
                "validation": int(len(val_flat)),
                "test": int(len(test_flat)),
            },
            "in_vocab_coverage": {
                "train": round(float(np.mean(train_flat < vocab_size)), 6),
                "validation": round(float(np.mean(val_flat < vocab_size)), 6),
                "test": round(float(np.mean(test_flat < vocab_size)), 6),
            },
            "vocab_size_in_vocab": int(vocab_size),
            "test_chunk_token_counts": [int(sum(len(a) for a in ch)) for ch in test_chunks],
        },
    }
    _WIKITEXT2_CACHE[vocab_size] = out
    return out


# ---------------------------------------------------------------------------
# Frozen Read-Only Wikidata Z_math Loader (Exact Provenance Parity with d417)
# ---------------------------------------------------------------------------
_WIKIDATA_CACHE: dict[str, Any] | None = None

WIKIDATA_REL_PROPS: tuple[str, ...] = (
    "P27", "P17", "P495", "P47", "P463", "P150", "P530", "P131", "P112"
)


def load_wikidata_zmath_dataset() -> dict[str, Any]:
    """
    Load real Wikidata entities and frozen Z_math (`Z_L3_fc_lohe_g10`) +
    matched Haar orthogonal null (`Z_NULL_haar_random`) strictly READ-ONLY.
    Deduplicates by unique Wikidata QID so no entity can ever span calibration & test.
    """
    global _WIKIDATA_CACHE
    if _WIKIDATA_CACHE is not None:
        return _WIKIDATA_CACHE

    ds_path = WIKIDATA_CACHE_DIR / "v4_unified_dataset.json"
    npz_path = WIKIDATA_CACHE_DIR / "zero_nn_manifolds_v4_frozen.npz"
    wd1_path = WIKIDATA_CACHE_DIR / "wikidata_raw.json"
    wd2_path = WIKIDATA_CACHE_DIR / "v4_fresh_wikidata_raw.json"
    vl1_path = WIKIDATA_CACHE_DIR / "wikidata_value_labels.json"
    vl2_path = WIKIDATA_CACHE_DIR / "v4_fresh_value_labels.json"

    for p in (ds_path, npz_path, wd1_path, wd2_path, vl1_path, vl2_path):
        _require(p.is_file(), f"Missing frozen read-only Wikidata file: {p}")

    ds_sha = file_sha256(ds_path)
    npz_sha = file_sha256(npz_path)
    _require(ds_sha == EXPECTED_V4_DATASET_SHA256, f"Wikidata dataset SHA mismatch: {ds_sha}")
    _require(npz_sha == EXPECTED_V4_MANIFOLDS_SHA256, f"Wikidata manifolds NPZ SHA mismatch: {npz_sha}")

    with ds_path.open("r", encoding="utf-8") as fh:
        items = json.load(fh)["items"]
    with wd1_path.open("r", encoding="utf-8") as fh:
        wd1 = json.load(fh)
    with wd2_path.open("r", encoding="utf-8") as fh:
        wd2 = json.load(fh)
    wd_all = {**wd1, **wd2}
    with vl1_path.open("r", encoding="utf-8") as fh:
        vl1 = json.load(fh)
    with vl2_path.open("r", encoding="utf-8") as fh:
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
        records.append({
            "orig_idx": int(i),
            "qid": str(q),
            "subject": str(it["subject"]),
            "v4_split": str(it["split"]),
            "claims": cl,
        })

    by_qid = {r["qid"]: idx for idx, r in enumerate(records)}
    adj: dict[int, dict[str, list[int]]] = defaultdict(lambda: defaultdict(list))
    rel_edge_counts: Counter[str] = Counter()
    for idx, r in enumerate(records):
        for p in WIKIDATA_REL_PROPS:
            seen_targets: set[int] = set()
            for v in r["claims"].get(p, []):
                if isinstance(v, str) and v in by_qid and v != r["qid"]:
                    j = by_qid[v]
                    if j not in seen_targets:
                        seen_targets.add(j)
                        adj[idx][p].append(j)
                        rel_edge_counts[p] += 1

    orig_indices = np.array([r["orig_idx"] for r in records], dtype=np.int64)
    Z_L3_dedup = Z_L3[orig_indices].copy()
    Z_HAAR_dedup = Z_HAAR[orig_indices].copy()

    split_counts = dict(Counter(r["v4_split"] for r in records))
    out = {
        "records": records,
        "by_qid": by_qid,
        "adj": adj,
        "Z_L3": Z_L3_dedup,
        "Z_HAAR": Z_HAAR_dedup,
        "vlab": vlab,
        "provenance": {
            "v4_dataset_sha256": ds_sha,
            "v4_manifolds_npz_sha256": npz_sha,
            "wikidata_raw_sha256": file_sha256(wd1_path),
            "v4_fresh_wikidata_raw_sha256": file_sha256(wd2_path),
            "n_unique_wikidata_entities": len(records),
            "v4_split_counts": split_counts,
            "internal_relation_edges": dict(rel_edge_counts),
        },
    }
    _WIKIDATA_CACHE = out
    return out

"""
Phase 5.1 Multi-Domain Compact Recursive `MKN-4` Syntax Prior & Strictly Disjoint External Fluency Evaluator (`d455_multidomain_mkn4.py`).

Honest architectural disclosure (per Cold Audit P0-3 & Opus Condition 6):
  - `org_mkn4` (`d455_org_mkn4.npz`, fit ONLY on `train_combined` from `train_org`) is explicitly
    disclosed as a classical exact Chen & Goodman (1999) statistical syntax prior (0 NNs, 0 SGD).
    In `d455` we benchmark BOTH:
      1. `PureFiber_0NGram`: 0-MB n-gram table (pure continuous 128D Coherence Capital + O(128) fiber
         + Weld 2 + Wave 26 spherical-cap & recurrent oscillators), AND
      2. `Unified_Fiber_Plus_MKN4`: continuous physical organism + disclosed MKN-4 statistical prior.
  - `ext_fluency_mkn4` (`d455_ext_fluency_mkn4.npz`) is fit STRICTLY on `ext_fluency_ref` (8.42M tokens
    across all 5 domains with **0 shared SHA-256 documents** with `train_org`, `val_dev`, or `test_sealed`)
    so generated text is scored by a 100% disjoint independent external evaluator — NEVER self-scored!
"""
from __future__ import annotations

import json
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

import numpy as np  # noqa: E402

_STUDY_DIR = Path(__file__).resolve().parent
if str(_STUDY_DIR) not in sys.path:
    sys.path.insert(0, str(_STUDY_DIR))

from d455_multidomain_corpus import (  # noqa: E402
    CACHE_DIR,
    EOS_ID,
    VOCAB_SIZE,
    PureGPT2Tokenizer,
    build_or_load_multidomain_cache,
    require,
    sha256_file,
)

ORG_MKN4_NPZ = CACHE_DIR / "d455_org_mkn4.npz"
ORG_MKN4_META = CACHE_DIR / "d455_org_mkn4_meta.json"
EXT_MKN4_NPZ = CACHE_DIR / "d455_ext_fluency_mkn4.npz"
EXT_MKN4_META = CACHE_DIR / "d455_ext_fluency_mkn4_meta.json"


def _mkn_discounts(counts: np.ndarray) -> np.ndarray:
    n1 = int(np.sum(counts == 1))
    n2 = int(np.sum(counts == 2))
    n3 = int(np.sum(counts == 3))
    n4 = int(np.sum(counts == 4))
    y = float(n1) / max(float(n1 + 2 * n2), 1.0)
    d1 = 1.0 - 2.0 * y * (float(n2) / max(float(n1), 1.0))
    d2 = 2.0 - 3.0 * y * (float(n3) / max(float(n2), 1.0))
    d3 = 3.0 - 4.0 * y * (float(n4) / max(float(n3), 1.0))
    return np.asarray(
        [np.clip(d1, 0.05, 0.99), np.clip(d2, 0.05, 1.99), np.clip(d3, 0.05, 2.99)],
        dtype=np.float64,
    )


def _group_sorted_keys_with_counts(keys_sorted: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    n = len(keys_sorted)
    if n == 0:
        return keys_sorted[:0], np.zeros(0, dtype=np.uint32)
    change = np.empty(n, dtype=bool)
    change[0] = True
    np.not_equal(keys_sorted[1:], keys_sorted[:-1], out=change[1:])
    idx = np.flatnonzero(change)
    uniq = keys_sorted[idx]
    counts = np.diff(np.append(idx, n)).astype(np.uint32)
    return uniq, counts


def _build_prefix_stats(
    uniq_keys: np.ndarray,
    counts: np.ndarray,
    shift_bits: int,
    min_keep_count: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    prefs = (
        uniq_keys >> np.uint64(shift_bits)
        if uniq_keys.dtype == np.uint64
        else (uniq_keys >> np.uint32(shift_bits))
    )
    n = len(prefs)
    change = np.empty(n, dtype=bool)
    change[0] = True
    np.not_equal(prefs[1:], prefs[:-1], out=change[1:])
    p_idx = np.flatnonzero(change)
    p_keys = prefs[p_idx]

    c_sum = np.add.reduceat(counts.astype(np.uint64), p_idx).astype(np.uint32)
    n1 = np.add.reduceat((counts == 1).astype(np.uint32), p_idx).astype(np.uint32)
    n2 = np.add.reduceat((counts == 2).astype(np.uint32), p_idx).astype(np.uint32)
    n3p = np.add.reduceat((counts >= 3).astype(np.uint32), p_idx).astype(np.uint32)

    if min_keep_count > 1:
        keep_mask = counts >= min_keep_count
        kept_keys = uniq_keys[keep_mask]
        kept_cnts = counts[keep_mask]
        kept_prefs = (
            kept_keys >> np.uint64(shift_bits)
            if kept_keys.dtype == np.uint64
            else (kept_keys >> np.uint32(shift_bits))
        )
        p_keep = np.isin(p_keys, kept_prefs, assume_unique=True)
        p_keys = p_keys[p_keep]
        c_sum = c_sum[p_keep]
        n1 = n1[p_keep]
        n2 = n2[p_keep]
        n3p = n3p[p_keep]
    else:
        kept_keys = uniq_keys
        kept_cnts = counts

    return kept_keys, kept_cnts, p_keys, c_sum, n1, n2, n3p


def build_mkn4_from_stream(
    stream: np.ndarray,
    out_npz: Path,
    out_meta: Path,
    *,
    label: str,
    min_count_3g: int = 2,
    min_count_4g: int = 2,
    force: bool = False,
) -> Path:
    """Build compact pure-NumPy recursive Chen–Goodman MKN-4 from a 1D int32 token stream."""
    if out_npz.exists() and out_meta.exists() and not force:
        return out_npz

    t0 = time.perf_counter()
    out_npz.parent.mkdir(parents=True, exist_ok=True)
    t_arr = stream.astype(np.uint32, copy=False)
    n_tok = int(len(t_arr))
    not_eos = t_arr != np.uint32(EOS_ID)

    uni_raw = np.bincount(t_arr, minlength=VOCAB_SIZE).astype(np.uint64)

    # Bigrams
    m2 = not_eos[:-1] & not_eos[1:]
    bg_keys = (t_arr[:-1][m2] << np.uint32(16)) | t_arr[1:][m2]
    bg_keys.sort()
    bg_u, bg_c = _group_sorted_keys_with_counts(bg_keys)
    del bg_keys, m2

    bg_b = (bg_u & np.uint32(0xFFFF)).astype(np.int32)
    uni_cont = np.bincount(bg_b, minlength=VOCAB_SIZE).astype(np.float64)
    p1_cont = (uni_cont + 1e-3) / float(np.sum(uni_cont) + 1e-3 * VOCAB_SIZE)
    del bg_b

    # Trigrams
    m3 = not_eos[:-2] & not_eos[1:-1] & not_eos[2:]
    tg_keys = (
        (t_arr[:-2][m3].astype(np.uint64) << np.uint64(32))
        | (t_arr[1:-1][m3].astype(np.uint64) << np.uint64(16))
        | t_arr[2:][m3].astype(np.uint64)
    )
    del m3
    tg_keys.sort()
    tg_u, tg_c = _group_sorted_keys_with_counts(tg_keys)
    del tg_keys

    # Recursive bigram continuation counts
    tg_bc = (tg_u & np.uint64(0xFFFFFFFF)).astype(np.uint32)
    tg_bc.sort()
    bg_cont_u, bg_cont_c = _group_sorted_keys_with_counts(tg_bc)
    del tg_bc
    d2_cont = _mkn_discounts(bg_cont_c)
    bg_k, bg_ck, bg_pk, bg_csum, bg_n1, bg_n2, bg_n3p = _build_prefix_stats(
        bg_cont_u, bg_cont_c, shift_bits=16, min_keep_count=1
    )
    del bg_cont_u, bg_cont_c, bg_u, bg_c

    # 4-grams
    m4 = not_eos[:-3] & not_eos[1:-2] & not_eos[2:-1] & not_eos[3:]
    fg_keys = (
        (t_arr[:-3][m4].astype(np.uint64) << np.uint64(48))
        | (t_arr[1:-2][m4].astype(np.uint64) << np.uint64(32))
        | (t_arr[2:-1][m4].astype(np.uint64) << np.uint64(16))
        | t_arr[3:][m4].astype(np.uint64)
    )
    del m4
    fg_keys.sort()
    fg_u, fg_c = _group_sorted_keys_with_counts(fg_keys)
    del fg_keys
    d4_raw = _mkn_discounts(fg_c)

    # Recursive trigram continuation counts
    fg_bcd = fg_u & np.uint64(0xFFFFFFFFFFFF)
    fg_bcd.sort()
    tg_cont_u, tg_cont_c = _group_sorted_keys_with_counts(fg_bcd)
    del fg_bcd
    d3_cont = _mkn_discounts(tg_cont_c)
    tg_k, tg_ck, tg_pk, tg_csum, tg_n1, tg_n2, tg_n3p = _build_prefix_stats(
        tg_cont_u, tg_cont_c, shift_bits=16, min_keep_count=min_count_3g
    )
    del tg_cont_u, tg_cont_c, tg_u, tg_c

    fg_k, fg_ck, fg_pk, fg_csum, fg_n1, fg_n2, fg_n3p = _build_prefix_stats(
        fg_u, fg_c, shift_bits=16, min_keep_count=min_count_4g
    )
    del fg_u, fg_c

    np.savez(
        out_npz,
        uni_raw=uni_raw,
        p1_cont=p1_cont.astype(np.float64),
        d2=d2_cont,
        d3=d3_cont,
        d4=d4_raw,
        bg_k=bg_k,
        bg_c=bg_ck,
        bg_pk=bg_pk,
        bg_csum=bg_csum,
        bg_n1=bg_n1,
        bg_n2=bg_n2,
        bg_n3p=bg_n3p,
        tg_k=tg_k,
        tg_c=tg_ck,
        tg_pk=tg_pk,
        tg_csum=tg_csum,
        tg_n1=tg_n1,
        tg_n2=tg_n2,
        tg_n3p=tg_n3p,
        fg_k=fg_k,
        fg_c=fg_ck,
        fg_pk=fg_pk,
        fg_csum=fg_csum,
        fg_n1=fg_n1,
        fg_n2=fg_n2,
        fg_n3p=fg_n3p,
    )
    meta = {
        "label": label,
        "n_tokens": n_tok,
        "min_count_3g": int(min_count_3g),
        "min_count_4g": int(min_count_4g),
        "n_bg_kept": int(len(bg_k)),
        "n_tg_kept": int(len(tg_k)),
        "n_fg_kept": int(len(fg_k)),
        "d2": [float(x) for x in d2_cont],
        "d3": [float(x) for x in d3_cont],
        "d4": [float(x) for x in d4_raw],
        "build_time_s": float(time.perf_counter() - t0),
        "npz_sha256": sha256_file(out_npz),
        "npz_size_mb": float(out_npz.stat().st_size / (1024 * 1024)),
    }
    out_meta.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(
        f"[mkn4:{label}] built {out_npz.name}: {n_tok:,} toks, "
        f"{meta['npz_size_mb']:.1f} MB, {meta['build_time_s']:.2f}s",
        flush=True,
    )
    return out_npz


def build_both_disjoint_mkn4(
    tok: PureGPT2Tokenizer,
    *,
    cache_dir: Path = CACHE_DIR,
    force: bool = False,
) -> dict[str, Any]:
    """Build BOTH `org_mkn4` (`train_combined`) and strictly disjoint `ext_fluency_mkn4` (`ext_fluency_ref`)."""
    build_or_load_multidomain_cache(tok, cache_dir=cache_dir)
    d = np.load(cache_dir / "d455_corpus_tokens.npz")
    org_npz = cache_dir / "d455_org_mkn4.npz"
    org_meta = cache_dir / "d455_org_mkn4_meta.json"
    ext_npz = cache_dir / "d455_ext_fluency_mkn4.npz"
    ext_meta = cache_dir / "d455_ext_fluency_mkn4_meta.json"

    build_mkn4_from_stream(
        d["train_combined"],
        org_npz,
        org_meta,
        label="org_train_combined",
        min_count_3g=2,
        min_count_4g=2,
        force=force,
    )
    build_mkn4_from_stream(
        d["ext_fluency_ref"],
        ext_npz,
        ext_meta,
        label="ext_fluency_disjoint",
        min_count_3g=1,
        min_count_4g=2,
        force=force,
    )
    return {
        "org_meta": json.loads(org_meta.read_text(encoding="utf-8")),
        "ext_meta": json.loads(ext_meta.read_text(encoding="utf-8")),
    }


class CompactRecursiveMKN4:
    """Fast pure-NumPy exact recursive Chen & Goodman (1999) MKN-4 query & evaluation engine."""

    def __init__(self, cache_npz: Path) -> None:
        require(cache_npz.exists(), f"Missing MKN-4 cache: {cache_npz}")
        d = np.load(cache_npz)
        self.uni_raw: np.ndarray = d["uni_raw"]
        self.p1_cont: np.ndarray = d["p1_cont"]
        self.d2: np.ndarray = d["d2"]
        self.d3: np.ndarray = d["d3"]
        self.d4: np.ndarray = d["d4"]

        self.bg_k: np.ndarray = d["bg_k"]
        self.bg_c: np.ndarray = d["bg_c"]
        self.bg_pk: np.ndarray = d["bg_pk"]
        self.bg_csum: np.ndarray = d["bg_csum"]
        self.bg_n1: np.ndarray = d["bg_n1"]
        self.bg_n2: np.ndarray = d["bg_n2"]
        self.bg_n3p: np.ndarray = d["bg_n3p"]

        self.tg_k: np.ndarray = d["tg_k"]
        self.tg_c: np.ndarray = d["tg_c"]
        self.tg_pk: np.ndarray = d["tg_pk"]
        self.tg_csum: np.ndarray = d["tg_csum"]
        self.tg_n1: np.ndarray = d["tg_n1"]
        self.tg_n2: np.ndarray = d["tg_n2"]
        self.tg_n3p: np.ndarray = d["tg_n3p"]

        self.fg_k: np.ndarray = d["fg_k"]
        self.fg_c: np.ndarray = d["fg_c"]
        self.fg_pk: np.ndarray = d["fg_pk"]
        self.fg_csum: np.ndarray = d["fg_csum"]
        self.fg_n1: np.ndarray = d["fg_n1"]
        self.fg_n2: np.ndarray = d["fg_n2"]
        self.fg_n3p: np.ndarray = d["fg_n3p"]

        total_toks = float(np.sum(self.uni_raw))
        # Exact train-only Shannon self-information I(w) = -log P_unigram(w)
        p_uni = (self.uni_raw.astype(np.float64) + 1.0) / (total_toks + float(VOCAB_SIZE))
        self.shannon_info: np.ndarray = -np.log(p_uni)
        self.idf: np.ndarray = np.log((total_toks + 1.0) / (self.uni_raw.astype(np.float64) + 1.0))

    @staticmethod
    def _disc_vec(cnts: np.ndarray, d_arr: np.ndarray) -> np.ndarray:
        return np.where(cnts == 1, d_arr[0], np.where(cnts == 2, d_arr[1], d_arr[2]))

    @staticmethod
    def _lookup_prefix_meta(
        pk_arr: np.ndarray,
        csum_arr: np.ndarray,
        n1_arr: np.ndarray,
        n2_arr: np.ndarray,
        n3p_arr: np.ndarray,
        pref: int,
        d_arr: np.ndarray,
    ) -> tuple[float, float]:
        key = np.uint64(pref) if pk_arr.dtype == np.uint64 else np.uint32(pref)
        idx = int(np.searchsorted(pk_arr, key))
        if idx >= len(pk_arr) or pk_arr[idx] != key:
            return 0.0, 1.0
        cs = float(csum_arr[idx])
        if cs <= 0.0:
            return 0.0, 1.0
        gam = (
            d_arr[0] * float(n1_arr[idx])
            + d_arr[1] * float(n2_arr[idx])
            + d_arr[2] * float(n3p_arr[idx])
        ) / cs
        return cs, float(np.clip(gam, 1e-9, 1.0))

    @staticmethod
    def _slice_continuations(k_arr: np.ndarray, c_arr: np.ndarray, pref: int) -> tuple[np.ndarray, np.ndarray]:
        if k_arr.dtype == np.uint64:
            lo_key = np.uint64(pref << 16)
            hi_key = np.uint64((pref << 16) | 0xFFFF)
        else:
            lo_key = np.uint32(pref << 16)
            hi_key = np.uint32((pref << 16) | 0xFFFF)
        lo = int(np.searchsorted(k_arr, lo_key, side="left"))
        hi = int(np.searchsorted(k_arr, hi_key, side="right"))
        if lo >= hi:
            return np.empty(0, dtype=np.int32), np.empty(0, dtype=np.uint32)
        toks = (k_arr[lo:hi] & 0xFFFF).astype(np.int32)
        cnts = c_arr[lo:hi]
        return toks, cnts

    def get_continuations_and_probs(
        self,
        a: int,
        b: int,
        c: int,
        *,
        extra_cands: np.ndarray | None = None,
        max_bg_cands: int = 512,
    ) -> tuple[np.ndarray, np.ndarray, dict[str, float]]:
        if a >= 0 and b >= 0 and c >= 0:
            p4 = (a << 32) | (b << 16) | c
            cs4, g4 = self._lookup_prefix_meta(
                self.fg_pk, self.fg_csum, self.fg_n1, self.fg_n2, self.fg_n3p, p4, self.d4
            )
            t4, c4 = (
                self._slice_continuations(self.fg_k, self.fg_c, p4)
                if cs4 > 0.0
                else (np.empty(0, dtype=np.int32), np.empty(0, dtype=np.uint32))
            )
        else:
            cs4, g4 = 0.0, 1.0
            t4, c4 = np.empty(0, dtype=np.int32), np.empty(0, dtype=np.uint32)

        if b >= 0 and c >= 0:
            p3 = (b << 16) | c
            cs3, g3 = self._lookup_prefix_meta(
                self.tg_pk, self.tg_csum, self.tg_n1, self.tg_n2, self.tg_n3p, p3, self.d3
            )
            t3, c3 = (
                self._slice_continuations(self.tg_k, self.tg_c, p3)
                if cs3 > 0.0
                else (np.empty(0, dtype=np.int32), np.empty(0, dtype=np.uint32))
            )
        else:
            cs3, g3 = 0.0, 1.0
            t3, c3 = np.empty(0, dtype=np.int32), np.empty(0, dtype=np.uint32)

        if c >= 0:
            p2 = c
            cs2, g2 = self._lookup_prefix_meta(
                self.bg_pk, self.bg_csum, self.bg_n1, self.bg_n2, self.bg_n3p, p2, self.d2
            )
            t2, c2 = (
                self._slice_continuations(self.bg_k, self.bg_c, p2)
                if cs2 > 0.0
                else (np.empty(0, dtype=np.int32), np.empty(0, dtype=np.uint32))
            )
        else:
            cs2, g2 = 0.0, 1.0
            t2, c2 = np.empty(0, dtype=np.int32), np.empty(0, dtype=np.uint32)

        t2_keep = t2
        if len(t2) > max_bg_cands:
            top_idx = np.argpartition(c2, -max_bg_cands)[-max_bg_cands:]
            t2_keep = t2[top_idx]

        parts = [t4, t3, t2_keep]
        if extra_cands is not None and len(extra_cands) > 0:
            parts.append(np.asarray(extra_cands, dtype=np.int32))
        cands = np.unique(np.concatenate(parts))
        if len(cands) == 0:
            top_u = np.argpartition(self.p1_cont, -256)[-256:].astype(np.int32)
            cands = np.unique(top_u)

        p = self.p1_cont[cands].copy()

        if cs2 > 0.0:
            p *= g2
            if len(t2) > 0:
                pos = np.searchsorted(t2, cands)
                hit_idx = np.flatnonzero(pos < len(t2))
                if len(hit_idx) > 0:
                    pos_h = pos[hit_idx]
                    exact = t2[pos_h] == cands[hit_idx]
                    hi2 = hit_idx[exact]
                    if len(hi2) > 0:
                        cnts = c2[pos_h[exact]].astype(np.float64)
                        p[hi2] += np.maximum(cnts - self._disc_vec(cnts, self.d2), 0.0) / cs2

        if cs3 > 0.0:
            p *= g3
            if len(t3) > 0:
                pos = np.searchsorted(t3, cands)
                hit_idx = np.flatnonzero(pos < len(t3))
                if len(hit_idx) > 0:
                    pos_h = pos[hit_idx]
                    exact = t3[pos_h] == cands[hit_idx]
                    hi3 = hit_idx[exact]
                    if len(hi3) > 0:
                        cnts = c3[pos_h[exact]].astype(np.float64)
                        p[hi3] += np.maximum(cnts - self._disc_vec(cnts, self.d3), 0.0) / cs3

        if cs4 > 0.0:
            p *= g4
            if len(t4) > 0:
                pos = np.searchsorted(t4, cands)
                hit_idx = np.flatnonzero(pos < len(t4))
                if len(hit_idx) > 0:
                    pos_h = pos[hit_idx]
                    exact = t4[pos_h] == cands[hit_idx]
                    hi4 = hit_idx[exact]
                    if len(hi4) > 0:
                        cnts = c4[pos_h[exact]].astype(np.float64)
                        p[hi4] += np.maximum(cnts - self._disc_vec(cnts, self.d4), 0.0) / cs4

        p = np.maximum(p, 1e-12)
        return cands, p, {
            "cs4": cs4,
            "g4": g4,
            "cs3": cs3,
            "g3": g3,
            "cs2": cs2,
            "g2": g2,
            "n_t4": float(len(t4)),
            "n_t3": float(len(t3)),
            "n_t2": float(len(t2)),
        }

    def score_single_token(self, a: int, b: int, c: int, target: int) -> float:
        """Exact recursive MKN-4 probability for a single target token `target` given `(a, b, c)`."""
        t_arr = np.asarray([int(target)], dtype=np.int32)
        p = float(self.p1_cont[int(target)])

        if c >= 0:
            cs2, g2 = self._lookup_prefix_meta(
                self.bg_pk, self.bg_csum, self.bg_n1, self.bg_n2, self.bg_n3p, c, self.d2
            )
            if cs2 > 0.0:
                p *= g2
                k2 = np.uint32((c << 16) | int(target))
                idx = int(np.searchsorted(self.bg_k, k2))
                if idx < len(self.bg_k) and self.bg_k[idx] == k2:
                    cnt = float(self.bg_c[idx])
                    d = float(self.d2[0] if cnt == 1 else (self.d2[1] if cnt == 2 else self.d2[2]))
                    p += max(cnt - d, 0.0) / cs2

        if b >= 0 and c >= 0:
            p3 = (b << 16) | c
            cs3, g3 = self._lookup_prefix_meta(
                self.tg_pk, self.tg_csum, self.tg_n1, self.tg_n2, self.tg_n3p, p3, self.d3
            )
            if cs3 > 0.0:
                p *= g3
                k3 = np.uint64((p3 << 16) | int(target))
                idx = int(np.searchsorted(self.tg_k, k3))
                if idx < len(self.tg_k) and self.tg_k[idx] == k3:
                    cnt = float(self.tg_c[idx])
                    d = float(self.d3[0] if cnt == 1 else (self.d3[1] if cnt == 2 else self.d3[2]))
                    p += max(cnt - d, 0.0) / cs3

        if a >= 0 and b >= 0 and c >= 0:
            p4 = (a << 32) | (b << 16) | c
            cs4, g4 = self._lookup_prefix_meta(
                self.fg_pk, self.fg_csum, self.fg_n1, self.fg_n2, self.fg_n3p, p4, self.d4
            )
            if cs4 > 0.0:
                p *= g4
                k4 = np.uint64((p4 << 16) | int(target))
                idx = int(np.searchsorted(self.fg_k, k4))
                if idx < len(self.fg_k) and self.fg_k[idx] == k4:
                    cnt = float(self.fg_c[idx])
                    d = float(self.d4[0] if cnt == 1 else (self.d4[1] if cnt == 2 else self.d4[2]))
                    p += max(cnt - d, 0.0) / cs4

        del t_arr
        return max(p, 1e-12)

    def score_continuation_nll(self, full_ids: list[int], start_idx: int) -> tuple[float, int]:
        """Score mean NLL strictly on continuation tokens `full_ids[start_idx:]`."""
        nll = 0.0
        n = 0
        for i in range(max(1, int(start_idx)), len(full_ids)):
            tgt = int(full_ids[i])
            if tgt == EOS_ID:
                continue
            c = int(full_ids[i - 1]) if i >= 1 else -1
            b = int(full_ids[i - 2]) if i >= 2 else -1
            a = int(full_ids[i - 3]) if i >= 3 else -1
            prob = self.score_single_token(a, b, c, tgt)
            nll -= float(np.log(prob))
            n += 1
        return (nll / float(n) if n > 0 else 10.0), n


if __name__ == "__main__":
    tok = PureGPT2Tokenizer()
    info = build_both_disjoint_mkn4(tok)
    print(json.dumps(info, indent=2))

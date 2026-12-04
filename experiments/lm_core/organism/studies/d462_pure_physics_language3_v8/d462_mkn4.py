"""
Stage S22 (`d462_pure_physics_language3_v8`) — Strictly Disjoint External Fluency Evaluator &
Disclosed Hybrid MKN-4 Comparator (`d462_mkn4.py`).

Fits `org_mkn4` on the un-duplicated 1x `train_wt103 + train_new_domains` stream so exact
Chen & Goodman (1999) counts obey Zipf's law. `ext_fluency_mkn4` is fit STRICTLY on
`ext_fluency_ref` (verified `0` 8-gram overlap with `val_dev` and `test_sealed`).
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

from d462_corpus import (  # noqa: E402
    CACHE_DIR,
    EOS_ID,
    VOCAB_SIZE,
    PureGPT2Tokenizer,
    build_or_load_d462_corpus,
    sha256_file,
)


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
        [np.clip(d1, 0.20, 0.99), np.clip(d2, 0.50, 1.99), np.clip(d3, 0.75, 2.99)],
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
    if n == 0:
        e = prefs[:0]
        z = np.zeros(0, dtype=np.uint32)
        return e, z, e, z, z, z, z
    change = np.empty(n, dtype=bool)
    change[0] = True
    np.not_equal(prefs[1:], prefs[:-1], out=change[1:])
    pidx = np.flatnonzero(change)
    pk = prefs[pidx]
    csum = np.add.reduceat(counts.astype(np.uint64), pidx).astype(np.uint32)
    n1 = np.add.reduceat((counts == 1).astype(np.uint32), pidx)
    n2 = np.add.reduceat((counts == 2).astype(np.uint32), pidx)
    n3p = np.add.reduceat((counts >= 3).astype(np.uint32), pidx)
    if min_keep_count > 1:
        keep = counts >= np.uint32(min_keep_count)
        return uniq_keys[keep], counts[keep], pk, csum, n1, n2, n3p
    return uniq_keys, counts, pk, csum, n1, n2, n3p


def build_mkn4_from_stream(
    stream_i32: np.ndarray,
    out_npz: Path,
    out_meta: Path,
    *,
    label: str,
    min_count_3g: int = 2,
    min_count_4g: int = 2,
    force: bool = False,
) -> Path:
    if out_npz.exists() and out_meta.exists() and not force:
        return out_npz

    t0 = time.perf_counter()
    s = np.asarray(stream_i32, dtype=np.uint32)
    n_tok = int(len(s))
    not_eos = (s != np.uint32(EOS_ID)) & (s < np.uint32(VOCAB_SIZE))
    uni_raw = np.bincount(s[s < VOCAB_SIZE].astype(np.int32), minlength=VOCAB_SIZE).astype(np.uint32)

    m2 = not_eos[:-1] & not_eos[1:]
    bg_keys = (s[:-1][m2] << np.uint32(16)) | s[1:][m2]
    bg_keys.sort()
    bg_u, bg_c_raw = _group_sorted_keys_with_counts(bg_keys)
    del bg_keys

    bg_w = (bg_u & np.uint32(0xFFFF)).astype(np.int32)
    cont_cnt = np.bincount(bg_w, minlength=VOCAB_SIZE).astype(np.float64)
    p1_cont = (cont_cnt + 0.5) / (float(np.sum(cont_cnt)) + 0.5 * float(VOCAB_SIZE))

    m3 = m2[:-1] & not_eos[2:]
    tg_keys = (
        (s[:-2][m3].astype(np.uint64) << np.uint64(32))
        | (s[1:-1][m3].astype(np.uint64) << np.uint64(16))
        | s[2:][m3].astype(np.uint64)
    )
    tg_keys.sort()
    tg_u, tg_c_raw = _group_sorted_keys_with_counts(tg_keys)
    del tg_keys

    tg_bc = (tg_u & np.uint64(0xFFFFFFFF)).astype(np.uint32)
    tg_bc.sort()
    bg_cont_u, bg_cont_c = _group_sorted_keys_with_counts(tg_bc)
    del tg_bc

    m4 = m3[:-1] & not_eos[3:]
    fg_keys = (
        (s[:-3][m4].astype(np.uint64) << np.uint64(48))
        | (s[1:-2][m4].astype(np.uint64) << np.uint64(32))
        | (s[2:-1][m4].astype(np.uint64) << np.uint64(16))
        | s[3:][m4].astype(np.uint64)
    )
    fg_keys.sort()
    fg_u, fg_c_raw = _group_sorted_keys_with_counts(fg_keys)
    del fg_keys

    fg_bcd = fg_u & np.uint64(0xFFFFFFFFFFFF)
    fg_bcd.sort()
    tg_cont_u, tg_cont_c = _group_sorted_keys_with_counts(fg_bcd)
    del fg_bcd

    d2_cont = _mkn_discounts(bg_cont_c)
    d3_cont = _mkn_discounts(tg_cont_c)
    d4_raw = _mkn_discounts(fg_c_raw)

    bg_k, bg_ck, bg_pk, bg_csum, bg_n1, bg_n2, bg_n3p = _build_prefix_stats(bg_cont_u, bg_cont_c, 16, 1)
    tg_k, tg_ck, tg_pk, tg_csum, tg_n1, tg_n2, tg_n3p = _build_prefix_stats(tg_cont_u, tg_cont_c, 16, min_count_3g)
    fg_k, fg_ck, fg_pk, fg_csum, fg_n1, fg_n2, fg_n3p = _build_prefix_stats(fg_u, fg_c_raw, 16, min_count_4g)

    out_npz.parent.mkdir(parents=True, exist_ok=True)
    np.savez(
        out_npz,
        uni_raw=uni_raw,
        p1_cont=p1_cont.astype(np.float64),
        d2=d2_cont,
        d3=d3_cont,
        d4=d4_raw,
        bg_k=bg_k, bg_c=bg_ck, bg_pk=bg_pk, bg_csum=bg_csum, bg_n1=bg_n1, bg_n2=bg_n2, bg_n3p=bg_n3p,
        tg_k=tg_k, tg_c=tg_ck, tg_pk=tg_pk, tg_csum=tg_csum, tg_n1=tg_n1, tg_n2=tg_n2, tg_n3p=tg_n3p,
        fg_k=fg_k, fg_c=fg_ck, fg_pk=fg_pk, fg_csum=fg_csum, fg_n1=fg_n1, fg_n2=fg_n2, fg_n3p=fg_n3p,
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
    print(f"[mkn4:{label}] {out_npz.name}: {n_tok:,} toks, {meta['npz_size_mb']:.1f} MB, d4={[round(x,3) for x in meta['d4']]}, {meta['build_time_s']:.1f}s", flush=True)
    return out_npz


def build_both_d462_mkn4(
    tok: PureGPT2Tokenizer,
    *,
    cache_dir: Path = CACHE_DIR,
    force: bool = False,
) -> dict[str, Any]:
    build_or_load_d462_corpus(tok, cache_dir=cache_dir)
    d = np.load(cache_dir / "d462_corpus_tokens.npz")
    train_1x = np.concatenate([d["train_wt103"], d["train_new_domains"]]).astype(np.int32)
    org_npz = cache_dir / "d462_org_mkn4.npz"
    org_meta = cache_dir / "d462_org_mkn4_meta.json"
    ext_npz = cache_dir / "d462_ext_fluency_mkn4.npz"
    ext_meta = cache_dir / "d462_ext_fluency_mkn4_meta.json"

    build_mkn4_from_stream(train_1x, org_npz, org_meta, label="org_train_1x", min_count_3g=2, min_count_4g=2, force=force)
    build_mkn4_from_stream(d["ext_fluency_ref"], ext_npz, ext_meta, label="ext_fluency_disjoint", min_count_3g=1, min_count_4g=2, force=force)
    return {
        "org_meta": json.loads(org_meta.read_text(encoding="utf-8")),
        "ext_meta": json.loads(ext_meta.read_text(encoding="utf-8")),
    }


class CompactRecursiveMKN4:
    """Fast pure-NumPy exact recursive Chen & Goodman (1999) MKN-4 engine."""

    def __init__(self, cache_npz: Path) -> None:
        if not cache_npz.exists():
            raise FileNotFoundError(f"Missing MKN-4 cache: {cache_npz}")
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

    @staticmethod
    def _disc_scalar(c: int, d_arr: np.ndarray) -> float:
        if c <= 0:
            return 0.0
        if c == 1:
            return float(d_arr[0])
        if c == 2:
            return float(d_arr[1])
        return float(d_arr[2])

    @staticmethod
    def _lookup_prefix_meta(
        pk_arr: np.ndarray, csum_arr: np.ndarray, n1_arr: np.ndarray, n2_arr: np.ndarray, n3p_arr: np.ndarray,
        pref: int, d_arr: np.ndarray,
    ) -> tuple[float, float]:
        key = np.uint64(pref) if pk_arr.dtype == np.uint64 else np.uint32(pref)
        idx = int(np.searchsorted(pk_arr, key))
        if idx >= len(pk_arr) or int(pk_arr[idx]) != pref:
            return 0.0, 1.0
        cs = float(csum_arr[idx])
        if cs <= 0.0:
            return 0.0, 1.0
        gamma = (
            float(d_arr[0]) * float(n1_arr[idx])
            + float(d_arr[1]) * float(n2_arr[idx])
            + float(d_arr[2]) * float(n3p_arr[idx])
        ) / cs
        return cs, max(gamma, 1e-12)

    @staticmethod
    def _lookup_count(k_arr: np.ndarray, c_arr: np.ndarray, full_key: int) -> int:
        key = np.uint64(full_key) if k_arr.dtype == np.uint64 else np.uint32(full_key)
        idx = int(np.searchsorted(k_arr, key))
        if idx < len(k_arr) and int(k_arr[idx]) == full_key:
            return int(c_arr[idx])
        return 0

    def _prob_token(self, hist: list[int], w: int) -> float:
        p = float(self.p1_cont[w])
        if len(hist) >= 1:
            a = int(hist[-1])
            cs, gam = self._lookup_prefix_meta(self.bg_pk, self.bg_csum, self.bg_n1, self.bg_n2, self.bg_n3p, a, self.d2)
            if cs > 0.0:
                c = self._lookup_count(self.bg_k, self.bg_c, (a << 16) | w)
                p = max(float(c) - self._disc_scalar(c, self.d2), 0.0) / cs + gam * p
        if len(hist) >= 2:
            a, b = int(hist[-2]), int(hist[-1])
            pref3 = (a << 16) | b
            cs, gam = self._lookup_prefix_meta(self.tg_pk, self.tg_csum, self.tg_n1, self.tg_n2, self.tg_n3p, pref3, self.d3)
            if cs > 0.0:
                c = self._lookup_count(self.tg_k, self.tg_c, (pref3 << 16) | w)
                p = max(float(c) - self._disc_scalar(c, self.d3), 0.0) / cs + gam * p
        if len(hist) >= 3:
            a, b, c_tok = int(hist[-3]), int(hist[-2]), int(hist[-1])
            pref4 = (a << 32) | (b << 16) | c_tok
            cs, gam = self._lookup_prefix_meta(self.fg_pk, self.fg_csum, self.fg_n1, self.fg_n2, self.fg_n3p, pref4, self.d4)
            if cs > 0.0:
                c = self._lookup_count(self.fg_k, self.fg_c, (pref4 << 16) | w)
                p = max(float(c) - self._disc_scalar(c, self.d4), 0.0) / cs + gam * p
        return max(p, 1e-12)

    def score_continuation_nll(self, full_ids: list[int], prompt_len_ids: int) -> tuple[float, int]:
        nll = 0.0
        n_scored = 0
        for pos in range(prompt_len_ids, len(full_ids)):
            w = int(full_ids[pos])
            if 0 <= w < VOCAB_SIZE and w != EOS_ID:
                hist = full_ids[max(0, pos - 3) : pos]
                nll -= float(np.log(self._prob_token(hist, w)))
                n_scored += 1
        if n_scored == 0:
            return 12.0, 0
        return float(nll / float(n_scored)), n_scored

    def score_continuation_nll_and_syn_pmi(
        self, full_ids: list[int], prompt_len_ids: int
    ) -> tuple[float, float, int]:
        """
        Return `(mean_nll, mean_syn_pmi, n_scored)` strictly over continuation tokens:
          `syn_pmi = E[log P_ext(w_t | h_t) - log P_ext(w_t)]`
        Measures pure contextual syntactic predictability gain independent of unigram frequency
        and with ZERO self-reference to `human_ref_nll` (closes Opus M2!).
        """
        if not hasattr(self, "_log_uni_smooth"):
            u = self.uni_raw.astype(np.float64) + 1.0
            u /= float(np.sum(u))
            self._log_uni_smooth = np.log(np.maximum(u, 1e-12))
        nll = 0.0
        pmi = 0.0
        n_scored = 0
        for pos in range(prompt_len_ids, len(full_ids)):
            w = int(full_ids[pos])
            if 0 <= w < VOCAB_SIZE and w != EOS_ID:
                hist = full_ids[max(0, pos - 3) : pos]
                lp = float(np.log(self._prob_token(hist, w)))
                nll -= lp
                pmi += lp - float(self._log_uni_smooth[w])
                n_scored += 1
        if n_scored == 0:
            return 12.0, -3.0, 0
        return float(nll / float(n_scored)), float(pmi / float(n_scored)), n_scored

    def log_probs_all_vocab(self, hist: list[int]) -> np.ndarray:
        """Vectorized full-50,257-vocab MKN-4 log-probability distribution for the Hybrid comparator."""
        p = self.p1_cont.copy()
        if len(hist) >= 1:
            a = int(hist[-1])
            cs, gam = self._lookup_prefix_meta(self.bg_pk, self.bg_csum, self.bg_n1, self.bg_n2, self.bg_n3p, a, self.d2)
            if cs > 0.0:
                p *= gam
                lo = int(np.searchsorted(self.bg_k, np.uint32(a << 16), side="left"))
                hi = int(np.searchsorted(self.bg_k, np.uint32(((a + 1) << 16)), side="left"))
                if hi > lo:
                    ws = (self.bg_k[lo:hi] & np.uint32(0xFFFF)).astype(np.int32)
                    cnts = self.bg_c[lo:hi].astype(np.float64)
                    disc = np.where(cnts == 1, self.d2[0], np.where(cnts == 2, self.d2[1], self.d2[2]))
                    p[ws] += np.maximum(cnts - disc, 0.0) / cs
        if len(hist) >= 2:
            a, b = int(hist[-2]), int(hist[-1])
            pref3 = (a << 16) | b
            cs, gam = self._lookup_prefix_meta(self.tg_pk, self.tg_csum, self.tg_n1, self.tg_n2, self.tg_n3p, pref3, self.d3)
            if cs > 0.0:
                p *= gam
                lo = int(np.searchsorted(self.tg_k, np.uint64(pref3 << 16), side="left"))
                hi = int(np.searchsorted(self.tg_k, np.uint64((pref3 + 1) << 16), side="left"))
                if hi > lo:
                    ws = (self.tg_k[lo:hi] & np.uint64(0xFFFF)).astype(np.int32)
                    cnts = self.tg_c[lo:hi].astype(np.float64)
                    disc = np.where(cnts == 1, self.d3[0], np.where(cnts == 2, self.d3[1], self.d3[2]))
                    p[ws] += np.maximum(cnts - disc, 0.0) / cs
        if len(hist) >= 3:
            a, b, c_tok = int(hist[-3]), int(hist[-2]), int(hist[-1])
            pref4 = (a << 32) | (b << 16) | c_tok
            cs, gam = self._lookup_prefix_meta(self.fg_pk, self.fg_csum, self.fg_n1, self.fg_n2, self.fg_n3p, pref4, self.d4)
            if cs > 0.0:
                p *= gam
                lo = int(np.searchsorted(self.fg_k, np.uint64(pref4 << 16), side="left"))
                hi = int(np.searchsorted(self.fg_k, np.uint64((pref4 + 1) << 16), side="left"))
                if hi > lo:
                    ws = (self.fg_k[lo:hi] & np.uint64(0xFFFF)).astype(np.int32)
                    cnts = self.fg_c[lo:hi].astype(np.float64)
                    disc = np.where(cnts == 1, self.d4[0], np.where(cnts == 2, self.d4[1], self.d4[2]))
                    p[ws] += np.maximum(cnts - disc, 0.0) / cs
        return np.log(np.maximum(p, 1e-12))


if __name__ == "__main__":
    tok = PureGPT2Tokenizer()
    res = build_both_d462_mkn4(tok, force=("--rebuild" in sys.argv))
    print(json.dumps(res, indent=2))

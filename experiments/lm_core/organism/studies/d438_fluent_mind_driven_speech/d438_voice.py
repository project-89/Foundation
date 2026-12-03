"""
Pure-Physics Mind-Driven Fluent Mouth (`d438_voice.py`):
`TrainLanguageAtlas`, `MKN5Model`, `ClauseChargeGauge`, `LivingMindVoice`, & `audit_generated_prose`.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO neural networks, ZERO backpropagation, ZERO POS taggers, ZERO `pickle`,
    ZERO bare `assert`s, ZERO canned output templates!
  - ALL language-substrate statistics — vocabulary `V`, `64D` SPPMI-SVD semantic sphere `Z_sem`,
    unsupervised `24D` Hankel spectral syntax `(H_L, H_R)` on `S^{23}`, unsupervised train-IDF
    content weight `alpha_content(w)`, unsupervised main-predicate discovery (train subject-pronoun
    PMI + anti-adverb right-auxiliary exclusion + Hankel neighborhood), exact Modified Kneser-Ney
    5-gram (`MKN-5`) local syntactic model, and exact bijective train 6-gram exclusion table — are
    constructed STRICTLY from `train` ONLY!
  - Transparent disclosure of `ClauseChargeGauge`: uses a small, explicitly listed closed-class
    English function-word table (`PUNCT_END`, `PUNCT_MID`, `DETERMINERS`, `PREPOSITIONS`,
    `COORDINATORS`, `SUBORDINATORS`, `AUXILIARIES`, `BAD_SENT_END`) to enforce `Q_clause in {0, 1}`,
    subordinate-clause closure, and clean sentence termination; ALL open-class main predicates and
    ALL content weights `alpha_content(w)` are discovered strictly unsupervised from `train`!
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import os
from pathlib import Path
import re
import sys
import time
from typing import Any, Sequence

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d438_data import _require, row_l2_normalize  # noqa: E402

# ---------------------------------------------------------------------------
# Explicitly Disclosed Closed-Class English Function Table for ClauseChargeGauge
# (Open-class main predicates & alpha_content(w) are 100% unsupervised from train!)
# ---------------------------------------------------------------------------
PUNCT_END: frozenset[str] = frozenset({"."})
PUNCT_MID: frozenset[str] = frozenset({",", ";"})
PUNCT_ALL: frozenset[str] = frozenset({".", ",", ";", ":", "!", "?", "(", ")"})

DETERMINERS: frozenset[str] = frozenset({
    "the", "a", "an", "this", "that", "these", "those", "its", "their", "his",
    "her", "my", "our", "your", "each", "every", "some", "any", "no", "such",
})
PREPOSITIONS: frozenset[str] = frozenset({
    "of", "in", "to", "for", "with", "on", "at", "from", "by", "into", "about",
    "between", "through", "during", "under", "over", "against", "among", "within",
    "without", "across", "behind", "beyond", "near", "upon", "throughout", "toward",
    "towards", "despite", "along", "around", "before", "after", "above", "below",
    "beneath", "per", "until", "onto", "unlike",
})
COORDINATORS: frozenset[str] = frozenset({"and", "or", "but", "nor", "yet"})
SUBORDINATORS: frozenset[str] = frozenset({
    "because", "although", "though", "while", "whereas", "when", "whenever",
    "where", "wherever", "if", "unless", "since", "whether", "which", "who",
    "whom", "whose",
})
FINITE_AUXILIARIES: frozenset[str] = frozenset({
    "is", "are", "was", "were", "has", "have", "had", "will", "would", "can",
    "could", "may", "might", "must", "shall", "should", "do", "does", "did",
})
NONFINITE_AUXILIARIES: frozenset[str] = frozenset({"be", "been", "being"})
ALL_AUXILIARIES: frozenset[str] = FINITE_AUXILIARIES | NONFINITE_AUXILIARIES
SUBJECT_PRONOUNS: frozenset[str] = frozenset({"he", "she", "it", "they", "which", "who"})

CONTRACTION_FRAGMENTS: frozenset[str] = frozenset({
    "s", "t", "d", "m", "ll", "ve", "re", "nt", "n", "th", "st", "nd", "rd",
})

BAD_SENT_END: frozenset[str] = (
    DETERMINERS
    | PREPOSITIONS
    | COORDINATORS
    | SUBORDINATORS
    | ALL_AUXILIARIES
    | PUNCT_ALL
    | CONTRACTION_FRAGMENTS
    | frozenset({
        "as", "than", "not", "also", "very", "more", "most", "both", "either",
        "neither", "only", "still", "even", "just", "then", "so", "how", "why",
        "what", "there", "however", "therefore", "thus", "instead", "rather", "too",
        "such", "other", "another", "same", "first", "second", "third", "new",
        "one", "two", "three", "four", "five", "six", "seven", "eight", "nine", "ten",
    })
)

CLOSED_CLASS_FUNCTION_WORDS: frozenset[str] = (
    DETERMINERS
    | PREPOSITIONS
    | COORDINATORS
    | SUBORDINATORS
    | ALL_AUXILIARIES
    | PUNCT_ALL
    | SUBJECT_PRONOUNS
    | CONTRACTION_FRAGMENTS
)

_CLEAN_WORD_RE = re.compile(r"^[a-z]{2,}$|^[a]$|^[12][0-9]{3}$")


@dataclass(frozen=True)
class VoiceConfig:
    """Strictly train/validation-calibrated pure-physics parameters for `LivingMindVoice`."""

    sem_dim: int = 64
    hankel_dim: int = 24
    sppmi_window: int = 5
    sppmi_shift: float = 2.0
    atlas_seed: int = 438000
    min_gen_count: int = 5
    min_mind_inject_count: int = 15
    # Unsupervised train-IDF content weight sigmoid alpha_content(w) in [0, 1]
    alpha_idf_center: float = 1.65
    alpha_idf_slope: float = 2.10
    # Unsupervised main-predicate discovery thresholds (train subject-pronoun PMI + anti-adverb + Hankel S^{23})
    pred_pmi_thresh: float = 1.45
    pred_min_count: int = 6
    pred_max_right_verb_prob: float = 0.14
    pred_hankel_cos_thresh: float = 0.62
    # Boltzmann Product-of-Experts sentence composer weights (tuned ONLY on validation!)
    beta_syn: float = 1.22
    beta_mind_dip: float = 5.60
    beta_mind_sub: float = 2.50
    beta_mind_wire: float = 5.60
    mind_topic_center: float = 0.22
    mind_sub_center: float = 0.14
    gamma_sent_align: float = 2.80
    beta_hankel: float = 1.50
    mind_min_bigram_or_hankel: float = 0.12
    mind_ungrammatical_damp: float = 0.22
    pauli_sent_repeat: float = 3.60
    pauli_passage_repeat: float = 1.80
    pauli_opener_repeat: float = 4.20
    pauli_bigram_repeat: float = 5.50
    beam_width: int = 8
    min_sent_len: int = 11
    max_sent_len: int = 21
    cand_k_syn: int = 72
    cand_k_mind: int = 64


# ---------------------------------------------------------------------------
# Pure-NumPy Sparse Randomized SVD (ZERO scipy!)
# ---------------------------------------------------------------------------
def _sparse_matvec_block(
    n_rows: int,
    rows: np.ndarray,
    cols: np.ndarray,
    vals: np.ndarray,
    X: np.ndarray,
) -> np.ndarray:
    """Exact sparse matrix-block product `Y = A @ X` in pure NumPy using `np.bincount` (ZERO scipy!)."""
    k = int(X.shape[1])
    Y = np.empty((int(n_rows), k), dtype=np.float64)
    for j in range(k):
        Y[:, j] = np.bincount(rows, weights=vals * X[cols, j], minlength=int(n_rows))
    return Y


def randomized_svd_sparse_np(
    n_rows: int,
    n_cols: int,
    rows: np.ndarray,
    cols: np.ndarray,
    vals: np.ndarray,
    rank: int,
    *,
    oversample: int = 12,
    n_iter: int = 2,
    seed: int = 438000,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Deterministic pure-NumPy randomized truncated SVD of sparse COO matrix `A (n_rows x n_cols)`:
    returns `(U, s, Vt)` with shapes `(n_rows, rank)`, `(rank,)`, `(rank, n_cols)`.
    """
    rng = np.random.default_rng(int(seed))
    k = min(int(rank) + int(oversample), min(int(n_rows), int(n_cols)))
    Omega = rng.standard_normal((int(n_cols), k))
    Y = _sparse_matvec_block(n_rows, rows, cols, vals, Omega)
    Q, _ = np.linalg.qr(Y, mode="reduced")
    for _ in range(int(n_iter)):
        Z = _sparse_matvec_block(n_cols, cols, rows, vals, Q)
        Qz, _ = np.linalg.qr(Z, mode="reduced")
        Y = _sparse_matvec_block(n_rows, rows, cols, vals, Qz)
        Q, _ = np.linalg.qr(Y, mode="reduced")
    Bt = _sparse_matvec_block(n_cols, cols, rows, vals, Q)
    U_b, s, Vt = np.linalg.svd(Bt.T, full_matrices=False)
    U = Q @ U_b
    r = min(int(rank), len(s))
    return (
        np.ascontiguousarray(U[:, :r], dtype=np.float64),
        np.ascontiguousarray(s[:r], dtype=np.float64),
        np.ascontiguousarray(Vt[:r, :], dtype=np.float64),
    )


# ---------------------------------------------------------------------------
# Fast Vectorized Exact Modified Kneser-Ney 5-Gram Model (`MKN5Model`, ZERO scipy!)
# ---------------------------------------------------------------------------
class _SparseOrderTable:
    """Compact sorted CSR lookup table for one n-gram order (`np.searchsorted`, O(log N))."""

    __slots__ = ("ctx_keys", "starts", "ends", "lambdas", "next_toks", "p_add", "top_toks")

    def __init__(
        self,
        ctx_keys: np.ndarray,
        starts: np.ndarray,
        ends: np.ndarray,
        lambdas: np.ndarray,
        next_toks: np.ndarray,
        p_add: np.ndarray,
        top_toks: np.ndarray | None = None,
    ) -> None:
        self.ctx_keys = ctx_keys
        self.starts = starts
        self.ends = ends
        self.lambdas = lambdas
        self.next_toks = next_toks
        self.p_add = p_add
        self.top_toks = top_toks

    def lookup_idx(self, key: int) -> int:
        n = int(self.ctx_keys.shape[0])
        if n == 0:
            return -1
        pos = int(np.searchsorted(self.ctx_keys, np.uint64(key)))
        if pos < n and int(self.ctx_keys[pos]) == int(key):
            return pos
        return -1

    def get_prob_and_lam(self, ctx_idx: int, tok: int) -> tuple[float, float]:
        lam = float(self.lambdas[ctx_idx])
        s = int(self.starts[ctx_idx])
        e = int(self.ends[ctx_idx])
        sub = self.next_toks[s:e]
        pos = int(np.searchsorted(sub, np.int32(tok)))
        if pos < (e - s) and int(sub[pos]) == int(tok):
            return float(self.p_add[s + pos]), lam
        return 0.0, lam

    def has_next(self, ctx_idx: int, tok: int) -> bool:
        if ctx_idx < 0:
            return False
        s = int(self.starts[ctx_idx])
        e = int(self.ends[ctx_idx])
        sub = self.next_toks[s:e]
        pos = int(np.searchsorted(sub, np.int32(tok)))
        return pos < (e - s) and int(sub[pos]) == int(tok)


def _build_mkn_order_table(
    ctx_arr: np.ndarray,
    nxt_arr: np.ndarray,
    *,
    min_ctx_count: int = 1,
    compute_top_k: int = 0,
    discount_override: tuple[float, float, float] | None = None,
) -> _SparseOrderTable:
    """Vectorized pure-NumPy Modified Kneser-Ney table construction for one n-gram order."""
    _require(len(ctx_arr) == len(nxt_arr), "ctx_arr and nxt_arr length mismatch")
    if len(ctx_arr) == 0:
        empty_u64 = np.empty(0, dtype=np.uint64)
        empty_i64 = np.empty(0, dtype=np.int64)
        empty_i32 = np.empty(0, dtype=np.int32)
        empty_f64 = np.empty(0, dtype=np.float64)
        return _SparseOrderTable(empty_u64, empty_i64, empty_i64, empty_f64, empty_i32, empty_f64, None)

    order = np.lexsort((nxt_arr, ctx_arr))
    c_s = ctx_arr[order]
    n_s = nxt_arr[order]

    diff_pair = np.empty(len(c_s), dtype=bool)
    diff_pair[0] = True
    diff_pair[1:] = (c_s[1:] != c_s[:-1]) | (n_s[1:] != n_s[:-1])
    p_starts = np.flatnonzero(diff_pair)
    p_ends = np.empty_like(p_starts)
    p_ends[:-1] = p_starts[1:]
    p_ends[-1] = len(c_s)
    pair_cnts = (p_ends - p_starts).astype(np.int64)
    u_ctx = c_s[p_starts]
    u_nxt = n_s[p_starts].astype(np.int32)

    if discount_override is not None:
        D1, D2, D3p = discount_override
    else:
        n1_tot = float(np.sum(pair_cnts == 1))
        n2_tot = float(np.sum(pair_cnts == 2))
        n3_tot = float(np.sum(pair_cnts == 3))
        n4_tot = float(np.sum(pair_cnts == 4))
        Y = n1_tot / max(n1_tot + 2.0 * n2_tot, 1.0)
        D1 = float(np.clip(1.0 - 2.0 * Y * (n2_tot / max(n1_tot, 1.0)), 0.10, 0.95))
        D2 = float(np.clip(2.0 - 3.0 * Y * (n3_tot / max(n2_tot, 1.0)), 0.25, 1.75))
        D3p = float(np.clip(3.0 - 4.0 * Y * (n4_tot / max(n3_tot, 1.0)), 0.50, 2.50))

    diff_ctx = np.empty(len(u_ctx), dtype=bool)
    diff_ctx[0] = True
    diff_ctx[1:] = u_ctx[1:] != u_ctx[:-1]
    c_starts = np.flatnonzero(diff_ctx)
    c_ends = np.empty_like(c_starts)
    c_ends[:-1] = c_starts[1:]
    c_ends[-1] = len(u_ctx)
    ctx_keys = u_ctx[c_starts]

    ctx_totals = np.add.reduceat(pair_cnts, c_starts).astype(np.float64)
    c_eq1 = (pair_cnts == 1).astype(np.int64)
    c_eq2 = (pair_cnts == 2).astype(np.int64)
    c_ge3 = (pair_cnts >= 3).astype(np.int64)
    n1_ctx = np.add.reduceat(c_eq1, c_starts).astype(np.float64)
    n2_ctx = np.add.reduceat(c_eq2, c_starts).astype(np.float64)
    n3p_ctx = np.add.reduceat(c_ge3, c_starts).astype(np.float64)

    if int(min_ctx_count) > 1:
        keep_ctx = ctx_totals >= float(min_ctx_count)
        if not np.all(keep_ctx):
            keep_ids = np.flatnonzero(keep_ctx)
            lengths = c_ends[keep_ids] - c_starts[keep_ids]
            tot_kept = int(np.sum(lengths))
            new_nxt = np.empty(tot_kept, dtype=np.int32)
            new_cnt = np.empty(tot_kept, dtype=np.int64)
            new_starts = np.empty(len(keep_ids), dtype=np.int64)
            new_ends = np.empty(len(keep_ids), dtype=np.int64)
            pos = 0
            for i_out, cid in enumerate(keep_ids.tolist()):
                s0 = int(c_starts[cid])
                e0 = int(c_ends[cid])
                ln = e0 - s0
                new_starts[i_out] = pos
                new_ends[i_out] = pos + ln
                new_nxt[pos : pos + ln] = u_nxt[s0:e0]
                new_cnt[pos : pos + ln] = pair_cnts[s0:e0]
                pos += ln
            ctx_keys = ctx_keys[keep_ids]
            c_starts = new_starts
            c_ends = new_ends
            u_nxt = new_nxt
            pair_cnts = new_cnt
            ctx_totals = ctx_totals[keep_ids]
            n1_ctx = n1_ctx[keep_ids]
            n2_ctx = n2_ctx[keep_ids]
            n3p_ctx = n3p_ctx[keep_ids]

    discounts = np.where(pair_cnts == 1, D1, np.where(pair_cnts == 2, D2, D3p))
    ctx_lens = (c_ends - c_starts).astype(np.int64)
    pair_ctx_tot = np.repeat(ctx_totals, ctx_lens)
    p_add = np.maximum(pair_cnts.astype(np.float64) - discounts, 0.0) / np.maximum(pair_ctx_tot, 1.0)
    lambdas = (D1 * n1_ctx + D2 * n2_ctx + D3p * n3p_ctx) / np.maximum(ctx_totals, 1.0)
    lambdas = np.clip(lambdas, 1e-12, 1.0)

    top_toks: np.ndarray | None = None
    if int(compute_top_k) > 0 and len(ctx_keys) > 0:
        top_toks = np.empty_like(u_nxt)
        for ci in range(len(ctx_keys)):
            s0 = int(c_starts[ci])
            e0 = int(c_ends[ci])
            ln = e0 - s0
            if ln <= 1:
                top_toks[s0:e0] = u_nxt[s0:e0]
            else:
                ord_p = np.argsort(-p_add[s0:e0], kind="mergesort")
                top_toks[s0:e0] = u_nxt[s0:e0][ord_p]

    return _SparseOrderTable(
        ctx_keys=np.ascontiguousarray(ctx_keys, dtype=np.uint64),
        starts=np.ascontiguousarray(c_starts, dtype=np.int64),
        ends=np.ascontiguousarray(c_ends, dtype=np.int64),
        lambdas=np.ascontiguousarray(lambdas, dtype=np.float64),
        next_toks=np.ascontiguousarray(u_nxt, dtype=np.int32),
        p_add=np.ascontiguousarray(p_add, dtype=np.float64),
        top_toks=top_toks,
    )


class MKN5Model:
    """
    Exact Train-Only Modified Kneser-Ney 5-Gram Model (`sum_{v=0}^{V-1} P(v | h) == 1.0 +/- 1e-11`):
      - Exact O(|S_h|) full-vocabulary Boltzmann PoE partition-function computation.
    """

    def __init__(self, train_articles: Sequence[np.ndarray], vocab_size: int) -> None:
        self.V: int = int(vocab_size)
        _require(self.V < 65536, f"MKN5 bit-packing requires V < 65536, got {self.V}")

        c2_l, n2_l = [], []
        c3_l, n3_l = [], []
        c4_l, n4_l = [], []
        c5_pre_l, c5_last_l, n5_l = [], [], []
        uni_counts = np.zeros(self.V, dtype=np.int64)

        for art in train_articles:
            a = np.asarray(art, dtype=np.int64)
            L = int(len(a))
            if L == 0:
                continue
            uni_counts += np.bincount(a, minlength=self.V)
            if L >= 2:
                c2_l.append(a[:-1].astype(np.uint64))
                n2_l.append(a[1:].astype(np.int32))
            if L >= 3:
                c3_l.append((a[:-2].astype(np.uint64) << 16) | a[1:-1].astype(np.uint64))
                n3_l.append(a[2:].astype(np.int32))
            if L >= 4:
                c4_l.append(
                    (a[:-3].astype(np.uint64) << 32)
                    | (a[1:-2].astype(np.uint64) << 16)
                    | a[2:-1].astype(np.uint64)
                )
                n4_l.append(a[3:].astype(np.int32))
            if L >= 5:
                c5_pre_l.append(
                    (a[:-4].astype(np.uint64) << 32)
                    | (a[1:-3].astype(np.uint64) << 16)
                    | a[2:-2].astype(np.uint64)
                )
                c5_last_l.append(a[3:-1].astype(np.uint64))
                n5_l.append(a[4:].astype(np.int32))

        self.uni_counts: np.ndarray = uni_counts

        c2 = np.concatenate(c2_l) if c2_l else np.empty(0, dtype=np.uint64)
        n2 = np.concatenate(n2_l) if n2_l else np.empty(0, dtype=np.int32)
        self.t2 = _build_mkn_order_table(c2, n2, min_ctx_count=1, compute_top_k=72)

        cont_counts = np.bincount(self.t2.next_toks, minlength=self.V).astype(np.float64)
        eps_floor = 0.05
        p_kn1 = (cont_counts + eps_floor) / float(np.sum(cont_counts) + eps_floor * float(self.V))
        self.p_kn1: np.ndarray = np.ascontiguousarray(p_kn1, dtype=np.float64)
        self.top_uni_toks: np.ndarray = np.argsort(-self.p_kn1, kind="mergesort").astype(np.int32)

        c3 = np.concatenate(c3_l) if c3_l else np.empty(0, dtype=np.uint64)
        n3 = np.concatenate(n3_l) if n3_l else np.empty(0, dtype=np.int32)
        self.t3 = _build_mkn_order_table(c3, n3, min_ctx_count=1, compute_top_k=48)

        c4 = np.concatenate(c4_l) if c4_l else np.empty(0, dtype=np.uint64)
        n4 = np.concatenate(n4_l) if n4_l else np.empty(0, dtype=np.int32)
        self.t4 = _build_mkn_order_table(c4, n4, min_ctx_count=1, compute_top_k=32)

        if c5_pre_l and len(self.t4.ctx_keys) > 0:
            c5_pre = np.concatenate(c5_pre_l)
            c5_last = np.concatenate(c5_last_l)
            n5 = np.concatenate(n5_l)
            pre_idx = np.searchsorted(self.t4.ctx_keys, c5_pre)
            valid = (pre_idx < len(self.t4.ctx_keys)) & (
                self.t4.ctx_keys[np.minimum(pre_idx, len(self.t4.ctx_keys) - 1)] == c5_pre
            )
            c5_key = (pre_idx[valid].astype(np.uint64) << 16) | c5_last[valid]
            self.t5 = _build_mkn_order_table(c5_key, n5[valid], min_ctx_count=2, compute_top_k=24)
        else:
            self.t5 = _build_mkn_order_table(np.empty(0, dtype=np.uint64), np.empty(0, dtype=np.int32))

    def _resolve_context_indices(self, hist: Sequence[int]) -> tuple[int, int, int, int]:
        L = len(hist)
        i2 = i3 = i4 = i5 = -1
        if L >= 1:
            w1 = int(hist[-1])
            i2 = self.t2.lookup_idx(w1)
        if L >= 2:
            w2, w1 = int(hist[-2]), int(hist[-1])
            i3 = self.t3.lookup_idx((w2 << 16) | w1)
        if L >= 3:
            w3, w2, w1 = int(hist[-3]), int(hist[-2]), int(hist[-1])
            i4 = self.t4.lookup_idx((w3 << 32) | (w2 << 16) | w1)
        if L >= 4:
            w4, w3, w2, w1 = int(hist[-4]), int(hist[-3]), int(hist[-2]), int(hist[-1])
            pre4 = self.t4.lookup_idx((w4 << 32) | (w3 << 16) | w2)
            if pre4 >= 0:
                i5 = self.t5.lookup_idx((pre4 << 16) | w1)
        return i2, i3, i4, i5

    def prob_single(self, hist: Sequence[int], tok: int, ctx_ids: tuple[int, int, int, int] | None = None) -> float:
        i2, i3, i4, i5 = self._resolve_context_indices(hist) if ctx_ids is None else ctx_ids
        p = float(self.p_kn1[int(tok)])
        if i2 >= 0:
            p_add, lam = self.t2.get_prob_and_lam(i2, tok)
            p = p_add + lam * p
        if i3 >= 0:
            p_add, lam = self.t3.get_prob_and_lam(i3, tok)
            p = p_add + lam * p
        if i4 >= 0:
            p_add, lam = self.t4.get_prob_and_lam(i4, tok)
            p = p_add + lam * p
        if i5 >= 0:
            p_add, lam = self.t5.get_prob_and_lam(i5, tok)
            p = p_add + lam * p
        return p

    def has_bigram_support(self, i2: int, tok: int) -> bool:
        return self.t2.has_next(i2, tok)

    def candidate_shortlist(
        self,
        hist: Sequence[int],
        *,
        k_syn: int = 72,
        ctx_ids: tuple[int, int, int, int] | None = None,
    ) -> list[int]:
        i2, i3, i4, i5 = self._resolve_context_indices(hist) if ctx_ids is None else ctx_ids
        out: list[int] = []
        seen: set[int] = set()
        for tbl, idx, lim in ((self.t5, i5, 24), (self.t4, i4, 32), (self.t3, i3, 44), (self.t2, i2, k_syn)):
            if idx >= 0 and tbl.top_toks is not None:
                s0 = int(tbl.starts[idx])
                e0 = min(int(tbl.ends[idx]), s0 + int(lim))
                for t in tbl.top_toks[s0:e0].tolist():
                    if t not in seen:
                        seen.add(t)
                        out.append(t)
                        if len(out) >= int(k_syn):
                            return out
        for t in self.top_uni_toks[: int(k_syn)].tolist():
            if t not in seen:
                seen.add(t)
                out.append(t)
                if len(out) >= int(k_syn):
                    break
        return out

    def sparse_poe_nll_and_norm(
        self,
        hist: Sequence[int],
        target_tok: int,
        exp_phi: np.ndarray,
        z_uni: float,
        *,
        check_full_norm: bool = False,
    ) -> tuple[float, float, float]:
        i2, i3, i4, i5 = self._resolve_context_indices(hist)
        delta: dict[int, float] = {}
        lam_tot = 1.0
        for tbl, idx in ((self.t2, i2), (self.t3, i3), (self.t4, i4), (self.t5, i5)):
            if idx < 0:
                continue
            lam = float(tbl.lambdas[idx])
            lam_tot *= lam
            if delta:
                for k in list(delta.keys()):
                    delta[k] *= lam
            s0 = int(tbl.starts[idx])
            e0 = int(tbl.ends[idx])
            toks_s = tbl.next_toks[s0:e0]
            p_s = tbl.p_add[s0:e0]
            for j in range(e0 - s0):
                tj = int(toks_s[j])
                delta[tj] = delta.get(tj, 0.0) + float(p_s[j])

        z_h = lam_tot * float(z_uni)
        for tj, dp in delta.items():
            z_h += dp * float(exp_phi[tj])
        z_h = max(z_h, 1e-300)

        t_id = int(target_tok)
        p_mkn_t = lam_tot * float(self.p_kn1[t_id]) + delta.get(t_id, 0.0)
        p_mkn_t = max(p_mkn_t, 1e-300)
        p_poe_t = (p_mkn_t * float(exp_phi[t_id])) / z_h
        p_poe_t = max(p_poe_t, 1e-300)

        norm_err = 0.0
        if check_full_norm:
            p_full = lam_tot * self.p_kn1.copy()
            for tj, dp in delta.items():
                p_full[tj] += dp
            p_poe_full = (p_full * exp_phi) / float(np.sum(p_full * exp_phi))
            norm_err = max(
                abs(float(np.sum(p_full)) - 1.0),
                abs(float(np.sum(p_poe_full)) - 1.0),
                abs(float(np.sum(p_full * exp_phi)) - z_h) / max(z_h, 1.0),
            )

        return float(-math.log(p_poe_t)), float(-math.log(p_mkn_t)), float(norm_err)


# ---------------------------------------------------------------------------
# Exact Bijective Zero-Collision 6-Gram Exclusion Table (Pure NumPy!)
# ---------------------------------------------------------------------------
class Exact6GramTable:
    """Exact collision-free 6-gram membership via packed `(uint64, uint32)` keys (16 bits/token)."""

    def __init__(self, sequences: Sequence[np.ndarray]) -> None:
        h1_l: list[np.ndarray] = []
        h2_l: list[np.ndarray] = []
        for seq in sequences:
            a = np.asarray(seq, dtype=np.uint64)
            if len(a) >= 6:
                h1 = (a[:-5] << 48) | (a[1:-4] << 32) | (a[2:-3] << 16) | a[3:-2]
                h2 = ((a[4:-1] << 16) | a[5:]).astype(np.uint32)
                h1_l.append(h1)
                h2_l.append(h2)
        if not h1_l:
            self.h1 = np.empty(0, dtype=np.uint64)
            self.h2 = np.empty(0, dtype=np.uint32)
            return
        all_h1 = np.concatenate(h1_l)
        all_h2 = np.concatenate(h2_l)
        order = np.lexsort((all_h2, all_h1))
        s1 = all_h1[order]
        s2 = all_h2[order]
        uniq = np.empty(len(s1), dtype=bool)
        uniq[0] = True
        uniq[1:] = (s1[1:] != s1[:-1]) | (s2[1:] != s2[:-1])
        self.h1 = np.ascontiguousarray(s1[uniq], dtype=np.uint64)
        self.h2 = np.ascontiguousarray(s2[uniq], dtype=np.uint32)

    def contains_6gram(self, w0: int, w1: int, w2: int, w3: int, w4: int, w5: int) -> bool:
        n = int(self.h1.shape[0])
        if n == 0:
            return False
        k1 = np.uint64(
            ((int(w0) & 0xFFFF) << 48)
            | ((int(w1) & 0xFFFF) << 32)
            | ((int(w2) & 0xFFFF) << 16)
            | (int(w3) & 0xFFFF)
        )
        k2 = np.uint32(((int(w4) & 0xFFFF) << 16) | (int(w5) & 0xFFFF))
        lo = int(np.searchsorted(self.h1, k1, side="left"))
        if lo >= n or self.h1[lo] != k1:
            return False
        hi = int(np.searchsorted(self.h1, k1, side="right"))
        pos = int(np.searchsorted(self.h2[lo:hi], k2, side="left"))
        return (lo + pos) < hi and self.h2[lo + pos] == k2


# ---------------------------------------------------------------------------
# Train-Only Language Geometry Atlas (`TrainLanguageAtlas`)
# ---------------------------------------------------------------------------
class TrainLanguageAtlas:
    """Strictly Train-Only Pure-Physics Language Geometry Atlas (`Z_sem`, `H_L/H_R`, `MKN-5`, `6-grams`)."""

    def __init__(
        self,
        vocab: list[str],
        w2i: dict[str, int],
        unk_id: int,
        train_articles: Sequence[np.ndarray],
        cfg: VoiceConfig,
        *,
        corpus_name: str = "wikitext2",
        build_6grams: bool = True,
    ) -> None:
        t0 = time.perf_counter()
        self.corpus_name = str(corpus_name)
        self.cfg = cfg
        self.vocab: list[str] = list(vocab)
        self.w2i: dict[str, int] = dict(w2i)
        self.unk_id: int = int(unk_id)
        self.V: int = int(unk_id) + 1
        self.i2w: list[str] = list(vocab) + ["<unk>"]

        # 1. Exact train-only MKN-5 model
        self.mkn5 = MKN5Model(train_articles, self.V)
        self.uni_counts = self.mkn5.uni_counts

        # 2. Exact bijective train 6-gram exclusion table
        self.train_6grams = Exact6GramTable(train_articles) if build_6grams else Exact6GramTable([])

        # 3. Unsupervised train-IDF content weight alpha_content(w) in [0, 1]
        n_arts = max(len(train_articles), 1)
        doc_freq = np.zeros(self.V, dtype=np.int64)
        for art in train_articles:
            if len(art) > 0:
                doc_freq[np.unique(art)] += 1
        df_frac = doc_freq.astype(np.float64) / float(n_arts)
        idf = -np.log(np.maximum(df_frac, 1e-6))
        z_idf = float(cfg.alpha_idf_slope) * (idf - float(cfg.alpha_idf_center))
        alpha_c = 1.0 / (1.0 + np.exp(-np.clip(z_idf, -20.0, 20.0)))
        self.punct_ids: frozenset[int] = frozenset(self.w2i[p] for p in PUNCT_ALL if p in self.w2i)
        for pid in self.punct_ids:
            alpha_c[pid] = 0.0
        alpha_c[self.unk_id] = 0.0
        for wid, w in enumerate(self.vocab):
            if (not w.isalpha()) or (w in CONTRACTION_FRAGMENTS):
                alpha_c[wid] = 0.0
        self.alpha_content: np.ndarray = np.ascontiguousarray(alpha_c, dtype=np.float64)

        # Unsupervised frequency stability factor in [0, 1] (guards against rare count=3 SPPMI noise)
        freq_stab = np.minimum(1.0, np.log1p(self.uni_counts.astype(np.float64)) / math.log1p(45.0))
        self.freq_stability: np.ndarray = np.ascontiguousarray(freq_stab, dtype=np.float64)

        # Clean generation vocabulary mask (excludes contraction fragments & non-word noise)
        gen_ok = np.zeros(self.V, dtype=bool)
        mind_inject_ok = np.zeros(self.V, dtype=bool)
        for wid, w in enumerate(self.vocab):
            if w in CONTRACTION_FRAGMENTS:
                continue
            c = int(self.uni_counts[wid])
            if c >= int(cfg.min_gen_count):
                if w in (".", ",", ";") or _CLEAN_WORD_RE.match(w) is not None:
                    gen_ok[wid] = True
            if c >= int(cfg.min_mind_inject_count) and w.isalpha() and len(w) >= 3 and w not in CLOSED_CLASS_FUNCTION_WORDS:
                mind_inject_ok[wid] = True
        self.gen_allowed_mask: np.ndarray = gen_ok
        self.mind_inject_mask: np.ndarray = mind_inject_ok

        # 4. 64D SPPMI-SVD semantic sphere Z_sem (strictly train, symmetric window +-sppmi_window)
        win = int(cfg.sppmi_window)
        sem_rows_l, sem_cols_l, sem_w_l = [], [], []
        non_punct_mask = np.ones(self.V, dtype=bool)
        for pid in self.punct_ids:
            non_punct_mask[pid] = False
        non_punct_mask[self.unk_id] = False
        for art in train_articles:
            a = np.asarray(art, dtype=np.int64)
            a = a[non_punct_mask[a]]
            L = int(len(a))
            for d in range(1, win + 1):
                if L <= d:
                    break
                w_d = 1.0 / float(d)
                u = a[:-d]
                v = a[d:]
                sem_rows_l.append(u)
                sem_cols_l.append(v)
                sem_w_l.append(np.full(len(u), w_d, dtype=np.float64))
                sem_rows_l.append(v)
                sem_cols_l.append(u)
                sem_w_l.append(np.full(len(u), w_d, dtype=np.float64))

        s_r = np.concatenate(sem_rows_l)
        s_c = np.concatenate(sem_cols_l)
        s_w = np.concatenate(sem_w_l)
        s_key = (s_r.astype(np.uint64) << 16) | s_c.astype(np.uint64)
        ord_s = np.argsort(s_key)
        sk_s = s_key[ord_s]
        sw_s = s_w[ord_s]
        dif_s = np.empty(len(sk_s), dtype=bool)
        dif_s[0] = True
        dif_s[1:] = sk_s[1:] != sk_s[:-1]
        st_s = np.flatnonzero(dif_s)
        u_sk = sk_s[st_s]
        pair_w = np.add.reduceat(sw_s, st_s)
        ur = (u_sk >> 16).astype(np.int64)
        uc = (u_sk & 0xFFFF).astype(np.int64)
        row_sum = np.bincount(ur, weights=pair_w, minlength=self.V)
        tot_w = float(np.sum(pair_w))
        denom_s = np.maximum(row_sum[ur] * row_sum[uc], 1e-12)
        sppmi = np.log(np.maximum(pair_w * tot_w / denom_s, 1e-12)) - math.log(float(cfg.sppmi_shift))
        keep_s = sppmi > 0.0
        U_sem, s_sem, _ = randomized_svd_sparse_np(
            self.V,
            self.V,
            ur[keep_s],
            uc[keep_s],
            sppmi[keep_s],
            int(cfg.sem_dim),
            oversample=16,
            n_iter=2,
            seed=int(cfg.atlas_seed),
        )
        Z_raw = U_sem * np.sqrt(np.maximum(s_sem, 1e-12))[None, :]
        self.Z_sem: np.ndarray = np.ascontiguousarray(row_l2_normalize(Z_raw), dtype=np.float64)
        self.Z_sem[self.unk_id] = 0.0

        # 5. Unsupervised 24D Hankel Left/Right Spectral Syntax (directed bigram SPPMI SVD on S^{23})
        bi_r_l, bi_c_l = [], []
        for art in train_articles:
            a = np.asarray(art, dtype=np.int64)
            if len(a) >= 2:
                bi_r_l.append(a[:-1])
                bi_c_l.append(a[1:])
        br = np.concatenate(bi_r_l)
        bc = np.concatenate(bi_c_l)
        bk = (br.astype(np.uint64) << 16) | bc.astype(np.uint64)
        uk_b, cnt_b = np.unique(bk, return_counts=True)
        ur_b = (uk_b >> 16).astype(np.int64)
        uc_b = (uk_b & 0xFFFF).astype(np.int64)
        rs_b = np.bincount(ur_b, weights=cnt_b.astype(np.float64), minlength=self.V)
        cs_b = np.bincount(uc_b, weights=cnt_b.astype(np.float64), minlength=self.V)
        tot_b = float(np.sum(cnt_b))
        pmi_b = np.log(np.maximum(cnt_b.astype(np.float64) * tot_b / np.maximum(rs_b[ur_b] * cs_b[uc_b], 1e-12), 1e-12))
        keep_b = pmi_b > 0.0
        U_h, s_h, Vt_h = randomized_svd_sparse_np(
            self.V,
            self.V,
            ur_b[keep_b],
            uc_b[keep_b],
            pmi_b[keep_b],
            int(cfg.hankel_dim),
            oversample=10,
            n_iter=2,
            seed=int(cfg.atlas_seed) + 17,
        )
        self.H_L: np.ndarray = np.ascontiguousarray(row_l2_normalize(U_h), dtype=np.float64)
        self.H_R: np.ndarray = np.ascontiguousarray(row_l2_normalize(Vt_h.T), dtype=np.float64)
        self.s_hankel: np.ndarray = np.ascontiguousarray(s_h / max(float(s_h[0]), 1e-12), dtype=np.float64)

        # 6. Unsupervised Train-Only Main-Predicate Discovery (ZERO POS tagger!)
        # Two-pass anti-adverb filter: words that frequently immediately precede finite verbs/auxiliaries
        # (`also`, `later`, `then`, `still`, `often`, `never`) are pre-verbal modifiers, NOT finite verbs!
        subj_ids = np.array([self.w2i[w] for w in SUBJECT_PRONOUNS if w in self.w2i], dtype=np.int64)
        aux_ids_arr = np.array([self.w2i[w] for w in FINITE_AUXILIARIES if w in self.w2i], dtype=np.int64)
        closed_ids = frozenset(self.w2i[w] for w in CLOSED_CLASS_FUNCTION_WORDS if w in self.w2i)
        is_subj = np.zeros(self.V, dtype=bool)
        if len(subj_ids) > 0:
            is_subj[subj_ids] = True
        is_verb_like = np.zeros(self.V, dtype=bool)
        if len(aux_ids_arr) > 0:
            is_verb_like[aux_ids_arr] = True

        after_subj_cnt = np.bincount(bc[is_subj[br]], minlength=self.V).astype(np.float64)
        tot_after_subj = max(float(np.sum(after_subj_cnt)), 1.0)
        tot_uni = max(float(np.sum(self.uni_counts)), 1.0)
        pmi_pred = np.log(
            np.maximum(
                (after_subj_cnt / tot_after_subj) / np.maximum(self.uni_counts.astype(np.float64) / tot_uni, 1e-12),
                1e-12,
            )
        )
        raw_seed_ids = [
            wid for wid, w in enumerate(self.vocab)
            if (
                wid not in closed_ids
                and w.isalpha()
                and len(w) >= 3
                and after_subj_cnt[wid] >= float(cfg.pred_min_count)
                and pmi_pred[wid] >= float(cfg.pred_pmi_thresh)
            )
        ]
        if raw_seed_ids:
            is_verb_like[np.array(raw_seed_ids, dtype=np.int64)] = True
        before_verb_cnt = np.bincount(br[is_verb_like[bc]], minlength=self.V).astype(np.float64)
        p_right_verb = before_verb_cnt / np.maximum(self.uni_counts.astype(np.float64), 1.0)

        seed_pred_ids = [
            wid for wid in raw_seed_ids
            if p_right_verb[wid] <= float(cfg.pred_max_right_verb_prob)
        ]
        pred_set: set[int] = set(seed_pred_ids)
        if len(seed_pred_ids) >= 5:
            pred_proto = np.mean(self.H_R[np.array(seed_pred_ids, dtype=np.int64)], axis=0)
            pn = float(np.linalg.norm(pred_proto))
            if pn > 1e-12:
                pred_proto = pred_proto / pn
                h_cos = self.H_R @ pred_proto
                for wid, w in enumerate(self.vocab):
                    if (
                        wid not in closed_ids
                        and w.isalpha()
                        and len(w) >= 3
                        and int(self.uni_counts[wid]) >= 12
                        and p_right_verb[wid] <= float(cfg.pred_max_right_verb_prob)
                        and float(h_cos[wid]) >= float(cfg.pred_hankel_cos_thresh)
                    ):
                        pred_set.add(wid)
        self.unsupervised_predicate_ids: frozenset[int] = frozenset(pred_set)
        self.n_unsupervised_predicates: int = len(pred_set)

        # Pre-index closed-class gauge sets
        self.period_id: int = int(self.w2i.get(".", -1))
        self.comma_id: int = int(self.w2i.get(",", -1))
        self.semicolon_id: int = int(self.w2i.get(";", -1))
        self.det_ids: frozenset[int] = frozenset(self.w2i[w] for w in DETERMINERS if w in self.w2i)
        self.prep_ids: frozenset[int] = frozenset(self.w2i[w] for w in PREPOSITIONS if w in self.w2i)
        self.coord_ids: frozenset[int] = frozenset(self.w2i[w] for w in COORDINATORS if w in self.w2i)
        self.subord_ids: frozenset[int] = frozenset(self.w2i[w] for w in SUBORDINATORS if w in self.w2i)
        self.fin_aux_ids: frozenset[int] = frozenset(self.w2i[w] for w in FINITE_AUXILIARIES if w in self.w2i)
        self.nonfin_aux_ids: frozenset[int] = frozenset(self.w2i[w] for w in NONFINITE_AUXILIARIES if w in self.w2i)
        self.all_aux_ids: frozenset[int] = self.fin_aux_ids | self.nonfin_aux_ids
        self.bad_end_ids: frozenset[int] = frozenset(self.w2i[w] for w in BAD_SENT_END if w in self.w2i)
        self.punct_mid_ids: frozenset[int] = frozenset(self.w2i[w] for w in PUNCT_MID if w in self.w2i)
        self.build_s: float = round(time.perf_counter() - t0, 3)

    def encode_tokens_to_ids(self, toks: Sequence[str]) -> np.ndarray:
        return np.array([self.w2i.get(w, self.unk_id) for w in toks], dtype=np.int32)

    def ear_encode_ids(self, tok_ids: Sequence[int]) -> np.ndarray:
        """Pure-physics `EAR` projection onto `S^{63}`: `normalize(sum_w alpha_content(w) * Z_sem[w])`."""
        arr = np.asarray(tok_ids, dtype=np.int64)
        if len(arr) == 0:
            return np.zeros(self.cfg.sem_dim, dtype=np.float64)
        valid = (arr >= 0) & (arr < self.V) & (arr != self.unk_id)
        arr = arr[valid]
        if len(arr) == 0:
            return np.zeros(self.cfg.sem_dim, dtype=np.float64)
        w = self.alpha_content[arr] * self.freq_stability[arr]
        if float(np.sum(w)) <= 1e-6:
            w = np.ones(len(arr), dtype=np.float64)
        vec = w @ self.Z_sem[arr]
        vn = float(np.linalg.norm(vec))
        if vn <= 1e-12:
            return np.zeros(self.cfg.sem_dim, dtype=np.float64)
        return np.ascontiguousarray(vec / vn, dtype=np.float64)

    def ear_encode_tokens(self, toks: Sequence[str]) -> np.ndarray:
        return self.ear_encode_ids(self.encode_tokens_to_ids(toks))


# ---------------------------------------------------------------------------
# Clause-Charge Conservation Gauge (`ClauseChargeGauge`, Q_clause in {0, 1})
# ---------------------------------------------------------------------------
ClauseState = tuple[int, int, int, int, int, int, int]


class ClauseChargeGauge:
    """
    Pure-Physics Clause-Charge Gauge (`Q_clause in {0, 1}`) enforcing finite predicate closure,
    auxiliary complement completion, subordinate-clause closure, and zero pivot-splicing.
    """

    def __init__(self, atlas: TrainLanguageAtlas) -> None:
        self.atlas = atlas

    def initial_state(self, prefix_ids: Sequence[int]) -> ClauseState:
        st: ClauseState = (0, 0, 0, 0, 0, 0, 0)
        prev = self.atlas.period_id
        for tid in prefix_ids:
            ok, st2 = self.transition(st, int(tid), prev, cur_len=1, min_len=10, max_len=24, strict_prefix=True)
            st = st2 if ok else st
            prev = int(tid)
        return st

    def transition(
        self,
        state: ClauseState,
        tok: int,
        prev_tok: int,
        *,
        cur_len: int,
        min_len: int,
        max_len: int,
        strict_prefix: bool = False,
    ) -> tuple[bool, ClauseState]:
        a = self.atlas
        q_pred, sub_st, aux_open, comma_cnt, since_p, prev_fin, fin_cnt = state
        t = int(tok)
        p = int(prev_tok)

        if (not strict_prefix) and t == p:
            return False, state

        if t == a.period_id:
            if strict_prefix:
                return True, (0, 0, 0, 0, 0, 0, 0)
            if cur_len < int(min_len):
                return False, state
            if q_pred == 0:
                return False, state
            if sub_st != 0 or aux_open != 0:
                return False, state
            if p in a.bad_end_ids or p in a.punct_mid_ids or p == a.period_id:
                return False, state
            return True, (q_pred, 0, 0, comma_cnt, 0, 0, fin_cnt)

        if t in a.punct_mid_ids:
            if strict_prefix:
                return True, (q_pred, sub_st, 0, comma_cnt + 1, 0, 0, fin_cnt)
            if cur_len < 3 or since_p < 4 or comma_cnt >= 2:
                return False, state
            if p in a.bad_end_ids or p in a.punct_mid_ids or p == a.period_id:
                return False, state
            if aux_open != 0:
                return False, state
            return True, (q_pred, sub_st, 0, comma_cnt + 1, 0, 0, fin_cnt)

        if not strict_prefix:
            if p in a.det_ids and (t in a.det_ids or t in a.coord_ids or t in a.subord_ids or t in a.prep_ids):
                return False, state
            if p in a.coord_ids and (t in a.coord_ids or t in a.punct_mid_ids):
                return False, state
            if p in a.subord_ids and (t in a.subord_ids or t in a.coord_ids or t in a.punct_mid_ids):
                return False, state
            if p in a.prep_ids and (t in a.coord_ids or t in a.fin_aux_ids):
                return False, state

        is_fin_aux = t in a.fin_aux_ids
        is_nonfin_aux = t in a.nonfin_aux_ids
        is_main_pred = t in a.unsupervised_predicate_ids
        is_subord = t in a.subord_ids
        is_coord = t in a.coord_ids

        if (not strict_prefix) and prev_fin == 1 and (is_fin_aux or (is_main_pred and aux_open == 0)):
            return False, state

        if (not strict_prefix) and is_subord and (cur_len >= int(max_len) - 6 or sub_st != 0):
            return False, state

        new_q = q_pred
        new_sub = sub_st
        new_aux = aux_open
        new_prev_fin = 0
        new_fin_cnt = fin_cnt

        if is_subord:
            new_sub = 1
            new_aux = 0
            new_fin_cnt = 0
        elif is_fin_aux:
            # Strict Q_clause in {0, 1}: forbid a second finite verb inside the same clause!
            if (not strict_prefix) and fin_cnt >= 1 and sub_st != 1:
                return False, state
            new_q = 1
            new_aux = 1
            new_prev_fin = 1
            new_fin_cnt = 1
            if sub_st == 1:
                new_sub = 2
        elif is_nonfin_aux:
            new_aux = 1
            new_prev_fin = 0
        elif is_main_pred:
            if aux_open == 1:
                # Compound verb complex (`was discovered`, `has been found`) -> still Q_clause = 1!
                new_q = 1
                new_aux = 0
                new_prev_fin = 0
                if sub_st == 1:
                    new_sub = 2
            else:
                if (not strict_prefix) and fin_cnt >= 1 and sub_st != 1:
                    return False, state
                new_q = 1
                new_aux = 0
                new_prev_fin = 1
                new_fin_cnt = 1
                if sub_st == 1:
                    new_sub = 2
        else:
            if aux_open == 1 and t not in a.det_ids and t not in a.prep_ids and t not in a.coord_ids:
                new_aux = 0
            if sub_st == 2 and t not in a.bad_end_ids:
                new_sub = 0
            if is_coord and fin_cnt >= 1:
                # Coordinator (`and/but/or`) opens a fresh coordinated clause cleanly!
                new_fin_cnt = 0
            elif t == a.semicolon_id and fin_cnt >= 1:
                new_fin_cnt = 0
            elif t == a.w2i.get("that", -1) and cur_len >= 4 and fin_cnt >= 1:
                # Relative/complementizer `that` opens a fresh subordinate clause!
                new_sub = 1
                new_fin_cnt = 0

        return True, (new_q, new_sub, new_aux, comma_cnt, since_p + 1, new_prev_fin, new_fin_cnt)


# ---------------------------------------------------------------------------
# Pure-Physics Mind-Driven Fluent Speech Composer (`LivingMindVoice`)
# ---------------------------------------------------------------------------
class LivingMindVoice:
    """
    Unified Boltzmann Product-of-Experts (`E_mind + E_syntax + E_hankel - E_pauli`) +
    `ClauseChargeGauge` Geodesic Sentence Beam driven directly by live `LivingMindS7Body` +
    `MetriplecticGaugeWireS7` + `FoldCoreArchive` states (ZERO templates, ZERO NNs, ZERO `scipy`!).
    """

    def __init__(self, atlas: TrainLanguageAtlas, cfg: VoiceConfig | None = None) -> None:
        self.atlas = atlas
        self.cfg = atlas.cfg if cfg is None else cfg
        self.gauge = ClauseChargeGauge(atlas)
        self._mind_inject_float = np.where(atlas.mind_inject_mask, 0.0, -1e9)

    def compute_mind_field(
        self,
        *,
        y_out: np.ndarray | None = None,
        U_mind: np.ndarray | None = None,
        z_work: np.ndarray | None = None,
        beta_dip_scale: float = 1.0,
        beta_sub_scale: float = 1.0,
        beta_wire_scale: float = 1.0,
    ) -> np.ndarray:
        """
        Compute pure-physics semantic potential `Phi_mind(w)` over the entire vocabulary `V`
        strictly from live `LivingMindS7Body` (`y_out`, unfolded slab basis `U_mind`) and
        `MetriplecticGaugeWireS7` (`z_work`) states — ZERO access to ground-truth article text!
        """
        cfg = self.cfg
        Z = self.atlas.Z_sem
        phi = np.zeros(self.atlas.V, dtype=np.float64)
        has_signal = False

        if y_out is not None:
            yv = np.asarray(y_out, dtype=np.float64).ravel()
            yn = float(np.linalg.norm(yv))
            if yn > 1e-12:
                # Centered against topic baseline: rewards on-topic words AND repels off-topic WT2 salad!
                phi += (float(cfg.beta_mind_dip) * float(beta_dip_scale)) * ((Z @ (yv / yn)) - float(cfg.mind_topic_center))
                has_signal = True

        if U_mind is not None:
            Um = np.asarray(U_mind, dtype=np.float64)
            if Um.ndim == 2 and Um.shape[0] == Z.shape[1] and Um.shape[1] > 0:
                proj = Z @ Um
                phi += (float(cfg.beta_mind_sub) * float(beta_sub_scale)) * (np.sum(proj * proj, axis=1) - float(cfg.mind_sub_center))
                has_signal = True

        if z_work is not None:
            zv = np.asarray(z_work, dtype=np.float64).ravel()
            zn = float(np.linalg.norm(zv))
            if zn > 1e-12:
                phi += (float(cfg.beta_mind_wire) * float(beta_wire_scale)) * ((Z @ (zv / zn)) - float(cfg.mind_topic_center))
                has_signal = True

        if not has_signal:
            return phi
        return np.ascontiguousarray(self.atlas.alpha_content * self.atlas.freq_stability * phi, dtype=np.float64)

    def _top_mind_candidates(self, phi_mind: np.ndarray, k_mind: int) -> list[int]:
        if int(k_mind) <= 0 or float(np.max(np.abs(phi_mind))) <= 1e-12:
            return []
        masked = phi_mind + self._mind_inject_float
        k_use = min(int(k_mind), int(self.atlas.V))
        idx = np.argpartition(-masked, k_use - 1)[:k_use]
        idx = idx[np.argsort(-masked[idx], kind="mergesort")]
        return [int(t) for t in idx.tolist() if self.atlas.mind_inject_mask[int(t)]]

    def compose_sentence(
        self,
        prefix_tokens: Sequence[str],
        phi_mind: np.ndarray,
        *,
        thought_dir: np.ndarray | None = None,
        source_6grams: Exact6GramTable | None = None,
        passage_content_counts: dict[int, int] | None = None,
        passage_bigrams: set[tuple[int, int]] | None = None,
        used_openers: set[int] | None = None,
        enable_clause_charge: bool = True,
        enable_pauli: bool = True,
        enable_hankel: bool = True,
        beam_width: int | None = None,
        min_len: int | None = None,
        max_len: int | None = None,
        seed_tiebreak: int = 0,
    ) -> list[str]:
        """
        Compose one fluent English sentence word-by-word via deterministic Boltzmann PoE geodesic
        beam search minimizing `E_total = -(E_syntax + E_mind + E_hankel + E_global) + E_pauli`,
        enforcing `ClauseChargeGauge` legality and exact `0.0%` verbatim 6-gram anti-copy exclusion.
        """
        a = self.atlas
        cfg = self.cfg
        B = int(cfg.beam_width if beam_width is None else beam_width)
        mn = int(cfg.min_sent_len if min_len is None else min_len)
        mx = int(cfg.max_sent_len if max_len is None else max_len)
        beta_syn = float(cfg.beta_syn)
        beta_h = float(cfg.beta_hankel) if enable_hankel else 0.0
        p_sent = float(cfg.pauli_sent_repeat) if enable_pauli else 0.0
        p_pass = float(cfg.pauli_passage_repeat) if enable_pauli else 0.0
        p_open = float(cfg.pauli_opener_repeat) if enable_pauli else 0.0
        p_bi = float(cfg.pauli_bigram_repeat) if enable_pauli else 0.0
        p_counts = {} if passage_content_counts is None else passage_content_counts
        p_bigrams = set() if passage_bigrams is None else passage_bigrams
        openers = set() if used_openers is None else used_openers
        hk_min = float(cfg.mind_min_bigram_or_hankel)
        ungram_damp = float(cfg.mind_ungrammatical_damp)

        # Global sentence-field thought direction (strictly from live Mind `y_out`/`z_work`; 0 when severed!)
        t_dir: np.ndarray | None = None
        gamma_align = 0.0
        if thought_dir is not None:
            tv = np.asarray(thought_dir, dtype=np.float64).ravel()
            tn = float(np.linalg.norm(tv))
            if tn > 1e-12:
                t_dir = tv / tn
                gamma_align = float(cfg.gamma_sent_align)

        pref_ids = [int(a.w2i.get(w.lower(), a.unk_id)) for w in prefix_tokens]
        pref_ids = [t for t in pref_ids if t != a.unk_id and a.gen_allowed_mask[t]]
        init_hist = [a.period_id] + pref_ids
        init_clause = self.gauge.initial_state(pref_ids)
        init_len = len(pref_ids)
        if mn < init_len + 6:
            mn = init_len + 6
        if mx < mn + 4:
            mx = mn + 4

        top_mind = self._top_mind_candidates(phi_mind, int(cfg.cand_k_mind))
        period_id = a.period_id

        init_sc_counts: dict[int, int] = {}
        init_z_sum = np.zeros(a.cfg.sem_dim, dtype=np.float64)
        for t in pref_ids:
            if float(a.alpha_content[t]) > 0.30:
                init_sc_counts[t] = init_sc_counts.get(t, 0) + 1
        init_bi: set[tuple[int, int]] = set()
        for j in range(1, len(pref_ids)):
            init_bi.add((pref_ids[j - 1], pref_ids[j]))

        # Beam element: (rank_score, tok_score, hist, clause_st, sc_cnt, s_bi, z_sum, done)
        beam: list[tuple[float, float, list[int], ClauseState, dict[int, int], set[tuple[int, int]], np.ndarray, bool]] = [
            (0.0, 0.0, init_hist, init_clause, init_sc_counts, init_bi, init_z_sum, False)
        ]
        completed: list[tuple[float, list[int]]] = []

        rng_tb = np.random.default_rng(int(seed_tiebreak) & 0xFFFFFFFF)
        tie_eps = rng_tb.uniform(-1e-6, 1e-6, size=a.V) if seed_tiebreak != 0 else np.zeros(a.V, dtype=np.float64)

        for _step in range(mx - init_len + 1):
            next_beam: list[tuple[float, float, list[int], ClauseState, dict[int, int], set[tuple[int, int]], np.ndarray, bool]] = []
            for _rk, sc, hist, c_st, sc_cnt, s_bi, z_sum, done in beam:
                if done:
                    g_bonus = 0.0
                    if t_dir is not None:
                        zn = float(np.linalg.norm(z_sum))
                        if zn > 1e-12:
                            g_bonus = gamma_align * float(np.dot(z_sum / zn, t_dir))
                    completed.append((sc / max(float(len(hist) - 1), 1.0) + g_bonus, hist))
                    continue
                cur_len = len(hist) - 1
                prev_tok = hist[-1]
                ctx_ids = a.mkn5._resolve_context_indices(hist)
                i2 = ctx_ids[0]

                cands = a.mkn5.candidate_shortlist(hist, k_syn=int(cfg.cand_k_syn), ctx_ids=ctx_ids)
                cand_set = set(cands)
                hl_vec_raw = a.H_L[prev_tok] * a.s_hankel
                for t in top_mind:
                    if t not in cand_set:
                        if a.mkn5.has_bigram_support(i2, t) or float(np.dot(hl_vec_raw, a.H_R[t])) >= hk_min:
                            cand_set.add(t)
                            cands.append(t)
                if cur_len >= mn and period_id not in cand_set:
                    cands.append(period_id)

                hl_vec = hl_vec_raw if beta_h > 0.0 else None
                h_len = len(hist)
                sent_only_len = h_len - 1

                for tok in cands:
                    if not a.gen_allowed_mask[tok]:
                        continue
                    if tok == period_id and cur_len < mn:
                        continue
                    if cur_len >= mx and tok != period_id:
                        continue

                    if enable_clause_charge:
                        legal, new_cst = self.gauge.transition(
                            c_st,
                            tok,
                            prev_tok,
                            cur_len=cur_len,
                            min_len=mn,
                            max_len=mx,
                        )
                        if not legal:
                            continue
                    else:
                        if tok == period_id and cur_len < mn:
                            continue
                        new_cst = c_st

                    if enable_pauli and sent_only_len >= 5:
                        w0, w1, w2, w3, w4 = hist[-5], hist[-4], hist[-3], hist[-2], hist[-1]
                        if a.train_6grams.contains_6gram(w0, w1, w2, w3, w4, tok):
                            continue
                        if source_6grams is not None and source_6grams.contains_6gram(w0, w1, w2, w3, w4, tok):
                            continue

                    p_syn = a.mkn5.prob_single(hist, tok, ctx_ids=ctx_ids)
                    e_syn = beta_syn * math.log(max(p_syn, 1e-15))
                    hk_val = float(np.dot(hl_vec_raw, a.H_R[tok]))
                    e_hank = beta_h * hk_val if hl_vec is not None else 0.0

                    has_bi = a.mkn5.has_bigram_support(i2, tok)
                    e_mind = float(phi_mind[tok])
                    if e_mind > 0.0 and (not has_bi):
                        gate_g = 1.0 if hk_val >= (hk_min + 0.14) else ungram_damp
                        e_mind *= gate_g

                    e_pauli = 0.0
                    if enable_pauli:
                        ac = float(a.alpha_content[tok])
                        if ac > 0.25:
                            c_in_s = sc_cnt.get(tok, 0)
                            if c_in_s > 0:
                                e_pauli += p_sent * float(c_in_s) * ac
                            c_in_p = p_counts.get(tok, 0)
                            if c_in_p > 0:
                                e_pauli += p_pass * float(c_in_p) * ac
                        if cur_len == 0 and tok in openers:
                            e_pauli += p_open
                        pair = (prev_tok, tok)
                        if pair in s_bi or pair in p_bigrams:
                            e_pauli += p_bi
                        if h_len >= 3 and tok == hist[-2]:
                            e_pauli += 4.5

                    e_close = 0.0
                    if enable_clause_charge and tok == period_id:
                        e_close = 1.2 + 0.18 * float(cur_len - mn)
                    elif enable_clause_charge and c_st[0] == 0 and new_cst[0] == 1:
                        e_close = 0.70

                    new_sc = sc + e_syn + e_mind + e_hank + e_close - e_pauli + float(tie_eps[tok])
                    new_hist = hist + [tok]
                    new_done = tok == period_id

                    # Update running novel sentence content-vector on S^{63} (for global thought alignment!)
                    w_c = float(a.alpha_content[tok] * a.freq_stability[tok])
                    if w_c > 0.15 and tok != period_id:
                        new_z_sum = z_sum + w_c * a.Z_sem[tok]
                    else:
                        new_z_sum = z_sum

                    g_bonus = 0.0
                    if t_dir is not None:
                        zn = float(np.linalg.norm(new_z_sum))
                        if zn > 1e-12:
                            g_bonus = gamma_align * float(np.dot(new_z_sum / zn, t_dir))
                        else:
                            # Mild penalty for pure-boilerplate zero-content sequences when Mind is active!
                            g_bonus = -0.35 * gamma_align

                    new_len_f = max(float(len(new_hist) - 1), 1.0)
                    rank_sc = (new_sc / new_len_f) + g_bonus

                    if new_done:
                        completed.append((rank_sc, new_hist))
                    else:
                        new_sc_cnt = sc_cnt
                        if float(a.alpha_content[tok]) > 0.25:
                            new_sc_cnt = dict(sc_cnt)
                            new_sc_cnt[tok] = new_sc_cnt.get(tok, 0) + 1
                        new_bi = s_bi
                        if len(hist) >= 2:
                            new_bi = set(s_bi)
                            new_bi.add((prev_tok, tok))
                        next_beam.append((rank_sc, new_sc, new_hist, new_cst, new_sc_cnt, new_bi, new_z_sum, False))

            if not next_beam:
                break
            next_beam.sort(key=lambda item: item[0], reverse=True)
            pruned: list[tuple[float, float, list[int], ClauseState, dict[int, int], set[tuple[int, int]], np.ndarray, bool]] = []
            seen_tail: set[tuple[int, ...]] = set()
            for item in next_beam:
                tail = tuple(item[2][-3:])
                if tail in seen_tail and len(next_beam) > B:
                    continue
                seen_tail.add(tail)
                pruned.append(item)
                if len(pruned) >= B:
                    break
            beam = pruned
            if len(completed) >= B * 2:
                break

        if completed:
            completed.sort(key=lambda x: x[0], reverse=True)
            best_ids = completed[0][1][1:]
            return [a.i2w[t] for t in best_ids]

        if beam:
            beam.sort(key=lambda item: item[0], reverse=True)
            best_ids = list(beam[0][2][1:])
            if enable_clause_charge:
                while len(best_ids) > max(init_len + 2, 4) and best_ids[-1] in (a.bad_end_ids | a.punct_mid_ids):
                    best_ids.pop()
            if not best_ids or best_ids[-1] != period_id:
                best_ids.append(period_id)
            return [a.i2w[t] for t in best_ids]

        return list(prefix_tokens) + ["."]

    def compose_multi_sentence_passage(
        self,
        cue_tokens: Sequence[str],
        mind_fields_per_sentence: Sequence[np.ndarray],
        *,
        thought_dirs_per_sentence: Sequence[np.ndarray | None] | None = None,
        source_6grams: Exact6GramTable | None = None,
        enable_clause_charge: bool = True,
        enable_pauli: bool = True,
        enable_hankel: bool = True,
        seed_base: int = 0,
    ) -> list[list[str]]:
        """Compose a multi-sentence English passage cleanly tracking cross-sentence Pauli history."""
        a = self.atlas
        passage_counts: dict[int, int] = {}
        passage_bigrams: set[tuple[int, int]] = set()
        used_openers: set[int] = set()
        sentences: list[list[str]] = []

        for s_idx, phi in enumerate(mind_fields_per_sentence):
            pref = list(cue_tokens) if s_idx == 0 else []
            t_dir = thought_dirs_per_sentence[s_idx] if thought_dirs_per_sentence is not None else None
            sent = self.compose_sentence(
                pref,
                phi,
                thought_dir=t_dir,
                source_6grams=source_6grams,
                passage_content_counts=passage_counts,
                passage_bigrams=passage_bigrams,
                used_openers=used_openers,
                enable_clause_charge=enable_clause_charge,
                enable_pauli=enable_pauli,
                enable_hankel=enable_hankel,
                seed_tiebreak=int(seed_base) * 31 + s_idx + 1,
            )
            sentences.append(sent)
            s_ids = a.encode_tokens_to_ids(sent).tolist()
            if s_ids and s_ids[0] != a.unk_id:
                used_openers.add(s_ids[0])
            for t in s_ids:
                if t != a.unk_id and float(a.alpha_content[t]) > 0.25:
                    passage_counts[t] = passage_counts.get(t, 0) + 1
            for j in range(1, len(s_ids)):
                passage_bigrams.add((s_ids[j - 1], s_ids[j]))

        return sentences


# ---------------------------------------------------------------------------
# Clean Cue Extraction, Detokenizer & Independent Prose Quality Auditor
# ---------------------------------------------------------------------------
def extract_clean_opening_cue(toks: Sequence[str], atlas: TrainLanguageAtlas, target_words: int = 4) -> list[str]:
    """
    Extract a clean, grammatical 3–5 word opening cue from a held-out article (stripping
    parentheticals and never starting with a bare auxiliary/verb or punctuation).
    """
    clean: list[str] = []
    in_paren = 0
    bad_start = ALL_AUXILIARIES | PUNCT_ALL | COORDINATORS | CONTRACTION_FRAGMENTS
    for w in toks[:60]:
        wl = w.lower()
        if wl == "(":
            in_paren += 1
            continue
        if wl == ")":
            in_paren = max(0, in_paren - 1)
            continue
        if in_paren > 0:
            continue
        if wl == ".":
            if len(clean) >= 3:
                break
            clean.clear()
            continue
        if wl in CONTRACTION_FRAGMENTS:
            continue
        tid = atlas.w2i.get(wl, atlas.unk_id)
        if tid != atlas.unk_id and atlas.gen_allowed_mask[tid]:
            if not clean and (wl in bad_start or tid in atlas.unsupervised_predicate_ids):
                continue
            if wl in (",", ";") and (not clean or clean[-1] in (",", ";")):
                continue
            clean.append(wl)
        elif not clean:
            continue
        else:
            # Stop contiguous phrase if we already have >= 3 good words before an OOV proper noun
            if len(clean) >= 3:
                break
        if len(clean) >= int(target_words):
            break
    cue = clean[: int(target_words)]
    while len(cue) > 2 and cue[-1] in (",", ";"):
        cue.pop()
    return cue if len(cue) >= 2 else ["the", "history", "of"]


def format_english_passage(sentences: Sequence[Sequence[str]]) -> str:
    """Render token lists into clean readable English sentences (proper capitalization & spacing)."""
    rendered: list[str] = []
    for sent in sentences:
        if not sent:
            continue
        out_parts: list[str] = []
        for idx, tok in enumerate(sent):
            w = tok.capitalize() if idx == 0 else tok
            if tok in (".", ",", ";", ":", "!", "?") and out_parts:
                out_parts[-1] = out_parts[-1] + tok
            else:
                out_parts.append(w)
        rendered.append(" ".join(out_parts))
    return " ".join(rendered)


def audit_generated_prose(
    sentences: Sequence[Sequence[str]],
    atlas: TrainLanguageAtlas,
    *,
    prompt_tokens: Sequence[str] = (),
    source_6grams: Exact6GramTable | None = None,
    target_vec: np.ndarray | None = None,
) -> dict[str, float]:
    """Independent quantitative audit of generated multi-sentence English prose."""
    all_toks = [t.lower() for s in sentences for t in s]
    all_ids = atlas.encode_tokens_to_ids(all_toks).tolist()
    n_tok = len(all_ids)

    n_6 = 0
    copy_tr = 0
    copy_src = 0
    for s in sentences:
        s_ids = atlas.encode_tokens_to_ids([w.lower() for w in s]).tolist()
        for j in range(len(s_ids) - 5):
            n_6 += 1
            w0, w1, w2, w3, w4, w5 = s_ids[j : j + 6]
            if atlas.train_6grams.contains_6gram(w0, w1, w2, w3, w4, w5):
                copy_tr += 1
            if source_6grams is not None and source_6grams.contains_6gram(w0, w1, w2, w3, w4, w5):
                copy_src += 1
    v6_train = float(copy_tr) / float(max(n_6, 1))
    v6_source = float(copy_src) / float(max(n_6, 1))

    n_4 = max(n_tok - 3, 0)
    if n_4 > 0:
        g4 = [tuple(all_ids[j : j + 4]) for j in range(n_4)]
        rep_4 = 1.0 - float(len(set(g4))) / float(n_4)
    else:
        rep_4 = 0.0

    n_3 = max(n_tok - 2, 0)
    if n_3 > 0:
        g3 = [tuple(all_ids[j : j + 3]) for j in range(n_3)]
        dist_3 = float(len(set(g3))) / float(n_3)
    else:
        dist_3 = 1.0

    n_s = max(len(sentences), 1)
    pred_ok = 0
    pivot_bad = 0
    unclosed_bad = 0
    for s in sentences:
        s_ids = atlas.encode_tokens_to_ids([w.lower() for w in s]).tolist()
        body_ids = [t for t in s_ids if t != atlas.period_id]
        has_p = any((t in atlas.unsupervised_predicate_ids or t in atlas.fin_aux_ids) for t in body_ids)
        if has_p:
            pred_ok += 1
        has_splice = False
        clause_has_fin = False
        aux_active = False
        that_id = atlas.w2i.get("that", -1)
        for j, cur_t in enumerate(body_ids):
            if cur_t in atlas.coord_ids or cur_t in atlas.subord_ids or cur_t == atlas.semicolon_id or (cur_t == that_id and j >= 3):
                clause_has_fin = False
                aux_active = False
                continue
            if cur_t in atlas.fin_aux_ids:
                if clause_has_fin:
                    has_splice = True
                    break
                clause_has_fin = True
                aux_active = True
            elif cur_t in atlas.nonfin_aux_ids:
                aux_active = True
            elif cur_t in atlas.unsupervised_predicate_ids:
                if aux_active:
                    aux_active = False
                elif clause_has_fin:
                    has_splice = True
                    break
                else:
                    clause_has_fin = True
            elif cur_t not in atlas.det_ids and cur_t not in atlas.prep_ids:
                aux_active = False
        if has_splice:
            pivot_bad += 1
        dangling = (not body_ids) or (body_ids[-1] in atlas.bad_end_ids) or (body_ids[-1] in atlas.punct_mid_ids)
        sub_unclosed = False
        for j, t in enumerate(body_ids):
            if t in atlas.subord_ids:
                tail = body_ids[j + 1 :]
                if not any((u in atlas.unsupervised_predicate_ids or u in atlas.fin_aux_ids) for u in tail):
                    sub_unclosed = True
                    break
        if dangling or sub_unclosed or (not s_ids) or (s_ids[-1] != atlas.period_id):
            unclosed_bad += 1

    pred_rate = float(pred_ok) / float(n_s)
    splice_rate = float(pivot_bad) / float(n_s)
    unclosed_rate = float(unclosed_bad) / float(n_s)
    clean_clause = (1.0 - splice_rate) * pred_rate * (1.0 - unclosed_rate)
    novelty_score = dist_3 * (1.0 - rep_4) * (1.0 - max(v6_train, v6_source))

    grounding_cos = 0.0
    if target_vec is not None:
        tv = np.asarray(target_vec, dtype=np.float64).ravel()
        tn = float(np.linalg.norm(tv))
        if tn > 1e-12:
            prompt_set = frozenset(w.lower() for w in prompt_tokens)
            novel_toks = [w for w in all_toks if w not in prompt_set]
            gen_vec = atlas.ear_encode_tokens(novel_toks)
            gn = float(np.linalg.norm(gen_vec))
            if gn > 1e-12:
                grounding_cos = float(np.dot(gen_vec / gn, tv / tn))

    return {
        "n_sentences": float(len(sentences)),
        "n_tokens": float(n_tok),
        "grounding_cos": round(grounding_cos, 6),
        "verbatim_6gram_train": round(v6_train, 6),
        "verbatim_6gram_source": round(v6_source, 6),
        "rep_4_rate": round(rep_4, 6),
        "distinct_3": round(dist_3, 6),
        "predicate_closure_rate": round(pred_rate, 6),
        "pivot_splice_rate": round(splice_rate, 6),
        "unclosed_or_dangling_rate": round(unclosed_rate, 6),
        "clean_grammatical_clause_rate": round(clean_clause, 6),
        "anti_loop_novelty_score": round(novelty_score, 6),
    }


__all__ = [
    "ALL_AUXILIARIES",
    "BAD_SENT_END",
    "CLOSED_CLASS_FUNCTION_WORDS",
    "CONTRACTION_FRAGMENTS",
    "COORDINATORS",
    "ClauseChargeGauge",
    "DETERMINERS",
    "Exact6GramTable",
    "FINITE_AUXILIARIES",
    "LivingMindVoice",
    "MKN5Model",
    "NONFINITE_AUXILIARIES",
    "PREPOSITIONS",
    "PUNCT_ALL",
    "PUNCT_END",
    "PUNCT_MID",
    "SUBORDINATORS",
    "SUBJECT_PRONOUNS",
    "TrainLanguageAtlas",
    "VoiceConfig",
    "audit_generated_prose",
    "extract_clean_opening_cue",
    "format_english_passage",
    "randomized_svd_sparse_np",
]

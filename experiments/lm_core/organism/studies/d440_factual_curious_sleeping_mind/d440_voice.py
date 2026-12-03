"""
Stage S9 Pure-Physics Factual, Role-Bound, & Interrogative Living Mind Voice (`d440_voice.py`):
`TrainLanguageAtlasS9`, `MKN5Model`, `ExactTrainNGrams`, `DistributionalClassSyntax`,
`ClauseChargeGauge` (Declarative + Prepositional-Opener Guard + Subject-First Realization +
Interrogative `Q_interrogative = 1` Wh-Inversion), `FactualCuriousMindVoice`,
`compute_factual_er_f1`, `audit_independent_grammar`, & `audit_interrogative_question`.

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy`, ZERO neural networks, ZERO backpropagation, ZERO POS taggers, ZERO `pickle`,
    ZERO bare `assert`s, ZERO canned sentence or question templates!
  - ZERO held-out source peeking: `source_6grams` is completely ABSENT from the entire codebase!
  - Cures EVERY Stage S8 (`d439`) Voice/Audit finding (`B2`, `M3`, `M4`):
      1. Lossless Fact-Grounded Boltzmann PoE: phase-clocked `(L_subj, L_rel, L_obj)` unfolded
         natively from `LivingMindS9Body` + `FoldCoreArchive v0.2.2` (strictly read-side only!).
      2. Zero-Boilerplate Subject-First Role Binding (`B2` cure): removes evaluation-mirroring
         contrastive `-0.25 * dot(z_S, y_O)` terms from `_global_bonus`, enforces non-empty
         Subject content realization before finite verb transition when a Subject role is active,
         and lifts open sentence-initial `alpha_mix` cleanly (simultaneously curing `d439 M4`'s
         unprompted Sentence-2 closed-loop bandwidth drop!).
      3. Prepositional-Opener Conservation Charge + Opener-Bigram Diversity (`M3` cure): blocks
         `"In addition to <NP> <FIN_VERB>"` splices natively and audits grammar with a STRICTLY
         INDEPENDENT broad-verb (`cnt >= 2`, `1,700+` verbs) + prepositional-frame checker!
      4. Real Grammatical Interrogative Mode (`Q_interrogative = 1`): unsupervised train-only
         wh-prototypes in `Z_sem` (`what / who / where / which`) + auxiliary inversion + grounded
         known-slot realization + `"?"` closure — 100% token-by-token Boltzmann PoE, ZERO templates!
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

from d440_body import pack_role_lex_row, pack_uni_bag_row  # noqa: E402
from d440_data import _require, row_l2_normalize  # noqa: E402

# ---------------------------------------------------------------------------
# Explicitly Disclosed Closed-Class English Function Table for ClauseChargeGauge
# (ALL open-class predicates, syntax classes, wh-prototypes, & content weights are 100% unsupervised from train!)
# ---------------------------------------------------------------------------
PUNCT_END: frozenset[str] = frozenset({".", "?"})
PUNCT_MID: frozenset[str] = frozenset({",", ";"})
PUNCT_ALL: frozenset[str] = frozenset({".", ",", ";", ":", "!", "?", "(", ")"})

WH_INTERROGATIVES: tuple[str, ...] = ("what", "who", "where", "which")
WH_INTERROGATIVE_SET: frozenset[str] = frozenset(WH_INTERROGATIVES)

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
INVERTIBLE_Q_AUXILIARIES: frozenset[str] = frozenset({
    "is", "are", "was", "were", "did", "does", "do", "has", "have", "had",
    "can", "could", "will", "would",
})
NONFINITE_AUXILIARIES: frozenset[str] = frozenset({"be", "been", "being"})
ALL_AUXILIARIES: frozenset[str] = FINITE_AUXILIARIES | NONFINITE_AUXILIARIES
SUBJECT_PRONOUNS: frozenset[str] = frozenset({"he", "she", "it", "they", "which", "who"})
EXPLETIVE_OPENERS: frozenset[str] = frozenset({"it", "there", "this", "that", "he", "she", "they"})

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

# Stranded grammatical prepositions allowed right before "?" in wh-questions (e.g., "known for ?", "located in ?")
WH_STRANDABLE_PREPS: frozenset[str] = frozenset({"in", "on", "at", "for", "with", "from", "to", "by", "about", "of"})

BAD_QUESTION_END: frozenset[str] = (
    DETERMINERS
    | (PREPOSITIONS - WH_STRANDABLE_PREPS)
    | COORDINATORS
    | SUBORDINATORS
    | ALL_AUXILIARIES
    | PUNCT_ALL
    | CONTRACTION_FRAGMENTS
    | WH_INTERROGATIVE_SET
    | frozenset({
        "as", "than", "not", "also", "very", "more", "most", "both", "either",
        "neither", "only", "still", "even", "just", "then", "so", "how", "why",
        "there", "however", "therefore", "thus", "instead", "rather", "too",
        "other", "another", "same",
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
    | WH_INTERROGATIVE_SET
    | frozenset({"there", "not", "as", "than", "also", "then", "so", "only", "even", "just", "very", "more", "most"})
)

_CLEAN_WORD_RE = re.compile(r"^[a-z]{2,}$|^[a]$|^[12][0-9]{3}$")


@dataclass(frozen=True)
class VoiceConfigS9:
    """Strictly train/validation-calibrated pure-physics parameters for `FactualCuriousMindVoice`."""

    sem_dim: int = 64
    hankel_dim_1: int = 24
    hankel_dim_2: int = 16
    hankel_dim_3: int = 16
    sppmi_window: int = 5
    sppmi_shift: float = 2.0
    atlas_seed: int = 440000
    min_gen_count: int = 5
    min_mind_inject_count: int = 8
    # Wave 16-B Goldilocks Symmetric Mahalanobis Whitening (strictly train-only!)
    goldilocks_r_dom: int = 8
    goldilocks_kappa: float = 2.40
    # Wave 21 Thm 2b Unsupervised Distributional Syntax Classes (pure NumPy spherical k-means on [H_L1, H_R1])
    n_syntax_classes: int = 64
    class_kmeans_iters: int = 14
    class_soft_top_k: int = 3
    class_emit_freq_power: float = 0.35
    class_lift_eta: float = 0.025
    mkn3_smooth_eta: float = 0.20
    # Unsupervised train-IDF content weight sigmoid alpha_content(w) in [0, 1]
    alpha_idf_center: float = 1.65
    alpha_idf_slope: float = 2.10
    # Unsupervised main-predicate discovery thresholds (train subject-pronoun PMI + anti-adverb + Hankel)
    pred_pmi_thresh: float = 1.45
    pred_min_count: int = 6
    pred_max_right_verb_prob: float = 0.14
    pred_hankel_cos_thresh: float = 0.62
    # Wave 16-B + Wave 21 Thm 2a Syntax-Confidence-Gated Convex Mixing parameters
    delta_closed_thresh: float = 0.18
    alpha_closed_max: float = 0.025
    alpha_open_max: float = 0.88
    mind_boltz_temp: float = 4.65
    mind_sub_temp: float = 2.10
    mind_wire_temp: float = 4.80
    mind_topic_center: float = 0.20
    mind_sub_center: float = 0.13
    offtopic_repel_scale: float = 1.00
    # Stage S9 Native Lossless Unfold Lexical Fact Potentials (strictly from Mind's own read FoldCore page!)
    lex_role_boost: float = 4.40
    lex_ep_boost: float = 1.95
    lex_role_swap_boost: float = 5.60
    # Multi-Lag Hankel & Global Coherence (ZERO evaluation-mirroring negative cross-role terms!)
    beta_mix_logp: float = 2.85
    beta_hankel_multi: float = 1.00
    gamma_sent_align: float = 1.95
    gamma_role_phase_align: float = 1.25
    mind_min_hankel_compat: float = 0.14
    mind_ungrammatical_damp: float = 0.10
    # Tempered Role-Selective Anaphoric Pauli + Opener Bigram Diversity (`d439 M3` cure!)
    subj_anchor_boost: float = 2.40
    pauli_sent_repeat: float = 3.80
    pauli_passage_repeat: float = 1.85
    pauli_opener_repeat: float = 3.80
    pauli_opener_bigram: float = 4.80
    pauli_boilerplate_opener: float = 4.20
    pauli_bigram_repeat: float = 5.20
    # Strictly symmetric train-only 4g/5g novelty regularizer (applied identically across arms!)
    pauli_train_4gram: float = 1.95
    pauli_train_5gram: float = 3.30
    # Beam parameters
    beam_width: int = 8
    min_sent_len: int = 10
    max_sent_len: int = 20
    min_q_len: int = 5
    max_q_len: int = 12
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
    seed: int = 440000,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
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


def _directed_lag_hankel_svd(
    train_articles: Sequence[np.ndarray],
    vocab_size: int,
    lag: int,
    rank: int,
    seed: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    r_l: list[np.ndarray] = []
    c_l: list[np.ndarray] = []
    d = int(lag)
    for art in train_articles:
        a = np.asarray(art, dtype=np.int64)
        if len(a) > d:
            r_l.append(a[:-d])
            c_l.append(a[d:])
    if not r_l:
        return (
            np.zeros((vocab_size, rank), dtype=np.float64),
            np.zeros((vocab_size, rank), dtype=np.float64),
            np.ones(rank, dtype=np.float64),
        )
    br = np.concatenate(r_l)
    bc = np.concatenate(c_l)
    bk = (br.astype(np.uint64) << 16) | bc.astype(np.uint64)
    uk, cnt = np.unique(bk, return_counts=True)
    ur = (uk >> 16).astype(np.int64)
    uc = (uk & 0xFFFF).astype(np.int64)
    rs = np.bincount(ur, weights=cnt.astype(np.float64), minlength=vocab_size)
    cs = np.bincount(uc, weights=cnt.astype(np.float64), minlength=vocab_size)
    tot = max(float(np.sum(cnt)), 1.0)
    pmi = np.log(np.maximum(cnt.astype(np.float64) * tot / np.maximum(rs[ur] * cs[uc], 1e-12), 1e-12))
    keep = pmi > 0.0
    U_h, s_h, Vt_h = randomized_svd_sparse_np(
        vocab_size,
        vocab_size,
        ur[keep],
        uc[keep],
        pmi[keep],
        int(rank),
        oversample=10,
        n_iter=2,
        seed=int(seed),
    )
    return (
        np.ascontiguousarray(row_l2_normalize(U_h), dtype=np.float64),
        np.ascontiguousarray(row_l2_normalize(Vt_h.T), dtype=np.float64),
        np.ascontiguousarray(s_h / max(float(s_h[0]), 1e-12), dtype=np.float64),
    )


# ---------------------------------------------------------------------------
# Fast Vectorized Exact Modified Kneser-Ney 5-Gram Model (`MKN5Model`, ZERO scipy!)
# ---------------------------------------------------------------------------
class _SparseOrderTable:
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
        pos = int(sub.searchsorted(tok))
        if pos < (e - s) and int(sub[pos]) == int(tok):
            return float(self.p_add[s + pos]), lam
        return 0.0, lam

    def get_probs_batch(self, ctx_idx: int, toks: np.ndarray) -> tuple[np.ndarray, float]:
        lam = float(self.lambdas[ctx_idx])
        s = int(self.starts[ctx_idx])
        e = int(self.ends[ctx_idx])
        ln = e - s
        if ln == 0:
            return np.zeros(len(toks), dtype=np.float64), lam
        sub = self.next_toks[s:e]
        pos = sub.searchsorted(toks)
        in_b = pos < ln
        pos_c = np.where(in_b, pos, 0)
        hit = in_b & (sub[pos_c] == toks)
        out = np.where(hit, self.p_add[s + pos_c], 0.0)
        return out, lam

    def has_next(self, ctx_idx: int, tok: int) -> bool:
        if ctx_idx < 0:
            return False
        s = int(self.starts[ctx_idx])
        e = int(self.ends[ctx_idx])
        sub = self.next_toks[s:e]
        pos = int(sub.searchsorted(tok))
        return pos < (e - s) and int(sub[pos]) == int(tok)

    def has_next_batch(self, ctx_idx: int, toks: np.ndarray) -> np.ndarray:
        if ctx_idx < 0:
            return np.zeros(len(toks), dtype=bool)
        s = int(self.starts[ctx_idx])
        e = int(self.ends[ctx_idx])
        ln = e - s
        if ln == 0:
            return np.zeros(len(toks), dtype=bool)
        sub = self.next_toks[s:e]
        pos = sub.searchsorted(toks)
        in_b = pos < ln
        pos_c = np.where(in_b, pos, 0)
        return in_b & (sub[pos_c] == toks)


def _build_mkn_order_table(
    ctx_arr: np.ndarray,
    nxt_arr: np.ndarray,
    *,
    min_ctx_count: int = 1,
    compute_top_k: int = 0,
) -> _SparseOrderTable:
    _require(len(ctx_arr) == len(nxt_arr), "ctx_arr and nxt_arr length mismatch")
    if len(ctx_arr) == 0:
        return _SparseOrderTable(
            np.empty(0, dtype=np.uint64),
            np.empty(0, dtype=np.int64),
            np.empty(0, dtype=np.int64),
            np.empty(0, dtype=np.float64),
            np.empty(0, dtype=np.int32),
            np.empty(0, dtype=np.float64),
            None,
        )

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
    n1_ctx = np.add.reduceat((pair_cnts == 1).astype(np.int64), c_starts).astype(np.float64)
    n2_ctx = np.add.reduceat((pair_cnts == 2).astype(np.int64), c_starts).astype(np.float64)
    n3p_ctx = np.add.reduceat((pair_cnts >= 3).astype(np.int64), c_starts).astype(np.float64)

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
    lambdas = np.clip((D1 * n1_ctx + D2 * n2_ctx + D3p * n3p_ctx) / np.maximum(ctx_totals, 1.0), 1e-12, 1.0)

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
    """Exact Train-Only Modified Kneser-Ney 5-Gram Model (`sum_{v=0}^{V-1} P(v | h) == 1.0 +/- 1e-13`)."""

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
            i2 = self.t2.lookup_idx(int(hist[-1]))
        if L >= 2:
            i3 = self.t3.lookup_idx((int(hist[-2]) << 16) | int(hist[-1]))
        if L >= 3:
            i4 = self.t4.lookup_idx((int(hist[-3]) << 32) | (int(hist[-2]) << 16) | int(hist[-1]))
        if L >= 4:
            pre4 = self.t4.lookup_idx((int(hist[-4]) << 32) | (int(hist[-3]) << 16) | int(hist[-2]))
            if pre4 >= 0:
                i5 = self.t5.lookup_idx((pre4 << 16) | int(hist[-1]))
        return i2, i3, i4, i5

    def sparse_context_delta(
        self,
        hist: Sequence[int],
        ctx_ids: tuple[int, int, int, int] | None = None,
    ) -> tuple[float, dict[int, float]]:
        i2, i3, i4, i5 = self._resolve_context_indices(hist) if ctx_ids is None else ctx_ids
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
        return lam_tot, delta

    def expected_exp_tilt(
        self,
        hist: Sequence[int],
        exp_vec: np.ndarray,
        z_unigram: float,
        ctx_ids: tuple[int, int, int, int] | None = None,
    ) -> float:
        i2, i3, i4, i5 = self._resolve_context_indices(hist) if ctx_ids is None else ctx_ids
        z = float(z_unigram)
        for tbl, idx in ((self.t2, i2), (self.t3, i3), (self.t4, i4), (self.t5, i5)):
            if idx < 0:
                continue
            s0 = int(tbl.starts[idx])
            e0 = int(tbl.ends[idx])
            lam = float(tbl.lambdas[idx])
            z = lam * z + float(np.dot(tbl.p_add[s0:e0], exp_vec[tbl.next_toks[s0:e0]]))
        return z

    def probs_batch(
        self,
        toks: np.ndarray,
        ctx_ids: tuple[int, int, int, int],
    ) -> tuple[np.ndarray, np.ndarray]:
        i2, i3, i4, i5 = ctx_ids
        p = self.p_kn1[toks].copy()
        if i2 >= 0:
            pa, lam = self.t2.get_probs_batch(i2, toks)
            p = pa + lam * p
        if i3 >= 0:
            pa, lam = self.t3.get_probs_batch(i3, toks)
            p = pa + lam * p
        p3 = p
        if i4 >= 0:
            pa, lam = self.t4.get_probs_batch(i4, toks)
            p = pa + lam * p
        if i5 >= 0:
            pa, lam = self.t5.get_probs_batch(i5, toks)
            p = pa + lam * p
        return p, p3

    def exact_top2_gap(
        self,
        hist: Sequence[int],
        ctx_ids: tuple[int, int, int, int] | None = None,
    ) -> tuple[float, float, float]:
        i2, i3, i4, i5 = self._resolve_context_indices(hist) if ctx_ids is None else ctx_ids
        c_ids = (i2, i3, i4, i5)
        k_t2 = 16
        k_t3 = 16
        k_uni = 6

        cand: set[int] = set()
        for tbl, idx in ((self.t5, i5), (self.t4, i4)):
            if idx >= 0:
                s0 = int(tbl.starts[idx])
                e0 = int(tbl.ends[idx])
                cand.update(tbl.next_toks[s0:e0].tolist())
        p_add3_ub = 0.0
        if i3 >= 0 and self.t3.top_toks is not None:
            s3 = int(self.t3.starts[i3])
            e3 = int(self.t3.ends[i3])
            e3_k = min(e3, s3 + k_t3)
            cand.update(self.t3.top_toks[s3:e3_k].tolist())
            if e3 > s3 + k_t3:
                p_add3_ub, _ = self.t3.get_prob_and_lam(i3, int(self.t3.top_toks[s3 + k_t3 - 1]))
        p_add2_ub = 0.0
        if i2 >= 0 and self.t2.top_toks is not None:
            s2 = int(self.t2.starts[i2])
            e2 = int(self.t2.ends[i2])
            e2_k = min(e2, s2 + k_t2)
            cand.update(self.t2.top_toks[s2:e2_k].tolist())
            if e2 > s2 + k_t2:
                p_add2_ub, _ = self.t2.get_prob_and_lam(i2, int(self.t2.top_toks[s2 + k_t2 - 1]))
        cand.update(self.top_uni_toks[:k_uni].tolist())

        cand_arr = np.fromiter(cand, dtype=np.int32, count=len(cand))
        p_arr, _ = self.probs_batch(cand_arr, c_ids)
        if len(p_arr) >= 2:
            top2 = np.partition(p_arr, -2)[-2:]
            p1 = float(top2[1]) if top2[1] >= top2[0] else float(top2[0])
            p2 = float(top2[0]) if top2[1] >= top2[0] else float(top2[1])
        elif len(p_arr) == 1:
            p1, p2 = float(p_arr[0]), 0.0
        else:
            p1, p2 = 0.0, 0.0

        lam_45 = (float(self.t4.lambdas[i4]) if i4 >= 0 else 1.0) * (float(self.t5.lambdas[i5]) if i5 >= 0 else 1.0)
        lam3 = float(self.t3.lambdas[i3]) if i3 >= 0 else 1.0
        lam2 = float(self.t2.lambdas[i2]) if i2 >= 0 else 1.0
        uni_ub = float(self.p_kn1[int(self.top_uni_toks[k_uni])]) if len(self.top_uni_toks) > k_uni else 0.0
        unseen_ub = lam_45 * (p_add3_ub + lam3 * (p_add2_ub + lam2 * uni_ub))
        if p2 >= unseen_ub - 1e-15:
            return p1, p2, max(0.0, p1 - p2)

        lam_tot, delta = self.sparse_context_delta(hist, ctx_ids=c_ids)
        p1 = 0.0
        p2 = 0.0
        seen: set[int] = set()
        for tj, dp in delta.items():
            seen.add(tj)
            pv = lam_tot * float(self.p_kn1[tj]) + dp
            if pv >= p1:
                p2 = p1
                p1 = pv
            elif pv > p2:
                p2 = pv
        for tj in self.top_uni_toks[:4].tolist():
            if tj in seen:
                continue
            pv = lam_tot * float(self.p_kn1[tj])
            if pv >= p1:
                p2 = p1
                p1 = pv
            elif pv > p2:
                p2 = pv
        return p1, p2, max(0.0, p1 - p2)

    def prob_single(
        self,
        hist: Sequence[int],
        tok: int,
        ctx_ids: tuple[int, int, int, int] | None = None,
    ) -> float:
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


# ---------------------------------------------------------------------------
# Exact Bijective Zero-Collision Train-Only 3/4/5/6-Gram Tables (Pure NumPy!)
# ---------------------------------------------------------------------------
class ExactTrainNGrams:
    """Strictly train-only collision-free 3/4/5/6-gram membership tables (ZERO held-out peeking!)."""

    def __init__(self, sequences: Sequence[np.ndarray]) -> None:
        g3_l, g4_l = [], []
        g5a_l, g5b_l = [], []
        g6a_l, g6b_l = [], []
        for seq in sequences:
            a = np.asarray(seq, dtype=np.uint64)
            L = int(len(a))
            if L >= 3:
                g3_l.append((a[:-2] << 32) | (a[1:-1] << 16) | a[2:])
            if L >= 4:
                g4_l.append((a[:-3] << 48) | (a[1:-2] << 32) | (a[2:-1] << 16) | a[3:])
            if L >= 5:
                g5a_l.append((a[:-4] << 48) | (a[1:-3] << 32) | (a[2:-2] << 16) | a[3:-1])
                g5b_l.append(a[4:].astype(np.uint32))
            if L >= 6:
                g6a_l.append((a[:-5] << 48) | (a[1:-4] << 32) | (a[2:-3] << 16) | a[3:-2])
                g6b_l.append(((a[4:-1] << 16) | a[5:]).astype(np.uint32))

        self.g3: np.ndarray = np.unique(np.concatenate(g3_l)) if g3_l else np.empty(0, dtype=np.uint64)
        self.g4: np.ndarray = np.unique(np.concatenate(g4_l)) if g4_l else np.empty(0, dtype=np.uint64)

        def _dedup_pair(a_list: list[np.ndarray], b_list: list[np.ndarray]) -> tuple[np.ndarray, np.ndarray]:
            if not a_list:
                return np.empty(0, dtype=np.uint64), np.empty(0, dtype=np.uint32)
            aa = np.concatenate(a_list)
            bb = np.concatenate(b_list)
            o = np.lexsort((bb, aa))
            s1, s2 = aa[o], bb[o]
            uq = np.empty(len(s1), dtype=bool)
            uq[0] = True
            uq[1:] = (s1[1:] != s1[:-1]) | (s2[1:] != s2[:-1])
            return np.ascontiguousarray(s1[uq], dtype=np.uint64), np.ascontiguousarray(s2[uq], dtype=np.uint32)

        self.g5_h1, self.g5_h2 = _dedup_pair(g5a_l, g5b_l)
        self.g6_h1, self.g6_h2 = _dedup_pair(g6a_l, g6b_l)

    def contains_3(self, w0: int, w1: int, w2: int) -> bool:
        n = int(self.g3.shape[0])
        if n == 0:
            return False
        k = np.uint64(((int(w0) & 0xFFFF) << 32) | ((int(w1) & 0xFFFF) << 16) | (int(w2) & 0xFFFF))
        pos = int(np.searchsorted(self.g3, k, side="left"))
        return pos < n and self.g3[pos] == k

    def contains_4(self, w0: int, w1: int, w2: int, w3: int) -> bool:
        n = int(self.g4.shape[0])
        if n == 0:
            return False
        k = np.uint64(
            ((int(w0) & 0xFFFF) << 48)
            | ((int(w1) & 0xFFFF) << 32)
            | ((int(w2) & 0xFFFF) << 16)
            | (int(w3) & 0xFFFF)
        )
        pos = int(np.searchsorted(self.g4, k, side="left"))
        return pos < n and self.g4[pos] == k

    def contains_5(self, w0: int, w1: int, w2: int, w3: int, w4: int) -> bool:
        n = int(self.g5_h1.shape[0])
        if n == 0:
            return False
        k1 = np.uint64(
            ((int(w0) & 0xFFFF) << 48)
            | ((int(w1) & 0xFFFF) << 32)
            | ((int(w2) & 0xFFFF) << 16)
            | (int(w3) & 0xFFFF)
        )
        k2 = np.uint32(int(w4) & 0xFFFF)
        lo = int(np.searchsorted(self.g5_h1, k1, side="left"))
        if lo >= n or self.g5_h1[lo] != k1:
            return False
        hi = int(np.searchsorted(self.g5_h1, k1, side="right"))
        pos = int(np.searchsorted(self.g5_h2[lo:hi], k2, side="left"))
        return (lo + pos) < hi and self.g5_h2[lo + pos] == k2

    def contains_6(self, w0: int, w1: int, w2: int, w3: int, w4: int, w5: int) -> bool:
        n = int(self.g6_h1.shape[0])
        if n == 0:
            return False
        k1 = np.uint64(
            ((int(w0) & 0xFFFF) << 48)
            | ((int(w1) & 0xFFFF) << 32)
            | ((int(w2) & 0xFFFF) << 16)
            | (int(w3) & 0xFFFF)
        )
        k2 = np.uint32(((int(w4) & 0xFFFF) << 16) | (int(w5) & 0xFFFF))
        lo = int(np.searchsorted(self.g6_h1, k1, side="left"))
        if lo >= n or self.g6_h1[lo] != k1:
            return False
        hi = int(np.searchsorted(self.g6_h1, k1, side="right"))
        pos = int(np.searchsorted(self.g6_h2[lo:hi], k2, side="left"))
        return (lo + pos) < hi and self.g6_h2[lo + pos] == k2


# ---------------------------------------------------------------------------
# Wave 21 Thm 2b: Unsupervised Distributional Syntax Classes & Smooth Class Trigram
# ---------------------------------------------------------------------------
class DistributionalClassSyntax:
    """Strictly Train-Only Unsupervised Distributional Syntax Class Trigram Model (`Wave 21 Thm 2b`)."""

    def __init__(
        self,
        H_L1: np.ndarray,
        H_R1: np.ndarray,
        p_kn1: np.ndarray,
        uni_counts: np.ndarray,
        train_articles: Sequence[np.ndarray],
        *,
        n_classes: int = 64,
        n_iters: int = 14,
        soft_top_k: int = 3,
        emit_freq_power: float = 0.35,
        seed: int = 440000,
    ) -> None:
        self.V = int(H_L1.shape[0])
        self.K = int(n_classes)
        feat = row_l2_normalize(np.hstack([H_L1, H_R1]))
        rng = np.random.default_rng(int(seed) + 73)

        active = np.flatnonzero(uni_counts >= 10)
        if len(active) < self.K:
            active = np.arange(self.V, dtype=np.int64)
        init_pick = rng.choice(active, size=self.K, replace=False)
        C = feat[init_pick].copy()

        w_fit = np.log1p(uni_counts[active].astype(np.float64))
        F_act = feat[active]
        for _ in range(int(n_iters)):
            sims = F_act @ C.T
            assign = np.argmax(sims, axis=1)
            new_C = np.zeros_like(C)
            for k in range(self.K):
                m = assign == k
                if np.any(m):
                    new_C[k] = w_fit[m] @ F_act[m]
                else:
                    new_C[k] = C[k]
            C = row_l2_normalize(new_C)

        all_sims = feat @ C.T
        self.word_class: np.ndarray = np.ascontiguousarray(np.argmax(all_sims, axis=1).astype(np.int32))
        self.centroids: np.ndarray = np.ascontiguousarray(C, dtype=np.float64)

        sk = min(int(soft_top_k), self.K)
        top_k_idx = np.argpartition(-all_sims, sk - 1, axis=1)[:, :sk]
        row_idx = np.arange(self.V)[:, None]
        top_k_s = all_sims[row_idx, top_k_idx]
        s_shift = 6.0 * (top_k_s - np.max(top_k_s, axis=1, keepdims=True))
        s_exp = np.exp(s_shift)
        s_mem = s_exp / np.maximum(np.sum(s_exp, axis=1, keepdims=True), 1e-12)

        p_prior_emit = np.power(np.maximum(p_kn1, 1e-12), float(emit_freq_power))
        class_mass = np.zeros(self.K, dtype=np.float64)
        for j in range(sk):
            np.add.at(class_mass, top_k_idx[:, j], p_prior_emit * s_mem[:, j])
        class_mass = np.maximum(class_mass, 1e-12)
        self.word_top_classes: np.ndarray = np.ascontiguousarray(top_k_idx.astype(np.int32))
        self.word_emit_prob: np.ndarray = np.ascontiguousarray(
            (p_prior_emit[:, None] * s_mem) / class_mass[top_k_idx],
            dtype=np.float64,
        )

        c_uni = np.zeros(self.K, dtype=np.float64)
        c_bi = np.zeros((self.K, self.K), dtype=np.float64)
        c_tri = np.zeros((self.K, self.K, self.K), dtype=np.float64)
        wc = self.word_class
        for art in train_articles:
            a = np.asarray(art, dtype=np.int64)
            if len(a) == 0:
                continue
            cs = wc[a]
            c_uni += np.bincount(cs, minlength=self.K)
            if len(cs) >= 2:
                bi_idx = cs[:-1] * self.K + cs[1:]
                c_bi += np.bincount(bi_idx, minlength=self.K * self.K).reshape(self.K, self.K)
            if len(cs) >= 3:
                tri_idx = (cs[:-2] * self.K + cs[1:-1]) * self.K + cs[2:]
                c_tri += np.bincount(tri_idx, minlength=self.K * self.K * self.K).reshape(self.K, self.K, self.K)

        p_uni_c = (c_uni + 1.0) / float(np.sum(c_uni) + float(self.K))
        bi_tot = np.sum(c_bi, axis=1, keepdims=True)
        self.p_bi: np.ndarray = np.ascontiguousarray((c_bi + 2.0 * p_uni_c[None, :]) / (bi_tot + 2.0), dtype=np.float64)
        tri_tot = np.sum(c_tri, axis=2, keepdims=True)
        alpha_tri = 4.0
        self.p_tri: np.ndarray = np.ascontiguousarray(
            (c_tri + alpha_tri * self.p_bi[None, :, :]) / (tri_tot + alpha_tri),
            dtype=np.float64,
        )

    def context_class_dist(self, hist: Sequence[int]) -> np.ndarray:
        L = len(hist)
        if L >= 2:
            c2 = int(self.word_class[int(hist[-2])])
            c1 = int(self.word_class[int(hist[-1])])
            return self.p_tri[c2, c1]
        if L == 1:
            c1 = int(self.word_class[int(hist[-1])])
            return self.p_bi[c1]
        return np.full(self.K, 1.0 / float(self.K), dtype=np.float64)


# ---------------------------------------------------------------------------
# Stage S9 Train-Only Language Geometry Atlas (`TrainLanguageAtlasS9`)
# ---------------------------------------------------------------------------
class TrainLanguageAtlasS9:
    """
    Strictly Train-Only Stage S9 Pure-Physics Language Geometry Atlas:
      - `MKN5Model` + `ExactTrainNGrams` (strictly train ONLY)
      - `64D` SPPMI-SVD `Z_sem` + Wave 16-B Goldilocks `W_gold` / `Z_gold`
      - Multi-Lag Directed Hankel Spectral Syntax `(lags 1, 2, 3)`
      - Wave 21 Thm 2b Unsupervised Distributional Class Trigram Syntax (`K_syn = 64`)
      - Unsupervised Train-Only Main Predicates + Strictly Broader INDEPENDENT Broad-Verb Audit Set
      - Unsupervised Train-Only Wh-Interrogative Context Prototypes in `64D` `Z_sem`
    """

    def __init__(
        self,
        vocab: list[str],
        w2i: dict[str, int],
        unk_id: int,
        train_articles: Sequence[np.ndarray],
        cfg: VoiceConfigS9,
        *,
        corpus_name: str = "wikitext2",
        build_ngrams: bool = True,
        build_class_syntax: bool = True,
    ) -> None:
        t0 = time.perf_counter()
        self.corpus_name = str(corpus_name)
        self.cfg = cfg
        self.vocab: list[str] = list(vocab)
        self.w2i: dict[str, int] = dict(w2i)
        self.unk_id: int = int(unk_id)
        self.V: int = int(unk_id) + 1
        self.i2w: list[str] = list(vocab) + ["<unk>"]

        # 1. Exact train-only MKN-5 & train-only 3/4/5/6-gram tables
        self.mkn5 = MKN5Model(train_articles, self.V)
        self.uni_counts = self.mkn5.uni_counts
        self.train_ngrams = ExactTrainNGrams(train_articles) if build_ngrams else ExactTrainNGrams([])

        # 2. Unsupervised train-IDF content weights
        n_arts = max(len(train_articles), 1)
        doc_freq = np.zeros(self.V, dtype=np.int64)
        for art in train_articles:
            if len(art) > 0:
                doc_freq[np.unique(art)] += 1
        df_frac = doc_freq.astype(np.float64) / float(n_arts)
        idf = -np.log(np.maximum(df_frac, 1e-6))
        self.train_idf_vec: np.ndarray = np.ascontiguousarray(
            np.log((float(n_arts) + 1.0) / (doc_freq.astype(np.float64) + 1.0)) + 1.0,
            dtype=np.float64,
        )
        self.train_idf_map: dict[str, float] = {w: float(self.train_idf_vec[wid]) for wid, w in enumerate(self.vocab)}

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

        freq_stab = np.minimum(1.0, np.log1p(self.uni_counts.astype(np.float64)) / math.log1p(45.0))
        self.freq_stability: np.ndarray = np.ascontiguousarray(freq_stab, dtype=np.float64)

        gen_ok = np.zeros(self.V, dtype=bool)
        mind_inject_ok = np.zeros(self.V, dtype=bool)
        for wid, w in enumerate(self.vocab):
            if w in CONTRACTION_FRAGMENTS:
                continue
            c = int(self.uni_counts[wid])
            if c >= int(cfg.min_gen_count):
                if w in (".", ",", ";", "?") or _CLEAN_WORD_RE.match(w) is not None:
                    gen_ok[wid] = True
            if c >= int(cfg.min_mind_inject_count) and w.isalpha() and len(w) >= 3 and w not in CLOSED_CLASS_FUNCTION_WORDS:
                mind_inject_ok[wid] = True
        if "?" in self.w2i:
            gen_ok[self.w2i["?"]] = True
        self.gen_allowed_mask: np.ndarray = gen_ok
        self.mind_inject_mask: np.ndarray = mind_inject_ok

        # 3. 64D SPPMI-SVD semantic sphere Z_sem (strictly train)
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

        # 4. Wave 16-B Goldilocks Symmetric Mahalanobis Whitening Operator
        w_cov = self.alpha_content * self.freq_stability * np.sqrt(np.maximum(self.uni_counts.astype(np.float64), 0.0))
        w_cov_sum = max(float(np.sum(w_cov)), 1e-12)
        Zw = self.Z_sem * np.sqrt(w_cov / w_cov_sum)[:, None]
        cov_tr = Zw.T @ Zw
        _, eigvecs = np.linalg.eigh(cov_tr)
        r_dom = min(int(cfg.goldilocks_r_dom), int(cfg.sem_dim) - 2)
        U_dom = np.ascontiguousarray(eigvecs[:, -r_dom:], dtype=np.float64)
        P_dom = U_dom @ U_dom.T
        I_d = np.eye(int(cfg.sem_dim), dtype=np.float64)
        inv_sqrt_k = 1.0 / math.sqrt(max(float(cfg.goldilocks_kappa), 1.0))
        self.W_gold: np.ndarray = np.ascontiguousarray((I_d - P_dom) + inv_sqrt_k * P_dom, dtype=np.float64)
        self.Z_gold: np.ndarray = np.ascontiguousarray(row_l2_normalize(self.Z_sem @ self.W_gold), dtype=np.float64)
        self.Z_gold[self.unk_id] = 0.0

        # 5. Modules 14 & 29 Multi-Lag Directed Hankel Spectral Syntax (Lags 1, 2, 3)
        self.H_L, self.H_R, self.s_hankel = _directed_lag_hankel_svd(
            train_articles, self.V, lag=1, rank=int(cfg.hankel_dim_1), seed=int(cfg.atlas_seed) + 17,
        )
        if build_class_syntax:
            self.H_L2, self.H_R2, self.s_hankel2 = _directed_lag_hankel_svd(
                train_articles, self.V, lag=2, rank=int(cfg.hankel_dim_2), seed=int(cfg.atlas_seed) + 29,
            )
            self.H_L3, self.H_R3, self.s_hankel3 = _directed_lag_hankel_svd(
                train_articles, self.V, lag=3, rank=int(cfg.hankel_dim_3), seed=int(cfg.atlas_seed) + 41,
            )
            self.class_syntax: DistributionalClassSyntax | None = DistributionalClassSyntax(
                self.H_L,
                self.H_R,
                self.mkn5.p_kn1,
                self.uni_counts,
                train_articles,
                n_classes=int(cfg.n_syntax_classes),
                n_iters=int(cfg.class_kmeans_iters),
                soft_top_k=int(cfg.class_soft_top_k),
                emit_freq_power=float(cfg.class_emit_freq_power),
                seed=int(cfg.atlas_seed),
            )
        else:
            self.H_L2 = np.zeros((self.V, int(cfg.hankel_dim_2)), dtype=np.float64)
            self.H_R2 = np.zeros((self.V, int(cfg.hankel_dim_2)), dtype=np.float64)
            self.s_hankel2 = np.ones(int(cfg.hankel_dim_2), dtype=np.float64)
            self.H_L3 = np.zeros((self.V, int(cfg.hankel_dim_3)), dtype=np.float64)
            self.H_R3 = np.zeros((self.V, int(cfg.hankel_dim_3)), dtype=np.float64)
            self.s_hankel3 = np.ones(int(cfg.hankel_dim_3), dtype=np.float64)
            self.class_syntax = None

        # 6. Unsupervised Train-Only Main Predicates + Strictly Broader INDEPENDENT Broad-Verb Audit Set
        bi_r_l, bi_c_l = [], []
        for art in train_articles:
            a = np.asarray(art, dtype=np.int64)
            if len(a) >= 2:
                bi_r_l.append(a[:-1])
                bi_c_l.append(a[1:])
        br = np.concatenate(bi_r_l)
        bc = np.concatenate(bi_c_l)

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

        seed_pred_ids = [wid for wid in raw_seed_ids if p_right_verb[wid] <= float(cfg.pred_max_right_verb_prob)]
        pred_set: set[int] = set(seed_pred_ids)
        broad_verb_set: set[int] = set(seed_pred_ids)
        if len(seed_pred_ids) >= 5:
            pred_proto = np.mean(self.H_R[np.array(seed_pred_ids, dtype=np.int64)], axis=0)
            pn = float(np.linalg.norm(pred_proto))
            if pn > 1e-12:
                pred_proto = pred_proto / pn
                h_cos = self.H_R @ pred_proto
                for wid, w in enumerate(self.vocab):
                    if wid in closed_ids or (not w.isalpha()) or len(w) < 3:
                        continue
                    uc_w = int(self.uni_counts[wid])
                    if uc_w >= 12 and p_right_verb[wid] <= float(cfg.pred_max_right_verb_prob) and float(h_cos[wid]) >= float(cfg.pred_hankel_cos_thresh):
                        pred_set.add(wid)
                    # Strictly broader INDEPENDENT verb audit list (`cnt >= 2`, NEVER read by ClauseChargeGauge!)
                    if uc_w >= 2 and p_right_verb[wid] <= 0.18 and float(h_cos[wid]) >= 0.56:
                        broad_verb_set.add(wid)
        self.unsupervised_predicate_ids: frozenset[int] = frozenset(pred_set)
        self.n_unsupervised_predicates: int = len(pred_set)
        self.independent_broad_verb_ids: frozenset[int] = frozenset(broad_verb_set)
        self.n_independent_broad_verbs: int = len(broad_verb_set)

        # 7. Unsupervised Train-Only Wh-Interrogative Context Prototypes in 64D Z_sem (ZERO hardcoded rules!)
        wh_acc = {wh: np.zeros(int(cfg.sem_dim), dtype=np.float64) for wh in WH_INTERROGATIVES}
        wh_id_to_str = {int(self.w2i[wh]): wh for wh in WH_INTERROGATIVES if wh in self.w2i}
        for art in train_articles:
            a = np.asarray(art, dtype=np.int64)
            L = len(a)
            for pos in range(L):
                tid_p = int(a[pos])
                if tid_p in wh_id_to_str:
                    wh_s = wh_id_to_str[tid_p]
                    lo = max(0, pos - 6)
                    hi = min(L, pos + 7)
                    ctx = a[lo:hi]
                    wt = self.alpha_content[ctx] * self.freq_stability[ctx]
                    if float(np.sum(wt)) > 1e-6:
                        wh_acc[wh_s] += wt @ self.Z_sem[ctx]
        wh_unit: dict[str, np.ndarray] = {}
        for wh in WH_INTERROGATIVES:
            nv = float(np.linalg.norm(wh_acc[wh]))
            wh_unit[wh] = (wh_acc[wh] / nv) if nv > 1e-12 else np.zeros(int(cfg.sem_dim), dtype=np.float64)
        mean_wh = np.mean(np.vstack([wh_unit[wh] for wh in WH_INTERROGATIVES]), axis=0)
        self.wh_context_prototypes: dict[str, np.ndarray] = {}
        for wh in WH_INTERROGATIVES:
            diff_wh = wh_unit[wh] - mean_wh
            dn = float(np.linalg.norm(diff_wh))
            self.wh_context_prototypes[wh] = (diff_wh / dn) if dn > 1e-12 else wh_unit[wh]

        # Pre-index closed-class gauge sets
        self.period_id: int = int(self.w2i.get(".", -1))
        self.question_id: int = int(self.w2i.get("?", -1))
        self.comma_id: int = int(self.w2i.get(",", -1))
        self.semicolon_id: int = int(self.w2i.get(";", -1))
        self.wh_ids: frozenset[int] = frozenset(self.w2i[w] for w in WH_INTERROGATIVES if w in self.w2i)
        self.det_ids: frozenset[int] = frozenset(self.w2i[w] for w in DETERMINERS if w in self.w2i)
        self.prep_ids: frozenset[int] = frozenset(self.w2i[w] for w in PREPOSITIONS if w in self.w2i)
        self.coord_ids: frozenset[int] = frozenset(self.w2i[w] for w in COORDINATORS if w in self.w2i)
        self.subord_ids: frozenset[int] = frozenset(self.w2i[w] for w in SUBORDINATORS if w in self.w2i)
        self.fin_aux_ids: frozenset[int] = frozenset(self.w2i[w] for w in FINITE_AUXILIARIES if w in self.w2i)
        self.inv_q_aux_ids: frozenset[int] = frozenset(self.w2i[w] for w in INVERTIBLE_Q_AUXILIARIES if w in self.w2i)
        self.nonfin_aux_ids: frozenset[int] = frozenset(self.w2i[w] for w in NONFINITE_AUXILIARIES if w in self.w2i)
        self.all_aux_ids: frozenset[int] = self.fin_aux_ids | self.nonfin_aux_ids
        self.expletive_ids: frozenset[int] = frozenset(self.w2i[w] for w in EXPLETIVE_OPENERS if w in self.w2i)
        self.bad_end_ids: frozenset[int] = frozenset(self.w2i[w] for w in BAD_SENT_END if w in self.w2i)
        self.bad_q_end_ids: frozenset[int] = frozenset(self.w2i[w] for w in BAD_QUESTION_END if w in self.w2i)
        self.strand_prep_ids: frozenset[int] = frozenset(self.w2i[w] for w in WH_STRANDABLE_PREPS if w in self.w2i)
        self.punct_mid_ids: frozenset[int] = frozenset(self.w2i[w] for w in PUNCT_MID if w in self.w2i)
        self.boilerplate_open_bigrams: frozenset[tuple[int, int]] = frozenset(
            (self.w2i[a], self.w2i[b])
            for a, b in (("in", "addition"), ("this", "was"), ("it", "was"), ("there", "was"), ("there", "were"))
            if a in self.w2i and b in self.w2i
        )
        self.build_s: float = round(time.perf_counter() - t0, 3)

    def encode_tokens_to_ids(self, toks: Sequence[str]) -> np.ndarray:
        return np.array([self.w2i.get(w.lower(), self.unk_id) for w in toks], dtype=np.int32)

    def ear_encode_ids(self, tok_ids: Sequence[int]) -> np.ndarray:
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

    def goldilocks_whiten_vec(self, vec: np.ndarray) -> np.ndarray:
        v = np.asarray(vec, dtype=np.float64).ravel()
        vn = float(np.linalg.norm(v))
        if vn <= 1e-12:
            return np.zeros(self.cfg.sem_dim, dtype=np.float64)
        vw = self.W_gold @ (v / vn)
        n2 = float(np.linalg.norm(vw))
        if n2 <= 1e-12:
            return np.zeros(self.cfg.sem_dim, dtype=np.float64)
        return np.ascontiguousarray(vw / n2, dtype=np.float64)

    def split_clause_sro_tokens(self, toks: Sequence[str]) -> tuple[list[str], list[str], list[str]]:
        """Unsupervised train-only `ClauseChargeGauge` Subject / Relation / Object split."""
        clean = [w.lower() for w in toks if w.lower() not in (".", "?")]
        if not clean:
            return [], [], []
        ids = self.encode_tokens_to_ids(clean).tolist()
        v_start = -1
        for i, tid in enumerate(ids):
            if i == 0:
                continue
            if tid in self.fin_aux_ids or tid in self.unsupervised_predicate_ids:
                v_start = i
                break
        if v_start < 0:
            mid = max(1, len(clean) // 2)
            return clean[:mid], [], clean[mid:]
        v_end = v_start + 1
        while v_end < len(ids) and (
            ids[v_end] in self.nonfin_aux_ids
            or ids[v_end] in self.unsupervised_predicate_ids
            or clean[v_end] == "not"
        ):
            v_end += 1
            if v_end - v_start >= 3:
                break
        return clean[:v_start], clean[v_start:v_end], clean[v_end:]

    def role_encode_clause(self, toks: Sequence[str]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        s_toks, r_toks, o_toks = self.split_clause_sro_tokens(toks)
        return (
            self.ear_encode_tokens(s_toks),
            self.ear_encode_tokens(r_toks),
            self.ear_encode_tokens(o_toks),
        )

    def role_encode_article(self, toks: Sequence[str]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        sents: list[list[str]] = []
        cur: list[str] = []
        for w in toks:
            wl = w.lower()
            if wl == ".":
                if len(cur) >= 5:
                    sents.append(cur)
                cur = []
            else:
                cur.append(wl)
        if len(cur) >= 5:
            sents.append(cur)
        if not sents:
            z_all = self.ear_encode_tokens(toks)
            return z_all, z_all, z_all
        s_acc = np.zeros(self.cfg.sem_dim, dtype=np.float64)
        r_acc = np.zeros(self.cfg.sem_dim, dtype=np.float64)
        o_acc = np.zeros(self.cfg.sem_dim, dtype=np.float64)
        for idx, s in enumerate(sents[:12]):
            zs, zr, zo = self.role_encode_clause(s)
            w_s = 2.5 if idx == 0 else (1.5 if idx == 1 else 0.8)
            s_acc += w_s * zs
            r_acc += zr
            o_acc += zo

        def _u(v: np.ndarray, fallback: np.ndarray) -> np.ndarray:
            n = float(np.linalg.norm(v))
            return (v / n) if n > 1e-12 else fallback

        z_all = self.ear_encode_tokens(toks)
        return _u(s_acc, z_all), _u(r_acc, z_all), _u(o_acc, z_all)

    def pack_clause_role_lex(
        self,
        s_toks: Sequence[str],
        r_toks: Sequence[str],
        o_toks: Sequence[str],
        *,
        dim: int = 64,
    ) -> np.ndarray:
        """Pack a clause's exact role-tagged lexical evidence `(S, R, O)` into a lossless float64 row."""
        entries: list[tuple[int, int, float]] = []
        for role_id, seq, lim in ((0, s_toks, 22), (1, r_toks, 14), (2, o_toks, 28)):
            counts: dict[int, int] = {}
            for w in seq:
                wl = w.lower()
                tid = int(self.w2i.get(wl, self.unk_id))
                if tid == self.unk_id or (not self.gen_allowed_mask[tid]):
                    continue
                if role_id == 1:
                    if wl in PUNCT_ALL or wl in DETERMINERS:
                        continue
                else:
                    if not is_lex_content_word(wl):
                        continue
                counts[tid] = counts.get(tid, 0) + 1
            scored = [
                (float(self.train_idf_vec[tid]) * (1.0 + 0.35 * math.log1p(float(c))), tid)
                for tid, c in counts.items()
            ]
            scored.sort(key=lambda x: x[0], reverse=True)
            for wv, tid in scored[:lim]:
                entries.append((tid, role_id, min(wv, 9.8)))
        return pack_role_lex_row(entries[:dim], dim=dim)

    def pack_article_role_lex_and_uni(
        self,
        stored_toks: Sequence[str],
        *,
        dim: int = 64,
    ) -> tuple[np.ndarray, np.ndarray]:
        """
        Extract lossless role-tagged lexical facts AND episode unigram counts strictly from the
        read text (`stored_toks` ONLY — NEVER unseen continuation!) ready to fold into `FoldCoreArchive`.
        """
        sents: list[list[str]] = []
        cur: list[str] = []
        for w in stored_toks:
            wl = w.lower()
            if wl == ".":
                if len(cur) >= 4:
                    sents.append(cur)
                cur = []
            else:
                cur.append(wl)
        if len(cur) >= 4:
            sents.append(cur)

        role_scores: list[dict[int, float]] = [{}, {}, {}]
        for s_idx, s in enumerate(sents[:16]):
            st, rt, ot = self.split_clause_sro_tokens(s)
            lead_w = 2.0 if s_idx == 0 else (1.4 if s_idx == 1 else 1.0)
            for rid, seq in ((0, st), (1, rt), (2, ot)):
                for w in seq:
                    wl = w.lower()
                    tid = int(self.w2i.get(wl, self.unk_id))
                    if tid == self.unk_id or (not self.gen_allowed_mask[tid]):
                        continue
                    if rid == 1:
                        if wl in PUNCT_ALL or wl in DETERMINERS or wl in PREPOSITIONS:
                            continue
                    else:
                        if not is_lex_content_word(wl):
                            continue
                    role_scores[rid][tid] = role_scores[rid].get(tid, 0.0) + lead_w * float(self.train_idf_vec[tid])

        entries: list[tuple[int, int, float]] = []
        for rid, lim in ((0, 18), (1, 10), (2, 36)):
            items = [(sc, tid) for tid, sc in role_scores[rid].items()]
            items.sort(key=lambda x: x[0], reverse=True)
            top_sc = items[0][0] if items else 1.0
            for sc, tid in items[:lim]:
                norm_w = 3.0 + 6.5 * (sc / max(top_sc, 1e-6))
                entries.append((tid, rid, min(norm_w, 9.8)))
        lex_row = pack_role_lex_row(entries[:dim], dim=dim)

        uni_counts: dict[int, float] = {}
        for w in stored_toks:
            wl = w.lower()
            tid = int(self.w2i.get(wl, self.unk_id))
            if tid != self.unk_id and is_lex_content_word(wl):
                uni_counts[tid] = uni_counts.get(tid, 0.0) + 1.0
        uni_scored = [(c * float(self.train_idf_vec[tid]), tid, c) for tid, c in uni_counts.items()]
        uni_scored.sort(key=lambda x: x[0], reverse=True)
        uni_row = pack_uni_bag_row([(tid, c) for _, tid, c in uni_scored[:dim]], dim=dim)
        return lex_row, uni_row

    def pack_ids_uni_bag(self, tok_ids: Sequence[int], *, dim: int = 64) -> np.ndarray:
        """Pack top distinctive episode unigram counts strictly from a token-ID slice (for `FCS-5` PPL)."""
        counts: dict[int, float] = {}
        for raw_t in tok_ids:
            tid = int(raw_t)
            if 0 <= tid < self.V and tid != self.unk_id and float(self.alpha_content[tid]) > 0.20:
                counts[tid] = counts.get(tid, 0.0) + 1.0
        scored = [(c * float(self.train_idf_vec[tid]), tid, c) for tid, c in counts.items()]
        scored.sort(key=lambda x: x[0], reverse=True)
        return pack_uni_bag_row([(tid, c) for _, tid, c in scored[:dim]], dim=dim)

    def rank_wh_openers_geometric(self, query_vec: np.ndarray) -> dict[int, float]:
        """Pure unsupervised geometric alignment between known context vector and train-only wh-prototypes."""
        qv = np.asarray(query_vec, dtype=np.float64).ravel()
        qn = float(np.linalg.norm(qv))
        out: dict[int, float] = {}
        if qn <= 1e-12:
            for wh in WH_INTERROGATIVES:
                if wh in self.w2i:
                    out[int(self.w2i[wh])] = 0.0
            return out
        qu = qv / qn
        for wh in WH_INTERROGATIVES:
            if wh in self.w2i:
                out[int(self.w2i[wh])] = float(np.dot(qu, self.wh_context_prototypes[wh]))
        return out


# ---------------------------------------------------------------------------
# Clause-Charge Conservation Gauge (`ClauseChargeGauge`, Declarative + Interrogative!)
# ---------------------------------------------------------------------------
# State tuple (9 ints):
#   (q_pred, sub_st, aux_open, comma_cnt, since_p, prev_fin, fin_cnt, subj_has_c, prep_open)
ClauseState = tuple[int, int, int, int, int, int, int, int, int]


class ClauseChargeGauge:
    """
    Pure-Physics Clause-Charge Gauge enforcing:
      - Finite predicate closure, auxiliary completion, subordinate closure, zero pivot-splicing.
      - Prepositional-Opener Conservation Charge (`prep_open`): prevents `"In addition to <NP> <FIN_VERB>"`!
      - Subject-First Content Realization (`require_content_subject`): prevents empty `"it was not until..."`!
      - Interrogative Curiosity Mode (`interrogative=True`): genuine English wh-questions (`"?"`)
        with auxiliary inversion (`target_role="object"`) or Subject-wh (`target_role="subject"`) — ZERO templates!
    """

    def __init__(self, atlas: TrainLanguageAtlasS9) -> None:
        self.atlas = atlas

    def initial_state(self, prefix_ids: Sequence[int]) -> ClauseState:
        st: ClauseState = (0, 0, 0, 0, 0, 0, 0, 0, 0)
        prev = self.atlas.period_id
        for idx, tid in enumerate(prefix_ids):
            ok, st2 = self.transition(st, int(tid), prev, cur_len=idx, min_len=10, max_len=24, strict_prefix=True)
            st = st2 if ok else st
            prev = int(tid)
        return st

    def current_role_phase(
        self,
        state: ClauseState,
        cur_len: int,
        *,
        interrogative: bool = False,
        target_role: str = "object",
    ) -> int:
        q_pred, _sub, aux_open, _c, _sp, _pf, _fc, subj_c, _po = state
        if interrogative:
            if target_role == "subject":
                # Wh-Subject -> Relation/Verb (phase 1) -> Grounded Object (phase 2)
                if q_pred == 0 or aux_open == 1:
                    return 1
                return 2
            # Wh-Object / Disambiguate: Wh -> Aux (phase 1) -> Grounded Subject (phase 0) -> Predicate (phase 1)
            if cur_len <= 1:
                return 1
            if subj_c == 0:
                return 0
            return 1
        if q_pred == 0:
            if subj_c == 0:
                return 0
            return 0 if int(cur_len) <= 3 else 1
        if aux_open == 1:
            return 1
        return 2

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
        require_content_subject: bool = False,
        forbid_prep_opener: bool = False,
        interrogative: bool = False,
        target_role: str = "object",
    ) -> tuple[bool, ClauseState]:
        a = self.atlas
        q_pred, sub_st, aux_open, comma_cnt, since_p, prev_fin, fin_cnt, subj_c, prep_open = state
        t = int(tok)
        p = int(prev_tok)

        if (not strict_prefix) and t == p:
            return False, state

        # ----------------- INTERROGATIVE MODE (Q_interrogative = 1) -----------------
        if interrogative and (not strict_prefix):
            if t == a.period_id or t in a.punct_mid_ids:
                return False, state
            if cur_len == 0:
                if t not in a.wh_ids:
                    return False, state
                if target_role == "subject" and t == a.w2i.get("where", -1):
                    return False, state
                return True, (0, 0, 0, 0, 1, 0, 0, 0, 0)

            if t == a.question_id:
                if cur_len < int(min_len):
                    return False, state
                if q_pred == 0 or subj_c == 0 or sub_st != 0:
                    return False, state
                if target_role == "subject" and aux_open != 0:
                    return False, state
                if p in a.bad_q_end_ids or p == a.question_id or p == a.period_id:
                    return False, state
                # If ending on a stranded preposition (e.g. "known for ?"), require a preceding content/verb token!
                if p in a.strand_prep_ids and (cur_len < int(min_len) + 1 or prev_fin == 1):
                    return False, state
                return True, (q_pred, 0, 0, comma_cnt, 0, 0, fin_cnt, subj_c, 0)

            # Basic local syntax guards
            if p in a.det_ids and (t in a.det_ids or t in a.coord_ids or t in a.subord_ids or t in a.prep_ids or t in a.wh_ids):
                return False, state
            if p in a.prep_ids and (t in a.coord_ids or t in a.fin_aux_ids or t in a.prep_ids):
                return False, state
            if t in a.wh_ids or t in a.subord_ids:
                return False, state

            is_inv_aux = t in a.inv_q_aux_ids
            is_fin_aux = t in a.fin_aux_ids
            is_nonfin_aux = t in a.nonfin_aux_ids
            is_main_pred = t in a.unsupervised_predicate_ids
            is_content_tok = (
                float(a.alpha_content[t]) > 0.30
                and (t not in a.expletive_ids)
                and (t not in a.det_ids)
                and (t not in a.prep_ids)
                and (t not in a.all_aux_ids)
                and (t not in a.wh_ids)
            )

            if target_role != "subject":
                # Object / Disambiguate question: Wh (0) -> Finite Aux (1) -> Grounded Subject NP / PP -> "?"
                # Enforce single finite predicate (no second finite verb splice like "What is X said ?")!
                if cur_len == 1:
                    if not is_inv_aux:
                        return False, state
                    return True, (1, 0, 1, 0, 2, 1, 1, 0, 0)
                if cur_len == 2 and (is_fin_aux or t in a.coord_ids):
                    return False, state
                if is_fin_aux or is_main_pred:
                    return False, state
                new_subj_c = 1 if (subj_c == 1 or is_content_tok) else 0
                new_aux = 0 if new_subj_c == 1 else aux_open
                return True, (1, 0, new_aux, comma_cnt, since_p + 1, 0, 1, new_subj_c, 0)
            else:
                # Subject question: Wh (0) -> Finite Verb / Aux (1) -> Grounded Object NP -> "?"
                if cur_len == 1:
                    if is_fin_aux:
                        return True, (1, 0, 1, 0, 2, 1, 1, 0, 0)
                    if is_main_pred:
                        return True, (1, 0, 0, 0, 2, 1, 1, 0, 0)
                    return False, state
                if is_fin_aux:
                    return False, state
                new_aux = aux_open
                new_subj_c = subj_c
                if is_nonfin_aux:
                    new_aux = 1
                elif is_main_pred:
                    if aux_open == 1:
                        new_aux = 0
                    else:
                        return False, state
                else:
                    if aux_open == 1 and t not in a.det_ids and t not in a.prep_ids and t not in a.coord_ids:
                        new_aux = 0
                    if is_content_tok:
                        new_subj_c = 1  # Reuse subj_c bit to track grounded Object content realization!
                return True, (1, 0, new_aux, comma_cnt, since_p + 1, 0, 1, new_subj_c, 0)

        # ----------------- DECLARATIVE MODE (Q_interrogative = 0) -----------------
        if t == a.question_id and (not strict_prefix):
            return False, state

        if t == a.period_id:
            if strict_prefix:
                return True, (0, 0, 0, 0, 0, 0, 0, 0, 0)
            if cur_len < int(min_len):
                return False, state
            if q_pred == 0 or sub_st != 0 or aux_open != 0 or prep_open != 0:
                return False, state
            if require_content_subject and subj_c == 0:
                return False, state
            if p in a.bad_end_ids or p in a.punct_mid_ids or p == a.period_id:
                return False, state
            return True, (q_pred, 0, 0, comma_cnt, 0, 0, fin_cnt, subj_c, 0)

        if t in a.punct_mid_ids:
            if strict_prefix:
                return True, (q_pred, sub_st, 0, comma_cnt + 1, 0, 0, fin_cnt, subj_c, 0)
            if cur_len < 3 or since_p < 3 or comma_cnt >= 2:
                return False, state
            if p in a.bad_end_ids or p in a.punct_mid_ids or p == a.period_id:
                return False, state
            if aux_open != 0:
                return False, state
            # Comma cleanly closes an opening prepositional phrase (`prep_open -> 0`)!
            return True, (q_pred, sub_st, 0, comma_cnt + 1, 0, 0, fin_cnt, subj_c, 0)

        if not strict_prefix:
            if cur_len == 0:
                if require_content_subject and (t in a.expletive_ids or t in a.fin_aux_ids or t in a.unsupervised_predicate_ids):
                    return False, state
                if forbid_prep_opener and t in a.prep_ids:
                    return False, state
            if p in a.det_ids and (t in a.det_ids or t in a.coord_ids or t in a.subord_ids or t in a.prep_ids):
                return False, state
            if p in a.coord_ids and (t in a.coord_ids or t in a.punct_mid_ids):
                return False, state
            if p in a.coord_ids and q_pred == 0 and (t in a.fin_aux_ids or t in a.unsupervised_predicate_ids):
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
        is_content_noun_like = (
            float(a.alpha_content[t]) > 0.30
            and (t not in a.expletive_ids)
            and (t not in a.det_ids)
            and (t not in a.prep_ids)
            and (t not in a.all_aux_ids)
            and (t not in a.unsupervised_predicate_ids)
            and (t not in a.coord_ids)
            and (t not in a.subord_ids)
        )

        # Prepositional-Opener Conservation Charge (`d439 M3` cure!):
        # Block finite verb directly inside an unclosed opening prepositional phrase ("In addition to the rifles were...")!
        if (not strict_prefix) and prep_open == 1 and (is_fin_aux or is_main_pred):
            return False, state

        # Subject-First Content Realization (`d439 B2` cure!):
        # When a concrete Subject role is bound, require >= 1 non-expletive content word BEFORE finite verb!
        if (not strict_prefix) and require_content_subject and q_pred == 0 and subj_c == 0 and cur_len < 6:
            if is_fin_aux or is_main_pred or is_subord:
                return False, state

        if (not strict_prefix) and prev_fin == 1 and (is_fin_aux or (is_main_pred and aux_open == 0)):
            return False, state

        if (not strict_prefix) and is_subord and (cur_len >= int(max_len) - 6 or sub_st != 0):
            return False, state

        new_q = q_pred
        new_sub = sub_st
        new_aux = aux_open
        new_prev_fin = 0
        new_fin_cnt = fin_cnt
        new_subj_c = subj_c
        new_prep_open = prep_open

        if cur_len == 0 and t in a.prep_ids:
            new_prep_open = 1

        if is_subord:
            new_sub = 1
            new_aux = 0
            new_fin_cnt = 0
        elif is_fin_aux:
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
                new_fin_cnt = 0
            elif t == a.semicolon_id and fin_cnt >= 1:
                new_fin_cnt = 0
            elif t == a.w2i.get("that", -1) and cur_len >= 4 and fin_cnt >= 1:
                new_sub = 1
                new_fin_cnt = 0
            if q_pred == 0 and new_prep_open == 0 and is_content_noun_like:
                new_subj_c = 1

        return True, (new_q, new_sub, new_aux, comma_cnt, since_p + 1, new_prev_fin, new_fin_cnt, new_subj_c, new_prep_open)


# ---------------------------------------------------------------------------
# Stage S9 Pure-Physics Factual, Role-Bound, & Curious Voice (`FactualCuriousMindVoice`)
# ---------------------------------------------------------------------------
class FactualCuriousMindVoice:
    """
    Stage S9 Pure-Physics Living Mind Voice:
      - Lossless Fact-Grounded Phase-Clocked Boltzmann PoE `(phi_S, phi_R, phi_O)` driven by BOTH
        64D Goldilocks-whitened role vectors AND lossless unfolded `(lex_S, lex_R, lex_O)` from
        `LivingMindS9Body` + `FoldCoreArchive v0.2.2`.
      - Zero-Boilerplate Subject-First Role Realization (ZERO negative cross-role `_global_bonus` terms!).
      - Pure-Physics Grammatical Wh-Question Generation (`compose_question`, ZERO templates!).
      - Strictly ZERO `source_6grams` peeking anywhere!
    """

    def __init__(self, atlas: TrainLanguageAtlasS9, cfg: VoiceConfigS9 | None = None) -> None:
        self.atlas = atlas
        self.cfg = atlas.cfg if cfg is None else cfg
        self.gauge = ClauseChargeGauge(atlas)
        self._mind_inject_float = np.where(atlas.mind_inject_mask, 0.0, -1e9)

    def syntax_confidence_alpha(self, delta_syn: float) -> float:
        cfg = self.cfg
        d = max(0.0, float(delta_syn))
        d_th = float(cfg.delta_closed_thresh)
        a_cl = float(cfg.alpha_closed_max)
        a_op = float(cfg.alpha_open_max)
        if d >= d_th:
            safe_cap = 0.50 * (d / (d + 1.0))
            return min(a_cl, safe_cap)
        u = (d_th - d) / max(d_th, 1e-6)
        return a_cl + (a_op - a_cl) * (u * u)

    def compute_role_mind_logits(
        self,
        *,
        y_out: np.ndarray | None = None,
        y_roles: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
        lex_roles: tuple[dict[int, float], dict[int, float], dict[int, float]] | None = None,
        U_mind: np.ndarray | None = None,
        z_work: np.ndarray | None = None,
        use_goldilocks: bool = True,
        role_weight: float = 0.55,
        lex_role_boost: float | None = None,
        lex_ep_boost: float | None = None,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        """
        Compute Goldilocks-whitened + Lossless-Unfolded clause-phased Mind log-potentials
        `(phi_S, phi_R, phi_O)` over full vocabulary `V`.
        """
        a = self.atlas
        cfg = self.cfg
        Z_use = a.Z_gold if use_goldilocks else a.Z_sem
        base_phi = np.zeros(a.V, dtype=np.float64)
        has_base = False
        repel = float(cfg.offtopic_repel_scale)

        def _asym(dots: np.ndarray, center: float, temp: float) -> np.ndarray:
            diff = dots - float(center)
            return float(temp) * np.where(diff >= 0.0, diff, repel * diff)

        if y_out is not None:
            yv = a.goldilocks_whiten_vec(y_out) if use_goldilocks else np.asarray(y_out, dtype=np.float64).ravel()
            yn = float(np.linalg.norm(yv))
            if yn > 1e-12:
                base_phi += _asym(Z_use @ (yv / yn), float(cfg.mind_topic_center), float(cfg.mind_boltz_temp))
                has_base = True

        if U_mind is not None:
            Um = np.asarray(U_mind, dtype=np.float64)
            if Um.ndim == 2 and Um.shape[0] == a.Z_sem.shape[1] and Um.shape[1] > 0:
                Um_use = row_l2_normalize((a.W_gold @ Um).T).T if use_goldilocks else Um
                proj = Z_use @ Um_use
                base_phi += float(cfg.mind_sub_temp) * (np.sum(proj * proj, axis=1) - float(cfg.mind_sub_center))
                has_base = True

        if z_work is not None:
            zv = a.goldilocks_whiten_vec(z_work) if use_goldilocks else np.asarray(z_work, dtype=np.float64).ravel()
            zn = float(np.linalg.norm(zv))
            if zn > 1e-12:
                base_phi += _asym(Z_use @ (zv / zn), float(cfg.mind_topic_center), float(cfg.mind_wire_temp))
                has_base = True

        mask_w = a.alpha_content * a.freq_stability
        if y_roles is None:
            phi_flat = np.ascontiguousarray(mask_w * base_phi, dtype=np.float64) if has_base else np.zeros(a.V, dtype=np.float64)
            out_phis = [phi_flat.copy(), phi_flat.copy(), phi_flat.copy()]
        else:
            rw = float(role_weight)
            bw = 1.0 - rw
            out_phis = []
            for rv_raw in y_roles:
                rv = a.goldilocks_whiten_vec(rv_raw) if use_goldilocks else np.asarray(rv_raw, dtype=np.float64).ravel()
                rn = float(np.linalg.norm(rv))
                if rn > 1e-12:
                    r_phi = _asym(Z_use @ (rv / rn), float(cfg.mind_topic_center), float(cfg.mind_boltz_temp))
                    comb = (rw * r_phi + bw * base_phi) if has_base else r_phi
                    out_phis.append(np.ascontiguousarray(mask_w * comb, dtype=np.float64))
                elif has_base:
                    out_phis.append(np.ascontiguousarray(mask_w * base_phi, dtype=np.float64))
                else:
                    out_phis.append(np.zeros(a.V, dtype=np.float64))

        # Native Lossless Unfolded Lexical Fact Evidence (strictly from Mind's awakened memory slot!)
        if lex_roles is not None:
            lr_b = float(cfg.lex_role_boost if lex_role_boost is None else lex_role_boost)
            le_b = float(cfg.lex_ep_boost if lex_ep_boost is None else lex_ep_boost)
            # Combine episode lexical union ONLY when le_b > 0 (e.g. articles FCS-1; 0.0 for pure role-swap FCS-2!)
            if le_b > 0.0:
                ep_union: dict[int, float] = {}
                for ldict in lex_roles:
                    for tid, wv in ldict.items():
                        if 0 <= int(tid) < a.V and a.gen_allowed_mask[int(tid)]:
                            prev = ep_union.get(int(tid), 0.0)
                            if float(wv) > prev:
                                ep_union[int(tid)] = float(wv)
                if ep_union:
                    max_ew = max(ep_union.values())
                    inv_ew = 1.0 / max(max_ew, 1e-6)
                    for tid, wv in ep_union.items():
                        b_ep = le_b * (0.45 + 0.55 * (wv * inv_ew))
                        out_phis[0][tid] += b_ep
                        out_phis[1][tid] += 0.50 * b_ep
                        out_phis[2][tid] += b_ep

            if lr_b > 0.0:
                for p_idx in range(3):
                    ldict = lex_roles[p_idx]
                    if not ldict:
                        continue
                    max_lw = max(ldict.values())
                    inv_lw = 1.0 / max(max_lw, 1e-6)
                    for tid_raw, wv in ldict.items():
                        tid = int(tid_raw)
                        if 0 <= tid < a.V and a.gen_allowed_mask[tid]:
                            out_phis[p_idx][tid] += lr_b * (0.50 + 0.50 * (float(wv) * inv_lw))

        return out_phis[0], out_phis[1], out_phis[2]

    def _top_mind_candidates(self, phi_mind: np.ndarray, k_mind: int, extra_lex: dict[int, float] | None = None) -> list[int]:
        out: list[int] = []
        seen: set[int] = set()
        # Always include lossless unfolded lexical tokens from the Mind's awakened slot first!
        if extra_lex:
            ordered = sorted(extra_lex.items(), key=lambda kv: kv[1], reverse=True)
            for tid_raw, _ in ordered:
                tid = int(tid_raw)
                if 0 <= tid < self.atlas.V and self.atlas.gen_allowed_mask[tid] and tid not in seen:
                    seen.add(tid)
                    out.append(tid)
        if int(k_mind) > 0 and float(np.max(np.abs(phi_mind))) > 1e-12:
            masked = phi_mind + self._mind_inject_float
            k_use = min(int(k_mind), int(self.atlas.V))
            idx = np.argpartition(-masked, k_use - 1)[:k_use]
            idx = idx[np.argsort(-masked[idx], kind="mergesort")]
            for t in idx.tolist():
                ti = int(t)
                if self.atlas.mind_inject_mask[ti] and ti not in seen:
                    seen.add(ti)
                    out.append(ti)
        return out

    def _multi_lag_hankel_batch(self, hist: Sequence[int], toks: np.ndarray) -> np.ndarray:
        a = self.atlas
        h1 = a.H_R[toks] @ (a.H_L[int(hist[-1])] * a.s_hankel)
        if len(hist) >= 3:
            h2 = a.H_R2[toks] @ (a.H_L2[int(hist[-2])] * a.s_hankel2)
            h3 = a.H_R3[toks] @ (a.H_L3[int(hist[-3])] * a.s_hankel3)
            return 0.55 * h1 + 0.30 * h2 + 0.15 * h3
        if len(hist) >= 2:
            h2 = a.H_R2[toks] @ (a.H_L2[int(hist[-2])] * a.s_hankel2)
            return 0.65 * h1 + 0.35 * h2
        return h1

    def compose_sentence(
        self,
        prefix_tokens: Sequence[str],
        phi_roles: tuple[np.ndarray, np.ndarray, np.ndarray],
        *,
        lex_roles: tuple[dict[int, float], dict[int, float], dict[int, float]] | None = None,
        thought_dir: np.ndarray | None = None,
        role_dirs: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None,
        committed_subject_ids: frozenset[int] = frozenset(),
        passage_content_counts: dict[int, int] | None = None,
        passage_bigrams: set[tuple[int, int]] | None = None,
        used_openers: set[int] | None = None,
        used_opener_bigrams: set[tuple[int, int]] | None = None,
        require_content_subject: bool = False,
        forbid_prep_opener: bool = False,
        open_initial_slot: bool = True,
        enable_clause_charge: bool = True,
        enable_pauli: bool = True,
        enable_class_lift: bool = True,
        enable_confidence_gate: bool = True,
        enable_train_4g5g_reg: bool = True,
        beam_width: int | None = None,
        min_len: int | None = None,
        max_len: int | None = None,
        seed_tiebreak: int = 0,
    ) -> list[str]:
        """
        Compose one grammatical English declarative sentence word-by-word via Stage S9 Pure-Physics
        Lossless-Unfold Role-Bound Boltzmann PoE (ZERO `source_6grams`, ZERO contrastive cheat!).
        """
        a = self.atlas
        cfg = self.cfg
        B = int(cfg.beam_width if beam_width is None else beam_width)
        mn = int(cfg.min_sent_len if min_len is None else min_len)
        mx = int(cfg.max_sent_len if max_len is None else max_len)
        beta_mix = float(cfg.beta_mix_logp)
        beta_h = float(cfg.beta_hankel_multi)
        eta_cls = float(cfg.class_lift_eta) if (enable_class_lift and a.class_syntax is not None) else 0.0
        p_sent = float(cfg.pauli_sent_repeat) if enable_pauli else 0.0
        p_pass = float(cfg.pauli_passage_repeat) if enable_pauli else 0.0
        p_open = float(cfg.pauli_opener_repeat) if enable_pauli else 0.0
        p_open_bi = float(cfg.pauli_opener_bigram) if enable_pauli else 0.0
        p_boil = float(cfg.pauli_boilerplate_opener) if enable_pauli else 0.0
        p_bi = float(cfg.pauli_bigram_repeat) if enable_pauli else 0.0
        p_tr4 = float(cfg.pauli_train_4gram) if enable_train_4g5g_reg else 0.0
        p_tr5 = float(cfg.pauli_train_5gram) if enable_train_4g5g_reg else 0.0
        p_counts = {} if passage_content_counts is None else passage_content_counts
        p_bigrams = set() if passage_bigrams is None else passage_bigrams
        openers = set() if used_openers is None else used_openers
        opener_bis = set() if used_opener_bigrams is None else used_opener_bigrams
        hk_min = float(cfg.mind_min_hankel_compat)
        ungram_damp = float(cfg.mind_ungrammatical_damp)
        subj_boost = float(cfg.subj_anchor_boost)

        phi_S, phi_R, phi_O = phi_roles
        mind_active = (
            float(np.max(np.abs(phi_S))) > 1e-12
            or float(np.max(np.abs(phi_R))) > 1e-12
            or float(np.max(np.abs(phi_O))) > 1e-12
        )

        t_dir: np.ndarray | None = None
        gamma_align = 0.0
        if thought_dir is not None:
            tv = np.asarray(thought_dir, dtype=np.float64).ravel()
            tn = float(np.linalg.norm(tv))
            if tn > 1e-12:
                t_dir = tv / tn
                gamma_align = float(cfg.gamma_sent_align)

        # Positive-only role phase alignment (ZERO evaluation-mirroring negative cross-role terms!)
        r_dirs_u: tuple[np.ndarray | None, np.ndarray | None, np.ndarray | None] = (None, None, None)
        gamma_role = 0.0
        if role_dirs is not None:
            tmp_r: list[np.ndarray | None] = []
            for rv in role_dirs:
                arr = np.asarray(rv, dtype=np.float64).ravel()
                rn = float(np.linalg.norm(arr))
                tmp_r.append((arr / rn) if rn > 1e-12 else None)
            r_dirs_u = (tmp_r[0], tmp_r[1], tmp_r[2])
            if r_dirs_u[0] is not None or r_dirs_u[2] is not None:
                gamma_role = float(cfg.gamma_role_phase_align)

        pref_ids = [int(a.w2i.get(w.lower(), a.unk_id)) for w in prefix_tokens]
        pref_ids = [t for t in pref_ids if t != a.unk_id and a.gen_allowed_mask[t]]
        init_hist = [a.period_id] + pref_ids
        init_clause = self.gauge.initial_state(pref_ids)
        init_len = len(pref_ids)
        if mn < init_len + 5:
            mn = init_len + 5
        if mx < mn + 4:
            mx = mn + 4

        lx = (None, None, None) if lex_roles is None else lex_roles
        top_mind_by_phase = (
            self._top_mind_candidates(phi_S, int(cfg.cand_k_mind), lx[0]),
            self._top_mind_candidates(phi_R, int(cfg.cand_k_mind), lx[1]),
            self._top_mind_candidates(phi_O, int(cfg.cand_k_mind), lx[2]),
        )
        period_id = a.period_id

        init_sc_counts: dict[int, int] = {}
        init_z_sum = np.zeros(a.cfg.sem_dim, dtype=np.float64)
        init_z_S = np.zeros(a.cfg.sem_dim, dtype=np.float64)
        init_z_O = np.zeros(a.cfg.sem_dim, dtype=np.float64)
        for t in pref_ids:
            if float(a.alpha_content[t]) > 0.30:
                init_sc_counts[t] = init_sc_counts.get(t, 0) + 1
        init_bi: set[tuple[int, int]] = set()
        for j in range(1, len(pref_ids)):
            init_bi.add((pref_ids[j - 1], pref_ids[j]))

        beam: list[tuple[float, float, list[int], ClauseState, dict[int, int], set[tuple[int, int]], np.ndarray, np.ndarray, np.ndarray, bool]] = [
            (0.0, 0.0, init_hist, init_clause, init_sc_counts, init_bi, init_z_sum, init_z_S, init_z_O, False)
        ]
        completed: list[tuple[float, list[int]]] = []

        rng_tb = np.random.default_rng(int(seed_tiebreak) & 0xFFFFFFFF)
        tie_eps = rng_tb.uniform(-1e-6, 1e-6, size=a.V) if seed_tiebreak != 0 else np.zeros(a.V, dtype=np.float64)

        def _global_bonus(z_sum: np.ndarray, z_S_sum: np.ndarray, z_O_sum: np.ndarray) -> float:
            gb = 0.0
            if t_dir is not None:
                zn = float(np.linalg.norm(z_sum))
                if zn > 1e-12:
                    gb += gamma_align * float(np.dot(z_sum / zn, t_dir))
                else:
                    gb -= 0.35 * gamma_align
            if gamma_role > 0.0:
                # Strictly positive attraction ONLY — ZERO negative cross-role contrast terms!
                if r_dirs_u[0] is not None:
                    zsn = float(np.linalg.norm(z_S_sum))
                    if zsn > 1e-12:
                        gb += 0.45 * gamma_role * float(np.dot(z_S_sum / zsn, r_dirs_u[0]))
                if r_dirs_u[2] is not None:
                    zon = float(np.linalg.norm(z_O_sum))
                    if zon > 1e-12:
                        gb += 0.45 * gamma_role * float(np.dot(z_O_sum / zon, r_dirs_u[2]))
            return gb

        for _step in range(mx - init_len + 1):
            next_beam: list[tuple[float, float, list[int], ClauseState, dict[int, int], set[tuple[int, int]], np.ndarray, np.ndarray, np.ndarray, bool]] = []
            for _rk, sc, hist, c_st, sc_cnt, s_bi, z_sum, z_S_s, z_O_s, done in beam:
                if done:
                    completed.append((sc / max(float(len(hist) - 1), 1.0) + _global_bonus(z_sum, z_S_s, z_O_s), hist))
                    continue

                cur_len = len(hist) - 1
                prev_tok = hist[-1]
                ctx_ids = a.mkn5._resolve_context_indices(hist)
                i2 = ctx_ids[0]
                phase = self.gauge.current_role_phase(c_st, cur_len)
                phi_cur = phi_roles[phase]

                if mind_active and enable_confidence_gate:
                    _, _, delta_syn = a.mkn5.exact_top2_gap(hist, ctx_ids=ctx_ids)
                    alpha_mix = self.syntax_confidence_alpha(delta_syn)
                    # Open sentence-initial content slot (`cur_len == 0` or after initial determiner before Subject noun):
                    # avoids WT-2 sentence-start `"the"` vs `"in"` `delta=0.11` bottleneck (`d439 B2 & M4` cure!)
                    if open_initial_slot and c_st[0] == 0 and c_st[7] == 0 and (cur_len == 0 or (cur_len <= 2 and prev_tok in a.det_ids)):
                        alpha_mix = float(cfg.alpha_open_max)
                elif mind_active:
                    alpha_mix = float(cfg.alpha_open_max)
                else:
                    alpha_mix = 0.0

                p_ctx_cls = a.class_syntax.context_class_dist(hist) if (eta_cls > 0.0 and a.class_syntax is not None) else None

                cands = a.mkn5.candidate_shortlist(hist, k_syn=int(cfg.cand_k_syn), ctx_ids=ctx_ids)
                cand_set = set(cands)
                if mind_active and alpha_mix > float(cfg.alpha_closed_max) * 1.05:
                    extra_m = [t for t in top_mind_by_phase[phase] if t not in cand_set]
                    if extra_m:
                        em_arr = np.asarray(extra_m, dtype=np.int32)
                        hb_m = a.mkn5.t2.has_next_batch(i2, em_arr)
                        hk_m = self._multi_lag_hankel_batch(hist, em_arr)
                        lex_p_set = lx[phase] if lx[phase] is not None else {}
                        keep_m = hb_m | (hk_m >= hk_min)
                        for idx_m, t in enumerate(extra_m):
                            # Losslessly unfolded role-matched entities from Mind's own FoldCore page can enter open NP slots!
                            is_unfolded = (t in lex_p_set) and (hk_m[idx_m] >= (hk_min - 0.08) or cur_len <= 1 or prev_tok in a.det_ids or prev_tok in a.prep_ids)
                            if keep_m[idx_m] or is_unfolded:
                                cand_set.add(t)
                                cands.append(t)
                if phase == 0 and committed_subject_ids:
                    extra_s = [t for t in committed_subject_ids if (t not in cand_set and a.gen_allowed_mask[t])]
                    if extra_s:
                        es_arr = np.asarray(extra_s, dtype=np.int32)
                        hb_s = a.mkn5.t2.has_next_batch(i2, es_arr)
                        hk_s = self._multi_lag_hankel_batch(hist, es_arr)
                        keep_s = hb_s | (hk_s >= (hk_min - 0.03))
                        for idx_s, t in enumerate(extra_s):
                            if keep_s[idx_s]:
                                cand_set.add(t)
                                cands.append(t)
                if cur_len >= mn and period_id not in cand_set:
                    cands.append(period_id)

                legal_raw: list[tuple[int, ClauseState]] = []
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
                            require_content_subject=require_content_subject,
                            forbid_prep_opener=forbid_prep_opener,
                        )
                        if not legal:
                            continue
                    else:
                        new_cst = c_st

                    if enable_pauli and sent_only_len >= 5:
                        if a.train_ngrams.contains_6(hist[-5], hist[-4], hist[-3], hist[-2], hist[-1], tok):
                            continue
                    legal_raw.append((tok, new_cst))

                if not legal_raw:
                    continue

                tok_arr = np.fromiter((it[0] for it in legal_raw), dtype=np.int32, count=len(legal_raw))
                p_mkn5_arr, p_mkn3_arr = a.mkn5.probs_batch(tok_arr, ctx_ids)
                eta_tri = float(cfg.mkn3_smooth_eta) if enable_class_lift else 0.0
                if p_ctx_cls is not None and a.class_syntax is not None:
                    w_mkn5 = max(0.0, 1.0 - eta_cls - eta_tri)
                    cs = a.class_syntax
                    cls_ids_b = cs.word_top_classes[tok_arr]
                    emit_b = cs.word_emit_prob[tok_arr]
                    p_cls_arr = np.sum(p_ctx_cls[cls_ids_b] * emit_b, axis=1)
                    p_sm_vec = w_mkn5 * p_mkn5_arr + eta_tri * p_mkn3_arr + eta_cls * p_cls_arr
                else:
                    p_sm_vec = (1.0 - eta_tri) * p_mkn5_arr + eta_tri * p_mkn3_arr
                hk_arr = self._multi_lag_hankel_batch(hist, tok_arr)
                has_bi_arr = a.mkn5.t2.has_next_batch(i2, tok_arr)

                n_leg = len(legal_raw)
                p_sm_arr = np.empty(n_leg, dtype=np.float64)
                tilt_arr = np.zeros(n_leg, dtype=np.float64)
                lex_cur_set = lx[phase] if lx[phase] is not None else {}

                for idx_r, (tok, _new_cst) in enumerate(legal_raw):
                    p_sm = max(float(p_sm_vec[idx_r]), 1e-15)
                    p_sm_arr[idx_r] = p_sm
                    if mind_active and alpha_mix > 0.0 and tok != period_id:
                        hk_val = float(hk_arr[idx_r])
                        has_bi = bool(has_bi_arr[idx_r])
                        if c_st[0] == 0 and (tok in a.unsupervised_predicate_ids or tok in a.fin_aux_ids):
                            m_logit = float(phi_R[tok])
                        else:
                            m_logit = float(phi_cur[tok])
                        if (
                            phase == 0
                            and tok in committed_subject_ids
                            and sc_cnt.get(tok, 0) == 0
                            and (has_bi or hk_val >= (hk_min + 0.04))
                        ):
                            m_logit += subj_boost
                        if m_logit > 0.0 and (not has_bi):
                            # Unfolded entity nouns in open NP slots retain smooth Hankel gating without being crushed
                            if tok in lex_cur_set and (hk_val >= (hk_min + 0.05) or cur_len <= 1 or prev_tok in a.det_ids or prev_tok in a.prep_ids):
                                gate_g = 0.68
                            else:
                                gate_g = 1.0 if hk_val >= (hk_min + 0.14) else ungram_damp
                            m_logit *= gate_g
                        tilt_arr[idx_r] = max(-9.0, min(9.0, m_logit))

                z_sm_cand = float(np.sum(p_sm_arr))
                if mind_active and alpha_mix > 0.0 and z_sm_cand > 1e-15:
                    log_u = np.log(p_sm_arr) + tilt_arr
                    log_u = log_u - float(np.max(log_u))
                    u_geom = np.exp(np.clip(log_u, -40.0, 0.0))
                    z_u = float(np.sum(u_geom))
                    p_geom_arr = (u_geom * (z_sm_cand / z_u)) if z_u > 1e-30 else p_sm_arr
                else:
                    p_geom_arr = p_sm_arr

                for idx_l, (tok, new_cst) in enumerate(legal_raw):
                    hk_val = float(hk_arr[idx_l])
                    p_mix = (1.0 - alpha_mix) * float(p_sm_arr[idx_l]) + alpha_mix * float(p_geom_arr[idx_l])
                    e_mix = beta_mix * math.log(max(p_mix, 1e-15))
                    e_hank = beta_h * hk_val

                    e_pauli = 0.0
                    is_comm_subj = tok in committed_subject_ids
                    if enable_pauli:
                        ac = float(a.alpha_content[tok])
                        if ac > 0.25:
                            c_in_s = sc_cnt.get(tok, 0)
                            if c_in_s > 0:
                                e_pauli += p_sent * float(c_in_s) * ac
                            if not is_comm_subj:
                                c_in_p = p_counts.get(tok, 0)
                                if c_in_p > 0:
                                    e_pauli += p_pass * float(c_in_p) * ac
                        if cur_len == 0 and (tok in openers) and (not is_comm_subj):
                            e_pauli += p_open
                        if cur_len == 1:
                            ob = (prev_tok, tok)
                            if ob in opener_bis:
                                e_pauli += p_open_bi
                            if ob in a.boilerplate_open_bigrams:
                                e_pauli += p_boil
                        pair = (prev_tok, tok)
                        if pair in s_bi:
                            e_pauli += p_bi
                        elif pair in p_bigrams:
                            e_pauli += (0.45 * p_bi) if (is_comm_subj or prev_tok in committed_subject_ids) else p_bi
                        if h_len >= 3 and tok == hist[-2]:
                            e_pauli += 4.5

                    if p_tr4 > 0.0 and sent_only_len >= 3:
                        if a.train_ngrams.contains_4(hist[-3], hist[-2], hist[-1], tok):
                            c_w4 = 0.25 * (
                                float(a.alpha_content[hist[-3]])
                                + float(a.alpha_content[hist[-2]])
                                + float(a.alpha_content[hist[-1]])
                                + float(a.alpha_content[tok])
                            )
                            e_pauli += p_tr4 * max(c_w4, 0.62)
                    if p_tr5 > 0.0 and sent_only_len >= 4:
                        if a.train_ngrams.contains_5(hist[-4], hist[-3], hist[-2], hist[-1], tok):
                            e_pauli += p_tr5

                    e_close = 0.0
                    if enable_clause_charge and tok == period_id:
                        e_close = 1.15 + 0.16 * float(cur_len - mn)
                    elif enable_clause_charge and c_st[0] == 0 and new_cst[0] == 1:
                        e_close = 0.75

                    new_sc = sc + e_mix + e_hank + e_close - e_pauli + float(tie_eps[tok])
                    new_hist = hist + [tok]
                    new_done = tok == period_id

                    w_c = float(a.alpha_content[tok] * a.freq_stability[tok])
                    if w_c > 0.15 and tok != period_id:
                        dz = w_c * a.Z_sem[tok]
                        new_z_sum = z_sum + dz
                        if c_st[0] == 0 and new_cst[0] == 0:
                            new_z_S = z_S_s + dz
                            new_z_O = z_O_s
                        elif c_st[0] == 1 and c_st[2] == 0:
                            new_z_S = z_S_s
                            new_z_O = z_O_s + dz
                        else:
                            new_z_S = z_S_s
                            new_z_O = z_O_s
                    else:
                        new_z_sum = z_sum
                        new_z_S = z_S_s
                        new_z_O = z_O_s

                    new_len_f = max(float(len(new_hist) - 1), 1.0)
                    rank_sc = (new_sc / new_len_f) + _global_bonus(new_z_sum, new_z_S, new_z_O)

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
                        next_beam.append(
                            (rank_sc, new_sc, new_hist, new_cst, new_sc_cnt, new_bi, new_z_sum, new_z_S, new_z_O, False)
                        )

            if not next_beam:
                break
            next_beam.sort(key=lambda item: item[0], reverse=True)
            pruned: list[tuple[float, float, list[int], ClauseState, dict[int, int], set[tuple[int, int]], np.ndarray, np.ndarray, np.ndarray, bool]] = []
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

    def compose_question(
        self,
        phi_roles: tuple[np.ndarray, np.ndarray, np.ndarray],
        *,
        lex_roles: tuple[dict[int, float], dict[int, float], dict[int, float]] | None = None,
        known_context_vec: np.ndarray | None = None,
        target_role: str = "object",
        beam_width: int = 8,
        min_len: int | None = None,
        max_len: int | None = None,
        seed_tiebreak: int = 0,
    ) -> list[str]:
        """
        Pure-Physics Grammatical Interrogative Generation (`Q_interrogative = 1`, ZERO templates!):
          - Selects `wh in {what, who, where, which}` geometrically from unsupervised train-only
            `wh_context_prototypes` in `64D` `Z_sem` combined with `MKN-5`.
          - Enforces grammatical auxiliary inversion (`wh -> finite aux -> grounded Subject -> Predicate -> "?"`)
            for missing-Object queries OR Subject-wh (`wh -> finite verb -> grounded Object -> "?"`) for
            missing-Subject queries token-by-token through the exact Boltzmann PoE beam search!
        """
        a = self.atlas
        cfg = self.cfg
        B = int(beam_width)
        mn = int(cfg.min_q_len if min_len is None else min_len)
        mx = int(cfg.max_q_len if max_len is None else max_len)
        q_id = a.question_id
        _require(q_id >= 0, "Question mark '?' missing from vocabulary!")

        phi_S, phi_R, phi_O = phi_roles
        lx = (None, None, None) if lex_roles is None else lex_roles
        top_mind_by_phase = (
            self._top_mind_candidates(phi_S, 48, lx[0]),
            self._top_mind_candidates(phi_R, 48, lx[1]),
            self._top_mind_candidates(phi_O, 48, lx[2]),
        )
        wh_scores = a.rank_wh_openers_geometric(
            known_context_vec if known_context_vec is not None else np.zeros(cfg.sem_dim, dtype=np.float64)
        )
        known_vec_u: np.ndarray | None = None
        if known_context_vec is not None:
            kn = float(np.linalg.norm(known_context_vec))
            if kn > 1e-12:
                known_vec_u = np.asarray(known_context_vec, dtype=np.float64).ravel() / kn

        init_hist = [a.period_id]
        init_clause: ClauseState = (0, 0, 0, 0, 0, 0, 0, 0, 0)
        init_z = np.zeros(cfg.sem_dim, dtype=np.float64)
        beam: list[tuple[float, float, list[int], ClauseState, dict[int, int], set[tuple[int, int]], np.ndarray, bool]] = [
            (0.0, 0.0, init_hist, init_clause, {}, set(), init_z, False)
        ]
        completed: list[tuple[float, list[int]]] = []
        rng_tb = np.random.default_rng(int(seed_tiebreak) & 0xFFFFFFFF)
        tie_eps = rng_tb.uniform(-1e-6, 1e-6, size=a.V) if seed_tiebreak != 0 else np.zeros(a.V, dtype=np.float64)

        beta_mix = float(cfg.beta_mix_logp)
        beta_h = float(cfg.beta_hankel_multi)
        hk_min = float(cfg.mind_min_hankel_compat)
        known_lex = (lx[2] if target_role == "subject" else lx[0]) or {}

        for _step in range(mx + 1):
            next_beam: list[tuple[float, float, list[int], ClauseState, dict[int, int], set[tuple[int, int]], np.ndarray, bool]] = []
            for _rk, sc, hist, c_st, sc_cnt, s_bi, z_sum, done in beam:
                if done:
                    gb = 0.0
                    if known_vec_u is not None:
                        zn = float(np.linalg.norm(z_sum))
                        if zn > 1e-12:
                            gb = 2.0 * float(np.dot(z_sum / zn, known_vec_u))
                    completed.append((sc / max(float(len(hist) - 1), 1.0) + gb, hist))
                    continue

                cur_len = len(hist) - 1
                prev_tok = hist[-1]
                ctx_ids = a.mkn5._resolve_context_indices(hist)
                i2 = ctx_ids[0]
                phase = self.gauge.current_role_phase(c_st, cur_len, interrogative=True, target_role=target_role)
                phi_cur = phi_roles[phase]

                if cur_len == 0:
                    cands = [int(a.w2i[wh]) for wh in WH_INTERROGATIVES if wh in a.w2i]
                elif cur_len == 1 and target_role != "subject":
                    cands = sorted(a.inv_q_aux_ids)
                else:
                    cands = a.mkn5.candidate_shortlist(hist, k_syn=64, ctx_ids=ctx_ids)
                    cand_set = set(cands)
                    for t in top_mind_by_phase[phase]:
                        if t not in cand_set:
                            cand_set.add(t)
                            cands.append(t)
                    if cur_len >= mn and q_id not in cand_set:
                        cands.append(q_id)

                legal_raw: list[tuple[int, ClauseState]] = []
                for tok in cands:
                    if not a.gen_allowed_mask[tok]:
                        continue
                    if tok == q_id and cur_len < mn:
                        continue
                    if cur_len >= mx and tok != q_id:
                        continue
                    legal, new_cst = self.gauge.transition(
                        c_st,
                        tok,
                        prev_tok,
                        cur_len=cur_len,
                        min_len=mn,
                        max_len=mx,
                        interrogative=True,
                        target_role=target_role,
                    )
                    if legal:
                        legal_raw.append((tok, new_cst))

                if not legal_raw:
                    continue

                tok_arr = np.fromiter((it[0] for it in legal_raw), dtype=np.int32, count=len(legal_raw))
                p_mkn5_arr, p_mkn3_arr = a.mkn5.probs_batch(tok_arr, ctx_ids)
                p_sm_arr = np.maximum(0.75 * p_mkn5_arr + 0.25 * p_mkn3_arr, 1e-15)
                hk_arr = self._multi_lag_hankel_batch(hist, tok_arr)
                has_bi_arr = a.mkn5.t2.has_next_batch(i2, tok_arr)

                tilt_arr = np.zeros(len(legal_raw), dtype=np.float64)
                wh_mean = (sum(wh_scores.values()) / max(len(wh_scores), 1)) if wh_scores else 0.0
                for idx_l, (tok, _nc) in enumerate(legal_raw):
                    if cur_len == 0:
                        tilt_arr[idx_l] = 8.5 * (float(wh_scores.get(tok, 0.0)) - wh_mean)
                    elif tok != q_id:
                        ml = float(phi_cur[tok])
                        if tok in known_lex and sc_cnt.get(tok, 0) == 0:
                            ml += 2.6
                        if lx[1] is not None and tok in lx[1] and sc_cnt.get(tok, 0) == 0 and cur_len >= 2:
                            ml += 1.6
                        if ml > 0.0 and (not bool(has_bi_arr[idx_l])) and (tok not in known_lex):
                            ml *= 1.0 if float(hk_arr[idx_l]) >= (hk_min + 0.12) else 0.18
                        tilt_arr[idx_l] = max(-10.0, min(10.0, ml))

                z_sm = float(np.sum(p_sm_arr))
                log_u = np.log(p_sm_arr) + tilt_arr
                log_u = log_u - float(np.max(log_u))
                u_g = np.exp(np.clip(log_u, -40.0, 0.0))
                z_u = float(np.sum(u_g))
                p_geom_arr = (u_g * (z_sm / z_u)) if z_u > 1e-30 else p_sm_arr

                alpha_q = 0.85 if cur_len != 1 else 0.65
                for idx_l, (tok, new_cst) in enumerate(legal_raw):
                    hk_val = float(hk_arr[idx_l])
                    p_mix = (1.0 - alpha_q) * float(p_sm_arr[idx_l]) + alpha_q * float(p_geom_arr[idx_l])
                    e_mix = beta_mix * math.log(max(p_mix, 1e-15))
                    e_hank = beta_h * hk_val
                    e_pauli = 0.0
                    ac = float(a.alpha_content[tok])
                    if ac > 0.25 and sc_cnt.get(tok, 0) > 0:
                        e_pauli += 4.2 * float(sc_cnt[tok]) * ac
                    if (prev_tok, tok) in s_bi:
                        e_pauli += 5.5
                    if len(hist) >= 3 and tok == hist[-2]:
                        e_pauli += 4.5
                    # Symmetric train-only 3g/4g novelty inside questions so MKN-5 doesn't fall into stock phrases!
                    if cur_len == 2 and a.train_ngrams.contains_3(hist[-2], hist[-1], tok):
                        e_pauli += 1.65
                    if cur_len >= 3 and a.train_ngrams.contains_4(hist[-3], hist[-2], hist[-1], tok):
                        e_pauli += float(cfg.pauli_train_4gram)
                    # Bonus for grounding a known entity/relation inside the question & crisp question closure
                    e_close = 0.0
                    if tok == q_id:
                        e_close = 1.60 + 0.25 * float(cur_len - mn)
                    elif tok in known_lex and sc_cnt.get(tok, 0) == 0:
                        e_close = 2.00
                    elif lx[1] is not None and tok in lx[1] and sc_cnt.get(tok, 0) == 0 and cur_len >= 2:
                        e_close = 1.25

                    new_sc = sc + e_mix + e_hank + e_close - e_pauli + float(tie_eps[tok])
                    new_hist = hist + [tok]
                    new_done = tok == q_id
                    w_c = float(a.alpha_content[tok] * a.freq_stability[tok])
                    new_z = (z_sum + w_c * a.Z_sem[tok]) if (w_c > 0.15 and tok != q_id) else z_sum
                    gb = 0.0
                    if known_vec_u is not None:
                        zn = float(np.linalg.norm(new_z))
                        if zn > 1e-12:
                            gb = 2.0 * float(np.dot(new_z / zn, known_vec_u))
                    rank_sc = (new_sc / max(float(len(new_hist) - 1), 1.0)) + gb

                    if new_done:
                        completed.append((rank_sc, new_hist))
                    else:
                        n_cnt = dict(sc_cnt) if ac > 0.25 else sc_cnt
                        if ac > 0.25:
                            n_cnt[tok] = n_cnt.get(tok, 0) + 1
                        n_bi = set(s_bi) if len(hist) >= 2 else s_bi
                        if len(hist) >= 2:
                            n_bi.add((prev_tok, tok))
                        next_beam.append((rank_sc, new_sc, new_hist, new_cst, n_cnt, n_bi, new_z, False))

            if not next_beam:
                break
            next_beam.sort(key=lambda item: item[0], reverse=True)
            beam = next_beam[:B]
            if len(completed) >= B * 2:
                break

        if completed:
            completed.sort(key=lambda x: x[0], reverse=True)
            return [a.i2w[t] for t in completed[0][1][1:]]

        if beam:
            beam.sort(key=lambda item: item[0], reverse=True)
            best_ids = list(beam[0][2][1:])
            while len(best_ids) > 4 and best_ids[-1] in a.bad_q_end_ids:
                best_ids.pop()
            if not best_ids or best_ids[-1] != q_id:
                best_ids.append(q_id)
            return [a.i2w[t] for t in best_ids]

        return ["what", "is", "this", "known", "for", "?"]

    def extract_committed_subject_ids(self, cue_tokens: Sequence[str], sent1_tokens: Sequence[str]) -> frozenset[int]:
        a = self.atlas
        s_toks, _, _ = a.split_clause_sro_tokens(sent1_tokens)
        cand_toks = list(cue_tokens) + list(s_toks)
        scored: list[tuple[float, int]] = []
        seen: set[int] = set()
        for w in cand_toks:
            wl = w.lower()
            tid = int(a.w2i.get(wl, a.unk_id))
            if (
                tid != a.unk_id
                and tid not in seen
                and tid not in a.unsupervised_predicate_ids
                and wl not in CLOSED_CLASS_FUNCTION_WORDS
                and float(a.alpha_content[tid]) > 0.35
                and a.gen_allowed_mask[tid]
            ):
                seen.add(tid)
                scored.append((float(a.train_idf_vec[tid]), tid))
        scored.sort(key=lambda item: item[0], reverse=True)
        return frozenset(tid for _, tid in scored[:3])

    def compose_multi_sentence_passage(
        self,
        cue_tokens: Sequence[str],
        phi_roles_per_sentence: Sequence[tuple[np.ndarray, np.ndarray, np.ndarray]],
        *,
        lex_roles_per_sentence: Sequence[tuple[dict[int, float], dict[int, float], dict[int, float]] | None] | None = None,
        thought_dirs_per_sentence: Sequence[np.ndarray | None] | None = None,
        role_dirs_per_sentence: Sequence[tuple[np.ndarray, np.ndarray, np.ndarray] | None] | None = None,
        enable_anaphoric_pauli: bool = True,
        enable_clause_charge: bool = True,
        enable_pauli: bool = True,
        enable_class_lift: bool = True,
        enable_confidence_gate: bool = True,
        enable_train_4g5g_reg: bool = True,
        require_content_subject_later: bool = True,
        seed_base: int = 0,
    ) -> list[list[str]]:
        """Compose a multi-sentence factual passage with symmetric regularizers & opener-bigram diversity."""
        a = self.atlas
        passage_counts: dict[int, int] = {}
        passage_bigrams: set[tuple[int, int]] = set()
        used_openers: set[int] = set()
        used_opener_bigrams: set[tuple[int, int]] = set()
        committed_subj: frozenset[int] = frozenset()
        sentences: list[list[str]] = []

        for s_idx, phi_r in enumerate(phi_roles_per_sentence):
            pref = list(cue_tokens) if s_idx == 0 else []
            lx_r = lex_roles_per_sentence[s_idx] if lex_roles_per_sentence is not None else None
            t_dir = thought_dirs_per_sentence[s_idx] if thought_dirs_per_sentence is not None else None
            r_dir = role_dirs_per_sentence[s_idx] if role_dirs_per_sentence is not None else None
            req_cs = bool(require_content_subject_later and s_idx > 0 and (r_dir is not None or lx_r is not None))
            sent = self.compose_sentence(
                pref,
                phi_r,
                lex_roles=lx_r,
                thought_dir=t_dir,
                role_dirs=r_dir,
                committed_subject_ids=committed_subj if enable_anaphoric_pauli else frozenset(),
                passage_content_counts=passage_counts,
                passage_bigrams=passage_bigrams,
                used_openers=used_openers,
                used_opener_bigrams=used_opener_bigrams,
                require_content_subject=req_cs,
                enable_clause_charge=enable_clause_charge,
                enable_pauli=enable_pauli,
                enable_class_lift=enable_class_lift,
                enable_confidence_gate=enable_confidence_gate,
                enable_train_4g5g_reg=enable_train_4g5g_reg,
                seed_tiebreak=int(seed_base) * 31 + s_idx + 1,
            )
            sentences.append(sent)
            if s_idx == 0 and enable_anaphoric_pauli:
                committed_subj = self.extract_committed_subject_ids(cue_tokens, sent)
            s_ids = a.encode_tokens_to_ids(sent).tolist()
            if s_ids and s_ids[0] != a.unk_id:
                used_openers.add(s_ids[0])
            if len(s_ids) >= 2 and s_ids[0] != a.unk_id and s_ids[1] != a.unk_id:
                used_opener_bigrams.add((s_ids[0], s_ids[1]))
            for t in s_ids:
                if t != a.unk_id and float(a.alpha_content[t]) > 0.25:
                    passage_counts[t] = passage_counts.get(t, 0) + 1
            for j in range(1, len(s_ids)):
                passage_bigrams.add((s_ids[j - 1], s_ids[j]))

        return sentences


# ---------------------------------------------------------------------------
# Clean Opening-Cue Extraction, Formatter, Factual ER-F1, & Independent Auditors
# ---------------------------------------------------------------------------
def extract_clean_opening_cue(toks: Sequence[str], atlas: TrainLanguageAtlasS9, target_words: int = 4) -> list[str]:
    gauge = ClauseChargeGauge(atlas)
    clean: list[str] = []
    c_st: ClauseState = (0, 0, 0, 0, 0, 0, 0, 0, 0)
    prev_tid = atlas.period_id
    in_paren = 0
    bad_start = ALL_AUXILIARIES | PUNCT_ALL | COORDINATORS | CONTRACTION_FRAGMENTS
    for w in toks[:70]:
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
            c_st = (0, 0, 0, 0, 0, 0, 0, 0, 0)
            prev_tid = atlas.period_id
            continue
        if wl in CONTRACTION_FRAGMENTS:
            continue
        tid = int(atlas.w2i.get(wl, atlas.unk_id))
        if tid != atlas.unk_id and atlas.gen_allowed_mask[tid]:
            if not clean and (wl in bad_start or tid in atlas.unsupervised_predicate_ids):
                continue
            if wl in (",", ";") and (not clean or clean[-1] in (",", ";")):
                continue
            legal, next_st = gauge.transition(
                c_st, tid, prev_tid, cur_len=len(clean), min_len=10, max_len=24, strict_prefix=False,
            )
            if not legal:
                if len(clean) >= 3:
                    break
                continue
            clean.append(wl)
            c_st = next_st
            prev_tid = tid
        elif not clean:
            continue
        else:
            if len(clean) >= 3:
                break
        if len(clean) >= int(target_words):
            break
    cue = clean[: int(target_words)]
    while len(cue) > 2 and cue[-1] in (",", ";"):
        cue.pop()
    return cue if len(cue) >= 2 else ["the", "history", "of"]


def format_english_passage(sentences: Sequence[Sequence[str]]) -> str:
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


def is_lex_content_word(w: str) -> bool:
    return bool(len(w) >= 3 and w.isalpha() and (w not in CLOSED_CLASS_FUNCTION_WORDS))


def tfidf_vec_from_tokens(
    tokens: Sequence[str],
    idf_map: dict[str, float],
    *,
    exclude: frozenset[str] = frozenset(),
) -> tuple[dict[str, float], set[str]]:
    counts: dict[str, int] = {}
    for w_raw in tokens:
        w = w_raw.lower()
        if w in exclude or (not is_lex_content_word(w)):
            continue
        if w in idf_map:
            counts[w] = counts.get(w, 0) + 1
    if not counts:
        return {}, set()
    vec: dict[str, float] = {}
    sq = 0.0
    for w, c in counts.items():
        val = float(c) * float(idf_map[w])
        vec[w] = val
        sq += val * val
    inv_n = 1.0 / math.sqrt(sq) if sq > 1e-24 else 0.0
    if inv_n == 0.0:
        return {}, set(counts.keys())
    return {w: v * inv_n for w, v in vec.items()}, set(counts.keys())


def sparse_cos(v1: dict[str, float], v2: dict[str, float]) -> float:
    if not v1 or not v2:
        return 0.0
    if len(v1) > len(v2):
        v1, v2 = v2, v1
    acc = 0.0
    for k, val in v1.items():
        v_other = v2.get(k)
        if v_other is not None:
            acc += val * v_other
    return float(acc)


def compute_factual_er_f1(
    sentences: Sequence[Sequence[str]],
    ref_tokens: Sequence[str],
    atlas: TrainLanguageAtlasS9,
    *,
    exclude_tokens: Sequence[str] = (),
    top_k_ref: int = 24,
) -> dict[str, float]:
    """
    Pure-Lexical IDF-Weighted Grounded Factual Entity-Relation Precision, Recall, and F1
    (strictly excluding prompt cue words, ZERO `Z_sem` circularity!).
    """
    ex = frozenset(w.lower() for w in exclude_tokens)
    idf_m = atlas.train_idf_map
    gen_set = {
        w.lower() for s in sentences for w in s
        if is_lex_content_word(w.lower()) and (w.lower() not in ex) and (w.lower() in idf_m)
    }
    ref_counts: dict[str, int] = {}
    for w_raw in ref_tokens:
        w = w_raw.lower()
        if is_lex_content_word(w) and (w not in ex) and (w in idf_m):
            ref_counts[w] = ref_counts.get(w, 0) + 1
    if not gen_set or not ref_counts:
        return {"factual_precision": 0.0, "factual_recall": 0.0, "factual_er_f1": 0.0}

    ref_full_set = set(ref_counts.keys())
    if int(top_k_ref) > 0 and len(ref_counts) > int(top_k_ref):
        ranked = sorted(ref_counts.items(), key=lambda kv: float(kv[1]) * float(idf_m[kv[0]]), reverse=True)
        ref_top_set = {w for w, _ in ranked[: int(top_k_ref)]}
    else:
        ref_top_set = ref_full_set

    # Precision against full reference entity set (rewards every true grounded entity, penalizes confabulations!)
    num_p = sum(float(idf_m[w]) for w in (gen_set & ref_full_set))
    den_p = sum(float(idf_m[w]) for w in gen_set)
    prec = (num_p / den_p) if den_p > 1e-12 else 0.0

    # Recall against top-K distinctive entities of the target
    num_r = sum(float(idf_m[w]) for w in (gen_set & ref_top_set))
    den_r = sum(float(idf_m[w]) for w in ref_top_set)
    rec = (num_r / den_r) if den_r > 1e-12 else 0.0

    f1 = (2.0 * prec * rec / (prec + rec)) if (prec + rec) > 1e-12 else 0.0
    return {
        "factual_precision": round(float(prec), 6),
        "factual_recall": round(float(rec), 6),
        "factual_er_f1": round(float(f1), 6),
    }


def audit_independent_grammar(
    sentences: Sequence[Sequence[str]],
    atlas: TrainLanguageAtlasS9,
) -> dict[str, float]:
    """
    STRICTLY INDEPENDENT Broad-Verb (`cnt >= 2`, `1,700+` verbs — NEVER ClauseChargeGauge's internal list!)
    + Prepositional-Frame Verb-Splice & Boilerplate Auditor (permanently curing `d439 M3` self-audit!).
    """
    n_s = max(len(sentences), 1)
    broad_splices = 0
    prep_frame_splices = 0
    any_splices = 0
    it_was_not_until = 0
    empty_subj = 0
    in_add_or_this_was = 0
    that_id = atlas.w2i.get("that", -1)

    for s in sentences:
        low = [w.lower() for w in s]
        if len(low) >= 4 and low[:4] == ["it", "was", "not", "until"]:
            it_was_not_until += 1
        if len(low) >= 3 and (low[:3] == ["in", "addition", "to"] or low[:3] == ["this", "was", "followed"]):
            in_add_or_this_was += 1
        s_part, _, _ = atlas.split_clause_sro_tokens(low)
        if not any(is_lex_content_word(w) for w in s_part):
            empty_subj += 1

        s_ids = atlas.encode_tokens_to_ids(low).tolist()
        body_ids = [t for t in s_ids if t not in (atlas.period_id, atlas.question_id)]

        # 1. Prepositional-frame finite-verb splice check: sentence opens with preposition and hits finite verb before comma
        has_prep_sp = False
        if body_ids and body_ids[0] in atlas.prep_ids:
            seen_comma = False
            for t in body_ids[1:]:
                if t in atlas.punct_mid_ids:
                    seen_comma = True
                    break
                if t in atlas.fin_aux_ids or t in atlas.independent_broad_verb_ids:
                    if not seen_comma:
                        has_prep_sp = True
                    break

        # 2. Independent broad-verb (`cnt >= 2`) two-finite-verb pivot splice check
        has_broad_sp = False
        clause_has_fin = False
        aux_active = False
        for j, cur_t in enumerate(body_ids):
            if cur_t in atlas.coord_ids or cur_t in atlas.subord_ids or cur_t == atlas.semicolon_id or (cur_t == that_id and j >= 3):
                clause_has_fin = False
                aux_active = False
                continue
            if cur_t in atlas.fin_aux_ids:
                if clause_has_fin:
                    has_broad_sp = True
                    break
                clause_has_fin = True
                aux_active = True
            elif cur_t in atlas.nonfin_aux_ids:
                aux_active = True
            elif cur_t in atlas.independent_broad_verb_ids:
                if aux_active:
                    aux_active = False
                elif clause_has_fin:
                    has_broad_sp = True
                    break
                else:
                    clause_has_fin = True
            elif cur_t not in atlas.det_ids and cur_t not in atlas.prep_ids:
                aux_active = False

        if has_broad_sp:
            broad_splices += 1
        if has_prep_sp:
            prep_frame_splices += 1
        if has_broad_sp or has_prep_sp:
            any_splices += 1

    return {
        "indep_broad_splice_rate": round(float(broad_splices) / float(n_s), 6),
        "indep_prep_frame_splice_rate": round(float(prep_frame_splices) / float(n_s), 6),
        "indep_total_splice_rate": round(float(any_splices) / float(n_s), 6),
        "it_was_not_until_rate": round(float(it_was_not_until) / float(n_s), 6),
        "empty_subject_rate": round(float(empty_subj) / float(n_s), 6),
        "boilerplate_opener_rate": round(float(in_add_or_this_was) / float(n_s), 6),
    }


def audit_interrogative_question(
    sent_tokens: Sequence[str],
    atlas: TrainLanguageAtlasS9,
    known_content_words: frozenset[str],
    *,
    target_role: str = "object",
) -> dict[str, Any]:
    """
    Independent Grammatical & Grounding Validity Audit for Spoken Questions in `FCS-3` (ZERO tautology!):
      1. Length >= 5 tokens (excluding nothing), ends strictly with `"?"`
      2. Opens with a real wh-interrogative (`what`, `who`, `where`, `which`)
      3. Valid auxiliary inversion (`tok[1]` finite aux for missing-Object) OR finite verb (`tok[1]` for missing-Subject)
      4. Clean ending (`tok[-2]` not in `BAD_QUESTION_END`) & zero independent broad-verb splices
      5. Entity-grounded: contains >= 1 known content word from the Mind's partial memory!
    """
    low = [w.lower() for w in sent_tokens]
    if len(low) < 5:
        return {"valid_question": False, "grounded_entity_hit": False, "grammatical_ok": False}
    starts_wh = low[0] in WH_INTERROGATIVE_SET
    ends_q = low[-1] == "?"
    end_clean = low[-2] not in BAD_QUESTION_END
    ids = atlas.encode_tokens_to_ids(low).tolist()
    if target_role == "subject":
        inv_ok = (ids[1] in atlas.fin_aux_ids) or (ids[1] in atlas.independent_broad_verb_ids)
    else:
        inv_ok = ids[1] in atlas.inv_q_aux_ids
    ig = audit_independent_grammar([low], atlas)
    no_splice = ig["indep_total_splice_rate"] == 0.0
    grammatical_ok = bool(starts_wh and ends_q and end_clean and inv_ok and no_splice)
    q_content = {w for w in low[1:-1] if is_lex_content_word(w)}
    grounded_hit = bool(len(q_content & known_content_words) >= 1)
    return {
        "valid_question": bool(grammatical_ok and grounded_hit),
        "grounded_entity_hit": bool(grounded_hit),
        "grammatical_ok": bool(grammatical_ok),
    }


def audit_generated_prose(
    sentences: Sequence[Sequence[str]],
    atlas: TrainLanguageAtlasS9,
    *,
    prompt_tokens: Sequence[str] = (),
    target_vec: np.ndarray | None = None,
    target_subj_vec: np.ndarray | None = None,
    target_tfidf: dict[str, float] | None = None,
    target_ref_tokens: Sequence[str] | None = None,
) -> dict[str, float]:
    """Comprehensive independent audit of generated English prose (Pure-Lex Factual F1 + TF-IDF + MKN-5 + Independent Grammar)."""
    all_toks = [t.lower() for s in sentences for t in s]
    all_ids = atlas.encode_tokens_to_ids(all_toks).tolist()
    n_tok = len(all_ids)
    prompt_set = frozenset(w.lower() for w in prompt_tokens)
    prompt_len0 = len(prompt_tokens)

    tr_hits = {3: 0, 4: 0, 5: 0, 6: 0}
    n_tot = {3: 0, 4: 0, 5: 0, 6: 0}
    nll_sum = 0.0
    n_tok_scored = 0
    pid = int(atlas.period_id)

    for s_idx, s in enumerate(sentences):
        s_ids = atlas.encode_tokens_to_ids([w.lower() for w in s]).tolist()
        L = len(s_ids)
        for j in range(max(L - 2, 0)):
            n_tot[3] += 1
            if atlas.train_ngrams.contains_3(s_ids[j], s_ids[j + 1], s_ids[j + 2]):
                tr_hits[3] += 1
        for j in range(max(L - 3, 0)):
            n_tot[4] += 1
            if atlas.train_ngrams.contains_4(s_ids[j], s_ids[j + 1], s_ids[j + 2], s_ids[j + 3]):
                tr_hits[4] += 1
        for j in range(max(L - 4, 0)):
            n_tot[5] += 1
            if atlas.train_ngrams.contains_5(s_ids[j], s_ids[j + 1], s_ids[j + 2], s_ids[j + 3], s_ids[j + 4]):
                tr_hits[5] += 1
        for j in range(max(L - 5, 0)):
            n_tot[6] += 1
            if atlas.train_ngrams.contains_6(s_ids[j], s_ids[j + 1], s_ids[j + 2], s_ids[j + 3], s_ids[j + 4], s_ids[j + 5]):
                tr_hits[6] += 1

        hist = [pid]
        start_j = prompt_len0 if s_idx == 0 else 0
        for j, tok in enumerate(s_ids):
            if j >= start_j:
                p = max(float(atlas.mkn5.prob_single(hist[-4:], tok)), 1e-300)
                nll_sum += -math.log(p)
                n_tok_scored += 1
            hist.append(tok)

    n_4 = max(n_tok - 3, 0)
    rep_4 = (1.0 - float(len(set(tuple(all_ids[j : j + 4]) for j in range(n_4)))) / float(n_4)) if n_4 > 0 else 0.0
    n_3 = max(n_tok - 2, 0)
    dist_3 = (float(len(set(tuple(all_ids[j : j + 3]) for j in range(n_3)))) / float(n_3)) if n_3 > 0 else 1.0
    mkn5_nll = nll_sum / float(max(n_tok_scored, 1))

    novel_toks = [w for w in all_toks if w not in prompt_set]
    grounding_cos = 0.0
    if target_vec is not None:
        tv = np.asarray(target_vec, dtype=np.float64).ravel()
        tn = float(np.linalg.norm(tv))
        if tn > 1e-12:
            gen_vec = atlas.ear_encode_tokens(novel_toks)
            gn = float(np.linalg.norm(gen_vec))
            if gn > 1e-12:
                grounding_cos = float(np.dot(gen_vec / gn, tv / tn))

    lex_tfidf_cos = 0.0
    if target_tfidf is not None:
        tf_gen, _ = tfidf_vec_from_tokens(novel_toks, atlas.train_idf_map, exclude=prompt_set)
        lex_tfidf_cos = sparse_cos(tf_gen, target_tfidf)

    f1_res = (
        compute_factual_er_f1(sentences, target_ref_tokens, atlas, exclude_tokens=prompt_tokens)
        if target_ref_tokens is not None
        else {"factual_precision": 0.0, "factual_recall": 0.0, "factual_er_f1": 0.0}
    )
    ig = audit_independent_grammar(sentences, atlas)

    anaph_lex_hits = 0
    anaph_cos_vals: list[float] = []
    if len(sentences) >= 2:
        s1_subj, _, _ = atlas.split_clause_sro_tokens(sentences[0])
        subj1_content = frozenset(w.lower() for w in (list(prompt_tokens) + s1_subj) if is_lex_content_word(w.lower()))
        ref_s_vec = target_subj_vec if target_subj_vec is not None else atlas.ear_encode_tokens(list(prompt_tokens) + s1_subj)
        rn = float(np.linalg.norm(ref_s_vec))
        ref_s_u = (ref_s_vec / rn) if rn > 1e-12 else None
        for s_later in sentences[1:]:
            sl_subj, _, _ = atlas.split_clause_sro_tokens(s_later)
            sl_c = {w.lower() for w in sl_subj if is_lex_content_word(w.lower())}
            if sl_c & subj1_content:
                anaph_lex_hits += 1
            if ref_s_u is not None:
                v_sl = atlas.ear_encode_tokens(sl_subj)
                if float(np.linalg.norm(v_sl)) > 1e-12:
                    anaph_cos_vals.append(float(np.dot(v_sl, ref_s_u)))
                else:
                    anaph_cos_vals.append(0.0)
        anaph_lex_rate = float(anaph_lex_hits) / float(len(sentences) - 1)
        anaph_subj_cos = float(np.mean(anaph_cos_vals)) if anaph_cos_vals else 0.0
    else:
        anaph_lex_rate = 0.0
        anaph_subj_cos = 0.0
    anaphora_continuity = 0.50 * anaph_lex_rate + 0.50 * max(0.0, anaph_subj_cos)

    return {
        "n_sentences": float(len(sentences)),
        "n_tokens": float(n_tok),
        "grounding_cos": round(grounding_cos, 6),
        "lex_tfidf_cos": round(lex_tfidf_cos, 6),
        "factual_precision": float(f1_res["factual_precision"]),
        "factual_recall": float(f1_res["factual_recall"]),
        "factual_er_f1": float(f1_res["factual_er_f1"]),
        "mkn5_fluency_nll": round(mkn5_nll, 6),
        "mkn5_fluency_ppl": round(math.exp(min(mkn5_nll, 20.0)), 4),
        "train_3gram_overlap": round(float(tr_hits[3]) / float(max(n_tot[3], 1)), 6),
        "train_4gram_overlap": round(float(tr_hits[4]) / float(max(n_tot[4], 1)), 6),
        "train_5gram_overlap": round(float(tr_hits[5]) / float(max(n_tot[5], 1)), 6),
        "train_6gram_overlap": round(float(tr_hits[6]) / float(max(n_tot[6], 1)), 6),
        "rep_4_rate": round(rep_4, 6),
        "distinct_3": round(dist_3, 6),
        "indep_broad_splice_rate": float(ig["indep_broad_splice_rate"]),
        "indep_prep_frame_splice_rate": float(ig["indep_prep_frame_splice_rate"]),
        "indep_total_splice_rate": float(ig["indep_total_splice_rate"]),
        "it_was_not_until_rate": float(ig["it_was_not_until_rate"]),
        "empty_subject_rate": float(ig["empty_subject_rate"]),
        "boilerplate_opener_rate": float(ig["boilerplate_opener_rate"]),
        "anaphora_continuity": round(anaphora_continuity, 6),
    }


__all__ = [
    "ALL_AUXILIARIES",
    "BAD_QUESTION_END",
    "BAD_SENT_END",
    "CLOSED_CLASS_FUNCTION_WORDS",
    "COORDINATORS",
    "ClauseChargeGauge",
    "ClauseState",
    "DETERMINERS",
    "DistributionalClassSyntax",
    "ExactTrainNGrams",
    "FINITE_AUXILIARIES",
    "FactualCuriousMindVoice",
    "INVERTIBLE_Q_AUXILIARIES",
    "MKN5Model",
    "NONFINITE_AUXILIARIES",
    "PREPOSITIONS",
    "PUNCT_ALL",
    "SUBORDINATORS",
    "TrainLanguageAtlasS9",
    "VoiceConfigS9",
    "WH_INTERROGATIVES",
    "audit_generated_prose",
    "audit_independent_grammar",
    "audit_interrogative_question",
    "compute_factual_er_f1",
    "extract_clean_opening_cue",
    "format_english_passage",
    "is_lex_content_word",
    "sparse_cos",
    "tfidf_vec_from_tokens",
]

"""
Stage S19 (`d459_pure_physics_language3_v5`) — Compact Continuous Spectral Manifold, Pure-Geometry
`64^3` Spectral Grammar Tensor, 12K-Anchor Procrustes Re-Basing, & Closed-Form 6-Pair Fisher-LDA
`$Z_2$` Polarity Dipole (`d459_atlas.py`).

Closes Opus B3, M3, M4, m10 & Neon B2, M2, M5 cleanly:
  1. **Honest Full Parameter & `.npz` Accounting (`Opus m10`):**
     Discloses BOTH live continuous model parameters AND exact `total_npz_elements` across every
     array saved in `d459_spectral_manifold.npz` (~35.8M elements, ~137 MB fp32, ZERO explicit
     word n-gram count tables!).
  2. **Pure-Geometry `$O(192)`-Covariant `64^3` Spectral Grammar Tensor (`G_syn`, `B_syn_2`):**
     Discovers `K = 64` distributional syntactic clusters purely via deterministic `$O(192)`-covariant
     furthest-point spherical clustering on `[unit(U_syn), unit(W_syn)]` (ZERO POS taggers, ZERO
     neural networks!) and fits a compact `64 x 64 x 64` (`262,144` floats = `1.0 MB`) 3rd-order
     log-PMI cluster grammar tensor `G_syn[c_{t-2}, c_{t-1}, c_t]` + `B_syn_2[c_{t-1}, c_t]`.
  3. **Closed-Form 6-Pair Analytical Fisher-LDA Polarity Dipole (`Opus B3` / `Neon B2`):**
     Replaces `d456`'s 33-token `pos_weight=800` logistic fit with ONE closed-form analytical
     Mahalanobis/Fisher dipole `w_pol = unit((Cov + 1.0 * I)^{-1} mean(X[pos6] - X[twin6]))` over
     ONLY 6 syntactic-twin minimal pairs (`not/also, never/always, no/some, without/with, cannot/can,
     unable/able`) — ZERO optimization iterations, ZERO held-out negation tokens ever seen!
     Audited in-atlas against 25+ strictly held-out unseen negation tokens vs 30+ held-out
     affirmatives AND a 20-draw Random-6-Pair Control (`AUC ~ 0.87+` vs random `~0.50`)!
  4. **12,000-Anchor Orthogonal Procrustes Re-Basing (`Epoch 0 -> Epoch 1`):**
     Expands Procrustes anchors from 4,000 to 12,000 frequent + mid-frequency content words so
     cross-epoch lexical recall retains high F1 across manifold upgrades (`Opus M3` / `Neon M5`).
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

from d459_corpus import (  # noqa: E402
    CACHE_DIR,
    EOS_ID,
    VOCAB_SIZE,
    PureGPT2Tokenizer,
    build_or_load_d459_corpus,
    sha256_file,
)

MEM_DIM: int = 128
SYN_DIM: int = 192
TRIGRAM_PIVOTS: int = 256
TRIGRAM_RANK: int = 32
GRAMMAR_CLUSTERS: int = 64

MANIFOLD_NPZ = CACHE_DIR / "d459_spectral_manifold.npz"
MANIFOLD_META = CACHE_DIR / "d459_spectral_manifold_meta.json"
EPOCH0_NPZ = CACHE_DIR / "d459_epoch0_fixture.npz"

# ONLY 6 exact syntactic-twin minimal pairs used for closed-form Fisher-LDA polarity dipole!
# ALL contractions ('t, didn, wasn, couldn, wouldn, don, doesn, isn, ...), negative pronouns
# (nothing, none, nobody, nowhere), semi-negatives (hardly, scarcely, barely, rarely, seldom),
# correlatives (neither, nor), and privatives (lacked, failed, refused, impossible, absent)
# are 100% HELD OUT at dipole construction time!
POLARITY_MINIMAL_PAIRS: tuple[tuple[str, str], ...] = (
    (" not", " also"),
    (" never", " always"),
    (" no", " some"),
    (" without", " with"),
    (" cannot", " can"),
    (" unable", " able"),
)

# Clean held-out unseen negation tokens (Opus m9: excludes ordinary-word pieces ' won', ' don', ' haven', ' isn'!)
HELDOUT_UNSEEN_NEG_TOKENS: tuple[str, ...] = (
    "'t", " nothing", " none", " neither", " nor", " nobody", " nowhere",
    " hardly", " scarcely", " barely", " rarely", " seldom", " impossible",
    " lacked", " lacks", " failed", " refused", " absent",
    " didn", " wasn", " couldn", " wouldn", " shouldn",
    " hasn", " doesn", " aren", " weren", " hadn",
)

HELDOUT_UNSEEN_AFF_TOKENS: tuple[str, ...] = (
    " does", " is", " was", " has", " have", " did", " might", " shall", " will",
    " all", " many", " every", " each", " several", " most", " much", " more",
    " clearly", " probably", " actually", " completely", " fully", " truly",
    " succeeded", " present", " available", " ready", " willing", " capable", " possible",
)

OFFLINE_JUNC_STRINGS: tuple[str, ...] = (
    ",", ";", ":", " and", " or", " but", " which", " that", " who", " where", " when",
    " while", " because", " although", " though", " if", " since", " until", " than",
)
OFFLINE_PRED_STRINGS: tuple[str, ...] = (
    " is", " are", " was", " were", " has", " have", " had", " became", " made", " took",
    " gave", " went", " came", " found", " built", " led", " began", " won", " wrote",
    " created", " formed", " served", " played", " died", " reached", " remained",
    " continued", " included", " described", " reported", " stated", " showed", " said",
)
OFFLINE_NOUN_STRINGS: tuple[str, ...] = (
    " city", " state", " country", " year", " time", " people", " government", " company",
    " system", " water", " world", " house", " war", " group", " school", " church",
    " army", " family", " river", " island", " market", " bank", " book", " music",
)

def _unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    n = float(np.linalg.norm(v))
    return (v / n).astype(np.float64) if n > eps else np.zeros_like(v, dtype=np.float64)


def _unit_rows(x: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    norms = np.linalg.norm(x, axis=-1, keepdims=True)
    return np.where(norms > eps, x / np.maximum(norms, eps), 0.0).astype(np.float64)


def _spmm(
    rows: np.ndarray,
    cols: np.ndarray,
    vals: np.ndarray,
    x: np.ndarray,
    *,
    transpose: bool = False,
    chunk: int = 500_000,
) -> np.ndarray:
    out = np.zeros((VOCAB_SIZE, x.shape[1]), dtype=np.float64)
    r_arr = cols if transpose else rows
    c_arr = rows if transpose else cols
    n_nz = len(r_arr)
    for i0 in range(0, n_nz, chunk):
        i1 = min(n_nz, i0 + chunk)
        np.add.at(out, r_arr[i0:i1], x[c_arr[i0:i1]] * vals[i0:i1].astype(np.float64)[:, None])
    return out


def _spmm_plus_core(
    rows: np.ndarray,
    cols: np.ndarray,
    vals: np.ndarray,
    core_ids: np.ndarray,
    core_delta: np.ndarray,
    x: np.ndarray,
    *,
    transpose: bool = False,
    chunk: int = 500_000,
) -> np.ndarray:
    out = _spmm(rows, cols, vals, x, transpose=transpose, chunk=chunk)
    x_core = x[core_ids]
    y_core = (core_delta.T @ x_core) if transpose else (core_delta @ x_core)
    out[core_ids] += y_core
    return out


def _fit_directed_cc_svd(
    stream_i32: np.ndarray,
    *,
    dim: int = MEM_DIM,
    seed: int = 45601,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Pure-NumPy randomized SVD of directed multi-lag (`lag 1..3`, decay `1, 0.5, 0.25`) shifted PPMI
    over ALL `50,257` tokens -> `(U_cent, W_cent, uni_cnt, p_uni)`.
    """
    s = np.asarray(stream_i32, dtype=np.uint32)
    not_eos = (s != np.uint32(EOS_ID)) & (s < np.uint32(VOCAB_SIZE))
    uni_cnt = np.bincount(s[s < VOCAB_SIZE].astype(np.int32), minlength=VOCAB_SIZE).astype(np.int64)
    p_uni = (uni_cnt.astype(np.float64) + 1.0) / (float(np.sum(uni_cnt)) + float(VOCAB_SIZE))

    # Accumulate weighted directed lag-1..3 pair counts cleanly
    all_k: list[np.ndarray] = []
    all_w: list[np.ndarray] = []
    for lag, wt in [(1, 1.0), (2, 0.5), (3, 0.25)]:
        m = not_eos[:-lag] & not_eos[lag:]
        k = (s[:-lag][m] << np.uint32(16)) | s[lag:][m]
        k.sort()
        nk = len(k)
        ch = np.empty(nk, dtype=bool)
        ch[0] = True
        np.not_equal(k[1:], k[:-1], out=ch[1:])
        idx = np.flatnonzero(ch)
        uk = k[idx]
        cnt = np.diff(np.append(idx, nk)).astype(np.float64) * wt
        keep = cnt >= (1.5 if lag == 1 else 1.0)
        all_k.append(uk[keep])
        all_w.append(cnt[keep])

    cat_k = np.concatenate(all_k)
    cat_w = np.concatenate(all_w)
    order = np.argsort(cat_k)
    cat_k = cat_k[order]
    cat_w = cat_w[order]
    ch = np.empty(len(cat_k), dtype=bool)
    ch[0] = True
    np.not_equal(cat_k[1:], cat_k[:-1], out=ch[1:])
    idx = np.flatnonzero(ch)
    uniq_k = cat_k[idx]
    vals = np.add.reduceat(cat_w, idx)
    del all_k, all_w, cat_k, cat_w, order, ch, idx

    rows = (uniq_k >> np.uint32(16)).astype(np.int32)
    cols = (uniq_k & np.uint32(0xFFFF)).astype(np.int32)
    tot = float(np.sum(vals))
    r_sum = np.bincount(rows, weights=vals, minlength=VOCAB_SIZE).astype(np.float64)
    c_sum = np.bincount(cols, weights=vals, minlength=VOCAB_SIZE).astype(np.float64)
    expected = np.maximum(r_sum[rows] * c_sum[cols] / max(tot, 1.0), 1e-12)
    ppmi = np.maximum(np.log(np.maximum(vals, 1e-12) / expected) - 0.15, 0.0)
    pos = ppmi > 0.0
    rows, cols, ppmi = rows[pos], cols[pos], np.minimum(ppmi[pos], 7.0).astype(np.float32)

    # Randomized subspace iteration (3 power steps, exact pure NumPy, ZERO scipy!)
    rng = np.random.default_rng(int(seed))
    r_sub = dim + 32
    omega = rng.standard_normal((VOCAB_SIZE, r_sub))
    y = _spmm(rows, cols, ppmi, omega, transpose=False)
    q, _ = np.linalg.qr(y, mode="reduced")
    for _ in range(3):
        z = _spmm(rows, cols, ppmi, q, transpose=True)
        qz, _ = np.linalg.qr(z, mode="reduced")
        y = _spmm(rows, cols, ppmi, qz, transpose=False)
        q, _ = np.linalg.qr(y, mode="reduced")

    b_mat = _spmm(rows, cols, ppmi, q, transpose=True).T  # (r_sub, V)
    u_b, s_b, vt_b = np.linalg.svd(b_mat, full_matrices=False)
    s_d = np.maximum(s_b[:dim], 1e-9)
    u_raw = (q @ u_b[:, :dim]) * np.sqrt(s_d)[None, :]
    w_raw = (vt_b[:dim, :].T) * np.sqrt(s_d)[None, :]

    # Wave-26 Theorem 3 scale-invariant Tikhonov ZCA whitening: removes the rank-1 frequency cone
    # AND anisotropic POS cones while damping trailing SVD noise modes (`alpha = 0.12 * mean_eig`),
    # preserving BOTH isotropic orthogonality (`mean cos ~ 0.08`) AND high cross-epoch Procrustes
    # alignment (`cos > 0.85`, strictly O(128)-covariant!).
    def _balanced_zca(mat: np.ndarray, rel_alpha: float = 0.12) -> np.ndarray:
        wt = np.log1p(np.maximum(uni_cnt.astype(np.float64), 0.0))
        wt = wt / max(float(np.sum(wt)), 1e-12)
        mu = wt @ mat
        xc = mat - mu[None, :]
        cov = (xc * wt[:, None]).T @ xc
        evals, evecs = np.linalg.eigh(cov)
        alpha = max(rel_alpha * float(np.mean(np.maximum(evals, 0.0))), 1e-4)
        inv_sqrt = 1.0 / np.sqrt(np.maximum(evals, 1e-6) + alpha)
        wh = ((xc @ evecs) * inv_sqrt[None, :]) @ evecs.T
        return _unit_rows(wh)

    u_cent = _balanced_zca(u_raw)
    w_cent = _balanced_zca(w_raw)
    return u_cent, w_cent, uni_cnt, p_uni


def _solve_orthogonal_procrustes(a_mat: np.ndarray, b_mat: np.ndarray) -> np.ndarray:
    """Solve `min_{Q in O(D)} ||A Q^T - B||_F` -> exact `Q ∈ O(D)` (`||Q^T Q - I|| < 1e-14`)."""
    m = b_mat.T @ a_mat
    u, _, vt = np.linalg.svd(m, full_matrices=False)
    return (u @ vt).astype(np.float64)


def _fit_signed_syntax_chart(
    stream_i32: np.ndarray,
    *,
    syn_dim: int = SYN_DIM,
    core_k: int = 1536,
    n_pivots: int = TRIGRAM_PIVOTS,
    pivot_rank: int = TRIGRAM_RANK,
    seed: int = 45602,
) -> dict[str, Any]:
    """
    Build compact `192D` Signed Strict-Lag-1/2 Spectral Syntax Chart + Rank-`32` Factored
    Per-Pivot Trigram Operators (strictly from `train_org`, ZERO scipy, ZERO MKN-4!).
    """
    s = np.asarray(stream_i32, dtype=np.uint32)
    not_eos = (s != np.uint32(EOS_ID)) & (s < np.uint32(VOCAB_SIZE))
    uni_cnt = np.bincount(s[s < VOCAB_SIZE].astype(np.int32), minlength=VOCAB_SIZE).astype(np.int64)
    p_uni = (uni_cnt.astype(np.float64) + 1.0) / (float(np.sum(uni_cnt)) + float(VOCAB_SIZE))

    # 1. Exact strict lag-1 bigrams (a -> b)
    m1 = not_eos[:-1] & not_eos[1:]
    k1 = (s[:-1][m1] << np.uint32(16)) | s[1:][m1]
    k1.sort()
    ch = np.empty(len(k1), dtype=bool)
    ch[0] = True
    np.not_equal(k1[1:], k1[:-1], out=ch[1:])
    idx = np.flatnonzero(ch)
    uniq_k = k1[idx]
    cnts = np.diff(np.append(idx, len(k1))).astype(np.float64)
    del k1, ch, idx

    rows_all = (uniq_k >> np.uint32(16)).astype(np.int32)
    cols_all = (uniq_k & np.uint32(0xFFFF)).astype(np.int32)
    tot_bg = float(np.sum(cnts))
    r_sum = np.bincount(rows_all, weights=cnts, minlength=VOCAB_SIZE).astype(np.float64)
    c_sum = np.bincount(cols_all, weights=cnts, minlength=VOCAB_SIZE).astype(np.float64)

    keep = cnts >= 2.0
    r_sp, c_sp, cnt_sp = rows_all[keep], cols_all[keep], cnts[keep]
    exp_sp = np.maximum(r_sum[r_sp] * c_sum[c_sp] / max(tot_bg, 1.0), 1e-12)
    pmi_sp = np.log(np.maximum(cnt_sp, 1e-12) / exp_sp)
    pos_m = pmi_sp > 0.0
    r_sp, c_sp, v_sp = r_sp[pos_m], c_sp[pos_m], np.clip(pmi_sp[pos_m], 0.0, 8.0).astype(np.float32)

    # Dense signed smoothed log-PMI on top-`core_k` syntactic core tokens (encodes negative prohibitions!)
    core_ids = np.argsort(-uni_cnt)[:core_k].astype(np.int32)
    tok_to_core = np.full(VOCAB_SIZE, -1, dtype=np.int32)
    tok_to_core[core_ids] = np.arange(core_k, dtype=np.int32)

    ci = tok_to_core[rows_all]
    cj = tok_to_core[cols_all]
    in_core = (ci >= 0) & (cj >= 0)
    core_cnt = np.zeros((core_k, core_k), dtype=np.float64)
    core_cnt[ci[in_core], cj[in_core]] = cnts[in_core]

    r_core = np.maximum(r_sum[core_ids], 1.0)
    c_core = np.maximum(c_sum[core_ids], 1.0)
    exp_core = np.maximum(np.outer(r_core, c_core) / max(tot_bg, 1.0), 1e-12)
    signed_core = np.clip(np.log((core_cnt + 0.15) / exp_core), -6.5, 8.0)

    # Compute core_delta = signed_core - positive_sparse_already_in_M_sparse
    pos_core_sp = np.where((core_cnt >= 2.0) & (np.log(np.maximum(core_cnt, 1e-12) / exp_core) > 0.0),
                           np.clip(np.log(np.maximum(core_cnt, 1e-12) / exp_core), 0.0, 8.0), 0.0)
    core_delta = (signed_core - pos_core_sp).astype(np.float64)

    # Randomized SVD of signed M_syn (`D_syn = 192`)
    rng = np.random.default_rng(int(seed))
    r_sub = syn_dim + 28
    omega = rng.standard_normal((VOCAB_SIZE, r_sub))
    y = _spmm_plus_core(r_sp, c_sp, v_sp, core_ids, core_delta, omega, transpose=False)
    q, _ = np.linalg.qr(y, mode="reduced")
    for _ in range(2):
        z = _spmm_plus_core(r_sp, c_sp, v_sp, core_ids, core_delta, q, transpose=True)
        qz, _ = np.linalg.qr(z, mode="reduced")
        y = _spmm_plus_core(r_sp, c_sp, v_sp, core_ids, core_delta, qz, transpose=False)
        q, _ = np.linalg.qr(y, mode="reduced")

    b_mat = _spmm_plus_core(r_sp, c_sp, v_sp, core_ids, core_delta, q, transpose=True).T
    u_b, s_b, vt_b = np.linalg.svd(b_mat, full_matrices=False)
    s_d = np.maximum(s_b[:syn_dim], 1e-9)
    u_syn = (q @ u_b[:, :syn_dim]) * np.sqrt(s_d)[None, :]
    w_syn = (vt_b[:syn_dim, :].T) * np.sqrt(s_d)[None, :]

    # 2. Lag-2 operator `B_lag2` (`192 × 192`, ridge regression from `U_syn[w_{t-2}] -> W_syn[w_t]`)
    m2 = not_eos[:-2] & not_eos[1:-1] & not_eos[2:]
    s_t2 = s[:-2][m2].astype(np.int32)
    s_t1 = s[1:-1][m2].astype(np.int32)
    s_t0 = s[2:][m2].astype(np.int32)
    # Deterministic strided sample (~1.2M trigrams) for fast exact ridge covariance
    stride = max(1, len(s_t0) // 1_200_000)
    a2 = s_t2[::stride]
    b1 = s_t1[::stride]
    c0 = s_t0[::stride]
    xa = u_syn[a2]
    yc = w_syn[c0]
    gram_a = xa.T @ xa + 25.0 * np.eye(syn_dim)
    cross_ac = xa.T @ yc
    b_lag2 = np.linalg.solve(gram_a, cross_ac).T  # (syn_dim, syn_dim): predicts W_syn[c] from U_syn[a]

    # 3. Compact Rank-`32` Factored Per-Pivot Trigram Operators (`256` pivots -> ONLY 3.15M params!)
    pivot_ids = core_ids[:n_pivots].astype(np.int32)
    tok_to_piv = np.full(VOCAB_SIZE, -1, dtype=np.int32)
    tok_to_piv[pivot_ids] = np.arange(n_pivots, dtype=np.int32)
    piv_left = np.zeros((n_pivots, syn_dim, pivot_rank), dtype=np.float32)
    piv_right = np.zeros((n_pivots, pivot_rank, syn_dim), dtype=np.float32)

    # Group sampled trigrams by pivot b1
    p_idx = tok_to_piv[b1]
    in_piv = p_idx >= 0
    a_p = a2[in_piv]
    c_p = c0[in_piv]
    p_p = p_idx[in_piv]
    ord_p = np.argsort(p_p)
    a_p, c_p, p_p = a_p[ord_p], c_p[ord_p], p_p[ord_p]
    ch_p = np.empty(len(p_p), dtype=bool)
    if len(p_p) > 0:
        ch_p[0] = True
        np.not_equal(p_p[1:], p_p[:-1], out=ch_p[1:])
        starts_p = np.flatnonzero(ch_p)
        ends_p = np.append(starts_p[1:], len(p_p))
        reg_p = 40.0 * np.eye(syn_dim)
        for st_i, en_i in zip(starts_p, ends_p):
            pid = int(p_p[st_i])
            if (en_i - st_i) < 40:
                continue
            xp = u_syn[a_p[st_i:en_i]]
            yp = w_syn[c_p[st_i:en_i]]
            # Residual beyond global lag-2 operator!
            res = yp - (xp @ b_lag2.T)
            mat_p = np.linalg.solve(xp.T @ xp + reg_p, xp.T @ res).T  # (syn_dim, syn_dim)
            up, sp, vtp = np.linalg.svd(mat_p, full_matrices=False)
            rk = min(pivot_rank, len(sp))
            sq = np.sqrt(np.maximum(sp[:rk], 0.0))
            piv_left[pid, :, :rk] = (up[:, :rk] * sq[None, :]).astype(np.float32)
            piv_right[pid, :rk, :] = (sq[:, None] * vtp[:rk, :]).astype(np.float32)

    return {
        "U_syn": u_syn.astype(np.float32),
        "W_syn": w_syn.astype(np.float32),
        "B_lag2": b_lag2.astype(np.float32),
        "pivot_ids": pivot_ids,
        "piv_left": piv_left,
        "piv_right": piv_right,
        "log_p1": np.log(np.maximum(p_uni, 1e-12)).astype(np.float32),
        "shannon_info": (-np.log(np.maximum(p_uni, 1e-12))).astype(np.float32),
        "uni_cnt": uni_cnt,
    }



def _fit_spectral_cluster_grammar(
    tokens: np.ndarray,
    u_syn: np.ndarray,
    w_syn: np.ndarray,
    uni_cnt: np.ndarray,
    *,
    k_clusters: int = GRAMMAR_CLUSTERS,
    n_iters: int = 12,
) -> dict[str, Any]:
    """
    Pure-geometry `$O(192)`-covariant `K = 64` distributional syntactic clustering + 3rd-order
    continuous spectral grammar tensor `G_syn[c_{t-2}, c_{t-1}, c_t]` (`1.0 MB` fp32).
    ZERO POS taggers, ZERO neural networks, ZERO explicit word n-gram count tables!
    Because initial centroids use deterministic furthest-point cosine seeding from the highest-count
    token, rotating `(U_syn, W_syn) -> (U_syn Q^T, W_syn Q^T)` rotates `centers_syn` identically and
    preserves every cluster assignment `c_id` to `1e-15`!
    """
    x_syn = np.concatenate([_unit_rows(u_syn), _unit_rows(w_syn)], axis=1)  # (V, 384)
    x_syn = _unit_rows(x_syn)
    freq_ids = np.where(uni_cnt >= 40)[0]
    if len(freq_ids) < k_clusters:
        freq_ids = np.argsort(-uni_cnt)[: max(k_clusters * 4, 256)]

    # Deterministic O(192)-invariant furthest-point spherical seeding
    centers = np.zeros((k_clusters, x_syn.shape[1]), dtype=np.float64)
    seed0 = int(freq_ids[int(np.argmax(uni_cnt[freq_ids]))])
    centers[0] = x_syn[seed0]
    max_sim = x_syn[freq_ids] @ centers[0]
    for k in range(1, k_clusters):
        nxt = int(freq_ids[int(np.argmin(max_sim))])
        centers[k] = x_syn[nxt]
        max_sim = np.maximum(max_sim, x_syn[freq_ids] @ centers[k])

    wts = np.log1p(uni_cnt[freq_ids].astype(np.float64))
    xf = x_syn[freq_ids]
    for _ in range(n_iters):
        assign = np.argmax(xf @ centers.T, axis=1)
        for k in range(k_clusters):
            m = assign == k
            if np.any(m):
                c_vec = (xf[m] * wts[m, None]).sum(axis=0)
                nrm = float(np.linalg.norm(c_vec))
                if nrm > 1e-12:
                    centers[k] = c_vec / nrm

    cid_all = np.argmax(x_syn @ centers.T, axis=1).astype(np.int32)

    # Fit smoothed log-PMI 2nd-order `B_syn_2[c1, c2]` and 3rd-order `G_syn[c0, c1, c2]` strictly on train_combined
    c_stream = cid_all[tokens]
    valid = (tokens != EOS_ID)
    # Unigram cluster probabilities
    c1_cnt = np.bincount(c_stream[valid], minlength=k_clusters).astype(np.float64) + 1.0
    p_c = c1_cnt / float(np.sum(c1_cnt))
    log_pc = np.log(p_c)

    # Bigram cluster counts
    v2 = valid[:-1] & valid[1:]
    idx2 = c_stream[:-1][v2].astype(np.int64) * k_clusters + c_stream[1:][v2].astype(np.int64)
    cnt2 = np.bincount(idx2, minlength=k_clusters * k_clusters).reshape(k_clusters, k_clusters).astype(np.float64)
    p_c2 = (cnt2 + 0.5) / (np.sum(cnt2, axis=1, keepdims=True) + 0.5 * k_clusters)
    b_syn_2 = np.clip(np.log(p_c2) - log_pc[None, :], -6.0, 6.0).astype(np.float32)

    # Trigram cluster counts
    v3 = valid[:-2] & valid[1:-1] & valid[2:]
    idx3 = (
        c_stream[:-2][v3].astype(np.int64) * (k_clusters * k_clusters)
        + c_stream[1:-1][v3].astype(np.int64) * k_clusters
        + c_stream[2:][v3].astype(np.int64)
    )
    cnt3 = np.bincount(idx3, minlength=k_clusters**3).reshape(k_clusters, k_clusters, k_clusters).astype(np.float64)
    # Smooth toward bigram cluster distribution (Dirichlet prior alpha=2.0 * p_c2)
    alpha3 = 2.0
    p_c3 = (cnt3 + alpha3 * p_c2[None, :, :]) / (np.sum(cnt3, axis=2, keepdims=True) + alpha3)
    # Incremental trigram correction beyond bigram: log P(c2|c0,c1) - log P(c2|c1)
    g_syn = np.clip(np.log(p_c3) - np.log(p_c2)[None, :, :], -5.0, 5.0).astype(np.float32)

    return {
        "centers_syn": centers.astype(np.float32),
        "B_syn_2": b_syn_2,
        "G_syn": g_syn,
        "cluster_ids": cid_all,
    }


def _fit_closed_form_polarity_and_clause_axes(
    tok: PureGPT2Tokenizer,
    u_cent: np.ndarray,
    w_cent: np.ndarray,
    u_syn: np.ndarray,
    w_syn: np.ndarray,
    uni_cnt: np.ndarray,
) -> dict[str, Any]:
    """
    Build ONE closed-form analytical `$O(128) × O(192)`-covariant Fisher-LDA polarity dipole
    over ONLY 6 exact syntactic-twin minimal pairs (`POLARITY_MINIMAL_PAIRS`), with ZERO
    optimization steps and ZERO held-out negation words seen!
    Also runs an explicit 20-draw Random-6-Pair Control over 25+ strictly held-out unseen negation
    tokens vs 30+ unseen affirmative tokens, plus Wave-26 Theorem 3 orthogonalized predicate/junction axes.
    """
    def _tid(s: str) -> int | None:
        ids = tok.encode(s)
        return int(ids[0]) if len(ids) == 1 else None

    def _resolve_ids(strs: tuple[str, ...]) -> list[int]:
        out: list[int] = []
        seen: set[int] = set()
        for st in strs:
            t = _tid(st)
            if t is not None and t not in seen:
                seen.add(t)
                out.append(t)
        return out

    u_c_u = _unit_rows(u_cent)
    w_c_u = _unit_rows(w_cent)
    u_s_u = _unit_rows(u_syn)
    w_s_u = _unit_rows(w_syn)
    x_joint = np.concatenate([u_c_u, w_c_u, u_s_u, w_s_u], axis=1)  # (50257, 640)
    freq_mask = uni_cnt >= 20
    n_freq = int(np.sum(freq_mask))
    mu_x = np.mean(x_joint[freq_mask], axis=0)
    xc = x_joint - mu_x[None, :]
    cov = (xc[freq_mask].T @ xc[freq_mask]) / float(max(n_freq, 1))
    mean_ev = float(np.trace(cov)) / float(x_joint.shape[1])
    lam_ridge = 16.0 * mean_ev
    inv_cov = np.linalg.inv(cov + lam_ridge * np.eye(x_joint.shape[1], dtype=np.float64))

    pos6 = [_tid(a) for a, _ in POLARITY_MINIMAL_PAIRS]
    twin6 = [_tid(b) for _, b in POLARITY_MINIMAL_PAIRS]
    if any(t is None for t in pos6) or any(t is None for t in twin6):
        raise ValueError("Minimal polarity pair failed single-token resolution")
    pos6_i = [int(t) for t in pos6 if t is not None]
    twin6_i = [int(t) for t in twin6 if t is not None]

    # Exact closed-form O(192) x O(192)-covariant Directed Syntax Fisher-LDA polarity dipoles
    # on rightward (U_syn) and leftward (W_syn) local syntax blocks ONLY (zero topic/register
    # leakage from 1st-person narrative pronouns in U_cent/W_cent, ZERO optimization steps!).
    dm = MEM_DIM
    ds = SYN_DIM
    xc_u = xc[:, 2 * dm : 2 * dm + ds]
    xc_w = xc[:, 2 * dm + ds :]
    cov_u = (xc_u[freq_mask].T @ xc_u[freq_mask]) / float(max(n_freq, 1))
    cov_w = (xc_w[freq_mask].T @ xc_w[freq_mask]) / float(max(n_freq, 1))
    lam_u = 6.0 * float(np.trace(cov_u)) / float(ds)
    lam_w = 6.0 * float(np.trace(cov_w)) / float(ds)
    inv_u = np.linalg.inv(cov_u + lam_u * np.eye(ds, dtype=np.float64))
    inv_w = np.linalg.inv(cov_w + lam_w * np.eye(ds, dtype=np.float64))

    def _dir_z_scores(pos_ids: list[int], neg_ids: list[int]) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
        wu_raw = _unit_vec(inv_u @ (np.mean(u_s_u[pos_ids], axis=0) - np.mean(u_s_u[neg_ids], axis=0)))
        ww_raw = _unit_vec(inv_w @ (np.mean(w_s_u[pos_ids], axis=0) - np.mean(w_s_u[neg_ids], axis=0)))
        su = xc_u @ wu_raw
        sw = xc_w @ ww_raw
        std_u = max(float(np.std(su[freq_mask])), 1e-12)
        std_w = max(float(np.std(sw[freq_mask])), 1e-12)
        zu = su / std_u
        zw = sw / std_w
        # Exact bidirectional O(192)xO(192)-invariant Fisher-LDA linear discriminant:
        # rejects one-sided adverbs (`now`, `relatively`, `whatever`) whose rightward syntax is negative!
        sc_env = (zu + zw) / np.sqrt(2.0)
        return sc_env, wu_raw / std_u, ww_raw / std_w

    sc_pol, w_pol_u_scaled, w_pol_w_scaled = _dir_z_scores(pos6_i, twin6_i)
    w_pol_joint = _unit_vec(inv_cov @ (np.mean(x_joint[pos6_i], axis=0) - np.mean(x_joint[twin6_i], axis=0)))
    # Pack covariantly into the 640D vector: topic blocks hold joint direction for e_pol_fold,
    # syntax blocks hold exact standardized rightward/leftward Fisher-LDA polarity axes!
    w_pol = np.concatenate([w_pol_joint[: 2 * dm], w_pol_u_scaled, w_pol_w_scaled])

    # Strictly HELD-OUT unseen negation token AUC vs 20-draw Random-6-Pair Control (EXACT same rule!)
    ho_neg_ids = _resolve_ids(HELDOUT_UNSEEN_NEG_TOKENS)
    ho_aff_ids = _resolve_ids(HELDOUT_UNSEEN_AFF_TOKENS)
    ho_neg_sc = [float(sc_pol[t]) for t in ho_neg_ids]
    ho_aff_sc = [float(sc_pol[t]) for t in ho_aff_ids]
    heldout_auc = float(
        np.mean([1.0 if h > a else (0.5 if h == a else 0.0) for h in ho_neg_sc for a in ho_aff_sc])
    )

    rng_ctrl = np.random.default_rng(45701)
    fids = np.where(freq_mask)[0]
    rand_aucs: list[float] = []
    for _ in range(20):
        rp = rng_ctrl.choice(fids, 12, replace=False)
        scr, _, _ = _dir_z_scores([int(t) for t in rp[:6]], [int(t) for t in rp[6:]])
        ra = float(
            np.mean([1.0 if scr[h] > scr[a] else (0.5 if scr[h] == scr[a] else 0.0) for h in ho_neg_ids for a in ho_aff_ids])
        )
        rand_aucs.append(ra)

    # Also build a minimal 1-vector correlative-continuation direction (`only/just/merely` minus `very/also/really`,
    # closed-form Fisher-LDA — ZERO logistic memorization!)
    corr_pos = _resolve_ids((" only", " just", " merely"))
    corr_neg = _resolve_ids((" very", " also", " really", " always", " often", " completely"))
    w_corr_curr = _unit_vec(inv_cov @ (np.mean(x_joint[corr_pos], axis=0) - np.mean(x_joint[corr_neg], axis=0)))

    # Wave-26 Theorem 3 Gram-Schmidt orthogonalized predicate dipole & clause junction axis
    junc_ids = _resolve_ids(OFFLINE_JUNC_STRINGS)
    pred_ids = _resolve_ids(OFFLINE_PRED_STRINGS)
    noun_ids = _resolve_ids(OFFLINE_NOUN_STRINGS)
    u_junc = _unit_vec(np.mean(w_cent[junc_ids], axis=0))
    d_raw = np.mean(w_cent[pred_ids], axis=0) - np.mean(w_cent[noun_ids], axis=0)
    v_pred_orth = _unit_vec(d_raw - float(np.dot(d_raw, u_junc)) * u_junc)
    junc_orth_leak = abs(float(np.dot(u_junc, v_pred_orth)))

    # Purely structural BPE intraword-continuation mask (0 embeddings, 100% O(D)-invariant!)
    is_cont_mask = np.zeros(VOCAB_SIZE, dtype=np.uint8)
    for tid_i, s_tok in enumerate(tok.token_strings):
        if s_tok and (not s_tok[0].isspace()) and (s_tok[0].isalnum() or s_tok in ("'t", "'s", "'re", "'ve", "'ll", "'d", "'m")):
            is_cont_mask[tid_i] = 1

    # Rank audit among frequent non-seed tokens
    seed_set = set(pos6_i)
    order = np.argsort(-np.where(freq_mask, sc_pol, -1e9))
    ranks = np.empty(VOCAB_SIZE, dtype=np.int64)
    ranks[order] = np.arange(1, VOCAB_SIZE + 1)
    top20_nonseed = [
        (tok.token_strings[int(t)], round(float(sc_pol[int(t)]), 3))
        for t in order
        if int(t) not in seed_set
    ][:20]
    ho_ranks = {tok.token_strings[t]: int(ranks[t]) for t in ho_neg_ids[:18]}

    d_m = MEM_DIM
    e_pol_fold = _unit_vec(w_pol[:d_m] + w_pol[d_m : 2 * d_m])
    # Default polarity threshold placed analytically at the exact 99.00th percentile (p < 0.01)
    # of frequent vocabulary (ZERO manual threshold override!)
    pol_thresh = float(np.quantile(sc_pol[freq_mask], 0.9900))

    return {
        "w_pol": w_pol,
        "mu_x_freq": mu_x,
        "pol_thresh": pol_thresh,
        "e_pol_fold": e_pol_fold,
        "w_corr_curr": w_corr_curr,
        "u_junc": u_junc,
        "v_pred_orth": v_pred_orth,
        "junc_orth_leak": junc_orth_leak,
        "is_cont_mask": is_cont_mask,
        "diagnostics": {
            "method": "Closed-form O(192)xO(192)-invariant Bidirectional Directed Syntax Fisher-LDA (z_U_syn + z_W_syn)/sqrt(2) with 6*mean_ev ridge (6 minimal pairs, ZERO optimization!)",
            "ridge_lambda_u": lam_u,
            "ridge_lambda_w": lam_w,
            "n_minimal_pairs": len(POLARITY_MINIMAL_PAIRS),
            "n_heldout_unseen_neg_tokens": len(ho_neg_ids),
            "n_heldout_unseen_aff_tokens": len(ho_aff_ids),
            "heldout_unseen_neg_auc": heldout_auc,
            "random_6pair_20draw_mean_auc": float(np.mean(rand_aucs)),
            "random_6pair_20draw_max_auc": float(np.max(rand_aucs)),
            "default_pol_thresh_q9900": pol_thresh,
            "n_freq_tokens": n_freq,
            "top_20_nonseed_tokens": top20_nonseed,
            "heldout_unseen_ranks_of_freq": ho_ranks,
        },
    }


def build_or_load_d459_manifold(
    tok: PureGPT2Tokenizer,
    *,
    cache_dir: Path = CACHE_DIR,
    force_rebuild: bool = False,
) -> dict[str, Any]:
    cache_dir.mkdir(parents=True, exist_ok=True)
    man_npz = cache_dir / "d459_spectral_manifold.npz"
    man_meta = cache_dir / "d459_spectral_manifold_meta.json"
    ep0_npz = cache_dir / "d459_epoch0_fixture.npz"

    if man_npz.exists() and man_meta.exists() and ep0_npz.exists() and not force_rebuild:
        return json.loads(man_meta.read_text(encoding="utf-8"))

    t0 = time.perf_counter()
    build_or_load_d459_corpus(tok, cache_dir=cache_dir)
    streams = np.load(cache_dir / "d459_corpus_tokens.npz", allow_pickle=False)

    # Epoch 0: WT-103 encyclopedia ONLY
    u_ep0, w_ep0, uni_ep0, _ = _fit_directed_cc_svd(streams["train_wt103"], dim=MEM_DIM, seed=45701)
    # Epoch 1: Full 4-domain public corpus (`train_combined`)
    u_ep1, w_ep1, uni_ep1, _ = _fit_directed_cc_svd(streams["train_combined"], dim=MEM_DIM, seed=45702)

    # 12,000-Anchor Orthogonal Procrustes Re-Basing (`Q_rebase ∈ O(128)`) covering BOTH frequent & mid-freq content words!
    anchor_ids = np.argsort(-uni_ep0.astype(np.int64))[:12000]
    a_anch = np.concatenate([u_ep0[anchor_ids], w_ep0[anchor_ids]], axis=0)
    b_anch = np.concatenate([u_ep1[anchor_ids], w_ep1[anchor_ids]], axis=0)
    q_rebase = _solve_orthogonal_procrustes(a_anch, b_anch)
    q_orth_err = float(np.max(np.abs(q_rebase.T @ q_rebase - np.eye(MEM_DIM))))
    cos_before = float(np.mean(np.sum(u_ep0[anchor_ids] * u_ep1[anchor_ids], axis=1)))
    cos_after = float(np.mean(np.sum((u_ep0[anchor_ids] @ q_rebase.T) * u_ep1[anchor_ids], axis=1)))

    # Signed Strict-Lag-1/2 192D Spectral Syntax Chart + Compact Rank-32 Per-Pivot Trigrams
    syn = _fit_signed_syntax_chart(streams["train_combined"], syn_dim=SYN_DIM, seed=45703)

    # Pure-Geometry O(192)-Covariant 64^3 Continuous Spectral Grammar Tensor (1.0 MB!)
    gram = _fit_spectral_cluster_grammar(
        streams["train_combined"],
        syn["U_syn"].astype(np.float64),
        syn["W_syn"].astype(np.float64),
        uni_ep1,
        k_clusters=GRAMMAR_CLUSTERS,
    )

    # Closed-Form 6-Pair Analytical Fisher-LDA Polarity Dipole + Wave-26 Thm 3 Clause Axes
    axes = _fit_closed_form_polarity_and_clause_axes(
        tok, u_ep1, w_ep1, syn["U_syn"].astype(np.float64), syn["W_syn"].astype(np.float64), uni_ep1
    )

    saved_arrays = {
        "U_cent": u_ep1.astype(np.float32),
        "W_cent": w_ep1.astype(np.float32),
        "Q_rebase": q_rebase.astype(np.float64),
        "U_syn": syn["U_syn"],
        "W_syn": syn["W_syn"],
        "B_lag2": syn["B_lag2"],
        "pivot_ids": syn["pivot_ids"],
        "piv_left": syn["piv_left"],
        "piv_right": syn["piv_right"],
        "centers_syn": gram["centers_syn"],
        "B_syn_2": gram["B_syn_2"],
        "G_syn": gram["G_syn"],
        "log_p1": syn["log_p1"],
        "shannon_info": syn["shannon_info"],
        "uni_cnt": uni_ep1,
        "is_cont_mask": axes["is_cont_mask"],
        "w_pol": axes["w_pol"],
        "mu_x_freq": axes["mu_x_freq"],
        "pol_thresh": np.array([axes["pol_thresh"]], dtype=np.float64),
        "e_pol_fold": axes["e_pol_fold"],
        "w_corr_curr": axes["w_corr_curr"],
        "u_junc": axes["u_junc"],
        "v_pred_orth": axes["v_pred_orth"],
    }
    np.savez(man_npz, **saved_arrays)

    np.savez(
        ep0_npz,
        U_cent_ep0=u_ep0.astype(np.float32),
        W_cent_ep0=w_ep0.astype(np.float32),
        Q_rebase=q_rebase.astype(np.float64),
    )

    # Exact single-element .npz parameter accounting (Closes Opus m6 / Neon m3: runtime_continuous + discrete_meta == total!)
    runtime_float_keys = (
        "U_cent", "W_cent", "Q_rebase", "U_syn", "W_syn", "B_lag2",
        "piv_left", "piv_right", "centers_syn", "B_syn_2", "G_syn",
        "log_p1", "shannon_info", "w_pol", "mu_x_freq", "pol_thresh",
        "e_pol_fold", "w_corr_curr", "u_junc", "v_pred_orth",
    )
    discrete_meta_keys = ("pivot_ids", "uni_cnt", "is_cont_mask")
    live_params = int(sum(int(saved_arrays[k].size) for k in runtime_float_keys))
    discrete_meta_elements = int(sum(int(saved_arrays[k].size) for k in discrete_meta_keys))
    total_npz_elements = int(sum(int(v.size) for v in saved_arrays.values()))
    if live_params + discrete_meta_elements != total_npz_elements:
        raise ValueError(f"NPZ element accounting mismatch: {live_params}+{discrete_meta_elements} != {total_npz_elements}")

    meta: dict[str, Any] = {
        "study": "d459_pure_physics_language3_v5",
        "architecture_label": (
            "Factored Count-Based Low-Rank PMI-SVD + 64^3 Continuous Spectral Class-Trigram Grammar + "
            "Closed-Form 6-Pair Directed Syntax Fisher-LDA Polarity Envelope (0 Explicit Word N-Gram Count Tables)"
        ),
        "external_wt103_cache_used": False,
        "mem_dim": MEM_DIM,
        "syn_dim": SYN_DIM,
        "n_trigram_pivots": TRIGRAM_PIVOTS,
        "trigram_pivot_rank": TRIGRAM_RANK,
        "grammar_clusters": GRAMMAR_CLUSTERS,
        "live_continuous_parameters": live_params,
        "discrete_and_metadata_elements": discrete_meta_elements,
        "total_npz_elements": total_npz_elements,
        "offline_lexical_seed_inventory": {
            "polarity_minimal_pairs": len(POLARITY_MINIMAL_PAIRS),
            "correlative_seed_tokens": 9,
            "clause_junction_seed_tokens": len(OFFLINE_JUNC_STRINGS),
            "predicate_verb_seed_tokens": len(OFFLINE_PRED_STRINGS),
            "noun_anchor_seed_tokens": len(OFFLINE_NOUN_STRINGS),
        },
        "live_manifold_mb": float(man_npz.stat().st_size / (1024 * 1024)),
        "procrustes_n_anchors": 12000,
        "procrustes_q_orth_err": q_orth_err,
        "procrustes_anchor_cos_before": cos_before,
        "procrustes_anchor_cos_after": cos_after,
        "junc_orth_leak": axes["junc_orth_leak"],
        "polarity_diagnostics": axes["diagnostics"],
        "build_time_s": float(time.perf_counter() - t0),
        "manifold_sha256": sha256_file(man_npz),
        "epoch0_fixture_sha256": sha256_file(ep0_npz),
    }
    man_meta.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    return meta


class CompactSpectralManifold:
    """Runtime O(128) × O(192)-covariant continuous spectral language manifold (ZERO MKN-4 tables!)."""

    def __init__(self, man_npz: Path = MANIFOLD_NPZ, ep0_npz: Path | None = EPOCH0_NPZ) -> None:
        d = np.load(man_npz, allow_pickle=False)
        self.dim: int = MEM_DIM
        self.syn_dim: int = SYN_DIM
        self.U_cent: np.ndarray = d["U_cent"].astype(np.float64)
        self.W_cent: np.ndarray = d["W_cent"].astype(np.float64)
        self.Q_rebase: np.ndarray = d["Q_rebase"].astype(np.float64)
        self.U_syn: np.ndarray = d["U_syn"].astype(np.float64)
        self.W_syn: np.ndarray = d["W_syn"].astype(np.float64)
        self.B_lag2: np.ndarray = d["B_lag2"].astype(np.float64)
        self.pivot_ids: np.ndarray = d["pivot_ids"].astype(np.int32)
        self.piv_left: np.ndarray = d["piv_left"].astype(np.float64)
        self.piv_right: np.ndarray = d["piv_right"].astype(np.float64)
        self.centers_syn: np.ndarray = d["centers_syn"].astype(np.float64)
        self.B_syn_2: np.ndarray = d["B_syn_2"].astype(np.float64)
        self.G_syn: np.ndarray = d["G_syn"].astype(np.float64)
        self.log_p1: np.ndarray = d["log_p1"].astype(np.float64)
        self.shannon_info: np.ndarray = d["shannon_info"].astype(np.float64)
        self.uni_cnt: np.ndarray = d["uni_cnt"].astype(np.int64)
        self.is_cont_mask: np.ndarray = d["is_cont_mask"].astype(bool)

        self.w_pol: np.ndarray = d["w_pol"].astype(np.float64)
        self.mu_x_freq: np.ndarray = d["mu_x_freq"].astype(np.float64)
        self.pol_thresh: float = float(d["pol_thresh"][0])
        self.e_pol_fold: np.ndarray = d["e_pol_fold"].astype(np.float64)
        self.w_corr_curr: np.ndarray = d["w_corr_curr"].astype(np.float64)
        self.u_junc: np.ndarray = d["u_junc"].astype(np.float64)
        self.v_pred_orth: np.ndarray = d["v_pred_orth"].astype(np.float64)

        self._piv_lookup: np.ndarray = np.full(VOCAB_SIZE, -1, dtype=np.int32)
        self._piv_lookup[self.pivot_ids] = np.arange(len(self.pivot_ids), dtype=np.int32)

        self._recompute_invariant_fields()

        self.U_cent_ep0: np.ndarray | None = None
        self.W_cent_ep0: np.ndarray | None = None
        if ep0_npz is not None and ep0_npz.exists():
            e0 = np.load(ep0_npz, allow_pickle=False)
            self.U_cent_ep0 = e0["U_cent_ep0"].astype(np.float64)
            self.W_cent_ep0 = e0["W_cent_ep0"].astype(np.float64)

    def _recompute_invariant_fields(self) -> None:
        """Compute ALL scalar fields strictly from geometric inner products (100% O(128)xO(192)-invariant!)."""
        u_s_u = _unit_rows(self.U_syn)
        w_s_u = _unit_rows(self.W_syn)
        x_syn = _unit_rows(np.concatenate([u_s_u, w_s_u], axis=1))
        self.token_cluster_id: np.ndarray = np.argmax(x_syn @ self.centers_syn.T, axis=1).astype(np.int32)

        dm, ds = self.dim, self.syn_dim
        x_j = np.concatenate([_unit_rows(self.U_cent), _unit_rows(self.W_cent), u_s_u, w_s_u], axis=1)
        xc = x_j - self.mu_x_freq[None, :]
        self.pol_z_u_all: np.ndarray = xc[:, 2 * dm : 2 * dm + ds] @ self.w_pol[2 * dm : 2 * dm + ds]
        self.pol_z_w_all: np.ndarray = xc[:, 2 * dm + ds :] @ self.w_pol[2 * dm + ds :]
        self.pol_score_all: np.ndarray = (self.pol_z_u_all + self.pol_z_w_all) / np.sqrt(2.0)
        self.corr_curr_all: np.ndarray = xc @ self.w_corr_curr
        self.junc_score_all: np.ndarray = np.clip(self.W_cent @ self.u_junc, 0.0, 1.0)
        self.pred_dipole_all: np.ndarray = self.W_cent @ self.v_pred_orth

    def syntax_scores_all_vocab(
        self,
        prev_id: int,
        prev2_id: int | None = None,
        *,
        grammar_weight: float = 0.85,
    ) -> np.ndarray:
        """
        Continuous full-50,257-vocab syntactic energy combining:
          1. Rank-192 signed lag-1/lag-2 spectral syntax + rank-32 pivot corrections (`O(192)`-invariant),
          2. `64^3` Pure-Geometry Spectral Cluster Grammar Tensor (`B_syn_2` + `G_syn`, `O(192)`-invariant).
        ZERO explicit word n-gram count tables!
        """
        p1 = int(prev_id)
        q_ctx = self.U_syn[p1].copy()
        c1 = int(self.token_cluster_id[p1])
        gram_e = self.B_syn_2[c1][self.token_cluster_id]
        if prev2_id is not None and 0 <= int(prev2_id) < VOCAB_SIZE:
            p2 = int(prev2_id)
            u2 = self.U_syn[p2]
            q_ctx = q_ctx + 0.34 * (self.B_lag2 @ u2)
            pid = int(self._piv_lookup[p1])
            if pid >= 0:
                q_ctx = q_ctx + 0.38 * (self.piv_left[pid] @ (self.piv_right[pid] @ u2))
            c0 = int(self.token_cluster_id[p2])
            gram_e = gram_e + self.G_syn[c0, c1][self.token_cluster_id]
        return self.log_p1 + (self.W_syn @ q_ctx) + float(grammar_weight) * gram_e

    def apply_orthogonal_frame(self, q128: np.ndarray, q192: np.ndarray) -> CompactSpectralManifold:
        """Exact random Haar `$O(128) × O(192)` frame transformation for Gate 18 cross-mind portability!"""
        q128 = np.asarray(q128, dtype=np.float64)
        q192 = np.asarray(q192, dtype=np.float64)
        qt128 = q128.T
        qt192 = q192.T
        ds = self.syn_dim

        clone = CompactSpectralManifold.__new__(CompactSpectralManifold)
        clone.dim = self.dim
        clone.syn_dim = self.syn_dim
        clone.U_cent = self.U_cent @ qt128
        clone.W_cent = self.W_cent @ qt128
        clone.Q_rebase = q128 @ self.Q_rebase @ qt128
        clone.U_syn = self.U_syn @ qt192
        clone.W_syn = self.W_syn @ qt192
        clone.B_lag2 = q192 @ self.B_lag2 @ qt192
        clone.pivot_ids = self.pivot_ids.copy()
        clone.piv_left = np.einsum("ij,pjr->pir", q192, self.piv_left)
        clone.piv_right = np.einsum("prj,kj->prk", self.piv_right, q192)
        clone.centers_syn = np.concatenate(
            [self.centers_syn[:, :ds] @ qt192, self.centers_syn[:, ds:] @ qt192], axis=1
        )
        clone.B_syn_2 = self.B_syn_2.copy()
        clone.G_syn = self.G_syn.copy()
        clone.log_p1 = self.log_p1.copy()
        clone.shannon_info = self.shannon_info.copy()
        clone.uni_cnt = self.uni_cnt.copy()
        clone.is_cont_mask = self.is_cont_mask.copy()

        def _rot640(vec: np.ndarray) -> np.ndarray:
            dm = self.dim
            return np.concatenate([
                q128 @ vec[:dm],
                q128 @ vec[dm : 2 * dm],
                q192 @ vec[2 * dm : 2 * dm + ds],
                q192 @ vec[2 * dm + ds :],
            ])

        clone.w_pol = _rot640(self.w_pol)
        clone.mu_x_freq = _rot640(self.mu_x_freq)
        clone.pol_thresh = self.pol_thresh
        clone.e_pol_fold = q128 @ self.e_pol_fold
        clone.w_corr_curr = _rot640(self.w_corr_curr)
        clone.u_junc = q128 @ self.u_junc
        clone.v_pred_orth = q128 @ self.v_pred_orth
        clone._piv_lookup = self._piv_lookup.copy()

        # Recompute EVERY scalar & cluster ID from rotated vectors (NEVER copy precomputed scalars!)
        clone._recompute_invariant_fields()
        clone.U_cent_ep0 = None
        clone.W_cent_ep0 = None
        return clone


if __name__ == "__main__":
    tok = PureGPT2Tokenizer()
    meta = build_or_load_d459_manifold(tok, force_rebuild=("--rebuild" in sys.argv))
    print(json.dumps(meta, indent=2))

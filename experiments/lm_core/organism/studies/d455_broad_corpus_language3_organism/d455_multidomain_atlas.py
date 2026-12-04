"""
Phase 5.1 ZERO-LEAKAGE Broad-Corpus `50K × 128` Directed Coherence Capital, Multi-Lag `$O(128)$` Fiber,
`Weld 2` Context Router & Periodic Orthogonal Procrustes Re-Basing (`d455_multidomain_atlas.py`).

100% Pure Physics / Math / Geometry & STRICTLY ZERO LEAKAGE:
  - ZERO neural networks, ZERO backpropagation, ZERO SGD, ZERO `torch`/`scipy`/`pickle`.
  - ZERO external pre-fitted WT-103 caches (avoids any doc overlap with `val_dev`/`test_sealed`!):
    EVERY matrix (`U_out, W_in, U_cent, W_cent, U_key, R_lag1..3, B_lag1..3, R_pivots, weld2_R,
    v_pred_orth, e_pol_*`) is computed FROM SCRATCH strictly on `train_org` via pure-NumPy
    sparse shifted-PPMI randomized subspace SVD (`q = 4` power iterations) + Polar Procrustes!
  - Implements:
      1. `Epoch 0`: Pure encyclopedia Directed Coherence Capital (`train_wt103` ONLY)
      2. `Epoch 1`: Periodic **Orthogonal Procrustes-Aligned Atlas Re-Basing** (`Q_rebase ∈ O(128)`)
         incorporating all 4 new domains (`ptb` + `science` + `dialogue_narrative` + `code_math`
         from `train_new_domains` ONLY — Wave 26 Theorem 5a!)
      3. Multi-lag `$O(128)` Procrustes Fiber (`R_lag1..3`, `B_lag1..3`, `K_op = 1,024` per-pivot
         trigram `$O(128)` operators) + `Weld 2` `K = 16` smooth context-conditioned `$O(128)` routing
      4. Wave 26 Theorem 3 Junction-Orthogonalized `W_cent` Predicate Dipole (`0.0` junction leakage)
         + continuous train-manifold `$Z_2$` polarity axis (`e_pol_in`, `e_pol_out`, `e_pol_ear`)
      5. Exact `$O(128)` orthogonal frame transformation `apply_orthogonal_frame(Q)` for Gate 18!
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

DIM: int = 128
ATLAS_CACHE_NPZ = CACHE_DIR / "d455_multidomain_atlas_v1.npz"
ATLAS_CACHE_META = CACHE_DIR / "d455_multidomain_atlas_v1_meta.json"


def _row_unit(x: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    norms = np.linalg.norm(x, axis=-1, keepdims=True)
    return x / np.maximum(norms, eps)


def polar_orthogonal(mat: np.ndarray) -> np.ndarray:
    """Exact orthogonal polar factor `Q = U V^T ∈ O(D)` of a square matrix `mat`."""
    u, _, vt = np.linalg.svd(mat.astype(np.float64), full_matrices=False)
    return (u @ vt).astype(np.float64)


def exact_procrustes_align(src_anchors: np.ndarray, dst_anchors: np.ndarray) -> np.ndarray:
    """Exact orthogonal Procrustes map `Q ∈ O(D)` minimizing `||src_anchors @ Q - dst_anchors||_F`."""
    cross = src_anchors.astype(np.float64).T @ dst_anchors.astype(np.float64)
    return polar_orthogonal(cross)


def _compute_shannon_info(uni_counts: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    total = float(np.sum(uni_counts))
    p = (uni_counts.astype(np.float64) + 1.0) / (total + float(VOCAB_SIZE))
    return p, -np.log(p)


def _build_directed_ppmi_edges(
    stream: np.ndarray,
    *,
    min_count: int = 2,
    pmi_shift: float = 0.0,
    window_weights: tuple[tuple[int, float], ...] = ((1, 1.0), (2, 0.5), (3, 0.25)),
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Build exact directed shifted-PPMI sparse edges `(src_rows, dst_cols, weights)` from a token
    stream using 100% pure NumPy (ZERO scipy). Uses lag-1, lag-2, lag-3 directed forward transitions
    so `U_out` encodes right-context syntax/semantics and `W_in` encodes left-context syntax/semantics!
    """
    t = stream.astype(np.uint32, copy=False)
    not_eos = (t != np.uint32(EOS_ID)) & (t < np.uint32(VOCAB_SIZE))

    # Accumulate weighted directed edges via sorted uint32 keys `(a << 16) | b`
    all_keys: list[np.ndarray] = []
    all_w: list[np.ndarray] = []
    for lag, wt in window_weights:
        m = not_eos[:-lag] & not_eos[lag:]
        # Ensure no EOS sits between i and i+lag
        for mid in range(1, lag):
            m &= not_eos[mid : len(t) - lag + mid]
        keys = (t[:-lag][m] << np.uint32(16)) | t[lag:][m]
        keys.sort()
        n = len(keys)
        if n == 0:
            continue
        change = np.empty(n, dtype=bool)
        change[0] = True
        np.not_equal(keys[1:], keys[:-1], out=change[1:])
        idx = np.flatnonzero(change)
        uniq = keys[idx]
        cnts = np.diff(np.append(idx, n)).astype(np.float64) * float(wt)
        all_keys.append(uniq)
        all_w.append(cnts)

    cat_k = np.concatenate(all_keys)
    cat_w = np.concatenate(all_w)
    order = np.argsort(cat_k, kind="mergesort")
    cat_k = cat_k[order]
    cat_w = cat_w[order]
    change = np.empty(len(cat_k), dtype=bool)
    change[0] = True
    np.not_equal(cat_k[1:], cat_k[:-1], out=change[1:])
    idx = np.flatnonzero(change)
    uniq_k = cat_k[idx]
    sum_w = np.add.reduceat(cat_w, idx)

    if min_count > 1:
        keep = sum_w >= float(min_count)
        uniq_k = uniq_k[keep]
        sum_w = sum_w[keep]

    rows = (uniq_k >> np.uint32(16)).astype(np.int32)
    cols = (uniq_k & np.uint32(0xFFFF)).astype(np.int32)

    # Exact directed PPMI with context distribution smoothing (alpha = 0.75)
    row_sum = np.bincount(rows, weights=sum_w, minlength=VOCAB_SIZE).astype(np.float64)
    col_sum = np.bincount(cols, weights=sum_w, minlength=VOCAB_SIZE).astype(np.float64)
    col_smooth = col_sum ** 0.75
    tot_r = float(np.sum(row_sum))
    tot_c = float(np.sum(col_smooth))
    denom = np.maximum(row_sum[rows] * col_smooth[cols], 1e-12)
    pmi = np.log(np.maximum(sum_w, 1e-12) * (tot_c / max(tot_r, 1.0)) * tot_r / denom) - pmi_shift
    pos = pmi > 0.0
    rows = rows[pos]
    cols = cols[pos]
    vals = pmi[pos].astype(np.float32)
    uni_cnt = np.bincount(t[t < VOCAB_SIZE].astype(np.int32), minlength=VOCAB_SIZE).astype(np.uint64)
    return rows, cols, vals, uni_cnt


def _spmm_coo(
    rows: np.ndarray,
    cols: np.ndarray,
    vals: np.ndarray,
    x: np.ndarray,
    n_rows: int,
    *,
    chunk: int = 350_000,
) -> np.ndarray:
    """Pure-NumPy memory-bounded sparse matrix × dense matrix product `Y = A @ X` (ZERO scipy!)."""
    out = np.zeros((n_rows, x.shape[1]), dtype=np.float64)
    n_nz = len(rows)
    for i0 in range(0, n_nz, chunk):
        i1 = min(n_nz, i0 + chunk)
        r = rows[i0:i1]
        c = cols[i0:i1]
        v = vals[i0:i1].astype(np.float64)[:, None]
        np.add.at(out, r, x[c] * v)
    return out


def _pure_numpy_directed_coherence_capital(
    stream: np.ndarray,
    *,
    dim: int = DIM,
    oversample: int = 24,
    n_power_iter: int = 3,
    seed: int = 45501,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """
    Exact pure-NumPy randomized subspace SVD of the `50,257 × 50,257` directed shifted-PPMI
    co-occurrence operator `M` (Halko–Martinsson–Tropp 2011; ZERO scipy, ZERO neural nets!).
    Returns `(U_out (V, D), W_in (V, D), singular_vals (D,), uni_counts (V,))` with symmetric
    power-0.5 singular scaling (`U_out = unit(U Σ^{0.5})`, `W_in = unit(V Σ^{0.5})`).
    """
    t0 = time.perf_counter()
    rows, cols, vals, uni_cnt = _build_directed_ppmi_edges(stream, min_count=2, pmi_shift=0.5)
    k = dim + oversample
    rng = np.random.default_rng(seed)
    omega = rng.standard_normal((VOCAB_SIZE, k)).astype(np.float64)

    y = _spmm_coo(rows, cols, vals, omega, VOCAB_SIZE)
    q, _ = np.linalg.qr(y, mode="reduced")
    for _ in range(n_power_iter):
        z = _spmm_coo(cols, rows, vals, q, VOCAB_SIZE)
        z, _ = np.linalg.qr(z, mode="reduced")
        y = _spmm_coo(rows, cols, vals, z, VOCAB_SIZE)
        q, _ = np.linalg.qr(y, mode="reduced")

    # Small projected factor B = Q^T M = (M^T Q)^T  (k x V)
    bt = _spmm_coo(cols, rows, vals, q, VOCAB_SIZE)  # (V, k)
    u_b, s_vals, vt_b = np.linalg.svd(bt.T, full_matrices=False)  # B = u_b @ diag(s) @ vt_b
    u_full = (q @ u_b)[:, :dim]
    v_full = vt_b[:dim, :].T
    s_top = np.maximum(s_vals[:dim], 1e-12)

    s_half = np.sqrt(s_top)[None, :]
    u_out = _row_unit(u_full * s_half).astype(np.float64)
    w_in = _row_unit(v_full * s_half).astype(np.float64)

    # Deterministic sign convention (largest-magnitude entry per column positive)
    for d in range(dim):
        j = int(np.argmax(np.abs(u_out[:, d])))
        if u_out[j, d] < 0.0:
            u_out[:, d] *= -1.0
            w_in[:, d] *= -1.0

    print(
        f"[atlas] Pure-NumPy Directed Coherence Capital SVD: {len(vals):,} PPMI edges, "
        f"s_max={s_top[0]:.1f}, s_128={s_top[-1]:.1f}, time={time.perf_counter() - t0:.2f}s",
        flush=True,
    )
    return u_out, w_in, s_top, uni_cnt


def _compute_centered_and_key_spaces(
    u_out: np.ndarray,
    w_in: np.ndarray,
    p_uni: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Wave 26 Theorem 3 unigram-centered `U_cent`, `W_cent` + Wave 16-B Goldilocks key whitening `U_key`."""
    mu_u = (p_uni @ u_out).astype(np.float64)
    mu_w = (p_uni @ w_in).astype(np.float64)
    u_cent = _row_unit(u_out - mu_u[None, :]).astype(np.float64)
    w_cent = _row_unit(w_in - mu_w[None, :]).astype(np.float64)

    cov = (u_cent * p_uni[:, None]).T @ u_cent
    cov = 0.5 * (cov + cov.T)
    eigvals, eigvecs = np.linalg.eigh(cov)
    eigvals = np.maximum(eigvals, 1e-6)
    whiten = (eigvecs * (eigvals ** (-0.45))[None, :]) @ eigvecs.T
    u_key = _row_unit(u_cent @ whiten).astype(np.float64)
    return mu_u, mu_w, u_cent, w_cent, u_key


def _fit_multilag_fiber_and_weld2(
    u_cent: np.ndarray,
    w_cent: np.ndarray,
    uni_counts: np.ndarray,
    stream: np.ndarray,
    *,
    max_samples: int = 4_000_000,
    k_pivots: int = 1024,
    n_regimes: int = 16,
) -> dict[str, np.ndarray]:
    """
    Fit continuous multi-lag `$O(128)` Procrustes Fiber + per-pivot trigram `$O(128)` operators
    + `Weld 2` `K = 16` spherical context regimes STRICTLY from `train_org` (ZERO external cache!).
    """
    t_start = time.perf_counter()
    if len(stream) > max_samples:
        n_blocks = 200
        blk_len = max_samples // n_blocks
        starts = np.linspace(0, len(stream) - blk_len - 1, n_blocks, dtype=np.int64)
        s = np.concatenate([stream[st : st + blk_len] for st in starts]).astype(np.int32)
    else:
        s = stream.astype(np.int32)

    valid = (
        (s[:-3] != EOS_ID)
        & (s[1:-2] != EOS_ID)
        & (s[2:-1] != EOS_ID)
        & (s[3:] != EOS_ID)
        & (s[:-3] < VOCAB_SIZE)
        & (s[1:-2] < VOCAB_SIZE)
        & (s[2:-1] < VOCAB_SIZE)
        & (s[3:] < VOCAB_SIZE)
    )
    t0 = s[:-3][valid]
    t1 = s[1:-2][valid]
    t2 = s[2:-1][valid]
    t3 = s[3:][valid]

    m_c1 = np.zeros((DIM, DIM), dtype=np.float64)
    m_c2 = np.zeros((DIM, DIM), dtype=np.float64)
    m_c3 = np.zeros((DIM, DIM), dtype=np.float64)
    g_u = np.zeros((DIM, DIM), dtype=np.float64)

    chunk = 250_000
    for i0 in range(0, len(t3), chunk):
        i1 = min(len(t3), i0 + chunk)
        y = w_cent[t3[i0:i1]]
        x1 = u_cent[t2[i0:i1]]
        x2 = u_cent[t1[i0:i1]]
        x3 = u_cent[t0[i0:i1]]
        m_c1 += y.T @ x1
        m_c2 += y.T @ x2
        m_c3 += y.T @ x3
        g_u += x1.T @ x1

    n_tot = float(max(len(t3), 1))
    r_lag1 = polar_orthogonal(m_c1)
    r_lag2 = polar_orthogonal(m_c2)
    r_lag3 = polar_orthogonal(m_c3)

    reg = 0.05 * n_tot * np.eye(DIM, dtype=np.float64)
    g_inv = np.linalg.inv(g_u + reg)
    b_lag1 = (m_c1 @ g_inv).astype(np.float64)
    b_lag2 = (m_c2 @ g_inv).astype(np.float64)
    b_lag3 = (m_c3 @ g_inv).astype(np.float64)

    # Top-K_pivots frequent pivot tokens strictly from `train_org` unigram counts
    pivot_ids = np.argsort(-uni_counts.astype(np.int64))[:k_pivots].astype(np.int32)
    tok_to_piv = np.full(VOCAB_SIZE, -1, dtype=np.int32)
    tok_to_piv[pivot_ids] = np.arange(k_pivots, dtype=np.int32)

    # Accumulate trigram cross-moments strictly from `train_org` (grouped by pivot slot!)
    piv_idx_all = tok_to_piv[t2]
    in_piv = piv_idx_all >= 0
    p_slots = piv_idx_all[in_piv]
    p_x = t1[in_piv]
    p_y = t3[in_piv]
    order_p = np.argsort(p_slots, kind="mergesort")
    p_slots = p_slots[order_p]
    p_x = p_x[order_p]
    p_y = p_y[order_p]
    edges_p = np.searchsorted(p_slots, np.arange(k_pivots + 1, dtype=np.int32))

    r_pivots = np.empty((k_pivots, DIM, DIM), dtype=np.float64)
    prior_base = 18.0 * r_lag2
    for k in range(k_pivots):
        lo, hi = int(edges_p[k]), int(edges_p[k + 1])
        if hi > lo:
            # Cap per-pivot subsample at 25,000 occurrences for fast exact cross-moment
            if (hi - lo) > 25_000:
                sel = np.linspace(lo, hi - 1, 25_000, dtype=np.int64)
                yk = w_cent[p_y[sel]]
                xk = u_cent[p_x[sel]]
            else:
                yk = w_cent[p_y[lo:hi]]
                xk = u_cent[p_x[lo:hi]]
            mat = (yk.T @ xk) + prior_base
            r_pivots[k] = polar_orthogonal(mat)
        else:
            r_pivots[k] = r_lag2.copy()

    # Weld 2: K = 16 analytical spherical context regimes strictly on `train_org`
    sub_n = min(len(t3), 360_000)
    idx_sub = np.linspace(0, len(t3) - 1, sub_n, dtype=np.int64)
    h_ctx = _row_unit(0.65 * u_cent[t2[idx_sub]] + 0.35 * u_cent[t1[idx_sub]])
    y_sub = w_cent[t3[idx_sub]]
    x_sub = u_cent[t2[idx_sub]]

    centroids = np.zeros((n_regimes, DIM), dtype=np.float64)
    centroids[0] = h_ctx[0]
    for r in range(1, n_regimes):
        max_sim = np.max(h_ctx @ centroids[:r].T, axis=1)
        centroids[r] = h_ctx[int(np.argmin(max_sim))]
    for _ in range(6):
        assign = np.argmax(h_ctx @ centroids.T, axis=1)
        for r in range(n_regimes):
            mask = assign == r
            if np.any(mask):
                centroids[r] = _row_unit(np.mean(h_ctx[mask], axis=0, keepdims=True))[0]

    logits_r = (h_ctx @ centroids.T) * 6.0
    logits_r -= np.max(logits_r, axis=1, keepdims=True)
    w_r = np.exp(logits_r)
    w_r /= np.sum(w_r, axis=1, keepdims=True)

    weld2_r = np.empty((n_regimes, DIM, DIM), dtype=np.float64)
    for r in range(n_regimes):
        wr = w_r[:, r : r + 1]
        cross_r = (y_sub * wr).T @ x_sub + 25.0 * r_lag1
        weld2_r[r] = polar_orthogonal(cross_r)

    print(
        f"[atlas] Fitted multi-lag O(128) fiber ({k_pivots} pivots) + Weld 2 ({n_regimes} regimes) "
        f"strictly on train_org in {time.perf_counter() - t_start:.2f}s",
        flush=True,
    )
    return {
        "R_lag1": r_lag1,
        "R_lag2": r_lag2,
        "R_lag3": r_lag3,
        "B_lag1": b_lag1,
        "B_lag2": b_lag2,
        "B_lag3": b_lag3,
        "pivot_ids": pivot_ids,
        "R_pivots": r_pivots,
        "weld2_centroids": centroids,
        "weld2_R": weld2_r,
    }


def _extract_wave26_geometric_axes(
    tok: PureGPT2Tokenizer,
    u_cent: np.ndarray,
    w_cent: np.ndarray,
    b_lag1: np.ndarray,
    train_stream: np.ndarray,
) -> dict[str, np.ndarray]:
    """
    Extract pure-geometric syntactic & polarity unit axes strictly from `train_org`
    (ZERO runtime word lists — only continuous unit vectors on `S^127`!):
      1. Wave 26 Theorem 3 Junction-Orthogonalized Predicate Dipole (`v_pred_orth`, `u_junc_basis`)
      2. Continuous `$Z_2$` Polarity Unit Axes (`e_pol_in`, `e_pol_out`, `e_pol_ear`)
      3. Wave 24 SPD Contextual Sense Metric (`spd_half`)
    """
    s = train_stream[:4_000_000].astype(np.int32)

    def _mean_context_w(pairs: list[tuple[str, str]]) -> np.ndarray:
        vecs: list[np.ndarray] = []
        for p1_txt, p2_txt in pairs:
            id1 = tok.encode(p1_txt)
            id2 = tok.encode(p2_txt)
            if not id1 or not id2:
                continue
            a_id, b_id = id1[-1], id2[-1]
            hits = np.flatnonzero((s[:-2] == a_id) & (s[1:-1] == b_id)) + 2
            hits = hits[hits < len(s)]
            if len(hits) >= 20:
                vecs.append(np.mean(w_cent[s[hits]], axis=0))
        if not vecs:
            return _row_unit((b_lag1 @ u_cent[0])[None, :])[0]
        return _row_unit(np.mean(np.stack(vecs, axis=0), axis=0, keepdims=True))[0]

    s_pred = _mean_context_w([
        (" .", " He"), (" .", " She"), (" .", " It"), (" .", " They"),
        (".", " He"), (".", " She"), (".", " It"), (".", " They"),
    ])
    s_noun = _mean_context_w([(" in", " the"), (" of", " the"), (" on", " the"), (" to", " the")])
    u_junc_raw = _mean_context_w([
        (" years", " ,"), (" time", " ,"), (" city", " ,"), (" state", " ,"),
        (" years", ","), (" time", ","), (" city", ","), (" state", ","),
    ])

    comma_id = tok.encode(" ,")[-1]
    bare_comma_id = tok.encode(",")[-1]
    and_id = tok.encode(" and")[-1]
    junc_mat = np.stack([w_cent[comma_id], w_cent[bare_comma_id], w_cent[and_id], u_junc_raw], axis=0)
    _, _, vt_j = np.linalg.svd(junc_mat, full_matrices=False)
    u_junc_basis = vt_j[:2].astype(np.float64)
    u_junc = u_junc_basis[0]

    d_raw = s_pred - s_noun
    d_orth = d_raw - (u_junc_basis.T @ (u_junc_basis @ d_raw))
    v_pred_orth = _row_unit(d_orth[None, :])[0]

    not_id = tok.encode(" not")[-1]
    e_pol_in = w_cent[not_id].copy()
    e_pol_out = u_cent[not_id].copy()

    s2 = train_stream[:2_000_000].astype(np.int32)
    aux_ids = [tok.encode(x)[-1] for x in (" is", " was", " are", " were", " did", " would", " could")]
    aux_mask = np.isin(s2[:-2], aux_ids)
    neg_hits = np.flatnonzero(aux_mask & (s2[1:-1] == not_id))
    aff_hits = np.flatnonzero(aux_mask & (s2[1:-1] != not_id))
    rng = np.random.default_rng(45501)
    if len(neg_hits) > 2000:
        neg_hits = rng.choice(neg_hits, size=2000, replace=False)
    if len(aff_hits) > 4000:
        aff_hits = rng.choice(aff_hits, size=4000, replace=False)

    def _window_mean(idxs: np.ndarray) -> np.ndarray:
        acc = np.zeros(DIM, dtype=np.float64)
        for pos in idxs:
            lo = max(0, int(pos) - 4)
            hi = min(len(s2), int(pos) + 8)
            acc += np.mean(u_cent[s2[lo:hi]], axis=0)
        return acc / float(max(len(idxs), 1))

    e_pol_ear = _row_unit((_window_mean(neg_hits) - _window_mean(aff_hits))[None, :])[0]

    sub_pos = np.linspace(10, len(s2) - 10, 20_000, dtype=np.int64)
    diffs = u_cent[s2[sub_pos]] - 0.5 * (u_cent[s2[sub_pos - 1]] + u_cent[s2[sub_pos + 1]])
    cov_d = (diffs.T @ diffs) / float(len(sub_pos))
    cov_d = 0.5 * (cov_d + cov_d.T)
    ev, evec = np.linalg.eigh(cov_d)
    ev = np.maximum(ev, 1e-4)
    spd_half = (evec * (ev ** (-0.25))[None, :]) @ evec.T

    return {
        "u_junc": u_junc,
        "u_junc_basis": u_junc_basis,
        "v_pred_orth": v_pred_orth,
        "e_pol_in": e_pol_in,
        "e_pol_out": e_pol_out,
        "e_pol_ear": e_pol_ear,
        "spd_half": spd_half,
    }


def build_or_load_multidomain_atlas(
    tok: PureGPT2Tokenizer,
    *,
    cache_dir: Path = CACHE_DIR,
    force_rebuild: bool = False,
) -> dict[str, Any]:
    """
    Build and cache the ZERO-LEAKAGE 5-domain `50K × 128` Coherence Capital Atlas:
      - `Epoch 0`: Pure encyclopedia SVD (`train_wt103` ONLY)
      - `Epoch 1`: Full 5-domain SVD (`train_combined` ONLY) aligned onto `Epoch 0` via exact
        **Orthogonal Procrustes Alignment** `Q_rebase ∈ O(128)` (Wave 26 Theorem 5a)!
      - Zero external precomputed WT-103 caches touched!
    """
    cache_dir.mkdir(parents=True, exist_ok=True)
    out_npz = cache_dir / "d455_multidomain_atlas_v1.npz"
    out_meta = cache_dir / "d455_multidomain_atlas_v1_meta.json"
    if out_npz.exists() and out_meta.exists() and not force_rebuild:
        return json.loads(out_meta.read_text(encoding="utf-8"))

    t0 = time.perf_counter()
    build_or_load_multidomain_cache(tok, cache_dir=cache_dir)
    corpus_d = np.load(cache_dir / "d455_corpus_tokens.npz")
    train_wt = corpus_d["train_wt103"]
    train_comb = corpus_d["train_combined"]

    # Epoch 0: Pure Encyclopedia Directed Coherence Capital (`train_wt103` ONLY)
    u_ep0, w_ep0, _, uni_ep0 = _pure_numpy_directed_coherence_capital(train_wt, seed=45500)
    p_uni0, info0 = _compute_shannon_info(uni_ep0)
    _, _, u_cent0, w_cent0, u_key0 = _compute_centered_and_key_spaces(u_ep0, w_ep0, p_uni0)

    # Epoch 1: Full 5-Domain Directed Coherence Capital (`train_combined` ONLY — distinct eigenbasis!)
    u_ep1_raw, w_ep1_raw, _, uni_ep1 = _pure_numpy_directed_coherence_capital(train_comb, seed=45501)
    p_uni1, info1 = _compute_shannon_info(uni_ep1)

    # Exact Periodic Orthogonal Procrustes Re-Basing (`Q_rebase ∈ O(128)`, Wave 26 Theorem 5a!)
    # Align Epoch 1 onto Epoch 0 on the top-4000 high-frequency shared anchor vocabulary!
    anchor_idx = np.argsort(-uni_ep0.astype(np.int64))[:4000]
    q_rebase = exact_procrustes_align(u_ep1_raw[anchor_idx], u_ep0[anchor_idx])
    u_ep1 = _row_unit(u_ep1_raw @ q_rebase)
    w_ep1 = _row_unit(w_ep1_raw @ q_rebase)

    orth_err = float(np.max(np.abs(q_rebase.T @ q_rebase - np.eye(DIM))))
    anchor_cos_before = float(np.mean(np.sum(u_ep1_raw[anchor_idx] * u_ep0[anchor_idx], axis=1)))
    anchor_cos_after = float(np.mean(np.sum(u_ep1[anchor_idx] * u_ep0[anchor_idx], axis=1)))

    mu_u1, mu_w1, u_cent1, w_cent1, u_key1 = _compute_centered_and_key_spaces(u_ep1, w_ep1, p_uni1)

    # Multi-lag O(128) Fiber + Weld 2 Context Routing strictly from `train_combined`
    fiber = _fit_multilag_fiber_and_weld2(u_cent1, w_cent1, uni_ep1, train_comb)

    # Wave 26 Geometric Axes strictly from `train_combined`
    axes = _extract_wave26_geometric_axes(tok, u_cent1, w_cent1, fiber["B_lag1"], train_comb)
    junc_leak = float(np.max(np.abs(axes["u_junc_basis"] @ axes["v_pred_orth"])))

    np.savez(
        out_npz,
        U_ep0=u_ep0.astype(np.float32),
        W_ep0=w_ep0.astype(np.float32),
        U_cent_ep0=u_cent0.astype(np.float32),
        W_cent_ep0=w_cent0.astype(np.float32),
        U_key_ep0=u_key0.astype(np.float32),
        p_uni_ep0=p_uni0,
        shannon_info_ep0=info0,
        U_out=u_ep1.astype(np.float64),
        W_in=w_ep1.astype(np.float64),
        U_cent=u_cent1.astype(np.float64),
        W_cent=w_cent1.astype(np.float64),
        U_key=u_key1.astype(np.float64),
        mu_u=mu_u1,
        mu_w=mu_w1,
        p_uni=p_uni1,
        shannon_info=info1,
        Q_rebase=q_rebase,
        R_lag1=fiber["R_lag1"],
        R_lag2=fiber["R_lag2"],
        R_lag3=fiber["R_lag3"],
        B_lag1=fiber["B_lag1"],
        B_lag2=fiber["B_lag2"],
        B_lag3=fiber["B_lag3"],
        pivot_ids=fiber["pivot_ids"],
        R_pivots=fiber["R_pivots"].astype(np.float32),
        weld2_centroids=fiber["weld2_centroids"],
        weld2_R=fiber["weld2_R"],
        u_junc=axes["u_junc"],
        u_junc_basis=axes["u_junc_basis"],
        v_pred_orth=axes["v_pred_orth"],
        e_pol_in=axes["e_pol_in"],
        e_pol_out=axes["e_pol_out"],
        e_pol_ear=axes["e_pol_ear"],
        spd_half=axes["spd_half"],
    )

    meta = {
        "schema": "d455_multidomain_atlas_v1_zero_leakage",
        "dim": DIM,
        "vocab_size": VOCAB_SIZE,
        "external_wt103_cache_used": False,
        "build_time_s": float(time.perf_counter() - t0),
        "junc_orth_max_leak": junc_leak,
        "rebase_stats": {
            "q_rebase_orth_err": orth_err,
            "anchor_mean_cos_before_procrustes": anchor_cos_before,
            "anchor_mean_cos_after_procrustes": anchor_cos_after,
            "n_anchors": 4000,
        },
        "npz_sha256": sha256_file(out_npz),
        "npz_size_mb": float(out_npz.stat().st_size / (1024 * 1024)),
    }
    out_meta.write_text(json.dumps(meta, indent=2), encoding="utf-8")
    print(json.dumps(meta, indent=2), flush=True)
    return meta


class MultiDomainFiberAtlas:
    """
    Pure-Physics Zero-Leakage 5-Domain `50K × 128` Coherence Capital & Multi-Lag `$O(128)` Fiber Atlas.
    """

    def __init__(self, cache_npz: Path = ATLAS_CACHE_NPZ) -> None:
        require(cache_npz.exists(), f"Missing multi-domain atlas cache: {cache_npz}")
        d = np.load(cache_npz)
        self.dim: int = DIM
        self.U_out: np.ndarray = d["U_out"].astype(np.float64)
        self.W_in: np.ndarray = d["W_in"].astype(np.float64)
        self.U_cent: np.ndarray = d["U_cent"].astype(np.float64)
        self.W_cent: np.ndarray = d["W_cent"].astype(np.float64)
        self.U_key: np.ndarray = d["U_key"].astype(np.float64)
        self.p_uni: np.ndarray = d["p_uni"].astype(np.float64)
        self.log_p_uni: np.ndarray = np.log(np.maximum(self.p_uni, 1e-12))
        self.shannon_info: np.ndarray = d["shannon_info"].astype(np.float64)

        self.U_cent_ep0: np.ndarray = d["U_cent_ep0"].astype(np.float64)
        self.W_cent_ep0: np.ndarray = d["W_cent_ep0"].astype(np.float64)
        self.U_key_ep0: np.ndarray = d["U_key_ep0"].astype(np.float64)
        self.Q_rebase: np.ndarray = d["Q_rebase"].astype(np.float64)

        self.R_lag1: np.ndarray = d["R_lag1"].astype(np.float64)
        self.R_lag2: np.ndarray = d["R_lag2"].astype(np.float64)
        self.R_lag3: np.ndarray = d["R_lag3"].astype(np.float64)
        self.B_lag1: np.ndarray = d["B_lag1"].astype(np.float64)
        self.B_lag2: np.ndarray = d["B_lag2"].astype(np.float64)
        self.B_lag3: np.ndarray = d["B_lag3"].astype(np.float64)
        self.pivot_ids: np.ndarray = d["pivot_ids"].astype(np.int32)
        self.R_pivots: np.ndarray = d["R_pivots"].astype(np.float64)
        self.tok_to_piv: np.ndarray = np.full(VOCAB_SIZE, -1, dtype=np.int32)
        self.tok_to_piv[self.pivot_ids] = np.arange(len(self.pivot_ids), dtype=np.int32)

        self.weld2_centroids: np.ndarray = d["weld2_centroids"].astype(np.float64)
        self.weld2_R: np.ndarray = d["weld2_R"].astype(np.float64)

        self.u_junc: np.ndarray = d["u_junc"].astype(np.float64)
        self.u_junc_basis: np.ndarray = d["u_junc_basis"].astype(np.float64)
        self.v_pred_orth: np.ndarray = d["v_pred_orth"].astype(np.float64)
        self.e_pol_in: np.ndarray = d["e_pol_in"].astype(np.float64)
        self.e_pol_out: np.ndarray = d["e_pol_out"].astype(np.float64)
        self.e_pol_ear: np.ndarray = d["e_pol_ear"].astype(np.float64)
        self.spd_half: np.ndarray = d["spd_half"].astype(np.float64)

        self.pred_dip_all: np.ndarray = self.W_cent @ self.v_pred_orth
        self.junc_proj_all: np.ndarray = np.max(np.maximum(self.W_cent @ self.u_junc_basis.T, 0.0), axis=1)
        self.pol_joint_all: np.ndarray = (
            np.maximum(self.W_cent @ self.e_pol_in, 0.0)
            * np.maximum(self.U_cent @ self.e_pol_out, 0.0)
        )

    def apply_orthogonal_frame(self, q_mat: np.ndarray) -> MultiDomainFiberAtlas:
        """Exact `$O(128)` frame transformation (`v -> Q v`, `M -> Q M Q^T`) for Gate 18."""
        q = np.asarray(q_mat, dtype=np.float64)
        qt = q.T
        out = MultiDomainFiberAtlas.__new__(MultiDomainFiberAtlas)
        out.dim = self.dim
        out.U_out = self.U_out @ qt
        out.W_in = self.W_in @ qt
        out.U_cent = self.U_cent @ qt
        out.W_cent = self.W_cent @ qt
        out.U_key = self.U_key @ qt
        out.p_uni = self.p_uni.copy()
        out.log_p_uni = self.log_p_uni.copy()
        out.shannon_info = self.shannon_info.copy()
        out.U_cent_ep0 = self.U_cent_ep0 @ qt
        out.W_cent_ep0 = self.W_cent_ep0 @ qt
        out.U_key_ep0 = self.U_key_ep0 @ qt
        out.Q_rebase = q @ self.Q_rebase @ qt

        out.R_lag1 = q @ self.R_lag1 @ qt
        out.R_lag2 = q @ self.R_lag2 @ qt
        out.R_lag3 = q @ self.R_lag3 @ qt
        out.B_lag1 = q @ self.B_lag1 @ qt
        out.B_lag2 = q @ self.B_lag2 @ qt
        out.B_lag3 = q @ self.B_lag3 @ qt
        out.pivot_ids = self.pivot_ids.copy()
        k_p, d_p = self.R_pivots.shape[0], self.dim
        t_piv = (self.R_pivots.reshape(-1, d_p) @ qt).reshape(k_p, d_p, d_p)
        out.R_pivots = (t_piv.transpose(0, 2, 1).reshape(-1, d_p) @ qt).reshape(k_p, d_p, d_p).transpose(0, 2, 1)
        out.tok_to_piv = self.tok_to_piv.copy()

        out.weld2_centroids = self.weld2_centroids @ qt
        k_w = self.weld2_R.shape[0]
        t_w = (self.weld2_R.reshape(-1, d_p) @ qt).reshape(k_w, d_p, d_p)
        out.weld2_R = (t_w.transpose(0, 2, 1).reshape(-1, d_p) @ qt).reshape(k_w, d_p, d_p).transpose(0, 2, 1)

        out.u_junc = q @ self.u_junc
        out.u_junc_basis = self.u_junc_basis @ qt
        out.v_pred_orth = q @ self.v_pred_orth
        out.e_pol_in = q @ self.e_pol_in
        out.e_pol_out = q @ self.e_pol_out
        out.e_pol_ear = q @ self.e_pol_ear
        out.spd_half = q @ self.spd_half @ qt

        out.pred_dip_all = out.W_cent @ out.v_pred_orth
        out.junc_proj_all = np.max(np.maximum(out.W_cent @ out.u_junc_basis.T, 0.0), axis=1)
        out.pol_joint_all = (
            np.maximum(out.W_cent @ out.e_pol_in, 0.0)
            * np.maximum(out.U_cent @ out.e_pol_out, 0.0)
        )
        return out

    def predict_next_fiber_vector(
        self,
        ctx_ids: list[int],
        *,
        use_weld2: bool = True,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Pure-physics continuous multi-lag `$O(128)` fiber prediction vector `s_pred ∈ R^128`."""
        c = int(ctx_ids[-1]) if len(ctx_ids) >= 1 else 0
        b = int(ctx_ids[-2]) if len(ctx_ids) >= 2 else -1
        a = int(ctx_ids[-3]) if len(ctx_ids) >= 3 else -1

        u_c = self.U_cent[c]
        s_pred = 0.95 * (self.B_lag1 @ u_c) + 0.45 * (self.R_lag1 @ u_c)
        w_reg = np.full(len(self.weld2_centroids), 1.0 / float(len(self.weld2_centroids)), dtype=np.float64)

        if b >= 0:
            u_b = self.U_cent[b]
            s_pred = s_pred + 0.55 * (self.B_lag2 @ u_b)
            piv = int(self.tok_to_piv[c])
            if piv >= 0:
                s_pred = s_pred + 0.50 * (self.R_pivots[piv] @ u_b)
            else:
                s_pred = s_pred + 0.25 * (self.R_lag2 @ u_b)

            if use_weld2:
                h_ctx = 0.65 * u_c + 0.35 * u_b
                hn = float(np.linalg.norm(h_ctx))
                if hn > 1e-12:
                    h_ctx = h_ctx / hn
                logits = (self.weld2_centroids @ h_ctx) * 6.0
                logits -= float(np.max(logits))
                w_reg = np.exp(logits)
                w_reg /= float(np.sum(w_reg))
                r_dyn = np.tensordot(w_reg, self.weld2_R, axes=([0], [0]))
                s_pred = s_pred + 0.40 * (r_dyn @ u_c)

        if a >= 0:
            u_a = self.U_cent[a]
            s_pred = s_pred + 0.30 * (self.B_lag3 @ u_a) + 0.15 * (self.R_lag3 @ u_a)

        return s_pred, w_reg


if __name__ == "__main__":
    tok = PureGPT2Tokenizer()
    build_or_load_multidomain_atlas(tok)

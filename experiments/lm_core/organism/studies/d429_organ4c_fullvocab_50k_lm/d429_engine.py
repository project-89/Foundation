"""
Pure-Physics Organ 4C Full-Vocabulary (`38,430`-word) Fiber-Bundle LM Engine (`d429_engine.py`).

100% analytical NumPy/SciPy geometry — ZERO neural networks, ZERO autograd frameworks,
ZERO SGD, ZERO learned activation layers, ZERO `A*`/`BFS`/`DFS`/`Dijkstra`/queues,
ZERO `pickle`, ZERO bare `assert` statements.

Explicitly documents all non-learned geometric nonlinearities and closed-form linear solvers
(following `d427` Fable `m8`):
  - Unit-sphere L2 projection `x / ||x||_2` on `S^{d-1}`,
  - Tempered Boltzmann log-softmax normalization `sum_v p(v) = 1.0 +/- 1e-9` across all `38,430` words,
  - Wave 12 Thm 2 Hill novelty / archive-sparsity gate,
  - Closed-form SVD Orthogonal Procrustes polar projections onto `O(d)`,
  - Closed-form Tikhonov resolvent / spectral contraction `||P_base||_2 <= kappa_max < 1`,
  - Hand-coded linear adjoints `b <- b R^T` with projected Procrustes Gauss-Seidel updates,
  - Analytical centered spectral orthant sectorization and exact `O(d^2)` Sherman-Morrison updates.

Read-only external imports from `platonic-manifolds/zero_nn/` are loaded via an isolated
virtual package namespace (`_pm_zero_nn`) so ONLY the four audited zero-assert modules
(`nematic_lohe.py`, `causal_nematic.py`, `sparse_coherence_capital.py`, `procrustes_gauge.py`)
are ever executed (never touching `platonic-manifolds/` on disk and never loading unrelated files).
"""
from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
import importlib.util
import math
import os
from pathlib import Path
import sys
import time
import types
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import numpy as np  # noqa: E402
import scipy.sparse as sp  # noqa: E402

_PKG_DIR = Path(__file__).resolve().parent
if str(_PKG_DIR) not in sys.path:
    sys.path.insert(0, str(_PKG_DIR))

from d429_data import PLATONIC_ZERO_NN_DIR  # noqa: E402


def _require(cond: bool, msg: str) -> None:
    """Explicit runtime invariant check immune to `python3 -O`."""
    if not cond:
        raise RuntimeError(msg)


# ---------------------------------------------------------------------------
# Strictly Read-Only Isolated Loader for Audited `platonic-manifolds/zero_nn/` Modules
# ---------------------------------------------------------------------------
def _load_readonly_zero_nn_modules() -> tuple[Any, Any, Any, Any]:
    pkg_name = "_pm_zero_nn"
    if pkg_name not in sys.modules:
        pkg = types.ModuleType(pkg_name)
        pkg.__path__ = [str(PLATONIC_ZERO_NN_DIR)]
        sys.modules[pkg_name] = pkg

    loaded: list[Any] = []
    for mod_short in ("nematic_lohe", "causal_nematic", "sparse_coherence_capital", "procrustes_gauge"):
        full_name = f"{pkg_name}.{mod_short}"
        if full_name in sys.modules:
            loaded.append(sys.modules[full_name])
            continue
        fpath = PLATONIC_ZERO_NN_DIR / f"{mod_short}.py"
        _require(fpath.is_file(), f"Missing read-only external module: {fpath}")
        spec = importlib.util.spec_from_file_location(full_name, str(fpath))
        _require(spec is not None and spec.loader is not None, f"Failed spec load for {fpath}")
        mod = importlib.util.module_from_spec(spec)
        mod.__package__ = pkg_name
        sys.modules[full_name] = mod
        spec.loader.exec_module(mod)  # type: ignore[union-attr]
        loaded.append(mod)
    return loaded[0], loaded[1], loaded[2], loaded[3]


_mod_nem, _mod_cnem, _mod_scc, _mod_pg = _load_readonly_zero_nn_modules()

# Re-exported strictly read-only primitives from `platonic-manifolds/zero_nn/`
SparseCoherenceCapitalBath = _mod_scc.SparseCoherenceCapitalBath
SparseDirectedCoherenceCapitalBath = _mod_scc.SparseDirectedCoherenceCapitalBath
build_sif_weights = _mod_scc.build_sif_weights
insert_online_sparse_directed_coherence_capital = _mod_scc.insert_online_sparse_directed_coherence_capital
solve_sparse_coherence_capital = _mod_scc.solve_sparse_coherence_capital
solve_sparse_directed_coherence_capital = _mod_scc.solve_sparse_directed_coherence_capital

fit_abelian_torus_u1 = _mod_pg.fit_abelian_torus_u1
fit_procrustes_orthogonal = _mod_pg.fit_procrustes_orthogonal
fit_ridge_linear_operator = _mod_pg.fit_ridge_linear_operator
max_orthogonality_error = _mod_pg.max_orthogonality_error
max_pairwise_commutator = _mod_pg.max_pairwise_commutator
real_schur_torus_basis = _mod_pg.real_schur_torus_basis
relax_spherical_nematic_batch_diagnostics = _mod_pg.relax_spherical_nematic_batch_diagnostics
row_l2_normalize = _mod_nem.row_l2_normalize


def fit_procrustes_pairs(U: np.ndarray, V: np.ndarray, reg_lam: float = 1e-4) -> np.ndarray:
    """Closed-form regularized Orthogonal Procrustes maximizing tr(R^T (U^T V + reg_lam I))."""
    Ua = np.asarray(U, dtype=np.float64)
    Va = np.asarray(V, dtype=np.float64)
    d = int(Ua.shape[1])
    return fit_procrustes_orthogonal(Ua.T @ Va + float(reg_lam) * np.eye(d, dtype=np.float64))


# ---------------------------------------------------------------------------
# FV1: Exact Sparse Full-Vocabulary TRUE Interpolated Kneser-Ney (KN-3 & KN-4)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class TrueInterpolatedKNArchive:
    """
    Exact full-vocabulary TRUE Interpolated Kneser-Ney 3-gram and 4-gram archive
    (Chen & Goodman 1999) with analytical Ney-Essen discounts `D_k = n1 / (n1 + 2 n2)`:
      - Unigram continuation backoff `p_cont1(w)` summing identically to `1.0`.
      - Continuation bigram backoff `P_cont^(2)(w | w1)` built from distinct trigram left contexts!
      - Raw 3-gram highest order for `KN-3` (`sum_w P_KN3(w | w2, w1) == 1.0 +/- 1e-12`).
      - Continuation trigram backoff `P_cont^(3)(w | w2, w1)` built from distinct 4-gram left contexts!
      - Raw 4-gram highest order for `KN-4` (`sum_w P_KN4(w | w3, w2, w1) == 1.0 +/- 1e-12`).
    """

    vocab_size: int
    d2: float
    d3: float
    d4: float
    p_cont1: np.ndarray
    bi_cont_packed: dict[int, tuple[np.ndarray, np.ndarray, float]]
    tri_raw_packed: dict[tuple[int, int], tuple[np.ndarray, np.ndarray, float, float]]
    tri_cont_packed: dict[tuple[int, int], tuple[np.ndarray, np.ndarray, float]]
    quad_raw_packed: dict[tuple[int, int, int], tuple[np.ndarray, np.ndarray, float]]
    n_bigram_types: int
    n_trigram_types: int
    n_quadgram_types: int


def _ney_essen_discount(counts: Counter[Any]) -> float:
    n1 = sum(1 for c in counts.values() if c == 1)
    n2 = sum(1 for c in counts.values() if c == 2)
    val = float(n1) / float(max(n1 + 2 * n2, 1))
    return float(min(max(val, 0.10), 0.95))


def build_true_interpolated_kn_archive(
    train_articles: list[np.ndarray],
    vocab_size: int,
) -> tuple[TrueInterpolatedKNArchive, np.ndarray, Counter[tuple[int, int]], set[tuple[int, int, int]]]:
    """Build exact train-only TRUE Interpolated KN-3 & KN-4 archive across full vocabulary `V`."""
    V = int(vocab_size)
    uni_counts = np.zeros(V, dtype=np.int64)
    bi_counts: Counter[tuple[int, int]] = Counter()
    tri_counts: Counter[tuple[int, int, int]] = Counter()
    quad_counts: Counter[tuple[int, int, int, int]] = Counter()

    for art in train_articles:
        uni_counts += np.bincount(art, minlength=V)
        al = art.tolist()
        L = len(al)
        for i in range(L - 1):
            bi_counts[(al[i], al[i + 1])] += 1
        for i in range(L - 2):
            tri_counts[(al[i], al[i + 1], al[i + 2])] += 1
        for i in range(L - 3):
            quad_counts[(al[i], al[i + 1], al[i + 2], al[i + 3])] += 1

    d2 = _ney_essen_discount(bi_counts)
    d3 = _ney_essen_discount(tri_counts)
    d4 = _ney_essen_discount(quad_counts)

    # Level 1: Unigram continuation probability
    cont1 = np.zeros(V, dtype=np.float64)
    for (_, b) in bi_counts:
        cont1[b] += 1.0
    eps1 = 1e-4
    p_cont1 = (cont1 + eps1) / float(np.sum(cont1) + eps1 * float(V))

    # Level 2: TRUE continuation bigram N1+(., w1, w0) from trigram types
    bi_cont_map: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))
    for (_, w1, w0) in tri_counts:
        bi_cont_map[w1][w0] += 1
    bi_cont_packed: dict[int, tuple[np.ndarray, np.ndarray, float]] = {}
    for w1, dmap in bi_cont_map.items():
        denom = float(sum(dmap.values()))
        idx = np.fromiter(dmap.keys(), dtype=np.int32, count=len(dmap))
        cnts = np.fromiter(dmap.values(), dtype=np.float64, count=len(dmap))
        bi_cont_packed[w1] = (idx, np.maximum(cnts - d2, 0.0) / denom, (d2 * float(len(dmap))) / denom)

    # Level 3A: Raw trigram for KN-3 (also stores context total count c2 for novelty gating!)
    tri_raw_map: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    for (w2, w1, w0), c in tri_counts.items():
        tri_raw_map[(w2, w1)].append((w0, c))
    tri_raw_packed: dict[tuple[int, int], tuple[np.ndarray, np.ndarray, float, float]] = {}
    for ctx, lst in tri_raw_map.items():
        denom = float(sum(c for _, c in lst))
        idx = np.array([w for w, _ in lst], dtype=np.int32)
        cnts = np.array([c for _, c in lst], dtype=np.float64)
        tri_raw_packed[ctx] = (idx, np.maximum(cnts - d3, 0.0) / denom, (d3 * float(len(lst))) / denom, denom)

    # Level 3B: TRUE continuation trigram N1+(., w2, w1, w0) from 4-gram types (for KN-4)
    tri_cont_map: dict[tuple[int, int], dict[int, int]] = defaultdict(lambda: defaultdict(int))
    for (_, w2, w1, w0) in quad_counts:
        tri_cont_map[(w2, w1)][w0] += 1
    tri_cont_packed: dict[tuple[int, int], tuple[np.ndarray, np.ndarray, float]] = {}
    for ctx, dmap in tri_cont_map.items():
        denom = float(sum(dmap.values()))
        idx = np.fromiter(dmap.keys(), dtype=np.int32, count=len(dmap))
        cnts = np.fromiter(dmap.values(), dtype=np.float64, count=len(dmap))
        tri_cont_packed[ctx] = (idx, np.maximum(cnts - d3, 0.0) / denom, (d3 * float(len(dmap))) / denom)

    # Level 4: Raw 4-gram for KN-4
    quad_raw_map: dict[tuple[int, int, int], list[tuple[int, int]]] = defaultdict(list)
    for (w3, w2, w1, w0), c in quad_counts.items():
        quad_raw_map[(w3, w2, w1)].append((w0, c))
    quad_raw_packed: dict[tuple[int, int, int], tuple[np.ndarray, np.ndarray, float]] = {}
    for ctx, lst in quad_raw_map.items():
        denom = float(sum(c for _, c in lst))
        idx = np.array([w for w, _ in lst], dtype=np.int32)
        cnts = np.array([c for _, c in lst], dtype=np.float64)
        quad_raw_packed[ctx] = (idx, np.maximum(cnts - d4, 0.0) / denom, (d4 * float(len(lst))) / denom)

    archive = TrueInterpolatedKNArchive(
        vocab_size=V,
        d2=d2,
        d3=d3,
        d4=d4,
        p_cont1=p_cont1,
        bi_cont_packed=bi_cont_packed,
        tri_raw_packed=tri_raw_packed,
        tri_cont_packed=tri_cont_packed,
        quad_raw_packed=quad_raw_packed,
        n_bigram_types=len(bi_counts),
        n_trigram_types=len(tri_counts),
        n_quadgram_types=len(quad_counts),
    )
    return archive, uni_counts, bi_counts, set(tri_counts.keys())


def fill_kn3_kn4_batch(
    archive: TrueInterpolatedKNArchive,
    w_p3: np.ndarray,
    w_p2: np.ndarray,
    w_p1: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, float]:
    """
    Fill exact full-vocabulary `(B, V)` probability matrices for TRUE Interpolated `KN-3` and `KN-4`
    and verify exact normalization `max |sum_v p(v) - 1.0| < 1e-9` on EVERY row!
    """
    B = int(len(w_p1))
    V = archive.vocab_size
    P_kn2c = np.broadcast_to(archive.p_cont1, (B, V)).copy()
    bi_p = archive.bi_cont_packed
    for j in range(B):
        pk = bi_p.get(int(w_p1[j]))
        if pk is not None:
            idx, vals, lam = pk
            P_kn2c[j] *= lam
            P_kn2c[j, idx] += vals

    P_kn3 = P_kn2c.copy()
    P_kn3c = P_kn2c
    tri_r = archive.tri_raw_packed
    tri_c = archive.tri_cont_packed
    for j in range(B):
        a2 = int(w_p2[j])
        if a2 >= 0:
            ctx = (a2, int(w_p1[j]))
            pk3 = tri_r.get(ctx)
            if pk3 is not None:
                idx, vals, lam, _ = pk3
                P_kn3[j] *= lam
                P_kn3[j, idx] += vals
            pk3c = tri_c.get(ctx)
            if pk3c is not None:
                idx, vals, lam = pk3c
                P_kn3c[j] *= lam
                P_kn3c[j, idx] += vals

    P_kn4 = P_kn3c
    quad_r = archive.quad_raw_packed
    for j in range(B):
        a3 = int(w_p3[j])
        if a3 >= 0:
            pk4 = quad_r.get((a3, int(w_p2[j]), int(w_p1[j])))
            if pk4 is not None:
                idx, vals, lam = pk4
                P_kn4[j] *= lam
                P_kn4[j, idx] += vals

    err3 = float(np.max(np.abs(np.sum(P_kn3, axis=1) - 1.0)))
    err4 = float(np.max(np.abs(np.sum(P_kn4, axis=1) - 1.0)))
    max_err = max(err3, err4)
    _require(max_err < 1e-9, f"KN-3/KN-4 exact probability normalization violated: {max_err:.3e}")
    return P_kn3, P_kn4, max_err


# ---------------------------------------------------------------------------
# FV2: Analytical Centered Spectral Orthants & Curved Context-Dependent Gauge R_w(s)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class SpectralOrthantPartition:
    """Closed-form balanced `K = 2^n_bits` geometric partition of `S^{d-1}` (zero NN/SGD)."""

    n_bits: int
    n_sectors: int
    mu: np.ndarray        # (d,)
    axes: np.ndarray      # (n_bits, d)
    thresh: np.ndarray    # (n_bits,)


def fit_spectral_orthant_partition(S_train: np.ndarray, n_bits: int = 2, stride: int = 8) -> SpectralOrthantPartition:
    """Closed-form SVD of centered context covariance + exact median thresholds for balanced sectors."""
    X = np.asarray(S_train[::max(int(stride), 1)], dtype=np.float64)
    norms = np.linalg.norm(X, axis=1)
    X = X[norms > 0.5]
    _require(len(X) >= 32, f"Too few non-zero context states for spectral orthants: {len(X)}")
    mu = np.mean(X, axis=0)
    Xc = X - mu[None, :]
    cov = (Xc.T @ Xc) / float(len(Xc))
    _, _, Vt = np.linalg.svd(cov, full_matrices=False)
    axes = Vt[: int(n_bits)].copy()
    proj = Xc @ axes.T
    thresh = np.median(proj, axis=0)
    return SpectralOrthantPartition(
        n_bits=int(n_bits),
        n_sectors=1 << int(n_bits),
        mu=mu,
        axes=axes,
        thresh=thresh,
    )


def assign_spectral_orthants(S: np.ndarray, part: SpectralOrthantPartition) -> np.ndarray:
    proj = (np.asarray(S, dtype=np.float64) - part.mu[None, :]) @ part.axes.T
    bits = (proj >= part.thresh[None, :]).astype(np.int64)
    out = np.zeros(len(S), dtype=np.int64)
    for b in range(part.n_bits):
        out |= bits[:, b] << b
    return out


def build_causal_multiscale_context_stream(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    sif_w: np.ndarray,
    *,
    rho_long: float = 0.88,
    gamma_prev1: float = 0.55,
    gamma_long: float = 0.45,
) -> dict[str, np.ndarray]:
    """
    Strictly causal left-context builder for WikiText-2 articles (reset at every article boundary!).
    For every transition `t -> t + 1`:
      - `u_cur[t]`: immediate speaking vector `U_out[w_t]`
      - `s_long[t]`: SIF-weighted causal running topic state strictly from `w_0 .. w_{t-1}`
      - `c_ctx[t]`: unit-normalized composite left-context `norm(gamma_prev1 * u_{t-1} + gamma_long * s_long[t])`
    """
    d = int(U_out.shape[1])
    sl_l: list[np.ndarray] = []
    up_l: list[np.ndarray] = []
    uc_l: list[np.ndarray] = []
    wc_l: list[np.ndarray] = []
    wn_l: list[np.ndarray] = []
    p2_l: list[np.ndarray] = []
    p3_l: list[np.ndarray] = []

    one_m_rho = 1.0 - float(rho_long)
    for art in articles:
        L = len(art)
        if L < 2:
            continue
        u_arr = U_out[art]
        sw_arr = sif_w[art]
        sl_a = np.empty((L - 1, d), dtype=np.float64)
        up_a = np.zeros((L - 1, d), dtype=np.float64)
        s = np.zeros(d, dtype=np.float64)
        for t in range(L - 1):
            sl_a[t] = s
            if t > 0:
                up_a[t] = u_arr[t - 1]
                cand = float(rho_long) * s + one_m_rho * float(sw_arr[t]) * u_arr[t]
                n = float(np.linalg.norm(cand))
                s = cand / n if n > 1e-12 else u_arr[t]
            else:
                s = u_arr[0].copy()
        sl_l.append(sl_a)
        up_l.append(up_a)
        uc_l.append(u_arr[:-1])
        wc_l.append(art[:-1])
        wn_l.append(art[1:])
        p2 = np.full(L - 1, -1, dtype=np.int32)
        p2[1:] = art[:-2]
        p3 = np.full(L - 1, -1, dtype=np.int32)
        p3[2:] = art[:-3]
        p2_l.append(p2)
        p3_l.append(p3)

    s_long = np.vstack(sl_l)
    u_prev = np.vstack(up_l)
    u_cur = np.vstack(uc_l)
    c_ctx = row_l2_normalize(float(gamma_prev1) * u_prev + float(gamma_long) * s_long)
    return {
        "s_long": s_long,
        "u_prev": u_prev,
        "u_cur": u_cur,
        "c_ctx": c_ctx,
        "w_cur": np.concatenate(wc_l),
        "w_nxt": np.concatenate(wn_l),
        "w_p2": np.concatenate(p2_l),
        "w_p3": np.concatenate(p3_l),
    }


def fit_curved_gauge_connections(
    c_ctx: np.ndarray,
    w_cur: np.ndarray,
    w_nxt: np.ndarray,
    sectors: np.ndarray,
    W_in: np.ndarray,
    *,
    k_ops: int = 512,
    n_sectors: int = 4,
    lam_glob: float = 25.0,
    lam_stat: float = 35.0,
    lam_curv: float = 60.0,
    min_count_stat: int = 40,
    min_count_curv: int = 60,
) -> dict[str, Any]:
    """
    Fit hierarchical closed-form Orthogonal Procrustes connections in `O(d)`:
      1. `R_glob in O(d)`: global fallback shrinking toward `I_d`.
      2. `R_stat[w] in O(d)` (`K = 1`, flat word-only connection): shrinks toward `R_glob`.
      3. `R_curv[w, k] in O(d)` (`K = n_sectors`, curved context-dependent connection!):
         shrinks toward `R_stat[w]` inside each balanced geometric context sector `k = c(s_long)`.

    Guarantees exact `O(d)` orthogonality `< 1e-12` and measures non-zero gauge curvature
    `||R_{w, k1} - R_{w, k2}||_F` across sectors for identical words `w`!
    """
    d = int(W_in.shape[1])
    N = int(len(w_cur))
    K_op = int(k_ops)
    K_sec = int(n_sectors)

    M_glob = np.zeros((d, d), dtype=np.float64)
    for s0 in range(0, N, 250000):
        s1 = min(N, s0 + 250000)
        M_glob += c_ctx[s0:s1].T @ W_in[w_nxt[s0:s1]]
    R_glob = fit_procrustes_orthogonal(M_glob + float(lam_glob) * np.eye(d, dtype=np.float64))

    R_glob_sec = np.empty((K_sec, d, d), dtype=np.float64)
    for k in range(K_sec):
        idx_k = np.nonzero(sectors == k)[0]
        Mk = np.zeros((d, d), dtype=np.float64)
        for s0 in range(0, len(idx_k), 250000):
            sl = idx_k[s0 : s0 + 250000]
            Mk += c_ctx[sl].T @ W_in[w_nxt[sl]]
        R_glob_sec[k] = fit_procrustes_orthogonal(Mk + float(lam_curv) * R_glob)

    R_stat = np.broadcast_to(R_glob, (K_op + 1, d, d)).copy()
    R_curv = np.broadcast_to(R_glob_sec[None, :, :, :], (K_op + 1, K_sec, d, d)).copy()

    in_k = w_cur < K_op
    wk = w_cur[in_k]
    idx_all = np.nonzero(in_k)[0]
    order = np.argsort(wk, kind="mergesort")
    wk_s = wk[order]
    idx_s = idx_all[order]
    bounds = np.searchsorted(wk_s, np.arange(K_op + 1))

    n_stat_fit = 0
    n_curv_cells_fit = 0
    curv_norms: list[float] = []

    for w in range(K_op):
        lo, hi = int(bounds[w]), int(bounds[w + 1])
        if hi - lo < int(min_count_stat):
            R_curv[w] = R_stat[w]
            continue
        sl = idx_s[lo:hi]
        Xw = c_ctx[sl]
        Yw = W_in[w_nxt[sl]]
        R_stat[w] = fit_procrustes_orthogonal(Xw.T @ Yw + float(lam_stat) * R_glob)
        n_stat_fit += 1

        sw = sectors[sl]
        fitted_ks: list[int] = []
        for k in range(K_sec):
            mk = sw == k
            if int(np.sum(mk)) >= int(min_count_curv):
                R_curv[w, k] = fit_procrustes_orthogonal(Xw[mk].T @ Yw[mk] + float(lam_curv) * R_stat[w])
                n_curv_cells_fit += 1
                fitted_ks.append(k)
            else:
                R_curv[w, k] = R_stat[w]
        if len(fitted_ks) >= 2:
            best_c = 0.0
            for i_a in range(len(fitted_ks)):
                for i_b in range(i_a + 1, len(fitted_ks)):
                    ka, kb = fitted_ks[i_a], fitted_ks[i_b]
                    cn = float(np.linalg.norm(R_curv[w, ka] - R_curv[w, kb], ord="fro"))
                    if cn > best_c:
                        best_c = cn
            curv_norms.append(best_c)

    orth_stat = max_orthogonality_error(R_stat)
    orth_curv = max(max_orthogonality_error(R_curv[:, k]) for k in range(K_sec))
    return {
        "R_glob": R_glob,
        "R_stat": R_stat,
        "R_curv": R_curv,
        "n_stat_fit": int(n_stat_fit),
        "n_curv_cells_fit": int(n_curv_cells_fit),
        "mean_word_curvature_fro": float(np.mean(curv_norms)) if curv_norms else 0.0,
        "max_word_curvature_fro": float(np.max(curv_norms)) if curv_norms else 0.0,
        "max_orth_err": float(max(orth_stat, orth_curv)),
    }


# ---------------------------------------------------------------------------
# FV3: Unsupervised Coherence-Dip / SM-Surprise NPD `R_super` Span Folding
# ---------------------------------------------------------------------------
def detect_unsupervised_npd_spans(
    article: np.ndarray,
    U_out: np.ndarray,
    W_in: np.ndarray,
    P_sal: np.ndarray,
    *,
    tau_dip: float,
    tau_sal: float,
    tau_close: float,
    min_span: int = 5,
    max_span: int = 22,
    bridge_thresh: float = 0.30,
) -> list[tuple[int, int, np.ndarray, np.ndarray]]:
    """
    100% unsupervised, strictly causal Coherence-Dip + Sherman-Morrison Surprise span detector
    (ZERO oracle brackets, ZERO syntactic parser, ZERO peeking at future targets!).

    Returns list of `(open_i, close_j, h_pre, z_super)` tuples where `close_j < L - 1` is
    decided strictly using tokens `0 .. close_j` before predicting `close_j + 1`.
    """
    L = len(article)
    if L < min_span + 3:
        return []
    u_a = U_out[article]
    w_a = W_in[article]
    coh = np.zeros(L, dtype=np.float64)
    coh[1:] = np.sum(u_a[:-1] * w_a[1:], axis=1)
    sal = np.log1p(np.maximum(0.0, np.sum((w_a @ P_sal) * w_a, axis=1)))
    sal_w = np.where(sal >= float(tau_sal), sal, 0.0)

    spans: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    h = w_a[0].copy()
    open_i = -1
    h_pre = np.zeros_like(h)
    z_sum = np.zeros_like(h)

    for t in range(1, L - 1):
        wt_v = w_a[t]
        if open_i < 0:
            if sal[t - 1] >= float(tau_sal) and coh[t] <= float(tau_dip):
                h_pre = row_l2_normalize(0.75 * w_a[t - 1] + 0.25 * h)
                open_i = t
                z_sum = float(sal_w[t]) * wt_v
        else:
            slen = t - open_i + 1
            z_sum = z_sum + float(sal_w[t]) * wt_v
            should_close = (slen >= int(min_span)) and (
                (coh[t] <= float(tau_close) and slen >= int(min_span) + 1)
                or (float(np.dot(h_pre, wt_v)) >= float(bridge_thresh))
                or (slen >= int(max_span))
            )
            if should_close:
                zn = float(np.linalg.norm(z_sum))
                z_sup = (z_sum / zn) if zn > 1e-12 else row_l2_normalize(np.mean(w_a[open_i : t + 1], axis=0))
                spans.append((open_i, t, h_pre.copy(), z_sup))
                open_i = -1
        h = row_l2_normalize(0.35 * wt_v + 0.65 * h)
    return spans


def fit_npd_rsuper_class_ops(
    train_spans: list[tuple[np.ndarray, np.ndarray, np.ndarray]],
    dim: int,
    n_classes: int = 8,
    n_sweeps: int = 3,
) -> dict[str, Any]:
    """
    Analytical Wave 12 Thm 5 Gauss-Seidel Orthogonal Procrustes calibration of span-step
    operators `R_cls[0..K-1] in O(d)` maximizing `<h_pre @ prod_{m=i}^j R_cls[c_m], y_post>`
    strictly on unsupervised `train` spans!
    """
    d = int(dim)
    K = int(n_classes)
    R_cls = np.broadcast_to(np.eye(d, dtype=np.float64), (K, d, d)).copy()
    _require(len(train_spans) >= 100, f"Too few train spans for NPD R_super fit: {len(train_spans)}")

    def _obj(Rc: np.ndarray) -> float:
        tot_o = 0.0
        for hp, cseq, y in train_spans:
            v = hp
            for c in cseq:
                v = v @ Rc[c]
            tot_o += float(np.dot(v, y))
        return tot_o / float(len(train_spans))

    obj_init = _obj(R_cls)
    cur_o = obj_init
    eye_d = np.eye(d, dtype=np.float64)

    for _sw in range(int(n_sweeps)):
        for k in range(K):
            Mk = np.zeros((d, d), dtype=np.float64)
            cnt_k = 0
            for hp, cseq, y in train_spans:
                if k not in cseq:
                    continue
                Ls = len(cseq)
                pref = np.empty((Ls, d), dtype=np.float64)
                v = hp
                for m in range(Ls):
                    pref[m] = v
                    v = v @ R_cls[cseq[m]]
                b = y.copy()
                for m in range(Ls - 1, -1, -1):
                    c = int(cseq[m])
                    if c == k:
                        Mk += np.outer(pref[m], b)
                        cnt_k += 1
                    b = b @ R_cls[c].T
            if cnt_k < 50:
                continue
            for damp in (800.0, 2000.0, 6000.0):
                Rc_try = fit_procrustes_orthogonal(Mk + float(damp) * eye_d)
                old = R_cls[k]
                R_cls[k] = Rc_try
                oc = _obj(R_cls)
                if oc >= cur_o - 1e-12:
                    cur_o = oc
                    break
                R_cls[k] = old

    return {
        "R_cls": R_cls,
        "obj_init_identity": float(obj_init),
        "obj_final": float(cur_o),
        "max_orth_err": max_orthogonality_error(R_cls),
        "max_dev_from_id_fro": float(max(np.linalg.norm(R_cls[c] - eye_d, ord="fro") for c in range(K))),
    }


# ---------------------------------------------------------------------------
# FV4: Fast Exact Procrustes Sequence Transport & Matched-Sweep DOF-Matched SO(2)^m
# ---------------------------------------------------------------------------
def transport_sequence_state(
    tok_ids: list[int],
    op_ids: list[int],
    Z_tok: np.ndarray,
    R_ops: np.ndarray,
) -> np.ndarray:
    """Exact isometric parallel-transport sequence recurrence `h_{t+1} = (h_t + Z[tok_t]) @ R[op_t]`."""
    h = np.zeros(int(Z_tok.shape[1]), dtype=np.float64)
    for tok, op in zip(tok_ids, op_ids):
        h = (h + Z_tok[int(tok)]) @ R_ops[int(op)]
    return h


def fit_gauss_seidel_procrustes_seq(
    sentences: list[tuple[list[int], list[int], np.ndarray]],
    Z_tok: np.ndarray,
    n_ops: int,
    *,
    abelian: bool = False,
    n_sweeps: int = 35,
    rng: np.random.Generator,
) -> dict[str, Any]:
    """
    Monotone Gauss-Seidel Orthogonal Procrustes sequence-operator fitter (exact linear adjoints
    `b <- b R^T` + SVD polar projection onto `O(D)` or `SO(2)^{D/2}`).
    """
    D = int(Z_tok.shape[1])
    if abelian:
        M_f = np.zeros((D, D), dtype=np.float64)
        for toks, _, y in sentences:
            M_f += np.outer(np.sum(Z_tok[toks], axis=0), y)
        Q_ab = real_schur_torus_basis(fit_procrustes_orthogonal(M_f + 0.1 * rng.standard_normal((D, D))))
        D_ops = np.array(
            [fit_abelian_torus_u1(np.eye(D) + 0.25 * rng.standard_normal((D, D))) for _ in range(n_ops)],
            dtype=np.float64,
        )
        R = np.einsum("ab,kbc,dc->kad", Q_ab.T, D_ops, Q_ab)
    else:
        Q_ab = np.eye(D, dtype=np.float64)
        R = np.array(
            [fit_procrustes_orthogonal(np.eye(D) + 0.25 * rng.standard_normal((D, D))) for _ in range(n_ops)],
            dtype=np.float64,
        )

    def _obj(Rc: np.ndarray) -> float:
        return sum(float(np.dot(transport_sequence_state(t, o, Z_tok, Rc), y)) for t, o, y in sentences) / float(len(sentences))

    cur = _obj(R)
    ns = float(len(sentences))
    for _ in range(int(n_sweeps)):
        prev = cur
        for k in range(int(n_ops)):
            M = np.zeros((D, D), dtype=np.float64)
            hit = False
            for toks, ops, y in sentences:
                if k not in ops:
                    continue
                hit = True
                T = len(toks)
                ub = np.zeros((T, D), dtype=np.float64)
                h = np.zeros(D, dtype=np.float64)
                for t in range(T):
                    ub[t] = h + Z_tok[toks[t]]
                    h = ub[t] @ R[ops[t]]
                b = y.copy()
                for t in range(T - 1, -1, -1):
                    if ops[t] == k:
                        M += np.outer(ub[t], b)
                    b = b @ R[ops[t]].T
            if not hit or float(np.linalg.norm(M)) < 1e-12:
                continue
            for damp in (0.0, 0.25, 1.0, 4.0, 16.0):
                Mt = M + (damp * ns) * R[k]
                if abelian:
                    Rc = Q_ab.T @ fit_abelian_torus_u1(Q_ab @ Mt @ Q_ab.T) @ Q_ab
                else:
                    Rc = fit_procrustes_orthogonal(Mt)
                Ro = R[k]
                R[k] = Rc
                oc = _obj(R)
                if oc >= cur - 1e-12:
                    cur = oc
                    break
                R[k] = Ro
        if abs(cur - prev) < 1e-8:
            break

    return {
        "R_ops": R,
        "final_obj": float(cur),
        "dof_per_op": int((D // 2) if abelian else ((D * (D - 1)) // 2)),
        "max_orth_err": max_orthogonality_error(R),
        "max_commutator": max_pairwise_commutator(R),
    }


def fit_dof_matched_commuting_torus_fast(
    sentences: list[tuple[list[int], list[int], np.ndarray]],
    Z_tok: np.ndarray,
    n_ops: int,
    *,
    n_sweeps: int = 35,
    readout_reg: float = 1e-2,
    rng: np.random.Generator,
) -> dict[str, Any]:
    """
    Exact Parameter/DOF-Matched AND Sweep-Matched Strictly Commuting `SO(2)^{dof}` Torus Control!
    Uses exact block-2x2 rotation arithmetic `(cos_k, sin_k)` in `O(D_lift)` per token (50x faster
    than dense `D_lift x D_lift`, algebraically identical!), and materializes the full `(n_ops, D_lift, D_lift)`
    matrices to certify `||A_k^T A_k - I||_F < 1e-12` and `||A_i A_j - A_j A_i||_F < 1e-12`!
    """
    D = int(Z_tok.shape[1])
    dof = (D * (D - 1)) // 2
    D_lift = 2 * dof
    _require(D_lift % D == 0, f"D_lift={D_lift} not divisible by D={D}")
    n_rep = D_lift // D

    E_lift = np.hstack([
        fit_procrustes_orthogonal(rng.standard_normal((D, D))) / math.sqrt(float(n_rep))
        for _ in range(n_rep)
    ])
    Z_l = Z_tok @ E_lift  # (V, D_lift)

    # Represent each block-2x2 SO(2)^dof operator by (cos_ops[k], sin_ops[k]) of shape (dof,)
    angles = rng.uniform(-math.pi, math.pi, size=(n_ops, dof))
    cos_ops = np.cos(angles)
    sin_ops = np.sin(angles)

    Y_cal = np.array([y for _, _, y in sentences], dtype=np.float64)
    eye_l = float(readout_reg) * np.eye(D_lift, dtype=np.float64)

    def _run_block(toks: list[int], ops: list[int], cs: np.ndarray, sn: np.ndarray) -> np.ndarray:
        h0 = np.zeros(dof, dtype=np.float64)
        h1 = np.zeros(dof, dtype=np.float64)
        for tok, op in zip(toks, ops):
            z = Z_l[tok]
            u0 = h0 + z[0::2]
            u1 = h1 + z[1::2]
            c = cs[op]
            s = sn[op]
            # Row vector [u0, u1] @ [[c, s], [-s, c]] = [u0*c - u1*s, u0*s + u1*c]
            h0 = u0 * c - u1 * s
            h1 = u0 * s + u1 * c
        out = np.empty(D_lift, dtype=np.float64)
        out[0::2] = h0
        out[1::2] = h1
        return out

    def _fit_w_mse(cs: np.ndarray, sn: np.ndarray) -> tuple[np.ndarray, float]:
        H = np.array([_run_block(t, o, cs, sn) for t, o, _ in sentences], dtype=np.float64)
        W = np.linalg.solve(H.T @ H + eye_l, H.T @ Y_cal)
        mse = float(np.mean(np.sum((H @ W - Y_cal) ** 2, axis=1)))
        return W, mse

    W_out, cur_mse = _fit_w_mse(cos_ops, sin_ops)
    for _sw in range(int(n_sweeps)):
        prev = cur_mse
        for k in range(int(n_ops)):
            a_acc = np.zeros(dof, dtype=np.float64)
            b_acc = np.zeros(dof, dtype=np.float64)
            hit = False
            for toks, ops, y in sentences:
                if k not in ops:
                    continue
                hit = True
                T = len(toks)
                u0_buf = np.empty((T, dof), dtype=np.float64)
                u1_buf = np.empty((T, dof), dtype=np.float64)
                h0 = np.zeros(dof, dtype=np.float64)
                h1 = np.zeros(dof, dtype=np.float64)
                for t in range(T):
                    z = Z_l[toks[t]]
                    u0 = h0 + z[0::2]
                    u1 = h1 + z[1::2]
                    u0_buf[t] = u0
                    u1_buf[t] = u1
                    op = ops[t]
                    c = cos_ops[op]
                    s = sin_ops[op]
                    h0 = u0 * c - u1 * s
                    h1 = u0 * s + u1 * c
                h_full = np.empty(D_lift, dtype=np.float64)
                h_full[0::2] = h0
                h_full[1::2] = h1
                b_vec = (y - (h_full @ W_out)) @ W_out.T
                b0 = b_vec[0::2].copy()
                b1 = b_vec[1::2].copy()
                for t in range(T - 1, -1, -1):
                    op = ops[t]
                    if op == k:
                        # Exact 2x2 block projection: a = M00 + M11, b = M01 - M10
                        a_acc += u0_buf[t] * b0 + u1_buf[t] * b1
                        b_acc += u0_buf[t] * b1 - u1_buf[t] * b0
                    c = cos_ops[op]
                    s = sin_ops[op]
                    # Adjoint: [b0, b1] @ [[c, -s], [s, c]] = [b0*c + b1*s, -b0*s + b1*c]
                    nb0 = b0 * c + b1 * s
                    nb1 = -b0 * s + b1 * c
                    b0, b1 = nb0, nb1
            if not hit or float(np.linalg.norm(a_acc) + np.linalg.norm(b_acc)) < 1e-12:
                continue
            for damp in (2.0, 10.0, 50.0):
                ta = a_acc + float(damp) * cos_ops[k]
                tb = b_acc + float(damp) * sin_ops[k]
                nn = np.hypot(ta, tb)
                c_cand = np.where(nn > 1e-15, ta / np.maximum(nn, 1e-15), 1.0)
                s_cand = np.where(nn > 1e-15, tb / np.maximum(nn, 1e-15), 0.0)
                co, so = cos_ops[k].copy(), sin_ops[k].copy()
                cos_ops[k], sin_ops[k] = c_cand, s_cand
                Wc, mc = _fit_w_mse(cos_ops, sin_ops)
                if mc <= cur_mse + 1e-12:
                    W_out, cur_mse = Wc, mc
                    break
                cos_ops[k], sin_ops[k] = co, so
        if abs(prev - cur_mse) < 1e-7:
            break

    # Materialize exact full (n_ops, D_lift, D_lift) matrices for orthogonality & commutator certification!
    A_ops = np.zeros((n_ops, D_lift, D_lift), dtype=np.float64)
    idx_even = np.arange(0, D_lift, 2)
    idx_odd = idx_even + 1
    for k in range(n_ops):
        A_ops[k, idx_even, idx_even] = cos_ops[k]
        A_ops[k, idx_even, idx_odd] = sin_ops[k]
        A_ops[k, idx_odd, idx_even] = -sin_ops[k]
        A_ops[k, idx_odd, idx_odd] = cos_ops[k]

    return {
        "A_ops": A_ops,
        "E_lift": E_lift,
        "Z_lift": Z_l,
        "W_out": W_out,
        "D_lift": int(D_lift),
        "dof_per_op": int(dof),
        "final_mse": float(cur_mse),
        "max_orth_err": max_orthogonality_error(A_ops),
        "max_commutator": max_pairwise_commutator(A_ops),
    }


# ---------------------------------------------------------------------------
# FV5: Analytical Fiber Bundle Split & Relation Operator (Base Contraction + O(D_f) Fiber)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class FiberBundleSplit:
    """Exact orthogonal Base + Routing-Fiber decomposition `E = B + F` (`Q_B^T Q_F == 0`)."""

    Q_B: np.ndarray
    Q_F: np.ndarray
    dim_total: int
    dim_base: int
    dim_fiber: int
    orth_split_err: float


def compute_spectral_fiber_bundle_split(V_tails: np.ndarray, dim_base: int) -> FiberBundleSplit:
    Va = np.asarray(V_tails, dtype=np.float64)
    D = int(Va.shape[1])
    _require(1 <= int(dim_base) < D, f"Invalid dim_base={dim_base} for D={D}")
    _, _, Vt = np.linalg.svd(Va, full_matrices=False)
    Q_B = Vt[: int(dim_base)].T.copy()
    Q_F = Vt[int(dim_base) :].T.copy()
    err_b = float(np.linalg.norm(Q_B.T @ Q_B - np.eye(int(dim_base)), ord="fro"))
    err_f = float(np.linalg.norm(Q_F.T @ Q_F - np.eye(D - int(dim_base)), ord="fro"))
    err_c = float(np.linalg.norm(Q_B.T @ Q_F, ord="fro"))
    return FiberBundleSplit(
        Q_B=Q_B,
        Q_F=Q_F,
        dim_total=D,
        dim_base=int(dim_base),
        dim_fiber=int(D - int(dim_base)),
        orth_split_err=max(err_b, err_f, err_c),
    )


def fit_fiber_bundle_relation_operator(
    U: np.ndarray,
    V: np.ndarray,
    bundle: FiberBundleSplit,
    *,
    lam_base: float = 2.0,
    kappa_max: float = 0.95,
    lam_fiber: float = 2.0,
    gamma_fiber: float = 0.20,
) -> dict[str, Any]:
    Ua = np.asarray(U, dtype=np.float64)
    Va = np.asarray(V, dtype=np.float64)
    D = bundle.dim_total
    Q_B = bundle.Q_B
    Q_F = bundle.Q_F

    P_raw = np.linalg.solve(Ua.T @ Ua + float(lam_base) * np.eye(D, dtype=np.float64), Ua.T @ (Va @ Q_B))
    Up, sv, Vtp = np.linalg.svd(P_raw, full_matrices=False)
    sv_c = np.minimum(sv, float(kappa_max))
    P_con = (Up * sv_c[None, :]) @ Vtp
    base_spec_norm = float(sv_c[0]) if len(sv_c) > 0 else 0.0

    R_fiber = fit_procrustes_pairs(Ua @ Q_F, Va @ Q_F, reg_lam=float(lam_fiber))
    fiber_orth_err = max_orthogonality_error(R_fiber)

    T_base_only = P_con @ Q_B.T
    T_fb = T_base_only + float(gamma_fiber) * (Q_F @ R_fiber @ Q_F.T)
    return {
        "T_fb": T_fb,
        "T_base_only": T_base_only,
        "P_base": P_con,
        "R_fiber": R_fiber,
        "base_spectral_norm": base_spec_norm,
        "fiber_orth_err": fiber_orth_err,
        "dof_base_entries": int(D * bundle.dim_base),
        "dof_fiber_skew": int((bundle.dim_fiber * (bundle.dim_fiber - 1)) // 2),
    }


# ---------------------------------------------------------------------------
# FV6: Full-Vocab (`38,430`) Sub-ms Zero-Drift Whitened Sparse Online Inserter
# ---------------------------------------------------------------------------
class SparseWhitenedBathInserter:
    """
    Sub-millisecond `O(nnz_row * d + d^2)` Zero-Drift Online Vocabulary Inserter over a frozen
    full-vocabulary (`38,430`-word) `SparseDirectedCoherenceCapitalBath`:
      - Anchor embeddings `U_out`, `W_in` are strictly read-only (`0.0` anchor drift across all `38,430` rows).
      - Uses frozen token-frequency-weighted inverse covariance `P_0 = (C_freq + eps0 I)^{-1}`
        (immutable -> exact `0.0` inter-query drift!) to cancel Zipfian stopword/hub mean-cone bias
        completely unsupervised, evaluating BOTH unrelaxed whitening and frozen-bath nematic relaxation
        transparently (`d427 D4`).
      - Maintains exact `O(d^2)` Sherman-Morrison running precision `P_t = S_t^{-1}` and geometric
        surprise `I_t = log(1 + z_t^T P_{t-1} z_t)` verifying exact Matrix Determinant Lemma
        telescoping `|log det S_T - (log det S_0 + sum I_t)| < 1e-12`!
    """

    def __init__(
        self,
        bath: SparseDirectedCoherenceCapitalBath,
        uni_counts: np.ndarray,
        *,
        eps0: float = 0.005,
    ) -> None:
        self.U_out: np.ndarray = bath.U_out.astype(np.float64, copy=True)
        self.W_in: np.ndarray = bath.W_in.astype(np.float64, copy=True)
        self.U_out.setflags(write=False)
        self.W_in.setflags(write=False)
        self.V: int = int(self.U_out.shape[0])
        self.d: int = int(self.U_out.shape[1])
        self.C_jw: np.ndarray = bath.C_jw.astype(np.float64, copy=True)
        self.gamma_over_neff: float = float(bath.gamma_self / max(float(bath.n_eff), 1.0))

        p_tok = np.asarray(uni_counts, dtype=np.float64)
        p_tok = p_tok / max(float(np.sum(p_tok)), 1.0)
        self.C_freq_u: np.ndarray = (self.U_out.T * p_tok[None, :]) @ self.U_out
        self.C_freq_w: np.ndarray = (self.W_in.T * p_tok[None, :]) @ self.W_in

        eye_d = np.eye(self.d, dtype=np.float64)
        self.S0_u: np.ndarray = self.C_freq_w + float(eps0) * eye_d
        self.S0_w: np.ndarray = self.C_freq_u + float(eps0) * eye_d
        self.P0_u: np.ndarray = np.linalg.inv(self.S0_u)
        self.P0_w: np.ndarray = np.linalg.inv(self.S0_w)
        self.P0_u.setflags(write=False)
        self.P0_w.setflags(write=False)

        # Running Sherman-Morrison surprise precision matrix P_t on combined S_0 = C_freq_w + eps0 I
        self.P_sm: np.ndarray = self.P0_u.copy()
        self.S_exact: np.ndarray = self.S0_u.copy()
        _, ld0 = np.linalg.slogdet(self.S0_u)
        self.logdet_0: float = float(ld0)
        self.cum_surprise: float = 0.0
        self.inserted_count: int = 0

    def insert_single_sparse(
        self,
        out_indices: np.ndarray,
        out_weights: np.ndarray,
        in_indices: np.ndarray,
        in_weights: np.ndarray,
        *,
        nematic_steps: int = 0,
        nematic_scale: float = 0.05,
        update_surprise: bool = True,
    ) -> dict[str, Any]:
        """Insert one unseen token in `O(nnz_row * d + d^2)` (< 0.1 ms) with 0.0 drift."""
        t0 = time.perf_counter()
        pu = (out_weights @ self.W_in[out_indices]) if len(out_indices) > 0 else np.zeros(self.d, dtype=np.float64)
        pw = (in_weights @ self.U_out[in_indices]) if len(in_indices) > 0 else np.zeros(self.d, dtype=np.float64)

        def _whiten_and_opt_relax(pull: np.ndarray, P0: np.ndarray) -> tuple[np.ndarray, int]:
            pn = float(np.linalg.norm(pull))
            if pn <= 1e-12:
                return np.zeros(self.d, dtype=np.float64), 0
            hw = P0 @ pull
            hwn = float(np.linalg.norm(hw))
            z = hw / max(hwn, 1e-12)
            if int(nematic_steps) <= 0:
                return z, 0
            h_unit = z.copy()
            g_loc = float(nematic_scale) * self.gamma_over_neff

            def _eloc(v: np.ndarray) -> float:
                return float(-np.dot(h_unit, v) + 0.5 * g_loc * np.dot(v, self.C_jw @ v))

            e_cur = _eloc(z)
            e_hist = [e_cur]
            eta = 0.25
            for _ in range(int(nematic_steps)):
                g = h_unit - g_loc * (self.C_jw @ z)
                gt = g - float(np.dot(z, g)) * z
                gn = float(np.linalg.norm(gt))
                if gn <= 1e-11:
                    break
                d_dir = gt / gn
                acc = False
                for _bt in range(8):
                    zc = z + eta * d_dir
                    zc /= max(float(np.linalg.norm(zc)), 1e-12)
                    ec = _eloc(zc)
                    if ec <= e_cur:
                        z, e_cur, acc = zc, ec, True
                        eta = min(eta * 1.15, 0.8)
                        break
                    eta *= 0.5
                e_hist.append(e_cur)
                if not acc:
                    break
            viol = sum(1 for k in range(1, len(e_hist)) if e_hist[k] > e_hist[k - 1] + 1e-14)
            return z, int(viol)

        u_q, v_u = _whiten_and_opt_relax(pu, self.P0_u)
        w_q, v_w = _whiten_and_opt_relax(pw, self.P0_w)

        # Exact O(d^2) Sherman-Morrison surprise & MDL precision update on u_q
        u_sm = self.P_sm @ u_q
        q_t = float(max(0.0, float(np.dot(u_q, u_sm))))
        I_t = float(math.log1p(q_t))
        if update_surprise and float(np.linalg.norm(u_q)) > 1e-12:
            self.P_sm = self.P_sm - np.outer(u_sm, u_sm) / (1.0 + q_t)
            self.P_sm = 0.5 * (self.P_sm + self.P_sm.T)
            self.S_exact = self.S_exact + np.outer(u_q, u_q)
            self.cum_surprise += I_t
            self.inserted_count += 1

        elapsed_ms = (time.perf_counter() - t0) * 1e3
        return {
            "u_q": u_q,
            "w_q": w_q,
            "surprise": I_t,
            "elapsed_ms": float(elapsed_ms),
            "lyapunov_violations": int(v_u + v_w),
        }

    def mdl_telescoping_error(self) -> float:
        _, ld_now = np.linalg.slogdet(self.S_exact)
        return float(abs(float(ld_now) - (self.logdet_0 + self.cum_surprise)))


# ---------------------------------------------------------------------------
# Deterministic Seed-0 Organ 4C Algebraic Invariants Certificate
# ---------------------------------------------------------------------------
def verify_all_organ4c_invariants() -> dict[str, Any]:
    """
    Deterministic Seed-0 mathematical invariants certificate verifying ALL Organ 4C substrate
    algebraic laws prior to pre-fresh locking and confirmatory execution.
    """
    rng = np.random.default_rng(np.random.SeedSequence([0, 429, 0]))
    D = 16
    R1 = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    R2 = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    orth_err = max_orthogonality_error(np.stack([R1, R2], axis=0))
    nonab_comm = max_pairwise_commutator(np.stack([R1, R2], axis=0))

    # Lifted DOF-matched SO(2)^{120} orthogonality & commutativity
    D_lift = D * (D - 1)
    A1 = fit_abelian_torus_u1(rng.standard_normal((D_lift, D_lift)))
    A2 = fit_abelian_torus_u1(rng.standard_normal((D_lift, D_lift)))
    ab_orth = max_orthogonality_error(np.stack([A1, A2], axis=0))
    ab_comm = max_pairwise_commutator(np.stack([A1, A2], axis=0))

    # Sparse Directed Coherence Capital monotone legality + exact 0.0 online drift
    V_s = 64
    M_raw = rng.random((V_s, V_s))
    M_sp = sp.csr_matrix(np.where(M_raw > 0.85, M_raw, 0.0))
    _, bath = solve_sparse_directed_coherence_capital(M_sp, dim=32, p=0.5, steps=20, inner_steps=2, seed=7)
    U_before = bath.U_out.copy()
    W_before = bath.W_in.copy()
    M_out_q = sp.csr_matrix(np.where(rng.random((4, V_s)) > 0.85, 1.5, 0.0))
    M_in_q = sp.csr_matrix(np.where(rng.random((4, V_s)) > 0.85, 1.5, 0.0))
    Z_all, _, _ = insert_online_sparse_directed_coherence_capital(M_out_q, M_in_q, bath, query_steps=10)
    Z_one, _, _ = insert_online_sparse_directed_coherence_capital(M_out_q[3:4], M_in_q[3:4], bath, query_steps=10)
    scc_iq_drift = float(np.max(np.abs(Z_all[3] - Z_one[0])))
    scc_anc_drift = float(max(np.max(np.abs(bath.U_out - U_before)), np.max(np.abs(bath.W_in - W_before))))

    # SparseWhitenedBathInserter exact MDL & 0.0 drift
    uni_s = rng.integers(5, 500, size=V_s)
    ins_a = SparseWhitenedBathInserter(bath, uni_s, eps0=0.05)
    ins_b = SparseWhitenedBathInserter(bath, uni_s, eps0=0.05)
    r_a = [
        ins_a.insert_single_sparse(
            M_out_q.indices[M_out_q.indptr[i] : M_out_q.indptr[i + 1]],
            M_out_q.data[M_out_q.indptr[i] : M_out_q.indptr[i + 1]],
            M_in_q.indices[M_in_q.indptr[i] : M_in_q.indptr[i + 1]],
            M_in_q.data[M_in_q.indptr[i] : M_in_q.indptr[i + 1]],
            nematic_steps=0,
        )
        for i in range(4)
    ]
    r_b = ins_b.insert_single_sparse(
        M_out_q.indices[M_out_q.indptr[3] : M_out_q.indptr[4]],
        M_out_q.data[M_out_q.indptr[3] : M_out_q.indptr[4]],
        M_in_q.indices[M_in_q.indptr[3] : M_in_q.indptr[4]],
        M_in_q.data[M_in_q.indptr[3] : M_in_q.indptr[4]],
        nematic_steps=0,
    )
    wh_iq_drift = float(max(np.max(np.abs(r_a[3]["u_q"] - r_b["u_q"])), np.max(np.abs(r_a[3]["w_q"] - r_b["w_q"]))))
    mdl_err = ins_a.mdl_telescoping_error()

    # Fiber Bundle split + contractive base + isometric fiber
    U_syn = row_l2_normalize(rng.standard_normal((80, 32)))
    V_syn = row_l2_normalize(rng.standard_normal((80, 32)))
    bundle = compute_spectral_fiber_bundle_split(V_syn, dim_base=20)
    fb_op = fit_fiber_bundle_relation_operator(U_syn, V_syn, bundle, lam_base=2.0, kappa_max=0.95, gamma_fiber=0.20)

    passed = bool(
        orth_err < 1e-12
        and ab_orth < 1e-12
        and nonab_comm > 1.0
        and ab_comm < 1e-12
        and bath.monotone_legal
        and scc_anc_drift == 0.0
        and scc_iq_drift == 0.0
        and wh_iq_drift == 0.0
        and mdl_err < 1e-12
        and bundle.orth_split_err < 1e-12
        and fb_op["base_spectral_norm"] <= 0.95 + 1e-12
        and fb_op["fiber_orth_err"] < 1e-12
    )
    _require(passed, "Organ 4C deterministic pillar invariants failed!")
    return {
        "passed": passed,
        "max_orth_err": float(f"{orth_err:.3e}"),
        "lifted_abelian_orth_err": float(f"{ab_orth:.3e}"),
        "nonabelian_commutator_fro": round(nonab_comm, 5),
        "lifted_abelian_commutator_fro": float(f"{ab_comm:.3e}"),
        "sparse_cc_monotone_legal": bool(bath.monotone_legal),
        "scc_anchor_drift": float(scc_anc_drift),
        "scc_inter_query_drift": float(scc_iq_drift),
        "whitened_inter_query_drift": float(wh_iq_drift),
        "whitened_mdl_err": float(f"{mdl_err:.3e}"),
        "fiber_bundle_orth_split_err": float(f"{bundle.orth_split_err:.3e}"),
        "fiber_bundle_base_spec_norm": round(float(fb_op["base_spectral_norm"]), 6),
        "fiber_bundle_fiber_orth_err": float(f"{fb_op['fiber_orth_err']:.3e}"),
    }

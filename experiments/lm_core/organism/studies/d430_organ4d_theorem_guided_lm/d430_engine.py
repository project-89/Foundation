"""
Pure-Physics Organ 4D Wave-14 Theorem-Guided Full-Vocabulary (`V = 38,430`) Engine (`d430_engine.py`).

100% analytical NumPy/SciPy geometry — ZERO neural networks, ZERO autograd frameworks,
ZERO SGD, ZERO `scipy.optimize`, ZERO `A*`/`BFS`/`DFS`/`Dijkstra`/queues, ZERO `pickle`,
ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `python3 -O`).

Implements all 6 Wave-14/15 theorem-guided mathematical mechanisms cleanly on top of the
strictly read-only `platonic-manifolds/zero_nn/` primitives (`nematic_lohe.py`,
`causal_nematic.py`, `sparse_coherence_capital.py`, `procrustes_gauge.py`, `fiber_bundle_lm.py`):
  - TG1 (Wave 14-A Thm 1): Exact symmetric positive-definite Mahalanobis metric `W = G^{-1/2}`
    with two-subspace dominant-hub bath `G = kappa P_dom + (I - P_dom)` applied symmetrically to
    BOTH stored vocabulary/OOV vectors AND queries (`0.0` anchor drift, `0.0` inter-query drift,
    exact `O(d^2)` Sherman-Morrison MDL telescoping `< 1e-12`).
  - TG2 (Wave 14-A Thm 2): Strict single-stage Val-tuned flat `R_w(lam_val)` and Curvature-SNR-Gated
    `R_w(s)` splitting word `w` into `K` sectors iff empirical holonomy dispersion `Delta_emp(w) > tau(w)`.
  - TG3 (Wave 14-B Thm 3 + ContinuousCurve Thm 3): Typed Dual-Fiber (`V -> U`) `SO(d)` (`det = +1`)
    associative folding + block-orthogonal multi-slot `I_outer (+) Q_in` quarantine.
  - TG4 (Wave 14-B Thm 4 + ContinuousCurve Thm 4): Strictly unit-norm (`||z|| = 1`) `Base x SO(D_f)`
    compositional transport with honest sweep-count tracking + localized affine midpoint polarity
    involutions `affineReflect(m, P)` vs closed-form optimal origin-anchored Householder `R_q*`.
  - TG5 (ContinuousCurve Thm 5): Analytical Contrastive `J+ - alpha J-` (`alpha` inside Goldilocks
    `(c^2, 1/c^2)`) Typed Dual-Fiber relation operators for multi-hop `Z_math`.
  - TG6 (Wave 15 Thm 1): Exact 3-discount Chen-Goodman `MKN-3`/`MKN-4` + strictly causal decayed
    burstiness cache + continuous spherical EMA (`W_sem`) + typed local gauge (`F_loc`) hybrid
    with exact full-vocabulary probability normalization `|sum_v p(v) - 1.0| < 1e-9` on EVERY batch.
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

from d430_data import PLATONIC_ZERO_NN_DIR, _require  # noqa: E402


# ---------------------------------------------------------------------------
# Strictly Read-Only Isolated Loader for All 5 Audited `zero_nn` Modules
# ---------------------------------------------------------------------------
def _load_readonly_zero_nn_modules() -> tuple[Any, Any, Any, Any, Any]:
    pkg_name = "_pm_zero_nn"
    if pkg_name not in sys.modules:
        pkg = types.ModuleType(pkg_name)
        pkg.__path__ = [str(PLATONIC_ZERO_NN_DIR)]
        sys.modules[pkg_name] = pkg

    loaded: list[Any] = []
    for mod_short in (
        "nematic_lohe",
        "causal_nematic",
        "sparse_coherence_capital",
        "procrustes_gauge",
        "fiber_bundle_lm",
    ):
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
    return loaded[0], loaded[1], loaded[2], loaded[3], loaded[4]


_mod_nem, _mod_cnem, _mod_scc, _mod_pg, _mod_fblm = _load_readonly_zero_nn_modules()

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
row_l2_normalize = _mod_nem.row_l2_normalize

build_centered_semantic_atlas = _mod_fblm.build_centered_semantic_atlas
mkn_discounts_from_counts = _mod_fblm.mkn_discounts_from_counts


def fit_special_orthogonal(M: np.ndarray) -> np.ndarray:
    """Exact closed-form Special Orthogonal Procrustes projection onto `SO(d)` (`det(R) = +1`)."""
    Ma = np.asarray(M, dtype=np.float64)
    U, _, Vt = np.linalg.svd(Ma, full_matrices=False)
    R = U @ Vt
    if float(np.linalg.det(R)) < 0.0:
        U[:, -1] *= -1.0
        R = U @ Vt
    return R


def fit_procrustes_pairs(U: np.ndarray, V: np.ndarray, reg_lam: float = 1e-4, *, special: bool = False) -> np.ndarray:
    """Closed-form regularized Orthogonal/Special-Orthogonal Procrustes."""
    Ua = np.asarray(U, dtype=np.float64)
    Va = np.asarray(V, dtype=np.float64)
    d = int(Ua.shape[1])
    M = Ua.T @ Va + float(reg_lam) * np.eye(d, dtype=np.float64)
    return fit_special_orthogonal(M) if special else fit_procrustes_orthogonal(M)


# ---------------------------------------------------------------------------
# TG1: Wave 14-A Thm 1 Symmetric Mahalanobis `W = G^{-1/2}` Online OOV Inserter
# ---------------------------------------------------------------------------
def symmetric_spd_inv_sqrt(G: np.ndarray) -> tuple[np.ndarray, float, float]:
    """
    Compute exact symmetric positive-definite inverse square root `W = G^{-1/2}` (`W^T = W`, `W^2 = G^{-1}`)
    via eigendecomposition, returning `(W, cond_number, inv_sqrt_identity_err)`.
    """
    Gs = 0.5 * (np.asarray(G, dtype=np.float64) + np.asarray(G, dtype=np.float64).T)
    evals, evecs = np.linalg.eigh(Gs)
    _require(float(evals[0]) > 1e-12, f"Bath Gram matrix G is not strictly positive definite: min_ev={evals[0]}")
    inv_sqrt_ev = 1.0 / np.sqrt(evals)
    W = (evecs * inv_sqrt_ev[None, :]) @ evecs.T
    W = 0.5 * (W + W.T)
    cond = float(evals[-1] / evals[0])
    id_err = float(np.linalg.norm((W @ W) @ Gs - np.eye(Gs.shape[0], dtype=np.float64), ord="fro"))
    return W, cond, id_err


def build_two_subspace_bath_gram(C_freq: np.ndarray, r_dom: int, kappa: float) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact Wave 14-A Thm 1 two-subspace bath Gram matrix:
      `G = kappa * P_dom + 1.0 * (I - P_dom)`
    where `P_dom` is the exact rank-`r_dom` orthogonal projector onto the top-`r_dom`
    eigenvectors of the token-frequency bath covariance `C_freq`.
    """
    Cs = 0.5 * (np.asarray(C_freq, dtype=np.float64) + np.asarray(C_freq, dtype=np.float64).T)
    d = int(Cs.shape[0])
    r = int(r_dom)
    _require(1 <= r < d, f"Invalid dominant subspace rank r_dom={r} for d={d}")
    _require(float(kappa) >= 1.0, f"kappa must be >= 1.0, got {kappa}")
    _, evecs = np.linalg.eigh(Cs)
    dom = evecs[:, -r:]
    P_dom = dom @ dom.T
    eye_d = np.eye(d, dtype=np.float64)
    G = float(kappa) * P_dom + (eye_d - P_dom)
    return 0.5 * (G + G.T), P_dom


class SymmetricMahalanobisInserter:
    """
    Wave 14-A Thm 1 Sub-ms Zero-Drift Symmetric Mahalanobis (`W = G^{-1/2}`) Online OOV Inserter.

    Key guarantees verified mathematically and empirically:
      1. Frozen vocabulary anchors `U_out`, `W_in` (`38,430` rows) are strictly read-only (`0.0` anchor drift).
      2. Metric tensor `W_u = G_u^{-1/2}`, `W_w = G_w^{-1/2}` is strictly immutable (`0.0` inter-query drift)
         and applied SYMMETRICALLY to BOTH stored vectors (frozen anchors + inserted OOVs) AND queries,
         so `unitCos(W x, W y) = mahalCos(G, x, y)` achieves exact global maximum `1.0` at `x = alpha y`
         while suppressing dominant stopword/hub distractors at rate `O(1 / sqrt(kappa))`.
      3. Maintains exact `O(d^2)` Sherman-Morrison running precision `P_sm` verifying Matrix Determinant
         Lemma telescoping `|log det S_T - (log det S_0 + sum I_t)| < 1e-12`.
    """

    def __init__(
        self,
        bath: SparseDirectedCoherenceCapitalBath,
        uni_counts: np.ndarray,
        *,
        mode: str = "two_subspace",
        r_dom: int = 12,
        kappa: float = 3.0,
        lam_ridge: float = 0.80,
        asym_eps0: float = 0.005,
    ) -> None:
        self.U_out: np.ndarray = bath.U_out.astype(np.float64, copy=True)
        self.W_in: np.ndarray = bath.W_in.astype(np.float64, copy=True)
        self.U_out.setflags(write=False)
        self.W_in.setflags(write=False)
        self.V: int = int(self.U_out.shape[0])
        self.d: int = int(self.U_out.shape[1])

        p_tok = np.asarray(uni_counts, dtype=np.float64)
        p_tok = p_tok / max(float(np.sum(p_tok)), 1.0)
        self.C_freq_u: np.ndarray = (self.U_out.T * p_tok[None, :]) @ self.U_out
        self.C_freq_w: np.ndarray = (self.W_in.T * p_tok[None, :]) @ self.W_in
        eye_d = np.eye(self.d, dtype=np.float64)

        if mode == "two_subspace":
            self.G_u, _ = build_two_subspace_bath_gram(self.C_freq_w, r_dom=r_dom, kappa=kappa)
            self.G_w, _ = build_two_subspace_bath_gram(self.C_freq_u, r_dom=r_dom, kappa=kappa)
        elif mode == "ridge":
            self.G_u = self.C_freq_w + float(lam_ridge) * eye_d
            self.G_w = self.C_freq_u + float(lam_ridge) * eye_d
        else:
            raise ValueError(f"Unsupported bath mode: {mode}")

        self.W_u, self.cond_u, self.id_err_u = symmetric_spd_inv_sqrt(self.G_u)
        self.W_w, self.cond_w, self.id_err_w = symmetric_spd_inv_sqrt(self.G_w)
        self.W_u.setflags(write=False)
        self.W_w.setflags(write=False)

        # Precompute symmetric metric view of frozen 38,430 anchors (read-only view; anchors untouched!)
        self.U_bath_sym: np.ndarray = row_l2_normalize(self.U_out @ self.W_u)
        self.W_bath_sym: np.ndarray = row_l2_normalize(self.W_in @ self.W_w)
        self.U_bath_sym.setflags(write=False)
        self.W_bath_sym.setflags(write=False)

        # Broken d429 one-sided precision control P0 = (C_freq + eps0 I)^{-1}
        self.P_asym_u: np.ndarray = np.linalg.inv(self.C_freq_w + float(asym_eps0) * eye_d)
        self.P_asym_w: np.ndarray = np.linalg.inv(self.C_freq_u + float(asym_eps0) * eye_d)

        # Exact O(d^2) Sherman-Morrison running precision on S_0 = G_u
        self.S_exact: np.ndarray = self.G_u.copy()
        self.P_sm: np.ndarray = self.W_u @ self.W_u
        _, ld0 = np.linalg.slogdet(self.G_u)
        self.logdet_0: float = float(ld0)
        self.cum_surprise: float = 0.0
        self.inserted_count: int = 0

    def insert_single_sym(
        self,
        out_indices: np.ndarray,
        out_weights: np.ndarray,
        in_indices: np.ndarray,
        in_weights: np.ndarray,
        *,
        update_surprise: bool = True,
    ) -> dict[str, Any]:
        """Insert one OOV token in `O(nnz_row * d + d^2)` (< 0.1 ms) in exact `W = G^{-1/2}` space."""
        t0 = time.perf_counter()
        pu = (out_weights @ self.W_in[out_indices]) if len(out_indices) > 0 else np.zeros(self.d, dtype=np.float64)
        pw = (in_weights @ self.U_out[in_indices]) if len(in_indices) > 0 else np.zeros(self.d, dtype=np.float64)

        wu_pu = self.W_u @ pu
        ww_pw = self.W_w @ pw
        nu = float(np.linalg.norm(wu_pu))
        nw = float(np.linalg.norm(ww_pw))
        u_sym = (wu_pu / nu) if nu > 1e-12 else np.zeros(self.d, dtype=np.float64)
        w_sym = (ww_pw / nw) if nw > 1e-12 else np.zeros(self.d, dtype=np.float64)

        # Exact O(d^2) Sherman-Morrison geometric surprise update on raw unit pull
        pn = float(np.linalg.norm(pu))
        u_raw = (pu / pn) if pn > 1e-12 else np.zeros(self.d, dtype=np.float64)
        u_sm = self.P_sm @ u_raw
        q_t = float(max(0.0, float(np.dot(u_raw, u_sm))))
        I_t = float(math.log1p(q_t))
        if update_surprise and pn > 1e-12:
            self.P_sm = self.P_sm - np.outer(u_sm, u_sm) / (1.0 + q_t)
            self.P_sm = 0.5 * (self.P_sm + self.P_sm.T)
            self.S_exact = self.S_exact + np.outer(u_raw, u_raw)
            self.cum_surprise += I_t
            self.inserted_count += 1

        elapsed_ms = (time.perf_counter() - t0) * 1e3
        return {
            "u_sym": u_sym,
            "w_sym": w_sym,
            "pu_raw": pu,
            "pw_raw": pw,
            "surprise": I_t,
            "elapsed_ms": float(elapsed_ms),
        }

    def insert_single_asym_control(
        self,
        out_indices: np.ndarray,
        out_weights: np.ndarray,
        in_indices: np.ndarray,
        in_weights: np.ndarray,
    ) -> tuple[np.ndarray, np.ndarray]:
        """Broken `d429` one-sided `G^{-1}` precision whitening control."""
        pu = (out_weights @ self.W_in[out_indices]) if len(out_indices) > 0 else np.zeros(self.d, dtype=np.float64)
        pw = (in_weights @ self.U_out[in_indices]) if len(in_indices) > 0 else np.zeros(self.d, dtype=np.float64)
        hu = self.P_asym_u @ pu
        hw = self.P_asym_w @ pw
        nu = float(np.linalg.norm(hu))
        nw = float(np.linalg.norm(hw))
        return (
            (hu / nu) if nu > 1e-12 else np.zeros(self.d, dtype=np.float64),
            (hw / nw) if nw > 1e-12 else np.zeros(self.d, dtype=np.float64),
        )

    def mdl_telescoping_error(self) -> float:
        _, ld_now = np.linalg.slogdet(self.S_exact)
        return float(abs(float(ld_now) - (self.logdet_0 + self.cum_surprise)))


# ---------------------------------------------------------------------------
# TG2 & TG6: Exact 3-Discount Chen-Goodman Modified Kneser-Ney (`MKN-3` & `MKN-4`)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class ModifiedKNArchive:
    """
    Exact full-vocabulary 3-discount Chen-Goodman (1998/1999) Modified Interpolated
    Kneser-Ney 3-gram (`MKN-3`) and 4-gram (`MKN-4`) archive with true continuation
    counts on every lower-order backoff level (`sum_v P(v) == 1.0 +/- 1e-12` on every row).
    """

    vocab_size: int
    p_cont1: np.ndarray
    bi_cont_packed: dict[int, tuple[np.ndarray, np.ndarray, float]]
    tri_raw_packed: dict[tuple[int, int], tuple[np.ndarray, np.ndarray, float]]
    tri_cont_packed: dict[tuple[int, int], tuple[np.ndarray, np.ndarray, float]]
    quad_raw_packed: dict[tuple[int, int, int], tuple[np.ndarray, np.ndarray, float]]
    discounts: dict[str, dict[str, float]]
    n_bigram_types: int
    n_trigram_types: int
    n_quadgram_types: int


def _compute_mkn_3discounts(counts_iter: Any) -> tuple[float, float, float]:
    n1 = n2 = n3 = n4 = 0
    for c in counts_iter:
        if c == 1:
            n1 += 1
        elif c == 2:
            n2 += 1
        elif c == 3:
            n3 += 1
        elif c == 4:
            n4 += 1
    y = float(n1) / float(max(n1 + 2 * n2, 1))
    d1 = min(max(1.0 - 2.0 * y * (float(n2) / float(max(n1, 1))), 0.05), 0.99)
    d2 = min(max(2.0 - 3.0 * y * (float(n3) / float(max(n2, 1))), 0.05), 1.99)
    d3 = min(max(3.0 - 4.0 * y * (float(n4) / float(max(n3, 1))), 0.05), 2.99)
    return float(d1), float(d2), float(d3)


def _pack_mkn_level(
    ctx_map: dict[Any, Any],
    d1: float,
    d2: float,
    d3: float,
) -> dict[Any, tuple[np.ndarray, np.ndarray, float]]:
    packed: dict[Any, tuple[np.ndarray, np.ndarray, float]] = {}
    for ctx, items_obj in ctx_map.items():
        items = list(items_obj.items()) if isinstance(items_obj, dict) else items_obj
        idx = np.array([w for w, _ in items], dtype=np.int32)
        cnts = np.array([c for _, c in items], dtype=np.float64)
        denom = float(np.sum(cnts))
        m1 = cnts == 1.0
        m2 = cnts == 2.0
        m3 = cnts >= 3.0
        disc = np.where(m1, d1, np.where(m2, d2, d3))
        vals = np.maximum(cnts - disc, 0.0) / denom
        lam = (d1 * float(np.sum(m1)) + d2 * float(np.sum(m2)) + d3 * float(np.sum(m3))) / denom
        packed[ctx] = (idx, vals, float(lam))
    return packed


def build_modified_kn_archive(
    train_articles: list[np.ndarray],
    vocab_size: int,
) -> tuple[ModifiedKNArchive, np.ndarray, Counter[tuple[int, int]], set[tuple[int, int, int]]]:
    """Build exact train-only 3-discount Chen-Goodman `MKN-3` & `MKN-4` archive."""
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

    cont1 = np.zeros(V, dtype=np.float64)
    for (_, b) in bi_counts:
        cont1[b] += 1.0
    eps1 = 1e-4
    p_cont1 = (cont1 + eps1) / float(np.sum(cont1) + eps1 * float(V))

    bi_cont_map: dict[int, dict[int, int]] = defaultdict(lambda: defaultdict(int))
    for (_, w1, w0) in tri_counts:
        bi_cont_map[w1][w0] += 1
    bi_d = _compute_mkn_3discounts(c for dmap in bi_cont_map.values() for c in dmap.values())
    bi_cont_packed = _pack_mkn_level(bi_cont_map, *bi_d)

    tri_raw_map: dict[tuple[int, int], list[tuple[int, int]]] = defaultdict(list)
    for (w2, w1, w0), c in tri_counts.items():
        tri_raw_map[(w2, w1)].append((w0, c))
    tri_r_d = _compute_mkn_3discounts(tri_counts.values())
    tri_raw_packed = _pack_mkn_level(tri_raw_map, *tri_r_d)

    tri_cont_map: dict[tuple[int, int], dict[int, int]] = defaultdict(lambda: defaultdict(int))
    for (_, w2, w1, w0) in quad_counts:
        tri_cont_map[(w2, w1)][w0] += 1
    tri_c_d = _compute_mkn_3discounts(c for dmap in tri_cont_map.values() for c in dmap.values())
    tri_cont_packed = _pack_mkn_level(tri_cont_map, *tri_c_d)

    quad_raw_map: dict[tuple[int, int, int], list[tuple[int, int]]] = defaultdict(list)
    for (w3, w2, w1, w0), c in quad_counts.items():
        quad_raw_map[(w3, w2, w1)].append((w0, c))
    quad_r_d = _compute_mkn_3discounts(quad_counts.values())
    quad_raw_packed = _pack_mkn_level(quad_raw_map, *quad_r_d)

    archive = ModifiedKNArchive(
        vocab_size=V,
        p_cont1=p_cont1,
        bi_cont_packed=bi_cont_packed,
        tri_raw_packed=tri_raw_packed,
        tri_cont_packed=tri_cont_packed,
        quad_raw_packed=quad_raw_packed,
        discounts={
            "bi_cont": {"D1": round(bi_d[0], 5), "D2": round(bi_d[1], 5), "D3+": round(bi_d[2], 5)},
            "tri_raw": {"D1": round(tri_r_d[0], 5), "D2": round(tri_r_d[1], 5), "D3+": round(tri_r_d[2], 5)},
            "tri_cont": {"D1": round(tri_c_d[0], 5), "D2": round(tri_c_d[1], 5), "D3+": round(tri_c_d[2], 5)},
            "quad_raw": {"D1": round(quad_r_d[0], 5), "D2": round(quad_r_d[1], 5), "D3+": round(quad_r_d[2], 5)},
        },
        n_bigram_types=len(bi_counts),
        n_trigram_types=len(tri_counts),
        n_quadgram_types=len(quad_counts),
    )
    return archive, uni_counts, bi_counts, set(tri_counts.keys())


def fill_mkn3_mkn4_batch(
    archive: ModifiedKNArchive,
    w_p3: np.ndarray,
    w_p2: np.ndarray,
    w_p1: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, float]:
    """Exact full-vocab `(B, V)` 3-discount Chen-Goodman `MKN-3` & `MKN-4` probability rows."""
    B = int(len(w_p1))
    V = archive.vocab_size
    P2c = np.broadcast_to(archive.p_cont1, (B, V)).copy()
    bi_p = archive.bi_cont_packed
    for j in range(B):
        pk = bi_p.get(int(w_p1[j]))
        if pk is not None:
            idx, vals, lam = pk
            P2c[j] *= lam
            P2c[j, idx] += vals

    P3 = P2c.copy()
    P3c = P2c
    tri_r = archive.tri_raw_packed
    tri_c = archive.tri_cont_packed
    for j in range(B):
        a2 = int(w_p2[j])
        if a2 >= 0:
            ctx = (a2, int(w_p1[j]))
            pk3 = tri_r.get(ctx)
            if pk3 is not None:
                idx, vals, lam = pk3
                P3[j] *= lam
                P3[j, idx] += vals
            pk3c = tri_c.get(ctx)
            if pk3c is not None:
                idx, vals, lam = pk3c
                P3c[j] *= lam
                P3c[j, idx] += vals

    P4 = P3c
    quad_r = archive.quad_raw_packed
    for j in range(B):
        a3 = int(w_p3[j])
        if a3 >= 0:
            pk4 = quad_r.get((a3, int(w_p2[j]), int(w_p1[j])))
            if pk4 is not None:
                idx, vals, lam = pk4
                P4[j] *= lam
                P4[j, idx] += vals

    err3 = float(np.max(np.abs(np.sum(P3, axis=1) - 1.0)))
    err4 = float(np.max(np.abs(np.sum(P4, axis=1) - 1.0)))
    max_err = max(err3, err4)
    _require(max_err < 1e-9, f"MKN-3/MKN-4 probability normalization violated: {max_err:.3e}")
    return P3, P4, max_err


# ---------------------------------------------------------------------------
# TG2: Wave 14-A Thm 2 Spectral Orthants & Curvature-SNR-Gated Single-Stage R_w(s)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class SpectralOrthantPartition:
    n_bits: int
    n_sectors: int
    mu: np.ndarray
    axes: np.ndarray
    thresh: np.ndarray


def fit_spectral_orthant_partition(S_train: np.ndarray, n_bits: int = 2, stride: int = 8) -> SpectralOrthantPartition:
    X = np.asarray(S_train[:: max(int(stride), 1)], dtype=np.float64)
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


def build_causal_multiscale_and_cache_stream(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_sem: np.ndarray,
    sif_w: np.ndarray,
    *,
    rho_long: float = 0.88,
    gamma_prev1: float = 0.55,
    gamma_long: float = 0.45,
    lam_sem: float = 0.96,
    cache_decay: float = 0.995,
    collect_cache: bool = True,
) -> dict[str, Any]:
    """
    Strictly causal article-boundary-resetting stream builder for `TG2` and `TG6`:
      - `s_long[t]`: SIF-weighted causal topic state from `w_0 .. w_{t-1}`
      - `c_ctx[t]`: unit-normalized composite left-context `norm(gamma_prev1 * u_{t-1} + gamma_long * s_long[t])`
      - `b_w_sem[t]`: ContinuousCurve Thm 2 spherical EMA on centered `W_sem` (`w_0 .. w_t`)
      - `cache_rows[t]`: strictly causal decayed within-article unigram cache (`w_0 .. w_t`)
      - `in_window_repeat[t]`: exact bool whether target `w_{t+1}` has cache count `c_w > 0`!
    """
    d = int(U_out.shape[1])
    sl_l: list[np.ndarray] = []
    up_l: list[np.ndarray] = []
    uc_l: list[np.ndarray] = []
    bw_l: list[np.ndarray] = []
    wc_l: list[np.ndarray] = []
    wn_l: list[np.ndarray] = []
    p2_l: list[np.ndarray] = []
    p3_l: list[np.ndarray] = []
    cache_rows: list[tuple[np.ndarray, np.ndarray]] = []
    in_win_rep: list[bool] = []

    one_m_rho = 1.0 - float(rho_long)
    dec_c = float(cache_decay)
    l_sem = float(lam_sem)
    for art in articles:
        L = len(art)
        if L < 2:
            continue
        al = art.tolist()
        u_arr = U_out[art]
        ws_arr = W_sem[art]
        sw_arr = sif_w[art]
        sl_a = np.empty((L - 1, d), dtype=np.float64)
        up_a = np.zeros((L - 1, d), dtype=np.float64)
        bw_a = np.empty((L - 1, d), dtype=np.float64)
        s = np.zeros(d, dtype=np.float64)
        mw = np.zeros(d, dtype=np.float64)
        cnts: dict[int, float] = {}
        tot_w = 0.0

        for t in range(L - 1):
            sl_a[t] = s
            if t > 0:
                up_a[t] = u_arr[t - 1]
                cand = float(rho_long) * s + one_m_rho * float(sw_arr[t]) * u_arr[t]
                n = float(np.linalg.norm(cand))
                s = cand / n if n > 1e-12 else u_arr[t]
            else:
                s = u_arr[0].copy()

            mw = l_sem * mw + float(sw_arr[t]) * ws_arr[t]
            nmw = float(np.linalg.norm(mw))
            bw_a[t] = (mw / nmw) if nmw > 1e-12 else ws_arr[t]

            if collect_cache:
                if dec_c < 1.0 and cnts:
                    for k in cnts:
                        cnts[k] *= dec_c
                    tot_w *= dec_c
                wtok = al[t]
                cnts[wtok] = cnts.get(wtok, 0.0) + 1.0
                tot_w += 1.0
                in_win_rep.append(cnts.get(al[t + 1], 0.0) > 0.0)
                inv_t = 1.0 / tot_w
                idx = np.fromiter(cnts.keys(), dtype=np.int32, count=len(cnts))
                pr = np.fromiter((v * inv_t for v in cnts.values()), dtype=np.float64, count=len(cnts))
                cache_rows.append((idx, pr))

        sl_l.append(sl_a)
        up_l.append(up_a)
        uc_l.append(u_arr[:-1])
        bw_l.append(bw_a)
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
    b_w_sem = np.vstack(bw_l)
    c_ctx = row_l2_normalize(float(gamma_prev1) * u_prev + float(gamma_long) * s_long)
    return {
        "s_long": s_long,
        "u_prev": u_prev,
        "u_cur": u_cur,
        "b_w_sem": b_w_sem,
        "c_ctx": c_ctx,
        "w_cur": np.concatenate(wc_l),
        "w_nxt": np.concatenate(wn_l),
        "w_p2": np.concatenate(p2_l),
        "w_p3": np.concatenate(p3_l),
        "cache_rows": cache_rows if collect_cache else None,
        "in_window_repeat": np.asarray(in_win_rep, dtype=bool) if collect_cache else None,
    }


def fit_curvature_snr_gated_connections(
    c_ctx: np.ndarray,
    w_cur: np.ndarray,
    w_nxt: np.ndarray,
    sectors: np.ndarray,
    rand_sectors: np.ndarray,
    W_in: np.ndarray,
    *,
    k_ops: int = 512,
    n_sectors: int = 4,
    lam_glob: float = 25.0,
    lam_val: float = 2.0,
    c_snr_op: float = 0.75,
    min_count_stat: int = 40,
    min_count_curv: int = 60,
    d429_lam_stat: float = 35.0,
    d429_lam_curv: float = 55.0,
) -> dict[str, Any]:
    """
    Wave 14-A Thm 2 Strict Single-Stage Curvature-SNR-Gated `R_w(s)` + Fair Controls:
      1. `R_flat_val[w]`: single-stage val-tuned flat `R_w(lam_val)` shrinking to `R_glob`.
      2. `R_curv_snr[w, k]`: strict single-stage sector operators shrinking directly to `R_glob`
         (ZERO two-stage shrinkage illusion!), splitting word `w` into `K` sectors ONLY if
         `min_k n_k >= min_count_curv` AND `Delta_emp(w) > tau(w) = c_snr_op * (K-1) * d_op * D_eff * sigma^2 / N_w`,
         falling back identically to `R_flat_val[w]` otherwise!
      3. `R_rand_snr[w, k]`: identical gate & single-stage ridge on random noise sectors!
      4. `R_flat_dof[w]`: flat single-stage `R_w(lam_val)` expanding `K_op_dof` to match the exact
         total fitted operator cell count (`DOF`) of `R_curv_snr`!
      5. `R_ungated_2stage[w, k]`: `d429` two-stage reference control (`lam_stat=35, lam_curv=55`).
    """
    d = int(W_in.shape[1])
    N = int(len(w_cur))
    K_op = int(k_ops)
    K_sec = int(n_sectors)
    d_op = float((d * (d - 1)) // 2)

    M_glob = np.zeros((d, d), dtype=np.float64)
    for s0 in range(0, N, 250000):
        s1 = min(N, s0 + 250000)
        M_glob += c_ctx[s0:s1].T @ W_in[w_nxt[s0:s1]]
    R_glob = fit_procrustes_orthogonal(M_glob + float(lam_glob) * np.eye(d, dtype=np.float64))

    R_glob_sec_2s = np.empty((K_sec, d, d), dtype=np.float64)
    for k in range(K_sec):
        idx_k = np.nonzero(sectors == k)[0]
        Mk = np.zeros((d, d), dtype=np.float64)
        for s0 in range(0, len(idx_k), 250000):
            sl = idx_k[s0 : s0 + 250000]
            Mk += c_ctx[sl].T @ W_in[w_nxt[sl]]
        R_glob_sec_2s[k] = fit_procrustes_orthogonal(Mk + float(d429_lam_curv) * R_glob)

    # Sort occurrences of top words (up to K_max = K_op * K_sec for DOF-matched flat control!)
    K_max = min(int(K_op * K_sec), int(W_in.shape[0]) - 1)
    in_km = w_cur < K_max
    wk_m = w_cur[in_km]
    idx_m = np.nonzero(in_km)[0]
    ord_m = np.argsort(wk_m, kind="mergesort")
    wk_s = wk_m[ord_m]
    idx_s = idx_m[ord_m]
    bounds = np.searchsorted(wk_s, np.arange(K_max + 1))

    R_flat_val = np.broadcast_to(R_glob, (K_op + 1, d, d)).copy()
    R_curv_snr = np.broadcast_to(R_glob, (K_op + 1, K_sec, d, d)).copy()
    R_rand_snr = np.broadcast_to(R_glob, (K_op + 1, K_sec, d, d)).copy()
    R_ungated_2s = np.broadcast_to(R_glob_sec_2s[None, :, :, :], (K_op + 1, K_sec, d, d)).copy()

    n_flat_fit = 0
    n_real_eligible = 0
    n_real_pass = 0
    n_rand_eligible = 0
    n_rand_pass = 0
    n_2s_cells = 0
    pass_deltas: list[float] = []
    pass_taus: list[float] = []
    fail_deltas: list[float] = []
    fail_taus: list[float] = []

    for w in range(K_op):
        lo, hi = int(bounds[w]), int(bounds[w + 1])
        nw = hi - lo
        if nw < int(min_count_stat):
            continue
        sl = idx_s[lo:hi]
        Xw = c_ctx[sl]
        Yw = W_in[w_nxt[sl]]
        Rw_flat = fit_procrustes_orthogonal(Xw.T @ Yw + float(lam_val) * R_glob)
        R_flat_val[w] = Rw_flat
        R_curv_snr[w] = Rw_flat
        R_rand_snr[w] = Rw_flat
        n_flat_fit += 1

        # Compute Wave 14-A Thm 2 finite-sample threshold tau(w) = c_snr_op * (K-1) * d_op * D_eff * sigma^2 / N_w
        res_sq = float(np.mean(np.sum((Xw @ Rw_flat - Yw) ** 2, axis=1)))
        Cw = (Xw.T @ Xw) / float(nw)
        tr_c1 = float(np.trace(Cw))
        tr_c2 = float(np.sum(Cw * Cw))
        d_eff = (tr_c1 * tr_c1) / max(tr_c2, 1e-12)
        tau_w = float(c_snr_op) * float(K_sec - 1) * d_op * d_eff * res_sq / float(nw)

        # Real spectral sectors (STRICT SINGLE-STAGE shrinkage to R_glob!)
        sw = sectors[sl]
        cnts_k = [int(np.sum(sw == k)) for k in range(K_sec)]
        if min(cnts_k) >= int(min_count_curv):
            n_real_eligible += 1
            R_sec_tmp = np.empty((K_sec, d, d), dtype=np.float64)
            R_bar = np.zeros((d, d), dtype=np.float64)
            for k in range(K_sec):
                mk = sw == k
                R_sec_tmp[k] = fit_procrustes_orthogonal(Xw[mk].T @ Yw[mk] + float(lam_val) * R_glob)
                R_bar += (float(cnts_k[k]) / float(nw)) * R_sec_tmp[k]
            delta_w = sum(
                (float(cnts_k[k]) / float(nw)) * float(np.sum((R_sec_tmp[k] - R_bar) ** 2))
                for k in range(K_sec)
            )
            if delta_w > tau_w:
                R_curv_snr[w] = R_sec_tmp
                n_real_pass += 1
                pass_deltas.append(delta_w)
                pass_taus.append(tau_w)
            else:
                fail_deltas.append(delta_w)
                fail_taus.append(tau_w)

        # Random noise sectors with IDENTICAL gate and single-stage ridge!
        rsw = rand_sectors[sl]
        rcnts_k = [int(np.sum(rsw == k)) for k in range(K_sec)]
        if min(rcnts_k) >= int(min_count_curv):
            n_rand_eligible += 1
            R_rsec_tmp = np.empty((K_sec, d, d), dtype=np.float64)
            R_rbar = np.zeros((d, d), dtype=np.float64)
            for k in range(K_sec):
                mk = rsw == k
                R_rsec_tmp[k] = fit_procrustes_orthogonal(Xw[mk].T @ Yw[mk] + float(lam_val) * R_glob)
                R_rbar += (float(rcnts_k[k]) / float(nw)) * R_rsec_tmp[k]
            rdelta_w = sum(
                (float(rcnts_k[k]) / float(nw)) * float(np.sum((R_rsec_tmp[k] - R_rbar) ** 2))
                for k in range(K_sec)
            )
            if rdelta_w > tau_w:
                R_rand_snr[w] = R_rsec_tmp
                n_rand_pass += 1

        # d429 ungated two-stage reference control
        Rw_2s_stat = fit_procrustes_orthogonal(Xw.T @ Yw + float(d429_lam_stat) * R_glob)
        for k in range(K_sec):
            mk = sw == k
            if int(np.sum(mk)) >= int(min_count_curv):
                R_ungated_2s[w, k] = fit_procrustes_orthogonal(Xw[mk].T @ Yw[mk] + float(d429_lam_curv) * Rw_2s_stat)
                n_2s_cells += 1
            else:
                R_ungated_2s[w, k] = Rw_2s_stat

    # Exact DOF-matched single-stage flat control: total fitted operator cells == (n_flat_fit - n_real_pass) + K_sec * n_real_pass
    target_cells_snr = int(n_flat_fit + (K_sec - 1) * n_real_pass)
    k_op_dof = min(target_cells_snr, K_max)
    R_flat_dof = np.broadcast_to(R_glob, (k_op_dof + 1, d, d)).copy()
    R_flat_dof[:K_op] = R_flat_val[:K_op]
    n_dof_flat_fit = n_flat_fit
    for w in range(K_op, k_op_dof):
        lo, hi = int(bounds[w]), int(bounds[w + 1])
        if hi - lo >= int(min_count_stat):
            sl = idx_s[lo:hi]
            R_flat_dof[w] = fit_procrustes_orthogonal(c_ctx[sl].T @ W_in[w_nxt[sl]] + float(lam_val) * R_glob)
            n_dof_flat_fit += 1

    max_orth = max(
        max_orthogonality_error(R_flat_val),
        max_orthogonality_error(R_flat_dof),
        max(max_orthogonality_error(R_curv_snr[:, k]) for k in range(K_sec)),
        max(max_orthogonality_error(R_rand_snr[:, k]) for k in range(K_sec)),
        max(max_orthogonality_error(R_ungated_2s[:, k]) for k in range(K_sec)),
    )
    return {
        "R_glob": R_glob,
        "R_flat_val": R_flat_val,
        "R_flat_dof": R_flat_dof,
        "R_curv_snr": R_curv_snr,
        "R_rand_snr": R_rand_snr,
        "R_ungated_2s": R_ungated_2s,
        "k_op_dof": int(k_op_dof),
        "n_flat_fit": int(n_flat_fit),
        "n_dof_flat_fit": int(n_dof_flat_fit),
        "n_real_eligible": int(n_real_eligible),
        "n_real_pass": int(n_real_pass),
        "frac_real_pass_of_kop": round(float(n_real_pass) / float(max(K_op, 1)), 5),
        "n_rand_eligible": int(n_rand_eligible),
        "n_rand_pass": int(n_rand_pass),
        "n_curv_snr_total_cells": int(target_cells_snr),
        "n_2s_cells": int(n_2s_cells),
        "mean_delta_pass": round(float(np.mean(pass_deltas)), 5) if pass_deltas else 0.0,
        "mean_tau_pass": round(float(np.mean(pass_taus)), 5) if pass_taus else 0.0,
        "mean_delta_fail": round(float(np.mean(fail_deltas)), 5) if fail_deltas else 0.0,
        "mean_tau_fail": round(float(np.mean(fail_taus)), 5) if fail_taus else 0.0,
        "max_orth_err": float(max_orth),
    }


# ---------------------------------------------------------------------------
# TG3: Wave 14-B Thm 3 + ContinuousCurve Thm 3 Typed Dual-Fiber `SO(d)` Multi-Slot Folding
# ---------------------------------------------------------------------------
def detect_unsupervised_typed_spans(
    article: np.ndarray,
    U_out: np.ndarray,
    W_in: np.ndarray,
    S_cue: np.ndarray,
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
    Strictly causal unsupervised Coherence-Dip + SM-Surprise span detector operating in
    typed `SpeakingFiber` cue space `S_cue` (`V -> U`)!
    """
    L = len(article)
    if L < int(min_span) + 3:
        return []
    u_a = U_out[article]
    w_a = W_in[article]
    s_a = S_cue[article]
    coh = np.zeros(L, dtype=np.float64)
    coh[1:] = np.sum(u_a[:-1] * w_a[1:], axis=1)
    sal = np.log1p(np.maximum(0.0, np.sum((w_a @ P_sal) * w_a, axis=1)))
    sal_w = np.where(sal >= float(tau_sal), sal, 0.0)

    spans: list[tuple[int, int, np.ndarray, np.ndarray]] = []
    h = s_a[0].copy()
    open_i = -1
    h_pre = np.zeros_like(h)
    z_sum = np.zeros_like(h)

    for t in range(1, L - 1):
        st_v = s_a[t]
        if open_i < 0:
            if sal[t - 1] >= float(tau_sal) and coh[t] <= float(tau_dip):
                h_pre = row_l2_normalize(0.75 * s_a[t - 1] + 0.25 * h)
                open_i = t
                z_sum = float(sal_w[t]) * st_v
        else:
            slen = t - open_i + 1
            z_sum = z_sum + float(sal_w[t]) * st_v
            should_close = (slen >= int(min_span)) and (
                (coh[t] <= float(tau_close) and slen >= int(min_span) + 1)
                or (float(np.dot(h_pre, st_v)) >= float(bridge_thresh))
                or (slen >= int(max_span))
            )
            if should_close:
                zn = float(np.linalg.norm(z_sum))
                z_sup = (z_sum / zn) if zn > 1e-12 else row_l2_normalize(np.mean(s_a[open_i : t + 1], axis=0))
                spans.append((open_i, t, h_pre.copy(), z_sup))
                open_i = -1
        h = row_l2_normalize(0.35 * st_v + 0.65 * h)
    return spans


def fit_dual_fiber_so_rsuper_ops(
    train_spans: list[tuple[np.ndarray, np.ndarray, np.ndarray]],
    dim: int,
    n_classes: int = 8,
    n_sweeps: int = 2,
) -> dict[str, Any]:
    """
    Calibrate span-step operators `R_cls[0..K-1] in SO(d)` (`det = +1`) AND span-independent
    `R_const in SO(d)` strictly on unsupervised train spans in Dual Speaking Fiber (`V -> U`)!
    """
    d = int(dim)
    K = int(n_classes)
    eye_d = np.eye(d, dtype=np.float64)
    _require(len(train_spans) >= 100, f"Too few train spans for dual-fiber SO(d) fit: {len(train_spans)}")

    # Span-independent R_const in SO(d)
    M_c = np.zeros((d, d), dtype=np.float64)
    for hp, _, y in train_spans:
        M_c += np.outer(hp, y)
    R_const = fit_special_orthogonal(M_c + 400.0 * eye_d)

    R_cls = np.broadcast_to(eye_d, (K, d, d)).copy()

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
            for damp in (400.0, 1200.0, 4000.0):
                Rc_try = fit_special_orthogonal(Mk + float(damp) * eye_d)
                old = R_cls[k]
                R_cls[k] = Rc_try
                oc = _obj(R_cls)
                if oc >= cur_o - 1e-12:
                    cur_o = oc
                    break
                R_cls[k] = old

    min_det = float(min(np.linalg.det(R_cls[k]) for k in range(K)))
    min_det = min(min_det, float(np.linalg.det(R_const)))
    max_orth = max(max_orthogonality_error(R_cls), max_orthogonality_error(R_const))
    return {
        "R_cls": R_cls,
        "R_const": R_const,
        "obj_init": float(obj_init),
        "obj_final": float(cur_o),
        "min_det": float(min_det),
        "max_orth_err": float(max_orth),
        "max_dev_from_id_fro": float(max(np.linalg.norm(R_cls[k] - eye_d, ord="fro") for k in range(K))),
    }


# ---------------------------------------------------------------------------
# TG4: Wave 14-B Thm 4 Unit-Norm `Base x SO(D)` + ContinuousCurve Thm 4 Affine Midpoint Involution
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


def fit_fiber_procrustes_seq(
    sentences: list[tuple[list[int], list[int], np.ndarray]],
    Z_tok: np.ndarray,
    Y_cal: np.ndarray,
    n_ops: int,
    *,
    special: bool = True,
    block_preserve: bool = True,
    n_sweeps: int = 35,
    rng: np.random.Generator,
) -> dict[str, Any]:
    """
    Exact closed-form monotone Gauss-Seidel Orthogonal / Special-Orthogonal Procrustes solver
    maximizing calibration semantic-bundle alignment `<h_T @ P_Y, y>` where `P_Y` (rank `r_y`)
    is inferred strictly from `SVD(Y_cal)` (ZERO oracle `Q_role` leakage!).
    When `block_preserve=True`, restricts `R[k]` to the fiber-preserving subgroup
    `SO(r_y) (+) SO(D - r_y) <= SO(D)` (ContinuousCurve Thm 3 + Wave 14-B Thm 4), keeping unit-norm
    syntactic carrier tokens strictly isolated from semantic role slots with ZERO gradient steps!
    """
    D = int(Z_tok.shape[1])
    proj_fn = fit_special_orthogonal if special else fit_procrustes_orthogonal
    _, sv_y, Vt_y = np.linalg.svd(np.asarray(Y_cal, dtype=np.float64), full_matrices=True)
    r_y = int(np.sum(sv_y > 1e-8))
    Q_y = Vt_y  # (D, D): rows [:r_y] span Y_cal, rows [r_y:] span orthogonal carrier!
    P_y = Q_y[:r_y, :].T @ Q_y[:r_y, :]
    ns = float(len(sentences))

    R = np.empty((int(n_ops), D, D), dtype=np.float64)
    for k in range(int(n_ops)):
        if block_preserve and D > r_y:
            B = np.zeros((D, D), dtype=np.float64)
            B[:r_y, :r_y] = proj_fn(rng.standard_normal((r_y, r_y)))
            B[r_y:, r_y:] = proj_fn(rng.standard_normal((D - r_y, D - r_y)))
            R[k] = Q_y.T @ B @ Q_y
        else:
            R[k] = proj_fn(rng.standard_normal((D, D)))

    def _obj(Rc: np.ndarray) -> float:
        return sum(
            float(np.dot(transport_sequence_state(t, o, Z_tok, Rc) @ P_y, y))
            for t, o, y in sentences
        ) / ns

    cur = _obj(R)
    sweeps_executed = 0
    for _ in range(int(n_sweeps)):
        sweeps_executed += 1
        prev = cur
        for k in range(int(n_ops)):
            M = np.zeros((D, D), dtype=np.float64)
            hit = False
            for toks, ops, y in sentences:
                if k not in ops:
                    continue
                hit = True
                T = len(toks)
                ub = np.empty((T, D), dtype=np.float64)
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
            if block_preserve and D > r_y:
                R_loc = Q_y @ R[k] @ Q_y.T
                M_loc = Q_y @ M @ Q_y.T
                R1, M1 = R_loc[:r_y, :r_y], M_loc[:r_y, :r_y]
                for damp in (0.0, 2.0, 10.0, 40.0):
                    B = R_loc.copy()
                    B[:r_y, :r_y] = proj_fn(M1 + float(damp) * R1)
                    Rc = Q_y.T @ B @ Q_y
                    Ro = R[k]
                    R[k] = Rc
                    sc = _obj(R)
                    if sc >= cur - 1e-12:
                        cur = sc
                        break
                    R[k] = Ro
            else:
                for damp in (0.0, 2.0, 10.0, 40.0):
                    Rc = proj_fn(M + float(damp) * R[k])
                    Ro = R[k]
                    R[k] = Rc
                    sc = _obj(R)
                    if sc >= cur - 1e-12:
                        cur = sc
                        break
                    R[k] = Ro
        if abs(cur - prev) < 1e-7:
            break

    dof_op = (
        (r_y * (r_y - 1)) // 2 + ((D - r_y) * (D - r_y - 1)) // 2
        if (block_preserve and D > r_y)
        else (D * (D - 1)) // 2
    )
    min_det = float(min(np.linalg.det(R[k]) for k in range(int(n_ops))))
    return {
        "R_ops": R,
        "final_obj": float(cur),
        "sweeps_executed": int(sweeps_executed),
        "dof_per_op": int(dof_op),
        "min_det": float(min_det),
        "max_orth_err": max_orthogonality_error(R),
        "max_commutator": max_pairwise_commutator(R),
    }


def fit_dof_matched_commuting_torus_honest(
    sentences: list[tuple[list[int], list[int], np.ndarray]],
    Z_tok: np.ndarray,
    n_ops: int,
    *,
    n_sweeps: int = 35,
    readout_reg: float = 1e-2,
    rng: np.random.Generator,
) -> dict[str, Any]:
    """
    Genuinely fitted DOF-matched strictly commuting `SO(2)^{dof}` affine recurrence with
    strictly unit-norm token embeddings `||Z_tok[w]|| = 1` (Wave 14-B Thm 4 non-degenerate control)
    and HONEST recorded `sweeps_executed` (zero hardcoded booleans!).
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
    Z_l = Z_tok @ E_lift  # Exact isometric lift: ||Z_l[w]||_2 == ||Z_tok[w]||_2 == 1.0!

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
    sweeps_executed = 0
    for _sw in range(int(n_sweeps)):
        sweeps_executed += 1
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
                        a_acc += u0_buf[t] * b0 + u1_buf[t] * b1
                        b_acc += u0_buf[t] * b1 - u1_buf[t] * b0
                    c = cos_ops[op]
                    s = sin_ops[op]
                    nb0 = b0 * c + b1 * s
                    nb1 = -b0 * s + b1 * c
                    b0, b1 = nb0, nb1
            if not hit or float(np.linalg.norm(a_acc) + np.linalg.norm(b_acc)) < 1e-12:
                continue
            for damp in (2.0, 10.0, 50.0, 250.0, 1000.0):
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
        "sweeps_executed": int(sweeps_executed),
        "final_mse": float(cur_mse),
        "max_orth_err": max_orthogonality_error(A_ops),
        "max_commutator": max_pairwise_commutator(A_ops),
    }


def affine_midpoint_reflect(x: np.ndarray, m: np.ndarray, P_proj: np.ndarray) -> np.ndarray:
    """
    ContinuousCurve Thm 4 localized affine midpoint involution:
      `affineReflect(m, P)(x) = m + (I - 2 P) (x - m) = x - 2 P (x - m)`
    Exact global Euclidean isometry, exact involution `f(f(x)) = x`, fixes `m` and every
    orthogonal neutral perturbation `m + n` (`P n = 0`), and swaps `a <-> b` with zero error!
    """
    diff = x - m
    return x - 2.0 * (diff @ P_proj.T)


def optimal_origin_householder_axis(midpoints: np.ndarray, half_diffs: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact analytical global optimum for origin-anchored Householder reflection `R_q = I - 2 q q^T`:
      `sum_i ||R_q a_i - b_i||^2 - sum_i ||a_i - b_i||^2 = 4 q^T (sum_i m_i m_i^T - d_i d_i^T) q`
    Minimized analytically by the minimum-eigenvalue unit eigenvector `q*` of `H = M^T M - D^T D`!
    """
    M = np.asarray(midpoints, dtype=np.float64)
    Df = np.asarray(half_diffs, dtype=np.float64)
    H = (M.T @ M) - (Df.T @ Df)
    H = 0.5 * (H + H.T)
    _, evecs = np.linalg.eigh(H)
    q_opt = evecs[:, 0].copy()
    q_opt /= max(float(np.linalg.norm(q_opt)), 1e-15)
    R_q = np.eye(M.shape[1], dtype=np.float64) - 2.0 * np.outer(q_opt, q_opt)
    return q_opt, R_q


# ---------------------------------------------------------------------------
# TG5: Analytical Fiber-Bundle Split & Contrastive `J+ - alpha J-` Operator
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class FiberBundleSplit:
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


def fit_contrastive_fiber_bundle_operator(
    U: np.ndarray,
    V_pos: np.ndarray,
    V_neg: np.ndarray | None,
    bundle: FiberBundleSplit,
    *,
    alpha: float = 0.50,
    lam_base: float = 2.0,
    kappa_max: float = 0.95,
    lam_fiber: float = 2.0,
    gamma_fiber: float = 0.20,
) -> dict[str, Any]:
    """
    ContinuousCurve Thm 5 Analytical Contrastive `J+ - alpha J-` Typed Dual-Fiber Operator:
      `Y_con = V_pos - alpha * V_neg`, so `U^T Y_con = J+ - alpha J-`.
      - Contractive Base: `P_base = clip_spec((U^T U + lam_base I)^{-1} (U^T Y_con) Q_B, kappa_max)`
      - Isometric `SO(D_f)` Fiber: `R_fiber = SO_Procrustes((U Q_F)^T (Y_con Q_F) + lam_fiber I)`
    Reduces identically to `PositiveOnly (alpha = 0)` when `alpha == 0.0` or `V_neg is None`!
    """
    Ua = np.asarray(U, dtype=np.float64)
    Vp = np.asarray(V_pos, dtype=np.float64)
    if V_neg is not None and abs(float(alpha)) > 1e-15:
        Yc = Vp - float(alpha) * np.asarray(V_neg, dtype=np.float64)
    else:
        Yc = Vp
    D = bundle.dim_total
    Q_B = bundle.Q_B
    Q_F = bundle.Q_F

    P_raw = np.linalg.solve(Ua.T @ Ua + float(lam_base) * np.eye(D, dtype=np.float64), Ua.T @ (Yc @ Q_B))
    Up, sv, Vtp = np.linalg.svd(P_raw, full_matrices=False)
    sv_c = np.minimum(sv, float(kappa_max))
    P_con = (Up * sv_c[None, :]) @ Vtp
    base_spec_norm = float(sv_c[0]) if len(sv_c) > 0 else 0.0

    R_fiber = fit_procrustes_pairs(Ua @ Q_F, Yc @ Q_F, reg_lam=float(lam_fiber), special=True)
    fiber_orth_err = max_orthogonality_error(R_fiber)
    fiber_det = float(np.linalg.det(R_fiber))

    T_base_only = P_con @ Q_B.T
    T_fb = T_base_only + float(gamma_fiber) * (Q_F @ R_fiber @ Q_F.T)
    return {
        "T_fb": T_fb,
        "T_base_only": T_base_only,
        "P_base": P_con,
        "R_fiber": R_fiber,
        "base_spectral_norm": base_spec_norm,
        "fiber_orth_err": fiber_orth_err,
        "fiber_det": fiber_det,
    }


# ---------------------------------------------------------------------------
# Deterministic Seed-0 Organ 4D Algebraic Invariants Certificate
# ---------------------------------------------------------------------------
def verify_all_organ4d_invariants() -> dict[str, Any]:
    """Deterministic Seed-0 mathematical invariants certificate for all Wave 14-15 primitives."""
    rng = np.random.default_rng(np.random.SeedSequence([0, 430, 0]))
    D = 16
    R1 = fit_special_orthogonal(rng.standard_normal((D, D)))
    R2 = fit_special_orthogonal(rng.standard_normal((D, D)))
    so_orth_err = max_orthogonality_error(np.stack([R1, R2], axis=0))
    so_min_det = float(min(np.linalg.det(R1), np.linalg.det(R2)))
    nonab_comm = max_pairwise_commutator(np.stack([R1, R2], axis=0))

    # Wave 14-A Thm 1: Symmetric W = G^{-1/2} exact identity & exact mahalCos(G, x, x) == 1.0
    V_s = 64
    M_raw = rng.random((V_s, V_s))
    M_sp = sp.csr_matrix(np.where(M_raw > 0.85, M_raw, 0.0))
    _, bath = solve_sparse_directed_coherence_capital(M_sp, dim=32, p=0.5, steps=20, inner_steps=2, seed=7)
    U_before = bath.U_out.copy()
    W_before = bath.W_in.copy()
    uni_s = rng.integers(5, 500, size=V_s)
    ins_a = SymmetricMahalanobisInserter(bath, uni_s, mode="two_subspace", r_dom=4, kappa=3.0)
    ins_b = SymmetricMahalanobisInserter(bath, uni_s, mode="two_subspace", r_dom=4, kappa=3.0)
    M_out_q = sp.csr_matrix(np.where(rng.random((4, V_s)) > 0.85, 1.5, 0.0))
    M_in_q = sp.csr_matrix(np.where(rng.random((4, V_s)) > 0.85, 1.5, 0.0))
    r_a = [
        ins_a.insert_single_sym(
            M_out_q.indices[M_out_q.indptr[i] : M_out_q.indptr[i + 1]],
            M_out_q.data[M_out_q.indptr[i] : M_out_q.indptr[i + 1]],
            M_in_q.indices[M_in_q.indptr[i] : M_in_q.indptr[i + 1]],
            M_in_q.data[M_in_q.indptr[i] : M_in_q.indptr[i + 1]],
            update_surprise=True,
        )
        for i in range(4)
    ]
    r_b = ins_b.insert_single_sym(
        M_out_q.indices[M_out_q.indptr[3] : M_out_q.indptr[4]],
        M_out_q.data[M_out_q.indptr[3] : M_out_q.indptr[4]],
        M_in_q.indices[M_in_q.indptr[3] : M_in_q.indptr[4]],
        M_in_q.data[M_in_q.indptr[3] : M_in_q.indptr[4]],
        update_surprise=False,
    )
    anc_drift = float(max(np.max(np.abs(ins_a.U_out - U_before)), np.max(np.abs(ins_a.W_in - W_before))))
    iq_drift = float(max(np.max(np.abs(r_a[3]["u_sym"] - r_b["u_sym"])), np.max(np.abs(r_a[3]["w_sym"] - r_b["w_sym"]))))
    mdl_err = ins_a.mdl_telescoping_error()
    w_id_err = max(ins_a.id_err_u, ins_a.id_err_w)

    # ContinuousCurve Thm 4: Exact involution, isometry, swap & neutral preservation of affineReflect
    Q32 = fit_procrustes_orthogonal(rng.standard_normal((32, 32)))
    E_k = Q32[:8]
    P_fib = E_k.T @ E_k
    m0 = Q32[8] * 1.5
    n0 = Q32[9] * 0.7
    a0 = m0 + E_k[0]
    b0 = m0 - E_k[0]
    swap_err = float(max(np.linalg.norm(affine_midpoint_reflect(a0, m0, P_fib) - b0), np.linalg.norm(affine_midpoint_reflect(b0, m0, P_fib) - a0)))
    inv_err = float(np.linalg.norm(affine_midpoint_reflect(affine_midpoint_reflect(a0 + n0, m0, P_fib), m0, P_fib) - (a0 + n0)))
    neut_err = float(np.linalg.norm(affine_midpoint_reflect(m0 + n0, m0, P_fib) - (m0 + n0)))

    # ContinuousCurve Thm 5: Contrastive FiberBundle split + contractive base + SO(D_f) fiber
    U_syn = row_l2_normalize(rng.standard_normal((80, 32)))
    Vp_syn = row_l2_normalize(rng.standard_normal((80, 32)))
    Vn_syn = row_l2_normalize(rng.standard_normal((80, 32)))
    bundle = compute_spectral_fiber_bundle_split(Vp_syn, dim_base=20)
    fb_op = fit_contrastive_fiber_bundle_operator(U_syn, Vp_syn, Vn_syn, bundle, alpha=0.50)

    passed = bool(
        so_orth_err < 1e-12
        and abs(so_min_det - 1.0) < 1e-12
        and nonab_comm > 1.0
        and bath.monotone_legal
        and anc_drift == 0.0
        and iq_drift == 0.0
        and mdl_err < 1e-12
        and w_id_err < 1e-11
        and swap_err < 1e-12
        and inv_err < 1e-12
        and neut_err < 1e-12
        and bundle.orth_split_err < 1e-12
        and fb_op["base_spectral_norm"] <= 0.95 + 1e-12
        and fb_op["fiber_orth_err"] < 1e-12
        and abs(fb_op["fiber_det"] - 1.0) < 1e-12
    )
    _require(passed, "Organ 4D deterministic pillar invariants failed!")
    return {
        "passed": passed,
        "so_orth_err": float(f"{so_orth_err:.3e}"),
        "so_min_det": round(so_min_det, 12),
        "nonabelian_commutator_fro": round(nonab_comm, 5),
        "sparse_cc_monotone_legal": bool(bath.monotone_legal),
        "sym_mahal_w_identity_err": float(f"{w_id_err:.3e}"),
        "sym_mahal_anchor_drift": float(anc_drift),
        "sym_mahal_inter_query_drift": float(iq_drift),
        "sym_mahal_mdl_err": float(f"{mdl_err:.3e}"),
        "affine_reflect_swap_err": float(f"{swap_err:.3e}"),
        "affine_reflect_involution_err": float(f"{inv_err:.3e}"),
        "affine_reflect_neutral_err": float(f"{neut_err:.3e}"),
        "fiber_bundle_orth_split_err": float(f"{bundle.orth_split_err:.3e}"),
        "fiber_bundle_base_spec_norm": round(float(fb_op["base_spectral_norm"]), 6),
        "fiber_bundle_fiber_orth_err": float(f"{fb_op['fiber_orth_err']:.3e}"),
        "fiber_bundle_fiber_det": round(float(fb_op["fiber_det"]), 12),
    }

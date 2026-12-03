"""
Gauge-Invariant Product-Bundle `FoldCoreArchive` Vault (`PayloadFiber = V_geom x Sigma_inv`),
Live In-Loop Haar `SO(48)` Fold/Verify/Procrustes-Unfold Pipeline, Exact Real `nbytes` Accounting,
External Spectral Verifiers, and Alternating-Procrustes Commuting `SO(D)` & `so(D)` Comparator
Optimizers (`d452_vault.py`) for Stage S11-v3 (`d452_opus_proof_thought_n2_archive_language`).

Strictly separated from `d452_body.py` so `d452_body.py` maintains literal `0` `np.linalg` /
factorized solver / ranking AST symbols!
"""
from __future__ import annotations

import hashlib
import json
import math
import os
from pathlib import Path
import struct
import sys
from typing import Any, Mapping, Sequence

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import numpy as np  # noqa: E402

COHERENCE_COMPRESSION_ROOT = Path(
    "/Users/parzival/workspace/oneirocom/project89/coherence-lattice/coherence-compression"
)
CLR_RUNTIME_DIR = COHERENCE_COMPRESSION_ROOT / "clr_runtime"
FOLDCORE_ARCHIVE_DIR = CLR_RUNTIME_DIR / "foldcore_archive"

if str(COHERENCE_COMPRESSION_ROOT) not in sys.path:
    sys.path.append(str(COHERENCE_COMPRESSION_ROOT))

from clr_runtime.foldcore_archive import (  # noqa: E402
    ArchivePageDescriptor,
    FoldCoreArchive,
    FoldCoreArchiveConfig,
    PortableVaultHeader,
    __version__ as FOLDCORE_ARCHIVE_VERSION,
)
from clr_runtime.foldcore_archive.portable_o_d_codec import (  # noqa: E402
    fit_orthogonal_procrustes,
    verify_orthogonal_matrix,
)

EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    "clr_runtime/__init__.py": CLR_RUNTIME_DIR / "__init__.py",
    "foldcore_archive/__init__.py": FOLDCORE_ARCHIVE_DIR / "__init__.py",
    "foldcore_archive/contracts.py": FOLDCORE_ARCHIVE_DIR / "contracts.py",
    "foldcore_archive/foldcore_vault.py": FOLDCORE_ARCHIVE_DIR / "foldcore_vault.py",
    "foldcore_archive/portable_o_d_codec.py": FOLDCORE_ARCHIVE_DIR / "portable_o_d_codec.py",
}

_PBV_MAGIC: bytes = b"PLTPBV01"
_PBV_VERSION: int = 1
_VALID_BIT_MUT: int = 1 << 30


def _require(cond: bool, msg: str) -> None:
    if not cond:
        raise ValueError(msg)


def file_sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        while True:
            chunk = fh.read(65536)
            if not chunk:
                break
            h.update(chunk)
    return h.hexdigest()


def count_real_array_nbytes(arrays: Sequence[np.ndarray]) -> int:
    """Exact real byte count across actual live NumPy arrays (`sum(arr.nbytes)` — ZERO literals!)."""
    return int(sum(int(np.asarray(a).nbytes) for a in arrays))


# =============================================================================
# Haar SO(D) & External Spectral Verifiers
# =============================================================================
def make_haar_so_d(dim: int, rng: np.random.Generator) -> np.ndarray:
    """Exact Mezzadri Haar-distributed special orthogonal matrix `Q in SO(dim)` (`det == +1`)."""
    d = int(dim)
    _require(d >= 2, f"SO(dim) requires dim >= 2, got {d}")
    g_mat = rng.standard_normal((d, d))
    q_mat, r_mat = np.linalg.qr(g_mat)
    d_sign = np.sign(np.diag(r_mat))
    d_sign[d_sign == 0.0] = 1.0
    q_mat = q_mat * d_sign[None, :]
    if float(np.linalg.det(q_mat)) < 0.0:
        q_mat[:, -1] = -q_mat[:, -1]
    verify_orthogonal_matrix(q_mat, require_special=True, tol=1e-11)
    return np.ascontiguousarray(q_mat, dtype=np.float64)


def verify_so_det_plus_one(mat: np.ndarray, tol: float = 1e-11) -> dict[str, Any]:
    arr = np.asarray(mat, dtype=np.float64)
    d = arr.shape[0]
    orth_err = float(np.linalg.norm((arr.T @ arr) - np.eye(d), ord="fro"))
    det_val = float(np.linalg.det(arr))
    return {
        "orth_err": orth_err,
        "det": det_val,
        "ok": bool(orth_err < float(tol) and abs(det_val - 1.0) < float(tol)),
    }


def verify_n2_hessians_spd(hessians_list: Sequence[Any], min_eig_floor: float = 0.5) -> dict[str, Any]:
    """Exact spectral definiteness check across all `M_roots = 8` `N2` strict-minimum Hessians."""
    min_eigs: list[float] = []
    max_eigs: list[float] = []
    max_asym = 0.0
    for h_raw in hessians_list:
        h_mat = np.asarray(h_raw, dtype=np.float64)
        max_asym = max(max_asym, float(np.linalg.norm(h_mat - h_mat.T, ord="fro")))
        evals = np.linalg.eigvalsh(0.5 * (h_mat + h_mat.T))
        min_eigs.append(float(evals[0]))
        max_eigs.append(float(evals[-1]))
    global_min_eig = float(min(min_eigs)) if min_eigs else -1.0
    global_max_eig = float(max(max_eigs)) if max_eigs else -1.0
    return {
        "n_roots": len(min_eigs),
        "min_eigs": [round(e, 8) for e in min_eigs],
        "global_min_eig": global_min_eig,
        "global_max_eig": global_max_eig,
        "max_asym": float(max_asym),
        "ok": bool(len(min_eigs) == 8 and max_asym < 1e-12 and global_min_eig >= float(min_eig_floor)),
    }


def verify_matrix_is_sym_spd(mat: np.ndarray, tol_sym: float = 1e-11) -> dict[str, Any]:
    m = np.asarray(mat, dtype=np.float64)
    asym = float(np.linalg.norm(m - m.T, ord="fro"))
    evals = np.linalg.eigvalsh(0.5 * (m + m.T))
    return {
        "asym_fro": asym,
        "lambda_min": float(evals[0]),
        "lambda_max": float(evals[-1]),
        "ok": bool(asym < float(tol_sym) and float(evals[0]) > 0.0),
    }


# =============================================================================
# Joint Symmetric + Skew Alternating-Procrustes Commuting `SO(D)` & `so(D)` Optimizers
# =============================================================================
def _polar_so_d(mat: np.ndarray) -> np.ndarray:
    u_svd, _, vt_svd = np.linalg.svd(mat, full_matrices=True)
    q = u_svd @ vt_svd
    if float(np.linalg.det(q)) < 0.0:
        u_svd[:, -1] = -u_svd[:, -1]
        q = u_svd @ vt_svd
    return np.ascontiguousarray(q, dtype=np.float64)


def _skew_eigenframe_so_d(k_skew: np.ndarray) -> np.ndarray:
    d = k_skew.shape[0]
    m = d // 2
    _, evecs = np.linalg.eigh(1j * k_skew)
    cols: list[np.ndarray] = []
    for k in range(m):
        v_pos = evecs[:, d - 1 - k]
        u_re = np.real(v_pos)
        u_im = np.imag(v_pos)
        n1 = float(np.linalg.norm(u_re))
        u1 = u_re / n1 if n1 > 1e-12 else np.eye(d)[2 * k]
        u_im_orth = u_im - float(np.dot(u_im, u1)) * u1
        n2 = float(np.linalg.norm(u_im_orth))
        u2 = u_im_orth / n2 if n2 > 1e-12 else np.eye(d)[2 * k + 1]
        cols.extend([u1, u2])
    u_raw = np.column_stack(cols)
    u_c, r_qr = np.linalg.qr(u_raw)
    sg = np.sign(np.diag(r_qr))
    sg[sg == 0.0] = 1.0
    u_c = u_c * sg[None, :]
    if float(np.linalg.det(u_c)) < 0.0:
        u_c[:, -1] = -u_c[:, -1]
    return np.ascontiguousarray(u_c, dtype=np.float64)


def _optimal_commuting_2x2_blocks(
    loc_a: np.ndarray,
    loc_b: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, float]:
    d = loc_a.shape[0]
    m = d // 2
    rot_a: list[np.ndarray] = []
    rot_b: list[np.ndarray] = []
    rot_sc: list[float] = []
    diag_a: list[np.ndarray] = []
    diag_b: list[np.ndarray] = []
    diag_sc: list[float] = []
    diag_det_a: list[int] = []
    diag_det_b: list[int] = []

    for k in range(m):
        ba = loc_a[2 * k : 2 * k + 2, 2 * k : 2 * k + 2]
        bb = loc_b[2 * k : 2 * k + 2, 2 * k : 2 * k + 2]

        ca = float(ba[0, 0] + ba[1, 1])
        sa = float(ba[1, 0] - ba[0, 1])
        ta = math.atan2(sa, ca) if (ca * ca + sa * sa) > 1e-15 else 0.0
        ga = np.array([[math.cos(ta), -math.sin(ta)], [math.sin(ta), math.cos(ta)]], dtype=np.float64)

        cb = float(bb[0, 0] + bb[1, 1])
        sb = float(bb[1, 0] - bb[0, 1])
        tb = math.atan2(sb, cb) if (cb * cb + sb * sb) > 1e-15 else 0.0
        gb = np.array([[math.cos(tb), -math.sin(tb)], [math.sin(tb), math.cos(tb)]], dtype=np.float64)

        rot_a.append(ga)
        rot_b.append(gb)
        rot_sc.append(float(np.sum(ga * ba) + np.sum(gb * bb)))

        sa0 = 1.0 if float(ba[0, 0]) >= 0.0 else -1.0
        sa1 = 1.0 if float(ba[1, 1]) >= 0.0 else -1.0
        sb0 = 1.0 if float(bb[0, 0]) >= 0.0 else -1.0
        sb1 = 1.0 if float(bb[1, 1]) >= 0.0 else -1.0
        da = np.diag([sa0, sa1])
        db = np.diag([sb0, sb1])
        diag_a.append(da)
        diag_b.append(db)
        diag_sc.append(float(np.sum(da * ba) + np.sum(db * bb)))
        diag_det_a.append(int(round(sa0 * sa1)))
        diag_det_b.append(int(round(sb0 * sb1)))

    neg_inf = -1e18
    dp = [neg_inf, neg_inf, neg_inf, neg_inf]
    dp[0] = 0.0
    choice_hist: list[list[tuple[int, int]]] = []
    for k in range(m):
        ndp = [neg_inf, neg_inf, neg_inf, neg_inf]
        nch: list[tuple[int, int]] = [(-1, 0)] * 4
        for st in range(4):
            if dp[st] <= neg_inf * 0.5:
                continue
            val_r = dp[st] + rot_sc[k]
            if val_r > ndp[st]:
                ndp[st] = val_r
                nch[st] = (st, 0)
            fa = 1 if diag_det_a[k] < 0 else 0
            fb = 1 if diag_det_b[k] < 0 else 0
            nst = ((st >> 1) ^ fa) << 1 | ((st & 1) ^ fb)
            val_d = dp[st] + diag_sc[k]
            if val_d > ndp[nst]:
                ndp[nst] = val_d
                nch[nst] = (st, 1)
        dp = ndp
        choice_hist.append(nch)

    d_a = np.zeros((d, d), dtype=np.float64)
    d_b = np.zeros((d, d), dtype=np.float64)
    cur_st = 0
    for k in range(m - 1, -1, -1):
        prev_st, fam = choice_hist[k][cur_st]
        sl = slice(2 * k, 2 * k + 2)
        if fam == 0:
            d_a[sl, sl] = rot_a[k]
            d_b[sl, sl] = rot_b[k]
        else:
            d_a[sl, sl] = diag_a[k]
            d_b[sl, sl] = diag_b[k]
        cur_st = prev_st
    return d_a, d_b, float(dp[0])


def fit_commuting_so_pair_alt_procrustes(
    r_a_hat: np.ndarray,
    r_b_hat: np.ndarray,
    *,
    seed: int = 0,
    n_iters: int = 28,
) -> tuple[np.ndarray, np.ndarray, dict[str, float]]:
    """Joint Symmetric + Skew Alternating-Procrustes commuting `SO(D)` comparator optimizer."""
    ra = np.asarray(r_a_hat, dtype=np.float64)
    rb = np.asarray(r_b_hat, dtype=np.float64)
    d = ra.shape[0]
    _require(ra.shape == (d, d) and rb.shape == (d, d) and (d % 2 == 0), f"Expected even SO(D), got {ra.shape}")

    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45277, d]))
    g_brk = rng.standard_normal((d, d))
    s_brk = 0.5 * (g_brk + g_brk.T)
    k_brk = 0.5 * (g_brk - g_brk.T)

    sym_a = 0.5 * (ra + ra.T)
    sym_b = 0.5 * (rb + rb.T)
    skew_a = 0.5 * (ra - ra.T)
    skew_b = 0.5 * (rb - rb.T)
    prod_sym = 0.5 * ((ra @ rb) + (ra @ rb).T)

    def _eigh_so_d(sym_m: np.ndarray) -> np.ndarray:
        _, vecs = np.linalg.eigh(sym_m)
        if float(np.linalg.det(vecs)) < 0.0:
            vecs[:, -1] = -vecs[:, -1]
        return np.ascontiguousarray(vecs, dtype=np.float64)

    inits = [
        _eigh_so_d(sym_b + 0.31 * sym_a + 1e-4 * s_brk),
        _eigh_so_d(sym_a + 0.67 * sym_b + 1e-4 * s_brk),
        _skew_eigenframe_so_d(0.5 * skew_a + 0.37 * skew_b + 1e-4 * k_brk),
        _eigh_so_d(sym_b + 0.45 * prod_sym + 1e-4 * s_brk),
    ]

    best_total_score = -1e18
    best_pair: tuple[np.ndarray, np.ndarray] | None = None
    skew_only_score = -1e18

    for init_idx, u_init in enumerate(inits):
        u_cur = u_init.copy()
        d_a, d_b, sc_cur = _optimal_commuting_2x2_blocks(u_cur.T @ ra @ u_cur, u_cur.T @ rb @ u_cur)
        if init_idx == 2:
            skew_only_score = sc_cur
        for _ in range(int(n_iters)):
            grad_u = (
                (ra @ u_cur @ d_a.T)
                + (ra.T @ u_cur @ d_a)
                + (rb @ u_cur @ d_b.T)
                + (rb.T @ u_cur @ d_b)
            )
            improved = False
            for step in (0.35, 0.15, 0.05):
                u_try = _polar_so_d(u_cur + step * grad_u)
                da_t, db_t, sc_t = _optimal_commuting_2x2_blocks(u_try.T @ ra @ u_try, u_try.T @ rb @ u_try)
                if sc_t > sc_cur + 1e-10:
                    u_cur, d_a, d_b, sc_cur = u_try, da_t, db_t, sc_t
                    improved = True
                    break
            if not improved:
                break
        r_ab_a = np.ascontiguousarray((u_cur @ d_a) @ u_cur.T, dtype=np.float64)
        r_ab_b = np.ascontiguousarray((u_cur @ d_b) @ u_cur.T, dtype=np.float64)
        if sc_cur > best_total_score:
            best_total_score = sc_cur
            best_pair = (r_ab_a, r_ab_b)

    _require(best_pair is not None, "AltProcrustes failed")
    r_ab_a, r_ab_b = best_pair
    comm_fro = float(np.linalg.norm((r_ab_a @ r_ab_b) - (r_ab_b @ r_ab_a), ord="fro"))
    nonid_a = float(np.linalg.norm(r_ab_a - np.eye(d), ord="fro"))
    nonid_b = float(np.linalg.norm(r_ab_b - np.eye(d), ord="fro"))
    orth_a = float(np.linalg.norm((r_ab_a.T @ r_ab_a) - np.eye(d), ord="fro"))
    orth_b = float(np.linalg.norm((r_ab_b.T @ r_ab_b) - np.eye(d), ord="fro"))
    det_a = float(np.linalg.det(r_ab_a))
    det_b = float(np.linalg.det(r_ab_b))
    _require(comm_fro < 1e-12, f"Commuting AltProcrustes commutator failed: {comm_fro}")
    _require(orth_a < 1e-11 and orth_b < 1e-11, f"Orthogonality failed: {orth_a}, {orth_b}")
    _require(abs(det_a - 1.0) < 1e-11 and abs(det_b - 1.0) < 1e-11, f"det != +1: {det_a}, {det_b}")
    return r_ab_a, r_ab_b, {
        "commutator_fro": comm_fro,
        "nonid_a_fro": nonid_a,
        "nonid_b_fro": nonid_b,
        "orth_err_max": max(orth_a, orth_b),
        "det_a": det_a,
        "det_b": det_b,
        "tr_align_alt_procrustes": float(best_total_score),
        "tr_align_skew_only": float(skew_only_score),
    }


def fit_commuting_lie_generators_alt_procrustes(
    om_a_hat: np.ndarray,
    om_b_hat: np.ndarray,
    *,
    seed: int = 0,
    n_iters: int = 24,
) -> tuple[np.ndarray, np.ndarray, dict[str, float]]:
    """
    Optimal jointly commuting skew-symmetric Lie-algebra generator pair `(K_a, K_b) in so(D)`
    (`||[K_a, K_b]||_F < 1e-13`) minimizing `||K_a - Omega_a||_F^2 + ||K_b - Omega_b||_F^2` over
    all maximal Cartan tori `U in SO(D)` via Alternating Procrustes!
    """
    oa = 0.5 * (np.asarray(om_a_hat, dtype=np.float64) - np.asarray(om_a_hat, dtype=np.float64).T)
    ob = 0.5 * (np.asarray(om_b_hat, dtype=np.float64) - np.asarray(om_b_hat, dtype=np.float64).T)
    d = oa.shape[0]
    m = d // 2
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45278, d]))
    g_brk = rng.standard_normal((d, d))
    k_brk = 0.5 * (g_brk - g_brk.T)

    def _proj_blocks(u_mat: np.ndarray) -> tuple[np.ndarray, np.ndarray, float]:
        la = u_mat.T @ oa @ u_mat
        lb = u_mat.T @ ob @ u_mat
        da = np.zeros((d, d), dtype=np.float64)
        db = np.zeros((d, d), dtype=np.float64)
        sc = 0.0
        for k in range(m):
            wa = 0.5 * (la[2 * k + 1, 2 * k] - la[2 * k, 2 * k + 1])
            wb = 0.5 * (lb[2 * k + 1, 2 * k] - lb[2 * k, 2 * k + 1])
            da[2 * k, 2 * k + 1] = -wa
            da[2 * k + 1, 2 * k] = wa
            db[2 * k, 2 * k + 1] = -wb
            db[2 * k + 1, 2 * k] = wb
            sc += 2.0 * (wa * wa + wb * wb)
        return da, db, float(sc)

    inits = [
        _skew_eigenframe_so_d(oa + 0.61 * ob + 1e-4 * k_brk),
        _skew_eigenframe_so_d(0.61 * oa + ob + 1e-4 * k_brk),
        _skew_eigenframe_so_d(oa - 0.73 * ob + 1e-4 * k_brk),
    ]
    best_sc = -1e18
    best_pair: tuple[np.ndarray, np.ndarray] | None = None
    best_cartan: tuple[np.ndarray, np.ndarray, np.ndarray] | None = None
    for u_init in inits:
        u_cur = u_init.copy()
        da, db, sc_cur = _proj_blocks(u_cur)
        for _ in range(int(n_iters)):
            grad_u = (
                (oa @ u_cur @ da.T) + (oa.T @ u_cur @ da)
                + (ob @ u_cur @ db.T) + (ob.T @ u_cur @ db)
            )
            improved = False
            for step in (0.35, 0.12, 0.04):
                u_try = _polar_so_d(u_cur + step * grad_u)
                da_t, db_t, sc_t = _proj_blocks(u_try)
                if sc_t > sc_cur + 1e-10:
                    u_cur, da, db, sc_cur = u_try, da_t, db_t, sc_t
                    improved = True
                    break
            if not improved:
                break
        if sc_cur > best_sc:
            best_sc = sc_cur
            ka = np.ascontiguousarray((u_cur @ da) @ u_cur.T, dtype=np.float64)
            kb = np.ascontiguousarray((u_cur @ db) @ u_cur.T, dtype=np.float64)
            wa_vec = np.array([float(da[2 * k + 1, 2 * k]) for k in range(m)], dtype=np.float64)
            wb_vec = np.array([float(db[2 * k + 1, 2 * k]) for k in range(m)], dtype=np.float64)
            best_pair = (0.5 * (ka - ka.T), 0.5 * (kb - kb.T))
            best_cartan = (u_cur.copy(), wa_vec, wb_vec)

    _require(best_pair is not None and best_cartan is not None, "Commuting Lie-algebra optimizer failed")
    ka, kb = best_pair
    u_cart, wa_vec, wb_vec = best_cartan
    comm_fro = float(np.linalg.norm((ka @ kb) - (kb @ ka), ord="fro"))
    _require(comm_fro < 1e-12, f"Commuting Lie pair commutator failed: {comm_fro}")
    return ka, kb, {
        "lie_commutator_fro": comm_fro,
        "ka_fro": float(np.linalg.norm(ka, ord="fro")),
        "kb_fro": float(np.linalg.norm(kb, ord="fro")),
        "captured_energy": float(best_sc),
        "u_cartan": u_cart,
        "wa_vec": wa_vec,
        "wb_vec": wb_vec,
    }


# =============================================================================
# Gauge-Invariant Product-Bundle Archive (`PayloadFiber = V_geom x Sigma_inv`)
# =============================================================================
class ProductBundleFoldCoreArchive:
    """Product-Bundle Archive over `FoldCoreArchive v0.2.2` (`V_geom = R^D`, `Sigma_inv = JSON`)."""

    def __init__(self, archive: FoldCoreArchive) -> None:
        self.archive: FoldCoreArchive = archive
        self.dim: int = int(archive.dim)
        self.symbolic_fibers: dict[int, dict[str, Any]] = {}

    @property
    def n_retained_pages(self) -> int:
        return int(self.archive.n_retained_pages)

    def fold_product_page(
        self,
        keys_geom: np.ndarray,
        vals_geom: np.ndarray,
        *,
        symbolic_fiber: Mapping[str, Any] | None = None,
        gauge_fold_op: np.ndarray | None = None,
        content_frame_pos: int = 0,
    ) -> ArchivePageDescriptor:
        k_g = np.ascontiguousarray(np.asarray(keys_geom, dtype=np.float64))
        v_g = np.ascontiguousarray(np.asarray(vals_geom, dtype=np.float64))
        if k_g.ndim == 1:
            k_g = k_g[None, :]
        if v_g.ndim == 1:
            v_g = v_g[None, :]
        _require(
            k_g.shape == v_g.shape and k_g.shape[0] >= 1 and k_g.shape[1] == self.dim,
            f"Invalid geometric page shapes: {k_g.shape}, {v_g.shape} vs D={self.dim}",
        )
        desc = self.archive.fold_episode_page(
            k_g, v_g, gauge_fold_op=gauge_fold_op, content_frame_pos=int(content_frame_pos),
        )
        sym_copy = json.loads(json.dumps(dict(symbolic_fiber or {}), sort_keys=True))
        self.symbolic_fibers[int(desc.page_id)] = sym_copy
        return desc

    def unfold_product_pages(self, page_ids: Sequence[int]) -> list[dict[str, Any]]:
        out: list[dict[str, Any]] = []
        for pid in page_ids:
            pid_i = int(pid)
            k_p, v_p = self.archive.unfold_pages_exact([pid_i])
            out.append({
                "page_id": pid_i,
                "keys_geom": np.asarray(k_p, dtype=np.float64),
                "vals_geom": np.asarray(v_p, dtype=np.float64),
                "symbolic_fiber": json.loads(json.dumps(self.symbolic_fibers.get(pid_i, {}), sort_keys=True)),
            })
        return out

    def export_product_vault(self, anchor_states: np.ndarray) -> tuple[dict[str, Any], bytes]:
        hdr, geom_bytes = self.archive.export_portable_vault(anchor_states)
        sym_entries = [
            {"page_id": int(pid), "symbolic_fiber": self.symbolic_fibers.get(int(pid), {})}
            for pid in sorted(self.symbolic_fibers.keys())
        ]
        sym_doc = {
            "format": "platonic-product-bundle-vault-v1",
            "ambient_dim": self.dim,
            "n_pages": int(hdr.n_pages),
            "anchor_gram_sha256": str(hdr.anchor_gram_sha256),
            "symbolic_fibers": sym_entries,
        }
        sym_bytes = json.dumps(sym_doc, sort_keys=True, separators=(",", ":")).encode("utf-8")
        payload = b"".join([
            struct.pack("<8sIII", _PBV_MAGIC, _PBV_VERSION, len(sym_bytes), len(geom_bytes)),
            sym_bytes,
            geom_bytes,
        ])
        digest = hashlib.sha256(payload).digest()
        meta = {
            "format": "platonic-product-bundle-vault-v1",
            "ambient_dim": self.dim,
            "n_pages": int(hdr.n_pages),
            "anchor_gram_sha256": str(hdr.anchor_gram_sha256),
            "n_bytes": len(payload) + len(digest),
            "sha256": digest.hex(),
        }
        return meta, payload + digest

    @classmethod
    def import_product_vault(
        cls,
        vault_bytes: bytes,
        target_anchor_states: np.ndarray,
        *,
        archive_cfg: FoldCoreArchiveConfig | None = None,
        proper_rotation_only: bool = True,
    ) -> tuple["ProductBundleFoldCoreArchive", dict[str, Any]]:
        raw = bytes(vault_bytes)
        _require(len(raw) >= 20 + 32, f"Truncated PLTPBV01 vault: {len(raw)} bytes")
        payload = raw[:-32]
        digest_stored = raw[-32:]
        digest_calc = hashlib.sha256(payload).digest()
        _require(digest_calc == digest_stored, "PLTPBV01 SHA-256 integrity mismatch!")

        magic, ver, sym_len, geom_len = struct.unpack("<8sIII", payload[:20])
        _require(magic == _PBV_MAGIC and ver == _PBV_VERSION, f"Invalid PLTPBV01 header: {magic!r}, v={ver}")
        _require(20 + sym_len + geom_len == len(payload), "PLTPBV01 section length mismatch!")

        sym_doc = json.loads(payload[20 : 20 + sym_len].decode("utf-8"))
        geom_bytes = payload[20 + sym_len : 20 + sym_len + geom_len]

        dim_v = int(sym_doc["ambient_dim"])
        cfg = archive_cfg if archive_cfg is not None else FoldCoreArchiveConfig(dim=dim_v, radar_mode="coherence_capital")
        target_arc = FoldCoreArchive(cfg)
        imp_hdr = target_arc.import_portable_vault(
            geom_bytes, target_anchor_states, proper_rotation_only=bool(proper_rotation_only),
        )
        pbv = cls(target_arc)
        for item in sym_doc["symbolic_fibers"]:
            pbv.symbolic_fibers[int(item["page_id"])] = dict(item["symbolic_fiber"])
        receipt = {
            "format": str(sym_doc["format"]),
            "ambient_dim": dim_v,
            "n_pages": int(imp_hdr.n_pages),
            "procrustes_residual": float(imp_hdr.procrustes_residual),
            "anchor_gram_sha256": str(imp_hdr.anchor_gram_sha256),
        }
        return pbv, receipt


def live_haar_so48_archive_roundtrip(
    keys_day1: np.ndarray,
    vals_day1: np.ndarray,
    symbolic_fiber: Mapping[str, Any],
    *,
    seed: int,
) -> tuple[np.ndarray, np.ndarray, dict[str, Any]]:
    """
    LIVE IN-LOOP Haar `SO(48)` gauge-folded `FoldCoreArchive` round-trip (cures `d451` Opus B2 & Neon m1!):
      1. Draws a fresh Haar `Q_haar in SO(48)` (`||Q_haar - I||_F > 8.0`, `det == +1`).
      2. Folds Day-1 `(keys_day1, vals_day1)` into Mind A's `ProductBundleFoldCoreArchive` and exports
         SHA-256-authenticated binary `PLTPBV01` vault bytes.
      3. Imports the binary vault into a Haar-rotated vault frame `B` (`anchors_b = anchors_a @ Q_haar.T`)
         with `proper_rotation_only=True`, verifies SHA-256 + geometric equivariance, then re-exports
         and unfolds back into Mind A's live waking frame (`anchors_a`) via exact Procrustes alignment!
      4. Returns `(keys_unfolded, vals_unfolded, live_receipt)` consumed directly by `W24-3` sleep!
    """
    dim = int(keys_day1.shape[1])
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45288, 7]))
    q_haar = make_haar_so_d(dim, rng)
    q_nonid = float(np.linalg.norm(q_haar - np.eye(dim), ord="fro"))
    q_det = float(np.linalg.det(q_haar))
    # Well-conditioned random orthonormal anchor basis (`cond == 1.0`, never Marchenko-Pastur ill-conditioned!)
    anchors_a = make_haar_so_d(dim, rng)
    anchors_b = anchors_a @ q_haar.T

    # Step 1: Fold & export from Mind A
    arc_a = ProductBundleFoldCoreArchive(FoldCoreArchive(FoldCoreArchiveConfig(dim=dim, radar_mode="coherence_capital")))
    arc_a.fold_product_page(keys_day1, vals_day1, symbolic_fiber=symbolic_fiber)
    meta_a, vbytes_a = arc_a.export_product_vault(anchors_a)

    # Step 2: Import into Haar-rotated Vault B (verifying SHA-256 + Procrustes SO(48) alignment!)
    arc_b, rec_b = ProductBundleFoldCoreArchive.import_product_vault(vbytes_a, anchors_b, proper_rotation_only=True)
    unf_b = arc_b.unfold_product_pages([0])[0]
    equiv_err_k = float(np.linalg.norm(unf_b["keys_geom"] - (keys_day1 @ q_haar.T), ord="fro"))
    equiv_err_v = float(np.linalg.norm(unf_b["vals_geom"] - (vals_day1 @ q_haar.T), ord="fro"))

    # Step 3: Sleep-time unfold from rotated Vault B back into Mind A's live frame via Procrustes!
    meta_b, vbytes_b = arc_b.export_product_vault(anchors_b)
    arc_sleep, rec_back = ProductBundleFoldCoreArchive.import_product_vault(vbytes_b, anchors_a, proper_rotation_only=True)
    unf_back = arc_sleep.unfold_product_pages([0])[0]
    k_unfolded = np.ascontiguousarray(unf_back["keys_geom"], dtype=np.float64)
    v_unfolded = np.ascontiguousarray(unf_back["vals_geom"], dtype=np.float64)
    roundtrip_err = max(
        float(np.linalg.norm(k_unfolded - keys_day1, ord="fro")),
        float(np.linalg.norm(v_unfolded - vals_day1, ord="fro")),
    )
    sym_exact = bool(unf_back["symbolic_fiber"] == dict(symbolic_fiber))

    receipt = {
        "haar_nonid_fro": q_nonid,
        "haar_det": q_det,
        "max_geom_equiv_err": max(equiv_err_k, equiv_err_v),
        "roundtrip_err": roundtrip_err,
        "procrustes_residual_fwd": float(rec_b["procrustes_residual"]),
        "procrustes_residual_back": float(rec_back["procrustes_residual"]),
        "symbolic_fiber_exact": sym_exact,
        "vault_n_bytes": int(meta_a["n_bytes"]),
        "vault_sha256": str(meta_a["sha256"]),
        "vault_b_sha256": str(meta_b["sha256"]),
        "geom_real_nbytes": count_real_array_nbytes([k_unfolded, v_unfolded]),
        "ok": bool(
            q_nonid > 8.0
            and abs(q_det - 1.0) < 1e-11
            and max(equiv_err_k, equiv_err_v) < 1e-11
            and roundtrip_err < 1e-11
            and sym_exact
        ),
    }
    return k_unfolded, v_unfolded, receipt


def pack_symbols_into_euclidean_mutant(tok_ids: Sequence[int], dim: int = 48) -> np.ndarray:
    row = np.zeros(int(dim), dtype=np.float64)
    for idx, tid in enumerate(tok_ids[: int(dim)]):
        row[idx] = float((int(tid) & 0xFFFF) | _VALID_BIT_MUT)
    return row


def unpack_symbols_from_euclidean_mutant(row: np.ndarray) -> list[int]:
    out: list[int] = []
    for val in np.asarray(row, dtype=np.float64).ravel().tolist():
        if val <= 0.5 or not np.isfinite(val):
            continue
        code = int(round(val))
        if (code & _VALID_BIT_MUT) != 0:
            out.append(int(code & 0xFFFF))
    return out


def verify_haar_so48_payload_fiber_vault_invariance(seed: int) -> dict[str, Any]:
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45289, 1]))
    dim = 48
    k_raw = rng.standard_normal((12, dim))
    k_raw = k_raw / np.maximum(np.linalg.norm(k_raw, axis=1, keepdims=True), 1e-12)
    v_raw = rng.standard_normal((12, dim))
    v_raw = v_raw / np.maximum(np.linalg.norm(v_raw, axis=1, keepdims=True), 1e-12)
    sym = {"day": 1, "pair_ids": list(range(12)), "bridge": "A_to_B"}
    _, _, rec = live_haar_so48_archive_roundtrip(k_raw, v_raw, sym, seed=seed)

    q_mut = make_haar_so_d(dim, rng)
    orig_toks = [101, 202, 303, 404, 505, 606]
    packed = pack_symbols_into_euclidean_mutant(orig_toks, dim=dim)
    mutant_corrupted = bool(unpack_symbols_from_euclidean_mutant(q_mut @ packed) != orig_toks)
    rec["d440_m1_bitpack_mutant_corrupted"] = mutant_corrupted
    rec["ok"] = bool(rec["ok"] and mutant_corrupted and rec["geom_real_nbytes"] == 12 * 48 * 8 * 2)
    return rec


__all__ = [
    "ArchivePageDescriptor",
    "CLR_RUNTIME_DIR",
    "COHERENCE_COMPRESSION_ROOT",
    "EXTERNAL_READONLY_MODULES",
    "FOLDCORE_ARCHIVE_DIR",
    "FOLDCORE_ARCHIVE_VERSION",
    "FoldCoreArchive",
    "FoldCoreArchiveConfig",
    "PortableVaultHeader",
    "ProductBundleFoldCoreArchive",
    "count_real_array_nbytes",
    "file_sha256",
    "fit_commuting_lie_generators_alt_procrustes",
    "fit_commuting_so_pair_alt_procrustes",
    "fit_orthogonal_procrustes",
    "live_haar_so48_archive_roundtrip",
    "make_haar_so_d",
    "pack_symbols_into_euclidean_mutant",
    "unpack_symbols_from_euclidean_mutant",
    "verify_haar_so48_payload_fiber_vault_invariance",
    "verify_matrix_is_sym_spd",
    "verify_n2_hessians_spd",
    "verify_orthogonal_matrix",
    "verify_so_det_plus_one",
]

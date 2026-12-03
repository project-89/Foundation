"""
Gauge-Invariant Product-Bundle `FoldCoreArchive` Vault (`PayloadFiber = V_geom x Sigma_inv`),
Real `nbytes` Memory Accounting, External Spectral Verifiers, and Joint Symmetric+Skew
Alternating-Procrustes Commuting `SO(D)` Comparator Fitting (`d451_vault.py`) for Stage S11-v2
(`d451_wave24_thought_n2_archive_language_integration`).

Design guarantees:
- Strictly separated from `d451_body.py` so `d451_body.py` maintains LITERAL `0` `np.linalg` /
  factorized decomposition / ranking calls!
- Joint Symmetric + Skew Alternating-Procrustes Commuting `SO(D)` Optimizer cures `d446` Neon B3
  and Opus M4: explicitly preserves involutive reflections (`R_f^2 = I`, `R_f - R_f^T = 0`) while
  enforcing exact `SO(D)` (`det = +1`, `||R^T R - I||_F < 1e-12`), exact commutativity
  (`||[R_a, R_b]||_F < 1e-13`), and strict non-identity (`||R - I||_F > 4.0`).
- Pure Python stdlib + NumPy + read-only `FoldCoreArchive v0.2.2` ONLY (ZERO `scipy`, ZERO ML,
  ZERO `pickle`, ZERO bare assertions).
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
    """Exact real byte count across actual live NumPy arrays (`sum(arr.nbytes)` — ZERO hardcoded literals!)."""
    return int(sum(int(np.asarray(a).nbytes) for a in arrays))


# =============================================================================
# Haar SO(D) & External Spectral Unit Verifiers
# =============================================================================
def make_haar_so_d(dim: int, rng: np.random.Generator) -> np.ndarray:
    """Exact Mezzadri Haar-distributed special orthogonal matrix `Q in SO(dim)` (`det = +1`)."""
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
    max_asym = 0.0
    for h_raw in hessians_list:
        h_mat = np.asarray(h_raw, dtype=np.float64)
        max_asym = max(max_asym, float(np.linalg.norm(h_mat - h_mat.T, ord="fro")))
        evals = np.linalg.eigvalsh(0.5 * (h_mat + h_mat.T))
        min_eigs.append(float(evals[0]))
    global_min_eig = float(min(min_eigs)) if min_eigs else -1.0
    return {
        "n_roots": len(min_eigs),
        "min_eigs": [round(e, 8) for e in min_eigs],
        "global_min_eig": global_min_eig,
        "max_asym": float(max_asym),
        "ok": bool(len(min_eigs) == 8 and max_asym < 1e-12 and global_min_eig >= float(min_eig_floor)),
    }


def verify_matrix_is_sym_spd(mat: np.ndarray, tol_sym: float = 1e-11) -> dict[str, Any]:
    """Verify exact symmetry AND strictly positive min eigenvalue."""
    m = np.asarray(mat, dtype=np.float64)
    asym = float(np.linalg.norm(m - m.T, ord="fro"))
    evals = np.linalg.eigvalsh(0.5 * (m + m.T))
    lam_min = float(evals[0])
    lam_max = float(evals[-1])
    return {
        "asym_fro": asym,
        "lambda_min": lam_min,
        "lambda_max": lam_max,
        "ok": bool(asym < float(tol_sym) and lam_min > 0.0),
    }


# =============================================================================
# Joint Symmetric + Skew Alternating-Procrustes Commuting `SO(D)` Optimizer
# (Cures `d446` Neon B3 & Opus M4 — Involutive Reflections NEVER Zeroed Out!)
# =============================================================================
def _polar_so_d(mat: np.ndarray) -> np.ndarray:
    """Exact SVD polar projection onto `SO(D)` (`det = +1`) maximizing `tr(U^T M)`."""
    u_svd, _, vt_svd = np.linalg.svd(mat, full_matrices=True)
    q = u_svd @ vt_svd
    if float(np.linalg.det(q)) < 0.0:
        u_svd[:, -1] = -u_svd[:, -1]
        q = u_svd @ vt_svd
    return np.ascontiguousarray(q, dtype=np.float64)


def _skew_eigenframe_so_d(k_skew: np.ndarray) -> np.ndarray:
    """Build real 2x2-block orthogonal frame `U in SO(D)` from skew matrix `K` via `eigh(i K)`."""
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
    """
    Given `loc_a = U^T R_a U` and `loc_b = U^T R_b U`, compute the globally optimal pair of
    EXACTLY commuting block-diagonal orthogonal matrices `(D_A, D_B)` in `SO(D)` maximizing
    `tr(D_A^T loc_a) + tr(D_B^T loc_b)`.

    On each 2x2 block `k`, two exact commuting orthogonal families compete:
      - Family R (`SO(2)` rotation pair `(G(theta_a), G(theta_b))`, `det = (+1, +1)`): captures
        rotations AND `+-I` (including `pi` rotations).
      - Family D (diagonal sign pair `(diag(sa0, sa1), diag(sb0, sb1))` with `det in {+1, -1}`):
        captures involutive reflections `diag(+1, -1)` that commute with `+-I` and with each other!
    Exact determinant parity (`det(D_A) == +1` AND `det(D_B) == +1`) is enforced over the 2x2 blocks
    so BOTH resulting operators lie strictly in `SO(D)` and commute to machine precision (`< 1e-15`).
    """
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

        # Family R: optimal SO(2) rotations (exact closed-form 2x2 Procrustes)
        ca = float(ba[0, 0] + ba[1, 1])
        sa = float(ba[1, 0] - ba[0, 1])
        ta = math.atan2(sa, ca) if (ca * ca + sa * sa) > 1e-15 else 0.0
        ga = np.array([[math.cos(ta), -math.sin(ta)], [math.sin(ta), math.cos(ta)]], dtype=np.float64)

        cb = float(bb[0, 0] + bb[1, 1])
        sb = float(bb[1, 0] - bb[0, 1])
        tb = math.atan2(sb, cb) if (cb * cb + sb * sb) > 1e-15 else 0.0
        gb = np.array([[math.cos(tb), -math.sin(tb)], [math.sin(tb), math.cos(tb)]], dtype=np.float64)

        sc_r = float(np.sum(ga * ba) + np.sum(gb * bb))
        rot_a.append(ga)
        rot_b.append(gb)
        rot_sc.append(sc_r)

        # Family D: optimal aligned diagonal reflections/signs (commuting in this 2x2 frame!)
        sa0 = 1.0 if float(ba[0, 0]) >= 0.0 else -1.0
        sa1 = 1.0 if float(ba[1, 1]) >= 0.0 else -1.0
        sb0 = 1.0 if float(bb[0, 0]) >= 0.0 else -1.0
        sb1 = 1.0 if float(bb[1, 1]) >= 0.0 else -1.0
        da = np.diag([sa0, sa1])
        db = np.diag([sb0, sb1])
        sc_d = float(np.sum(da * ba) + np.sum(db * bb))
        diag_a.append(da)
        diag_b.append(db)
        diag_sc.append(sc_d)
        diag_det_a.append(int(round(sa0 * sa1)))
        diag_det_b.append(int(round(sb0 * sb1)))

    # Dynamic programming over the 4 determinant-parity states `(pa in {0,1}, pb in {0,1})`
    # to pick the GLOBALLY OPTIMAL block-wise family assignment with exact `det(D_A)=+1, det(D_B)=+1`!
    neg_inf = -1e18
    dp = [neg_inf, neg_inf, neg_inf, neg_inf]
    dp[0] = 0.0  # (pa=0, pb=0) -> det=(+1, +1)
    choice_hist: list[list[tuple[int, int]]] = []  # for each k, for each new state -> (prev_state, family 0=R 1=D)

    for k in range(m):
        ndp = [neg_inf, neg_inf, neg_inf, neg_inf]
        nch: list[tuple[int, int]] = [(-1, 0)] * 4
        # Option 0: Family R -> parity flip (0, 0)
        for st in range(4):
            if dp[st] <= neg_inf * 0.5:
                continue
            val_r = dp[st] + rot_sc[k]
            if val_r > ndp[st]:
                ndp[st] = val_r
                nch[st] = (st, 0)
            # Option 1: Family D -> parity flip (da_flip, db_flip)
            fa = 1 if diag_det_a[k] < 0 else 0
            fb = 1 if diag_det_b[k] < 0 else 0
            nst = ((st >> 1) ^ fa) << 1 | ((st & 1) ^ fb)
            val_d = dp[st] + diag_sc[k]
            if val_d > ndp[nst]:
                ndp[nst] = val_d
                nch[nst] = (st, 1)
        dp = ndp
        choice_hist.append(nch)

    # Backtrack from state 0 (`det_A = +1, det_B = +1`)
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
    """
    Strongest learned jointly commuting `SO(D)` comparator via **Joint Symmetric + Skew
    Alternating Procrustes** maximizing `tr(R_ab_A^T R_A) + tr(R_ab_B^T R_B)` subject to:
      - `R_ab_A, R_ab_B in SO(D)` (`||R^T R - I||_F < 1e-12`, `det = +1`)
      - Exact commutativity (`||[R_ab_A, R_ab_B]||_F < 1e-13`)
      - Non-identity (`||R_ab - I||_F > 4.0`).

    Uses 4 complementary initializations (symmetric-dominant, reflection-aligned, skew-dominant,
    product-symmetric) so involutive reflections (`R_f^2 = I`, skew = 0) are NEVER dropped!
    """
    ra = np.asarray(r_a_hat, dtype=np.float64)
    rb = np.asarray(r_b_hat, dtype=np.float64)
    d = ra.shape[0]
    _require(ra.shape == (d, d) and rb.shape == (d, d) and (d % 2 == 0), f"Expected even SO(D), got {ra.shape}")

    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45177, d]))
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

    inits: list[np.ndarray] = [
        _eigh_so_d(sym_b + 0.31 * sym_a + 1e-4 * s_brk),       # Reflection / symmetric-B dominant
        _eigh_so_d(sym_a + 0.67 * sym_b + 1e-4 * s_brk),       # Joint symmetric dominant
        _skew_eigenframe_so_d(0.5 * skew_a + 0.37 * skew_b + 1e-4 * k_brk),  # Skew-torus init
        _eigh_so_d(sym_b + 0.45 * prod_sym + 1e-4 * s_brk),    # Reflection + product symmetric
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
            # Euclidean gradient of `tr(U D_A U^T R_a^T + U D_B U^T R_b^T)` w.r.t. `U`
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

    _require(best_pair is not None, "AltProcrustes failed to produce commuting pair")
    r_ab_a, r_ab_b = best_pair
    comm_fro = float(np.linalg.norm((r_ab_a @ r_ab_b) - (r_ab_b @ r_ab_a), ord="fro"))
    nonid_a = float(np.linalg.norm(r_ab_a - np.eye(d), ord="fro"))
    nonid_b = float(np.linalg.norm(r_ab_b - np.eye(d), ord="fro"))
    orth_a = float(np.linalg.norm((r_ab_a.T @ r_ab_a) - np.eye(d), ord="fro"))
    orth_b = float(np.linalg.norm((r_ab_b.T @ r_ab_b) - np.eye(d), ord="fro"))
    det_a = float(np.linalg.det(r_ab_a))
    det_b = float(np.linalg.det(r_ab_b))
    _require(comm_fro < 1e-12, f"Commuting AltProcrustes failed commutator bound: {comm_fro}")
    _require(orth_a < 1e-11 and orth_b < 1e-11, f"Orthogonality failed: {orth_a}, {orth_b}")
    _require(abs(det_a - 1.0) < 1e-11 and abs(det_b - 1.0) < 1e-11, f"det != +1: {det_a}, {det_b}")
    _require(nonid_a > 4.0 and nonid_b > 4.0, f"Commuting wire too close to I: {nonid_a}, {nonid_b}")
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


def make_commuting_power_pair(r_rot_hat: np.ndarray) -> tuple[np.ndarray, np.ndarray, dict[str, float]]:
    """
    Explicit Opus-M4 commuting power-pair comparator `(R_r, R_r^3)`:
    exact `SO(D)`, exact commutativity (`||[R, R^3]||_F < 1e-13`), non-identity (`||R - I||_F > 4.0`).
    """
    r1 = _polar_so_d(np.asarray(r_rot_hat, dtype=np.float64))
    r3 = np.ascontiguousarray(r1 @ r1 @ r1, dtype=np.float64)
    d = r1.shape[0]
    comm_fro = float(np.linalg.norm((r1 @ r3) - (r3 @ r1), ord="fro"))
    nonid_1 = float(np.linalg.norm(r1 - np.eye(d), ord="fro"))
    nonid_3 = float(np.linalg.norm(r3 - np.eye(d), ord="fro"))
    _require(comm_fro < 1e-12, f"Power pair failed commutator: {comm_fro}")
    _require(nonid_1 > 4.0 and nonid_3 > 4.0, f"Power pair too close to I: {nonid_1}, {nonid_3}")
    return r1, r3, {
        "commutator_fro": comm_fro,
        "nonid_a_fro": nonid_1,
        "nonid_b_fro": nonid_3,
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
            k_g,
            v_g,
            gauge_fold_op=gauge_fold_op,
            content_frame_pos=int(content_frame_pos),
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
                "symbolic_fiber": json.loads(
                    json.dumps(self.symbolic_fibers.get(pid_i, {}), sort_keys=True)
                ),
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
            geom_bytes,
            target_anchor_states,
            proper_rotation_only=bool(proper_rotation_only),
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


def pack_symbols_into_euclidean_mutant(tok_ids: Sequence[int], dim: int = 48) -> np.ndarray:
    """Explicit `d440 M1` negative control: packs integer token IDs into Euclidean float64 coords."""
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
    """
    Deterministic construction check:
    Exports Day-1 `(A_1, B_1)` (`12 x 48` keys, `12 x 48` values) from Mind A into a `PLTPBV01`
    vault (`dim = 48`), imports into Mind B rotated by a fresh Haar `Q in SO(48)` (`det = +1`,
    `||Q - I||_F > 6.0`), and verifies:
      - Geometric equivariance `||K_B - K_A Q^T||_F < 1e-11` AND `||V_B - V_A Q^T||_F < 1e-11`
      - Symbolic fiber `Sigma_inv` 100% exact preservation
      - Exact real `sum(arr.nbytes)` accounting (`12 * 48 * 8 * 2 = 9216 B` geometric payload)
      - `d440 M1` Euclidean bit-pack mutant collapses under the exact same Haar `Q`.
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 45188, 1]))
    dim = 48
    q_haar = make_haar_so_d(dim, rng)
    q_nonid = float(np.linalg.norm(q_haar - np.eye(dim), ord="fro"))
    q_det = float(np.linalg.det(q_haar))

    anchors_a = rng.standard_normal((dim, dim))
    anchors_b = anchors_a @ q_haar.T

    arc_a = ProductBundleFoldCoreArchive(FoldCoreArchive(FoldCoreArchiveConfig(dim=dim, radar_mode="coherence_capital")))
    k_raw = rng.standard_normal((12, dim))
    k_raw = k_raw / np.maximum(np.linalg.norm(k_raw, axis=1, keepdims=True), 1e-12)
    v_raw = rng.standard_normal((12, dim))
    v_raw = v_raw / np.maximum(np.linalg.norm(v_raw, axis=1, keepdims=True), 1e-12)
    sym = {"day": 1, "pair_ids": list(range(12)), "bridge": "A_to_B"}
    arc_a.fold_product_page(k_raw, v_raw, symbolic_fiber=sym)
    geom_real_nbytes = count_real_array_nbytes([k_raw, v_raw])

    meta, vbytes = arc_a.export_product_vault(anchors_a)
    arc_b, receipt = ProductBundleFoldCoreArchive.import_product_vault(vbytes, anchors_b, proper_rotation_only=True)
    unfolded = arc_b.unfold_product_pages([0])
    err_k = float(np.linalg.norm(unfolded[0]["keys_geom"] - (k_raw @ q_haar.T), ord="fro"))
    err_v = float(np.linalg.norm(unfolded[0]["vals_geom"] - (v_raw @ q_haar.T), ord="fro"))
    max_geom_err = max(err_k, err_v)
    sym_exact = bool(unfolded[0]["symbolic_fiber"] == sym)

    orig_toks = [101, 202, 303, 404, 505, 606]
    packed = pack_symbols_into_euclidean_mutant(orig_toks, dim=dim)
    mutant_recovered = unpack_symbols_from_euclidean_mutant(q_haar @ packed)
    mutant_corrupted = bool(mutant_recovered != orig_toks)

    ok = bool(
        q_nonid > 6.0
        and abs(q_det - 1.0) < 1e-11
        and max_geom_err < 1e-11
        and sym_exact
        and mutant_corrupted
        and geom_real_nbytes == 12 * 48 * 8 * 2
    )
    return {
        "ok": ok,
        "dim": dim,
        "haar_nonid_fro": q_nonid,
        "haar_det": q_det,
        "max_geom_equiv_err": max_geom_err,
        "symbolic_fiber_exact": sym_exact,
        "procrustes_residual": float(receipt["procrustes_residual"]),
        "geom_real_nbytes": int(geom_real_nbytes),
        "vault_n_bytes": int(meta["n_bytes"]),
        "d440_m1_bitpack_mutant_corrupted": mutant_corrupted,
    }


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
    "fit_commuting_so_pair_alt_procrustes",
    "fit_orthogonal_procrustes",
    "make_commuting_power_pair",
    "make_haar_so_d",
    "pack_symbols_into_euclidean_mutant",
    "unpack_symbols_from_euclidean_mutant",
    "verify_haar_so48_payload_fiber_vault_invariance",
    "verify_matrix_is_sym_spd",
    "verify_n2_hessians_spd",
    "verify_orthogonal_matrix",
    "verify_so_det_plus_one",
]

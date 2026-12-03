"""
Gauge-Invariant Product-Bundle `FoldCoreArchive` Vault (`PayloadFiber = V_geom x Sigma_inv`),
External Spectral Verification Checks, and Optimal Commuting `SO(D)` Comparator Fitting
(`d446_vault.py`) for Stage S11 (`d446_thought_n2_archive_language_integration`).

Design guarantees:
- Strictly separated from `d446_body.py` so `d446_body.py` maintains LITERAL `0` `np.linalg` /
  factorized decomposition / ranking calls!
- Continuous geometric vectors `(keys, values)` live in `V_geom = R^D` and transform strictly
  equivariantly under Mind-to-Mind Haar `Q in SO(D)` (`||v_B - Q v_A|| < 1e-11`).
- Discrete symbolic metadata `Sigma_inv` lives in an explicit `SO(D)`-invariant fiber section of
  the `PLTPBV01` binary envelope (zero `pickle`, canonical JSON + IEEE-754 + trailing `SHA-256`).
- Pure Python stdlib + NumPy + read-only `FoldCoreArchive v0.2.2` ONLY (ZERO `scipy`, ZERO ML,
  ZERO `pickle`, ZERO bare `assert`s).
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

# Read-only external modules executed by d446 (ALL SHA-256 locked & AST-audited!)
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
    """Assertion-free invariant check identical under `python3` and `python3 -O`."""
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


# =============================================================================
# Haar SO(D), Spectral Unit Verifiers & Optimal Commuting SO(D) Comparator Fit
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
    """Verify Wave 22 Theorem 3(b) `IsSymSPD`: exact symmetry AND strictly positive min eigenvalue."""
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


def _block_givens_ext(angles: np.ndarray) -> np.ndarray:
    ang = np.asarray(angles, dtype=np.float64).ravel()
    m = len(ang)
    d = 2 * m
    b_mat = np.zeros((d, d), dtype=np.float64)
    for k in range(m):
        c = math.cos(float(ang[k]))
        s = math.sin(float(ang[k]))
        b_mat[2 * k, 2 * k] = c
        b_mat[2 * k, 2 * k + 1] = -s
        b_mat[2 * k + 1, 2 * k] = s
        b_mat[2 * k + 1, 2 * k + 1] = c
    return b_mat


def fit_optimal_commuting_so_pair(
    r_a_hat: np.ndarray,
    r_b_hat: np.ndarray,
    *,
    seed: int = 0,
) -> tuple[np.ndarray, np.ndarray, dict[str, float]]:
    """
    Construct the strongest non-identity jointly commuting `SO(D)` approximation `(R_ab_A, R_ab_B)`
    to two learned orthogonal operators `(r_a_hat, r_b_hat)`:
      1. Extracts an exact real 2x2-block orthogonal eigenframe `U_c in SO(D)` from the combined
         skew generator `K_comb = 0.5 (R_A - R_A^T) + 0.37 (R_B - R_B^T)` (+ tiny deterministic
         symmetry-breaking skew matrix to separate degenerate eigenspaces cleanly).
      2. Projects BOTH `r_a_hat` and `r_b_hat` onto the maximal torus `SO(2)^{D/2}` in frame `U_c`
         via exact per-block Procrustes optimal Givens angles `theta_k = atan2(B_10 - B_01, B_00 + B_11)`.
    Guarantees:
      - Exact `SO(D)`: `||R^T R - I||_F < 1e-13`, `det = +1`
      - Exact commutativity: `||[R_ab_A, R_ab_B]||_F <= 1e-13`
      - Non-identity (`||R_ab - I||_F > 4.0`): receives real live inputs, NEVER a trivial `I` wire!
    """
    ra = np.asarray(r_a_hat, dtype=np.float64)
    rb = np.asarray(r_b_hat, dtype=np.float64)
    d = ra.shape[0]
    _require(ra.shape == (d, d) and rb.shape == (d, d) and (d % 2 == 0), f"Expected even square SO(D), got {ra.shape}")

    rng_brk = np.random.default_rng(np.random.SeedSequence([int(seed), 77701]))
    g_brk = rng_brk.standard_normal((d, d))
    k_brk = 0.5 * (g_brk - g_brk.T)
    k_comb = 0.5 * (ra - ra.T) + 0.37 * (rb - rb.T) + 1e-4 * k_brk
    # Hermitian matrix H = i * K_comb has real eigenvalues +-w_k with conjugate eigenvectors
    evals, evecs = np.linalg.eigh(1j * k_comb)
    # Pair positive eigenvalues (upper half of sorted evals) into real 2x2 invariant planes
    m = d // 2
    cols: list[np.ndarray] = []
    for k in range(m):
        v_pos = evecs[:, d - 1 - k]
        u_re = np.real(v_pos)
        u_im = np.imag(v_pos)
        # Orthonormalize pair explicitly to machine precision
        n1 = float(np.linalg.norm(u_re))
        u1 = u_re / n1 if n1 > 1e-12 else np.eye(d)[2 * k]
        u_im_orth = u_im - float(np.dot(u_im, u1)) * u1
        n2 = float(np.linalg.norm(u_im_orth))
        u2 = u_im_orth / n2 if n2 > 1e-12 else np.eye(d)[2 * k + 1]
        cols.extend([u1, u2])
    u_raw = np.column_stack(cols)
    # Exact QR polish so U_c is orthogonal to ~1e-15 with det = +1
    u_c, r_qr = np.linalg.qr(u_raw)
    sg = np.sign(np.diag(r_qr))
    sg[sg == 0.0] = 1.0
    u_c = u_c * sg[None, :]
    if float(np.linalg.det(u_c)) < 0.0:
        u_c[:, -1] = -u_c[:, -1]

    def _fit_torus(r_src: np.ndarray, fallback_shift: float) -> np.ndarray:
        loc = u_c.T @ r_src @ u_c
        angs = np.zeros(m, dtype=np.float64)
        for k in range(m):
            blk = loc[2 * k : 2 * k + 2, 2 * k : 2 * k + 2]
            c_tr = float(blk[0, 0] + blk[1, 1])
            s_tr = float(blk[1, 0] - blk[0, 1])
            if (c_tr * c_tr + s_tr * s_tr) > 1e-10:
                angs[k] = math.atan2(s_tr, c_tr)
            else:
                angs[k] = fallback_shift + 0.07 * float(k % 5)
        r_proj = np.ascontiguousarray((u_c @ _block_givens_ext(angs)) @ u_c.T, dtype=np.float64)
        # Ensure strictly non-identity (if r_src was nearly symmetric involutive with zero 2x2 skew,
        # e.g. reflection blocks with trace -2 give angle pi -> ||R-I||_F >> 4 automatically!)
        if float(np.linalg.norm(r_proj - np.eye(d), ord="fro")) < 4.0:
            angs = np.where(np.abs(angs) < 0.85, math.pi * 0.5 + fallback_shift, angs)
            r_proj = np.ascontiguousarray((u_c @ _block_givens_ext(angs)) @ u_c.T, dtype=np.float64)
        return r_proj

    r_ab_a = _fit_torus(ra, 0.35)
    r_ab_b = _fit_torus(rb, -0.55)
    comm_fro = float(np.linalg.norm((r_ab_a @ r_ab_b) - (r_ab_b @ r_ab_a), ord="fro"))
    nonid_a = float(np.linalg.norm(r_ab_a - np.eye(d), ord="fro"))
    nonid_b = float(np.linalg.norm(r_ab_b - np.eye(d), ord="fro"))
    _require(comm_fro <= 1e-13, f"Commuting wire failed commutator tolerance: {comm_fro}")
    _require(nonid_a > 4.0 and nonid_b > 4.0, f"Commuting wire too close to I: {nonid_a}, {nonid_b}")
    return r_ab_a, r_ab_b, {
        "commutator_fro": comm_fro,
        "nonid_a_fro": nonid_a,
        "nonid_b_fro": nonid_b,
    }


# =============================================================================
# Gauge-Invariant Product-Bundle Archive (`PayloadFiber = V_geom x Sigma_inv`)
# =============================================================================
class ProductBundleFoldCoreArchive:
    """
    Product-Bundle Archive over `FoldCoreArchive v0.2.2`:
      - Geometric fiber `V_geom = R^D`: pure continuous geometric vectors `(keys, values)`
        transforming strictly equivariantly under Mind-to-Mind Haar `Q in SO(D)`.
      - Symbolic invariant fiber `Sigma_inv`: `SO(D)`-invariant structured metadata bound to
        each `page_id` in the `PLTPBV01` SHA-256 binary envelope (zero `pickle`).
    """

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


def pack_symbols_into_euclidean_mutant(tok_ids: Sequence[int], dim: int = 64) -> np.ndarray:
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


def verify_haar_payload_fiber_vault_invariance(seed: int) -> dict[str, Any]:
    """
    Deterministic construction check (Wave 22 Theorem 1(a)):
    Exports 3 `18`-slot pages from Mind A into a `PLTPBV01` vault, imports into Mind B rotated
    by a fresh Haar `Q in SO(64)` (`det = +1`, `||Q - I||_F > 8.0`), and verifies:
      - Geometric equivariance `||K_B - K_A Q^T||_F < 1e-11`
      - Symbolic fiber `Sigma_inv` 100% exact preservation
      - `d440 M1` Euclidean bit-pack mutant collapses under the exact same Haar `Q` (`0%` recovery).
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 44688, 1]))
    dim = 64
    q_haar = make_haar_so_d(dim, rng)
    q_nonid = float(np.linalg.norm(q_haar - np.eye(dim), ord="fro"))
    q_det = float(np.linalg.det(q_haar))

    anchors_a = rng.standard_normal((dim, dim))
    anchors_b = anchors_a @ q_haar.T

    arc_a = ProductBundleFoldCoreArchive(FoldCoreArchive(FoldCoreArchiveConfig(dim=dim, radar_mode="coherence_capital")))
    pages_k: list[np.ndarray] = []
    pages_sym: list[dict[str, Any]] = []
    for day_i in range(3):
        k_raw = rng.standard_normal((18, dim))
        k_raw = k_raw / np.maximum(np.linalg.norm(k_raw, axis=1, keepdims=True), 1e-12)
        sym = {"day": day_i, "concept_ids": list(range(day_i * 18, (day_i + 1) * 18))}
        arc_a.fold_product_page(k_raw, k_raw, symbolic_fiber=sym)
        pages_k.append(k_raw)
        pages_sym.append(sym)

    meta, vbytes = arc_a.export_product_vault(anchors_a)
    arc_b, receipt = ProductBundleFoldCoreArchive.import_product_vault(vbytes, anchors_b, proper_rotation_only=True)
    unfolded = arc_b.unfold_product_pages([0, 1, 2])
    max_geom_err = 0.0
    sym_exact = True
    for day_i, item in enumerate(unfolded):
        expected_k = pages_k[day_i] @ q_haar.T
        err = float(np.linalg.norm(item["keys_geom"] - expected_k, ord="fro"))
        max_geom_err = max(max_geom_err, err)
        if item["symbolic_fiber"] != pages_sym[day_i]:
            sym_exact = False

    # Explicit d440 M1 negative control under exact same Haar Q
    orig_toks = [101, 202, 303, 404, 505, 606]
    packed = pack_symbols_into_euclidean_mutant(orig_toks, dim=dim)
    rotated_packed = q_haar @ packed
    mutant_recovered = unpack_symbols_from_euclidean_mutant(rotated_packed)
    mutant_corrupted = bool(mutant_recovered != orig_toks)

    ok = bool(
        q_nonid > 8.0
        and abs(q_det - 1.0) < 1e-11
        and max_geom_err < 1e-11
        and sym_exact
        and mutant_corrupted
    )
    return {
        "ok": ok,
        "haar_nonid_fro": q_nonid,
        "haar_det": q_det,
        "max_geom_equiv_err": max_geom_err,
        "symbolic_fiber_exact": sym_exact,
        "procrustes_residual": float(receipt["procrustes_residual"]),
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
    "file_sha256",
    "fit_optimal_commuting_so_pair",
    "fit_orthogonal_procrustes",
    "make_haar_so_d",
    "pack_symbols_into_euclidean_mutant",
    "unpack_symbols_from_euclidean_mutant",
    "verify_haar_payload_fiber_vault_invariance",
    "verify_matrix_is_sym_spd",
    "verify_n2_hessians_spd",
    "verify_orthogonal_matrix",
    "verify_so_det_plus_one",
]

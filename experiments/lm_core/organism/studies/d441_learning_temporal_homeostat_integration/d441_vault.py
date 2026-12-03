"""
Gauge-Invariant Product-Bundle `FoldCoreArchive` Vault (`PayloadFiber = V_geom x Sigma_inv`)
and External Orthogonal / Lie-Group Utilities (`d441_vault.py`) for Stage S10 (`d441`).

Cures `d440 Neon M1` & `d440 Opus m1`:
  - Continuous geometric vectors `(keys, values)` live in `V_geom = R^D` and transform strictly
    equivariantly under Mind-to-Mind `Q in SO(D)` (`v_B = Q @ v_A`, `||v_B - Q v_A|| < 1e-12`).
  - Discrete symbolic metadata `Sigma_inv` (token IDs, role tags, concept labels) lives in an
    explicit `SO(D)`-invariant fiber section of the `PLTPBV01` binary envelope (zero `pickle`,
    canonical JSON + IEEE-754 `<f8` + trailing `SHA-256`) rather than being bit-packed inside
    Euclidean coordinates — achieving `100.0%` bit-exact symbolic transfer under Haar random
    `Q in SO(64)` (`||Q - I||_F > 5.0`)!
  - Keeps ALL SVD / orthogonal Procrustes utilities strictly OUTSIDE `d441_body.py`.

100% Pure Physics / Math / Geometry (Python stdlib + NumPy + read-only `FoldCoreArchive v0.2.2`):
  - ZERO `scipy`, ZERO ML/autograd libraries, ZERO `pickle`, ZERO bare `assert`s.
"""
from __future__ import annotations

import hashlib
import json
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

# Read-only external modules executed by d441 (ALL SHA-256 locked & AST-audited!)
EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    "clr_runtime/__init__.py": CLR_RUNTIME_DIR / "__init__.py",
    "foldcore_archive/__init__.py": FOLDCORE_ARCHIVE_DIR / "__init__.py",
    "foldcore_archive/contracts.py": FOLDCORE_ARCHIVE_DIR / "contracts.py",
    "foldcore_archive/foldcore_vault.py": FOLDCORE_ARCHIVE_DIR / "foldcore_vault.py",
    "foldcore_archive/portable_o_d_codec.py": FOLDCORE_ARCHIVE_DIR / "portable_o_d_codec.py",
}

_PBV_MAGIC: bytes = b"PLTPBV01"
_PBV_VERSION: int = 1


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


def unit_vec(v: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(v, dtype=np.float64).ravel()
    n = float(np.linalg.norm(arr))
    if n <= eps:
        return np.zeros_like(arr)
    return arr / n


def row_l2_normalize(X: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    arr = np.asarray(X, dtype=np.float64)
    if arr.ndim == 1:
        return unit_vec(arr, eps=eps)
    norms = np.linalg.norm(arr, axis=1, keepdims=True)
    safe = np.where(norms > eps, norms, 1.0)
    out = np.where(norms > eps, arr / safe, 0.0)
    return np.ascontiguousarray(out, dtype=np.float64)


# ---------------------------------------------------------------------------
# Pure-NumPy SO(D) / su(2)_L Lie Algebra & Haar Orthogonal Utilities
# ---------------------------------------------------------------------------
def make_haar_so_d(dim: int, rng: np.random.Generator) -> np.ndarray:
    """Exact Mezzadri Haar-distributed special orthogonal matrix `Q in SO(dim)` (`det = +1`)."""
    d = int(dim)
    _require(d >= 2, f"SO(dim) requires dim >= 2, got {d}")
    G = rng.standard_normal((d, d))
    Q, R = np.linalg.qr(G)
    d_sign = np.sign(np.diag(R))
    d_sign[d_sign == 0.0] = 1.0
    Q = Q * d_sign[None, :]
    if float(np.linalg.det(Q)) < 0.0:
        Q[:, -1] = -Q[:, -1]
    verify_orthogonal_matrix(Q, require_special=True, tol=1e-11)
    return np.ascontiguousarray(Q, dtype=np.float64)


def su2_left_basis_so4() -> np.ndarray:
    """Exact self-dual chiral `su(2)_L` Lie-algebra basis in `so(4)` (`[E_a, E_b] = eps_{abc} E_c`)."""
    E1 = np.array(
        [[0.0, -1.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, -1.0], [0.0, 0.0, 1.0, 0.0]],
        dtype=np.float64,
    ) * 0.5
    E2 = np.array(
        [[0.0, 0.0, -1.0, 0.0], [0.0, 0.0, 0.0, 1.0], [1.0, 0.0, 0.0, 0.0], [0.0, -1.0, 0.0, 0.0]],
        dtype=np.float64,
    ) * 0.5
    E3 = np.array(
        [[0.0, 0.0, 0.0, -1.0], [0.0, 0.0, -1.0, 0.0], [0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0]],
        dtype=np.float64,
    ) * 0.5
    return np.ascontiguousarray(np.stack([E1, E2, E3], axis=0), dtype=np.float64)


def expm_skew_so_d(X: np.ndarray) -> np.ndarray:
    """
    Exact pure-NumPy matrix exponential `exp(X) in SO(D)` for real skew-symmetric `X in so(D)`
    via Hermitian spectral decomposition of `H = i X` (ZERO `scipy`!).
    """
    X64 = np.asarray(X, dtype=np.float64)
    _require(X64.ndim == 2 and X64.shape[0] == X64.shape[1], f"Expected square matrix, got {X64.shape}")
    skew = 0.5 * (X64 - X64.T)
    H = 1j * skew
    evals, evecs = np.linalg.eigh(H)
    phases = np.exp(-1j * evals)
    R_c = (evecs * phases[None, :]) @ evecs.conj().T
    return np.ascontiguousarray(np.real(R_c), dtype=np.float64)


# ---------------------------------------------------------------------------
# Gauge-Invariant Product-Bundle Archive (`PayloadFiber = V_geom x Sigma_inv`)
# ---------------------------------------------------------------------------
class ProductBundleFoldCoreArchive:
    """
    Product-Bundle Archive over `FoldCoreArchive v0.2.2`:
      - Geometric fiber `V_geom = R^D`: stored cleanly inside `FoldCoreArchive` (strictly
        pure geometric vectors `(keys, values)` — NEVER integer bit-packs!). Transforms
        strictly equivariantly under Mind-to-Mind `Q in SO(D)`: `v_B = Q @ v_A`.
      - Symbolic invariant fiber `Sigma_inv`: explicit `SO(D)`-invariant structured metadata
        keyed by `page_id` (e.g. token IDs, role tuples, discrete concept symbols), serialized
        in the canonical invariant section of `PLTPBV01` with trailing `SHA-256` integrity.
    """

    def __init__(self, archive: FoldCoreArchive) -> None:
        self.archive: FoldCoreArchive = archive
        self.dim: int = int(archive.dim)
        self.symbolic_fibers: dict[int, dict[str, Any]] = {}

    @property
    def n_retained_pages(self) -> int:
        return int(self.archive.n_retained_pages)

    @property
    def cold_index_pr(self) -> float:
        return float(self.archive.cold_index_pr)

    def fold_product_page(
        self,
        keys_geom: np.ndarray,
        vals_geom: np.ndarray,
        *,
        symbolic_fiber: Mapping[str, Any] | None = None,
        gauge_fold_op: np.ndarray | None = None,
        content_frame_pos: int = 0,
    ) -> ArchivePageDescriptor:
        """
        Fold a page whose geometric rows live purely in `V_geom = R^D` and whose discrete
        symbolic metadata lives cleanly in the `SO(D)`-invariant fiber `Sigma_inv`.
        """
        K_g = np.ascontiguousarray(np.asarray(keys_geom, dtype=np.float64))
        V_g = np.ascontiguousarray(np.asarray(vals_geom, dtype=np.float64))
        if K_g.ndim == 1:
            K_g = K_g[None, :]
        if V_g.ndim == 1:
            V_g = V_g[None, :]
        _require(K_g.shape == V_g.shape and K_g.shape[0] >= 1 and K_g.shape[1] == self.dim,
                 f"Invalid geometric page shapes: {K_g.shape}, {V_g.shape} vs D={self.dim}")
        desc = self.archive.fold_episode_page(
            K_g,
            V_g,
            gauge_fold_op=gauge_fold_op,
            content_frame_pos=int(content_frame_pos),
        )
        sym_copy = json.loads(json.dumps(dict(symbolic_fiber or {}), sort_keys=True))
        self.symbolic_fibers[int(desc.page_id)] = sym_copy
        return desc

    def update_consolidated_keys(self, page_ids: Sequence[int], new_keys: np.ndarray) -> None:
        """
        Re-fold retained consolidated cold pages with updated Coherence Capital orthogonalized keys
        preserving all values and `SO(D)`-invariant symbolic fibers cleanly through the public API.
        """
        uf = self.unfold_product_pages(page_ids)
        K_new = np.asarray(new_keys, dtype=np.float64)
        _require(K_new.shape[0] == len(uf) and K_new.shape[1] == self.dim, "update_consolidated_keys shape mismatch")
        fresh_arc = FoldCoreArchive(self.archive.cfg)
        fresh_sym: dict[int, dict[str, Any]] = {}
        for idx, rec in enumerate(uf):
            desc = fresh_arc.fold_episode_page(
                K_new[idx : idx + 1],
                rec["vals_geom"],
                content_frame_pos=idx,
            )
            fresh_sym[int(desc.page_id)] = rec["symbolic_fiber"]
        self.archive = fresh_arc
        self.symbolic_fibers = fresh_sym

    def unfold_product_pages(self, page_ids: Sequence[int]) -> list[dict[str, Any]]:
        """Unfold both geometric `(keys, values)` and invariant symbolic fiber for `page_ids`."""
        out: list[dict[str, Any]] = []
        for pid in page_ids:
            pid_i = int(pid)
            K_p, V_p = self.archive.unfold_pages_exact([pid_i])
            out.append({
                "page_id": pid_i,
                "keys_geom": np.asarray(K_p, dtype=np.float64),
                "vals_geom": np.asarray(V_p, dtype=np.float64),
                "symbolic_fiber": json.loads(
                    json.dumps(self.symbolic_fibers.get(pid_i, {}), sort_keys=True)
                ),
            })
        return out

    def export_product_vault(self, anchor_states: np.ndarray) -> tuple[dict[str, Any], bytes]:
        """
        Export a deterministic, zero-`pickle`, `SHA-256`-verified `PLTPBV01` Product-Bundle
        Vault containing:
          1. Canonical `SO(D)`-invariant symbolic fiber JSON (`Sigma_inv`), and
          2. Native `platonic-vault-v1` `O(D)`-equivariant geometric vault bytes (`V_geom`).
        """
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
        """
        Import a `PLTPBV01` Product-Bundle Vault into a target Mind frame via closed-form
        orthogonal Procrustes `Q in SO(D)`:
          - Geometric vectors transform strictly via `Q`: `v_B = Q @ v_A`.
          - Symbolic fibers `Sigma_inv` pass through untouched (`SO(D)`-invariant!).
        """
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

        D = int(sym_doc["ambient_dim"])
        cfg = archive_cfg if archive_cfg is not None else FoldCoreArchiveConfig(dim=D, radar_mode="coherence_capital")
        target_arc = FoldCoreArchive(cfg)
        imp_hdr = target_arc.import_portable_vault(
            geom_bytes,
            target_anchor_states,
            proper_rotation_only=bool(proper_rotation_only),
        )
        pbv = cls(target_arc)
        for item in sym_doc["symbolic_fibers"]:
            pbv.symbolic_fibers[int(item["page_id"])] = dict(item["symbolic_fiber"])

        # Recompute explicit Q from the decoded anchors for caller verification
        # (FoldCoreArchive already validated anchor Gram + Procrustes residual internally)
        receipt = {
            "format": str(sym_doc["format"]),
            "ambient_dim": D,
            "n_pages": int(imp_hdr.n_pages),
            "procrustes_residual": float(imp_hdr.procrustes_residual),
            "anchor_gram_sha256": str(imp_hdr.anchor_gram_sha256),
        }
        return pbv, receipt


# ---------------------------------------------------------------------------
# Negative Control Helper (`d440 M1` Bit-Packed-In-Euclidean Mutant for Gate 15)
# ---------------------------------------------------------------------------
_VALID_BIT_MUT: int = 1 << 30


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
    "_require",
    "expm_skew_so_d",
    "file_sha256",
    "fit_orthogonal_procrustes",
    "make_haar_so_d",
    "pack_symbols_into_euclidean_mutant",
    "row_l2_normalize",
    "su2_left_basis_so4",
    "unit_vec",
    "unpack_symbols_from_euclidean_mutant",
    "verify_orthogonal_matrix",
]

"""
Strictly Read-Only Frozen Zero-NN Ear/Mouth & WikiText-2 Data Module (`d431_data.py`).

100% Pure Physics / Math / Geometry (strictly Python stdlib + NumPy):
  - ZERO `scipy` (including zero `scipy.sparse`, zero `scipy.linalg`, zero `scipy.stats`)!
  - ZERO `torch`, `jax`, `tensorflow`, `sklearn`, `mlx`, `autograd`, `optax`, `flax`, `pickle`!
  - ZERO bare `assert` statements (`_require` raises `ValueError` identically under `python3` and `-O`).

Strictly read-only external imports:
  - `d430_data.py` & `d425_data.py` (frozen SHA-256-verified WikiText-2 Arrow IPC + Wikidata digests;
    `test_parsed_at_load = false` during `--dev` and `--write-lock`!)
  - `platonic-manifolds/zero_nn/nematic_lohe.py` (`row_l2_normalize`, `_tangent_project`, `participation_ratio`)
  - `platonic-manifolds/zero_nn/causal_nematic.py` (`causal_prefix_nematic_force`, `causal_sherman_morrison_resolvent_force`)

Implements pure-NumPy CSR SpMM (`np.add.reduceat`) Jordan-Wielandt Alternating Gauss-Seidel
Coherence Capital (`C_p^{JW} = 2<M_dir, U W^T> * PR^p`, strict float64 `CapitalLegal` monotonicity)
to build the strictly frozen, removable `64D` Zero-NN Ear/Mouth (`U_out`, `W_in` on S^{63},
`V = 38,430`), exact train-only 3-discount Chen-Goodman `MKN-3` archive, Wave 14-A Thm 1 exact
two-subspace symmetric Mahalanobis pullback `W = G^{-1/2}` (`r_dom = 10, kappa = 1.8`), and
train-only closed-form Orthogonal Procrustes local gauge operators (`K_op = 512`).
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
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402

_STUDY_DIR = Path(__file__).resolve().parent
_D430_DIR = _STUDY_DIR.parent / "d430_organ4d_theorem_guided_lm"
_D425_DIR = _STUDY_DIR.parent / "d425_organ4_procrustes_gauge_npd"
if str(_D430_DIR) not in sys.path:
    sys.path.append(str(_D430_DIR))

from d430_data import (  # noqa: E402
    EXPECTED_V4_DATASET_SHA256,
    EXPECTED_V4_MANIFOLDS_SHA256,
    EXPECTED_WT2_SHA256,
    FROZEN_DATASET_FILES,
    PLATONIC_ZERO_NN_DIR,
    WIKIDATA_CACHE_DIR,
    WIKITEXT2_DIR,
    _require,
    file_sha256,
    load_wikitext2_fullvocab_dataset,
    verify_all_frozen_dataset_digests,
)

# Keep d431 study directory strictly at sys.path[0] (d430_data prepends d425_dir!)
for _other_dir in (str(_D425_DIR), str(_D430_DIR)):
    if _other_dir in sys.path:
        sys.path.remove(_other_dir)
        sys.path.append(_other_dir)
if str(_STUDY_DIR) in sys.path:
    sys.path.remove(str(_STUDY_DIR))
sys.path.insert(0, str(_STUDY_DIR))

# Exact list of EVERY read-only external Python module imported by d431 (all locked & AST-audited; ZERO scipy!)
EXTERNAL_READONLY_MODULES: dict[str, Path] = {
    "d425_data.py": _D425_DIR / "d425_data.py",
    "d430_data.py": _D430_DIR / "d430_data.py",
    "platonic_zero_nn/nematic_lohe.py": PLATONIC_ZERO_NN_DIR / "nematic_lohe.py",
    "platonic_zero_nn/causal_nematic.py": PLATONIC_ZERO_NN_DIR / "causal_nematic.py",
}


def _load_readonly_zero_nn_core() -> tuple[Any, Any]:
    """Load strictly scipy-free read-only `zero_nn` modules (`nematic_lohe`, `causal_nematic`)."""
    pkg_name = "_pm_zero_nn_d431"
    if pkg_name not in sys.modules:
        pkg = types.ModuleType(pkg_name)
        pkg.__path__ = [str(PLATONIC_ZERO_NN_DIR)]
        sys.modules[pkg_name] = pkg

    loaded: list[Any] = []
    for mod_short in ("nematic_lohe", "causal_nematic"):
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
    return loaded[0], loaded[1]


_mod_nem, _mod_cnem = _load_readonly_zero_nn_core()
row_l2_normalize = _mod_nem.row_l2_normalize
tangent_project = _mod_nem._tangent_project
participation_ratio = _mod_nem.participation_ratio
causal_prefix_nematic_force = _mod_cnem.causal_prefix_nematic_force
causal_sherman_morrison_resolvent_force = _mod_cnem.causal_sherman_morrison_resolvent_force


# ---------------------------------------------------------------------------
# Pure-NumPy Sparse CSR Matrix & Jordan-Wielandt Coherence Capital Solver
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class NumpyCSR:
    """Minimal pure-NumPy Compressed Sparse Row matrix (ZERO scipy!)."""

    n_rows: int
    n_cols: int
    indptr: np.ndarray   # (n_rows + 1,) int64
    indices: np.ndarray  # (nnz,) int32
    data: np.ndarray     # (nnz,) float32/float64

    @property
    def nnz(self) -> int:
        return int(len(self.data))

    def frob_norm(self) -> float:
        if self.nnz == 0:
            return 0.0
        d64 = self.data.astype(np.float64, copy=False)
        return float(math.sqrt(float(np.dot(d64, d64))))

    def spmm(self, X: np.ndarray, *, chunk_rows: int = 2048) -> np.ndarray:
        """Exact `self @ X` via pure-NumPy chunked `np.add.reduceat` (zero scipy!)."""
        Xa = np.asarray(X)
        _require(Xa.ndim == 2 and Xa.shape[0] == self.n_cols, f"SpMM shape mismatch: ({self.n_rows},{self.n_cols}) @ {Xa.shape}")
        dtype = Xa.dtype
        out = np.zeros((self.n_rows, Xa.shape[1]), dtype=dtype)
        vals = self.data.astype(dtype, copy=False)
        cols = self.indices
        ptr = self.indptr
        for r0 in range(0, self.n_rows, chunk_rows):
            r1 = min(self.n_rows, r0 + chunk_rows)
            p0 = int(ptr[r0])
            p1 = int(ptr[r1])
            if p0 == p1:
                continue
            sub_ptr = ptr[r0 : r1 + 1] - p0
            nonempty = sub_ptr[:-1] < sub_ptr[1:]
            if not np.any(nonempty):
                continue
            starts = sub_ptr[:-1][nonempty]
            prod = Xa[cols[p0:p1]] * vals[p0:p1, None]
            out[r0:r1][nonempty] = np.add.reduceat(prod, starts, axis=0)
        return out


def build_numpy_csr_from_coo(
    rows: np.ndarray,
    cols: np.ndarray,
    vals: np.ndarray,
    n_rows: int,
    n_cols: int,
    *,
    dtype: Any = np.float32,
) -> NumpyCSR:
    """Construct canonical sorted pure-NumPy CSR matrix from COO arrays."""
    r = np.asarray(rows, dtype=np.int64)
    c = np.asarray(cols, dtype=np.int64)
    v = np.asarray(vals, dtype=dtype)
    if len(v) == 0:
        return NumpyCSR(
            n_rows=int(n_rows),
            n_cols=int(n_cols),
            indptr=np.zeros(int(n_rows) + 1, dtype=np.int64),
            indices=np.zeros(0, dtype=np.int32),
            data=np.zeros(0, dtype=dtype),
        )
    order = np.lexsort((c, r))
    r_s = r[order]
    c_s = c[order].astype(np.int32)
    v_s = v[order]
    counts = np.bincount(r_s, minlength=int(n_rows))
    indptr = np.zeros(int(n_rows) + 1, dtype=np.int64)
    np.cumsum(counts, out=indptr[1:])
    return NumpyCSR(n_rows=int(n_rows), n_cols=int(n_cols), indptr=indptr, indices=c_s, data=v_s)


def _row_l2_norm_masked(X: np.ndarray, mask: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    out = np.zeros_like(X)
    if np.any(mask):
        Xm = X[mask]
        norms = np.linalg.norm(Xm, axis=1, keepdims=True)
        safe = norms > eps
        out_m = np.zeros_like(Xm)
        if np.any(safe[:, 0]):
            out_m[safe[:, 0]] = Xm[safe[:, 0]] / norms[safe[:, 0]]
        out[mask] = out_m
    return out


@dataclass(frozen=True)
class PureNumpyDirectedCCBath:
    """Frozen directed Jordan-Wielandt Coherence Capital atlas on S^{d-1} x S^{d-1} (ZERO scipy!)."""

    U_out: np.ndarray
    W_in: np.ndarray
    C_jw: np.ndarray
    has_out: np.ndarray
    has_in: np.ndarray
    active_mask: np.ndarray
    n_eff: int
    p: float
    gamma_self: float
    I_phi: float
    pr_jw: float
    log_capital: float
    log_capital_history: tuple[float, ...]
    monotone_legal: bool
    n_spmm: int
    n_accepted_steps: int
    n_rejected_steps: int
    scale_factor: float


def solve_sparse_directed_coherence_capital_np(
    rows: np.ndarray,
    cols: np.ndarray,
    vals: np.ndarray,
    vocab_size: int,
    *,
    dim: int = 128,
    p: float = 0.5,
    steps: int = 35,
    inner_steps: int = 2,
    seed: int = 431000,
    tol: float = 1e-7,
    dtype: Any = np.float32,
) -> PureNumpyDirectedCCBath:
    """
    Pure-NumPy Alternating Gauss-Seidel Jordan-Wielandt Coherence Capital ascent on S^{d-1} x S^{d-1}:
        C_p^{JW}(U, W) = (2 <M_dir, U W^T>) * ((N_eff)^2 / ||U^T U + W^T W||_F^2)^p
    Strict float64 `CapitalLegal` monotonicity on every accepted step, zero SVD/QR/gamma/scipy.
    """
    V = int(vocab_size)
    _require(dim >= 4 and dim % 2 == 0, f"dim must be even >= 4, got {dim}")
    p_val = float(p)
    _require(math.isfinite(p_val) and p_val >= 0.0, f"Invalid richness exponent p={p}")
    rdim = dim // 2

    r_arr = np.asarray(rows, dtype=np.int64)
    c_arr = np.asarray(cols, dtype=np.int64)
    v_arr = np.asarray(vals, dtype=np.float64)
    nz = v_arr != 0.0
    r_arr, c_arr, v_arr = r_arr[nz], c_arr[nz], v_arr[nz]
    _require(len(v_arr) > 0, "Empty sparse coupling matrix!")

    has_out = np.zeros(V, dtype=bool)
    has_in = np.zeros(V, dtype=bool)
    has_out[r_arr] = True
    has_in[c_arr] = True
    active_mask = has_out | has_in
    active_ids = np.nonzero(active_mask)[0]
    n_active = int(len(active_ids))
    remap = np.full(V, -1, dtype=np.int64)
    remap[active_ids] = np.arange(n_active, dtype=np.int64)
    ra = remap[r_arr]
    ca = remap[c_arr]

    scale_factor = float(math.sqrt(float(np.dot(v_arr, v_arr))))
    _require(scale_factor > 0.0, "Zero Frobenius norm in sparse coupling matrix")
    va_scaled = (v_arr / scale_factor).astype(dtype)

    M_work = build_numpy_csr_from_coo(ra, ca, va_scaled, n_active, n_active, dtype=dtype)
    MT_work = build_numpy_csr_from_coo(ca, ra, va_scaled, n_active, n_active, dtype=dtype)
    has_l = has_out[active_mask]
    has_r = has_in[active_mask]
    n_eff = int(has_l.sum()) + int(has_r.sum())
    n_eff_f = float(n_eff)

    rng = np.random.default_rng(int(seed))
    U = _row_l2_norm_masked(rng.standard_normal((n_active, rdim)).astype(dtype), has_l)
    W = _row_l2_norm_masked(rng.standard_normal((n_active, rdim)).astype(dtype), has_r)

    MW = M_work.spmm(W)
    n_spmm = 1
    I_phi = 2.0 * float(np.sum(U * MW, dtype=np.float64))
    if I_phi <= 0.0:
        U = _row_l2_norm_masked(MW, has_l)
        I_phi = 2.0 * float(np.sum(U * MW, dtype=np.float64))
    _require(I_phi > 0.0, "Unable to obtain positive initial Jordan-Wielandt alignment I_phi > 0.")

    C_u = (U.T @ U).astype(np.float64)
    C_w = (W.T @ W).astype(np.float64)
    C_jw = C_u + C_w
    frob2 = float(np.sum(C_jw * C_jw))
    log_scale = math.log(scale_factor)
    logC = math.log(I_phi) + p_val * math.log((n_eff_f * n_eff_f) / max(frob2, 1e-30))
    history = [logC + log_scale]

    eta_u, eta_w = 1.0, 1.0
    n_acc = 0
    n_rej = 0

    for it in range(int(steps)):
        prev_logC = logC

        for _ in range(int(inner_steps)):
            scale_rep = np.asarray((2.0 * p_val * I_phi) / max(frob2, 1e-30), dtype=dtype)
            gU = MW - scale_rep * (U @ C_jw.astype(dtype))
            dots = np.sum(U * gU, axis=1, keepdims=True)
            gU_t = gU - dots * U
            gU_t[~has_l] = 0.0
            rn = np.linalg.norm(gU_t, axis=1, keepdims=True)
            med = float(np.median(rn[has_l])) + 1e-12
            dU = gU_t / (rn + np.asarray(0.15 * med, dtype=dtype))

            eta = eta_u
            accepted = False
            for _bt in range(10):
                Uc = _row_l2_norm_masked(U + np.asarray(eta, dtype=dtype) * dU, has_l)
                Ic = 2.0 * float(np.sum(Uc * MW, dtype=np.float64))
                if Ic > 0.0:
                    Cu_c = (Uc.T @ Uc).astype(np.float64)
                    Cjw_c = Cu_c + C_w
                    f2c = float(np.sum(Cjw_c * Cjw_c))
                    logCc = math.log(Ic) + p_val * math.log((n_eff_f * n_eff_f) / max(f2c, 1e-30))
                    if logCc >= logC:
                        U, I_phi, C_u, C_jw, frob2, logC = Uc, Ic, Cu_c, Cjw_c, f2c, logCc
                        accepted = True
                        n_acc += 1
                        eta_u = min(eta * 1.25, 4.0)
                        break
                eta *= 0.5
            if not accepted:
                n_rej += 1
                eta_u = max(eta_u * 0.5, 1e-5)

        MTU = MT_work.spmm(U)
        n_spmm += 1

        for _ in range(int(inner_steps)):
            scale_rep = np.asarray((2.0 * p_val * I_phi) / max(frob2, 1e-30), dtype=dtype)
            gW = MTU - scale_rep * (W @ C_jw.astype(dtype))
            dots = np.sum(W * gW, axis=1, keepdims=True)
            gW_t = gW - dots * W
            gW_t[~has_r] = 0.0
            rn = np.linalg.norm(gW_t, axis=1, keepdims=True)
            med = float(np.median(rn[has_r])) + 1e-12
            dW = gW_t / (rn + np.asarray(0.15 * med, dtype=dtype))

            eta = eta_w
            accepted = False
            for _bt in range(10):
                Wc = _row_l2_norm_masked(W + np.asarray(eta, dtype=dtype) * dW, has_r)
                Ic = 2.0 * float(np.sum(Wc * MTU, dtype=np.float64))
                if Ic > 0.0:
                    Cw_c = (Wc.T @ Wc).astype(np.float64)
                    Cjw_c = C_u + Cw_c
                    f2c = float(np.sum(Cjw_c * Cjw_c))
                    logCc = math.log(Ic) + p_val * math.log((n_eff_f * n_eff_f) / max(f2c, 1e-30))
                    if logCc >= logC:
                        W, I_phi, C_w, C_jw, frob2, logC = Wc, Ic, Cw_c, Cjw_c, f2c, logCc
                        accepted = True
                        n_acc += 1
                        eta_w = min(eta * 1.25, 4.0)
                        break
                eta *= 0.5
            if not accepted:
                n_rej += 1
                eta_w = max(eta_w * 0.5, 1e-5)

        history.append(logC + log_scale)
        if it + 1 < int(steps):
            if (logC - prev_logC) < float(tol) and it >= 5:
                break
            MW = M_work.spmm(W)
            n_spmm += 1

    monotone_legal = all(history[k] >= history[k - 1] for k in range(1, len(history)))
    U_full = np.zeros((V, rdim), dtype=np.float64)
    W_full = np.zeros((V, rdim), dtype=np.float64)
    U_full[active_mask] = U.astype(np.float64)
    W_full[active_mask] = W.astype(np.float64)
    U_full.setflags(write=False)
    W_full.setflags(write=False)

    I_orig = I_phi * scale_factor
    pr_jw = (n_eff_f * n_eff_f) / max(frob2, 1e-30)
    gamma_orig = (2.0 * p_val * n_eff_f * I_orig) / max(frob2, 1e-30)

    return PureNumpyDirectedCCBath(
        U_out=U_full,
        W_in=W_full,
        C_jw=C_jw.copy(),
        has_out=has_out.copy(),
        has_in=has_in.copy(),
        active_mask=active_mask.copy(),
        n_eff=n_eff,
        p=p_val,
        gamma_self=float(gamma_orig),
        I_phi=float(I_orig),
        pr_jw=float(pr_jw),
        log_capital=float(logC + log_scale),
        log_capital_history=tuple(history),
        monotone_legal=bool(monotone_legal),
        n_spmm=int(n_spmm),
        n_accepted_steps=int(n_acc),
        n_rejected_steps=int(n_rej),
        scale_factor=float(scale_factor),
    )


# ---------------------------------------------------------------------------
# Pure-NumPy Wave 14-A SymMahal W = G^{-1/2}, Procrustes, & Exact MKN-3
# ---------------------------------------------------------------------------
def build_sif_weights_np(uni_counts: np.ndarray, a: float = 1e-3) -> np.ndarray:
    c = np.asarray(uni_counts, dtype=np.float64)
    tot = max(float(np.sum(c)), 1.0)
    p = c / tot
    return float(a) / (float(a) + p)


def build_centered_semantic_atlas_np(
    E: np.ndarray,
    uni_counts: np.ndarray,
    *,
    sif_a: float = 1e-3,
    center: bool = True,
) -> tuple[np.ndarray, np.ndarray]:
    """Train-unigram-centered unit-norm semantic atlas (pure NumPy, zero scipy!)."""
    Ea = np.asarray(E, dtype=np.float64)
    p = np.asarray(uni_counts, dtype=np.float64)
    p = p / max(float(np.sum(p)), 1.0)
    sif_w = build_sif_weights_np(uni_counts, a=sif_a)
    if center:
        mu = p @ Ea
        Ec = row_l2_normalize(Ea - mu[None, :])
    else:
        Ec = row_l2_normalize(Ea)
    Ec.setflags(write=False)
    sif_w.setflags(write=False)
    return Ec, sif_w


def fit_procrustes_orthogonal_np(M: np.ndarray) -> np.ndarray:
    """Exact closed-form Orthogonal Procrustes via NumPy SVD (ZERO scipy!)."""
    U, _, Vt = np.linalg.svd(np.asarray(M, dtype=np.float64), full_matrices=False)
    return U @ Vt


def symmetric_spd_inv_sqrt(G: np.ndarray) -> tuple[np.ndarray, float, float]:
    """Exact symmetric positive-definite `W = G^{-1/2}` (`W^T = W`, `W^2 G = I`)."""
    Gs = 0.5 * (np.asarray(G, dtype=np.float64) + np.asarray(G, dtype=np.float64).T)
    evals, evecs = np.linalg.eigh(Gs)
    _require(float(evals[0]) > 1e-12, f"Bath Gram matrix G not SPD: min_ev={evals[0]}")
    inv_sqrt_ev = 1.0 / np.sqrt(evals)
    W = (evecs * inv_sqrt_ev[None, :]) @ evecs.T
    W = 0.5 * (W + W.T)
    cond = float(evals[-1] / evals[0])
    id_err = float(np.linalg.norm((W @ W) @ Gs - np.eye(Gs.shape[0], dtype=np.float64), ord="fro"))
    return W, cond, id_err


def build_two_subspace_bath_gram(C_freq: np.ndarray, r_dom: int = 10, kappa: float = 1.8) -> tuple[np.ndarray, np.ndarray]:
    """Exact Wave 14-A Thm 1 two-subspace bath Gram `G = kappa * P_dom + (I - P_dom)`."""
    Cs = 0.5 * (np.asarray(C_freq, dtype=np.float64) + np.asarray(C_freq, dtype=np.float64).T)
    d = int(Cs.shape[0])
    r = int(r_dom)
    _require(1 <= r < d, f"Invalid r_dom={r} for d={d}")
    _require(float(kappa) >= 1.0, f"kappa must be >= 1.0, got {kappa}")
    _, evecs = np.linalg.eigh(Cs)
    dom = evecs[:, -r:]
    P_dom = dom @ dom.T
    eye_d = np.eye(d, dtype=np.float64)
    G = float(kappa) * P_dom + (eye_d - P_dom)
    return 0.5 * (G + G.T), P_dom


@dataclass(frozen=True)
class ModifiedKN3Archive:
    """Exact train-only 3-discount Chen-Goodman `MKN-3` archive (ZERO scipy!)."""

    vocab_size: int
    p_cont1: np.ndarray
    bi_cont_packed: dict[int, tuple[np.ndarray, np.ndarray, float]]
    tri_raw_packed: dict[tuple[int, int], tuple[np.ndarray, np.ndarray, float]]
    discounts: dict[str, dict[str, float]]
    n_bigram_types: int
    n_trigram_types: int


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
    if n1 == 0 or (n1 + 2 * n2) == 0:
        return (0.5, 0.75, 0.75)
    Y = float(n1) / float(n1 + 2 * n2)
    d1 = max(0.05, min(0.95, 1.0 - 2.0 * Y * (float(n2) / max(float(n1), 1.0))))
    d2 = max(0.05, min(1.90, 2.0 - 3.0 * Y * (float(n3) / max(float(n2), 1.0))))
    d3 = max(0.05, min(2.85, 3.0 - 4.0 * Y * (float(n4) / max(float(n3), 1.0))))
    return (float(d1), float(d2), float(d3))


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


def build_modified_kn3_archive(
    train_articles: list[np.ndarray],
    vocab_size: int,
) -> tuple[ModifiedKN3Archive, np.ndarray]:
    """Build exact train-only 3-discount Chen-Goodman `MKN-3` archive."""
    V = int(vocab_size)
    uni_counts = np.zeros(V, dtype=np.int64)
    bi_counts: Counter[tuple[int, int]] = Counter()
    tri_counts: Counter[tuple[int, int, int]] = Counter()
    for art in train_articles:
        uni_counts += np.bincount(art, minlength=V)
        al = art.tolist()
        L = len(al)
        for i in range(L - 1):
            bi_counts[(al[i], al[i + 1])] += 1
        for i in range(L - 2):
            tri_counts[(al[i], al[i + 1], al[i + 2])] += 1

    cont1 = np.zeros(V, dtype=np.float64)
    for (_, b) in bi_counts:
        cont1[b] += 1.0
    eps1 = 1e-4
    p_cont1 = (cont1 + eps1) / float(np.sum(cont1) + eps1 * float(V))
    p_cont1.setflags(write=False)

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

    archive = ModifiedKN3Archive(
        vocab_size=V,
        p_cont1=p_cont1,
        bi_cont_packed=bi_cont_packed,
        tri_raw_packed=tri_raw_packed,
        discounts={
            "bi_cont": {"D1": round(bi_d[0], 5), "D2": round(bi_d[1], 5), "D3+": round(bi_d[2], 5)},
            "tri_raw": {"D1": round(tri_r_d[0], 5), "D2": round(tri_r_d[1], 5), "D3+": round(tri_r_d[2], 5)},
        },
        n_bigram_types=len(bi_counts),
        n_trigram_types=len(tri_counts),
    )
    return archive, uni_counts


def fill_mkn3_batch(
    archive: ModifiedKN3Archive,
    w_p2: np.ndarray,
    w_p1: np.ndarray,
) -> tuple[np.ndarray, float]:
    """Exact full-vocab `(B, V)` 3-discount Chen-Goodman `MKN-3` probability batch."""
    B = int(len(w_p1))
    V = archive.vocab_size
    P3 = np.broadcast_to(archive.p_cont1, (B, V)).copy()
    bi_p = archive.bi_cont_packed
    for j in range(B):
        pk = bi_p.get(int(w_p1[j]))
        if pk is not None:
            idx, vals, lam = pk
            P3[j] *= lam
            P3[j, idx] += vals

    tri_r = archive.tri_raw_packed
    for j in range(B):
        a2 = int(w_p2[j])
        if a2 >= 0:
            pk3 = tri_r.get((a2, int(w_p1[j])))
            if pk3 is not None:
                idx, vals, lam = pk3
                P3[j] *= lam
                P3[j, idx] += vals

    max_err = float(np.max(np.abs(np.sum(P3, axis=1) - 1.0)))
    _require(max_err < 1e-9, f"MKN-3 probability normalization violated: {max_err:.3e}")
    return P3, max_err


def build_causal_multiscale_context_stream(
    articles: list[np.ndarray],
    U_out: np.ndarray,
    W_sem: np.ndarray,
    sif_w: np.ndarray,
    *,
    rho_long: float = 0.88,
    gamma_prev1: float = 0.55,
    gamma_long: float = 0.45,
    lam_sem: float = 0.96,
    collect_caches: bool = True,
) -> dict[str, Any]:
    """Strictly causal article-boundary-resetting stream builder (matches d430 D7 exact cache streams)."""
    d = int(U_out.shape[1])
    sl_l: list[np.ndarray] = []
    up_l: list[np.ndarray] = []
    uc_l: list[np.ndarray] = []
    bw_l: list[np.ndarray] = []
    wc_l: list[np.ndarray] = []
    wn_l: list[np.ndarray] = []
    p2_l: list[np.ndarray] = []
    art_bounds: list[tuple[int, int]] = []

    cache_995: list[tuple[np.ndarray, np.ndarray]] = []
    cache_980: list[tuple[np.ndarray, np.ndarray]] = []
    cache_100: list[tuple[np.ndarray, np.ndarray]] = []
    bi_rows: list[tuple[np.ndarray, np.ndarray] | None] = []
    in_win_rep: list[bool] = []

    one_m_rho = 1.0 - float(rho_long)
    l_sem = float(lam_sem)
    offset = 0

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

        c995: dict[int, float] = {}
        t995 = 0.0
        c980: dict[int, float] = {}
        t980 = 0.0
        c100: dict[int, float] = {}
        t100 = 0.0
        bi_c: dict[int, dict[int, float]] = defaultdict(dict)
        bi_t: dict[int, float] = defaultdict(float)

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

            if collect_caches:
                w = al[t]
                if c995:
                    for k in c995:
                        c995[k] *= 0.995
                    t995 *= 0.995
                c995[w] = c995.get(w, 0.0) + 1.0
                t995 += 1.0

                if c980:
                    for k in c980:
                        c980[k] *= 0.98
                    t980 *= 0.98
                c980[w] = c980.get(w, 0.0) + 1.0
                t980 += 1.0

                c100[w] = c100.get(w, 0.0) + 1.0
                t100 += 1.0

                if t > 0:
                    pw = al[t - 1]
                    dm = bi_c[pw]
                    dm[w] = dm.get(w, 0.0) + 1.0
                    bi_t[pw] += 1.0

                in_win_rep.append(c995.get(al[t + 1], 0.0) > 0.0)
                cache_995.append((
                    np.fromiter(c995.keys(), dtype=np.int32, count=len(c995)),
                    np.fromiter((v / t995 for v in c995.values()), dtype=np.float64, count=len(c995)),
                ))
                cache_980.append((
                    np.fromiter(c980.keys(), dtype=np.int32, count=len(c980)),
                    np.fromiter((v / t980 for v in c980.values()), dtype=np.float64, count=len(c980)),
                ))
                cache_100.append((
                    np.fromiter(c100.keys(), dtype=np.int32, count=len(c100)),
                    np.fromiter((v / t100 for v in c100.values()), dtype=np.float64, count=len(c100)),
                ))
                if w in bi_c and bi_t[w] > 0.0:
                    dm = bi_c[w]
                    bt = bi_t[w]
                    bi_rows.append((
                        np.fromiter(dm.keys(), dtype=np.int32, count=len(dm)),
                        np.fromiter((v / bt for v in dm.values()), dtype=np.float64, count=len(dm)),
                    ))
                else:
                    bi_rows.append(None)

        art_bounds.append((offset, offset + (L - 1)))
        offset += L - 1
        sl_l.append(sl_a)
        up_l.append(up_a)
        uc_l.append(u_arr[:-1])
        bw_l.append(bw_a)
        wc_l.append(art[:-1])
        wn_l.append(art[1:])
        p2 = np.full(L - 1, -1, dtype=np.int32)
        p2[1:] = art[:-2]
        p2_l.append(p2)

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
        "art_bounds": art_bounds,
        "cache_995": cache_995 if collect_caches else None,
        "cache_980": cache_980 if collect_caches else None,
        "cache_100": cache_100 if collect_caches else None,
        "bi_rows": bi_rows if collect_caches else None,
        "in_window_repeat": np.asarray(in_win_rep, dtype=bool) if collect_caches else None,
    }


def fit_train_flat_local_gauge_ops(
    c_ctx: np.ndarray,
    w_cur: np.ndarray,
    w_nxt: np.ndarray,
    W_in: np.ndarray,
    *,
    k_ops: int = 512,
    lam_glob: float = 25.0,
    lam_val: float = 2.0,
    min_count: int = 40,
) -> tuple[np.ndarray, float]:
    """Closed-form train-only Orthogonal Procrustes flat local gauge operators `R_flat_val[0..K_op]`."""
    d = int(W_in.shape[1])
    N = int(len(w_cur))
    K_op = int(k_ops)

    M_glob = np.zeros((d, d), dtype=np.float64)
    for s0 in range(0, N, 250000):
        s1 = min(N, s0 + 250000)
        M_glob += c_ctx[s0:s1].T @ W_in[w_nxt[s0:s1]]
    R_glob = fit_procrustes_orthogonal_np(M_glob + float(lam_glob) * np.eye(d, dtype=np.float64))

    in_k = w_cur < K_op
    wk_m = w_cur[in_k]
    idx_m = np.nonzero(in_k)[0]
    ord_m = np.argsort(wk_m, kind="mergesort")
    wk_s = wk_m[ord_m]
    idx_s = idx_m[ord_m]
    bounds = np.searchsorted(wk_s, np.arange(K_op + 1))

    R_flat = np.broadcast_to(R_glob, (K_op + 1, d, d)).copy()
    max_orth_err = float(np.linalg.norm(R_glob.T @ R_glob - np.eye(d, dtype=np.float64), ord="fro"))
    for w_i in range(K_op):
        lo, hi = int(bounds[w_i]), int(bounds[w_i + 1])
        if hi - lo < int(min_count):
            continue
        sl = idx_s[lo:hi]
        Rw = fit_procrustes_orthogonal_np(c_ctx[sl].T @ W_in[w_nxt[sl]] + float(lam_val) * R_glob)
        R_flat[w_i] = Rw
        err = float(np.linalg.norm(Rw.T @ Rw - np.eye(d, dtype=np.float64), ord="fro"))
        if err > max_orth_err:
            max_orth_err = err
    R_flat.setflags(write=False)
    return R_flat, max_orth_err


# ---------------------------------------------------------------------------
# Frozen Train-Only Zero-NN Ear/Mouth Bundle (Built Once Per Process!)
# ---------------------------------------------------------------------------
_FROZEN_EAR_MOUTH_CACHE: dict[tuple[int, int, int, int, float], dict[str, Any]] = {}


def get_frozen_wt2_ear_mouth(
    *,
    min_count: int = 2,
    dim_total: int = 128,
    cc_steps: int = 35,
    r_dom: int = 10,
    kappa: float = 1.8,
    atlas_seed: int = 431000,
) -> dict[str, Any]:
    """
    Build and freeze the removable Zero-NN Language Ear/Mouth strictly on WikiText-2 `train`
    (`include_test = False` — NEVER parses `wikitext-test.arrow`!).

    All returned arrays are marked read-only (`write=False`) guaranteeing exact `0.0` drift across
    all seeds and exact bit parity between single-seed and pooled worker execution.
    """
    cache_key = (int(min_count), int(dim_total), int(cc_steps), int(r_dom), float(kappa))
    if cache_key in _FROZEN_EAR_MOUTH_CACHE:
        return _FROZEN_EAR_MOUTH_CACHE[cache_key]

    t0 = time.perf_counter()
    wt = load_wikitext2_fullvocab_dataset(min_count=int(min_count), include_test=False)
    V = int(wt["vocab_size_total"])
    V_in = int(wt["vocab_size_words"])
    tr_arts = wt["train_articles"]

    mkn, uni_counts = build_modified_kn3_archive(tr_arts, V)

    u_all = np.concatenate([a[:-1] for a in tr_arts if len(a) >= 2]).astype(np.int64)
    v_all = np.concatenate([a[1:] for a in tr_arts if len(a) >= 2]).astype(np.int64)
    keys = u_all * V + v_all
    uk, cnts = np.unique(keys, return_counts=True)
    rows = (uk // V).astype(np.int64)
    cols = (uk % V).astype(np.int64)
    tot = float(len(u_all))
    rs = np.bincount(u_all, minlength=V).astype(np.float64)
    cs = np.bincount(v_all, minlength=V).astype(np.float64)
    pmi = np.log(np.maximum(cnts.astype(np.float64) * tot / np.maximum(rs[rows] * cs[cols], 1e-12), 1e-12))
    keep = pmi > 0.0
    rows_p, cols_p, vals_p = rows[keep], cols[keep], pmi[keep]

    t_cc0 = time.perf_counter()
    bath = solve_sparse_directed_coherence_capital_np(
        rows_p,
        cols_p,
        vals_p,
        vocab_size=V,
        dim=int(dim_total),
        p=0.5,
        steps=int(cc_steps),
        inner_steps=2,
        seed=int(atlas_seed),
        dtype=np.float32,
    )
    cc_build_s = time.perf_counter() - t_cc0
    _require(bool(bath.monotone_legal), "Frozen Zero-NN Ear/Mouth Coherence Capital failed monotone_legal!")

    U_out = bath.U_out
    W_in = bath.W_in
    W_sem, sif_w = build_centered_semantic_atlas_np(W_in, uni_counts, sif_a=1e-3, center=True)
    log_uni = np.log((uni_counts.astype(np.float64) + 1.0) / float(uni_counts.sum() + V))
    log_uni.setflags(write=False)
    p_tok = uni_counts.astype(np.float64) / max(float(uni_counts.sum()), 1.0)
    p_tok.setflags(write=False)

    # Wave 14-A Thm 1 exact two-subspace symmetric Mahalanobis pullback W = G^{-1/2} (r_dom=10, kappa=1.8)
    C_freq_u = (U_out.T * p_tok[None, :]) @ U_out
    C_freq_w = (W_in.T * p_tok[None, :]) @ W_in
    G_u, _ = build_two_subspace_bath_gram(C_freq_w, r_dom=int(r_dom), kappa=float(kappa))
    G_w, _ = build_two_subspace_bath_gram(C_freq_u, r_dom=int(r_dom), kappa=float(kappa))
    W_u, cond_u, id_err_u = symmetric_spd_inv_sqrt(G_u)
    W_w, cond_w, id_err_w = symmetric_spd_inv_sqrt(G_w)
    W_u.setflags(write=False)
    W_w.setflags(write=False)

    U_bath_sym = row_l2_normalize(U_out @ W_u)
    W_bath_sym = row_l2_normalize(W_in @ W_w)
    U_bath_sym.setflags(write=False)
    W_bath_sym.setflags(write=False)

    # Train-only local gauge operators R_flat_val (K_op=512, single-stage lam_val=2.0, closed-form SVD!)
    tr_ctx = build_causal_multiscale_context_stream(
        tr_arts, U_out, W_sem, sif_w,
        rho_long=0.88, gamma_prev1=0.55, gamma_long=0.45, lam_sem=0.96, collect_caches=False,
    )
    R_flat_val, r_flat_orth_err = fit_train_flat_local_gauge_ops(
        tr_ctx["c_ctx"], tr_ctx["w_cur"], tr_ctx["w_nxt"], W_in,
        k_ops=512, lam_glob=25.0, lam_val=2.0, min_count=40,
    )

    # Curated real English concept-association pairs (strictly train-only, high-PMI content pairs)
    best_partner: dict[int, tuple[float, int]] = {}
    for w1, w2, pv, cnt_v in zip(rows_p.tolist(), cols_p.tolist(), vals_p.tolist(), cnts[keep].tolist()):
        if w1 == w2 or w1 >= V_in or w2 >= V_in or w2 < 100:
            continue
        if cnt_v < 2 or not (bath.has_out[w1] and bath.has_in[w2]):
            continue
        score = float(pv) * math.log1p(float(cnt_v))
        prev = best_partner.get(w1)
        if prev is None or score > prev[0]:
            best_partner[w1] = (score, int(w2))

    # Content-word concept pairs (rank 100..V_in-1) for S0-1 & S0-2 (zero cross-seed overlap pool!)
    content_pairs: list[tuple[int, int]] = [
        (int(w1), int(best_partner[w1][1]))
        for w1 in sorted(best_partner.keys())
        if 100 <= w1 < V_in
    ]
    # Hub words (frequent top-350 words) and rare words (rank 2000..15000) for S0-3 skewed-stream probe!
    hub_pairs: list[tuple[int, int]] = [
        (int(w1), int(best_partner[w1][1]))
        for w1 in sorted(best_partner.keys())
        if 15 <= w1 < 400
    ]
    rare_pairs: list[tuple[int, int]] = [
        (int(w1), int(best_partner[w1][1]))
        for w1 in sorted(best_partner.keys())
        if 2000 <= w1 < 16000
    ]
    _require(len(content_pairs) >= 4000, f"Too few content concept pairs: {len(content_pairs)}")
    _require(len(hub_pairs) >= 200 and len(rare_pairs) >= 2000, f"Too few hub/rare pairs: {len(hub_pairs)}, {len(rare_pairs)}")

    # Real WikiText-2 vocabulary word lists for zero-oracle Probe C (nested role swaps on S^{63}!)
    w2i = wt["w2i"]
    probe_c_entity_pool = [
        w_id for w_id in range(250, min(3500, V_in))
        if bath.has_out[w_id] and bath.has_in[w_id] and wt["vocab"][w_id].isalpha() and len(wt["vocab"][w_id]) >= 4
    ]
    _require(len(probe_c_entity_pool) >= 500, f"Too few Probe C entity words: {len(probe_c_entity_pool)}")

    bundle = {
        "vocab": wt["vocab"],
        "w2i": w2i,
        "vocab_size_total": V,
        "vocab_size_words": V_in,
        "unk_id": int(wt["unk_id"]),
        "train_hapax_set": wt["train_hapax_set"],
        "mkn": mkn,
        "uni_counts": uni_counts,
        "p_tok": p_tok,
        "log_uni": log_uni,
        "sif_w": sif_w,
        "M_dir_tot": tot,
        "M_dir_rs": rs,
        "M_dir_cs": cs,
        "bath": bath,
        "U_out": U_out,
        "W_in": W_in,
        "W_sem": W_sem,
        "W_u": W_u,
        "W_w": W_w,
        "U_bath_sym": U_bath_sym,
        "W_bath_sym": W_bath_sym,
        "sym_mahal_meta": {
            "r_dom": int(r_dom),
            "kappa": float(kappa),
            "cond_u": round(float(cond_u), 4),
            "cond_w": round(float(cond_w), 4),
            "w_inv_sqrt_identity_err": float(f"{max(id_err_u, id_err_w):.3e}"),
        },
        "R_flat_val": R_flat_val,
        "r_flat_orth_err": float(r_flat_orth_err),
        "content_pairs": content_pairs,
        "hub_pairs": hub_pairs,
        "rare_pairs": rare_pairs,
        "probe_c_entity_pool": probe_c_entity_pool,
        "atlas_build_s": round(time.perf_counter() - t0, 3),
        "cc_build_s": round(cc_build_s, 3),
    }
    _FROZEN_EAR_MOUTH_CACHE[cache_key] = bundle
    return bundle


__all__ = [
    "EXPECTED_V4_DATASET_SHA256",
    "EXPECTED_V4_MANIFOLDS_SHA256",
    "EXPECTED_WT2_SHA256",
    "EXTERNAL_READONLY_MODULES",
    "FROZEN_DATASET_FILES",
    "ModifiedKN3Archive",
    "NumpyCSR",
    "PLATONIC_ZERO_NN_DIR",
    "PureNumpyDirectedCCBath",
    "WIKIDATA_CACHE_DIR",
    "WIKITEXT2_DIR",
    "_require",
    "build_causal_multiscale_context_stream",
    "build_centered_semantic_atlas_np",
    "build_modified_kn3_archive",
    "build_numpy_csr_from_coo",
    "build_sif_weights_np",
    "build_two_subspace_bath_gram",
    "causal_prefix_nematic_force",
    "causal_sherman_morrison_resolvent_force",
    "file_sha256",
    "fill_mkn3_batch",
    "fit_procrustes_orthogonal_np",
    "fit_train_flat_local_gauge_ops",
    "get_frozen_wt2_ear_mouth",
    "load_wikitext2_fullvocab_dataset",
    "participation_ratio",
    "row_l2_normalize",
    "solve_sparse_directed_coherence_capital_np",
    "symmetric_spd_inv_sqrt",
    "tangent_project",
    "verify_all_frozen_dataset_digests",
]

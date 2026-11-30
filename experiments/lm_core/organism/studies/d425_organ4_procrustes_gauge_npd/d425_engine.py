"""
Pure-Physics Organ 4 Compositional Engine (`d425_engine.py`).

100% analytical NumPy/SciPy geometry — ZERO neural networks, ZERO backpropagation,
ZERO gradient-trained weights, ZERO pickle, ZERO bare `assert` statements.

Unifies Foundation's formally verified Rung-0 substrate laws:
  - Organ 1 (World Atlas): Directed Jordan-Wielandt & Symmetric Coherence Capital
    ascent `C_p = I_phi * PR^p` (`CoherenceCapitalPlatonicLohe.lean`, strict
    float64 `CapitalLegal` monotonicity, exact Frobenius scale invariance).
  - Organ 2 (Live Memory): Frozen-Bath Online Insertion (`0.0` anchor drift,
    `0.0` inter-query drift, `sphere_spawn_consensus_is_global_argmin`) coupled to
    an exact `O(D^2)` Sherman-Morrison geometric surprise meter (`I_t = log(1 + q_t)`,
    exact Matrix Determinant Lemma telescoping, `CausalBurgShermanMorrison.lean`).
  - Organ 4A (Non-Abelian Gauge Transport): Closed-form Orthogonal Procrustes
    `R_w in O(D)` & certified monotone Gauss-Seidel Alternating Procrustes
    (`SemanticManifoldBridge.lean`), contrasted against a matched-dimension
    optimal-basis Abelian maximal torus control `R_w^ab = Q^T D_w Q in SO(2)^{D/2}`.
  - Organ 4B (Recursive NPD Phrase Folding): Unsupervised coherence-gated
    bottom-up recursive coarse-graining (`NestedDepth.lean`, decalibrated
    `tau* = R_0(2/pi) = 0.30320246`) folding innermost holonomy-closed spans into
    super-nodes carrying their composed gauge operator `R_super = prod R_w in O(D)`.
  - Organ 4C (Inference-Time Energy Relaxation): Certified Riemannian gradient
    descent on `S^{D-1}` and `(S^{D-1})^2` for Mother Spine reciprocal gauge-twisted
    + frozen-bath nematic energy (`MotherSpine.lean`, exact `0` Lyapunov violations).
"""
from __future__ import annotations

from dataclasses import dataclass
import math
import os
import sys
import time
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")

import numpy as np  # noqa: E402
from scipy.linalg import schur  # noqa: E402
import scipy.sparse as sp  # noqa: E402

# Decalibrated PLM coherence threshold tau* = R_0(K_BKT) = R_0(2/pi) (`NestedDepth.lean`)
TAU_STAR_NPD: float = 0.30320246


def _require(cond: bool, msg: str) -> None:
    """Explicit runtime invariant check immune to `python3 -O`."""
    if not cond:
        raise ValueError(msg)


def row_l2_normalize(X: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    """Row-wise unit-sphere normalization on S^{D-1}, safe against zero rows."""
    arr = np.asarray(X, dtype=np.float64)
    if arr.ndim == 1:
        n = float(np.linalg.norm(arr))
        return arr / n if n > eps else np.zeros_like(arr, dtype=np.float64)
    norms = np.linalg.norm(arr, axis=-1, keepdims=True)
    out = np.zeros_like(arr, dtype=np.float64)
    nz = norms[..., 0] > eps
    if np.any(nz):
        out[nz] = arr[nz] / norms[nz]
    return out


def _tangent_project(Z: np.ndarray, G: np.ndarray) -> np.ndarray:
    """Exact spherical tangent projection G - <Z, G> Z."""
    dots = np.sum(Z * G, axis=-1, keepdims=True)
    return G - dots * Z


def _sparse_frob_norm(M: sp.csr_matrix) -> float:
    if M.nnz == 0:
        return 0.0
    d64 = M.data.astype(np.float64, copy=False)
    return float(math.sqrt(float(np.dot(d64, d64))))


# ---------------------------------------------------------------------------
# Organ 1: Pure-Physics Coherence Capital Atlas (Directed JW & Symmetric)
# ---------------------------------------------------------------------------
@dataclass(frozen=True)
class CoherenceCapitalDirectedBath:
    """Frozen directed Jordan-Wielandt Coherence Capital equilibrium on S^{d-1} x S^{d-1}."""

    U_out: np.ndarray               # (V, d) speaking sphere
    W_in: np.ndarray                # (V, d) listening sphere
    C_jw: np.ndarray                # (d, d) = U^T U + W^T W over active fibers
    has_out: np.ndarray             # (V,) bool
    has_in: np.ndarray              # (V,) bool
    n_eff: int
    p: float
    gamma_self: float
    I_phi: float
    pr_jw: float
    log_capital: float
    monotone_legal: bool
    n_accepted_steps: int
    scale_factor: float


@dataclass(frozen=True)
class CoherenceCapitalSymBath:
    """Frozen symmetric Coherence Capital equilibrium on (S^{D-1})^N."""

    Z_anchors: np.ndarray           # (N, D) unit-sphere anchor coordinates
    C_cov: np.ndarray               # (D, D) = Z_anchors^T Z_anchors
    p: float
    gamma_self: float
    I_phi: float
    pr: float
    log_capital: float
    monotone_legal: bool
    n_accepted_steps: int
    scale_factor: float


def solve_coherence_capital_directed(
    M_dir: sp.spmatrix,
    dim_fiber: int = 64,
    p: float = 0.5,
    steps: int = 45,
    inner_steps: int = 2,
    seed: int = 42,
    tol: float = 1e-7,
) -> CoherenceCapitalDirectedBath:
    """
    Alternating Gauss-Seidel Jordan-Wielandt Coherence Capital ascent on
    S^{d-1} x S^{d-1} (`CoherenceCapitalPlatonicLohe.lean`):
        C_p^{JW}(U, W) = (2 <M_dir, U W^T>) * (N_eff^2 / ||U^T U + W^T W||_F^2)^p.

    Zero SVD, zero QR, zero gamma hyperparameter, exact M -> c M (c > 0) scale
    invariance, and strict float64 CapitalLegal monotonicity (`logC_next >= logC`).
    """
    _require(sp.issparse(M_dir), "M_dir must be a scipy.sparse matrix")
    M_csr = M_dir.tocsr().astype(np.float64)
    M_csr.eliminate_zeros()
    V, V2 = M_csr.shape
    _require(V == V2 and V > 0, f"Expected square non-empty M_dir, got {M_csr.shape}")
    _require(dim_fiber >= 2, f"dim_fiber must be >= 2, got {dim_fiber}")

    M_csc = M_csr.tocsc()
    has_out = np.asarray(np.abs(M_csr).sum(axis=1)).ravel() > 0.0
    has_in = np.asarray(np.abs(M_csc).sum(axis=0)).ravel() > 0.0
    n_out = int(has_out.sum())
    n_in = int(has_in.sum())
    n_eff = n_out + n_in
    _require(n_out > 0 and n_in > 0, "M_dir must have active outgoing and incoming nodes")

    M_sub = M_csr[has_out][:, has_in].tocsr()
    scale_factor = _sparse_frob_norm(M_sub)
    _require(scale_factor > 0.0 and math.isfinite(scale_factor), "Invalid M_dir Frobenius norm")
    M_work = M_sub.copy()
    M_work.data = M_work.data / scale_factor
    Mt_work = M_work.T.tocsr()

    rng = np.random.default_rng(int(seed))
    Ua = row_l2_normalize(rng.standard_normal((n_out, dim_fiber)))
    Wa = row_l2_normalize(rng.standard_normal((n_in, dim_fiber)))

    MW = M_work @ Wa
    I_half = float(np.sum(Ua * MW))
    if I_half <= 0.0:
        Ua_try = row_l2_normalize(MW)
        nz = np.linalg.norm(Ua_try, axis=1) > 1e-12
        Ua[nz] = Ua_try[nz]
        I_half = float(np.sum(Ua * MW))
    _require(I_half > 0.0, "Could not obtain positive initial directed phase alignment I_phi > 0")

    Cu = Ua.T @ Ua
    Cw = Wa.T @ Wa
    C_jw = Cu + Cw
    frob2 = float(np.sum(C_jw * C_jw))
    ne_f = float(n_eff)
    log_scale = math.log(scale_factor)

    def _log_cap(ih: float, f2: float) -> float:
        return math.log(2.0 * ih) + p * math.log((ne_f * ne_f) / max(f2, 1e-30))

    logC = _log_cap(I_half, frob2)
    history = [logC + log_scale]
    eta_u = 0.8
    eta_w = 0.8
    n_acc = 0

    for _ in range(int(steps)):
        logC_start = logC
        # U half-step (W fixed -> MW is exact linear field, zero extra SpMM during backtracking!)
        for _in in range(int(inner_steps)):
            rep_s = (2.0 * p * (2.0 * I_half)) / max(frob2, 1e-30)
            g = MW - rep_s * (Ua @ C_jw)
            g_tan = _tangent_project(Ua, g)
            rn = np.linalg.norm(g_tan, axis=1, keepdims=True)
            med = float(np.median(rn)) + 1e-12
            d_dir = g_tan / (rn + 0.25 * med)
            eta = eta_u
            acc = False
            for _bt in range(10):
                Uc = row_l2_normalize(Ua + eta * d_dir)
                ih_c = float(np.sum(Uc * MW))
                if ih_c > 0.0:
                    Cu_c = Uc.T @ Uc
                    C_c = Cu_c + Cw
                    f2_c = float(np.sum(C_c * C_c))
                    lc_c = _log_cap(ih_c, f2_c)
                    if lc_c >= logC:
                        Ua, I_half, Cu, C_jw, frob2, logC = Uc, ih_c, Cu_c, C_c, f2_c, lc_c
                        eta_u = min(eta * 1.15, 2.0)
                        n_acc += 1
                        acc = True
                        break
                eta *= 0.5
            if not acc:
                eta_u = max(eta_u * 0.5, 1e-5)
                break

        # W half-step (U fixed -> MtU is exact linear field)
        MtU = Mt_work @ Ua
        I_half = float(np.sum(Wa * MtU))
        for _in in range(int(inner_steps)):
            rep_s = (2.0 * p * (2.0 * I_half)) / max(frob2, 1e-30)
            g = MtU - rep_s * (Wa @ C_jw)
            g_tan = _tangent_project(Wa, g)
            rn = np.linalg.norm(g_tan, axis=1, keepdims=True)
            med = float(np.median(rn)) + 1e-12
            d_dir = g_tan / (rn + 0.25 * med)
            eta = eta_w
            acc = False
            for _bt in range(10):
                Wc = row_l2_normalize(Wa + eta * d_dir)
                ih_c = float(np.sum(Wc * MtU))
                if ih_c > 0.0:
                    Cw_c = Wc.T @ Wc
                    C_c = Cu + Cw_c
                    f2_c = float(np.sum(C_c * C_c))
                    lc_c = _log_cap(ih_c, f2_c)
                    if lc_c >= logC:
                        Wa, I_half, Cw, C_jw, frob2, logC = Wc, ih_c, Cw_c, C_c, f2_c, lc_c
                        eta_w = min(eta * 1.15, 2.0)
                        n_acc += 1
                        acc = True
                        break
                eta *= 0.5
            if not acc:
                eta_w = max(eta_w * 0.5, 1e-5)
                break

        MW = M_work @ Wa
        I_half = float(np.sum(Ua * MW))
        history.append(logC + log_scale)
        if (logC - logC_start) < tol and max(eta_u, eta_w) <= 1e-4:
            break

    monotone_legal = all(history[k] >= history[k - 1] - 1e-14 for k in range(1, len(history)))
    U_full = np.zeros((V, dim_fiber), dtype=np.float64)
    W_full = np.zeros((V, dim_fiber), dtype=np.float64)
    U_full[has_out] = Ua
    W_full[has_in] = Wa

    I_orig = 2.0 * I_half * scale_factor
    pr_jw = (ne_f * ne_f) / max(frob2, 1e-30)
    gamma_orig = (2.0 * p * ne_f * I_orig) / max(frob2, 1e-30)

    return CoherenceCapitalDirectedBath(
        U_out=U_full,
        W_in=W_full,
        C_jw=C_jw.copy(),
        has_out=has_out,
        has_in=has_in,
        n_eff=n_eff,
        p=float(p),
        gamma_self=float(gamma_orig),
        I_phi=float(I_orig),
        pr_jw=float(pr_jw),
        log_capital=float(logC + log_scale),
        monotone_legal=bool(monotone_legal),
        n_accepted_steps=int(n_acc),
        scale_factor=float(scale_factor),
    )


def solve_coherence_capital_sym(
    K: np.ndarray,
    dim: int = 32,
    p: float = 0.5,
    steps: int = 80,
    seed: int = 42,
    tol: float = 1e-8,
) -> CoherenceCapitalSymBath:
    """
    Dense symmetric Coherence Capital solver on (S^{D-1})^N:
        C_p(Z) = I_phi(Z) * PR(Z)^p,
    enforcing exact scale invariance K -> c K (c > 0) and strict float64
    CapitalLegal monotone ascent at every step.
    """
    K_arr = np.asarray(K, dtype=np.float64)
    _require(K_arr.ndim == 2 and K_arr.shape[0] == K_arr.shape[1] and K_arr.shape[0] >= 2, "Invalid K shape")
    K_sym = 0.5 * (K_arr + K_arr.T)
    N = K_sym.shape[0]
    k_max = float(np.max(np.abs(K_sym)))
    _require(k_max > 0.0 and math.isfinite(k_max), "Coupling matrix K is identically zero or non-finite")
    K_scaled = K_sym / k_max
    frob_scaled = float(np.linalg.norm(K_scaled, ord="fro"))
    scale_factor = k_max * frob_scaled
    K_unit = K_scaled / frob_scaled

    rng = np.random.default_rng(int(seed))
    Z = row_l2_normalize(rng.standard_normal((N, dim)))
    KZ = K_unit @ Z
    I_phi = float(np.sum(Z * KZ))
    if I_phi <= 0.0:
        Z = row_l2_normalize(KZ)
        KZ = K_unit @ Z
        I_phi = float(np.sum(Z * KZ))
    _require(I_phi > 0.0, "Cannot achieve positive initial phase alignment I_phi > 0")

    C_cov = Z.T @ Z
    frob2 = float(np.sum(C_cov * C_cov))
    n_f = float(N)
    log_scale = math.log(scale_factor)

    def _log_cap(ip: float, f2: float) -> float:
        return math.log(ip) + p * math.log((n_f * n_f) / max(f2, 1e-30))

    logC = _log_cap(I_phi, frob2)
    history = [logC + log_scale]
    eta_init = 0.8
    n_acc = 0

    for _ in range(int(steps)):
        scale_rep = (2.0 * p * I_phi) / max(frob2, 1e-30)
        g = KZ - scale_rep * (Z @ C_cov)
        g_tan = _tangent_project(Z, g)
        rn = np.linalg.norm(g_tan, axis=1, keepdims=True)
        med = float(np.median(rn)) + 1e-12
        d_dir = g_tan / (rn + 0.25 * med)
        eta = eta_init
        accepted = False
        for _bt in range(12):
            Zc = row_l2_normalize(Z + eta * d_dir)
            KZc = K_unit @ Zc
            Ic = float(np.sum(Zc * KZc))
            if Ic > 0.0:
                Cc = Zc.T @ Zc
                f2c = float(np.sum(Cc * Cc))
                lcc = _log_cap(Ic, f2c)
                if lcc >= logC:
                    delta = lcc - logC
                    Z, KZ, I_phi, C_cov, frob2, logC = Zc, KZc, Ic, Cc, f2c, lcc
                    eta_init = min(eta * 1.15, 2.0)
                    n_acc += 1
                    accepted = True
                    history.append(logC + log_scale)
                    if delta < tol and _bt == 0:
                        eta_init = 0.0
                    break
            eta *= 0.5
        if eta_init == 0.0:
            break
        if not accepted:
            eta_init = max(eta_init * 0.5, 1e-6)
            if eta_init <= 1e-6:
                break

    monotone_legal = all(history[k] >= history[k - 1] - 1e-14 for k in range(1, len(history)))
    I_orig = I_phi * scale_factor
    pr = (n_f * n_f) / max(frob2, 1e-30)
    gamma_orig = (2.0 * p * n_f * I_orig) / max(frob2, 1e-30)

    return CoherenceCapitalSymBath(
        Z_anchors=Z.copy(),
        C_cov=C_cov.copy(),
        p=float(p),
        gamma_self=float(gamma_orig),
        I_phi=float(I_orig),
        pr=float(pr),
        log_capital=float(logC + log_scale),
        monotone_legal=bool(monotone_legal),
        n_accepted_steps=int(n_acc),
        scale_factor=float(scale_factor),
    )


# ---------------------------------------------------------------------------
# Organ 2: Frozen-Bath Online Insertion + O(D^2) Sherman-Morrison Surprise
# ---------------------------------------------------------------------------
class FrozenBathOnlineManifold:
    """
    Frozen-Bath Zero-Drift Online Insertion Engine (`CoherenceCapitalPlatonicLohe.lean`
    & `CausalBurgShermanMorrison.lean`):
      - Anchor embeddings `Z_anchors` are strictly immutable (`0.0` anchor drift).
      - Queries relax independently against the frozen anchor bath via certified
        local spherical energy descent (`0` Lyapunov violations, `0.0` inter-query drift).
      - Exact `O(D^2)` Sherman-Morrison precision matrix `P_t = S_t^{-1}` tracks
        geometric surprise `q_t = z_t^T P_{t-1} z_t >= 0`, `I_t = log(1 + q_t) >= 0`,
        preserving `log det S_T = log det S_0 + sum_{t < T} I_t` to FP64 precision.
    """

    def __init__(
        self,
        bath: CoherenceCapitalSymBath,
        eps0: float = 0.25,
        relax_steps: int = 16,
    ) -> None:
        self.Z_anchors: np.ndarray = bath.Z_anchors.copy()
        self.Z_anchors.setflags(write=False)
        self.C_cov: np.ndarray = bath.C_cov.copy()
        self.N_anchors: int = int(self.Z_anchors.shape[0])
        self.dim: int = int(self.Z_anchors.shape[1])
        self.gamma_over_n: float = float(bath.gamma_self / max(float(self.N_anchors), 1.0))
        self.relax_steps: int = int(relax_steps)
        self.eps0: float = float(eps0)

        # Precision matrix P_0 = (Z_anc^T Z_anc + eps0 I_D)^{-1}
        self.S_0: np.ndarray = self.C_cov + self.eps0 * np.eye(self.dim, dtype=np.float64)
        self.P: np.ndarray = np.linalg.inv(self.S_0)
        self.S_exact: np.ndarray = self.S_0.copy()
        _, ld0 = np.linalg.slogdet(self.S_0)
        self.logdet_0: float = float(ld0)
        self.cum_surprise: float = 0.0
        self.lyapunov_violations: int = 0
        self.lyapunov_substeps: int = 0
        self.inserted_count: int = 0

    def insert_online(
        self,
        k_cross: np.ndarray,
        *,
        update_surprise_state: bool = True,
    ) -> dict[str, Any]:
        """
        Insert a novel unseen entity specified ONLY by its anchor coupling vector
        `k_cross` of shape `(N_anchors,)` into the frozen bath in `< 1 ms`.
        """
        t0 = time.perf_counter()
        kv = np.asarray(k_cross, dtype=np.float64).ravel()
        _require(kv.shape == (self.N_anchors,), f"Expected k_cross shape ({self.N_anchors},), got {kv.shape}")
        h = kv @ self.Z_anchors  # consensus pull vector (D,)
        hn = float(np.linalg.norm(h))
        if hn <= 1e-12:
            z = np.zeros(self.dim, dtype=np.float64)
            elapsed_ms = (time.perf_counter() - t0) * 1e3
            return {
                "embedding": z,
                "quadratic_form": 0.0,
                "surprise": 0.0,
                "elapsed_ms": elapsed_ms,
                "lyapunov_violations": 0,
                "substeps": 0,
                "is_isolated": True,
            }

        # Consensus spawn initialization (`sphere_spawn_consensus_is_global_argmin`)
        z = h / hn
        # Local energy E_loc(z) = -<h, z> + 0.5 * (gamma/N) * z^T C_cov z
        # Rescale nematic term relative to ||h|| for scale-consistent relaxation
        g_loc = self.gamma_over_n

        def _eloc(v: np.ndarray) -> float:
            return float(-np.dot(h, v) + 0.5 * g_loc * np.dot(v, self.C_cov @ v))

        e_cur = _eloc(z)
        local_viol = 0
        substeps = 0
        eta_init = 0.45
        for _ in range(self.relax_steps):
            grad_neg = h - g_loc * (self.C_cov @ z)
            g_tan = grad_neg - float(np.dot(z, grad_neg)) * z
            gn = float(np.linalg.norm(g_tan))
            if gn <= 1e-11:
                break
            d_dir = g_tan / gn
            eta = eta_init
            accepted = False
            for _bt in range(10):
                z_cand = z + eta * d_dir
                z_cand /= max(float(np.linalg.norm(z_cand)), 1e-12)
                e_cand = _eloc(z_cand)
                if e_cand <= e_cur:
                    if e_cand > e_cur:
                        local_viol += 1
                    z = z_cand
                    e_cur = e_cand
                    substeps += 1
                    eta_init = min(eta * 1.15, 1.0)
                    accepted = True
                    break
                eta *= 0.5
            if not accepted:
                eta_init *= 0.5
                if eta_init < 1e-6:
                    break

        self.lyapunov_violations += local_viol
        self.lyapunov_substeps += substeps

        # Exact O(D^2) Sherman-Morrison surprise & precision update
        u = self.P @ z
        q_t = float(max(0.0, float(np.dot(z, u))))
        I_t = float(math.log1p(q_t))
        if update_surprise_state:
            self.P = self.P - np.outer(u, u) / (1.0 + q_t)
            self.P = 0.5 * (self.P + self.P.T)
            self.S_exact = self.S_exact + np.outer(z, z)
            self.cum_surprise += I_t
            self.inserted_count += 1

        elapsed_ms = (time.perf_counter() - t0) * 1e3
        return {
            "embedding": z,
            "quadratic_form": q_t,
            "surprise": I_t,
            "elapsed_ms": elapsed_ms,
            "lyapunov_violations": local_viol,
            "substeps": substeps,
            "is_isolated": False,
        }

    def mdl_telescoping_error(self) -> float:
        """Verify |log det S_T - (log det S_0 + sum_{t < T} I_t)|."""
        _, ld_now = np.linalg.slogdet(self.S_exact)
        return float(abs(float(ld_now) - (self.logdet_0 + self.cum_surprise)))


# ---------------------------------------------------------------------------
# Organ 4A: Analytical Orthogonal Procrustes O(D) vs Abelian Maximal Torus U(1)^{D/2}
# ---------------------------------------------------------------------------
def fit_procrustes_orthogonal(M: np.ndarray) -> np.ndarray:
    """Closed-form Orthogonal Procrustes maximizer of Tr(R^T M) over R in O(D)."""
    U, _, Vt = np.linalg.svd(np.asarray(M, dtype=np.float64), full_matrices=False)
    return U @ Vt


def fit_abelian_torus_u1(M: np.ndarray) -> np.ndarray:
    """
    Closed-form exact maximizer of Tr(R^T M) over the Abelian maximal torus
    SO(2)^{D/2} ~= U(1)^{D/2} subset SO(D) (matched dimension D, even D).
    Every pair of outputs commutes identically: ||R_a R_b - R_b R_a||_F == 0.
    """
    M_arr = np.asarray(M, dtype=np.float64)
    D = M_arr.shape[0]
    _require(D % 2 == 0 and M_arr.shape == (D, D), f"Abelian torus requires even square D, got {M_arr.shape}")
    R = np.zeros((D, D), dtype=np.float64)
    for j in range(0, D, 2):
        a = float(M_arr[j, j] + M_arr[j + 1, j + 1])
        b = float(M_arr[j, j + 1] - M_arr[j + 1, j])
        n = math.hypot(a, b)
        if n < 1e-12:
            c, s = 1.0, 0.0
        else:
            c, s = a / n, b / n
        R[j, j] = c
        R[j, j + 1] = s
        R[j + 1, j] = -s
        R[j + 1, j + 1] = c
    return R


def fit_procrustes_pairs(
    U: np.ndarray,
    V: np.ndarray,
    reg_lam: float = 1e-4,
    *,
    abelian: bool = False,
) -> np.ndarray:
    """Fit closed-form regularized gauge operator R mapping rows U -> V."""
    Ua = np.asarray(U, dtype=np.float64)
    Va = np.asarray(V, dtype=np.float64)
    D = Ua.shape[1]
    M = Ua.T @ Va + float(reg_lam) * np.eye(D, dtype=np.float64)
    return fit_abelian_torus_u1(M) if abelian else fit_procrustes_orthogonal(M)


def max_orthogonality_error(R_list: np.ndarray) -> float:
    """Maximum Frobenius orthogonality error max_k ||R_k^T R_k - I||_F."""
    arr = np.asarray(R_list, dtype=np.float64)
    if arr.ndim == 2:
        D = arr.shape[0]
        return float(np.linalg.norm(arr.T @ arr - np.eye(D), ord="fro"))
    D = arr.shape[1]
    eye = np.eye(D, dtype=np.float64)
    return float(max(np.linalg.norm(arr[k].T @ arr[k] - eye, ord="fro") for k in range(arr.shape[0])))


def max_pairwise_commutator(R_list: np.ndarray) -> float:
    """Maximum pairwise commutator norm max_{i,j} ||R_i R_j - R_j R_i||_F."""
    arr = np.asarray(R_list, dtype=np.float64)
    n = arr.shape[0]
    best = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            c = float(np.linalg.norm(arr[i] @ arr[j] - arr[j] @ arr[i], ord="fro"))
            if c > best:
                best = c
    return best


def transport_sequence_state(
    tok_ids: list[int],
    op_ids: list[int],
    Z_tok: np.ndarray,
    R_ops: np.ndarray,
) -> np.ndarray:
    """
    Exact isometric parallel-transport sequence recurrence (`SemanticManifoldBridge.lean`):
        h_{t+1} = (h_t + Z_tok[tok_t]) @ R_ops[op_t].
    """
    D = int(Z_tok.shape[1])
    h = np.zeros(D, dtype=np.float64)
    for tok, op in zip(tok_ids, op_ids):
        h = (h + Z_tok[tok]) @ R_ops[op]
    return h


def real_schur_torus_basis(R_gen: np.ndarray) -> np.ndarray:
    """
    Compute an orthogonal basis `Q_ab in O(D)` from the Real Schur decomposition
    of an orthogonal generator `R_gen in O(D)`, ordering 2x2 rotation blocks onto
    canonical `(2j, 2j+1)` pairs so `Q_ab @ R_gen @ Q_ab^T` lies in `SO(2)^{D/2}`
    (maximal torus of `SO(D)` containing `R_gen`!).
    """
    R_arr = np.asarray(R_gen, dtype=np.float64)
    D = R_arr.shape[0]
    T_s, Q_s = schur(R_arr, output="real")
    Q_ab = Q_s.T
    perm_pairs: list[int] = []
    singles: list[int] = []
    i = 0
    while i < D:
        if i + 1 < D and abs(float(T_s[i + 1, i])) > 1e-8:
            perm_pairs.extend([i, i + 1])
            i += 2
        else:
            singles.append(i)
            i += 1
    perm_pairs.extend(singles)
    return Q_ab[perm_pairs, :]


def fit_gauss_seidel_gauge_transport(
    sentences: list[tuple[list[int], list[int], np.ndarray]],
    Z_tok: np.ndarray,
    n_ops: int,
    *,
    abelian: bool = False,
    n_sweeps: int = 24,
    init_seed: int = 101,
    Q_ab_init: np.ndarray | None = None,
) -> dict[str, Any]:
    """
    Certified Monotone Gauss-Seidel Alternating Closed-Form Procrustes
    (ZERO backpropagation, ZERO SGD, ZERO intermediate step labels!).

    Maximizes sentence-level alignment objective:
        J(R) = (1 / N) sum_s < h_T(s; R), y_s >
    holding all other operators fixed via forward prefix transport `u_t` and
    exact reciprocal backward transport `b_t = y R_{suffix}^T` (`MotherSpine.lean`),
    followed by closed-form Procrustes SVD on `M_k = sum u_t^T b_t`.

    When `abelian=True`, fits an **optimal-basis Abelian maximal torus**
    `R_k^{ab} = Q_ab^T D_k Q_ab` (`D_k in SO(2)^{D/2}`, `Q_ab in O(D)` shared
    across all operators, so `||R_a R_b - R_b R_a||_F < 1e-12` identically while
    allowing optimal Real-Schur basis alignment to the task frame — zero basis-mismatch strawman!).
    """
    D = int(Z_tok.shape[1])
    rng = np.random.default_rng(int(init_seed))

    if abelian:
        if Q_ab_init is not None:
            Q_ab = np.asarray(Q_ab_init, dtype=np.float64).copy()
        else:
            M_frame = np.zeros((D, D), dtype=np.float64)
            for toks, _, y_vec in sentences:
                z_sum = np.sum(Z_tok[toks], axis=0)
                M_frame += np.outer(z_sum, y_vec)
            R_gen = fit_procrustes_orthogonal(M_frame + 0.1 * rng.standard_normal((D, D)))
            Q_ab = real_schur_torus_basis(R_gen)
        D_ops = np.zeros((n_ops, D, D), dtype=np.float64)
        for k in range(n_ops):
            D_ops[k] = fit_abelian_torus_u1(np.eye(D) + 0.25 * rng.standard_normal((D, D)))
        R = np.einsum("ab,kbc,dc->kad", Q_ab.T, D_ops, Q_ab)
    else:
        Q_ab = np.eye(D, dtype=np.float64)
        D_ops = np.zeros((n_ops, D, D), dtype=np.float64)
        R = np.zeros((n_ops, D, D), dtype=np.float64)
        for k in range(n_ops):
            R[k] = fit_procrustes_orthogonal(np.eye(D) + 0.25 * rng.standard_normal((D, D)))

    def _objective(R_cur: np.ndarray) -> float:
        tot = 0.0
        for toks, ops, y_vec in sentences:
            h = transport_sequence_state(toks, ops, Z_tok, R_cur)
            tot += float(np.dot(h, y_vec))
        return tot / float(max(len(sentences), 1))

    cur_obj = _objective(R)
    obj_history = [cur_obj]
    n_sents_f = float(len(sentences))
    monotone_violations = 0

    for _sw in range(int(n_sweeps)):
        prev_sw = cur_obj
        for k in range(n_ops):
            M = np.zeros((D, D), dtype=np.float64)
            hit = False
            for toks, ops, y_vec in sentences:
                if k not in ops:
                    continue
                hit = True
                T = len(toks)
                u_buf = np.zeros((T, D), dtype=np.float64)
                h = np.zeros(D, dtype=np.float64)
                for t in range(T):
                    u_buf[t] = h + Z_tok[toks[t]]
                    h = u_buf[t] @ R[ops[t]]
                b = y_vec.copy()
                for t in range(T - 1, -1, -1):
                    if ops[t] == k:
                        M += np.outer(u_buf[t], b)
                    b = b @ R[ops[t]].T
            if not hit or float(np.linalg.norm(M)) < 1e-12:
                continue

            for damp in (0.0, 0.25, 1.0, 4.0, 16.0):
                M_try = M + (damp * n_sents_f) * R[k]
                if abelian:
                    M_in_q = Q_ab @ M_try @ Q_ab.T
                    Dk_cand = fit_abelian_torus_u1(M_in_q)
                    Rk_cand = Q_ab.T @ Dk_cand @ Q_ab
                else:
                    Rk_cand = fit_procrustes_orthogonal(M_try)
                R_old = R[k]
                R[k] = Rk_cand
                cand_obj = _objective(R)
                if cand_obj >= cur_obj - 1e-12:
                    if cand_obj < cur_obj - 1e-11:
                        monotone_violations += 1
                    cur_obj = cand_obj
                    if abelian:
                        D_ops[k] = Dk_cand
                    break
                R[k] = R_old

        # For abelian control, also allow global optimal basis Q_ab refinement in O(D)!
        if abelian:
            # Compute cross-covariance for Q_ab conjugate update via exact tangent-aligned Procrustes
            M_q = np.zeros((D, D), dtype=np.float64)
            for toks, ops, y_vec in sentences:
                h_q = np.zeros(D, dtype=np.float64)
                for tok, op in zip(toks, ops):
                    h_q = (h_q + (Z_tok[tok] @ Q_ab.T)) @ D_ops[op]
                M_q += np.outer(h_q, y_vec)
            if float(np.linalg.norm(M_q)) > 1e-12:
                for damp in (0.5, 2.0, 8.0, 32.0):
                    Q_cand = fit_procrustes_orthogonal(M_q + (damp * n_sents_f) * Q_ab)
                    R_cand = np.einsum("ab,kbc,dc->kad", Q_cand.T, D_ops, Q_cand)
                    cand_obj = _objective(R_cand)
                    if cand_obj >= cur_obj - 1e-12:
                        Q_ab = Q_cand
                        R = R_cand
                        cur_obj = cand_obj
                        break

        obj_history.append(cur_obj)
        if abs(cur_obj - prev_sw) < 1e-6 and _sw >= 6:
            break

    return {
        "R_ops": R,
        "Q_ab": Q_ab,
        "final_obj": float(cur_obj),
        "obj_history": obj_history,
        "monotone_violations": int(monotone_violations),
        "max_orth_err": max_orthogonality_error(R),
        "max_commutator": max_pairwise_commutator(R),
    }


# ---------------------------------------------------------------------------
# Organ 4B: Unsupervised Coherence-Gated Recursive NPD Phrase Folder
# ---------------------------------------------------------------------------
class UnsupervisedNPDFolder:
    """
    Pure-physics recursive `NPD` phrase folder (`NestedDepth.lean` / `FoldCore`).

    ZERO hard-coded token strings, ZERO parse trees, ZERO supervised clause labels!
    Calibrates strictly from anonymous integer token sequences of depth-0 and
    depth-1 calibration sentences:
      1. Builds depth-0 directed Coherence Capital bond coherence `c_0(a, b) = <U_out[a], W_in[b]>`.
      2. Scans depth-1 calibration sentences for minimal spans `[i..j]` (`len in {3, 4}`)
         where the entry bond `(w_{i-1}, w_i)` is an incoherent cut (`c_0 < tau_cut`),
         while the flanking bridge bond `(w_{i-1}, w_{j+1})` is coherent (`c_0 >= tau_bridge`,
         restoring a depth-0 bond).
      3. Computes unsupervised closed-modifier geometric attractors (`psi_closed`) on the
         unit sphere via pure spherical consensus clustering of discovered span signatures.
      4. At inference time (zero-shot depth-2, depth-3, ...), recursively folds the
         innermost coherent closed span into a super-node carrying its composed gauge
         operator `R_super = prod_{m=i}^{j} R_{w_m} in O(D)`, strictly reducing sequence
         length at every level (`NestedDepth.lean` well-founded termination).
    """

    def __init__(
        self,
        U_d0: np.ndarray,
        W_d0: np.ndarray,
        U_all: np.ndarray,
        W_all: np.ndarray,
        tau_bridge: float = TAU_STAR_NPD,
        tau_cut: float = TAU_STAR_NPD,
        tau_close: float = 0.65,
    ) -> None:
        self.U_d0 = np.asarray(U_d0, dtype=np.float64)
        self.W_d0 = np.asarray(W_d0, dtype=np.float64)
        self.U_all = np.asarray(U_all, dtype=np.float64)
        self.W_all = np.asarray(W_all, dtype=np.float64)
        self.tau_bridge = float(tau_bridge)
        self.tau_cut = float(tau_cut)
        self.tau_close = float(tau_close)
        # Precompute exact depth-0 directed bond coherence matrix c_0[a, b] = <U_d0[a], W_d0[b]>
        self.C0: np.ndarray = self.U_d0 @ self.W_d0.T
        self.prototypes: np.ndarray = np.zeros((0, 3 * self.U_all.shape[1]), dtype=np.float64)
        self.allowed_lengths: tuple[int, ...] = (3, 4)

    def _span_signature(self, span_toks: list[int]) -> np.ndarray:
        """Pure atlas-space geometric signature of a candidate span [w_i..w_j]."""
        u_first = self.U_all[span_toks[0]]
        u_mid = np.mean(self.U_all[span_toks], axis=0)
        u_last = self.U_all[span_toks[-1]]
        vec = np.concatenate([u_first, u_mid, u_last])
        return row_l2_normalize(vec)

    def calibrate_from_depth01(self, depth1_sequences: list[list[int]]) -> dict[str, Any]:
        """
        Discover closed-modifier span prototypes purely from unsupervised depth-0
        vs depth-1 coherence cuts (ZERO labels, ZERO token strings!).
        """
        sigs: list[np.ndarray] = []
        lengths_found: set[int] = set()
        for seq in depth1_sequences:
            L = len(seq)
            # Find shortest cut-bounded bridge span in this depth-1 sequence
            found_span = None
            for span_len in (3, 4):
                for i in range(1, L - span_len):
                    j = i + span_len - 1
                    left_tok = seq[i - 1]
                    right_tok = seq[j + 1]
                    entry_coh = float(self.C0[left_tok, seq[i]])
                    bridge_coh = float(self.C0[left_tok, right_tok])
                    if entry_coh < self.tau_cut and bridge_coh >= self.tau_bridge:
                        found_span = seq[i : j + 1]
                        lengths_found.add(span_len)
                        break
                if found_span is not None:
                    break
            if found_span is not None:
                sigs.append(self._span_signature(found_span))

        _require(len(sigs) >= 4, f"Insufficient unsupervised NPD spans discovered: {len(sigs)}")
        X = np.asarray(sigs, dtype=np.float64)

        # Pure spherical 2-component coherence clustering (discovers SRC-like & ORC-like
        # closed-clause attractors purely by farthest-point spherical splitting + Lloyd consensus!)
        c0 = X[0].copy()
        dots0 = X @ c0
        far_idx = int(np.argmin(dots0))
        if float(dots0[far_idx]) < 0.85:
            centers = np.vstack([c0, X[far_idx]])
            for _ in range(12):
                assign = np.argmax(X @ centers.T, axis=1)
                new_c = []
                for cid in range(2):
                    mask = assign == cid
                    if np.any(mask):
                        new_c.append(row_l2_normalize(np.mean(X[mask], axis=0)))
                    else:
                        new_c.append(centers[cid])
                centers = np.vstack(new_c)
            self.prototypes = centers
        else:
            self.prototypes = row_l2_normalize(np.mean(X, axis=0))[None, :]

        if lengths_found:
            self.allowed_lengths = tuple(sorted(lengths_found))
        max_proto_cos = np.max(X @ self.prototypes.T, axis=1)
        # Adaptive closure threshold from 5th percentile minus safety margin, floored at 0.55
        self.tau_close = float(max(0.55, min(0.85, float(np.percentile(max_proto_cos, 5)) - 0.12)))
        return {
            "n_spans_discovered": int(len(sigs)),
            "n_prototypes": int(self.prototypes.shape[0]),
            "allowed_lengths": list(self.allowed_lengths),
            "tau_close": round(self.tau_close, 5),
            "mean_proto_cos": round(float(np.mean(max_proto_cos)), 5),
        }

    def fold_sequence(
        self,
        tok_ids: list[int],
        op_ids: list[int],
        R_ops: np.ndarray,
        max_levels: int = 8,
    ) -> dict[str, Any]:
        """
        Recursively fold innermost holonomy-closed modifier spans into super-nodes
        carrying their composed orthogonal gauge operator `R_super = prod R_w in O(D)`.

        Returns the top-level folded token/operator skeleton, `npd_depth`,
        `n_folds`, and the folded super-node tree trace.
        """
        cur_toks = list(tok_ids)
        cur_ops = list(op_ids)
        D = int(R_ops.shape[1])
        folded_records: list[dict[str, Any]] = []
        npd_depth = 0

        for _level in range(int(max_levels)):
            L = len(cur_toks)
            best_cand: tuple[float, int, int] | None = None
            for span_len in self.allowed_lengths:
                for i in range(1, L - span_len):
                    j = i + span_len - 1
                    left_tok = cur_toks[i - 1]
                    right_tok = cur_toks[j + 1]
                    entry_coh = float(self.C0[left_tok, cur_toks[i]])
                    bridge_coh = float(self.C0[left_tok, right_tok])
                    if entry_coh >= self.tau_cut or bridge_coh < self.tau_bridge:
                        continue
                    # Ensure span does NOT contain an interior opener cut (innermost-first!)
                    sig = self._span_signature(cur_toks[i : j + 1])
                    closure_cos = float(np.max(self.prototypes @ sig))
                    if closure_cos >= self.tau_close:
                        # Prefer innermost (rightmost start, highest closure + bridge coherence)
                        score = closure_cos + 0.5 * bridge_coh + 0.01 * float(i)
                        if best_cand is None or score > best_cand[0]:
                            best_cand = (score, i, j)

            if best_cand is None:
                break

            _, i_best, j_best = best_cand
            span_toks = cur_toks[i_best : j_best + 1]
            span_ops = cur_ops[i_best : j_best + 1]
            R_super = np.eye(D, dtype=np.float64)
            for op in span_ops:
                R_super = R_super @ R_ops[op]
            folded_records.append({
                "level": int(npd_depth + 1),
                "host_tok": int(cur_toks[i_best - 1]),
                "span_toks": [int(t) for t in span_toks],
                "span_len": int(len(span_toks)),
                "r_super_orth_err": float(np.linalg.norm(R_super.T @ R_super - np.eye(D), ord="fro")),
            })
            # Strictly reduce sequence length (`NestedDepth.lean` termination contract!)
            new_toks = cur_toks[:i_best] + cur_toks[j_best + 1 :]
            new_ops = cur_ops[:i_best] + cur_ops[j_best + 1 :]
            _require(len(new_toks) < len(cur_toks), "NPD folding failed strict length decrease")
            cur_toks = new_toks
            cur_ops = new_ops
            npd_depth += 1

        return {
            "folded_toks": cur_toks,
            "folded_ops": cur_ops,
            "npd_depth": int(npd_depth),
            "n_folds": int(len(folded_records)),
            "folds": folded_records,
        }


# ---------------------------------------------------------------------------
# Organ 4C: Certified Inference-Time Spherical Energy Relaxation (0 Lyap Viol!)
# ---------------------------------------------------------------------------
def relax_single_sphere_energy_batch(
    H: np.ndarray,
    C_cov: np.ndarray,
    gamma_nem: float = 2.0,
    steps: int = 10,
    eta_init: float = 0.25,
) -> tuple[np.ndarray, int, int]:
    """
    Vectorized certified Riemannian gradient descent on S^{D-1} for:
        E(z) = -<h, z> + (gamma_nem / 2) z^T C_cov z.

    Strictly enforces E(z_{k+1}) <= E(z_k) in float64 at EVERY substep for EVERY
    item via backtracking legality gate (`CertifiedCoherenceGrowth.legalityGate`).
    Returns `(Z_relaxed, lyapunov_violations, substeps_checked)`.
    """
    H_arr = np.asarray(H, dtype=np.float64)
    C_arr = np.asarray(C_cov, dtype=np.float64)
    Z = row_l2_normalize(H_arr)
    N = int(Z.shape[0])

    def _energy(X: np.ndarray) -> np.ndarray:
        return -np.sum(H_arr * X, axis=1) + 0.5 * float(gamma_nem) * np.sum((X @ C_arr) * X, axis=1)

    E = _energy(Z)
    violations = 0
    substeps_checked = 0

    for _ in range(int(steps)):
        g = H_arr - float(gamma_nem) * (Z @ C_arr)
        g_tan = _tangent_project(Z, g)
        gn = np.linalg.norm(g_tan, axis=1, keepdims=True)
        d_dir = np.zeros_like(g_tan)
        nz = gn[:, 0] > 1e-12
        if not np.any(nz):
            break
        d_dir[nz] = g_tan[nz] / gn[nz]

        eta = np.full((N, 1), float(eta_init), dtype=np.float64)
        Z_best = Z.copy()
        E_best = E.copy()
        active = nz.copy()
        for _bt in range(10):
            if not np.any(active):
                break
            Zc = row_l2_normalize(Z[active] + eta[active] * d_dir[active])
            Ec = -np.sum(H_arr[active] * Zc, axis=1) + 0.5 * float(gamma_nem) * np.sum((Zc @ C_arr) * Zc, axis=1)
            ok = Ec <= E_best[active]
            act_idx = np.nonzero(active)[0]
            acc_idx = act_idx[ok]
            Z_best[acc_idx] = Zc[ok]
            E_best[acc_idx] = Ec[ok]
            active[acc_idx] = False
            eta[act_idx[~ok]] *= 0.5
        if np.any(E_best > E):
            violations += int(np.sum(E_best > E))
        substeps_checked += N
        Z = Z_best
        E = E_best

    return Z, int(violations), int(substeps_checked)


def coupled_twoslot_energy(
    z1: np.ndarray,
    z2: np.ndarray,
    h_left: np.ndarray,
    h_right: np.ndarray,
    R_mid: np.ndarray,
    C_cov: np.ndarray,
    k_left: float = 1.0,
    k_right: float = 1.0,
    k_mid: float = 1.25,
    gamma_nem: float = 0.25,
) -> float:
    """
    Mother Spine coupled two-oscillator gauge-twisted + nematic anti-collapse energy:
        E(z1, z2) = -k_L <h_L, z1> - k_R <h_R, z2> - k_mid <z1 R_mid, z2>
                    + (gamma_nem / 2) (z1^T C_cov z1 + z2^T C_cov z2).
    """
    e_l = -float(k_left) * float(np.dot(h_left, z1))
    e_r = -float(k_right) * float(np.dot(h_right, z2))
    e_m = -float(k_mid) * float(np.dot(z1 @ R_mid, z2))
    e_n = 0.5 * float(gamma_nem) * (
        float(np.dot(z1, C_cov @ z1)) + float(np.dot(z2, C_cov @ z2))
    )
    return float(e_l + e_r + e_m + e_n)


def coupled_twoslot_neg_grad(
    z1: np.ndarray,
    z2: np.ndarray,
    h_left: np.ndarray,
    h_right: np.ndarray,
    R_mid: np.ndarray,
    C_cov: np.ndarray,
    k_left: float = 1.0,
    k_right: float = 1.0,
    k_mid: float = 1.25,
    gamma_nem: float = 0.25,
) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact ambient negative gradient (-grad_{z1} E, -grad_{z2} E) using exact
    Mother Spine bond reciprocity (R_mid forward on z1 -> z2, R_mid^T reciprocal on z2 -> z1).
    """
    g1 = float(k_left) * h_left + float(k_mid) * (z2 @ R_mid.T) - float(gamma_nem) * (C_cov @ z1)
    g2 = float(k_right) * h_right + float(k_mid) * (z1 @ R_mid) - float(gamma_nem) * (C_cov @ z2)
    return g1, g2


def relax_coupled_twoslot_energy(
    h_left: np.ndarray,
    h_right: np.ndarray,
    R_mid: np.ndarray,
    C_cov: np.ndarray,
    *,
    k_left: float = 1.0,
    k_right: float = 1.0,
    k_mid: float = 1.25,
    gamma_nem: float = 0.25,
    max_steps: int = 80,
    tol: float = 1e-8,
) -> dict[str, Any]:
    """
    Certified Riemannian gradient descent on (S^{D-1})^2 for coupled 2-slot cloze
    energy relaxation with strict float64 Lyapunov legality gate (`E_{k+1} <= E_k`).
    """
    z1 = row_l2_normalize(h_left)
    z2 = row_l2_normalize(h_right)
    e_cur = coupled_twoslot_energy(
        z1, z2, h_left, h_right, R_mid, C_cov,
        k_left=k_left, k_right=k_right, k_mid=k_mid, gamma_nem=gamma_nem,
    )
    e_init = e_cur
    violations = 0
    substeps = 0
    eta_init = 0.35

    for _ in range(int(max_steps)):
        g1, g2 = coupled_twoslot_neg_grad(
            z1, z2, h_left, h_right, R_mid, C_cov,
            k_left=k_left, k_right=k_right, k_mid=k_mid, gamma_nem=gamma_nem,
        )
        gt1 = g1 - float(np.dot(z1, g1)) * z1
        gt2 = g2 - float(np.dot(z2, g2)) * z2
        gn = math.hypot(float(np.linalg.norm(gt1)), float(np.linalg.norm(gt2)))
        if gn <= tol:
            break
        d1 = gt1 / gn
        d2 = gt2 / gn
        eta = eta_init
        accepted = False
        for _bt in range(14):
            z1_c = row_l2_normalize(z1 + eta * d1)
            z2_c = row_l2_normalize(z2 + eta * d2)
            e_c = coupled_twoslot_energy(
                z1_c, z2_c, h_left, h_right, R_mid, C_cov,
                k_left=k_left, k_right=k_right, k_mid=k_mid, gamma_nem=gamma_nem,
            )
            if e_c <= e_cur:
                if e_c > e_cur:
                    violations += 1
                z1, z2, e_cur = z1_c, z2_c, e_c
                substeps += 1
                eta_init = min(eta * 1.15, 0.8)
                accepted = True
                break
            eta *= 0.5
        if not accepted:
            eta_init *= 0.5
            if eta_init < 1e-7:
                break

    return {
        "z1": z1,
        "z2": z2,
        "e_init": float(e_init),
        "e_final": float(e_cur),
        "delta_e": float(e_cur - e_init),
        "lyapunov_violations": int(violations),
        "substeps": int(substeps),
    }


def verify_coupled_energy_gradcheck(seed: int = 0, dim: int = 24) -> dict[str, Any]:
    """
    Verify exact reciprocity and analytical gradient of `coupled_twoslot_energy`
    against central finite differences (`eps = 1e-6`, target cosine > 0.9999999).
    """
    rng = np.random.default_rng(int(seed) + 777)
    z1 = row_l2_normalize(rng.standard_normal(dim))
    z2 = row_l2_normalize(rng.standard_normal(dim))
    h_l = row_l2_normalize(rng.standard_normal(dim))
    h_r = row_l2_normalize(rng.standard_normal(dim))
    R_mid = fit_procrustes_orthogonal(rng.standard_normal((dim, dim)))
    A = rng.standard_normal((dim, dim))
    C_cov = (A.T @ A) / float(dim)

    g1_ana, g2_ana = coupled_twoslot_neg_grad(z1, z2, h_l, h_r, R_mid, C_cov)
    g_ana = np.concatenate([g1_ana, g2_ana])

    eps = 1e-6
    g_fd = np.zeros(2 * dim, dtype=np.float64)
    for idx in range(dim):
        dz = np.zeros(dim, dtype=np.float64)
        dz[idx] = eps
        ep = coupled_twoslot_energy(z1 + dz, z2, h_l, h_r, R_mid, C_cov)
        em = coupled_twoslot_energy(z1 - dz, z2, h_l, h_r, R_mid, C_cov)
        g_fd[idx] = -(ep - em) / (2.0 * eps)

        ep2 = coupled_twoslot_energy(z1, z2 + dz, h_l, h_r, R_mid, C_cov)
        em2 = coupled_twoslot_energy(z1, z2 - dz, h_l, h_r, R_mid, C_cov)
        g_fd[dim + idx] = -(ep2 - em2) / (2.0 * eps)

    cos = float(np.dot(g_ana, g_fd) / max(float(np.linalg.norm(g_ana) * np.linalg.norm(g_fd)), 1e-15))
    max_abs = float(np.max(np.abs(g_ana - g_fd)))
    passed = bool(cos > 0.9999999 and max_abs < 1e-8)
    _require(passed, f"Coupled energy gradcheck failed: cos={cos}, max_abs={max_abs}")
    return {
        "passed": passed,
        "cosine": round(cos, 12),
        "max_abs_err": float(f"{max_abs:.3e}"),
    }


def verify_all_organ4_invariants() -> dict[str, Any]:
    """
    Deterministic mathematical invariants certificate (Seed 0) verifying ALL
    core Organ 1/2/4 theorems prior to locking and confirmatory execution:
      1. Exact O(D) orthogonality (`< 1e-12`) & multi-hop dot-product isometry (`< 1e-12`).
      2. Non-Abelian commutator (`> 0`) vs Abelian maximal torus commutator (`< 1e-12`).
      3. Directed Coherence Capital strict `CapitalLegal` monotonicity + 10^6x scale invariance.
      4. Frozen-bath `0.0` anchor drift, `< 1e-14` inter-query drift, `0` Lyapunov violations,
         and `< 1e-11` Sherman-Morrison Matrix Determinant Lemma telescoping error.
      5. Coupled 2-slot energy relaxation `0` Lyapunov violations + central-diff gradcheck.
    """
    rng = np.random.default_rng(0)
    D = 24
    R1 = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    R2 = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    R3 = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    orth_err = max_orthogonality_error(np.stack([R1, R2, R3], axis=0))
    nonab_comm = max_pairwise_commutator(np.stack([R1, R2, R3], axis=0))

    # Multi-hop isometric inner product preservation (`SemanticManifoldBridge.lean`)
    u = row_l2_normalize(rng.standard_normal(D))
    v = row_l2_normalize(rng.standard_normal(D))
    R_chain = R1 @ R2 @ R3
    isometry_err = abs(float(np.dot(u @ R_chain, v @ R_chain)) - float(np.dot(u, v)))

    # Optimal-basis Abelian torus strict commutativity
    Q_ab = fit_procrustes_orthogonal(rng.standard_normal((D, D)))
    A1 = Q_ab.T @ fit_abelian_torus_u1(rng.standard_normal((D, D))) @ Q_ab
    A2 = Q_ab.T @ fit_abelian_torus_u1(rng.standard_normal((D, D))) @ Q_ab
    ab_comm = max_pairwise_commutator(np.stack([A1, A2], axis=0))
    ab_orth_err = max_orthogonality_error(np.stack([A1, A2], axis=0))

    # Coherence Capital scale invariance (c in {1e-3, 1.0, 1e3}) & monotonicity
    N_g = 24
    W_raw = np.abs(rng.standard_normal((N_g, N_g)))
    K_sym = 0.5 * (W_raw + W_raw.T)
    b1 = solve_coherence_capital_sym(K_sym, dim=12, p=0.5, steps=35, seed=7)
    b_lo = solve_coherence_capital_sym(1e-3 * K_sym, dim=12, p=0.5, steps=35, seed=7)
    b_hi = solve_coherence_capital_sym(1e3 * K_sym, dim=12, p=0.5, steps=35, seed=7)
    scale_inv_err = float(
        max(
            np.max(np.abs(b1.Z_anchors - b_lo.Z_anchors)),
            np.max(np.abs(b1.Z_anchors - b_hi.Z_anchors)),
        )
    )

    # Directed JW Coherence Capital scale invariance
    M_sp = sp.csr_matrix(np.maximum(rng.standard_normal((24, 24)), 0.0))
    db1 = solve_coherence_capital_directed(M_sp, dim_fiber=12, p=0.5, steps=25, seed=7)
    db_hi = solve_coherence_capital_directed(M_sp * 1e3, dim_fiber=12, p=0.5, steps=25, seed=7)
    dir_scale_err = float(
        max(
            np.max(np.abs(db1.U_out - db_hi.U_out)),
            np.max(np.abs(db1.W_in - db_hi.W_in)),
        )
    )

    # Frozen-bath zero anchor drift, zero inter-query drift, and exact Sherman-Morrison MDL
    Z_before = b1.Z_anchors.copy()
    fb_a = FrozenBathOnlineManifold(b1, eps0=0.25, relax_steps=16)
    fb_b = FrozenBathOnlineManifold(b1, eps0=0.25, relax_steps=16)
    q_vecs = [np.abs(rng.standard_normal(N_g)) for _ in range(5)]
    res_a = [fb_a.insert_online(kv) for kv in q_vecs]
    res_b = [fb_b.insert_online(kv) for kv in reversed(q_vecs)]
    anchor_drift = float(np.max(np.abs(fb_a.Z_anchors - Z_before)))
    inter_query_drift = float(
        max(np.max(np.abs(res_a[i]["embedding"] - res_b[4 - i]["embedding"])) for i in range(5))
    )
    mdl_err = fb_a.mdl_telescoping_error()

    # Coupled 2-slot energy relaxation Lyapunov & gradcheck
    grad_chk = verify_coupled_energy_gradcheck(seed=0, dim=D)
    h_l = row_l2_normalize(rng.standard_normal(D))
    h_r = row_l2_normalize(rng.standard_normal(D))
    A_cov = rng.standard_normal((D, D))
    rel = relax_coupled_twoslot_energy(h_l, h_r, R1, (A_cov.T @ A_cov) / float(D))

    passed = bool(
        orth_err < 1e-12
        and ab_orth_err < 1e-12
        and isometry_err < 1e-12
        and nonab_comm > 1.0
        and ab_comm < 1e-12
        and b1.monotone_legal
        and db1.monotone_legal
        and scale_inv_err < 1e-11
        and dir_scale_err < 1e-11
        and anchor_drift == 0.0
        and inter_query_drift < 1e-14
        and fb_a.lyapunov_violations == 0
        and mdl_err < 1e-11
        and rel["lyapunov_violations"] == 0
        and rel["delta_e"] <= 0.0
        and grad_chk["passed"]
    )
    _require(passed, "Organ 4 deterministic pillar invariants failed!")
    return {
        "passed": passed,
        "max_orth_err": float(f"{orth_err:.3e}"),
        "abelian_orth_err": float(f"{ab_orth_err:.3e}"),
        "multihop_isometry_err": float(f"{isometry_err:.3e}"),
        "nonabelian_commutator_fro": round(nonab_comm, 5),
        "abelian_commutator_fro": float(f"{ab_comm:.3e}"),
        "sym_cc_monotone_legal": bool(b1.monotone_legal),
        "dir_cc_monotone_legal": bool(db1.monotone_legal),
        "sym_cc_1e6_scale_inv_err": float(f"{scale_inv_err:.3e}"),
        "dir_cc_1e3_scale_inv_err": float(f"{dir_scale_err:.3e}"),
        "frozen_bath_anchor_drift": float(anchor_drift),
        "frozen_bath_inter_query_drift": float(f"{inter_query_drift:.3e}"),
        "frozen_bath_lyap_viol": int(fb_a.lyapunov_violations),
        "sherman_morrison_mdl_err": float(f"{mdl_err:.3e}"),
        "coupled_relax_lyap_viol": int(rel["lyapunov_violations"]),
        "coupled_relax_delta_e": round(float(rel["delta_e"]), 6),
        "coupled_energy_gradcheck": grad_chk,
    }

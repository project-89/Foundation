"""Post-hoc intervention nulls on TRAINED oscillator couplings (functions, not trained arms).

The runner applies these to a trained A1 body's parameters and scores the result with the SAME
predict protocol (`ContrastLearner.predict_with_params`). They implement the design's
"coherence credit only by intervention" invariant (NEGENTROPY_LOOP_DESIGN_DRAFT.md §9a): a
spectrum null and a time-constant null.

COUPLING OBJECT. The oscillator body (body.py) has the complex Hermitian coupling M = K - iL
(K symmetric, L antisymmetric; M = K when coupling='real'), bias h and optional second harmonic
J. Both nulls act on M (so the real case is the special case L = None) and, by default, KEEP h
(and handle J separately, see the *_params wrappers).

---------------------------------------------------------------------------------------------
spectrum_null(M, rng) -> M'  same eigenvalues, Haar-random eigenvectors, ZERO diagonal.

  1. M = V diag(lam) V^H. Draw U Haar on O(N) (real M) or U(N) (complex Hermitian M), with the
     Mezzadri QR sign/phase correction. A = U diag(lam) U^H has exactly the spectrum lam.
  2. ZERO DIAGONAL, handled honestly. A generic A has a nonzero diagonal. In this body the
     diagonal is dynamically inert (M_kk contributes the constant -M_kk/2 to E and nothing to
     the force), BUT the shared predict protocol's closed-form conditional
     (sampling.oscillator_cond_logp) assumes M_kk = 0, and "same spectrum" is only meaningful
     for the matrix the body actually uses. Simply deleting the diagonal would change the
     spectrum. Instead we use the Schur-Horn theorem: because tr M = 0 (M has a zero diagonal),
     the all-zero diagonal is majorised by lam, so an isospectral Hermitian matrix with zero
     diagonal exists. It is reached constructively by at most N-1 real plane (Givens) rotations:
     pick i with A_ii > 0 and j with A_jj < 0, rotate in the (i, j) plane by the angle that sets
     A_ii = 0 exactly (the rotated entry moves continuously from A_ii to A_jj, so the root is
     bracketed); the other diagonal entries are untouched. Each rotation is orthogonal, so the
     spectrum is preserved to rounding (measured |d lam| ~ 1e-15). The residual rounding-level
     diagonal (<~1e-14) is then set to exactly 0 and its size is reported.
     Caveat (stated, not hidden): the eigenvector matrix is U followed by <= N-1 deterministic
     plane rotations, so it is a random orthogonal/unitary matrix conditioned on a zero
     diagonal, not exactly Haar.
  `diagonal='drop'` is the naive alternative (Haar, then delete the diagonal; spectrum NOT
  preserved; the achieved spectral error is reported by spectrum_null_params).

---------------------------------------------------------------------------------------------
timeconstant_null(M, rng, h=None) -> M'  random coupling, no learned structure, rescaled so the
  LINEARISED RELAXATION RATE matches M.

  Choice (one of the two offered): the largest Hessian eigenvalue of E at the phase-locked
  (ground) state. For unit-mobility overdamped dynamics the linearised relaxation rates about a
  minimum are exactly the Hessian eigenvalues, so lambda_max(Hess) is the fastest relaxation
  rate (1 / shortest time constant). Chosen over a measured autocorrelation time because it is
  deterministic (no Monte-Carlo noise inside a root find), cheap, and exactly scale-covariant:
  with h = None, rate(c M') = c rate(M') and the match is exact by construction.
  stat='mean' (tr Hess / N, the mean relaxation rate) is available.
  Ground state: multi-start batched gradient descent (step 1/Lipschitz bound) from n_starts
  random phase vectors, then L-BFGS polish of the 8 lowest, lowest energy wins. The Hessian at
  that point must be positive semidefinite (checked and reported: min eig).
  Caveats: (1) at T = 1 a trained body is thermally fluctuating and multi-stable, so this is
  the zero-temperature linearisation about its deepest minimum, not a thermal correlation
  time; (2) with a bias h the ground state moves with the scale c, so c is found by bisection
  on c (bracket [0, 2^k] by doubling; rate(c) assumed increasing) and rate(c) can jump when the global minimum switches basin; the achieved relative
  mismatch is returned in the info dict and must be checked by the caller.
  The random coupling: iid N(0, 1) off-diagonal entries, zero diagonal (GOE-like; for complex M
  an independent N(0, 1) antisymmetric imaginary part, i.e. random K and L).

---------------------------------------------------------------------------------------------
Parameter-dict wrappers spectrum_null_params / timeconstant_null_params take and return the
body.py params dict {K, L, J, h}, ready for predict_with_params. Bias h is kept by default
(bias='zero' removes it). J, if present, gets its own independent spectrum null (spectrum) or is
kept (time-constant; the Hessian includes it).
"""

from __future__ import annotations

import numpy as np
from scipy.optimize import brentq, minimize

from .body import EnergyModel, copy_params, params_M

TWO_PI = 2.0 * np.pi


# ---------------------------------------------------------------------------
# Haar matrices
# ---------------------------------------------------------------------------


def haar_orthogonal(n: int, rng) -> np.ndarray:
    """Haar-distributed orthogonal matrix (QR of a Ginibre matrix with sign correction)."""
    Z = rng.standard_normal((n, n))
    Q, R = np.linalg.qr(Z)
    return Q * np.sign(np.diag(R))[None, :]


def haar_unitary(n: int, rng) -> np.ndarray:
    """Haar-distributed unitary matrix (QR of complex Ginibre with phase correction)."""
    Z = (rng.standard_normal((n, n)) + 1j * rng.standard_normal((n, n))) / np.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    d = np.diag(R)
    return Q * (d / np.abs(d))[None, :]


def _is_complex(M) -> bool:
    return np.iscomplexobj(M) and np.any(np.abs(np.imag(M)) > 0)


def _check_hermitian(M, tol=1e-10):
    M = np.asarray(M)
    if M.ndim != 2 or M.shape[0] != M.shape[1]:
        raise ValueError("coupling must be a square matrix")
    scale = max(1.0, float(np.max(np.abs(M))))
    if np.max(np.abs(M - np.conj(M.T))) > tol * scale:
        raise ValueError("coupling must be symmetric (real) or Hermitian (complex)")


# ---------------------------------------------------------------------------
# Schur-Horn zero-diagonal rotation
# ---------------------------------------------------------------------------


def zero_diagonal_isospectral(A: np.ndarray, tol: float = 1e-13, max_rot: int | None = None):
    """Rotate a Hermitian, trace-zero A to an isospectral matrix with zero diagonal.

    Returns (A_zero, info) with info = {'n_rotations', 'residual_diag_max'}. Uses real Givens
    rotations (orthogonal, hence unitary), each zeroing one diagonal entry exactly and touching
    only rows/cols i, j. See module docstring (Schur-Horn)."""
    A = np.array(A, copy=True)
    n = A.shape[0]
    scale = max(1.0, float(np.max(np.abs(A))))
    tr = float(np.real(np.trace(A)))
    if abs(tr) > 1e-9 * scale * n:
        raise ValueError(f"zero diagonal impossible: trace = {tr:.3e} != 0 (Schur-Horn)")
    max_rot = 4 * n if max_rot is None else max_rot
    n_rot = 0
    for _ in range(max_rot):
        d = np.real(np.diag(A))
        if np.max(np.abs(d)) <= tol * scale:
            break
        i = int(np.argmax(d))
        j = int(np.argmin(d))
        a, b = d[i], d[j]
        if not (a > 0 > b):
            break                         # only rounding-level entries of one sign remain
        x = float(np.real(A[i, j]))

        def f(t):
            return a * np.cos(t) ** 2 + b * np.sin(t) ** 2 + 2.0 * x * np.sin(t) * np.cos(t)

        t = brentq(f, 0.0, 0.5 * np.pi, xtol=1e-15, rtol=4 * np.finfo(float).eps, maxiter=200)
        c, s = np.cos(t), np.sin(t)
        G = np.eye(n)
        G[i, i] = c
        G[j, i] = s
        G[i, j] = -s
        G[j, j] = c
        A = G.T @ A @ G
        A[i, i] = 0.0                     # exact zero (f(t) ~ 1e-16 at the root)
        n_rot += 1
    d = np.real(np.diag(A))
    resid = float(np.max(np.abs(d)))
    np.fill_diagonal(A, 0.0)
    return A, {"n_rotations": n_rot, "residual_diag_max": resid}


# ---------------------------------------------------------------------------
# Spectrum null
# ---------------------------------------------------------------------------


def spectrum_null(M: np.ndarray, rng, diagonal: str = "schur_horn", return_info: bool = False):
    """Same eigenvalues as M, Haar-random eigenvectors, zero diagonal (see module doc).

    M: real symmetric (K) or complex Hermitian (K - iL) with zero diagonal.
    diagonal: 'schur_horn' (default; exact spectrum AND zero diagonal) or 'drop' (Haar, then
    delete the diagonal; spectrum not preserved)."""
    M = np.asarray(M)
    _check_hermitian(M)
    cplx = _is_complex(M)
    n = M.shape[0]
    Mh = 0.5 * (M + np.conj(M.T))
    lam = np.linalg.eigvalsh(Mh)
    U = haar_unitary(n, rng) if cplx else haar_orthogonal(n, rng)
    A = (U * lam[None, :]) @ np.conj(U.T)
    A = 0.5 * (A + np.conj(A.T))
    if not cplx:
        A = np.real(A)
    info = {"eigenvalues": lam, "complex": cplx}
    if diagonal == "schur_horn":
        A, zi = zero_diagonal_isospectral(A)
        info.update(zi)
    elif diagonal == "drop":
        info["dropped_diag_max"] = float(np.max(np.abs(np.real(np.diag(A)))))
        A = np.array(A, copy=True)
        np.fill_diagonal(A, 0.0)
    else:
        raise ValueError(f"unknown diagonal mode {diagonal}")
    A = 0.5 * (A + np.conj(A.T))
    if not cplx:
        A = np.real(A)
    info["spectrum_max_abs_err"] = float(np.max(np.abs(np.linalg.eigvalsh(A) - lam)))
    return (A, info) if return_info else A


def spectrum_null_params(params: dict, rng, bias: str = "keep", diagonal: str = "schur_horn"):
    """Apply spectrum_null to a body params dict. Returns (new_params, info).

    M = K - iL gets one Haar draw; J (if present) an independent one; h kept or zeroed."""
    p = copy_params(params)
    M = params_M(params)
    Mn, info = spectrum_null(M, rng, diagonal=diagonal, return_info=True)
    if params.get("L") is None:
        K = np.real(Mn)
        p["K"] = 0.5 * (K + K.T)
    else:
        K, L = np.real(Mn), -np.imag(Mn)
        p["K"] = 0.5 * (K + K.T)
        p["L"] = 0.5 * (L - L.T)
    for k in ("K", "L"):
        if p.get(k) is not None:
            np.fill_diagonal(p[k], 0.0)
    if params.get("J") is not None:
        Jn, jinfo = spectrum_null(params["J"], rng, diagonal=diagonal, return_info=True)
        p["J"] = 0.5 * (np.real(Jn) + np.real(Jn).T)
        np.fill_diagonal(p["J"], 0.0)
        info["J"] = jinfo
    if bias == "zero" and p.get("h") is not None:
        p["h"] = np.zeros_like(p["h"])
    elif bias != "keep":
        raise ValueError(f"unknown bias mode {bias}")
    Mp = params_M(p)
    info["spectrum_max_abs_err_params"] = float(np.max(np.abs(
        np.linalg.eigvalsh(0.5 * (Mp + np.conj(Mp.T))) - info["eigenvalues"])))
    return p, info


# ---------------------------------------------------------------------------
# Relaxation rate (Hessian at the ground state)
# ---------------------------------------------------------------------------


def _strip_diag(p: dict) -> dict:
    q = copy_params(p)
    for k in ("K", "L", "J"):
        if q.get(k) is not None:
            np.fill_diagonal(q[k], 0.0)
    return q


def energy_hessian(theta: np.ndarray, params: dict) -> np.ndarray:
    """Analytic Hessian d2E/dphi_k dphi_l of the body.py energy at one state theta (N,).

    Pair term (M Hermitian, zero diagonal): H_kl = -Re(M_kl z_k conj z_l) (k != l),
    H_kk = sum_l Re(M_kl z_k conj z_l); bias: H_kk += Re(conj(h_k) z_k); second harmonic
    (w = z^2): H_kl += -4 Re(J_kl w_k conj w_l), H_kk += 4 sum_l Re(J_kl w_k conj w_l)."""
    p = _strip_diag(params)
    M = params_M(p)
    z = np.exp(1j * np.asarray(theta, dtype=float))
    X = np.real(M * z[:, None] * np.conj(z)[None, :])
    H = -X
    np.fill_diagonal(H, 0.0)
    H[np.diag_indices_from(H)] = X.sum(1)
    if p.get("h") is not None:
        H[np.diag_indices_from(H)] += np.real(np.conj(p["h"]) * z)
    if p.get("J") is not None:
        w = z * z
        Y = np.real(p["J"] * w[:, None] * np.conj(w)[None, :])
        HJ = -4.0 * Y
        np.fill_diagonal(HJ, 0.0)
        HJ[np.diag_indices_from(HJ)] = 4.0 * Y.sum(1)
        H = H + HJ
    return 0.5 * (H + H.T)


def ground_state(params: dict, rng, n_starts: int = 64, n_gd: int = 3000, n_polish: int = 8):
    """Lowest-energy phase-locked state found by multi-start descent. Returns (theta, E)."""
    p = _strip_diag(params)
    model = EnergyModel(p)
    N = p["K"].shape[0]
    M = params_M(p)
    lip = 2.0 * np.max(np.sum(np.abs(M), axis=1))
    if p.get("h") is not None:
        lip += float(np.max(np.abs(p["h"])))
    if p.get("J") is not None:
        lip += 8.0 * np.max(np.sum(np.abs(p["J"]), axis=1))
    step = 1.0 / max(lip, 1e-12)
    th = rng.uniform(-np.pi, np.pi, size=(n_starts, N))
    for _ in range(n_gd):
        g = model.grad(th)
        th = th - step * g
        if np.max(np.abs(g)) < 1e-10:
            break
    E = model.energy(th)
    order = np.argsort(E)[:n_polish]

    def fun(x):
        x2 = x[None, :]
        return float(model.energy(x2)[0]), model.grad(x2)[0]

    best_th, best_E = None, np.inf
    for k in order:
        r = minimize(fun, th[k], jac=True, method="L-BFGS-B",
                     options={"gtol": 1e-12, "ftol": 1e-15, "maxiter": 5000})
        if r.fun < best_E:
            best_E, best_th = float(r.fun), np.array(r.x)
    return (best_th + np.pi) % TWO_PI - np.pi, best_E


def relaxation_rate(params: dict, rng=None, stat: str = "max", n_starts: int = 64,
                    seed: int = 12345) -> dict:
    """Linearised relaxation rate of the body at its ground state (see module doc).

    Uses its own fixed-seed rng for the multi-start (so repeated evaluations inside a root find
    see the same starts) unless rng is given. Returns {'rate', 'E0', 'hess_eigs', 'min_eig'}."""
    r = np.random.default_rng(seed) if rng is None else rng
    th, E0 = ground_state(params, r, n_starts=n_starts)
    ev = np.linalg.eigvalsh(energy_hessian(th, params))
    if stat == "max":
        rate = float(ev[-1])
    elif stat == "mean":
        rate = float(np.mean(ev))
    else:
        raise ValueError(f"unknown stat {stat}")
    return {"rate": rate, "E0": E0, "hess_eigs": ev, "min_eig": float(ev[0]), "theta0": th}


# ---------------------------------------------------------------------------
# Time-constant null
# ---------------------------------------------------------------------------


def random_coupling_like(M: np.ndarray, rng) -> np.ndarray:
    """iid N(0,1) symmetric (real) or Hermitian (K + i*antisym; complex) coupling, zero diag."""
    n = M.shape[0]
    A = np.triu(rng.standard_normal((n, n)), 1)
    K = A + A.T
    if _is_complex(M):
        B = np.triu(rng.standard_normal((n, n)), 1)
        L = B - B.T
        return K - 1j * L
    return K


def _params_from_M(M: np.ndarray, h=None, J=None) -> dict:
    if _is_complex(M) or np.iscomplexobj(M):
        K, L = np.real(M), -np.imag(M)
        p = {"K": 0.5 * (K + K.T), "L": 0.5 * (L - L.T)}
    else:
        p = {"K": 0.5 * (M + M.T), "L": None}
    for k in ("K", "L"):
        if p[k] is not None:
            np.fill_diagonal(p[k], 0.0)
    p["h"] = None if h is None else np.array(h, dtype=complex)
    p["J"] = None if J is None else np.array(J, dtype=float)
    return p


def timeconstant_null(M: np.ndarray, rng, h=None, J=None, stat: str = "max",
                      n_starts: int = 64, return_info: bool = False, rel_tol: float = 1e-9):
    """Random coupling rescaled so its relaxation rate (with the same h, J) equals M's.

    Returns M' (same dtype convention as M: real symmetric or complex Hermitian, zero diag).
    With return_info=True also returns {'target_rate', 'achieved_rate', 'rel_mismatch',
    'scale', 'min_eig_target', 'min_eig_null', 'note'}."""
    M = np.asarray(M)
    _check_hermitian(M)
    cplx = _is_complex(M)
    tgt = relaxation_rate(_params_from_M(M, h, J), stat=stat, n_starts=n_starts)
    R = random_coupling_like(M if cplx else np.real(M), rng)
    note = ""

    def rate_at(c):
        return relaxation_rate(_params_from_M(c * R, h, J), stat=stat, n_starts=n_starts)

    if h is None and J is None:
        r1 = rate_at(1.0)
        c = tgt["rate"] / r1["rate"]            # exact: rate(cR) = c rate(R), same ground state
        fin = rate_at(c)
    else:
        lo, hi = 0.0, 1.0
        r_lo = rate_at(lo)
        if r_lo["rate"] >= tgt["rate"]:
            c, fin = 0.0, r_lo
            note = "bias/J alone already exceed the target rate; returned zero coupling"
        else:
            r_hi = rate_at(hi)
            n_up = 0
            while r_hi["rate"] < tgt["rate"] and n_up < 60:
                lo, hi = hi, 2.0 * hi
                r_hi = rate_at(hi)
                n_up += 1
            for _ in range(80):
                mid = 0.5 * (lo + hi)
                if rate_at(mid)["rate"] < tgt["rate"]:
                    lo = mid
                else:
                    hi = mid
                if hi - lo <= rel_tol * hi:
                    break
            c = 0.5 * (lo + hi)
            fin = rate_at(c)
    Mn = c * R
    if not cplx:
        Mn = np.real(Mn)
    info = {"target_rate": tgt["rate"], "achieved_rate": fin["rate"],
            "rel_mismatch": abs(fin["rate"] - tgt["rate"]) / max(abs(tgt["rate"]), 1e-300),
            "scale": float(c), "min_eig_target": tgt["min_eig"], "min_eig_null": fin["min_eig"],
            "E0_target": tgt["E0"], "E0_null": fin["E0"], "stat": stat, "note": note}
    return (Mn, info) if return_info else Mn


def timeconstant_null_params(params: dict, rng, bias: str = "keep", stat: str = "max",
                             n_starts: int = 64):
    """Apply timeconstant_null to a body params dict. Returns (new_params, info).

    bias='keep': the null keeps the trained h and the rate is matched for the full energy
    (couplings + h + J); bias='zero': h removed from both the target rate and the null."""
    if bias not in ("keep", "zero"):
        raise ValueError(f"unknown bias mode {bias}")
    M = params_M(params)
    h = params.get("h")
    if bias == "zero" and h is not None:
        h = np.zeros_like(h)
    J = params.get("J")
    Mn, info = timeconstant_null(M, rng, h=h, J=J, stat=stat, n_starts=n_starts,
                                 return_info=True)
    p = _params_from_M(Mn if params.get("L") is not None else np.real(Mn), h, J)
    if params.get("L") is None:
        p["L"] = None
    elif p.get("L") is None:
        p["L"] = np.zeros_like(params["L"])
    if params.get("h") is None:
        p["h"] = None
    return p, info

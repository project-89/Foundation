"""
Promotion Packet 4c: Tight-Tolerance Q8/D4/SO(4) Non-Abelian Centerpiece EP Engine
  Transport in {SU2, SO4, U2, R4}  x  Readout in {H_lin, R_lin}  (4x2 = 8 cells)
  + Commutative reference baseline U1_ch8 (transport=U1, readout=U1_lin) -> 9 cells total.

KEY CENTERPIECE UPGRADES (directly resolving ALL Opus 5.5 Track 4b audit items):
1. Strictly nested real matrix transport hierarchy on the EXACT SAME R^4 state space:
     Phi_C(Psi(SU(2))) [3 DOF] < Phi_C(U(2)) [4 DOF] < SO(4) [6 DOF] < M_4(R) [16 DOF]
   with SO(4) retracted via exact Kabsch/SVD polar projection onto det=+1 and Riemannian
   tangent projection 0.5 * (G - M G^T M).
   Left-input state u(g1) lives on S^3 (3 DOF) identically for ALL compact transports
   {SU2, U2, SO4} and in R^4 (4 DOF) for unconstrained R4.
2. Exact Embedding-Gram Normalization (resolving Opus Q1(c) & SF-2):
   Because ||Phi_C(Psi(q))||_F^2 = 4 ||q||^2 and ||Phi_C(A)||_F^2 = 2 ||A||_F^2,
   every parameter update divides its chain-rule gradient by its exact embedding Gram factor:
     - Transport R: SU2 -> 4.0, U2 -> 2.0, SO4 -> 1.0, R4 -> 1.0
     - Transport U: 1.0 for all four transports (direct R^4 / S^3 coordinates)
     - Readout W:   H_lin -> 4.0, R_lin -> 1.0
   so nominal (lr_op, lr_W, wd_W) have the EXACT SAME ambient M_4(R) Frobenius step scale
   and decay-to-gradient ratio across ALL 8 factorial cells!
3. Gradient-Fidelity Matched Tight-Tolerance Relaxation (resolving Opus SF-2, SF-5, SF-6):
   - PROD_TOL = 1e-6, PROD_FREE_STEPS = 2500, PROD_NUDGE_STEPS = 2500, beta = 0.01
   - EVAL_TOL = 1e-6, EVAL_MAX_STEPS = 3000 with logged evaluation residuals & step counts
   - Per-sample exact early freezing once ||f_s||_inf < tol (zero physics change; decoupled samples)
4. Exact Mechanism Diagnostics (resolving Opus Centerpiece #4):
   - Gauge-invariant anti-homomorphism & homomorphism residuals of learned R(g) operators
   - Non-commutativity (commutator norm) & central-element isotypic trace 1/4 tr(R_hat(z))
   - Real-batch trained-checkpoint finite-beta EP gradchecks across ALL cells
5. Strictly binary reward in {0, 1}, pure NumPy + Numba damped inertial oscillator physics.
   No neural networks, no backprop.
"""
from __future__ import annotations

import os

OUT_ROOT = "/Users/parzival/workspace/foundation-scratch/nonabelian_so4_centerpiece"
os.makedirs(os.path.join(OUT_ROOT, ".numba_cache"), exist_ok=True)
os.environ["PYTHONDONTWRITEBYTECODE"] = "1"
os.environ["NUMBA_CACHE_DIR"] = os.path.join(OUT_ROOT, ".numba_cache")
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["NUMBA_NUM_THREADS"] = "1"
os.environ["VECLIB_MAXIMUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"

import numpy as np  # noqa: E402
from numba import njit  # noqa: E402

TRANS_MU = -0.35
TRANS_G = -1.0
PROD_DT = 0.10
PROD_MOM = 0.90
PROD_BETA = 0.01
PROD_FREE_STEPS = 2500
PROD_NUDGE_STEPS = 2500
PROD_TOL = 1e-6
EVAL_MAX_STEPS = 3000
EVAL_TOL = 1e-6

IDEAL_DT = 0.08
IDEAL_MOM = 0.90
IDEAL_MAX_STEPS = 12000
IDEAL_TOL = 1e-12


# =============================================================================
# Exact Nested Embeddings & Manifolds: SU(2) < U(2) < SO(4) < M_4(R) on R^4
# =============================================================================

def q_normalize(q: np.ndarray, eps: float = 1e-12) -> np.ndarray:
    n = np.linalg.norm(q, axis=-1, keepdims=True)
    return q / np.maximum(n, eps)


def polar_retract_u2(Y: np.ndarray) -> np.ndarray:
    """Exact polar retraction Y (Y^H Y)^{-1/2} onto U(2) via 2x2 SVD for (..., 2, 2)."""
    U, _, Vh = np.linalg.svd(Y)
    return U @ Vh


def polar_retract_so4(Y: np.ndarray) -> np.ndarray:
    """
    Exact SVD polar retraction onto SO(4) (det = +1) via Kabsch/Umeyama sign correction
    on the smallest singular vector whenever det(U V^T) < 0. Input/output shape: (..., 4, 4).
    """
    U, _, Vt = np.linalg.svd(Y)
    M = U @ Vt
    det = np.linalg.det(M)
    neg = det < 0.0
    if np.any(neg):
        U_fix = U.copy()
        U_fix[neg, :, -1] *= -1.0
        M = U_fix @ Vt
    return M


def random_haar_u2(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    Z = (rng.standard_normal(shape + (2, 2)) + 1j * rng.standard_normal(shape + (2, 2))) / np.sqrt(2.0)
    Q, R = np.linalg.qr(Z)
    diag = np.diagonal(R, axis1=-2, axis2=-1)
    ph = diag / np.maximum(np.abs(diag), 1e-12)
    return (Q * ph[..., None, :]).astype(np.complex128)


def random_haar_so4(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    """Exact Haar-uniform random matrices on SO(4) with det = +1."""
    Z = rng.standard_normal(shape + (4, 4))
    Q, R = np.linalg.qr(Z)
    diag = np.diagonal(R, axis1=-2, axis2=-1)
    sgn = np.where(diag >= 0.0, 1.0, -1.0)
    Q = (Q * sgn[..., None, :]).astype(np.float64)
    det = np.linalg.det(Q)
    neg = det < 0.0
    if np.any(neg):
        Q[neg, :, -1] *= -1.0
    return Q


def quat_to_mat4(q: np.ndarray) -> np.ndarray:
    """
    Exact embedding Phi_C(Psi(q)) in M_4(R) for quaternion q = (q0, q1, q2, q3):
      [[ q0, -q1,  q2, -q3],
       [ q1,  q0,  q3,  q2],
       [-q2, -q3,  q0,  q1],
       [ q3, -q2, -q1,  q0]]
    Gram matrix: ||quat_to_mat4(q)||_F^2 == 4 * ||q||_2^2.
    For ||q|| = 1, quat_to_mat4(q) in Phi_C(SU(2)) < Phi_C(U(2)) < SO(4).
    """
    q0, q1, q2, q3 = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    out = np.empty(q.shape[:-1] + (4, 4), dtype=np.float64)
    out[..., 0, 0] = q0;  out[..., 0, 1] = -q1; out[..., 0, 2] = q2;  out[..., 0, 3] = -q3
    out[..., 1, 0] = q1;  out[..., 1, 1] = q0;  out[..., 1, 2] = q3;  out[..., 1, 3] = q2
    out[..., 2, 0] = -q2; out[..., 2, 1] = -q3; out[..., 2, 2] = q0;  out[..., 2, 3] = q1
    out[..., 3, 0] = q3;  out[..., 3, 1] = -q2; out[..., 3, 2] = -q1; out[..., 3, 3] = q0
    return out


def mat4_grad_to_quat(G: np.ndarray) -> np.ndarray:
    """Exact chain-rule adjoint of quat_to_mat4: G (..., 4, 4) -> gq (..., 4)."""
    g0 = G[..., 0, 0] + G[..., 1, 1] + G[..., 2, 2] + G[..., 3, 3]
    g1 = -G[..., 0, 1] + G[..., 1, 0] + G[..., 2, 3] - G[..., 3, 2]
    g2 = G[..., 0, 2] + G[..., 1, 3] - G[..., 2, 0] - G[..., 3, 1]
    g3 = -G[..., 0, 3] + G[..., 1, 2] - G[..., 2, 1] + G[..., 3, 0]
    return np.stack([g0, g1, g2, g3], axis=-1)


def cmat2_to_mat4(A: np.ndarray) -> np.ndarray:
    """
    Exact embedding Phi_C(A) in M_4(R) for 2x2 complex matrix A (..., 2, 2).
    Gram matrix: ||cmat2_to_mat4(A)||_F^2 == 2 * ||A||_F^2.
    For A in U(2), cmat2_to_mat4(A) in SO(4).
    """
    ar = A.real
    ai = A.imag
    out = np.empty(A.shape[:-2] + (4, 4), dtype=np.float64)
    out[..., 0, 0] = ar[..., 0, 0]; out[..., 0, 1] = -ai[..., 0, 0]
    out[..., 1, 0] = ai[..., 0, 0]; out[..., 1, 1] = ar[..., 0, 0]
    out[..., 0, 2] = ar[..., 0, 1]; out[..., 0, 3] = -ai[..., 0, 1]
    out[..., 1, 2] = ai[..., 0, 1]; out[..., 1, 3] = ar[..., 0, 1]
    out[..., 2, 0] = ar[..., 1, 0]; out[..., 2, 1] = -ai[..., 1, 0]
    out[..., 3, 0] = ai[..., 1, 0]; out[..., 3, 1] = ar[..., 1, 0]
    out[..., 2, 2] = ar[..., 1, 1]; out[..., 2, 3] = -ai[..., 1, 1]
    out[..., 3, 2] = ai[..., 1, 1]; out[..., 3, 3] = ar[..., 1, 1]
    return out


def mat4_grad_to_cmat2(G: np.ndarray) -> np.ndarray:
    """Exact chain-rule adjoint of cmat2_to_mat4: G (..., 4, 4) -> gA (..., 2, 2) complex128."""
    out = np.empty(G.shape[:-2] + (2, 2), dtype=np.complex128)
    out[..., 0, 0] = (G[..., 0, 0] + G[..., 1, 1]) + 1j * (G[..., 1, 0] - G[..., 0, 1])
    out[..., 0, 1] = (G[..., 0, 2] + G[..., 1, 3]) + 1j * (G[..., 1, 2] - G[..., 0, 3])
    out[..., 1, 0] = (G[..., 2, 0] + G[..., 3, 1]) + 1j * (G[..., 3, 0] - G[..., 2, 1])
    out[..., 1, 1] = (G[..., 2, 2] + G[..., 3, 3]) + 1j * (G[..., 3, 2] - G[..., 2, 3])
    return out


# =============================================================================
# Unified BLAS-Accelerated Numba Damped Inertial Oscillator Relaxation Kernels
# =============================================================================

@njit(cache=True)
def _nb_relax_r4_unified(
    a_init, b_init, o_init, ub, Mb, W, Wt, cc, rew,
    has_nudge, beta, neg_scale, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    """
    Unified damped inertial oscillator relaxation kernel shared BIT-FOR-BIT by ALL 8 factorial cells:
      {SU2, SO4, U2, R4} x {H_lin, R_lin}.
    Pure classical damped oscillator dynamics with per-sample inelastic velocity restart
    whenever <v, -grad E> < 0, plus exact per-sample freezing once sample residual < tol
    (samples are 100% decoupled, so freezing a converged sample preserves exact ||grad E||_inf < tol).
    """
    B = a_init.shape[0]
    D_t2 = a_init.shape[1]
    D_out = o_init.shape[1]
    n_ch = D_t2 // 4
    n_out = D_out // 4

    a = a_init.copy()
    b = b_init.copy()
    o = o_init.copy()
    va = np.zeros((B, D_t2), dtype=np.float64)
    vb = np.zeros((B, D_t2), dtype=np.float64)
    vo = np.zeros((B, D_out), dtype=np.float64)
    fa = np.empty((B, D_t2), dtype=np.float64)
    fb = np.empty((B, D_t2), dtype=np.float64)
    fo = np.empty((B, D_out), dtype=np.float64)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)

    res = 1e9
    steps_used = max_steps
    bn = beta * neg_scale
    n_done = 0

    for step in range(max_steps):
        ow = o @ W    # (B, D_t2)
        bw = b @ Wt   # (B, D_out)
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
                continue
            rw = rew[s] if has_nudge else 0
            rs = 0.0
            for c in range(n_ch):
                cb = 4 * c
                a0 = a[s, cb]; a1 = a[s, cb + 1]; a2 = a[s, cb + 2]; a3 = a[s, cb + 3]
                b0 = b[s, cb]; b1 = b[s, cb + 1]; b2 = b[s, cb + 2]; b3 = b[s, cb + 3]
                ga = mu_v + g_v * (a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3)
                gb = mu_v + g_v * (b0 * b0 + b1 * b1 + b2 * b2 + b3 * b3)
                for i in range(4):
                    ci = cb + i
                    mtb = (
                        Mb[s, c, 0, i] * b0 + Mb[s, c, 1, i] * b1
                        + Mb[s, c, 2, i] * b2 + Mb[s, c, 3, i] * b3
                    )
                    ma = (
                        Mb[s, c, i, 0] * a0 + Mb[s, c, i, 1] * a1
                        + Mb[s, c, i, 2] * a2 + Mb[s, c, i, 3] * a3
                    )
                    f_a = ga * a[s, ci] + K1 * ub[s, ci] + K2 * mtb
                    f_b = gb * b[s, ci] + K2 * ma + ow[s, ci]
                    fa[s, ci] = f_a
                    fb[s, ci] = f_b
                    if abs(f_a) > rs: rs = abs(f_a)
                    if abs(f_b) > rs: rs = abs(f_b)
            for l in range(n_out):
                lb = 4 * l
                o0 = o[s, lb]; o1 = o[s, lb + 1]; o2 = o[s, lb + 2]; o3 = o[s, lb + 3]
                go = mu_v + g_v * (o0 * o0 + o1 * o1 + o2 * o2 + o3 * o3)
                for k in range(4):
                    lk = lb + k
                    f_o = go * o[s, lk] + bw[s, lk]
                    if has_nudge:
                        if rw == 1:
                            f_o -= beta * (o[s, lk] - cc[s, lk])
                        else:
                            f_o -= bn * cc[s, lk]
                    fo[s, lk] = f_o
                    if abs(f_o) > rs: rs = abs(f_o)
            s_res[s] = rs
            if rs > res:
                res = rs
            if rs < tol:
                done[s] = 1
                n_done += 1

        if n_done == B:
            steps_used = step
            break

        for s in range(B):
            if done[s]:
                continue
            dot_vf = 0.0
            for i in range(D_t2):
                dot_vf += va[s, i] * fa[s, i] + vb[s, i] * fb[s, i]
            for k in range(D_out):
                dot_vf += vo[s, k] * fo[s, k]
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for i in range(D_t2):
                nva = m_eff * va[s, i] + dt * fa[s, i]
                nvb = m_eff * vb[s, i] + dt * fb[s, i]
                va[s, i] = nva
                vb[s, i] = nvb
                a[s, i] += nva
                b[s, i] += nvb
            for k in range(D_out):
                nvo = m_eff * vo[s, k] + dt * fo[s, k]
                vo[s, k] = nvo
                o[s, k] += nvo

    return a, b, o, res, steps_used


@njit(cache=True)
def _nb_relax_u1_fast(
    a_init, b_init, o_init, Ub, Rb, W_conj, Wt, cc, rew,
    has_nudge, beta, neg_scale, K1, K2, mu_v, g_v, dt, mom, max_steps, tol,
):
    """
    Commutative U(1) baseline damped inertial oscillator relaxation (R^2-pair quartic),
    with identical per-sample exact early freezing once ||f_s||_inf < tol.
    """
    B = a_init.shape[0]
    n_ch = a_init.shape[1]
    n_out = o_init.shape[1]
    a = a_init.copy()
    b = b_init.copy()
    o = o_init.copy()
    va = np.zeros((B, n_ch), dtype=np.complex128)
    vb = np.zeros((B, n_ch), dtype=np.complex128)
    vo = np.zeros((B, n_out), dtype=np.complex128)
    fa = np.empty((B, n_ch), dtype=np.complex128)
    fb = np.empty((B, n_ch), dtype=np.complex128)
    fo = np.empty((B, n_out), dtype=np.complex128)
    done = np.zeros(B, dtype=np.uint8)
    s_res = np.full(B, 1e9, dtype=np.float64)
    res = 1e9
    steps_used = max_steps
    bn = beta * neg_scale
    n_done = 0

    for step in range(max_steps):
        ow = o @ W_conj   # (B, n_ch)
        bw = b @ Wt       # (B, n_out)
        res = 0.0
        for s in range(B):
            if done[s]:
                if s_res[s] > res:
                    res = s_res[s]
                continue
            rw = rew[s] if has_nudge else 0
            rs = 0.0
            for c in range(n_ch):
                xa = a[s, c]; yb = b[s, c]
                rc = K2 * Rb[s, c]
                ga = mu_v + g_v * (xa.real * xa.real + xa.imag * xa.imag)
                f_a = ga * xa + K1 * Ub[s, c] + np.conj(rc) * yb
                fa[s, c] = f_a
                if abs(f_a.real) > rs: rs = abs(f_a.real)
                if abs(f_a.imag) > rs: rs = abs(f_a.imag)
                gb = mu_v + g_v * (yb.real * yb.real + yb.imag * yb.imag)
                f_b = gb * yb + rc * xa + ow[s, c]
                fb[s, c] = f_b
                if abs(f_b.real) > rs: rs = abs(f_b.real)
                if abs(f_b.imag) > rs: rs = abs(f_b.imag)
            for l in range(n_out):
                zo = o[s, l]
                go = mu_v + g_v * (zo.real * zo.real + zo.imag * zo.imag)
                f_o = go * zo + bw[s, l]
                if has_nudge:
                    if rw == 1:
                        f_o -= beta * (zo - cc[s, l])
                    else:
                        f_o -= bn * cc[s, l]
                fo[s, l] = f_o
                if abs(f_o.real) > rs: rs = abs(f_o.real)
                if abs(f_o.imag) > rs: rs = abs(f_o.imag)
            s_res[s] = rs
            if rs > res:
                res = rs
            if rs < tol:
                done[s] = 1
                n_done += 1

        if n_done == B:
            steps_used = step
            break

        for s in range(B):
            if done[s]:
                continue
            dot_vf = 0.0
            for c in range(n_ch):
                dot_vf += (
                    va[s, c].real * fa[s, c].real + va[s, c].imag * fa[s, c].imag
                    + vb[s, c].real * fb[s, c].real + vb[s, c].imag * fb[s, c].imag
                )
            for l in range(n_out):
                dot_vf += vo[s, l].real * fo[s, l].real + vo[s, l].imag * fo[s, l].imag
            m_eff = 0.0 if dot_vf < 0.0 else mom
            for c in range(n_ch):
                nva = m_eff * va[s, c] + dt * fa[s, c]
                nvb = m_eff * vb[s, c] + dt * fb[s, c]
                va[s, c] = nva
                vb[s, c] = nvb
                a[s, c] += nva
                b[s, c] += nvb
            for l in range(n_out):
                nvo = m_eff * vo[s, l] + dt * fo[s, l]
                vo[s, l] = nvo
                o[s, l] += nvo

    return a, b, o, res, steps_used


# =============================================================================
# Unified 4x2 Factorial + U1 Baseline EP Module (with Exact Gram Normalization)
# =============================================================================

FACTORIAL_TRANSPORTS = ("SU2", "SO4", "U2", "R4")
FACTORIAL_READOUTS = ("H_lin", "R_lin")

GRAM_FACTOR_R = {
    "SU2": 4.0,
    "U2": 2.0,
    "SO4": 1.0,
    "R4": 1.0,
    "U1": 1.0,
}

GRAM_FACTOR_W = {
    "H_lin": 4.0,
    "R_lin": 1.0,
    "U1_lin": 1.0,
}


def cell_name(transport: str, readout: str) -> str:
    if transport == "U1":
        return "U1_ch8"
    return f"{transport}__{readout}"


class CenterpieceTransportEP:
    """
    Two-phase symmetric EP transport module supporting:
      - All 8 centerpiece factorial cells:
        transport in {'SU2', 'SO4', 'U2', 'R4'} x readout in {'H_lin', 'R_lin'}
        (matched D_T2 = 16 = 4 channels of R^4, identical R^4 quartic potential & relaxation kernel,
         exact ambient-metric Gram-normalized learning rates)
      - Commutative reference baseline: transport='U1', readout='U1_lin' (n_ch=8, D_T2=16, R^2 quartic)
    """

    def __init__(
        self,
        transport: str,
        readout: str,
        codebook_r32: np.ndarray,
        seed: int,
        n_symbols: int = 8,
        n_ch: int | None = None,
        K1: float = 1.0,
        K2: float = 1.0,
        beta: float = PROD_BETA,
        neg_scale: float = 0.35,
        mouth_temp: float = 0.10,
        w_init_scale: float = 0.12,
        max_r4_spec_norm: float = 4.0,
    ):
        if transport == "U1":
            assert readout == "U1_lin"
            self.n_ch = 8 if n_ch is None else int(n_ch)
        else:
            assert transport in FACTORIAL_TRANSPORTS
            assert readout in FACTORIAL_READOUTS
            self.n_ch = 4 if n_ch is None else int(n_ch)

        self.transport = transport
        self.readout = readout
        self.n_symbols = int(n_symbols)
        self.K1 = float(K1)
        self.K2 = float(K2)
        self.beta = float(beta)
        self.neg_scale = float(neg_scale)
        self.mouth_temp = float(mouth_temp)
        self.max_r4_spec_norm = float(max_r4_spec_norm)
        self.gram_R = float(GRAM_FACTOR_R[transport])
        self.gram_W = float(GRAM_FACTOR_W[readout])

        tag = sum(ord(c) for c in f"{transport}__{readout}")
        self.rng = np.random.default_rng([20261125, 30011, int(seed), tag, self.n_ch * 19])

        self.codes_r32 = np.ascontiguousarray(codebook_r32, dtype=np.float64)
        self.n_classes, self.real_mouth_dim = self.codes_r32.shape
        assert self.real_mouth_dim == 32
        self.n_out_4d = 8

        self.free_res_log: list[float] = []
        self.nudge_res_log: list[float] = []
        self.free_steps_log: list[int] = []
        self.nudge_steps_log: list[int] = []
        self.eval_res_log: list[float] = []
        self.eval_steps_log: list[int] = []
        self.r4_clip_hits: int = 0

        # --- Initialize Transport Operators (U, R) ---
        # Left-input state U lives directly in R^4 (on S^3 for SU2/SO4/U2; unconstrained R^4 for R4)
        # so ALL four transports start from identical Haar-uniform unit vectors on S^3 and have Gram_U = 1.0!
        if transport == "U1":
            ang_u = self.rng.uniform(0.0, 2.0 * np.pi, size=(n_symbols, self.n_ch))
            ang_r = self.rng.uniform(0.0, 2.0 * np.pi, size=(n_symbols, self.n_ch))
            self.U = np.exp(1j * ang_u).astype(np.complex128)
            self.R = np.exp(1j * ang_r).astype(np.complex128)
        else:
            self.U = q_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
            if transport == "SU2":
                self.R = q_normalize(self.rng.standard_normal((n_symbols, self.n_ch, 4)))
            elif transport == "U2":
                self.R = random_haar_u2(self.rng, (n_symbols, self.n_ch))
            elif transport == "SO4":
                self.R = random_haar_so4(self.rng, (n_symbols, self.n_ch))
            elif transport == "R4":
                # Initialize R4 from exact Haar-uniform SO(4) (norm=1, det=+1), then evolve freely in M_4(R)
                self.R = random_haar_so4(self.rng, (n_symbols, self.n_ch))

        # --- Initialize Readout W (matched ambient Frobenius variance across H_lin & R_lin!) ---
        if readout == "H_lin":
            self.n_out = self.n_out_4d
            self.W = (w_init_scale / np.sqrt(4 * self.n_ch)) * self.rng.standard_normal((self.n_out, self.n_ch, 4))
        elif readout == "R_lin":
            self.n_out = self.n_out_4d
            self.W = (w_init_scale / np.sqrt(4 * self.n_ch)) * self.rng.standard_normal((self.n_out, self.n_ch, 4, 4))
        elif readout == "U1_lin":
            self.n_out = self.real_mouth_dim // 2
            c_pair = self.codes_r32.reshape(self.n_classes, self.n_out, 2)
            self.codes_u1 = np.ascontiguousarray(c_pair[..., 0] + 1j * c_pair[..., 1])
            sc = w_init_scale / np.sqrt(2 * self.n_ch)
            self.W = sc * (
                self.rng.standard_normal((self.n_out, self.n_ch))
                + 1j * self.rng.standard_normal((self.n_out, self.n_ch))
            )

    def param_counts(self) -> dict:
        if self.transport == "SU2":
            op_dof_per_sym_ch = 3
            op_dof = self.n_symbols * self.n_ch * (3 + 3)
            t2_dim = 4 * self.n_ch
        elif self.transport == "U2":
            op_dof_per_sym_ch = 4
            op_dof = self.n_symbols * self.n_ch * (3 + 4)
            t2_dim = 4 * self.n_ch
        elif self.transport == "SO4":
            op_dof_per_sym_ch = 6
            op_dof = self.n_symbols * self.n_ch * (3 + 6)
            t2_dim = 4 * self.n_ch
        elif self.transport == "R4":
            op_dof_per_sym_ch = 16
            op_dof = self.n_symbols * self.n_ch * (4 + 16)
            t2_dim = 4 * self.n_ch
        else:  # U1
            op_dof_per_sym_ch = 1
            op_dof = 2 * self.n_symbols * self.n_ch * 1
            t2_dim = 2 * self.n_ch

        if self.readout == "H_lin":
            w_params = 4 * self.n_out * self.n_ch
        elif self.readout == "R_lin":
            w_params = 16 * self.n_out * self.n_ch
        else:  # U1_lin
            w_params = 2 * self.n_out * self.n_ch

        return {
            "transport": self.transport,
            "readout": self.readout,
            "cell": cell_name(self.transport, self.readout),
            "n_ch": self.n_ch,
            "t2_real_dim": t2_dim,
            "mouth_real_dim": self.real_mouth_dim,
            "op_dof_per_sym_ch": op_dof_per_sym_ch,
            "op_dof_total": op_dof,
            "w_params": w_params,
            "total_params": op_dof + w_params,
            "gram_R": self.gram_R,
            "gram_W": self.gram_W,
        }

    def materialize_R_mat4(self) -> np.ndarray:
        """Return all transport operators R(g) as (n_symbols, n_ch, 4, 4) float64 matrices in M_4(R)."""
        if self.transport == "SU2":
            return np.ascontiguousarray(quat_to_mat4(self.R), dtype=np.float64)
        elif self.transport == "U2":
            return np.ascontiguousarray(cmat2_to_mat4(self.R), dtype=np.float64)
        elif self.transport in ("SO4", "R4"):
            return np.ascontiguousarray(self.R, dtype=np.float64)
        raise ValueError("materialize_R_mat4 not defined for U1")

    def _materialize_W_real(self) -> np.ndarray:
        """Materialize readout W as exact (32, 16) float64 matrix for the unified R^4 kernel."""
        if self.readout == "H_lin":
            W_blk = quat_to_mat4(self.W)        # (8, 4, 4, 4)
        else:  # R_lin
            W_blk = self.W                      # (8, 4, 4, 4)
        return np.ascontiguousarray(W_blk.transpose(0, 2, 1, 3).reshape(4 * self.n_out, 4 * self.n_ch), dtype=np.float64)

    def _materialize_transport_batch(self, g1: np.ndarray, g2: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
        """Materialize ub: (B, 4*n_ch) and Mb: (B, n_ch, 4, 4) float64 for the unified R^4 kernel."""
        B = len(g1)
        ub = np.ascontiguousarray(self.U[g1].reshape(B, 4 * self.n_ch), dtype=np.float64)
        if self.transport == "SU2":
            Mb = np.ascontiguousarray(quat_to_mat4(self.R[g2]), dtype=np.float64)
        elif self.transport == "U2":
            Mb = np.ascontiguousarray(cmat2_to_mat4(self.R[g2]), dtype=np.float64)
        else:  # SO4 or R4
            Mb = np.ascontiguousarray(self.R[g2], dtype=np.float64)
        return ub, Mb

    def _mouth_to_r32(self, o: np.ndarray) -> np.ndarray:
        B = o.shape[0]
        if self.transport == "U1":
            out = np.empty((B, self.n_out, 2), dtype=np.float64)
            out[..., 0] = o.real
            out[..., 1] = o.imag
            return out.reshape(B, self.real_mouth_dim)
        return o.reshape(B, self.real_mouth_dim)

    def relax(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        chosen_idx: np.ndarray | None = None,
        rewards: np.ndarray | None = None,
        beta: float = 0.0,
        neg_scale: float | None = None,
        x_init: tuple | None = None,
        dt: float = PROD_DT,
        mom: float = PROD_MOM,
        max_steps: int = PROD_FREE_STEPS,
        tol: float = PROD_TOL,
    ) -> tuple[np.ndarray, np.ndarray, np.ndarray, float, int]:
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        ns = self.neg_scale if neg_scale is None else float(neg_scale)
        has_nudge = bool(beta != 0.0 and chosen_idx is not None and rewards is not None)
        rw = np.ascontiguousarray(rewards, dtype=np.int64) if has_nudge else np.zeros(B, dtype=np.int64)

        if self.transport == "U1":
            Ub = np.ascontiguousarray(self.U[g1], dtype=np.complex128)
            Rb = np.ascontiguousarray(self.R[g2], dtype=np.complex128)
            if x_init is None:
                a0 = np.zeros((B, self.n_ch), dtype=np.complex128)
                b0 = np.zeros((B, self.n_ch), dtype=np.complex128)
                o0 = np.zeros((B, self.n_out), dtype=np.complex128)
            else:
                a0, b0, o0 = [np.ascontiguousarray(x, dtype=np.complex128) for x in x_init]
            cc = np.ascontiguousarray(self.codes_u1[chosen_idx], dtype=np.complex128) if has_nudge else np.zeros((B, self.n_out), dtype=np.complex128)
            W_conj = np.ascontiguousarray(np.conj(self.W), dtype=np.complex128)
            Wt = np.ascontiguousarray(self.W.T, dtype=np.complex128)
            return _nb_relax_u1_fast(
                a0, b0, o0, Ub, Rb, W_conj, Wt, cc, rw,
                has_nudge, float(beta), ns, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
            )

        ub, Mb = self._materialize_transport_batch(g1, g2)
        W_mat = self._materialize_W_real()
        Wt = np.ascontiguousarray(W_mat.T, dtype=np.float64)
        if x_init is None:
            a0 = np.zeros((B, 4 * self.n_ch), dtype=np.float64)
            b0 = np.zeros((B, 4 * self.n_ch), dtype=np.float64)
            o0 = np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        else:
            a0, b0, o0 = [np.ascontiguousarray(x, dtype=np.float64) for x in x_init]
        cc = np.ascontiguousarray(self.codes_r32[chosen_idx], dtype=np.float64) if has_nudge else np.zeros((B, self.real_mouth_dim), dtype=np.float64)
        return _nb_relax_r4_unified(
            a0, b0, o0, ub, Mb, W_mat, Wt, cc, rw,
            has_nudge, float(beta), ns, self.K1, self.K2, TRANS_MU, TRANS_G, float(dt), float(mom), int(max_steps), float(tol),
        )

    def mouth_energies(self, o: np.ndarray) -> np.ndarray:
        """Exact Euclidean distance^2 / (2 * n_out_4d) in shared R^32 space -> (B, 8)."""
        o_r = self._mouth_to_r32(o)
        diff = o_r[:, None, :] - self.codes_r32[None, :, :]
        return 0.5 * np.sum(diff * diff, axis=-1) / float(self.n_out_4d)

    def predict(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        tol: float = EVAL_TOL,
        max_steps: int = EVAL_MAX_STEPS,
        log_eval: bool = True,
    ) -> np.ndarray:
        _, _, o_eq, res, steps = self.relax(g1_idx, g2_idx, beta=0.0, max_steps=max_steps, tol=tol)
        if log_eval:
            self.eval_res_log.append(float(res))
            self.eval_steps_log.append(int(steps))
        e = self.mouth_energies(o_eq)
        return np.argmin(e, axis=-1).astype(np.int64)

    def sample_actions(self, o_eq: np.ndarray, temp: float | None = None) -> np.ndarray:
        T = self.mouth_temp if temp is None else float(temp)
        e = self.mouth_energies(o_eq)
        logits = -(e - np.min(e, axis=-1, keepdims=True)) / max(T, 1e-6)
        probs = np.exp(logits)
        probs /= np.sum(probs, axis=-1, keepdims=True)
        cdf = np.cumsum(probs, axis=-1)
        u = self.rng.random(len(o_eq))[:, None]
        return np.argmax(u <= cdf, axis=-1).astype(np.int64)

    def compute_ep_gradients(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        chosen: np.ndarray,
        rewards: np.ndarray,
        beta: float | None = None,
        neg_scale: float | None = None,
        dt: float = PROD_DT,
        mom: float = PROD_MOM,
        free_steps: int = PROD_FREE_STEPS,
        nudge_steps: int = PROD_NUDGE_STEPS,
        tol: float = PROD_TOL,
        x0_cache: tuple | None = None,
    ) -> dict:
        """Exact two-phase symmetric EP chain-rule gradients (gW, gU, gR) for all 9 cells."""
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        B = len(g1)
        b_val = self.beta if beta is None else float(beta)
        ns = self.neg_scale if neg_scale is None else float(neg_scale)

        if x0_cache is None:
            a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=dt, mom=mom, max_steps=free_steps, tol=tol)
        else:
            a0, b0, o0, r0, s0 = x0_cache

        ap, bp, op, rp, sp = self.relax(
            g1, g2, chosen_idx=chosen, rewards=rewards, beta=+b_val, neg_scale=ns,
            x_init=(a0, b0, o0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol,
        )
        am, bm, om, rm, sm = self.relax(
            g1, g2, chosen_idx=chosen, rewards=rewards, beta=-b_val, neg_scale=ns,
            x_init=(a0, b0, o0), dt=dt, mom=mom, max_steps=nudge_steps, tol=tol,
        )
        denom = 2.0 * b_val * B

        if self.transport == "U1":
            gW = -(op.T @ np.conj(bp) - om.T @ np.conj(bm)) / denom
            gU_s = -self.K1 * (ap - am) / (2.0 * b_val)
            gR_s = -self.K2 * (bp * np.conj(ap) - bm * np.conj(am)) / (2.0 * b_val)
            gU = np.zeros_like(self.U)
            gR = np.zeros_like(self.R)
            for s in range(self.n_symbols):
                m1 = (g1 == s)
                if np.any(m1):
                    gU[s] = np.sum(gU_s[m1], axis=0) / B
                m2 = (g2 == s)
                if np.any(m2):
                    gR[s] = np.sum(gR_s[m2], axis=0) / B
        else:
            # 1. Ambient gradient w.r.t. full (32, 16) real readout matrix W_mat
            gW_mat = -(op.T @ bp - om.T @ bm) / denom  # (32, 16)
            gW_blk = gW_mat.reshape(self.n_out, 4, self.n_ch, 4).transpose(0, 2, 1, 3)
            if self.readout == "H_lin":
                gW = mat4_grad_to_quat(gW_blk)        # (n_out, n_ch, 4)
            else:  # R_lin
                gW = np.ascontiguousarray(gW_blk)     # (n_out, n_ch, 4, 4)

            # 2. Ambient gradients w.r.t. ub (B, n_ch, 4) and Mb (B, n_ch, 4, 4)
            ap4 = ap.reshape(B, self.n_ch, 4)
            am4 = am.reshape(B, self.n_ch, 4)
            bp4 = bp.reshape(B, self.n_ch, 4)
            bm4 = bm.reshape(B, self.n_ch, 4)

            gu_s = -self.K1 * (ap4 - am4) / (2.0 * b_val)  # (B, n_ch, 4)
            gM_s = -self.K2 * (
                np.einsum("sci,scj->scij", bp4, ap4)
                - np.einsum("sci,scj->scij", bm4, am4)
            ) / (2.0 * b_val)  # (B, n_ch, 4, 4)

            gu_sym = np.zeros((self.n_symbols, self.n_ch, 4), dtype=np.float64)
            gM_sym = np.zeros((self.n_symbols, self.n_ch, 4, 4), dtype=np.float64)
            for s in range(self.n_symbols):
                m1 = (g1 == s)
                if np.any(m1):
                    gu_sym[s] = np.sum(gu_s[m1], axis=0) / B
                m2 = (g2 == s)
                if np.any(m2):
                    gM_sym[s] = np.sum(gM_s[m2], axis=0) / B

            # 3. Exact chain rule into transport parameters (U, R)
            gU = gu_sym  # direct R^4 / S^3 coordinates for ALL four transports!
            if self.transport == "SU2":
                gR = mat4_grad_to_quat(gM_sym)
            elif self.transport == "U2":
                gR = mat4_grad_to_cmat2(gM_sym)
            else:  # SO4 or R4
                gR = gM_sym

        return {
            "gW": gW,
            "gU": gU,
            "gR": gR,
            "free_res": float(r0),
            "pos_res": float(rp),
            "neg_res": float(rm),
            "free_steps": int(s0),
            "pos_steps": int(sp),
            "neg_steps": int(sm),
        }

    def project_tangent_U(self, U: np.ndarray, gU: np.ndarray) -> np.ndarray:
        if self.transport == "U1":
            return gU - np.real(np.conj(gU) * U) * U
        elif self.transport in ("SU2", "SO4", "U2"):
            # All compact transports have left-input u on S^3
            return gU - np.sum(gU * U, axis=-1, keepdims=True) * U
        else:  # R4 Euclidean
            return gU

    def retract_U(self, U: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = U - step
        if self.transport == "U1":
            return Y / np.maximum(np.abs(Y), 1e-12)
        elif self.transport in ("SU2", "SO4", "U2"):
            return q_normalize(Y)
        else:  # R4 Euclidean with safety norm bound
            if self.max_r4_spec_norm > 0.0:
                nrm = np.linalg.norm(Y, axis=-1)
                over = nrm > self.max_r4_spec_norm
                if np.any(over):
                    self.r4_clip_hits += int(np.sum(over))
                    Y[over] *= (self.max_r4_spec_norm / nrm[over])[..., None]
            return Y

    def project_tangent_R(self, R: np.ndarray, gR: np.ndarray) -> np.ndarray:
        if self.transport == "SU2":
            return gR - np.sum(gR * R, axis=-1, keepdims=True) * R
        elif self.transport == "U1":
            return gR - np.real(np.conj(gR) * R) * R
        elif self.transport == "U2":
            Gh = np.swapaxes(np.conj(gR), -2, -1)
            return 0.5 * (gR - R @ Gh @ R)
        elif self.transport == "SO4":
            Gt = np.swapaxes(gR, -2, -1)
            return 0.5 * (gR - R @ Gt @ R)
        else:  # R4 Euclidean
            return gR

    def retract_R(self, R: np.ndarray, step: np.ndarray) -> np.ndarray:
        Y = R - step
        if self.transport == "SU2":
            return q_normalize(Y)
        elif self.transport == "U1":
            return Y / np.maximum(np.abs(Y), 1e-12)
        elif self.transport == "U2":
            return polar_retract_u2(Y)
        elif self.transport == "SO4":
            return polar_retract_so4(Y)
        else:  # R4 unconstrained with safety spectral bound (logged if ever triggered)
            if self.max_r4_spec_norm > 0.0:
                svals = np.linalg.svd(Y, compute_uv=False)
                smax = np.max(svals, axis=-1)
                over = smax > self.max_r4_spec_norm
                if np.any(over):
                    self.r4_clip_hits += int(np.sum(over))
                    scale = (self.max_r4_spec_norm / smax[over])[..., None, None]
                    Y[over] *= scale
            return Y

    def learn_step(
        self,
        g1_idx: np.ndarray,
        g2_idx: np.ndarray,
        oracle,
        lr_W: float,
        lr_op: float,
        wd_W: float,
        wd_op: float = 0.0,
        beta: float | None = None,
        neg_scale: float | None = None,
        temp: float | None = None,
        tol: float = PROD_TOL,
        free_steps: int = PROD_FREE_STEPS,
        nudge_steps: int = PROD_NUDGE_STEPS,
    ) -> float:
        """
        One batch step of strictly binary-reward two-phase symmetric EP with EXACT
        ambient-metric embedding-Gram normalization (SU2 4x, U2 2x, SO4/R4 1x; H_lin 4x, R_lin 1x).
        """
        g1 = np.asarray(g1_idx, dtype=np.int64)
        g2 = np.asarray(g2_idx, dtype=np.int64)
        a0, b0, o0, r0, s0 = self.relax(g1, g2, beta=0.0, dt=PROD_DT, max_steps=free_steps, tol=tol)
        chosen = self.sample_actions(o0, temp=temp)
        rewards = oracle.query_batch(g1, g2, chosen)

        ns = self.neg_scale if neg_scale is None else float(neg_scale)
        if ns == 0.0 and not np.any(rewards == 1):
            return 0.0

        grads = self.compute_ep_gradients(
            g1, g2, chosen, rewards, beta=beta, neg_scale=ns,
            dt=PROD_DT, free_steps=free_steps, nudge_steps=nudge_steps, tol=tol,
            x0_cache=(a0, b0, o0, r0, s0),
        )
        self.free_res_log.append(grads["free_res"])
        self.nudge_res_log.append(max(grads["pos_res"], grads["neg_res"]))
        self.free_steps_log.append(grads["free_steps"])
        self.nudge_steps_log.append(max(grads["pos_steps"], grads["neg_steps"]))

        # Gram-normalized update for W:
        # In ambient M_4(R) Frobenius metric: dW_mat = -lr_W * (Pi(gW_mat) + wd_W * W_mat)
        self.W = self.W - lr_W * (grads["gW"] / self.gram_W + wd_W * self.W)

        # Gram-normalized updates for U (gram_U = 1.0) and R (gram_R in {4, 2, 1})
        gU = grads["gU"]
        gR = grads["gR"] / self.gram_R
        if self.transport == "R4" and wd_op > 0.0:
            gU = gU + wd_op * self.U
            gR = gR + wd_op * self.R

        gU_tan = self.project_tangent_U(self.U, gU)
        gR_tan = self.project_tangent_R(self.R, gR)
        self.U = self.retract_U(self.U, lr_op * gU_tan)
        self.R = self.retract_R(self.R, lr_op * gR_tan)

        return float(np.mean(rewards))

    def max_op_spec_norm(self) -> float:
        if self.transport == "SU2":
            return float(max(np.max(np.linalg.norm(self.U, axis=-1)), np.max(np.linalg.norm(self.R, axis=-1))))
        elif self.transport == "U1":
            return float(max(np.max(np.abs(self.U)), np.max(np.abs(self.R))))
        else:
            s_r = np.max(np.linalg.svd(self.R, compute_uv=False))
            s_u = np.max(np.linalg.norm(self.U, axis=-1))
            return float(max(s_r, s_u))

    def min_so4_det(self) -> float | None:
        if self.transport == "SO4":
            return float(np.min(np.linalg.det(self.R)))
        return None


# =============================================================================
# Exact Mechanism Diagnostics: Homomorphism Residuals, Commutators, Center Trace
# =============================================================================

def compute_homomorphism_diagnostics(
    model: CenterpieceTransportEP,
    table: np.ndarray,
    group_name: str,
) -> dict:
    """
    Compute exact gauge-invariant representation diagnostics for learned operators R(g):
      In our EP energy, b(g1, g2) ~ R(g2) u(g1), so an exact group representation satisfies
      the anti-homomorphism R(g2) G R(g1) = R(g1 * g2) for gauge matrix G = R(e)^{-1}.

      1. `orth_gauge_anti_res`: For compact orthogonal transports (and pinv-normalized R4),
         R_hat(g) = R(e)^{-1} R(g) (with R_hat(e) = I_4), exact mean Frobenius residual:
           (1/64) sum_{g,h} ||R_hat(h) R_hat(g) - R_hat(g*h)||_F
      2. `orth_gauge_hom_res`: Opposite-order residual:
           (1/64) sum_{g,h} ||R_hat(g) R_hat(h) - R_hat(g*h)||_F
      3. `opt_gauge_rel_anti_res`: Exact linear-least-squares gauge G* in M_4(R) minimizing
           RMS ||R(h) G R(g) - R(g*h)||_F / RMS ||R(g)||_F
         (100% invariant to scalar rescaling and arbitrary orthogonal gauges; works cleanly for R4!).
      4. `opt_gauge_rel_hom_res`: Same with opposite order R(g) G R(h) - R(g*h).
      5. `commutator_norm`: Mean Frobenius commutator (1/64) sum_{g,h} ||R_hat(g) R_hat(h) - R_hat(h) R_hat(g)||_F
         (and scale-normalized `opt_gauge_rel_comm` using G*).
      6. `center_trace`: Mean normalized trace (1/4) tr(R_hat(z)) for z in Z(G) \ {e}
         (-1.0 = faithful 2D/4D irrep, +1.0 = abelianized quotient rep, 0.0 = mixed irrep).
      7. `r_rms_frob`: Mean Frobenius norm of R(g) (2.0 identically for all orthogonal operators).
    """
    if model.transport == "U1":
        # Exact U(1) gauge-fixed residual: R_hat(g) = conj(R(e)) * R(g)
        R_hat = np.conj(model.R[0:1, :]) * model.R  # (8, n_ch)
        ch_anti = []
        ch_z_tr = []
        z_idx = 1 if group_name == "Q8" else (2 if group_name == "D4" else None)
        for c in range(model.n_ch):
            rh = R_hat[:, c]
            s_err = 0.0
            for g in range(8):
                for h in range(8):
                    gh = int(table[g, h])
                    s_err += abs(rh[h] * rh[g] - rh[gh])
            ch_anti.append(s_err / 64.0)
            if z_idx is not None:
                ch_z_tr.append(float(rh[z_idx].real))
        return {
            "orth_gauge_anti_res_mean": float(np.mean(ch_anti)),
            "orth_gauge_anti_res_min": float(np.min(ch_anti)),
            "orth_gauge_hom_res_mean": float(np.mean(ch_anti)),
            "opt_gauge_rel_anti_res_mean": float(np.mean(ch_anti)),
            "opt_gauge_rel_hom_res_mean": float(np.mean(ch_anti)),
            "commutator_norm_mean": 0.0,
            "opt_gauge_rel_comm_mean": 0.0,
            "center_trace_mean": float(np.mean(ch_z_tr)) if ch_z_tr else None,
            "center_trace_min": float(np.min(ch_z_tr)) if ch_z_tr else None,
            "center_trace_per_ch": ch_z_tr if ch_z_tr else None,
            "r_rms_frob_mean": 1.0,
        }

    R_all = model.materialize_R_mat4()  # (8, n_ch, 4, 4)
    z_idx = 1 if group_name == "Q8" else (2 if group_name == "D4" else None)

    anti_list, hom_list, comm_list = [], [], []
    opt_anti_list, opt_hom_list, opt_comm_list = [], [], []
    z_tr_list, rms_list = [], []

    for c in range(model.n_ch):
        Rc = R_all[:, c, :, :]  # (8, 4, 4)
        rms_frob = float(np.sqrt(np.mean(np.sum(Rc * Rc, axis=(-2, -1)))))
        rms_list.append(rms_frob)

        # 1. Identity-gauge R_hat(g) = R(e)^{-1} R(g) (exact R(e)^T for orthogonal SU2/SO4/U2)
        Re = Rc[0]
        if model.transport in ("SU2", "SO4", "U2"):
            Re_inv = Re.T
        else:
            Re_inv = np.linalg.pinv(Re, rcond=1e-6)
        R_hat = np.einsum("ij,gjk->gik", Re_inv, Rc)

        # Normalize scale of R_hat for R4 if Re was non-unit norm? No, R_hat(e) = I_4 automatically!
        e_anti = 0.0
        e_hom = 0.0
        e_comm = 0.0
        for g in range(8):
            for h in range(8):
                gh = int(table[g, h])
                rh_rg = R_hat[h] @ R_hat[g]
                rg_rh = R_hat[g] @ R_hat[h]
                e_anti += float(np.linalg.norm(rh_rg - R_hat[gh], ord="fro"))
                e_hom += float(np.linalg.norm(rg_rh - R_hat[gh], ord="fro"))
                e_comm += float(np.linalg.norm(rg_rh - rh_rg, ord="fro"))
        anti_list.append(e_anti / 64.0)
        hom_list.append(e_hom / 64.0)
        comm_list.append(e_comm / 64.0)

        if z_idx is not None:
            z_tr_list.append(float(np.trace(R_hat[z_idx]) / 4.0))

        # 2. Scale- and gauge-invariant exact linear least-squares G* in M_4(R):
        # Solve min_G sum_{g,h} || R(h) G R(g) - R(g*h) ||_F^2
        # Using vec(A G B) = (B^T \otimes A) vec(G) -> 16-variable normal equations!
        A_anti = np.zeros((16, 16), dtype=np.float64)
        b_anti = np.zeros(16, dtype=np.float64)
        A_hom = np.zeros((16, 16), dtype=np.float64)
        b_hom = np.zeros(16, dtype=np.float64)
        for g in range(8):
            Rg = Rc[g]
            for h in range(8):
                Rh = Rc[h]
                y = Rc[int(table[g, h])].reshape(16)
                K_anti = np.kron(Rh, Rg.T)   # vec_row(Rh G Rg) = (Rh \otimes Rg^T) vec_row(G)
                A_anti += K_anti.T @ K_anti
                b_anti += K_anti.T @ y
                K_hom = np.kron(Rg, Rh.T)
                A_hom += K_hom.T @ K_hom
                b_hom += K_hom.T @ y

        G_anti = np.linalg.lstsq(A_anti + 1e-12 * np.eye(16), b_anti, rcond=None)[0].reshape(4, 4)
        G_hom = np.linalg.lstsq(A_hom + 1e-12 * np.eye(16), b_hom, rcond=None)[0].reshape(4, 4)

        sq_anti, sq_hom, sq_comm = 0.0, 0.0, 0.0
        for g in range(8):
            for h in range(8):
                gh = int(table[g, h])
                d_a = Rc[h] @ G_anti @ Rc[g] - Rc[gh]
                d_h = Rc[g] @ G_hom @ Rc[h] - Rc[gh]
                d_c = Rc[h] @ G_anti @ Rc[g] - Rc[g] @ G_anti @ Rc[h]
                sq_anti += float(np.sum(d_a * d_a))
                sq_hom += float(np.sum(d_h * d_h))
                sq_comm += float(np.sum(d_c * d_c))
        denom = max(rms_frob, 1e-12)
        opt_anti_list.append(float(np.sqrt(sq_anti / 64.0) / denom))
        opt_hom_list.append(float(np.sqrt(sq_hom / 64.0) / denom))
        opt_comm_list.append(float(np.sqrt(sq_comm / 64.0) / denom))

    return {
        "orth_gauge_anti_res_mean": float(np.mean(anti_list)),
        "orth_gauge_anti_res_min": float(np.min(anti_list)),
        "orth_gauge_hom_res_mean": float(np.mean(hom_list)),
        "opt_gauge_rel_anti_res_mean": float(np.mean(opt_anti_list)),
        "opt_gauge_rel_anti_res_min": float(np.min(opt_anti_list)),
        "opt_gauge_rel_hom_res_mean": float(np.mean(opt_hom_list)),
        "commutator_norm_mean": float(np.mean(comm_list)),
        "opt_gauge_rel_comm_mean": float(np.mean(opt_comm_list)),
        "center_trace_mean": float(np.mean(z_tr_list)) if z_tr_list else None,
        "center_trace_min": float(np.min(z_tr_list)) if z_tr_list else None,
        "center_trace_per_ch": z_tr_list if z_tr_list else None,
        "r_rms_frob_mean": float(np.mean(rms_list)),
    }


# =============================================================================
# Exact Finite-Difference EP Gradcheck (Init AND Real-Training-Batch Checkpoints!)
# =============================================================================

def _real_inner(A: np.ndarray, B: np.ndarray) -> float:
    if np.iscomplexobj(A) or np.iscomplexobj(B):
        return float(np.sum(np.real(np.conj(A) * B)))
    return float(np.sum(A * B))


def _loss_scalar(model: CenterpieceTransportEP, o_eq: np.ndarray, chosen: np.ndarray, rewards: np.ndarray, neg_scale: float) -> float:
    B = len(chosen)
    o_r = model._mouth_to_r32(o_eq)
    c_r = model.codes_r32[chosen]
    tot = 0.0
    for s in range(B):
        if rewards[s] == 1:
            d = o_r[s] - c_r[s]
            tot += 0.5 * float(np.dot(d, d))
        else:
            tot += float(neg_scale) * float(np.dot(o_r[s], c_r[s]))
    return tot / float(B)


def run_ep_gradcheck_on_model(
    model: CenterpieceTransportEP,
    regime: str = "ideal",
    checkpoint_label: str = "init",
    n_dirs: int = 12,
    seed: int = 42,
    batch: tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray] | None = None,
    prod_beta: float | None = None,
    prod_tol: float = PROD_TOL,
    prod_free_steps: int = PROD_FREE_STEPS,
    prod_nudge_steps: int = PROD_NUDGE_STEPS,
) -> dict:
    """
    Exact finite-difference EP gradcheck verifying W, U_tan, and R_tan on ANY
    CenterpieceTransportEP instance.
    Supports BOTH synthetic init batches AND real training batches (g1, g2, chosen, rewards)!
    """
    rng = np.random.default_rng([20261125, 5556, seed])
    if batch is None:
        g1 = np.arange(16, dtype=np.int64) % 8
        g2 = (np.arange(16, dtype=np.int64) * 3 + 1) % 8
        chosen = rng.integers(0, 8, size=16, dtype=np.int64)
        rewards = np.array([1 if i % 3 == 0 else 0 for i in range(16)], dtype=np.int64)
        batch_source = "synthetic_16"
    else:
        g1, g2, chosen, rewards = [np.asarray(x, dtype=np.int64) for x in batch]
        batch_source = f"real_train_batch_{len(g1)}"
    ns = float(model.neg_scale)

    if regime == "ideal":
        beta = 1e-3
        dt = IDEAL_DT
        mom = IDEAL_MOM
        free_steps = IDEAL_MAX_STEPS
        nudge_steps = IDEAL_MAX_STEPS
        tol = IDEAL_TOL
        eps = 1e-6
    elif regime == "finite_beta_prod":
        beta = float(model.beta) if prod_beta is None else float(prod_beta)
        dt = PROD_DT
        mom = PROD_MOM
        free_steps = prod_free_steps
        nudge_steps = prod_nudge_steps
        tol = prod_tol
        eps = 1e-6
    else:
        raise ValueError(f"Unknown regime: {regime}")

    grads = model.compute_ep_gradients(
        g1, g2, chosen, rewards, beta=beta, neg_scale=ns,
        dt=dt, mom=mom, free_steps=free_steps, nudge_steps=nudge_steps, tol=tol,
    )

    def eval_loss_exact() -> float:
        _, _, o_eq, _, _ = model.relax(g1, g2, beta=0.0, dt=IDEAL_DT, mom=IDEAL_MOM, max_steps=IDEAL_MAX_STEPS, tol=IDEAL_TOL)
        return _loss_scalar(model, o_eq, chosen, rewards, ns)

    def rand_like(arr: np.ndarray) -> np.ndarray:
        if np.iscomplexobj(arr):
            return rng.standard_normal(arr.shape) + 1j * rng.standard_normal(arr.shape)
        return rng.standard_normal(arr.shape)

    blocks = {}

    # 1. Readout W (Euclidean in its native subspace H_lin / R_lin / U1_lin)
    ep_W = grads["gW"]
    ep_vals, fd_vals = [], []
    W_orig = model.W.copy()
    for _ in range(n_dirs):
        D = rand_like(W_orig)
        D = D / np.sqrt(max(_real_inner(D, D), 1e-15))
        model.W = W_orig + eps * D
        lp = eval_loss_exact()
        model.W = W_orig - eps * D
        lm = eval_loss_exact()
        model.W = W_orig.copy()
        fd_vals.append((lp - lm) / (2.0 * eps))
        ep_vals.append(_real_inner(ep_W, D))
    ep_v = np.array(ep_vals); fd_v = np.array(fd_vals)
    blocks["W"] = {
        "n_dirs": n_dirs,
        "fd_norm": float(np.linalg.norm(fd_v)),
        "ep_norm": float(np.linalg.norm(ep_v)),
        "cosine": float(np.dot(ep_v, fd_v) / max(np.linalg.norm(ep_v) * np.linalg.norm(fd_v), 1e-15)),
        "rel_err": float(np.linalg.norm(ep_v - fd_v) / max(np.linalg.norm(fd_v), 1e-15)),
    }

    # 2. Transport operators U_tan and R_tan
    for bname, attr, g_amb, proj_fn, retr_fn in [
        ("U_tan", "U", grads["gU"], model.project_tangent_U, model.retract_U),
        ("R_tan", "R", grads["gR"], model.project_tangent_R, model.retract_R),
    ]:
        X_orig = getattr(model, attr).copy()
        g_tan = proj_fn(X_orig, g_amb)
        ep_vals, fd_vals = [], []
        for _ in range(n_dirs):
            D_raw = rand_like(X_orig)
            D = proj_fn(X_orig, D_raw)
            D = D / np.sqrt(max(_real_inner(D, D), 1e-15))
            Xp = retr_fn(X_orig, -eps * D)
            Xm = retr_fn(X_orig, +eps * D)
            setattr(model, attr, Xp)
            lp = eval_loss_exact()
            setattr(model, attr, Xm)
            lm = eval_loss_exact()
            setattr(model, attr, X_orig.copy())
            fd_vals.append((lp - lm) / (2.0 * eps))
            ep_vals.append(_real_inner(g_tan, D))
        ep_v = np.array(ep_vals); fd_v = np.array(fd_vals)
        blocks[bname] = {
            "n_dirs": n_dirs,
            "fd_norm": float(np.linalg.norm(fd_v)),
            "ep_norm": float(np.linalg.norm(ep_v)),
            "cosine": float(np.dot(ep_v, fd_v) / max(np.linalg.norm(ep_v) * np.linalg.norm(fd_v), 1e-15)),
            "rel_err": float(np.linalg.norm(ep_v - fd_v) / max(np.linalg.norm(fd_v), 1e-15)),
        }

    return {
        "cell": cell_name(model.transport, model.readout),
        "transport": model.transport,
        "readout": model.readout,
        "checkpoint": checkpoint_label,
        "batch_source": batch_source,
        "regime": regime,
        "beta": beta,
        "tol": tol,
        "free_res": grads["free_res"],
        "pos_res": grads["pos_res"],
        "neg_res": grads["neg_res"],
        "free_steps": grads["free_steps"],
        "pos_steps": grads["pos_steps"],
        "neg_steps": grads["neg_steps"],
        "max_op_spec_norm": model.max_op_spec_norm(),
        "min_so4_det": model.min_so4_det(),
        "blocks": blocks,
    }

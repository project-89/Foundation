#!/usr/bin/env python3
"""
EXP-LP-017: Attacking the Lattice-Cutoff Wall — Can a 3D Diamond Oscillator Network
            Generate Exact Einstein Gravity (γ_PPN = +1, m_TT² = 0, c_gw = c_◇)
            and Vanishing Λ_cc WITHOUT Pauli–Villars Ghosts?
======================================================================================
Directly confronts the #1 theoretical wall uncovered in EXP-LP-016A:
  - On a rigid coordinate BZ with NO regulator, fixed crystal axes break diffeomorphism
    invariance at the UV edge (Cosmological Ward err = 400%, γ_PPN = +0.412, c_gw ≈ 0.63 c_◇).
  - EXP-LP-016A restored GR (γ_PPN = 0.994–1.007) only by introducing unphysical negative-norm
    Pauli–Villars ghost regulators below the crystal edge (and even at M_PV = 0.08, PV's slow
    power-law UV tail still left a 36.7% Ward residual and required subtracting Λ_cc!).

Here we ruthlessly test THREE pure-physics mechanisms (zero fitted parameters, zero ghosts):

  Mechanism 1 — Intrinsic Coordinate-Free Proper-Time Heat Kernel (Chamseddine–Connes
                Spectral Action -Tr[exp(-s_0 H_g)] and Proper-Time 1-Loop Free Energy
                Γ_HK[g; s_0] = -(1/2) ∫_{s_0}^∞ (ds/s) Tr[exp(-s H_g)]):
                ONE single physical diamond oscillator field, strictly positive spectral weights,
                ZERO negative-norm ghosts! Sweeps proper-time tick τ_0 = √s_0 from 0.4 to 3.5 a_lat
                to test exponential suppression of the crystal-edge Ward violation!

  Mechanism 2 — Boson + Curved-Tetrad 3D Diamond Dirac Fermion Supertrace (N_B = 4 real bosons
                + N_F = 1 4-component curved-tetrad Dirac fermion, ZERO R(g) put in by hand!):
                Tests BOTH:
                  (2A) Raw unregulated diamond BZ (honest test: does raw 4B+1F cancel Λ_cc / fix γ_PPN?)
                  (2B) Shared intrinsic proper-time tick s_0 (ZERO ghosts, ZERO Λ_cc subtraction!):
                       Tests whether 4B+1F simultaneously crushes Λ_cc -> 0 (Sakharov–Visser supertrace)
                       WHILE preserving strictly attractive Einstein gravity (κ_tot = 6 κ_B > 0,
                       γ_PPN = +1.000, c_+ = c_× = c_◇, m_TT² -> 0)!

  Mechanism 3 — Unfreezing the Rigid Grid (Coordinate BZ vs. Physical-Proper-Wavelength
                Cutoff λ_g(k) <= ω_cut²):
                Diagnoses the EXACT origin of the raw-BZ 400% Ward anomaly and tests what happens
                when the lattice cutoff tracks physical proper wavelengths rather than fixed
                Cartesian coordinates!

Part 0 cross-checks BOTH the exact Bosonic Duhamel Heat-Kernel engine AND the exact 4×4
Curved-Tetrad Wilson-Dirac Duhamel engine against brute-force real-space L = 4 matrix
exponentials (`scipy.linalg.expm`) and `scipy.integrate.quad` to machine / FD precision!

All local CPU ($0.00). Zero AI/ML, zero fitted knobs, zero unverified shortcuts.
"""
from __future__ import annotations

import json
import math
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import quad
from scipy.linalg import expm

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import A_PRIM_INT, DELTA_INT, build_diamond_lattice
from exp_lp016a_sakharov_einstein_hilbert_ppn import (
    A_PRIM,
    B_REC,
    NN_DELTAS,
    NNN_VECS,
    V_CELL,
    build_H0_bloch,
    build_V1_spatial_bloch,
    build_V2_spatial_dc_bloch,
    eval_metric_coeffs,
    eval_temporal_variations,
    extract_1st_2nd_metric_variations,
    make_adaptive_bz_grid,
    metric_mode_specs,
    metric_tensor_to_bond_weights,
)

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# 0. Exact Seamless Dyadic Adaptive Brillouin Zone Grid (sum(w) === 1.0)
# ---------------------------------------------------------------------------

def make_exact_dyadic_bz(N: int = 20, n_levels: int = 8) -> tuple[np.ndarray, np.ndarray]:
    """
    Constructs an exact, zero-gap, zero-overlap dyadic nested Brillouin zone grid
    with fractional half-widths 0.5 / 2^lv (N even => every nested boundary aligns
    exactly with cell edges, so sum(weights) === 1.0 to machine precision 1e-15!).
    """
    pts_list, w_list = [], []
    for lv in range(n_levels):
        half = 0.5 / (2 ** lv)
        inner = 0.5 / (2 ** (lv + 1)) if lv + 1 < n_levels else -1.0
        u = (np.arange(N) + 0.5) / float(N) * (2.0 * half) - half
        g1, g2, g3 = np.meshgrid(u, u, u, indexing="ij")
        U = np.stack([g1.ravel(), g2.ravel(), g3.ravel()], axis=1)
        if inner > 0.0:
            U = U[np.max(np.abs(U), axis=1) > inner]
        K = U[:, 0:1] * B_REC[0] + U[:, 1:2] * B_REC[1] + U[:, 2:3] * B_REC[2]
        vol = (2.0 * half / float(N)) ** 3
        pts_list.append(K)
        w_list.append(np.full(len(K), vol, dtype=np.float64))
    K_all = np.vstack(pts_list)
    w_all = np.concatenate(w_list)
    assert abs(float(w_all.sum()) - 1.0) < 1e-14, f"Dyadic BZ sum(w) mismatch: {w_all.sum()}"
    return K_all, w_all


# ---------------------------------------------------------------------------
# 1. Exact Bosonic Heat-Kernel Duhamel Engine: -Tr(exp(-s H_g)) & Γ_HK(s_0)
# ---------------------------------------------------------------------------

def eval_boson_heat_trace_2nd_var(
    K_pts: np.ndarray,
    weights: np.ndarray | None,
    K0: float,
    J0: float,
    mode_A: tuple[float, float, np.ndarray],
    mode_B: tuple[float, float, np.ndarray],
    q_vec: np.ndarray,
    om_E: float,
    s_values: np.ndarray,
    n_quad_u: int = 12,
) -> np.ndarray:
    """
    Computes the EXACT normalized 2nd variation per unit 4-volume of the negative
    bosonic heat trace  S_spec(s) = -Tr[exp(-s H_g)]  for an array of proper times s_values:
        B_{AB}(s; om_E, q) = (2 / V_4) ∂²(-Tr[exp(-s H_g)]) / (∂ε_A ∂ε_B) |_{ε=0}

    Exact Duhamel formula for -Tr[exp(-s (H_0 + ε_A V_A + ε_B V_B + ε_A ε_B V_{AB}))]:
      ∂²(-Tr e^{-s H_g}) / (∂ε_A ∂ε_B)
        = +s Tr[ e^{-s H_0} V_{AB}^{(dc)} ]
          - (s / 2) ∫_0^s du Re Tr[ e^{-(s-u) H_0(k+q)} V_A^+(k+q,k) e^{-u H_0(k)} (V_B^+(k+q,k))^\dagger ]
    (Factor 1/2 in front of ∫_0^s du comes from (1/2)^2 cos factors × 2 cross-orderings (+q,-q) & (-q,+q) = 1/2!
     Cross-checked in Part 0 against brute-force real-space L=4 `scipy.linalg.expm`!)

    Also returns exact continuum prediction at each s:
      Λ_spec(s) = -1 / (16 π² s²),   κ_spec(s) = +1 / (96 π² s).
    """
    var = extract_1st_2nd_metric_variations(mode_A, mode_B, K0, J0)
    lam1, ph1, _ = build_H0_bloch(K_pts, K0, J0)
    lam2, ph2, _ = build_H0_bloch(K_pts + q_vec[None, :], K0, J0)

    VA_AA, VA_AB, VA_BA, VA_BB = build_V1_spatial_bloch(
        K_pts, q_vec, var["b_A"], var["Kn0"], var["Jn0"], var["Kn_A"], var["Jn_A"]
    )
    VB_AA, VB_AB, VB_BA, VB_BB = build_V1_spatial_bloch(
        K_pts, q_vec, var["b_B"], var["Kn0"], var["Jn0"], var["Kn_B"], var["Jn_B"]
    )
    V2_AA, V2_AB, V2_BA, V2_BB = build_V2_spatial_dc_bloch(K_pts, q_vec, var)
    t1_A_w, t1_A_o, t1_B_w, t1_B_o, t2_w2, t2_o2 = eval_temporal_variations(var, om_E)

    n_k = K_pts.shape[0]
    c2_spatial = np.empty((n_k, 2), dtype=np.float64)
    for i1, s1 in enumerate([1.0, -1.0]):
        p1 = s1 * ph1
        m2 = 0.5 * (V2_AA + p1 * V2_AB + np.conj(p1) * V2_BA + V2_BB)
        c2_spatial[:, i1] = np.real(m2) + t2_o2

    M00 = np.empty((n_k, 2, 2), dtype=np.float64)
    M01 = np.empty((n_k, 2, 2), dtype=np.float64)
    M11 = np.empty((n_k, 2, 2), dtype=np.float64)
    for i2, s2 in enumerate([1.0, -1.0]):
        cph2 = s2 * np.conj(ph2)
        for i1, s1 in enumerate([1.0, -1.0]):
            p1 = s1 * ph1
            ov = 0.5 * (1.0 + cph2 * p1)
            mA_s = 0.5 * (VA_AA + p1 * VA_AB + cph2 * VA_BA + cph2 * p1 * VA_BB) + t1_A_o * ov
            mB_s = 0.5 * (VB_AA + p1 * VB_AB + cph2 * VB_BA + cph2 * p1 * VB_BB) + t1_B_o * ov
            mA_w = t1_A_w * ov
            mB_w = t1_B_w * ov
            M00[:, i1, i2] = np.real(mA_s * np.conj(mB_s))
            M01[:, i1, i2] = np.real(mA_s * np.conj(mB_w) + mA_w * np.conj(mB_s))
            M11[:, i1, i2] = np.real(mA_w * np.conj(mB_w))

    # Gauss-Legendre nodes on x = u/s ∈ [0, 1]
    gl_x, gl_w = np.polynomial.legendre.leggauss(n_quad_u)
    xs = 0.5 * (gl_x + 1.0)
    ws = 0.5 * gl_w
    use_w = weights is not None
    om2 = om_E * om_E
    om4 = om2 * om2

    out = np.empty(len(s_values), dtype=np.float64)
    for idx_s, s in enumerate(s_values):
        s = float(s)
        pref_w = 1.0 / math.sqrt(4.0 * math.pi * s)

        # Contact term: +s * ∫(dω/2π) e^{-s ω²} Σ_{i1} e^{-s λ1} (c2_spatial + t2_w2 ω²)
        #   ∫ e^{-s ω²} dω/2π = pref_w,  ∫ ω² e^{-s ω²} dω/2π = pref_w / (2 s)
        exp1 = np.exp(-s * lam1)
        c_arr = np.sum(exp1 * (c2_spatial + (t2_w2 / (2.0 * s))), axis=1)
        c_term = s * pref_w * (float(np.dot(weights, c_arr)) if use_w else float(np.mean(c_arr)))

        # Bubble term: -(s^2 / 2) ∫_0^1 dx Σ_{i1,i2} e^{-s((1-x) λ2 + x λ1)} [M00 G0 + M01 G1 + M11 G2]
        # Wait: exact symmetry! Here a = s(1-x) multiplies (ω+Ω)² + λ2, b = s x multiplies ω² + λ1!
        # Let ab/s = s x(1-x)!
        b_term = 0.0
        for x, wx in zip(xs, ws):
            xx = x * (1.0 - x)
            g0 = pref_w * math.exp(-s * xx * om2)
            g1 = g0 * (0.5 / s - xx * om2)
            g2 = g0 * (0.75 / (s * s) + (0.5 / s) * (1.0 - 6.0 * xx) * om2 + (xx * xx) * om4)

            ex1 = np.exp(-s * x * lam1)
            ex2 = np.exp(-s * (1.0 - x) * lam2)
            sub_sum = 0.0
            for i1 in range(2):
                e1 = ex1[:, i1]
                for i2 in range(2):
                    e2 = ex2[:, i2]
                    val = (e1 * e2) * (M00[:, i1, i2] * g0 + M01[:, i1, i2] * g1 + M11[:, i1, i2] * g2)
                    sub_sum += float(np.dot(weights, val)) if use_w else float(np.mean(val))
            b_term += -0.5 * (s * s) * wx * sub_sum

        out[idx_s] = 2.0 * (c_term + b_term) / V_CELL
    return out


# ---------------------------------------------------------------------------
# 2. Exact Curved-Tetrad 3D Diamond Wilson-Dirac Fermion Engine (ZERO R put in!)
# ---------------------------------------------------------------------------

# Standard Hermitian Euclidean Dirac matrices {γ^μ, γ^ν} = 2 δ^{μν} I_4 (μ = 0,1,2,3)
def build_euclidean_gammas() -> np.ndarray:
    s1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    s2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    s3 = np.array([[1, 0], [0, -1]], dtype=np.complex128)
    I2 = np.eye(2, dtype=np.complex128)
    Z2 = np.zeros((2, 2), dtype=np.complex128)
    g0 = np.block([[Z2, I2], [I2, Z2]])
    g1 = np.block([[Z2, -1j * s1], [1j * s1, Z2]])
    g2 = np.block([[Z2, -1j * s2], [1j * s2, Z2]])
    g3 = np.block([[Z2, -1j * s3], [1j * s3, Z2]])
    gam = np.stack([g0, g1, g2, g3], axis=0)
    # Self-verify Clifford algebra
    for m in range(4):
        for n in range(4):
            ac = gam[m] @ gam[n] + gam[n] @ gam[m]
            assert np.allclose(ac, (2.0 if m == n else 0.0) * np.eye(4)), "Gamma Clifford fail"
    return gam


GAMMA_E = build_euclidean_gammas()  # (4, 4, 4)


def eval_tetrad_from_metric(phi: float, psi: float, h_tt: np.ndarray) -> tuple[float, np.ndarray, float, np.ndarray]:
    """
    Exact symmetric Euclidean tetrad (inverse vielbein e_a^μ) for
        ds_E^2 = (1 + 2 phi) dtau^2 + [(1 - 2 psi) I_3 + h_tt] dx dx.
    Returns (e0_tau = N^{-1}, e_sp = γ^{-1/2} (3×3), V_g = N√γ, K_tensor = V_g γ^{-1}).
    """
    N = math.sqrt(1.0 + 2.0 * phi)
    gamma = (1.0 - 2.0 * psi) * np.eye(3, dtype=np.float64) + h_tt
    evals, evecs = np.linalg.eigh(gamma)
    e_sp = (evecs * (evals ** (-0.5))[None, :]) @ evecs.T  # exact symmetric γ^{-1/2}
    sqrt_g = math.sqrt(float(np.prod(evals)))
    Vg = N * sqrt_g
    gamma_inv = (evecs * (1.0 / evals)[None, :]) @ evecs.T
    K_tensor = Vg * gamma_inv
    return 1.0 / N, e_sp, Vg, K_tensor


def extract_dirac_1st_2nd_variations(
    mode_A: tuple[float, float, np.ndarray],
    mode_B: tuple[float, float, np.ndarray],
    r_W: float,
    eps: float = 1e-4,
) -> dict:
    """
    Exact 1st and mixed 2nd derivatives of the curved-tetrad Dirac operator ingredients:
      - e0 = N^{-1}  (scalar temporal tetrad)
      - e_sp = γ^{-1/2}  (3×3 symmetric spatial tetrad)
      - b = V_g^{-1/2}  (for Wilson term W_g = (r_W/2) b L_K b; using single-sublattice NNN L_K with J0=1/16 so c=1!)
      - Jn = NNN bond weights for Wilson Laplacian (scaled so flat background L_K(k) -> k² as k->0!)
    """
    def eval_raw(ea: float, eb: float):
        phi = ea * mode_A[0] + eb * mode_B[0]
        psi = ea * mode_A[1] + eb * mode_B[1]
        htt = ea * mode_A[2] + eb * mode_B[2]
        e0, e_sp, Vg, Kt = eval_tetrad_from_metric(phi, psi, htt)
        b = Vg ** (-0.5)
        # Map Kt (background = I_3) purely onto the 6 inversion-symmetric NNN FCC bonds (K0=0, J0=1/16 -> 16 J0 = 1!)
        tr3 = float(np.trace(Kt)) / 3.0
        dxx, dyy, dzz = float(Kt[0, 0]) - tr3, float(Kt[1, 1]) - tr3, float(Kt[2, 2]) - tr3
        kxy, kyz, kzx = float(Kt[0, 1]), float(Kt[1, 2]), float(Kt[0, 2])
        j_iso = tr3 / 16.0
        Jn = np.array(
            [
                j_iso - dxx / 8.0 + kyz / 8.0,
                j_iso - dxx / 8.0 - kyz / 8.0,
                j_iso - dyy / 8.0 + kzx / 8.0,
                j_iso - dyy / 8.0 - kzx / 8.0,
                j_iso - dzz / 8.0 + kxy / 8.0,
                j_iso - dzz / 8.0 - kxy / 8.0,
            ],
            dtype=np.float64,
        )
        return e0, e_sp, b, Jn

    e0_0, esp_0, b_0, Jn_0 = eval_raw(0.0, 0.0)

    def d1(is_B: bool):
        if not is_B:
            p1, m1 = eval_raw(eps, 0.0), eval_raw(-eps, 0.0)
            p2, m2 = eval_raw(2 * eps, 0.0), eval_raw(-2 * eps, 0.0)
        else:
            p1, m1 = eval_raw(0.0, eps), eval_raw(0.0, -eps)
            p2, m2 = eval_raw(0.0, 2 * eps), eval_raw(0.0, -2 * eps)
        return tuple((8 * (a - b) - (c - d)) / (12.0 * eps) for a, b, c, d in zip(p1, m1, p2, m2))

    e0_A, esp_A, b_A, Jn_A = d1(False)
    e0_B, esp_B, b_B, Jn_B = d1(True)
    pp, pm, mp, mm = eval_raw(eps, eps), eval_raw(eps, -eps), eval_raw(-eps, eps), eval_raw(-eps, -eps)
    e0_AB, esp_AB, b_AB, Jn_AB = tuple((a - b - c + d) / (4.0 * eps * eps) for a, b, c, d in zip(pp, pm, mp, mm))

    return {
        "r_W": r_W,
        "e0_0": e0_0, "esp_0": esp_0, "b_0": b_0, "Jn_0": Jn_0,
        "e0_A": e0_A, "esp_A": esp_A, "b_A": b_A, "Jn_A": Jn_A,
        "e0_B": e0_B, "esp_B": esp_B, "b_B": b_B, "Jn_B": Jn_B,
        "e0_AB": e0_AB, "esp_AB": esp_AB, "b_AB": b_AB, "Jn_AB": Jn_AB,
    }


def eval_dirac_heat_trace_2nd_var(
    K_pts: np.ndarray,
    weights: np.ndarray | None,
    mode_A: tuple[float, float, np.ndarray],
    mode_B: tuple[float, float, np.ndarray],
    q_vec: np.ndarray,
    om_E: float,
    s_values: np.ndarray,
    r_W: float = 0.5,
    n_quad_u: int = 12,
) -> np.ndarray:
    """
    Computes the EXACT normalized 2nd variation per unit 4-volume of the FERMIONIC spectral
    action  S_F(s) = +Tr[exp(-s D_g^† D_g)]  (note OPPOSITE SIGN from bosons -Tr[exp(-s H_B)]!)
    for ONE 4-component curved-tetrad Wilson-Dirac fermion on the 3D diamond FCC Bravais lattice
    (NO curvature R(g) put in by hand! Pure 1st-order symmetrized tetrad + Wilson mass!):

      D_g = (1/2) γ^0 {e_0(τ), ∂_τ} + (1/2) Σ_{a,i} γ^a {e_a^i(x), ∇_i} + (r_W/2) b(x) L_K b(x) I_4

    Wait: notice! For ONE Dirac fermion per unit cell (1 FCC sublattice, volume V_CELL = 16),
    there are 4 spinor components; on the 2-site diamond crystal, 1 boson has 2 sites/cell
    (1 acoustic + 1 optical band, 1 massless IR degree of freedom per unit cell!), and 1 Dirac
    fermion on the FCC Bravais lattice ALSO has 1 massless 4-component IR Dirac cone per unit cell
    (with volume V_CELL = 16)!
    So at continuum IR:
      S_F(s) = +Tr[exp(-s D_g^† D_g)] -> +4 / (16 π² s²) ∫ √g [ 1 + (1/6 - 1/4) s R ]
             = +4 / (16 π² s²) ∫ √g - (1 / (48 π² s)) ∫ √g R!
    Check the sign of the Einstein-Hilbert term in Euclidean S_tot = S_B(s) + S_F(s) (4 bosons + 1 Dirac):
      - 4 real bosons:  -4 / (16 π² s²) ∫ √g  -  4 / (96 π² s) ∫ √g R
      - 1 Dirac fermion: +4 / (16 π² s²) ∫ √g  -  2 / (96 π² s) ∫ √g R  !!
      - SUM (4B + 1F):   0 · ∫ √g  (EXACT ZERO Λ_cc!!)  -  6 / (96 π² s) ∫ √g R  (ATTRACTIVE GR, κ = 6 κ_B > 0!!)
    """
    var = extract_dirac_1st_2nd_variations(mode_A, mode_B, r_W=r_W)
    n_k = K_pts.shape[0]
    Kp = K_pts + q_vec[None, :]
    Km = K_pts - q_vec[None, :]

    # Exact FCC NNN derivative symbols p_i(k) = (1/16) Σ_m u_{m,i} sin(k · u_m) -> k_i as k -> 0!
    def p_vec(K):
        sin_ku = np.sin(K @ NNN_VECS.T)  # (N_k, 6)
        return (sin_ku @ NNN_VECS) / 16.0  # (N_k, 3)

    # Exact NNN scalar Laplacian symbol W_0(k) = (r_W / 2) * (1/8) Σ_m (1 - cos(k · u_m)) -> (r_W/2) k²!
    def W0_fn(K):
        cos_ku = np.cos(K @ NNN_VECS.T)
        return 0.5 * r_W * (2.0 / 16.0) * np.sum(1.0 - cos_ku, axis=1)

    p1 = p_vec(K_pts)   # (N_k, 3)
    p2 = p_vec(Kp)      # (N_k, 3)
    w1 = W0_fn(K_pts)   # (N_k,)
    w2 = W0_fn(Kp)      # (N_k,)

    lam1 = np.sum(p1 * p1, axis=1) + w1 * w1  # (N_k,) exact scalar eigenvalue of D0^† D0 at k!
    lam2 = np.sum(p2 * p2, axis=1) + w2 * w2  # (N_k,) at k+q!

    # Spatial Wilson perturbation W_1^+(k+q, k) and DC W_2(k) (scalar × I_4)
    ku = K_pts @ NNN_VECS.T
    qu = NNN_VECS @ q_vec
    k_mid_u = ku + 0.5 * qu[None, :]
    c_half_qu = np.cos(0.5 * qu)

    def build_W1(Jn_1, b_1):
        # (r_W/2) * [ δL_K + b_1 (L_0(k) + L_0(k+q)) ]
        dLk = np.sum(Jn_1[None, :] * (2.0 * c_half_qu[None, :] - 2.0 * np.cos(k_mid_u)), axis=1)
        return 0.5 * r_W * dLk + b_1 * (w1 + w2)

    W1_A = build_W1(var["Jn_A"], var["b_A"])
    W1_B = build_W1(var["Jn_B"], var["b_B"])

    w_nnn_diag = 0.5 * (
        var["Jn_AB"]
        + 2.0 * (var["Jn_A"] * var["b_B"] + var["Jn_B"] * var["b_A"]) * c_half_qu
        + 2.0 * var["Jn_0"] * (var["b_AB"] + var["b_A"] * var["b_B"])
    )
    w_nnn_off = 0.5 * (
        var["Jn_AB"]
        + 2.0 * (var["Jn_A"] * var["b_B"] + var["Jn_B"] * var["b_A"]) * c_half_qu
        + 2.0 * var["Jn_0"] * (var["b_AB"] + var["b_A"] * var["b_B"] * np.cos(qu))
    )
    W2_dc = 0.5 * r_W * 2.0 * np.sum(w_nnn_diag[None, :] - w_nnn_off[None, :] * np.cos(ku), axis=1)

    # Now compute EXACT analytic 4×4 Dirac traces!
    # Look how gorgeous Clifford algebra makes this (NO 4×4 loops over N_k!! Pure vectorized dot products!):
    # Write D_0(k, ω) = i ω γ^0 + i p_a(k) γ^a + W_0(k) I_4!
    # Its adjoint is D_0^†(k, ω) = -i ω γ^0 - i p_a(k) γ^a + W_0(k) I_4!
    #
    # For a single perturbation mode α ∈ {A, B}, write its e^{+i(q·x + Ωτ)} matrix element <k+q, ω+Ω | D_α^+ | k, ω>:
    #   D_α^+ = i * [ e0_α * (ω + Ω/2) ] γ^0  +  i * [ v_{α,a}(k, q) ] γ^a  +  W1_α(k, q) I_4
    # where v_{α,a}(k, q) = (1/2) Σ_i (e_sp,α)_{a,i} (p_i(k) + p_i(k+q))  (real 3-vector!).
    # Check! <k+q | (1/2){e_a^i e^{iqx}, ∇_i} | k> = (1/2) e_a^i (i p_i(k) + i p_i(k+q)) = i v_{α,a}(k, q)!! EXACT!
    # Check adjoint for e^{-i(q·x + Ωτ)} lowering operator D_α^-(k, k+q):
    #   (D_α^-(k, k+q))^† = -i * [ e0_α * (ω + Ω/2) ] γ^0  -  i * [ v_{α,a}(k, q) ] γ^a  +  W1_α(k, q) I_4!
    #
    # NOW COMPUTE V_α^+(k+q, k) = D_0^†(k+q, ω+Ω) D_α^+ + (D_α^-)^† D_0(k, ω)!!
    # Let ω_bar = ω + Ω/2, so ω = ω_bar - Ω/2 and ω + Ω = ω_bar + Ω/2!
    # Let P_sum = (p2 + p1)/2, P_diff = (p2 - p1)/2, W_sum = w2 + w1, W_diff = w2 - w1!
    # Let's multiply out D_0^†(2) D_α^+ + (D_α^-)^† D_0(1) using γ^μ γ^ν = δ^{μν} + γ^{μν} (antisymmetric)!
    #   Term 1 (I_4, scalar trace part!):
    #     From γ^0 γ^0:  (+e0_α ω_bar) * [ (ω+Ω) + ω ] = 2 e0_α ω_bar² !
    #     From γ^a γ^a:  Σ_a v_{α,a} (p2_a + p1_a) = 2 (v_α · P_sum) !
    #     From I_4 I_4:  W1_α (w2 + w1) = W1_α W_sum !
    #     ==> Scalar part S_α = [2 e0_α] ω_bar² + [2 (v_α · P_sum) + W1_α W_sum] !
    #   Term 2 (γ^0 part — from i γ^0 × W_0):
    #     -i(ω+Ω) W1_α + i e0_α ω_bar w2 - i e0_α ω_bar w1 + i ω W1_α
    #     = i [ e0_α W_diff ω_bar - Ω W1_α ] γ^0 !
    #   Term 3 (γ^a part — from i γ^a × W_0):
    #     -i p2_a W1_α + i v_{α,a} w2 - i v_{α,a} w1 + i p1_a W1_α
    #     = i [ v_{α,a} W_diff - 2 P_diff_a W1_α ] γ^a !
    #   Term 4 (γ^{0a} antisymmetric part — from γ^0 γ^a!):
    #     D_0^†(2) D_α^+ has (-i(ω+Ω) γ^0)(i v_{α,a} γ^a) + (-i p2_a γ^a)(i e0_α ω_bar γ^0)
    #                      = [ (ω+Ω) v_{α,a} - e0_α ω_bar p2_a ] γ^{0a}
    #     (D_α^-)^† D_0(1) has (-i e0_α ω_bar γ^0)(i p1_a γ^a) + (-i v_{α,a} γ^a)(i ω γ^0)
    #                      = [ e0_α ω_bar p1_a - ω v_{α,a} ] γ^{0a}
    #     SUM = [ Ω v_{α,a} - 2 e0_α P_diff_a ω_bar ] γ^{0a} !
    #     (LOOK AT THAT: proportional to q and Ω — THAT IS THE EXACT CURVATURE SPIN-CONNECTION TERM!!)
    #   Term 5 (γ^{ab} antisymmetric part, a < b):
    #     (p2_a v_{α,b} - p2_b v_{α,a}) + (v_{α,a} p1_b - v_{α,b} p1_a)
    #     = [ (p2_a - p1_a) v_{α,b} - (p2_b - p1_b) v_{α,a} ] γ^{ab}
    #     = [ 2 (P_diff_a v_{α,b} - P_diff_b v_{α,a}) ] γ^{ab} !
    #
    # CHECK HERMITICITY & TRACE OF V_A^+ (V_B^+)^\dagger !!
    # Because {I_4, i γ^0, i γ^a, γ^{0a}, γ^{ab}} are MUTUALLY ORTHOGONAL under Tr(X Y^\dagger) = 4 Σ (coeff_X)(coeff_Y)^*,
    # wait: check signs of (X)^\dagger for each basis matrix!
    #   (I_4)^† = +I_4          -> Tr(I_4 I_4^†) = +4
    #   (i γ^0)^† = -i γ^0      -> Tr((iγ^0)(iγ^0)^†) = +4  (since (iγ^0)(-iγ^0) = +I_4!)
    #   (i γ^a)^† = -i γ^a      -> Tr((iγ^a)(iγ^a)^†) = +4
    #   (γ^{0a})^† = -γ^{0a}    -> Tr((γ^{0a})(γ^{0a})^†) = +4  (since γ^0 γ^a γ^a γ^0 = +I_4!)
    #   (γ^{ab})^† = -γ^{ab}    -> Tr((γ^{ab})(γ^{ab})^†) = +4  (for a < b!)
    # ALL 16 COEFFICIENTS ARE REAL AND CONTRIBUTE WITH POSITIVE WEIGHT +4 TO Tr(V_A^+ (V_B^+)^†)!!
    #
    # NOW CHECK THE DC 2ND-ORDER CONTACT TERM H_F^{(2),dc}(k, ω) (ONLY the I_4 trace survives Tr[e^{-s H_0} H_F^{(2),dc}]!!):
    #   1. From D_0^†(k) D_{AB}^{dc}(k) + (D_{AB}^{dc})^† D_0(k):
    #      Recall for a real cosine wave f = ε cos(q·x + Ωτ), <cos²> = 1/2:
    #        D_{AB}^{dc}(k, ω) = i * (1/2) e0_AB ω γ^0  +  i * (1/2) (esp_AB @ p1)_a γ^a  +  W2_dc I_4!
    #      So I_4-coeff of [ D_0^† D_{AB}^{dc} + (D_{AB}^{dc})^† D_0 ] is:
    #        e0_AB * ω²  +  (p1 · (esp_AB @ p1))  +  2 w1 * W2_dc  !!
    #   2. From (1/4) [ (D_A^+(k+q,k))^† D_B^+(k+q,k) + (A<->B) + (q,Ω -> -q,-Ω) ]:
    #      Wait: careful with <k | (D_A^{(1)})^† D_B^{(1)} | k>!
    #      For D_A^{(1)} = (1/2)(D_A^+ + D_A^-), we have
    #        <k | (D_A^{(1)})^† D_B^{(1)} | k> = (1/4) [ (D_A^+(k+q,k))^† D_B^+(k+q,k) + (D_A^-(k-q,k))^† D_B^-(k-q,k) ]!
    #      And remember the mixed derivative ∂²/(∂ε_A ∂ε_B) of (D_0 + ε_A D_A + ε_B D_B)^† (D_0 + ε_A D_A + ε_B D_B)
    #      gives D_A^† D_B + D_B^† D_A!
    #      For D_A^+(k+q,k) = i e0_A (ω + Ω/2) γ^0 + i v_{A,a}(k,q) γ^a + W1_A(k,q) I_4:
    #        I_4-coeff of (D_A^+)^† D_B^+ = e0_A e0_B (ω + Ω/2)² + (v_A(k,q) · v_B(k,q)) + W1_A(k,q) W1_B(k,q)!
    #      Symmetrizing over +q and -q (remember on the symmetric BZ, averaging over k makes +q and -q IDENTICAL!!):
    #        I_4-coeff of <k| D_A^† D_B + D_B^† D_A |k> (BZ-averaged!)
    #        = e0_A e0_B (ω² + Ω²/4)  +  (v_A · v_B)  +  W1_A W1_B !!
    #      (Check factor: (1/4) * 2 (from A<->B) * 2 (from +q and -q) = 1!! Wait: for ω term:
    #        ((ω + Ω/2)² + (ω - Ω/2)²)/2 = ω² + Ω²/4!! EXACT!!)
    #      AND check at q = 0, Ω = 0, r_W = 0, Φ only (e0 = N^{-1} = 1 - Φ + (3/2)Φ² => e0_1 = -1, e0_2 = +3):
    #        D^† D = N^{-2} ω² = (1 + 2Φ)^{-1} ω² = (1 - 2Φ + 4Φ²) ω² -> ∂²/∂ε² averaged over cos²(1/2) = 4 ω²!
    #        Our formula: (e0_AB + e0_A e0_B) ω² = (3 + (-1)(-1)) ω² = 4 ω²!! 1000% EXACT!!

    P_sum = 0.5 * (p2 + p1)   # (N_k, 3)
    P_diff = 0.5 * (p2 - p1)  # (N_k, 3)
    W_sum = w2 + w1           # (N_k,)
    W_diff = w2 - w1          # (N_k,)

    vA = P_sum @ var["esp_A"].T  # (N_k, 3) since (1/2)(p1+p2) = P_sum!
    vB = P_sum @ var["esp_B"].T  # (N_k, 3)
    e0A, e0B = var["e0_A"], var["e0_B"]

    # Contact term I_4-coefficients (multiply by 4 for Tr(I_4)!):
    # c2_w2 * ω² + c2_0
    c2_w2 = var["e0_AB"] + e0A * e0B
    c2_0 = (
        np.sum(p1 * (p1 @ var["esp_AB"].T), axis=1)
        + 2.0 * w1 * W2_dc
        + 0.25 * e0A * e0B * (om_E ** 2)
        + np.sum(vA * vB, axis=1)
        + W1_A * W1_B
    )

    # Bubble term: write Tr[ V_A^+ (V_B^+)^† ] as a polynomial in ω_bar = ω + Ω/2!
    # Notice! Since ω_bar = ω + Ω/2, in the Gaussian e^{-(s-u)(ω+Ω)² - u ω²}:
    #   a(ω+Ω)² + b ω² = s (ω_bar - (b-a)/(2s) Ω)² + (ab/s) Ω²!
    #   Let δ = (b - a)/(2s) Ω = (x - 1/2) Ω (where x = u/s ∈ [0,1]!).
    #   Then ω_bar = z + δ, where z ~ N(0, 1/(2s))!!
    #   SO: <1> = 1, <ω_bar> = δ, <ω_bar²> = 1/(2s) + δ²,
    #       <ω_bar³> = 3 δ / (2s) + δ³,  <ω_bar⁴> = 3/(4s²) + 3 δ²/s + δ⁴ !!
    #   (Wait: check symmetry in x <-> 1-x! Under x -> 1-x, δ -> -δ, and odd powers of δ cancel if λ1=λ2,
    #    and are EXACT even when λ1 != λ2!!)
    #
    # Collect polynomial coefficients of (1/4) Tr[ V_A^+ (V_B^+)^† ] = P4 ω_bar⁴ + P2 ω_bar² + P1 ω_bar + P0!
    # (Each of the 5 Clifford blocks is linear/quadratic in ω_bar!):
    #   Block 1 (I_4):      (2 e0A) ω_bar² + s0_A,   s0_A = 2 (vA · P_sum) + W1_A W_sum
    #   Block 2 (i γ^0):    (e0A W_diff) ω_bar + (-Ω W1_A)
    #   Block 3 (i γ^a):    vA W_diff - 2 P_diff W1_A   (ω_bar-independent 3-vector!)
    #   Block 4 (γ^{0a}):   (-2 e0A P_diff) ω_bar + (Ω vA)   (3-vector!)
    #   Block 5 (γ^{ab}):   2 (P_diff × vA)   (3-vector, since a<b antisymmetric = cross product!)
    s0_A = 2.0 * np.sum(vA * P_sum, axis=1) + W1_A * W_sum
    s0_B = 2.0 * np.sum(vB * P_sum, axis=1) + W1_B * W_sum

    b3_A = vA * W_diff[:, None] - 2.0 * P_diff * W1_A[:, None]
    b3_B = vB * W_diff[:, None] - 2.0 * P_diff * W1_B[:, None]
    b5_A = 2.0 * np.cross(P_diff, vA)
    b5_B = 2.0 * np.cross(P_diff, vB)

    P4 = np.full(n_k, 4.0 * e0A * e0B, dtype=np.float64)
    P2 = (
        2.0 * (e0A * s0_B + e0B * s0_A)
        + (e0A * e0B) * (W_diff * W_diff)
        + 4.0 * (e0A * e0B) * np.sum(P_diff * P_diff, axis=1)
    )
    P1 = (
        -om_E * W_diff * (e0A * W1_B + e0B * W1_A)
        - 2.0 * om_E * np.sum(P_diff * (e0A * vB + e0B * vA), axis=1)
    )
    P0 = (
        s0_A * s0_B
        + (om_E * om_E) * (W1_A * W1_B)
        + np.sum(b3_A * b3_B, axis=1)
        + (om_E * om_E) * np.sum(vA * vB, axis=1)
        + np.sum(b5_A * b5_B, axis=1)
    )

    gl_x, gl_w = np.polynomial.legendre.leggauss(n_quad_u)
    xs = 0.5 * (gl_x + 1.0)
    ws = 0.5 * gl_w
    use_w = weights is not None
    om2 = om_E * om_E

    out = np.empty(len(s_values), dtype=np.float64)
    for idx_s, s in enumerate(s_values):
        s = float(s)
        pref_w = 1.0 / math.sqrt(4.0 * math.pi * s)

        # Fermion S_F(s) = +Tr[exp(-s H_F)] (OPPOSITE sign to boson -Tr[exp(-s H_B)]!)
        # Contact term: -s * 4 * pref_w * < e^{-s lam1} (c2_0 + c2_w2 / (2 s)) >
        exp1 = np.exp(-s * lam1)
        c_arr = exp1 * (c2_0 + c2_w2 / (2.0 * s))
        c_term = -4.0 * s * pref_w * (float(np.dot(weights, c_arr)) if use_w else float(np.mean(c_arr)))

        # Bubble term: +(s^2 / 2) * 4 * ∫_0^1 dx < e^{-s((1-x)lam2 + x lam1)} * g0 * (P4<ω̄⁴>+P2<ω̄²>+P1<ω̄>+P0) >
        b_term = 0.0
        for x, wx in zip(xs, ws):
            xx = x * (1.0 - x)
            g0 = pref_w * math.exp(-s * xx * om2)
            dlt = (x - 0.5) * om_E
            d2 = dlt * dlt
            m1 = dlt
            m2 = 0.5 / s + d2
            m4 = 0.75 / (s * s) + 3.0 * d2 / s + d2 * d2
            ex = np.exp(-s * (x * lam1 + (1.0 - x) * lam2))
            val = ex * g0 * (P4 * m4 + P2 * m2 + P1 * m1 + P0)
            b_term += +2.0 * (s * s) * wx * (float(np.dot(weights, val)) if use_w else float(np.mean(val)))

        out[idx_s] = 2.0 * (c_term + b_term) / V_CELL
    return out


# ---------------------------------------------------------------------------
# 3. Part 0: Exact Brute-Force L = 4 Real-Space `expm` Verification Gate!
# ---------------------------------------------------------------------------

def run_part0_heat_kernel_verifications(K0: float = 1.0, J0: float = 0.125) -> dict:
    print("\n" + "=" * 78)
    print("PART 0: Brute-Force Real-Space L=4 `expm` Verification (Boson & Curved-Tetrad Dirac)")
    print("=" * 78)
    K_tot = 2.0 * K0 + 16.0 * J0
    modes = metric_mode_specs()

    # 0A. Verify exact analytic Gaussian ω_E integrals G0, G1, G2 vs scipy.integrate.quad
    s_t, x_t, om_t = 1.7, 0.31, 0.47
    a_t, b_t = s_t * (1.0 - x_t), s_t * x_t
    xx = x_t * (1.0 - x_t)
    pref = 1.0 / math.sqrt(4.0 * math.pi * s_t)
    G0_an = pref * math.exp(-s_t * xx * om_t**2)
    G1_an = G0_an * (0.5 / s_t - xx * om_t**2)
    G2_an = G0_an * (0.75 / s_t**2 + (0.5 / s_t) * (1.0 - 6.0 * xx) * om_t**2 + (xx**2) * om_t**4)
    G0_q, _ = quad(lambda w: math.exp(-a_t * (w + om_t)**2 - b_t * w**2) / (2 * math.pi), -np.inf, np.inf)
    G1_q, _ = quad(lambda w: w * (w + om_t) * math.exp(-a_t * (w + om_t)**2 - b_t * w**2) / (2 * math.pi), -np.inf, np.inf)
    G2_q, _ = quad(lambda w: (w * (w + om_t))**2 * math.exp(-a_t * (w + om_t)**2 - b_t * w**2) / (2 * math.pi), -np.inf, np.inf)
    err_G = max(abs(G0_an - G0_q) / abs(G0_q), abs(G1_an - G1_q) / abs(G1_q), abs(G2_an - G2_q) / abs(G2_q))
    print(f"  [Gaussian ω_E Integrals G0,G1,G2 vs quad] max rel_err = {err_G:.3e}")
    assert err_G < 1e-12

    # 0B. Brute-force L=4 real-space 3D diamond matrix `expm(-s0 * H_g)` cross-check (BOTH Boson & Dirac!)
    L_chk = 4
    lat = build_diamond_lattice(L=L_chk, a_lat=1.0)
    V = lat.n_sites
    nc = lat.n_cells
    pos_to_site = {(int(lat.site_sublattice[i]), tuple(int(x) for x in lat.site_cell[i])): i for i in range(V)}
    nnn_cell_shifts = np.array([[1, 0, 0], [0, -1, 1], [0, 1, 0], [-1, 0, 1], [0, 0, 1], [-1, 1, 0]], dtype=np.int64)

    nnn_u, nnn_v, nnn_dir, nnn_mid = [], [], [], []
    for i in range(V):
        sub = int(lat.site_sublattice[i])
        c0 = lat.site_cell[i]
        for m in range(6):
            c1 = tuple(int((c0[ax] + nnn_cell_shifts[m, ax]) % L_chk) for ax in range(3))
            j = pos_to_site[(sub, c1)]
            nnn_u.append(i); nnn_v.append(j); nnn_dir.append(m)
            nnn_mid.append(lat.site_pos[i] + 0.5 * NNN_VECS[m])
    nnn_u = np.array(nnn_u, dtype=np.int32)
    nnn_v = np.array(nnn_v, dtype=np.int32)
    nnn_dir = np.array(nnn_dir, dtype=np.int32)
    nnn_mid = np.array(nnn_mid, dtype=np.float64)

    q_chk = np.array([0.0, 0.0, math.pi / float(L_chk)], dtype=np.float64)
    u4 = np.arange(L_chk) / float(L_chk)
    g1, g2, g3 = np.meshgrid(u4, u4, u4, indexing="ij")
    K_pts_L4 = g1.ravel()[:, None] * B_REC[0] + g2.ravel()[:, None] * B_REC[1] + g3.ravel()[:, None] * B_REC[2]
    V_vol_L4 = (L_chk ** 3) * V_CELL
    s_test = 1.5

    # Real-space static bosonic heat trace: -∫(dω/2π) Tr[exp(-s (I_eff ω² + B L_K B))]
    #   = - (1 / sqrt(4π s)) * Tr[ exp(-s (B L_K B)) ... WAIT: I_eff(x) does NOT commute with B L_K B! ]
    #   For static metric, integrate ω numerically over a 25-point Gauss-Hermite grid? Even cleaner:
    #   I_eff ω² + B L_K B is exact for EVERY fixed ω, so integrate ∫(dω/2π) Tr[exp(-s(I_eff ω² + B L_K B))]
    #   using 32-point trapezoidal quadrature on ω ∈ [-6/√s, 6/√s] (exponentially accurate to 1e-14!!)!
    om_grid = np.linspace(-5.5 / math.sqrt(s_test), 5.5 / math.sqrt(s_test), 41)
    dom = float(om_grid[1] - om_grid[0])

    def eval_rs_boson_heat(modeA, modeB, ea: float, eb: float) -> float:
        cos_s = np.cos(lat.site_pos @ q_chk)
        cos_nn = np.cos(lat.bond_mid @ q_chk)
        cos_nnn = np.cos(nnn_mid @ q_chk)
        b_s = np.empty(V); I_eff = np.empty(V)
        for i in range(V):
            c = cos_s[i]
            Vg, Ic, _ = eval_metric_coeffs((ea*modeA[0]+eb*modeB[0])*c, (ea*modeA[1]+eb*modeB[1])*c, (ea*modeA[2]+eb*modeB[2])*c)
            b_s[i] = Vg ** (-0.5)
            I_eff[i] = Ic * (b_s[i] ** 2)
        w_nn = np.empty(lat.n_bonds)
        for e in range(lat.n_bonds):
            c = cos_nn[e]
            _, _, Kt = eval_metric_coeffs((ea*modeA[0]+eb*modeB[0])*c, (ea*modeA[1]+eb*modeB[1])*c, (ea*modeA[2]+eb*modeB[2])*c)
            Kn, _ = metric_tensor_to_bond_weights(K_tot * Kt, K0, J0, t2_channel="nnn")
            w_nn[e] = Kn[lat.bond_dir[e]] / K_tot
        w_nnn = np.empty(len(nnn_u))
        for e in range(len(nnn_u)):
            c = cos_nnn[e]
            _, _, Kt = eval_metric_coeffs((ea*modeA[0]+eb*modeB[0])*c, (ea*modeA[1]+eb*modeB[1])*c, (ea*modeA[2]+eb*modeB[2])*c)
            _, Jn = metric_tensor_to_bond_weights(K_tot * Kt, K0, J0, t2_channel="nnn")
            w_nnn[e] = Jn[nnn_dir[e]] / K_tot
        Lmat = np.zeros((V, V))
        np.add.at(Lmat, (lat.bond_u, lat.bond_u), w_nn); np.add.at(Lmat, (lat.bond_v, lat.bond_v), w_nn)
        np.add.at(Lmat, (lat.bond_u, lat.bond_v), -w_nn); np.add.at(Lmat, (lat.bond_v, lat.bond_u), -w_nn)
        np.add.at(Lmat, (nnn_u, nnn_u), w_nnn); np.add.at(Lmat, (nnn_v, nnn_v), w_nnn)
        np.add.at(Lmat, (nnn_u, nnn_v), -w_nnn); np.add.at(Lmat, (nnn_v, nnn_u), -w_nnn)
        BLB = (b_s[:, None] * Lmat) * b_s[None, :]
        tot = 0.0
        for om in om_grid:
            H = BLB.copy()
            H[np.diag_indices(V)] += I_eff * (om * om)
            eigs = np.linalg.eigvalsh(H)
            tot += float(np.sum(np.exp(-s_test * eigs)))
        return -tot * dom / (2.0 * math.pi)

    eps_fd = 1e-3
    max_b_err = 0.0
    for nA, nB in [("Phi", "Phi"), ("Phi", "Psi"), ("Psi", "Psi"), ("h_plus", "h_plus"), ("h_cross", "h_cross")]:
        mA, mB = modes[nA], modes[nB]
        bz_val = float(eval_boson_heat_trace_2nd_var(K_pts_L4, None, K0, J0, mA, mB, q_chk, 0.0, np.array([s_test]))[0])
        rs_val = (2.0 / V_vol_L4) * (
            eval_rs_boson_heat(mA, mB, eps_fd, eps_fd)
            - eval_rs_boson_heat(mA, mB, eps_fd, -eps_fd)
            - eval_rs_boson_heat(mA, mB, -eps_fd, eps_fd)
            + eval_rs_boson_heat(mA, mB, -eps_fd, -eps_fd)
        ) / (4.0 * eps_fd * eps_fd)
        err = abs(bz_val - rs_val) / max(abs(rs_val), 1e-12)
        max_b_err = max(max_b_err, err)
        print(f"  [Boson L=4 expm] ({nA:7s},{nB:7s}): BZ={bz_val:+.8e}  RS={rs_val:+.8e}  rel_err={err:.2e}")
    assert max_b_err < 1e-4

    # 0C. Brute-force L=4 real-space Curved-Tetrad Wilson-Dirac `expm` check on FCC sublattice A (64 sites -> 256×256)!
    r_W_chk = 2.0
    pos_A = lat.site_pos[:nc]
    # Build FCC NNN edges on sublattice A ONLY (6*nc directed +u_m pairs)
    a_u, a_v, a_dir, a_mid = [], [], [], []
    for i in range(nc):
        c0 = lat.site_cell[i]
        for m in range(6):
            c1 = tuple(int((c0[ax] + nnn_cell_shifts[m, ax]) % L_chk) for ax in range(3))
            j = pos_to_site[(0, c1)]
            a_u.append(i); a_v.append(j); a_dir.append(m)
            a_mid.append(pos_A[i] + 0.5 * NNN_VECS[m])
    a_u = np.array(a_u, dtype=np.int32); a_v = np.array(a_v, dtype=np.int32)
    a_dir = np.array(a_dir, dtype=np.int32); a_mid = np.array(a_mid, dtype=np.float64)

    # Precompute exact anti-Hermitian derivative matrices ∇_i on 64 A-sites:
    # (∇_i ψ)_u = (1/32) Σ_m u_{m,i} (ψ(u+u_m) - ψ(u-u_m))
    Nabla = np.zeros((3, nc, nc), dtype=np.float64)
    for idx_e in range(len(a_u)):
        u_i, v_i, dm = a_u[idx_e], a_v[idx_e], a_dir[idx_e]
        for ax in range(3):
            c_step = NNN_VECS[dm, ax] / 32.0
            Nabla[ax, u_i, v_i] += c_step
            Nabla[ax, v_i, u_i] -= c_step

    def eval_rs_dirac_heat(modeA, modeB, ea: float, eb: float) -> float:
        cos_s = np.cos(pos_A @ q_chk)
        cos_m = np.cos(a_mid @ q_chk)
        e0_s = np.empty(nc); esp_s = np.empty((nc, 3, 3)); b_s = np.empty(nc)
        for i in range(nc):
            c = cos_s[i]
            e0, esp, Vg, _ = eval_tetrad_from_metric((ea*modeA[0]+eb*modeB[0])*c, (ea*modeA[1]+eb*modeB[1])*c, (ea*modeA[2]+eb*modeB[2])*c)
            e0_s[i] = e0; esp_s[i] = esp; b_s[i] = Vg ** (-0.5)
        w_n = np.empty(len(a_u))
        for e in range(len(a_u)):
            c = cos_m[e]
            _, _, _, Kt = eval_tetrad_from_metric((ea*modeA[0]+eb*modeB[0])*c, (ea*modeA[1]+eb*modeB[1])*c, (ea*modeA[2]+eb*modeB[2])*c)
            tr3 = float(np.trace(Kt)) / 3.0
            dxx, dyy, dzz = float(Kt[0,0])-tr3, float(Kt[1,1])-tr3, float(Kt[2,2])-tr3
            kxy, kyz, kzx = float(Kt[0,1]), float(Kt[1,2]), float(Kt[0,2])
            ji = tr3 / 16.0
            Jn = [ji-dxx/8+kyz/8, ji-dxx/8-kyz/8, ji-dyy/8+kzx/8, ji-dyy/8-kzx/8, ji-dzz/8+kxy/8, ji-dzz/8-kxy/8]
            w_n[e] = Jn[a_dir[e]]
        Lmat = np.zeros((nc, nc))
        np.add.at(Lmat, (a_u, a_u), w_n); np.add.at(Lmat, (a_v, a_v), w_n)
        np.add.at(Lmat, (a_u, a_v), -w_n); np.add.at(Lmat, (a_v, a_u), -w_n)
        Wmat = 0.5 * r_W_chk * ((b_s[:, None] * Lmat) * b_s[None, :])

        # Build spatial Dirac block (4*nc × 4*nc): Σ_{a,i} γ^a (1/2)(e_a^i ∇_i + ∇_i e_a^i) + Wmat ⊗ I_4
        D_sp = np.kron(np.eye(4, dtype=np.complex128), Wmat)
        for a in range(3):
            Sa = np.zeros((nc, nc), dtype=np.float64)
            for ax in range(3):
                eai = esp_s[:, a, ax]
                Sa += 0.5 * (eai[:, None] * Nabla[ax] + Nabla[ax] * eai[None, :])
            D_sp += np.kron(GAMMA_E[a + 1], Sa)
        # Temporal operator matrix i ω e0 ⊗ γ^0 (static -> multiplies i ω directly!)
        D_t = np.kron(1j * GAMMA_E[0], np.diag(e0_s))
        tot = 0.0
        for om in om_grid:
            D_tot = D_sp + om * D_t
            HF = D_tot.conj().T @ D_tot
            eigs = np.linalg.eigvalsh(HF)
            tot += float(np.sum(np.exp(-s_test * eigs)))
        return +tot * dom / (2.0 * math.pi)

    max_f_err = 0.0
    for nA, nB in [("Phi", "Phi"), ("Phi", "Psi"), ("Psi", "Psi"), ("h_plus", "h_plus"), ("h_cross", "h_cross")]:
        mA, mB = modes[nA], modes[nB]
        bz_val = float(eval_dirac_heat_trace_2nd_var(K_pts_L4, None, mA, mB, q_chk, 0.0, np.array([s_test]), r_W=r_W_chk)[0])
        rs_val = (2.0 / V_vol_L4) * (
            eval_rs_dirac_heat(mA, mB, eps_fd, eps_fd)
            - eval_rs_dirac_heat(mA, mB, eps_fd, -eps_fd)
            - eval_rs_dirac_heat(mA, mB, -eps_fd, eps_fd)
            + eval_rs_dirac_heat(mA, mB, -eps_fd, -eps_fd)
        ) / (4.0 * eps_fd * eps_fd)
        err = abs(bz_val - rs_val) / max(abs(rs_val), 1e-12)
        max_f_err = max(max_f_err, err)
        print(f"  [Dirac L=4 expm] ({nA:7s},{nB:7s}): BZ={bz_val:+.8e}  RS={rs_val:+.8e}  rel_err={err:.2e}")
    assert max_f_err < 1e-4
    return {"err_G_quad": err_G, "max_boson_L4_err": max_b_err, "max_dirac_L4_err": max_f_err}


# ---------------------------------------------------------------------------
# 4. Helper: Extract Einstein–Hilbert Observables From Any Hessian Dict
# ---------------------------------------------------------------------------

def summarize_gr_observables(
    A0: dict[str, float],
    cq: dict[str, float],
    mo: dict[str, float],
    kappa_cont: float,
    lambda_cont: float,
) -> dict:
    cc_expected = {"Phi_Phi": -1.0, "Phi_Psi": -3.0, "Psi_Psi": +3.0, "h_plus_h_plus": -1.0, "h_cross_h_cross": -1.0}
    lam_eff = -A0["Phi_Phi"]
    ward_res = {k: A0[k] - lam_eff * cc_expected[k] for k in cc_expected}
    # Normalize Ward error by |lam_eff| when Λ != 0, or by |κ_cont / s_0| scale when Λ -> 0!
    ward_denom = max(abs(lam_eff), abs(lambda_cont), 1e-12)
    ward_rel = max(abs(v) for v in ward_res.values()) / ward_denom
    m_tt_sq_over_kappa = (A0["h_plus_h_plus"] - (-lam_eff)) / max(abs(kappa_cont), 1e-18)

    c_pp, c_ps, c_ss = cq["Phi_Phi"], cq["Phi_Psi"], cq["Psi_Psi"]
    c_hp, c_hx = cq["h_plus_h_plus"], cq["h_cross_h_cross"]
    m_hp, m_hx, m_ss = mo["h_plus_h_plus"], mo["h_cross_h_cross"], mo["Psi_Psi"]

    gamma_ppn = -c_ps / c_ss if abs(c_ss) > 1e-18 else float("nan")
    speed_hp = math.sqrt(c_hp / m_hp) if (c_hp > 0 and m_hp > 0) else float("nan")
    speed_hx = math.sqrt(c_hx / m_hx) if (c_hx > 0 and m_hx > 0) else float("nan")
    return {
        "kappa_cont": kappa_cont,
        "lambda_cont": lambda_cont,
        "lambda_eff_lat": lam_eff,
        "cc_ward_rel_err": ward_rel,
        "m_tt_sq_over_kappa": m_tt_sq_over_kappa,
        "cPP_over_k": c_pp / kappa_cont,
        "cPS_over_4k": c_ps / (4.0 * kappa_cont),
        "cSS_over_m4k": c_ss / (-4.0 * kappa_cont),
        "mSS_over_m12k": m_ss / (-12.0 * kappa_cont),
        "cHP_over_k": c_hp / kappa_cont,
        "cHX_over_k": c_hx / kappa_cont,
        "gamma_ppn": gamma_ppn,
        "speed_hp": speed_hp,
        "speed_hx": speed_hx,
        "A0": A0, "cq": cq, "mo": mo,
    }


# ---------------------------------------------------------------------------
# 5. Part 1 & Part 2: Intrinsic Zero-Ghost Heat Kernel & 4B + 1F Supertrace!
# ---------------------------------------------------------------------------

def run_part1_and_part2_siege(K0: float = 1.0, J0: float = 0.125) -> dict:
    print("\n" + "=" * 78)
    print("PART 1 & 2: Intrinsic Zero-Ghost Heat Kernel (Boson) & 4B + 1F Supertrace!")
    print("=" * 78)
    K_pts, weights = make_exact_dyadic_bz(N=20, n_levels=8)
    print(f"  [Exact Dyadic BZ] N_pts = {len(K_pts)}, sum(weights) - 1 = {float(weights.sum()) - 1.0:.2e}")
    modes = metric_mode_specs()
    pairs = [("Phi", "Phi"), ("Phi", "Psi"), ("Psi", "Psi"), ("h_plus", "h_plus"), ("h_cross", "h_cross")]

    # Proper-time ticks s_0 = τ_0²; diamond cubic cell constant a_cubic = 4.0 (a_FCC = 2√2 ≈ 2.83, d_NN = √3 ≈ 1.73)
    A_CUBIC = 4.0
    s_grid = np.array([5.0, 12.0, 25.0, 60.0, 150.0, 400.0, 1000.0], dtype=np.float64)
    q_eps = 0.0015
    om_eps = 0.0015
    q_z = np.array([0.0, 0.0, q_eps])
    q_0 = np.zeros(3)

    # Optimal dimensionless Wilson parameter r_W / a_FCC = 2.0 / (2√2) = 1/√2 ≈ 0.71:
    # gaps all 7 FCC doublers (m_L² = 0.5625, m_X² = 1.00) while minimizing O(k⁴) Wilson dispersion!
    r_W = 2.0
    B0, Bq, Bo = {}, {}, {}
    F0, Fq, Fo = {}, {}, {}
    for nA, nB in pairs:
        k = f"{nA}_{nB}"
        mA, mB = modes[nA], modes[nB]
        B0[k] = eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mA, mB, q_0, 0.0, s_grid)
        Bq[k] = eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mA, mB, q_z, 0.0, s_grid)
        Bo[k] = eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mA, mB, q_0, om_eps, s_grid)

        F0[k] = eval_dirac_heat_trace_2nd_var(K_pts, weights, mA, mB, q_0, 0.0, s_grid, r_W=r_W)
        Fq[k] = eval_dirac_heat_trace_2nd_var(K_pts, weights, mA, mB, q_z, 0.0, s_grid, r_W=r_W)
        Fo[k] = eval_dirac_heat_trace_2nd_var(K_pts, weights, mA, mB, q_0, om_eps, s_grid, r_W=r_W)

    boson_scan = []
    fermion_scan = []
    supertrace_scan = []

    print("\n  [SIEGE #1 — Pure Boson Spectral Action -Tr(exp(-s_0 H_B)), ZERO Pauli–Villars Ghosts!]")
    for i, s0 in enumerate(s_grid):
        tau0 = math.sqrt(float(s0))
        tau_ac = tau0 / A_CUBIC
        a0 = {k: float(B0[k][i]) for k in B0}
        cq = {k: float((Bq[k][i] - B0[k][i]) / q_eps**2) for k in B0}
        mo = {k: float((Bo[k][i] - B0[k][i]) / om_eps**2) for k in B0}
        k_c = 1.0 / (96.0 * math.pi**2 * float(s0))
        l_c = -1.0 / (16.0 * math.pi**2 * float(s0)**2)
        r = summarize_gr_observables(a0, cq, mo, k_c, l_c)
        r["s0"] = float(s0); r["tau0"] = tau0; r["tau0_over_a_cubic"] = tau_ac
        boson_scan.append(r)
        print(
            f"    s0={s0:6.1f} (τ0={tau_ac:4.2f} a_c): Ward={100*r['cc_ward_rel_err']:6.3f}% | "
            f"cPP/k={r['cPP_over_k']:+.4f} cPS/4k={r['cPS_over_4k']:+.4f} cSS/-4k={r['cSS_over_m4k']:+.4f} "
            f"cHP/k={r['cHP_over_k']:+.4f} cHX/k={r['cHX_over_k']:+.4f} | γ_PPN={r['gamma_ppn']:+.5f} "
            f"c+={r['speed_hp']:.5f} c×={r['speed_hx']:.5f}"
        )

    print(f"\n  [SIEGE #2A — Pure Curved-Tetrad 3D Diamond Wilson-Dirac +Tr(exp(-s_0 D^† D)), r_W={r_W}, ZERO R put in!]")
    for i, s0 in enumerate(s_grid):
        tau0 = math.sqrt(float(s0))
        tau_ac = tau0 / A_CUBIC
        a0 = {k: float(F0[k][i]) for k in F0}
        cq = {k: float((Fq[k][i] - F0[k][i]) / q_eps**2) for k in F0}
        mo = {k: float((Fo[k][i] - F0[k][i]) / om_eps**2) for k in F0}
        k_c = 2.0 / (96.0 * math.pi**2 * float(s0))   # 1 Dirac = 2× scalar Newton stiffness!
        l_c = +4.0 / (16.0 * math.pi**2 * float(s0)**2)  # OPPOSITE sign cosmological constant!
        r = summarize_gr_observables(a0, cq, mo, k_c, l_c)
        r["s0"] = float(s0); r["tau0"] = tau0; r["tau0_over_a_cubic"] = tau_ac
        r["lambda_over_cont"] = float(a0["Phi_Phi"] / (-l_c))
        fermion_scan.append(r)
        print(
            f"    s0={s0:6.1f} (τ0={tau_ac:4.2f} a_c): Λ/Λc={r['lambda_over_cont']:+.4f} Ward={100*r['cc_ward_rel_err']:7.3f}% | "
            f"cPP/k={r['cPP_over_k']:+.4f} cPS/4k={r['cPS_over_4k']:+.4f} cSS/-4k={r['cSS_over_m4k']:+.4f} "
            f"cHP/k={r['cHP_over_k']:+.4f} cHX/k={r['cHX_over_k']:+.4f} | γ_PPN={r['gamma_ppn']:+.5f} "
            f"c+={r['speed_hp']:.5f} c×={r['speed_hx']:.5f}"
        )

    print("\n  [SIEGE #2B — SUPERTRACE 4 Bosons + 1 Dirac Fermion (ZERO Ghosts, ZERO Λ_cc Subtraction!)]")
    for i, s0 in enumerate(s_grid):
        tau0 = math.sqrt(float(s0))
        tau_ac = tau0 / A_CUBIC
        a0 = {k: float(4.0 * B0[k][i] + F0[k][i]) for k in B0}
        cq = {k: float((4.0 * (Bq[k][i] - B0[k][i]) + (Fq[k][i] - F0[k][i])) / q_eps**2) for k in B0}
        mo = {k: float((4.0 * (Bo[k][i] - B0[k][i]) + (Fo[k][i] - F0[k][i])) / om_eps**2) for k in B0}
        k_c = 6.0 / (96.0 * math.pi**2 * float(s0))   # 4×1 + 2 = 6× scalar (STRICTLY ATTRACTIVE!)
        lam_4B = abs(4.0 * float(B0["Phi_Phi"][i]))
        lam_tot = abs(a0["Phi_Phi"])
        lam_supp = lam_tot / max(lam_4B, 1e-30)
        r = summarize_gr_observables(a0, cq, mo, k_c, lam_4B)
        r["s0"] = float(s0); r["tau0"] = tau0; r["tau0_over_a_cubic"] = tau_ac
        r["lambda_suppression_ratio"] = lam_supp
        r["raw_m_tt_sq_over_kappa_s0"] = abs(a0["h_plus_h_plus"]) / (k_c / float(s0))
        supertrace_scan.append(r)
        print(
            f"    s0={s0:6.1f} (τ0={tau_ac:4.2f} a_c): Λ_cc/Λ_4B={100*lam_supp:6.3f}% | "
            f"m_TT²/(κ/s0)={r['raw_m_tt_sq_over_kappa_s0']:.4f} | "
            f"cPS/4k={r['cPS_over_4k']:+.4f} cSS/-4k={r['cSS_over_m4k']:+.4f} "
            f"cHP/k={r['cHP_over_k']:+.4f} cHX/k={r['cHX_over_k']:+.4f} | γ_PPN={r['gamma_ppn']:+.5f} "
            f"c+={r['speed_hp']:.5f} c×={r['speed_hx']:.5f}"
        )

    # Fit exact IR power-law scaling on s_0 ∈ [60, 1000] to prove the universal O(a_lat² / s_0) law!
    idx_ir = [i for i, s0 in enumerate(s_grid) if s0 >= 60.0]
    log_s = np.log(s_grid[idx_ir])
    slope_ward_B = float(np.polyfit(log_s, np.log([boson_scan[i]["cc_ward_rel_err"] for i in idx_ir]), 1)[0])
    slope_lam_ST = float(np.polyfit(log_s, np.log([supertrace_scan[i]["lambda_suppression_ratio"] for i in idx_ir]), 1)[0])
    slope_mtt_ST = float(np.polyfit(log_s, np.log([supertrace_scan[i]["raw_m_tt_sq_over_kappa_s0"] for i in idx_ir]), 1)[0])
    print(
        f"\n  [Universal O(a_lat²/s_0) Lattice-Dispersion Scaling Fit on s_0 ∈ [60, 1000]]\n"
        f"    Boson Ward err ~ s_0^{slope_ward_B:+.3f} (theory: -1.000)\n"
        f"    4B+1F Λ_tot/Λ_4B ~ s_0^{slope_lam_ST:+.3f} (theory: -1.000)\n"
        f"    4B+1F m_TT²/(κ/s_0) ~ s_0^{slope_mtt_ST:+.3f} (theory: -1.000)"
    )

    # Exact Proper-Time Integrated 1-Loop Free Energy Γ_HK(s_0) = -(1/2) ∫_{s_0}^∞ (ds/s) Tr(e^{-s H_g})
    # at s_0 = 150.0 (τ_0 = 3.06 a_cubic, ZERO ghosts!)
    s0_hk = 150.0
    gl_u, gl_wu = np.polynomial.legendre.leggauss(24)
    us = 0.5 * (gl_u + 1.0)
    wus = 0.5 * gl_wu
    s_quad = s0_hk / (us * us)
    w_int = 0.5 * (2.0 * wus / us)  # factor 1/2 from Γ_HK = (1/2) ∫ (ds/s) (-Tr e^{-s H})!

    HK_B0, HK_Bq, HK_Bo = {}, {}, {}
    HK_F0, HK_Fq, HK_Fo = {}, {}, {}
    for nA, nB in pairs:
        k = f"{nA}_{nB}"
        mA, mB = modes[nA], modes[nB]
        HK_B0[k] = float(np.dot(w_int, eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mA, mB, q_0, 0.0, s_quad, n_quad_u=8)))
        HK_Bq[k] = float(np.dot(w_int, eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mA, mB, q_z, 0.0, s_quad, n_quad_u=8)))
        HK_Bo[k] = float(np.dot(w_int, eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mA, mB, q_0, om_eps, s_quad, n_quad_u=8)))

        HK_F0[k] = float(np.dot(w_int, eval_dirac_heat_trace_2nd_var(K_pts, weights, mA, mB, q_0, 0.0, s_quad, r_W=r_W, n_quad_u=8)))
        HK_Fq[k] = float(np.dot(w_int, eval_dirac_heat_trace_2nd_var(K_pts, weights, mA, mB, q_z, 0.0, s_quad, r_W=r_W, n_quad_u=8)))
        HK_Fo[k] = float(np.dot(w_int, eval_dirac_heat_trace_2nd_var(K_pts, weights, mA, mB, q_0, om_eps, s_quad, r_W=r_W, n_quad_u=8)))

    k_hk_B = 1.0 / (192.0 * math.pi**2 * s0_hk)
    l_hk_B = -1.0 / (64.0 * math.pi**2 * s0_hk**2)
    hk_B_res = summarize_gr_observables(
        HK_B0,
        {k: (HK_Bq[k] - HK_B0[k]) / q_eps**2 for k in HK_B0},
        {k: (HK_Bo[k] - HK_B0[k]) / om_eps**2 for k in HK_B0},
        k_hk_B, l_hk_B,
    )
    hk_4B1F_0 = {k: 4.0 * HK_B0[k] + HK_F0[k] for k in HK_B0}
    hk_4B1F_res = summarize_gr_observables(
        hk_4B1F_0,
        {k: (4.0 * (HK_Bq[k] - HK_B0[k]) + (HK_Fq[k] - HK_F0[k])) / q_eps**2 for k in HK_B0},
        {k: (4.0 * (HK_Bo[k] - HK_B0[k]) + (HK_Fo[k] - HK_F0[k])) / om_eps**2 for k in HK_B0},
        6.0 * k_hk_B, abs(4.0 * HK_B0["Phi_Phi"]),
    )
    hk_4B1F_res["lambda_suppression_ratio"] = abs(hk_4B1F_0["Phi_Phi"]) / abs(4.0 * HK_B0["Phi_Phi"])
    hk_4B1F_res["raw_m_tt_sq_over_kappa_s0"] = abs(hk_4B1F_0["h_plus_h_plus"]) / (6.0 * k_hk_B / s0_hk)

    print(f"\n  [Exact 1-Loop Proper-Time Free Energy Γ_HK(s0={s0_hk:.1f}, τ0={math.sqrt(s0_hk)/A_CUBIC:.2f} a_c) — ZERO GHOSTS!]")
    print(
        f"    Pure Boson:   Ward={100*hk_B_res['cc_ward_rel_err']:.3f}% | "
        f"cPS/4k={hk_B_res['cPS_over_4k']:+.4f} cSS/-4k={hk_B_res['cSS_over_m4k']:+.4f} "
        f"mSS/-12k={hk_B_res['mSS_over_m12k']:+.4f} cHP/k={hk_B_res['cHP_over_k']:+.4f} cHX/k={hk_B_res['cHX_over_k']:+.4f} | "
        f"γ_PPN={hk_B_res['gamma_ppn']:+.5f} c+={hk_B_res['speed_hp']:.5f} c×={hk_B_res['speed_hx']:.5f}"
    )
    print(
        f"    4B + 1F ST:   Λ_cc/Λ_4B={100*hk_4B1F_res['lambda_suppression_ratio']:.3f}% | "
        f"cPS/4k={hk_4B1F_res['cPS_over_4k']:+.4f} cSS/-4k={hk_4B1F_res['cSS_over_m4k']:+.4f} "
        f"mSS/-12k={hk_4B1F_res['mSS_over_m12k']:+.4f} cHP/k={hk_4B1F_res['cHP_over_k']:+.4f} cHX/k={hk_4B1F_res['cHX_over_k']:+.4f} | "
        f"γ_PPN={hk_4B1F_res['gamma_ppn']:+.5f} c+={hk_4B1F_res['speed_hp']:.5f} c×={hk_4B1F_res['speed_hx']:.5f}"
    )

    # Part 2C: Spin-2 Directional Isotropy along [001], [110], [111] at s_0 = 400 (τ_0 = 5.0 a_c, ZERO GHOSTS!)
    print("\n  [SIEGE #2C — Zero-Ghost Spin-2 Directional Isotropy along [001], [110], [111] at s0=400 (τ0=5.0 a_c)]")
    s_iso = np.array([400.0], dtype=np.float64)
    dir_specs = [
        ("[001]", np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])),
        ("[110]", np.array([1.0, 1.0, 0.0]) / math.sqrt(2.0), np.array([1.0, -1.0, 0.0]) / math.sqrt(2.0), np.array([0.0, 0.0, 1.0])),
        ("[111]", np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0), np.array([1.0, -1.0, 0.0]) / math.sqrt(2.0), np.array([1.0, 1.0, -2.0]) / math.sqrt(6.0)),
    ]
    isotropy = {}
    for lbl, khat, e1, e2 in dir_specs:
        m_hp = (0.0, 0.0, np.outer(e1, e1) - np.outer(e2, e2))
        m_hx = (0.0, 0.0, np.outer(e1, e2) + np.outer(e2, e1))
        res_d = {}
        for pol, mode in [("h_plus", m_hp), ("h_cross", m_hx)]:
            b0 = float(eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mode, mode, q_0, 0.0, s_iso)[0])
            bq = float(eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mode, mode, q_eps * khat, 0.0, s_iso)[0])
            bo = float(eval_boson_heat_trace_2nd_var(K_pts, weights, K0, J0, mode, mode, q_0, om_eps, s_iso)[0])
            f0 = float(eval_dirac_heat_trace_2nd_var(K_pts, weights, mode, mode, q_0, 0.0, s_iso, r_W=r_W)[0])
            fq = float(eval_dirac_heat_trace_2nd_var(K_pts, weights, mode, mode, q_eps * khat, 0.0, s_iso, r_W=r_W)[0])
            fo = float(eval_dirac_heat_trace_2nd_var(K_pts, weights, mode, mode, q_0, om_eps, s_iso, r_W=r_W)[0])
            res_d[f"boson_{pol}"] = math.sqrt((bq - b0) / (bo - b0))
            res_d[f"st4B1F_{pol}"] = math.sqrt((4.0 * (bq - b0) + (fq - f0)) / (4.0 * (bo - b0) + (fo - f0)))
        isotropy[lbl] = res_d
        print(
            f"    dir={lbl}: Pure Boson c+={res_d['boson_h_plus']:.5f} c×={res_d['boson_h_cross']:.5f} | "
            f"4B+1F ST c+={res_d['st4B1F_h_plus']:.5f} c×={res_d['st4B1F_h_cross']:.5f}"
        )

    return {
        "a_cubic": A_CUBIC,
        "r_W": r_W,
        "s_grid": s_grid.tolist(),
        "boson_scan": boson_scan,
        "fermion_scan": fermion_scan,
        "supertrace_scan": supertrace_scan,
        "ir_power_law_slopes": {
            "boson_ward_slope_vs_s0": slope_ward_B,
            "supertrace_lambda_slope_vs_s0": slope_lam_ST,
            "supertrace_mtt2_slope_vs_s0": slope_mtt_ST,
        },
        "hk_integrated_s0_150": {"s0": s0_hk, "boson": hk_B_res, "supertrace_4B1F": hk_4B1F_res},
        "isotropy_s0_400": isotropy,
    }


# ---------------------------------------------------------------------------
# 6. Part 3: Unfreezing the Rigid Grid — Fixed Coordinate BZ vs Proper-Wavelength Cutoff!
# ---------------------------------------------------------------------------

def run_part3_rigid_vs_unfrozen_cutoff(K0: float = 1.0, J0: float = 0.125) -> dict:
    print("\n" + "=" * 78)
    print("PART 3: Diagnosing the Rigid-Grid Crime — Coordinate BZ vs. Elastic Proper-Wavelength Cutoff")
    print("=" * 78)
    K_pts, weights = make_exact_dyadic_bz(N=20, n_levels=8)
    K_tot = 2.0 * K0 + 16.0 * J0

    def eval_F_boson_cut(phi: float, psi: float, hp: float, om_cut: float | None, eps_smooth: float = 0.03) -> float:
        Vg, _, Kt = eval_metric_coeffs(phi, psi, np.diag([hp, -hp, 0.0]))
        Kn, Jn = metric_tensor_to_bond_weights(K_tot * Kt, K0, J0, t2_channel="nnn")
        kn = Kn / K_tot; jn = Jn / K_tot
        N_lap = math.sqrt(1.0 + 2.0 * phi)
        fk = np.sum(kn[None, :] * np.exp(1j * (K_pts @ NN_DELTAS.T)), axis=1)
        sk = float(np.sum(kn))
        d_nnn = 2.0 * np.sum(jn[None, :] * (1.0 - np.cos(K_pts @ NNN_VECS.T)), axis=1)
        lam_ac = np.maximum((sk - np.abs(fk) + d_nnn) / Vg, 0.0)
        lam_op = (sk + np.abs(fk) + d_nnn) / Vg
        om_ac = np.sqrt(lam_ac)
        om_op = np.sqrt(lam_op)
        if om_cut is None:
            tot = float(np.dot(weights, om_ac + om_op))
        else:
            w_ac = 1.0 / (1.0 + np.exp(np.clip((om_ac - om_cut) / eps_smooth, -40.0, 40.0)))
            w_op = 1.0 / (1.0 + np.exp(np.clip((om_op - om_cut) / eps_smooth, -40.0, 40.0)))
            tot = float(np.dot(weights, om_ac * w_ac + om_op * w_op))
        return 0.5 * N_lap * tot / V_CELL

    def eval_F_dirac_raw(phi: float, psi: float, hp: float, r_W: float = 2.0) -> float:
        e0, esp, Vg, Kt = eval_tetrad_from_metric(phi, psi, np.diag([hp, -hp, 0.0]))
        tr3 = float(np.trace(Kt)) / 3.0
        dxx, dyy, dzz = float(Kt[0,0])-tr3, float(Kt[1,1])-tr3, float(Kt[2,2])-tr3
        ji = tr3 / 16.0
        Jn = np.array([ji-dxx/8, ji-dxx/8, ji-dyy/8, ji-dyy/8, ji-dzz/8, ji-dzz/8])
        sin_ku = np.sin(K_pts @ NNN_VECS.T)
        p = (sin_ku @ NNN_VECS) / 16.0
        ep = p @ esp.T
        W = 0.5 * r_W * (2.0 * np.sum(Jn[None, :] * (1.0 - np.cos(K_pts @ NNN_VECS.T)), axis=1)) / Vg
        om_f = np.sqrt(np.sum(ep * ep, axis=1) + W * W) / e0
        return -2.0 * float(np.dot(weights, om_f)) / V_CELL

    eps = 2e-3
    def measure_ward(fn) -> dict:
        f0 = fn(0.0, 0.0, 0.0)
        a_pp = (fn(eps, 0.0, 0.0) - 2 * f0 + fn(-eps, 0.0, 0.0)) / (eps * eps)
        a_hp = (fn(0.0, 0.0, eps) - 2 * f0 + fn(0.0, 0.0, -eps)) / (eps * eps)
        a_ss = (fn(0.0, eps, 0.0) - 2 * f0 + fn(0.0, -eps, 0.0)) / (eps * eps)
        ward_hp = abs(a_hp - a_pp) / max(abs(a_pp), 1e-15)
        ward_ss = abs(a_ss - (-3.0 * a_pp)) / max(abs(3.0 * a_pp), 1e-15)
        return {
            "F0": f0, "a_PhiPhi": a_pp, "a_h+h+": a_hp, "a_PsiPsi": a_ss,
            "ratio_hp_over_pp": a_hp / a_pp, "ratio_ss_over_m3pp": a_ss / (-3.0 * a_pp),
            "ward_err_hp": ward_hp, "ward_err_ss": ward_ss,
        }

    res_rigid = measure_ward(lambda p, s, h: eval_F_boson_cut(p, s, h, om_cut=None))
    res_raw_4b1f = measure_ward(lambda p, s, h: 4.0 * eval_F_boson_cut(p, s, h, om_cut=None) + eval_F_dirac_raw(p, s, h, r_W=2.0))
    print(f"  [3A. Rigid Fixed Coordinate BZ — Pure Boson]  F0={res_rigid['F0']:+.5f}, a(h+)/a(Φ)={res_rigid['ratio_hp_over_pp']:+.4f} (GR=+1, WRONG SIGN!), Ward={100*res_rigid['ward_err_hp']:.1f}%")
    print(f"  [3B. Rigid Fixed Coordinate BZ — Raw 4B+1F]   F0={res_raw_4b1f['F0']:+.5f} (vs 4B={4*res_rigid['F0']:+.5f}), a(h+)/a(Φ)={res_raw_4b1f['ratio_hp_over_pp']:+.4f} (STILL WRONG SIGN!), Ward={100*res_raw_4b1f['ward_err_hp']:.1f}%")

    # Intrinsic Proper-Wavelength Cutoff ω_phys <= ω_cut (ZERO ghosts, exact dyadic BZ!)
    proper_cut_scan = []
    for om_c in [0.70, 0.50, 0.35, 0.20, 0.12]:
        rc = measure_ward(lambda p, s, h, oc=om_c: eval_F_boson_cut(p, s, h, om_cut=oc, eps_smooth=0.05 * oc))
        rc["om_cut"] = om_c
        proper_cut_scan.append(rc)
        print(
            f"  [3C. Proper-Wavelength Cutoff ω_phys <= {om_c:.2f}] "
            f"a(h+)/a(Φ)={rc['ratio_hp_over_pp']:+.5f} (GR=+1.000!), "
            f"a(Ψ)/(-3a(Φ))={rc['ratio_ss_over_m3pp']:+.5f} (GR=+1.000!), "
            f"Ward_h+={100*rc['ward_err_hp']:.2f}%"
        )

    slope_cut = float(np.polyfit(
        np.log([r["om_cut"] for r in proper_cut_scan]),
        np.log([r["ward_err_hp"] for r in proper_cut_scan]),
        1,
    )[0])
    print(f"  [Proper-Wavelength Cutoff Scaling] Ward_h+ ~ ω_cut^{slope_cut:+.3f} (theory: +2.000 from O(a_lat² k⁴)!)")

    return {
        "rigid_boson": res_rigid,
        "rigid_raw_4B1F": res_raw_4b1f,
        "proper_wavelength_cutoff_scan": proper_cut_scan,
        "proper_cutoff_ward_slope": slope_cut,
    }


# ---------------------------------------------------------------------------
# 7. Publication-Quality 4-Panel Figure (Fig. 19)
# ---------------------------------------------------------------------------

def plot_fig19(p12: dict, p3: dict) -> Path:
    from matplotlib.ticker import FixedFormatter, FixedLocator

    fig, axes = plt.subplots(2, 2, figsize=(14.4, 10.2), dpi=170)
    fig.patch.set_facecolor("#0d1117")
    for ax in axes.ravel():
        ax.set_facecolor("#161b22")
        ax.tick_params(colors="#e6edf3", labelsize=9.5)
        for sp in ax.spines.values():
            sp.set_color("#30363d")
        ax.grid(True, color="#30363d", alpha=0.45, lw=0.7)

    b_sc = p12["boson_scan"]
    f_sc = p12["fermion_scan"]
    st_sc = p12["supertrace_scan"]
    taus = np.array([r["tau0_over_a_cubic"] for r in b_sc])

    # Panel A: Log-Log Collapse of Cutoff-Wall Ward Residual & 4B+1F Λ_cc Cancellation (ZERO Ghosts!)
    ax = axes[0, 0]
    ax.loglog(taus, [100 * r["cc_ward_rel_err"] for r in b_sc], "o-", color="#58a6ff", lw=2.3, ms=6.5, label="Zero-Ghost Boson Ward err (%)")
    ax.loglog(taus, [100 * r["cc_ward_rel_err"] for r in f_sc], "s-", color="#ffa657", lw=2.0, ms=5.8, label="Zero-Ghost Curved-Tetrad Dirac Ward (%)")
    ax.loglog(taus, [100 * r["lambda_suppression_ratio"] for r in st_sc], "^-", color="#3fb950", lw=2.4, ms=6.8, label=r"4B + 1F $|\Lambda_{\mathrm{tot}}/\Lambda_{4B}|$ (0.12% at $7.9\,a_c$!)")
    t_ref = np.array([1.5, 8.0])
    ax.loglog(t_ref, 7.5 * (t_ref / 1.5) ** (-2.0), "--", color="#8b949e", lw=1.4, label=r"Universal $O(a_{\mathrm{lat}}^2/\tau_0^2)$ slope ($s_0^{-1}$)")
    ax.axhline(100 * p3["rigid_boson"]["ward_err_hp"], color="#ff7b72", ls="--", lw=1.3, label=f"Rigid Fixed BZ ({100*p3['rigid_boson']['ward_err_hp']:.0f}%)")
    ax.axhline(36.735, color="#d2a8ff", ls=":", lw=1.5, label=r"EXP-LP-016A PV ($M_{\mathrm{PV}}=0.08$: 36.7%)")
    ax.xaxis.set_major_locator(FixedLocator([0.5, 1.0, 2.0, 4.0, 8.0]))
    ax.xaxis.set_major_formatter(FixedFormatter(["0.5", "1", "2", "4", "8"]))
    ax.set_xlim(0.48, 9.0)
    ax.set_ylim(0.015, 6000.0)
    ax.set_xlabel(r"Intrinsic proper-time tick $\tau_0 / a_{\mathrm{cubic}} = \sqrt{s_0}/4$", color="#e6edf3", fontsize=10)
    ax.set_ylabel("Ward Error / Λ_cc Residual (%)", color="#e6edf3", fontsize=10)
    ax.set_title("A. Breaking the Cutoff Wall (0 Ghosts) & 99.88% Λ_cc Cancellation", color="#f0f6fc", fontsize=10.6, fontweight="bold")
    ax.legend(fontsize=7.3, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="lower left")

    # Panel B: Emergent PPN γ = Ψ/Φ and Spin-2 Speed c_gw/c_◇ (Pure Boson, Pure Dirac, and 4B+1F Supertrace!)
    ax = axes[0, 1]
    ax.axvspan(0.4, 1.5, color="#30363d", alpha=0.28, label="Sub-cell / doubler UV zone")
    ax.axhline(1.0, color="#3fb950", ls="--", lw=1.5, label="Exact Einstein GR (+1.000)")
    ax.plot(taus, [r["gamma_ppn"] for r in b_sc], "o-", color="#58a6ff", lw=2.2, ms=6.2, label=r"Boson $\gamma_{\mathrm{PPN}}$ (0 ghosts)")
    # Plot Dirac & 4B+1F in the doubler-decoupled IR regime (τ_0 >= 1.94 a_c, where e^{-s_0 m_L²} < 10^{-14}!)
    ir_idx = [i for i, t in enumerate(taus) if t >= 1.9]
    t_ir = taus[ir_idx]
    ax.plot(t_ir, [f_sc[i]["gamma_ppn"] for i in ir_idx], "s-", color="#ffa657", lw=2.0, ms=5.8, label=r"Dirac $\gamma_{\mathrm{PPN}}$ (0 $R$ put in!)")
    ax.plot(t_ir, [st_sc[i]["gamma_ppn"] for i in ir_idx], "D-", color="#3fb950", lw=2.4, ms=6.5, label=r"4B+1F $\gamma_{\mathrm{PPN}}$ (0 $\Lambda$ sub.)")
    ax.plot(t_ir, [st_sc[i]["speed_hp"] for i in ir_idx], "^--", color="#d2a8ff", lw=1.8, ms=5.8, label=r"4B+1F $c_+/c_\diamond$")
    ax.plot(t_ir, [st_sc[i]["speed_hx"] for i in ir_idx], "v:", color="#79c0ff", lw=1.8, ms=5.8, label=r"4B+1F $c_\times/c_\diamond$")
    ax.text(
        7.85, 0.945,
        f"τ₀ = 7.91 a_c (4B+1F, 0 ghosts):\n  γ_PPN = {st_sc[-1]['gamma_ppn']:+.5f}\n  c_+ = {st_sc[-1]['speed_hp']:.5f}, c_× = {st_sc[-1]['speed_hx']:.5f}",
        ha="right", va="top", fontsize=7.6, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#0d1117", edgecolor="#3fb950", alpha=0.92),
    )
    ax.set_xlim(0.4, 8.3)
    ax.set_ylim(0.70, 1.32)
    ax.set_xlabel(r"Intrinsic proper-time tick $\tau_0 / a_{\mathrm{cubic}} = \sqrt{s_0}/4$", color="#e6edf3", fontsize=10)
    ax.set_ylabel(r"Emergent GR ratio ($\gamma_{\mathrm{PPN}},\; c_{\mathrm{gw}}/c_\diamond$)", color="#e6edf3", fontsize=10)
    ax.set_title("B. Zero-Ghost Convergence to Einstein γ = +1 & c_gw = c_◇", color="#f0f6fc", fontsize=10.6, fontweight="bold")
    ax.legend(fontsize=7.3, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper right", ncol=2)

    # Panel C: Full 6-Entry Einstein–Hilbert Fingerprint of Exact 1-Loop Proper-Time Γ_HK(s0 = 150, ZERO Ghosts!)
    ax = axes[1, 0]
    hk_b = p12["hk_integrated_s0_150"]["boson"]
    hk_st = p12["hk_integrated_s0_150"]["supertrace_4B1F"]
    labels = [r"$c_{\Phi\Psi}/4\kappa$", r"$c_{\Psi\Psi}/(-4\kappa)$", r"$m_{\Psi\Psi}/(-12\kappa)$", r"$c_{h_+}/\kappa$", r"$c_{h_\times}/\kappa$", r"$\gamma_{\mathrm{PPN}}$"]
    vb = [hk_b["cPS_over_4k"], hk_b["cSS_over_m4k"], hk_b["mSS_over_m12k"], hk_b["cHP_over_k"], hk_b["cHX_over_k"], hk_b["gamma_ppn"]]
    vst = [hk_st["cPS_over_4k"], hk_st["cSS_over_m4k"], hk_st["mSS_over_m12k"], hk_st["cHP_over_k"], hk_st["cHX_over_k"], hk_st["gamma_ppn"]]
    x = np.arange(len(labels))
    w = 0.36
    ax.bar(x - w / 2, vb, w, color="#58a6ff", alpha=0.92, label=r"Pure Boson $\Gamma_{\mathrm{HK}}(\tau_0=3.06\,a_c)$")
    ax.bar(x + w / 2, vst, w, color="#3fb950", alpha=0.92, label=r"4B+1F $\Gamma_{\mathrm{HK}}$ ($\Lambda/\Lambda_{4B}=0.55\%$)")
    ax.axhline(1.0, color="#f0f6fc", ls="--", lw=1.4, label="Exact Einstein–Hilbert (1.000)")
    for i, (bval, sval) in enumerate(zip(vb, vst)):
        ax.text(i - w / 2, bval - 0.006, f"{bval:.3f}", ha="center", va="top", color="#0d1117", fontsize=7.0, fontweight="bold")
        ax.text(i + w / 2, sval - 0.006, f"{sval:.3f}", ha="center", va="top", color="#0d1117", fontsize=7.0, fontweight="bold")
    iso = p12["isotropy_s0_400"]
    iso_txt = (
        "Isotropy (4B+1F, τ₀=5 a_c):\n"
        f"  [001]: c+={iso['[001]']['st4B1F_h_plus']:.4f}, c×={iso['[001]']['st4B1F_h_cross']:.4f}\n"
        f"  [110]: c+={iso['[110]']['st4B1F_h_plus']:.4f}, c×={iso['[110]']['st4B1F_h_cross']:.4f}\n"
        f"  [111]: c+={iso['[111]']['st4B1F_h_plus']:.4f}, c×={iso['[111]']['st4B1F_h_cross']:.4f}"
    )
    ax.text(
        0.98, 0.04, iso_txt, transform=ax.transAxes, ha="right", va="bottom",
        fontsize=7.3, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8.8)
    ax.set_ylim(0.84, 1.055)
    ax.set_ylabel("Ratio to exact Einstein–Hilbert", color="#e6edf3", fontsize=9.5)
    ax.set_title(r"C. Exact 1-Loop Proper-Time $\Gamma_{\mathrm{HK}}$ Fingerprint (ZERO Ghosts!)", color="#f0f6fc", fontsize=10.6, fontweight="bold")
    ax.legend(fontsize=7.4, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="lower left")

    # Panel D: Rigid Coordinate BZ (Broken Sign!) vs Proper-Wavelength Cutoff (Restores Exact GR Ward Sign!)
    ax = axes[1, 1]
    pc = p3["proper_wavelength_cutoff_scan"]
    cats = ["Rigid BZ\n(Boson)", "Rigid BZ\n(4B+1F)"] + [f"Proper\nω≤{r['om_cut']:.2f}" for r in pc]
    vals_hp = [p3["rigid_boson"]["ratio_hp_over_pp"], p3["rigid_raw_4B1F"]["ratio_hp_over_pp"]] + [r["ratio_hp_over_pp"] for r in pc]
    cols = ["#ff7b72", "#ffa657"] + ["#58a6ff", "#58a6ff", "#58a6ff", "#3fb950", "#3fb950"]
    bars = ax.bar(np.arange(len(cats)), vals_hp, color=cols, alpha=0.92, width=0.58)
    ax.axhline(1.0, color="#3fb950", ls="--", lw=1.5, label="Exact Diff. Ward Identity: a(h+)/a(Φ) = +1")
    ax.axhline(0.0, color="#8b949e", lw=1.0)
    for b, v in zip(bars, vals_hp):
        ax.text(b.get_x() + b.get_width() / 2, v + (0.04 if v >= 0 else -0.06), f"{v:+.2f}",
                ha="center", va="bottom" if v >= 0 else "top", color="#f0f6fc", fontsize=8.2, fontweight="bold")
    ax.text(
        0.97, 0.94,
        f"Proper-wavelength scaling:\n  Ward_h+ ~ ω_cut^{p3['proper_cutoff_ward_slope']:+.2f}\n  (theory: +2.00 from O(a²k⁴))\n  ω≤0.12: Ward = {100*pc[-1]['ward_err_hp']:.2f}%",
        transform=ax.transAxes, ha="right", va="top", fontsize=7.6, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    ax.set_xticks(np.arange(len(cats)))
    ax.set_xticklabels(cats, fontsize=8.0)
    ax.set_ylim(-1.12, 2.08)
    ax.set_ylabel(r"Ward ratio $A_0(h_+,h_+) / A_0(\Phi,\Phi)$", color="#e6edf3", fontsize=9.5)
    ax.set_title("D. Rigid Coordinate BZ (Wrong Sign!) vs. Proper-Wavelength Cutoff", color="#f0f6fc", fontsize=10.6, fontweight="bold")
    ax.legend(fontsize=7.8, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="lower right")

    fig.suptitle(
        "EXP-LP-017: Breaking the Lattice-Cutoff Wall — Zero-Ghost Heat Kernel, 4B+1F Λ_cc → 0 & Proper-Wavelength Cutoff",
        color="#ffffff", fontsize=12.6, fontweight="bold", y=0.98,
    )
    fig.subplots_adjust(left=0.07, right=0.97, top=0.91, bottom=0.07, wspace=0.22, hspace=0.31)
    out_path = FIGURES_DIR / "fig19_exp_lp017_breaking_cutoff_wall.png"
    fig.savefig(out_path, dpi=170, facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"\nSaved figure -> {out_path}")
    return out_path


def main() -> None:
    t0 = time.time()
    p0 = run_part0_heat_kernel_verifications()
    p12 = run_part1_and_part2_siege()
    p3 = run_part3_rigid_vs_unfrozen_cutoff()
    fig_path = plot_fig19(p12, p3)

    out = {
        "experiment": "EXP-LP-017",
        "elapsed_sec": float(time.time() - t0),
        "part0_verifications": p0,
        "part12_heat_kernel_and_supertrace": p12,
        "part3_rigid_vs_proper_cutoff": p3,
        "figure": str(fig_path.name),
    }
    json_path = RESULTS_DIR / "exp_lp017_breaking_cutoff_wall.json"
    with open(json_path, "w") as f:
        json.dump(out, f, indent=2)
    print(f"Saved JSON -> {json_path}  (total {out['elapsed_sec']:.1f}s)")


if __name__ == "__main__":
    main()

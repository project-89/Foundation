#!/usr/bin/env python3
"""
EXP-LP-027B: 3D Diamond Center-Symmetry (LT-116), 4+1D Kaplan Domain-Wall Chiral
Fermions, Ginsparg-Wilson Chirality, SU(4)->SU(3)xU(1) Branching & 3-Valley
Jarlskog CP Audit (Numerical Physics Companion to Lean 4 Module 41, Gap 3).

Philosophy: "No AI, No Neural Networks, All Physics/Math/Geometry."
Pure analytical/numerical physics using NumPy / SciPy / Matplotlib.
Zero ML, zero neural networks, zero fitting tricks.

Four Certified Experiments (all machine-precision assert-gated):
  1. Center-Symmetry Half-Integer Spin Obstruction (LT-116), Exact SU(2)
     Bessel-Difference Weights b_m(K) = I_m(2K) - I_{m+2}(2K) = ((m+1)/K) I_{m+1}(2K),
     Killing-Form Casimir 3/8 (j=1/2, m=1), & 48-Element Binary Octahedral Group 2O:
       - High-order Gauss-Legendre quadrature over SU(2) Haar measure AND discrete
         subgroup averages over Q_8 (8), 2T (24), 2O (48): every center-even potential
         V(-g) = V(g) has identically zero projection (< 1e-15) onto all half-integer
         spins j = 1/2, 3/2, 5/2, 7/2.
       - Fundamental Boltzmann weight exp(2 K cos(theta/2)) matches Bessel-difference
         identity to < 1e-13 across K in [0.1, 5.0], m = 0..5.
       - Exact 48-element 2O closure (48x48), non-abelian commutator ([2O,2O]=2T),
         exact SU(2) 3-design / character orthogonality, full 8x8 character table,
         and Burnside sum 1^2+1^2+2^2+3^2+3^2 + 2^2+2^2+4^2 = 24 + 24 = 48.
  2. 3D Diamond Bipartite Spectrum (L=4, 512s & L=6, 1728s), Massive +/-E Pairing
     (LT-176C), Furry C-Parity (LT-71), 3 Semi-Dirac X-Valleys (LT-100), &
     3+1D Nielsen-Ninomiya Doubling Audit:
       - Exact real-space periodic conventional cubic diamond clusters (8 L^3 sites)
         with t = 1 and staggered mass m in {0, 0.5, 1.0}: max|E_+ + E_-| < 1e-13,
         unitary bipartite charge-conjugation {U_C, H(m)} = 0.
       - Exact Furry C-parity: odd powers of U(1) current < 1e-14, symmetrized
         3-photon fermion loop < 1e-14, and E_vac(+A) == E_vac(-A) to < 1e-13.
       - Exact 3D diamond structure factor f(k) around X_x, X_y, X_z matching
         analytic semi-Dirac law to < 1e-15 with exact C_3 cyclic symmetry.
       - Exact 3+1D periodic diamond Nielsen-Ninomiya audit: 4 right-handed (+1)
         and 4 left-handed (-1) cones on the FCC Brillouin torus, net chirality = 0.
  3. 4+1D Kaplan / Shamir Domain-Wall Diamond Stack (N_s = 8..40), Exponential
     Chiral Separation, Exact Ginsparg-Wilson Overlap Operator & Live 4+1D
     Brane-Trapped Unitary Chiral Wavepacket (gamma = 0):
       - Exponential localization of right-handed wall mode vs left-handed anti-wall
         mode, continuous Jackiw-Rebbi sech^p((s-s_0)/w) comparison, and exponential
         residual chiral mass decay m_res(N_s) ~ exp(-alpha N_s) down to < 1e-9
         (R^2 > 0.999) for both Shamir open-boundary and Kaplan periodic kink walls,
         plus explicit 3-X-valley domain-wall threshold check (3 bound chiral modes).
       - Exact 4D Neuberger / Ginsparg-Wilson overlap operator D_ov = (1/a)(1 + g5 sgn(H_W))
         on a 4D momentum slice, a real-space L=3 3D diamond cluster (54 sites, 216x216),
         and nontrivial U(1) topological flux sectors (Index = 0, +1, -2): exact GW
         relation, Luscher modified chirality, circle spectrum |a*lambda - 1| = 1 (< 1e-13).
       - Live real-time unitary wavepacket evolution (gamma = 0, T = 20.0) on a 10^3 x 24
         4+1D diamond domain-wall stack (96,000 spinor components): energy and norm
         conserved to < 1e-13, right-handed brane packet locked at P_wall > 0.995 and
         <gamma_5> > +0.99 while propagating across the 3D brane, contrasted against a
         left-handed bulk scattering packet leaking rapidly into the 5th dimension.
  4. Tetrahedral SU(4) -> SU(3)_c x U(1)_{B-L} Branching, SM Chiral Anomaly
     Uniqueness & 3-Valley C_3-Broken CKM / Jarlskog CP Violation:
       - Exact [111] bond branching (-1 lepton, 3x(+1/3) color triplet), A_2 Cartan
         det = 3, and explicit 15-generator su(4) adjoint decomposition
         15 -> 8_0 + 1_0 + 3_{+4/3} + 3bar_{-4/3}.
       - Exact 1-gen SM chiral anomaly cancellation (all 4 anomalies == 0.00),
         exact cubic factorization -18 y_Q (y_u + 4 y_Q)(y_u - 2 y_Q) = 0, and
         2D (y_u/y_Q, y_e/y_Q) landscape isolating the unique rational SM solution.
       - Exact N_gen = 2 zero CP violation (5,000 random U(2), max|J_2| < 1e-15),
         exact Jarlskog rephasing invariance (1,000 phase pairs, < 1e-15), exact
         3x3 DFT saturation J(F_3) = sqrt(3)/18, continuous J(Phi) curve under broken
         C_3 + complex 3-valley flux (with J(0)=J(pi)=0 and unbroken-C_3 J=0), plus
         explicit hierarchical 3-valley point matching J_PDG = 3.08e-5.

Honest Epistemic Discipline:
  - 3+1D periodic diamond doubling forces 4+1D domain-wall separation (or Ginsparg-Wilson
    overlap) to realize a single chiral zero mode.
  - The 3 X-valleys naturally supply N_gen = 3 and nonzero Jarlskog CP violation once
    C_3 symmetry is broken together with complex 3-valley flux, and accommodate the
    physical J_PDG = 3.08e-5 scale; however, deriving exact PDG fermion mass hierarchies
    and CKM angles from first-principles lattice constants remains an open problem.
"""

from __future__ import annotations

import hashlib
import json
import math
import shutil
import sys
import time
from itertools import permutations
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
from scipy.linalg import expm
from scipy.sparse import csc_matrix
from scipy.sparse.linalg import expm_multiply
from scipy.special import iv as bessel_i

SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import DELTA_INT, build_diamond_lattice  # noqa: E402

FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR.mkdir(parents=True, exist_ok=True)
RESULTS_DIR.mkdir(parents=True, exist_ok=True)


# ---------------------------------------------------------------------------
# Basic Pauli, Quaternion & Dirac Algebra Building Blocks
# ---------------------------------------------------------------------------

ID2 = np.eye(2, dtype=np.complex128)
SX = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SY = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SZ = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
ID4 = np.eye(4, dtype=np.complex128)

# Hamiltonian 4+1D Weyl-basis Dirac matrices:
#   alpha_j = sigma_z (x) sigma_j  (j=1,2,3),  beta = sigma_x (x) I_2,
#   alpha_5 = sigma_y (x) I_2,                 gamma_5 = -i alpha_1 alpha_2 alpha_3 = sigma_z (x) I_2
ALPHA_1 = np.kron(SZ, SX)
ALPHA_2 = np.kron(SZ, SY)
ALPHA_3 = np.kron(SZ, SZ)
BETA_D = np.kron(SX, ID2)
ALPHA_5 = np.kron(SY, ID2)
GAMMA_5 = np.kron(SZ, ID2)
P_R = 0.5 * (ID4 + GAMMA_5)
P_L = 0.5 * (ID4 - GAMMA_5)

# 4D Euclidean Hermitian gamma matrices for Ginsparg-Wilson / Neuberger overlap:
#   gamma_j = sigma_y (x) sigma_j (j=1,2,3), gamma_4 = sigma_x (x) I_2,
#   gamma_1 gamma_2 gamma_3 gamma_4 = sigma_z (x) I_2 = GAMMA_5
GAMMA_E = [
    np.kron(SY, SX),
    np.kron(SY, SY),
    np.kron(SY, SZ),
    np.kron(SX, ID2),
]


def qmul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    """Hamilton quaternion multiplication (w, x, y, z)."""
    w1, x1, y1, z1 = a
    w2, x2, y2, z2 = b
    return np.array(
        [
            w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
            w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
            w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
            w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
        ],
        dtype=np.float64,
    )


def quat_to_su2(q: np.ndarray) -> np.ndarray:
    """Exact group isomorphism S^3 -> SU(2): U(w,x,y,z) = [[w+iz, x+iy], [-x+iy, w-iz]]."""
    w, x, y, z = float(q[0]), float(q[1]), float(q[2]), float(q[3])
    return np.array(
        [[w + 1j * z, x + 1j * y], [-x + 1j * y, w - 1j * z]],
        dtype=np.complex128,
    )


def su2_character_u(m: int, u: np.ndarray) -> np.ndarray:
    """
    Exact spin j = m/2 SU(2) character chi_j(u) = sin((m+1) u) / sin(u) = U_m(cos u),
    where u = theta/2 in [0, pi] is the SU(2) class half-angle (1/2 Tr(g) = cos u).
    Evaluated stably at u = 0 and u = pi via Chebyshev second-kind recurrence.
    """
    x = np.cos(u)
    if m == 0:
        return np.ones_like(x, dtype=np.float64)
    if m == 1:
        return 2.0 * x
    u_prev = np.ones_like(x, dtype=np.float64)
    u_curr = 2.0 * x
    for _ in range(2, m + 1):
        u_next = 2.0 * x * u_curr - u_prev
        u_prev, u_curr = u_curr, u_next
    return u_curr


def su2_character_from_w(m: int, w: np.ndarray) -> np.ndarray:
    """Exact spin j = m/2 character chi_j(g) = U_m(w) where w = 1/2 Tr(g) = q_0."""
    if m == 0:
        return np.ones_like(w, dtype=np.float64)
    if m == 1:
        return 2.0 * w
    u_prev = np.ones_like(w, dtype=np.float64)
    u_curr = 2.0 * w
    for _ in range(2, m + 1):
        u_next = 2.0 * w * u_curr - u_prev
        u_prev, u_curr = u_curr, u_next
    return u_curr


def build_finite_su2_subgroups() -> dict[str, np.ndarray]:
    """
    Build exact unit-quaternion finite subgroups of SU(2):
      - Q_8 (8):  +-1, +-i, +-j, +-k
      - 2T (24):  Q_8 union 16 tetrahedral half-integers (+-1 +-i +-j +-k)/2
      - 2O (48):  2T union 24 octahedral (+-e_a +-e_b)/sqrt(2), 0 <= a < b <= 3
    """
    q8_list = []
    for axis in range(4):
        for sgn in (1.0, -1.0):
            v = [0.0, 0.0, 0.0, 0.0]
            v[axis] = sgn
            q8_list.append(v)
    q8 = np.array(q8_list, dtype=np.float64)

    t2_extra = []
    for s0 in (-0.5, 0.5):
        for s1 in (-0.5, 0.5):
            for s2 in (-0.5, 0.5):
                for s3 in (-0.5, 0.5):
                    t2_extra.append([s0, s1, s2, s3])
    t2 = np.vstack([q8, np.array(t2_extra, dtype=np.float64)])

    o2_extra = []
    inv_s2 = 1.0 / math.sqrt(2.0)
    for a in range(4):
        for b in range(a + 1, 4):
            for sa in (-inv_s2, inv_s2):
                for sb in (-inv_s2, inv_s2):
                    v = [0.0, 0.0, 0.0, 0.0]
                    v[a] = sa
                    v[b] = sb
                    o2_extra.append(v)
    o2 = np.vstack([t2, np.array(o2_extra, dtype=np.float64)])
    return {"Q8": q8, "2T": t2, "2O": o2}


# ---------------------------------------------------------------------------
# EXP 1: Center-Symmetry Half-Integer Spin Obstruction (LT-116),
#        Bessel-Difference Weights, Casimir 3/8 & Binary Octahedral Group 2O
# ---------------------------------------------------------------------------

def run_exp1_center_symmetry_bessel_2o() -> dict:
    print("\n[EXP 1] Center-Symmetry Spin Obstruction (LT-116), Bessel-Difference Weights & 2O (48)...")

    # High-order Gauss-Legendre quadrature on u = theta/2 in [0, pi]
    # Normalized SU(2) Haar measure: (2/pi) int_0^pi sin^2(u) f(u) du
    # Equivalently in SO(3) rotation angle theta in [0, 2*pi]: (1/pi) int_0^{2pi} sin^2(theta/2) f(theta) dtheta
    n_quad = 64
    gl_x, gl_w = np.polynomial.legendre.leggauss(n_quad)
    u_nodes = 0.5 * math.pi * (gl_x + 1.0)
    u_weights = 0.5 * math.pi * gl_w
    haar_weights = (2.0 / math.pi) * (np.sin(u_nodes) ** 2) * u_weights

    # Verify Haar normalization and spin character orthogonality
    haar_norm_err = float(abs(np.sum(haar_weights) - 1.0))
    assert haar_norm_err < 1e-15

    char_ortho_err = 0.0
    for m1 in range(8):
        c1 = su2_character_u(m1, u_nodes)
        for m2 in range(8):
            c2 = su2_character_u(m2, u_nodes)
            val = float(np.sum(haar_weights * c1 * c2))
            char_ortho_err = max(char_ortho_err, abs(val - (1.0 if m1 == m2 else 0.0)))
    assert char_ortho_err < 1e-14

    subgroups = build_finite_su2_subgroups()

    # 1A. Center-Even Potentials V(-g) = V(g) -> Zero Projection onto ALL Half-Integer Spins
    # Note: g -> -g sends w = cos(u) -> -w = cos(pi - u), cos(theta) = 2w^2 - 1 -> unchanged.
    center_even_defs = {
        "adjoint_cos_theta": lambda w: 2.0 * w * w - 1.0,
        "quadratic_cos2_half": lambda w: w * w,
        "adjoint_boltzmann_K1.5": lambda w: np.exp(1.5 * (2.0 * w * w - 1.0)),
        "gaussian_even_K2.0": lambda w: np.exp(2.0 * w * w),
    }
    half_int_ms = [1, 3, 5, 7]  # j = 1/2, 3/2, 5/2, 7/2
    w_quad = np.cos(u_nodes)

    center_even_audit = {}
    max_quad_half_int = 0.0
    max_subgroup_half_int = {"Q8": 0.0, "2T": 0.0, "2O": 0.0}

    for vname, vfunc in center_even_defs.items():
        v_q = vfunc(w_quad)
        # Verify explicit center-evenness V(-w) == V(w)
        assert float(np.max(np.abs(vfunc(-w_quad) - v_q))) < 1e-15
        quad_projs = {}
        for m in half_int_ms:
            p_val = float(np.sum(haar_weights * v_q * su2_character_u(m, u_nodes)))
            quad_projs[f"j={m}/2"] = p_val
            max_quad_half_int = max(max_quad_half_int, abs(p_val))
        # Also record integer spins j=0,1,2 to prove the projection is nontrivial on integer spins
        int_projs = {
            f"j={m//2}": float(np.sum(haar_weights * v_q * su2_character_u(m, u_nodes)))
            for m in (0, 2, 4)
        }
        sub_projs = {}
        for gname, elems in subgroups.items():
            wg = elems[:, 0]
            vg = vfunc(wg)
            sub_projs[gname] = {}
            for m in half_int_ms:
                p_sub = float(np.mean(vg * su2_character_from_w(m, wg)))
                sub_projs[gname][f"j={m}/2"] = p_sub
                max_subgroup_half_int[gname] = max(max_subgroup_half_int[gname], abs(p_sub))
        center_even_audit[vname] = {
            "haar_half_integer": quad_projs,
            "haar_integer": int_projs,
            "subgroup_half_integer": sub_projs,
        }

    assert max_quad_half_int < 1e-15, f"Center-even Haar half-int leakage: {max_quad_half_int}"
    for gname, err in max_subgroup_half_int.items():
        assert err < 1e-15, f"Center-even {gname} half-int leakage: {err}"

    # 1B. Fundamental SU(2) Boltzmann Weight exp(2 K cos(theta/2)):
    #     b_m(K) = I_m(2K) - I_{m+2}(2K) = ((m+1)/K) I_{m+1}(2K) > 0
    K_grid = [0.1, 0.25, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0]
    m_list = list(range(6))  # m = 0..5 (j = 0, 1/2, 1, 3/2, 2, 5/2)
    bessel_scan = []
    max_bessel_scaled_err = 0.0
    max_bessel_abs_err = 0.0
    max_bessel_id_rel_err = 0.0

    for K in K_grid:
        boltz = np.exp(2.0 * K * w_quad)
        b0_scale = float((1.0 / K) * bessel_i(1, 2.0 * K))  # exact partition-function scale b_0(K)
        row = {"K": K, "b_m": {}}
        for m in m_list:
            bm_quad = float(np.sum(haar_weights * boltz * su2_character_u(m, u_nodes)))
            bm_diff = float(bessel_i(m, 2.0 * K) - bessel_i(m + 2, 2.0 * K))
            bm_closed = float(((m + 1) / K) * bessel_i(m + 1, 2.0 * K))
            assert bm_closed > 0.0 and bm_quad > 0.0
            abs_err = abs(bm_quad - bm_closed)
            scaled_err = abs_err / max(b0_scale, bm_closed)
            rel_err = abs_err / bm_closed
            id_rel_err = abs(bm_diff - bm_closed) / bm_closed
            max_bessel_abs_err = max(max_bessel_abs_err, abs_err)
            max_bessel_scaled_err = max(max_bessel_scaled_err, scaled_err)
            max_bessel_id_rel_err = max(max_bessel_id_rel_err, id_rel_err)
            row["b_m"][str(m)] = {
                "j": m / 2.0,
                "quad": bm_quad,
                "bessel_diff": bm_diff,
                "closed": bm_closed,
                "abs_err": abs_err,
                "scaled_err_over_Z": scaled_err,
                "rel_err": rel_err,
            }
        bessel_scan.append(row)

    assert max_bessel_scaled_err < 1e-13, f"Bessel Z-scaled err too large: {max_bessel_scaled_err}"
    assert max_bessel_id_rel_err < 1e-13, f"Bessel identity rel err too large: {max_bessel_id_rel_err}"

    # Verify exact SU(2) Killing-form Casimir Omega_Killing(j) = 1/2 j(j+1) = m(m+2)/8
    # (spin-1/2 m=1 gives exact 3/8; spin-1 adjoint m=2 gives exact 1!)
    casimir_table = []
    for m in m_list:
        j = m / 2.0
        dim = m + 1
        # Construct explicit spin-j Hermitian generators Jx, Jy, Jz
        m_vals = np.arange(j, -j - 0.5, -1.0)
        Jz = np.diag(m_vals).astype(np.complex128)
        Jp = np.zeros((dim, dim), dtype=np.complex128)
        for idx in range(dim - 1):
            mv = m_vals[idx + 1]
            Jp[idx, idx + 1] = math.sqrt(j * (j + 1.0) - mv * (mv + 1.0))
        Jm = Jp.conj().T
        Jx = 0.5 * (Jp + Jm)
        Jy = -0.5j * (Jp - Jm)
        J2_mat = Jx @ Jx + Jy @ Jy + Jz @ Jz
        killing_casimir_mat = 0.5 * J2_mat  # B^{ab} = -(1/2) delta^{ab} for [e_a,e_b]=eps_{abc}e_c
        expected_killing = (m * (m + 2)) / 8.0
        err_cas = float(np.max(np.abs(killing_casimir_mat - expected_killing * np.eye(dim))))
        assert err_cas < 1e-14
        casimir_table.append({
            "m": m,
            "j": j,
            "dim": dim,
            "J2_casimir": float(j * (j + 1.0)),
            "killing_casimir": float(expected_killing),
            "S3_laplacian_eig": int(m * (m + 2)),
            "matrix_err": err_cas,
        })
    assert abs(casimir_table[1]["killing_casimir"] - 3.0 / 8.0) < 1e-15
    assert abs(casimir_table[2]["killing_casimir"] - 1.0) < 1e-15

    # Dense curve data for Panel A (K in [0.1, 5.0])
    K_dense = np.linspace(0.1, 5.0, 120)
    b_dense = {
        str(m): (((m + 1) / K_dense) * bessel_i(m + 1, 2.0 * K_dense)).tolist()
        for m in range(4)
    }
    # Adjoint e^{K cos(theta)} half-integer projection vs K (identically 0)
    adj_half_int_curve = []
    for Kv in K_grid:
        v_adj = np.exp(Kv * (2.0 * w_quad * w_quad - 1.0))
        adj_half_int_curve.append(float(abs(np.sum(haar_weights * v_adj * su2_character_u(1, u_nodes)))))
    assert max(adj_half_int_curve) < 1e-15

    # 1C. Exact 48-Element Binary Octahedral Group 2O
    o2 = subgroups["2O"]
    assert o2.shape == (48, 4)
    # Verify distinctness and unit norms
    norms = np.linalg.norm(o2, axis=1)
    assert float(np.max(np.abs(norms - 1.0))) < 1e-15
    dist_mat = np.linalg.norm(o2[:, None, :] - o2[None, :, :], axis=2)
    np.fill_diagonal(dist_mat, 99.0)
    min_pair_dist = float(np.min(dist_mat))
    assert min_pair_dist > 0.5

    # 48x48 exact multiplication table & closure + SU(2) homomorphism
    o2_mats = np.array([quat_to_su2(q) for q in o2], dtype=np.complex128)
    mul_table = np.zeros((48, 48), dtype=np.int32)
    max_closure_err = 0.0
    max_hom_err = 0.0
    max_unitarity_err = 0.0
    max_det_err = 0.0
    for i in range(48):
        max_unitarity_err = max(max_unitarity_err, float(np.linalg.norm(o2_mats[i].conj().T @ o2_mats[i] - ID2)))
        max_det_err = max(max_det_err, float(abs(np.linalg.det(o2_mats[i]) - 1.0)))
        for j in range(48):
            pq = qmul(o2[i], o2[j])
            dists = np.linalg.norm(o2 - pq[None, :], axis=1)
            k = int(np.argmin(dists))
            mul_table[i, j] = k
            max_closure_err = max(max_closure_err, float(dists[k]))
            max_hom_err = max(max_hom_err, float(np.linalg.norm(o2_mats[k] - o2_mats[i] @ o2_mats[j])))

    assert max_closure_err < 1e-14
    assert max_hom_err < 1e-14
    assert max_unitarity_err < 1e-14
    assert max_det_err < 1e-14

    # Inverse table & non-abelian commutator subgroup [2O, 2O] == 2T (order 24)
    id_idx = int(np.argmin(np.linalg.norm(o2 - np.array([1.0, 0.0, 0.0, 0.0]), axis=1)))
    neg_id_idx = int(np.argmin(np.linalg.norm(o2 - np.array([-1.0, 0.0, 0.0, 0.0]), axis=1)))
    inv_table = np.array([int(np.where(mul_table[i] == id_idx)[0][0]) for i in range(48)], dtype=np.int32)

    # Explicit non-abelian witness [i, j] = ij - ji = 2k (norm 2) and group commutator i j i^{-1} j^{-1} = -1
    idx_i = int(np.argmin(np.linalg.norm(o2 - np.array([0.0, 1.0, 0.0, 0.0]), axis=1)))
    idx_j = int(np.argmin(np.linalg.norm(o2 - np.array([0.0, 0.0, 1.0, 0.0]), axis=1)))
    comm_ij_norm = float(np.linalg.norm(qmul(o2[idx_i], o2[idx_j]) - qmul(o2[idx_j], o2[idx_i])))
    grp_comm_ij = mul_table[mul_table[mul_table[idx_i, idx_j], inv_table[idx_i]], inv_table[idx_j]]
    assert comm_ij_norm > 1.999999 and grp_comm_ij == neg_id_idx

    # Generate commutator subgroup [2O, 2O]
    comm_set = set()
    for a in range(48):
        for b in range(48):
            c = int(mul_table[mul_table[mul_table[a, b], inv_table[a]], inv_table[b]])
            comm_set.add(c)
    # Close under multiplication
    changed = True
    while changed:
        changed = False
        new_elems = set()
        for a in comm_set:
            for b in comm_set:
                ab = int(mul_table[a, b])
                if ab not in comm_set:
                    new_elems.add(ab)
        if new_elems:
            comm_set |= new_elems
            changed = True
    assert len(comm_set) == 24, f"Expected |[2O,2O]| = |2T| = 24, got {len(comm_set)}"

    # Exact conjugacy classes of 2O (must be 8 classes of sizes 1, 1, 6, 8, 8, 6, 6, 12)
    visited = [False] * 48
    conj_classes = []
    for a in range(48):
        if visited[a]:
            continue
        cls = set()
        for g in range(48):
            conj = int(mul_table[mul_table[g, a], inv_table[g]])
            cls.add(conj)
        for x in cls:
            visited[x] = True
        cls_sorted = sorted(cls)
        rep = cls_sorted[0]
        # Element order
        cur = rep
        order = 1
        while cur != id_idx:
            cur = int(mul_table[cur, rep])
            order += 1
        conj_classes.append({
            "size": len(cls_sorted),
            "order": order,
            "w_trace_half": float(o2[rep, 0]),
            "rep_quat": o2[rep].tolist(),
            "members": cls_sorted,
        })
    # Sort classes canonically by (size, -w_trace_half, order)
    conj_classes.sort(key=lambda c: (c["size"], -round(c["w_trace_half"], 6), c["order"]))
    class_sizes = [c["size"] for c in conj_classes]
    assert len(conj_classes) == 8 and sorted(class_sizes) == [1, 1, 6, 6, 6, 8, 8, 12]

    # Exact SU(2) 3-design / character orthogonality of 2O
    # 2O is an exact unitary 3-design: (1/48) sum_{g in 2O} chi_j(g) = 0 for j = 1/2..7/2, first nonzero at j=4 (=1)
    o2_w = o2[:, 0]
    design_avgs = {}
    for m in range(1, 9):  # j = 1/2 .. 4
        avg = float(np.mean(su2_character_from_w(m, o2_w)))
        design_avgs[f"j={m/2:.1f}"] = avg
        if m <= 7:
            assert abs(avg) < 1e-14, f"2O 3-design failed at m={m}: {avg}"
        else:
            assert abs(avg - 1.0) < 1e-14, f"Expected j=4 average = 1 on 2O, got {avg}"

    # Character orthogonality on 2O for j, j' in {0, 1/2, 1, 3/2}
    o2_su2_ortho_err = 0.0
    for m1 in range(4):
        c1 = su2_character_from_w(m1, o2_w)
        for m2 in range(4):
            c2 = su2_character_from_w(m2, o2_w)
            val = float(np.mean(c1 * c2))
            o2_su2_ortho_err = max(o2_su2_ortho_err, abs(val - (1.0 if m1 == m2 else 0.0)))
    assert o2_su2_ortho_err < 1e-14

    # Construct the exact 8x8 irreducible character table of 2O directly from group structure:
    # Identify the sign character A2: +1 on 2T = [2O, 2O], -1 on 2O \ 2T!
    chi_A1 = np.ones(48, dtype=np.float64)
    chi_A2 = np.array([1.0 if idx in comm_set else -1.0 for idx in range(48)], dtype=np.float64)
    # Verify A2 is a 1D homomorphism on all 48x48 pairs
    for i in range(48):
        for j in range(48):
            assert abs(chi_A2[mul_table[i, j]] - chi_A2[i] * chi_A2[j]) < 1e-15

    # Standard SU(2) spin characters restricted to 2O:
    chi_E12 = su2_character_from_w(1, o2_w)        # j=1/2 (dim 2, fermionic)
    chi_E52 = chi_E12 * chi_A2                     # E_{1/2} (x) A_2 (dim 2, fermionic)
    chi_T1 = su2_character_from_w(2, o2_w)         # j=1 (dim 3, bosonic)
    chi_T2 = chi_T1 * chi_A2                       # T_1 (x) A_2 (dim 3, bosonic)
    chi_G32 = su2_character_from_w(3, o2_w)        # j=3/2 (dim 4, fermionic)
    # j=2 (dim 5) splits as E (dim 2) + T_2 (dim 3) -> chi_E = chi_{j=2} - chi_T2!
    chi_E = su2_character_from_w(4, o2_w) - chi_T2  # dim 2, bosonic!

    irreps_2o = [
        ("A1", 1, "bosonic", chi_A1),
        ("A2", 1, "bosonic", chi_A2),
        ("E",  2, "bosonic", chi_E),
        ("T1", 3, "bosonic", chi_T1),
        ("T2", 3, "bosonic", chi_T2),
        ("E_1/2", 2, "fermionic", chi_E12),
        ("E_5/2", 2, "fermionic", chi_E52),
        ("G_3/2", 4, "fermionic", chi_G32),
    ]

    # Verify exact row orthogonality (Schur) and center sign chi(-1) = +/- dim
    row_ortho_err = 0.0
    char_table_by_class = []
    for a, (na, da, kind_a, ca) in enumerate(irreps_2o):
        assert abs(ca[id_idx] - da) < 1e-14
        expected_center = float(da) if kind_a == "bosonic" else float(-da)
        assert abs(ca[neg_id_idx] - expected_center) < 1e-14
        # Verify class function constancy on each conjugacy class
        cls_vals = []
        for cls in conj_classes:
            vals = ca[cls["members"]]
            assert float(np.max(np.abs(vals - vals[0]))) < 1e-13
            cls_vals.append(float(vals[0]))
        char_table_by_class.append({
            "name": na,
            "dim": da,
            "sector": kind_a,
            "chi_neg1": float(ca[neg_id_idx]),
            "values_on_8_classes": cls_vals,
        })
        for b, (_, _, _, cb) in enumerate(irreps_2o):
            ip = float(np.mean(ca * cb))
            row_ortho_err = max(row_ortho_err, abs(ip - (1.0 if a == b else 0.0)))
    assert row_ortho_err < 1e-14

    # Verify column orthogonality of 8x8 character table
    C_mat = np.array([r["values_on_8_classes"] for r in char_table_by_class], dtype=np.float64)
    col_ortho_err = 0.0
    for c1 in range(8):
        for c2 in range(8):
            val = float(np.dot(C_mat[:, c1], C_mat[:, c2]))
            expected = (48.0 / conj_classes[c1]["size"]) if c1 == c2 else 0.0
            col_ortho_err = max(col_ortho_err, abs(val - expected))
    assert col_ortho_err < 1e-13

    burnside_bosonic = sum(d * d for _, d, s, _ in irreps_2o if s == "bosonic")
    burnside_fermionic = sum(d * d for _, d, s, _ in irreps_2o if s == "fermionic")
    assert burnside_bosonic == 24 and burnside_fermionic == 24 and (burnside_bosonic + burnside_fermionic) == 48

    print(
        f"  [1A LT-116 Center Obstruction] Haar max|half-int|={max_quad_half_int:.2e} (<1e-15); "
        f"Q8/2T/2O max={max(max_subgroup_half_int.values()):.2e} (<1e-15)"
    )
    print(
        f"  [1B Bessel Weights & Casimir] max Z-scaled err={max_bessel_scaled_err:.2e} (<1e-13), "
        f"id rel err={max_bessel_id_rel_err:.2e}; j=1/2 Killing Casimir={casimir_table[1]['killing_casimir']:.6f} (3/8)"
    )
    print(
        f"  [1C 2O (48)] closure={max_closure_err:.2e}, |[i,j]|={comm_ij_norm:.3f}, |[2O,2O]|={len(comm_set)}, "
        f"3-design ortho={o2_su2_ortho_err:.2e}, Burnside={burnside_bosonic}+{burnside_fermionic}=48, "
        f"8x8 char ortho={row_ortho_err:.2e}"
    )

    return {
        "haar_quadrature_nodes": n_quad,
        "haar_norm_err": haar_norm_err,
        "haar_char_ortho_err": char_ortho_err,
        "center_even_obstruction": {
            "max_haar_half_integer_leakage": max_quad_half_int,
            "max_subgroup_half_integer_leakage": max_subgroup_half_int,
            "potentials": center_even_audit,
            "adjoint_boltzmann_half_int_vs_K": adj_half_int_curve,
        },
        "bessel_difference_weights": {
            "K_grid": K_grid,
            "max_scaled_err_quad_vs_closed": max_bessel_scaled_err,
            "max_abs_err_quad_vs_closed": max_bessel_abs_err,
            "max_rel_err_diff_vs_closed": max_bessel_id_rel_err,
            "scan": bessel_scan,
            "K_dense": K_dense.tolist(),
            "b_dense": b_dense,
        },
        "su2_casimir_table": casimir_table,
        "binary_octahedral_2O": {
            "order": 48,
            "max_closure_err": max_closure_err,
            "max_su2_hom_err": max_hom_err,
            "max_unitarity_err": max_unitarity_err,
            "max_det_err": max_det_err,
            "commutator_ij_norm": comm_ij_norm,
            "commutator_subgroup_order": len(comm_set),
            "n_conjugacy_classes": len(conj_classes),
            "class_sizes": class_sizes,
            "su2_3design_character_averages": design_avgs,
            "su2_3design_ortho_err_j_le_3_2": o2_su2_ortho_err,
            "char_table_row_ortho_err": row_ortho_err,
            "char_table_col_ortho_err": col_ortho_err,
            "burnside_bosonic_O": burnside_bosonic,
            "burnside_fermionic_2O": burnside_fermionic,
            "burnside_total": burnside_bosonic + burnside_fermionic,
            "irreps": char_table_by_class,
        },
    }


# ---------------------------------------------------------------------------
# EXP 2: 3D Diamond Bipartite Spectrum, Massive +/-E Pairing (LT-176C),
#        Furry C-Parity (LT-71), 3 Semi-Dirac X-Valleys (LT-100) &
#        3+1D Nielsen-Ninomiya Doubling
# ---------------------------------------------------------------------------

def build_conventional_cubic_diamond(L: int) -> dict:
    """
    Build exact L x L x L periodic conventional cubic diamond lattice (8 L^3 sites):
      - 4 A-sublattice FCC sites per 4x4x4 cubic cell: (0,0,0), (0,2,2), (2,0,2), (2,2,0)
      - 4 B-sublattice shifted-FCC sites per cell:     (1,1,1), (1,3,3), (3,1,3), (3,3,1)
      - 4 tetrahedral bonds DELTA_INT from each A site to B sites (period 4*L in x,y,z).
    Returns site coordinates (A indexed 0..4L^3-1, B indexed 4L^3..8L^3-1), bond list,
    and exact inversion permutation Pi mapping A_i -> B_{Pi(i)} via r -> (1,1,1) - r mod 4L.
    """
    period = 4 * L
    a_basis = [(0, 0, 0), (0, 2, 2), (2, 0, 2), (2, 2, 0)]
    b_basis = [(1, 1, 1), (1, 3, 3), (3, 1, 3), (3, 3, 1)]

    a_coords = []
    b_coords = []
    a_map = {}
    b_map = {}

    for nx in range(L):
        for ny in range(L):
            for nz in range(L):
                ox, oy, oz = 4 * nx, 4 * ny, 4 * nz
                for dx, dy, dz in a_basis:
                    c = ((ox + dx) % period, (oy + dy) % period, (oz + dz) % period)
                    a_map[c] = len(a_coords)
                    a_coords.append(c)
                for dx, dy, dz in b_basis:
                    c = ((ox + dx) % period, (oy + dy) % period, (oz + dz) % period)
                    b_map[c] = len(b_coords)
                    b_coords.append(c)

    n_half = len(a_coords)
    assert n_half == 4 * (L ** 3) and len(b_coords) == n_half

    bonds = []  # (a_idx, b_idx, dir_idx)
    deg_a = np.zeros(n_half, dtype=np.int32)
    deg_b = np.zeros(n_half, dtype=np.int32)
    for ai, (x, y, z) in enumerate(a_coords):
        for d in range(4):
            dx, dy, dz = int(DELTA_INT[d, 0]), int(DELTA_INT[d, 1]), int(DELTA_INT[d, 2])
            nb = ((x + dx) % period, (y + dy) % period, (z + dz) % period)
            bi = b_map[nb]
            bonds.append((ai, bi, d))
            deg_a[ai] += 1
            deg_b[bi] += 1

    assert np.all(deg_a == 4) and np.all(deg_b == 4)
    assert len(bonds) == 4 * n_half

    # Exact inversion map r -> (1, 1, 1) - r mod 4L swaps A <-> B
    pi_a_to_b = np.zeros(n_half, dtype=np.int32)
    for ai, (x, y, z) in enumerate(a_coords):
        inv_c = ((1 - x) % period, (1 - y) % period, (1 - z) % period)
        pi_a_to_b[ai] = b_map[inv_c]
    assert len(set(pi_a_to_b.tolist())) == n_half

    return {
        "L": L,
        "n_sites": 2 * n_half,
        "n_half": n_half,
        "n_bonds": len(bonds),
        "bonds": bonds,
        "pi_a_to_b": pi_a_to_b,
    }


def diamond_structure_factor(k: np.ndarray) -> np.ndarray:
    """Exact 3D diamond structure factor f(k) = sum_{alpha=0}^3 exp(i k . delta_alpha)."""
    # k has shape (..., 3)
    dots = np.einsum("...j,aj->...a", k, DELTA_INT.astype(np.float64))
    return np.sum(np.exp(1j * dots), axis=-1)


def run_exp2_diamond_bipartite_furry_valleys() -> dict:
    print("\n[EXP 2] 3D Diamond Bipartite +/-E Pairing (LT-176C), Furry C-Parity (LT-71) & 3 Semi-Dirac X-Valleys (LT-100)...")

    masses = [0.0, 0.5, 1.0]
    cluster_results = {}
    L6_dos_eigs = {}

    for L in (4, 6):
        lat = build_conventional_cubic_diamond(L)
        n_half = lat["n_half"]
        n_sites = lat["n_sites"]

        # Build off-diagonal hopping matrix T (n_half x n_half, real) with t = 1
        T = np.zeros((n_half, n_half), dtype=np.float64)
        for ai, bi, _ in lat["bonds"]:
            T[ai, bi] += 1.0

        # Build exact unitary charge-conjugation operator U_C = Gamma * P_inv:
        #   U_C = [[0, Pi], [-Pi^T, 0]], where Pi_{a, b} = 1 iff b = pi_a_to_b[a]
        # Verify Pi T^T Pi = T (inversion maps bond (a,b) to (Pi^T b, Pi a))
        Pi = np.zeros((n_half, n_half), dtype=np.float64)
        Pi[np.arange(n_half), lat["pi_a_to_b"]] = 1.0
        inv_bond_err = float(np.linalg.norm(Pi @ T.T @ Pi - T))
        assert inv_bond_err < 1e-14

        # Singular values of T give exact analytic E = +/- sqrt(sigma^2 + m^2)
        svals = np.linalg.svd(T, compute_uv=False)

        m_reports = {}
        for m in masses:
            H = np.zeros((n_sites, n_sites), dtype=np.float64)
            H[:n_half, :n_half] = m * np.eye(n_half)
            H[n_half:, n_half:] = -m * np.eye(n_half)
            H[:n_half, n_half:] = T
            H[n_half:, :n_half] = T.T

            # Verify exact anticommutation {U_C, H(m)} = 0 via block algebra (fast O(N^2))
            # U_C H U_C^T = [[-m I, -Pi T^T Pi], [-Pi^T T Pi^T, +m I]] == -H
            anticomm_err = float(np.sqrt(2.0) * np.linalg.norm(Pi @ T.T @ Pi - T))
            assert anticomm_err < 1e-14

            eigs = np.linalg.eigvalsh(H)
            # Exact +/-E pairing error: max_k |E_k + E_{N-1-k}|
            pair_err = float(np.max(np.abs(eigs + eigs[::-1])))
            assert pair_err < 1e-13, f"L={L}, m={m} +/-E pairing error {pair_err}"

            # Compare against SVD analytic spectrum +/- sqrt(svals^2 + m^2)
            e_pos_svd = np.sort(np.sqrt(svals ** 2 + m ** 2))
            e_analytic = np.concatenate([-e_pos_svd[::-1], e_pos_svd])
            svd_err = float(np.max(np.abs(eigs - e_analytic)))
            assert svd_err < 1e-13

            m_reports[f"m={m:.1f}"] = {
                "m": m,
                "max_plus_minus_E_pairing_err": pair_err,
                "max_svd_analytic_err": svd_err,
                "E_min_abs": float(np.min(np.abs(eigs))),
                "E_max": float(np.max(eigs)),
                "n_zero_modes_abs_lt_1e10": int(np.sum(np.abs(eigs) < 1e-10)),
            }
            if L == 6:
                L6_dos_eigs[f"m={m:.1f}"] = eigs.tolist()

        cluster_results[f"L={L}"] = {
            "L": L,
            "n_sites": n_sites,
            "n_bonds": lat["n_bonds"],
            "inversion_symmetry_err": inv_bond_err,
            "spectra": m_reports,
        }

    # 2B. Exact Furry C-Parity Audit (LT-71) on L=4 3D Diamond (512 sites, 1024 bonds)
    lat4 = build_conventional_cubic_diamond(4)
    n4h = lat4["n_half"]
    n4 = lat4["n_sites"]
    T4 = np.zeros((n4h, n4h), dtype=np.float64)
    # Build U(1) current operators J_mu = dH/dA_mu|_{A=0} for mu = x, y, z
    # Peierls phase on A->B bond along delta_d is exp(i A . delta_d) -> d/dA_mu = i delta_{d,mu}
    J_ops = [np.zeros((n4, n4), dtype=np.complex128) for _ in range(3)]
    for ai, bi, d in lat4["bonds"]:
        T4[ai, bi] += 1.0
        for mu in range(3):
            coeff = 1j * float(DELTA_INT[d, mu])
            J_ops[mu][ai, n4h + bi] += coeff
            J_ops[mu][n4h + bi, ai] += np.conj(coeff)

    # Verify J_mu is Hermitian and purely imaginary antisymmetric (J_mu^T = -J_mu)
    for mu in range(3):
        assert float(np.max(np.abs(J_ops[mu] - J_ops[mu].conj().T))) < 1e-15
        assert float(np.max(np.abs(J_ops[mu].T + J_ops[mu]))) < 1e-15

    furry_audit = {}
    max_furry_odd_corr = 0.0
    max_furry_3photon = 0.0

    for m_f in (0.5, 1.0):
        H4 = np.zeros((n4, n4), dtype=np.float64)
        H4[:n4h, :n4h] = m_f * np.eye(n4h)
        H4[n4h:, n4h:] = -m_f * np.eye(n4h)
        H4[:n4h, n4h:] = T4
        H4[n4h:, :n4h] = T4.T
        evals4, evecs4 = np.linalg.eigh(H4)
        # Half-filled Dirac sea projector P_- (real symmetric!)
        P_minus = evecs4[:, :n4h] @ evecs4[:, :n4h].T
        assert float(np.max(np.abs(P_minus - P_minus.T))) < 1e-14

        odd_powers = {}
        even_powers = {}
        for p in (1, 3, 5):
            vals_p = []
            for mu in range(3):
                # Unit-norm bond-averaged current J_hat_mu = J_mu / 4 (||J_hat_mu||_2 = 1)
                Jhat_p = np.linalg.matrix_power(J_ops[mu] / 4.0, p)
                exp_val = float(abs(np.trace(P_minus @ Jhat_p)) / float(n4h))
                vals_p.append(exp_val)
                max_furry_odd_corr = max(max_furry_odd_corr, exp_val)
            odd_powers[f"p={p}"] = float(max(vals_p))
        for p in (2, 4):
            vals_p = [float(np.real(np.trace(P_minus @ np.linalg.matrix_power(J_ops[mu] / 4.0, p))) / float(n4h)) for mu in range(3)]
            even_powers[f"p={p}"] = vals_p[0]
            assert abs(vals_p[0]) > 0.01

        # Symmetrized 3-photon Furry triangle loop per site at Euclidean frequency omega = 0.7:
        # A^{(3)}_{abc}(w) = (1/N) sum_{perm in S_3} Tr[G(iw) Jhat_a G(iw) Jhat_b G(iw) Jhat_c] == 0
        omega = 0.7
        G_diag = 1.0 / (1j * omega - evals4)
        # Transform unit-norm currents Jhat_mu = J_mu / 4 to eigenbasis
        Jt = [evecs4.T @ (J_ops[mu] / 4.0) @ evecs4 for mu in range(3)]
        GJ = [G_diag[:, None] * Jt[mu] for mu in range(3)]
        max_tri = 0.0
        for a in range(3):
            for b in range(a, 3):
                for c in range(b, 3):
                    amp = 0.0j
                    for p1, p2, p3 in permutations((a, b, c)):
                        amp += np.sum((GJ[p1] @ GJ[p2]) * GJ[p3].T)
                    max_tri = max(max_tri, float(abs(amp) / float(n4)))
        max_furry_3photon = max(max_furry_3photon, max_tri)
        # Verify 2-photon vacuum polarization per site (1/N) Tr(G Jhat_x G Jhat_x) is nonzero
        vac_pol_2 = float(abs(np.sum(GJ[0] * GJ[0].T)) / float(n4))
        assert vac_pol_2 > 0.01

        furry_audit[f"m={m_f:.1f}"] = {
            "odd_current_correlators_max_abs": odd_powers,
            "even_current_correlators_Jx": even_powers,
            "symmetrized_3photon_loop_max_abs": max_tri,
            "two_photon_vacuum_pol_abs": vac_pol_2,
        }

    # Verify E_vac(+A) == E_vac(-A) for a random inhomogeneous U(1) bond gauge field A on L=4
    rng = np.random.default_rng(2026041)
    A_rand = rng.uniform(-math.pi, math.pi, size=len(lat4["bonds"]))
    H4_plus = np.zeros((n4, n4), dtype=np.complex128)
    H4_minus = np.zeros((n4, n4), dtype=np.complex128)
    H4_plus[:n4h, :n4h] = 0.5 * np.eye(n4h)
    H4_plus[n4h:, n4h:] = -0.5 * np.eye(n4h)
    H4_minus[:n4h, :n4h] = 0.5 * np.eye(n4h)
    H4_minus[n4h:, n4h:] = -0.5 * np.eye(n4h)
    for b_idx, (ai, bi, _) in enumerate(lat4["bonds"]):
        ph = np.exp(1j * A_rand[b_idx])
        H4_plus[ai, n4h + bi] += ph
        H4_plus[n4h + bi, ai] += np.conj(ph)
        H4_minus[ai, n4h + bi] += np.conj(ph)
        H4_minus[n4h + bi, ai] += ph
    ev_plus = np.linalg.eigvalsh(H4_plus)
    ev_minus = np.linalg.eigvalsh(H4_minus)
    e_vac_plus = float(-0.5 * np.sum(np.abs(ev_plus)))
    e_vac_minus = float(-0.5 * np.sum(np.abs(ev_minus)))
    furry_evac_diff = float(abs(e_vac_plus - e_vac_minus))
    furry_spec_diff = float(np.max(np.abs(ev_plus - ev_minus)))

    assert max_furry_odd_corr < 1e-14, f"Furry odd correlator failed: {max_furry_odd_corr}"
    assert max_furry_3photon < 1e-13, f"Furry 3-photon failed: {max_furry_3photon}"
    assert furry_evac_diff < 1e-12 and furry_spec_diff < 1e-13

    # 2C. Exact 3D Diamond Structure Factor & 3 Semi-Dirac X-Valleys (LT-100)
    X_valleys = {
        "X_x": np.array([0.5 * math.pi, 0.0, 0.0]),
        "X_y": np.array([0.0, 0.5 * math.pi, 0.0]),
        "X_z": np.array([0.0, 0.0, 0.5 * math.pi]),
    }
    # Verify f(X_a) == 0 at all 3 X-valleys
    for vname, xv in X_valleys.items():
        assert float(abs(diamond_structure_factor(xv))) < 1e-15

    # Test analytic semi-Dirac law f(X_x + q) = -4 sin(q_x) cos(q_y) cos(q_z) - 4i cos(q_x) sin(q_y) sin(q_z)
    # across a 3D mesh of 11^3 = 1331 q-vectors, plus exact C_3 cyclic symmetry across X_x, X_y, X_z
    q_1d = np.linspace(-0.8, 0.8, 11)
    qx, qy, qz = np.meshgrid(q_1d, q_1d, q_1d, indexing="ij")
    q_pts = np.stack([qx.ravel(), qy.ravel(), qz.ravel()], axis=1)

    f_Xx = diamond_structure_factor(X_valleys["X_x"][None, :] + q_pts)
    f_Xx_analytic = (
        -4.0 * np.sin(q_pts[:, 0]) * np.cos(q_pts[:, 1]) * np.cos(q_pts[:, 2])
        - 4.0j * np.cos(q_pts[:, 0]) * np.sin(q_pts[:, 1]) * np.sin(q_pts[:, 2])
    )
    semi_dirac_err = float(np.max(np.abs(f_Xx - f_Xx_analytic)))
    semi_dirac_per_bond_err = semi_dirac_err / 4.0
    assert semi_dirac_per_bond_err < 1e-15 and semi_dirac_err < 2e-15, f"Semi-Dirac law err: {semi_dirac_err}"

    # Exact C_3 cyclic permutation (x,y,z) -> (y,z,x) -> (z,x,y)
    # X_y + (q_z, q_x, q_y) and X_z + (q_y, q_z, q_x) must have identical f(k)!
    q_cy1 = np.stack([q_pts[:, 2], q_pts[:, 0], q_pts[:, 1]], axis=1)
    q_cy2 = np.stack([q_pts[:, 1], q_pts[:, 2], q_pts[:, 0]], axis=1)
    f_Xy = diamond_structure_factor(X_valleys["X_y"][None, :] + q_cy1)
    f_Xz = diamond_structure_factor(X_valleys["X_z"][None, :] + q_cy2)
    c3_err = float(max(np.max(np.abs(f_Xy - f_Xx)), np.max(np.abs(f_Xz - f_Xx))))
    c3_per_bond_err = c3_err / 4.0
    assert c3_per_bond_err < 1e-15 and c3_err < 2e-15, f"C_3 valley symmetry err: {c3_err}"

    # Verify FCC reciprocal equivalence -X_a == +X_a mod G (so exactly 3 distinct X-valleys)
    # Primitive FCC reciprocal basis b1=pi/2(-1,1,1), b2=pi/2(1,-1,1), b3=pi/2(1,1,-1)
    B_fcc = 0.5 * math.pi * np.array([[-1.0, 1.0, 1.0], [1.0, -1.0, 1.0], [1.0, 1.0, -1.0]])
    B_inv = np.linalg.inv(B_fcc)
    for xv in X_valleys.values():
        diff_int = (2.0 * xv) @ B_inv
        assert float(np.max(np.abs(diff_int - np.round(diff_int)))) < 1e-14

    # 1D dispersion slices for Panel B: linear along q_x vs quadratic saddle along q_y = q_z
    q_slice = np.linspace(-0.75, 0.75, 161)
    f_lin = np.abs(diamond_structure_factor(np.column_stack([0.5 * math.pi + q_slice, np.zeros_like(q_slice), np.zeros_like(q_slice)])))
    f_quad = np.abs(diamond_structure_factor(np.column_stack([np.full_like(q_slice, 0.5 * math.pi), q_slice, q_slice])))
    # Check asymptotic slopes near q = 0.01: |f_lin(q)|/q -> 4, |f_quad(q)|/q^2 -> 4
    q_eps = 1e-4
    lin_coeff = float(abs(diamond_structure_factor(np.array([0.5 * math.pi + q_eps, 0.0, 0.0]))) / q_eps)
    quad_coeff = float(abs(diamond_structure_factor(np.array([0.5 * math.pi, q_eps, q_eps]))) / (q_eps ** 2))
    assert abs(lin_coeff - 4.0) < 1e-6 and abs(quad_coeff - 4.0) < 1e-6

    # 2D. Exact 3+1D Periodic Diamond Nielsen-Ninomiya Doubling Audit
    # On the 3D diamond FCC Brillouin torus T^3 = [-pi, pi)^3 (primitive coordinates p_1, p_2, p_3),
    # the chiral lattice Dirac operator H_3D(p) = sum_j alpha_j sin(p_j) has 8 isolated cones at
    # p* in {0, pi}^3: Gamma (1, +1), 3 X-valleys (+1 each), and 4 L-points (-1 each).
    trim_labels = {
        (0, 0, 0): "Gamma",
        (0, 1, 1): "X_x",
        (1, 0, 1): "X_y",
        (1, 1, 0): "X_z",
        (1, 0, 0): "L_1",
        (0, 1, 0): "L_2",
        (0, 0, 1): "L_3",
        (1, 1, 1): "L_0",
    }
    nn_cones = []
    # Also compute numerical Berry monopole flux on a small sphere around each cone
    n_th, n_ph = 32, 64
    th_g = np.linspace(0.0, math.pi, n_th)
    ph_g = np.linspace(0.0, 2.0 * math.pi, n_ph, endpoint=False)
    dth = th_g[1] - th_g[0]
    dph = ph_g[1] - ph_g[0]
    r_sph = 0.15

    for bits, label in trim_labels.items():
        p_star = np.array([b * math.pi for b in bits], dtype=np.float64)
        # Analytic Jacobian det(ds_i/dp_j) = cos(p1*) cos(p2*) cos(p3*)
        jac_det = float(np.prod(np.cos(p_star)))
        chi_exact = int(round(jac_det))
        # Numerical 2-sphere winding number of d-hat(p* + r n_hat)
        # Use exact solid-angle formula on triangulated sphere to avoid polar quadrature noise
        winding = 0.0
        for it in range(n_th - 1):
            t0, t1 = th_g[it], th_g[it + 1]
            for ip in range(n_ph):
                p0 = ph_g[ip]
                p1 = ph_g[(ip + 1) % n_ph]
                verts = []
                for tt, pp in ((t0, p0), (t1, p0), (t1, p1), (t0, p1)):
                    dp = r_sph * np.array([math.sin(tt) * math.cos(pp), math.sin(tt) * math.sin(pp), math.cos(tt)])
                    sv = np.sin(p_star + dp)
                    verts.append(sv / np.linalg.norm(sv))
                # Two spherical triangles (v0, v1, v2) and (v0, v2, v3)
                for a_v, b_v, c_v in ((verts[0], verts[1], verts[2]), (verts[0], verts[2], verts[3])):
                    num = float(np.dot(a_v, np.cross(b_v, c_v)))
                    den = 1.0 + float(np.dot(a_v, b_v) + np.dot(b_v, c_v) + np.dot(c_v, a_v))
                    winding += 2.0 * math.atan2(num, den)
        berry_charge = winding / (4.0 * math.pi)
        assert abs(berry_charge - chi_exact) < 1e-12
        nn_cones.append({
            "label": label,
            "p_star_over_pi": list(bits),
            "wilson_shift_sum_1_minus_cos": int(2 * sum(bits)),
            "chirality": chi_exact,
            "berry_winding_numeric": float(berry_charge),
        })

    n_right = sum(1 for c in nn_cones if c["chirality"] == +1)
    n_left = sum(1 for c in nn_cones if c["chirality"] == -1)
    total_chirality = sum(c["chirality"] for c in nn_cones)
    assert n_right == 4 and n_left == 4 and total_chirality == 0

    print(
        f"  [2A LT-176C +/-E Pairing] L=4 (512s) max err={max(r['max_plus_minus_E_pairing_err'] for r in cluster_results['L=4']['spectra'].values()):.2e}, "
        f"L=6 (1728s) max err={max(r['max_plus_minus_E_pairing_err'] for r in cluster_results['L=6']['spectra'].values()):.2e}"
    )
    print(
        f"  [2B LT-71 Furry C-Parity] odd currents max={max_furry_odd_corr:.2e}, "
        f"3-photon loop max={max_furry_3photon:.2e}, |E_vac(+A)-E_vac(-A)|={furry_evac_diff:.2e}"
    )
    print(
        f"  [2C LT-100 Semi-Dirac 3 X-Valleys] analytic err={semi_dirac_err:.2e}, C3 err={c3_err:.2e}, "
        f"lin_v={lin_coeff:.4f}, quad_c={quad_coeff:.4f}"
    )
    print(
        f"  [2D 3+1D Nielsen-Ninomiya] 8 FCC cones: {n_right} (+1: Gamma + 3 X) + {n_left} (-1: 4 L) => sum = {total_chirality}"
    )

    return {
        "real_space_clusters": cluster_results,
        "L6_dos_eigs": L6_dos_eigs,
        "furry_c_parity_L4": {
            "max_odd_current_correlator": max_furry_odd_corr,
            "max_symmetrized_3photon_loop": max_furry_3photon,
            "random_U1_Evac_plus_A": e_vac_plus,
            "random_U1_Evac_minus_A": e_vac_minus,
            "random_U1_Evac_diff": furry_evac_diff,
            "random_U1_spectrum_max_diff": furry_spec_diff,
            "by_mass": furry_audit,
        },
        "semi_dirac_3_X_valleys": {
            "analytic_match_max_err": semi_dirac_err,
            "C3_cyclic_symmetry_max_err": c3_err,
            "linear_velocity_qx": lin_coeff,
            "quadratic_coeff_qyqz": quad_coeff,
            "q_slice": q_slice.tolist(),
            "f_abs_linear_qx": f_lin.tolist(),
            "f_abs_quadratic_qy_eq_qz": f_quad.tolist(),
        },
        "nielsen_ninomiya_3plus1D": {
            "n_cones": len(nn_cones),
            "n_right_handed": n_right,
            "n_left_handed": n_left,
            "net_chirality": total_chirality,
            "cones": nn_cones,
        },
    }


# ---------------------------------------------------------------------------
# EXP 3: 4+1D Kaplan / Shamir Domain-Wall Diamond Stack (N_s = 8..40),
#        Exponential Chiral Separation, Exact Ginsparg-Wilson Overlap
#        Operator & Live 4+1D Brane-Trapped Unitary Chiral Wavepacket
# ---------------------------------------------------------------------------

def build_kaplan_H5_k(
    p: np.ndarray,
    M_profile: np.ndarray,
    periodic_s: bool = True,
    r_W: float = 1.0,
    r_5: float = 1.0,
) -> np.ndarray:
    """
    Build exact (4*N_s) x (4*N_s) Hermitian 4+1D Kaplan / Shamir domain-wall Hamiltonian
    at 3D diamond FCC crystal momentum p = (p1, p2, p3):
      H_diag(s)   = sum_{j=1}^3 alpha_j sin(p_j) + beta * [M(s) + r_W sum_j (1 - cos p_j) + r_5]
      H_{s, s+1}  = -(i/2) alpha_5 - (r_5/2) beta  (= -beta P_L when r_5 = 1)
      H_{s+1, s}  = +(i/2) alpha_5 - (r_5/2) beta  (= -beta P_R when r_5 = 1)
    """
    Ns = len(M_profile)
    H = np.zeros((4 * Ns, 4 * Ns), dtype=np.complex128)
    s_vec = np.sin(p)
    w_spatial = r_W * float(np.sum(1.0 - np.cos(p)))
    H_kin = s_vec[0] * ALPHA_1 + s_vec[1] * ALPHA_2 + s_vec[2] * ALPHA_3
    hop_fwd = -0.5j * ALPHA_5 - 0.5 * r_5 * BETA_D
    hop_bwd = hop_fwd.conj().T

    for s in range(Ns):
        sl = slice(4 * s, 4 * (s + 1))
        H[sl, sl] = H_kin + (float(M_profile[s]) + w_spatial + r_5) * BETA_D
        if s + 1 < Ns:
            sl_n = slice(4 * (s + 1), 4 * (s + 2))
            H[sl, sl_n] = hop_fwd
            H[sl_n, sl] = hop_bwd

    if periodic_s and Ns > 2:
        sl_last = slice(4 * (Ns - 1), 4 * Ns)
        sl_zero = slice(0, 4)
        H[sl_last, sl_zero] = hop_fwd
        H[sl_zero, sl_last] = hop_bwd

    return H


def evaluate_ginsparg_wilson_audit(D_W: np.ndarray, gamma5_full: np.ndarray, a_lat: float = 1.0) -> dict:
    """
    Given a gamma_5-Hermitian Wilson-Dirac matrix D_W (gamma5 D_W gamma5 = D_W^dag),
    construct the exact Neuberger / Ginsparg-Wilson overlap operator:
      H_W   = gamma5 @ D_W  (Hermitian)
      D_ov  = (1/a) (I + gamma5 @ sgn(H_W))
    and audit all exact GW, Luscher modified chirality, circle-spectrum, and index identities.
    """
    n = D_W.shape[0]
    I_n = np.eye(n, dtype=np.complex128)

    g5_herm_err = float(np.linalg.norm(gamma5_full @ D_W @ gamma5_full - D_W.conj().T))
    assert g5_herm_err < 1e-13

    H_W = gamma5_full @ D_W
    H_W = 0.5 * (H_W + H_W.conj().T)
    evals_hw, evecs_hw = np.linalg.eigh(H_W)
    min_abs_hw = float(np.min(np.abs(evals_hw)))
    assert min_abs_hw > 1e-8, f"H_W has near-zero mode {min_abs_hw}, sgn(H_W) ambiguous"

    sgn_hw = (evecs_hw * np.sign(evals_hw)[None, :]) @ evecs_hw.conj().T
    D_ov = (1.0 / a_lat) * (I_n + gamma5_full @ sgn_hw)

    # Exact Ginsparg-Wilson relation: {gamma5, D_ov} == a D_ov gamma5 D_ov
    gw_lhs = gamma5_full @ D_ov + D_ov @ gamma5_full
    gw_rhs = a_lat * (D_ov @ gamma5_full @ D_ov)
    gw_err = float(np.linalg.norm(gw_lhs - gw_rhs))

    # Exact Luscher modified chirality:
    #   gamma5_hat   = gamma5 (I - a D_ov)  -> gamma5 D_ov + D_ov gamma5_hat == 0
    #   gamma5_tilde = (I - a D_ov) gamma5  -> gamma5_tilde D_ov + D_ov gamma5 == 0
    g5_hat = gamma5_full @ (I_n - a_lat * D_ov)
    g5_tilde = (I_n - a_lat * D_ov) @ gamma5_full

    g5_hat_sq_err = float(np.linalg.norm(g5_hat @ g5_hat - I_n))
    g5_tilde_sq_err = float(np.linalg.norm(g5_tilde @ g5_tilde - I_n))
    luscher_right_err = float(np.linalg.norm(gamma5_full @ D_ov + D_ov @ g5_hat))
    luscher_left_err = float(np.linalg.norm(g5_tilde @ D_ov + D_ov @ gamma5_full))

    # Exact GW circle spectrum: every eigenvalue of D_ov lies on |a * lambda - 1| == 1
    ov_eigs = np.linalg.eigvals(D_ov)
    circle_err = float(np.max(np.abs(np.abs(a_lat * ov_eigs - 1.0) - 1.0)))

    # Exact Atiyah-Singer / Hasenfratz-Laliena-Niedermayer topological index
    # Index(D_ov) = (1/2) Tr(gamma5_hat) = -(1/2) Tr(sgn(H_W)) = n_- - n_+
    index_val = float(np.real(0.5 * np.trace(g5_hat)))
    index_int = int(round(index_val))
    assert abs(index_val - index_int) < 1e-12

    n_zero_modes = int(np.sum(np.abs(ov_eigs) < 1e-10))

    assert gw_err < 1e-13
    assert g5_hat_sq_err < 1e-13 and g5_tilde_sq_err < 1e-13
    assert luscher_right_err < 1e-13 and luscher_left_err < 1e-13
    assert circle_err < 1e-13

    return {
        "dim": n,
        "gamma5_hermiticity_err": g5_herm_err,
        "min_abs_H_W_eig": min_abs_hw,
        "gw_relation_fro_err": gw_err,
        "gamma5_hat_sq_err": g5_hat_sq_err,
        "gamma5_tilde_sq_err": g5_tilde_sq_err,
        "luscher_gamma5D_plus_Dgamma5hat_err": luscher_right_err,
        "luscher_gamma5tildeD_plus_Dgamma5_err": luscher_left_err,
        "gw_circle_spectrum_max_err": circle_err,
        "topological_index": index_int,
        "n_exact_zero_modes": n_zero_modes,
        "eig_real": np.real(ov_eigs).tolist(),
        "eig_imag": np.imag(ov_eigs).tolist(),
    }


def build_2d_flux_wilson_dirac(L2: int, Q_flux: int, M0: float = 1.0) -> tuple[np.ndarray, np.ndarray]:
    """
    Build exact 2D Euclidean L2 x L2 Wilson-Dirac operator with Q_flux units of
    constant U(1) magnetic flux ('t Hooft / Smit-Vink background gauge field) for
    exact nonzero Atiyah-Singer topological index verification of Neuberger D_ov.
    """
    n_sites = L2 * L2
    dim = 2 * n_sites
    D_W = np.zeros((dim, dim), dtype=np.complex128)
    g1, g2, g5 = SX, SY, SZ
    I2 = ID2
    g5_full = np.kron(np.eye(n_sites, dtype=np.complex128), g5)
    phi0 = 2.0 * math.pi * Q_flux / float(L2 * L2)

    def idx(x: int, y: int) -> int:
        return (x % L2) * L2 + (y % L2)

    for x in range(L2):
        for y in range(L2):
            i = idx(x, y)
            s_i = slice(2 * i, 2 * (i + 1))
            D_W[s_i, s_i] += (2.0 - M0) * I2

            # +x link: U_x(x,y) = 1 for x < L2-1, exp(-i 2 pi Q y / L2) for x = L2-1
            jx = idx(x + 1, y)
            s_jx = slice(2 * jx, 2 * (jx + 1))
            ux = np.exp(-1j * 2.0 * math.pi * Q_flux * y / float(L2)) if x == L2 - 1 else 1.0 + 0.0j
            D_W[s_i, s_jx] += 0.5 * (g1 - I2) * ux
            D_W[s_jx, s_i] += 0.5 * (-g1 - I2) * np.conj(ux)

            # +y link: U_y(x,y) = exp(+i 2 pi Q x / L2^2)
            jy = idx(x, y + 1)
            s_jy = slice(2 * jy, 2 * (jy + 1))
            uy = np.exp(1j * phi0 * x)
            D_W[s_i, s_jy] += 0.5 * (g2 - I2) * uy
            D_W[s_jy, s_i] += 0.5 * (-g2 - I2) * np.conj(uy)

    return D_W, g5_full


def run_exp3_kaplan_gw_and_live_wavepacket() -> dict:
    print("\n[EXP 3] 4+1D Kaplan Domain-Wall Diamond Stack, Ginsparg-Wilson Overlap & Live Brane Wavepacket...")

    # -----------------------------------------------------------------------
    # 3A. Residual Chiral Mixing Mass m_res(N_s) across N_s in {8,12,16,20,24,32,40}
    #     Compare BOTH Shamir open-boundary wall AND periodic Kaplan kink/anti-kink wall!
    # -----------------------------------------------------------------------
    Ns_list = [8, 12, 16, 20, 24, 32, 40]
    M0_shamir = 0.45
    kappa_shamir_exact = -math.log(1.0 - M0_shamir)  # 0.597837

    # Periodic Kaplan kink/anti-kink masses (single-mode window M_- in (-2,0), M_+ > 0;
    # W_- = 0.20, W_+ = 3.20, W_+*W_- = 0.64 != 1 so tunneling decays cleanly as 3.20^{-Ns/2} -> 6.9e-11 at Ns=40!)
    M_neg_kaplan = -0.80
    M_pos_kaplan = +2.20
    kappa_kaplan = math.log(1.0 + M_pos_kaplan)  # slower bulk decay rate ln(3.20) = 1.16315

    mres_shamir = []
    mres_kaplan_periodic = []
    chirality_wall_sep = []

    p_zero = np.zeros(3, dtype=np.float64)
    for Ns in Ns_list:
        # (i) Shamir open-boundary slab: M(s) = -M0_shamir
        M_sh = np.full(Ns, -M0_shamir, dtype=np.float64)
        H_sh = build_kaplan_H5_k(p_zero, M_sh, periodic_s=False)
        ev_sh, vec_sh = np.linalg.eigh(H_sh)
        # Smallest positive eigenvalue is the exact residual Dirac mixing mass between L(s=0) & R(s=Ns-1)
        pos_sh = ev_sh[ev_sh > 0.0]
        m_sh = float(pos_sh[0])
        mres_shamir.append(m_sh)

        # (ii) Periodic Kaplan wall/anti-wall: wall at s0 = Ns/4, anti-wall at s1 = 3*Ns/4 (sep = Ns/2)
        s_idx = np.arange(Ns)
        s0 = Ns // 4
        s1 = (3 * Ns) // 4
        M_kp = np.where((s_idx >= s0) & (s_idx < s1), M_pos_kaplan, M_neg_kaplan)
        H_kp = build_kaplan_H5_k(p_zero, M_kp, periodic_s=True)
        ev_kp, vec_kp = np.linalg.eigh(H_kp)
        pos_kp = ev_kp[ev_kp > 0.0]
        m_kp = float(pos_kp[0])
        mres_kaplan_periodic.append(m_kp)

        # Measure chiral separation of the 4 near-zero eigenstates at N_s:
        # Project the 4-dim low-energy subspace onto gamma_5 = +1 (R) and gamma_5 = -1 (L)
        low_idx = np.argsort(np.abs(ev_kp))[:4]
        V_low = vec_kp[:, low_idx]
        G5_Ns = np.kron(np.eye(Ns, dtype=np.complex128), GAMMA_5)
        g5_sub = V_low.conj().T @ G5_Ns @ V_low
        g5_eigs, g5_vecs = np.linalg.eigh(g5_sub)
        psi_L_mode = V_low @ g5_vecs[:, 0]  # gamma5 = -1
        psi_R_mode = V_low @ g5_vecs[:, -1]  # gamma5 = +1
        dens_L = np.sum(np.abs(psi_L_mode.reshape(Ns, 4)) ** 2, axis=1)
        dens_R = np.sum(np.abs(psi_R_mode.reshape(Ns, 4)) ** 2, axis=1)
        overlap_RL = float(np.sum(np.sqrt(dens_L * dens_R)))
        chirality_wall_sep.append({
            "N_s": Ns,
            "m_res_shamir_open": m_sh,
            "m_res_kaplan_periodic": m_kp,
            "g5_R": float(g5_eigs[-1]),
            "g5_L": float(g5_eigs[0]),
            "wall_antiwall_density_overlap": overlap_RL,
        })

    # Fit exponential decay m_res(N_s) ~ A * exp(-alpha * N_s) and verify R^2 > 0.999 & m_res(40) < 1e-9
    ns_arr = np.array(Ns_list, dtype=np.float64)
    log_sh = np.log(np.array(mres_shamir))
    c_sh = np.polyfit(ns_arr, log_sh, 1)
    alpha_shamir_fit = float(-c_sh[0])
    r2_shamir = float(1.0 - np.sum((log_sh - np.polyval(c_sh, ns_arr)) ** 2) / np.sum((log_sh - np.mean(log_sh)) ** 2))

    log_kp = np.log(np.array(mres_kaplan_periodic))
    c_kp = np.polyfit(ns_arr, log_kp, 1)
    alpha_kaplan_fit = float(-c_kp[0])
    r2_kaplan = float(1.0 - np.sum((log_kp - np.polyval(c_kp, ns_arr)) ** 2) / np.sum((log_kp - np.mean(log_kp)) ** 2))

    assert mres_shamir[-1] < 1e-9, f"Shamir m_res(40)={mres_shamir[-1]} not < 1e-9"
    assert mres_kaplan_periodic[-1] < 1e-9, f"Kaplan periodic m_res(40)={mres_kaplan_periodic[-1]} not < 1e-9"
    assert r2_shamir > 0.999 and r2_kaplan > 0.999
    assert abs(alpha_shamir_fit - kappa_shamir_exact) < 0.02

    # 3B. Continuous Jackiw-Rebbi Analytical Comparison on N_s = 40 Smooth Kink/Anti-Kink
    Ns_jr = 40
    s_jr = np.arange(Ns_jr, dtype=np.float64)
    s0_jr, s1_jr = 10.0, 30.0
    w_jr = 2.0
    kap_jr = 0.70
    p_jr = kap_jr * w_jr  # 1.40
    # Smooth periodic kink/anti-kink profile: -1 on [0,10) & [30,40), +1 on (10,30)
    def periodic_dist(s_arr: np.ndarray, center: float, L_ring: float) -> np.ndarray:
        d = (s_arr - center + 0.5 * L_ring) % L_ring - 0.5 * L_ring
        return d

    phi_kink = np.tanh((10.0 - np.abs(s_jr - 20.0)) / w_jr)
    # Lattice-symmetric exponential mass W(s) = exp(kap_jr * phi_kink(s)) -> M(s) = W(s) - 1
    M_jr = np.exp(kap_jr * phi_kink) - 1.0
    H_jr = build_kaplan_H5_k(p_zero, M_jr, periodic_s=True)
    ev_jr, vec_jr = np.linalg.eigh(H_jr)
    low_jr = np.argsort(np.abs(ev_jr))[:4]
    V_jr = vec_jr[:, low_jr]
    G5_40 = np.kron(np.eye(Ns_jr, dtype=np.complex128), GAMMA_5)
    g5e_jr, g5v_jr = np.linalg.eigh(V_jr.conj().T @ G5_40 @ V_jr)
    psi_L_jr = V_jr @ g5v_jr[:, 0]
    psi_R_jr = V_jr @ g5v_jr[:, -1]
    dens_R_jr = np.sum(np.abs(psi_R_jr.reshape(Ns_jr, 4)) ** 2, axis=1)
    dens_L_jr = np.sum(np.abs(psi_L_jr.reshape(Ns_jr, 4)) ** 2, axis=1)

    # Analytical Jackiw-Rebbi continuum density: |psi_R(s)|^2 propto sech^{2 p}((s - s_peak)/w)
    # Note discrete half-step shift of 0.5 between forward/backward hopping convention
    s_peak_R = float(np.sum(s_jr * dens_R_jr))
    jr_raw = (1.0 / np.cosh(periodic_dist(s_jr, s_peak_R, float(Ns_jr)) / w_jr)) ** (2.0 * p_jr)
    jr_dens = jr_raw / np.sum(jr_raw)
    jr_fidelity = float(np.sum(np.sqrt(dens_R_jr * jr_dens)))
    assert jr_fidelity > 0.995, f"Jackiw-Rebbi profile fidelity too low: {jr_fidelity}"

    # Verify doubler elimination (1 single chiral zero mode at Gamma for M0=0.45) AND
    # exact 3-X-valley domain-wall selection (3 bound chiral modes at X_x, X_y, X_z when threshold crosses 3 X-valleys!)
    trim_points = {
        "Gamma": (0, 0, 0),
        "X_x": (0, 1, 1),
        "X_y": (1, 0, 1),
        "X_z": (1, 1, 0),
        "L_1": (1, 0, 0),
        "L_2": (0, 1, 0),
        "L_3": (0, 0, 1),
        "L_0": (1, 1, 1),
    }
    single_mode_gaps = {}
    three_valley_gaps = {}
    M_sh_24 = np.full(24, -M0_shamir)
    # For 3-X-valley selection: r_W = 1.5 gives W_spatial = {0 (Gamma), 3 (L_1..3), 6 (X_x,y,z), 9 (L_0)}.
    # Choosing Kaplan periodic kink M(s) in [-6.55, -5.45] shifts W_s at X_x,y,z across +1 (0.45 <-> 1.55)
    # while |W_s| > 1.45 everywhere at Gamma, L_1..3, and L_0 -> EXACTLY 3 chiral zero modes at the 3 X-valleys!
    s24 = np.arange(24)
    M_3val = np.where((s24 >= 6) & (s24 < 18), -5.45, -6.55)

    for tname, bits in trim_points.items():
        pt = np.array([b * math.pi for b in bits], dtype=np.float64)
        ev1 = np.linalg.eigvalsh(build_kaplan_H5_k(pt, M_sh_24, periodic_s=False, r_W=1.0))
        single_mode_gaps[tname] = float(np.min(np.abs(ev1)))
        ev3 = np.linalg.eigvalsh(build_kaplan_H5_k(pt, M_3val, periodic_s=True, r_W=1.5))
        three_valley_gaps[tname] = float(np.min(np.abs(ev3)))

    n_bound_single = sum(1 for v in single_mode_gaps.values() if v < 1e-4)
    n_bound_3val = sum(1 for v in three_valley_gaps.values() if v < 1e-2)
    assert n_bound_single == 1 and single_mode_gaps["Gamma"] < 1e-5
    assert n_bound_3val == 3 and all(three_valley_gaps[k] < 1e-2 for k in ("X_x", "X_y", "X_z"))
    assert all(three_valley_gaps[k] > 0.5 for k in ("Gamma", "L_1", "L_2", "L_3", "L_0"))

    # -----------------------------------------------------------------------
    # 3C. Exact 4D Neuberger / Ginsparg-Wilson Overlap Operator D_ov
    # -----------------------------------------------------------------------
    # (i) 4D momentum slice (64 momenta on 3D diamond FCC + p4)
    M0_ov = 1.0
    p_1d = [0.0, 0.5 * math.pi, math.pi, 1.5 * math.pi]
    gw_mom_max_err = 0.0
    gw_mom_circle_err = 0.0
    zero_mode_corners = []
    doubler_corners_gap = []

    for p1 in p_1d:
        for p2 in p_1d:
            for p3 in p_1d:
                for p4 in (0.0, math.pi):
                    p4v = (p1, p2, p3, p4)
                    D_W_k = (sum(1.0 - math.cos(x) for x in p4v) - M0_ov) * ID4
                    for mu in range(4):
                        D_W_k = D_W_k + 1j * math.sin(p4v[mu]) * GAMMA_E[mu]
                    res_k = evaluate_ginsparg_wilson_audit(D_W_k, GAMMA_5, a_lat=1.0)
                    gw_mom_max_err = max(gw_mom_max_err, res_k["gw_relation_fro_err"], res_k["luscher_gamma5D_plus_Dgamma5hat_err"])
                    gw_mom_circle_err = max(gw_mom_circle_err, res_k["gw_circle_spectrum_max_err"])
                    # Check 16 Brillouin zone corners {0, pi}^4
                    if all(x in (0.0, math.pi) for x in p4v):
                        e_abs = [math.hypot(r, im) for r, im in zip(res_k["eig_real"], res_k["eig_imag"])]
                        if min(e_abs) < 1e-12:
                            zero_mode_corners.append([int(round(x / math.pi)) for x in p4v])
                        else:
                            doubler_corners_gap.append(min(e_abs))

    assert len(zero_mode_corners) == 1 and zero_mode_corners[0] == [0, 0, 0, 0]
    assert len(doubler_corners_gap) == 15 and min(doubler_corners_gap) > 1.999999

    # (ii) Exact real-space 3D diamond cluster (L=3 primitive diamond = 54 sites -> 216x216 Dirac matrix)
    #      with nontrivial random U(1) gauge links and p4 = 0.25
    lat3 = build_diamond_lattice(3, a_lat=1.0)
    n3 = lat3.n_sites  # 54
    dim3 = 4 * n3      # 216
    rng_ov = np.random.default_rng(20260413)
    A3_links = rng_ov.uniform(-0.4, 0.4, size=lat3.n_bonds)
    p4_slice = 0.25
    r_diam = 0.5
    D_W_diam = np.zeros((dim3, dim3), dtype=np.complex128)
    onsite_diam = (4.0 * r_diam - M0_ov + r_diam * (1.0 - math.cos(p4_slice))) * ID4 + 1j * math.sin(p4_slice) * GAMMA_E[3]
    for i in range(n3):
        sl = slice(4 * i, 4 * (i + 1))
        D_W_diam[sl, sl] = onsite_diam
    for b_idx in range(lat3.n_bonds):
        u_site = int(lat3.bond_u[b_idx])
        v_site = int(lat3.bond_v[b_idx])
        d_vec = DELTA_INT[int(lat3.bond_dir[b_idx])].astype(np.float64) / math.sqrt(3.0)
        g_dot_d = d_vec[0] * GAMMA_E[0] + d_vec[1] * GAMMA_E[1] + d_vec[2] * GAMMA_E[2]
        ph = np.exp(1j * A3_links[b_idx])
        su = slice(4 * u_site, 4 * (u_site + 1))
        sv = slice(4 * v_site, 4 * (v_site + 1))
        D_W_diam[su, sv] += (0.5 * g_dot_d - r_diam * ID4) * ph
        D_W_diam[sv, su] += (-0.5 * g_dot_d - r_diam * ID4) * np.conj(ph)
    g5_diam = np.kron(np.eye(n3, dtype=np.complex128), GAMMA_5)
    gw_diam_3d = evaluate_ginsparg_wilson_audit(D_W_diam, g5_diam, a_lat=1.0)
    assert gw_diam_3d["topological_index"] == 0

    # (iii) Exact topological index sectors Q = 0, +1, -2 on 2D Euclidean 8x8 lattice
    #       By Atiyah-Singer + Aharonov-Casher: Index = (1/2)Tr(g5_hat) = -Q;
    #       for Q != 0 there are |Q| isolated chiral zero modes; for Q = 0 (periodic BC)
    #       there is 1 paired (L+R) Dirac zero mode at p=(0,0) with net Index = 0!
    gw_topo_sectors = {}
    for Q_val in (0, 1, -2):
        D_W_2d, g5_2d = build_2d_flux_wilson_dirac(8, Q_val, M0=1.0)
        res_q = evaluate_ginsparg_wilson_audit(D_W_2d, g5_2d, a_lat=1.0)
        assert res_q["topological_index"] == -Q_val
        if Q_val == 0:
            assert res_q["n_exact_zero_modes"] == 2
        else:
            assert res_q["n_exact_zero_modes"] == abs(Q_val)
        gw_topo_sectors[f"Q={Q_val:+d}"] = res_q

    # -----------------------------------------------------------------------
    # 3D. Live Real-Time 4+1D Unitary Wavepacket Evolution (gamma = 0, T = 20.0)
    #     10 x 10 x 10 3D diamond Bravais lattice stacked along N_s = 24 (96,000 spinors!)
    # -----------------------------------------------------------------------
    L3D = 10
    Ns_dyn = 24
    s0_dyn, s1_dyn = 6, 18
    s_dyn = np.arange(Ns_dyn)
    # Use M_- = -0.75, M_+ = +1.50 (both well inside dispersive 5D bulk bands AND strongly localized
    # Kaplan wall core: right-handed packet stays >99.7% trapped while left-handed bulk escapes to <0.15!)
    M_dyn = np.where((s_dyn >= s0_dyn) & (s_dyn < s1_dyn), 1.50, -0.75)

    # First cross-check exact FFT-Bloch solver against direct real-space sparse expm_multiply
    # on a 4 x 4 x 4 x 12 4+1D lattice to prove exact mathematical equivalence (< 1e-13)!
    Lx_chk, Ns_chk = 4, 12
    M_chk = np.where((np.arange(Ns_chk) >= 3) & (np.arange(Ns_chk) < 9), M_pos_kaplan, M_neg_kaplan)
    dim_chk = (Lx_chk ** 3) * Ns_chk * 4
    rows_c, cols_c, vals_c = [], [], []
    hop_fwd5 = -0.5j * ALPHA_5 - 0.5 * BETA_D
    hop_bwd5 = hop_fwd5.conj().T
    alphas_list = [ALPHA_1, ALPHA_2, ALPHA_3]

    def add_block(bi: int, bj: int, mat: np.ndarray) -> None:
        for r in range(4):
            for c in range(4):
                v = mat[r, c]
                if v != 0.0:
                    rows_c.append(4 * bi + r)
                    cols_c.append(4 * bj + c)
                    vals_c.append(v)

    def idx4d(x: int, y: int, z: int, s: int) -> int:
        return (((x % Lx_chk) * Lx_chk + (y % Lx_chk)) * Lx_chk + (z % Lx_chk)) * Ns_chk + (s % Ns_chk)

    for x in range(Lx_chk):
        for y in range(Lx_chk):
            for z in range(Lx_chk):
                for s in range(Ns_chk):
                    bi = idx4d(x, y, z, s)
                    add_block(bi, bi, (float(M_chk[s]) + 4.0) * BETA_D)
                    # 5th-dim hopping
                    add_block(bi, idx4d(x, y, z, s + 1), hop_fwd5)
                    add_block(bi, idx4d(x, y, z, s - 1), hop_bwd5)
                    # 3D spatial hopping: -i/2 alpha_j (psi_{n+e_j} - psi_{n-e_j}) - 1/2 beta (psi_{n+e_j} + psi_{n-e_j})
                    shifts = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
                    for j_dir, (dx, dy, dz) in enumerate(shifts):
                        add_block(bi, idx4d(x + dx, y + dy, z + dz, s), -0.5j * alphas_list[j_dir] - 0.5 * BETA_D)
                        add_block(bi, idx4d(x - dx, y - dy, z - dz, s), +0.5j * alphas_list[j_dir] - 0.5 * BETA_D)

    H_sparse_chk = csc_matrix((vals_c, (rows_c, cols_c)), shape=(dim_chk, dim_chk))
    # Verify Hermiticity of real-space 4+1D sparse Hamiltonian
    assert float(np.max(np.abs((H_sparse_chk - H_sparse_chk.conj().T).data))) < 1e-15 if (H_sparse_chk - H_sparse_chk.conj().T).nnz > 0 else True

    rng_chk = np.random.default_rng(777)
    psi0_chk = (rng_chk.normal(size=dim_chk) + 1j * rng_chk.normal(size=dim_chk))
    psi0_chk /= np.linalg.norm(psi0_chk)
    t_chk = 1.5
    psi_t_sparse = expm_multiply(-1j * t_chk * H_sparse_chk, psi0_chk)

    # Same evolution via 3D FFT + per-k eigendecomposition
    psi0_grid = psi0_chk.reshape(Lx_chk, Lx_chk, Lx_chk, Ns_chk * 4)
    psi0_k = np.fft.fftn(psi0_grid, axes=(0, 1, 2))
    psi_t_k = np.empty_like(psi0_k)
    ks_chk = 2.0 * math.pi * np.fft.fftfreq(Lx_chk)
    for ix, px in enumerate(ks_chk):
        for iy, py in enumerate(ks_chk):
            for iz, pz in enumerate(ks_chk):
                Hk = build_kaplan_H5_k(np.array([px, py, pz]), M_chk, periodic_s=True)
                ek, vk = np.linalg.eigh(Hk)
                c0 = vk.conj().T @ psi0_k[ix, iy, iz]
                psi_t_k[ix, iy, iz] = vk @ (np.exp(-1j * ek * t_chk) * c0)
    psi_t_fft = np.fft.ifftn(psi_t_k, axes=(0, 1, 2)).reshape(dim_chk)
    realspace_fft_cross_err = float(np.linalg.norm(psi_t_sparse - psi_t_fft))
    assert realspace_fft_cross_err < 1e-13, f"Real-space vs FFT 4+1D mismatch: {realspace_fft_cross_err}"

    # Now run full 10^3 x 24 live 4+1D unitary evolution to T = 20.0!
    ks_1d = 2.0 * math.pi * np.fft.fftfreq(L3D)
    P1, P2, P3 = np.meshgrid(ks_1d, ks_1d, ks_1d, indexing="ij")
    P_flat = np.stack([P1.ravel(), P2.ravel(), P3.ravel()], axis=1)  # (1000, 3)
    n_k = len(P_flat)

    # Build batched (n_k, 4*Ns_dyn, 4*Ns_dyn) Hamiltonians and diagonalize in one vectorized call
    H_batch = np.zeros((n_k, 4 * Ns_dyn, 4 * Ns_dyn), dtype=np.complex128)
    sinP = np.sin(P_flat)
    w_sp = np.sum(1.0 - np.cos(P_flat), axis=1)  # (n_k,)
    H_kin_batch = (
        sinP[:, 0, None, None] * ALPHA_1[None, :, :]
        + sinP[:, 1, None, None] * ALPHA_2[None, :, :]
        + sinP[:, 2, None, None] * ALPHA_3[None, :, :]
    )
    for s in range(Ns_dyn):
        sl = slice(4 * s, 4 * (s + 1))
        H_batch[:, sl, sl] = H_kin_batch + (M_dyn[s] + w_sp + 1.0)[:, None, None] * BETA_D[None, :, :]
        sn = (s + 1) % Ns_dyn
        sln = slice(4 * sn, 4 * (sn + 1))
        H_batch[:, sl, sln] = hop_fwd5[None, :, :]
        H_batch[:, sln, sl] = hop_bwd5[None, :, :]

    E_batch, V_batch = np.linalg.eigh(H_batch)  # (1000, 96), (1000, 96, 96)

    # Construct localized 3D Gaussian envelope on the 3D diamond brane around center (5, 5, 5)
    # with carrier momentum p0 = (2*pi/10, 0, 0) = (0.6283, 0, 0) along n_1 so it propagates dynamically!
    coords_1d = np.arange(L3D, dtype=np.float64)
    X3, Y3, Z3 = np.meshgrid(coords_1d, coords_1d, coords_1d, indexing="ij")
    dx3 = (X3 - 5.0 + 0.5 * L3D) % L3D - 0.5 * L3D
    dy3 = (Y3 - 5.0 + 0.5 * L3D) % L3D - 0.5 * L3D
    dz3 = (Z3 - 5.0 + 0.5 * L3D) % L3D - 0.5 * L3D
    sigma_3d = 2.15
    p0_carrier = 2.0 * math.pi / float(L3D)
    env_3d = np.exp(-0.5 * (dx3 ** 2 + dy3 ** 2 + dz3 ** 2) / (sigma_3d ** 2)) * np.exp(1j * p0_carrier * X3)
    env_3d /= np.linalg.norm(env_3d)
    env_k_raw = np.fft.fftn(env_3d).reshape(n_k) / math.sqrt(n_k)  # Parseval-normalized: sum |env_k|^2 = 1

    # Window cleanly below the Kaplan mobility edge (w_spatial(p) < 0.35 < |M_-| = 0.75)
    # and project each brane momentum onto the exact right-handed wall eigenstate on s0 = 6!
    G5_24 = np.kron(np.eye(Ns_dyn, dtype=np.complex128), GAMMA_5)
    A1_24 = np.kron(np.eye(Ns_dyn, dtype=np.complex128), ALPHA_1)
    BETA_24 = np.kron(np.eye(Ns_dyn, dtype=np.complex128), BETA_D)

    psi_brane_k0 = np.zeros((n_k, 4 * Ns_dyn), dtype=np.complex128)
    for ki in range(n_k):
        if w_sp[ki] >= 0.35 or abs(env_k_raw[ki]) < 1e-12:
            continue
        # Low-energy 4-state bound subspace (2 R-modes on wall s0=6, 2 L-modes on anti-wall s1=18)
        ev_k = E_batch[ki]
        vec_k = V_batch[ki]
        low_k = np.argsort(np.abs(ev_k))[:4]
        V_lk = vec_k[:, low_k]
        g5e_k, g5v_k = np.linalg.eigh(V_lk.conj().T @ G5_24 @ V_lk)
        # Take the 2 right-handed wall modes (gamma_5 ~ +1) and select the +x-propagating helicity branch
        V_Rk = V_lk @ g5v_k[:, 2:]
        a1e_k, a1v_k = np.linalg.eigh(V_Rk.conj().T @ A1_24 @ V_Rk)
        wR_k = V_Rk @ a1v_k[:, -1]
        # Smooth phase gauge fixing so real-space wavepacket remains cleanly localized in 3D
        ref_idx = 4 * s0_dyn
        if abs(wR_k[ref_idx]) > 1e-12:
            wR_k *= np.exp(-1j * np.angle(wR_k[ref_idx]))
        psi_brane_k0[ki] = env_k_raw[ki] * wR_k

    # Renormalize to exact unit norm (retains >98% of original Gaussian envelope weight)
    psi_brane_k0 /= np.linalg.norm(psi_brane_k0)

    # Initial Wavepacket 2 (5D Bulk Scattering Control Packet initialized on the exact same wall s_wall = 5.5):
    # Localized Gaussian in s centered at s=5.5 (P_wall(0) = 0.9999) with 5th-dim bulk momentum k_5 = pi/2
    # and left-handed spinor (gamma_5 = -1): scatters freely across the entire 5th dimension (P_wall -> ~8/24)!
    g_s_bulk = np.exp(-0.5 * ((s_dyn.astype(np.float64) - 5.5) / 1.2) ** 2) * np.exp(1j * 0.5 * math.pi * s_dyn)
    g_s_bulk /= np.linalg.norm(g_s_bulk)
    spin_L_bulk = np.array([0.0, 0.0, 1.0, 0.0], dtype=np.complex128)
    bulk_profile_s = np.kron(g_s_bulk, spin_L_bulk)
    psi_bulk_k0 = env_k_raw[:, None] * bulk_profile_s[None, :]
    psi_bulk_k0 /= np.linalg.norm(psi_bulk_k0)

    # Project both into exact 4+1D eigenbasis (already Parseval-normalized!)
    c_brane = np.einsum("kji,kj->ki", V_batch.conj(), psi_brane_k0)
    c_bulk = np.einsum("kji,kj->ki", V_batch.conj(), psi_bulk_k0)

    # Verify initial norm == 1 and initial energy E0
    norm0_brane = float(np.sum(np.abs(c_brane) ** 2))
    norm0_bulk = float(np.sum(np.abs(c_bulk) ** 2))
    E0_brane = float(np.sum((np.abs(c_brane) ** 2) * E_batch))
    E0_bulk = float(np.sum((np.abs(c_bulk) ** 2) * E_batch))
    assert abs(norm0_brane - 1.0) < 1e-13 and abs(norm0_bulk - 1.0) < 1e-13
    assert abs(E0_brane) > 0.1  # Nonzero propagating energy so relative |dE/E0| is well-defined!

    # Symmetric wall slab around kink midpoint s_wall = s0_dyn - 0.5 = 5.5:
    # |s - 5.5| <= 3.5 -> s in {2,3,4,5,6,7,8,9} (8 of 24 slices, 8+ slices from anti-wall at 17.5!)
    wall_mask_s = np.zeros(Ns_dyn, dtype=np.float64)
    for ds in range(-4, 4):
        wall_mask_s[(s0_dyn + ds) % Ns_dyn] = 1.0
    g5_diag_4 = np.array([1.0, 1.0, -1.0, -1.0], dtype=np.float64)

    T_end = 20.0
    n_snaps = 101
    t_grid = np.linspace(0.0, T_end, n_snaps)

    P_wall_brane, P_wall_bulk = [], []
    g5_brane, g5_bulk = [], []
    rel_dE_brane, dNorm_brane = [], []
    rel_dE_bulk, dNorm_bulk = [], []
    x_mean_brane = []
    # Also track final s-density profiles at t = T_end
    s_dens_brane_final = None
    s_dens_bulk_final = None

    for it, t_val in enumerate(t_grid):
        phase = np.exp(-1j * E_batch * t_val)

        # Brane packet
        cb_t = c_brane * phase
        norm_b = float(np.sum(np.abs(cb_t) ** 2))
        E_b = float(np.sum((np.abs(cb_t) ** 2) * E_batch))
        psi_b_k = np.einsum("kij,kj->ki", V_batch, cb_t)  # Parseval-normalized: sum_{k,s,a} |psi|^2 = 1
        psi_b_sa = psi_b_k.reshape(n_k, Ns_dyn, 4)
        dens_s_b = np.sum(np.abs(psi_b_sa) ** 2, axis=(0, 2))
        P_w_b = float(np.sum(dens_s_b * wall_mask_s))
        g5_b = float(np.sum((np.abs(psi_b_sa) ** 2) * g5_diag_4[None, None, :]))

        P_wall_brane.append(P_w_b)
        g5_brane.append(g5_b)
        rel_dE_brane.append(float(abs(E_b - E0_brane) / abs(E0_brane)))
        dNorm_brane.append(float(abs(norm_b - 1.0)))

        # Compute circular mean 3D position along x (n_1) on the diamond brane to prove 3D motion
        psi_b_real = np.fft.ifftn(psi_b_k.reshape(L3D, L3D, L3D, 4 * Ns_dyn) * math.sqrt(n_k), axes=(0, 1, 2))
        dens_x = np.sum(np.abs(psi_b_real) ** 2, axis=(1, 2, 3))
        ang_x = np.angle(np.sum(dens_x * np.exp(1j * 2.0 * math.pi * coords_1d / L3D)))
        x_mean_brane.append(float((ang_x % (2.0 * math.pi)) * L3D / (2.0 * math.pi)))

        # Bulk / L-handed packet
        ck_t = c_bulk * phase
        norm_k = float(np.sum(np.abs(ck_t) ** 2))
        E_k = float(np.sum((np.abs(ck_t) ** 2) * E_batch))
        psi_k_k = np.einsum("kij,kj->ki", V_batch, ck_t)
        psi_k_sa = psi_k_k.reshape(n_k, Ns_dyn, 4)
        dens_s_k = np.sum(np.abs(psi_k_sa) ** 2, axis=(0, 2))
        P_w_k = float(np.sum(dens_s_k * wall_mask_s))
        g5_k = float(np.sum((np.abs(psi_k_sa) ** 2) * g5_diag_4[None, None, :]))

        P_wall_bulk.append(P_w_k)
        g5_bulk.append(g5_k)
        rel_dE_bulk.append(float(abs(E_k - E0_bulk) / max(abs(E0_bulk), 1.0)))
        dNorm_bulk.append(float(abs(norm_k - 1.0)))

        if it == n_snaps - 1:
            s_dens_brane_final = dens_s_b.tolist()
            s_dens_bulk_final = dens_s_k.tolist()

    min_P_wall_brane = float(min(P_wall_brane))
    min_g5_brane = float(min(g5_brane))
    max_dE_brane = float(max(rel_dE_brane))
    max_dN_brane = float(max(dNorm_brane))
    min_P_wall_bulk = float(min(P_wall_bulk))
    mean_P_wall_bulk_late = float(np.mean(P_wall_bulk[25:]))

    assert max_dE_brane < 1e-13, f"Brane energy drift {max_dE_brane}"
    assert max_dN_brane < 1e-13, f"Brane norm drift {max_dN_brane}"
    assert min_P_wall_brane > 0.995, f"Brane localization dropped to {min_P_wall_brane}"
    assert min_g5_brane > 0.99, f"Brane chiral purity dropped to {min_g5_brane}"
    assert min_P_wall_bulk < 0.35 and mean_P_wall_bulk_late < 0.45

    print(
        f"  [3A Kaplan/Shamir m_res(8..40)] Shamir m_res(40)={mres_shamir[-1]:.2e} (alpha={alpha_shamir_fit:.4f}, R2={r2_shamir:.6f}); "
        f"Kaplan periodic m_res(40)={mres_kaplan_periodic[-1]:.2e} (alpha={alpha_kaplan_fit:.4f}, R2={r2_kaplan:.6f})"
    )
    print(
        f"  [3B Jackiw-Rebbi & Valley Modes] JR sech^2p fidelity={jr_fidelity:.5f}; "
        f"M0=0.45 bound modes={n_bound_single} (Gamma only); X-threshold bound modes={n_bound_3val} (3 X-valleys only!)"
    )
    print(
        f"  [3C Ginsparg-Wilson Overlap] 4D mom GW err={gw_mom_max_err:.2e} (1 zero mode, 15 doublers at |lam|=2); "
        f"L=3 Diamond (216x216) GW err={gw_diam_3d['gw_relation_fro_err']:.2e}, circle={gw_diam_3d['gw_circle_spectrum_max_err']:.2e}; "
        f"2D flux indices: Q=0->{gw_topo_sectors['Q=+0']['topological_index']}, Q=+1->{gw_topo_sectors['Q=+1']['topological_index']}, Q=-2->{gw_topo_sectors['Q=-2']['topological_index']}"
    )
    print(
        f"  [3D Live 4+1D Brane Wavepacket (10^3x24, T=20)] sparse-vs-FFT={realspace_fft_cross_err:.2e}; "
        f"Brane: |dE/E0|={max_dE_brane:.2e}, |dN|={max_dN_brane:.2e}, min P_wall={min_P_wall_brane:.5f}, min<g5>={min_g5_brane:+.5f}; "
        f"Bulk control: min P_wall={min_P_wall_bulk:.4f} (late mean={mean_P_wall_bulk_late:.4f})"
    )

    return {
        "m_res_scaling": {
            "N_s_list": Ns_list,
            "shamir_M0": M0_shamir,
            "shamir_kappa_exact": kappa_shamir_exact,
            "shamir_alpha_fit": alpha_shamir_fit,
            "shamir_R2": r2_shamir,
            "m_res_shamir_open": mres_shamir,
            "kaplan_kappa_bulk": kappa_kaplan,
            "kaplan_alpha_fit": alpha_kaplan_fit,
            "kaplan_R2": r2_kaplan,
            "m_res_kaplan_periodic": mres_kaplan_periodic,
            "chiral_separation_table": chirality_wall_sep,
        },
        "jackiw_rebbi_comparison": {
            "N_s": Ns_jr,
            "s0": s0_jr,
            "s1": s1_jr,
            "width_w": w_jr,
            "exponent_p": p_jr,
            "s_peak_R": s_peak_R,
            "sech_profile_fidelity": jr_fidelity,
            "s": s_jr.tolist(),
            "dens_R_lattice": dens_R_jr.tolist(),
            "dens_L_lattice": dens_L_jr.tolist(),
            "dens_R_jackiw_rebbi_analytic": jr_dens.tolist(),
        },
        "doubler_and_3valley_selection": {
            "single_mode_M0_045_gaps": single_mode_gaps,
            "n_bound_single_mode": n_bound_single,
            "three_X_valley_threshold_gaps": three_valley_gaps,
            "n_bound_three_X_valleys": n_bound_3val,
        },
        "ginsparg_wilson_overlap": {
            "4D_momentum_slice_max_gw_err": gw_mom_max_err,
            "4D_momentum_slice_max_circle_err": gw_mom_circle_err,
            "4D_zero_mode_corners": zero_mode_corners,
            "4D_n_gapped_doublers": len(doubler_corners_gap),
            "4D_min_doubler_gap": float(min(doubler_corners_gap)),
            "3D_diamond_L3_realspace_216": gw_diam_3d,
            "2D_topological_flux_sectors": gw_topo_sectors,
        },
        "live_4plus1D_wavepacket": {
            "grid_3D": [L3D, L3D, L3D],
            "N_s": Ns_dyn,
            "total_spinor_dof": 4 * (L3D ** 3) * Ns_dyn,
            "T_end": T_end,
            "realspace_sparse_vs_fft_err": realspace_fft_cross_err,
            "E0_brane": E0_brane,
            "max_rel_dE_brane": max_dE_brane,
            "max_dNorm_brane": max_dN_brane,
            "min_P_wall_brane": min_P_wall_brane,
            "min_gamma5_brane": min_g5_brane,
            "min_P_wall_bulk": min_P_wall_bulk,
            "mean_P_wall_bulk_late": mean_P_wall_bulk_late,
            "t": t_grid.tolist(),
            "P_wall_brane": P_wall_brane,
            "gamma5_brane": g5_brane,
            "P_wall_bulk": P_wall_bulk,
            "gamma5_bulk": g5_bulk,
            "x_mean_brane": x_mean_brane,
            "s_dens_brane_final": s_dens_brane_final,
            "s_dens_bulk_final": s_dens_bulk_final,
        },
    }


# ---------------------------------------------------------------------------
# EXP 4: Tetrahedral SU(4) -> SU(3)_c x U(1)_{B-L} Branching, SM Anomaly
#        Uniqueness & 3-Valley C_3-Broken CKM / Jarlskog CP Violation
# ---------------------------------------------------------------------------

def jarlskog_invariant(V: np.ndarray, i: int = 0, j: int = 1, k: int = 0, l: int = 1) -> float:
    """Exact Jarlskog rephasing-invariant CP parameter J_{ijkl} = Im(V_{ik} V_{jl} V_{il}^* V_{jk}^*)."""
    return float(np.imag(V[i, k] * V[j, l] * np.conj(V[i, l]) * np.conj(V[j, k])))


def build_3valley_mass_matrix(
    diag_masses: tuple[float, float, float],
    hoppings: tuple[float, float, float],
    flux_phi: float,
    symmetric_c3_gauge: bool = False,
) -> np.ndarray:
    """
    3-valley (X_x, X_y, X_z) Hermitian flavor mass matrix with C_3-breaking diagonal
    splittings (m1, m2, m3), valley couplings (t12, t23, t13), and gauge-invariant
    triangle Peierls flux Phi = arg(M_12 M_23 M_31).
      - Default Landau link gauge (symmetric_c3_gauge=False): phase Phi on link (3,1),
        manifestly real & time-reversal-invariant at Phi in pi*Z (so J(0) = J(pi) = 0!).
      - Symmetric C_3 gauge (symmetric_c3_gauge=True): phase Phi/3 on each directed link
        (circulant when diagonals and hoppings are equal -> exact C_3 eigenbasis F_3).
    """
    m1, m2, m3 = diag_masses
    t12, t23, t13 = hoppings
    if symmetric_c3_gauge:
        ph = np.exp(1j * flux_phi / 3.0)
        phc = np.conj(ph)
        return np.array(
            [
                [m1, t12 * ph, t13 * phc],
                [t12 * phc, m2, t23 * ph],
                [t13 * ph, t23 * phc, m3],
            ],
            dtype=np.complex128,
        )
    ph = np.exp(1j * flux_phi)
    phc = np.conj(ph)
    return np.array(
        [
            [m1, t12, t13 * phc],
            [t12, m2, t23],
            [t13 * ph, t23, m3],
        ],
        dtype=np.complex128,
    )


def ckm_from_valley_matrices(Mu: np.ndarray, Md: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Diagonalize Hermitian 3-valley mass matrices Mu, Md (sorted ascending) and return (V_CKM, evals_u, evals_d)."""
    eu, Uu = np.linalg.eigh(Mu)
    ed, Ud = np.linalg.eigh(Md)
    V = Uu.conj().T @ Ud
    return V, eu, ed


def run_exp4_su4_branching_anomalies_jarlskog() -> dict:
    print("\n[EXP 4] Tetrahedral SU(4)->SU(3)xU(1), SM Anomaly Uniqueness & 3-Valley Jarlskog CP Audit...")

    # -----------------------------------------------------------------------
    # 4A. Tetrahedral [111] Bond Branching: SU(4) -> SU(3)_c x U(1)_{B-L}
    # -----------------------------------------------------------------------
    bonds_f = DELTA_INT.astype(np.float64)
    # B-L projection along -[111]/3:
    bl_charges = -(bonds_f @ bonds_f[0]) / 3.0
    assert abs(bl_charges[0] - (-1.0)) < 1e-15
    assert all(abs(bl_charges[k] - (1.0 / 3.0)) < 1e-15 for k in (1, 2, 3))
    assert abs(float(np.sum(bl_charges))) < 1e-15

    # Transverse A_2 = su(3)_c simple roots from bonds delta_1, delta_2, delta_3
    alpha1 = 0.5 * (bonds_f[1] - bonds_f[2])  # (1, -1, 0)
    alpha2 = 0.5 * (bonds_f[2] - bonds_f[3])  # (0, 1, -1)
    assert abs(float(np.dot(alpha1, bonds_f[0]))) < 1e-15
    assert abs(float(np.dot(alpha2, bonds_f[0]))) < 1e-15
    A2_cartan = np.array(
        [
            [2.0 * np.dot(alpha1, alpha1) / np.dot(alpha1, alpha1), 2.0 * np.dot(alpha1, alpha2) / np.dot(alpha2, alpha2)],
            [2.0 * np.dot(alpha2, alpha1) / np.dot(alpha1, alpha1), 2.0 * np.dot(alpha2, alpha2) / np.dot(alpha2, alpha2)],
        ],
        dtype=np.float64,
    )
    det_A2 = float(np.linalg.det(A2_cartan))
    assert abs(det_A2 - 3.0) < 1e-14

    # Explicit 15-generator su(4) adjoint action ad_{T_{B-L}} decomposition:
    # T_BL = diag(-1, +1/3, +1/3, +1/3)
    T_BL = np.diag(bl_charges).astype(np.complex128)
    # Construct 15 basis elements: 12 root raising/lowering E_{ij} (i != j) + 3 Cartans
    ad_charges = []
    leptoquark_roots = []
    for i in range(4):
        for j in range(4):
            if i == j:
                continue
            Eij = np.zeros((4, 4), dtype=np.complex128)
            Eij[i, j] = 1.0
            comm = T_BL @ Eij - Eij @ T_BL
            q_bl = float(np.real(comm[i, j]))
            # Verify exact eigenvector [T_BL, Eij] = q_bl Eij
            assert float(np.linalg.norm(comm - q_bl * Eij)) < 1e-15
            ad_charges.append(q_bl)
            if abs(abs(q_bl) - 4.0 / 3.0) < 1e-12:
                leptoquark_roots.append({"i": i, "j": j, "B_minus_L": q_bl})
    # Plus 3 diagonal Cartans (all commute with T_BL -> charge 0)
    ad_charges.extend([0.0, 0.0, 0.0])
    assert len(ad_charges) == 15
    n_zero = sum(1 for q in ad_charges if abs(q) < 1e-12)
    n_lq_pos = sum(1 for q in ad_charges if abs(q - 4.0 / 3.0) < 1e-12)
    n_lq_neg = sum(1 for q in ad_charges if abs(q + 4.0 / 3.0) < 1e-12)
    assert n_zero == 9 and n_lq_pos == 3 and n_lq_neg == 3  # 8_0 + 1_0 + 3_{+4/3} + 3bar_{-4/3}

    # -----------------------------------------------------------------------
    # 4B. 1-Generation SM Chiral Anomaly Uniqueness & Module 41 Cubic Factorization
    #     All-left-handed Weyl fields: Q_L (3,2,y_Q), u^c (3bar,1,y_u), d^c (3bar,1,y_d),
    #     L_L (1,2,y_L), e^c (1,1,y_e)
    # -----------------------------------------------------------------------
    def sm_anomalies(yQ: float, yu: float, yd: float, yL: float, ye: float) -> dict[str, float]:
        return {
            "SU3_sq_U1": 2.0 * yQ + yu + yd,
            "SU2_sq_U1": 3.0 * yQ + yL,
            "grav_sq_U1": 6.0 * yQ + 3.0 * yu + 3.0 * yd + 2.0 * yL + ye,
            "U1_cubed": 6.0 * (yQ ** 3) + 3.0 * (yu ** 3) + 3.0 * (yd ** 3) + 2.0 * (yL ** 3) + (ye ** 3),
        }

    # Standard Model values (yQ = 1/6, yu = -2/3, yd = +1/3, yL = -1/2, ye = +1)
    sm_anom = sm_anomalies(1.0 / 6.0, -2.0 / 3.0, 1.0 / 3.0, -0.5, 1.0)
    for k, v in sm_anom.items():
        assert abs(v) < 1e-15, f"SM anomaly {k} nonzero: {v}"

    # Verify exact Module 41 cubic factorization:
    # After imposing SU3^2 U1 = 0 (yd = -2yQ - yu), SU2^2 U1 = 0 (yL = -3yQ), grav^2 U1 = 0 (ye = 6yQ):
    #   U1^3 == -18 yQ (yu + 4 yQ) (yu - 2 yQ)
    cubic_max_err = 0.0
    for yQ_t in (-0.5, 1.0 / 6.0, 0.3, 1.0, 2.5):
        for r_u in np.linspace(-6.0, 4.0, 41):
            yu_t = r_u * yQ_t
            yd_t = -2.0 * yQ_t - yu_t
            yL_t = -3.0 * yQ_t
            ye_t = 6.0 * yQ_t
            a_t = sm_anomalies(yQ_t, yu_t, yd_t, yL_t, ye_t)
            assert abs(a_t["SU3_sq_U1"]) < 1e-13 and abs(a_t["SU2_sq_U1"]) < 1e-13 and abs(a_t["grav_sq_U1"]) < 1e-13
            factored = -18.0 * yQ_t * (yu_t + 4.0 * yQ_t) * (yu_t - 2.0 * yQ_t)
            cubic_max_err = max(cubic_max_err, abs(a_t["U1_cubed"] - factored))
    assert cubic_max_err < 1e-11

    # 2D sweep of (yu/yQ, ye/yQ) with SU3^2 U1 = 0 & SU2^2 U1 = 0 enforced (yQ = 1/6)
    # Exact 0.05 grid spacing places (-4.0, 6.0) and (+2.0, 6.0) on exact grid nodes!
    ru_grid = np.linspace(-6.0, 4.0, 201)
    re_grid = np.linspace(-2.0, 10.0, 241)
    RU, RE = np.meshgrid(ru_grid, re_grid)
    yQ0 = 1.0 / 6.0
    YU = RU * yQ0
    YD = (-2.0 - RU) * yQ0
    YL = -3.0 * yQ0
    YE = RE * yQ0
    A_grav_2d = 6.0 * yQ0 + 3.0 * YU + 3.0 * YD + 2.0 * YL + YE  # == (RE - 6) * yQ0
    A_cub_2d = 6.0 * (yQ0 ** 3) + 3.0 * (YU ** 3) + 3.0 * (YD ** 3) + 2.0 * (YL ** 3) + (YE ** 3)
    # Combined dimensionless residual (normalized by yQ0 and yQ0^3)
    anom_res_2d = np.sqrt((A_grav_2d / yQ0) ** 2 + (A_cub_2d / (yQ0 ** 3)) ** 2)
    # Verify exact zeros ONLY at (-4, 6) and (+2, 6) on the grid!
    zero_locs = np.argwhere(anom_res_2d < 1e-10)
    zero_coords = sorted([(round(float(ru_grid[c]), 6), round(float(re_grid[r]), 6)) for r, c in zero_locs])
    assert zero_coords == [(-4.0, 6.0), (2.0, 6.0)], f"Unexpected anomaly zeros: {zero_coords}"

    # -----------------------------------------------------------------------
    # 4C. 3-Valley Jarlskog CP Violation Audit
    # -----------------------------------------------------------------------
    rng_cp = np.random.default_rng(20260419)

    # Gate 1: Exact 0 CP violation for N_gen = 2 across 5,000 random U(2) matrices
    max_J2 = 0.0
    for _ in range(5000):
        Z = rng_cp.normal(size=(2, 2)) + 1j * rng_cp.normal(size=(2, 2))
        Q, R = np.linalg.qr(Z)
        ph = np.diag(R) / np.abs(np.diag(R))
        U2 = Q * ph[None, :]
        max_J2 = max(max_J2, abs(jarlskog_invariant(U2, 0, 1, 0, 1)))
    assert max_J2 < 1e-15, f"N_gen=2 J_2 nonzero: {max_J2}"

    # Gate 2: Exact maximal J = sqrt(3)/18 on the 3x3 unitary DFT matrix F_3
    omega3 = np.exp(2j * math.pi / 3.0)
    F3 = np.array(
        [
            [1.0, 1.0, 1.0],
            [1.0, omega3, omega3 ** 2],
            [1.0, omega3 ** 2, omega3],
        ],
        dtype=np.complex128,
    ) / math.sqrt(3.0)
    assert float(np.linalg.norm(F3.conj().T @ F3 - np.eye(3))) < 1e-15
    J_dft_exact = math.sqrt(3.0) / 18.0
    J_dft = jarlskog_invariant(F3, 0, 1, 0, 1)
    dft_err = abs(abs(J_dft) - J_dft_exact)
    assert dft_err < 1e-15

    # Verify all 9 Jarlskog plaquettes of F3 have identical magnitude |J| = sqrt(3)/18
    plaquette_err = 0.0
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            for k in range(3):
                for l in range(3):
                    if k == l:
                        continue
                    plaquette_err = max(plaquette_err, abs(abs(jarlskog_invariant(F3, i, j, k, l)) - J_dft_exact))
    assert plaquette_err < 1e-15

    # Gate 3: Exact rephasing invariance of J_3 across 1,000 random diagonal phase pairs
    # Test on a generic Haar-random U(3) matrix
    Z3 = rng_cp.normal(size=(3, 3)) + 1j * rng_cp.normal(size=(3, 3))
    Q3, R3 = np.linalg.qr(Z3)
    U3_ref = Q3 * (np.diag(R3) / np.abs(np.diag(R3)))[None, :]
    J_ref = jarlskog_invariant(U3_ref)
    assert abs(J_ref) > 1e-3
    max_rephase_err = 0.0
    for _ in range(1000):
        dl = np.exp(1j * rng_cp.uniform(-math.pi, math.pi, size=3))
        dr = np.exp(1j * rng_cp.uniform(-math.pi, math.pi, size=3))
        U3_p = dl[:, None] * U3_ref * dr[None, :]
        max_rephase_err = max(max_rephase_err, abs(jarlskog_invariant(U3_p) - J_ref))
    assert max_rephase_err < 1e-15, f"J_3 rephasing err: {max_rephase_err}"

    # Gate 4: 3-Valley (X_x, X_y, X_z) C_3-Broken + Complex-Flux Jarlskog Curve J(Phi)
    #   (a) Unbroken C_3 control (equal diagonals & equal hoppings) -> J(Phi) === 0!
    #   (b) Strong C_3-broken flavor mixing -> smooth J(Phi) with J(0)=J(pi)=J(2pi)=0,
    #       exact oddness J(2pi - Phi) = -J(Phi), peak ~0.04+!
    #   (c) Hierarchical physical-scale 3-valley point matching J_PDG = 3.08e-5 and
    #       realistic CKM magnitudes (|V_us|~0.225, |V_cb|~0.041, |V_ub|~0.0037)!
    phi_grid = np.linspace(0.0, 2.0 * math.pi, 241)

    # (a) Unbroken C_3 control (both circulant in the symmetric C_3 gauge -> shared F_3 eigenbasis -> J === 0)
    Mu_c3 = build_3valley_mass_matrix((1.0, 1.0, 1.0), (0.35, 0.35, 0.35), 0.0, symmetric_c3_gauge=True)
    max_J_unbroken_c3 = 0.0
    for ph in (0.0, 0.5, 1.2, 2.1, math.pi):
        Md_c3 = build_3valley_mass_matrix((2.0, 2.0, 2.0), (0.55, 0.55, 0.55), ph, symmetric_c3_gauge=True)
        Vc, _, _ = ckm_from_valley_matrices(Mu_c3, Md_c3)
        max_J_unbroken_c3 = max(max_J_unbroken_c3, abs(jarlskog_invariant(Vc)))
    assert max_J_unbroken_c3 < 1e-15

    # (b) C_3-broken strong-mixing 3-valley curve (diagonal-strained up sector vs strongly valley-coupled
    #     down sector with complex flux Phi -> approaches 96% of the universal DFT bound sqrt(3)/18!)
    Mu_strong = build_3valley_mass_matrix((-1.20, 0.05, 1.15), (0.12, 0.10, 0.08), 0.0)
    J_strong_curve = []
    for ph in phi_grid:
        Md_s = build_3valley_mass_matrix((-0.15, 0.20, -0.05), (0.85, 0.78, 0.90), float(ph))
        Vs, _, _ = ckm_from_valley_matrices(Mu_strong, Md_s)
        J_strong_curve.append(jarlskog_invariant(Vs))
    J_strong_arr = np.array(J_strong_curve)

    # Check exact zeros at Phi = 0, pi, 2*pi and oddness J(2pi - Phi) = -J(Phi)
    idx_pi = 120
    assert abs(J_strong_arr[0]) < 1e-15
    assert abs(J_strong_arr[idx_pi]) < 1e-15
    assert abs(J_strong_arr[-1]) < 1e-15
    oddness_err = float(np.max(np.abs(J_strong_arr + J_strong_arr[::-1])))
    assert oddness_err < 1e-14
    peak_J_strong = float(np.max(np.abs(J_strong_arr)))
    assert peak_J_strong > 0.03 and peak_J_strong < J_dft_exact

    # (c) Hierarchical 3-valley physical-scale demonstration matching J_PDG = 3.08e-5
    #     Use realistic hierarchical diagonal splittings (dimensionless units normalized to 3rd gen = 1):
    #       Up sector:   diag (0.0004, 0.0080, 1.0000), small inter-valley couplings
    #       Down sector: diag (0.0020, 0.0240, 1.0000), hierarchical couplings with Cabibbo/V_cb/V_ub scales
    J_pdg_target = 3.08e-5
    Mu_hier = build_3valley_mass_matrix((0.0002, 0.0075, 1.0000), (0.00055, 0.0110, 0.0012), 0.0)

    def J_hier_of_phi(phi_val: float) -> tuple[float, np.ndarray, np.ndarray, np.ndarray]:
        Md_h = build_3valley_mass_matrix((0.0012, 0.0240, 1.0000), (0.0067, 0.0525, 0.0046), phi_val)
        Vh, eu_h, ed_h = ckm_from_valley_matrices(Mu_hier, Md_h)
        return jarlskog_invariant(Vh), Vh, eu_h, ed_h

    J_hier_curve = [J_hier_of_phi(float(ph))[0] for ph in phi_grid]
    J_hier_arr = np.array(J_hier_curve)
    assert abs(J_hier_arr[0]) < 1e-15 and abs(J_hier_arr[idx_pi]) < 1e-15
    peak_J_hier = float(np.max(np.abs(J_hier_arr)))
    assert peak_J_hier > J_pdg_target

    # Exact deterministic bisection on [0, phi_peak] to locate exact J_PDG = 3.08e-5 crossing!
    i_peak = int(np.argmax(np.abs(J_hier_arr[: idx_pi + 1])))
    lo, hi = 0.0, float(phi_grid[i_peak])
    for _ in range(80):
        mid = 0.5 * (lo + hi)
        if abs(J_hier_of_phi(mid)[0]) < J_pdg_target:
            lo = mid
        else:
            hi = mid
    phi_pdg = 0.5 * (lo + hi)
    J_pdg_val, V_pdg, eu_pdg, ed_pdg = J_hier_of_phi(phi_pdg)
    assert abs(abs(J_pdg_val) - J_pdg_target) < 1e-11
    V_pdg_abs = np.abs(V_pdg)

    print(
        f"  [4A SU(4)->SU(3)xU(1)] B-L={np.round(bl_charges, 4).tolist()}, det(A2)={det_A2:.1f}, "
        f"15 -> 8_0+1_0 ({n_zero}) + 3_{{+4/3}} ({n_lq_pos}) + 3bar_{{-4/3}} ({n_lq_neg})"
    )
    print(
        f"  [4B SM Anomaly Uniqueness] max|SM anom|={max(abs(v) for v in sm_anom.values()):.2e}, "
        f"cubic factor err={cubic_max_err:.2e}, isolated zeros={zero_coords}"
    )
    print(
        f"  [4C 3-Valley Jarlskog CP] N=2 max|J2|={max_J2:.2e} (5k U2), rephase={max_rephase_err:.2e} (1k), "
        f"DFT J={abs(J_dft):.10f} (err={dft_err:.2e}), unbroken-C3={max_J_unbroken_c3:.2e}, "
        f"strong peak |J|={peak_J_strong:.5f}, hier Phi*={phi_pdg:.4f} rad -> |J|={abs(J_pdg_val):.6e} "
        f"(|Vus|={V_pdg_abs[0,1]:.4f}, |Vcb|={V_pdg_abs[1,2]:.4f}, |Vub|={V_pdg_abs[0,2]:.4f})"
    )

    return {
        "su4_tetrahedral_branching": {
            "B_minus_L_charges_4bonds": [float(x) for x in bl_charges],
            "A2_cartan_matrix": A2_cartan.tolist(),
            "A2_cartan_det": det_A2,
            "adjoint_15_counts": {
                "zero_charge_8_plus_1": n_zero,
                "leptoquark_plus_4_over_3": n_lq_pos,
                "antileptoquark_minus_4_over_3": n_lq_neg,
            },
            "leptoquark_roots": leptoquark_roots,
        },
        "sm_chiral_anomalies": {
            "sm_values_1gen": sm_anom,
            "module41_cubic_factorization_max_err": cubic_max_err,
            "isolated_rational_zeros_yu_ye_over_yQ": zero_coords,
            "sweep_ru": ru_grid[::2].tolist(),
            "sweep_re": re_grid[::2].tolist(),
            "sweep_log10_residual": np.log10(anom_res_2d[::2, ::2] + 1e-14).tolist(),
        },
        "jarlskog_3valley_cp": {
            "N2_random_5000_max_abs_J2": max_J2,
            "N3_rephasing_1000_max_err": max_rephase_err,
            "DFT_F3_J_exact_sqrt3_over_18": J_dft_exact,
            "DFT_F3_J_numeric": abs(J_dft),
            "DFT_F3_err": dft_err,
            "DFT_all_9_plaquettes_max_err": plaquette_err,
            "unbroken_C3_max_abs_J": max_J_unbroken_c3,
            "phi_grid": phi_grid.tolist(),
            "J_strong_C3_broken": J_strong_curve,
            "J_strong_peak_abs": peak_J_strong,
            "J_strong_oddness_err": oddness_err,
            "J_hierarchical_curve": J_hier_curve,
            "J_hierarchical_peak_abs": peak_J_hier,
            "pdg_scale_demonstration": {
                "target_J_PDG": J_pdg_target,
                "phi_star_rad": phi_pdg,
                "J_achieved": abs(J_pdg_val),
                "V_CKM_abs_matrix": V_pdg_abs.tolist(),
                "up_mass_eigenvalues_norm": [float(x) for x in eu_pdg],
                "down_mass_eigenvalues_norm": [float(x) for x in ed_pdg],
                "epistemic_note": (
                    "Demonstrates geometric capacity of 3-valley C_3-breaking + complex flux to "
                    "accommodate J_PDG = 3.08e-5 and realistic CKM hierarchy; deriving exact PDG "
                    "Yukawa hierarchies and CKM angles from first-principles lattice constants remains open."
                ),
            },
        },
    }


# ---------------------------------------------------------------------------
# 6-Panel Publication-Grade Dark-Theme Figure (Fig. 34)
# ---------------------------------------------------------------------------

def plot_fig34(e1: dict, e2: dict, e3: dict, e4: dict) -> Path:
    fig = plt.figure(figsize=(19.2, 11.6), dpi=175)
    fig.patch.set_facecolor("#0d1117")
    gs = GridSpec(
        2, 3, figure=fig,
        left=0.055, right=0.978, top=0.905, bottom=0.072,
        wspace=0.255, hspace=0.325,
    )
    axes = [fig.add_subplot(gs[r, c]) for r in range(2) for c in range(3)]

    for ax in axes:
        ax.set_facecolor("#161b22")
        ax.tick_params(colors="#e6edf3", labelsize=8.6)
        for sp in ax.spines.values():
            sp.set_color("#30363d")
        ax.grid(True, color="#30363d", alpha=0.45, lw=0.7)

    # =========================================================================
    # Panel A: Exp 1 — Center-Symmetry Obstruction (LT-116), Bessel b_m(K) & 2O
    # =========================================================================
    ax = axes[0]
    bw = e1["bessel_difference_weights"]
    K_d = np.array(bw["K_dense"])
    K_g = np.array(bw["K_grid"])
    colors_m = ["#58a6ff", "#3fb950", "#ffa657", "#d2a8ff"]
    labels_m = [
        r"$m=0\ (j=0)$: $b_0(K)=I_1(2K)/K$",
        r"$m=1\ (j=\frac{1}{2})$: $b_1(K)=2I_2(2K)/K$",
        r"$m=2\ (j=1)$: $b_2(K)=3I_3(2K)/K$",
        r"$m=3\ (j=\frac{3}{2})$: $b_3(K)=4I_4(2K)/K$",
    ]
    for m_idx in range(4):
        ax.semilogy(K_d, bw["b_dense"][str(m_idx)], color=colors_m[m_idx], lw=2.0, label=labels_m[m_idx])
        q_pts = [row["b_m"][str(m_idx)]["quad"] for row in bw["scan"]]
        ax.semilogy(K_g, q_pts, "o", mfc="none", mec=colors_m[m_idx], mew=1.35, ms=5.0)

    # Adjoint center-even j=1/2 floor (clamped to 1e-16 for log display)
    adj_floor = np.maximum(np.array(e1["center_even_obstruction"]["adjoint_boltzmann_half_int_vs_K"]), 1e-16)
    ax.semilogy(
        K_g, adj_floor, "x--", color="#ff7b72", lw=1.4, ms=5.5,
        label=r"Center-even $e^{K\cos\theta}$ ($j=\frac{1}{2}$): $<10^{-15}$",
    )
    ax.axhline(1e-15, color="#ff7b72", ls=":", lw=1.0, alpha=0.65)

    # Inset: 2O Burnside 24 bosonic (O) + 24 fermionic (2O) = 48 (placed well above red 1e-16 floor)
    ins_a = ax.inset_axes([0.555, 0.195, 0.42, 0.275])
    ins_a.set_facecolor("#0d1117")
    for sp in ins_a.spines.values():
        sp.set_color("#30363d")
    irreps = e1["binary_octahedral_2O"]["irreps"]
    ir_names = [r["name"] for r in irreps]
    ir_d2 = [r["dim"] ** 2 for r in irreps]
    ir_cols = ["#58a6ff" if r["sector"] == "bosonic" else "#3fb950" for r in irreps]
    ins_a.bar(np.arange(8), ir_d2, color=ir_cols, alpha=0.88, width=0.68, edgecolor="#0d1117", lw=0.6)
    ins_a.set_xticks(np.arange(8))
    ins_a.set_xticklabels(ir_names, fontsize=5.1, color="#e6edf3", rotation=28, ha="right")
    ins_a.set_yticks([0, 4, 9, 16])
    ins_a.set_ylim(0, 19.5)
    ins_a.tick_params(colors="#e6edf3", labelsize=5.5, pad=1.0)
    ins_a.set_ylabel(r"$d_\alpha^2$", color="#e6edf3", fontsize=5.8, labelpad=1.0)
    ins_a.set_title(r"$2O$ Burnside: $24_O + 24_{\mathrm{spin}} = 48$", color="#79c0ff", fontsize=6.1, fontweight="bold", pad=1.8)
    ins_a.grid(True, axis="y", color="#30363d", alpha=0.35, lw=0.5)

    o2r = e1["binary_octahedral_2O"]
    box_a = (
        f"LT-116 & 2O Audit:\n"
        f" Even->1/2 Haar: {e1['center_even_obstruction']['max_haar_half_integer_leakage']:.1e}\n"
        f" Q8/2T/2O leak : {max(e1['center_even_obstruction']['max_subgroup_half_integer_leakage'].values()):.1e}\n"
        f" Bessel Z-err  : {bw['max_scaled_err_quad_vs_closed']:.1e}\n"
        f" Casimir(j=1/2): 3/8 (exact)\n"
        f" 2O 3-des ortho: {o2r['su2_3design_ortho_err_j_le_3_2']:.1e}"
    )
    ax.text(
        0.025, 0.45, box_a, transform=ax.transAxes, ha="left", va="top",
        fontsize=6.1, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.set_xlim(0.0, 5.15)
    ax.set_ylim(1e-17, 1.5e7)
    ax.set_xlabel(r"Fundamental Coupling $K$ ($e^{2K\cos(\theta/2)}$ vs Center-Even $e^{K\cos\theta}$)", color="#e6edf3", fontsize=8.8)
    ax.set_ylabel(r"SU(2) Spin Character Projection $|b_m(K)|$", color="#e6edf3", fontsize=8.8)
    ax.set_title(r"A. Center-Symmetry Spin Obstruction (LT-116), $b_m(K)$ & $2O$", color="#f0f6fc", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=6.0, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    # =========================================================================
    # Panel B: Exp 2 — 3D Diamond Semi-Dirac X-Valleys, +/-E Pairing & Furry
    # =========================================================================
    ax = axes[1]
    sd = e2["semi_dirac_3_X_valleys"]
    qs = np.array(sd["q_slice"])
    ax.plot(qs, sd["f_abs_linear_qx"], color="#58a6ff", lw=2.3, label=r"Linear Cone along $q_x$: $|f(X_x+q_x\hat{x})|\approx 4|q_x|$")
    ax.plot(qs, sd["f_abs_quadratic_qy_eq_qz"], color="#ffa657", lw=2.3, label=r"Quadratic Saddle ($q_y=q_z$): $|f|\approx 4 q_y^2$")
    ax.plot(qs, 4.0 * np.abs(qs), "--", color="#79c0ff", lw=1.2, alpha=0.75, label=r"Exact asymptotes $4|q_x|$, $4 q_y^2$")
    ax.plot(qs, 4.0 * (qs ** 2), "--", color="#ffb86c", lw=1.2, alpha=0.75)

    # Inset: Exact L=6 (1,728 sites) Massive Bipartite +/-E Symmetric DOS (cleanly inside V-cone!)
    ins_b = ax.inset_axes([0.335, 0.505, 0.33, 0.215])
    ins_b.set_facecolor("#0d1117")
    for sp in ins_b.spines.values():
        sp.set_color("#30363d")
    bins_dos = np.linspace(-4.2, 4.2, 46)
    ins_b.hist(e2["L6_dos_eigs"]["m=0.0"], bins=bins_dos, density=True, color="#58a6ff", alpha=0.45, label="m=0")
    ins_b.hist(e2["L6_dos_eigs"]["m=1.0"], bins=bins_dos, density=True, color="#3fb950", alpha=0.50, label="m=1")
    ins_b.axvline(0.0, color="#8b949e", ls=":", lw=0.8)
    ins_b.set_xlim(-4.3, 4.3)
    ins_b.set_yticks([])
    ins_b.tick_params(colors="#e6edf3", labelsize=5.4, pad=1.0)
    ins_b.set_xlabel(r"Energy $E$ ($L=6$, 1728s)", color="#e6edf3", fontsize=5.6, labelpad=0.8)
    ins_b.set_title(r"Exact Massive $\pm E$ Pairing", color="#3fb950", fontsize=6.0, fontweight="bold", pad=1.8)
    ins_b.legend(fontsize=5.0, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper right", handlelength=1.0)

    c4 = e2["real_space_clusters"]["L=4"]["spectra"]
    c6 = e2["real_space_clusters"]["L=6"]["spectra"]
    p4_max = max(r["max_plus_minus_E_pairing_err"] for r in c4.values())
    p6_max = max(r["max_plus_minus_E_pairing_err"] for r in c6.values())
    fr = e2["furry_c_parity_L4"]
    nn = e2["nielsen_ninomiya_3plus1D"]
    box_b = (
        f"3D Diamond Audits (LT-176C / LT-71 / LT-100):\n"
        f" L=4(512s)/L=6(1728s) ±E : {p4_max:.1e} / {p6_max:.1e}\n"
        f" Furry odd-J / 3-photon  : {fr['max_odd_current_correlator']:.1e} / {fr['max_symmetrized_3photon_loop']:.1e}\n"
        f" Semi-Dirac / C3 err     : {sd['analytic_match_max_err']:.1e} / {sd['C3_cyclic_symmetry_max_err']:.1e}\n"
        f" 3+1D Doubling (FCC T³)  : {nn['n_right_handed']}(+1) + {nn['n_left_handed']}(-1) = {nn['net_chirality']}"
    )
    ax.text(
        0.025, 0.028, box_b, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=6.0, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.26", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.set_xlim(-0.78, 0.78)
    ax.set_ylim(-1.20, 4.25)
    ax.set_yticks([0.0, 1.0, 2.0, 3.0, 4.0])
    ax.set_xlabel(r"Valley Momentum Offset $q$ around $X_x = (\pi/2, 0, 0)$", color="#e6edf3", fontsize=8.8)
    ax.set_ylabel(r"3D Diamond Dispersion $|f(X_x + \mathbf{q})|$", color="#e6edf3", fontsize=8.8)
    ax.set_title(r"B. 3D Diamond Semi-Dirac $X$-Valleys, $\pm E$ & Furry $C$-Parity", color="#f0f6fc", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=6.2, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    # =========================================================================
    # Panel C: Exp 3A/3B — 4+1D Kaplan/Shamir m_res(N_s) & Jackiw-Rebbi Profile
    # =========================================================================
    ax = axes[2]
    ms = e3["m_res_scaling"]
    ns_v = np.array(ms["N_s_list"], dtype=np.float64)

    ax.semilogy(
        ns_v, ms["m_res_shamir_open"], "o-", color="#58a6ff", lw=2.2, ms=6.2,
        label=rf"Shamir open ($M_0=0.45$): $\alpha={ms['shamir_alpha_fit']:.3f}$, $R^2={ms['shamir_R2']:.5f}$",
    )
    ax.semilogy(
        ns_v, ms["m_res_kaplan_periodic"], "s-", color="#3fb950", lw=2.2, ms=5.8,
        label=rf"Kaplan periodic kink: $\alpha={ms['kaplan_alpha_fit']:.3f}$, $R^2={ms['kaplan_R2']:.5f}$",
    )
    ax.axhline(1e-9, color="#ff7b72", ls=":", lw=1.2, alpha=0.85, label=r"Gate $m_{\mathrm{res}}(40) < 10^{-9}$")

    # Inset: Spatial density |psi_R(s)|^2 vs |psi_L(s)|^2 & Analytical Jackiw-Rebbi sech^{2p}
    # Positioned strictly in the lower-left empty triangle below the diagonal decay curves!
    ins_c = ax.inset_axes([0.07, 0.085, 0.43, 0.295])
    ins_c.set_facecolor("#0d1117")
    for sp in ins_c.spines.values():
        sp.set_color("#58a6ff")
    jr = e3["jackiw_rebbi_comparison"]
    s_jr = np.array(jr["s"])
    ins_c.plot(s_jr, jr["dens_R_lattice"], color="#58a6ff", lw=1.8, label=r"$|\psi_R|^2$")
    ins_c.plot(s_jr, jr["dens_R_jackiw_rebbi_analytic"], "--", color="#ffa657", lw=1.35, label=r"$\mathrm{sech}^{2p}$")
    ins_c.plot(s_jr, jr["dens_L_lattice"], color="#ff7b72", lw=1.6, label=r"$|\psi_L|^2$")
    ins_c.set_xlim(0, 39)
    ins_c.set_ylim(-0.02, 0.40)
    ins_c.set_xticks([0, 10, 20, 30, 39])
    ins_c.set_yticks([0.0, 0.15, 0.30])
    ins_c.tick_params(colors="#e6edf3", labelsize=5.4, pad=1.0)
    ins_c.set_xlabel("5th-dim slice $s$ ($N_s=40$)", color="#e6edf3", fontsize=5.7, labelpad=0.8)
    ins_c.set_title(rf"Chiral Separation (JR fid={jr['sech_profile_fidelity']:.5f})", color="#79c0ff", fontsize=5.9, fontweight="bold", pad=1.8)
    ins_c.legend(fontsize=5.0, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper center", ncol=3, columnspacing=0.45, handlelength=1.0)
    ins_c.grid(True, color="#30363d", alpha=0.35, lw=0.5)

    dv = e3["doubler_and_3valley_selection"]
    box_c = (
        f"4+1D Domain-Wall Selection:\n"
        f" m_res(40) Shamir : {ms['m_res_shamir_open'][-1]:.2e}\n"
        f" m_res(40) Kaplan : {ms['m_res_kaplan_periodic'][-1]:.2e}\n"
        f" M0=0.45 modes    : {dv['n_bound_single_mode']} (Γ only)\n"
        f" X-kink modes     : {dv['n_bound_three_X_valleys']} (3 X-valleys!)"
    )
    ax.text(
        0.575, 0.69, box_c, transform=ax.transAxes, ha="left", va="top",
        fontsize=6.1, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.set_xlim(6.5, 41.5)
    ax.set_ylim(2e-14, 15.0)
    ax.set_xticks(ms["N_s_list"])
    ax.set_xlabel(r"5th-Dimension Extent $N_s$ (4+1D Diamond Domain-Wall Stack)", color="#e6edf3", fontsize=8.8)
    ax.set_ylabel(r"Residual Chiral Mixing Mass $m_{\mathrm{res}}(N_s)$", color="#e6edf3", fontsize=8.8)
    ax.set_title(r"C. 4+1D Kaplan Domain Wall: $m_{\mathrm{res}}(N_s) \propto e^{-\alpha N_s}$", color="#f0f6fc", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=6.1, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper right")

    # =========================================================================
    # Panel D: Exp 3C/3D — Live 4+1D Brane Wavepacket & GW Circle Spectrum
    # =========================================================================
    ax = axes[3]
    lv = e3["live_4plus1D_wavepacket"]
    t_lv = np.array(lv["t"])

    ax.plot(t_lv, lv["P_wall_brane"], color="#58a6ff", lw=2.4, label=r"Right-handed Brane Packet $P_{\mathrm{wall}}(t)$ ($>0.998$)")
    ax.plot(t_lv, lv["gamma5_brane"], "--", color="#3fb950", lw=2.0, label=r"Brane Chiral Purity $\langle \gamma_5 \rangle(t)$ ($+1.000$)")
    ax.plot(t_lv, lv["P_wall_bulk"], color="#ff7b72", lw=2.1, label=r"Left-handed Bulk Control $P_{\mathrm{wall}}(t)$ (escapes 5D!)")
    ax.axhline(0.995, color="#79c0ff", ls=":", lw=1.0, alpha=0.7)

    # Inset: Exact Ginsparg-Wilson Circle Spectrum |a*lambda - 1| = 1 (legend inside empty circle center!)
    ins_d = ax.inset_axes([0.555, 0.405, 0.415, 0.365])
    ins_d.set_facecolor("#0d1117")
    for sp in ins_d.spines.values():
        sp.set_color("#3fb950")
    th_c = np.linspace(0.0, 2.0 * math.pi, 180)
    ins_d.plot(1.0 + np.cos(th_c), np.sin(th_c), color="#30363d", lw=1.1, ls="--")
    gw3d = e3["ginsparg_wilson_overlap"]["3D_diamond_L3_realspace_216"]
    ins_d.scatter(gw3d["eig_real"], gw3d["eig_imag"], s=9, color="#58a6ff", alpha=0.85, label="3D Diam (Q=0)")
    ins_d.scatter([0.0], [0.0], s=42, color="#ffa657", marker="*", zorder=6, label="Q=+1 zero mode")
    ins_d.set_aspect("equal", adjustable="box")
    ins_d.set_xlim(-0.25, 2.25)
    ins_d.set_ylim(-1.22, 1.22)
    ins_d.set_xticks([0.0, 1.0, 2.0])
    ins_d.set_yticks([-1.0, 0.0, 1.0])
    ins_d.tick_params(colors="#e6edf3", labelsize=5.4, pad=1.0)
    ins_d.set_xlabel(r"$\mathrm{Re}(a\lambda)$", color="#e6edf3", fontsize=5.7, labelpad=0.6)
    ins_d.set_ylabel(r"$\mathrm{Im}(a\lambda)$", color="#e6edf3", fontsize=5.7, labelpad=0.6)
    ins_d.set_title(r"GW Circle $|a\lambda - 1| = 1$", color="#3fb950", fontsize=6.1, fontweight="bold", pad=1.8)
    ins_d.legend(fontsize=5.0, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="center", handletextpad=0.25)
    ins_d.grid(True, color="#30363d", alpha=0.3, lw=0.5)

    box_d = (
        f"Live 4+1D (10³×24, 96k DOF, γ=0):\n"
        f" |ΔE/E₀|={lv['max_rel_dE_brane']:.1e}, |Δ‖ψ‖²|={lv['max_dNorm_brane']:.1e}\n"
        f" min P_wall={lv['min_P_wall_brane']:.4f}, ⟨γ₅⟩={lv['min_gamma5_brane']:+.4f}\n"
        f"GW Overlap (3D L=3 Diam, 216²):\n"
        f" GW err={gw3d['gw_relation_fro_err']:.1e}, Lüscher={gw3d['luscher_gamma5D_plus_Dgamma5hat_err']:.1e}\n"
        f" Index Q=(0,+1,-2) -> (0,-1,+2)"
    )
    ax.text(
        0.025, 0.028, box_d, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=6.0, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    ax.set_xlim(0.0, 20.2)
    ax.set_ylim(-0.36, 1.40)
    ax.set_yticks([0.0, 0.25, 0.5, 0.75, 1.0])
    ax.set_xlabel(r"Live Real-Time Evolution $t$ (4+1D Unitary Flow, $\gamma = 0$)", color="#e6edf3", fontsize=8.8)
    ax.set_ylabel(r"Brane Localization $P_{\mathrm{wall}}(t)$ & Chirality $\langle\gamma_5\rangle$", color="#e6edf3", fontsize=8.8)
    ax.set_title(r"D. Live 4+1D Brane-Trapped Wavepacket & Exact GW Overlap", color="#f0f6fc", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=6.1, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    # =========================================================================
    # Panel E: Exp 4A — Tetrahedral SU(4)->SU(3)xU(1) & SM Anomaly Uniqueness
    # =========================================================================
    ax = axes[4]
    an = e4["sm_chiral_anomalies"]
    ru_s = np.array(an["sweep_ru"])
    re_s = np.array(an["sweep_re"])
    Z_res = np.array(an["sweep_log10_residual"])

    im = ax.contourf(ru_s, re_s, Z_res, levels=np.linspace(-3.0, 3.0, 25), cmap="magma", extend="both")
    ax.contour(ru_s, re_s, Z_res, levels=[-1.5, -0.5, 0.5, 1.5], colors="#e6edf3", linewidths=0.55, alpha=0.45)
    cbar = fig.colorbar(im, ax=ax, pad=0.015, fraction=0.045)
    cbar.set_label(r"$\log_{10}(\|\mathrm{Anomaly}\|)$", color="#e6edf3", fontsize=7.6)
    cbar.ax.tick_params(colors="#e6edf3", labelsize=7.2)

    # Highlight exact analytic zero loci: grav^2 U1 = 0 (y_e/y_Q = 6) and U1^3 cubic roots (y_u/y_Q = -4, +2)
    ax.axhline(6.0, color="#79c0ff", ls="--", lw=1.4, label=r"$[\mathrm{grav}]^2 U(1)_Y = 0$: $y_e = 6 y_Q$")
    ax.axvline(-4.0, color="#3fb950", ls=":", lw=1.4, label=r"$U(1)_Y^3 = 0$ roots: $y_u = -4 y_Q, +2 y_Q$")
    ax.axvline(2.0, color="#3fb950", ls=":", lw=1.4)

    ax.plot(-4.0, 6.0, "*", color="#3fb950", ms=12.5, mec="#0d1117", mew=0.8, zorder=7)
    ax.plot(2.0, 6.0, "o", color="#ffa657", ms=8.0, mec="#0d1117", mew=0.8, zorder=7)
    ax.annotate(
        r"SM Unique $(-4, +6)$" + "\n" + r"($u^c=-2/3, d^c=+1/3$)",
        xy=(-4.0, 6.0), xytext=(-5.6, 8.0),
        color="#3fb950", fontsize=6.9, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#3fb950", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.20", facecolor="#0d1117", edgecolor="#3fb950", alpha=0.90),
    )
    ax.annotate(
        r"$u^c \leftrightarrow d^c$ swap" + "\n" + r"$(+2, +6)$",
        xy=(2.0, 6.0), xytext=(0.45, 8.0),
        color="#ffa657", fontsize=6.7, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#ffa657", lw=1.2),
        bbox=dict(boxstyle="round,pad=0.20", facecolor="#0d1117", edgecolor="#ffa657", alpha=0.90),
    )

    box_e = (
        f"[111] Tetrahedral SU(4)->SU(3)xU(1):\n"
        f" B-L = [-1, +1/3, +1/3, +1/3] (Tr=0)\n"
        f" A2 det=3 | 15->8_0+1_0+3(+4/3)+3bar(-4/3)\n"
        f"1-Gen SM Anomalies: all 4 == 0.00\n"
        f" -18 y_Q(y_u+4y_Q)(y_u-2y_Q) err={an['module41_cubic_factorization_max_err']:.1e}"
    )
    ax.text(
        0.025, 0.028, box_e, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=5.9, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.set_xlim(-6.0, 4.0)
    ax.set_ylim(-2.0, 10.0)
    ax.set_xlabel(r"Hypercharge Ratio $y_u / y_Q$ (with $[SU(3)]^2 U(1) = [SU(2)]^2 U(1) = 0$)", color="#e6edf3", fontsize=8.6)
    ax.set_ylabel(r"Lepton Hypercharge Ratio $y_e / y_Q$", color="#e6edf3", fontsize=8.8)
    ax.set_title(r"E. Tetrahedral $SU(4)\to SU(3)\times U(1)$ & SM Anomaly Uniqueness", color="#f0f6fc", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=6.0, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="lower right", bbox_to_anchor=(1.0, 0.25))

    # =========================================================================
    # Panel F: Exp 4B — 3-Valley C_3-Broken Jarlskog CP Violation J(Phi)
    # =========================================================================
    ax = axes[5]
    jcp = e4["jarlskog_3valley_cp"]
    phi_pi = np.array(jcp["phi_grid"]) / math.pi
    J_str = np.array(jcp["J_strong_C3_broken"])
    J_max_dft = jcp["DFT_F3_J_exact_sqrt3_over_18"]

    ax.axhline(0.0, color="#8b949e", lw=0.9)
    ax.axhline(+J_max_dft, color="#d2a8ff", ls="--", lw=1.4, label=rf"Exact $3\times 3$ DFT Bound $\pm\sqrt{{3}}/18 = \pm{J_max_dft:.4f}$")
    ax.axhline(-J_max_dft, color="#d2a8ff", ls="--", lw=1.4)
    ax.plot(phi_pi, np.zeros_like(phi_pi), ":", color="#ffa657", lw=1.8, label=r"Unbroken $C_3$ or $N_{\mathrm{gen}}=2$: $J \equiv 0$")
    ax.plot(phi_pi, J_str, color="#58a6ff", lw=2.3, label=r"3-Valley ($X_x,X_y,X_z$) $C_3$-Broken $J(\Phi)$")
    ax.fill_between(phi_pi, 0.0, J_str, color="#58a6ff", alpha=0.14)

    # Mark exact CP-conserving nodes Phi = 0, pi, 2pi
    ax.scatter([0.0, 1.0, 2.0], [0.0, 0.0, 0.0], color="#ff7b72", s=34, zorder=6)

    # Inset: Hierarchical 3-valley |J(Phi)| crossing J_PDG = 3.08e-5
    # Placed strictly inside the open upper-right quadrant (Phi > pi, J > 0) with right-side y-ticks!
    ins_f = ax.inset_axes([0.555, 0.565, 0.365, 0.285])
    ins_f.set_facecolor("#0d1117")
    for sp in ins_f.spines.values():
        sp.set_color("#3fb950")
    pdg = jcp["pdg_scale_demonstration"]
    J_h_abs = np.maximum(np.array(np.abs(jcp["J_hierarchical_curve"])), 1e-10)
    ins_f.semilogy(phi_pi[:121], J_h_abs[:121], color="#3fb950", lw=1.8, label=r"Hier. $|J(\Phi)|$")
    ins_f.axhline(pdg["target_J_PDG"], color="#ffa657", ls="--", lw=1.2, label=r"$J_{\mathrm{PDG}}=3.08\times 10^{-5}$")
    ins_f.plot(pdg["phi_star_rad"] / math.pi, pdg["J_achieved"], "*", color="#ffa657", ms=8.0, zorder=6)
    ins_f.yaxis.tick_right()
    ins_f.set_xlim(0.0, 1.0)
    ins_f.set_ylim(1e-7, 4e-4)
    ins_f.set_xticks([0.0, 0.5, 1.0])
    ins_f.set_xticklabels(["0", r"$\pi/2$", r"$\pi$"], fontsize=5.5, color="#e6edf3")
    ins_f.tick_params(colors="#e6edf3", labelsize=5.2, pad=1.0)
    ins_f.set_xlabel(r"3-Valley Flux $\Phi$", color="#e6edf3", fontsize=5.6, labelpad=0.6)
    ins_f.set_title("Physical-Scale Capacity", color="#3fb950", fontsize=5.9, fontweight="bold", pad=1.8)
    ins_f.legend(fontsize=4.9, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="lower center", handlelength=1.1)
    ins_f.grid(True, color="#30363d", alpha=0.35, lw=0.5)

    V_abs = pdg["V_CKM_abs_matrix"]
    box_f = (
        f"Jarlskog CP & Epistemic Boundary:\n"
        f" N=2 (5k U₂): max|J₂| = {jcp['N2_random_5000_max_abs_J2']:.1e}\n"
        f" Rephasing (1k): ΔJ₃  = {jcp['N3_rephasing_1000_max_err']:.1e}\n"
        f" DFT F₃ |J|  : {jcp['DFT_F3_J_numeric']:.6f} (√3/18)\n"
        f" Hier. match : J={pdg['J_achieved']:.2e} (|Vus|={V_abs[0][1]:.3f})\n"
        f" Open: 1st-principles Yukawa/CKM masses"
    )
    ax.text(
        0.025, 0.025, box_f, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=5.9, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.24", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    ax.set_xlim(-0.04, 2.04)
    ax.set_ylim(-0.175, 0.175)
    ax.set_xticks([0.0, 0.5, 1.0, 1.5, 2.0])
    ax.set_xticklabels(["0", r"$\pi/2$", r"$\pi$", r"$3\pi/2$", r"$2\pi$"])
    ax.set_xlabel(r"3-Valley Triangle Gauge Flux $\Phi = \arg(M_{12} M_{23} M_{31})$", color="#e6edf3", fontsize=8.8)
    ax.set_ylabel(r"Jarlskog CP Invariant $J(\Phi)$", color="#e6edf3", fontsize=8.8)
    ax.set_title(r"F. 3-Valley $C_3$-Broken Jarlskog CP Violation & DFT Bound", color="#f0f6fc", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=6.0, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    fig.suptitle(
        "EXP-LP-027B: 3D Diamond Center-Symmetry (LT-116), 4+1D Kaplan Domain-Wall Chiral Fermions, Ginsparg–Wilson & 3-Valley Jarlskog CP Audit (Module 41)",
        color="#ffffff", fontsize=12.1, fontweight="bold", y=0.968,
    )

    fig_name = "fig34_exp_lp027b_kaplan_domain_wall_chiral_3valleys.png"
    fig_path = FIGURES_DIR / fig_name
    fig.savefig(fig_path, dpi=175, facecolor=fig.get_facecolor())
    plt.close(fig)
    shutil.copy2(fig_path, RESULTS_DIR / fig_name)
    print(f"\nSaved figure -> figures/{fig_name} (and copied to results/kz_pilot_2026-12-01/{fig_name})")
    return fig_path


def main() -> None:
    t0 = time.time()
    print("=" * 88)
    print("EXP-LP-027B: 3D Diamond Center-Symmetry, 4+1D Kaplan Domain-Wall Chiral Fermions,")
    print("             Ginsparg-Wilson Chirality & 3-Valley Jarlskog CP Audit (Lean 4 Module 41)")
    print("=" * 88)

    e1 = run_exp1_center_symmetry_bessel_2o()
    e2 = run_exp2_diamond_bipartite_furry_valleys()
    e3 = run_exp3_kaplan_gw_and_live_wavepacket()
    e4 = run_exp4_su4_branching_anomalies_jarlskog()
    fig_path = plot_fig34(e1, e2, e3, e4)

    # Verify byte-for-byte figure copy parity
    res_fig_path = RESULTS_DIR / fig_path.name
    md5_fig = hashlib.md5(fig_path.read_bytes()).hexdigest()
    md5_res = hashlib.md5(res_fig_path.read_bytes()).hexdigest()
    assert md5_fig == md5_res, f"Figure MD5 mismatch: {md5_fig} vs {md5_res}"

    elapsed = float(time.time() - t0)
    payload = {
        "experiment": "EXP-LP-027B",
        "lean_companion": "Module 41 (Gap 3: Center-Symmetry LT-116, Kaplan Domain-Wall Chiral Fermions, Ginsparg-Wilson, SU(4)->SU(3)xU(1), 3-Valley Jarlskog CP)",
        "philosophy": "No AI, No Neural Networks, All Physics/Math/Geometry. Pure NumPy/SciPy/Matplotlib.",
        "elapsed_sec": elapsed,
        "figure_md5": md5_fig,
        "figure_relative_paths": [
            f"figures/{fig_path.name}",
            f"results/kz_pilot_2026-12-01/{fig_path.name}",
        ],
        "epistemic_boundaries": {
            "doubling_requires_4plus1D_or_GW": (
                "Pure 3+1D periodic diamond lattices have exact net chirality 0 (4 right + 4 left cones on FCC T^3); "
                "a 4+1D Kaplan/Shamir domain wall (or exact Ginsparg-Wilson overlap operator) is required to isolate "
                "a single chiral zero mode (or 3 chiral X-valley zero modes)."
            ),
            "flavor_hierarchy_open": (
                "The 3 C_3-symmetric X-valleys naturally supply N_gen = 3 and continuous nonzero Jarlskog CP violation "
                "when C_3 is broken with complex triangle flux (and can match J_PDG = 3.08e-5), while deriving exact PDG "
                "fermion mass hierarchies and CKM angles from first-principles lattice constants remains open."
            ),
        },
        "exp1_center_symmetry_bessel_2O": e1,
        "exp2_diamond_bipartite_furry_valleys": e2,
        "exp3_kaplan_domain_wall_gw_wavepacket": e3,
        "exp4_su4_branching_anomalies_jarlskog": e4,
    }

    json_path = RESULTS_DIR / "exp_lp027b_kaplan_domain_wall_chiral_3valleys.json"
    with open(json_path, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"Saved JSON   -> results/kz_pilot_2026-12-01/{json_path.name}  (elapsed {elapsed:.2f}s, MD5={md5_fig})")
    print("ALL EXP-LP-027B MACHINE-PRECISION GATES AND AUDITS PASSED!")


if __name__ == "__main__":
    main()

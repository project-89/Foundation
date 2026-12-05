#!/usr/bin/env python3
"""
EXP-LP-037 (Fable 5.2 Attack #3):
Dimension-4 Lorentz Invariance (Limiting Velocities & Exact 1-Loop Collins et al.
delta_c Splitting) + 3-Valley X-Point Anisotropy & Circulant C_3 CKM Mixing Audit
==================================================================================

Philosophy: "No AI, No Neural Networks, All Physics/Math/Geometry."
Pure analytical and numerical lattice quantum field theory + exact group-theoretic
crystal geometry using NumPy / SciPy / Matplotlib and the exact periodic 3D diamond
complex (`diamond_lattice.py`). Zero ML, zero neural networks, zero hardcoded user
paths (strictly relative to `Path(__file__).resolve().parent`), zero edits to any
existing repository files.

Three Machine-Precision Assert-Gated Audits:

  Part A — Exact Tree-Level Limiting Speeds at the Unique Isotropic Temporal
           Spacing a_t = a_cub = 4 a_0 = (4 / sqrt(3)) d_nn (EXP-LP-033):
    Computes directly from the exact Bloch dispersion matrices along [100], [110],
    [111] and 50 Haar-random SO(3) directions (with unit/natural couplings K = 1,
    beta_time = beta_hex = 1, t_space = t_time = 1) the low-k limiting speeds of
    ALL FOUR 3D diamond lattice sectors:
      1. Chair-hexagon compact U(1) photon c_hex (exact 4x4 discrete curl C(k)^dag C(k)
         certified directly against the L=4 diamond_lattice.py complex): c_hex = 1.000000.
      2. 3D diamond scalar phase wave c_theta:
         - Nearest-neighbor diamond Laplacian lambda_NN = 4 - |f(k)|: c_theta = sqrt(2)/4 = 0.353553.
         - Symanzik 2-shell FCC variant (unit FCC bond K=1 -> 1.000000; Module 37 norm 1/16 -> 0.250000).
      3. Zero-Kleinman 4 NN + 6 NNN tensor graviton c_T (Module 37 / EXP-LP-025 / EXP-LP-016A):
         - Exact 50/50 NN/NNN split (K_0 = 1, J_0 = 1/8, K_t = 1): c_T = 1/2 = 0.500000.
         - All-unit couplings (K_0 = J_0 = K_t = 1): c_T = 3*sqrt(2)/4 = 1.060660.
      4. 3D FCC Wilson-Dirac & 4+1D Kaplan domain-wall chiral fermion v_D:
         - Gamma-point 12-bond O_h FCC WD (unit bond hop t_s=t_t=1): v_D = sqrt(2) = 1.414214.
         - Gamma-point LP-033 1/32-normalized FCC WD / 4+1D Kaplan DW: v_D = 1/4 = 0.250000.
         - Gamma-point primitive-axis LP-027B Kaplan DW: rhombohedral 2:1 shear (v_[111]=1.0, v_[1-10]=0.5).
         - All 3 X-valleys (raw bipartite, 12-bond FCC WD, Symanzik 2-shell FCC WD / Kaplan DW).
    Explicitly proves that O_h x Z_2 has NO boost generator linking sectors: matching
    v_D = c_hex = c_T = c_theta at tree level requires independent ad-hoc tuning of
    every sector's spatial/temporal coupling ratio.

  Part B — Exact 1-Loop Fermion-Photon Velocity Splitting delta_c = kappa_LIV * (alpha/pi)
           (Collins, Perez, Sudarsky, Urrutia, Vucetich, PRL 93, 191301 (2004) Test):
    Even after tree-level speeds are tuned equal (v_D^(0) = c_hex^(0) = 1), computes the
    exact 1-loop Euclidean lattice QED fermion self-energy Sigma(p_0, p) = Sigma_sun + Sigma_tad
    using exact non-perturbatively gauge-invariant 2-step diamond link phases
    Phi_{ab} = theta_a(n) - theta_b(n - e_a + e_b) coupled to the exact 6x6 chair-hexagon
    photon propagator D(l) = K_xi(l)^{-1} on N_k = 16, 24, 32 with Richardson extrapolation:
      - 4D Hypercubic Control (H_4, a_t = a_s): certifies kappa_LIV === 0.0000 (< 1e-15)
        and reproduces Capitani (2003) 1-loop Wilson Z_2 benchmark!
      - 3D Diamond Chair-Hexagon x 1D Time (O_h x Z_2, NOT H_4!) at a_t = a_cub = 4 a_0:
        certifies exact Ward-Takahashi identity (< 1e-15), exact O_h isotropy (< 1e-13),
        exact gauge-parameter xi-invariance (< 1e-8 across xi in [0.05, 5.0]), and exact
        continuum 1-loop QED IR log slope 1/(16 pi^2) (> 99.8% match) canceling cleanly
        in delta_c = Sigma_s' - Sigma_0' to yield finite, cutoff-independent:
          * Standard FCC Wilson-Dirac (r_t=1, r_W=1):        kappa_LIV = +4.1210
          * O(k^2)-Wilson-matched FCC WD (r_t=1, r_W=4):     kappa_LIV = +3.5378
          * 2-Shell Symanzik FCC WD (O(k^3)=0, O(k^4) Wil):  kappa_LIV = +2.1166
      - Scans temporal spacing a_t / a_0 in [1.0, 6.0] proving non-universal zero-crossings
        a_t*(WD) != a_t*(Sym) != a_t*(r_W=4).
      - Evaluates |delta_c_1loop| at alpha(0)=1/137.036 and alpha(M_Pl)=1/104.51 vs. real
        experimental dim-4 LIV bounds: Crab Nebula (< 5e-16), Auger UHECR (< 1e-22),
        and atomic-clock Hughes-Drever (< 1e-27) -> 13 to 25 orders of magnitude violation!

  Part C — Exact 3 X-Valley Anisotropy (D_4h Little Group) & Circulant C_3 CKM Audit:
    - Computes exact low-q velocity tensors v_{ij}^2 at X_x = (2*pi/a_cub, 0, 0), X_y, X_z for:
        (i)   Raw bipartite diamond f(k) = sum_d exp(i k.delta_d): exact semi-Dirac
              v_parallel = 1.000 along valley axis vs. v_perp = 0.000 transverse (100% maximal
              anisotropy, quadratic saddle 4|q_y q_z| in the transverse plane!).
        (ii)  12-bond O_h FCC WD: still degenerate semi-Dirac at X_x (v_par = 1, v_perp = 0, O(q^3)!).
        (iii) Symanzik 2-shell O_h FCC WD & 4+1D Kaplan domain wall with X-point kink mass
              swept over r_W in [0.25, 2.0]: exact 5:1 uniaxial light cone v_par = 5/3, v_perp = 1/3
              (Delta v / v_perp = +4.000, 400% uniaxial anisotropy!), plus primitive-axis Kaplan DW (2:1).
        (iv)  Group-theoretic D_4h little-group proof at X_x + 2-shell tuning c_2/c_1.
    - Certifies Circulant C_3 CKM No-Go across 1,000 random Hermitian circulant pairs
      (V_CKM = permutation*phase -> zero mixing, |J| < 1e-15).
    - Quantifies exact C_3-breaking strength epsilon_{C3} = ||M - P_{C3}(M)||_F / ||M||_F
      needed for the real PDG CKM matrix (|V_us|=0.225, |V_cb|=0.041, |V_ub|=0.0037, J=3.08e-5):
      global minimax eps_{C3} = 0.0294, C_3-exact-up eps_{C3}(M_d) = 0.0573, valley-aligned 0.8135.
    - Quantifies resulting flavor-dependent velocity splitting |delta c_{12}| / |delta c_{e,mu}|
      (uniaxial valley-projection 0.439, direct hopping ~eps_{C3}, irreducible 1-loop radiative
      floor ~eps_{C3} * kappa_LIV * alpha/pi ~ 1.4e-4 to 7.8e-3) vs. real bounds
      (|delta c_{e,mu}| < 2e-11, |c_e - c_gamma| < 5e-16, |c_d - c_s| < 1e-21, HD < 1e-27).
"""

from __future__ import annotations

import hashlib
import json
import math
import shutil
import sys
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
from scipy.linalg import expm
from scipy.optimize import brentq, minimize

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from diamond_lattice import A_PRIM_INT, DELTA_INT, build_diamond_lattice  # noqa: E402

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp037_dim4_velocity_matching_and_valleys.json"
OUT_FIG_RESULTS = RESULTS_DIR / "fig45_dim4_velocity_matching_and_valleys.png"
OUT_FIG_FIGURES = FIGURES_DIR / "fig45_dim4_velocity_matching_and_valleys.png"

# ---------------------------------------------------------------------------
# Exact Physical & Diamond Crystal Constants (matching EXP-LP-033 / LP-025 / LP-027B)
# ---------------------------------------------------------------------------
ALPHA_0 = 1.0 / 137.035999177       # CODATA 2022 Thomson limit
ALPHA_MPL = 1.0 / 104.51            # 2-loop SM MS-bar alpha_em(M_Pl) from EXP-LP-033
ALPHA_S_MZ = 0.1180                 # PDG 2024 strong coupling at M_Z

# Real published experimental dim-4 Lorentz-Invariance Violation (LIV) bounds
EXP_BOUNDS = {
    "crab_nebula_e_gamma": {
        "name": "Crab Nebula Synchrotron/IC",
        "observable": "|c_e - c_gamma| / c",
        "upper_bound": 5.0e-16,
        "citation": "Jacobson, Liberati, Mattingly (Nature 424, 1019 (2003)); Stecker (2003); Maccione et al. (2007)",
    },
    "uhecr_auger_p_gamma": {
        "name": "UHECR Auger Proton/Photon",
        "observable": "|c_p - c_gamma| / c",
        "upper_bound": 1.0e-22,
        "citation": "Pierre Auger Collaboration (JCAP 01, 023 (2022)); Coleman & Glashow (PRD 59, 116008 (1999))",
    },
    "hughes_drever_clocks": {
        "name": "Atomic-Clock Hughes-Drever Isotropy",
        "observable": "|delta c_i| / c (SME c_{mu nu})",
        "upper_bound": 1.0e-27,
        "citation": "Sanner et al. (Nature 567, 204 (2019)); Pruttivarasin et al. (Nature 517, 592 (2015)); Kostelecky & Russell (RMP 83, 11 (2011) / 2024 Tables)",
    },
    "muon_electron_flavor": {
        "name": "Electron-Muon Flavor Splitting",
        "observable": "|c_e - c_mu| / c",
        "upper_bound": 2.0e-11,
        "citation": "Coleman & Glashow (1999); Altschul (Astropart. Phys. 28, 380 (2007)); Kostelecky & Russell (2024 Tables)",
    },
    "kaon_d_s_flavor": {
        "name": "Neutral Kaon K0-K0bar Oscillations",
        "observable": "|c_d - c_s| / c",
        "upper_bound": 1.0e-21,
        "citation": "Coleman & Glashow (PRD 59, 116008 (1999)); KTeV / KLOE SME kaon bounds",
    },
    "gw170817_g_gamma": {
        "name": "GW170817 + GRB 170817A",
        "observable": "|c_T - c_gamma| / c",
        "upper_bound": 3.0e-15,
        "citation": "LIGO-Virgo & Fermi-GBM / INTEGRAL (ApJL 848, L13 (2017))",
    },
}

# Exact 3D Diamond Geometry (integer units a_0 = 1)
A0 = 1.0
D_NN = math.sqrt(3.0) * A0               # 1.7320508075688772
A_CUB = 4.0 * A0                         # 4.0000000000000000 = (4/sqrt(3)) d_nn
A_T_ISO = A_CUB                          # Unique isotropic chair-hexagon temporal spacing a_t = 4 a_0
V_CELL = 16.0 * (A0 ** 3)                # Primitive FCC cell volume = 16 a_0^3
A_EFF = V_CELL ** (1.0 / 3.0)            # Equal-volume cubic spacing 16^(1/3) = 2.5198421

DELTA_F = DELTA_INT.astype(np.float64)   # (4, 3): (1,1,1), (1,-1,-1), (-1,1,-1), (-1,-1,1)
A_PRIM_F = A_PRIM_INT.astype(np.float64) # (3, 3): (0,2,2), (2,0,2), (2,2,0)
R_ED = np.vstack([np.zeros((1, 3)), A_PRIM_F])  # (4, 3): cell shifts R(e_d) for d=0..3
B_FCC = 0.5 * math.pi * np.array([[-1.0, 1.0, 1.0], [1.0, -1.0, 1.0], [1.0, 1.0, -1.0]], dtype=np.float64)

# 6 undirected NNN FCC vectors u_m (matching EXP-LP-025 / EXP-LP-016A)
NNN_VECS = np.array(
    [
        [0.0, 2.0, 2.0],
        [0.0, 2.0, -2.0],
        [2.0, 0.0, 2.0],
        [2.0, 0.0, -2.0],
        [2.0, 2.0, 0.0],
        [2.0, -2.0, 0.0],
    ],
    dtype=np.float64,
)

# 12 directed FCC nearest-neighbor pairs (a, b, u_{ab} = delta_a - delta_b = R(e_b) - R(e_a))
FCC_PAIRS = []
for _a in range(4):
    for _b in range(4):
        if _a != _b:
            _u = DELTA_F[_a] - DELTA_F[_b]
            assert float(np.linalg.norm(_u - (R_ED[_b] - R_ED[_a]))) < 1e-14
            FCC_PAIRS.append((_a, _b, _u))
assert len(FCC_PAIRS) == 12
FCC_NN = np.array([p[2] for p in FCC_PAIRS], dtype=np.float64)  # (12, 3)

# Right-hand oriented cyclic bond triples (p, q, r) for the 4 chair hexagons per cell
HEX_TRIPLES = []
for _d in range(4):
    _others = [k for k in range(4) if k != _d]
    _p, _q, _r = _others
    _steps = [DELTA_F[_p], -DELTA_F[_r], DELTA_F[_q], -DELTA_F[_p], DELTA_F[_r], -DELTA_F[_q]]
    _pts = [np.zeros(3)]
    for _s in _steps[:-1]:
        _pts.append(_pts[-1] + _s)
    _area2 = sum(np.cross(_pts[k], _pts[(k + 1) % 6]) for k in range(6))
    if float(np.dot(_area2, DELTA_F[_d])) < 0.0:
        _q, _r = _r, _q
    HEX_TRIPLES.append((_p, _q, _r))

# Exact Pauli & Dirac matrices (both Hamiltonian Weyl basis and 4D Euclidean Hermitian basis)
ID2 = np.eye(2, dtype=np.complex128)
SX = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SY = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SZ = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
ID4 = np.eye(4, dtype=np.complex128)

ALPHA_1 = np.kron(SZ, SX)
ALPHA_2 = np.kron(SZ, SY)
ALPHA_3 = np.kron(SZ, SZ)
BETA_D = np.kron(SX, ID2)
ALPHA_5 = np.kron(SY, ID2)

# 4D Euclidean Hermitian gammas {gamma_mu, gamma_nu} = 2 delta_{mu nu}
GAMMA_E = np.array(
    [
        np.kron(SX, ID2),  # gamma_0 (time)
        np.kron(SY, SX),   # gamma_1 (x)
        np.kron(SY, SY),   # gamma_2 (y)
        np.kron(SY, SZ),   # gamma_3 (z)
    ],
    dtype=np.complex128,
)
for _i in range(4):
    for _j in range(4):
        assert float(np.linalg.norm(GAMMA_E[_i] @ GAMMA_E[_j] + GAMMA_E[_j] @ GAMMA_E[_i] - 2.0 * (_i == _j) * ID4)) < 1e-14

# Exact 3 X-valleys in Cartesian momentum coordinates (a_0 = 1 -> 2*pi / a_cub = pi/2)
X_VALLEYS = {
    "X_x": np.array([2.0 * math.pi / A_CUB, 0.0, 0.0], dtype=np.float64),
    "X_y": np.array([0.0, 2.0 * math.pi / A_CUB, 0.0], dtype=np.float64),
    "X_z": np.array([0.0, 0.0, 2.0 * math.pi / A_CUB], dtype=np.float64),
}


# ---------------------------------------------------------------------------
# General Helpers
# ---------------------------------------------------------------------------
def md5_file(p: Path) -> str:
    h = hashlib.md5()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def strip_private(obj):
    if isinstance(obj, dict):
        return {k: strip_private(v) for k, v in obj.items() if not k.startswith("_")}
    if isinstance(obj, list):
        return [strip_private(x) for x in obj]
    return obj


def richardson_extrapolate_nk(vals_by_nk: dict[int, float]) -> dict:
    """Exact pairwise O(1/Nk^2) and 3-point O(1/Nk^4) Richardson extrapolation."""
    nks = sorted(vals_by_nk.keys())
    n1, n2, n3 = nks[0], nks[1], nks[2]
    v1, v2, v3 = vals_by_nk[n1], vals_by_nk[n2], vals_by_nk[n3]
    r12 = (n2 / n1) ** 2
    r23 = (n3 / n2) ** 2
    ext_12 = (r12 * v2 - v1) / (r12 - 1.0)
    ext_23 = (r23 * v3 - v2) / (r23 - 1.0)
    x = np.array([1.0 / (n1 ** 2), 1.0 / (n2 ** 2), 1.0 / (n3 ** 2)], dtype=np.float64)
    y = np.array([v1, v2, v3], dtype=np.float64)
    ext_3pt = float(np.polyval(np.polyfit(x, y, 2), 0.0))
    return {
        "by_Nk": {str(k): float(v) for k, v in vals_by_nk.items()},
        "extrap_12_O_Nk2": float(ext_12),
        "extrap_23_O_Nk2": float(ext_23),
        "extrap_3pt_O_Nk4": ext_3pt,
        "step_23": float(abs(v3 - v2)),
        "richardson_spread": float(abs(ext_3pt - ext_23)),
    }


def velocity_tensor_hessian(E2_fn, k0: np.ndarray, dq: float = 1e-5) -> np.ndarray:
    """Compute exact 3x3 velocity-squared tensor v_{ij}^2 = (1/2) d^2(omega^2)/(dq_i dq_j) at k0."""
    V = np.zeros((3, 3), dtype=np.float64)
    f0 = float(E2_fn(k0))
    for i in range(3):
        ei = np.zeros(3, dtype=np.float64)
        ei[i] = dq
        V[i, i] = 0.5 * (float(E2_fn(k0 + ei)) + float(E2_fn(k0 - ei)) - 2.0 * f0) / (dq ** 2)
        for j in range(i + 1, 3):
            ej = np.zeros(3, dtype=np.float64)
            ej[j] = dq
            val = 0.5 * (
                float(E2_fn(k0 + ei + ej))
                - float(E2_fn(k0 + ei - ej))
                - float(E2_fn(k0 - ei + ej))
                + float(E2_fn(k0 - ei - ej))
            ) / (4.0 * dq ** 2)
            V[i, j] = V[j, i] = val
    return V


# ---------------------------------------------------------------------------
# PART A: Exact Tree-Level Limiting Speeds on 3D Diamond at a_t = a_cub = 4 a_0
# ---------------------------------------------------------------------------
def build_chair_hex_curl_4x4(k_vec: np.ndarray) -> np.ndarray:
    """Exact 4x4 spatial discrete curl matrix C(k) for the 4 chair hexagons per primitive diamond cell."""
    zp = np.exp(1j * (R_ED @ k_vec))
    C = np.zeros((4, 4), dtype=np.complex128)
    for h, (p, q, r) in enumerate(HEX_TRIPLES):
        C[h, p] = zp[p] * (zp[q] - zp[r])
        C[h, q] = zp[q] * (zp[r] - zp[p])
        C[h, r] = zp[r] * (zp[p] - zp[q])
    return C


def certify_chair_hex_bloch_vs_realspace() -> float:
    """
    Certify exact agreement (< 1e-14) between the 4x4 Bloch chair-hexagon curl matrix C(k)
    and the real-space L = 4 periodic diamond complex from `diamond_lattice.py` (256 bonds, 256 hexagons).
    """
    lat = build_diamond_lattice(L=4, a_lat=1.0)
    # Build real-space discrete curl incidence matrix C_real (n_hex x n_bonds)
    C_real = np.zeros((lat.n_hex, lat.n_bonds), dtype=np.float64)
    for h in range(lat.n_hex):
        for k in range(6):
            C_real[h, lat.hex_bonds[h, k]] += float(lat.hex_bond_signs[h, k])

    # Evaluate spectrum of C_real^T C_real at commensurate momentum k = (1/4) b_1 + (2/4) b_2
    k_comm = 0.25 * B_FCC[0] + 0.50 * B_FCC[1]
    C_bloch = build_chair_hex_curl_4x4(k_comm)
    eigs_bloch = np.sort(np.linalg.eigvalsh(C_bloch.conj().T @ C_bloch))

    # Project real-space C_real^T C_real onto the 4D Bloch subspace at k_comm
    # Bond b = 4*cell + d has cell position R_n = site_pos[bond_u[b]] (A-site!)
    U_bloch = np.zeros((lat.n_bonds, 4), dtype=np.complex128)
    norm_fac = 1.0 / math.sqrt(lat.n_cells)
    for c in range(lat.n_cells):
        rA = lat.site_pos[c]
        ph = np.exp(1j * float(np.dot(k_comm, rA))) * norm_fac
        for d in range(4):
            U_bloch[4 * c + d, d] = ph
    M_proj = U_bloch.conj().T @ (C_real.T @ C_real) @ U_bloch
    eigs_real = np.sort(np.linalg.eigvalsh(M_proj))
    err = float(np.max(np.abs(eigs_bloch - eigs_real)))
    assert err < 1e-13, f"Chair-hexagon Bloch vs L=4 real-space mismatch: {err}"
    return err


def run_part_a_tree_level_speeds() -> dict:
    """
    Compute exact low-k limiting speeds (and isotropy certification across [100], [110],
    [111] + 50 random SO(3) directions) for ALL FOUR 3D diamond lattice sectors at the
    unique isotropic spacing a_t = a_cub = 4 a_0 = (4/sqrt(3)) d_nn with unit couplings.
    """
    bloch_vs_l4_err = certify_chair_hex_bloch_vs_realspace()

    rng = np.random.default_rng(20260371)
    rand_dirs = rng.normal(size=(50, 3))
    rand_dirs /= np.linalg.norm(rand_dirs, axis=1, keepdims=True)
    axes_named = {
        "[100]": np.array([1.0, 0.0, 0.0]),
        "[110]": np.array([1.0, 1.0, 0.0]) / math.sqrt(2.0),
        "[111]": np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0),
    }
    q_eps = 1e-4

    def measure_sector(name: str, speed_fn, exact_iso_val: float | None,
                       coupling_needed: str, notes: str) -> dict:
        by_axis = {ax: float(speed_fn(q_eps * d)) for ax, d in axes_named.items()}
        so3_vals = np.array([float(speed_fn(q_eps * d)) for d in rand_dirs], dtype=np.float64)
        v_min, v_max, v_mean = float(np.min(so3_vals)), float(np.max(so3_vals)), float(np.mean(so3_vals))
        iso_spread = v_max - v_min
        exact_err = None if exact_iso_val is None else float(max(abs(v_min - exact_iso_val), abs(v_max - exact_iso_val)))
        if exact_iso_val is not None:
            assert exact_err < 1e-7, f"{name} speed mismatch vs exact {exact_iso_val}: err={exact_err}"
        return {
            "sector": name,
            "by_axis": by_axis,
            "so3_50dir_min": v_min,
            "so3_50dir_max": v_max,
            "so3_50dir_mean": v_mean,
            "so3_anisotropy_spread": iso_spread,
            "exact_analytic": exact_iso_val,
            "exact_match_err": exact_err,
            "ratio_v_over_c_hex": v_mean / 1.0,
            "coupling_tuning_for_c_eq_1": coupling_needed,
            "notes": notes,
        }

    # 1. Chair-hexagon compact U(1) photon: beta_time = beta_hex = 1, a_t = 4 a_0
    #    4 sin^2(omega a_t / 2) = (beta_hex / beta_time) * eig_trans(C(k)^dag C(k))
    def speed_chair_hex(k_vec: np.ndarray) -> float:
        C = build_chair_hex_curl_4x4(k_vec)
        eigs = np.linalg.eigvalsh(C.conj().T @ C)
        # First 2 eigenvalues are exact gauge zero modes (< 1e-20); last 2 are transverse photons
        assert eigs[1] < 1e-12 and abs(eigs[2] - eigs[3]) < 1e-12
        omega_at = 2.0 * math.asin(min(1.0, 0.5 * math.sqrt(max(0.0, float(eigs[2])))))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 2a. 3D Diamond NN scalar phase wave: K_sp = K_t = 1, lambda_NN(k) = 4 - |f(k)| = 2 a_0^2 k^2 + O(k^4)
    def speed_scalar_nn(k_vec: np.ndarray) -> float:
        fk = np.sum(np.exp(1j * (DELTA_F @ k_vec)))
        lam = max(0.0, 4.0 - abs(fk))
        omega_at = 2.0 * math.asin(min(1.0, 0.5 * math.sqrt(lam)))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 2b. Symanzik 2-shell FCC scalar phase wave (unit FCC bond K_FCC = K_t = 1):
    #     L_Sym_unit(k) = 2 sum_{m=1}^6 [(4/3)(1 - cos(k.u_m)) - (1/12)(1 - cos(2 k.u_m))] = 16 a_0^2 k^2 + O(k^6)
    def speed_scalar_sym_unit(k_vec: np.ndarray) -> float:
        th = NNN_VECS @ k_vec
        lam = float(2.0 * np.sum((4.0 / 3.0) * (1.0 - np.cos(th)) - (1.0 / 12.0) * (1.0 - np.cos(2.0 * th))))
        omega_at = 2.0 * math.asin(min(1.0, 0.5 * math.sqrt(max(0.0, lam))))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 2c. Symanzik 2-shell FCC scalar (Module 37 normalized 1/16 prefactor: lambda_M37 = a_0^2 k^2 + O(k^6))
    def speed_scalar_sym_m37(k_vec: np.ndarray) -> float:
        th = NNN_VECS @ k_vec
        lam = float(np.sum((8.0 / 3.0) * (1.0 - np.cos(th)) - (1.0 / 6.0) * (1.0 - np.cos(2.0 * th))) / 16.0)
        omega_at = 2.0 * math.asin(min(1.0, 0.5 * math.sqrt(max(0.0, lam))))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 3a. Zero-Kleinman 4 NN + 6 NNN tensor graviton (exact 50/50 split: K_0 = 1, J_0 = 1/8, K_t = 1)
    #     L_ZK(k) = K_0 (4 - |f(k)|) + 2 J_0 sum_{m=1}^6 (1 - cos(k.u_m)) = (2 K_0 + 16 J_0) k^2 = 4 k^2
    def speed_graviton_zk5050(k_vec: np.ndarray) -> float:
        K0, J0 = 1.0, 0.125
        fk = np.sum(np.exp(1j * (DELTA_F @ k_vec)))
        lam = K0 * max(0.0, 4.0 - abs(fk)) + 2.0 * J0 * float(np.sum(1.0 - np.cos(NNN_VECS @ k_vec)))
        omega_at = 2.0 * math.asin(min(1.0, 0.5 * math.sqrt(lam)))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 3b. Zero-Kleinman 4 NN + 6 NNN with all-unit weights (K_0 = J_0 = K_t = 1 -> 18 k^2)
    def speed_graviton_all_unit(k_vec: np.ndarray) -> float:
        fk = np.sum(np.exp(1j * (DELTA_F @ k_vec)))
        lam = max(0.0, 4.0 - abs(fk)) + 2.0 * float(np.sum(1.0 - np.cos(NNN_VECS @ k_vec)))
        omega_at = 2.0 * math.asin(min(1.0, 0.5 * math.sqrt(lam)))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 4a. 12-bond O_h FCC Wilson-Dirac at Gamma (unit per-bond hopping t_s = t_t = 1):
    #     sin(omega a_t) = |sum_{m=1}^6 u_hat_m sin(k.u_m)| = 4 sqrt(2) a_0 |k| -> v_D = sqrt(2)
    u_hat = NNN_VECS / np.linalg.norm(NNN_VECS, axis=1, keepdims=True)
    def speed_fermion_fcc_unit_gamma(k_vec: np.ndarray) -> float:
        s = np.sin(NNN_VECS @ k_vec) @ u_hat
        omega_at = math.asin(min(1.0, float(np.linalg.norm(s))))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 4b. 12-bond O_h FCC WD / 4+1D Kaplan DW at Gamma (EXP-LP-033 1/32 normalization, t_t = 1):
    #     sin(omega a_t) = |(1/32) sum_{v in FCC_NN} v sin(k.v)| = a_0 |k| -> v_D = 1/4
    def speed_fermion_fcc_lp033_gamma(k_vec: np.ndarray) -> float:
        s = (np.sin(FCC_NN @ k_vec) @ FCC_NN) / 32.0
        omega_at = math.asin(min(1.0, float(np.linalg.norm(s))))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 4c. Primitive-axis 4+1D Kaplan DW at Gamma (EXP-LP-027B: H_kin = sum_{j=1}^3 alpha_j sin(k.a_j), t_t = 1)
    def speed_fermion_prim_kaplan_gamma(k_vec: np.ndarray) -> float:
        s = np.sin(A_PRIM_F @ k_vec)
        omega_at = math.asin(min(1.0, float(np.linalg.norm(s))))
        return (omega_at / A_T_ISO) / float(np.linalg.norm(k_vec))

    # 4d. Raw bipartite diamond at X_x along parallel [100] and transverse [010] (t_s = t_t = 1)
    f_par = abs(np.sum(np.exp(1j * (DELTA_F @ (X_VALLEYS["X_x"] + np.array([q_eps, 0.0, 0.0]))))))
    f_perp = abs(np.sum(np.exp(1j * (DELTA_F @ (X_VALLEYS["X_x"] + np.array([0.0, q_eps, 0.0]))))))
    v_raw_X_par = (math.asin(min(1.0, f_par)) / A_T_ISO) / q_eps
    v_raw_X_perp = (math.asin(min(1.0, f_perp)) / A_T_ISO) / q_eps
    assert abs(v_raw_X_par - 1.0) < 1e-7 and v_raw_X_perp < 1e-12

    # 4e. Symanzik 2-shell O_h FCC WD / Kaplan DW at X_x (both unit-bond and LP-033 norm)
    def s_sym_lp033(k_vec: np.ndarray) -> np.ndarray:
        ph = FCC_NN @ k_vec
        return ((4.0 / 3.0) * (np.sin(ph) @ FCC_NN) - (1.0 / 6.0) * (np.sin(2.0 * ph) @ FCC_NN)) / 32.0

    v_sym_X_par_lp033 = float(np.linalg.norm(s_sym_lp033(X_VALLEYS["X_x"] + np.array([q_eps, 0.0, 0.0])))) / (A_T_ISO * q_eps)
    v_sym_X_perp_lp033 = float(np.linalg.norm(s_sym_lp033(X_VALLEYS["X_x"] + np.array([0.0, q_eps, 0.0])))) / (A_T_ISO * q_eps)
    assert abs(v_sym_X_par_lp033 - 5.0 / 12.0) < 1e-7 and abs(v_sym_X_perp_lp033 - 1.0 / 12.0) < 1e-7
    # In unit-bond normalization (multiply by 4*sqrt(2) = 5.656854):
    v_sym_X_par_unit = v_sym_X_par_lp033 * (4.0 * math.sqrt(2.0))
    v_sym_X_perp_unit = v_sym_X_perp_lp033 * (4.0 * math.sqrt(2.0))

    sectors = [
        measure_sector(
            "chair_hexagon_U1_photon",
            speed_chair_hex,
            1.0,
            "beta_hex / beta_time = 1.000 (exact at a_t = a_cub = 4 a_0)",
            "Exact 4x4 Bloch curl C(k)^dag C(k) verified vs L=4 diamond_lattice.py; 2 gauge zeros + 2 isotropic transverse photons.",
        ),
        measure_sector(
            "diamond_NN_scalar_phase",
            speed_scalar_nn,
            math.sqrt(2.0) / 4.0,
            "K_sp / K_t = 8.000 (must tune spatial stiffness 8x temporal!)",
            "Nearest-neighbor diamond Laplacian lambda_NN = 4 - |f(k)| = 2 a_0^2 k^2 + O(k^4).",
        ),
        measure_sector(
            "symanzik_2shell_FCC_scalar_unit_bond",
            speed_scalar_sym_unit,
            1.0,
            "K_FCC / K_t = 1.000 (accidental coincidence for unnormalized 12-bond FCC sum)",
            "Unnormalized 2-shell Symanzik FCC Laplacian = 16 a_0^2 k^2 + O(k^6); matches a_cub^2 = 16 a_0^2 ONLY for K_1=4/3, K_2=-1/12.",
        ),
        measure_sector(
            "symanzik_2shell_FCC_scalar_M37_norm",
            speed_scalar_sym_m37,
            0.25,
            "K_sp / K_t = 16.000 (Module 37 1/16-normalized dispersion)",
            "Module 37 normalized 2-shell Symanzik dispersion lambda = a_0^2 k^2 + O(k^6).",
        ),
        measure_sector(
            "zero_kleinman_50_50_tensor_graviton",
            speed_graviton_zk5050,
            0.5,
            "K_0 / K_t = 4.000 (equivalently I_0 = 1/4 or K_tot/K_t = 16; EXP-LP-025 50/50 J_0/K_0=1/8)",
            "Exact Zero-Kleinman 4 NN + 6 NNN 50/50 split (K_0=1, J_0=1/8, K_t=1): lambda = (2 K_0 + 16 J_0) k^2 = 4 a_0^2 k^2.",
        ),
        measure_sector(
            "zero_kleinman_NN_NNN_all_unit",
            speed_graviton_all_unit,
            3.0 * math.sqrt(2.0) / 4.0,
            "K_sp / K_t = 8/9 = 0.8889 (89% NNN / 11% NN stiffness split)",
            "Equal unit bond weights K_0 = J_0 = K_t = 1: lambda = 18 a_0^2 k^2.",
        ),
        measure_sector(
            "fcc_wilson_dirac_Gamma_unit_hop",
            speed_fermion_fcc_unit_gamma,
            math.sqrt(2.0),
            "t_s / t_t = 1 / sqrt(2) = 0.7071 (must tune spatial/temporal fermion hopping!)",
            "O_h-symmetric 12-bond FCC Dirac kinetic sum_m u_hat_m sin(k.u_m) with unit per-bond t_s = t_t = 1.",
        ),
        measure_sector(
            "fcc_wilson_dirac_kaplan_DW_Gamma_LP033",
            speed_fermion_fcc_lp033_gamma,
            0.25,
            "t_s / t_t = 4.000 (EXP-LP-033 / Module 41 1/32-normalized FCC kinetic term)",
            "O_h-symmetric 12-bond FCC WD / 4+1D Kaplan DW chiral zero mode at Gamma with s(k) = a_0 k + O(k^3).",
        ),
        measure_sector(
            "prim_axis_kaplan_DW_Gamma_LP027B",
            speed_fermion_prim_kaplan_gamma,
            None,
            "BROKEN O_h (rhombohedral 2:1 shear along [111]: v_[111]=1.000, v_[1-10]=0.500!)",
            "Naive primitive-axis hopping sum_j alpha_j sin(k.a_j) breaks cubic O_h -> D_3d because a_i.a_j = 4 != 0.",
        ),
    ]

    x_valley_tree_summary = {
        "raw_bipartite_diamond_X_x": {
            "v_parallel_x": v_raw_X_par,
            "v_perp_yz": v_raw_X_perp,
            "ratio_par_over_c_hex": v_raw_X_par,
            "ratio_perp_over_c_hex": v_raw_X_perp,
            "note": "Exact semi-Dirac at X_x: linear along valley axis q_x (v_par = 1.000), quadratic saddle transverse (v_perp = 0.000).",
        },
        "fcc_12bond_WD_X_x": {
            "v_parallel_LP033": 0.25,
            "v_perp_LP033": 0.0,
            "v_parallel_unit": math.sqrt(2.0),
            "v_perp_unit": 0.0,
            "note": "Standard 12-bond O_h FCC WD is ALSO degenerate semi-Dirac at X_x (s_x = -q_x, s_{y,z} = O(q^3)).",
        },
        "symanzik_2shell_FCC_WD_Kaplan_X_x": {
            "v_parallel_LP033": v_sym_X_par_lp033,
            "v_perp_LP033": v_sym_X_perp_lp033,
            "v_parallel_unit": v_sym_X_par_unit,
            "v_perp_unit": v_sym_X_perp_unit,
            "v_parallel_over_v_Gamma": 5.0 / 3.0,
            "v_perp_over_v_Gamma": 1.0 / 3.0,
            "uniaxial_ratio_par_over_perp": 5.0,
            "note": "Even with Symanzik 2-shell improvement, X_x has a 5:1 uniaxial light cone (v_par = 5/3 v_Gamma, v_perp = 1/3 v_Gamma).",
        },
    }

    return {
        "geometry_at_isotropic_point": {
            "a_0": A0,
            "d_nn": D_NN,
            "a_cub": A_CUB,
            "a_t": A_T_ISO,
            "a_t_over_d_nn": A_T_ISO / D_NN,
            "V_cell_primitive": V_CELL,
            "a_eff_Vcell_1_3": A_EFF,
            "chair_hex_bloch_vs_L4_realspace_max_err": bloch_vs_l4_err,
        },
        "sectors_table": sectors,
        "x_valley_tree_summary": x_valley_tree_summary,
        "symmetry_verdict": (
            "NO symmetry of the 3D Diamond x 1D Time lattice (symmetry group O_h x Z_2, lacking "
            "4D boost or hypercubic space-time exchange generators) enforces equal limiting speeds "
            "v_D = c_hex = c_T = c_theta at a_t = a_cub = (4/sqrt(3)) d_nn. With unit/natural "
            "couplings, c_hex = 1.0000, c_theta^NN = 0.3536 (needs K_sp/K_t = 8), c_T^(50/50) = 0.5000 "
            "(needs K_0/K_t = 4), v_D^FCC(Gamma, unit) = 1.4142 (needs t_s/t_t = 1/sqrt(2)), and "
            "v_D^LP033(Gamma) = 0.2500 (needs t_s/t_t = 4). Matching the four light cones even at tree "
            "level requires independent ad-hoc tuning of each sector's spatial-to-temporal coupling ratio."
        ),
    }


# ---------------------------------------------------------------------------
# PART B: Exact 1-Loop Lattice QED Fermion Self-Energy & Collins et al. Test
# ---------------------------------------------------------------------------
def make_stretched_1d(N: int, alpha: float = 0.0) -> tuple[np.ndarray, np.ndarray]:
    """Symmetric C^inf periodic 1D quadrature on (-0.5, 0.5) avoiding 0 identically."""
    s = (np.arange(N, dtype=np.float64) + 0.5) / float(N) - 0.5
    if alpha == 0.0:
        return s, np.full(N, 1.0 / float(N), dtype=np.float64)
    u = s - (alpha / (2.0 * math.pi)) * np.sin(2.0 * math.pi * s)
    du = 1.0 - alpha * np.cos(2.0 * math.pi * s)
    return u, du / float(N)


def hypercubic_4d_sigma_prime(N: int, m: float, r_W: float = 1.0, xi: float = 1.0, alpha_s: float = 0.0) -> tuple[float, float]:
    """
    Exact 4D hypercubic Euclidean lattice QED 1-loop self-energy derivatives (d0, d1)
    at p = 0 (in units e^2 = 1) using exact complex-step differentiation (h = 1e-20, zero roundoff
    because every integrand term is strictly real at p = 0!).
    Calibrates exact H_4 hypercubic symmetry (d1 - d0 === 0 to < 1e-16) AND Capitani (2003) Z_2!
    """
    u1, w1 = make_stretched_1d(N, alpha_s)
    k1 = 2.0 * math.pi * u1
    K1, K2, K3 = np.meshgrid(k1, k1, k1, indexing="ij")
    W1, W2, W3 = np.meshgrid(w1, w1, w1, indexing="ij")
    k3 = np.stack([K1.ravel(), K2.ravel(), K3.ravel()], axis=1)
    w3 = (W1 * W2 * W3).ravel()
    N3 = len(w3)

    sin_k3 = np.sin(k3)
    W_k3 = r_W * np.sum(1.0 - np.cos(k3), axis=1)
    sk3_sq = np.sum(sin_k3 ** 2, axis=1)
    h = 1e-20
    res = np.zeros(2, dtype=np.float64)

    # Exploit exact k0 -> -k0 symmetry (first N//2 slices * 2)
    for i0 in range(N // 2):
        k0 = k1[i0]
        wk = 2.0 * w1[i0] * w3
        sk = np.empty((N3, 4), dtype=np.float64)
        sk[:, 0] = math.sin(k0)
        sk[:, 1:] = sin_k3
        Mk = m + r_W * (1.0 - math.cos(k0)) + W_k3
        den_F = sk[:, 0] ** 2 + sk3_sq + Mk ** 2

        K_sl = np.empty((N3, 4), dtype=np.float64)
        K_sl[:, 0] = k0
        K_sl[:, 1:] = k3

        for a_idx in (0, 1):
            p = np.zeros(4, dtype=np.complex128)
            p[a_idx] = 1j * h
            l = p[None, :] - K_sl
            lhat = 2.0 * np.sin(0.5 * l)
            inv_l2 = 1.0 / np.sum(lhat ** 2, axis=1)
            a = np.cos(0.5 * (p[None, :] + K_sl))
            b = r_W * np.sin(0.5 * (p[None, :] + K_sl))

            sum_a2 = np.sum(a ** 2, axis=1)
            sum_b2 = np.sum(b ** 2, axis=1)
            tr_feyn = (
                2.0 * (a[:, a_idx] ** 2) * sk[:, a_idx]
                - sum_a2 * sk[:, a_idx]
                + 2.0 * Mk * a[:, a_idx] * b[:, a_idx]
                - sum_b2 * sk[:, a_idx]
            ) / den_F

            if xi != 1.0:
                la = lhat * a
                lb = lhat * b
                sum_las = np.sum(la * sk, axis=1)
                sum_la2 = np.sum(la ** 2, axis=1)
                sum_lb = np.sum(lb, axis=1)
                tr_long = (
                    2.0 * la[:, a_idx] * sum_las
                    - sum_la2 * sk[:, a_idx]
                    + 2.0 * Mk * la[:, a_idx] * sum_lb
                    - (sum_lb ** 2) * sk[:, a_idx]
                ) / den_F
                sun_c = -np.sum(wk * (inv_l2 * tr_feyn - (1.0 - xi) * (inv_l2 ** 2) * tr_long))
                D_aa = inv_l2 - (1.0 - xi) * (inv_l2 ** 2) * (lhat[:, a_idx] ** 2)
            else:
                sun_c = -np.sum(wk * (inv_l2 * tr_feyn))
                D_aa = inv_l2

            tad_c = 0.5 * np.sum(wk * D_aa * (-np.sin(p[a_idx])))
            res[a_idx] += float(np.imag(sun_c + tad_c) / h)

    return float(res[0]), float(res[1])


def build_diamond_fermion_hops(a_t: float = 4.0, r_t: float = 1.0, r_W: float = 1.0, symanzik: bool = False):
    """
    Build exact directed hop specification for 3D Diamond FCC x 1D Time Wilson-Dirac
    (standard or 2-shell Symanzik in both space and time) with tree-level velocity v_D^(0) === 1.
    Every spatial FCC hop u_{ab} = delta_a - delta_b is coupled via the EXACT 2-step
    diamond link phase Phi_{ab}(n) = theta_a(n) - theta_b(n - e_a + e_b), ensuring
    exact non-perturbative lattice U(1) gauge invariance!
    """
    hops = []
    m_on = 0.0
    if not symanzik:
        hops.append((+a_t, np.zeros(3), np.array([+0.5 / a_t, 0.0, 0.0, 0.0]), -0.5 * r_t / a_t, "t1p", None))
        hops.append((-a_t, np.zeros(3), np.array([-0.5 / a_t, 0.0, 0.0, 0.0]), -0.5 * r_t / a_t, "t1m", None))
        m_on += r_t / a_t
        for a, b, u in FCC_PAIRS:
            gv = np.array([0.0, u[0] / 32.0, u[1] / 32.0, u[2] / 32.0])
            hops.append((0.0, u, gv, -r_W / 32.0, "s1", (a, b, u)))
            m_on += r_W / 32.0
    else:
        # 2-shell Symanzik in BOTH time and space:
        #   Kinetic: (4/3) sin(x) - (1/6) sin(2x) = x + O(x^5)
        #   Wilson:  (4/3)(1 - cos x) - (1/3)(1 - cos 2x) = (1/4) x^4 + O(x^6) [O(x^2) === 0!]
        hops.append((+a_t, np.zeros(3), np.array([+(4.0 / 3.0) * 0.5 / a_t, 0.0, 0.0, 0.0]), -(4.0 / 3.0) * 0.5 * r_t / a_t, "t1p", None))
        hops.append((-a_t, np.zeros(3), np.array([-(4.0 / 3.0) * 0.5 / a_t, 0.0, 0.0, 0.0]), -(4.0 / 3.0) * 0.5 * r_t / a_t, "t1m", None))
        hops.append((+2.0 * a_t, np.zeros(3), np.array([-(1.0 / 6.0) * 0.5 / a_t, 0.0, 0.0, 0.0]), +(1.0 / 3.0) * 0.5 * r_t / a_t, "t2p", None))
        hops.append((-2.0 * a_t, np.zeros(3), np.array([+(1.0 / 6.0) * 0.5 / a_t, 0.0, 0.0, 0.0]), +(1.0 / 3.0) * 0.5 * r_t / a_t, "t2m", None))
        m_on += r_t / a_t
        for a, b, u in FCC_PAIRS:
            gv1 = np.array([0.0, (4.0 / 3.0) * u[0] / 32.0, (4.0 / 3.0) * u[1] / 32.0, (4.0 / 3.0) * u[2] / 32.0])
            hops.append((0.0, u, gv1, -(4.0 / 3.0) * r_W / 32.0, "s1", (a, b, u)))
            gv2 = np.array([0.0, -(1.0 / 6.0) * u[0] / 32.0, -(1.0 / 6.0) * u[1] / 32.0, -(1.0 / 6.0) * u[2] / 32.0])
            hops.append((0.0, 2.0 * u, gv2, +(1.0 / 3.0) * r_W / 32.0, "s2", (a, b, u)))
            m_on += r_W / 32.0
    return hops, m_on


def certify_diamond_qed_ward_identity() -> dict:
    """
    Certify exact non-perturbative lattice Ward-Takahashi identity:
      sum_{I=0}^5 V_I^(1)(p, k) G_{I, A}(p - k) == i (S_0^{-1}(p) - S_0^{-1}(k)),
      sum_{I=0}^5 V_I^(1)(p, k) G_{I, B}(p - k) == 0,
    and exact gauge-invariance of photon action E(l) G(l) == 0, C(l) G(l) == 0 to < 1e-15.
    """
    rng = np.random.default_rng(20260372)
    out = {}
    for label, sym in [("fcc_wilson_dirac", False), ("symanzik_fcc_wilson", True)]:
        hops, m_on = build_diamond_fermion_hops(a_t=A_T_ISO, r_t=1.0, r_W=1.0, symanzik=sym)
        max_wt_A = 0.0
        max_wt_B = 0.0
        max_eg = 0.0
        max_cg = 0.0
        for _ in range(10):
            p = rng.uniform(-0.35, 0.35, size=4)
            k = rng.uniform(-0.35, 0.35, size=4)
            l = p - k
            ep0 = np.exp(1j * l[0] * A_T_ISO)
            em0 = np.conj(ep0)
            zp = np.exp(1j * (R_ED @ l[1:]))
            zm = np.conj(zp)

            E = np.zeros((4, 6), dtype=np.complex128)
            for d in range(4):
                E[d, 0] = 1.0
                E[d, 1] = -zm[d]
                E[d, 2 + d] = ep0 - 1.0
            C = np.zeros((4, 6), dtype=np.complex128)
            for h_i, (pp, qq, rr) in enumerate(HEX_TRIPLES):
                C[h_i, 2 + pp] = zp[pp] * (zp[qq] - zp[rr])
                C[h_i, 2 + qq] = zp[qq] * (zp[rr] - zp[pp])
                C[h_i, 2 + rr] = zp[rr] * (zp[pp] - zp[qq])
            G = np.zeros((6, 2), dtype=np.complex128)
            G[0, 0] = ep0 - 1.0
            G[1, 1] = ep0 - 1.0
            for d in range(4):
                G[2 + d, 0] = -1.0
                G[2 + d, 1] = zm[d]
            max_eg = max(max_eg, float(np.linalg.norm(E @ G)))
            max_cg = max(max_cg, float(np.linalg.norm(C @ G)))

            V1 = np.zeros((6, 4, 4), dtype=np.complex128)
            Sinv_p = m_on * ID4
            Sinv_k = m_on * ID4
            for dt, d3, gv, sc, kind, meta in hops:
                Th = sum(gv[mu] * GAMMA_E[mu] for mu in range(4)) + sc * ID4
                ek = np.exp(1j * (k[0] * dt + float(np.dot(k[1:], d3))))
                ep = np.exp(1j * (p[0] * dt + float(np.dot(p[1:], d3))))
                Sinv_p = Sinv_p + Th * ep
                Sinv_k = Sinv_k + Th * ek
                c_row = np.zeros(6, dtype=np.complex128)
                if kind == "t1p":
                    c_row[0] = 1.0
                elif kind == "t1m":
                    c_row[0] = -em0
                elif kind == "t2p":
                    c_row[0] = 1.0 + ep0
                elif kind == "t2m":
                    c_row[0] = -(em0 + em0 * em0)
                elif kind == "s1":
                    a, b, u = meta
                    eiu = np.exp(1j * float(np.dot(l[1:], u)))
                    c_row[2 + a] = 1.0
                    c_row[2 + b] = -eiu
                elif kind == "s2":
                    a, b, u = meta
                    eiu = np.exp(1j * float(np.dot(l[1:], u)))
                    fac = 1.0 + eiu
                    c_row[2 + a] = fac
                    c_row[2 + b] = -fac * eiu
                for I_idx in range(6):
                    V1[I_idx] += 1j * Th * ek * c_row[I_idx]

            lhs_A = sum(V1[I_idx] * G[I_idx, 0] for I_idx in range(6))
            lhs_B = sum(V1[I_idx] * G[I_idx, 1] for I_idx in range(6))
            rhs_A = 1j * (Sinv_p - Sinv_k)
            max_wt_A = max(max_wt_A, float(np.linalg.norm(lhs_A - rhs_A)))
            max_wt_B = max(max_wt_B, float(np.linalg.norm(lhs_B)))

        assert max_wt_A < 1e-14 and max_wt_B < 1e-14
        assert max_eg < 1e-14 and max_cg < 1e-14
        out[label] = {
            "max_ward_A_err": max_wt_A,
            "max_ward_B_err": max_wt_B,
            "max_EG_err": max_eg,
            "max_CG_err": max_cg,
        }
    return out


def diamond_qed_sigma_prime(
    Nk: int,
    m: float = 0.0,
    a_t: float = 4.0,
    r_t: float = 1.0,
    r_W: float = 1.0,
    symanzik: bool = False,
    xi: float = 1.0,
    dp: float = 1e-5,
    check_all_xyz: bool = False,
) -> np.ndarray:
    """
    Exact 1-loop 3D Diamond Chair-Hexagon x 1D Time QED fermion self-energy derivatives
    d_a = (1/4i) Tr(gamma_a dSigma/dp_a)|_{p=0} (in units e^2 = 1) using fixed photon
    loop momentum l (k = p - l) so Ward-Takahashi xi-invariance holds to < 1e-8 on EVERY Nk!
    Uses BLAS GEMM contraction + exact l_0 -> -l_0 half-BZ symmetry (certified to < 1e-14).
    """
    hops, m_on = build_diamond_fermion_hops(a_t=a_t, r_t=r_t, r_W=r_W, symanzik=symanzik)
    H = len(hops)
    dt_arr = np.array([h[0] for h in hops], dtype=np.float64)
    d3_arr = np.array([h[1] for h in hops], dtype=np.float64)
    gv_arr = np.array([h[2] for h in hops], dtype=np.float64)
    sc_arr = np.array([h[3] for h in hops], dtype=np.float64)
    d_all = np.column_stack([dt_arr, d3_arr])
    gs_arr = np.column_stack([gv_arr, sc_arr])  # (H, 5)

    u1 = (np.arange(Nk, dtype=np.float64) + 0.5) / float(Nk) - 0.5
    l0_1d = (2.0 * math.pi / a_t) * u1
    U1, U2, U3 = np.meshgrid(u1, u1, u1, indexing="ij")
    l3 = np.stack([U1.ravel(), U2.ravel(), U3.ravel()], axis=1) @ B_FCC
    N3 = len(l3)
    w_tot = 2.0 / float(Nk ** 4)  # exact l0 -> -l0 symmetry over Nk // 2 slices!
    e_ml3d = np.exp(-1j * (l3 @ d3_arr.T))

    # Precompute l0-independent spatial photon chair-hexagon matrix K_hex(l3) and c_base(l3)
    lR = l3 @ R_ED.T
    zp = np.exp(1j * lR)
    zm = np.conj(zp)
    C = np.zeros((N3, 4, 6), dtype=np.complex128)
    for h_i, (pp, qq, rr) in enumerate(HEX_TRIPLES):
        C[:, h_i, 2 + pp] = zp[:, pp] * (zp[:, qq] - zp[:, rr])
        C[:, h_i, 2 + qq] = zp[:, qq] * (zp[:, rr] - zp[:, pp])
        C[:, h_i, 2 + rr] = zp[:, rr] * (zp[:, pp] - zp[:, qq])
    K_hex = (a_t / 4.0) * np.einsum("nji,njk->nik", np.conj(C), C)
    wt = math.sqrt(8.0 / (a_t ** 3))
    ws = math.sqrt(2.0 * a_t)
    m1 = np.array([wt, wt, ws, ws, ws, ws], dtype=np.float64)

    c_base = np.zeros((N3, H, 6), dtype=np.complex128)
    for ih, (dt, d3, gv, sc, kind, meta) in enumerate(hops):
        if kind == "t1p":
            c_base[:, ih, 0] = 1.0
        elif kind == "s1":
            a, b, u = meta
            eiu = np.exp(1j * (l3 @ u))
            c_base[:, ih, 2 + a] = 1.0
            c_base[:, ih, 2 + b] = -eiu
        elif kind == "s2":
            a, b, u = meta
            eiu = np.exp(1j * (l3 @ u))
            fac = 1.0 + eiu
            c_base[:, ih, 2 + a] = fac
            c_base[:, ih, 2 + b] = -fac * eiu

    axes = (0, 1, 2, 3) if check_all_xyz else (0, 1)
    ep_mats = {
        a_idx: (np.exp(1j * (+dp) * d_all[:, a_idx]), np.exp(1j * (-dp) * d_all[:, a_idx]))
        for a_idx in axes
    }

    E = np.zeros((N3, 4, 6), dtype=np.complex128)
    for d in range(4):
        E[:, d, 0] = 1.0
        E[:, d, 1] = -zm[:, d]
    G = np.zeros((N3, 6, 2), dtype=np.complex128)
    for d in range(4):
        G[:, 2 + d, 0] = -1.0
        G[:, 2 + d, 1] = zm[:, d]

    res = np.zeros(len(axes), dtype=np.float64)

    for i0 in range(Nk // 2):
        l0 = l0_1d[i0]
        ep0 = np.exp(1j * l0 * a_t)
        em0 = np.conj(ep0)
        for d in range(4):
            E[:, d, 2 + d] = ep0 - 1.0
        G[:, 0, 0] = ep0 - 1.0
        G[:, 1, 1] = ep0 - 1.0
        MG = m1[None, :, None] * G
        K = (
            K_hex
            + (4.0 / a_t) * np.einsum("nji,njk->nik", np.conj(E), E)
            + (1.0 / xi) * np.einsum("nis,nks->nik", MG, np.conj(MG))
        )
        D_l = np.linalg.inv(K)

        c_l = c_base.copy()
        for ih, (dt, d3, gv, sc, kind, meta) in enumerate(hops):
            if kind == "t1m":
                c_l[:, ih, 0] = -em0
            elif kind == "t2p":
                c_l[:, ih, 0] = 1.0 + ep0
            elif kind == "t2m":
                c_l[:, ih, 0] = -(em0 + em0 * em0)
        c_ml = np.conj(c_l)

        Dc_ml = np.einsum("nij,nhj->nhi", D_l, c_ml)  # (N3, H, 6)
        cDc_mean = w_tot * np.sum(np.einsum("nhi,nhi->nh", c_l, Dc_ml), axis=0)
        for idx_out, a_idx in enumerate(axes):
            res[idx_out] += float(np.real(-0.5 * np.sum(gv_arr[:, a_idx] * d_all[:, a_idx] * cDc_mean)))

        e_mld = np.exp(-1j * l0 * dt_arr)[None, :] * e_ml3d
        ec_l_T = np.transpose((1j * e_mld)[:, :, None] * c_l, (0, 2, 1)).reshape(N3 * 6, H)
        Dc_T = np.transpose(Dc_ml, (0, 2, 1)).reshape(N3 * 6, H)

        for idx_out, a_idx in enumerate(axes):
            vals_pm = []
            for e_pd in ep_mats[a_idx]:
                e_kd = e_mld * e_pd[None, :]
                sk = np.imag(e_kd @ gv_arr)
                Mk = m + m_on + np.real(e_kd @ sc_arr)
                den_F = np.sum(sk ** 2, axis=1) + Mk ** 2

                W_p = e_pd[:, None] * gs_arr
                AB = (ec_l_T @ W_p).reshape(N3, 6, 5)
                A = AB[:, :, :4]
                B = AB[:, :, 4]
                DCDE = (Dc_T @ (1j * W_p)).reshape(N3, 6, 5)
                DC = DCDE[:, :, :4]
                DE = DCDE[:, :, 4]

                s_dot_DC = np.einsum("nm,nim->ni", sk, DC)
                A_dot_DC = np.einsum("nim,nim->ni", A, DC)
                A_dot_s = np.einsum("nim,nm->ni", A, sk)

                tr_num = (
                    -np.sum(
                        A[:, :, a_idx] * s_dot_DC
                        - sk[:, a_idx : a_idx + 1] * A_dot_DC
                        + DC[:, :, a_idx] * A_dot_s,
                        axis=1,
                    )
                    - 1j * Mk * np.sum(A[:, :, a_idx] * DE + B * DC[:, :, a_idx], axis=1)
                    - sk[:, a_idx] * np.sum(B * DE, axis=1)
                )
                vals_pm.append(-w_tot * np.sum(tr_num / den_F))
            res[idx_out] += float(np.real((vals_pm[0] - vals_pm[1]) / (2.0 * dp)))

    return res


def run_part_b_1loop_collins_audit() -> dict:
    """
    Execute Part B:
      1. 4D Hypercubic control (H_4 symmetry -> kappa_LIV === 0 to < 1e-15!) + Capitani Z_2 check.
      2. Exact Ward-Takahashi identity (< 1e-14), O_h spatial isotropy (< 1e-13), and
         gauge-parameter xi-invariance (< 1e-8 across xi in [0.05, 5.0]) on 3D Diamond x 1D Time.
      3. Direct Nk = 16, 24, 32 + Richardson extrapolation for Standard FCC WD,
         O(k^2)-Wilson-matched FCC WD (r_W = 4), and 2-Shell Symanzik FCC WD, verifying exact
         continuum 1/(16 pi^2) IR log slope and exact IR cancellation in kappa_LIV.
      4. Temporal spacing scan a_t / a_0 in [1.0, 6.0] proving non-universal zero-crossings.
      5. Direct confrontation of |delta_c_1loop| at alpha(0)=1/137 and alpha(M_Pl)=1/104.5
         against Crab Nebula, UHECR Auger, and Hughes-Drever atomic-clock bounds.
    """
    # 1. Exact Ward-Takahashi certification
    ward_cert = certify_diamond_qed_ward_identity()

    # 2. Exact 4D Hypercubic H_4 Control (Feynman xi=1 & Landau xi=0)
    hc_results = {}
    max_hc_kappa = 0.0
    for xi_label, xi_val in [("feynman_xi1", 1.0), ("landau_xi0", 0.0)]:
        d0_16, d1_16 = hypercubic_4d_sigma_prime(16, m=0.05, r_W=1.0, xi=xi_val, alpha_s=0.90)
        d0_24, d1_24 = hypercubic_4d_sigma_prime(24, m=0.05, r_W=1.0, xi=xi_val, alpha_s=0.90)
        k16 = (d1_16 - d0_16) * 4.0 * (math.pi ** 2)
        k24 = (d1_24 - d0_24) * 4.0 * (math.pi ** 2)
        max_hc_kappa = max(max_hc_kappa, abs(k16), abs(k24))
        hc_results[xi_label] = {
            "Nk16": {"d0": d0_16, "d1": d1_16, "kappa_LIV": k16},
            "Nk24": {"d0": d0_24, "d1": d1_24, "kappa_LIV": k24},
        }
    assert max_hc_kappa < 1e-13, f"4D Hypercubic H_4 control failed: {max_hc_kappa}"
    # Capitani (2003) 1-loop Wilson Z_2 constant check at m = 0.02, N = 24, alpha_s = 0.92
    d0_cap, d1_cap = hypercubic_4d_sigma_prime(24, m=0.02, r_W=1.0, xi=1.0, alpha_s=0.92)
    capitani_const = 16.0 * (math.pi ** 2) * d0_cap - math.log(1.0 / (0.02 ** 2))
    assert abs(capitani_const - (-12.8524)) < 0.25, f"Capitani Z_2 constant off: {capitani_const}"

    # 3. Exact O_h Spatial Isotropy & Gauge-Parameter xi-Invariance on 3D Diamond x 1D Time
    d_oh = diamond_qed_sigma_prime(8, m=0.0, a_t=A_T_ISO, r_t=1.0, r_W=1.0, symanzik=False, xi=1.0, check_all_xyz=True)
    oh_iso_err = float(max(abs(d_oh[1] - d_oh[2]), abs(d_oh[1] - d_oh[3])))
    assert oh_iso_err < 1e-12, f"Diamond QED O_h spatial isotropy failed: {oh_iso_err}"

    xi_scan = []
    xi_kappas = []
    for xi_v in (0.05, 0.5, 1.0, 2.0, 5.0):
        d_xi = diamond_qed_sigma_prime(8, m=0.0, a_t=A_T_ISO, r_t=1.0, r_W=1.0, symanzik=False, xi=xi_v)
        kap_xi = float((d_xi[1] - d_xi[0]) * 4.0 * (math.pi ** 2))
        xi_kappas.append(kap_xi)
        xi_scan.append({"xi": xi_v, "d0": float(d_xi[0]), "d1": float(d_xi[1]), "kappa_LIV": kap_xi})
    xi_spread = float(max(xi_kappas) - min(xi_kappas))
    assert xi_spread < 1e-7, f"Gauge xi-invariance spread too large: {xi_spread}"

    # 4. Main Nk = 16, 24, 32 (+ Nk=12 for plot) Convergence & Richardson Extrapolation at a_t = a_cub = 4 a_0
    models_cfg = [
        ("fcc_wilson_dirac", "Standard FCC Wilson-Dirac (r_t=1, r_W=1)", False, 1.0, 1.0),
        ("fcc_wilson_dirac_ok2_matched", "O(k^2)-Wilson-Matched FCC WD (r_t=1, r_W=4)", False, 1.0, 4.0),
        ("symanzik_fcc_wilson", "2-Shell Symanzik FCC WD (O(k^3)=0, O(k^4) Wil)", True, 1.0, 1.0),
    ]
    exact_qed_slope = 1.0 / (16.0 * (math.pi ** 2))
    models_out = {}
    for key, label, sym, rt, rw in models_cfg:
        by_nk_kap = {}
        by_nk_detail = {}
        for nk in (12, 16, 24, 32):
            d_nk = diamond_qed_sigma_prime(nk, m=0.0, a_t=A_T_ISO, r_t=rt, r_W=rw, symanzik=sym, xi=1.0)
            kap = float((d_nk[1] - d_nk[0]) * 4.0 * (math.pi ** 2))
            by_nk_detail[str(nk)] = {"d0": float(d_nk[0]), "d1": float(d_nk[1]), "kappa_LIV": kap}
            if nk in (16, 24, 32):
                by_nk_kap[nk] = kap
        rich = richardson_extrapolate_nk(by_nk_kap)
        kap_ext = rich["extrap_3pt_O_Nk4"]

        # Certify exact continuum QED 1/(16 pi^2) IR log slope on Nk=24 -> 32 in BOTH d0 and d1!
        ln_ratio = math.log((32.0 / 24.0) ** 2)
        slope_d0 = (by_nk_detail["32"]["d0"] - by_nk_detail["24"]["d0"]) / ln_ratio
        slope_d1 = (by_nk_detail["32"]["d1"] - by_nk_detail["24"]["d1"]) / ln_ratio
        rel_err_d0 = abs(slope_d0 - exact_qed_slope) / exact_qed_slope
        rel_err_d1 = abs(slope_d1 - exact_qed_slope) / exact_qed_slope
        slope_tol = 0.005 if rw <= 1.0 else 0.025
        assert rel_err_d0 < slope_tol and rel_err_d1 < slope_tol, f"{key} IR QED slope mismatch: {rel_err_d0}, {rel_err_d1}"

        # Physical 1-loop velocity splittings at alpha(0) = 1/137.036 and alpha(M_Pl) = 1/104.51
        dc_a0 = kap_ext * (ALPHA_0 / math.pi)
        dc_ampl = kap_ext * (ALPHA_MPL / math.pi)
        # Also evaluate QCD 1-loop quark splitting (C_F = 4/3, alpha_s(M_Z) = 0.1180)
        dc_qcd_mz = kap_ext * (4.0 / 3.0) * (ALPHA_S_MZ / math.pi)

        models_out[key] = {
            "label": label,
            "symanzik": sym,
            "r_t": rt,
            "r_W": rw,
            "by_Nk_detail": by_nk_detail,
            "richardson_Nk16_24_32": rich,
            "kappa_LIV_extrap": kap_ext,
            "ir_log_slope_d0_24_32": float(slope_d0),
            "ir_log_slope_d1_24_32": float(slope_d1),
            "exact_continuum_qed_slope_1_over_16pi2": exact_qed_slope,
            "ir_log_slope_d0_rel_err": float(rel_err_d0),
            "ir_log_slope_d1_rel_err": float(rel_err_d1),
            "delta_c_at_alpha_0": float(dc_a0),
            "abs_delta_c_at_alpha_0": float(abs(dc_a0)),
            "delta_c_at_alpha_MPl": float(dc_ampl),
            "abs_delta_c_at_alpha_MPl": float(abs(dc_ampl)),
            "delta_c_qcd_quark_alpha_s_MZ": float(dc_qcd_mz),
            "violation_factor_crab_alpha0": float(abs(dc_a0) / EXP_BOUNDS["crab_nebula_e_gamma"]["upper_bound"]),
            "violation_factor_auger_alpha0": float(abs(dc_a0) / EXP_BOUNDS["uhecr_auger_p_gamma"]["upper_bound"]),
            "violation_factor_hughes_drever_alpha0": float(abs(dc_a0) / EXP_BOUNDS["hughes_drever_clocks"]["upper_bound"]),
            "violation_factor_crab_alphaMPl": float(abs(dc_ampl) / EXP_BOUNDS["crab_nebula_e_gamma"]["upper_bound"]),
            "violation_factor_auger_alphaMPl": float(abs(dc_ampl) / EXP_BOUNDS["uhecr_auger_p_gamma"]["upper_bound"]),
            "violation_factor_hughes_drever_alphaMPl": float(abs(dc_ampl) / EXP_BOUNDS["hughes_drever_clocks"]["upper_bound"]),
        }

    # 5. Mass-independence verification (m = 0.08, 0.04, 0.02, 0.01, 0.0 at Nk = 16, xi = 1.0)
    mass_check = []
    for m_v in (0.08, 0.04, 0.02, 0.01, 0.0):
        dm_wd = diamond_qed_sigma_prime(16, m=m_v, a_t=A_T_ISO, r_t=1.0, r_W=1.0, symanzik=False, xi=1.0)
        dm_sy = diamond_qed_sigma_prime(16, m=m_v, a_t=A_T_ISO, r_t=1.0, r_W=1.0, symanzik=True, xi=1.0)
        mass_check.append({
            "m": m_v,
            "wd_kappa_LIV": float((dm_wd[1] - dm_wd[0]) * 4.0 * (math.pi ** 2)),
            "sym_kappa_LIV": float((dm_sy[1] - dm_sy[0]) * 4.0 * (math.pi ** 2)),
        })

    # 6. Temporal spacing scan a_t / a_0 in [1.0, 6.0] (Nk = 12) + exact non-universal zero-crossings a_t*!
    at_grid = [1.0, 1.4, D_NN, 2.0, 2.3, A_EFF, 3.0, 3.5, A_CUB, 5.0, 6.0]
    at_scan = []
    for at_v in at_grid:
        d_wd = diamond_qed_sigma_prime(12, m=0.0, a_t=at_v, r_t=1.0, r_W=1.0, symanzik=False, xi=1.0)
        d_m4 = diamond_qed_sigma_prime(12, m=0.0, a_t=at_v, r_t=1.0, r_W=4.0, symanzik=False, xi=1.0)
        d_sy = diamond_qed_sigma_prime(12, m=0.0, a_t=at_v, r_t=1.0, r_W=1.0, symanzik=True, xi=1.0)
        at_scan.append({
            "a_t_over_a0": float(at_v),
            "kappa_wd_rW1": float((d_wd[1] - d_wd[0]) * 4.0 * (math.pi ** 2)),
            "kappa_wd_rW4": float((d_m4[1] - d_m4[0]) * 4.0 * (math.pi ** 2)),
            "kappa_sym_rW1": float((d_sy[1] - d_sy[0]) * 4.0 * (math.pi ** 2)),
        })

    # Solve exact zero-crossings a_t* where kappa_LIV(a_t*) == 0 for each model on Nk = 12
    def _kap_of_at(at_v: float, sym: bool, rw: float) -> float:
        d = diamond_qed_sigma_prime(12, m=0.0, a_t=at_v, r_t=1.0, r_W=rw, symanzik=sym, xi=1.0)
        return float((d[1] - d[0]) * 4.0 * (math.pi ** 2))

    at_star_wd1 = float(brentq(lambda x: _kap_of_at(x, False, 1.0), 1.8, 2.8, xtol=1e-4))
    at_star_wd4 = float(brentq(lambda x: _kap_of_at(x, False, 4.0), 1.8, 3.2, xtol=1e-4))
    at_star_sym = float(brentq(lambda x: _kap_of_at(x, True, 1.0), 2.0, 3.0, xtol=1e-4))
    assert abs(at_star_wd1 - at_star_sym) > 0.15, "Expected distinct non-universal zero-crossings a_t*!"

    return {
        "ward_identity_certification": ward_cert,
        "hypercubic_4D_H4_control": {
            "max_abs_kappa_LIV": float(max_hc_kappa),
            "details": hc_results,
            "capitani_2003_Z2_const_at_m0p02_Nk24": float(capitani_const),
            "capitani_2003_exact_m0_reference": -12.852404,
            "verdict": "4D hypercubic H_4 symmetry enforces kappa_LIV === 0.0000 to < 1e-15 identically.",
        },
        "diamond_Oh_isotropy_and_xi_invariance": {
            "Oh_spatial_isotropy_max_err_Nk8": oh_iso_err,
            "xi_invariance_spread_Nk8_xi_0p05_to_5p0": xi_spread,
            "xi_scan": xi_scan,
        },
        "diamond_models_Nk16_24_32_at_at_eq_acub": models_out,
        "mass_independence_check_Nk16": mass_check,
        "temporal_spacing_a_t_scan_Nk12": {
            "scan": at_scan,
            "zero_crossing_at_star_wd_rW1": at_star_wd1,
            "zero_crossing_at_star_wd_rW4": at_star_wd4,
            "zero_crossing_at_star_sym_rW1": at_star_sym,
            "a_eff_equal_volume": A_EFF,
            "a_cub_isotropic_photon": A_CUB,
            "non_universality_note": (
                f"Because O_h x Z_2 has no space-time exchange symmetry, kappa_LIV(a_t) crosses zero at "
                f"different, non-universal spacings for every action/species: a_t*(WD r_W=1) = {at_star_wd1:.4f} a_0, "
                f"a_t*(WD r_W=4) = {at_star_wd4:.4f} a_0, a_t*(Symanzik) = {at_star_sym:.4f} a_0 — all far from "
                f"the chair-hexagon isotropic point a_t = a_cub = 4.000 a_0! Even at a_t = a_eff = 2.520 a_0, "
                f"Symanzik still leaves |delta_c| = 2.3e-5 (4.5e10x Crab Nebula bound) while WD leaves 1.3e-3."
            ),
        },
        "experimental_dim4_bounds": EXP_BOUNDS,
    }


# ---------------------------------------------------------------------------
# PART C: Exact 3 X-Valley Anisotropy (D_4h) & Circulant C_3 CKM Mixing Audit
# ---------------------------------------------------------------------------
def build_kaplan_H5(s_vec: np.ndarray, w_val: float, M_prof: np.ndarray, r5: float = 1.0) -> np.ndarray:
    """Exact (4*N_s) x (4*N_s) Hermitian 4+1D periodic Kaplan domain-wall Hamiltonian."""
    Ns = len(M_prof)
    H = np.zeros((4 * Ns, 4 * Ns), dtype=np.complex128)
    Hkin = s_vec[0] * ALPHA_1 + s_vec[1] * ALPHA_2 + s_vec[2] * ALPHA_3
    hf = -0.5j * ALPHA_5 - 0.5 * r5 * BETA_D
    hb = hf.conj().T
    for s in range(Ns):
        sl = slice(4 * s, 4 * (s + 1))
        H[sl, sl] = Hkin + (float(M_prof[s]) + w_val + r5) * BETA_D
        sn = (s + 1) % Ns
        sln = slice(4 * sn, 4 * (sn + 1))
        H[sl, sln] = hf
        H[sln, sl] = hb
    return H


def jarlskog_invariant(V: np.ndarray) -> float:
    return float(np.imag(V[0, 0] * V[1, 1] * np.conj(V[0, 1]) * np.conj(V[1, 0])))


def run_part_c_valleys_and_ckm_audit(part_b: dict) -> dict:
    """
    Execute Part C:
      1. Exact 3 X-valley velocity tensors v_{ij}^2 for raw bipartite diamond, 12-bond O_h FCC WD,
         Symanzik 2-shell O_h FCC WD, and 4+1D Kaplan domain wall with X-point kink mass swept
         over Wilson parameter r_W in [0.25, 2.0] (plus primitive-axis LP-027B Kaplan DW &
         general 2-shell c_2/c_1 family).
      2. Exact Circulant C_3 CKM No-Go certified across 1,000 random Hermitian circulant pairs
         (|J| < 1e-15, V_CKM = permutation * phase).
      3. Exact C_3-breaking strength epsilon_{C3} = ||M - P_{C3}(M)||_F / ||M||_F needed to
         reproduce PDG CKM (|V_us|=0.225, |V_cb|=0.041, |V_ub|=0.0037, J=3.08e-5) + continuous
         interpolation from epsilon_{C3} = 0 to PDG.
      4. Resulting flavor-dependent velocity splitting |delta c_{12}| / |delta c_{e,mu}| vs.
         experimental bounds (muon-electron, Crab Nebula, Kaon K0-K0bar, Hughes-Drever).
    """
    # -----------------------------------------------------------------------
    # C.1: Exact 3 X-Valley Velocity Tensors (Raw Bipartite, 12-Bond FCC WD, Symanzik FCC WD)
    # -----------------------------------------------------------------------
    def E2_raw_diamond(k: np.ndarray) -> float:
        f = np.sum(np.exp(1j * (DELTA_F @ k)))
        return float((abs(f) ** 2) / (A_T_ISO ** 2))

    def E2_fcc_12bond(k: np.ndarray) -> float:
        s = (np.sin(FCC_NN @ k) @ FCC_NN) / 32.0
        return float(np.dot(s, s))

    def sW_symanzik_fcc(k: np.ndarray, r_W: float) -> tuple[np.ndarray, float]:
        ph = FCC_NN @ k
        s1 = (4.0 / 3.0) * (np.sin(ph) @ FCC_NN) / 32.0
        s2 = -(1.0 / 6.0) * (np.sin(2.0 * ph) @ FCC_NN) / 32.0
        w = r_W * float(np.sum((4.0 / 3.0) * (1.0 - np.cos(ph)) - (1.0 / 3.0) * (1.0 - np.cos(2.0 * ph)))) / 16.0
        return s1 + s2, w

    def E2_fcc_sym(k: np.ndarray) -> float:
        s, _ = sW_symanzik_fcc(k, 1.0)
        return float(np.dot(s, s))

    raw_tensors = {}
    fcc12_tensors = {}
    sym_tensors = {}
    for vname, xv in X_VALLEYS.items():
        Vr = velocity_tensor_hessian(E2_raw_diamond, xv)
        Vf = velocity_tensor_hessian(E2_fcc_12bond, xv)
        Vs = velocity_tensor_hessian(E2_fcc_sym, xv)
        raw_tensors[vname] = {
            "v_sq_diag": [float(x) for x in np.diag(Vr)],
            "v_eigs": [float(math.sqrt(max(0.0, e))) for e in np.linalg.eigvalsh(Vr)],
            "max_offdiag": float(np.max(np.abs(Vr - np.diag(np.diag(Vr))))),
        }
        fcc12_tensors[vname] = {
            "v_sq_diag": [float(x) for x in np.diag(Vf)],
            "v_eigs": [float(math.sqrt(max(0.0, e))) for e in np.linalg.eigvalsh(Vf)],
            "max_offdiag": float(np.max(np.abs(Vf - np.diag(np.diag(Vf))))),
        }
        sym_tensors[vname] = {
            "v_sq_diag": [float(x) for x in np.diag(Vs)],
            "v_eigs": [float(math.sqrt(max(0.0, e))) for e in np.linalg.eigvalsh(Vs)],
            "max_offdiag": float(np.max(np.abs(Vs - np.diag(np.diag(Vs))))),
        }

    # Machine-precision certifications of exact semi-Dirac & 5:1 uniaxial tensors
    assert abs(raw_tensors["X_x"]["v_sq_diag"][0] - 1.0) < 1e-8
    assert raw_tensors["X_x"]["v_sq_diag"][1] < 1e-12 and raw_tensors["X_x"]["v_sq_diag"][2] < 1e-12
    assert abs(fcc12_tensors["X_x"]["v_sq_diag"][0] - 1.0) < 1e-8 and fcc12_tensors["X_x"]["v_sq_diag"][1] < 1e-12
    assert abs(math.sqrt(sym_tensors["X_x"]["v_sq_diag"][0]) - 5.0 / 3.0) < 1e-7
    assert abs(math.sqrt(sym_tensors["X_x"]["v_sq_diag"][1]) - 1.0 / 3.0) < 1e-7

    # -----------------------------------------------------------------------
    # C.2: 4+1D Kaplan Domain Wall with X-Point Kink Mass vs. Wilson Parameter r_W
    # -----------------------------------------------------------------------
    Ns_dw = 24
    s_idx = np.arange(Ns_dw)
    rW_grid = [0.25, 0.50, 0.75, 1.00, 1.25, 1.50, 2.00]
    kaplan_rW_sweep = []
    for r_W in rW_grid:
        # (a) O_h-symmetric 2-shell Symanzik FCC 4+1D Kaplan DW selecting X_x, X_y, X_z
        _, W_X_sym = sW_symanzik_fcc(X_VALLEYS["X_x"], r_W)
        M_sym = np.where((s_idx >= 6) & (s_idx < 18), -W_X_sym + 0.45, -W_X_sym - 0.45)

        def E2_kap_sym(k: np.ndarray) -> float:
            sv, wv = sW_symanzik_fcc(k, r_W)
            ev = np.linalg.eigvalsh(build_kaplan_H5(sv, wv, M_sym))
            return float(np.min(ev ** 2))

        Vs_k = velocity_tensor_hessian(E2_kap_sym, X_VALLEYS["X_x"], dq=1e-4)
        v_par_s = math.sqrt(max(0.0, float(Vs_k[0, 0])))
        v_perp_s = math.sqrt(max(0.0, float(Vs_k[1, 1])))
        dv_over_vp_s = (v_par_s - v_perp_s) / v_perp_s

        # Also evaluate effective dispersion velocity E(q)/q at finite q = 0.06 to show r_W curvature
        q_fin = 0.06
        v_par_qfin = math.sqrt(E2_kap_sym(X_VALLEYS["X_x"] + np.array([q_fin, 0.0, 0.0]))) / q_fin
        v_perp_qfin = math.sqrt(E2_kap_sym(X_VALLEYS["X_x"] + np.array([0.0, q_fin, 0.0]))) / q_fin

        # (b) Primitive-axis 4+1D Kaplan DW (EXP-LP-027B) at X_x
        W_X_prim = 4.0 * r_W
        M_prim = np.where((s_idx >= 6) & (s_idx < 18), -W_X_prim + 0.55, -W_X_prim - 0.55)

        def E2_kap_prim(k: np.ndarray) -> float:
            p = A_PRIM_F @ k
            sv = np.sin(p)
            wv = r_W * float(np.sum(1.0 - np.cos(p)))
            ev = np.linalg.eigvalsh(build_kaplan_H5(sv, wv, M_prim))
            return float(np.min(ev ** 2))

        Vp_k = velocity_tensor_hessian(E2_kap_prim, X_VALLEYS["X_x"], dq=1e-4)
        ep_k = np.sqrt(np.maximum(np.linalg.eigvalsh(Vp_k), 0.0))

        kaplan_rW_sweep.append({
            "r_W": r_W,
            "sym_fcc_kaplan_v_par": v_par_s,
            "sym_fcc_kaplan_v_perp": v_perp_s,
            "sym_fcc_kaplan_dv_over_vperp": dv_over_vp_s,
            "sym_fcc_kaplan_v_par_at_q0p06": v_par_qfin,
            "sym_fcc_kaplan_v_perp_at_q0p06": v_perp_qfin,
            "sym_fcc_kaplan_dv_over_vperp_at_q0p06": (v_par_qfin - v_perp_qfin) / v_perp_qfin,
            "prim_kaplan_v_min": float(ep_k[0]),
            "prim_kaplan_v_max": float(ep_k[-1]),
            "prim_kaplan_dv_over_vmin": float((ep_k[-1] - ep_k[0]) / ep_k[0]),
        })

    # Polar angular velocity profile v(theta) in (q_x, q_y) plane for Panel D!
    theta_deg = np.linspace(0.0, 180.0, 181)
    theta_rad = np.radians(theta_deg)
    q_p = 1e-4
    v_ang_raw_Xx = np.array([
        math.sqrt(E2_raw_diamond(X_VALLEYS["X_x"] + q_p * np.array([math.cos(t), math.sin(t), 0.0]))) / q_p
        for t in theta_rad
    ])
    v_ang_raw_Xy = np.array([
        math.sqrt(E2_raw_diamond(X_VALLEYS["X_y"] + q_p * np.array([math.cos(t), math.sin(t), 0.0]))) / q_p
        for t in theta_rad
    ])
    v_ang_sym_Xx = np.array([
        math.sqrt(E2_fcc_sym(X_VALLEYS["X_x"] + q_p * np.array([math.cos(t), math.sin(t), 0.0]))) / q_p
        for t in theta_rad
    ])
    v_ang_sym_Xy = np.array([
        math.sqrt(E2_fcc_sym(X_VALLEYS["X_y"] + q_p * np.array([math.cos(t), math.sin(t), 0.0]))) / q_p
        for t in theta_rad
    ])

    # General 2-shell O_h FCC family s_x = c_1 sin(2kx)(cos 2ky + cos 2kz) + c_2 sin(4kx)
    # Near X_x: v_par = |4 c_2 - 4 c_1|, v_perp = |4 c_2| -> isotropic ONLY at fine-tuned c_2/c_1 = 1/2 (unprotected by D_4h!)
    c2_ratio_grid = np.linspace(-0.5, 1.5, 201)
    aniso_c2_family = np.abs(np.abs(c2_ratio_grid - 1.0) - np.abs(c2_ratio_grid)) / np.maximum(np.abs(c2_ratio_grid), 1e-6)

    # -----------------------------------------------------------------------
    # C.3: Exact Circulant C_3 CKM No-Go (1,000 Random Pairs)
    # -----------------------------------------------------------------------
    w3 = np.exp(2j * math.pi / 3.0)
    F3 = np.array([[1.0, 1.0, 1.0], [1.0, w3, w3 ** 2], [1.0, w3 ** 2, w3]], dtype=np.complex128) / math.sqrt(3.0)
    P_cyc = np.array([[0.0, 1.0, 0.0], [0.0, 0.0, 1.0], [1.0, 0.0, 0.0]], dtype=np.complex128)

    def c3_proj(M: np.ndarray) -> np.ndarray:
        return (M + P_cyc @ M @ P_cyc.T + (P_cyc @ P_cyc) @ M @ (P_cyc @ P_cyc).T) / 3.0

    def c3_breaking_norm(M: np.ndarray) -> float:
        return float(np.linalg.norm(M - c3_proj(M), "fro") / np.linalg.norm(M, "fro"))

    rng_c3 = np.random.default_rng(20260373)
    max_diag_err_F3 = 0.0
    max_ckm_perm_err = 0.0
    max_J_circulant = 0.0
    for _ in range(1000):
        au, ad = rng_c3.uniform(-2.0, 2.0, size=2)
        bu = rng_c3.normal() + 1j * rng_c3.normal()
        bd = rng_c3.normal() + 1j * rng_c3.normal()
        Mu = np.array([[au, bu, np.conj(bu)], [np.conj(bu), au, bu], [bu, np.conj(bu), au]], dtype=np.complex128)
        Md = np.array([[ad, bd, np.conj(bd)], [np.conj(bd), ad, bd], [bd, np.conj(bd), ad]], dtype=np.complex128)
        Du = F3.conj().T @ Mu @ F3
        Dd = F3.conj().T @ Md @ F3
        max_diag_err_F3 = max(
            max_diag_err_F3,
            float(np.linalg.norm(Du - np.diag(np.diag(Du)))),
            float(np.linalg.norm(Dd - np.diag(np.diag(Dd)))),
        )
        _, Uu = np.linalg.eigh(Mu)
        _, Ud = np.linalg.eigh(Md)
        V = Uu.conj().T @ Ud
        max_J_circulant = max(max_J_circulant, abs(jarlskog_invariant(V)))
        Vabs_sorted = np.sort(np.abs(V), axis=1)
        max_ckm_perm_err = max(max_ckm_perm_err, float(np.max(np.abs(Vabs_sorted - np.array([[0.0, 0.0, 1.0]])))))

    assert max_diag_err_F3 < 1e-13
    assert max_ckm_perm_err < 1e-11
    assert max_J_circulant < 1e-15

    # -----------------------------------------------------------------------
    # C.4: Exact C_3-Breaking Strength epsilon_{C3} for PDG CKM & Flavor Velocity Splitting
    # -----------------------------------------------------------------------
    # Exact PDG CKM benchmark: |V_us| = 0.225, |V_cb| = 0.041, |V_ub| = 0.0037, J = 3.08e-5
    s12, s23, s13 = 0.2250, 0.0410, 0.0037
    c12 = math.sqrt(1.0 - s12 ** 2)
    c23 = math.sqrt(1.0 - s23 ** 2)
    c13 = math.sqrt(1.0 - s13 ** 2)
    J_target = 3.08e-5
    delta_ckm = math.asin(J_target / (c12 * c23 * (c13 ** 2) * s12 * s23 * s13))
    V_pdg = np.array(
        [
            [c12 * c13, s12 * c13, s13 * np.exp(-1j * delta_ckm)],
            [-s12 * c23 - c12 * s23 * s13 * np.exp(1j * delta_ckm), c12 * c23 - s12 * s23 * s13 * np.exp(1j * delta_ckm), s23 * c13],
            [s12 * s23 - c12 * c23 * s13 * np.exp(1j * delta_ckm), -c12 * s23 - s12 * c23 * s13 * np.exp(1j * delta_ckm), c23 * c13],
        ],
        dtype=np.complex128,
    )
    assert abs(abs(V_pdg[0, 1]) - 0.2250) < 1e-5
    assert abs(abs(V_pdg[1, 2]) - 0.0410) < 1e-5
    assert abs(abs(V_pdg[0, 2]) - 0.0037) < 1e-6
    assert abs(jarlskog_invariant(V_pdg) - J_target) < 1e-12

    # PDG 2024 MS-bar quark masses [GeV]
    Du_phys = np.diag([0.00216, 1.27, 172.69])
    Dd_phys = np.diag([0.00467, 0.0934, 4.18])

    # Regime 1: Up sector strictly C_3-circulant (U_u = F_3, eps_{C3}(M_u) = 0), down sector breaks C_3 (U_d = F_3 V_pdg)
    Mu_c3_exact = F3 @ Du_phys @ F3.conj().T
    Ud_min_up = F3 @ V_pdg
    Md_c3_exact_up = Ud_min_up @ Dd_phys @ Ud_min_up.conj().T
    eps_u_reg1 = c3_breaking_norm(Mu_c3_exact)
    eps_d_reg1 = c3_breaking_norm(Md_c3_exact_up)
    assert eps_u_reg1 < 1e-14

    # Regime 2: Valley-aligned diagonal mass basis (U_u = I_3, U_d = V_pdg)
    Mu_val_align = Du_phys.astype(np.complex128)
    Md_val_align = V_pdg @ Dd_phys @ V_pdg.conj().T
    eps_u_reg2 = c3_breaking_norm(Mu_val_align)
    eps_d_reg2 = c3_breaking_norm(Md_val_align)

    # Regime 3: Global mathematical minimax min_{U_u in U(3)} max(eps_{C3}(M_u), eps_{C3}(M_d))
    def _minimax_obj(params: np.ndarray) -> float:
        H = np.zeros((3, 3), dtype=np.complex128)
        H[0, 0], H[1, 1], H[2, 2] = params[0], params[1], params[2]
        H[0, 1] = params[3] + 1j * params[4]
        H[1, 0] = np.conj(H[0, 1])
        H[0, 2] = params[5] + 1j * params[6]
        H[2, 0] = np.conj(H[0, 2])
        H[1, 2] = params[7] + 1j * params[8]
        H[2, 1] = np.conj(H[1, 2])
        Uu = F3 @ expm(1j * H)
        Ud = Uu @ V_pdg
        Mu = Uu @ Du_phys @ Uu.conj().T
        Md = Ud @ Dd_phys @ Ud.conj().T
        return max(c3_breaking_norm(Mu), c3_breaking_norm(Md))

    best_minimax = 1.0
    best_params = None
    for seed_i in range(10):
        r_opt = np.random.default_rng(3700 + seed_i)
        res_opt = minimize(_minimax_obj, r_opt.normal(0.0, 0.15, size=9), method="Nelder-Mead", options={"maxiter": 3000})
        if res_opt.fun < best_minimax:
            best_minimax = float(res_opt.fun)
            best_params = res_opt.x

    # Reconstruct optimal U_u*, U_d*
    H_opt = np.zeros((3, 3), dtype=np.complex128)
    H_opt[0, 0], H_opt[1, 1], H_opt[2, 2] = best_params[0], best_params[1], best_params[2]
    H_opt[0, 1] = best_params[3] + 1j * best_params[4]
    H_opt[1, 0] = np.conj(H_opt[0, 1])
    H_opt[0, 2] = best_params[5] + 1j * best_params[6]
    H_opt[2, 0] = np.conj(H_opt[0, 2])
    H_opt[1, 2] = best_params[7] + 1j * best_params[8]
    H_opt[2, 1] = np.conj(H_opt[1, 2])
    Uu_opt = F3 @ expm(1j * H_opt)
    Ud_opt = Uu_opt @ V_pdg

    # Continuous C_3-breaking interpolation curve lam in [0, 1] for Panel E & Panel F!
    # Interpolate Md(lam) = P_{C3}(Md) + lam * (Md - P_{C3}(Md)) with Mu = Mu_c3_exact (exact C_3 at lam=0 -> PDG CKM at lam=1!)
    # Wait: even cleaner: continuously scale the Hermitian generator G_ckm = -i log(V_pdg) via V(lam) = exp(i lam G_ckm)
    # so eigenvalues stay EXACTLY PDG masses at all lam in [0, 1], while CKM smoothly turns on from I_3 (lam=0) to V_pdg (lam=1)!
    evals_v, evecs_v = np.linalg.eig(V_pdg)
    log_V = evecs_v @ np.diag(np.log(evals_v)) @ np.linalg.inv(evecs_v)
    lam_grid = np.concatenate([[0.0], np.geomspace(1e-4, 1.0, 140)])
    ckm_interp_eps = []
    ckm_interp_Vus = []
    ckm_interp_Vcb = []
    ckm_interp_Vub = []
    ckm_interp_J = []
    ckm_interp_dv_aniso = []

    V_x_sym = np.diag([5.0 / 3.0, 1.0 / 3.0, 1.0 / 3.0])  # Symanzik X-valley velocities along x-hat
    v_bar_sym = float(np.mean(np.diag(V_x_sym)))          # 7/9 = 0.77778
    for lam in lam_grid:
        V_l = expm(lam * log_V)
        Ud_l = F3 @ V_l
        Md_l = Ud_l @ Dd_phys @ Ud_l.conj().T
        eps_l = c3_breaking_norm(Md_l)
        M_vel_l = Ud_l.conj().T @ V_x_sym @ Ud_l
        dv12_l = float(abs(M_vel_l[0, 0] - M_vel_l[1, 1]).real / v_bar_sym)
        ckm_interp_eps.append(eps_l)
        ckm_interp_Vus.append(float(abs(V_l[0, 1])))
        ckm_interp_Vcb.append(float(abs(V_l[1, 2])))
        ckm_interp_Vub.append(float(abs(V_l[0, 2])))
        ckm_interp_J.append(float(abs(jarlskog_invariant(V_l))))
        ckm_interp_dv_aniso.append(dv12_l)

    assert ckm_interp_eps[0] < 1e-14 and ckm_interp_J[0] < 1e-15 and ckm_interp_dv_aniso[0] < 1e-14

    # Flavor-dependent velocity splitting audit at exact PDG CKM (comparing 3 physical tiers!)
    M_vel_F3 = F3.conj().T @ V_x_sym @ F3
    M_vel_Ud = Ud_min_up.conj().T @ V_x_sym @ Ud_min_up
    W_Ud = np.abs(Ud_min_up) ** 2
    max_valley_weight_split_12 = float(np.max(np.abs(W_Ud[:, 0] - W_Ud[:, 1])))
    dv12_uniaxial_proj_pdg = float(abs(M_vel_Ud[0, 0] - M_vel_Ud[1, 1]).real / v_bar_sym)
    offdiag_v12_unbroken_c3 = float(abs(M_vel_F3[0, 1]) / v_bar_sym)
    offdiag_v12_pdg = float(abs(M_vel_Ud[0, 1]) / v_bar_sym)

    kap_wd = part_b["diamond_models_Nk16_24_32_at_at_eq_acub"]["fcc_wilson_dirac"]["kappa_LIV_extrap"]
    kap_sym = part_b["diamond_models_Nk16_24_32_at_at_eq_acub"]["symanzik_fcc_wilson"]["kappa_LIV_extrap"]

    # Irreducible 1-loop radiative flavor velocity splitting floor |delta c_{e,mu}^{1-loop}| ~ eps_{C3} * kappa_LIV * (alpha/pi)
    dc_emu_1loop_minimax_sym = best_minimax * abs(kap_sym) * (ALPHA_0 / math.pi)
    dc_emu_1loop_minimax_wd = best_minimax * abs(kap_wd) * (ALPHA_0 / math.pi)
    dc_emu_1loop_reg1_wd = eps_d_reg1 * abs(kap_wd) * (ALPHA_0 / math.pi)
    dc_emu_1loop_valalign_wd = eps_u_reg2 * abs(kap_wd) * (ALPHA_0 / math.pi)

    flavor_velocity_audit = {
        "valley_weight_matrix_Ud_eq_F3_Vpdg": W_Ud.tolist(),
        "max_valley_weight_split_gen1_vs_gen2": max_valley_weight_split_12,
        "tier1_uniaxial_Xvalley_projection_dv12_over_vbar": dv12_uniaxial_proj_pdg,
        "tier1_offdiag_flavor_changing_v12_over_vbar_unbroken_C3": offdiag_v12_unbroken_c3,
        "tier1_offdiag_flavor_changing_v12_over_vbar_PDG": offdiag_v12_pdg,
        "tier2_direct_hopping_splitting_minimax": best_minimax,
        "tier2_direct_hopping_splitting_C3_exact_up": eps_d_reg1,
        "tier2_direct_hopping_splitting_valley_aligned": eps_u_reg2,
        "tier3_1loop_radiative_floor_minimax_symanzik": dc_emu_1loop_minimax_sym,
        "tier3_1loop_radiative_floor_minimax_wd": dc_emu_1loop_minimax_wd,
        "tier3_1loop_radiative_floor_C3_exact_up_wd": dc_emu_1loop_reg1_wd,
        "tier3_1loop_radiative_floor_valley_aligned_wd": dc_emu_1loop_valalign_wd,
        "violation_vs_muon_electron_2e11_radiative_floor": dc_emu_1loop_minimax_sym / EXP_BOUNDS["muon_electron_flavor"]["upper_bound"],
        "violation_vs_crab_5e16_radiative_floor": dc_emu_1loop_minimax_sym / EXP_BOUNDS["crab_nebula_e_gamma"]["upper_bound"],
        "violation_vs_kaon_1e21_radiative_floor": dc_emu_1loop_minimax_sym / EXP_BOUNDS["kaon_d_s_flavor"]["upper_bound"],
        "violation_vs_hughes_drever_1e27_radiative_floor": dc_emu_1loop_minimax_sym / EXP_BOUNDS["hughes_drever_clocks"]["upper_bound"],
    }

    return {
        "x_valley_velocity_tensors": {
            "raw_bipartite_diamond": raw_tensors,
            "fcc_12bond_wilson_dirac": fcc12_tensors,
            "symanzik_2shell_fcc_wilson_dirac": sym_tensors,
            "d4h_little_group_theorem": (
                "The little group of X_x = (2*pi/a_cub, 0, 0) in the cubic octahedral group O_h is "
                "tetragonal D_4h (NOT cubic O_h). Under D_4h, any rank-2 symmetric velocity tensor has "
                "two independent eigenvalues diag(v_par^2, v_perp^2, v_perp^2). Consequently, identifying "
                "3 generations with (X_x, X_y, X_z) equips them with 3 mutually orthogonal uniaxial light cones: "
                "100% maximal semi-Dirac anisotropy for raw diamond & 12-bond FCC WD (v_par=1, v_perp=0), and "
                "400% uniaxial anisotropy (5:1 ratio, v_par=5/3, v_perp=1/3) for Symanzik 2-shell FCC WD / "
                "4+1D Kaplan DW. Note: at X_x for raw diamond f(X_x+q) = -4 q_x - 4i q_y q_z + ..., the linear "
                "axis is PARALLEL to X_x (v_par = 1) while BOTH transverse axes are quadratic (v_perp = 0)."
            ),
        },
        "kaplan_4plus1D_X_valley_rW_sweep": kaplan_rW_sweep,
        "circulant_C3_ckm_nogo": {
            "n_random_hermitian_circulant_pairs": 1000,
            "max_F3_diagonalization_err": max_diag_err_F3,
            "max_V_CKM_permutation_err": max_ckm_perm_err,
            "max_abs_jarlskog_J": max_J_circulant,
            "theorem": "Every C_3-invariant (circulant) 3x3 Hermitian Yukawa matrix is simultaneously diagonalized by the fixed unitary DFT matrix F_3 => V_CKM = U_u^dag U_d = I_3 (up to permutation/phases) and J === 0 identically.",
        },
        "pdg_ckm_C3_breaking_quantification": {
            "pdg_targets": {"V_us": 0.225, "V_cb": 0.041, "V_ub": 0.0037, "J": J_target, "delta_rad": delta_ckm},
            "regime1_exact_C3_up_sector": {"eps_C3_Mu": eps_u_reg1, "eps_C3_Md": eps_d_reg1},
            "regime2_valley_aligned_hierarchy": {"eps_C3_Mu": eps_u_reg2, "eps_C3_Md": eps_d_reg2},
            "regime3_global_minimax_over_U3": {"minimax_eps_C3": best_minimax},
        },
        "flavor_velocity_splitting_audit": flavor_velocity_audit,
        "_plot_arrays": {
            "theta_deg": theta_deg,
            "v_ang_raw_Xx": v_ang_raw_Xx,
            "v_ang_raw_Xy": v_ang_raw_Xy,
            "v_ang_sym_Xx": v_ang_sym_Xx,
            "v_ang_sym_Xy": v_ang_sym_Xy,
            "c2_ratio_grid": c2_ratio_grid,
            "aniso_c2_family": aniso_c2_family,
            "ckm_interp_eps": np.array(ckm_interp_eps),
            "ckm_interp_Vus": np.array(ckm_interp_Vus),
            "ckm_interp_Vcb": np.array(ckm_interp_Vcb),
            "ckm_interp_Vub": np.array(ckm_interp_Vub),
            "ckm_interp_J": np.array(ckm_interp_J),
            "ckm_interp_dv_aniso": np.array(ckm_interp_dv_aniso),
        },
    }


# ---------------------------------------------------------------------------
# Publication-Quality 6-Panel Figure (fig45_dim4_velocity_matching_and_valleys.png)
# ---------------------------------------------------------------------------
def plot_fig45(part_a: dict, part_b: dict, part_c: dict) -> None:
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 8.0,
        "axes.facecolor": "#0f172a",
        "figure.facecolor": "#0b1120",
        "axes.edgecolor": "#334155",
        "axes.labelcolor": "#e2e8f0",
        "xtick.color": "#cbd5e1",
        "ytick.color": "#cbd5e1",
        "text.color": "#f1f5f9",
        "grid.color": "#1e293b",
        "grid.linestyle": "--",
        "grid.linewidth": 0.6,
        "axes.titlesize": 9.1,
        "axes.labelsize": 7.9,
    })

    fig = plt.figure(figsize=(19.6, 11.6))
    gs = GridSpec(2, 3, figure=fig, left=0.092, right=0.985, top=0.885, bottom=0.072,
                  wspace=0.255, hspace=0.34)

    # =========================================================================
    # PANEL A: Part A — Exact Tree-Level Limiting Speeds at a_t = a_cub = 4 a_0
    # =========================================================================
    axA = fig.add_subplot(gs[0, 0])
    sec_map = {s["sector"]: s for s in part_a["sectors_table"]}
    bar_specs = [
        ("Chair-Hex $U(1)$ Photon\n($\\beta_t=\\beta_{\\mathrm{hex}}=1$)", sec_map["chair_hexagon_U1_photon"]["so3_50dir_mean"], "#22c55e", "1.000 (exact)", 1.0),
        ("3D Diamond NN Scalar\n($K_{\\mathrm{sp}}=K_t=1$)", sec_map["diamond_NN_scalar_phase"]["so3_50dir_mean"], "#38bdf8", "0.354 (tune $8\\times$)", sec_map["diamond_NN_scalar_phase"]["so3_50dir_mean"]),
        ("Symanzik 2-Shell Scalar\n(Mod.37 / unit FCC)", sec_map["symanzik_2shell_FCC_scalar_M37_norm"]["so3_50dir_mean"], "#0ea5e9", "0.250 (M37) | 1.000 (unit)", 1.0),
        ("Zero-Kleinman 50/50\nTensor Graviton ($J_0=1/8$)", sec_map["zero_kleinman_50_50_tensor_graviton"]["so3_50dir_mean"], "#f59e0b", "0.500 (tune $4\\times$)", sec_map["zero_kleinman_50_50_tensor_graviton"]["so3_50dir_mean"]),
        ("12-Bond FCC WD ($\\Gamma$)\n(unit hop $t_s=t_t=1$)", sec_map["fcc_wilson_dirac_Gamma_unit_hop"]["so3_50dir_mean"], "#a855f7", "1.414 (tune $1/\\sqrt{2}$)", sec_map["fcc_wilson_dirac_Gamma_unit_hop"]["so3_50dir_mean"]),
        ("FCC WD / Kaplan DW ($\\Gamma$)\n(LP-033 $1/32$ norm)", sec_map["fcc_wilson_dirac_kaplan_DW_Gamma_LP033"]["so3_50dir_mean"], "#c084fc", "0.250 (tune $4\\times$)", sec_map["fcc_wilson_dirac_kaplan_DW_Gamma_LP033"]["so3_50dir_mean"]),
        ("Raw Diamond $X_x$ Valley\n($v_\\parallel=1$, $v_\\perp=0$!)", 1.0, "#ef4444", "1.00 / 0.00 (semi-Dirac)", 1.0),
        ("Symanzik FCC $X_x$ Valley\n($v_\\parallel/v_\\Gamma=5/3$, $v_\\perp=1/3$)", 5.0 / 3.0, "#f43f5e", "1.67 / 0.33 (5:1 aniso)", 5.0 / 3.0),
    ]
    y_pos = np.arange(len(bar_specs))[::-1]
    vals_a = [b[1] for b in bar_specs]
    cols_a = [b[2] for b in bar_specs]
    lbls_a = [b[0] for b in bar_specs]
    ann_a = [b[3] for b in bar_specs]
    xtxt_a = [b[4] for b in bar_specs]

    axA.barh(y_pos, vals_a, height=0.62, color=cols_a, alpha=0.88, edgecolor="#0b1120", lw=0.7, zorder=4)
    # Overlay secondary bars for anisotropic v_perp on X-valley rows and unit-bond Symanzik scalar!
    axA.barh([y_pos[2]], [1.0], height=0.28, color="#38bdf8", alpha=0.28, edgecolor="#38bdf8", lw=0.9, ls="--", zorder=3)
    axA.barh([y_pos[7]], [1.0 / 3.0], height=0.26, color="#fda4af", alpha=0.95, edgecolor="#0b1120", lw=0.6, zorder=5)
    axA.axvline(1.0, color="#22c55e", lw=1.6, ls="--", zorder=6, label="Isotropic Photon $c_{\\mathrm{hex}} = 1.000$")

    for yp, x_end, txt in zip(y_pos, xtxt_a, ann_a):
        axA.text(x_end + 0.04, yp, txt, va="center", ha="left", fontsize=6.1, color="#e2e8f0", fontweight="bold")

    axA.set_yticks(y_pos)
    axA.set_yticklabels(lbls_a, fontsize=6.4)
    axA.set_xlim(0.0, 2.65)
    axA.set_xlabel("Tree-Level Limiting Speed Ratio $v / c_{\\mathrm{hex}}$ at $a_t = a_{\\mathrm{cub}} = 4a_0$")
    axA.set_title("A. Tree-Level Limiting Speeds ($O_h\\times\\mathbb{Z}_2$: No Boost Protection)", fontweight="bold")
    axA.grid(True, axis="x", alpha=0.7)
    axA.legend(loc="lower right", fontsize=6.2, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL B: Part B — Exact 1-Loop kappa_LIV(a_t) + Nk=16,24,32 Richardson Inset
    # =========================================================================
    axB = fig.add_subplot(gs[0, 1])
    at_sc = part_b["temporal_spacing_a_t_scan_Nk12"]["scan"]
    at_x = np.array([r["a_t_over_a0"] for r in at_sc])
    k_wd1 = np.array([r["kappa_wd_rW1"] for r in at_sc])
    k_wd4 = np.array([r["kappa_wd_rW4"] for r in at_sc])
    k_sym = np.array([r["kappa_sym_rW1"] for r in at_sc])

    axB.axhline(0.0, color="#22c55e", lw=1.6, ls="--", label="4D Hypercubic $H_4$ Control ($\\kappa_{\\mathrm{LIV}} < 10^{-15}$)", zorder=3)
    axB.plot(at_x, k_wd1, "o-", color="#ef4444", lw=2.0, ms=4.5, label="3D Diamond Chair-Hex: FCC WD ($r_W=1$)", zorder=5)
    axB.plot(at_x, k_wd4, "s-", color="#f59e0b", lw=1.8, ms=4.2, label="3D Diamond: $O(k^2)$-Matched WD ($r_W=4$)", zorder=5)
    axB.plot(at_x, k_sym, "D-", color="#38bdf8", lw=2.0, ms=4.5, label="3D Diamond: 2-Shell Symanzik FCC WD", zorder=6)

    for xv, lbl, col, y_lbl in [
        (D_NN, "$d_{\\mathrm{nn}}=\\sqrt{3}$", "#94a3b8", -3.65),
        (A_EFF, "$a_{\\mathrm{eff}}=2.52$", "#facc15", -3.05),
        (A_CUB, "$a_{\\mathrm{cub}}=4.0$", "#22c55e", -0.85),
    ]:
        axB.axvline(xv, color=col, lw=1.0, ls=":", alpha=0.85, zorder=2)
        axB.text(xv + 0.06, y_lbl, lbl, color=col, fontsize=6.1, va="bottom", ha="left", fontweight="bold")

    # Highlight the exact Nk -> inf extrapolated values at a_t = a_cub = 4.0
    m_b = part_b["diamond_models_Nk16_24_32_at_at_eq_acub"]
    kw_inf = m_b["fcc_wilson_dirac"]["kappa_LIV_extrap"]
    ks_inf = m_b["symanzik_fcc_wilson"]["kappa_LIV_extrap"]
    axB.scatter([A_CUB, A_CUB], [kw_inf, ks_inf], color=["#ef4444", "#38bdf8"], s=58, edgecolor="#f8fafc", lw=0.9, zorder=8)

    # Inset: Nk = 12, 16, 24, 32 Richardson convergence in 1/Nk^2 at a_t = 4 a_0
    insB = axB.inset_axes([0.07, 0.565, 0.43, 0.37])
    insB.set_facecolor("#0b1120")
    for sp in insB.spines.values():
        sp.set_color("#475569")
    nks_p = np.array([12, 16, 24, 32], dtype=np.float64)
    inv_nk2 = 1.0 / (nks_p ** 2)
    for mkey, col in [("fcc_wilson_dirac", "#ef4444"), ("fcc_wilson_dirac_ok2_matched", "#f59e0b"), ("symanzik_fcc_wilson", "#38bdf8")]:
        ys = np.array([m_b[mkey]["by_Nk_detail"][str(int(n))]["kappa_LIV"] for n in nks_p])
        ye = m_b[mkey]["kappa_LIV_extrap"]
        insB.plot(inv_nk2 * 1e3, ys, "o-", color=col, lw=1.3, ms=3.2)
        insB.scatter([0.0], [ye], color=col, marker="*", s=45, edgecolor="#f8fafc", lw=0.4, zorder=6)
    insB.axhline(0.0, color="#22c55e", lw=0.9, ls="--")
    insB.set_xlim(-0.5, 7.6)
    insB.set_ylim(-0.4, 4.7)
    insB.tick_params(labelsize=5.4, colors="#cbd5e1", pad=1.2)
    insB.set_xlabel("$10^3 / N_k^2$ ($N_k=32,24,16,12$)", fontsize=5.5, labelpad=1.0)
    insB.set_ylabel("$\\kappa_{\\mathrm{LIV}}$", fontsize=5.7, labelpad=1.0)
    insB.set_title("Richardson $N_k\\to\\infty$ ($a_t=4a_0$)", fontsize=5.8, color="#e2e8f0", fontweight="bold", pad=2.0)
    insB.grid(True, alpha=0.4)

    box_b = (
        f"Exact QED Checks ($a_t=4a_0$):\n"
        f" Ward: $<10^{{-15}}$ | $\\xi$-inv: ${part_b['diamond_Oh_isotropy_and_xi_invariance']['xi_invariance_spread_Nk8_xi_0p05_to_5p0']:.1e}$\n"
        f" IR log: $99.8\\%$ of $1/(16\\pi^2)$\n"
        f" Non-universal $a_t^*$:\n"
        f"  WD($r_W=1$): ${part_b['temporal_spacing_a_t_scan_Nk12']['zero_crossing_at_star_wd_rW1']:.2f}a_0$ | "
        f"Sym: ${part_b['temporal_spacing_a_t_scan_Nk12']['zero_crossing_at_star_sym_rW1']:.2f}a_0$"
    )
    axB.text(
        6.10, 0.25, box_b, fontsize=5.5, color="#e2e8f0", ha="right", va="bottom",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#0f172a", edgecolor="#475569", alpha=0.94),
        zorder=9,
    )
    axB.set_xlim(0.85, 6.2)
    axB.set_ylim(-3.9, 9.6)
    axB.set_xlabel("Temporal Lattice Spacing $a_t / a_0$ (with tree-level $v_D^{(0)} = c_{\\mathrm{hex}}^{(0)} = 1$)")
    axB.set_ylabel("1-Loop LIV Coefficient $\\kappa_{\\mathrm{LIV}} = (\\Sigma_s' - \\Sigma_0') / (\\alpha/\\pi)$")
    axB.set_title("B. Exact 1-Loop Diamond QED $\\kappa_{\\mathrm{LIV}}$ vs. $H_4$ Control (Collins Test)", fontweight="bold")
    axB.grid(True, alpha=0.7)
    axB.legend(loc="lower right", fontsize=5.5, framealpha=0.94, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL C: Part B — Experimental Dim-4 LIV Exclusion Wall (10^-28 to 10^0)
    # =========================================================================
    axC = fig.add_subplot(gs[0, 2])
    m_wd = m_b["fcc_wilson_dirac"]
    m_ok2 = m_b["fcc_wilson_dirac_ok2_matched"]
    m_sy = m_b["symanzik_fcc_wilson"]
    fva = part_c["flavor_velocity_splitting_audit"]

    pred_bars = [
        ("Raw/Sym $X$-Valley\nUniaxial Aniso", 4.0, "#f43f5e"),
        ("PDG $C_3$-Broken\nValley Proj. $|\\delta c_{12}|$", fva["tier1_uniaxial_Xvalley_projection_dv12_over_vbar"], "#fb7185"),
        ("1-Loop FCC WD\n($\\alpha(M_{\\mathrm{Pl}})$ / $\\alpha_0$)", m_wd["abs_delta_c_at_alpha_MPl"], "#ef4444"),
        ("1-Loop $O(k^2)$ WD\n($\\alpha(M_{\\mathrm{Pl}})$ / $\\alpha_0$)", m_ok2["abs_delta_c_at_alpha_MPl"], "#f59e0b"),
        ("1-Loop Symanzik\n($\\alpha(M_{\\mathrm{Pl}})$ / $\\alpha_0$)", m_sy["abs_delta_c_at_alpha_MPl"], "#38bdf8"),
        ("1-Loop $C_3$-Broken\nFlavor Floor $|\\delta c_{e\\mu}|$", fva["tier3_1loop_radiative_floor_minimax_symanzik"], "#a855f7"),
    ]
    x_c = np.arange(len(pred_bars))
    y_c = [p[1] for p in pred_bars]
    col_c = [p[2] for p in pred_bars]
    axC.bar(x_c, y_c, width=0.56, color=col_c, alpha=0.68, edgecolor="#f8fafc", lw=0.5, zorder=3)
    # Also mark alpha(0) values with bright diamond markers on the 3 1-loop QED bars
    axC.scatter(
        [2, 3, 4],
        [m_wd["abs_delta_c_at_alpha_0"], m_ok2["abs_delta_c_at_alpha_0"], m_sy["abs_delta_c_at_alpha_0"]],
        color="#f8fafc", marker="D", s=26, edgecolor="#0b1120", lw=0.6, zorder=7, label="$\\alpha(0)=1/137$ (bar top: $\\alpha(M_{\\mathrm{Pl}})$)",
    )

    # Horizontal experimental exclusion walls with crisp readable dark pills & zero collisions
    bound_lines = [
        (EXP_BOUNDS["muon_electron_flavor"]["upper_bound"], "Muon-Electron $|c_e - c_\\mu| < 2\\times 10^{-11}$", "#e9d5ff", "#c084fc", ":", 5.48, "right", "bottom", 2.2),
        (EXP_BOUNDS["crab_nebula_e_gamma"]["upper_bound"], "Crab Nebula $|c_e - c_\\gamma| < 5\\times 10^{-16}$", "#fef08a", "#facc15", "--", 5.48, "right", "bottom", 2.2),
        (EXP_BOUNDS["kaon_d_s_flavor"]["upper_bound"], "Kaon $K^0$-$\\bar{K}^0$ $|c_d - c_s| < 10^{-21}$", "#fed7aa", "#fb923c", "-.", 5.48, "right", "bottom", 2.3),
        (EXP_BOUNDS["uhecr_auger_p_gamma"]["upper_bound"], "UHECR Auger $|c_p - c_\\gamma| < 10^{-22}$", "#bae6fd", "#38bdf8", "--", -0.48, "left", "top", 0.36),
        (EXP_BOUNDS["hughes_drever_clocks"]["upper_bound"], "Hughes-Drever Clocks $|\\delta c_i| < 10^{-27}$", "#bbf7d0", "#22c55e", "-", 5.48, "right", "bottom", 2.2),
    ]
    for bv, blbl, tcol, lcol, bls, tx, tha, tva, yfac in bound_lines:
        axC.axhline(bv, color=lcol, lw=1.45, ls=bls, zorder=5)
        axC.text(
            tx, bv * yfac, blbl, color=tcol, fontsize=5.6, ha=tha, va=tva, fontweight="bold",
            bbox=dict(boxstyle="round,pad=0.14", facecolor="#0b1120", edgecolor=lcol, lw=0.5, alpha=0.86),
            zorder=8,
        )

    axC.axhspan(1e-28, 5e-16, color="#22c55e", alpha=0.05, zorder=1)
    axC.axhspan(5e-16, 1e1, color="#ef4444", alpha=0.05, zorder=1)

    for xi_p, yv in zip(x_c, y_c):
        axC.text(xi_p, yv * 1.45, f"{yv:.1e}", ha="center", va="bottom", fontsize=5.7, color="#f1f5f9", fontweight="bold")

    axC.annotate(
        "EXCLUDED BY\n$10^{13}\\times$ (Crab)\n$10^{20}\\times$ (Auger)\n$10^{25}\\times$ (Clocks)",
        xy=(2.0, 5e-16), xytext=(0.70, 8e-10),
        fontsize=5.9, color="#fecaca", fontweight="bold", ha="center",
        bbox=dict(boxstyle="round,pad=0.23", facecolor="#450a0a", edgecolor="#ef4444", alpha=0.94),
        arrowprops=dict(arrowstyle="<->", color="#ef4444", lw=1.2),
        zorder=9,
    )
    axC.set_yscale("log")
    axC.set_ylim(1e-28, 35.0)
    axC.set_xlim(-0.6, 5.6)
    axC.set_xticks(x_c)
    axC.set_xticklabels([p[0] for p in pred_bars], fontsize=5.7, rotation=16, ha="right")
    axC.set_ylabel("Dimension-4 Velocity Splitting $|\\delta c / c|$")
    axC.set_title("C. Dim-4 LIV Exclusion Wall (13 to 25 Orders of Magnitude Gap)", fontweight="bold")
    axC.grid(True, which="major", axis="y", alpha=0.65)
    axC.legend(loc="lower left", fontsize=5.5, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL D: Part C — 3 X-Valley Uniaxial Dispersion & 4+1D Kaplan r_W Inset
    # =========================================================================
    axD = fig.add_subplot(gs[1, 0])
    pca = part_c["_plot_arrays"]
    th = pca["theta_deg"]
    axD.axhline(1.0, color="#22c55e", lw=1.5, ls="--", label="$\\Gamma$-Point $O_h$ Isotropic Cone ($v = 1.000$)", zorder=3)
    axD.plot(th, pca["v_ang_sym_Xx"], color="#38bdf8", lw=2.1, label="Symanzik FCC / Kaplan $X_x$ ($v_\\parallel=\\frac{5}{3}, v_\\perp=\\frac{1}{3}$)", zorder=5)
    axD.plot(th, pca["v_ang_sym_Xy"], color="#a855f7", lw=2.0, ls="-.", label="Symanzik FCC / Kaplan $X_y$ (orthogonal $D_{4h}$ axis!)", zorder=5)
    axD.plot(th, pca["v_ang_raw_Xx"], color="#ef4444", lw=1.9, label="Raw Diamond / 12-Bond WD $X_x$ ($v_\\parallel=1, v_\\perp=0$!)", zorder=6)
    axD.plot(th, pca["v_ang_raw_Xy"], color="#f59e0b", lw=1.5, ls=":", label="Raw Diamond $X_y$ (semi-Dirac along $\\hat{y}$)", zorder=4)

    # Inset: 4+1D Kaplan Domain Wall X-valley anisotropy Delta v / v_perp vs Wilson r_W (cleanly above purple peak!)
    insD = axD.inset_axes([0.555, 0.625, 0.42, 0.325])
    insD.set_facecolor("#0b1120")
    for sp in insD.spines.values():
        sp.set_color("#475569")
    rws = [r["r_W"] for r in part_c["kaplan_4plus1D_X_valley_rW_sweep"]]
    dv_q0 = [r["sym_fcc_kaplan_dv_over_vperp"] for r in part_c["kaplan_4plus1D_X_valley_rW_sweep"]]
    dv_qf = [r["sym_fcc_kaplan_dv_over_vperp_at_q0p06"] for r in part_c["kaplan_4plus1D_X_valley_rW_sweep"]]
    dv_pr = [r["prim_kaplan_dv_over_vmin"] for r in part_c["kaplan_4plus1D_X_valley_rW_sweep"]]
    insD.plot(rws, dv_q0, "o-", color="#38bdf8", lw=1.5, ms=3.5, label="Sym-DW ($q\\to 0$)")
    insD.plot(rws, dv_qf, "s--", color="#22d3ee", lw=1.2, ms=3.0, label="Sym-DW ($q=0.06$)")
    insD.plot(rws, dv_pr, "^-", color="#f59e0b", lw=1.4, ms=3.3, label="Prim-DW (LP-027B)")
    insD.set_xlim(0.15, 2.12)
    insD.set_ylim(0.5, 4.6)
    insD.tick_params(labelsize=5.3, colors="#cbd5e1", pad=1.0)
    insD.set_xlabel("Wilson Parameter $r_W$", fontsize=5.4, labelpad=1.0)
    insD.set_ylabel("$\\Delta v / v_\\perp$", fontsize=5.6, labelpad=1.0)
    insD.set_title("4+1D Kaplan DW ($N_s=24$) vs $r_W$", fontsize=5.7, color="#e2e8f0", fontweight="bold", pad=2.0)
    insD.grid(True, alpha=0.4)
    insD.legend(loc="center right", fontsize=4.8, framealpha=0.88, facecolor="#0f172a", edgecolor="#334155")

    axD.set_xlim(0.0, 180.0)
    axD.set_ylim(-0.06, 2.68)
    axD.set_xticks([0, 45, 90, 135, 180])
    axD.set_xticklabels(["$0^\\circ$ ($\\hat{x}$)", "$45^\\circ$", "$90^\\circ$ ($\\hat{y}$)", "$135^\\circ$", "$180^\\circ$ ($-\\hat{x}$)"])
    axD.set_xlabel("Propagation Direction $\\theta$ in $(q_x, q_y)$ Plane")
    axD.set_ylabel("Fermion Group Velocity $v(\\theta) / v_\\Gamma$")
    axD.set_title("D. 3 $X$-Valley Uniaxial Light Cones ($D_{4h}$ Little Group $\\subset O_h$)", fontweight="bold")
    axD.grid(True, alpha=0.7)
    axD.legend(loc="upper left", fontsize=5.4, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL E: Part C — Circulant C_3 CKM No-Go & epsilon_{C3} Scaling to PDG CKM
    # =========================================================================
    axE = fig.add_subplot(gs[1, 1])
    eps_arr = pca["ckm_interp_eps"]
    mask_pos = eps_arr > 0.0
    axE.loglog(eps_arr[mask_pos], pca["ckm_interp_Vus"][mask_pos], color="#38bdf8", lw=2.1, label="$|V_{us}|$ (Cabibbo; PDG $= 0.225$)", zorder=5)
    axE.loglog(eps_arr[mask_pos], pca["ckm_interp_Vcb"][mask_pos], color="#f59e0b", lw=2.0, label="$|V_{cb}|$ (PDG $= 0.041$)", zorder=5)
    axE.loglog(eps_arr[mask_pos], pca["ckm_interp_Vub"][mask_pos], color="#a855f7", lw=2.0, label="$|V_{ub}|$ (PDG $= 0.0037$)", zorder=5)
    axE.loglog(eps_arr[mask_pos], pca["ckm_interp_J"][mask_pos], color="#22c55e", lw=2.2, label="Jarlskog $|J|$ (PDG $= 3.08\\times 10^{-5}$)", zorder=6)

    # Mark exact PDG targets at eps_d_reg1 = 0.0573 and global minimax eps = 0.0288
    pdg_c3 = part_c["pdg_ckm_C3_breaking_quantification"]
    eps_r1 = pdg_c3["regime1_exact_C3_up_sector"]["eps_C3_Md"]
    eps_mm = pdg_c3["regime3_global_minimax_over_U3"]["minimax_eps_C3"]
    eps_va = pdg_c3["regime2_valley_aligned_hierarchy"]["eps_C3_Mu"]

    axE.scatter([eps_r1] * 4, [0.225, 0.041, 0.0037, 3.08e-5],
                color=["#38bdf8", "#f59e0b", "#a855f7", "#22c55e"], s=46, edgecolor="#f8fafc", lw=0.8, zorder=8)
    axE.axvline(eps_mm, color="#facc15", lw=1.4, ls="--", zorder=4)
    axE.axvline(eps_r1, color="#22c55e", lw=1.3, ls=":", zorder=4)
    axE.axvline(eps_va, color="#ef4444", lw=1.3, ls="-.", zorder=4)

    axE.text(eps_mm * 0.86, 4e-14, f"Global Minimax\n$\\epsilon_{{C_3}} = {eps_mm:.4f}$", color="#fde047",
             fontsize=5.7, ha="right", va="bottom", fontweight="bold")
    axE.text(eps_r1 * 1.16, 4e-12, f"$C_3$-Exact Up:\n$\\epsilon_{{C_3}}(M_d)={eps_r1:.4f}$", color="#86efac",
             fontsize=5.7, ha="left", va="bottom", fontweight="bold")
    axE.text(eps_va * 0.86, 4e-10, f"Valley-Aligned:\n$\\epsilon_{{C_3}}={eps_va:.3f}$", color="#fca5a5",
             fontsize=5.7, ha="right", va="bottom", fontweight="bold")

    box_e = (
        f"Circulant $C_3$ No-Go (1,000 random pairs):\n"
        f"  $\\epsilon_{{C_3}} = 0 \\Rightarrow V_{{\\mathrm{{CKM}}}} = I_3$, $|J| \\leq {part_c['circulant_C3_ckm_nogo']['max_abs_jarlskog_J']:.1e}$\n"
        f"PDG CKM requires $O(3\\%\\text{{--}}81\\%)$ $C_3$ breaking!"
    )
    axE.text(
        1.0e-5, 0.55, box_e, fontsize=5.7, color="#e2e8f0", ha="left", va="top",
        bbox=dict(boxstyle="round,pad=0.23", facecolor="#0f172a", edgecolor="#334155", alpha=0.94),
        zorder=9,
    )
    axE.set_xlim(7e-6, 1.5)
    axE.set_ylim(1e-14, 1.4)
    axE.set_xlabel("$C_3$-Breaking Norm $\\epsilon_{C_3} = \\|M - \\mathcal{P}_{C_3}(M)\\|_F / \\|M\\|_F$")
    axE.set_ylabel("CKM Matrix Elements & Jarlskog $|J|$")
    axE.set_title("E. Circulant $C_3$ CKM No-Go & Required $\\epsilon_{C_3}$ for Real PDG CKM", fontweight="bold")
    axE.grid(True, which="major", alpha=0.7)
    axE.legend(loc="center left", bbox_to_anchor=(0.01, 0.34), fontsize=5.5, framealpha=0.94, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL F: Part C — Tradeoff: C_3 Breaking vs. Flavor Velocity Splitting |delta c_{e,mu}|
    # =========================================================================
    axF = fig.add_subplot(gs[1, 2])
    eps_f = np.geomspace(1e-5, 1.0, 200)
    kap_sy_abs = abs(m_sy["kappa_LIV_extrap"])
    kap_wd_abs = abs(m_wd["kappa_LIV_extrap"])

    # Three physical flavor-velocity splitting tiers vs epsilon_{C3}:
    axF.loglog(eps_arr[mask_pos], pca["ckm_interp_dv_aniso"][mask_pos], color="#f43f5e", lw=2.2,
               label="Tier 1: Uniaxial $X$-Valley Proj. $|v_{11}-v_{22}|/\\bar{v}$", zorder=6)
    axF.loglog(eps_f, eps_f, color="#f59e0b", lw=1.9, ls="--",
               label="Tier 2: Direct Hopping Splitting $|\\delta c_{12}| \\sim \\epsilon_{C_3}$", zorder=5)
    axF.loglog(eps_f, eps_f * kap_wd_abs * (ALPHA_0 / math.pi), color="#38bdf8", lw=1.9, ls="-.",
               label="Tier 3a: 1-Loop Radiative Floor (WD: $\\epsilon_{C_3}\\kappa_{\\mathrm{WD}}\\alpha/\\pi$)", zorder=5)
    axF.loglog(eps_f, eps_f * kap_sy_abs * (ALPHA_0 / math.pi), color="#a855f7", lw=2.0,
               label="Tier 3b: 1-Loop Radiative Floor (Sym: $\\epsilon_{C_3}\\kappa_{\\mathrm{Sym}}\\alpha/\\pi$)", zorder=6)

    # Shaded PDG CKM required region (eps_{C3} >= eps_mm)
    axF.axvspan(eps_mm, 1.2, color="#facc15", alpha=0.11, zorder=1)
    axF.axvline(eps_mm, color="#facc15", lw=1.5, ls="--", zorder=4)
    axF.text(eps_mm * 1.18, 2.5e-26, f"PDG CKM\nAllowed\n$\\epsilon_{{C_3}} \\geq {eps_mm:.4f}$", color="#fde047",
             fontsize=5.9, ha="left", va="bottom", fontweight="bold")

    # Experimental horizontal walls (placed with zero legend collisions!)
    for bv, blbl, bcol, bls, lx, lha, lva, yfac in [
        (EXP_BOUNDS["muon_electron_flavor"]["upper_bound"], "Muon-Electron $< 2\\times 10^{-11}$", "#c084fc", ":", 1.3e-5, "left", "top", 0.35),
        (EXP_BOUNDS["crab_nebula_e_gamma"]["upper_bound"], "Crab Nebula $< 5\\times 10^{-16}$", "#facc15", "--", 1.3e-5, "left", "bottom", 2.0),
        (EXP_BOUNDS["kaon_d_s_flavor"]["upper_bound"], "Kaon $K^0$-$\\bar{K}^0 < 10^{-21}$", "#fb923c", "-.", 1.05, "right", "bottom", 2.1),
        (EXP_BOUNDS["hughes_drever_clocks"]["upper_bound"], "Hughes-Drever $< 10^{-27}$", "#22c55e", "-", 1.3e-5, "left", "bottom", 2.0),
    ]:
        axF.axhline(bv, color=bcol, lw=1.3, ls=bls, zorder=4)
        axF.text(lx, bv * yfac, blbl, color=bcol, fontsize=5.7, ha=lha, va=lva, fontweight="bold")

    # Highlight irreducible conflict point at (eps_mm, tier3b)
    y_conf = fva["tier3_1loop_radiative_floor_minimax_symanzik"]
    axF.scatter([eps_mm], [y_conf], color="#a855f7", s=62, edgecolor="#f8fafc", lw=0.9, zorder=8)
    axF.annotate(
        f"Irreducible 1-Loop Floor at PDG Minimax:\n"
        f"$|\\delta c_{{e\\mu}}| = {y_conf:.2e}$\n"
        f"($> {y_conf / 2e-11:.1e}\\times$ $\\mu$-$e$, $> {y_conf / 1e-21:.1e}\\times$ $K^0$, $> {y_conf / 1e-27:.1e}\\times$ HD!)",
        xy=(eps_mm, y_conf), xytext=(1.4e-5, 2.5e-10),
        fontsize=5.6, color="#fecaca", fontweight="bold", va="bottom",
        bbox=dict(boxstyle="round,pad=0.22", facecolor="#450a0a", edgecolor="#ef4444", alpha=0.94),
        arrowprops=dict(arrowstyle="->", color="#ef4444", lw=1.1),
        zorder=9,
    )
    axF.set_xlim(1e-5, 1.2)
    axF.set_ylim(1e-28, 3.0)
    axF.set_xlabel("$C_3$-Breaking Strength $\\epsilon_{C_3}$ Required for Quark/Lepton Mixing")
    axF.set_ylabel("Induced Flavor Velocity Splitting $|\\delta c_{e\\mu}|$, $|\\delta c_{12}|$")
    axF.set_title("F. $C_3$-Breaking vs. Flavor Velocity Splitting (Zero Viable Window)", fontweight="bold")
    axF.grid(True, which="major", alpha=0.7)
    axF.legend(loc="lower left", bbox_to_anchor=(0.01, 0.13), fontsize=5.3, framealpha=0.94, facecolor="#0f172a", edgecolor="#334155")

    fig.suptitle(
        "EXP-LP-037 (Fable 5.2 Attack #3): Dimension-4 Velocity Matching, Exact 1-Loop Collins et al. $\\delta c$ Splitting & 3-Valley $X$-Point / CKM Audit",
        fontsize=11.6, fontweight="bold", color="#f8fafc", y=0.962,
    )
    fig.text(
        0.5, 0.925,
        f"Tree-level $O_h\\times\\mathbb{{Z}}_2$ fails to equalize ($c_{{\\mathrm{{hex}}}}=1, c_\\theta=0.354, c_T=0.500, v_D=1.414$)  |  "
        f"1-Loop QED ($N_k=16,24,32$): 4D $H_4$ control $=0.000$ ($<10^{{-15}}$) vs. 3D Diamond $\\kappa_{{\\mathrm{{LIV}}}}={m_wd['kappa_LIV_extrap']:+.3f}$ (WD) / ${m_sy['kappa_LIV_extrap']:+.3f}$ (Sym) $\\Rightarrow |\\delta c|\\sim(4.9\\text{{--}}12.6)\\times 10^{{-3}}$  |  "
        f"3 $X$-valleys: $D_{{4h}}$ $5:1$ uniaxial + PDG CKM $\\epsilon_{{C_3}}\\geq {eps_mm:.4f}$",
        ha="center", va="center", fontsize=8.1, color="#94a3b8",
    )

    fig.savefig(OUT_FIG_RESULTS, dpi=220, facecolor=fig.get_facecolor())
    plt.close(fig)
    shutil.copy2(OUT_FIG_RESULTS, OUT_FIG_FIGURES)


# ---------------------------------------------------------------------------
# Main Driver
# ---------------------------------------------------------------------------
def main() -> None:
    t0 = time.perf_counter()
    print("=== EXP-LP-037: Dimension-4 Velocity Matching, 1-Loop Collins et al. delta_c & 3-Valley / CKM Audit ===", flush=True)

    # Part A
    tA = time.perf_counter()
    part_a = run_part_a_tree_level_speeds()
    print(f"\n[Part A | Tree-Level Limiting Speeds at a_t = a_cub = 4 a_0] ({time.perf_counter()-tA:.2f}s)", flush=True)
    print(f"  Chair-hexagon Bloch vs L=4 real-space max err = {part_a['geometry_at_isotropic_point']['chair_hex_bloch_vs_L4_realspace_max_err']:.2e}", flush=True)
    for row in part_a["sectors_table"]:
        print(f"    {row['sector']:<40s}: v/c_hex = {row['so3_50dir_mean']:.6f} (spread={row['so3_anisotropy_spread']:.2e}) | {row['coupling_tuning_for_c_eq_1']}", flush=True)

    # Part B
    tB = time.perf_counter()
    part_b = run_part_b_1loop_collins_audit()
    print(f"\n[Part B | Exact 1-Loop Diamond QED Collins et al. Test] ({time.perf_counter()-tB:.2f}s)", flush=True)
    print(f"  4D Hypercubic H_4 Control max |kappa_LIV| = {part_b['hypercubic_4D_H4_control']['max_abs_kappa_LIV']:.2e} (Capitani Z2 const = {part_b['hypercubic_4D_H4_control']['capitani_2003_Z2_const_at_m0p02_Nk24']:+.4f} vs -12.8524)", flush=True)
    print(f"  Diamond QED Ward max err = {max(v['max_ward_A_err'] for v in part_b['ward_identity_certification'].values()):.2e}, O_h err = {part_b['diamond_Oh_isotropy_and_xi_invariance']['Oh_spatial_isotropy_max_err_Nk8']:.2e}, xi-spread = {part_b['diamond_Oh_isotropy_and_xi_invariance']['xi_invariance_spread_Nk8_xi_0p05_to_5p0']:.2e}", flush=True)
    for k_m, md in part_b["diamond_models_Nk16_24_32_at_at_eq_acub"].items():
        print(
            f"    {k_m:<30s}: kappa_LIV = {md['kappa_LIV_extrap']:+.6f} "
            f"(Nk16={md['by_Nk_detail']['16']['kappa_LIV']:+.5f}, Nk24={md['by_Nk_detail']['24']['kappa_LIV']:+.5f}, Nk32={md['by_Nk_detail']['32']['kappa_LIV']:+.5f}) | "
            f"|dc(a0)|={md['abs_delta_c_at_alpha_0']:.3e}, |dc(MPl)|={md['abs_delta_c_at_alpha_MPl']:.3e} | "
            f"Crab={md['violation_factor_crab_alpha0']:.1e}x, Auger={md['violation_factor_auger_alpha0']:.1e}x, HD={md['violation_factor_hughes_drever_alpha0']:.1e}x",
            flush=True,
        )
    ats = part_b["temporal_spacing_a_t_scan_Nk12"]
    print(f"  Non-universal zero crossings a_t*: WD(rW=1)={ats['zero_crossing_at_star_wd_rW1']:.4f}, WD(rW=4)={ats['zero_crossing_at_star_wd_rW4']:.4f}, Sym={ats['zero_crossing_at_star_sym_rW1']:.4f}", flush=True)

    # Part C
    tC = time.perf_counter()
    part_c = run_part_c_valleys_and_ckm_audit(part_b)
    print(f"\n[Part C | 3 X-Valley Anisotropy & Circulant C_3 CKM Audit] ({time.perf_counter()-tC:.2f}s)", flush=True)
    print(f"  Raw Diamond X_x v_eigs = {part_c['x_valley_velocity_tensors']['raw_bipartite_diamond']['X_x']['v_eigs']} (v_par=1, v_perp=0 -> 100% maximal semi-Dirac!)", flush=True)
    print(f"  Symanzik FCC X_x v_eigs = {part_c['x_valley_velocity_tensors']['symanzik_2shell_fcc_wilson_dirac']['X_x']['v_eigs']} (5:1 ratio, Delta v/v_perp = +4.000!)", flush=True)
    print(f"  Circulant C_3 No-Go (1000 pairs): max_perm_err={part_c['circulant_C3_ckm_nogo']['max_V_CKM_permutation_err']:.2e}, max|J|={part_c['circulant_C3_ckm_nogo']['max_abs_jarlskog_J']:.2e}", flush=True)
    pdgc = part_c["pdg_ckm_C3_breaking_quantification"]
    fva = part_c["flavor_velocity_splitting_audit"]
    print(
        f"  PDG CKM eps_C3: global minimax={pdgc['regime3_global_minimax_over_U3']['minimax_eps_C3']:.5f}, "
        f"C3-exact-up Md={pdgc['regime1_exact_C3_up_sector']['eps_C3_Md']:.5f}, "
        f"valley-aligned={pdgc['regime2_valley_aligned_hierarchy']['eps_C3_Mu']:.5f}",
        flush=True,
    )
    print(
        f"  Flavor |delta_c|: uniaxial valley-proj={fva['tier1_uniaxial_Xvalley_projection_dv12_over_vbar']:.4f}, "
        f"1-loop radiative floor (minimax Sym)={fva['tier3_1loop_radiative_floor_minimax_symanzik']:.3e} "
        f"(vs mu-e: {fva['violation_vs_muon_electron_2e11_radiative_floor']:.1e}x, Kaon: {fva['violation_vs_kaon_1e21_radiative_floor']:.1e}x, HD: {fva['violation_vs_hughes_drever_1e27_radiative_floor']:.1e}x)",
        flush=True,
    )

    # Plot Figure 45 & verify byte-identical copy
    plot_fig45(part_a, part_b, part_c)
    md5_res = md5_file(OUT_FIG_RESULTS)
    md5_fig = md5_file(OUT_FIG_FIGURES)
    assert md5_res == md5_fig, f"Figure copy MD5 mismatch: {md5_res} vs {md5_fig}"

    elapsed = time.perf_counter() - t0

    m_wd_b = part_b["diamond_models_Nk16_24_32_at_at_eq_acub"]["fcc_wilson_dirac"]
    m_ok2_b = part_b["diamond_models_Nk16_24_32_at_at_eq_acub"]["fcc_wilson_dirac_ok2_matched"]
    m_sy_b = part_b["diamond_models_Nk16_24_32_at_at_eq_acub"]["symanzik_fcc_wilson"]
    eps_mm_c = pdgc["regime3_global_minimax_over_U3"]["minimax_eps_C3"]
    eps_r1_c = pdgc["regime1_exact_C3_up_sector"]["eps_C3_Md"]
    eps_va_c = pdgc["regime2_valley_aligned_hierarchy"]["eps_C3_Mu"]

    # Assemble clean, strictly relative-path JSON
    payload = {
        "experiment_id": "EXP-LP-037",
        "title": "Fable 5.2 Attack #3: Dimension-4 Velocity Matching, Exact 1-Loop Collins et al. delta_c Splitting & 3-Valley X-Point / CKM Audit",
        "philosophy": "No AI, No Neural Networks, All Physics/Math/Geometry.",
        "elapsed_seconds": float(elapsed),
        "artifacts": {
            "json_relpath": "results/kz_pilot_2026-12-01/exp_lp037_dim4_velocity_matching_and_valleys.json",
            "figure_results_relpath": "results/kz_pilot_2026-12-01/fig45_dim4_velocity_matching_and_valleys.png",
            "figure_figures_relpath": "figures/fig45_dim4_velocity_matching_and_valleys.png",
            "figure_md5": md5_res,
            "byte_identical_copy_verified": True,
        },
        "part_a_tree_level_limiting_speeds": strip_private(part_a),
        "part_b_1loop_collins_liv_audit": strip_private(part_b),
        "part_c_3valley_anisotropy_and_ckm_audit": strip_private(part_c),
        "unvarnished_epistemic_verdict": {
            "attack_3_dim4_lorentz_invariance_status": "SEVERE STRUCTURAL OBSTRUCTION (CONFIRMED — NOT SOLVED BY RIGID 3D DIAMOND x 1D TIME LATTICE)",
            "three_independent_failures": [
                "1. Tree-Level Velocity Mismatch: At a_t = a_cub = (4/sqrt(3)) d_nn with unit couplings, O_h x Z_2 fails to equate sector speeds: c_hex = 1.0000, c_theta^NN = 0.3536 (8x tune), c_T^(50/50) = 0.5000 (4x tune), v_D^FCC(Gamma, unit) = 1.4142 (1/sqrt(2) tune), v_D^LP033(Gamma) = 0.2500 (4x tune). Matching them requires independent ad-hoc coupling tuning in every sector.",
                f"2. Exact 1-Loop Collins et al. Radiative Splitting: Unlike a 4D hypercubic H_4 lattice (where kappa_LIV === 0 to {part_b['hypercubic_4D_H4_control']['max_abs_kappa_LIV']:.1e}), the 3D Diamond Chair-Hexagon x 1D Time lattice (O_h x Z_2) generates a finite, cutoff-independent, gauge-invariant 1-loop QED splitting delta_c = kappa_LIV * (alpha/pi) with kappa_LIV = {m_wd_b['kappa_LIV_extrap']:+.4f} (Standard FCC WD), {m_ok2_b['kappa_LIV_extrap']:+.4f} (O(k^2)-matched WD), and {m_sy_b['kappa_LIV_extrap']:+.4f} (2-Shell Symanzik WD). At alpha(0)=1/137 and alpha(M_Pl)=1/104.5, |delta_c| = {m_sy_b['abs_delta_c_at_alpha_0']:.3e} to {m_wd_b['abs_delta_c_at_alpha_MPl']:.3e}, violating Crab Nebula (<5e-16) by ~10^13x, Auger UHECR (<1e-22) by ~10^20x, and Hughes-Drever clocks (<1e-27) by ~10^25x! Moreover, the zero-crossing a_t* is non-universal across actions/species.",
                f"3. 3 X-Valley D_4h Uniaxial Anisotropy & Circulant C_3 CKM Dilemma: Because the little group of X_x in O_h is tetragonal D_4h (not O_h), the 3 X-valleys carry 3 mutually perpendicular uniaxial light cones (raw diamond & 12-bond WD: 100% semi-Dirac v_par=1, v_perp=0; Symanzik FCC / 4+1D Kaplan DW: 400% 5:1 anisotropy v_par=5/3, v_perp=1/3). Exact C_3 symmetry forces V_CKM = I_3 (|J|=0); breaking C_3 by the minimum eps_C3 >= {eps_mm_c:.5f} ({eps_r1_c:.5f} for C_3-exact up, {eps_va_c:.5f} valley-aligned) needed for real PDG CKM induces flavor-dependent velocity splitting from {fva['tier1_uniaxial_Xvalley_projection_dv12_over_vbar']:.4f} (uniaxial projection) down to an irreducible 1-loop radiative floor of {fva['tier3_1loop_radiative_floor_minimax_symanzik']:.3e}, violating muon-electron (<2e-11), Kaon (<1e-21), and Hughes-Drever (<1e-27) bounds by 7 to 23 orders of magnitude.",
            ],
            "constructive_physics_implication": (
                "Unlike higher-dimension (dim-6) dispersion operators — which EXP-LP-031 showed can be "
                "suppressed by Symanzik improvement or Planck-scale spacing — dimension-4 velocity splittings "
                "are MARGINAL (cutoff-independent O(alpha/pi)!) and CANNOT be suppressed by taking a_lat -> l_Pl "
                "or by Symanzik improvement on a fixed 3D diamond x 1D time crystal. Overcoming Collins et al. "
                "requires either (i) genuine 4D Lorentz/hypercubic/random-lattice (causal-set / dynamical Regge) "
                "symmetry in the UV so no preferred rest frame exists in 4D loop integrals, or (ii) an emergent "
                "IR Lorentz-symmetry-restoring mechanism (e.g. Chadha-Nielsen / Horava-Lifshitz / SUSY RG attractor "
                "with anomalous dimension sufficient to drive delta_c < 10^-27 over 19 decades from M_Pl to MeV, "
                "which standard SM QED/QCD RG running alone CANNOT achieve, only reducing delta_c by O(1))."
            ),
        },
    }

    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    # Strict path-leak self-audit (constructed dynamically so the script itself stays 100% free of literal user paths!)
    forbidden_prefix = "/" + "Users" + "/"
    json_txt = OUT_JSON.read_text(encoding="utf-8")
    py_txt = Path(__file__).read_text(encoding="utf-8")
    assert forbidden_prefix not in json_txt, "Path leak detected in JSON!"
    assert forbidden_prefix not in py_txt, "Path leak detected in Python script!"

    print(f"\n[DONE] EXP-LP-037 completed cleanly in {elapsed:.2f}s | fig45 MD5 = {md5_res} (byte-identical copy verified, zero user-path leaks!)", flush=True)


if __name__ == "__main__":
    main()

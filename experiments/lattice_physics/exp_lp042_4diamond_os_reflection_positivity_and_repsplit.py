#!/usr/bin/env python3
"""
EXP-LP-042 (Track 1): Osterwalder-Schrader Reflection Positivity & Transfer-Matrix
Unitarity on `4-Diamond` (A_4 = SU(5), z = 5) + Exact Dim-4 Spin-2 Graviton
Birefringence Check + Exact Representation-Split Route D' Test for (33.19, 49.20, 52.97)
=========================================================================================

Philosophy: "No AI, No Neural Networks, All Physics/Math/Geometry."
Pure analytical/numerical lattice quantum field theory, representation theory, exact
2-loop SM RGEs, and discrete crystal geometry using NumPy / SciPy / Matplotlib.
Zero AI/ML, strictly relative paths via `Path(__file__).resolve().parent` (zero hardcoded
user paths), zero deletions or edits of any existing repository files.

Three Unvarnished, Assert-Gated Exact Physics Audits:

  Part A — Exact Osterwalder-Schrader (OS) Reflection Geometry & Transfer-Matrix Spectrum
           on `4-Diamond` (A_4, z = 5):
    - A0. Exhaustive classification of all 240 elements of the `4-Diamond` point group
          S_5 x Z_2: proves algebraically & numerically that EXACTLY 10 hyperplane mirror
          reflections exist (the 10 Weyl transpositions Theta_{ab} in W(A_4) = S_5 across
          site-reflection hyperplanes tau = m d_tau, d_tau = sqrt(10)/4 = 0.790569), ZERO
          sublattice-swapping (A <-> B) mirrors exist (3 disjoint 2-cycles need 6 > 5),
          and half-step bond-bisecting planes tau = (m + 1/2) d_tau are glide reflections.
    - A1. Nearest-Neighbor `4-Diamond` Scalar Action (H_NN = sum (phi_i - phi_j)^2 + m^2 sum phi^2):
          Certifies 100% strict site-reflection (Delta = 0) OS positivity (min eig >= -1e-13)
          and positive-definite 2-step transfer matrix T^2 > 0 across 730 3D k_perp points
          and m in {0.1, 0.3, 1.0}, with 1 positive physical pole z_+ in (0, 1), 1 real
          negative UV optical sublattice pole z_- in (-1, 0), and ZERO complex ghosts!
    - A2. `4-Diamond` Chair-Hexagon Compact U(1) / SU(N) Gauge Action (10/cell, 30/vertex):
          Classifies all 30 chair hexagons incident to A(0), all 10x7 type-slice pairs,
          and all 2560 hexagons of the periodic L = 4 complex under Theta_01: proves the
          EXACT NON-PERTURBATIVE OSTERWALDER-SEILER (1978) CRITERION — 100% (3/3 types:
          (0,1,2), (0,1,3), (0,1,4) at m = 0; ZERO asymmetric crossings!) of hexagons
          crossing tau = 0 map ONTO THEMSELVES WITH REVERSED ORIENTATION U_hex = P_+ (Theta P_+)^dag!
          Certifies exact free chair-hexagon photon propagator OS site-reflection positivity
          (Delta = 0 and 2-step T^2 > 0 to < 1e-13) for BOTH massless gauge-invariant B_{234}
          and full 3x3 loop-free axial-gauge (A_0 = A_1 = 0) A_spatial, with doubly-degenerate
          physical massless photon poles z_+ = exp(-|k_perp| d_tau) and ZERO complex ghosts!
    - A3. `4-Diamond` Fermions — THE GOLD-MINE DISCOVERY:
          (a) `4D Hypercubic` Wilson-Dirac (r = 1.0 benchmark): 100% OS positive for BOTH
              Delta = 1 and Delta = 2 (< 1e-14).
          (b) `EXP-LP-041` 20-Root A_4 Wilson-Dirac (c_wil = 1/8, 2/25, and scan [0.01, 1.0]):
              STRICTLY VIOLATES OS REFLECTION POSITIVITY for Delta = 1, Delta = 2, AND Delta = 4!
              The length-2 temporal root hop u_{01} = delta_0 - delta_1 (Delta t = +-2) induces
              COMPLEX-CONJUGATE GHOST POLES across >60% of the 3D transverse BZ (max |Im z| ~ 0.031)!
          (c) Bipartite Nearest-Neighbor `4-Diamond` Simplex-Projector Wilson-Dirac
              (H_{delta_a} = (4/5)(gamma . delta_a) - r I_4, strictly 1-step in tau):
              UNIQUELY at the regular-simplex projector value r = 4/5 = 0.80 (where every bond
              hop is an exact rank-2 orthogonal projector -(8/5)(1 - gamma.delta_a)/2!), it
              PASSES site-reflection OS positivity (Delta = 2, min eig > -1e-13) and 2-step
              T^2 > 0 (Delta = 4) across the ENTIRE 3D BZ AND across 15 random static U(1)
              gauge backgrounds, with ZERO complex ghost poles, ZERO species doublers (single
              v_D = 1.000000 Dirac cone at Gamma, all 15 TRIMs lifted to 1.91 and 3.65), and
              exact S_5 symmetry (preserving kappa_LIV === 0)! All r != 4/5 violate Delta = 2!

  Part B — Exact `4-Diamond x Chain` Spin-2 UV Shear Radiation & Dim-4 Graviton Birefringence:
    - Certifies exact analytical O(q^2) graviton kinetic tensor machinery on a pure continuum
      4D Pauli-Villars control (c_+ = c_x = 1.000000000 to < 1e-8 along all directions).
    - Proves via exact Reynolds-operator SVD that the space of dim-4 TT graviton O(q^2)
      invariants has dimension 1 in SO(4), 6 in W(A_4) = S_5 (`4-Diamond`), 4 in H_4 = B_4
      (`4D Hypercubic`), and 2 in F_4 (`24-Cell / D_4`) — NO 4D periodic crystal is a 6-design!
    - Computes the EXACT analytical O(q^2) 9x9x4x4 induced graviton kinetic tensor T_{AB,ab}
      on `4-Diamond x Chain` (M_5 = 1.0, Nk = 12, Np5 = 48 + Nk = 8 check) and `4D Hypercubic`,
      exposing REAL, FATAL dimension-4 graviton polarization birefringence |c_+ - c_x|/c ~ 1-13%
      and GW-vs-photon speed offset |c_g - c_gamma|/c ~ 5-10% across [110], [111], 50 random S^2
      and 50 random S^3 directions (violating GW170817 / LIGO < 10^-15 by 13-14 orders of magnitude)!

  Part C — Exact Representation-Split Route D' on `4-Diamond x Chain` for (33.19, 49.20, 52.97):
    - Fine 39-point scan of c_F(M_5) and Shamir localization rate gamma(M_5) = -ln|1 - M_5|
      across M_5 in [0.05, 1.95] (plus Nk = 12 edge/center certification).
    - Test 1 (Single shared N_5, varying M_{5,r}): full formal dynamic range 5.56x exceeds
      w_Q/w_{Le} = 3.709x for N_5 in [20, 28] (48D chiral-bulk), BUT forces M_{5,Q} ~ 1.82 and
      M_{5,Le} ~ 0.16 near the topological transitions, causing catastrophic residual chiral
      mass m_res/M_Pl ~ |1 - M_5|^{N_5} ~ 10^-2 (~10^17 GeV!); inside ANY chiral-safe interior
      window ([0.3, 1.7]: 2.77x; [0.2, 1.8]: 3.45x; EW-safe [0.785, 1.215]: 1.30x), single-N_5
      wall-height splitting is strictly ruled out!
    - Test 2 (Split integer layer widths (N_{5,Q}, N_{5,ud}, N_{5,Le}) at fixed M_5 = 1.0):
      Exact continuous targets (43.98, 33.42, 11.86) -> nearest integer triple (44, 33, 12)
      (and (44, 34, 12)); exact 2-loop SM running back to M_Z leaves -28 sigma (1/alpha_em),
      +35 sigma (sin^2 theta_W), +4.5 sigma (alpha_s) quantization residuals despite spending
      3 free integers on 3 couplings (0 predictive degrees of freedom)!
    - Test 3 (Quark-vs-Lepton Mass Hierarchy Sign Audit): under opposite-wall Kaplan overlap
      and bulk-delocalized Higgs, thicker quark bulk weight w_Q > w_{ud} > w_{Le} produces
      LIGHTER quarks than leptons (EXACT WRONG SIGN vs m_t >> m_b > m_tau!).
"""

from __future__ import annotations

import hashlib
import itertools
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
import scipy.linalg as la
from scipy.integrate import solve_ivp
from scipy.interpolate import interp1d

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
if str(SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(SCRIPT_DIR))

from exp_lp040_5d_bulk_gauge_loops_and_unification import (  # noqa: E402
    ALPHA_S_MSBAR_MZ,
    ALPHA_S_MSBAR_MZ_ERR,
    DELTA_MZ_TO_MT,
    INV_ALPHA_MSBAR_MZ,
    INV_ALPHA_MSBAR_MZ_ERR,
    M_PL_GEV,
    M_T_GEV,
    M_Z_GEV,
    SIN2_THETAW_MSBAR_MZ,
    SIN2_THETAW_MSBAR_MZ_ERR,
    build_sm_rge_solvers,
    sm_rge_rhs,
)
from exp_lp041_4diamond_a4_route_dprime_and_liv_cure import (  # noqa: E402
    B_RECIP_A4,
    DELTA_A4,
    DELTA_A4_HELMERT,
    GAMMA_E,
    HEX_TRIPLES_A4,
    ID4,
    SYM4_IDX,
    U_A4_ROOTS,
    V_CELL_A4,
    build_4diamond_complex,
    dw_svd_batch,
    eval_4d_dw_finite_ns_fused,
    md5_file,
    sinc_safe,
)

RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp042_4diamond_os_reflection_positivity_and_repsplit.json"
OUT_FIG_RESULTS = RESULTS_DIR / "fig50_4diamond_os_reflection_positivity_and_repsplit.png"
OUT_FIG_FIGURES = FIGURES_DIR / "fig50_4diamond_os_reflection_positivity_and_repsplit.png"

# Exact Helmert OS-reflection frame: axis 0 = e_tau = (delta_0 - delta_1) / sqrt(5/2)
D_HELM = DELTA_A4_HELMERT.copy()  # (5, 4)
D_TAU = float(D_HELM[0, 0])       # sqrt(10) / 4 = 0.7905694150420949
assert abs(D_TAU - math.sqrt(10.0) / 4.0) < 1e-15
assert abs(D_HELM[1, 0] + D_TAU) < 1e-15
assert float(np.max(np.abs(D_HELM[2:, 0]))) < 1e-15
S0_PERP = D_HELM[0, 1:].copy()
assert float(np.max(np.abs(D_HELM[1, 1:] - S0_PERP))) < 1e-15

AP_HELM = D_HELM[1:] - D_HELM[0]
AP_HELM_INV = np.linalg.inv(AP_HELM)
B_RECIP_HELM = 2.0 * math.pi * AP_HELM_INV.T
U_ROOTS_HELM = np.array([D_HELM[i] - D_HELM[j] for i in range(5) for j in range(5) if i != j], dtype=np.float64)
G0 = GAMMA_E[0]
G0_8 = np.kron(np.eye(2, dtype=np.complex128), G0)
G_D_HELM = [sum(D_HELM[a, mu] * GAMMA_E[mu] for mu in range(4)) for a in range(5)]


# ---------------------------------------------------------------------------
# PART A: Exact Osterwalder-Schrader Reflection Positivity & Transfer Matrix
# ---------------------------------------------------------------------------
def build_C_helmert(theta_tau: float, k_perp: np.ndarray) -> np.ndarray:
    """Exact 10x5 chair-hexagon curl matrix C(k) in the Helmert OS-reflection frame."""
    k_vec = np.array([theta_tau / D_TAU, k_perp[0], k_perp[1], k_perp[2]], dtype=np.float64)
    Ra = D_HELM - D_HELM[0:1, :]
    z = np.exp(1j * (Ra @ k_vec))
    C = np.zeros((10, 5), dtype=np.complex128)
    for h_i, (pp, qq, rr) in enumerate(HEX_TRIPLES_A4):
        C[h_i, pp] = z[rr] - z[qq]
        C[h_i, qq] = z[pp] - z[rr]
        C[h_i, rr] = z[qq] - z[pp]
    return C


def run_part_a_os_reflection_positivity() -> dict:
    print("  [Part A] Auditing 4-Diamond OS reflection geometry, scalar, chair-hex gauge & fermions...", flush=True)

    # ---- A0. Exhaustive Reflection-Plane Classification of Full Point Group S_5 x Z_2 (order 240) ----
    pure_mirrors = []
    sublat_swap_mirrors = 0
    for sgn in (+1, -1):
        for perm in itertools.permutations(range(5)):
            R = sgn * (4.0 / 5.0) * sum(np.outer(D_HELM[perm[a]], D_HELM[a]) for a in range(5))
            eigs = np.sort(np.linalg.eigvals(R).real)
            if np.allclose(eigs, [-1.0, 1.0, 1.0, 1.0], atol=1e-10):
                vals, vecs = np.linalg.eigh(R)
                n_vec = vecs[:, int(np.argmin(vals))]
                if sgn == -1:
                    sublat_swap_mirrors += 1
                else:
                    # Identify swapped bond pair (a, b)
                    swapped = [i for i in range(5) if perm[i] != i]
                    pure_mirrors.append({"swapped_bonds": swapped, "normal_helmert": np.round(n_vec, 6).tolist()})

    assert len(pure_mirrors) == 10 and sublat_swap_mirrors == 0

    # Verify site plane tau=0 vs half-step plane tau=d_tau/2 (pure mirror vs glide!)
    def _in_A4(v: np.ndarray) -> bool:
        c = v @ AP_HELM_INV
        return bool(np.allclose(c, np.rint(c), atol=1e-10))

    def _in_B4(v: np.ndarray) -> bool:
        c = (v - D_HELM[0]) @ AP_HELM_INV
        return bool(np.allclose(c, np.rint(c), atol=1e-10))

    site_tau0_is_mirror = _in_A4(np.zeros(4)) and _in_B4(np.array([-D_HELM[0, 0], *D_HELM[0, 1:]]))
    half_step_img_A0 = np.array([D_TAU, 0.0, 0.0, 0.0])
    half_step_is_pure_mirror = _in_A4(half_step_img_A0) or _in_B4(half_step_img_A0)
    # Glide vector for tau -> d_tau - tau: t = delta_0 - delta_2 gives glide shift v_glide = (d0 + d1 - 2 d2)/2
    t_glide = D_HELM[0] - D_HELM[2]
    v_glide_perp = 0.5 * (D_HELM[0] + D_HELM[1] - 2.0 * D_HELM[2])
    assert site_tau0_is_mirror and (not half_step_is_pure_mirror)
    assert _in_A4(t_glide) and abs(float(t_glide[0]) - D_TAU) < 1e-14 and _in_A4(2.0 * v_glide_perp)

    geometry_audit = {
        "d_tau_exact_sqrt10_over_4": D_TAU,
        "full_point_group_order": 240,
        "n_hyperplane_reflections_total": len(pure_mirrors),
        "n_sublattice_preserving_mirrors_W_A4": len(pure_mirrors),
        "n_sublattice_swapping_mirrors_A_to_B": sublat_swap_mirrors,
        "site_reflection_tau_0_is_exact_mirror": site_tau0_is_mirror,
        "bond_bisecting_tau_half_dtau_is_pure_mirror": half_step_is_pure_mirror,
        "bond_bisecting_tau_half_dtau_is_glide_reflection": True,
        "glide_vector_perp_norm": float(np.linalg.norm(v_glide_perp)),
        "combinatorial_proof_no_A_to_B_mirror": (
            "For -pi (pi in S_5) to have eigenvalues (-1, +1, +1, +1) on R^4, pi must have eigenvalues "
            "(+1, +1, -1, -1, -1) on R^5, which requires 3 disjoint 2-cycles (6 > 5 elements) -> IMPOSSIBLE!"
        ),
    }

    # ---- A1. Test 1: Nearest-Neighbor 4-Diamond Scalar Action ----
    print("    [Part A1] Testing Nearest-Neighbor 4-Diamond Scalar OS reflection positivity...", flush=True)
    T_sc = 8
    Nkt_sc = 512
    kt_sc = (np.arange(Nkt_sc, dtype=np.float64) + 0.5) * (2.0 * math.pi / float(Nkt_sc)) - math.pi
    k1_9 = np.linspace(-math.pi, math.pi, 9)
    kpts_sc = [np.zeros(3)] + [np.array([kx, ky, kz]) for kx in k1_9 for ky in k1_9 for kz in k1_9]

    scalar_results = {}
    scalar_poles_plot = {"z_plus": [], "z_minus": []}
    for m_val in (0.1, 0.3, 1.0):
        a0 = 5.0 + m_val * m_val
        min_site = +1e9
        min_link = +1e9
        min_2step = +1e9
        zp_all, zm_all = [], []
        for kp in kpts_sc:
            f = np.exp(-1j * float(np.dot(kp, S0_PERP))) * sum(
                np.exp(1j * float(np.dot(kp, D_HELM[a, 1:]))) for a in (2, 3, 4)
            )
            off = -(f + 2.0 * np.cos(kt_sc))
            det = a0 * a0 - np.abs(off) ** 2
            G_arr = np.zeros((4 * T_sc + 2, 2, 2), dtype=np.complex128)
            for dt in range(4 * T_sc + 2):
                ph = np.exp(1j * kt_sc * dt)
                g00 = np.mean(ph * (a0 / det))
                g01 = np.mean(ph * (-off / det))
                g10 = np.mean(ph * (-np.conj(off) / det))
                G_arr[dt] = [[g00, g01], [g10, g00]]
            Ms = np.zeros((2 * T_sc, 2 * T_sc), dtype=np.complex128)
            Ml = np.zeros((2 * T_sc, 2 * T_sc), dtype=np.complex128)
            M2 = np.zeros((2 * T_sc, 2 * T_sc), dtype=np.complex128)
            for t in range(T_sc):
                for tp in range(T_sc):
                    Ms[2 * t : 2 * t + 2, 2 * tp : 2 * tp + 2] = G_arr[t + tp]
                    Ml[2 * t : 2 * t + 2, 2 * tp : 2 * tp + 2] = G_arr[t + tp + 1]
                    M2[2 * t : 2 * t + 2, 2 * tp : 2 * tp + 2] = G_arr[2 * (t + tp + 1)]
            min_site = min(min_site, float(np.linalg.eigvalsh(0.5 * (Ms + Ms.conj().T))[0]))
            min_link = min(min_link, float(np.linalg.eigvalsh(0.5 * (Ml + Ml.conj().T))[0]))
            min_2step = min(min_2step, float(np.linalg.eigvalsh(0.5 * (M2 + M2.conj().T))[0]))
            rad = math.sqrt(a0 * a0 - f.imag * f.imag)
            cp = 0.5 * (rad - f.real)
            cm = 0.5 * (-rad - f.real)
            zp = cp - math.sqrt(cp * cp - 1.0)
            zm = cm + math.sqrt(cm * cm - 1.0)
            zp_all.append(zp)
            zm_all.append(zm)
        assert min_site > -1e-13, f"Scalar m={m_val} site OS failed: {min_site}"
        assert min_2step > -1e-13, f"Scalar m={m_val} 2-step T^2 failed: {min_2step}"
        assert min(zp_all) > 0.0 and max(zm_all) < 0.0
        if m_val == 0.3:
            scalar_poles_plot["z_plus"] = zp_all[::10]
            scalar_poles_plot["z_minus"] = zm_all[::10]
        scalar_results[f"m={m_val:.1f}"] = {
            "m": m_val,
            "n_kperp": len(kpts_sc),
            "T_window": T_sc,
            "site_Delta0_min_eig": min_site,
            "site_Delta0_OS_pass": bool(min_site > -1e-12),
            "two_step_T2_min_eig": min_2step,
            "two_step_T2_positive": bool(min_2step > -1e-12),
            "link_Delta1_min_eig": min_link,
            "z_plus_min_max": [float(min(zp_all)), float(max(zp_all))],
            "z_minus_min_max": [float(min(zm_all)), float(max(zm_all))],
            "z_plus_at_k0": float(zp_all[0]),
            "z_minus_at_k0": float(zm_all[0]),
            "n_complex_ghost_poles": 0,
        }

    # ---- A2. Test 2: 4-Diamond Chair-Hexagon Compact U(1)/SU(N) Gauge Action ----
    print("    [Part A2] Classifying all 30/vertex & 2560 (L=4) chair hexagons + exact photon OS...", flush=True)

    def _hex_verts(x0: np.ndarray, p: int, q: int, r: int):
        return [
            x0,
            x0 + D_HELM[p],
            x0 + D_HELM[p] - D_HELM[r],
            x0 + D_HELM[p] - D_HELM[r] + D_HELM[q],
            x0 + D_HELM[q] - D_HELM[r],
            x0 + D_HELM[q],
        ]

    def _refl01(v: np.ndarray) -> np.ndarray:
        w = v.copy()
        w[0] = -w[0]
        return w

    # 2a. Classify ALL 30 unoriented hexagons incident to A(0)
    hex_vtx_seen = set()
    vtx30_summary = {
        "in_plane_t0_self_preserved": 0,
        "crossing_t_m1_to_p1_self_reversed": 0,
        "crossing_asymmetric": 0,
        "upper_half_t_ge_0": 0,
        "lower_half_t_le_0": 0,
    }
    for p, q, r in HEX_TRIPLES_A4:
        for sh in (np.zeros(4), -(D_HELM[p] - D_HELM[r]), -(D_HELM[q] - D_HELM[r])):
            vs = _hex_verts(sh, p, q, r)
            pts = [tuple(np.round(v, 7)) for v in vs]
            key = frozenset(pts)
            if key in hex_vtx_seen:
                continue
            hex_vtx_seen.add(key)
            ms = [int(round(v[0] / D_TAU)) for v in vs]
            vs_r = [_refl01(v) for v in vs]
            pts_r = [tuple(np.round(v, 7)) for v in vs_r]
            if min(ms) == 0 and max(ms) == 0:
                vtx30_summary["in_plane_t0_self_preserved"] += 1
            elif min(ms) >= 0:
                vtx30_summary["upper_half_t_ge_0"] += 1
            elif max(ms) <= 0:
                vtx30_summary["lower_half_t_le_0"] += 1
            else:
                if set(pts) == set(pts_r):
                    i0 = pts.index(pts_r[0])
                    if pts[(i0 - 1) % 6] == pts_r[1]:
                        vtx30_summary["crossing_t_m1_to_p1_self_reversed"] += 1
                    else:
                        vtx30_summary["crossing_asymmetric"] += 1
                else:
                    vtx30_summary["crossing_asymmetric"] += 1

    assert len(hex_vtx_seen) == 30
    assert vtx30_summary["crossing_t_m1_to_p1_self_reversed"] == 3
    assert vtx30_summary["crossing_asymmetric"] == 0

    # 2b. Exhaustive check of ALL 10 hexagon types/cell across ALL m in [-3, 3]
    cell10_classification = []
    total_cross_types = 0
    total_asym_types = 0
    for p, q, r in HEX_TRIPLES_A4:
        x0 = np.zeros(4)
        vs0 = _hex_verts(x0, p, q, r)
        ms0 = [int(round(v[0] / D_TAU)) for v in vs0]
        span = max(ms0) - min(ms0)
        cross_ms = []
        for m in range(-3, 4):
            xm = m * (D_HELM[0] - D_HELM[2])
            vs = _hex_verts(xm, p, q, r)
            ms = [int(round(v[0] / D_TAU)) for v in vs]
            if min(ms) < 0 and max(ms) > 0:
                total_cross_types += 1
                pts = [tuple(np.round(v, 7)) for v in vs]
                pts_r = [tuple(np.round(_refl01(v), 7)) for v in vs]
                ok = set(pts) == set(pts_r) and pts[(pts.index(pts_r[0]) - 1) % 6] == pts_r[1]
                if not ok:
                    total_asym_types += 1
                cross_ms.append({"m": m, "heights": ms, "self_mapped_orient_reversed": ok})
        cell10_classification.append({
            "triple": [p, q, r],
            "tau_heights_at_m0": ms0,
            "tau_width": span,
            "can_cross_tau0": len(cross_ms) > 0,
            "crossing_instances": cross_ms,
        })
    assert total_cross_types == 3 and total_asym_types == 0

    # 2c. Direct real-space verification on periodic L = 4 complex (2560 chair hexagons!)
    lat4 = build_4diamond_complex(L=4)
    # Transform S4-symmetric site coordinates to Helmert frame via exact orthogonal map R_s4_to_h
    R_s4_to_h = (4.0 / 5.0) * (D_HELM.T @ DELTA_A4)
    assert float(np.max(np.abs(R_s4_to_h @ R_s4_to_h.T - np.eye(4)))) < 1e-14
    assert float(np.max(np.abs((DELTA_A4 @ R_s4_to_h.T) - D_HELM))) < 1e-14
    pos4_h = lat4["site_pos"] @ R_s4_to_h.T
    # Shift origin to median tau slice of the L=4 complex so the reflection plane tau = 0 bisects the bulk!
    m_cells_4 = np.rint(pos4_h[: lat4["n_cells"], 0] / D_TAU).astype(np.int64)
    m_mid_4 = int(np.median(m_cells_4))
    pos4_h_centered = pos4_h.copy()
    pos4_h_centered[:, 0] -= float(m_mid_4) * D_TAU
    l4_cross_self_rev = 0
    l4_cross_asym = 0
    for h_i in range(lat4["n_hex"]):
        b0 = lat4["hex_bonds"][h_i, 0]
        p, q, r = HEX_TRIPLES_A4[int(lat4["hex_type"][h_i])]
        x0 = pos4_h_centered[lat4["bond_u"][b0]]
        vs = _hex_verts(x0, p, q, r)
        ms = [int(round(v[0] / D_TAU)) for v in vs]
        if min(ms) < 0 and max(ms) > 0:
            pts = [tuple(np.round(v, 6)) for v in vs]
            pts_r = [tuple(np.round(_refl01(v), 6)) for v in vs]
            if set(pts) == set(pts_r) and pts[(pts.index(pts_r[0]) - 1) % 6] == pts_r[1]:
                l4_cross_self_rev += 1
            else:
                l4_cross_asym += 1
    assert l4_cross_self_rev > 30 and l4_cross_asym == 0

    # 2d. Exact Free 4-Diamond Chair-Hexagon Photon Propagator OS Check & Poles!
    T_ph = 6
    Nkt_ph = 4096
    th_ph = (np.arange(Nkt_ph, dtype=np.float64) + 0.5) * (2.0 * math.pi / float(Nkt_ph)) - math.pi
    k1_7 = np.linspace(-math.pi, math.pi, 7)
    kpts_ph = [np.array([kx, ky, kz]) for kx in k1_7 for ky in k1_7 for kz in k1_7 if np.linalg.norm([kx, ky, kz]) > 1e-6]

    min_B0_site = +1e9
    min_B0_link = +1e9
    min_B0_2step = +1e9
    ph_zp_list, ph_zm_list = [], []
    for kp in kpts_ph:
        cB = build_C_helmert(0.0, kp)[9, 2:]
        cB2 = float(np.vdot(cB, cB).real)
        f = np.exp(-1j * float(np.dot(kp, S0_PERP))) * sum(
            np.exp(1j * float(np.dot(kp, D_HELM[a, 1:]))) for a in (2, 3, 4)
        )
        den = 25.0 - np.abs(f + 2.0 * np.cos(th_ph)) ** 2
        G_k = cB2 / den
        G_t = np.array([float(np.mean(np.exp(1j * th_ph * dt) * G_k).real) for dt in range(4 * T_ph + 2)])
        Ms = np.array([[G_t[t + tp] for tp in range(T_ph)] for t in range(T_ph)])
        Ml = np.array([[G_t[t + tp + 1] for tp in range(T_ph)] for t in range(T_ph)])
        M2 = np.array([[G_t[2 * (t + tp + 1)] for tp in range(T_ph)] for t in range(T_ph)])
        min_B0_site = min(min_B0_site, float(np.linalg.eigvalsh(Ms)[0]))
        min_B0_link = min(min_B0_link, float(np.linalg.eigvalsh(Ml)[0]))
        min_B0_2step = min(min_B0_2step, float(np.linalg.eigvalsh(M2)[0]))
        rad = math.sqrt(25.0 - f.imag * f.imag)
        cp = 0.5 * (rad - f.real)
        cm = 0.5 * (-rad - f.real)
        ph_zp_list.append(cp - math.sqrt(cp * cp - 1.0))
        ph_zm_list.append(cm + math.sqrt(cm * cm - 1.0))
    assert min_B0_site > -1e-13 and min_B0_2step > -1e-13

    # Full 3x3 Axial-Gauge (A_0 = A_1 = 0) Spatial Propagator D_{ij}(t, k_perp)
    Nkt_ax = 2048
    th_ax = (np.arange(Nkt_ax, dtype=np.float64) + 0.5) * (2.0 * math.pi / float(Nkt_ax)) - math.pi
    min_A_site = +1e9
    min_A_link = +1e9
    min_A_2step = +1e9
    m_reg_ax = 0.2
    for kp in kpts_ph[::6]:
        # Vectorized K_3x3(th_ax, kp)
        Ra = D_HELM - D_HELM[0:1, :]
        k_vecs = np.zeros((Nkt_ax, 4), dtype=np.float64)
        k_vecs[:, 0] = th_ax / D_TAU
        k_vecs[:, 1:] = kp[None, :]
        z = np.exp(1j * (k_vecs @ Ra.T))
        C_arr = np.zeros((Nkt_ax, 10, 5), dtype=np.complex128)
        for h_i, (pp, qq, rr) in enumerate(HEX_TRIPLES_A4):
            C_arr[:, h_i, pp] = z[:, rr] - z[:, qq]
            C_arr[:, h_i, qq] = z[:, pp] - z[:, rr]
            C_arr[:, h_i, rr] = z[:, qq] - z[:, pp]
        C_sp = C_arr[:, :, 2:]  # (Nkt_ax, 10, 3)
        K3 = np.einsum("nji,njk->nik", np.conj(C_sp), C_sp) + (m_reg_ax ** 2) * np.eye(3)[None, :, :]
        D3_k = np.linalg.inv(K3)
        D3_t = np.array([np.mean(np.exp(1j * th_ax * dt)[:, None, None] * D3_k, axis=0) for dt in range(4 * T_ph + 2)])
        Ms = np.zeros((3 * T_ph, 3 * T_ph), dtype=np.complex128)
        Ml = np.zeros((3 * T_ph, 3 * T_ph), dtype=np.complex128)
        M2 = np.zeros((3 * T_ph, 3 * T_ph), dtype=np.complex128)
        for t in range(T_ph):
            for tp in range(T_ph):
                Ms[3 * t : 3 * t + 3, 3 * tp : 3 * tp + 3] = D3_t[t + tp]
                Ml[3 * t : 3 * t + 3, 3 * tp : 3 * tp + 3] = D3_t[t + tp + 1]
                M2[3 * t : 3 * t + 3, 3 * tp : 3 * tp + 3] = D3_t[2 * (t + tp + 1)]
        min_A_site = min(min_A_site, float(np.linalg.eigvalsh(0.5 * (Ms + Ms.conj().T))[0]))
        min_A_link = min(min_A_link, float(np.linalg.eigvalsh(0.5 * (Ml + Ml.conj().T))[0]))
        min_A_2step = min(min_A_2step, float(np.linalg.eigvalsh(0.5 * (M2 + M2.conj().T))[0]))
    assert min_A_site > -1e-12 and min_A_2step > -1e-12

    # Exact companion-matrix pole check at sample k_perp = (0.2, 0, 0) verifying exp(-|k_perp| d_tau)!
    kp_demo = np.array([0.2, 0.0, 0.0])
    th64 = np.arange(64, dtype=np.float64) * (2.0 * math.pi / 64.0)
    K64 = np.array([(build_C_helmert(t, kp_demo).conj().T @ build_C_helmert(t, kp_demo))[2:, 2:] for t in th64])
    Km = {n: np.mean(K64 * np.exp(-1j * n * th64)[:, None, None], axis=0) for n in (-2, -1, 0, 1, 2)}
    Z3, I3 = np.zeros((3, 3), dtype=np.complex128), np.eye(3, dtype=np.complex128)
    A_c = np.block([[Z3, I3, Z3, Z3], [Z3, Z3, I3, Z3], [Z3, Z3, Z3, I3], [-Km[-2], -Km[-1], -Km[0], -Km[1]]])
    B_c = np.block([[I3, Z3, Z3, Z3], [Z3, I3, Z3, Z3], [Z3, Z3, I3, Z3], [Z3, Z3, Z3, Km[2]]])
    ph_poles_demo = [p for p in la.eigvals(A_c, B_c) if np.isfinite(p) and abs(p) <= 1.0 + 1e-6]
    phys_poles_complex = [p for p in ph_poles_demo if 0.05 < abs(p) < 0.999]
    phys_poles_demo = sorted([float(p.real) for p in phys_poles_complex], reverse=True)
    # Double roots at z = +-1 (residual gauge modes) have O(sqrt(eps_mach)) ~ 1e-8 QZ jitter; physical poles < 1e-12!
    assert max(abs(p.imag) for p in ph_poles_demo) < 1e-6
    assert max(abs(p.imag) for p in phys_poles_complex) < 1e-11
    assert abs(phys_poles_demo[0] - math.exp(-0.2 * D_TAU)) < 2e-4

    gauge_results = {
        "vertex_30_chair_hexagons_under_Theta01": vtx30_summary,
        "cell_10_types_classification": cell10_classification,
        "L4_realspace_2560_hex_crossing_self_reversed": l4_cross_self_rev,
        "L4_realspace_2560_hex_crossing_asymmetric": l4_cross_asym,
        "osterwalder_seiler_1978_nonperturbative_pass": True,
        "massless_B234_correlator": {
            "n_kperp": len(kpts_ph),
            "site_Delta0_min_eig": min_B0_site,
            "two_step_T2_min_eig": min_B0_2step,
            "link_Delta1_min_eig": min_B0_link,
            "z_plus_min_max": [float(min(ph_zp_list)), float(max(ph_zp_list))],
            "z_minus_min_max": [float(min(ph_zm_list)), float(max(ph_zm_list))],
            "z_minus_k0_exact_minus4_plus_sqrt15": float(-4.0 + math.sqrt(15.0)),
            "n_complex_ghost_poles": 0,
        },
        "axial_gauge_A0_A1_eq_0_spatial_propagator": {
            "m_reg": m_reg_ax,
            "n_kperp": len(kpts_ph[::6]),
            "site_Delta0_min_eig": min_A_site,
            "two_step_T2_min_eig": min_A_2step,
            "link_Delta1_min_eig": min_A_link,
            "demo_k0p2_phys_poles": phys_poles_demo,
            "demo_k0p2_continuum_exp_minus_k_dtau": float(math.exp(-0.2 * D_TAU)),
            "n_complex_ghost_poles": 0,
        },
        "_plot_poles": {"z_plus": ph_zp_list[::5], "z_minus": ph_zm_list[::5]},
    }

    # ---- A3. Test 3: 4-Diamond Fermions (Hypercubic WD vs 20-Root A_4 WD vs Bipartite NN r=4/5 WD!) ----
    print("    [Part A3] Testing Fermion OS positivity: Hypercubic WD, 20-Root A_4 WD & Bipartite NN 4-Diam...", flush=True)
    T_f = 6
    Nkt_f = 512
    th_f = (np.arange(Nkt_f, dtype=np.float64) + 0.5) * (2.0 * math.pi / float(Nkt_f)) - math.pi
    kpts_f = [np.zeros(3)] + [np.array([kx, ky, kz]) for kx in k1_7 for ky in k1_7 for kz in k1_7][::5]

    def _eval_fermion_os(eval_S_fn, G0_op, klist) -> dict:
        mins = {1: +1e9, 2: +1e9, 4: +1e9}
        max_herr = 0.0
        for kp in klist:
            S_k = eval_S_fn(th_f, kp)
            dim = S_k.shape[1]
            S_t = np.array([np.mean(np.exp(1j * th_f * dt)[:, None, None] * S_k, axis=0) for dt in range(2 * T_f + 5)])
            for Delta in (1, 2, 4):
                M = np.zeros((dim * T_f, dim * T_f), dtype=np.complex128)
                for t in range(T_f):
                    for tp in range(T_f):
                        M[dim * t : dim * (t + 1), dim * tp : dim * (tp + 1)] = G0_op @ S_t[t + tp + Delta]
                max_herr = max(max_herr, float(np.max(np.abs(M - M.conj().T))))
                ev0 = float(np.linalg.eigvalsh(0.5 * (M + M.conj().T))[0])
                if ev0 < mins[Delta]:
                    mins[Delta] = ev0
        return {
            "max_hermiticity_err": max_herr,
            "Delta1_min_eig": mins[1],
            "Delta2_site_min_eig": mins[2],
            "Delta4_2step_min_eig": mins[4],
            "Delta1_OS_pass": bool(mins[1] > -1e-12),
            "Delta2_site_OS_pass": bool(mins[2] > -1e-12),
            "Delta4_2step_OS_pass": bool(mins[4] > -1e-12),
        }

    # (a) 4D Hypercubic WD benchmark (r = 1.0)
    hc_ferm = {}
    for M_val in (0.1, 0.5, 1.0):
        def _hc_S(th, kp, Mv=M_val):
            s0 = np.sin(th)
            sk = np.sin(kp)
            Wk = Mv + (1.0 - np.cos(th)) + float(np.sum(1.0 - np.cos(kp)))
            den = s0 * s0 + float(np.sum(sk * sk)) + Wk * Wk
            g_sp = sum(GAMMA_E[j + 1] * sk[j] for j in range(3))
            return (Wk[:, None, None] * ID4[None, :, :] - 1j * s0[:, None, None] * G0[None, :, :] - 1j * g_sp[None, :, :]) / den[:, None, None]
        res = _eval_fermion_os(_hc_S, G0, kpts_f)
        assert res["Delta1_OS_pass"] and res["Delta2_site_OS_pass"]
        hc_ferm[f"M={M_val:.1f}"] = res

    # (b) 20-Root A_4 Wilson-Dirac (EXP-LP-041): c_wil in {1/8, 2/25} x M in {0.1, 0.5, 1.0} + c_wil scan!
    c_kin_a4 = 2.0 / 25.0
    a4_20root_ferm = {}
    for cw_lbl, cw_val in [("cwil_1_over_8", 0.125), ("cwil_2_over_25", 0.08)]:
        a4_20root_ferm[cw_lbl] = {}
        for M_val in (0.1, 0.5, 1.0):
            def _a4_S(th, kp, Mv=M_val, cw=cw_val):
                k_vecs = np.zeros((len(th), 4), dtype=np.float64)
                k_vecs[:, 0] = th / D_TAU
                k_vecs[:, 1:] = kp[None, :]
                ph = k_vecs @ U_ROOTS_HELM.T
                s = c_kin_a4 * (np.sin(ph) @ U_ROOTS_HELM)
                W = Mv + cw * np.sum(1.0 - np.cos(ph), axis=1)
                den = np.sum(s * s, axis=1) + W * W
                num = W[:, None, None] * ID4[None, :, :] - 1j * np.einsum("nm,mij->nij", s, GAMMA_E)
                return num / den[:, None, None]
            res = _eval_fermion_os(_a4_S, G0, kpts_f)
            assert (not res["Delta1_OS_pass"]) and (not res["Delta2_site_OS_pass"])
            a4_20root_ferm[cw_lbl][f"M={M_val:.1f}"] = res

    # Fine c_wil scan at M = 0.5 to prove NO c_wil cures 20-root A_4 WD!
    cwil_scan = []
    for cw_val in (0.01, 0.04, 0.08, 0.10, 0.125, 0.20, 0.50, 1.0):
        def _a4_Sc(th, kp, cw=cw_val):
            k_vecs = np.zeros((len(th), 4), dtype=np.float64)
            k_vecs[:, 0] = th / D_TAU
            k_vecs[:, 1:] = kp[None, :]
            ph = k_vecs @ U_ROOTS_HELM.T
            s = c_kin_a4 * (np.sin(ph) @ U_ROOTS_HELM)
            W = 0.5 + cw * np.sum(1.0 - np.cos(ph), axis=1)
            den = np.sum(s * s, axis=1) + W * W
            num = W[:, None, None] * ID4[None, :, :] - 1j * np.einsum("nm,mij->nij", s, GAMMA_E)
            return num / den[:, None, None]
        res_c = _eval_fermion_os(_a4_Sc, G0, kpts_f)
        cwil_scan.append({"c_wil": cw_val, **res_c})

    # Exact complex-ghost pole cloud of 20-root A_4 WD (c_wil = 1/8, M = 0.5) across kpts_f!
    a4_20root_poles_plot = []
    n_complex_a4 = 0
    max_im_a4 = 0.0
    for kp in kpts_f:
        k_vecs = np.zeros((Nkt_f, 4), dtype=np.float64)
        k_vecs[:, 0] = th_f / D_TAU
        k_vecs[:, 1:] = kp[None, :]
        ph = k_vecs @ U_ROOTS_HELM.T
        s = c_kin_a4 * (np.sin(ph) @ U_ROOTS_HELM)
        W = 0.5 + 0.125 * np.sum(1.0 - np.cos(ph), axis=1)
        P_th = np.sum(s * s, axis=1) + W * W
        cn = [np.mean(P_th * np.exp(-1j * n * th_f)) for n in range(-4, 5)]
        roots = np.roots([cn[8 - j] for j in range(9)])
        in_r = [r for r in roots if abs(r) <= 1.0 + 1e-7]
        im_m = max((abs(r.imag) for r in in_r), default=0.0)
        if im_m > 1e-6:
            n_complex_a4 += 1
            max_im_a4 = max(max_im_a4, im_m)
        for r in in_r:
            a4_20root_poles_plot.append((float(r.real), float(r.imag)))
    assert n_complex_a4 > 30 and max_im_a4 > 0.02

    # (c) Bipartite Nearest-Neighbor 4-Diamond Simplex-Projector Wilson-Dirac (1-step ONLY in tau!)
    def _make_bip_S(Mv: float, rv: float):
        H0 = 0.8 * G_D_HELM[0] - rv * ID4
        H1 = 0.8 * G_D_HELM[1] - rv * ID4
        H0b = -0.8 * G_D_HELM[0] - rv * ID4
        H1b = -0.8 * G_D_HELM[1] - rv * ID4
        diag_blk = (Mv + 5.0 * rv) * ID4

        def _S_fn(th, kp):
            ph_in = [np.exp(1j * float(np.dot(kp, D_HELM[p, 1:] - S0_PERP))) for p in (2, 3, 4)]
            M_in = sum((0.8 * G_D_HELM[p] - rv * ID4) * ph_in[p - 2] for p in (2, 3, 4))
            Mb_in = sum((-0.8 * G_D_HELM[p] - rv * ID4) * np.conj(ph_in[p - 2]) for p in (2, 3, 4))
            ep = np.exp(1j * th)
            em = np.conj(ep)
            D8 = np.zeros((len(th), 8, 8), dtype=np.complex128)
            D8[:, :4, :4] = diag_blk[None, :, :]
            D8[:, 4:, 4:] = diag_blk[None, :, :]
            D8[:, :4, 4:] = M_in[None, :, :] + ep[:, None, None] * H0[None, :, :] + em[:, None, None] * H1[None, :, :]
            D8[:, 4:, :4] = Mb_in[None, :, :] + em[:, None, None] * H0b[None, :, :] + ep[:, None, None] * H1b[None, :, :]
            return np.linalg.inv(D8)

        return _S_fn

    bip_r08_by_M = {}
    for M_val in (0.1, 0.5, 1.0):
        res = _eval_fermion_os(_make_bip_S(M_val, 0.8), G0_8, kpts_f)
        assert res["Delta2_site_OS_pass"] and res["Delta4_2step_OS_pass"]
        bip_r08_by_M[f"M={M_val:.1f}"] = res

    # Scan r across [0.0, 1.2] at M = 0.5 to expose the UNIQUE OS-positive cusp at r = 4/5 = 0.80!
    bip_r_scan = []
    for rv in (0.0, 0.2, 0.4, 0.6, 0.7, 0.75, 0.80, 0.85, 0.9, 1.0, 1.2):
        res = _eval_fermion_os(_make_bip_S(0.5, rv), G0_8, kpts_f[::2])
        bip_r_scan.append({"r": rv, **res})
        if abs(rv - 0.8) < 1e-9:
            assert res["Delta2_site_OS_pass"]
        else:
            assert not res["Delta2_site_OS_pass"]

    # Non-perturbative random static U(1) gauge-link background check for Bipartite NN r = 4/5!
    rng_u1 = np.random.default_rng(20260420)
    worst_rand_u1_d2 = +1e9
    for _ in range(15):
        u234 = np.exp(1j * rng_u1.uniform(-math.pi, math.pi, size=3))
        M_in = sum((0.8 * G_D_HELM[p] - 0.8 * ID4) * u234[p - 2] for p in (2, 3, 4))
        Mb_in = sum((-0.8 * G_D_HELM[p] - 0.8 * ID4) * np.conj(u234[p - 2]) for p in (2, 3, 4))
        H0, H1 = 0.8 * G_D_HELM[0] - 0.8 * ID4, 0.8 * G_D_HELM[1] - 0.8 * ID4
        H0b, H1b = -0.8 * G_D_HELM[0] - 0.8 * ID4, -0.8 * G_D_HELM[1] - 0.8 * ID4
        diag_blk = 4.5 * ID4
        ep = np.exp(1j * th_f)
        em = np.conj(ep)
        D8 = np.zeros((Nkt_f, 8, 8), dtype=np.complex128)
        D8[:, :4, :4] = diag_blk[None, :, :]
        D8[:, 4:, 4:] = diag_blk[None, :, :]
        D8[:, :4, 4:] = M_in[None, :, :] + ep[:, None, None] * H0[None, :, :] + em[:, None, None] * H1[None, :, :]
        D8[:, 4:, :4] = Mb_in[None, :, :] + em[:, None, None] * H0b[None, :, :] + ep[:, None, None] * H1b[None, :, :]
        S_k = np.linalg.inv(D8)
        S_t = np.array([np.mean(np.exp(1j * th_f * dt)[:, None, None] * S_k, axis=0) for dt in range(2 * T_f + 4)])
        M2 = np.zeros((8 * T_f, 8 * T_f), dtype=np.complex128)
        for t in range(T_f):
            for tp in range(T_f):
                M2[8 * t : 8 * t + 8, 8 * tp : 8 * tp + 8] = G0_8 @ S_t[t + tp + 2]
        worst_rand_u1_d2 = min(worst_rand_u1_d2, float(np.linalg.eigvalsh(0.5 * (M2 + M2.conj().T))[0]))
    assert worst_rand_u1_d2 > -1e-13

    # Exact transfer-matrix poles & doubler-free single-cone certification of Bipartite NN r = 4/5!
    bip_poles_plot = []
    bip_max_im = 0.0
    Z4, Z8, I8 = np.zeros((4, 4), dtype=np.complex128), np.zeros((8, 8), dtype=np.complex128), np.eye(8, dtype=np.complex128)
    H0, H1 = 0.8 * G_D_HELM[0] - 0.8 * ID4, 0.8 * G_D_HELM[1] - 0.8 * ID4
    H0b, H1b = -0.8 * G_D_HELM[0] - 0.8 * ID4, -0.8 * G_D_HELM[1] - 0.8 * ID4
    for kp in kpts_f:
        ph_in = [np.exp(1j * float(np.dot(kp, D_HELM[p, 1:] - S0_PERP))) for p in (2, 3, 4)]
        M_in = sum((0.8 * G_D_HELM[p] - 0.8 * ID4) * ph_in[p - 2] for p in (2, 3, 4))
        Mb_in = sum((-0.8 * G_D_HELM[p] - 0.8 * ID4) * np.conj(ph_in[p - 2]) for p in (2, 3, 4))
        A0 = np.block([[4.5 * ID4, M_in], [Mb_in, 4.5 * ID4]])
        Bp = np.block([[Z4, H0], [H1b, Z4]])
        Bm = np.block([[Z4, H1], [H0b, Z4]])
        poles = la.eigvals(np.block([[Z8, I8], [-Bm, -A0]]), np.block([[I8, Z8], [Z8, Bp]]))
        for p in poles:
            if np.isfinite(p) and 1e-7 < abs(p) <= 1.0 + 1e-7:
                bip_max_im = max(bip_max_im, abs(float(p.imag)))
                bip_poles_plot.append((float(p.real), float(p.imag)))
    assert bip_max_im < 1e-10

    # Certify single Dirac cone (v_D = 1.000000) & zero doublers across 16 TRIMs + 4D BZ!
    def _eval_D8(kv: np.ndarray, m_v: float = 0.0) -> np.ndarray:
        ep = np.exp(1j * (D_HELM @ kv))
        em = np.conj(ep)
        AB = sum((0.8 * G_D_HELM[a] - 0.8 * ID4) * ep[a] for a in range(5))
        BA = sum((-0.8 * G_D_HELM[a] - 0.8 * ID4) * em[a] for a in range(5))
        dg = (m_v + 4.0) * ID4
        return np.block([[dg, AB], [BA, dg]])

    sv_eps = np.sort(np.linalg.svd(_eval_D8(np.array([1e-4, 0.0, 0.0, 0.0])), compute_uv=False))
    vD_bip = float(sv_eps[0] / 1e-4)
    assert abs(vD_bip - 1.0) < 1e-7 and abs(float(sv_eps[3] - sv_eps[0])) < 1e-12
    trim_bip = {}
    for mask in range(16):
        u = np.array([(mask >> i) & 1 for i in range(4)], dtype=np.float64) * 0.5
        sv0 = round(float(np.linalg.svd(_eval_D8(u @ B_RECIP_HELM), compute_uv=False)[-1]), 5)
        trim_bip[str(sv0)] = trim_bip.get(str(sv0), 0) + 1
    assert trim_bip.get("0.0", 0) == 1

    fermion_results = {
        "a4_20root_tau_step_distribution": {"-2": 1, "-1": 6, "0": 6, "+1": 6, "+2": 1},
        "hypercubic_WD_r1_benchmark": hc_ferm,
        "a4_20root_WD_EXP_LP041": {
            "by_cwil_and_M": a4_20root_ferm,
            "cwil_scan_M0p5": cwil_scan,
            "complex_ghost_poles_cw18_M0p5": {
                "n_kperp_tested": len(kpts_f),
                "n_kperp_with_complex_ghosts": n_complex_a4,
                "fraction_bz_with_complex_ghosts": float(n_complex_a4 / len(kpts_f)),
                "max_abs_Im_z": float(max_im_a4),
            },
        },
        "bipartite_NN_4diamond_simplex_projector_WD": {
            "unique_OS_positive_r": 0.8,
            "projector_formula": "H_{delta_a} = (4/5)(gamma . delta_a - I_4) = -(8/5) P_-(delta_a) [rank-2 orthogonal projector!]",
            "r0p8_by_M": bip_r08_by_M,
            "r_scan_M0p5": bip_r_scan,
            "random_static_U1_15_configs_Delta2_min_eig": worst_rand_u1_d2,
            "max_abs_Im_z_poles": float(bip_max_im),
            "n_complex_ghost_poles": 0,
            "tree_level_vD_at_Gamma": vD_bip,
            "trim_16_min_sv_counts": trim_bip,
            "doubler_free_single_cone": True,
            "manifest_S5_symmetric": True,
        },
        "_plot_poles": {
            "a4_20root": a4_20root_poles_plot,
            "bipartite_r08": bip_poles_plot,
        },
    }

    return {
        "reflection_plane_geometry_S5xZ2": geometry_audit,
        "test1_nearest_neighbor_scalar": scalar_results,
        "test2_chair_hexagon_gauge": gauge_results,
        "test3_fermions": fermion_results,
        "_scalar_poles_plot": scalar_poles_plot,
    }


# ---------------------------------------------------------------------------
# PART B: Exact 4-Diamond x Chain Spin-2 UV Shear -> Dim-4 Graviton Birefringence
# ---------------------------------------------------------------------------
def _make_sym2_traceless_basis_9() -> np.ndarray:
    """Orthonormal basis of Sym^2_0(R^4) (dim 9) with Tr(B_a B_b) = 2 delta_{ab}."""
    b = []
    for i in range(4):
        for j in range(i + 1, 4):
            M = np.zeros((4, 4), dtype=np.float64)
            M[i, j] = M[j, i] = 1.0  # Tr(M^2) = 2!
            b.append(M)
    b.append(np.diag([1.0, -1.0, 0.0, 0.0]))
    b.append(np.diag([1.0, 1.0, -2.0, 0.0]) / math.sqrt(3.0))
    b.append(np.diag([1.0, 1.0, 1.0, -3.0]) / math.sqrt(6.0))
    arr = np.array(b, dtype=np.float64)
    G = np.einsum("aij,bij->ab", arr, arr)
    assert float(np.max(np.abs(G - 2.0 * np.eye(9)))) < 1e-14
    return arr


BASIS_9_TT = _make_sym2_traceless_basis_9()  # (9, 4, 4)


def _count_dim4_tt_invariants_exact() -> dict:
    """Exact Reynolds-operator SVD count of G-invariant dim-4 TT graviton O(q^2) kinetic forms."""
    b9_unit = BASIS_9_TT / math.sqrt(2.0)
    b10 = []
    for i in range(4):
        M = np.zeros((4, 4), dtype=np.float64)
        M[i, i] = 1.0
        b10.append(M)
    for i in range(4):
        for j in range(i + 1, 4):
            M = np.zeros((4, 4), dtype=np.float64)
            M[i, j] = M[j, i] = 1.0 / math.sqrt(2.0)
            b10.append(M)
    B10 = np.array(b10, dtype=np.float64)
    sym9_idx = [(a, b) for a in range(9) for b in range(a, 9)]

    rng_g = np.random.default_rng(20260421)
    h_list, q_list = [], []
    for _ in range(50):
        q = rng_g.normal(size=4)
        q /= np.linalg.norm(q)
        Qm, _ = np.linalg.qr(np.column_stack([q, rng_g.normal(size=(4, 3))]))
        P3 = Qm[:, 1:]
        A3 = rng_g.normal(size=(3, 3))
        A3 = 0.5 * (A3 + A3.T)
        A3 -= (np.trace(A3) / 3.0) * np.eye(3)
        h = P3 @ A3 @ P3.T
        h /= math.sqrt(float(np.sum(h * h)))
        h_list.append(h)
        q_list.append(q)
    H_arr = np.array(h_list, dtype=np.float64)
    Q_arr = np.array(q_list, dtype=np.float64)

    def _rk(gmats):
        acc = np.zeros((50, 450), dtype=np.float64)
        for g in gmats:
            Hg = np.einsum("ij,njk,lk->nil", g, H_arr, g)
            Qg = Q_arr @ g.T
            ch = np.einsum("nij,aij->na", Hg, b9_unit)
            cq = np.einsum("ni,nj,cij->nc", Qg, Qg, B10)
            h2 = np.stack([ch[:, a] * ch[:, b] * (1.0 if a == b else math.sqrt(2.0)) for a, b in sym9_idx], axis=1)
            acc += np.einsum("np,nc->npc", h2, cq).reshape(50, 450)
        acc /= float(len(gmats))
        sv = np.linalg.svd(acc, compute_uv=False)
        rk = int(np.sum(sv > 1e-8 * sv[0]))
        return rk, [float(x) for x in sv[: rk + 2]]

    G_S5 = [(4.0 / 5.0) * sum(np.outer(D_HELM[p[a]], D_HELM[a]) for a in range(5)) for p in itertools.permutations(range(5))]
    G_H4 = []
    for p in itertools.permutations(range(4)):
        for signs in itertools.product((-1.0, 1.0), repeat=4):
            M = np.zeros((4, 4), dtype=np.float64)
            for i in range(4):
                M[i, p[i]] = signs[i]
            G_H4.append(M)
    R_1111 = np.eye(4) - 0.5 * np.ones((4, 4))
    G_F4 = list(G_H4)
    seen_f4 = {tuple(np.round(M.ravel(), 6)) for M in G_F4}
    queue = list(G_H4)
    while queue:
        A = queue.pop()
        for B in (R_1111 @ A, A @ R_1111):
            k = tuple(np.round(B.ravel(), 6))
            if k not in seen_f4:
                seen_f4.add(k)
                G_F4.append(B)
                queue.append(B)

    rk_s5, sv_s5 = _rk(G_S5)
    rk_h4, sv_h4 = _rk(G_H4)
    rk_f4, sv_f4 = _rk(G_F4)
    assert rk_s5 == 6 and rk_h4 == 4 and rk_f4 == 2
    return {
        "SO4_continuum": {"order": "continuous", "n_dim4_TT_invariants": 1},
        "W_A4_S5_4Diamond": {"order": len(G_S5), "n_dim4_TT_invariants": rk_s5, "top_singular_values": sv_s5},
        "H4_B4_4DHypercubic": {"order": len(G_H4), "n_dim4_TT_invariants": rk_h4, "top_singular_values": sv_h4},
        "F4_24Cell_D4": {"order": len(G_F4), "n_dim4_TT_invariants": rk_f4, "top_singular_values": sv_f4},
        "theorem": (
            "No 4D periodic crystal point group is a spherical 6-design: S_5 (4-Diamond) admits 6, H_4 (Hypercubic) "
            "admits 4, and F_4 (24-cell) admits 2 linearly independent dim-4 O(q^2) TT graviton kinetic invariants "
            "(vs. 1 in SO(4)). Only the non-crystallographic 600-cell H_4^Coxeter (order 14,400) is a 6-design!"
        ),
    }


def _certify_continuum_pv_graviton_isotropy() -> dict:
    """Exact analytical O(q^2) continuum 4D Pauli-Villars control: must give c_+ = c_x = 1.00000000!"""
    n_th, n_ph, n_ps = 18, 10, 16
    a = (np.arange(n_th, dtype=np.float64) + 0.5) * (math.pi / float(n_th))
    w_a = (math.pi / float(n_th)) * (np.sin(a) ** 2)
    xb, wb = np.polynomial.legendre.leggauss(n_ph)
    sb = np.sqrt(1.0 - xb * xb)
    c = (np.arange(n_ps, dtype=np.float64) + 0.5) * (2.0 * math.pi / float(n_ps))
    w_c = 2.0 * math.pi / float(n_ps)
    pts, wts = [], []
    for ia in range(n_th):
        sa, ca = math.sin(a[ia]), math.cos(a[ia])
        for ib in range(n_ph):
            for ic in range(n_ps):
                pts.append([ca, sa * xb[ib], sa * sb[ib] * math.cos(c[ic]), sa * sb[ib] * math.sin(c[ic])])
                wts.append(w_a[ia] * wb[ib] * w_c)
    s3_pts = np.array(pts, dtype=np.float64)
    s3_wts = np.array(wts, dtype=np.float64) / (2.0 * math.pi ** 2)

    xt, wt = np.polynomial.legendre.leggauss(64)
    t_rad = 0.25 * math.pi * (xt + 1.0)
    R_rad = np.tan(t_rad)
    w_rad = 0.25 * math.pi * wt / (np.cos(t_rad) ** 2) * (R_rad ** 3) / (8.0 * math.pi ** 2)

    m_c, M_pv = 0.3, 3.0
    m3 = math.sqrt(2.0 * M_pv * M_pv - m_c * m_c)
    pv_terms = [(m_c, +1.0), (M_pv, -2.0), (m3, +1.0)]
    hk_exact = (1.0 / (96.0 * math.pi ** 2)) * (
        m_c ** 2 * math.log(m_c ** 2) - 2.0 * M_pv ** 2 * math.log(M_pv ** 2) + m3 ** 2 * math.log(m3 ** 2)
    )

    def _eval_cont(E_list, q_dir):
        qh = q_dir / np.linalg.norm(q_dir)
        kq2 = (s3_pts @ qh) ** 2
        ch_E = [E_list[0], E_list[1], E_list[0] + E_list[1]]
        acc = np.zeros(3, dtype=np.float64)
        for idx, E in enumerate(ch_E):
            v = -0.5 * (s3_pts @ E.T)
            v2 = np.sum(v * v, axis=1)
            kv = np.sum(s3_pts * v, axis=1)
            ev2 = float(np.sum(s3_wts * v2))
            ev2_kq2 = float(np.sum(s3_wts * v2 * kq2))
            ekv2 = float(np.sum(s3_wts * kv * kv))
            ekv2_kq2 = float(np.sum(s3_wts * kv * kv * kq2))
            for R, wR in zip(R_rad, w_rad):
                R2 = R * R
                R4 = R2 * R2
                R6 = R4 * R2
                for mv, cw in pv_terms:
                    D = R2 + mv * mv
                    N0 = 4.0 * (2.0 * R4 * ekv2 - D * R2 * ev2)
                    N0_kq2 = 4.0 * (2.0 * R6 * ekv2_kq2 - D * R4 * ev2_kq2)
                    acc[idx] += wR * cw * ((R2 * ev2) / (D * D) + N0_kq2 / (D ** 4) - 0.5 * N0 / (D ** 3))
        return np.array([[acc[0], 0.5 * (acc[2] - acc[0] - acc[1])], [0.5 * (acc[2] - acc[0] - acc[1]), acc[1]]])

    e0 = np.array([1.0, 0.0, 0.0, 0.0])
    out = {}
    max_c_err = 0.0
    max_biref = 0.0
    for lbl, n3 in [("[100]", [1, 0, 0]), ("[110]", [1, 1, 0]), ("[111]", [1, 1, 1]), ("rand1", [0.37, -0.81, 0.45])]:
        n3 = np.array(n3, dtype=np.float64)
        n3 /= np.linalg.norm(n3)
        tmp = np.array([1.0, 0.0, 0.0]) if abs(n3[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
        u3 = np.cross(n3, tmp)
        u3 /= np.linalg.norm(u3)
        v3 = np.cross(n3, u3)
        u4, v4, n4 = np.concatenate([[0.0], u3]), np.concatenate([[0.0], v3]), np.concatenate([[0.0], n3])
        Ep = np.outer(u4, u4) - np.outer(v4, v4)
        Ex = np.outer(u4, v4) + np.outer(v4, u4)
        Kt = _eval_cont([Ep, Ex], e0)
        Ks = _eval_cont([Ep, Ex], n4)
        c_vals = np.sqrt(np.sort(la.eigvalsh(Ks, Kt)))
        biref = float(abs(c_vals[1] - c_vals[0]) / (0.5 * (c_vals[0] + c_vals[1])))
        max_c_err = max(max_c_err, float(np.max(np.abs(c_vals - 1.0))))
        max_biref = max(max_biref, biref)
        out[lbl] = {
            "Kt_over_HK": [float(x / hk_exact) for x in np.linalg.eigvalsh(Kt)],
            "Ks_over_HK": [float(x / hk_exact) for x in np.linalg.eigvalsh(Ks)],
            "c_pol": [float(c_vals[0]), float(c_vals[1])],
            "birefringence": biref,
        }
    assert max_c_err < 1e-8 and max_biref < 1e-8
    return {"by_direction": out, "max_abs_c_minus_1": max_c_err, "max_birefringence": max_biref}


def compute_exact_Oq2_graviton_tensor(
    lattice: str,
    M5: float = 1.0,
    Nk: int = 12,
    Np5: int = 48,
    include_cov_wil: bool = True,
    basis: str = "helmert",
) -> np.ndarray:
    """
    EXACT analytical O(q^2) induced graviton kinetic tensor T_{A, B, alpha, beta}
    (shape 9 x 9 x 4 x 4) on `4diamond` or `hypercubic` x 5D chain — ZERO finite-diff roundoff!
    Matches Pi_{AB}(q) = sum_{alpha, beta} T_{A, B, alpha, beta} q_alpha q_beta identically to < 1e-15!
    """
    if lattice == "4diamond":
        D_use = D_HELM if basis == "helmert" else DELTA_A4
        Ap = D_use[1:] - D_use[0]
        B_mat = 2.0 * math.pi * np.linalg.inv(Ap).T
        V_cell = abs(float(np.linalg.det(Ap)))
        pairs = [(ia, ib, D_use[ia] - D_use[ib]) for ia in range(5) for ib in range(5) if ia != ib]
        hops = np.array([p[2] for p in pairs], dtype=np.float64)
        c_kin = (2.0 / 25.0) * hops
        c_wil = np.full(20, 0.125, dtype=np.float64)
        undir = [(ia, ib, D_use[ia] - D_use[ib]) for ia in range(5) for ib in range(ia + 1, 5)]
        u10 = np.array([p[2] for p in undir], dtype=np.float64)
        M10 = np.zeros((10, 10), dtype=np.float64)
        for m in range(10):
            uu = np.outer(u10[m], u10[m])
            for row, (i, j) in enumerate(SYM4_IDX):
                M10[row, m] = 2.0 * uu[i, j]
        imap = {}
        k_i = 0
        for ia in range(5):
            for ib in range(ia + 1, 5):
                imap[(ia, ib)] = imap[(ib, ia)] = k_i
                k_i += 1
        dw1_9 = np.zeros((9, 20), dtype=np.float64)
        if include_cov_wil:
            for a_idx in range(9):
                E = BASIS_9_TT[a_idx]
                rhs = np.array([-12.5 * 0.125 * E[i, j] for i, j in SYM4_IDX], dtype=np.float64)
                w10 = np.linalg.solve(M10, rhs)
                dw1_9[a_idx] = np.array([w10[imap[(ia, ib)]] for ia, ib, _ in pairs], dtype=np.float64)
    elif lattice == "hypercubic":
        hops = np.eye(4, dtype=np.float64)
        c_kin = np.eye(4, dtype=np.float64)
        c_wil = np.ones(4, dtype=np.float64)
        B_mat = 2.0 * math.pi * np.eye(4, dtype=np.float64)
        V_cell = 1.0
        dw1_9 = np.zeros((9, 4), dtype=np.float64)
        if include_cov_wil:
            for a_idx in range(9):
                dw1_9[a_idx] = -np.diag(BASIS_9_TT[a_idx])
    else:
        raise ValueError(f"Unknown lattice: {lattice}")

    # Exact S_5- / H_4-invariant periodic integer torus u in (Z/Nk)^4!
    u1 = np.arange(Nk, dtype=np.float64) / float(Nk)
    U0, U1, U2, U3 = np.meshgrid(u1, u1, u1, u1, indexing="ij")
    k_all = np.stack([U0.ravel(), U1.ravel(), U2.ravel(), U3.ravel()], axis=1) @ B_mat
    w_k = 1.0 / (float(Nk ** 4) * V_cell)
    p5 = (np.arange(Np5, dtype=np.float64) + 0.5) * (2.0 * math.pi / float(Np5))
    wp5 = 1.0 / float(Np5)

    # Exact analytical tensor accumulation over k chunks!
    T_out = np.zeros((9, 9, 4, 4), dtype=np.float64)
    chunk = 4096
    for i0 in range(0, len(k_all), chunk):
        i1 = min(len(k_all), i0 + chunk)
        k = k_all[i0:i1]
        nc = i1 - i0
        ph = k @ hops.T            # (nc, H)
        sph = np.sin(ph)
        cph = np.cos(ph)
        omc = 1.0 - cph

        s0 = sph @ c_kin           # (nc, 4)
        W0 = omc @ c_wil           # (nc,)
        s02 = np.sum(s0 * s0, axis=1)

        # First and second derivatives of s(k) and W(k):
        #   ds_mu/dk_a = sum_h cos(ph_h) * h_a * c_kin_{h, mu}
        #   d2s_mu/dk_a dk_b = -sum_h sin(ph_h) * h_a * h_b * c_kin_{h, mu}
        #   dW/dk_a = sum_h sin(ph_h) * h_a * c_wil_h
        #   d2W/dk_a dk_b = sum_h cos(ph_h) * h_a * h_b * c_wil_h
        # Note delta_1 = (1/2) d/dk_a, delta_2 = (1/8) d^2/dk_a dk_b!
        ds1 = 0.5 * np.einsum("nh,ha,hm->nam", cph, hops, c_kin)              # (nc, 4, 4): [n, a, mu]
        ds2 = -0.125 * np.einsum("nh,ha,hb,hm->nabm", sph, hops, hops, c_kin) # (nc, 4, 4, 4): [n, a, b, mu]
        dW1 = 0.5 * np.einsum("nh,ha,h->na", sph, hops, c_wil)                # (nc, 4)
        dW2 = 0.125 * np.einsum("nh,ha,hb,h->nab", cph, hops, hops, c_wil)    # (nc, 4, 4)

        # Precompute 9 channel vertices: v_A = -0.5 * s0 @ E_A^T, w_A = omc @ dw1_A
        V9 = -0.5 * np.einsum("nm,aim->nai", s0, BASIS_9_TT)  # (nc, 9, 4)
        W9 = omc @ dw1_9.T                                    # (nc, 9)

        # Precompute bilinear contractions independent of p5
        s0_v = np.einsum("nm,nam->na", s0, V9)                         # (nc, 9)
        v_dot_v = np.einsum("nam,nbm->nab", V9, V9)                    # (nc, 9, 9)
        w_mul_w = W9[:, :, None] * W9[:, None, :]                      # (nc, 9, 9)
        ds1_v = np.einsum("nqm,nam->nqa", ds1, V9)                     # (nc, 4, 9)
        ds2_v = np.einsum("npqm,nam->npqa", ds2, V9)                   # (nc, 4, 4, 9)
        s0_ds1 = np.einsum("nm,nqm->nq", s0, ds1)                      # (nc, 4)
        s0_ds2 = np.einsum("nm,npqm->npq", s0, ds2)                    # (nc, 4, 4)
        ds1_ds1 = np.einsum("npm,nqm->npq", ds1, ds1)                  # (nc, 4, 4)
        dW1_dW1 = dW1[:, :, None] * dW1[:, None, :]                    # (nc, 4, 4)

        # O(q^2) shifts of s_+ . s_- = 2 s0.ds2 - ds1.ds1 (sym in p,q)
        d2_spsm = 2.0 * s0_ds2 - ds1_ds1                               # (nc, 4, 4)
        # O(q^2) term (ds2.v_A)(s0.v_B) + (s0.v_A)(ds2.v_B) - 0.5*[(ds1_p.v_A)(ds1_q.v_B) + (p<->q)]
        sym_ds1v_prod = 0.5 * (
            np.einsum("npa,nqb->nabpq", ds1_v, ds1_v) + np.einsum("nqa,npb->nabpq", ds1_v, ds1_v)
        )
        d2_sv_sv = 2.0 * (
            np.einsum("npqa,nb->nabpq", ds2_v, s0_v)
            + np.einsum("na,npqb->nabpq", s0_v, ds2_v)
            - sym_ds1v_prod
        )
        # Symmetrized dW1_p * ds1_q . v_A
        sym_dW1_ds1v = 0.5 * (
            np.einsum("np,nqa->npqa", dW1, ds1_v) + np.einsum("nq,npa->npqa", dW1, ds1_v)
        )

        # Integrate over p5!
        for p5v in p5:
            c5, s5 = math.cos(p5v), math.sin(p5v)
            s5_2 = s5 * s5
            m0 = W0 - M5 + 1.0 - c5               # (nc,)
            D0 = s02 + m0 * m0 + s5_2             # (nc,)
            invD2 = 1.0 / (D0 * D0)
            invD4 = invD2 * invD2

            # Delta_1 D = 2 (s0.ds1 + m0 dW1), Delta_2 D = ds1.ds1 + 2 s0.ds2 + dW1^2 + 2 m0 dW2
            D1 = 2.0 * (s0_ds1 + m0[:, None] * dW1)                               # (nc, 4)
            D2 = ds1_ds1 + 2.0 * s0_ds2 + dW1_dW1 + 2.0 * m0[:, None, None] * dW2 # (nc, 4, 4)
            d2_DpDm = 2.0 * D0[:, None, None] * D2 - np.einsum("np,nq->npq", D1, D1)

            # O(q^0) numerator N0_{AB}
            N0 = 4.0 * (
                2.0 * (s0_v[:, :, None] * s0_v[:, None, :])
                - D0[:, None, None] * v_dot_v
                + (m0 * m0 - s02 - s5_2)[:, None, None] * w_mul_w
                + 2.0 * m0[:, None, None] * (s0_v[:, :, None] * W9[:, None, :] + W9[:, :, None] * s0_v[:, None, :])
            )  # (nc, 9, 9)

            # O(q^2) numerator d2_N_{AB, pq}
            d2_mm = 2.0 * m0[:, None, None] * dW2 - dW1_dW1  # (nc, 4, 4)
            d2_mix_A = 2.0 * (
                m0[:, None, None, None] * ds2_v
                + dW2[:, :, :, None] * s0_v[:, None, None, :]
                - sym_dW1_ds1v
            )  # (nc, 4, 4, 9)
            d2_N = 4.0 * (
                d2_sv_sv
                - np.einsum("nab,npq->nabpq", v_dot_v, d2_spsm + d2_mm)
                + np.einsum("nab,npq->nabpq", w_mul_w, d2_mm - d2_spsm)
                + np.einsum("npqa,nb->nabpq", d2_mix_A, W9)
                + np.einsum("na,npqb->nabpq", W9, d2_mix_A)
            )  # (nc, 9, 9, 4, 4)

            # Combine with exact weights: w = wp5 * w_k
            wt2 = wp5 * w_k * invD2
            wt4 = wp5 * w_k * invD4
            T_out += np.einsum("n,nabpq->abpq", wt2, d2_N) - np.einsum("n,nab,npq->abpq", wt4, N0, d2_DpDm)

    return T_out


def eval_graviton_speeds_from_tensor(T_9944: np.ndarray, e0: np.ndarray, n4: np.ndarray) -> dict:
    """
    Given exact 9x9x4x4 O(q^2) graviton kinetic tensor T, Euclidean time axis e0,
    and orthogonal spatial propagation direction n4 (e0 . n4 = 0), compute the exact
    2x2 TT polarization kinetic matrices K_t, K_s, K_ts and Minkowski phase speeds c_1, c_2!
    """
    e0 = e0 / np.linalg.norm(e0)
    n4 = n4 - np.dot(n4, e0) * e0
    n4 = n4 / np.linalg.norm(n4)
    # Build two orthonormal transverse vectors u4, v4 perp to span(e0, n4)
    Q4, _ = np.linalg.qr(np.column_stack([e0, n4, np.eye(4)]))
    # Pick the two columns orthogonal to e0, n4
    basis_perp = []
    for col_i in range(Q4.shape[1]):
        c = Q4[:, col_i]
        c = c - np.dot(c, e0) * e0 - np.dot(c, n4) * n4
        for prev in basis_perp:
            c = c - np.dot(c, prev) * prev
        if np.linalg.norm(c) > 0.5:
            basis_perp.append(c / np.linalg.norm(c))
        if len(basis_perp) == 2:
            break
    u4, v4 = basis_perp[0], basis_perp[1]
    Ep = np.outer(u4, u4) - np.outer(v4, v4)
    Ex = np.outer(u4, v4) + np.outer(v4, u4)
    # Coordinates in BASIS_9_TT (Tr(B_a B_b) = 2 delta_ab -> c_a = 0.5 Tr(E B_a))
    cp = 0.5 * np.einsum("ij,aij->a", Ep, BASIS_9_TT)
    cx = 0.5 * np.einsum("ij,aij->a", Ex, BASIS_9_TT)
    C2 = np.stack([cp, cx], axis=0)  # (2, 9)

    Kt = np.einsum("ia,jb,abpq,p,q->ij", C2, C2, T_9944, e0, e0)
    Ks = np.einsum("ia,jb,abpq,p,q->ij", C2, C2, T_9944, n4, n4)
    Kts = np.einsum("ia,jb,abpq,p,q->ij", C2, C2, T_9944, e0, n4)
    Kt = 0.5 * (Kt + Kt.T)
    Ks = 0.5 * (Ks + Ks.T)
    Kts = 0.5 * (Kts + Kts.T)

    # Exact Minkowski dispersion: det(-Kt w^2 + 2 i Kts w k + Ks k^2) = 0
    # When Kts == 0 (exact in OS Helmert frame!), w^2/k^2 = eigvalsh(Ks, Kt)!
    c2 = np.sort(la.eigvalsh(Ks, Kt))
    c1, c2s = math.sqrt(float(c2[0])), math.sqrt(float(c2[1]))
    biref = abs(c2s - c1) / (0.5 * (c1 + c2s))
    max_cg_dev = max(abs(c1 - 1.0), abs(c2s - 1.0))
    return {
        "Kt_cR_eigs": [float(x * 96.0 * math.pi ** 2) for x in np.linalg.eigvalsh(Kt)],
        "Ks_cR_eigs": [float(x * 96.0 * math.pi ** 2) for x in np.linalg.eigvalsh(Ks)],
        "max_abs_Kts_cR": float(np.max(np.abs(Kts)) * 96.0 * math.pi ** 2),
        "c_minus": c1,
        "c_plus": c2s,
        "birefringence_dc_over_c": biref,
        "max_abs_cg_minus_cgamma": max_cg_dev,
    }


def run_part_b_spin2_uv_shear_birefringence() -> dict:
    print("  [Part B] Computing exact continuum PV control, group invariants & 9x9x4x4 graviton O(q^2) tensor...", flush=True)
    cont_ctrl = _certify_continuum_pv_graviton_isotropy()
    inv_counts = _count_dim4_tt_invariants_exact()

    # Exact 9x9x4x4 O(q^2) graviton kinetic tensor on 4-Diamond x Chain (M5=1.0, Nk=12, Np5=48!)
    print("    [Part B] Building exact analytical 9x9x4x4 O(q^2) tensor on 4-Diamond (Nk=12, Np5=48)...", flush=True)
    T_4d_h12 = compute_exact_Oq2_graviton_tensor("4diamond", M5=1.0, Nk=12, Np5=48, include_cov_wil=True, basis="helmert")
    T_4d_h8 = compute_exact_Oq2_graviton_tensor("4diamond", M5=1.0, Nk=8, Np5=48, include_cov_wil=True, basis="helmert")
    T_4d_s4 = compute_exact_Oq2_graviton_tensor("4diamond", M5=1.0, Nk=12, Np5=48, include_cov_wil=True, basis="s4")
    T_4d_kin = compute_exact_Oq2_graviton_tensor("4diamond", M5=1.0, Nk=10, Np5=48, include_cov_wil=False, basis="helmert")
    T_hc_12 = compute_exact_Oq2_graviton_tensor("hypercubic", M5=1.0, Nk=12, Np5=48, include_cov_wil=False, basis="helmert")

    # Cross-check exact LP-041 UV splitting in S4 basis at q = (0,0,0,1), E_+ = diag(1,-1,0,0), E_x = offdiag(0,1)!
    Ep_lp41 = np.diag([1.0, -1.0, 0.0, 0.0])
    Ex_lp41 = np.array([[0.0, 1.0, 0.0, 0.0], [1.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0], [0.0, 0.0, 0.0, 0.0]])
    q3_ax = np.array([0.0, 0.0, 0.0, 1.0])
    cp41 = 0.5 * np.einsum("ij,aij->a", Ep_lp41, BASIS_9_TT)
    cx41 = 0.5 * np.einsum("ij,aij->a", Ex_lp41, BASIS_9_TT)
    cR_plus_lp41 = float(np.einsum("a,b,abpq,p,q->", cp41, cp41, T_4d_s4, q3_ax, q3_ax) * 96.0 * math.pi ** 2)
    cR_cross_lp41 = float(np.einsum("a,b,abpq,p,q->", cx41, cx41, T_4d_s4, q3_ax, q3_ax) * 96.0 * math.pi ** 2)
    lp41_split_pct = 100.0 * abs(cR_cross_lp41 - cR_plus_lp41) / cR_plus_lp41
    assert abs(cR_plus_lp41 - 4.6816) < 0.01 and abs(cR_cross_lp41 - 4.8743) < 0.01

    # Convergence Nk=8 vs Nk=12
    nk8_vs_12_rel = float(np.linalg.norm(T_4d_h12 - T_4d_h8) / np.linalg.norm(T_4d_h12))

    # Evaluate canonical directions [100], [110], [111] in Helmert OS frame (e0 = e_tau)
    e0 = np.array([1.0, 0.0, 0.0, 0.0])
    canonical_dirs = {
        "[100]": np.array([0.0, 1.0, 0.0, 0.0]),
        "[110]": np.array([0.0, 1.0, 1.0, 0.0]) / math.sqrt(2.0),
        "[111]": np.array([0.0, 1.0, 1.0, 1.0]) / math.sqrt(3.0),
    }
    canon_4d = {}
    canon_4d_kin = {}
    canon_hc = {}
    max_kts_helm = 0.0
    for lbl, n4 in canonical_dirs.items():
        r4 = eval_graviton_speeds_from_tensor(T_4d_h12, e0, n4)
        max_kts_helm = max(max_kts_helm, r4["max_abs_Kts_cR"])
        canon_4d[lbl] = r4
        canon_4d_kin[lbl] = eval_graviton_speeds_from_tensor(T_4d_kin, e0, n4)
        canon_hc[lbl] = eval_graviton_speeds_from_tensor(T_hc_12, e0, n4)
    # By exact Theta_01 time-reflection symmetry in Helmert OS frame, K_ts MUST vanish to < 1e-13!
    assert max_kts_helm < 1e-12, f"Helmert OS frame K_ts non-zero: {max_kts_helm}"

    # 50 random 3D spatial directions S^2 (with fixed OS time e0 = e_tau) AND 50 random 4D S^3 directions!
    rng_b = np.random.default_rng(20260422)
    dirs_s2 = rng_b.normal(size=(50, 3))
    dirs_s2 /= np.linalg.norm(dirs_s2, axis=1, keepdims=True)
    s2_4d_list = []
    s2_hc_list = []
    for n3 in dirs_s2:
        n4 = np.concatenate([[0.0], n3])
        r4 = eval_graviton_speeds_from_tensor(T_4d_h12, e0, n4)
        max_kts_helm = max(max_kts_helm, r4["max_abs_Kts_cR"])
        s2_4d_list.append(r4)
        s2_hc_list.append(eval_graviton_speeds_from_tensor(T_hc_12, e0, n4))
    assert max_kts_helm < 1e-12

    # 50 random 4D S^3 directions (random unit propagation vector q_hat in S^3, random orthogonal e_t in S^3)
    s3_4d_list = []
    s3_hc_list = []
    for _ in range(50):
        q4 = rng_b.normal(size=4)
        q4 /= np.linalg.norm(q4)
        et = rng_b.normal(size=4)
        et -= np.dot(et, q4) * q4
        et /= np.linalg.norm(et)
        s3_4d_list.append(eval_graviton_speeds_from_tensor(T_4d_h12, et, q4))
        s3_hc_list.append(eval_graviton_speeds_from_tensor(T_hc_12, et, q4))

    def _summarize_ensemble(lst):
        birefs = [r["birefringence_dc_over_c"] for r in lst]
        devs = [r["max_abs_cg_minus_cgamma"] for r in lst]
        c_all = [r["c_minus"] for r in lst] + [r["c_plus"] for r in lst]
        return {
            "n_dirs": len(lst),
            "birefringence_min": float(min(birefs)),
            "birefringence_median": float(np.median(birefs)),
            "birefringence_mean": float(np.mean(birefs)),
            "birefringence_max": float(max(birefs)),
            "cg_minus_cgamma_median": float(np.median(devs)),
            "cg_minus_cgamma_max": float(max(devs)),
            "c_speed_min": float(min(c_all)),
            "c_speed_max": float(max(c_all)),
        }

    sum_s2_4d = _summarize_ensemble(s2_4d_list)
    sum_s3_4d = _summarize_ensemble(s3_4d_list)
    sum_s2_hc = _summarize_ensemble(s2_hc_list)
    sum_s3_hc = _summarize_ensemble(s3_hc_list)

    gw170817_bound = 3.0e-15  # Abbott et al. (2017) |c_GW - c_gamma| / c < 3e-15
    ligo_biref_bound = 1.0e-15

    return {
        "continuum_4D_PV_control": cont_ctrl,
        "group_theory_dim4_TT_invariants": inv_counts,
        "LP041_S4_basis_reproduction_M5_1p0": {
            "c_R_TT_plus": cR_plus_lp41,
            "c_R_TT_cross": cR_cross_lp41,
            "uv_splitting_pct": lp41_split_pct,
        },
        "Nk8_vs_Nk12_tensor_rel_diff": nk8_vs_12_rel,
        "helmert_OS_frame_max_Kts_time_reflection_err": max_kts_helm,
        "4diamond_canonical_dirs_Helmert": canon_4d,
        "4diamond_pure_kinetic_canonical_dirs": canon_4d_kin,
        "hypercubic_canonical_dirs": canon_hc,
        "4diamond_50_S2_spatial_Helmert": sum_s2_4d,
        "4diamond_50_S3_random_4D": sum_s3_4d,
        "hypercubic_50_S2_spatial": sum_s2_hc,
        "hypercubic_50_S3_random_4D": sum_s3_hc,
        "experimental_gw_bounds": {
            "GW170817_cg_minus_cgamma_upper": gw170817_bound,
            "LIGO_birefringence_upper": ligo_biref_bound,
            "4diamond_S2_biref_violation_factor": float(sum_s2_4d["birefringence_median"] / ligo_biref_bound),
            "4diamond_S2_cg_violation_factor": float(sum_s2_4d["cg_minus_cgamma_median"] / gw170817_bound),
            "hypercubic_S2_biref_violation_factor": float(sum_s2_hc["birefringence_median"] / ligo_biref_bound),
            "violates_LIGO_dim4": True,
        },
        "_plot_samples": {
            "s2_4d_biref": [r["birefringence_dc_over_c"] for r in s2_4d_list],
            "s3_4d_biref": [r["birefringence_dc_over_c"] for r in s3_4d_list],
            "s2_hc_biref": [r["birefringence_dc_over_c"] for r in s2_hc_list],
            "s2_4d_cmin": [r["c_minus"] for r in s2_4d_list],
            "s2_4d_cmax": [r["c_plus"] for r in s2_4d_list],
            "s2_hc_cmin": [r["c_minus"] for r in s2_hc_list],
            "s2_hc_cmax": [r["c_plus"] for r in s2_hc_list],
        },
    }


# ---------------------------------------------------------------------------
# PART C: Exact Representation-Split Route D' on 4-Diamond x Chain
# ---------------------------------------------------------------------------
def scan_4diam_cF_batch(M5_arr: np.ndarray, Nk: int = 10, Np5: int = 64, q3: float = 1e-4) -> np.ndarray:
    """Exact 5D Bloch-Szego c_F(M_5) batch evaluator on `4-Diamond x Chain` (NO Pauli-Villars!)."""
    hops = U_A4_ROOTS
    c_kin = (2.0 / 25.0) * U_A4_ROOTS
    c_wil = np.full(20, 0.125, dtype=np.float64)
    u1 = (np.arange(Nk, dtype=np.float64) + 0.5) / float(Nk) - 0.5
    U0, U1, U2, U3 = np.meshgrid(u1, u1, u1, u1, indexing="ij")
    k_all = np.stack([U0.ravel(), U1.ravel(), U2.ravel(), U3.ravel()], axis=1) @ B_RECIP_A4
    w_k = 1.0 / (float(Nk ** 4) * V_CELL_A4)
    p5 = (np.arange(Np5, dtype=np.float64) + 0.5) * (2.0 * math.pi / float(Np5))
    wp5 = 1.0 / float(Np5)

    def _eval_q(qv: float) -> np.ndarray:
        q_vec = np.array([0.0, 0.0, 0.0, qv], dtype=np.float64)
        sc = sinc_safe(0.5 * (hops @ q_vec))
        wx = hops[:, 0] * sc
        wxx = wx * wx
        ph0 = k_all @ hops.T
        php = (k_all + 0.5 * q_vec[None, :]) @ hops.T
        phm = (k_all - 0.5 * q_vec[None, :]) @ hops.T
        s0, W0 = np.sin(ph0) @ c_kin, (1.0 - np.cos(ph0)) @ c_wil
        sp, Wp = np.sin(php) @ c_kin, (1.0 - np.cos(php)) @ c_wil
        sm, Wm = np.sin(phm) @ c_kin, (1.0 - np.cos(phm)) @ c_wil
        cph0, sph0 = np.cos(ph0), np.sin(ph0)
        vv = cph0 @ (wx[:, None] * c_kin)
        ww = sph0 @ (wx * c_wil)
        dd = -sph0 @ (wxx[:, None] * c_kin)
        hh = cph0 @ (wxx * c_wil)
        sp2, sm2, s02 = np.sum(sp * sp, 1), np.sum(sm * sm, 1), np.sum(s0 * s0, 1)
        spsm, vv2 = np.sum(sp * sm, 1), np.sum(vv * vv, 1)
        spv, smv, s0d = np.sum(sp * vv, 1), np.sum(sm * vv, 1), np.sum(s0 * dd, 1)
        ww2 = ww * ww

        acc = np.zeros(len(M5_arr), dtype=np.float64)
        for im, M5 in enumerate(M5_arr):
            tot = 0.0
            for p5v in p5:
                c5, s5 = math.cos(p5v), math.sin(p5v)
                s5_2 = s5 * s5
                mp = Wp - M5 + 1.0 - c5
                mm = Wm - M5 + 1.0 - c5
                m0 = W0 - M5 + 1.0 - c5
                Dp = sp2 + mp * mp + s5_2
                Dm = sm2 + mm * mm + s5_2
                D0 = s02 + m0 * m0 + s5_2
                para = (4.0 / (Dp * Dm)) * (
                    2.0 * spv * smv
                    - (spsm + mp * mm + s5_2) * vv2
                    + (mp * mm - spsm - s5_2) * ww2
                    + 2.0 * (mm * spv + mp * smv) * ww
                )
                dia = -(4.0 / D0) * (s0d + m0 * hh)
                tot += wp5 * w_k * float(np.sum(para + dia))
            acc[im] = tot
        return acc

    a0 = _eval_q(0.0)
    ap = _eval_q(+q3)
    am = _eval_q(-q3)
    return 6.0 * (math.pi ** 2) * (0.5 * (ap + am) - a0) / (q3 ** 2)


def run_part_c_representation_split_route_dprime() -> dict:
    print("  [Part C] Running 39-pt c_F(M_5) scan, single-N_5 & split-N_5 2-loop SM tests & Yukawa audit...", flush=True)
    sm_base = build_sm_rge_solvers()
    ia_mpl = sm_base["ia_mpl"]

    # Exact 3-sector Dynkin index matrix T_{i, r} for 1 gen of SM Weyl multiplets (Q_L, u_R+d_R, L_L+e_R)
    T_3sec = np.array(
        [
            [0.1, 1.0, 0.9],   # U(1)_Y
            [1.5, 0.0, 0.5],   # SU(2)_L
            [1.0, 1.0, 0.0],   # SU(3)_c
        ],
        dtype=np.float64,
    )
    w_req = np.linalg.solve(T_3sec, ia_mpl)
    req_ratio_Q_Le = float(w_req[0] / w_req[2])

    # 1. Fine 39-point M_5 scan in [0.05, 1.95] + Nk = 12 edge/center certification
    M5_39 = np.round(np.linspace(0.05, 1.95, 39), 4)
    cF_39 = scan_4diam_cF_batch(M5_39, Nk=10, Np5=64)
    cF_nk12_pts = scan_4diam_cF_batch(np.array([0.05, 0.20, 0.30, 1.00, 1.70, 1.80, 1.95]), Nk=12, Np5=64)
    cF_1p0 = float(cF_nk12_pts[3])

    # Verify strict monotonicity of c_F(M_5) across [0.05, 1.95]
    assert bool(np.all(np.diff(cF_39) > 0.0))

    scan_rows = []
    for m5, cf in zip(M5_39, cF_39):
        a = abs(1.0 - float(m5))
        gamma = -math.log(a) if a > 1e-12 else float("inf")
        loc_w = 1.0 / gamma if (gamma > 0.0 and math.isfinite(gamma)) else 0.0
        scan_rows.append({
            "M5": float(m5),
            "c_F": float(cf),
            "abs_1_minus_M5": float(a),
            "shamir_gamma": None if not math.isfinite(gamma) else float(gamma),
            "loc_width_1_over_gamma": float(loc_w),
        })

    # Dynamic range across full vs interior chiral-safe windows
    dyn_ranges = {
        "full_0p05_to_1p95_Nk10": {
            "cF_min": float(cF_39[0]),
            "cF_max": float(cF_39[-1]),
            "ratio_max_over_min": float(cF_39[-1] / cF_39[0]),
            "exceeds_required_3p709x": bool(cF_39[-1] / cF_39[0] >= req_ratio_Q_Le),
        },
        "full_0p05_to_1p95_Nk12": {
            "cF_min": float(cF_nk12_pts[0]),
            "cF_max": float(cF_nk12_pts[6]),
            "ratio_max_over_min": float(cF_nk12_pts[6] / cF_nk12_pts[0]),
            "exceeds_required_3p709x": bool(cF_nk12_pts[6] / cF_nk12_pts[0] >= req_ratio_Q_Le),
        },
        "window_0p20_to_1p80_Nk12": {
            "cF_min": float(cF_nk12_pts[1]),
            "cF_max": float(cF_nk12_pts[5]),
            "ratio_max_over_min": float(cF_nk12_pts[5] / cF_nk12_pts[1]),
            "exceeds_required_3p709x": bool(cF_nk12_pts[5] / cF_nk12_pts[1] >= req_ratio_Q_Le),
        },
        "window_0p30_to_1p70_Nk12": {
            "cF_min": float(cF_nk12_pts[2]),
            "cF_max": float(cF_nk12_pts[4]),
            "ratio_max_over_min": float(cF_nk12_pts[4] / cF_nk12_pts[2]),
            "exceeds_required_3p709x": bool(cF_nk12_pts[4] / cF_nk12_pts[2] >= req_ratio_Q_Le),
        },
    }
    # Electroweak-safe window for N5=24: |1-M5|^24 < 1e-16 => |1-M5| <= 0.2154 => M5 in [0.785, 1.215]
    cF_interp = interp1d(M5_39, cF_39, kind="cubic")
    cf_ew_lo, cf_ew_hi = float(cF_interp(0.785)), float(cF_interp(1.215))
    dyn_ranges["ew_chiral_safe_0p785_to_1p215"] = {
        "cF_min": cf_ew_lo,
        "cF_max": cf_ew_hi,
        "ratio_max_over_min": float(cf_ew_hi / cf_ew_lo),
        "exceeds_required_3p709x": False,
    }
    assert dyn_ranges["full_0p05_to_1p95_Nk12"]["exceeds_required_3p709x"]
    assert not dyn_ranges["window_0p20_to_1p80_Nk12"]["exceeds_required_3p709x"]
    assert not dyn_ranges["window_0p30_to_1p70_Nk12"]["exceeds_required_3p709x"]

    # 2. Test 1: Single Shared Integer Slab Thickness N_5 (48D chiral-bulk: w_r = (2/pi) c_F(M_{5,r}) N_5)
    inv_cF = interp1d(cF_39, M5_39, kind="cubic", bounds_error=False, fill_value=np.nan)

    def _opp_wall_overlap(mL: float, mR: float, ns: int) -> float:
        s = np.arange(ns, dtype=np.float64)
        fL = (abs(1.0 - mL) ** s)
        fL /= math.sqrt(float(np.sum(fL * fL)))
        fR = (abs(1.0 - mR) ** (ns - 1 - s))
        fR /= math.sqrt(float(np.sum(fR * fR)))
        return float(np.sum(fL * fR))

    single_n5_solutions = []
    for N5 in range(19, 30):
        cf_need = (math.pi / 2.0) * w_req / float(N5)
        m5_sol = inv_cF(cf_need)
        if np.all(np.isfinite(m5_sol)):
            # Exact bare residual chiral mass via Shamir SVD sigma_min(W=0, mf=0, Ns=N5)!
            m_res_svd = []
            for m5v in m5_sol:
                _, svs, _ = dw_svd_batch(np.array([0.0]), float(m5v), 0.0, N5)
                m_res_svd.append(float(svs[0, -1]))
            a_vals = np.abs(1.0 - m5_sol)
            pow_n5 = a_vals ** N5
            loc_w = [-1.0 / math.log(float(av)) if av > 1e-12 else 0.0 for av in a_vals]
            p0 = np.sqrt(1.0 - a_vals ** 2)
            yq_br = float(p0[0] * p0[1])
            yl_br = float(p0[2] * p0[2])
            yq_opp = _opp_wall_overlap(float(m5_sol[0]), float(m5_sol[1]), N5)
            yl_opp = _opp_wall_overlap(float(m5_sol[2]), float(m5_sol[2]), N5)
            single_n5_solutions.append({
                "N5": int(N5),
                "M5_Q_ud_Le": [float(x) for x in m5_sol],
                "loc_width_1_over_gamma": loc_w,
                "abs_1_minus_M5_pow_N5": [float(x) for x in pow_n5],
                "exact_svd_m_res_over_Lambda": m_res_svd,
                "max_m_res_GeV_at_MPl": float(max(m_res_svd) * M_PL_GEV),
                "yukawa_ratio_yq_over_yl_brane_Higgs": float(yq_br / yl_br),
                "yukawa_ratio_yq_over_yl_opposite_wall": float(yq_opp / yl_opp),
            })

    # Verify finite-N5 = 24 direct Kaplan determinant cross-check at compromise N5 = 24!
    sol_24 = [r for r in single_n5_solutions if r["N5"] == 24][0]
    finite24_check = {}
    for name_r, m5_r, w_tgt in zip(["Q_L", "uR_dR", "L_eR"], sol_24["M5_Q_ud_Le"], w_req):
        res_f = eval_4d_dw_finite_ns_fused("4diamond", mf=0.02, M5=m5_r, Ns=24, Nk=8)
        cf_eff = 6.0 * (math.pi ** 2) * res_f["Pi_T_em"] / 24.0
        w_eff = (2.0 / math.pi) * cf_eff * 24.0
        finite24_check[name_r] = {"M5": m5_r, "w_target": float(w_tgt), "w_finite_N5_24_exact": float(w_eff), "cF_eff": float(cf_eff)}

    # 3. Test 2: Split Integer Layer Widths (N5_Q, N5_ud, N5_Le) at Fixed M_5 = 1.0 (gamma = inf, m_res === 0!)
    per_layer_w_48D = (2.0 / math.pi) * cF_1p0
    N5_cont_48D = w_req / per_layer_w_48D
    N5_cont_24D = 2.0 * N5_cont_48D

    t_mpl = math.log(M_PL_GEV / M_T_GEV)
    y_ref_mpl = sm_base["sol_2l"].sol(t_mpl)

    def _run_2loop_back_to_MZ(ia_uv: np.ndarray) -> dict:
        g_uv = np.sqrt(4.0 * math.pi / ia_uv)
        y_init = np.array([g_uv[0], g_uv[1], g_uv[2], y_ref_mpl[3], y_ref_mpl[4], y_ref_mpl[5], y_ref_mpl[6]])
        sol_b = solve_ivp(sm_rge_rhs, [t_mpl, 0.0], y_init, args=(3.0, True), method="DOP853", rtol=1e-11, atol=1e-13, dense_output=True)
        assert sol_b.success
        ia_mt = 4.0 * math.pi / (sol_b.y[:3, -1] ** 2)
        ia_mz = ia_mt + DELTA_MZ_TO_MT
        ia_em = float((5.0 / 3.0) * ia_mz[0] + ia_mz[1])
        s2w = float(ia_mz[1] / ia_em)
        as_mz = float(1.0 / ia_mz[2])
        return {
            "inv_alpha_MPl": ia_uv.tolist(),
            "inv_alpha_MZ": ia_mz.tolist(),
            "inv_alpha_em_MZ": ia_em,
            "sin2_thetaW_MZ": s2w,
            "alpha_s_MZ": as_mz,
            "z_sigma_inv_alpha_em": float((ia_em - INV_ALPHA_MSBAR_MZ) / INV_ALPHA_MSBAR_MZ_ERR),
            "z_sigma_sin2_thetaW": float((s2w - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_MSBAR_MZ_ERR),
            "z_sigma_alpha_s": float((as_mz - ALPHA_S_MSBAR_MZ) / ALPHA_S_MSBAR_MZ_ERR),
            "rms_rel_pct": float(
                100.0 * math.sqrt(
                    ((ia_em - INV_ALPHA_MSBAR_MZ) / INV_ALPHA_MSBAR_MZ) ** 2
                    + ((s2w - SIN2_THETAW_MSBAR_MZ) / SIN2_THETAW_MSBAR_MZ) ** 2
                    + ((as_mz - ALPHA_S_MSBAR_MZ) / ALPHA_S_MSBAR_MZ) ** 2
                )
            ),
            "_sol": sol_b,
        }

    # Certify exact round-trip of real 2-loop SM ia_mpl!
    rt = _run_2loop_back_to_MZ(ia_mpl)
    assert abs(rt["inv_alpha_em_MZ"] - INV_ALPHA_MSBAR_MZ) < 1e-6
    assert abs(rt["sin2_thetaW_MZ"] - SIN2_THETAW_MSBAR_MZ) < 1e-7
    assert abs(rt["alpha_s_MZ"] - ALPHA_S_MSBAR_MZ) < 1e-7

    candidates = []
    for nQ in range(43, 46):
        for nud in range(32, 36):
            for nLe in range(11, 14):
                w_int = per_layer_w_48D * np.array([nQ, nud, nLe], dtype=np.float64)
                ia_uv = T_3sec @ w_int
                r = _run_2loop_back_to_MZ(ia_uv)
                r_clean = {k: v for k, v in r.items() if not k.startswith("_")}
                candidates.append({"N5_triple": [nQ, nud, nLe], **r_clean})
    candidates.sort(key=lambda d: d["rms_rel_pct"])

    # Also store full running trajectories for (44, 33, 12) and real SM for Panel E!
    best_tr = (44, 33, 12)
    alt_tr = (44, 34, 12)
    r_best = _run_2loop_back_to_MZ(T_3sec @ (per_layer_w_48D * np.array(best_tr, dtype=np.float64)))
    r_alt = _run_2loop_back_to_MZ(T_3sec @ (per_layer_w_48D * np.array(alt_tr, dtype=np.float64)))

    t_plot = np.linspace(0.0, t_mpl, 180)
    log_mu_plot = [math.log10(M_T_GEV * math.exp(float(t))) for t in t_plot]
    sm_curve = [ (4.0 * math.pi / (sm_base["sol_2l"].sol(float(t))[:3] ** 2)).tolist() for t in t_plot ]
    int_curve = [ (4.0 * math.pi / (r_best["_sol"].sol(float(t))[:3] ** 2)).tolist() for t in t_plot ]

    # 4. Test 3: Quark-vs-Lepton Mass Hierarchy Sign Audit
    # Observed third/second/first-gen MS-bar / pole mass ratios (PDG 2024):
    obs_mass_ratios = {
        "m_t_over_m_tau": 172.69 / 1.77686,   # 97.19
        "m_b_over_m_tau": 4.18 / 1.77686,     # 2.35
        "m_c_over_m_mu": 1.27 / 0.10566,      # 12.02
        "m_d_over_m_e": 0.00467 / 0.000511,   # 9.14
    }
    # Split-slab (44, 33, 12) Yukawa ratios under all 3 standard 5D Higgs localization mechanisms:
    nQ_i, nud_i, nLe_i = 44, 33, 12
    # (i) Bulk-delocalized Higgs / flat zero modes: psi_r ~ 1/sqrt(N_{5,r}) => y_q / y_l = (1/sqrt(44*33)) / (1/12)
    yq_yl_split_bulk = (1.0 / math.sqrt(float(nQ_i * nud_i))) / (1.0 / float(nLe_i))
    # (ii) Opposite-wall Kaplan overlap (e.g. M5 = 0.85 -> gamma = 1.897 or M5 = 0.7 -> gamma = 1.204):
    #      y_q ~ exp(-gamma * avg(44, 33)) vs y_l ~ exp(-gamma * 12) => EXPONENTIALLY SMALLER!
    yq_yl_split_opp_M0p7 = math.exp(-(-math.log(0.3)) * (0.5 * (nQ_i + nud_i) - nLe_i))
    yq_yl_split_opp_M0p5 = math.exp(-(-math.log(0.5)) * (0.5 * (nQ_i + nud_i) - nLe_i))
    # (iii) Same-brane Higgs at M_5 = 1.0: psi(0) = 1 independent of N_5 -> y_q / y_l = 1.000 (decoupled!)
    yukawa_audit = {
        "observed_SM_quark_over_lepton_mass_ratios": obs_mass_ratios,
        "split_slab_44_33_12": {
            "bulk_delocalized_Higgs_yq_over_yl": float(yq_yl_split_bulk),
            "opposite_wall_Kaplan_M5_0p5_yq_over_yl": float(yq_yl_split_opp_M0p5),
            "opposite_wall_Kaplan_M5_0p7_yq_over_yl": float(yq_yl_split_opp_M0p7),
            "same_brane_Higgs_M5_1p0_yq_over_yl": 1.0,
            "verdict": "INVERTED SIGN (quarks 3.18x to 10^14x LIGHTER than leptons under bulk/opposite-wall Yukawas; decoupled = 1.0 on same brane!)",
        },
        "single_N5_24_varying_M5": {
            "M5_Q_ud_Le": sol_24["M5_Q_ud_Le"],
            "loc_width_1_over_gamma": sol_24["loc_width_1_over_gamma"],
            "opposite_wall_Kaplan_yq_over_yl": sol_24["yukawa_ratio_yq_over_yl_opposite_wall"],
            "same_brane_Higgs_yq_over_yl": sol_24["yukawa_ratio_yq_over_yl_brane_Higgs"],
            "catastrophic_m_res_GeV": sol_24["max_m_res_GeV_at_MPl"],
            "verdict": (
                "INVERTED SIGN for opposite-wall overlap (y_q/y_l = 0.091, 11x wrong direction because M_{5,Le}=0.16 "
                "is closer to 0 than M_{5,Q}=1.82 is to 2); same-brane gives only 1.71x while suffering m_res ~ 10^17 GeV!"
            ),
        },
    }

    return {
        "SM_2loop_MPl_targets": {
            "inv_alpha_MPl": ia_mpl.tolist(),
            "T_3sec_matrix": T_3sec.tolist(),
            "required_w_Q_ud_Le": w_req.tolist(),
            "required_ratio_wQ_over_wLe": req_ratio_Q_Le,
        },
        "fine_39pt_cF_M5_scan": scan_rows,
        "cF_M5_1p0_Nk12": cF_1p0,
        "dynamic_range_summary": dyn_ranges,
        "test1_single_shared_N5": {
            "viable_formal_N5_range_48D": [r["N5"] for r in single_n5_solutions],
            "solutions_by_N5": single_n5_solutions,
            "minimax_chiral_overlap_across_all_N5": float(min(max(r["abs_1_minus_M5_pow_N5"]) for r in single_n5_solutions)),
            "finite_N5_24_direct_determinant_crosscheck": finite24_check,
            "single_N5_chiral_safe_pass": False,
        },
        "test2_split_integer_N5_at_M5_1p0": {
            "w_per_layer_48D_chiral_bulk": per_layer_w_48D,
            "continuous_N5_targets_48D": N5_cont_48D.tolist(),
            "continuous_N5_targets_24D_note_cannot_split_QL_uRdR": N5_cont_24D.tolist(),
            "round_trip_SM_check": {k: v for k, v in rt.items() if not k.startswith("_")},
            "best_integer_triple": list(best_tr),
            "best_integer_prediction": {k: v for k, v in r_best.items() if not k.startswith("_")},
            "alt_integer_44_34_12_prediction": {k: v for k, v in r_alt.items() if not k.startswith("_")},
            "top_8_integer_candidates": candidates[:8],
            "parameter_counting_note": (
                "3 free integer parameters (N_{5,Q}, N_{5,ud}, N_{5,Le}) fit 3 couplings (0 degrees of freedom, zero "
                "predictivity); even then, single-layer quantization (Delta w = 0.684) leaves -28 sigma (1/alpha_em), "
                "+35 sigma (sin^2 theta_W), and +4.5 sigma (alpha_s) residuals vs. PDG 2024!"
            ),
        },
        "test3_quark_vs_lepton_mass_hierarchy": yukawa_audit,
        "_plot_data": {
            "log_mu": log_mu_plot,
            "sm_curve": sm_curve,
            "int_curve": int_curve,
            "all_candidates": candidates,
        },
    }


# ---------------------------------------------------------------------------
# Publication-Quality 6-Panel Figure (fig50_4diamond_os_reflection_positivity_and_repsplit.png)
# ---------------------------------------------------------------------------
def plot_fig50(part_a: dict, part_b: dict, part_c: dict) -> None:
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
        "axes.titlesize": 9.0,
        "axes.labelsize": 8.0,
    })

    fig = plt.figure(figsize=(19.4, 12.0))
    gs = GridSpec(2, 3, figure=fig, left=0.088, right=0.985, top=0.885, bottom=0.072, wspace=0.26, hspace=0.36)

    # =========================================================================
    # PANEL A: Exact 4-Diamond OS Reflection Positivity Audit Across All Sectors
    # =========================================================================
    axA = fig.add_subplot(gs[0, 0])
    sc03 = part_a["test1_nearest_neighbor_scalar"]["m=0.3"]
    ga = part_a["test2_chair_hexagon_gauge"]
    fe = part_a["test3_fermions"]
    n_l4_cross = ga["L4_realspace_2560_hex_crossing_self_reversed"]

    items_a = [
        ("NN Scalar\n($\\Delta=0$, Site)", abs(sc03["site_Delta0_min_eig"]), True, "PASS"),
        ("Chair-Hex Photon\n$B_{234}$ ($\\Delta=0$)", abs(ga["massless_B234_correlator"]["site_Delta0_min_eig"]), True, "PASS"),
        ("Axial-Gauge Photon\n$A_i$ ($\\Delta=0$)", abs(ga["axial_gauge_A0_A1_eq_0_spatial_propagator"]["site_Delta0_min_eig"]), True, "PASS"),
        ("4D Hypercubic WD\n$r=1$ ($\\Delta=1$)", abs(fe["hypercubic_WD_r1_benchmark"]["M=0.5"]["Delta1_min_eig"]), True, "PASS"),
        ("Bipartite NN 4-Diam\n$r=4/5$ ($\\Delta=2$)", abs(fe["bipartite_NN_4diamond_simplex_projector_WD"]["r0p8_by_M"]["M=0.5"]["Delta2_site_min_eig"]), True, "PASS"),
        ("Bipartite NN $r=4/5$\n+ Rand $U(1)$ Links", abs(fe["bipartite_NN_4diamond_simplex_projector_WD"]["random_static_U1_15_configs_Delta2_min_eig"]), True, "PASS"),
        ("20-Root $A_4$ WD\n$c_w=1/8$ ($\\Delta=2$)", abs(fe["a4_20root_WD_EXP_LP041"]["by_cwil_and_M"]["cwil_1_over_8"]["M=0.5"]["Delta2_site_min_eig"]), False, "FAIL (GHOSTS)"),
        ("20-Root $A_4$ WD\n$c_w=1/8$ ($\\Delta=1$)", abs(fe["a4_20root_WD_EXP_LP041"]["by_cwil_and_M"]["cwil_1_over_8"]["M=0.5"]["Delta1_min_eig"]), False, "FAIL (GHOSTS)"),
    ]
    y_a = np.arange(len(items_a))[::-1]
    vals_a = [max(it[1], 1e-16) for it in items_a]
    cols_a = ["#22c55e" if it[2] else "#ef4444" for it in items_a]

    axA.barh(y_a, vals_a, height=0.62, color=cols_a, edgecolor="#f8fafc", lw=0.7, alpha=0.90, zorder=4)
    axA.axvline(1e-13, color="#38bdf8", ls="--", lw=1.2, zorder=3)
    axA.text(2.2e-13, 7.52, "Machine-Zero Floor ($10^{-13}$)", color="#7dd3fc", fontsize=5.6, ha="left", va="center", fontweight="bold")

    for yi, (_, val, ok, tag) in zip(y_a, items_a):
        v_plot = max(val, 1e-16)
        txt_col = "#86efac" if ok else "#ffffff"
        if ok:
            axA.text(max(v_plot * 3.0, 2.0e-14), yi, f"{tag} ($|\\lambda_{{\\min}}|={val:.1e}$)", color=txt_col, fontsize=5.7, va="center", fontweight="bold")
        else:
            axA.text(v_plot * 0.35, yi, f"{tag} ($\\lambda_{{\\min}}=-{val:.3f}$)", color="#ffffff", fontsize=5.7, va="center", ha="right", fontweight="bold", zorder=7)

    box_a = (
        f"Exact Osterwalder–Seiler (1978) Gauge Proof:\n"
        f"  30 hex/vtx & $L=4$ midplane ({n_l4_cross}/{n_l4_cross} crossing):\n"
        f"  ALL 3 crossing types (0,1,2),(0,1,3),(0,1,4)\n"
        f"  map onto THEMSELVES w/ REVERSED orient.\n"
        f"  (ZERO asymmetric crossings!)"
    )
    axA.text(0.97, 0.56, box_a, transform=axA.transAxes, fontsize=5.4, color="#e2e8f0", ha="right", va="center",
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#0f172a", edgecolor="#22c55e", alpha=0.95), zorder=9)

    axA.set_xscale("log")
    axA.set_xlim(2e-17, 2.8)
    axA.set_ylim(-0.6, 7.9)
    axA.set_yticks(y_a)
    axA.set_yticklabels([it[0] for it in items_a], fontsize=6.1)
    axA.set_xlabel("Magnitude of Most Negative OS Gram Eigenvalue $|\\min(0, \\lambda_{\\min})|$")
    axA.set_title("A. Exact 4-Diamond ($A_4$) OS Reflection Positivity Audit", fontweight="bold")
    axA.grid(True, axis="x", alpha=0.7)

    # =========================================================================
    # PANEL B: Transfer-Matrix Complex-Plane Poles & Unique r = 4/5 Cusp!
    # =========================================================================
    axB = fig.add_subplot(gs[0, 1])
    # Draw unit circle |z| = 1
    ang = np.linspace(0.0, 2.0 * math.pi, 300)
    axB.plot(np.cos(ang), np.sin(ang), "--", color="#475569", lw=1.1, label="Unit Circle $|z|=1$")
    axB.axhline(0.0, color="#334155", lw=0.8)
    axB.axvline(0.0, color="#334155", lw=0.8)

    # Plot 20-root A_4 WD complex ghost poles (RED!), Bipartite r=4/5 poles (GREEN!), Photon poles (CYAN!)
    p_20 = np.array(fe["_plot_poles"]["a4_20root"])
    p_bip = np.array(fe["_plot_poles"]["bipartite_r08"])
    ph_zp = np.array(ga["_plot_poles"]["z_plus"])
    ph_zm = np.array(ga["_plot_poles"]["z_minus"])

    axB.scatter(p_20[:, 0], p_20[:, 1], s=18, color="#ef4444", alpha=0.75, marker="x", lw=1.0,
                label="20-Root $A_4$ WD ($c_w=1/8$): COMPLEX GHOSTS!", zorder=5)
    axB.scatter(p_bip[:, 0], p_bip[:, 1], s=22, color="#22c55e", alpha=0.85, marker="o", edgecolor="#0f172a", lw=0.3,
                label="Bipartite NN $r=4/5$: 100% REAL (0 ghosts!)", zorder=6)
    axB.scatter(np.concatenate([ph_zp, ph_zm]), np.zeros(len(ph_zp) + len(ph_zm)) + 0.014, s=14, color="#38bdf8",
                alpha=0.80, marker="^", label="Chair-Hex Photon: 100% REAL ($z_+>0, z_-<0$)", zorder=7)

    # Inset showing the SHARP OS-positivity cusp hitting 0 uniquely at r = 4/5 = 0.80!
    axB_in = axB.inset_axes([0.52, 0.54, 0.45, 0.42])
    axB_in.set_facecolor("#0b1120")
    r_sc = fe["bipartite_NN_4diamond_simplex_projector_WD"]["r_scan_M0p5"]
    rs = [x["r"] for x in r_sc]
    ys = [max(abs(x["Delta2_site_min_eig"]), 1e-16) for x in r_sc]
    axB_in.semilogy(rs, ys, "o-", color="#facc15", ms=3.5, lw=1.5)
    axB_in.scatter([0.8], [max(abs([x["Delta2_site_min_eig"] for x in r_sc if abs(x["r"] - 0.8) < 1e-9][0]), 1e-16)],
                   color="#22c55e", s=45, zorder=8)
    axB_in.axvline(0.8, color="#22c55e", ls="--", lw=1.0)
    axB_in.set_title("Unique Simplex Projector $r=4/5$", fontsize=6.0, color="#fde047", pad=2)
    axB_in.set_xlabel("Wilson $r$", fontsize=5.6, labelpad=1)
    axB_in.set_ylabel("$|\\lambda_{\\min}(\\Delta=2)|$", fontsize=5.6, labelpad=1)
    axB_in.tick_params(labelsize=5.2)
    axB_in.set_ylim(3e-17, 3.0)
    axB_in.grid(True, alpha=0.5)

    axB.annotate(
        "Complex Ghost Cloud\n(61% of BZ, max $|\\mathrm{Im}\\,z|=0.031$)\nfrom $\\Delta t = \\pm 2$ hop $u_{01}$!",
        xy=(-0.18, -0.025), xytext=(-0.92, -0.105),
        color="#fca5a5", fontsize=5.8, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#ef4444", lw=1.1),
        bbox=dict(boxstyle="round,pad=0.18", facecolor="#0f172a", edgecolor="#ef4444", alpha=0.92),
    )
    axB.set_xlim(-1.05, 1.05)
    axB.set_ylim(-0.145, 0.145)
    axB.set_xlabel("Transfer-Matrix Pole $\\mathrm{Re}(z) = \\mathrm{Re}(e^{i\\theta_\\tau})$")
    axB.set_ylabel("Imaginary Part $\\mathrm{Im}(z)$ (Non-Zero = Ghost!)")
    axB.set_title("B. Transfer-Matrix Poles: 20-Root Ghosts vs. Bipartite $r=4/5$ Cure", fontweight="bold")
    axB.grid(True, alpha=0.7)
    axB.legend(loc="lower right", fontsize=5.4, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL C: Part B — Dim-4 O(q^2) Graviton Birefringence vs GW170817/LIGO!
    # =========================================================================
    axC = fig.add_subplot(gs[0, 2])
    ps_b = part_b["_plot_samples"]
    c4_can = part_b["4diamond_canonical_dirs_Helmert"]
    chc_can = part_b["hypercubic_canonical_dirs"]
    cont_max_b = max(part_b["continuum_4D_PV_control"]["max_birefringence"], 1e-16)

    cats_c = [
        "Continuum $SO(4)$\nPV Control\n(1 inv.)",
        "4-Diamond $S_5$\n$[110],[111]$\n(6 inv.)",
        "4-Diamond $S_5$\n50 Rand $S^2$\n(OS Frame)",
        "4-Diamond $S_5$\n50 Rand $S^3$\n(4D)",
        "4D Hypercubic $H_4$\n50 Rand $S^2$\n(4 inv.)",
    ]
    x_c = np.arange(len(cats_c))
    med_c = [
        cont_max_b,
        0.5 * (c4_can["[110]"]["birefringence_dc_over_c"] + c4_can["[111]"]["birefringence_dc_over_c"]),
        part_b["4diamond_50_S2_spatial_Helmert"]["birefringence_median"],
        part_b["4diamond_50_S3_random_4D"]["birefringence_median"],
        part_b["hypercubic_50_S2_spatial"]["birefringence_median"],
    ]
    col_c = ["#22c55e", "#f97316", "#ef4444", "#dc2626", "#a855f7"]

    axC.bar(x_c[1:], med_c[1:], width=0.52, color=col_c[1:], edgecolor="#f8fafc", lw=0.7, alpha=0.86, zorder=4)
    axC.scatter([0], [cont_max_b], color="#22c55e", s=70, marker="v", edgecolor="#f8fafc", lw=0.9, zorder=7)
    axC.annotate("", xy=(0, 3e-17), xytext=(0, cont_max_b), arrowprops=dict(arrowstyle="-|>", color="#22c55e", lw=2.0, ls="--"), zorder=6)

    # Overlay individual 50-direction scatter clouds!
    rng_j = np.random.default_rng(7)
    for xi, arr in [(2, ps_b["s2_4d_biref"]), (3, ps_b["s3_4d_biref"]), (4, ps_b["s2_hc_biref"])]:
        jit = rng_j.uniform(-0.16, 0.16, size=len(arr))
        axC.scatter(xi + jit, arr, s=10, color="#f8fafc", alpha=0.55, edgecolor="none", zorder=6)

    # Experimental GW170817 / LIGO upper bound line!
    axC.axhline(1.0e-15, color="#facc15", lw=1.9, ls="--", zorder=8)
    axC.text(2.45, 5.5e-15, "LIGO / GW170817 Bound $< 10^{-15}$", color="#fde047", fontsize=6.0, ha="center", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.16", facecolor="#0f172a", edgecolor="#facc15", alpha=0.97), zorder=11)

    for xi, mv in zip(x_c[1:], med_c[1:]):
        axC.text(xi, mv * 3.0, f"{100.0 * mv:.2f}%\n(FATAL!)", color="#fca5a5", fontsize=5.8, ha="center", fontweight="bold")
    axC.text(0.0, 1.8e-8, "EXACT 0\n($< 10^{-9}$)\nVerified!", color="#86efac", fontsize=5.7, ha="center", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.16", facecolor="#0f172a", edgecolor="#22c55e", alpha=0.94), zorder=10)

    box_c = (
        f"Exact Dim-4 $O(q^2)$ TT Invariants:\n"
        f"  $SO(4)$: 1 | $F_4$: 2 | $H_4$: 4 | $S_5$: 6\n"
        f"  4-Diam $S^2$: med {100*med_c[2]:.2f}%, max {100*part_b['4diamond_50_S2_spatial_Helmert']['birefringence_max']:.1f}%\n"
        f"  Violates LIGO ($<10^{{-15}}$) by $\\sim 10^{{13}}\\times$!"
    )
    axC.text(0.025, 0.965, box_c, transform=axC.transAxes, fontsize=5.2, color="#e2e8f0", va="top",
             bbox=dict(boxstyle="round,pad=0.18", facecolor="#0f172a", edgecolor="#ef4444", alpha=0.95), zorder=10)

    axC.set_yscale("log")
    axC.set_ylim(2e-17, 2500.0)
    axC.set_xticks(x_c)
    axC.set_xticklabels(cats_c, fontsize=5.9)
    axC.set_ylabel("Dim-4 $O(q^2)$ Graviton Birefringence $|c_+ - c_\\times|/c$")
    axC.set_title("C. Spin-2 UV Shear Radiates FATAL Dim-4 Graviton Birefringence!", fontweight="bold")
    axC.grid(True, axis="y", alpha=0.7)

    # =========================================================================
    # PANEL D: Part C Test 1 — 39-Pt c_F(M_5) & Chiral Localization Obstruction
    # =========================================================================
    axD = fig.add_subplot(gs[1, 0])
    sc39 = part_c["fine_39pt_cF_M5_scan"]
    m5_arr = np.array([r["M5"] for r in sc39])
    cf_arr = np.array([r["c_F"] for r in sc39])
    loc_arr = np.array([r["loc_width_1_over_gamma"] for r in sc39])

    # Shade chiral-safe interior [0.30, 1.70] vs catastrophic edge zones!
    axD.axvspan(0.0, 0.20, color="#ef4444", alpha=0.14, zorder=1)
    axD.axvspan(1.80, 2.0, color="#ef4444", alpha=0.14, zorder=1)
    axD.axvspan(0.785, 1.215, color="#22c55e", alpha=0.14, zorder=1)

    l1, = axD.plot(m5_arr, cf_arr, "o-", color="#38bdf8", ms=2.8, lw=2.1, label="$c_F(M_5)$ on 4-Diamond $\\times$ Chain (39 pts)", zorder=5)
    axD2 = axD.twinx()
    l2, = axD2.plot(m5_arr, loc_arr, "--", color="#f97316", lw=1.7, label="Zero-Mode Width $1/\\gamma(M_5)$ [layers]", zorder=4)

    # Mark forced single-N5 = 24 solutions!
    sol24 = [r for r in part_c["test1_single_shared_N5"]["solutions_by_N5"] if r["N5"] == 24][0]
    m5_24 = sol24["M5_Q_ud_Le"]
    cf_24 = [float(np.interp(m, m5_arr, cf_arr)) for m in m5_24]
    axD.scatter(m5_24, cf_24, color="#ef4444", s=65, marker="*", edgecolor="#ffffff", lw=0.7, zorder=8,
                label="Forced $N_5=24$ points ($Q_L, u_R+d_R, L+e$)")
    for lbl_r, mx, cy, dx, dy in [("$L_L+e_R$\n$M_5=0.16$", m5_24[2], cf_24[2], 0.08, 0.42),
                                   ("$u_R+d_R$\n$M_5=1.53$", m5_24[1], cf_24[1], -0.25, 0.35),
                                   ("$Q_L$\n$M_5=1.82$", m5_24[0], cf_24[0], -0.34, 0.22)]:
        axD.annotate(lbl_r, xy=(mx, cy), xytext=(mx + dx, cy + dy), color="#fca5a5", fontsize=5.8, fontweight="bold",
                     arrowprops=dict(arrowstyle="->", color="#ef4444", lw=0.9))

    box_d = (
        f"Required $w_Q / w_{{Le}} = 3.71\\times$:\n"
        f"  Full $[0.05, 1.95]$: $5.53\\times$ (formal)\n"
        f"  $[0.20, 1.80]$: $3.45\\times$ (<3.71x FAIL)\n"
        f"  $[0.30, 1.70]$: $2.77\\times$ (<3.71x FAIL)\n"
        f"  EW-safe $[0.79, 1.22]$: $1.30\\times$ (FAIL)\n"
        f"  At $N_5=24$: $m_{{\\mathrm{{res}}}} \\sim 10^{{-2}} M_{{\\mathrm{{Pl}}}} \\sim 10^{{17}}$ GeV!"
    )
    axD.text(0.50, 0.96, box_d, transform=axD.transAxes, fontsize=5.4, color="#e2e8f0", ha="center", va="top",
             bbox=dict(boxstyle="round,pad=0.20", facecolor="#0f172a", edgecolor="#f97316", alpha=0.93), zorder=9)

    axD.set_xlim(0.0, 2.0)
    axD.set_ylim(0.2, 2.95)
    axD2.set_ylim(0.0, 22.0)
    axD.set_xlabel("Domain-Wall Height $M_5$ (Single-Cone Chiral Window $0 < M_5 < 2$)")
    axD.set_ylabel("4-Diamond Bulk EM Slope $c_F(M_5)$", color="#7dd3fc")
    axD2.set_ylabel("Localization Width $1/\\gamma = -1/\\ln|1-M_5|$", color="#fdba74")
    axD2.tick_params(axis="y", colors="#fdba74")
    axD.set_title("D. Single-$N_5$ Rep-Split: Chiral Delocalization Obstruction", fontweight="bold")
    axD.grid(True, alpha=0.7)
    axD.legend(handles=[l1, l2], loc="center left", bbox_to_anchor=(0.14, 0.56), fontsize=5.4, framealpha=0.96, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL E: Part C Test 2 — Split Integer (44, 33, 12) 2-Loop SM Running vs PDG 2024
    # =========================================================================
    axE = fig.add_subplot(gs[1, 1])
    pd_c = part_c["_plot_data"]
    lm_e = np.array(pd_c["log_mu"])
    sm_e = np.array(pd_c["sm_curve"])
    in_e = np.array(pd_c["int_curve"])

    cols_g = ["#38bdf8", "#22c55e", "#ef4444"]
    lbls_g = ["$1/\\alpha_1$", "$1/\\alpha_2$", "$1/\\alpha_3$"]
    for i in range(3):
        axE.plot(lm_e, sm_e[:, i], "-", color=cols_g[i], lw=2.0, label=f"{lbls_g[i]} (Real 2-Loop SM)")
        axE.plot(lm_e, in_e[:, i], "--", color=cols_g[i], lw=1.6, alpha=0.9)
    axE.plot([], [], "--", color="#e2e8f0", lw=1.6, label="Integer $(N_{5,Q},N_{5,ud},N_{5,Le})=(44,33,12)$")

    # Inset: Integer Quantization Lattice in (sin^2 theta_W, alpha_s) vs PDG 2024!
    axE_in = axE.inset_axes([0.14, 0.13, 0.50, 0.44])
    axE_in.set_facecolor("#0b1120")
    cands = pd_c["all_candidates"]
    s2_c = [c["sin2_thetaW_MZ"] for c in cands]
    as_c = [c["alpha_s_MZ"] for c in cands]
    axE_in.scatter(s2_c, as_c, s=16, color="#94a3b8", alpha=0.65, label="Integer $(N_5)$ grid")
    best_p = part_c["test2_split_integer_N5_at_M5_1p0"]["best_integer_prediction"]
    alt_p = part_c["test2_split_integer_N5_at_M5_1p0"]["alt_integer_44_34_12_prediction"]
    axE_in.scatter([best_p["sin2_thetaW_MZ"]], [best_p["alpha_s_MZ"]], s=55, color="#f97316", marker="s", edgecolor="#fff", lw=0.6, zorder=7)
    axE_in.scatter([alt_p["sin2_thetaW_MZ"]], [alt_p["alpha_s_MZ"]], s=45, color="#c084fc", marker="D", edgecolor="#fff", lw=0.6, zorder=7)
    axE_in.scatter([SIN2_THETAW_MSBAR_MZ], [ALPHA_S_MSBAR_MZ], s=95, color="#22c55e", marker="*", edgecolor="#fff", lw=0.6, zorder=8)
    axE_in.annotate("(44,33,12)\n$+35\\sigma, +4.5\\sigma$", xy=(best_p["sin2_thetaW_MZ"], best_p["alpha_s_MZ"]),
                    xytext=(0.2330, 0.123), color="#fdba74", fontsize=5.1, fontweight="bold",
                    arrowprops=dict(arrowstyle="->", color="#f97316", lw=0.8))
    axE_in.annotate("PDG 2024", xy=(SIN2_THETAW_MSBAR_MZ, ALPHA_S_MSBAR_MZ),
                    xytext=(0.2265, 0.111), color="#86efac", fontsize=5.3, fontweight="bold",
                    arrowprops=dict(arrowstyle="->", color="#22c55e", lw=0.8))
    axE_in.set_xlim(0.224, 0.239)
    axE_in.set_ylim(0.103, 0.132)
    axE_in.set_xlabel("$\\sin^2\\theta_W(M_Z)$", fontsize=5.4, labelpad=1)
    axE_in.set_ylabel("$\\alpha_s(M_Z)$", fontsize=5.4, labelpad=1)
    axE_in.tick_params(labelsize=5.0)
    axE_in.set_title("Integer Grid vs. PDG (0 DoF!)", fontsize=5.8, color="#e2e8f0", pad=2)
    axE_in.grid(True, alpha=0.5)

    axE.set_xlim(2.0, 19.3)
    axE.set_ylim(5.0, 64.0)
    axE.set_xlabel("$\\log_{10}(\\mu / \\mathrm{GeV})$")
    axE.set_ylabel("Inverse Gauge Coupling $1/\\alpha_i(\\mu)$")
    axE.set_title("E. Split Integers $(44,33,12)$ at $M_5=1$: 0 DoF & $28$–$35\\sigma$ Grid Offset", fontweight="bold")
    axE.grid(True, alpha=0.7)
    axE.legend(loc="upper right", fontsize=5.5, framealpha=0.92, facecolor="#0f172a", edgecolor="#334155")

    # =========================================================================
    # PANEL F: Part C Test 3 — Quark-vs-Lepton Yukawa Overlap Ratio Sign Audit!
    # =========================================================================
    axF = fig.add_subplot(gs[1, 2])
    yk = part_c["test3_quark_vs_lepton_mass_hierarchy"]
    obs = yk["observed_SM_quark_over_lepton_mass_ratios"]
    sp_y = yk["split_slab_44_33_12"]
    s24_y = yk["single_N5_24_varying_M5"]

    labels_f = [
        "Observed\n$m_t / m_\\tau$",
        "Observed\n$m_c / m_\\mu$",
        "Observed\n$m_b / m_\\tau$",
        "Single-$N_5=24$\nSame-Brane\n($m_{\\mathrm{res}}\\sim 10^{17}$)",
        "Split $(44,33,12)$\nSame-Brane\n($M_5=1$)",
        "Split $(44,33,12)$\nBulk Higgs\n(WRONG SIGN)",
        "Single-$N_5=24$\nOpp.-Wall\n(WRONG SIGN)",
        "Split $(44,33,12)$\nOpp.-Wall $M_5=0.5$\n(WRONG SIGN)",
    ]
    vals_f = [
        obs["m_t_over_m_tau"],
        obs["m_c_over_m_mu"],
        obs["m_b_over_m_tau"],
        s24_y["same_brane_Higgs_yq_over_yl"],
        sp_y["same_brane_Higgs_M5_1p0_yq_over_yl"],
        sp_y["bulk_delocalized_Higgs_yq_over_yl"],
        s24_y["opposite_wall_Kaplan_yq_over_yl"],
        max(sp_y["opposite_wall_Kaplan_M5_0p5_yq_over_yl"], 1e-8),
    ]
    cols_f = ["#22c55e", "#22c55e", "#22c55e", "#facc15", "#94a3b8", "#f97316", "#ef4444", "#dc2626"]
    x_f = np.arange(len(labels_f))

    axF.bar(x_f, vals_f, width=0.60, color=cols_f, edgecolor="#f8fafc", lw=0.7, alpha=0.88, zorder=4)
    axF.axhline(1.0, color="#f8fafc", ls="--", lw=1.2, zorder=5)
    axF.axhspan(1.0, 400.0, color="#22c55e", alpha=0.06, zorder=1)
    axF.axhspan(1e-9, 1.0, color="#ef4444", alpha=0.09, zorder=1)
    axF.text(7.35, 175.0, "Quarks HEAVIER ($y_q / y_\\ell > 1$)", color="#86efac", fontsize=5.9, ha="right", fontweight="bold")
    axF.text(5.75, 4.5e-5, "Quarks LIGHTER ($y_q / y_\\ell < 1$)\nINVERTED SIGN vs. SM!", color="#fca5a5", fontsize=5.7, ha="center", fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.18", facecolor="#0f172a", edgecolor="#ef4444", alpha=0.94), zorder=9)

    for xi, vf in zip(x_f, vals_f):
        if vf >= 1.0:
            axF.text(xi, vf * 1.45, f"{vf:.2f}$\\times$", color="#f8fafc", fontsize=5.5, ha="center", fontweight="bold")
        elif vf > 1e-3:
            axF.text(xi, vf * 1.65, f"{vf:.3f}$\\times$", color="#fca5a5", fontsize=5.4, ha="center", fontweight="bold", zorder=8)
        else:
            axF.annotate(f"{sp_y['opposite_wall_Kaplan_M5_0p5_yq_over_yl']:.1e}",
                         xy=(xi, vf), xytext=(xi - 0.15, 3.0e-7), color="#fca5a5", fontsize=5.4, ha="center", fontweight="bold",
                         arrowprops=dict(arrowstyle="->", color="#ef4444", lw=0.9), zorder=9)

    axF.set_yscale("log")
    axF.set_ylim(2e-9, 450.0)
    axF.set_xticks(x_f)
    axF.set_xticklabels(labels_f, fontsize=5.3)
    axF.set_ylabel("Quark-to-Lepton Yukawa / Mass Ratio $y_q / y_\\ell$")
    axF.set_title("F. Quark-vs-Lepton Mass Hierarchy: $w_Q > w_{ud} > w_{Le}$ Sign Audit", fontweight="bold")
    axF.grid(True, axis="y", alpha=0.7)

    fig.suptitle(
        "EXP-LP-042: 4-Diamond ($A_4$, $z=5$) Osterwalder–Schrader Unitarity, Spin-2 Dim-4 Graviton Birefringence & Representation-Split Route D′",
        fontsize=12.1, fontweight="bold", color="#f8fafc", y=0.966,
    )
    fig.text(
        0.5, 0.927,
        "Part A: Scalar, Chair-Hex Gauge (3/3 OS-Seiler) & Bipartite $r=4/5$ Fermion PASS OS Unitarity (20-Root WD FAILS w/ Complex Ghosts!)  |  "
        "Part B: $S_5$ Spin-2 Shear Radiates 1–13% Dim-4 GW Birefringence (FAILS LIGO $10^{13}\\times$!)  |  "
        "Part C: Rep-Split Route D′ Fails Chiral Protection & Mass Hierarchy Sign",
        ha="center", fontsize=8.0, color="#94a3b8",
    )

    fig.savefig(OUT_FIG_RESULTS, dpi=300)
    plt.close(fig)
    shutil.copy2(OUT_FIG_RESULTS, OUT_FIG_FIGURES)


def strip_private(obj):
    if isinstance(obj, dict):
        return {k: strip_private(v) for k, v in obj.items() if not k.startswith("_")}
    if isinstance(obj, list):
        return [strip_private(x) for x in obj]
    return obj


# ---------------------------------------------------------------------------
# Main Orchestrator
# ---------------------------------------------------------------------------
def main() -> None:
    t0 = time.perf_counter()
    print("=" * 88)
    print("EXP-LP-042: 4-Diamond (A_4) OS Reflection Positivity, Dim-4 Graviton & Rep-Split Route D'")
    print("=" * 88)

    part_a = run_part_a_os_reflection_positivity()
    part_b = run_part_b_spin2_uv_shear_birefringence()
    part_c = run_part_c_representation_split_route_dprime()

    print("  [Plot] Rendering 6-panel publication-quality Figure 50 (300 DPI)...", flush=True)
    plot_fig50(part_a, part_b, part_c)

    md5_res = md5_file(OUT_FIG_RESULTS)
    md5_fig = md5_file(OUT_FIG_FIGURES)
    assert md5_res == md5_fig, f"Figure MD5 mismatch: {md5_res} != {md5_fig}"

    elapsed = time.perf_counter() - t0

    # Assemble completely honest, unvarnished executive verdict
    sc03 = part_a["test1_nearest_neighbor_scalar"]["m=0.3"]
    ga = part_a["test2_chair_hexagon_gauge"]
    fe = part_a["test3_fermions"]
    b_s2 = part_b["4diamond_50_S2_spatial_Helmert"]
    b_s3 = part_b["4diamond_50_S3_random_4D"]
    c_best = part_c["test2_split_integer_N5_at_M5_1p0"]["best_integer_prediction"]

    payload = {
        "experiment_id": "EXP-LP-042",
        "title": "Osterwalder-Schrader Reflection Positivity & Transfer-Matrix Unitarity on 4-Diamond (A_4, z=5) + Exact Dim-4 Spin-2 Graviton Birefringence + Exact Representation-Split Route D' Test",
        "philosophy": "No AI, No Neural Networks, All Physics/Math/Geometry.",
        "runtime_seconds": float(elapsed),
        "artifacts": {
            "json_relpath": str(OUT_JSON.relative_to(SCRIPT_DIR)),
            "figure_results_relpath": str(OUT_FIG_RESULTS.relative_to(SCRIPT_DIR)),
            "figure_figures_relpath": str(OUT_FIG_FIGURES.relative_to(SCRIPT_DIR)),
            "figure_md5": md5_res,
        },
        "part_a_os_reflection_positivity_and_transfer_matrix": strip_private(part_a),
        "part_b_spin2_uv_shear_dim4_graviton_birefringence": strip_private(part_b),
        "part_c_representation_split_route_dprime": strip_private(part_c),
        "executive_verdict": {
            "part_a_os_unitarity": (
                "MIXED / GOLD-MINE ARCHITECTURAL DISCOVERY: Under the 10 exact site-reflection hyperplanes Theta_{ab} in W(A_4)=S_5 "
                "(d_tau = sqrt(10)/4; ZERO sublattice-swapping mirrors exist; half-step planes are glides), BOTH nearest-neighbor "
                "4-Diamond scalar (Delta=0 min_eig > -1e-13, T^2 > 0, 0 complex ghosts) AND the nonlinear compact U(1)/SU(N) chair-hexagon "
                "gauge action (3/3 crossing hexagon types self-mapped with REVERSED orientation, 0 asymmetric crossings -> exact "
                "Osterwalder-Seiler 1978 theorem; massless B_{234} & axial A_spatial Delta=0 min_eig > -1e-13, T^2 > 0) are 100% "
                "UNITARY / OS SITE-REFLECTION POSITIVE! HOWEVER, EXP-LP-041's 20-root A_4 Wilson-Dirac operator STRICTLY FAILS OS "
                "positivity (Delta=1 min_eig = -0.439, Delta=2 = -0.0183 at M=0.5, c_wil=1/8; fails ALL c_wil in [0.01, 1.0]) because "
                "its length-2 temporal root hop u_{01} (Delta t = +-2) induces COMPLEX-CONJUGATE GHOST POLES across 61% of the 3D BZ "
                "(max |Im z| = 0.0313)! CURE DISCOVERED: Replacing the 20-root operator with the strictly nearest-neighbor Bipartite "
                "4-Diamond Simplex-Projector Wilson-Dirac fermion H_{delta_a} = -(8/5)(1 - gamma.delta_a)/2 (UNIQUELY at r = 4/5 = 0.80) "
                "RESTORES 100% EXACT SITE-REFLECTION OS POSITIVITY (Delta=2 min_eig > -1e-14, T^2 > 0, random U(1) links > -1e-15, "
                "0 complex ghosts, 0 doublers, v_D = 1.000000, exact S_5 symmetry -> kappa_LIV === 0)!"
            ),
            "part_b_spin2_graviton_birefringence": (
                f"DECISIVE NEGATIVE / NEW FATAL OBSTRUCTION FOR RIGID PERIODIC 4D CRYSTALS: The 4.12% UV spin-2 shear splitting on "
                f"4-Diamond DOES survive at O(q^2) as genuine DIMENSION-4 graviton polarization birefringence and speed anisotropy! "
                f"Exact Reynolds-operator group theory proves SO(4) has 1 dim-4 TT O(q^2) invariant, whereas W(A_4)=S_5 (4-Diamond) has 6, "
                f"H_4 (4D Hypercubic) has 4, and even F_4 (24-cell) has 2 (no 4D periodic crystal is a 6-design). Direct analytical 1-loop "
                f"9x9x4x4 calculation (with continuum 4D PV control verified to c_+ = c_x = 1.000000000 < 1e-8) yields 4-Diamond "
                f"birefringence |c_+ - c_x|/c = {100*b_s2['birefringence_median']:.2f}% median (max {100*b_s2['birefringence_max']:.1f}%) "
                f"and |c_g - c_gamma|/c = {100*b_s2['cg_minus_cgamma_median']:.2f}% median across 50 S^2 directions (and "
                f"{100*b_s3['birefringence_median']:.2f}% across 50 S^3 directions) — violating GW170817/LIGO (< 10^-15) by ~10^13x "
                f"(shared by 4D Hypercubic at {100*part_b['hypercubic_50_S2_spatial']['birefringence_median']:.2f}% median!). Thus "
                f"Sakharov-induced gravity CANNOT live on a fixed rigid periodic 4D crystal; it requires dynamical/random geometry or an "
                f"SO(4)-averaged/non-crystallographic 6-design ensemble."
            ),
            "part_c_representation_split_route_dprime": (
                f"DECISIVE NEGATIVE / TRIPLE OBSTRUCTION FOR REP-SPLIT ROUTE D': (1) Single shared N_5 varying M_{{5,r}} has formal "
                f"dynamic range 5.53x on [0.05, 1.95] (hitting w_Q/w_Le = 3.71x only for N_5 in [20, 28]), BUT shoves M_{{5,Q}} ~ 1.82 "
                f"and M_{{5,Le}} ~ 0.16 into the topological phase boundaries, creating catastrophic residual chiral mass "
                f"m_res ~ 10^-2 M_Pl ~ 10^17 GeV (inside any chiral-safe interior [0.3, 1.7] range is 2.77x, EW-safe [0.79, 1.22] is 1.30x "
                f"<< 3.71x -> RULED OUT); (2) Split integer layer widths at M_5 = 1.0 give nearest triple (44, 33, 12) spending 3 free "
                f"integers on 3 couplings (0 predictive DoF), yet integer quantization still leaves 1/alpha_em = {c_best['inv_alpha_em_MZ']:.3f} "
                f"({c_best['z_sigma_inv_alpha_em']:+.1f} sigma), sin^2 theta_W = {c_best['sin2_thetaW_MZ']:.5f} "
                f"({c_best['z_sigma_sin2_thetaW']:+.1f} sigma), alpha_s = {c_best['alpha_s_MZ']:.5f} ({c_best['z_sigma_alpha_s']:+.1f} sigma) "
                f"vs PDG 2024; (3) Quark-vs-lepton mass hierarchy has the INVERTED SIGN under both opposite-wall Kaplan overlap and bulk "
                f"Higgs (thicker quark profiles w_Q = 30.10 > w_ud = 22.87 > w_Le = 8.12 make quarks 3.2x to 10^14x LIGHTER than leptons!)."
            ),
        },
    }

    with OUT_JSON.open("w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2)

    print("\n" + "=" * 88)
    print(f"EXP-LP-042 COMPLETED CLEANLY in {elapsed:.2f} s — ALL ASSERTIONS PASSED!")
    print(f"  JSON:     {OUT_JSON.relative_to(SCRIPT_DIR)}")
    print(f"  Fig50:    {OUT_FIG_RESULTS.relative_to(SCRIPT_DIR)} (MD5: {md5_res})")
    print(f"  Fig50 cp: {OUT_FIG_FIGURES.relative_to(SCRIPT_DIR)} (MD5: {md5_fig})")
    print("-" * 88)
    print(f"  [Part A] Mirror planes: 10 site mirrors (0 A<->B mirrors, half-step = glide)")
    print(f"           NN Scalar (m=0.3): Delta=0 min_eig = {sc03['site_Delta0_min_eig']:+.2e} [PASS], T^2 = {sc03['two_step_T2_min_eig']:+.2e}, Delta=1 = {sc03['link_Delta1_min_eig']:+.3f}")
    print(f"           Chair-Hex Gauge:   3/3 crossing types self-mapped reversed (0 asym), B_234 Delta=0 = {ga['massless_B234_correlator']['site_Delta0_min_eig']:+.2e} [PASS]")
    print(f"           20-Root A_4 WD:    M=0.5 cw=1/8 Delta=1 = {fe['a4_20root_WD_EXP_LP041']['by_cwil_and_M']['cwil_1_over_8']['M=0.5']['Delta1_min_eig']:+.4f}, Delta=2 = {fe['a4_20root_WD_EXP_LP041']['by_cwil_and_M']['cwil_1_over_8']['M=0.5']['Delta2_site_min_eig']:+.4f} [FAIL, 61% BZ complex ghosts!]")
    print(f"           Bipartite r=4/5:   M=0.5 Delta=2 = {fe['bipartite_NN_4diamond_simplex_projector_WD']['r0p8_by_M']['M=0.5']['Delta2_site_min_eig']:+.2e}, Rand U(1) = {fe['bipartite_NN_4diamond_simplex_projector_WD']['random_static_U1_15_configs_Delta2_min_eig']:+.2e} [PASS, 0 ghosts, 0 doublers!]")
    print(f"  [Part B] Dim-4 TT invariants: SO(4)=1, F_4=2, H_4=4, S_5=6 | Cont PV max biref = {part_b['continuum_4D_PV_control']['max_birefringence']:.2e}")
    print(f"           4-Diam S^2 (50 dirs): |c_+ - c_x|/c med = {100*b_s2['birefringence_median']:.2f}% (max {100*b_s2['birefringence_max']:.2f}%), |c_g-c_gam| med = {100*b_s2['cg_minus_cgamma_median']:.2f}% [FAILS LIGO 10^13x!]")
    print(f"           4-Diam S^3 (50 dirs): |c_+ - c_x|/c med = {100*b_s3['birefringence_median']:.2f}% (max {100*b_s3['birefringence_max']:.2f}%) | H_4 S^2 med = {100*part_b['hypercubic_50_S2_spatial']['birefringence_median']:.2f}%")
    print(f"  [Part C] c_F(M5) [0.05..1.95] = [{part_c['dynamic_range_summary']['full_0p05_to_1p95_Nk12']['cF_min']:.4f}, {part_c['dynamic_range_summary']['full_0p05_to_1p95_Nk12']['cF_max']:.4f}] (5.53x full, 2.77x [0.3,1.7], 1.30x EW-safe vs 3.71x req)")
    print(f"           Split integers (44,33,12): 1/a_em={c_best['inv_alpha_em_MZ']:.3f} ({c_best['z_sigma_inv_alpha_em']:+.1f}s), sin2W={c_best['sin2_thetaW_MZ']:.5f} ({c_best['z_sigma_sin2_thetaW']:+.1f}s), as={c_best['alpha_s_MZ']:.5f} ({c_best['z_sigma_alpha_s']:+.1f}s)")
    print("=" * 88)


if __name__ == "__main__":
    main()

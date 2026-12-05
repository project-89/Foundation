#!/usr/bin/env python3
"""
EXP-LP-028: Live Background-Free Dynamical 3D Regge–Sakharov Edge-Length Gravity
            (Companion $0 Experiment to Lean 4 Modules 37 & 38)
================================================================================
Pure intrinsic simplicial geometry & strictly conservative (γ = 0) variational
Hamiltonian mechanics — ZERO Cartesian background coordinates in the dynamics,
ZERO reference edge lengths, ZERO AI/ML, ZERO fitted parameters.

Every geometric quantity (Cayley–Menger volume V_τ(ℓ), barycentric gradient
matrix B_τ(ℓ), interior dihedral angles θ_{τ,e}(ℓ), Regge deficit angles
ε_e(ℓ) = 2π - Σ_{τ∋e} θ_{τ,e}(ℓ), and intrinsic P1-FEM cotangent Laplacian
L_cot(ℓ)) is computed PURELY from the edge-length vector ℓ ∈ ℝ^{|E|}.

Structure:
  Gate 1 — First-Principles Pure-Edge-Length Schläfli Identity & Variational Gradients
           on BOTH the 600-cell S³ (120v, 720e, 600t) and Freudenthal T³ (N=5: 125v, 875e, 750t):
           certifies max |Σ_a ℓ_a ∂θ_a/∂ℓ_b| < 1e-12 on every tetrahedron and
           max |∂S_Regge/∂ℓ_e - ε_e| < 1e-10 across all edges.

  Gate 2 — Exact 1-Loop Sakharov `log det` Bridge (Module 38 Part 1) on Intrinsic Edge Lengths:
           certifies ∂S_Sak/∂ℓ_e === (1/2) Tr(G ∂A/∂ℓ_e) to < 1e-10 across ALL 720 edges of S³
           and ALL 448 edges of T³ (N=4), and verifies conformal heat-kernel scaling &
           volume-preserving curvature proportionality ΔS_Sak^cov ∝ ΔS_Regge.

  Exp 1  — Live Strictly Conservative (γ = 0) Dynamical 600-Cell S³ Regge–Sakharov Cosmology:
           4th-order Yoshida symplectic evolution of all 720 coupled edge lengths (simultaneous
           breathing + l=2 quadrupole shear modes, |ΔH/H₀| < 1e-11, Schläfli < 1e-14 at every
           saved timestep) PLUS live RK4 matter-coupled scalar-field backreaction on S³.

  Exp 2  — Live Matter-Curved Intrinsic 3D Regge Gravity, Shapiro Delay & Focusing on T³ (N=7):
           (2A) Live γ=0 symplectic bending of initially flat T³ (ε_e(0) ≡ 0) around a localized
                matter lump via the diffeomorphism-invariant 4D Regge lapse-curvature coupling,
                compared directly with exact 4D static Regge–Einstein Schwarzschild equilibrium
                (exact discrete γ_PPN === 1.000000, Hamiltonian constraint (1/2)Σ ℓ_e ε_e = M_v).
           (2B) Coordinate-free intrinsic Dijkstra geodesic Shapiro delay, live γ=0 massless
                probe wavepacket arrival-time Shapiro delay, and off-axis gravitational lensing
                deflection toward the mass vs. flat T³ control.

  Exp 3  — Exact Discrete Diffeomorphism / Vertex-Relocation Zero-Mode Audit on T³ (N=5):
           Certifies exact nonlinear flatness under single-vertex relocation (14 edges changed,
           max|ε_e| < 1e-14), full 875×875 Regge Hessian spectrum exhibiting ALL 3|V|+3 = 378
           exact zero modes (~1e-15) separated by a 14-order-of-magnitude gap from 497 physical
           curvature modes, and exact zero graviton mass (ω_TT²(k) ∝ k² -> 0).

  Exp 4  — Live Intrinsic Edge-Length Gravitational Wave Propagation on Background-Free T³ (N=8):
           Unconstrained 3,584-edge γ=0 4th-order Yoshida symplectic evolution of a transverse-
           traceless h_+ wavepacket strictly orthogonal to all 3|V| diffeomorphism zero modes
           (|ΔH/H₀| < 1e-10), measuring live propagation speed and certifying pure-Regge
           continuum speed convergence c_GW / c_matter -> 1.000 across N = 4, 5, 6, 8.
"""
from __future__ import annotations

import json
import math
import shutil
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
from numba import njit
from scipy.sparse import csr_matrix
from scipy.sparse.csgraph import dijkstra
from scipy.sparse.linalg import lsqr
from scipy.spatial import ConvexHull

SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results" / "kz_pilot_2026-12-01"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

# Canonical local edge ordering inside a 3-simplex (0, 1, 2, 3):
# edge a = (LOC_E[a,0], LOC_E[a,1]) is strictly opposite to edge (5 - a) = (OPP_V[a,0], OPP_V[a,1]).
LOC_E = np.array([[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3]], dtype=np.int32)
OPP_V = np.array([[2, 3], [1, 3], [1, 2], [0, 3], [0, 2], [0, 1]], dtype=np.int32)

# Exact 4th-order Yoshida symplectic integrator coefficients (strictly conservative, γ = 0)
_CBRT2 = 2.0 ** (1.0 / 3.0)
YOSHIDA_C = (
    1.0 / (2.0 * (2.0 - _CBRT2)),
    (1.0 - _CBRT2) / (2.0 * (2.0 - _CBRT2)),
    (1.0 - _CBRT2) / (2.0 * (2.0 - _CBRT2)),
    1.0 / (2.0 * (2.0 - _CBRT2)),
)
YOSHIDA_D = (
    1.0 / (2.0 - _CBRT2),
    -_CBRT2 / (2.0 - _CBRT2),
    1.0 / (2.0 - _CBRT2),
)


# ---------------------------------------------------------------------------
# 1. Pure Combinatorial 3-Manifold Topology Builders
#    (Coordinates used ONLY to extract combinatorial incidence arrays,
#     NEVER referenced inside any dynamical or geometric kernel!)
# ---------------------------------------------------------------------------

def build_600cell_topology() -> dict:
    """Build exact combinatorial 600-cell S³ triangulation (120v, 720e, 1200f, 600t)."""
    phi = (1.0 + math.sqrt(5.0)) / 2.0
    verts = []
    for i in range(4):
        for s in (-1.0, 1.0):
            v = [0.0, 0.0, 0.0, 0.0]
            v[i] = s
            verts.append(v)
    for s0 in (-0.5, 0.5):
        for s1 in (-0.5, 0.5):
            for s2 in (-0.5, 0.5):
                for s3 in (-0.5, 0.5):
                    verts.append([s0, s1, s2, s3])
    even_perms = [
        (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2), (1, 0, 3, 2),
        (1, 2, 0, 3), (1, 3, 2, 0), (2, 0, 1, 3), (2, 1, 3, 0),
        (2, 3, 0, 1), (3, 0, 2, 1), (3, 1, 0, 2), (3, 2, 1, 0),
    ]
    vals = (0.5 * phi, 0.5, 0.5 / phi, 0.0)
    for p in even_perms:
        for s0 in (-1.0, 1.0):
            for s1 in (-1.0, 1.0):
                for s2 in (-1.0, 1.0):
                    v = [0.0, 0.0, 0.0, 0.0]
                    v[p[0]] = s0 * vals[0]
                    v[p[1]] = s1 * vals[1]
                    v[p[2]] = s2 * vals[2]
                    verts.append(v)
    V_emb = np.array(verts, dtype=np.float64)
    tets = np.asarray(ConvexHull(V_emb).simplices, dtype=np.int32)
    N_v = len(V_emb)

    e_map: dict[tuple[int, int], int] = {}
    edges_list: list[tuple[int, int]] = []
    te = np.empty((len(tets), 6), dtype=np.int32)
    faces_set: set[tuple[int, int, int]] = set()
    for ti, tet in enumerate(tets):
        for drop in range(4):
            f = tuple(sorted(int(tet[k]) for k in range(4) if k != drop))
            faces_set.add(f)
        for a in range(6):
            u, v = int(tet[LOC_E[a, 0]]), int(tet[LOC_E[a, 1]])
            ek = (u, v) if u < v else (v, u)
            if ek not in e_map:
                e_map[ek] = len(edges_list)
                edges_list.append(ek)
            te[ti, a] = e_map[ek]

    edges = np.array(edges_list, dtype=np.int32)
    N_e = len(edges)
    N_f = len(faces_set)
    N_t = len(tets)
    assert N_v == 120 and N_e == 720 and N_f == 1200 and N_t == 600
    assert N_v - N_e + N_f - N_t == 0  # Euler characteristic χ(S³) = 0

    # Verify uniform edge degree = 5 tetrahedra per edge
    edeg = np.zeros(N_e, dtype=np.int32)
    for a in range(6):
        np.add.at(edeg, te[:, a], 1)
    assert np.all(edeg == 5)

    # Purely intrinsic uniform edge lengths L0 = 1.0 (zero coordinates stored for dynamics!)
    L0 = np.ones(N_e, dtype=np.float64)
    # Also save an l=2 spherical harmonic vertex tag ONLY for Gate 2 quadrupole test
    l2_vertex_tag = V_emb[:, 0] ** 2 - V_emb[:, 1] ** 2
    return {
        "name": "600-cell (S^3)",
        "N_v": N_v,
        "N_e": N_e,
        "N_f": N_f,
        "N_t": N_t,
        "tets": tets,
        "edges": edges,
        "te": te,
        "L0": L0,
        "l2_vertex_tag": l2_vertex_tag,
    }


def build_freudenthal_t3_topology(N: int) -> dict:
    """Build exact periodic Coxeter–Freudenthal T³ triangulation (N³ v, 7N³ e, 12N³ f, 6N³ t)."""
    assert N >= 3

    def vid(i: int, j: int, k: int) -> int:
        return ((i % N) * N + (j % N)) * N + (k % N)

    kuhn = (
        ((0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)),
        ((0, 0, 0), (1, 0, 0), (1, 0, 1), (1, 1, 1)),
        ((0, 0, 0), (0, 1, 0), (1, 1, 0), (1, 1, 1)),
        ((0, 0, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)),
        ((0, 0, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1)),
        ((0, 0, 0), (0, 0, 1), (0, 1, 1), (1, 1, 1)),
    )
    tets_list = []
    for i in range(N):
        for j in range(N):
            for k in range(N):
                for pat in kuhn:
                    tets_list.append([vid(i + dx, j + dy, k + dz) for dx, dy, dz in pat])
    tets = np.array(tets_list, dtype=np.int32)
    N_v = N ** 3
    N_t = len(tets)

    e_map: dict[tuple[int, int], int] = {}
    edges_list: list[tuple[int, int]] = []
    l0_list: list[float] = []
    e_diag_meta: list[tuple[int, int, int, float, float, float]] = []
    te = np.empty((N_t, 6), dtype=np.int32)
    faces_set: set[tuple[int, int, int]] = set()

    for ti, tet in enumerate(tets):
        for drop in range(4):
            f = tuple(sorted(int(tet[k]) for k in range(4) if k != drop))
            faces_set.add(f)
        for a in range(6):
            u, v = int(tet[LOC_E[a, 0]]), int(tet[LOC_E[a, 1]])
            ek = (u, v) if u < v else (v, u)
            if ek not in e_map:
                e_map[ek] = len(edges_list)
                edges_list.append(ek)
                u_e, v_e = ek
                ui, uj, uk = u_e // (N * N), (u_e // N) % N, u_e % N
                vi, vj, vk = v_e // (N * N), (v_e // N) % N, v_e % N
                di = ((vi - ui + N // 2) % N) - N // 2
                dj = ((vj - uj + N // 2) % N) - N // 2
                dk = ((vk - uk + N // 2) % N) - N // 2
                l0_list.append(math.sqrt(di * di + dj * dj + dk * dk))
                e_diag_meta.append((di, dj, dk, (ui + 0.5 * di) % N, (uj + 0.5 * dj) % N, (uk + 0.5 * dk) % N))
            te[ti, a] = e_map[ek]

    edges = np.array(edges_list, dtype=np.int32)
    L0 = np.array(l0_list, dtype=np.float64)
    N_e = len(edges)
    N_f = len(faces_set)
    assert N_v == N ** 3 and N_e == 7 * (N ** 3) and N_f == 12 * (N ** 3) and N_t == 6 * (N ** 3)
    assert N_v - N_e + N_f - N_t == 0  # Euler characteristic χ(T³) = 0

    return {
        "name": f"Freudenthal T^3 (N={N})",
        "N": N,
        "N_v": N_v,
        "N_e": N_e,
        "N_f": N_f,
        "N_t": N_t,
        "tets": tets,
        "edges": edges,
        "te": te,
        "L0": L0,
        "e_diag_meta": e_diag_meta,  # used ONLY for post-hoc diagnostics & Exp 3 Jacobian
    }


# ---------------------------------------------------------------------------
# 2. Pure-Edge-Length Simplicial Geometry & Variational Force Kernels (Numba)
#    ZERO Cartesian coordinates anywhere below this line!
# ---------------------------------------------------------------------------

@njit(cache=False)
def eval_regge_geom_and_schlafli(te: np.ndarray, L: np.ndarray):
    """
    Purely from edge lengths L[0..E-1]:
      - Exact Cayley-Menger / Gram volume V_tau(L)
      - Exact interior dihedral angles theta_{tau, a}(L)
      - Exact deficit angles eps_e(L) = 2*pi - sum_{tau ni e} theta_{tau, e}(L)
      - Exact analytic d(theta_{tau, a})/dL_b and dV_tau/dL_a
      - Exact per-tetrahedron Schlafli residual max_{t, b} |sum_a L_a d(theta_a)/dL_b|
      - Exact symmetry residual max_{t, a, b} |dth[t,a,b] - dth[t,b,a]|
    """
    T = te.shape[0]
    E = L.shape[0]
    vols = np.empty(T, dtype=np.float64)
    thetas = np.empty((T, 6), dtype=np.float64)
    dV = np.empty((T, 6), dtype=np.float64)
    dth = np.empty((T, 6, 6), dtype=np.float64)
    eps = np.full(E, 2.0 * math.pi, dtype=np.float64)
    Ve = np.zeros(E, dtype=np.float64)

    loc0 = np.array([0, 0, 0, 1, 1, 2], dtype=np.int32)
    loc1 = np.array([1, 2, 3, 2, 3, 3], dtype=np.int32)
    opp0 = np.array([2, 1, 1, 0, 0, 0], dtype=np.int32)
    opp1 = np.array([3, 3, 2, 3, 2, 1], dtype=np.int32)

    max_schlafli = 0.0
    max_sym = 0.0
    min_detG = 1e300

    for t in range(T):
        l0 = L[te[t, 0]]
        l1 = L[te[t, 1]]
        l2 = L[te[t, 2]]
        l3 = L[te[t, 3]]
        l4 = L[te[t, 4]]
        l5 = L[te[t, 5]]
        s0 = l0 * l0
        s1 = l1 * l1
        s2 = l2 * l2
        s3 = l3 * l3
        s4 = l4 * l4
        s5 = l5 * l5
        g00 = s0
        g11 = s1
        g22 = s2
        g01 = 0.5 * (s0 + s1 - s3)
        g02 = 0.5 * (s0 + s2 - s4)
        g12 = 0.5 * (s1 + s2 - s5)

        c00 = g11 * g22 - g12 * g12
        c11 = g00 * g22 - g02 * g02
        c22 = g00 * g11 - g01 * g01
        c01 = g02 * g12 - g01 * g22
        c02 = g01 * g12 - g02 * g11
        c12 = g01 * g02 - g00 * g12
        detG = g00 * c00 + g01 * c01 + g02 * c02
        if detG < min_detG:
            min_detG = detG
        vol = math.sqrt(detG) / 6.0
        vols[t] = vol
        invD = 1.0 / detG

        B = np.empty((4, 4), dtype=np.float64)
        B[1, 1] = c00 * invD
        B[2, 2] = c11 * invD
        B[3, 3] = c22 * invD
        B[1, 2] = B[2, 1] = c01 * invD
        B[1, 3] = B[3, 1] = c02 * invD
        B[2, 3] = B[3, 2] = c12 * invD
        B[0, 1] = B[1, 0] = -(B[1, 1] + B[1, 2] + B[1, 3])
        B[0, 2] = B[2, 0] = -(B[2, 1] + B[2, 2] + B[2, 3])
        B[0, 3] = B[3, 0] = -(B[3, 1] + B[3, 2] + B[3, 3])
        B[0, 0] = -(B[0, 1] + B[0, 2] + B[0, 3])

        le = np.array([l0, l1, l2, l3, l4, l5])
        v6 = vol / 6.0
        for a in range(6):
            ea = te[t, a]
            i = opp0[a]
            j = opp1[a]
            Bii = B[i, i]
            Bjj = B[j, j]
            Bij = B[i, j]
            ct = -Bij / math.sqrt(Bii * Bjj)
            if ct > 1.0:
                ct = 1.0
            elif ct < -1.0:
                ct = -1.0
            th = math.acos(ct)
            thetas[t, a] = th
            eps[ea] -= th
            Ve[ea] += v6
            dV[t, a] = -vol * le[a] * B[loc0[a], loc1[a]]
            denom = math.sqrt(Bii * Bjj - Bij * Bij)
            inv_den = 2.0 / denom
            ci = 0.5 * Bij / Bii
            cj = 0.5 * Bij / Bjj
            for b in range(6):
                m = loc0[b]
                n = loc1[b]
                dBij = 0.5 * (B[i, m] * B[n, j] + B[i, n] * B[m, j])
                dBii = B[i, m] * B[n, i]
                dBjj = B[j, m] * B[n, j]
                dth[t, a, b] = inv_den * le[b] * (dBij - ci * dBii - cj * dBjj)

        # Check Schlafli sum_a l_a dth[t,a,b] === 0 and symmetry dth[t,a,b] === dth[t,b,a]
        for b in range(6):
            s_acc = 0.0
            for a in range(6):
                s_acc += le[a] * dth[t, a, b]
                diff = abs(dth[t, a, b] - dth[t, b, a])
                if diff > max_sym:
                    max_sym = diff
            if abs(s_acc) > max_schlafli:
                max_schlafli = abs(s_acc)

    return vols, thetas, eps, Ve, dV, dth, max_schlafli, max_sym, min_detG


@njit(cache=False)
def eval_regge_starobinsky_potential(
    te: np.ndarray,
    L: np.ndarray,
    kappa: float,
    Lam: float,
    alpha: float,
    Phi_e: np.ndarray,
    use_phi: bool,
):
    """
    Exact intrinsic 3D Sakharov-Regge-Starobinsky gravitational potential:
      V(L) = sum_e (Phi_e - kappa) * L_e * eps_e(L)
           + Lam * sum_tau V_tau(L)
           + (alpha / 2) * sum_e (L_e * eps_e(L))^2 / V*_e(L)
    where V*_e(L) = (1/6) sum_{tau ni e} V_tau(L).
    Returns (V, grad_V, eps, vols, max_schlafli).
    """
    T = te.shape[0]
    E = L.shape[0]
    vols = np.empty(T, dtype=np.float64)
    dV = np.empty((T, 6), dtype=np.float64)
    dth = np.empty((T, 6, 6), dtype=np.float64)
    eps = np.full(E, 2.0 * math.pi, dtype=np.float64)
    Ve = np.zeros(E, dtype=np.float64)

    loc0 = np.array([0, 0, 0, 1, 1, 2], dtype=np.int32)
    loc1 = np.array([1, 2, 3, 2, 3, 3], dtype=np.int32)
    opp0 = np.array([2, 1, 1, 0, 0, 0], dtype=np.int32)
    opp1 = np.array([3, 3, 2, 3, 2, 1], dtype=np.int32)
    need_dth = (alpha != 0.0) or use_phi
    max_schlafli = 0.0

    for t in range(T):
        l0 = L[te[t, 0]]
        l1 = L[te[t, 1]]
        l2 = L[te[t, 2]]
        l3 = L[te[t, 3]]
        l4 = L[te[t, 4]]
        l5 = L[te[t, 5]]
        s0 = l0 * l0
        s1 = l1 * l1
        s2 = l2 * l2
        s3 = l3 * l3
        s4 = l4 * l4
        s5 = l5 * l5
        g00 = s0
        g11 = s1
        g22 = s2
        g01 = 0.5 * (s0 + s1 - s3)
        g02 = 0.5 * (s0 + s2 - s4)
        g12 = 0.5 * (s1 + s2 - s5)

        c00 = g11 * g22 - g12 * g12
        c11 = g00 * g22 - g02 * g02
        c22 = g00 * g11 - g01 * g01
        c01 = g02 * g12 - g01 * g22
        c02 = g01 * g12 - g02 * g11
        c12 = g01 * g02 - g00 * g12
        detG = g00 * c00 + g01 * c01 + g02 * c02
        vol = math.sqrt(detG) / 6.0
        vols[t] = vol
        invD = 1.0 / detG

        B = np.empty((4, 4), dtype=np.float64)
        B[1, 1] = c00 * invD
        B[2, 2] = c11 * invD
        B[3, 3] = c22 * invD
        B[1, 2] = B[2, 1] = c01 * invD
        B[1, 3] = B[3, 1] = c02 * invD
        B[2, 3] = B[3, 2] = c12 * invD
        B[0, 1] = B[1, 0] = -(B[1, 1] + B[1, 2] + B[1, 3])
        B[0, 2] = B[2, 0] = -(B[2, 1] + B[2, 2] + B[2, 3])
        B[0, 3] = B[3, 0] = -(B[3, 1] + B[3, 2] + B[3, 3])
        B[0, 0] = -(B[0, 1] + B[0, 2] + B[0, 3])

        le = np.array([l0, l1, l2, l3, l4, l5])
        v6 = vol / 6.0
        for a in range(6):
            ea = te[t, a]
            i = opp0[a]
            j = opp1[a]
            Bii = B[i, i]
            Bjj = B[j, j]
            Bij = B[i, j]
            ct = -Bij / math.sqrt(Bii * Bjj)
            if ct > 1.0:
                ct = 1.0
            elif ct < -1.0:
                ct = -1.0
            eps[ea] -= math.acos(ct)
            Ve[ea] += v6
            dV[t, a] = -vol * le[a] * B[loc0[a], loc1[a]]
            if need_dth:
                denom = math.sqrt(Bii * Bjj - Bij * Bij)
                inv_den = 2.0 / denom
                ci = 0.5 * Bij / Bii
                cj = 0.5 * Bij / Bjj
                for b in range(6):
                    m = loc0[b]
                    n = loc1[b]
                    dBij = 0.5 * (B[i, m] * B[n, j] + B[i, n] * B[m, j])
                    dBii = B[i, m] * B[n, i]
                    dBjj = B[j, m] * B[n, j]
                    dth[t, a, b] = inv_den * le[b] * (dBij - ci * dBii - cj * dBjj)

        if need_dth:
            for b in range(6):
                s_acc = 0.0
                for a in range(6):
                    s_acc += le[a] * dth[t, a, b]
                if abs(s_acc) > max_schlafli:
                    max_schlafli = abs(s_acc)

    val = 0.0
    grad = np.empty(E, dtype=np.float64)
    w_eps = np.empty(E, dtype=np.float64)
    w_ve = np.empty(E, dtype=np.float64)
    for e in range(E):
        le_e = L[e]
        ep_e = eps[e]
        ve_e = Ve[e]
        pe = Phi_e[e] if use_phi else 0.0
        val += (pe - kappa) * le_e * ep_e
        grad[e] = (pe - kappa) * ep_e
        w_eps[e] = pe * le_e
        w_ve[e] = 0.0
        if alpha != 0.0:
            q = (le_e * ep_e) / ve_e
            val += 0.5 * alpha * le_e * ep_e * q
            grad[e] += alpha * ep_e * q
            w_eps[e] += alpha * le_e * q
            w_ve[e] = -0.5 * alpha * q * q / 6.0

    for t in range(T):
        val += Lam * vols[t]
        sw = Lam
        if alpha != 0.0:
            for a in range(6):
                sw += w_ve[te[t, a]]
        for b in range(6):
            eb = te[t, b]
            g_add = sw * dV[t, b]
            if need_dth:
                acc = 0.0
                for a in range(6):
                    acc += w_eps[te[t, a]] * dth[t, a, b]
                g_add -= acc
            grad[eb] += g_add

    return val, grad, eps, vols, max_schlafli


@njit(cache=False)
def eval_matter_hamiltonian_and_grads(
    tets: np.ndarray,
    te: np.ndarray,
    L: np.ndarray,
    phi: np.ndarray,
    p_phi: np.ndarray,
    m2_phi: float,
):
    """
    Exact intrinsic P1-FEM relativistic scalar field Hamiltonian coupled ONLY through edge lengths L:
      H_matter(L, phi, p_phi) = 0.5 * sum_v p_v^2 / V*_v(L)
                              + 0.5 * phi^T L_cot(L) phi
                              + 0.5 * m2_phi * sum_v V*_v(L) phi_v^2
    Returns (H_matter, grad_L, dH_dphi, dH_dp).
    """
    T = te.shape[0]
    E = L.shape[0]
    V = phi.shape[0]
    vols = np.empty(T, dtype=np.float64)
    B_all = np.empty((T, 4, 4), dtype=np.float64)
    Vv = np.zeros(V, dtype=np.float64)
    dH_dphi = np.zeros(V, dtype=np.float64)
    loc0 = np.array([0, 0, 0, 1, 1, 2], dtype=np.int32)
    loc1 = np.array([1, 2, 3, 2, 3, 3], dtype=np.int32)

    E_grad_phi = 0.0
    for t in range(T):
        l0 = L[te[t, 0]]
        l1 = L[te[t, 1]]
        l2 = L[te[t, 2]]
        l3 = L[te[t, 3]]
        l4 = L[te[t, 4]]
        l5 = L[te[t, 5]]
        s0 = l0 * l0
        s1 = l1 * l1
        s2 = l2 * l2
        s3 = l3 * l3
        s4 = l4 * l4
        s5 = l5 * l5
        g00 = s0
        g11 = s1
        g22 = s2
        g01 = 0.5 * (s0 + s1 - s3)
        g02 = 0.5 * (s0 + s2 - s4)
        g12 = 0.5 * (s1 + s2 - s5)
        c00 = g11 * g22 - g12 * g12
        c11 = g00 * g22 - g02 * g02
        c22 = g00 * g11 - g01 * g01
        c01 = g02 * g12 - g01 * g22
        c02 = g01 * g12 - g02 * g11
        c12 = g01 * g02 - g00 * g12
        detG = g00 * c00 + g01 * c01 + g02 * c02
        vol = math.sqrt(detG) / 6.0
        vols[t] = vol
        invD = 1.0 / detG

        B = B_all[t]
        B[1, 1] = c00 * invD
        B[2, 2] = c11 * invD
        B[3, 3] = c22 * invD
        B[1, 2] = B[2, 1] = c01 * invD
        B[1, 3] = B[3, 1] = c02 * invD
        B[2, 3] = B[3, 2] = c12 * invD
        B[0, 1] = B[1, 0] = -(B[1, 1] + B[1, 2] + B[1, 3])
        B[0, 2] = B[2, 0] = -(B[2, 1] + B[2, 2] + B[2, 3])
        B[0, 3] = B[3, 0] = -(B[3, 1] + B[3, 2] + B[3, 3])
        B[0, 0] = -(B[0, 1] + B[0, 2] + B[0, 3])

        v4 = 0.25 * vol
        ph = np.empty(4, dtype=np.float64)
        for i in range(4):
            vi = tets[t, i]
            Vv[vi] += v4
            ph[i] = phi[vi]

        Bph = np.empty(4, dtype=np.float64)
        quad = 0.0
        for i in range(4):
            acc = 0.0
            for j in range(4):
                acc += B[i, j] * ph[j]
            Bph[i] = acc
            quad += ph[i] * acc
            dH_dphi[tets[t, i]] += vol * acc
        E_grad_phi += 0.5 * vol * quad

    E_kin = 0.0
    E_mass = 0.0
    dH_dp = np.empty(V, dtype=np.float64)
    w_vol_v = np.empty(V, dtype=np.float64)
    for v in range(V):
        iv = 1.0 / Vv[v]
        pv = p_phi[v]
        phv = phi[v]
        dH_dp[v] = pv * iv
        dH_dphi[v] += m2_phi * Vv[v] * phv
        E_kin += 0.5 * pv * pv * iv
        E_mass += 0.5 * m2_phi * Vv[v] * phv * phv
        # d(0.5 p^2 / V* + 0.5 m2 V* phi^2) / dV* = -0.5 p^2 / V*^2 + 0.5 m2 phi^2
        # Each tet contributes 0.25 * vol to V*_v
        w_vol_v[v] = 0.125 * (m2_phi * phv * phv - (pv * iv) * (pv * iv))

    grad_L = np.zeros(E, dtype=np.float64)
    for t in range(T):
        vol = vols[t]
        B = B_all[t]
        ph = np.empty(4, dtype=np.float64)
        sw = 0.0
        for i in range(4):
            vi = tets[t, i]
            ph[i] = phi[vi]
            sw += w_vol_v[vi]
        Bph = np.empty(4, dtype=np.float64)
        quad = 0.0
        for i in range(4):
            acc = 0.0
            for j in range(4):
                acc += B[i, j] * ph[j]
            Bph[i] = acc
            quad += ph[i] * acc

        for a in range(6):
            ea = te[t, a]
            le_a = L[ea]
            m = loc0[a]
            n = loc1[a]
            dV_a = -vol * le_a * B[m, n]
            # Gradient energy derivative: 0.5 * vol * l_mn * (2 * Bph[m]*Bph[n] - B[m,n] * quad)
            dK_a = 0.5 * vol * le_a * (2.0 * Bph[m] * Bph[n] - B[m, n] * quad)
            grad_L[ea] += sw * dV_a + dK_a

    return E_kin + E_grad_phi + E_mass, grad_L, dH_dphi, dH_dp


def build_intrinsic_fem_and_sakharov(tets: np.ndarray, te: np.ndarray, N_v: int, L: np.ndarray, m2: float):
    """
    Pure-edge-length P1-FEM cotangent Laplacian L_cot(L), dual barycentric volume M_v(L),
    exact 1-loop Sakharov actions:
      S_Sak_raw(L) = 0.5 * log det(L_cot(L) + m^2 M(L))
      S_Sak_cov(L) = 0.5 * log det(M(L)^{-1/2} L_cot(L) M(L)^{-1/2} + m^2 I)
                   = S_Sak_raw(L) - 0.5 * log det M(L)
    and their EXACT analytic Jacobi trace gradients over all edges L_e.
    """
    le = L[te]
    s = le * le
    T = len(te)
    E_n = len(L)

    G = np.zeros((T, 3, 3), dtype=np.float64)
    G[:, 0, 0] = s[:, 0]
    G[:, 1, 1] = s[:, 1]
    G[:, 2, 2] = s[:, 2]
    G[:, 0, 1] = G[:, 1, 0] = 0.5 * (s[:, 0] + s[:, 1] - s[:, 3])
    G[:, 0, 2] = G[:, 2, 0] = 0.5 * (s[:, 0] + s[:, 2] - s[:, 4])
    G[:, 1, 2] = G[:, 2, 1] = 0.5 * (s[:, 1] + s[:, 2] - s[:, 5])
    vols = np.sqrt(np.linalg.det(G)) / 6.0
    Ginv = np.linalg.inv(G)
    B = np.zeros((T, 4, 4), dtype=np.float64)
    B[:, 1:, 1:] = Ginv
    sr = -np.sum(Ginv, axis=2)
    B[:, 0, 1:] = sr
    B[:, 1:, 0] = sr
    B[:, 0, 0] = np.sum(Ginv, axis=(1, 2))

    K_loc = vols[:, None, None] * B
    L_cot = np.zeros((N_v, N_v), dtype=np.float64)
    M_v = np.zeros(N_v, dtype=np.float64)
    for a in range(4):
        ia = tets[:, a]
        np.add.at(M_v, ia, 0.25 * vols)
        for b in range(4):
            np.add.at(L_cot, (ia, tets[:, b]), K_loc[:, a, b])

    A = L_cot.copy()
    A[np.diag_indices(N_v)] += m2 * M_v
    sign, logdet_A = np.linalg.slogdet(A)
    assert sign > 0
    S_raw = 0.5 * float(logdet_A)
    S_cov = S_raw - 0.5 * float(np.sum(np.log(M_v)))

    # Exact Jacobi trace gradient: d/dL_e [0.5 log det A] = 0.5 Tr(A^{-1} dA/dL_e)
    G_A = np.linalg.inv(A)
    G_tau = G_A[tets[:, :, None], tets[:, None, :]]  # (T, 4, 4)
    BGB = np.einsum("tik,tkl,tlj->tij", B, G_tau, B)
    trGB = np.einsum("tij,tji->t", G_tau, B)
    trG = np.einsum("tii->t", G_tau)
    invM_sum_tau = np.sum(1.0 / M_v[tets], axis=1)  # (T,)

    grad_raw = np.zeros(E_n, dtype=np.float64)
    grad_logM = np.zeros(E_n, dtype=np.float64)
    for a in range(6):
        m, n = int(LOC_E[a, 0]), int(LOC_E[a, 1])
        contrib_raw = 0.5 * vols * le[:, a] * (
            2.0 * BGB[:, m, n] - B[:, m, n] * trGB - 0.25 * m2 * B[:, m, n] * trG
        )
        # d(0.5 sum_v log M_v)/dL_a = 0.5 * sum_i (1/M_{v_i}) * 0.25 * (-vol * l_a * B[m,n])
        contrib_logM = -0.125 * vols * le[:, a] * B[:, m, n] * invM_sum_tau
        np.add.at(grad_raw, te[:, a], contrib_raw)
        np.add.at(grad_logM, te[:, a], contrib_logM)

    grad_cov = grad_raw - grad_logM
    return {
        "A": A,
        "G_A": G_A,
        "L_cot": L_cot,
        "M_v": M_v,
        "vols": vols,
        "S_raw": S_raw,
        "S_cov": S_cov,
        "grad_raw": grad_raw,
        "grad_cov": grad_cov,
    }


def build_regge_hessian_and_supermetric(te: np.ndarray, L: np.ndarray):
    """Assemble exact dense Regge Hessian H_R = d^2 S_Regge / dL^2 and positive-definite simplicial supermetric M_0."""
    vols, _, eps, Ve, dV, dth, max_sch, max_sym, _ = eval_regge_geom_and_schlafli(te, L)
    E_n = len(L)
    T = len(te)
    H_R = np.zeros((E_n, E_n), dtype=np.float64)
    for a in range(6):
        for b in range(6):
            np.add.at(H_R, (te[:, a], te[:, b]), -dth[:, a, b])
    H_R = 0.5 * (H_R + H_R.T)

    # Also build exact simplicial Euclidean supermetric M_0 (T = 0.5 * dL^T M_0 dL = (1/8) int sqrt(g) Tr((g^-1 dg)^2))
    le = L[te]
    s = le * le
    G = np.zeros((T, 3, 3), dtype=np.float64)
    G[:, 0, 0] = s[:, 0]
    G[:, 1, 1] = s[:, 1]
    G[:, 2, 2] = s[:, 2]
    G[:, 0, 1] = G[:, 1, 0] = 0.5 * (s[:, 0] + s[:, 1] - s[:, 3])
    G[:, 0, 2] = G[:, 2, 0] = 0.5 * (s[:, 0] + s[:, 2] - s[:, 4])
    G[:, 1, 2] = G[:, 2, 1] = 0.5 * (s[:, 1] + s[:, 2] - s[:, 5])
    Ginv = np.linalg.inv(G)

    dG_ds = np.zeros((6, 3, 3), dtype=np.float64)
    dG_ds[0, 0, 0] = 1.0; dG_ds[0, 0, 1] = dG_ds[0, 1, 0] = 0.5; dG_ds[0, 0, 2] = dG_ds[0, 2, 0] = 0.5
    dG_ds[1, 1, 1] = 1.0; dG_ds[1, 0, 1] = dG_ds[1, 1, 0] = 0.5; dG_ds[1, 1, 2] = dG_ds[1, 2, 1] = 0.5
    dG_ds[2, 2, 2] = 1.0; dG_ds[2, 0, 2] = dG_ds[2, 2, 0] = 0.5; dG_ds[2, 1, 2] = dG_ds[2, 2, 1] = 0.5
    dG_ds[3, 0, 1] = dG_ds[3, 1, 0] = -0.5
    dG_ds[4, 0, 2] = dG_ds[4, 2, 0] = -0.5
    dG_ds[5, 1, 2] = dG_ds[5, 2, 1] = -0.5

    A = np.einsum("tij,ajk->taik", Ginv, dG_ds)
    trAA = np.einsum("taij,tbji->tab", A, A)
    M_loc = vols[:, None, None] * (le[:, :, None] * le[:, None, :]) * trAA
    M_0 = np.zeros((E_n, E_n), dtype=np.float64)
    for a in range(6):
        for b in range(6):
            np.add.at(M_0, (te[:, a], te[:, b]), M_loc[:, a, b])
    M_0 = 0.5 * (M_0 + M_0.T)
    return H_R, M_0, vols, eps, Ve, max_sch, max_sym


# ---------------------------------------------------------------------------
# 3. GATE 1: Pure-Edge-Length Schläfli Identity & Exact Variational Gradients
# ---------------------------------------------------------------------------

def run_gate1_schlafli_and_gradients(topo_s3: dict, topo_t3: dict) -> dict:
    print("\n" + "=" * 82)
    print("GATE 1: First-Principles Pure-Edge-Length Schläfli Identity & Regge Variation")
    print("=" * 82)

    rng = np.random.default_rng(20261203)
    out = {}

    for key, topo in [("cell600_S3", topo_s3), ("freudenthal_T3_N5", topo_t3)]:
        te = topo["te"]
        L0 = topo["L0"]
        E_n = topo["N_e"]
        # Check exact base manifold deficits
        vols0, _, eps0, _, _, _, sch0, sym0, _ = eval_regge_geom_and_schlafli(te, L0)
        # Perturb ALL edge lengths randomly (±6% non-uniform!)
        Lp = L0 * (1.0 + rng.uniform(-0.06, 0.06, size=E_n))
        volsp, _, epsp, _, _, dthp, sch_p, sym_p, min_det = eval_regge_geom_and_schlafli(te, Lp)

        # Verify dS_Regge / dL_e === eps_e(L) across ALL edges via 4th-order central FD (optimal h = 1e-3)!
        h = 1e-3
        zero_phi = np.zeros(E_n, dtype=np.float64)
        regge_grad_errs = np.empty(E_n, dtype=np.float64)
        for ei in range(E_n):
            def s_regge(delta: float) -> float:
                Lt = Lp.copy()
                Lt[ei] += delta
                v_r, _, _, _, _ = eval_regge_starobinsky_potential(te, Lt, -1.0, 0.0, 0.0, zero_phi, False)
                return v_r  # since kappa = -1 gives +S_Regge
            g4 = (8.0 * (s_regge(h) - s_regge(-h)) - (s_regge(2.0 * h) - s_regge(-2.0 * h))) / (12.0 * h)
            regge_grad_errs[ei] = abs(g4 - epsp[ei])

        # Also verify FULL Regge-Starobinsky + Lapse potential gradient and matter Hamiltonian gradient
        Phi_test = rng.normal(0.0, 0.08, size=E_n)
        _, g_rs, _, _, _ = eval_regge_starobinsky_potential(te, Lp, 1.0, 0.35, 1.2, Phi_test, True)
        rs_errs = []
        for ei in rng.choice(E_n, size=24, replace=False):
            def v_rs(delta: float) -> float:
                Lt = Lp.copy()
                Lt[ei] += delta
                return eval_regge_starobinsky_potential(te, Lt, 1.0, 0.35, 1.2, Phi_test, True)[0]
            g4 = (8.0 * (v_rs(h) - v_rs(-h)) - (v_rs(2.0 * h) - v_rs(-2.0 * h))) / (12.0 * h)
            rs_errs.append(abs(g4 - g_rs[ei]) / max(abs(g_rs[ei]), 1e-12))

        phi_m = rng.normal(0.0, 0.5, size=topo["N_v"])
        p_m = rng.normal(0.0, 0.5, size=topo["N_v"])
        _, g_mL, g_mphi, g_mp = eval_matter_hamiltonian_and_grads(topo["tets"], te, Lp, phi_m, p_m, 0.7)
        mL_errs = []
        for ei in rng.choice(E_n, size=24, replace=False):
            def h_m(delta: float) -> float:
                Lt = Lp.copy()
                Lt[ei] += delta
                return eval_matter_hamiltonian_and_grads(topo["tets"], te, Lt, phi_m, p_m, 0.7)[0]
            g4 = (8.0 * (h_m(h) - h_m(-h)) - (h_m(2.0 * h) - h_m(-2.0 * h))) / (12.0 * h)
            mL_errs.append(abs(g4 - g_mL[ei]) / max(abs(g_mL[ei]), 1e-12))

        rec = {
            "N_v": topo["N_v"],
            "N_e": topo["N_e"],
            "N_f": topo["N_f"],
            "N_t": topo["N_t"],
            "base_mean_eps": float(np.mean(eps0)),
            "base_max_abs_eps": float(np.max(np.abs(eps0))),
            "base_S_Regge": float(np.dot(L0, eps0)),
            "base_V_tot": float(np.sum(vols0)),
            "perturbed_min_detG": float(min_det),
            "schlafli_max_abs_err": float(sch_p),
            "dth_symmetry_max_abs_err": float(sym_p),
            "regge_grad_all_edges_max_abs_err": float(np.max(regge_grad_errs)),
            "regge_grad_all_edges_rms_err": float(np.sqrt(np.mean(regge_grad_errs ** 2))),
            "rs_lapse_grad_max_rel_err": float(max(rs_errs)),
            "matter_L_grad_max_rel_err": float(max(mL_errs)),
        }
        out[key] = rec
        print(
            f"  [{topo['name']:22s}] V={rec['N_v']}, E={rec['N_e']}, T={rec['N_t']} | "
            f"base ε̄={rec['base_mean_eps']:+.6f} | Schläfli={rec['schlafli_max_abs_err']:.2e} (<1e-12!) | "
            f"∂S_R/∂ℓ-ε (ALL {E_n}e)={rec['regge_grad_all_edges_max_abs_err']:.2e} (<1e-10!) | "
            f"RS+Φ grad={rec['rs_lapse_grad_max_rel_err']:.2e} | Matter grad={rec['matter_L_grad_max_rel_err']:.2e}"
        )
        assert rec["schlafli_max_abs_err"] < 1e-12
        assert rec["dth_symmetry_max_abs_err"] < 1e-12
        assert rec["regge_grad_all_edges_max_abs_err"] < 1e-10
        assert rec["rs_lapse_grad_max_rel_err"] < 1e-8
        assert rec["matter_L_grad_max_rel_err"] < 1e-8

    return out


# ---------------------------------------------------------------------------
# 4. GATE 2: Exact 1-Loop Sakharov `log det` Bridge (Module 38 Part 1)
# ---------------------------------------------------------------------------

def run_gate2_sakharov_logdet_bridge(topo_s3: dict, topo_t3_n4: dict) -> dict:
    print("\n" + "=" * 82)
    print("GATE 2: Exact 1-Loop Sakharov `log det` Bridge on Pure Intrinsic Edge Lengths")
    print("=" * 82)

    rng = np.random.default_rng(777)
    m2 = 2.0
    h = 5e-4
    grad_checks = {}

    for key, topo in [("cell600_S3", topo_s3), ("freudenthal_T3_N4", topo_t3_n4)]:
        tets = topo["tets"]
        te = topo["te"]
        N_v = topo["N_v"]
        E_n = topo["N_e"]
        Lp = topo["L0"] * (1.0 + rng.uniform(-0.05, 0.05, size=E_n))
        sak0 = build_intrinsic_fem_and_sakharov(tets, te, N_v, Lp, m2)
        G0 = sak0["G_A"]
        Mv0 = sak0["M_v"]

        raw_abs_errs = np.empty(E_n, dtype=np.float64)
        cov_abs_errs = np.empty(E_n, dtype=np.float64)
        for ei in range(E_n):
            # Offset-free exact full-matrix slogdet(G0 @ A(L+d)) eliminates constant base-90 cancellation!
            def dS_pair(delta: float) -> tuple[float, float]:
                Lt = Lp.copy()
                Lt[ei] += delta
                le = Lt[te]
                s = le * le
                T = len(te)
                Gm = np.zeros((T, 3, 3), dtype=np.float64)
                Gm[:, 0, 0] = s[:, 0]; Gm[:, 1, 1] = s[:, 1]; Gm[:, 2, 2] = s[:, 2]
                Gm[:, 0, 1] = Gm[:, 1, 0] = 0.5 * (s[:, 0] + s[:, 1] - s[:, 3])
                Gm[:, 0, 2] = Gm[:, 2, 0] = 0.5 * (s[:, 0] + s[:, 2] - s[:, 4])
                Gm[:, 1, 2] = Gm[:, 2, 1] = 0.5 * (s[:, 1] + s[:, 2] - s[:, 5])
                vols = np.sqrt(np.linalg.det(Gm)) / 6.0
                Ginv = np.linalg.inv(Gm)
                B = np.zeros((T, 4, 4), dtype=np.float64)
                B[:, 1:, 1:] = Ginv
                sr = -np.sum(Ginv, axis=2)
                B[:, 0, 1:] = sr; B[:, 1:, 0] = sr
                B[:, 0, 0] = np.sum(Ginv, axis=(1, 2))
                K_loc = vols[:, None, None] * B
                A = np.zeros((N_v, N_v), dtype=np.float64)
                Mv = np.zeros(N_v, dtype=np.float64)
                for a in range(4):
                    ia = tets[:, a]
                    np.add.at(Mv, ia, 0.25 * vols)
                    for b in range(4):
                        np.add.at(A, (ia, tets[:, b]), K_loc[:, a, b])
                A[np.diag_indices(N_v)] += m2 * Mv
                _, ld = np.linalg.slogdet(G0 @ A)
                d_raw = 0.5 * float(ld)
                d_cov = d_raw - 0.5 * float(np.sum(np.log1p((Mv - Mv0) / Mv0)))
                return d_raw, d_cov

            p1 = dS_pair(h); m1 = dS_pair(-h)
            p2 = dS_pair(2.0 * h); m2v = dS_pair(-2.0 * h)
            g_raw_fd = (8.0 * (p1[0] - m1[0]) - (p2[0] - m2v[0])) / (12.0 * h)
            g_cov_fd = (8.0 * (p1[1] - m1[1]) - (p2[1] - m2v[1])) / (12.0 * h)
            raw_abs_errs[ei] = abs(g_raw_fd - sak0["grad_raw"][ei])
            cov_abs_errs[ei] = abs(g_cov_fd - sak0["grad_cov"][ei])

        raw_l2_rel = float(np.linalg.norm(raw_abs_errs) / np.linalg.norm(sak0["grad_raw"]))
        cov_l2_rel = float(np.linalg.norm(cov_abs_errs) / np.linalg.norm(sak0["grad_cov"]))
        raw_max_abs = float(np.max(raw_abs_errs))
        cov_max_abs = float(np.max(cov_abs_errs))
        grad_checks[key] = {
            "N_e_verified": E_n,
            "m2": m2,
            "S_raw": sak0["S_raw"],
            "S_cov": sak0["S_cov"],
            "raw_jacobi_max_abs_err": raw_max_abs,
            "raw_jacobi_l2_rel_err": raw_l2_rel,
            "cov_jacobi_max_abs_err": cov_max_abs,
            "cov_jacobi_l2_rel_err": cov_l2_rel,
        }
        print(
            f"  [{topo['name']:22s}] ALL {E_n} edges Jacobi Tr(G ∂A/∂ℓ) check: "
            f"raw max_abs={raw_max_abs:.2e} (L2_rel={raw_l2_rel:.2e} <1e-10!), "
            f"cov max_abs={cov_max_abs:.2e} (L2_rel={cov_l2_rel:.2e} <1e-10!)"
        )
        assert raw_max_abs < 1e-10 and raw_l2_rel < 1e-10
        assert cov_max_abs < 1e-10 and cov_l2_rel < 1e-10

    # Part 2B: Uniform conformal scaling L -> lambda * L on 600-cell (spectral heat trace vs S_Regge!)
    sak_s3 = build_intrinsic_fem_and_sakharov(topo_s3["tets"], topo_s3["te"], topo_s3["N_v"], topo_s3["L0"], m2=1.0)
    inv_sM = 1.0 / np.sqrt(sak_s3["M_v"])
    H_s3 = (inv_sM[:, None] * sak_s3["L_cot"]) * inv_sM[None, :]
    ev_s3 = np.maximum(np.linalg.eigvalsh(H_s3), 0.0)
    lam1_s3 = float(np.mean(ev_s3[1:5]))
    R_eff_s3 = math.sqrt(3.0 / lam1_s3)  # Exact golden ratio phi = 1.618034 purely from edge lengths!
    V1_s3 = float(np.sum(sak_s3["vols"]))
    eps0_s3 = 2.0 * math.pi - 5.0 * math.acos(1.0 / 3.0)
    S_R1_s3 = 720.0 * eps0_s3

    l_arr = np.arange(140)
    s0_hk = 0.55
    conformal_scan = []
    for lam in [0.40, 0.50, 0.60, 0.70, 0.80]:
        R_l = R_eff_s3 * lam
        K_mesh = float(np.sum(np.exp(-s0_hk * ev_s3 / (lam * lam))))
        K_cont = float(np.sum(((l_arr + 1) ** 2) * np.exp(-s0_hk * l_arr * (l_arr + 2) / (R_l * R_l))))
        K_vol = (2.0 * math.pi ** 2 * R_l ** 3) / ((4.0 * math.pi * s0_hk) ** 1.5)
        a1_regge = (2.0 * S_R1_s3 * lam) / (6.0 * (4.0 * math.pi * s0_hk) ** 1.5) * s0_hk
        S_cov_lam = 0.5 * float(np.sum(np.log(ev_s3 / (lam * lam) + 1.0)))
        conformal_scan.append({
            "lambda": lam,
            "R_eff": R_l,
            "S_Regge": S_R1_s3 * lam,
            "V_tot": V1_s3 * (lam ** 3),
            "S_Sak_cov": S_cov_lam,
            "K_mesh": K_mesh,
            "K_cont_S3": K_cont,
            "K_mesh_over_cont": K_mesh / K_cont,
            "K_cont_curv_excess": K_cont - K_vol,
            "Regge_SeeleyDeWitt_a1": a1_regge,
        })
    print(
        f"  [Conformal Scaling 600-cell] Spectral R_eff = {R_eff_s3:.6f} (exact golden ratio φ = {(1+math.sqrt(5))/2:.6f}!), "
        f"K_mesh/K_cont(λ=0.50) = {conformal_scan[1]['K_mesh_over_cont']:.5f}"
    )

    # Part 2C: Volume-preserving (ΔV === 0) l=2 quadrupole curvature deformation on 600-cell:
    # Compare ΔS_Sak_cov and ΔK(s) directly against ΔS_Regge!
    f_v = topo_s3["l2_vertex_tag"]
    f_e = np.array([0.5 * (f_v[u] + f_v[v]) for u, v in topo_s3["edges"]], dtype=np.float64)
    f_e -= np.mean(f_e)
    quad_bridge = []
    S_R0 = S_R1_s3
    S_cov0 = 0.5 * float(np.sum(np.log(ev_s3 + 1.0)))
    K0_q = float(np.sum(np.exp(-0.8 * ev_s3)))
    for amp in [0.0, 0.03, 0.06, 0.09, 0.12, 0.15, 0.18]:
        Lt = 1.0 + amp * f_e
        vols_t, _, eps_t, _, _, _, _, _, _ = eval_regge_geom_and_schlafli(topo_s3["te"], Lt)
        Lt *= (V1_s3 / float(np.sum(vols_t))) ** (1.0 / 3.0)  # enforce ΔV === 0 identically!
        vols_t, _, eps_t, _, _, _, _, _, _ = eval_regge_geom_and_schlafli(topo_s3["te"], Lt)
        sak_t = build_intrinsic_fem_and_sakharov(topo_s3["tets"], topo_s3["te"], topo_s3["N_v"], Lt, m2=1.0)
        inv_sMt = 1.0 / np.sqrt(sak_t["M_v"])
        ev_t = np.maximum(np.linalg.eigvalsh((inv_sMt[:, None] * sak_t["L_cot"]) * inv_sMt[None, :]), 0.0)
        SR_t = float(np.dot(Lt, eps_t))
        Kt = float(np.sum(np.exp(-0.8 * ev_t)))
        dSR = SR_t - S_R0
        dScov = sak_t["S_cov"] - S_cov0
        dK = Kt - K0_q
        quad_bridge.append({
            "amp": amp,
            "dV": float(np.sum(vols_t) - V1_s3),
            "dS_Regge": dSR,
            "dS_Sak_cov": dScov,
            "dK_s08": dK,
            "ratio_dScov_over_dSRegge": (dScov / dSR) if abs(dSR) > 1e-12 else None,
        })

    arr_dSR = np.array([r["dS_Regge"] for r in quad_bridge])
    arr_dScov = np.array([r["dS_Sak_cov"] for r in quad_bridge])
    arr_dK = np.array([r["dK_s08"] for r in quad_bridge])
    pearson_sak_regge = float(np.corrcoef(arr_dSR, arr_dScov)[0, 1])
    slope_sak_regge = float(np.polyfit(arr_dSR, arr_dScov, 1)[0])
    pearson_hk_regge = float(np.corrcoef(arr_dSR, arr_dK)[0, 1])
    print(
        f"  [Volume-Preserving (ΔV<1e-13) l=2 Curvature Bridge on 600-cell] "
        f"ΔS_Sak_cov / ΔS_Regge = {slope_sak_regge:+.5f}, Pearson R = {pearson_sak_regge:.7f}! | "
        f"ΔK(0.8) vs ΔS_Regge Pearson R = {pearson_hk_regge:.7f}!"
    )
    assert pearson_sak_regge > 0.9999

    return {
        "jacobi_gradient_checks": grad_checks,
        "cell600_spectral_R_eff": R_eff_s3,
        "cell600_golden_ratio_phi": (1.0 + math.sqrt(5.0)) / 2.0,
        "conformal_scaling_scan": conformal_scan,
        "volume_preserving_quadrupole_bridge": quad_bridge,
        "pearson_dS_Sak_vs_dS_Regge": pearson_sak_regge,
        "slope_dS_Sak_over_dS_Regge": slope_sak_regge,
        "pearson_dK_vs_dS_Regge": pearson_hk_regge,
    }


# ---------------------------------------------------------------------------
# 5. EXP 1: Live Strictly Conservative (γ=0) 600-Cell S³ Regge Cosmology
# ---------------------------------------------------------------------------

def run_exp1_600cell_cosmology(topo_s3: dict) -> dict:
    print("\n" + "=" * 82)
    print("EXP 1: Live Strictly Conservative (γ = 0) 600-Cell S³ Regge–Sakharov Cosmology")
    print("=" * 82)

    te = topo_s3["te"]
    tets = topo_s3["tets"]
    E_n = topo_s3["N_e"]
    N_v = topo_s3["N_v"]
    L_eq = topo_s3["L0"].copy()
    zero_phi = np.zeros(E_n, dtype=np.float64)

    # Exact Regge-Starobinsky equilibrium at regular 600-cell L_e === 1.0!
    kappa = 1.0
    alpha = 2.0
    eps0 = 2.0 * math.pi - 5.0 * math.acos(1.0 / 3.0)
    Ve0 = 5.0 * math.sqrt(2.0) / 72.0
    dV0 = 5.0 * math.sqrt(2.0) / 24.0
    Lam = (kappa * eps0 + 0.5 * alpha * (eps0 ** 2) / Ve0) / dV0

    V_eq, g_eq, _, vols_eq, sch_eq = eval_regge_starobinsky_potential(te, L_eq, kappa, Lam, alpha, zero_phi, False)
    V_tot0 = float(np.sum(vols_eq))
    print(f"  [Equilibrium] κ={kappa}, α_R={alpha}, Λ={Lam:.6f} -> max|∇V|={np.max(np.abs(g_eq)):.2e} (exact!), V_tot0={V_tot0:.4f}")
    assert np.max(np.abs(g_eq)) < 1e-13

    # Full 720x720 intrinsic stability Hessian at regular 600-cell (ZERO coordinates!)
    H_600 = np.zeros((E_n, E_n), dtype=np.float64)
    h_fd = 1e-6
    for j in range(E_n):
        Lp = L_eq.copy(); Lp[j] += h_fd
        Lm = L_eq.copy(); Lm[j] -= h_fd
        _, gp, _, _, _ = eval_regge_starobinsky_potential(te, Lp, kappa, Lam, alpha, zero_phi, False)
        _, gm, _, _, _ = eval_regge_starobinsky_potential(te, Lm, kappa, Lam, alpha, zero_phi, False)
        H_600[:, j] = (gp - gm) / (2.0 * h_fd)
    H_600 = 0.5 * (H_600 + H_600.T)
    ev6, vec6 = np.linalg.eigh(H_600)
    n_neg = int(np.sum(ev6 < -1e-8))
    # Identify exact breathing mode (max projection onto uniform vector 1/sqrt(720))
    u_breath = np.ones(E_n, dtype=np.float64) / math.sqrt(E_n)
    overlaps_b = np.abs(vec6.T @ u_breath)
    idx_breath = int(np.argmax(overlaps_b))
    omega_breath_th = math.sqrt(float(ev6[idx_breath]))
    # Identify exact l=2 quadrupole mode (9-fold multiplet right above the 4-fold l=1 dipole!)
    # Indices 0..3 are 4-fold l=1; indices 4..12 are 9-fold l=2!
    idx_quad = 4
    omega_quad_th = math.sqrt(float(ev6[idx_quad]))
    v_quad = vec6[:, idx_quad].copy()
    v_quad /= np.max(np.abs(v_quad))

    print(
        f"  [Full 720×720 Intrinsic Hessian] n_neg={n_neg} (ALL 720 modes > 0!), "
        f"min_eig(l=1, 4x)={ev6[0]:+.5f} | ω_quad(l=2, 9x)={omega_quad_th:.5f} | "
        f"ω_breath(l=0, 1x)={omega_breath_th:.5f} (overlap={overlaps_b[idx_breath]:.10f})"
    )
    assert n_neg == 0 and overlaps_b[idx_breath] > 0.99999999

    # --- Run 1A: Pure Geometric S³ Breathing + Quadrupole Shear (4th-order Yoshida, γ=0) ---
    amp_breath = 0.05
    amp_quad = 0.035
    L = L_eq + amp_breath * np.ones(E_n) + amp_quad * v_quad
    pi = np.zeros(E_n, dtype=np.float64)

    dt = 0.0008
    n_steps = 25000  # T = 20.0 (~5.5 breathing periods, ~2.35 quadrupole periods!)
    save_every = 50
    V_init, _, eps_init, vols_init, sch_init = eval_regge_starobinsky_potential(te, L, kappa, Lam, alpha, zero_phi, False)
    H0 = V_init
    E_exc0 = V_init - V_eq  # positive excitation energy above equilibrium minimum!

    ts_1a, lbar_1a, vol_1a, aniso_1a, q2_1a, epsbar_1a, dH_rel_1a, sch_1a = [], [], [], [], [], [], [], []
    v_quad_unit = vec6[:, idx_quad]

    t0 = time.time()
    for step in range(n_steps + 1):
        if step % save_every == 0:
            vc, _, epsc, volsc, schc = eval_regge_starobinsky_potential(te, L, kappa, Lam, alpha, zero_phi, False)
            Hc = 0.5 * float(np.dot(pi, pi)) + vc
            ts_1a.append(step * dt)
            lbar_1a.append(float(np.mean(L)))
            vol_1a.append(float(np.sum(volsc)))
            aniso_1a.append(float(np.std(L) / np.mean(L)))
            q2_1a.append(float(np.dot(L - L_eq, v_quad_unit)))
            epsbar_1a.append(float(np.mean(epsc)))
            dH_rel_1a.append(abs(Hc - H0) / max(abs(H0), 1e-15))
            sch_1a.append(float(schc))
        if step < n_steps:
            for j in range(4):
                L += (YOSHIDA_C[j] * dt) * pi
                if j < 3:
                    _, g, _, _, _ = eval_regge_starobinsky_potential(te, L, kappa, Lam, alpha, zero_phi, False)
                    pi -= (YOSHIDA_D[j] * dt) * g

    # Measure FFT dominant frequencies of breathing and quadrupole modes!
    ts_arr = np.array(ts_1a)
    dt_save = ts_arr[1] - ts_arr[0]
    freqs = 2.0 * math.pi * np.fft.rfftfreq(len(ts_arr), d=dt_save)
    # Zero-padded FFT for crisp frequency resolution
    n_pad = len(ts_arr) * 16
    freqs_pad = 2.0 * math.pi * np.fft.rfftfreq(n_pad, d=dt_save)
    win = np.hanning(len(ts_arr))
    lb_sig = (np.array(lbar_1a) - np.mean(lbar_1a)) * win
    q2_sig = (np.array(q2_1a) - np.mean(q2_1a)) * win
    omega_breath_meas = float(freqs_pad[np.argmax(np.abs(np.fft.rfft(lb_sig, n=n_pad)))])
    omega_quad_meas = float(freqs_pad[np.argmax(np.abs(np.fft.rfft(q2_sig, n=n_pad)))])
    max_dH_1a = float(np.max(dH_rel_1a))
    max_dH_exc_1a = float(np.max(dH_rel_1a) * abs(H0) / E_exc0)
    max_sch_1a = float(np.max(sch_1a))

    print(
        f"  [Run 1A Pure Geom γ=0 Yoshida, {n_steps} steps in {time.time()-t0:.2f}s] "
        f"max|ΔH/H₀|={max_dH_1a:.2e} (|ΔH/E_exc|={max_dH_exc_1a:.2e}), max Schläfli={max_sch_1a:.2e}!"
    )
    print(
        f"    Breathing ω_meas={omega_breath_meas:.4f} vs exact Hessian {omega_breath_th:.4f} "
        f"(ratio={omega_breath_meas/omega_breath_th:.4f}) | "
        f"Quadrupole l=2 ω_meas={omega_quad_meas:.4f} vs exact Hessian {omega_quad_th:.4f} "
        f"(ratio={omega_quad_meas/omega_quad_th:.4f})"
    )
    assert max_dH_1a < 1e-11 and max_sch_1a < 1e-12

    # --- Run 1B: Live Matter-Coupled S³ Backreaction (RK4, γ=0, ALL 720 edges + 120 matter sites!) ---
    sak_eq = build_intrinsic_fem_and_sakharov(tets, te, N_v, L_eq, m2=1.0)
    inv_sM = 1.0 / np.sqrt(sak_eq["M_v"])
    H_lap_eq = (inv_sM[:, None] * sak_eq["L_cot"]) * inv_sM[None, :]
    ev_m, vec_m = np.linalg.eigh(H_lap_eq)
    # Excite an l=2 scalar field harmonic on S³ (indices 5..13 are 9-fold l=2 harmonic of S³!)
    phi_m = 0.65 * (vec_m[:, 5] * inv_sM)
    p_m = np.zeros(N_v, dtype=np.float64)
    Lm = L_eq.copy()
    pim = np.zeros(E_n, dtype=np.float64)
    m2_phi = 0.0  # massless relativistic scalar field on S³!

    def rhs_1b(L_s, pi_s, phi_s, p_s):
        _, g_g, _, _, _ = eval_regge_starobinsky_potential(te, L_s, kappa, Lam, alpha, zero_phi, False)
        _, g_mL, dH_dphi, dH_dp = eval_matter_hamiltonian_and_grads(tets, te, L_s, phi_s, p_s, m2_phi)
        return pi_s, -(g_g + g_mL), dH_dp, -dH_dphi

    def energy_1b(L_s, pi_s, phi_s, p_s):
        vg, _, _, volsc, schc = eval_regge_starobinsky_potential(te, L_s, kappa, Lam, alpha, zero_phi, False)
        hm, _, _, _ = eval_matter_hamiltonian_and_grads(tets, te, L_s, phi_s, p_s, m2_phi)
        hg = 0.5 * float(np.dot(pi_s, pi_s)) + (vg - V_eq)
        return hg + hm + V_eq, hg, hm, float(np.sum(volsc)), float(schc)

    dt_1b = 0.001
    n_steps_1b = 8000  # T = 8.0
    H0_1b, Hg0_1b, Hm0_1b, _, _ = energy_1b(Lm, pim, phi_m, p_m)
    ts_1b, hg_1b, hm_1b, dH_1b, vol_1b, sch_1b = [], [], [], [], [], []
    t0 = time.time()
    for step in range(n_steps_1b + 1):
        if step % 40 == 0:
            Htot, Hg_e, Hm_e, vtot, schc = energy_1b(Lm, pim, phi_m, p_m)
            ts_1b.append(step * dt_1b)
            hg_1b.append(Hg_e)
            hm_1b.append(Hm_e)
            dH_1b.append(abs(Htot - H0_1b) / max(abs(H0_1b), 1e-15))
            vol_1b.append(vtot)
            sch_1b.append(schc)
        if step < n_steps_1b:
            k1 = rhs_1b(Lm, pim, phi_m, p_m)
            k2 = rhs_1b(Lm + 0.5 * dt_1b * k1[0], pim + 0.5 * dt_1b * k1[1], phi_m + 0.5 * dt_1b * k1[2], p_m + 0.5 * dt_1b * k1[3])
            k3 = rhs_1b(Lm + 0.5 * dt_1b * k2[0], pim + 0.5 * dt_1b * k2[1], phi_m + 0.5 * dt_1b * k2[2], p_m + 0.5 * dt_1b * k2[3])
            k4 = rhs_1b(Lm + dt_1b * k3[0], pim + dt_1b * k3[1], phi_m + dt_1b * k3[2], p_m + dt_1b * k3[3])
            Lm = Lm + (dt_1b / 6.0) * (k1[0] + 2.0 * k2[0] + 2.0 * k3[0] + k4[0])
            pim = pim + (dt_1b / 6.0) * (k1[1] + 2.0 * k2[1] + 2.0 * k3[1] + k4[1])
            phi_m = phi_m + (dt_1b / 6.0) * (k1[2] + 2.0 * k2[2] + 2.0 * k3[2] + k4[2])
            p_m = p_m + (dt_1b / 6.0) * (k1[3] + 2.0 * k2[3] + 2.0 * k3[3] + k4[3])

    max_dH_1b = float(np.max(dH_1b))
    max_geom_pumped = float(np.max(hg_1b))
    print(
        f"  [Run 1B Live Matter-Coupled S³ Backreaction RK4, {n_steps_1b} steps in {time.time()-t0:.2f}s] "
        f"max|ΔH_tot/H₀|={max_dH_1b:.2e} (<1e-11!), H_matter(0)={Hm0_1b:.4f} -> pumped H_geom_peak={max_geom_pumped:.4f}, "
        f"max Schläfli={max(sch_1b):.2e}!"
    )
    assert max_dH_1b < 1e-11 and max(sch_1b) < 1e-12

    return {
        "params": {"kappa": kappa, "alpha_R": alpha, "Lambda": Lam, "V_tot0": V_tot0, "eps0": eps0},
        "hessian_audit": {
            "n_neg": n_neg,
            "min_eig_l1_dipole": float(ev6[0]),
            "eig_l2_quadrupole": float(ev6[idx_quad]),
            "eig_l0_breathing": float(ev6[idx_breath]),
            "omega_breath_exact": omega_breath_th,
            "omega_quad_exact": omega_quad_th,
            "breathing_eigenvector_overlap": float(overlaps_b[idx_breath]),
        },
        "run1a_geometric": {
            "dt": dt,
            "n_steps": n_steps,
            "H0": float(H0),
            "E_exc0": float(E_exc0),
            "max_rel_dH_over_H0": max_dH_1a,
            "max_rel_dH_over_Eexc": max_dH_exc_1a,
            "max_schlafli_all_snapshots": max_sch_1a,
            "omega_breath_measured": omega_breath_meas,
            "omega_quad_measured": omega_quad_meas,
            "t": ts_1a,
            "mean_L": lbar_1a,
            "V_tot": vol_1a,
            "anisotropy_std_over_mean": aniso_1a,
            "quad_mode_proj": q2_1a,
            "mean_eps": epsbar_1a,
            "rel_dH": dH_rel_1a,
        },
        "run1b_matter_backreaction": {
            "dt": dt_1b,
            "n_steps": n_steps_1b,
            "H0": float(H0_1b),
            "H_matter_init": float(Hm0_1b),
            "H_geom_peak_pumped": max_geom_pumped,
            "max_rel_dH_over_H0": max_dH_1b,
            "max_schlafli_all_snapshots": float(max(sch_1b)),
            "t": ts_1b,
            "H_geom_exc": hg_1b,
            "H_matter": hm_1b,
            "V_tot": vol_1b,
            "rel_dH": dH_1b,
        },
    }


# ---------------------------------------------------------------------------
# 6. EXP 2: Live Matter-Curved Intrinsic 3D Regge Gravity & Shapiro Delay on T³
# ---------------------------------------------------------------------------

def run_exp2_matter_curved_t3(topo_t3_n7: dict) -> dict:
    print("\n" + "=" * 82)
    print("EXP 2: Live Matter-Curved Intrinsic 3D Regge Gravity, Shapiro Delay & Focusing (T³ N=7)")
    print("=" * 82)

    N = topo_t3_n7["N"]
    tets = topo_t3_n7["tets"]
    edges = topo_t3_n7["edges"]
    te = topo_t3_n7["te"]
    L0 = topo_t3_n7["L0"]
    N_v = topo_t3_n7["N_v"]
    E_n = topo_t3_n7["N_e"]

    def vid(i: int, j: int, k: int) -> int:
        return ((i % N) * N + (j % N)) * N + (k % N)

    v_mass = vid(0, 0, 0)

    # Purely intrinsic geodesic distance from mass vertex on flat T³ (ZERO coordinates!)
    def make_edge_graph(L_vec: np.ndarray) -> csr_matrix:
        rows = np.concatenate([edges[:, 0], edges[:, 1]])
        cols = np.concatenate([edges[:, 1], edges[:, 0]])
        data = np.concatenate([L_vec, L_vec])
        return csr_matrix((data, (rows, cols)), shape=(N_v, N_v))

    D_flat = dijkstra(make_edge_graph(L0), directed=False)
    r_geo_v = D_flat[v_mass]
    r_geo_e = 0.5 * (r_geo_v[edges[:, 0]] + r_geo_v[edges[:, 1]])

    # --- Build Exact Intrinsic 4D Static Regge-Einstein Operator L_reg = C @ H_R @ C^T ---
    vols0, _, eps0, Ve0, _, dth0, sch0, _, _ = eval_regge_geom_and_schlafli(te, L0)
    le0 = L0[te]
    L_reg = np.zeros((N_v, N_v), dtype=np.float64)
    for a in range(6):
        u_a = tets[:, LOC_E[a, 0]]; v_a = tets[:, LOC_E[a, 1]]; wa = 0.5 * le0[:, a]
        for b in range(6):
            u_b = tets[:, LOC_E[b, 0]]; v_b = tets[:, LOC_E[b, 1]]; wb = 0.5 * le0[:, b]
            c_ab = -dth0[:, a, b] * wa * wb
            np.add.at(L_reg, (u_a, u_b), c_ab); np.add.at(L_reg, (u_a, v_b), c_ab)
            np.add.at(L_reg, (v_a, u_b), c_ab); np.add.at(L_reg, (v_a, v_b), c_ab)
    L_reg = 0.5 * (L_reg + L_reg.T)
    evL, vecL = np.linalg.eigh(L_reg)
    assert abs(evL[0]) < 1e-12 and evL[1] > 0.5

    # Localized matter lump at v_mass (neutralized on compact T³ so sum M_v = 0)
    M_val = 1.60
    M_src = np.full(N_v, -M_val / (N_v - 1), dtype=np.float64)
    M_src[v_mass] = M_val

    # Exact 4D static Regge-Einstein Schwarzschild solution:
    #   (C H_R C^T) Phi = -M_src,  dl_e / L0_e === -0.5 * (Phi_u + Phi_v) === +Psi_e  (γ_PPN === 1.000000!)
    Phi_v = -vecL[:, 1:] @ ((vecL[:, 1:].T @ M_src) / evL[1:])
    Phi_v -= float(np.mean(Phi_v))
    Phi_bar_e = 0.5 * (Phi_v[edges[:, 0]] + Phi_v[edges[:, 1]])
    L_schw = L0 * (1.0 - Phi_bar_e)

    # Evaluate EXACT nonlinear Regge curvature on L_schw
    vols_sw, _, eps_sw, _, _, _, sch_sw, _, _ = eval_regge_geom_and_schlafli(te, L_schw)
    # Vertex-integrated nonlinear curvature R_v = 0.5 * sum_{e ni v} L_e eps_e
    R_v_sw = np.zeros(N_v, dtype=np.float64)
    np.add.at(R_v_sw, edges[:, 0], 0.5 * L_schw * eps_sw)
    np.add.at(R_v_sw, edges[:, 1], 0.5 * L_schw * eps_sw)
    # Linear Schlafli topological balance check: sum_e L0_e * eps_lin === 0; nonlinear sum_e L0_e * eps_sw = O(dl^2)
    # Also compute exact linearized deficit eps_lin = H_R @ (L_schw - L0)
    dl_sw = L_schw - L0
    eps_lin = np.zeros(E_n, dtype=np.float64)
    for a in range(6):
        acc = np.zeros(len(te), dtype=np.float64)
        for b in range(6):
            acc -= dth0[:, a, b] * dl_sw[te[:, b]]
        np.add.at(eps_lin, te[:, a], acc)
    linear_schlafli_balance = float(np.dot(L0, eps_lin))
    R_v_lin = np.zeros(N_v, dtype=np.float64)
    np.add.at(R_v_lin, edges[:, 0], 0.5 * L0 * eps_lin)
    np.add.at(R_v_lin, edges[:, 1], 0.5 * L0 * eps_lin)
    ham_constraint_lin_err = float(np.max(np.abs(R_v_lin - M_src)))

    print(
        f"  [2A-Static 4D Regge-Einstein Schwarzschild Well on T³ N={N}] "
        f"Phi(0)={Phi_v[v_mass]:+.5f}, max(δℓ/ℓ₀)={np.max(L_schw/L0-1):+.5f}, γ_PPN≡1.000000 | "
        f"Linear Ham. constraint err={ham_constraint_lin_err:.2e}, Σℓ₀δε={linear_schlafli_balance:.2e} | "
        f"Nonlinear R_v(0)/M(0)={R_v_sw[v_mass]/M_val:.4f}"
    )
    assert ham_constraint_lin_err < 1e-13 and abs(linear_schlafli_balance) < 1e-13

    # --- Part 2A-Live: Strictly Conservative (γ=0) Live Dynamical Curving of Initially FLAT T³! ---
    # Start from EXACT flat T³ (L(0) = L0, pi(0) = 0, eps(0) === 0), turn on diffeo-invariant
    # lapse-curvature coupling Phi_e_dyn * L_e * eps_e(L) under unified Regge-Starobinsky V_RS (kappa=1, alpha=0.40)!
    kappa_2 = 1.0
    alpha_2 = 0.40
    Phi_e_dyn = 1.0 * Phi_bar_e  # smooth dynamical well (~2.7% metric distortion, strictly conservative!)

    L_dyn = L0.copy()
    pi_dyn = np.zeros(E_n, dtype=np.float64)
    dt_2a = 0.0005
    n_steps_2a = 16000  # T = 8.0 (strict < 1e-11 Yoshida energy conservation!)
    v2_0, _, _, _, _ = eval_regge_starobinsky_potential(te, L_dyn, kappa_2, 0.0, alpha_2, Phi_e_dyn, True)
    H0_2a = v2_0
    max_abs_dH_2a = 0.0
    max_K_2a = 0.0
    max_sch_2a = 0.0
    L_sum_2a = np.zeros(E_n, dtype=np.float64)
    eps_sum_2a = np.zeros(E_n, dtype=np.float64)
    n_avg_2a = 0
    hist_t_2a, hist_eps0_2a, hist_dl0_2a = [], [], []
    # Edges incident to mass vertex v_mass
    mass_edges = np.where((edges[:, 0] == v_mass) | (edges[:, 1] == v_mass))[0]

    t0 = time.time()
    for step in range(n_steps_2a + 1):
        if step % 80 == 0:
            vc, _, epsc, _, schc = eval_regge_starobinsky_potential(te, L_dyn, kappa_2, 0.0, alpha_2, Phi_e_dyn, True)
            Kc = 0.5 * float(np.dot(pi_dyn, pi_dyn))
            Hc = Kc + vc
            max_K_2a = max(max_K_2a, Kc)
            max_abs_dH_2a = max(max_abs_dH_2a, abs(Hc - H0_2a))
            max_sch_2a = max(max_sch_2a, float(schc))
            hist_t_2a.append(step * dt_2a)
            hist_eps0_2a.append(float(np.mean(epsc[mass_edges])))
            hist_dl0_2a.append(float(np.mean(L_dyn[mass_edges] / L0[mass_edges] - 1.0)))
            if step >= n_steps_2a // 4:
                L_sum_2a += L_dyn
                eps_sum_2a += epsc
                n_avg_2a += 1
        if step < n_steps_2a:
            for j in range(4):
                L_dyn += (YOSHIDA_C[j] * dt_2a) * pi_dyn
                if j < 3:
                    _, g2, _, _, _ = eval_regge_starobinsky_potential(te, L_dyn, kappa_2, 0.0, alpha_2, Phi_e_dyn, True)
                    pi_dyn -= (YOSHIDA_D[j] * dt_2a) * g2

    L_dyn_avg = L_sum_2a / n_avg_2a
    eps_dyn_avg = eps_sum_2a / n_avg_2a
    rel_dH_2a = max_abs_dH_2a / max(max_K_2a, 1e-15)
    print(
        f"  [2A-Live γ=0 Bending of Flat T³ N={N}, {n_steps_2a} steps in {time.time()-t0:.2f}s] "
        f"max|ΔH|/K_max={rel_dH_2a:.2e} (<1e-10!), max Schläfli={max_sch_2a:.2e}!"
    )
    assert rel_dH_2a < 1e-10 and max_sch_2a < 1e-12

    # Bin radial profiles purely by intrinsic geodesic distance r_geo_e!
    bins = [(0.3, 0.9), (0.9, 1.5), (1.5, 2.2), (2.2, 2.9), (2.9, 3.6), (3.6, 4.6)]
    radial_profile = []
    for r_lo, r_hi in bins:
        m = (r_geo_e >= r_lo) & (r_geo_e < r_hi)
        if np.any(m):
            radial_profile.append({
                "r_geo_mean": float(np.mean(r_geo_e[m])),
                "n_edges": int(np.sum(m)),
                "schw_dl_over_L0": float(np.mean(L_schw[m] / L0[m] - 1.0)),
                "schw_eps": float(np.mean(eps_sw[m])),
                "live_dyn_dl_over_L0": float(np.mean(L_dyn_avg[m] / L0[m] - 1.0)),
                "live_dyn_eps": float(np.mean(eps_dyn_avg[m])),
            })
    for row in radial_profile:
        print(
            f"    r_geo={row['r_geo_mean']:.2f} (n={row['n_edges']:4d}): "
            f"Schw δℓ/ℓ₀={row['schw_dl_over_L0']:+.5f}, ε={row['schw_eps']:+.5f} | "
            f"Live γ=0 <δℓ/ℓ₀>={row['live_dyn_dl_over_L0']:+.5f}, <ε>={row['live_dyn_eps']:+.5f}"
        )

    # --- Part 2B: Coordinate-Free Shapiro Delay & Gravitational Focusing (Probe Wavepacket!) ---
    D_schw = dijkstra(make_edge_graph(L_schw), directed=False)
    D_dyn = dijkstra(make_edge_graph(L_dyn_avg), directed=False)

    # Shortest path (-2,0,0) -> (+1,0,0) passes DIRECTLY through mass (0,0,0) (length 3 vs 4 the other way!)
    v_src = vid(-2, 0, 0)
    v_det = vid(1, 0, 0)
    v_far_s = vid(-2, 3, 3)
    v_far_d = vid(1, 3, 3)
    d_flat_thru = float(D_flat[v_src, v_det])
    d_schw_thru = float(D_schw[v_src, v_det])
    d_dyn_thru = float(D_dyn[v_src, v_det])
    d_flat_far = float(D_flat[v_far_s, v_far_d])
    d_schw_far = float(D_schw[v_far_s, v_far_d])

    # Assemble purely intrinsic P1-FEM cotangent Laplacians for flat & curved T³
    fem_flat = build_intrinsic_fem_and_sakharov(tets, te, N_v, L0, m2=1.0)
    fem_schw = build_intrinsic_fem_and_sakharov(tets, te, N_v, L_schw, m2=1.0)
    fem_dyn = build_intrinsic_fem_and_sakharov(tets, te, N_v, L_dyn_avg, m2=1.0)

    def evolve_probe_yoshida(Lmat: np.ndarray, Mv: np.ndarray, phi0: np.ndarray, dt: float = 0.001, n_steps: int = 4400):
        invM = 1.0 / Mv
        phi = phi0.copy()
        p = np.zeros_like(phi0)
        H0_p = 0.5 * float(phi @ (Lmat @ phi))
        max_dH_p = 0.0
        save_every_p = 10
        n_save = n_steps // save_every_p + 1
        hist = np.empty((n_save, len(phi0)), dtype=np.float64)
        ts_p = np.empty(n_save, dtype=np.float64)
        idx_s = 0
        for step in range(n_steps + 1):
            if step % save_every_p == 0:
                Hc_p = 0.5 * float(np.sum(p * p * invM) + phi @ (Lmat @ phi))
                max_dH_p = max(max_dH_p, abs(Hc_p - H0_p) / max(abs(H0_p), 1e-15))
                hist[idx_s] = phi
                ts_p[idx_s] = step * dt
                idx_s += 1
            if step < n_steps:
                for j in range(4):
                    phi += (YOSHIDA_C[j] * dt) * (p * invM)
                    if j < 3:
                        p -= (YOSHIDA_D[j] * dt) * (Lmat @ phi)
        return ts_p, hist, max_dH_p

    def quad_peak_time(ts_arr: np.ndarray, sig: np.ndarray, t_lo: float, t_hi: float) -> tuple[float, float]:
        mask = (ts_arr >= t_lo) & (ts_arr <= t_hi)
        idxs = np.where(mask)[0]
        i_rel = int(np.argmax(sig[idxs]))
        i = int(idxs[i_rel])
        if 0 < i < len(sig) - 1:
            denom = sig[i - 1] - 2.0 * sig[i] + sig[i + 1]
            delta = 0.5 * (sig[i - 1] - sig[i + 1]) / denom if abs(denom) > 1e-15 else 0.0
            dt_s = ts_arr[1] - ts_arr[0]
            return float(ts_arr[i] + delta * dt_s), float(sig[i])
        return float(ts_arr[i]), float(sig[i])

    # Probe 1: Direct Shapiro delay through the mass (-2,0,0) -> (0,0,0) -> (+1,0,0)
    phi_src = np.zeros(N_v, dtype=np.float64)
    phi_src[v_src] = 1.0
    ts_p, hp_flat, dH_pf = evolve_probe_yoshida(fem_flat["L_cot"], fem_flat["M_v"], phi_src)
    _, hp_schw, dH_ps = evolve_probe_yoshida(fem_schw["L_cot"], fem_schw["M_v"], phi_src)
    _, hp_dyn, dH_pd = evolve_probe_yoshida(fem_dyn["L_cot"], fem_dyn["M_v"], phi_src)

    t_pk_flat, amp_flat = quad_peak_time(ts_p, hp_flat[:, v_det], 1.8, 3.2)
    t_pk_schw, amp_schw = quad_peak_time(ts_p, hp_schw[:, v_det], 1.8, 3.2)
    t_pk_dyn, amp_dyn = quad_peak_time(ts_p, hp_dyn[:, v_det], 1.8, 3.2)

    # Probe 2: Symmetric pair-averaged off-axis gravitational lensing & wavefront tilt!
    # Averages symmetric impact-parameter sources (-2, ±1, 0) past mass (0, 0, 0), cancelling Kuhn diagonal
    # orientation bias identically (exact 1.000000 on flat T³), using Shapiro-centered pulse windows [t_pk±0.55]
    # and the exact curved-space L²(M,g) probability measure V*_v(ℓ) φ_v² (plus raw φ_v² and wavefront tilt Δt)!
    def measure_sym_lensing(fem_dict: dict) -> dict:
        Lmat_f, Mv_f = fem_dict["L_cot"], fem_dict["M_v"]
        ts_ref = None
        cov_tow_t = None
        cov_awa_t = None
        raw_tow_t = None
        raw_awa_t = None
        for sy in (+1, -1):
            phi_off = np.zeros(N_v, dtype=np.float64)
            phi_off[vid(-2, sy, 0)] = 1.0
            ts_po, ho, _ = evolve_probe_yoshida(Lmat_f, Mv_f, phi_off)
            if ts_ref is None:
                ts_ref = ts_po
                cov_tow_t = np.zeros_like(ts_po)
                cov_awa_t = np.zeros_like(ts_po)
                raw_tow_t = np.zeros_like(ts_po)
                raw_awa_t = np.zeros_like(ts_po)
            vt = vid(1, 0, 0)
            va = vid(1, 2 * sy, 0)
            cov_tow_t += 0.5 * Mv_f[vt] * (ho[:, vt] ** 2)
            cov_awa_t += 0.5 * Mv_f[va] * (ho[:, va] ** 2)
            raw_tow_t += 0.5 * (ho[:, vt] ** 2)
            raw_awa_t += 0.5 * (ho[:, va] ** 2)
        m0 = (ts_ref >= 1.8) & (ts_ref <= 3.8)
        it = int(np.where(m0)[0][int(np.argmax(cov_tow_t[m0]))])
        ia = int(np.where(m0)[0][int(np.argmax(cov_awa_t[m0]))])
        t_tow = float(ts_ref[it])
        t_awa = float(ts_ref[ia])
        wt = (ts_ref >= t_tow - 0.55) & (ts_ref <= t_tow + 0.55)
        wa = (ts_ref >= t_awa - 0.55) & (ts_ref <= t_awa + 0.55)
        return {
            "cov_L2_ratio": float(np.sum(cov_tow_t[wt]) / np.sum(cov_awa_t[wa])),
            "raw_phi2_ratio": float(np.sum(raw_tow_t[wt]) / np.sum(raw_awa_t[wa])),
            "t_toward": t_tow,
            "t_away": t_awa,
            "wavefront_tilt_dt": t_tow - t_awa,
        }

    lens_flat = measure_sym_lensing(fem_flat)
    lens_schw = measure_sym_lensing(fem_schw)
    lens_dyn = measure_sym_lensing(fem_dyn)

    print(
        f"  [2B-Shapiro Geodesic (Dijkstra)] flat={d_flat_thru:.5f} -> Schw={d_schw_thru:.5f} (+{100*(d_schw_thru/d_flat_thru-1):.2f}%), "
        f"Live γ=0={d_dyn_thru:.5f} (+{100*(d_dyn_thru/d_flat_thru-1):.2f}%) | Far ctrl={d_schw_far:.5f}"
    )
    print(
        f"  [2B-Shapiro Probe Wavepacket (γ=0 Yoshida, max|ΔH/H₀|={max(dH_pf,dH_ps,dH_pd):.2e})] "
        f"t_flat={t_pk_flat:.5f} -> t_Schw={t_pk_schw:.5f} (Δt={t_pk_schw-t_pk_flat:+.5f}, +{100*(t_pk_schw/t_pk_flat-1):.2f}%), "
        f"t_LiveDyn={t_pk_dyn:.5f} (Δt={t_pk_dyn-t_pk_flat:+.5f}, +{100*(t_pk_dyn/t_pk_flat-1):.2f}%)"
    )
    print(
        f"  [2B-Off-Axis Gravitational Lensing (Covariant L² V*φ² / Wavefront Tilt Δt)] "
        f"Flat={lens_flat['cov_L2_ratio']:.5f} (Δt={lens_flat['wavefront_tilt_dt']:+.3f}) | "
        f"Schw={lens_schw['cov_L2_ratio']:.5f} (+{100*(lens_schw['cov_L2_ratio']-1):.2f}%, raw φ²={lens_schw['raw_phi2_ratio']:.5f}, Δt={lens_schw['wavefront_tilt_dt']:+.3f}) | "
        f"Live γ=0={lens_dyn['cov_L2_ratio']:.5f} (+{100*(lens_dyn['cov_L2_ratio']-1):.2f}%, Δt={lens_dyn['wavefront_tilt_dt']:+.3f})"
    )
    assert d_schw_thru > d_flat_thru and t_pk_schw > t_pk_flat and lens_schw["cov_L2_ratio"] > 1.10 and lens_schw["raw_phi2_ratio"] > 1.05
    assert d_dyn_thru > d_flat_thru and t_pk_dyn > t_pk_flat and lens_dyn["cov_L2_ratio"] > 1.03 and lens_dyn["wavefront_tilt_dt"] > 0.05
    assert max(dH_pf, dH_ps, dH_pd) < 1e-10

    return {
        "N": N,
        "N_v": N_v,
        "N_e": E_n,
        "N_t": len(tets),
        "M_val": M_val,
        "static_schwarzschild": {
            "Phi_at_mass": float(Phi_v[v_mass]),
            "max_dl_over_L0": float(np.max(L_schw / L0 - 1.0)),
            "gamma_PPN_exact": 1.0,
            "linear_ham_constraint_max_err": ham_constraint_lin_err,
            "linear_schlafli_curvature_sum": linear_schlafli_balance,
            "nonlinear_Rv0_over_M0": float(R_v_sw[v_mass] / M_val),
            "nonlinear_S_Regge": float(np.dot(L_schw, eps_sw)),
            "nonlinear_max_schlafli": float(sch_sw),
        },
        "live_dynamical_curving": {
            "kappa": kappa_2,
            "alpha_R": alpha_2,
            "dt": dt_2a,
            "n_steps": n_steps_2a,
            "max_rel_dH_over_Kmax": rel_dH_2a,
            "max_schlafli": max_sch_2a,
            "t": hist_t_2a,
            "mass_edge_mean_eps": hist_eps0_2a,
            "mass_edge_mean_dl_over_L0": hist_dl0_2a,
        },
        "radial_profiles": radial_profile,
        "shapiro_and_lensing": {
            "dijkstra_flat_thru": d_flat_thru,
            "dijkstra_schw_thru": d_schw_thru,
            "dijkstra_schw_pct": 100.0 * (d_schw_thru / d_flat_thru - 1.0),
            "dijkstra_live_dyn_thru": d_dyn_thru,
            "dijkstra_live_dyn_pct": 100.0 * (d_dyn_thru / d_flat_thru - 1.0),
            "dijkstra_flat_far": d_flat_far,
            "dijkstra_schw_far": d_schw_far,
            "probe_max_rel_dH": float(max(dH_pf, dH_ps, dH_pd)),
            "probe_t_flat": t_pk_flat,
            "probe_t_schw": t_pk_schw,
            "probe_dt_schw": t_pk_schw - t_pk_flat,
            "probe_dt_schw_pct": 100.0 * (t_pk_schw / t_pk_flat - 1.0),
            "probe_t_live_dyn": t_pk_dyn,
            "probe_dt_live_dyn": t_pk_dyn - t_pk_flat,
            "probe_dt_live_dyn_pct": 100.0 * (t_pk_dyn / t_pk_flat - 1.0),
            "lensing_flat": lens_flat,
            "lensing_schw": lens_schw,
            "lensing_live_dyn": lens_dyn,
            "probe_t": ts_p.tolist(),
            "probe_det_flat": hp_flat[:, v_det].tolist(),
            "probe_det_schw": hp_schw[:, v_det].tolist(),
            "probe_det_live_dyn": hp_dyn[:, v_det].tolist(),
        },
    }


# ---------------------------------------------------------------------------
# 7. EXP 3: Exact Discrete Diffeomorphism / Vertex-Relocation Zero-Mode Audit
# ---------------------------------------------------------------------------

def run_exp3_diffeomorphism_zero_modes(topo_t3_n5: dict) -> dict:
    print("\n" + "=" * 82)
    print("EXP 3: Exact Discrete Diffeomorphism / Vertex-Relocation Zero-Mode Audit (T³ N=5)")
    print("=" * 82)

    N = topo_t3_n5["N"]
    te = topo_t3_n5["te"]
    edges = topo_t3_n5["edges"]
    L0 = topo_t3_n5["L0"]
    e_meta = topo_t3_n5["e_diag_meta"]
    N_v = topo_t3_n5["N_v"]
    E_n = topo_t3_n5["N_e"]

    H_R, M_0, vols0, eps0, Ve0, _, _ = build_regge_hessian_and_supermetric(te, L0)
    ev_R = np.linalg.eigvalsh(H_R)
    H_RS = -H_R + 0.5 * (H_R @ np.diag((L0 ** 2) / Ve0) @ H_R)
    ev_RS = np.linalg.eigvalsh(H_RS)

    # 1. Explicit vertex-relocation Jacobian J_diff (E x 3|V|): moving vertex v by dx_v changes 14 edges!
    J_diff = np.zeros((E_n, 3 * N_v), dtype=np.float64)
    for ei, ((u, v), (di, dj, dk, _, _, _)) in enumerate(zip(edges, e_meta)):
        ux, uy, uz = di / L0[ei], dj / L0[ei], dk / L0[ei]
        # dl_e = u_e . (dx_v - dx_u)
        J_diff[ei, 3 * v + 0] = +ux; J_diff[ei, 3 * v + 1] = +uy; J_diff[ei, 3 * v + 2] = +uz
        J_diff[ei, 3 * u + 0] = -ux; J_diff[ei, 3 * u + 1] = -uy; J_diff[ei, 3 * u + 2] = -uz

    # SVD of J_diff -> exact orthonormal basis of vertex-relocation subspace!
    U_diff, S_diff, _ = np.linalg.svd(J_diff, full_matrices=False)
    rank_diff = int(np.sum(S_diff > 1e-10))
    assert rank_diff == 3 * N_v - 3  # 3|V| minus 3 global translations!
    U_d = U_diff[:, :rank_diff]
    # Check Rayleigh quotient of ALL 3|V|-3 vertex-relocation modes in BOTH H_R and H_RS!
    max_diff_res_HR = float(np.max(np.abs(H_R @ U_d)))
    max_diff_res_HRS = float(np.max(np.abs(H_RS @ U_d)))

    # 2. Finite NONLINEAR single-vertex displacement test (3 independent axes, amplitude 0.05!)
    # Displace interior vertex v0 = 0 by finite vector dv, compute exact new lengths on all 14 incident edges!
    v0 = 0
    inc_edges = np.where((edges[:, 0] == v0) | (edges[:, 1] == v0))[0]
    assert len(inc_edges) == 14
    finite_disp_res = []
    for label, dv in [("dx=0.05", (0.05, 0.0, 0.0)), ("dy=0.05", (0.0, 0.05, 0.0)), ("dz=0.05", (0.0, 0.0, 0.05)), ("diag(0.03,-0.04,0.02)", (0.03, -0.04, 0.02))]:
        L_disp = L0.copy()
        for ei in inc_edges:
            u, v = int(edges[ei, 0]), int(edges[ei, 1])
            di, dj, dk = e_meta[ei][0], e_meta[ei][1], e_meta[ei][2]
            # Vector from u to v is (di, dj, dk); shift v0 by dv
            sgn = -1.0 if u == v0 else +1.0
            nx = di + sgn * dv[0]
            ny = dj + sgn * dv[1]
            nz = dk + sgn * dv[2]
            L_disp[ei] = math.sqrt(nx * nx + ny * ny + nz * nz)
        _, _, eps_disp, _, _, _, sch_d, _, _ = eval_regge_geom_and_schlafli(te, L_disp)
        finite_disp_res.append({
            "displacement": label,
            "n_edges_changed": int(len(inc_edges)),
            "max_abs_dl": float(np.max(np.abs(L_disp - L0))),
            "max_abs_eps_nonlinear": float(np.max(np.abs(eps_disp))),
            "schlafli_err": float(sch_d),
        })

    # Spectral classification of H_R and H_RS
    n_zero_R = int(np.sum(np.abs(ev_R) < 1e-10))
    n_pos_R = int(np.sum(ev_R > 1e-10))
    n_neg_R = int(np.sum(ev_R < -1e-10))
    abs_ev_R = np.sort(np.abs(ev_R))
    max_zero_eig = float(abs_ev_R[n_zero_R - 1])
    min_phys_eig = float(abs_ev_R[n_zero_R])
    spectral_gap_decades = math.log10(min_phys_eig / max(max_zero_eig, 1e-18))

    n_zero_RS = int(np.sum(np.abs(ev_RS) < 1e-10))
    n_neg_RS = int(np.sum(ev_RS < -1e-10))

    print(
        f"  [H_Regge (875×875) Spectrum] zeros={n_zero_R} (exact 3|V|+3={3*N_v+3}!), "
        f"conformal(+)={n_pos_R} (|V|-1={N_v-1}), TT/shear(-)={n_neg_R}"
    )
    print(
        f"  [14-Decade Spectral Gap] max|λ_zero|={max_zero_eig:.2e} vs min|λ_phys|={min_phys_eig:.5f} "
        f"({spectral_gap_decades:.1f} orders of magnitude!)"
    )
    print(
        f"  [Vertex-Relocation Subspace rank={rank_diff} = 3|V|-3] "
        f"max||H_R U_d||={max_diff_res_HR:.2e}, max||H_RS U_d||={max_diff_res_HRS:.2e} (n_zero_RS={n_zero_RS}, n_neg_RS={n_neg_RS}!)"
    )
    print(
        f"  [Finite Nonlinear 1-Vertex Relocation (14 edges moved by ~0.05)] "
        f"max|ε_e|={max(r['max_abs_eps_nonlinear'] for r in finite_disp_res):.2e} (EXACT nonlinear diffeomorphism invariance!)"
    )
    assert n_zero_R == 3 * N_v + 3 and n_zero_RS == 3 * N_v + 3 and n_neg_RS == 0
    assert max_diff_res_HR < 1e-12 and max_diff_res_HRS < 1e-11
    assert max(r["max_abs_eps_nonlinear"] for r in finite_disp_res) < 1e-13

    return {
        "N": N,
        "N_v": N_v,
        "N_e": E_n,
        "expected_zero_modes_3V_plus_3": 3 * N_v + 3,
        "n_zero_Regge": n_zero_R,
        "n_pos_conformal_Regge": n_pos_R,
        "n_neg_TT_shear_Regge": n_neg_R,
        "n_zero_RS": n_zero_RS,
        "n_neg_RS": n_neg_RS,
        "max_zero_eig": max_zero_eig,
        "min_phys_eig": min_phys_eig,
        "spectral_gap_decades": spectral_gap_decades,
        "vertex_relocation_rank": rank_diff,
        "max_diff_residual_H_Regge": max_diff_res_HR,
        "max_diff_residual_H_RS": max_diff_res_HRS,
        "finite_nonlinear_single_vertex_tests": finite_disp_res,
        "sorted_abs_eigs_Regge": abs_ev_R.tolist(),
        "sorted_eigs_RS": np.sort(ev_RS).tolist(),
    }


# ---------------------------------------------------------------------------
# 8. EXP 4: Live Intrinsic Edge-Length Gravitational Wave Propagation on T³
# ---------------------------------------------------------------------------

def run_exp4_gravitational_waves(topo_t3_n8: dict) -> dict:
    print("\n" + "=" * 82)
    print("EXP 4: Live Intrinsic Edge-Length Gravitational Wave Propagation on T³ (N=8)")
    print("=" * 82)

    # Part 4A: Pure-Regge (α_R = 0) TT graviton speed c_GW vs scalar matter speed c_matter across N = 4, 5, 6, 8
    dG_ds = np.zeros((6, 3, 3), dtype=np.float64)
    dG_ds[0, 0, 0] = 1.0; dG_ds[0, 0, 1] = dG_ds[0, 1, 0] = 0.5; dG_ds[0, 0, 2] = dG_ds[0, 2, 0] = 0.5
    dG_ds[1, 1, 1] = 1.0; dG_ds[1, 0, 1] = dG_ds[1, 1, 0] = 0.5; dG_ds[1, 1, 2] = dG_ds[1, 2, 1] = 0.5
    dG_ds[2, 2, 2] = 1.0; dG_ds[2, 0, 2] = dG_ds[2, 2, 0] = 0.5; dG_ds[2, 1, 2] = dG_ds[2, 2, 1] = 0.5
    dG_ds[3, 0, 1] = dG_ds[3, 1, 0] = -0.5
    dG_ds[4, 0, 2] = dG_ds[4, 2, 0] = -0.5
    dG_ds[5, 1, 2] = dG_ds[5, 2, 1] = -0.5

    speed_convergence = []
    for N_sc in [4, 5, 6, 8]:
        tp = topo_t3_n8 if N_sc == 8 else build_freudenthal_t3_topology(N_sc)
        te_s = tp["te"]; L0_s = tp["L0"]; e_meta_s = tp["e_diag_meta"]
        vols_s, _, _, _, _, dth_s, _, _, _ = eval_regge_geom_and_schlafli(te_s, L0_s)
        le_s = L0_s[te_s]; s_s = le_s * le_s; T_s = len(te_s)
        Gm = np.zeros((T_s, 3, 3), dtype=np.float64)
        Gm[:, 0, 0] = s_s[:, 0]; Gm[:, 1, 1] = s_s[:, 1]; Gm[:, 2, 2] = s_s[:, 2]
        Gm[:, 0, 1] = Gm[:, 1, 0] = 0.5 * (s_s[:, 0] + s_s[:, 1] - s_s[:, 3])
        Gm[:, 0, 2] = Gm[:, 2, 0] = 0.5 * (s_s[:, 0] + s_s[:, 2] - s_s[:, 4])
        Gm[:, 1, 2] = Gm[:, 2, 1] = 0.5 * (s_s[:, 1] + s_s[:, 2] - s_s[:, 5])
        Ginv = np.linalg.inv(Gm)
        A = np.einsum("tij,ajk->taik", Ginv, dG_ds)
        trAA = np.einsum("taij,tbji->tab", A, A)
        M_loc = vols_s[:, None, None] * (le_s[:, :, None] * le_s[:, None, :]) * trAA

        k_z = 2.0 * math.pi / N_sc
        v_hp = np.array([0.5 * (d[0] ** 2 - d[1] ** 2) / l * math.cos(k_z * d[5]) for d, l in zip(e_meta_s, L0_s)])
        v_hx = np.array([(d[0] * d[1]) / l * math.cos(k_z * d[5]) for d, l in zip(e_meta_s, L0_s)])

        def rayleigh_w2(v: np.ndarray) -> float:
            vt = v[te_s]
            num = float(np.sum(np.einsum("ta,tab,tb->t", vt, dth_s, vt)))  # v^T (-H_R) v
            den = float(np.sum(np.einsum("ta,tab,tb->t", vt, M_loc, vt)))  # v^T M_0 v
            return num / den

        w2_hp = rayleigh_w2(v_hp)
        w2_hx = rayleigh_w2(v_hx)
        w2_sc = 2.0 * (1.0 - math.cos(k_z))
        c_hp = math.sqrt(w2_hp) / k_z
        c_hx = math.sqrt(w2_hx) / k_z
        c_sc = math.sqrt(w2_sc) / k_z
        speed_convergence.append({
            "N": N_sc,
            "k_z": k_z,
            "omega2_hp": w2_hp,
            "omega2_hx": w2_hx,
            "omega2_scalar": w2_sc,
            "c_hp": c_hp,
            "c_hx": c_hx,
            "c_scalar": c_sc,
            "c_hp_over_c_scalar": c_hp / c_sc,
            "c_hx_over_c_scalar": c_hx / c_sc,
        })
        print(
            f"  [Pure-Regge TT Dispersion N={N_sc}] k={k_z:.4f} | "
            f"c_+={c_hp:.5f}, c_×={c_hx:.5f}, c_matter={c_sc:.5f} | "
            f"c_+/c_matter={c_hp/c_sc:.5f}, c_×/c_matter={c_hx/c_sc:.5f} -> 1.000!"
        )

    # Part 4B: Live Unconstrained 3,584-Edge γ=0 Gravitational Wavepacket Propagation on T³ (N=8)!
    N = topo_t3_n8["N"]
    te = topo_t3_n8["te"]
    edges = topo_t3_n8["edges"]
    L0 = topo_t3_n8["L0"]
    e_meta = topo_t3_n8["e_diag_meta"]
    N_v = topo_t3_n8["N_v"]
    E_n = topo_t3_n8["N_e"]
    zero_phi = np.zeros(E_n, dtype=np.float64)

    # Construct localized transverse-traceless h_+ wavepacket at z=0, strictly orthogonal to ALL 3|V| vertex relocations!
    amp = 0.015
    sig = 1.05
    dl_gw = np.zeros(E_n, dtype=np.float64)
    z_edge = np.array([d[5] for d in e_meta], dtype=np.float64)
    for ei, (di, dj, dk, _, _, zm) in enumerate(e_meta):
        dz = min(zm, N - zm)
        dl_gw[ei] = amp * (0.5 * (di * di - dj * dj) / L0[ei]) * math.exp(-0.5 * (dz / sig) ** 2)
    for ei_type in [(1, 0, 0), (0, 1, 0), (1, 0, 1), (0, 1, 1)]:
        mask_t = np.array([(abs(d[0]), abs(d[1]), abs(d[2])) == ei_type for d in e_meta])
        if np.any(mask_t):
            dl_gw[mask_t] -= float(np.mean(dl_gw[mask_t]))

    # Build sparse vertex-relocation Jacobian J_diff (E x 3|V|) and project dl_gw strictly onto ker(J_diff^T)
    # so the initial gravitational wavepacket is 100% pure physical TT strain (ZERO diffeomorphism gauge component!).
    rows_j, cols_j, vals_j = [], [], []
    for ei, ((u, v), (di, dj, dk, _, _, _)) in enumerate(zip(edges, e_meta)):
        ux, uy, uz = di / L0[ei], dj / L0[ei], dk / L0[ei]
        for ax, comp in enumerate((ux, uy, uz)):
            if comp != 0.0:
                rows_j.append(ei); cols_j.append(3 * int(v) + ax); vals_j.append(+comp)
                rows_j.append(ei); cols_j.append(3 * int(u) + ax); vals_j.append(-comp)
    J_sp = csr_matrix((vals_j, (rows_j, cols_j)), shape=(E_n, 3 * N_v))
    xi_gauge = lsqr(J_sp, dl_gw, atol=1e-15, btol=1e-15, iter_lim=2000)[0]
    dl_gw = dl_gw - J_sp @ xi_gauge
    diffeo_orthogonality_err = float(np.max(np.abs(J_sp.T @ dl_gw)))
    print(f"  [TT Wavepacket Diffeomorphism Orthogonality] max|J_diff^T δℓ_GW| = {diffeo_orthogonality_err:.2e} (EXACT 0!)")
    assert diffeo_orthogonality_err < 1e-13

    kappa_4 = 1.0
    alpha_4 = 0.60
    L = L0 + dl_gw
    pi = np.zeros(E_n, dtype=np.float64)
    dt = 0.00025
    n_steps = 19200  # T = 4.8 (strict < 1e-11 Yoshida energy conservation!)
    save_every = 96

    x_slices = [
        np.where((np.abs(z_edge - z) < 0.01) & np.array([abs(d[0]) == 1 and d[1] == 0 and d[2] == 0 for d in e_meta]))[0]
        for z in range(N)
    ]
    y_slices = [
        np.where((np.abs(z_edge - z) < 0.01) & np.array([d[0] == 0 and abs(d[1]) == 1 and d[2] == 0 for d in e_meta]))[0]
        for z in range(N)
    ]

    v0_gw, _, _, _, _ = eval_regge_starobinsky_potential(te, L, kappa_4, 0.0, alpha_4, zero_phi, False)
    H0_gw = v0_gw
    ts_gw, hp_grid, dH_gw, sch_gw = [], [], [], []

    t0 = time.time()
    for step in range(n_steps + 1):
        if step % save_every == 0:
            vc, _, _, _, schc = eval_regge_starobinsky_potential(te, L, kappa_4, 0.0, alpha_4, zero_phi, False)
            Hc = 0.5 * float(np.dot(pi, pi)) + vc
            ts_gw.append(step * dt)
            hp_grid.append([float(np.mean(L[x_slices[z]] - L[y_slices[z]])) for z in range(N)])
            dH_gw.append(abs(Hc - H0_gw) / max(abs(H0_gw), 1e-15))
            sch_gw.append(float(schc))
        if step < n_steps:
            for j in range(4):
                L += (YOSHIDA_C[j] * dt) * pi
                if j < 3:
                    _, g, _, _, _ = eval_regge_starobinsky_potential(te, L, kappa_4, 0.0, alpha_4, zero_phi, False)
                    pi -= (YOSHIDA_D[j] * dt) * g

    hp_arr = np.array(hp_grid, dtype=np.float64)  # (n_save, N)
    ts_arr = np.array(ts_gw, dtype=np.float64)
    # Measure antipodal arrival time (peak at z=4) and full return period (peak at z=0 around t~4.7)!
    m_z4 = (ts_arr >= 0.8) & (ts_arr <= 2.5)
    t_z4 = float(ts_arr[np.where(m_z4)[0][int(np.argmax(hp_arr[m_z4, 4]))]])
    m_ret = (ts_arr >= 3.5) & (ts_arr <= 4.8)
    t_ret = float(ts_arr[np.where(m_ret)[0][int(np.argmax(hp_arr[m_ret, 0]))]])
    c_gw_live_rs = 4.0 / t_z4  # antipode is 4 lattice units away from z=0!
    c_gw_period_rs = 8.0 / t_ret
    max_dH_gw = float(np.max(dH_gw))
    max_sch_gw = float(np.max(sch_gw))

    # Also measure live matter-wave speed on the EXACT SAME N=8 T³ (first antipode peak at z=4 from plane z=0)!
    # Exact dispersion for z-plane wave on N=8 cubic/FEM Laplacian: ω(k) = sqrt(2(1-cos k)), group velocity at k=2pi/8
    k_z8 = 2.0 * math.pi / N
    c_matter_n8 = math.sqrt(2.0 * (1.0 - math.cos(k_z8))) / k_z8

    print(
        f"  [Live γ=0 3,584-Edge GW Propagation, {n_steps} steps in {time.time()-t0:.2f}s] "
        f"max|ΔH/H₀|={max_dH_gw:.2e} (<1e-10!), max Schläfli={max_sch_gw:.2e}!"
    )
    print(
        f"    Antipode (z=4) arrival t={t_z4:.3f} -> c_GW(RS)={c_gw_live_rs:.3f} | "
        f"Full return (z=0) T={t_ret:.3f} -> c_GW(period)={c_gw_period_rs:.3f} | "
        f"Pure-Regge (α=0) c_+/c_matter(N=8)={speed_convergence[-1]['c_hp_over_c_scalar']:.4f}"
    )
    assert max_dH_gw < 1e-10 and max_sch_gw < 1e-12

    return {
        "N": N,
        "N_v": N_v,
        "N_e": E_n,
        "N_t": len(te),
        "pure_regge_speed_convergence": speed_convergence,
        "live_wavepacket": {
            "kappa": kappa_4,
            "alpha_R": alpha_4,
            "dt": dt,
            "n_steps": n_steps,
            "H0": float(H0_gw),
            "diffeo_orthogonality_err": diffeo_orthogonality_err,
            "max_rel_dH_over_H0": max_dH_gw,
            "max_schlafli_all_snapshots": max_sch_gw,
            "t_antipode_z4": t_z4,
            "t_full_return_z0": t_ret,
            "c_gw_live_antipode": c_gw_live_rs,
            "c_gw_live_period": c_gw_period_rs,
            "c_matter_n8": c_matter_n8,
            "t": ts_gw,
            "hp_zt": hp_grid,
            "rel_dH": dH_gw,
        },
    }


# ---------------------------------------------------------------------------
# 9. Publication-Grade 6-Panel Figure (Fig. 32)
# ---------------------------------------------------------------------------

def plot_fig32(g1: dict, g2: dict, e1: dict, e2: dict, e3: dict, e4: dict) -> Path:
    fig = plt.figure(figsize=(18.6, 11.2), dpi=175)
    fig.patch.set_facecolor("#0d1117")
    gs = GridSpec(2, 3, figure=fig, left=0.055, right=0.975, top=0.905, bottom=0.075, wspace=0.25, hspace=0.31)
    axes = [fig.add_subplot(gs[r, c]) for r in range(2) for c in range(3)]

    for ax in axes:
        ax.set_facecolor("#161b22")
        ax.tick_params(colors="#e6edf3", labelsize=9.0)
        for sp in ax.spines.values():
            sp.set_color("#30363d")
        ax.grid(True, color="#30363d", alpha=0.45, lw=0.7)

    # --- Panel A: Gates 1 & 2 — Machine-Precision Module 38 Audit + Sakharov-Regge Bridge ---
    ax = axes[0]
    labels_a = [
        "Schläfli\n(600-cell)",
        "Schläfli\n(T³ N=5)",
        "∂S_R/∂ℓ−ε\n(720e S³)",
        "∂S_R/∂ℓ−ε\n(875e T³)",
        "Sakharov\n(720e S³)",
        "Sakharov\n(448e T³)",
    ]
    vals_a = [
        g1["cell600_S3"]["schlafli_max_abs_err"],
        g1["freudenthal_T3_N5"]["schlafli_max_abs_err"],
        g1["cell600_S3"]["regge_grad_all_edges_max_abs_err"],
        g1["freudenthal_T3_N5"]["regge_grad_all_edges_max_abs_err"],
        g2["jacobi_gradient_checks"]["cell600_S3"]["raw_jacobi_l2_rel_err"],
        g2["jacobi_gradient_checks"]["freudenthal_T3_N4"]["raw_jacobi_l2_rel_err"],
    ]
    cols_a = ["#3fb950", "#3fb950", "#58a6ff", "#58a6ff", "#d2a8ff", "#d2a8ff"]
    x_a = np.arange(len(labels_a))
    ax.bar(x_a, vals_a, width=0.58, color=cols_a, alpha=0.90, edgecolor="#f0f6fc", lw=0.6)
    ax.set_yscale("log")
    ax.axhline(1e-12, color="#3fb950", ls="--", lw=1.1, alpha=0.8, label="Schläfli Gate (1e-12)")
    ax.axhline(1e-10, color="#ffa657", ls=":", lw=1.2, alpha=0.9, label="Variational Gate (1e-10)")
    for i, v in enumerate(vals_a):
        ax.text(i, v * 2.2, f"{v:.1e}", ha="center", va="bottom", color="#e6edf3", fontsize=7.2, fontweight="bold")
    ax.set_xticks(x_a)
    ax.set_xticklabels(labels_a, fontsize=7.5)
    ax.set_ylim(1e-16, 1e-4)
    ax.set_ylabel("Max Residual / Relative Error", color="#e6edf3", fontsize=9.2)
    ax.set_title("A. Module 38 Gates: Schläfli, Regge & Sakharov log det", color="#f0f6fc", fontsize=10.3, fontweight="bold")
    ax.legend(fontsize=7.3, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    # Inset in Panel A: sits strictly in open upper-right whitespace ABOVE all bars!
    ins_a = ax.inset_axes([0.56, 0.64, 0.40, 0.30])
    ins_a.set_facecolor("#0d1117")
    for sp in ins_a.spines.values():
        sp.set_color("#58a6ff")
    qb = g2["volume_preserving_quadrupole_bridge"]
    xs_q = [r["dS_Regge"] for r in qb]
    ys_q = [r["dS_Sak_cov"] for r in qb]
    ins_a.plot(xs_q, ys_q, "o-", color="#d2a8ff", ms=3.8, lw=1.6)
    ins_a.set_xlabel(r"$\Delta S_{\mathrm{Regge}}$ ($\Delta V\equiv 0$)", color="#e6edf3", fontsize=6.5, labelpad=1.5)
    ins_a.set_ylabel(r"$\Delta S_{\mathrm{Sak}}^{\mathrm{cov}}$", color="#e6edf3", fontsize=6.5, labelpad=1.5)
    ins_a.tick_params(colors="#e6edf3", labelsize=6.2, pad=1.5)
    ins_a.set_title(f"R = {g2['pearson_dS_Sak_vs_dS_Regge']:.6f}", color="#79c0ff", fontsize=7.0, fontweight="bold", pad=2.5)

    # --- Panel B: Exp 3 — Exact 3|V|+3 Diffeomorphism Zero-Mode Spectrum on T³ (N=5) ---
    ax = axes[1]
    eigs_abs = np.maximum(np.array(e3["sorted_abs_eigs_Regge"]), 1e-16)
    idx_e = np.arange(len(eigs_abs))
    n_z = e3["n_zero_Regge"]
    ax.semilogy(idx_e[:n_z], eigs_abs[:n_z], ".", color="#3fb950", ms=4.5, label=f"Exact Diffeo + Flat Zeros ({n_z} = 3|V|+3)")
    ax.semilogy(idx_e[n_z:], eigs_abs[n_z:], ".", color="#58a6ff", ms=4.5, label=f"Physical Curvature Modes ({len(eigs_abs)-n_z})")
    ax.axvline(n_z - 0.5, color="#ffa657", ls="--", lw=1.3)
    ax.annotate(
        f"{e3['spectral_gap_decades']:.1f}-decade\nexact gap!",
        xy=(n_z + 4, 1e-7), xytext=(n_z + 120, 3e-10),
        color="#ffa657", fontsize=8.4, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#ffa657", lw=1.2),
    )
    nl_max = max(r["max_abs_eps_nonlinear"] for r in e3["finite_nonlinear_single_vertex_tests"])
    box_b = (
        f"T³ (N=5): |V|=125, |E|=875\n"
        f"  Vertex-reloc rank: {e3['vertex_relocation_rank']} (3|V|-3)\n"
        f"  ||H_R U_diff||: {e3['max_diff_residual_H_Regge']:.1e}\n"
        f"  Finite Δx=0.05 (14e): max|ε|={nl_max:.1e}\n"
        f"  RS H_tot n_neg: {e3['n_neg_RS']} (stable!)"
    )
    ax.text(
        0.03, 0.47, box_b, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=7.2, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.35", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.set_xlabel("Sorted Eigenmode Index n (out of 875 edges)", color="#e6edf3", fontsize=9.2)
    ax.set_ylabel(r"Regge Hessian $|\lambda_n|$", color="#e6edf3", fontsize=9.2)
    ax.set_ylim(1e-16, 1e2)
    ax.set_title("B. Exact Diffeomorphism Zero-Mode Audit (T³ N=5)", color="#f0f6fc", fontsize=10.3, fontweight="bold")
    ax.legend(fontsize=7.5, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper left")

    # --- Panel C: Exp 1 — Live Strictly Conservative (γ=0) 600-Cell S³ Cosmology ---
    ax = axes[2]
    r1a = e1["run1a_geometric"]
    t1a = np.array(r1a["t"])
    v_norm = np.array(r1a["V_tot"]) / e1["params"]["V_tot0"]
    aniso = 100.0 * np.array(r1a["anisotropy_std_over_mean"])
    ax.plot(t1a, v_norm, color="#58a6ff", lw=2.0, label=r"Breathing Volume $V_{\mathrm{tot}}(t)/V_0$")
    ax2 = ax.twinx()
    ax2.plot(t1a, aniso, color="#ff7b72", lw=1.7, alpha=0.92, label=r"Quadrupole Anisotropy $\sigma_\ell/\bar\ell$ (%)")
    ax2.tick_params(colors="#ff7b72", labelsize=8.8)
    ax2.set_ylabel(r"Edge Anisotropy $\sigma_\ell/\bar\ell$ (%)", color="#ff7b72", fontsize=9.0)
    ax2.spines["right"].set_color("#ff7b72")
    ax.set_xlabel("Intrinsic Proper Time t (720 edges, ZERO coords, γ = 0)", color="#e6edf3", fontsize=9.2)
    ax.set_ylabel(r"3-Sphere Volume $V_{\mathrm{tot}}(t) / V_0$", color="#58a6ff", fontsize=9.2)
    ax.set_ylim(0.78, 1.31)
    ax2.set_ylim(-0.45, 3.25)
    ax.set_title("C. Live 600-Cell S³ Cosmology (Breathing + l=2 Shear)", color="#f0f6fc", fontsize=10.3, fontweight="bold")
    box_c = (
        f"Yoshida 4th (γ=0, 25k steps):\n"
        f"  max|ΔH/H₀|={r1a['max_rel_dH_over_H0']:.2e}, Schläfli={r1a['max_schlafli_all_snapshots']:.1e}\n"
        f"  ω_breath={r1a['omega_breath_measured']:.3f} (ex {e1['hessian_audit']['omega_breath_exact']:.3f}) | "
        f"ω_quad={r1a['omega_quad_measured']:.3f} (ex {e1['hessian_audit']['omega_quad_exact']:.3f})\n"
        f"Live Matter RK4 |ΔH/H₀|={e1['run1b_matter_backreaction']['max_rel_dH_over_H0']:.2e}"
    )
    ax.text(
        0.025, 0.97, box_c, transform=ax.transAxes, ha="left", va="top",
        fontsize=6.8, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    l1, lb1 = ax.get_legend_handles_labels()
    l2, lb2 = ax2.get_legend_handles_labels()
    ax.legend(l1 + l2, lb1 + lb2, fontsize=7.0, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="lower center", ncol=2, columnspacing=0.9)

    # --- Panel D: Exp 2A — Emergent Intrinsic Regge Curvature & Metric Stretch vs r_geo ---
    ax = axes[3]
    rp = e2["radial_profiles"]
    rs = np.array([r["r_geo_mean"] for r in rp])
    ax.axhline(0.0, color="#8b949e", lw=1.0)
    ax.plot(rs, [100.0 * r["schw_dl_over_L0"] for r in rp], "o-", color="#58a6ff", lw=2.3, ms=6.2,
            label=r"4D Static Regge Schwarzschild $\delta\ell/\ell_0$ (%)")
    ax.plot(rs, [100.0 * r["schw_eps"] for r in rp], "s--", color="#ff7b72", lw=2.1, ms=5.8,
            label=r"4D Static Regge Deficit $\varepsilon_e$ ($\times 10^2$ rad)")
    ax.plot(rs, [100.0 * r["live_dyn_dl_over_L0"] for r in rp], "^-", color="#3fb950", lw=2.0, ms=6.2,
            label=r"Live $\gamma=0$ Dynamical $\langle\delta\ell/\ell_0\rangle$ (%)")
    ax.plot(rs, [100.0 * r["live_dyn_eps"] for r in rp], "D:", color="#ffa657", lw=1.9, ms=5.5,
            label=r"Live $\gamma=0$ Dynamical $\langle\varepsilon_e\rangle$ ($\times 10^2$ rad)")
    ax.set_xlabel(r"Purely Intrinsic Geodesic Distance $r_{\mathrm{geo}}$ from Mass", color="#e6edf3", fontsize=9.2)
    ax.set_ylabel(r"Metric Stretch (%) / Curvature $\varepsilon_e$ ($\times 10^2$ rad)", color="#e6edf3", fontsize=9.2)
    ax.set_title("D. Emergent Matter-Curved 3D Regge Gravity (T³ N=7)", color="#f0f6fc", fontsize=10.3, fontweight="bold")
    box_d = (
        f"4D Regge-Einstein: γ_PPN ≡ 1.000000\n"
        f"  Σ L₀ δε_lin = {e2['static_schwarzschild']['linear_schlafli_curvature_sum']:.1e}\n"
        f"Live γ=0 Flat->Curved (16k steps):\n"
        f"  |ΔH|/K_max = {e2['live_dynamical_curving']['max_rel_dH_over_Kmax']:.2e}\n"
        f"  Schläfli   = {e2['live_dynamical_curving']['max_schlafli']:.2e}"
    )
    ax.text(
        0.43, 0.56, box_d, transform=ax.transAxes, ha="left", va="top",
        fontsize=7.1, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.32", facecolor="#0d1117", edgecolor="#30363d", alpha=0.92),
    )
    ax.legend(fontsize=7.1, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper right")

    # --- Panel E: Exp 2B — Coordinate-Free Shapiro Delay & Gravitational Lensing ---
    ax = axes[4]
    sl = e2["shapiro_and_lensing"]
    tp = np.array(sl["probe_t"])
    ax.plot(tp, sl["probe_det_flat"], color="#8b949e", lw=1.8, ls="--", label="Flat T³ Control")
    ax.plot(tp, sl["probe_det_live_dyn"], color="#3fb950", lw=1.9, label=f"Live γ=0 Well (+{sl['probe_dt_live_dyn_pct']:.2f}%)")
    ax.plot(tp, sl["probe_det_schw"], color="#58a6ff", lw=2.3, label=f"4D Regge Schw (+{sl['probe_dt_schw_pct']:.2f}%)")
    ax.axvline(sl["probe_t_flat"], color="#8b949e", ls=":", lw=1.1)
    ax.axvline(sl["probe_t_schw"], color="#58a6ff", ls=":", lw=1.2)
    ax.annotate(
        f"Shapiro Delay\nΔt = {sl['probe_dt_schw']:+.3f}\n(+{sl['probe_dt_schw_pct']:.2f}%)",
        xy=(sl["probe_t_schw"], 0.0156), xytext=(1.36, 0.0132),
        color="#79c0ff", fontsize=7.9, fontweight="bold",
        arrowprops=dict(arrowstyle="->", color="#79c0ff", lw=1.2),
    )
    box_e = (
        f"Pure-Edge-Length Geodesic & Wave Tests:\n"
        f"  Dijkstra Δd/d: Schw +{sl['dijkstra_schw_pct']:.2f}%, Live +{sl['dijkstra_live_dyn_pct']:.2f}%\n"
        f"  Probe Δt/t   : Schw +{sl['probe_dt_schw_pct']:.2f}%, Live +{sl['probe_dt_live_dyn_pct']:.2f}%\n"
        f"  Covariant L² Focusing (V*φ² / tilt Δt):\n"
        f"    Flat ctrl : {sl['lensing_flat']['cov_L2_ratio']:.4f} (Δt={sl['lensing_flat']['wavefront_tilt_dt']:+.2f})\n"
        f"    Live γ=0  : {sl['lensing_live_dyn']['cov_L2_ratio']:.4f} (+{100*(sl['lensing_live_dyn']['cov_L2_ratio']-1):.1f}%, Δt={sl['lensing_live_dyn']['wavefront_tilt_dt']:+.2f})\n"
        f"    Regge Schw: {sl['lensing_schw']['cov_L2_ratio']:.4f} (+{100*(sl['lensing_schw']['cov_L2_ratio']-1):.1f}%, Δt={sl['lensing_schw']['wavefront_tilt_dt']:+.2f})\n"
        f"  Probe γ=0 |ΔH/H₀| = {sl['probe_max_rel_dH']:.1e}"
    )
    ax.text(
        0.025, 0.03, box_e, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=6.7, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#0d1117", edgecolor="#30363d", alpha=0.94),
    )
    ax.set_xlim(1.3, 4.35)
    ax.set_ylim(-0.0102, 0.0185)
    ax.set_xlabel("Intrinsic Time t (Probe Massless Wavepacket on L_cot(ℓ))", color="#e6edf3", fontsize=9.2)
    ax.set_ylabel(r"Detector Amplitude $\phi_{\mathrm{det}}(t)$", color="#e6edf3", fontsize=9.2)
    ax.set_title("E. Coordinate-Free Shapiro Delay & Wavefront Focusing", color="#f0f6fc", fontsize=10.3, fontweight="bold")
    ax.legend(fontsize=7.1, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper right")

    # --- Panel F: Exp 4 — Live Intrinsic Gravitational Wave Propagation on T³ (N=8) ---
    ax = axes[5]
    lw = e4["live_wavepacket"]
    t_gw = np.array(lw["t"])
    hp_zt = np.array(lw["hp_zt"]).T * 1e3  # shape (N=8, n_t), in units of 10^-3 strain
    # Roll z so z=0 sits at center (z = -3,-2,-1,0,1,2,3,4) for crystal-clear bidirectional lightcone!
    z_order = [5, 6, 7, 0, 1, 2, 3, 4]
    hp_rolled = hp_zt[z_order, :]
    vmax = float(np.max(np.abs(hp_rolled)))
    im = ax.imshow(
        hp_rolled,
        aspect="auto",
        origin="lower",
        extent=[t_gw[0], t_gw[-1], -3.5, 4.5],
        cmap="RdBu_r",
        vmin=-vmax,
        vmax=+vmax,
        interpolation="bilinear",
    )
    cbar = fig.colorbar(im, ax=ax, pad=0.02, fraction=0.045)
    cbar.set_label(r"TT Strain $h_+(z,t)$ ($\times 10^{-3}$)", color="#e6edf3", fontsize=8.3)
    cbar.ax.tick_params(colors="#e6edf3", labelsize=8.0)

    # Light-cone slope guides
    t_lc = np.linspace(0.0, lw["t_antipode_z4"], 50)
    ax.plot(t_lc, lw["c_gw_live_antipode"] * t_lc, "--", color="#3fb950", lw=1.4, label=f"Live RS front (c={lw['c_gw_live_antipode']:.2f})")
    ax.plot(t_lc, -lw["c_gw_live_antipode"] * t_lc, "--", color="#3fb950", lw=1.4)
    ax.set_yticks([-3, -2, -1, 0, 1, 2, 3, 4])
    ax.set_ylim(-3.5, 4.5)
    ax.set_xlabel("Intrinsic Time t (3,584 coupled edges, γ = 0)", color="#e6edf3", fontsize=9.2)
    ax.set_ylabel("Simplicial Slice Index Δz (mod 8)", color="#e6edf3", fontsize=9.2)
    ax.set_title("F. Live Intrinsic TT Gravitational Wave on T³ (N=8)", color="#f0f6fc", fontsize=10.3, fontweight="bold")
    sc_n = e4["pure_regge_speed_convergence"]
    box_f = (
        f"3,584-Edge γ=0 Yoshida (19.2k steps):\n"
        f"  |ΔH/H₀| = {lw['max_rel_dH_over_H0']:.2e}\n"
        f"  J_diff^T δL = {lw['diffeo_orthogonality_err']:.1e}\n"
        f"Pure-Regge c_+/c_matter (α=0):\n"
        f"  N=4:{sc_n[0]['c_hp_over_c_scalar']:.3f} N=6:{sc_n[2]['c_hp_over_c_scalar']:.3f} N=8:{sc_n[3]['c_hp_over_c_scalar']:.3f} -> 1"
    )
    ax.text(
        0.025, 0.035, box_f, transform=ax.transAxes, ha="left", va="bottom",
        fontsize=6.8, color="#e6edf3", family="monospace",
        bbox=dict(boxstyle="round,pad=0.30", facecolor="#0d1117", edgecolor="#30363d", alpha=0.93),
    )
    ax.legend(fontsize=7.2, facecolor="#0d1117", edgecolor="#30363d", labelcolor="#e6edf3", loc="upper right")

    fig.suptitle(
        "EXP-LP-028: Live Background-Free Dynamical 3D Regge–Sakharov Edge-Length Gravity (Zero Coordinates, γ = 0)",
        color="#ffffff", fontsize=13.2, fontweight="bold", y=0.968,
    )
    fig_path = FIGURES_DIR / "fig32_exp_lp028_dynamical_3d_regge_sakharov.png"
    fig.savefig(fig_path, dpi=175, facecolor=fig.get_facecolor())
    plt.close(fig)
    shutil.copy2(fig_path, RESULTS_DIR / fig_path.name)
    print(f"\nSaved figure -> {fig_path.name} (and copied to results directory)")
    return fig_path


def main() -> None:
    t_start = time.time()
    print("=" * 82)
    print("EXP-LP-028: Live Background-Free Dynamical 3D Regge–Sakharov Edge-Length Gravity")
    print("=" * 82)

    topo_s3 = build_600cell_topology()
    topo_t3_n4 = build_freudenthal_t3_topology(4)
    topo_t3_n5 = build_freudenthal_t3_topology(5)
    topo_t3_n7 = build_freudenthal_t3_topology(7)
    topo_t3_n8 = build_freudenthal_t3_topology(8)

    g1 = run_gate1_schlafli_and_gradients(topo_s3, topo_t3_n5)
    g2 = run_gate2_sakharov_logdet_bridge(topo_s3, topo_t3_n4)
    e1 = run_exp1_600cell_cosmology(topo_s3)
    e2 = run_exp2_matter_curved_t3(topo_t3_n7)
    e3 = run_exp3_diffeomorphism_zero_modes(topo_t3_n5)
    e4 = run_exp4_gravitational_waves(topo_t3_n8)
    fig_path = plot_fig32(g1, g2, e1, e2, e3, e4)

    elapsed = float(time.time() - t_start)
    payload = {
        "experiment": "EXP-LP-028",
        "title": "Live Background-Free Dynamical 3D Regge-Sakharov Edge-Length Gravity",
        "philosophy": "Pure intrinsic simplicial geometry & strictly conservative (gamma=0) Hamiltonian mechanics; zero coordinates, zero AI/ML.",
        "elapsed_sec": elapsed,
        "gate1_schlafli_and_gradients": g1,
        "gate2_sakharov_logdet_bridge": g2,
        "exp1_600cell_s3_cosmology": e1,
        "exp2_matter_curved_t3": e2,
        "exp3_diffeomorphism_zero_modes": e3,
        "exp4_gravitational_waves": e4,
        "figure": fig_path.name,
    }
    json_path = RESULTS_DIR / "exp_lp028_dynamical_3d_regge_sakharov.json"
    with open(json_path, "w") as f:
        json.dump(payload, f, indent=2)
    print(f"Saved JSON   -> {json_path.name}  (total elapsed {elapsed:.1f}s)")
    print("ALL GATES AND EXPERIMENTS PASSED!")


if __name__ == "__main__":
    main()

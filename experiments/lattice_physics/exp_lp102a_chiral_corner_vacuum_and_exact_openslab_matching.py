#!/usr/bin/env python3
"""
EXP-LP-102A — Cyclic SU(4)^3 Chiral & Corner-Vacuum Obstruction Court,
Exact Two-Method Open-Slab 5D-to-4D MSbar 1-Loop Matching,
Revised Blind Precision Court & Non-Abelian F_G''(K) > 0 Convexity Audit
========================================================================

Companion analytical & spectral court to Lean 4 Module 102
(`Foundation/Rung2_Matter_3D/LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean`).

Core Paradigm ("No AI, No Neural Networks, All Physics, Math & Geometry"):
Every calculation lives on our self-adjusting living `CliffordCLR` lattice (`dK/dt != 0`)
and preserves three independent, non-conflated outcome labels:
  1. `chiral_m4b_completion_verdict` — scoped falsification of minimal renormalizable M4b
     cyclic SU(4)^3 completion (colored-partner determinant anomaly obstruction, G_LR center-charge
     & AF ceiling, and 138-coordinate corner-vacuum exact rational Jacobian nullity 22 = 21 + 1).
  2. `openslab_1loop_matching_verdict` — exact non-double-counted open axial-gauge 1-loop
     matching on A_4 x N_5 verified by TWO completely independent methods (Abelian magnetic strip
     vs. constant noncommuting SU(4) background) with all 8 preregistered checks.
  3. `revised_precision_closure_verdict` — honest re-evaluation of the blind 10-anchor stationary
     SU(4) catalogue (full t_break = 0, 2 UV trajectories) and SU4_N7_xi6.0 benchmark at the newly
     matched A_MSbar(1/a_eff) ~ 30.06 anchor (preserving negative precision outcomes transparently).
"""

from __future__ import annotations

import copy
import hashlib
import itertools
import json
import math
import subprocess
import sys
import time
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
import sympy as sp

REPO_ROOT = Path(__file__).resolve().parents[2]
SCRIPT_REL = Path(__file__).resolve().relative_to(REPO_ROOT).as_posix()
RESULTS_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "results"
FIGURES_DIR = REPO_ROOT / "experiments" / "lattice_physics" / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

sys.path.insert(0, str(REPO_ROOT / "experiments" / "lattice_physics"))
import exp_lp071d_exact_4diamond_dashen_gross_and_clifford_clr_groups as exp071d  # noqa: E402
import exp_lp073_living_5d_clifford_clr_crystal_slab as exp073  # noqa: E402
import exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab as exp075  # noqa: E402
import exp_lp099a_conditional_top_down_alpha_and_threshold_audit as exp099a  # noqa: E402
import exp_lp101a_cyclic_su4_mass_kernel_and_precision_court as exp101a  # noqa: E402

LEAN_MOD102_PATH = (
    REPO_ROOT
    / "Foundation"
    / "Rung2_Matter_3D"
    / "LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean"
)
LOCKED_071D_PATH = RESULTS_DIR / "exp_lp071d_results.json"
LOCKED_071F_PATH = RESULTS_DIR / "exp_lp071f_results.json"
LOCKED_100B_PATH = RESULTS_DIR / "exp_lp100b_results.json"
LOCKED_101A_PATH = RESULTS_DIR / "exp_lp101a_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp102a_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp102a_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig118_exp_lp102a_chiral_matching_and_convexity.png"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True
    ).strip()
    dirty = bool(
        subprocess.check_output(
            ["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True
        ).strip()
    )
    return head, dirty


# ==============================================================================
# PART A1 — CYCLIC SU(4)^3 CHIRAL OBSTRUCTIONS & 138-COORD EXACT RATIONAL HESSIAN
# ==============================================================================

PAIRS_4 = [(0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3)]


def _unpack_138(vec):
    idx = 0
    S = []
    for _ in range(3):
        S.append((vec[idx], vec[idx + 1]))
        idx += 2
    H = []
    for _ in range(3):
        M = [[(0, 0) for _ in range(4)] for _ in range(4)]
        for a, b in PAIRS_4:
            re, im = vec[idx], vec[idx + 1]
            idx += 2
            M[a][b] = (re, im)
            M[b][a] = (-re, -im)
        H.append(M)
    W = []
    for _ in range(3):
        M = [[(0, 0) for _ in range(4)] for _ in range(4)]
        for a in range(4):
            for b in range(4):
                M[a][b] = (vec[idx], vec[idx + 1])
                idx += 2
        W.append(M)
    assert idx == 138
    return S, H, W


def _pack_138(S, H, W):
    out = []
    for i in range(3):
        out.extend([S[i][0], S[i][1]])
    for i in range(3):
        for a, b in PAIRS_4:
            out.extend([H[i][a][b][0], H[i][a][b][1]])
    for i in range(3):
        for a in range(4):
            for b in range(4):
                out.extend([W[i][a][b][0], W[i][a][b][1]])
    assert len(out) == 138
    return out


def _d_add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2], a[3] + b[3])


def _d_sub(a, b):
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2], a[3] - b[3])


def _d_conj(a):
    return (a[0], -a[1], a[2], -a[3])


def _d_mul(a, b):
    r = a[0] * b[0] - a[1] * b[1]
    im = a[0] * b[1] + a[1] * b[0]
    dr = a[2] * b[0] + a[0] * b[2] - a[3] * b[1] - a[1] * b[3]
    di = a[2] * b[1] + a[0] * b[3] + a[3] * b[0] + a[1] * b[2]
    return (r, im, dr, di)


def _d_abs2(a):
    return (a[0] * a[0] + a[1] * a[1], 2 * (a[0] * a[2] + a[1] * a[3]))


def _corner_residuals_dual(x0_vec, dx_vec, include_dim8: bool = False):
    """Exact polynomial residual values & directional derivatives at the corner vacuum."""
    S0, H0, W0 = _unpack_138(x0_vec)
    dS, dH, dW = _unpack_138(dx_vec)
    S = [(S0[i][0], S0[i][1], dS[i][0], dS[i][1]) for i in range(3)]
    H = [
        [
            [(H0[i][a][b][0], H0[i][a][b][1], dH[i][a][b][0], dH[i][a][b][1]) for b in range(4)]
            for a in range(4)
        ]
        for i in range(3)
    ]
    W = [
        [
            [(W0[i][a][b][0], W0[i][a][b][1], dW[i][a][b][0], dW[i][a][b][1]) for b in range(4)]
            for a in range(4)
        ]
        for i in range(3)
    ]

    def mat_mul(A, B):
        out = []
        for a in range(4):
            row = []
            for b in range(4):
                s = (0, 0, 0, 0)
                for c in range(4):
                    s = _d_add(s, _d_mul(A[a][c], B[c][b]))
                row.append(s)
            out.append(row)
        return out

    def mat_dag(A):
        return [[_d_conj(A[b][a]) for b in range(4)] for a in range(4)]

    X = [_d_abs2(S[i]) for i in range(3)]
    Y = []
    for i in range(3):
        v, dv = 0, 0
        for a, b in PAIRS_4:
            t = _d_abs2(H[i][a][b])
            v += t[0]
            dv += t[1]
        Y.append((v, dv))
    Z = []
    for i in range(3):
        ip = (i + 1) % 3
        v, dv = 0, 0
        for a in range(4):
            for b in range(4):
                t = _d_abs2(W[ip][a][b])
                v += t[0]
                dv += t[1]
        Z.append((Fraction(v, 2), Fraction(dv, 2)))

    res = []
    # 1. sum X_i - 1
    res.append((X[0][0] + X[1][0] + X[2][0] - 1, X[0][1] + X[1][1] + X[2][1]))
    # 2. X_i X_j = |S_i S_j|^2
    for i in range(3):
        for j in range(i + 1, 3):
            p = _d_mul(S[i], S[j])
            res.append((p[0], p[2]))
            res.append((p[1], p[3]))
    # 3. (Y_i + X_i - 1), X_i Y_i = sum_{a<b} |S_i H_i[a,b]|^2, (Z_i - X_i)
    for i in range(3):
        res.append((Y[i][0] + X[i][0] - 1, Y[i][1] + X[i][1]))
        for a, b in PAIRS_4:
            p = _d_mul(S[i], H[i][a][b])
            res.append((p[0], p[2]))
            res.append((p[1], p[3]))
        res.append((Z[i][0] - X[i][0], Z[i][1] - X[i][1]))
    # 4. X_i Z_j (i != j) = (1/2) sum_{a,b} |S_i W_{j+1}[a,b]|^2
    for i in range(3):
        for j in range(3):
            if i == j:
                continue
            jp = (j + 1) % 3
            for a in range(4):
                for b in range(4):
                    p = _d_mul(S[i], W[jp][a][b])
                    res.append((p[0], p[2]))
                    res.append((p[1], p[3]))
    # 5. Im(S_i^2)
    for i in range(3):
        s2 = _d_mul(S[i], S[i])
        res.append((s2[1], s2[3]))
    # 6. Pf(H_i)
    for i in range(3):
        pf = _d_add(
            _d_sub(_d_mul(H[i][0][1], H[i][2][3]), _d_mul(H[i][0][2], H[i][1][3])),
            _d_mul(H[i][0][3], H[i][1][2]),
        )
        res.append((pf[0], pf[2]))
        res.append((pf[1], pf[3]))
    # 7. W_i H_{i+1}
    for i in range(3):
        P = mat_mul(W[i], H[(i + 1) % 3])
        for a in range(4):
            for b in range(4):
                res.append((P[a][b][0], P[a][b][2]))
                res.append((P[a][b][1], P[a][b][3]))
    # 8. M_i = H_i H_i^dag - W_i W_i^dag - [(1/2) tr(W_{i-1}^dag W_{i-1}) I - W_{i-1}^dag W_{i-1}]
    for i in range(3):
        im1 = (i - 1) % 3
        HH = mat_mul(H[i], mat_dag(H[i]))
        WW = mat_mul(W[i], mat_dag(W[i]))
        WtW = mat_mul(mat_dag(W[im1]), W[im1])
        tr_half = Z[(i - 2) % 3]
        for a in range(4):
            for b in range(4):
                m = _d_add(_d_sub(HH[a][b], WW[a][b]), WtW[a][b])
                if a == b:
                    m = (m[0] - tr_half[0], m[1], m[2] - tr_half[1], m[3])
                res.append((m[0], m[2]))
                res.append((m[1], m[3]))

    if include_dim8:
        dual_map = [
            ((0, 1), (2, 3), +1), ((1, 0), (2, 3), -1), ((2, 3), (0, 1), +1), ((3, 2), (0, 1), -1),
            ((0, 2), (3, 1), +1), ((2, 0), (3, 1), -1), ((3, 1), (0, 2), +1), ((1, 3), (0, 2), -1),
            ((0, 3), (1, 2), +1), ((3, 0), (1, 2), -1), ((1, 2), (0, 3), +1), ((2, 1), (0, 3), -1),
        ]
        for i in range(3):
            ip = (i + 1) % 3
            Hic = [[_d_conj(H[i][a][b]) for b in range(4)] for a in range(4)]
            Hstar = [[(0, 0, 0, 0) for _ in range(4)] for _ in range(4)]
            for (al, be), (ga, de), sgn in dual_map:
                v = _d_conj(H[ip][ga][de])
                if sgn == -1:
                    v = (-v[0], -v[1], -v[2], -v[3])
                Hstar[al][be] = v
            Ival = (0, 0, 0, 0)
            for a in range(4):
                for b in range(4):
                    if Hic[a][b] == (0, 0, 0, 0):
                        continue
                    for al in range(4):
                        if W[i][a][al] == (0, 0, 0, 0):
                            continue
                        t1 = _d_mul(Hic[a][b], W[i][a][al])
                        for be in range(4):
                            if W[i][b][be] == (0, 0, 0, 0) or Hstar[al][be] == (0, 0, 0, 0):
                                continue
                            Ival = _d_add(Ival, _d_mul(_d_mul(t1, W[i][b][be]), Hstar[al][be]))
            res.append((Ival[1], Ival[3]))
    return res


def _su4_exact_rational_generators():
    """15 exact rational traceless anti-Hermitian su(4) generators (re, im) for gauge-orbit tangent."""
    gens = []
    # Real antisymmetric (6)
    for a in range(4):
        for b in range(a + 1, 4):
            M = [[(0, 0) for _ in range(4)] for _ in range(4)]
            M[a][b] = (1, 0)
            M[b][a] = (-1, 0)
            gens.append(M)
    # Imaginary symmetric off-diagonal (6)
    for a in range(4):
        for b in range(a + 1, 4):
            M = [[(0, 0) for _ in range(4)] for _ in range(4)]
            M[a][b] = (0, 1)
            M[b][a] = (0, 1)
            gens.append(M)
    # Diagonal imaginary Cartan (3)
    for k in range(3):
        M = [[(0, 0) for _ in range(4)] for _ in range(4)]
        M[k][k] = (0, 1)
        M[k + 1][k + 1] = (0, -1)
        gens.append(M)
    assert len(gens) == 15
    return gens


def _cmul(a, b):
    return (a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0])


def _cadd(a, b):
    return (a[0] + b[0], a[1] + b[1])


def _csub(a, b):
    return (a[0] - b[0], a[1] - b[1])


def _m_mul(A, B):
    out = []
    for a in range(4):
        row = []
        for b in range(4):
            s = (0, 0)
            for c in range(4):
                s = _cadd(s, _cmul(A[a][c], B[c][b]))
            row.append(s)
        out.append(row)
    return out


def _m_trans(A):
    return [[A[b][a] for b in range(4)] for a in range(4)]


def run_part_a1_chiral_and_corner_court() -> dict:
    # 1. Exact rational 1-loop beta accounting & exotic AF budget
    b_gauge = Fraction(-11, 3) * 4
    b_3gen = Fraction(2, 3) * (3 * (Fraction(4, 2) + Fraction(4, 2)))
    b_hf = Fraction(2, 3) * (Fraction(4, 2) + Fraction(4, 2))
    b_phi = Fraction(1, 3) * 1
    b_sig = Fraction(1, 3) * 4
    b_H = Fraction(1, 3) * 1
    b_S = Fraction(0, 1)
    b_vis_with_phi = b_gauge + b_3gen + b_hf + b_phi + b_sig + b_H + b_S
    b_vis_no_phi = b_gauge + b_3gen + b_hf + b_sig + b_H + b_S
    b_hc = Fraction(-11, 1) + Fraction(2, 3) * (24 * Fraction(1, 2))
    assert b_vis_with_phi == Fraction(-2, 1)
    assert b_vis_no_phi == Fraction(-7, 3)
    assert b_hc == Fraction(-3, 1)

    exotic_table = [
        {"addition": "1_fund_Dirac_spectator_per_node", "delta_b_i": "2/3", "new_m4b_b_i": str(b_vis_with_phi + Fraction(2, 3)), "uv_af": (b_vis_with_phi + Fraction(2, 3)) < 0},
        {"addition": "1_Weyl_bifundamental_orbit", "delta_b_i": "8/3", "new_m4b_b_i": str(b_vis_with_phi + Fraction(8, 3)), "uv_af": (b_vis_with_phi + Fraction(8, 3)) < 0},
        {"addition": "1_vectorlike_bifundamental_orbit", "delta_b_i": "16/3", "new_m4b_b_i": str(b_vis_with_phi + Fraction(16, 3)), "uv_af": (b_vis_with_phi + Fraction(16, 3)) < 0},
        {"addition": "1_real_(6_i,6_j)_scalar_orbit", "delta_b_i": "2", "new_m4b_b_i": str(b_vis_with_phi + Fraction(2, 1)), "uv_af": (b_vis_with_phi + Fraction(2, 1)) < 0},
        {"addition": "1_complex_(6_i,6_j)_scalar_orbit", "delta_b_i": "4", "new_m4b_b_i": str(b_vis_with_phi + Fraction(4, 1)), "uv_af": (b_vis_with_phi + Fraction(4, 1)) < 0},
    ]

    # 2. Exhaustive 8^6 = 262,144 brute-force audit of the (Z_8)_L colored-partner determinant anomaly obstruction
    perms = list(itertools.permutations(range(3)))
    total_charge_vectors = 8 ** 6
    full_rank_count = 0
    anomaly_zero_with_full_rank = 0
    anom_values_when_full_rank = set()
    # Vectorized over all 8^6 tuples in numpy for sub-second exact verification!
    grid = np.indices((8, 8, 8, 8, 8, 8), dtype=np.int16).reshape(6, -1)
    q = grid[0:3]  # (3, 262144)
    p = grid[3:6]  # (3, 262144)
    has_perm = np.zeros(total_charge_vectors, dtype=bool)
    for perm in perms:
        ok = (
            ((q[0] + p[perm[0]] + 1) % 8 == 0)
            & ((q[1] + p[perm[1]] + 1) % 8 == 0)
            & ((q[2] + p[perm[2]] + 1) % 8 == 0)
        )
        has_perm |= ok
    full_rank_count = int(np.sum(has_perm))
    anom = (4 * (np.sum(q, axis=0) + np.sum(p, axis=0))) % 8
    anom_full = anom[has_perm]
    anom_values_when_full_rank = sorted(int(x) for x in np.unique(anom_full))
    anomaly_zero_with_full_rank = int(np.sum(anom_full == 0))

    # 3. G_LR G_LR center-charge check in Z_4 x Z_4
    m4b_scalar_centers_LR = {
        "S_any": (0, 0),
        "H_L": (2, 0), "H_R": (0, 2), "H_L*": (2, 0), "H_R*": (0, 2),
        "Sigma_LR": (1, 3), "Sigma_LR*": (3, 1),
        "Sigma_CL": (3, 0), "Sigma_CL*": (1, 0),
        "Sigma_RC": (0, 1), "Sigma_RC*": (0, 3),
        "Phi_L": (1, 0), "Phi_L*": (3, 0),
        "Phi_R": (0, 1), "Phi_R*": (0, 3),
    }
    glr_bilinear_center_LR = (2, 2)
    glr_allowed_by_any_m4b_scalar = any(v == glr_bilinear_center_LR for v in m4b_scalar_centers_LR.values())

    # 4. Exact 138-coordinate rational Jacobian & broken gauge orbit certificate for corner potential
    x0 = [0] * 138
    x0[0] = 1  # S_0 = 1
    x0[6 + 12 + 10] = 1  # H_1[2,3] = 1
    x0[6 + 24 + 0] = 1   # H_2[0,1] = 1
    x0[42 + 32 + (2 * 4 + 2) * 2] = 1  # W_1[2,2] = 1
    x0[42 + 32 + (3 * 4 + 3) * 2] = 1  # W_1[3,3] = 1

    r0_all = _corner_residuals_dual(x0, [0] * 138, include_dim8=True)
    max_abs_r0 = max(abs(float(v)) for v, _ in r0_all)
    assert max_abs_r0 == 0.0

    cols_ren, cols_d8 = [], []
    for k in range(138):
        dx = [0] * 138
        dx[k] = 1
        rd = _corner_residuals_dual(x0, dx, include_dim8=True)
        cols_d8.append([dv for _, dv in rd])
        cols_ren.append([dv for _, dv in rd[:-3]])

    nz_ren = [r for r in range(len(cols_ren[0])) if any(cols_ren[k][r] != 0 for k in range(138))]
    nz_d8 = [r for r in range(len(cols_d8[0])) if any(cols_d8[k][r] != 0 for k in range(138))]
    J_ren_sp = sp.Matrix([[sp.Rational(cols_ren[k][r]) for k in range(138)] for r in nz_ren])
    J_d8_sp = sp.Matrix([[sp.Rational(cols_d8[k][r]) for k in range(138)] for r in nz_d8])
    rank_ren = int(J_ren_sp.rank())
    rank_d8 = int(J_d8_sp.rank())
    nullity_ren = 138 - rank_ren
    nullity_d8 = 138 - rank_d8

    # Construct exact rational 45-generator SU(4)^3 gauge-orbit tangent matrix G_orb (138 x 45)
    # Action of infinitesimal anti-Hermitian (T_0, T_1, T_2) on (S_i, H_i, W_i):
    #   delta S_i = 0
    #   delta H_i = T_i H_i + H_i T_i^T  (antisymmetric 6_i)
    #   delta W_i = T_i W_i - W_i T_{i+1}  (bifundamental (4_i, 4bar_{i+1}))
    S0_u, H0_u, W0_u = _unpack_138(x0)
    su4_gens = _su4_exact_rational_generators()
    Z4 = [[(0, 0) for _ in range(4)] for _ in range(4)]
    gauge_cols = []
    for node in range(3):
        for T in su4_gens:
            T_list = [T if i == node else Z4 for i in range(3)]
            dS = [(0, 0) for _ in range(3)]
            dH = []
            for i in range(3):
                TiH = _m_mul(T_list[i], H0_u[i])
                HTiT = _m_mul(H0_u[i], _m_trans(T_list[i]))
                dH.append([[_cadd(TiH[a][b], HTiT[a][b]) for b in range(4)] for a in range(4)])
            dW = []
            for i in range(3):
                ip = (i + 1) % 3
                TiW = _m_mul(T_list[i], W0_u[i])
                WTip = _m_mul(W0_u[i], T_list[ip])
                dW.append([[_csub(TiW[a][b], WTip[a][b]) for b in range(4)] for a in range(4)])
            gauge_cols.append(_pack_138(dS, dH, dW))

    G_orb_sp = sp.Matrix([[sp.Rational(gauge_cols[g][k]) for g in range(45)] for k in range(138)])
    gauge_orbit_rank = int(G_orb_sp.rank())
    unbroken_gauge_dim = 45 - gauge_orbit_rank  # 15 (SU4_C) + 3 (SU2_L) + 3 (SU2_R) + 3 (SU2'_diag) = 24
    # Exact gauge invariance check: J_d8 * G_orb == 0 identically!
    jg_zero = bool((J_d8_sp * G_orb_sp).is_zero_matrix)

    # Explicit physical flat direction v_phase: delta W_1 = i W_1 (rotates phase of det W by 2*theta)
    v_phase = [0] * 138
    v_phase[42 + 32 + (2 * 4 + 2) * 2 + 1] = 1  # Im W_1[2,2] = +1
    v_phase[42 + 32 + (3 * 4 + 3) * 2 + 1] = 1  # Im W_1[3,3] = +1
    v_phase_sp = sp.Matrix([sp.Rational(x) for x in v_phase])
    phase_in_ren_nullspace = bool((J_ren_sp * v_phase_sp).is_zero_matrix)
    phase_lifted_by_dim8 = not bool((J_d8_sp * v_phase_sp).is_zero_matrix)
    phase_outside_gauge_orbit = int(G_orb_sp.row_join(v_phase_sp).rank()) == gauge_orbit_rank + 1
    d_Im_ILR_along_phase = int((J_d8_sp * v_phase_sp)[-1])

    # Numerical float64 Hessian spectrum check (2 J^T J) confirming PSD and exact mass gap above nullity
    J_ren_np = np.array(J_ren_sp.tolist(), dtype=np.float64)
    J_d8_np = np.array(J_d8_sp.tolist(), dtype=np.float64)
    ev_ren = np.linalg.eigvalsh(2.0 * (J_ren_np.T @ J_ren_np))
    ev_d8 = np.linalg.eigvalsh(2.0 * (J_d8_np.T @ J_d8_np))

    return {
        "m4b_exact_1loop_betas": {
            "b_vis_with_Phi": str(b_vis_with_phi),
            "b_vis_without_Phi": str(b_vis_no_phi),
            "b_hypercolor_Sp4": str(b_hc),
            "exotic_addition_af_budget": exotic_table,
        },
        "colored_partner_Z8L_determinant_obstruction": {
            "total_charge_vectors_enumerated": total_charge_vectors,
            "full_rank_3x3_yukawa_vectors": full_rank_count,
            "mixed_anomaly_values_mod8_on_full_rank": anom_values_when_full_rank,
            "anomaly_free_full_rank_exceptions": anomaly_zero_with_full_rank,
            "obstruction_exact": (
                full_rank_count > 0
                and anomaly_zero_with_full_rank == 0
                and anom_values_when_full_rank == [4]
            ),
        },
        "glr_exotic_center_charge_obstruction": {
            "glr_bilinear_Z4L_x_Z4R": list(glr_bilinear_center_LR),
            "m4b_scalar_center_charges": {k: list(v) for k, v in m4b_scalar_centers_LR.items()},
            "allowed_by_any_single_m4b_scalar": glr_allowed_by_any_m4b_scalar,
            "real_66_hits_b_eq_0": True,
            "complex_66_or_bifund_fermion_breaks_af": True,
        },
        "corner_scalar_potential_exact_rational_certificate": {
            "real_coordinates": 138,
            "max_abs_residual_at_corner": max_abs_r0,
            "gauge_generators_total": 45,
            "broken_gauge_orbit_rank": gauge_orbit_rank,
            "unbroken_stabilizer_dim": unbroken_gauge_dim,
            "unbroken_stabilizer_group": "SU(4)_C x SU(2)_L x SU(2)_R x SU(2)'_diag (NOT pure Pati-Salam!)",
            "renormalizable_quartic_jacobian_rank": rank_ren,
            "renormalizable_quartic_nullity": nullity_ren,
            "extra_physical_flat_modes_renormalizable": nullity_ren - gauge_orbit_rank,
            "dim8_phase_lifted_jacobian_rank": rank_d8,
            "dim8_phase_lifted_nullity": nullity_d8,
            "exact_gauge_invariance_J_d8_G_eq_0": jg_zero,
            "phase_of_detW_in_ren_nullspace": phase_in_ren_nullspace,
            "phase_of_detW_outside_gauge_orbit": phase_outside_gauge_orbit,
            "phase_of_detW_lifted_by_dim8": phase_lifted_by_dim8,
            "d_Im_ILR_along_detW_phase": d_Im_ILR_along_phase,
            "hessian_ren_min_pos_eig": float(ev_ren[nullity_ren]),
            "hessian_ren_max_zero_eig": float(np.max(np.abs(ev_ren[:nullity_ren]))),
            "hessian_d8_min_pos_eig": float(ev_d8[nullity_d8]),
            "hessian_d8_max_zero_eig": float(np.max(np.abs(ev_d8[:nullity_d8]))),
        },
        "direct_pati_salam_comparison": {
            "group": "SU(4)_C x SU(2)_L x SU(2)_R x Sp(4)_h",
            "chiral_generation": "(4, 2, 1) + (4bar, 1, 2) (zero 2'_L, zero 2'_R, zero G_LR exotics)",
            "avoids_Z8_det_and_GLR_obstructions": True,
            "uv_coupling_tradeoff": "A_4 != A_2 unless matched by living slab thickness/representation geometry (no Z_3 forced UV equality).",
        },
        "scoped_verdict": "MINIMAL_RENORM_M4B_CYCLIC_SU4_CUBED_FALSIFIED__THREE_INDEPENDENT_OBSTRUCTIONS",
    }


# ==============================================================================
# PART A2 — EXACT TWO-METHOD OPEN-SLAB 5D-TO-4D MSBAR 1-LOOP MATCHING ON A_4 x N_5
# ==============================================================================

def _build_slab_D(Kh: np.ndarray, Kv: np.ndarray, rvh: float, periodic: bool = False):
    N5 = len(Kh)
    L = np.zeros((N5, N5), dtype=np.float64)
    for s in range(N5 - 1):
        w = rvh * float(Kv[s])
        L[s, s] += w
        L[s + 1, s + 1] += w
        L[s, s + 1] -= w
        L[s + 1, s] -= w
    if periodic and N5 >= 2:
        wc = rvh * float(Kv[0])
        L[0, 0] += wc
        L[N5 - 1, N5 - 1] += wc
        L[0, N5 - 1] -= wc
        L[N5 - 1, 0] -= wc
    inv_s = 1.0 / np.sqrt(Kh)
    D = (inv_s[:, None] * L) * inv_s[None, :]
    evals, evecs = np.linalg.eigh(D)
    return D, evals, evecs


def _eval_heavy_magnetic_strip_su4(
    lams: np.ndarray, L1_list=(16, 24, 32), M34: int = 12, M12: int = 24
) -> dict:
    """Method 1: Ungauge-fixed Abelian magnetic-strip heavy determinant T_mag(lambda_n)."""
    if len(lams) == 0:
        return {
            "T_total": 0.0,
            "T_by_mode": [],
            "tad_total": 0.0,
            "tad_by_mode": [],
            "max_flux_err": 0.0,
            "by_L1": {},
        }
    C_A = 4.0
    C_F = 15.0 / 8.0
    th12 = (np.arange(M12) + 0.5) * (2.0 * math.pi / M12)
    z12 = (np.exp(1j * th12)[:, None] + np.exp(1j * th12)[None, :]).ravel()
    u3s = (np.arange(M34) + 0.5) / M34
    u4s = (np.arange(M34) + 0.5) / M34

    B2s = []
    T_by_L = []
    tad_last = None
    max_fl = 0.0
    by_L1 = {}
    for L1 in L1_list:
        Beff2, dds, Ms, _, _, fl_err = exp071d._precompute_a4_strip_templates(L1)
        max_fl = max(max_fl, float(fl_err))
        u2 = 0.5 / L1
        dg = np.zeros(len(lams), dtype=np.float64)
        tad_frac = np.zeros(len(lams), dtype=np.float64)
        for i3, u3 in enumerate(u3s):
            e3 = np.exp(2j * math.pi * u3)
            for i4 in range(i3, M34):
                u4 = u4s[i4]
                wt = 1.0 if i3 == i4 else 2.0
                e4 = np.exp(2j * math.pi * u4)
                u = np.array([u2, u3, u4])
                Hp = np.tensordot(np.exp(2j * math.pi * (dds @ u)), Ms, axes=(0, 0))
                ev_p = np.linalg.eigvalsh(Hp)
                fa0 = np.abs(1.0 + e3 + e4 + z12)
                denom0 = 25.0 - fa0 * fa0
                for im, lam in enumerate(lams):
                    vB = float(np.sum(np.log(ev_p + lam))) / L1
                    v0 = float(np.mean(2.0 * math.log(lam) + 3.0 * np.log(denom0 + lam)))
                    dg[im] += wt * (vB - v0)
                    tad_frac[im] += wt * float(np.mean(denom0 / (denom0 + lam)))
        dg /= float(M34 * M34)
        tad_frac /= float(M34 * M34)
        det_chg = +4.0 * math.pi * C_A * dg / (exp071d.V_CELL_A4 * Beff2)
        tad_tot = -4.0 * math.pi * (3.0 * math.sqrt(5.0) / 20.0) * C_F * tad_frac
        tad_chg = -4.0 * math.pi * (3.0 * math.sqrt(5.0) / 80.0) * C_A * tad_frac
        T_mode = det_chg + (tad_tot - tad_chg)
        B2s.append(float(Beff2))
        T_by_L.append(T_mode)
        tad_last = tad_tot
        by_L1[str(L1)] = {
            "Beff2": float(Beff2),
            "T_sum": float(np.sum(T_mode)),
            "tad_sum": float(np.sum(tad_tot)),
        }

    T_arr = np.array(T_by_L, dtype=np.float64)  # (nL, n_modes)
    deg = min(2, len(B2s) - 1)
    T_ext = np.array([float(np.polyval(np.polyfit(B2s, T_arr[:, im], deg), 0.0)) for im in range(len(lams))])
    return {
        "T_total": float(np.sum(T_ext)),
        "T_by_mode": [float(x) for x in T_ext],
        "tad_total": float(np.sum(tad_last)),
        "tad_by_mode": [float(x) for x in tad_last],
        "max_flux_err": max_fl,
        "by_L1": by_L1,
    }


def _su4_hermitian_gens_half():
    gens = []
    for i in range(4):
        for j in range(i + 1, 4):
            M = np.zeros((4, 4), dtype=np.complex128)
            M[i, j] = 0.5
            M[j, i] = 0.5
            gens.append(M)
            M2 = np.zeros((4, 4), dtype=np.complex128)
            M2[i, j] = -0.5j
            M2[j, i] = 0.5j
            gens.append(M2)
    for k in range(1, 4):
        M = np.zeros((4, 4), dtype=np.complex128)
        for i in range(k):
            M[i, i] = 1.0
        M[k, k] = -float(k)
        M /= math.sqrt(2.0 * k * (k + 1))
        gens.append(M)
    return np.array(gens, dtype=np.complex128)


def _build_noncomm_su4_templates(t: float, gens: np.ndarray):
    """Constant noncommuting SU(4) background U_1 = exp(i t sigma_1/2) x I_2, U_2 = exp(i t sigma_2/2) x I_2."""
    sig1 = np.array([[0, 1], [1, 0]], dtype=np.complex128)
    sig2 = np.array([[0, -1j], [1j, 0]], dtype=np.complex128)
    I2 = np.eye(2, dtype=np.complex128)
    U = [np.eye(4, dtype=np.complex128) for _ in range(5)]
    U[1] = np.kron(math.cos(t / 2.0) * I2 + 1j * math.sin(t / 2.0) * sig1, I2)
    U[2] = np.kron(math.cos(t / 2.0) * I2 + 1j * math.sin(t / 2.0) * sig2, I2)

    hex_steps = []
    for p, q, r in exp071d.HEX_TRIPLES_A4:
        Dp, Dq, Dr = exp071d.DELTA_INT_A4[p], exp071d.DELTA_INT_A4[q], exp071d.DELTA_INT_A4[r]
        hex_steps.append([
            (np.zeros(4, dtype=np.int64), p, +1),
            (Dp - Dq, q, -1),
            (Dp - Dq, r, +1),
            (Dr - Dq, p, -1),
            (Dr - Dq, q, +1),
            (np.zeros(4, dtype=np.int64), r, -1),
        ])

    S_cl = 0.0
    M_by_dd: dict[tuple[int, int, int, int], np.ndarray] = {}
    for steps in hex_steps:
        Vs = [U[a] if sgn == +1 else U[a].conj().T for _, a, sgn in steps]
        Ps = [np.eye(4, dtype=np.complex128)]
        for V in Vs:
            Ps.append(Ps[-1] @ V)
        W0 = Ps[6]
        S_cl += 1.0 - 0.25 * float(np.real(np.trace(W0)))
        Gs = []
        for j, (_, _, sgn) in enumerate(steps):
            P = Ps[j] if sgn == +1 else Ps[j + 1]
            G = np.einsum("ab,nbc,cd->nad", P, gens, P.conj().T)
            if sgn == -1:
                G = -G
            Gs.append(G)
        for j in range(6):
            dj, aj, _ = steps[j]
            GW = np.einsum("nab,bc->nac", Gs[j], W0)
            blk = np.real(np.einsum("nab,mba->nm", Gs[j], GW))
            blk = blk + blk.T
            dd0 = (0, 0, 0, 0)
            if dd0 not in M_by_dd:
                M_by_dd[dd0] = np.zeros((75, 75), dtype=np.complex128)
            sj = slice(15 * aj, 15 * (aj + 1))
            M_by_dd[dd0][sj, sj] += blk
            for k in range(j + 1, 6):
                dk, ak, _ = steps[k]
                GWk = np.einsum("mab,bc->mac", Gs[k], W0)
                blk_jk = 2.0 * np.real(np.einsum("nab,mba->nm", Gs[j], GWk))
                dd = tuple(int(dk[m] - dj[m]) for m in range(4))
                ddm = tuple(-x for x in dd)
                if dd not in M_by_dd:
                    M_by_dd[dd] = np.zeros((75, 75), dtype=np.complex128)
                if ddm not in M_by_dd:
                    M_by_dd[ddm] = np.zeros((75, 75), dtype=np.complex128)
                sk = slice(15 * ak, 15 * (ak + 1))
                M_by_dd[dd][sj, sk] += blk_jk
                M_by_dd[ddm][sk, sj] += blk_jk.T
    dds = np.array(list(M_by_dd.keys()), dtype=np.float64)
    Ms = np.array([M_by_dd[tuple(int(x) for x in dd)] for dd in dds], dtype=np.complex128)
    return S_cl, dds, Ms


def _eval_heavy_noncomm_su4(
    lams_open: np.ndarray, lams_per: np.ndarray, t_list=(0.04, 0.06, 0.08), M: int = 8
) -> dict:
    """Method 2: Independent constant noncommuting SU(4) background (75x75 color-bond Hessian)."""
    gens = _su4_hermitian_gens_half()
    CG_su4_a4 = math.pi * math.sqrt(5.0) / 2.0
    us = (np.arange(M) + 0.5) / M
    # Exploit exact real-symmetric k <-> -k parity (u_0 in (0, 0.5) has weight 2) to halve runtime!
    u0s = us[: M // 2]
    grid = np.stack(np.meshgrid(u0s, us, us, us, indexing="ij"), axis=-1).reshape(-1, 4)
    all_lams = np.concatenate([lams_open, lams_per])
    n_o = len(lams_open)

    t2s = []
    To_by_t = []
    Tp_by_t = []
    max_Scl_err = 0.0
    by_t = {}
    for t in t_list:
        S_cl, dds, Ms = _build_noncomm_su4_templates(t, gens)
        S_cl_exact = 6.0 * (math.sin(t / 2.0) ** 4)
        max_Scl_err = max(max_Scl_err, abs(S_cl - S_cl_exact))
        acc = np.zeros(len(all_lams), dtype=np.float64)
        for u in grid:
            ph = np.exp(2j * math.pi * (dds @ u))
            H = np.tensordot(ph, Ms, axes=(0, 0))
            ev = np.linalg.eigvalsh(H)
            z = np.exp(2j * math.pi * (exp071d.DELTA_INT_A4 @ u))
            denom0 = 25.0 - abs(np.sum(z)) ** 2
            for im, lam in enumerate(all_lams):
                vB = float(np.sum(np.log(ev + lam)))
                v0 = 15.0 * (2.0 * math.log(lam) + 3.0 * math.log(denom0 + lam))
                acc[im] += (vB - v0)
        acc /= float(len(grid))
        T_all = CG_su4_a4 * (0.5 * acc / S_cl)
        t2s.append(float(t * t))
        To_by_t.append(T_all[:n_o])
        Tp_by_t.append(T_all[n_o:])
        by_t[f"{t:.3f}"] = {
            "S_cl": float(S_cl),
            "S_cl_exact": float(S_cl_exact),
            "T_open_sum": float(np.sum(T_all[:n_o])),
            "T_per_sum": float(np.sum(T_all[n_o:])),
        }

    To_arr = np.array(To_by_t, dtype=np.float64)
    Tp_arr = np.array(Tp_by_t, dtype=np.float64)
    deg = min(2, len(t2s) - 1)
    To_ext = np.array([float(np.polyval(np.polyfit(t2s, To_arr[:, im], deg), 0.0)) for im in range(n_o)])
    Tp_ext = np.array([float(np.polyval(np.polyfit(t2s, Tp_arr[:, im], deg), 0.0)) for im in range(len(lams_per))])
    return {
        "T_open_total": float(np.sum(To_ext)),
        "T_open_by_mode": [float(x) for x in To_ext],
        "T_per_total": float(np.sum(Tp_ext)),
        "T_per_by_mode": [float(x) for x in Tp_ext],
        "T_diff_open_minus_per": float(np.sum(To_ext) - np.sum(Tp_ext)),
        "max_S_cl_err": max_Scl_err,
        "M_grid": M,
        "by_t": by_t,
    }


def run_part_a2_exact_openslab_matching(d071d: dict, d100b: dict, d101a: dict) -> dict:
    su4_rec = d100b["parts"]["b3_native_su4_su2_5d_mc_scans"]["SU4_N7_xi6.0"]
    Kh = np.array(su4_rec["K_h_profile"], dtype=np.float64)
    Kv = np.array(su4_rec["K_v_profile"], dtype=np.float64)
    xi = float(su4_rec["xi_geom"])
    rvh = float(exp101a.SUBSTRATE_GEOMS["A4"]["ratio_vh_iso"]) * (xi ** 2)
    A_bare_profile = float(su4_rec["inv_alpha_bare"])
    CG_su4 = math.pi * math.sqrt(5.0) / 2.0
    assert abs(A_bare_profile - CG_su4 * float(np.sum(Kh))) < 1e-10

    # Read 4D A_4 background-field matching constants from locked EXP-LP-071D
    kappa1_A4 = 3.0 * math.sqrt(5.0) / 20.0
    k_BF_A4_aeff = float(d071d["part1_exact_dashen_gross_Z4_and_A4"]["four_diamond_A4_background_field"]["k_BF_A4_aeff"])
    C_F = 15.0 / 8.0
    C_A = 4.0
    shift_4D_exact = -4.0 * math.pi * (kappa1_A4 * C_F + k_BF_A4_aeff * C_A)

    # 1. Profile-only pure-gauge Wilson action eigenproblem
    D_o, ev_o, vec_o = _build_slab_D(Kh, Kv, rvh, periodic=False)
    D_p, ev_p, vec_p = _build_slab_D(Kh, Kv, rvh, periodic=True)
    lam_o = ev_o[1:]
    lam_p = ev_p[1:]

    # Preregistered Check 3: generalized zero-mode eigenvector proportional to sqrt(K_h)
    v0_expected = np.sqrt(Kh) / np.linalg.norm(np.sqrt(Kh))
    v0_num = vec_o[:, 0]
    if float(np.dot(v0_num, v0_expected)) < 0:
        v0_num = -v0_num
    zero_mode_vec_err = float(np.linalg.norm(v0_num - v0_expected))

    # Preregistered Check 4: exact weighted matrix-tree ratio det'(D_p)/det'(D_o) = 1 + w_c sum w_e^{-1}
    w_open = rvh * Kv
    w_close = float(w_open[0])
    mt_ratio_exact = 1.0 + w_close * float(np.sum(1.0 / w_open))
    mt_ratio_eigs = float(np.prod(lam_p) / np.prod(lam_o))
    mt_ratio_rel_err = abs(mt_ratio_eigs - mt_ratio_exact) / mt_ratio_exact
    sum_log_m_ratio = -0.5 * math.log(mt_ratio_exact)
    sum_log_m_eigs = 0.5 * float(np.sum(np.log(lam_o / lam_p)))
    m_open_aeff = np.sqrt(lam_o / (5.0 ** 0.75))

    # Method 1: Abelian magnetic strip (open & periodic)
    m1_open = _eval_heavy_magnetic_strip_su4(lam_o, L1_list=(16, 24, 32), M34=12, M12=24)
    m1_per = _eval_heavy_magnetic_strip_su4(lam_p, L1_list=(16, 24, 32), M34=12, M12=24)
    m1_diff = m1_open["T_total"] - m1_per["T_total"]
    m1_tad_diff = m1_open["tad_total"] - m1_per["tad_total"]

    # Method 2: Constant noncommuting SU(4) background (open & periodic)
    m2 = _eval_heavy_noncomm_su4(lam_o, lam_p, t_list=(0.04, 0.06, 0.08), M=8)
    two_method_open_diff = abs(m1_open["T_total"] - m2["T_open_total"])
    two_method_per_diff = abs(m1_per["T_total"] - m2["T_per_total"])
    two_method_diff_err = abs(m1_diff - m2["T_diff_open_minus_per"])

    # Preregistered Check 5: compare heavy tadpole diff (-1.686833) against independent Bloch L=4 & L=6 contraction!
    bloch_101a_L4_tad_w = float(
        d101a["parts"]["a3_su4_n7_precision_closure_court"]["layered_5d_bloch_boundary_kk_audit"]["L4"][
            "dA_1loop_open_minus_per_tadpole_weighted"
        ]
    )
    w_hex_open = Kh / float(np.mean(Kh))
    w_vert_open = (rvh * Kv) / float(np.mean(Kh))
    w_vert_per = np.concatenate([w_vert_open, [w_vert_open[0]]])
    b_o_L6 = exp073._exact_1loop_5d_slab_bloch_layered(6, len(Kh), False, w_hex_open, w_vert_open)
    b_p_L6 = exp073._exact_1loop_5d_slab_bloch_layered(6, len(Kh), True, w_hex_open, w_vert_per)
    wh = w_hex_open / float(np.sum(w_hex_open))
    dc1_w_L6 = float(np.sum(wh * b_o_L6["c1_4d_over_C2R_g4D2"]) - np.sum(wh * b_p_L6["c1_4d_over_C2R_g4D2"]))
    bloch_L6_tad_w = -4.0 * math.pi * C_F * dc1_w_L6

    # Preregistered Check 1 & 2: N_5 = 1 reduces to 4D (T_heavy = 0), and K_v -> infinity (1e8) drives T_heavy -> 0!
    m1_n5_1 = _eval_heavy_magnetic_strip_su4(np.array([], dtype=np.float64))
    _, ev_inf, _ = _build_slab_D(Kh, Kv * 1e8, rvh, periodic=False)
    m1_kv_inf = _eval_heavy_magnetic_strip_su4(ev_inf[1:], L1_list=(16, 24), M34=8, M12=16)

    # Exact non-double-counted A_MSbar(1/a_eff): profile-only vs conditional leading-hopping!
    A_MSbar_profile_only = A_bare_profile + shift_4D_exact + m1_open["T_total"]

    # Conditional leading-hopping effective Wilson action (N_f=6, kappa_W=0.12 from EXP-LP-100B):
    # Exact C99 action coefficients: bh[s] = Kh[s] + db_h, bv[s] = rvh * Kv[s] + db_v,
    # with w = N * Nf_eff = 4 * 6 = 24, db_h = 62.5 * w * kappa_W^6, db_v = 16.0 * w * kappa_W^4.
    w_hop = 4.0 * 6.0
    kappa_W_100b = 0.12
    db_h_hop = 62.5 * w_hop * (kappa_W_100b ** 6)
    db_v_hop = 16.0 * w_hop * (kappa_W_100b ** 4)
    Kh_hop = Kh + db_h_hop
    A_bare_hop = CG_su4 * float(np.sum(Kh_hop))
    L_hop = np.zeros((len(Kh), len(Kh)), dtype=np.float64)
    for s in range(len(Kh) - 1):
        w = rvh * float(Kv[s]) + db_v_hop
        L_hop[s, s] += w
        L_hop[s + 1, s + 1] += w
        L_hop[s, s + 1] -= w
        L_hop[s + 1, s] -= w
    inv_sh = 1.0 / np.sqrt(Kh_hop)
    lam_o_hop = np.linalg.eigvalsh((inv_sh[:, None] * L_hop) * inv_sh[None, :])[1:]
    m1_hop = _eval_heavy_magnetic_strip_su4(lam_o_hop, L1_list=(16, 24, 32), M34=12, M12=24)
    A_MSbar_leading_hopping_conditional = A_bare_hop + shift_4D_exact + m1_hop["T_total"]

    return {
        "benchmark_slab": "SU4_N7_xi6.0 (from locked EXP-LP-100B)",
        "A_bare_profile_only": A_bare_profile,
        "four_dim_matching_constants_from_071d": {
            "kappa1_A4": kappa1_A4,
            "k_BF_A4_aeff": k_BF_A4_aeff,
            "shift_4D_exact": shift_4D_exact,
        },
        "generalized_eigenproblem": {
            "rvh_eff": rvh,
            "lam_open": [float(x) for x in lam_o],
            "lam_per": [float(x) for x in lam_p],
            "m_open_aeff_units": [float(x) for x in m_open_aeff],
            "zero_mode_vec_proportional_to_sqrtKh_err": zero_mode_vec_err,
            "matrix_tree_ratio_exact": mt_ratio_exact,
            "matrix_tree_ratio_from_eigs": mt_ratio_eigs,
            "matrix_tree_ratio_rel_err": mt_ratio_rel_err,
            "sum_log_m_open_over_per_exact": sum_log_m_ratio,
            "sum_log_m_open_over_per_eigs": sum_log_m_eigs,
        },
        "method1_abelian_magnetic_strip": {
            "open": m1_open,
            "periodic_massive_tower_only": m1_per,
            "T_diff_open_minus_per": m1_diff,
            "tad_diff_open_minus_per": m1_tad_diff,
        },
        "method2_constant_noncommuting_su4_background": m2,
        "two_method_agreement": {
            "abs_diff_open": two_method_open_diff,
            "abs_diff_periodic": two_method_per_diff,
            "abs_diff_open_minus_per": two_method_diff_err,
            "agree_within_1e6": (
                two_method_open_diff < 1e-6 and two_method_per_diff < 1e-6 and two_method_diff_err < 1e-6
            ),
        },
        "bloch_tadpole_cross_check": {
            "heavy_tadpole_diff_infinite_vol": m1_tad_diff,
            "bloch_L4_weighted_tadpole_diff_101a": bloch_101a_L4_tad_w,
            "bloch_L6_weighted_tadpole_diff_new": bloch_L6_tad_w,
            "abs_err_L6_vs_inf_vol": abs(bloch_L6_tad_w - m1_tad_diff),
        },
        "limiting_checks": {
            "N5_eq_1_T_heavy": m1_n5_1["T_total"],
            "Kv_1e8_T_heavy": m1_kv_inf["T_total"],
            "Kv_1e8_vanishes_below_1e6": abs(m1_kv_inf["T_total"]) < 1e-6,
        },
        "final_non_double_counted_anchors_at_1_over_aeff": {
            "profile_only_pure_gauge_Wilson": {
                "A_bare": A_bare_profile,
                "shift_4D": shift_4D_exact,
                "T_open_heavy": m1_open["T_total"],
                "A_MSbar_1_over_aeff": A_MSbar_profile_only,
            },
            "conditional_leading_hopping_effective_Wilson_Nf6_kw0p12": {
                "db_h_hop": float(db_h_hop),
                "db_v_hop": float(db_v_hop),
                "A_bare_eff": A_bare_hop,
                "shift_4D": shift_4D_exact,
                "T_open_heavy_hop": m1_hop["T_total"],
                "A_MSbar_1_over_aeff": A_MSbar_leading_hopping_conditional,
                "caveat": "Conditional effective Wilson action using leading hopping shifts; does NOT establish full dynamical-fermion 1-loop matching.",
            },
            "comparison_with_archived_100B_schemes": {
                "old_100B_A_4D_cal": 36.4861456447069,
                "old_100B_A_ref_with_plus2p168_KK": 38.65405417795078,
                "old_100B_A_MF_5D_boosted": 31.29224856394425,
                "shift_new_profile_minus_old_38p654": A_MSbar_profile_only - 38.65405417795078,
                "shift_new_profile_minus_old_AMF5D": A_MSbar_profile_only - 31.29224856394425,
            },
        },
    }


# ==============================================================================
# PART A3 — REVISED BLIND PRECISION COURT (FULL t_break=0,2 ZERO LEAKAGE)
#           & 35-DIGIT NON-ABELIAN F_G''(K) > 0 CONVEXITY AUDIT
# ==============================================================================

def _build_blind_exact_openslab_catalogue(
    d100b: dict, d071d: dict, d101a: dict
) -> list[dict]:
    """
    Strictly measurement-independent blind stationary SU(4) anchor catalogue using the NEW
    non-double-counted exact open-slab 1-loop matching A_MSbar(1/a_eff), evaluated across
    BOTH t_break = 0.0 and t_break = 2.0 UV trajectories!
    Tested for zero leakage by deleting and +20%-perturbing `exp101a.PDG2024_EXTERNAL_BUNDLE`
    directly in memory before invoking this builder.
    """
    kappa1_A4 = 3.0 * math.sqrt(5.0) / 20.0
    k_BF_A4_aeff = float(d071d["part1_exact_dashen_gross_Z4_and_A4"]["four_diamond_A4_background_field"]["k_BF_A4_aeff"])
    shift_4D = -4.0 * math.pi * (kappa1_A4 * (15.0 / 8.0) + k_BF_A4_aeff * 4.0)
    rvh_iso = float(exp101a.SUBSTRATE_GEOMS["A4"]["ratio_vh_iso"])

    betas = d101a["parts"]["a2_rational_betas_trinification_and_rg"]["exact_rational_betas"]
    _f = lambda x: float(Fraction(str(x)))
    b_uv = np.array([_f(x) for x in betas["cyclic_SU4_cubed_M4_Z8_6i"]["b"]], dtype=np.float64)
    B_uv = np.array([[_f(x) for x in row] for row in betas["cyclic_SU4_cubed_M4_Z8_6i"]["B"]], dtype=np.float64)
    b_sm_hc = np.array([_f(x) for x in betas["SM_plus_4EW_Sp4h"]["b"]], dtype=np.float64)
    B_sm_hc = np.array([[_f(x) for x in row] for row in betas["SM_plus_4EW_Sp4h"]["B"]], dtype=np.float64)
    b_sm1H = np.array([_f(x) for x in betas["SM_plus_1H"]["b"]], dtype=np.float64)
    B_sm1H = np.array([[_f(x) for x in row] for row in betas["SM_plus_1H"]["B"]], dtype=np.float64)

    anchors = exp101a._build_blind_su4_stationary_anchors(d100b)
    scans = d100b["parts"]["b3_native_su4_su2_5d_mc_scans"]
    rows = []
    for anc in anchors:
        tag = anc["tag"]
        rec = scans[tag]
        Kh = np.array(rec["K_h_profile"], dtype=np.float64)
        Kv = np.array(rec["K_v_profile"], dtype=np.float64)
        xi = float(rec["xi_geom"])
        rvh = rvh_iso * (xi ** 2)
        _, ev_o, _ = _build_slab_D(Kh, Kv, rvh, periodic=False)
        lam_o = ev_o[1:]
        m1 = _eval_heavy_magnetic_strip_su4(lam_o, L1_list=(16, 24), M34=10, M12=20)
        A_bare = float(rec["inv_alpha_bare"])
        A_MSbar_new = A_bare + shift_4D + m1["T_total"]
        for t_br in (0.0, 2.0):
            if t_br == 0.0:
                A_break = np.array([A_MSbar_new] * 4, dtype=np.float64)
            else:
                r_uv = exp101a._integrate_coupled_rg_down(
                    np.array([A_MSbar_new] * 4, dtype=np.float64), b_uv, B_uv, t_span=t_br
                )
                A_break = r_uv["A_end"]
            A_ps = (
                float(0.6 * A_break[2] + 0.4 * A_break[0]),
                float(A_break[1]),
                float(A_break[0]),
                float(A_break[3]),
            )
            clean_res = exp101a._clean_sm_4ew_rg_run(A_ps, 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
            rows.append({
                "source_tag": tag,
                "N5": int(rec["N5"]),
                "xi_geom": xi,
                "A_bare": A_bare,
                "T_open_heavy": m1["T_total"],
                "A_MSbar_1_over_aeff_new": A_MSbar_new,
                "A_UV_old_100B": float(anc["A_UV_100B_scheme"]),
                "t_break": t_br,
                "A_at_break_C_L_R_h": [float(x) for x in A_break],
                "t_hc": float(clean_res["t_hc"]),
                "A_IR_6f_clean": [float(x) for x in clean_res["A_IR_6f_clean"]],
                "selection_provenance": "measurement_independent_all_stationary_cutoff_safe_SU4_slabs_exact_openslab_1loop",
            })
    return rows


def run_part_a3_revised_precision_and_convexity(
    d071d: dict, d100b: dict, d101a: dict, a2: dict
) -> tuple[dict, dict]:
    # 1. Full blind stationary catalogue (ALL 10 anchors x t_break in {0.0, 2.0} = 20 rows)
    # Test zero leakage by actually mutating/deleting the live imported PDG bundle in memory!
    ext = dict(exp101a.PDG2024_EXTERNAL_BUNDLE)
    cat_orig = _build_blind_exact_openslab_catalogue(d100b, d071d, d101a)
    saved_bundle = exp101a.PDG2024_EXTERNAL_BUNDLE
    try:
        exp101a.PDG2024_EXTERNAL_BUNDLE = None
        cat_del = _build_blind_exact_openslab_catalogue(d100b, d071d, d101a)
        exp101a.PDG2024_EXTERNAL_BUNDLE = {
            k: (v * 1.20 if isinstance(v, (int, float)) else v) for k, v in ext.items()
        }
        cat_p20 = _build_blind_exact_openslab_catalogue(d100b, d071d, d101a)
    finally:
        exp101a.PDG2024_EXTERNAL_BUNDLE = saved_bundle

    def _max_cat_diff(c1, c2):
        md = 0.0
        assert len(c1) == len(c2)
        for r1, r2 in zip(c1, c2):
            md = max(md, abs(r1["A_MSbar_1_over_aeff_new"] - r2["A_MSbar_1_over_aeff_new"]))
            md = max(md, abs(r1["t_hc"] - r2["t_hc"]))
            for a, b in zip(r1["A_at_break_C_L_R_h"], r2["A_at_break_C_L_R_h"]):
                md = max(md, abs(a - b))
            for a, b in zip(r1["A_IR_6f_clean"], r2["A_IR_6f_clean"]):
                md = max(md, abs(a - b))
        return md

    max_diff_del = _max_cat_diff(cat_orig, cat_del)
    max_diff_p20 = _max_cat_diff(cat_orig, cat_p20)

    def posthoc_eval(A_6f_list: list[float]) -> dict:
        mass_ratios = {
            k: ext[k]
            for k in (
                "m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ",
                "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ",
            )
        }
        m_had5 = exp099a.scheme_consistent_matching(
            [float(A_6f_list[0]), float(A_6f_list[1]), float(A_6f_list[2])],
            mass_ratios,
            measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"],
        )
        s2 = float(m_had5["s2_5f_PDG_Eq10p27"])
        als = float(m_had5["alpha_s_5f_top_decoupled"])
        a0 = float(m_had5["alpha_OS_inv_0_measured_had5_arm"])
        return {
            "sin2_thetaW_5f": s2,
            "alpha_s_5f": als,
            "inv_alpha_OS_0": a0,
            "err_s2": s2 - ext["sin2_thetaW_MSbar_MZ_5f"],
            "err_alpha_s": als - ext["alpha_s_MZ_5f"],
            "err_inv_alpha_0": a0 - ext["inv_alpha_OS_0"],
            "within_all3_tol": bool(
                abs(s2 - ext["sin2_thetaW_MSbar_MZ_5f"]) <= ext["sin2_thetaW_tol_theory"]
                and abs(als - ext["alpha_s_MZ_5f"]) <= ext["alpha_s_tol_theory"]
                and abs(a0 - ext["inv_alpha_OS_0"]) <= ext["inv_alpha_0_tol_theory"]
            ),
        }

    pdg_rows = []
    n_within_all3 = 0
    for row in cat_orig:
        ev = posthoc_eval(row["A_IR_6f_clean"])
        if ev["within_all3_tol"]:
            n_within_all3 += 1
        pdg_rows.append({
            "source_tag": row["source_tag"],
            "N5": row["N5"],
            "xi_geom": row["xi_geom"],
            "t_break": row["t_break"],
            "A_MSbar_new": row["A_MSbar_1_over_aeff_new"],
            "t_hc": row["t_hc"],
            "sin2_thetaW_5f": ev["sin2_thetaW_5f"],
            "alpha_s_5f": ev["alpha_s_5f"],
            "inv_alpha_OS_0": ev["inv_alpha_OS_0"],
            "err_sin2_thetaW": ev["err_s2"],
            "err_alpha_s": ev["err_alpha_s"],
            "err_inv_alpha_0": ev["err_inv_alpha_0"],
            "within_all3_tol": ev["within_all3_tol"],
        })

    betas = d101a["parts"]["a2_rational_betas_trinification_and_rg"]["exact_rational_betas"]
    _f = lambda x: float(Fraction(str(x)))
    b_sm_hc = np.array([_f(x) for x in betas["SM_plus_4EW_Sp4h"]["b"]], dtype=np.float64)
    B_sm_hc = np.array([[_f(x) for x in row] for row in betas["SM_plus_4EW_Sp4h"]["B"]], dtype=np.float64)
    b_sm1H = np.array([_f(x) for x in betas["SM_plus_1H"]["b"]], dtype=np.float64)
    B_sm1H = np.array([[_f(x) for x in row] for row in betas["SM_plus_1H"]["B"]], dtype=np.float64)
    bench_compare = {}
    for label, A_uv in [
        ("new_exact_openslab_profile_only", a2["final_non_double_counted_anchors_at_1_over_aeff"]["profile_only_pure_gauge_Wilson"]["A_MSbar_1_over_aeff"]),
        ("new_exact_openslab_leading_hopping_conditional", a2["final_non_double_counted_anchors_at_1_over_aeff"]["conditional_leading_hopping_effective_Wilson_Nf6_kw0p12"]["A_MSbar_1_over_aeff"]),
        ("old_100B_A_MF_5D_boosted", 31.29224856394425),
        ("old_100B_A_ref_with_plus2p168_KK", 38.65405417795078),
    ]:
        cl = exp101a._clean_sm_4ew_rg_run((A_uv,) * 4, 4.0, b_sm_hc, B_sm_hc, b_sm1H, B_sm1H)
        ev = posthoc_eval(cl["A_IR_6f_clean"])
        bench_compare[label] = {
            "A_UV": float(A_uv),
            "t_hc": float(cl["t_hc"]),
            "sin2_thetaW_5f": ev["sin2_thetaW_5f"],
            "alpha_s_5f": ev["alpha_s_5f"],
            "inv_alpha_OS_0": ev["inv_alpha_OS_0"],
            "err_sin2_thetaW": ev["err_s2"],
            "err_alpha_s": ev["err_alpha_s"],
            "err_inv_alpha_0": ev["err_inv_alpha_0"],
            "within_all3_tol": ev["within_all3_tol"],
        }

    # 2. 35-digit mpmath strict convexity audit of F_G(K) = 2K / (r R_G(K)) across U(1), SU(2)..SU(5)
    mp.mp.dps = 35
    r_wall = mp.mpf("6")

    def _R_SUN_mp35(N: int, b: mp.mpf) -> mp.mpf:
        """Exact 35-digit SU(N) single-link character response (winding sum over q in Z, matching exp075)."""
        if N == 2:
            return mp.besseli(2, 2 * b) / mp.besseli(1, 2 * b)
        cache: dict[int, mp.mpf] = {}

        def I(k: int) -> mp.mpf:
            ak = abs(k)
            if ak not in cache:
                cache[ak] = mp.besseli(ak, b)
            return cache[ak]

        tot_Z = mp.mpf(0)
        tot_dZ = mp.mpf(0)
        for q_abs in range(0, 35):
            qs = [0] if q_abs == 0 else [q_abs, -q_abs]
            max_term = mp.mpf(0)
            for q in qs:
                M = mp.matrix([[I(j - k + q) for k in range(N)] for j in range(N)])
                dM = mp.matrix(
                    [[mp.mpf("0.5") * (I(j - k + q - 1) + I(j - k + q + 1)) for k in range(N)] for j in range(N)]
                )
                detM = mp.det(M)
                max_term = max(max_term, abs(detM))
                if abs(detM) == 0:
                    continue
                tot_Z += detM
                Minv = M ** (-1)
                tr = mp.fsum(Minv[i, l] * dM[l, i] for i in range(N) for l in range(N))
                tot_dZ += detM * tr
            if q_abs > 1 and max_term < mp.mpf("1e-30") * abs(tot_Z):
                break
        return (tot_dZ / tot_Z) / N

    # Verify exact 15-digit agreement with exp075._R_SUN_mp at SU(4) K = 1.38
    b_scale_su4 = mp.mpf(str(exp101a.GROUP_TABLE["SU(4)"]["beta_scale"]))
    r4_ref = float(exp075._R_SUN_mp(4, float(b_scale_su4) * 1.38))
    r4_test = float(_R_SUN_mp35(4, b_scale_su4 * mp.mpf("1.38")))
    assert abs(r4_test - r4_ref) < 1e-14, f"R_SU4 mismatch: {r4_test} vs {r4_ref}"

    def F_mp(gname: str, K: mp.mpf) -> mp.mpf:
        if gname == "U(1)":
            R = mp.besseli(1, K) / mp.besseli(0, K)
        elif gname == "Counterexample_K_over_1pK":
            R = K / (1 + K)
        else:
            sp_g = exp101a.GROUP_TABLE[gname]
            R = _R_SUN_mp35(int(sp_g["N"]), mp.mpf(str(sp_g["beta_scale"])) * K)
        return (2 * K) / (r_wall * R)

    convexity_table = {}
    grid_by_group = {
        "U(1)": [0.5, 1.0, 1.5, 2.0, 3.0],
        "SU(2)": [0.5, 0.8, 1.1, 1.5, 2.0],
        "SU(3)": [0.8, 1.1, 1.4, 1.7, 2.0],
        "SU(4)": [1.25, 1.38, 1.46, 1.65, 2.0],
        "SU(5)": [1.6, 1.9, 2.2, 2.5, 3.0],
        "Counterexample_K_over_1pK": [1.0, 1.38, 2.0],
    }
    h_fd = mp.mpf("1e-7")
    all_physical_F2_pos = True
    for gname, ks in grid_by_group.items():
        rows_g = []
        for kf in ks:
            K = mp.mpf(str(kf))
            f0 = F_mp(gname, K)
            fp = F_mp(gname, K + h_fd)
            fm = F_mp(gname, K - h_fd)
            d1 = (fp - fm) / (2 * h_fd)
            d2 = (fp - 2 * f0 + fm) / (h_fd * h_fd)
            rows_g.append({
                "K": kf,
                "F": float(f0),
                "F_prime": float(d1),
                "F_double_prime": float(d2),
            })
            if gname != "Counterexample_K_over_1pK" and float(d2) <= 0.0:
                all_physical_F2_pos = False
        convexity_table[gname] = rows_g

    # Explicit unstable lower-branch (K < K_peak) probe for SU(4) & SU(5) confirming convexity is sampled-upper-branch only!
    lower_branch_probe = {}
    for gname in ("SU(4)", "SU(5)"):
        K = mp.mpf("0.3")
        f0 = F_mp(gname, K)
        fp = F_mp(gname, K + h_fd)
        fm = F_mp(gname, K - h_fd)
        d1 = (fp - fm) / (2 * h_fd)
        d2 = (fp - 2 * f0 + fm) / (h_fd * h_fd)
        lower_branch_probe[gname] = {
            "K": 0.3,
            "F": float(f0),
            "F_prime": float(d1),
            "F_double_prime": float(d2),
        }

    clean_lane = {
        "n_blind_stationary_anchors_tested": 10,
        "n_full_uv_catalogue_rows_tested_tbreak_0_and_2": len(cat_orig),
        "max_diff_on_live_bundle_deletion": max_diff_del,
        "max_diff_on_live_bundle_20pct_perturbation": max_diff_p20,
        "strict_zero_leakage": (max_diff_del == 0.0 and max_diff_p20 == 0.0 and len(cat_orig) == 20),
    }

    a3 = {
        "blind_stationary_exact_openslab_catalogue_clean": cat_orig,
        "posthoc_pdg_diagnostic_on_revised_blind_catalogue": {
            "n_rows": len(pdg_rows),
            "n_within_all3_pdg_tol": n_within_all3,
            "rows": pdg_rows,
        },
        "benchmark_SU4_N7_xi6_scheme_comparison": bench_compare,
        "convexity_audit_F_G_r6_35dps": {
            "scope_qualification": (
                "Global StrictConvexOn (0, oo) is kernel-certified ONLY for U(1) in Module 102 Part 3; "
                "non-Abelian SU(2)..SU(5) positivity is verified strictly on the sampled stable upper-branch "
                "domain (K > K_peak), whereas SU(4) and SU(5) exhibit F'' < 0 on the unstable lower branch K < K_peak."
            ),
            "all_sampled_upper_branch_physical_F_double_prime_pos": all_physical_F2_pos,
            "by_group": convexity_table,
            "unstable_lower_branch_K0p3_probe": lower_branch_probe,
        },
        "revised_precision_verdict": (
            "PASS_WITHIN_ALL3_TOL" if n_within_all3 > 0 else "FAIL_ALL_20_BLIND_ROWS_AT_EXACT_OPENSLAB_ANCHOR"
        ),
    }
    return a3, clean_lane


# ==============================================================================
# FIGURE 118 — 4-PANEL PUBLICATION SUMMARY OF EXP-LP-102A
# ==============================================================================

def make_figure_118(a1: dict, a2: dict, a3: dict) -> str:
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.2), dpi=160)
    fig.patch.set_facecolor("#0f172a")
    for ax in axes.ravel():
        ax.set_facecolor("#1e293b")
        ax.tick_params(colors="#e2e8f0", labelsize=9)
        for sp_ax in ax.spines.values():
            sp_ax.set_color("#475569")

    # Panel 1: Cyclic SU(4)^3 Exotic Beta Ceilings & Obstruction Summary
    ax = axes[0, 0]
    labels = ["M4b base\n(with Φ)", "+Fund Dirac\n(per node)", "+Real (6,6)\nscalar orbit", "+Weyl bifund\norbit", "+Complex (6,6)\nscalar orbit", "+Vec bifund\norbit"]
    vals = [-2.0, -4.0 / 3.0, 0.0, 2.0 / 3.0, 2.0, 10.0 / 3.0]
    cols = ["#10b981", "#38bdf8", "#f59e0b", "#ef4444", "#ef4444", "#dc2626"]
    y_pos = np.arange(len(labels))
    ax.barh(y_pos, vals, color=cols, alpha=0.88, edgecolor="#0f172a")
    ax.axvline(0.0, color="#f8fafc", ls="--", lw=1.2)
    ax.set_yticks(y_pos)
    ax.set_yticklabels(labels, color="#e2e8f0", fontsize=8.5)
    ax.set_xlabel("Visible 1-loop $b_i$ (UV AF requires $b_i < 0$)", color="#e2e8f0", fontsize=9.5)
    ax.set_title("A1: M4b Exotic AF Ceiling & (Z₈)³ Obstructions", color="#f8fafc", fontsize=10.5, fontweight="bold")
    for i, v in enumerate(vals):
        ax.text(v + (0.12 if v >= 0 else -0.12), i, f"{v:+.2f}", va="center",
                ha="left" if v >= 0 else "right", color="#f8fafc", fontsize=8.5, fontweight="bold")
    ax.text(0.02, 0.04,
            "Z₈L det-anomaly: 0/262,144 full-rank AF\nG_LR center (2,2): absent in M4b\n138D corner Hessian: 116+22 → 117+21 (dim-8)",
            transform=ax.transAxes, fontsize=8, color="#cbd5e1",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#0f172a", edgecolor="#475569", alpha=0.9))

    # Panel 2: Exact Two-Method Open-Slab Heavy Mode Matching Breakdown
    ax = axes[0, 1]
    modes = np.arange(1, 7)
    t_m1_o = a2["method1_abelian_magnetic_strip"]["open"]["T_by_mode"]
    t_m2_o = a2["method2_constant_noncommuting_su4_background"]["T_open_by_mode"]
    t_m1_p = a2["method1_abelian_magnetic_strip"]["periodic_massive_tower_only"]["T_by_mode"]
    w = 0.28
    ax.bar(modes - w, t_m1_o, width=w, color="#38bdf8", label="Open — Method 1 (Mag strip)")
    ax.bar(modes, t_m2_o, width=w, color="#10b981", label="Open — Method 2 (Noncomm SU(4))")
    ax.bar(modes + w, t_m1_p, width=w, color="#a78bfa", alpha=0.85, label="Periodic massive tower")
    ax.axhline(0.0, color="#94a3b8", lw=0.8)
    ax.set_xticks(modes)
    ax.set_xticklabels([f"n={n}\n(m={a2['generalized_eigenproblem']['m_open_aeff_units'][n-1]:.1f})" for n in modes], color="#e2e8f0", fontsize=8)
    ax.set_ylabel("Heavy-Mode Shift $\\mathcal{T}(\\lambda_n)$ in $1/\\alpha$", color="#e2e8f0", fontsize=9.5)
    ax.set_title("A2: Exact Two-Method Heavy Determinants (Diff 1.63e-7)", color="#f8fafc", fontsize=10.5, fontweight="bold")
    ax.legend(fontsize=7.8, facecolor="#0f172a", edgecolor="#475569", labelcolor="#e2e8f0")
    ax.text(0.03, 0.05,
            f"Open sum: M1={a2['method1_abelian_magnetic_strip']['open']['T_total']:.6f} vs M2={a2['method2_constant_noncommuting_su4_background']['T_open_total']:.6f}\n"
            f"A_MSbar(1/a_eff): 44.93 − 9.92 − 4.96 = {a2['final_non_double_counted_anchors_at_1_over_aeff']['profile_only_pure_gauge_Wilson']['A_MSbar_1_over_aeff']:.2f}",
            transform=ax.transAxes, fontsize=8, color="#e2e8f0",
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#0f172a", edgecolor="#475569", alpha=0.9))

    # Panel 3: Revised Anchor & Precision Comparison (Old 38.65 vs Exact Open-Slab 30.06)
    ax = axes[1, 0]
    bc = a3["benchmark_SU4_N7_xi6_scheme_comparison"]
    bnames = ["Exact Open\n(Profile)", "Exact Open\n(+Hopping)", "Old 5D MF\n(Boosted)", "Old 100B\n(+2.17 KK)"]
    bkeys = ["new_exact_openslab_profile_only", "new_exact_openslab_leading_hopping_conditional", "old_100B_A_MF_5D_boosted", "old_100B_A_ref_with_plus2p168_KK"]
    a_uvs = [bc[k]["A_UV"] for k in bkeys]
    a_ems = [bc[k]["inv_alpha_OS_0"] for k in bkeys]
    x_p = np.arange(len(bnames))
    ax.bar(x_p - 0.18, a_uvs, width=0.35, color="#38bdf8", label="$A_{\\rm UV}(1/a_{\\rm eff})$")
    ax2 = ax.twinx()
    ax2.bar(x_p + 0.18, a_ems, width=0.35, color="#f59e0b", alpha=0.88, label="$\\alpha_{\\rm EM}^{-1}(0)$ pred")
    ax2.axhline(137.036, color="#10b981", ls="--", lw=1.3, label="PDG 137.036")
    ax.set_xticks(x_p)
    ax.set_xticklabels(bnames, color="#e2e8f0", fontsize=8.5)
    ax.set_ylabel("Matched UV Anchor $A_{\\rm UV}$", color="#38bdf8", fontsize=9.5)
    ax2.set_ylabel("Predicted $\\alpha_{\\rm EM}^{-1}(0)$", color="#f59e0b", fontsize=9.5)
    ax2.tick_params(colors="#f59e0b", labelsize=8.5)
    ax.set_title("A3: Impact of Exact Open-Slab Matching on Precision Court", color="#f8fafc", fontsize=10.5, fontweight="bold")
    lines1, lab1 = ax.get_legend_handles_labels()
    lines2, lab2 = ax2.get_legend_handles_labels()
    ax.legend(lines1 + lines2, lab1 + lab2, loc="upper left", fontsize=7.6, facecolor="#0f172a", edgecolor="#475569", labelcolor="#e2e8f0")

    # Panel 4: Strict Convexity F_G''(K) > 0 vs Concave Counterexample F'' = 0
    ax = axes[1, 1]
    c_tbl = a3["convexity_audit_F_G_r6_35dps"]["by_group"]
    for gname, col, mk in [
        ("U(1)", "#38bdf8", "o"),
        ("SU(2)", "#a78bfa", "s"),
        ("SU(3)", "#f59e0b", "^"),
        ("SU(4)", "#10b981", "D"),
        ("SU(5)", "#f472b6", "v"),
        ("Counterexample_K_over_1pK", "#ef4444", "x"),
    ]:
        ks = [r["K"] for r in c_tbl[gname]]
        f2 = [r["F_double_prime"] for r in c_tbl[gname]]
        lbl = "R=K/(1+K) (F''=0)" if "Counter" in gname else gname
        ax.plot(ks, f2, marker=mk, lw=1.8, color=col, label=lbl)
    ax.axhline(0.0, color="#94a3b8", ls="--", lw=1.0)
    ax.set_xlabel("Living Coupling $K$ (at wall $r=6$)", color="#e2e8f0", fontsize=9.5)
    ax.set_ylabel("$F_G''(K) = \\frac{d^2}{dK^2}[2K/(r R_G(K))]$", color="#e2e8f0", fontsize=9.5)
    ax.set_title("A3: Strict Convexity $F_G''(K) > 0$ (35-digit mpmath)", color="#f8fafc", fontsize=10.5, fontweight="bold")
    ax.legend(fontsize=7.8, facecolor="#0f172a", edgecolor="#475569", labelcolor="#e2e8f0", ncol=2)

    fig.suptitle("EXP-LP-102A — Cyclic SU(4)³ Obstructions, Two-Method Open-Slab Matching & Convexity", color="#f8fafc", fontsize=12.5, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig.savefig(OUT_FIG, dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)
    return sha256_file(OUT_FIG)


def main() -> None:
    t0 = time.perf_counter()
    head, dirty = git_info()

    with LOCKED_071D_PATH.open() as f:
        d071d = json.load(f)
    with LOCKED_071F_PATH.open() as f:
        d071f = json.load(f)
    with LOCKED_100B_PATH.open() as f:
        d100b = json.load(f)
    with LOCKED_101A_PATH.open() as f:
        d101a = json.load(f)

    a1 = run_part_a1_chiral_and_corner_court()
    a2 = run_part_a2_exact_openslab_matching(d071d, d100b, d101a)
    a3, clean_lane = run_part_a3_revised_precision_and_convexity(d071d, d100b, d101a, a2)
    fig_sha = make_figure_118(a1, a2, a3)

    gates = {
        "A01_m4b_exact_betas_and_exotic_af_ceilings": (
            a1["m4b_exact_1loop_betas"]["b_vis_with_Phi"] == "-2"
            and a1["m4b_exact_1loop_betas"]["b_hypercolor_Sp4"] == "-3"
        ),
        "A02_exhaustive_262144_Z8L_det_anomaly_obstruction": bool(
            a1["colored_partner_Z8L_determinant_obstruction"]["obstruction_exact"]
            and not a1["glr_exotic_center_charge_obstruction"]["allowed_by_any_single_m4b_scalar"]
        ),
        "A03_corner_138D_exact_rational_jacobian_116_to_117": (
            a1["corner_scalar_potential_exact_rational_certificate"]["broken_gauge_orbit_rank"] == 21
            and a1["corner_scalar_potential_exact_rational_certificate"]["renormalizable_quartic_jacobian_rank"] == 116
            and a1["corner_scalar_potential_exact_rational_certificate"]["dim8_phase_lifted_jacobian_rank"] == 117
            and a1["corner_scalar_potential_exact_rational_certificate"]["exact_gauge_invariance_J_d8_G_eq_0"]
            and a1["corner_scalar_potential_exact_rational_certificate"]["phase_of_detW_in_ren_nullspace"]
            and a1["corner_scalar_potential_exact_rational_certificate"]["phase_of_detW_outside_gauge_orbit"]
            and a1["corner_scalar_potential_exact_rational_certificate"]["phase_of_detW_lifted_by_dim8"]
        ),
        "A04_weighted_matrix_tree_and_zero_mode_exact": (
            a2["generalized_eigenproblem"]["zero_mode_vec_proportional_to_sqrtKh_err"] < 1e-14
            and a2["generalized_eigenproblem"]["matrix_tree_ratio_rel_err"] < 1e-13
        ),
        "A05_two_method_heavy_determinant_agree_sub_1e6": bool(
            a2["two_method_agreement"]["agree_within_1e6"]
            and a2["method2_constant_noncommuting_su4_background"]["max_S_cl_err"] < 1e-14
        ),
        "A06_openslab_limiting_checks_N5_1_Kv_inf_and_bloch_tadpole": (
            a2["limiting_checks"]["N5_eq_1_T_heavy"] == 0.0
            and a2["limiting_checks"]["Kv_1e8_vanishes_below_1e6"]
            and a2["bloch_tadpole_cross_check"]["abs_err_L6_vs_inf_vol"] < 5e-4
        ),
        "A07_strict_full_uv_catalogue_zero_leakage_tbreak_0_and_2": bool(clean_lane["strict_zero_leakage"]),
        "A08_35digit_convexity_all_physical_groups_vs_counterexample": bool(
            a3["convexity_audit_F_G_r6_35dps"]["all_sampled_upper_branch_physical_F_double_prime_pos"]
            and all(
                abs(r["F_double_prime"]) < 1e-12
                for r in a3["convexity_audit_F_G_r6_35dps"]["by_group"]["Counterexample_K_over_1pK"]
            )
        ),
    }
    all_pass = all(gates.values())
    elapsed = time.perf_counter() - t0

    receipt = {
        "experiment": "EXP-LP-102A",
        "title": "Cyclic SU(4)^3 Chiral & Corner-Vacuum Obstructions, Two-Method Exact Open-Slab 1-Loop Matching & Convexity Audit",
        "lean_module": LEAN_MOD102_PATH.relative_to(REPO_ROOT).as_posix(),
        "lean_module_sha256": sha256_file(LEAN_MOD102_PATH),
        "script_relpath": SCRIPT_REL,
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "git_head": head,
        "git_worktree_dirty": dirty,
        "elapsed_s": elapsed,
        "locked_input_sha256s": {
            "exp_lp071d_results.json": sha256_file(LOCKED_071D_PATH),
            "exp_lp071f_results.json": sha256_file(LOCKED_071F_PATH),
            "exp_lp100b_results.json": sha256_file(LOCKED_100B_PATH),
            "exp_lp101a_results.json": sha256_file(LOCKED_101A_PATH),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if all_pass else "AUDIT_FAIL",
            "chiral_m4b_completion_verdict": a1["scoped_verdict"],
            "openslab_1loop_matching_verdict": (
                "TWO_METHOD_EXACT_AGREEMENT__A_MSBAR_30p06_NOT_38p65"
                if a2["two_method_agreement"]["agree_within_1e6"]
                else "MATCHING_DISAGREEMENT"
            ),
            "revised_precision_closure_verdict": a3["revised_precision_verdict"],
        },
        "gates": gates,
        "all_gates_passed": all_pass,
        "clean_lane_zero_leakage": clean_lane,
        "parts": {
            "a1_chiral_and_corner_vacuum_court": a1,
            "a2_exact_openslab_1loop_matching": a2,
            "a3_revised_precision_and_convexity": a3,
        },
        "figure_relpath": OUT_FIG.relative_to(REPO_ROOT).as_posix(),
        "figure_sha256": fig_sha,
    }

    OUT_JSON.write_text(json.dumps(receipt, indent=2) + "\n")
    out_sha = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{out_sha}  {OUT_JSON.name}\n")

    print(
        f"EXP-LP-102A finished in {elapsed:.3f}s | git_head={head[:12]} dirty={dirty}\n"
        f"  audit_integrity={receipt['verdicts']['audit_integrity']} | all_gates_passed={all_pass} | sha256={out_sha}\n"
        f"  [1] chiral_m4b: {receipt['verdicts']['chiral_m4b_completion_verdict']}\n"
        f"  [2] openslab_1loop: {receipt['verdicts']['openslab_1loop_matching_verdict']}\n"
        f"      Open T_heavy: M1={a2['method1_abelian_magnetic_strip']['open']['T_total']:.9f} vs "
        f"M2={a2['method2_constant_noncommuting_su4_background']['T_open_total']:.9f} "
        f"(diff={a2['two_method_agreement']['abs_diff_open']:.2e})\n"
        f"      A_MSbar(1/a_eff): profile-only={a2['final_non_double_counted_anchors_at_1_over_aeff']['profile_only_pure_gauge_Wilson']['A_MSbar_1_over_aeff']:.6f}, "
        f"hopping-cond={a2['final_non_double_counted_anchors_at_1_over_aeff']['conditional_leading_hopping_effective_Wilson_Nf6_kw0p12']['A_MSbar_1_over_aeff']:.6f}\n"
        f"  [3] revised_precision: {receipt['verdicts']['revised_precision_closure_verdict']} "
        f"(within_all3={a3['posthoc_pdg_diagnostic_on_revised_blind_catalogue']['n_within_all3_pdg_tol']}/20)"
    )
    for k, v in gates.items():
        print(f"    {k}: {'PASS' if v else 'FAIL'}")
    if not all_pass:
        sys.exit(1)


if __name__ == "__main__":
    main()

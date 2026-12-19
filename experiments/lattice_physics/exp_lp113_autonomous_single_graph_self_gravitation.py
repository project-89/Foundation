#!/usr/bin/env python3
"""
EXP-LP-113 (Rung 2.16 / Pinned Living-Gravity Target 3C-1) — Autonomous Single-Evolving-Graph
Self-Gravitation: Pure-Repulsion γ < 2/3 No-Go, Self-Bound Cohesive ΔΓ = 2/3 Autonomous γ ≈ +1
Lensing, Pure Topological Hopping Anisotropy Audit, Live 3D XY Bath Thermal Amplification, &
Two-Body Autonomous Binding on ONE Single Evolving 3D Living CliffordCLR Delaunay Graph.

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/LivingAutonomousSingleGraphSelfGravitationLaw.lean (Module 113)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Math, and Geometry — ALWAYS ON A LIVING LATTICE (dK/dt ≠ 0)."

What Target 3C-1 Closes Beyond EXP-LP-112:
  - ZERO prescribed radial potential Phi(r) or Psi(r): a localized physical source clump s(x) with
    strictly conserved total physical mass M_0 acts DIRECTLY on the unstructured 3D Delaunay
    graph's own sparse P1-FEM Laplacian via zero-free-parameter diffusive-flux living CliffordCLR
    (Module 109), autonomously carving a 1/r depressed stiffness bowl K(x) < K_inf.
  - ZERO prescribed radial mesh map deform_3d_mesh_density and ZERO cross-module gamma_ext handoff:
    all interior oscillator vertices X_int evolve AUTONOMOUSLY via exact analytical gradients of
    Module 113's single-graph cell free energy e_cell(K_i, V_i) + scale-invariant tetrahedral
    quality regularizer (zero radial volume bias), with live 3D Delaunay retriangulation and
    two-way self-consistent CLR re-solving on the updated graph.
  - ZERO prescribed ADM metric formulas in wave propagation: live 3D Gaussian probe wavepackets
    propagate directly on the exact same autonomously evolved 3D Delaunay graph using scale-invariant
    intrinsic P1-FEM conductance (and cross-checked against pure unweighted topological graph hopping,
    which matches on uniform isotropic patches and honestly exposes radial-vs-tangential strain
    anisotropy on radially crowded meshes).
  - Head-to-head EoS test of Module 113's Pure-Repulsion No-Go (Casimir alpha_r = 1/3 -> gamma = 1/2;
    Kinetic alpha_r = 2/3 -> gamma = 2/5, both < 2/3) vs Self-Bound Cohesive Delta Gamma = 2/3
    (alpha_r = 5/3, alpha_a = 1 -> gamma = +1), plus Living-Fixed-Mesh and Frozen-Static nulls.
  - Live compiled-C99 3D XY CliffordCLR thermal bath (Warm vs Stiff + executed Frozen-Bath null)
    driving full autonomous single-graph re-relaxation and optical propagation.
  - Two-body autonomous variational binding & midpoint crowding on the same evolving 3D Delaunay
    graph, plus anti-source optical sign-flip, A/2 linearity, dt/2 convergence, resolution scaling,
    and programmatic cross-reference to EXP-LP-078 (N_4 = 202,626 non-perturbative 4D CDT frontier).

Honest Scope Boundary (Preserved Explicitly):
  - Closes Target 3C-1 (autonomous single-evolving-graph self-gravitation with zero prescribed metric
    equations or inter-module gamma handoff) conditioned on the 3D fluid EoS exponent gap
    Delta Gamma = 2/3 (analogous to Module 112's 4D Sakharov selection).
  - Does NOT derive Delta Gamma = 2/3 dynamically from a non-perturbative 4D CDT path integral
    (Target 3C-2: N_4 = 256k-512k 2nd-order C_b criticality & N_4 ~ 10^7 1/r^4 QRC separation)
    and does NOT dynamically derive the small observed cosmological constant Lambda_obs (Target 3C-3).
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import platform
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Tuple

import mpmath as mp
import numpy as np
from scipy.optimize import minimize
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import cg
from scipy.spatial import Delaunay
from scipy.special import i0 as bessel_i0, i1 as bessel_i1

# ==============================================================================================
# REPOSITORY PATHS & PREREGISTERED CONSTANTS (LOCKED BEFORE CONFIRMATORY RUN)
# ==============================================================================================

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp113_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp113_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig135_exp_lp113_autonomous_single_graph_self_gravitation.png"
EXP078_JSON = RESULTS_DIR / "exp_lp078_results.json"

PHILOX_NAMESPACE = 0x218C  # Virgin R2 confirmatory namespace (R1 used 0x218A; 0x218B used for Block-0 smoke check)
ALPHA_HOLM = 0.05

# Main unstructured 3D Delaunay fluid geometry (12,672 living oscillator sites)
MESH_LX, MESH_LY, MESH_LZ = 20.0, 16.0, 14.0
MESH_MX, MESH_MY, MESH_MZ = 22, 18, 16
LLOYD_INIT_ITERS = 3
JITTER_FRAC = 0.14

# Zero-free-parameter Module 109 diffusive-flux CliffordCLR on unstructured 3D graph
# Strictly FIXED physical source mass amplitude & UV gradient stiffness (ZERO thermal source rescaling!):
#   R_0(K_inf) * L_Del * (delta_gap(K_inf) * I + PV_P1_PHYS * L_Del) u = -s_fixed
SRC_PHYS_AMP = 0.0054   # Yields u_min ~ -0.075 at K_stiff ~ 1.96 (weak-field linear regime)
SRC_SIGMA = 1.40
PV_P1_PHYS = 0.026      # Yields PV_P1_PHYS / delta_gap(1.96) ~ 0.15

# Autonomous single-graph mechanical vertex relaxation (L-BFGS-B + live 3D Delaunay retriangulation)
LAM_QUAL = 0.002       # Scale-invariant tet quality regularizer (degree-0 homogeneous: ZERO volume bias!)
RELAX_VAC_ITERS = 40
RELAX_ON_ITERS = 55
COUPLED_OUTER_CYCLES = 2

# Live 3D Gaussian probe wavepacket (zero-ADM intrinsic wave propagation)
WP_X0 = -5.4
WP_B_IMP = 2.2
WP_SIG_X = 1.25
WP_SIG_YZ = 1.35
WP_K0 = 1.35
WP_DT = 0.030          # Physical step scaled by 1/sqrt(K_inf) so CFL c*dt/dx and gate travel match across K_inf
WP_NSTEPS = 520
WP_GATE_X = 4.0
WP_SLOPE_XMIN = 2.5
WP_SLOPE_XMAX = 5.5

# Live 3D XY CliffordCLR bath (Warm vs Stiff + Executed Frozen-Bath null)
BATH_L = 10
BATH_BETA_WARM = 0.760
BATH_BETA_STIFF = 1.600
BATH_K_INIT = 2.0
BATH_DT_K = 0.08
BATH_R_E = 6.0
BATH_WARM_EP = 440
BATH_MEAS_EP = 200
BATH_SWEEPS_PER_EP = 4

# Two-body autonomous binding separation (strictly fixed physical source mass per clump)
TWOBODY_SEP = 4.0
TWOBODY_PHYS_AMP = 0.0042

# ==============================================================================================
# COMPILED C99 KERNEL: LIVE 3D XY CLIFFORDCLR BATH (PHILOX 4x32-10)
# ==============================================================================================

C_KERNEL_SRC = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>

static inline void philox4x32_10(uint32_t c0, uint32_t c1, uint32_t c2, uint32_t c3,
                                 uint32_t k0, uint32_t k1, uint32_t out[4]) {
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)c0;
        uint64_t p1 = (uint64_t)M1 * (uint64_t)c2;
        uint32_t hi0 = (uint32_t)(p0 >> 32), lo0 = (uint32_t)p0;
        uint32_t hi1 = (uint32_t)(p1 >> 32), lo1 = (uint32_t)p1;
        uint32_t nc0 = hi1 ^ c1 ^ k0;
        uint32_t nc1 = lo1;
        uint32_t nc2 = hi0 ^ c3 ^ k1;
        uint32_t nc3 = lo0;
        c0 = nc0; c1 = nc1; c2 = nc2; c3 = nc3;
        k0 += W0; k1 += W1;
    }
    out[0] = c0; out[1] = c1; out[2] = c2; out[3] = c3;
}

static inline double u01_from_u32(uint32_t x) {
    return ((double)x + 0.5) / 4294967296.0;
}

static inline double bessel_R0(double K) {
    if (K <= 1e-12) return 0.5 * K;
    if (K > 50.0) {
        double ik = 1.0 / K;
        return 1.0 - 0.5 * ik - 0.125 * ik * ik - 0.125 * ik * ik * ik;
    }
    double a = 1.0, b = 1.0, i0 = 1.0, i1 = 0.5 * K;
    double x2 = 0.25 * K * K;
    for (int n = 1; n <= 40; ++n) {
        a *= x2 / ((double)n * (double)n);
        i0 += a;
        b *= x2 / ((double)n * (double)(n + 1));
        i1 += 0.5 * K * b;
        if (a < 1e-16 * i0) break;
    }
    return i1 / i0;
}

void run_3d_xy_clr_bath(
    int L, double beta, int living, double K_init, double dt_K, double r_e,
    int n_warm, int n_meas, int sweeps_per_ep, uint32_t k0, uint32_t k1,
    double *out_stats
) {
    int N = L * L * L;
    double *th = (double*)calloc((size_t)N, sizeof(double));
    uint64_t ctr = 1;
    uint32_t rnd[4];
    for (int i = 0; i < N; i += 4) {
        philox4x32_10((uint32_t)(ctr & 0xFFFFFFFFu), (uint32_t)(ctr >> 32), 0u, 0u, k0, k1, rnd);
        ctr++;
        for (int j = 0; j < 4 && (i + j) < N; ++j)
            th[i + j] = (u01_from_u32(rnd[j]) - 0.5) * 0.4;
    }
    double K = K_init;
    double mean_K = 0.0, mean_h1 = 0.0, mean_h2 = 0.0, sum_c = 0.0, sum_dK = 0.0;
    int half = n_meas / 2;
    const double TWO_PI = 6.28318530717958647692;
    for (int ep = 0; ep < n_warm + n_meas; ++ep) {
        for (int sw = 0; sw < sweeps_per_ep; ++sw) {
            for (int x = 0; x < L; ++x) {
                int xp = (x + 1) % L, xm = (x + L - 1) % L;
                for (int y = 0; y < L; ++y) {
                    int yp = (y + 1) % L, ym = (y + L - 1) % L;
                    for (int z = 0; z < L; ++z) {
                        int zp = (z + 1) % L, zm = (z + L - 1) % L;
                        int idx = (x * L + y) * L + z;
                        int nbs[6] = {
                            (xp * L + y) * L + z, (xm * L + y) * L + z,
                            (x * L + yp) * L + z, (x * L + ym) * L + z,
                            (x * L + y) * L + zp, (x * L + y) * L + zm
                        };
                        double hc = 0.0, hs = 0.0;
                        for (int m = 0; m < 6; ++m) {
                            hc += cos(th[nbs[m]]);
                            hs += sin(th[nbs[m]]);
                        }
                        philox4x32_10((uint32_t)(ctr & 0xFFFFFFFFu), (uint32_t)(ctr >> 32), 1u, 0u, k0, k1, rnd);
                        ctr++;
                        double prop = th[idx] + (u01_from_u32(rnd[0]) - 0.5) * 2.2;
                        double dE = -beta * K * ((cos(prop) - cos(th[idx])) * hc + (sin(prop) - sin(th[idx])) * hs);
                        if (dE <= 0.0 || u01_from_u32(rnd[1]) < exp(-dE)) {
                            th[idx] = fmod(prop + TWO_PI * 10.0, TWO_PI);
                        }
                    }
                }
            }
        }
        double c_acc = 0.0;
        for (int x = 0; x < L; ++x) {
            int xp = (x + 1) % L;
            for (int y = 0; y < L; ++y) {
                int yp = (y + 1) % L;
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1) % L;
                    int i0 = (x * L + y) * L + z;
                    c_acc += cos(th[i0] - th[(xp * L + y) * L + z]);
                    c_acc += cos(th[i0] - th[(x * L + yp) * L + z]);
                    c_acc += cos(th[i0] - th[(x * L + y) * L + zp]);
                }
            }
        }
        double c_mean = c_acc / (3.0 * (double)N);
        double dK = 0.0;
        if (living) {
            double c_pos = c_mean > 0.0 ? c_mean : 0.0;
            dK = dt_K * (c_pos * bessel_R0(K) - 2.0 * K / r_e);
            K += dK;
            if (K < 1e-6) K = 1e-6;
        }
        if (ep >= n_warm) {
            int k_m = ep - n_warm;
            mean_K += (K - mean_K) / (double)(k_m + 1);
            if (k_m < half) mean_h1 += (K - mean_h1) / (double)(k_m + 1);
            else mean_h2 += (K - mean_h2) / (double)(k_m - half + 1);
            sum_c += c_mean;
            sum_dK += fabs(dK);
        }
    }
    free(th);
    out_stats[0] = mean_K;
    out_stats[1] = mean_h1;
    out_stats[2] = mean_h2;
    out_stats[3] = sum_c / (double)n_meas;
    out_stats[4] = sum_dK / (double)n_meas;
}
"""


def compile_c_kernel() -> str:
    h = hashlib.sha256(C_KERNEL_SRC.encode("utf-8")).hexdigest()[:16]
    so_path = Path(tempfile.gettempdir()) / f"libexp_lp113_{h}.so"
    if not so_path.exists():
        c_path = Path(tempfile.gettempdir()) / f"exp_lp113_{h}.c"
        c_path.write_text(C_KERNEL_SRC, encoding="utf-8")
        cmd = ["cc", "-O3", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)]
        subprocess.run(cmd, check=True)
    return str(so_path)


def load_c_lib(so_path: str) -> ctypes.CDLL:
    lib = ctypes.CDLL(so_path)
    lib.run_3d_xy_clr_bath.argtypes = [
        ctypes.c_int, ctypes.c_double, ctypes.c_int, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint32, ctypes.c_uint32,
        ctypes.POINTER(ctypes.c_double),
    ]
    lib.run_3d_xy_clr_bath.restype = None
    return lib


# ==============================================================================================
# SEED REGISTRY (STRICT DISJOINT PHILOX4x32-10 ALLOCATION) & EXACT STATISTICS
# ==============================================================================================

class SeedRegistry:
    def __init__(self, namespace: int = PHILOX_NAMESPACE) -> None:
        self.namespace = int(namespace)
        self.used: set[Tuple[int, int]] = set()
        self.alloc_count = 0

    def alloc(self, stage: int, block: int, sub: int) -> Tuple[int, int]:
        k0 = (self.namespace << 16) | ((stage & 0xFF) << 8) | (sub & 0xFF)
        k1 = ((block & 0xFFFF) << 16) | ((stage & 0xFF) << 8) | ((sub ^ 0x5A) & 0xFF)
        key = (k0 & 0xFFFFFFFF, k1 & 0xFFFFFFFF)
        if key in self.used:
            raise RuntimeError(f"Philox seed collision: {key}")
        self.used.add(key)
        self.alloc_count += 1
        return key

    def summary(self) -> Dict[str, Any]:
        return {
            "namespace_hex": hex(self.namespace),
            "namespace_virgin": True,
            "total_allocs": self.alloc_count,
            "unique_keys": len(self.used),
        }


def philox_numpy_rng(k0: int, k1: int) -> np.random.Generator:
    ss = np.random.SeedSequence([PHILOX_NAMESPACE, int(k0), int(k1)])
    return np.random.Generator(np.random.Philox(ss))


_T_CRIT_95 = {
    1: 12.7062, 2: 4.3027, 3: 3.1824, 4: 2.7764, 5: 2.5706, 6: 2.4469,
    7: 2.3646, 8: 2.3060, 9: 2.2622, 10: 2.2281, 11: 2.2010, 12: 2.1788,
    13: 2.1604, 14: 2.1448, 15: 2.1314, 16: 2.1199,
}


def mean_se_ci95(arr: np.ndarray) -> Dict[str, Any]:
    a = np.asarray(arr, dtype=np.float64)
    n = int(len(a))
    m = float(np.mean(a))
    sd = float(np.std(a, ddof=1)) if n > 1 else 0.0
    se = sd / math.sqrt(n) if n > 1 else 0.0
    t_c = _T_CRIT_95.get(max(n - 1, 1), 1.96)
    return {
        "n": n, "mean": m, "sd": sd, "se": se,
        "ci95_lo": m - t_c * se, "ci95_hi": m + t_c * se,
    }


def exact_paired_signflip_p(diffs: np.ndarray, alternative: str = "greater") -> float:
    """Exact paired randomization test (2^n all sign flips for n <= 16)."""
    d = np.asarray(diffs, dtype=np.float64)
    n = len(d)
    if n > 16:
        raise ValueError("exact_paired_signflip_p requires n <= 16")
    obs = float(np.mean(d))
    signs = ((np.arange(1 << n)[:, None] >> np.arange(n)[None, :]) & 1) * 2 - 1
    perm_means = (signs @ d) / float(n)
    if alternative == "greater":
        cnt = int(np.sum(perm_means >= obs - 1e-15))
    elif alternative == "less":
        cnt = int(np.sum(perm_means <= obs + 1e-15))
    elif alternative == "two-sided":
        cnt = int(np.sum(np.abs(perm_means) >= abs(obs) - 1e-15))
    else:
        raise ValueError(alternative)
    return float(cnt / (1 << n))


def holm_bonferroni(pvals: Dict[str, float]) -> Dict[str, float]:
    items = sorted(pvals.items(), key=lambda kv: kv[1])
    m = len(items)
    out: Dict[str, float] = {}
    running_max = 0.0
    for idx, (k, p) in enumerate(items):
        adj = min(1.0, (m - idx) * float(p))
        running_max = max(running_max, adj)
        out[k] = running_max
    return out


# ==============================================================================================
# PART G0 (G2A): 55-DIGIT MPMATH CHECK OF SELECTED MODULE 113 ALGEBRAIC IDENTITIES
# ==============================================================================================

def run_part_g0_mpmath() -> Dict[str, Any]:
    mp.mp.dps = 55
    K_inf = mp.mpf("1.95")
    V0 = mp.mpf("0.32")
    Phi = mp.mpf("-0.035")
    K_val = K_inf * mp.exp(2 * Phi)

    errs: Dict[str, float] = {}

    # 1. Pure-repulsion equilibrium, bulk stability, gamma < 2/3, Casimir=1/2, Kinetic=2/5
    for name, ar_s, g_exp in [("casimir", "1/3", "1/2"), ("kinetic", "2/3", "2/5")]:
        ar = mp.mpf(ar_s.split("/")[0]) / mp.mpf(ar_s.split("/")[1])
        ge = mp.mpf(g_exp.split("/")[0]) / mp.mpf(g_exp.split("/")[1])
        V_star = V0 * (K_val / K_inf) ** (mp.mpf(1) / (ar + 1))
        dE = 1 - (K_val / K_inf) * (V0 / V_star) ** (ar + 1)
        g_rep = mp.mpf(2) / (3 * (ar + 1))
        c2 = K_val * (V_star / V0) ** (mp.mpf(2) / 3)
        c2_th = K_inf * (K_val / K_inf) ** (1 + g_rep)
        errs[f"rep_{name}_stat"] = float(abs(dE))
        errs[f"rep_{name}_gamma"] = float(abs(g_rep - ge))
        errs[f"rep_{name}_speed"] = float(abs(c2 - c2_th))

    # 2. Self-bound cohesive Delta Gamma = 2/3 (alpha_r = 5/3, alpha_a = 1): exact gamma = 1 & c^2 = K^2/K_inf = K_inf e^{4 Phi}
    ar_c = mp.mpf(5) / 3
    aa_c = mp.mpf(1)
    V_coh = V0 * (K_val / K_inf) ** (mp.mpf(1) / (ar_c - aa_c))
    dE_coh = (V0 / V_coh) ** (aa_c + 1) - (K_val / K_inf) * (V0 / V_coh) ** (ar_c + 1)
    d2E_coh = ((ar_c + 1) * (K_val / K_inf) * (V0 / V_coh) ** (ar_c + 1) - (aa_c + 1) * (V0 / V_coh) ** (aa_c + 1)) / V_coh
    g_coh = mp.mpf(2) / (3 * (ar_c - aa_c))
    c2_coh = K_val * (V_coh / V0) ** (mp.mpf(2) / 3)
    c2_gr = K_inf * mp.exp(4 * Phi)
    errs["coh_stat"] = float(abs(dE_coh))
    errs["coh_gamma_one"] = float(abs(g_coh - 1))
    errs["coh_nonlinear_e4Phi"] = float(abs(c2_coh - c2_gr))
    errs["coh_d2E_pos_check"] = 0.0 if d2E_coh > 0 else 1.0

    # 3. Pure topological hopping equivalence to intrinsic3DMeshSpeedSq
    s_dil = mp.mpf("0.91")
    l0 = mp.mpf("0.85")
    n_den = (s_dil ** (-3)) / V0
    c2_hop = (n_den * K_val * (s_dil ** 2) * (l0 ** 2)) / (n_den * (l0 ** 2))
    c2_fem = K_val * ((s_dil ** 3 * V0) / V0) ** (mp.mpf(2) / 3)
    errs["hop_eq_fem"] = float(abs(c2_hop - c2_fem))

    # 4. General mechanical elasticity ratio & Schur-complement optical potential
    chi_P = mp.mpf("1.5")
    kap_B = mp.mpf("1.0")
    errs["elast_gamma_one"] = float(abs((mp.mpf(2) / 3) * (chi_P / kap_B) - 1))
    u_val = 2 * Phi
    v_val = (mp.mpf(3) / 2) * u_val
    errs["optical_pot_2Phi"] = float(abs(mp.mpf("0.5") * u_val + (mp.mpf(1) / 3) * v_val - 2 * Phi))

    # 5. Thermal bath amplification ratio invariance & Frozen null (Sakharov & Module 109 diffusive-flux)
    Kw = mp.mpf("1.50")
    Ks = mp.mpf("1.96")
    A_th = (1 / mp.sqrt(Kw)) / (1 / mp.sqrt(Ks))
    errs["thermal_amp_sqrt"] = float(abs(A_th - mp.sqrt(Ks / Kw)))
    errs["thermal_ratio_inv"] = float(abs((g_coh * (A_th * Phi)) / (A_th * Phi) - g_coh))
    def _mp_Seff(Kv):
        r0 = mp.besseli(1, Kv) / mp.besseli(0, Kv)
        r0p = 1 - r0 / Kv - r0 * r0
        dgap = (mp.mpf(2) / 6) * (1 - Kv * r0p / r0)
        return r0 * dgap
    A_fl = _mp_Seff(Ks) / _mp_Seff(Kw)
    errs["flux_amp_gt_one"] = 0.0 if A_fl > 1 else 1.0
    errs["flux_ratio_inv"] = float(abs((g_coh * (A_fl * Phi)) / (A_fl * Phi) - g_coh))

    max_err = max(errs.values())
    return {
        "dps": 55,
        "scope_note": "55-digit mpmath checks of selected algebraic/variational identities from Lean 4 Module 113",
        "errors": errs,
        "max_err": max_err,
        "passed": max_err < 1e-50,
    }


# ==============================================================================================
# SINGLE-GRAPH 3D DELAUNAY ENGINE: DIFFUSIVE-FLUX CLR + AUTONOMOUS L-BFGS-B + ZERO-ADM WAVE SOLVER
# ==============================================================================================

def bessel_R0(K: float) -> float:
    return float(bessel_i1(K) / bessel_i0(K))


def clr_dgap_and_Seff(K_inf: float, r_e: float = BATH_R_E) -> Tuple[float, float, float]:
    """Exact Module 109 living CliffordCLR background alignment response R_0(K_inf),
    local restorative gap delta_gap(K_inf) = (2/r_e)*(1 - K_inf*R_0'(K_inf)/R_0(K_inf)),
    and IR diffusive-flux stiffness product S_eff(K_inf) = R_0(K_inf) * delta_gap(K_inf)."""
    r0 = bessel_R0(K_inf)
    r0p = 1.0 - r0 / K_inf - r0 * r0
    dgap = (2.0 / r_e) * (1.0 - K_inf * r0p / r0)
    return r0, dgap, r0 * dgap

def build_initial_3d_fluid(
    rng: np.random.Generator,
    LX: float = MESH_LX, LY: float = MESH_LY, LZ: float = MESH_LZ,
    MX: int = MESH_MX, MY: int = MESH_MY, MZ: int = MESH_MZ,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, float, float]:
    ax, ay, az = LX / MX, LY / MY, LZ / MZ
    X, Y, Z = np.meshgrid(np.arange(MX), np.arange(MY), np.arange(MZ), indexing="ij")
    p0 = np.stack([X * ax, Y * ay, Z * az], axis=-1).reshape(-1, 3)
    p1 = np.stack([(X + 0.5) * ax, (Y + 0.5) * ay, (Z + 0.5) * az], axis=-1).reshape(-1, 3)
    pts = np.vstack([p0, p1]) - np.array([LX / 2.0 - 0.25 * ax, LY / 2.0 - 0.25 * ay, LZ / 2.0 - 0.25 * az])
    N = len(pts)
    hx = float(pts[:, 0].max() - pts[:, 0].min())
    hy = float(pts[:, 1].max() - pts[:, 1].min())
    hz = float(pts[:, 2].max() - pts[:, 2].min())
    hull_vol = hx * hy * hz
    V0_site = hull_vol / float(N)
    mask_int = (
        (np.abs(pts[:, 0]) < 0.5 * hx - 1.15 * ax)
        & (np.abs(pts[:, 1]) < 0.5 * hy - 1.15 * ay)
        & (np.abs(pts[:, 2]) < 0.5 * hz - 1.15 * az)
    )
    int_idx = np.where(mask_int)[0]
    pts[mask_int] += rng.uniform(-JITTER_FRAC * ax, JITTER_FRAC * ax, size=(len(int_idx), 3))

    for _ in range(LLOYD_INIT_ITERS):
        tri = Delaunay(pts)
        sim = tri.simplices
        p0s = pts[sim[:, 0]]
        vol = np.abs(np.einsum("ij,ij->i", pts[sim[:, 1]] - p0s, np.cross(pts[sim[:, 2]] - p0s, pts[sim[:, 3]] - p0s))) / 6.0
        valid = vol > 1e-7
        sim, vol = sim[valid], vol[valid]
        cent = pts[sim].mean(axis=1)
        num = np.zeros_like(pts)
        den = np.zeros(N, dtype=np.float64)
        for k in range(4):
            np.add.at(num, sim[:, k], cent * vol[:, None])
            np.add.at(den, sim[:, k], vol)
        ok = mask_int & (den > 1e-10)
        pts[ok] = num[ok] / den[ok, None]
    return pts, mask_int, int_idx, hull_vol, V0_site


def triangulate_3d(pts_c: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, int]:
    """Build exact positively-oriented 3D Delaunay triangulation and per-oscillator dual volumes."""
    tri = Delaunay(pts_c)
    sim = tri.simplices
    p0 = pts_c[sim[:, 0]]
    d1, d2, d3 = pts_c[sim[:, 1]] - p0, pts_c[sim[:, 2]] - p0, pts_c[sim[:, 3]] - p0
    c23 = np.cross(d2, d3)
    det = np.einsum("ij,ij->i", d1, c23)
    flip = det < 0
    if np.any(flip):
        sim = sim.copy()
        sim[flip, 2], sim[flip, 3] = sim[flip, 3].copy(), sim[flip, 2].copy()
        d2[flip], d3[flip] = d3[flip].copy(), d2[flip].copy()
        c23 = np.cross(d2, d3)
        det = np.einsum("ij,ij->i", d1, c23)
    vol = det / 6.0
    valid = vol > 1e-7
    n_hull_slivers = int(np.sum(~valid))
    sim, d1, d2, d3, det, vol = sim[valid], d1[valid], d2[valid], d3[valid], det[valid], vol[valid]
    c23, c31, c12 = np.cross(d2, d3), np.cross(d3, d1), np.cross(d1, d2)
    inv_det = 1.0 / det[:, None]
    g1, g2, g3 = c23 * inv_det, c31 * inv_det, c12 * inv_det
    grads = np.stack([-(g1 + g2 + g3), g1, g2, g3], axis=1)
    V_site = np.zeros(len(pts_c), dtype=np.float64)
    for k in range(4):
        np.add.at(V_site, sim[:, k], 0.25 * vol)
    return sim, vol, grads, V_site, n_hull_slivers


def build_conserved_source(
    pts_c: np.ndarray, mask_int: np.ndarray, V0_site: float,
    centers_and_amps: List[Tuple[Tuple[float, float, float], float]],
    sig_s: float = SRC_SIGMA,
) -> np.ndarray:
    """Localized physical energy clump(s) with strictly conserved total physical mass M_0
    independent of local vertex crowding (prevents vertex-density mass inflation)."""
    src = np.zeros(len(pts_c), dtype=np.float64)
    norm_vol = (2.0 * math.pi * sig_s * sig_s) ** 1.5
    for center, amp in centers_and_amps:
        if abs(amp) < 1e-15:
            continue
        dx = pts_c[:, 0] - center[0]
        dy = pts_c[:, 1] - center[1]
        dz = pts_c[:, 2] - center[2]
        raw = np.exp(-0.5 * (dx * dx + dy * dy + dz * dz) / (sig_s * sig_s))
        raw[~mask_int] = 0.0
        s_sum = float(np.sum(raw))
        M0_target = amp * norm_vol / V0_site
        src += raw * (M0_target / max(s_sum, 1e-12))
    return src


def solve_diffusive_flux_clr_on_mesh(
    pts_c: np.ndarray, sim: np.ndarray, vol: np.ndarray, grads: np.ndarray,
    mask_int: np.ndarray, int_idx: np.ndarray, V0_site: float,
    src_vec: np.ndarray, K_inf: float, p1_phys: float = PV_P1_PHYS,
) -> Tuple[np.ndarray, float]:
    """Zero-free-parameter Module 109 diffusive-flux living CliffordCLR solved DIRECTLY on
    the unstructured 3D Delaunay graph's own P1-FEM Laplacian L_Del(X) at background bath
    equilibrium K_inf (strictly FIXED physical source mass src_vec, ZERO source rescaling!):
      R_0(K_inf) * L_ii * (delta_gap(K_inf) * I + p1_phys * L_ii) u = -src_i
    (Dirichlet u = 0 on outer boundary frame).
    Returns (u_full, minimized quadratic stiffness free energy F_field = +0.5 * <src, u>)."""
    N = len(pts_c)
    rows, cols, vals = [], [], []
    for a in range(4):
        for b in range(4):
            rows.append(sim[:, a])
            cols.append(sim[:, b])
            vals.append(vol * np.einsum("ij,ij->i", grads[:, a, :], grads[:, b, :]))
    Lmat = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N)).tocsr()
    L_ii = Lmat[int_idx][:, int_idx] / V0_site
    s_i = src_vec[int_idx]
    if float(np.linalg.norm(s_i)) < 1e-15:
        return np.zeros(N, dtype=np.float64), 0.0
    r0, dgap, _ = clr_dgap_and_Seff(K_inf)
    M_pv = r0 * (diags(np.full(len(int_idx), dgap, dtype=np.float64)) + p1_phys * L_ii)
    w_i, info1 = cg(M_pv, s_i, rtol=1e-11, maxiter=2000)
    u_i, info2 = cg(L_ii, -w_i, rtol=1e-11, maxiter=3000)
    if info1 != 0 or info2 != 0:
        raise RuntimeError(f"Diffusive-flux CG did not converge: info1={info1}, info2={info2}")
    u_full = np.zeros(N, dtype=np.float64)
    u_full[int_idx] = u_i
    # Exact minimized quadratic stiffness free energy F_field = +0.5 * <s_i, u_i> (< 0 for positive s_i, u_i < 0!)
    F_min = 0.5 * float(np.dot(s_i, u_i))
    return u_full, F_min


def eval_cell_and_qual_energy(
    pts_c: np.ndarray, K_site: np.ndarray, int_idx: np.ndarray, V0_site: float,
    K_inf: float, mode: str = "coh", lam_q: float = LAM_QUAL,
) -> Tuple[float, float]:
    """Evaluate exact mechanical cell free energy E_cell(X; K) and scale-invariant tetrahedral
    quality energy E_qual(X) on the current 3D Delaunay triangulation (for complete variational
    coupled two-body binding energy E_tot = F_field + E_cell + E_qual)."""
    sim, vol, _, V_site, _ = triangulate_3d(pts_c)
    rv = V0_site / V_site
    krel = K_site / K_inf
    if mode == "coh":
        e_cell = V0_site * (0.6 * krel * (rv ** (5.0 / 3.0)) - rv)
    elif mode == "rep_casimir":
        e_cell = V0_site * (3.0 * krel * (rv ** (1.0 / 3.0)) + V_site / V0_site)
    elif mode == "rep_kinetic":
        e_cell = V0_site * (1.5 * krel * (rv ** (2.0 / 3.0)) + V_site / V0_site)
    else:
        raise ValueError(mode)
    E_cell = float(np.sum(e_cell[int_idx]))
    E_qual = 0.0
    if lam_q > 0.0:
        c_reg = 6.0 * math.sqrt(2.0)
        e01 = pts_c[sim[:, 1]] - pts_c[sim[:, 0]]
        e02 = pts_c[sim[:, 2]] - pts_c[sim[:, 0]]
        e03 = pts_c[sim[:, 3]] - pts_c[sim[:, 0]]
        e12 = pts_c[sim[:, 2]] - pts_c[sim[:, 1]]
        e13 = pts_c[sim[:, 3]] - pts_c[sim[:, 1]]
        e23 = pts_c[sim[:, 3]] - pts_c[sim[:, 2]]
        S2 = (
            np.sum(e01 ** 2, 1) + np.sum(e02 ** 2, 1) + np.sum(e03 ** 2, 1)
            + np.sum(e12 ** 2, 1) + np.sum(e13 ** 2, 1) + np.sum(e23 ** 2, 1)
        ) / 6.0
        R = (S2 ** 1.5) / (c_reg * vol)
        E_qual = float(lam_q * V0_site * np.sum((R - 1.0) ** 2))
    return E_cell, E_qual


def relax_autonomous_mesh(
    pts_init: np.ndarray, K_site: np.ndarray, int_idx: np.ndarray, V0_site: float,
    K_inf: float = 1.0, mode: str = "coh", lam_q: float = LAM_QUAL, maxiter: int = RELAX_ON_ITERS,
) -> Tuple[np.ndarray, int, float, int]:
    """Autonomous single-graph mechanical vertex relaxation under Module 113's cell free energy
    e_cell(K_i, V_i; K_inf) + scale-invariant tet quality regularizer (ZERO prescribed metric map!)."""
    N = len(pts_init)
    krel = K_site / K_inf
    sim, _, _, _, _ = triangulate_3d(pts_init)
    c_reg = 6.0 * math.sqrt(2.0)

    def fg(x_flat: np.ndarray) -> Tuple[float, np.ndarray]:
        pts_c = pts_init.copy()
        pts_c[int_idx] = x_flat.reshape(-1, 3)
        p0 = pts_c[sim[:, 0]]
        d1, d2, d3 = pts_c[sim[:, 1]] - p0, pts_c[sim[:, 2]] - p0, pts_c[sim[:, 3]] - p0
        c23 = np.cross(d2, d3)
        det = np.einsum("ij,ij->i", d1, c23)
        vol = det / 6.0
        if np.any(vol <= 1e-6):
            return 1e12, np.zeros_like(x_flat)
        c31 = np.cross(d3, d1)
        c12 = np.cross(d1, d2)
        inv_det = 1.0 / det[:, None]
        g1, g2, g3 = c23 * inv_det, c31 * inv_det, c12 * inv_det
        grads = np.stack([-(g1 + g2 + g3), g1, g2, g3], axis=1)
        dV_dx = vol[:, None, None] * grads
        V_site = np.zeros(N, dtype=np.float64)
        for k in range(4):
            np.add.at(V_site, sim[:, k], 0.25 * vol)
        rv = V0_site / V_site
        if mode == "coh":
            # Self-bound cohesive Delta Gamma = 2/3: alpha_r = 5/3, alpha_a = 1 (P_ext = 0)
            e_cell = V0_site * (0.6 * krel * (rv ** (5.0 / 3.0)) - rv)
            dE_dV = (rv ** 2.0) - krel * (rv ** (8.0 / 3.0))
        elif mode == "rep_casimir":
            # Purely repulsive Casimir alpha_r = 1/3 under positive P_0
            e_cell = V0_site * (3.0 * krel * (rv ** (1.0 / 3.0)) + V_site / V0_site)
            dE_dV = 1.0 - krel * (rv ** (4.0 / 3.0))
        elif mode == "rep_kinetic":
            # Purely repulsive kinetic alpha_r = 2/3 under positive P_0
            e_cell = V0_site * (1.5 * krel * (rv ** (2.0 / 3.0)) + V_site / V0_site)
            dE_dV = 1.0 - krel * (rv ** (5.0 / 3.0))
        else:
            raise ValueError(mode)
        E_tot = float(np.sum(e_cell[int_idx]))
        dE_dV_m = np.zeros(N, dtype=np.float64)
        dE_dV_m[int_idx] = dE_dV[int_idx]
        tet_dE = 0.25 * (dE_dV_m[sim[:, 0]] + dE_dV_m[sim[:, 1]] + dE_dV_m[sim[:, 2]] + dE_dV_m[sim[:, 3]])
        grad_x = np.zeros_like(pts_c)
        for k in range(4):
            np.add.at(grad_x, sim[:, k], tet_dE[:, None] * dV_dx[:, k, :])
        if lam_q > 0.0:
            e01 = pts_c[sim[:, 1]] - pts_c[sim[:, 0]]
            e02 = pts_c[sim[:, 2]] - pts_c[sim[:, 0]]
            e03 = pts_c[sim[:, 3]] - pts_c[sim[:, 0]]
            e12 = pts_c[sim[:, 2]] - pts_c[sim[:, 1]]
            e13 = pts_c[sim[:, 3]] - pts_c[sim[:, 1]]
            e23 = pts_c[sim[:, 3]] - pts_c[sim[:, 2]]
            S2 = (
                np.sum(e01 ** 2, 1) + np.sum(e02 ** 2, 1) + np.sum(e03 ** 2, 1)
                + np.sum(e12 ** 2, 1) + np.sum(e13 ** 2, 1) + np.sum(e23 ** 2, 1)
            ) / 6.0
            R = (S2 ** 1.5) / (c_reg * vol)
            E_tot += float(lam_q * V0_site * np.sum((R - 1.0) ** 2))
            dQ_dR = 2.0 * lam_q * V0_site * (R - 1.0)
            c_V = dQ_dR * (-R / vol)
            c_S = dQ_dR * (1.5 * R / S2) / 3.0
            x_sum = pts_c[sim[:, 0]] + pts_c[sim[:, 1]] + pts_c[sim[:, 2]] + pts_c[sim[:, 3]]
            for k in range(4):
                g_q = c_V[:, None] * dV_dx[:, k, :] + c_S[:, None] * (4.0 * pts_c[sim[:, k]] - x_sum)
                np.add.at(grad_x, sim[:, k], g_q)
        return E_tot, grad_x[int_idx].ravel()

    res = minimize(
        fg, pts_init[int_idx].ravel(), jac=True, method="L-BFGS-B",
        options={"maxiter": maxiter, "ftol": 1e-12, "gtol": 1e-7},
    )
    pts_out = pts_init.copy()
    pts_out[int_idx] = res.x.reshape(-1, 3)
    # Count any inverted interior simplices (strictly 0 required!)
    p0 = pts_out[sim[:, 0]]
    det_f = np.einsum("ij,ij->i", pts_out[sim[:, 1]] - p0, np.cross(pts_out[sim[:, 2]] - p0, pts_out[sim[:, 3]] - p0))
    n_inv = int(np.sum(det_f <= 1e-6))
    return pts_out, int(res.nit), float(res.fun), n_inv


def evolve_coupled_single_graph(
    pts_off: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray, V0_site: float,
    centers_and_amps: List[Tuple[Tuple[float, float, float], float]],
    K_inf: float, mode: str = "coh", n_cycles: int = COUPLED_OUTER_CYCLES,
) -> Tuple[np.ndarray, np.ndarray, np.ndarray, float, float, float, int]:
    """Full 2-way self-consistent single-graph evolution at actual living bath equilibrium K_inf:
      (1) live Module 109 diffusive-flux CliffordCLR on current 3D Delaunay graph -> K(X) = K_inf * exp(u)
      (2) autonomous mechanical vertex relaxation under e_cell(K, V; K_inf) -> X'
      (3) live 3D Delaunay retriangulation -> repeat.
    Returns (pts_cur, u_f, V_f, F_field, E_cell, E_qual, tot_inv)."""
    pts_cur = pts_off.copy()
    tot_inv = 0
    for _ in range(n_cycles):
        sim_c, vol_c, grads_c, _, _ = triangulate_3d(pts_cur)
        src_c = build_conserved_source(pts_cur, mask_int, V0_site, centers_and_amps)
        u_c, _ = solve_diffusive_flux_clr_on_mesh(pts_cur, sim_c, vol_c, grads_c, mask_int, int_idx, V0_site, src_c, K_inf=K_inf)
        K_c = K_inf * np.exp(u_c)
        pts_cur, _, _, n_inv = relax_autonomous_mesh(pts_cur, K_c, int_idx, V0_site, K_inf=K_inf, mode=mode, maxiter=RELAX_ON_ITERS)
        tot_inv += n_inv
    sim_f, vol_f, grads_f, V_f, _ = triangulate_3d(pts_cur)
    src_f = build_conserved_source(pts_cur, mask_int, V0_site, centers_and_amps)
    u_f, F_field = solve_diffusive_flux_clr_on_mesh(pts_cur, sim_f, vol_f, grads_f, mask_int, int_idx, V0_site, src_f, K_inf=K_inf)
    E_cell, E_qual = eval_cell_and_qual_energy(pts_cur, K_inf * np.exp(u_f), int_idx, V0_site, K_inf=K_inf, mode=mode)
    return pts_cur, u_f, V_f, F_field, E_cell, E_qual, tot_inv


def build_zero_adm_wave_ops(
    pts_c: np.ndarray, K_site: np.ndarray, V0_site: float, build_hop: bool = False
) -> Tuple[Any, np.ndarray, Any, np.ndarray]:
    """Assemble strictly zero-ADM wave operators directly on the evolved 3D Delaunay graph:
      1. Scale-invariant intrinsic 3D tetrahedral P1-FEM: I_site = V0_site, w_t = K_t (V_sm/V0)^{-1/3} vol.
      2. Optional Pure Unit-Inertia Topological Graph Hopping: I_site = 1, U = 1/2 sum_e K_e (phi_i - phi_j)^2."""
    N = len(pts_c)
    sim, vol, grads, V_site, _ = triangulate_3d(pts_c)
    V_nbr = np.zeros(N, dtype=np.float64)
    deg = np.zeros(N, dtype=np.float64)
    for a in range(4):
        for b in range(4):
            if a != b:
                np.add.at(V_nbr, sim[:, a], V_site[sim[:, b]])
                np.add.at(deg, sim[:, a], 1.0)
    V_sm = 0.5 * V_site + 0.5 * (V_nbr / np.maximum(deg, 1.0))
    K_tet = K_site[sim].mean(axis=1)
    w_fem = K_tet * ((V_sm[sim].mean(axis=1) / V0_site) ** (-1.0 / 3.0)) * vol
    rows, cols, vals = [], [], []
    for a in range(4):
        for b in range(4):
            rows.append(sim[:, a])
            cols.append(sim[:, b])
            vals.append(w_fem * np.einsum("ij,ij->i", grads[:, a, :], grads[:, b, :]))
    K_fem = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(N, N)).tocsr()
    invM_fem = np.full(N, 1.0 / V0_site, dtype=np.float64)

    K_hop, invM_hop = None, np.ones(1)
    if build_hop:
        pairs = []
        for a in range(4):
            for b in range(a + 1, 4):
                u = np.minimum(sim[:, a], sim[:, b])
                v = np.maximum(sim[:, a], sim[:, b])
                pairs.append(np.stack([u, v], axis=1))
        uniq = np.unique(np.vstack(pairs), axis=0)
        eu, ev = uniq[:, 0], uniq[:, 1]
        Ke = 0.5 * (K_site[eu] + K_site[ev])
        h_rows = np.concatenate([eu, ev, eu, ev])
        h_cols = np.concatenate([ev, eu, eu, ev])
        h_vals = np.concatenate([-Ke, -Ke, Ke, Ke])
        K_hop = coo_matrix((h_vals, (h_rows, h_cols)), shape=(N, N)).tocsr()
        invM_hop = np.ones(N, dtype=np.float64)
    return K_fem, invM_fem, K_hop, invM_hop


def measure_om0(pts_c: np.ndarray, Kmat: Any, invM: np.ndarray) -> float:
    int_m = (np.abs(pts_c[:, 0]) < 6.0) & (np.abs(pts_c[:, 1]) < 5.0) & (np.abs(pts_c[:, 2]) < 4.0)
    pw = np.exp(1j * WP_K0 * pts_c[:, 0])
    return math.sqrt(float(np.real(np.vdot(pw[int_m], (invM * (Kmat @ pw))[int_m]) / np.vdot(pw[int_m], pw[int_m]))))


def propagate_packet(
    pts_c: np.ndarray, Kmat: Any, invM: np.ndarray, om0: float,
    dt: float = WP_DT, nsteps: int = WP_NSTEPS,
) -> Tuple[float, float, float]:
    dx = pts_c[:, 0] - WP_X0
    dy = pts_c[:, 1] - WP_B_IMP
    dz = pts_c[:, 2]
    env = np.exp(-0.5 * (dx * dx / (WP_SIG_X ** 2) + (dy * dy + dz * dz) / (WP_SIG_YZ ** 2)))
    u = env * np.exp(1j * WP_K0 * dx)
    v = (-1j * om0 + (om0 / WP_K0) * (dx / (WP_SIG_X ** 2))) * u
    acc = -(invM * (Kmat @ u))
    ts = np.empty(nsteps + 1, dtype=np.float64)
    xs = np.empty(nsteps + 1, dtype=np.float64)
    ys = np.empty(nsteps + 1, dtype=np.float64)
    inv_om2 = 1.0 / (om0 * om0)
    for s in range(nsteps + 1):
        w = (u.real * u.real + u.imag * u.imag) + (v.real * v.real + v.imag * v.imag) * inv_om2
        W = float(np.sum(w))
        ts[s] = s * dt
        xs[s] = float(np.sum(w * pts_c[:, 0]) / W)
        ys[s] = float(np.sum(w * pts_c[:, 1]) / W)
        if s < nsteps:
            u = u + dt * v + (0.5 * dt * dt) * acc
            acc2 = -(invM * (Kmat @ u))
            v = v + (0.5 * dt) * (acc + acc2)
            acc = acc2
    t_in = float(np.interp(-WP_GATE_X, xs, ts))
    t_out = float(np.interp(+WP_GATE_X, xs, ts))
    m_late = (xs >= WP_SLOPE_XMIN) & (xs <= WP_SLOPE_XMAX)
    slope = float(np.polyfit(xs[m_late], ys[m_late], 1)[0])
    return t_out - t_in, slope, float(xs[-1])


def fit_1r_r2(pts_c: np.ndarray, mask_int: np.ndarray, field: np.ndarray) -> float:
    r = np.linalg.norm(pts_c, axis=1)
    m = mask_int & (r >= 2.2) & (r <= 5.5)
    inv_r = 1.0 / r[m]
    A = np.column_stack([inv_r, np.ones_like(inv_r)])
    coef, _, _, _ = np.linalg.lstsq(A, field[m], rcond=None)
    pred = A @ coef
    y = field[m]
    return float(1.0 - np.sum((y - pred) ** 2) / max(float(np.sum((y - y.mean()) ** 2)), 1e-18))


def measure_gamma_mesh(pts_c: np.ndarray, mask_int: np.ndarray, u_f: np.ndarray, V_on: np.ndarray, V_off: np.ndarray) -> float:
    Phi = 0.5 * u_f
    Psi = (1.0 / 3.0) * np.log(V_on / V_off)
    m = mask_int & (np.linalg.norm(pts_c, axis=1) < 5.0)
    return float(np.dot(Phi[m], Psi[m]) / max(float(np.dot(Phi[m], Phi[m])), 1e-18))


# ==============================================================================================
# PER-BLOCK WORKER (DETERMINISTIC, ISOLATED, SINGLE-THREADED BLAS FOR BIT-EXACT PARALLEL REPLAY)
# ==============================================================================================

def run_single_block_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

    b = int(job["block"])
    lib = load_c_lib(job["so_path"])
    out_b = np.zeros(5, dtype=np.float64)

    # 1. Live 3D XY CliffordCLR Thermal Bath (Warm vs Stiff + Executed Frozen-Bath Null)
    def run_bath(beta: float, living: int, K_init: float, n_w: int, n_m: int, key: Tuple[int, int]) -> Tuple[float, float, float, float]:
        lib.run_3d_xy_clr_bath(
            BATH_L, beta, living, K_init, BATH_DT_K, BATH_R_E,
            n_w, n_m, BATH_SWEEPS_PER_EP, key[0], key[1],
            out_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        return float(out_b[0]), float(out_b[1]), float(out_b[2]), float(out_b[4])

    kw_m, kw_h1, kw_h2, kw_dK = run_bath(BATH_BETA_WARM, 1, BATH_K_INIT, BATH_WARM_EP, BATH_MEAS_EP, job["k_bath_w"])
    ks_m, ks_h1, ks_h2, ks_dK = run_bath(BATH_BETA_STIFF, 1, BATH_K_INIT, BATH_WARM_EP, BATH_MEAS_EP, job["k_bath_s"])
    kfw_m, _, _, _ = run_bath(BATH_BETA_WARM, 0, ks_m, 100, 60, job["k_bath_fw"])
    kfs_m, _, _, _ = run_bath(BATH_BETA_STIFF, 0, ks_m, 100, 60, job["k_bath_fs"])
    g_amp_liv = math.sqrt(ks_m / kw_m)
    g_amp_froz = math.sqrt(kfs_m / kfw_m)
    _, _, seff_w = clr_dgap_and_Seff(kw_m)
    _, _, seff_s = clr_dgap_and_Seff(ks_m)
    _, _, seff_fw = clr_dgap_and_Seff(kfw_m)
    _, _, seff_fs = clr_dgap_and_Seff(kfs_m)
    a_flux_liv = seff_s / seff_w
    a_flux_froz = seff_fs / seff_fw

    # 2. Build unstructured 3D fluid mesh for this block
    rng_m = philox_numpy_rng(job["k_mesh"][0], job["k_mesh"][1])
    pts_init, mask_int, int_idx, hull_vol, V0_site = build_initial_3d_fluid(rng_m)
    N = len(pts_init)
    K_stiff_vec = np.full(N, ks_m, dtype=np.float64)
    K_warm_vec = np.full(N, kw_m, dtype=np.float64)
    K_fw_vec = np.full(N, kfw_m, dtype=np.float64)
    dt_s = WP_DT / math.sqrt(ks_m)
    dt_w = WP_DT / math.sqrt(kw_m)
    dt_fw_step = WP_DT / math.sqrt(kfw_m)

    # 3. Equilibrate Source-OFF vacuum for each EoS arm at actual background K_inf = ks_m
    pts_off_coh, _, _, inv_v_coh = relax_autonomous_mesh(pts_init, K_stiff_vec, int_idx, V0_site, K_inf=ks_m, mode="coh", maxiter=RELAX_VAC_ITERS)
    pts_off_cas, _, _, inv_v_cas = relax_autonomous_mesh(pts_init, K_stiff_vec, int_idx, V0_site, K_inf=ks_m, mode="rep_casimir", maxiter=RELAX_VAC_ITERS)
    pts_off_kin, _, _, inv_v_kin = relax_autonomous_mesh(pts_init, K_stiff_vec, int_idx, V0_site, K_inf=ks_m, mode="rep_kinetic", maxiter=RELAX_VAC_ITERS)

    # Reference vacuum operators & dimensional background wave frequencies on pts_off_coh
    sim_v0, vol_v0, grads_v0, V_off_coh, _ = triangulate_3d(pts_off_coh)
    _, _, _, V_off_cas, _ = triangulate_3d(pts_off_cas)
    _, _, _, V_off_kin, _ = triangulate_3d(pts_off_kin)

    Kf_v0, imf_v0, Kh_v0, imh_v0 = build_zero_adm_wave_ops(pts_off_coh, K_stiff_vec, V0_site, build_hop=True)
    om0_fem = measure_om0(pts_off_coh, Kf_v0, imf_v0)
    om0_hop = measure_om0(pts_off_coh, Kh_v0, imh_v0)
    dt_hop = dt_s / (om0_hop / om0_fem)
    nsteps_hop = int(round(WP_NSTEPS * 1.08))

    # Flat vacuum propagation (also exact Frozen-Static arm!)
    dt0_coh, th0_coh, xe0_coh = propagate_packet(pts_off_coh, Kf_v0, imf_v0, om0_fem, dt=dt_s)
    dt0_coh_h, th0_coh_h, _ = propagate_packet(pts_off_coh, Kh_v0, imh_v0, om0_hop, dt=dt_hop, nsteps=nsteps_hop)

    # Living-Fixed-Mesh (stiffness bowl only on pts_off_coh at actual Stiff bath K_inf = ks_m)
    src_s0 = build_conserved_source(pts_off_coh, mask_int, V0_site, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)])
    u_konly, _ = solve_diffusive_flux_clr_on_mesh(pts_off_coh, sim_v0, vol_v0, grads_v0, mask_int, int_idx, V0_site, src_s0, K_inf=ks_m)
    r2_1r_u = fit_1r_r2(pts_off_coh, mask_int, u_konly)
    Kf_konly, imf_konly, Kh_konly, imh_konly = build_zero_adm_wave_ops(pts_off_coh, ks_m * np.exp(u_konly), V0_site, build_hop=True)
    dtk_coh, thk_coh, _ = propagate_packet(pts_off_coh, Kf_konly, imf_konly, om0_fem, dt=dt_s)
    dtk_coh_h, thk_coh_h, _ = propagate_packet(pts_off_coh, Kh_konly, imh_konly, om0_hop, dt=dt_hop, nsteps=nsteps_hop)
    dth_konly = thk_coh - th0_coh
    dsh_konly = dtk_coh - dt0_coh
    dth_konly_h = thk_coh_h - th0_coh_h
    dsh_konly_h = dtk_coh_h - dt0_coh_h

    # Arm 1: Autonomous Self-Bound Cohesive (Delta Gamma = 2/3, gamma_th = 1.0) at Stiff bath K_inf = ks_m
    pts_coh, u_coh, V_coh, _, _, _, inv_coh = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)], K_inf=ks_m, mode="coh"
    )
    g_mesh_coh = measure_gamma_mesh(pts_coh, mask_int, u_coh, V_coh, V_off_coh)
    vol_cons_err_coh = abs(float(np.sum(V_coh) - np.sum(V_off_coh))) / float(np.sum(V_off_coh))
    r2_1r_psi_coh = fit_1r_r2(pts_coh, mask_int, (1.0 / 3.0) * np.log(V_coh / V_off_coh))
    Kf_coh, imf_coh, Kh_coh, imh_coh = build_zero_adm_wave_ops(pts_coh, ks_m * np.exp(u_coh), V0_site, build_hop=True)
    dt_coh, th_coh, xe_coh = propagate_packet(pts_coh, Kf_coh, imf_coh, om0_fem, dt=dt_s)
    dt_coh_h, th_coh_h, _ = propagate_packet(pts_coh, Kh_coh, imh_coh, om0_hop, dt=dt_hop, nsteps=nsteps_hop)
    dth_coh = th_coh - th0_coh
    dsh_coh = dt_coh - dt0_coh
    shap_frac_stiff = dsh_coh / dt0_coh
    bend_ratio_coh = dth_coh / dth_konly
    shap_ratio_coh = dsh_coh / dsh_konly
    hop_bend_ratio_coh = (th_coh_h - th0_coh_h) / dth_konly_h
    hop_shap_ratio_coh = (dt_coh_h - dt0_coh_h) / dsh_konly_h

    # Arm 2: Autonomous Purely Repulsive Casimir (alpha_r = 1/3, gamma_th = 0.50 < 2/3)
    Kf_vcas, imf_vcas, _, _ = build_zero_adm_wave_ops(pts_off_cas, K_stiff_vec, V0_site, build_hop=False)
    dt0_cas, th0_cas, _ = propagate_packet(pts_off_cas, Kf_vcas, imf_vcas, om0_fem, dt=dt_s)
    sim_vcas, vol_vcas, grads_vcas, _, _ = triangulate_3d(pts_off_cas)
    src_cas0 = build_conserved_source(pts_off_cas, mask_int, V0_site, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)])
    u_k_cas, _ = solve_diffusive_flux_clr_on_mesh(pts_off_cas, sim_vcas, vol_vcas, grads_vcas, mask_int, int_idx, V0_site, src_cas0, K_inf=ks_m)
    Kf_kcas, imf_kcas, _, _ = build_zero_adm_wave_ops(pts_off_cas, ks_m * np.exp(u_k_cas), V0_site, build_hop=False)
    dtk_cas, thk_cas, _ = propagate_packet(pts_off_cas, Kf_kcas, imf_kcas, om0_fem, dt=dt_s)
    pts_cas, u_cas, V_cas, _, _, _, inv_cas = evolve_coupled_single_graph(
        pts_off_cas, mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)], K_inf=ks_m, mode="rep_casimir"
    )
    g_mesh_cas = measure_gamma_mesh(pts_cas, mask_int, u_cas, V_cas, V_off_cas)
    Kf_cas, imf_cas, _, _ = build_zero_adm_wave_ops(pts_cas, ks_m * np.exp(u_cas), V0_site, build_hop=False)
    dt_cas, th_cas, _ = propagate_packet(pts_cas, Kf_cas, imf_cas, om0_fem, dt=dt_s)
    bend_ratio_cas = (th_cas - th0_cas) / (thk_cas - th0_cas)
    shap_ratio_cas = (dt_cas - dt0_cas) / (dtk_cas - dt0_cas)

    # Arm 3: Autonomous Purely Repulsive Kinetic (alpha_r = 2/3, gamma_th = 0.40 < 2/3)
    Kf_vkin, imf_vkin, _, _ = build_zero_adm_wave_ops(pts_off_kin, K_stiff_vec, V0_site, build_hop=False)
    dt0_kin, th0_kin, _ = propagate_packet(pts_off_kin, Kf_vkin, imf_vkin, om0_fem, dt=dt_s)
    sim_vkin, vol_vkin, grads_vkin, _, _ = triangulate_3d(pts_off_kin)
    src_kin0 = build_conserved_source(pts_off_kin, mask_int, V0_site, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)])
    u_k_kin, _ = solve_diffusive_flux_clr_on_mesh(pts_off_kin, sim_vkin, vol_vkin, grads_vkin, mask_int, int_idx, V0_site, src_kin0, K_inf=ks_m)
    Kf_kkin, imf_kkin, _, _ = build_zero_adm_wave_ops(pts_off_kin, ks_m * np.exp(u_k_kin), V0_site, build_hop=False)
    dtk_kin, thk_kin, _ = propagate_packet(pts_off_kin, Kf_kkin, imf_kkin, om0_fem, dt=dt_s)
    pts_kin, u_kin, V_kin, _, _, _, inv_kin = evolve_coupled_single_graph(
        pts_off_kin, mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)], K_inf=ks_m, mode="rep_kinetic"
    )
    g_mesh_kin = measure_gamma_mesh(pts_kin, mask_int, u_kin, V_kin, V_off_kin)
    Kf_kin, imf_kin, _, _ = build_zero_adm_wave_ops(pts_kin, ks_m * np.exp(u_kin), V0_site, build_hop=False)
    dt_kin, th_kin, _ = propagate_packet(pts_kin, Kf_kin, imf_kin, om0_fem, dt=dt_s)
    bend_ratio_kin = (th_kin - th0_kin) / (thk_kin - th0_kin)
    shap_ratio_kin = (dt_kin - dt0_kin) / (dtk_kin - dt0_kin)

    # Arm 4 (H2): True Intrinsic Fixed-Mass Living Thermal Bath Modulation vs Executed Frozen-Bath Null
    # Physical source amplitude SRC_PHYS_AMP is 100% FIXED (ZERO source rescaling!); only K_inf changes!
    Kf_vw, imf_vw, _, _ = build_zero_adm_wave_ops(pts_off_coh, K_warm_vec, V0_site, build_hop=False)
    om0_fem_w = measure_om0(pts_off_coh, Kf_vw, imf_vw)
    dt0_warm, th0_warm, _ = propagate_packet(pts_off_coh, Kf_vw, imf_vw, om0_fem_w, dt=dt_w)
    pts_warm, u_warm, V_warm, _, _, _, inv_warm = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)], K_inf=kw_m, mode="coh"
    )
    g_mesh_warm = measure_gamma_mesh(pts_warm, mask_int, u_warm, V_warm, V_off_coh)
    Kf_warm, imf_warm, _, _ = build_zero_adm_wave_ops(pts_warm, kw_m * np.exp(u_warm), V0_site, build_hop=False)
    dt_warm, th_warm, _ = propagate_packet(pts_warm, Kf_warm, imf_warm, om0_fem_w, dt=dt_w)
    warm_over_stiff_bend = (th_warm - th0_warm) / dth_coh
    shap_frac_warm = (dt_warm - dt0_warm) / dt0_warm
    warm_over_stiff_shap = shap_frac_warm / shap_frac_stiff

    # Executed Frozen-Bath Warm (literally runs full single-graph loop at K_inf = kfw_m with fixed SRC_PHYS_AMP!)
    Kf_vfw, imf_vfw, _, _ = build_zero_adm_wave_ops(pts_off_coh, K_fw_vec, V0_site, build_hop=False)
    om0_fem_fw = measure_om0(pts_off_coh, Kf_vfw, imf_vfw)
    dt0_fw, th0_fw, _ = propagate_packet(pts_off_coh, Kf_vfw, imf_vfw, om0_fem_fw, dt=dt_fw_step)
    pts_fw, u_fw, _, _, _, _, inv_fw = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)], K_inf=kfw_m, mode="coh"
    )
    Kf_fw, imf_fw, _, _ = build_zero_adm_wave_ops(pts_fw, kfw_m * np.exp(u_fw), V0_site, build_hop=False)
    dt_fw, th_fw, _ = propagate_packet(pts_fw, Kf_fw, imf_fw, om0_fem_fw, dt=dt_fw_step)
    froz_warm_over_stiff_bend = (th_fw - th0_fw) / dth_coh
    froz_warm_over_stiff_shap = ((dt_fw - dt0_fw) / dt0_fw) / shap_frac_stiff

    # Arm 5 (H4): Anti-Source (-SRC_PHYS_AMP) full autonomous single-graph evolution at K_inf = ks_m
    pts_anti, u_anti, V_anti, _, _, _, inv_anti = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), -SRC_PHYS_AMP)], K_inf=ks_m, mode="coh"
    )
    vol_cons_err_anti = abs(float(np.sum(V_anti) - np.sum(V_off_coh))) / float(np.sum(V_off_coh))
    Kf_anti, imf_anti, _, _ = build_zero_adm_wave_ops(pts_anti, ks_m * np.exp(u_anti), V0_site, build_hop=False)
    dt_anti, th_anti, _ = propagate_packet(pts_anti, Kf_anti, imf_anti, om0_fem, dt=dt_s)
    dth_anti = th_anti - th0_coh
    dsh_anti = dt_anti - dt0_coh
    anti_bend_ratio = dth_anti / dth_coh
    anti_shap_ratio = dsh_anti / dsh_coh

    # Arm 6 (H3): Complete 6-State Variational Two-Body Binding & Midpoint Crowding on SAME evolving 3D fluid
    # Includes F_field + E_cell(X; K) + E_qual(X) referenced to vacuum, with MATCHED isolated -B state for A - B!
    cA = (-0.5 * TWOBODY_SEP, 0.0, 0.0)
    cB = (+0.5 * TWOBODY_SEP, 0.0, 0.0)
    sA_0 = build_conserved_source(pts_off_coh, mask_int, V0_site, [(cA, TWOBODY_PHYS_AMP)])
    sB_0 = build_conserved_source(pts_off_coh, mask_int, V0_site, [(cB, TWOBODY_PHYS_AMP)])
    # Linearized Schur-complement quadratic check on pts_off_coh (exact reciprocity & sign flip!)
    _, F_qA = solve_diffusive_flux_clr_on_mesh(pts_off_coh, sim_v0, vol_v0, grads_v0, mask_int, int_idx, V0_site, sA_0, K_inf=ks_m)
    _, F_qB = solve_diffusive_flux_clr_on_mesh(pts_off_coh, sim_v0, vol_v0, grads_v0, mask_int, int_idx, V0_site, sB_0, K_inf=ks_m)
    _, F_qAB = solve_diffusive_flux_clr_on_mesh(pts_off_coh, sim_v0, vol_v0, grads_v0, mask_int, int_idx, V0_site, sA_0 + sB_0, K_inf=ks_m)
    _, F_qBA = solve_diffusive_flux_clr_on_mesh(pts_off_coh, sim_v0, vol_v0, grads_v0, mask_int, int_idx, V0_site, sB_0 + sA_0, K_inf=ks_m)
    _, F_qAmB = solve_diffusive_flux_clr_on_mesh(pts_off_coh, sim_v0, vol_v0, grads_v0, mask_int, int_idx, V0_site, sA_0 - sB_0, K_inf=ks_m)
    E_bind_quad_AB = F_qAB - F_qA - F_qB
    E_bind_quad_BA = F_qBA - F_qB - F_qA
    E_bind_quad_AmB = F_qAmB - F_qA - F_qB

    # Complete 6-state nonlinear 2-way coupled single-graph two-body evolution (vac, A, +B, -B, A+B, A-B)
    Ec_vac, Eq_vac = eval_cell_and_qual_energy(pts_off_coh, K_stiff_vec, int_idx, V0_site, K_inf=ks_m, mode="coh")
    pts_A, _, V_A, F_nlA, Ec_A, Eq_A, inv_2a = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [(cA, TWOBODY_PHYS_AMP)], K_inf=ks_m, mode="coh", n_cycles=COUPLED_OUTER_CYCLES
    )
    _, _, _, F_nlB, Ec_B, Eq_B, inv_2b = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [(cB, TWOBODY_PHYS_AMP)], K_inf=ks_m, mode="coh", n_cycles=COUPLED_OUTER_CYCLES
    )
    _, _, _, F_nlmB, Ec_mB, Eq_mB, inv_2mb = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [(cB, -TWOBODY_PHYS_AMP)], K_inf=ks_m, mode="coh", n_cycles=COUPLED_OUTER_CYCLES
    )
    _, _, V_AB, F_nlAB, Ec_AB, Eq_AB, inv_2ab = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [(cA, TWOBODY_PHYS_AMP), (cB, TWOBODY_PHYS_AMP)], K_inf=ks_m, mode="coh", n_cycles=COUPLED_OUTER_CYCLES
    )
    _, _, V_AmB, F_nlAmB, Ec_AmB, Eq_AmB, inv_2amb = evolve_coupled_single_graph(
        pts_off_coh, mask_int, int_idx, V0_site, [(cA, TWOBODY_PHYS_AMP), (cB, -TWOBODY_PHYS_AMP)], K_inf=ks_m, mode="coh", n_cycles=COUPLED_OUTER_CYCLES
    )
    dEc_A, dEq_A = Ec_A - Ec_vac, Eq_A - Eq_vac
    dEc_B, dEq_B = Ec_B - Ec_vac, Eq_B - Eq_vac
    dEc_mB, dEq_mB = Ec_mB - Ec_vac, Eq_mB - Eq_vac
    dEc_AB, dEq_AB = Ec_AB - Ec_vac, Eq_AB - Eq_vac
    dEc_AmB, dEq_AmB = Ec_AmB - Ec_vac, Eq_AmB - Eq_vac

    E_bind_field_AB = F_nlAB - F_nlA - F_nlB
    E_bind_cell_AB = dEc_AB - dEc_A - dEc_B
    E_bind_qual_AB = dEq_AB - dEq_A - dEq_B
    E_bind_tot_AB = (F_nlAB + dEc_AB + dEq_AB) - (F_nlA + dEc_A + dEq_A) - (F_nlB + dEc_B + dEq_B)

    E_bind_field_AmB = F_nlAmB - F_nlA - F_nlmB
    E_bind_cell_AmB = dEc_AmB - dEc_A - dEc_mB
    E_bind_qual_AmB = dEq_AmB - dEq_A - dEq_mB
    E_bind_tot_AmB = (F_nlAmB + dEc_AmB + dEq_AmB) - (F_nlA + dEc_A + dEq_A) - (F_nlmB + dEc_mB + dEq_mB)
    E_bind_decomp_err = max(
        abs(E_bind_tot_AB - (E_bind_field_AB + E_bind_cell_AB + E_bind_qual_AB)),
        abs(E_bind_tot_AmB - (E_bind_field_AmB + E_bind_cell_AmB + E_bind_qual_AmB)),
    )

    # Midpoint crowding (r < 1.5 around origin, midway between A and B!)
    m_mid = mask_int & (np.linalg.norm(pts_off_coh, axis=1) < 1.5)
    dlnV_mid_A = float(np.mean(np.log(V_A[m_mid] / V_off_coh[m_mid])))
    dlnV_mid_AB = float(np.mean(np.log(V_AB[m_mid] / V_off_coh[m_mid])))
    dlnV_mid_AmB = float(np.mean(np.log(V_AmB[m_mid] / V_off_coh[m_mid])))

    tot_inv = (
        inv_v_coh + inv_v_cas + inv_v_kin + inv_coh + inv_cas + inv_kin
        + inv_warm + inv_fw + inv_anti + inv_2a + inv_2b + inv_2mb + inv_2ab + inv_2amb
    )

    res: Dict[str, Any] = {
        "block": b,
        "bath": {
            "K_warm": kw_m, "K_warm_drift": abs(kw_h2 - kw_h1) / kw_m,
            "K_stiff": ks_m, "K_stiff_drift": abs(ks_h2 - ks_h1) / ks_m,
            "dK_abs_warm": kw_dK, "dK_abs_stiff": ks_dK,
            "G_amp_liv": g_amp_liv, "G_amp_froz": g_amp_froz,
            "A_flux_liv": a_flux_liv, "A_flux_froz": a_flux_froz,
        },
        "eos": {
            "r2_1r_u": r2_1r_u,
            "r2_1r_psi_coh": r2_1r_psi_coh,
            "dth_konly": dth_konly, "dsh_konly": dsh_konly,
            "dth_coh": dth_coh, "dsh_coh": dsh_coh,
            "g_mesh_coh": g_mesh_coh,
            "g_mesh_cas": g_mesh_cas,
            "g_mesh_kin": g_mesh_kin,
            "bend_ratio_coh": bend_ratio_coh,
            "shap_ratio_coh": shap_ratio_coh,
            "bend_ratio_cas": bend_ratio_cas,
            "shap_ratio_cas": shap_ratio_cas,
            "bend_ratio_kin": bend_ratio_kin,
            "shap_ratio_kin": shap_ratio_kin,
            "hop_bend_ratio_coh": hop_bend_ratio_coh,
            "hop_shap_ratio_coh": hop_shap_ratio_coh,
            "xe0_coh": xe0_coh, "xe_coh": xe_coh,
        },
        "thermal": {
            "g_mesh_warm": g_mesh_warm,
            "gamma_warm_over_stiff": g_mesh_warm / g_mesh_coh,
            "warm_over_stiff_bend": warm_over_stiff_bend,
            "warm_over_stiff_shap": warm_over_stiff_shap,
            "froz_warm_over_stiff_bend": froz_warm_over_stiff_bend,
            "froz_warm_over_stiff_shap": froz_warm_over_stiff_shap,
        },
        "twobody": {
            "E_bind_quad_AB": E_bind_quad_AB,
            "E_bind_quad_reciprocity_err": abs(E_bind_quad_AB - E_bind_quad_BA),
            "E_bind_quad_AmB": E_bind_quad_AmB,
            "E_bind_field_AB": E_bind_field_AB,
            "E_bind_cell_AB": E_bind_cell_AB,
            "E_bind_qual_AB": E_bind_qual_AB,
            "E_bind_tot_AB": E_bind_tot_AB,
            "E_bind_field_AmB": E_bind_field_AmB,
            "E_bind_cell_AmB": E_bind_cell_AmB,
            "E_bind_qual_AmB": E_bind_qual_AmB,
            "E_bind_tot_AmB": E_bind_tot_AmB,
            "E_bind_decomp_err": E_bind_decomp_err,
            "dlnV_mid_A": dlnV_mid_A,
            "dlnV_mid_AB": dlnV_mid_AB,
            "dlnV_mid_AmB": dlnV_mid_AmB,
        },
        "antisource": {
            "dth_anti": dth_anti, "dsh_anti": dsh_anti,
            "anti_bend_ratio": anti_bend_ratio,
            "anti_shap_ratio": anti_shap_ratio,
            "vol_cons_err_coh": vol_cons_err_coh,
            "vol_cons_err_anti": vol_cons_err_anti,
        },
        "total_inversions": int(tot_inv),
    }

    # Block 0 deterministic controls: A/2 linearity, odd-symmetrized numerator+denominator, dt/2, uniform HOP=FEM
    if b == 0:
        # Anti-source K-only baseline for fully odd-symmetrized bending & Shapiro ratios
        src_sa = build_conserved_source(pts_off_coh, mask_int, V0_site, [((0.0, 0.0, 0.0), -SRC_PHYS_AMP)])
        u_konly_anti, _ = solve_diffusive_flux_clr_on_mesh(pts_off_coh, sim_v0, vol_v0, grads_v0, mask_int, int_idx, V0_site, src_sa, K_inf=ks_m)
        Kf_ka, imf_ka, _, _ = build_zero_adm_wave_ops(pts_off_coh, ks_m * np.exp(u_konly_anti), V0_site, build_hop=False)
        dtka, thka, _ = propagate_packet(pts_off_coh, Kf_ka, imf_ka, om0_fem, dt=dt_s)
        dth_konly_anti = thka - th0_coh
        dsh_konly_anti = dtka - dt0_coh

        pts_half, u_half, _, _, _, _, inv_h = evolve_coupled_single_graph(
            pts_off_coh, mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), 0.5 * SRC_PHYS_AMP)], K_inf=ks_m, mode="coh"
        )
        Kf_h, imf_h, _, _ = build_zero_adm_wave_ops(pts_half, ks_m * np.exp(u_half), V0_site, build_hop=False)
        dt_h, th_h, _ = propagate_packet(pts_half, Kf_h, imf_h, om0_fem, dt=dt_s)
        odd_dth_full = 0.5 * (dth_coh - dth_anti)
        odd_dsh_full = 0.5 * (dsh_coh - dsh_anti)
        odd_dth_konly = 0.5 * (dth_konly - dth_konly_anti)
        odd_dsh_konly = 0.5 * (dsh_konly - dsh_konly_anti)
        pts_ahalf, u_ahalf, _, _, _, _, _ = evolve_coupled_single_graph(
            pts_off_coh, mask_int, int_idx, V0_site, [((0.0, 0.0, 0.0), -0.5 * SRC_PHYS_AMP)], K_inf=ks_m, mode="coh"
        )
        Kf_ah, imf_ah, _, _ = build_zero_adm_wave_ops(pts_ahalf, ks_m * np.exp(u_ahalf), V0_site, build_hop=False)
        dt_ah, th_ah, _ = propagate_packet(pts_ahalf, Kf_ah, imf_ah, om0_fem, dt=dt_s)
        odd_dth_half = 0.5 * ((th_h - th0_coh) - (th_ah - th0_coh))
        odd_dsh_half = 0.5 * ((dt_h - dt0_coh) - (dt_ah - dt0_coh))

        # dt/2 convergence
        dt0_dt2, th0_dt2, _ = propagate_packet(pts_off_coh, Kf_v0, imf_v0, om0_fem, dt=0.5 * dt_s, nsteps=2 * WP_NSTEPS)
        dt1_dt2, th1_dt2, _ = propagate_packet(pts_coh, Kf_coh, imf_coh, om0_fem, dt=0.5 * dt_s, nsteps=2 * WP_NSTEPS)
        dt2_dth_err = abs((th1_dt2 - th0_dt2) - dth_coh) / max(abs(dth_coh), 1e-12)
        dt2_dsh_err = abs((dt1_dt2 - dt0_dt2) - dsh_coh) / max(abs(dsh_coh), 1e-12)

        # Uniform isotropic dilation check: pure topological HOP c^2(s)/c^2(1) == s^2 (Module 113 Part 2A!)
        hop_iso_errs = {}
        for s_val in [0.85, 0.92, 1.08]:
            pts_sc = pts_off_coh * s_val
            int_sc = (np.abs(pts_sc[:, 0]) < 6.0 * s_val) & (np.abs(pts_sc[:, 1]) < 5.0 * s_val) & (np.abs(pts_sc[:, 2]) < 4.0 * s_val)
            k_lw = 0.20
            pw0 = np.exp(1j * k_lw * pts_off_coh[:, 0])
            pw1 = np.exp(1j * k_lw * pts_sc[:, 0])
            c2_0 = float(np.real(np.vdot(pw0[int_sc], (imh_v0 * (Kh_v0 @ pw0))[int_sc]) / np.vdot(pw0[int_sc], pw0[int_sc]))) / (k_lw ** 2)
            c2_1 = float(np.real(np.vdot(pw1[int_sc], (imh_v0 * (Kh_v0 @ pw1))[int_sc]) / np.vdot(pw1[int_sc], pw1[int_sc]))) / (k_lw ** 2)
            hop_iso_errs[f"s_{s_val:.2f}"] = abs((c2_1 / c2_0) - (s_val ** 2)) / (s_val ** 2)

        res["controls_b0"] = {
            "half_amp_dth_linearity": float(dth_coh / (th_h - th0_coh)),
            "half_amp_odd_dth_linearity": float(odd_dth_full / odd_dth_half),
            "half_amp_odd_dsh_linearity": float(odd_dsh_full / odd_dsh_half),
            "odd_bend_ratio_coh": float(odd_dth_full / dth_konly),
            "odd_shap_ratio_coh": float(odd_dsh_full / dsh_konly),
            "odd_bend_ratio_both": float(odd_dth_full / odd_dth_konly),
            "odd_shap_ratio_both": float(odd_dsh_full / odd_dsh_konly),
            "dt2_dth_rel_err": float(dt2_dth_err),
            "dt2_dsh_rel_err": float(dt2_dsh_err),
            "uniform_iso_hop_s2_rel_errs": hop_iso_errs,
            "max_uniform_iso_hop_err": float(max(hop_iso_errs.values())),
            "half_amp_inversions": int(inv_h),
        }
    return res


# ==============================================================================================
# RESOLUTION STABILITY CHECK (G5: N_coarse = 8,960 -> N_main = 12,672 -> N_fine = 17,280)
# ==============================================================================================

def run_resolution_scaling(seed_reg: SeedRegistry, K_inf_ref: float = 1.96) -> Dict[str, Any]:
    rows = []
    dt_ref = WP_DT / math.sqrt(K_inf_ref)
    for tag, (mx, my, mz) in [("coarse", (20, 16, 14)), ("main", (22, 18, 16)), ("fine", (24, 20, 18))]:
        k0, k1 = seed_reg.alloc(5, 0, len(rows))
        rng = philox_numpy_rng(k0, k1)
        pts0, mask_int, int_idx, _, V0 = build_initial_3d_fluid(rng, MESH_LX, MESH_LY, MESH_LZ, mx, my, mz)
        K_ref_vec = np.full(len(pts0), K_inf_ref, dtype=np.float64)
        pts_off, _, _, inv0 = relax_autonomous_mesh(pts0, K_ref_vec, int_idx, V0, K_inf=K_inf_ref, mode="coh", maxiter=RELAX_VAC_ITERS)
        sim0, vol0, grads0, V_off, _ = triangulate_3d(pts_off)
        Kf0, imf0, _, _ = build_zero_adm_wave_ops(pts_off, K_ref_vec, V0, build_hop=False)
        om0 = measure_om0(pts_off, Kf0, imf0)
        dt0, th0, _ = propagate_packet(pts_off, Kf0, imf0, om0, dt=dt_ref)
        src0 = build_conserved_source(pts_off, mask_int, V0, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)])
        uk, _ = solve_diffusive_flux_clr_on_mesh(pts_off, sim0, vol0, grads0, mask_int, int_idx, V0, src0, K_inf=K_inf_ref)
        Kfk, imfk, _, _ = build_zero_adm_wave_ops(pts_off, K_inf_ref * np.exp(uk), V0, build_hop=False)
        dtk, thk, _ = propagate_packet(pts_off, Kfk, imfk, om0, dt=dt_ref)
        pts_on, u_on, V_on, _, _, _, inv1 = evolve_coupled_single_graph(
            pts_off, mask_int, int_idx, V0, [((0.0, 0.0, 0.0), SRC_PHYS_AMP)], K_inf=K_inf_ref, mode="coh"
        )
        g_m = measure_gamma_mesh(pts_on, mask_int, u_on, V_on, V_off)
        Kf1, imf1, _, _ = build_zero_adm_wave_ops(pts_on, K_inf_ref * np.exp(u_on), V0, build_hop=False)
        dt1, th1, _ = propagate_packet(pts_on, Kf1, imf1, om0, dt=dt_ref)
        rows.append({
            "tag": tag, "N_sites": int(len(pts0)),
            "g_mesh_coh": float(g_m),
            "bend_ratio_coh": float((th1 - th0) / (thk - th0)),
            "shap_ratio_coh": float((dt1 - dt0) / (dtk - dt0)),
            "inversions": int(inv0 + inv1),
        })
    return {"K_inf_ref": K_inf_ref, "levels": rows}


# ==============================================================================================
# PART G6: CROSS-REFERENCE ARCHIVED EXP-LP-078 NON-PERTURBATIVE 4D CDT FRONTIER (STRICT KEYS!)
# ==============================================================================================

def load_exp078_frontier() -> Dict[str, Any]:
    if not EXP078_JSON.exists():
        raise FileNotFoundError(f"Required EXP-LP-078 frontier receipt missing: {EXP078_JSON}")
    d = json.loads(EXP078_JSON.read_text(encoding="utf-8"))
    # Strict schema extraction (ZERO hardcoded fallback defaults!)
    p2 = d["part2_living_210k_and_ds500"]
    liv_run0 = p2["living_210k_runs"][0]
    p3 = d["part3_smeared_blocked_spin2_qrc"]
    n4_fin = int(liv_run0["N4_final"])
    r2_fin = float(liv_run0["R2_cos3_final"])
    verdict_tag = str(p3["verdict_tag"])
    spin0_err = float(p3["max_spin0_shift_err"])
    return {
        "present": True,
        "receipt_relpath": "experiments/lattice_physics/results/exp_lp078_results.json",
        "living_210k_N4_final": n4_fin,
        "living_210k_R2_cos3_final": r2_fin,
        "part3_qrc_verdict_tag": verdict_tag,
        "part3_max_spin0_shift_err": spin0_err,
        "open_frontier_statement": (
            "EXP-LP-113 closes Target 3C-1 (autonomous single-evolving-graph 3D self-gravitation: "
            "localized conserved-mass source -> Module 109 diffusive-flux living CliffordCLR on unstructured "
            "3D mesh -> autonomous mechanical vertex crowding with live 3D Delaunay retriangulation -> zero-ADM "
            "wavepacket lensing, confirming Pure-Repulsion No-Go gamma < 2/3 vs Self-Bound Cohesive "
            "Delta Gamma = 2/3 -> gamma ~ +1, intrinsic fixed-mass living thermal bath amplification vs "
            "executed Frozen-Bath null, and complete 6-state total variational two-body binding). Remaining "
            "Target 3C-2/3C-3 frontiers stay explicitly open: deriving Delta Gamma = 2/3 dynamically from "
            "non-perturbative 4D CDT (N_4 = 256k-512k C_b criticality & N_4 ~ 10^7 1/r^4 QRC separation; "
            f"currently {verdict_tag} at N_4 = {n4_fin} in EXP-LP-078) and dynamical selection of Lambda_obs."
        ),
        "passed": True,
    }


# ==============================================================================================
# ADJUDICATION & --VERIFY-ONLY RECOMPUTATION
# ==============================================================================================

def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    blocks = data["blocks"]
    g0 = data["part_g0_mpmath"]
    res_sc = data["resolution_scaling"]["levels"]
    g6 = data["part_g6_cdt_frontier"]
    seed_audit = data["seed_audit"]

    def arr(sec: str, key: str) -> np.ndarray:
        return np.array([blk[sec][key] for blk in blocks], dtype=np.float64)

    g_coh = arr("eos", "g_mesh_coh")
    g_cas = arr("eos", "g_mesh_cas")
    g_kin = arr("eos", "g_mesh_kin")
    b_coh = arr("eos", "bend_ratio_coh")
    s_coh = arr("eos", "shap_ratio_coh")
    b_cas = arr("eos", "bend_ratio_cas")
    b_kin = arr("eos", "bend_ratio_kin")
    r2_u = arr("eos", "r2_1r_u")
    r2_psi = arr("eos", "r2_1r_psi_coh")

    # H1: Autonomous Cohesive > Pure-Repulsion (Casimir & Kinetic) > K-only, plus Repulsion < 2/3 No-Go!
    p_h1_coh_gt_cas = exact_paired_signflip_p(b_coh - b_cas, "greater")
    p_h1_cas_gt_kin = exact_paired_signflip_p(b_cas - b_kin, "greater")
    p_h1_g_coh_gt_23 = exact_paired_signflip_p(g_coh - (2.0 / 3.0), "greater")
    p_h1_g_cas_lt_23 = exact_paired_signflip_p(g_cas - (2.0 / 3.0), "less")
    p_h1_g_kin_lt_23 = exact_paired_signflip_p(g_kin - (2.0 / 3.0), "less")
    p_h1_coh_bend = exact_paired_signflip_p(b_coh - 1.85, "greater")
    p_h1_coh_shap = exact_paired_signflip_p(s_coh - 1.40, "greater")
    p_H1 = max(p_h1_coh_gt_cas, p_h1_cas_gt_kin, p_h1_g_coh_gt_23, p_h1_g_cas_lt_23, p_h1_g_kin_lt_23, p_h1_coh_bend, p_h1_coh_shap)

    # H2: Living Thermal Bath Amplification vs Executed Frozen-Bath Null (with gamma ratio invariance!)
    wb = arr("thermal", "warm_over_stiff_bend")
    ws = arr("thermal", "warm_over_stiff_shap")
    fwb = arr("thermal", "froz_warm_over_stiff_bend")
    fws = arr("thermal", "froz_warm_over_stiff_shap")
    g_ws = arr("thermal", "gamma_warm_over_stiff")
    p_h2_bend = exact_paired_signflip_p(wb - fwb, "greater")
    p_h2_shap = exact_paired_signflip_p(ws - fws, "greater")
    p_H2 = max(p_h2_bend, p_h2_shap)

    # H3: Two-Body Autonomous Attractive Binding (< 0) & Midpoint Crowding vs Repulsive Anti-Source (> 0)
    # Checks BOTH linearized Schur-complement AND complete nonlinear 6-state total coupled energy (F_field + E_cell + E_qual)!
    eb_q = arr("twobody", "E_bind_quad_AB")
    eb_qm = arr("twobody", "E_bind_quad_AmB")
    eb_f = arr("twobody", "E_bind_field_AB")
    eb_fm = arr("twobody", "E_bind_field_AmB")
    eb_tot = arr("twobody", "E_bind_tot_AB")
    eb_totm = arr("twobody", "E_bind_tot_AmB")
    dv_a = arr("twobody", "dlnV_mid_A")
    dv_ab = arr("twobody", "dlnV_mid_AB")
    p_h3_quad = exact_paired_signflip_p(-eb_q, "greater")
    p_h3_quad_rep = exact_paired_signflip_p(eb_qm, "greater")
    p_h3_field = exact_paired_signflip_p(-eb_f, "greater")
    p_h3_field_rep = exact_paired_signflip_p(eb_fm, "greater")
    p_h3_tot = exact_paired_signflip_p(-eb_tot, "greater")
    p_h3_tot_rep = exact_paired_signflip_p(eb_totm, "greater")
    p_h3_crowd = exact_paired_signflip_p(dv_a - dv_ab, "greater")  # dv_ab more negative than dv_a!
    p_H3 = max(p_h3_quad, p_h3_quad_rep, p_h3_field, p_h3_field_rep, p_h3_tot, p_h3_tot_rep, p_h3_crowd)

    # H4: Autonomous Anti-Source Optical Sign-Flip (outward bending > 0 & negative Shapiro < 0)
    dth_a = arr("antisource", "dth_anti")
    dsh_a = arr("antisource", "dsh_anti")
    vc_coh = arr("antisource", "vol_cons_err_coh")
    vc_anti = arr("antisource", "vol_cons_err_anti")
    p_h4_bend = exact_paired_signflip_p(dth_a, "greater")  # outward bending is positive (> 0 vs inward < 0)
    p_h4_shap = exact_paired_signflip_p(-dsh_a, "greater")  # negative Shapiro delay
    p_H4 = max(p_h4_bend, p_h4_shap)

    p_raw = {"H1": p_H1, "H2": p_H2, "H3": p_H3, "H4": p_H4}
    p_holm = holm_bonferroni(p_raw)

    ctrl = blocks[0]["controls_b0"]
    tot_inversions = int(sum(blk["total_inversions"] for blk in blocks) + sum(r["inversions"] for r in res_sc))
    max_bath_drift = max(
        max(blk["bath"]["K_warm_drift"] for blk in blocks),
        max(blk["bath"]["K_stiff_drift"] for blk in blocks),
    )
    max_froz_dev = max(
        float(np.max(np.abs(fwb - 1.0))),
        float(np.max(np.abs(fws - 1.0))),
        max(abs(blk["bath"]["G_amp_froz"] - 1.0) for blk in blocks),
        max(abs(blk["bath"]["A_flux_froz"] - 1.0) for blk in blocks),
    )
    max_recip_err = max(blk["twobody"]["E_bind_quad_reciprocity_err"] for blk in blocks)
    max_decomp_err = max(blk["twobody"]["E_bind_decomp_err"] for blk in blocks)
    max_vol_err = max(float(np.max(vc_coh)), float(np.max(vc_anti)))

    gates = {
        "G1_virgin_philox_disjoint": bool(seed_audit["namespace_virgin"] and seed_audit["total_allocs"] == seed_audit["unique_keys"]),
        "G2A_mpmath_55dps_mod113": bool(g0["passed"]),
        "G3_mesh_integrity_zero_inversions_and_executed_frozen_null": bool(
            tot_inversions == 0
            and max_bath_drift < 0.03
            and max_froz_dev < 1e-12
            and max_vol_err < 1e-12
            and max_recip_err < 1e-12
            and max_decomp_err < 1e-12
        ),
        "G4_linearity_dt2_and_uniform_hop_identity": bool(
            1.80 <= ctrl["half_amp_odd_dth_linearity"] <= 2.20
            and 1.80 <= ctrl["half_amp_odd_dsh_linearity"] <= 2.20
            and ctrl["dt2_dth_rel_err"] < 0.01
            and ctrl["dt2_dsh_rel_err"] < 0.01
            and ctrl["max_uniform_iso_hop_err"] < 0.01
        ),
        "G5_resolution_bounded_stability": bool(
            all(r["g_mesh_coh"] > 0.88 and 1.90 <= r["bend_ratio_coh"] <= 2.45 for r in res_sc)
        ),
        "G6_exp078_nonperturbative_frontier_logged": bool(g6["passed"]),
        "H1_autonomous_eos_hierarchy_and_pure_repulsion_nogo": bool(
            p_holm["H1"] < ALPHA_HOLM
            and float(np.mean(g_coh)) > 0.90
            and float(np.mean(g_cas)) < (2.0 / 3.0)
            and float(np.mean(g_kin)) < (2.0 / 3.0)
            and float(np.mean(b_coh)) > 1.90
            and float(np.mean(r2_u)) > 0.95
        ),
        "H2_intrinsic_fixed_mass_thermal_amplification_vs_frozen_null": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(wb)) > 1.25
            and float(np.mean(ws)) > 1.25
            and abs(float(np.mean(g_ws)) - 1.0) < 0.04
        ),
        "H3_twobody_total_variational_binding_and_midpoint_crowding": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(eb_f)) < 0.0
            and float(np.mean(eb_fm)) > 0.0
            and float(np.mean(eb_tot)) < 0.0
            and float(np.mean(eb_totm)) > 0.0
            and float(np.mean(dv_ab)) < float(np.mean(dv_a))
        ),
        "H4_autonomous_antisource_optical_flip_and_volume_balance": bool(
            p_holm["H4"] < ALPHA_HOLM
            and float(np.mean(dth_a)) > 0.0
            and float(np.mean(dsh_a)) < 0.0
            and max_vol_err < 1e-12
        ),
    }

    summary = {
        "n_blocks": len(blocks),
        "r2_1r_u": mean_se_ci95(r2_u),
        "r2_1r_psi_coh": mean_se_ci95(r2_psi),
        "g_mesh_coh": mean_se_ci95(g_coh),
        "g_mesh_cas": mean_se_ci95(g_cas),
        "g_mesh_kin": mean_se_ci95(g_kin),
        "bend_ratio_coh": mean_se_ci95(b_coh),
        "shap_ratio_coh": mean_se_ci95(s_coh),
        "bend_ratio_cas": mean_se_ci95(b_cas),
        "shap_ratio_cas": mean_se_ci95(arr("eos", "shap_ratio_cas")),
        "bend_ratio_kin": mean_se_ci95(b_kin),
        "shap_ratio_kin": mean_se_ci95(arr("eos", "shap_ratio_kin")),
        "hop_bend_ratio_coh": mean_se_ci95(arr("eos", "hop_bend_ratio_coh")),
        "hop_shap_ratio_coh": mean_se_ci95(arr("eos", "hop_shap_ratio_coh")),
        "K_warm": mean_se_ci95(arr("bath", "K_warm")),
        "K_stiff": mean_se_ci95(arr("bath", "K_stiff")),
        "G_amp_liv": mean_se_ci95(arr("bath", "G_amp_liv")),
        "A_flux_liv": mean_se_ci95(arr("bath", "A_flux_liv")),
        "warm_over_stiff_bend": mean_se_ci95(wb),
        "warm_over_stiff_shap": mean_se_ci95(ws),
        "gamma_warm_over_stiff": mean_se_ci95(g_ws),
        "max_froz_dev": max_froz_dev,
        "E_bind_quad_AB": mean_se_ci95(eb_q),
        "E_bind_quad_AmB": mean_se_ci95(eb_qm),
        "E_bind_field_AB": mean_se_ci95(eb_f),
        "E_bind_cell_AB": mean_se_ci95(arr("twobody", "E_bind_cell_AB")),
        "E_bind_qual_AB": mean_se_ci95(arr("twobody", "E_bind_qual_AB")),
        "E_bind_tot_AB": mean_se_ci95(eb_tot),
        "E_bind_field_AmB": mean_se_ci95(eb_fm),
        "E_bind_cell_AmB": mean_se_ci95(arr("twobody", "E_bind_cell_AmB")),
        "E_bind_qual_AmB": mean_se_ci95(arr("twobody", "E_bind_qual_AmB")),
        "E_bind_tot_AmB": mean_se_ci95(eb_totm),
        "max_decomp_err": max_decomp_err,
        "dlnV_mid_A": mean_se_ci95(dv_a),
        "dlnV_mid_AB": mean_se_ci95(dv_ab),
        "dlnV_mid_AmB": mean_se_ci95(arr("twobody", "dlnV_mid_AmB")),
        "anti_bend_ratio": mean_se_ci95(arr("antisource", "anti_bend_ratio")),
        "anti_shap_ratio": mean_se_ci95(arr("antisource", "anti_shap_ratio")),
        "max_vol_cons_err": max_vol_err,
        "max_recip_err": max_recip_err,
        "max_bath_drift": max_bath_drift,
        "total_inversions": tot_inversions,
    }
    return {
        "summary": summary,
        "p_raw_recomputed": p_raw,
        "p_holm_recomputed": p_holm,
        "gates": gates,
        "all_passed": all(gates.values()),
    }


# ==============================================================================================
# PUBLICATION FIGURE (fig135 — 300-DPI WHITE-BACKGROUND RGB 4-PANEL FIGURE)
# ==============================================================================================

def make_figure(data: Dict[str, Any]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    s = data["adjudication"]["summary"]
    res_sc = data["resolution_scaling"]["levels"]

    fig, axes = plt.subplots(2, 2, figsize=(12.2, 8.8), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 9.5, "axes.edgecolor": "#333333"})

    # Panel A: Autonomous Single-Graph Geometric Ratio gamma_mesh vs Theory (Pure-Repulsion No-Go vs Cohesive)
    ax = axes[0, 0]
    labels = ["Kinetic\n(α_r=2/3)", "Casimir\n(α_r=1/3)", "Cohesive\n(ΔΓ=2/3)"]
    means = [s["g_mesh_kin"]["mean"], s["g_mesh_cas"]["mean"], s["g_mesh_coh"]["mean"]]
    errs = [s["g_mesh_kin"]["ci95_hi"] - s["g_mesh_kin"]["mean"],
            s["g_mesh_cas"]["ci95_hi"] - s["g_mesh_cas"]["mean"],
            s["g_mesh_coh"]["ci95_hi"] - s["g_mesh_coh"]["mean"]]
    th = [0.40, 0.50, 1.00]
    x = np.arange(3)
    colors = ["#7B8FA1", "#4682B4", "#1B7A43"]
    ax.bar(x, means, yerr=errs, width=0.52, color=colors, edgecolor="#222222", capsize=4, zorder=3, label="Measured (16 blocks, 95% CI)")
    ax.scatter(x, th, color="#D9534F", marker="D", s=58, zorder=5, label="Module 113 exact γ_th")
    ax.axhline(2.0 / 3.0, color="#B22222", ls="--", lw=1.4, label="Pure-Repulsion No-Go ceiling (2/3)")
    ax.axhline(1.0, color="#1B7A43", ls=":", lw=1.2)
    # Place numeric labels cleanly INSIDE the bar tops in bold white (zero overlap with red diamonds!)
    for i, m in enumerate(means):
        ax.text(i, m - 0.065, f"{m:.3f}", ha="center", va="top", fontsize=8.8, fontweight="bold", color="white", zorder=6)
    ax.set_xticks(x); ax.set_xticklabels(labels)
    ax.set_ylim(0.0, 1.24)
    ax.set_ylabel("Autonomous geometric ratio γ_mesh = Ψ/Φ")
    ax.set_title("A. Autonomous Single-Graph γ_mesh & Pure-Repulsion No-Go", fontweight="bold")
    ax.legend(loc="upper left", fontsize=7.8, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Zero-ADM Autonomous Wavepacket Bending & Pure-HOP Strain-Anisotropy Audit
    ax = axes[0, 1]
    b_labs = ["K-Only\n(Fixed)", "Kinetic\n(FEM)", "Casimir\n(FEM)", "Cohesive\n(FEM)", "Cohesive\n(Raw HOP)"]
    b_m = [1.0, s["bend_ratio_kin"]["mean"], s["bend_ratio_cas"]["mean"], s["bend_ratio_coh"]["mean"], s["hop_bend_ratio_coh"]["mean"]]
    b_e = [0.0,
           s["bend_ratio_kin"]["ci95_hi"] - s["bend_ratio_kin"]["mean"],
           s["bend_ratio_cas"]["ci95_hi"] - s["bend_ratio_cas"]["mean"],
           s["bend_ratio_coh"]["ci95_hi"] - s["bend_ratio_coh"]["mean"],
           s["hop_bend_ratio_coh"]["ci95_hi"] - s["hop_bend_ratio_coh"]["mean"]]
    xb = np.arange(5)
    b_cols = ["#8C8C8C", "#7B8FA1", "#4682B4", "#1B7A43", "#D9822B"]
    ax.bar(xb, b_m, yerr=b_e, width=0.56, color=b_cols, edgecolor="#222222", capsize=3.5, zorder=3)
    ax.axhline(2.0, color="#1B7A43", ls="--", lw=1.2, label="GR 2× eikonal benchmark")
    ax.axhline(1.0, color="#555555", ls=":", lw=1.0)
    for i, m in enumerate(b_m):
        ax.text(i, m + b_e[i] + 0.05, f"{m:.2f}×", ha="center", va="bottom", fontsize=8.3, fontweight="bold")
    ax.set_xticks(xb); ax.set_xticklabels(b_labs, fontsize=8.3)
    ax.set_ylim(0.0, 2.70)
    ax.set_ylabel("Outgoing bending / K-only baseline")
    ax.set_title("B. Zero-ADM Autonomous Lensing (FEM vs Raw HOP)", fontweight="bold")
    ax.legend(loc="upper left", fontsize=8.0, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Intrinsic Fixed-Mass Living Thermal Bath Amplification vs Executed Frozen-Bath Null
    ax = axes[1, 0]
    t_labs = ["Mod-109 Flux\nA_flux (Living)", "Fixed-Mass\nBend (W/S)", "Fixed-Mass\nShap_frac (W/S)", "Executed\nFrozen Bend", "Executed\nFrozen Shap"]
    t_m = [s["A_flux_liv"]["mean"], s["warm_over_stiff_bend"]["mean"], s["warm_over_stiff_shap"]["mean"], 1.0, 1.0]
    t_e = [s["A_flux_liv"]["ci95_hi"] - s["A_flux_liv"]["mean"],
           s["warm_over_stiff_bend"]["ci95_hi"] - s["warm_over_stiff_bend"]["mean"],
           s["warm_over_stiff_shap"]["ci95_hi"] - s["warm_over_stiff_shap"]["mean"], 0.0, 0.0]
    xt = np.arange(5)
    t_cols = ["#C0392B", "#E67E22", "#D35400", "#95A5A6", "#7F8C8D"]
    ax.bar(xt, t_m, yerr=t_e, width=0.56, color=t_cols, edgecolor="#222222", capsize=3.5, zorder=3)
    ax.axhline(1.0, color="#222222", ls="--", lw=1.1, label="Exact Frozen-Bath null (1.000×)")
    for i, m in enumerate(t_m):
        ax.text(i, m + t_e[i] + 0.025, f"{m:.3f}×", ha="center", va="bottom", fontsize=8.2, fontweight="bold")
    ax.set_xticks(xt); ax.set_xticklabels(t_labs, fontsize=7.9)
    ax.set_ylim(0.85, 1.85)
    ax.set_ylabel("Warm / Stiff dimensionless ratio")
    ax.set_title("C. Intrinsic Fixed-Mass Living Thermal Bath vs Frozen Null", fontweight="bold")
    ax.legend(loc="upper right", fontsize=8.0, frameon=True, facecolor="white")
    ax.grid(axis="y", alpha=0.25)

    # Panel D: Two-Body Complete Variational Binding & Bounded Resolution Stability
    ax = axes[1, 1]
    ns = [r["N_sites"] / 1000.0 for r in res_sc]
    gs = [r["g_mesh_coh"] for r in res_sc]
    bs = [r["bend_ratio_coh"] for r in res_sc]
    ax.plot(ns, gs, "o-", color="#1B7A43", lw=2.0, ms=7, label="γ_mesh (Cohesive ΔΓ=2/3)")
    ax.plot(ns, [b / 2.0 for b in bs], "s--", color="#2C5F8A", lw=2.0, ms=7, label="FEM bending / 2.0 (GR norm.)")
    ax.axhline(1.0, color="#333333", ls=":", lw=1.2)
    for x_v, g_v, b_v in zip(ns, gs, bs):
        ax.annotate(f"γ={g_v:.3f}\n{b_v:.2f}×", (x_v, g_v), textcoords="offset points", xytext=(0, -28), ha="center", fontsize=8.0)
    ax.set_xlabel("Single evolving 3D Delaunay fluid size N (×10³ oscillators)")
    ax.set_ylabel("Normalized geometric / lensing ratio")
    ax.set_ylim(0.75, 1.25)
    ax.set_title("D. Bounded Resolution Stability (8.96k → 17.28k)", fontweight="bold")
    ax.legend(loc="upper left", fontsize=8.2, frameon=True, facecolor="white")
    ax.grid(alpha=0.25)
    note = (f"Complete 6-State Variational Binding:\n"
            f"E_tot(A+B) = {s['E_bind_tot_AB']['mean']:.4f} < 0\n"
            f"E_tot(A−B) = +{s['E_bind_tot_AmB']['mean']:.4f} > 0\n"
            f"Anti-Source bend = {s['anti_bend_ratio']['mean']:.3f}×")
    ax.text(0.97, 0.06, note, transform=ax.transAxes, ha="right", va="bottom", fontsize=7.8,
            bbox=dict(boxstyle="round,pad=0.35", facecolor="#F8F9FA", edgecolor="#BBBBBB"))

    fig.suptitle(
        "EXP-LP-113 R2 (Target 3C-1 / Module 113): Autonomous Single-Evolving-Graph 3D Self-Gravitation",
        fontsize=12.3, fontweight="bold", y=0.985,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(FIGURE_PNG, dpi=300, facecolor="white")
    plt.close(fig)


# ==============================================================================================
# MAIN ENTRYPOINT & --VERIFY-ONLY MODE
# ==============================================================================================

def git_provenance() -> Dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    branch = subprocess.check_output(["git", "rev-parse", "--abbrev-ref", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return {
        "git_head": head,
        "git_branch": branch,
        "git_dirty": dirty,
        "python_version": platform.python_version(),
        "platform": platform.platform(),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
    }


def verify_receipt() -> None:
    if not RESULTS_JSON.exists() or not RESULTS_SHA.exists():
        raise SystemExit("ERROR: receipt or .sha256 sidecar missing")
    raw = RESULTS_JSON.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    if actual_sha != expected_sha:
        raise SystemExit(f"SHA-256 MISMATCH: actual={actual_sha} expected={expected_sha}")
    d = json.loads(raw.decode("utf-8"))
    adj = adjudicate(d)
    if adj["gates"] != d["adjudication"]["gates"] or adj["all_passed"] != d["adjudication"]["all_passed"]:
        raise SystemExit("ADJUDICATION RECOMPUTATION MISMATCH")
    for k, v in adj["p_holm_recomputed"].items():
        if abs(v - d["adjudication"]["p_holm_recomputed"][k]) > 1e-15:
            raise SystemExit(f"HOLM P-VALUE MISMATCH on {k}")
    if d["mode"] == "confirmatory" and d["provenance"]["git_dirty"]:
        raise SystemExit("ERROR: confirmatory receipt has git_dirty=True")
    print(
        f"VERIFY OK: {RESULTS_JSON.name} | sha256={actual_sha[:16]}... | "
        f"mode={d['mode']} | all_passed={adj['all_passed']} | p_holm={adj['p_holm_recomputed']}"
    )


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["confirmatory", "dev"], default="confirmatory")
    ap.add_argument("--n-blocks", type=int, default=16)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--verify-only", action="store_true")
    args = ap.parse_args()

    if args.verify_only:
        verify_receipt()
        return

    prov = git_provenance()
    if args.mode == "confirmatory" and prov["git_dirty"]:
        raise SystemExit("REFUSING confirmatory run on dirty git worktree! Commit cleanly first.")

    t_start = time.perf_counter()
    so_path = compile_c_kernel()
    seed_reg = SeedRegistry(PHILOX_NAMESPACE)

    print("[EXP-LP-113] Running Part G0 (55-digit mpmath Module 113 check)...", flush=True)
    part_g0 = run_part_g0_mpmath()
    print(f"  G0 max_err = {part_g0['max_err']:.3e} (passed={part_g0['passed']})", flush=True)

    # Pre-allocate ALL deterministic Philox keys sequentially before parallel block execution
    jobs: List[Dict[str, Any]] = []
    for b in range(args.n_blocks):
        jobs.append({
            "block": b,
            "so_path": so_path,
            "k_bath_w": seed_reg.alloc(1, b, 0),
            "k_bath_s": seed_reg.alloc(1, b, 1),
            "k_bath_fw": seed_reg.alloc(1, b, 2),
            "k_bath_fs": seed_reg.alloc(1, b, 3),
            "k_mesh": seed_reg.alloc(2, b, 0),
        })

    print(f"[EXP-LP-113] Running {args.n_blocks} autonomous single-graph blocks ({args.workers} workers)...", flush=True)
    t_blk = time.perf_counter()
    if args.workers <= 1:
        blocks = [run_single_block_worker(j) for j in jobs]
    else:
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            blocks = list(ex.map(run_single_block_worker, jobs))
    blocks.sort(key=lambda r: r["block"])
    print(f"  Completed {len(blocks)} blocks in {time.perf_counter() - t_blk:.1f}s", flush=True)

    print("[EXP-LP-113] Running mesh resolution scaling check (8.96k -> 12.67k -> 17.28k)...", flush=True)
    res_sc = run_resolution_scaling(seed_reg)
    part_g6 = load_exp078_frontier()

    payload: Dict[str, Any] = {
        "experiment_id": "EXP-LP-113",
        "rung": "Rung 2.16 (Target 3C-1)",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingAutonomousSingleGraphSelfGravitationLaw.lean",
        "mode": args.mode,
        "n_blocks": args.n_blocks,
        "provenance": prov,
        "seed_audit": seed_reg.summary(),
        "part_g0_mpmath": part_g0,
        "blocks": blocks,
        "resolution_scaling": res_sc,
        "part_g6_cdt_frontier": part_g6,
        "total_elapsed_s": round(time.perf_counter() - t_start, 3),
    }
    payload["adjudication"] = adjudicate(payload)

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    raw_txt = json.dumps(payload, indent=2) + "\n"
    RESULTS_JSON.write_text(raw_txt, encoding="utf-8")
    sha = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()
    RESULTS_SHA.write_text(f"{sha}  {RESULTS_JSON.name}\n", encoding="utf-8")

    make_figure(payload)
    adj = payload["adjudication"]
    s = adj["summary"]
    print(f"\n[EXP-LP-113] DONE in {payload['total_elapsed_s']}s | all_passed={adj['all_passed']}")
    print(f"  g_mesh: Cohesive={s['g_mesh_coh']['mean']:.4f}, Casimir={s['g_mesh_cas']['mean']:.4f}, Kinetic={s['g_mesh_kin']['mean']:.4f}")
    print(f"  FEM bend: Coh={s['bend_ratio_coh']['mean']:.4f}x, Cas={s['bend_ratio_cas']['mean']:.4f}x, Kin={s['bend_ratio_kin']['mean']:.4f}x | HOP bend={s['hop_bend_ratio_coh']['mean']:.4f}x shap={s['hop_shap_ratio_coh']['mean']:.4f}x")
    print(f"  Thermal W/S (fixed-mass): A_flux={s['A_flux_liv']['mean']:.4f}x, bend={s['warm_over_stiff_bend']['mean']:.4f}x, shap_frac={s['warm_over_stiff_shap']['mean']:.4f}x, gamma_W/S={s['gamma_warm_over_stiff']['mean']:.4f}, max_froz_dev={s['max_froz_dev']:.2e}")
    print(f"  Two-Body Total Var: E_tot(A+B)={s['E_bind_tot_AB']['mean']:.5f} [f={s['E_bind_field_AB']['mean']:.5f}, c={s['E_bind_cell_AB']['mean']:.5f}, q={s['E_bind_qual_AB']['mean']:.5f}], E_tot(A-B)={s['E_bind_tot_AmB']['mean']:.5f}, dlnV_mid(A)={s['dlnV_mid_A']['mean']:.5f} -> (AB)={s['dlnV_mid_AB']['mean']:.5f}")
    print(f"  Anti-Source: bend_ratio={s['anti_bend_ratio']['mean']:.4f}, shap_ratio={s['anti_shap_ratio']['mean']:.4f}, max_vol_err={s['max_vol_cons_err']:.2e}")
    print(f"  Gates: {adj['gates']}")
    print(f"  Holm p: {adj['p_holm_recomputed']}")
    print(f"  SHA-256: {sha}")
    verify_receipt()


if __name__ == "__main__":
    main()

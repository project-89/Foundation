#!/usr/bin/env python3
"""
EXP-LP-104B — Native C99 5D USp(4)=Sp(4) Living Lattice Calibration (L=4, N_5=8 vs N_5=7)
& Preregistered 16-Block Counter-Based Philox4x32-10 Living Curvature-Excess Confirmation
==========================================================================================

Strictly paired with Lean 4 Module 104
(`Foundation/Rung2_Matter_3D/LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean`)
and `EXP-LP-104A`.

Always a living, self-adjusting coupled-oscillator lattice (`dK/dt != 0`) benchmarked head-to-head
against exact-sweep-matched Profile-Matched Frozen (`dK/dt = 0`), Uniform Frozen (`dK/dt = 0`),
and Curvature-Ablated Tangent-Linear (`F'' = 0`, retaining state-dependent mobility `R(K)`) controls
under Directive #0 symmetric sweep budgets.

Parts:
  - B0: Complete unit self-tests for BOTH new C99 kernels:
        (1) Native USp(4)=Sp(4): symplectic algebra rank 10, exact 4-subgroup Cabibbo-Marinari
            closure H_1=E_13, H_2=E_24, H_3=diag(h, hbar), H_4=E_14 E_23 with trace multiplicities
            (2,2,4,4), local action Re Tr(H_j(x) M) == a.x to <1e-14, exact Haar E[(Re Tr U/4)^2]=1/16,
            exact single-link heatbath conditional I_2(kappa)/I_1(kappa) for all 4 subgroups H_1..H_4
            directly in C99 and full single-link R_Sp4(K) vs 35-digit Toeplitz-Hankel, Python-vs-C99 hexagon plaquette,
            5D gauge invariance of P_0 & P_0^flow, reference-slice independence (z_ref=0 vs 3),
            symplectic polar conditioning, RK3 sp(4) Wilson-flow projector Pi(X)=(Y + J Y^T J)/4
            directional derivative & 4-vs-8 convergence, and 4D L=4 weak-coupling equipartition
            at beta=120 vs 1.5*(1 - 1/256)/120 = 0.012451171875;
        (2) Counter-based Philox4x32-10 SU(4): logical address uniqueness, 1-vs-8 thread bit-exact
            deterministic replay, and Monte Carlo consistency vs xoshiro256**.
  - B1: First non-perturbative L=4 (V=256) native USp(4)=Sp(4) open-slab calibration:
        12-point cold 4D A_4 USp(4) ladder beta in (8,9,10,11,12,13,14,15,16,18,21,24) + 2 hot
        checks (12,15), and 8 native 5D L=4 slabs at xi=6.0:
          * Sp(4) N_5=8, xi=6.0 (Living Cold, Living Hot, Profile-Frozen, Uniform-Frozen)
          * Sp(4) N_5=7, xi=6.0 (cutoff-eligible xi<=7; Living Cold, Living Hot, Profile-Frozen, Uniform-Frozen)
        Tests non-perturbative heavy shifts vs EXP-LP-104A 1-loop T_open, paired thickness difference,
        and matched L=4 pure-gauge Direct Pati-Salam comparison using locked EXP-LP-103B visible slabs.
  - B2: Preregistered 16-block paired Philox4x32-10 confirmation at L=3, N_5=7, xi=6.5, h=+-0.075
        (72 baseline + 64 continuation epochs; primary window = final 32 epochs; sensitivities = final 16,
        final 24, epochs 25-40; 6 cloned arms {L0, Lm, Lp, T0, Tm, Tp} retaining state-dependent R(K) in T),
        PLUS 8 prespecified cloned blocks x 6 independent-RNG (zero-CRN!) continuation arms!
        Tests 3 preregistered directional hypotheses with exact Holm-Bonferroni at alpha=0.05 (Student t_15
        + delete-one-block jackknife sensitivity), exact 32-substep rho_e endpoint identity verification,
        and rejection-attempt histogram auditing:
          * H1: E[D_L - D_T] > 0   (pure living constitutive curvature excess)
          * H2: m_L = M_L(-) - M_L(+) > 0   (non-circular living compliance contrast)
          * H3: m_L - m_T > 0   (living-minus-tangent compliance difference-in-differences, exact 8x8 Cov).
"""

from __future__ import annotations

import ctypes
import hashlib
import importlib.util
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from fractions import Fraction
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.optimize import brentq
from scipy.special import iv as bessel_iv
from scipy.stats import t as scipy_t

SCRIPT_PATH = Path(__file__).resolve()
EXP_DIR = SCRIPT_PATH.parent
REPO_ROOT = EXP_DIR.parent.parent
RESULTS_DIR = EXP_DIR / "results"
FIGURES_DIR = EXP_DIR / "figures"

MOD104_LEAN = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean"
LOCKED_071D = RESULTS_DIR / "exp_lp071d_results.json"
LOCKED_103A = RESULTS_DIR / "exp_lp103a_results.json"
LOCKED_103B = RESULTS_DIR / "exp_lp103b_results.json"
LOCKED_104A = RESULTS_DIR / "exp_lp104a_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp104b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp104b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig123_exp_lp104b_native_sp4_L4_and_16block_curvature.png"


def _load_module(name: str, relpath: str):
    path = REPO_ROOT / relpath
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


exp103b = _load_module("exp103b_104b", "experiments/lattice_physics/exp_lp103b_cross_group_L4_calibration_and_bond_asymmetry.py")
exp104a = _load_module("exp104a_104b", "experiments/lattice_physics/exp_lp104a_hypercolor_sp4_openslab_weak_hopping_and_court.py")
exp103a = exp104a.exp103a
exp102b = exp103b.exp102b
exp102a = exp104a.exp102a
exp101a = exp104a.exp101a
exp100b = exp104a.exp100b
exp100a = exp104a.exp100a
exp099a = exp104a.exp099a
exp075 = exp104a.exp075
exp071d = exp104a.exp071d

MAX_WORKERS = min(8, os.cpu_count() or 4)
RVH_ISO_A4 = float(exp102b.RVH_ISO_A4)  # 5^(3/4) = 3.34370152488211 (single source of truth)
CG_SP4_A4 = math.pi * math.sqrt(5.0) / 2.0
CG_SU4_A4 = math.pi * math.sqrt(5.0) / 2.0

J_SP4 = np.array([
    [0.0, 0.0, 1.0, 0.0],
    [0.0, 0.0, 0.0, 1.0],
    [-1.0, 0.0, 0.0, 0.0],
    [0.0, -1.0, 0.0, 0.0],
], dtype=np.complex128)


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


# ==============================================================================
# C99 EXTENSION: NATIVE USp(4)=Sp(4) KERNEL + PHILOX4x32-10 COUNTER-BASED SU(4)
# ==============================================================================

C_EXTENSION_104B = r"""
/* ============================================================================
 * PART 1: EXACT PHILOX4x32-10 COUNTER-BASED RNG (Salmon et al. SC11)
 * ============================================================================ */
typedef struct { uint32_t v[4]; } philox_ctr_t;
typedef struct { uint32_t v[2]; } philox_key_t;

static inline philox_ctr_t philox4x32_10(philox_ctr_t c, philox_key_t k) {
    const uint32_t M0 = 0xD2511F53u;
    const uint32_t M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u;
    const uint32_t W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)c.v[0];
        uint64_t p1 = (uint64_t)M1 * (uint64_t)c.v[2];
        uint32_t hi0 = (uint32_t)(p0 >> 32), lo0 = (uint32_t)p0;
        uint32_t hi1 = (uint32_t)(p1 >> 32), lo1 = (uint32_t)p1;
        philox_ctr_t nc;
        nc.v[0] = hi1 ^ c.v[1] ^ k.v[0];
        nc.v[1] = lo1;
        nc.v[2] = hi0 ^ c.v[3] ^ k.v[1];
        nc.v[3] = lo0;
        c = nc;
        k.v[0] += W0;
        k.v[1] += W1;
    }
    return c;
}

static inline double u32_to_u01(uint32_t x) {
    return ((double)x + 0.5) * (1.0 / 4294967296.0);
}

static inline double u64_to_u01_open(uint32_t a, uint32_t b) {
    uint64_t w = (((uint64_t)a << 32) | (uint64_t)b) >> 11;
    return ((double)w + 0.5) * (1.0 / 9007199254740992.0);
}

/* ============================================================================
 * PART 2: NATIVE USp(4) = Sp(4) QUATERNIONIC REUNITARIZATION, HAAR & HEATBATH
 * Ordering: (0,1,2,3) = (1,2,1bar,2bar), J = [[0, I_2], [-I_2, 0]]
 * Action: S = -sum_p (beta_p / 4) Re Tr_4(U_p)
 * ============================================================================ */

static void sp4_reunitarize(double *U) {
    /* 1. Exact real-linear projection onto M_2(H): U <- (U - J conj(U) J) / 2 */
    double M[32];
    for (int i = 0; i < 2; ++i) {
        for (int j = 0; j < 2; ++j) {
            int p00 = 2 * (i * 4 + j);
            int p11 = 2 * ((i + 2) * 4 + (j + 2));
            int p01 = 2 * (i * 4 + (j + 2));
            int p10 = 2 * ((i + 2) * 4 + j);
            double ar = 0.5 * (U[p00] + U[p11]);
            double ai = 0.5 * (U[p00 + 1] - U[p11 + 1]);
            double br = 0.5 * (U[p01] - U[p10]);
            double bi = 0.5 * (U[p01 + 1] + U[p10 + 1]);
            M[p00] = ar;  M[p00 + 1] =  ai;
            M[p11] = ar;  M[p11 + 1] = -ai;
            M[p01] = br;  M[p01 + 1] =  bi;
            M[p10] = -br; M[p10 + 1] =  bi;
        }
    }
    /* 2. Normalize row 0 */
    double n0 = 0.0;
    for (int k = 0; k < 4; ++k) n0 += M[2 * k] * M[2 * k] + M[2 * k + 1] * M[2 * k + 1];
    double inv0 = 1.0 / sqrt(n0);
    for (int k = 0; k < 4; ++k) {
        U[2 * k]     = M[2 * k] * inv0;
        U[2 * k + 1] = M[2 * k + 1] * inv0;
    }
    /* 3. Row 2 = symplectic partner (-conj(u02), -conj(u03), conj(u00), conj(u01)) */
    U[2 * (8 + 0)] = -U[2 * 2]; U[2 * (8 + 0) + 1] =  U[2 * 2 + 1];
    U[2 * (8 + 1)] = -U[2 * 3]; U[2 * (8 + 1) + 1] =  U[2 * 3 + 1];
    U[2 * (8 + 2)] =  U[2 * 0]; U[2 * (8 + 2) + 1] = -U[2 * 0 + 1];
    U[2 * (8 + 3)] =  U[2 * 1]; U[2 * (8 + 3) + 1] = -U[2 * 1 + 1];

    /* 4. Orthogonalize row 1 against row 0 and row 2 */
    double d0r = 0.0, d0i = 0.0, d2r = 0.0, d2i = 0.0;
    for (int k = 0; k < 4; ++k) {
        double u0r = U[2 * k], u0i = U[2 * k + 1];
        double u2r = U[2 * (8 + k)], u2i = U[2 * (8 + k) + 1];
        double v1r = M[2 * (4 + k)], v1i = M[2 * (4 + k) + 1];
        /* <u, v1> = sum conj(u_k) * v1_k */
        d0r += u0r * v1r + u0i * v1i;
        d0i += u0r * v1i - u0i * v1r;
        d2r += u2r * v1r + u2i * v1i;
        d2i += u2r * v1i - u2i * v1r;
    }
    double r1[8];
    double n1 = 0.0;
    for (int k = 0; k < 4; ++k) {
        double u0r = U[2 * k], u0i = U[2 * k + 1];
        double u2r = U[2 * (8 + k)], u2i = U[2 * (8 + k) + 1];
        double v1r = M[2 * (4 + k)], v1i = M[2 * (4 + k) + 1];
        double xr = v1r - (d0r * u0r - d0i * u0i) - (d2r * u2r - d2i * u2i);
        double xi = v1i - (d0r * u0i + d0i * u0r) - (d2r * u2i + d2i * u2r);
        r1[2 * k] = xr; r1[2 * k + 1] = xi;
        n1 += xr * xr + xi * xi;
    }
    double inv1 = 1.0 / sqrt(n1);
    for (int k = 0; k < 4; ++k) {
        U[2 * (4 + k)]     = r1[2 * k] * inv1;
        U[2 * (4 + k) + 1] = r1[2 * k + 1] * inv1;
    }
    /* 5. Row 3 = symplectic partner of row 1 */
    U[2 * (12 + 0)] = -U[2 * (4 + 2)]; U[2 * (12 + 0) + 1] =  U[2 * (4 + 2) + 1];
    U[2 * (12 + 1)] = -U[2 * (4 + 3)]; U[2 * (12 + 1) + 1] =  U[2 * (4 + 3) + 1];
    U[2 * (12 + 2)] =  U[2 * (4 + 0)]; U[2 * (12 + 2) + 1] = -U[2 * (4 + 0) + 1];
    U[2 * (12 + 3)] =  U[2 * (4 + 1)]; U[2 * (12 + 3) + 1] = -U[2 * (4 + 1) + 1];
}

static void sp4_haar_random(double *U, rng_t *rng) {
    /* Exact Haar measure on USp(4) via quaternionic Gaussian matrix + quaternionic Gram-Schmidt */
    memset(U, 0, sizeof(double) * 32);
    for (int row = 0; row < 2; ++row) {
        for (int col = 0; col < 4; ++col) {
            double u1 = rng_uniform_open(rng), u2 = rng_uniform(rng);
            double rad = sqrt(-2.0 * log(u1));
            U[2 * (row * 4 + col)]     = rad * cos(2.0 * M_PI * u2);
            U[2 * (row * 4 + col) + 1] = rad * sin(2.0 * M_PI * u2);
        }
    }
    /* Symplectic partner rows 2 & 3 */
    for (int row = 0; row < 2; ++row) {
        int dst = row + 2;
        U[2 * (dst * 4 + 0)] = -U[2 * (row * 4 + 2)]; U[2 * (dst * 4 + 0) + 1] =  U[2 * (row * 4 + 2) + 1];
        U[2 * (dst * 4 + 1)] = -U[2 * (row * 4 + 3)]; U[2 * (dst * 4 + 1) + 1] =  U[2 * (row * 4 + 3) + 1];
        U[2 * (dst * 4 + 2)] =  U[2 * (row * 4 + 0)]; U[2 * (dst * 4 + 2) + 1] = -U[2 * (row * 4 + 0) + 1];
        U[2 * (dst * 4 + 3)] =  U[2 * (row * 4 + 1)]; U[2 * (dst * 4 + 3) + 1] = -U[2 * (row * 4 + 1) + 1];
    }
    sp4_reunitarize(U);
}

static inline void sp4_block_a(const double *M, int p, int q, double *a0, double *a1, double *a2, double *a3) {
    double b00r = M[2 * (p * 4 + p)], b00i = M[2 * (p * 4 + p) + 1];
    double b01r = M[2 * (p * 4 + q)], b01i = M[2 * (p * 4 + q) + 1];
    double b10r = M[2 * (q * 4 + p)], b10i = M[2 * (q * 4 + p) + 1];
    double b11r = M[2 * (q * 4 + q)], b11i = M[2 * (q * 4 + q) + 1];
    *a0 = b00r + b11r;
    *a1 = -(b10i + b01i);
    *a2 = b10r - b01r;
    *a3 = b11i - b00i;
}

static inline void sp4_left_mul_block(double *A, int p, int q, double r0, double r1, double r2, double r3) {
    double r00r = r0,  r00i =  r3, r01r =  r2, r01i =  r1;
    double r10r = -r2, r10i =  r1, r11r =  r0, r11i = -r3;
    for (int j = 0; j < 4; ++j) {
        double apr = A[2 * (p * 4 + j)], api = A[2 * (p * 4 + j) + 1];
        double aqr = A[2 * (q * 4 + j)], aqi = A[2 * (q * 4 + j) + 1];
        A[2 * (p * 4 + j)]     = r00r * apr - r00i * api + r01r * aqr - r01i * aqi;
        A[2 * (p * 4 + j) + 1] = r00r * api + r00i * apr + r01r * aqi + r01i * aqr;
        A[2 * (q * 4 + j)]     = r10r * apr - r10i * api + r11r * aqr - r11i * aqi;
        A[2 * (q * 4 + j) + 1] = r10r * api + r10i * apr + r11r * aqi + r11i * aqr;
    }
}

static int sp4_link_update(double *U, const double *W_weighted, int mode_or, rng_t *rng) {
    /* Exact 4-subgroup Cabibbo-Marinari update on USp(4):
       H_1(h)=E_02(h), H_2(h)=E_13(h), H_3(h)=diag(h, hbar), H_4(h)=E_03(h) E_12(h)
       Conditional weight: dP(x) proportional to exp(a.x / 4) dOmega_3(x), kappa = ||a|| / 4. */
    double M[32];
    su_mul(4, U, W_weighted, M);
    for (int sg = 0; sg < 4; ++sg) {
        double a0 = 0.0, a1 = 0.0, a2 = 0.0, a3 = 0.0;
        if (sg == 0) {
            sp4_block_a(M, 0, 2, &a0, &a1, &a2, &a3);
        } else if (sg == 1) {
            sp4_block_a(M, 1, 3, &a0, &a1, &a2, &a3);
        } else if (sg == 2) {
            double b0, b1, b2, b3, c0, c1, c2, c3;
            sp4_block_a(M, 0, 1, &b0, &b1, &b2, &b3);
            sp4_block_a(M, 2, 3, &c0, &c1, &c2, &c3);
            /* hbar(x0,x1,x2,x3) = h(x0,-x1,x2,-x3) */
            a0 = b0 + c0; a1 = b1 - c1; a2 = b2 + c2; a3 = b3 - c3;
        } else {
            double b0, b1, b2, b3, c0, c1, c2, c3;
            sp4_block_a(M, 0, 3, &b0, &b1, &b2, &b3);
            sp4_block_a(M, 1, 2, &c0, &c1, &c2, &c3);
            a0 = b0 + c0; a1 = b1 + c1; a2 = b2 + c2; a3 = b3 + c3;
        }
        double k = sqrt(a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3);
        double r0, r1, r2, r3;
        if (!isfinite(k) || k < 1e-13) {
            if (mode_or) continue;
            double u1 = rng_uniform(rng), u2 = rng_uniform(rng), u3 = rng_uniform(rng);
            double s1 = sqrt(1.0 - u1), s2 = sqrt(u1);
            r0 = s1 * sin(2.0 * M_PI * u2);
            r1 = s1 * cos(2.0 * M_PI * u2);
            r2 = s2 * sin(2.0 * M_PI * u3);
            r3 = s2 * cos(2.0 * M_PI * u3);
        } else {
            double v0 = a0 / k, v1 = a1 / k, v2 = a2 / k, v3 = a3 / k;
            if (mode_or) {
                r0 = 2.0 * v0 * v0 - 1.0;
                r1 = 2.0 * v0 * v1;
                r2 = 2.0 * v0 * v2;
                r3 = 2.0 * v0 * v3;
            } else {
                double kappa = 0.25 * k;
                double x0 = 1.0;
                int accepted = 0;
                if (kappa < 1.0) {
                    for (int tries = 0; tries < 200000; ++tries) {
                        double cand = 2.0 * rng_uniform(rng) - 1.0;
                        double u = rng_uniform(rng);
                        if (u <= sqrt(fmax(0.0, 1.0 - cand * cand)) * exp(kappa * (cand - 1.0))) {
                            x0 = cand;
                            accepted = 1;
                            break;
                        }
                    }
                } else {
                    for (int tries = 0; tries < 200000; ++tries) {
                        double u1 = rng_uniform_open(rng);
                        double u2 = rng_uniform_open(rng);
                        double u3 = rng_uniform(rng);
                        double c = cos(2.0 * M_PI * u3);
                        double lam2 = -(log(u1) + c * c * log(u2)) / (2.0 * kappa);
                        double u4 = rng_uniform(rng);
                        if (lam2 <= 1.0 && u4 * u4 <= 1.0 - lam2) {
                            x0 = 1.0 - 2.0 * lam2;
                            accepted = 1;
                            break;
                        }
                    }
                }
                if (!accepted) return -2;
                double rad = sqrt(fmax(0.0, 1.0 - x0 * x0));
                double cz = 2.0 * rng_uniform(rng) - 1.0;
                double sz = sqrt(fmax(0.0, 1.0 - cz * cz));
                double phi = 2.0 * M_PI * rng_uniform(rng);
                double x1 = rad * sz * cos(phi);
                double x2 = rad * sz * sin(phi);
                double x3 = rad * cz;
                r0 = x0 * v0 - x1 * v1 - x2 * v2 - x3 * v3;
                r1 = x0 * v1 + v0 * x1 - (x2 * v3 - x3 * v2);
                r2 = x0 * v2 + v0 * x2 - (x3 * v1 - x1 * v3);
                r3 = x0 * v3 + v0 * x3 - (x1 * v2 - x2 * v1);
            }
        }
        if (sg == 0) {
            sp4_left_mul_block(U, 0, 2, r0, r1, r2, r3);
            sp4_left_mul_block(M, 0, 2, r0, r1, r2, r3);
        } else if (sg == 1) {
            sp4_left_mul_block(U, 1, 3, r0, r1, r2, r3);
            sp4_left_mul_block(M, 1, 3, r0, r1, r2, r3);
        } else if (sg == 2) {
            sp4_left_mul_block(U, 0, 1, r0, r1, r2, r3);
            sp4_left_mul_block(U, 2, 3, r0, -r1, r2, -r3);
            sp4_left_mul_block(M, 0, 1, r0, r1, r2, r3);
            sp4_left_mul_block(M, 2, 3, r0, -r1, r2, -r3);
        } else {
            sp4_left_mul_block(U, 0, 3, r0, r1, r2, r3);
            sp4_left_mul_block(U, 1, 2, r0, r1, r2, r3);
            sp4_left_mul_block(M, 0, 3, r0, r1, r2, r3);
            sp4_left_mul_block(M, 1, 2, r0, r1, r2, r3);
        }
    }
    return 0;
}

int sp4_single_subgroup_test(int sg, double w_val, int n_meas, uint64_t seed, double *mean_x0) {
    /* Direct C99 Monte Carlo test of subgroup sg in {0,1,2,3} against scalar staple M = w_val * I_4:
       measures <x0> directly from the C99 KP sampler (exact analytic value = I_2(kappa)/I_1(kappa),
       where kappa = w_val/2 for sg in {0,1} and kappa = w_val for sg in {2,3}). */
    rng_t rng; rng_seed(&rng, seed);
    double M[32];
    su_zero(4, M);
    for (int i = 0; i < 4; ++i) M[2 * (i * 4 + i)] = w_val;
    double a0 = 0.0, a1 = 0.0, a2 = 0.0, a3 = 0.0;
    if (sg == 0) sp4_block_a(M, 0, 2, &a0, &a1, &a2, &a3);
    else if (sg == 1) sp4_block_a(M, 1, 3, &a0, &a1, &a2, &a3);
    else if (sg == 2) {
        double b0, b1, b2, b3, c0, c1, c2, c3;
        sp4_block_a(M, 0, 1, &b0, &b1, &b2, &b3);
        sp4_block_a(M, 2, 3, &c0, &c1, &c2, &c3);
        a0 = b0 + c0; a1 = b1 - c1; a2 = b2 + c2; a3 = b3 - c3;
    } else {
        double b0, b1, b2, b3, c0, c1, c2, c3;
        sp4_block_a(M, 0, 3, &b0, &b1, &b2, &b3);
        sp4_block_a(M, 1, 2, &c0, &c1, &c2, &c3);
        a0 = b0 + c0; a1 = b1 + c1; a2 = b2 + c2; a3 = b3 + c3;
    }
    double kappa = 0.25 * sqrt(a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3);
    double sum = 0.0;
    for (int i = 0; i < n_meas; ++i) {
        double x0 = 1.0;
        int accepted = 0;
        if (kappa < 1.0) {
            for (int tries = 0; tries < 200000; ++tries) {
                double cand = 2.0 * rng_uniform(&rng) - 1.0;
                double u = rng_uniform(&rng);
                if (u <= sqrt(fmax(0.0, 1.0 - cand * cand)) * exp(kappa * (cand - 1.0))) {
                    x0 = cand; accepted = 1; break;
                }
            }
        } else {
            for (int tries = 0; tries < 200000; ++tries) {
                double u1 = rng_uniform_open(&rng), u2 = rng_uniform_open(&rng), u3 = rng_uniform(&rng);
                double c = cos(2.0 * M_PI * u3);
                double lam2 = -(log(u1) + c * c * log(u2)) / (2.0 * kappa);
                double u4 = rng_uniform(&rng);
                if (lam2 <= 1.0 && u4 * u4 <= 1.0 - lam2) {
                    x0 = 1.0 - 2.0 * lam2; accepted = 1; break;
                }
            }
        }
        if (!accepted) return -2;
        sum += x0;
    }
    *mean_x0 = sum / (double)n_meas;
    return 0;
}

int sp4_single_link_test(double beta_eff, int n_therm, int n_meas, uint64_t seed, double *mean_retr4, double *mean_u2) {
    /* Single-link USp(4) test: S = -(beta_eff / 4) Re Tr_4(U) => W_weighted = beta_eff * I_4 */
    rng_t rng; rng_seed(&rng, seed);
    double U[32], W[32];
    sp4_haar_random(U, &rng);
    su_zero(4, W);
    for (int i = 0; i < 4; ++i) W[2 * (i * 4 + i)] = beta_eff;
    for (int i = 0; i < n_therm; ++i) {
        int rc = sp4_link_update(U, W, 0, &rng);
        if (rc != 0) return rc;
        if ((i + 1) % 30 == 0) sp4_reunitarize(U);
    }
    double s1 = 0.0, s2 = 0.0;
    for (int i = 0; i < n_meas; ++i) {
        int rc = sp4_link_update(U, W, 0, &rng);
        if (rc != 0) return rc;
        if ((i + 1) % 30 == 0) sp4_reunitarize(U);
        double u = 0.25 * (U[0] + U[10] + U[20] + U[30]);
        s1 += u;
        s2 += u * u;
    }
    *mean_retr4 = s1 / (double)n_meas;
    *mean_u2 = s2 / (double)n_meas;
    return 0;
}

int run_5d_slab_sp4(
    int L, int N5, int periodic_5d,
    const double *beta_hex, const double *beta_vert,
    int n_therm, int n_meas, int n_or, uint64_t seed,
    int init_mode, double *U4_io, double *VA_io, double *VB_io,
    double *p4d_hist, double *p5d_hist
) {
    int V = L * L * L * L;
    int mat_sz = 32;
    int n_vert = periodic_5d ? N5 : (N5 - 1);

    int own_buf = (U4_io == NULL || VA_io == NULL || VB_io == NULL);
    double *U4 = own_buf ? (double *)malloc(sizeof(double) * (size_t)N5 * V * 5 * mat_sz) : U4_io;
    double *VA = own_buf ? (double *)malloc(sizeof(double) * (size_t)n_vert * V * mat_sz) : VA_io;
    double *VB = own_buf ? (double *)malloc(sizeof(double) * (size_t)n_vert * V * mat_sz) : VB_io;
    int *nb_plus  = (int *)malloc(sizeof(int) * (size_t)V * 5);
    int *nb_minus = (int *)malloc(sizeof(int) * (size_t)V * 5);
    a4_fast_staple_t *st = NULL; a4_fast_hex_t *hx = NULL;
    build_a4_tables(L, &st, &hx);
    if (!U4 || !VA || !VB || !nb_plus || !nb_minus || !st || !hx) return -1;

    for (int cell = 0; cell < V; ++cell) {
        for (int a = 0; a < 5; ++a) {
            nb_plus[cell * 5 + a] = a4_shift_vec(L, cell, A4_DELTA[a]);
            int md[4] = {-A4_DELTA[a][0], -A4_DELTA[a][1], -A4_DELTA[a][2], -A4_DELTA[a][3]};
            nb_minus[cell * 5 + a] = a4_shift_vec(L, cell, md);
        }
    }

    rng_t rng; rng_seed(&rng, seed);
    if (init_mode == 0) {
        for (int i = 0; i < N5 * V * 5; ++i) su_id(4, U4 + ((size_t)i) * mat_sz);
        for (int i = 0; i < n_vert * V; ++i) {
            su_id(4, VA + ((size_t)i) * mat_sz);
            su_id(4, VB + ((size_t)i) * mat_sz);
        }
    } else if (init_mode == 1) {
        for (int i = 0; i < N5 * V * 5; ++i) sp4_haar_random(U4 + ((size_t)i) * mat_sz, &rng);
        for (int i = 0; i < n_vert * V; ++i) {
            sp4_haar_random(VA + ((size_t)i) * mat_sz, &rng);
            sp4_haar_random(VB + ((size_t)i) * mat_sz, &rng);
        }
    }

    double W[32];
    int total_sweeps = n_therm + n_meas;
    int rc = 0;
    for (int sw = 0; sw < total_sweeps && rc == 0; ++sw) {
        for (int pass = 0; pass < 1 + n_or && rc == 0; ++pass) {
            int mode_or = (pass > 0) ? 1 : 0;
            for (int s = 0; s < N5 && rc == 0; ++s)
                for (int cell = 0; cell < V && rc == 0; ++cell)
                    for (int a = 0; a < 5 && rc == 0; ++a) {
                        slab5d_u4_staple_su(V, N5, periodic_5d, 4, U4, VA, VB, st, nb_plus, s, cell, a, beta_hex, beta_vert, W);
                        rc = sp4_link_update(U4 + ((size_t)((s * V + cell) * 5 + a)) * mat_sz, W, mode_or, &rng);
                    }
            for (int s = 0; s < n_vert && rc == 0; ++s)
                for (int cell = 0; cell < V && rc == 0; ++cell) {
                    slab5d_va_staple_su(V, N5, 4, U4, VB, nb_plus, s, cell, beta_vert[s], W);
                    rc = sp4_link_update(VA + ((size_t)(s * V + cell)) * mat_sz, W, mode_or, &rng);
                    if (rc != 0) break;
                    slab5d_vb_staple_su(V, N5, 4, U4, VA, nb_minus, s, cell, beta_vert[s], W);
                    rc = sp4_link_update(VB + ((size_t)(s * V + cell)) * mat_sz, W, mode_or, &rng);
                }
        }
        if ((sw + 1) % 20 == 0 || sw == total_sweeps - 1) {
            for (int i = 0; i < N5 * V * 5; ++i) sp4_reunitarize(U4 + ((size_t)i) * mat_sz);
            for (int i = 0; i < n_vert * V; ++i) {
                sp4_reunitarize(VA + ((size_t)i) * mat_sz);
                sp4_reunitarize(VB + ((size_t)i) * mat_sz);
            }
        }
        if (rc == 0 && sw >= n_therm) {
            int m = sw - n_therm;
            slab5d_measure(
                V, N5, periodic_5d, 0, 4, U4, VA, VB, hx, nb_plus,
                p4d_hist + (size_t)m * N5,
                p5d_hist + (size_t)m * n_vert
            );
        }
    }
    if (own_buf) { free(U4); free(VA); free(VB); }
    free(nb_plus); free(nb_minus); free(st); free(hx);
    return rc;
}

/* ============================================================================
 * PART 3: COUNTER-BASED PHILOX4x32-10 SU(4) 5D SLAB ENGINE
 * Logical address: (seed_key, epoch, sweep, pass, z, cell, link_kind, dir,
 *                   subgroup, attempt, draw_lane) + dedicated angle lane!
 * ============================================================================ */

static int su4_link_update_cbrng(
    double *U, const double *W_weighted, int mode_or,
    philox_key_t pkey, uint32_t c0_base, uint32_t c1_link,
    int64_t *rej_hist, uint64_t *attempt_hash
) {
    double M[32];
    su_mul(4, U, W_weighted, M);
    int sg_idx = 0;
    for (int p = 0; p < 4; ++p) {
        for (int q = p + 1; q < 4; ++q, ++sg_idx) {
            double a0, a1, a2, a3;
            sp4_block_a(M, p, q, &a0, &a1, &a2, &a3);
            double k = sqrt(a0 * a0 + a1 * a1 + a2 * a2 + a3 * a3);
            double r0, r1, r2, r3;
            if (!isfinite(k) || k < 1e-13) {
                if (mode_or) continue;
                philox_ctr_t ctr = {{ c0_base, c1_link, ((uint32_t)sg_idx << 24) | 0x00FFFFFFu, 1u }};
                philox_ctr_t out = philox4x32_10(ctr, pkey);
                double u1 = u32_to_u01(out.v[0]), u2 = u32_to_u01(out.v[1]), u3 = u32_to_u01(out.v[2]);
                double s1 = sqrt(1.0 - u1), s2 = sqrt(u1);
                r0 = s1 * sin(2.0 * M_PI * u2);
                r1 = s1 * cos(2.0 * M_PI * u2);
                r2 = s2 * sin(2.0 * M_PI * u3);
                r3 = s2 * cos(2.0 * M_PI * u3);
            } else {
                double v0 = a0 / k, v1 = a1 / k, v2 = a2 / k, v3 = a3 / k;
                if (mode_or) {
                    r0 = 2.0 * v0 * v0 - 1.0;
                    r1 = 2.0 * v0 * v1;
                    r2 = 2.0 * v0 * v2;
                    r3 = 2.0 * v0 * v3;
                } else {
                    double kappa = 0.25 * k;
                    double x0 = 1.0;
                    int accepted = 0;
                    int tries_used = 0;
                    if (kappa < 1.0) {
                        for (int tries = 0; tries < 200000; ++tries) {
                            philox_ctr_t ctr = {{ c0_base, c1_link, ((uint32_t)sg_idx << 24) | (uint32_t)tries, 0u }};
                            philox_ctr_t out = philox4x32_10(ctr, pkey);
                            double cand = 2.0 * u32_to_u01(out.v[0]) - 1.0;
                            double u = u32_to_u01(out.v[1]);
                            if (u <= sqrt(fmax(0.0, 1.0 - cand * cand)) * exp(kappa * (cand - 1.0))) {
                                x0 = cand;
                                accepted = 1;
                                tries_used = tries + 1;
                                break;
                            }
                        }
                    } else {
                        for (int tries = 0; tries < 200000; ++tries) {
                            philox_ctr_t ctr0 = {{ c0_base, c1_link, ((uint32_t)sg_idx << 24) | (uint32_t)tries, 0u }};
                            philox_ctr_t ctr2 = {{ c0_base, c1_link, ((uint32_t)sg_idx << 24) | (uint32_t)tries, 2u }};
                            philox_ctr_t out0 = philox4x32_10(ctr0, pkey);
                            philox_ctr_t out2 = philox4x32_10(ctr2, pkey);
                            double u1 = u64_to_u01_open(out0.v[0], out0.v[1]);
                            double u2 = u64_to_u01_open(out0.v[2], out0.v[3]);
                            double u3 = u32_to_u01(out2.v[0]);
                            double u4 = u32_to_u01(out2.v[1]);
                            double c = cos(2.0 * M_PI * u3);
                            double lam2 = -(log(u1) + c * c * log(u2)) / (2.0 * kappa);
                            if (lam2 <= 1.0 && u4 * u4 <= 1.0 - lam2) {
                                x0 = 1.0 - 2.0 * lam2;
                                accepted = 1;
                                tries_used = tries + 1;
                                break;
                            }
                        }
                    }
                    if (!accepted) return -2;
                    if (rej_hist) {
                        int bin = (tries_used <= 15) ? (tries_used - 1) : 15;
                        rej_hist[bin] += 1;
                    }
                    if (attempt_hash) {
                        uint64_t mix = ((uint64_t)c0_base << 32) ^ ((uint64_t)c1_link << 8) ^ (uint64_t)sg_idx ^ ((uint64_t)tries_used * 0x9E3779B97F4A7C15ULL);
                        *attempt_hash = (*attempt_hash * 0xBF58476D1CE4E5B9ULL) ^ mix;
                    }
                    /* Dedicated angle lane independent of rejection attempt count! */
                    philox_ctr_t cang = {{ c0_base, c1_link, ((uint32_t)sg_idx << 24) | 0x00FFFFFFu, 1u }};
                    philox_ctr_t oang = philox4x32_10(cang, pkey);
                    double rad = sqrt(fmax(0.0, 1.0 - x0 * x0));
                    double cz = 2.0 * u32_to_u01(oang.v[0]) - 1.0;
                    double sz = sqrt(fmax(0.0, 1.0 - cz * cz));
                    double phi = 2.0 * M_PI * u32_to_u01(oang.v[1]);
                    double x1 = rad * sz * cos(phi);
                    double x2 = rad * sz * sin(phi);
                    double x3 = rad * cz;
                    r0 = x0 * v0 - x1 * v1 - x2 * v2 - x3 * v3;
                    r1 = x0 * v1 + v0 * x1 - (x2 * v3 - x3 * v2);
                    r2 = x0 * v2 + v0 * x2 - (x3 * v1 - x1 * v3);
                    r3 = x0 * v3 + v0 * x3 - (x1 * v2 - x2 * v1);
                }
            }
            sp4_left_mul_block(U, p, q, r0, r1, r2, r3);
            sp4_left_mul_block(M, p, q, r0, r1, r2, r3);
        }
    }
    return 0;
}

int run_5d_slab_su4_cbrng(
    int L, int N5, int periodic_5d,
    const double *beta_hex, const double *beta_vert,
    int n_therm, int n_meas, int n_or,
    uint64_t seed_key, int epoch_idx,
    int init_mode, double *U4_io, double *VA_io, double *VB_io,
    double *p4d_hist, double *p5d_hist,
    int64_t *rej_hist_16, uint64_t *attempt_hash_out
) {
    int V = L * L * L * L;
    int mat_sz = 32;
    int n_vert = periodic_5d ? N5 : (N5 - 1);

    int *nb_plus  = (int *)malloc(sizeof(int) * (size_t)V * 5);
    int *nb_minus = (int *)malloc(sizeof(int) * (size_t)V * 5);
    a4_fast_staple_t *st = NULL; a4_fast_hex_t *hx = NULL;
    build_a4_tables(L, &st, &hx);
    if (!U4_io || !VA_io || !VB_io || !nb_plus || !nb_minus || !st || !hx) return -1;

    for (int cell = 0; cell < V; ++cell) {
        for (int a = 0; a < 5; ++a) {
            nb_plus[cell * 5 + a] = a4_shift_vec(L, cell, A4_DELTA[a]);
            int md[4] = {-A4_DELTA[a][0], -A4_DELTA[a][1], -A4_DELTA[a][2], -A4_DELTA[a][3]};
            nb_minus[cell * 5 + a] = a4_shift_vec(L, cell, md);
        }
    }

    if (init_mode == 0) {
        for (int i = 0; i < N5 * V * 5; ++i) su_id(4, U4_io + ((size_t)i) * mat_sz);
        for (int i = 0; i < n_vert * V; ++i) {
            su_id(4, VA_io + ((size_t)i) * mat_sz);
            su_id(4, VB_io + ((size_t)i) * mat_sz);
        }
    } else if (init_mode == 1) {
        rng_t rng; rng_seed(&rng, seed_key ^ ((uint64_t)epoch_idx * 0x9E3779B97F4A7C15ULL));
        for (int i = 0; i < N5 * V * 5; ++i) su_haar_random(4, U4_io + ((size_t)i) * mat_sz, &rng);
        for (int i = 0; i < n_vert * V; ++i) {
            su_haar_random(4, VA_io + ((size_t)i) * mat_sz, &rng);
            su_haar_random(4, VB_io + ((size_t)i) * mat_sz, &rng);
        }
    }

    philox_key_t pkey = {{ (uint32_t)(seed_key & 0xFFFFFFFFULL), (uint32_t)(seed_key >> 32) }};
    uint64_t ahash = 0x123456789ABCDEF0ULL;
    double W[32];
    int total_sweeps = n_therm + n_meas;
    int rc = 0;
    for (int sw = 0; sw < total_sweeps && rc == 0; ++sw) {
        for (int pass = 0; pass < 1 + n_or && rc == 0; ++pass) {
            int mode_or = (pass > 0) ? 1 : 0;
            uint32_t c0 = (((uint32_t)epoch_idx & 0xFFFFu) << 16) | (((uint32_t)sw & 0xFFFu) << 4) | ((uint32_t)pass & 0xFu);
            for (int s = 0; s < N5 && rc == 0; ++s)
                for (int cell = 0; cell < V && rc == 0; ++cell)
                    for (int a = 0; a < 5 && rc == 0; ++a) {
                        uint32_t c1 = (((uint32_t)s & 0xFFu) << 24) | (((uint32_t)cell & 0x3FFFFu) << 6) | (0u << 3) | ((uint32_t)a & 0x7u);
                        slab5d_u4_staple_su(V, N5, periodic_5d, 4, U4_io, VA_io, VB_io, st, nb_plus, s, cell, a, beta_hex, beta_vert, W);
                        rc = su4_link_update_cbrng(U4_io + ((size_t)((s * V + cell) * 5 + a)) * mat_sz, W, mode_or, pkey, c0, c1, rej_hist_16, &ahash);
                    }
            for (int s = 0; s < n_vert && rc == 0; ++s)
                for (int cell = 0; cell < V && rc == 0; ++cell) {
                    uint32_t c1A = (((uint32_t)s & 0xFFu) << 24) | (((uint32_t)cell & 0x3FFFFu) << 6) | (1u << 3) | 0u;
                    slab5d_va_staple_su(V, N5, 4, U4_io, VB_io, nb_plus, s, cell, beta_vert[s], W);
                    rc = su4_link_update_cbrng(VA_io + ((size_t)(s * V + cell)) * mat_sz, W, mode_or, pkey, c0, c1A, rej_hist_16, &ahash);
                    if (rc != 0) break;
                    uint32_t c1B = (((uint32_t)s & 0xFFu) << 24) | (((uint32_t)cell & 0x3FFFFu) << 6) | (2u << 3) | 0u;
                    slab5d_vb_staple_su(V, N5, 4, U4_io, VA_io, nb_minus, s, cell, beta_vert[s], W);
                    rc = su4_link_update_cbrng(VB_io + ((size_t)(s * V + cell)) * mat_sz, W, mode_or, pkey, c0, c1B, rej_hist_16, &ahash);
                }
        }
        if ((sw + 1) % 30 == 0 || sw == total_sweeps - 1) {
            for (int i = 0; i < N5 * V * 5; ++i) su_reunitarize(4, U4_io + ((size_t)i) * mat_sz);
            for (int i = 0; i < n_vert * V; ++i) {
                su_reunitarize(4, VA_io + ((size_t)i) * mat_sz);
                su_reunitarize(4, VB_io + ((size_t)i) * mat_sz);
            }
        }
        if (rc == 0 && sw >= n_therm) {
            int m = sw - n_therm;
            slab5d_measure(
                V, N5, periodic_5d, 0, 4, U4_io, VA_io, VB_io, hx, nb_plus,
                p4d_hist + (size_t)m * N5,
                p5d_hist + (size_t)m * n_vert
            );
        }
    }
    if (attempt_hash_out) *attempt_hash_out = ahash;
    free(nb_plus); free(nb_minus); free(st); free(hx);
    return rc;
}
"""


def compile_104b_c_engine(tmpdir: Path) -> ctypes.CDLL:
    c_path = tmpdir / "exp104b_sp4_cbrng_engine.c"
    so_path = tmpdir / "libexp104b_sp4_cbrng_engine.so"
    c_path.write_text(exp075.C_ENGINE_SOURCE + "\n" + C_EXTENSION_104B, encoding="utf-8")
    cmd = ["clang", "-O3", "-march=native", "-pthread", "-shared", "-fPIC", str(c_path), "-o", str(so_path), "-lm"]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"EXP-LP-104B C99 compile failed:\n{res.stderr}")
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    i64p = ctypes.POINTER(ctypes.c_int64)
    u64p = ctypes.POINTER(ctypes.c_uint64)

    lib.run_5d_slab_mc_layered.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        dp, dp, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint64,
        ctypes.c_int, dp, dp, dp, dp, dp,
    ]
    lib.run_5d_slab_mc_layered.restype = ctypes.c_int

    lib.sp4_single_subgroup_test.argtypes = [ctypes.c_int, ctypes.c_double, ctypes.c_int, ctypes.c_uint64, dp]
    lib.sp4_single_subgroup_test.restype = ctypes.c_int

    lib.sp4_single_link_test.argtypes = [ctypes.c_double, ctypes.c_int, ctypes.c_int, ctypes.c_uint64, dp, dp]
    lib.sp4_single_link_test.restype = ctypes.c_int

    lib.run_5d_slab_sp4.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        dp, dp, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint64,
        ctypes.c_int, dp, dp, dp, dp, dp,
    ]
    lib.run_5d_slab_sp4.restype = ctypes.c_int

    lib.run_5d_slab_su4_cbrng.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        dp, dp, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.c_uint64, ctypes.c_int,
        ctypes.c_int, dp, dp, dp, dp, dp,
        i64p, u64p,
    ]
    lib.run_5d_slab_su4_cbrng.restype = ctypes.c_int
    return lib


_C_TMPDIR = tempfile.TemporaryDirectory()
_C99_LIB = compile_104b_c_engine(Path(_C_TMPDIR.name))


def _c99_step_sp4(
    L: int, N5: int, bh: np.ndarray, bv: np.ndarray,
    n_therm: int, n_meas: int, n_or: int, seed: int, init_mode: int,
    U4: np.ndarray, VA: np.ndarray, VB: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    dp = ctypes.POINTER(ctypes.c_double)
    p4 = np.zeros(n_meas * N5, dtype=np.float64)
    n_vert = max(0, N5 - 1)
    p5 = np.zeros(max(1, n_meas * n_vert), dtype=np.float64)
    bv_arg = bv if n_vert > 0 else np.zeros(1, dtype=np.float64)
    VA_arg = VA if n_vert > 0 else np.zeros(32, dtype=np.float64)
    VB_arg = VB if n_vert > 0 else np.zeros(32, dtype=np.float64)
    rc = _C99_LIB.run_5d_slab_sp4(
        int(L), int(N5), 0,
        bh.ctypes.data_as(dp), bv_arg.ctypes.data_as(dp),
        int(n_therm), int(n_meas), int(n_or), ctypes.c_uint64(seed), int(init_mode),
        U4.ctypes.data_as(dp), VA_arg.ctypes.data_as(dp), VB_arg.ctypes.data_as(dp),
        p4.ctypes.data_as(dp), p5.ctypes.data_as(dp),
    )
    if rc != 0:
        raise RuntimeError(f"run_5d_slab_sp4 failed with rc={rc}")
    p4_m = np.mean(p4.reshape(n_meas, N5), axis=0)
    p5_m = np.mean(p5[: n_meas * n_vert].reshape(n_meas, n_vert), axis=0) if n_vert > 0 else np.zeros(0)
    return p4_m, p5_m


def _c99_step_su4_cbrng(
    L: int, N5: int, bh: np.ndarray, bv: np.ndarray,
    n_therm: int, n_meas: int, n_or: int, seed_key: int, epoch_idx: int, init_mode: int,
    U4: np.ndarray, VA: np.ndarray, VB: np.ndarray, rej_hist: np.ndarray | None = None
) -> tuple[np.ndarray, np.ndarray, int]:
    dp = ctypes.POINTER(ctypes.c_double)
    i64p = ctypes.POINTER(ctypes.c_int64)
    u64p = ctypes.POINTER(ctypes.c_uint64)
    p4 = np.zeros(n_meas * N5, dtype=np.float64)
    n_vert = max(0, N5 - 1)
    p5 = np.zeros(max(1, n_meas * n_vert), dtype=np.float64)
    bv_arg = bv if n_vert > 0 else np.zeros(1, dtype=np.float64)
    VA_arg = VA if n_vert > 0 else np.zeros(32, dtype=np.float64)
    VB_arg = VB if n_vert > 0 else np.zeros(32, dtype=np.float64)
    rh = rej_hist if rej_hist is not None else np.zeros(16, dtype=np.int64)
    ah = ctypes.c_uint64(0)
    rc = _C99_LIB.run_5d_slab_su4_cbrng(
        int(L), int(N5), 0,
        bh.ctypes.data_as(dp), bv_arg.ctypes.data_as(dp),
        int(n_therm), int(n_meas), int(n_or),
        ctypes.c_uint64(seed_key), int(epoch_idx), int(init_mode),
        U4.ctypes.data_as(dp), VA_arg.ctypes.data_as(dp), VB_arg.ctypes.data_as(dp),
        p4.ctypes.data_as(dp), p5.ctypes.data_as(dp),
        rh.ctypes.data_as(i64p), ctypes.byref(ah),
    )
    if rc != 0:
        raise RuntimeError(f"run_5d_slab_su4_cbrng failed with rc={rc}")
    p4_m = np.mean(p4.reshape(n_meas, N5), axis=0)
    p5_m = np.mean(p5[: n_meas * n_vert].reshape(n_meas, n_vert), axis=0) if n_vert > 0 else np.zeros(0)
    return p4_m, p5_m, int(ah.value)


# ==============================================================================
# USp(4) POLAR PROJECTION, RK3 sp(4) WILSON FLOW & FAST CHARACTER SOLVER
# ==============================================================================

class Sp4CLRSolver:
    """Piecewise-linear lookup table (1601 knots on [0, 8]) for 35-digit Toeplitz-Hankel USp(4) R_{Sp(4)}(K) with R'(0)=1/2."""
    def __init__(self) -> None:
        self.ks = np.linspace(0.0, 8.0, 1601)
        self.rs = np.array([float(exp103a._R_sp4_mp35(k)) for k in self.ks], dtype=np.float64)
        self.K_r6 = float(brentq(lambda k: self.R_fast(k) - 2.0 * k / 6.0, 0.1, 6.0, xtol=1e-13))
        self.K_r7 = float(brentq(lambda k: self.R_fast(k) - 2.0 * k / 7.0, 0.1, 6.0, xtol=1e-13))

    def R_fast(self, k: float) -> float:
        if k <= 0.0:
            return 0.0
        if k >= 8.0:
            return float(exp103a._R_sp4_mp35(k))
        return float(np.interp(k, self.ks, self.rs))


def _sp4_polar_project(M: np.ndarray) -> tuple[np.ndarray, dict[str, Any]]:
    """Exact symplectic polar projection Q = M (M^dag M)^{-1/2} in USp(4) for M in M_2(H).
    No determinant-root adjustment (det Q = +1 identically for Q in USp(4)).
    """
    orig = M.shape
    Mf = M.reshape(-1, 4, 4)
    # Check real-linear quaternionic closure M == -J conj(M) J
    quat_err = float(np.max(np.abs(Mf + J_SP4[None, :, :] @ np.conj(Mf) @ J_SP4[None, :, :])))
    U, s, Vh = np.linalg.svd(Mf)
    Q = U @ Vh
    unit_err = float(np.max(np.abs(Q @ np.conj(np.swapaxes(Q, -1, -2)) - np.eye(4)[None, :, :])))
    symp_err = float(np.max(np.abs(np.swapaxes(Q, -1, -2) @ J_SP4[None, :, :] @ Q - J_SP4[None, :, :])))
    det_err = float(np.max(np.abs(np.linalg.det(Q) - 1.0)))
    min_sv = float(np.min(s))
    max_cond = float(np.max(s[:, 0] / np.maximum(s[:, -1], 1e-30)))
    bfail = int(np.sum((s[:, -1] < 1e-4) | (np.max(np.abs(np.swapaxes(Q, -1, -2) @ J_SP4[None, :, :] @ Q - J_SP4[None, :, :]), axis=(-1, -2)) > 1e-10)))
    return Q.reshape(orig), {
        "min_sv": min_sv, "max_cond": max_cond,
        "max_quat_closure_err": quat_err,
        "max_unit_err": unit_err, "max_symp_err": symp_err, "max_det_err": det_err,
        "branch_failures": bfail,
    }


def project_5d_to_4d_zeromode_sp4(
    U4_buf: np.ndarray, VA_buf: np.ndarray, VB_buf: np.ndarray,
    weights: np.ndarray, tables: dict, N5: int, z_ref: int = 0
) -> tuple[np.ndarray, dict[str, Any]]:
    V, nb_plus = tables["V"], tables["nb_plus"]
    U4 = U4_buf.view(np.complex128).reshape(N5, V, 5, 4, 4)
    if N5 == 1:
        Q, st = _sp4_polar_project(U4[0])
        return Q, st
    VA = VA_buf.view(np.complex128).reshape(N5 - 1, V, 4, 4)
    VB = VB_buf.view(np.complex128).reshape(N5 - 1, V, 4, 4)
    TA = np.zeros((N5, V, 4, 4), dtype=np.complex128)
    TB = np.zeros((N5, V, 4, 4), dtype=np.complex128)
    I4 = np.eye(4, dtype=np.complex128)[None, :, :]
    TA[z_ref] = I4; TB[z_ref] = I4
    for s in range(z_ref + 1, N5):
        TA[s] = TA[s - 1] @ VA[s - 1]
        TB[s] = TB[s - 1] @ VB[s - 1]
    for s in range(z_ref - 1, -1, -1):
        TA[s] = TA[s + 1] @ np.conj(np.swapaxes(VA[s], -1, -2))
        TB[s] = TB[s + 1] @ np.conj(np.swapaxes(VB[s], -1, -2))
    w_norm = np.asarray(weights, dtype=np.float64)
    w_norm = w_norm / float(np.sum(w_norm))
    M = np.zeros((V, 5, 4, 4), dtype=np.complex128)
    for s in range(N5):
        TB_nb_dag = np.conj(np.swapaxes(TB[s][nb_plus], -1, -2))
        M += w_norm[s] * (TA[s][:, None, :, :] @ U4[s] @ TB_nb_dag)
    return _sp4_polar_project(M)


def _a4_flow_force_Z_sp4(U_links: np.ndarray, tables: dict) -> np.ndarray:
    """Exact real-orthogonal sp(4) Lie-algebra projector: Pi_sp4(X) = (Y + J Y^T J) / 4, Y = X - X^dag."""
    W = exp103b._a4_staples_sun(U_links, tables, 4)
    Omega = U_links @ W
    Y = Omega - np.conj(np.swapaxes(Omega, -1, -2))
    return 0.25 * (Y + J_SP4 @ np.swapaxes(Y, -1, -2) @ J_SP4)


def a4_wilson_flow_rk3_sp4(
    U_links: np.ndarray, tables: dict, dt: float = 0.01, n_steps: int = 4
) -> tuple[float, list[float], float]:
    """Exact Luscher 3rd-order RK3 4-diamond Wilson flow inside USp(4) (t_flow = n_steps * dt = 0.04)."""
    U = U_links.copy()
    hist = [exp103b.a4_mean_hex_plaq_sun(U, tables, 4)]
    for _ in range(n_steps):
        Z0 = _a4_flow_force_Z_sp4(U, tables)
        U1 = exp102b._su4_expm_batch(-0.25 * dt * Z0) @ U
        Z1 = _a4_flow_force_Z_sp4(U1, tables)
        U2 = exp102b._su4_expm_batch(-(8.0 / 9.0) * dt * Z1 + (17.0 / 36.0) * dt * Z0) @ U1
        Z2 = _a4_flow_force_Z_sp4(U2, tables)
        U = exp102b._su4_expm_batch(-(3.0 / 4.0) * dt * Z2 + (8.0 / 9.0) * dt * Z1 - (17.0 / 36.0) * dt * Z0) @ U2
        hist.append(exp103b.a4_mean_hex_plaq_sun(U, tables, 4))
    Uf = U.reshape(-1, 4, 4)
    unit_err = float(np.max(np.abs(Uf @ np.conj(np.swapaxes(Uf, -1, -2)) - np.eye(4)[None, :, :])))
    symp_err = float(np.max(np.abs(np.swapaxes(Uf, -1, -2) @ J_SP4[None, :, :] @ Uf - J_SP4[None, :, :])))
    return hist[-1], hist, max(unit_err, symp_err)


def _random_sp4_batch(rng: np.random.Generator, shape: tuple[int, ...]) -> np.ndarray:
    """Exact Haar-random batch in USp(4) via quaternionic Gaussian matrix + symplectic polar factor."""
    n_tot = int(np.prod(shape))
    A = rng.normal(size=(n_tot, 2, 2)) + 1j * rng.normal(size=(n_tot, 2, 2))
    B = rng.normal(size=(n_tot, 2, 2)) + 1j * rng.normal(size=(n_tot, 2, 2))
    M = np.zeros((n_tot, 4, 4), dtype=np.complex128)
    M[:, :2, :2] = A; M[:, :2, 2:] = B
    M[:, 2:, :2] = -np.conj(B); M[:, 2:, 2:] = np.conj(A)
    Q, _ = _sp4_polar_project(M)
    return Q.reshape(shape + (4, 4))


def _apply_random_5d_gauge_transform_sp4(
    U4_buf: np.ndarray, VA_buf: np.ndarray, VB_buf: np.ndarray, tables: dict, N5: int, seed: int
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    rng = np.random.default_rng(seed)
    V, nb_plus = tables["V"], tables["nb_plus"]
    gA = _random_sp4_batch(rng, (N5, V))
    gB = _random_sp4_batch(rng, (N5, V))
    U4 = U4_buf.view(np.complex128).reshape(N5, V, 5, 4, 4).copy()
    VA = VA_buf.view(np.complex128).reshape(N5 - 1, V, 4, 4).copy()
    VB = VB_buf.view(np.complex128).reshape(N5 - 1, V, 4, 4).copy()
    for s in range(N5):
        gB_nb_dag = np.conj(np.swapaxes(gB[s][nb_plus], -1, -2))
        U4[s] = gA[s][:, None, :, :] @ U4[s] @ gB_nb_dag
    for s in range(N5 - 1):
        VA[s] = gA[s] @ VA[s] @ np.conj(np.swapaxes(gA[s + 1], -1, -2))
        VB[s] = gB[s] @ VB[s] @ np.conj(np.swapaxes(gB[s + 1], -1, -2))
    return (
        np.ascontiguousarray(U4).view(np.float64).ravel(),
        np.ascontiguousarray(VA).view(np.float64).ravel(),
        np.ascontiguousarray(VB).view(np.float64).ravel(),
    )


# ==============================================================================
# PART B0 — COMPLETE USp(4) + PHILOX4x32-10 UNIT SELF-TESTS (GATES G1 & G2)
# ==============================================================================

def _make_su2_mat(x: np.ndarray) -> np.ndarray:
    x0, x1, x2, x3 = [float(v) for v in x]
    return np.array([[x0 + 1j * x3, x2 + 1j * x1], [-x2 + 1j * x1, x0 - 1j * x3]], dtype=np.complex128)


def _make_sp4_subgroup(sg: int, x: np.ndarray) -> np.ndarray:
    h = _make_su2_mat(x)
    H = np.eye(4, dtype=np.complex128)
    if sg == 0:
        idx = [0, 2]; H[np.ix_(idx, idx)] = h
    elif sg == 1:
        idx = [1, 3]; H[np.ix_(idx, idx)] = h
    elif sg == 2:
        H[:2, :2] = h; H[2:, 2:] = np.conj(h)
    else:
        H[np.ix_([0, 3], [0, 3])] = h; H[np.ix_([1, 2], [1, 2])] = h
    return H


def run_part_b0_unit_self_tests(sp4_clr: Sp4CLRSolver) -> dict[str, Any]:
    t0 = time.perf_counter()
    rng = np.random.default_rng(104001)

    # 1. Subgroup closure, Lie-algebra tangent rank 10, trace multiplicities (2,2,4,4), local action identity
    max_sg_symp_err = 0.0
    max_sg_unit_err = 0.0
    max_local_act_err = 0.0
    tangents = []
    trace_mults = []
    for sg in range(4):
        # Trace multiplicity: Tr(H(e0) - H(-e0)) / 2
        B0 = 0.5 * (_make_sp4_subgroup(sg, [1, 0, 0, 0]) - _make_sp4_subgroup(sg, [-1, 0, 0, 0]))
        trace_mults.append(int(round(float(np.real(np.trace(B0))))))
        for a in range(1, 4):
            e = np.zeros(4); e[a] = 1.0
            Ta = 0.5 * (_make_sp4_subgroup(sg, e) - _make_sp4_subgroup(sg, -e))
            tangents.append(np.concatenate([Ta.real.ravel(), Ta.imag.ravel()]))
        for _ in range(10):
            x = rng.normal(size=4); x /= np.linalg.norm(x)
            H = _make_sp4_subgroup(sg, x)
            max_sg_unit_err = max(max_sg_unit_err, float(np.max(np.abs(H @ H.conj().T - np.eye(4)))))
            max_sg_symp_err = max(max_sg_symp_err, float(np.max(np.abs(H.T @ J_SP4 @ H - J_SP4))))
            # Local action Re Tr(H(x) M) == sum_mu a_mu x_mu
            M = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
            Bs = [0.5 * (_make_sp4_subgroup(sg, np.eye(4)[mu]) - _make_sp4_subgroup(sg, -np.eye(4)[mu])) for mu in range(4)]
            a_vec = np.array([float(np.real(np.trace(Bs[mu] @ M))) for mu in range(4)])
            lhs = float(np.real(np.trace(H @ M))) - float(np.real(np.trace((np.eye(4) - Bs[0]) @ M)))
            max_local_act_err = max(max_local_act_err, abs(lhs - float(np.dot(a_vec, x))))
    alg_rank = int(np.linalg.matrix_rank(np.array(tangents), tol=1e-10))

    # 2. Exact Haar second moment E[(Re Tr_4 U / 4)^2] = 1/16 & single-link heatbath vs 35-digit Toeplitz-Hankel
    #    Note: S_link = -(beta_eff / 4) Re Tr_4(U) = -8 K * (Re Tr_4 U / 4) => beta_eff = 8 K!
    mu_haar, u2_haar = ctypes.c_double(0.0), ctypes.c_double(0.0)
    rc0 = _C99_LIB.sp4_single_link_test(0.0, 200, 40000, 104010, ctypes.byref(mu_haar), ctypes.byref(u2_haar))
    assert rc0 == 0
    haar_u2_err = abs(u2_haar.value - 0.0625)

    single_link_checks = {}
    max_slink_err = 0.0
    for K_test in (0.5, 1.2, 2.0):
        m1, m2 = ctypes.c_double(0.0), ctypes.c_double(0.0)
        rc = _C99_LIB.sp4_single_link_test(8.0 * K_test, 500, 40000, int(104020 + 10 * K_test), ctypes.byref(m1), ctypes.byref(m2))
        assert rc == 0
        exact_R = sp4_clr.R_fast(K_test)
        err = abs(m1.value - exact_R)
        max_slink_err = max(max_slink_err, err)
        single_link_checks[f"K_{K_test}"] = {"mc_mean": m1.value, "exact_R_sp4": exact_R, "abs_err": err}

    # Direct C99 Monte Carlo subgroup scalar conditional checks for ALL 4 subgroups H_1..H_4:
    # M = w I_4 => kappa = w/2 (H1, H2) and kappa = w (H3, H4), analytic mean = I_2(kappa)/I_1(kappa)
    cond_checks = {}
    for sg_name, sg_idx, mult in [("H1_E13", 0, 2), ("H2_E24", 1, 2), ("H3_diag", 2, 4), ("H4_E14E23", 3, 4)]:
        w_val = 2.4
        kappa_ex = 0.25 * mult * w_val  # 1.2 for H1/H2, 2.4 for H3/H4
        pred_mean = float(bessel_iv(2, kappa_ex) / bessel_iv(1, kappa_ex))
        mc_x0 = ctypes.c_double(0.0)
        rc_sg = _C99_LIB.sp4_single_subgroup_test(sg_idx, w_val, 80000, 104050 + sg_idx, ctypes.byref(mc_x0))
        assert rc_sg == 0
        cond_checks[sg_name] = {
            "kappa": kappa_ex, "I2_over_I1": pred_mean, "c99_mc_mean": mc_x0.value,
            "abs_err": abs(pred_mean - mc_x0.value),
        }

    # 3. 5D USp(4) Python-vs-C99 plaquette, gauge invariance, reference-slice independence, polar & RK3 flow!
    L_t, N5_t = 2, 4
    V_t = L_t ** 4
    tab_t = exp102b._build_a4_index_tables(L_t)
    U4_t = np.zeros(N5_t * V_t * 5 * 32, dtype=np.float64)
    VA_t = np.zeros((N5_t - 1) * V_t * 32, dtype=np.float64)
    VB_t = np.zeros((N5_t - 1) * V_t * 32, dtype=np.float64)
    bh_t = np.full(N5_t, 6.0, dtype=np.float64)
    bv_t = np.full(N5_t - 1, 20.0, dtype=np.float64)
    p4_c, _ = _c99_step_sp4(L_t, N5_t, bh_t, bv_t, 8, 1, 1, 104101, 1, U4_t, VA_t, VB_t)
    U4_c = U4_t.view(np.complex128).reshape(N5_t, V_t, 5, 4, 4)
    p4_py = np.array([exp103b.a4_mean_hex_plaq_sun(U4_c[s], tab_t, 4) for s in range(N5_t)])
    py_c99_diff = float(np.max(np.abs(p4_c - p4_py)))

    # Symplectic unitarity of C99 output links
    Uf_c = U4_c.reshape(-1, 4, 4)
    c99_unit_err = float(np.max(np.abs(Uf_c @ np.conj(np.swapaxes(Uf_c, -1, -2)) - np.eye(4)[None, :, :])))
    c99_symp_err = float(np.max(np.abs(np.swapaxes(Uf_c, -1, -2) @ J_SP4[None, :, :] @ Uf_c - J_SP4[None, :, :])))

    # Gauge invariance of P_0 & P_0^flow + reference-slice independence (z_ref=0 vs 3)
    wts = np.array([1.2, 1.8, 1.8, 1.2], dtype=np.float64)
    Ubar_0, st_pol0 = project_5d_to_4d_zeromode_sp4(U4_t, VA_t, VB_t, wts, tab_t, N5_t, z_ref=0)
    Ubar_3, _ = project_5d_to_4d_zeromode_sp4(U4_t, VA_t, VB_t, wts, tab_t, N5_t, z_ref=3)
    P0_0 = exp103b.a4_mean_hex_plaq_sun(Ubar_0, tab_t, 4)
    P0_3 = exp103b.a4_mean_hex_plaq_sun(Ubar_3, tab_t, 4)
    Pf_0, _, flow_err_0 = a4_wilson_flow_rk3_sp4(Ubar_0, tab_t, dt=0.01, n_steps=4)
    Pf_8, _, _ = a4_wilson_flow_rk3_sp4(Ubar_0, tab_t, dt=0.005, n_steps=8)
    Pf_3, _, _ = a4_wilson_flow_rk3_sp4(Ubar_3, tab_t, dt=0.01, n_steps=4)

    U4_g, VA_g, VB_g = _apply_random_5d_gauge_transform_sp4(U4_t, VA_t, VB_t, tab_t, N5_t, seed=104102)
    Ubar_g, _ = project_5d_to_4d_zeromode_sp4(U4_g, VA_g, VB_g, wts, tab_t, N5_t, z_ref=0)
    P0_g = exp103b.a4_mean_hex_plaq_sun(Ubar_g, tab_t, 4)
    Pf_g, _, _ = a4_wilson_flow_rk3_sp4(Ubar_g, tab_t, dt=0.01, n_steps=4)

    # Exact sp(4) Wilson-flow directional derivative check:
    # S_hex(U) = sum_hex (1 - (1/4) Re Tr U_hex) = 10 V (1 - P_hex);
    # d/de [sum_hex Re Tr U_hex(exp(-e Z) U)]|_{e=0} = sum_{links} Re Tr(-Z U W) = +sum_links Tr(Z^dag Z) > 0!
    Z_sp = _a4_flow_force_Z_sp4(Ubar_0, tab_t)
    z_symp_err = float(np.max(np.abs(np.swapaxes(Z_sp, -1, -2) @ J_SP4 + J_SP4 @ Z_sp)))
    z_anti_err = float(np.max(np.abs(Z_sp + np.conj(np.swapaxes(Z_sp, -1, -2)))))
    eps_f = 1e-6
    P_plus = exp103b.a4_mean_hex_plaq_sun(exp102b._su4_expm_batch(-eps_f * Z_sp) @ Ubar_0, tab_t, 4)
    P_minus = exp103b.a4_mean_hex_plaq_sun(exp102b._su4_expm_batch(+eps_f * Z_sp) @ Ubar_0, tab_t, 4)
    dP_fd = (P_plus - P_minus) / (2.0 * eps_f)
    # Exact analytic derivative: each hex touched by 6 links, W_link sums 12 staples -> factor 1/(4*10*V) * (-Re Tr(Z Omega)) = +Tr(Z^dag Z)/(40 V)
    # Wait: Omega = U W, Z = Pi_sp4(Omega) is real-orthogonal projection with inner product Re Tr(A^dag B) = -Re Tr(A B):
    # d/de [Re Tr(exp(-e Z) Omega)] = -Re Tr(Z Omega) = +Re Tr(Z^dag Omega) = +Re Tr(Z^dag Z) = sum |Z_{ij}|^2!
    dP_exact = float(np.sum(np.abs(Z_sp) ** 2)) / (40.0 * V_t)
    flow_deriv_rel_err = abs(dP_fd - dP_exact) / abs(dP_exact)

    # 4. 4D L=4 USp(4) weak-coupling Gaussian equipartition at beta=120: 1.5*(1 - 1/256)/120 = 0.012451171875
    L4 = 4
    V4 = L4 ** 4
    U4_eq = np.zeros(V4 * 5 * 32, dtype=np.float64)
    VA_eq = np.zeros(32, dtype=np.float64); VB_eq = np.zeros(32, dtype=np.float64)
    p4_eq, _ = _c99_step_sp4(L4, 1, np.array([120.0]), np.zeros(1), 40, 80, 1, 104201, 0, U4_eq, VA_eq, VB_eq)
    def_meas = 1.0 - float(p4_eq[0])
    def_pred = 1.5 * (1.0 - 1.0 / float(V4)) / 120.0
    equip_rel_err = abs(def_meas - def_pred) / def_pred

    # 5. Philox4x32-10 SU(4) counter uniqueness, deterministic 1-vs-8 thread bit-exact replay, & MC check
    L_c, N5_c = 2, 3
    V_c = L_c ** 4
    bh_c = np.full(N5_c, 1.8, dtype=np.float64)
    bv_c = np.full(N5_c - 1, 30.0, dtype=np.float64)

    def _run_cbrng_probe(tid: int):
        u = np.zeros(N5_c * V_c * 5 * 32, dtype=np.float64)
        va = np.zeros((N5_c - 1) * V_c * 32, dtype=np.float64)
        vb = np.zeros((N5_c - 1) * V_c * 32, dtype=np.float64)
        rh = np.zeros(16, dtype=np.int64)
        p4, p5, ah = _c99_step_su4_cbrng(L_c, N5_c, bh_c, bv_c, 6, 6, 1, 0x104B0001, 7, 0, u, va, vb, rh)
        return p4, p5, ah, rh, u

    p4_1, p5_1, ah_1, rh_1, u_1 = _run_cbrng_probe(0)
    with ThreadPoolExecutor(max_workers=8) as ex:
        par_res = list(ex.map(_run_cbrng_probe, range(8)))
    cbrng_bit_exact = all(
        np.array_equal(p4_1, r[0]) and np.array_equal(p5_1, r[1]) and ah_1 == r[2] and np.array_equal(u_1, r[4])
        for r in par_res
    )
    # Logical counter uniqueness check across one full L=3, N5=7 sweep
    c_set = set()
    n_expected = 0
    for s in range(7):
        for cell in range(81):
            for a in range(5):
                c_set.add((0, s, cell, 0, a)); n_expected += 1
    for s in range(6):
        for cell in range(81):
            c_set.add((0, s, cell, 1, 0)); c_set.add((0, s, cell, 2, 0)); n_expected += 2
    counter_unique = (len(c_set) == n_expected)

    # Compare Philox4x32-10 vs xoshiro256** on 4D L=2 SU(4) at beta=12.0
    u_ph = np.zeros(V_c * 5 * 32, dtype=np.float64)
    u_xo = np.zeros(V_c * 5 * 32, dtype=np.float64)
    z32 = np.zeros(32, dtype=np.float64)
    p_ph, _, _ = _c99_step_su4_cbrng(L_c, 1, np.array([12.0]), np.zeros(1), 40, 120, 1, 0x104B0099, 0, 0, u_ph, z32, z32)
    p_xo_arr = np.zeros(120, dtype=np.float64)
    p5_dum = np.zeros(120, dtype=np.float64)
    dp = ctypes.POINTER(ctypes.c_double)
    rc_xo = _C99_LIB.run_5d_slab_mc_layered(
        L_c, 1, 0, 0, 4, np.array([12.0]).ctypes.data_as(dp), np.zeros(1).ctypes.data_as(dp),
        40, 120, 1, ctypes.c_uint64(104999), 0, u_xo.ctypes.data_as(dp), z32.ctypes.data_as(dp), z32.ctypes.data_as(dp),
        p_xo_arr.ctypes.data_as(dp), p5_dum.ctypes.data_as(dp),
    )
    assert rc_xo == 0
    philox_vs_xoshiro_diff = abs(float(p_ph[0]) - float(np.mean(p_xo_arr)))

    elapsed = time.perf_counter() - t0
    b0_g1_ok = bool(
        alg_rank == 10 and trace_mults == [2, 2, 4, 4]
        and max_sg_unit_err < 1e-14 and max_sg_symp_err < 1e-14 and max_local_act_err < 1e-13
        and haar_u2_err < 0.002 and max_slink_err < 0.004
        and all(v["abs_err"] < 0.005 for v in cond_checks.values())
    )
    b0_g2_ok = bool(
        py_c99_diff < 1e-13 and c99_unit_err < 1e-13 and c99_symp_err < 1e-13
        and abs(P0_0 - P0_g) < 1e-12 and abs(Pf_0 - Pf_g) < 1e-12
        and abs(P0_0 - P0_3) < 1e-12 and abs(Pf_0 - Pf_3) < 1e-12
        and st_pol0["max_symp_err"] < 1e-13 and st_pol0["branch_failures"] == 0
        and z_symp_err < 1e-14 and z_anti_err < 1e-14
        and flow_deriv_rel_err < 1e-6 and abs(Pf_0 - Pf_8) < 1e-5 and flow_err_0 < 1e-12
        and equip_rel_err < 0.02
    )
    print(
        f"[B0] done in {elapsed:.1f}s | G1={b0_g1_ok} (rank={alg_rank}, mults={trace_mults}, max_slink={max_slink_err:.4f}) | "
        f"G2={b0_g2_ok} (flow_d_err={flow_deriv_rel_err:.2e}, equip_rel={100*equip_rel_err:.3f}%) | "
        f"Philox bit_exact={cbrng_bit_exact} diff_vs_xo={philox_vs_xoshiro_diff:.5f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "G1_sp4_algebra_and_heatbath_pass": b0_g1_ok,
        "G2_sp4_gauge_polar_flow_and_equipartition_pass": b0_g2_ok,
        "sp4_algebra_rank": alg_rank,
        "sp4_subgroup_trace_multiplicities": trace_mults,
        "max_sg_unit_err": max_sg_unit_err,
        "max_sg_symp_err": max_sg_symp_err,
        "max_local_action_err": max_local_act_err,
        "haar_u2_mc": u2_haar.value, "haar_u2_exact": 0.0625, "haar_u2_err": haar_u2_err,
        "single_link_vs_toeplitz_hankel": single_link_checks,
        "max_single_link_err": max_slink_err,
        "subgroup_scalar_conditionals": cond_checks,
        "py_vs_c99_hex_diff": py_c99_diff,
        "c99_link_unit_err": c99_unit_err, "c99_link_symp_err": c99_symp_err,
        "gauge_inv_P0_diff": abs(P0_0 - P0_g), "gauge_inv_Pflow_diff": abs(Pf_0 - Pf_g),
        "ref_slice_P0_diff": abs(P0_0 - P0_3), "ref_slice_Pflow_diff": abs(Pf_0 - Pf_3),
        "polar_stats": st_pol0,
        "flow_Z_symp_err": z_symp_err, "flow_Z_anti_err": z_anti_err,
        "flow_deriv_rel_err": flow_deriv_rel_err,
        "flow_4vs8_diff": abs(Pf_0 - Pf_8), "flow_unit_symp_err": flow_err_0,
        "sp4_L4_beta120_equipartition": {
            "measured_deficit": def_meas, "gaussian_pred": def_pred, "rel_err": equip_rel_err,
        },
        "philox_cbrng_tests": {
            "counter_unique": counter_unique,
            "bit_exact_1_vs_8_threads": cbrng_bit_exact,
            "attempt_hash_sample": hex(ah_1),
            "rej_hist_sample": [int(x) for x in rh_1],
            "philox_vs_xoshiro_L2_beta12_diff": philox_vs_xoshiro_diff,
        },
    }


# ==============================================================================
# PART B1 — NATIVE L=4 USp(4)=Sp(4) LADDER & 5D SLAB CALIBRATION (N_5=8 vs N_5=7)
# ==============================================================================

def _run_4d_sp4_L4_point(beta: float, seed: int, cold: bool) -> dict[str, Any]:
    L = 4
    V = L ** 4
    tab = exp102b._build_a4_index_tables(L)
    U4 = np.zeros(V * 5 * 32, dtype=np.float64)
    VA = np.zeros(32, dtype=np.float64); VB = np.zeros(32, dtype=np.float64)
    bh = np.array([beta], dtype=np.float64); bv = np.zeros(1, dtype=np.float64)
    n_therm = 40 if cold else 60
    _c99_step_sp4(L, 1, bh, bv, n_therm, 1, 1, seed, (0 if cold else 1), U4, VA, VB)
    p0s, pfs = [], []
    for k in range(16):
        _c99_step_sp4(L, 1, bh, bv, 4, 1, 1, seed + 100 + 17 * k, 2, U4, VA, VB)
        U_l = U4.view(np.complex128).reshape(V, 5, 4, 4)
        p0s.append(exp103b.a4_mean_hex_plaq_sun(U_l, tab, 4))
        pf, _, _ = a4_wilson_flow_rk3_sp4(U_l, tab, dt=0.01, n_steps=4)
        pfs.append(pf)
    return {
        "group": "Sp(4)", "L": L, "beta": float(beta), "A_lat": float(CG_SP4_A4 * beta),
        "cold_start": cold, "seed": seed,
        "P0_mean": float(np.mean(p0s)), "P0_se": float(np.std(p0s, ddof=1) / math.sqrt(len(p0s))),
        "P0_flow_mean": float(np.mean(pfs)), "P0_flow_se": float(np.std(pfs, ddof=1) / math.sqrt(len(pfs))),
        "P0_samples": p0s, "P0_flow_samples": pfs,
    }


def _run_5d_sp4_L4_slab(
    sp4_clr: Sp4CLRSolver, tag: str, N5: int, xi_geom: float, mode: str, cold: bool,
    seed_base: int, frozen_profile: tuple[np.ndarray, np.ndarray] | None = None
) -> dict[str, Any]:
    """56-epoch L=4 (V=256) native USp(4)=Sp(4) 5D slab preserving the last 16 pre-update projections."""
    L = 4
    V = L ** 4
    n_epochs = 56
    n_vert = N5 - 1
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    tab = exp102b._build_a4_index_tables(L)

    if mode == "living":
        Kh = np.full(N5, sp4_clr.K_r7, dtype=np.float64)
        Kv = np.full(n_vert, sp4_clr.K_r7, dtype=np.float64)
    elif mode == "frozen_profile":
        assert frozen_profile is not None
        Kh = frozen_profile[0].copy()
        Kv = frozen_profile[1].copy()
    elif mode == "frozen_uniform":
        Kh = np.full(N5, sp4_clr.K_r7, dtype=np.float64)
        Kv = np.full(n_vert, sp4_clr.K_r7, dtype=np.float64)
    else:
        raise ValueError(mode)

    U4 = np.zeros(N5 * V * 5 * 32, dtype=np.float64)
    VA = np.zeros(n_vert * V * 32, dtype=np.float64)
    VB = np.zeros(n_vert * V * 32, dtype=np.float64)

    hist_Kw, hist_ia, hist_cap = [], [], []
    P0_samps, Pf_samps = [], []
    min_sv_all = 1e9
    max_symp_pol = 0.0
    bfails = 0

    for ep in range(n_epochs):
        bh = np.array([Kh[s] if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([(rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
        imode = (0 if cold else 1) if ep == 0 else 2
        nth = (32 if cold else 44) if ep == 0 else 6
        P4, P5 = _c99_step_sp4(L, N5, bh, bv, nth, 10, (1 if ep == 0 else 0), seed_base + 31 * ep, imode, U4, VA, VB)
        P4s = 0.5 * (P4 + P4[::-1]); P5s = 0.5 * (P5 + P5[::-1])

        # Pre-update action-weighted zero-mode projection on last 16 epochs
        if ep >= n_epochs - 16:
            Ubar, st_pol = project_5d_to_4d_zeromode_sp4(U4, VA, VB, np.maximum(bh, 1e-12), tab, N5, z_ref=0)
            P0_samps.append(exp103b.a4_mean_hex_plaq_sun(Ubar, tab, 4))
            pf, _, _ = a4_wilson_flow_rk3_sp4(Ubar, tab, dt=0.01, n_steps=4)
            Pf_samps.append(pf)
            min_sv_all = min(min_sv_all, st_pol["min_sv"])
            max_symp_pol = max(max_symp_pol, st_pol["max_symp_err"])
            bfails += st_pol["branch_failures"]

        if mode == "living":
            alive_h = Kh > K_cut
            alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
            dt = eta_dt / 32.0
            Kh_n = np.zeros(N5, dtype=np.float64)
            for s in range(N5):
                if not alive_h[s]:
                    continue
                r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
                num, den = 12.0 * P4s[s], 12.0
                if s > 0 and alive_v[s - 1]:
                    num += P5s[s - 1]; den += 1.0
                if s < n_vert and alive_v[s]:
                    num += P5s[s]; den += 1.0
                c_s = num / den
                k = float(Kh[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_s * sp4_clr.R_fast(k) - 2.0 * k / r_eff))
                Kh_n[s] = k if k > K_cut else 0.0
            Kv_n = np.zeros(n_vert, dtype=np.float64)
            for s in range(n_vert):
                if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                    continue
                r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
                c_v = float(P5s[s])
                k = float(Kv[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_v * sp4_clr.R_fast(k) - 2.0 * k / r_v))
                Kv_n[s] = k if k > K_cut else 0.0
            Kh, Kv = Kh_n, Kv_n

        hist_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        hist_ia.append(float(CG_SP4_A4 * np.sum(Kh)))
        # Coherence Capital C = sum_s (c_s * R_G(K_s)) * rho_s
        hist_cap.append(float(np.sum(P4s * np.array([sp4_clr.R_fast(float(k)) for k in Kh]))))

    slope_kw = exp100b.ols_slope(hist_Kw[-16:])
    slope_ia = exp100b.ols_slope(hist_ia[-16:])
    alive_h_cnt = int(np.sum(Kh > K_cut))
    alive_v_cnt = int(np.sum(Kv > K_cut))
    alive_all = bool(alive_h_cnt == N5 and alive_v_cnt == n_vert)
    stationary = bool(alive_all and abs(slope_kw) <= 0.004 and abs(slope_ia) <= 0.12)
    return {
        "tag": tag, "group": "Sp(4)", "L": L, "N5": N5, "xi_geom": xi_geom,
        "mode": mode, "cold_start": cold, "seed_base": seed_base, "n_epochs": n_epochs,
        "uv_cutoff_safe": bool(xi_geom <= N5),
        "n_alive_h": alive_h_cnt, "n_alive_v": alive_v_cnt,
        "K_h_profile": [float(x) for x in Kh], "K_v_profile": [float(x) for x in Kv],
        "K_wall_final": float(0.5 * (Kh[0] + Kh[-1])),
        "K_bulk_final": float(np.mean(Kh[1:-1])),
        "K_v_mean_final": float(np.mean(Kv)),
        "A_bare_final": float(CG_SP4_A4 * np.sum(Kh)),
        "A_bare_last16_mean": float(np.mean(hist_ia[-16:])),
        "coherence_capital_last16_mean": float(np.mean(hist_cap[-16:])),
        "slope_Kw_last16": float(slope_kw), "slope_ia_last16": float(slope_ia),
        "stationarity_status": "stationary_alive" if (mode != "living" or stationary) else ("alive_drifting" if alive_all else "collapsed"),
        "zeromode": {
            "P0_mean": float(np.mean(P0_samps)), "P0_se": float(np.std(P0_samps, ddof=1) / math.sqrt(len(P0_samps))),
            "P0_flow_mean": float(np.mean(Pf_samps)), "P0_flow_se": float(np.std(Pf_samps, ddof=1) / math.sqrt(len(Pf_samps))),
            "min_sv": min_sv_all, "max_symp_err": max_symp_pol, "branch_failures": bfails,
            "P0_samples": P0_samps, "P0_flow_samples": Pf_samps,
        },
    }


def _invert_ladder_block_bootstrap(
    obs_samps: np.ndarray, ladder: list[dict], sample_key: str, mean_key: str, n_boot: int, seed: int
) -> dict[str, Any]:
    """Correlated circular block-bootstrap (block length 2) jointly resampling 4D ladder and 5D slab."""
    rng = np.random.default_rng(seed)
    xs = np.array([r["A_lat"] for r in ladder], dtype=np.float64)
    ys = np.array([r[mean_key] for r in ladder], dtype=np.float64)
    y_obs = float(np.mean(obs_samps))
    in_range = bool(ys[0] <= y_obs <= ys[-1])
    a_pt = float(np.interp(y_obs, ys, xs)) if in_range else float("nan")
    lad_mat = np.array([r[sample_key] for r in ladder], dtype=np.float64)
    n_k, m_l = lad_mat.shape
    m_5 = len(obs_samps)
    blen = 2

    def _blk_sample(arr: np.ndarray, m_len: int) -> np.ndarray:
        n_blks = m_len // blen
        starts = rng.integers(0, m_len, size=n_blks)
        idx = np.concatenate([(s + np.arange(blen)) % m_len for s in starts])
        return arr[..., idx]

    boots = []
    for _ in range(n_boot):
        y5_b = float(np.mean(_blk_sample(obs_samps, m_5)))
        yl_b = np.mean(_blk_sample(lad_mat, m_l), axis=1)
        if np.all(np.diff(yl_b) > 0.0) and yl_b[0] <= y5_b <= yl_b[-1]:
            boots.append(float(np.interp(y5_b, yl_b, xs)))
    return {
        "obs_mean": y_obs, "in_monotone_range": in_range,
        "A_eq_4D_lat": a_pt,
        "se_joint_block_boot": float(np.std(boots, ddof=1)) if len(boots) >= 2 else float("nan"),
        "n_boot_valid": len(boots),
        "boots": boots,
    }


def _paired_ladder_diff_block_bootstrap(
    samps_a: np.ndarray, samps_b: np.ndarray, ladder: list[dict], sample_key: str, n_boot: int, seed: int
) -> dict[str, Any]:
    """Paired circular block-bootstrap (block length 2) sharing the EXACT same 4D ladder draw across slabs A & B.
    Reports both synchronized-rung starts and independent-rung starts (since 4D ladder rungs are independently seeded).
    """
    rng = np.random.default_rng(seed)
    xs = np.array([r["A_lat"] for r in ladder], dtype=np.float64)
    lad_mat = np.array([r[sample_key] for r in ladder], dtype=np.float64)
    n_k, m_l = lad_mat.shape
    m_a, m_b = len(samps_a), len(samps_b)
    blen = 2

    def _blk_sample(arr: np.ndarray, m_len: int) -> np.ndarray:
        n_blks = m_len // blen
        starts = rng.integers(0, m_len, size=n_blks)
        idx = np.concatenate([(s + np.arange(blen)) % m_len for s in starts])
        return arr[..., idx]

    diffs_sync = []
    for _ in range(n_boot):
        yl_b = np.mean(_blk_sample(lad_mat, m_l), axis=1)
        if not np.all(np.diff(yl_b) > 0.0):
            continue
        ya_b = float(np.mean(_blk_sample(samps_a, m_a)))
        yb_b = float(np.mean(_blk_sample(samps_b, m_b)))
        if yl_b[0] <= ya_b <= yl_b[-1] and yl_b[0] <= yb_b <= yl_b[-1]:
            diffs_sync.append(float(np.interp(ya_b, yl_b, xs) - np.interp(yb_b, yl_b, xs)))

    rng_ind = np.random.default_rng(seed + 1000)
    diffs_ind = []
    for _ in range(n_boot):
        n_blks_l = m_l // blen
        yl_b = np.empty(n_k, dtype=np.float64)
        for k in range(n_k):
            starts = rng_ind.integers(0, m_l, size=n_blks_l)
            idx = np.concatenate([(s + np.arange(blen)) % m_l for s in starts])
            yl_b[k] = float(np.mean(lad_mat[k, idx]))
        if not np.all(np.diff(yl_b) > 0.0):
            continue
        st_a = rng_ind.integers(0, m_a, size=m_a // blen)
        ya_b = float(np.mean(samps_a[np.concatenate([(s + np.arange(blen)) % m_a for s in st_a])]))
        st_b = rng_ind.integers(0, m_b, size=m_b // blen)
        yb_b = float(np.mean(samps_b[np.concatenate([(s + np.arange(blen)) % m_b for s in st_b])]))
        if yl_b[0] <= ya_b <= yl_b[-1] and yl_b[0] <= yb_b <= yl_b[-1]:
            diffs_ind.append(float(np.interp(ya_b, yl_b, xs) - np.interp(yb_b, yl_b, xs)))

    return {
        "se_paired_shared_ladder_boot": float(np.std(diffs_sync, ddof=1)) if len(diffs_sync) >= 2 else float("nan"),
        "se_paired_independent_rung_starts_boot": float(np.std(diffs_ind, ddof=1)) if len(diffs_ind) >= 2 else float("nan"),
        "n_boot_valid": len(diffs_sync),
        "n_boot_valid_indep_rungs": len(diffs_ind),
    }


def run_part_b1_native_sp4_L4(
    sp4_clr: Sp4CLRSolver, d103a: dict, d103b: dict, d104a: dict
) -> dict[str, Any]:
    t0 = time.perf_counter()
    s4_sp4 = float(d104a["parts"]["a1_hypercolor_betas_anomalies_and_casimir_inversion"]["four_dim_shifts_A4_and_Z4"]["A4_aeff"]["Sp(4)"])
    rvh_iso = RVH_ISO_A4

    # 1. 12-point cold 4D L=4 USp(4) ladder + 2 hot checks (12, 15) in parallel
    betas = [8.0, 9.0, 10.0, 11.0, 12.0, 13.0, 14.0, 15.0, 16.0, 18.0, 21.0, 24.0]
    cal_jobs = [(b, 71000 + i * 37, True) for i, b in enumerate(betas)] + [
        (12.0, 71901, False), (15.0, 71902, False),
    ]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        cal_res = list(ex.map(lambda z: _run_4d_sp4_L4_point(*z), cal_jobs))
    lad_cold = cal_res[:12]
    lad_hot = cal_res[12:]
    mono_p0 = bool(all(lad_cold[i + 1]["P0_mean"] > lad_cold[i]["P0_mean"] for i in range(11)))
    mono_pf = bool(all(lad_cold[i + 1]["P0_flow_mean"] > lad_cold[i]["P0_flow_mean"] for i in range(11)))

    # 2. Wave 1: Living Cold/Hot + Uniform-Frozen for N_5=8 and N_5=7 (6 runs in parallel!)
    w1_specs = [
        ("L4_Sp4_N8_xi6_Liv_Cold", 8, 6.0, "living", True, 72001, None),
        ("L4_Sp4_N8_xi6_Liv_Hot",  8, 6.0, "living", False, 72002, None),
        ("L4_Sp4_N8_xi6_FrzUnif",  8, 6.0, "frozen_uniform", True, 72003, None),
        ("L4_Sp4_N7_xi6_Liv_Cold", 7, 6.0, "living", True, 72101, None),
        ("L4_Sp4_N7_xi6_Liv_Hot",  7, 6.0, "living", False, 72102, None),
        ("L4_Sp4_N7_xi6_FrzUnif",  7, 6.0, "frozen_uniform", True, 72103, None),
    ]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        w1_res = list(ex.map(lambda z: _run_5d_sp4_L4_slab(sp4_clr, *z), w1_specs))
    runs = {r["tag"]: r for r in w1_res}

    # Wave 2: Profile-Frozen matched to Living Cold profiles for N_5=8 and N_5=7
    w2_specs = [
        ("L4_Sp4_N8_xi6_FrzProf", 8, 6.0, "frozen_profile", True, 72004,
         (np.array(runs["L4_Sp4_N8_xi6_Liv_Cold"]["K_h_profile"]), np.array(runs["L4_Sp4_N8_xi6_Liv_Cold"]["K_v_profile"]))),
        ("L4_Sp4_N7_xi6_FrzProf", 7, 6.0, "frozen_profile", True, 72104,
         (np.array(runs["L4_Sp4_N7_xi6_Liv_Cold"]["K_h_profile"]), np.array(runs["L4_Sp4_N7_xi6_Liv_Cold"]["K_v_profile"]))),
    ]
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        w2_res = list(ex.map(lambda z: _run_5d_sp4_L4_slab(sp4_clr, *z), w2_specs))
    for r in w2_res:
        runs[r["tag"]] = r

    # 3. Correlated block-bootstrap calibration + exact 1-loop T_open evaluated on EACH run's actual profile!
    for idx, (tag, rec) in enumerate(runs.items()):
        zm = rec["zeromode"]
        inv_p0 = _invert_ladder_block_bootstrap(np.array(zm["P0_samples"]), lad_cold, "P0_samples", "P0_mean", 1000, 73001 + idx)
        inv_pf = _invert_ladder_block_bootstrap(np.array(zm["P0_flow_samples"]), lad_cold, "P0_flow_samples", "P0_flow_mean", 1000, 73101 + idx)
        # Exact 1-loop T_open on this run's actual living/frozen profile (non-circular comparison!)
        Kh_r = np.array(rec["K_h_profile"], dtype=np.float64)
        Kv_r = np.array(rec["K_v_profile"], dtype=np.float64)
        _, ev_o, _ = exp102a._build_slab_D(Kh_r, Kv_r, rvh_iso * (rec["xi_geom"] ** 2), periodic=False)
        T_1loop = float(exp103a._eval_heavy_magnetic_strip_sun(ev_o[1:], C_A=3.0, C_F=5.0 / 4.0, L1_list=(16, 24, 32), M34=10, M12=20)["T_total"])
        A_b = rec["A_bare_last16_mean"]
        dA_p0 = (inv_p0["A_eq_4D_lat"] - A_b) if inv_p0["in_monotone_range"] else None
        dA_pf = (inv_pf["A_eq_4D_lat"] - A_b) if inv_pf["in_monotone_range"] else None
        rec["nonpert_calibration"] = {
            "from_P0": {k: v for k, v in inv_p0.items() if k != "boots"},
            "from_P0_flow": {k: v for k, v in inv_pf.items() if k != "boots"},
            "A_MSbar_P0": (inv_p0["A_eq_4D_lat"] + s4_sp4) if inv_p0["in_monotone_range"] else None,
            "A_MSbar_flow": (inv_pf["A_eq_4D_lat"] + s4_sp4) if inv_pf["in_monotone_range"] else None,
            "A_MSbar_perturbative_1loop_independent": A_b + s4_sp4 + T_1loop,
            "direct_heavy_shift_P0": dA_p0,
            "direct_heavy_shift_flow": dA_pf,
            "ref_1loop_T_open_actual_profile": T_1loop,
            "heavy_residual_P0": (dA_p0 - T_1loop) if dA_p0 is not None else None,
            "heavy_residual_flow": (dA_pf - T_1loop) if dA_pf is not None else None,
            "beats_zero_heavy_both": bool(
                dA_p0 is not None and dA_pf is not None
                and abs(dA_p0 - T_1loop) < abs(dA_p0)
                and abs(dA_pf - T_1loop) < abs(dA_pf)
            ),
            "observable_spread_P0_vs_flow": (
                abs(inv_p0["A_eq_4D_lat"] - inv_pf["A_eq_4D_lat"])
                if (inv_p0["in_monotone_range"] and inv_pf["in_monotone_range"]) else None
            ),
        }

    # Paired thickness difference Sp(4) N_5=8 minus N_5=7 (true shared-ladder circular block-bootstrap SE + quadrature!)
    c8 = runs["L4_Sp4_N8_xi6_Liv_Cold"]["nonpert_calibration"]
    c7 = runs["L4_Sp4_N7_xi6_Liv_Cold"]["nonpert_calibration"]
    diff_n8_n7_p0 = c8["A_MSbar_P0"] - c7["A_MSbar_P0"]
    diff_n8_n7_pf = c8["A_MSbar_flow"] - c7["A_MSbar_flow"]
    pair_p0 = _paired_ladder_diff_block_bootstrap(
        np.array(runs["L4_Sp4_N8_xi6_Liv_Cold"]["zeromode"]["P0_samples"]),
        np.array(runs["L4_Sp4_N7_xi6_Liv_Cold"]["zeromode"]["P0_samples"]),
        lad_cold, "P0_samples", 1000, 73201,
    )
    pair_pf = _paired_ladder_diff_block_bootstrap(
        np.array(runs["L4_Sp4_N8_xi6_Liv_Cold"]["zeromode"]["P0_flow_samples"]),
        np.array(runs["L4_Sp4_N7_xi6_Liv_Cold"]["zeromode"]["P0_flow_samples"]),
        lad_cold, "P0_flow_samples", 1000, 73202,
    )
    diff_se_p0 = pair_p0["se_paired_shared_ladder_boot"]
    diff_se_pf = pair_pf["se_paired_shared_ladder_boot"]
    diff_se_p0_quad = math.hypot(c8["from_P0"]["se_joint_block_boot"], c7["from_P0"]["se_joint_block_boot"])
    diff_se_pf_quad = math.hypot(c8["from_P0_flow"]["se_joint_block_boot"], c7["from_P0_flow"]["se_joint_block_boot"])

    # Matched L=4 pure-gauge Direct Pati-Salam court (EXP-LP-103B L=4 SU(4)/Chiral + EXP-LP-104B native L=4 Sp(4)!)
    b1_103 = d103b["parts"]["b1_cross_group_L4_openslab_calibration"]["five_dim_L4_runs"]
    A4_L4 = float(b1_103["L4_SU4_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_flow"])
    A4_L4_lat = float(b1_103["L4_SU4_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["from_P0_flow"]["A_eq_4D_lat"])
    A2_ch_L4 = float(b1_103["L4_Chiral_N8_xi6_Liv_PG_Cold"]["nonpert_calibration"]["A_MSbar_flow"])
    s4_su4 = float(d104a["parts"]["a1_hypercolor_betas_anomalies_and_casimir_inversion"]["four_dim_shifts_A4_and_Z4"]["A4_aeff"]["SU(4)"])

    _f = lambda x: float(Fraction(str(x)))
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]
    b_chiR = np.array([_f(x) for x in a1_103["exact_rational_betas"]["PS_chiR"]["b"]], dtype=np.float64)
    B_chiR = np.array([[_f(x) for x in r] for r in a1_103["exact_rational_betas"]["PS_chiR"]["B"]], dtype=np.float64)
    betas_100b = exp100b.build_ps_and_flipped_betas(exp100a)
    b_ir, B_ir = betas_100b["ps_ir"]
    b_sm, B_sm = betas_100b["sm"]
    ext = dict(exp101a.PDG2024_EXTERNAL_BUNDLE)
    mass_ratios = {k: ext[k] for k in ("m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ", "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ")}

    matched_L4_ps = []
    for nh, Ah_val, Ah_lat in [
        (8, c8["A_MSbar_flow"], c8["from_P0_flow"]["A_eq_4D_lat"]),
        (7, c7["A_MSbar_flow"], c7["from_P0_flow"]["A_eq_4D_lat"]),
    ]:
        for weak_lbl, A2_val in [("Chiral_d4_L4_N8", A2_ch_L4), ("Equal_Weak_CF_A2_eq_A4", A4_L4)]:
            for t_br in (0.0, 2.0):
                rg = exp103a._run_patisalam_2loop_clean(b_chiR, B_chiR, b_ir, B_ir, b_sm, B_sm, A4_L4, A2_val, A2_val, Ah_val, t_br, 4.0)
                ev = None
                if rg["valid"]:
                    m = exp099a.scheme_consistent_matching(rg["A_IR_6f_clean"], mass_ratios, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"])
                    s2 = float(m["s2_5f_PDG_Eq10p27"]); als = float(m["alpha_s_5f_top_decoupled"]); a0 = float(m["alpha_OS_inv_0_measured_had5_arm"])
                    ev = {
                        "sin2_thetaW_5f": s2, "alpha_s_5f": als, "inv_alpha_OS_0": a0,
                        "pass_sin2_thetaW": bool(abs(s2 - ext["sin2_thetaW_MSbar_MZ_5f"]) <= ext["sin2_thetaW_tol_theory"]),
                        "pass_alpha_s": bool(abs(als - ext["alpha_s_MZ_5f"]) <= ext["alpha_s_tol_theory"]),
                        "pass_inv_alpha_0": bool(abs(a0 - ext["inv_alpha_OS_0"]) <= ext["inv_alpha_0_tol_theory"]),
                    }
                    ev["within_all3_tol"] = bool(ev["pass_sin2_thetaW"] and ev["pass_alpha_s"] and ev["pass_inv_alpha_0"])
                matched_L4_ps.append({
                    "N5_SU4": 8, "N5_Sp4": nh, "weak_arm": weak_lbl, "t_break": t_br,
                    "A4_L4_flow": A4_L4, "A2_L4": A2_val, "Ah_L4_Sp4_flow": Ah_val,
                    "Ah_minus_A4_total": Ah_val - A4_L4,
                    "Ah_minus_A4_lattice_only": Ah_lat - A4_L4_lat,
                    "Ah_minus_A4_1loop_conv": s4_sp4 - s4_su4,
                    "valid": rg["valid"], "t_hc": rg.get("t_hc"), "pdg_eval": ev,
                })

    # Clean raw sample lists from JSON while preserving exact summaries
    for r in lad_cold + lad_hot:
        r.pop("P0_samples", None); r.pop("P0_flow_samples", None)
    for rec in runs.values():
        rec["zeromode"].pop("P0_samples", None); rec["zeromode"].pop("P0_flow_samples", None)

    elapsed = time.perf_counter() - t0
    print(
        f"[B1] done in {elapsed:.1f}s | mono=(P0:{mono_p0}, flow:{mono_pf}) | "
        f"Sp4_N8 A_MSbar={c8['A_MSbar_P0']:.3f}/{c8['A_MSbar_flow']:.3f} (dA={c8['direct_heavy_shift_flow']:.3f} vs T={c8['ref_1loop_T_open_actual_profile']:.3f}) | "
        f"Sp4_N7 A_MSbar={c7['A_MSbar_P0']:.3f}/{c7['A_MSbar_flow']:.3f} (dA={c7['direct_heavy_shift_flow']:.3f} vs T={c7['ref_1loop_T_open_actual_profile']:.3f}) | "
        f"N8-N7={diff_n8_n7_pf:+.3f}±{diff_se_pf:.3f} | Sp4_N8-SU4_N8={c8['A_MSbar_flow']-A4_L4:+.3f} | Sp4_N7-SU4_N8={c7['A_MSbar_flow']-A4_L4:+.3f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "sp4_4d_L4_ladder_cold": lad_cold,
        "sp4_4d_L4_ladder_hot_checks": lad_hot,
        "ladder_strictly_monotone_P0": mono_p0,
        "ladder_strictly_monotone_flow": mono_pf,
        "five_dim_L4_sp4_runs": runs,
        "paired_thickness_difference_N8_minus_N7": {
            "diff_P0": diff_n8_n7_p0, "se_P0": diff_se_p0,
            "se_P0_independent_rung_starts": pair_p0["se_paired_independent_rung_starts_boot"],
            "se_P0_independent_quadrature": diff_se_p0_quad,
            "n_boot_valid_P0": pair_p0["n_boot_valid"],
            "diff_flow": diff_n8_n7_pf, "se_flow": diff_se_pf,
            "se_flow_independent_rung_starts": pair_pf["se_paired_independent_rung_starts_boot"],
            "se_flow_independent_quadrature": diff_se_pf_quad,
            "n_boot_valid_flow": pair_pf["n_boot_valid"],
        },
        "native_L4_Sp4_vs_locked_103B_L4_SU4_N8": {
            "A4_L4_SU4_N8_flow": A4_L4,
            "Ah_L4_Sp4_N8_flow": c8["A_MSbar_flow"],
            "Ah_L4_Sp4_N7_flow": c7["A_MSbar_flow"],
            "equal_N8_gap_Sp4_minus_SU4": c8["A_MSbar_flow"] - A4_L4,
            "equal_N8_lattice_gap_only": c8["from_P0_flow"]["A_eq_4D_lat"] - A4_L4_lat,
            "shared_1loop_4D_conversion_Sp4_minus_SU4": s4_sp4 - s4_su4,
            "thin_N7_offset_Sp4_minus_SU4": c7["A_MSbar_flow"] - A4_L4,
            "classification": "Non-perturbative L=4 pure-gauge lattice calibration with shared perturbative 1-loop 4D scheme conversion; bootstrap SE excludes conversion systematics.",
        },
        "matched_L4_pure_gauge_patisalam_comparison": matched_L4_ps,
    }


# ==============================================================================
# PART B2 — PREREGISTERED 16-BLOCK PHILOX4x32-10 LIVING CURVATURE-EXCESS &
#           COMPLIANCE CONFIRMATION + 8-BLOCK INDEPENDENT-RNG DIAGNOSTIC
# ==============================================================================

def _run_su4_b2_cbrng_arm(
    clr: exp100b.MultiGroupCLRSolver, mode: str, n_epochs: int,
    seed_key: int, epoch_offset: int, ext_db_h: float,
    init_Kh: np.ndarray, init_Kv: np.ndarray,
    init_U4: np.ndarray, init_VA: np.ndarray, init_VB: np.ndarray,
    lin_params: dict[str, np.ndarray] | None = None,
) -> dict[str, Any]:
    """Run exact matched-sweep L=3, N_5=7, xi=6.5 SU(4) continuation using counter-based Philox4x32-10,
    recording full epoch-level trajectories, rejection attempt histograms, and exact 32-substep rho_e.
    """
    L, N5 = 3, 7
    xi_geom = 6.5
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    n_vert = N5 - 1

    Kh = init_Kh.copy(); Kv = init_Kv.copy()
    U4 = init_U4.copy(); VA = init_VA.copy(); VB = init_VB.copy()

    pre_Kw, post_Kw, cw_hist, p4w_hist, ia_hist = [], [], [], [], []
    rho_w_hist, keq_w_hist, ep_id_err_hist = [], [], []
    rej_hist = np.zeros(16, dtype=np.int64)
    attempt_hashes = []
    total_hb = 0
    total_meas = 0

    for ep in range(n_epochs):
        pre_kw_val = float(0.5 * (Kh[0] + Kh[-1]))
        pre_Kw.append(pre_kw_val)
        bh = np.array([max(0.0, Kh[s] + ext_db_h) if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([(rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
        nth, nm = 6, 10
        total_hb += nth + nm; total_meas += nm
        P4, P5, ah = _c99_step_su4_cbrng(
            L, N5, bh, bv, nth, nm, 0, seed_key, epoch_offset + ep, 2, U4, VA, VB, rej_hist
        )
        attempt_hashes.append(ah)
        P4s = 0.5 * (P4 + P4[::-1]); P5s = 0.5 * (P5 + P5[::-1])
        c_w = float((12.0 * P4s[0] + P5s[0]) / 13.0)
        p4w_hist.append(float(P4s[0]))
        cw_hist.append(c_w)

        alive_h = Kh > K_cut
        alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
        dt = eta_dt / 32.0
        Kh_n = np.zeros(N5, dtype=np.float64)
        Kv_n = np.zeros(n_vert, dtype=np.float64)

        if mode == "living":
            for s in range(N5):
                if not alive_h[s]:
                    continue
                r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
                num, den = 12.0 * P4s[s], 12.0
                if s > 0 and alive_v[s - 1]: num += P5s[s - 1]; den += 1.0
                if s < n_vert and alive_v[s]: num += P5s[s]; den += 1.0
                c_s = num / den
                k = float(Kh[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff))
                Kh_n[s] = k if k > K_cut else 0.0
            for s in range(n_vert):
                if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                    continue
                r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
                c_v = float(P5s[s]); k = float(Kv[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v))
                Kv_n[s] = k if k > K_cut else 0.0
        elif mode == "living_tangent_linear":
            # Exact curvature-only ablation retaining state-dependent mobility R(K) (Module 104 Part 2!)
            assert lin_params is not None
            rho_w_s = []
            keq_w_s = []
            id_err_s = []
            for s in range(N5):
                if not alive_h[s]:
                    continue
                num, den = 12.0 * P4s[s], 12.0
                if s > 0 and alive_v[s - 1]: num += P5s[s - 1]; den += 1.0
                if s < n_vert and alive_v[s]: num += P5s[s]; den += 1.0
                c_s = num / den
                k0 = float(lin_params["Kh0"][s])
                c0 = float(lin_params["ch0"][s])
                f0 = float(lin_params["fh0"][s])
                k_pre_s = float(Kh[s])
                k = k_pre_s
                rho_prod = 1.0
                for _ in range(32):
                    R_k = clr.R_fast("SU(4)", k)
                    F_lin = c0 + f0 * (k - k0)
                    rho_prod *= (1.0 - dt * f0 * R_k)
                    k = max(0.0, k + dt * R_k * (c_s - F_lin))
                Kh_n[s] = k if k > K_cut else 0.0
                if s in (0, N5 - 1) and k > K_cut:
                    k_eq_s = k0 + (c_s - c0) / f0
                    pred_post = k_eq_s - (rho_prod / (1.0 - rho_prod)) * (k - k_pre_s)
                    rho_w_s.append(rho_prod)
                    keq_w_s.append(k_eq_s)
                    id_err_s.append(abs(k - pred_post))
            for s in range(n_vert):
                if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut):
                    continue
                c_v = float(P5s[s])
                k0 = float(lin_params["Kv0"][s]); c0 = float(lin_params["cv0"][s]); f0 = float(lin_params["fv0"][s])
                k = float(Kv[s])
                for _ in range(32):
                    F_lin = c0 + f0 * (k - k0)
                    k = max(0.0, k + dt * clr.R_fast("SU(4)", k) * (c_v - F_lin))
                Kv_n[s] = k if k > K_cut else 0.0
            rho_w_hist.append(float(np.mean(rho_w_s)) if rho_w_s else float("nan"))
            keq_w_hist.append(float(np.mean(keq_w_s)) if keq_w_s else float("nan"))
            ep_id_err_hist.append(float(max(id_err_s)) if id_err_s else float("nan"))
        else:
            raise ValueError(mode)

        Kh, Kv = Kh_n, Kv_n
        post_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        ia_hist.append(float(CG_SU4_A4 * np.sum(Kh)))

    alive_all = bool(np.all(Kh > K_cut))
    slope_kw = exp100b.ols_slope(post_Kw[-32:])
    slope_ia = exp100b.ols_slope(ia_hist[-32:])
    stationary = bool(alive_all and abs(slope_kw) <= 0.004 and abs(slope_ia) <= 0.12)

    def _slice_stats(lo: int, hi: int) -> dict[str, float]:
        return {
            "K_wall_post": float(np.mean(post_Kw[lo:hi])),
            "K_wall_pre": float(np.mean(pre_Kw[lo:hi])),
            "c_wall": float(np.mean(cw_hist[lo:hi])),
            "P4_wall": float(np.mean(p4w_hist[lo:hi])),
            "K_end_minus_start": float(post_Kw[hi - 1] - pre_Kw[lo]),
            "rho_wall_mean": float(np.mean(rho_w_hist[lo:hi])) if rho_w_hist else float("nan"),
            "Keq_wall_mean": float(np.mean(keq_w_hist[lo:hi])) if keq_w_hist else float("nan"),
        }

    return {
        "mode": mode, "h": float(ext_db_h),
        "total_hb": total_hb, "total_meas": total_meas,
        "status": "stationary_alive" if stationary else ("alive_drifting" if alive_all else "collapsed"),
        "slope_Kw_last32": float(slope_kw),
        "rej_hist": [int(x) for x in rej_hist],
        "attempt_hashes": attempt_hashes,
        "max_discrete_endpoint_id_err": float(max(ep_id_err_hist)) if ep_id_err_hist else 0.0,
        "windows": {
            "tail32": _slice_stats(32, 64),   # PRIMARY: epochs 33..64
            "tail16": _slice_stats(48, 64),   # Sensitivity: epochs 49..64
            "tail24": _slice_stats(40, 64),   # Sensitivity: epochs 41..64
            "ep25_40": _slice_stats(24, 40),  # Sensitivity: exact 103B window!
        },
        "epoch_series": {
            "K_wall_post": post_Kw, "K_wall_pre": pre_Kw, "c_wall": cw_hist,
            "rho_wall": rho_w_hist, "Keq_wall": keq_w_hist,
        },
    }


def _run_one_b2_block_104b(clr: exp100b.MultiGroupCLRSolver, block_idx: int, run_indep_diag: bool) -> dict[str, Any]:
    """One fresh independent paired seed block: 72 baseline epochs -> exact state clone into 6 primary
    Philox4x32-10 arms {L0, Lm, Lp, T0, Tm, Tp} (+ 6 independent-RNG diagnostic arms on first 8 blocks).
    """
    L, N5 = 3, 7
    V = L ** 4
    n_vert = N5 - 1
    rvh = RVH_ISO_A4 * (6.5 ** 2)
    K_cut = 0.08
    eta_dt = 2.0
    base_key = (0x104B00000000 | (block_idx << 16) | 0x0001)
    shared_cont_key = (0x104B00000000 | (block_idx << 16) | 0x0002)

    Kh = np.full(N5, clr.K_r7["SU(4)"], dtype=np.float64)
    Kv = np.full(n_vert, clr.K_r7["SU(4)"], dtype=np.float64)
    U4 = np.zeros(N5 * V * 5 * 32, dtype=np.float64)
    VA = np.zeros(n_vert * V * 32, dtype=np.float64)
    VB = np.zeros(n_vert * V * 32, dtype=np.float64)

    base_kw, base_ia = [], []
    for ep in range(72):
        bh = np.array([Kh[s] if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([(rvh * Kv[s]) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0 for s in range(n_vert)], dtype=np.float64)
        P4, P5, _ = _c99_step_su4_cbrng(L, N5, bh, bv, (28 if ep == 0 else 6), 10, (1 if ep == 0 else 0), base_key, ep, (0 if ep == 0 else 2), U4, VA, VB)
        P4s = 0.5 * (P4 + P4[::-1]); P5s = 0.5 * (P5 + P5[::-1])
        alive_h = Kh > K_cut
        alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)])
        dt = eta_dt / 32.0
        Kh_n = np.zeros(N5, dtype=np.float64)
        for s in range(N5):
            if not alive_h[s]: continue
            r_eff = 5.0 + (1.0 if (s > 0 and alive_v[s - 1]) else 0.0) + (1.0 if (s < n_vert and alive_v[s]) else 0.0)
            num, den = 12.0 * P4s[s], 12.0
            if s > 0 and alive_v[s - 1]: num += P5s[s - 1]; den += 1.0
            if s < n_vert and alive_v[s]: num += P5s[s]; den += 1.0
            c_s = num / den; k = float(Kh[s])
            for _ in range(32):
                k = max(0.0, k + dt * (c_s * clr.R_fast("SU(4)", k) - 2.0 * k / r_eff))
            Kh_n[s] = k if k > K_cut else 0.0
        Kv_n = np.zeros(n_vert, dtype=np.float64)
        for s in range(n_vert):
            if not (Kh_n[s] > K_cut and Kh_n[s + 1] > K_cut and Kv[s] > K_cut): continue
            r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
            c_v = float(P5s[s]); k = float(Kv[s])
            for _ in range(32):
                k = max(0.0, k + dt * (c_v * clr.R_fast("SU(4)", k) - 2.0 * k / r_v))
            Kv_n[s] = k if k > K_cut else 0.0
        Kh, Kv = Kh_n, Kv_n
        base_kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        base_ia.append(float(CG_SU4_A4 * np.sum(Kh)))

    base_stat = bool(np.all(Kh > K_cut) and abs(exp100b.ols_slope(base_kw[-16:])) <= 0.004 and abs(exp100b.ols_slope(base_ia[-16:])) <= 0.12)

    def _F_su4(r_eff: float, k: float) -> float:
        return (2.0 * k) / (r_eff * clr.R_fast("SU(4)", k))

    eps_d = 1e-5
    ch0 = np.zeros(N5); fh0 = np.zeros(N5)
    for s in range(N5):
        r_e = 6.0 if (s == 0 or s == N5 - 1) else 7.0
        k = float(Kh[s])
        ch0[s] = _F_su4(r_e, k)
        fh0[s] = (_F_su4(r_e, k + eps_d) - _F_su4(r_e, k - eps_d)) / (2.0 * eps_d)
    cv0 = np.zeros(n_vert); fv0 = np.zeros(n_vert)
    for s in range(n_vert):
        r_v = 6.5 if (s == 0 or s == n_vert - 1) else 7.0
        k = float(Kv[s])
        cv0[s] = _F_su4(r_v, k)
        fv0[s] = (_F_su4(r_v, k + eps_d) - _F_su4(r_v, k - eps_d)) / (2.0 * eps_d)
    lin_params = {"Kh0": Kh.copy(), "ch0": ch0, "fh0": fh0, "Kv0": Kv.copy(), "cv0": cv0, "fv0": fv0}

    h_val = 0.075
    arm_defs = [
        ("L0", "living", 0.0), ("Lm", "living", -h_val), ("Lp", "living", +h_val),
        ("T0", "living_tangent_linear", 0.0), ("Tm", "living_tangent_linear", -h_val), ("Tp", "living_tangent_linear", +h_val),
    ]
    arms = {}
    for nm, mode, hv in arm_defs:
        arms[nm] = _run_su4_b2_cbrng_arm(
            clr, mode, 64, shared_cont_key, 72, hv, Kh, Kv, U4, VA, VB,
            lin_params=(lin_params if mode == "living_tangent_linear" else None),
        )

    # Count paired epoch attempt-hash mismatches between L and T arms (measures genuine branch divergence!)
    mismatch_counts = {
        k: int(sum(1 for a, b in zip(arms[f"L{k}"]["attempt_hashes"], arms[f"T{k}"]["attempt_hashes"]) if a != b))
        for k in ("0", "m", "p")
    }

    indep_arms = None
    if run_indep_diag:
        indep_arms = {}
        for a_idx, (nm, mode, hv) in enumerate(arm_defs):
            indep_key = (0x204B00000000 | (block_idx << 16) | (a_idx + 1))
            indep_arms[nm] = _run_su4_b2_cbrng_arm(
                clr, mode, 64, indep_key, 72, hv, Kh, Kv, U4, VA, VB,
                lin_params=(lin_params if mode == "living_tangent_linear" else None),
            )

    all_sw_ok = len({(a["total_hb"], a["total_meas"]) for a in arms.values()}) == 1
    max_id_err = max(arms[k]["max_discrete_endpoint_id_err"] for k in ("T0", "Tm", "Tp"))
    return {
        "block_idx": block_idx, "base_key": hex(base_key), "shared_cont_key": hex(shared_cont_key),
        "base_stationary_alive": base_stat,
        "all_6_arms_stationary": bool(all(arms[k]["status"] == "stationary_alive" for k in arms)),
        "all_6_arms_sweeps_exact_match": all_sw_ok,
        "base_K_wall_cloned": float(0.5 * (Kh[0] + Kh[-1])),
        "base_f0_wall": float(0.5 * (fh0[0] + fh0[-1])),
        "paired_attempt_hash_mismatches_out_of_64": mismatch_counts,
        "max_discrete_endpoint_id_err": max_id_err,
        "arms": arms,
        "indep_arms": indep_arms,
    }


def _analyze_b2_3hyp_window(blocks: list[dict], win_key: str, arm_field: str = "arms") -> dict[str, Any]:
    """Preregistered 3-hypothesis Holm-Bonferroni analysis (Astra Co-Design Section 8):
      H1: E[D_L - D_T] > 0  (paired Student t_{n-1})
      H2: m_L = M_L(-) - M_L(+) > 0  (ratio-of-means delta method + delete-one-block jackknife)
      H3: m_L - m_T > 0  (exact stacked 8x8 covariance SE_3^2 = (gL^T S_LL gL + gT^T S_TT gT - 2 gL^T S_LT gT)/n + jackknife).
    """
    n = len(blocks)
    df = n - 1

    def vec(ak: str, fld: str) -> np.ndarray:
        return np.array([b[arm_field][ak]["windows"][win_key][fld] for b in blocks], dtype=np.float64)

    KL0, KLm, KLp = vec("L0", "K_wall_post"), vec("Lm", "K_wall_post"), vec("Lp", "K_wall_post")
    cL0, cLm, cLp = vec("L0", "c_wall"), vec("Lm", "c_wall"), vec("Lp", "c_wall")
    KT0, KTm, KTp = vec("T0", "K_wall_post"), vec("Tm", "K_wall_post"), vec("Tp", "K_wall_post")
    cT0, cTm, cTp = vec("T0", "c_wall"), vec("Tm", "c_wall"), vec("Tp", "c_wall")

    # H1: D_L - D_T
    D_L = 2.0 * KL0 - KLm - KLp
    D_T = 2.0 * KT0 - KTm - KTp
    D_ex = D_L - D_T
    DL_m, DL_se = float(np.mean(D_L)), float(np.std(D_L, ddof=1) / math.sqrt(n))
    DT_m, DT_se = float(np.mean(D_T)), float(np.std(D_T, ddof=1) / math.sqrt(n))
    Dex_m, Dex_se = float(np.mean(D_ex)), float(np.std(D_ex, ddof=1) / math.sqrt(n))
    t_H1 = Dex_m / Dex_se if Dex_se > 1e-15 else 0.0
    p_H1 = float(scipy_t.sf(t_H1, df=df))

    # Stacked 8-vector X_i = (dKLm, dcLm, dKLp, dcLp, dKTm, dcTm, dKTp, dcTp)
    X_L = np.vstack([KLm - KL0, cLm - cL0, KLp - KL0, cLp - cL0])
    X_T = np.vstack([KTm - KT0, cTm - cT0, KTp - KT0, cTp - cT0])
    X8 = np.vstack([X_L, X_T])  # (8, n)
    S8 = np.cov(X8, ddof=1)
    S_LL = S8[:4, :4]; S_TT = S8[4:, 4:]; S_LT = S8[:4, 4:]

    def _ratio_stat(X4: np.ndarray) -> tuple[float, float, float, np.ndarray]:
        a, b, c, d = [float(x) for x in np.mean(X4, axis=1)]
        m_m = a / b; m_p = c / d
        g = np.array([1.0 / b, -a / (b * b), -1.0 / d, c / (d * d)], dtype=np.float64)
        return m_m, m_p, m_m - m_p, g

    MLm, MLp, m_L, g_L = _ratio_stat(X_L)
    MTm, MTp, m_T, g_T = _ratio_stat(X_T)
    m_did = m_L - m_T

    # Denominator sign & SNR >= 5 gate
    denom_vecs = [X_L[1], X_L[3], X_T[1], X_T[3]]
    denom_expected_signs = [-1.0, +1.0, -1.0, +1.0]
    denom_snrs = [float(abs(np.mean(v)) / (np.std(v, ddof=1) / math.sqrt(n))) for v in denom_vecs]
    denom_signs_ok = all(float(np.mean(v)) * sgn > 0.0 for v, sgn in zip(denom_vecs, denom_expected_signs))
    denoms_ok = bool(denom_signs_ok and min(denom_snrs) >= 5.0)

    SE_2 = float(math.sqrt(max(0.0, float(g_L @ S_LL @ g_L) / n)))
    SE_T = float(math.sqrt(max(0.0, float(g_T @ S_TT @ g_T) / n)))
    var_3 = float(g_L @ S_LL @ g_L + g_T @ S_TT @ g_T - 2.0 * (g_L @ S_LT @ g_T)) / float(n)
    SE_3 = float(math.sqrt(max(0.0, var_3)))

    t_H2 = (m_L / SE_2) if (denoms_ok and SE_2 > 1e-15) else 0.0
    p_H2 = float(scipy_t.sf(t_H2, df=df)) if denoms_ok else 1.0
    t_H3 = (m_did / SE_3) if (denoms_ok and SE_3 > 1e-15) else 0.0
    p_H3 = float(scipy_t.sf(t_H3, df=df)) if denoms_ok else 1.0

    # Exact Holm-Bonferroni adjustment across {H1, H2, H3}
    p_ord = sorted([(p_H1, "H1"), (p_H2, "H2"), (p_H3, "H3")], key=lambda z: z[0])
    p_holm = {}
    rmax = 0.0
    for rk, (pv, nm) in enumerate(p_ord):
        rmax = max(rmax, min(1.0, (3 - rk) * pv))
        p_holm[nm] = rmax

    # Paired delete-one-block jackknife sensitivity for H2 (m_L) and H3 (m_L - m_T)
    jk_mL, jk_did = [], []
    for i in range(n):
        mask = np.arange(n) != i
        _, _, ml_i, _ = _ratio_stat(X_L[:, mask])
        _, _, mt_i, _ = _ratio_stat(X_T[:, mask])
        jk_mL.append(ml_i); jk_did.append(ml_i - mt_i)
    jk_se_H2 = float(math.sqrt((n - 1.0) / n * float(np.sum((np.array(jk_mL) - float(np.mean(jk_mL))) ** 2))))
    jk_se_H3 = float(math.sqrt((n - 1.0) / n * float(np.sum((np.array(jk_did) - float(np.mean(jk_did))) ** 2))))

    # Window endpoint movement decomposition on the tangent arm (Module 104 Part 2!)
    W_len = {"tail32": 32.0, "tail16": 16.0, "tail24": 24.0, "ep25_40": 16.0}[win_key]
    rho_mean_T = float(np.mean([0.5 * (b[arm_field]["Tm"]["windows"][win_key]["rho_wall_mean"] + b[arm_field]["Tp"]["windows"][win_key]["rho_wall_mean"]) for b in blocks]))
    dEnd_m = float(np.mean(vec("Tm", "K_end_minus_start") - vec("T0", "K_end_minus_start")))
    dEnd_p = float(np.mean(vec("Tp", "K_end_minus_start") - vec("T0", "K_end_minus_start")))
    dcTm_m = float(np.mean(X_T[1])); dcTp_m = float(np.mean(X_T[3]))
    end_contrib_mT = -(rho_mean_T / ((1.0 - rho_mean_T) * W_len)) * (dEnd_m / dcTm_m - dEnd_p / dcTp_m)

    return {
        "window": win_key, "n_blocks": n, "df": df,
        "denominators_valid_snr_ge_5": denoms_ok,
        "denominator_snrs_Lm_Lp_Tm_Tp": denom_snrs,
        "D_L": {"mean": DL_m, "se": DL_se, "t_stat": DL_m / DL_se if DL_se > 1e-15 else 0.0, "n_pos": int(np.sum(D_L > 0.0))},
        "D_T": {"mean": DT_m, "se": DT_se, "t_stat": DT_m / DT_se if DT_se > 1e-15 else 0.0, "n_pos": int(np.sum(D_T > 0.0))},
        "H1_curvature_excess_DL_minus_DT": {
            "mean": Dex_m, "se": Dex_se, "median": float(np.median(D_ex)),
            "t_stat": t_H1, "p_one_sided_t": p_H1, "p_holm": p_holm["H1"],
            "n_blocks_positive": int(np.sum(D_ex > 0.0)),
            "significant_0p05_holm": bool(p_holm["H1"] < 0.05),
        },
        "H2_living_compliance_mL": {
            "M_L_minus": MLm, "M_L_plus": MLp, "m_L": m_L,
            "se_delta": SE_2, "se_jackknife": jk_se_H2,
            "t_stat": t_H2, "p_one_sided_t_approx": p_H2, "p_holm": p_holm["H2"],
            "significant_0p05_holm": bool(denoms_ok and p_holm["H2"] < 0.05),
            "note": "Asymptotic delta-method Student-t_{n-1} small-sample approximation; jackknife SE reported alongside.",
        },
        "H3_did_compliance_mL_minus_mT": {
            "M_T_minus": MTm, "M_T_plus": MTp, "m_T": m_T, "se_mT_delta": SE_T,
            "m_L_minus_m_T": m_did,
            "se_delta_8x8": SE_3, "se_jackknife": jk_se_H3,
            "t_stat": t_H3, "p_one_sided_t_approx": p_H3, "p_holm": p_holm["H3"],
            "significant_0p05_holm": bool(denoms_ok and p_holm["H3"] < 0.05),
            "note": "Exact 8x8 stacked covariance delta-method Student-t_{n-1} approximation; jackknife SE reported alongside.",
        },
        "tangent_endpoint_decomposition": {
            "rho_wall_mean": rho_mean_T, "window_len": W_len,
            "dEnd_K_minus": dEnd_m, "dEnd_K_plus": dEnd_p,
            "measured_m_T": m_T, "endpoint_predicted_m_T": end_contrib_mT,
            "residual_m_T": m_T - end_contrib_mT,
        },
    }


def run_part_b2_16block_curvature_excess(clr: exp100b.MultiGroupCLRSolver) -> dict[str, Any]:
    t0 = time.perf_counter()
    n_blocks = 16
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        blocks = list(ex.map(lambda idx: _run_one_b2_block_104b(clr, idx, idx < 8), range(n_blocks)))

    prim_t32 = _analyze_b2_3hyp_window(blocks, "tail32", "arms")
    sens_t16 = _analyze_b2_3hyp_window(blocks, "tail16", "arms")
    sens_t24 = _analyze_b2_3hyp_window(blocks, "tail24", "arms")
    sens_2540 = _analyze_b2_3hyp_window(blocks, "ep25_40", "arms")
    indep_t32 = _analyze_b2_3hyp_window(blocks[:8], "tail32", "indep_arms")

    # Aggregate rejection histograms across all 96 primary arms
    tot_rej_L = np.sum([b["arms"][k]["rej_hist"] for b in blocks for k in ("L0", "Lm", "Lp")], axis=0)
    tot_rej_T = np.sum([b["arms"][k]["rej_hist"] for b in blocks for k in ("T0", "Tm", "Tp")], axis=0)
    max_ep_id_err = max(b["max_discrete_endpoint_id_err"] for b in blocks)
    all_sw_ok = all(b["all_6_arms_sweeps_exact_match"] for b in blocks)

    # Exact canonical summary recomputation check from stored per-block tail32 means!
    per_block_rows = []
    for b in blocks:
        row = {
            "block_idx": b["block_idx"],
            "base_stationary": b["base_stationary_alive"],
            "all_6_arms_stationary": b["all_6_arms_stationary"],
            "sweeps_match": b["all_6_arms_sweeps_exact_match"],
            "base_K_wall_cloned": b["base_K_wall_cloned"],
            "base_f0_wall": b["base_f0_wall"],
            "paired_attempt_hash_mismatches": b["paired_attempt_hash_mismatches_out_of_64"],
            "max_discrete_endpoint_id_err": b["max_discrete_endpoint_id_err"],
            "tail32_arms": {
                ak: {
                    "K_wall_post": b["arms"][ak]["windows"]["tail32"]["K_wall_post"],
                    "c_wall": b["arms"][ak]["windows"]["tail32"]["c_wall"],
                    "K_end_minus_start": b["arms"][ak]["windows"]["tail32"]["K_end_minus_start"],
                    "status": b["arms"][ak]["status"],
                }
                for ak in ("L0", "Lm", "Lp", "T0", "Tm", "Tp")
            },
        }
        w = row["tail32_arms"]
        row["D_L_tail32"] = 2.0 * w["L0"]["K_wall_post"] - w["Lm"]["K_wall_post"] - w["Lp"]["K_wall_post"]
        row["D_T_tail32"] = 2.0 * w["T0"]["K_wall_post"] - w["Tm"]["K_wall_post"] - w["Tp"]["K_wall_post"]
        row["D_excess_tail32"] = row["D_L_tail32"] - row["D_T_tail32"]
        per_block_rows.append(row)

    # Recompute H1 mean directly from per_block_rows and confirm < 1e-14 match
    recomp_H1_diff = abs(float(np.mean([r["D_excess_tail32"] for r in per_block_rows])) - prim_t32["H1_curvature_excess_DL_minus_DT"]["mean"])

    h1 = prim_t32["H1_curvature_excess_DL_minus_DT"]
    h2 = prim_t32["H2_living_compliance_mL"]
    h3 = prim_t32["H3_did_compliance_mL_minus_mT"]
    elapsed = time.perf_counter() - t0
    print(
        f"[B2] done in {elapsed:.1f}s | n=16 (sw_ok={all_sw_ok}, id_err={max_ep_id_err:.2e}) | "
        f"H1 Dex={h1['mean']:+.5f}±{h1['se']:.5f} (pos={h1['n_blocks_positive']}/16, t={h1['t_stat']:.2f}, p_Holm={h1['p_holm']:.5f}) | "
        f"H2 mL={h2['m_L']:+.4f}±{h2['se_delta']:.4f} (t={h2['t_stat']:.2f}, p_Holm={h2['p_holm']:.5f}) | "
        f"H3 did={h3['m_L_minus_m_T']:+.4f}±{h3['se_delta_8x8']:.4f} (t={h3['t_stat']:.2f}, p_Holm={h3['p_holm']:.5f}) | "
        f"Indep8 Dex={indep_t32['H1_curvature_excess_DL_minus_DT']['mean']:+.5f}±{indep_t32['H1_curvature_excess_DL_minus_DT']['se']:.5f}",
        flush=True,
    )
    return {
        "elapsed_s": elapsed,
        "design": {
            "L": 3, "N5": 7, "xi_geom": 6.5, "h": 0.075,
            "n_blocks_primary": 16, "n_blocks_indep_rng_diag": 8,
            "n_base_epochs": 72, "n_cont_epochs": 64,
            "primary_window": "tail32 (epochs 33..64)",
            "sensitivity_windows": ["tail16 (49..64)", "tail24 (41..64)", "ep25_40 (25..40)"],
            "rng": "Philox4x32-10 per-link counter-based RNG (arm omitted in primary paired; arm included in 8-block independent diagnostic)",
            "ablation_equation": "dK/dt = eta * R(K) * [c - F_lin(K)] (state-dependent mobility retained)",
        },
        "all_6_arms_sweeps_exact_match": all_sw_ok,
        "n_blocks_base_stationary": int(sum(1 for b in blocks if b["base_stationary_alive"])),
        "n_blocks_all_6_arms_stationary": int(sum(1 for b in blocks if b["all_6_arms_stationary"])),
        "max_discrete_endpoint_id_err": max_ep_id_err,
        "canonical_recomp_H1_diff": recomp_H1_diff,
        "rejection_attempt_histograms_1_to_16plus": {
            "living_48_arms": [int(x) for x in tot_rej_L],
            "tangent_48_arms": [int(x) for x in tot_rej_T],
        },
        "primary_16block_tail32": prim_t32,
        "sensitivity_16block_tail16": sens_t16,
        "sensitivity_16block_tail24": sens_t24,
        "sensitivity_16block_ep25_40": sens_2540,
        "independent_rng_8block_tail32_diagnostic": indep_t32,
        "per_block_tail32_custody": per_block_rows,
    }


# ==============================================================================
# FIGURE 123 — 4-PANEL PUBLICATION DIAGNOSTIC (CLEAN HEADROOM)
# ==============================================================================

def make_figure(b1: dict, b2: dict) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.6, 9.6), dpi=160)

    # Panel A: Native L=4 USp(4) Heavy KK Shift vs 1-Loop T_open (N_5=8 vs N_5=7)
    ax = axes[0, 0]
    runs = b1["five_dim_L4_sp4_runs"]
    slabs = [("Sp(4) N₈\n(Cold)", "L4_Sp4_N8_xi6_Liv_Cold"), ("Sp(4) N₇\n(Cold, ξ≤7)", "L4_Sp4_N7_xi6_Liv_Cold")]
    x = np.arange(2); w = 0.24
    t_p = [runs[k]["nonpert_calibration"]["ref_1loop_T_open_actual_profile"] for _, k in slabs]
    d_0 = [runs[k]["nonpert_calibration"]["direct_heavy_shift_P0"] for _, k in slabs]
    e_0 = [runs[k]["nonpert_calibration"]["from_P0"]["se_joint_block_boot"] for _, k in slabs]
    d_f = [runs[k]["nonpert_calibration"]["direct_heavy_shift_flow"] for _, k in slabs]
    e_f = [runs[k]["nonpert_calibration"]["from_P0_flow"]["se_joint_block_boot"] for _, k in slabs]
    ax.bar(x - w, t_p, w, color="#4C78A8", label="1-loop T_open (actual MC profile)")
    ax.bar(x, d_0, w, yerr=e_0, capsize=4, color="#F58518", label="Non-pert L=4 USp(4) (P₀ hex)")
    ax.bar(x + w, d_f, w, yerr=e_f, capsize=4, color="#54A24B", label="Non-pert L=4 USp(4) (Wilson flow)")
    ax.axhline(0.0, color="black", ls="--", lw=1.0, label="Zero-heavy baseline")
    mn_a = min(t_p + [d - e for d, e in zip(d_0, e_0)] + [d - e for d, e in zip(d_f, e_f)])
    ax.set_ylim(mn_a * 1.38, 1.2)
    ax.set_xticks(x); ax.set_xticklabels([lbl for lbl, _ in slabs], fontsize=8.8)
    ax.set_ylabel("Heavy KK shift ΔA = A_eq,lat − A_bare")
    ax.set_title("B1: Native L=4 USp(4) Heavy KK Shift vs. 1-Loop T_open")
    ax.legend(fontsize=7.4, loc="lower right", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel B: Native L=4 Calibrated A_MSbar Across SU(4) N8 (103B) vs Sp(4) N8 & N7 (104B)
    ax = axes[0, 1]
    cmp = b1["native_L4_Sp4_vs_locked_103B_L4_SU4_N8"]
    bars_b = [
        ("SU(4) N₈\n(locked 103B)", cmp["A4_L4_SU4_N8_flow"], "#4C78A8"),
        ("Sp(4) N₈\n(native 104B)", cmp["Ah_L4_Sp4_N8_flow"], "#E45756"),
        ("Sp(4) N₇\n(native 104B)", cmp["Ah_L4_Sp4_N7_flow"], "#54A24B"),
        ("Sp(4) N₈\n(FrzUnif ctrl)", runs["L4_Sp4_N8_xi6_FrzUnif"]["nonpert_calibration"]["A_MSbar_flow"], "#BAB0AC"),
    ]
    xb = np.arange(len(bars_b))
    vals_b = [v for _, v, _ in bars_b]
    ax.bar(xb, vals_b, width=0.52, color=[c for _, _, c in bars_b])
    ax.axhspan(37.1, 37.5, color="gold", alpha=0.35, label="103A diagnostic A_h window (~37.1–37.5)")
    for i, vb in enumerate(vals_b):
        if 33.0 <= vb <= 37.2:
            ax.text(i, vb - 4.5, f"{vb:.2f}", ha="center", va="top", color="white", fontsize=8.4, fontweight="bold")
        else:
            ax.text(i, vb + 1.6, f"{vb:.2f}", ha="center", fontsize=8.3, fontweight="bold")
    ax.set_ylim(0, max(vals_b) * 1.28)
    ax.set_xticks(xb); ax.set_xticklabels([l for l, _, _ in bars_b], fontsize=8.3)
    ax.set_ylabel("Calibrated A_MSbar (L=4 Wilson flow + 1-loop 4D)")
    ax.set_title("B1: Native L=4 Sp(4) N₈ (Wrong-Sign) vs. N₇ (Thin Cutoff-Safe)")
    ax.legend(fontsize=7.5, loc="upper left", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Per-Block Curvature Excess D_L - D_T Across All 16 Philox Blocks (H1)
    ax = axes[1, 0]
    rows = b2["per_block_tail32_custody"]
    p32 = b2["primary_16block_tail32"]
    h1 = p32["H1_curvature_excess_DL_minus_DT"]
    b_ids = np.arange(len(rows))
    dex_vals = [r["D_excess_tail32"] for r in rows]
    cols_c = ["#54A24B" if v > 0 else "#E45756" for v in dex_vals]
    ax.bar(b_ids, dex_vals, color=cols_c, width=0.68)
    ax.axhline(0.0, color="black", lw=0.9)
    ax.axhline(h1["mean"], color="#4C78A8", ls="--", lw=1.5, label=f"Mean = {h1['mean']:+.5f} ± {h1['se']:.5f}")
    ax.set_ylim(min(0.0, min(dex_vals)) - 0.0008, max(dex_vals) * 1.32)
    ax.set_xticks(b_ids); ax.set_xticklabels([str(i) for i in b_ids], fontsize=7.8)
    ax.set_xlabel("Independent Philox4x32-10 paired block index (n = 16)")
    ax.set_ylabel("Curvature excess D_L − D_T (tail 32)")
    ax.set_title(f"B2 (H1): Pure Curvature Excess (t₁₅={h1['t_stat']:.2f}, p_Holm={h1['p_holm']:.1e})")
    ax.legend(fontsize=7.8, loc="upper right", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    # Panel D: Living (m_L), Tangent (m_T), Endpoint Prediction & DiD (m_L - m_T) Across Windows
    ax = axes[1, 1]
    wins = [
        ("Primary\ntail32", b2["primary_16block_tail32"]),
        ("Sens.\ntail24", b2["sensitivity_16block_tail24"]),
        ("Sens.\ntail16", b2["sensitivity_16block_tail16"]),
        ("103B win\nep25–40", b2["sensitivity_16block_ep25_40"]),
    ]
    xd = np.arange(len(wins))
    mL_v = [w["H2_living_compliance_mL"]["m_L"] for _, w in wins]
    mL_e = [w["H2_living_compliance_mL"]["se_delta"] for _, w in wins]
    mT_v = [w["H3_did_compliance_mL_minus_mT"]["m_T"] for _, w in wins]
    mT_e = [w["H3_did_compliance_mL_minus_mT"]["se_mT_delta"] for _, w in wins]
    did_v = [w["H3_did_compliance_mL_minus_mT"]["m_L_minus_m_T"] for _, w in wins]
    did_e = [w["H3_did_compliance_mL_minus_mT"]["se_delta_8x8"] for _, w in wins]
    ax.bar(xd - w, mL_v, w, yerr=mL_e, capsize=3, color="#4C78A8", label="Living m_L = M_L(−) − M_L(+)")
    ax.bar(xd, mT_v, w, yerr=mT_e, capsize=3, color="#BAB0AC", label="Tangent m_T (endpoint lag)")
    ax.bar(xd + w, did_v, w, yerr=did_e, capsize=3, color="#E45756", label="DiD m_L − m_T (H3)")
    ax.axhline(0.0, color="black", lw=0.9)
    lo_d = min([v - e for v, e in zip(mL_v + mT_v + did_v, mL_e + mT_e + did_e)] + [-0.08])
    hi_d = max([v + e for v, e in zip(mL_v + mT_v + did_v, mL_e + mT_e + did_e)] + [0.16])
    ax.set_ylim(lo_d * 1.25, hi_d * 1.38)
    ax.set_xticks(xd); ax.set_xticklabels([l for l, _ in wins], fontsize=8.3)
    ax.set_ylabel("Compliance contrast ΔM")
    h3 = p32["H3_did_compliance_mL_minus_mT"]
    ax.set_title(f"B2 (H2/H3): Compliance DiD = {h3['m_L_minus_m_T']:+.4f}±{h3['se_delta_8x8']:.4f} (p_Holm={h3['p_holm']:.1e})")
    ax.legend(fontsize=7.3, loc="upper left", framealpha=0.92)
    ax.grid(axis="y", alpha=0.25)

    fig.tight_layout()
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


# ==============================================================================
# MAIN DRIVER & 8 PREREGISTERED AUDIT GATES (ASTRA CO-DESIGN B1-B8)
# ==============================================================================

def main() -> None:
    t0 = time.perf_counter()
    git_head, git_dirty = git_info()
    print(f"=== EXP-LP-104B: Native L=4 USp(4) Calibration & 16-Block Philox Curvature-Excess Confirmation (threads={MAX_WORKERS}) ===", flush=True)

    d103a = json.loads(LOCKED_103A.read_text())
    d103b = json.loads(LOCKED_103B.read_text())
    d104a = json.loads(LOCKED_104A.read_text())

    sp4_clr = Sp4CLRSolver()
    su4_clr = exp100b.MultiGroupCLRSolver(exp075)

    b0 = run_part_b0_unit_self_tests(sp4_clr)
    if "--b0-only" in sys.argv:
        print(f"B0_ONLY_SUMMARY: G1={b0['G1_sp4_algebra_and_heatbath_pass']} G2={b0['G2_sp4_gauge_polar_flow_and_equipartition_pass']}")
        assert b0["G1_sp4_algebra_and_heatbath_pass"] and b0["G2_sp4_gauge_polar_flow_and_equipartition_pass"]
        return
    b1 = run_part_b1_native_sp4_L4(sp4_clr, d103a, d103b, d104a)
    b2 = run_part_b2_16block_curvature_excess(su4_clr)
    make_figure(b1, b2)

    runs = b1["five_dim_L4_sp4_runs"]
    p32 = b2["primary_16block_tail32"]
    h1 = p32["H1_curvature_excess_DL_minus_DT"]
    h2 = p32["H2_living_compliance_mL"]
    h3 = p32["H3_did_compliance_mL_minus_mT"]

    gates = {
        "G1_b0_sp4_algebra_subgroups_haar_and_heatbath": bool(b0["G1_sp4_algebra_and_heatbath_pass"]),
        "G2_b0_sp4_gauge_polar_flow_and_equipartition": bool(b0["G2_sp4_gauge_polar_flow_and_equipartition_pass"]),
        "G3_b1_sp4_L4_12pt_ladder_monotone_and_no_extrapolation": bool(
            b1["ladder_strictly_monotone_P0"]
            and b1["ladder_strictly_monotone_flow"]
            and all(
                r["nonpert_calibration"]["from_P0"]["in_monotone_range"]
                and r["nonpert_calibration"]["from_P0_flow"]["in_monotone_range"]
                and r["zeromode"]["branch_failures"] == 0
                for r in runs.values()
            )
        ),
        "G4_b1_both_sp4_thicknesses_alive_cold_hot_and_frozen": bool(
            len(runs) == 8
            and all(
                runs[k]["stationarity_status"] in ("stationary_alive", "alive_drifting")
                and runs[k]["K_wall_final"] > 0.5
                for k in ("L4_Sp4_N8_xi6_Liv_Cold", "L4_Sp4_N8_xi6_Liv_Hot", "L4_Sp4_N7_xi6_Liv_Cold", "L4_Sp4_N7_xi6_Liv_Hot")
            )
        ),
        "G5_b1_block_bootstrap_thickness_diff_and_heavy_shifts_finite": bool(
            all(
                r["nonpert_calibration"]["from_P0"]["n_boot_valid"] >= 900
                and r["nonpert_calibration"]["from_P0_flow"]["n_boot_valid"] >= 900
                for r in runs.values()
            )
            and math.isfinite(b1["paired_thickness_difference_N8_minus_N7"]["diff_flow"])
        ),
        "G6_b2_philox_counter_uniqueness_replay_sweeps_and_indep_diag": bool(
            b0["philox_cbrng_tests"]["counter_unique"]
            and b0["philox_cbrng_tests"]["bit_exact_1_vs_8_threads"]
            and b2["all_6_arms_sweeps_exact_match"]
            and b2["independent_rng_8block_tail32_diagnostic"]["n_blocks"] == 8
        ),
        "G7_b2_16block_3hyp_denominators_holm_and_jackknife_complete": bool(
            p32["n_blocks"] == 16
            and p32["denominators_valid_snr_ge_5"]
            and math.isfinite(h1["p_holm"]) and math.isfinite(h2["p_holm"]) and math.isfinite(h3["p_holm"])
            and math.isfinite(h2["se_jackknife"]) and math.isfinite(h3["se_jackknife"])
        ),
        "G8_b2_discrete_endpoint_identity_and_canonical_recomputation": bool(
            b2["max_discrete_endpoint_id_err"] < 1e-12
            and b2["canonical_recomp_H1_diff"] < 1e-13
            and len(b2["per_block_tail32_custody"]) == 16
        ),
    }
    all_passed = all(gates.values())
    elapsed = time.perf_counter() - t0

    payload = {
        "experiment": "EXP-LP-104B",
        "title": "Native C99 5D USp(4)=Sp(4) Living Lattice Calibration (L=4, N_5=8 vs N_5=7) & 16-Block Philox4x32-10 Living Curvature-Excess Confirmation",
        "lean_module": str(MOD104_LEAN.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(MOD104_LEAN),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(SCRIPT_PATH),
        "git_head": git_head,
        "git_worktree_dirty": git_dirty,
        "elapsed_s": elapsed,
        "locked_input_sha256s": {
            "exp_lp071d_results.json": sha256_file(LOCKED_071D),
            "exp_lp103a_results.json": sha256_file(LOCKED_103A),
            "exp_lp103b_results.json": sha256_file(LOCKED_103B),
            "exp_lp104a_results.json": sha256_file(LOCKED_104A),
        },
        "verdicts": {
            "audit_integrity": "AUDIT_PASS" if all_passed else "AUDIT_FAIL",
            "physics_outcomes": {
                "B1_Sp4_N8_A_MSbar_P0_flow": [
                    runs["L4_Sp4_N8_xi6_Liv_Cold"]["nonpert_calibration"]["A_MSbar_P0"],
                    runs["L4_Sp4_N8_xi6_Liv_Cold"]["nonpert_calibration"]["A_MSbar_flow"],
                ],
                "B1_Sp4_N7_A_MSbar_P0_flow": [
                    runs["L4_Sp4_N7_xi6_Liv_Cold"]["nonpert_calibration"]["A_MSbar_P0"],
                    runs["L4_Sp4_N7_xi6_Liv_Cold"]["nonpert_calibration"]["A_MSbar_flow"],
                ],
                "B1_equal_N8_Sp4_minus_SU4_wrong_sign_confirmed": bool(b1["native_L4_Sp4_vs_locked_103B_L4_SU4_N8"]["equal_N8_gap_Sp4_minus_SU4"] > 0.0),
                "B1_heavy_shifts_beat_zero_heavy_both_thicknesses": bool(
                    runs["L4_Sp4_N8_xi6_Liv_Cold"]["nonpert_calibration"]["beats_zero_heavy_both"]
                    and runs["L4_Sp4_N7_xi6_Liv_Cold"]["nonpert_calibration"]["beats_zero_heavy_both"]
                ),
                "B2_H1_curvature_excess_sig_0p05_holm": h1["significant_0p05_holm"],
                "B2_H2_living_compliance_sig_0p05_holm": h2["significant_0p05_holm"],
                "B2_H3_did_compliance_sig_0p05_holm": h3["significant_0p05_holm"],
            },
        },
        "gates": gates,
        "all_gates_passed": all_passed,
        "parts": {
            "b0_sp4_and_philox_unit_self_tests": b0,
            "b1_native_sp4_L4_calibration_and_thickness": b1,
            "b2_16block_philox_curvature_excess_and_compliance": b2,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    json_sha = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{json_sha}  {OUT_JSON.name}\n")

    print(f"=== EXP-LP-104B DONE in {elapsed:.1f}s | all_gates_passed={all_passed} ({sum(gates.values())}/{len(gates)}) | dirty={git_dirty} ===", flush=True)
    for k, v in gates.items():
        print(f"  {k}: {v}")
    assert all_passed, f"EXP-LP-104B gates failed: {[k for k, v in gates.items() if not v]}"


if __name__ == "__main__":
    main()

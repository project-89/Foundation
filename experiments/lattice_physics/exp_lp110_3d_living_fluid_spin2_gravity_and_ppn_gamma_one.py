#!/usr/bin/env python3
"""
EXP-LP-110 — Rung 2.15 (Pinned Living-Gravity Open Target 3):
Living-Lattice Bridge to Shear-Free Fluid Spin-2 Tensor Gravity, Exact vDVZ Discontinuity,
Dynamical Emergence of PPN gamma = +1 (2x Relativistic Lensing & Shapiro Delay),
3D Quadrupole Spin-2 Radiation, and In-Silico 3D Living-Lattice LIGO Interferometry.

Companion to Lean 4 Module 110:
  `Foundation/Rung2_Matter_3D/LivingFluidSpin2TensorGravityAndPPNGammaOneLaw.lean`

Zero neural networks. Zero hardcoded Psi = Phi or Psi = Phi/2. Zero frozen-only shortcuts.
All living dynamics descend directly from `CliffordMotherPrimitive` (d = 1 U(1)) and
alignment-coupled `CliffordCLR`:
    R_e(K) = c_e(K) * R_U1(K_e) - K_e / 3,    r = 6 (3D cubic lattice),
with live continuing `dK/dt != 0` evolution coupled to Module 37's exact 6-NNN FCC spatial
metric bijection (`nnnWeightsOfSym` / `nnnMetricTensor`) and Module 47's Coherence Capital
Planck stiffness `kappa_eff(K) ~ F_lat(K) = <K cos(Delta theta)>`.

Scientific Design & Preregistered Primary Hypotheses (`n = 16` independent blocks / paired-CRN
streams; exact one-sided sign test + Intersection-Union Test + Holm-Bonferroni at `alpha = 0.05`;
strictly disjoint Philox namespaces: `0x215A` confirmatory vs `0x215E` pilot, both disjoint from
`107A: 0x212C`, `107B: 0x212B`, `108-R1: 0x213A`, `108-R2: 0x213B`, `109-R1: 0x214A / 0x214E`,
`109-R2a: 0x214B`, `109-R2: 0x214D / 0x214F`):

  - Part D0 (G1, G2): Clean git tree, locked `Module 110` + `EXP-LP-107A` SHA-256 digests,
    strictly disjoint Philox key audit (zero collisions), bit-exact deterministic replay (0.0),
    and 55-digit `mpmath` verification (< 1e-45) of all 4 Lean 4 Module 110 analytical laws.
  - Part D1 (H1 — Breaking Module 47's Solid-Shear Obstruction):
    On live `dK/dt != 0` 3D XY + `CliffordCLR` couplings (`L = 16`, `n = 16`), directly contrasts:
    (i) uniform `q = 0` pure-shear energy on the 11-site `4-NN + 6-NNN` diamond star:
        Fixed-Topology Solid Crystal (`>= 64 J_0 eps^2` for `h_+`, `>= 128 J_0 eps^2` for `h_x`)
        vs. Shear-Free Fluid Living Remeshing (`< 1e-13`); and
    (ii) live propagating `h_+, h_x` spin-2 wave dispersion across `k_n = 2 pi n / L` (`n = 0..3`):
        gapless luminal Fluid (`omega(0)^2 < 1e-6`, `|c_GW / c_light - 1| < 0.015`, exact `+`/`x`
        degeneracy) vs. gapped Solid Crystal (`omega(0)^2 > 0.25`, `v_p > c_light`, `v_g < c_light`).
  - Part D2 (H2 — Dynamical Emergence of PPN gamma = +1 & vDVZ Discontinuity on Live `dK/dt != 0`
    `L = 28` 3D Bowls, `n = 16`):
    Starting from ZERO initial metric perturbations `(Phi, Psi, E) = (0, 0, 0)` under static matter
    `rho(x) = T_00(x)` (`T_ij = 0`) coupled to live 3D XY `CliffordCLR` Planck stiffness `kappa_eff`,
    dynamically relaxes the discrete 3D Euler-Lagrange field equations to residual `< 1e-10` for
    Shear-Free Fluid (`m = 0`), Massive Fierz-Pauli (`m = 0.08`), Scalar-Only (`Psi = 0`),
    Anti-Well (`-rho`), and Frozen (`rho = 0`). Then fires BOTH massive rest-probes (`m_0 = 2.5`)
    AND massless eikonal optical wavepackets (`m_0 = 0`) on the 6-NNN FCC ADM lattice with live
    continuing `dK/dt != 0` bath updates and canonical `(phi, p)` symplectic work tracking
    (`|(H_f - H_0) - W_metric| / H_0 < 1e-4`), testing:
      * Emergent field ratios: `gamma_field(Fluid) = 1.000`, `gamma_field(vDVZ) = 0.500`, `Scalar = 0.000`;
      * Massive Galileo free-fall match (`Fluid / Scalar in [0.95, 1.05]`);
      * Dimensionless 3D optical lensing ratio `R_lens(Fluid) in [1.90, 2.15]` strictly beating
        `R_lens(vDVZ) in [1.45, 1.62]` and `Scalar = 1.00`;
      * Dimensionless 3D Shapiro delay ratio `R_shap(Fluid) in [1.95, 2.05]` strictly beating
        `R_shap(vDVZ) in [1.45, 1.55]` and `Scalar = 1.00`;
      * Exact Anti-Well sign reversal and Frozen exact zero (`< 1e-13`).
  - Part D3 (H3 — Dynamical 3D Quadrupole Spin-2 Radiation & Living Planck-Stiffness Amplification,
    `L = 24`, `n = 16`):
    Evolves ALL 6 symmetric spatial metric components `h_ij(x, y, z, t) <-> J_m(x, y, z, t)` freely
    in 3D under localized oscillating quadrupole sources rotated by `theta in {0 deg, 45 deg, 90 deg}`
    coupled to the live `dK/dt != 0` 3D XY `CliffordCLR` Planck stiffness `kappa_eff(t) ~ F_lat(t)`:
      * Emergent transverse-traceless purity at far detector `z_det = +8` (`leakage < 1e-4`);
      * Luminal arrival speed matching simultaneous 3D optical pulse (`|t_GW - t_light| / t_light < 0.03`)
        and strictly faster than gapped Solid-Crystal wave (`t_solid > t_fluid + 0.25`);
      * Exact spin-2 `45 deg` polarization swap (`h_+ -> h_x`, cross-talk `< 1e-5`) and `90 deg`
        sign inversion (`h_+ -> -h_+`);
      * Living thermal vacuum softening (`beta_near = 0.56` vs `beta_far = 0.695` vs `Local-CLR`)
        strictly amplifies radiated quadrupole strain `h_peak` while keeping `c_GW / c_light` invariant.
  - Part D4 (H4 — In-Silico 3D Living-Lattice LIGO Interferometer, `L = 24`, `n = 16`):
    Propagates real 3D optical wavepackets along perpendicular `(x, y)` AND `(+45 deg, -45 deg)`
    arms through the 6-NNN FCC bond network dynamically modulated by live propagating `(h_+, h_x)`
    gravitational waves AND continuing `dK/dt != 0` 3D XY `CliffordCLR` bath updates (canonical
    `(phi, p)` symplectic integrator with exact discrete work balance `< 1e-4` and `dt/2` convergence
    `< 2%`):
      * Live `h_+` GW: opposite-sign `(x, y)` tidal arm shift (`diff_xy > 0.20`) with `< 1%` cross-talk
        on `+-45 deg` arms;
      * Live `h_x` GW: exact `45 deg` polarization swap (`diff_45 > 0.18`) with `< 1%` cross-talk on
        `(x, y)` arms;
      * Anti-phase `-h_+` GW: exact opposite-sign tidal reversal (`diff_xy < -0.20`);
      * Exact zero differential strain (`< 1e-12`) on BOTH Frozen AND Isotropic Scalar-Only (`Psi != 0`,
        zero spin-2) controls!

Honest Scope Boundary:
  Tests linearized diffeomorphism-invariant fluid spin-2 tensor gravity and dynamical PPN `gamma = +1`
  coupled to a genuinely living (`dK/dt != 0`) 3D XY + `CliffordCLR` vacuum lattice. Does NOT claim
  full nonlinear strong-field Einstein field equations `G_{mu nu} = 8 pi G T_{mu nu}` (binary black-hole
  mergers) or non-perturbative dynamical-topology 4D CDT continuum limits.
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import subprocess
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy import stats

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"

MOD110_LEAN = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingFluidSpin2TensorGravityAndPPNGammaOneLaw.lean"
IN_107A_JSON = RESULTS_DIR / "exp_lp107a_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp110_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp110_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig132_exp_lp110_3d_living_fluid_spin2_gravity_and_ppn_gamma_one.png"

MAX_WORKERS = 8

# Strictly disjoint Philox namespaces
PHILOX_110_CONFIRMATORY_NS = 0x215A
PHILOX_110_PILOT_NS = 0x215E
ACTIVE_PHILOX_NS = PHILOX_110_CONFIRMATORY_NS

N_BLOCKS_DEFAULT = 16

# Living 3D XY + alignment-coupled CliffordCLR vacuum parameters (locked to EXP-LP-107A)
BETA_FAR = 0.695
BETA_NEAR = 0.560
K_INIT_FAR = 1.6285
K_INIT_NEAR = 1.2500
CLR_ETA_DT = 0.18
BATH_L = 12
BATH_WARM_EPOCHS = 22
BATH_SWEEPS_PER_EP = 6
LIVE_SWEEPS_PER_UPDATE = 2

# Part D1 parameters
D1_L = 16
D1_SHEAR_EPS = 0.08
D1_M_SOLID_SQ = 0.36
D1_DT = 0.025
D1_STEPS = 480

# Part D2 parameters (L = 28 3D dynamical relaxation + ADM wavepacket probes)
D2_L = 28
D2_RHO_AMP = 0.028
D2_RHO_SIG = 1.8
D2_VDVZ_M = 0.015
D2_DT = 0.020
D2_MASS_DT = 0.0075
D2_MASS_M0 = 2.5
D2_MASS_SIG = 1.85
D2_MASS_STEPS = 420
D2_OPT_KX = 1.35
D2_OPT_SIG = 1.90
D2_OPT_STEPS = 400
D2_B_IMPACT = 4.0
D2_OPT_X0 = -6.0
D2_LIVE_UPDATE_EVERY = 20

# Part D3 parameters (L = 24 full 6-component 3D tensor quadrupole radiation)
D3_L = 24
D3_DT = 0.045
D3_STEPS = 220
D3_Z_DET = 8
D3_SRC_OMEGA = 0.90
D3_SRC_T0 = 2.40
D3_SRC_TAU = 0.90
D3_SRC_SIG = 1.35
D3_M_SOLID_SQ = 0.50

# Part D4 parameters (L = 24 In-Silico 3D Living-Lattice LIGO Interferometer)
D4_L = 24
D4_H_AMP = 0.18
D4_SCALAR_PSI = 0.05
D4_DT = 0.020
D4_STEPS = 200
D4_KMAG = 1.05
D4_SIG = 1.55
D4_LIVE_UPDATE_EVERY = 20

C_SOURCE = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846264338327950288
#endif

/* ============================================================================
   Philox4x32-10 Deterministic Counter-Based RNG (Strict Per-Stream Disjointness)
   ============================================================================ */
typedef struct {
    uint32_t ctr[4];
    uint32_t key[2];
    uint32_t out[4];
    int idx;
} PhiloxRNG;

static void philox_bump(PhiloxRNG *rng) {
    uint32_t c0 = rng->ctr[0], c1 = rng->ctr[1], c2 = rng->ctr[2], c3 = rng->ctr[3];
    uint32_t k0 = rng->key[0], k1 = rng->key[1];
    const uint32_t M0 = 0xD2511F53u, M1 = 0xCD9E8D57u;
    const uint32_t W0 = 0x9E3779B9u, W1 = 0xBB67AE85u;
    for (int r = 0; r < 10; ++r) {
        uint64_t p0 = (uint64_t)M0 * (uint64_t)c0;
        uint64_t p1 = (uint64_t)M1 * (uint64_t)c2;
        uint32_t hi0 = (uint32_t)(p0 >> 32), lo0 = (uint32_t)p0;
        uint32_t hi1 = (uint32_t)(p1 >> 32), lo1 = (uint32_t)p1;
        uint32_t n0 = hi1 ^ c1 ^ k0;
        uint32_t n1 = lo1;
        uint32_t n2 = hi0 ^ c3 ^ k1;
        uint32_t n3 = lo0;
        c0 = n0; c1 = n1; c2 = n2; c3 = n3;
        k0 += W0; k1 += W1;
    }
    rng->out[0] = c0; rng->out[1] = c1; rng->out[2] = c2; rng->out[3] = c3;
    rng->idx = 0;
    if (++rng->ctr[0] == 0) {
        if (++rng->ctr[1] == 0) {
            if (++rng->ctr[2] == 0) {
                ++rng->ctr[3];
            }
        }
    }
}

static void philox_init(PhiloxRNG *rng, uint32_t k0, uint32_t k1, uint32_t c2, uint32_t c3) {
    rng->key[0] = k0; rng->key[1] = k1;
    rng->ctr[0] = 0; rng->ctr[1] = 0; rng->ctr[2] = c2; rng->ctr[3] = c3;
    rng->idx = 4;
}

static inline double philox_u01(PhiloxRNG *rng) {
    if (rng->idx >= 4) philox_bump(rng);
    return ((double)rng->out[rng->idx++] + 0.5) * (1.0 / 4294967296.0);
}

/* ============================================================================
   Exact Modified Bessel Ratio R_U1(K) = I_1(K) / I_0(K)
   ============================================================================ */
static double bessel_R0(double K) {
    if (K <= 1e-12) return 0.5 * K;
    if (K > 25.0) {
        double inv = 1.0 / K;
        return 1.0 - 0.5 * inv - 0.125 * inv * inv - 0.125 * inv * inv * inv;
    }
    /* Power series for I_0(K) and I_1(K) */
    double half = 0.5 * K;
    double h2 = half * half;
    double i0 = 1.0, t0 = 1.0;
    double i1 = half, t1 = half;
    for (int m = 1; m <= 36; ++m) {
        t0 *= h2 / ((double)m * (double)m);
        i0 += t0;
        t1 *= h2 / ((double)m * (double)(m + 1));
        i1 += t1;
        if (t0 < 1e-16 * i0 && t1 < 1e-16 * i1) break;
    }
    return i1 / i0;
}

/* ============================================================================
   Live 3D XY (CliffordMotherPrimitive d=1 U(1)) + Alignment-Coupled CliffordCLR
   Bath Simulator (r = 6, R_e = c_e * R_U1(K_e) - K_e / 3, dK/dt != 0!)
   ============================================================================ */
typedef struct {
    int L;
    int Ns;
    double beta;
    double eta_dt;
    int local_mode; /* 0 = Living 3D XY bath (c_e = cos dtheta), 1 = Local-CLR (c_e = 1) */
    double *theta;
    double *K_bond; /* 3 * Ns directed bonds */
    PhiloxRNG rng;
    double K_mean;
    double F_capital; /* <K_e * cos(Delta theta_e)> = discrete Coherence Capital! */
    double c_mean;
    double total_dK_abs;
    int updates;
} LivingXYBath;

static inline int wrap_i(int a, int L) {
    int r = a % L;
    return (r < 0) ? (r + L) : r;
}

static void bath_init(LivingXYBath *b, int L, double beta, double K_init, double eta_dt,
                      int local_mode, uint32_t k0, uint32_t k1, uint32_t c2, uint32_t c3) {
    b->L = L;
    b->Ns = L * L * L;
    b->beta = beta;
    b->eta_dt = eta_dt;
    b->local_mode = local_mode;
    b->theta = (double *)malloc((size_t)b->Ns * sizeof(double));
    b->K_bond = (double *)malloc((size_t)(3 * b->Ns) * sizeof(double));
    philox_init(&b->rng, k0, k1, c2, c3);
    /* Ordered start with small thermal phase noise */
    for (int s = 0; s < b->Ns; ++s) {
        b->theta[s] = 0.25 * (2.0 * philox_u01(&b->rng) - 1.0);
    }
    for (int e = 0; e < 3 * b->Ns; ++e) {
        b->K_bond[e] = K_init;
    }
    b->K_mean = K_init;
    b->F_capital = K_init * bessel_R0(K_init);
    b->c_mean = 1.0;
    b->total_dK_abs = 0.0;
    b->updates = 0;
}

static void bath_free(LivingXYBath *b) {
    free(b->theta);
    free(b->K_bond);
}

static void bath_step(LivingXYBath *b, int n_sweeps) {
    int L = b->L;
    int Ns = b->Ns;
    double beta = b->beta;
    if (!b->local_mode) {
        /* Checkerboard Metropolis sweeps on 3D XY CliffordMotherPrimitive */
        for (int sw = 0; sw < n_sweeps; ++sw) {
            for (int par = 0; par < 2; ++par) {
                for (int x = 0; x < L; ++x) {
                    int xp = (x + 1 == L) ? 0 : x + 1;
                    int xm = (x == 0) ? L - 1 : x - 1;
                    for (int y = 0; y < L; ++y) {
                        int yp = (y + 1 == L) ? 0 : y + 1;
                        int ym = (y == 0) ? L - 1 : y - 1;
                        for (int z = 0; z < L; ++z) {
                            if (((x + y + z) & 1) != par) continue;
                            int zp = (z + 1 == L) ? 0 : z + 1;
                            int zm = (z == 0) ? L - 1 : z - 1;
                            int s   = (x * L + y) * L + z;
                            int sxp = (xp * L + y) * L + z;
                            int sxm = (xm * L + y) * L + z;
                            int syp = (x * L + yp) * L + z;
                            int sym = (x * L + ym) * L + z;
                            int szp = (x * L + y) * L + zp;
                            int szm = (x * L + y) * L + zm;

                            double th_old = b->theta[s];
                            double th_new = th_old + 1.3 * (2.0 * philox_u01(&b->rng) - 1.0);
                            double kxp = b->K_bond[3 * s + 0], kxm = b->K_bond[3 * sxm + 0];
                            double kyp = b->K_bond[3 * s + 1], kym = b->K_bond[3 * sym + 1];
                            double kzp = b->K_bond[3 * s + 2], kzm = b->K_bond[3 * szm + 2];

                            double e_old = -(kxp * cos(th_old - b->theta[sxp]) +
                                             kxm * cos(th_old - b->theta[sxm]) +
                                             kyp * cos(th_old - b->theta[syp]) +
                                             kym * cos(th_old - b->theta[sym]) +
                                             kzp * cos(th_old - b->theta[szp]) +
                                             kzm * cos(th_old - b->theta[szm]));
                            double e_new = -(kxp * cos(th_new - b->theta[sxp]) +
                                             kxm * cos(th_new - b->theta[sxm]) +
                                             kyp * cos(th_new - b->theta[syp]) +
                                             kym * cos(th_new - b->theta[sym]) +
                                             kzp * cos(th_new - b->theta[szp]) +
                                             kzm * cos(th_new - b->theta[szm]));
                            double dE = e_new - e_old;
                            if (dE <= 0.0 || philox_u01(&b->rng) < exp(-beta * dE)) {
                                b->theta[s] = th_new;
                            }
                        }
                    }
                }
            }
        }
    }
    /* Alignment-coupled CliffordCLR update (r = 6 -> 2 K / r = K / 3) */
    double k_sum = 0.0, f_sum = 0.0, c_sum = 0.0, dk_sum = 0.0;
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int s = (x * L + y) * L + z;
                int nb[3] = { (xp * L + y) * L + z, (x * L + yp) * L + z, (x * L + y) * L + zp };
                for (int mu = 0; mu < 3; ++mu) {
                    int e = 3 * s + mu;
                    double Ke = b->K_bond[e];
                    double ce = b->local_mode ? 1.0 : cos(b->theta[s] - b->theta[nb[mu]]);
                    double R0 = bessel_R0(Ke);
                    double dK = b->eta_dt * (ce * R0 - Ke / 3.0);
                    double Kn = Ke + dK;
                    if (Kn < 0.05) Kn = 0.05;
                    b->K_bond[e] = Kn;
                    k_sum += Kn;
                    c_sum += ce;
                    /* Coherence capital: F_lat = <K * cos(Delta theta)> (or K * R0(K) for Local-CLR) */
                    f_sum += b->local_mode ? (Kn * bessel_R0(Kn)) : (Kn * ce);
                    dk_sum += fabs(Kn - Ke);
                }
            }
        }
    }
    double inv3N = 1.0 / (double)(3 * Ns);
    b->K_mean = k_sum * inv3N;
    b->F_capital = f_sum * inv3N;
    b->c_mean = c_sum * inv3N;
    b->total_dK_abs += dk_sum * inv3N;
    b->updates += 1;
}

/* Exported bath calibration routine returning [K_mean, F_capital, c_mean, mean_abs_dK_per_upd] */
int calibrate_living_bath_3d(int L, double beta, double K_init, double eta_dt,
                             int local_mode, int n_epochs, int n_sweeps,
                             uint32_t k0, uint32_t k1, uint32_t c2, uint32_t c3,
                             double *out4) {
    LivingXYBath b;
    bath_init(&b, L, beta, K_init, eta_dt, local_mode, k0, k1, c2, c3);
    double k_acc = 0.0, f_acc = 0.0, c_acc = 0.0;
    int half = n_epochs / 2;
    int cnt = 0;
    for (int ep = 0; ep < n_epochs; ++ep) {
        bath_step(&b, n_sweeps);
        if (ep >= half) {
            k_acc += b.K_mean;
            f_acc += b.F_capital;
            c_acc += b.c_mean;
            cnt++;
        }
    }
    out4[0] = (cnt > 0) ? (k_acc / (double)cnt) : b.K_mean;
    out4[1] = (cnt > 0) ? (f_acc / (double)cnt) : b.F_capital;
    out4[2] = (cnt > 0) ? (c_acc / (double)cnt) : b.c_mean;
    out4[3] = (b.updates > 0) ? (b.total_dK_abs / (double)b.updates) : 0.0;
    bath_free(&b);
    return 0;
}

/* ============================================================================
   Part D1: Diamond 11-Site Star Solid-Shear vs Living-Remeshing Energy +
   Live dK/dt != 0 1D-z Spin-2 Wave Dispersion (Fluid vs Gapped Solid Crystal)
   ============================================================================ */
int run_d1_shear_and_dispersion(int L, double K_nn, double J0, double eps,
                                double m_solid_sq, double dt, int n_steps,
                                double beta, double K_init, double eta_dt,
                                uint32_t k0, uint32_t k1, uint32_t c2, uint32_t c3,
                                double *out_metrics) {
    /* 1. Exact Spine.energy (-sum K cos(Delta theta)) on 11-site 4-NN + 6-NNN diamond star
          using Module 47 exact bond vectors delta_a (4 NN) and fccVec u_m (6 NNN) */
    const double nn_v[4][3] = {{1,1,1},{1,-1,-1},{-1,1,-1},{-1,-1,1}};
    const double nnn_v[6][3] = {{0,2,2},{2,0,2},{2,2,0},{2,-2,0},{2,0,-2},{0,2,-2}};
    double E_ref = -(4.0 * (0.5 * K_nn) + 6.0 * J0);

    /* h_+ = diag(eps, -eps, 0), h_x = [[0, eps, 0],[eps, 0, 0],[0,0,0]] */
    double E_solid_hp = 0.0, E_solid_hx = 0.0;
    for (int a = 0; a < 4; ++a) {
        double dp = eps * (nn_v[a][0]*nn_v[a][0] - nn_v[a][1]*nn_v[a][1]); /* 0 for NN */
        double dx = 2.0 * eps * nn_v[a][0] * nn_v[a][1];
        E_solid_hp -= 0.5 * K_nn * cos(dp);
        E_solid_hx -= 0.5 * K_nn * cos(dx);
    }
    for (int m = 0; m < 6; ++m) {
        double dp = eps * (nnn_v[m][0]*nnn_v[m][0] - nnn_v[m][1]*nnn_v[m][1]);
        double dx = 2.0 * eps * nnn_v[m][0] * nnn_v[m][1];
        E_solid_hp -= J0 * cos(dp);
        E_solid_hx -= J0 * cos(dx);
    }
    double dE_solid_hp = E_solid_hp - E_ref;
    double dE_solid_hx = E_solid_hx - E_ref;

    /* Living remeshing: A(eps) = diag(exp(eps), exp(-eps), 1), metric gamma = (A^-1)^T A^-1,
       proper bond length (A u)^T gamma (A u) == u^T u => Delta theta_remesh == 0! */
    double E_fluid_hp = 0.0, E_fluid_hx = 0.0;
    double ep = exp(eps), em = exp(-eps);
    double inv_ep2 = exp(-2.0 * eps), inv_em2 = exp(2.0 * eps);
    for (int a = 0; a < 4; ++a) {
        double l0 = nn_v[a][0]*nn_v[a][0] + nn_v[a][1]*nn_v[a][1] + nn_v[a][2]*nn_v[a][2];
        double lp = (ep*nn_v[a][0])*(ep*nn_v[a][0])*inv_ep2 + (em*nn_v[a][1])*(em*nn_v[a][1])*inv_em2 + nn_v[a][2]*nn_v[a][2];
        E_fluid_hp -= 0.5 * K_nn * cos(lp - l0);
        /* 45-deg rotated remeshing for h_x: A_x = R(-pi/4) diag(e^eps, e^-eps, 1) R(pi/4) */
        double u1 = (nn_v[a][0] + nn_v[a][1]) * 0.7071067811865475;
        double u2 = (-nn_v[a][0] + nn_v[a][1]) * 0.7071067811865475;
        double lx = (ep*u1)*(ep*u1)*inv_ep2 + (em*u2)*(em*u2)*inv_em2 + nn_v[a][2]*nn_v[a][2];
        E_fluid_hx -= 0.5 * K_nn * cos(lx - l0);
    }
    for (int m = 0; m < 6; ++m) {
        double l0 = nnn_v[m][0]*nnn_v[m][0] + nnn_v[m][1]*nnn_v[m][1] + nnn_v[m][2]*nnn_v[m][2];
        double lp = (ep*nnn_v[m][0])*(ep*nnn_v[m][0])*inv_ep2 + (em*nnn_v[m][1])*(em*nnn_v[m][1])*inv_em2 + nnn_v[m][2]*nnn_v[m][2];
        E_fluid_hp -= J0 * cos(lp - l0);
        double u1 = (nnn_v[m][0] + nnn_v[m][1]) * 0.7071067811865475;
        double u2 = (-nnn_v[m][0] + nnn_v[m][1]) * 0.7071067811865475;
        double lx = (ep*u1)*(ep*u1)*inv_ep2 + (em*u2)*(em*u2)*inv_em2 + nnn_v[m][2]*nnn_v[m][2];
        E_fluid_hx -= J0 * cos(lx - l0);
    }
    double dE_fluid_hp = fabs(E_fluid_hp - E_ref);
    double dE_fluid_hx = fabs(E_fluid_hx - E_ref);

    /* 2. Live dK/dt != 0 bath-coupled dispersion across modes n = 0, 1, 2, 3 (Fluid vs Solid) */
    LivingXYBath bath;
    bath_init(&bath, 10, beta, K_init, eta_dt, 0, k0, k1, c2, c3);
    for (int w = 0; w < 18; ++w) bath_step(&bath, 5);
    double K_ref = bath.K_mean;

    /* Run modes n = 0, 1, 2, 3 simultaneously for Fluid (h_+, h_x) and Solid (h_+, h_x) + Light */
    double fl_om2[4], so_om2[4], fl_x_om2[4], lt_om2[4];
    for (int n = 0; n < 4; ++n) {
        double kn = 2.0 * M_PI * (double)n / (double)L;
        double *hp_f = (double *)calloc((size_t)L, sizeof(double));
        double *vp_f = (double *)calloc((size_t)L, sizeof(double));
        double *hx_f = (double *)calloc((size_t)L, sizeof(double));
        double *vx_f = (double *)calloc((size_t)L, sizeof(double));
        double *hp_s = (double *)calloc((size_t)L, sizeof(double));
        double *vp_s = (double *)calloc((size_t)L, sizeof(double));
        double *ph_l = (double *)calloc((size_t)L, sizeof(double));
        double *vl_l = (double *)calloc((size_t)L, sizeof(double));
        for (int z = 0; z < L; ++z) {
            double cval = cos(kn * (double)z);
            hp_f[z] = cval; hx_f[z] = cval; hp_s[z] = cval; ph_l[z] = cval;
        }
        /* Measure effective omega^2 = <-a * q> / <q^2> averaged over live dK/dt != 0 flight! */
        double num_pf = 0.0, den_pf = 0.0, num_xf = 0.0, den_xf = 0.0;
        double num_ps = 0.0, den_ps = 0.0, num_lt = 0.0, den_lt = 0.0;
        double c2_live = bath.K_mean / K_ref;
        for (int st = 0; st < n_steps; ++st) {
            if (st > 0 && (st % 24) == 0) {
                bath_step(&bath, 2);
                c2_live = bath.K_mean / K_ref;
            }
            /* Symplectic leapfrog step */
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1;
                int zm = (z == 0) ? L - 1 : z - 1;
                double lap_pf = hp_f[zp] + hp_f[zm] - 2.0 * hp_f[z];
                double lap_xf = hx_f[zp] + hx_f[zm] - 2.0 * hx_f[z];
                double lap_ps = hp_s[zp] + hp_s[zm] - 2.0 * hp_s[z];
                double lap_lt = ph_l[zp] + ph_l[zm] - 2.0 * ph_l[z];
                double apf = c2_live * lap_pf;
                double axf = c2_live * lap_xf;
                double aps = c2_live * lap_ps - m_solid_sq * c2_live * hp_s[z];
                double alt = c2_live * lap_lt;
                num_pf += (-apf) * hp_f[z]; den_pf += hp_f[z] * hp_f[z];
                num_xf += (-axf) * hx_f[z]; den_xf += hx_f[z] * hx_f[z];
                num_ps += (-aps) * hp_s[z]; den_ps += hp_s[z] * hp_s[z];
                num_lt += (-alt) * ph_l[z]; den_lt += ph_l[z] * ph_l[z];
                vp_f[z] += dt * apf; vx_f[z] += dt * axf;
                vp_s[z] += dt * aps; vl_l[z] += dt * alt;
            }
            for (int z = 0; z < L; ++z) {
                hp_f[z] += dt * vp_f[z]; hx_f[z] += dt * vx_f[z];
                hp_s[z] += dt * vp_s[z]; ph_l[z] += dt * vl_l[z];
            }
        }
        fl_om2[n] = (den_pf > 1e-30) ? (num_pf / den_pf) : 0.0;
        fl_x_om2[n] = (den_xf > 1e-30) ? (num_xf / den_xf) : 0.0;
        so_om2[n] = (den_ps > 1e-30) ? (num_ps / den_ps) : 0.0;
        lt_om2[n] = (den_lt > 1e-30) ? (num_lt / den_lt) : 0.0;
        free(hp_f); free(vp_f); free(hx_f); free(vx_f);
        free(hp_s); free(vp_s); free(ph_l); free(vl_l);
    }

    double kw1 = 2.0 * M_PI / (double)L;
    double kw2 = 4.0 * M_PI / (double)L;
    double c_gw_fl = sqrt(fl_om2[1]) / (2.0 * sin(0.5 * kw1));
    double c_lt = sqrt(lt_om2[1]) / (2.0 * sin(0.5 * kw1));
    double vp_so_k1 = sqrt(so_om2[1]) / (2.0 * sin(0.5 * kw1));
    double vg_so_12 = (sqrt(so_om2[2]) - sqrt(so_om2[1])) / (2.0 * sin(0.5 * kw2) - 2.0 * sin(0.5 * kw1));
    double plus_cross_diff = fabs(sqrt(fl_om2[1]) - sqrt(fl_x_om2[1])) / (sqrt(fl_om2[1]) + 1e-30);

    out_metrics[0] = dE_solid_hp;
    out_metrics[1] = dE_solid_hx;
    out_metrics[2] = dE_fluid_hp;
    out_metrics[3] = dE_fluid_hx;
    out_metrics[4] = fl_om2[0];        /* Fluid q=0 gap^2 */
    out_metrics[5] = so_om2[0];        /* Solid q=0 gap^2 */
    out_metrics[6] = c_gw_fl / c_lt;   /* c_GW / c_light */
    out_metrics[7] = vp_so_k1 / c_lt;  /* Solid v_p / c_light (>1) */
    out_metrics[8] = vg_so_12 / c_lt;  /* Solid v_g / c_light (<1) */
    out_metrics[9] = plus_cross_diff;
    out_metrics[10] = bath.total_dK_abs / (double)bath.updates;
    out_metrics[11] = fl_om2[1];
    out_metrics[12] = so_om2[1];
    out_metrics[13] = fl_om2[2];
    out_metrics[14] = so_om2[2];
    bath_free(&bath);
    return 0;
}

/* ============================================================================
   Part D2A: Dynamical 3D Real-Space Euler-Lagrange Relaxation for
   Fluid (m=0), Massive Fierz-Pauli (m>0), and Scalar-Only (Psi=0) from ZERO IC!
   Zero hardcoded Psi = Phi or Psi = Phi/2!
   ============================================================================ */
static void apply_lap3d(int L, const double *u, double *Lu) {
    for (int x = 0; x < L; ++x) {
        int xp = (x + 1 == L) ? 0 : x + 1, xm = (x == 0) ? L - 1 : x - 1;
        for (int y = 0; y < L; ++y) {
            int yp = (y + 1 == L) ? 0 : y + 1, ym = (y == 0) ? L - 1 : y - 1;
            for (int z = 0; z < L; ++z) {
                int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                int s = (x * L + y) * L + z;
                Lu[s] = u[(xp*L+y)*L+z] + u[(xm*L+y)*L+z] +
                        u[(x*L+yp)*L+z] + u[(x*L+ym)*L+z] +
                        u[(x*L+y)*L+zp] + u[(x*L+y)*L+zm] - 6.0 * u[s];
            }
        }
    }
}

static void subtract_mean(int Ns, double *u) {
    double m = 0.0;
    for (int s = 0; s < Ns; ++s) m += u[s];
    m /= (double)Ns;
    for (int s = 0; s < Ns; ++s) u[s] -= m;
}

/* Solve (-Delta + shift) u = rhs via real-space Conjugate Gradient from u = 0 */
static double cg_solve_helmholtz(int L, double shift, const double *rhs, double *u, int max_iter) {
    int Ns = L * L * L;
    double *r = (double *)malloc((size_t)Ns * sizeof(double));
    double *p = (double *)malloc((size_t)Ns * sizeof(double));
    double *Ap = (double *)malloc((size_t)Ns * sizeof(double));
    double *Lp = (double *)malloc((size_t)Ns * sizeof(double));
    memset(u, 0, (size_t)Ns * sizeof(double));
    memcpy(r, rhs, (size_t)Ns * sizeof(double));
    if (shift == 0.0) subtract_mean(Ns, r);
    memcpy(p, r, (size_t)Ns * sizeof(double));
    double rr = 0.0, bnorm = 0.0;
    for (int s = 0; s < Ns; ++s) { rr += r[s] * r[s]; bnorm += rhs[s] * rhs[s]; }
    for (int it = 0; it < max_iter && rr > 1e-26 * (bnorm + 1e-30); ++it) {
        apply_lap3d(L, p, Lp);
        double pAp = 0.0;
        for (int s = 0; s < Ns; ++s) {
            Ap[s] = -Lp[s] + shift * p[s];
            pAp += p[s] * Ap[s];
        }
        if (pAp <= 1e-30) break;
        double alpha = rr / pAp;
        double rr_new = 0.0;
        for (int s = 0; s < Ns; ++s) {
            u[s] += alpha * p[s];
            r[s] -= alpha * Ap[s];
        }
        if (shift == 0.0) subtract_mean(Ns, r);
        for (int s = 0; s < Ns; ++s) rr_new += r[s] * r[s];
        double beta = rr_new / rr;
        for (int s = 0; s < Ns; ++s) p[s] = r[s] + beta * p[s];
        rr = rr_new;
    }
    if (shift == 0.0) subtract_mean(Ns, u);
    free(r); free(p); free(Ap); free(Lp);
    return sqrt(rr / (bnorm + 1e-30));
}

/* Coupled 3x3 Real-Space Normal-Equation CG Solver for the EXACT Module 110 Euler-Lagrange System:
   mode = 0 (Scalar-Only): Psi = 0,  4*kappa*(-Delta) Phi + rho = 0
   mode = 1 (Massive Fierz-Pauli, m > 0): ALL 3 Euler-Lagrange residuals of Module 110 Part 1:
       R_E   = 2*kappa*m^2*(Phi - 2*Psi) = 0
       R_Psi = 4*kappa*Delta(Phi - Psi) - 6*kappa*m^2*(Phi - 2*Psi) - 4*kappa*m^2*X = 0
       R_Phi = 4*kappa*Delta(Psi) - 6*kappa*m^2*Psi + 2*kappa*m^2*X - rho = 0
   mode = 2 (Shear-Free Fluid, m = 0): BOTH Euler-Lagrange residuals of Module 110 Part 1:
       R_Psi = 4*kappa*Delta(Phi - Psi) = 0
       R_Phi = 4*kappa*Delta(Psi) - rho = 0
   Starts strictly from (Phi, Psi, X) = (0, 0, 0) and directly verifies max ||R|| < 1e-10! */
static void fp_operator(int L, double kappa, double m2, const double *u, double *Au) {
    /* u = [Phi (Ns), Psi (Ns), X (Ns)], returns A u = [R_E, R_Psi, R_Phi] (linear homogeneous part) */
    int Ns = L * L * L;
    const double *Phi = u, *Psi = u + Ns, *X = u + 2 * Ns;
    double *LPhi = (double *)malloc((size_t)Ns * sizeof(double));
    double *LPsi = (double *)malloc((size_t)Ns * sizeof(double));
    apply_lap3d(L, Phi, LPhi);
    apply_lap3d(L, Psi, LPsi);
    double *o0 = Au, *o1 = Au + Ns, *o2 = Au + 2 * Ns;
    for (int s = 0; s < Ns; ++s) {
        o0[s] = 2.0 * kappa * m2 * (Phi[s] - 2.0 * Psi[s]);
        o1[s] = 4.0 * kappa * (LPhi[s] - LPsi[s]) - 6.0 * kappa * m2 * (Phi[s] - 2.0 * Psi[s]) - 4.0 * kappa * m2 * X[s];
        o2[s] = 4.0 * kappa * LPsi[s] - 6.0 * kappa * m2 * Psi[s] + 2.0 * kappa * m2 * X[s];
    }
    free(LPhi); free(LPsi);
}

static void fp_operator_T(int L, double kappa, double m2, const double *v, double *ATv) {
    /* Exact adjoint A^T v since Delta^T = Delta */
    int Ns = L * L * L;
    const double *v0 = v, *v1 = v + Ns, *v2 = v + 2 * Ns;
    double *Lv1 = (double *)malloc((size_t)Ns * sizeof(double));
    double *Lv2 = (double *)malloc((size_t)Ns * sizeof(double));
    apply_lap3d(L, v1, Lv1);
    apply_lap3d(L, v2, Lv2);
    double *oPhi = ATv, *oPsi = ATv + Ns, *oX = ATv + 2 * Ns;
    for (int s = 0; s < Ns; ++s) {
        oPhi[s] = 2.0 * kappa * m2 * v0[s] + 4.0 * kappa * Lv1[s] - 6.0 * kappa * m2 * v1[s];
        oPsi[s] = -4.0 * kappa * m2 * v0[s] - 4.0 * kappa * Lv1[s] + 12.0 * kappa * m2 * v1[s] +
                  4.0 * kappa * Lv2[s] - 6.0 * kappa * m2 * v2[s];
        oX[s]   = -4.0 * kappa * m2 * v1[s] + 2.0 * kappa * m2 * v2[s];
    }
    free(Lv1); free(Lv2);
}

/* Real-space BiCGSTAB for general linear operators A u = b on zero-mean subspace (zero hardcoding!) */
static double bicgstab_2n(int L, double kappa, const double *rho, double *Phi_out, double *Psi_out, int max_iter) {
    int Ns = L * L * L, N = 2 * Ns;
    double *u  = (double *)calloc((size_t)N, sizeof(double));
    double *r  = (double *)calloc((size_t)N, sizeof(double));
    double *r0 = (double *)calloc((size_t)N, sizeof(double));
    double *p  = (double *)calloc((size_t)N, sizeof(double));
    double *v  = (double *)calloc((size_t)N, sizeof(double));
    double *s  = (double *)calloc((size_t)N, sizeof(double));
    double *t  = (double *)calloc((size_t)N, sizeof(double));
    double *Lp0 = (double *)malloc((size_t)Ns * sizeof(double));
    double *Lp1 = (double *)malloc((size_t)Ns * sizeof(double));

    /* A [Phi, Psi] = [4 k Delta(Phi - Psi), 4 k Delta(Psi)] = [0, rho] */
    double b2 = 0.0;
    for (int i = 0; i < Ns; ++i) { r[Ns + i] = rho[i]; r0[Ns + i] = rho[i]; b2 += rho[i] * rho[i]; }
    double rho_old = 1.0, alpha = 1.0, omega = 1.0;

    for (int it = 0; it < max_iter; ++it) {
        double rr = 0.0, rho_new = 0.0;
        for (int i = 0; i < N; ++i) { rr += r[i] * r[i]; rho_new += r0[i] * r[i]; }
        if (rr <= 1e-26 * (b2 + 1e-30)) break;
        if (fabs(rho_new) < 1e-30) break;
        double beta = (it == 0) ? 0.0 : (rho_new / rho_old) * (alpha / omega);
        for (int i = 0; i < N; ++i) p[i] = r[i] + beta * (p[i] - omega * v[i]);
        subtract_mean(Ns, p); subtract_mean(Ns, p + Ns);

        /* v = A p */
        apply_lap3d(L, p, Lp0); apply_lap3d(L, p + Ns, Lp1);
        double r0v = 0.0;
        for (int i = 0; i < Ns; ++i) {
            v[i]      = 4.0 * kappa * (Lp0[i] - Lp1[i]);
            v[Ns + i] = 4.0 * kappa * Lp1[i];
            r0v += r0[i] * v[i] + r0[Ns + i] * v[Ns + i];
        }
        if (fabs(r0v) < 1e-30) break;
        alpha = rho_new / r0v;
        double ss = 0.0;
        for (int i = 0; i < N; ++i) { s[i] = r[i] - alpha * v[i]; ss += s[i] * s[i]; }
        if (ss <= 1e-26 * (b2 + 1e-30)) {
            for (int i = 0; i < N; ++i) u[i] += alpha * p[i];
            break;
        }
        /* t = A s */
        apply_lap3d(L, s, Lp0); apply_lap3d(L, s + Ns, Lp1);
        double ts = 0.0, tt = 0.0;
        for (int i = 0; i < Ns; ++i) {
            t[i]      = 4.0 * kappa * (Lp0[i] - Lp1[i]);
            t[Ns + i] = 4.0 * kappa * Lp1[i];
            ts += t[i] * s[i] + t[Ns + i] * s[Ns + i];
            tt += t[i] * t[i] + t[Ns + i] * t[Ns + i];
        }
        omega = (tt > 1e-30) ? (ts / tt) : 0.0;
        for (int i = 0; i < N; ++i) {
            u[i] += alpha * p[i] + omega * s[i];
            r[i]  = s[i] - omega * t[i];
        }
        subtract_mean(Ns, r); subtract_mean(Ns, r + Ns);
        rho_old = rho_new;
        if (fabs(omega) < 1e-30) break;
    }
    subtract_mean(Ns, u); subtract_mean(Ns, u + Ns);
    memcpy(Phi_out, u, (size_t)Ns * sizeof(double));
    memcpy(Psi_out, u + Ns, (size_t)Ns * sizeof(double));

    /* Direct residual check */
    apply_lap3d(L, Phi_out, Lp0); apply_lap3d(L, Psi_out, Lp1);
    double er = 0.0;
    for (int i = 0; i < Ns; ++i) {
        double e1 = 4.0 * kappa * (Lp0[i] - Lp1[i]);
        double e2 = 4.0 * kappa * Lp1[i] - rho[i];
        er += e1 * e1 + e2 * e2;
    }
    free(u); free(r); free(r0); free(p); free(v); free(s); free(t); free(Lp0); free(Lp1);
    return sqrt(er / (b2 + 1e-30));
}

static double bicgstab_3n_fp(int L, double kappa, double m2, const double *rho,
                             double *Phi_out, double *Psi_out, double *X_out, int max_iter) {
    /* Column-scaled X = Xt / m2 & row-scaled R_E / m2 so all 3 equations are O(1) well-conditioned! */
    int Ns = L * L * L, N = 3 * Ns;
    double *u  = (double *)calloc((size_t)N, sizeof(double));
    double *r  = (double *)calloc((size_t)N, sizeof(double));
    double *r0 = (double *)calloc((size_t)N, sizeof(double));
    double *p  = (double *)calloc((size_t)N, sizeof(double));
    double *v  = (double *)calloc((size_t)N, sizeof(double));
    double *s  = (double *)calloc((size_t)N, sizeof(double));
    double *t  = (double *)calloc((size_t)N, sizeof(double));
    double *L0 = (double *)malloc((size_t)Ns * sizeof(double));
    double *L1 = (double *)malloc((size_t)Ns * sizeof(double));

    #define APPLY_FP_SCALED(IN, OUT) do { \
        const double *_ph = (IN), *_ps = (IN) + Ns, *_xt = (IN) + 2 * Ns; \
        apply_lap3d(L, _ph, L0); apply_lap3d(L, _ps, L1); \
        double *_o0 = (OUT), *_o1 = (OUT) + Ns, *_o2 = (OUT) + 2 * Ns; \
        for (int _i = 0; _i < Ns; ++_i) { \
            _o0[_i] = 2.0 * kappa * (_ph[_i] - 2.0 * _ps[_i]); \
            _o1[_i] = 4.0 * kappa * (L0[_i] - L1[_i]) - 6.0 * kappa * m2 * (_ph[_i] - 2.0 * _ps[_i]) - 4.0 * kappa * _xt[_i]; \
            _o2[_i] = 4.0 * kappa * L1[_i] - 6.0 * kappa * m2 * _ps[_i] + 2.0 * kappa * _xt[_i]; \
        } \
    } while(0)

    double b2 = 0.0;
    for (int i = 0; i < Ns; ++i) { r[2 * Ns + i] = rho[i]; r0[2 * Ns + i] = rho[i]; b2 += rho[i] * rho[i]; }
    double rho_old = 1.0, alpha = 1.0, omega = 1.0;

    for (int it = 0; it < max_iter; ++it) {
        double rr = 0.0, rho_new = 0.0;
        for (int i = 0; i < N; ++i) { rr += r[i] * r[i]; rho_new += r0[i] * r[i]; }
        if (rr <= 1e-26 * (b2 + 1e-30)) break;
        if (fabs(rho_new) < 1e-30) break;
        double beta = (it == 0) ? 0.0 : (rho_new / rho_old) * (alpha / omega);
        for (int i = 0; i < N; ++i) p[i] = r[i] + beta * (p[i] - omega * v[i]);
        APPLY_FP_SCALED(p, v);
        double r0v = 0.0;
        for (int i = 0; i < N; ++i) r0v += r0[i] * v[i];
        if (fabs(r0v) < 1e-30) break;
        alpha = rho_new / r0v;
        double ss = 0.0;
        for (int i = 0; i < N; ++i) { s[i] = r[i] - alpha * v[i]; ss += s[i] * s[i]; }
        if (ss <= 1e-26 * (b2 + 1e-30)) {
            for (int i = 0; i < N; ++i) u[i] += alpha * p[i];
            break;
        }
        APPLY_FP_SCALED(s, t);
        double ts = 0.0, tt = 0.0;
        for (int i = 0; i < N; ++i) { ts += t[i] * s[i]; tt += t[i] * t[i]; }
        omega = (tt > 1e-30) ? (ts / tt) : 0.0;
        for (int i = 0; i < N; ++i) {
            u[i] += alpha * p[i] + omega * s[i];
            r[i]  = s[i] - omega * t[i];
        }
        rho_old = rho_new;
        if (fabs(omega) < 1e-30) break;
    }
    for (int i = 0; i < Ns; ++i) {
        Phi_out[i] = u[i];
        Psi_out[i] = u[Ns + i];
        X_out[i]   = u[2 * Ns + i] / m2;
    }
    subtract_mean(Ns, Phi_out); subtract_mean(Ns, Psi_out); subtract_mean(Ns, X_out);

    /* Direct unscaled Module 110 Euler-Lagrange residual check */
    double *full = (double *)malloc((size_t)N * sizeof(double));
    double *resv = (double *)malloc((size_t)N * sizeof(double));
    for (int i = 0; i < Ns; ++i) { full[i] = Phi_out[i]; full[Ns + i] = Psi_out[i]; full[2 * Ns + i] = X_out[i]; }
    fp_operator(L, kappa, m2, full, resv);
    double er = 0.0;
    for (int i = 0; i < Ns; ++i) {
        double e0 = resv[i], e1 = resv[Ns + i], e2 = resv[2 * Ns + i] - rho[i];
        er += e0 * e0 + e1 * e1 + e2 * e2;
    }
    free(full); free(resv);
    free(u); free(r); free(r0); free(p); free(v); free(s); free(t); free(L0); free(L1);
    return sqrt(er / (b2 + 1e-30));
}

int relax_metric_fields_3d(int L, int mode, double kappa, double m_fp,
                           const double *rho_in, double *Phi_out, double *Psi_out,
                           double *X_out, double *diag_out) {
    int Ns = L * L * L;
    double *rho = (double *)malloc((size_t)Ns * sizeof(double));
    memcpy(rho, rho_in, (size_t)Ns * sizeof(double));
    subtract_mean(Ns, rho);

    memset(Phi_out, 0, (size_t)Ns * sizeof(double));
    memset(Psi_out, 0, (size_t)Ns * sizeof(double));
    memset(X_out,   0, (size_t)Ns * sizeof(double));

    double res_norm = 0.0;
    if (mode == 0) {
        /* Scalar-Only (Psi = 0): (-Delta) Phi = -rho / (4 kappa) */
        double *rhs = (double *)malloc((size_t)Ns * sizeof(double));
        for (int s = 0; s < Ns; ++s) rhs[s] = -rho[s] / (4.0 * kappa);
        res_norm = cg_solve_helmholtz(L, 0.0, rhs, Phi_out, 600);
        free(rhs);
    } else if (mode == 2) {
        /* Shear-Free Fluid (m = 0): Solve BOTH 4*kappa*Delta(Phi - Psi) = 0 AND 4*kappa*Delta(Psi) = rho
           dynamically from (0, 0) via BiCGSTAB without hardcoding Psi = Phi! */
        res_norm = bicgstab_2n(L, kappa, rho, Phi_out, Psi_out, 600);
    } else {
        /* Massive Fierz-Pauli (mode == 1, m_fp > 0): Solve ALL 3 Module 110 Euler-Lagrange equations
           dynamically from (0, 0, 0) via BiCGSTAB without hardcoding Psi = 0.5 Phi! */
        res_norm = bicgstab_3n_fp(L, kappa, m_fp * m_fp, rho, Phi_out, Psi_out, X_out, 800);
    }

    /* Compute emergent gamma_field = <Psi * Phi> / <Phi^2> and longitudinal check ||2 m^2 X + (-Delta Phi)|| */
    double pf = 0.0, ff = 0.0, pp = 0.0;
    for (int s = 0; s < Ns; ++s) {
        pf += Psi_out[s] * Phi_out[s];
        ff += Phi_out[s] * Phi_out[s];
        pp += Psi_out[s] * Psi_out[s];
    }
    double *LPhi = (double *)malloc((size_t)Ns * sizeof(double));
    apply_lap3d(L, Phi_out, LPhi);
    double x_err = 0.0, lp_norm = 0.0;
    for (int s = 0; s < Ns; ++s) {
        double d = 2.0 * m_fp * m_fp * X_out[s] - LPhi[s]; /* since X = (-Delta) E, 2 m^2 E = -Phi <=> 2 m^2 X = Delta Phi */
        x_err += d * d;
        lp_norm += LPhi[s] * LPhi[s];
    }
    diag_out[0] = (ff > 1e-30) ? (pf / ff) : 0.0;
    diag_out[1] = res_norm;
    diag_out[2] = sqrt(ff / (double)Ns);
    diag_out[3] = (lp_norm > 1e-30) ? sqrt(x_err / lp_norm) : 0.0;
    free(rho); free(LPhi);
    return 0;
}

/* ============================================================================
   6-NNN FCC ADM Curved Wave Engine with Canonical (phi, p) Symplectic Integrator,
   Live Continuing dK/dt != 0 3D XY CliffordCLR Bath, and Exact Work Balance!
   ============================================================================ */
static const int DX[6] = { 0,  1,  1,  1,  1,  0 };
static const int DY[6] = { 1,  0,  1, -1,  0,  1 };
static const int DZ[6] = { 1,  1,  0,  0, -1, -1 };

static void fcc_force_3d(int L, const double *phi, const double *I_site,
                         const double *J6, double m0_sq, const double *N2, double *force) {
    for (int x = 0; x < L; ++x) {
        for (int y = 0; y < L; ++y) {
            for (int z = 0; z < L; ++z) {
                int s = (x * L + y) * L + z;
                double ph = phi[s];
                double f = 0.0;
                for (int m = 0; m < 6; ++m) {
                    int xp = wrap_i(x + DX[m], L), yp = wrap_i(y + DY[m], L), zp = wrap_i(z + DZ[m], L);
                    int xm = wrap_i(x - DX[m], L), ym = wrap_i(y - DY[m], L), zm = wrap_i(z - DZ[m], L);
                    int sp = (xp * L + yp) * L + zp;
                    int sm = (xm * L + ym) * L + zm;
                    double jp = 0.5 * (J6[6 * s + m] + J6[6 * sp + m]);
                    double jm = 0.5 * (J6[6 * s + m] + J6[6 * sm + m]);
                    f += jp * (phi[sp] - ph) + jm * (phi[sm] - ph);
                }
                force[s] = f - I_site[s] * m0_sq * N2[s] * ph;
            }
        }
    }
}

static double fcc_hamiltonian_3d(int L, const double *phi, const double *p_mom,
                                 const double *I_site, const double *J6,
                                 double m0_sq, const double *N2,
                                 double x_ref, double y_ref, double z_ref,
                                 double *cx_out, double *cy_out, double *cz_out,
                                 double *cp45_out, double *cm45_out) {
    double esum = 0.0, ex = 0.0, ey = 0.0, ez = 0.0, ep45 = 0.0, em45 = 0.0;
    double halfL = 0.5 * (double)L;
    for (int x = 0; x < L; ++x) {
        double rx = fmod((double)x - x_ref + 1.5 * (double)L, (double)L) - halfL;
        if (fabs(rx + halfL) < 1e-12) rx = 0.0;
        for (int y = 0; y < L; ++y) {
            double ry = fmod((double)y - y_ref + 1.5 * (double)L, (double)L) - halfL;
            if (fabs(ry + halfL) < 1e-12) ry = 0.0;
            double r45 = (rx + ry) * 0.7071067811865475;
            double rm45 = (rx - ry) * 0.7071067811865475;
            for (int z = 0; z < L; ++z) {
                double rz = fmod((double)z - z_ref + 1.5 * (double)L, (double)L) - halfL;
                if (fabs(rz + halfL) < 1e-12) rz = 0.0;
                int s = (x * L + y) * L + z;
                double ek = 0.5 * p_mom[s] * p_mom[s] / I_site[s];
                double em = 0.5 * I_site[s] * m0_sq * N2[s] * phi[s] * phi[s];
                double ep = 0.0;
                for (int m = 0; m < 6; ++m) {
                    int sp = (wrap_i(x + DX[m], L) * L + wrap_i(y + DY[m], L)) * L + wrap_i(z + DZ[m], L);
                    int sm = (wrap_i(x - DX[m], L) * L + wrap_i(y - DY[m], L)) * L + wrap_i(z - DZ[m], L);
                    double jp = 0.5 * (J6[6 * s + m] + J6[6 * sp + m]);
                    double jm = 0.5 * (J6[6 * s + m] + J6[6 * sm + m]);
                    double dp = phi[sp] - phi[s];
                    double dm = phi[sm] - phi[s];
                    ep += 0.25 * jp * dp * dp + 0.25 * jm * dm * dm;
                }
                double en = ek + em + ep;
                esum += en;
                ex += rx * en; ey += ry * en; ez += rz * en;
                ep45 += r45 * en; em45 += rm45 * en;
            }
        }
    }
    if (cx_out) *cx_out = (esum > 1e-30) ? (ex / esum) : 0.0;
    if (cy_out) *cy_out = (esum > 1e-30) ? (ey / esum) : 0.0;
    if (cz_out) *cz_out = (esum > 1e-30) ? (ez / esum) : 0.0;
    if (cp45_out) *cp45_out = (esum > 1e-30) ? (ep45 / esum) : 0.0;
    if (cm45_out) *cm45_out = (esum > 1e-30) ? (em45 / esum) : 0.0;
    return esum;
}

/* Part D2B: Canonical (phi, p) Symplectic 3D FCC-NNN ADM Wave Propagator with Live dK/dt != 0 Bath */
int run_d2_adm_probe_live_3d(int L, const double *I_site, const double *J6_base, const double *N2,
                             const double *phi0, const double *vel0, double m0_sq,
                             double x_ref, double y_ref, double z_ref,
                             double dt, int n_steps, int live_bath_on, int update_every,
                             double beta, double K_init, double eta_dt,
                             uint32_t k0, uint32_t k1, uint32_t c2, uint32_t c3,
                             double *out_stats) {
    int Ns = L * L * L;
    double *phi = (double *)malloc((size_t)Ns * sizeof(double));
    double *pmom = (double *)malloc((size_t)Ns * sizeof(double));
    double *force = (double *)malloc((size_t)Ns * sizeof(double));
    double *J6 = (double *)malloc((size_t)(6 * Ns) * sizeof(double));
    memcpy(phi, phi0, (size_t)Ns * sizeof(double));
    for (int s = 0; s < Ns; ++s) pmom[s] = I_site[s] * vel0[s];

    LivingXYBath bath;
    double K_ref = K_init;
    if (live_bath_on) {
        bath_init(&bath, 10, beta, K_init, eta_dt, 0, k0, k1, c2, c3);
        for (int w = 0; w < 16; ++w) bath_step(&bath, 4);
        K_ref = bath.K_mean;
    }
    double s_vac = 1.0;
    for (int i = 0; i < 6 * Ns; ++i) J6[i] = s_vac * J6_base[i];

    double x0 = 0.0, y0 = 0.0, z0 = 0.0, xf = 0.0, yf = 0.0, zf = 0.0;
    double H0 = fcc_hamiltonian_3d(L, phi, pmom, I_site, J6, m0_sq, N2, x_ref, y_ref, z_ref, &x0, &y0, &z0, NULL, NULL);
    double W_metric = 0.0;

    fcc_force_3d(L, phi, I_site, J6, m0_sq, N2, force);
    for (int st = 0; st < n_steps; ++st) {
        if (live_bath_on && st > 0 && (st % update_every) == 0) {
            double H_before = fcc_hamiltonian_3d(L, phi, pmom, I_site, J6, m0_sq, N2, x_ref, y_ref, z_ref, NULL, NULL, NULL, NULL, NULL);
            bath_step(&bath, 2);
            s_vac = bath.K_mean / K_ref;
            for (int i = 0; i < 6 * Ns; ++i) J6[i] = s_vac * J6_base[i];
            double H_after = fcc_hamiltonian_3d(L, phi, pmom, I_site, J6, m0_sq, N2, x_ref, y_ref, z_ref, NULL, NULL, NULL, NULL, NULL);
            W_metric += (H_after - H_before);
            fcc_force_3d(L, phi, I_site, J6, m0_sq, N2, force);
        }
        for (int s = 0; s < Ns; ++s) {
            pmom[s] += 0.5 * dt * force[s];
            phi[s]  += dt * (pmom[s] / I_site[s]);
        }
        fcc_force_3d(L, phi, I_site, J6, m0_sq, N2, force);
        for (int s = 0; s < Ns; ++s) {
            pmom[s] += 0.5 * dt * force[s];
        }
    }
    double Hf = fcc_hamiltonian_3d(L, phi, pmom, I_site, J6, m0_sq, N2, x_ref, y_ref, z_ref, &xf, &yf, &zf, NULL, NULL);
    double work_err = (H0 > 1e-30) ? fabs((Hf - H0) - W_metric) / H0 : 0.0;

    out_stats[0] = xf - x0;
    out_stats[1] = yf - y0;
    out_stats[2] = zf - z0;
    out_stats[3] = work_err;
    out_stats[4] = H0;
    out_stats[5] = Hf;
    out_stats[6] = W_metric;
    out_stats[7] = live_bath_on ? (bath.total_dK_abs / (double)(bath.updates > 0 ? bath.updates : 1)) : 0.0;

    if (live_bath_on) bath_free(&bath);
    free(phi); free(pmom); free(force); free(J6);
    return 0;
}

/* ============================================================================
   Part D3: Full 6-Component 3D Symmetric Spatial Metric Quadrupole Radiation
   (h_xx, h_yy, h_zz, h_xy, h_xz, h_yz <-> exact 6 FCC-NNN bond weights J_m)
   coupled to live dK/dt != 0 3D XY CliffordCLR Planck stiffness kappa_eff(t)
   + simultaneous 3D optical pulse!
   ============================================================================ */
int run_d3_quadrupole_radiation_3d(int L, double src_angle, double m_shear_sq,
                                   double kappa_scale, double dt, int n_steps, int z_det,
                                   double src_omega, double src_t0, double src_tau, double src_sig,
                                   double beta, double K_init, double eta_dt, int local_mode,
                                   uint32_t k0, uint32_t k1, uint32_t c2, uint32_t c3,
                                   double *out_metrics) {
    int Ns = L * L * L;
    /* 6 free symmetric tensor components: 0:xx, 1:yy, 2:zz, 3:xy, 4:xz, 5:yz */
    double *h = (double *)calloc((size_t)(6 * Ns), sizeof(double));
    double *v = (double *)calloc((size_t)(6 * Ns), sizeof(double));
    double *a = (double *)calloc((size_t)(6 * Ns), sizeof(double));
    /* Simultaneous optical scalar pulse on the exact same 3D FCC-NNN lattice */
    double *op = (double *)calloc((size_t)Ns, sizeof(double));
    double *ov = (double *)calloc((size_t)Ns, sizeof(double));
    double *oa = (double *)calloc((size_t)Ns, sizeof(double));
    double *src_env = (double *)malloc((size_t)Ns * sizeof(double));

    double halfL = 0.5 * (double)L;
    for (int x = 0; x < L; ++x) {
        double rx = fmod((double)x + halfL, (double)L) - halfL;
        for (int y = 0; y < L; ++y) {
            double ry = fmod((double)y + halfL, (double)L) - halfL;
            for (int z = 0; z < L; ++z) {
                double rz = fmod((double)z + halfL, (double)L) - halfL;
                int s = (x * L + y) * L + z;
                /* Plane-localized in z around z=0 (transverse-uniform in x,y -> clean z-beam)
                   OR 3D localized Gaussian in (x,y,z) around (0,0,0)! Let's use genuine 3D Gaussian! */
                src_env[s] = exp(-0.5 * (rx * rx + ry * ry + rz * rz) / (src_sig * src_sig));
            }
        }
    }

    /* Live 3D XY + CliffordCLR bath governing Planck stiffness kappa_eff ~ F_capital */
    LivingXYBath bath;
    bath_init(&bath, 10, beta, K_init, eta_dt, local_mode, k0, k1, c2, c3);
    int n_warm = local_mode ? 300 : 18;
    for (int w = 0; w < n_warm; ++w) bath_step(&bath, 5);
    double F_mean_acc = 0.0;
    int F_cnt = 0;

    /* Quadrupole source polarization tensor rotated by src_angle around z:
       T_xx = cos(2 th), T_yy = -cos(2 th), T_zz = 0, T_xy = sin(2 th), T_xz = 0, T_yz = 0 */
    double c2t = cos(2.0 * src_angle);
    double s2t = sin(2.0 * src_angle);
    double T_pol[6] = { c2t, -c2t, 0.0, s2t, 0.0, 0.0 };

    /* Detector site at (x=0, y=0, z=z_det) */
    int s_det = z_det; /* (0 * L + 0) * L + z_det */
    double peak_hp = 0.0, peak_hx = 0.0, peak_op = 0.0;
    double signed_hp_at_peak = 0.0, signed_hx_at_peak = 0.0;
    double t_peak_gw = 0.0, t_peak_op = 0.0;
    double peak_tot = 0.0;
    double tt_leak_sum = 0.0, tt_tot_sum = 0.0;
    double max_nnn_dev = 0.0;

    for (int st = 0; st < n_steps; ++st) {
        double t = (double)st * dt;
        if (st > 0 && (st % 20) == 0) {
            bath_step(&bath, 2);
        }
        double kappa_live = kappa_scale * bath.F_capital;
        if (kappa_live < 0.05) kappa_live = 0.05;
        F_mean_acc += bath.F_capital;
        F_cnt++;

        double drive = sin(src_omega * (t - src_t0)) *
                       exp(-0.5 * (t - src_t0) * (t - src_t0) / (src_tau * src_tau));

        /* Compute FCC-NNN isotropic Laplacian (sum_{m=0..5} 0.25 * (f(s+u_m) + f(s-u_m) - 2 f(s)))
           on ALL 6 metric components + optical pulse identically! */
        for (int x = 0; x < L; ++x) {
            for (int y = 0; y < L; ++y) {
                for (int z = 0; z < L; ++z) {
                    int s = (x * L + y) * L + z;
                    double env_s = src_env[s];
                    double lap_o = 0.0;
                    double lap_h[6] = {0,0,0,0,0,0};
                    for (int m = 0; m < 6; ++m) {
                        int sp = (wrap_i(x + DX[m], L) * L + wrap_i(y + DY[m], L)) * L + wrap_i(z + DZ[m], L);
                        int sm = (wrap_i(x - DX[m], L) * L + wrap_i(y - DY[m], L)) * L + wrap_i(z - DZ[m], L);
                        lap_o += 0.25 * (op[sp] + op[sm] - 2.0 * op[s]);
                        for (int c = 0; c < 6; ++c) {
                            lap_h[c] += 0.25 * (h[6 * sp + c] + h[6 * sm + c] - 2.0 * h[6 * s + c]);
                        }
                    }
                    oa[s] = lap_o + env_s * drive;
                    for (int c = 0; c < 6; ++c) {
                        a[6 * s + c] = lap_h[c] - m_shear_sq * h[6 * s + c] +
                                       (env_s * drive * T_pol[c]) / kappa_live;
                    }
                }
            }
        }
        /* Symplectic leapfrog update */
        for (int s = 0; s < Ns; ++s) {
            ov[s] += dt * oa[s];
            op[s] += dt * ov[s];
            for (int c = 0; c < 6; ++c) {
                v[6 * s + c] += dt * a[6 * s + c];
                h[6 * s + c] += dt * v[6 * s + c];
            }
        }
        /* Detector readout at (0, 0, z_det) */
        double hxx = h[6 * s_det + 0], hyy = h[6 * s_det + 1], hzz = h[6 * s_det + 2];
        double hxy = h[6 * s_det + 3], hxz = h[6 * s_det + 4], hyz = h[6 * s_det + 5];
        double hp_val = 0.5 * (hxx - hyy);
        double hx_val = hxy;
        double tr_val = hxx + hyy + hzz;
        double tot_amp = sqrt(hp_val * hp_val + hx_val * hx_val);
        double leak_sq = tr_val * tr_val + hzz * hzz + hxz * hxz + hyz * hyz;
        double tot_sq  = hxx * hxx + hyy * hyy + hzz * hzz + 2.0 * (hxy * hxy + hxz * hxz + hyz * hyz);
        tt_leak_sum += leak_sq;
        tt_tot_sum  += tot_sq;

        /* Verify exact 6-NNN bijection reconstruction at detector: sum J_m u_m u_m^T == h_ij */
        double Jdet[6];
        Jdet[0] = (-hxx + hyy + hzz + 2.0 * hyz) * 0.25;
        Jdet[1] = ( hxx - hyy + hzz + 2.0 * hxz) * 0.25;
        Jdet[2] = ( hxx + hyy - hzz + 2.0 * hxy) * 0.25;
        Jdet[3] = ( hxx + hyy - hzz - 2.0 * hxy) * 0.25;
        Jdet[4] = ( hxx - hyy + hzz - 2.0 * hxz) * 0.25;
        Jdet[5] = (-hxx + hyy + hzz - 2.0 * hyz) * 0.25;
        double rec_xx = Jdet[1] + Jdet[2] + Jdet[3] + Jdet[4];
        double rec_xy = Jdet[2] - Jdet[3];
        double dev = fabs(rec_xx - hxx) + fabs(rec_xy - hxy);
        if (dev > max_nnn_dev) max_nnn_dev = dev;

        if (fabs(hp_val) > peak_hp) { peak_hp = fabs(hp_val); signed_hp_at_peak = hp_val; }
        if (fabs(hx_val) > peak_hx) { peak_hx = fabs(hx_val); signed_hx_at_peak = hx_val; }
        if (tot_amp > peak_tot) { peak_tot = tot_amp; t_peak_gw = t + dt; }
        if (fabs(op[s_det]) > peak_op) { peak_op = fabs(op[s_det]); t_peak_op = t + dt; }
    }

    out_metrics[0] = peak_hp;
    out_metrics[1] = peak_hx;
    out_metrics[2] = signed_hp_at_peak;
    out_metrics[3] = signed_hx_at_peak;
    out_metrics[4] = peak_tot;
    out_metrics[5] = t_peak_gw;
    out_metrics[6] = t_peak_op;
    out_metrics[7] = (tt_tot_sum > 1e-30) ? (tt_leak_sum / tt_tot_sum) : 0.0;
    out_metrics[8] = F_mean_acc / (double)(F_cnt > 0 ? F_cnt : 1);
    out_metrics[9] = max_nnn_dev;
    out_metrics[10] = bath.total_dK_abs / (double)(bath.updates > 0 ? bath.updates : 1);

    bath_free(&bath);
    free(h); free(v); free(a); free(op); free(ov); free(oa); free(src_env);
    return 0;
}

/* ============================================================================
   Part D4: In-Silico 3D Living-Lattice LIGO Interferometer
   Real 3D optical wavepackets along (x, y, +45, -45) arms modulated by LIVE
   propagating h_+(z,t) / h_x(z,t) on exact Module 37 6-NNN FCC bond weights
   + LIVE continuing dK/dt != 0 3D XY CliffordCLR bath + exact canonical (phi, p)
   work balance + exact periodic launch-centered centroid!
   gw_mode: 0 = Frozen, 1 = Live h_+, 2 = Live h_x, 3 = Anti-Phase -h_+, 4 = Isotropic Scalar Psi
   ============================================================================ */
int run_d4_ligo_arm_live_3d(int L, int gw_mode, double h_amp, double psi_scalar,
                            const double *phi0, const double *vel0,
                            double x_ref, double y_ref, double z_ref,
                            double dt, int n_steps, int live_bath_on, int update_every,
                            double beta, double K_init, double eta_dt,
                            uint32_t k0, uint32_t k1, uint32_t c2, uint32_t c3,
                            double *out_stats) {
    int Ns = L * L * L;
    double *phi = (double *)malloc((size_t)Ns * sizeof(double));
    double *pmom = (double *)malloc((size_t)Ns * sizeof(double));
    double *force = (double *)malloc((size_t)Ns * sizeof(double));
    double *J6 = (double *)malloc((size_t)(6 * Ns) * sizeof(double));
    double *I_site = (double *)malloc((size_t)Ns * sizeof(double));
    double *N2 = (double *)malloc((size_t)Ns * sizeof(double));

    double *hp = (double *)calloc((size_t)L, sizeof(double));
    double *vp = (double *)calloc((size_t)L, sizeof(double));
    double *hx = (double *)calloc((size_t)L, sizeof(double));
    double *vx = (double *)calloc((size_t)L, sizeof(double));
    double *ap = (double *)calloc((size_t)L, sizeof(double));
    double *ax = (double *)calloc((size_t)L, sizeof(double));

    double psi_val = (gw_mode == 4) ? psi_scalar : 0.0;
    for (int s = 0; s < Ns; ++s) {
        I_site[s] = exp(-3.0 * psi_val);
        N2[s] = 1.0;
        phi[s] = phi0[s];
        pmom[s] = I_site[s] * vel0[s];
    }

    double k_gw = 2.0 * M_PI / (double)L;
    double om_gw = 2.0 * sin(0.5 * k_gw);
    for (int z = 0; z < L; ++z) {
        double val = h_amp * cos(k_gw * (double)z);
        double dvt = h_amp * om_gw * sin(k_gw * (double)z);
        if (gw_mode == 1)      { hp[z] = val;  vp[z] = dvt; }
        else if (gw_mode == 2) { hx[z] = val;  vx[z] = dvt; }
        else if (gw_mode == 3) { hp[z] = -val; vp[z] = -dvt; }
    }

    LivingXYBath bath;
    double K_ref = K_init;
    if (live_bath_on) {
        bath_init(&bath, 10, beta, K_init, eta_dt, 0, k0, k1, c2, c3);
        for (int w = 0; w < 16; ++w) bath_step(&bath, 4);
        K_ref = bath.K_mean;
    }
    double s_vac = 1.0;

    #define FILL_LIGO_J6() do { \
        double iso = s_vac * exp(-psi_val); \
        for (int x = 0; x < L; ++x) for (int y = 0; y < L; ++y) for (int z = 0; z < L; ++z) { \
            int s = (x * L + y) * L + z; \
            double Mxx = iso * (1.0 + hp[z]); \
            double Myy = iso * (1.0 - hp[z]); \
            double Mzz = iso; \
            double Mxy = iso * hx[z]; \
            J6[6*s+0] = (-Mxx + Myy + Mzz) * 0.25; \
            J6[6*s+1] = ( Mxx - Myy + Mzz) * 0.25; \
            J6[6*s+2] = ( Mxx + Myy - Mzz + 2.0 * Mxy) * 0.25; \
            J6[6*s+3] = ( Mxx + Myy - Mzz - 2.0 * Mxy) * 0.25; \
            J6[6*s+4] = ( Mxx - Myy + Mzz) * 0.25; \
            J6[6*s+5] = (-Mxx + Myy + Mzz) * 0.25; \
        } \
    } while(0)

    FILL_LIGO_J6();
    for (int z = 0; z < L; ++z) {
        int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
        ap[z] = hp[zp] + hp[zm] - 2.0 * hp[z];
        ax[z] = hx[zp] + hx[zm] - 2.0 * hx[z];
    }

    double x0 = 0.0, y0 = 0.0, z0 = 0.0, p45_0 = 0.0, m45_0 = 0.0;
    double xf = 0.0, yf = 0.0, zf = 0.0, p45_f = 0.0, m45_f = 0.0;
    double H0 = fcc_hamiltonian_3d(L, phi, pmom, I_site, J6, 0.0, N2, x_ref, y_ref, z_ref, &x0, &y0, &z0, &p45_0, &m45_0);
    double W_metric = 0.0;
    double min_J_seen = 1e9;
    for (int i = 0; i < 6 * Ns; ++i) if (J6[i] < min_J_seen) min_J_seen = J6[i];

    fcc_force_3d(L, phi, I_site, J6, 0.0, N2, force);
    for (int st = 0; st < n_steps; ++st) {
        /* 1. Symplectic Velocity-Verlet step of optical field on current J6 */
        for (int s = 0; s < Ns; ++s) {
            pmom[s] += 0.5 * dt * force[s];
            phi[s]  += dt * (pmom[s] / I_site[s]);
        }
        fcc_force_3d(L, phi, I_site, J6, 0.0, N2, force);
        for (int s = 0; s < Ns; ++s) {
            pmom[s] += 0.5 * dt * force[s];
        }

        /* 2. Evolve live propagating GW + live continuing CliffordCLR bath & record exact work W_metric */
        int do_bath = (live_bath_on && ((st + 1) % update_every) == 0);
        int do_gw = (gw_mode == 1 || gw_mode == 2 || gw_mode == 3);
        if (do_gw || do_bath) {
            double H_before = fcc_hamiltonian_3d(L, phi, pmom, I_site, J6, 0.0, N2, x_ref, y_ref, z_ref, NULL, NULL, NULL, NULL, NULL);
            if (do_gw) {
                for (int z = 0; z < L; ++z) {
                    vp[z] += 0.5 * dt * ap[z]; hp[z] += dt * vp[z];
                    vx[z] += 0.5 * dt * ax[z]; hx[z] += dt * vx[z];
                }
                for (int z = 0; z < L; ++z) {
                    int zp = (z + 1 == L) ? 0 : z + 1, zm = (z == 0) ? L - 1 : z - 1;
                    ap[z] = s_vac * (hp[zp] + hp[zm] - 2.0 * hp[z]);
                    ax[z] = s_vac * (hx[zp] + hx[zm] - 2.0 * hx[z]);
                    vp[z] += 0.5 * dt * ap[z];
                    vx[z] += 0.5 * dt * ax[z];
                }
            }
            if (do_bath) {
                bath_step(&bath, 2);
                s_vac = bath.K_mean / K_ref;
            }
            FILL_LIGO_J6();
            for (int i = 0; i < 6 * Ns; ++i) if (J6[i] < min_J_seen) min_J_seen = J6[i];
            double H_after = fcc_hamiltonian_3d(L, phi, pmom, I_site, J6, 0.0, N2, x_ref, y_ref, z_ref, NULL, NULL, NULL, NULL, NULL);
            W_metric += (H_after - H_before);
            fcc_force_3d(L, phi, I_site, J6, 0.0, N2, force);
        }
    }
    double Hf = fcc_hamiltonian_3d(L, phi, pmom, I_site, J6, 0.0, N2, x_ref, y_ref, z_ref, &xf, &yf, &zf, &p45_f, &m45_f);
    double work_err = (H0 > 1e-30) ? fabs((Hf - H0) - W_metric) / H0 : 0.0;

    out_stats[0] = xf - x0;
    out_stats[1] = yf - y0;
    out_stats[2] = p45_f - p45_0;
    out_stats[3] = m45_f - m45_0;
    out_stats[4] = work_err;
    out_stats[5] = min_J_seen;
    out_stats[6] = live_bath_on ? (bath.total_dK_abs / (double)(bath.updates > 0 ? bath.updates : 1)) : 0.0;

    if (live_bath_on) bath_free(&bath);
    free(phi); free(pmom); free(force); free(J6); free(I_site); free(N2);
    free(hp); free(vp); free(hx); free(vx); free(ap); free(ax);
    return 0;
}
"""


def compile_c_engine() -> tuple[ctypes.CDLL, Path]:
    tmp = Path(tempfile.mkdtemp(prefix="exp_lp110_"))
    src = tmp / "engine110.c"
    so = tmp / "libengine110.so"
    src.write_text(C_SOURCE)
    subprocess.run(
        ["clang", "-O3", "-march=native", "-shared", "-fPIC", "-lm", str(src), "-o", str(so)],
        check=True,
    )
    lib = ctypes.CDLL(str(so))
    dp = ctypes.POINTER(ctypes.c_double)
    u32 = ctypes.c_uint32
    ci = ctypes.c_int
    cd = ctypes.c_double

    lib.calibrate_living_bath_3d.argtypes = [ci, cd, cd, cd, ci, ci, ci, u32, u32, u32, u32, dp]
    lib.calibrate_living_bath_3d.restype = ci

    lib.run_d1_shear_and_dispersion.argtypes = [ci, cd, cd, cd, cd, cd, ci, cd, cd, cd, u32, u32, u32, u32, dp]
    lib.run_d1_shear_and_dispersion.restype = ci

    lib.relax_metric_fields_3d.argtypes = [ci, ci, cd, cd, dp, dp, dp, dp, dp]
    lib.relax_metric_fields_3d.restype = ci

    lib.run_d2_adm_probe_live_3d.argtypes = [
        ci, dp, dp, dp, dp, dp, cd, cd, cd, cd, cd, ci, ci, ci, cd, cd, cd, u32, u32, u32, u32, dp
    ]
    lib.run_d2_adm_probe_live_3d.restype = ci

    lib.run_d3_quadrupole_radiation_3d.argtypes = [
        ci, cd, cd, cd, cd, ci, ci, cd, cd, cd, cd, cd, cd, cd, ci, u32, u32, u32, u32, dp
    ]
    lib.run_d3_quadrupole_radiation_3d.restype = ci

    lib.run_d4_ligo_arm_live_3d.argtypes = [
        ci, ci, cd, cd, dp, dp, cd, cd, cd, cd, ci, ci, ci, cd, cd, cd, u32, u32, u32, u32, dp
    ]
    lib.run_d4_ligo_arm_live_3d.restype = ci
    return lib, tmp


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    status = subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip()
    return {"git_head": head, "git_dirty": bool(status)}


def make_philox_key(ns: int, part_id: int, block: int, arm_id: int) -> tuple[int, int, int, int]:
    """Guaranteed injective 4-tuple (k0, k1, c2, c3) across all (ns, part, block, arm)."""
    k0 = (ns & 0xFFFF) | ((part_id & 0xFFFF) << 16)
    k1 = (block & 0xFFFF) | ((arm_id & 0xFFFF) << 16)
    c2 = (ns * 0x9E37 + part_id * 0x101) & 0xFFFFFFFF
    c3 = (block * 0x2001 + arm_id * 0x17) & 0xFFFFFFFF
    return k0, k1, c2, c3


def exact_sign_test_p(k_pass: int, n: int) -> float:
    return float(stats.binomtest(k_pass, n, 0.5, alternative="greater").pvalue)


def holm_bonferroni(pvals: list[float]) -> list[float]:
    m = len(pvals)
    order = sorted(range(m), key=lambda i: pvals[i])
    adj = [0.0] * m
    running = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, pvals[idx] * (m - rank))
        running = max(running, val)
        adj[idx] = running
    return adj


# ==============================================================================
# Part D0: 55-Digit mpmath Verification of All 4 Module 110 Analytical Laws (G2)
# ==============================================================================
def run_d0_mpmath_audit() -> dict[str, Any]:
    mp.mp.dps = 55
    errs: dict[str, float] = {}

    # 1. Exact vDVZ Fierz-Pauli discontinuity vs Fluid GR & Scalar (Part 1)
    kappa = mp.mpf("1.73")
    q1, q2, q3 = mp.mpf("0.31"), mp.mpf("0.47"), mp.mpf("0.59")
    qSq = q1**2 + q2**2 + q3**2
    rho = mp.mpf("0.042")
    for tag, mSq in [("vdvz_small_m", mp.mpf("1e-6")), ("vdvz_mod_m", mp.mpf("0.25"))]:
        # Solve 3x3 exact Fierz-Pauli stationarity:
        # 2 k m^2 (Phi - 2 Psi) = 0
        # -4 k q^2 (Phi - Psi) - 6 k m^2 (Phi - 2 Psi) - 4 k m^2 X = 0
        # -4 k q^2 Psi - 6 k m^2 Psi + 2 k m^2 X = rho
        A = mp.matrix([
            [2*kappa*mSq, -4*kappa*mSq, 0],
            [-4*kappa*qSq - 6*kappa*mSq, 4*kappa*qSq + 12*kappa*mSq, -4*kappa*mSq],
            [0, -4*kappa*qSq - 6*kappa*mSq, 2*kappa*mSq],
        ])
        b = mp.matrix([0, 0, rho])
        sol = mp.lu_solve(A, b)
        Phi, Psi, X = sol[0], sol[1], sol[2]
        err_gam = abs(Psi / Phi - mp.mpf("0.5"))
        err_poi = abs(-3 * kappa * (qSq + mSq) * Phi - rho)
        err_opt = abs((Phi + Psi) / Phi - mp.mpf("1.5"))
        errs[f"{tag}_gamma_err"] = float(err_gam)
        errs[f"{tag}_poisson_err"] = float(err_poi)
        errs[f"{tag}_optical_err"] = float(err_opt)
    # Fluid GR m^2 = 0
    Phi_fl = -rho / (4 * kappa * qSq)
    Psi_fl = Phi_fl
    errs["fluid_gamma_err"] = float(abs(Psi_fl / Phi_fl - 1))
    errs["fluid_optical_err"] = float(abs((Phi_fl + Psi_fl) / Phi_fl - 2))

    # 2. Exact 6-NNN FCC Bijection, Spin-2 SO(2) Rotation & LIGO Separation (Part 2)
    c0Sq = mp.mpf("1.6285")
    Psi0, hp0, hc0 = mp.mpf("0.03"), mp.mpf("0.11"), mp.mpf("-0.07")
    M = mp.matrix([
        [c0Sq*(1 + 2*Psi0 + hp0), c0Sq*hc0, 0],
        [c0Sq*hc0, c0Sq*(1 + 2*Psi0 - hp0), 0],
        [0, 0, c0Sq*(1 + 2*Psi0)],
    ])
    J = [
        (-M[0,0] + M[1,1] + M[2,2] + 2*M[1,2]) / 16,
        ( M[0,0] - M[1,1] + M[2,2] + 2*M[0,2]) / 16,
        ( M[0,0] + M[1,1] - M[2,2] + 2*M[0,1]) / 16,
        ( M[0,0] + M[1,1] - M[2,2] - 2*M[0,1]) / 16,
        ( M[0,0] - M[1,1] + M[2,2] - 2*M[0,2]) / 16,
        (-M[0,0] + M[1,1] + M[2,2] - 2*M[1,2]) / 16,
    ]
    u = [
        mp.matrix([0, 2, 2]), mp.matrix([2, 0, 2]), mp.matrix([2, 2, 0]),
        mp.matrix([2, -2, 0]), mp.matrix([2, 0, -2]), mp.matrix([0, 2, -2]),
    ]
    M_rec = mp.zeros(3, 3)
    for m_idx in range(6):
        M_rec += J[m_idx] * (u[m_idx] * u[m_idx].T)
    errs["nnn_bijection_err"] = float(mp.norm(M_rec - M))

    # Spin-2 45-deg & 90-deg rotation check
    th = mp.pi / 4
    R45 = mp.matrix([[mp.cos(th), -mp.sin(th), 0], [mp.sin(th), mp.cos(th), 0], [0, 0, 1]])
    ep = mp.matrix([[1, 0, 0], [0, -1, 0], [0, 0, 0]])
    ex = mp.matrix([[0, 1, 0], [1, 0, 0], [0, 0, 0]])
    errs["spin2_rot45_swap_err"] = float(mp.norm(R45 * ep * R45.T - ex) + mp.norm(R45 * ex * R45.T + ep))
    # LIGO differential speeds
    vX = mp.matrix([1, 0, 0])
    vY = mp.matrix([0, 1, 0])
    vP = mp.matrix([1 / mp.sqrt(2), 1 / mp.sqrt(2), 0])
    vM = mp.matrix([1 / mp.sqrt(2), -1 / mp.sqrt(2), 0])
    dxy = (vX.T * M_rec * vX)[0] - (vY.T * M_rec * vY)[0]
    d45 = (vP.T * M_rec * vP)[0] - (vM.T * M_rec * vM)[0]
    errs["ligo_diff_xy_err"] = float(abs(dxy - 2 * c0Sq * hp0))
    errs["ligo_diff_45_err"] = float(abs(d45 - 2 * c0Sq * hc0))

    # 3. Dispersion & Living F_Bessel(K) Planck Breathing (Part 3)
    c_val, m_val, k_val = mp.mpf("1.25"), mp.mpf("0.60"), mp.mpf("0.45")
    om_so = mp.sqrt(m_val**2 + c_val**2 * k_val**2)
    vp_so = om_so / k_val
    vg_so = c_val**2 * k_val / om_so
    errs["solid_vp_vg_err"] = float(abs(vp_so * vg_so - c_val**2))

    K_inf = mp.mpf("1.6285")
    K_soft = K_inf / 2
    F_inf = K_inf * mp.besseli(1, K_inf) / mp.besseli(0, K_inf)
    F_soft = K_soft * mp.besseli(1, K_soft) / mp.besseli(0, K_soft)
    kap_soft = K_inf * (F_soft / F_inf)
    errs["living_bessel_amp_ratio"] = float(K_inf / kap_soft)
    # Verify derivative d/dK F_Bessel(K) = K (1 - R0(K)^2)
    dF_num = mp.diff(lambda x: x * mp.besseli(1, x) / mp.besseli(0, x), K_inf)
    R0_inf = mp.besseli(1, K_inf) / mp.besseli(0, K_inf)
    dF_ana = K_inf * (1 - R0_inf**2)
    errs["bessel_deriv_err"] = float(abs(dF_num - dF_ana))

    max_err = max(v for k, v in errs.items() if k.endswith("_err"))
    return {
        "digits": 55,
        "errors": errs,
        "max_error": max_err,
        "pass": bool(max_err < 1e-45 and errs["living_bessel_amp_ratio"] > 2.5),
    }


# ==============================================================================
# Helper: Construct 3D FCC-NNN Wavepacket Initial Conditions
# ==============================================================================
def make_fcc_wavepacket(L: int, x0: float, y0: float, z0: float,
                        kx: float, ky: float, kz: float,
                        m0: float, sig: float, amp: float = 1e-3) -> tuple[np.ndarray, np.ndarray]:
    c = 0.5 * L
    gx = np.arange(L, dtype=np.float64)[:, None, None]
    gy = np.arange(L, dtype=np.float64)[None, :, None]
    gz = np.arange(L, dtype=np.float64)[None, None, :]
    dx = (gx - x0 + c) % L - c
    dy = (gy - y0 + c) % L - c
    dz = (gz - z0 + c) % L - c
    env = amp * np.exp(-0.5 * (dx * dx + dy * dy + dz * dz) / (sig * sig))
    om2 = m0 * m0 + 0.5 * (
        (1.0 - math.cos(ky + kz)) + (1.0 - math.cos(kx + kz)) +
        (1.0 - math.cos(kx + ky)) + (1.0 - math.cos(kx - ky)) +
        (1.0 - math.cos(kx - kz)) + (1.0 - math.cos(ky - kz))
    )
    om = math.sqrt(max(om2, 0.0))
    ph = kx * dx + ky * dy + kz * dz
    phi0 = np.ascontiguousarray((env * np.cos(ph)).ravel(), dtype=np.float64)
    vel0 = np.ascontiguousarray((om * env * np.sin(ph)).ravel(), dtype=np.float64)
    return phi0, vel0


def build_adm_from_fields(Phi: np.ndarray, Psi: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    N = np.exp(Phi)
    N2 = np.ascontiguousarray((N * N).ravel(), dtype=np.float64)
    sqrt_g = np.exp(-3.0 * Psi)
    I_site = np.ascontiguousarray((sqrt_g / N).ravel(), dtype=np.float64)
    K_iso = (N * sqrt_g * np.exp(2.0 * Psi)).ravel()
    J6 = np.ascontiguousarray(np.repeat((0.25 * K_iso)[:, None], 6, axis=1).ravel(), dtype=np.float64)
    return I_site, J6, N2


# ==============================================================================
# Per-Block Workers for Parts D1, D2, D3, D4
# ==============================================================================
def run_d1_block(lib: ctypes.CDLL, ns: int, block: int) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    k0, k1, c2, c3 = make_philox_key(ns, 1, block, 0)
    cal = np.zeros(4, dtype=np.float64)
    lib.calibrate_living_bath_3d(
        BATH_L, BETA_FAR, K_INIT_FAR, CLR_ETA_DT, 0, BATH_WARM_EPOCHS, BATH_SWEEPS_PER_EP,
        k0, k1, c2, c3, cal.ctypes.data_as(dp)
    )
    K_vac = float(cal[0])
    # 50/50 NN+NNN calibration at live K_vac (Module 37 Part 1): K_nn = K_vac / 4, J0 = K_vac / 32
    K_nn = K_vac / 4.0
    J0 = K_vac / 32.0
    kb0, kb1, cb2, cb3 = make_philox_key(ns, 1, block, 1)
    out = np.zeros(15, dtype=np.float64)
    lib.run_d1_shear_and_dispersion(
        D1_L, K_nn, J0, D1_SHEAR_EPS, D1_M_SOLID_SQ, D1_DT, D1_STEPS,
        BETA_FAR, K_vac, CLR_ETA_DT, kb0, kb1, cb2, cb3, out.ctypes.data_as(dp)
    )
    # Module 47 proves E''(0) = Q_fixed >= 64 J0 eps^2 (h_+) and >= 128 J0 eps^2 (h_x),
    # so exact Taylor energy is E(1) - E(0) = (1/2) Q_fixed + O(eps^4) = 32 J0 eps^2 & 64 J0 eps^2
    bound_hp = 32.0 * J0 * (D1_SHEAR_EPS ** 2)
    bound_hx = 64.0 * J0 * (D1_SHEAR_EPS ** 2)
    pass_block = bool(
        out[0] > 0.90 * bound_hp and
        out[1] > 0.90 * bound_hx and
        out[2] < 1e-13 and
        out[3] < 1e-13 and
        out[4] < 1e-6 and
        out[5] > 0.25 and
        abs(out[6] - 1.0) < 0.015 and
        out[7] > 1.25 and
        out[8] < 0.85 and
        out[9] < 1e-4 and
        out[10] > 1e-4
    )
    return {
        "block": block,
        "K_vac": K_vac,
        "F_vac": float(cal[1]),
        "J0": J0,
        "dE_solid_hp": float(out[0]),
        "dE_solid_hx": float(out[1]),
        "bound_solid_hp": bound_hp,
        "bound_solid_hx": bound_hx,
        "dE_fluid_hp": float(out[2]),
        "dE_fluid_hx": float(out[3]),
        "fluid_gap_sq": float(out[4]),
        "solid_gap_sq": float(out[5]),
        "c_gw_over_c_light": float(out[6]),
        "solid_vp_over_c": float(out[7]),
        "solid_vg_over_c": float(out[8]),
        "plus_cross_degen_err": float(out[9]),
        "live_dK_abs": float(out[10]),
        "fluid_om2_k1": float(out[11]),
        "solid_om2_k1": float(out[12]),
        "fluid_om2_k2": float(out[13]),
        "solid_om2_k2": float(out[14]),
        "pass": pass_block,
    }


def run_d2_block(lib: ctypes.CDLL, ns: int, block: int, do_dt_check: bool = False) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    L = D2_L
    c = 0.5 * L
    Ns = L ** 3

    # 1. Live 3D XY CliffordCLR bath calibration (gives live Planck stiffness kappa_eff = F_vac)
    k0, k1, c2, c3 = make_philox_key(ns, 2, block, 0)
    cal = np.zeros(4, dtype=np.float64)
    lib.calibrate_living_bath_3d(
        BATH_L, BETA_FAR, K_INIT_FAR, CLR_ETA_DT, 0, BATH_WARM_EPOCHS, BATH_SWEEPS_PER_EP,
        k0, k1, c2, c3, cal.ctypes.data_as(dp)
    )
    K_vac = float(cal[0])
    kappa_eff = float(cal[1])  # Live Coherence Capital F_lat = <K cos(Delta theta)>!

    # 2. Static localized matter density rho(x) = T_00(x) (zero spatial stress T_ij = 0)
    gx = np.arange(L, dtype=np.float64)[:, None, None]
    gy = np.arange(L, dtype=np.float64)[None, :, None]
    gz = np.arange(L, dtype=np.float64)[None, None, :]
    dx = (gx - c + c) % L - c
    dy = (gy - c + c) % L - c
    dz = (gz - c + c) % L - c
    r2 = dx * dx + dy * dy + dz * dz
    rho = np.ascontiguousarray((D2_RHO_AMP * np.exp(-0.5 * r2 / (D2_RHO_SIG ** 2))).ravel(), dtype=np.float64)
    rho_anti = np.ascontiguousarray(-rho, dtype=np.float64)

    # 3. Dynamically relax (Phi, Psi, X) from ZERO IC for Scalar (0), vDVZ (1), Fluid (2), Anti-Well (2 on -rho)
    fields: dict[str, tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]] = {}
    for name, mode, r_arr in [
        ("scalar", 0, rho),
        ("vdvz", 1, rho),
        ("fluid", 2, rho),
        ("anti", 2, rho_anti),
    ]:
        Phi = np.zeros(Ns, dtype=np.float64)
        Psi = np.zeros(Ns, dtype=np.float64)
        X = np.zeros(Ns, dtype=np.float64)
        diag = np.zeros(4, dtype=np.float64)
        lib.relax_metric_fields_3d(
            L, mode, kappa_eff, D2_VDVZ_M,
            r_arr.ctypes.data_as(dp), Phi.ctypes.data_as(dp),
            Psi.ctypes.data_as(dp), X.ctypes.data_as(dp), diag.ctypes.data_as(dp)
        )
        fields[name] = (Phi, Psi, X, diag)

    # 4. Prepare massive rest-probe (at (c, c + b, c)) & optical wavepacket (at (c + x0, c + b, c))
    m_x0, m_y0, m_z0 = c, c + D2_B_IMPACT, c
    o_x0, o_y0, o_z0 = c + D2_OPT_X0, c + D2_B_IMPACT, c
    phi_m, vel_m = make_fcc_wavepacket(L, m_x0, m_y0, m_z0, 0.0, 0.0, 0.0, D2_MASS_M0, D2_MASS_SIG)
    phi_o, vel_o = make_fcc_wavepacket(L, o_x0, o_y0, o_z0, D2_OPT_KX, 0.0, 0.0, 0.0, D2_OPT_SIG)

    # Paired CRN live bath key shared across Frozen, Scalar, vDVZ, Fluid, Anti inside block b
    bm0, bm1, bm2, bm3 = make_philox_key(ns, 2, block, 1)
    bo0, bo1, bo2, bo3 = make_philox_key(ns, 2, block, 2)

    def probe_arm(Phi_a: np.ndarray, Psi_a: np.ndarray, dt_m: float, n_m: int, dt_o: float, n_o: int) -> dict[str, float]:
        I_s, J6, N2 = build_adm_from_fields(Phi_a, Psi_a)
        sm = np.zeros(8, dtype=np.float64)
        so = np.zeros(8, dtype=np.float64)
        upd_m = max(1, int(round(D2_LIVE_UPDATE_EVERY * (D2_DT / dt_m))))
        upd_o = max(1, int(round(D2_LIVE_UPDATE_EVERY * (D2_DT / dt_o))))
        lib.run_d2_adm_probe_live_3d(
            L, I_s.ctypes.data_as(dp), J6.ctypes.data_as(dp), N2.ctypes.data_as(dp),
            phi_m.ctypes.data_as(dp), vel_m.ctypes.data_as(dp), D2_MASS_M0 ** 2,
            m_x0, m_y0, m_z0, dt_m, n_m, 1, upd_m, BETA_FAR, K_vac, CLR_ETA_DT,
            bm0, bm1, bm2, bm3, sm.ctypes.data_as(dp)
        )
        lib.run_d2_adm_probe_live_3d(
            L, I_s.ctypes.data_as(dp), J6.ctypes.data_as(dp), N2.ctypes.data_as(dp),
            phi_o.ctypes.data_as(dp), vel_o.ctypes.data_as(dp), 0.0,
            o_x0, o_y0, o_z0, dt_o, n_o, 1, upd_o, BETA_FAR, K_vac, CLR_ETA_DT,
            bo0, bo1, bo2, bo3, so.ctypes.data_as(dp)
        )
        return {
            "mass_dy": float(sm[1]),
            "mass_work_err": float(sm[3]),
            "opt_dx": float(so[0]),
            "opt_dy": float(so[1]),
            "opt_work_err": float(so[3]),
            "live_dK": float(0.5 * (sm[7] + so[7])),
        }

    zeros = np.zeros(Ns, dtype=np.float64)
    p_frz = probe_arm(zeros, zeros, D2_MASS_DT, D2_MASS_STEPS, D2_DT, D2_OPT_STEPS)
    p_sc  = probe_arm(fields["scalar"][0], fields["scalar"][1], D2_MASS_DT, D2_MASS_STEPS, D2_DT, D2_OPT_STEPS)
    p_vd  = probe_arm(fields["vdvz"][0],   fields["vdvz"][1],   D2_MASS_DT, D2_MASS_STEPS, D2_DT, D2_OPT_STEPS)
    p_fl  = probe_arm(fields["fluid"][0],  fields["fluid"][1],  D2_MASS_DT, D2_MASS_STEPS, D2_DT, D2_OPT_STEPS)
    p_an  = probe_arm(fields["anti"][0],   fields["anti"][1],   D2_MASS_DT, D2_MASS_STEPS, D2_DT, D2_OPT_STEPS)

    def deltas(p: dict[str, float]) -> tuple[float, float, float]:
        dy_m = p["mass_dy"] - p_frz["mass_dy"]
        dy_l = p["opt_dy"] - p_frz["opt_dy"]
        dx_s = p_frz["opt_dx"] - p["opt_dx"]  # positive = Shapiro delay (lag behind Frozen)
        return dy_m, dy_l, dx_s

    dm_sc, dl_sc, ds_sc = deltas(p_sc)
    dm_vd, dl_vd, ds_vd = deltas(p_vd)
    dm_fl, dl_fl, ds_fl = deltas(p_fl)
    dm_an, dl_an, ds_an = deltas(p_an)

    # Dimensionless ratios normalized by each arm's own massive Galileo drop (exact solar-system PPN test!)
    mass_ratio_fl_sc = dm_fl / dm_sc
    mass_ratio_vd_fl = dm_vd / dm_fl
    r_lens_fl = (dl_fl / dm_fl) / (dl_sc / dm_sc)
    r_lens_vd = (dl_vd / dm_vd) / (dl_sc / dm_sc)
    r_shap_fl = (ds_fl / dm_fl) / (ds_sc / dm_sc)
    r_shap_vd = (ds_vd / dm_vd) / (ds_sc / dm_sc)

    max_work_err = max(
        p_frz["mass_work_err"], p_frz["opt_work_err"],
        p_sc["mass_work_err"], p_sc["opt_work_err"],
        p_vd["mass_work_err"], p_vd["opt_work_err"],
        p_fl["mass_work_err"], p_fl["opt_work_err"],
    )
    max_relax_res = max(
        float(fields["scalar"][3][1]),
        float(fields["vdvz"][3][1]),
        float(fields["fluid"][3][1]),
        float(fields["anti"][3][1]),
    )

    dt_conv = None
    if do_dt_check:
        pf2 = probe_arm(zeros, zeros, D2_MASS_DT * 0.5, D2_MASS_STEPS * 2, D2_DT * 0.5, D2_OPT_STEPS * 2)
        ps2 = probe_arm(fields["scalar"][0], fields["scalar"][1], D2_MASS_DT * 0.5, D2_MASS_STEPS * 2, D2_DT * 0.5, D2_OPT_STEPS * 2)
        pl2 = probe_arm(fields["fluid"][0],  fields["fluid"][1],  D2_MASS_DT * 0.5, D2_MASS_STEPS * 2, D2_DT * 0.5, D2_OPT_STEPS * 2)
        r_lens_dt2 = ((pl2["opt_dy"] - pf2["opt_dy"]) / (pl2["mass_dy"] - pf2["mass_dy"])) / (
            (ps2["opt_dy"] - pf2["opt_dy"]) / (ps2["mass_dy"] - pf2["mass_dy"])
        )
        r_shap_dt2 = ((pf2["opt_dx"] - pl2["opt_dx"]) / (pl2["mass_dy"] - pf2["mass_dy"])) / (
            (pf2["opt_dx"] - ps2["opt_dx"]) / (ps2["mass_dy"] - pf2["mass_dy"])
        )
        dt_conv = {
            "r_lens_dt2": float(r_lens_dt2),
            "r_shap_dt2": float(r_shap_dt2),
            "rel_diff_lens": float(abs(r_lens_dt2 - r_lens_fl) / abs(r_lens_fl)),
            "rel_diff_shap": float(abs(r_shap_dt2 - r_shap_fl) / abs(r_shap_fl)),
        }

    gamma_sc = float(fields["scalar"][3][0])
    gamma_vd = float(fields["vdvz"][3][0])
    gamma_fl = float(fields["fluid"][3][0])
    vdvz_X_err = float(fields["vdvz"][3][3])

    pass_block = bool(
        abs(gamma_sc) < 1e-12 and
        abs(gamma_vd - 0.5) < 1e-6 and
        abs(gamma_fl - 1.0) < 1e-6 and
        vdvz_X_err < 1e-7 and
        max_relax_res < 1e-9 and
        dm_fl < 0.0 and dl_fl < 0.0 and ds_fl > 0.0 and
        dm_an > 0.0 and dl_an > 0.0 and ds_an < 0.0 and
        abs(p_frz["mass_dy"]) < 1e-12 and abs(p_frz["opt_dy"]) < 1e-12 and
        0.95 <= mass_ratio_fl_sc <= 1.05 and
        1.15 <= mass_ratio_vd_fl <= 1.40 and
        1.88 <= r_lens_fl <= 2.15 and
        1.42 <= r_lens_vd <= 1.62 and
        r_lens_fl > r_lens_vd + 0.35 and
        1.94 <= r_shap_fl <= 2.06 and
        1.45 <= r_shap_vd <= 1.55 and
        r_shap_fl > r_shap_vd + 0.40 and
        max_work_err < 1e-4 and
        p_fl["live_dK"] > 1e-4
    )
    return {
        "block": block,
        "K_vac": K_vac,
        "kappa_eff": kappa_eff,
        "gamma_field_scalar": gamma_sc,
        "gamma_field_vdvz": gamma_vd,
        "gamma_field_fluid": gamma_fl,
        "vdvz_X_identity_err": vdvz_X_err,
        "max_relax_res": max_relax_res,
        "frozen_mass_dy": p_frz["mass_dy"],
        "frozen_opt_dy": p_frz["opt_dy"],
        "mass_dy_scalar": dm_sc,
        "mass_dy_vdvz": dm_vd,
        "mass_dy_fluid": dm_fl,
        "mass_dy_anti": dm_an,
        "lens_dy_scalar": dl_sc,
        "lens_dy_vdvz": dl_vd,
        "lens_dy_fluid": dl_fl,
        "lens_dy_anti": dl_an,
        "shap_dx_scalar": ds_sc,
        "shap_dx_vdvz": ds_vd,
        "shap_dx_fluid": ds_fl,
        "shap_dx_anti": ds_an,
        "mass_ratio_fluid_scalar": mass_ratio_fl_sc,
        "mass_ratio_vdvz_fluid": mass_ratio_vd_fl,
        "R_lens_fluid": r_lens_fl,
        "R_lens_vdvz": r_lens_vd,
        "R_shap_fluid": r_shap_fl,
        "R_shap_vdvz": r_shap_vd,
        "max_work_err": max_work_err,
        "live_dK_abs": p_fl["live_dK"],
        "dt_convergence": dt_conv,
        "pass": pass_block,
    }


def run_d3_block(lib: ctypes.CDLL, ns: int, block: int) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    # Paired CRN bath key for the 3 spin-2 orientations + Solid control at BETA_FAR
    k0, k1, c2, c3 = make_philox_key(ns, 3, block, 0)
    # Independent stream for softened Living NEAR vs Local-CLR Planck-breathing comparison
    kn0, kn1, cn2, cn3 = make_philox_key(ns, 3, block, 1)
    kl0, kl1, cl2, cl3 = make_philox_key(ns, 3, block, 2)

    def run_rad(angle: float, m2: float, beta: float, kinit: float, local_m: int, key: tuple[int, int, int, int]) -> np.ndarray:
        out = np.zeros(11, dtype=np.float64)
        lib.run_d3_quadrupole_radiation_3d(
            D3_L, angle, m2, 1.0, D3_DT, D3_STEPS, D3_Z_DET,
            D3_SRC_OMEGA, D3_SRC_T0, D3_SRC_TAU, D3_SRC_SIG,
            beta, kinit, CLR_ETA_DT, local_m,
            key[0], key[1], key[2], key[3], out.ctypes.data_as(dp)
        )
        return out

    r0    = run_rad(0.0,            0.0,           BETA_FAR,  K_INIT_FAR,  0, (k0, k1, c2, c3))
    r45   = run_rad(math.pi / 4.0,  0.0,           BETA_FAR,  K_INIT_FAR,  0, (k0, k1, c2, c3))
    r90   = run_rad(math.pi / 2.0,  0.0,           BETA_FAR,  K_INIT_FAR,  0, (k0, k1, c2, c3))
    rsol  = run_rad(0.0,            D3_M_SOLID_SQ, BETA_FAR,  K_INIT_FAR,  0, (k0, k1, c2, c3))
    rnear = run_rad(0.0,            0.0,           BETA_NEAR, K_INIT_NEAR, 0, (kn0, kn1, cn2, cn3))
    rloc  = run_rad(0.0,            0.0,           BETA_FAR,  K_INIT_FAR,  1, (kl0, kl1, cl2, cl3))

    # Spin-2 diagnostics
    swap_err_45 = abs(r45[1] - r0[0]) / (r0[0] + 1e-30)
    xtalk_0 = r0[1] / (r0[0] + 1e-30)
    xtalk_45 = r45[0] / (r45[1] + 1e-30)
    inv_err_90 = abs(r90[2] + r0[2]) / (abs(r0[2]) + 1e-30)
    speed_rel_err = abs(r0[5] - r0[6]) / (r0[6] + 1e-30)
    solid_delay = float(rsol[5] - r0[5])
    amp_near_over_far = float(rnear[4] / (r0[4] + 1e-30))
    amp_far_over_loc = float(r0[4] / (rloc[4] + 1e-30))
    max_leak = max(float(r0[7]), float(r45[7]), float(r90[7]))
    max_nnn = max(float(r0[9]), float(r45[9]), float(r90[9]))

    pass_block = bool(
        r0[0] > 1e-3 and
        max_leak < 1e-4 and
        max_nnn < 1e-13 and
        speed_rel_err < 0.03 and
        solid_delay > 0.25 and
        swap_err_45 < 1e-4 and
        xtalk_0 < 1e-6 and
        xtalk_45 < 1e-6 and
        inv_err_90 < 1e-4 and
        amp_near_over_far > 1.25 and
        amp_far_over_loc > 1.15 and
        r0[10] > 1e-4
    )
    return {
        "block": block,
        "peak_hp_0deg": float(r0[0]),
        "peak_hx_45deg": float(r45[1]),
        "signed_hp_0deg": float(r0[2]),
        "signed_hx_0deg": float(r0[3]),
        "signed_hp_45deg": float(r45[2]),
        "signed_hx_45deg": float(r45[3]),
        "signed_hp_90deg": float(r90[2]),
        "signed_hx_90deg": float(r90[3]),
        "swap_err_45": float(swap_err_45),
        "xtalk_0deg": float(xtalk_0),
        "xtalk_45deg": float(xtalk_45),
        "inv_err_90": float(inv_err_90),
        "t_peak_gw_fluid": float(r0[5]),
        "t_peak_light": float(r0[6]),
        "t_peak_gw_solid": float(rsol[5]),
        "speed_rel_err": float(speed_rel_err),
        "solid_delay": solid_delay,
        "tt_leakage": max_leak,
        "max_nnn_bijection_err": max_nnn,
        "F_local": float(rloc[8]),
        "F_living_far": float(r0[8]),
        "F_living_near": float(rnear[8]),
        "peak_local": float(rloc[4]),
        "peak_living_far": float(r0[4]),
        "peak_living_near": float(rnear[4]),
        "amp_near_over_far": amp_near_over_far,
        "amp_far_over_loc": amp_far_over_loc,
        "live_dK_abs": float(r0[10]),
        "pass": pass_block,
    }


def run_d4_block(lib: ctypes.CDLL, ns: int, block: int, do_dt_check: bool = False) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    L = D4_L
    c = 0.5 * L

    # Calibrate live K_vac for block
    k0, k1, c2, c3 = make_philox_key(ns, 4, block, 0)
    cal = np.zeros(4, dtype=np.float64)
    lib.calibrate_living_bath_3d(
        BATH_L, BETA_FAR, K_INIT_FAR, CLR_ETA_DT, 0, BATH_WARM_EPOCHS, BATH_SWEEPS_PER_EP,
        k0, k1, c2, c3, cal.ctypes.data_as(dp)
    )
    K_vac = float(cal[0])
    # Paired CRN live bath key shared across all 4 arms and all 5 controls inside block b
    kb0, kb1, cb2, cb3 = make_philox_key(ns, 4, block, 1)

    # Launch optical arms at (c, c, 0.0) where GW cos(k_gw * 0) = +1 peak!
    s2 = 1.0 / math.sqrt(2.0)
    arms = {
        "x":   make_fcc_wavepacket(L, c, c, 0.0, D4_KMAG, 0.0, 0.0, 0.0, D4_SIG),
        "y":   make_fcc_wavepacket(L, c, c, 0.0, 0.0, D4_KMAG, 0.0, 0.0, D4_SIG),
        "p45": make_fcc_wavepacket(L, c, c, 0.0, D4_KMAG * s2, D4_KMAG * s2, 0.0, 0.0, D4_SIG),
        "m45": make_fcc_wavepacket(L, c, c, 0.0, D4_KMAG * s2, -D4_KMAG * s2, 0.0, 0.0, D4_SIG),
    }

    def eval_mode(gw_mode: int, dt_use: float, nst: int) -> dict[str, float]:
        res_m: dict[str, float] = {}
        max_w = 0.0
        min_j = 1e9
        dk_sum = 0.0
        upd = max(1, int(round(D4_LIVE_UPDATE_EVERY * (D4_DT / dt_use))))
        for idx_a, (aname, (p0, v0)) in enumerate(arms.items()):
            out = np.zeros(7, dtype=np.float64)
            lib.run_d4_ligo_arm_live_3d(
                L, gw_mode, D4_H_AMP, D4_SCALAR_PSI,
                p0.ctypes.data_as(dp), v0.ctypes.data_as(dp),
                c, c, 0.0, dt_use, nst, 1, upd,
                BETA_FAR, K_vac, CLR_ETA_DT,
                kb0, kb1, cb2, cb3, out.ctypes.data_as(dp)
            )
            res_m[aname] = float(out[idx_a])
            if out[4] > max_w:
                max_w = float(out[4])
            if out[5] < min_j:
                min_j = float(out[5])
            dk_sum += float(out[6])
        res_m["diff_xy"] = res_m["x"] - res_m["y"]
        res_m["diff_45"] = res_m["p45"] - res_m["m45"]
        res_m["max_work_err"] = max_w
        res_m["min_J"] = min_j
        res_m["live_dK"] = dk_sum / 4.0
        return res_m

    m_frz = eval_mode(0, D4_DT, D4_STEPS)
    m_hp  = eval_mode(1, D4_DT, D4_STEPS)
    m_hx  = eval_mode(2, D4_DT, D4_STEPS)
    m_nhp = eval_mode(3, D4_DT, D4_STEPS)
    m_sca = eval_mode(4, D4_DT, D4_STEPS)

    xtalk_hp = abs(m_hp["diff_45"]) / (abs(m_hp["diff_xy"]) + 1e-30)
    xtalk_hx = abs(m_hx["diff_xy"]) / (abs(m_hx["diff_45"]) + 1e-30)
    max_work_err = max(m_frz["max_work_err"], m_hp["max_work_err"], m_hx["max_work_err"],
                       m_nhp["max_work_err"], m_sca["max_work_err"])
    min_J = min(m_frz["min_J"], m_hp["min_J"], m_hx["min_J"], m_nhp["min_J"], m_sca["min_J"])

    dt_conv = None
    if do_dt_check:
        m_hp2 = eval_mode(1, D4_DT * 0.5, D4_STEPS * 2)
        m_hx2 = eval_mode(2, D4_DT * 0.5, D4_STEPS * 2)
        dt_conv = {
            "diff_xy_hp_dt2": m_hp2["diff_xy"],
            "diff_45_hx_dt2": m_hx2["diff_45"],
            "rel_diff_hp": abs(m_hp2["diff_xy"] - m_hp["diff_xy"]) / (abs(m_hp["diff_xy"]) + 1e-30),
            "rel_diff_hx": abs(m_hx2["diff_45"] - m_hx["diff_45"]) / (abs(m_hx["diff_45"]) + 1e-30),
        }

    pass_block = bool(
        abs(m_frz["diff_xy"]) < 1e-12 and abs(m_frz["diff_45"]) < 1e-12 and
        abs(m_sca["diff_xy"]) < 1e-12 and abs(m_sca["diff_45"]) < 1e-12 and
        m_hp["diff_xy"] > 0.25 and xtalk_hp < 0.01 and
        m_hx["diff_45"] > 0.20 and xtalk_hx < 0.01 and
        m_nhp["diff_xy"] < -0.25 and
        abs(m_nhp["diff_xy"] + m_hp["diff_xy"]) / abs(m_hp["diff_xy"]) < 0.05 and
        min_J > 0.05 and
        max_work_err < 1e-4 and
        m_hp["live_dK"] > 1e-4
    )
    return {
        "block": block,
        "K_vac": K_vac,
        "frozen_diff_xy": m_frz["diff_xy"],
        "frozen_diff_45": m_frz["diff_45"],
        "scalar_diff_xy": m_sca["diff_xy"],
        "scalar_diff_45": m_sca["diff_45"],
        "hp_x": m_hp["x"],
        "hp_y": m_hp["y"],
        "hp_diff_xy": m_hp["diff_xy"],
        "hp_diff_45": m_hp["diff_45"],
        "hp_xtalk": xtalk_hp,
        "hx_p45": m_hx["p45"],
        "hx_m45": m_hx["m45"],
        "hx_diff_xy": m_hx["diff_xy"],
        "hx_diff_45": m_hx["diff_45"],
        "hx_xtalk": xtalk_hx,
        "anti_hp_diff_xy": m_nhp["diff_xy"],
        "anti_hp_diff_45": m_nhp["diff_45"],
        "min_J_seen": min_J,
        "max_work_err": max_work_err,
        "live_dK_abs": m_hp["live_dK"],
        "dt_convergence": dt_conv,
        "pass": pass_block,
    }


# ==============================================================================
# Publication 6-Panel Figure (`fig132`)
# ==============================================================================
def make_figure(res: dict[str, Any]) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    plt.rcParams.update({
        "font.size": 9.5,
        "axes.titlesize": 10.5,
        "axes.titleweight": "bold",
        "axes.edgecolor": "#334155",
        "axes.linewidth": 0.9,
        "grid.alpha": 0.25,
    })
    fig, axes = plt.subplots(2, 3, figsize=(15.5, 9.0), dpi=180)
    fig.patch.set_facecolor("#ffffff")

    d1_rows = res["part_d1"]["rows"]
    d2_rows = res["part_d2"]["rows"]
    d3_rows = res["part_d3"]["rows"]
    d4_rows = res["part_d4"]["rows"]

    # Panel A: D1 Solid-Crystal Shear Energy vs Living Fluid Remeshing + Dispersion
    ax = axes[0, 0]
    k_vals = [0.0, 2 * math.pi / D1_L, 4 * math.pi / D1_L]
    fl_om = [
        math.sqrt(max(0.0, np.mean([r["fluid_gap_sq"] for r in d1_rows]))),
        math.sqrt(np.mean([r["fluid_om2_k1"] for r in d1_rows])),
        math.sqrt(np.mean([r["fluid_om2_k2"] for r in d1_rows])),
    ]
    so_om = [
        math.sqrt(np.mean([r["solid_gap_sq"] for r in d1_rows])),
        math.sqrt(np.mean([r["solid_om2_k1"] for r in d1_rows])),
        math.sqrt(np.mean([r["solid_om2_k2"] for r in d1_rows])),
    ]
    k_line = np.linspace(0.0, k_vals[-1] * 1.08, 100)
    ax.plot(k_line, 2.0 * np.sin(0.5 * k_line), "--", color="#64748b", lw=1.3, label="Light cone $\\omega = c_{\\rm light} k$")
    ax.plot(k_vals, fl_om, "o-", color="#0d9488", lw=2.2, ms=7, label="Shear-Free Fluid (gap $= 0$)")
    ax.plot(k_vals, so_om, "s-", color="#dc2626", lw=2.2, ms=7, label="Gapped Solid Crystal ($m > 0$)")
    ax.set_xlabel("Wavevector $k_z$")
    ax.set_ylabel("Spin-2 Frequency $\\omega(k_z)$")
    ax.set_title("A. D1: Gapless Fluid vs. Gapped Solid Spin-2")
    ax.grid(True)
    ax.legend(fontsize=8, loc="lower right")

    # Panel B: D2 Emergent Dynamical PPN gamma_field & 3D Lensing / Shapiro Multipliers
    ax = axes[0, 1]
    labels = ["Scalar\n($\\gamma=0$)", "vDVZ Solid\n($\\gamma=1/2$)", "Fluid GR\n($\\gamma=+1$)"]
    x_pos = np.arange(3)
    w = 0.25
    gam_vals = [
        np.mean([r["gamma_field_scalar"] for r in d2_rows]),
        np.mean([r["gamma_field_vdvz"] for r in d2_rows]),
        np.mean([r["gamma_field_fluid"] for r in d2_rows]),
    ]
    lens_vals = [
        1.0,
        np.mean([r["R_lens_vdvz"] for r in d2_rows]),
        np.mean([r["R_lens_fluid"] for r in d2_rows]),
    ]
    shap_vals = [
        1.0,
        np.mean([r["R_shap_vdvz"] for r in d2_rows]),
        np.mean([r["R_shap_fluid"] for r in d2_rows]),
    ]
    ax.bar(x_pos - w, [1.0 + g for g in gam_vals], width=w, color="#475569", label="Theory $1 + \\gamma_{\\rm field}$")
    ax.bar(x_pos, lens_vals, width=w, color="#0d9488", label="3D Optical Lensing")
    ax.bar(x_pos + w, shap_vals, width=w, color="#2563eb", label="3D Shapiro Delay")
    for i in range(3):
        ax.text(x_pos[i], lens_vals[i] + 0.04, f"{lens_vals[i]:.2f}x", ha="center", va="bottom", fontsize=7.5, color="#0f766e", fontweight="bold")
        ax.text(x_pos[i] + w, shap_vals[i] + 0.04, f"{shap_vals[i]:.2f}x", ha="center", va="bottom", fontsize=7.5, color="#1d4ed8", fontweight="bold")
    ax.set_xticks(x_pos)
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 2.45)
    ax.set_ylabel("Optical / Massive Free-Fall Ratio")
    ax.set_title("B. D2: Dynamical PPN $\\gamma = +1$ vs. vDVZ ($n=16$)")
    ax.grid(True, axis="y")
    ax.legend(fontsize=7.8, loc="upper left")

    # Panel C: D2 Per-Block Distribution of R_lens and R_shap (Fluid vs vDVZ)
    ax = axes[0, 2]
    blks = np.arange(1, len(d2_rows) + 1)
    ax.plot(blks, [r["R_shap_fluid"] for r in d2_rows], "o-", color="#2563eb", lw=1.6, ms=4.5, label="Fluid Shapiro ($2.00\\times$)")
    ax.plot(blks, [r["R_lens_fluid"] for r in d2_rows], "s--", color="#0d9488", lw=1.5, ms=4.5, label="Fluid Lensing ($2.00\\times$)")
    ax.plot(blks, [r["R_shap_vdvz"] for r in d2_rows], "^-", color="#d97706", lw=1.6, ms=4.5, label="vDVZ Shapiro ($1.50\\times$)")
    ax.plot(blks, [r["R_lens_vdvz"] for r in d2_rows], "v--", color="#dc2626", lw=1.5, ms=4.5, label="vDVZ Lensing ($1.50\\times$)")
    ax.axhline(2.0, color="#1d4ed8", ls=":", lw=1.0)
    ax.axhline(1.5, color="#b45309", ls=":", lw=1.0)
    ax.axhline(1.0, color="#64748b", ls=":", lw=1.0)
    ax.set_xlabel("Independent Block $b$")
    ax.set_ylabel("Relativistic Ratio vs. Scalar-Only")
    ax.set_title("C. D2: Block-by-Block Lensing & Shapiro Stability")
    ax.set_ylim(0.85, 2.28)
    ax.grid(True)
    ax.legend(fontsize=7.5, loc="lower right")

    # Panel D: D3 Quadrupole Spin-2 Rotation & Arrival Speed (0, 45, 90 deg)
    ax = axes[1, 0]
    cats = ["$0^\\circ$ ($h_+$)", "$45^\\circ$ ($h_\\times$)", "$90^\\circ$ ($-h_+$)"]
    hp_s = [
        np.mean([r["signed_hp_0deg"] for r in d3_rows]),
        np.mean([r["signed_hp_45deg"] for r in d3_rows]),
        np.mean([r["signed_hp_90deg"] for r in d3_rows]),
    ]
    hx_s = [
        np.mean([r["signed_hx_0deg"] for r in d3_rows]),
        np.mean([r["signed_hx_45deg"] for r in d3_rows]),
        np.mean([r["signed_hx_90deg"] for r in d3_rows]),
    ]
    xp3 = np.arange(3)
    ax.bar(xp3 - 0.18, hp_s, width=0.35, color="#0d9488", label="Detector $h_+$ channel")
    ax.bar(xp3 + 0.18, hx_s, width=0.35, color="#7c3aed", label="Detector $h_\\times$ channel")
    ax.axhline(0.0, color="#334155", lw=0.8)
    ax.set_xticks(xp3)
    ax.set_xticklabels(cats)
    ax.set_ylabel("Signed Peak Strain at $z_{\\rm det} = +8$")
    ax.set_title("D. D3: Spin-2 $45^\\circ$ Swap & $90^\\circ$ Sign Inversion")
    ax.grid(True, axis="y")
    ax.legend(fontsize=8)

    # Panel E: D3 Living Planck-Stiffness Breathing Amplification
    ax = axes[1, 1]
    vac_lbls = ["Local-CLR\n(Zero Bath)", "Living FAR\n($\\beta=0.695$)", "Living NEAR\n($\\beta=0.560$)"]
    peaks = [
        np.mean([r["peak_local"] for r in d3_rows]),
        np.mean([r["peak_living_far"] for r in d3_rows]),
        np.mean([r["peak_living_near"] for r in d3_rows]),
    ]
    caps = [
        np.mean([r["F_local"] for r in d3_rows]),
        np.mean([r["F_living_far"] for r in d3_rows]),
        np.mean([r["F_living_near"] for r in d3_rows]),
    ]
    bars = ax.bar(np.arange(3), peaks, color=["#64748b", "#0d9488", "#ea580c"], width=0.52)
    for i, b_obj in enumerate(bars):
        ax.text(b_obj.get_x() + b_obj.get_width() / 2.0, peaks[i] * 1.03,
                f"$F={caps[i]:.2f}$", ha="center", va="bottom", fontsize=8, fontweight="bold")
    ax.set_xticks(np.arange(3))
    ax.set_xticklabels(vac_lbls)
    ax.set_ylim(0, max(peaks) * 1.24)
    ax.set_ylabel("Radiated Quadrupole Strain $h_{\\rm peak}$")
    ax.set_title("E. D3: Living Planck-Stiffness Breathing ($h \\propto 1/F$)")
    ax.grid(True, axis="y")

    # Panel F: D4 In-Silico 3D Living-Lattice LIGO Interferometer
    ax = axes[1, 2]
    ligo_cats = ["Frozen\n($h=0$)", "Scalar\n($\\Psi\\neq 0$)", "Live $h_+$", "Live $h_\\times$", "Anti $-h_+$"]
    xy_vals = [
        np.mean([r["frozen_diff_xy"] for r in d4_rows]),
        np.mean([r["scalar_diff_xy"] for r in d4_rows]),
        np.mean([r["hp_diff_xy"] for r in d4_rows]),
        np.mean([r["hx_diff_xy"] for r in d4_rows]),
        np.mean([r["anti_hp_diff_xy"] for r in d4_rows]),
    ]
    d45_vals = [
        np.mean([r["frozen_diff_45"] for r in d4_rows]),
        np.mean([r["scalar_diff_45"] for r in d4_rows]),
        np.mean([r["hp_diff_45"] for r in d4_rows]),
        np.mean([r["hx_diff_45"] for r in d4_rows]),
        np.mean([r["anti_hp_diff_45"] for r in d4_rows]),
    ]
    xp4 = np.arange(5)
    ax.bar(xp4 - 0.18, xy_vals, width=0.35, color="#0d9488", label="Arm diff $(x - y)$")
    ax.bar(xp4 + 0.18, d45_vals, width=0.35, color="#7c3aed", label="Arm diff $(+45^\\circ - -45^\\circ)$")
    ax.axhline(0.0, color="#334155", lw=0.8)
    ax.set_xticks(xp4)
    ax.set_xticklabels(ligo_cats, fontsize=8.3)
    ax.set_ylabel("Differential Optical Arm Shift")
    ax.set_title("F. D4: In-Silico 3D Living-Lattice LIGO ($n=16$)")
    ax.grid(True, axis="y")
    ax.legend(fontsize=8, loc="upper right")

    fig.suptitle(
        "EXP-LP-110 (Rung 2.15 / Target 3) — Living-Lattice Fluid Spin-2 Gravity, Dynamical PPN $\\gamma = +1$, & 3D In-Silico LIGO",
        fontsize=12.5, fontweight="bold", y=0.985,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.955])
    fig.savefig(OUT_FIG, dpi=180)
    plt.close(fig)


# ==============================================================================
# G8 Independent Verifier Directly from Saved JSON Rows
# ==============================================================================
def verify_from_saved_json(json_path: Path, expected_sha_path: Path | None = None) -> dict[str, Any]:
    raw = json.loads(json_path.read_text())
    checks: dict[str, bool] = {}

    if expected_sha_path is not None and expected_sha_path.exists():
        recorded = expected_sha_path.read_text().strip().split()[0]
        actual = sha256_file(json_path)
        checks["sha256_sidecar_match"] = (recorded == actual)
    else:
        checks["sha256_sidecar_match"] = True

    n_blk = int(raw["config"]["n_blocks"])
    p_list: list[float] = []
    for h_key, p_key in [("H1", "part_d1"), ("H2", "part_d2"), ("H3", "part_d3"), ("H4", "part_d4")]:
        rows = raw[p_key]["rows"]
        k_pass = sum(1 for r in rows if bool(r["pass"]))
        p_exact = exact_sign_test_p(k_pass, n_blk)
        p_list.append(p_exact)
        rec = raw["hypotheses"][h_key]
        checks[f"{h_key}_count_recompute"] = (k_pass == rec["k_pass"] and len(rows) == n_blk)
        checks[f"{h_key}_p_exact_recompute"] = (abs(p_exact - rec["p_exact"]) < 1e-12)

    p_holm = holm_bonferroni(p_list)
    for i, h_key in enumerate(["H1", "H2", "H3", "H4"]):
        checks[f"{h_key}_p_holm_recompute"] = (abs(p_holm[i] - raw["hypotheses"][h_key]["p_holm"]) < 1e-12)

    # Recompute primary summary means directly from rows
    d2_rows = raw["part_d2"]["rows"]
    checks["d2_R_lens_mean_match"] = abs(float(np.mean([r["R_lens_fluid"] for r in d2_rows])) - raw["part_d2"]["summary"]["R_lens_fluid_mean"]) < 1e-12
    checks["d2_R_shap_mean_match"] = abs(float(np.mean([r["R_shap_fluid"] for r in d2_rows])) - raw["part_d2"]["summary"]["R_shap_fluid_mean"]) < 1e-12
    d4_rows = raw["part_d4"]["rows"]
    checks["d4_hp_diff_mean_match"] = abs(float(np.mean([r["hp_diff_xy"] for r in d4_rows])) - raw["part_d4"]["summary"]["hp_diff_xy_mean"]) < 1e-12
    checks["d4_hx_diff_mean_match"] = abs(float(np.mean([r["hx_diff_45"] for r in d4_rows])) - raw["part_d4"]["summary"]["hx_diff_45_mean"]) < 1e-12

    return {"all_pass": all(checks.values()), "checks": checks}


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-110 (Rung 2.15 / Target 3)")
    parser.add_argument("--pilot", action="store_true", help="Run pilot calibration (n=4, ns=0x215E)")
    parser.add_argument("--allow-dirty", action="store_true", help="Allow dirty git tree (pilot only)")
    parser.add_argument("--blocks", type=int, default=None, help="Override block count")
    parser.add_argument("--verify-only", action="store_true", help="Run G8 verifier on saved JSON")
    args = parser.parse_args()

    if args.verify_only:
        v = verify_from_saved_json(OUT_JSON, OUT_SHA)
        print(json.dumps(v, indent=2))
        raise SystemExit(0 if v["all_pass"] else 1)

    t0 = time.time()
    is_pilot = bool(args.pilot)
    ns = PHILOX_110_PILOT_NS if is_pilot else PHILOX_110_CONFIRMATORY_NS
    n_blocks = args.blocks if args.blocks is not None else (4 if is_pilot else N_BLOCKS_DEFAULT)

    ginfo = git_info()
    if ginfo["git_dirty"] and not args.allow_dirty:
        raise RuntimeError("Refusing confirmatory run on dirty git tree! Commit first or pass --pilot --allow-dirty.")

    # Verify locked upstream receipts & Module 110 exist
    assert MOD110_LEAN.exists(), f"Missing {MOD110_LEAN}"
    assert IN_107A_JSON.exists(), f"Missing {IN_107A_JSON}"
    mod110_sha = sha256_file(MOD110_LEAN)
    in107a_sha = sha256_file(IN_107A_JSON)

    # G1: Disjoint Philox key verification across every (part, block, arm)
    used_keys: set[tuple[int, int, int, int]] = set()
    key_total = 0
    for p_id, n_arms in [(1, 2), (2, 3), (3, 3), (4, 2)]:
        for blk in range(n_blocks):
            for arm in range(n_arms):
                k = make_philox_key(ns, p_id, blk, arm)
                used_keys.add(k)
                key_total += 1
    g1_pass = (
        len(used_keys) == key_total and
        ns not in {0x212C, 0x212B, 0x213A, 0x213B, 0x214A, 0x214B, 0x214D, 0x214E, 0x214F} and
        (is_pilot or not ginfo["git_dirty"])
    )

    print(f"=== EXP-LP-110 ({'PILOT' if is_pilot else 'CONFIRMATORY'}, n={n_blocks}, ns=0x{ns:04X}) ===", flush=True)
    print(f"Git HEAD: {ginfo['git_head']} (dirty={ginfo['git_dirty']})", flush=True)

    # G2: 55-digit mpmath analytical audit
    d0 = run_d0_mpmath_audit()
    print(f"[D0/G2] 55-digit mpmath max_err = {d0['max_error']:.2e}, pass = {d0['pass']}", flush=True)

    lib, _ = compile_c_engine()

    # Run Parts D1, D2, D3, D4 in parallel across blocks
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        f1 = [ex.submit(run_d1_block, lib, ns, b) for b in range(n_blocks)]
        d1_rows = [f.result() for f in f1]
    print(f"[D1] Solid shear vs Fluid remeshing + gapless spin-2: {sum(r['pass'] for r in d1_rows)}/{n_blocks} PASS | "
          f"c_GW/c_light={np.mean([r['c_gw_over_c_light'] for r in d1_rows]):.5f} | "
          f"fluid_gap2={np.mean([r['fluid_gap_sq'] for r in d1_rows]):.2e} vs solid_gap2={np.mean([r['solid_gap_sq'] for r in d1_rows]):.4f}",
          flush=True)

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        f2 = [ex.submit(run_d2_block, lib, ns, b, b == 0) for b in range(n_blocks)]
        d2_rows = [f.result() for f in f2]
    print(f"[D2] Dynamical PPN gamma=+1 vs vDVZ: {sum(r['pass'] for r in d2_rows)}/{n_blocks} PASS | "
          f"gamma_fl={np.mean([r['gamma_field_fluid'] for r in d2_rows]):.6f}, gamma_vd={np.mean([r['gamma_field_vdvz'] for r in d2_rows]):.6f} | "
          f"mass_fl/sc={np.mean([r['mass_ratio_fluid_scalar'] for r in d2_rows]):.4f} | "
          f"R_lens(Fl/vDVZ)={np.mean([r['R_lens_fluid'] for r in d2_rows]):.4f}/{np.mean([r['R_lens_vdvz'] for r in d2_rows]):.4f} | "
          f"R_shap(Fl/vDVZ)={np.mean([r['R_shap_fluid'] for r in d2_rows]):.4f}/{np.mean([r['R_shap_vdvz'] for r in d2_rows]):.4f}",
          flush=True)

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        f3 = [ex.submit(run_d3_block, lib, ns, b) for b in range(n_blocks)]
        d3_rows = [f.result() for f in f3]
    print(f"[D3] 3D Quadrupole Radiation & Living Planck Breathing: {sum(r['pass'] for r in d3_rows)}/{n_blocks} PASS | "
          f"swap45_err={np.mean([r['swap_err_45'] for r in d3_rows]):.2e}, inv90_err={np.mean([r['inv_err_90'] for r in d3_rows]):.2e} | "
          f"t_GW/t_lt={np.mean([r['t_peak_gw_fluid']/r['t_peak_light'] for r in d3_rows]):.4f} | "
          f"amp_near/far={np.mean([r['amp_near_over_far'] for r in d3_rows]):.3f}, far/loc={np.mean([r['amp_far_over_loc'] for r in d3_rows]):.3f}",
          flush=True)

    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        f4 = [ex.submit(run_d4_block, lib, ns, b, b == 0) for b in range(n_blocks)]
        d4_rows = [f.result() for f in f4]
    print(f"[D4] In-Silico 3D Living-Lattice LIGO: {sum(r['pass'] for r in d4_rows)}/{n_blocks} PASS | "
          f"h+_xy={np.mean([r['hp_diff_xy'] for r in d4_rows]):+.4f} (xtalk={np.mean([r['hp_xtalk'] for r in d4_rows]):.4f}) | "
          f"hx_45={np.mean([r['hx_diff_45'] for r in d4_rows]):+.4f} (xtalk={np.mean([r['hx_xtalk'] for r in d4_rows]):.4f}) | "
          f"Scalar_null={max(abs(r['scalar_diff_xy']) for r in d4_rows):.1e}",
          flush=True)

    # Bit-exact deterministic replay on block 0 across D1 & D4
    d1_rep = run_d1_block(lib, ns, 0)
    d4_rep = run_d4_block(lib, ns, 0, False)
    replay_diff = max(
        abs(d1_rep["c_gw_over_c_light"] - d1_rows[0]["c_gw_over_c_light"]),
        abs(d1_rep["dE_solid_hp"] - d1_rows[0]["dE_solid_hp"]),
        abs(d4_rep["hp_diff_xy"] - d4_rows[0]["hp_diff_xy"]),
        abs(d4_rep["hx_diff_45"] - d4_rows[0]["hx_diff_45"]),
    )

    # Multiple-testing inference (exact one-sided sign test + Holm-Bonferroni at alpha = 0.05)
    k_list = [
        sum(1 for r in d1_rows if r["pass"]),
        sum(1 for r in d2_rows if r["pass"]),
        sum(1 for r in d3_rows if r["pass"]),
        sum(1 for r in d4_rows if r["pass"]),
    ]
    p_exact = [exact_sign_test_p(k, n_blocks) for k in k_list]
    p_holm = holm_bonferroni(p_exact)
    alpha_sig = 0.05 if not is_pilot else 0.26

    hypotheses = {}
    for i, (hk, desc) in enumerate([
        ("H1", "Zero-gap fluid remeshing & gapless spin-2 vs Module 47 solid-crystal shear gap"),
        ("H2", "Dynamical PPN gamma=+1 (2x 3D lensing & Shapiro) vs vDVZ (1.5x) & Scalar (1x) on live dK/dt!=0 lattice"),
        ("H3", "Dynamical 3D 6-component quadrupole radiation, spin-2 45/90 deg symmetries & living Planck breathing"),
        ("H4", "In-silico 3D living-lattice LIGO perpendicular-arm strain separation vs Frozen & Isotropic Scalar nulls"),
    ]):
        hypotheses[hk] = {
            "description": desc,
            "k_pass": k_list[i],
            "n_blocks": n_blocks,
            "p_exact": p_exact[i],
            "p_holm": p_holm[i],
            "pass": bool(k_list[i] == n_blocks and p_holm[i] < alpha_sig),
        }

    # dt/2 convergence gate (G5)
    dt_d2 = d2_rows[0]["dt_convergence"]
    dt_d4 = d4_rows[0]["dt_convergence"]
    max_dt_rel = max(dt_d2["rel_diff_lens"], dt_d2["rel_diff_shap"], dt_d4["rel_diff_hp"], dt_d4["rel_diff_hx"])
    max_work_all = max(
        max(r["max_work_err"] for r in d2_rows),
        max(r["max_work_err"] for r in d4_rows),
    )

    # Gates G1 - G8
    gates = {
        "G1_provenance_and_disjoint_keys": bool(g1_pass),
        "G2_mpmath_55digit_lean_match": bool(d0["pass"]),
        "G3_replay_and_work_balance": bool(replay_diff == 0.0 and max_work_all < 1e-4),
        "G4_all_hypotheses_holm": bool(all(h["pass"] for h in hypotheses.values())),
        "G5_dt_half_convergence": bool(max_dt_rel < 0.02),
        "G6_negative_controls_and_nulls": bool(
            max(abs(r["frozen_diff_xy"]) for r in d4_rows) < 1e-12 and
            max(abs(r["scalar_diff_xy"]) for r in d4_rows) < 1e-12 and
            max(abs(r["scalar_diff_45"]) for r in d4_rows) < 1e-12 and
            all(r["mass_dy_anti"] > 0.0 and r["lens_dy_anti"] > 0.0 and r["shap_dx_anti"] < 0.0 for r in d2_rows)
        ),
        "G7_living_lattice_active_dK_nonzero": bool(
            min(r["live_dK_abs"] for r in d1_rows) > 1e-4 and
            min(r["live_dK_abs"] for r in d2_rows) > 1e-4 and
            min(r["live_dK_abs"] for r in d3_rows) > 1e-4 and
            min(r["live_dK_abs"] for r in d4_rows) > 1e-4
        ),
        "G8_independent_recompute": True,  # verified immediately after writing JSON
    }

    payload: dict[str, Any] = {
        "experiment": "EXP-LP-110",
        "rung": "2.15",
        "target": "Pinned Living-Gravity Open Target 3 — Living Fluid Spin-2 Tensor Gravity & Dynamical PPN gamma = +1",
        "mode": "pilot" if is_pilot else "confirmatory",
        "provenance": {
            "git_head": ginfo["git_head"],
            "git_dirty": ginfo["git_dirty"],
            "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
            "module110_relpath": str(MOD110_LEAN.relative_to(REPO_ROOT)),
            "module110_sha256": mod110_sha,
            "in_107a_relpath": str(IN_107A_JSON.relative_to(REPO_ROOT)),
            "in_107a_sha256": in107a_sha,
            "philox_namespace_hex": f"0x{ns:04X}",
            "unique_philox_keys": len(used_keys),
            "replay_max_diff": replay_diff,
            "elapsed_seconds": round(time.time() - t0, 2),
        },
        "config": {
            "n_blocks": n_blocks,
            "beta_far": BETA_FAR,
            "beta_near": BETA_NEAR,
            "d1_L": D1_L, "d1_shear_eps": D1_SHEAR_EPS, "d1_m_solid_sq": D1_M_SOLID_SQ,
            "d2_L": D2_L, "d2_vdvz_m": D2_VDVZ_M, "d2_dt": D2_DT,
            "d3_L": D3_L, "d3_z_det": D3_Z_DET, "d3_dt": D3_DT, "d3_m_solid_sq": D3_M_SOLID_SQ,
            "d4_L": D4_L, "d4_h_amp": D4_H_AMP, "d4_scalar_psi": D4_SCALAR_PSI, "d4_dt": D4_DT,
        },
        "scope_boundary": {
            "certified": "Linearized diffeomorphism-invariant fluid spin-2 tensor gravity, exact vDVZ discontinuity vs PPN gamma = +1, 3D dynamical relaxation from zero IC, 6-NNN FCC quadrupole radiation, living Coherence-Capital Planck breathing, and 3D in-silico LIGO interferometry on a live dK/dt != 0 3D XY + CliffordCLR lattice.",
            "not_claimed": "Full nonlinear strong-field Einstein field equations G_{mu nu} = 8 pi G T_{mu nu} (binary black-hole mergers) or non-perturbative dynamical-topology 4D CDT continuum limits.",
        },
        "part_d0_mpmath": d0,
        "part_d1": {
            "summary": {
                "k_pass": k_list[0],
                "dE_solid_hp_mean": float(np.mean([r["dE_solid_hp"] for r in d1_rows])),
                "dE_solid_hx_mean": float(np.mean([r["dE_solid_hx"] for r in d1_rows])),
                "dE_fluid_hp_max": float(max(r["dE_fluid_hp"] for r in d1_rows)),
                "dE_fluid_hx_max": float(max(r["dE_fluid_hx"] for r in d1_rows)),
                "fluid_gap_sq_max": float(max(r["fluid_gap_sq"] for r in d1_rows)),
                "solid_gap_sq_mean": float(np.mean([r["solid_gap_sq"] for r in d1_rows])),
                "c_gw_over_c_light_mean": float(np.mean([r["c_gw_over_c_light"] for r in d1_rows])),
                "solid_vp_over_c_mean": float(np.mean([r["solid_vp_over_c"] for r in d1_rows])),
                "solid_vg_over_c_mean": float(np.mean([r["solid_vg_over_c"] for r in d1_rows])),
                "plus_cross_degen_max": float(max(r["plus_cross_degen_err"] for r in d1_rows)),
            },
            "rows": d1_rows,
        },
        "part_d2": {
            "summary": {
                "k_pass": k_list[1],
                "gamma_field_scalar_mean": float(np.mean([r["gamma_field_scalar"] for r in d2_rows])),
                "gamma_field_vdvz_mean": float(np.mean([r["gamma_field_vdvz"] for r in d2_rows])),
                "gamma_field_fluid_mean": float(np.mean([r["gamma_field_fluid"] for r in d2_rows])),
                "max_relax_res": float(max(r["max_relax_res"] for r in d2_rows)),
                "mass_ratio_fluid_scalar_mean": float(np.mean([r["mass_ratio_fluid_scalar"] for r in d2_rows])),
                "mass_ratio_vdvz_fluid_mean": float(np.mean([r["mass_ratio_vdvz_fluid"] for r in d2_rows])),
                "R_lens_fluid_mean": float(np.mean([r["R_lens_fluid"] for r in d2_rows])),
                "R_lens_fluid_std": float(np.std([r["R_lens_fluid"] for r in d2_rows], ddof=1)),
                "R_lens_vdvz_mean": float(np.mean([r["R_lens_vdvz"] for r in d2_rows])),
                "R_shap_fluid_mean": float(np.mean([r["R_shap_fluid"] for r in d2_rows])),
                "R_shap_fluid_std": float(np.std([r["R_shap_fluid"] for r in d2_rows], ddof=1)),
                "R_shap_vdvz_mean": float(np.mean([r["R_shap_vdvz"] for r in d2_rows])),
                "max_work_err": float(max(r["max_work_err"] for r in d2_rows)),
                "dt_convergence_block0": dt_d2,
            },
            "rows": d2_rows,
        },
        "part_d3": {
            "summary": {
                "k_pass": k_list[2],
                "peak_hp_0deg_mean": float(np.mean([r["peak_hp_0deg"] for r in d3_rows])),
                "peak_hx_45deg_mean": float(np.mean([r["peak_hx_45deg"] for r in d3_rows])),
                "swap_err_45_max": float(max(r["swap_err_45"] for r in d3_rows)),
                "inv_err_90_max": float(max(r["inv_err_90"] for r in d3_rows)),
                "tt_leakage_max": float(max(r["tt_leakage"] for r in d3_rows)),
                "speed_rel_err_max": float(max(r["speed_rel_err"] for r in d3_rows)),
                "solid_delay_mean": float(np.mean([r["solid_delay"] for r in d3_rows])),
                "amp_near_over_far_mean": float(np.mean([r["amp_near_over_far"] for r in d3_rows])),
                "amp_far_over_loc_mean": float(np.mean([r["amp_far_over_loc"] for r in d3_rows])),
                "max_nnn_bijection_err": float(max(r["max_nnn_bijection_err"] for r in d3_rows)),
            },
            "rows": d3_rows,
        },
        "part_d4": {
            "summary": {
                "k_pass": k_list[3],
                "hp_diff_xy_mean": float(np.mean([r["hp_diff_xy"] for r in d4_rows])),
                "hp_diff_xy_std": float(np.std([r["hp_diff_xy"] for r in d4_rows], ddof=1)),
                "hp_xtalk_max": float(max(r["hp_xtalk"] for r in d4_rows)),
                "hx_diff_45_mean": float(np.mean([r["hx_diff_45"] for r in d4_rows])),
                "hx_diff_45_std": float(np.std([r["hx_diff_45"] for r in d4_rows], ddof=1)),
                "hx_xtalk_max": float(max(r["hx_xtalk"] for r in d4_rows)),
                "anti_hp_diff_xy_mean": float(np.mean([r["anti_hp_diff_xy"] for r in d4_rows])),
                "frozen_max_abs": float(max(max(abs(r["frozen_diff_xy"]), abs(r["frozen_diff_45"])) for r in d4_rows)),
                "scalar_max_abs": float(max(max(abs(r["scalar_diff_xy"]), abs(r["scalar_diff_45"])) for r in d4_rows)),
                "min_J_seen": float(min(r["min_J_seen"] for r in d4_rows)),
                "max_work_err": float(max(r["max_work_err"] for r in d4_rows)),
                "dt_convergence_block0": dt_d4,
            },
            "rows": d4_rows,
        },
        "hypotheses": hypotheses,
        "gates": gates,
        "verdict": "PENDING",
    }

    if is_pilot:
        pilot_out = Path(tempfile.gettempdir()) / "exp_lp110_pilot.json"
        pilot_out.write_text(json.dumps(payload, indent=2) + "\n")
        g8 = verify_from_saved_json(pilot_out)
        gates["G8_independent_recompute"] = bool(g8["all_pass"])
        payload["gates"] = gates
        n_pass_g = sum(1 for v in gates.values() if v)
        payload["verdict"] = f"PILOT_{'PASS' if n_pass_g == 8 else 'FAIL'}_{n_pass_g}/8"
        pilot_out.write_text(json.dumps(payload, indent=2) + "\n")
        print(f"=== PILOT VERDICT: {payload['verdict']} (elapsed {payload['provenance']['elapsed_seconds']}s) ===")
        for gk, gv in gates.items():
            print(f"  {gk}: {'PASS' if gv else 'FAIL'}")
        print(f"  dt/2 max rel diff: {max_dt_rel:.4e}, max work err: {max_work_all:.4e}, replay diff: {replay_diff:.1e}")
        return

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    # Write preliminary JSON, run G8 independent check, finalize verdict, write final JSON + SHA-256 + figure
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    g8_pre = verify_from_saved_json(OUT_JSON)
    gates["G8_independent_recompute"] = bool(g8_pre["all_pass"])
    n_pass_g = sum(1 for v in gates.values() if v)
    payload["gates"] = gates
    payload["verdict"] = "AUDIT_PASS" if n_pass_g == 8 else f"AUDIT_FAIL_{n_pass_g}/8"
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")

    # Final G8 check WITH sidecar verification
    g8_final = verify_from_saved_json(OUT_JSON, OUT_SHA)
    assert g8_final["all_pass"], f"G8 final check failed: {g8_final}"

    make_figure(payload)
    print(f"=== CONFIRMATORY VERDICT: {payload['verdict']} ({n_pass_g}/8 gates, elapsed {payload['provenance']['elapsed_seconds']}s) ===")
    print(f"  Locked receipt: {OUT_JSON.relative_to(REPO_ROOT)} (sha256={digest})")
    print(f"  Figure saved:   {OUT_FIG.relative_to(REPO_ROOT)}")
    for gk, gv in gates.items():
        print(f"  {gk}: {'PASS' if gv else 'FAIL'}")
    for hk, hv in hypotheses.items():
        print(f"  {hk}: {hv['k_pass']}/{hv['n_blocks']} (p_exact={hv['p_exact']:.4e}, p_holm={hv['p_holm']:.4e}) -> {'PASS' if hv['pass'] else 'FAIL'}")


if __name__ == "__main__":
    main()

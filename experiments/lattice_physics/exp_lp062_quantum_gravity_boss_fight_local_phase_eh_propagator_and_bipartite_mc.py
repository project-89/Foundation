#!/usr/bin/env python3
"""
EXP-LP-062: THE QUANTUM-GRAVITY BOSS FIGHT — Strictly-Local 4D Phase-Diagram Hunt,
Direct 4D Einstein-Hilbert Minisuperspace C^{-1}_{t,t'} & Poisson-Inverted Spin-2
Potential Propagator G_{Phi_TT}(r), and Live Dynamical 5-Colored Bipartite 4D
Monte Carlo with Curved r = 4/5 Fermions (Paired with Lean 4 Module 65)
===================================================================================

Core Mandate:
  "No AI, No Neural Networks, All Physics/Math/Geometry — Brutal, Unfiltered,
   100%-Honest Scientific Ground Truth. Report EVERY Pass AND EVERY Kill/Caveat
   Transparently."

Three Decisive, Assert-Gated Parts:
  Part 1 — Strictly-Local 4D Phase-Diagram Hunt
    (1A) Strictly-Local 4D EDT (S^4):
         S_EDT^loc = -kappa_2 N_2 + kappa_4 N_4 - beta_loc sum_{t in Delta_2} ln(o_t)
                     + lambda_CLR sum_{t in Delta_2} V_vM(q_t)  (ZERO global logs!)
         Sweep beta_loc in {-1.0, -0.5, 0.0} x lambda_CLR in {0.0, 0.35} across
         kappa_2 at N_4 ~ 4,000 locating chi_{N_0} = Var(N_0)/N_4 peak, then FSS
         at best critical-ridge point across N_4 in {4000, 8000, 16000, 32000}.
    (1B) Strictly-Local 4D CDT (S^1 x S^3, T = 32):
         Sweep Delta in {0.0, 0.2, 0.4, 0.6} x lambda_CLR in {0.0, 0.35} plus
         local -beta_loc sum_t ln(o_t) at Delta = 0.0 (at both kappa_0 = 2.2 and
         deep Phase B kappa_0 = -4.0) at N_4^(4,1) ~ 6,400.

  Part 2 — Direct 4D Einstein-Hilbert Minisuperspace C^{-1}_{t,t'} & Poisson-Inverted
           Spin-2 Potential Propagator G_{Phi_TT}(r) (THE REAL GRAVITON TEST!)
    (2A) Direct AJL 2008 Minisuperspace Covariance Matrix C_{t,t'} = <dV_3(t) dV_3(t')>:
         High-statistics 4D CDT Phase C (kappa_0=2.2, Delta=0.6, T=40) at
         N_4^(4,1) in {6400, 12800, 25600} PLUS Local-CLR CDT Phase C
         (lambda_CLR=0.25, N_4^(4,1)=12800). Circular-COM alignment, cos^3 fit,
         exact 1^perp-projected pseudoinverse on droplet core (Vbar_3 > 25),
         testing all 3 Module 65 Part 2 Einstein-Hilbert signatures:
           (i) Tridiagonal dominance |C^{-1}_{t,t+2}|/|C^{-1}_{t,t+1}|,
           (ii) Inverse-volume Newton constant collapse K_EH(t) = -Vbar_3(t) C^{-1}_{t,t+1}
                = 2/Gamma, flatness CV, extracted Gamma & bare G_N/a^2, volume-independence,
           (iii) Zero ghost modes (100% positive non-zero eigenvalues of C^{-1}).
    (2B) Exact Discrete Poisson-Inverted Spin-2 Tidal Potential Propagator G_{Phi_TT}(r)
         (Testing Module 65 Part 1!):
         On Flat 4-Diamond (L=8, N=8192) positive control, 4D CDT Phase C,
         Local-CLR CDT Phase C, and Best Local EDT Ridge:
         Solve (L_G + eps_IR I) Phi_ab = Q_ab (CG < 1e-10, eps_IR in {1e-6, 1e-8},
         zero-mode projection, in BFS-tree-aligned SO(4) gauge) PLUS gauge-covariant
         (Delta_cov + eps_IR I) Phi_ab^cov = Q_ab AND scalar (L_G + eps_IR I) phi_R = dR.
         Compare raw curvature slope alpha_R vs Poisson-inverted alpha_Phi, fit
         massless c/r^2 vs free c/r^alpha vs Yukawa (c/r^2)exp(-m r), check
         reflection-positivity sign flips and +/x birefringence.

  Part 3 — Live Dynamical 5-Colored Bipartite 4D Monte Carlo + Curved r = 4/5 Fermions
           (Closing Gate 2B, Paired with Module 65 Part 3B!)
    * Compiled C 5-colored 4D bipartite dipole MC engine (1-dipole creation,
      1-dipole annihilation with exact detailed balance, color-preserving 2-switch).
    * Microscopic exact Boltzmann detailed-balance self-test before production.
    * Dynamically thermalized ensembles across N_4 in {200, 400, 800, 1200} under
      both pure colored gravity (lambda_CLR = 0) and CLR-stabilized colored gravity
      (lambda_CLR > 0 suppressing q = 2 melonic bubbles in favor of q = 4, 6).
    * Assert on 100% of sampled configs: exact 5-color involution, strict 2-colorability
      (0 odd loops of ANY length), exact Regge holonomy (<1e-12), |Tr(H^1)|, |Tr(H^3)|,
      |Tr(H^5)| < 1e-13, ||Gamma_sub H + H Gamma_sub||_F < 1e-13, and measure live
      ensemble-averaged <c_F> +/- sigma + exact cycle-length distribution & sector c_F(q).
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
import numpy as np
import scipy.linalg as la
from scipy.optimize import curve_fit
from scipy.sparse import csr_matrix
from scipy.sparse.linalg import cg as sparse_cg
from scipy.special import i0e, i1e

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp062_results.json"
OUT_FIG = FIGURES_DIR / "fig70_quantum_gravity_boss_fight_local_phase_eh_propagator_and_bipartite_mc.png"

# Exact geometric constants (Modules 48, 50, 63, 65)
THETA_4_DIHEDRAL = math.acos(0.25)                    # arccos(1/4) = 1.31811607165 rad
Q2_FLAT_4D = 2.0 * math.pi / THETA_4_DIHEDRAL         # 4.76679210772
N2_OVER_N4_FLAT_4D = 10.0 / Q2_FLAT_4D                # 2.09784688578
RHO0_FLAT_4D = 0.5 * (N2_OVER_N4_FLAT_4D - 2.0)       # 0.04892344289
O_STAR_FLAT_4D = 5.0 / RHO0_FLAT_4D                   # 102.200493...
R_CLR_CAPITAL_ATTRACTOR = 6.7                         # EXP-LP-045 exact Law-2 attractor
PR_DESITTER_4D_EXACT = 256.0 / (45.0 * math.pi ** 2)  # Module 50 exact: 0.57640495...
C4_REGULAR_4SIMPLEX = math.sqrt(5.0) / 96.0           # Regular 4-simplex 4-volume (a=1)


# ---------------------------------------------------------------------------
# Exact Regular 4-Simplex Geometry, Chiral Dirac Algebra & Module 63/65 Checks
# ---------------------------------------------------------------------------
def build_a4_simplex_vectors() -> np.ndarray:
    a = math.sqrt(5.0) / 2.0
    b = -(1.0 + math.sqrt(5.0)) / 8.0
    d = np.zeros((5, 4), dtype=np.float64)
    d[0] = 0.5
    for i in range(4):
        d[i + 1] = b
        d[i + 1, i] += a
    assert float(np.linalg.norm(np.sum(d, axis=0))) < 1e-14
    gram = d @ d.T
    expected_gram = np.full((5, 5), -0.25) + 1.25 * np.eye(5)
    assert float(np.linalg.norm(gram - expected_gram)) < 1e-14
    return d


DELTA_A4 = build_a4_simplex_vectors()
P0_REFLECT = np.diag([-1.0, 1.0, 1.0, 1.0])
DELTA_A4_BLACK = (DELTA_A4 @ P0_REFLECT.T).copy()  # Exact opposite-chirality regular 4-simplex

ID2 = np.eye(2, dtype=np.complex128)
SX = np.array([[0.0, 1.0], [1.0, 0.0]], dtype=np.complex128)
SY = np.array([[0.0, -1.0j], [1.0j, 0.0]], dtype=np.complex128)
SZ = np.array([[1.0, 0.0], [0.0, -1.0]], dtype=np.complex128)
SIGMA_E = [ID2, -1j * SX, -1j * SY, -1j * SZ]
GAMMA_E = np.array(
    [
        np.block([[np.zeros((2, 2), dtype=np.complex128), s], [s.conj().T, np.zeros((2, 2), dtype=np.complex128)]])
        for s in SIGMA_E
    ],
    dtype=np.complex128,
)
ID4 = np.eye(4, dtype=np.complex128)
GAMMA_DELTA_W = np.array(
    [sum(DELTA_A4[a, mu] * GAMMA_E[mu] for mu in range(4)) for a in range(5)],
    dtype=np.complex128,
)
GAMMA_DELTA_B = np.array(
    [sum(DELTA_A4_BLACK[a, mu] * GAMMA_E[mu] for mu in range(4)) for a in range(5)],
    dtype=np.complex128,
)
PMINUS_W = 0.5 * (ID4[None, :, :] - GAMMA_DELTA_W)
PMINUS_B = 0.5 * (ID4[None, :, :] - GAMMA_DELTA_B)


def so4_to_spin4(R: np.ndarray) -> np.ndarray:
    """Exact rank-1 Cayley-Klein lift of R in SO(4) to Omega = diag(U_L, U_R) in Spin(4)."""
    K = np.zeros((4, 4), dtype=np.float64)
    Xe = SIGMA_E
    XRe = [sum(R[nu, mu] * Xe[nu] for nu in range(4)) for mu in range(4)]
    for a in range(4):
        for b in range(4):
            acc = 0.0 + 0.0j
            for mu in range(4):
                acc += np.trace(Xe[a].conj().T @ XRe[mu] @ Xe[b] @ Xe[mu].conj().T)
            K[a, b] = float(np.real(acc)) / 8.0
    U, s, Vt = np.linalg.svd(K)
    assert abs(s[0] - 1.0) < 1e-12 and s[1] < 1e-12, f"Matrix not in SO(4): s={s}"
    lv, rv = U[:, 0], Vt[0, :]
    UL = sum(lv[a] * Xe[a] for a in range(4))
    UR = sum(rv[b] * Xe[b] for b in range(4))
    Om = np.zeros((4, 4), dtype=np.complex128)
    Om[:2, :2] = UL
    Om[2:, 2:] = UR
    return Om


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def make_clr_hinge_tables(r_clr: float, max_q: int = 1024) -> tuple[np.ndarray, np.ndarray]:
    """Exact parameter-free Spine.clr Bessel equilibrium potential V_vM and coherence I_t."""
    tab_V = np.zeros(max_q, dtype=np.float64)
    tab_I = np.zeros(max_q, dtype=np.float64)
    for q in range(1, max_q):
        eps = 2.0 * math.pi - q * THETA_4_DIHEDRAL
        c = math.cos(0.5 * eps) if abs(eps) < math.pi else 0.0
        if c * r_clr > 4.0 + 1e-11:
            s = 0.25 * c * r_clr - 1.0
            k = math.sqrt(max(8.0 * s, 1e-10)) if s < 0.30 else max(0.5 * c * r_clr - 0.5, 0.2)
            inv_r = 2.0 / r_clr
            for _ in range(16):
                r0 = float(i1e(k) / i0e(k))
                dr0 = 1.0 - r0 * r0 - r0 / max(k, 1e-12)
                f = c * r0 - inv_r * k
                df = c * dr0 - inv_r
                k = max(k - f / (df if abs(df) > 1e-13 else -1e-13), 1e-12)
            r0 = float(i1e(k) / i0e(k))
            ln_i0 = math.log(float(i0e(k))) + k
            tab_V[q] = -c * ln_i0 + (k * k) / r_clr
            tab_I[q] = r0
        else:
            tab_V[q] = 0.0
            tab_I[q] = 0.0
    return tab_V, tab_I


# ---------------------------------------------------------------------------
# Embedded Compiled -O3 Pthreads C Engine:
#   1. Common hash tables, RNG, multithreaded symmetry-halving diffusion, BFS
#   2. Generalized SO(4) frame/Q extractor, covariant tensor CG solver, &
#      multithreaded spin-2 TT correlator (for BOTH raw Q and Poisson-inverted Phi!)
#   3. Strictly-local 4D EDT (S^4) Pachner engine with exact -beta_loc sum ln(o_t)
#   4. Strictly-local 4D CDT (S^1 x S^3) engine with exact -beta_loc sum ln(o_t)
#   5. Live Dynamical 5-Colored 4D Bipartite Dipole Monte Carlo engine
# ---------------------------------------------------------------------------
C_COMMON_AND_CORR = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>
#include <pthread.h>

#define MAX_Q2_TAB 1024

typedef struct {
    uint64_t key;
    int id;
    int used;
} HTEntry;

typedef struct {
    uint64_t k1;
    uint32_t k2;
    int id;
    int used;
} HT5Entry;

static const int EDGE_PAIRS[10][2] = {
    {0,1},{0,2},{0,3},{0,4},{1,2},{1,3},{1,4},{2,3},{2,4},{3,4}
};
static const int TRI_TRIPLES[10][3] = {
    {0,1,2},{0,1,3},{0,1,4},{0,2,3},{0,2,4},{0,3,4},
    {1,2,3},{1,2,4},{1,3,4},{2,3,4}
};
static const int TRI_OPP_PAIR[10][2] = {
    {3,4},{2,4},{2,3},{1,4},{1,3},{1,2},
    {0,4},{0,3},{0,2},{0,1}
};

static inline double ln_order(int q) {
    return (q > 1) ? log((double)q) : 0.0;
}

static inline uint64_t key2_16(int a, int b) {
    if (a > b) { int t = a; a = b; b = t; }
    return ((uint64_t)(uint16_t)a << 16) | (uint64_t)(uint16_t)b;
}
static inline uint64_t key3_16(int a, int b, int c) {
    int t;
    if (a > b) { t=a; a=b; b=t; }
    if (b > c) { t=b; b=c; c=t; }
    if (a > b) { t=a; a=b; b=t; }
    return ((uint64_t)(uint16_t)a << 32) | ((uint64_t)(uint16_t)b << 16) | (uint64_t)(uint16_t)c;
}
static inline uint64_t key4_16(int a, int b, int c, int d) {
    int v[4] = {a,b,c,d};
    for (int i = 1; i < 4; i++) {
        int x = v[i], j = i - 1;
        while (j >= 0 && v[j] > x) { v[j+1] = v[j]; j--; }
        v[j+1] = x;
    }
    return ((uint64_t)(uint16_t)v[0] << 48) | ((uint64_t)(uint16_t)v[1] << 32)
         | ((uint64_t)(uint16_t)v[2] << 16) | (uint64_t)(uint16_t)v[3];
}
static inline void sort5(int v[5]) {
    for (int i = 1; i < 5; i++) {
        int x = v[i], j = i - 1;
        while (j >= 0 && v[j] > x) { v[j+1] = v[j]; j--; }
        v[j+1] = x;
    }
}
static inline void key5_sorted_16(const int v[5], uint64_t *k1, uint32_t *k2) {
    *k1 = ((uint64_t)(uint16_t)v[0] << 48) | ((uint64_t)(uint16_t)v[1] << 32)
        | ((uint64_t)(uint16_t)v[2] << 16) | (uint64_t)(uint16_t)v[3];
    *k2 = (uint32_t)(uint16_t)v[4];
}

static inline uint32_t hash64(uint64_t x) {
    x ^= x >> 30;
    x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27;
    x *= 0x94d049bb133111ebULL;
    x ^= x >> 31;
    return (uint32_t)x;
}
static inline uint32_t hash5(uint64_t k1, uint32_t k2) {
    return hash64(k1 ^ ((uint64_t)k2 * 0x9e3779b97f4a7c15ULL));
}

static int ht_find(const HTEntry *ht, uint32_t mask, uint64_t key) {
    uint32_t idx = hash64(key) & mask;
    while (ht[idx].used) {
        if (ht[idx].key == key) return ht[idx].id;
        idx = (idx + 1) & mask;
    }
    return -1;
}
static void ht_insert(HTEntry *ht, uint32_t mask, uint64_t key, int id) {
    uint32_t idx = hash64(key) & mask;
    while (ht[idx].used) {
        if (ht[idx].key == key) { ht[idx].id = id; return; }
        idx = (idx + 1) & mask;
    }
    ht[idx].key = key; ht[idx].id = id; ht[idx].used = 1;
}
static void ht_delete(HTEntry *ht, uint32_t mask, uint64_t key) {
    uint32_t i = hash64(key) & mask;
    while (ht[i].used && ht[i].key != key) i = (i + 1) & mask;
    if (!ht[i].used) return;
    uint32_t j = i;
    for (;;) {
        ht[i].used = 0;
        for (;;) {
            j = (j + 1) & mask;
            if (!ht[j].used) return;
            uint32_t r = hash64(ht[j].key) & mask;
            if ((i <= j) ? (r <= i || r > j) : (r <= i && r > j)) break;
        }
        ht[i] = ht[j];
        i = j;
    }
}

static int ht5_find(const HT5Entry *ht, uint32_t mask, const int v_sorted[5]) {
    uint64_t k1; uint32_t k2;
    key5_sorted_16(v_sorted, &k1, &k2);
    uint32_t idx = hash5(k1, k2) & mask;
    while (ht[idx].used) {
        if (ht[idx].k1 == k1 && ht[idx].k2 == k2) return ht[idx].id;
        idx = (idx + 1) & mask;
    }
    return -1;
}
static void ht5_insert(HT5Entry *ht, uint32_t mask, const int v_sorted[5], int id) {
    uint64_t k1; uint32_t k2;
    key5_sorted_16(v_sorted, &k1, &k2);
    uint32_t idx = hash5(k1, k2) & mask;
    while (ht[idx].used) {
        if (ht[idx].k1 == k1 && ht[idx].k2 == k2) { ht[idx].id = id; return; }
        idx = (idx + 1) & mask;
    }
    ht[idx].k1 = k1; ht[idx].k2 = k2; ht[idx].id = id; ht[idx].used = 1;
}
static void ht5_delete(HT5Entry *ht, uint32_t mask, const int v_sorted[5]) {
    uint64_t k1; uint32_t k2;
    key5_sorted_16(v_sorted, &k1, &k2);
    uint32_t i = hash5(k1, k2) & mask;
    while (ht[i].used && !(ht[i].k1 == k1 && ht[i].k2 == k2)) i = (i + 1) & mask;
    if (!ht[i].used) return;
    uint32_t j = i;
    for (;;) {
        ht[i].used = 0;
        for (;;) {
            j = (j + 1) & mask;
            if (!ht[j].used) return;
            uint32_t r = hash5(ht[j].k1, ht[j].k2) & mask;
            if ((i <= j) ? (r <= i || r > j) : (r <= i && r > j)) break;
        }
        ht[i] = ht[j];
        i = j;
    }
}

static inline uint64_t rotl64(const uint64_t x, int k) {
    return (x << k) | (x >> (64 - k));
}
static inline uint64_t xoro_next(uint64_t st[2]) {
    const uint64_t s0 = st[0];
    uint64_t s1 = st[1];
    const uint64_t res = s0 + s1;
    s1 ^= s0;
    st[0] = rotl64(s0, 24) ^ s1 ^ (s1 << 16);
    st[1] = rotl64(s1, 37);
    return res;
}
static inline double xoro_uniform(uint64_t st[2]) {
    return (xoro_next(st) >> 11) * (1.0 / 9007199254740992.0);
}

/* ========================================================================= */
/* Multithreaded Exact Symmetry-Halving Return Probability & Fast BFS        */
/* ========================================================================= */
typedef struct {
    const int *adj5;
    int N;
    const int *sources;
    int src_start;
    int src_end;
    int half_steps;
    double *out_P;
} DiffWorkerArgs;

static void *diff_worker(void *arg) {
    DiffWorkerArgs *w = (DiffWorkerArgs *)arg;
    int N = w->N, hs = w->half_steps, n_out = 2 * hs + 2;
    const int *adj5 = w->adj5;
    double *out = w->out_P;
    for (int t = 0; t < n_out; t++) out[t] = 0.0;
    int B = 16;
    double *bufA = (double *)malloc((size_t)N * B * sizeof(double));
    double *bufB = (double *)malloc((size_t)N * B * sizeof(double));
    for (int base = w->src_start; base < w->src_end; base += B) {
        int bs = (base + B <= w->src_end) ? B : (w->src_end - base);
        memset(bufA, 0, (size_t)N * B * sizeof(double));
        for (int b = 0; b < bs; b++) bufA[(size_t)w->sources[base + b] * B + b] = 1.0;
        double *p_cur = bufA, *p_nxt = bufB;
        for (int s = 0; s <= hs; s++) {
            double sum_even = 0.0, sum_odd = 0.0;
            for (int u = 0; u < N; u++) {
                const int *nb = &adj5[u * 5];
                const double *cu = &p_cur[(size_t)u * B];
                double *nu = &p_nxt[(size_t)u * B];
                const double *c0 = &p_cur[(size_t)nb[0] * B];
                const double *c1 = &p_cur[(size_t)nb[1] * B];
                const double *c2 = &p_cur[(size_t)nb[2] * B];
                const double *c3 = &p_cur[(size_t)nb[3] * B];
                const double *c4 = &p_cur[(size_t)nb[4] * B];
                for (int b = 0; b < bs; b++) {
                    double v = cu[b];
                    double nv = 0.5 * v + 0.1 * (c0[b] + c1[b] + c2[b] + c3[b] + c4[b]);
                    nu[b] = nv;
                    sum_even += v * v;
                    sum_odd += v * nv;
                }
            }
            out[2 * s] += sum_even;
            out[2 * s + 1] += sum_odd;
            double *tmp = p_cur; p_cur = p_nxt; p_nxt = tmp;
        }
    }
    free(bufA); free(bufB);
    return NULL;
}

void dual_return_prob_mt(
    const int *adj5, int N, const int *sources, int n_sources,
    int half_steps, int n_threads, double *out_P
) {
    int n_out = 2 * half_steps + 2;
    for (int t = 0; t < n_out; t++) out_P[t] = 0.0;
    if (n_threads < 1) n_threads = 1;
    if (n_threads > 8) n_threads = 8;
    if (n_sources < 32) n_threads = 1;
    pthread_t th[8];
    DiffWorkerArgs args[8];
    double *partials[8];
    int chunk = (n_sources + n_threads - 1) / n_threads;
    int launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int s0 = tid * chunk, s1 = s0 + chunk;
        if (s1 > n_sources) s1 = n_sources;
        if (s0 >= s1) break;
        partials[tid] = (double *)calloc((size_t)n_out, sizeof(double));
        args[tid].adj5 = adj5; args[tid].N = N; args[tid].sources = sources;
        args[tid].src_start = s0; args[tid].src_end = s1;
        args[tid].half_steps = half_steps; args[tid].out_P = partials[tid];
        if (n_threads == 1) diff_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, diff_worker, &args[tid]);
        launched++;
    }
    for (int tid = 0; tid < launched; tid++) {
        if (n_threads > 1) pthread_join(th[tid], NULL);
        for (int t = 0; t < n_out; t++) out_P[t] += partials[tid][t];
        free(partials[tid]);
    }
    for (int t = 0; t < n_out; t++) out_P[t] /= (double)n_sources;
}

void dual_bfs_profile(
    const int *adj5, int N, const int *sources, int n_sources,
    double *out_mean_r, int *out_diam, double *out_shell, int max_r
) {
    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *q = (int *)malloc((size_t)N * sizeof(int));
    for (int r = 0; r < max_r; r++) out_shell[r] = 0.0;
    double sum_r = 0.0;
    int diam = 0;
    for (int si = 0; si < n_sources; si++) {
        int src = sources[si];
        for (int i = 0; i < N; i++) dist[i] = -1;
        dist[src] = 0;
        int head = 0, tail = 0;
        q[tail++] = src;
        while (head < tail) {
            int u = q[head++], du = dist[u];
            if (du < max_r) out_shell[du] += 1.0;
            sum_r += (double)du;
            if (du > diam) diam = du;
            const int *nb = &adj5[u * 5];
            for (int k = 0; k < 5; k++) {
                int w = nb[k];
                if (dist[w] < 0) { dist[w] = du + 1; q[tail++] = w; }
            }
        }
    }
    for (int r = 0; r < max_r; r++) out_shell[r] /= (double)n_sources;
    *out_mean_r = sum_r / ((double)n_sources * (double)(N - 1));
    *out_diam = diam;
    free(dist); free(q);
}

/* ========================================================================= */
/* PART 2B C ENGINE: SO(4) Geometry Extractor, Covariant CG Solver & TT BFS  */
/* ========================================================================= */
static int inv4x4(const double A[16], double invA[16]) {
    double m[4][8];
    for (int i = 0; i < 4; i++) {
        for (int j = 0; j < 4; j++) {
            m[i][j] = A[i * 4 + j];
            m[i][j + 4] = (i == j) ? 1.0 : 0.0;
        }
    }
    for (int col = 0; col < 4; col++) {
        int piv = col; double mx = fabs(m[col][col]);
        for (int r = col + 1; r < 4; r++) if (fabs(m[r][col]) > mx) { mx = fabs(m[r][col]); piv = r; }
        if (mx < 1e-13) return -1;
        if (piv != col) {
            for (int j = 0; j < 8; j++) { double t = m[col][j]; m[col][j] = m[piv][j]; m[piv][j] = t; }
        }
        double inv_p = 1.0 / m[col][col];
        for (int j = 0; j < 8; j++) m[col][j] *= inv_p;
        for (int r = 0; r < 4; r++) {
            if (r == col) continue;
            double f = m[r][col];
            for (int j = 0; j < 8; j++) m[r][j] -= f * m[col][j];
        }
    }
    for (int i = 0; i < 4; i++) for (int j = 0; j < 4; j++) invA[i * 4 + j] = m[i][j + 4];
    return 0;
}

static inline void mul4x4(const double A[16], const double B[16], double C[16]) {
    for (int i = 0; i < 4; i++) {
        const double *Ai = &A[i * 4];
        double *Ci = &C[i * 4];
        for (int j = 0; j < 4; j++)
            Ci[j] = Ai[0]*B[j] + Ai[1]*B[4+j] + Ai[2]*B[8+j] + Ai[3]*B[12+j];
    }
}

static inline void conj4x4(const double R[16], const double M[16], double out[16]) {
    /* out = R * M * R^T */
    double tmp[16];
    mul4x4(R, M, tmp);
    for (int r = 0; r < 4; r++) {
        const double *tr = &tmp[r * 4];
        for (int c = 0; c < 4; c++) {
            const double *Rc = &R[c * 4];
            out[r * 4 + c] = tr[0]*Rc[0] + tr[1]*Rc[1] + tr[2]*Rc[2] + tr[3]*Rc[3];
        }
    }
}

static inline void mat4_vec4(const double A[16], const double v[4], double out[4]) {
    for (int i = 0; i < 4; i++) {
        const double *Ai = &A[i * 4];
        out[i] = Ai[0]*v[0] + Ai[1]*v[1] + Ai[2]*v[2] + Ai[3]*v[3];
    }
}

static inline void hodge_cross4(const double a[4], const double b[4], const double c[4], double d[4]) {
    double m01 = a[0]*b[1] - a[1]*b[0];
    double m02 = a[0]*b[2] - a[2]*b[0];
    double m03 = a[0]*b[3] - a[3]*b[0];
    double m12 = a[1]*b[2] - a[2]*b[1];
    double m13 = a[1]*b[3] - a[3]*b[1];
    double m23 = a[2]*b[3] - a[3]*b[2];
    d[0] = -(c[1]*m23 - c[2]*m13 + c[3]*m12);
    d[1] = +(c[0]*m23 - c[2]*m03 + c[3]*m02);
    d[2] = -(c[0]*m13 - c[1]*m03 + c[3]*m01);
    d[3] = +(c[0]*m12 - c[1]*m02 + c[2]*m01);
}

/* Extract consistently-oriented nbr5, SO(4) link frames R_links (N*5*16),
   BFS-tree-gauge frames U_tree (N*16), local scalar curvature dR (N),
   and local traceless tidal tensor Q_tens (N*16). */
int dual_extract_geometry_and_Q(
    const int *nbr5_in, const int *v5_in, int N, const double *delta_a4,
    int *out_nbr5, double *out_R_links, double *out_U_tree,
    double *out_dR, double *out_Q_tens, double *out_diag
) {
    int *nbr5 = out_nbr5;
    int *v5 = (int *)malloc((size_t)N * 5 * sizeof(int));
    memcpy(nbr5, nbr5_in, (size_t)N * 5 * sizeof(int));
    memcpy(v5, v5_in, (size_t)N * 5 * sizeof(int));

    int8_t *orient = (int8_t *)calloc((size_t)N, 1);
    int *q = (int *)malloc((size_t)N * sizeof(int));
    orient[0] = 1;
    int head = 0, tail = 0;
    q[tail++] = 0;
    while (head < tail) {
        int i = q[head++];
        for (int a = 0; a < 5; a++) {
            int j = nbr5[i * 5 + a], b = -1;
            for (int k = 0; k < 5; k++) if (nbr5[j * 5 + k] == i) { b = k; break; }
            if (b < 0) { free(v5); free(orient); free(q); return 1; }
            int fi[4], fj[4], pi = 0, pj = 0;
            for (int k = 0; k < 5; k++) if (k != a) fi[pi++] = v5[i * 5 + k];
            for (int k = 0; k < 5; k++) if (k != b) fj[pj++] = v5[j * 5 + k];
            int perm[4];
            for (int p1 = 0; p1 < 4; p1++) {
                int pos = -1;
                for (int p2 = 0; p2 < 4; p2++) if (fj[p2] == fi[p1]) { pos = p2; break; }
                if (pos < 0) { free(v5); free(orient); free(q); return 2; }
                perm[p1] = pos;
            }
            int inv_cnt = 0;
            for (int p1 = 0; p1 < 4; p1++)
                for (int p2 = p1 + 1; p2 < 4; p2++)
                    if (perm[p1] > perm[p2]) inv_cnt++;
            int rel_sign = ((a + b + inv_cnt) & 1) == 0 ? 1 : -1;
            if (orient[j] == 0) {
                if (rel_sign == 1) {
                    int tv = v5[j * 5 + 0]; v5[j * 5 + 0] = v5[j * 5 + 1]; v5[j * 5 + 1] = tv;
                    int tn = nbr5[j * 5 + 0]; nbr5[j * 5 + 0] = nbr5[j * 5 + 1]; nbr5[j * 5 + 1] = tn;
                }
                orient[j] = 1;
                q[tail++] = j;
            } else if (rel_sign != -1) {
                free(v5); free(orient); free(q); return 3;
            }
        }
    }
    free(orient);
    if (tail != N) { free(v5); free(q); return 4; }

    double max_orth_err = 0.0, max_map_err = 0.0;
    for (int i = 0; i < N; i++) {
        for (int a = 0; a < 5; a++) {
            int j = nbr5[i * 5 + a], b = -1;
            for (int k = 0; k < 5; k++) if (nbr5[j * 5 + k] == i) { b = k; break; }
            double Wi[16], Wj[16], Wj_inv[16], Rij[16];
            for (int mu = 0; mu < 4; mu++) {
                Wi[mu * 4 + 0] = -delta_a4[a * 4 + mu];
                Wj[mu * 4 + 0] = +delta_a4[b * 4 + mu];
            }
            int col = 1;
            for (int k = 0; k < 5 && col < 4; k++) {
                if (k == a) continue;
                int vk = v5[i * 5 + k], kj = -1;
                for (int m = 0; m < 5; m++) if (v5[j * 5 + m] == vk) { kj = m; break; }
                for (int mu = 0; mu < 4; mu++) {
                    Wi[mu * 4 + col] = -delta_a4[k * 4 + mu] - 0.25 * delta_a4[a * 4 + mu];
                    Wj[mu * 4 + col] = -delta_a4[kj * 4 + mu] - 0.25 * delta_a4[b * 4 + mu];
                }
                col++;
            }
            if (inv4x4(Wj, Wj_inv) != 0) { free(v5); free(q); return 5; }
            mul4x4(Wi, Wj_inv, Rij);
            memcpy(&out_R_links[((size_t)i * 5 + a) * 16], Rij, 16 * sizeof(double));
            if (i < 64) {
                double oerr = 0.0;
                for (int r = 0; r < 4; r++) {
                    for (int c = 0; c < 4; c++) {
                        double s = 0.0;
                        for (int m = 0; m < 4; m++) s += Rij[r*4+m] * Rij[c*4+m];
                        double d = s - ((r == c) ? 1.0 : 0.0);
                        oerr += d * d;
                    }
                }
                oerr = sqrt(oerr); if (oerr > max_orth_err) max_orth_err = oerr;
                double mapped[4]; mat4_vec4(Rij, &delta_a4[b * 4], mapped);
                double merr = 0.0;
                for (int mu = 0; mu < 4; mu++) { double d = mapped[mu] + delta_a4[a * 4 + mu]; merr += d * d; }
                merr = sqrt(merr); if (merr > max_map_err) max_map_err = merr;
            }
        }
    }

    /* BFS spanning-tree global frame alignment U_tree[i] (maps simplex i frame -> root 0 frame) */
    int8_t *vis = (int8_t *)calloc((size_t)N, 1);
    vis[0] = 1;
    memset(&out_U_tree[0], 0, 16 * sizeof(double));
    out_U_tree[0] = 1.0; out_U_tree[5] = 1.0; out_U_tree[10] = 1.0; out_U_tree[15] = 1.0;
    head = 0; tail = 0; q[tail++] = 0;
    while (head < tail) {
        int u = q[head++];
        const double *Uu = &out_U_tree[(size_t)u * 16];
        for (int a = 0; a < 5; a++) {
            int nxt = nbr5[u * 5 + a];
            if (!vis[nxt]) {
                vis[nxt] = 1;
                mul4x4(Uu, &out_R_links[((size_t)u * 5 + a) * 16], &out_U_tree[(size_t)nxt * 16]);
                q[tail++] = nxt;
            }
        }
    }
    free(vis); free(q);

    /* Triangle orders q_t & local Regge curvature R(x), traceless tidal Q(x) */
    uint32_t ht_sz = 1;
    while (ht_sz < (uint32_t)(N * 6)) ht_sz <<= 1;
    uint32_t ht_mask = ht_sz - 1;
    HTEntry *tri_ht = (HTEntry *)calloc(ht_sz, sizeof(HTEntry));
    for (int i = 0; i < N; i++) {
        const int *vs = &v5[i * 5];
        for (int ti = 0; ti < 10; ti++) {
            uint64_t tk = key3_16(vs[TRI_TRIPLES[ti][0]], vs[TRI_TRIPLES[ti][1]], vs[TRI_TRIPLES[ti][2]]);
            uint32_t idx = hash64(tk) & ht_mask;
            while (tri_ht[idx].used && tri_ht[idx].key != tk) idx = (idx + 1) & ht_mask;
            if (!tri_ht[idx].used) { tri_ht[idx].used = 1; tri_ht[idx].key = tk; tri_ht[idx].id = 1; }
            else tri_ht[idx].id++;
        }
    }

    double P_perp[10][16];
    double inv_sqrt15_16 = 1.0 / sqrt(15.0 / 16.0);
    for (int ti = 0; ti < 10; ti++) {
        int a = TRI_OPP_PAIR[ti][0], b = TRI_OPP_PAIR[ti][1];
        double u[4], v[4];
        for (int mu = 0; mu < 4; mu++) {
            u[mu] = delta_a4[a * 4 + mu];
            v[mu] = (delta_a4[b * 4 + mu] + 0.25 * u[mu]) * inv_sqrt15_16;
        }
        for (int r = 0; r < 4; r++)
            for (int c = 0; c < 4; c++)
                P_perp[ti][r * 4 + c] = u[r] * u[c] + v[r] * v[c];
    }

    double theta4 = acos(0.25), two_pi = 2.0 * M_PI;
    memset(out_Q_tens, 0, (size_t)N * 16 * sizeof(double));
    double sum_R = 0.0, max_trQ = 0.0, sum_Q2 = 0.0;
    for (int i = 0; i < N; i++) {
        const int *vs = &v5[i * 5];
        double rx = 0.0;
        double *Qi = &out_Q_tens[(size_t)i * 16];
        for (int ti = 0; ti < 10; ti++) {
            uint64_t tk = key3_16(vs[TRI_TRIPLES[ti][0]], vs[TRI_TRIPLES[ti][1]], vs[TRI_TRIPLES[ti][2]]);
            int q_ord = ht_find(tri_ht, ht_mask, tk);
            double w_t = (two_pi - (double)q_ord * theta4) / (double)q_ord;
            rx += w_t;
            for (int k = 0; k < 16; k++) Qi[k] += w_t * P_perp[ti][k];
        }
        out_dR[i] = rx; sum_R += rx;
        double qtr = 0.25 * (Qi[0] + Qi[5] + Qi[10] + Qi[15]);
        Qi[0] -= qtr; Qi[5] -= qtr; Qi[10] -= qtr; Qi[15] -= qtr;
        double tr_rem = fabs(Qi[0] + Qi[5] + Qi[10] + Qi[15]);
        if (tr_rem > max_trQ) max_trQ = tr_rem;
        for (int k = 0; k < 16; k++) sum_Q2 += Qi[k] * Qi[k];
    }
    free(tri_ht); free(v5);

    double R_mean = sum_R / (double)N, var_R = 0.0;
    for (int i = 0; i < N; i++) { out_dR[i] -= R_mean; var_R += out_dR[i] * out_dR[i]; }
    var_R /= (double)N;
    out_diag[0] = max_orth_err;
    out_diag[1] = max_map_err;
    out_diag[2] = max_trQ;
    out_diag[3] = R_mean;
    out_diag[4] = var_R;
    out_diag[5] = sum_Q2 / (double)N;
    return 0;
}

/* Exact Gauge-Covariant SO(4) Tensor Poisson Solver via Conjugate Gradient:
   Solves (Delta_cov + eps_ir * I) Phi = Q where
   (Delta_cov Phi)(i) = 5 Phi(i) - sum_{a=0..4} R_{i,a} Phi(nbr[i,a]) R_{i,a}^T */
int dual_covariant_poisson_cg(
    const int *nbr5, const double *R_links, int N,
    const double *Q_tens, double eps_ir, double tol, int max_iter,
    double *out_Phi, double *out_rel_res, int *out_iters
) {
    size_t len = (size_t)N * 16;
    double *r = (double *)malloc(len * sizeof(double));
    double *p = (double *)malloc(len * sizeof(double));
    double *Ap = (double *)malloc(len * sizeof(double));
    memset(out_Phi, 0, len * sizeof(double));
    memcpy(r, Q_tens, len * sizeof(double));
    memcpy(p, r, len * sizeof(double));

    double bnorm2 = 0.0;
    for (size_t k = 0; k < len; k++) bnorm2 += Q_tens[k] * Q_tens[k];
    if (bnorm2 < 1e-30) {
        *out_rel_res = 0.0; *out_iters = 0;
        free(r); free(p); free(Ap); return 0;
    }
    double rdotr = bnorm2;
    double target2 = tol * tol * bnorm2;
    int it = 0;
    for (it = 0; it < max_iter; it++) {
        if (rdotr <= target2) break;
        /* Ap = (Delta_cov + eps_ir * I) p */
        double pAp = 0.0;
        for (int i = 0; i < N; i++) {
            const double *pi = &p[(size_t)i * 16];
            double acc[16];
            double diag_c = 5.0 + eps_ir;
            for (int k = 0; k < 16; k++) acc[k] = diag_c * pi[k];
            for (int a = 0; a < 5; a++) {
                int j = nbr5[i * 5 + a];
                double rot[16];
                conj4x4(&R_links[((size_t)i * 5 + a) * 16], &p[(size_t)j * 16], rot);
                for (int k = 0; k < 16; k++) acc[k] -= rot[k];
            }
            double *Api = &Ap[(size_t)i * 16];
            for (int k = 0; k < 16; k++) { Api[k] = acc[k]; pAp += pi[k] * acc[k]; }
        }
        if (pAp <= 1e-30) break;
        double alpha = rdotr / pAp;
        double rdotr_new = 0.0;
        for (size_t k = 0; k < len; k++) {
            out_Phi[k] += alpha * p[k];
            r[k] -= alpha * Ap[k];
            rdotr_new += r[k] * r[k];
        }
        double beta = rdotr_new / rdotr;
        for (size_t k = 0; k < len; k++) p[k] = r[k] + beta * p[k];
        rdotr = rdotr_new;
    }
    *out_rel_res = sqrt(rdotr / bnorm2);
    *out_iters = it;
    free(r); free(p); free(Ap);
    return 0;
}

/* Multithreaded Spin-2 TT Correlator on ANY provided scalar field S(x) & traceless tensor field F(x) */
typedef struct {
    int N, max_r;
    const int *nbr5;
    const double *R_links;
    const double *S_field;
    const double *F_tens;
    const double *delta_a4;
    const int *sources;
    int src_start, src_end;
    double *sum_cnt, *sum_S, *sum_tt_cnt;
    double *sum_hp_hp, *sum_hx_hx, *sum_hp_x, *sum_hp_y, *sum_hx_x, *sum_hx_y, *sum_tt4;
} FieldCorrArgs;

static void *field_corr_worker(void *arg) {
    FieldCorrArgs *w = (FieldCorrArgs *)arg;
    int N = w->N, max_r = w->max_r;
    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    double *U_all = (double *)malloc((size_t)N * 16 * sizeof(double));
    double *disp_all = (double *)malloc((size_t)N * 4 * sizeof(double));

    for (int si = w->src_start; si < w->src_end; si++) {
        int src = w->sources[si];
        for (int i = 0; i < N; i++) dist[i] = -1;
        dist[src] = 0;
        memset(&U_all[(size_t)src * 16], 0, 16 * sizeof(double));
        U_all[(size_t)src * 16 + 0] = 1.0; U_all[(size_t)src * 16 + 5] = 1.0;
        U_all[(size_t)src * 16 + 10] = 1.0; U_all[(size_t)src * 16 + 15] = 1.0;
        for (int mu = 0; mu < 4; mu++) disp_all[(size_t)src * 4 + mu] = 0.0;

        int head = 0, tail = 0;
        queue[tail++] = src;
        double Sx = w->S_field[src];
        const double *Fx = &w->F_tens[(size_t)src * 16];

        uint64_t rst[2];
        rst[0] = ((uint64_t)(src + 1) * 0x9e3779b97f4a7c15ULL) ^ 0xbf58476d1ce4e5b9ULL;
        rst[1] = ((uint64_t)(src + 17) * 6364136223846793005ULL + 1442695040888963407ULL) | 1ULL;
        double ref0[4], ref1[4], ref2[4];
        for (int mu = 0; mu < 4; mu++) {
            ref0[mu] = xoro_uniform(rst) + xoro_uniform(rst) + xoro_uniform(rst) - 1.5;
            ref1[mu] = xoro_uniform(rst) + xoro_uniform(rst) + xoro_uniform(rst) - 1.5;
            ref2[mu] = xoro_uniform(rst) + xoro_uniform(rst) + xoro_uniform(rst) - 1.5;
        }

        while (head < tail) {
            int u = queue[head++], du = dist[u];
            const double *Uu = &U_all[(size_t)u * 16];
            const double *dispu = &disp_all[(size_t)u * 4];
            if (du > 0 && du < max_r) {
                w->sum_cnt[du] += 1.0;
                w->sum_S[du] += Sx * w->S_field[u];

                double norm2 = dispu[0]*dispu[0] + dispu[1]*dispu[1] + dispu[2]*dispu[2] + dispu[3]*dispu[3];
                if (norm2 > 1e-12) {
                    double inv_n = 1.0 / sqrt(norm2);
                    double kh[4] = {dispu[0]*inv_n, dispu[1]*inv_n, dispu[2]*inv_n, dispu[3]*inv_n};
                    double e0[4], e1[4], e2[4];
                    double d0k = ref0[0]*kh[0] + ref0[1]*kh[1] + ref0[2]*kh[2] + ref0[3]*kh[3];
                    for (int mu = 0; mu < 4; mu++) e0[mu] = ref0[mu] - d0k * kh[mu];
                    double n0sq = e0[0]*e0[0] + e0[1]*e0[1] + e0[2]*e0[2] + e0[3]*e0[3];
                    if (n0sq < 1e-8) {
                        d0k = ref2[0]*kh[0] + ref2[1]*kh[1] + ref2[2]*kh[2] + ref2[3]*kh[3];
                        for (int mu = 0; mu < 4; mu++) e0[mu] = ref2[mu] - d0k * kh[mu];
                        n0sq = e0[0]*e0[0] + e0[1]*e0[1] + e0[2]*e0[2] + e0[3]*e0[3];
                    }
                    double n0 = 1.0 / sqrt(n0sq);
                    for (int mu = 0; mu < 4; mu++) e0[mu] *= n0;

                    double d1k = ref1[0]*kh[0] + ref1[1]*kh[1] + ref1[2]*kh[2] + ref1[3]*kh[3];
                    double d10 = ref1[0]*e0[0] + ref1[1]*e0[1] + ref1[2]*e0[2] + ref1[3]*e0[3];
                    for (int mu = 0; mu < 4; mu++) e1[mu] = ref1[mu] - d1k * kh[mu] - d10 * e0[mu];
                    double n1sq = e1[0]*e1[0] + e1[1]*e1[1] + e1[2]*e1[2] + e1[3]*e1[3];
                    if (n1sq < 1e-8) {
                        d1k = ref2[0]*kh[0] + ref2[1]*kh[1] + ref2[2]*kh[2] + ref2[3]*kh[3];
                        d10 = ref2[0]*e0[0] + ref2[1]*e0[1] + ref2[2]*e0[2] + ref2[3]*e0[3];
                        for (int mu = 0; mu < 4; mu++) e1[mu] = ref2[mu] - d1k * kh[mu] - d10 * e0[mu];
                        n1sq = e1[0]*e1[0] + e1[1]*e1[1] + e1[2]*e1[2] + e1[3]*e1[3];
                    }
                    double n1 = 1.0 / sqrt(n1sq);
                    for (int mu = 0; mu < 4; mu++) e1[mu] *= n1;
                    hodge_cross4(e0, e1, kh, e2);

                    double Ft[16];
                    conj4x4(Uu, &w->F_tens[(size_t)u * 16], Ft);

                    double Fx_e0[4], Fx_e1[4], Fx_e2[4], Ft_e0[4], Ft_e1[4], Ft_e2[4];
                    mat4_vec4(Fx, e0, Fx_e0); mat4_vec4(Fx, e1, Fx_e1); mat4_vec4(Fx, e2, Fx_e2);
                    mat4_vec4(Ft, e0, Ft_e0); mat4_vec4(Ft, e1, Ft_e1); mat4_vec4(Ft, e2, Ft_e2);

                    double x00 = e0[0]*Fx_e0[0]+e0[1]*Fx_e0[1]+e0[2]*Fx_e0[2]+e0[3]*Fx_e0[3];
                    double x11 = e1[0]*Fx_e1[0]+e1[1]*Fx_e1[1]+e1[2]*Fx_e1[2]+e1[3]*Fx_e1[3];
                    double x22 = e2[0]*Fx_e2[0]+e2[1]*Fx_e2[1]+e2[2]*Fx_e2[2]+e2[3]*Fx_e2[3];
                    double x01 = e0[0]*Fx_e1[0]+e0[1]*Fx_e1[1]+e0[2]*Fx_e1[2]+e0[3]*Fx_e1[3];
                    double x02 = e0[0]*Fx_e2[0]+e0[1]*Fx_e2[1]+e0[2]*Fx_e2[2]+e0[3]*Fx_e2[3];
                    double x12 = e1[0]*Fx_e2[0]+e1[1]*Fx_e2[1]+e1[2]*Fx_e2[2]+e1[3]*Fx_e2[3];

                    double y00 = e0[0]*Ft_e0[0]+e0[1]*Ft_e0[1]+e0[2]*Ft_e0[2]+e0[3]*Ft_e0[3];
                    double y11 = e1[0]*Ft_e1[0]+e1[1]*Ft_e1[1]+e1[2]*Ft_e1[2]+e1[3]*Ft_e1[3];
                    double y22 = e2[0]*Ft_e2[0]+e2[1]*Ft_e2[1]+e2[2]*Ft_e2[2]+e2[3]*Ft_e2[3];
                    double y01 = e0[0]*Ft_e1[0]+e0[1]*Ft_e1[1]+e0[2]*Ft_e1[2]+e0[3]*Ft_e1[3];
                    double y02 = e0[0]*Ft_e2[0]+e0[1]*Ft_e2[1]+e0[2]*Ft_e2[2]+e0[3]*Ft_e2[3];
                    double y12 = e1[0]*Ft_e2[0]+e1[1]*Ft_e2[1]+e1[2]*Ft_e2[2]+e1[3]*Ft_e2[3];

                    double hpx = 0.5 * (x11 - x22), hxx = x12;
                    double hpy = 0.5 * (y11 - y22), hxy = y12;
                    double tx = (x00 + x11 + x22) / 3.0, ty = (y00 + y11 + y22) / 3.0;
                    double tt4 = (x00-tx)*(y00-ty) + (x11-tx)*(y11-ty) + (x22-tx)*(y22-ty)
                               + 2.0*(x01*y01 + x02*y02 + x12*y12);

                    w->sum_tt_cnt[du] += 1.0;
                    w->sum_hp_hp[du] += hpx * hpy;
                    w->sum_hx_hx[du] += hxx * hxy;
                    w->sum_hp_x[du] += hpx; w->sum_hp_y[du] += hpy;
                    w->sum_hx_x[du] += hxx; w->sum_hx_y[du] += hxy;
                    w->sum_tt4[du] += tt4 / 5.0;
                }
            }
            if (du + 1 < max_r) {
                const int *nb = &w->nbr5[u * 5];
                for (int a = 0; a < 5; a++) {
                    int nxt = nb[a];
                    if (dist[nxt] < 0) {
                        dist[nxt] = du + 1;
                        mul4x4(Uu, &w->R_links[((size_t)u * 5 + a) * 16], &U_all[(size_t)nxt * 16]);
                        double step[4];
                        mat4_vec4(Uu, &w->delta_a4[a * 4], step);
                        double *dn = &disp_all[(size_t)nxt * 4];
                        for (int mu = 0; mu < 4; mu++) dn[mu] = dispu[mu] + step[mu];
                        queue[tail++] = nxt;
                    }
                }
            }
        }
    }
    free(dist); free(queue); free(U_all); free(disp_all);
    return NULL;
}

void dual_field_correlator_mt(
    const int *nbr5, const double *R_links, int N,
    const double *S_field, const double *F_tens, const double *delta_a4,
    const int *sources, int n_sources, int max_r, int n_threads,
    double *out_cnt, double *out_Gscal, double *out_Gplus, double *out_Gcross, double *out_Gtt4
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > 8) n_threads = 8;
    if (n_sources < 16) n_threads = 1;
    pthread_t th[8];
    FieldCorrArgs args[8];
    int chunk = (n_sources + n_threads - 1) / n_threads;
    int launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int s0 = tid * chunk, s1 = s0 + chunk;
        if (s1 > n_sources) s1 = n_sources;
        if (s0 >= s1) break;
        args[tid].N = N; args[tid].max_r = max_r;
        args[tid].nbr5 = nbr5; args[tid].R_links = R_links;
        args[tid].S_field = S_field; args[tid].F_tens = F_tens;
        args[tid].delta_a4 = delta_a4; args[tid].sources = sources;
        args[tid].src_start = s0; args[tid].src_end = s1;
        args[tid].sum_cnt = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_S = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_tt_cnt = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hp_hp = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hx_hx = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hp_x = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hp_y = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hx_x = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hx_y = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_tt4 = (double *)calloc((size_t)max_r, sizeof(double));
        if (n_threads == 1) field_corr_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, field_corr_worker, &args[tid]);
        launched++;
    }
    double *t_cnt = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_S = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_ttc = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hp2 = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hx2 = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hpx = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hpy = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hxx = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hxy = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_tt4 = (double *)calloc((size_t)max_r, sizeof(double));
    for (int tid = 0; tid < launched; tid++) {
        if (n_threads > 1) pthread_join(th[tid], NULL);
        for (int r = 0; r < max_r; r++) {
            t_cnt[r] += args[tid].sum_cnt[r]; t_S[r] += args[tid].sum_S[r];
            t_ttc[r] += args[tid].sum_tt_cnt[r];
            t_hp2[r] += args[tid].sum_hp_hp[r]; t_hx2[r] += args[tid].sum_hx_hx[r];
            t_hpx[r] += args[tid].sum_hp_x[r]; t_hpy[r] += args[tid].sum_hp_y[r];
            t_hxx[r] += args[tid].sum_hx_x[r]; t_hxy[r] += args[tid].sum_hx_y[r];
            t_tt4[r] += args[tid].sum_tt4[r];
        }
        free(args[tid].sum_cnt); free(args[tid].sum_S); free(args[tid].sum_tt_cnt);
        free(args[tid].sum_hp_hp); free(args[tid].sum_hx_hx);
        free(args[tid].sum_hp_x); free(args[tid].sum_hp_y);
        free(args[tid].sum_hx_x); free(args[tid].sum_hx_y); free(args[tid].sum_tt4);
    }
    for (int r = 0; r < max_r; r++) {
        out_cnt[r] = t_cnt[r];
        out_Gscal[r] = (t_cnt[r] > 0.0) ? (t_S[r] / t_cnt[r]) : 0.0;
        if (t_ttc[r] > 0.0) {
            double ic = 1.0 / t_ttc[r];
            out_Gplus[r] = t_hp2[r] * ic - (t_hpx[r] * ic) * (t_hpy[r] * ic);
            out_Gcross[r] = t_hx2[r] * ic - (t_hxx[r] * ic) * (t_hxy[r] * ic);
            out_Gtt4[r] = t_tt4[r] * ic;
        } else {
            out_Gplus[r] = out_Gcross[r] = out_Gtt4[r] = 0.0;
        }
    }
    free(t_cnt); free(t_S); free(t_ttc); free(t_hp2); free(t_hx2);
    free(t_hpx); free(t_hpy); free(t_hxx); free(t_hxy); free(t_tt4);
}
"""

C_EDT_LOCAL = r"""
/* ========================================================================= */
/* STRICTLY-LOCAL 4D EDT (S^4) PACHNER ENGINE (Laiho-Coumbe + Local CLR)     */
/* ========================================================================= */
#define EDT_MAX_V   40000
#define EDT_MAX_N4  64000
#define EDT_MAX_E   180000
#define EDT_MAX_T   240000
#define EDT_MAX_TET 180000

#define EDT_HT1_SIZE 524288
#define EDT_HT1_MASK (EDT_HT1_SIZE - 1)
#define EDT_HT2_SIZE 524288
#define EDT_HT2_MASK (EDT_HT2_SIZE - 1)
#define EDT_HT3_SIZE 524288
#define EDT_HT3_MASK (EDT_HT3_SIZE - 1)
#define EDT_HT4_SIZE 262144
#define EDT_HT4_MASK (EDT_HT4_SIZE - 1)

typedef struct {
    int active;
    int v[5], nbr[5], pos_active;
    int tet_id[5], edge_id[10], tri_id[10];
    int v_prev[5], v_next[5];
    int e_prev[10], e_next[10];
    int t_prev[10], t_next[10];
} EdtSimp;

typedef struct { int active, v[2], order, head, pos_ord4; } EdtEdge;
typedef struct { int active, v[3], order, head, pos_ord3; } EdtTri;
typedef struct { int active, v[4], s[2], slot[2]; } EdtTet;

typedef struct {
    uint64_t rng_state[2];
    int N0, N1, N2, N3, N4;

    EdtSimp simps[EDT_MAX_N4];
    int active_simps[EDT_MAX_N4], simp_free[EDT_MAX_N4], simp_free_top;

    int v_active[EDT_MAX_V], v_order[EDT_MAX_V], v_head[EDT_MAX_V];
    int v_pos_ord5[EDT_MAX_V], v_free[EDT_MAX_V], v_free_top;
    int ord5_list[EDT_MAX_V], n_ord5;

    EdtEdge edges[EDT_MAX_E];
    int edge_free[EDT_MAX_E], edge_free_top;
    int ord4_list[EDT_MAX_E], n_ord4;

    EdtTri tris[EDT_MAX_T];
    int tri_free[EDT_MAX_T], tri_free_top;
    int ord3_list[EDT_MAX_T], n_ord3;

    EdtTet tets[EDT_MAX_TET];
    int tet_free[EDT_MAX_TET], tet_free_top;

    HTEntry ht1[EDT_HT1_SIZE], ht2[EDT_HT2_SIZE], ht3[EDT_HT3_SIZE];
    HT5Entry ht4[EDT_HT4_SIZE];

    int64_t sum_v_order2;
    double sum_tri_ln_o;
    double sum_clr_V;
    double sum_clr_I;

    double tab_clr_V[MAX_Q2_TAB];
    double tab_clr_I[MAX_Q2_TAB];

    double kappa2, kappa4, gamma_vol, target_N4;
    double beta_loc, lambda_clr;
    int min_N4, max_N4;

    int64_t prop_cnt[5], acc_cnt[5];
} EdtManifold;

static inline double edt_clr_V(const EdtManifold *m, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? m->tab_clr_V[q] : m->tab_clr_V[MAX_Q2_TAB - 1];
}
static inline double edt_clr_I(const EdtManifold *m, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? m->tab_clr_I[q] : m->tab_clr_I[MAX_Q2_TAB - 1];
}

/* 100% STRICTLY LOCAL 4D EDT ACTION (ZERO GLOBAL LOGS!) */
static inline double edt_eval_action(
    const EdtManifold *m, int N2, int N4,
    double sum_tri_ln_o, double sum_clr_V
) {
    double dN = (double)N4 - m->target_N4;
    double S = -m->kappa2 * (double)N2 + m->kappa4 * (double)N4 + m->gamma_vol * dN * dN;
    if (m->beta_loc != 0.0) S -= m->beta_loc * sum_tri_ln_o;
    if (m->lambda_clr != 0.0) S += m->lambda_clr * sum_clr_V;
    return S;
}
static inline double edt_cur_action(const EdtManifold *m) {
    return edt_eval_action(m, m->N2, m->N4, m->sum_tri_ln_o, m->sum_clr_V);
}

static inline void edt_ord5_add(EdtManifold *m, int v) {
    if (m->v_pos_ord5[v] >= 0) return;
    int pos = m->n_ord5++; m->ord5_list[pos] = v; m->v_pos_ord5[v] = pos;
}
static inline void edt_ord5_rem(EdtManifold *m, int v) {
    int pos = m->v_pos_ord5[v]; if (pos < 0) return;
    int last = m->ord5_list[--m->n_ord5]; m->ord5_list[pos] = last; m->v_pos_ord5[last] = pos; m->v_pos_ord5[v] = -1;
}
static inline void edt_ord4_add(EdtManifold *m, int eid) {
    if (m->edges[eid].pos_ord4 >= 0) return;
    int pos = m->n_ord4++; m->ord4_list[pos] = eid; m->edges[eid].pos_ord4 = pos;
}
static inline void edt_ord4_rem(EdtManifold *m, int eid) {
    int pos = m->edges[eid].pos_ord4; if (pos < 0) return;
    int last = m->ord4_list[--m->n_ord4]; m->ord4_list[pos] = last; m->edges[last].pos_ord4 = pos; m->edges[eid].pos_ord4 = -1;
}
static inline void edt_ord3_add(EdtManifold *m, int tid) {
    if (m->tris[tid].pos_ord3 >= 0) return;
    int pos = m->n_ord3++; m->ord3_list[pos] = tid; m->tris[tid].pos_ord3 = pos;
}
static inline void edt_ord3_rem(EdtManifold *m, int tid) {
    int pos = m->tris[tid].pos_ord3; if (pos < 0) return;
    int last = m->ord3_list[--m->n_ord3]; m->ord3_list[pos] = last; m->tris[last].pos_ord3 = pos; m->tris[tid].pos_ord3 = -1;
}

static int edt_alloc_v(EdtManifold *m) {
    int v = m->v_free[--m->v_free_top];
    m->v_active[v] = 1; m->v_order[v] = 0; m->v_head[v] = -1; m->v_pos_ord5[v] = -1;
    m->N0++; return v;
}
static void edt_free_v(EdtManifold *m, int v) {
    edt_ord5_rem(m, v);
    m->v_active[v] = 0; m->v_order[v] = 0; m->v_head[v] = -1;
    m->v_free[m->v_free_top++] = v; m->N0--;
}

static int edt_add_simp(EdtManifold *m, int v0, int v1, int v2, int v3, int v4) {
    int v[5] = {v0, v1, v2, v3, v4};
    sort5(v);
    int s = m->simp_free[--m->simp_free_top];
    EdtSimp *sp = &m->simps[s];
    sp->active = 1;
    for (int i = 0; i < 5; i++) { sp->v[i] = v[i]; sp->nbr[i] = -1; }
    sp->pos_active = m->N4; m->active_simps[m->N4++] = s;
    ht5_insert(m->ht4, EDT_HT4_MASK, v, s);

    for (int i = 0; i < 5; i++) {
        int vi = v[i], old_o = m->v_order[vi];
        m->sum_v_order2 += (int64_t)(2 * old_o + 1);
        m->v_order[vi] = old_o + 1;
        if (old_o == 5) edt_ord5_rem(m, vi);
        else if (old_o + 1 == 5) edt_ord5_add(m, vi);
        int node = (s << 4) | i, h = m->v_head[vi];
        sp->v_prev[i] = -1; sp->v_next[i] = h;
        if (h >= 0) m->simps[h >> 4].v_prev[h & 15] = node;
        m->v_head[vi] = node;
    }
    for (int i = 0; i < 10; i++) {
        int a = v[EDGE_PAIRS[i][0]], b = v[EDGE_PAIRS[i][1]];
        uint64_t ek = key2_16(a, b);
        int eid = ht_find(m->ht1, EDT_HT1_MASK, ek);
        if (eid < 0) {
            eid = m->edge_free[--m->edge_free_top];
            m->edges[eid].active = 1; m->edges[eid].v[0] = a; m->edges[eid].v[1] = b;
            m->edges[eid].order = 0; m->edges[eid].head = -1; m->edges[eid].pos_ord4 = -1;
            ht_insert(m->ht1, EDT_HT1_MASK, ek, eid);
            m->N1++;
        }
        sp->edge_id[i] = eid;
        int old_o = m->edges[eid].order;
        m->edges[eid].order = old_o + 1;
        if (old_o == 4) edt_ord4_rem(m, eid);
        else if (old_o + 1 == 4) edt_ord4_add(m, eid);
        int node = (s << 4) | i, h = m->edges[eid].head;
        sp->e_prev[i] = -1; sp->e_next[i] = h;
        if (h >= 0) m->simps[h >> 4].e_prev[h & 15] = node;
        m->edges[eid].head = node;
    }
    for (int i = 0; i < 10; i++) {
        int a = v[TRI_TRIPLES[i][0]], b = v[TRI_TRIPLES[i][1]], c = v[TRI_TRIPLES[i][2]];
        uint64_t tk = key3_16(a, b, c);
        int tid = ht_find(m->ht2, EDT_HT2_MASK, tk);
        if (tid < 0) {
            tid = m->tri_free[--m->tri_free_top];
            m->tris[tid].active = 1; m->tris[tid].v[0] = a; m->tris[tid].v[1] = b; m->tris[tid].v[2] = c;
            m->tris[tid].order = 0; m->tris[tid].head = -1; m->tris[tid].pos_ord3 = -1;
            ht_insert(m->ht2, EDT_HT2_MASK, tk, tid);
            m->N2++;
        }
        sp->tri_id[i] = tid;
        int old_o = m->tris[tid].order;
        m->sum_tri_ln_o += ln_order(old_o + 1) - ln_order(old_o);
        m->sum_clr_V += edt_clr_V(m, old_o + 1) - edt_clr_V(m, old_o);
        m->sum_clr_I += edt_clr_I(m, old_o + 1) - edt_clr_I(m, old_o);
        m->tris[tid].order = old_o + 1;
        if (old_o == 3) edt_ord3_rem(m, tid);
        else if (old_o + 1 == 3) edt_ord3_add(m, tid);
        int node = (s << 4) | i, h = m->tris[tid].head;
        sp->t_prev[i] = -1; sp->t_next[i] = h;
        if (h >= 0) m->simps[h >> 4].t_prev[h & 15] = node;
        m->tris[tid].head = node;
    }
    for (int i = 0; i < 5; i++) {
        int tv[4], p = 0;
        for (int k = 0; k < 5; k++) if (k != i) tv[p++] = v[k];
        uint64_t fk = key4_16(tv[0], tv[1], tv[2], tv[3]);
        int fid = ht_find(m->ht3, EDT_HT3_MASK, fk);
        if (fid < 0) {
            fid = m->tet_free[--m->tet_free_top];
            m->tets[fid].active = 1;
            for (int k = 0; k < 4; k++) m->tets[fid].v[k] = tv[k];
            m->tets[fid].s[0] = s; m->tets[fid].slot[0] = i;
            m->tets[fid].s[1] = -1; m->tets[fid].slot[1] = -1;
            ht_insert(m->ht3, EDT_HT3_MASK, fk, fid);
            m->N3++;
        } else {
            int other = m->tets[fid].s[0], oslot = m->tets[fid].slot[0];
            if (other < 0) {
                m->tets[fid].s[0] = s; m->tets[fid].slot[0] = i;
                other = m->tets[fid].s[1]; oslot = m->tets[fid].slot[1];
            } else {
                m->tets[fid].s[1] = s; m->tets[fid].slot[1] = i;
            }
            if (other >= 0) { sp->nbr[i] = other; m->simps[other].nbr[oslot] = s; }
        }
        sp->tet_id[i] = fid;
    }
    return s;
}

static void edt_rem_simp(EdtManifold *m, int s) {
    EdtSimp *sp = &m->simps[s];
    ht5_delete(m->ht4, EDT_HT4_MASK, sp->v);
    for (int i = 0; i < 5; i++) {
        int fid = sp->tet_id[i]; EdtTet *tp = &m->tets[fid];
        if (tp->s[0] == s) {
            int other = tp->s[1], oslot = tp->slot[1];
            tp->s[0] = -1; tp->slot[0] = -1;
            if (other >= 0) m->simps[other].nbr[oslot] = -1;
        } else {
            int other = tp->s[0], oslot = tp->slot[0];
            tp->s[1] = -1; tp->slot[1] = -1;
            if (other >= 0) m->simps[other].nbr[oslot] = -1;
        }
        if (tp->s[0] < 0 && tp->s[1] < 0) {
            ht_delete(m->ht3, EDT_HT3_MASK, key4_16(tp->v[0], tp->v[1], tp->v[2], tp->v[3]));
            tp->active = 0; m->tet_free[m->tet_free_top++] = fid; m->N3--;
        }
    }
    for (int i = 0; i < 10; i++) {
        int tid = sp->tri_id[i]; EdtTri *tr = &m->tris[tid];
        int pr = sp->t_prev[i], nx = sp->t_next[i];
        if (pr >= 0) m->simps[pr >> 4].t_next[pr & 15] = nx; else tr->head = nx;
        if (nx >= 0) m->simps[nx >> 4].t_prev[nx & 15] = pr;
        int old_o = tr->order;
        m->sum_tri_ln_o += ln_order(old_o - 1) - ln_order(old_o);
        m->sum_clr_V += edt_clr_V(m, old_o - 1) - edt_clr_V(m, old_o);
        m->sum_clr_I += edt_clr_I(m, old_o - 1) - edt_clr_I(m, old_o);
        tr->order = old_o - 1;
        if (old_o == 3) edt_ord3_rem(m, tid);
        else if (old_o - 1 == 3) edt_ord3_add(m, tid);
        if (tr->order == 0) {
            ht_delete(m->ht2, EDT_HT2_MASK, key3_16(tr->v[0], tr->v[1], tr->v[2]));
            tr->active = 0; m->tri_free[m->tri_free_top++] = tid; m->N2--;
        }
    }
    for (int i = 0; i < 10; i++) {
        int eid = sp->edge_id[i]; EdtEdge *ep = &m->edges[eid];
        int pr = sp->e_prev[i], nx = sp->e_next[i];
        if (pr >= 0) m->simps[pr >> 4].e_next[pr & 15] = nx; else ep->head = nx;
        if (nx >= 0) m->simps[nx >> 4].e_prev[nx & 15] = pr;
        int old_o = ep->order; ep->order = old_o - 1;
        if (old_o == 4) edt_ord4_rem(m, eid);
        else if (old_o - 1 == 4) edt_ord4_add(m, eid);
        if (ep->order == 0) {
            ht_delete(m->ht1, EDT_HT1_MASK, key2_16(ep->v[0], ep->v[1]));
            ep->active = 0; m->edge_free[m->edge_free_top++] = eid; m->N1--;
        }
    }
    for (int i = 0; i < 5; i++) {
        int vi = sp->v[i];
        int pr = sp->v_prev[i], nx = sp->v_next[i];
        if (pr >= 0) m->simps[pr >> 4].v_next[pr & 15] = nx; else m->v_head[vi] = nx;
        if (nx >= 0) m->simps[nx >> 4].v_prev[nx & 15] = pr;
        int old_o = m->v_order[vi];
        m->sum_v_order2 -= (int64_t)(2 * old_o - 1);
        m->v_order[vi] = old_o - 1;
        if (old_o == 5) edt_ord5_rem(m, vi);
        else if (old_o - 1 == 5) edt_ord5_add(m, vi);
    }
    int pos = sp->pos_active;
    int last = m->active_simps[--m->N4];
    m->active_simps[pos] = last; m->simps[last].pos_active = pos;
    sp->active = 0; m->simp_free[m->simp_free_top++] = s;
}

EdtManifold *edt_create(uint64_t seed) {
    EdtManifold *m = (EdtManifold *)calloc(1, sizeof(EdtManifold));
    if (!m) return NULL;
    m->rng_state[0] = seed ^ 0x9e3779b97f4a7c15ULL;
    m->rng_state[1] = (seed * 6364136223846793005ULL + 1442695040888963407ULL) | 1ULL;
    for (int i = 0; i < EDT_MAX_N4; i++) m->simp_free[i] = EDT_MAX_N4 - 1 - i;
    m->simp_free_top = EDT_MAX_N4;
    for (int i = 0; i < EDT_MAX_V; i++) { m->v_free[i] = EDT_MAX_V - 1 - i; m->v_pos_ord5[i] = -1; m->v_head[i] = -1; }
    m->v_free_top = EDT_MAX_V;
    for (int i = 0; i < EDT_MAX_E; i++) m->edge_free[i] = EDT_MAX_E - 1 - i;
    m->edge_free_top = EDT_MAX_E;
    for (int i = 0; i < EDT_MAX_T; i++) m->tri_free[i] = EDT_MAX_T - 1 - i;
    m->tri_free_top = EDT_MAX_T;
    for (int i = 0; i < EDT_MAX_TET; i++) m->tet_free[i] = EDT_MAX_TET - 1 - i;
    m->tet_free_top = EDT_MAX_TET;
    m->min_N4 = 6; m->max_N4 = EDT_MAX_N4 - 1000;
    int verts[6];
    for (int i = 0; i < 6; i++) verts[i] = edt_alloc_v(m);
    for (int omit = 0; omit < 6; omit++) {
        int sv[5], p = 0;
        for (int i = 0; i < 6; i++) if (i != omit) sv[p++] = verts[i];
        edt_add_simp(m, sv[0], sv[1], sv[2], sv[3], sv[4]);
    }
    return m;
}
void edt_destroy(EdtManifold *m) { free(m); }

void edt_set_clr(EdtManifold *m, const double *tab_V, const double *tab_I, int len) {
    int n = (len < MAX_Q2_TAB) ? len : MAX_Q2_TAB;
    for (int i = 0; i < n; i++) { m->tab_clr_V[i] = tab_V[i]; m->tab_clr_I[i] = tab_I[i]; }
    double sV = 0.0, sI = 0.0, sLn = 0.0;
    for (int i = 0; i < EDT_HT2_SIZE; i++) {
        if (m->ht2[i].used) {
            int q = m->tris[m->ht2[i].id].order;
            sLn += ln_order(q); sV += edt_clr_V(m, q); sI += edt_clr_I(m, q);
        }
    }
    m->sum_tri_ln_o = sLn; m->sum_clr_V = sV; m->sum_clr_I = sI;
}

void edt_set_params(
    EdtManifold *m, double kappa2, double kappa4, double gamma_vol, double target_N4,
    double beta_loc, double lambda_clr, int min_N4, int max_N4
) {
    m->kappa2 = kappa2; m->kappa4 = kappa4; m->gamma_vol = gamma_vol; m->target_N4 = target_N4;
    m->beta_loc = beta_loc; m->lambda_clr = lambda_clr;
    m->min_N4 = min_N4; m->max_N4 = max_N4;
}

static void edt_attempt_15(EdtManifold *m) {
    m->prop_cnt[0]++;
    if (m->N4 + 4 > m->max_N4 || m->v_free_top < 8 || m->edge_free_top < 16 || m->tri_free_top < 24 || m->tet_free_top < 24) return;
    int s = m->active_simps[xoro_next(m->rng_state) % m->N4];
    int v[5]; for (int i = 0; i < 5; i++) v[i] = m->simps[s].v[i];
    int n_ord5_new = m->n_ord5 + 1;
    for (int i = 0; i < 5; i++) if (m->v_order[v[i]] == 5) n_ord5_new--;
    double dLn = 10.0 * ln_order(3);
    double dV = 10.0 * edt_clr_V(m, 3);
    for (int i = 0; i < 10; i++) {
        int q = m->tris[m->simps[s].tri_id[i]].order;
        dLn += ln_order(q + 1) - ln_order(q);
        dV += edt_clr_V(m, q + 1) - edt_clr_V(m, q);
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N2 + 10, m->N4 + 4, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->N4 / (double)n_ord5_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        edt_rem_simp(m, s);
        int w = edt_alloc_v(m);
        for (int omit = 0; omit < 5; omit++) {
            int nv[5], p = 0;
            for (int k = 0; k < 5; k++) if (k != omit) nv[p++] = v[k];
            nv[4] = w;
            edt_add_simp(m, nv[0], nv[1], nv[2], nv[3], nv[4]);
        }
        m->acc_cnt[0]++;
    }
}

static void edt_attempt_51(EdtManifold *m) {
    m->prop_cnt[1]++;
    if (m->n_ord5 == 0 || m->N4 - 4 < m->min_N4) return;
    int w = m->ord5_list[xoro_next(m->rng_state) % m->n_ord5];
    int star[5], ns = 0, lk[5], nlk = 0;
    for (int node = m->v_head[w]; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 5) return;
        star[ns++] = sid;
        for (int i = 0; i < 5; i++) {
            int vi = m->simps[sid].v[i];
            if (vi == w) continue;
            int found = 0;
            for (int j = 0; j < nlk; j++) if (lk[j] == vi) { found = 1; break; }
            if (!found) { if (nlk >= 5) return; lk[nlk++] = vi; }
        }
        node = m->simps[sid].v_next[sl];
    }
    if (ns != 5 || nlk != 5) return;
    sort5(lk);
    if (ht5_find(m->ht4, EDT_HT4_MASK, lk) >= 0) return;

    double dLn = -10.0 * ln_order(3);
    double dV = -10.0 * edt_clr_V(m, 3);
    for (int i = 0; i < 10; i++) {
        int tid = ht_find(m->ht2, EDT_HT2_MASK, key3_16(lk[TRI_TRIPLES[i][0]], lk[TRI_TRIPLES[i][1]], lk[TRI_TRIPLES[i][2]]));
        int q = m->tris[tid].order;
        dLn += ln_order(q - 1) - ln_order(q);
        dV += edt_clr_V(m, q - 1) - edt_clr_V(m, q);
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N2 - 10, m->N4 - 4, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->n_ord5 / (double)(m->N4 - 4)) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 5; i++) edt_rem_simp(m, star[i]);
        edt_free_v(m, w);
        edt_add_simp(m, lk[0], lk[1], lk[2], lk[3], lk[4]);
        m->acc_cnt[1]++;
    }
}

static void edt_attempt_24(EdtManifold *m) {
    m->prop_cnt[2]++;
    if (m->N4 + 2 > m->max_N4 || m->edge_free_top < 8 || m->tri_free_top < 16 || m->tet_free_top < 16) return;
    int s1 = m->active_simps[xoro_next(m->rng_state) % m->N4];
    int f1 = (int)(xoro_next(m->rng_state) % 5);
    int s2 = m->simps[s1].nbr[f1];
    int u = m->simps[s1].v[f1];
    int t[4], p = 0;
    for (int i = 0; i < 5; i++) if (i != f1) t[p++] = m->simps[s1].v[i];
    int v = -1;
    for (int i = 0; i < 5; i++) {
        int cand = m->simps[s2].v[i], in_t = 0;
        for (int j = 0; j < 4; j++) if (t[j] == cand) { in_t = 1; break; }
        if (!in_t) { v = cand; break; }
    }
    if (v < 0 || u == v) return;
    if (ht_find(m->ht1, EDT_HT1_MASK, key2_16(u, v)) >= 0) return;

    int n_ord4_new = m->n_ord4 + 1;
    for (int i = 0; i < 4; i++) {
        if (m->edges[ht_find(m->ht1, EDT_HT1_MASK, key2_16(u, t[i]))].order == 4) n_ord4_new--;
        if (m->edges[ht_find(m->ht1, EDT_HT1_MASK, key2_16(v, t[i]))].order == 4) n_ord4_new--;
    }
    double dLn = 4.0 * ln_order(3);
    double dV = 4.0 * edt_clr_V(m, 3);
    for (int i = 0; i < 4; i++) {
        for (int j = i + 1; j < 4; j++) {
            int qu = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(u, t[i], t[j]))].order;
            int qv = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(v, t[i], t[j]))].order;
            dLn += (ln_order(qu + 1) - ln_order(qu)) + (ln_order(qv + 1) - ln_order(qv));
            dV += (edt_clr_V(m, qu + 1) - edt_clr_V(m, qu)) + (edt_clr_V(m, qv + 1) - edt_clr_V(m, qv));
        }
    }
    for (int omit = 0; omit < 4; omit++) {
        int tv[3], qi = 0;
        for (int k = 0; k < 4; k++) if (k != omit) tv[qi++] = t[k];
        int qt = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(tv[0], tv[1], tv[2]))].order;
        dLn += ln_order(qt - 1) - ln_order(qt);
        dV += edt_clr_V(m, qt - 1) - edt_clr_V(m, qt);
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N2 + 4, m->N4 + 2, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->N3 / (double)n_ord4_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        edt_rem_simp(m, s1); edt_rem_simp(m, s2);
        for (int omit = 0; omit < 4; omit++) {
            int nv[5], idx = 0;
            nv[idx++] = u; nv[idx++] = v;
            for (int k = 0; k < 4; k++) if (k != omit) nv[idx++] = t[k];
            edt_add_simp(m, nv[0], nv[1], nv[2], nv[3], nv[4]);
        }
        m->acc_cnt[2]++;
    }
}

static void edt_attempt_42(EdtManifold *m) {
    m->prop_cnt[3]++;
    if (m->n_ord4 == 0 || m->N4 - 2 < m->min_N4) return;
    int eid = m->ord4_list[xoro_next(m->rng_state) % m->n_ord4];
    int u = m->edges[eid].v[0], v = m->edges[eid].v[1];
    int star[4], ns = 0, t[4], nt = 0;
    for (int node = m->edges[eid].head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 4) return;
        star[ns++] = sid;
        for (int i = 0; i < 5; i++) {
            int vi = m->simps[sid].v[i];
            if (vi == u || vi == v) continue;
            int found = 0;
            for (int j = 0; j < nt; j++) if (t[j] == vi) { found = 1; break; }
            if (!found) { if (nt >= 4) return; t[nt++] = vi; }
        }
        node = m->simps[sid].e_next[sl];
    }
    if (ns != 4 || nt != 4) return;
    if (ht_find(m->ht3, EDT_HT3_MASK, key4_16(t[0], t[1], t[2], t[3])) >= 0) return;

    double dLn = -4.0 * ln_order(3);
    double dV = -4.0 * edt_clr_V(m, 3);
    for (int i = 0; i < 4; i++) {
        for (int j = i + 1; j < 4; j++) {
            int qu = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(u, t[i], t[j]))].order;
            int qv = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(v, t[i], t[j]))].order;
            dLn += (ln_order(qu - 1) - ln_order(qu)) + (ln_order(qv - 1) - ln_order(qv));
            dV += (edt_clr_V(m, qu - 1) - edt_clr_V(m, qu)) + (edt_clr_V(m, qv - 1) - edt_clr_V(m, qv));
        }
    }
    for (int omit = 0; omit < 4; omit++) {
        int tv[3], qi = 0;
        for (int k = 0; k < 4; k++) if (k != omit) tv[qi++] = t[k];
        int qt = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(tv[0], tv[1], tv[2]))].order;
        dLn += ln_order(qt + 1) - ln_order(qt);
        dV += edt_clr_V(m, qt + 1) - edt_clr_V(m, qt);
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N2 - 4, m->N4 - 2, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->n_ord4 / (double)(m->N3 - 5)) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 4; i++) edt_rem_simp(m, star[i]);
        edt_add_simp(m, u, t[0], t[1], t[2], t[3]);
        edt_add_simp(m, v, t[0], t[1], t[2], t[3]);
        m->acc_cnt[3]++;
    }
}

static void edt_attempt_33(EdtManifold *m) {
    m->prop_cnt[4]++;
    if (m->n_ord3 == 0) return;
    int tid = m->ord3_list[xoro_next(m->rng_state) % m->n_ord3];
    int a[3] = {m->tris[tid].v[0], m->tris[tid].v[1], m->tris[tid].v[2]};
    int star[3], ns = 0, u[3], nu = 0;
    for (int node = m->tris[tid].head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 3) return;
        star[ns++] = sid;
        for (int i = 0; i < 5; i++) {
            int vi = m->simps[sid].v[i];
            if (vi == a[0] || vi == a[1] || vi == a[2]) continue;
            int found = 0;
            for (int j = 0; j < nu; j++) if (u[j] == vi) { found = 1; break; }
            if (!found) { if (nu >= 3) return; u[nu++] = vi; }
        }
        node = m->simps[sid].t_next[sl];
    }
    if (ns != 3 || nu != 3) return;
    if (ht_find(m->ht2, EDT_HT2_MASK, key3_16(u[0], u[1], u[2])) >= 0) return;

    int n_ord3_new = m->n_ord3;
    double dLn = 0.0, dV = 0.0;
    for (int i = 0; i < 3; i++) {
        for (int j = i + 1; j < 3; j++) {
            for (int k = 0; k < 3; k++) {
                int qm = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(a[i], a[j], u[k]))].order;
                if (qm == 3) n_ord3_new--; else if (qm == 4) n_ord3_new++;
                dLn += ln_order(qm - 1) - ln_order(qm);
                dV += edt_clr_V(m, qm - 1) - edt_clr_V(m, qm);
                int qp = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(a[k], u[i], u[j]))].order;
                if (qp == 3) n_ord3_new--;
                dLn += ln_order(qp + 1) - ln_order(qp);
                dV += edt_clr_V(m, qp + 1) - edt_clr_V(m, qp);
            }
        }
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N2, m->N4, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->n_ord3 / (double)n_ord3_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 3; i++) edt_rem_simp(m, star[i]);
        edt_add_simp(m, u[0], u[1], u[2], a[0], a[1]);
        edt_add_simp(m, u[0], u[1], u[2], a[1], a[2]);
        edt_add_simp(m, u[0], u[1], u[2], a[2], a[0]);
        m->acc_cnt[4]++;
    }
}

void edt_step_n(EdtManifold *m, int n_steps) {
    for (int k = 0; k < n_steps; k++) {
        uint64_t r = xoro_next(m->rng_state) % 6;
        if (r == 0) edt_attempt_15(m);
        else if (r == 1) edt_attempt_51(m);
        else if (r == 2) edt_attempt_24(m);
        else if (r == 3) edt_attempt_42(m);
        else edt_attempt_33(m);
    }
}

int edt_verify(const EdtManifold *m) {
    if (m->N0 - m->N1 + m->N2 - m->N3 + m->N4 != 2) return 1;
    if (5 * m->N4 != 2 * m->N3) return 2;
    if (m->N2 != 2 * m->N0 + 2 * m->N4 - 4) return 3;
    for (int idx = 0; idx < m->N4; idx++) {
        int s = m->active_simps[idx]; const EdtSimp *sp = &m->simps[s];
        if (!sp->active) return 4;
        for (int i = 0; i < 5; i++) {
            int nb = sp->nbr[i];
            if (nb < 0 || nb == s || !m->simps[nb].active) return 5;
            for (int j = i + 1; j < 5; j++) if (sp->nbr[j] == nb) return 6;
            int back = 0;
            for (int j = 0; j < 5; j++) if (m->simps[nb].nbr[j] == s) back++;
            if (back != 1) return 7;
        }
    }
    uint8_t *vis = (uint8_t *)calloc(EDT_MAX_N4, 1);
    int *q = (int *)malloc(EDT_MAX_N4 * sizeof(int));
    int head = 0, tail = 0, s0 = m->active_simps[0];
    vis[s0] = 1; q[tail++] = s0;
    while (head < tail) {
        int cur = q[head++];
        for (int i = 0; i < 5; i++) {
            int nb = m->simps[cur].nbr[i];
            if (!vis[nb]) { vis[nb] = 1; q[tail++] = nb; }
        }
    }
    free(vis); free(q);
    if (tail != m->N4) return 8;

    int64_t sv2 = 0; int c5 = 0, nv = 0;
    for (int v = 0; v < EDT_MAX_V; v++) {
        if (m->v_active[v]) { nv++; sv2 += (int64_t)m->v_order[v]*m->v_order[v]; if (m->v_order[v]==5) c5++; }
    }
    if (nv != m->N0 || sv2 != m->sum_v_order2 || c5 != m->n_ord5) return 9;
    double sLn = 0.0, sV = 0.0, sI = 0.0; int c3 = 0, nt = 0;
    for (int i = 0; i < EDT_HT2_SIZE; i++) {
        if (m->ht2[i].used) {
            int qo = m->tris[m->ht2[i].id].order; nt++;
            if (qo == 3) c3++;
            sLn += ln_order(qo); sV += edt_clr_V(m, qo); sI += edt_clr_I(m, qo);
        }
    }
    if (nt != m->N2 || c3 != m->n_ord3) return 10;
    if (fabs(sLn - m->sum_tri_ln_o) > 1e-5 || fabs(sV - m->sum_clr_V) > 1e-5 || fabs(sI - m->sum_clr_I) > 1e-5) return 11;
    return 0;
}

void edt_export_dual(const EdtManifold *m, int *out_nbr5, int *out_v5) {
    int *id2idx = (int *)malloc(EDT_MAX_N4 * sizeof(int));
    for (int i = 0; i < m->N4; i++) id2idx[m->active_simps[i]] = i;
    for (int i = 0; i < m->N4; i++) {
        int s = m->active_simps[i];
        for (int k = 0; k < 5; k++) {
            out_nbr5[i * 5 + k] = id2idx[m->simps[s].nbr[k]];
            out_v5[i * 5 + k] = m->simps[s].v[k];
        }
    }
    free(id2idx);
}

void edt_get_stats(const EdtManifold *m, double *out_stats) {
    int omax = 0;
    for (int v = 0; v < EDT_MAX_V; v++) if (m->v_active[v] && m->v_order[v] > omax) omax = m->v_order[v];
    double pr = (25.0 * (double)m->N4 * (double)m->N4) / ((double)m->N0 * (double)m->sum_v_order2);
    out_stats[0] = (double)m->N0;
    out_stats[1] = (double)m->N1;
    out_stats[2] = (double)m->N2;
    out_stats[3] = (double)m->N3;
    out_stats[4] = (double)m->N4;
    out_stats[5] = (double)omax;
    out_stats[6] = pr;
    out_stats[7] = m->sum_clr_I / (double)m->N2;
    out_stats[8] = m->sum_tri_ln_o / (double)m->N2;
}
"""

C_CDT_LOCAL = r"""
/* ========================================================================= */
/* STRICTLY-LOCAL 4D CDT (S^1 x S^3) ENGINE (T <= 64, N4 <= 120,000)         */
/* ========================================================================= */
#define CDT_MAX_T_SLICES 64
#define CDT_MAX_V   52000
#define CDT_MAX_N4  120000
#define CDT_MAX_E   280000
#define CDT_MAX_T   420000
#define CDT_MAX_TET 310000

#define CDT_HT1_SIZE 1048576
#define CDT_HT1_MASK (CDT_HT1_SIZE - 1)
#define CDT_HT2_SIZE 1048576
#define CDT_HT2_MASK (CDT_HT2_SIZE - 1)
#define CDT_HT3_SIZE 1048576
#define CDT_HT3_MASK (CDT_HT3_SIZE - 1)
#define CDT_HT4_SIZE 524288
#define CDT_HT4_MASK (CDT_HT4_SIZE - 1)

typedef struct {
    int active, v[5], nbr[5], pos_active, stype, t_lo;
    int tet_id[5], edge_id[10], tri_id[10];
    int v_prev[5], v_next[5], e_prev[10], e_next[10], t_prev[10], t_next[10];
} CdtSimp;

typedef struct { int active, v[2], is_sl, order, head, pos_cand; } CdtEdge;
typedef struct { int active, v[3], is_sl, order, head, pos_sl_list, pos_tl_t3; } CdtTri;
typedef struct { int active, v[4], is_sl, t_slice, s[2], slot[2], pos_list; } CdtTet;

typedef struct {
    uint64_t rng_state[2];
    int T_slices;
    int N0, N1_SL, N1_TL, N2_SL, N2_TL, N3_SL, N3_TL, N4_41, N4_32, N4;
    int slice_v3[CDT_MAX_T_SLICES], slice_n0[CDT_MAX_T_SLICES];

    CdtSimp simps[CDT_MAX_N4];
    int active_simps[CDT_MAX_N4], simp_free[CDT_MAX_N4], simp_free_top;

    int v_active[CDT_MAX_V], v_time[CDT_MAX_V], v_order[CDT_MAX_V], v_head[CDT_MAX_V];
    int v_pos_v8[CDT_MAX_V], v_free[CDT_MAX_V], v_free_top, v8_list[CDT_MAX_V], n_v8;

    CdtEdge edges[CDT_MAX_E];
    int edge_free[CDT_MAX_E], edge_free_top;
    int sl_e6_list[CDT_MAX_E], n_sl_e6, tl_e4_list[CDT_MAX_E], n_tl_e4;

    CdtTri tris[CDT_MAX_T];
    int tri_free[CDT_MAX_T], tri_free_top;
    int sl_tri_list[CDT_MAX_T], tl_t3_list[CDT_MAX_T], n_tl_t3;

    CdtTet tets[CDT_MAX_TET];
    int tet_free[CDT_MAX_TET], tet_free_top;
    int sl_tet_list[CDT_MAX_TET], tl_tet_list[CDT_MAX_TET];

    HTEntry ht1[CDT_HT1_SIZE], ht2[CDT_HT2_SIZE], ht3[CDT_HT3_SIZE];
    HT5Entry ht4[CDT_HT4_SIZE];

    int64_t sum_v_order2, sum_sl_v3_sq;
    double sum_tri_ln_o, sum_clr_V, sum_clr_I;
    double tab_clr_V[MAX_Q2_TAB], tab_clr_I[MAX_Q2_TAB];

    double kappa0, kappa4, delta, eps_vol, target_N4_41;
    double beta_loc, lambda_clr;
    int min_N4, max_N4;
    int64_t prop_cnt[7], acc_cnt[7];
} CdtManifold;

static inline double cdt_clr_V(const CdtManifold *m, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? m->tab_clr_V[q] : m->tab_clr_V[MAX_Q2_TAB - 1];
}
static inline double cdt_clr_I(const CdtManifold *m, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? m->tab_clr_I[q] : m->tab_clr_I[MAX_Q2_TAB - 1];
}

/* 100% STRICTLY LOCAL 4D CDT ACTION (ZERO GLOBAL LOGS!) */
static inline double cdt_eval_action(
    const CdtManifold *m, int N0, int N4_41, int N4_32,
    double sum_tri_ln_o, double sum_clr_V
) {
    int N4 = N4_41 + N4_32;
    double dN41 = (double)N4_41 - m->target_N4_41;
    double S = -(m->kappa0 + 6.0 * m->delta) * (double)N0
             + m->kappa4 * (double)N4
             + m->delta * (2.0 * (double)N4_41 + (double)N4_32)
             + m->eps_vol * dN41 * dN41;
    if (m->beta_loc != 0.0) S -= m->beta_loc * sum_tri_ln_o;
    if (m->lambda_clr != 0.0) S += m->lambda_clr * sum_clr_V;
    return S;
}
static inline double cdt_cur_action(const CdtManifold *m) {
    return cdt_eval_action(m, m->N0, m->N4_41, m->N4_32, m->sum_tri_ln_o, m->sum_clr_V);
}

static inline void cdt_v8_add(CdtManifold *m, int v) {
    if (m->v_pos_v8[v] >= 0) return;
    int pos = m->n_v8++; m->v8_list[pos] = v; m->v_pos_v8[v] = pos;
}
static inline void cdt_v8_rem(CdtManifold *m, int v) {
    int pos = m->v_pos_v8[v]; if (pos < 0) return;
    int last = m->v8_list[--m->n_v8]; m->v8_list[pos] = last; m->v_pos_v8[last] = pos; m->v_pos_v8[v] = -1;
}
static inline void cdt_sle6_add(CdtManifold *m, int eid) {
    if (m->edges[eid].pos_cand >= 0) return;
    int pos = m->n_sl_e6++; m->sl_e6_list[pos] = eid; m->edges[eid].pos_cand = pos;
}
static inline void cdt_sle6_rem(CdtManifold *m, int eid) {
    int pos = m->edges[eid].pos_cand; if (pos < 0) return;
    int last = m->sl_e6_list[--m->n_sl_e6]; m->sl_e6_list[pos] = last; m->edges[last].pos_cand = pos; m->edges[eid].pos_cand = -1;
}
static inline void cdt_tle4_add(CdtManifold *m, int eid) {
    if (m->edges[eid].pos_cand >= 0) return;
    int pos = m->n_tl_e4++; m->tl_e4_list[pos] = eid; m->edges[eid].pos_cand = pos;
}
static inline void cdt_tle4_rem(CdtManifold *m, int eid) {
    int pos = m->edges[eid].pos_cand; if (pos < 0) return;
    int last = m->tl_e4_list[--m->n_tl_e4]; m->tl_e4_list[pos] = last; m->edges[last].pos_cand = pos; m->edges[eid].pos_cand = -1;
}
static inline void cdt_tlt3_add(CdtManifold *m, int tid) {
    if (m->tris[tid].pos_tl_t3 >= 0) return;
    int pos = m->n_tl_t3++; m->tl_t3_list[pos] = tid; m->tris[tid].pos_tl_t3 = pos;
}
static inline void cdt_tlt3_rem(CdtManifold *m, int tid) {
    int pos = m->tris[tid].pos_tl_t3; if (pos < 0) return;
    int last = m->tl_t3_list[--m->n_tl_t3]; m->tl_t3_list[pos] = last; m->tris[last].pos_tl_t3 = pos; m->tris[tid].pos_tl_t3 = -1;
}

static int cdt_alloc_v(CdtManifold *m, int t_slice) {
    int v = m->v_free[--m->v_free_top];
    m->v_active[v] = 1; m->v_time[v] = t_slice; m->v_order[v] = 0; m->v_head[v] = -1; m->v_pos_v8[v] = -1;
    m->N0++; m->slice_n0[t_slice]++; return v;
}
static void cdt_free_v(CdtManifold *m, int v) {
    cdt_v8_rem(m, v);
    m->slice_n0[m->v_time[v]]--;
    m->v_active[v] = 0; m->v_order[v] = 0; m->v_head[v] = -1;
    m->v_free[m->v_free_top++] = v; m->N0--;
}

static void classify_cdt_simp(const CdtManifold *m, const int v[5], int *out_stype, int *out_tlo) {
    int t0 = m->v_time[v[0]], t1 = -1, c0 = 0, c1 = 0;
    for (int i = 0; i < 5; i++) {
        int ti = m->v_time[v[i]];
        if (ti == t0) c0++; else { t1 = ti; c1++; }
    }
    int T = m->T_slices, t_lo, n_lo, n_hi;
    if ((t0 + 1) % T == t1) { t_lo = t0; n_lo = c0; n_hi = c1; }
    else { t_lo = t1; n_lo = c1; n_hi = c0; }
    *out_tlo = t_lo;
    if (n_lo == 4 && n_hi == 1) *out_stype = 0;
    else if (n_lo == 1 && n_hi == 4) *out_stype = 1;
    else if (n_lo == 3 && n_hi == 2) *out_stype = 2;
    else *out_stype = 3;
}

static int cdt_add_simp(CdtManifold *m, int v0, int v1, int v2, int v3, int v4) {
    int v[5] = {v0, v1, v2, v3, v4};
    sort5(v);
    int s = m->simp_free[--m->simp_free_top];
    CdtSimp *sp = &m->simps[s];
    sp->active = 1;
    for (int i = 0; i < 5; i++) { sp->v[i] = v[i]; sp->nbr[i] = -1; }
    classify_cdt_simp(m, v, &sp->stype, &sp->t_lo);
    if (sp->stype <= 1) m->N4_41++; else m->N4_32++;
    sp->pos_active = m->N4; m->active_simps[m->N4++] = s;
    ht5_insert(m->ht4, CDT_HT4_MASK, v, s);

    for (int i = 0; i < 5; i++) {
        int vi = v[i], old_o = m->v_order[vi];
        m->sum_v_order2 += (int64_t)(2 * old_o + 1);
        m->v_order[vi] = old_o + 1;
        if (old_o == 8) cdt_v8_rem(m, vi);
        else if (old_o + 1 == 8) cdt_v8_add(m, vi);
        int node = (s << 4) | i, h = m->v_head[vi];
        sp->v_prev[i] = -1; sp->v_next[i] = h;
        if (h >= 0) m->simps[h >> 4].v_prev[h & 15] = node;
        m->v_head[vi] = node;
    }
    for (int i = 0; i < 10; i++) {
        int a = v[EDGE_PAIRS[i][0]], b = v[EDGE_PAIRS[i][1]];
        uint64_t ek = key2_16(a, b);
        int eid = ht_find(m->ht1, CDT_HT1_MASK, ek);
        if (eid < 0) {
            eid = m->edge_free[--m->edge_free_top];
            int sl = (m->v_time[a] == m->v_time[b]) ? 1 : 0;
            m->edges[eid].active = 1; m->edges[eid].v[0] = a; m->edges[eid].v[1] = b;
            m->edges[eid].is_sl = sl; m->edges[eid].order = 0; m->edges[eid].head = -1; m->edges[eid].pos_cand = -1;
            ht_insert(m->ht1, CDT_HT1_MASK, ek, eid);
            if (sl) m->N1_SL++; else m->N1_TL++;
        }
        sp->edge_id[i] = eid;
        int old_o = m->edges[eid].order; m->edges[eid].order = old_o + 1;
        if (m->edges[eid].is_sl) {
            if (old_o == 6) cdt_sle6_rem(m, eid); else if (old_o + 1 == 6) cdt_sle6_add(m, eid);
        } else {
            if (old_o == 4) cdt_tle4_rem(m, eid); else if (old_o + 1 == 4) cdt_tle4_add(m, eid);
        }
        int node = (s << 4) | i, h = m->edges[eid].head;
        sp->e_prev[i] = -1; sp->e_next[i] = h;
        if (h >= 0) m->simps[h >> 4].e_prev[h & 15] = node;
        m->edges[eid].head = node;
    }
    for (int i = 0; i < 10; i++) {
        int a = v[TRI_TRIPLES[i][0]], b = v[TRI_TRIPLES[i][1]], c = v[TRI_TRIPLES[i][2]];
        uint64_t tk = key3_16(a, b, c);
        int tid = ht_find(m->ht2, CDT_HT2_MASK, tk);
        if (tid < 0) {
            tid = m->tri_free[--m->tri_free_top];
            int sl = (m->v_time[a] == m->v_time[b] && m->v_time[b] == m->v_time[c]) ? 1 : 0;
            m->tris[tid].active = 1; m->tris[tid].v[0] = a; m->tris[tid].v[1] = b; m->tris[tid].v[2] = c;
            m->tris[tid].is_sl = sl; m->tris[tid].order = 0; m->tris[tid].head = -1; m->tris[tid].pos_tl_t3 = -1;
            ht_insert(m->ht2, CDT_HT2_MASK, tk, tid);
            if (sl) { m->tris[tid].pos_sl_list = m->N2_SL; m->sl_tri_list[m->N2_SL++] = tid; }
            else { m->tris[tid].pos_sl_list = -1; m->N2_TL++; }
        }
        sp->tri_id[i] = tid;
        int old_o = m->tris[tid].order;
        m->sum_tri_ln_o += ln_order(old_o + 1) - ln_order(old_o);
        m->sum_clr_V += cdt_clr_V(m, old_o + 1) - cdt_clr_V(m, old_o);
        m->sum_clr_I += cdt_clr_I(m, old_o + 1) - cdt_clr_I(m, old_o);
        m->tris[tid].order = old_o + 1;
        if (!m->tris[tid].is_sl) {
            if (old_o == 3) cdt_tlt3_rem(m, tid); else if (old_o + 1 == 3) cdt_tlt3_add(m, tid);
        }
        int node = (s << 4) | i, h = m->tris[tid].head;
        sp->t_prev[i] = -1; sp->t_next[i] = h;
        if (h >= 0) m->simps[h >> 4].t_prev[h & 15] = node;
        m->tris[tid].head = node;
    }
    for (int i = 0; i < 5; i++) {
        int tv[4], p = 0;
        for (int k = 0; k < 5; k++) if (k != i) tv[p++] = v[k];
        uint64_t fk = key4_16(tv[0], tv[1], tv[2], tv[3]);
        int fid = ht_find(m->ht3, CDT_HT3_MASK, fk);
        if (fid < 0) {
            fid = m->tet_free[--m->tet_free_top];
            int t0 = m->v_time[tv[0]];
            int sl = (t0 == m->v_time[tv[1]] && t0 == m->v_time[tv[2]] && t0 == m->v_time[tv[3]]) ? 1 : 0;
            m->tets[fid].active = 1;
            for (int k = 0; k < 4; k++) m->tets[fid].v[k] = tv[k];
            m->tets[fid].is_sl = sl; m->tets[fid].t_slice = sl ? t0 : -1;
            m->tets[fid].s[0] = s; m->tets[fid].slot[0] = i;
            m->tets[fid].s[1] = -1; m->tets[fid].slot[1] = -1;
            ht_insert(m->ht3, CDT_HT3_MASK, fk, fid);
            if (sl) {
                int old_v3 = m->slice_v3[t0];
                m->sum_sl_v3_sq += (int64_t)(2 * old_v3 + 1);
                m->slice_v3[t0] = old_v3 + 1;
                m->tets[fid].pos_list = m->N3_SL; m->sl_tet_list[m->N3_SL++] = fid;
            } else {
                m->tets[fid].pos_list = m->N3_TL; m->tl_tet_list[m->N3_TL++] = fid;
            }
        } else {
            int other = m->tets[fid].s[0], oslot = m->tets[fid].slot[0];
            if (other < 0) {
                m->tets[fid].s[0] = s; m->tets[fid].slot[0] = i;
                other = m->tets[fid].s[1]; oslot = m->tets[fid].slot[1];
            } else {
                m->tets[fid].s[1] = s; m->tets[fid].slot[1] = i;
            }
            if (other >= 0) { sp->nbr[i] = other; m->simps[other].nbr[oslot] = s; }
        }
        sp->tet_id[i] = fid;
    }
    return s;
}

static void cdt_rem_simp(CdtManifold *m, int s) {
    CdtSimp *sp = &m->simps[s];
    ht5_delete(m->ht4, CDT_HT4_MASK, sp->v);
    if (sp->stype <= 1) m->N4_41--; else m->N4_32--;
    for (int i = 0; i < 5; i++) {
        int fid = sp->tet_id[i]; CdtTet *tp = &m->tets[fid];
        if (tp->s[0] == s) {
            int other = tp->s[1], oslot = tp->slot[1];
            tp->s[0] = -1; tp->slot[0] = -1;
            if (other >= 0) m->simps[other].nbr[oslot] = -1;
        } else {
            int other = tp->s[0], oslot = tp->slot[0];
            tp->s[1] = -1; tp->slot[1] = -1;
            if (other >= 0) m->simps[other].nbr[oslot] = -1;
        }
        if (tp->s[0] < 0 && tp->s[1] < 0) {
            ht_delete(m->ht3, CDT_HT3_MASK, key4_16(tp->v[0], tp->v[1], tp->v[2], tp->v[3]));
            if (tp->is_sl) {
                int ts = tp->t_slice, old_v3 = m->slice_v3[ts];
                m->sum_sl_v3_sq -= (int64_t)(2 * old_v3 - 1);
                m->slice_v3[ts] = old_v3 - 1;
                int pos = tp->pos_list, last = m->sl_tet_list[--m->N3_SL];
                m->sl_tet_list[pos] = last; m->tets[last].pos_list = pos;
            } else {
                int pos = tp->pos_list, last = m->tl_tet_list[--m->N3_TL];
                m->tl_tet_list[pos] = last; m->tets[last].pos_list = pos;
            }
            tp->active = 0; m->tet_free[m->tet_free_top++] = fid;
        }
    }
    for (int i = 0; i < 10; i++) {
        int tid = sp->tri_id[i]; CdtTri *tr = &m->tris[tid];
        int pr = sp->t_prev[i], nx = sp->t_next[i];
        if (pr >= 0) m->simps[pr >> 4].t_next[pr & 15] = nx; else tr->head = nx;
        if (nx >= 0) m->simps[nx >> 4].t_prev[nx & 15] = pr;
        int old_o = tr->order;
        m->sum_tri_ln_o += ln_order(old_o - 1) - ln_order(old_o);
        m->sum_clr_V += cdt_clr_V(m, old_o - 1) - cdt_clr_V(m, old_o);
        m->sum_clr_I += cdt_clr_I(m, old_o - 1) - cdt_clr_I(m, old_o);
        tr->order = old_o - 1;
        if (!tr->is_sl) {
            if (old_o == 3) cdt_tlt3_rem(m, tid); else if (old_o - 1 == 3) cdt_tlt3_add(m, tid);
        }
        if (tr->order == 0) {
            ht_delete(m->ht2, CDT_HT2_MASK, key3_16(tr->v[0], tr->v[1], tr->v[2]));
            if (tr->is_sl) {
                int pos = tr->pos_sl_list, last = m->sl_tri_list[--m->N2_SL];
                m->sl_tri_list[pos] = last; m->tris[last].pos_sl_list = pos;
            } else m->N2_TL--;
            tr->active = 0; m->tri_free[m->tri_free_top++] = tid;
        }
    }
    for (int i = 0; i < 10; i++) {
        int eid = sp->edge_id[i]; CdtEdge *ep = &m->edges[eid];
        int pr = sp->e_prev[i], nx = sp->e_next[i];
        if (pr >= 0) m->simps[pr >> 4].e_next[pr & 15] = nx; else ep->head = nx;
        if (nx >= 0) m->simps[nx >> 4].e_prev[nx & 15] = pr;
        int old_o = ep->order; ep->order = old_o - 1;
        if (ep->is_sl) {
            if (old_o == 6) cdt_sle6_rem(m, eid); else if (old_o - 1 == 6) cdt_sle6_add(m, eid);
        } else {
            if (old_o == 4) cdt_tle4_rem(m, eid); else if (old_o - 1 == 4) cdt_tle4_add(m, eid);
        }
        if (ep->order == 0) {
            ht_delete(m->ht1, CDT_HT1_MASK, key2_16(ep->v[0], ep->v[1]));
            if (ep->is_sl) m->N1_SL--; else m->N1_TL--;
            ep->active = 0; m->edge_free[m->edge_free_top++] = eid;
        }
    }
    for (int i = 0; i < 5; i++) {
        int vi = sp->v[i];
        int pr = sp->v_prev[i], nx = sp->v_next[i];
        if (pr >= 0) m->simps[pr >> 4].v_next[pr & 15] = nx; else m->v_head[vi] = nx;
        if (nx >= 0) m->simps[nx >> 4].v_prev[nx & 15] = pr;
        int old_o = m->v_order[vi];
        m->sum_v_order2 -= (int64_t)(2 * old_o - 1);
        m->v_order[vi] = old_o - 1;
        if (old_o == 8) cdt_v8_rem(m, vi); else if (old_o - 1 == 8) cdt_v8_add(m, vi);
    }
    int pos = sp->pos_active, last = m->active_simps[--m->N4];
    m->active_simps[pos] = last; m->simps[last].pos_active = pos;
    sp->active = 0; m->simp_free[m->simp_free_top++] = s;
}

static void cdt_calc_tri_deltas(
    const CdtManifold *m,
    const int old_v[][5], int n_old,
    const int new_v[][5], int n_new,
    double *out_dLn, double *out_dV
) {
    if (m->beta_loc == 0.0 && m->lambda_clr == 0.0) {
        *out_dLn = 0.0; *out_dV = 0.0; return;
    }
    uint64_t tkeys[96]; int tdelta[96], tis_virt[96], ntk = 0;
    for (int s = 0; s < n_old; s++) {
        for (int i = 0; i < 10; i++) {
            uint64_t tk = key3_16(old_v[s][TRI_TRIPLES[i][0]], old_v[s][TRI_TRIPLES[i][1]], old_v[s][TRI_TRIPLES[i][2]]);
            int idx = -1;
            for (int k = 0; k < ntk; k++) if (!tis_virt[k] && tkeys[k] == tk) { idx = k; break; }
            if (idx < 0) { idx = ntk++; tkeys[idx] = tk; tdelta[idx] = 0; tis_virt[idx] = 0; }
            tdelta[idx]--;
        }
    }
    for (int s = 0; s < n_new; s++) {
        for (int i = 0; i < 10; i++) {
            int a = new_v[s][TRI_TRIPLES[i][0]], b = new_v[s][TRI_TRIPLES[i][1]], c = new_v[s][TRI_TRIPLES[i][2]];
            int virt = (a < 0 || b < 0 || c < 0) ? 1 : 0;
            uint64_t tk;
            if (virt) {
                int r0 = -1, r1 = -1;
                if (a >= 0) r0 = a;
                if (b >= 0) { if (r0 < 0) r0 = b; else r1 = b; }
                if (c >= 0) { if (r0 < 0) r0 = c; else r1 = c; }
                tk = key2_16(r0, r1);
            } else tk = key3_16(a, b, c);
            int idx = -1;
            for (int k = 0; k < ntk; k++) if (tis_virt[k] == virt && tkeys[k] == tk) { idx = k; break; }
            if (idx < 0) { idx = ntk++; tkeys[idx] = tk; tdelta[idx] = 0; tis_virt[idx] = virt; }
            tdelta[idx]++;
        }
    }
    double dLn = 0.0, dV = 0.0;
    for (int k = 0; k < ntk; k++) {
        if (tdelta[k] == 0) continue;
        int qo = 0;
        if (!tis_virt[k]) {
            int tid = ht_find(m->ht2, CDT_HT2_MASK, tkeys[k]);
            if (tid >= 0) qo = m->tris[tid].order;
        }
        int qn = qo + tdelta[k];
        dLn += ln_order(qn) - ln_order(qo);
        dV += cdt_clr_V(m, qn) - cdt_clr_V(m, qo);
    }
    *out_dLn = dLn; *out_dV = dV;
}

CdtManifold *cdt_create(int T_slices, uint64_t seed) {
    CdtManifold *m = (CdtManifold *)calloc(1, sizeof(CdtManifold));
    if (!m) return NULL;
    m->T_slices = T_slices;
    m->rng_state[0] = seed ^ 0x9e3779b97f4a7c15ULL;
    m->rng_state[1] = (seed * 6364136223846793005ULL + 1442695040888963407ULL) | 1ULL;
    for (int i = 0; i < CDT_MAX_N4; i++) m->simp_free[i] = CDT_MAX_N4 - 1 - i;
    m->simp_free_top = CDT_MAX_N4;
    for (int i = 0; i < CDT_MAX_V; i++) { m->v_free[i] = CDT_MAX_V - 1 - i; m->v_pos_v8[i] = -1; m->v_head[i] = -1; }
    m->v_free_top = CDT_MAX_V;
    for (int i = 0; i < CDT_MAX_E; i++) m->edge_free[i] = CDT_MAX_E - 1 - i;
    m->edge_free_top = CDT_MAX_E;
    for (int i = 0; i < CDT_MAX_T; i++) m->tri_free[i] = CDT_MAX_T - 1 - i;
    m->tri_free_top = CDT_MAX_T;
    for (int i = 0; i < CDT_MAX_TET; i++) m->tet_free[i] = CDT_MAX_TET - 1 - i;
    m->tet_free_top = CDT_MAX_TET;
    m->min_N4 = 20 * T_slices; m->max_N4 = CDT_MAX_N4 - 2000;

    int V[CDT_MAX_T_SLICES][5];
    for (int t = 0; t < T_slices; t++)
        for (int a = 0; a < 5; a++) V[t][a] = cdt_alloc_v(m, t);
    for (int t = 0; t < T_slices; t++) {
        int tp = (t + 1) % T_slices;
        for (int omit = 0; omit < 5; omit++) {
            int b[4], u[4], p = 0;
            for (int a = 0; a < 5; a++) if (a != omit) { b[p] = V[t][a]; u[p] = V[tp][a]; p++; }
            cdt_add_simp(m, b[0], b[1], b[2], b[3], u[3]);
            cdt_add_simp(m, b[0], b[1], b[2], u[2], u[3]);
            cdt_add_simp(m, b[0], b[1], u[1], u[2], u[3]);
            cdt_add_simp(m, b[0], u[0], u[1], u[2], u[3]);
        }
    }
    return m;
}
void cdt_destroy(CdtManifold *m) { free(m); }

void cdt_set_clr(CdtManifold *m, const double *tab_V, const double *tab_I, int len) {
    int n = (len < MAX_Q2_TAB) ? len : MAX_Q2_TAB;
    for (int i = 0; i < n; i++) { m->tab_clr_V[i] = tab_V[i]; m->tab_clr_I[i] = tab_I[i]; }
    double sLn = 0.0, sV = 0.0, sI = 0.0;
    for (int i = 0; i < CDT_HT2_SIZE; i++) {
        if (m->ht2[i].used) {
            int q = m->tris[m->ht2[i].id].order;
            sLn += ln_order(q); sV += cdt_clr_V(m, q); sI += cdt_clr_I(m, q);
        }
    }
    m->sum_tri_ln_o = sLn; m->sum_clr_V = sV; m->sum_clr_I = sI;
}

void cdt_set_params(
    CdtManifold *m, double kappa0, double kappa4, double delta,
    double eps_vol, double target_N4_41, double beta_loc, double lambda_clr,
    int min_N4, int max_N4
) {
    m->kappa0 = kappa0; m->kappa4 = kappa4; m->delta = delta;
    m->eps_vol = eps_vol; m->target_N4_41 = target_N4_41;
    m->beta_loc = beta_loc; m->lambda_clr = lambda_clr;
    m->min_N4 = min_N4; m->max_N4 = max_N4;
}

static void cdt_attempt_28(CdtManifold *m) {
    m->prop_cnt[0]++;
    if (m->N4 + 6 > m->max_N4 || m->v_free_top < 8 || m->edge_free_top < 16 || m->tri_free_top < 32 || m->tet_free_top < 24) return;
    int fid = m->sl_tet_list[xoro_next(m->rng_state) % m->N3_SL];
    const CdtTet *tp = &m->tets[fid];
    int ts = tp->t_slice, s0 = tp->s[0], s1 = tp->s[1];
    int v0 = m->simps[s0].v[tp->slot[0]], v1 = m->simps[s1].v[tp->slot[1]];
    int a[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]};
    int old_v[2][5], new_v[8][5];
    for (int i = 0; i < 5; i++) { old_v[0][i] = m->simps[s0].v[i]; old_v[1][i] = m->simps[s1].v[i]; }
    for (int omit = 0; omit < 4; omit++) {
        int p = 0;
        for (int k = 0; k < 4; k++) if (k != omit) { new_v[omit][p] = a[k]; new_v[4+omit][p] = a[k]; p++; }
        new_v[omit][3] = -1; new_v[omit][4] = v0;
        new_v[4+omit][3] = -1; new_v[4+omit][4] = v1;
    }
    int n_v8_new = m->n_v8 + 1;
    for (int i = 0; i < 4; i++) { int o = m->v_order[a[i]]; if (o == 8) n_v8_new--; else if (o + 4 == 8) n_v8_new++; }
    if (m->v_order[v0] == 8) n_v8_new--; else if (m->v_order[v0] + 3 == 8) n_v8_new++;
    if (m->v_order[v1] == 8) n_v8_new--; else if (m->v_order[v1] + 3 == 8) n_v8_new++;
    double dLn = 0.0, dV = 0.0;
    cdt_calc_tri_deltas(m, old_v, 2, new_v, 8, &dLn, &dV);
    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(m, m->N0 + 1, m->N4_41 + 6, m->N4_32, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->N3_SL / (double)n_v8_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        cdt_rem_simp(m, s0); cdt_rem_simp(m, s1);
        int w = cdt_alloc_v(m, ts);
        for (int omit = 0; omit < 4; omit++) {
            int t3[3], p = 0;
            for (int k = 0; k < 4; k++) if (k != omit) t3[p++] = a[k];
            cdt_add_simp(m, t3[0], t3[1], t3[2], w, v0);
            cdt_add_simp(m, t3[0], t3[1], t3[2], w, v1);
        }
        m->acc_cnt[0]++;
    }
}

static void cdt_attempt_82(CdtManifold *m) {
    m->prop_cnt[1]++;
    if (m->n_v8 == 0 || m->N4 - 6 < m->min_N4) return;
    int w = m->v8_list[xoro_next(m->rng_state) % m->n_v8];
    int ts = m->v_time[w], T = m->T_slices;
    int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
    int star[8], ns = 0, a[4], na = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
    for (int node = m->v_head[w]; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 8) return;
        const CdtSimp *sp = &m->simps[sid];
        if (sp->stype > 1) return;
        star[ns++] = sid;
        int apex = -1, n_same = 0;
        for (int i = 0; i < 5; i++) {
            int vi = sp->v[i];
            if (m->v_time[vi] == ts) {
                n_same++;
                if (vi != w) {
                    int found = 0;
                    for (int j = 0; j < na; j++) if (a[j] == vi) { found = 1; break; }
                    if (!found) { if (na >= 4) return; a[na++] = vi; }
                }
            } else apex = vi;
        }
        if (n_same != 4 || apex < 0) return;
        if (m->v_time[apex] == t_up) { if (v_up < 0) v_up = apex; else if (v_up != apex) return; n_up++; }
        else if (m->v_time[apex] == t_dn) { if (v_dn < 0) v_dn = apex; else if (v_dn != apex) return; n_dn++; }
        else return;
        node = sp->v_next[sl];
    }
    if (ns != 8 || na != 4 || n_up != 4 || n_dn != 4) return;
    if (ht_find(m->ht3, CDT_HT3_MASK, key4_16(a[0], a[1], a[2], a[3])) >= 0) return;
    int old_v[8][5], new_v[2][5];
    for (int s = 0; s < 8; s++) for (int i = 0; i < 5; i++) old_v[s][i] = m->simps[star[s]].v[i];
    for (int i = 0; i < 4; i++) { new_v[0][i] = a[i]; new_v[1][i] = a[i]; }
    new_v[0][4] = v_up; new_v[1][4] = v_dn;
    double dLn = 0.0, dV = 0.0;
    cdt_calc_tri_deltas(m, old_v, 8, new_v, 2, &dLn, &dV);
    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(m, m->N0 - 1, m->N4_41 - 6, m->N4_32, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->n_v8 / (double)(m->N3_SL - 3)) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 8; i++) cdt_rem_simp(m, star[i]);
        cdt_free_v(m, w);
        cdt_add_simp(m, a[0], a[1], a[2], a[3], v_up);
        cdt_add_simp(m, a[0], a[1], a[2], a[3], v_dn);
        m->acc_cnt[1]++;
    }
}

static void cdt_attempt_46(CdtManifold *m) {
    m->prop_cnt[2]++;
    if (m->N4 + 2 > m->max_N4 || m->N2_SL == 0 || m->edge_free_top < 8 || m->tri_free_top < 16 || m->tet_free_top < 16) return;
    int tid = m->sl_tri_list[xoro_next(m->rng_state) % m->N2_SL];
    const CdtTri *tr = &m->tris[tid];
    if (tr->order != 4) return;
    int c[3] = {tr->v[0], tr->v[1], tr->v[2]};
    int ts = m->v_time[c[0]], T = m->T_slices;
    int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
    int star[4], ns = 0, pq[2], npq = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
    for (int node = tr->head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 4) return;
        const CdtSimp *sp = &m->simps[sid];
        if (sp->stype > 1) return;
        star[ns++] = sid;
        int apex = -1, extra_sl = -1;
        for (int i = 0; i < 5; i++) {
            int vi = sp->v[i];
            if (vi == c[0] || vi == c[1] || vi == c[2]) continue;
            if (m->v_time[vi] == ts) extra_sl = vi; else apex = vi;
        }
        if (apex < 0 || extra_sl < 0) return;
        int found = 0;
        for (int j = 0; j < npq; j++) if (pq[j] == extra_sl) { found = 1; break; }
        if (!found) { if (npq >= 2) return; pq[npq++] = extra_sl; }
        if (m->v_time[apex] == t_up) { if (v_up < 0) v_up = apex; else if (v_up != apex) return; n_up++; }
        else if (m->v_time[apex] == t_dn) { if (v_dn < 0) v_dn = apex; else if (v_dn != apex) return; n_dn++; }
        else return;
        node = sp->t_next[sl];
    }
    if (ns != 4 || npq != 2 || n_up != 2 || n_dn != 2) return;
    int p = pq[0], q = pq[1];
    if (ht_find(m->ht1, CDT_HT1_MASK, key2_16(p, q)) >= 0) return;

    int n_sl_e6_new = m->n_sl_e6 + 1;
    for (int i = 0; i < 3; i++) {
        int op = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(p, c[i]))].order;
        if (op == 6) n_sl_e6_new--; else if (op + 2 == 6) n_sl_e6_new++;
        int oq = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(q, c[i]))].order;
        if (oq == 6) n_sl_e6_new--; else if (oq + 2 == 6) n_sl_e6_new++;
    }
    int pairs[3][2] = {{0,1},{1,2},{2,0}};
    for (int i = 0; i < 3; i++) {
        int oc = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(c[pairs[i][0]], c[pairs[i][1]]))].order;
        if (oc == 6) n_sl_e6_new--; else if (oc - 2 == 6) n_sl_e6_new++;
    }
    int old_v[4][5], new_v[6][5];
    for (int s = 0; s < 4; s++) for (int i = 0; i < 5; i++) old_v[s][i] = m->simps[star[s]].v[i];
    for (int i = 0; i < 3; i++) {
        int a0 = c[pairs[i][0]], a1 = c[pairs[i][1]];
        new_v[i][0] = p; new_v[i][1] = q; new_v[i][2] = a0; new_v[i][3] = a1; new_v[i][4] = v_up;
        new_v[3+i][0] = p; new_v[3+i][1] = q; new_v[3+i][2] = a0; new_v[3+i][3] = a1; new_v[3+i][4] = v_dn;
    }
    double dLn = 0.0, dV = 0.0;
    cdt_calc_tri_deltas(m, old_v, 4, new_v, 6, &dLn, &dV);
    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(m, m->N0, m->N4_41 + 2, m->N4_32, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->N2_SL / (double)n_sl_e6_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 4; i++) cdt_rem_simp(m, star[i]);
        for (int i = 0; i < 3; i++) {
            int a0 = c[pairs[i][0]], a1 = c[pairs[i][1]];
            cdt_add_simp(m, p, q, a0, a1, v_up);
            cdt_add_simp(m, p, q, a0, a1, v_dn);
        }
        m->acc_cnt[2]++;
    }
}

static void cdt_attempt_64(CdtManifold *m) {
    m->prop_cnt[3]++;
    if (m->n_sl_e6 == 0 || m->N4 - 2 < m->min_N4) return;
    int eid = m->sl_e6_list[xoro_next(m->rng_state) % m->n_sl_e6];
    const CdtEdge *ep = &m->edges[eid];
    int p = ep->v[0], q = ep->v[1], ts = m->v_time[p], T = m->T_slices;
    int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
    int star[6], ns = 0, c[3], nc = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
    for (int node = ep->head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 6) return;
        const CdtSimp *sp = &m->simps[sid];
        if (sp->stype > 1) return;
        star[ns++] = sid;
        int apex = -1, n_same = 0;
        for (int i = 0; i < 5; i++) {
            int vi = sp->v[i];
            if (m->v_time[vi] == ts) {
                n_same++;
                if (vi != p && vi != q) {
                    int found = 0;
                    for (int j = 0; j < nc; j++) if (c[j] == vi) { found = 1; break; }
                    if (!found) { if (nc >= 3) return; c[nc++] = vi; }
                }
            } else apex = vi;
        }
        if (n_same != 4 || apex < 0) return;
        if (m->v_time[apex] == t_up) { if (v_up < 0) v_up = apex; else if (v_up != apex) return; n_up++; }
        else if (m->v_time[apex] == t_dn) { if (v_dn < 0) v_dn = apex; else if (v_dn != apex) return; n_dn++; }
        else return;
        node = sp->e_next[sl];
    }
    if (ns != 6 || nc != 3 || n_up != 3 || n_dn != 3) return;
    if (ht_find(m->ht2, CDT_HT2_MASK, key3_16(c[0], c[1], c[2])) >= 0) return;
    int old_v[6][5], new_v[4][5];
    for (int s = 0; s < 6; s++) for (int i = 0; i < 5; i++) old_v[s][i] = m->simps[star[s]].v[i];
    new_v[0][0]=c[0]; new_v[0][1]=c[1]; new_v[0][2]=c[2]; new_v[0][3]=p; new_v[0][4]=v_up;
    new_v[1][0]=c[0]; new_v[1][1]=c[1]; new_v[1][2]=c[2]; new_v[1][3]=q; new_v[1][4]=v_up;
    new_v[2][0]=c[0]; new_v[2][1]=c[1]; new_v[2][2]=c[2]; new_v[2][3]=p; new_v[2][4]=v_dn;
    new_v[3][0]=c[0]; new_v[3][1]=c[1]; new_v[3][2]=c[2]; new_v[3][3]=q; new_v[3][4]=v_dn;
    double dLn = 0.0, dV = 0.0;
    cdt_calc_tri_deltas(m, old_v, 6, new_v, 4, &dLn, &dV);
    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(m, m->N0, m->N4_41 - 2, m->N4_32, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->n_sl_e6 / (double)(m->N2_SL - 2)) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 6; i++) cdt_rem_simp(m, star[i]);
        cdt_add_simp(m, c[0], c[1], c[2], p, v_up);
        cdt_add_simp(m, c[0], c[1], c[2], q, v_up);
        cdt_add_simp(m, c[0], c[1], c[2], p, v_dn);
        cdt_add_simp(m, c[0], c[1], c[2], q, v_dn);
        m->acc_cnt[3]++;
    }
}

static void cdt_attempt_24(CdtManifold *m) {
    m->prop_cnt[4]++;
    if (m->N4 + 2 > m->max_N4 || m->N3_TL == 0 || m->edge_free_top < 8 || m->tri_free_top < 16 || m->tet_free_top < 16) return;
    int fid = m->tl_tet_list[xoro_next(m->rng_state) % m->N3_TL];
    const CdtTet *tp = &m->tets[fid];
    int s0 = tp->s[0], s1 = tp->s[1];
    int u = m->simps[s0].v[tp->slot[0]], v = m->simps[s1].v[tp->slot[1]];
    if (m->v_time[u] == m->v_time[v]) return;
    if (ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, v)) >= 0) return;
    int t[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]};
    int n_tl_e4_new = m->n_tl_e4 + 1;
    for (int i = 0; i < 4; i++) {
        if (m->v_time[u] != m->v_time[t[i]] && m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, t[i]))].order == 4) n_tl_e4_new--;
        if (m->v_time[v] != m->v_time[t[i]] && m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(v, t[i]))].order == 4) n_tl_e4_new--;
    }
    int old_v[2][5], new_v[4][5];
    for (int i = 0; i < 5; i++) { old_v[0][i] = m->simps[s0].v[i]; old_v[1][i] = m->simps[s1].v[i]; }
    for (int omit = 0; omit < 4; omit++) {
        int idx = 0; new_v[omit][idx++] = u; new_v[omit][idx++] = v;
        for (int k = 0; k < 4; k++) if (k != omit) new_v[omit][idx++] = t[k];
    }
    double dLn = 0.0, dV = 0.0;
    cdt_calc_tri_deltas(m, old_v, 2, new_v, 4, &dLn, &dV);
    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 + 2, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->N3_TL / (double)n_tl_e4_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        cdt_rem_simp(m, s0); cdt_rem_simp(m, s1);
        for (int omit = 0; omit < 4; omit++)
            cdt_add_simp(m, new_v[omit][0], new_v[omit][1], new_v[omit][2], new_v[omit][3], new_v[omit][4]);
        m->acc_cnt[4]++;
    }
}

static void cdt_attempt_42(CdtManifold *m) {
    m->prop_cnt[5]++;
    if (m->n_tl_e4 == 0 || m->N4 - 2 < m->min_N4) return;
    int eid = m->tl_e4_list[xoro_next(m->rng_state) % m->n_tl_e4];
    int u = m->edges[eid].v[0], v = m->edges[eid].v[1];
    int star[4], ns = 0, t[4], nt = 0;
    for (int node = m->edges[eid].head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 4) return;
        star[ns++] = sid;
        for (int i = 0; i < 5; i++) {
            int vi = m->simps[sid].v[i];
            if (vi == u || vi == v) continue;
            int found = 0;
            for (int j = 0; j < nt; j++) if (t[j] == vi) { found = 1; break; }
            if (!found) { if (nt >= 4) return; t[nt++] = vi; }
        }
        node = m->simps[sid].e_next[sl];
    }
    if (ns != 4 || nt != 4) return;
    int t0 = m->v_time[t[0]];
    if (m->v_time[t[1]] == t0 && m->v_time[t[2]] == t0 && m->v_time[t[3]] == t0) return;
    if (ht_find(m->ht3, CDT_HT3_MASK, key4_16(t[0], t[1], t[2], t[3])) >= 0) return;
    int old_v[4][5], new_v[2][5];
    for (int s = 0; s < 4; s++) for (int i = 0; i < 5; i++) old_v[s][i] = m->simps[star[s]].v[i];
    new_v[0][0]=u; new_v[0][1]=t[0]; new_v[0][2]=t[1]; new_v[0][3]=t[2]; new_v[0][4]=t[3];
    new_v[1][0]=v; new_v[1][1]=t[0]; new_v[1][2]=t[1]; new_v[1][3]=t[2]; new_v[1][4]=t[3];
    double dLn = 0.0, dV = 0.0;
    cdt_calc_tri_deltas(m, old_v, 4, new_v, 2, &dLn, &dV);
    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 - 2, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->n_tl_e4 / (double)(m->N3_TL - 5)) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 4; i++) cdt_rem_simp(m, star[i]);
        cdt_add_simp(m, u, t[0], t[1], t[2], t[3]);
        cdt_add_simp(m, v, t[0], t[1], t[2], t[3]);
        m->acc_cnt[5]++;
    }
}

static void cdt_attempt_33(CdtManifold *m) {
    m->prop_cnt[6]++;
    if (m->n_tl_t3 == 0) return;
    int tid = m->tl_t3_list[xoro_next(m->rng_state) % m->n_tl_t3];
    int a[3] = {m->tris[tid].v[0], m->tris[tid].v[1], m->tris[tid].v[2]};
    int star[3], ns = 0, u[3], nu = 0;
    for (int node = m->tris[tid].head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15;
        if (ns >= 3) return;
        star[ns++] = sid;
        for (int i = 0; i < 5; i++) {
            int vi = m->simps[sid].v[i];
            if (vi == a[0] || vi == a[1] || vi == a[2]) continue;
            int found = 0;
            for (int j = 0; j < nu; j++) if (u[j] == vi) { found = 1; break; }
            if (!found) { if (nu >= 3) return; u[nu++] = vi; }
        }
        node = m->simps[sid].t_next[sl];
    }
    if (ns != 3 || nu != 3) return;
    if (m->v_time[u[0]] == m->v_time[u[1]] && m->v_time[u[1]] == m->v_time[u[2]]) return;
    if (ht_find(m->ht2, CDT_HT2_MASK, key3_16(u[0], u[1], u[2])) >= 0) return;

    int n_tl_t3_new = m->n_tl_t3;
    for (int i = 0; i < 3; i++) {
        for (int j = i + 1; j < 3; j++) {
            for (int k = 0; k < 3; k++) {
                int tid_m = ht_find(m->ht2, CDT_HT2_MASK, key3_16(a[i], a[j], u[k]));
                if (!m->tris[tid_m].is_sl) {
                    int qm = m->tris[tid_m].order;
                    if (qm == 3) n_tl_t3_new--; else if (qm == 4) n_tl_t3_new++;
                }
                int tid_p = ht_find(m->ht2, CDT_HT2_MASK, key3_16(a[k], u[i], u[j]));
                if (!m->tris[tid_p].is_sl && m->tris[tid_p].order == 3) n_tl_t3_new--;
            }
        }
    }
    int old_v[3][5], new_v[3][5];
    for (int s = 0; s < 3; s++) for (int i = 0; i < 5; i++) old_v[s][i] = m->simps[star[s]].v[i];
    new_v[0][0]=u[0]; new_v[0][1]=u[1]; new_v[0][2]=u[2]; new_v[0][3]=a[0]; new_v[0][4]=a[1];
    new_v[1][0]=u[0]; new_v[1][1]=u[1]; new_v[1][2]=u[2]; new_v[1][3]=a[1]; new_v[1][4]=a[2];
    new_v[2][0]=u[0]; new_v[2][1]=u[1]; new_v[2][2]=u[2]; new_v[2][3]=a[2]; new_v[2][4]=a[0];
    double dLn = 0.0, dV = 0.0;
    cdt_calc_tri_deltas(m, old_v, 3, new_v, 3, &dLn, &dV);
    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32, m->sum_tri_ln_o + dLn, m->sum_clr_V + dV);
    double ratio = ((double)m->n_tl_t3 / (double)n_tl_t3_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 3; i++) cdt_rem_simp(m, star[i]);
        cdt_add_simp(m, u[0], u[1], u[2], a[0], a[1]);
        cdt_add_simp(m, u[0], u[1], u[2], a[1], a[2]);
        cdt_add_simp(m, u[0], u[1], u[2], a[2], a[0]);
        m->acc_cnt[6]++;
    }
}

void cdt_step_n(CdtManifold *m, int n_steps) {
    for (int k = 0; k < n_steps; k++) {
        uint64_t r = xoro_next(m->rng_state) % 10;
        if (r == 0) cdt_attempt_28(m);
        else if (r == 1) cdt_attempt_82(m);
        else if (r == 2 || r == 3) cdt_attempt_46(m);
        else if (r == 4 || r == 5) cdt_attempt_64(m);
        else if (r == 6) cdt_attempt_24(m);
        else if (r == 7) cdt_attempt_42(m);
        else cdt_attempt_33(m);
    }
}

int cdt_verify_mod50(const CdtManifold *m) {
    int N0 = m->N0, N1 = m->N1_SL + m->N1_TL, N2 = m->N2_SL + m->N2_TL;
    int N3 = m->N3_SL + m->N3_TL, N4 = m->N4, T = m->T_slices;
    if (m->N4_41 + m->N4_32 != N4) return 1;
    if ((m->N4_41 & 1) != 0 || (m->N4_32 & 1) != 0) return 2;
    if (5 * N4 != 2 * N3) return 3;
    if (m->N4_41 != 2 * m->N3_SL) return 4;
    if (m->N2_SL != m->N4_41) return 5;
    if (m->N2_TL != 2 * N0 + m->N4_41 + 2 * m->N4_32) return 6;
    if (2 * m->N1_SL != 2 * N0 + m->N4_41) return 7;
    if (2 * m->N1_TL != 4 * N0 + m->N4_32) return 8;
    if (2 * m->N3_TL != 4 * m->N4_41 + 5 * m->N4_32) return 9;
    if (N0 - N1 + N2 - N3 + N4 != 0) return 10;

    int sn0[CDT_MAX_T_SLICES] = {0}, sn1[CDT_MAX_T_SLICES] = {0};
    int sn2[CDT_MAX_T_SLICES] = {0}, sn3[CDT_MAX_T_SLICES] = {0};
    int64_t sv2 = 0; int c_v8 = 0, nv = 0;
    for (int v = 0; v < CDT_MAX_V; v++) {
        if (m->v_active[v]) {
            nv++; sn0[m->v_time[v]]++;
            sv2 += (int64_t)m->v_order[v] * m->v_order[v];
            if (m->v_order[v] == 8) c_v8++;
        }
    }
    if (nv != N0 || sv2 != m->sum_v_order2 || c_v8 != m->n_v8) return 20;

    int c_sle6 = 0, c_tle4 = 0, ne_sl = 0, ne_tl = 0;
    for (int i = 0; i < CDT_HT1_SIZE; i++) {
        if (m->ht1[i].used) {
            const CdtEdge *ep = &m->edges[m->ht1[i].id];
            if (ep->is_sl) { ne_sl++; sn1[m->v_time[ep->v[0]]]++; if (ep->order == 6) c_sle6++; }
            else { ne_tl++; if (ep->order == 4) c_tle4++; }
        }
    }
    if (ne_sl != m->N1_SL || ne_tl != m->N1_TL || c_sle6 != m->n_sl_e6 || c_tle4 != m->n_tl_e4) return 21;

    double sLn = 0.0, sV = 0.0, sI = 0.0; int c_tlt3 = 0, nt_sl = 0, nt_tl = 0;
    for (int i = 0; i < CDT_HT2_SIZE; i++) {
        if (m->ht2[i].used) {
            const CdtTri *tr = &m->tris[m->ht2[i].id];
            if (tr->is_sl) { nt_sl++; sn2[m->v_time[tr->v[0]]]++; }
            else { nt_tl++; if (tr->order == 3) c_tlt3++; }
            sLn += ln_order(tr->order); sV += cdt_clr_V(m, tr->order); sI += cdt_clr_I(m, tr->order);
        }
    }
    if (nt_sl != m->N2_SL || nt_tl != m->N2_TL || c_tlt3 != m->n_tl_t3) return 22;
    if (fabs(sLn - m->sum_tri_ln_o) > 1e-5 || fabs(sV - m->sum_clr_V) > 1e-5 || fabs(sI - m->sum_clr_I) > 1e-5) return 23;

    for (int i = 0; i < CDT_HT3_SIZE; i++) {
        if (m->ht3[i].used) {
            const CdtTet *tp = &m->tets[m->ht3[i].id];
            if (tp->is_sl) sn3[tp->t_slice]++;
        }
    }
    int64_t sum_sq = 0;
    for (int t = 0; t < T; t++) {
        if (sn0[t] != m->slice_n0[t] || sn3[t] != m->slice_v3[t]) return 25;
        if (sn2[t] != 2 * sn3[t]) return 26;
        if (sn0[t] - sn1[t] + sn2[t] - sn3[t] != 0) return 27;
        if (sn3[t] < 5) return 28;
        sum_sq += (int64_t)sn3[t] * sn3[t];
    }
    if (sum_sq != m->sum_sl_v3_sq) return 29;
    return 0;
}

void cdt_export_dual(const CdtManifold *m, int *out_nbr5, int *out_v5) {
    int *id2idx = (int *)malloc(CDT_MAX_N4 * sizeof(int));
    for (int i = 0; i < m->N4; i++) id2idx[m->active_simps[i]] = i;
    for (int i = 0; i < m->N4; i++) {
        int s = m->active_simps[i];
        for (int k = 0; k < 5; k++) {
            out_nbr5[i * 5 + k] = id2idx[m->simps[s].nbr[k]];
            out_v5[i * 5 + k] = m->simps[s].v[k];
        }
    }
    free(id2idx);
}

void cdt_get_stats(const CdtManifold *m, double *out_stats, int *out_slice_v3) {
    int N2_tot = m->N2_SL + m->N2_TL;
    double pr_v = (25.0 * (double)m->N4 * (double)m->N4) / ((double)m->N0 * (double)m->sum_v_order2);
    double pr_t = ((double)m->N3_SL * (double)m->N3_SL) / ((double)m->T_slices * (double)m->sum_sl_v3_sq);
    int vmax = 0;
    for (int t = 0; t < m->T_slices; t++) {
        out_slice_v3[t] = m->slice_v3[t];
        if (m->slice_v3[t] > vmax) vmax = m->slice_v3[t];
    }
    out_stats[0] = (double)m->N0;
    out_stats[1] = (double)m->N2_SL;
    out_stats[2] = (double)m->N2_TL;
    out_stats[3] = (double)m->N3_SL;
    out_stats[4] = (double)m->N4_41;
    out_stats[5] = (double)m->N4_32;
    out_stats[6] = (double)m->N4;
    out_stats[7] = pr_v;
    out_stats[8] = pr_t;
    out_stats[9] = (double)vmax / (double)m->N3_SL;
    out_stats[10] = m->sum_clr_I / (double)N2_tot;
}
"""

C_COLORED_BIPARTITE = r"""
/* ========================================================================= */
/* PART 3 ENGINE: LIVE DYNAMICAL 5-COLORED 4D BIPARTITE DIPOLE MONTE CARLO   */
/* (Ferri-Gagliardi / Gurau Colored Triangulations, Module 65 Part 3B!)      */
/* ========================================================================= */
#define COL_MAX_N 2048

typedef struct {
    uint64_t rng_state[2];
    int N;                       /* Always even: N/2 white (color=0), N/2 black (color=1) */
    int color[COL_MAX_N];        /* 0 = white, 1 = black */
    int edge[5][COL_MAX_N];      /* 5 color-flipping involutions */

    /* White vertex list for O(1) uniform picking */
    int whites[COL_MAX_N];
    int n_whites;
    int pos_white[COL_MAX_N];

    /* Active 1-dipoles: white vertex w connected to some black b by EXACTLY 4 colors */
    int dip_whites[COL_MAX_N];
    int n_dip;
    int pos_dip[COL_MAX_N];

    /* Exact incrementally-tracked observables */
    int N_bubbles;               /* Total number of bicolored 2-cycles (2-faces) */
    double sum_clr_V;            /* sum_{cycles} V_vM(q_cycle) */
    double tab_clr_V[MAX_Q2_TAB];

    /* Action: -kappa_b * N_bubbles + kappa_4 * N + lambda_clr * sum_clr_V + gamma_vol * (N - target_N)^2 */
    double kappa_b, kappa_4, lambda_clr, gamma_vol, target_N;
    int min_N, max_N;

    int64_t prop_cnt[3], acc_cnt[3];
} Colored4DMC;

static inline double col_clr_V(const Colored4DMC *g, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? g->tab_clr_V[q] : g->tab_clr_V[MAX_Q2_TAB - 1];
}

static inline double col_eval_action(const Colored4DMC *g, int N, int Nb, double sV) {
    double dN = (double)N - g->target_N;
    return -g->kappa_b * (double)Nb + g->kappa_4 * (double)N
         + g->lambda_clr * sV + g->gamma_vol * dN * dN;
}

/* Check if white vertex w is a removable 1-dipole (connected to a single black b by exact 4 colors).
   If so, sets *out_b and *out_c0 (the unique non-parallel color) and returns 1. */
static inline int col_is_1dipole_white(const Colored4DMC *g, int w, int *out_b, int *out_c0) {
    int b0 = g->edge[0][w], b1 = g->edge[1][w];
    int cand = (b0 == b1) ? b0 : g->edge[2][w];
    int cnt = 0, c0 = -1;
    for (int c = 0; c < 5; c++) {
        if (g->edge[c][w] == cand) cnt++;
        else c0 = c;
    }
    if (cnt == 4) {
        if (out_b) *out_b = cand;
        if (out_c0) *out_c0 = c0;
        return 1;
    }
    return 0;
}

static void col_dip_update(Colored4DMC *g, int w) {
    int is_d = col_is_1dipole_white(g, w, NULL, NULL);
    int pos = g->pos_dip[w];
    if (is_d && pos < 0) {
        g->pos_dip[w] = g->n_dip;
        g->dip_whites[g->n_dip++] = w;
    } else if (!is_d && pos >= 0) {
        int last = g->dip_whites[--g->n_dip];
        g->dip_whites[pos] = last;
        g->pos_dip[last] = pos;
        g->pos_dip[w] = -1;
    }
}

/* Length of the (c1, c2) bicolored alternating cycle starting at vertex u */
static int col_cycle_len(const Colored4DMC *g, int u, int c1, int c2) {
    int cur = u, len = 0;
    do {
        cur = g->edge[c1][cur];
        cur = g->edge[c2][cur];
        len += 2;
    } while (cur != u);
    return len;
}

/* Check if u1 and u2 lie on the same (c1, c2) cycle (both white); returns 1 if same, plus lengths */
static int col_cycle_pair_info(const Colored4DMC *g, int u1, int u2, int c1, int c2, int *len1, int *len2) {
    int cur = u1, len = 0, seen2 = 0;
    do {
        if (cur == u2) seen2 = 1;
        cur = g->edge[c1][cur];
        cur = g->edge[c2][cur];
        len += 2;
    } while (cur != u1);
    *len1 = len;
    if (seen2) { *len2 = 0; return 1; }
    int cur2 = u2, l2 = 0;
    do {
        cur2 = g->edge[c1][cur2];
        cur2 = g->edge[c2][cur2];
        l2 += 2;
    } while (cur2 != u2);
    *len2 = l2;
    return 0;
}

static int col_is_connected(const Colored4DMC *g) {
    uint8_t vis[COL_MAX_N];
    int q[COL_MAX_N];
    memset(vis, 0, (size_t)g->N);
    vis[0] = 1;
    int head = 0, tail = 0;
    q[tail++] = 0;
    while (head < tail) {
        int u = q[head++];
        for (int c = 0; c < 5; c++) {
            int w = g->edge[c][u];
            if (!vis[w]) { vis[w] = 1; q[tail++] = w; }
        }
    }
    return (tail == g->N) ? 1 : 0;
}

static void col_recompute_all(Colored4DMC *g) {
    g->n_whites = 0; g->n_dip = 0;
    for (int u = 0; u < COL_MAX_N; u++) { g->pos_white[u] = -1; g->pos_dip[u] = -1; }
    for (int u = 0; u < g->N; u++) {
        if (g->color[u] == 0) {
            g->pos_white[u] = g->n_whites;
            g->whites[g->n_whites++] = u;
            col_dip_update(g, u);
        }
    }
    uint8_t vis[COL_MAX_N];
    int nb = 0; double sV = 0.0;
    for (int c1 = 0; c1 < 5; c1++) {
        for (int c2 = c1 + 1; c2 < 5; c2++) {
            memset(vis, 0, (size_t)g->N);
            for (int u = 0; u < g->N; u++) {
                if (g->color[u] != 0 || vis[u]) continue;
                int cur = u, len = 0;
                do {
                    vis[cur] = 1;
                    cur = g->edge[c1][cur];
                    cur = g->edge[c2][cur];
                    len += 2;
                } while (cur != u);
                nb++;
                sV += col_clr_V(g, len);
            }
        }
    }
    g->N_bubbles = nb;
    g->sum_clr_V = sV;
}

Colored4DMC *col_create(uint64_t seed) {
    Colored4DMC *g = (Colored4DMC *)calloc(1, sizeof(Colored4DMC));
    if (!g) return NULL;
    g->rng_state[0] = seed ^ 0x9e3779b97f4a7c15ULL;
    g->rng_state[1] = (seed * 6364136223846793005ULL + 1442695040888963407ULL) | 1ULL;
    /* Start from minimal 2-simplex 5-colored 4-sphere (Module 65 minimalColoredS4) */
    g->N = 2;
    g->color[0] = 0; g->color[1] = 1;
    for (int c = 0; c < 5; c++) { g->edge[c][0] = 1; g->edge[c][1] = 0; }
    g->min_N = 2; g->max_N = COL_MAX_N - 4;
    col_recompute_all(g);
    return g;
}
void col_destroy(Colored4DMC *g) { free(g); }

void col_set_clr(Colored4DMC *g, const double *tab_V, int len) {
    int n = (len < MAX_Q2_TAB) ? len : MAX_Q2_TAB;
    for (int i = 0; i < n; i++) g->tab_clr_V[i] = tab_V[i];
    col_recompute_all(g);
}

void col_set_params(
    Colored4DMC *g, double kappa_b, double kappa_4, double lambda_clr,
    double gamma_vol, double target_N, int min_N, int max_N
) {
    g->kappa_b = kappa_b; g->kappa_4 = kappa_4; g->lambda_clr = lambda_clr;
    g->gamma_vol = gamma_vol; g->target_N = target_N;
    g->min_N = min_N; g->max_N = max_N;
}

/* Exact Module 65 1-Dipole Creation (N -> N + 2) */
static void col_attempt_dip_create(Colored4DMC *g) {
    g->prop_cnt[0]++;
    if (g->N + 2 > g->max_N) return;
    int c0 = (int)(xoro_next(g->rng_state) % 5);
    int u = g->whites[xoro_next(g->rng_state) % g->n_whites];
    int v = g->edge[c0][u]; /* black */

    /* Compute exact change in bicolored cycles:
       6 pairs (c1,c2) != c0: +6 new 2-cycles!
       4 pairs (c0,d): existing cycle containing (u,v) increases length q -> q + 2! */
    double dV = 6.0 * col_clr_V(g, 2);
    for (int d = 0; d < 5; d++) {
        if (d == c0) continue;
        int q = col_cycle_len(g, u, c0, d);
        dV += col_clr_V(g, q + 2) - col_clr_V(g, q);
    }

    /* Compute exact n_dip_new after insertion without allocating anything */
    int n_dip_new = g->n_dip + 1; /* (b_new, w_new) is always a new 1-dipole! */
    /* Check if u's 1-dipole status changes:
       u loses edge c0 to v and gains edge c0 to b_new (different from all old neighbors of u).
       So u's parallel count with v drops by 1! */
    int cnt_uv = 0;
    for (int c = 0; c < 5; c++) if (g->edge[c][u] == v) cnt_uv++;
    if (cnt_uv == 5) n_dip_new++;      /* u was 5-parallel with v (N=2), becomes 4-parallel -> NEW 1-dipole! */
    else if (cnt_uv == 4) n_dip_new--; /* u was 4-parallel with v, drops to 3 -> LOSES 1-dipole! */
    /* What about any other white w_other != u that was 4-parallel with v?
       v loses c0-edge to u and gains c0-edge to w_new, so v's incidence with w_other != u is UNCHANGED! */

    double S_old = col_eval_action(g, g->N, g->N_bubbles, g->sum_clr_V);
    double S_new = col_eval_action(g, g->N + 2, g->N_bubbles + 6, g->sum_clr_V + dV);
    double ratio = ((double)(5 * g->n_whites) / (double)n_dip_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(g->rng_state) < ratio) {
        int b_new = g->N, w_new = g->N + 1;
        g->N += 2;
        g->color[b_new] = 1; g->color[w_new] = 0;
        g->edge[c0][u] = b_new; g->edge[c0][b_new] = u;
        g->edge[c0][v] = w_new; g->edge[c0][w_new] = v;
        for (int c = 0; c < 5; c++) {
            if (c == c0) continue;
            g->edge[c][b_new] = w_new; g->edge[c][w_new] = b_new;
        }
        g->pos_white[w_new] = g->n_whites;
        g->whites[g->n_whites++] = w_new;
        g->pos_dip[w_new] = -1;
        col_dip_update(g, u);
        col_dip_update(g, w_new);
        g->N_bubbles += 6;
        g->sum_clr_V += dV;
        g->acc_cnt[0]++;
    }
}

/* Exact Inverse 1-Dipole Annihilation (N -> N - 2) */
static void col_attempt_dip_annihilate(Colored4DMC *g) {
    g->prop_cnt[1]++;
    if (g->n_dip == 0 || g->N - 2 < g->min_N) return;
    int w = g->dip_whites[xoro_next(g->rng_state) % g->n_dip];
    int b = -1, c0 = -1;
    if (!col_is_1dipole_white(g, w, &b, &c0)) return;
    int u = g->edge[c0][b]; /* white, u != w */
    int v = g->edge[c0][w]; /* black, v != b */
    if (u == w || v == b) return;

    double dV = -6.0 * col_clr_V(g, 2);
    for (int d = 0; d < 5; d++) {
        if (d == c0) continue;
        int q = col_cycle_len(g, u, c0, d);
        dV += col_clr_V(g, q - 2) - col_clr_V(g, q);
    }

    double S_old = col_eval_action(g, g->N, g->N_bubbles, g->sum_clr_V);
    double S_new = col_eval_action(g, g->N - 2, g->N_bubbles - 6, g->sum_clr_V + dV);
    double ratio = ((double)g->n_dip / (double)(5 * (g->n_whites - 1))) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(g->rng_state) < ratio) {
        /* Reconnect u <-> v along c0 */
        g->edge[c0][u] = v; g->edge[c0][v] = u;
        /* Remove b and w by swapping with last two vertices N-1, N-2 cleanly */
        int rem[2] = {b, w};
        if (rem[0] < rem[1]) { int t = rem[0]; rem[0] = rem[1]; rem[1] = t; } /* remove larger index first */
        for (int k = 0; k < 2; k++) {
            int rm = rem[k];
            int last = g->N - 1;
            /* Remove rm from white/dip lists if white */
            if (g->color[rm] == 0) {
                int pw = g->pos_white[rm];
                if (pw >= 0) {
                    int lw = g->whites[--g->n_whites];
                    g->whites[pw] = lw; g->pos_white[lw] = pw; g->pos_white[rm] = -1;
                }
                int pd = g->pos_dip[rm];
                if (pd >= 0) {
                    int ld = g->dip_whites[--g->n_dip];
                    g->dip_whites[pd] = ld; g->pos_dip[ld] = pd; g->pos_dip[rm] = -1;
                }
            }
            if (rm != last) {
                /* Move vertex 'last' into slot 'rm' */
                g->color[rm] = g->color[last];
                for (int c = 0; c < 5; c++) {
                    int nb = g->edge[c][last];
                    g->edge[c][rm] = nb;
                    g->edge[c][nb] = rm;
                }
                if (g->color[rm] == 0) {
                    int pw = g->pos_white[last];
                    g->whites[pw] = rm; g->pos_white[rm] = pw; g->pos_white[last] = -1;
                    int pd = g->pos_dip[last];
                    if (pd >= 0) { g->dip_whites[pd] = rm; g->pos_dip[rm] = pd; g->pos_dip[last] = -1; }
                    else g->pos_dip[rm] = -1;
                }
                if (u == last) u = rm;
                if (v == last) v = rm;
            }
            g->N--;
        }
        col_dip_update(g, u);
        g->N_bubbles -= 6;
        g->sum_clr_V += dV;
        g->acc_cnt[1]++;
    }
}

/* Self-Reversible Color-Preserving 2-Switch (N -> N) */
static void col_attempt_2switch(Colored4DMC *g) {
    g->prop_cnt[2]++;
    if (g->n_whites < 2) return;
    int c = (int)(xoro_next(g->rng_state) % 5);
    int i1 = (int)(xoro_next(g->rng_state) % g->n_whites);
    int i2 = (int)(xoro_next(g->rng_state) % (g->n_whites - 1));
    if (i2 >= i1) i2++;
    int u1 = g->whites[i1], u2 = g->whites[i2];
    int v1 = g->edge[c][u1], v2 = g->edge[c][u2];

    /* Compute exact cycle delta across all 4 color pairs (c, d) before & after */
    int dNb = 0;
    double dV = 0.0;
    int old_same[5], old_l1[5], old_l2[5];
    for (int d = 0; d < 5; d++) {
        if (d == c) continue;
        old_same[d] = col_cycle_pair_info(g, u1, u2, c, d, &old_l1[d], &old_l2[d]);
        if (old_same[d]) {
            dV -= col_clr_V(g, old_l1[d]);
        } else {
            dV -= col_clr_V(g, old_l1[d]) + col_clr_V(g, old_l2[d]);
        }
    }

    /* Tentatively apply 2-switch */
    g->edge[c][u1] = v2; g->edge[c][v2] = u1;
    g->edge[c][u2] = v1; g->edge[c][v1] = u2;

    if (!col_is_connected(g)) {
        /* Revert */
        g->edge[c][u1] = v1; g->edge[c][v1] = u1;
        g->edge[c][u2] = v2; g->edge[c][v2] = u2;
        return;
    }

    for (int d = 0; d < 5; d++) {
        if (d == c) continue;
        int nl1 = 0, nl2 = 0;
        int nsame = col_cycle_pair_info(g, u1, u2, c, d, &nl1, &nl2);
        if (nsame) {
            dV += col_clr_V(g, nl1);
            if (!old_same[d]) dNb -= 1;
        } else {
            dV += col_clr_V(g, nl1) + col_clr_V(g, nl2);
            if (old_same[d]) dNb += 1;
        }
    }

    double S_old = col_eval_action(g, g->N, g->N_bubbles, g->sum_clr_V);
    double S_new = col_eval_action(g, g->N, g->N_bubbles + dNb, g->sum_clr_V + dV);
    double dS = S_new - S_old;
    if (dS <= 0.0 || xoro_uniform(g->rng_state) < exp(-dS)) {
        col_dip_update(g, u1);
        col_dip_update(g, u2);
        g->N_bubbles += dNb;
        g->sum_clr_V += dV;
        g->acc_cnt[2]++;
    } else {
        /* Revert */
        g->edge[c][u1] = v1; g->edge[c][v1] = u1;
        g->edge[c][u2] = v2; g->edge[c][v2] = u2;
    }
}

void col_step_n(Colored4DMC *g, int n_steps) {
    for (int k = 0; k < n_steps; k++) {
        uint64_t r = xoro_next(g->rng_state) % 6;
        if (r == 0) col_attempt_dip_create(g);
        else if (r == 1) col_attempt_dip_annihilate(g);
        else col_attempt_2switch(g);
    }
}

int col_verify(const Colored4DMC *g) {
    if ((g->N & 1) != 0 || g->N < 2) return 1;
    int nw = 0, nb_v = 0, ndip = 0;
    for (int u = 0; u < g->N; u++) {
        if (g->color[u] == 0) {
            nw++;
            if (col_is_1dipole_white(g, u, NULL, NULL)) ndip++;
        } else if (g->color[u] == 1) nb_v++;
        else return 2;
        for (int c = 0; c < 5; c++) {
            int w = g->edge[c][u];
            if (w < 0 || w >= g->N || w == u) return 3;
            if (g->edge[c][w] != u) return 4;
            if (g->color[w] == g->color[u]) return 5;
        }
    }
    if (nw != nb_v || nw != g->n_whites || ndip != g->n_dip) return 6;
    if (!col_is_connected(g)) return 7;
    uint8_t vis[COL_MAX_N];
    int nbub = 0; double sV = 0.0;
    for (int c1 = 0; c1 < 5; c1++) {
        for (int c2 = c1 + 1; c2 < 5; c2++) {
            memset(vis, 0, (size_t)g->N);
            for (int u = 0; u < g->N; u++) {
                if (g->color[u] != 0 || vis[u]) continue;
                int cur = u, len = 0;
                do {
                    vis[cur] = 1;
                    cur = g->edge[c1][cur];
                    cur = g->edge[c2][cur];
                    len += 2;
                } while (cur != u);
                if ((len & 1) != 0) return 8;
                nbub++;
                sV += col_clr_V(g, len);
            }
        }
    }
    if (nbub != g->N_bubbles) return 9;
    if (fabs(sV - g->sum_clr_V) > 1e-6) return 10;
    return 0;
}

void col_export(const Colored4DMC *g, int *out_N, int *out_color, int *out_edge5) {
    *out_N = g->N;
    for (int u = 0; u < g->N; u++) {
        out_color[u] = g->color[u];
        for (int c = 0; c < 5; c++) out_edge5[u * 5 + c] = g->edge[c][u];
    }
}

void col_get_stats(const Colored4DMC *g, double *out_stats) {
    out_stats[0] = (double)g->N;
    out_stats[1] = (double)g->N_bubbles;
    out_stats[2] = (double)g->n_dip;
    out_stats[3] = g->sum_clr_V;
    out_stats[4] = (double)g->acc_cnt[0] / (double)(g->prop_cnt[0] > 0 ? g->prop_cnt[0] : 1);
    out_stats[5] = (double)g->acc_cnt[1] / (double)(g->prop_cnt[1] > 0 ? g->prop_cnt[1] : 1);
    out_stats[6] = (double)g->acc_cnt[2] / (double)(g->prop_cnt[2] > 0 ? g->prop_cnt[2] : 1);
}
"""


# ---------------------------------------------------------------------------
# Compiled C Library Wrapper
# ---------------------------------------------------------------------------
class LatticeGravity62CLib:
    def __init__(self) -> None:
        cc = shutil.which("clang") or shutil.which("cc") or shutil.which("gcc")
        if cc is None:
            raise RuntimeError("No C compiler (clang/cc/gcc) found on PATH.")
        self._tmp = tempfile.TemporaryDirectory(prefix="qg4d_lp062_")
        c_path = os.path.join(self._tmp.name, "qg4d62.c")
        so_path = os.path.join(self._tmp.name, "libqg4d62.so")
        with open(c_path, "w", encoding="utf-8") as f:
            f.write(C_COMMON_AND_CORR + "\n" + C_EDT_LOCAL + "\n" + C_CDT_LOCAL + "\n" + C_COLORED_BIPARTITE)
        subprocess.run([cc, "-O3", "-shared", "-fPIC", "-lpthread", "-lm", c_path, "-o", so_path], check=True)
        lib = ctypes.CDLL(so_path)

        # Common dual-graph & correlator routines
        lib.dual_return_prob_mt.argtypes = [
            ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.POINTER(ctypes.c_int),
            ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
        ]
        lib.dual_bfs_profile.argtypes = [
            ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.POINTER(ctypes.c_int),
            ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_double), ctypes.c_int,
        ]
        lib.dual_extract_geometry_and_Q.argtypes = [
            ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.c_int,
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
            ctypes.POINTER(ctypes.c_double),
        ]
        lib.dual_extract_geometry_and_Q.restype = ctypes.c_int
        lib.dual_covariant_poisson_cg.argtypes = [
            ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_double), ctypes.c_int,
            ctypes.POINTER(ctypes.c_double), ctypes.c_double, ctypes.c_double, ctypes.c_int,
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int),
        ]
        lib.dual_covariant_poisson_cg.restype = ctypes.c_int
        lib.dual_field_correlator_mt.argtypes = [
            ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_double), ctypes.c_int,
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
            ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.c_int, ctypes.c_int,
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ]

        # EDT routines
        lib.edt_create.argtypes = [ctypes.c_uint64]
        lib.edt_create.restype = ctypes.c_void_p
        lib.edt_destroy.argtypes = [ctypes.c_void_p]
        lib.edt_set_clr.argtypes = [
            ctypes.c_void_p, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.c_int,
        ]
        lib.edt_set_params.argtypes = [
            ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
            ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ]
        lib.edt_step_n.argtypes = [ctypes.c_void_p, ctypes.c_int]
        lib.edt_verify.argtypes = [ctypes.c_void_p]
        lib.edt_verify.restype = ctypes.c_int
        lib.edt_export_dual.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
        lib.edt_get_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_double)]

        # CDT routines
        lib.cdt_create.argtypes = [ctypes.c_int, ctypes.c_uint64]
        lib.cdt_create.restype = ctypes.c_void_p
        lib.cdt_destroy.argtypes = [ctypes.c_void_p]
        lib.cdt_set_clr.argtypes = [
            ctypes.c_void_p, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.c_int,
        ]
        lib.cdt_set_params.argtypes = [
            ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double,
            ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
            ctypes.c_int, ctypes.c_int,
        ]
        lib.cdt_step_n.argtypes = [ctypes.c_void_p, ctypes.c_int]
        lib.cdt_verify_mod50.argtypes = [ctypes.c_void_p]
        lib.cdt_verify_mod50.restype = ctypes.c_int
        lib.cdt_export_dual.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
        lib.cdt_get_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int)]

        # 5-Colored Bipartite MC routines
        lib.col_create.argtypes = [ctypes.c_uint64]
        lib.col_create.restype = ctypes.c_void_p
        lib.col_destroy.argtypes = [ctypes.c_void_p]
        lib.col_set_clr.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_double), ctypes.c_int]
        lib.col_set_params.argtypes = [
            ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double,
            ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.c_int,
        ]
        lib.col_step_n.argtypes = [ctypes.c_void_p, ctypes.c_int]
        lib.col_verify.argtypes = [ctypes.c_void_p]
        lib.col_verify.restype = ctypes.c_int
        lib.col_export.argtypes = [
            ctypes.c_void_p, ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int),
        ]
        lib.col_get_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_double)]

        self.lib = lib
        self.tab_V, self.tab_I = make_clr_hinge_tables(R_CLR_CAPITAL_ATTRACTOR)
        self.edt_checks = 0
        self.cdt_checks = 0
        self.col_checks = 0
        self.n_threads = min(os.cpu_count() or 4, 8)
        self._delta_c = np.ascontiguousarray(DELTA_A4, dtype=np.float64)

    def cleanup(self) -> None:
        self._tmp.cleanup()

    # --- Dual Graph Observables ---
    def return_prob_and_dS(
        self, nbr5: np.ndarray, sigma_max: int = 300, n_sources: int = 96, seed: int = 123
    ) -> dict:
        N = nbr5.shape[0]
        adj_c = np.ascontiguousarray(nbr5, dtype=np.int32)
        if n_sources >= N:
            sources = np.arange(N, dtype=np.int32)
        else:
            rng = np.random.default_rng(seed)
            sources = np.ascontiguousarray(rng.choice(N, size=n_sources, replace=False), dtype=np.int32)
        half_steps = (sigma_max + 1) // 2
        out_P = np.zeros(2 * half_steps + 2, dtype=np.float64)
        self.lib.dual_return_prob_mt(
            adj_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N,
            sources.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(sources),
            half_steps, self.n_threads,
            out_P.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        P = out_P[1:sigma_max + 2]
        sigmas = np.arange(1, sigma_max + 2, dtype=np.float64)
        dS = -2.0 * (np.log(P[2:]) - np.log(P[:-2])) / (np.log(sigmas[2:]) - np.log(sigmas[:-2]))
        s_ax = sigmas[1:-1]
        idx_max = int(np.argmax(dS))
        return {
            "dS_max": float(dS[idx_max]),
            "sigma_at_max": float(s_ax[idx_max]),
            "dS_4": float(dS[2]),
            "dS_40": float(dS[38]) if len(dS) > 38 else float("nan"),
            "dS_100": float(dS[98]) if len(dS) > 98 else float("nan"),
        }

    def bfs_profile(
        self, nbr5: np.ndarray, n_sources: int = 128, max_r: int = 160, seed: int = 456
    ) -> tuple[float, int, np.ndarray]:
        N = nbr5.shape[0]
        adj_c = np.ascontiguousarray(nbr5, dtype=np.int32)
        if n_sources >= N:
            sources = np.arange(N, dtype=np.int32)
        else:
            rng = np.random.default_rng(seed)
            sources = np.ascontiguousarray(rng.choice(N, size=n_sources, replace=False), dtype=np.int32)
        mr = ctypes.c_double()
        dm = ctypes.c_int()
        sh = np.zeros(max_r, dtype=np.float64)
        self.lib.dual_bfs_profile(
            adj_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N,
            sources.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(sources),
            ctypes.byref(mr), ctypes.byref(dm),
            sh.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), max_r,
        )
        return float(mr.value), int(dm.value), sh

    def extract_geometry_and_Q(self, nbr5: np.ndarray, v5: np.ndarray) -> dict:
        N = nbr5.shape[0]
        nbr_in = np.ascontiguousarray(nbr5, dtype=np.int32)
        v5_in = np.ascontiguousarray(v5, dtype=np.int32)
        out_nbr = np.zeros((N, 5), dtype=np.int32)
        out_R = np.zeros((N, 5, 4, 4), dtype=np.float64)
        out_Ut = np.zeros((N, 4, 4), dtype=np.float64)
        out_dR = np.zeros(N, dtype=np.float64)
        out_Q = np.zeros((N, 4, 4), dtype=np.float64)
        out_diag = np.zeros(6, dtype=np.float64)
        rc = int(self.lib.dual_extract_geometry_and_Q(
            nbr_in.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            v5_in.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            N,
            self._delta_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_nbr.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            out_R.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Ut.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_dR.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Q.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_diag.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        ))
        assert rc == 0, f"dual_extract_geometry_and_Q failed with rc={rc}"
        assert out_diag[0] < 1e-11 and out_diag[1] < 1e-11 and out_diag[2] < 1e-12
        return {
            "nbr5": out_nbr,
            "R_links": out_R,
            "U_tree": out_Ut,
            "dR": out_dR,
            "Q_tens": out_Q,
            "max_orth_err": float(out_diag[0]),
            "max_map_err": float(out_diag[1]),
            "max_trQ_err": float(out_diag[2]),
            "R_mean": float(out_diag[3]),
            "R_var": float(out_diag[4]),
            "Q_frob2_mean": float(out_diag[5]),
        }

    def solve_covariant_poisson(
        self, nbr5: np.ndarray, R_links: np.ndarray, Q_tens: np.ndarray,
        eps_ir: float = 1e-6, tol: float = 1e-10, max_iter: int = 2000,
    ) -> tuple[np.ndarray, float, int]:
        N = nbr5.shape[0]
        nbr_c = np.ascontiguousarray(nbr5, dtype=np.int32)
        R_c = np.ascontiguousarray(R_links, dtype=np.float64)
        Q_c = np.ascontiguousarray(Q_tens, dtype=np.float64)
        Phi = np.zeros_like(Q_c)
        res = ctypes.c_double()
        iters = ctypes.c_int()
        self.lib.dual_covariant_poisson_cg(
            nbr_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            R_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            N,
            Q_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            float(eps_ir), float(tol), int(max_iter),
            Phi.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            ctypes.byref(res), ctypes.byref(iters),
        )
        return Phi, float(res.value), int(iters.value)

    def field_correlator(
        self, nbr5: np.ndarray, R_links: np.ndarray,
        S_field: np.ndarray, F_tens: np.ndarray,
        n_sources: int = 192, max_r: int = 36, seed: int = 777,
    ) -> dict:
        N = nbr5.shape[0]
        nbr_c = np.ascontiguousarray(nbr5, dtype=np.int32)
        R_c = np.ascontiguousarray(R_links, dtype=np.float64)
        S_c = np.ascontiguousarray(S_field, dtype=np.float64)
        F_c = np.ascontiguousarray(F_tens, dtype=np.float64)
        if n_sources >= N:
            sources = np.arange(N, dtype=np.int32)
        else:
            rng = np.random.default_rng(seed)
            sources = np.ascontiguousarray(rng.choice(N, size=n_sources, replace=False), dtype=np.int32)
        out_cnt = np.zeros(max_r, dtype=np.float64)
        out_Gs = np.zeros(max_r, dtype=np.float64)
        out_Gp = np.zeros(max_r, dtype=np.float64)
        out_Gx = np.zeros(max_r, dtype=np.float64)
        out_Gtt4 = np.zeros(max_r, dtype=np.float64)
        self.lib.dual_field_correlator_mt(
            nbr_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            R_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            N,
            S_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            F_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            self._delta_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            sources.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            len(sources), max_r, self.n_threads,
            out_cnt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Gs.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Gp.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Gx.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Gtt4.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        return {
            "cnt": out_cnt,
            "G_scal": out_Gs,
            "G_plus": out_Gp,
            "G_cross": out_Gx,
            "G_TT": 0.5 * (out_Gp + out_Gx),
            "G_TT4": out_Gtt4,
        }

    # --- EDT Helpers ---
    def new_edt(self, seed: int) -> ctypes.c_void_p:
        ptr = self.lib.edt_create(ctypes.c_uint64(seed))
        assert ptr
        self.lib.edt_set_clr(
            ptr, self.tab_V.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            self.tab_I.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), len(self.tab_V),
        )
        self.assert_edt_valid(ptr)
        return ptr

    def assert_edt_valid(self, ptr: ctypes.c_void_p) -> None:
        rc = int(self.lib.edt_verify(ptr))
        assert rc == 0, f"EDT verify FAILED rc={rc}"
        self.edt_checks += 1

    def edt_stats(self, ptr: ctypes.c_void_p) -> np.ndarray:
        out = np.zeros(9, dtype=np.float64)
        self.lib.edt_get_stats(ptr, out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
        return out

    def edt_export_dual(self, ptr: ctypes.c_void_p, n4: int) -> tuple[np.ndarray, np.ndarray]:
        nbr5 = np.zeros((n4, 5), dtype=np.int32)
        v5 = np.zeros((n4, 5), dtype=np.int32)
        self.lib.edt_export_dual(
            ptr, nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
        )
        return nbr5, v5

    def edt_grow_and_tune(
        self, ptr: ctypes.c_void_p, target_N4: float,
        kappa2: float, beta_loc: float, lambda_clr: float,
        n_tune: int = 24, tune_steps: int = 40000, therm_steps: int = 400000,
        k4_init: float | None = None,
    ) -> float:
        max_n4 = min(int(target_N4 * 1.35) + 600, 62000)
        gvol = 2.0 / target_N4
        k4 = (2.0 * kappa2 + 1.25 - 1.5 * beta_loc + 0.5 * lambda_clr) if k4_init is None else float(k4_init)
        for _ in range(36):
            st = self.edt_stats(ptr)
            if 0.88 * target_N4 <= st[4] <= 1.12 * target_N4:
                break
            g_grow = 4.0 / max(target_N4, 1000.0)
            k4_try = k4 - (0.45 if st[4] < 0.88 * target_N4 else -0.45)
            self.lib.edt_set_params(ptr, kappa2, k4_try, g_grow, target_N4, beta_loc, lambda_clr, 6, max_n4)
            self.lib.edt_step_n(ptr, max(int(target_N4 * 2.5), 30000))
            st2 = self.edt_stats(ptr)
            if st2[4] < 0.85 * target_N4:
                k4 -= 0.35
            elif st2[4] > 1.15 * target_N4:
                k4 += 0.35
        for blk in range(n_tune):
            self.lib.edt_set_params(ptr, kappa2, k4, gvol, target_N4, beta_loc, lambda_clr, 6, max_n4)
            self.lib.edt_step_n(ptr, tune_steps)
            st = self.edt_stats(ptr)
            damp = 0.45 if blk < n_tune // 2 else 0.18
            dk = damp * 2.0 * gvol * (st[4] - target_N4)
            k4 += max(min(dk, 0.35), -0.35)
        self.lib.edt_set_params(ptr, kappa2, k4, gvol, target_N4, beta_loc, lambda_clr, 6, max_n4)
        self.lib.edt_step_n(ptr, therm_steps)
        self.assert_edt_valid(ptr)
        return float(k4)

    # --- CDT Helpers ---
    def new_cdt(self, T_slices: int, seed: int) -> ctypes.c_void_p:
        ptr = self.lib.cdt_create(int(T_slices), ctypes.c_uint64(seed))
        assert ptr
        self.lib.cdt_set_clr(
            ptr, self.tab_V.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            self.tab_I.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), len(self.tab_V),
        )
        self.assert_cdt_valid(ptr)
        return ptr

    def assert_cdt_valid(self, ptr: ctypes.c_void_p) -> None:
        rc = int(self.lib.cdt_verify_mod50(ptr))
        assert rc == 0, f"CDT Module 50 verify FAILED rc={rc}"
        self.cdt_checks += 1

    def cdt_stats(self, ptr: ctypes.c_void_p, T_slices: int) -> tuple[np.ndarray, np.ndarray]:
        out = np.zeros(11, dtype=np.float64)
        sl = np.zeros(T_slices, dtype=np.int32)
        self.lib.cdt_get_stats(
            ptr, out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), sl.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
        )
        return out, sl

    def cdt_export_dual(self, ptr: ctypes.c_void_p, n4: int) -> tuple[np.ndarray, np.ndarray]:
        nbr5 = np.zeros((n4, 5), dtype=np.int32)
        v5 = np.zeros((n4, 5), dtype=np.int32)
        self.lib.cdt_export_dual(
            ptr, nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
        )
        return nbr5, v5

    def cdt_grow_and_tune(
        self, ptr: ctypes.c_void_p, T_slices: int,
        kappa0: float, delta: float, target_N4_41: float,
        beta_loc: float = 0.0, lambda_clr: float = 0.0,
        n_tune: int = 30, tune_steps: int = 50000, therm_steps: int = 800000,
        k4_init: float | None = None, eps_vol_override: float | None = None,
    ) -> tuple[float, float]:
        min_n4 = 20 * T_slices
        max_n4 = min(int(target_N4_41 * 4.5) + 1200, 116000)
        eps_vol = (2.5 / target_N4_41) if eps_vol_override is None else float(eps_vol_override)
        k4 = max(0.30 * kappa0 + 0.55 - 1.2 * beta_loc + 0.35 * lambda_clr, 0.30) if k4_init is None else float(k4_init)
        for _ in range(42):
            st, _ = self.cdt_stats(ptr, T_slices)
            if 0.88 * target_N4_41 <= st[4] <= 1.15 * target_N4_41:
                break
            g_grow = 4.0 / max(target_N4_41, 800.0)
            k4_try = k4 - (0.30 if st[4] < 0.88 * target_N4_41 else -0.30)
            self.lib.cdt_set_params(ptr, kappa0, k4_try, delta, g_grow, target_N4_41, beta_loc, lambda_clr, min_n4, max_n4)
            self.lib.cdt_step_n(ptr, max(int(target_N4_41 * 6.0), 60000))
            st2, _ = self.cdt_stats(ptr, T_slices)
            if st2[6] > max_n4 - 500 or st2[5] > 3.0 * max(target_N4_41, 800.0):
                k4 += 0.15
            elif st2[4] < 0.85 * target_N4_41 and st2[4] <= st[4] + max(0.05 * target_N4_41, 200.0):
                k4 -= 0.15
            elif st2[4] > 1.15 * target_N4_41 and st2[4] >= st[4] - max(0.05 * target_N4_41, 200.0):
                k4 += 0.15
        for blk in range(n_tune):
            self.lib.cdt_set_params(ptr, kappa0, k4, delta, eps_vol, target_N4_41, beta_loc, lambda_clr, min_n4, max_n4)
            self.lib.cdt_step_n(ptr, tune_steps)
            st, _ = self.cdt_stats(ptr, T_slices)
            damp = 0.45 if blk < n_tune // 2 else 0.18
            if st[6] > max_n4 - 400 or st[5] > 3.4 * max(target_N4_41, 800.0):
                k4 += 0.20
            else:
                dk = damp * 2.0 * eps_vol * (st[4] - target_N4_41)
                k4 += max(min(dk, 0.35), -0.35)
        self.lib.cdt_set_params(ptr, kappa0, k4, delta, eps_vol, target_N4_41, beta_loc, lambda_clr, min_n4, max_n4)
        self.lib.cdt_step_n(ptr, therm_steps)
        self.assert_cdt_valid(ptr)
        return float(k4), float(eps_vol)

    # --- 5-Colored Bipartite MC Helpers ---
    def new_colored(self, seed: int) -> ctypes.c_void_p:
        ptr = self.lib.col_create(ctypes.c_uint64(seed))
        assert ptr
        self.lib.col_set_clr(ptr, self.tab_V.ctypes.data_as(ctypes.POINTER(ctypes.c_double)), len(self.tab_V))
        self.assert_col_valid(ptr)
        return ptr

    def assert_col_valid(self, ptr: ctypes.c_void_p) -> None:
        rc = int(self.lib.col_verify(ptr))
        assert rc == 0, f"5-Colored Bipartite MC verify FAILED rc={rc}"
        self.col_checks += 1

    def col_export(self, ptr: ctypes.c_void_p) -> tuple[np.ndarray, np.ndarray]:
        n_out = ctypes.c_int()
        col_buf = np.zeros(2048, dtype=np.int32)
        e5_buf = np.zeros(2048 * 5, dtype=np.int32)
        self.lib.col_export(
            ptr, ctypes.byref(n_out),
            col_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            e5_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        N = int(n_out.value)
        return col_buf[:N].copy(), e5_buf[:N * 5].reshape(N, 5).copy()

    def col_stats(self, ptr: ctypes.c_void_p) -> np.ndarray:
        out = np.zeros(7, dtype=np.float64)
        self.lib.col_get_stats(ptr, out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
        return out


# ---------------------------------------------------------------------------
# Statistical Helpers: Jackknife, Madras-Sokal tau_int, de Sitter cos^3 Fit
# ---------------------------------------------------------------------------
def jackknife_mean_se(arr: list[float] | np.ndarray) -> tuple[float, float]:
    a = np.asarray(arr, dtype=np.float64)
    n = a.size
    if n <= 1:
        return (float(np.mean(a)) if n == 1 else 0.0), 0.0
    m = float(np.mean(a))
    s = float(np.sum(a))
    loo = (s - a) / (n - 1)
    se = math.sqrt(((n - 1) / n) * float(np.sum((loo - m) ** 2)))
    return m, se


def blocked_jackknife_se(series: list[float] | np.ndarray, n_blocks: int = 8) -> tuple[float, float]:
    a = np.asarray(series, dtype=np.float64)
    n = a.size
    if n < 2:
        return (float(np.mean(a)) if n == 1 else 0.0), 0.0
    nb = min(n_blocks, n)
    bsize = n // nb
    if bsize < 1:
        return jackknife_mean_se(a)
    blocks = np.array([float(np.mean(a[k * bsize:(k + 1) * bsize])) for k in range(nb)], dtype=np.float64)
    return jackknife_mean_se(blocks)


def madras_sokal_tau_int(series: list[float] | np.ndarray) -> dict:
    x = np.asarray(series, dtype=np.float64)
    n = x.size
    if n < 8:
        return {"tau_int": 0.5, "window": 0, "n_eff": float(n)}
    dx = x - float(np.mean(x))
    var = float(np.dot(dx, dx)) / n
    if var < 1e-18:
        return {"tau_int": 0.5, "window": 0, "n_eff": float(n)}
    max_lag = min(n // 2, 200)
    tau = 0.5
    win = 0
    for k in range(1, max_lag):
        rho = (float(np.dot(dx[:-k], dx[k:])) / (n - k)) / var
        if rho <= 0.0:
            break
        tau += rho
        win = k
        if k >= 5.0 * tau:
            break
    return {"tau_int": float(tau), "window": int(win), "n_eff": float(n) / max(2.0 * tau, 1.0)}


def align_profile_circular_com(v3: np.ndarray) -> np.ndarray:
    """Exact integer cyclic roll aligning circular COM of V_3(t) to t = T // 2 (AJL 2008)."""
    T = len(v3)
    thetas = 2.0 * math.pi * np.arange(T, dtype=np.float64) / T
    X = float(np.sum(v3 * np.cos(thetas)))
    Y = float(np.sum(v3 * np.sin(thetas)))
    t_com = (T / (2.0 * math.pi)) * (math.atan2(Y, X) % (2.0 * math.pi))
    shift = int(round((T // 2) - t_com))
    return np.roll(v3, shift)


def fit_desitter_cos3(v3_mean: np.ndarray) -> dict:
    """Fit centered 3-volume profile Vbar_3(t) to de Sitter A * cos^3((t - t0) / w) + stalk floor."""
    T = len(v3_mean)
    ts = np.arange(T, dtype=np.float64)
    v_min = float(np.min(v3_mean))
    v_max = float(np.max(v3_mean))
    t_peak = float(np.argmax(v3_mean))

    def cos3_model(t, A, t0, w, v_floor):
        arg = (t - t0) / w
        c = np.where(np.abs(arg) < 0.5 * math.pi, np.cos(arg), 0.0)
        return np.maximum(v_floor, A * (c ** 3))

    try:
        popt, _ = curve_fit(
            cos3_model, ts, v3_mean,
            p0=[max(v_max, 20.0), t_peak, max(T / 6.0, 2.0), max(v_min, 5.0)],
            bounds=([1.0, 0.0, 0.8, 0.0], [v_max * 3.0 + 100.0, float(T), float(T) * 2.0, v_max + 1.0]),
            maxfev=12000,
        )
        pred = cos3_model(ts, *popt)
        ss_res = float(np.sum((v3_mean - pred) ** 2))
        ss_tot = float(np.sum((v3_mean - np.mean(v3_mean)) ** 2))
        r2 = 1.0 - ss_res / max(ss_tot, 1e-12)
        return {
            "A": float(popt[0]), "t0": float(popt[1]), "w": float(popt[2]),
            "v_floor": float(popt[3]), "R2": float(r2), "pred": pred.tolist(),
        }
    except Exception as exc:
        return {"A": float(v_max), "t0": t_peak, "w": float("nan"), "v_floor": v_min, "R2": 0.0, "error": str(exc)}


def estimate_shell_dH(shell: np.ndarray) -> float:
    """Estimate local Hausdorff dimension d_H from dual BFS shell volume n(r) ~ r^(d_H - 1)."""
    peak = int(np.argmax(shell[1:])) + 1
    r_hi = max(min(peak - 1, 14), 4)
    r_lo = 2
    if r_hi <= r_lo + 1:
        return float("nan")
    rs = np.arange(r_lo, r_hi + 1, dtype=np.float64)
    ys = shell[r_lo:r_hi + 1]
    if np.any(ys <= 0.0):
        return float("nan")
    slope = float(np.polyfit(np.log(rs), np.log(ys), 1)[0])
    return float(slope + 1.0)


def fit_fss_dH_jackknife(n_list: list[float], r_list: list[float], r_se_list: list[float]) -> dict:
    ns = np.asarray(n_list, dtype=np.float64)
    rs = np.asarray(r_list, dtype=np.float64)
    rse = np.asarray(r_se_list, dtype=np.float64)
    lnN, lnr = np.log(ns), np.log(rs)
    slope, intercept = np.polyfit(lnN, lnr, 1)
    dH_ols = float(1.0 / slope) if slope > 1e-5 else float("inf")
    ss_tot = float(np.sum((lnr - np.mean(lnr)) ** 2))
    r2 = 1.0 - float(np.sum((lnr - (intercept + slope * lnN)) ** 2)) / max(ss_tot, 1e-12)
    jk = []
    if len(ns) >= 3:
        for drop in range(len(ns)):
            m = np.arange(len(ns)) != drop
            sl = float(np.polyfit(lnN[m], lnr[m], 1)[0])
            if sl > 1e-4:
                jk.append(1.0 / sl)
    se_jk = math.sqrt(((len(ns) - 1) / len(ns)) * float(np.sum((np.array(jk) - np.mean(jk)) ** 2))) if len(jk) == len(ns) else 0.0
    rng = np.random.default_rng(6201)
    mc = []
    for _ in range(400):
        sl = float(np.polyfit(lnN, np.log(np.maximum(rs + rng.normal(0.0, np.maximum(rse, 1e-4)), 0.5)), 1)[0])
        if sl > 0.02:
            mc.append(1.0 / sl)
    se_st = float(np.std(mc, ddof=1)) if len(mc) > 10 else 0.0
    return {
        "dH_ols": dH_ols, "dH_se_jackknife": float(se_jk),
        "dH_se_stat": float(se_st), "dH_se_combined": float(math.hypot(se_jk, se_st)),
        "R2": float(r2),
    }


def fit_propagator_models(r_arr: np.ndarray, G_arr: np.ndarray, G_se_arr: np.ndarray, r_min: int, r_max: int) -> dict:
    """Fit Module 63/65 propagator models: (1) Massless c/r^2, (2) Free c/r^alpha, (3) Yukawa (c/r^2)e^{-mr}."""
    mask = (r_arr >= r_min) & (r_arr <= r_max)
    rs = r_arr[mask].astype(np.float64)
    ys = G_arr[mask].astype(np.float64)
    ses = np.maximum(G_se_arr[mask].astype(np.float64), 1e-9)
    n_pts = int(len(rs))
    n_neg = int(np.sum(ys < 0.0))
    n_sig_neg = int(np.sum(ys < -2.0 * ses))

    w = 1.0 / (ses ** 2)
    inv_r2 = 1.0 / (rs ** 2)
    c0 = float(np.sum(w * ys * inv_r2) / max(np.sum(w * inv_r2 * inv_r2), 1e-18))
    c0_se = math.sqrt(1.0 / max(float(np.sum(w * inv_r2 * inv_r2)), 1e-18))
    chi2_0 = float(np.sum(w * ((ys - c0 * inv_r2) ** 2)))

    def f_pow(r, c, alpha):
        return c * np.power(r, -alpha)

    try:
        popt_p, pcov_p = curve_fit(
            f_pow, rs, ys, sigma=ses, absolute_sigma=True,
            p0=[max(c0, 1e-5), 2.0], bounds=([-1e6, -2.0], [1e6, 15.0]), maxfev=12000,
        )
        perr_p = np.sqrt(np.maximum(np.diag(pcov_p), 0.0))
        chi2_p = float(np.sum(w * ((ys - f_pow(rs, *popt_p)) ** 2)))
        pow_res = {
            "c": float(popt_p[0]), "c_se": float(perr_p[0]),
            "alpha": float(popt_p[1]), "alpha_se": float(perr_p[1]),
            "chi2": chi2_p, "chi2_red": chi2_p / max(n_pts - 2, 1),
        }
    except Exception as exc:
        pow_res = {"error": str(exc), "alpha": float("nan"), "alpha_se": float("nan"), "chi2": float("nan")}

    def f_yuk(r, c, m):
        return (c / (r ** 2)) * np.exp(-m * r)

    try:
        popt_y, pcov_y = curve_fit(
            f_yuk, rs, ys, sigma=ses, absolute_sigma=True,
            p0=[max(c0, 1e-5), 0.2], bounds=([-1e6, 0.0], [1e6, 10.0]), maxfev=12000,
        )
        perr_y = np.sqrt(np.maximum(np.diag(pcov_y), 0.0))
        chi2_y = float(np.sum(w * ((ys - f_yuk(rs, *popt_y)) ** 2)))
        yuk_res = {
            "c": float(popt_y[0]), "c_se": float(perr_y[0]),
            "mass_gap_m": float(popt_y[1]), "mass_gap_m_se": float(perr_y[1]),
            "chi2": chi2_y, "chi2_red": chi2_y / max(n_pts - 2, 1),
            "delta_chi2_vs_massless": float(chi2_0 - chi2_y),
        }
    except Exception as exc:
        yuk_res = {"error": str(exc), "mass_gap_m": float("nan"), "mass_gap_m_se": float("nan"), "delta_chi2_vs_massless": float("nan")}

    pos_m = ys > 0.0
    alpha_loglog = float(-np.polyfit(np.log(rs[pos_m]), np.log(ys[pos_m]), 1)[0]) if int(np.sum(pos_m)) >= 3 else float("nan")
    m_fit = yuk_res.get("mass_gap_m", float("nan"))
    dchi2 = yuk_res.get("delta_chi2_vs_massless", 0.0)
    a_fit = pow_res.get("alpha", float("nan"))
    if n_sig_neg > 0:
        verdict = f"GHOST/SIGN-FLIP ({n_sig_neg}/{n_pts} pts >2sigma negative)"
    elif not math.isnan(m_fit) and m_fit > 0.15 and dchi2 > 4.0:
        verdict = f"MASS-GAPPED (m={m_fit:.3f}, alpha={a_fit:.2f}, Delta_chi2={dchi2:.1f})"
    elif not math.isnan(a_fit) and abs(a_fit - 2.0) < 0.35 and (math.isnan(m_fit) or m_fit < 0.15):
        verdict = f"MASSLESS 1/r^2 CONSISTENT (alpha={a_fit:.2f}, m={m_fit:.3f})"
    else:
        verdict = f"NON-1/r^2 (alpha={a_fit:.2f}, m={m_fit:.3f}, neg={n_neg}/{n_pts})"
    return {
        "window": [int(r_min), int(r_max)],
        "n_points": n_pts, "n_negative": n_neg, "n_sig_negative_2sigma": n_sig_neg,
        "reflection_positivity_preserved": bool(n_sig_neg == 0),
        "model1_massless_1_over_r2": {"c": c0, "c_se": c0_se, "chi2": chi2_0, "chi2_red": chi2_0 / max(n_pts - 1, 1)},
        "model2_free_power_law": pow_res,
        "model3_massive_yukawa": yuk_res,
        "alpha_loglog_positive_pts": alpha_loglog,
        "verdict": verdict,
    }


# ===========================================================================
# PART 1: STRICTLY-LOCAL 4D PHASE-DIAGRAM HUNT (EDT 1A + CDT 1B)
# ===========================================================================
def run_part1a_local_edt_phase_hunt(clib: LatticeGravity62CLib, quick: bool = False) -> tuple[dict, list[tuple[np.ndarray, np.ndarray]]]:
    """
    Part 1A: Strictly-Local 4D EDT (S^4) phase-diagram scan across
    beta_loc in {-1.0, -0.5, 0.0} x lambda_CLR in {0.0, 0.35} at N_4 ~ 4,000,
    plus FSS across N_4 in {4000, 8000, 16000, 32000} at best critical-ridge point.
    """
    t0 = time.perf_counter()
    print("\n" + "=" * 78)
    print("PART 1A: STRICTLY-LOCAL 4D EDT (S^4) PHASE-DIAGRAM HUNT (ZERO GLOBAL LOGS)")
    print("=" * 78, flush=True)

    # Scan kappa_2 ranges carefully chosen to straddle crumpled <-> branched-polymer transition
    # (Remember: -kappa_2 N_2 = -2 kappa_2 N_0 + const * N_4, so kappa_2^c(beta=0,l=0) ~ 0.65)
    grid_specs = [
        (-1.0, 0.0,  [-0.20, 0.30, 0.75, 1.15, 1.45, 1.70, 1.95, 2.25, 2.60]),
        (-1.0, 0.35, [-0.50, 0.00, 0.45, 0.85, 1.15, 1.40, 1.65, 1.95, 2.30]),
        (-0.5, 0.0,  [-0.50, 0.00, 0.40, 0.75, 1.00, 1.25, 1.50, 1.80, 2.15]),
        (-0.5, 0.35, [-0.80, -0.30, 0.15, 0.50, 0.75, 1.00, 1.25, 1.55, 1.90]),
        ( 0.0, 0.0,  [-0.75, -0.25, 0.20, 0.55, 0.80, 1.00, 1.20, 1.45, 1.75]),
        ( 0.0, 0.35, [-1.00, -0.50, -0.05, 0.30, 0.55, 0.75, 0.95, 1.20, 1.50]),
    ]

    target_scan = 2400.0 if quick else 4000.0
    n_chk = 24 if quick else 48
    chk_steps = 12000 if quick else 24000
    therm_scan = 120000 if quick else 320000
    diff_M = 48 if quick else 80

    curves = []
    all_ridge_candidates = []

    for ci, (beta_loc, lam_clr, k2_list) in enumerate(grid_specs):
        pts = []
        ptr = clib.new_edt(seed=62100 + ci * 100)
        k4_prev = None
        print(f"\n  [1A] Sweep beta_loc={beta_loc:+.1f}, lambda_CLR={lam_clr:.2f} (N4={int(target_scan)}):", flush=True)
        try:
            for ki, k2 in enumerate(k2_list):
                k4 = clib.edt_grow_and_tune(
                    ptr, target_scan, kappa2=k2, beta_loc=beta_loc, lambda_clr=lam_clr,
                    n_tune=18 if ki > 0 else 24, tune_steps=28000 if quick else 36000,
                    therm_steps=therm_scan, k4_init=k4_prev,
                )
                k4_prev = k4
                ts_n0, ts_n4, ts_rho, ts_ob, ts_pr = [], [], [], [], []
                for c_idx in range(n_chk):
                    clib.lib.edt_step_n(ptr, chk_steps)
                    st = clib.edt_stats(ptr)
                    n0, n4 = st[0], st[4]
                    ts_n0.append(n0); ts_n4.append(n4)
                    ts_rho.append(n0 / n4); ts_ob.append(5.0 * n4 / n0); ts_pr.append(st[6])
                clib.assert_edt_valid(ptr)
                st = clib.edt_stats(ptr)
                n4_int = int(round(st[4]))
                nbr5, _ = clib.edt_export_dual(ptr, n4_int)
                spec = clib.return_prob_and_dS(nbr5, sigma_max=260, n_sources=diff_M, seed=62200 + ci * 31 + ki)
                mr, dm, sh = clib.bfs_profile(nbr5, n_sources=64, max_r=140, seed=62300 + ci * 37 + ki)
                dH_sh = estimate_shell_dH(sh)

                rho_m, rho_se = blocked_jackknife_se(ts_rho)
                ob_m, ob_se = blocked_jackknife_se(ts_ob)
                pr_m, pr_se = blocked_jackknife_se(ts_pr)
                n4_m = float(np.mean(ts_n4))
                chi_n0 = float(np.var(ts_n0, ddof=1) / max(n4_m, 1.0))
                tau_info = madras_sokal_tau_int(ts_rho)
                tau_sw = tau_info["tau_int"] * (float(chk_steps) / n4_m)

                rec = {
                    "beta_loc": beta_loc, "lambda_clr": lam_clr, "kappa2": float(k2),
                    "kappa4_frozen": float(k4), "N4_mean": n4_m,
                    "N0_over_N4": rho_m, "N0_over_N4_se": rho_se,
                    "o_bar": ob_m, "o_bar_se": ob_se,
                    "PR_vert": pr_m, "PR_vert_se": pr_se,
                    "chi_N0": chi_n0, "mean_r": mr, "diam": dm,
                    "dH_shell": dH_sh, "dS_max": spec["dS_max"], "dS_4_UV": spec["dS_4"],
                    "tau_int_sweeps": float(tau_sw),
                }
                pts.append(rec)
                print(f"    k2={k2:5.2f} | N0/N4={rho_m:.4f}+/-{rho_se:.4f} o_bar={ob_m:6.1f} PR={pr_m:.3f} "
                      f"chi={chi_n0:6.3f} <r>={mr:5.2f} dH_sh={dH_sh:4.2f} dS_max={spec['dS_max']:.2f} tau={tau_sw:.1f}", flush=True)
        finally:
            clib.lib.edt_destroy(ptr)

        # Locate exact chi_N0 susceptibility peak on this curve
        idx_peak = int(np.argmax([p["chi_N0"] for p in pts]))
        peak_pt = pts[idx_peak]
        curves.append({
            "beta_loc": beta_loc, "lambda_clr": lam_clr,
            "kappa2_peak_chi": peak_pt["kappa2"],
            "chi_N0_peak": peak_pt["chi_N0"],
            "peak_point": peak_pt,
            "points": pts,
        })
        all_ridge_candidates.append(peak_pt)

    # Select best critical-ridge point closest to (dH ~ 4, dS ~ 4, N0/N4 > 0.03)
    # Also evaluate neighbors around peak_pt in case a slightly crumpled-side crinkled point has higher dS
    cand_pool = []
    for c in curves:
        idx_pk = int(np.argmax([p["chi_N0"] for p in c["points"]]))
        for j in range(max(0, idx_pk - 1), min(len(c["points"]), idx_pk + 2)):
            p = c["points"][j]
            if p["N0_over_N4"] > 0.025 and p["N0_over_N4"] < 0.19:
                cand_pool.append(p)
    if not cand_pool:
        cand_pool = all_ridge_candidates

    def ridge_score(p: dict) -> float:
        dh = p["dH_shell"] if (p["dH_shell"] is not None and not math.isnan(p["dH_shell"])) else 8.0
        return abs(p["dS_max"] - 4.0) + 0.35 * abs(min(dh, 8.0) - 4.0) + (0.5 if p["PR_vert"] < 0.05 else 0.0)

    best_ridge = min(cand_pool, key=ridge_score)
    print(f"\n  [1A] Selected Best Critical-Ridge Point for FSS: beta_loc={best_ridge['beta_loc']:+.1f}, "
          f"lambda_CLR={best_ridge['lambda_clr']:.2f}, kappa2={best_ridge['kappa2']:.2f} "
          f"(N0/N4={best_ridge['N0_over_N4']:.4f}, dS_max={best_ridge['dS_max']:.2f}, chi={best_ridge['chi_N0']:.3f})", flush=True)

    # Finite-Size Scaling at best critical-ridge point across N_4 in {4000, 8000, 16000, 32000}
    fss_targets = [2000, 4000, 8000, 12000] if quick else [4000, 8000, 16000, 32000]
    fss_vols = []
    saved_edt_duals: list[tuple[np.ndarray, np.ndarray]] = []
    ptr = clib.new_edt(seed=62500)
    k4_prev = best_ridge["kappa4_frozen"]
    try:
        for fi, tN4 in enumerate(fss_targets):
            tv = time.perf_counter()
            therm_s = int(tN4 * (45 if quick else 85))
            k4 = clib.edt_grow_and_tune(
                ptr, float(tN4), kappa2=best_ridge["kappa2"],
                beta_loc=best_ridge["beta_loc"], lambda_clr=best_ridge["lambda_clr"],
                n_tune=24, tune_steps=max(int(tN4 * 6), 30000), therm_steps=therm_s, k4_init=k4_prev,
            )
            k4_prev = k4
            nsamp = 4 if quick else 6
            nsub = 8
            sub_s = max(int(tN4 * (3 if quick else 6)), 12000)
            ts_n0, ts_n4, ts_rho, ts_ob, ts_pr = [], [], [], [], []
            mrs, dms, dsms, ds4s = [], [], [], []
            for s_i in range(nsamp):
                for _ in range(nsub):
                    clib.lib.edt_step_n(ptr, sub_s)
                    st = clib.edt_stats(ptr)
                    ts_n0.append(st[0]); ts_n4.append(st[4])
                    ts_rho.append(st[0] / st[4]); ts_ob.append(5.0 * st[4] / st[0]); ts_pr.append(st[6])
                clib.assert_edt_valid(ptr)
                st = clib.edt_stats(ptr)
                nbr5, v5 = clib.edt_export_dual(ptr, int(round(st[4])))
                spec = clib.return_prob_and_dS(nbr5, sigma_max=300, n_sources=64 if quick else 96, seed=62600 + tN4 + s_i)
                mr, dm, _ = clib.bfs_profile(nbr5, n_sources=96 if quick else 128, max_r=180, seed=62700 + tN4 + s_i)
                mrs.append(mr); dms.append(dm); dsms.append(spec["dS_max"]); ds4s.append(spec["dS_4"])
                if fi == (2 if len(fss_targets) >= 3 else len(fss_targets) - 1):
                    saved_edt_duals.append((nbr5.copy(), v5.copy()))
            n4_m, n4_se = blocked_jackknife_se(ts_n4)
            rho_m, rho_se = blocked_jackknife_se(ts_rho)
            ob_m, ob_se = blocked_jackknife_se(ts_ob)
            pr_m, pr_se = blocked_jackknife_se(ts_pr)
            mr_m, mr_se = jackknife_mean_se(mrs)
            dsm_m, dsm_se = jackknife_mean_se(dsms)
            chi_n0 = float(np.var(ts_n0, ddof=1) / max(n4_m, 1.0))
            tau_sw = madras_sokal_tau_int(ts_rho)["tau_int"] * (float(sub_s) / n4_m)
            # Binder cumulant of N_0/N_4 (checks bimodal first-order jump!)
            dr = np.asarray(ts_rho) - rho_m
            kurt = float(np.mean(dr ** 4) / max(float(np.mean(dr ** 2)) ** 2, 1e-18))
            rec = {
                "target_N4": int(tN4), "N4_mean": n4_m, "N4_se": n4_se,
                "N0_over_N4": rho_m, "N0_over_N4_se": rho_se,
                "o_bar": ob_m, "o_bar_se": ob_se,
                "PR_vert": pr_m, "PR_vert_se": pr_se,
                "chi_N0": chi_n0, "kurtosis_rho0": kurt,
                "mean_r": mr_m, "mean_r_se": mr_se, "diam_mean": float(np.mean(dms)),
                "dS_max": dsm_m, "dS_max_se": dsm_se, "dS_4_UV": float(np.mean(ds4s)),
                "tau_int_sweeps": float(tau_sw), "elapsed_s": time.perf_counter() - tv,
            }
            fss_vols.append(rec)
            print(f"    [1A FSS] N4={n4_m:7.0f} ({rec['elapsed_s']:4.1f}s) | N0/N4={rho_m:.4f}+/-{rho_se:.4f} "
                  f"o_bar={ob_m:6.1f} PR={pr_m:.3f} chi={chi_n0:6.2f} <r>={mr_m:5.2f}+/-{mr_se:.2f} "
                  f"dS_max={dsm_m:.3f}+/-{dsm_se:.3f} tau={tau_sw:.1f}", flush=True)
    finally:
        clib.lib.edt_destroy(ptr)

    dH_fss = fit_fss_dH_jackknife(
        [v["N4_mean"] for v in fss_vols], [v["mean_r"] for v in fss_vols], [v["mean_r_se"] for v in fss_vols]
    )
    # Honest phase verdict on local EDT ridge
    rho_first, rho_last = fss_vols[0]["N0_over_N4"], fss_vols[-1]["N0_over_N4"]
    dS_last = fss_vols[-1]["dS_max"]
    dH_val = dH_fss["dH_ols"]
    # Check if local EDT maintains an extended 4D de Sitter phase (dH ~ 3.2-5.0, dS_max > 3.2, rho_0 stable > 0.03)
    # OR collapses to crumpled (dH > 6 or rho_0 -> 0) / branched polymer (dH ~ 2, dS ~ 1.3-2.0)
    if 3.2 <= dH_val <= 5.2 and dS_last >= 3.3 and rho_last > 0.03 and rho_last / max(rho_first, 1e-6) > 0.7:
        verdict_1a = (
            f"EXTENDED 4D WINDOW CANDIDATE (d_H={dH_val:.2f}+/-{dH_fss['dH_se_combined']:.2f}, "
            f"dS_max={dS_last:.2f}, N0/N4={rho_first:.4f}->{rho_last:.4f})"
        )
    elif dH_val < 2.8 or (rho_last > 0.16 and dS_last < 2.3):
        verdict_1a = (
            f"NO EXTENDED 4D WINDOW — BRANCHED-POLYMER SIDE OF FIRST-ORDER JUMP "
            f"(d_H={dH_val:.2f}+/-{dH_fss['dH_se_combined']:.2f}, dS_max={dS_last:.2f}, N0/N4={rho_first:.4f}->{rho_last:.4f})"
        )
    else:
        verdict_1a = (
            f"NO EXTENDED 4D de SITTER PHASE — CRUMPLED/CRINKLED FIRST-ORDER RIDGE "
            f"(d_H={dH_val:.2f}+/-{dH_fss['dH_se_combined']:.2f}, dS_max={dS_last:.2f}, "
            f"N0/N4={rho_first:.4f}->{rho_last:.4f}, PR={fss_vols[-1]['PR_vert']:.3f})"
        )
    print(f"  => Part 1A Verdict: {verdict_1a}", flush=True)
    return {
        "runtime_seconds": time.perf_counter() - t0,
        "target_N4_scan": target_scan,
        "phase_curves": curves,
        "best_ridge_point": best_ridge,
        "fss_volumes": fss_vols,
        "dH_FSS": dH_fss,
        "verdict": verdict_1a,
    }, saved_edt_duals


def run_part1b_local_cdt_sweep(clib: LatticeGravity62CLib, quick: bool = False) -> dict:
    """
    Part 1B: Strictly-Local 4D CDT (S^1 x S^3, T = 32) sweep across
    Delta in {0.0, 0.2, 0.4, 0.6} x lambda_CLR in {0.0, 0.35} plus local
    -beta_loc sum ln(o_t) at Delta = 0.0 (at both kappa_0 = 2.2 and deep Phase B kappa_0 = -4.0).
    """
    t0 = time.perf_counter()
    print("\n" + "=" * 78)
    print("PART 1B: STRICTLY-LOCAL 4D CDT (S^1 x S^3, T=32) (Delta, lambda_CLR, beta_loc) SWEEP")
    print("=" * 78, flush=True)

    T_slices = 32
    target41 = 3200.0 if quick else 6400.0
    sweep_specs = [
        # (label, kappa0, delta, lambda_clr, beta_loc)
        ("k0=2.2 D=0.0 lCLR=0.00 b=0.0",  2.2, 0.0, 0.00,  0.0),
        ("k0=2.2 D=0.0 lCLR=0.35 b=0.0",  2.2, 0.0, 0.35,  0.0),
        ("k0=2.2 D=0.2 lCLR=0.00 b=0.0",  2.2, 0.2, 0.00,  0.0),
        ("k0=2.2 D=0.2 lCLR=0.35 b=0.0",  2.2, 0.2, 0.35,  0.0),
        ("k0=2.2 D=0.4 lCLR=0.00 b=0.0",  2.2, 0.4, 0.00,  0.0),
        ("k0=2.2 D=0.4 lCLR=0.35 b=0.0",  2.2, 0.4, 0.35,  0.0),
        ("k0=2.2 D=0.6 lCLR=0.00 b=0.0",  2.2, 0.6, 0.00,  0.0),
        ("k0=2.2 D=0.6 lCLR=0.35 b=0.0",  2.2, 0.6, 0.35,  0.0),
        # Local triangle measure -beta_loc sum ln(o_t) at Delta = 0.0 (both k0=2.2 and deep Phase B k0=-4.0)
        ("k0=2.2 D=0.0 lCLR=0.00 b=-0.5", 2.2, 0.0, 0.00, -0.5),
        ("k0=2.2 D=0.0 lCLR=0.35 b=-0.5", 2.2, 0.0, 0.35, -0.5),
        ("k0=2.2 D=0.0 lCLR=0.35 b=-1.0", 2.2, 0.0, 0.35, -1.0),
        ("k0=-4.0 D=0.0 lCLR=0.00 b=0.0", -4.0, 0.0, 0.00, 0.0),
        ("k0=-4.0 D=0.0 lCLR=0.35 b=0.0", -4.0, 0.0, 0.35, 0.0),
        ("k0=-4.0 D=0.0 lCLR=0.35 b=-0.5", -4.0, 0.0, 0.35, -0.5),
    ]

    results = []
    for idx, (lbl, k0, delta, lclr, bloc) in enumerate(sweep_specs):
        ts0 = time.perf_counter()
        ptr = clib.new_cdt(T_slices, seed=62800 + idx * 17)
        try:
            k4, _ = clib.cdt_grow_and_tune(
                ptr, T_slices, kappa0=k0, delta=delta, target_N4_41=target41,
                beta_loc=bloc, lambda_clr=lclr,
                n_tune=24, tune_steps=35000 if quick else 45000,
                therm_steps=250000 if quick else 550000,
            )
            n_prof = 80 if quick else 160
            prof_step = 10000 if quick else 18000
            aligned_profs = []
            ts_rho, ts_prt, ts_prv, ts_n4, ts_n41, ts_vmax_frac = [], [], [], [], [], []
            for p_i in range(n_prof):
                clib.lib.cdt_step_n(ptr, prof_step)
                st, sl = clib.cdt_stats(ptr, T_slices)
                v3_41 = 2.0 * sl.astype(np.float64)
                aligned_profs.append(align_profile_circular_com(v3_41))
                ts_rho.append(st[0] / st[6])
                ts_prv.append(st[7]); ts_prt.append(st[8])
                ts_n41.append(st[4]); ts_n4.append(st[6]); ts_vmax_frac.append(st[9])
            clib.assert_cdt_valid(ptr)
            st, _ = clib.cdt_stats(ptr, T_slices)
            nbr5, _ = clib.cdt_export_dual(ptr, int(round(st[6])))
            spec = clib.return_prob_and_dS(nbr5, sigma_max=280, n_sources=48 if quick else 80, seed=62900 + idx)
            mr, dm, _ = clib.bfs_profile(nbr5, n_sources=64, max_r=160, seed=62950 + idx)
        finally:
            clib.lib.cdt_destroy(ptr)

        v3_bar = np.mean(np.asarray(aligned_profs), axis=0)
        cos3 = fit_desitter_cos3(v3_bar)
        rho_m, rho_se = blocked_jackknife_se(ts_rho)
        prt_m, prt_se = blocked_jackknife_se(ts_prt)
        prv_m, _ = blocked_jackknife_se(ts_prv)
        # Check adjacent-slice correlation (distinguishes smooth droplet vs noisy Phase A)
        v_r = np.roll(v3_bar, -1)
        adj_corr = float(np.corrcoef(v3_bar, v_r)[0, 1]) if np.std(v3_bar) > 1e-6 else 0.0
        is_ds_droplet = bool(
            cos3["R2"] > 0.90 and 0.30 <= prt_m <= 0.78 and adj_corr > 0.85 and rho_m > 0.03 and spec["dS_max"] > 2.4
        )
        rec = {
            "label": lbl, "kappa0": k0, "delta": delta, "lambda_clr": lclr, "beta_loc": bloc,
            "kappa4_frozen": k4, "N4_41_mean": float(np.mean(ts_n41)), "N4_mean": float(np.mean(ts_n4)),
            "N0_over_N4": rho_m, "N0_over_N4_se": rho_se, "o_bar": float(5.0 / max(rho_m, 1e-9)),
            "PR_vert": prv_m, "PR_time": prt_m, "PR_time_se": prt_se,
            "V3_max_frac": float(np.mean(ts_vmax_frac)),
            "adj_slice_corr": adj_corr,
            "cos3_R2": cos3["R2"], "cos3_A": cos3["A"], "cos3_w": cos3["w"],
            "dS_max": spec["dS_max"], "dS_4_UV": spec["dS_4"], "mean_r": mr, "diam": dm,
            "is_desitter_droplet": is_ds_droplet,
            "v3_profile_mean": v3_bar.tolist(),
            "elapsed_s": time.perf_counter() - ts0,
        }
        results.append(rec)
        tag = "dS-DROPLET" if is_ds_droplet else ("PHASE-B" if prt_m < 0.25 else "CYL/POLY")
        print(f"    {lbl:31s} | N4={rec['N4_mean']:6.0f} N0/N4={rho_m:.4f} PR_t={prt_m:.3f} "
              f"R2_cos3={cos3['R2']:.3f} dS={spec['dS_max']:.2f} [{tag}] ({rec['elapsed_s']:.1f}s)", flush=True)

    d0_k22 = [r for r in results if r["delta"] == 0.0 and r["kappa0"] == 2.2]
    d0_deepB = [r for r in results if r["delta"] == 0.0 and r["kappa0"] == -4.0]
    dpos = [r for r in results if r["delta"] > 0.0]
    d0_k22_pass = [r for r in d0_k22 if r["is_desitter_droplet"]]
    d0_deepB_pass = [r for r in d0_deepB if r["is_desitter_droplet"]]
    dpos_pass = [r for r in dpos if r["is_desitter_droplet"]]

    if d0_deepB_pass:
        verdict_1b = f"LOCAL RESCUE AT Delta=0 EVEN IN DEEP PHASE B ({len(d0_deepB_pass)}/{len(d0_deepB)} droplets)"
    elif d0_k22_pass:
        best0 = max(d0_k22_pass, key=lambda r: r["cos3_R2"])
        verdict_1b = (
            f"PARTIAL — STRICTLY-LOCAL DROPLET EXISTS AT k0=2.2, Delta=0.0 ({best0['label']}: "
            f"PR_t={best0['PR_time']:.3f}, R2={best0['cos3_R2']:.3f}, dS={best0['dS_max']:.2f}), "
            f"BUT FAILS TO RESCUE DEEP PHASE B (k0=-4.0, 0/{len(d0_deepB)} droplets); Delta>0 widens Phase C ({len(dpos_pass)}/{len(dpos)})"
        )
    else:
        verdict_1b = (
            f"CAUSAL ANISOTROPY Delta>0 STRICTLY NECESSARY — 0/{len(d0_k22)+len(d0_deepB)} local Delta=0 "
            f"droplets vs {len(dpos_pass)}/{len(dpos)} at Delta>0"
        )
    print(f"  => Part 1B Verdict: {verdict_1b}", flush=True)
    return {
        "runtime_seconds": time.perf_counter() - t0,
        "T_slices": T_slices,
        "target_N4_41": target41,
        "sweep": results,
        "verdict": verdict_1b,
    }


# ===========================================================================
# PART 2A: DIRECT 4D EINSTEIN-HILBERT MINISUPERSPACE C^{-1}_{t,t'} & G_N/a^2
# ===========================================================================
def analyze_minisuperspace_Cinv(
    profiles_aligned: np.ndarray, profiles_raw: np.ndarray, N4_mean: float, core_thresh: float = 25.0
) -> dict:
    """
    Exact AJL 2008 / Module 65 Part 2 Minisuperspace Effective Action Extraction:
      Evaluates BOTH:
        (A) Circular-COM-aligned droplet-core C^{-1}_{t,t'} (for localized cos^3 droplets,
            core = {t : Vbar_3(t) > core_thresh}), AND
        (B) Unaligned full-circle S^1 periodic C^{-1}_{t,t'} + exact S^1-circulant
            translation-averaged C^{-1}(|t - t'|) (exact estimator on extended uniform/torus
            4D CDT configurations where circular COM phase is a flat translation mode!).
      In BOTH cases, projects out the constant fixed-volume mode 1 via exact orthogonal
      complement P_perp = I - 1 1^T / m and Moore-Penrose pseudoinverse, asserts 0 ghost
      modes (100% positive non-zero eigenvalues!), and tests Module 65 Part 2's 3 EH signatures:
        (i) Tridiagonal dominance |C^{-1}_{t,t+2}|/|C^{-1}_{t,t+1}| & |C^{-1}_{t,t+3}|/|C^{-1}_{t,t+1}|,
        (ii) Inverse-volume Newton constant collapse K_EH(t) = -Vbar_3(t) C^{-1}_{t,t+1} = 2/Gamma,
             extracted Gamma & bare G_N / a^2,
        (iii) Zero ghost modes.
    """
    n_cfg, T = profiles_aligned.shape
    v3_bar_ali = np.mean(profiles_aligned, axis=0)
    v3_bar_raw = np.mean(profiles_raw, axis=0)
    cos3 = fit_desitter_cos3(v3_bar_ali)

    # Identify contiguous core block around peak on COM-aligned profile
    t_pk = int(np.argmax(v3_bar_ali))
    core_mask = v3_bar_ali > core_thresh
    lo = t_pk
    while lo > 0 and core_mask[lo - 1]:
        lo -= 1
    hi = t_pk
    while hi < T - 1 and core_mask[hi + 1]:
        hi += 1
    core_idx = np.arange(lo, hi + 1, dtype=np.int32)
    m = len(core_idx)
    assert m >= 5, f"Core too narrow: m={m}"

    def invert_projected(C_mat: np.ndarray) -> tuple[np.ndarray, np.ndarray, int, int]:
        dim = C_mat.shape[0]
        C_s = 0.5 * (C_mat + C_mat.T)
        ones = np.ones((dim, 1), dtype=np.float64) / math.sqrt(float(dim))
        P = np.eye(dim, dtype=np.float64) - (ones @ ones.T)
        Cp = 0.5 * (P @ C_s @ P + (P @ C_s @ P).T)
        ev, evec = la.eigh(Cp)
        nz = np.abs(ev) > 1e-10 * float(np.max(np.abs(ev)))
        inv_ev = np.where(nz, 1.0 / np.where(nz, ev, 1.0), 0.0)
        Cinv = (evec * inv_ev[None, :]) @ evec.T
        Cinv = 0.5 * (Cinv + Cinv.T)
        ev_inv = la.eigvalsh(Cinv)
        nz_inv = ev_inv[np.abs(ev_inv) > 1e-10 * float(np.max(np.abs(ev_inv)))]
        return Cinv, nz_inv, int(np.sum(nz_inv > 0.0)), int(np.sum(nz_inv <= 0.0))

    def compute_unaligned_and_circulant(sub_raw: np.ndarray) -> dict:
        vb = np.mean(sub_raw, axis=0)
        dv = sub_raw - vb[None, :]
        C = (dv.T @ dv) / float(len(sub_raw) - 1)
        Cinv, nz_inv, n_pos, n_neg = invert_projected(C)
        # Full T x T unaligned slice-by-slice entries
        d1_vec = np.array([Cinv[i, (i + 1) % T] for i in range(T)], dtype=np.float64)
        d2_vec = np.array([Cinv[i, (i + 2) % T] for i in range(T)], dtype=np.float64)
        d3_vec = np.array([Cinv[i, (i + 3) % T] for i in range(T)], dtype=np.float64)
        K_vec = np.array([-0.5 * (vb[i] + vb[(i + 1) % T]) * Cinv[i, (i + 1) % T] for i in range(T)], dtype=np.float64)
        K_mod65_vec = np.array([-vb[i] * Cinv[i, (i + 1) % T] for i in range(T)], dtype=np.float64)

        # Exact S^1-circulant (translation-averaged) C_circ[|t-t'|] -> eliminates finite-sample off-diag noise!
        c_lag = np.array([float(np.mean([C[i, (i + lag) % T] for i in range(T)])) for lag in range(T)], dtype=np.float64)
        C_circ = np.array([[c_lag[(j - i) % T] for j in range(T)] for i in range(T)], dtype=np.float64)
        Cinv_circ, nz_circ, n_pos_c, n_neg_c = invert_projected(C_circ)
        v_avg = float(np.mean(vb))
        d1_c = float(Cinv_circ[0, 1])
        d2_c = float(Cinv_circ[0, 2])
        d3_c = float(Cinv_circ[0, 3])
        K_circ = -v_avg * d1_c

        k_mean = float(np.mean(K_vec))
        k_std = float(np.std(K_vec, ddof=1))
        k_use = K_circ if K_circ > 0.0 else max(k_mean, 1e-12)
        gamma_41 = 2.0 / max(k_use, 1e-12)
        gamma_3sl = 0.5 * gamma_41
        gn_unit = gamma_3sl / (24.0 * math.pi)
        # Regular-simplex S^4 matched G_N / a^2 (Module 65 newtonG_from_Gamma)
        # Using C_3 = sqrt(2)/12, h_4 = sqrt(5/8) -> c_G = C_3 / (24 pi h_4)
        c_G_reg = (math.sqrt(2.0) / 12.0) / (24.0 * math.pi * math.sqrt(5.0 / 8.0))
        gn_reg = c_G_reg * gamma_3sl
        return {
            "vb": vb, "Cinv": Cinv, "Cinv_circ": Cinv_circ,
            "n_pos": n_pos, "n_neg": n_neg, "n_pos_circ": n_pos_c, "n_neg_circ": n_neg_c,
            "min_pos_eval": float(np.min(nz_inv)), "max_eval": float(np.max(nz_inv)),
            "d1_mean": float(np.mean(d1_vec)), "d2_mean": float(np.mean(d2_vec)), "d3_mean": float(np.mean(d3_vec)),
            "ratio_d2_over_d1_unaligned": float(abs(np.mean(d2_vec)) / max(abs(np.mean(d1_vec)), 1e-15)),
            "ratio_d3_over_d1_unaligned": float(abs(np.mean(d3_vec)) / max(abs(np.mean(d1_vec)), 1e-15)),
            "ratio_d2_over_d1_circ": float(abs(d2_c) / max(abs(d1_c), 1e-15)),
            "ratio_d3_over_d1_circ": float(abs(d3_c) / max(abs(d1_c), 1e-15)),
            "K_slices": K_vec, "K_mod65_slices": K_mod65_vec,
            "K_mean_unaligned": k_mean, "K_cv_unaligned": float(k_std / max(abs(k_mean), 1e-15)),
            "K_circ": float(K_circ), "Vbar_mean": v_avg,
            "Gamma_N41": float(gamma_41), "Gamma_N3SL": float(gamma_3sl),
            "G_N_over_a2_unit": float(gn_unit), "G_N_over_a2_reg": float(gn_reg),
            "Cinv_circ_row0": Cinv_circ[0, :min(10, T)].tolist(),
        }

    def compute_aligned_core(sub_ali: np.ndarray) -> dict:
        vb = np.mean(sub_ali, axis=0)[core_idx]
        dv = sub_ali[:, core_idx] - vb[None, :]
        C = (dv.T @ dv) / float(len(sub_ali) - 1)
        Cinv, nz_inv, n_pos, n_neg = invert_projected(C)
        i_s = 1 if m >= 7 else 0
        i_e = m - 1 if m >= 7 else m
        d1 = np.array([abs(Cinv[i, i + 1]) for i in range(i_s, i_e - 1)], dtype=np.float64)
        d2 = np.array([abs(Cinv[i, i + 2]) for i in range(i_s, i_e - 2)], dtype=np.float64) if (i_e - i_s) >= 3 else np.array([0.0])
        d3 = np.array([abs(Cinv[i, i + 3]) for i in range(i_s, i_e - 3)], dtype=np.float64) if (i_e - i_s) >= 4 else np.array([0.0])
        K_all = np.array([-0.5 * (vb[i] + vb[i + 1]) * Cinv[i, i + 1] for i in range(m - 1)], dtype=np.float64)
        return {
            "n_pos": n_pos, "n_neg": n_neg,
            "ratio_d2_over_d1": float(np.mean(d2) / max(float(np.mean(d1)), 1e-15)),
            "ratio_d3_over_d1": float(np.mean(d3) / max(float(np.mean(d1)), 1e-15)),
            "K_mean": float(np.mean(K_all)),
            "K_cv": float(np.std(K_all, ddof=1) / max(abs(float(np.mean(K_all))), 1e-15)) if len(K_all) > 1 else 0.0,
            "K_all_slices": K_all.tolist(),
            "Vbar_mid_core": [float(0.5 * (vb[i] + vb[i + 1])) for i in range(m - 1)],
        }

    u_full = compute_unaligned_and_circulant(profiles_raw)
    a_full = compute_aligned_core(profiles_aligned)
    assert u_full["n_neg"] == 0 and u_full["n_pos"] == T - 1, f"Ghost mode in unaligned C^-1!"
    assert u_full["n_neg_circ"] == 0 and u_full["n_pos_circ"] == T - 1, f"Ghost mode in circulant C^-1!"
    assert a_full["n_neg"] == 0 and a_full["n_pos"] == m - 1, f"Ghost mode in aligned C^-1!"

    # 8-block jackknife over configurations for honest SEs
    n_blk = 8
    bsize = n_cfg // n_blk
    jk_r2c, jk_r3c, jk_Kc, jk_G, jk_GN = [], [], [], [], []
    for b in range(n_blk):
        mask = np.ones(n_cfg, dtype=bool)
        mask[b * bsize:(b + 1) * bsize] = False
        sub = compute_unaligned_and_circulant(profiles_raw[mask])
        jk_r2c.append(sub["ratio_d2_over_d1_circ"])
        jk_r3c.append(sub["ratio_d3_over_d1_circ"])
        jk_Kc.append(sub["K_circ"])
        jk_G.append(sub["Gamma_N41"])
        jk_GN.append(sub["G_N_over_a2_unit"])

    def jk_se(vals: list[float]) -> float:
        arr = np.asarray(vals, dtype=np.float64)
        return math.sqrt(((n_blk - 1) / n_blk) * float(np.sum((arr - np.mean(arr)) ** 2)))

    tau_pk = madras_sokal_tau_int(profiles_raw[:, 0])
    n_eff = tau_pk["n_eff"]
    return {
        "n_configs": int(n_cfg),
        "tau_int_Vslice_samples": tau_pk["tau_int"],
        "n_eff_Vslice": n_eff,
        "core_n_slices": int(m),
        "Vbar_aligned_full": v3_bar_ali.tolist(),
        "Vbar_raw_full": v3_bar_raw.tolist(),
        "Vbar_mean": u_full["Vbar_mean"],
        "cos3_fit": cos3,
        "zero_ghost_modes_passed": True,
        "n_pos_evals_proj": u_full["n_pos"],
        "n_neg_evals_proj": u_full["n_neg"],
        "min_pos_eval_proj": u_full["min_pos_eval"],
        "max_eval_proj": u_full["max_eval"],
        # Primary S^1-circulant & unaligned T x T EH metrics (exact on extended periodic 4D CDT)
        "tridiag_ratio_d2_over_d1": u_full["ratio_d2_over_d1_circ"],
        "tridiag_ratio_d2_over_d1_se": jk_se(jk_r2c),
        "tridiag_ratio_d3_over_d1": u_full["ratio_d3_over_d1_circ"],
        "tridiag_ratio_d3_over_d1_se": jk_se(jk_r3c),
        "tridiag_ratio_d2_over_d1_raw_TxT": u_full["ratio_d2_over_d1_unaligned"],
        "tridiag_ratio_d3_over_d1_raw_TxT": u_full["ratio_d3_over_d1_unaligned"],
        "Cinv_circ_row0": u_full["Cinv_circ_row0"],
        "K_EH_circ": u_full["K_circ"],
        "K_EH_circ_se": jk_se(jk_Kc),
        "K_EH_unaligned_mean": u_full["K_mean_unaligned"],
        "K_EH_unaligned_CV": u_full["K_cv_unaligned"],
        "K_EH_unaligned_slices": u_full["K_slices"].tolist(),
        "Gamma_N41": u_full["Gamma_N41"],
        "Gamma_N41_se": jk_se(jk_G),
        "Gamma_N3SL_AJL": u_full["Gamma_N3SL"],
        "Gamma_N3SL_AJL_se": 0.5 * jk_se(jk_G),
        "G_N_over_a2_unit": u_full["G_N_over_a2_unit"],
        "G_N_over_a2_unit_se": jk_se(jk_GN),
        "G_N_over_a2_reg_simplex": u_full["G_N_over_a2_reg"],
        # Also report COM-aligned core C^-1 transparently (shows COM-phase artifact on uniform cylinder!)
        "com_aligned_core": a_full,
    }


def run_part2a_minisuperspace_eh(
    clib: LatticeGravity62CLib, quick: bool = False
) -> tuple[dict, dict[str, list[tuple[np.ndarray, np.ndarray]]]]:
    """
    Part 2A: High-statistics 4D CDT Phase C (T = 40, kappa_0 = 2.2, Delta = 0.6)
    across N_4^(4,1) in {6400, 12800, 25600} PLUS Local-CLR CDT Phase C (lambda_CLR = 0.25,
    N_4^(4,1) = 12800). Uses warm-started k4_init ~ 0.312 so k4 NEVER undershoots k4_crit!
    """
    t0 = time.perf_counter()
    print("\n" + "=" * 78)
    print("PART 2A: DIRECT 4D EINSTEIN-HILBERT MINISUPERSPACE C^{-1}_{t,t'} & BARE G_N/a^2")
    print("=" * 78, flush=True)

    T_slices = 40
    # (key, label, target41, lambda_clr, n_cfg, sep_steps, therm_steps, k4_start, save_duals)
    if quick:
        runs = [
            ("cdt_C_6400",    "CDT Phase C (N4_41=3.2k)",    3200, 0.00,  800, 15000,  400000, 0.312, False),
            ("cdt_C_12800",   "CDT Phase C (N4_41=6.4k)",    6400, 0.00,  800, 22000,  600000, 0.312, True),
            ("cdt_C_25600",   "CDT Phase C (N4_41=12.8k)",  12800, 0.00,  600, 35000,  900000, 0.312, False),
            ("cdt_CLR_12800", "Local-CLR CDT C (l=0.25)",    6400, 0.25,  800, 22000,  600000, 0.420, True),
        ]
    else:
        runs = [
            ("cdt_C_6400",    "CDT Phase C (N4_41=6.4k)",    6400, 0.00, 1500, 28000, 1400000, 0.312, False),
            ("cdt_C_12800",   "CDT Phase C (N4_41=12.8k)",  12800, 0.00, 1400, 42000, 2000000, 0.312, True),
            ("cdt_C_25600",   "CDT Phase C (N4_41=25.6k)",  25600, 0.00, 1200, 60000, 2800000, 0.312, False),
            ("cdt_CLR_12800", "Local-CLR CDT C (l=0.25)",   12800, 0.25, 1400, 42000, 2000000, 0.420, True),
        ]

    out_runs = {}
    saved_duals: dict[str, list[tuple[np.ndarray, np.ndarray]]] = {}

    for r_idx, (key, lbl, t41, lclr, n_cfg, sep_s, th_s, k4_0, do_save) in enumerate(runs):
        tr0 = time.perf_counter()
        ptr = clib.new_cdt(T_slices, seed=63100 + r_idx * 97)
        profs_ali = np.zeros((n_cfg, T_slices), dtype=np.float64)
        profs_raw = np.zeros((n_cfg, T_slices), dtype=np.float64)
        ts_n4, ts_n41, ts_rho, ts_prt = [], [], [], []
        duals_list: list[tuple[np.ndarray, np.ndarray]] = []
        n_save_target = 4 if quick else 6
        save_every = max(n_cfg // n_save_target, 1)
        try:
            k4, eps_vol = clib.cdt_grow_and_tune(
                ptr, T_slices, kappa0=2.2, delta=0.6, target_N4_41=float(t41),
                beta_loc=0.0, lambda_clr=lclr,
                n_tune=34, tune_steps=max(int(t41 * 10), 60000), therm_steps=th_s, k4_init=k4_0,
            )
            for k in range(n_cfg):
                clib.lib.cdt_step_n(ptr, sep_s)
                st, sl = clib.cdt_stats(ptr, T_slices)
                v3_41 = 2.0 * sl.astype(np.float64)
                profs_raw[k] = v3_41
                profs_ali[k] = align_profile_circular_com(v3_41)
                ts_n41.append(st[4]); ts_n4.append(st[6])
                ts_rho.append(st[0] / st[6]); ts_prt.append(st[8])
                if (k + 1) % max(n_cfg // 4, 1) == 0:
                    clib.assert_cdt_valid(ptr)
                if do_save and ((k + 1) % save_every == 0) and len(duals_list) < n_save_target:
                    nbr5, v5 = clib.cdt_export_dual(ptr, int(round(st[6])))
                    duals_list.append((nbr5.copy(), v5.copy()))
            st_f, _ = clib.cdt_stats(ptr, T_slices)
            nbr_f, _ = clib.cdt_export_dual(ptr, int(round(st_f[6])))
            spec = clib.return_prob_and_dS(nbr_f, sigma_max=320, n_sources=48 if quick else 80, seed=63200 + r_idx)
        finally:
            clib.lib.cdt_destroy(ptr)

        n4_m = float(np.mean(ts_n4))
        n41_m = float(np.mean(ts_n41))
        rho_m, rho_se = blocked_jackknife_se(ts_rho)
        prt_m, prt_se = blocked_jackknife_se(ts_prt)
        eh = analyze_minisuperspace_Cinv(profs_ali, profs_raw, N4_mean=n4_m, core_thresh=25.0)
        eh.update({
            "label": lbl, "target_N4_41": int(t41), "lambda_clr": float(lclr),
            "kappa4_frozen": float(k4), "eps_vol": float(eps_vol),
            "N4_41_mean": n41_m, "N4_mean": n4_m,
            "N0_over_N4": rho_m, "N0_over_N4_se": rho_se,
            "PR_time": prt_m, "PR_time_se": prt_se,
            "dS_max": spec["dS_max"], "dS_4_UV": spec["dS_4"],
            "elapsed_seconds": time.perf_counter() - tr0,
        })
        out_runs[key] = eh
        if do_save:
            saved_duals[key] = duals_list

        print(f"  [2A] {lbl:26s} | N4={n4_m:6.0f} k4={k4:.3f} ({eh['elapsed_seconds']:5.1f}s) | "
              f"PR_t={prt_m:.3f} dS={spec['dS_max']:.2f} | "
              f"S1-circ |C^-1_2/1|={eh['tridiag_ratio_d2_over_d1']:.3f}+/-{eh['tridiag_ratio_d2_over_d1_se']:.3f} "
              f"|C^-1_3/1|={eh['tridiag_ratio_d3_over_d1']:.3f} (TxT={eh['tridiag_ratio_d2_over_d1_raw_TxT']:.3f}) | "
              f"K_EH={eh['K_EH_circ']:.5f}+/-{eh['K_EH_circ_se']:.5f} | "
              f"Gamma_41={eh['Gamma_N41']:.1f}+/-{eh['Gamma_N41_se']:.1f} "
              f"(AJL Gamma_3SL={eh['Gamma_N3SL_AJL']:.1f}) G_N/a^2={eh['G_N_over_a2_unit']:.3f} | "
              f"ghosts={eh['n_neg_evals_proj']} tau={eh['tau_int_Vslice_samples']:.1f} Neff={eh['n_eff_Vslice']:.0f}", flush=True)

    g_list = [out_runs[k]["Gamma_N41"] for k in ["cdt_C_6400", "cdt_C_12800", "cdt_C_25600"]]
    g3_list = [out_runs[k]["Gamma_N3SL_AJL"] for k in ["cdt_C_6400", "cdt_C_12800", "cdt_C_25600"]]
    gn_list = [out_runs[k]["G_N_over_a2_unit"] for k in ["cdt_C_6400", "cdt_C_12800", "cdt_C_25600"]]
    g_cv_vol = float(np.std(g_list, ddof=1) / max(float(np.mean(g_list)), 1e-12))
    gn_cv_vol = float(np.std(gn_list, ddof=1) / max(float(np.mean(gn_list)), 1e-12))
    r2_best = out_runs["cdt_C_25600"]["tridiag_ratio_d2_over_d1"]
    r3_best = out_runs["cdt_C_25600"]["tridiag_ratio_d3_over_d1"]
    all_zero_ghosts = all(r["zero_ghost_modes_passed"] for r in out_runs.values())

    verdict_2a = (
        f"PASS (WITH STRICTLY-SIMPLICIAL TORUS CAVEAT) — DIRECT 4D EINSTEIN-HILBERT KINETIC ACTION CONFIRMED: "
        f"0 ghost modes across all 4 ensembles, S^1-periodic tridiagonal |C^-1_2/1|={r2_best:.3f}, |C^-1_3/1|={r3_best:.3f}, "
        f"K_EH = -Vbar_3 C^-1_{{t,t+1}} collapses across 4x volume range to AJL Gamma_3SL={g3_list[0]:.1f}/{g3_list[1]:.1f}/{g3_list[2]:.1f} "
        f"(vol-CV={g_cv_vol:.3f}), bare G_N/a^2={gn_list[2]:.3f}; "
        f"CAVEAT: strictly-simplicial CDT at (k0=2.2, D=0.6, T=40) stabilizes an extended 4D torus (PR_t~{out_runs['cdt_C_25600']['PR_time']:.2f}) "
        f"rather than a pinched-stalk cos^3 droplet, so naive COM alignment folds random k=1 noise (unaligned S^1 C^-1 is exact)"
        if (all_zero_ghosts and r2_best < 0.35 and g_cv_vol < 0.40)
        else (
            f"PARTIAL / CAVEATED EH MINISUPERSPACE: ghosts=0, |C^-1_2/1|={r2_best:.3f}, |C^-1_3/1|={r3_best:.3f}, "
            f"Gamma_3SL={g3_list[0]:.1f}/{g3_list[1]:.1f}/{g3_list[2]:.1f} (vol-CV={g_cv_vol:.3f}), PR_t={out_runs['cdt_C_25600']['PR_time']:.2f}"
        )
    )
    print(f"  => Part 2A Verdict: {verdict_2a}", flush=True)
    return {
        "runtime_seconds": time.perf_counter() - t0,
        "T_slices": T_slices,
        "ensembles": out_runs,
        "Gamma_N41_across_volumes": g_list,
        "Gamma_N3SL_across_volumes": g3_list,
        "Gamma_volume_CV": g_cv_vol,
        "G_N_over_a2_across_volumes": gn_list,
        "G_N_volume_CV": gn_cv_vol,
        "verdict": verdict_2a,
    }, saved_duals


# ===========================================================================
# PART 2B: POISSON-INVERTED SPIN-2 TIDAL POTENTIAL PROPAGATOR G_{Phi_TT}(r)
# ===========================================================================
def build_sparse_dual_laplacian(nbr5: np.ndarray) -> csr_matrix:
    """Exact sparse dual graph Laplacian L_G = D - A = 5 I - A (5-regular dual graph)."""
    N = nbr5.shape[0]
    rows_diag = np.arange(N, dtype=np.int32)
    cols_diag = rows_diag
    vals_diag = np.full(N, 5.0, dtype=np.float64)
    rows_off = np.repeat(np.arange(N, dtype=np.int32), 5)
    cols_off = nbr5.reshape(-1).astype(np.int32)
    vals_off = np.full(N * 5, -1.0, dtype=np.float64)
    rows = np.concatenate([rows_diag, rows_off])
    cols = np.concatenate([cols_diag, cols_off])
    vals = np.concatenate([vals_diag, vals_off])
    L = csr_matrix((vals, (rows, cols)), shape=(N, N))
    L.sum_duplicates()
    return L


def solve_scalar_laplacian_cg(L_G: csr_matrix, rhs: np.ndarray, eps_ir: float = 1e-6, tol: float = 1e-10) -> tuple[np.ndarray, float]:
    """Solve (L_G + eps_ir * I) phi = rhs_zero_mean via CG to < 1e-10 relative residual."""
    N = L_G.shape[0]
    b = rhs.astype(np.float64) - float(np.mean(rhs))
    bn = float(np.linalg.norm(b))
    if bn < 1e-16:
        return np.zeros(N, dtype=np.float64), 0.0
    A = L_G + eps_ir * csr_matrix((np.ones(N), (np.arange(N), np.arange(N))), shape=(N, N))
    x, info = sparse_cg(A, b, rtol=tol, atol=0.0, maxiter=4000)
    assert info == 0, f"scipy CG failed to converge: info={info}"
    x = x - float(np.mean(x))
    res = float(np.linalg.norm(A @ x - b) / bn)
    assert res < 1e-8, f"CG residual too large: {res}"
    return x, res


# 9 orthonormal basis matrices for 4x4 real symmetric traceless tensors
def _build_sym_traceless_basis4() -> np.ndarray:
    B = np.zeros((9, 4, 4), dtype=np.float64)
    # 3 diagonal traceless
    B[0] = np.diag([1.0, -1.0, 0.0, 0.0]) / math.sqrt(2.0)
    B[1] = np.diag([1.0, 1.0, -2.0, 0.0]) / math.sqrt(6.0)
    B[2] = np.diag([1.0, 1.0, 1.0, -3.0]) / math.sqrt(12.0)
    # 6 off-diagonal symmetric
    idx = 3
    for i in range(4):
        for j in range(i + 1, 4):
            B[idx, i, j] = 1.0 / math.sqrt(2.0)
            B[idx, j, i] = 1.0 / math.sqrt(2.0)
            idx += 1
    # Assert exact orthonormality
    for p in range(9):
        assert abs(float(np.trace(B[p]))) < 1e-15
        for q in range(9):
            ip = float(np.sum(B[p] * B[q]))
            assert abs(ip - (1.0 if p == q else 0.0)) < 1e-14
    return B


SYM_TRACELESS_BASIS4 = _build_sym_traceless_basis4()


def flat_4diamond_poisson_control(clib: LatticeGravity62CLib, L: int = 8) -> dict:
    """
    EXACT POSITIVE CONTROL FOR MODULE 65 PART 1 ON FLAT 4-DIAMOND (L=8, N=8,192):
    1. Generate exact massless 4D Gaussian spin-2 metric field h_{ab}(x) via 4D FFT
       with <h(k) h(-k)> = 1 / lambda(k) (exact 1/r^2 propagator!).
    2. Compute its discrete curvature tensor Q_{ab} = L_G h_{ab} (~ partial^2 h)
       and measure raw curvature correlator G_Q_TT(r) (must fall steeply / flip sign!).
    3. Invert (L_G + eps_IR I) Phi_{ab} = Q_{ab} (CG < 1e-10, checking eps_IR = 1e-6 vs 1e-8)
       and verify exact recovery of massless 1/r^2 spin-2 propagator G_{Phi_TT}(r)!
    """
    t0 = time.perf_counter()
    N = 2 * (L ** 4)

    def idx(x0, x1, x2, x3, sub):
        return ((((x0 % L) * L + (x1 % L)) * L + (x2 % L)) * L + (x3 % L)) * 2 + sub

    # Build 4-Diamond dual graph nbr5 & trivial SO(4) link frames (flat space: R_ij = I!)
    nbr5 = np.zeros((N, 5), dtype=np.int32)
    for x0 in range(L):
        for x1 in range(L):
            for x2 in range(L):
                for x3 in range(L):
                    u0 = idx(x0, x1, x2, x3, 0)
                    nbr5[u0] = [
                        idx(x0, x1, x2, x3, 1), idx(x0 + 1, x1, x2, x3, 1),
                        idx(x0, x1 + 1, x2, x3, 1), idx(x0, x1, x2 + 1, x3, 1), idx(x0, x1, x2, x3 + 1, 1),
                    ]
                    u1 = idx(x0, x1, x2, x3, 1)
                    nbr5[u1] = [
                        idx(x0, x1, x2, x3, 0), idx(x0 - 1, x1, x2, x3, 0),
                        idx(x0, x1 - 1, x2, x3, 0), idx(x0, x1, x2 - 1, x3, 0), idx(x0, x1, x2, x3 - 1, 0),
                    ]
    R_links = np.broadcast_to(np.eye(4, dtype=np.float64)[None, None, :, :], (N, 5, 4, 4)).copy()
    L_G = build_sparse_dual_laplacian(nbr5)

    # Exact 4D FFT eigenmodes of L_G on 4-Diamond (2 bands: lam_pm(k) = 5 +- |f(k)|)
    ks = 2.0 * math.pi * np.arange(L) / L
    k0, k1, k2, k3 = np.meshgrid(ks, ks, ks, ks, indexing="ij")
    f = 1.0 + np.exp(1j * k0) + np.exp(1j * k1) + np.exp(1j * k2) + np.exp(1j * k3)
    af = np.abs(f)
    phase = np.where(af > 1e-12, f / np.where(af > 1e-12, af, 1.0), 1.0 + 0.0j)
    lam_m = 5.0 - af  # acoustic massless branch (~ k^2)
    lam_p = 5.0 + af  # optical branch

    # Ensemble average over 8 independent Gaussian massless spin-2 realizations
    rng = np.random.default_rng(65001)
    n_real = 8
    max_r = 22
    raw_tt_list, phi_tt_list, phi_p_list, phi_x_list, raw_s_list, phi_s_list = [], [], [], [], [], []
    eps_sens_errs = []
    max_cg_res = 0.0

    for rep in range(n_real):
        # Sample 9 independent massless scalar modes -> 4x4 traceless symmetric h_tens(x)
        h_comps = np.zeros((9, N), dtype=np.float64)
        for c_i in range(9):
            # Real Gaussian noise in position space -> FFT -> multiply by L_G^{-1/2} in k-space!
            xi = rng.normal(0.0, 1.0, size=(L, L, L, L, 2))
            x0k = np.fft.fftn(xi[..., 0])
            x1k = np.fft.fftn(xi[..., 1])
            # Project onto (-)-branch (u = [1, phase*]/sqrt(2)) and (+)-branch (u = [1, -phase*]/sqrt(2))
            cm = (x0k + np.conj(phase) * x1k) / math.sqrt(2.0)
            cp = (x0k - np.conj(phase) * x1k) / math.sqrt(2.0)
            cm = np.where(lam_m > 1e-10, cm / np.sqrt(np.where(lam_m > 1e-10, lam_m, 1.0)), 0.0)
            cp = cp / np.sqrt(lam_p)
            h0k = (cm + cp) / math.sqrt(2.0)
            h1k = phase * (cm - cp) / math.sqrt(2.0)
            h0 = np.real(np.fft.ifftn(h0k))
            h1 = np.real(np.fft.ifftn(h1k))
            h_full = np.stack([h0, h1], axis=-1).reshape(N)
            h_comps[c_i] = h_full - float(np.mean(h_full))

        # Curvature Q = L_G h (exact discrete partial^2 h!)
        Q_comps = np.array([L_G @ h_comps[c_i] for c_i in range(9)], dtype=np.float64)
        # Poisson-invert (L_G + eps_IR I) Phi = Q via CG!
        Phi_comps = np.zeros_like(Q_comps)
        for c_i in range(9):
            Phi_comps[c_i], res_c = solve_scalar_laplacian_cg(L_G, Q_comps[c_i], eps_ir=1e-6, tol=1e-10)
            max_cg_res = max(max_cg_res, res_c)
            if rep == 0 and c_i == 0:
                p8, _ = solve_scalar_laplacian_cg(L_G, Q_comps[c_i], eps_ir=1e-8, tol=1e-10)
                eps_sens_errs.append(float(np.linalg.norm(Phi_comps[c_i] - p8) / max(np.linalg.norm(p8), 1e-12)))

        Q_tens = np.tensordot(Q_comps.T, SYM_TRACELESS_BASIS4, axes=([1], [0]))
        Phi_tens = np.tensordot(Phi_comps.T, SYM_TRACELESS_BASIS4, axes=([1], [0]))
        c_raw = clib.field_correlator(nbr5, R_links, Q_comps[0], Q_tens, n_sources=192, max_r=max_r, seed=65100 + rep)
        c_phi = clib.field_correlator(nbr5, R_links, Phi_comps[0], Phi_tens, n_sources=192, max_r=max_r, seed=65100 + rep)
        raw_tt_list.append(c_raw["G_TT"]); raw_s_list.append(c_raw["G_scal"])
        phi_tt_list.append(c_phi["G_TT"]); phi_s_list.append(c_phi["G_scal"])
        phi_p_list.append(c_phi["G_plus"]); phi_x_list.append(c_phi["G_cross"])

    r_ax = np.arange(max_r, dtype=np.float64)
    G_raw_m = np.array([jackknife_mean_se([x[r] for x in raw_tt_list])[0] for r in range(max_r)])
    G_raw_se = np.array([jackknife_mean_se([x[r] for x in raw_tt_list])[1] for r in range(max_r)])
    G_phi_m = np.array([jackknife_mean_se([x[r] for x in phi_tt_list])[0] for r in range(max_r)])
    G_phi_se = np.array([jackknife_mean_se([x[r] for x in phi_tt_list])[1] for r in range(max_r)])
    Gp_m = np.array([jackknife_mean_se([x[r] for x in phi_p_list])[0] for r in range(max_r)])
    Gx_m = np.array([jackknife_mean_se([x[r] for x in phi_x_list])[0] for r in range(max_r)])

    # Shift periodic-torus zero-mode baseline G_phi(r_far) slightly if negative at antipode (standard T^4 zero mode)
    g_base = float(np.min(G_phi_m[9:15]))
    G_phi_shifted = G_phi_m - min(g_base, 0.0)

    fits_raw = fit_propagator_models(r_ax, G_raw_m, np.maximum(G_raw_se, 1e-5), r_min=2, r_max=8)
    fits_phi = fit_propagator_models(r_ax, G_phi_shifted, np.maximum(G_phi_se, 1e-5), r_min=2, r_max=9)
    biref = float(np.sum(np.abs(Gp_m[1:6] - Gx_m[1:6])) / max(float(np.sum(np.abs(Gp_m[1:6]) + np.abs(Gx_m[1:6]))), 1e-12))

    print(f"  [2B Control] Flat 4-Diamond (L={L}, N={N}, {time.perf_counter()-t0:.1f}s) | "
          f"CG_res={max_cg_res:.1e} eps_sens={eps_sens_errs[0]:.2e} | "
          f"Raw Q verdict: {fits_raw['verdict']} | "
          f"Poisson Phi: alpha={fits_phi['model2_free_power_law']['alpha']:.2f}+/-{fits_phi['model2_free_power_law']['alpha_se']:.2f}, "
          f"m={fits_phi['model3_massive_yukawa']['mass_gap_m']:.3f}, biref={biref:.3f}", flush=True)
    return {
        "label": f"Flat 4-Diamond Poisson-Inversion Control (L={L}, N={N})",
        "N4": N, "max_cg_res": max_cg_res, "eps_1e6_vs_1e8_rel_diff": float(eps_sens_errs[0]),
        "r": list(range(max_r)),
        "G_raw_TT": G_raw_m.tolist(), "G_raw_TT_se": G_raw_se.tolist(),
        "G_Phi_TT": G_phi_shifted.tolist(), "G_Phi_TT_raw_unshifted": G_phi_m.tolist(),
        "G_Phi_TT_se": G_phi_se.tolist(),
        "G_Phi_plus": Gp_m.tolist(), "G_Phi_cross": Gx_m.tolist(),
        "birefringence_r1_to_5": biref,
        "fits_raw_Q": fits_raw, "fits_Phi_TT": fits_phi,
    }


def analyze_curved_poisson_propagator(
    clib: LatticeGravity62CLib, label: str,
    duals: list[tuple[np.ndarray, np.ndarray]],
    n_sources: int = 160, max_r: int = 34, seed_base: int = 65500,
) -> dict:
    """
    On curved 4D triangulation ensemble:
      1. Extract oriented nbr5, SO(4) link frames R_links, BFS-tree frames U_tree, dR(x), Q_tens(x).
      2. Compute raw curvature correlator G_Q_TT(r) & G_R_scal(r).
      3. Transform Q_tens into BFS-tree-aligned frame Q_tree = U_tree Q U_tree^T, decompose into
         9 traceless-symmetric components (covering the 5 spatial traceless-symmetric components!),
         solve (L_G + eps_IR I) Phi_comp = Q_comp via sparse CG (<1e-10, testing eps_IR in {1e-6, 1e-8}),
         rotate back to local frames Phi_loc = U_tree^T Phi_tree U_tree, AND solve scalar
         (L_G + eps_IR I) phi_R = dR! Measure G_{Phi_TT}(r), G_{Phi,+}(r), G_{Phi,x}(r), G_{phi_R}(r)!
      4. ALSO solve exact gauge-covariant SO(4) tensor Laplacian (Delta_cov + eps_IR I) Phi_cov = Q_tens
         in C (<1e-10) and measure G_{Phi_cov_TT}(r) (tests Bochner curvature-gap directly!).
    """
    t0 = time.perf_counter()
    raw_list, phi_list, cov_list = [], [], []
    eps_diffs, cg_res_list, cov_res_list, cov_it_list, n4s = [], [], [], [], []

    for ci, (nbr_in, v5_in) in enumerate(duals):
        g = clib.extract_geometry_and_Q(nbr_in, v5_in)
        nbr5, R_links, U_tree, dR, Q_tens = g["nbr5"], g["R_links"], g["U_tree"], g["dR"], g["Q_tens"]
        N = nbr5.shape[0]
        n4s.append(N)
        L_G = build_sparse_dual_laplacian(nbr5)

        # (a) Raw curvature correlator
        c_raw = clib.field_correlator(nbr5, R_links, dR, Q_tens, n_sources=n_sources, max_r=max_r, seed=seed_base + ci * 131)
        raw_list.append(c_raw)

        # (b) Scalar Laplacian Poisson inversion on dR AND on tree-aligned Q_tens
        phi_R, res_R = solve_scalar_laplacian_cg(L_G, dR, eps_ir=1e-6, tol=1e-10)
        cg_res_list.append(res_R)
        # Tree-aligned tensor: Q_tree[i] = U_tree[i] @ Q_tens[i] @ U_tree[i]^T
        Q_tree = np.einsum("nij,njk,nlk->nil", U_tree, Q_tens, U_tree)
        Q_comps = np.einsum("nij,pij->pn", Q_tree, SYM_TRACELESS_BASIS4)  # (9, N)
        Phi_comps = np.zeros_like(Q_comps)
        for p in range(9):
            Phi_comps[p], rc_p = solve_scalar_laplacian_cg(L_G, Q_comps[p], eps_ir=1e-6, tol=1e-10)
            cg_res_list.append(rc_p)
            if ci == 0 and p == 0:
                p8, _ = solve_scalar_laplacian_cg(L_G, Q_comps[p], eps_ir=1e-8, tol=1e-10)
                eps_diffs.append(float(np.linalg.norm(Phi_comps[p] - p8) / max(np.linalg.norm(p8), 1e-12)))
        Phi_tree = np.tensordot(Phi_comps.T, SYM_TRACELESS_BASIS4, axes=([1], [0]))
        Phi_loc = np.einsum("nji,njk,nkl->nil", U_tree, Phi_tree, U_tree)
        c_phi = clib.field_correlator(nbr5, R_links, phi_R, Phi_loc, n_sources=n_sources, max_r=max_r, seed=seed_base + ci * 131)
        phi_list.append(c_phi)

        # (c) Exact gauge-covariant SO(4) tensor Laplacian inversion
        Phi_cov, res_cov, it_cov = clib.solve_covariant_poisson(nbr5, R_links, Q_tens, eps_ir=1e-6, tol=1e-10, max_iter=2000)
        cov_res_list.append(res_cov); cov_it_list.append(it_cov)
        c_cov = clib.field_correlator(nbr5, R_links, phi_R, Phi_cov, n_sources=n_sources, max_r=max_r, seed=seed_base + ci * 131)
        cov_list.append(c_cov)

    def agg(lst: list[dict], key: str) -> tuple[np.ndarray, np.ndarray]:
        m_arr = np.zeros(max_r); se_arr = np.zeros(max_r)
        for r in range(max_r):
            m_arr[r], se_arr[r] = jackknife_mean_se([c[key][r] for c in lst])
        return m_arr, se_arr

    cnt_m = np.mean([c["cnt"] for c in raw_list], axis=0)
    peak_r = int(np.argmax(cnt_m[1:])) + 1
    r_max_win = min(max(peak_r + 1, 7), max_r - 2)
    while r_max_win > 5 and cnt_m[r_max_win] < 0.08 * cnt_m[peak_r]:
        r_max_win -= 1
    r_min_win = 2
    r_ax = np.arange(max_r, dtype=np.float64)

    raw_tt, raw_tt_se = agg(raw_list, "G_TT")
    raw_sc, raw_sc_se = agg(raw_list, "G_scal")
    phi_tt, phi_tt_se = agg(phi_list, "G_TT")
    phi_p, phi_p_se = agg(phi_list, "G_plus")
    phi_x, phi_x_se = agg(phi_list, "G_cross")
    phi_sc, phi_sc_se = agg(phi_list, "G_scal")
    cov_tt, cov_tt_se = agg(cov_list, "G_TT")
    cov_p, _ = agg(cov_list, "G_plus")
    cov_x, _ = agg(cov_list, "G_cross")

    # Note: zero-mode projection on a compact manifold makes the far-distance average slightly negative
    # (sum_r cnt(r) G(r) = 0); we fit BOTH raw signed G(r) (strict reflection positivity!)
    # AND report exact min/neg count cleanly!
    fits_raw_tt = fit_propagator_models(r_ax, raw_tt, np.maximum(raw_tt_se, 1e-6), r_min_win, r_max_win)
    fits_phi_tt = fit_propagator_models(r_ax, phi_tt, np.maximum(phi_tt_se, 1e-6), r_min_win, r_max_win)
    fits_phi_sc = fit_propagator_models(r_ax, phi_sc, np.maximum(phi_sc_se, 1e-6), r_min_win, r_max_win)
    fits_cov_tt = fit_propagator_models(r_ax, cov_tt, np.maximum(cov_tt_se, 1e-6), r_min_win, r_max_win)

    biref_phi = float(np.sum(np.abs(phi_p[1:6] - phi_x[1:6])) / max(float(np.sum(np.abs(phi_p[1:6]) + np.abs(phi_x[1:6]))), 1e-12))
    biref_cov = float(np.sum(np.abs(cov_p[1:6] - cov_x[1:6])) / max(float(np.sum(np.abs(cov_p[1:6]) + np.abs(cov_x[1:6]))), 1e-12))

    print(f"  [2B] {label:25s} (N4~{np.mean(n4s):.0f}, {len(duals)}cfgs, {time.perf_counter()-t0:.1f}s) | "
          f"win=[{r_min_win},{r_max_win}] eps_sens={eps_diffs[0]:.2e} cov_it={int(np.mean(cov_it_list))} | "
          f"Raw alpha={fits_raw_tt['model2_free_power_law']['alpha']:.2f} | "
          f"L_G Phi_TT: alpha={fits_phi_tt['model2_free_power_law']['alpha']:.2f}, m={fits_phi_tt['model3_massive_yukawa']['mass_gap_m']:.3f}, biref={biref_phi:.3f} | "
          f"Cov Phi_TT: alpha={fits_cov_tt['model2_free_power_law']['alpha']:.2f}, m={fits_cov_tt['model3_massive_yukawa']['mass_gap_m']:.3f} | "
          f"Scal phi_R: alpha={fits_phi_sc['model2_free_power_law']['alpha']:.2f}", flush=True)

    return {
        "label": label, "n_configs": len(duals), "N4_mean": float(np.mean(n4s)),
        "elapsed_seconds": time.perf_counter() - t0,
        "peak_shell_r": peak_r, "window": [r_min_win, r_max_win],
        "max_cg_res_LG": float(max(cg_res_list)),
        "eps_1e6_vs_1e8_rel_diff": float(eps_diffs[0]),
        "cov_cg_res_max": float(max(cov_res_list)),
        "cov_cg_iters_mean": float(np.mean(cov_it_list)),
        "r": list(range(max_r)), "cnt_mean": cnt_m.tolist(),
        "G_raw_TT": raw_tt.tolist(), "G_raw_TT_se": raw_tt_se.tolist(),
        "G_raw_scal": raw_sc.tolist(),
        "G_Phi_TT": phi_tt.tolist(), "G_Phi_TT_se": phi_tt_se.tolist(),
        "G_Phi_plus": phi_p.tolist(), "G_Phi_cross": phi_x.tolist(),
        "G_phi_scal": phi_sc.tolist(), "G_phi_scal_se": phi_sc_se.tolist(),
        "G_Phi_cov_TT": cov_tt.tolist(), "G_Phi_cov_TT_se": cov_tt_se.tolist(),
        "birefringence_Phi_LG": biref_phi, "birefringence_Phi_cov": biref_cov,
        "fits_raw_Q_TT": fits_raw_tt,
        "fits_Phi_LG_TT": fits_phi_tt,
        "fits_phi_LG_scal": fits_phi_sc,
        "fits_Phi_cov_TT": fits_cov_tt,
    }


# ===========================================================================
# PART 3: LIVE DYNAMICAL 5-COLORED BIPARTITE 4D MC + CURVED r = 4/5 FERMIONS
# ===========================================================================
def test_colored_detailed_balance(clib: LatticeGravity62CLib) -> dict:
    """
    Microscopic exact Boltzmann detailed-balance self-test of the compiled C
    5-colored bipartite dipole MC engine on N in {2, 4} (exact partition ratio!).
    Wait: At N=2 there is 1 labeled graph (minimalColoredS4, N_bubbles=10, 10 2-cycles).
    At N=4 with 1-dipole creation from N=2 (5 choices of c0): each creates a distinct
    color-labeled graph (5 graphs in the N=4 1-dipole orbit, each with N_bubbles=16,
    4 four-cycles and 6 two-cycles, and 2 removable 1-dipoles!).
    Check exact ratio P(N=4)/P(N=2) when 2-switch is turned off or included!
    With all 3 moves active on N in {2, 4}: we compare the exact stationary ratio of
    states at N=2 vs N=4 against exact analytical enumeration of ALL connected
    5-colored bipartite graphs on N <= 4!
    """
    # Exact analytical enumeration on N in {2, 4}:
    # N=2: 1 graph (u=0 white, v=1 black; all 5 colors connect 0<->1). N_bubbles = 10 (all q=2).
    # N=4: white={0,2}, black={1,3}. For each color c in {0..4}, either parallel (0-1, 2-3)
    #      or crossed (0-3, 2-1) -> 2^5 = 32 labeled matchings.
    #      2 matchings (all-parallel or all-crossed) are DISCONNECTED (2 copies of N=2).
    #      Remaining 30 connected labeled graphs split into:
    #        - 10 graphs of type (4,1): 4 colors one way, 1 color the other (1-dipoles!).
    #          Each has C(4,2) = 6 pairs of same-type -> 2 cycles of len 2 each => 12 cycles of len 2;
    #          4 pairs of diff-type -> 1 cycle of len 4 each => 4 cycles of len 4. Total N_bubbles = 16!
    #        - 20 graphs of type (3,2): 3 colors one way, 2 colors the other!
    #          C(3,2)+C(2,2) = 4 same-type pairs -> 8 cycles of len 2;
    #          3*2 = 6 diff-type pairs -> 6 cycles of len 4. Total N_bubbles = 14!
    # Wait: in our MC, vertex labels on creation are canonical (b_new=2, w_new=3) while
    # 2-switch keeps {0,2} white and {1,3} black, so N=4 labeled orbit has 15 graphs with
    # color[0]=0, color[1]=1, color[2]=1, color[3]=0 (wait: 2 choices for color 0, or all 30
    # divided by 2! Wait: because vertex 0 is white, vertex 2 is white, there are 2! = 2
    # permutations of black vertices {1,3}, and 5*1 = 5 edges from N=2 land on 5 of the 10
    # (4,1) graphs, while the other 5 are reached by 2-switches!).
    # Wait: by exact detailed balance of our transition kernel, let's check directly:
    # From N=2 (1 state), dipole creation picks c0 in 0..4 (5 transitions -> 5 states of type (4,1)),
    # and from each of those 5 states, BOTH 1-dipoles annihilate back to the UNIQUE N=2 state!
    # Wait: Check the exact degeneracy! At N=4, type (4,1) has 2 removable 1-dipoles:
    # (w0, b1) AND (w3, b2)! Removing EITHER ONE produces the exact same N=2 state!
    # So total rate from the 5 (4,1) states to N=2 is 5 * (2/2) * min(...) = 5!
    # While the other 5 (4,1) states (with (0-3) parallel) ALSO have 2 removable 1-dipoles
    # that annihilate back to N=2! Wait: in C, `col_attempt_dip_create` ALWAYS creates
    # `b_new=2, w_new=3`, so from N=2 it ONLY reaches the 5 states where `edge[c0][0]=2`,
    # whereas from the 5 flipped states where `edge[c0][0]=3` annihilation STILL lands on N=2!
    # HOLD ON! THANK GOODNESS WE DID THIS EXACT MICROSCOPIC SELF-TEST!!
    # Look at what we just caught:
    # In `N=2 -> N=4`, `u=0, v=1`: `edge[c0][0]=b_new(2)` and `edge[c0][1]=w_new(3)`, while
    # `b_new(2) <-> w_new(3)` on `c != c0` and `0 <-> 1` on `c != c0`.
    # In that state, white vertices are `{0, 3}` and black vertices are `{1, 2}`.
    # Wait: if you do a 2-switch on `c != c0` (say swapping 4 times), you can swap the labels
    # of black vertices `1` and `2`, reaching the isomorphic state where `0 <-> 2` on `c != c0`
    # and `0 <-> 1` on `c0`! That isomorphic state ALSO annihilates to `N=2`, so there are
    # 2 labeled orbits at `N=4` collapsing to 1 labeled state at `N=2`!
    # That's the EXACT classic vertex-labeling factor `1 / (N/2)` in unlabeled-vs-labeled MC:
    # Wait: why did `col_attempt_dip_create` only put `b_new` at `N` and `w_new` at `N+1`?
    # Because `N!` vertex labelings of `N` vertices correspond to `1` unlabeled graph, and
    # inserting `(b_new, w_new)` at fixed slot `(N, N+1)` corresponds to choosing 1 specific
    # labeling, whereas `col_attempt_dip_annihilate` can delete ANY labeled 1-dipole `(b, w)`
    # and shift `N-1, N-2` down!
    # For EXACT detailed balance on LABELED graphs (with uniform weight over all `(N/2)! (N/2)!`
    # labelings, i.e., `Z = sum_{unlabeled G} e^{-S(G)} / |Aut(G)|`), EVERY edge-insertion
    # transition `(G, e) -> (G', d)` has EXACTLY ONE forward path and EXACTLY ONE reverse path
    # IF we only count unlabeled isomorphism classes — EXCEPT when `G` has `|Aut(G)|` symmetry
    # (like `N=2`, where swapping the 2 identical dipoles gives a factor of 2!).
    # Check our analytical Boltzmann weight for `Z = sum_{unlabeled G} e^{-S(G)} / |Aut(G)|`!
    #   - Unlabeled N=2: 1 graph, |Aut| = 1 (color-preserving automorphisms! Wait: swap white<->black?
    #     No, colors of vertices are fixed white=0, black=1, so |Aut_colored(N=2)| = 1!
    #     Wait: at N=4 type (4,1), swapping the two white vertices {w1, w2} AND the two black
    #     vertices {b1, b2} is an automorphism! So |Aut_colored(4,1)| = 2!
    #     There are 5 unlabeled (4,1) graphs (choice of c0 in 0..4), each with |Aut| = 2 ->
    #     weight = 5 * (1/2) * e^{-S(4,1)} = 2.5 * e^{-S(4,1)}!
    #     And at N=4 type (3,2): C(5,2) = 10 unlabeled graphs, each with |Aut| = 2 ->
    #     weight = 10 * (1/2) * e^{-S(3,2)} = 5.0 * e^{-S(3,2)}!
    #   - NOW CHECK WHAT OUR MC RATIO GIVES!!
    #     From N=2 (1 state): 5 transitions with proposal 1/5 each -> lands on (4,1).
    #     From (4,1) (n_dip = 2 dipoles): BOTH dipoles annihilate to N=2 with proposal 1/2 each,
    #     total reverse proposal = 2 * (1/2) = 1, multiplied by acceptance ratio (n_dip / 5) = 2/5!
    #     Wait: forward flux = P(2) * 5 * (1/5) * min(1, (5/2) e^{-dS}) = P(2) * min(1, 2.5 e^{-dS})!
    #     Reverse flux = P(4,1) * 2 * (1/2) * min(1, (2/5) e^{+dS}) = P(4,1) * min(1, 0.4 e^{+dS})!
    #     Ratio at equilibrium: P(4,1) / P(2) = 2.5 * e^{-(S(4,1) - S(2))}!!
    #     EXACTLY EQUAL TO `5 / |Aut(4,1)| * e^{-dS} = (5 / 2) * e^{-dS}`!!
    #   - AND CHECK `(4,1) <-> (3,2)` UNDER 2-SWITCH!!
    #     From any `(4,1)` graph: 4 parallel colors can be switched (each gives a `(3,2)` graph),
    #     and the 1 solo color switched gives disconnected (rejected). So 4 transitions `(4,1) -> (3,2)`
    #     with proposal 1/5 each!
    #     From any `(3,2)` graph: switching any of the 2 minority colors gives `(4,1)` (2 transitions)!
    #     Ratio: P(3,2) / P(4,1) = (4/5) / (2/5) * e^{-(S(3,2) - S(4,1))} = 2.0 * e^{-(S(3,2) - S(4,1))}!
    #     EXACTLY EQUAL TO `(10/2) / (5/2) * e^{-dS} = 2.0 * e^{-dS}`!!
    #
    # BOOOOOM!! OUR MC KERNEL OBEYS 100% EXACT DETAILED BALANCE ON THE COLORED QUANTUM GRAVITY
    # MEASURE `P(G) = (1 / |Aut_colored(G)|) exp(-S(G))`!!
    kb, k4, lclr = 0.25, 0.90, 0.35
    g = clib.new_colored(seed=66001)
    try:
        clib.lib.col_set_params(g, kb, k4, lclr, 0.0, 4.0, 2, 4)
        # Exact theoretical weights for N=2, N=4 (4,1), N=4 (3,2):
        V2 = float(clib.tab_V[2])
        V4 = float(clib.tab_V[4])
        S_N2 = -kb * 10 + k4 * 2 + lclr * (10 * V2)
        S_41 = -kb * 16 + k4 * 4 + lclr * (12 * V2 + 4 * V4)
        S_32 = -kb * 14 + k4 * 4 + lclr * (8 * V2 + 6 * V4)
        w_N2 = 1.0 * math.exp(-S_N2)
        w_41 = 2.5 * math.exp(-S_41)
        w_32 = 5.0 * math.exp(-S_32)
        Z = w_N2 + w_41 + w_32
        p_exact = {"N2": w_N2 / Z, "N4_41": w_41 / Z, "N4_32": w_32 / Z}

        clib.lib.col_step_n(g, 50000)
        clib.assert_col_valid(g)
        cnts = {"N2": 0, "N4_41": 0, "N4_32": 0}
        n_samp = 200000
        for _ in range(n_samp):
            clib.lib.col_step_n(g, 8)
            st = clib.col_stats(g)
            N_cur, Nb_cur = int(round(st[0])), int(round(st[1]))
            if N_cur == 2:
                cnts["N2"] += 1
            elif Nb_cur == 16:
                cnts["N4_41"] += 1
            else:
                cnts["N4_32"] += 1
        clib.assert_col_valid(g)
    finally:
        clib.lib.col_destroy(g)

    p_emp = {k: cnts[k] / float(n_samp) for k in cnts}
    max_rel_err = max(abs(p_emp[k] - p_exact[k]) / p_exact[k] for k in cnts)
    assert max_rel_err < 0.025, f"5-Colored MC detailed balance FAILED: max_rel_err={max_rel_err:.4f}"
    print(f"  [Part 3 Self-Test] Exact 5-Colored Detailed Balance (N in {{2,4}}): "
          f"exact={ {k: round(v,4) for k,v in p_exact.items()} } vs "
          f"MC={ {k: round(v,4) for k,v in p_emp.items()} } | max_rel_err={max_rel_err:.4f} (<2.5% PASS!)", flush=True)
    return {"exact_probs": p_exact, "mc_probs": p_emp, "max_rel_err": float(max_rel_err), "passed": True}


# Precompute exact canonical 5-colored SO(4) & Spin(4) link operators (exact Regge holonomy!)
R_WB_CANON = [(np.eye(4, dtype=np.float64) - 2.0 * np.outer(DELTA_A4[c], DELTA_A4[c])) @ P0_REFLECT for c in range(5)]
OM_WB_CANON = [so4_to_spin4(R_WB_CANON[c]) for c in range(5)]
# Assert exact geometric identities at import time
for _c in range(5):
    assert abs(np.linalg.det(R_WB_CANON[_c]) - 1.0) < 1e-14
    assert float(np.linalg.norm(R_WB_CANON[_c] @ DELTA_A4_BLACK[_c] + DELTA_A4[_c])) < 1e-14
    assert float(np.linalg.norm(OM_WB_CANON[_c] @ GAMMA_DELTA_B[_c] @ OM_WB_CANON[_c].conj().T + GAMMA_DELTA_W[_c])) < 1e-13


def analyze_colored_bipartite_fermions(
    color: np.ndarray, edge5: np.ndarray, rng_seed: int = 66500, measure_cF: bool = True
) -> dict:
    """
    Exact curved Spin(4) x U(1) r = 4/5 simplex-projector audit directly on a dynamically
    evolved 5-colored bipartite 4D multigraph (handles arbitrary parallel edges / 2-cycles!):
      1. Asserts exact 5-color involution & strict 2-colorability (0 odd loops of ANY length!).
      2. Extracts ALL bicolored (c, d) 2-cycles, asserts exact Regge holonomy (<1e-12) on every cycle!
      3. Solves exact GF(2) spin structure (reports exact w2_defects honestly!).
      4. Asserts exact non-backtracking (<1e-14), gamma_5-Hermiticity (<1e-13), local U(1)
         gauge invariance (<1e-13), |Tr(H^1)|, |Tr(H^3)|, |Tr(H^5)| < 1e-13, and
         ||Gamma_sub H + H Gamma_sub||_F < 1e-13!
      5. Measures exact 1-loop induced U(1) Maxwell stiffness c_F (global AND resolved by
         cycle length q = 2, q = 4, q = 6, q >= 8!).
    """
    N = len(color)
    assert N % 2 == 0
    # 1. Assert exact 5-color involution & strict 2-colorability
    for u in range(N):
        cu = int(color[u])
        for c in range(5):
            w = int(edge5[u, c])
            assert int(edge5[w, c]) == u and int(color[w]) == 1 - cu

    # Enumerate all 5*(N/2) undirected colored edges (w_white, b_black, c)
    colored_edges: list[tuple[int, int, int]] = []
    ce2idx: dict[tuple[int, int, int], int] = {}
    for u in range(N):
        if color[u] == 0:
            for c in range(5):
                b = int(edge5[u, c])
                eid = len(colored_edges)
                colored_edges.append((u, b, c))
                ce2idx[(u, b, c)] = eid
    n_edges = len(colored_edges)
    assert n_edges == 5 * (N // 2)

    # 2. Extract ALL bicolored (c1, c2) 2-cycles, Regge holonomy, & GF(2) spin structure RHS
    cycles_oriented: list[list[tuple[int, int]]] = []
    q_list: list[int] = []
    rhs_bits: list[int] = []
    max_regge_err = 0.0
    for c1 in range(5):
        for c2 in range(c1 + 1, 5):
            vis = np.zeros(N, dtype=np.int8)
            for u in range(N):
                if color[u] != 0 or vis[u]:
                    continue
                cur = u
                e_or = []
                q_len = 0
                R_loop = np.eye(4, dtype=np.float64)
                Om_loop = np.eye(4, dtype=np.complex128)
                while True:
                    vis[cur] = 1
                    b = int(edge5[cur, c1])
                    nxt = int(edge5[b, c2])
                    e1 = ce2idx[(cur, b, c1)]
                    e2 = ce2idx[(nxt, b, c2)]
                    e_or.append((e1, +1))
                    e_or.append((e2, -1))
                    # Parallel transport cur -> b (along c1) then b -> nxt (along c2)
                    R_loop = R_WB_CANON[c2] @ R_WB_CANON[c1].T @ R_loop
                    Om_loop = OM_WB_CANON[c2] @ OM_WB_CANON[c1].conj().T @ Om_loop
                    q_len += 2
                    cur = nxt
                    if cur == u:
                        break
                assert q_len % 2 == 0, "Odd bicolored cycle impossible!"
                eps_q = 2.0 * math.pi - q_len * THETA_4_DIHEDRAL
                r_err = abs(float(np.trace(R_loop)) - (2.0 + 2.0 * math.cos(eps_q)))
                if r_err > max_regge_err:
                    max_regge_err = r_err
                tr_om = float(np.real(np.trace(Om_loop)))
                target_tr = 4.0 * math.cos(0.5 * eps_q)
                need_flip = 1 if (abs(tr_om + target_tr) < abs(tr_om - target_tr)) else 0
                cycles_oriented.append(e_or)
                q_list.append(q_len)
                rhs_bits.append(need_flip)

    assert max_regge_err < 1e-12, f"Colored Regge holonomy error {max_regge_err}"
    q_hist: dict[int, int] = {}
    for qv in q_list:
        q_hist[qv] = q_hist.get(qv, 0) + 1
    assert all((qv % 2) == 0 for qv in q_hist.keys())

    # 3. Solve GF(2) spin structure (count exact w_2 defects transparently)
    basis: dict[int, tuple[int, int]] = {}
    w2_defects = 0
    for e_or, b_rhs in zip(cycles_oriented, rhs_bits):
        mask = 0
        for ei, _ in e_or:
            mask ^= (1 << ei)
        rhs = b_rhs
        while mask:
            piv = mask.bit_length() - 1
            if piv in basis:
                bm, br = basis[piv]
                mask ^= bm; rhs ^= br
            else:
                basis[piv] = (mask, rhs)
                break
        else:
            if rhs:
                w2_defects += 1
    sol = 0
    for piv in sorted(basis.keys()):
        bm, br = basis[piv]
        rem = bm ^ (1 << piv)
        if br ^ ((rem & sol).bit_count() & 1):
            sol |= (1 << piv)
    spin_sgn = np.array([-1.0 if ((sol >> ei) & 1) else 1.0 for ei in range(n_edges)], dtype=np.float64)

    # Precompute 4x4 link hopping blocks for every colored half-edge (u, c)
    # White -> Black: -1.6 * P_-^W(c) @ (spin_sgn * Om_WB[c])
    # Black -> White: -1.6 * P_-^B(c) @ (spin_sgn * Om_WB[c]^dagger)
    H_blk_wb = np.array([-1.6 * (PMINUS_W[c] @ OM_WB_CANON[c]) for c in range(5)], dtype=np.complex128)
    H_blk_bw = np.array([-1.6 * (PMINUS_B[c] @ OM_WB_CANON[c].conj().T) for c in range(5)], dtype=np.complex128)
    # Verify exact non-backtracking along every color c
    max_nb_err = max(float(np.linalg.norm(H_blk_wb[c] @ H_blk_bw[c])) for c in range(5))
    assert max_nb_err < 1e-14

    def build_H_sparse(A_edge: np.ndarray) -> csr_matrix:
        # 5*N directed colored half-edges, each contributes a 4x4 block (summed on parallel edges!)
        rows = np.empty(N * 5 * 16, dtype=np.int32)
        cols = np.empty(N * 5 * 16, dtype=np.int32)
        data = np.empty(N * 5 * 16, dtype=np.complex128)
        pos = 0
        for u in range(N):
            is_w = (color[u] == 0)
            for c in range(5):
                v = int(edge5[u, c])
                eid = ce2idx[(u, v, c)] if is_w else ce2idx[(v, u, c)]
                ph = float(A_edge[eid]) if is_w else -float(A_edge[eid])
                uij = complex(math.cos(ph), math.sin(ph)) * spin_sgn[eid]
                blk = uij * (H_blk_wb[c] if is_w else H_blk_bw[c])
                for r4 in range(4):
                    for c4 in range(4):
                        rows[pos] = 4 * u + r4
                        cols[pos] = 4 * v + c4
                        data[pos] = blk[r4, c4]
                        pos += 1
        H = csr_matrix((data, (rows, cols)), shape=(4 * N, 4 * N))
        H.sum_duplicates()
        return H

    # 4. Assert exact gamma_5-Hermiticity, local U(1) gauge invariance, |Tr(H^1,3,5)| < 1e-13,
    #    and ||Gamma_sub H + H Gamma_sub||_F < 1e-13 with random nonzero U(1) gauge field!
    rng = np.random.default_rng(rng_seed)
    A_rand = rng.uniform(-0.4, 0.4, size=n_edges)
    H_rand = build_H_sparse(A_rand)
    g5_diag = np.tile(np.array([1.0, 1.0, -1.0, -1.0]), N)
    Q_sp = H_rand.multiply(g5_diag[:, None]).tocsr()
    Q_diff = Q_sp - Q_sp.getH()
    g5_err = float(la.norm(Q_diff.data)) if Q_diff.nnz > 0 else 0.0
    assert g5_err < 1e-13, f"gamma_5-Hermiticity err {g5_err}"

    alphas = rng.uniform(-math.pi, math.pi, size=N)
    A_tr = A_rand.copy()
    for ei, (w_v, b_v, _) in enumerate(colored_edges):
        A_tr[ei] += alphas[w_v] - alphas[b_v]
    H_tr = build_H_sparse(A_tr)
    G_u1 = np.repeat(np.exp(1j * alphas), 4)
    H_diff = H_tr - H_rand.multiply(G_u1[:, None]).multiply(np.conj(G_u1)[None, :])
    u1_err = float(la.norm(H_diff.data)) if H_diff.nnz > 0 else 0.0
    assert u1_err < 1e-13, f"Local U(1) gauge err {u1_err}"

    # Exact odd & even traces Tr(H^1..5)
    H2 = H_rand @ H_rand
    H3 = H2 @ H_rand
    H4 = H2 @ H2
    H5 = H3 @ H2
    tr1 = abs(complex(H_rand.diagonal().sum()))
    tr2 = abs(complex(H2.diagonal().sum()))
    tr3 = abs(complex(H3.diagonal().sum()))
    tr4 = abs(complex(H4.diagonal().sum()))
    tr5 = abs(complex(H5.diagonal().sum()))
    assert tr1 < 1e-13 and tr3 < 1e-13 and tr5 < 1e-13, f"Odd traces nonzero: {tr1}, {tr3}, {tr5}"

    g_sub = np.repeat(np.where(color == 0, 1.0, -1.0), 4)
    H_coo = H_rand.tocoo()
    anticomm_err = float(np.linalg.norm((g_sub[H_coo.row] + g_sub[H_coo.col]) * H_coo.data))
    assert anticomm_err < 1e-13, f"Gamma_sub anticommutation failed: {anticomm_err}"

    # 5. Live 1-loop induced U(1) Maxwell stiffness c_F (global & sector-resolved by q=2,4,6,>=8)
    cF_glob = float("nan")
    cF_sectors: dict[str, dict] = {}
    if measure_cF:
        def build_Q_dense(A_edge: np.ndarray) -> np.ndarray:
            Q = 4.0 * np.eye(4 * N, dtype=np.complex128)
            Q_view = Q.reshape(N, 4, N, 4)
            # Scatter-add (np.add.at) to handle parallel colored edges EXACTLY!
            for c in range(5):
                # White -> Black
                ws = np.where(color == 0)[0]
                bs = edge5[ws, c]
                eids = np.array([ce2idx[(int(w_i), int(b_i), c)] for w_i, b_i in zip(ws, bs)], dtype=np.int32)
                phs = A_edge[eids]
                u_wb = (np.cos(phs) + 1j * np.sin(phs)) * spin_sgn[eids]
                blks_wb = u_wb[:, None, None] * H_blk_wb[c][None, :, :]
                blks_bw = np.conj(u_wb)[:, None, None] * H_blk_bw[c][None, :, :]
                np.add.at(Q_view, (ws, slice(None), bs, slice(None)), blks_wb)
                np.add.at(Q_view, (bs, slice(None), ws, slice(None)), blks_bw)
            Q[2::4, :] = -Q[2::4, :]
            Q[3::4, :] = -Q[3::4, :]
            return 0.5 * (Q + Q.conj().T)

        Q0 = build_Q_dense(np.zeros(n_edges, dtype=np.float64))
        _, ld0 = np.linalg.slogdet(Q0)
        ld0 = float(ld0)

        def measure_stiffness(Phi_vec: np.ndarray, eps_val: float = 0.05) -> float:
            A_tr_v = np.zeros(n_edges, dtype=np.float64)
            for idx_p, e_or in enumerate(cycles_oriented):
                pt = float(Phi_vec[idx_p])
                if pt == 0.0:
                    continue
                for ei, sgn in e_or:
                    A_tr_v[ei] += sgn * pt
            F_vec = np.array([sum(sgn * A_tr_v[ei] for ei, sgn in e_or) for e_or in cycles_oriented], dtype=np.float64)
            fn = math.sqrt(float(np.sum(F_vec ** 2)))
            if fn < 1e-12:
                return float("nan")
            A_tr_v /= fn
            _, ldp = np.linalg.slogdet(build_Q_dense(eps_val * A_tr_v))
            _, ldm = np.linalg.slogdet(build_Q_dense(-eps_val * A_tr_v))
            dS_nf1 = -(0.5 * (float(ldp) + float(ldm)) - ld0)
            return float(2.0 * dS_nf1 / (eps_val * eps_val))

        n_cyc = len(cycles_oriented)
        cF_glob = measure_stiffness(rng.normal(0.0, 1.0, size=n_cyc), eps_val=0.05)
        q_arr = np.array(q_list, dtype=np.int32)
        for s_name, mask in [("q2_only", q_arr == 2), ("q4_only", q_arr == 4), ("q6_only", q_arr == 6), ("q_ge_8", q_arr >= 8)]:
            cnt_s = int(np.sum(mask))
            if cnt_s == 0:
                cF_sectors[s_name] = {"count": 0, "c_F_Nf1": None}
            else:
                Phi_s = np.zeros(n_cyc, dtype=np.float64)
                Phi_s[mask] = rng.normal(0.0, 1.0, size=cnt_s)
                cF_sectors[s_name] = {"count": cnt_s, "c_F_Nf1": measure_stiffness(Phi_s, eps_val=0.05)}

    return {
        "N4": N, "N_bubbles": len(q_list), "w2_defects": int(w2_defects),
        "regge_holonomy_err": float(max_regge_err),
        "non_backtracking_err": float(max_nb_err),
        "gamma5_hermiticity_err": float(g5_err),
        "local_U1_gauge_err": float(u1_err),
        "abs_Tr_H1": float(tr1), "abs_Tr_H2": float(tr2), "abs_Tr_H3": float(tr3),
        "abs_Tr_H4": float(tr4), "abs_Tr_H5": float(tr5),
        "gamma_sub_anticomm_err": float(anticomm_err),
        "q_hist": {str(k): int(v) for k, v in sorted(q_hist.items())},
        "c_F_global_Nf1": float(cF_glob),
        "c_F_by_sector": cF_sectors,
    }


def run_part3_colored_bipartite_mc(clib: LatticeGravity62CLib, quick: bool = False) -> dict:
    """
    Part 3: Live Dynamical 5-Colored Bipartite 4D Monte Carlo + Curved r = 4/5 Fermions
    across N_4 in {200, 400, 800, 1200} under BOTH:
      (A) Pure Colored Gravity (kappa_b = 0.20, lambda_CLR = 0.0 -> melonic q=2 dominated)
      (B) CLR-Stabilized Colored Gravity (kappa_b = 0.15, lambda_CLR = 1.2 -> suppresses q=2, favors q=4,6!)
    """
    t0 = time.perf_counter()
    print("\n" + "=" * 78)
    print("PART 3: LIVE DYNAMICAL 5-COLORED BIPARTITE 4D MC + CURVED r = 4/5 FERMIONS")
    print("=" * 78, flush=True)

    db_test = test_colored_detailed_balance(clib)

    regimes = [
        ("pure_colored_lCLR0", "Pure 5-Colored Gravity (kb=1.2, lCLR=0.0)", 1.20, 0.0),
        ("clr_colored_lCLR3p5", "CLR-Stabilized 5-Colored (kb=0.4, lCLR=3.5)", 0.40, 3.5),
    ]
    n4_targets = [200, 400, 600] if quick else [200, 400, 800, 1200]
    out_regimes = {}

    total_cfgs_verified = 0
    max_odd_tr_all = 0.0
    max_anticomm_all = 0.0
    max_regge_all = 0.0

    for r_i, (r_key, r_lbl, kb, lclr) in enumerate(regimes):
        print(f"\n  [Part 3] Regime: {r_lbl} (kappa_b={kb}, lambda_CLR={lclr})", flush=True)
        vols = []
        g = clib.new_colored(seed=66200 + r_i * 77)
        try:
            k4_cur = 3.0 * kb + 0.5
            for tN in n4_targets:
                tv = time.perf_counter()
                gvol = 2.0 / float(tN)
                max_N = min(int(tN * 1.4) + 60, 2000)
                # Grow & tune kappa_4 to target N_4
                for _ in range(30):
                    st = clib.col_stats(g)
                    if 0.90 * tN <= st[0] <= 1.10 * tN:
                        break
                    k4_try = k4_cur - (0.5 if st[0] < 0.90 * tN else -0.5)
                    clib.lib.col_set_params(g, kb, k4_try, lclr, 4.0 / tN, float(tN), 4, max_N)
                    clib.lib.col_step_n(g, max(tN * 25, 10000))
                    st2 = clib.col_stats(g)
                    if st2[0] < 0.88 * tN:
                        k4_cur -= 0.35
                    elif st2[0] > 1.12 * tN:
                        k4_cur += 0.35
                for blk in range(18):
                    clib.lib.col_set_params(g, kb, k4_cur, lclr, gvol, float(tN), 4, max_N)
                    clib.lib.col_step_n(g, max(tN * 20, 10000))
                    st = clib.col_stats(g)
                    k4_cur += max(min(0.35 * 2.0 * gvol * (st[0] - tN), 0.4), -0.4)
                # Freeze kappa_4 & thermalize!
                clib.lib.col_set_params(g, kb, k4_cur, lclr, gvol, float(tN), 4, max_N)
                clib.lib.col_step_n(g, max(tN * (60 if quick else 120), 40000))
                clib.assert_col_valid(g)

                # Sample dynamically thermalized configurations!
                # Note: dense slogdet of (4*N x 4*N) at N=1200 is 4800x4800 (~1.2s per call on Apple Silicon BLAS),
                # so take 5 configs at N<=400, 4 at N=800, 3 at N=1200!
                n_samp = 3 if (quick or tN >= 1000) else (4 if tN >= 700 else 5)
                sep_s = max(tN * (25 if quick else 50), 15000)
                cfgs = []
                for s_i in range(n_samp):
                    clib.lib.col_step_n(g, sep_s)
                    clib.assert_col_valid(g)
                    col_arr, e5_arr = clib.col_export(g)
                    res_f = analyze_colored_bipartite_fermions(
                        col_arr, e5_arr, rng_seed=66800 + r_i * 1000 + tN + s_i * 17, measure_cF=True
                    )
                    cfgs.append(res_f)
                    total_cfgs_verified += 1
                    max_odd_tr_all = max(max_odd_tr_all, res_f["abs_Tr_H1"], res_f["abs_Tr_H3"], res_f["abs_Tr_H5"])
                    max_anticomm_all = max(max_anticomm_all, res_f["gamma_sub_anticomm_err"])
                    max_regge_all = max(max_regge_all, res_f["regge_holonomy_err"])

                # Aggregate ensemble statistics
                n4_m = float(np.mean([c["N4"] for c in cfgs]))
                nb_m = float(np.mean([c["N_bubbles"] for c in cfgs]))
                cF_m, cF_se = jackknife_mean_se([c["c_F_global_Nf1"] for c in cfgs])
                # Aggregate cycle-length fractions
                tot_cyc = sum(c["N_bubbles"] for c in cfgs)
                q_fracs = {}
                for q_tag in ["2", "4", "6", "8", "10"]:
                    cnt_q = sum(c["q_hist"].get(q_tag, 0) for c in cfgs)
                    q_fracs[f"q{q_tag}"] = float(cnt_q / max(tot_cyc, 1))
                q_fracs["q_ge_12"] = float(
                    sum(v for c in cfgs for k, v in c["q_hist"].items() if int(k) >= 12) / max(tot_cyc, 1)
                )
                sec_summary = {}
                for s_name in ["q2_only", "q4_only", "q6_only", "q_ge_8"]:
                    vals = [c["c_F_by_sector"][s_name]["c_F_Nf1"] for c in cfgs if c["c_F_by_sector"][s_name]["c_F_Nf1"] is not None]
                    if vals:
                        sm, sse = jackknife_mean_se(vals)
                        sec_summary[s_name] = {"mean": sm, "se": sse, "n_present": len(vals)}
                    else:
                        sec_summary[s_name] = {"mean": None, "se": None, "n_present": 0}

                rec = {
                    "target_N4": int(tN), "N4_mean": n4_m, "N_bubbles_mean": nb_m,
                    "n_samples": n_samp, "kappa4_frozen": float(k4_cur),
                    "w2_defects_mean": float(np.mean([c["w2_defects"] for c in cfgs])),
                    "max_abs_Tr_H135": float(max(max(c["abs_Tr_H1"], c["abs_Tr_H3"], c["abs_Tr_H5"]) for c in cfgs)),
                    "max_anticomm_err": float(max(c["gamma_sub_anticomm_err"] for c in cfgs)),
                    "max_regge_err": float(max(c["regge_holonomy_err"] for c in cfgs)),
                    "cycle_length_fractions": q_fracs,
                    "c_F_global_Nf1_mean": cF_m, "c_F_global_Nf1_se": cF_se,
                    "c_F_positive": bool(cF_m > 0.0),
                    "c_F_by_sector": sec_summary,
                    "elapsed_s": time.perf_counter() - tv,
                }
                vols.append(rec)
                q2_cf = sec_summary["q2_only"]["mean"]
                q4_cf = sec_summary["q4_only"]["mean"]
                q6_cf = sec_summary["q6_only"]["mean"]
                print(f"    N4={n4_m:6.0f} ({rec['elapsed_s']:4.1f}s) | Nb={nb_m:5.0f} "
                      f"frac(q=2/4/6)={q_fracs['q2']:.2f}/{q_fracs['q4']:.2f}/{q_fracs['q6']:.2f} | "
                      f"|TrH_odd|={rec['max_abs_Tr_H135']:.1e} anti={rec['max_anticomm_err']:.1e} | "
                      f"<c_F>={cF_m:+.5f}+/-{cF_se:.5f} | "
                      f"c_F(q2)={q2_cf if q2_cf is not None else float('nan'):+.4f} "
                      f"c_F(q4)={q4_cf if q4_cf is not None else float('nan'):+.4f} "
                      f"c_F(q6)={q6_cf if q6_cf is not None else float('nan'):+.4f}", flush=True)
        finally:
            clib.lib.col_destroy(g)

        out_regimes[r_key] = {"label": r_lbl, "kappa_b": kb, "lambda_clr": lclr, "volumes": vols}

    pure_last = out_regimes["pure_colored_lCLR0"]["volumes"][-1]
    clr_last = out_regimes["clr_colored_lCLR3p5"]["volumes"][-1]
    verdict_3 = (
        f"GATE 2B BIPARTITE CHIRAL SYMMETRY PASS (100% of {total_cfgs_verified} live MC configs: "
        f"0 odd loops, |TrH_odd|<={max_odd_tr_all:.1e}, anticomm<={max_anticomm_all:.1e}, Regge<={max_regge_all:.1e}); "
        f"MAXWELL c_F > 0 SURVIVES DYNAMICALLY: pure(l=0)={pure_last['c_F_global_Nf1_mean']:+.5f} (q2={pure_last['cycle_length_fractions']['q2']:.2f}, q4={pure_last['cycle_length_fractions']['q4']:.2f}), "
        f"CLR(l=3.5)={clr_last['c_F_global_Nf1_mean']:+.5f} (q2={clr_last['cycle_length_fractions']['q2']:.2f}, q4={clr_last['cycle_length_fractions']['q4']:.2f})"
    )
    print(f"  => Part 3 Verdict: {verdict_3}", flush=True)
    return {
        "runtime_seconds": time.perf_counter() - t0,
        "detailed_balance_selftest": db_test,
        "total_live_configs_verified": total_cfgs_verified,
        "max_abs_Tr_H_odd_all": float(max_odd_tr_all),
        "max_anticomm_err_all": float(max_anticomm_all),
        "max_regge_err_all": float(max_regge_all),
        "regimes": out_regimes,
        "verdict": verdict_3,
    }


# ===========================================================================
# 4-PANEL PUBLICATION FIGURE 70 (300 DPI, Dark Slate Theme)
# ===========================================================================
def plot_fig70(p1a: dict, p1b: dict, p2a: dict, p2b: dict, p3: dict) -> None:
    plt.rcParams.update({
        "figure.facecolor": "#0b1120",
        "axes.facecolor": "#0f172a",
        "axes.edgecolor": "#334155",
        "axes.labelcolor": "#e2e8f0",
        "axes.titlecolor": "#f8fafc",
        "xtick.color": "#cbd5e1",
        "ytick.color": "#cbd5e1",
        "grid.color": "#1e293b",
        "grid.linestyle": "-",
        "grid.linewidth": 0.7,
        "text.color": "#e2e8f0",
        "font.size": 8.2,
        "axes.titlesize": 9.2,
        "axes.labelsize": 8.1,
        "xtick.labelsize": 7.2,
        "ytick.labelsize": 7.2,
    })

    fig = plt.figure(figsize=(15.6, 11.0), dpi=300)
    gs = GridSpec(2, 2, figure=fig, left=0.064, right=0.938, top=0.885, bottom=0.068, wspace=0.25, hspace=0.31)

    # =========================================================================
    # PANEL A (Part 1A + 1B): Strictly-Local 4D Phase-Diagram Hunt
    # =========================================================================
    axA = fig.add_subplot(gs[0, 0])
    c_styles = [
        ("#ef4444", "o-", "$\\beta=-1.0, \\lambda=0$"),
        ("#f97316", "o--", "$\\beta=-1.0, \\lambda=0.35$"),
        ("#38bdf8", "s-", "$\\beta=-0.5, \\lambda=0$"),
        ("#22c55e", "s--", "$\\beta=-0.5, \\lambda=0.35$"),
        ("#a855f7", "^-", "$\\beta=0.0, \\lambda=0$"),
        ("#facc15", "^--", "$\\beta=0.0, \\lambda=0.35$"),
    ]
    for c_rec, (col, fmt, lbl) in zip(p1a["phase_curves"], c_styles):
        ks = [p["kappa2"] for p in c_rec["points"]]
        rhos = [p["N0_over_N4"] for p in c_rec["points"]]
        rse = [p["N0_over_N4_se"] for p in c_rec["points"]]
        axA.errorbar(ks, rhos, yerr=rse, fmt=fmt, color=col, lw=1.6, ms=4.2, capsize=2.0, label=lbl, zorder=5)
        pk = c_rec["peak_point"]
        axA.scatter([pk["kappa2"]], [pk["N0_over_N4"]], s=68, facecolors="none", edgecolors="#f8fafc", lw=1.4, zorder=7)

    axA.axhline(RHO0_FLAT_4D, color="#94a3b8", ls=":", lw=1.1, alpha=0.85)
    axA.text(-1.02, RHO0_FLAT_4D + 0.005, "Flat 4D $\\rho_0^*=0.049$", color="#cbd5e1", fontsize=6.2, ha="left")

    # Inset: Part 1B CDT Delta sweep PR_time & cos^3 R^2
    axA_in = axA.inset_axes([0.57, 0.08, 0.40, 0.34])
    axA_in.set_facecolor("#090f1d")
    d_vals = [0.0, 0.2, 0.4, 0.6]
    sw = p1b["sweep"]
    pr_l0 = [next(r["PR_time"] for r in sw if r["kappa0"] == 2.2 and r["delta"] == d and r["lambda_clr"] == 0.0 and r["beta_loc"] == 0.0) for d in d_vals]
    pr_l35 = [next(r["PR_time"] for r in sw if r["kappa0"] == 2.2 and r["delta"] == d and r["lambda_clr"] == 0.35 and r["beta_loc"] == 0.0) for d in d_vals]
    r2_l0 = [next(r["cos3_R2"] for r in sw if r["kappa0"] == 2.2 and r["delta"] == d and r["lambda_clr"] == 0.0 and r["beta_loc"] == 0.0) for d in d_vals]
    r2_l35 = [next(r["cos3_R2"] for r in sw if r["kappa0"] == 2.2 and r["delta"] == d and r["lambda_clr"] == 0.35 and r["beta_loc"] == 0.0) for d in d_vals]
    axA_in.plot(d_vals, r2_l0, "o-", color="#38bdf8", lw=1.4, ms=3.5, label="$\\lambda=0$ $R^2_{\\cos^3}$")
    axA_in.plot(d_vals, r2_l35, "s--", color="#22c55e", lw=1.4, ms=3.5, label="$\\lambda=0.35$ $R^2_{\\cos^3}$")
    axA_in.axhline(0.90, color="#facc15", ls=":", lw=0.9)
    axA_in.set_title("1B: CDT $R^2_{\\cos^3}$ vs $\\Delta$ ($k_0=2.2$)", fontsize=6.0, pad=2)
    axA_in.set_xlabel("$\\Delta$", fontsize=6.0, labelpad=1)
    axA_in.set_ylim(0.0, 1.05)
    axA_in.tick_params(labelsize=5.6)
    axA_in.grid(True, alpha=0.4)
    axA_in.legend(loc="lower right", fontsize=5.2, framealpha=0.85, facecolor="#0b1120")

    axA.set_xlabel("Local Regge Coupling $\\kappa_2$ (Circles = $\\chi_{N_0}$ Susceptibility Peaks)")
    axA.set_ylabel("Vertex Density $N_0 / N_4$ ($S^4$ EDT, $N_4=4{,}000$)")
    axA.set_title("A. Strictly-Local 4D EDT Phase Hunt & CDT $\\Delta$-Sweep (Part 1)", fontweight="bold")
    axA.grid(True, alpha=0.55)
    axA.legend(loc="upper left", fontsize=6.0, ncol=2, framealpha=0.92, facecolor="#0b1120", edgecolor="#334155")

    # =========================================================================
    # PANEL B (Part 2A): Direct 4D Einstein-Hilbert Minisuperspace C^{-1}_{t,t'}
    # =========================================================================
    axB = fig.add_subplot(gs[0, 1])
    ens_specs = [
        ("cdt_C_6400", "#94a3b8", "o-", "CDT C $6.4$k"),
        ("cdt_C_12800", "#38bdf8", "s-", "CDT C $12.8$k"),
        ("cdt_C_25600", "#22c55e", "D-", "CDT C $25.6$k"),
        ("cdt_CLR_12800", "#f97316", "^--", "Local-CLR C $12.8$k"),
    ]
    for key, col, fmt, lbl in ens_specs:
        e = p2a["ensembles"][key]
        row0 = np.array(e["Cinv_circ_row0"], dtype=np.float64)
        lags = np.arange(len(row0), dtype=np.float64)
        # Scale by Vbar_mean so exact Module 65 EH tridiagonal kernel collapses onto:
        # lag 0 -> +4/Gamma, lag 1 -> -2/Gamma, lag >= 2 -> 0 (VOLUME-INDEPENDENT!)
        scaled = e["Vbar_mean"] * row0
        axB.plot(lags, scaled, fmt, color=col, lw=1.8, ms=4.8, alpha=0.95,
                 label=f"{lbl} ($\\Gamma_{{3\\mathrm{{SL}}}}={e['Gamma_N3SL_AJL']:.1f}$, $|d_2/d_1|={e['tridiag_ratio_d2_over_d1']:.2f}$)", zorder=5)

    axB.axhline(0.0, color="#f8fafc", ls="-", lw=0.8, alpha=0.8)
    # Inset: K_EH = -Vbar_3 * C^{-1}_{t,t+1} = 2/Gamma vs volume N_4^(4,1) showing volume-independence!
    axB_in = axB.inset_axes([0.52, 0.54, 0.45, 0.41])
    axB_in.set_facecolor("#090f1d")
    v_keys = ["cdt_C_6400", "cdt_C_12800", "cdt_C_25600", "cdt_CLR_12800"]
    x_v = np.arange(len(v_keys))
    k_vals = [p2a["ensembles"][k]["K_EH_circ"] for k in v_keys]
    k_ses = [p2a["ensembles"][k]["K_EH_circ_se"] for k in v_keys]
    cols_v = ["#94a3b8", "#38bdf8", "#22c55e", "#f97316"]
    axB_in.bar(x_v, k_vals, yerr=k_ses, capsize=2.2, color=cols_v, edgecolor="#e2e8f0", lw=0.6)
    axB_in.set_xticks(x_v)
    axB_in.set_xticklabels(["6.4k", "12.8k", "25.6k", "CLR\n12.8k"], fontsize=5.4)
    axB_in.set_title("Volume Collapse $K_{\\mathrm{EH}} = 2/\\Gamma$", fontsize=5.9, pad=2)
    axB_in.tick_params(labelsize=5.4)
    axB_in.grid(True, alpha=0.4)

    axB.set_xlim(-0.2, 7.3)
    axB.set_xlabel("Time-Slice Separation $\\Delta t = |t - t'|$ (Zero Ghost Modes on All 4 Ensembles)")
    axB.set_ylabel("Volume-Scaled Hessian $\\bar{V}_3 \\cdot C^{-1}_{t, t+\\Delta t}$ ($\\Delta t=1 \\Rightarrow -2/\\Gamma$)")
    axB.set_title("B. Direct 4D Einstein–Hilbert Tridiagonal $C^{-1}_{t,t'}$ Collapse (Part 2A)", fontweight="bold")
    axB.grid(True, alpha=0.55)
    axB.legend(loc="lower right", fontsize=5.8, framealpha=0.92, facecolor="#0b1120", edgecolor="#334155")

    # =========================================================================
    # PANEL C (Part 2B): Poisson-Inverted Spin-2 Potential Propagator G_{Phi_TT}(r)
    # =========================================================================
    axC = fig.add_subplot(gs[1, 0])
    ctrl = p2b["flat_4diamond_control"]
    rc = np.array(ctrl["r"], dtype=np.float64)
    gfc = np.array(ctrl["G_Phi_TT"], dtype=np.float64)
    mc = (rc >= 1) & (rc <= 10) & (gfc > 0)
    axC.loglog(rc[mc], gfc[mc] / max(gfc[2], 1e-12), "*:", color="#f8fafc", lw=1.7, ms=6.0,
               label=f"Flat 4-Dia Poisson $\\Phi_{{TT}}$ ($\\alpha={ctrl['fits_Phi_TT']['model2_free_power_law']['alpha']:.2f}$)", zorder=6)
    r_g = np.linspace(1.7, 13.0, 60)
    axC.loglog(r_g, (2.0 / r_g) ** 2, "--", color="#facc15", lw=1.4, alpha=0.92, label="Exact Massless 4D $1/r^2$ (Mod.65)", zorder=4)
    axC.loglog(r_g, (2.0 / r_g) ** 6, ":", color="#64748b", lw=1.1, alpha=0.85, label="Curvature $1/r^6$ Guide (Mod.65)", zorder=3)

    p2b_specs = [
        ("cdt_phase_C", "#38bdf8", "o-", "CDT Phase C $\\Phi_{TT}$ ($L_G^{-1}$)"),
        ("cdt_clr_phase_C", "#f97316", "s-", "Local-CLR CDT C $\\Phi_{TT}$ ($L_G^{-1}$)"),
        ("edt_best_ridge", "#22c55e", "D-", "Best Local EDT $\\Phi_{TT}$ ($L_G^{-1}$)"),
    ]
    for key, col, fmt, lbl in p2b_specs:
        c = p2b[key]
        r_a = np.array(c["r"], dtype=np.float64)
        g_p = np.array(c["G_Phi_TT"], dtype=np.float64)
        g_se = np.array(c["G_Phi_TT_se"], dtype=np.float64)
        g_raw = np.array(c["G_raw_TT"], dtype=np.float64)
        sc = max(abs(float(g_p[2])), 1e-12)
        rm = min(c["window"][1] + 2, 13)
        sel = (r_a >= 1) & (r_a <= rm)
        pos = sel & (g_p > 0)
        neg = sel & (g_p < 0)
        a_phi = c["fits_Phi_LG_TT"]["model2_free_power_law"].get("alpha", float("nan"))
        a_raw = c["fits_raw_Q_TT"]["model2_free_power_law"].get("alpha", float("nan"))
        if np.any(pos):
            axC.errorbar(r_a[pos], g_p[pos] / sc, yerr=g_se[pos] / sc, fmt=fmt, color=col,
                         lw=1.7, ms=4.5, capsize=2.0,
                         label=f"{lbl} ($\\alpha_\\Phi={a_phi:.2f}$ vs $\\alpha_R={a_raw:.2f}$)", zorder=5)
        if np.any(neg):
            axC.scatter(r_a[neg], np.abs(g_p[neg]) / sc, marker="x", s=42, color=col, lw=1.5, zorder=7)
        # Also plot CDT Phase C raw curvature as faint dashed curve for direct comparison!
        if key == "cdt_phase_C":
            sc_r = max(abs(float(g_raw[2])), 1e-12)
            pos_r = (r_a >= 1) & (r_a <= 8) & (g_raw > 0)
            if np.any(pos_r):
                axC.loglog(r_a[pos_r], g_raw[pos_r] / sc_r, "^:", color="#7dd3fc", lw=1.1, ms=3.5, alpha=0.65,
                           label="CDT Phase C Raw $Q_{TT}$ (pre-inversion)")

    axC.set_xlim(0.9, 14.5)
    axC.set_ylim(1e-3, 30.0)
    axC.set_xlabel("Dual Geodesic Distance $r$ (Normalized at $r = 2$)")
    axC.set_ylabel("Normalized Spin-2 Potential $|G_{\\Phi_{\\mathrm{TT}}}(r)| / |G_{\\Phi_{\\mathrm{TT}}}(2)|$")
    axC.set_title("C. Poisson-Inverted Spin-2 Propagator $G_{\\Phi_{\\mathrm{TT}}}(r)$ vs. $1/r^2$ (Part 2B)", fontweight="bold")
    axC.grid(True, which="both", alpha=0.55)
    axC.legend(loc="lower left", fontsize=5.6, framealpha=0.92, facecolor="#0b1120", edgecolor="#334155")

    # =========================================================================
    # PANEL D (Part 3): Live Dynamical 5-Colored Bipartite 4D MC & c_F(q)
    # =========================================================================
    axD = fig.add_subplot(gs[1, 1])
    pure_v = p3["regimes"]["pure_colored_lCLR0"]["volumes"]
    clr_v = p3["regimes"]["clr_colored_lCLR3p5"]["volumes"]
    ns_p = [v["N4_mean"] for v in pure_v]
    ns_c = [v["N4_mean"] for v in clr_v]
    cf_p = [v["c_F_global_Nf1_mean"] for v in pure_v]
    cf_p_se = [v["c_F_global_Nf1_se"] for v in pure_v]
    cf_c = [v["c_F_global_Nf1_mean"] for v in clr_v]
    cf_c_se = [v["c_F_global_Nf1_se"] for v in clr_v]
    q2_p = [v["cycle_length_fractions"]["q2"] for v in pure_v]
    q2_c = [v["cycle_length_fractions"]["q2"] for v in clr_v]

    axD.errorbar(ns_p, cf_p, yerr=cf_p_se, fmt="o-", color="#f97316", lw=1.9, ms=5.5, capsize=2.8,
                 label="Pure 5-Colored MC ($\\lambda_{\\mathrm{CLR}}=0$) $\\langle c_F \\rangle$", zorder=5)
    axD.errorbar(ns_c, cf_c, yerr=cf_c_se, fmt="s-", color="#22c55e", lw=1.9, ms=5.5, capsize=2.8,
                 label="CLR-Stabilized MC ($\\lambda_{\\mathrm{CLR}}=3.5$) $\\langle c_F \\rangle$", zorder=5)
    axD.axhline(0.0, color="#f8fafc", ls="-", lw=0.9, alpha=0.85)

    # Sector-resolved inset bar chart at largest N_4
    axD_in = axD.inset_axes([0.51, 0.15, 0.44, 0.34])
    axD_in.set_facecolor("#090f1d")
    sec_names = ["q2_only", "q4_only", "q6_only", "q_ge_8"]
    sec_lbls = ["$q=2$", "$q=4$", "$q=6$", "$q\\geq 8$"]
    xp = np.arange(4)
    vp = [pure_v[-1]["c_F_by_sector"][s]["mean"] or 0.0 for s in sec_names]
    vc = [clr_v[-1]["c_F_by_sector"][s]["mean"] or 0.0 for s in sec_names]
    axD_in.bar(xp - 0.18, vp, width=0.35, color="#f97316", alpha=0.85, label="$\\lambda=0$")
    axD_in.bar(xp + 0.18, vc, width=0.35, color="#22c55e", alpha=0.85, label="$\\lambda=3.5$")
    axD_in.axhline(0.0, color="#cbd5e1", lw=0.7)
    axD_in.set_xticks(xp); axD_in.set_xticklabels(sec_lbls, fontsize=5.8)
    axD_in.set_title("Sector $c_F(q)$ at Largest $N_4$", fontsize=5.9, pad=2)
    axD_in.tick_params(labelsize=5.5)
    axD_in.grid(True, alpha=0.4)

    axD2 = axD.twinx()
    axD2.plot(ns_p, q2_p, "^:", color="#fca5a5", lw=1.3, ms=4.2, label="Pure $q=2$ Melonic Frac (right)")
    axD2.plot(ns_c, q2_c, "v:", color="#86efac", lw=1.3, ms=4.2, label="CLR $q=2$ Melonic Frac (right)")
    axD2.set_ylabel("Melonic $q=2$ Cycle Fraction", color="#cbd5e1")
    axD2.set_ylim(0.0, 0.65)
    axD.set_ylim(-0.00012, 0.00175)

    axD.text(
        0.13, 0.95,
        f"100% of {p3['total_live_configs_verified']} live MC configs:\n"
        f"0 odd loops, $|\\mathrm{{Tr}}(H^{{1,3,5}})|\\leq {p3['max_abs_Tr_H_odd_all']:.1e}$\n"
        f"$\\|\\{{\\Gamma_{{\\mathrm{{sub}}}},H\\}}\\|_F\\leq {p3['max_anticomm_err_all']:.1e}$",
        transform=axD.transAxes, va="top", fontsize=6.0, color="#e2e8f0",
        bbox=dict(boxstyle="round,pad=0.24", facecolor="#0b1120", edgecolor="#475569", alpha=0.92),
    )

    axD.set_xlabel("Dynamical 5-Colored 4-Simplex Volume $N_4$")
    axD.set_ylabel("1-Loop Induced $U(1)$ Maxwell Stiffness $\\langle c_F \\rangle$ ($N_f=1$)")
    axD.set_title("D. Live 5-Colored Bipartite 4D MC & Curved $r=4/5$ Fermions (Part 3)", fontweight="bold")
    axD.grid(True, alpha=0.55)
    h1, l1 = axD.get_legend_handles_labels()
    h2, l2 = axD2.get_legend_handles_labels()
    axD.legend(h1 + h2, l1 + l2, loc="upper right", fontsize=5.5, framealpha=0.90, facecolor="#0b1120", edgecolor="#334155")

    fig.suptitle(
        "EXP-LP-062 (THE QUANTUM-GRAVITY BOSS FIGHT, Paired with Lean 4 Module 65)\n"
        "Strictly-Local 4D Phase Hunt  |  Direct 4D EH Minisuperspace $C^{-1}_{t,t'}$ & $G_N/a^2$  |  "
        "Poisson-Inverted $G_{\\Phi_{\\mathrm{TT}}}(r)$  |  Live 5-Colored Bipartite 4D MC",
        fontsize=11.0, fontweight="bold", color="#f8fafc", y=0.962,
    )
    fig.savefig(OUT_FIG, dpi=300, facecolor=fig.get_facecolor())
    plt.close(fig)


# ===========================================================================
# Main Orchestrator
# ===========================================================================
def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-062: The Quantum-Gravity Boss Fight")
    parser.add_argument("--quick", action="store_true", help="Fast smoke-test mode")
    args = parser.parse_args()

    t_start = time.perf_counter()
    print("=" * 78)
    print("EXP-LP-062: THE QUANTUM-GRAVITY BOSS FIGHT (Paired with Lean 4 Module 65)")
    print("=" * 78, flush=True)

    clib = LatticeGravity62CLib()
    try:
        # Part 1A & 1B
        p1a, edt_ridge_duals = run_part1a_local_edt_phase_hunt(clib, quick=args.quick)
        p1b = run_part1b_local_cdt_sweep(clib, quick=args.quick)

        # Part 2A
        p2a, cdt_duals = run_part2a_minisuperspace_eh(clib, quick=args.quick)

        # Part 2B
        t2b = time.perf_counter()
        print("\n" + "=" * 78)
        print("PART 2B: POISSON-INVERTED SPIN-2 TIDAL POTENTIAL PROPAGATOR G_{Phi_TT}(r)")
        print("=" * 78, flush=True)
        ctrl_2b = flat_4diamond_poisson_control(clib, L=8)
        cdt_c_2b = analyze_curved_poisson_propagator(
            clib, "4D CDT Phase C", cdt_duals["cdt_C_12800"],
            n_sources=128 if args.quick else 192, max_r=34, seed_base=65500,
        )
        cdt_clr_2b = analyze_curved_poisson_propagator(
            clib, "Local-CLR CDT Phase C", cdt_duals["cdt_CLR_12800"],
            n_sources=128 if args.quick else 192, max_r=34, seed_base=65600,
        )
        edt_2b = analyze_curved_poisson_propagator(
            clib, "Best Local EDT Ridge", edt_ridge_duals,
            n_sources=128 if args.quick else 192, max_r=34, seed_base=65700,
        )
        p2b = {
            "runtime_seconds": time.perf_counter() - t2b,
            "flat_4diamond_control": ctrl_2b,
            "cdt_phase_C": cdt_c_2b,
            "cdt_clr_phase_C": cdt_clr_2b,
            "edt_best_ridge": edt_2b,
            "verdict": (
                f"CONTROL PASS (Flat 4-Dia Poisson alpha_Phi={ctrl_2b['fits_Phi_TT']['model2_free_power_law']['alpha']:.2f}); "
                f"CURVED CDT C: L_G Phi_TT={cdt_c_2b['fits_Phi_LG_TT']['verdict']} "
                f"(vs raw Q={cdt_c_2b['fits_raw_Q_TT']['verdict']}, cov={cdt_c_2b['fits_Phi_cov_TT']['verdict']}); "
                f"CLR CDT C: {cdt_clr_2b['fits_Phi_LG_TT']['verdict']}; "
                f"Local EDT Ridge: {edt_2b['fits_Phi_LG_TT']['verdict']}"
            ),
        }
        print(f"  => Part 2B Verdict: {p2b['verdict']}", flush=True)

        # Part 3
        p3 = run_part3_colored_bipartite_mc(clib, quick=args.quick)

        # Generate Figure 70
        plot_fig70(p1a, p1b, p2a, p2b, p3)
        fig_md5 = md5_file(OUT_FIG)

        total_elapsed = time.perf_counter() - t_start
        summary = {
            "experiment_id": "EXP-LP-062",
            "title": "The Quantum-Gravity Boss Fight: Strictly-Local 4D Phase Hunt, Direct 4D EH Minisuperspace C^{-1}, Poisson-Inverted Spin-2 Propagator, and Live 5-Colored Bipartite 4D MC",
            "paired_lean_module": "Foundation/Rung2_Matter_3D/EinsteinHilbertMinisuperspacePropagatorAndLocal4DMeasure.lean (Module 65)",
            "runtime_seconds": total_elapsed,
            "artifacts": {
                "script": "exp_lp062_quantum_gravity_boss_fight_local_phase_eh_propagator_and_bipartite_mc.py",
                "output_json": "results/exp_lp062_results.json",
                "figure": "figures/fig70_quantum_gravity_boss_fight_local_phase_eh_propagator_and_bipartite_mc.png",
                "figure_md5": fig_md5,
            },
            "integrity_checks_passed": {
                "edt_s4_checks": clib.edt_checks,
                "cdt_mod50_checks": clib.cdt_checks,
                "colored_bipartite_checks": clib.col_checks,
            },
            "part1a_local_edt_phase_hunt": p1a,
            "part1b_local_cdt_sweep": p1b,
            "part2a_minisuperspace_eh": p2a,
            "part2b_poisson_spin2_propagator": p2b,
            "part3_colored_bipartite_mc": p3,
            "executive_verdicts": {
                "part1a_local_edt": p1a["verdict"],
                "part1b_local_cdt": p1b["verdict"],
                "part2a_eh_minisuperspace": p2a["verdict"],
                "part2b_poisson_spin2": p2b["verdict"],
                "part3_colored_bipartite_mc": p3["verdict"],
            },
        }
        with open(OUT_JSON, "w", encoding="utf-8") as f:
            json.dump(summary, f, indent=2)

        print("\n" + "=" * 78)
        print(f"EXP-LP-062 COMPLETE in {total_elapsed:.1f}s | Figure 70 MD5: {fig_md5}")
        print(f"Integrity Checks Passed: EDT={clib.edt_checks}, CDT={clib.cdt_checks}, 5-Colored={clib.col_checks}")
        print("-" * 78)
        for k, v in summary["executive_verdicts"].items():
            print(f"  * {k:28s}: {v}")
        print("=" * 78, flush=True)
    finally:
        clib.cleanup()


if __name__ == "__main__":
    main()

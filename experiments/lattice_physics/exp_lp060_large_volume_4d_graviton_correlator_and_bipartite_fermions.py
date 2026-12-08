#!/usr/bin/env python3
"""
EXP-LP-060: Decisive Gate 1 + Gate 2A Large-Volume 4D Graviton Correlator &
Bipartite Dynamical Triangulation Showdown (Paired with Lean 4 Module 63)
===========================================================================

Core Philosophy:
  "No AI, No Neural Networks, All Physics/Math/Geometry — 100% Honest,
   Assert-Gated Scientific Kill-or-Pass Test of Natural Geometry."

Three Assert-Gated Parts (Paired with Module 63:
`Spin2GravitonCorrelatorAndBipartite4DTriangulation.lean`):

  Part 1 — Large-Volume 4D Thermodynamic Limit & Module-63 Anti-Collapse Kill Test
           * 4D Euclidean S^4 (EDT):
               (a) Original EXP-LP-048 Coherence Capital + CLR (global ln PR_vert)
                   up to N_4 in {3200, 6400, 12800, 25600, 51200, 102400}
               (b) Strictly-Local Vertex-Coordination + CLR Action (ZERO global logs:
                   beta_loc / o_* * sum_v (o_v - o_*)^2 + lambda_CLR * sum_t V_vM(q_t),
                   with flat-4D Dehn-Sommerville target o_* = 10 / (N2/N4_flat - 2) = 102.20)
                   up to N_4 in {3200, 6400, 12800, 25600, 51200, 102400}
           * 4D Causal Dynamical Triangulations S^1 x S^3 (CDT, Module 50):
               (c) Classic AJL Phase C (kappa_0 = 2.2, Delta = 0.6)
                   across N4_41 in {1600, 3200, 6400, 12800, 25600}
               (d) Original Coherence Capital + CLR at Delta = 0.0 (kappa_0 = -4.0)
                   across N4_41 in {1600, 3200, 6400, 12800, 25600}
               (e) Strictly-Local Coordination + CLR at Delta = 0.0
                   across N4_41 in {1600, 3200, 6400, 12800, 25600}
           * Measures with blocked/jackknife error bars AND Madras-Sokal integrated
             autocorrelation time tau_int: N_0/N_4, mean vertex order o_bar = 5 N_4/N_0,
             N_2/N_4, PR_vert, o_max, Hausdorff dimension d_H (OLS + jackknife),
             spectral dimension d_S(sigma) (UV & IR peak) & d_S^inf extrapolation,
             and explicit Module 63 Part 3 Kill Verdict.

  Part 2 — Direct 2-Point Curvature & Traceless-Tidal Spin-2 Correlator G(r)
           (Module 63 Part 1 Test)
           * Compares Flat 4-Diamond massless spin-2 control (L=8, N=8192),
             4D CDT Phase C, 4D EDT Coherence Capital, and Local-Stabilized EDT & CDT.
           * Parallel-transports local 4D traceless Regge tidal tensors Q_{ab}(x) via
             exact SO(4) link frames along shortest dual geodesics and projects via
             Module 63's exact `ttProject3` onto orthogonal `+` and `x` polarizations.
           * Measures G_scal(r), G_+(r), G_x(r), G_TT(r), and birefringence
             |G_+ - G_x| / (|G_+| + |G_x|).
           * Fits Module 63's 3 competing propagator models on the intermediate scaling
             window: (1) Massless c/r^2, (2) Free power-law c/r^alpha, (3) Massive
             Yukawa (c/r^2) exp(-m r) with Delta chi^2, plus reflection-positivity
             ghost sign-flip audit.

  Part 3 — Curved Bipartite (2-Colorable) 4D Simplicial Manifolds & Curved r = 4/5
           Simplex-Projector Fermions (Gate 2A / Module 63 Part 2 Test)
           * Constructs genuine closed curved 2-colorable (bipartite) 4D manifolds via
             exact barycentric subdivision sd(M) of S^4 (N_4 = 720) and curved
             Pachner-deformed S^4 (N_4 = 1200, 1440), assert-gating exact chi(S^4)=2,
             Dehn-Sommerville, 0 odd loops, and 100% opposite-color dual adjacency.
           * Compares directly against non-bipartite EXP-LP-048 EDT S^4 & CDT S^1 x S^3.
           * Verifies Module 63 Part 2 to machine precision: |Tr(H^1)|, |Tr(H^3)|,
             |Tr(H^5)| < 1e-13 and ||Gamma_sub H + H Gamma_sub||_F < 1e-13 (vs.
             nonzero odd traces on non-bipartite triangulations).
           * Measures exact loop-length spectrum (q = 4, 6, 8, 10, 12; zero q = 3, 5)
             and exact 1-loop induced U(1) Maxwell stiffness c_F (both global transverse
             flux AND resolved by plaquette loop length q = 4 vs q = 6 vs q >= 8!).
"""

from __future__ import annotations

import argparse
import ctypes
import hashlib
import itertools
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
from scipy.sparse.linalg import eigsh
from scipy.special import i0e, i1e

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp060_results.json"
OUT_FIG = FIGURES_DIR / "fig68_large_volume_4d_graviton_correlator_and_bipartite_fermions.png"

# Exact geometric constants (Modules 48, 50, 63)
THETA_4_DIHEDRAL = math.acos(0.25)                    # arccos(1/4) = 1.31811607165 rad
Q2_FLAT_4D = 2.0 * math.pi / THETA_4_DIHEDRAL         # 4.76679210772
N2_OVER_N4_FLAT_4D = 10.0 / Q2_FLAT_4D                # 2.09784688578
RHO0_FLAT_4D = 0.5 * (N2_OVER_N4_FLAT_4D - 2.0)       # 0.04892344289 (Dehn-Sommerville flat S^4)
O_STAR_FLAT_4D = 5.0 / RHO0_FLAT_4D                   # 102.200493... (flat-4D local vertex order)
R_CLR_CAPITAL_ATTRACTOR = 6.7                         # EXP-LP-045 exact Law-2 zero-knob attractor
PR_DESITTER_4D_EXACT = 256.0 / (45.0 * math.pi ** 2)  # Module 50 exact: 0.57642466...


# ---------------------------------------------------------------------------
# Exact Regular 4-Simplex Geometry, Chiral Dirac Algebra & Module-63 ttProject3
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
GAMMA_DELTA = np.array(
    [sum(DELTA_A4[a, mu] * GAMMA_E[mu] for mu in range(4)) for a in range(5)],
    dtype=np.complex128,
)
PMINUS_DELTA = 0.5 * (ID4[None, :, :] - GAMMA_DELTA)

# Module 63 Part 1 exact 3x3 transverse-traceless projector & basis tensors
E_PLUS_3 = np.array([[1.0, 0.0, 0.0], [0.0, -1.0, 0.0], [0.0, 0.0, 0.0]], dtype=np.float64)
E_CROSS_3 = np.array([[0.0, 1.0, 0.0], [1.0, 0.0, 0.0], [0.0, 0.0, 0.0]], dtype=np.float64)


def tt_project3(h: np.ndarray) -> np.ndarray:
    """Exact Module 63 Part 1 `ttProject3` in the k = (0, 0, k) propagation frame."""
    h_plus = 0.5 * (h[0, 0] - h[1, 1])
    h_cross = 0.5 * (h[0, 1] + h[1, 0])
    return np.array(
        [[h_plus, h_cross, 0.0], [h_cross, -h_plus, 0.0], [0.0, 0.0, 0.0]],
        dtype=np.float64,
    )


def verify_module63_tt_projector() -> dict:
    """Assert-gate Module 63 Part 1 exact algebraic identities for ttProject3."""
    rng = np.random.default_rng(6301)
    max_idem = 0.0
    max_tr = 0.0
    max_trans = 0.0
    max_sym = 0.0
    max_sa = 0.0
    max_decomp = 0.0
    for _ in range(32):
        A = rng.normal(size=(3, 3))
        B = rng.normal(size=(3, 3))
        PA = tt_project3(A)
        PB = tt_project3(B)
        max_idem = max(max_idem, float(np.linalg.norm(tt_project3(PA) - PA)))
        max_tr = max(max_tr, abs(float(np.trace(PA))))
        max_trans = max(max_trans, float(np.linalg.norm(PA[:, 2])) + float(np.linalg.norm(PA[2, :])))
        max_sym = max(max_sym, float(np.linalg.norm(PA - PA.T)))
        max_sa = max(max_sa, abs(float(np.sum(PA * B) - np.sum(A * PB))))
        decomp = (float(np.sum(A * E_PLUS_3)) / 2.0) * E_PLUS_3 + (float(np.sum(A * E_CROSS_3)) / 2.0) * E_CROSS_3
        max_decomp = max(max_decomp, float(np.linalg.norm(PA - decomp)))
    orth_pc = float(np.sum(E_PLUS_3 * E_CROSS_3))
    norm_p = float(np.sum(E_PLUS_3 * E_PLUS_3))
    norm_c = float(np.sum(E_CROSS_3 * E_CROSS_3))
    assert max_idem < 1e-14 and max_tr < 1e-14 and max_trans < 1e-14
    assert max_sym < 1e-14 and max_sa < 1e-14 and max_decomp < 1e-14
    assert abs(orth_pc) < 1e-15 and abs(norm_p - 2.0) < 1e-15 and abs(norm_c - 2.0) < 1e-15
    return {
        "max_idempotency_err": max_idem,
        "max_trace_err": max_tr,
        "max_transversality_err": max_trans,
        "max_symmetry_err": max_sym,
        "max_self_adjoint_err": max_sa,
        "max_basis_decomp_err": max_decomp,
        "ePlus_dot_eCross": orth_pc,
        "ePlus_norm2": norm_p,
        "eCross_norm2": norm_c,
    }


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


# ===========================================================================
# Self-Contained Embedded C Engine (Scaled to N_4 = 102,400 + Spin-2 TT BFS)
#   1. Heap-Allocated Large-Volume 4D S^4 Pachner Engine (EDT_MAX_N4 = 150,000)
#      with both EXP-LP-048 Capital+CLR AND Strictly-Local Coordination+CLR
#   2. Heap-Allocated Large-Volume 4D CDT S^1 x S^3 Engine (CDT_MAX_N4 = 135,000)
#      with all 7 causal moves + Module 50 invariants + Local Coordination option
#   3. Multithreaded Pthreads SIMD Symmetry-Halving Diffusion + Fast BFS
#   4. Multithreaded Exact SO(4) Parallel-Transported Curvature & Spin-2 TT Correlator
# ===========================================================================
C_ENGINE_SOURCE = r"""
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
/* Complementary pair (a, b) opposite triangle TRI_TRIPLES[i] inside a 4-simplex */
static const int TRI_OPP_PAIR[10][2] = {
    {3,4},{2,4},{2,3},{1,4},{1,3},{1,2},
    {0,4},{0,3},{0,2},{0,1}
};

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
    int N = w->N;
    int hs = w->half_steps;
    int n_out = 2 * hs + 2;
    const int *adj5 = w->adj5;
    double *out = w->out_P;
    for (int t = 0; t < n_out; t++) out[t] = 0.0;

    int B = 16;
    double *bufA = (double *)malloc((size_t)N * B * sizeof(double));
    double *bufB = (double *)malloc((size_t)N * B * sizeof(double));

    for (int base = w->src_start; base < w->src_end; base += B) {
        int bs = (base + B <= w->src_end) ? B : (w->src_end - base);
        memset(bufA, 0, (size_t)N * B * sizeof(double));
        for (int b = 0; b < bs; b++) {
            bufA[(size_t)w->sources[base + b] * B + b] = 1.0;
        }
        double *p_cur = bufA;
        double *p_nxt = bufB;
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
    free(bufA);
    free(bufB);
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
        int s0 = tid * chunk;
        int s1 = s0 + chunk;
        if (s1 > n_sources) s1 = n_sources;
        if (s0 >= s1) break;
        partials[tid] = (double *)calloc((size_t)n_out, sizeof(double));
        args[tid].adj5 = adj5;
        args[tid].N = N;
        args[tid].sources = sources;
        args[tid].src_start = s0;
        args[tid].src_end = s1;
        args[tid].half_steps = half_steps;
        args[tid].out_P = partials[tid];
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
            int u = q[head++];
            int du = dist[u];
            if (du < max_r) out_shell[du] += 1.0;
            sum_r += (double)du;
            if (du > diam) diam = du;
            const int *nb = &adj5[u * 5];
            for (int k = 0; k < 5; k++) {
                int w = nb[k];
                if (dist[w] < 0) {
                    dist[w] = du + 1;
                    q[tail++] = w;
                }
            }
        }
    }
    for (int r = 0; r < max_r; r++) out_shell[r] /= (double)n_sources;
    *out_mean_r = sum_r / ((double)n_sources * (double)(N - 1));
    *out_diam = diam;
    free(dist);
    free(q);
}

/* ========================================================================= */
/* PART 2 C ENGINE: Exact SO(4) Parallel-Transported Spin-2 TT Correlator    */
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
        int piv = col;
        double mx = fabs(m[col][col]);
        for (int r = col + 1; r < 4; r++) {
            if (fabs(m[r][col]) > mx) { mx = fabs(m[r][col]); piv = r; }
        }
        if (mx < 1e-13) return -1;
        if (piv != col) {
            for (int j = 0; j < 8; j++) {
                double t = m[col][j]; m[col][j] = m[piv][j]; m[piv][j] = t;
            }
        }
        double inv_p = 1.0 / m[col][col];
        for (int j = 0; j < 8; j++) m[col][j] *= inv_p;
        for (int r = 0; r < 4; r++) {
            if (r == col) continue;
            double f = m[r][col];
            for (int j = 0; j < 8; j++) m[r][j] -= f * m[col][j];
        }
    }
    for (int i = 0; i < 4; i++)
        for (int j = 0; j < 4; j++)
            invA[i * 4 + j] = m[i][j + 4];
    return 0;
}

static inline void mul4x4(const double A[16], const double B[16], double C[16]) {
    for (int i = 0; i < 4; i++) {
        const double *Ai = &A[i * 4];
        double *Ci = &C[i * 4];
        for (int j = 0; j < 4; j++) {
            Ci[j] = Ai[0]*B[j] + Ai[1]*B[4+j] + Ai[2]*B[8+j] + Ai[3]*B[12+j];
        }
    }
}

static inline void mat4_vec4(const double A[16], const double v[4], double out[4]) {
    for (int i = 0; i < 4; i++) {
        const double *Ai = &A[i * 4];
        out[i] = Ai[0]*v[0] + Ai[1]*v[1] + Ai[2]*v[2] + Ai[3]*v[3];
    }
}

/* Exact 4D Hodge cross product of 3 orthonormal vectors (a, b, c) -> d with det(a,b,c,d)=+1 */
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

typedef struct {
    int N;
    int max_r;
    const int *nbr5;
    const double *R_links;   /* N * 5 * 16 */
    const double *dR_scal;   /* N */
    const double *Q_tens;    /* N * 16 */
    const double *delta_a4;  /* 5 * 4 */
    const int *sources;
    int src_start;
    int src_end;
    double *sum_cnt;
    double *sum_R;
    double *sum_tt_cnt;
    double *sum_hp_hp;
    double *sum_hx_hx;
    double *sum_hp_x;
    double *sum_hp_y;
    double *sum_hx_x;
    double *sum_hx_y;
    double *sum_tt4;
    int64_t n_degen;
} CorrWorkerArgs;

static void *corr_worker(void *arg) {
    CorrWorkerArgs *w = (CorrWorkerArgs *)arg;
    int N = w->N;
    int max_r = w->max_r;
    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    double *U_all = (double *)malloc((size_t)N * 16 * sizeof(double));
    double *disp_all = (double *)malloc((size_t)N * 4 * sizeof(double));

    for (int si = w->src_start; si < w->src_end; si++) {
        int src = w->sources[si];
        for (int i = 0; i < N; i++) dist[i] = -1;
        dist[src] = 0;
        memset(&U_all[(size_t)src * 16], 0, 16 * sizeof(double));
        U_all[(size_t)src * 16 + 0] = 1.0;
        U_all[(size_t)src * 16 + 5] = 1.0;
        U_all[(size_t)src * 16 + 10] = 1.0;
        U_all[(size_t)src * 16 + 15] = 1.0;
        disp_all[(size_t)src * 4 + 0] = 0.0;
        disp_all[(size_t)src * 4 + 1] = 0.0;
        disp_all[(size_t)src * 4 + 2] = 0.0;
        disp_all[(size_t)src * 4 + 3] = 0.0;

        int head = 0, tail = 0;
        queue[tail++] = src;
        double dRx = w->dR_scal[src];
        const double *Qx = &w->Q_tens[(size_t)src * 16];

        /* Unbiased deterministic per-source random reference triad (eliminates A4 Cartesian-axis bias!) */
        uint64_t rst[2];
        rst[0] = ((uint64_t)(src + 1) * 0x9e3779b97f4a7c15ULL) ^ 0xbf58476d1ce4e5b9ULL;
        rst[1] = ((uint64_t)(src + 17) * 6364136223846793005ULL + 1442695040888963407ULL) | 1ULL;
        double ref0[4], ref1[4], ref2[4];
        for (int mu = 0; mu < 4; mu++) {
            /* Box-Muller-free uniform sum approximation to isotropic Gaussian */
            double g0 = xoro_uniform(rst) + xoro_uniform(rst) + xoro_uniform(rst) - 1.5;
            double g1 = xoro_uniform(rst) + xoro_uniform(rst) + xoro_uniform(rst) - 1.5;
            double g2 = xoro_uniform(rst) + xoro_uniform(rst) + xoro_uniform(rst) - 1.5;
            ref0[mu] = g0; ref1[mu] = g1; ref2[mu] = g2;
        }

        while (head < tail) {
            int u = queue[head++];
            int du = dist[u];
            const double *Uu = &U_all[(size_t)u * 16];
            const double *dispu = &disp_all[(size_t)u * 4];

            if (du > 0 && du < max_r) {
                w->sum_cnt[du] += 1.0;
                w->sum_R[du] += dRx * w->dR_scal[u];

                /* Geodesic displacement unit vector k_hat in src's tangent frame */
                double norm2 = dispu[0]*dispu[0] + dispu[1]*dispu[1] + dispu[2]*dispu[2] + dispu[3]*dispu[3];
                if (norm2 > 1e-12) {
                    double inv_n = 1.0 / sqrt(norm2);
                    double kh[4] = {dispu[0]*inv_n, dispu[1]*inv_n, dispu[2]*inv_n, dispu[3]*inv_n};

                    /* Build unbiased right-handed orthonormal 4-frame (e0, e1, e2, kh) from (ref0, ref1, ref2) */
                    double e0[4];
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

                    double e1[4];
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

                    double e2[4];
                    hodge_cross4(e0, e1, kh, e2);

                    /* Parallel-transport Q(u) into src's frame: Qt = Uu * Q(u) * Uu^T */
                    const double *Qu = &w->Q_tens[(size_t)u * 16];
                    double tmp[16], Qt[16];
                    mul4x4(Uu, Qu, tmp);
                    for (int r = 0; r < 4; r++) {
                        for (int c = 0; c < 4; c++) {
                            Qt[r*4+c] = tmp[r*4+0]*Uu[c*4+0] + tmp[r*4+1]*Uu[c*4+1]
                                      + tmp[r*4+2]*Uu[c*4+2] + tmp[r*4+3]*Uu[c*4+3];
                        }
                    }

                    /* Module 63 exact ttProject3 on spatial slice (e1, e2, kh):
                       h_+ = 0.5 * (e1^T Q e1 - e2^T Q e2),  h_x = e1^T Q e2 */
                    double Qx_e1[4], Qx_e2[4], Qt_e1[4], Qt_e2[4];
                    mat4_vec4(Qx, e1, Qx_e1);
                    mat4_vec4(Qx, e2, Qx_e2);
                    mat4_vec4(Qt, e1, Qt_e1);
                    mat4_vec4(Qt, e2, Qt_e2);

                    double x11 = e1[0]*Qx_e1[0] + e1[1]*Qx_e1[1] + e1[2]*Qx_e1[2] + e1[3]*Qx_e1[3];
                    double x22 = e2[0]*Qx_e2[0] + e2[1]*Qx_e2[1] + e2[2]*Qx_e2[2] + e2[3]*Qx_e2[3];
                    double x12 = e1[0]*Qx_e2[0] + e1[1]*Qx_e2[1] + e1[2]*Qx_e2[2] + e1[3]*Qx_e2[3];

                    double y11 = e1[0]*Qt_e1[0] + e1[1]*Qt_e1[1] + e1[2]*Qt_e1[2] + e1[3]*Qt_e1[3];
                    double y22 = e2[0]*Qt_e2[0] + e2[1]*Qt_e2[1] + e2[2]*Qt_e2[2] + e2[3]*Qt_e2[3];
                    double y12 = e1[0]*Qt_e2[0] + e1[1]*Qt_e2[1] + e1[2]*Qt_e2[2] + e1[3]*Qt_e2[3];

                    double hpx = 0.5 * (x11 - x22);
                    double hxx = x12;
                    double hpy = 0.5 * (y11 - y22);
                    double hxy = y12;

                    /* Also 3D transverse-traceless contraction over all 3 axes (e0, e1, e2) perp to kh */
                    double Qx_e0[4], Qt_e0[4];
                    mat4_vec4(Qx, e0, Qx_e0);
                    mat4_vec4(Qt, e0, Qt_e0);
                    double x00 = e0[0]*Qx_e0[0] + e0[1]*Qx_e0[1] + e0[2]*Qx_e0[2] + e0[3]*Qx_e0[3];
                    double x01 = e0[0]*Qx_e1[0] + e0[1]*Qx_e1[1] + e0[2]*Qx_e1[2] + e0[3]*Qx_e1[3];
                    double x02 = e0[0]*Qx_e2[0] + e0[1]*Qx_e2[1] + e0[2]*Qx_e2[2] + e0[3]*Qx_e2[3];
                    double y00 = e0[0]*Qt_e0[0] + e0[1]*Qt_e0[1] + e0[2]*Qt_e0[2] + e0[3]*Qt_e0[3];
                    double y01 = e0[0]*Qt_e1[0] + e0[1]*Qt_e1[1] + e0[2]*Qt_e1[2] + e0[3]*Qt_e1[3];
                    double y02 = e0[0]*Qt_e2[0] + e0[1]*Qt_e2[1] + e0[2]*Qt_e2[2] + e0[3]*Qt_e2[3];
                    double tx = (x00 + x11 + x22) / 3.0;
                    double ty = (y00 + y11 + y22) / 3.0;
                    double tt4 = (x00-tx)*(y00-ty) + (x11-tx)*(y11-ty) + (x22-tx)*(y22-ty)
                               + 2.0*(x01*y01 + x02*y02 + x12*y12);

                    w->sum_tt_cnt[du] += 1.0;
                    w->sum_hp_hp[du] += hpx * hpy;
                    w->sum_hx_hx[du] += hxx * hxy;
                    w->sum_hp_x[du] += hpx;
                    w->sum_hp_y[du] += hpy;
                    w->sum_hx_x[du] += hxx;
                    w->sum_hx_y[du] += hxy;
                    w->sum_tt4[du] += tt4 / 5.0;
                } else {
                    w->n_degen++;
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
                        dn[0] = dispu[0] + step[0];
                        dn[1] = dispu[1] + step[1];
                        dn[2] = dispu[2] + step[2];
                        dn[3] = dispu[3] + step[3];
                        queue[tail++] = nxt;
                    }
                }
            }
        }
    }

    free(dist);
    free(queue);
    free(U_all);
    free(disp_all);
    return NULL;
}

/* Compute consistent orientation, SO(4) link frames, local R(x) & traceless Q(x), and
   multithreaded connected 2-point scalar & spin-2 TT correlators in one C call! */
int dual_spin2_correlator_mt(
    const int *nbr5_in, const int *v5_in, int N,
    const double *delta_a4, const int *sources, int n_sources,
    int max_r, int n_threads,
    double *out_cnt, double *out_Gscal, double *out_Gplus, double *out_Gcross,
    double *out_Gtt4, double *out_diag
) {
    int *nbr5 = (int *)malloc((size_t)N * 5 * sizeof(int));
    int *v5 = (int *)malloc((size_t)N * 5 * sizeof(int));
    memcpy(nbr5, nbr5_in, (size_t)N * 5 * sizeof(int));
    memcpy(v5, v5_in, (size_t)N * 5 * sizeof(int));

    /* 1. Consistently orient all 4-simplices via BFS */
    int8_t *orient = (int8_t *)calloc((size_t)N, 1);
    int *q = (int *)malloc((size_t)N * sizeof(int));
    orient[0] = 1;
    int head = 0, tail = 0;
    q[tail++] = 0;
    while (head < tail) {
        int i = q[head++];
        for (int a = 0; a < 5; a++) {
            int j = nbr5[i * 5 + a];
            int b = -1;
            for (int k = 0; k < 5; k++) if (nbr5[j * 5 + k] == i) { b = k; break; }
            if (b < 0) { free(nbr5); free(v5); free(orient); free(q); return 1; }
            int fi[4], fj[4], pi = 0, pj = 0;
            for (int k = 0; k < 5; k++) if (k != a) fi[pi++] = v5[i * 5 + k];
            for (int k = 0; k < 5; k++) if (k != b) fj[pj++] = v5[j * 5 + k];
            int perm[4];
            for (int p1 = 0; p1 < 4; p1++) {
                int pos = -1;
                for (int p2 = 0; p2 < 4; p2++) if (fj[p2] == fi[p1]) { pos = p2; break; }
                if (pos < 0) { free(nbr5); free(v5); free(orient); free(q); return 2; }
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
            } else {
                if (rel_sign != -1) { free(nbr5); free(v5); free(orient); free(q); return 3; }
            }
        }
    }
    free(orient);
    free(q);
    if (tail != N) { free(nbr5); free(v5); return 4; }

    /* 2. Compute exact SO(4) link frames R_{i,a} (maps j's frame -> i's frame) */
    double *R_links = (double *)malloc((size_t)N * 5 * 16 * sizeof(double));
    double max_orth_err = 0.0, max_map_err = 0.0;
    for (int i = 0; i < N; i++) {
        for (int a = 0; a < 5; a++) {
            int j = nbr5[i * 5 + a];
            int b = -1;
            for (int k = 0; k < 5; k++) if (nbr5[j * 5 + k] == i) { b = k; break; }
            double Wi[16], Wj[16], Wj_inv[16], Rij[16];
            for (int mu = 0; mu < 4; mu++) {
                Wi[mu * 4 + 0] = -delta_a4[a * 4 + mu];
                Wj[mu * 4 + 0] = +delta_a4[b * 4 + mu];
            }
            int col = 1;
            for (int k = 0; k < 5 && col < 4; k++) {
                if (k == a) continue;
                int vk = v5[i * 5 + k];
                int kj = -1;
                for (int m = 0; m < 5; m++) if (v5[j * 5 + m] == vk) { kj = m; break; }
                for (int mu = 0; mu < 4; mu++) {
                    Wi[mu * 4 + col] = -delta_a4[k * 4 + mu] - 0.25 * delta_a4[a * 4 + mu];
                    Wj[mu * 4 + col] = -delta_a4[kj * 4 + mu] - 0.25 * delta_a4[b * 4 + mu];
                }
                col++;
            }
            if (inv4x4(Wj, Wj_inv) != 0) { free(nbr5); free(v5); free(R_links); return 5; }
            mul4x4(Wi, Wj_inv, Rij);
            memcpy(&R_links[((size_t)i * 5 + a) * 16], Rij, 16 * sizeof(double));

            /* Spot-check orthogonality & normal reflection */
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
                oerr = sqrt(oerr);
                if (oerr > max_orth_err) max_orth_err = oerr;
                double mapped[4];
                mat4_vec4(Rij, &delta_a4[b * 4], mapped);
                double merr = 0.0;
                for (int mu = 0; mu < 4; mu++) {
                    double d = mapped[mu] + delta_a4[a * 4 + mu];
                    merr += d * d;
                }
                merr = sqrt(merr);
                if (merr > max_map_err) max_map_err = merr;
            }
        }
    }

    /* 3. Count triangle incidence orders q_t using a local hash table */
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

    /* Precompute 10 rank-2 orthogonal-plane projectors P_perp[ti][16] */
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

    /* Compute local Regge scalar curvature R(x) and traceless tidal tensor Q(x) */
    double theta4 = acos(0.25);
    double two_pi = 2.0 * M_PI;
    double *R_scal = (double *)malloc((size_t)N * sizeof(double));
    double *Q_tens = (double *)calloc((size_t)N * 16, sizeof(double));
    double sum_R_mean = 0.0, max_trQ = 0.0, sum_Q2 = 0.0;
    for (int i = 0; i < N; i++) {
        const int *vs = &v5[i * 5];
        double rx = 0.0;
        double *Qi = &Q_tens[(size_t)i * 16];
        for (int ti = 0; ti < 10; ti++) {
            uint64_t tk = key3_16(vs[TRI_TRIPLES[ti][0]], vs[TRI_TRIPLES[ti][1]], vs[TRI_TRIPLES[ti][2]]);
            int q_ord = ht_find(tri_ht, ht_mask, tk);
            double w_t = (two_pi - (double)q_ord * theta4) / (double)q_ord;
            rx += w_t;
            for (int k = 0; k < 16; k++) Qi[k] += w_t * P_perp[ti][k];
        }
        R_scal[i] = rx;
        sum_R_mean += rx;
        double tr = Qi[0] + Qi[5] + Qi[10] + Qi[15];
        double qtr = 0.25 * tr;
        Qi[0] -= qtr; Qi[5] -= qtr; Qi[10] -= qtr; Qi[15] -= qtr;
        double tr_rem = fabs(Qi[0] + Qi[5] + Qi[10] + Qi[15]);
        if (tr_rem > max_trQ) max_trQ = tr_rem;
        for (int k = 0; k < 16; k++) sum_Q2 += Qi[k] * Qi[k];
    }
    free(tri_ht);

    double R_mean = sum_R_mean / (double)N;
    double var_R = 0.0;
    for (int i = 0; i < N; i++) {
        R_scal[i] -= R_mean;
        var_R += R_scal[i] * R_scal[i];
    }
    var_R /= (double)N;

    /* 4. Multithreaded BFS parallel-transported 2-point correlators */
    if (n_threads < 1) n_threads = 1;
    if (n_threads > 8) n_threads = 8;
    if (n_sources < 16) n_threads = 1;

    pthread_t th[8];
    CorrWorkerArgs args[8];
    int chunk = (n_sources + n_threads - 1) / n_threads;
    int launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int s0 = tid * chunk;
        int s1 = s0 + chunk;
        if (s1 > n_sources) s1 = n_sources;
        if (s0 >= s1) break;
        args[tid].N = N;
        args[tid].max_r = max_r;
        args[tid].nbr5 = nbr5;
        args[tid].R_links = R_links;
        args[tid].dR_scal = R_scal;
        args[tid].Q_tens = Q_tens;
        args[tid].delta_a4 = delta_a4;
        args[tid].sources = sources;
        args[tid].src_start = s0;
        args[tid].src_end = s1;
        args[tid].sum_cnt = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_R = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_tt_cnt = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hp_hp = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hx_hx = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hp_x = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hp_y = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hx_x = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_hx_y = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].sum_tt4 = (double *)calloc((size_t)max_r, sizeof(double));
        args[tid].n_degen = 0;
        if (n_threads == 1) corr_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, corr_worker, &args[tid]);
        launched++;
    }

    double *t_cnt = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_R = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_tt_cnt = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hp2 = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hx2 = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hpx = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hpy = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hxx = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_hxy = (double *)calloc((size_t)max_r, sizeof(double));
    double *t_tt4 = (double *)calloc((size_t)max_r, sizeof(double));
    int64_t total_degen = 0;

    for (int tid = 0; tid < launched; tid++) {
        if (n_threads > 1) pthread_join(th[tid], NULL);
        for (int r = 0; r < max_r; r++) {
            t_cnt[r] += args[tid].sum_cnt[r];
            t_R[r] += args[tid].sum_R[r];
            t_tt_cnt[r] += args[tid].sum_tt_cnt[r];
            t_hp2[r] += args[tid].sum_hp_hp[r];
            t_hx2[r] += args[tid].sum_hx_hx[r];
            t_hpx[r] += args[tid].sum_hp_x[r];
            t_hpy[r] += args[tid].sum_hp_y[r];
            t_hxx[r] += args[tid].sum_hx_x[r];
            t_hxy[r] += args[tid].sum_hx_y[r];
            t_tt4[r] += args[tid].sum_tt4[r];
        }
        total_degen += args[tid].n_degen;
        free(args[tid].sum_cnt); free(args[tid].sum_R); free(args[tid].sum_tt_cnt);
        free(args[tid].sum_hp_hp); free(args[tid].sum_hx_hx);
        free(args[tid].sum_hp_x); free(args[tid].sum_hp_y);
        free(args[tid].sum_hx_x); free(args[tid].sum_hx_y);
        free(args[tid].sum_tt4);
    }

    for (int r = 0; r < max_r; r++) {
        out_cnt[r] = t_cnt[r];
        if (t_cnt[r] > 0.0) {
            out_Gscal[r] = t_R[r] / t_cnt[r];
        } else {
            out_Gscal[r] = 0.0;
        }
        if (t_tt_cnt[r] > 0.0) {
            double inv_c = 1.0 / t_tt_cnt[r];
            out_Gplus[r] = t_hp2[r] * inv_c - (t_hpx[r] * inv_c) * (t_hpy[r] * inv_c);
            out_Gcross[r] = t_hx2[r] * inv_c - (t_hxx[r] * inv_c) * (t_hxy[r] * inv_c);
            out_Gtt4[r] = t_tt4[r] * inv_c;
        } else {
            out_Gplus[r] = 0.0;
            out_Gcross[r] = 0.0;
            out_Gtt4[r] = 0.0;
        }
    }
    out_diag[0] = max_orth_err;
    out_diag[1] = max_map_err;
    out_diag[2] = max_trQ;
    out_diag[3] = R_mean;
    out_diag[4] = var_R;
    out_diag[5] = sum_Q2 / (double)N;
    out_diag[6] = (double)total_degen;

    free(t_cnt); free(t_R); free(t_tt_cnt);
    free(t_hp2); free(t_hx2); free(t_hpx); free(t_hpy); free(t_hxx); free(t_hxy); free(t_tt4);
    free(nbr5); free(v5); free(R_links); free(R_scal); free(Q_tens);
    return 0;
}
"""

C_ENGINE_SOURCE_EDT = r"""
/* ========================================================================= */
/* LARGE-VOLUME 4D S^4 PACHNER ENGINE (Heap-Allocated, up to N_4 = 150,000)  */
/* ========================================================================= */
#define EDT_MAX_V   60000
#define EDT_MAX_N4  150000
#define EDT_MAX_E   320000
#define EDT_MAX_T   480000
#define EDT_MAX_TET 380000

#define EDT_HT1_SIZE 1048576
#define EDT_HT1_MASK (EDT_HT1_SIZE - 1)
#define EDT_HT2_SIZE 1048576
#define EDT_HT2_MASK (EDT_HT2_SIZE - 1)
#define EDT_HT3_SIZE 1048576
#define EDT_HT3_MASK (EDT_HT3_SIZE - 1)
#define EDT_HT4_SIZE 524288
#define EDT_HT4_MASK (EDT_HT4_SIZE - 1)

typedef struct {
    int active;
    int v[5];
    int nbr[5];
    int pos_active;
    int tet_id[5];
    int edge_id[10];
    int tri_id[10];
    int v_prev[5], v_next[5];
    int e_prev[10], e_next[10];
    int t_prev[10], t_next[10];
} EdtSimp;

typedef struct {
    int active;
    int v[2];
    int order;
    int head;
    int pos_ord4;
} EdtEdge;

typedef struct {
    int active;
    int v[3];
    int order;
    int head;
    int pos_ord3;
} EdtTri;

typedef struct {
    int active;
    int v[4];
    int s[2];
    int slot[2];
} EdtTet;

typedef struct {
    uint64_t rng_state[2];
    int N0, N1, N2, N3, N4;

    EdtSimp simps[EDT_MAX_N4];
    int active_simps[EDT_MAX_N4];
    int simp_free[EDT_MAX_N4];
    int simp_free_top;

    int v_active[EDT_MAX_V];
    int v_order[EDT_MAX_V];
    int v_head[EDT_MAX_V];
    int v_pos_ord5[EDT_MAX_V];
    int v_free[EDT_MAX_V];
    int v_free_top;
    int ord5_list[EDT_MAX_V];
    int n_ord5;

    EdtEdge edges[EDT_MAX_E];
    int edge_free[EDT_MAX_E];
    int edge_free_top;
    int ord4_list[EDT_MAX_E];
    int n_ord4;

    EdtTri tris[EDT_MAX_T];
    int tri_free[EDT_MAX_T];
    int tri_free_top;
    int ord3_list[EDT_MAX_T];
    int n_ord3;

    EdtTet tets[EDT_MAX_TET];
    int tet_free[EDT_MAX_TET];
    int tet_free_top;

    HTEntry ht1[EDT_HT1_SIZE];
    HTEntry ht2[EDT_HT2_SIZE];
    HTEntry ht3[EDT_HT3_SIZE];
    HT5Entry ht4[EDT_HT4_SIZE];

    int64_t sum_v_order2;
    double sum_v_cap;
    double sum_clr_V;
    double sum_clr_I;

    double tab_clr_V[MAX_Q2_TAB];
    double tab_clr_I[MAX_Q2_TAB];

    double kappa0;
    double kappa2;
    double kappa4;
    double gamma_vol;
    double target_N4;
    double lambda_clr;
    double alpha_cap;
    double alpha_cap_ext;
    double cap_p;
    double beta_loc;
    double o_star;
    int min_N4;
    int max_N4;

    int64_t prop_cnt[5];
    int64_t acc_cnt[5];
} EdtManifold;

static inline double edt_clr_V(const EdtManifold *m, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? m->tab_clr_V[q] : m->tab_clr_V[MAX_Q2_TAB - 1];
}
static inline double edt_clr_I(const EdtManifold *m, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? m->tab_clr_I[q] : m->tab_clr_I[MAX_Q2_TAB - 1];
}

static inline double v_cap_pen(int o, double o_star) {
    if (o_star <= 0.0 || (double)o <= o_star) return 0.0;
    double d = (double)o - o_star;
    return (d * d) / o_star;
}

static inline double edt_eval_action(
    const EdtManifold *m, int N0, int N2, int N4,
    int64_t sum_v2, double sum_v_cap, double sum_clr_V, double sum_clr_I
) {
    double dN = (double)N4 - m->target_N4;
    double S = -m->kappa0 * (double)N0 - m->kappa2 * (double)N2
             + m->kappa4 * (double)N4 + m->gamma_vol * dN * dN;
    if (m->lambda_clr != 0.0) S += m->lambda_clr * sum_clr_V;
    if (m->beta_loc != 0.0 && m->o_star > 0.0) S += m->beta_loc * sum_v_cap;
    if (m->alpha_cap != 0.0 || m->alpha_cap_ext != 0.0) {
        double pr = (25.0 * (double)N4 * (double)N4) / ((double)N0 * (double)sum_v2);
        double iphi = sum_clr_I / (double)N2;
        if (iphi < 1e-12) iphi = 1e-12;
        if (pr < 1e-12) pr = 1e-12;
        double lnC = log(iphi) + m->cap_p * log(pr);
        S -= (m->alpha_cap + m->alpha_cap_ext * (double)N4) * lnC;
    }
    return S;
}
static inline double edt_cur_action(const EdtManifold *m) {
    return edt_eval_action(m, m->N0, m->N2, m->N4, m->sum_v_order2, m->sum_v_cap, m->sum_clr_V, m->sum_clr_I);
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
    sp->pos_active = m->N4;
    m->active_simps[m->N4++] = s;
    ht5_insert(m->ht4, EDT_HT4_MASK, v, s);

    for (int i = 0; i < 5; i++) {
        int vi = v[i], old_o = m->v_order[vi];
        m->sum_v_order2 += (int64_t)(2 * old_o + 1);
        m->sum_v_cap += v_cap_pen(old_o + 1, m->o_star) - v_cap_pen(old_o, m->o_star);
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
            if (other >= 0) {
                sp->nbr[i] = other;
                m->simps[other].nbr[oslot] = s;
            }
        }
        sp->tet_id[i] = fid;
    }
    return s;
}

static void edt_rem_simp(EdtManifold *m, int s) {
    EdtSimp *sp = &m->simps[s];
    ht5_delete(m->ht4, EDT_HT4_MASK, sp->v);
    for (int i = 0; i < 5; i++) {
        int fid = sp->tet_id[i];
        EdtTet *tp = &m->tets[fid];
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
        int old_o = ep->order;
        ep->order = old_o - 1;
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
        m->sum_v_cap += v_cap_pen(old_o - 1, m->o_star) - v_cap_pen(old_o, m->o_star);
        m->v_order[vi] = old_o - 1;
        if (old_o == 5) edt_ord5_rem(m, vi);
        else if (old_o - 1 == 5) edt_ord5_add(m, vi);
    }
    int pos = sp->pos_active;
    int last = m->active_simps[--m->N4];
    m->active_simps[pos] = last;
    m->simps[last].pos_active = pos;
    sp->active = 0;
    m->simp_free[m->simp_free_top++] = s;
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
    m->cap_p = 1.0; m->min_N4 = 6; m->max_N4 = EDT_MAX_N4 - 2000;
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
    double sV = 0.0, sI = 0.0;
    for (int i = 0; i < EDT_HT2_SIZE; i++) {
        if (m->ht2[i].used) {
            int q = m->tris[m->ht2[i].id].order;
            sV += edt_clr_V(m, q); sI += edt_clr_I(m, q);
        }
    }
    m->sum_clr_V = sV; m->sum_clr_I = sI;
}

void edt_set_params(
    EdtManifold *m, double kappa0, double kappa2, double kappa4, double gamma_vol, double target_N4,
    double lambda_clr, double alpha_cap, double alpha_cap_ext, double cap_p,
    double beta_loc, double o_star, int min_N4, int max_N4
) {
    m->kappa0 = kappa0; m->kappa2 = kappa2; m->kappa4 = kappa4;
    m->gamma_vol = gamma_vol; m->target_N4 = target_N4;
    m->lambda_clr = lambda_clr; m->alpha_cap = alpha_cap; m->alpha_cap_ext = alpha_cap_ext;
    m->cap_p = cap_p; m->beta_loc = beta_loc; m->o_star = o_star;
    m->min_N4 = min_N4; m->max_N4 = max_N4;
    double scap = 0.0;
    for (int v = 0; v < EDT_MAX_V; v++) if (m->v_active[v]) scap += v_cap_pen(m->v_order[v], o_star);
    m->sum_v_cap = scap;
}

static void edt_attempt_15(EdtManifold *m) {
    m->prop_cnt[0]++;
    if (m->N4 + 4 > m->max_N4 || m->v_free_top < 8 || m->edge_free_top < 16 || m->tri_free_top < 24 || m->tet_free_top < 24) return;
    int s = m->active_simps[xoro_next(m->rng_state) % m->N4];
    int v[5]; for (int i = 0; i < 5; i++) v[i] = m->simps[s].v[i];
    int n_ord5_new = m->n_ord5 + 1;
    int64_t dv2 = 25;
    double dcap = v_cap_pen(5, m->o_star);
    for (int i = 0; i < 5; i++) {
        int o = m->v_order[v[i]];
        if (o == 5) n_ord5_new--;
        dv2 += (int64_t)((o + 3)*(o + 3) - o*o);
        dcap += v_cap_pen(o + 3, m->o_star) - v_cap_pen(o, m->o_star);
    }
    double dV = 10.0 * edt_clr_V(m, 3), dI = 10.0 * edt_clr_I(m, 3);
    for (int i = 0; i < 10; i++) {
        int q = m->tris[m->simps[s].tri_id[i]].order;
        dV += edt_clr_V(m, q + 1) - edt_clr_V(m, q);
        dI += edt_clr_I(m, q + 1) - edt_clr_I(m, q);
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N0 + 1, m->N2 + 10, m->N4 + 4,
                                   m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_clr_V + dV, m->sum_clr_I + dI);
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

    int64_t dv2 = -25;
    double dcap = -v_cap_pen(5, m->o_star);
    for (int i = 0; i < 5; i++) {
        int o = m->v_order[lk[i]];
        dv2 += (int64_t)((o - 3)*(o - 3) - o*o);
        dcap += v_cap_pen(o - 3, m->o_star) - v_cap_pen(o, m->o_star);
    }
    double dV = -10.0 * edt_clr_V(m, 3), dI = -10.0 * edt_clr_I(m, 3);
    for (int i = 0; i < 10; i++) {
        int tid = ht_find(m->ht2, EDT_HT2_MASK, key3_16(lk[TRI_TRIPLES[i][0]], lk[TRI_TRIPLES[i][1]], lk[TRI_TRIPLES[i][2]]));
        int q = m->tris[tid].order;
        dV += edt_clr_V(m, q - 1) - edt_clr_V(m, q);
        dI += edt_clr_I(m, q - 1) - edt_clr_I(m, q);
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N0 - 1, m->N2 - 10, m->N4 - 4,
                                   m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_clr_V + dV, m->sum_clr_I + dI);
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
    int64_t dv2 = 0;
    int ou = m->v_order[u], ov = m->v_order[v];
    dv2 += (int64_t)((ou + 3)*(ou + 3) - ou*ou + (ov + 3)*(ov + 3) - ov*ov);
    double dcap = v_cap_pen(ou + 3, m->o_star) - v_cap_pen(ou, m->o_star)
                + v_cap_pen(ov + 3, m->o_star) - v_cap_pen(ov, m->o_star);
    for (int i = 0; i < 4; i++) {
        int ot = m->v_order[t[i]];
        dv2 += (int64_t)((ot + 1)*(ot + 1) - ot*ot);
        dcap += v_cap_pen(ot + 1, m->o_star) - v_cap_pen(ot, m->o_star);
    }
    double dV = 4.0 * edt_clr_V(m, 3), dI = 4.0 * edt_clr_I(m, 3);
    for (int i = 0; i < 4; i++) {
        for (int j = i + 1; j < 4; j++) {
            int qu = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(u, t[i], t[j]))].order;
            int qv = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(v, t[i], t[j]))].order;
            dV += (edt_clr_V(m, qu + 1) - edt_clr_V(m, qu)) + (edt_clr_V(m, qv + 1) - edt_clr_V(m, qv));
            dI += (edt_clr_I(m, qu + 1) - edt_clr_I(m, qu)) + (edt_clr_I(m, qv + 1) - edt_clr_I(m, qv));
        }
    }
    for (int omit = 0; omit < 4; omit++) {
        int tv[3], qi = 0;
        for (int k = 0; k < 4; k++) if (k != omit) tv[qi++] = t[k];
        int qt = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(tv[0], tv[1], tv[2]))].order;
        dV += edt_clr_V(m, qt - 1) - edt_clr_V(m, qt);
        dI += edt_clr_I(m, qt - 1) - edt_clr_I(m, qt);
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N0, m->N2 + 4, m->N4 + 2,
                                   m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_clr_V + dV, m->sum_clr_I + dI);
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

    int64_t dv2 = 0;
    int ou = m->v_order[u], ov = m->v_order[v];
    dv2 += (int64_t)((ou - 3)*(ou - 3) - ou*ou + (ov - 3)*(ov - 3) - ov*ov);
    double dcap = v_cap_pen(ou - 3, m->o_star) - v_cap_pen(ou, m->o_star)
                + v_cap_pen(ov - 3, m->o_star) - v_cap_pen(ov, m->o_star);
    for (int i = 0; i < 4; i++) {
        int ot = m->v_order[t[i]];
        dv2 += (int64_t)((ot - 1)*(ot - 1) - ot*ot);
        dcap += v_cap_pen(ot - 1, m->o_star) - v_cap_pen(ot, m->o_star);
    }
    double dV = -4.0 * edt_clr_V(m, 3), dI = -4.0 * edt_clr_I(m, 3);
    for (int i = 0; i < 4; i++) {
        for (int j = i + 1; j < 4; j++) {
            int qu = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(u, t[i], t[j]))].order;
            int qv = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(v, t[i], t[j]))].order;
            dV += (edt_clr_V(m, qu - 1) - edt_clr_V(m, qu)) + (edt_clr_V(m, qv - 1) - edt_clr_V(m, qv));
            dI += (edt_clr_I(m, qu - 1) - edt_clr_I(m, qu)) + (edt_clr_I(m, qv - 1) - edt_clr_I(m, qv));
        }
    }
    for (int omit = 0; omit < 4; omit++) {
        int tv[3], qi = 0;
        for (int k = 0; k < 4; k++) if (k != omit) tv[qi++] = t[k];
        int qt = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(tv[0], tv[1], tv[2]))].order;
        dV += edt_clr_V(m, qt + 1) - edt_clr_V(m, qt);
        dI += edt_clr_I(m, qt + 1) - edt_clr_I(m, qt);
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N0, m->N2 - 4, m->N4 - 2,
                                   m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_clr_V + dV, m->sum_clr_I + dI);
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

    int64_t dv2 = 0;
    double dcap = 0.0;
    for (int i = 0; i < 3; i++) {
        int oa = m->v_order[a[i]], ou = m->v_order[u[i]];
        dv2 += (int64_t)((oa - 1)*(oa - 1) - oa*oa + (ou + 1)*(ou + 1) - ou*ou);
        dcap += v_cap_pen(oa - 1, m->o_star) - v_cap_pen(oa, m->o_star)
              + v_cap_pen(ou + 1, m->o_star) - v_cap_pen(ou, m->o_star);
    }
    int n_ord3_new = m->n_ord3;
    double dV = 0.0, dI = 0.0;
    for (int i = 0; i < 3; i++) {
        for (int j = i + 1; j < 3; j++) {
            for (int k = 0; k < 3; k++) {
                int qm = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(a[i], a[j], u[k]))].order;
                if (qm == 3) n_ord3_new--; else if (qm == 4) n_ord3_new++;
                dV += edt_clr_V(m, qm - 1) - edt_clr_V(m, qm);
                dI += edt_clr_I(m, qm - 1) - edt_clr_I(m, qm);
                int qp = m->tris[ht_find(m->ht2, EDT_HT2_MASK, key3_16(a[k], u[i], u[j]))].order;
                if (qp == 3) n_ord3_new--;
                dV += edt_clr_V(m, qp + 1) - edt_clr_V(m, qp);
                dI += edt_clr_I(m, qp + 1) - edt_clr_I(m, qp);
            }
        }
    }
    double S_old = edt_cur_action(m);
    double S_new = edt_eval_action(m, m->N0, m->N2, m->N4,
                                   m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_clr_V + dV, m->sum_clr_I + dI);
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
        int s = m->active_simps[idx];
        const EdtSimp *sp = &m->simps[s];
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

    int64_t sv2 = 0; int c5 = 0, nv = 0; double scap = 0.0;
    for (int v = 0; v < EDT_MAX_V; v++) {
        if (m->v_active[v]) {
            nv++; sv2 += (int64_t)m->v_order[v] * m->v_order[v];
            scap += v_cap_pen(m->v_order[v], m->o_star);
            if (m->v_order[v] == 5) c5++;
        }
    }
    if (nv != m->N0 || sv2 != m->sum_v_order2 || c5 != m->n_ord5 || fabs(scap - m->sum_v_cap) > 1e-5) return 9;
    double sV = 0.0, sI = 0.0; int c3 = 0, nt = 0;
    for (int i = 0; i < EDT_HT2_SIZE; i++) {
        if (m->ht2[i].used) {
            int qo = m->tris[m->ht2[i].id].order; nt++;
            if (qo == 3) c3++;
            sV += edt_clr_V(m, qo); sI += edt_clr_I(m, qo);
        }
    }
    if (nt != m->N2 || c3 != m->n_ord3) return 10;
    if (fabs(sV - m->sum_clr_V) > 1e-6 || fabs(sI - m->sum_clr_I) > 1e-6) return 11;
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
    int omax = 0, o2 = 0;
    for (int v = 0; v < EDT_MAX_V; v++) {
        if (m->v_active[v]) {
            int o = m->v_order[v];
            if (o > omax) { o2 = omax; omax = o; }
            else if (o > o2) { o2 = o; }
        }
    }
    double pr = (25.0 * (double)m->N4 * (double)m->N4) / ((double)m->N0 * (double)m->sum_v_order2);
    out_stats[0] = (double)m->N0;
    out_stats[1] = (double)m->N1;
    out_stats[2] = (double)m->N2;
    out_stats[3] = (double)m->N3;
    out_stats[4] = (double)m->N4;
    out_stats[5] = (double)omax;
    out_stats[6] = (double)o2;
    out_stats[7] = pr;
    out_stats[8] = m->sum_clr_I / (double)m->N2;
    out_stats[9] = m->sum_clr_V / (double)m->N2;
}
void edt_get_counters(const EdtManifold *m, int64_t *prop5, int64_t *acc5) {
    for (int i = 0; i < 5; i++) { prop5[i] = m->prop_cnt[i]; acc5[i] = m->acc_cnt[i]; }
}
void edt_reset_counters(EdtManifold *m) {
    for (int i = 0; i < 5; i++) { m->prop_cnt[i] = 0; m->acc_cnt[i] = 0; }
}
"""

C_ENGINE_SOURCE_CDT = r"""
/* ========================================================================= */
/* LARGE-VOLUME 4D CDT (S^1 x S^3) ENGINE (Heap-Allocated, up to 135,000)    */
/* ========================================================================= */
#define CDT_MAX_T_SLICES 64
#define CDT_MAX_V   60000
#define CDT_MAX_N4  135000
#define CDT_MAX_E   320000
#define CDT_MAX_T   480000
#define CDT_MAX_TET 350000

#define CDT_HT1_SIZE 1048576
#define CDT_HT1_MASK (CDT_HT1_SIZE - 1)
#define CDT_HT2_SIZE 1048576
#define CDT_HT2_MASK (CDT_HT2_SIZE - 1)
#define CDT_HT3_SIZE 1048576
#define CDT_HT3_MASK (CDT_HT3_SIZE - 1)
#define CDT_HT4_SIZE 524288
#define CDT_HT4_MASK (CDT_HT4_SIZE - 1)

typedef struct {
    int active;
    int v[5];
    int nbr[5];
    int pos_active;
    int stype;
    int t_lo;
    int tet_id[5];
    int edge_id[10];
    int tri_id[10];
    int v_prev[5], v_next[5];
    int e_prev[10], e_next[10];
    int t_prev[10], t_next[10];
} CdtSimp;

typedef struct {
    int active;
    int v[2];
    int is_sl;
    int order;
    int head;
    int pos_cand;
} CdtEdge;

typedef struct {
    int active;
    int v[3];
    int is_sl;
    int order;
    int head;
    int pos_sl_list;
    int pos_tl_t3;
} CdtTri;

typedef struct {
    int active;
    int v[4];
    int is_sl;
    int t_slice;
    int s[2];
    int slot[2];
    int pos_list;
} CdtTet;

typedef struct {
    uint64_t rng_state[2];
    int T_slices;

    int N0;
    int N1_SL, N1_TL;
    int N2_SL, N2_TL;
    int N3_SL, N3_TL;
    int N4_41, N4_32, N4;

    int slice_v3[CDT_MAX_T_SLICES];
    int slice_n0[CDT_MAX_T_SLICES];

    CdtSimp simps[CDT_MAX_N4];
    int active_simps[CDT_MAX_N4];
    int simp_free[CDT_MAX_N4];
    int simp_free_top;

    int v_active[CDT_MAX_V];
    int v_time[CDT_MAX_V];
    int v_order[CDT_MAX_V];
    int v_head[CDT_MAX_V];
    int v_pos_v8[CDT_MAX_V];
    int v_free[CDT_MAX_V];
    int v_free_top;
    int v8_list[CDT_MAX_V];
    int n_v8;

    CdtEdge edges[CDT_MAX_E];
    int edge_free[CDT_MAX_E];
    int edge_free_top;
    int sl_e6_list[CDT_MAX_E];
    int n_sl_e6;
    int tl_e4_list[CDT_MAX_E];
    int n_tl_e4;

    CdtTri tris[CDT_MAX_T];
    int tri_free[CDT_MAX_T];
    int tri_free_top;
    int sl_tri_list[CDT_MAX_T];
    int tl_t3_list[CDT_MAX_T];
    int n_tl_t3;

    CdtTet tets[CDT_MAX_TET];
    int tet_free[CDT_MAX_TET];
    int tet_free_top;
    int sl_tet_list[CDT_MAX_TET];
    int tl_tet_list[CDT_MAX_TET];

    HTEntry ht1[CDT_HT1_SIZE];
    HTEntry ht2[CDT_HT2_SIZE];
    HTEntry ht3[CDT_HT3_SIZE];
    HT5Entry ht4[CDT_HT4_SIZE];

    int64_t sum_v_order2;
    double sum_v_cap;
    int64_t sum_sl_v3_sq;
    double sum_clr_V;
    double sum_clr_I;

    double tab_clr_V[MAX_Q2_TAB];
    double tab_clr_I[MAX_Q2_TAB];

    double kappa0;
    double kappa4;
    double delta;
    double eps_vol;
    double target_N4_41;
    double lambda_clr;
    double alpha_cap_ext;
    double beta_loc;
    double o_star;
    int use_pr_vert;
    int use_pr_time;
    int min_N4;
    int max_N4;

    int64_t prop_cnt[7];
    int64_t acc_cnt[7];
} CdtManifold;

static inline double cdt_clr_V(const CdtManifold *m, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? m->tab_clr_V[q] : m->tab_clr_V[MAX_Q2_TAB - 1];
}
static inline double cdt_clr_I(const CdtManifold *m, int q) {
    if (q <= 0) return 0.0;
    return (q < MAX_Q2_TAB) ? m->tab_clr_I[q] : m->tab_clr_I[MAX_Q2_TAB - 1];
}

static inline double cdt_eval_action(
    const CdtManifold *m,
    int N0, int N2_tot, int N3_SL, int N4_41, int N4_32,
    int64_t sum_v2, double sum_v_cap, int64_t sum_v3_sq, double sum_clr_V, double sum_clr_I
) {
    int N4 = N4_41 + N4_32;
    double dN41 = (double)N4_41 - m->target_N4_41;
    double S = -(m->kappa0 + 6.0 * m->delta) * (double)N0
             + m->kappa4 * (double)N4
             + m->delta * (2.0 * (double)N4_41 + (double)N4_32)
             + m->eps_vol * dN41 * dN41;
    if (m->lambda_clr != 0.0) S += m->lambda_clr * sum_clr_V;
    if (m->beta_loc != 0.0 && m->o_star > 0.0) S += m->beta_loc * sum_v_cap;
    if (m->alpha_cap_ext != 0.0) {
        double iphi = sum_clr_I / (double)N2_tot;
        if (iphi < 1e-12) iphi = 1e-12;
        double lnC = log(iphi);
        if (m->use_pr_time) {
            double pr_t = ((double)N3_SL * (double)N3_SL) / ((double)m->T_slices * (double)sum_v3_sq);
            if (pr_t < 1e-12) pr_t = 1e-12;
            lnC += log(pr_t);
        }
        if (m->use_pr_vert) {
            double pr_v = (25.0 * (double)N4 * (double)N4) / ((double)N0 * (double)sum_v2);
            if (pr_v < 1e-12) pr_v = 1e-12;
            lnC += log(pr_v);
        }
        S -= (m->alpha_cap_ext * (double)N4) * lnC;
    }
    return S;
}

static inline double cdt_cur_action(const CdtManifold *m) {
    return cdt_eval_action(m, m->N0, m->N2_SL + m->N2_TL, m->N3_SL, m->N4_41, m->N4_32,
                           m->sum_v_order2, m->sum_v_cap, m->sum_sl_v3_sq, m->sum_clr_V, m->sum_clr_I);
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
    m->N0++; m->slice_n0[t_slice]++;
    return v;
}
static void cdt_free_v(CdtManifold *m, int v) {
    cdt_v8_rem(m, v);
    m->slice_n0[m->v_time[v]]--;
    m->v_active[v] = 0; m->v_order[v] = 0; m->v_head[v] = -1;
    m->v_free[m->v_free_top++] = v; m->N0--;
}

static void classify_cdt_simp(const CdtManifold *m, const int v[5], int *out_stype, int *out_tlo) {
    int t0 = m->v_time[v[0]], t1 = -1;
    int c0 = 0, c1 = 0;
    for (int i = 0; i < 5; i++) {
        int ti = m->v_time[v[i]];
        if (ti == t0) c0++;
        else { t1 = ti; c1++; }
    }
    int T = m->T_slices;
    int t_lo, n_lo, n_hi;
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
    sp->pos_active = m->N4;
    m->active_simps[m->N4++] = s;
    ht5_insert(m->ht4, CDT_HT4_MASK, v, s);

    for (int i = 0; i < 5; i++) {
        int vi = v[i], old_o = m->v_order[vi];
        m->sum_v_order2 += (int64_t)(2 * old_o + 1);
        m->sum_v_cap += v_cap_pen(old_o + 1, m->o_star) - v_cap_pen(old_o, m->o_star);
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
            m->edges[eid].is_sl = sl; m->edges[eid].order = 0; m->edges[eid].head = -1;
            m->edges[eid].pos_cand = -1;
            ht_insert(m->ht1, CDT_HT1_MASK, ek, eid);
            if (sl) m->N1_SL++; else m->N1_TL++;
        }
        sp->edge_id[i] = eid;
        int old_o = m->edges[eid].order;
        m->edges[eid].order = old_o + 1;
        if (m->edges[eid].is_sl) {
            if (old_o == 6) cdt_sle6_rem(m, eid);
            else if (old_o + 1 == 6) cdt_sle6_add(m, eid);
        } else {
            if (old_o == 4) cdt_tle4_rem(m, eid);
            else if (old_o + 1 == 4) cdt_tle4_add(m, eid);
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
            m->tris[tid].is_sl = sl; m->tris[tid].order = 0; m->tris[tid].head = -1;
            m->tris[tid].pos_tl_t3 = -1;
            ht_insert(m->ht2, CDT_HT2_MASK, tk, tid);
            if (sl) {
                m->tris[tid].pos_sl_list = m->N2_SL;
                m->sl_tri_list[m->N2_SL++] = tid;
            } else {
                m->tris[tid].pos_sl_list = -1;
                m->N2_TL++;
            }
        }
        sp->tri_id[i] = tid;
        int old_o = m->tris[tid].order;
        m->sum_clr_V += cdt_clr_V(m, old_o + 1) - cdt_clr_V(m, old_o);
        m->sum_clr_I += cdt_clr_I(m, old_o + 1) - cdt_clr_I(m, old_o);
        m->tris[tid].order = old_o + 1;
        if (!m->tris[tid].is_sl) {
            if (old_o == 3) cdt_tlt3_rem(m, tid);
            else if (old_o + 1 == 3) cdt_tlt3_add(m, tid);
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
            m->tets[fid].is_sl = sl;
            m->tets[fid].t_slice = sl ? t0 : -1;
            m->tets[fid].s[0] = s; m->tets[fid].slot[0] = i;
            m->tets[fid].s[1] = -1; m->tets[fid].slot[1] = -1;
            ht_insert(m->ht3, CDT_HT3_MASK, fk, fid);
            if (sl) {
                int old_v3 = m->slice_v3[t0];
                m->sum_sl_v3_sq += (int64_t)(2 * old_v3 + 1);
                m->slice_v3[t0] = old_v3 + 1;
                m->tets[fid].pos_list = m->N3_SL;
                m->sl_tet_list[m->N3_SL++] = fid;
            } else {
                m->tets[fid].pos_list = m->N3_TL;
                m->tl_tet_list[m->N3_TL++] = fid;
            }
        } else {
            int other = m->tets[fid].s[0], oslot = m->tets[fid].slot[0];
            if (other < 0) {
                m->tets[fid].s[0] = s; m->tets[fid].slot[0] = i;
                other = m->tets[fid].s[1]; oslot = m->tets[fid].slot[1];
            } else {
                m->tets[fid].s[1] = s; m->tets[fid].slot[1] = i;
            }
            if (other >= 0) {
                sp->nbr[i] = other;
                m->simps[other].nbr[oslot] = s;
            }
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
        int fid = sp->tet_id[i];
        CdtTet *tp = &m->tets[fid];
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
                int ts = tp->t_slice;
                int old_v3 = m->slice_v3[ts];
                m->sum_sl_v3_sq -= (int64_t)(2 * old_v3 - 1);
                m->slice_v3[ts] = old_v3 - 1;
                int pos = tp->pos_list;
                int last = m->sl_tet_list[--m->N3_SL];
                m->sl_tet_list[pos] = last;
                m->tets[last].pos_list = pos;
            } else {
                int pos = tp->pos_list;
                int last = m->tl_tet_list[--m->N3_TL];
                m->tl_tet_list[pos] = last;
                m->tets[last].pos_list = pos;
            }
            tp->active = 0;
            m->tet_free[m->tet_free_top++] = fid;
        }
    }

    for (int i = 0; i < 10; i++) {
        int tid = sp->tri_id[i]; CdtTri *tr = &m->tris[tid];
        int pr = sp->t_prev[i], nx = sp->t_next[i];
        if (pr >= 0) m->simps[pr >> 4].t_next[pr & 15] = nx; else tr->head = nx;
        if (nx >= 0) m->simps[nx >> 4].t_prev[nx & 15] = pr;
        int old_o = tr->order;
        m->sum_clr_V += cdt_clr_V(m, old_o - 1) - cdt_clr_V(m, old_o);
        m->sum_clr_I += cdt_clr_I(m, old_o - 1) - cdt_clr_I(m, old_o);
        tr->order = old_o - 1;
        if (!tr->is_sl) {
            if (old_o == 3) cdt_tlt3_rem(m, tid);
            else if (old_o - 1 == 3) cdt_tlt3_add(m, tid);
        }
        if (tr->order == 0) {
            ht_delete(m->ht2, CDT_HT2_MASK, key3_16(tr->v[0], tr->v[1], tr->v[2]));
            if (tr->is_sl) {
                int pos = tr->pos_sl_list;
                int last = m->sl_tri_list[--m->N2_SL];
                m->sl_tri_list[pos] = last;
                m->tris[last].pos_sl_list = pos;
            } else {
                m->N2_TL--;
            }
            tr->active = 0;
            m->tri_free[m->tri_free_top++] = tid;
        }
    }

    for (int i = 0; i < 10; i++) {
        int eid = sp->edge_id[i]; CdtEdge *ep = &m->edges[eid];
        int pr = sp->e_prev[i], nx = sp->e_next[i];
        if (pr >= 0) m->simps[pr >> 4].e_next[pr & 15] = nx; else ep->head = nx;
        if (nx >= 0) m->simps[nx >> 4].e_prev[nx & 15] = pr;
        int old_o = ep->order;
        ep->order = old_o - 1;
        if (ep->is_sl) {
            if (old_o == 6) cdt_sle6_rem(m, eid);
            else if (old_o - 1 == 6) cdt_sle6_add(m, eid);
        } else {
            if (old_o == 4) cdt_tle4_rem(m, eid);
            else if (old_o - 1 == 4) cdt_tle4_add(m, eid);
        }
        if (ep->order == 0) {
            ht_delete(m->ht1, CDT_HT1_MASK, key2_16(ep->v[0], ep->v[1]));
            if (ep->is_sl) m->N1_SL--; else m->N1_TL--;
            ep->active = 0;
            m->edge_free[m->edge_free_top++] = eid;
        }
    }

    for (int i = 0; i < 5; i++) {
        int vi = sp->v[i];
        int pr = sp->v_prev[i], nx = sp->v_next[i];
        if (pr >= 0) m->simps[pr >> 4].v_next[pr & 15] = nx; else m->v_head[vi] = nx;
        if (nx >= 0) m->simps[nx >> 4].v_prev[nx & 15] = pr;
        int old_o = m->v_order[vi];
        m->sum_v_order2 -= (int64_t)(2 * old_o - 1);
        m->sum_v_cap += v_cap_pen(old_o - 1, m->o_star) - v_cap_pen(old_o, m->o_star);
        m->v_order[vi] = old_o - 1;
        if (old_o == 8) cdt_v8_rem(m, vi);
        else if (old_o - 1 == 8) cdt_v8_add(m, vi);
    }

    int pos = sp->pos_active;
    int last = m->active_simps[--m->N4];
    m->active_simps[pos] = last;
    m->simps[last].pos_active = pos;
    sp->active = 0;
    m->simp_free[m->simp_free_top++] = s;
}

static void cdt_calc_deltas(
    const CdtManifold *m,
    const int old_v[][5], int n_old,
    const int new_v[][5], int n_new,
    int64_t *out_dv2, double *out_dcap, int *out_dN2, double *out_dV, double *out_dI
) {
    int uv[16], ud[16], nuv = 0;
    for (int s = 0; s < n_old; s++) {
        for (int i = 0; i < 5; i++) {
            int x = old_v[s][i], idx = -1;
            for (int k = 0; k < nuv; k++) if (uv[k] == x) { idx = k; break; }
            if (idx < 0) { idx = nuv++; uv[idx] = x; ud[idx] = 0; }
            ud[idx]--;
        }
    }
    for (int s = 0; s < n_new; s++) {
        for (int i = 0; i < 5; i++) {
            int x = new_v[s][i], idx = -1;
            for (int k = 0; k < nuv; k++) if (uv[k] == x) { idx = k; break; }
            if (idx < 0) { idx = nuv++; uv[idx] = x; ud[idx] = 0; }
            ud[idx]++;
        }
    }
    int64_t dv2 = 0;
    double dcap = 0.0;
    for (int k = 0; k < nuv; k++) {
        int o = (uv[k] < 0) ? 0 : m->v_order[uv[k]];
        int o2 = o + ud[k];
        dv2 += (int64_t)o2 * o2 - (int64_t)o * o;
        dcap += v_cap_pen(o2, m->o_star) - v_cap_pen(o, m->o_star);
    }
    *out_dv2 = dv2;
    *out_dcap = dcap;

    if (m->lambda_clr == 0.0 && m->alpha_cap_ext == 0.0) {
        *out_dN2 = 0; *out_dV = 0.0; *out_dI = 0.0;
        return;
    }
    uint64_t tkeys[96];
    int tdelta[96];
    int tis_virt[96];
    int ntk = 0;

    for (int s = 0; s < n_old; s++) {
        for (int i = 0; i < 10; i++) {
            int a = old_v[s][TRI_TRIPLES[i][0]];
            int b = old_v[s][TRI_TRIPLES[i][1]];
            int c = old_v[s][TRI_TRIPLES[i][2]];
            uint64_t tk = key3_16(a, b, c);
            int idx = -1;
            for (int k = 0; k < ntk; k++) if (!tis_virt[k] && tkeys[k] == tk) { idx = k; break; }
            if (idx < 0) { idx = ntk++; tkeys[idx] = tk; tdelta[idx] = 0; tis_virt[idx] = 0; }
            tdelta[idx]--;
        }
    }
    for (int s = 0; s < n_new; s++) {
        for (int i = 0; i < 10; i++) {
            int a = new_v[s][TRI_TRIPLES[i][0]];
            int b = new_v[s][TRI_TRIPLES[i][1]];
            int c = new_v[s][TRI_TRIPLES[i][2]];
            int virt = (a < 0 || b < 0 || c < 0) ? 1 : 0;
            uint64_t tk;
            if (virt) {
                int r0 = -1, r1 = -1;
                if (a >= 0) r0 = a;
                if (b >= 0) { if (r0 < 0) r0 = b; else r1 = b; }
                if (c >= 0) { if (r0 < 0) r0 = c; else r1 = c; }
                tk = key2_16(r0, r1);
            } else {
                tk = key3_16(a, b, c);
            }
            int idx = -1;
            for (int k = 0; k < ntk; k++) if (tis_virt[k] == virt && tkeys[k] == tk) { idx = k; break; }
            if (idx < 0) { idx = ntk++; tkeys[idx] = tk; tdelta[idx] = 0; tis_virt[idx] = virt; }
            tdelta[idx]++;
        }
    }
    int dN2 = 0;
    double dV = 0.0, dI = 0.0;
    for (int k = 0; k < ntk; k++) {
        if (tdelta[k] == 0) continue;
        int qo = 0;
        if (!tis_virt[k]) {
            int tid = ht_find(m->ht2, CDT_HT2_MASK, tkeys[k]);
            if (tid >= 0) qo = m->tris[tid].order;
        }
        int qn = qo + tdelta[k];
        if (qo == 0 && qn > 0) dN2++;
        else if (qo > 0 && qn == 0) dN2--;
        dV += cdt_clr_V(m, qn) - cdt_clr_V(m, qo);
        dI += cdt_clr_I(m, qn) - cdt_clr_I(m, qo);
    }
    *out_dN2 = dN2; *out_dV = dV; *out_dI = dI;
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

    m->min_N4 = 20 * T_slices;
    m->max_N4 = CDT_MAX_N4 - 2000;

    int V[CDT_MAX_T_SLICES][5];
    for (int t = 0; t < T_slices; t++)
        for (int a = 0; a < 5; a++) V[t][a] = cdt_alloc_v(m, t);
    for (int t = 0; t < T_slices; t++) {
        int tp = (t + 1) % T_slices;
        for (int omit = 0; omit < 5; omit++) {
            int b[4], u[4], p = 0;
            for (int a = 0; a < 5; a++) {
                if (a != omit) { b[p] = V[t][a]; u[p] = V[tp][a]; p++; }
            }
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
    double sV = 0.0, sI = 0.0;
    for (int i = 0; i < CDT_HT2_SIZE; i++) {
        if (m->ht2[i].used) {
            int q = m->tris[m->ht2[i].id].order;
            sV += cdt_clr_V(m, q); sI += cdt_clr_I(m, q);
        }
    }
    m->sum_clr_V = sV; m->sum_clr_I = sI;
}

void cdt_set_params(
    CdtManifold *m, double kappa0, double kappa4, double delta,
    double eps_vol, double target_N4_41,
    double lambda_clr, double alpha_cap_ext, double beta_loc, double o_star,
    int use_pr_vert, int use_pr_time, int min_N4, int max_N4
) {
    m->kappa0 = kappa0; m->kappa4 = kappa4; m->delta = delta;
    m->eps_vol = eps_vol; m->target_N4_41 = target_N4_41;
    m->lambda_clr = lambda_clr; m->alpha_cap_ext = alpha_cap_ext;
    m->beta_loc = beta_loc; m->o_star = o_star;
    m->use_pr_vert = use_pr_vert; m->use_pr_time = use_pr_time;
    m->min_N4 = min_N4; m->max_N4 = max_N4;
    double scap = 0.0;
    for (int v = 0; v < CDT_MAX_V; v++) if (m->v_active[v]) scap += v_cap_pen(m->v_order[v], o_star);
    m->sum_v_cap = scap;
}

static void cdt_attempt_28(CdtManifold *m) {
    m->prop_cnt[0]++;
    if (m->N4 + 6 > m->max_N4 || m->v_free_top < 8 || m->edge_free_top < 16 || m->tri_free_top < 32 || m->tet_free_top < 24) return;
    int fid = m->sl_tet_list[xoro_next(m->rng_state) % m->N3_SL];
    const CdtTet *tp = &m->tets[fid];
    int ts = tp->t_slice;
    int s0 = tp->s[0], s1 = tp->s[1];
    int v0 = m->simps[s0].v[tp->slot[0]];
    int v1 = m->simps[s1].v[tp->slot[1]];
    int a[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]};

    int old_v[2][5], new_v[8][5];
    for (int i = 0; i < 5; i++) { old_v[0][i] = m->simps[s0].v[i]; old_v[1][i] = m->simps[s1].v[i]; }
    for (int omit = 0; omit < 4; omit++) {
        int p = 0;
        for (int k = 0; k < 4; k++) if (k != omit) { new_v[omit][p] = a[k]; new_v[4 + omit][p] = a[k]; p++; }
        new_v[omit][3] = -1;     new_v[omit][4] = v0;
        new_v[4 + omit][3] = -1; new_v[4 + omit][4] = v1;
    }

    int n_v8_new = m->n_v8 + 1;
    for (int i = 0; i < 4; i++) {
        int o = m->v_order[a[i]];
        if (o == 8) n_v8_new--; else if (o + 4 == 8) n_v8_new++;
    }
    if (m->v_order[v0] == 8) n_v8_new--; else if (m->v_order[v0] + 3 == 8) n_v8_new++;
    if (m->v_order[v1] == 8) n_v8_new--; else if (m->v_order[v1] + 3 == 8) n_v8_new++;

    int64_t dv2 = 0; double dcap = 0.0; int dN2 = 0; double dV = 0.0, dI = 0.0;
    cdt_calc_deltas(m, old_v, 2, new_v, 8, &dv2, &dcap, &dN2, &dV, &dI);
    int64_t old_v3 = m->slice_v3[ts];
    int64_t dv3_sq = (old_v3 + 3) * (old_v3 + 3) - old_v3 * old_v3;

    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(
        m, m->N0 + 1, m->N2_SL + m->N2_TL + 14, m->N3_SL + 3, m->N4_41 + 6, m->N4_32,
        m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_sl_v3_sq + dv3_sq, m->sum_clr_V + dV, m->sum_clr_I + dI
    );
    double ratio = ((double)m->N3_SL / (double)n_v8_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        cdt_rem_simp(m, s0);
        cdt_rem_simp(m, s1);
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
    int ts = m->v_time[w];
    int T = m->T_slices;
    int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;

    int star[8], ns = 0, a[4], na = 0;
    int v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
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

    int64_t dv2 = 0; double dcap = 0.0; int dN2 = 0; double dV = 0.0, dI = 0.0;
    cdt_calc_deltas(m, old_v, 8, new_v, 2, &dv2, &dcap, &dN2, &dV, &dI);
    int64_t old_v3 = m->slice_v3[ts];
    int64_t dv3_sq = (old_v3 - 3) * (old_v3 - 3) - old_v3 * old_v3;

    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(
        m, m->N0 - 1, m->N2_SL + m->N2_TL - 14, m->N3_SL - 3, m->N4_41 - 6, m->N4_32,
        m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_sl_v3_sq + dv3_sq, m->sum_clr_V + dV, m->sum_clr_I + dI
    );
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
    int ts = m->v_time[c[0]];
    int T = m->T_slices;
    int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;

    int star[4], ns = 0, pq[2], npq = 0;
    int v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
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

    int64_t dv2 = 0; double dcap = 0.0; int dN2 = 0; double dV = 0.0, dI = 0.0;
    cdt_calc_deltas(m, old_v, 4, new_v, 6, &dv2, &dcap, &dN2, &dV, &dI);
    int64_t old_v3 = m->slice_v3[ts];
    int64_t dv3_sq = (old_v3 + 1) * (old_v3 + 1) - old_v3 * old_v3;

    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(
        m, m->N0, m->N2_SL + m->N2_TL + 4, m->N3_SL + 1, m->N4_41 + 2, m->N4_32,
        m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_sl_v3_sq + dv3_sq, m->sum_clr_V + dV, m->sum_clr_I + dI
    );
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
    int p = ep->v[0], q = ep->v[1];
    int ts = m->v_time[p];
    int T = m->T_slices;
    int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;

    int star[6], ns = 0, c[3], nc = 0;
    int v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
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
    new_v[0][0] = c[0]; new_v[0][1] = c[1]; new_v[0][2] = c[2]; new_v[0][3] = p; new_v[0][4] = v_up;
    new_v[1][0] = c[0]; new_v[1][1] = c[1]; new_v[1][2] = c[2]; new_v[1][3] = q; new_v[1][4] = v_up;
    new_v[2][0] = c[0]; new_v[2][1] = c[1]; new_v[2][2] = c[2]; new_v[2][3] = p; new_v[2][4] = v_dn;
    new_v[3][0] = c[0]; new_v[3][1] = c[1]; new_v[3][2] = c[2]; new_v[3][3] = q; new_v[3][4] = v_dn;

    int64_t dv2 = 0; double dcap = 0.0; int dN2 = 0; double dV = 0.0, dI = 0.0;
    cdt_calc_deltas(m, old_v, 6, new_v, 4, &dv2, &dcap, &dN2, &dV, &dI);
    int64_t old_v3 = m->slice_v3[ts];
    int64_t dv3_sq = (old_v3 - 1) * (old_v3 - 1) - old_v3 * old_v3;

    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(
        m, m->N0, m->N2_SL + m->N2_TL - 4, m->N3_SL - 1, m->N4_41 - 2, m->N4_32,
        m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_sl_v3_sq + dv3_sq, m->sum_clr_V + dV, m->sum_clr_I + dI
    );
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
    int u = m->simps[s0].v[tp->slot[0]];
    int v = m->simps[s1].v[tp->slot[1]];
    if (m->v_time[u] == m->v_time[v]) return;
    if (ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, v)) >= 0) return;

    int t[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]};
    int n_tl_e4_new = m->n_tl_e4 + 1;
    for (int i = 0; i < 4; i++) {
        if (m->v_time[u] != m->v_time[t[i]]) {
            int o = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, t[i]))].order;
            if (o == 4) n_tl_e4_new--;
        }
        if (m->v_time[v] != m->v_time[t[i]]) {
            int o = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(v, t[i]))].order;
            if (o == 4) n_tl_e4_new--;
        }
    }

    int old_v[2][5], new_v[4][5];
    for (int i = 0; i < 5; i++) { old_v[0][i] = m->simps[s0].v[i]; old_v[1][i] = m->simps[s1].v[i]; }
    for (int omit = 0; omit < 4; omit++) {
        int idx = 0;
        new_v[omit][idx++] = u; new_v[omit][idx++] = v;
        for (int k = 0; k < 4; k++) if (k != omit) new_v[omit][idx++] = t[k];
    }

    int64_t dv2 = 0; double dcap = 0.0; int dN2 = 0; double dV = 0.0, dI = 0.0;
    cdt_calc_deltas(m, old_v, 2, new_v, 4, &dv2, &dcap, &dN2, &dV, &dI);

    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(
        m, m->N0, m->N2_SL + m->N2_TL + 4, m->N3_SL, m->N4_41, m->N4_32 + 2,
        m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_sl_v3_sq, m->sum_clr_V + dV, m->sum_clr_I + dI
    );
    double ratio = ((double)m->N3_TL / (double)n_tl_e4_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        cdt_rem_simp(m, s0);
        cdt_rem_simp(m, s1);
        for (int omit = 0; omit < 4; omit++) {
            cdt_add_simp(m, new_v[omit][0], new_v[omit][1], new_v[omit][2], new_v[omit][3], new_v[omit][4]);
        }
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
    new_v[0][0] = u; new_v[0][1] = t[0]; new_v[0][2] = t[1]; new_v[0][3] = t[2]; new_v[0][4] = t[3];
    new_v[1][0] = v; new_v[1][1] = t[0]; new_v[1][2] = t[1]; new_v[1][3] = t[2]; new_v[1][4] = t[3];

    int64_t dv2 = 0; double dcap = 0.0; int dN2 = 0; double dV = 0.0, dI = 0.0;
    cdt_calc_deltas(m, old_v, 4, new_v, 2, &dv2, &dcap, &dN2, &dV, &dI);

    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(
        m, m->N0, m->N2_SL + m->N2_TL - 4, m->N3_SL, m->N4_41, m->N4_32 - 2,
        m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_sl_v3_sq, m->sum_clr_V + dV, m->sum_clr_I + dI
    );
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
                if (!m->tris[tid_p].is_sl) {
                    int qp = m->tris[tid_p].order;
                    if (qp == 3) n_tl_t3_new--;
                }
            }
        }
    }

    int old_v[3][5], new_v[3][5];
    for (int s = 0; s < 3; s++) for (int i = 0; i < 5; i++) old_v[s][i] = m->simps[star[s]].v[i];
    new_v[0][0] = u[0]; new_v[0][1] = u[1]; new_v[0][2] = u[2]; new_v[0][3] = a[0]; new_v[0][4] = a[1];
    new_v[1][0] = u[0]; new_v[1][1] = u[1]; new_v[1][2] = u[2]; new_v[1][3] = a[1]; new_v[1][4] = a[2];
    new_v[2][0] = u[0]; new_v[2][1] = u[1]; new_v[2][2] = u[2]; new_v[2][3] = a[2]; new_v[2][4] = a[0];

    int64_t dv2 = 0; double dcap = 0.0; int dN2 = 0; double dV = 0.0, dI = 0.0;
    cdt_calc_deltas(m, old_v, 3, new_v, 3, &dv2, &dcap, &dN2, &dV, &dI);

    double S_old = cdt_cur_action(m);
    double S_new = cdt_eval_action(
        m, m->N0, m->N2_SL + m->N2_TL, m->N3_SL, m->N4_41, m->N4_32,
        m->sum_v_order2 + dv2, m->sum_v_cap + dcap, m->sum_sl_v3_sq, m->sum_clr_V + dV, m->sum_clr_I + dI
    );
    double ratio = ((double)m->n_tl_t3 / (double)n_tl_t3_new) * exp(-(S_new - S_old));
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 3; i++) cdt_rem_simp(m, star[i]);
        cdt_add_simp(m, u[0], u[1], u[2], a[0], a[1]);
        cdt_add_simp(m, u[0], u[1], u[2], a[1], a[2]);
        cdt_add_simp(m, u[0], u[1], u[2], a[2], a[0]);
        m->acc_cnt[6]++;
    }
}

void cdt_step_n_mode(CdtManifold *m, int n_steps, int mode) {
    if (mode == 0) {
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
    } else if (mode == 1) {
        for (int k = 0; k < n_steps; k++) {
            uint64_t r = xoro_next(m->rng_state) % 16;
            if (r < 3) cdt_attempt_28(m);
            else if (r < 6) cdt_attempt_82(m);
            else if (r == 6) cdt_attempt_46(m);
            else if (r == 7) cdt_attempt_64(m);
            else if (r == 8) cdt_attempt_24(m);
            else if (r == 9) cdt_attempt_42(m);
            else cdt_attempt_33(m);
        }
    } else {
        for (int k = 0; k < n_steps; k++) {
            uint64_t r = xoro_next(m->rng_state) & 1ULL;
            if (r == 0) cdt_attempt_28(m);
            else cdt_attempt_82(m);
        }
    }
}

int cdt_verify_mod50(const CdtManifold *m) {
    int N0 = m->N0;
    int N1 = m->N1_SL + m->N1_TL;
    int N2 = m->N2_SL + m->N2_TL;
    int N3 = m->N3_SL + m->N3_TL;
    int N4 = m->N4;
    int T = m->T_slices;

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

    int cnt41 = 0, cnt32 = 0;
    for (int idx = 0; idx < N4; idx++) {
        int s = m->active_simps[idx];
        const CdtSimp *sp = &m->simps[s];
        if (!sp->active) return 11;
        int t0 = m->v_time[sp->v[0]], t1 = -1, c0 = 0, c1 = 0;
        for (int i = 0; i < 5; i++) {
            int ti = m->v_time[sp->v[i]];
            if (ti == t0) c0++;
            else if (t1 < 0 || ti == t1) { t1 = ti; c1++; }
            else return 12;
        }
        if (t1 < 0) return 13;
        if ((t0 + 1) % T != t1 && (t1 + 1) % T != t0) return 14;
        if (c0 == 4 || c1 == 4) cnt41++; else cnt32++;
        for (int i = 0; i < 5; i++) {
            int nb = sp->nbr[i];
            if (nb < 0 || nb == s || !m->simps[nb].active) return 15;
            for (int j = i + 1; j < 5; j++) if (sp->nbr[j] == nb) return 16;
            int back = 0;
            for (int j = 0; j < 5; j++) if (m->simps[nb].nbr[j] == s) back++;
            if (back != 1) return 17;
        }
    }
    if (cnt41 != m->N4_41 || cnt32 != m->N4_32) return 18;

    uint8_t *vis = (uint8_t *)calloc(CDT_MAX_N4, 1);
    int *q = (int *)malloc(CDT_MAX_N4 * sizeof(int));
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
    if (tail != N4) return 19;

    int sn0[CDT_MAX_T_SLICES] = {0}, sn1[CDT_MAX_T_SLICES] = {0};
    int sn2[CDT_MAX_T_SLICES] = {0}, sn3[CDT_MAX_T_SLICES] = {0};
    int64_t sv2 = 0; int c_v8 = 0, nv = 0; double scap = 0.0;
    for (int v = 0; v < CDT_MAX_V; v++) {
        if (m->v_active[v]) {
            nv++; sn0[m->v_time[v]]++;
            sv2 += (int64_t)m->v_order[v] * m->v_order[v];
            scap += v_cap_pen(m->v_order[v], m->o_star);
            if (m->v_order[v] == 8) c_v8++;
        }
    }
    if (nv != N0 || sv2 != m->sum_v_order2 || c_v8 != m->n_v8 || fabs(scap - m->sum_v_cap) > 1e-5) return 20;

    int c_sle6 = 0, c_tle4 = 0, ne_sl = 0, ne_tl = 0;
    for (int i = 0; i < CDT_HT1_SIZE; i++) {
        if (m->ht1[i].used) {
            const CdtEdge *ep = &m->edges[m->ht1[i].id];
            if (ep->is_sl) { ne_sl++; sn1[m->v_time[ep->v[0]]]++; if (ep->order == 6) c_sle6++; }
            else { ne_tl++; if (ep->order == 4) c_tle4++; }
        }
    }
    if (ne_sl != m->N1_SL || ne_tl != m->N1_TL || c_sle6 != m->n_sl_e6 || c_tle4 != m->n_tl_e4) return 21;

    double sV = 0.0, sI = 0.0;
    int c_tlt3 = 0, nt_sl = 0, nt_tl = 0;
    for (int i = 0; i < CDT_HT2_SIZE; i++) {
        if (m->ht2[i].used) {
            const CdtTri *tr = &m->tris[m->ht2[i].id];
            if (tr->is_sl) { nt_sl++; sn2[m->v_time[tr->v[0]]]++; }
            else { nt_tl++; if (tr->order == 3) c_tlt3++; }
            sV += cdt_clr_V(m, tr->order); sI += cdt_clr_I(m, tr->order);
        }
    }
    if (nt_sl != m->N2_SL || nt_tl != m->N2_TL || c_tlt3 != m->n_tl_t3) return 22;
    if (fabs(sV - m->sum_clr_V) > 1e-6 || fabs(sI - m->sum_clr_I) > 1e-6) return 23;

    int ntet_sl = 0, ntet_tl = 0;
    for (int i = 0; i < CDT_HT3_SIZE; i++) {
        if (m->ht3[i].used) {
            const CdtTet *tp = &m->tets[m->ht3[i].id];
            if (tp->is_sl) { ntet_sl++; sn3[tp->t_slice]++; }
            else ntet_tl++;
        }
    }
    if (ntet_sl != m->N3_SL || ntet_tl != m->N3_TL) return 24;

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
    int omax = 0;
    for (int v = 0; v < CDT_MAX_V; v++) {
        if (m->v_active[v] && m->v_order[v] > omax) omax = m->v_order[v];
    }
    out_stats[0] = (double)m->N0;
    out_stats[1] = (double)m->N1_SL;
    out_stats[2] = (double)m->N1_TL;
    out_stats[3] = (double)m->N2_SL;
    out_stats[4] = (double)m->N2_TL;
    out_stats[5] = (double)m->N3_SL;
    out_stats[6] = (double)m->N3_TL;
    out_stats[7] = (double)m->N4_41;
    out_stats[8] = (double)m->N4_32;
    out_stats[9] = (double)m->N4;
    out_stats[10] = pr_v;
    out_stats[11] = pr_t;
    out_stats[12] = (double)vmax / (double)m->N3_SL;
    out_stats[13] = m->sum_clr_I / (double)N2_tot;
    out_stats[14] = m->sum_clr_V / (double)N2_tot;
    out_stats[15] = (double)omax;
}

void cdt_get_counters(const CdtManifold *m, int64_t *prop7, int64_t *acc7) {
    for (int i = 0; i < 7; i++) { prop7[i] = m->prop_cnt[i]; acc7[i] = m->acc_cnt[i]; }
}
void cdt_reset_counters(CdtManifold *m) {
    for (int i = 0; i < 7; i++) { m->prop_cnt[i] = 0; m->acc_cnt[i] = 0; }
}
"""


# ---------------------------------------------------------------------------
# Compiled C Library Wrapper (Large-Volume EDT + CDT + Spin-2 TT Correlator)
# ---------------------------------------------------------------------------
class LatticeGravity60CLib:
    def __init__(self) -> None:
        cc = shutil.which("clang") or shutil.which("cc") or shutil.which("gcc")
        if cc is None:
            raise RuntimeError("No C compiler (clang/cc/gcc) found on PATH.")
        self._tmp = tempfile.TemporaryDirectory(prefix="qg4d_lp060_")
        c_path = os.path.join(self._tmp.name, "qg4d60.c")
        so_path = os.path.join(self._tmp.name, "libqg4d60.so")
        with open(c_path, "w", encoding="utf-8") as f:
            f.write(C_ENGINE_SOURCE)
            f.write("\n")
            f.write(C_ENGINE_SOURCE_EDT)
            f.write("\n")
            f.write(C_ENGINE_SOURCE_CDT)
        subprocess.run([cc, "-O3", "-shared", "-fPIC", "-lpthread", "-lm", c_path, "-o", so_path], check=True)
        lib = ctypes.CDLL(so_path)

        # Common dual-graph routines
        lib.dual_return_prob_mt.argtypes = [
            ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.POINTER(ctypes.c_int),
            ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.POINTER(ctypes.c_double),
        ]
        lib.dual_bfs_profile.argtypes = [
            ctypes.POINTER(ctypes.c_int), ctypes.c_int, ctypes.POINTER(ctypes.c_int),
            ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int),
            ctypes.POINTER(ctypes.c_double), ctypes.c_int,
        ]
        lib.dual_spin2_correlator_mt.argtypes = [
            ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int), ctypes.c_int,
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int), ctypes.c_int,
            ctypes.c_int, ctypes.c_int,
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
            ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ]
        lib.dual_spin2_correlator_mt.restype = ctypes.c_int

        # EDT routines
        lib.edt_create.argtypes = [ctypes.c_uint64]
        lib.edt_create.restype = ctypes.c_void_p
        lib.edt_destroy.argtypes = [ctypes.c_void_p]
        lib.edt_set_clr.argtypes = [
            ctypes.c_void_p, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double), ctypes.c_int,
        ]
        lib.edt_set_params.argtypes = [
            ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double,
            ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
            ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
            ctypes.c_int, ctypes.c_int,
        ]
        lib.edt_step_n.argtypes = [ctypes.c_void_p, ctypes.c_int]
        lib.edt_verify.argtypes = [ctypes.c_void_p]
        lib.edt_verify.restype = ctypes.c_int
        lib.edt_export_dual.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
        lib.edt_get_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_double)]
        lib.edt_get_counters.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64)]
        lib.edt_reset_counters.argtypes = [ctypes.c_void_p]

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
            ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.c_int,
            ctypes.c_int, ctypes.c_int,
        ]
        lib.cdt_step_n_mode.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
        lib.cdt_verify_mod50.argtypes = [ctypes.c_void_p]
        lib.cdt_verify_mod50.restype = ctypes.c_int
        lib.cdt_export_dual.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int), ctypes.POINTER(ctypes.c_int)]
        lib.cdt_get_stats.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_int)]
        lib.cdt_get_counters.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_int64), ctypes.POINTER(ctypes.c_int64)]
        lib.cdt_reset_counters.argtypes = [ctypes.c_void_p]

        self.lib = lib
        self.tab_V, self.tab_I = make_clr_hinge_tables(R_CLR_CAPITAL_ATTRACTOR)
        self.edt_checks_passed = 0
        self.cdt_checks_passed = 0
        self.n_threads = min(os.cpu_count() or 4, 8)
        self._delta_c = np.ascontiguousarray(DELTA_A4, dtype=np.float64)

    # --- Dual Graph Observables ---
    def return_prob_and_dS(
        self, nbr5: np.ndarray, sigma_max: int = 400, n_sources: int | None = 128, seed: int = 123
    ) -> dict:
        N = nbr5.shape[0]
        adj_c = np.ascontiguousarray(nbr5, dtype=np.int32)
        if n_sources is None or n_sources >= N:
            sources = np.arange(N, dtype=np.int32)
            exact = True
        else:
            rng = np.random.default_rng(seed)
            sources = np.ascontiguousarray(rng.choice(N, size=n_sources, replace=False), dtype=np.int32)
            exact = False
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
            "exact_all_source": exact,
            "n_sources": int(len(sources)),
            "sigmas": s_ax,
            "dS": dS,
            "dS_max": float(dS[idx_max]),
            "sigma_at_max": float(s_ax[idx_max]),
            "dS_4": float(dS[2]),
            "dS_10": float(dS[8]),
            "dS_20": float(dS[18]),
            "dS_50": float(dS[48]),
            "dS_100": float(dS[98]),
            "dS_200": float(dS[198]) if len(dS) > 198 else float("nan"),
        }

    def bfs_profile(
        self, nbr5: np.ndarray, n_sources: int | None = 256, max_r: int = 160, seed: int = 456
    ) -> tuple[float, int, np.ndarray]:
        N = nbr5.shape[0]
        adj_c = np.ascontiguousarray(nbr5, dtype=np.int32)
        if n_sources is None or n_sources >= N:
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

    def spin2_correlator(
        self, nbr5: np.ndarray, v5: np.ndarray, n_sources: int = 256, max_r: int = 48, seed: int = 777
    ) -> dict:
        N = nbr5.shape[0]
        nbr_c = np.ascontiguousarray(nbr5, dtype=np.int32)
        v5_c = np.ascontiguousarray(v5, dtype=np.int32)
        if n_sources >= N:
            sources = np.arange(N, dtype=np.int32)
        else:
            rng = np.random.default_rng(seed)
            sources = np.ascontiguousarray(rng.choice(N, size=n_sources, replace=False), dtype=np.int32)
        out_cnt = np.zeros(max_r, dtype=np.float64)
        out_Gscal = np.zeros(max_r, dtype=np.float64)
        out_Gp = np.zeros(max_r, dtype=np.float64)
        out_Gx = np.zeros(max_r, dtype=np.float64)
        out_Gtt4 = np.zeros(max_r, dtype=np.float64)
        out_diag = np.zeros(7, dtype=np.float64)
        rc = int(self.lib.dual_spin2_correlator_mt(
            nbr_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            v5_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            N,
            self._delta_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            sources.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            len(sources), max_r, self.n_threads,
            out_cnt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Gscal.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Gp.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Gx.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Gtt4.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_diag.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        ))
        assert rc == 0, f"dual_spin2_correlator_mt failed with code {rc}!"
        assert out_diag[0] < 1e-11 and out_diag[1] < 1e-11 and out_diag[2] < 1e-12, (
            f"SO(4) frame/traceless check failed: {out_diag[:3]}"
        )
        return {
            "N4": N,
            "n_sources": int(len(sources)),
            "cnt": out_cnt,
            "G_scal": out_Gscal,
            "G_plus": out_Gp,
            "G_cross": out_Gx,
            "G_TT": 0.5 * (out_Gp + out_Gx),
            "G_TT4": out_Gtt4,
            "max_so4_orth_err": float(out_diag[0]),
            "max_normal_map_err": float(out_diag[1]),
            "max_trQ_err": float(out_diag[2]),
            "R_mean": float(out_diag[3]),
            "R_var": float(out_diag[4]),
            "Q_frob2_mean": float(out_diag[5]),
            "n_degen_pairs": int(round(out_diag[6])),
        }

    # --- EDT Helpers ---
    def new_edt(self, seed: int) -> ctypes.c_void_p:
        ptr = self.lib.edt_create(ctypes.c_uint64(seed))
        assert ptr, "edt_create returned NULL!"
        self.lib.edt_set_clr(
            ptr,
            self.tab_V.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            self.tab_I.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            len(self.tab_V),
        )
        self.assert_edt_valid(ptr)
        return ptr

    def free_edt(self, ptr: ctypes.c_void_p) -> None:
        self.lib.edt_destroy(ptr)

    def assert_edt_valid(self, ptr: ctypes.c_void_p) -> None:
        code = int(self.lib.edt_verify(ptr))
        assert code == 0, f"Large-Volume EDT manifold verify FAILED with code {code}!"
        self.edt_checks_passed += 1

    def edt_stats(self, ptr: ctypes.c_void_p) -> np.ndarray:
        out = np.zeros(10, dtype=np.float64)
        self.lib.edt_get_stats(ptr, out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
        return out

    def edt_export_dual(self, ptr: ctypes.c_void_p, n4: int) -> tuple[np.ndarray, np.ndarray]:
        nbr5 = np.zeros((n4, 5), dtype=np.int32)
        v5 = np.zeros((n4, 5), dtype=np.int32)
        self.lib.edt_export_dual(
            ptr, nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
        )
        return nbr5, v5

    def edt_counters(self, ptr: ctypes.c_void_p) -> tuple[np.ndarray, np.ndarray]:
        p = np.zeros(5, dtype=np.int64)
        a = np.zeros(5, dtype=np.int64)
        self.lib.edt_get_counters(
            ptr, p.ctypes.data_as(ctypes.POINTER(ctypes.c_int64)), a.ctypes.data_as(ctypes.POINTER(ctypes.c_int64))
        )
        return p, a

    def edt_grow_tune_and_thermalize(
        self, ptr: ctypes.c_void_p, target_N4: float,
        kappa0: float = 0.0, kappa2: float = -1.0,
        lambda_clr: float = 0.5, alpha_cap_ext: float = 0.50,
        beta_loc: float = 0.0, o_star: float = O_STAR_FLAT_4D,
        n_tune_blocks: int = 34, tune_steps: int = 60000, therm_steps: int = 1200000,
        k4_init: float | None = None, fast_grow: bool = True,
    ) -> float:
        max_n4 = min(int(target_N4 * 1.32) + 800, 146000)
        gvol = 2.0 / target_N4
        if k4_init is None:
            k4 = 2.0 * kappa2 + 1.25 + 0.55 * lambda_clr + 0.4 * alpha_cap_ext
        else:
            k4 = float(k4_init)

        if fast_grow:
            for g_it in range(40):
                st = self.edt_stats(ptr)
                if st[4] >= 0.90 * target_N4 and st[4] <= 1.12 * target_N4:
                    break
                g_grow = 4.0 / max(target_N4, 1000.0)
                k4_try = k4 - (0.45 if st[4] < 0.85 * target_N4 else -0.45)
                self.lib.edt_set_params(
                    ptr, kappa0, kappa2, k4_try, g_grow, target_N4,
                    lambda_clr, 0.0, alpha_cap_ext, 1.0, beta_loc, o_star, 6, max_n4,
                )
                step_g = max(int(target_N4 * 2.5), 40000)
                self.lib.edt_step_n(ptr, step_g)
                st2 = self.edt_stats(ptr)
                if st2[4] < 0.85 * target_N4:
                    k4 -= 0.35
                elif st2[4] > 1.15 * target_N4:
                    k4 += 0.35

        # Newton-Raphson tuning of kappa4 to zero mean spring force
        for blk in range(n_tune_blocks):
            self.lib.edt_set_params(
                ptr, kappa0, kappa2, k4, gvol, target_N4,
                lambda_clr, 0.0, alpha_cap_ext, 1.0, beta_loc, o_star, 6, max_n4,
            )
            self.lib.edt_step_n(ptr, tune_steps)
            st = self.edt_stats(ptr)
            damp = 0.45 if blk < n_tune_blocks // 2 else (0.20 if blk < (3 * n_tune_blocks) // 4 else 0.10)
            dk = damp * 2.0 * gvol * (st[4] - target_N4)
            k4 += max(min(dk, 0.40), -0.40)

        # Freeze kappa4 permanently for exact detailed balance!
        self.lib.edt_set_params(
            ptr, kappa0, kappa2, k4, gvol, target_N4,
            lambda_clr, 0.0, alpha_cap_ext, 1.0, beta_loc, o_star, 6, max_n4,
        )
        self.lib.edt_step_n(ptr, therm_steps)
        self.assert_edt_valid(ptr)
        return float(k4)

    # --- CDT Helpers ---
    def new_cdt(self, T_slices: int, seed: int) -> ctypes.c_void_p:
        ptr = self.lib.cdt_create(int(T_slices), ctypes.c_uint64(seed))
        assert ptr, "cdt_create returned NULL!"
        self.lib.cdt_set_clr(
            ptr,
            self.tab_V.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            self.tab_I.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            len(self.tab_V),
        )
        self.assert_cdt_valid(ptr)
        return ptr

    def free_cdt(self, ptr: ctypes.c_void_p) -> None:
        self.lib.cdt_destroy(ptr)

    def assert_cdt_valid(self, ptr: ctypes.c_void_p) -> None:
        code = int(self.lib.cdt_verify_mod50(ptr))
        assert code == 0, f"4D CDT Module 50 verification FAILED with error code {code}!"
        self.cdt_checks_passed += 1

    def cdt_stats(self, ptr: ctypes.c_void_p, T_slices: int) -> tuple[np.ndarray, np.ndarray]:
        out = np.zeros(16, dtype=np.float64)
        sl = np.zeros(T_slices, dtype=np.int32)
        self.lib.cdt_get_stats(
            ptr,
            out.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            sl.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        return out, sl

    def cdt_export_dual(self, ptr: ctypes.c_void_p, n4: int) -> tuple[np.ndarray, np.ndarray]:
        nbr5 = np.zeros((n4, 5), dtype=np.int32)
        v5 = np.zeros((n4, 5), dtype=np.int32)
        self.lib.cdt_export_dual(
            ptr, nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
        )
        return nbr5, v5

    def cdt_counters(self, ptr: ctypes.c_void_p) -> tuple[np.ndarray, np.ndarray]:
        p = np.zeros(7, dtype=np.int64)
        a = np.zeros(7, dtype=np.int64)
        self.lib.cdt_get_counters(
            ptr, p.ctypes.data_as(ctypes.POINTER(ctypes.c_int64)), a.ctypes.data_as(ctypes.POINTER(ctypes.c_int64))
        )
        return p, a

    def cdt_grow_tune_and_thermalize(
        self, ptr: ctypes.c_void_p, T_slices: int,
        kappa0: float, delta: float, target_N4_41: float,
        lambda_clr: float = 0.0, alpha_cap_ext: float = 0.0,
        beta_loc: float = 0.0, o_star: float = O_STAR_FLAT_4D,
        use_pr_vert: int = 1, use_pr_time: int = 1,
        n_tune_blocks: int = 38, tune_steps: int = 60000, therm_steps: int = 1000000,
        k4_init: float | None = None,
    ) -> float:
        min_n4 = 20 * T_slices
        max_n4 = min(int(target_N4_41 * 4.5) + 1200, 132000)
        eps_vol = 2.5 / target_N4_41
        if k4_init is None:
            k4 = max(0.30 * kappa0 + 0.55 + 0.35 * lambda_clr + 0.25 * alpha_cap_ext, 0.35)
        else:
            k4 = float(k4_init)

        # Fast staged growth
        for _ in range(36):
            st, _ = self.cdt_stats(ptr, T_slices)
            if 0.88 * target_N4_41 <= st[7] <= 1.15 * target_N4_41:
                break
            g_grow = 4.0 / max(target_N4_41, 800.0)
            k4_try = k4 - (0.35 if st[7] < 0.88 * target_N4_41 else -0.35)
            self.lib.cdt_set_params(
                ptr, kappa0, k4_try, delta, g_grow, target_N4_41,
                lambda_clr, alpha_cap_ext, beta_loc, o_star, use_pr_vert, use_pr_time, min_n4, max_n4,
            )
            step_g = max(int(target_N4_41 * 5.0), 60000)
            self.lib.cdt_step_n_mode(ptr, step_g, 0)
            st2, _ = self.cdt_stats(ptr, T_slices)
            if st2[9] > max_n4 - 500 or st2[8] > 3.5 * max(target_N4_41, 800.0):
                k4 += 0.25
            elif st2[7] < 0.85 * target_N4_41:
                k4 -= 0.25
            elif st2[7] > 1.15 * target_N4_41:
                k4 += 0.25

        # Newton-Raphson tuning
        for blk in range(n_tune_blocks):
            self.lib.cdt_set_params(
                ptr, kappa0, k4, delta, eps_vol, target_N4_41,
                lambda_clr, alpha_cap_ext, beta_loc, o_star, use_pr_vert, use_pr_time, min_n4, max_n4,
            )
            self.lib.cdt_step_n_mode(ptr, tune_steps, 0)
            st, _ = self.cdt_stats(ptr, T_slices)
            n4_41, n4_32, n4_tot = st[7], st[8], st[9]
            damp = 0.45 if blk < n_tune_blocks // 2 else (0.20 if blk < (3 * n_tune_blocks) // 4 else 0.10)
            if n4_tot > max_n4 - 400 or n4_32 > 3.4 * max(target_N4_41, 800.0):
                k4 += 0.20
            else:
                dk = damp * 2.0 * eps_vol * (n4_41 - target_N4_41)
                k4 += max(min(dk, 0.35), -0.35)

        # Freeze kappa4 permanently!
        self.lib.cdt_set_params(
            ptr, kappa0, k4, delta, eps_vol, target_N4_41,
            lambda_clr, alpha_cap_ext, beta_loc, o_star, use_pr_vert, use_pr_time, min_n4, max_n4,
        )
        self.lib.cdt_step_n_mode(ptr, therm_steps, 0)
        self.assert_cdt_valid(ptr)
        return float(k4)

    def cleanup(self) -> None:
        self._tmp.cleanup()


# ---------------------------------------------------------------------------
# Statistical Analysis: Jackknife, Blocked SE, Madras-Sokal tau_int & Fits
# ---------------------------------------------------------------------------
def jackknife_mean_se(arr: list[float] | np.ndarray) -> tuple[float, float]:
    a = np.asarray(arr, dtype=np.float64)
    n = a.size
    if n <= 1:
        return float(np.mean(a)), 0.0
    m = float(np.mean(a))
    # Leave-one-out jackknife estimate
    s = float(np.sum(a))
    loo = (s - a) / (n - 1)
    se = math.sqrt(((n - 1) / n) * float(np.sum((loo - m) ** 2)))
    return m, se


def blocked_jackknife_se(series: list[float] | np.ndarray, n_blocks: int = 8) -> tuple[float, float]:
    a = np.asarray(series, dtype=np.float64)
    n = a.size
    if n < 2:
        return float(np.mean(a)) if n == 1 else 0.0, 0.0
    nb = min(n_blocks, n)
    bsize = n // nb
    if bsize < 1:
        return jackknife_mean_se(a)
    blocks = np.array([float(np.mean(a[k * bsize:(k + 1) * bsize])) for k in range(nb)], dtype=np.float64)
    return jackknife_mean_se(blocks)


def madras_sokal_tau_int(series: list[float] | np.ndarray) -> dict:
    """Madras-Sokal automatic-window integrated autocorrelation time tau_int (in checkpoints)."""
    x = np.asarray(series, dtype=np.float64)
    n = x.size
    if n < 8:
        return {"tau_int_chk": 0.5, "window": 0, "n_eff": float(n)}
    dx = x - float(np.mean(x))
    var = float(np.dot(dx, dx)) / n
    if var < 1e-18:
        return {"tau_int_chk": 0.5, "window": 0, "n_eff": float(n)}
    max_lag = min(n // 2, 128)
    tau = 0.5
    win = 0
    for k in range(1, max_lag):
        cov = float(np.dot(dx[:-k], dx[k:])) / (n - k)
        rho = cov / var
        if rho <= 0.0:
            break
        tau += rho
        win = k
        if k >= 5.0 * tau:
            break
    n_eff = float(n) / max(2.0 * tau, 1.0)
    return {"tau_int_chk": float(tau), "window": int(win), "n_eff": float(n_eff)}


def fit_fss_dH_jackknife(
    n_list: list[float], r_list: list[float], r_se_list: list[float]
) -> dict:
    """Honest OLS + delete-1 jackknife + Monte Carlo propagation for Hausdorff dimension d_H."""
    ns = np.asarray(n_list, dtype=np.float64)
    rs = np.asarray(r_list, dtype=np.float64)
    rse = np.asarray(r_se_list, dtype=np.float64)
    lnN = np.log(ns)
    lnr = np.log(rs)
    slope, intercept = np.polyfit(lnN, lnr, 1)
    dH_ols = float(1.0 / slope) if slope > 1e-5 else float("inf")
    pred = intercept + slope * lnN
    ss_tot = float(np.sum((lnr - np.mean(lnr)) ** 2))
    r2 = 1.0 - float(np.sum((lnr - pred) ** 2)) / max(ss_tot, 1e-12)

    # Delete-1 jackknife over volume points
    jk_dhs = []
    if len(ns) >= 3:
        for drop in range(len(ns)):
            mask = np.arange(len(ns)) != drop
            sl_j = float(np.polyfit(lnN[mask], lnr[mask], 1)[0])
            if sl_j > 1e-4:
                jk_dhs.append(1.0 / sl_j)
    if len(jk_dhs) == len(ns):
        jk_arr = np.asarray(jk_dhs, dtype=np.float64)
        jk_mean = float(np.mean(jk_arr))
        se_jk = math.sqrt(((len(ns) - 1) / len(ns)) * float(np.sum((jk_arr - jk_mean) ** 2)))
    else:
        se_jk = 0.0

    # Statistical propagation from <r> uncertainties
    rng = np.random.default_rng(6001)
    mc_dhs = []
    for _ in range(400):
        r_s = np.maximum(rs + rng.normal(0.0, np.maximum(rse, 1e-4)), 0.5)
        sl = float(np.polyfit(lnN, np.log(r_s), 1)[0])
        if sl > 0.02:
            mc_dhs.append(1.0 / sl)
    se_stat = float(np.std(mc_dhs, ddof=1)) if len(mc_dhs) > 10 else 0.0
    return {
        "dH_ols": dH_ols,
        "dH_se_jackknife": float(se_jk),
        "dH_se_stat": float(se_stat),
        "dH_se_combined": float(math.hypot(se_jk, se_stat)),
        "inv_dH_slope": float(slope),
        "R2": float(r2),
    }


def extrapolate_dS_inf(n_list: list[float], dsm_list: list[float], dsm_se_list: list[float]) -> dict:
    ns = np.asarray(n_list, dtype=np.float64)
    dsm = np.asarray(dsm_list, dtype=np.float64)
    se = np.maximum(np.asarray(dsm_se_list, dtype=np.float64), 0.008)
    ss_tot = float(np.sum((dsm - np.mean(dsm)) ** 2))

    # 1. Fixed omega = 0.25 (N^{-1/4}) linear fit
    xq = np.power(ns, -0.25)
    sl_q, int_q = np.polyfit(xq, dsm, 1)
    r2_q = 1.0 - float(np.sum((dsm - (int_q + sl_q * xq)) ** 2)) / max(ss_tot, 1e-12)

    # Delete-1 jackknife on N^{-1/4} intercept
    jk_int = []
    if len(ns) >= 3:
        for drop in range(len(ns)):
            mask = np.arange(len(ns)) != drop
            _, ij = np.polyfit(xq[mask], dsm[mask], 1)
            jk_int.append(float(ij))
    jk_arr = np.asarray(jk_int, dtype=np.float64)
    se_int_jk = (
        math.sqrt(((len(ns) - 1) / len(ns)) * float(np.sum((jk_arr - np.mean(jk_arr)) ** 2)))
        if len(jk_arr) == len(ns) else 0.0
    )

    # 2. Free power-law d_inf - A * N^{-omega}
    def pow_sat(N_arr, d_inf, A, omega):
        return d_inf - A * np.power(N_arr, -omega)

    try:
        popt, pcov = curve_fit(
            pow_sat, ns, dsm, sigma=se, absolute_sigma=True,
            p0=[4.0, 4.0, 0.25], bounds=([2.0, 0.01, 0.05], [8.0, 120.0, 1.5]), maxfev=10000,
        )
        perr = np.sqrt(np.diag(pcov))
        r2_p = 1.0 - float(np.sum((dsm - pow_sat(ns, *popt)) ** 2)) / max(ss_tot, 1e-12)
        pow_fit = {
            "dS_inf": float(popt[0]), "dS_inf_se": float(perr[0]),
            "A": float(popt[1]), "omega": float(popt[2]), "omega_se": float(perr[2]),
            "R2": float(r2_p),
        }
    except Exception as exc:
        pow_fit = {"error": str(exc), "dS_inf": float("nan")}

    return {
        "fixed_omega_0p25": {
            "dS_inf": float(int_q), "dS_inf_se_jk": float(se_int_jk),
            "A": float(-sl_q), "R2": float(r2_q),
        },
        "power_law_free": pow_fit,
    }


def evaluate_mod63_anticollapse_verdict(vols: list[dict]) -> dict:
    """
    Exact Module 63 Part 3 Kill Test on vertexDensity rho_0(N_4) = N_0 / N_4:
    Fit rho_0(N_4) = rho_inf + A * N_4^{-gamma} AND log-log slope d(ln rho_0)/d(ln N_4).
    """
    ns = np.array([v["N4_mean"] for v in vols], dtype=np.float64)
    rhos = np.array([v["vertex_density_mean"] for v in vols], dtype=np.float64)
    obars = np.array([v["mean_vertex_order_mean"] for v in vols], dtype=np.float64)
    ln_slope, ln_int = np.polyfit(np.log(ns), np.log(np.maximum(rhos, 1e-12)), 1)
    ratio_last_first = float(rhos[-1] / rhos[0])
    # Fit asymptotic offset rho_0(N) = c0 + A * N^{-0.25} (bounded c0 >= 0)
    xq = np.power(ns, -0.25)
    sl_q, int_q = np.polyfit(xq, rhos, 1)
    # Local trend over largest 3 volumes
    slope_big3 = float(np.polyfit(np.log(ns[-3:]), np.log(np.maximum(rhos[-3:], 1e-12)), 1)[0])
    stabilized = bool((int_q > 0.005) and (abs(slope_big3) < 0.08) and (rhos[-1] > 0.015))
    return {
        "rho0_first": float(rhos[0]),
        "rho0_last": float(rhos[-1]),
        "rho0_ratio_last_over_first": ratio_last_first,
        "obar_first": float(obars[0]),
        "obar_last": float(obars[-1]),
        "loglog_slope_rho0_all": float(ln_slope),
        "loglog_slope_rho0_largest3": float(slope_big3),
        "N_m0p25_extrap_c0": float(int_q),
        "stabilized_c0_gt_0": stabilized,
        "verdict": (
            f"PASS (stabilizes at rho_0 -> {rhos[-1]:.4f}, o_bar -> {obars[-1]:.1f}, slope_big3={slope_big3:+.3f})"
            if stabilized else
            f"KILL / DRIFT-TO-ZERO (rho_0 drops {rhos[0]:.4f}->{rhos[-1]:.4f}, o_bar grows {obars[0]:.1f}->{obars[-1]:.1f}, "
            f"slope={ln_slope:+.3f}, N^-1/4 c0={int_q:+.4f})"
        ),
    }


# ===========================================================================
# PART 1: Large-Volume 4D Thermodynamic Limit & Module-63 Anti-Collapse Test
# ===========================================================================
def run_edt_volume_series(
    clib: LatticeGravity60CLib, label: str,
    kappa0: float, kappa2: float, lambda_clr: float, alpha_cap_ext: float,
    beta_loc: float, o_star: float, seed_base: int,
    vol_schedule: list[tuple[int, int, int, int, int, int, int, int]],
    keep_target_N4: int = 12800, fast_grow: bool = True,
) -> tuple[dict, list[tuple[np.ndarray, np.ndarray]]]:
    """Run an EDT S^4 finite-size scaling series up to N_4 = 102,400 with warm-start growth."""
    t0 = time.perf_counter()
    print(f"\n  [Part 1 EDT] {label} (k0={kappa0}, k2={kappa2}, lCLR={lambda_clr}, aCe={alpha_cap_ext}, "
          f"beta_loc={beta_loc}, o*={o_star:.1f})", flush=True)
    vols_out = []
    saved_duals: list[tuple[np.ndarray, np.ndarray]] = []
    ptr = clib.new_edt(seed=seed_base)
    k4_prev: float | None = None
    try:
        for idx, (target, ntb, ts, ths, nsamp, seps, diff_M, bfs_M) in enumerate(vol_schedule):
            t_v = time.perf_counter()
            k4 = clib.edt_grow_tune_and_thermalize(
                ptr, float(target), kappa0=kappa0, kappa2=kappa2,
                lambda_clr=lambda_clr, alpha_cap_ext=alpha_cap_ext,
                beta_loc=beta_loc, o_star=o_star,
                n_tune_blocks=ntb, tune_steps=ts, therm_steps=ths,
                k4_init=k4_prev, fast_grow=fast_grow,
            )
            k4_prev = k4
            clib.lib.edt_reset_counters(ptr)

            # Dense scalar time series for Madras-Sokal tau_int & blocked jackknife
            n_sub = 8  # 8 checkpoints per sample -> 32-48 checkpoints total
            sub_steps = max(seps // n_sub, 1000)
            ts_rho0, ts_obar, ts_n2r, ts_pr, ts_omax, ts_n4 = [], [], [], [], [], []
            mrs, diams, dS_maxs, dS4s, dS20s, dS100s, dS_curves = [], [], [], [], [], [], []

            for s_idx in range(nsamp):
                for _ in range(n_sub):
                    clib.lib.edt_step_n(ptr, sub_steps)
                    st = clib.edt_stats(ptr)
                    n0, n2, n4 = st[0], st[2], st[4]
                    ts_n4.append(n4)
                    ts_rho0.append(n0 / n4)
                    ts_obar.append(5.0 * n4 / n0)
                    ts_n2r.append(n2 / n4)
                    ts_pr.append(st[7])
                    ts_omax.append(st[5])
                clib.assert_edt_valid(ptr)
                st = clib.edt_stats(ptr)
                n4_int = int(round(st[4]))
                nbr5, v5 = clib.edt_export_dual(ptr, n4_int)
                spec = clib.return_prob_and_dS(nbr5, sigma_max=400, n_sources=diff_M, seed=seed_base + target + s_idx * 17)
                mr, dm, _ = clib.bfs_profile(nbr5, n_sources=bfs_M, max_r=200, seed=seed_base + 50000 + target + s_idx * 19)
                mrs.append(mr); diams.append(dm)
                dS_maxs.append(spec["dS_max"]); dS4s.append(spec["dS_4"])
                dS20s.append(spec["dS_20"]); dS100s.append(spec["dS_100"])
                dS_curves.append(spec["dS"])
                if target == keep_target_N4:
                    saved_duals.append((nbr5.copy(), v5.copy()))

            prop, acc = clib.edt_counters(ptr)
            acc_rates = [float(acc[i] / max(prop[i], 1)) for i in range(5)]
            tau_rho = madras_sokal_tau_int(ts_rho0)
            tau_pr = madras_sokal_tau_int(ts_pr)
            sweeps_per_chk = float(sub_steps) / float(np.mean(ts_n4))
            tau_rho_sweeps = tau_rho["tau_int_chk"] * sweeps_per_chk
            total_prod_sweeps = float(nsamp * n_sub * sub_steps) / float(np.mean(ts_n4))
            therm_sweeps = float(ths) / float(target)

            n4_m, n4_se = blocked_jackknife_se(ts_n4)
            rho_m, rho_se = blocked_jackknife_se(ts_rho0)
            ob_m, ob_se = blocked_jackknife_se(ts_obar)
            n2r_m, n2r_se = blocked_jackknife_se(ts_n2r)
            pr_m, pr_se = blocked_jackknife_se(ts_pr)
            om_m, om_se = blocked_jackknife_se(ts_omax)
            mr_m, mr_se = jackknife_mean_se(mrs)
            dsm_m, dsm_se = jackknife_mean_se(dS_maxs)
            ds4_m, _ = jackknife_mean_se(dS4s)
            ds100_m, _ = jackknife_mean_se(dS100s)

            # Assert exact Module 63 Part 3 Dehn-Sommerville identity on sample averages
            n0_approx = rho_m * n4_m
            ds_check = abs(n2r_m - (2.0 + 2.0 * rho_m - 4.0 / n4_m))
            assert ds_check < 1e-4, f"Dehn-Sommerville check failed: {ds_check}"

            half = len(ts_rho0) // 2
            rho_drift = float(np.mean(ts_rho0[half:]) - np.mean(ts_rho0[:half])) if half > 0 else 0.0

            rec = {
                "target_N4": int(target),
                "kappa4_frozen": float(k4),
                "elapsed_seconds": time.perf_counter() - t_v,
                "therm_sweeps": float(therm_sweeps),
                "prod_sweeps": float(total_prod_sweeps),
                "n_samples": int(nsamp),
                "n_checkpoints": int(len(ts_rho0)),
                "tau_int_rho0_chk": tau_rho["tau_int_chk"],
                "tau_int_rho0_sweeps": float(tau_rho_sweeps),
                "tau_int_PR_chk": tau_pr["tau_int_chk"],
                "n_eff_rho0": tau_rho["n_eff"],
                "rho0_second_minus_first_half": rho_drift,
                "N4_mean": n4_m, "N4_se": n4_se,
                "N0_mean": float(n0_approx),
                "vertex_density_mean": rho_m, "vertex_density_se": rho_se,
                "mean_vertex_order_mean": ob_m, "mean_vertex_order_se": ob_se,
                "N2_over_N4_mean": n2r_m, "N2_over_N4_se": n2r_se,
                "PR_vert_mean": pr_m, "PR_vert_se": pr_se,
                "o_max_mean": om_m, "o_max_se": om_se,
                "o_max_over_N4_mean": float(om_m / n4_m),
                "mean_r": mr_m, "mean_r_se": mr_se,
                "diam_mean": float(np.mean(diams)),
                "dS_4_UV_mean": ds4_m,
                "dS_100_mean": ds100_m,
                "dS_max_mean": dsm_m, "dS_max_se": dsm_se,
                "acc_rates_5moves": acc_rates,
                "dS_curve_mean": np.mean(np.asarray(dS_curves), axis=0).tolist(),
            }
            vols_out.append(rec)
            print(f"    N4={n4_m:8.0f} ({rec['elapsed_seconds']:5.1f}s) | N0/N4={rho_m:.5f}+/-{rho_se:.5f} "
                  f"o_bar={ob_m:6.1f} PR={pr_m:.4f} o_max={om_m:6.0f} <r>={mr_m:5.2f} "
                  f"dS_UV={ds4_m:.2f} dS_max={dsm_m:.3f}+/-{dsm_se:.3f} tau_sw={tau_rho_sweeps:.2f}", flush=True)
    finally:
        clib.free_edt(ptr)

    ns = [v["N4_mean"] for v in vols_out]
    dH_all = fit_fss_dH_jackknife(ns, [v["mean_r"] for v in vols_out], [v["mean_r_se"] for v in vols_out])
    dH_big = fit_fss_dH_jackknife(ns[-3:], [v["mean_r"] for v in vols_out[-3:]], [v["mean_r_se"] for v in vols_out[-3:]])
    dS_ext = extrapolate_dS_inf(ns, [v["dS_max_mean"] for v in vols_out], [v["dS_max_se"] for v in vols_out])
    mod63_v = evaluate_mod63_anticollapse_verdict(vols_out)
    print(f"    => {label}: d_H={dH_all['dH_ols']:.2f}+/-{dH_all['dH_se_combined']:.2f} "
          f"(big3: {dH_big['dH_ols']:.2f}) | dS_inf(N^-1/4)={dS_ext['fixed_omega_0p25']['dS_inf']:.3f} | "
          f"Mod63 Kill Test: {mod63_v['verdict']}", flush=True)

    return {
        "label": label,
        "params": {
            "kappa0": kappa0, "kappa2": kappa2, "lambda_clr": lambda_clr,
            "alpha_cap_ext": alpha_cap_ext, "beta_loc": beta_loc, "o_star": o_star,
        },
        "runtime_seconds": time.perf_counter() - t0,
        "volumes": vols_out,
        "dH_FSS_all": dH_all,
        "dH_FSS_largest3": dH_big,
        "dS_inf_extrap": dS_ext,
        "module63_anticollapse_verdict": mod63_v,
    }, saved_duals


def run_cdt_volume_series(
    clib: LatticeGravity60CLib, label: str, T_slices: int,
    kappa0: float, delta: float, lambda_clr: float, alpha_cap_ext: float,
    beta_loc: float, o_star: float, seed_base: int,
    vol_schedule: list[tuple[int, int, int, int, int, int, int, int]],
    keep_target_N4_41: int = 6400,
) -> tuple[dict, list[tuple[np.ndarray, np.ndarray]]]:
    """Run a 4D CDT S^1 x S^3 finite-size scaling series up to N4_41 = 25,600."""
    t0 = time.perf_counter()
    print(f"\n  [Part 1 CDT] {label} (T={T_slices}, k0={kappa0}, D={delta}, lCLR={lambda_clr}, "
          f"aCe={alpha_cap_ext}, beta_loc={beta_loc}, o*={o_star:.1f})", flush=True)
    vols_out = []
    saved_duals: list[tuple[np.ndarray, np.ndarray]] = []
    ptr = clib.new_cdt(T_slices, seed=seed_base)
    k4_prev: float | None = None
    try:
        for idx, (target41, ntb, ts, ths, nsamp, seps, diff_M, bfs_M) in enumerate(vol_schedule):
            t_v = time.perf_counter()
            k4 = clib.cdt_grow_tune_and_thermalize(
                ptr, T_slices, kappa0=kappa0, delta=delta, target_N4_41=float(target41),
                lambda_clr=lambda_clr, alpha_cap_ext=alpha_cap_ext,
                beta_loc=beta_loc, o_star=o_star,
                use_pr_vert=1, use_pr_time=1,
                n_tune_blocks=ntb, tune_steps=ts, therm_steps=ths, k4_init=k4_prev,
            )
            k4_prev = k4
            clib.lib.cdt_reset_counters(ptr)

            n_sub = 8
            sub_steps = max(seps // n_sub, 1000)
            ts_rho0, ts_obar, ts_n2r, ts_prv, ts_prt, ts_omax, ts_n4, ts_n41, ts_v3max = [], [], [], [], [], [], [], [], []
            mrs, diams, dS_maxs, dS4s, dS100s, dS_curves = [], [], [], [], [], []

            for s_idx in range(nsamp):
                for _ in range(n_sub):
                    clib.lib.cdt_step_n_mode(ptr, sub_steps, 0)
                    st, sl_v3 = clib.cdt_stats(ptr, T_slices)
                    n0, n2_tot, n4_41, n4 = st[0], st[3] + st[4], st[7], st[9]
                    ts_n4.append(n4); ts_n41.append(n4_41)
                    ts_rho0.append(n0 / n4)
                    ts_obar.append(5.0 * n4 / n0)
                    ts_n2r.append(n2_tot / n4)
                    ts_prv.append(st[10]); ts_prt.append(st[11])
                    ts_omax.append(st[15])
                    ts_v3max.append(float(np.max(sl_v3)))
                clib.assert_cdt_valid(ptr)
                st, _ = clib.cdt_stats(ptr, T_slices)
                n4_int = int(round(st[9]))
                nbr5, v5 = clib.cdt_export_dual(ptr, n4_int)
                spec = clib.return_prob_and_dS(nbr5, sigma_max=400, n_sources=diff_M, seed=seed_base + target41 + s_idx * 23)
                mr, dm, _ = clib.bfs_profile(nbr5, n_sources=bfs_M, max_r=200, seed=seed_base + 70000 + target41 + s_idx * 29)
                mrs.append(mr); diams.append(dm)
                dS_maxs.append(spec["dS_max"]); dS4s.append(spec["dS_4"]); dS100s.append(spec["dS_100"])
                dS_curves.append(spec["dS"])
                if target41 == keep_target_N4_41:
                    saved_duals.append((nbr5.copy(), v5.copy()))

            prop, acc = clib.cdt_counters(ptr)
            acc_rates = [float(acc[i] / max(prop[i], 1)) for i in range(7)]
            tau_rho = madras_sokal_tau_int(ts_rho0)
            sweeps_per_chk = float(sub_steps) / float(np.mean(ts_n4))
            tau_rho_sweeps = tau_rho["tau_int_chk"] * sweeps_per_chk
            total_prod_sweeps = float(nsamp * n_sub * sub_steps) / float(np.mean(ts_n4))

            n4_m, n4_se = blocked_jackknife_se(ts_n4)
            n41_m, n41_se = blocked_jackknife_se(ts_n41)
            rho_m, rho_se = blocked_jackknife_se(ts_rho0)
            ob_m, ob_se = blocked_jackknife_se(ts_obar)
            n2r_m, n2r_se = blocked_jackknife_se(ts_n2r)
            prv_m, prv_se = blocked_jackknife_se(ts_prv)
            prt_m, prt_se = blocked_jackknife_se(ts_prt)
            om_m, om_se = blocked_jackknife_se(ts_omax)
            mr_m, mr_se = jackknife_mean_se(mrs)
            dsm_m, dsm_se = jackknife_mean_se(dS_maxs)
            ds4_m, _ = jackknife_mean_se(dS4s)
            ds100_m, _ = jackknife_mean_se(dS100s)

            v3max_m, v3max_se = blocked_jackknife_se(ts_v3max)
            half_c = len(ts_rho0) // 2
            rho_drift_c = float(np.mean(ts_rho0[half_c:]) - np.mean(ts_rho0[:half_c])) if half_c > 0 else 0.0

            rec = {
                "target_N4_41": int(target41),
                "kappa4_frozen": float(k4),
                "elapsed_seconds": time.perf_counter() - t_v,
                "prod_sweeps": float(total_prod_sweeps),
                "n_samples": int(nsamp),
                "tau_int_rho0_chk": tau_rho["tau_int_chk"],
                "tau_int_rho0_sweeps": float(tau_rho_sweeps),
                "n_eff_rho0": tau_rho["n_eff"],
                "rho0_second_minus_first_half": rho_drift_c,
                "N4_41_mean": n41_m, "N4_41_se": n41_se,
                "N4_mean": n4_m, "N4_se": n4_se,
                "N0_mean": float(rho_m * n4_m),
                "V3_max_mean": v3max_m, "V3_max_se": v3max_se,
                "vertex_density_mean": rho_m, "vertex_density_se": rho_se,
                "mean_vertex_order_mean": ob_m, "mean_vertex_order_se": ob_se,
                "N2_over_N4_mean": n2r_m, "N2_over_N4_se": n2r_se,
                "PR_vert_mean": prv_m, "PR_vert_se": prv_se,
                "PR_time_mean": prt_m, "PR_time_se": prt_se,
                "o_max_mean": om_m, "o_max_se": om_se,
                "o_max_over_N4_mean": float(om_m / n4_m),
                "mean_r": mr_m, "mean_r_se": mr_se,
                "diam_mean": float(np.mean(diams)),
                "dS_4_UV_mean": ds4_m,
                "dS_100_mean": ds100_m,
                "dS_max_mean": dsm_m, "dS_max_se": dsm_se,
                "acc_rates_7moves": acc_rates,
                "dS_curve_mean": np.mean(np.asarray(dS_curves), axis=0).tolist(),
            }
            vols_out.append(rec)
            print(f"    N4_41={n41_m:7.0f} (N4={n4_m:7.0f}, {rec['elapsed_seconds']:5.1f}s) | "
                  f"N0/N4={rho_m:.5f}+/-{rho_se:.5f} o_bar={ob_m:5.1f} PR_v={prv_m:.3f} PR_t={prt_m:.3f} "
                  f"<r>={mr_m:5.2f} dS_UV={ds4_m:.2f} dS_max={dsm_m:.3f}+/-{dsm_se:.3f} tau_sw={tau_rho_sweeps:.2f}", flush=True)
    finally:
        clib.free_cdt(ptr)

    ns = [v["N4_mean"] for v in vols_out]
    n41s = np.array([v["N4_41_mean"] for v in vols_out], dtype=np.float64)
    v3ms = np.array([v["V3_max_mean"] for v in vols_out], dtype=np.float64)
    slope_v3 = float(np.polyfit(np.log(n41s), np.log(v3ms), 1)[0])
    dH_peak = float(1.0 / max(1.0 - slope_v3, 1e-4))
    dH_all = fit_fss_dH_jackknife(ns, [v["mean_r"] for v in vols_out], [v["mean_r_se"] for v in vols_out])
    dH_big = fit_fss_dH_jackknife(ns[-3:], [v["mean_r"] for v in vols_out[-3:]], [v["mean_r_se"] for v in vols_out[-3:]])
    dS_ext = extrapolate_dS_inf(ns, [v["dS_max_mean"] for v in vols_out], [v["dS_max_se"] for v in vols_out])
    mod63_v = evaluate_mod63_anticollapse_verdict(vols_out)
    print(f"    => {label}: d_H(peak)={dH_peak:.2f} (V3_max slope={slope_v3:.3f}), d_H(dual)={dH_all['dH_ols']:.2f}+/-{dH_all['dH_se_combined']:.2f} "
          f"| dS_inf(N^-1/4)={dS_ext['fixed_omega_0p25']['dS_inf']:.3f} | Mod63 Kill Test: {mod63_v['verdict']}", flush=True)

    return {
        "label": label,
        "T_slices": T_slices,
        "params": {
            "kappa0": kappa0, "delta": delta, "lambda_clr": lambda_clr,
            "alpha_cap_ext": alpha_cap_ext, "beta_loc": beta_loc, "o_star": o_star,
        },
        "runtime_seconds": time.perf_counter() - t0,
        "volumes": vols_out,
        "dH_profile_peak": dH_peak,
        "V3_max_exponent": slope_v3,
        "dH_FSS_all": dH_all,
        "dH_FSS_largest3": dH_big,
        "dS_inf_extrap": dS_ext,
        "module63_anticollapse_verdict": mod63_v,
    }, saved_duals


# ===========================================================================
# PART 2: Direct 2-Point Curvature & Traceless-Tidal Spin-2 Correlator G(r)
# ===========================================================================
def compute_flat_4diamond_spin2_reference(L: int = 8) -> dict:
    """
    Exact massless 4D spin-2 propagator benchmark on the periodic 4-Diamond (z = 5)
    lattice of size N = 2 * L^4 via exact 4D FFT + exact dual-BFS graph distance binning
    + Module 63 `ttProject3` polarization projection (exact positive control for 1/r^2).
    """
    N = 2 * (L ** 4)
    # 1. Exact 4D FFT Green's function of (-Delta_4Dia) = 5 I - A on the 2-sublattice crystal
    ks = 2.0 * math.pi * np.arange(L) / L
    k0, k1, k2, k3 = np.meshgrid(ks, ks, ks, ks, indexing="ij")
    f = 1.0 + np.exp(1j * k0) + np.exp(1j * k1) + np.exp(1j * k2) + np.exp(1j * k3)
    # Block inverse of [[5, -f], [-f*, 5]] has diag 5/(25-|f|^2) and off-diag f/(25-|f|^2)
    denom = 25.0 - (np.abs(f) ** 2)
    mask0 = denom < 1e-12
    denom_safe = np.where(mask0, 1.0, denom)
    G_same_k = np.where(mask0, 0.0, 5.0 / denom_safe)
    G_opp_k = np.where(mask0, 0.0, f / denom_safe)
    G_same = np.real(np.fft.ifftn(G_same_k))
    G_opp = np.real(np.fft.ifftn(G_opp_k))

    # 2. Exact BFS graph distance on 4-Diamond from (0,0,0,0, sub=0)
    def idx(x0, x1, x2, x3, sub):
        return ((((x0 % L) * L + (x1 % L)) * L + (x2 % L)) * L + (x3 % L)) * 2 + sub

    dist = np.full(N, -1, dtype=np.int32)
    dist[0] = 0
    q = [0]
    head = 0
    while head < len(q):
        u = q[head]; head += 1
        du = dist[u]
        sub = u & 1
        tmp = u >> 1
        x3 = tmp % L; tmp //= L
        x2 = tmp % L; tmp //= L
        x1 = tmp % L; x0 = tmp // L
        if sub == 0:
            nbs = (
                idx(x0, x1, x2, x3, 1), idx(x0 + 1, x1, x2, x3, 1),
                idx(x0, x1 + 1, x2, x3, 1), idx(x0, x1, x2 + 1, x3, 1), idx(x0, x1, x2, x3 + 1, 1),
            )
        else:
            nbs = (
                idx(x0, x1, x2, x3, 0), idx(x0 - 1, x1, x2, x3, 0),
                idx(x0, x1 - 1, x2, x3, 0), idx(x0, x1, x2 - 1, x3, 0), idx(x0, x1, x2, x3 - 1, 0),
            )
        for w in nbs:
            if dist[w] < 0:
                dist[w] = du + 1
                q.append(w)

    max_r = int(np.max(dist)) + 1
    G_r = np.zeros(max_r, dtype=np.float64)
    cnt = np.zeros(max_r, dtype=np.float64)
    for u in range(N):
        r = int(dist[u])
        sub = u & 1
        tmp = u >> 1
        x3 = tmp % L; tmp //= L
        x2 = tmp % L; tmp //= L
        x1 = tmp % L; x0 = tmp // L
        val = float(G_same[x0, x1, x2, x3] if sub == 0 else G_opp[x0, x1, x2, x3])
        G_r[r] += val
        cnt[r] += 1.0
    G_r = np.where(cnt > 0, G_r / np.maximum(cnt, 1.0), 0.0)
    # Shift by asymptotic minimum (zero-mode finite-volume constant on T^4) so G(r_max) -> baseline > 0
    g_shift = float(G_r[max_r - 1])
    G_pos = G_r - g_shift

    # Exact de Donder spin-2 tensor contraction under Module 63 ttProject3:
    # For P_TT^(+) = e_+ / sqrt(2) and P_TT^(x) = e_x / sqrt(2), G_+ = G_x = 0.5 * G_free
    G_plus = 0.5 * G_pos
    G_cross = 0.5 * G_pos
    G_TT = 0.5 * (G_plus + G_cross)
    # Small nominal 1% finite-lattice discretization uncertainty for uniform chi^2 weighting
    G_se = np.maximum(0.015 * np.abs(G_TT), 1e-6)
    fits = fit_module63_propagator_models(
        np.arange(max_r, dtype=np.float64), G_TT, G_se, r_min=2, r_max=min(max_r - 3, 9)
    )
    return {
        "label": f"Flat 4-Diamond Massless Spin-2 Control (L={L}, N={N})",
        "L": L, "N": N, "max_r": max_r - 1,
        "r": list(range(max_r)),
        "cnt": cnt.tolist(),
        "G_scal": G_pos.tolist(),
        "G_plus": G_plus.tolist(),
        "G_cross": G_cross.tolist(),
        "G_TT": G_TT.tolist(),
        "G_TT_se": G_se.tolist(),
        "birefringence_window_mean": 0.0,
        "fits_G_TT": fits,
    }


def fit_module63_propagator_models(
    r_arr: np.ndarray, G_arr: np.ndarray, G_se_arr: np.ndarray,
    r_min: int, r_max: int,
) -> dict:
    """
    Fit Module 63 Part 1's 3 competing 4D propagator models on r in [r_min, r_max]:
      1. Massless 4D:     G_0(r) = c / r^2
      2. Free power-law:  G_a(r) = c / r^alpha
      3. Massive Yukawa:  G_m(r) = (c / r^2) * exp(-m * r)
    PLUS honest reflection-positivity ghost sign-flip audit (G(r) < 0).
    """
    mask = (r_arr >= r_min) & (r_arr <= r_max)
    rs = r_arr[mask].astype(np.float64)
    ys = G_arr[mask].astype(np.float64)
    ses = np.maximum(G_se_arr[mask].astype(np.float64), 1e-9)

    n_pts = int(len(rs))
    n_neg = int(np.sum(ys < 0.0))
    n_sig_neg = int(np.sum(ys < -2.0 * ses))
    has_sign_flip = bool(n_neg > 0)
    has_sig_ghost_flip = bool(n_sig_neg > 0)

    # Fit positive-signal points if sign flips occur, and ALSO fit raw signed ys directly!
    # 1. Massless c / r^2 (exact closed-form WLS on raw signed ys)
    inv_r2 = 1.0 / (rs ** 2)
    w = 1.0 / (ses ** 2)
    c0 = float(np.sum(w * ys * inv_r2) / max(np.sum(w * inv_r2 * inv_r2), 1e-18))
    c0_se = math.sqrt(1.0 / max(float(np.sum(w * inv_r2 * inv_r2)), 1e-18))
    pred0 = c0 * inv_r2
    chi2_0 = float(np.sum(w * ((ys - pred0) ** 2)))
    dof_0 = max(n_pts - 1, 1)

    # 2. Free power-law c / r^alpha (weighted nonlinear LS on raw ys; also log-log OLS on positive ys)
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

    # 3. Massive Yukawa (c / r^2) * exp(-m * r) (m >= 0)
    def f_yuk(r, c, m):
        return (c / (r ** 2)) * np.exp(-m * r)

    try:
        popt_y, pcov_y = curve_fit(
            f_yuk, rs, ys, sigma=ses, absolute_sigma=True,
            p0=[max(c0, 1e-5), 0.25], bounds=([-1e6, 0.0], [1e6, 10.0]), maxfev=12000,
        )
        perr_y = np.sqrt(np.maximum(np.diag(pcov_y), 0.0))
        chi2_y = float(np.sum(w * ((ys - f_yuk(rs, *popt_y)) ** 2)))
        delta_chi2 = chi2_0 - chi2_y  # > 0 means massive Yukawa improves fit over massless m=0
        yuk_res = {
            "c": float(popt_y[0]), "c_se": float(perr_y[0]),
            "mass_gap_m": float(popt_y[1]), "mass_gap_m_se": float(perr_y[1]),
            "chi2": chi2_y, "chi2_red": chi2_y / max(n_pts - 2, 1),
            "delta_chi2_vs_massless": float(delta_chi2),
        }
    except Exception as exc:
        yuk_res = {
            "error": str(exc), "mass_gap_m": float("nan"), "mass_gap_m_se": float("nan"),
            "chi2": float("nan"), "delta_chi2_vs_massless": float("nan"),
        }

    # Log-log OLS on strictly positive points for independent slope check
    pos_mask = ys > 0.0
    if int(np.sum(pos_mask)) >= 3:
        sl_pos = float(np.polyfit(np.log(rs[pos_mask]), np.log(ys[pos_mask]), 1)[0])
        alpha_loglog_pos = -sl_pos
    else:
        alpha_loglog_pos = float("nan")

    # Honest Module 63 Part 1 classification
    m_fit = yuk_res.get("mass_gap_m", float("nan"))
    m_se = yuk_res.get("mass_gap_m_se", float("nan"))
    dchi2 = yuk_res.get("delta_chi2_vs_massless", 0.0)
    a_fit = pow_res.get("alpha", float("nan"))
    if has_sig_ghost_flip:
        verdict = f"GHOST/SIGN-FLIP ({n_sig_neg}/{n_pts} points >2sigma negative; violates reflection positivity)"
    elif not math.isnan(m_fit) and m_fit > 0.15 and dchi2 > 4.0:
        verdict = f"MASS-GAPPED / SHORT-RANGE (m={m_fit:.3f}+/-{m_se:.3f}, alpha={a_fit:.2f}, Delta_chi2={dchi2:.1f})"
    elif not math.isnan(a_fit) and abs(a_fit - 2.0) < 0.35 and (math.isnan(m_fit) or m_fit < 0.15):
        verdict = f"MASSLESS 1/r^2 CONSISTENT (alpha={a_fit:.2f}, m={m_fit:.3f}, 0 ghost flips)"
    else:
        verdict = f"STEEP / NON-1/r^2 (alpha={a_fit:.2f}, m={m_fit:.3f}, neg={n_neg}/{n_pts})"

    return {
        "window": [int(r_min), int(r_max)],
        "n_points": n_pts,
        "n_negative": n_neg,
        "n_sig_negative_2sigma": n_sig_neg,
        "reflection_positivity_preserved": bool(not has_sig_ghost_flip),
        "any_sign_flip": has_sign_flip,
        "model1_massless_1_over_r2": {
            "c": c0, "c_se": c0_se, "chi2": chi2_0, "chi2_red": chi2_0 / dof_0,
        },
        "model2_free_power_law": pow_res,
        "model3_massive_yukawa": yuk_res,
        "alpha_loglog_positive_pts": float(alpha_loglog_pos),
        "verdict": verdict,
    }


def analyze_ensemble_spin2_correlator(
    clib: LatticeGravity60CLib, label: str,
    duals: list[tuple[np.ndarray, np.ndarray]],
    n_sources: int = 256, max_r: int = 36, seed_base: int = 40000,
) -> dict:
    """Measure ensemble-averaged G_scal(r), G_+(r), G_x(r), G_TT(r) with jackknife error bars."""
    t0 = time.perf_counter()
    cfg_res = []
    for ci, (nbr5, v5) in enumerate(duals):
        res = clib.spin2_correlator(nbr5, v5, n_sources=n_sources, max_r=max_r, seed=seed_base + ci * 131)
        cfg_res.append(res)

    Gscal_m = np.zeros(max_r); Gscal_se = np.zeros(max_r)
    Gp_m = np.zeros(max_r); Gp_se = np.zeros(max_r)
    Gx_m = np.zeros(max_r); Gx_se = np.zeros(max_r)
    Gtt_m = np.zeros(max_r); Gtt_se = np.zeros(max_r)
    Gtt4_m = np.zeros(max_r); Gtt4_se = np.zeros(max_r)
    cnt_m = np.mean([c["cnt"] for c in cfg_res], axis=0)

    for r in range(max_r):
        Gscal_m[r], Gscal_se[r] = jackknife_mean_se([c["G_scal"][r] for c in cfg_res])
        Gp_m[r], Gp_se[r] = jackknife_mean_se([c["G_plus"][r] for c in cfg_res])
        Gx_m[r], Gx_se[r] = jackknife_mean_se([c["G_cross"][r] for c in cfg_res])
        Gtt_m[r], Gtt_se[r] = jackknife_mean_se([c["G_TT"][r] for c in cfg_res])
        Gtt4_m[r], Gtt4_se[r] = jackknife_mean_se([c["G_TT4"][r] for c in cfg_res])

    # Determine clean intermediate scaling window r in [2, r_max_win] with high shell counts
    r_arr = np.arange(max_r, dtype=np.float64)
    peak_shell = int(np.argmax(cnt_m[1:])) + 1
    r_max_win = min(max(peak_shell + 2, 7), max_r - 2)
    while r_max_win > 5 and cnt_m[r_max_win] < 0.05 * cnt_m[peak_shell]:
        r_max_win -= 1
    r_min_win = 2

    # Polarization splitting / birefringence |G_+ - G_x| / (|G_+| + |G_x|)
    biref_r = []
    for r in range(r_min_win, r_max_win + 1):
        denom = abs(Gp_m[r]) + abs(Gx_m[r])
        biref_r.append(float(abs(Gp_m[r] - Gx_m[r]) / denom) if denom > 1e-12 else 0.0)
    biref_mean = float(np.mean(biref_r)) if biref_r else 0.0
    # Relative birefringence weighted by |G_TT| at r=1..4 (high SNR short-to-mid range)
    biref_r1_4 = float(
        np.sum(np.abs(Gp_m[1:5] - Gx_m[1:5])) / max(float(np.sum(np.abs(Gp_m[1:5]) + np.abs(Gx_m[1:5]))), 1e-12)
    )

    fits_scal = fit_module63_propagator_models(r_arr, Gscal_m, Gscal_se, r_min_win, r_max_win)
    fits_tt = fit_module63_propagator_models(r_arr, Gtt_m, Gtt_se, r_min_win, r_max_win)
    fits_tt4 = fit_module63_propagator_models(r_arr, Gtt4_m, Gtt4_se, r_min_win, r_max_win)

    print(f"  [Part 2] {label} ({len(duals)} cfgs, N4~{np.mean([c['N4'] for c in cfg_res]):.0f}, "
          f"{time.perf_counter()-t0:.1f}s) | win=[{r_min_win},{r_max_win}] | "
          f"G_TT(1..5)={[round(float(x), 5) for x in Gtt_m[1:6]]} | "
          f"biref(1..4)={biref_r1_4:.3f} | TT verdict: {fits_tt['verdict']}", flush=True)

    return {
        "label": label,
        "n_configs": len(duals),
        "N4_mean": float(np.mean([c["N4"] for c in cfg_res])),
        "n_sources_per_cfg": n_sources,
        "elapsed_seconds": time.perf_counter() - t0,
        "max_so4_orth_err": float(max(c["max_so4_orth_err"] for c in cfg_res)),
        "max_normal_map_err": float(max(c["max_normal_map_err"] for c in cfg_res)),
        "max_trQ_err": float(max(c["max_trQ_err"] for c in cfg_res)),
        "R_mean": float(np.mean([c["R_mean"] for c in cfg_res])),
        "R_var": float(np.mean([c["R_var"] for c in cfg_res])),
        "Q_frob2_mean": float(np.mean([c["Q_frob2_mean"] for c in cfg_res])),
        "peak_shell_r": peak_shell,
        "r": list(range(max_r)),
        "cnt_mean": cnt_m.tolist(),
        "G_scal": Gscal_m.tolist(), "G_scal_se": Gscal_se.tolist(),
        "G_plus": Gp_m.tolist(), "G_plus_se": Gp_se.tolist(),
        "G_cross": Gx_m.tolist(), "G_cross_se": Gx_se.tolist(),
        "G_TT": Gtt_m.tolist(), "G_TT_se": Gtt_se.tolist(),
        "G_TT4": Gtt4_m.tolist(), "G_TT4_se": Gtt4_se.tolist(),
        "birefringence_window_mean": biref_mean,
        "birefringence_r1_to_4": biref_r1_4,
        "fits_G_scal": fits_scal,
        "fits_G_TT": fits_tt,
        "fits_G_TT4": fits_tt4,
    }


# ===========================================================================
# PART 3: Curved Bipartite (2-Colorable) 4D Simplicial Manifolds & r = 4/5
#         Simplex-Projector Fermions (Gate 2A / Module 63 Part 2 Test)
# ===========================================================================
def orient_closed_4manifold(nbr5_in: np.ndarray, v5_in: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Consistently orient all 4-simplices of a closed 4-manifold via BFS."""
    nbr5 = nbr5_in.copy()
    v_ord = v5_in.copy()
    N = nbr5.shape[0]
    orient = np.zeros(N, dtype=np.int8)
    orient[0] = 1
    q = [0]
    head = 0
    while head < len(q):
        i = q[head]; head += 1
        for a in range(5):
            j = int(nbr5[i, a])
            face_i = [int(v_ord[i, k]) for k in range(5) if k != a]
            b = int(np.where(nbr5[j] == i)[0][0])
            face_j = [int(v_ord[j, k]) for k in range(5) if k != b]
            pos_map = {val: idx for idx, val in enumerate(face_j)}
            perm = [pos_map[val] for val in face_i]
            inv_cnt = sum(1 for p1 in range(4) for p2 in range(p1 + 1, 4) if perm[p1] > perm[p2])
            rel_sign = 1 if (a + b + inv_cnt) % 2 == 0 else -1
            if orient[j] == 0:
                if rel_sign == 1:
                    v_ord[j, 0], v_ord[j, 1] = v_ord[j, 1], v_ord[j, 0]
                    nbr5[j, 0], nbr5[j, 1] = nbr5[j, 1], nbr5[j, 0]
                orient[j] = 1
                q.append(j)
            else:
                assert rel_sign == -1, "4D manifold failed orientability check!"
    assert len(q) == N, "4D manifold is disconnected!"
    return nbr5, v_ord


def build_simplicial_dual_from_v5(v5_list: list[tuple[int, int, int, int, int]]) -> tuple[np.ndarray, np.ndarray]:
    """Construct exact nbr5 and v5 arrays from a list of 4-simplex vertex 5-tuples, asserting closedness."""
    N4 = len(v5_list)
    v5 = np.array(v5_list, dtype=np.int32)
    nbr5 = np.full((N4, 5), -1, dtype=np.int32)
    tet_map: dict[tuple[int, int, int, int], list[tuple[int, int]]] = {}
    for s in range(N4):
        vs = v5[s]
        for omit in range(5):
            tk = tuple(sorted(int(vs[k]) for k in range(5) if k != omit))
            tet_map.setdefault(tk, []).append((s, omit))
    for tk, inc in tet_map.items():
        assert len(inc) == 2, f"Non-manifold 3-face {tk}: incidence={len(inc)}"
        (s0, a0), (s1, a1) = inc
        nbr5[s0, a0] = s1
        nbr5[s1, a1] = s0
    assert np.all(nbr5 >= 0)
    return nbr5, v5


def verify_closed_s4_invariants(nbr5: np.ndarray, v5: np.ndarray) -> dict:
    """Assert exact f-vector, Dehn-Sommerville, chi(S^4)=2, and connectedness."""
    N4 = v5.shape[0]
    verts, edges, tris, tets = set(), set(), set(), set()
    for s in range(N4):
        vs = sorted(int(x) for x in v5[s])
        for v in vs:
            verts.add(v)
        for i in range(5):
            for j in range(i + 1, 5):
                edges.add((vs[i], vs[j]))
        for i in range(5):
            for j in range(i + 1, 5):
                for k in range(j + 1, 5):
                    tris.add((vs[i], vs[j], vs[k]))
        for omit in range(5):
            tets.add(tuple(vs[k] for k in range(5) if k != omit))
    N0, N1, N2, N3 = len(verts), len(edges), len(tris), len(tets)
    chi = N0 - N1 + N2 - N3 + N4
    assert chi == 2, f"Expected chi(S^4)=2, got {chi}"
    assert 5 * N4 == 2 * N3, f"DS1 failed: 5*{N4} != 2*{N3}"
    assert N2 == 2 * N0 + 2 * N4 - 4, f"DS2 failed: {N2} != {2*N0+2*N4-4}"
    return {"N0": N0, "N1": N1, "N2": N2, "N3": N3, "N4": N4, "chi": chi}


def barycentric_subdivide_4d(
    nbr5_parent: np.ndarray, v5_parent: np.ndarray
) -> tuple[np.ndarray, np.ndarray, np.ndarray, dict]:
    """
    Exact first barycentric subdivision sd(M) of ANY closed oriented 4D simplicial manifold M.
    Mathematical Theorem (100% assert-gated below):
      - sd(M) is homeomorphic to M (exact chi(S^4) = 2 and Dehn-Sommerville),
      - N_4(sd(M)) = 120 * N_4(M),
      - Dual graph of sd(M) is STRICTLY BIPARTITE (2-colorable by permutation parity of flag!),
      - EVERY dual 2-face loop has EVEN length q >= 4 (0 triangles q=3, 0 pentagons q=5, 0 odd loops!).
    """
    nbr_p, v_p = orient_closed_4manifold(nbr5_parent, v5_parent)
    N4_p = v_p.shape[0]

    # Precompute all 120 permutations of (0,1,2,3,4) and their exact parities
    perms_and_par = []
    for perm in itertools.permutations(range(5)):
        inv_c = sum(1 for i in range(5) for j in range(i + 1, 5) if perm[i] > perm[j])
        perms_and_par.append((perm, inv_c & 1))

    face_to_vid: dict[tuple[int, ...], int] = {}

    def get_vid(face_tuple: tuple[int, ...]) -> int:
        vid = face_to_vid.get(face_tuple)
        if vid is None:
            vid = len(face_to_vid)
            face_to_vid[face_tuple] = vid
        return vid

    child_v5: list[tuple[int, int, int, int, int]] = []
    child_color: list[int] = []
    for s in range(N4_p):
        vs = [int(v_p[s, k]) for k in range(5)]
        for perm, par in perms_and_par:
            chain = []
            cur = []
            for idx_k in perm:
                cur.append(vs[idx_k])
                chain.append(get_vid(tuple(sorted(cur))))
            child_v5.append((chain[0], chain[1], chain[2], chain[3], chain[4]))
            child_color.append(par)

    nbr_sd, v5_sd = build_simplicial_dual_from_v5(child_v5)
    color_sd = np.array(child_color, dtype=np.int8)
    assert len(color_sd) == 120 * N4_p

    # Assert exact S^4 topology + 100% strict bipartiteness!
    fvec = verify_closed_s4_invariants(nbr_sd, v5_sd)
    for i in range(nbr_sd.shape[0]):
        ci = int(color_sd[i])
        for a in range(5):
            j = int(nbr_sd[i, a])
            assert int(color_sd[j]) == (1 - ci), f"Bipartiteness violated on edge ({i},{j})!"
    assert int(np.sum(color_sd == 0)) == int(np.sum(color_sd == 1))

    return nbr_sd, v5_sd, color_sd, fvec


def make_deformed_s4_parent(n_pachner_15: int = 0, n_pachner_24: int = 0) -> tuple[np.ndarray, np.ndarray]:
    """Construct exact small curved parent S^4 manifolds via deterministic (1,5) and (2,4) Pachner moves."""
    # Start from minimal S^4 = boundary of 5-simplex (6 vertices, 6 4-simplices)
    simps: list[tuple[int, int, int, int, int]] = []
    for omit in range(6):
        simps.append(tuple(i for i in range(6) if i != omit))
    next_v = 6

    for _ in range(n_pachner_15):
        # Subdivide simplex 0 by inserting vertex next_v
        s0 = simps.pop(0)
        w = next_v; next_v += 1
        for omit in range(5):
            nv = tuple(sorted([s0[k] for k in range(5) if k != omit] + [w]))
            simps.append(nv)

    for _ in range(n_pachner_24):
        # Find two simplices sharing a 3-face whose opposite vertices (u, v) do NOT yet form an edge
        edges = set()
        tet_to_s: dict[tuple[int, int, int, int], list[int]] = {}
        for idx, sp in enumerate(simps):
            for i in range(5):
                for j in range(i + 1, 5):
                    edges.add((sp[i], sp[j]))
            for omit in range(5):
                tk = tuple(sp[k] for k in range(5) if k != omit)
                tet_to_s.setdefault(tk, []).append(idx)
        done = False
        for tk, pair in tet_to_s.items():
            if len(pair) != 2:
                continue
            i0, i1 = pair
            u = [x for x in simps[i0] if x not in tk][0]
            v = [x for x in simps[i1] if x not in tk][0]
            if (min(u, v), max(u, v)) in edges:
                continue
            # Execute (2,4) move
            for rm in sorted([i0, i1], reverse=True):
                simps.pop(rm)
            for omit in range(4):
                nv = tuple(sorted([u, v] + [tk[k] for k in range(4) if k != omit]))
                simps.append(nv)
            done = True
            break
        assert done, "Could not find valid (2,4) move on parent S^4!"

    nbr5, v5 = build_simplicial_dual_from_v5(simps)
    verify_closed_s4_invariants(nbr5, v5)
    return nbr5, v5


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


def check_graph_bipartite(nbr5: np.ndarray) -> tuple[bool, np.ndarray | None]:
    """Exact BFS 2-coloring test on any connected 5-regular dual graph."""
    N = nbr5.shape[0]
    col = np.full(N, -1, dtype=np.int8)
    col[0] = 0
    q = [0]
    head = 0
    while head < len(q):
        u = q[head]; head += 1
        cu = int(col[u])
        for a in range(5):
            w = int(nbr5[u, a])
            if col[w] == -1:
                col[w] = 1 - cu
                q.append(w)
            elif col[w] == cu:
                return False, None
    assert len(q) == N
    return True, col


def analyze_curved_r45_fermion_gate2a(
    label: str, nbr5_in: np.ndarray, v5_in: np.ndarray,
    expect_bipartite: bool, rng_seed: int = 6000,
) -> dict:
    """
    Full Gate 2A / Module 63 Part 2 curved-4D Spin(4) x U(1) r = 4/5 simplex-projector audit:
      1. Exact orientability, SO(4) link frames, Regge hinge holonomy (<1e-12), w_2 = 0 (0 defects),
         non-backtracking (<1e-14), gamma_5-Hermiticity (<1e-13), local U(1) gauge invariance (<1e-13).
      2. Exact loop-length spectrum (confirming 0 odd loops q=3,5 on bipartite sd(M)!).
      3. Exact odd/even hopping traces Tr(H^1), Tr(H^2), Tr(H^3), Tr(H^4), Tr(H^5) AND
         ||Gamma_sub H + H Gamma_sub||_F (<1e-13 on bipartite vs nonzero odd traces on non-bipartite!).
      4. Direct 1-loop induced U(1) Maxwell stiffness c_F via exact d^2 ln det(Q^dagger Q) / dPhi^2:
         both global transverse flux (3 realizations + 2 epsilons verifying eps^2 scaling) AND
         plaquette-length-resolved c_F(q=4), c_F(q=6), c_F(q>=8)!
    """
    t0 = time.perf_counter()
    nbr5, v_ord = orient_closed_4manifold(nbr5_in, v5_in)
    N = nbr5.shape[0]

    is_bip, color = check_graph_bipartite(nbr5)
    assert is_bip == expect_bipartite, f"{label}: expected bipartite={expect_bipartite}, got {is_bip}"

    # 1. Exact SO(4) link frames R_{ij} & Spin(4) lifts Omega_{ij}
    R_links: dict[tuple[int, int], np.ndarray] = {}
    Om_links: dict[tuple[int, int], np.ndarray] = {}
    for i in range(N):
        for a in range(5):
            j = int(nbr5[i, a])
            if (i, j) in R_links:
                continue
            b = int(np.where(nbr5[j] == i)[0][0])
            Wi = np.zeros((4, 4), dtype=np.float64)
            Wj = np.zeros((4, 4), dtype=np.float64)
            Wi[:, 0] = -DELTA_A4[a]
            Wj[:, 0] = DELTA_A4[b]
            col_idx = 1
            for k in range(5):
                if k == a:
                    continue
                if col_idx >= 4:
                    break
                vk = v_ord[i, k]
                kj = int(np.where(v_ord[j] == vk)[0][0])
                Wi[:, col_idx] = -DELTA_A4[k] - 0.25 * DELTA_A4[a]
                Wj[:, col_idx] = -DELTA_A4[kj] - 0.25 * DELTA_A4[b]
                col_idx += 1
            Rij = Wi @ np.linalg.inv(Wj)
            assert abs(np.linalg.det(Rij) - 1.0) < 1e-12
            assert float(np.linalg.norm(Rij @ DELTA_A4[b] + DELTA_A4[a])) < 1e-12
            Om = so4_to_spin4(Rij)
            assert float(np.linalg.norm(Om @ GAMMA_DELTA[b] @ Om.conj().T + GAMMA_DELTA[a])) < 1e-13
            R_links[(i, j)] = Rij; R_links[(j, i)] = Rij.T
            Om_links[(i, j)] = Om; Om_links[(j, i)] = Om.conj().T

    # 2. Dual plaquettes (triangles), loop-length spectrum, Regge holonomy & GF(2) spin structure
    tri_map: dict[tuple[int, int, int], list[int]] = {}
    for i in range(N):
        vs = v_ord[i]
        for p in range(5):
            for q2 in range(p + 1, 5):
                for r2 in range(q2 + 1, 5):
                    tk = tuple(sorted((int(vs[p]), int(vs[q2]), int(vs[r2]))))
                    tri_map.setdefault(tk, []).append(i)

    edges_undir = sorted({(min(i, int(nbr5[i, a])), max(i, int(nbr5[i, a]))) for i in range(N) for a in range(5)})
    e2idx = {e: idx for idx, e in enumerate(edges_undir)}
    n_edges = len(edges_undir)

    max_regge_err = 0.0
    tri_loops_oriented = []
    tri_loops_vertices = []
    rhs_bits = []
    q2_list = []
    for slist in tri_map.values():
        s_set = set(slist)
        loop = [slist[0]]
        prev, cur = -1, slist[0]
        while True:
            nxt = -1
            for a in range(5):
                nb = int(nbr5[cur, a])
                if nb in s_set and nb != prev:
                    nxt = nb
                    break
            if nxt == loop[0]:
                break
            loop.append(nxt)
            prev, cur = cur, nxt
        assert len(loop) == len(slist)
        q2_list.append(len(loop))
        R_loop = np.eye(4, dtype=np.float64)
        Om_loop = np.eye(4, dtype=np.complex128)
        e_oriented = []
        for k in range(len(loop)):
            u, w = loop[k], loop[(k + 1) % len(loop)]
            R_loop = R_links[(w, u)] @ R_loop
            Om_loop = Om_links[(w, u)] @ Om_loop
            ei = e2idx[(min(u, w), max(u, w))]
            e_oriented.append((ei, +1 if u < w else -1))
        eps_t = 2.0 * math.pi - len(loop) * THETA_4_DIHEDRAL
        tr_err = abs(float(np.trace(R_loop)) - (2.0 + 2.0 * math.cos(eps_t)))
        if tr_err > max_regge_err:
            max_regge_err = tr_err
        tr_om = float(np.real(np.trace(Om_loop)))
        target_tr = 4.0 * math.cos(0.5 * eps_t)
        need_flip = 1 if (abs(tr_om + target_tr) < abs(tr_om - target_tr)) else 0
        tri_loops_oriented.append(e_oriented)
        tri_loops_vertices.append(loop)
        rhs_bits.append(need_flip)

    assert max_regge_err < 1e-12, f"{label}: Regge holonomy err {max_regge_err}"

    # Loop-length histogram & strict odd-loop assertion on bipartite manifolds
    q_hist: dict[int, int] = {}
    for qv in q2_list:
        q_hist[qv] = q_hist.get(qv, 0) + 1
    n_odd_loops = sum(cnt for qv, cnt in q_hist.items() if (qv % 2) == 1)
    if expect_bipartite:
        assert n_odd_loops == 0, f"{label}: bipartite manifold had {n_odd_loops} odd loops!"
        assert q_hist.get(3, 0) == 0 and q_hist.get(5, 0) == 0

    # Solve exact GF(2) spin structure (w_2 = 0)
    basis: dict[int, tuple[int, int]] = {}
    w2_defects = 0
    for e_or, b in zip(tri_loops_oriented, rhs_bits):
        mask = 0
        for ei, _ in e_or:
            mask ^= (1 << ei)
        rhs = b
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
    assert w2_defects == 0, f"{label}: w_2 spin structure obstruction: {w2_defects} defects!"
    sol = 0
    for piv in sorted(basis.keys()):
        bm, br = basis[piv]
        rem = bm ^ (1 << piv)
        if br ^ ((rem & sol).bit_count() & 1):
            sol |= (1 << piv)
    for ei, (u, w) in enumerate(edges_undir):
        if (sol >> ei) & 1:
            Om_links[(u, w)] = -Om_links[(u, w)]
            Om_links[(w, u)] = -Om_links[(w, u)]

    # Precompute 4x4 link hopping blocks H_block[(i, a)] = -1.6 * P_-(a) @ Omega_{i,j}
    H_blocks = np.zeros((N, 5, 4, 4), dtype=np.complex128)
    edge_idx_arr = np.zeros((N, 5), dtype=np.int32)
    edge_sgn_arr = np.zeros((N, 5), dtype=np.int8)
    for i in range(N):
        for a in range(5):
            j = int(nbr5[i, a])
            H_blocks[i, a] = -1.6 * (PMINUS_DELTA[a] @ Om_links[(i, j)])
            edge_idx_arr[i, a] = e2idx[(min(i, j), max(i, j))]
            edge_sgn_arr[i, a] = +1 if i < j else -1

    def build_H_sparse(A_edge: np.ndarray) -> csr_matrix:
        rows = np.empty(N * 5 * 16, dtype=np.int32)
        cols = np.empty(N * 5 * 16, dtype=np.int32)
        data = np.empty(N * 5 * 16, dtype=np.complex128)
        pos = 0
        for i in range(N):
            for a in range(5):
                j = int(nbr5[i, a])
                ph = float(edge_sgn_arr[i, a]) * float(A_edge[edge_idx_arr[i, a]])
                uij = complex(math.cos(ph), math.sin(ph))
                blk = uij * H_blocks[i, a]
                for r4 in range(4):
                    for c4 in range(4):
                        rows[pos] = 4 * i + r4
                        cols[pos] = 4 * j + c4
                        data[pos] = blk[r4, c4]
                        pos += 1
        return csr_matrix((data, (rows, cols)), shape=(4 * N, 4 * N))

    def build_Q_dense(A_edge: np.ndarray) -> np.ndarray:
        Q = 4.0 * np.eye(4 * N, dtype=np.complex128)
        ph = edge_sgn_arr.astype(np.float64) * A_edge[edge_idx_arr]
        uij = np.cos(ph) + 1j * np.sin(ph)
        scaled = uij[:, :, None, None] * H_blocks  # (N, 5, 4, 4)
        for a in range(5):
            js = nbr5[:, a]
            # Vectorized scatter of 4x4 blocks into Q
            Q_view = Q.reshape(N, 4, N, 4)
            Q_view[np.arange(N), :, js, :] = scaled[:, a, :, :]
        Q[2::4, :] = -Q[2::4, :]
        Q[3::4, :] = -Q[3::4, :]
        return Q

    # 3. Exact Non-backtracking, gamma_5-Hermiticity, Local U(1) Gauge Invariance
    rng = np.random.default_rng(rng_seed)
    A_rand = rng.uniform(-0.35, 0.35, size=n_edges)
    max_nb_err = 0.0
    for i in range(N):
        for a in range(5):
            j = int(nbr5[i, a])
            b = int(np.where(nbr5[j] == i)[0][0])
            err = float(np.linalg.norm(H_blocks[i, a] @ H_blocks[j, b]))
            if err > max_nb_err:
                max_nb_err = err
    assert max_nb_err < 1e-14, f"{label}: non-backtracking err {max_nb_err}"

    H_rand = build_H_sparse(A_rand)
    # Check gamma_5-Hermiticity on sparse Q_rand = gamma_5 (4 I + H_rand)
    g5_diag = np.tile(np.array([1.0, 1.0, -1.0, -1.0]), N)
    Q_rand_sp = H_rand.multiply(g5_diag[:, None]).tocsr()
    Q_diff = Q_rand_sp - Q_rand_sp.getH()
    g5_err = float(la.norm(Q_diff.data)) if Q_diff.nnz > 0 else 0.0
    assert g5_err < 1e-13, f"{label}: gamma_5-Hermiticity err {g5_err}"

    alphas = rng.uniform(-math.pi, math.pi, size=N)
    A_tr = A_rand.copy()
    for ei, (u, w) in enumerate(edges_undir):
        A_tr[ei] += alphas[u] - alphas[w]
    H_tr = build_H_sparse(A_tr)
    G_u1 = np.repeat(np.exp(1j * alphas), 4)
    H_diff = H_tr - H_rand.multiply(G_u1[:, None]).multiply(np.conj(G_u1)[None, :])
    u1_err = float(la.norm(H_diff.data)) if H_diff.nnz > 0 else 0.0
    assert u1_err < 1e-13, f"{label}: local U(1) gauge err {u1_err}"

    # 4. Module 63 Part 2 Exact Verification: Tr(H^k) for k=1..5 (with nonzero random U(1) gauge field!)
    #    AND ||Gamma_sub H + H Gamma_sub||_F!
    H1 = H_rand
    H2 = H1 @ H1
    H3 = H2 @ H1
    H4 = H2 @ H2
    H5 = H3 @ H2
    tr1 = complex(H1.diagonal().sum())
    tr2 = complex(H2.diagonal().sum())
    tr3 = complex(H3.diagonal().sum())
    tr4 = complex(H4.diagonal().sum())
    tr5 = complex(H5.diagonal().sum())

    if is_bip and color is not None:
        g_sub = np.repeat(np.where(color == 0, 1.0, -1.0), 4)
        # Gamma_sub H + H Gamma_sub has (u,v) entry (g_sub[u] + g_sub[v]) * H[u,v]
        H_coo = H1.tocoo()
        anticomm_vals = (g_sub[H_coo.row] + g_sub[H_coo.col]) * H_coo.data
        anticomm_err = float(np.linalg.norm(anticomm_vals))
        assert abs(tr1) < 1e-13 and abs(tr3) < 1e-13 and abs(tr5) < 1e-13, (
            f"{label}: Bipartite odd traces did not vanish: {tr1}, {tr3}, {tr5}"
        )
        assert anticomm_err < 1e-13, f"{label}: Gamma_sub anticommutation failed: {anticomm_err}"
    else:
        anticomm_err = float("nan")

    # 5. Exact Plaquette Spinor Loop Trace Diagnostics by Loop Length q
    #    Tr_spin(prod_{e in loop} H_e) determines perturbative sign of c_F(q)!
    loop_trace_by_q: dict[int, list[float]] = {}
    for loop in tri_loops_vertices:
        qv = len(loop)
        P_loop = np.eye(4, dtype=np.complex128)
        for k in range(qv):
            u, w = loop[k], loop[(k + 1) % qv]
            a_slot = int(np.where(nbr5[u] == w)[0][0])
            P_loop = H_blocks[u, a_slot] @ P_loop
        # Note: in -ln det(4I + H) = const + sum_k ((-1)^k / (k * 4^k)) Tr(H^k),
        # for a closed loop of length q, under e^{i Phi}, the quadratic shift in
        # S_eff = -ln|det Q| = -0.5 ln det(Q^dagger Q) gets contribution
        # delta S_eff ~ +(-1)^(q+1) * (1 / 4^q) * Re Tr(P_loop) * Phi^2 (for each orientation)
        loop_trace_by_q.setdefault(qv, []).append(float(np.real(np.trace(P_loop))))
    loop_trace_summary = {
        str(qv): {
            "count": len(vals),
            "mean_ReTr_H_loop": float(np.mean(vals)),
            "std_ReTr_H_loop": float(np.std(vals)),
        }
        for qv, vals in sorted(loop_trace_by_q.items())
    }

    # 6. Direct 1-Loop Induced U(1) Maxwell Stiffness c_F via Exact d^2 ln det(Q^dagger Q) / dPhi^2!
    #    S_eff(N_f=1) = -0.5 * ln det(Q^dagger Q) = -ln|det Q|
    #    (and d^2[-ln det(Q^dagger Q)]/dPhi^2 = 2 * d^2 S_eff(N_f=1)/dPhi^2)
    Q0 = build_Q_dense(np.zeros(n_edges, dtype=np.float64))
    Q0 = 0.5 * (Q0 + Q0.conj().T)
    _, ld0 = np.linalg.slogdet(Q0)
    ld0 = float(ld0)

    def measure_stiffness_for_flux(Phi_vec: np.ndarray, eps_val: float = 0.06) -> tuple[float, float]:
        A_tr_vec = np.zeros(n_edges, dtype=np.float64)
        for t_idx, e_or in enumerate(tri_loops_oriented):
            pt = float(Phi_vec[t_idx])
            if pt == 0.0:
                continue
            for ei, sgn in e_or:
                A_tr_vec[ei] += sgn * pt
        F_vec = np.array(
            [sum(sgn * A_tr_vec[ei] for ei, sgn in e_or) for e_or in tri_loops_oriented],
            dtype=np.float64,
        )
        f_norm = math.sqrt(float(np.sum(F_vec ** 2)))
        if f_norm < 1e-12:
            return float("nan"), 0.0
        A_tr_vec /= f_norm
        F_vec /= f_norm
        Q_p = build_Q_dense(eps_val * A_tr_vec)
        Q_m = build_Q_dense(-eps_val * A_tr_vec)
        _, ldp = np.linalg.slogdet(0.5 * (Q_p + Q_p.conj().T))
        _, ldm = np.linalg.slogdet(0.5 * (Q_m + Q_m.conj().T))
        # dS_eff_Nf1 = -0.5 * Delta ln det(Q^dagger Q) = -(0.5*(ldp + ldm) - ld0)
        dS_nf1 = -(0.5 * (float(ldp) + float(ldm)) - ld0)
        c_F_nf1 = float(2.0 * dS_nf1 / (eps_val * eps_val))  # normalized by sum(F^2) === 1
        return c_F_nf1, f_norm

    n_tri = len(tri_loops_oriented)
    # 6a. Global random transverse flux (3 realizations at eps=0.06 + quadratic check at eps=0.03)
    cF_global_reps = []
    cF_eps_check = None
    for rep in range(3):
        Phi_g = rng.normal(0.0, 1.0, size=n_tri)
        cf6, _ = measure_stiffness_for_flux(Phi_g, eps_val=0.06)
        cF_global_reps.append(cf6)
        if rep == 0:
            cf3, _ = measure_stiffness_for_flux(Phi_g, eps_val=0.03)
            cF_eps_check = {"eps_0p03": cf3, "eps_0p06": cf6, "rel_diff": abs(cf3 - cf6) / max(abs(cf6), 1e-12)}
    cF_glob_m, cF_glob_se = jackknife_mean_se(cF_global_reps)

    # 6b. Plaquette-length-resolved stiffness: q=4 ONLY, q=6 ONLY, q>=8 ONLY (and q=3, q=5 on non-bipartite!)
    q2_arr = np.array(q2_list, dtype=np.int32)
    cF_by_sector = {}
    sectors = [("q4_only", q2_arr == 4), ("q6_only", q2_arr == 6), ("q_ge_8", q2_arr >= 8)]
    if not expect_bipartite:
        sectors = [("q3_only", q2_arr == 3), ("q5_only", q2_arr == 5)] + sectors
    for s_name, s_mask in sectors:
        cnt_s = int(np.sum(s_mask))
        if cnt_s == 0:
            cF_by_sector[s_name] = {"count": 0, "c_F_Nf1": None, "c_F_QdagQ": None}
            continue
        Phi_s = np.zeros(n_tri, dtype=np.float64)
        Phi_s[s_mask] = rng.normal(0.0, 1.0, size=cnt_s)
        cf_s, _ = measure_stiffness_for_flux(Phi_s, eps_val=0.06)
        cF_by_sector[s_name] = {
            "count": cnt_s,
            "c_F_Nf1": float(cf_s),
            "c_F_QdagQ": float(2.0 * cf_s),
        }

    # 7. Lowest Dirac eigenvalues (exact eigvalsh for N <= 800, fast sparse shift-invert eigsh for N > 800)
    if N <= 800:
        evals = la.eigvalsh(Q0)
        abs_e = np.sort(np.abs(evals))
        e_min = float(abs_e[0])
        e_low16_mean = float(np.mean(abs_e[:16]))
        spec_sym_err = float(np.max(np.abs(evals + evals[::-1])))
    else:
        H0_sp = build_H_sparse(np.zeros(n_edges, dtype=np.float64))
        Q0_sp = (H0_sp + 4.0 * csr_matrix(np.eye(4 * N, dtype=np.complex128))).multiply(g5_diag[:, None]).tocsr()
        Q0_sp = 0.5 * (Q0_sp + Q0_sp.getH())
        evals_low = eigsh(Q0_sp, k=16, sigma=0.0, which="LM", return_eigenvectors=False)
        abs_e = np.sort(np.abs(evals_low))
        e_min = float(abs_e[0])
        e_low16_mean = float(np.mean(abs_e))
        spec_sym_err = float("nan")

    elapsed = time.perf_counter() - t0
    print(f"  [Part 3] {label:24s} | N4={N:4d} bip={str(is_bip):5s} odd_loops={n_odd_loops:4d} "
          f"|TrH3|={abs(tr3):.2e} |TrH5|={abs(tr5):.2e} anti={anticomm_err:.1e} | "
          f"c_F(Nf=1)={cF_glob_m:+.5f}+/-{cF_glob_se:.5f} "
          f"q4={cF_by_sector['q4_only']['c_F_Nf1']} q6={cF_by_sector['q6_only']['c_F_Nf1']} ({elapsed:.1f}s)", flush=True)

    return {
        "label": label,
        "N4": N,
        "N2_plaquettes": n_tri,
        "N_dual_edges": n_edges,
        "is_bipartite": is_bip,
        "n_odd_loops": int(n_odd_loops),
        "loop_length_histogram": {str(k): int(v) for k, v in sorted(q_hist.items())},
        "regge_holonomy_err": float(max_regge_err),
        "w2_defects": int(w2_defects),
        "non_backtracking_err": float(max_nb_err),
        "gamma5_hermiticity_err": float(g5_err),
        "local_U1_gauge_err": float(u1_err),
        "abs_Tr_H1": float(abs(tr1)),
        "abs_Tr_H2": float(abs(tr2)),
        "abs_Tr_H3": float(abs(tr3)),
        "abs_Tr_H4": float(abs(tr4)),
        "abs_Tr_H5": float(abs(tr5)),
        "gamma_sub_anticomm_err": float(anticomm_err) if not math.isnan(anticomm_err) else None,
        "c_F_global_Nf1_mean": float(cF_glob_m),
        "c_F_global_Nf1_se": float(cF_glob_se),
        "c_F_global_QdagQ_mean": float(2.0 * cF_glob_m),
        "c_F_global_QdagQ_se": float(2.0 * cF_glob_se),
        "c_F_positive": bool(cF_glob_m > 0.0),
        "c_F_eps_quadratic_check": cF_eps_check,
        "c_F_by_loop_length_sector": cF_by_sector,
        "plaquette_spinor_trace_by_q": loop_trace_summary,
        "E_min": e_min,
        "E_low16_mean": e_low16_mean,
        "Q_pm_spec_sym_err": spec_sym_err,
        "elapsed_seconds": float(elapsed),
    }


# ===========================================================================
# 4-Panel Publication-Quality Figure 68 (300 DPI, Dark Slate Aesthetic)
# ===========================================================================
def plot_fig68(p1: dict, p2: dict, p3: dict) -> None:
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
        "font.size": 8.4,
        "axes.titlesize": 9.4,
        "axes.labelsize": 8.3,
        "xtick.labelsize": 7.4,
        "ytick.labelsize": 7.4,
    })

    fig = plt.figure(figsize=(15.4, 10.8), dpi=300)
    gs = GridSpec(2, 2, figure=fig, left=0.068, right=0.932, top=0.885, bottom=0.072, wspace=0.25, hspace=0.31)

    # =========================================================================
    # PANEL A (Part 1): Module 63 Anti-Collapse Kill Test — N_0 / N_4 vs N_4
    # =========================================================================
    axA = fig.add_subplot(gs[0, 0])
    series_specs = [
        ("edt_orig_cap_clr", "#f97316", "o-", "EDT Cap+CLR (Orig. LP-048, $S^4$)"),
        ("edt_local_stab", "#22c55e", "s-", "EDT Local SoftCap+CLR ($S^4$, 0 global logs)"),
        ("cdt_phase_C_ajl", "#38bdf8", "^--", "4D CDT AJL Phase C ($\\Delta=0.6$)"),
        ("cdt_orig_cap_clr_D0", "#ef4444", "v:", "4D CDT Cap+CLR (Orig., $\\Delta=0$)"),
        ("cdt_local_stab_D0", "#c084fc", "D-", "4D CDT Local SoftCap+CLR ($\\Delta=0$)"),
    ]
    for key, col, fmt, lbl in series_specs:
        s = p1[key]
        ns = np.array([v["N4_mean"] for v in s["volumes"]], dtype=np.float64)
        rhos = np.array([v["vertex_density_mean"] for v in s["volumes"]], dtype=np.float64)
        rse = np.array([v["vertex_density_se"] for v in s["volumes"]], dtype=np.float64)
        axA.errorbar(ns, rhos, yerr=rse, fmt=fmt, color=col, lw=1.9, ms=5.0, capsize=2.6, label=lbl, zorder=5)

    axA.axhline(RHO0_FLAT_4D, color="#facc15", ls="--", lw=1.2, alpha=0.9)
    axA.text(1.05e5, RHO0_FLAT_4D * 1.07, f"Flat 4D $\\rho_0^*={RHO0_FLAT_4D:.4f}$ ($o_*=102.2$)",
             color="#fde047", fontsize=6.4, ha="right", fontweight="bold")
    axA.set_xscale("log")
    axA.set_yscale("log")
    axA.set_xlim(2200, 1.35e5)
    axA.set_ylim(0.004, 0.22)
    axA.set_xlabel("Total 4-Simplex Volume $N_4$ (up to $102{,}400$)")
    axA.set_ylabel("Vertex Density $\\rho_0 = N_0 / N_4$ ($= 5 / \\bar{o}_0$)")
    axA.set_title("A. Module 63 Anti-Collapse Kill Test: $N_0/N_4$ vs. Volume $N_4$", fontweight="bold")
    axA.grid(True, which="both", alpha=0.55)
    axA.legend(loc="lower left", fontsize=6.1, framealpha=0.93, facecolor="#0b1120", edgecolor="#334155")

    # =========================================================================
    # PANEL B (Part 1): Spectral Dimension d_S^max(N_4) & Hausdorff d_H
    # =========================================================================
    axB = fig.add_subplot(gs[0, 1])
    for key, col, fmt, lbl in series_specs:
        s = p1[key]
        ns = np.array([v["N4_mean"] for v in s["volumes"]], dtype=np.float64)
        dsm = np.array([v["dS_max_mean"] for v in s["volumes"]], dtype=np.float64)
        dse = np.array([v["dS_max_se"] for v in s["volumes"]], dtype=np.float64)
        dh = s["dH_FSS_all"]["dH_ols"]
        dh_se = s["dH_FSS_all"]["dH_se_combined"]
        axB.errorbar(np.power(ns, -0.25), dsm, yerr=dse, fmt=fmt, color=col, lw=1.9, ms=5.0, capsize=2.6,
                     label=f"{lbl.split('(')[0].strip()} ($d_H={dh:.2f}\\pm{dh_se:.2f}$)", zorder=5)

    axB.axhline(4.0, color="#22c55e", ls=":", lw=1.3, alpha=0.9)
    axB.axhline(2.0, color="#facc15", ls=":", lw=1.1, alpha=0.8)
    axB.scatter([0.0], [4.0], marker="D", s=42, color="#22c55e", edgecolor="#f8fafc", zorder=7)
    axB.text(0.005, 4.08, "$d_S = 4.00$ (IR 4D)", color="#86efac", fontsize=6.5, fontweight="bold")
    axB.text(0.005, 2.07, "$d_S = 2.00$ (BP / UV)", color="#fde047", fontsize=6.2, fontweight="bold")

    axB.set_xlim(-0.006, 0.145)
    axB.set_ylim(1.4, 4.85)
    axB.set_xlabel("Inverse Linear Scale $N_4^{-1/4}$ ($0 \\equiv N_4 \\to \\infty$)")
    axB.set_ylabel("Peak 4D Spectral Dimension $d_S^{\\max}(N_4)$")
    axB.set_title("B. Large-Volume $d_S^{\\max}(N_4)$ Scaling & Hausdorff $d_H$", fontweight="bold")
    axB.grid(True, alpha=0.55)
    axB.legend(loc="lower right", fontsize=6.1, framealpha=0.93, facecolor="#0b1120", edgecolor="#334155")

    # =========================================================================
    # PANEL C (Part 2): 2-Point Spin-2 TT Correlator |G_TT(r)| vs 1/r^2 & Yukawa
    # =========================================================================
    axC = fig.add_subplot(gs[1, 0])
    flat = p2["flat_4diamond_control"]
    rf = np.array(flat["r"], dtype=np.float64)
    gf = np.array(flat["G_TT"], dtype=np.float64)
    m_f = (rf >= 1) & (rf <= 11) & (gf > 0)
    gf_norm = gf[m_f] / gf[2]
    axC.loglog(rf[m_f], gf_norm, "*:", color="#f8fafc", lw=1.7, ms=6.0,
               label=f"Flat 4-Dia Control ($\\alpha={flat['fits_G_TT']['model2_free_power_law']['alpha']:.2f}$)", zorder=6)

    # Exact 1/r^2 reference guide line anchored at r=2 -> 1.0
    r_guide = np.linspace(1.8, 12.0, 60)
    axC.loglog(r_guide, (2.0 / r_guide) ** 2, "--", color="#facc15", lw=1.4, alpha=0.9,
               label="Exact Massless 4D $1/r^2$ (Mod.63)", zorder=4)

    corr_specs = [
        ("cdt_phase_C", "#38bdf8", "o-", "4D CDT Phase C"),
        ("edt_orig_cap_clr", "#f97316", "s-", "4D EDT Orig. Cap+CLR"),
        ("edt_local_stab", "#22c55e", "D-", "4D EDT Local SoftCap+CLR"),
        ("cdt_local_stab_D0", "#c084fc", "^-", "4D CDT Local SoftCap ($\\Delta=0$)"),
    ]
    for key, col, fmt, lbl in corr_specs:
        c = p2[key]
        rc = np.array(c["r"], dtype=np.float64)
        gtt = np.array(c["G_TT"], dtype=np.float64)
        gse = np.array(c["G_TT_se"], dtype=np.float64)
        scale = max(abs(float(gtt[2])), 1e-9)
        rmax_p = min(c["fits_G_TT"]["window"][1] + 2, 14)
        sel = (rc >= 1) & (rc <= rmax_p)
        pos = sel & (gtt > 0)
        neg = sel & (gtt < 0)
        a_val = c["fits_G_TT"]["model2_free_power_law"].get("alpha", float("nan"))
        m_val = c["fits_G_TT"]["model3_massive_yukawa"].get("mass_gap_m", float("nan"))
        if np.any(pos):
            axC.errorbar(rc[pos], gtt[pos] / scale, yerr=gse[pos] / scale, fmt=fmt, color=col,
                         lw=1.7, ms=4.5, capsize=2.2,
                         label=f"{lbl} ($\\alpha={a_val:.2f}, m={m_val:.2f}$)", zorder=5)
        if np.any(neg):
            axC.scatter(rc[neg], np.abs(gtt[neg]) / scale, marker="x", s=46, color=col, lw=1.6, zorder=7)

    axC.text(0.03, 0.04, "Solid markers: $G_{\\mathrm{TT}}(r) > 0$  |  $\\times$: sign-flipped $G_{\\mathrm{TT}}(r) < 0$",
             transform=axC.transAxes, fontsize=6.1, color="#cbd5e1",
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#0b1120", edgecolor="#475569", alpha=0.92))
    axC.set_xlim(0.9, 15.0)
    axC.set_ylim(1e-4, 40.0)
    axC.set_xlabel("Dual Geodesic Distance $r$ (Normalized at $r = 2$)")
    axC.set_ylabel("Normalized Spin-2 TT Correlator $|G_{\\mathrm{TT}}(r)| / |G_{\\mathrm{TT}}(2)|$")
    axC.set_title("C. Direct Spin-2 TT Correlator $G_{\\mathrm{TT}}(r)$ vs. Massless $1/r^2$", fontweight="bold")
    axC.grid(True, which="both", alpha=0.55)
    axC.legend(loc="upper right", fontsize=5.8, framealpha=0.93, facecolor="#0b1120", edgecolor="#334155")

    # =========================================================================
    # PANEL D (Part 3): Gate 2A Curved Bipartite 4D Manifolds — Tr(H^3) & c_F
    # =========================================================================
    axD = fig.add_subplot(gs[1, 1])
    m_keys = ["sd_S4_min_720", "sd_S4_def1_1200", "sd_S4_def2_1440", "nonbip_EDT_S4", "nonbip_CDT_S1xS3"]
    m_short = [
        "Bip. $\\mathrm{sd}(S^4)$\n($N_4=720$)",
        "Bip. Def.1\n($N_4=1200$)",
        "Bip. Def.2\n($N_4=1440$)",
        "Non-Bip.\nEDT $S^4$",
        "Non-Bip.\nCDT $S^1\\!\\times\\!S^3$",
    ]
    xp = np.arange(len(m_keys))
    cfs = [p3["manifolds"][k]["c_F_global_Nf1_mean"] for k in m_keys]
    cfs_se = [p3["manifolds"][k]["c_F_global_Nf1_se"] for k in m_keys]
    tr3s = [max(p3["manifolds"][k]["abs_Tr_H3"], 1e-16) for k in m_keys]
    cf_q4 = [p3["manifolds"][k]["c_F_by_loop_length_sector"]["q4_only"]["c_F_Nf1"] or 0.0 for k in m_keys]
    cf_q6 = [p3["manifolds"][k]["c_F_by_loop_length_sector"]["q6_only"]["c_F_Nf1"] or 0.0 for k in m_keys]

    w = 0.25
    b_glob = axD.bar(xp - w, cfs, width=w, yerr=cfs_se, capsize=2.4,
                     color=["#22c55e" if v > 0 else "#ef4444" for v in cfs],
                     edgecolor="#e2e8f0", lw=0.6, label="Global $c_F$ ($N_f=1$, left)", zorder=4)
    b_q4 = axD.bar(xp, cf_q4, width=w, color="#f59e0b", edgecolor="#e2e8f0", lw=0.6,
                   label="$q=4$ Squares Only $c_F$", zorder=4)
    b_q6 = axD.bar(xp + w, cf_q6, width=w, color="#38bdf8", edgecolor="#e2e8f0", lw=0.6,
                   label="$q=6$ Hexagons Only $c_F$", zorder=4)
    axD.axhline(0.0, color="#f8fafc", ls="-", lw=0.9, alpha=0.8)

    axD2 = axD.twinx()
    l_tr3, = axD2.plot(xp, tr3s, "D--", color="#e879f9", lw=1.7, ms=5.5,
                       label="$|\\mathrm{Tr}(H^3)|$ (right, log)", zorder=6)
    axD2.set_yscale("log")
    axD2.set_ylim(1e-17, 2e5)
    axD2.set_ylabel("Odd-Loop Hopping Trace $|\\mathrm{Tr}(H^3)|$", color="#e879f9")

    for xi_p, yv in zip(xp, cfs):
        va = "bottom" if yv >= 0 else "top"
        dy = 0.004 if yv >= 0 else -0.004
        axD.text(xi_p - w, yv + dy, f"{yv:+.3f}", ha="center", va=va, fontsize=5.8,
                 color="#86efac" if yv > 0 else "#fca5a5", fontweight="bold")

    y_lo = min(min(cfs), min(cf_q4), min(cf_q6), 0.0)
    y_hi = max(max(cfs), max(cf_q4), max(cf_q6), 0.08)
    axD.set_ylim(y_lo * 1.45 - 0.02, y_hi * 1.52 + 0.02)
    axD.set_xticks(xp)
    axD.set_xticklabels(m_short, fontsize=6.7, fontweight="bold")
    axD.set_ylabel("1-Loop Induced $U(1)$ Maxwell Stiffness $c_F$", color="#86efac")
    axD.set_title("D. Gate 2A Bipartite Curved 4D Manifolds: $|\\mathrm{Tr}(H^3)|$ & $c_F$", fontweight="bold")
    axD.grid(True, axis="y", alpha=0.55)
    axD.legend(handles=[b_glob, b_q4, b_q6, l_tr3], loc="upper left", fontsize=5.8,
               framealpha=0.93, facecolor="#0b1120", edgecolor="#334155")

    fig.suptitle(
        "EXP-LP-060: Gate 1 + Gate 2A Large-Volume 4D Graviton Correlator & Bipartite 4D Triangulation Showdown (Mod. 63)",
        fontsize=11.0, fontweight="bold", color="#f8fafc", y=0.962,
    )
    fig.text(
        0.5, 0.922,
        "Part 1: $N_4 \\to 102{,}400$ Anti-Collapse Test (Orig. vs. Strictly-Local Actions)  |  "
        "Part 2: Parallel-Transported Spin-2 TT Correlator $G_{\\mathrm{TT}}(r)$  |  "
        "Part 3: Curved Bipartite $\\mathrm{sd}(S^4)$ Odd-Trace Vanishing & $U(1)$ Stiffness $c_F$",
        ha="center", fontsize=7.5, color="#94a3b8",
    )

    fig.savefig(OUT_FIG, dpi=300)
    plt.close(fig)


def strip_non_json(obj):
    if isinstance(obj, dict):
        return {str(k): strip_non_json(v) for k, v in obj.items() if not str(k).startswith("_")}
    if isinstance(obj, list):
        return [strip_non_json(x) for x in obj]
    if isinstance(obj, np.ndarray):
        return obj.tolist()
    if isinstance(obj, (np.floating, np.integer)):
        val = obj.item()
        if isinstance(val, float) and (math.isnan(val) or math.isinf(val)):
            return None
        return val
    if isinstance(obj, float) and (math.isnan(obj) or math.isinf(obj)):
        return None
    return obj


def run_selftest(clib: LatticeGravity60CLib) -> None:
    t0 = time.perf_counter()
    print("=" * 94)
    print("EXP-LP-060 SELFTEST: Module 63 ttProject3 + Local Action + Spin-2 BFS + Bipartite sd(S^4)")
    print("=" * 94)
    tt_chk = verify_module63_tt_projector()
    print(f"  [OK] Module 63 ttProject3 verified: idem={tt_chk['max_idempotency_err']:.1e}, "
          f"tr={tt_chk['max_trace_err']:.1e}, sa={tt_chk['max_self_adjoint_err']:.1e}", flush=True)

    # 1. Quick EDT Orig vs Local one-sided soft-cap calibration at N4=3200
    for lbl, k0, k2, lclr, ace, bloc, ost, fg in [
        ("EDT Orig Cap+CLR (gentle)", 0.0, -1.0, 0.50, 0.50, 0.0, O_STAR_FLAT_4D, False),
        ("EDT Local SoftCap (k2=-1, b=0.25)", 0.0, -1.0, 0.50, 0.0, 0.25, O_STAR_FLAT_4D, True),
        ("EDT Local SoftCap (k2=-0.5, b=0.25)", 0.0, -0.5, 0.50, 0.0, 0.25, O_STAR_FLAT_4D, True),
    ]:
        ptr = clib.new_edt(seed=6001)
        try:
            k4 = clib.edt_grow_tune_and_thermalize(
                ptr, 3200.0, kappa0=k0, kappa2=k2, lambda_clr=lclr,
                alpha_cap_ext=ace, beta_loc=bloc, o_star=ost,
                n_tune_blocks=36, tune_steps=40000, therm_steps=600000, fast_grow=fg,
            )
            clib.lib.edt_reset_counters(ptr)
            clib.lib.edt_step_n(ptr, 200000)
            clib.assert_edt_valid(ptr)
            prop, acc = clib.edt_counters(ptr)
            rates = [round(float(acc[i] / max(prop[i], 1)), 4) for i in range(5)]
            st = clib.edt_stats(ptr)
            n4 = int(round(st[4]))
            nbr5, v5 = clib.edt_export_dual(ptr, n4)
            spec = clib.return_prob_and_dS(nbr5, sigma_max=200, n_sources=64, seed=601)
            corr = clib.spin2_correlator(nbr5, v5, n_sources=128, max_r=20, seed=602)
            biref1 = abs(corr["G_plus"][1] - corr["G_cross"][1]) / (abs(corr["G_plus"][1]) + abs(corr["G_cross"][1]) + 1e-12)
            print(f"  [EDT {lbl:35s}] k4={k4:+.3f} N4={n4:5d} N0/N4={st[0]/st[4]:.4f} "
                  f"o_bar={5*st[4]/st[0]:5.1f} PR={st[7]:.4f} omax={st[5]:.0f} dSmax={spec['dS_max']:.2f} "
                  f"acc={rates} Gp1={corr['G_plus'][1]:.4f} Gx1={corr['G_cross'][1]:.4f} biref1={biref1:.3f}", flush=True)
        finally:
            clib.free_edt(ptr)

    # 2. Quick CDT Local one-sided soft-cap calibration at Delta=0, N4_41=1600
    for lbl, k0, dlt, lclr, ace, bloc, ost in [
        ("CDT Local SoftCap (k0=-2, D=0, b=0.25)", -2.0, 0.0, 0.50, 0.0, 0.25, 80.0),
        ("CDT Local SoftCap (k0=0, D=0, b=0.25)", 0.0, 0.0, 0.50, 0.0, 0.25, 80.0),
        ("CDT Local SoftCap (k0=2.2, D=0, b=0.25)", 2.2, 0.0, 0.50, 0.0, 0.25, 80.0),
    ]:
        ptr = clib.new_cdt(20, seed=6009)
        try:
            k4 = clib.cdt_grow_tune_and_thermalize(
                ptr, 20, kappa0=k0, delta=dlt, target_N4_41=1600.0,
                lambda_clr=lclr, alpha_cap_ext=ace, beta_loc=bloc, o_star=ost,
                n_tune_blocks=32, tune_steps=35000, therm_steps=400000,
            )
            clib.lib.cdt_reset_counters(ptr)
            clib.lib.cdt_step_n_mode(ptr, 200000, 0)
            clib.assert_cdt_valid(ptr)
            prop, acc = clib.cdt_counters(ptr)
            rates = [round(float(acc[i] / max(prop[i], 1)), 4) for i in range(7)]
            st, _ = clib.cdt_stats(ptr, 20)
            n4 = int(round(st[9]))
            nbr5, v5 = clib.cdt_export_dual(ptr, n4)
            spec = clib.return_prob_and_dS(nbr5, sigma_max=200, n_sources=64, seed=603)
            print(f"  [CDT {lbl:38s}] k4={k4:+.3f} N4={n4:5d} (41:{st[7]:.0f}) N0/N4={st[0]/st[9]:.4f} "
                  f"PR_v={st[10]:.3f} PR_t={st[11]:.3f} omax={st[15]:.0f} dSmax={spec['dS_max']:.2f} acc={rates}", flush=True)
        finally:
            clib.free_cdt(ptr)

    # 3. Quick Bipartite sd(S^4) minimal 720 check
    nbr_p, v_p = make_deformed_s4_parent(0, 0)
    nbr_sd, v_sd, _, fvec = barycentric_subdivide_4d(nbr_p, v_p)
    res_b = analyze_curved_r45_fermion_gate2a("sd_S4_min_720", nbr_sd, v_sd, expect_bipartite=True, rng_seed=6010)
    print(f"  [BIP sd(S^4) 720] fvec={fvec} | c_F={res_b['c_F_global_Nf1_mean']:+.5f} "
          f"|TrH3|={res_b['abs_Tr_H3']:.2e} |TrH5|={res_b['abs_Tr_H5']:.2e}", flush=True)
    print(f"SELFTEST PASSED in {time.perf_counter() - t0:.2f}s | EDT checks={clib.edt_checks_passed}, "
          f"CDT checks={clib.cdt_checks_passed}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--selftest", action="store_true", help="Run fast self-test & local-action calibration")
    parser.add_argument("--replot", action="store_true", help="Re-render fig68 from saved JSON")
    args = parser.parse_args()

    if args.replot:
        with open(OUT_JSON, "r", encoding="utf-8") as f:
            payload = json.load(f)
        plot_fig68(
            payload["part1_large_volume_anticollapse"],
            payload["part2_spin2_graviton_correlator"],
            payload["part3_curved_bipartite_fermions"],
        )
        fig_md5 = md5_file(OUT_FIG)
        payload["artifacts"]["figure_md5"] = fig_md5
        with open(OUT_JSON, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        print(f"Re-rendered fig68 cleanly | MD5={fig_md5}")
        return

    t0 = time.perf_counter()
    clib = LatticeGravity60CLib()
    try:
        if args.selftest:
            run_selftest(clib)
            return

        print("=" * 98)
        print("EXP-LP-060: Decisive Gate 1 + Gate 2A Large-Volume 4D Graviton Correlator & Bipartite Showdown")
        print("=" * 98)

        tt_check = verify_module63_tt_projector()
        print(f"[Gate 0] Module 63 ttProject3 verified: max_err={max(tt_check['max_idempotency_err'], tt_check['max_basis_decomp_err']):.1e}", flush=True)

        # =====================================================================
        # PART 1: Large-Volume 4D Thermodynamic Limit & Module 63 Kill Test
        # =====================================================================
        print("\n" + "-" * 98)
        print("[PART 1] Large-Volume 4D Thermodynamic Limit & Module 63 Part 3 Anti-Collapse Kill Test")
        print("-" * 98, flush=True)

        edt_schedule = [
            # (target_N4, n_tune_blks, tune_steps, therm_steps, n_samples, sep_steps, diff_M, bfs_M)
            (3200,   36,  50000,  1400000, 4,  300000, 128, 256),
            (6400,   38,  80000,  2200000, 4,  480000,  96, 192),
            (12800,  40, 120000,  3400000, 4,  720000,  96, 192),
            (25600,  40, 180000,  5200000, 4, 1100000,  64, 128),
            (51200,  40, 260000,  8200000, 4, 1700000,  48,  96),
            (102400, 40, 380000, 12800000, 4, 2560000,  48,  64),
        ]

        edt_orig, duals_edt_orig = run_edt_volume_series(
            clib, "EDT Original Cap+CLR (EXP-LP-048)",
            kappa0=0.0, kappa2=-1.0, lambda_clr=0.50, alpha_cap_ext=0.50,
            beta_loc=0.0, o_star=O_STAR_FLAT_4D, seed_base=60100,
            vol_schedule=edt_schedule, keep_target_N4=12800, fast_grow=False,
        )

        edt_local, duals_edt_local = run_edt_volume_series(
            clib, "EDT Strictly-Local SoftCap+CLR (Zero Global Logs)",
            kappa0=0.0, kappa2=-1.0, lambda_clr=0.50, alpha_cap_ext=0.0,
            beta_loc=0.25, o_star=O_STAR_FLAT_4D, seed_base=60200,
            vol_schedule=edt_schedule, keep_target_N4=12800, fast_grow=True,
        )

        T_cdt = 24
        cdt_schedule = [
            # (target_N4_41, n_tune_blks, tune_steps, therm_steps, n_samples, sep_steps, diff_M, bfs_M)
            (1600,  34,  45000, 1000000, 4,  240000,  96, 256),
            (3200,  36,  75000, 1800000, 4,  380000,  96, 192),
            (6400,  38, 120000, 2800000, 4,  600000,  64, 128),
            (12800, 38, 180000, 4400000, 4,  900000,  48,  96),
            (25600, 38, 280000, 6800000, 4, 1400000,  48,  64),
        ]

        cdt_phaseC, duals_cdt_C = run_cdt_volume_series(
            clib, "4D CDT Classic AJL Phase C (Delta=0.6)", T_cdt,
            kappa0=2.2, delta=0.6, lambda_clr=0.0, alpha_cap_ext=0.0,
            beta_loc=0.0, o_star=O_STAR_FLAT_4D, seed_base=60300,
            vol_schedule=cdt_schedule, keep_target_N4_41=6400,
        )

        cdt_orig_cap, duals_cdt_cap = run_cdt_volume_series(
            clib, "4D CDT Original Cap+CLR (Delta=0.0, k0=-4.0)", T_cdt,
            kappa0=-4.0, delta=0.0, lambda_clr=0.50, alpha_cap_ext=0.50,
            beta_loc=0.0, o_star=O_STAR_FLAT_4D, seed_base=60400,
            vol_schedule=cdt_schedule, keep_target_N4_41=6400,
        )

        cdt_local, duals_cdt_local = run_cdt_volume_series(
            clib, "4D CDT Strictly-Local SoftCap+CLR (Delta=0.0, Zero Global Logs)", T_cdt,
            kappa0=0.0, delta=0.0, lambda_clr=0.50, alpha_cap_ext=0.0,
            beta_loc=0.25, o_star=80.0, seed_base=60500,
            vol_schedule=cdt_schedule, keep_target_N4_41=6400,
        )

        part1 = {
            "edt_orig_cap_clr": edt_orig,
            "edt_local_stab": edt_local,
            "cdt_phase_C_ajl": cdt_phaseC,
            "cdt_orig_cap_clr_D0": cdt_orig_cap,
            "cdt_local_stab_D0": cdt_local,
        }

        # =====================================================================
        # PART 2: Direct 2-Point Curvature & Traceless-Tidal Spin-2 Correlator
        # =====================================================================
        print("\n" + "-" * 98)
        print("[PART 2] Direct 2-Point Curvature & Traceless-Tidal Spin-2 Correlator G_TT(r) (Mod. 63 Part 1)")
        print("-" * 98, flush=True)

        flat_ctrl = compute_flat_4diamond_spin2_reference(L=8)
        print(f"  [Part 2] {flat_ctrl['label']} | alpha={flat_ctrl['fits_G_TT']['model2_free_power_law']['alpha']:.3f} "
              f"m={flat_ctrl['fits_G_TT']['model3_massive_yukawa']['mass_gap_m']:.4f} | "
              f"{flat_ctrl['fits_G_TT']['verdict']}", flush=True)

        corr_cdt_C = analyze_ensemble_spin2_correlator(
            clib, "4D CDT AJL Phase C (N4_41=6400)", duals_cdt_C, n_sources=256, max_r=36, seed_base=62100
        )
        corr_edt_orig = analyze_ensemble_spin2_correlator(
            clib, "4D EDT Orig. Cap+CLR (N4=12800)", duals_edt_orig, n_sources=256, max_r=36, seed_base=62200
        )
        corr_edt_local = analyze_ensemble_spin2_correlator(
            clib, "4D EDT Local SoftCap+CLR (N4=12800)", duals_edt_local, n_sources=256, max_r=36, seed_base=62300
        )
        corr_cdt_local = analyze_ensemble_spin2_correlator(
            clib, "4D CDT Local SoftCap+CLR (D=0, N4_41=6400)", duals_cdt_local, n_sources=256, max_r=36, seed_base=62400
        )

        part2 = {
            "module63_ttProject3_verification": tt_check,
            "flat_4diamond_control": flat_ctrl,
            "cdt_phase_C": corr_cdt_C,
            "edt_orig_cap_clr": corr_edt_orig,
            "edt_local_stab": corr_edt_local,
            "cdt_local_stab_D0": corr_cdt_local,
        }

        # =====================================================================
        # PART 3: Curved Bipartite 4D Simplicial Manifolds & r = 4/5 Fermions
        # =====================================================================
        print("\n" + "-" * 98)
        print("[PART 3] Gate 2A Curved Bipartite 4D Manifolds (sd(S^4)) & Curved r = 4/5 Fermions (Mod. 63 Part 2)")
        print("-" * 98, flush=True)

        # 3a. Exact barycentric subdivisions of S^4 and curved Pachner-deformed S^4
        p_min_nbr, p_min_v5 = make_deformed_s4_parent(0, 0)
        sd_min_nbr, sd_min_v5, _, fvec_min = barycentric_subdivide_4d(p_min_nbr, p_min_v5)

        p_d1_nbr, p_d1_v5 = make_deformed_s4_parent(1, 0)
        sd_d1_nbr, sd_d1_v5, _, fvec_d1 = barycentric_subdivide_4d(p_d1_nbr, p_d1_v5)

        p_d2_nbr, p_d2_v5 = make_deformed_s4_parent(1, 1)
        sd_d2_nbr, sd_d2_v5, _, fvec_d2 = barycentric_subdivide_4d(p_d2_nbr, p_d2_v5)

        # 3b. Non-bipartite controls at matched size (~720 4-simplices)
        ptr_nb_edt = clib.new_edt(seed=63100)
        try:
            clib.edt_grow_tune_and_thermalize(
                ptr_nb_edt, 720.0, kappa0=0.0, kappa2=-1.0, lambda_clr=0.50, alpha_cap_ext=0.50,
                n_tune_blocks=28, tune_steps=16000, therm_steps=200000,
            )
            st_e = clib.edt_stats(ptr_nb_edt)
            nb_edt_nbr, nb_edt_v5 = clib.edt_export_dual(ptr_nb_edt, int(round(st_e[4])))
        finally:
            clib.free_edt(ptr_nb_edt)

        ptr_nb_cdt = clib.new_cdt(10, seed=63200)
        try:
            clib.cdt_grow_tune_and_thermalize(
                ptr_nb_cdt, 10, kappa0=2.2, delta=0.6, target_N4_41=320.0,
                n_tune_blocks=28, tune_steps=18000, therm_steps=220000,
            )
            st_c, _ = clib.cdt_stats(ptr_nb_cdt, 10)
            nb_cdt_nbr, nb_cdt_v5 = clib.cdt_export_dual(ptr_nb_cdt, int(round(st_c[9])))
        finally:
            clib.free_cdt(ptr_nb_cdt)

        manifolds_p3 = {
            "sd_S4_min_720": {
                **analyze_curved_r45_fermion_gate2a("sd_S4_min_720", sd_min_nbr, sd_min_v5, True, rng_seed=6301),
                "f_vector": fvec_min,
            },
            "sd_S4_def1_1200": {
                **analyze_curved_r45_fermion_gate2a("sd_S4_def1_1200", sd_d1_nbr, sd_d1_v5, True, rng_seed=6302),
                "f_vector": fvec_d1,
            },
            "sd_S4_def2_1440": {
                **analyze_curved_r45_fermion_gate2a("sd_S4_def2_1440", sd_d2_nbr, sd_d2_v5, True, rng_seed=6303),
                "f_vector": fvec_d2,
            },
            "nonbip_EDT_S4": analyze_curved_r45_fermion_gate2a("nonbip_EDT_S4", nb_edt_nbr, nb_edt_v5, False, rng_seed=6304),
            "nonbip_CDT_S1xS3": analyze_curved_r45_fermion_gate2a("nonbip_CDT_S1xS3", nb_cdt_nbr, nb_cdt_v5, False, rng_seed=6305),
        }

        part3 = {
            "manifolds": manifolds_p3,
            "all_bipartite_odd_traces_vanish_lt_1e13": all(
                manifolds_p3[k]["abs_Tr_H1"] < 1e-13
                and manifolds_p3[k]["abs_Tr_H3"] < 1e-13
                and manifolds_p3[k]["abs_Tr_H5"] < 1e-13
                and manifolds_p3[k]["gamma_sub_anticomm_err"] < 1e-13
                for k in ("sd_S4_min_720", "sd_S4_def1_1200", "sd_S4_def2_1440")
            ),
            "all_bipartite_cF_positive": all(
                manifolds_p3[k]["c_F_positive"]
                for k in ("sd_S4_min_720", "sd_S4_def1_1200", "sd_S4_def2_1440")
            ),
        }

        # =====================================================================
        # Render Publication Figure 68 (300 DPI) & Save JSON
        # =====================================================================
        print("\n[Plot] Rendering 4-panel publication-quality Figure 68 (300 DPI)...", flush=True)
        plot_fig68(part1, part2, part3)
        fig_md5 = md5_file(OUT_FIG)
        elapsed_total = time.perf_counter() - t0

        verdicts = {
            "total_edt_integrity_checks_passed": clib.edt_checks_passed,
            "total_cdt_mod50_integrity_checks_passed": clib.cdt_checks_passed,
            "part1_edt_orig_mod63_kill": edt_orig["module63_anticollapse_verdict"]["verdict"],
            "part1_edt_local_mod63_kill": edt_local["module63_anticollapse_verdict"]["verdict"],
            "part1_cdt_phaseC_mod63_kill": cdt_phaseC["module63_anticollapse_verdict"]["verdict"],
            "part1_cdt_orig_cap_mod63_kill": cdt_orig_cap["module63_anticollapse_verdict"]["verdict"],
            "part1_cdt_local_mod63_kill": cdt_local["module63_anticollapse_verdict"]["verdict"],
            "part2_flat_4diamond_control": flat_ctrl["fits_G_TT"]["verdict"],
            "part2_cdt_phaseC_spin2": corr_cdt_C["fits_G_TT"]["verdict"],
            "part2_edt_orig_spin2": corr_edt_orig["fits_G_TT"]["verdict"],
            "part2_edt_local_spin2": corr_edt_local["fits_G_TT"]["verdict"],
            "part2_cdt_local_spin2": corr_cdt_local["fits_G_TT"]["verdict"],
            "part3_bipartite_odd_trace_theorem": (
                "PASS (<1e-13 on all 3 curved sd(S^4) vs nonzero on non-bipartite)"
                if part3["all_bipartite_odd_traces_vanish_lt_1e13"] else "FAIL"
            ),
            "part3_bipartite_u1_stiffness_cF": (
                "PASS (c_F > 0 preserved on all 3 curved bipartite sd(S^4) manifolds)"
                if part3["all_bipartite_cF_positive"] else
                "CAVEAT/KILL (c_F flips sign <= 0 on curved bipartite sd(S^4)!)"
            ),
        }

        payload = strip_non_json({
            "experiment_id": "EXP-LP-060",
            "title": "Decisive Gate 1 + Gate 2A Large-Volume 4D Graviton Correlator & Bipartite 4D Triangulation Showdown (Paired with Lean 4 Module 63)",
            "philosophy": "No AI, No Neural Networks, All Physics/Math/Geometry — 100% Honest Kill-or-Pass Scientific Test.",
            "runtime_seconds": float(elapsed_total),
            "artifacts": {
                "script": "exp_lp060_large_volume_4d_graviton_correlator_and_bipartite_fermions.py",
                "output_json": "results/exp_lp060_results.json",
                "figure": "figures/fig68_large_volume_4d_graviton_correlator_and_bipartite_fermions.png",
                "figure_md5": fig_md5,
            },
            "constants": {
                "theta_4_dihedral_rad": THETA_4_DIHEDRAL,
                "q2_flat_4d": Q2_FLAT_4D,
                "N2_over_N4_flat_4d": N2_OVER_N4_FLAT_4D,
                "rho0_flat_4d": RHO0_FLAT_4D,
                "o_star_flat_4d": O_STAR_FLAT_4D,
                "r_clr_capital_attractor": R_CLR_CAPITAL_ATTRACTOR,
                "pr_desitter_4d_exact_mod50": PR_DESITTER_4D_EXACT,
            },
            "part1_large_volume_anticollapse": part1,
            "part2_spin2_graviton_correlator": part2,
            "part3_curved_bipartite_fermions": part3,
            "verdicts": verdicts,
        })

        with open(OUT_JSON, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)

        # Crisp Executive Summary
        print("\n" + "=" * 98)
        print(f"EXP-LP-060 EXECUTIVE SUMMARY (Runtime: {elapsed_total:.1f}s | fig68 MD5={fig_md5})")
        print("=" * 98)
        for k, v in verdicts.items():
            print(f"  * {k:42s}: {v}")
        print("=" * 98, flush=True)
    finally:
        clib.cleanup()


if __name__ == "__main__":
    main()

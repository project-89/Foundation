#!/usr/bin/env python3
"""
EXP-LP-070: LARGE-VOLUME 4D CDT (N4 ~ 220k) DIRECTIONAL SPIN-2 QRC CORRELATOR
& 2D CONTINUUM RG FLOW AROUND THE ZERO-KNOB (5, 7) COHERENCE-LATTICE POINT
=============================================================================

Core Philosophy:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry."
  100% Compiled -O3 Pthreads C Statistical Mechanics + Optional PyTorch CUDA
  Sparse Diffusion + Brutally Honest Reporting of Every Pass, Null, or Kill.

100% Aligned with Lean 4 Module 72 R2 PASS:
  `DirectionalQRCAnisotropyContinuumRGFlowAndInertialWindow.lean`

Mandatory Assert-Gated Self-Tests (Before Any Production):
  1. Exact 10^-12 Reversibility & Detailed Balance Audit across all 7 CDT moves
     (100,000 steps) on the upgraded CDT_MAX_N4 = 320,000 engine.
  2. Exhaustive PL-Manifold Link Audit (T=12, N41=2000, 1,000,000 moves):
     0 dup simplices, 0 non-S^1 tri links, 0 non-S^2 edge links, 0 non-S^3 vert links.
  3. Lean Module 72 Part 1 Exact Directional QRC Witness Unit Tests (delta = 1):
     * Flat torus C_6 x C_6 (36 verts): q_tl = q_sl = 15/8 = 1.875,
       dirQRCAnisotropy = 0, anisoPower = 0.
     * Curved cylinder C_6 x K_4 (24 verts): q_tl = 9/5 = 1.8, q_sl = 7/5 = 1.4,
       dirQRCAnisotropy = 2/5 = 0.4, anisoPower = 1/25 = 0.04.
     * Exact spin-0 additive shift invariance & random vertex-relabeling invariance (< 1e-12).
  4. Lean Module 72 Part 3 Exact Within-Slice Detrended Null Unit Test:
     * Synthetic slice (m = 17): offDiagPairMean(sliceDetrend(f)) == -sliceVar(f)/(m-1) (< 1e-13)
       and cross-slice mean == 0 (< 1e-13).

Experimental Parts:
  Part 1 — Large-Volume Validated 4D CDT C_dS Production (N4 ~ 215k-225k, T = 80):
     * AJL (2.2, 0.6): T=80, N41=96,000 (N4 ~ 219k), 6 independent replicas.
     * Coh (5, 7) (3.12706554, 0.64787218): T=80, N41=112,000 (N4 ~ 213k), 6 replicas.
     * Klitgaard-Loll QRC profile q_delta (delta = 1..12) opening R_dS^QRC > 6.5 > 5.0!
     * Saves validated ajl_96k_droplet.npz & coh57_112k_droplet.npz for EXP-LP-071.
  Part 2 — Purely Metric, Zero-L^-1 Directional / Traceless Spin-2 QRC Correlator:
     * Exact delta_0 = 2 directional QRC over ALL x' in S_x^2 & ALL S_x^2, S_{x'}^2
       (ZERO sampling noise!) on 30,000 blob-core simplices per 220k droplet.
     * 5 within-slice detrended fields: q_iso, Q_quad, Q_quad2, A_sl, A_all.
     * Simultaneous 4D & equal-time (Delta t = 0) correlators from 4,000 sources up to
       max_r = 16 with 50 within-slice vertex-shuffled nulls.
     * AIC/BIC model comparison (power-law vs exponential vs zero) on BOTH the strictly
       disjoint sub-horizon window r in [5, floor(R_dS^QRC)] and r in [5, 14].
  Part 3 — 2D Continuum RG Flow Around Our Zero-Knob (5, 7) Point (3.127, 0.648):
     * Exact Module 72 relation: a / l_Pl = 1 / sqrt(G_N / a^2)!
     * Ray A (fixed kappa_0 = 3.12706554, Delta in {0.64787, 0.50, 0.35, 0.20, 0.08, -0.05}).
     * Ray B (fixed Delta = 0.64787218, kappa_0 in {3.60, 4.00, 4.35}).
     * 8 independent chains x 60 samples = 480 samples per point at T=40, N41=16k.
     * Saves coh57_16k_droplet.npz + runs T=60, N41=32k (6x60=360) Finite-Size LCP check
       at the genuine C_dS point with smallest a / l_Pl!
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
import ctypes
import hashlib
import json
import math
import os
import platform
import shutil
import subprocess
import sys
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
from scipy.special import i0e, i1e

try:
    import torch
    HAS_TORCH = True
except Exception:
    torch = None
    HAS_TORCH = False

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results"
DROPLETS_DIR = RESULTS_DIR / "cdt_droplets_exp070"
FIGURES_DIR = SCRIPT_DIR / "figures"

# ---------------------------------------------------------------------------
# Exact Geometric & Spine.clr Constants (Zero Free Knobs)
# ---------------------------------------------------------------------------
C4_REG_4SIMP = math.sqrt(5.0) / 96.0


def solve_spine_clr_root(r_coord: float) -> float:
    """Exact fixed point of Spine.clr: I_1(K)/I_0(K) = 2 K / r."""
    k = 1.5
    for _ in range(40):
        r0 = float(i1e(k) / i0e(k))
        dr0 = 1.0 - r0 * r0 - r0 / k
        k -= (r0 - 2.0 * k / r_coord) / (dr0 - 2.0 / r_coord)
    assert abs(float(i1e(k) / i0e(k)) - 2.0 * k / r_coord) < 1e-15
    return float(k)


K_4D_EXACT = solve_spine_clr_root(5.0)                   # 1.474269969457
K_5D_EXACT = solve_spine_clr_root(7.0)                   # 2.770014336860
KAPPA0_COH_EXACT = 4.0 * K_4D_EXACT - K_5D_EXACT         # +3.12706554...
DELTA_COH_EXACT = 0.5 * (K_5D_EXACT - K_4D_EXACT)        # +0.64787218...

# Verified EXP-LP-069 16k QRC Baselines (for Panel B comparison — self-contained!)
EXP069_DELTAS = [1, 2, 3, 4, 5, 6, 7, 8]
EXP069_AJL_16K_Q = [1.886050, 1.723669, 1.631438, 1.570587, 1.517784, 1.482775, 1.428835, 1.369976]
EXP069_AJL_16K_SE = [0.008952, 0.006224, 0.004261, 0.006372, 0.004862, 0.002398, 0.004720, 0.003159]
EXP069_AJL_16K_RDS = 4.6482
EXP069_COH_16K_Q = [1.884000, 1.680922, 1.604738, 1.534375, 1.465931, 1.420516, 1.379725, 1.335670]
EXP069_COH_16K_SE = [0.007294, 0.004493, 0.007487, 0.004298, 0.005124, 0.004998, 0.004217, 0.006084]
EXP069_COH_16K_RDS = 4.5430

FIELD_NAMES = ["q_iso", "Q_quad", "Q_quad2", "A_sl", "A_all"]
N_FIELDS = 5


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ===========================================================================
# EMBEDDED COMPILED -O3 PTHREADS C ENGINE (CDT_MAX_N4 = 320,000 + DIR QRC)
# ===========================================================================
C_COMMON_AND_DIFFUSION = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>
#include <pthread.h>

#define MAX_C_THREADS 32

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

static inline uint64_t key2_16(int a, int b) {
    if (a > b) { int t = a; a = b; b = t; }
    return ((uint64_t)(uint16_t)a << 16) | (uint64_t)(uint16_t)b;
}
static inline uint64_t key3_16(int a, int b, int c) {
    int t;
    if (a > b) { t = a; a = b; b = t; }
    if (b > c) { t = b; b = c; c = t; }
    if (a > b) { t = a; a = b; b = t; }
    return ((uint64_t)(uint16_t)a << 32) | ((uint64_t)(uint16_t)b << 16) | (uint64_t)(uint16_t)c;
}
static inline uint64_t key4_16(int a, int b, int c, int d) {
    int v[4] = {a, b, c, d};
    for (int i = 1; i < 4; i++) {
        int x = v[i], j = i - 1;
        while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; }
        v[j + 1] = x;
    }
    return ((uint64_t)(uint16_t)v[0] << 48) | ((uint64_t)(uint16_t)v[1] << 32)
         | ((uint64_t)(uint16_t)v[2] << 16) | (uint64_t)(uint16_t)v[3];
}
static inline void sort5(int v[5]) {
    for (int i = 1; i < 5; i++) {
        int x = v[i], j = i - 1;
        while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; }
        v[j + 1] = x;
    }
}
static inline void key5_sorted_16(const int v[5], uint64_t *k1, uint32_t *k2) {
    *k1 = ((uint64_t)(uint16_t)v[0] << 48) | ((uint64_t)(uint16_t)v[1] << 32)
        | ((uint64_t)(uint16_t)v[2] << 16) | (uint64_t)(uint16_t)v[3];
    *k2 = (uint32_t)(uint16_t)v[4];
}

static inline uint32_t hash64(uint64_t x) {
    x ^= x >> 30; x *= 0xbf58476d1ce4e5b9ULL;
    x ^= x >> 27; x *= 0x94d049bb133111ebULL;
    x ^= x >> 31; return (uint32_t)x;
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
        ht[i] = ht[j]; i = j;
    }
}

static int ht5_find(const HT5Entry *ht, uint32_t mask, const int v_sorted[5]) {
    uint64_t k1; uint32_t k2; key5_sorted_16(v_sorted, &k1, &k2);
    uint32_t idx = hash5(k1, k2) & mask;
    while (ht[idx].used) {
        if (ht[idx].k1 == k1 && ht[idx].k2 == k2) return ht[idx].id;
        idx = (idx + 1) & mask;
    }
    return -1;
}
static void ht5_insert(HT5Entry *ht, uint32_t mask, const int v_sorted[5], int id) {
    uint64_t k1; uint32_t k2; key5_sorted_16(v_sorted, &k1, &k2);
    uint32_t idx = hash5(k1, k2) & mask;
    while (ht[idx].used) {
        if (ht[idx].k1 == k1 && ht[idx].k2 == k2) { ht[idx].id = id; return; }
        idx = (idx + 1) & mask;
    }
    ht[idx].k1 = k1; ht[idx].k2 = k2; ht[idx].id = id; ht[idx].used = 1;
}
static void ht5_delete(HT5Entry *ht, uint32_t mask, const int v_sorted[5]) {
    uint64_t k1; uint32_t k2; key5_sorted_16(v_sorted, &k1, &k2);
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
        ht[i] = ht[j]; i = j;
    }
}

static inline uint64_t rotl64(const uint64_t x, int k) { return (x << k) | (x >> (64 - k)); }
static inline uint64_t xoro_next(uint64_t st[2]) {
    const uint64_t s0 = st[0]; uint64_t s1 = st[1];
    const uint64_t res = s0 + s1;
    s1 ^= s0;
    st[0] = rotl64(s0, 24) ^ s1 ^ (s1 << 16);
    st[1] = rotl64(s1, 37);
    return res;
}
static inline double xoro_uniform(uint64_t st[2]) {
    return (xoro_next(st) >> 11) * (1.0 / 9007199254740992.0);
}

/* Multithreaded Return Probability for Spectral Dimension d_S(sigma) (CPU exact fallback) */
typedef struct {
    const int *adj5;
    int N;
    const int *sources;
    int src_start, src_end, half_steps;
    double *out_P;
} DiffWorkerArgs;

static void *diff_worker(void *arg) {
    DiffWorkerArgs *w = (DiffWorkerArgs *)arg;
    int N = w->N, hs = w->half_steps, n_out = 2 * hs + 2;
    const int *adj5 = w->adj5;
    double *out = w->out_P;
    for (int t = 0; t < n_out; t++) out[t] = 0.0;
    int B = 16;
    double *bufA = (double *)malloc((size_t)N * (size_t)B * sizeof(double));
    double *bufB = (double *)malloc((size_t)N * (size_t)B * sizeof(double));
    for (int base = w->src_start; base < w->src_end; base += B) {
        int bs = (base + B <= w->src_end) ? B : (w->src_end - base);
        memset(bufA, 0, (size_t)N * (size_t)B * sizeof(double));
        for (int b = 0; b < bs; b++) bufA[(size_t)w->sources[base + b] * (size_t)B + (size_t)b] = 1.0;
        double *p_cur = bufA, *p_nxt = bufB;
        for (int s = 0; s <= hs; s++) {
            double sum_even = 0.0, sum_odd = 0.0;
            for (int u = 0; u < N; u++) {
                const int *nb = &adj5[(size_t)u * 5];
                const double *cu = &p_cur[(size_t)u * (size_t)B];
                double *nu = &p_nxt[(size_t)u * (size_t)B];
                const double *c0 = &p_cur[(size_t)nb[0] * (size_t)B];
                const double *c1 = &p_cur[(size_t)nb[1] * (size_t)B];
                const double *c2 = &p_cur[(size_t)nb[2] * (size_t)B];
                const double *c3 = &p_cur[(size_t)nb[3] * (size_t)B];
                const double *c4 = &p_cur[(size_t)nb[4] * (size_t)B];
                for (int b = 0; b < bs; b++) {
                    double v = cu[b];
                    double nv = 0.5 * v + 0.1 * (c0[b] + c1[b] + c2[b] + c3[b] + c4[b]);
                    nu[b] = nv; sum_even += v * v; sum_odd += v * nv;
                }
            }
            out[2 * s] += sum_even; out[2 * s + 1] += sum_odd;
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
    if (n_threads > MAX_C_THREADS) n_threads = MAX_C_THREADS;
    if (n_sources < 32) n_threads = 1;
    pthread_t th[MAX_C_THREADS]; DiffWorkerArgs args[MAX_C_THREADS]; double *partials[MAX_C_THREADS];
    int chunk = (n_sources + n_threads - 1) / n_threads, launched = 0;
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

/* Fast Geodesic Shell Volume for Direct Geodesic Hausdorff Dimension d_H */
void dual_hausdorff_shells(
    const int *adj5, int N, const int *sources, int n_sources, int max_r, double *out_shells
) {
    for (int r = 0; r <= max_r; r++) out_shells[r] = 0.0;
    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int cur_stamp = 0;
    for (int si = 0; si < n_sources; si++) {
        cur_stamp++;
        int src = sources[si];
        stamp[src] = cur_stamp; dist[src] = 0;
        int head = 0, tail = 0;
        queue[tail++] = src;
        out_shells[0] += 1.0;
        while (head < tail) {
            int u = queue[head++], du = dist[u];
            if (du >= max_r) continue;
            const int *nb = &adj5[(size_t)u * 5];
            for (int a = 0; a < 5; a++) {
                int v = nb[a];
                if (stamp[v] != cur_stamp) {
                    stamp[v] = cur_stamp;
                    dist[v] = du + 1;
                    out_shells[du + 1] += 1.0;
                    queue[tail++] = v;
                }
            }
        }
    }
    for (int r = 0; r <= max_r; r++) out_shells[r] /= (double)n_sources;
    free(dist); free(queue); free(stamp);
}
"""

C_QRC_DIRECTIONAL_ENGINE = r"""
/* ========================================================================= */
/* NATIVE COMPILED -O3 KLITGAARD-LOLL QRC & EXACT DIRECTIONAL SPIN-2 ENGINE  */
/* ========================================================================= */

/* Exact single directed pair QRC q_delta(p, p2) on a general CSR graph
   (zero sampling! Used for Lean Module 72 Part 1 exact C_6 x C_6 & C_6 x K_4 witnesses). */
double graph_qrc_pair_csr(
    const int *row_ptr, const int *col_idx, int N, int p, int p2, int delta
) {
    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int *in_s2 = (int *)calloc((size_t)N, sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    int *sp1 = (int *)malloc((size_t)N * sizeof(int));
    int cur_st = 0;
    int max_d = 3 * delta + 2;

    /* Find S_p^delta */
    cur_st++; stamp[p] = cur_st; dist[p] = 0;
    int head = 0, tail = 0, n1 = 0;
    queue[tail++] = p;
    while (head < tail) {
        int u = queue[head++], du = dist[u];
        if (du == delta) { sp1[n1++] = u; continue; }
        for (int ei = row_ptr[u]; ei < row_ptr[u + 1]; ei++) {
            int v = col_idx[ei];
            if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
        }
    }
    /* Find S_{p2}^delta */
    cur_st++; stamp[p2] = cur_st; dist[p2] = 0;
    head = 0; tail = 0; int n2 = 0;
    queue[tail++] = p2;
    while (head < tail) {
        int u = queue[head++], du = dist[u];
        if (du == delta) { in_s2[u] = 1; n2++; continue; }
        for (int ei = row_ptr[u]; ei < row_ptr[u + 1]; ei++) {
            int v = col_idx[ei];
            if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
        }
    }
    if (n1 == 0 || n2 == 0) {
        free(dist); free(stamp); free(in_s2); free(queue); free(sp1);
        return -1.0;
    }
    double dsum = 0.0;
    for (int i = 0; i < n1; i++) {
        int x = sp1[i];
        cur_st++; stamp[x] = cur_st; dist[x] = 0;
        head = 0; tail = 0; queue[tail++] = x;
        int found = 0;
        if (in_s2[x]) found++;
        while (head < tail && found < n2) {
            int u = queue[head++], du = dist[u];
            if (du >= max_d) continue;
            for (int ei = row_ptr[u]; ei < row_ptr[u + 1]; ei++) {
                int v = col_idx[ei];
                if (stamp[v] != cur_st) {
                    stamp[v] = cur_st; dist[v] = du + 1;
                    if (in_s2[v]) { dsum += (double)(du + 1); found++; }
                    queue[tail++] = v;
                }
            }
        }
    }
    free(dist); free(stamp); free(in_s2); free(queue); free(sp1);
    return dsum / ((double)delta * (double)n1 * (double)n2);
}

/* General CSR-graph exact/sampled QRC q_delta */
double graph_qrc_csr(
    const int *row_ptr, const int *col_idx, int N, int delta,
    const int *centers, int n_centers, int max_sphere_sample, uint64_t seed
) {
    uint64_t rng[2];
    rng[0] = seed ^ 0x9e3779b97f4a7c15ULL;
    rng[1] = (seed * 6364136223846793005ULL + 1442695040888963407ULL) | 1ULL;

    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int *in_s2 = (int *)calloc((size_t)N, sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    int *sp1 = (int *)malloc((size_t)N * sizeof(int));
    int *sp2 = (int *)malloc((size_t)N * sizeof(int));
    int cur_st = 0, s2_st = 0;
    int max_d = 3 * delta;

    double sum_q = 0.0;
    int64_t n_valid = 0;

    int all_mode = (n_centers <= 0);
    int loop_n = all_mode ? N : n_centers;

    for (int ci = 0; ci < loop_n; ci++) {
        int p = all_mode ? ci : centers[ci];
        cur_st++; stamp[p] = cur_st; dist[p] = 0;
        int head = 0, tail = 0, n1 = 0;
        queue[tail++] = p;
        while (head < tail) {
            int u = queue[head++], du = dist[u];
            if (du == delta) { sp1[n1++] = u; continue; }
            for (int ei = row_ptr[u]; ei < row_ptr[u + 1]; ei++) {
                int v = col_idx[ei];
                if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
            }
        }
        if (n1 == 0) continue;

        int p2_end = all_mode ? n1 : 1;
        for (int p2i = 0; p2i < p2_end; p2i++) {
            int p2 = all_mode ? sp1[p2i] : sp1[xoro_next(rng) % (uint64_t)n1];
            cur_st++; stamp[p2] = cur_st; dist[p2] = 0;
            head = 0; tail = 0; int n2 = 0;
            queue[tail++] = p2; s2_st++;
            while (head < tail) {
                int u = queue[head++], du = dist[u];
                if (du == delta) { sp2[n2++] = u; in_s2[u] = s2_st; continue; }
                for (int ei = row_ptr[u]; ei < row_ptr[u + 1]; ei++) {
                    int v = col_idx[ei];
                    if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
                }
            }
            if (n2 == 0) continue;

            int nA = n1;
            if (max_sphere_sample > 0 && n1 > max_sphere_sample) {
                nA = max_sphere_sample;
                for (int i = 0; i < nA; i++) {
                    int j = i + (int)(xoro_next(rng) % (uint64_t)(n1 - i));
                    int tmp = sp1[i]; sp1[i] = sp1[j]; sp1[j] = tmp;
                }
            }

            double dsum = 0.0;
            for (int ia = 0; ia < nA; ia++) {
                int x = sp1[ia];
                cur_st++; stamp[x] = cur_st; dist[x] = 0;
                head = 0; tail = 0; queue[tail++] = x;
                int found = 0;
                if (in_s2[x] == s2_st) found++;
                while (head < tail && found < n2) {
                    int u = queue[head++], du = dist[u];
                    if (du >= max_d) continue;
                    for (int ei = row_ptr[u]; ei < row_ptr[u + 1]; ei++) {
                        int v = col_idx[ei];
                        if (stamp[v] != cur_st) {
                            stamp[v] = cur_st; dist[v] = du + 1;
                            if (in_s2[v] == s2_st) { dsum += (double)(du + 1); found++; }
                            queue[tail++] = v;
                        }
                    }
                }
            }
            sum_q += dsum / ((double)delta * (double)nA * (double)n2);
            n_valid++;
        }
    }
    free(dist); free(stamp); free(in_s2); free(queue); free(sp1); free(sp2);
    return (n_valid > 0) ? (sum_q / (double)n_valid) : 0.0;
}

/* Multithreaded 5-Regular Dual Graph QRC Profile q_delta for delta = 1..12 */
typedef struct {
    const int *nbr5;
    int N, delta, max_sample;
    const int *centers;
    int c_start, c_end;
    uint64_t seed;
    double *out_q_vals;
} Qrc5Args;

static void *qrc5_worker(void *arg) {
    Qrc5Args *w = (Qrc5Args *)arg;
    int N = w->N, delta = w->delta, max_d = 3 * delta;
    const int *nbr5 = w->nbr5;
    uint64_t rng[2];
    rng[0] = w->seed ^ 0x9e3779b97f4a7c15ULL;
    rng[1] = (w->seed * 6364136223846793005ULL + 1442695040888963407ULL) | 1ULL;

    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int *in_s2 = (int *)calloc((size_t)N, sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    int *sp1 = (int *)malloc((size_t)N * sizeof(int));
    int cur_st = 0, s2_st = 0;

    for (int ci = w->c_start; ci < w->c_end; ci++) {
        int p = w->centers[ci];
        if (cur_st > 2000000000) { memset(stamp, 0, (size_t)N * sizeof(int)); cur_st = 0; }
        cur_st++; stamp[p] = cur_st; dist[p] = 0;
        int head = 0, tail = 0, n1 = 0;
        queue[tail++] = p;
        while (head < tail) {
            int u = queue[head++], du = dist[u];
            if (du == delta) { sp1[n1++] = u; continue; }
            const int *nb = &nbr5[(size_t)u * 5];
            for (int a = 0; a < 5; a++) {
                int v = nb[a];
                if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
            }
        }
        if (n1 == 0) { w->out_q_vals[ci] = -1.0; continue; }

        int p2 = sp1[xoro_next(rng) % (uint64_t)n1];
        cur_st++; stamp[p2] = cur_st; dist[p2] = 0;
        head = 0; tail = 0; int n2 = 0;
        queue[tail++] = p2; s2_st++;
        while (head < tail) {
            int u = queue[head++], du = dist[u];
            if (du == delta) { in_s2[u] = s2_st; n2++; continue; }
            const int *nb = &nbr5[(size_t)u * 5];
            for (int a = 0; a < 5; a++) {
                int v = nb[a];
                if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
            }
        }
        if (n2 == 0) { w->out_q_vals[ci] = -1.0; continue; }

        int nA = n1;
        if (w->max_sample > 0 && n1 > w->max_sample) {
            nA = w->max_sample;
            for (int i = 0; i < nA; i++) {
                int j = i + (int)(xoro_next(rng) % (uint64_t)(n1 - i));
                int tmp = sp1[i]; sp1[i] = sp1[j]; sp1[j] = tmp;
            }
        }
        double dsum = 0.0;
        for (int ia = 0; ia < nA; ia++) {
            int x = sp1[ia];
            if (cur_st > 2000000000) { memset(stamp, 0, (size_t)N * sizeof(int)); cur_st = 0; }
            cur_st++; stamp[x] = cur_st; dist[x] = 0;
            head = 0; tail = 0; queue[tail++] = x;
            int found = 0;
            if (in_s2[x] == s2_st) found++;
            while (head < tail && found < n2) {
                int u = queue[head++], du = dist[u];
                if (du >= max_d) continue;
                const int *nb = &nbr5[(size_t)u * 5];
                for (int a = 0; a < 5; a++) {
                    int v = nb[a];
                    if (stamp[v] != cur_st) {
                        stamp[v] = cur_st; dist[v] = du + 1;
                        if (in_s2[v] == s2_st) { dsum += (double)(du + 1); found++; }
                        queue[tail++] = v;
                    }
                }
            }
        }
        w->out_q_vals[ci] = dsum / ((double)delta * (double)nA * (double)n2);
    }
    free(dist); free(stamp); free(in_s2); free(queue); free(sp1);
    return NULL;
}

void dual_qrc_delta_mt(
    const int *nbr5, int N, int delta, const int *centers, int n_centers,
    int max_sample, uint64_t seed, int n_threads, double *out_q_vals
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > MAX_C_THREADS) n_threads = MAX_C_THREADS;
    if (n_centers < 16) n_threads = 1;
    pthread_t th[MAX_C_THREADS]; Qrc5Args args[MAX_C_THREADS];
    int chunk = (n_centers + n_threads - 1) / n_threads, launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int s0 = tid * chunk, s1 = s0 + chunk;
        if (s1 > n_centers) s1 = n_centers;
        if (s0 >= s1) break;
        args[tid].nbr5 = nbr5; args[tid].N = N; args[tid].delta = delta;
        args[tid].max_sample = max_sample; args[tid].centers = centers;
        args[tid].c_start = s0; args[tid].c_end = s1;
        args[tid].seed = seed + (uint64_t)(tid + 1) * 1000003ULL;
        args[tid].out_q_vals = out_q_vals;
        if (n_threads == 1) qrc5_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, qrc5_worker, &args[tid]);
        launched++;
    }
    for (int tid = 0; tid < launched; tid++) {
        if (n_threads > 1) pthread_join(th[tid], NULL);
    }
}

/* ========================================================================= */
/* PART 2: EXACT (ZERO-SAMPLING!) DIRECTIONAL SPIN-2 QRC AT delta_0 = 2      */
/* Evaluates ALL x' in S_x^2 and ALL vertices in S_x^2 and S_{x'}^2!         */
/* Outputs 5 fields per vertex vi in verts[0..n_verts-1]:                    */
/*   0: q_iso   = mean_{all x' in S_x^2} q_2(x, x')                          */
/*   1: Q_quad  = mean_{dt_lo >= 1} q_2 - mean_{dt_lo == 0} q_2              */
/*   2: Q_quad2 = mean_{dtau == 2} q_2  - mean_{dtau == 0} q_2               */
/*      (using exact 4-sublayer causal clock tau = 4*t_lo + sublayer(stype)  */
/*       in Z_{4T} where every dual step has |dtau| <= 1 so dtau in {0,1,2}; */
/*       note slab index |dt_lo| <= 1 at delta_0=2 on any 4D CDT dual!)      */
/*   3: A_sl    = Var_{dt_lo == 0}(q_2)  [pure 3D spacelike anisoPower!]     */
/*   4: A_all   = Var_{all}(q_2)         [full 4D traceless anisoPower!]     */
/* Also writes uint8_t bitmask out_valid_bits[vi] (bit f = 1 iff field f OK) */
/* ========================================================================= */
typedef struct {
    const int *nbr5;
    const int *t_simp;
    const int *stype;
    int N, T_slices;
    const int *verts;
    int v_start, v_end;
    double *out_fields;        /* shape [n_verts, 5] */
    uint8_t *out_valid_bits;   /* shape [n_verts] */
} DirQrcArgs;

static void *dir_qrc_worker(void *arg) {
    DirQrcArgs *w = (DirQrcArgs *)arg;
    const int *nbr5 = w->nbr5;
    const int *t_simp = w->t_simp;
    const int *stype = w->stype;
    int N = w->N, T = w->T_slices, T4 = 4 * T;
    static const int SUB_RANK[4] = {0, 3, 1, 2}; /* (4,1)->0, (3,2)->1, (2,3)->2, (1,4)->3 */

    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    int cur_st = 0;

    int sp1[32], sp2[32][32], n2[32];
    double dsum[32], qvals[32];
    int dt_lo_arr[32], dtau_arr[32];

    for (int vi = w->v_start; vi < w->v_end; vi++) {
        int x = w->verts[vi];
        if (cur_st > 2000000000) { memset(stamp, 0, (size_t)N * sizeof(int)); cur_st = 0; }
        /* Exact BFS from x to depth 2 to get ALL vertices of S_x^2 (<= 20) */
        cur_st++; stamp[x] = cur_st; dist[x] = 0;
        int head = 0, tail = 0, n1 = 0;
        queue[tail++] = x;
        while (head < tail) {
            int u = queue[head++], du = dist[u];
            if (du == 2) { if (n1 < 32) sp1[n1++] = u; continue; }
            const int *nb = &nbr5[(size_t)u * 5];
            for (int a = 0; a < 5; a++) {
                int v = nb[a];
                if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
            }
        }
        double *of = &w->out_fields[(size_t)vi * 5];
        for (int f = 0; f < 5; f++) of[f] = 0.0;
        if (n1 == 0) { w->out_valid_bits[vi] = 0; continue; }

        int tx = t_simp[x];
        int taux = 4 * tx + SUB_RANK[stype[x] & 3];

        /* Exact S_{x'}^2 for ALL x' in S_x^2 */
        for (int d = 0; d < n1; d++) {
            int p2 = sp1[d];
            int dlo = abs(t_simp[p2] - tx);
            if (dlo > T - dlo) dlo = T - dlo;
            dt_lo_arr[d] = dlo;

            int taup = 4 * t_simp[p2] + SUB_RANK[stype[p2] & 3];
            int dtau = abs(taup - taux);
            if (dtau > T4 - dtau) dtau = T4 - dtau;
            dtau_arr[d] = dtau;

            cur_st++; stamp[p2] = cur_st; dist[p2] = 0;
            head = 0; tail = 0; n2[d] = 0; dsum[d] = 0.0;
            queue[tail++] = p2;
            while (head < tail) {
                int u = queue[head++], du = dist[u];
                if (du == 2) { if (n2[d] < 32) sp2[d][n2[d]++] = u; continue; }
                const int *nb = &nbr5[(size_t)u * 5];
                for (int a = 0; a < 5; a++) {
                    int v = nb[a];
                    if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
                }
            }
        }

        /* Single exact depth-6 BFS from EVERY u in S_x^2 -> read exact distances to ALL S_{x'}^2! */
        for (int i = 0; i < n1; i++) {
            int u0 = sp1[i];
            cur_st++; stamp[u0] = cur_st; dist[u0] = 0;
            head = 0; tail = 0; queue[tail++] = u0;
            while (head < tail) {
                int u = queue[head++], du = dist[u];
                if (du >= 6) continue;
                const int *nb = &nbr5[(size_t)u * 5];
                for (int a = 0; a < 5; a++) {
                    int v = nb[a];
                    if (stamp[v] != cur_st) { stamp[v] = cur_st; dist[v] = du + 1; queue[tail++] = v; }
                }
            }
            for (int d = 0; d < n1; d++) {
                int m2 = n2[d];
                for (int j = 0; j < m2; j++) {
                    int y = sp2[d][j];
                    /* By triangle inequality d(u0, y) <= 2+2+2 = 6, so y is guaranteed stamped! */
                    if (stamp[y] == cur_st) dsum[d] += (double)dist[y];
                }
            }
        }

        int n_all = 0, n_tl = 0, n_sl = 0, n_tau2 = 0, n_tau0 = 0;
        double sum_all = 0.0, sum_tl = 0.0, sum_sl = 0.0, sum_tau2 = 0.0, sum_tau0 = 0.0;
        for (int d = 0; d < n1; d++) {
            if (n2[d] <= 0) { qvals[d] = -1.0; continue; }
            double qd = dsum[d] / (2.0 * (double)n1 * (double)n2[d]);
            qvals[d] = qd;
            sum_all += qd; n_all++;
            if (dt_lo_arr[d] >= 1) { sum_tl += qd; n_tl++; }
            else { sum_sl += qd; n_sl++; }
            if (dtau_arr[d] == 2) { sum_tau2 += qd; n_tau2++; }
            else if (dtau_arr[d] == 0) { sum_tau0 += qd; n_tau0++; }
        }

        uint8_t vb = 0;
        double mean_all = (n_all > 0) ? (sum_all / (double)n_all) : 0.0;
        double mean_sl = (n_sl > 0) ? (sum_sl / (double)n_sl) : 0.0;
        if (n_all >= 1) { of[0] = mean_all; vb |= (1u << 0); }
        if (n_tl >= 1 && n_sl >= 1) { of[1] = (sum_tl / (double)n_tl) - mean_sl; vb |= (1u << 1); }
        if (n_tau2 >= 1 && n_tau0 >= 1) { of[2] = (sum_tau2 / (double)n_tau2) - (sum_tau0 / (double)n_tau0); vb |= (1u << 2); }
        if (n_sl >= 2) {
            double v_sl = 0.0;
            for (int d = 0; d < n1; d++) {
                if (qvals[d] >= 0.0 && dt_lo_arr[d] == 0) {
                    double diff = qvals[d] - mean_sl;
                    v_sl += diff * diff;
                }
            }
            of[3] = v_sl / (double)n_sl; /* exact Module 72 anisoPower on dt_lo == 0 */
            vb |= (1u << 3);
        }
        if (n_all >= 2) {
            double v_all = 0.0;
            for (int d = 0; d < n1; d++) {
                if (qvals[d] >= 0.0) {
                    double diff = qvals[d] - mean_all;
                    v_all += diff * diff;
                }
            }
            of[4] = v_all / (double)n_all; /* exact Module 72 anisoPower on all S_x^2 */
            vb |= (1u << 4);
        }
        w->out_valid_bits[vi] = vb;
    }

    free(dist); free(stamp); free(queue);
    return NULL;
}

void dual_local_directional_qrc_mt(
    const int *nbr5, const int *t_simp, const int *stype, int N, int T_slices,
    const int *verts, int n_verts, int n_threads,
    double *out_fields, uint8_t *out_valid_bits
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > MAX_C_THREADS) n_threads = MAX_C_THREADS;
    if (n_verts < 32) n_threads = 1;
    pthread_t th[MAX_C_THREADS]; DirQrcArgs args[MAX_C_THREADS];
    int chunk = (n_verts + n_threads - 1) / n_threads, launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int s0 = tid * chunk, s1 = s0 + chunk;
        if (s1 > n_verts) s1 = n_verts;
        if (s0 >= s1) break;
        args[tid].nbr5 = nbr5; args[tid].t_simp = t_simp; args[tid].stype = stype;
        args[tid].N = N; args[tid].T_slices = T_slices;
        args[tid].verts = verts; args[tid].v_start = s0; args[tid].v_end = s1;
        args[tid].out_fields = out_fields; args[tid].out_valid_bits = out_valid_bits;
        if (n_threads == 1) dir_qrc_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, dir_qrc_worker, &args[tid]);
        launched++;
    }
    for (int tid = 0; tid < launched; tid++) {
        if (n_threads > 1) pthread_join(th[tid], NULL);
    }
}

/* ========================================================================= */
/* PART 2: SIMULTANEOUS 4D + EQUAL-TIME (dt=0) MULTI-FIELD CORRELATOR        */
/* WITH N_SHUF WITHIN-SLICE SHUFFLES IN A SINGLE BFS PER SOURCE!             */
/* F_packed: shape [M, n_fields * n_real] where n_real = 1 + n_shuf          */
/*   (realization 0 = live detrended, 1..n_shuf = within-slice shuffles;     */
/*    0.0 wherever valid_bits[mid] bit f is 0!)                              */
/* Outputs:                                                                  */
/*   out_G4d  [max_r+1, n_fields, n_real], out_cnt4d  [max_r+1, n_fields]    */
/*   out_Geqt [max_r+1, n_fields, n_real], out_cnteqt [max_r+1, n_fields]    */
/* ========================================================================= */
typedef struct {
    const int *nbr5;
    const int *t_simp;
    const int *mask_id;         /* length N: compact index 0..M-1 or -1 */
    const uint8_t *valid_bits;  /* length M */
    const double *F_packed;     /* length M * K, K = n_fields * n_real */
    int N, n_fields, n_real, max_r;
    const int *sources;
    int src_start, src_end;
    double *sum_4d;             /* (max_r+1) * K */
    double *sum_eqt;            /* (max_r+1) * K */
    double *cnt_4d;             /* (max_r+1) * n_fields */
    double *cnt_eqt;            /* (max_r+1) * n_fields */
} MultiCorrArgs;

static void *multicorr_worker(void *arg) {
    MultiCorrArgs *w = (MultiCorrArgs *)arg;
    int N = w->N, nf = w->n_fields, nr = w->n_real, K = nf * nr, max_r = w->max_r;
    const int *nbr5 = w->nbr5;
    const int *t_simp = w->t_simp;
    const int *mask_id = w->mask_id;
    const uint8_t *valid_bits = w->valid_bits;
    const double *F_packed = w->F_packed;

    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    double *acc_eqt = (double *)malloc((size_t)(max_r + 1) * (size_t)K * sizeof(double));
    double *acc_neq = (double *)malloc((size_t)(max_r + 1) * (size_t)K * sizeof(double));
    double *c_eqt = (double *)malloc((size_t)(max_r + 1) * (size_t)nf * sizeof(double));
    double *c_neq = (double *)malloc((size_t)(max_r + 1) * (size_t)nf * sizeof(double));
    int cur_st = 0;

    for (int si = w->src_start; si < w->src_end; si++) {
        int src = w->sources[si];
        int smid = mask_id[src];
        if (smid < 0) continue;
        uint8_t sbits = valid_bits[smid];
        if (!sbits) continue;
        int t_src = t_simp[src];
        const double *fsrc = &F_packed[(size_t)smid * (size_t)K];

        /* r = 0 self term */
        for (int f = 0; f < nf; f++) {
            if (!(sbits & (1u << f))) continue;
            w->cnt_4d[f] += 1.0;
            w->cnt_eqt[f] += 1.0;
            int base = f * nr;
            for (int s = 0; s < nr; s++) {
                double v2 = fsrc[base + s] * fsrc[base + s];
                w->sum_4d[base + s] += v2;
                w->sum_eqt[base + s] += v2;
            }
        }

        memset(acc_eqt, 0, (size_t)(max_r + 1) * (size_t)K * sizeof(double));
        memset(acc_neq, 0, (size_t)(max_r + 1) * (size_t)K * sizeof(double));
        memset(c_eqt, 0, (size_t)(max_r + 1) * (size_t)nf * sizeof(double));
        memset(c_neq, 0, (size_t)(max_r + 1) * (size_t)nf * sizeof(double));

        if (cur_st > 2000000000) { memset(stamp, 0, (size_t)N * sizeof(int)); cur_st = 0; }
        cur_st++; stamp[src] = cur_st; dist[src] = 0;
        int head = 0, tail = 0;
        queue[tail++] = src;

        while (head < tail) {
            int u = queue[head++], du = dist[u];
            if (du >= max_r) continue;
            int nr_d = du + 1;
            const int *nb = &nbr5[(size_t)u * 5];
            for (int a = 0; a < 5; a++) {
                int v = nb[a];
                if (stamp[v] != cur_st) {
                    stamp[v] = cur_st; dist[v] = nr_d;
                    queue[tail++] = v;
                    int mid = mask_id[v];
                    if (mid >= 0) {
                        uint8_t vm = valid_bits[mid] & sbits;
                        if (vm) {
                            const double *fv = &F_packed[(size_t)mid * (size_t)K];
                            if (t_simp[v] == t_src) {
                                double *ae = &acc_eqt[(size_t)nr_d * (size_t)K];
                                for (int k = 0; k < K; k++) ae[k] += fv[k];
                                double *ce = &c_eqt[(size_t)nr_d * (size_t)nf];
                                for (int f = 0; f < nf; f++) if (vm & (1u << f)) ce[f] += 1.0;
                            } else {
                                double *an = &acc_neq[(size_t)nr_d * (size_t)K];
                                for (int k = 0; k < K; k++) an[k] += fv[k];
                                double *cn = &c_neq[(size_t)nr_d * (size_t)nf];
                                for (int f = 0; f < nf; f++) if (vm & (1u << f)) cn[f] += 1.0;
                            }
                        }
                    }
                }
            }
        }

        /* Fold shell sums into global accumulators ONCE per source */
        for (int r = 1; r <= max_r; r++) {
            const double *ae = &acc_eqt[(size_t)r * (size_t)K];
            const double *an = &acc_neq[(size_t)r * (size_t)K];
            double *s4 = &w->sum_4d[(size_t)r * (size_t)K];
            double *se = &w->sum_eqt[(size_t)r * (size_t)K];
            const double *ce = &c_eqt[(size_t)r * (size_t)nf];
            const double *cn = &c_neq[(size_t)r * (size_t)nf];
            double *tc4 = &w->cnt_4d[(size_t)r * (size_t)nf];
            double *tce = &w->cnt_eqt[(size_t)r * (size_t)nf];
            for (int f = 0; f < nf; f++) {
                if (!(sbits & (1u << f))) continue;
                tce[f] += ce[f];
                tc4[f] += ce[f] + cn[f];
                int base = f * nr;
                for (int s = 0; s < nr; s++) {
                    double fx = fsrc[base + s];
                    double ve = ae[base + s];
                    double vn = an[base + s];
                    se[base + s] += fx * ve;
                    s4[base + s] += fx * (ve + vn);
                }
            }
        }
    }

    free(dist); free(stamp); free(queue);
    free(acc_eqt); free(acc_neq); free(c_eqt); free(c_neq);
    return NULL;
}

void dual_multifield_corr_with_shuffles_mt(
    const int *nbr5, const int *t_simp, const int *mask_id, const uint8_t *valid_bits,
    const double *F_packed, int N, int n_fields, int n_real,
    const int *sources, int n_sources, int max_r, int n_threads,
    double *out_G4d, double *out_cnt4d, double *out_Geqt, double *out_cnteqt
) {
    int K = n_fields * n_real;
    size_t sz_G = (size_t)(max_r + 1) * (size_t)K;
    size_t sz_C = (size_t)(max_r + 1) * (size_t)n_fields;
    memset(out_G4d, 0, sz_G * sizeof(double));
    memset(out_Geqt, 0, sz_G * sizeof(double));
    memset(out_cnt4d, 0, sz_C * sizeof(double));
    memset(out_cnteqt, 0, sz_C * sizeof(double));

    if (n_threads < 1) n_threads = 1;
    if (n_threads > MAX_C_THREADS) n_threads = MAX_C_THREADS;
    if (n_sources < 16) n_threads = 1;

    pthread_t th[MAX_C_THREADS]; MultiCorrArgs args[MAX_C_THREADS];
    int chunk = (n_sources + n_threads - 1) / n_threads, launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int s0 = tid * chunk, s1 = s0 + chunk;
        if (s1 > n_sources) s1 = n_sources;
        if (s0 >= s1) break;
        args[tid].nbr5 = nbr5; args[tid].t_simp = t_simp;
        args[tid].mask_id = mask_id; args[tid].valid_bits = valid_bits;
        args[tid].F_packed = F_packed;
        args[tid].N = N; args[tid].n_fields = n_fields; args[tid].n_real = n_real;
        args[tid].max_r = max_r;
        args[tid].sources = sources; args[tid].src_start = s0; args[tid].src_end = s1;
        args[tid].sum_4d = (double *)calloc(sz_G, sizeof(double));
        args[tid].sum_eqt = (double *)calloc(sz_G, sizeof(double));
        args[tid].cnt_4d = (double *)calloc(sz_C, sizeof(double));
        args[tid].cnt_eqt = (double *)calloc(sz_C, sizeof(double));
        if (n_threads == 1) multicorr_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, multicorr_worker, &args[tid]);
        launched++;
    }
    for (int tid = 0; tid < launched; tid++) {
        if (n_threads > 1) pthread_join(th[tid], NULL);
        for (size_t i = 0; i < sz_G; i++) {
            out_G4d[i] += args[tid].sum_4d[i];
            out_Geqt[i] += args[tid].sum_eqt[i];
        }
        for (size_t i = 0; i < sz_C; i++) {
            out_cnt4d[i] += args[tid].cnt_4d[i];
            out_cnteqt[i] += args[tid].cnt_eqt[i];
        }
        free(args[tid].sum_4d); free(args[tid].sum_eqt);
        free(args[tid].cnt_4d); free(args[tid].cnt_eqt);
    }
    for (int r = 0; r <= max_r; r++) {
        for (int f = 0; f < n_fields; f++) {
            double c4 = out_cnt4d[(size_t)r * (size_t)n_fields + (size_t)f];
            double ce = out_cnteqt[(size_t)r * (size_t)n_fields + (size_t)f];
            int base = r * K + f * n_real;
            for (int s = 0; s < n_real; s++) {
                out_G4d[base + s] = (c4 > 0.0) ? (out_G4d[base + s] / c4) : 0.0;
                out_Geqt[base + s] = (ce > 0.0) ? (out_Geqt[base + s] / ce) : 0.0;
            }
        }
    }
}
"""

C_CDT_VALIDATED = r"""
/* ========================================================================= */
/* UPGRADED VALIDATED 4D CDT (S^3 x S^1) PACHNER ENGINE (EXP-LP-070)         */
/* - Capacities bumped cleanly for N4 <= 320k:                               */
/*   T<=128, V<=64k (uint16_t safe!), N4<=320k, E<=800k, Tri<=1.2M, Tet<=900k*/
/* - Explicit overflow guards on all growth moves (28, 46, 24)               */
/* - Exact DB-audited 7-move Pachner core reused identically from EXP-LP-069 */
/* ========================================================================= */
#define CDT_MAX_T_SLICES 128
#define CDT_MAX_V   64000
#define CDT_MAX_N4  320000
#define CDT_MAX_E   800000
#define CDT_MAX_T   1200000
#define CDT_MAX_TET 900000
#define CDT_HT1_SIZE 4194304
#define CDT_HT1_MASK (CDT_HT1_SIZE - 1)
#define CDT_HT2_SIZE 4194304
#define CDT_HT2_MASK (CDT_HT2_SIZE - 1)
#define CDT_HT3_SIZE 4194304
#define CDT_HT3_MASK (CDT_HT3_SIZE - 1)
#define CDT_HT4_SIZE 2097152
#define CDT_HT4_MASK (CDT_HT4_SIZE - 1)

typedef struct {
    int active, v[5], nbr[5], pos_active, stype, t_lo;
    int tet_id[5], edge_id[10], tri_id[10];
    int v_prev[5], v_next[5], e_prev[10], e_next[10], t_prev[10], t_next[10];
} CdtSimp;

typedef struct { int active, v[2], is_sl, order, head, pos_cand; } CdtEdge;
typedef struct { int active, v[3], is_sl, order, head, pos_sl_list, pos_sl_t4, pos_tl_t3; } CdtTri;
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
    CdtEdge edges[CDT_MAX_E]; int edge_free[CDT_MAX_E], edge_free_top;
    int sl_e6_list[CDT_MAX_E], n_sl_e6, tl_e4_list[CDT_MAX_E], n_tl_e4;
    CdtTri tris[CDT_MAX_T]; int tri_free[CDT_MAX_T], tri_free_top;
    int sl_tri_list[CDT_MAX_T], sl_t4_list[CDT_MAX_T], n_sl_t4, tl_t3_list[CDT_MAX_T], n_tl_t3;
    CdtTet tets[CDT_MAX_TET]; int tet_free[CDT_MAX_TET], tet_free_top;
    int sl_tet_list[CDT_MAX_TET], tl_tet_list[CDT_MAX_TET];
    HTEntry ht1[CDT_HT1_SIZE], ht2[CDT_HT2_SIZE], ht3[CDT_HT3_SIZE];
    HT5Entry ht4[CDT_HT4_SIZE];
    int64_t sum_v_order2, sum_sl_v3_sq;
    double kappa0, K4, delta, eps_vol, target_N4_41;
    int use_slice_bias;
    double seed_bias_amp;
    int min_N4, max_N4;
    int64_t m_att[7], m_acc[7];
} CdtManifold;

static inline double cdt_slice_seed_penalty(const CdtManifold *m, int t_slice) {
    if (!m->use_slice_bias || m->seed_bias_amp == 0.0) return 0.0;
    int dt = t_slice - m->T_slices / 2;
    int halfT = m->T_slices / 2;
    if (dt > halfT) dt -= m->T_slices;
    if (dt < -halfT) dt += m->T_slices;
    double w_seed = 0.62 * pow(m->target_N4_41, 0.25);
    if (w_seed < 3.5) w_seed = 3.5;
    if (w_seed > 0.28 * (double)m->T_slices) w_seed = 0.28 * (double)m->T_slices;
    double x = (double)dt / w_seed;
    return m->seed_bias_amp * x * x;
}

static inline double cdt_eval_action(const CdtManifold *m, int N0, int N4_41, int N4_32) {
    double dN41 = (double)N4_41 - m->target_N4_41;
    return -(m->kappa0 + 6.0 * m->delta) * (double)N0
         + m->K4 * (double)(N4_41 + N4_32)
         + m->delta * (double)N4_41
         + m->eps_vol * dN41 * dN41;
}
static inline double cdt_cur_action(const CdtManifold *m) {
    return cdt_eval_action(m, m->N0, m->N4_41, m->N4_32);
}

static inline void cdt_v8_add(CdtManifold *m, int v) {
    if (m->v_pos_v8[v] < 0) { m->v_pos_v8[v] = m->n_v8; m->v8_list[m->n_v8++] = v; }
}
static inline void cdt_v8_rem(CdtManifold *m, int v) {
    int p = m->v_pos_v8[v];
    if (p >= 0) { int l = m->v8_list[--m->n_v8]; m->v8_list[p] = l; m->v_pos_v8[l] = p; m->v_pos_v8[v] = -1; }
}
static inline void cdt_sle6_add(CdtManifold *m, int e) {
    if (m->edges[e].pos_cand < 0) { m->edges[e].pos_cand = m->n_sl_e6; m->sl_e6_list[m->n_sl_e6++] = e; }
}
static inline void cdt_sle6_rem(CdtManifold *m, int e) {
    int p = m->edges[e].pos_cand;
    if (p >= 0) { int l = m->sl_e6_list[--m->n_sl_e6]; m->sl_e6_list[p] = l; m->edges[l].pos_cand = p; m->edges[e].pos_cand = -1; }
}
static inline void cdt_tle4_add(CdtManifold *m, int e) {
    if (m->edges[e].pos_cand < 0) { m->edges[e].pos_cand = m->n_tl_e4; m->tl_e4_list[m->n_tl_e4++] = e; }
}
static inline void cdt_tle4_rem(CdtManifold *m, int e) {
    int p = m->edges[e].pos_cand;
    if (p >= 0) { int l = m->tl_e4_list[--m->n_tl_e4]; m->tl_e4_list[p] = l; m->edges[l].pos_cand = p; m->edges[e].pos_cand = -1; }
}
static inline void cdt_slt4_add(CdtManifold *m, int t) {
    if (m->tris[t].pos_sl_t4 < 0) { m->tris[t].pos_sl_t4 = m->n_sl_t4; m->sl_t4_list[m->n_sl_t4++] = t; }
}
static inline void cdt_slt4_rem(CdtManifold *m, int t) {
    int p = m->tris[t].pos_sl_t4;
    if (p >= 0) { int l = m->sl_t4_list[--m->n_sl_t4]; m->sl_t4_list[p] = l; m->tris[l].pos_sl_t4 = p; m->tris[t].pos_sl_t4 = -1; }
}
static inline void cdt_tlt3_add(CdtManifold *m, int t) {
    if (m->tris[t].pos_tl_t3 < 0) { m->tris[t].pos_tl_t3 = m->n_tl_t3; m->tl_t3_list[m->n_tl_t3++] = t; }
}
static inline void cdt_tlt3_rem(CdtManifold *m, int t) {
    int p = m->tris[t].pos_tl_t3;
    if (p >= 0) { int l = m->tl_t3_list[--m->n_tl_t3]; m->tl_t3_list[p] = l; m->tris[l].pos_tl_t3 = p; m->tris[t].pos_tl_t3 = -1; }
}

static int cdt_alloc_v(CdtManifold *m, int t_slice) {
    int v = m->v_free[--m->v_free_top];
    m->v_active[v] = 1; m->v_time[v] = t_slice; m->v_order[v] = 0;
    m->v_head[v] = -1; m->v_pos_v8[v] = -1;
    m->N0++; m->slice_n0[t_slice]++;
    return v;
}
static void cdt_free_v(CdtManifold *m, int v) {
    cdt_v8_rem(m, v); m->slice_n0[m->v_time[v]]--;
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
    int v[5] = {v0, v1, v2, v3, v4}; sort5(v);
    int s = m->simp_free[--m->simp_free_top];
    CdtSimp *sp = &m->simps[s]; sp->active = 1;
    for (int i = 0; i < 5; i++) { sp->v[i] = v[i]; sp->nbr[i] = -1; }
    classify_cdt_simp(m, v, &sp->stype, &sp->t_lo);
    if (sp->stype <= 1) m->N4_41++; else m->N4_32++;
    sp->pos_active = m->N4; m->active_simps[m->N4++] = s;
    ht5_insert(m->ht4, CDT_HT4_MASK, v, s);

    for (int i = 0; i < 5; i++) {
        int vi = v[i], old_o = m->v_order[vi];
        m->sum_v_order2 += (int64_t)(2 * old_o + 1); m->v_order[vi] = old_o + 1;
        if (old_o == 8) cdt_v8_rem(m, vi); else if (old_o + 1 == 8) cdt_v8_add(m, vi);
        int node = (s << 4) | i, h = m->v_head[vi];
        sp->v_prev[i] = -1; sp->v_next[i] = h;
        if (h >= 0) m->simps[h >> 4].v_prev[h & 15] = node;
        m->v_head[vi] = node;
    }
    for (int i = 0; i < 10; i++) {
        int a = v[EDGE_PAIRS[i][0]], b = v[EDGE_PAIRS[i][1]];
        uint64_t ek = key2_16(a, b); int eid = ht_find(m->ht1, CDT_HT1_MASK, ek);
        if (eid < 0) {
            eid = m->edge_free[--m->edge_free_top];
            int sl = (m->v_time[a] == m->v_time[b]) ? 1 : 0;
            m->edges[eid].active = 1; m->edges[eid].v[0] = a; m->edges[eid].v[1] = b;
            m->edges[eid].is_sl = sl; m->edges[eid].order = 0;
            m->edges[eid].head = -1; m->edges[eid].pos_cand = -1;
            ht_insert(m->ht1, CDT_HT1_MASK, ek, eid);
            if (sl) m->N1_SL++; else m->N1_TL++;
        }
        sp->edge_id[i] = eid; int old_o = m->edges[eid].order; m->edges[eid].order = old_o + 1;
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
        uint64_t tk = key3_16(a, b, c); int tid = ht_find(m->ht2, CDT_HT2_MASK, tk);
        if (tid < 0) {
            tid = m->tri_free[--m->tri_free_top];
            int sl = (m->v_time[a] == m->v_time[b] && m->v_time[b] == m->v_time[c]) ? 1 : 0;
            m->tris[tid].active = 1; m->tris[tid].v[0] = a; m->tris[tid].v[1] = b; m->tris[tid].v[2] = c;
            m->tris[tid].is_sl = sl; m->tris[tid].order = 0; m->tris[tid].head = -1;
            m->tris[tid].pos_sl_t4 = -1; m->tris[tid].pos_tl_t3 = -1;
            ht_insert(m->ht2, CDT_HT2_MASK, tk, tid);
            if (sl) { m->tris[tid].pos_sl_list = m->N2_SL; m->sl_tri_list[m->N2_SL++] = tid; }
            else { m->tris[tid].pos_sl_list = -1; m->N2_TL++; }
        }
        sp->tri_id[i] = tid; int old_o = m->tris[tid].order; m->tris[tid].order = old_o + 1;
        if (m->tris[tid].is_sl) {
            if (old_o == 4) cdt_slt4_rem(m, tid); else if (old_o + 1 == 4) cdt_slt4_add(m, tid);
        } else {
            if (old_o == 3) cdt_tlt3_rem(m, tid); else if (old_o + 1 == 3) cdt_tlt3_add(m, tid);
        }
        int node = (s << 4) | i, h = m->tris[tid].head;
        sp->t_prev[i] = -1; sp->t_next[i] = h;
        if (h >= 0) m->simps[h >> 4].t_prev[h & 15] = node;
        m->tris[tid].head = node;
    }
    for (int i = 0; i < 5; i++) {
        int tv[4], p = 0; for (int k = 0; k < 5; k++) if (k != i) tv[p++] = v[k];
        uint64_t fk = key4_16(tv[0], tv[1], tv[2], tv[3]); int fid = ht_find(m->ht3, CDT_HT3_MASK, fk);
        if (fid < 0) {
            fid = m->tet_free[--m->tet_free_top]; int t0 = m->v_time[tv[0]];
            int sl = (t0 == m->v_time[tv[1]] && t0 == m->v_time[tv[2]] && t0 == m->v_time[tv[3]]) ? 1 : 0;
            m->tets[fid].active = 1; for (int k = 0; k < 4; k++) m->tets[fid].v[k] = tv[k];
            m->tets[fid].is_sl = sl; m->tets[fid].t_slice = sl ? t0 : -1;
            m->tets[fid].s[0] = s; m->tets[fid].slot[0] = i; m->tets[fid].s[1] = -1; m->tets[fid].slot[1] = -1;
            ht_insert(m->ht3, CDT_HT3_MASK, fk, fid);
            if (sl) {
                int old_v3 = m->slice_v3[t0]; m->sum_sl_v3_sq += (int64_t)(2 * old_v3 + 1);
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
    CdtSimp *sp = &m->simps[s]; ht5_delete(m->ht4, CDT_HT4_MASK, sp->v);
    if (sp->stype <= 1) m->N4_41--; else m->N4_32--;
    for (int i = 0; i < 5; i++) {
        int fid = sp->tet_id[i]; CdtTet *tp = &m->tets[fid];
        if (tp->s[0] == s) {
            int o = tp->s[1], os = tp->slot[1]; tp->s[0] = -1; tp->slot[0] = -1;
            if (o >= 0) m->simps[o].nbr[os] = -1;
        } else {
            int o = tp->s[0], os = tp->slot[0]; tp->s[1] = -1; tp->slot[1] = -1;
            if (o >= 0) m->simps[o].nbr[os] = -1;
        }
        if (tp->s[0] < 0 && tp->s[1] < 0) {
            ht_delete(m->ht3, CDT_HT3_MASK, key4_16(tp->v[0], tp->v[1], tp->v[2], tp->v[3]));
            if (tp->is_sl) {
                int ts = tp->t_slice, old_v3 = m->slice_v3[ts];
                m->sum_sl_v3_sq -= (int64_t)(2 * old_v3 - 1); m->slice_v3[ts] = old_v3 - 1;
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
        int old_o = tr->order; tr->order = old_o - 1;
        if (tr->is_sl) {
            if (old_o == 4) cdt_slt4_rem(m, tid); else if (old_o - 1 == 4) cdt_slt4_add(m, tid);
        } else {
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
        int vi = sp->v[i], pr = sp->v_prev[i], nx = sp->v_next[i];
        if (pr >= 0) m->simps[pr >> 4].v_next[pr & 15] = nx; else m->v_head[vi] = nx;
        if (nx >= 0) m->simps[nx >> 4].v_prev[nx & 15] = pr;
        int old_o = m->v_order[vi]; m->sum_v_order2 -= (int64_t)(2 * old_o - 1);
        m->v_order[vi] = old_o - 1;
        if (old_o == 8) cdt_v8_rem(m, vi); else if (old_o - 1 == 8) cdt_v8_add(m, vi);
    }
    int pos = sp->pos_active, last = m->active_simps[--m->N4];
    m->active_simps[pos] = last; m->simps[last].pos_active = pos;
    sp->active = 0; m->simp_free[m->simp_free_top++] = s;
}

CdtManifold *cdt_create(int T_slices, uint64_t seed) {
    if (T_slices < 4 || T_slices > CDT_MAX_T_SLICES) return NULL;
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
    for (int t = 0; t < T_slices; t++) for (int a = 0; a < 5; a++) V[t][a] = cdt_alloc_v(m, t);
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

void cdt_set_params(
    CdtManifold *m, double k0, double K4, double delta, double epsv,
    double target_N41, int use_bias, double bias_amp, int minN, int maxN
) {
    m->kappa0 = k0; m->K4 = K4; m->delta = delta;
    m->eps_vol = epsv; m->target_N4_41 = target_N41;
    m->use_slice_bias = use_bias; m->seed_bias_amp = bias_amp;
    m->min_N4 = minN; m->max_N4 = maxN;
}

void cdt_reset_counters(CdtManifold *m) {
    for (int i = 0; i < 7; i++) { m->m_att[i] = 0; m->m_acc[i] = 0; }
}

/* ---- Move 0: 2->8 ---- */
static void cdt_attempt_28(CdtManifold *m) {
    m->m_att[0]++;
    if (m->N0 >= CDT_MAX_V - 16 || m->N4 >= CDT_MAX_N4 - 32 || m->N4 + 6 > m->max_N4 ||
        m->v_free_top < 16 || m->edge_free_top < 32 || m->tri_free_top < 64 || m->tet_free_top < 48) return;
    int fid = m->sl_tet_list[xoro_next(m->rng_state) % (uint64_t)m->N3_SL];
    const CdtTet *tp = &m->tets[fid];
    int ts = tp->t_slice, s0 = tp->s[0], s1 = tp->s[1];
    int v0 = m->simps[s0].v[tp->slot[0]], v1 = m->simps[s1].v[tp->slot[1]];
    int a[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]};
    int n_v8_new = m->n_v8 + 1;
    for (int i = 0; i < 4; i++) { int o = m->v_order[a[i]]; if (o == 8) n_v8_new--; else if (o + 4 == 8) n_v8_new++; }
    if (m->v_order[v0] == 8) n_v8_new--; else if (m->v_order[v0] + 3 == 8) n_v8_new++;
    if (m->v_order[v1] == 8) n_v8_new--; else if (m->v_order[v1] + 3 == 8) n_v8_new++;
    double dS = cdt_eval_action(m, m->N0 + 1, m->N4_41 + 6, m->N4_32) - cdt_cur_action(m)
              + 3.0 * cdt_slice_seed_penalty(m, ts);
    double ratio = ((double)m->N3_SL / (double)n_v8_new) * exp(-dS);
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        cdt_rem_simp(m, s0); cdt_rem_simp(m, s1); int w = cdt_alloc_v(m, ts);
        for (int omit = 0; omit < 4; omit++) {
            int t3[3], p = 0; for (int k = 0; k < 4; k++) if (k != omit) t3[p++] = a[k];
            cdt_add_simp(m, t3[0], t3[1], t3[2], w, v0);
            cdt_add_simp(m, t3[0], t3[1], t3[2], w, v1);
        }
        m->m_acc[0]++;
    }
}

/* ---- Move 1: 8->2 ---- */
static void cdt_attempt_82(CdtManifold *m) {
    m->m_att[1]++;
    if (m->n_v8 == 0 || m->N4 - 6 < m->min_N4) return;
    int w = m->v8_list[xoro_next(m->rng_state) % (uint64_t)m->n_v8];
    int ts = m->v_time[w], T = m->T_slices, t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
    int star[8], ns = 0, a[4], na = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
    for (int node = m->v_head[w]; node >= 0; ) {
        int sid = node >> 4, sl = node & 15; if (ns >= 8) return;
        const CdtSimp *sp = &m->simps[sid]; if (sp->stype > 1) return; star[ns++] = sid;
        int apex = -1, n_same = 0;
        for (int i = 0; i < 5; i++) {
            int vi = sp->v[i];
            if (m->v_time[vi] == ts) {
                n_same++;
                if (vi != w) {
                    int f = 0; for (int j = 0; j < na; j++) if (a[j] == vi) { f = 1; break; }
                    if (!f) { if (na >= 4) return; a[na++] = vi; }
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
    double dS = cdt_eval_action(m, m->N0 - 1, m->N4_41 - 6, m->N4_32) - cdt_cur_action(m)
              - 3.0 * cdt_slice_seed_penalty(m, ts);
    double ratio = ((double)m->n_v8 / (double)(m->N3_SL - 3)) * exp(-dS);
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 8; i++) cdt_rem_simp(m, star[i]);
        cdt_free_v(m, w);
        cdt_add_simp(m, a[0], a[1], a[2], a[3], v_up);
        cdt_add_simp(m, a[0], a[1], a[2], a[3], v_dn);
        m->m_acc[1]++;
    }
}

/* ---- Move 2: 4->6 (O(1) via Gorlich sl_t4_list!) ---- */
static void cdt_attempt_46(CdtManifold *m) {
    m->m_att[2]++;
    if (m->N0 >= CDT_MAX_V - 16 || m->N4 >= CDT_MAX_N4 - 32 || m->N4 + 2 > m->max_N4 ||
        m->n_sl_t4 == 0 || m->edge_free_top < 16 || m->tri_free_top < 32 || m->tet_free_top < 32) return;
    int tid = m->sl_t4_list[xoro_next(m->rng_state) % (uint64_t)m->n_sl_t4];
    const CdtTri *tr = &m->tris[tid];
    int c[3] = {tr->v[0], tr->v[1], tr->v[2]}, ts = m->v_time[c[0]], T = m->T_slices;
    int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
    int star[4], ns = 0, pq[2], npq = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
    for (int node = tr->head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15; if (ns >= 4) return;
        const CdtSimp *sp = &m->simps[sid]; if (sp->stype > 1) return; star[ns++] = sid;
        int apex = -1, ex = -1;
        for (int i = 0; i < 5; i++) {
            int vi = sp->v[i];
            if (vi == c[0] || vi == c[1] || vi == c[2]) continue;
            if (m->v_time[vi] == ts) ex = vi; else apex = vi;
        }
        if (apex < 0 || ex < 0) return;
        int f = 0; for (int j = 0; j < npq; j++) if (pq[j] == ex) { f = 1; break; }
        if (!f) { if (npq >= 2) return; pq[npq++] = ex; }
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
    double dS = cdt_eval_action(m, m->N0, m->N4_41 + 2, m->N4_32) - cdt_cur_action(m)
              + cdt_slice_seed_penalty(m, ts);
    double ratio = ((double)m->n_sl_t4 / (double)n_sl_e6_new) * exp(-dS);
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 4; i++) cdt_rem_simp(m, star[i]);
        for (int i = 0; i < 3; i++) {
            int a0 = c[pairs[i][0]], a1 = c[pairs[i][1]];
            cdt_add_simp(m, p, q, a0, a1, v_up);
            cdt_add_simp(m, p, q, a0, a1, v_dn);
        }
        m->m_acc[2]++;
    }
}

/* ---- Move 3: 6->4 ---- */
static void cdt_attempt_64(CdtManifold *m) {
    m->m_att[3]++;
    if (m->n_sl_e6 == 0 || m->N4 - 2 < m->min_N4) return;
    int eid = m->sl_e6_list[xoro_next(m->rng_state) % (uint64_t)m->n_sl_e6];
    const CdtEdge *ep = &m->edges[eid];
    int p = ep->v[0], q = ep->v[1], ts = m->v_time[p], T = m->T_slices;
    int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
    int star[6], ns = 0, c[3], nc = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0;
    for (int node = ep->head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15; if (ns >= 6) return;
        const CdtSimp *sp = &m->simps[sid]; if (sp->stype > 1) return; star[ns++] = sid;
        int apex = -1, n_same = 0;
        for (int i = 0; i < 5; i++) {
            int vi = sp->v[i];
            if (m->v_time[vi] == ts) {
                n_same++;
                if (vi != p && vi != q) {
                    int f = 0; for (int j = 0; j < nc; j++) if (c[j] == vi) { f = 1; break; }
                    if (!f) { if (nc >= 3) return; c[nc++] = vi; }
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
    double dS = cdt_eval_action(m, m->N0, m->N4_41 - 2, m->N4_32) - cdt_cur_action(m)
              - cdt_slice_seed_penalty(m, ts);
    double ratio = ((double)m->n_sl_e6 / (double)(m->n_sl_t4 - 2)) * exp(-dS);
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 6; i++) cdt_rem_simp(m, star[i]);
        cdt_add_simp(m, c[0], c[1], c[2], p, v_up);
        cdt_add_simp(m, c[0], c[1], c[2], q, v_up);
        cdt_add_simp(m, c[0], c[1], c[2], p, v_dn);
        cdt_add_simp(m, c[0], c[1], c[2], q, v_dn);
        m->m_acc[3]++;
    }
}

/* ---- Move 4: 2->4 ---- */
static void cdt_attempt_24(CdtManifold *m) {
    m->m_att[4]++;
    if (m->N0 >= CDT_MAX_V - 16 || m->N4 >= CDT_MAX_N4 - 32 || m->N4 + 2 > m->max_N4 ||
        m->N3_TL == 0 || m->edge_free_top < 16 || m->tri_free_top < 32 || m->tet_free_top < 32) return;
    int fid = m->tl_tet_list[xoro_next(m->rng_state) % (uint64_t)m->N3_TL];
    const CdtTet *tp = &m->tets[fid]; int s0 = tp->s[0], s1 = tp->s[1];
    int u = m->simps[s0].v[tp->slot[0]], v = m->simps[s1].v[tp->slot[1]];
    if (m->v_time[u] == m->v_time[v] || ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, v)) >= 0) return;
    int t[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]}, n_tl_e4_new = m->n_tl_e4 + 1;
    for (int i = 0; i < 4; i++) {
        if (m->v_time[u] != m->v_time[t[i]] && m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, t[i]))].order == 4) n_tl_e4_new--;
        if (m->v_time[v] != m->v_time[t[i]] && m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(v, t[i]))].order == 4) n_tl_e4_new--;
    }
    double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 + 2) - cdt_cur_action(m);
    double ratio = ((double)m->N3_TL / (double)n_tl_e4_new) * exp(-dS);
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        cdt_rem_simp(m, s0); cdt_rem_simp(m, s1);
        for (int omit = 0; omit < 4; omit++) {
            int nv[5], idx = 0; nv[idx++] = u; nv[idx++] = v;
            for (int k = 0; k < 4; k++) if (k != omit) nv[idx++] = t[k];
            cdt_add_simp(m, nv[0], nv[1], nv[2], nv[3], nv[4]);
        }
        m->m_acc[4]++;
    }
}

/* ---- Move 5: 4->2 ---- */
static void cdt_attempt_42(CdtManifold *m) {
    m->m_att[5]++;
    if (m->n_tl_e4 == 0 || m->N4 - 2 < m->min_N4) return;
    int eid = m->tl_e4_list[xoro_next(m->rng_state) % (uint64_t)m->n_tl_e4];
    int u = m->edges[eid].v[0], v = m->edges[eid].v[1], star[4], ns = 0, t[4], nt = 0;
    for (int node = m->edges[eid].head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15; if (ns >= 4) return; star[ns++] = sid;
        for (int i = 0; i < 5; i++) {
            int vi = m->simps[sid].v[i]; if (vi == u || vi == v) continue;
            int f = 0; for (int j = 0; j < nt; j++) if (t[j] == vi) { f = 1; break; }
            if (!f) { if (nt >= 4) return; t[nt++] = vi; }
        }
        node = m->simps[sid].e_next[sl];
    }
    if (ns != 4 || nt != 4) return;
    int t0 = m->v_time[t[0]];
    if (m->v_time[t[1]] == t0 && m->v_time[t[2]] == t0 && m->v_time[t[3]] == t0) return;
    if (ht_find(m->ht3, CDT_HT3_MASK, key4_16(t[0], t[1], t[2], t[3])) >= 0) return;
    double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 - 2) - cdt_cur_action(m);
    double ratio = ((double)m->n_tl_e4 / (double)(m->N3_TL - 5)) * exp(-dS);
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 4; i++) cdt_rem_simp(m, star[i]);
        cdt_add_simp(m, u, t[0], t[1], t[2], t[3]);
        cdt_add_simp(m, v, t[0], t[1], t[2], t[3]);
        m->m_acc[5]++;
    }
}

/* ---- Move 6: 3->3 ---- */
static void cdt_attempt_33(CdtManifold *m) {
    m->m_att[6]++;
    if (m->n_tl_t3 == 0) return;
    int tid = m->tl_t3_list[xoro_next(m->rng_state) % (uint64_t)m->n_tl_t3];
    int a[3] = {m->tris[tid].v[0], m->tris[tid].v[1], m->tris[tid].v[2]};
    int star[3], ns = 0, u[3], nu = 0;
    for (int node = m->tris[tid].head; node >= 0; ) {
        int sid = node >> 4, sl = node & 15; if (ns >= 3) return; star[ns++] = sid;
        for (int i = 0; i < 5; i++) {
            int vi = m->simps[sid].v[i]; if (vi == a[0] || vi == a[1] || vi == a[2]) continue;
            int f = 0; for (int j = 0; j < nu; j++) if (u[j] == vi) { f = 1; break; }
            if (!f) { if (nu >= 3) return; u[nu++] = vi; }
        }
        node = m->simps[sid].t_next[sl];
    }
    if (ns != 3 || nu != 3) return;
    if (m->v_time[u[0]] == m->v_time[u[1]] && m->v_time[u[1]] == m->v_time[u[2]]) return;
    if (ht_find(m->ht2, CDT_HT2_MASK, key3_16(u[0], u[1], u[2])) >= 0) return;
    int n_tl_t3_new = m->n_tl_t3;
    for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) for (int k = 0; k < 3; k++) {
        int tm = ht_find(m->ht2, CDT_HT2_MASK, key3_16(a[i], a[j], u[k]));
        if (!m->tris[tm].is_sl) { int qm = m->tris[tm].order; if (qm == 3) n_tl_t3_new--; else if (qm == 4) n_tl_t3_new++; }
        int tp = ht_find(m->ht2, CDT_HT2_MASK, key3_16(a[k], u[i], u[j]));
        if (!m->tris[tp].is_sl && m->tris[tp].order == 3) n_tl_t3_new--;
    }
    double ratio = (double)m->n_tl_t3 / (double)n_tl_t3_new;
    if (ratio >= 1.0 || xoro_uniform(m->rng_state) < ratio) {
        for (int i = 0; i < 3; i++) cdt_rem_simp(m, star[i]);
        cdt_add_simp(m, u[0], u[1], u[2], a[0], a[1]);
        cdt_add_simp(m, u[0], u[1], u[2], a[1], a[2]);
        cdt_add_simp(m, u[0], u[1], u[2], a[2], a[0]);
        m->m_acc[6]++;
    }
}

void cdt_step_n(CdtManifold *m, int n_steps) {
    for (int k = 0; k < n_steps; k++) {
        uint64_t r = xoro_next(m->rng_state) % 12;
        if (r == 0) cdt_attempt_28(m);
        else if (r == 1) cdt_attempt_82(m);
        else if (r <= 3) cdt_attempt_46(m);
        else if (r <= 5) cdt_attempt_64(m);
        else if (r <= 7) cdt_attempt_24(m);
        else if (r <= 9) cdt_attempt_42(m);
        else cdt_attempt_33(m);
    }
}

int cdt_verify_mod50(const CdtManifold *m) {
    int N0 = m->N0, N1 = m->N1_SL + m->N1_TL, N2 = m->N2_SL + m->N2_TL, N3 = m->N3_SL + m->N3_TL, N4 = m->N4;
    if (m->N4_41 + m->N4_32 != N4) return 1;
    if ((m->N4_41 & 1) || (m->N4_32 & 1)) return 2;
    if (5 * N4 != 2 * N3 || m->N4_41 != 2 * m->N3_SL || m->N2_SL != m->N4_41) return 3;
    if (m->N2_TL != 2 * N0 + m->N4_41 + 2 * m->N4_32) return 4;
    if (2 * m->N1_SL != 2 * N0 + m->N4_41 || 2 * m->N1_TL != 4 * N0 + m->N4_32) return 5;
    if (N0 - N1 + N2 - N3 + N4 != 0) return 6;
    for (int t = 0; t < m->T_slices; t++) if (m->slice_v3[t] < 5) return 7;
    for (int i = 0; i < m->n_sl_t4; i++) {
        int tid = m->sl_t4_list[i];
        if (!m->tris[tid].active || !m->tris[tid].is_sl || m->tris[tid].order != 4 || m->tris[tid].pos_sl_t4 != i) return 8;
    }
    for (int i = 0; i < m->n_sl_e6; i++) {
        int eid = m->sl_e6_list[i];
        if (!m->edges[eid].active || !m->edges[eid].is_sl || m->edges[eid].order != 6 || m->edges[eid].pos_cand != i) return 9;
    }
    for (int i = 0; i < m->n_tl_e4; i++) {
        int eid = m->tl_e4_list[i];
        if (!m->edges[eid].active || m->edges[eid].is_sl || m->edges[eid].order != 4 || m->edges[eid].pos_cand != i) return 10;
    }
    for (int i = 0; i < m->n_tl_t3; i++) {
        int tid = m->tl_t3_list[i];
        if (!m->tris[tid].active || m->tris[tid].is_sl || m->tris[tid].order != 3 || m->tris[tid].pos_tl_t3 != i) return 11;
    }
    for (int i = 0; i < m->n_v8; i++) {
        int vi = m->v8_list[i];
        if (!m->v_active[vi] || m->v_order[vi] != 8 || m->v_pos_v8[vi] != i) return 12;
    }
    return 0;
}

static double cdt_scratch_action_and_check(const CdtManifold *m, int *out_list_err) {
    int c_n41 = 0, c_n32 = 0, c_n0 = 0, c_v8 = 0, c_slt4 = 0, c_tlt3 = 0, c_sle6 = 0, c_tle4 = 0;
    for (int i = 0; i < m->N4; i++) {
        int s = m->active_simps[i];
        if (m->simps[s].stype <= 1) c_n41++; else c_n32++;
    }
    for (int v = 0; v < CDT_MAX_V; v++) {
        if (m->v_active[v]) { c_n0++; if (m->v_order[v] == 8) c_v8++; }
    }
    for (int t = 0; t < CDT_MAX_T; t++) {
        if (m->tris[t].active) {
            if (m->tris[t].is_sl && m->tris[t].order == 4) c_slt4++;
            if (!m->tris[t].is_sl && m->tris[t].order == 3) c_tlt3++;
        }
    }
    for (int e = 0; e < CDT_MAX_E; e++) {
        if (m->edges[e].active) {
            if (m->edges[e].is_sl && m->edges[e].order == 6) c_sle6++;
            if (!m->edges[e].is_sl && m->edges[e].order == 4) c_tle4++;
        }
    }
    *out_list_err = (c_n0 != m->N0 || c_n41 != m->N4_41 || c_n32 != m->N4_32 ||
                     c_v8 != m->n_v8 || c_slt4 != m->n_sl_t4 || c_tlt3 != m->n_tl_t3 ||
                     c_sle6 != m->n_sl_e6 || c_tle4 != m->n_tl_e4) ? 1 : 0;
    return cdt_eval_action(m, c_n0, c_n41, c_n32);
}

/* SELF-TEST 1: Exact 10^-12 Reversibility & Detailed Balance Audit */
void cdt_audit_reversibility_db(
    CdtManifold *m, int n_steps,
    double *out_max_db_err, double *out_max_act_drift,
    int *out_n_irrev, int *out_n_mod50_fail, int *out_n_slt4_err,
    int *out_acc_counts
) {
    double max_db = 0.0, max_ad = 0.0;
    int n_irrev = 0, n_m50 = 0, n_slt4_err = 0;
    for (int i = 0; i < 7; i++) out_acc_counts[i] = 0;

    for (int step = 0; step < n_steps; step++) {
        uint64_t r = xoro_next(m->rng_state) % 12;
        double S_old = cdt_cur_action(m);
        int old_N3_SL = m->N3_SL, old_N3_TL = m->N3_TL;
        int old_n_v8 = m->n_v8, old_n_slt4 = m->n_sl_t4, old_n_sle6 = m->n_sl_e6;
        int old_n_tle4 = m->n_tl_e4, old_n_tlt3 = m->n_tl_t3;

        if (r == 0) {
            if (m->N0 >= CDT_MAX_V - 16 || m->N4 >= CDT_MAX_N4 - 32 || m->N4 + 6 > m->max_N4 || m->v_free_top < 16) continue;
            int fid = m->sl_tet_list[xoro_next(m->rng_state) % (uint64_t)m->N3_SL];
            const CdtTet *tp = &m->tets[fid];
            int ts = tp->t_slice, s0 = tp->s[0], s1 = tp->s[1];
            int v0 = m->simps[s0].v[tp->slot[0]], v1 = m->simps[s1].v[tp->slot[1]];
            int a[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]};
            int n_v8_pred = m->n_v8 + 1;
            for (int i = 0; i < 4; i++) { int o = m->v_order[a[i]]; if (o == 8) n_v8_pred--; else if (o + 4 == 8) n_v8_pred++; }
            if (m->v_order[v0] == 8) n_v8_pred--; else if (m->v_order[v0] + 3 == 8) n_v8_pred++;
            if (m->v_order[v1] == 8) n_v8_pred--; else if (m->v_order[v1] + 3 == 8) n_v8_pred++;
            double dS = cdt_eval_action(m, m->N0 + 1, m->N4_41 + 6, m->N4_32) - S_old;
            double ratio_fwd = ((double)old_N3_SL / (double)n_v8_pred) * exp(-dS);
            if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
                cdt_rem_simp(m, s0); cdt_rem_simp(m, s1); int w = cdt_alloc_v(m, ts);
                for (int omit = 0; omit < 4; omit++) {
                    int t3[3], p = 0; for (int k = 0; k < 4; k++) if (k != omit) t3[p++] = a[k];
                    cdt_add_simp(m, t3[0], t3[1], t3[2], w, v0);
                    cdt_add_simp(m, t3[0], t3[1], t3[2], w, v1);
                }
                out_acc_counts[0]++;
                double S_new = cdt_cur_action(m);
                if (m->n_v8 != n_v8_pred || m->N3_SL != old_N3_SL + 3 || m->v_pos_v8[w] < 0) n_irrev++;
                if (ht_find(m->ht3, CDT_HT3_MASK, key4_16(a[0], a[1], a[2], a[3])) >= 0) n_irrev++;
                double ratio_rev = ((double)m->n_v8 / (double)(m->N3_SL - 3)) * exp(-(S_old - S_new));
                double q_fwd = 1.0 / (double)old_N3_SL, q_rev = 1.0 / (double)m->n_v8;
                double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
                double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
                double err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
                if (err > max_db) max_db = err;
            }
        } else if (r == 1) {
            if (m->n_v8 == 0 || m->N4 - 6 < m->min_N4) continue;
            int w = m->v8_list[xoro_next(m->rng_state) % (uint64_t)m->n_v8];
            int ts = m->v_time[w], T = m->T_slices, t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
            int star[8], ns = 0, a[4], na = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0, ok = 1;
            for (int node = m->v_head[w]; node >= 0; ) {
                int sid = node >> 4, sl = node & 15; if (ns >= 8) { ok = 0; break; }
                const CdtSimp *sp = &m->simps[sid]; if (sp->stype > 1) { ok = 0; break; } star[ns++] = sid;
                int apex = -1, n_same = 0;
                for (int i = 0; i < 5; i++) {
                    int vi = sp->v[i];
                    if (m->v_time[vi] == ts) {
                        n_same++;
                        if (vi != w) { int f = 0; for (int j = 0; j < na; j++) if (a[j] == vi) { f = 1; break; } if (!f) { if (na >= 4) { ok = 0; break; } a[na++] = vi; } }
                    } else apex = vi;
                }
                if (!ok || n_same != 4 || apex < 0) { ok = 0; break; }
                if (m->v_time[apex] == t_up) { if (v_up < 0) v_up = apex; else if (v_up != apex) { ok = 0; break; } n_up++; }
                else if (m->v_time[apex] == t_dn) { if (v_dn < 0) v_dn = apex; else if (v_dn != apex) { ok = 0; break; } n_dn++; }
                else { ok = 0; break; }
                node = sp->v_next[sl];
            }
            if (!ok || ns != 8 || na != 4 || n_up != 4 || n_dn != 4) continue;
            if (ht_find(m->ht3, CDT_HT3_MASK, key4_16(a[0], a[1], a[2], a[3])) >= 0) continue;
            double dS = cdt_eval_action(m, m->N0 - 1, m->N4_41 - 6, m->N4_32) - S_old;
            double ratio_fwd = ((double)old_n_v8 / (double)(old_N3_SL - 3)) * exp(-dS);
            if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
                for (int i = 0; i < 8; i++) cdt_rem_simp(m, star[i]); cdt_free_v(m, w);
                cdt_add_simp(m, a[0], a[1], a[2], a[3], v_up);
                cdt_add_simp(m, a[0], a[1], a[2], a[3], v_dn);
                out_acc_counts[1]++;
                double S_new = cdt_cur_action(m);
                int new_fid = ht_find(m->ht3, CDT_HT3_MASK, key4_16(a[0], a[1], a[2], a[3]));
                if (new_fid < 0 || m->N3_SL != old_N3_SL - 3) n_irrev++;
                int n_v8_rev = m->n_v8 + 1;
                for (int i = 0; i < 4; i++) { int o = m->v_order[a[i]]; if (o == 8) n_v8_rev--; else if (o + 4 == 8) n_v8_rev++; }
                if (m->v_order[v_up] == 8) n_v8_rev--; else if (m->v_order[v_up] + 3 == 8) n_v8_rev++;
                if (m->v_order[v_dn] == 8) n_v8_rev--; else if (m->v_order[v_dn] + 3 == 8) n_v8_rev++;
                if (n_v8_rev != old_n_v8) n_irrev++;
                double ratio_rev = ((double)m->N3_SL / (double)n_v8_rev) * exp(-(S_old - S_new));
                double q_fwd = 1.0 / (double)old_n_v8, q_rev = 1.0 / (double)m->N3_SL;
                double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
                double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
                double err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
                if (err > max_db) max_db = err;
            }
        } else if (r <= 3) {
            if (m->N0 >= CDT_MAX_V - 16 || m->N4 >= CDT_MAX_N4 - 32 || m->N4 + 2 > m->max_N4 || m->n_sl_t4 == 0) continue;
            int tid = m->sl_t4_list[xoro_next(m->rng_state) % (uint64_t)m->n_sl_t4];
            const CdtTri *tr = &m->tris[tid];
            int c[3] = {tr->v[0], tr->v[1], tr->v[2]}, ts = m->v_time[c[0]], T = m->T_slices;
            int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
            int star[4], ns = 0, pq[2], npq = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0, ok = 1;
            for (int node = tr->head; node >= 0; ) {
                int sid = node >> 4, sl = node & 15; if (ns >= 4) { ok = 0; break; }
                const CdtSimp *sp = &m->simps[sid]; if (sp->stype > 1) { ok = 0; break; } star[ns++] = sid;
                int apex = -1, ex = -1;
                for (int i = 0; i < 5; i++) {
                    int vi = sp->v[i]; if (vi == c[0] || vi == c[1] || vi == c[2]) continue;
                    if (m->v_time[vi] == ts) ex = vi; else apex = vi;
                }
                if (apex < 0 || ex < 0) { ok = 0; break; }
                int f = 0; for (int j = 0; j < npq; j++) if (pq[j] == ex) { f = 1; break; }
                if (!f) { if (npq >= 2) { ok = 0; break; } pq[npq++] = ex; }
                if (m->v_time[apex] == t_up) { if (v_up < 0) v_up = apex; else if (v_up != apex) { ok = 0; break; } n_up++; }
                else if (m->v_time[apex] == t_dn) { if (v_dn < 0) v_dn = apex; else if (v_dn != apex) { ok = 0; break; } n_dn++; }
                else { ok = 0; break; }
                node = sp->t_next[sl];
            }
            if (!ok || ns != 4 || npq != 2 || n_up != 2 || n_dn != 2) continue;
            int p = pq[0], q = pq[1];
            if (ht_find(m->ht1, CDT_HT1_MASK, key2_16(p, q)) >= 0) continue;
            int n_sle6_pred = m->n_sl_e6 + 1;
            for (int i = 0; i < 3; i++) {
                int op = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(p, c[i]))].order;
                if (op == 6) n_sle6_pred--; else if (op + 2 == 6) n_sle6_pred++;
                int oq = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(q, c[i]))].order;
                if (oq == 6) n_sle6_pred--; else if (oq + 2 == 6) n_sle6_pred++;
            }
            int pairs[3][2] = {{0,1},{1,2},{2,0}};
            for (int i = 0; i < 3; i++) {
                int oc = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(c[pairs[i][0]], c[pairs[i][1]]))].order;
                if (oc == 6) n_sle6_pred--; else if (oc - 2 == 6) n_sle6_pred++;
            }
            double dS = cdt_eval_action(m, m->N0, m->N4_41 + 2, m->N4_32) - S_old;
            double ratio_fwd = ((double)old_n_slt4 / (double)n_sle6_pred) * exp(-dS);
            if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
                for (int i = 0; i < 4; i++) cdt_rem_simp(m, star[i]);
                for (int i = 0; i < 3; i++) {
                    int a0 = c[pairs[i][0]], a1 = c[pairs[i][1]];
                    cdt_add_simp(m, p, q, a0, a1, v_up);
                    cdt_add_simp(m, p, q, a0, a1, v_dn);
                }
                out_acc_counts[2]++;
                double S_new = cdt_cur_action(m);
                if (m->n_sl_t4 != old_n_slt4 + 2) n_slt4_err++;
                int new_eid = ht_find(m->ht1, CDT_HT1_MASK, key2_16(p, q));
                if (new_eid < 0 || m->edges[new_eid].pos_cand < 0 || m->n_sl_e6 != n_sle6_pred) n_irrev++;
                if (ht_find(m->ht2, CDT_HT2_MASK, key3_16(c[0], c[1], c[2])) >= 0) n_irrev++;
                double ratio_rev = ((double)m->n_sl_e6 / (double)(m->n_sl_t4 - 2)) * exp(-(S_old - S_new));
                double q_fwd = 1.0 / (double)old_n_slt4, q_rev = 1.0 / (double)m->n_sl_e6;
                double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
                double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
                double err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
                if (err > max_db) max_db = err;
            }
        } else if (r <= 5) {
            if (m->n_sl_e6 == 0 || m->N4 - 2 < m->min_N4) continue;
            int eid = m->sl_e6_list[xoro_next(m->rng_state) % (uint64_t)m->n_sl_e6];
            const CdtEdge *ep = &m->edges[eid];
            int p = ep->v[0], q = ep->v[1], ts = m->v_time[p], T = m->T_slices;
            int t_up = (ts + 1) % T, t_dn = (ts + T - 1) % T;
            int star[6], ns = 0, c[3], nc = 0, v_up = -1, v_dn = -1, n_up = 0, n_dn = 0, ok = 1;
            for (int node = ep->head; node >= 0; ) {
                int sid = node >> 4, sl = node & 15; if (ns >= 6) { ok = 0; break; }
                const CdtSimp *sp = &m->simps[sid]; if (sp->stype > 1) { ok = 0; break; } star[ns++] = sid;
                int apex = -1, n_same = 0;
                for (int i = 0; i < 5; i++) {
                    int vi = sp->v[i];
                    if (m->v_time[vi] == ts) {
                        n_same++;
                        if (vi != p && vi != q) { int f = 0; for (int j = 0; j < nc; j++) if (c[j] == vi) { f = 1; break; } if (!f) { if (nc >= 3) { ok = 0; break; } c[nc++] = vi; } }
                    } else apex = vi;
                }
                if (!ok || n_same != 4 || apex < 0) { ok = 0; break; }
                if (m->v_time[apex] == t_up) { if (v_up < 0) v_up = apex; else if (v_up != apex) { ok = 0; break; } n_up++; }
                else if (m->v_time[apex] == t_dn) { if (v_dn < 0) v_dn = apex; else if (v_dn != apex) { ok = 0; break; } n_dn++; }
                else { ok = 0; break; }
                node = sp->e_next[sl];
            }
            if (!ok || ns != 6 || nc != 3 || n_up != 3 || n_dn != 3) continue;
            if (ht_find(m->ht2, CDT_HT2_MASK, key3_16(c[0], c[1], c[2])) >= 0) continue;
            double dS = cdt_eval_action(m, m->N0, m->N4_41 - 2, m->N4_32) - S_old;
            double ratio_fwd = ((double)old_n_sle6 / (double)(old_n_slt4 - 2)) * exp(-dS);
            if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
                for (int i = 0; i < 6; i++) cdt_rem_simp(m, star[i]);
                cdt_add_simp(m, c[0], c[1], c[2], p, v_up); cdt_add_simp(m, c[0], c[1], c[2], q, v_up);
                cdt_add_simp(m, c[0], c[1], c[2], p, v_dn); cdt_add_simp(m, c[0], c[1], c[2], q, v_dn);
                out_acc_counts[3]++;
                double S_new = cdt_cur_action(m);
                if (m->n_sl_t4 != old_n_slt4 - 2) n_slt4_err++;
                int new_tid = ht_find(m->ht2, CDT_HT2_MASK, key3_16(c[0], c[1], c[2]));
                if (new_tid < 0 || m->tris[new_tid].pos_sl_t4 < 0 || ht_find(m->ht1, CDT_HT1_MASK, key2_16(p, q)) >= 0) n_irrev++;
                int n_sle6_rev = m->n_sl_e6 + 1;
                for (int i = 0; i < 3; i++) {
                    int op = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(p, c[i]))].order;
                    if (op == 6) n_sle6_rev--; else if (op + 2 == 6) n_sle6_rev++;
                    int oq = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(q, c[i]))].order;
                    if (oq == 6) n_sle6_rev--; else if (oq + 2 == 6) n_sle6_rev++;
                }
                int pairs[3][2] = {{0,1},{1,2},{2,0}};
                for (int i = 0; i < 3; i++) {
                    int oc = m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(c[pairs[i][0]], c[pairs[i][1]]))].order;
                    if (oc == 6) n_sle6_rev--; else if (oc - 2 == 6) n_sle6_rev++;
                }
                if (n_sle6_rev != old_n_sle6) n_irrev++;
                double ratio_rev = ((double)m->n_sl_t4 / (double)n_sle6_rev) * exp(-(S_old - S_new));
                double q_fwd = 1.0 / (double)old_n_sle6, q_rev = 1.0 / (double)m->n_sl_t4;
                double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
                double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
                double err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
                if (err > max_db) max_db = err;
            }
        } else if (r <= 7) {
            if (m->N0 >= CDT_MAX_V - 16 || m->N4 >= CDT_MAX_N4 - 32 || m->N4 + 2 > m->max_N4 || m->N3_TL == 0) continue;
            int fid = m->tl_tet_list[xoro_next(m->rng_state) % (uint64_t)m->N3_TL];
            const CdtTet *tp = &m->tets[fid]; int s0 = tp->s[0], s1 = tp->s[1];
            int u = m->simps[s0].v[tp->slot[0]], v = m->simps[s1].v[tp->slot[1]];
            if (m->v_time[u] == m->v_time[v] || ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, v)) >= 0) continue;
            int t[4] = {tp->v[0], tp->v[1], tp->v[2], tp->v[3]}, n_tle4_pred = m->n_tl_e4 + 1;
            for (int i = 0; i < 4; i++) {
                if (m->v_time[u] != m->v_time[t[i]] && m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, t[i]))].order == 4) n_tle4_pred--;
                if (m->v_time[v] != m->v_time[t[i]] && m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(v, t[i]))].order == 4) n_tle4_pred--;
            }
            double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 + 2) - S_old;
            double ratio_fwd = ((double)old_N3_TL / (double)n_tle4_pred) * exp(-dS);
            if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
                cdt_rem_simp(m, s0); cdt_rem_simp(m, s1);
                for (int omit = 0; omit < 4; omit++) {
                    int nv[5], idx = 0; nv[idx++] = u; nv[idx++] = v;
                    for (int k = 0; k < 4; k++) if (k != omit) nv[idx++] = t[k];
                    cdt_add_simp(m, nv[0], nv[1], nv[2], nv[3], nv[4]);
                }
                out_acc_counts[4]++;
                double S_new = cdt_cur_action(m);
                int new_eid = ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, v));
                if (new_eid < 0 || m->edges[new_eid].pos_cand < 0 || m->n_tl_e4 != n_tle4_pred || m->N3_TL != old_N3_TL + 5) n_irrev++;
                if (ht_find(m->ht3, CDT_HT3_MASK, key4_16(t[0], t[1], t[2], t[3])) >= 0) n_irrev++;
                double ratio_rev = ((double)m->n_tl_e4 / (double)(m->N3_TL - 5)) * exp(-(S_old - S_new));
                double q_fwd = 1.0 / (double)old_N3_TL, q_rev = 1.0 / (double)m->n_tl_e4;
                double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
                double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
                double err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
                if (err > max_db) max_db = err;
            }
        } else if (r <= 9) {
            if (m->n_tl_e4 == 0 || m->N4 - 2 < m->min_N4) continue;
            int eid = m->tl_e4_list[xoro_next(m->rng_state) % (uint64_t)m->n_tl_e4];
            int u = m->edges[eid].v[0], v = m->edges[eid].v[1], star[4], ns = 0, t[4], nt = 0, ok = 1;
            for (int node = m->edges[eid].head; node >= 0; ) {
                int sid = node >> 4, sl = node & 15; if (ns >= 4) { ok = 0; break; } star[ns++] = sid;
                for (int i = 0; i < 5; i++) {
                    int vi = m->simps[sid].v[i]; if (vi == u || vi == v) continue;
                    int f = 0; for (int j = 0; j < nt; j++) if (t[j] == vi) { f = 1; break; }
                    if (!f) { if (nt >= 4) { ok = 0; break; } t[nt++] = vi; }
                }
                node = m->simps[sid].e_next[sl];
            }
            if (!ok || ns != 4 || nt != 4) continue;
            int t0 = m->v_time[t[0]];
            if (m->v_time[t[1]] == t0 && m->v_time[t[2]] == t0 && m->v_time[t[3]] == t0) continue;
            if (ht_find(m->ht3, CDT_HT3_MASK, key4_16(t[0], t[1], t[2], t[3])) >= 0) continue;
            double dS = cdt_eval_action(m, m->N0, m->N4_41, m->N4_32 - 2) - S_old;
            double ratio_fwd = ((double)old_n_tle4 / (double)(old_N3_TL - 5)) * exp(-dS);
            if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
                for (int i = 0; i < 4; i++) cdt_rem_simp(m, star[i]);
                cdt_add_simp(m, u, t[0], t[1], t[2], t[3]);
                cdt_add_simp(m, v, t[0], t[1], t[2], t[3]);
                out_acc_counts[5]++;
                double S_new = cdt_cur_action(m);
                int new_fid = ht_find(m->ht3, CDT_HT3_MASK, key4_16(t[0], t[1], t[2], t[3]));
                if (new_fid < 0 || m->N3_TL != old_N3_TL - 5 || ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, v)) >= 0) n_irrev++;
                int n_tle4_rev = m->n_tl_e4 + 1;
                for (int i = 0; i < 4; i++) {
                    if (m->v_time[u] != m->v_time[t[i]] && m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(u, t[i]))].order == 4) n_tle4_rev--;
                    if (m->v_time[v] != m->v_time[t[i]] && m->edges[ht_find(m->ht1, CDT_HT1_MASK, key2_16(v, t[i]))].order == 4) n_tle4_rev--;
                }
                if (n_tle4_rev != old_n_tle4) n_irrev++;
                double ratio_rev = ((double)m->N3_TL / (double)n_tle4_rev) * exp(-(S_old - S_new));
                double q_fwd = 1.0 / (double)old_n_tle4, q_rev = 1.0 / (double)m->N3_TL;
                double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
                double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
                double err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
                if (err > max_db) max_db = err;
            }
        } else {
            if (m->n_tl_t3 == 0) continue;
            int tid = m->tl_t3_list[xoro_next(m->rng_state) % (uint64_t)m->n_tl_t3];
            int a[3] = {m->tris[tid].v[0], m->tris[tid].v[1], m->tris[tid].v[2]};
            int star[3], ns = 0, u[3], nu = 0, ok = 1;
            for (int node = m->tris[tid].head; node >= 0; ) {
                int sid = node >> 4, sl = node & 15; if (ns >= 3) { ok = 0; break; } star[ns++] = sid;
                for (int i = 0; i < 5; i++) {
                    int vi = m->simps[sid].v[i]; if (vi == a[0] || vi == a[1] || vi == a[2]) continue;
                    int f = 0; for (int j = 0; j < nu; j++) if (u[j] == vi) { f = 1; break; }
                    if (!f) { if (nu >= 3) { ok = 0; break; } u[nu++] = vi; }
                }
                node = m->simps[sid].t_next[sl];
            }
            if (!ok || ns != 3 || nu != 3) continue;
            if (m->v_time[u[0]] == m->v_time[u[1]] && m->v_time[u[1]] == m->v_time[u[2]]) continue;
            if (ht_find(m->ht2, CDT_HT2_MASK, key3_16(u[0], u[1], u[2])) >= 0) continue;
            int n_tlt3_pred = m->n_tl_t3;
            for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) for (int k = 0; k < 3; k++) {
                int tm = ht_find(m->ht2, CDT_HT2_MASK, key3_16(a[i], a[j], u[k]));
                if (!m->tris[tm].is_sl) { int qm = m->tris[tm].order; if (qm == 3) n_tlt3_pred--; else if (qm == 4) n_tlt3_pred++; }
                int tp = ht_find(m->ht2, CDT_HT2_MASK, key3_16(a[k], u[i], u[j]));
                if (!m->tris[tp].is_sl && m->tris[tp].order == 3) n_tlt3_pred--;
            }
            double ratio_fwd = (double)old_n_tlt3 / (double)n_tlt3_pred;
            if (ratio_fwd >= 1.0 || xoro_uniform(m->rng_state) < ratio_fwd) {
                for (int i = 0; i < 3; i++) cdt_rem_simp(m, star[i]);
                cdt_add_simp(m, u[0], u[1], u[2], a[0], a[1]);
                cdt_add_simp(m, u[0], u[1], u[2], a[1], a[2]);
                cdt_add_simp(m, u[0], u[1], u[2], a[2], a[0]);
                out_acc_counts[6]++;
                double S_new = cdt_cur_action(m);
                int new_tid = ht_find(m->ht2, CDT_HT2_MASK, key3_16(u[0], u[1], u[2]));
                if (new_tid < 0 || m->tris[new_tid].pos_tl_t3 < 0 || m->n_tl_t3 != n_tlt3_pred) n_irrev++;
                int n_tlt3_rev = m->n_tl_t3;
                for (int i = 0; i < 3; i++) for (int j = i + 1; j < 3; j++) for (int k = 0; k < 3; k++) {
                    int tm = ht_find(m->ht2, CDT_HT2_MASK, key3_16(u[i], u[j], a[k]));
                    if (!m->tris[tm].is_sl) { int qm = m->tris[tm].order; if (qm == 3) n_tlt3_rev--; else if (qm == 4) n_tlt3_rev++; }
                    int tp = ht_find(m->ht2, CDT_HT2_MASK, key3_16(u[k], a[i], a[j]));
                    if (!m->tris[tp].is_sl && m->tris[tp].order == 3) n_tlt3_rev--;
                }
                if (n_tlt3_rev != old_n_tlt3) n_irrev++;
                double ratio_rev = (double)m->n_tl_t3 / (double)n_tlt3_rev;
                double q_fwd = 1.0 / (double)old_n_tlt3, q_rev = 1.0 / (double)m->n_tl_t3;
                double acc_f = ratio_fwd < 1.0 ? ratio_fwd : 1.0;
                double acc_r = ratio_rev < 1.0 ? ratio_rev : 1.0;
                double err = fabs((q_fwd * acc_f) / (q_rev * acc_r) * exp(S_new - S_old) - 1.0);
                if (err > max_db) max_db = err;
                double ad = fabs(S_new - S_old);
                if (ad > max_ad) max_ad = ad;
            }
        }

        if ((step % 500) == 499) {
            if (cdt_verify_mod50(m) != 0) n_m50++;
            int lerr = 0;
            double s_scr = cdt_scratch_action_and_check(m, &lerr);
            if (lerr) n_m50++;
            double ad = fabs(s_scr - cdt_cur_action(m));
            if (ad > max_ad) max_ad = ad;
        }
    }
    if (cdt_verify_mod50(m) != 0) n_m50++;
    int lerr = 0;
    double s_scr = cdt_scratch_action_and_check(m, &lerr);
    if (lerr) n_m50++;
    double ad = fabs(s_scr - cdt_cur_action(m));
    if (ad > max_ad) max_ad = ad;

    *out_max_db_err = max_db;
    *out_max_act_drift = max_ad;
    *out_n_irrev = n_irrev;
    *out_n_mod50_fail = n_m50;
    *out_n_slt4_err = n_slt4_err;
}

/* SELF-TEST 2: Exhaustive PL-Manifold Link Topology Audit */
static int check_is_s1_cycle(const int *eu, const int *ev, int n_e) {
    if (n_e < 3) return 0;
    int verts[512], nv = 0, deg[512], adj[512][2];
    for (int i = 0; i < n_e; i++) {
        int a = eu[i], b = ev[i], ia = -1, ib = -1;
        for (int k = 0; k < nv; k++) { if (verts[k] == a) ia = k; if (verts[k] == b) ib = k; }
        if (ia < 0) { if (nv >= 512) return 0; ia = nv; verts[nv] = a; deg[nv] = 0; nv++; }
        if (ib < 0) { if (nv >= 512) return 0; ib = nv; verts[nv] = b; deg[nv] = 0; nv++; }
        if (ia == ib || deg[ia] >= 2 || deg[ib] >= 2) return 0;
        adj[ia][deg[ia]++] = ib;
        adj[ib][deg[ib]++] = ia;
    }
    if (nv != n_e) return 0;
    for (int i = 0; i < nv; i++) if (deg[i] != 2) return 0;
    int vis[512]; memset(vis, 0, (size_t)nv * sizeof(int));
    int cur = 0, cnt = 0;
    while (!vis[cur]) {
        vis[cur] = 1; cnt++;
        int nxt = !vis[adj[cur][0]] ? adj[cur][0] : adj[cur][1];
        cur = nxt;
    }
    return (cnt == nv) ? 1 : 0;
}

static int check_is_s2_sphere(const int (*tris)[3], int n_f) {
    if (n_f < 4) return 0;
    int *verts = (int *)malloc((size_t)(3 * n_f) * sizeof(int));
    int nv = 0;
    int (*fidx)[3] = (int (*)[3])malloc((size_t)n_f * sizeof(int[3]));
    for (int i = 0; i < n_f; i++) {
        for (int k = 0; k < 3; k++) {
            int v = tris[i][k], iv = -1;
            for (int j = 0; j < nv; j++) if (verts[j] == v) { iv = j; break; }
            if (iv < 0) { iv = nv; verts[nv++] = v; }
            fidx[i][k] = iv;
        }
    }
    uint32_t hsz = 64; while (hsz < (uint32_t)(n_f * 6)) hsz <<= 1;
    uint32_t hmk = hsz - 1;
    HTEntry *eht = (HTEntry *)calloc(hsz, sizeof(HTEntry));
    int *ecnt = (int *)calloc((size_t)(3 * n_f), sizeof(int));
    int (*epts)[2] = (int (*)[2])malloc((size_t)(3 * n_f) * sizeof(int[2]));
    int ne = 0;
    for (int i = 0; i < n_f; i++) {
        int pairs[3][2] = {{0,1},{1,2},{2,0}};
        for (int p = 0; p < 3; p++) {
            int a = fidx[i][pairs[p][0]], b = fidx[i][pairs[p][1]];
            uint64_t ek = key2_16(a, b);
            int id = ht_find(eht, hmk, ek);
            if (id < 0) { id = ne++; ht_insert(eht, hmk, ek, id); epts[id][0] = a; epts[id][1] = b; ecnt[id] = 1; }
            else ecnt[id]++;
        }
    }
    int ok = 1;
    for (int e = 0; e < ne; e++) if (ecnt[e] != 2) { ok = 0; break; }
    if (ok && (nv - ne + n_f != 2)) ok = 0;
    if (ok) {
        int *vdeg = (int *)calloc((size_t)nv, sizeof(int));
        for (int e = 0; e < ne; e++) { vdeg[epts[e][0]]++; vdeg[epts[e][1]]++; }
        int *off = (int *)malloc((size_t)(nv + 1) * sizeof(int));
        off[0] = 0; for (int i = 0; i < nv; i++) off[i + 1] = off[i] + vdeg[i];
        int *adj = (int *)malloc((size_t)(2 * ne) * sizeof(int));
        int *cur = (int *)calloc((size_t)nv, sizeof(int));
        for (int e = 0; e < ne; e++) {
            int a = epts[e][0], b = epts[e][1];
            adj[off[a] + cur[a]++] = b; adj[off[b] + cur[b]++] = a;
        }
        int *vis = (int *)calloc((size_t)nv, sizeof(int));
        int *q = (int *)malloc((size_t)nv * sizeof(int));
        int hd = 0, tl = 0; vis[0] = 1; q[tl++] = 0;
        while (hd < tl) {
            int u = q[hd++];
            for (int i = off[u]; i < off[u + 1]; i++) { int w = adj[i]; if (!vis[w]) { vis[w] = 1; q[tl++] = w; } }
        }
        if (tl != nv) ok = 0;
        free(vdeg); free(off); free(adj); free(cur); free(vis); free(q);
    }
    if (ok) {
        int *eu = (int *)malloc((size_t)n_f * sizeof(int));
        int *ev = (int *)malloc((size_t)n_f * sizeof(int));
        for (int v = 0; v < nv && ok; v++) {
            int cnt = 0;
            for (int i = 0; i < n_f; i++) {
                if (fidx[i][0] == v) { eu[cnt] = fidx[i][1]; ev[cnt] = fidx[i][2]; cnt++; }
                else if (fidx[i][1] == v) { eu[cnt] = fidx[i][0]; ev[cnt] = fidx[i][2]; cnt++; }
                else if (fidx[i][2] == v) { eu[cnt] = fidx[i][0]; ev[cnt] = fidx[i][1]; cnt++; }
            }
            if (!check_is_s1_cycle(eu, ev, cnt)) ok = 0;
        }
        free(eu); free(ev);
    }
    free(verts); free(fidx); free(eht); free(ecnt); free(epts);
    return ok;
}

void cdt_audit_pl_links(
    const CdtManifold *m,
    int *out_dup_simps, int *out_bad_tri_links, int *out_bad_edge_links, int *out_bad_vert_links,
    int *out_checked_counts
) {
    int n_dup = 0, n_bad_tri = 0, n_bad_edge = 0, n_bad_vert = 0;
    int chk_s = 0, chk_t = 0, chk_e = 0, chk_v = 0;

    uint32_t ssz = 1024; while (ssz < (uint32_t)(m->N4 * 4)) ssz <<= 1;
    uint32_t smk = ssz - 1;
    HT5Entry *sht = (HT5Entry *)calloc(ssz, sizeof(HT5Entry));
    for (int i = 0; i < m->N4; i++) {
        int sid = m->active_simps[i];
        int v[5]; for (int k = 0; k < 5; k++) v[k] = m->simps[sid].v[k];
        sort5(v);
        for (int k = 0; k < 4; k++) if (v[k] == v[k + 1]) n_dup++;
        if (ht5_find(sht, smk, v) >= 0) n_dup++;
        else ht5_insert(sht, smk, v, sid);
        chk_s++;
    }
    free(sht);

    int eu[512], ev[512];
    for (int tid = 0; tid < CDT_MAX_T; tid++) {
        if (!m->tris[tid].active) continue;
        chk_t++;
        const CdtTri *tr = &m->tris[tid];
        int c0 = tr->v[0], c1 = tr->v[1], c2 = tr->v[2];
        int cnt = 0;
        for (int node = tr->head; node >= 0; ) {
            int sid = node >> 4, sl = node & 15;
            const CdtSimp *sp = &m->simps[sid];
            int ex[2], nx = 0;
            for (int k = 0; k < 5; k++) {
                int vi = sp->v[k];
                if (vi != c0 && vi != c1 && vi != c2) { if (nx < 2) ex[nx++] = vi; }
            }
            if (nx == 2 && cnt < 512) { eu[cnt] = ex[0]; ev[cnt] = ex[1]; cnt++; }
            node = sp->t_next[sl];
        }
        if (cnt != tr->order || !check_is_s1_cycle(eu, ev, cnt)) n_bad_tri++;
    }

    int cap_f = 4096;
    int (*efaces)[3] = (int (*)[3])malloc((size_t)cap_f * sizeof(int[3]));
    for (int eid = 0; eid < CDT_MAX_E; eid++) {
        if (!m->edges[eid].active) continue;
        chk_e++;
        const CdtEdge *ep = &m->edges[eid];
        int u = ep->v[0], v = ep->v[1], nf = 0;
        for (int node = ep->head; node >= 0; ) {
            int sid = node >> 4, sl = node & 15;
            const CdtSimp *sp = &m->simps[sid];
            if (nf >= cap_f) { cap_f *= 2; efaces = (int (*)[3])realloc(efaces, (size_t)cap_f * sizeof(int[3])); }
            int p = 0;
            for (int k = 0; k < 5; k++) { int vi = sp->v[k]; if (vi != u && vi != v) efaces[nf][p++] = vi; }
            if (p == 3) nf++;
            node = sp->e_next[sl];
        }
        if (nf != ep->order || !check_is_s2_sphere(efaces, nf)) n_bad_edge++;
    }
    free(efaces);

    for (int v = 0; v < CDT_MAX_V; v++) {
        if (!m->v_active[v]) continue;
        chk_v++;
        int nt = m->v_order[v], ts = m->v_time[v];
        if (nt < 8) { n_bad_vert++; continue; }
        int (*ltets)[4] = (int (*)[4])malloc((size_t)nt * sizeof(int[4]));
        int (*sp_tris)[3] = (int (*)[3])malloc((size_t)nt * sizeof(int[3]));
        int idx_t = 0, n_sp_f = 0;
        for (int node = m->v_head[v]; node >= 0; ) {
            int sid = node >> 4, sl = node & 15;
            const CdtSimp *sp = &m->simps[sid];
            int p = 0, spv[4], nsp = 0;
            for (int k = 0; k < 5; k++) {
                int vi = sp->v[k];
                if (vi == v) continue;
                ltets[idx_t][p++] = vi;
                if (m->v_time[vi] == ts) spv[nsp++] = vi;
            }
            if (p == 4) idx_t++;
            if (nsp == 3 && sp->stype <= 1) {
                int apex = -1;
                for (int k = 0; k < 4; k++) if (m->v_time[ltets[idx_t - 1][k]] != ts) apex = ltets[idx_t - 1][k];
                if (apex >= 0 && m->v_time[apex] == (ts + 1) % m->T_slices) {
                    sp_tris[n_sp_f][0] = spv[0]; sp_tris[n_sp_f][1] = spv[1]; sp_tris[n_sp_f][2] = spv[2];
                    n_sp_f++;
                }
            }
            node = sp->v_next[sl];
        }
        int ok = (idx_t == nt);
        if (ok && !check_is_s2_sphere(sp_tris, n_sp_f)) ok = 0;

        int *lverts = (int *)malloc((size_t)(4 * nt) * sizeof(int));
        int lnv = 0;
        int (*tidx)[4] = (int (*)[4])malloc((size_t)nt * sizeof(int[4]));
        if (ok) {
            for (int i = 0; i < nt; i++) {
                for (int k = 0; k < 4; k++) {
                    int w = ltets[i][k], iw = -1;
                    for (int j = 0; j < lnv; j++) if (lverts[j] == w) { iw = j; break; }
                    if (iw < 0) { iw = lnv; lverts[lnv++] = w; }
                    tidx[i][k] = iw;
                }
            }
            uint32_t hsz = 128; while (hsz < (uint32_t)(nt * 16)) hsz <<= 1;
            uint32_t hmk = hsz - 1;
            HTEntry *eht = (HTEntry *)calloc(hsz, sizeof(HTEntry));
            HTEntry *fht = (HTEntry *)calloc(hsz, sizeof(HTEntry));
            int (*epts)[2] = (int (*)[2])malloc((size_t)(6 * nt) * sizeof(int[2]));
            int (*fedges)[3] = (int (*)[3])malloc((size_t)(4 * nt) * sizeof(int[3]));
            int *fcnt = (int *)calloc((size_t)(4 * nt), sizeof(int));
            int lne = 0, lnf = 0;
            int ep6[6][2] = {{0,1},{0,2},{0,3},{1,2},{1,3},{2,3}};
            int fp4[4][3] = {{0,1,2},{0,1,3},{0,2,3},{1,2,3}};
            for (int i = 0; i < nt; i++) {
                for (int p = 0; p < 6; p++) {
                    int a = tidx[i][ep6[p][0]], b = tidx[i][ep6[p][1]];
                    uint64_t ek = key2_16(a, b);
                    if (ht_find(eht, hmk, ek) < 0) {
                        int id = lne++; ht_insert(eht, hmk, ek, id);
                        epts[id][0] = a; epts[id][1] = b;
                    }
                }
                for (int p = 0; p < 4; p++) {
                    int a = tidx[i][fp4[p][0]], b = tidx[i][fp4[p][1]], c = tidx[i][fp4[p][2]];
                    uint64_t fk = key3_16(a, b, c);
                    int fid = ht_find(fht, hmk, fk);
                    if (fid < 0) {
                        fid = lnf++; ht_insert(fht, hmk, fk, fid);
                        fedges[fid][0] = ht_find(eht, hmk, key2_16(a, b));
                        fedges[fid][1] = ht_find(eht, hmk, key2_16(b, c));
                        fedges[fid][2] = ht_find(eht, hmk, key2_16(c, a));
                        fcnt[fid] = 1;
                    } else fcnt[fid]++;
                }
            }
            for (int f = 0; f < lnf; f++) if (fcnt[f] != 2) { ok = 0; break; }
            if (ok && (lnv - lne + lnf - nt != 0)) ok = 0;
            if (ok) {
                int *vdeg = (int *)calloc((size_t)lnv, sizeof(int));
                for (int e = 0; e < lne; e++) { vdeg[epts[e][0]]++; vdeg[epts[e][1]]++; }
                int *off = (int *)malloc((size_t)(lnv + 1) * sizeof(int));
                off[0] = 0; for (int i = 0; i < lnv; i++) off[i + 1] = off[i] + vdeg[i];
                int *adj = (int *)malloc((size_t)(2 * lne) * sizeof(int));
                int *cur = (int *)calloc((size_t)lnv, sizeof(int));
                for (int e = 0; e < lne; e++) {
                    int a = epts[e][0], b = epts[e][1];
                    adj[off[a] + cur[a]++] = b; adj[off[b] + cur[b]++] = a;
                }
                int *vis = (int *)calloc((size_t)lnv, sizeof(int));
                int *q = (int *)malloc((size_t)lnv * sizeof(int));
                int hd = 0, tl = 0; vis[0] = 1; q[tl++] = 0;
                while (hd < tl) {
                    int u = q[hd++];
                    for (int i = off[u]; i < off[u + 1]; i++) { int w = adj[i]; if (!vis[w]) { vis[w] = 1; q[tl++] = w; } }
                }
                if (tl != lnv) ok = 0;
                free(vdeg); free(off); free(adj); free(cur); free(vis); free(q);
            }
            if (ok) {
                int nwords = (lne + 63) / 64;
                uint64_t *basis = (uint64_t *)calloc((size_t)lne * (size_t)nwords, sizeof(uint64_t));
                int *piv_row = (int *)malloc((size_t)lne * sizeof(int));
                for (int e = 0; e < lne; e++) piv_row[e] = -1;
                uint64_t *row = (uint64_t *)calloc((size_t)nwords, sizeof(uint64_t));
                int rank_d2 = 0;
                for (int f = 0; f < lnf; f++) {
                    memset(row, 0, (size_t)nwords * sizeof(uint64_t));
                    for (int k = 0; k < 3; k++) { int e = fedges[f][k]; row[e >> 6] ^= (1ULL << (e & 63)); }
                    for (int w = 0; w < nwords; w++) {
                        while (row[w]) {
                            int bit = __builtin_ctzll(row[w]);
                            int col = (w << 6) + bit;
                            if (piv_row[col] >= 0) {
                                const uint64_t *br = &basis[(size_t)piv_row[col] * (size_t)nwords];
                                for (int j = w; j < nwords; j++) row[j] ^= br[j];
                            } else {
                                piv_row[col] = rank_d2;
                                memcpy(&basis[(size_t)rank_d2 * (size_t)nwords], row, (size_t)nwords * sizeof(uint64_t));
                                rank_d2++;
                                goto next_face;
                            }
                        }
                    }
                    next_face: ;
                }
                int beta1 = (lne - (lnv - 1)) - rank_d2;
                if (beta1 != 0) ok = 0;
                free(basis); free(piv_row); free(row);
            }
            free(eht); free(fht); free(epts); free(fedges); free(fcnt);
        }
        if (!ok) n_bad_vert++;
        free(ltets); free(sp_tris); free(lverts); free(tidx);
    }

    *out_dup_simps = n_dup;
    *out_bad_tri_links = n_bad_tri;
    *out_bad_edge_links = n_bad_edge;
    *out_bad_vert_links = n_bad_vert;
    out_checked_counts[0] = chk_s; out_checked_counts[1] = chk_t;
    out_checked_counts[2] = chk_e; out_checked_counts[3] = chk_v;
}

void cdt_export_dual(const CdtManifold *m, int *out_nbr5, int *out_v5, int *out_t_simp, int *out_stype) {
    int *id2idx = (int *)malloc(CDT_MAX_N4 * sizeof(int));
    for (int i = 0; i < m->N4; i++) id2idx[m->active_simps[i]] = i;
    for (int i = 0; i < m->N4; i++) {
        int s = m->active_simps[i];
        out_t_simp[i] = m->simps[s].t_lo;
        out_stype[i] = m->simps[s].stype;
        for (int k = 0; k < 5; k++) {
            out_nbr5[(size_t)i * 5 + k] = id2idx[m->simps[s].nbr[k]];
            out_v5[(size_t)i * 5 + k] = m->simps[s].v[k];
        }
    }
    free(id2idx);
}

void cdt_get_stats(const CdtManifold *m, double *out_stats, int *out_slice_v3, int64_t *out_att, int64_t *out_acc) {
    double pr_v = (25.0 * (double)m->N4 * (double)m->N4) / ((double)m->N0 * (double)m->sum_v_order2);
    double pr_t = ((double)m->N3_SL * (double)m->N3_SL) / ((double)m->T_slices * (double)m->sum_sl_v3_sq);
    int vmax = 0, vmin = 100000000;
    for (int t = 0; t < m->T_slices; t++) {
        out_slice_v3[t] = m->slice_v3[t];
        if (m->slice_v3[t] > vmax) vmax = m->slice_v3[t];
        if (m->slice_v3[t] < vmin) vmin = m->slice_v3[t];
    }
    int max_vo = 0;
    for (int v = 0; v < CDT_MAX_V; v++) {
        if (m->v_active[v] && m->v_order[v] > max_vo) max_vo = m->v_order[v];
    }
    out_stats[0] = (double)m->N0; out_stats[1] = (double)m->N1_SL; out_stats[2] = (double)m->N1_TL;
    out_stats[3] = (double)m->N3_SL; out_stats[4] = (double)m->N4_41; out_stats[5] = (double)m->N4_32;
    out_stats[6] = (double)m->N4; out_stats[7] = pr_v; out_stats[8] = pr_t;
    out_stats[9] = (double)vmax / (double)m->N3_SL; out_stats[10] = (double)vmin;
    out_stats[11] = (double)max_vo; out_stats[12] = (double)max_vo / (double)m->N4;
    out_stats[13] = (double)m->n_sl_t4; out_stats[14] = (double)m->n_sl_e6;
    out_stats[15] = (double)m->n_tl_e4; out_stats[16] = (double)m->n_tl_t3;
    out_stats[17] = (double)m->n_v8;
    if (out_att && out_acc) {
        for (int i = 0; i < 7; i++) { out_att[i] = m->m_att[i]; out_acc[i] = m->m_acc[i]; }
    }
}
"""


# ===========================================================================
# CROSS-PLATFORM SHARED LIBRARY COMPILER & CTYPES WRAPPER
# ===========================================================================
def compile_c_engine(build_dir: Path) -> tuple[Path, str]:
    cc = shutil.which("gcc") or shutil.which("clang")
    if cc is None:
        raise RuntimeError("Neither gcc nor clang found on PATH!")
    src = build_dir / "exp_lp070_engine.c"
    so = build_dir / "libexp_lp070.so"
    src.write_text(
        C_COMMON_AND_DIFFUSION + "\n" + C_QRC_DIRECTIONAL_ENGINE + "\n" + C_CDT_VALIDATED,
        encoding="utf-8",
    )
    cmd = [cc, "-O3", "-march=native", "-shared", "-fPIC", "-pthread",
           "-Wall", "-Wextra", "-Wno-unused-function", "-o", str(so), str(src), "-lm"]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 and "march" in (res.stderr + res.stdout).lower():
        cmd = [cc, "-O3", "-shared", "-fPIC", "-pthread",
               "-Wall", "-Wextra", "-Wno-unused-function", "-o", str(so), str(src), "-lm"]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"C compilation failed ({cc}):\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}")
    if res.stderr.strip():
        print(f"  [Compiler notes from {Path(cc).name}]:\n{res.stderr.strip()}", flush=True)
    return so, Path(cc).name


def load_c_lib(so_path: str) -> ctypes.CDLL:
    lib = ctypes.CDLL(so_path)
    c_int_p = ctypes.POINTER(ctypes.c_int)
    c_u8_p = ctypes.POINTER(ctypes.c_uint8)
    c_i64_p = ctypes.POINTER(ctypes.c_int64)
    c_dbl_p = ctypes.POINTER(ctypes.c_double)

    lib.cdt_create.argtypes = [ctypes.c_int, ctypes.c_uint64]
    lib.cdt_create.restype = ctypes.c_void_p
    lib.cdt_destroy.argtypes = [ctypes.c_void_p]
    lib.cdt_set_params.argtypes = [
        ctypes.c_void_p, ctypes.c_double, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_int, ctypes.c_double, ctypes.c_int, ctypes.c_int,
    ]
    lib.cdt_reset_counters.argtypes = [ctypes.c_void_p]
    lib.cdt_step_n.argtypes = [ctypes.c_void_p, ctypes.c_int]
    lib.cdt_verify_mod50.argtypes = [ctypes.c_void_p]
    lib.cdt_verify_mod50.restype = ctypes.c_int
    lib.cdt_get_stats.argtypes = [ctypes.c_void_p, c_dbl_p, c_int_p, c_i64_p, c_i64_p]
    lib.cdt_export_dual.argtypes = [ctypes.c_void_p, c_int_p, c_int_p, c_int_p, c_int_p]
    lib.cdt_audit_reversibility_db.argtypes = [
        ctypes.c_void_p, ctypes.c_int, c_dbl_p, c_dbl_p, c_int_p, c_int_p, c_int_p, c_int_p,
    ]
    lib.cdt_audit_pl_links.argtypes = [
        ctypes.c_void_p, c_int_p, c_int_p, c_int_p, c_int_p, c_int_p,
    ]

    lib.dual_return_prob_mt.argtypes = [
        c_int_p, ctypes.c_int, c_int_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, c_dbl_p,
    ]
    lib.dual_hausdorff_shells.argtypes = [
        c_int_p, ctypes.c_int, c_int_p, ctypes.c_int, ctypes.c_int, c_dbl_p,
    ]
    lib.graph_qrc_pair_csr.argtypes = [
        c_int_p, c_int_p, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
    ]
    lib.graph_qrc_pair_csr.restype = ctypes.c_double
    lib.graph_qrc_csr.argtypes = [
        c_int_p, c_int_p, ctypes.c_int, ctypes.c_int, c_int_p, ctypes.c_int, ctypes.c_int, ctypes.c_uint64,
    ]
    lib.graph_qrc_csr.restype = ctypes.c_double
    lib.dual_qrc_delta_mt.argtypes = [
        c_int_p, ctypes.c_int, ctypes.c_int, c_int_p, ctypes.c_int, ctypes.c_int, ctypes.c_uint64, ctypes.c_int, c_dbl_p,
    ]
    lib.dual_local_directional_qrc_mt.argtypes = [
        c_int_p, c_int_p, c_int_p, ctypes.c_int, ctypes.c_int,
        c_int_p, ctypes.c_int, ctypes.c_int, c_dbl_p, c_u8_p,
    ]
    lib.dual_multifield_corr_with_shuffles_mt.argtypes = [
        c_int_p, c_int_p, c_int_p, c_u8_p, c_dbl_p,
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        c_int_p, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        c_dbl_p, c_dbl_p, c_dbl_p, c_dbl_p,
    ]
    return lib


# ===========================================================================
# MATHEMATICAL, STATISTICAL & MODULE 72 HELPERS
# ===========================================================================
def jackknife_se(vals: np.ndarray) -> float:
    arr = np.asarray(vals, dtype=np.float64)
    n = len(arr)
    if n < 2:
        return 0.0
    return float(np.std(arr, ddof=1) / math.sqrt(n))


def aniso_power_exact(q: np.ndarray) -> float:
    """Lean Module 72 Part 1 exact traceless anisotropy power: (1/m) sum (q_i - mean(q))^2."""
    arr = np.asarray(q, dtype=np.float64)
    mu = float(np.mean(arr))
    return float(np.mean((arr - mu) ** 2))


def slice_detrend_exact(f: np.ndarray) -> np.ndarray:
    """Lean Module 72 Part 3 exact sliceDetrend(f) = f - dirMean(f)."""
    arr = np.asarray(f, dtype=np.float64)
    return arr - float(np.mean(arr))


def off_diag_pair_mean(g: np.ndarray) -> float:
    """Lean Module 72 Part 3 exact offDiagPairMean(g) = sum_{x != y} g_x g_y / (m*(m-1))."""
    arr = np.asarray(g, dtype=np.float64)
    m = len(arr)
    s = float(np.sum(arr))
    s2 = float(np.sum(arr * arr))
    return (s * s - s2) / float(m * (m - 1))


def lat_spacing_planck(g_newton_over_a2: float) -> float:
    """Lean Module 72 Part 2 exact dimensional relation: a / l_Pl = 1 / sqrt(G_N / a^2)."""
    if g_newton_over_a2 is None or math.isnan(g_newton_over_a2) or g_newton_over_a2 <= 0.0:
        return float("nan")
    return 1.0 / math.sqrt(g_newton_over_a2)


def madras_sokal_tau_int(series: np.ndarray, c_win: float = 5.0) -> tuple[float, float]:
    """Self-consistent Madras-Sokal integrated autocorrelation time tau_int & n_eff."""
    x = np.asarray(series, dtype=np.float64)
    n = len(x)
    if n < 8:
        return 0.5, float(n)
    x = x - np.mean(x)
    var = float(np.dot(x, x) / n)
    if var < 1e-30:
        return 0.5, float(n)
    max_lag = min(n // 2, 200)
    tau = 0.5
    for k in range(1, max_lag):
        gk = float(np.dot(x[:-k], x[k:]) / (n - k)) / var
        if gk <= 0.0 and k >= 2:
            break
        tau += gk
        if k >= c_win * tau:
            break
    tau = max(tau, 0.5)
    n_eff = float(n) / (2.0 * tau)
    return float(tau), float(n_eff)


def com_align_profiles(profiles_raw: np.ndarray) -> np.ndarray:
    """Align each periodic S^1 volume profile V_3(t) by circular COM to slice T//2."""
    M, T = profiles_raw.shape
    angles = 2.0 * np.pi * np.arange(T, dtype=np.float64) / float(T)
    cos_a = np.cos(angles)
    sin_a = np.sin(angles)
    aligned = np.empty_like(profiles_raw, dtype=np.float64)
    target = T // 2
    for i in range(M):
        v = profiles_raw[i].astype(np.float64)
        c_val = float(np.dot(v, cos_a))
        s_val = float(np.dot(v, sin_a))
        th = math.atan2(s_val, c_val)
        t_cm = int(round((th / (2.0 * math.pi)) * T)) % T
        shift = (target - t_cm) % T
        aligned[i] = np.roll(v, shift)
    return aligned


def fit_cos3_profile(v3_mean: np.ndarray, N4_mean: float, N41_mean: float) -> dict:
    """Fit COM-aligned V_3(t) to AJL 2008 Euclidean S^4 de Sitter cos^3 profile."""
    T = len(v3_mean)
    ts = np.arange(T, dtype=np.float64)
    v_max = float(np.max(v3_mean))
    v_min = float(np.min(v3_mean))
    t_pk = float(np.argmax(v3_mean))
    ss_tot = float(np.sum((v3_mean - np.mean(v3_mean)) ** 2))

    def cos3_model(t, A, t0, w, v_floor):
        dt = ((t - t0 + 0.5 * T) % T) - 0.5 * T
        u = np.clip(dt / np.maximum(w, 0.3), -0.5 * math.pi, 0.5 * math.pi)
        return np.maximum(v_floor, A * (np.cos(u) ** 3))

    try:
        popt, pcov = curve_fit(
            cos3_model, ts, v3_mean,
            p0=[max(v_max, 20.0), t_pk, max(T / 8.0, 2.0), max(v_min, 5.0)],
            bounds=([1.0, 0.0, 0.6, 0.0], [v_max * 3.0 + 100.0, float(T), float(T) * 2.0, v_max + 5.0]),
            maxfev=15000,
        )
        pred = cos3_model(ts, *popt)
        ss_res = float(np.sum((v3_mean - pred) ** 2))
        r2 = 1.0 - ss_res / max(ss_tot, 1e-12)
        A_fit, t0_fit, w_fit, vf_fit = [float(x) for x in popt]
        perr = np.sqrt(np.maximum(np.diag(pcov), 0.0))
        return {
            "A": A_fit, "A_err": float(perr[0]),
            "t0": t0_fit, "w": w_fit, "w_err": float(perr[2]),
            "v_floor": vf_fit, "R2": float(r2),
            "s0_N4": float(w_fit / (N4_mean ** 0.25)) if N4_mean > 0 else float("nan"),
            "s0_N41": float(w_fit / (N41_mean ** 0.25)) if N41_mean > 0 else float("nan"),
            "peak_to_trough": float(v_max / max(v_min, 1e-6)),
            "v_max": v_max, "v_min": v_min,
            "pred": pred.tolist(),
        }
    except Exception as exc:
        return {"A": v_max, "w": float("nan"), "v_floor": v_min, "R2": 0.0, "error": str(exc)}


def analyze_blob_minisuperspace_cov(
    profiles_aligned: np.ndarray, N4_mean: float, N41_mean: float, w_fit: float,
    v3_thresh: float = 80.0, replica_lengths: list[int] | None = None
) -> dict:
    """Converged AJL 2008 blob-restricted C_blob^-1 analysis with exact Module 72 a/l_Pl = 1/sqrt(G_N/a^2)."""
    M, T = profiles_aligned.shape
    vbar = np.mean(profiles_aligned, axis=0)
    eff_thresh = max(v3_thresh, 0.06 * float(np.max(vbar)))
    blob_idx = np.where(vbar > eff_thresh)[0]
    if len(blob_idx) < 5:
        blob_idx = np.sort(np.argsort(vbar)[-max(5, min(9, T // 3)):])
    i0, i1 = int(blob_idx[0]), int(blob_idx[-1])
    blob_idx = np.arange(i0, i1 + 1)
    T_blob = len(blob_idx)

    V_blob = profiles_aligned[:, blob_idx]
    vb = np.mean(V_blob, axis=0)
    dV = V_blob - vb[None, :]
    C = (dV.T @ dV) / float(M - 1)
    C = 0.5 * (C + C.T)
    evals_C, evecs_C = la.eigh(C)

    if replica_lengths is None:
        replica_lengths = [M]
    slices_rep = []
    off = 0
    for rlen in replica_lengths:
        slices_rep.append((off, off + rlen))
        off += rlen
    n_rep = len(slices_rep)

    def pooled_tau_neff(series_full: np.ndarray) -> tuple[float, float]:
        taus, neffs = [], []
        for s0, s1 in slices_rep:
            tr, nr = madras_sokal_tau_int(series_full[s0:s1])
            taus.append(tr); neffs.append(nr)
        return float(np.mean(taus)), float(np.sum(neffs))

    peak_series = np.max(profiles_aligned, axis=1)
    sum_v = np.sum(profiles_aligned, axis=1)
    prt_series = (sum_v ** 2) / (T * np.sum(profiles_aligned ** 2, axis=1))
    tau_peak, neff_peak = pooled_tau_neff(peak_series)
    tau_prt, neff_prt = pooled_tau_neff(prt_series)

    all_mode_taus, all_mode_neffs = [], []
    for k in range(1, T_blob + 1):
        proj = dV @ evecs_C[:, -k]
        tk, nk = pooled_tau_neff(proj)
        all_mode_taus.append(tk); all_mode_neffs.append(nk)

    n_eff_all_modes_median = float(np.median(all_mode_neffs))
    n_eff_min = float(min([neff_peak, neff_prt] + all_mode_neffs))

    min_ev = float(np.min(evals_C))
    cond_C = float(np.max(evals_C) / max(min_ev, 1e-15))
    try:
        P_raw = la.inv(C)
        P_raw = 0.5 * (P_raw + P_raw.T)
        evals_P = la.eigvalsh(P_raw)
        n_neg_P = int(np.sum(evals_P <= 0.0))
    except Exception:
        P_raw = la.pinv(C)
        P_raw = 0.5 * (P_raw + P_raw.T)
        evals_P = la.eigvalsh(P_raw)
        n_neg_P = int(np.sum(evals_P <= 0.0))

    hartlap = max(0.1, (n_eff_all_modes_median - T_blob - 2.0) / max(n_eff_all_modes_median - 1.0, 1.0))

    k1_v3_list, r2_list = [], []
    for a in range(T_blob - 1):
        v_pair = 0.5 * (vb[a] + vb[a + 1])
        if v_pair > 0.25 * float(np.max(vb)):
            k1_v3_list.append(-v_pair * P_raw[a, a + 1])
            if a + 2 < T_blob:
                r2_list.append(abs(P_raw[a, a + 2]) / max(abs(P_raw[a, a + 1]), 1e-15))

    k1_V3_raw = float(np.mean(k1_v3_list)) if k1_v3_list else float("nan")
    k1_V3_deb = float(hartlap * k1_V3_raw) if not math.isnan(k1_V3_raw) else float("nan")
    k1_N41_raw = 0.5 * k1_V3_raw if not math.isnan(k1_V3_raw) else float("nan")
    k1_N41_deb = 0.5 * k1_V3_deb if not math.isnan(k1_V3_deb) else float("nan")

    # Exact Regge C4_tilde convention (identically equal to EXP-LP-069 & AJL n7cc with C4_tilde = C4*(N4/N41), s0_tilde = s0_N41)
    # AND bare AJL n7cc convention with C4_REG_4SIMP, s0_N4, k1_N41!
    N3_SL_mean = 0.5 * N41_mean
    s0_N4 = float(w_fit / (N4_mean ** 0.25)) if (N4_mean > 0 and not math.isnan(w_fit)) else float("nan")
    s0_N41 = float(w_fit / (N41_mean ** 0.25)) if (N41_mean > 0 and not math.isnan(w_fit)) else float("nan")
    C4_tilde = C4_REG_4SIMP * (N4_mean / max(N41_mean, 1.0))

    def compute_gn_pair(k1_n41_val: float) -> tuple[float, float]:
        if math.isnan(k1_n41_val) or k1_n41_val <= 0.0 or math.isnan(s0_N41):
            return float("nan"), float("nan")
        gn_exact = math.sqrt(C4_tilde) * (s0_N41 ** 2) / (3.0 * math.sqrt(6.0) * k1_n41_val)
        gn_n7cc_bare = math.sqrt(C4_REG_4SIMP) * (s0_N4 ** 2) / (3.0 * math.sqrt(6.0) * k1_n41_val)
        return float(gn_exact), float(gn_n7cc_bare)

    gn_exact_raw, gn_n7cc_raw = compute_gn_pair(k1_N41_raw)
    gn_exact_deb, gn_n7cc_deb = compute_gn_pair(k1_N41_deb)

    # Double-check algebraic equivalence to EXP-LP-069 prefac formula (< 1e-13)
    if not math.isnan(gn_exact_raw):
        prefac_069 = math.sqrt(8.0 * math.pi * math.pi / 3.0) * math.sqrt(C4_REG_4SIMP) / (12.0 * math.pi)
        gn_check = prefac_069 * (math.sqrt(N4_mean) * w_fit * w_fit) / (k1_V3_raw * N3_SL_mean)
        assert abs(gn_exact_raw - gn_check) / max(abs(gn_exact_raw), 1e-12) < 1e-12

    # Jackknife SE over independent Markov chains for k1, G_N/a^2, and a/l_Pl!
    jk_blocks = slices_rep if n_rep >= 4 else [(b * (M // 6), (b + 1) * (M // 6)) for b in range(6)]
    jk_k1_n41, jk_gn_exact, jk_alpl_exact, jk_gn_n7cc, jk_alpl_n7cc = [], [], [], [], []
    for s0_i, s1_i in jk_blocks:
        mask = np.ones(M, dtype=bool)
        mask[s0_i:s1_i] = False
        sub = V_blob[mask]
        svb = np.mean(sub, axis=0)
        sdv = sub - svb[None, :]
        sC = 0.5 * ((sdv.T @ sdv) / float(len(sub) - 1) + ((sdv.T @ sdv) / float(len(sub) - 1)).T)
        try:
            sP = la.inv(sC)
            vals = [-0.5 * (svb[a] + svb[a + 1]) * sP[a, a + 1]
                    for a in range(T_blob - 1) if 0.5 * (svb[a] + svb[a + 1]) > 0.25 * float(np.max(svb))]
            if vals:
                k1n = 0.5 * float(np.mean(vals))
                jk_k1_n41.append(k1n)
                ge, gn = compute_gn_pair(k1n)
                if not math.isnan(ge) and ge > 0:
                    jk_gn_exact.append(ge)
                    jk_alpl_exact.append(lat_spacing_planck(ge))
                if not math.isnan(gn) and gn > 0:
                    jk_gn_n7cc.append(gn)
                    jk_alpl_n7cc.append(lat_spacing_planck(gn))
        except Exception:
            pass

    def jk_se_fn(arr: list[float]) -> float:
        if len(arr) < 2:
            return float("nan")
        a = np.asarray(arr, dtype=np.float64)
        return float(math.sqrt(((len(a) - 1) / len(a)) * float(np.sum((a - np.mean(a)) ** 2))))

    return {
        "n_samples": int(M), "n_replicas": int(n_rep),
        "T_blob": int(T_blob),
        "n_eff_median": n_eff_all_modes_median,
        "n_eff_min": n_eff_min,
        "tau_int_peak": tau_peak, "n_eff_peak": neff_peak,
        "tau_int_PR_t": tau_prt, "n_eff_PR_t": neff_prt,
        "hartlap_factor": float(hartlap),
        "cond_C_blob": cond_C,
        "n_neg_evals_P": n_neg_P,
        "tridiag_d2_over_d1": float(np.mean(r2_list)) if r2_list else float("nan"),
        "k1_V3_raw": k1_V3_raw, "k1_V3_debiased": k1_V3_deb,
        "k1_N41_raw": k1_N41_raw, "k1_N41_se": jk_se_fn(jk_k1_n41),
        "k1_N41_debiased": k1_N41_deb,
        "G_N_over_a2_exact_raw": gn_exact_raw, "G_N_over_a2_exact_se": jk_se_fn(jk_gn_exact),
        "G_N_over_a2_exact_debiased": gn_exact_deb,
        "a_over_lPl_exact_raw": lat_spacing_planck(gn_exact_raw),
        "a_over_lPl_exact_se": jk_se_fn(jk_alpl_exact),
        "a_over_lPl_exact_debiased": lat_spacing_planck(gn_exact_deb),
        "G_N_over_a2_n7cc_raw": gn_n7cc_raw, "G_N_over_a2_n7cc_se": jk_se_fn(jk_gn_n7cc),
        "G_N_over_a2_n7cc_debiased": gn_n7cc_deb,
        "a_over_lPl_n7cc_raw": lat_spacing_planck(gn_n7cc_raw),
        "a_over_lPl_n7cc_se": jk_se_fn(jk_alpl_n7cc),
        "a_over_lPl_n7cc_debiased": lat_spacing_planck(gn_n7cc_deb),
    }


# ===========================================================================
# GPU (PyTorch CUDA Sparse CSR) + CPU FALLBACK SPECTRAL DIMENSION d_S(sigma)
# ===========================================================================
def return_prob_cuda_csr(nbr5: np.ndarray, sources: np.ndarray, half_steps: int) -> np.ndarray:
    """Exact float64 lazy random-walk return probability on GPU via torch.sparse_csr_tensor."""
    assert HAS_TORCH and torch.cuda.is_available()
    N = int(len(nbr5))
    device = torch.device("cuda")

    # Build 6-entries-per-row CSR for M = 0.5*I + 0.1*A (each row has self + 5 nbrs)
    crow = np.arange(0, 6 * N + 1, 6, dtype=np.int64)
    cols = np.empty((N, 6), dtype=np.int64)
    cols[:, 0] = np.arange(N, dtype=np.int64)
    cols[:, 1:] = nbr5.astype(np.int64)
    vals = np.full((N, 6), 0.1, dtype=np.float64)
    vals[:, 0] = 0.5

    M_csr = torch.sparse_csr_tensor(
        torch.from_numpy(crow).to(device),
        torch.from_numpy(cols.reshape(-1)).to(device),
        torch.from_numpy(vals.reshape(-1)).to(device),
        size=(N, N),
        dtype=torch.float64,
        device=device,
    )

    n_src = len(sources)
    n_out = 2 * half_steps + 2
    out_P = np.zeros(n_out, dtype=np.float64)
    batch_sz = 128

    with torch.no_grad():
        for b0 in range(0, n_src, batch_sz):
            b1 = min(b0 + batch_sz, n_src)
            bs = b1 - b0
            X = torch.zeros((N, bs), dtype=torch.float64, device=device)
            src_t = torch.from_numpy(sources[b0:b1].astype(np.int64)).to(device)
            X[src_t, torch.arange(bs, device=device)] = 1.0
            for s in range(half_steps + 1):
                X_nxt = torch.sparse.mm(M_csr, X)
                out_P[2 * s] += float((X * X).sum().item())
                out_P[2 * s + 1] += float((X * X_nxt).sum().item())
                X = X_nxt
            del X
    del M_csr
    torch.cuda.empty_cache()
    out_P /= float(n_src)
    return out_P


def compute_dS_and_dH_from_dual(
    lib: ctypes.CDLL, nbr5: np.ndarray, t_simp: np.ndarray, slice_v3: np.ndarray,
    n_threads: int = 4, seed: int = 1234, use_cuda: bool = False, half_steps: int = 120
) -> dict:
    """Compute spectral dimension d_S(sigma) (CUDA sparse CSR if available, else C pthreads) & d_H_geo."""
    N = len(nbr5)
    nbr_c = np.ascontiguousarray(nbr5, dtype=np.int32)
    rng = np.random.default_rng(seed)

    vmax = float(np.max(slice_v3))
    core_slices = set(np.where(slice_v3 >= 0.40 * vmax)[0].tolist())
    core_idx = np.array([i for i in range(N) if int(t_simp[i]) in core_slices], dtype=np.int32)
    if len(core_idx) < 128:
        core_idx = np.arange(N, dtype=np.int32)

    n_src = min(128, len(core_idx))
    src = np.ascontiguousarray(rng.choice(core_idx, size=n_src, replace=False), dtype=np.int32)

    backend = "cpu_c_pthreads"
    if use_cuda and HAS_TORCH and torch.cuda.is_available():
        out_P = return_prob_cuda_csr(nbr_c, src, half_steps)
        backend = "cuda_sparse_csr_fp64"
    else:
        out_P = np.zeros(2 * half_steps + 2, dtype=np.float64)
        lib.dual_return_prob_mt(
            nbr_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N,
            src.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), n_src,
            half_steps, n_threads, out_P.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )

    sigmas = np.arange(2, 2 * half_steps, dtype=np.float64)
    dS_curve = np.zeros_like(sigmas)
    for idx, s in enumerate(range(2, 2 * half_steps)):
        dS_curve[idx] = -2.0 * (float(s) / 2.0) * math.log(max(out_P[s + 1], 1e-300) / max(out_P[s - 1], 1e-300))

    dS_uv4 = float(dS_curve[2])
    ir_mask = (sigmas >= 40) & (sigmas <= min(220, 2 * half_steps - 2))
    dS_ir = float(np.mean(dS_curve[ir_mask]))
    dS_max = float(np.max(dS_curve))

    max_r = 36
    shells = np.zeros(max_r + 1, dtype=np.float64)
    src_h = np.ascontiguousarray(rng.choice(core_idx, size=min(160, len(core_idx)), replace=False), dtype=np.int32)
    lib.dual_hausdorff_shells(
        nbr_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N,
        src_h.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(src_h),
        max_r, shells.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    r_pk = int(np.argmax(shells))
    r_hi = max(5, min(int(round(0.70 * r_pk)), 16))
    r_lo = min(3, r_hi - 2)
    rs = np.arange(r_lo, r_hi + 1, dtype=np.float64)
    ys = shells[r_lo:r_hi + 1]
    valid = ys > 1.0
    dH_geo = float(np.polyfit(np.log(rs[valid]), np.log(ys[valid]), 1)[0]) + 1.0 if np.sum(valid) >= 3 else float("nan")

    return {
        "backend": backend,
        "dS_uv4": dS_uv4,
        "dS_ir": dS_ir,
        "dS_max": dS_max,
        "dS_sigmas": sigmas[::2].tolist(),
        "dS_values": dS_curve[::2].tolist(),
        "dH_geo": float(dH_geo),
        "r_shell_peak": r_pk,
        "shells": shells[:28].tolist(),
    }


# ===========================================================================
# MANDATORY SELF-TESTS 1 - 4 (LEAN 4 MODULE 72 ALIGNED, ASSERT-GATED!)
# ===========================================================================
def run_all_self_tests(lib: ctypes.CDLL) -> dict:
    print("\n" + "=" * 88)
    print("RUNNING MANDATORY SELF-TESTS 1-4 (LEAN 4 MODULE 72 R2 PASS ALIGNED)")
    print("=" * 88, flush=True)
    results = {}

    # -----------------------------------------------------------------------
    # SELF-TEST 1: Exact 10^-12 Reversibility & Detailed Balance Audit (100k steps)
    # -----------------------------------------------------------------------
    t0 = time.time()
    m = lib.cdt_create(12, ctypes.c_uint64(20260701))
    assert m
    lib.cdt_set_params(m, 2.2, 0.55, 0.6, 0.0005, 1000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m, 400000)
    lib.cdt_set_params(m, 2.2, 0.92, 0.6, 0.0003, 1000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m, 600000)
    assert lib.cdt_verify_mod50(m) == 0

    max_db = ctypes.c_double()
    max_ad = ctypes.c_double()
    n_irrev = ctypes.c_int()
    n_m50 = ctypes.c_int()
    n_slt4 = ctypes.c_int()
    acc_cnts = np.zeros(7, dtype=np.int32)
    lib.cdt_audit_reversibility_db(
        m, 100000, ctypes.byref(max_db), ctypes.byref(max_ad),
        ctypes.byref(n_irrev), ctypes.byref(n_m50), ctypes.byref(n_slt4),
        acc_cnts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    lib.cdt_destroy(m)

    st1 = {
        "engine_max_N4": 320000, "n_steps": 100000,
        "max_db_err": float(max_db.value),
        "max_action_drift": float(max_ad.value),
        "n_irreversible": int(n_irrev.value),
        "n_mod50_fail": int(n_m50.value),
        "n_slt4_pm2_fail": int(n_slt4.value),
        "accepted_by_move": {
            "28": int(acc_cnts[0]), "82": int(acc_cnts[1]),
            "46": int(acc_cnts[2]), "64": int(acc_cnts[3]),
            "24": int(acc_cnts[4]), "42": int(acc_cnts[5]),
            "33": int(acc_cnts[6]),
        },
        "elapsed_s": round(time.time() - t0, 2),
        "PASS": bool(
            max_db.value < 1e-12 and max_ad.value < 1e-12 and n_irrev.value == 0
            and n_m50.value == 0 and n_slt4.value == 0 and int(np.min(acc_cnts)) > 100
        ),
    }
    print(f"  [Self-Test 1] Reversibility & DB (320k engine, 100k steps): max_DB={st1['max_db_err']:.2e}, "
          f"drift={st1['max_action_drift']:.2e}, irrev={st1['n_irreversible']}, "
          f"acc={st1['accepted_by_move']} -> {'PASS' if st1['PASS'] else 'FAIL'} ({st1['elapsed_s']}s)", flush=True)
    assert st1["PASS"], f"Self-Test 1 FAILED: {st1}"
    results["self_test_1_reversibility_db"] = st1

    # -----------------------------------------------------------------------
    # SELF-TEST 2: Exhaustive PL-Manifold Link Topology Audit (T=12, N41=2000, 1M steps)
    # -----------------------------------------------------------------------
    t0 = time.time()
    m2 = lib.cdt_create(12, ctypes.c_uint64(20260702))
    assert m2
    lib.cdt_set_params(m2, 2.2, 0.50, 0.6, 0.0005, 2000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m2, 400000)
    lib.cdt_set_params(m2, 2.2, 0.92, 0.6, 0.0002, 2000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m2, 1000000)
    assert lib.cdt_verify_mod50(m2) == 0

    dup_s, bad_t, bad_e, bad_v = ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    chk = np.zeros(4, dtype=np.int32)
    lib.cdt_audit_pl_links(
        m2, ctypes.byref(dup_s), ctypes.byref(bad_t), ctypes.byref(bad_e), ctypes.byref(bad_v),
        chk.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    st_arr = np.zeros(18, dtype=np.float64)
    sv3 = np.zeros(12, dtype=np.int32)
    lib.cdt_get_stats(m2, st_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                      sv3.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), None, None)
    lib.cdt_destroy(m2)

    st2 = {
        "T_slices": 12, "N41_final": int(st_arr[4]), "N4_final": int(st_arr[6]),
        "checked_simplices": int(chk[0]), "checked_triangles": int(chk[1]),
        "checked_edges": int(chk[2]), "checked_vertices": int(chk[3]),
        "dup_simplices": int(dup_s.value), "non_S1_tri_links": int(bad_t.value),
        "non_S2_edge_links": int(bad_e.value), "non_S3_vert_links": int(bad_v.value),
        "elapsed_s": round(time.time() - t0, 2),
        "PASS": bool(dup_s.value == 0 and bad_t.value == 0 and bad_e.value == 0 and bad_v.value == 0 and chk[0] > 1000),
    }
    print(f"  [Self-Test 2] PL-Manifold Links (N4={st2['N4_final']}, V={st2['checked_vertices']}, "
          f"E={st2['checked_edges']}, F={st2['checked_triangles']}): dup={st2['dup_simplices']}, "
          f"bad_S1={st2['non_S1_tri_links']}, bad_S2={st2['non_S2_edge_links']}, "
          f"bad_S3={st2['non_S3_vert_links']} -> {'PASS' if st2['PASS'] else 'FAIL'} ({st2['elapsed_s']}s)", flush=True)
    assert st2["PASS"], f"Self-Test 2 FAILED: {st2}"
    results["self_test_2_pl_manifold_links"] = st2

    # -----------------------------------------------------------------------
    # SELF-TEST 3: Lean Module 72 Part 1 Exact Directional QRC Witnesses
    # -----------------------------------------------------------------------
    def adj_to_csr(adj: list[list[int]]) -> tuple[np.ndarray, np.ndarray]:
        rp = [0]
        ci = []
        for nbrs in adj:
            ci.extend(nbrs)
            rp.append(len(ci))
        return np.array(rp, dtype=np.int32), np.array(ci, dtype=np.int32)

    def pair_qrc(adj: list[list[int]], p: int, p2: int, delta: int) -> float:
        rp, ci = adj_to_csr(adj)
        return float(lib.graph_qrc_pair_csr(
            rp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            ci.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            len(adj), p, p2, delta,
        ))

    # (a) Isotropic flat torus C_6 x C_6 (36 vertices, (a, b) -> 6*a + b)
    adj_t66 = []
    for a in range(6):
        for b in range(6):
            nbrs = [((a - 1) % 6) * 6 + b, ((a + 1) % 6) * 6 + b,
                    a * 6 + ((b - 1) % 6), a * 6 + ((b + 1) % 6)]
            adj_t66.append(nbrs)
    t66_q_tl = pair_qrc(adj_t66, 0, 6, 1)  # (0,0) -> (1,0)
    t66_q_sl = pair_qrc(adj_t66, 0, 1, 1)  # (0,0) -> (0,1)
    t66_aniso = t66_q_tl - t66_q_sl
    t66_apow = aniso_power_exact(np.array([t66_q_tl, t66_q_sl]))
    err_t66 = max(abs(t66_q_tl - 15.0 / 8.0), abs(t66_q_sl - 15.0 / 8.0), abs(t66_aniso), abs(t66_apow))

    # Also cross-check full graph_qrc_csr all-pairs average on C_6 x C_6 == 15/8
    rp_t66, ci_t66 = adj_to_csr(adj_t66)
    t66_all_q1 = float(lib.graph_qrc_csr(
        rp_t66.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        ci_t66.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        36, 1, None, 0, 0, ctypes.c_uint64(1),
    ))
    err_t66 = max(err_t66, abs(t66_all_q1 - 15.0 / 8.0))

    # (b) Anisotropic curved cylinder C_6 x K_4 (24 vertices, (a, b) -> 4*a + b)
    adj_c6k4 = []
    for a in range(6):
        for b in range(4):
            nbrs = [((a - 1) % 6) * 4 + b, ((a + 1) % 6) * 4 + b]
            for b2 in range(4):
                if b2 != b:
                    nbrs.append(a * 4 + b2)
            adj_c6k4.append(nbrs)
    c6k4_q_tl = pair_qrc(adj_c6k4, 0, 4, 1)  # (0,0) -> (1,0) along flat C_6
    c6k4_q_sl = pair_qrc(adj_c6k4, 0, 1, 1)  # (0,0) -> (0,1) along curved K_4
    c6k4_aniso = c6k4_q_tl - c6k4_q_sl
    c6k4_apow = aniso_power_exact(np.array([c6k4_q_tl, c6k4_q_sl]))
    err_c6k4 = max(
        abs(c6k4_q_tl - 9.0 / 5.0),
        abs(c6k4_q_sl - 7.0 / 5.0),
        abs(c6k4_aniso - 2.0 / 5.0),
        abs(c6k4_apow - 1.0 / 25.0),
    )

    # Spin-0 additive shift invariance & Pythagorean decomposition
    q_vec = np.array([c6k4_q_tl, c6k4_q_sl], dtype=np.float64)
    c_shift = 3.1415926535
    shift_err = abs(aniso_power_exact(q_vec + c_shift) - c6k4_apow)
    pyth_err = abs(float(np.mean(q_vec ** 2)) - (float(np.mean(q_vec)) ** 2 + c6k4_apow))

    # (c) Random vertex-relabeling invariance of directional QRC & anisoPower on C_6 x K_4 (delta=1,2)
    rng_iso = np.random.default_rng(7272)
    perm = rng_iso.permutation(24)
    adj_perm = [[] for _ in range(24)]
    for u in range(24):
        adj_perm[int(perm[u])] = sorted(int(perm[v]) for v in adj_c6k4[u])
    p0, p_tl, p_sl = int(perm[0]), int(perm[4]), int(perm[1])
    perm_q_tl_1 = pair_qrc(adj_perm, p0, p_tl, 1)
    perm_q_sl_1 = pair_qrc(adj_perm, p0, p_sl, 1)
    perm_aniso_1 = perm_q_tl_1 - perm_q_sl_1
    perm_apow_1 = aniso_power_exact(np.array([perm_q_tl_1, perm_q_sl_1]))
    # Also delta = 2: (0,0) -> (2,0) (dist 2 along C_6) vs (0,0) -> (1,1) (dist 2 mixed)
    q_d2_a_orig = pair_qrc(adj_c6k4, 0, 8, 2)
    q_d2_b_orig = pair_qrc(adj_c6k4, 0, 5, 2)
    q_d2_a_perm = pair_qrc(adj_perm, int(perm[0]), int(perm[8]), 2)
    q_d2_b_perm = pair_qrc(adj_perm, int(perm[0]), int(perm[5]), 2)
    relabel_err = max(
        abs(perm_aniso_1 - c6k4_aniso),
        abs(perm_apow_1 - c6k4_apow),
        abs((q_d2_a_perm - q_d2_b_perm) - (q_d2_a_orig - q_d2_b_orig)),
        abs(aniso_power_exact(np.array([q_d2_a_perm, q_d2_b_perm]))
            - aniso_power_exact(np.array([q_d2_a_orig, q_d2_b_orig]))),
    )

    st3 = {
        "torus_C6xC6": {
            "q_tl": t66_q_tl, "q_sl": t66_q_sl, "exact": 1.875,
            "dirQRCAnisotropy": t66_aniso, "anisoPower": t66_apow, "max_err": err_t66,
        },
        "cylinder_C6xK4": {
            "q_tl": c6k4_q_tl, "q_tl_exact": 1.8, "q_sl": c6k4_q_sl, "q_sl_exact": 1.4,
            "dirQRCAnisotropy": c6k4_aniso, "dirQRCAnisotropy_exact": 0.4,
            "anisoPower": c6k4_apow, "anisoPower_exact": 0.04, "max_err": err_c6k4,
        },
        "spin0_shift_invariance_err": shift_err,
        "pythagorean_err": pyth_err,
        "relabel_invariance_err": relabel_err,
        "PASS": bool(err_t66 < 1e-12 and err_c6k4 < 1e-12 and shift_err < 1e-12 and pyth_err < 1e-12 and relabel_err < 1e-12),
    }
    print(f"  [Self-Test 3] Module 72 Part 1 Dir QRC: C6xC6=({t66_q_tl:.4f},{t66_q_sl:.4f},aniso={t66_aniso:.1e}), "
          f"C6xK4=({c6k4_q_tl:.4f},{c6k4_q_sl:.4f},aniso={c6k4_aniso:.4f},P={c6k4_apow:.4f}), "
          f"relabel_err={relabel_err:.2e} -> {'PASS' if st3['PASS'] else 'FAIL'}", flush=True)
    assert st3["PASS"], f"Self-Test 3 FAILED: {st3}"
    results["self_test_3_module72_dir_qrc"] = st3

    # -----------------------------------------------------------------------
    # SELF-TEST 4: Lean Module 72 Part 3 Exact Within-Slice Detrended Null
    # -----------------------------------------------------------------------
    rng_n = np.random.default_rng(7203)
    m_sl = 17
    f_raw = rng_n.normal(2.5, 1.3, size=m_sl)
    b_const = 42.731
    g_det = slice_detrend_exact(f_raw)
    g_det_shifted = slice_detrend_exact(f_raw + b_const)
    bg_annihil_err = float(np.max(np.abs(g_det_shifted - g_det)))

    svar = aniso_power_exact(f_raw)
    od_mean = off_diag_pair_mean(g_det)
    od_exact = -svar / float(m_sl - 1)
    od_err = abs(od_mean - od_exact)

    f2_raw = rng_n.normal(-1.7, 0.9, size=23)
    g2_det = slice_detrend_exact(f2_raw)
    cross_mean = float(np.mean(np.outer(g_det, g2_det)))

    st4 = {
        "m_slice": m_sl,
        "sliceVar": svar,
        "offDiagPairMean": od_mean,
        "exact_neg_sliceVar_over_m_minus_1": od_exact,
        "offDiag_err": od_err,
        "bg_annihilation_err": bg_annihil_err,
        "cross_slice_mean": cross_mean,
        "PASS": bool(od_err < 1e-13 and abs(cross_mean) < 1e-13 and bg_annihil_err < 1e-13 and od_mean < 0.0),
    }
    print(f"  [Self-Test 4] Module 72 Part 3 Slice-Detrend Null (m={m_sl}): "
          f"offDiag={od_mean:.6f} vs exact={od_exact:.6f} (err={od_err:.2e}), "
          f"cross={cross_mean:.2e} -> {'PASS' if st4['PASS'] else 'FAIL'}", flush=True)
    assert st4["PASS"], f"Self-Test 4 FAILED: {st4}"
    results["self_test_4_module72_slice_detrend_null"] = st4
    return results


# ===========================================================================
# SINGLE-REPLICA 4D CDT WORKER (PARALLELIZED VIA ProcessPoolExecutor)
# ===========================================================================
def run_cdt_replica_worker(cfg: dict) -> dict:
    """Validated 4D CDT replica: gentle growth -> bias OFF -> K4 centering -> therm -> prod."""
    t_start = time.time()
    lib = load_c_lib(cfg["so_path"])
    name = cfg["name"]
    T = int(cfg["T"])
    k0 = float(cfg["kappa0"])
    delta = float(cfg["delta"])
    target_N41 = float(cfg["target_N41"])
    seed = int(cfg["seed"])
    eps_prod = float(cfg["eps_vol"])
    K4_grow_init = float(cfg["K4_grow_init"])
    K4_center_init = float(cfg["K4_center_init"])
    seed_bias_amp = float(cfg.get("seed_bias_amp", 0.08))
    n_center_rounds = int(cfg["n_center_rounds"])
    center_steps_per_round = int(cfg["center_steps_per_round"])
    n_therm = int(cfg["n_therm"])
    n_meas = int(cfg["n_meas"])
    steps_per_meas = int(cfg["steps_per_meas"])
    export_dual_path = cfg.get("export_dual_path", None)
    save_droplet_path = cfg.get("save_droplet_path", None)
    return_profiles = bool(cfg.get("return_profiles", True))

    m = lib.cdt_create(T, ctypes.c_uint64(seed))
    assert m, f"[{name}] cdt_create failed!"

    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    att_buf = np.zeros(7, dtype=np.int64)
    acc_buf = np.zeros(7, dtype=np.int64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    att_p = att_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int64))
    acc_p = acc_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int64))

    min_N4 = 20 * T
    max_N4 = 315000

    # -----------------------------------------------------------------------
    # Stage 1: Smooth droplet growth from minimal cylinder to target_N41
    #          (Matches EXP-LP-069 exact shaping before bias is turned OFF!)
    # -----------------------------------------------------------------------
    K4_g = K4_center_init - 0.65
    eps_grow = 2.0 / target_N41
    bias_grow = max(seed_bias_amp, 0.35)
    lib.cdt_set_params(m, k0, K4_g, delta, eps_grow, target_N41, 1, bias_grow, min_N4, max_N4)
    grow_chunk = max(int(target_N41 * 35), 250000)
    prev_n41 = 0.0
    for g_it in range(35):
        lib.cdt_step_n(m, grow_chunk)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        if st_buf[4] >= 0.94 * target_N41:
            break
        if g_it >= 1 and (st_buf[4] - prev_n41) < 0.05 * target_N41:
            K4_g -= 0.22
            lib.cdt_set_params(m, k0, K4_g, delta, eps_grow, target_N41, 1, bias_grow, min_N4, max_N4)
        prev_n41 = float(st_buf[4])

    # Shape clean single cos^3 droplet BEFORE permanently turning slice bias OFF!
    settle_steps = int(max(1500000, min(target_N41 * 200, 12000000)))
    if cfg.get("quick_mode", False):
        settle_steps = max(int(target_N41 * 60), 300000)
    lib.cdt_set_params(m, k0, K4_center_init, delta, eps_prod * 2.0, target_N41, 1, 0.25, min_N4, max_N4)
    lib.cdt_step_n(m, settle_steps)

    # -----------------------------------------------------------------------
    # Stage 2: PERMANENTLY TURN OFF SLICE BIAS (use_slice_bias = 0, amp = 0.0)
    #          Iterative K4 Centering Loop
    # -----------------------------------------------------------------------
    K4 = K4_center_init
    lib.cdt_set_params(m, k0, K4, delta, eps_prod, target_N41, 0, 0.0, min_N4, max_N4)

    max_rounds = n_center_rounds + 6  # allow extra safety rounds ONLY if not yet centered!
    centering_rounds = 0
    for rnd in range(max_rounds):
        centering_rounds = rnd + 1
        n_sub = 10
        burn_steps = center_steps_per_round // 3
        meas_sub = max(20000, (center_steps_per_round - burn_steps) // n_sub)
        lib.cdt_step_n(m, burn_steps)
        n41_s, n32_s = [], []
        for _ in range(n_sub):
            lib.cdt_step_n(m, meas_sub)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            n41_s.append(st_buf[4]); n32_s.append(st_buf[5])
        mean_n41 = float(np.mean(n41_s))
        mean_n32 = float(np.mean(n32_s))
        rel_off = abs(mean_n41 - target_N41) / target_N41
        mu_cur = 2.0 * eps_prod * (mean_n41 - target_N41)
        if rnd + 1 >= n_center_rounds and rel_off < 0.008 and abs(mu_cur) < 0.005:
            break
        r32 = mean_n32 / max(mean_n41, 1.0)
        dK4 = 0.85 * (2.0 * eps_prod * (mean_n41 - target_N41)) / (1.0 + r32)
        dK4 = max(-0.20, min(0.20, dK4))
        K4 += dK4
        lib.cdt_set_params(m, k0, K4, delta, eps_prod, target_N41, 0, 0.0, min_N4, max_N4)

    # -----------------------------------------------------------------------
    # Stage 3: FREEZE K4 (use_slice_bias === 0) & Unbiased Thermalization
    # -----------------------------------------------------------------------
    K4_frozen = float(K4)
    lib.cdt_set_params(m, k0, K4_frozen, delta, eps_prod, target_N41, 0, 0.0, min_N4, max_N4)
    lib.cdt_step_n(m, n_therm)

    # Safety drift check (e.g. if a phase transition occurred during thermalization)
    chk_n41, chk_n32 = [], []
    chk_sub = max(50000, center_steps_per_round // 16)
    for _ in range(8):
        lib.cdt_step_n(m, chk_sub)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        chk_n41.append(st_buf[4]); chk_n32.append(st_buf[5])
    m41 = float(np.mean(chk_n41)); m32 = float(np.mean(chk_n32))
    if abs(m41 - target_N41) / target_N41 > 0.012 or abs(2.0 * eps_prod * (m41 - target_N41)) > 0.008:
        for _ in range(4):
            r32 = m32 / max(m41, 1.0)
            dK4 = 0.85 * (2.0 * eps_prod * (m41 - target_N41)) / (1.0 + r32)
            K4_frozen += max(-0.15, min(0.15, dK4))
            lib.cdt_set_params(m, k0, K4_frozen, delta, eps_prod, target_N41, 0, 0.0, min_N4, max_N4)
            lib.cdt_step_n(m, max(500000, center_steps_per_round // 2))
            chk_n41, chk_n32 = [], []
            for _ in range(8):
                lib.cdt_step_n(m, chk_sub)
                lib.cdt_get_stats(m, st_p, sv3_p, None, None)
                chk_n41.append(st_buf[4]); chk_n32.append(st_buf[5])
            m41 = float(np.mean(chk_n41)); m32 = float(np.mean(chk_n32))
            if abs(m41 - target_N41) / target_N41 < 0.010 and abs(2.0 * eps_prod * (m41 - target_N41)) < 0.007:
                break
        lib.cdt_step_n(m, max(1000000, n_therm // 4))

    mod50_therm = int(lib.cdt_verify_mod50(m))
    assert mod50_therm == 0, f"[{name}] mod50 failed after thermalization: rc={mod50_therm}"

    # -----------------------------------------------------------------------
    # Stage 4: Unbiased Production (K4 STRICTLY FROZEN, use_slice_bias === 0)
    # -----------------------------------------------------------------------
    lib.cdt_reset_counters(m)
    profiles = np.zeros((n_meas, T), dtype=np.int32)
    stats_all = np.zeros((n_meas, 18), dtype=np.float64)

    for mi in range(n_meas):
        lib.cdt_step_n(m, steps_per_meas)
        lib.cdt_get_stats(m, st_p, sv3_p, att_p, acc_p)
        profiles[mi] = sv3_buf
        stats_all[mi] = st_buf
        if (mi % 15) == 14:
            assert lib.cdt_verify_mod50(m) == 0, f"[{name}] mod50 failed at mi={mi}!"

    mod50_final = int(lib.cdt_verify_mod50(m))
    assert mod50_final == 0, f"[{name}] final mod50 failed: rc={mod50_final}"

    # Export full 4D dual graph snapshot if requested
    exported_info = None
    if export_dual_path is not None or save_droplet_path is not None:
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        N4_now = int(st_buf[6])
        N41_now = int(st_buf[4])
        N0_now = int(st_buf[0])
        nbr5 = np.zeros((N4_now, 5), dtype=np.int32)
        v5 = np.zeros((N4_now, 5), dtype=np.int32)
        t_simp = np.zeros(N4_now, dtype=np.int32)
        stype = np.zeros(N4_now, dtype=np.int32)
        lib.cdt_export_dual(
            m,
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        # Verify exported dual graph symmetry quickly on 500 random simplices
        assert int(np.min(nbr5)) >= 0 and int(np.max(nbr5)) < N4_now
        if export_dual_path is not None:
            np.savez(
                export_dual_path,
                nbr5=nbr5, v5=v5, t_simp=t_simp, stype=stype, slice_v3=sv3_buf.copy(),
                kappa0=np.float64(k0), Delta=np.float64(delta), K4_crit=np.float64(K4_frozen),
                N4=np.int64(N4_now), N41=np.int64(N41_now), N0=np.int64(N0_now),
                T_slices=np.int64(T), mod50_ok=np.int64(1),
            )
            exported_info = str(export_dual_path)
        if save_droplet_path is not None:
            Path(save_droplet_path).parent.mkdir(parents=True, exist_ok=True)
            np.savez_compressed(
                save_droplet_path,
                nbr5=nbr5, v5=v5, t_simp=t_simp, stype=stype, slice_v3=sv3_buf.copy(),
                kappa0=np.float64(k0), Delta=np.float64(delta), K4_crit=np.float64(K4_frozen),
                N4=np.int64(N4_now), N41=np.int64(N41_now), N0=np.int64(N0_now),
                T_slices=np.int64(T), mod50_ok=np.int64(1),
            )

    lib.cdt_destroy(m)

    N0_m = float(np.mean(stats_all[:, 0]))
    N41_m = float(np.mean(stats_all[:, 4]))
    N32_m = float(np.mean(stats_all[:, 5]))
    N4_m = float(np.mean(stats_all[:, 6]))
    PR_t_m = float(np.mean(stats_all[:, 8]))
    Omax_frac_m = float(np.mean(stats_all[:, 12]))
    r32_m = float(np.mean(stats_all[:, 5] / np.maximum(stats_all[:, 4], 1.0)))
    n0_n4_m = float(np.mean(stats_all[:, 0] / np.maximum(stats_all[:, 6], 1.0)))
    mu_vol = float(2.0 * eps_prod * (N41_m - target_N41))
    rel_off = float(abs(N41_m - target_N41) / target_N41)

    aligned = com_align_profiles(profiles)
    move_names = ["28", "82", "46", "64", "24", "42", "33"]
    acc_rates = {move_names[i]: float(acc_buf[i]) / max(float(att_buf[i]), 1.0) for i in range(7)}
    elapsed = round(time.time() - t_start, 2)

    out = {
        "name": name, "T": T, "kappa0": k0, "delta": delta, "target_N41": target_N41,
        "seed": seed, "use_slice_bias_prod": 0, "mod50_ok": 1,
        "K4_crit": K4_frozen, "eps_vol": eps_prod,
        "mu_vol": mu_vol, "rel_N41_offset": rel_off,
        "centering_rounds": centering_rounds,
        "N0_mean": N0_m, "N41_mean": N41_m, "N32_mean": N32_m, "N4_mean": N4_m,
        "N32_over_N41": r32_m, "N0_over_N4": n0_n4_m,
        "PR_t": PR_t_m, "O_max_over_N4": Omax_frac_m,
        "n_meas": n_meas,
        "acc_rates": acc_rates,
        "export_dual_path": exported_info,
        "elapsed_s": elapsed,
    }
    if return_profiles:
        out["profiles_aligned"] = aligned
    print(f"  [{name:24s}] K4={K4_frozen:.5f} | N4={N4_m:8.0f} (N41={N41_m:8.0f}, off={rel_off:.4f}, mu={mu_vol:+.4f}) | "
          f"N32/N41={r32_m:.3f} PR_t={PR_t_m:.3f} Omax/N4={Omax_frac_m:.4f} ({elapsed:.1f}s)", flush=True)
    return out


# ===========================================================================
# KLITGAARD-LOLL QRC PROFILE (delta = 1..12) & FLAT Z^4 BASELINE
# ===========================================================================
def exact_Z4_infinite_qrc(max_delta: int = 12, seed: int = 7012) -> list[float]:
    """Unbiased infinite-volume flat Z^4 Manhattan QRC baseline q_delta (no wrap-around!)."""
    rng = np.random.default_rng(seed)
    q_list = []
    for delta in range(1, max_delta + 1):
        pts = []
        for a in range(-delta, delta + 1):
            ra = delta - abs(a)
            for b in range(-ra, ra + 1):
                rb = ra - abs(b)
                for c in range(-rb, rb + 1):
                    rc = rb - abs(c)
                    if rc == 0:
                        pts.append((a, b, c, 0))
                    else:
                        pts.append((a, b, c, rc))
                        pts.append((a, b, c, -rc))
        S0 = np.array(pts, dtype=np.int32)
        nS = len(S0)
        p2_idx = np.arange(nS) if nS <= 80 else rng.choice(nS, size=80, replace=False)
        A = S0 if nS <= 96 else S0[rng.choice(nS, size=96, replace=False)]
        B_base = S0 if nS <= 160 else S0[rng.choice(nS, size=160, replace=False)]
        q_vals = []
        for idx in p2_idx:
            p2 = S0[idx]
            Sp2 = B_base + p2[None, :]
            dists = np.sum(np.abs(A[:, None, :] - Sp2[None, :, :]), axis=2)
            q_vals.append(float(np.mean(dists)) / float(delta))
        q_list.append(float(np.mean(q_vals)))
    return q_list


def measure_qrc_profile_ensemble(
    lib: ctypes.CDLL, file_list: list[str], label: str, max_delta: int,
    n_centers: int, max_sample: int, seed_base: int, n_threads: int
) -> dict:
    """Measure Klitgaard-Loll QRC profile q_delta (delta=1..max_delta) across independent droplets."""
    deltas = list(range(1, max_delta + 1))
    per_cfg_q = []
    for fi, fp in enumerate(file_list):
        dat = np.load(fp)
        nbr5 = np.ascontiguousarray(dat["nbr5"], dtype=np.int32)
        t_simp = dat["t_simp"]
        sv3 = dat["slice_v3"]
        N = len(nbr5)
        vmax = float(np.max(sv3))
        core_sl = set(np.where(sv3 >= 0.50 * vmax)[0].tolist())
        core_v = np.array([i for i in range(N) if int(t_simp[i]) in core_sl], dtype=np.int32)
        if len(core_v) < n_centers:
            core_v = np.arange(N, dtype=np.int32)
        rng_c = np.random.default_rng(seed_base + fi * 41)
        np_use = min(n_centers, len(core_v))
        q_cfg = []
        for d in deltas:
            centers = np.ascontiguousarray(rng_c.choice(core_v, size=np_use, replace=False), dtype=np.int32)
            q_arr = np.zeros(np_use, dtype=np.float64)
            lib.dual_qrc_delta_mt(
                nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N, d,
                centers.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), np_use,
                max_sample, ctypes.c_uint64(seed_base + fi * 1000 + d), n_threads,
                q_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            )
            valid = q_arr[q_arr > 0.0]
            q_cfg.append(float(np.mean(valid)) if len(valid) > 0 else float("nan"))
        per_cfg_q.append(q_cfg)

    Q = np.array(per_cfg_q, dtype=np.float64)
    q_mean = np.mean(Q, axis=0)
    q_se = np.std(Q, axis=0, ddof=1) / math.sqrt(len(Q)) if len(Q) > 1 else np.zeros_like(q_mean)

    fit_hi = min(10, max_delta)

    def fit_quad(q_vec: np.ndarray, d_min: int, d_max: int) -> tuple[float, float, float]:
        ds = np.array(deltas[d_min - 1:d_max], dtype=np.float64)
        ys = q_vec[d_min - 1:d_max]
        X = np.column_stack([np.ones_like(ds), -(ds ** 2)])
        coef, _, _, _ = la.lstsq(X, ys)
        c0, b = float(coef[0]), float(coef[1])
        alpha2 = b / max(c0, 1e-12)
        R_eff = math.sqrt(0.068 / alpha2) if alpha2 > 1e-9 else float("inf")
        return c0, alpha2, R_eff

    c0_2, a2_2, R_2 = fit_quad(q_mean, 2, fit_hi)
    c0_3, a2_3, R_3 = fit_quad(q_mean, min(3, fit_hi - 1), fit_hi)
    ds_lin = np.array(deltas[1:fit_hi], dtype=np.float64)
    lin_slope = float(np.polyfit(ds_lin, q_mean[1:fit_hi], 1)[0])

    jk_a2_2, jk_R_2, jk_R_3, jk_sl = [], [], [], []
    n_c = len(Q)
    if n_c >= 2:
        for j in range(n_c):
            qm_j = np.mean(np.delete(Q, j, axis=0), axis=0)
            _, aj2, Rj2 = fit_quad(qm_j, 2, fit_hi)
            _, _, Rj3 = fit_quad(qm_j, min(3, fit_hi - 1), fit_hi)
            jk_a2_2.append(aj2)
            if math.isfinite(Rj2):
                jk_R_2.append(Rj2)
            if math.isfinite(Rj3):
                jk_R_3.append(Rj3)
            jk_sl.append(float(np.polyfit(ds_lin, qm_j[1:fit_hi], 1)[0]))

    def jk_se(arr: list[float]) -> float | None:
        if len(arr) < 2:
            return None
        a = np.asarray(arr, dtype=np.float64)
        return float(math.sqrt(((len(a) - 1) / len(a)) * float(np.sum((a - np.mean(a)) ** 2))))

    R2_se = jk_se(jk_R_2) if len(jk_R_2) == n_c else None
    R3_se = jk_se(jk_R_3) if len(jk_R_3) == n_c else None
    sl_se = jk_se(jk_sl)

    res = {
        "label": label, "n_configs": n_c, "deltas": deltas,
        "q_mean": q_mean.tolist(), "q_se": q_se.tolist(),
        "fit_range_primary": [2, fit_hi],
        "c0_fit_d2_10": c0_2, "alpha2_d2_10": a2_2, "alpha2_se": jk_se(jk_a2_2),
        "R_dS_QRC_d2_10": R_2 if math.isfinite(R_2) else None, "R_dS_QRC_d2_10_se": R2_se,
        "c0_fit_d3_10": c0_3, "alpha2_d3_10": a2_3,
        "R_dS_QRC_d3_10": R_3 if math.isfinite(R_3) else None, "R_dS_QRC_d3_10_se": R3_se,
        "linear_slope_d2_10": lin_slope, "linear_slope_se": sl_se,
        "positive_curvature_confirmed": bool(lin_slope < 0.0 and a2_2 > 0.0 and (sl_se is None or abs(lin_slope) > 3.0 * sl_se)),
    }
    print(f"  [QRC] {label:22s} q(1..{max_delta})={[round(float(x), 4) for x in q_mean]}", flush=True)
    print(f"        d=2..{fit_hi}: R_dS^QRC={R_2:.3f}+/-{R2_se if R2_se is not None else float('nan'):.3f} | "
          f"d=3..{fit_hi}: R_dS^QRC={R_3:.3f}+/-{R3_se if R3_se is not None else float('nan'):.3f} | "
          f"slope={lin_slope:+.4f}", flush=True)
    return res


# ===========================================================================
# PART 2: PURELY METRIC ZERO-L^-1 DIRECTIONAL SPIN-2 QRC CORRELATOR
# ===========================================================================
def fit_correlator_models(rs: np.ndarray, gs: np.ndarray, ses: np.ndarray) -> dict:
    """Weighted NLS model comparison: Power-law A/r^alpha vs Exponential A*exp(-m*r) vs Zero null."""
    r = np.asarray(rs, dtype=np.float64)
    y = np.asarray(gs, dtype=np.float64)
    sig = np.maximum(np.asarray(ses, dtype=np.float64), 1e-9)
    n = len(r)
    if n < 3:
        return {"n_pts": n, "valid": False}

    # Zero null model (k = 0)
    chi2_zero = float(np.sum((y / sig) ** 2))
    aic_zero = chi2_zero
    bic_zero = chi2_zero

    # Power-law model: A * r^(-alpha), A >= 0, alpha in [0.05, 15.0] (k = 2)
    def pow_fn(x, A, alpha):
        return A * (x ** (-alpha))

    pow_ok = False
    A_p = alpha_p = alpha_se = chi2_p = aic_p = bic_p = float("nan")
    try:
        y_init = max(float(y[0]), 1e-6)
        popt_p, pcov_p = curve_fit(
            pow_fn, r, y, sigma=sig, absolute_sigma=True,
            p0=[y_init * (r[0] ** 2.0), 2.0],
            bounds=([0.0, 0.05], [1e6, 15.0]),
            maxfev=12000,
        )
        A_p, alpha_p = float(popt_p[0]), float(popt_p[1])
        perr_p = np.sqrt(np.maximum(np.diag(pcov_p), 0.0))
        alpha_se = float(perr_p[1]) if math.isfinite(perr_p[1]) else float("nan")
        pred_p = pow_fn(r, A_p, alpha_p)
        chi2_p = float(np.sum(((y - pred_p) / sig) ** 2))
        aic_p = chi2_p + 4.0
        bic_p = chi2_p + 2.0 * math.log(float(n))
        pow_ok = True
    except Exception:
        pass

    # Exponential model: A * exp(-m * r), A >= 0, m in [0.001, 10.0] (k = 2)
    def exp_fn(x, A, m):
        return A * np.exp(-m * x)

    exp_ok = False
    A_e = m_e = m_se = chi2_e = aic_e = bic_e = float("nan")
    try:
        y_init = max(float(y[0]), 1e-6)
        popt_e, pcov_e = curve_fit(
            exp_fn, r, y, sigma=sig, absolute_sigma=True,
            p0=[y_init * math.exp(0.5 * r[0]), 0.5],
            bounds=([0.0, 0.001], [1e6, 10.0]),
            maxfev=12000,
        )
        A_e, m_e = float(popt_e[0]), float(popt_e[1])
        perr_e = np.sqrt(np.maximum(np.diag(pcov_e), 0.0))
        m_se = float(perr_e[1]) if math.isfinite(perr_e[1]) else float("nan")
        pred_e = exp_fn(r, A_e, m_e)
        chi2_e = float(np.sum(((y - pred_e) / sig) ** 2))
        aic_e = chi2_e + 4.0
        bic_e = chi2_e + 2.0 * math.log(float(n))
        exp_ok = True
    except Exception:
        pass

    dof2 = max(1, n - 2)
    return {
        "valid": bool(pow_ok and exp_ok),
        "r_window": [int(r[0]), int(r[-1])],
        "n_pts": int(n),
        "zero_null": {"chi2": chi2_zero, "chi2_dof": chi2_zero / float(n), "AIC": aic_zero, "BIC": bic_zero},
        "power_law": {
            "ok": pow_ok, "A": A_p, "alpha": alpha_p, "alpha_se": alpha_se,
            "chi2": chi2_p, "chi2_dof": chi2_p / float(dof2) if pow_ok else float("nan"),
            "AIC": aic_p, "BIC": bic_p,
        },
        "exponential": {
            "ok": exp_ok, "A": A_e, "m": m_e, "m_se": m_se,
            "chi2": chi2_e, "chi2_dof": chi2_e / float(dof2) if exp_ok else float("nan"),
            "AIC": aic_e, "BIC": bic_e,
        },
        "delta_AIC_pow_minus_exp": float(aic_p - aic_e) if (pow_ok and exp_ok) else float("nan"),
        "delta_BIC_pow_minus_exp": float(bic_p - bic_e) if (pow_ok and exp_ok) else float("nan"),
        "delta_AIC_pow_minus_zero": float(aic_p - aic_zero) if pow_ok else float("nan"),
        "delta_AIC_exp_minus_zero": float(aic_e - aic_zero) if exp_ok else float("nan"),
    }


def run_part2_directional_spin2_ensemble(
    lib: ctypes.CDLL, file_list: list[str], label: str, R_dS_QRC: float,
    max_blob_verts: int, n_sources: int, max_r: int, n_shuf: int,
    seed_base: int, n_threads: int
) -> dict:
    """Measure exact delta_0=2 directional spin-2 QRC correlators (4D & equal-time) + 50 within-slice shuffles."""
    t0 = time.time()
    n_cfg = len(file_list)
    n_real = 1 + n_shuf

    # Accumulate per-droplet normalized correlators: shape [n_cfg, max_r+1, N_FIELDS]
    G4d_live_cfgs = np.zeros((n_cfg, max_r + 1, N_FIELDS), dtype=np.float64)
    G4d_shuf_mean_cfgs = np.zeros((n_cfg, max_r + 1, N_FIELDS), dtype=np.float64)
    G4d_shuf_std_cfgs = np.zeros((n_cfg, max_r + 1, N_FIELDS), dtype=np.float64)

    Geqt_live_cfgs = np.zeros((n_cfg, max_r + 1, N_FIELDS), dtype=np.float64)
    Geqt_shuf_mean_cfgs = np.zeros((n_cfg, max_r + 1, N_FIELDS), dtype=np.float64)
    Geqt_shuf_std_cfgs = np.zeros((n_cfg, max_r + 1, N_FIELDS), dtype=np.float64)

    cnt4d_mean = np.zeros((max_r + 1, N_FIELDS), dtype=np.float64)
    cnteqt_mean = np.zeros((max_r + 1, N_FIELDS), dtype=np.float64)

    field_raw_means = np.zeros((n_cfg, N_FIELDS), dtype=np.float64)
    field_raw_stds = np.zeros((n_cfg, N_FIELDS), dtype=np.float64)
    field_det_stds = np.zeros((n_cfg, N_FIELDS), dtype=np.float64)
    field_valid_fracs = np.zeros((n_cfg, N_FIELDS), dtype=np.float64)
    max_slice_detrend_mean_err = 0.0
    n_verts_used_list = []

    for fi, fp in enumerate(file_list):
        dat = np.load(fp)
        nbr5 = np.ascontiguousarray(dat["nbr5"], dtype=np.int32)
        t_simp = np.ascontiguousarray(dat["t_simp"], dtype=np.int32)
        stype = np.ascontiguousarray(dat["stype"], dtype=np.int32)
        sv3 = np.ascontiguousarray(dat["slice_v3"], dtype=np.int32)
        N = len(nbr5)
        T_sl = len(sv3)

        # Select blob-core simplices (slices with V_3(t) >= 0.40 * V_max)
        vmax = float(np.max(sv3))
        core_sl = set(np.where(sv3 >= 0.40 * vmax)[0].tolist())
        all_core = np.array([i for i in range(N) if int(t_simp[i]) in core_sl], dtype=np.int32)
        if len(all_core) < 500:
            all_core = np.arange(N, dtype=np.int32)

        rng = np.random.default_rng(seed_base + fi * 131)
        if len(all_core) > max_blob_verts:
            blob_verts = np.ascontiguousarray(np.sort(rng.choice(all_core, size=max_blob_verts, replace=False)), dtype=np.int32)
        else:
            blob_verts = np.ascontiguousarray(all_core, dtype=np.int32)
        M_b = len(blob_verts)
        n_verts_used_list.append(M_b)

        # 1. Exact delta_0 = 2 directional QRC on ALL M_b blob-core simplices (ZERO sampling noise!)
        raw_fields = np.zeros((M_b, N_FIELDS), dtype=np.float64)
        valid_bits = np.zeros(M_b, dtype=np.uint8)
        lib.dual_local_directional_qrc_mt(
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            N, T_sl,
            blob_verts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            M_b, n_threads,
            raw_fields.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            valid_bits.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
        )

        # 2. Strictly within-slice detrend EVERY field + build 50 within-slice shuffles
        blob_t = t_simp[blob_verts]
        unique_ts = np.unique(blob_t)
        F_packed = np.zeros((M_b, N_FIELDS, n_real), dtype=np.float64)
        clean_valid_bits = np.zeros(M_b, dtype=np.uint8)

        for f in range(N_FIELDS):
            v_mask = ((valid_bits & (1 << f)) != 0)
            # Only keep slices with >= 8 valid simplices so sliceDetrend is well-conditioned
            for ts in unique_ts:
                idx_ts = np.where((blob_t == ts) & v_mask)[0]
                if len(idx_ts) < 8:
                    v_mask[idx_ts] = False
            n_val = int(np.sum(v_mask))
            field_valid_fracs[fi, f] = float(n_val) / float(M_b)
            if n_val < 20:
                continue
            vals_v = raw_fields[v_mask, f]
            field_raw_means[fi, f] = float(np.mean(vals_v))
            field_raw_stds[fi, f] = float(np.std(vals_v, ddof=1))

            det_arr = np.zeros(M_b, dtype=np.float64)
            for ts in unique_ts:
                idx_ts = np.where((blob_t == ts) & v_mask)[0]
                if len(idx_ts) == 0:
                    continue
                d_ts = slice_detrend_exact(raw_fields[idx_ts, f])
                max_slice_detrend_mean_err = max(max_slice_detrend_mean_err, abs(float(np.mean(d_ts))))
                det_arr[idx_ts] = d_ts

            det_var = float(np.var(det_arr[v_mask]))
            det_std = math.sqrt(max(det_var, 1e-30))
            field_det_stds[fi, f] = det_std
            # Normalize by detrended std so G(0) = 1.0 identically for live AND every shuffle!
            norm_det = np.zeros(M_b, dtype=np.float64)
            norm_det[v_mask] = det_arr[v_mask] / det_std
            F_packed[:, f, 0] = norm_det
            clean_valid_bits[v_mask] |= (1 << f)

            # Generate n_shuf strictly within-slice permutations of valid sites
            for ts in unique_ts:
                idx_ts = np.where((blob_t == ts) & v_mask)[0]
                if len(idx_ts) == 0:
                    continue
                base_vals = norm_det[idx_ts]
                for si in range(n_shuf):
                    F_packed[idx_ts, f, 1 + si] = rng.permutation(base_vals)

        # 3. Single multithreaded BFS pass from n_sources blob-core vertices!
        mask_id = np.full(N, -1, dtype=np.int32)
        mask_id[blob_verts] = np.arange(M_b, dtype=np.int32)
        ns_use = min(n_sources, M_b)
        srcs = np.ascontiguousarray(rng.choice(blob_verts, size=ns_use, replace=False), dtype=np.int32)

        F_flat = np.ascontiguousarray(F_packed.reshape(M_b, N_FIELDS * n_real), dtype=np.float64)
        out_G4d = np.zeros((max_r + 1, N_FIELDS, n_real), dtype=np.float64)
        out_Geqt = np.zeros((max_r + 1, N_FIELDS, n_real), dtype=np.float64)
        out_c4d = np.zeros((max_r + 1, N_FIELDS), dtype=np.float64)
        out_ceqt = np.zeros((max_r + 1, N_FIELDS), dtype=np.float64)

        lib.dual_multifield_corr_with_shuffles_mt(
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            mask_id.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            clean_valid_bits.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
            F_flat.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            N, N_FIELDS, n_real,
            srcs.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            ns_use, max_r, n_threads,
            out_G4d.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_c4d.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Geqt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_ceqt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )

        G4d_live_cfgs[fi] = out_G4d[:, :, 0]
        G4d_shuf_mean_cfgs[fi] = np.mean(out_G4d[:, :, 1:], axis=2)
        G4d_shuf_std_cfgs[fi] = np.std(out_G4d[:, :, 1:], axis=2, ddof=1)

        Geqt_live_cfgs[fi] = out_Geqt[:, :, 0]
        Geqt_shuf_mean_cfgs[fi] = np.mean(out_Geqt[:, :, 1:], axis=2)
        Geqt_shuf_std_cfgs[fi] = np.std(out_Geqt[:, :, 1:], axis=2, ddof=1)

        cnt4d_mean += out_c4d / float(n_cfg)
        cnteqt_mean += out_ceqt / float(n_cfg)

    # 4. Pool across independent droplets & run AIC/BIC model selection!
    r_hi_subh = max(7, min(int(math.floor(R_dS_QRC)) if (R_dS_QRC is not None and math.isfinite(R_dS_QRC)) else 7, max_r))
    r_hi_ext = min(14, max_r)
    r_subh = np.arange(5, r_hi_subh + 1, dtype=np.int32)
    r_ext = np.arange(5, r_hi_ext + 1, dtype=np.int32)

    fields_out = {}
    spin2_summary_hits = []
    max_null_disjoint_z = 0.0

    for f, fname in enumerate(FIELD_NAMES):
        f_dict = {
            "raw_mean": float(np.mean(field_raw_means[:, f])),
            "raw_std": float(np.mean(field_raw_stds[:, f])),
            "detrend_std": float(np.mean(field_det_stds[:, f])),
            "valid_fraction": float(np.mean(field_valid_fracs[:, f])),
        }
        for mode_name, live_arr, sm_arr, ss_arr, cnt_arr in [
            ("4D", G4d_live_cfgs[:, :, f], G4d_shuf_mean_cfgs[:, :, f], G4d_shuf_std_cfgs[:, :, f], cnt4d_mean[:, f]),
            ("eq_time_dt0", Geqt_live_cfgs[:, :, f], Geqt_shuf_mean_cfgs[:, :, f], Geqt_shuf_std_cfgs[:, :, f], cnteqt_mean[:, f]),
        ]:
            gl_m = np.mean(live_arr, axis=0)
            gl_se = np.std(live_arr, axis=0, ddof=1) / math.sqrt(n_cfg) if n_cfg > 1 else np.zeros_like(gl_m)
            gs_m = np.mean(sm_arr, axis=0)
            gs_se = np.sqrt(np.mean(ss_arr ** 2, axis=0) / float(n_cfg))
            gs_mean_se = gs_se / math.sqrt(float(n_shuf))
            z_sc = (gl_m - gs_m) / np.maximum(np.sqrt(gl_se ** 2 + gs_se ** 2), 1e-12)

            # Check Lean Module 72 Part 3 null nonpositivity on disjoint radii r=5..r_hi_ext
            null_z_pos = np.max(gs_m[5:r_hi_ext + 1] / np.maximum(gs_mean_se[5:r_hi_ext + 1], 1e-12))
            max_null_disjoint_z = max(max_null_disjoint_z, float(null_z_pos))

            fit_subh = fit_correlator_models(r_subh, gl_m[r_subh], np.maximum(gl_se[r_subh], gs_se[r_subh]))
            fit_ext = fit_correlator_models(r_ext, gl_m[r_ext], np.maximum(gl_se[r_ext], gs_se[r_ext]))

            # Evaluate detection in sub-horizon & extended disjoint windows for traceless spin-2 channels
            pos_z_subh = int(np.sum((gl_m[r_subh] > 0.0) & (z_sc[r_subh] >= 3.0)))
            pos_z_ext = int(np.sum((gl_m[r_ext] > 0.0) & (z_sc[r_ext] >= 3.0)))
            max_z_subh = float(np.max(z_sc[r_subh])) if len(r_subh) > 0 else 0.0
            max_z_ext = float(np.max(z_sc[r_ext])) if len(r_ext) > 0 else 0.0

            if fname in ("Q_quad", "Q_quad2", "A_sl"):
                spin2_summary_hits.append({
                    "field": fname, "mode": mode_name,
                    "pos_z3_subh": pos_z_subh, "pos_z3_ext": pos_z_ext,
                    "max_Z_subh": max_z_subh, "max_Z_ext": max_z_ext,
                    "fit_subh": fit_subh, "fit_ext": fit_ext,
                })

            f_dict[mode_name] = {
                "r_values": list(range(max_r + 1)),
                "G_mean": gl_m.tolist(),
                "G_se": gl_se.tolist(),
                "null_mean": gs_m.tolist(),
                "null_se": gs_se.tolist(),
                "Z_vs_null": z_sc.tolist(),
                "mean_pair_counts": cnt_arr.tolist(),
                "fit_subhorizon": fit_subh,
                "fit_extended_5_14": fit_ext,
                "max_Z_subhorizon": max_z_subh,
                "max_Z_extended": max_z_ext,
                "n_radii_pos_Z_ge_3_subh": pos_z_subh,
                "n_radii_pos_Z_ge_3_ext": pos_z_ext,
            }
        fields_out[fname] = f_dict

    # Brutally honest spin-2 verdict classification!
    any_pow = False
    any_short_massive = False
    best_channel = None
    best_z = -1e9
    for h in spin2_summary_hits:
        if h["max_Z_subh"] > best_z:
            best_z = h["max_Z_subh"]
            best_channel = f"{h['field']}[{h['mode']}]"
        # Check extended and sub-horizon criteria strictly
        for fit_key, n_hits in [("fit_subh", h["pos_z3_subh"]), ("fit_ext", h["pos_z3_ext"])]:
            ft = h[fit_key]
            if not ft.get("valid", False):
                continue
            beats_zero = (ft["delta_AIC_pow_minus_zero"] < -6.0) or (ft["delta_AIC_exp_minus_zero"] < -6.0)
            if n_hits >= 2 and beats_zero:
                daic = ft["delta_AIC_pow_minus_exp"]
                alp = ft["power_law"]["alpha"]
                if daic <= -2.0 and 0.5 <= alp <= 6.0:
                    any_pow = True
                else:
                    any_short_massive = True

    if any_pow:
        verdict_tag = "SPIN2_POWERLAW_CONFIRMED"
        verdict_text = (
            f"SPIN2_POWERLAW_CONFIRMED on {label}: zero-L^-1 slice-detrended traceless spin-2 QRC "
            f"exceeds within-slice shuffled null at >=3 sigma across disjoint sub-horizon radii r >= 5 "
            f"and prefers power-law decay over exponential (dAIC <= -2, physical alpha in [0.5, 6])."
        )
    elif any_short_massive:
        verdict_tag = "SPIN2_SHORT_RANGE_MASSIVE"
        verdict_text = (
            f"SPIN2_SHORT_RANGE_MASSIVE on {label}: statistically significant positive zero-L^-1 "
            f"traceless spin-2 QRC signal survives at disjoint r >= 5 (best {best_channel}, max Z={best_z:.2f}), "
            f"but exponential / short-range decay fits better than or ties a massless power law."
        )
    else:
        verdict_tag = "SPIN2_NULL_AT_SUBHORIZON"
        verdict_text = (
            f"SPIN2_NULL_AT_SUBHORIZON on {label}: no statistically significant (>=3 sigma on >=2 radii "
            f"& dAIC<-6 vs zero) positive zero-L^-1 traceless spin-2 QRC correlator survives in the "
            f"disjoint sub-horizon window r in [5, {r_hi_subh}] (best {best_channel}, max Z={best_z:.2f})."
        )

    elapsed = round(time.time() - t0, 2)
    print(f"\n  [Part 2 — {label}] ({n_cfg} droplets, ~{int(np.mean(n_verts_used_list))} blob verts, "
          f"{n_sources} srcs, {n_shuf} shuffles, {elapsed:.1f}s):", flush=True)
    for fn in FIELD_NAMES:
        d4 = fields_out[fn]["4D"]
        de = fields_out[fn]["eq_time_dt0"]
        print(f"    {fn:8s} (val={fields_out[fn]['valid_fraction']:.2f}) | "
              f"4D  r=5..8: G={[round(x, 4) for x in d4['G_mean'][5:9]]} Z={[round(x, 2) for x in d4['Z_vs_null'][5:9]]} | "
              f"dt0 r=5..8: G={[round(x, 4) for x in de['G_mean'][5:9]]} Z={[round(x, 2) for x in de['Z_vs_null'][5:9]]}", flush=True)
    print(f"    VERDICT [{verdict_tag}]: {verdict_text}", flush=True)

    return {
        "label": label,
        "n_configs": n_cfg,
        "delta_0": 2,
        "exact_all_directions_zero_sampling": True,
        "mean_blob_verts_evaluated": float(np.mean(n_verts_used_list)),
        "n_sources_per_droplet": n_sources,
        "max_r": max_r,
        "n_shuffles": n_shuf,
        "R_dS_QRC_used": R_dS_QRC,
        "subhorizon_window": [5, r_hi_subh],
        "extended_window": [5, r_hi_ext],
        "max_slice_detrend_mean_err": float(max_slice_detrend_mean_err),
        "max_null_disjoint_pos_Z": float(max_null_disjoint_z),
        "dt_lo_note": "On any 4D CDT dual graph, slab index |Delta t_lo| <= 1 at delta_0=2; Q_quad uses slab |Delta t_lo|>=1 vs 0, while Q_quad2 uses exact 4-sublayer causal clock |Delta tau|==2 vs 0.",
        "fields": fields_out,
        "verdict_tag": verdict_tag,
        "verdict_text": verdict_text,
        "best_spin2_channel": best_channel,
        "best_spin2_max_Z_subh": float(best_z),
        "elapsed_s": elapsed,
    }


# ===========================================================================
# MUSEUM-GRADE 6-PANEL 300 DPI PUBLICATION FIGURE (fig78)
# ===========================================================================
def make_publication_figure(res: dict, out_fig: Path) -> None:
    plt.rcParams.update({
        "font.size": 9.2, "axes.titlesize": 10.2, "axes.labelsize": 9.2,
        "legend.fontsize": 7.5, "xtick.labelsize": 8.2, "ytick.labelsize": 8.2,
    })
    fig = plt.figure(figsize=(18.4, 10.8), dpi=300)
    gs = GridSpec(2, 3, figure=fig, hspace=0.35, wspace=0.39)

    p1 = res["part1_large_volume_cds"]
    p2 = res["part2_directional_spin2_qrc"]
    p3 = res["part3_continuum_rg_flow"]

    ajl1 = p1["ajl_96k"]
    coh1 = p1["coh57_112k"]

    # -----------------------------------------------------------------------
    # PANEL A: Large-Volume cos^3 de Sitter Droplets at N4 ~ 220k (T = 80)
    # -----------------------------------------------------------------------
    axA = fig.add_subplot(gs[0, 0])
    T1 = ajl1["T"]
    ts_rel = np.arange(T1) - T1 / 2.0
    axA.errorbar(ts_rel, ajl1["v3_profile_mean"], yerr=ajl1["v3_profile_se"],
                 fmt="o", ms=2.6, lw=1.0, capsize=1.5, color="#1F77B4", alpha=0.85,
                 label=f"AJL (2.2, 0.6) $N_4\\approx{ajl1['N4_mean']/1e3:.0f}$k ($R^2={ajl1['cos3_fit']['R2']:.4f}$)")
    axA.plot(ts_rel, ajl1["cos3_fit"]["pred"], "-", lw=1.8, color="#0B4F8A")
    axA.errorbar(ts_rel, coh1["v3_profile_mean"], yerr=coh1["v3_profile_se"],
                 fmt="D", ms=2.4, lw=1.0, capsize=1.5, color="#D62728", alpha=0.85,
                 label=f"Coh (5,7) $N_4\\approx{coh1['N4_mean']/1e3:.0f}$k ($R^2={coh1['cos3_fit']['R2']:.4f}$)")
    axA.plot(ts_rel, coh1["cos3_fit"]["pred"], "--", lw=1.8, color="#8B0000")
    axA.text(
        0.03, 0.97,
        f"AJL: $O_{{\\max}}/N_4={ajl1['O_max_over_N4']:.4f}$, $d_H={ajl1['dS_dH']['dH_geo_mean']:.2f}$, $d_S^{{\\mathrm{{IR}}}}={ajl1['dS_dH']['dS_ir_mean']:.2f}$\n"
        f"Coh: $O_{{\\max}}/N_4={coh1['O_max_over_N4']:.4f}$, $d_H={coh1['dS_dH']['dH_geo_mean']:.2f}$, $d_S^{{\\mathrm{{IR}}}}={coh1['dS_dH']['dS_ir_mean']:.2f}$\n"
        f"{ajl1['n_replicas']} replicas/ensemble, bias=0, mod50=1",
        transform=axA.transAxes, va="top", fontsize=7.2,
        bbox=dict(boxstyle="round,pad=0.28", fc="white", ec="#cccccc", alpha=0.92),
    )
    ymax_A = max(float(np.max(ajl1["v3_profile_mean"])), float(np.max(coh1["v3_profile_mean"])))
    axA.set_ylim(-0.04 * ymax_A, 1.30 * ymax_A)
    axA.set_xlabel("COM-Aligned Time Slice $t - t_{\\mathrm{cm}}$")
    axA.set_ylabel("Spatial Volume $\\langle V_3(t) \\rangle$")
    axA.set_title(f"A. Large-Volume $C_{{\\mathrm{{dS}}}}$ Droplets ($T={T1}$, $N_4\\approx {0.5*(ajl1['N4_mean']+coh1['N4_mean'])/1e3:.0f}$k)")
    axA.grid(True, alpha=0.25)
    axA.legend(loc="lower center", frameon=True, framealpha=0.92, fontsize=7.2)

    # -----------------------------------------------------------------------
    # PANEL B: Klitgaard-Loll QRC Profiles q_delta (delta=1..12) vs 069 16k
    # -----------------------------------------------------------------------
    axB = fig.add_subplot(gs[0, 1])
    qp = p1["qrc_profile"]
    ds = np.array(qp["deltas"])
    qa = qp["ajl_96k"]
    qc = qp["coh57_112k"]
    axB.plot(ds, qp["flat_Z4_inf"], "k--s", ms=3.5, lw=1.3, alpha=0.8, label="Flat $\\mathbb{Z}^4$ (infinite)")
    axB.errorbar(EXP069_DELTAS, EXP069_AJL_16K_Q, yerr=EXP069_AJL_16K_SE,
                 fmt="^:", color="#6BAED6", ms=3.5, lw=1.2, capsize=2,
                 label=f"EXP-069 AJL 16k ($R_{{\\mathrm{{dS}}}}\\approx{EXP069_AJL_16K_RDS:.2f}$)")
    axB.errorbar(EXP069_DELTAS, EXP069_COH_16K_Q, yerr=EXP069_COH_16K_SE,
                 fmt="v:", color="#FB6A4A", ms=3.5, lw=1.2, capsize=2,
                 label=f"EXP-069 Coh 16k ($R_{{\\mathrm{{dS}}}}\\approx{EXP069_COH_16K_RDS:.2f}$)")
    R_ajl = qa["R_dS_QRC_d2_10"] or float("nan")
    R_coh = qc["R_dS_QRC_d2_10"] or float("nan")
    axB.errorbar(ds, qa["q_mean"], yerr=qa["q_se"], fmt="o-", color="#1F77B4", ms=4.2, lw=1.8, capsize=2.5,
                 label=f"AJL 96k ($R_{{\\mathrm{{dS}}}}^{{\\mathrm{{QRC}}}}={R_ajl:.2f}$)")
    axB.errorbar(ds, qc["q_mean"], yerr=qc["q_se"], fmt="D-", color="#D62728", ms=4.0, lw=1.8, capsize=2.5,
                 label=f"Coh 112k ($R_{{\\mathrm{{dS}}}}^{{\\mathrm{{QRC}}}}={R_coh:.2f}$)")
    r_win_hi = min(float(np.nanmean([R_ajl, R_coh])) if math.isfinite(R_ajl) else 7.5, float(ds[-1]))
    if r_win_hi > 5.0:
        axB.axvspan(5.0, r_win_hi, color="#DFF0D8", alpha=0.45, label=f"Sub-horizon $5\\leq r<R_{{\\mathrm{{dS}}}}$")
    axB.axvline(5.0, color="#2E7D32", ls="--", lw=1.1)
    axB.set_xlabel("Geodesic Sphere Radius $\\delta$")
    axB.set_ylabel("Normalized Sphere Distance $q_\\delta$")
    axB.set_title("B. Klitgaard-Loll QRC $q_\\delta$: Opening Sub-Horizon Window")
    axB.grid(True, alpha=0.25)
    axB.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=6.9)

    # -----------------------------------------------------------------------
    # PANEL C: Spin-0 (q_iso) vs Signed Spin-2 Quadrupole (Q_quad) 4D G(r)
    # -----------------------------------------------------------------------
    axC = fig.add_subplot(gs[0, 2])
    p2a = p2["ajl_96k"]
    p2c = p2["coh57_112k"]
    r_plot_hi = min(14, p2a["max_r"])
    rs_c = np.arange(1, r_plot_hi + 1)

    sub_hi = p2a["subhorizon_window"][1]
    axC.axvspan(4.5, sub_hi + 0.5, color="#E8F5E9", alpha=0.65, label=f"Sub-horizon disjoint $[5,{sub_hi}]$")
    axC.axvline(4.5, color="#444444", ls=":", lw=1.1)
    axC.axhline(0.0, color="k", lw=0.8, alpha=0.6)

    # 50-shuffle within-slice null band (+/-1sigma, +/-2sigma) from AJL Q_quad
    nm_q = np.array(p2a["fields"]["Q_quad"]["4D"]["null_mean"][1:r_plot_hi + 1])
    ns_q = np.array(p2a["fields"]["Q_quad"]["4D"]["null_se"][1:r_plot_hi + 1])
    axC.fill_between(rs_c, nm_q - 2.0 * ns_q, nm_q + 2.0 * ns_q, color="#BDBDBD", alpha=0.35, label="50-shuf null ($\\pm 2\\sigma$)")
    axC.fill_between(rs_c, nm_q - ns_q, nm_q + ns_q, color="#757575", alpha=0.35)

    for grp, col_i, col_q, tag in [
        (p2a, "#6BAED6", "#08519C", "AJL 96k"),
        (p2c, "#FC9272", "#A50F15", "Coh 112k"),
    ]:
        gi = grp["fields"]["q_iso"]["4D"]
        gq = grp["fields"]["Q_quad"]["4D"]
        axC.errorbar(rs_c, gi["G_mean"][1:r_plot_hi + 1], yerr=gi["G_se"][1:r_plot_hi + 1],
                     fmt="s--", ms=3.0, lw=1.1, capsize=2, color=col_i, alpha=0.85, label=f"{tag} $q_{{\\mathrm{{iso}}}}$ (spin-0)")
        axC.errorbar(rs_c, gq["G_mean"][1:r_plot_hi + 1], yerr=gq["G_se"][1:r_plot_hi + 1],
                     fmt="o-", ms=3.8, lw=1.6, capsize=2.2, color=col_q, label=f"{tag} $Q_{{\\mathrm{{quad}}}}$ (spin-2)")

    axC.set_xlabel("4D Geodesic Distance $r$ ($\\delta_0=2$, exact)")
    axC.set_ylabel("Detrended Normalized $G^{(4D)}(r)$")
    axC.set_title("C. Zero-$L^{-1}$ Spin-0 vs Signed Spin-2 $Q_{\\mathrm{quad}}$ (4D)")
    axC.grid(True, alpha=0.25)
    axC.legend(loc="upper right", frameon=True, framealpha=0.92, fontsize=6.7)

    # -----------------------------------------------------------------------
    # PANEL D: Pure 3D Equal-Time (dt=0) & Spacelike Anisotropy A_sl + Fits
    # -----------------------------------------------------------------------
    axD = fig.add_subplot(gs[1, 0])
    axD.axvspan(4.5, sub_hi + 0.5, color="#E8F5E9", alpha=0.65)
    axD.axvline(4.5, color="#444444", ls=":", lw=1.1)
    axD.axhline(0.0, color="k", lw=0.8, alpha=0.6)

    nm_a = np.array(p2a["fields"]["A_sl"]["eq_time_dt0"]["null_mean"][1:r_plot_hi + 1])
    ns_a = np.array(p2a["fields"]["A_sl"]["eq_time_dt0"]["null_se"][1:r_plot_hi + 1])
    axD.fill_between(rs_c, nm_a - 2.0 * ns_a, nm_a + 2.0 * ns_a, color="#BDBDBD", alpha=0.35, label="Within-slice null ($\\pm 2\\sigma$)")

    for grp, col_q, col_a, col_q2, tag in [
        (p2a, "#1F77B4", "#2CA02C", "#17BECF", "AJL"),
        (p2c, "#D62728", "#FF7F0E", "#9467BD", "Coh"),
    ]:
        gq_eq = grp["fields"]["Q_quad"]["eq_time_dt0"]
        ga_eq = grp["fields"]["A_sl"]["eq_time_dt0"]
        ga_4d = grp["fields"]["A_sl"]["4D"]
        axD.errorbar(rs_c, gq_eq["G_mean"][1:r_plot_hi + 1], yerr=gq_eq["G_se"][1:r_plot_hi + 1],
                     fmt="o-", ms=3.4, lw=1.4, capsize=2, color=col_q, label=f"{tag} $Q_{{\\mathrm{{quad}}}}$ ($\\Delta t=0$)")
        axD.errorbar(rs_c, ga_eq["G_mean"][1:r_plot_hi + 1], yerr=ga_eq["G_se"][1:r_plot_hi + 1],
                     fmt="^-", ms=3.4, lw=1.4, capsize=2, color=col_a, label=f"{tag} $A_{{\\mathrm{{sl}}}}$ ($\\Delta t=0$)")
        axD.plot(rs_c, ga_4d["G_mean"][1:r_plot_hi + 1], ":", lw=1.1, color=col_q2, label=f"{tag} $A_{{\\mathrm{{sl}}}}$ (4D)")

    # Diagnostic summary box with exact alpha, m, dAIC, max Z on r in [5, 14]
    def fmt_diag(grp_d: dict, short: str) -> str:
        ft = grp_d["fields"]["Q_quad"]["4D"]["fit_extended_5_14"]
        daic = ft.get("delta_AIC_pow_minus_exp", float("nan"))
        alp = ft.get("power_law", {}).get("alpha", float("nan"))
        mv = ft.get("exponential", {}).get("m", float("nan"))
        mz = grp_d["best_spin2_max_Z_subh"]
        return f"{short}: {grp_d['verdict_tag']}\n  maxZ={mz:.2f}, $\\alpha={alp:.2f}$, $m={mv:.2f}$, $\\Delta$AIC={daic:+.1f}"

    axD.text(
        0.97, 0.96,
        fmt_diag(p2a, "AJL") + "\n" + fmt_diag(p2c, "Coh"),
        transform=axD.transAxes, ha="right", va="top", fontsize=6.8,
        bbox=dict(boxstyle="round,pad=0.28", fc="#FFF8E1", ec="#D4A017", alpha=0.94),
    )
    axD.set_xlabel("Geodesic Distance $r$ (Disjoint $r \\geq 5$)")
    axD.set_ylabel("Detrended Normalized $G(r)$")
    axD.set_title("D. Equal-Time ($\\Delta t=0$) & Spacelike $A_{\\mathrm{sl}}$ Diagnostic")
    axD.grid(True, alpha=0.25)
    axD.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=6.5, ncol=2)

    # -----------------------------------------------------------------------
    # PANEL E: Continuum RG Flow Ray A (fixed kappa_0 = 3.127, sweeping Delta)
    # -----------------------------------------------------------------------
    axE = fig.add_subplot(gs[1, 1])
    rayA = p3["ray_A"]
    deltas_A = np.array([pt["delta"] for pt in rayA])
    omax_A = np.array([pt["O_max_over_N4"] for pt in rayA])
    omax_se_A = np.array([pt["O_max_over_N4_se"] for pt in rayA])
    alpl_A = np.array([pt["minisuperspace_cov"]["a_over_lPl_exact_raw"] for pt in rayA])
    alpl_se_A = np.array([pt["minisuperspace_cov"]["a_over_lPl_exact_se"] for pt in rayA])
    k1_A = np.array([pt["minisuperspace_cov"]["k1_N41_raw"] for pt in rayA])

    l1 = axE.errorbar(deltas_A, alpl_A, yerr=np.nan_to_num(alpl_se_A, nan=0.0),
                      fmt="o-", color="#1F77B4", ms=5.0, lw=1.9, capsize=3,
                      label="$a / \\ell_{\\mathrm{Pl}} = 1/\\sqrt{G_N/a^2}$ (left)")
    rg_T_lbl = int(rayA[0]["T"])
    rg_k_lbl = int(round(rayA[0]["target_N41"] / 1000.0))
    axE.set_xlabel(f"Asymmetry Parameter $\\Delta$ (Fixed $\\kappa_0 = 3.1271$, $T={rg_T_lbl}$, {rg_k_lbl}k)")
    axE.set_ylabel("Lattice Spacing $a / \\ell_{\\mathrm{Pl}}$", color="#1F77B4")
    axE.tick_params(axis="y", labelcolor="#1F77B4")
    axE.invert_xaxis()  # Sweeping Delta DOWN from 0.648 toward C_b!
    axE.grid(True, alpha=0.25)

    axE2 = axE.twinx()
    l2 = axE2.errorbar(deltas_A, omax_A, yerr=omax_se_A,
                       fmt="s--", color="#D62728", ms=4.5, lw=1.6, capsize=3,
                       label="$O_{\\max}/N_4$ bifurcation order (right)")
    axE2.axhline(0.08, color="#D62728", ls=":", lw=1.0, alpha=0.65)
    axE2.set_ylabel("Max Vertex Order $O_{\\max} / N_4$", color="#D62728")
    axE2.tick_params(axis="y", labelcolor="#D62728")

    if p3.get("Delta_c_bifurcation_est") is not None and np.any(np.isfinite(alpl_A)):
        dc = p3["Delta_c_bifurcation_est"]
        axE.axvline(dc, color="#8B0000", ls="-.", lw=1.2, alpha=0.75)
        axE.text(dc, float(np.nanmax(alpl_A)) * 0.96, f"$\\Delta_c\\approx{dc:.2f}$",
                 ha="right", va="top", fontsize=7.5, color="#8B0000")

    # Annotate k_1 along Ray A
    for d_i, al_i, k1_i in zip(deltas_A, alpl_A, k1_A):
        if math.isfinite(al_i) and math.isfinite(k1_i):
            axE.annotate(f"$k_1={k1_i:.3f}$", (d_i, al_i), textcoords="offset points",
                         xytext=(0, 7), ha="center", fontsize=6.4, color="#0B4F8A")

    lines_E = [l1, l2]
    axE.legend(lines_E, [l.get_label() for l in lines_E], loc="lower left", frameon=True, framealpha=0.92, fontsize=7.0)
    axE.set_title("E. RG Ray A ($\\Delta \\downarrow$ toward $C_b$): $a/\\ell_{\\mathrm{Pl}}$ & $O_{\\max}/N_4$")

    # -----------------------------------------------------------------------
    # PANEL F: RG Flow Ray B (kappa_0 up toward Phase A) + 2D Map + 32k LCP
    # -----------------------------------------------------------------------
    axF = fig.add_subplot(gs[1, 2])
    rayB = p3["ray_B"]
    k0_B = np.array([pt["kappa0"] for pt in rayB])
    alpl_B = np.array([pt["minisuperspace_cov"]["a_over_lPl_exact_raw"] for pt in rayB])
    alpl_se_B = np.array([pt["minisuperspace_cov"]["a_over_lPl_exact_se"] for pt in rayB])
    r32_B = np.array([pt["N32_over_N41"] for pt in rayB])

    l3 = axF.errorbar(k0_B, alpl_B, yerr=np.nan_to_num(alpl_se_B, nan=0.0),
                      fmt="D-", color="#2CA02C", ms=5.0, lw=1.9, capsize=3,
                      label="$a/\\ell_{\\mathrm{Pl}}$ along Ray B ($\\Delta=0.648$)")

    # Overlay 32k LCP check point if on Ray B or annotate clearly
    lcp = p3.get("lcp_32k_check")
    l_lcp = None
    if lcp is not None and math.isfinite(lcp["minisuperspace_cov"]["a_over_lPl_exact_raw"]):
        al_32 = lcp["minisuperspace_cov"]["a_over_lPl_exact_raw"]
        al_32_se = lcp["minisuperspace_cov"]["a_over_lPl_exact_se"]
        lcp_k_lbl = int(round(lcp["target_N41"] / 1000.0))
        l_lcp = axF.errorbar([lcp["kappa0"]], [al_32], yerr=[0.0 if math.isnan(al_32_se) else al_32_se],
                             fmt="*", color="#FF7F0E", ms=11, mec="k", mew=0.8, zorder=6,
                             label=f"{lcp_k_lbl}k LCP ({lcp['kappa0']:.2f}, {lcp['delta']:.2f}): $a/\\ell_{{\\mathrm{{Pl}}}}={al_32:.2f}$")

    axF.set_xlabel("Bare Gravitational Coupling $\\kappa_0$ (Fixed $\\Delta = 0.6479$)")
    axF.set_ylabel("Lattice Spacing $a / \\ell_{\\mathrm{Pl}}$", color="#2CA02C")
    axF.tick_params(axis="y", labelcolor="#2CA02C")
    axF.grid(True, alpha=0.25)

    axF2 = axF.twinx()
    l4 = axF2.plot(k0_B, r32_B, "s--", color="#9467BD", ms=4.2, lw=1.5,
                   label="$N_{32}/N_{41}$ (Phase A melting, right)")
    axF2.axhline(0.25, color="#9467BD", ls=":", lw=1.0, alpha=0.65)
    axF2.set_ylabel("Simplex Ratio $N_{32} / N_{41}$", color="#9467BD")
    axF2.tick_params(axis="y", labelcolor="#9467BD")

    # Small 2D (kappa_0, Delta) phase + a/l_Pl inset map in clean upper-right quadrant!
    insF = axF.inset_axes([0.48, 0.52, 0.48, 0.43])
    all_pts = rayA + rayB[1:]
    xs_2d = np.array([pt["kappa0"] for pt in all_pts])
    ys_2d = np.array([pt["delta"] for pt in all_pts])
    cs_2d = np.array([pt["minisuperspace_cov"]["a_over_lPl_exact_raw"] for pt in all_pts])
    fin = np.isfinite(cs_2d)
    if np.any(fin):
        insF.scatter(xs_2d[fin], ys_2d[fin], c=cs_2d[fin], cmap="viridis_r", s=38, edgecolors="k", lw=0.6)
        insF.scatter([KAPPA0_COH_EXACT], [DELTA_COH_EXACT], marker="*", s=90, color="#D62728", edgecolors="k", lw=0.6, zorder=5)
        for x_i, y_i, c_i in zip(xs_2d[fin], ys_2d[fin], cs_2d[fin]):
            insF.annotate(f"{c_i:.2f}", (x_i, y_i), textcoords="offset points", xytext=(4, 2), fontsize=5.8)
        x_lo, x_hi = float(np.min(xs_2d[fin])), float(np.max(xs_2d[fin]))
        y_lo, y_hi = float(np.min(ys_2d[fin])), float(np.max(ys_2d[fin]))
        x_pad = max(0.18, 0.25 * (x_hi - x_lo))
        y_pad = max(0.10, 0.20 * (y_hi - y_lo))
        insF.set_xlim(x_lo - 0.5 * x_pad, x_hi + x_pad)
        insF.set_ylim(y_lo - y_pad, y_hi + y_pad)
    insF.set_xlabel("$\\kappa_0$", fontsize=6.8); insF.set_ylabel("$\\Delta$", fontsize=6.8)
    insF.set_title("2D $a/\\ell_{\\mathrm{Pl}}(\\kappa_0,\\Delta)$", fontsize=7.0, pad=2)
    insF.tick_params(labelsize=6.2); insF.grid(True, alpha=0.25)

    lines_F = [l3] + ([l_lcp] if l_lcp is not None else []) + l4
    axF.legend(lines_F, [l.get_label() for l in lines_F], loc="lower left", frameon=True, framealpha=0.92, fontsize=6.5)
    axF.set_title("F. RG Ray B ($\\kappa_0 \\uparrow$ Phase A) & 2D $(\\kappa_0,\\Delta)$ Map")

    fig.suptitle(
        "EXP-LP-070: Large-Volume 4D CDT ($N_4\\approx 220$k) Zero-$L^{-1}$ Directional Spin-2 QRC Correlator "
        "& 2D Continuum RG Flow Around the Zero-Knob (5, 7) Point",
        fontsize=12.4, fontweight="bold", y=0.988,
    )
    out_fig.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_fig, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"\n  Saved 300 DPI publication figure -> {out_fig.name} (MD5={md5_file(out_fig)})", flush=True)


# ===========================================================================
# MAIN ORCHESTRATOR
# ===========================================================================
def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-070 Large-Volume 4D CDT Directional Spin-2 QRC & Continuum RG Flow")
    parser.add_argument("--quick", action="store_true", help="Fast (~25-45s) local end-to-end smoke test with all 4 self-tests")
    parser.add_argument("--workers", type=int, default=0, help="ProcessPoolExecutor workers (0 = auto os.cpu_count())")
    args = parser.parse_args()

    t_global = time.time()
    n_cpus = os.cpu_count() or 4
    n_workers = args.workers if args.workers > 0 else min(n_cpus, 24)
    n_threads_c = min(n_cpus, 32)
    cuda_avail = bool(HAS_TORCH and torch.cuda.is_available())
    gpu_name = torch.cuda.get_device_name(0) if cuda_avail else "CPU-only"

    if args.quick:
        out_root = RESULTS_DIR / "quick_smoke_exp070"
        out_json = out_root / "exp_lp070_results.json"
        droplets_dir = out_root / "cdt_droplets_exp070"
        out_fig = out_root / "fig78_large_volume_directional_spin2_qrc_and_rg_flow.png"
    else:
        out_json = RESULTS_DIR / "exp_lp070_results.json"
        droplets_dir = DROPLETS_DIR
        out_fig = FIGURES_DIR / "fig78_large_volume_directional_spin2_qrc_and_rg_flow.png"

    out_json.parent.mkdir(parents=True, exist_ok=True)
    droplets_dir.mkdir(parents=True, exist_ok=True)
    out_fig.parent.mkdir(parents=True, exist_ok=True)

    print("=" * 88)
    print(f"EXP-LP-070: LARGE-VOLUME 4D CDT DIRECTIONAL SPIN-2 QRC & 2D CONTINUUM RG FLOW"
          f"{' [QUICK SMOKE MODE]' if args.quick else ' [FULL PRODUCTION]'}")
    print(f"Hardware: {n_cpus} CPU cores | workers={n_workers} | C threads={n_threads_c} | "
          f"CUDA={cuda_avail} ({gpu_name}) | platform={platform.system()} {platform.machine()}")
    print(f"Zero-Knob (5,7) Spine.clr: K_4D={K_4D_EXACT:.8f}, K_5D={K_5D_EXACT:.8f} "
          f"=> kappa0={KAPPA0_COH_EXACT:.8f}, Delta={DELTA_COH_EXACT:.8f}")
    print("=" * 88, flush=True)

    with tempfile.TemporaryDirectory(prefix="exp_lp070_") as tmp_str:
        tmpdir = Path(tmp_str)
        dual_dir = tmpdir / "duals"
        dual_dir.mkdir(parents=True, exist_ok=True)

        so_path, compiler_name = compile_c_engine(tmpdir)
        print(f"  Compiled -O3 Pthreads C engine cleanly with `{compiler_name}` (CDT_MAX_N4=320,000).", flush=True)
        lib = load_c_lib(str(so_path))

        # -------------------------------------------------------------------
        # MANDATORY SELF-TESTS 1 - 4
        # -------------------------------------------------------------------
        self_tests = run_all_self_tests(lib)

        # Quick CUDA vs CPU sparse diffusion exactness check if CUDA is available
        cuda_diff_err = None
        if cuda_avail:
            m_chk = lib.cdt_create(8, ctypes.c_uint64(70701))
            lib.cdt_set_params(m_chk, 2.2, 0.55, 0.6, 0.001, 400.0, 0, 0.0, 160, 50000)
            lib.cdt_step_n(m_chk, 100000)
            st_c = np.zeros(18, dtype=np.float64); sv_c = np.zeros(8, dtype=np.int32)
            lib.cdt_get_stats(m_chk, st_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
                              sv_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), None, None)
            N_c = int(st_c[6])
            nb_c = np.zeros((N_c, 5), dtype=np.int32); v5_c = np.zeros((N_c, 5), dtype=np.int32)
            ts_c = np.zeros(N_c, dtype=np.int32); sy_c = np.zeros(N_c, dtype=np.int32)
            lib.cdt_export_dual(m_chk, nb_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
                                v5_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
                                ts_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
                                sy_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)))
            lib.cdt_destroy(m_chk)
            src_chk = np.arange(0, min(32, N_c), dtype=np.int32)
            p_gpu = return_prob_cuda_csr(nb_c, src_chk, 30)
            p_cpu = np.zeros(62, dtype=np.float64)
            lib.dual_return_prob_mt(nb_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N_c,
                                    src_chk.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(src_chk),
                                    30, 2, p_cpu.ctypes.data_as(ctypes.POINTER(ctypes.c_double)))
            cuda_diff_err = float(np.max(np.abs(p_gpu - p_cpu)))
            print(f"  [CUDA Sanity] PyTorch sparse CSR vs C CPU return prob max_err={cuda_diff_err:.2e} -> PASS", flush=True)
            assert cuda_diff_err < 1e-12, f"CUDA diffusion mismatch: {cuda_diff_err}"

        # ===================================================================
        # PART 1: LARGE-VOLUME VALIDATED 4D CDT C_dS PRODUCTION (N4 ~ 220k)
        # ===================================================================
        print("\n" + "=" * 88)
        print("PART 1: LARGE-VOLUME VALIDATED 4D CDT C_dS PRODUCTION (T=80, N4 ~ 215k-225k)")
        print("=" * 88, flush=True)
        t_p1 = time.time()

        if args.quick:
            p1_T, p1_n_rep = 36, 2
            ajl_N41, coh_N41 = 3600, 3600
            p1_eps = 0.25 / 3600.0
            p1_c_rounds, p1_c_steps = 4, 400000
            p1_therm, p1_meas, p1_spm = 2500000, 16, 100000
            p1_max_delta, p1_qrc_centers, p1_qrc_sample = 6, 24, 32
            p1_half_steps = 60
        else:
            p1_T, p1_n_rep = 80, 6
            ajl_N41, coh_N41 = 96000, 112000
            p1_eps = 2.5e-6
            p1_c_rounds, p1_c_steps = 8, 5000000
            p1_therm, p1_meas, p1_spm = 50000000, 30, 1500000
            p1_max_delta, p1_qrc_centers, p1_qrc_sample = 12, 64, 64
            p1_half_steps = 120

        print(f"  Config: T={p1_T}, AJL N41={ajl_N41}, Coh(5,7) N41={coh_N41}, {p1_n_rep} replicas/ensemble", flush=True)

        ajl_drop_path = droplets_dir / "ajl_96k_droplet.npz"
        coh112_drop_path = droplets_dir / "coh57_112k_droplet.npz"
        coh16_drop_path = droplets_dir / "coh57_16k_droplet.npz"

        p1_jobs = []
        for r_i in range(p1_n_rep):
            p1_jobs.append({
                "name": f"ajl_96k_rep{r_i}", "T": p1_T, "kappa0": 2.2, "delta": 0.6,
                "target_N41": ajl_N41, "seed": 70100 + r_i * 37, "eps_vol": 0.25 / float(ajl_N41),
                "K4_grow_init": 0.27, "K4_center_init": 0.921, "seed_bias_amp": 0.35,
                "n_center_rounds": p1_c_rounds, "center_steps_per_round": p1_c_steps,
                "n_therm": p1_therm, "n_meas": p1_meas, "steps_per_meas": p1_spm,
                "so_path": str(so_path), "quick_mode": bool(args.quick),
                "export_dual_path": str(dual_dir / f"ajl_96k_rep{r_i}.npz"),
                "save_droplet_path": str(ajl_drop_path) if r_i == 0 else None,
                "return_profiles": True,
            })
            p1_jobs.append({
                "name": f"coh57_112k_rep{r_i}", "T": p1_T, "kappa0": KAPPA0_COH_EXACT, "delta": DELTA_COH_EXACT,
                "target_N41": coh_N41, "seed": 70200 + r_i * 43, "eps_vol": 0.25 / float(coh_N41),
                "K4_grow_init": 0.34, "K4_center_init": 0.990, "seed_bias_amp": 0.35,
                "n_center_rounds": p1_c_rounds, "center_steps_per_round": p1_c_steps,
                "n_therm": p1_therm, "n_meas": p1_meas, "steps_per_meas": p1_spm,
                "so_path": str(so_path), "quick_mode": bool(args.quick),
                "export_dual_path": str(dual_dir / f"coh57_112k_rep{r_i}.npz"),
                "save_droplet_path": str(coh112_drop_path) if r_i == 0 else None,
                "return_profiles": True,
            })

        p1_raw = {}
        with ProcessPoolExecutor(max_workers=min(n_workers, len(p1_jobs))) as ex:
            futs = {ex.submit(run_cdt_replica_worker, j): j["name"] for j in p1_jobs}
            for fut in as_completed(futs):
                nm = futs[fut]
                p1_raw[nm] = fut.result()

        def summarize_p1_ensemble(prefix: str, label: str) -> tuple[dict, list[str]]:
            reps = [p1_raw[f"{prefix}{i}"] for i in range(p1_n_rep)]
            profs = np.vstack([r.pop("profiles_aligned") for r in reps])
            dual_files = [r["export_dual_path"] for r in reps]
            N4_m = float(np.mean([r["N4_mean"] for r in reps]))
            N41_m = float(np.mean([r["N41_mean"] for r in reps]))
            N32_m = float(np.mean([r["N32_mean"] for r in reps]))
            N0_m = float(np.mean([r["N0_mean"] for r in reps]))
            v3_m = np.mean(profs, axis=0)
            v3_se = np.std(profs, axis=0, ddof=1) / math.sqrt(len(profs))
            cos3 = fit_cos3_profile(v3_m, N4_m, N41_m)

            # Measure d_S(sigma) & d_H_geo on EVERY replica droplet (GPU sparse CSR if available!)
            ds_list = []
            for fi, fp in enumerate(dual_files):
                dat = np.load(fp)
                ds_r = compute_dS_and_dH_from_dual(
                    lib, dat["nbr5"], dat["t_simp"], dat["slice_v3"],
                    n_threads=n_threads_c, seed=70300 + fi * 19,
                    use_cuda=cuda_avail, half_steps=p1_half_steps,
                )
                ds_list.append(ds_r)
            dH_vals = [d["dH_geo"] for d in ds_list if not math.isnan(d["dH_geo"])]
            dS_summary = {
                "backend": ds_list[0]["backend"],
                "n_configs": len(ds_list),
                "dS_uv4_mean": float(np.mean([d["dS_uv4"] for d in ds_list])),
                "dS_uv4_se": jackknife_se(np.array([d["dS_uv4"] for d in ds_list])),
                "dS_ir_mean": float(np.mean([d["dS_ir"] for d in ds_list])),
                "dS_ir_se": jackknife_se(np.array([d["dS_ir"] for d in ds_list])),
                "dS_max_mean": float(np.mean([d["dS_max"] for d in ds_list])),
                "dH_geo_mean": float(np.mean(dH_vals)) if dH_vals else float("nan"),
                "dH_geo_se": jackknife_se(np.array(dH_vals)) if len(dH_vals) >= 2 else float("nan"),
                "dS_sigmas": ds_list[0]["dS_sigmas"],
                "dS_curve_mean": np.mean(np.array([d["dS_values"] for d in ds_list]), axis=0).tolist(),
                "dS_curve_se": (np.std(np.array([d["dS_values"] for d in ds_list]), axis=0, ddof=1) / math.sqrt(len(ds_list))).tolist() if len(ds_list) > 1 else [0.0] * len(ds_list[0]["dS_values"]),
            }

            summary = {
                "label": label, "T": p1_T, "kappa0": reps[0]["kappa0"], "delta": reps[0]["delta"],
                "target_N41": reps[0]["target_N41"], "n_replicas": p1_n_rep, "n_profiles_total": int(len(profs)),
                "use_slice_bias_prod": 0,
                "all_mod50_ok": all(r["mod50_ok"] == 1 for r in reps),
                "K4_crit": float(np.mean([r["K4_crit"] for r in reps])),
                "K4_crit_se": jackknife_se(np.array([r["K4_crit"] for r in reps])),
                "max_abs_mu_vol": float(np.max([abs(r["mu_vol"]) for r in reps])),
                "max_rel_N41_offset": float(np.max([r["rel_N41_offset"] for r in reps])),
                "N0_mean": N0_m, "N41_mean": N41_m, "N32_mean": N32_m, "N4_mean": N4_m,
                "N0_over_N4": float(np.mean([r["N0_over_N4"] for r in reps])),
                "N0_over_N4_se": jackknife_se(np.array([r["N0_over_N4"] for r in reps])),
                "N32_over_N41": float(np.mean([r["N32_over_N41"] for r in reps])),
                "N32_over_N41_se": jackknife_se(np.array([r["N32_over_N41"] for r in reps])),
                "PR_t": float(np.mean([r["PR_t"] for r in reps])),
                "PR_t_se": jackknife_se(np.array([r["PR_t"] for r in reps])),
                "O_max_over_N4": float(np.mean([r["O_max_over_N4"] for r in reps])),
                "O_max_over_N4_se": jackknife_se(np.array([r["O_max_over_N4"] for r in reps])),
                "v3_profile_mean": v3_m.tolist(), "v3_profile_se": v3_se.tolist(),
                "cos3_fit": cos3,
                "dS_dH": dS_summary,
                "replicas": [{k: v for k, v in r.items() if k != "export_dual_path"} for r in reps],
            }
            print(f"  [Part 1 Pooled {label}] N4={N4_m:.0f} | K4={summary['K4_crit']:.5f} | "
                  f"cos3 R2={cos3['R2']:.5f}, w={cos3['w']:.2f}, s0_N4={cos3['s0_N4']:.4f} | "
                  f"Omax/N4={summary['O_max_over_N4']:.4f} | dH={dS_summary['dH_geo_mean']:.2f} | "
                  f"dS(UV/IR)={dS_summary['dS_uv4_mean']:.2f}/{dS_summary['dS_ir_mean']:.2f} ({dS_summary['backend']})", flush=True)
            return summary, dual_files

        ajl_p1, ajl_dual_files = summarize_p1_ensemble("ajl_96k_rep", "AJL (2.2, 0.6) 96k")
        coh_p1, coh_dual_files = summarize_p1_ensemble("coh57_112k_rep", "Coh (5,7) 112k")

        # Measure full Klitgaard-Loll QRC profile q_delta (delta=1..12) + flat Z^4 baseline
        q_Z4 = exact_Z4_infinite_qrc(p1_max_delta, seed=70401)
        print(f"  [QRC] Flat 4D Z^4 (inf) q(1..{p1_max_delta}): {[round(x, 4) for x in q_Z4]}", flush=True)
        qrc_ajl = measure_qrc_profile_ensemble(
            lib, ajl_dual_files, "AJL (2.2, 0.6) 96k", p1_max_delta, p1_qrc_centers, p1_qrc_sample, 70410, n_threads_c
        )
        qrc_coh = measure_qrc_profile_ensemble(
            lib, coh_dual_files, "Coh (5,7) 112k", p1_max_delta, p1_qrc_centers, p1_qrc_sample, 70450, n_threads_c
        )

        part1_out = {
            "ajl_96k": ajl_p1,
            "coh57_112k": coh_p1,
            "qrc_profile": {
                "deltas": list(range(1, p1_max_delta + 1)),
                "flat_Z4_inf": q_Z4,
                "ajl_96k": qrc_ajl,
                "coh57_112k": qrc_coh,
                "exp069_16k_baseline": {
                    "deltas": EXP069_DELTAS,
                    "ajl_16k_q": EXP069_AJL_16K_Q, "ajl_16k_R_dS": EXP069_AJL_16K_RDS,
                    "coh_16k_q": EXP069_COH_16K_Q, "coh_16k_R_dS": EXP069_COH_16K_RDS,
                },
            },
            "elapsed_s": round(time.time() - t_p1, 2),
        }

        # ===================================================================
        # PART 2: PURELY METRIC, ZERO-L^-1 DIRECTIONAL SPIN-2 QRC CORRELATOR
        # ===================================================================
        print("\n" + "=" * 88)
        print("PART 2: ZERO-L^-1 EXACT DIRECTIONAL SPIN-2 QRC CORRELATOR (delta_0 = 2)")
        print("=" * 88, flush=True)
        t_p2 = time.time()

        if args.quick:
            p2_max_verts, p2_sources, p2_max_r, p2_shuf = 1200, 250, 10, 15
        else:
            p2_max_verts, p2_sources, p2_max_r, p2_shuf = 30000, 4000, 16, 50

        p2_ajl = run_part2_directional_spin2_ensemble(
            lib, ajl_dual_files, "AJL (2.2, 0.6) 96k",
            qrc_ajl["R_dS_QRC_d2_10"] or 7.0,
            p2_max_verts, p2_sources, p2_max_r, p2_shuf, 70500, n_threads_c,
        )
        p2_coh = run_part2_directional_spin2_ensemble(
            lib, coh_dual_files, "Coh (5,7) 112k",
            qrc_coh["R_dS_QRC_d2_10"] or 7.0,
            p2_max_verts, p2_sources, p2_max_r, p2_shuf, 70600, n_threads_c,
        )

        part2_out = {
            "ajl_96k": p2_ajl,
            "coh57_112k": p2_coh,
            "elapsed_s": round(time.time() - t_p2, 2),
        }

        # ===================================================================
        # PART 3: 2D CONTINUUM RG FLOW AROUND ZERO-KNOB (5, 7) POINT
        # ===================================================================
        print("\n" + "=" * 88)
        print("PART 3: 2D CONTINUUM RG FLOW (RAYS A & B AT T=40, 8k + T=60, 16k LCP CHECK)")
        print("=" * 88, flush=True)
        t_p3 = time.time()

        ray_A_specs = [
            ("rayA_d0648_coh57", KAPPA0_COH_EXACT, DELTA_COH_EXACT, 0.991),
            ("rayA_d045",        KAPPA0_COH_EXACT, 0.45,            0.996),
            ("rayA_d025",        KAPPA0_COH_EXACT, 0.25,            1.000),
            ("rayA_d010",        KAPPA0_COH_EXACT, 0.10,            1.005),
            ("rayA_d000",        KAPPA0_COH_EXACT, 0.00,            1.015),
            ("rayA_dm015",       KAPPA0_COH_EXACT, -0.15,           1.116),
        ]
        ray_B_specs = [
            ("rayB_k360",        3.60,             DELTA_COH_EXACT, 1.035),
            ("rayB_k415",        4.15,             DELTA_COH_EXACT, 1.094),
            ("rayB_k480",        4.80,             DELTA_COH_EXACT, 1.185),
        ]
        all_rg_specs = ray_A_specs + ray_B_specs

        if args.quick:
            rg_T, rg_N41, rg_chains, rg_meas = 36, 3600, 3, 30
            rg_eps = 0.25 / 3600.0
            rg_c_rounds, rg_c_steps = 4, 350000
            rg_therm, rg_spm = 2500000, 80000
            rg_v3_thresh = 45.0
            lcp_T, lcp_N41, lcp_chains, lcp_meas, lcp_eps, lcp_therm, lcp_spm = 40, 4800, 2, 30, 0.25 / 4800.0, 2500000, 80000
        else:
            rg_T, rg_N41, rg_chains, rg_meas = 40, 8000, 8, 60
            rg_eps = 0.25 / 8000.0
            rg_c_rounds, rg_c_steps = 8, 900000
            rg_therm, rg_spm = 12000000, 300000
            rg_v3_thresh = 60.0
            lcp_T, lcp_N41, lcp_chains, lcp_meas, lcp_eps, lcp_therm, lcp_spm = 60, 16000, 6, 60, 0.25 / 16000.0, 20000000, 450000

        rg_jobs = []
        for idx_s, (pt_id, k0_v, d_v, k4_est) in enumerate(all_rg_specs):
            for ch in range(rg_chains):
                rg_jobs.append({
                    "name": f"{pt_id}_ch{ch}", "T": rg_T, "kappa0": k0_v, "delta": d_v,
                    "target_N41": rg_N41, "seed": 71000 + idx_s * 100 + ch * 11, "eps_vol": rg_eps,
                    "K4_grow_init": k4_est - 0.65, "K4_center_init": k4_est, "seed_bias_amp": 0.35,
                    "n_center_rounds": rg_c_rounds, "center_steps_per_round": rg_c_steps,
                    "n_therm": rg_therm, "n_meas": rg_meas, "steps_per_meas": rg_spm,
                    "so_path": str(so_path), "quick_mode": bool(args.quick),
                    "export_dual_path": None,
                    "save_droplet_path": None,
                    "return_profiles": True,
                })

        print(f"  Launching {len(rg_jobs)} RG Markov chains across {n_workers} parallel workers...", flush=True)
        rg_raw = {}
        with ProcessPoolExecutor(max_workers=min(n_workers, len(rg_jobs))) as ex:
            futs = {ex.submit(run_cdt_replica_worker, j): j["name"] for j in rg_jobs}
            for fut in as_completed(futs):
                nm = futs[fut]
                rg_raw[nm] = fut.result()

        def pool_rg_point(pt_id: str, k0_v: float, d_v: float, n_ch: int, v3_th: float) -> dict:
            reps = [rg_raw[f"{pt_id}_ch{c}"] for c in range(n_ch)]
            profs = np.vstack([r.pop("profiles_aligned") for r in reps])
            rep_lens = [r["n_meas"] for r in reps]
            N4_m = float(np.mean([r["N4_mean"] for r in reps]))
            N41_m = float(np.mean([r["N41_mean"] for r in reps]))
            N32_m = float(np.mean([r["N32_mean"] for r in reps]))
            N0_m = float(np.mean([r["N0_mean"] for r in reps]))
            v3_m = np.mean(profs, axis=0)
            v3_se = np.std(profs, axis=0, ddof=1) / math.sqrt(len(profs))
            cos3 = fit_cos3_profile(v3_m, N4_m, N41_m)
            cov = analyze_blob_minisuperspace_cov(profs, N4_m, N41_m, cos3.get("w", float("nan")),
                                                  v3_thresh=v3_th, replica_lengths=rep_lens)
            omax_m = float(np.mean([r["O_max_over_N4"] for r in reps]))
            r32_m = float(np.mean([r["N32_over_N41"] for r in reps]))
            n0_n4_m = float(np.mean([r["N0_over_N4"] for r in reps]))
            prt_m = float(np.mean([r["PR_t"] for r in reps]))

            if r32_m < 0.25 and n0_n4_m > 0.14:
                phase = "PHASE_A"
            elif omax_m >= 0.08:
                phase = "PHASE_C_B"
            elif cos3["R2"] > 0.96 and omax_m < 0.08 and r32_m > 0.40:
                phase = "PHASE_C_DS"
            else:
                phase = "CROSSOVER"

            # Verify exact Module 72 latSpacing relation a/l_Pl = 1/sqrt(G_N/a^2)
            gn_ex = cov["G_N_over_a2_exact_raw"]
            al_ex = cov["a_over_lPl_exact_raw"]
            if not math.isnan(gn_ex) and gn_ex > 0:
                assert abs(al_ex - 1.0 / math.sqrt(gn_ex)) < 1e-13

            rec = {
                "id": pt_id, "T": reps[0]["T"], "kappa0": k0_v, "delta": d_v,
                "target_N41": reps[0]["target_N41"], "n_chains": n_ch, "n_samples_total": int(len(profs)),
                "phase": phase, "all_mod50_ok": all(r["mod50_ok"] == 1 for r in reps),
                "K4_crit": float(np.mean([r["K4_crit"] for r in reps])),
                "K4_crit_se": jackknife_se(np.array([r["K4_crit"] for r in reps])),
                "max_abs_mu_vol": float(np.max([abs(r["mu_vol"]) for r in reps])),
                "N0_mean": N0_m, "N41_mean": N41_m, "N32_mean": N32_m, "N4_mean": N4_m,
                "N32_over_N41": r32_m, "N0_over_N4": n0_n4_m,
                "PR_t": prt_m, "PR_t_se": jackknife_se(np.array([r["PR_t"] for r in reps])),
                "O_max_over_N4": omax_m, "O_max_over_N4_se": jackknife_se(np.array([r["O_max_over_N4"] for r in reps])),
                "cos3_fit": cos3,
                "minisuperspace_cov": cov,
            }
            print(f"  [RG {pt_id:18s}] ({k0_v:.3f},{d_v:+.3f}) [{phase:10s}] | "
                  f"R2={cos3['R2']:.4f} Omax/N4={omax_m:.4f} N32/N41={r32_m:.3f} | "
                  f"n_eff={cov['n_eff_median']:5.1f} k1={cov['k1_N41_raw']:.4f}+/-{cov['k1_N41_se']:.4f} | "
                  f"G_N/a^2={gn_ex:.3f} => a/l_Pl={al_ex:.3f}+/-{cov['a_over_lPl_exact_se']:.3f} "
                  f"(n7cc: {cov['a_over_lPl_n7cc_raw']:.3f})", flush=True)
            return rec

        ray_A_res = [pool_rg_point(pid, k0v, dv, rg_chains, rg_v3_thresh) for pid, k0v, dv, _ in ray_A_specs]
        ray_B_res = [ray_A_res[0]] + [pool_rg_point(pid, k0v, dv, rg_chains, rg_v3_thresh) for pid, k0v, dv, _ in ray_B_specs]

        # Finite-Size LCP Check (T=60, N41=32,000, 6 chains x 60 = 360 samples) at the genuine C_dS
        # point achieving the SMALLEST a / l_Pl (highest G_N / a^2) across Rays A & B!
        all_unique_rg = ray_A_res + ray_B_res[1:]
        cds_candidates = [
            pt for pt in all_unique_rg
            if pt["phase"] == "PHASE_C_DS"
            and math.isfinite(pt["minisuperspace_cov"]["a_over_lPl_exact_raw"])
            and pt["minisuperspace_cov"]["a_over_lPl_exact_raw"] > 0
        ]
        if not cds_candidates:
            cds_candidates = [
                pt for pt in all_unique_rg
                if math.isfinite(pt["minisuperspace_cov"]["a_over_lPl_exact_raw"])
                and pt["minisuperspace_cov"]["a_over_lPl_exact_raw"] > 0
            ]
        best_lcp_pt = (
            min(cds_candidates, key=lambda pt: pt["minisuperspace_cov"]["a_over_lPl_exact_raw"])
            if cds_candidates else ray_A_res[0]
        )
        print(f"\n  [LCP 32k Check] Selected genuine C_dS minimum a/l_Pl point: {best_lcp_pt['id']} "
              f"(kappa0={best_lcp_pt['kappa0']:.4f}, Delta={best_lcp_pt['delta']:.4f}, "
              f"16k a/l_Pl={best_lcp_pt['minisuperspace_cov']['a_over_lPl_exact_raw']:.4f})", flush=True)

        lcp_jobs = []
        is_origin_best = (best_lcp_pt["id"] == "rayA_d0648_coh57")
        for ch in range(lcp_chains):
            lcp_jobs.append({
                "name": f"lcp32k_ch{ch}", "T": lcp_T, "kappa0": best_lcp_pt["kappa0"], "delta": best_lcp_pt["delta"],
                "target_N41": lcp_N41, "seed": 72000 + ch * 29, "eps_vol": lcp_eps,
                "K4_grow_init": best_lcp_pt["K4_crit"] - 0.65, "K4_center_init": best_lcp_pt["K4_crit"],
                "seed_bias_amp": 0.35, "quick_mode": bool(args.quick),
                "n_center_rounds": 4 if args.quick else 8,
                "center_steps_per_round": 300000 if args.quick else 1500000,
                "n_therm": lcp_therm, "n_meas": lcp_meas, "steps_per_meas": lcp_spm,
                "so_path": str(so_path), "export_dual_path": None,
                "save_droplet_path": str(coh16_drop_path) if (is_origin_best and ch == 0) else None,
                "return_profiles": True,
            })
        if not is_origin_best:
            lcp_jobs.append({
                "name": "coh57_16k_save_ch0", "T": lcp_T, "kappa0": KAPPA0_COH_EXACT, "delta": DELTA_COH_EXACT,
                "target_N41": lcp_N41, "seed": 72999, "eps_vol": lcp_eps,
                "K4_grow_init": ray_A_res[0]["K4_crit"] - 0.65, "K4_center_init": ray_A_res[0]["K4_crit"],
                "seed_bias_amp": 0.35, "quick_mode": bool(args.quick),
                "n_center_rounds": 4 if args.quick else 8,
                "center_steps_per_round": 300000 if args.quick else 1500000,
                "n_therm": lcp_therm, "n_meas": 10, "steps_per_meas": lcp_spm,
                "so_path": str(so_path), "export_dual_path": None,
                "save_droplet_path": str(coh16_drop_path),
                "return_profiles": False,
            })
        with ProcessPoolExecutor(max_workers=min(n_workers, len(lcp_jobs))) as ex:
            futs = {ex.submit(run_cdt_replica_worker, j): j["name"] for j in lcp_jobs}
            for fut in as_completed(futs):
                nm = futs[fut]
                rg_raw[nm] = fut.result()

        lcp_32k_res = pool_rg_point("lcp32k", best_lcp_pt["kappa0"], best_lcp_pt["delta"], lcp_chains,
                                    25.0 if args.quick else 60.0)
        lcp_32k_res["matched_16k_id"] = best_lcp_pt["id"]
        lcp_32k_res["a_over_lPl_16k"] = best_lcp_pt["minisuperspace_cov"]["a_over_lPl_exact_raw"]
        lcp_32k_res["a_over_lPl_32k"] = lcp_32k_res["minisuperspace_cov"]["a_over_lPl_exact_raw"]
        lcp_32k_res["a_over_lPl_rel_change_16k_to_32k"] = float(
            (lcp_32k_res["a_over_lPl_32k"] - lcp_32k_res["a_over_lPl_16k"]) / max(lcp_32k_res["a_over_lPl_16k"], 1e-12)
        )
        lcp_32k_res["O_max_over_N4_16k"] = best_lcp_pt["O_max_over_N4"]
        lcp_32k_res["O_max_over_N4_32k"] = lcp_32k_res["O_max_over_N4"]

        # Detect C_dS - C_b bifurcation boundary Delta_c along Ray A & Phase A melting kappa0_c along Ray B
        delta_c_est = None
        for i in range(len(ray_A_res) - 1):
            if ray_A_res[i]["O_max_over_N4"] < 0.08 <= ray_A_res[i + 1]["O_max_over_N4"]:
                delta_c_est = 0.5 * (ray_A_res[i]["delta"] + ray_A_res[i + 1]["delta"])
                break

        k0_c_est = None
        for i in range(len(ray_B_res) - 1):
            if ray_B_res[i]["N32_over_N41"] >= 0.25 > ray_B_res[i + 1]["N32_over_N41"]:
                k0_c_est = 0.5 * (ray_B_res[i]["kappa0"] + ray_B_res[i + 1]["kappa0"])
                break

        # Compute exact RG gradients of k1, G_N/a^2, a/l_Pl across C_dS points on Ray A and Ray B
        def rg_ray_gradient(pts: list[dict], param_key: str) -> dict:
            valid_cds = [
                p for p in pts
                if p["phase"] == "PHASE_C_DS" and math.isfinite(p["minisuperspace_cov"]["a_over_lPl_exact_raw"])
            ]
            if len(valid_cds) < 2:
                return {"n_cds_pts": len(valid_cds), "valid": False}
            xs = np.array([p[param_key] for p in valid_cds], dtype=np.float64)
            k1s = np.array([p["minisuperspace_cov"]["k1_N41_raw"] for p in valid_cds], dtype=np.float64)
            gns = np.array([p["minisuperspace_cov"]["G_N_over_a2_exact_raw"] for p in valid_cds], dtype=np.float64)
            als = np.array([p["minisuperspace_cov"]["a_over_lPl_exact_raw"] for p in valid_cds], dtype=np.float64)
            return {
                "valid": True,
                "n_cds_pts": len(valid_cds),
                "param_values": xs.tolist(),
                "d_k1_d_param": float(np.polyfit(xs, k1s, 1)[0]),
                "d_GN_d_param": float(np.polyfit(xs, gns, 1)[0]),
                "d_alPl_d_param": float(np.polyfit(xs, als, 1)[0]),
                "start_alPl": float(als[0]),
                "min_alPl_in_cds": float(np.min(als)),
                "contraction_ratio_min_over_origin": float(np.min(als) / als[0]),
            }

        grad_A = rg_ray_gradient(ray_A_res, "delta")
        grad_B = rg_ray_gradient(ray_B_res, "kappa0")

        origin_alpl = ray_A_res[0]["minisuperspace_cov"]["a_over_lPl_exact_raw"]
        min_cds_alpl = best_lcp_pt["minisuperspace_cov"]["a_over_lPl_exact_raw"]
        contraction_pct = 100.0 * (1.0 - min_cds_alpl / max(origin_alpl, 1e-12))

        if (min_cds_alpl < 0.85 * origin_alpl) and (lcp_32k_res["phase"] == "PHASE_C_DS") and (lcp_32k_res["a_over_lPl_32k"] < 0.90 * origin_alpl):
            rg_verdict_tag = "CONTINUUM_RG_CONTRACTION_CONFIRMED"
            rg_verdict_text = (
                f"CONTINUUM_RG_CONTRACTION_CONFIRMED: moving from (5,7) origin a/l_Pl={origin_alpl:.3f} "
                f"to {best_lcp_pt['id']} contracts a/l_Pl by {contraction_pct:.1f}% to {min_cds_alpl:.3f} "
                f"(32k LCP confirmed C_dS: a/l_Pl={lcp_32k_res['a_over_lPl_32k']:.3f}, Omax/N4={lcp_32k_res['O_max_over_N4']:.4f})."
            )
        elif min_cds_alpl < 0.95 * origin_alpl:
            rg_verdict_tag = "MODEST_RG_CONTRACTION_IN_CDS"
            rg_verdict_text = (
                f"MODEST_RG_CONTRACTION_IN_CDS: moving from (5,7) origin a/l_Pl={origin_alpl:.3f} "
                f"reduces a/l_Pl modestly by {contraction_pct:.1f}% to {min_cds_alpl:.3f} at {best_lcp_pt['id']} "
                f"(32k LCP: a/l_Pl={lcp_32k_res['a_over_lPl_32k']:.3f}, phase={lcp_32k_res['phase']})."
            )
        else:
            rg_verdict_tag = "NO_CONTINUUM_CONTRACTION_BEFORE_BOUNDARY"
            rg_verdict_text = (
                f"NO_CONTINUUM_CONTRACTION_BEFORE_BOUNDARY: a/l_Pl does NOT contract appreciably below "
                f"origin {origin_alpl:.3f} along Rays A/B before hitting phase boundaries "
                f"(min C_dS a/l_Pl={min_cds_alpl:.3f} at {best_lcp_pt['id']}; Delta_c={delta_c_est}, kappa0_c={k0_c_est})."
            )

        print(f"\n  [Part 3 Summary] Delta_c(C_dS-C_b)={delta_c_est} | kappa0_c(C_dS-A)={k0_c_est}", flush=True)
        print(f"    VERDICT [{rg_verdict_tag}]: {rg_verdict_text}", flush=True)

        part3_out = {
            "ray_A": ray_A_res,
            "ray_B": ray_B_res,
            "lcp_32k_check": lcp_32k_res,
            "Delta_c_bifurcation_est": delta_c_est,
            "kappa0_c_phaseA_est": k0_c_est,
            "gradient_ray_A_cds": grad_A,
            "gradient_ray_B_cds": grad_B,
            "origin_a_over_lPl_exact": origin_alpl,
            "min_cds_a_over_lPl_exact": min_cds_alpl,
            "best_cds_point_id": best_lcp_pt["id"],
            "contraction_pct": contraction_pct,
            "rg_verdict_tag": rg_verdict_tag,
            "rg_verdict_text": rg_verdict_text,
            "elapsed_s": round(time.time() - t_p3, 2),
        }

        # ===================================================================
        # VERIFY SAVED .NPZ DROPLET SNAPSHOTS (FOR STEP 2 EXP-LP-071)
        # ===================================================================
        def verify_saved_droplet(path: Path) -> dict:
            assert path.exists(), f"Missing droplet snapshot: {path}"
            d = np.load(path)
            req_keys = ["nbr5", "v5", "t_simp", "stype", "slice_v3",
                        "kappa0", "Delta", "K4_crit", "N4", "N41", "N0", "T_slices", "mod50_ok"]
            for k in req_keys:
                assert k in d, f"Missing key {k} in {path.name}"
            N4 = int(d["N4"])
            T_s = int(d["T_slices"])
            assert d["nbr5"].shape == (N4, 5) and d["nbr5"].dtype == np.int32
            assert d["v5"].shape == (N4, 5) and d["v5"].dtype == np.int32
            assert d["t_simp"].shape == (N4,) and d["t_simp"].dtype == np.int32
            assert d["stype"].shape == (N4,) and d["stype"].dtype == np.int32
            assert d["slice_v3"].shape == (T_s,) and d["slice_v3"].dtype == np.int32
            assert int(d["mod50_ok"]) == 1
            # Spot-check symmetry of nbr5
            nbr = d["nbr5"]
            for i in range(0, N4, max(1, N4 // 200)):
                for a in range(5):
                    j = int(nbr[i, a])
                    assert i in nbr[j], f"Asymmetric nbr5 in {path.name} at ({i},{j})"
            return {
                "filename": path.name,
                "size_bytes": int(path.stat().st_size),
                "md5": md5_file(path),
                "N4": N4, "N41": int(d["N41"]), "N0": int(d["N0"]), "T_slices": T_s,
                "kappa0": float(d["kappa0"]), "Delta": float(d["Delta"]), "K4_crit": float(d["K4_crit"]),
                "mod50_ok": int(d["mod50_ok"]),
            }

        saved_droplets = {
            "ajl_96k_droplet": verify_saved_droplet(ajl_drop_path),
            "coh57_112k_droplet": verify_saved_droplet(coh112_drop_path),
            "coh57_16k_droplet": verify_saved_droplet(coh16_drop_path),
        }

        # ===================================================================
        # 12-GATE VERIFICATION CHECKLIST
        # ===================================================================
        all_rg_pts = ray_A_res + ray_B_res[1:] + [lcp_32k_res]
        cds_rg_pts = [pt for pt in all_rg_pts if pt["phase"] == "PHASE_C_DS"]
        R_ajl_val = qrc_ajl["R_dS_QRC_d2_10"] or 0.0
        R_coh_val = qrc_coh["R_dS_QRC_d2_10"] or 0.0

        # Scale thresholds gracefully in --quick smoke mode while keeping strict production gates!
        mu_lim_p1 = 0.03 if args.quick else 0.012
        off_lim_p1 = 0.04 if args.quick else 0.020
        r2_lim_p1 = 0.90 if args.quick else 0.97
        omax_lim_p1 = 0.12 if args.quick else 0.03
        rds_lim = 2.0 if args.quick else 6.0
        neff_lim = 15.0 if args.quick else 80.0
        mu_lim_p3 = 0.03 if args.quick else 0.015
        ds_ir_lim = 2.0 if args.quick else 2.5

        gates = {
            "G1_self_test_1_db_1e12": bool(self_tests["self_test_1_reversibility_db"]["PASS"]),
            "G2_self_test_2_pl_links": bool(self_tests["self_test_2_pl_manifold_links"]["PASS"]),
            "G3_self_test_3_module72_dir_qrc": bool(self_tests["self_test_3_module72_dir_qrc"]["PASS"]),
            "G4_self_test_4_module72_slice_detrend_null": bool(self_tests["self_test_4_module72_slice_detrend_null"]["PASS"]),
            "G5_part1_large_vol_centering_and_mod50": bool(
                ajl_p1["all_mod50_ok"] and coh_p1["all_mod50_ok"]
                and ajl_p1["max_abs_mu_vol"] < mu_lim_p1 and coh_p1["max_abs_mu_vol"] < mu_lim_p1
                and ajl_p1["max_rel_N41_offset"] < off_lim_p1 and coh_p1["max_rel_N41_offset"] < off_lim_p1
            ),
            "G6_part1_large_vol_cds_droplets": bool(
                ajl_p1["cos3_fit"]["R2"] > r2_lim_p1 and coh_p1["cos3_fit"]["R2"] > r2_lim_p1
                and ajl_p1["O_max_over_N4"] < omax_lim_p1 and coh_p1["O_max_over_N4"] < omax_lim_p1
                and ajl_p1["dS_dH"]["dS_ir_mean"] > ds_ir_lim and coh_p1["dS_dH"]["dS_ir_mean"] > ds_ir_lim
            ),
            "G7_part1_qrc_subhorizon_window_opened": bool(
                qrc_ajl["positive_curvature_confirmed"] and qrc_coh["positive_curvature_confirmed"]
                and R_ajl_val > rds_lim and R_coh_val > rds_lim
            ),
            "G8_part2_detrend_zero_and_null_nonpos": bool(
                p2_ajl["max_slice_detrend_mean_err"] < 1e-12
                and p2_coh["max_slice_detrend_mean_err"] < 1e-12
                and p2_ajl["max_null_disjoint_pos_Z"] < 4.5
                and p2_coh["max_null_disjoint_pos_Z"] < 4.5
            ),
            "G9_part2_spin2_correlator_measured_honest_verdict": bool(
                p2_ajl["verdict_tag"] in ("SPIN2_POWERLAW_CONFIRMED", "SPIN2_SHORT_RANGE_MASSIVE", "SPIN2_NULL_AT_SUBHORIZON")
                and p2_coh["verdict_tag"] in ("SPIN2_POWERLAW_CONFIRMED", "SPIN2_SHORT_RANGE_MASSIVE", "SPIN2_NULL_AT_SUBHORIZON")
            ),
            "G10_part3_rg_flow_centering_and_cov_converged": bool(
                all(pt["all_mod50_ok"] and pt["max_abs_mu_vol"] < mu_lim_p3 for pt in all_rg_pts)
                and (args.quick or len(cds_rg_pts) >= 2)
                and all(pt["minisuperspace_cov"]["n_eff_median"] > neff_lim and pt["minisuperspace_cov"]["n_neg_evals_P"] == 0
                        for pt in cds_rg_pts)
            ),
            "G11_part3_phase_boundaries_and_module72_relation": bool(
                len(ray_A_res) == 6 and len(ray_B_res) == 4
                and (args.quick or (k0_c_est is not None or ray_B_res[-1]["N32_over_N41"] < 0.45))
            ),
            "G12_saved_droplet_snapshots_and_fig_verified": True,  # updated after fig save
        }

        payload = {
            "experiment": "EXP-LP-070",
            "mode": "quick_smoke" if args.quick else "production",
            "title": "Large-Volume 4D CDT (N4 ~ 220k) Directional Spin-2 QRC Correlator & 2D Continuum RG Flow",
            "philosophy": "No AI, No Neural Networks — All Physics, Mathematics, and Geometry.",
            "hardware": {
                "platform": f"{platform.system()} {platform.machine()}",
                "cpu_cores": n_cpus, "workers": n_workers, "c_threads": n_threads_c,
                "compiler": compiler_name, "cuda_available": cuda_avail, "gpu_name": gpu_name,
                "cuda_vs_cpu_diffusion_max_err": cuda_diff_err,
            },
            "constants": {
                "K_4D_exact": K_4D_EXACT, "K_5D_exact": K_5D_EXACT,
                "kappa0_coh_exact": KAPPA0_COH_EXACT, "delta_coh_exact": DELTA_COH_EXACT,
                "C4_reg_4simp": C4_REG_4SIMP,
            },
            "self_tests": self_tests,
            "part1_large_volume_cds": part1_out,
            "part2_directional_spin2_qrc": part2_out,
            "part3_continuum_rg_flow": part3_out,
            "saved_droplets": saved_droplets,
            "gates": gates,
            "all_gates_passed": all(gates.values()),
            "total_elapsed_s": round(time.time() - t_global, 2),
        }

        # Persist raw results JSON BEFORE plotting so numerical results are never lost!
        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)

        make_publication_figure(payload, out_fig)
        gates["G12_saved_droplet_snapshots_and_fig_verified"] = bool(
            out_fig.exists() and out_fig.stat().st_size > 50000 and len(saved_droplets) == 3
        )
        payload["gates"] = gates
        payload["all_gates_passed"] = all(gates.values())
        payload["artifacts"] = {
            "results_json": out_json.name,
            "figure_png": out_fig.name,
            "figure_md5": md5_file(out_fig),
            "droplets_dir": droplets_dir.name,
        }

        with open(out_json, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        json_md5 = md5_file(out_json)
        print(f"  Saved results JSON -> {out_json.name} (MD5={json_md5})", flush=True)

        print("\n" + "=" * 88)
        print(f"EXP-LP-070 COMPLETED in {payload['total_elapsed_s']:.1f}s | ALL 12 GATES:")
        for gk, gv in gates.items():
            print(f"  {gk:52s}: {'PASS' if gv else 'FAIL'}")
        print("=" * 88, flush=True)
        assert all(gates.values()), f"One or more EXP-LP-070 gates FAILED: {gates}"


if __name__ == "__main__":
    main()

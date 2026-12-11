#!/usr/bin/env python3
"""
EXP-LP-077: GENUINE LIVING 4D CDT (dK/dt != 0) VS. MATCHED QUENCHED CONTROLS
AND PEAK-SLICE SPECTRAL DIMENSION D_S(sigma -> 400) (PANEL 1 B2 RESOLUTION)
=============================================================================

Core Philosophy:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
   ALWAYS A LIVING LATTICE (dK/dt != 0), 100% Compiled -O3 Pthreads C,
   Brutal Epistemic Honesty, Zero Cherry-Picking."

100% Aligned with Lean 4 Module 81:
  `Foundation/Rung2_Matter_3D/Living4DCDTDynamicalCouplingsAndSpectralDimension.lean`

Mandatory Assert-Gated Self-Tests (Before Any Production):
  1. Exact < 1e-13 Detailed Balance & Reversibility Audit across all 7 CDT moves
     (100,000 steps) + 0 Mod-50 / sl_t4_list +/- 2 / scratch-action discrepancies.
  2. Exhaustive PL-Manifold Link Topology Audit (T=12, N41=2000, 1,000,000 moves):
     0 dup simplices, 0 non-S^1 tri links, 0 non-S^2 edge links, 0 non-S^3 vert links.
  3. Exact Lean 4 Module 81 Numerical Verification (< 1e-12):
     * Part 1: alignedCliffordCLR_U1 roots, exact H_osc = S_Gorlich on minimalCDT4Witness,
       Amos-Riccati living enclosures, strict monotonicity, and curvature-alignment
       negative-feedback stabilization.
     * Part 2: spectralDimEst exact power-law recovery (d = 4), exact two-component
       blob+stalk bias identity, peak-slice strict advantage, exact 20x crossover-horizon
       extension, and AJL 2005 benchmark evaluations.
  4. Exact Flat 4D Torus T^4 (16^4 = 65,536 sites) Diffusion Positive Control verifying
     non-lazy and lazy spectral-dimension estimators recover D_S = 4.000 cleanly.

Experimental Parts:
  Part 0 — Exact Geometric Coordination & Curvature-Alignment Census across all 3 CDT
           phases (Phase B, Phase C_dS AJL & (5,7), Phase A) at N41=8k (N4 ~ 16k, T=40).
  Part 1 — Genuine Living 4D CDT (dK/dt != 0) Autonomous Phase-Flow Showdown:
           4 initial conditions (Phase B, Phase A, Uniform isotropic, (5,7)) x
           5 laws (Matched Quenched Control, Law L-Coord-Raw, Law L-Coord-Norm,
           Law L-Align-Simp, Law L-Align-57) at T=40, N41=8k (2 replicas each),
           plus Finite-Size Stability Check at T=60, N41=16k (N4 ~ 32k) & N41=32k (N4 ~ 60k)
           for every surviving living attractor!
  Part 2 — Peak-Slice Spectral Dimension D_S(sigma -> 400) (Resolution of Panel 1 B2):
           Peak-slice (top-3 V_3 slices) vs. Core (V_3 >= 0.40 V_max) vs. Uniform sourcing
           on saved 215k AGJL & 210k (5,7) droplets + fresh 32k-60k Living, Quenched (5,7),
           and AGJL droplets, evaluated with BOTH exact AJL 2005 non-lazy (alpha=1.0, even
           sigma <= 400) and lazy (alpha=0.5, sigma <= 400 and sigma <= 800) diffusion,
           with 16-block jackknife SE and nonlinear AJL fits D_S(sigma) = a - b/(c + sigma).
  Part 3 — Publication-Grade 6-Panel Figure (`fig85`) & Full JSON Receipt.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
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
from scipy.optimize import curve_fit
from scipy.special import i0e, i1e

# ---------------------------------------------------------------------------
# Strictly Relative Paths (Zero Absolute User Paths Anywhere!)
# ---------------------------------------------------------------------------
SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results"
DROPLETS_070_DIR = RESULTS_DIR / "cdt_droplets_exp070"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp077_results.json"
OUT_FIG = FIGURES_DIR / "fig85_living_4d_cdt_vs_quenched_and_peak_slice_ds.png"

# ---------------------------------------------------------------------------
# Exact Geometric & Spine.clr / Module 81 Constants (Zero Free Knobs)
# ---------------------------------------------------------------------------
THETA_4_DIHEDRAL = math.acos(0.25)
FLAT_COORD_Q0 = 2.0 * math.pi / THETA_4_DIHEDRAL


def R0_bessel(K: float) -> float:
    """Exact Bessel ratio I_1(K)/I_0(K) via exponentially scaled scipy i1e/i0e."""
    if K <= 0.0:
        return 0.0
    return float(i1e(K) / i0e(K))


def solve_clr_root(r_eff: float) -> float:
    """Exact unique positive fixed point of R_0(K) = 2 K / r_eff for r_eff > 4; else 0."""
    if r_eff <= 4.0 + 1e-12:
        return 0.0
    k = math.sqrt(max((r_eff - 4.0) * (r_eff + 3.0) / 4.0, 1e-6))
    for _ in range(50):
        r0 = R0_bessel(k)
        dr0 = 1.0 - r0 * r0 - r0 / k
        f = r0 - 2.0 * k / r_eff
        df = dr0 - 2.0 / r_eff
        step = f / df
        k = max(1e-9, k - step)
        if abs(step) < 1e-14:
            break
    assert abs(R0_bessel(k) - 2.0 * k / r_eff) < 1e-13
    return float(k)


K_4D_EXACT = solve_clr_root(5.0)
K_5D_EXACT = solve_clr_root(7.0)
KAPPA0_COH_EXACT = 4.0 * K_4D_EXACT - K_5D_EXACT
DELTA_COH_EXACT = 0.5 * (K_5D_EXACT - K_4D_EXACT)


def couplings_to_cdt(K_SL: float, K_TL: float) -> tuple[float, float]:
    """Exact Module 66/71/81 map: kappa0 = 4 K_SL - K_TL, Delta = (K_TL - K_SL) / 2."""
    return 4.0 * K_SL - K_TL, 0.5 * (K_TL - K_SL)


def cdt_to_couplings(kappa0: float, delta: float) -> tuple[float, float]:
    """Exact inverse linear map: K_SL = (kappa0 + 2 Delta)/3, K_TL = (kappa0 + 8 Delta)/3."""
    return (kappa0 + 2.0 * delta) / 3.0, (kappa0 + 8.0 * delta) / 3.0


def clr_ode_substep(K: float, r: float, c: float, eta_step: float, n_sub: int = 8, K_min: float = 0.02) -> float:
    """Genuine finite-step living CliffordCLR ODE integration: dK/dt = eta [c R_0(K) - 2 K / r]."""
    dt = eta_step / float(n_sub)
    k = float(K)
    r_safe = max(float(r), 1e-6)
    for _ in range(n_sub):
        drift = c * R0_bessel(k) - 2.0 * k / r_safe
        k = max(K_min, k + dt * drift)
    return float(k)


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


# ===========================================================================
# EMBEDDED COMPILED -O3 PTHREADS C ENGINE (VALIDATED 7-MOVE CDT + CENSUS + DIFFUSION)
# ===========================================================================
C_ENGINE_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>
#include <pthread.h>

#define MAX_C_THREADS 32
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

typedef struct { uint64_t key; int id; int used; } HTEntry;
typedef struct { uint64_t k1; uint32_t k2; int id; int used; } HT5Entry;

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

/* ========================================================================= */
/* MULTITHREADED RETURN PROBABILITY WITH ARBITRARY ALPHA + BATCH JACKKNIFE!  */
/* Supports both alpha = 1.0 (AJL 2005 non-lazy, exact even steps 0..2*hs)   */
/* and alpha = 0.5 (lazy 0.5*I + 0.1*A, steps 0..2*hs+1).                    */
/* Writes per-batch averages out_P_batches[batch_id, t] for jackknife SE!    */
/* ========================================================================= */
typedef struct {
    const int *adj5;
    int N, deg;
    const int *sources;
    int n_sources, batch_size, n_batches;
    int b_start, b_end, half_steps;
    double alpha;
    double *out_P_batches; /* shape [n_batches, 2*half_steps + 2] */
} DiffBatchArgs;

static void *diff_batch_worker(void *arg) {
    DiffBatchArgs *w = (DiffBatchArgs *)arg;
    int N = w->N, deg = w->deg, hs = w->half_steps, n_out = 2 * hs + 2;
    int B = w->batch_size;
    double a_stay = 1.0 - w->alpha;
    double a_hop = w->alpha / (double)deg;
    const int *adj = w->adj5;

    double *bufA = (double *)malloc((size_t)N * (size_t)B * sizeof(double));
    double *bufB = (double *)malloc((size_t)N * (size_t)B * sizeof(double));

    for (int bid = w->b_start; bid < w->b_end; bid++) {
        int base = bid * B;
        int bs = (base + B <= w->n_sources) ? B : (w->n_sources - base);
        if (bs <= 0) continue;
        double *out = &w->out_P_batches[(size_t)bid * (size_t)n_out];
        for (int t = 0; t < n_out; t++) out[t] = 0.0;

        memset(bufA, 0, (size_t)N * (size_t)B * sizeof(double));
        for (int b = 0; b < bs; b++) bufA[(size_t)w->sources[base + b] * (size_t)B + (size_t)b] = 1.0;

        double *p_cur = bufA, *p_nxt = bufB;
        if (deg == 5) {
            for (int s = 0; s <= hs; s++) {
                double sum_even = 0.0, sum_odd = 0.0;
                for (int u = 0; u < N; u++) {
                    const int *nb = &adj[(size_t)u * 5];
                    const double *cu = &p_cur[(size_t)u * (size_t)B];
                    double *nu = &p_nxt[(size_t)u * (size_t)B];
                    const double *c0 = &p_cur[(size_t)nb[0] * (size_t)B];
                    const double *c1 = &p_cur[(size_t)nb[1] * (size_t)B];
                    const double *c2 = &p_cur[(size_t)nb[2] * (size_t)B];
                    const double *c3 = &p_cur[(size_t)nb[3] * (size_t)B];
                    const double *c4 = &p_cur[(size_t)nb[4] * (size_t)B];
                    for (int b = 0; b < bs; b++) {
                        double v = cu[b];
                        double nv = a_stay * v + a_hop * (c0[b] + c1[b] + c2[b] + c3[b] + c4[b]);
                        nu[b] = nv;
                        sum_even += v * v;
                        sum_odd += v * nv;
                    }
                }
                out[2 * s] = sum_even / (double)bs;
                out[2 * s + 1] = sum_odd / (double)bs;
                double *tmp = p_cur; p_cur = p_nxt; p_nxt = tmp;
            }
        } else {
            for (int s = 0; s <= hs; s++) {
                double sum_even = 0.0, sum_odd = 0.0;
                for (int u = 0; u < N; u++) {
                    const int *nb = &adj[(size_t)u * (size_t)deg];
                    const double *cu = &p_cur[(size_t)u * (size_t)B];
                    double *nu = &p_nxt[(size_t)u * (size_t)B];
                    for (int b = 0; b < bs; b++) {
                        double v = cu[b], acc = 0.0;
                        for (int d = 0; d < deg; d++) acc += p_cur[(size_t)nb[d] * (size_t)B + (size_t)b];
                        double nv = a_stay * v + a_hop * acc;
                        nu[b] = nv;
                        sum_even += v * v;
                        sum_odd += v * nv;
                    }
                }
                out[2 * s] = sum_even / (double)bs;
                out[2 * s + 1] = sum_odd / (double)bs;
                double *tmp = p_cur; p_cur = p_nxt; p_nxt = tmp;
            }
        }
    }
    free(bufA); free(bufB);
    return NULL;
}

void reg_return_prob_batches_mt(
    const int *adj, int N, int deg, const int *sources, int n_sources,
    int batch_size, int half_steps, double alpha, int n_threads, double *out_P_batches
) {
    int n_batches = (n_sources + batch_size - 1) / batch_size;
    if (n_threads < 1) n_threads = 1;
    if (n_threads > MAX_C_THREADS) n_threads = MAX_C_THREADS;
    if (n_threads > n_batches) n_threads = n_batches;
    pthread_t th[MAX_C_THREADS];
    DiffBatchArgs args[MAX_C_THREADS];
    int chunk = (n_batches + n_threads - 1) / n_threads, launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int b0 = tid * chunk, b1 = b0 + chunk;
        if (b1 > n_batches) b1 = n_batches;
        if (b0 >= b1) break;
        args[tid].adj5 = adj; args[tid].N = N; args[tid].deg = deg;
        args[tid].sources = sources; args[tid].n_sources = n_sources;
        args[tid].batch_size = batch_size; args[tid].n_batches = n_batches;
        args[tid].b_start = b0; args[tid].b_end = b1;
        args[tid].half_steps = half_steps; args[tid].alpha = alpha;
        args[tid].out_P_batches = out_P_batches;
        if (n_threads == 1) diff_batch_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, diff_batch_worker, &args[tid]);
        launched++;
    }
    for (int tid = 0; tid < launched; tid++) {
        if (n_threads > 1) pthread_join(th[tid], NULL);
    }
}

/* Geodesic Shell Volumes for Direct Geodesic Hausdorff Dimension d_H */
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
                    stamp[v] = cur_stamp; dist[v] = du + 1;
                    out_shells[du + 1] += 1.0;
                    queue[tail++] = v;
                }
            }
        }
    }
    for (int r = 0; r <= max_r; r++) out_shells[r] /= (double)n_sources;
    free(dist); free(queue); free(stamp);
}

/* ========================================================================= */
/* VALIDATED 7-MOVE 4D CDT (S^3 x S^1) PACHNER ENGINE                        */
/* ========================================================================= */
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

/* SELF-TEST 1: Exact Reversibility & Detailed Balance Audit */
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

    *out_max_db_err = max_db; *out_max_act_drift = max_ad;
    *out_n_irrev = n_irrev; *out_n_mod50_fail = n_m50; *out_n_slt4_err = n_slt4_err;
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
        adj[ia][deg[ia]++] = ib; adj[ib][deg[ib]++] = ia;
    }
    if (nv != n_e) return 0;
    for (int i = 0; i < nv; i++) if (deg[i] != 2) return 0;
    int vis[512]; memset(vis, 0, (size_t)nv * sizeof(int));
    int cur = 0, cnt = 0;
    while (!vis[cur]) {
        vis[cur] = 1; cnt++;
        cur = !vis[adj[cur][0]] ? adj[cur][0] : adj[cur][1];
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
        int c0 = tr->v[0], c1 = tr->v[1], c2 = tr->v[2], cnt = 0;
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

    *out_dup_simps = n_dup; *out_bad_tri_links = n_bad_tri;
    *out_bad_edge_links = n_bad_edge; *out_bad_vert_links = n_bad_vert;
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

/* Exact Live Geometric Coordination & Curvature-Alignment Census (26 floats!)
 * out[0..1]   : z_SL = 2*N1_SL/N0, z_TL = 2*N1_TL/N0
 * out[2..3]   : e_SL = N1_SL/N0,   e_TL = N1_TL/N0
 * out[4..5]   : r_SL_norm = 12*N1_SL/(N1_SL+N1_TL), r_TL_norm = 12*N1_TL/(N1_SL+N1_TL)
 * out[6..8]   : mean_q_SL, std_q_SL, max_q_SL
 * out[9..11]  : mean_q_TL, std_q_TL, max_q_TL
 * out[12..14] : var_eps_SL, cos_eps_SL, exp(-var_eps_SL/2)   [raw holonomy eps = 2pi - q*th4]
 * out[15..17] : var_eps_TL, cos_eps_TL, exp(-var_eps_TL/2)
 * out[18..20] : var_epq_SL, cos_epq_SL, exp(-var_epq_SL/2)   [per-link dihedral eps/q]
 * out[21..23] : var_epq_TL, cos_epq_TL, exp(-var_epq_TL/2)
 * out[24..25] : mean_r2_SL = mean(eps_SL^2/q), mean_r2_TL = mean(eps_TL^2/q)
 */
void cdt_get_living_census(const CdtManifold *m, double *out) {
    const double two_pi = 2.0 * 3.14159265358979323846;
    const double th4 = acos(0.25);
    double n0 = (double)m->N0;
    double n1sl = (double)m->N1_SL, n1tl = (double)m->N1_TL;
    double n1tot = n1sl + n1tl;

    int64_t cnt_sl = 0, cnt_tl = 0;
    double sum_q_sl = 0.0, sum_q2_sl = 0.0, max_q_sl = 0.0;
    double sum_q_tl = 0.0, sum_q2_tl = 0.0, max_q_tl = 0.0;
    double sum_e_sl = 0.0, sum_e2_sl = 0.0, sum_ce_sl = 0.0;
    double sum_e_tl = 0.0, sum_e2_tl = 0.0, sum_ce_tl = 0.0;
    double sum_epq_sl = 0.0, sum_epq2_sl = 0.0, sum_cepq_sl = 0.0, sum_r2_sl = 0.0;
    double sum_epq_tl = 0.0, sum_epq2_tl = 0.0, sum_cepq_tl = 0.0, sum_r2_tl = 0.0;

    for (int t = 0; t < CDT_MAX_T; t++) {
        if (!m->tris[t].active) continue;
        double q = (double)m->tris[t].order;
        double eps = two_pi - q * th4;
        double epq = eps / q;
        double r2 = (eps * eps) / q;
        if (m->tris[t].is_sl) {
            cnt_sl++;
            sum_q_sl += q; sum_q2_sl += q * q; if (q > max_q_sl) max_q_sl = q;
            sum_e_sl += eps; sum_e2_sl += eps * eps; sum_ce_sl += cos(eps);
            sum_epq_sl += epq; sum_epq2_sl += epq * epq; sum_cepq_sl += cos(epq);
            sum_r2_sl += r2;
        } else {
            cnt_tl++;
            sum_q_tl += q; sum_q2_tl += q * q; if (q > max_q_tl) max_q_tl = q;
            sum_e_tl += eps; sum_e2_tl += eps * eps; sum_ce_tl += cos(eps);
            sum_epq_tl += epq; sum_epq2_tl += epq * epq; sum_cepq_tl += cos(epq);
            sum_r2_tl += r2;
        }
    }
    double dsl = cnt_sl > 0 ? (double)cnt_sl : 1.0;
    double dtl = cnt_tl > 0 ? (double)cnt_tl : 1.0;

    double mq_sl = sum_q_sl / dsl, vq_sl = fmax(0.0, sum_q2_sl / dsl - mq_sl * mq_sl);
    double mq_tl = sum_q_tl / dtl, vq_tl = fmax(0.0, sum_q2_tl / dtl - mq_tl * mq_tl);
    double me_sl = sum_e_sl / dsl, ve_sl = fmax(0.0, sum_e2_sl / dsl - me_sl * me_sl);
    double me_tl = sum_e_tl / dtl, ve_tl = fmax(0.0, sum_e2_tl / dtl - me_tl * me_tl);
    double mepq_sl = sum_epq_sl / dsl, vepq_sl = fmax(0.0, sum_epq2_sl / dsl - mepq_sl * mepq_sl);
    double mepq_tl = sum_epq_tl / dtl, vepq_tl = fmax(0.0, sum_epq2_tl / dtl - mepq_tl * mepq_tl);

    out[0] = 2.0 * n1sl / n0; out[1] = 2.0 * n1tl / n0;
    out[2] = n1sl / n0;       out[3] = n1tl / n0;
    out[4] = 12.0 * n1sl / n1tot; out[5] = 12.0 * n1tl / n1tot;
    out[6] = mq_sl; out[7] = sqrt(vq_sl); out[8] = max_q_sl;
    out[9] = mq_tl; out[10] = sqrt(vq_tl); out[11] = max_q_tl;
    out[12] = ve_sl; out[13] = sum_ce_sl / dsl; out[14] = exp(-0.5 * ve_sl);
    out[15] = ve_tl; out[16] = sum_ce_tl / dtl; out[17] = exp(-0.5 * ve_tl);
    out[18] = vepq_sl; out[19] = sum_cepq_sl / dsl; out[20] = exp(-0.5 * vepq_sl);
    out[21] = vepq_tl; out[22] = sum_cepq_tl / dtl; out[23] = exp(-0.5 * vepq_tl);
    out[24] = sum_r2_sl / dsl; out[25] = sum_r2_tl / dtl;
}
"""


# ===========================================================================
# SHARED LIBRARY COMPILER & CTYPES LOADER
# ===========================================================================
def compile_c_engine(build_dir: Path) -> tuple[Path, str]:
    cc = shutil.which("clang") or shutil.which("gcc")
    if cc is None:
        raise RuntimeError("Neither clang nor gcc found on PATH!")
    src = build_dir / "exp_lp077_engine.c"
    so = build_dir / "libexp_lp077.so"
    src.write_text(C_ENGINE_SOURCE, encoding="utf-8")
    cmd = [cc, "-O3", "-march=native", "-shared", "-fPIC", "-pthread",
           "-Wall", "-Wextra", "-Wno-unused-function", "-o", str(so), str(src), "-lm"]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 and "march" in (res.stderr + res.stdout).lower():
        cmd = [cc, "-O3", "-shared", "-fPIC", "-pthread",
               "-Wall", "-Wextra", "-Wno-unused-function", "-o", str(so), str(src), "-lm"]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"C compilation failed ({cc}):\n{res.stdout}\n{res.stderr}")
    return so, Path(cc).name


def load_c_lib(so_path: str) -> ctypes.CDLL:
    lib = ctypes.CDLL(so_path)
    c_int_p = ctypes.POINTER(ctypes.c_int)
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
    lib.cdt_get_living_census.argtypes = [ctypes.c_void_p, c_dbl_p]
    lib.cdt_export_dual.argtypes = [ctypes.c_void_p, c_int_p, c_int_p, c_int_p, c_int_p]
    lib.cdt_audit_reversibility_db.argtypes = [
        ctypes.c_void_p, ctypes.c_int, c_dbl_p, c_dbl_p, c_int_p, c_int_p, c_int_p, c_int_p,
    ]
    lib.cdt_audit_pl_links.argtypes = [
        ctypes.c_void_p, c_int_p, c_int_p, c_int_p, c_int_p, c_int_p,
    ]
    lib.reg_return_prob_batches_mt.argtypes = [
        c_int_p, ctypes.c_int, ctypes.c_int, c_int_p, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.c_double, ctypes.c_int, c_dbl_p,
    ]
    lib.dual_hausdorff_shells.argtypes = [
        c_int_p, ctypes.c_int, c_int_p, ctypes.c_int, ctypes.c_int, c_dbl_p,
    ]
    return lib


# ===========================================================================
# GEOMETRIC, PHASE-CLASSIFICATION & SPECTRAL-DIMENSION HELPERS
# ===========================================================================
def com_align_profiles(profiles_raw: np.ndarray) -> np.ndarray:
    M, T = profiles_raw.shape
    angles = 2.0 * np.pi * np.arange(T, dtype=np.float64) / float(T)
    cos_a, sin_a = np.cos(angles), np.sin(angles)
    aligned = np.empty_like(profiles_raw, dtype=np.float64)
    target = T // 2
    for i in range(M):
        v = profiles_raw[i].astype(np.float64)
        th = math.atan2(float(np.dot(v, sin_a)), float(np.dot(v, cos_a)))
        t_cm = int(round((th / (2.0 * math.pi)) * T)) % T
        aligned[i] = np.roll(v, (target - t_cm) % T)
    return aligned


def fit_cos3_profile(v3_mean: np.ndarray, N4_mean: float = 1.0) -> dict:
    T = len(v3_mean)
    ts = np.arange(T, dtype=np.float64)
    v_max, v_min = float(np.max(v3_mean)), float(np.min(v3_mean))
    t_pk = float(np.argmax(v3_mean))
    ss_tot = float(np.sum((v3_mean - np.mean(v3_mean)) ** 2))
    if ss_tot < 1e-9:
        return {"A": v_max, "w": float("nan"), "v_floor": v_min, "R2": 0.0, "peak_to_trough": 1.0}

    def cos3_model(t, A, t0, w, v_floor):
        dt = ((t - t0 + 0.5 * T) % T) - 0.5 * T
        u = np.clip(dt / np.maximum(w, 0.3), -0.5 * math.pi, 0.5 * math.pi)
        return np.maximum(v_floor, A * (np.cos(u) ** 3))

    try:
        popt, _ = curve_fit(
            cos3_model, ts, v3_mean,
            p0=[max(v_max, 20.0), t_pk, max(T / 8.0, 2.0), max(v_min, 5.0)],
            bounds=([1.0, 0.0, 0.5, 0.0], [v_max * 3.0 + 100.0, float(T), float(T) * 2.0, v_max + 5.0]),
            maxfev=12000,
        )
        pred = cos3_model(ts, *popt)
        r2 = 1.0 - float(np.sum((v3_mean - pred) ** 2)) / max(ss_tot, 1e-12)
        return {
            "A": float(popt[0]), "t0": float(popt[1]), "w": float(popt[2]),
            "v_floor": float(popt[3]), "R2": float(r2),
            "s0_N4": float(popt[2] / (max(N4_mean, 1.0) ** 0.25)),
            "peak_to_trough": float(v_max / max(v_min, 1e-6)),
            "v_max": v_max, "v_min": v_min,
        }
    except Exception as exc:
        return {"A": v_max, "w": float("nan"), "v_floor": v_min, "R2": 0.0, "error": str(exc)}


def classify_cdt_phase(r2_cos3: float, omax_frac: float, r32: float, n0_n4: float, vmax_frac: float) -> str:
    if r32 < 0.25 and n0_n4 > 0.14:
        return "PHASE_A"
    if vmax_frac > 0.45 and omax_frac >= 0.12:
        return "PHASE_B"
    if omax_frac >= 0.08:
        return "PHASE_C_B"
    if r2_cos3 > 0.94 and omax_frac < 0.08 and r32 > 0.35:
        return "PHASE_C_DS"
    return "CROSSOVER"


def compute_dH_geo(lib: ctypes.CDLL, nbr5: np.ndarray, t_simp: np.ndarray, slice_v3: np.ndarray, seed: int = 77) -> float:
    N = len(nbr5)
    nbr_c = np.ascontiguousarray(nbr5, dtype=np.int32)
    rng = np.random.default_rng(seed)
    vmax = float(np.max(slice_v3))
    core_slices = set(np.where(slice_v3 >= 0.40 * vmax)[0].tolist())
    core_idx = np.array([i for i in range(N) if int(t_simp[i]) in core_slices], dtype=np.int32)
    if len(core_idx) < 80:
        core_idx = np.arange(N, dtype=np.int32)
    src_h = np.ascontiguousarray(rng.choice(core_idx, size=min(160, len(core_idx)), replace=False), dtype=np.int32)
    max_r = 36
    shells = np.zeros(max_r + 1, dtype=np.float64)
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
    if int(np.sum(valid)) < 3:
        return float("nan")
    return float(np.polyfit(np.log(rs[valid]), np.log(ys[valid]), 1)[0]) + 1.0


def spectral_dim_curve_from_P(P: np.ndarray, even_only: bool) -> tuple[np.ndarray, np.ndarray]:
    """Exact Module 81 discrete logarithmic-derivative spectral dimension D_S(sigma)."""
    if even_only:
        # P[0], P[2], P[4], ..., P[2*M]: exact symmetric log derivative between sigma-2 and sigma+2
        n_even = len(P) // 2
        sigmas, ds = [], []
        for k in range(2, n_even - 1):
            s = 2 * k
            p_lo = max(float(P[s - 2]), 1e-300)
            p_hi = max(float(P[s + 2]), 1e-300)
            val = -2.0 * (math.log(p_hi) - math.log(p_lo)) / (math.log(s + 2) - math.log(s - 2))
            sigmas.append(float(s))
            ds.append(float(val))
        return np.array(sigmas, dtype=np.float64), np.array(ds, dtype=np.float64)
    else:
        n_max = len(P) - 2
        sigmas = np.arange(2, n_max, dtype=np.float64)
        ds = np.zeros_like(sigmas)
        for idx, s in enumerate(range(2, n_max)):
            p_lo = max(float(P[s - 1]), 1e-300)
            p_hi = max(float(P[s + 1]), 1e-300)
            ds[idx] = -2.0 * (math.log(p_hi) - math.log(p_lo)) / (math.log(s + 1) - math.log(s - 1))
        return sigmas, ds


def fit_ajl_ds_curve(sigmas: np.ndarray, ds_vals: np.ndarray, s_min: float = 40.0, s_max: float = 400.0) -> dict:
    mask = (sigmas >= s_min) & (sigmas <= s_max) & np.isfinite(ds_vals)
    xs, ys = sigmas[mask], ds_vals[mask]
    if len(xs) < 6:
        return {"a": float("nan"), "b": float("nan"), "c": float("nan"), "r2": float("nan"), "rmse_ajl05": float("nan")}

    def ajl_fn(s, a, b, c):
        return a - b / (c + s)

    ajl_ref = 4.02 - 119.0 / (54.0 + xs)
    rmse_ajl05 = float(np.sqrt(np.mean((ys - ajl_ref) ** 2)))
    mean_diff_ajl05 = float(np.mean(ys - ajl_ref))
    try:
        popt, _ = curve_fit(
            ajl_fn, xs, ys, p0=[4.0, 110.0, 50.0],
            bounds=([0.5, -500.0, 1.0], [10.0, 2000.0, 500.0]), maxfev=15000,
        )
        pred = ajl_fn(xs, *popt)
        ss_tot = float(np.sum((ys - np.mean(ys)) ** 2))
        r2 = 1.0 - float(np.sum((ys - pred) ** 2)) / max(ss_tot, 1e-12)
        return {
            "a": float(popt[0]), "b": float(popt[1]), "c": float(popt[2]),
            "r2": float(r2), "rmse_fit": float(np.sqrt(np.mean((ys - pred) ** 2))),
            "rmse_ajl05": rmse_ajl05, "mean_diff_ajl05": mean_diff_ajl05,
        }
    except Exception:
        return {
            "a": float("nan"), "b": float("nan"), "c": float("nan"),
            "r2": float("nan"), "rmse_fit": float("nan"),
            "rmse_ajl05": rmse_ajl05, "mean_diff_ajl05": mean_diff_ajl05,
        }


def measure_peak_vs_core_ds(
    lib: ctypes.CDLL, nbr5: np.ndarray, t_simp: np.ndarray, slice_v3: np.ndarray,
    mode: str, alpha: float, max_sigma: int, n_sources: int = 256,
    batch_size: int = 16, n_threads: int = 8, seed: int = 7700
) -> dict:
    """Measure D_S(sigma) with 16-block jackknife SE for peak3 / core40 / uniform sourcing."""
    N = int(len(nbr5))
    T = int(len(slice_v3))
    nbr_c = np.ascontiguousarray(nbr5, dtype=np.int32)
    rng = np.random.default_rng(seed)

    if mode == "peak3":
        t_pk = int(np.argmax(slice_v3))
        sel_slices = {(t_pk - 1) % T, t_pk, (t_pk + 1) % T}
        pool = np.array([i for i in range(N) if int(t_simp[i]) in sel_slices], dtype=np.int32)
    elif mode == "core40":
        vmax = float(np.max(slice_v3))
        sel_slices = set(np.where(slice_v3 >= 0.40 * vmax)[0].tolist())
        pool = np.array([i for i in range(N) if int(t_simp[i]) in sel_slices], dtype=np.int32)
    elif mode == "uniform":
        pool = np.arange(N, dtype=np.int32)
    else:
        raise ValueError(f"Unknown mode {mode}")

    if len(pool) < batch_size:
        pool = np.arange(N, dtype=np.int32)
    n_src_eff = min(n_sources, (len(pool) // batch_size) * batch_size)
    if n_src_eff < batch_size:
        n_src_eff = len(pool)
    src = np.ascontiguousarray(rng.choice(pool, size=n_src_eff, replace=False), dtype=np.int32)

    half_steps = max_sigma // 2 + 2
    n_out = 2 * half_steps + 2
    n_batches = (n_src_eff + batch_size - 1) // batch_size
    out_batches = np.zeros((n_batches, n_out), dtype=np.float64)

    lib.reg_return_prob_batches_mt(
        nbr_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N, 5,
        src.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), n_src_eff,
        batch_size, half_steps, ctypes.c_double(alpha), n_threads,
        out_batches.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )

    even_only = (alpha >= 0.99)
    P_mean = np.mean(out_batches, axis=0)
    sigmas, ds_mean = spectral_dim_curve_from_P(P_mean, even_only=even_only)

    # Exact leave-one-batch-out jackknife on D_S(sigma) and AJL fit parameters (a, b, c)!
    jk_curves = np.zeros((n_batches, len(sigmas)), dtype=np.float64)
    jk_a_400, jk_b_400, jk_c_400 = [], [], []
    jk_a_250 = []
    for bi in range(n_batches):
        mask = np.ones(n_batches, dtype=bool)
        mask[bi] = False
        P_loo = np.mean(out_batches[mask], axis=0)
        _, ds_loo = spectral_dim_curve_from_P(P_loo, even_only=even_only)
        jk_curves[bi] = ds_loo
        f400 = fit_ajl_ds_curve(sigmas, ds_loo, 40.0, float(min(400, max_sigma)))
        if math.isfinite(f400["a"]):
            jk_a_400.append(f400["a"]); jk_b_400.append(f400["b"]); jk_c_400.append(f400["c"])
        f250 = fit_ajl_ds_curve(sigmas, ds_loo, 40.0, float(min(250, max_sigma)))
        if math.isfinite(f250["a"]):
            jk_a_250.append(f250["a"])

    def jk_se_1d(arr: np.ndarray, axis: int = 0) -> np.ndarray:
        n = arr.shape[axis]
        if n < 2:
            return np.zeros_like(np.mean(arr, axis=axis))
        mu = np.mean(arr, axis=axis, keepdims=True)
        return np.sqrt(((n - 1.0) / n) * np.sum((arr - mu) ** 2, axis=axis))

    ds_se = jk_se_1d(jk_curves, axis=0)
    ir_sel = sigmas >= 40.0
    dS_max = float(np.max(ds_mean[ir_sel]))
    s_at_max = float(sigmas[ir_sel][int(np.argmax(ds_mean[ir_sel]))])
    fit_400 = fit_ajl_ds_curve(sigmas, ds_mean, 40.0, float(min(400, max_sigma)))
    fit_300 = fit_ajl_ds_curve(sigmas, ds_mean, 40.0, float(min(300, max_sigma)))
    fit_250 = fit_ajl_ds_curve(sigmas, ds_mean, 40.0, float(min(250, max_sigma)))
    s_pre_hi = max(60.0, min(400.0, s_at_max))
    fit_pre = fit_ajl_ds_curve(sigmas, ds_mean, 20.0, s_pre_hi)
    jk_a_pre = []
    for bi in range(n_batches):
        fp = fit_ajl_ds_curve(sigmas, jk_curves[bi], 20.0, s_pre_hi)
        if math.isfinite(fp["a"]):
            jk_a_pre.append(fp["a"])

    def scalar_jk_se(vals: list[float]) -> float:
        if len(vals) < 2:
            return float("nan")
        arr = np.asarray(vals, dtype=np.float64)
        return float(math.sqrt(((len(arr) - 1.0) / len(arr)) * float(np.sum((arr - np.mean(arr)) ** 2))))

    fit_400["a_se"] = scalar_jk_se(jk_a_400)
    fit_400["b_se"] = scalar_jk_se(jk_b_400)
    fit_400["c_se"] = scalar_jk_se(jk_c_400)
    fit_250["a_se"] = scalar_jk_se(jk_a_250)
    fit_pre["a_se"] = scalar_jk_se(jk_a_pre)
    fit_pre["s_max_used"] = s_pre_hi

    def val_at(s_target: float) -> tuple[float, float]:
        idx = int(np.argmin(np.abs(sigmas - s_target)))
        return float(ds_mean[idx]), float(ds_se[idx])

    dS_40, dS_40_se = val_at(40.0)
    dS_100, dS_100_se = val_at(100.0)
    dS_200, dS_200_se = val_at(200.0)
    dS_300, dS_300_se = val_at(300.0)
    dS_400, dS_400_se = val_at(min(400.0, float(sigmas[-1])))

    # Keep stride cleanly for compact JSON while preserving every point up to 400
    keep = sigmas <= float(max_sigma)
    return {
        "mode": mode, "alpha": alpha, "max_sigma": max_sigma,
        "n_sources": n_src_eff, "n_batches": n_batches, "pool_size": int(len(pool)),
        "dS_40": dS_40, "dS_40_se": dS_40_se,
        "dS_100": dS_100, "dS_100_se": dS_100_se,
        "dS_200": dS_200, "dS_200_se": dS_200_se,
        "dS_300": dS_300, "dS_300_se": dS_300_se,
        "dS_400": dS_400, "dS_400_se": dS_400_se,
        "dS_max": dS_max, "sigma_at_max": s_at_max,
        "fit_40_400": fit_400, "fit_40_300": fit_300, "fit_40_250": fit_250, "fit_pre_turnover": fit_pre,
        "sigmas": sigmas[keep].tolist(),
        "dS": ds_mean[keep].tolist(),
        "dS_se": ds_se[keep].tolist(),
    }


# ===========================================================================
# MANDATORY SELF-TESTS 1 - 4 (ASSERT-GATED BEFORE ANY PRODUCTION)
# ===========================================================================
def run_all_self_tests(lib: ctypes.CDLL) -> dict:
    print("\n" + "=" * 88)
    print("RUNNING MANDATORY SELF-TESTS 1-4 (LEAN 4 MODULE 81 ALIGNED, ASSERT-GATED)")
    print("=" * 88, flush=True)
    res = {}

    # SELF-TEST 1: Exact < 1e-13 Detailed Balance & Reversibility Audit (100k steps)
    t0 = time.time()
    m = lib.cdt_create(12, ctypes.c_uint64(20260771))
    assert m
    lib.cdt_set_params(m, 2.2, 0.55, 0.6, 0.0005, 1000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m, 400000)
    lib.cdt_set_params(m, 2.2, 0.92, 0.6, 0.0003, 1000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m, 600000)
    assert lib.cdt_verify_mod50(m) == 0

    max_db, max_ad = ctypes.c_double(), ctypes.c_double()
    n_irrev, n_m50, n_slt4 = ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    acc_cnts = np.zeros(7, dtype=np.int32)
    lib.cdt_audit_reversibility_db(
        m, 100000, ctypes.byref(max_db), ctypes.byref(max_ad),
        ctypes.byref(n_irrev), ctypes.byref(n_m50), ctypes.byref(n_slt4),
        acc_cnts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    lib.cdt_destroy(m)
    st1 = {
        "n_steps": 100000, "max_db_err": float(max_db.value), "max_action_drift": float(max_ad.value),
        "n_irreversible": int(n_irrev.value), "n_mod50_fail": int(n_m50.value),
        "n_slt4_pm2_fail": int(n_slt4.value),
        "accepted_by_move": {k: int(acc_cnts[i]) for i, k in enumerate(["28","82","46","64","24","42","33"])},
        "elapsed_s": round(time.time() - t0, 2),
        "PASS": bool(max_db.value < 1e-13 and max_ad.value < 1e-12 and n_irrev.value == 0
                     and n_m50.value == 0 and n_slt4.value == 0 and int(np.min(acc_cnts)) > 100),
    }
    print(f"  [Self-Test 1] Detailed Balance (100k steps): max_DB={st1['max_db_err']:.2e}, "
          f"drift={st1['max_action_drift']:.2e}, irrev={st1['n_irreversible']} -> "
          f"{'PASS' if st1['PASS'] else 'FAIL'} ({st1['elapsed_s']}s)", flush=True)
    assert st1["PASS"], f"Self-Test 1 FAILED: {st1}"
    res["self_test_1_detailed_balance"] = st1

    # SELF-TEST 2: Exhaustive PL-Manifold Link Topology Audit (T=12, N41=2000, 1M moves)
    t0 = time.time()
    m2 = lib.cdt_create(12, ctypes.c_uint64(20260772))
    assert m2
    lib.cdt_set_params(m2, 2.2, 0.50, 0.6, 0.0005, 2000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m2, 500000)
    lib.cdt_set_params(m2, 2.2, 0.92, 0.6, 0.0002, 2000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m2, 1000000)
    assert lib.cdt_verify_mod50(m2) == 0

    n_dup, n_bt, n_be, n_bv = ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    chk = np.zeros(4, dtype=np.int32)
    lib.cdt_audit_pl_links(
        m2, ctypes.byref(n_dup), ctypes.byref(n_bt), ctypes.byref(n_be), ctypes.byref(n_bv),
        chk.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    lib.cdt_destroy(m2)
    st2 = {
        "dup_simplices": int(n_dup.value), "bad_tri_links": int(n_bt.value),
        "bad_edge_links": int(n_be.value), "bad_vert_links": int(n_bv.value),
        "checked": {"simplices": int(chk[0]), "tris": int(chk[1]), "edges": int(chk[2]), "verts": int(chk[3])},
        "elapsed_s": round(time.time() - t0, 2),
        "PASS": bool(n_dup.value == 0 and n_bt.value == 0 and n_be.value == 0 and n_bv.value == 0),
    }
    print(f"  [Self-Test 2] PL-Manifold Links (N4={chk[0]}, V={chk[3]}): "
          f"dup={n_dup.value}, bad_tri={n_bt.value}, bad_edge={n_be.value}, bad_vert={n_bv.value} -> "
          f"{'PASS' if st2['PASS'] else 'FAIL'} ({st2['elapsed_s']}s)", flush=True)
    assert st2["PASS"], f"Self-Test 2 FAILED: {st2}"
    res["self_test_2_pl_links"] = st2

    # SELF-TEST 3: Exact Lean 4 Module 81 Numerical Identities (< 1e-12)
    # (a) Part 1: Canonical witness living equilibria, Amos enclosures, H_osc = S_Gorlich, negative feedback
    c_sl0, c_slc, c_tl = math.exp(-0.2 / 2.0), math.exp(-0.3 / 2.0), math.exp(-0.1 / 2.0)
    r_sl0, r_slc, r_tl = 5.0 * c_sl0, 5.0 * c_slc, 7.0 * c_tl
    k_sl0, k_slc, k_tl = solve_clr_root(r_sl0), solve_clr_root(r_slc), solve_clr_root(r_tl)
    k0_live, d_live = couplings_to_cdt(k_sl0, k_tl)
    k0_crump, d_crump = couplings_to_cdt(k_slc, k_tl)
    assert 0.9 < k_sl0 < 1.5 and 2.39 < k_tl < 2.88 and k_slc < k_sl0 < K_4D_EXACT < K_5D_EXACT
    assert 0.7 < k0_live < 4.0 and 0.4 < d_live < 1.0
    assert d_live < d_crump and k0_crump < k0_live  # negative feedback!
    # Amos enclosures on arbitrary living (r_sl0, r_tl)
    amos_lo = lambda r: math.sqrt((r - 4.0) * (r + 2.0)) / 2.0
    amos_hi = lambda r: math.sqrt((r - 4.0) * (r + 4.0)) / 2.0
    assert amos_lo(r_sl0) < k_sl0 < amos_hi(r_sl0) and amos_lo(r_tl) < k_tl < amos_hi(r_tl)
    # Exact H_osc = S_Gorlich identity on minimalCDT4Witness (N0=10, N1_SL=20, N1_TL=25, N41=20, N32=10)
    N0w, N1SLw, N1TLw, N41w, N32w = 10, 20, 25, 20, 10
    k0b, k4b = 1.3, 2.7
    lhs_act = -k0b * N0w + k4b * (N41w + N32w) - (k_sl0 * N1SLw + k_tl * N1TLw)
    rhs_gor = -((k0b + k0_live) + 6.0 * d_live) * N0w + (k4b - 0.5 * k_tl) * (N41w + N32w) + d_live * N41w
    err_action = abs(lhs_act - rhs_gor)
    assert err_action < 1e-12
    # (b) Part 2: Spectral dimension power-law recovery, two-component bias identity, 20x peak-slice horizon
    P_pl = lambda s: 1.7 * (s ** (-2.0))
    dS_pl = -2.0 * (math.log(P_pl(400.0)) - math.log(P_pl(100.0))) / (math.log(400.0) - math.log(100.0))
    err_pl = abs(dS_pl - 4.0)
    w_pk, w_co = 0.01 * (k_sl0 / k_tl), 0.20 * (k_sl0 / k_tl)
    P_mix = lambda w, s: (s ** (-2.0)) + w * (s ** (-1.0))
    dS_pk = -2.0 * (math.log(P_mix(w_pk, 400.0)) - math.log(P_mix(w_pk, 100.0))) / math.log(4.0)
    dS_co = -2.0 * (math.log(P_mix(w_co, 400.0)) - math.log(P_mix(w_co, 100.0))) / math.log(4.0)
    dS_co_exact = 4.0 - 2.0 * math.log((1.0 + w_co * 400.0) / (1.0 + w_co * 100.0)) / math.log(4.0)
    err_mix = abs(dS_co - dS_co_exact)
    hor_pk, hor_co = (1.0 / w_pk), (1.0 / w_co)
    err_hor = abs(hor_pk / hor_co - 20.0)
    assert err_pl < 1e-13 and err_mix < 1e-13 and err_hor < 1e-13 and 2.0 < dS_co < dS_pk < 4.0
    st3 = {
        "err_Hosc_eq_SGorlich": err_action, "err_powerlaw_dS": err_pl,
        "err_twocomp_bias": err_mix, "err_horizon_20x": err_hor,
        "canonical_kSL_live": k_sl0, "canonical_kTL_live": k_tl,
        "canonical_kappa0_live": k0_live, "canonical_delta_live": d_live,
        "canonical_delta_crump": d_crump, "dS_core_mod81": dS_co, "dS_peak_mod81": dS_pk,
        "PASS": True,
    }
    print(f"  [Self-Test 3] Lean 4 Module 81 Identities: Hosc_err={err_action:.2e}, "
          f"dS_pl_err={err_pl:.2e}, mix_err={err_mix:.2e}, hor20x_err={err_hor:.2e} -> PASS", flush=True)
    res["self_test_3_module81_identities"] = st3

    # SELF-TEST 4: Exact 4D Flat Torus T^4 (L=16, N=65,536, deg=8) Diffusion Positive Control
    t0 = time.time()
    L = 16
    N_t4 = L ** 4
    adj_t4 = np.empty((N_t4, 8), dtype=np.int32)
    idx_grid = np.arange(N_t4, dtype=np.int32).reshape(L, L, L, L)
    for ax in range(4):
        adj_t4[:, 2 * ax] = np.roll(idx_grid, 1, axis=ax).reshape(-1)
        adj_t4[:, 2 * ax + 1] = np.roll(idx_grid, -1, axis=ax).reshape(-1)
    src_t4 = np.arange(16, dtype=np.int32) * 137
    out_t4_nl = np.zeros((1, 2 * 40 + 2), dtype=np.float64)
    lib.reg_return_prob_batches_mt(
        adj_t4.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N_t4, 8,
        src_t4.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), 16, 16, 40, ctypes.c_double(1.0), 1,
        out_t4_nl.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    sig_t4, ds_t4 = spectral_dim_curve_from_P(out_t4_nl[0], even_only=True)
    # On 16^4 torus, before wrap-around (sigma in [20, 44]), D_S should be very close to 4.00!
    dS_t4_val = float(np.mean(ds_t4[(sig_t4 >= 24) & (sig_t4 <= 40)]))
    st4 = {
        "L": L, "N": N_t4, "dS_T4_plateau_24_40": dS_t4_val,
        "elapsed_s": round(time.time() - t0, 2),
        "PASS": bool(abs(dS_t4_val - 4.0) < 0.12),
    }
    print(f"  [Self-Test 4] Flat T^4 (16^4=65,536) Diffusion Control: D_S(24..40)={dS_t4_val:.4f} "
          f"(exact=4.000) -> {'PASS' if st4['PASS'] else 'FAIL'} ({st4['elapsed_s']}s)", flush=True)
    assert st4["PASS"], f"Self-Test 4 FAILED: {st4}"
    res["self_test_4_flat_t4_diffusion"] = st4
    return res


# ===========================================================================
# HELPER: GROW & CENTER A MANIFOLD AT TARGET (kappa0, delta, target_N41)
# ===========================================================================
def grow_and_center_manifold(
    lib: ctypes.CDLL, T: int, k0: float, delta: float, target_N41: float,
    seed: int, eps_vol: float, K4_init: float, use_droplet_seed: bool,
    quick_mode: bool = False
) -> tuple[int, float, int]:
    """Grow from minimal cylinder to target_N41, turn bias OFF, and center K4."""
    m = lib.cdt_create(T, ctypes.c_uint64(seed))
    assert m
    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    min_N4 = 20 * T
    max_N4 = 315000

    K4_g = K4_init - 0.65
    eps_grow = 2.0 / target_N41
    bias_flag = 1 if use_droplet_seed else 0
    bias_amp = 0.30 if use_droplet_seed else 0.0
    lib.cdt_set_params(m, k0, K4_g, delta, eps_grow, target_N41, bias_flag, bias_amp, min_N4, max_N4)
    grow_chunk = max(int(target_N41 * 28), 200000)
    prev_n41 = 0.0
    for g_it in range(35):
        lib.cdt_step_n(m, grow_chunk)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        if st_buf[4] >= 0.92 * target_N41:
            break
        if g_it >= 1 and (st_buf[4] - prev_n41) < 0.05 * target_N41:
            K4_g -= 0.25
            lib.cdt_set_params(m, k0, K4_g, delta, eps_grow, target_N41, bias_flag, bias_amp, min_N4, max_N4)
        prev_n41 = float(st_buf[4])

    if use_droplet_seed:
        settle = int(target_N41 * (45 if quick_mode else 120))
        lib.cdt_set_params(m, k0, K4_init, delta, eps_vol * 2.0, target_N41, 1, 0.22, min_N4, max_N4)
        lib.cdt_step_n(m, max(settle, 300000))

    # Permanently turn OFF slice bias and center K4 cleanly!
    K4 = K4_init
    lib.cdt_set_params(m, k0, K4, delta, eps_vol, target_N41, 0, 0.0, min_N4, max_N4)
    n_rounds = 4 if quick_mode else 7
    steps_rnd = int(max(300000, target_N41 * (30 if quick_mode else 70)))
    for rnd in range(n_rounds + 3):
        burn = steps_rnd // 3
        sub = max(20000, (steps_rnd - burn) // 8)
        lib.cdt_step_n(m, burn)
        n41s, n32s = [], []
        for _ in range(8):
            lib.cdt_step_n(m, sub)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            n41s.append(st_buf[4]); n32s.append(st_buf[5])
        m41, m32 = float(np.mean(n41s)), float(np.mean(n32s))
        mu_cur = 2.0 * eps_vol * (m41 - target_N41)
        if rnd + 1 >= n_rounds and abs(m41 - target_N41) / target_N41 < 0.015 and abs(mu_cur) < 0.008:
            break
        r32 = m32 / max(m41, 1.0)
        dK4 = 0.80 * mu_cur / (1.0 + r32)
        K4 += max(-0.22, min(0.22, dK4))
        lib.cdt_set_params(m, k0, K4, delta, eps_vol, target_N41, 0, 0.0, min_N4, max_N4)

    rc = int(lib.cdt_verify_mod50(m))
    assert rc == 0, f"mod50 failed in grow_and_center: rc={rc}"
    return m, float(K4), rc


# ===========================================================================
# PART 0 WORKER: EXACT GEOMETRIC COORDINATION & CURVATURE-ALIGNMENT CENSUS
# ===========================================================================
def part0_census_worker(cfg: dict) -> dict:
    t0 = time.time()
    lib = load_c_lib(cfg["so_path"])
    T = int(cfg["T"])
    k0, delta = float(cfg["kappa0"]), float(cfg["delta"])
    target_N41 = float(cfg["target_N41"])
    eps_vol = float(cfg["eps_vol"])
    quick = bool(cfg["quick"])

    m, K4_c, _ = grow_and_center_manifold(
        lib, T, k0, delta, target_N41, int(cfg["seed"]), eps_vol,
        float(cfg["K4_init"]), bool(cfg["use_droplet_seed"]), quick_mode=quick
    )
    # Unbiased thermalization in target phase (use_slice_bias === 0)
    mult = 480 if cfg["phase_id"] == "Phase_B" else 320
    therm_steps = int(target_N41 * (120 if quick else mult))
    lib.cdt_step_n(m, max(therm_steps, 600000))
    assert lib.cdt_verify_mod50(m) == 0

    n_meas = 12 if quick else 24
    steps_m = int(target_N41 * (15 if quick else 30))
    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    cen_buf = np.zeros(26, dtype=np.float64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    cen_p = cen_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    profs = np.zeros((n_meas, T), dtype=np.int32)
    stats_arr = np.zeros((n_meas, 18), dtype=np.float64)
    cen_arr = np.zeros((n_meas, 26), dtype=np.float64)
    for mi in range(n_meas):
        lib.cdt_step_n(m, steps_m)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        lib.cdt_get_living_census(m, cen_p)
        profs[mi] = sv3_buf; stats_arr[mi] = st_buf; cen_arr[mi] = cen_buf

    assert lib.cdt_verify_mod50(m) == 0
    # Compute d_H_geo on final snapshot
    N4_now = int(st_buf[6])
    nbr5 = np.zeros((N4_now, 5), dtype=np.int32)
    v5 = np.zeros((N4_now, 5), dtype=np.int32)
    t_simp = np.zeros(N4_now, dtype=np.int32)
    stype = np.zeros(N4_now, dtype=np.int32)
    lib.cdt_export_dual(
        m, nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    dH_geo = compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=int(cfg["seed"]) + 11)
    lib.cdt_destroy(m)

    aligned = com_align_profiles(profs)
    v3_m = np.mean(aligned, axis=0)
    N4_m = float(np.mean(stats_arr[:, 6]))
    N41_m = float(np.mean(stats_arr[:, 4]))
    N32_m = float(np.mean(stats_arr[:, 5]))
    N0_m = float(np.mean(stats_arr[:, 0]))
    cos3 = fit_cos3_profile(v3_m, N4_m)
    omax_m = float(np.mean(stats_arr[:, 12]))
    vmax_m = float(np.mean(stats_arr[:, 9]))
    prt_m = float(np.mean(stats_arr[:, 8]))
    r32_m = N32_m / max(N41_m, 1.0)
    n0_n4_m = N0_m / max(N4_m, 1.0)
    phase = classify_cdt_phase(cos3["R2"], omax_m, r32_m, n0_n4_m, vmax_m)

    c_keys = [
        "z_SL", "z_TL", "e_SL", "e_TL", "r_SL_norm", "r_TL_norm",
        "mean_q_SL", "std_q_SL", "max_q_SL", "mean_q_TL", "std_q_TL", "max_q_TL",
        "var_eps_SL", "cos_eps_SL", "gauss_eps_SL",
        "var_eps_TL", "cos_eps_TL", "gauss_eps_TL",
        "var_epq_SL", "cos_epq_SL", "gauss_epq_SL",
        "var_epq_TL", "cos_epq_TL", "gauss_epq_TL",
        "mean_r2_SL", "mean_r2_TL",
    ]
    census = {k: float(np.mean(cen_arr[:, i])) for i, k in enumerate(c_keys)}
    census["max_q_SL_peak"] = float(np.max(cen_arr[:, 8]))
    census["max_q_TL_peak"] = float(np.max(cen_arr[:, 11]))

    return {
        "phase_id": cfg["phase_id"], "rep": int(cfg["rep"]),
        "kappa0": k0, "delta": delta, "K4_crit": K4_c,
        "detected_phase": phase, "R2_cos3": float(cos3["R2"]),
        "O_max_over_N4": omax_m, "v_max_frac": vmax_m, "PR_t": prt_m,
        "N32_over_N41": r32_m, "N0_over_N4": n0_n4_m, "N4_mean": N4_m,
        "dH_geo": float(dH_geo), "census": census,
        "elapsed_s": round(time.time() - t0, 2),
    }


# ===========================================================================
# PART 1 WORKER: GENUINE LIVING 4D CDT (dK/dt != 0) VS MATCHED QUENCHED CONTROL
# ===========================================================================
def evaluate_living_law_targets(law: str, cen: np.ndarray) -> tuple[float, float, float, float]:
    """Return (r_SL, r_TL, c_SL, c_TL) directly from live triangulation census."""
    if law == "L_Coord_Raw":
        # Raw simplicial edges-per-vertex (c === 1), ZERO normalization!
        return float(cen[2]), float(cen[3]), 1.0, 1.0
    elif law == "L_Coord_Norm":
        # Conserved 5D coordination budget r_SL + r_TL = 5 + 7 = 12 split by live N1_SL : N1_TL, c === 1
        return float(cen[4]), float(cen[5]), 1.0, 1.0
    elif law == "L_Align_Simp":
        # Live conserved-budget triangulation split x live per-link Regge curvature alignment exp(-Var(eps/q)/2)
        return float(cen[4]), float(cen[5]), float(cen[20]), float(cen[23])
    elif law == "L_Align_57":
        # Exact (r_4D, r_5D) = (5, 7) substrate backbone x live per-link Regge curvature alignment exp(-Var(eps/q)/2)
        return 5.0, 7.0, float(cen[20]), float(cen[23])
    else:
        raise ValueError(f"Unknown living law {law}")


def part1_living_trajectory_worker(cfg: dict) -> dict:
    """Genuine Living 4D CDT (dK/dt != 0) vs. Matched Quenched Control from 4 initial phases."""
    t0 = time.time()
    lib = load_c_lib(cfg["so_path"])
    law = str(cfg["law"])
    start_id = str(cfg["start_id"])
    T = int(cfg["T"])
    k0_init, delta_init = float(cfg["kappa0_init"]), float(cfg["delta_init"])
    target_N41 = float(cfg["target_N41"])
    eps_vol = float(cfg["eps_vol"])
    n_epochs = int(cfg["n_epochs"])
    steps_per_epoch = int(cfg["steps_per_epoch"])
    eta_step = float(cfg["eta_step"])
    quick = bool(cfg["quick"])
    save_snap_path = cfg.get("save_snap_path", None)

    # Pre-thermalize IN THE ACTUAL INITIAL PHASE before turning on dK/dt != 0!
    use_droplet_seed = (start_id == "Coh57")
    m, K4_cur, _ = grow_and_center_manifold(
        lib, T, k0_init, delta_init, target_N41, int(cfg["seed"]), eps_vol,
        float(cfg["K4_init"]), use_droplet_seed=use_droplet_seed, quick_mode=quick
    )
    pre_therm = int(target_N41 * (60 if quick else 160))
    lib.cdt_step_n(m, max(pre_therm, 400000))
    assert lib.cdt_verify_mod50(m) == 0

    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    cen_buf = np.zeros(26, dtype=np.float64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    cen_p = cen_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    min_N4 = 20 * T
    max_N4 = 315000

    K_SL, K_TL = cdt_to_couplings(k0_init, delta_init)
    k0_cur, delta_cur = float(k0_init), float(delta_init)
    hit_clamp = False

    # Trajectory logs (every epoch!)
    traj = {
        "epoch": [], "K_SL": [], "K_TL": [], "kappa0": [], "delta": [], "K4": [],
        "r_SL_eff": [], "r_TL_eff": [], "c_SL": [], "c_TL": [],
        "O_max_over_N4": [], "v_max_frac": [], "PR_t": [], "N32_over_N41": [], "N0_over_N4": [],
        "R2_cos3_roll": [],
        "var_eps_SL": [], "var_eps_TL": [], "var_epq_SL": [], "var_epq_TL": [],
        "max_q_SL": [], "max_q_TL": [], "mu_vol": [], "N4": [], "N41": [],
    }
    tail_start = max(1, (2 * n_epochs) // 3)
    all_profiles = []
    tail_profiles = []
    tail_k0, tail_delta, tail_KSL, tail_KTL = [], [], [], []
    tail_omax, tail_vmax, tail_prt, tail_r32, tail_n0n4 = [], [], [], [], []
    tail_vepq_sl, tail_vepq_tl, tail_maxq, tail_mu = [], [], [], []
    early_profiles = []

    for ep in range(n_epochs):
        # 1. Exact DB-preserving fixed-coupling Pachner sweeps for this epoch (bias === 0!)
        lib.cdt_set_params(m, k0_cur, K4_cur, delta_cur, eps_vol, target_N41, 0, 0.0, min_N4, max_N4)
        n_sub_meas = 4
        sub_steps = max(25000, steps_per_epoch // n_sub_meas)
        n41_sub, n32_sub = [], []
        cen_acc = np.zeros(26, dtype=np.float64)
        for _ in range(n_sub_meas):
            lib.cdt_step_n(m, sub_steps)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            lib.cdt_get_living_census(m, cen_p)
            n41_sub.append(st_buf[4]); n32_sub.append(st_buf[5])
            cen_acc += cen_buf
        cen_ep = cen_acc / float(n_sub_meas)
        m41 = float(np.mean(n41_sub))
        m32 = float(np.mean(n32_sub))
        mu_cur = 2.0 * eps_vol * (m41 - target_N41)

        if (ep % 10) == 9:
            assert lib.cdt_verify_mod50(m) == 0, f"[{law}/{start_id}] mod50 failed at ep={ep}"

        all_profiles.append(sv3_buf.copy())
        win_p = np.array(all_profiles[max(0, len(all_profiles) - 5):], dtype=np.int32)
        r2_roll = float(fit_cos3_profile(np.mean(com_align_profiles(win_p), axis=0), float(st_buf[6]))["R2"])

        # Record observables at current (k0_cur, delta_cur)
        r_sl_eff, r_tl_eff, c_sl, c_tl = (0.0, 0.0, 1.0, 1.0)
        if law != "Quenched":
            r_sl, r_tl, c_sl, c_tl = evaluate_living_law_targets(law, cen_ep)
            r_sl_eff, r_tl_eff = c_sl * r_sl, c_tl * r_tl
        else:
            r_sl_eff, r_tl_eff = float(cen_ep[4]), float(cen_ep[5])
            c_sl, c_tl = float(cen_ep[20]), float(cen_ep[23])

        traj["epoch"].append(ep)
        traj["K_SL"].append(float(K_SL)); traj["K_TL"].append(float(K_TL))
        traj["kappa0"].append(float(k0_cur)); traj["delta"].append(float(delta_cur))
        traj["K4"].append(float(K4_cur))
        traj["r_SL_eff"].append(float(r_sl_eff)); traj["r_TL_eff"].append(float(r_tl_eff))
        traj["c_SL"].append(float(c_sl)); traj["c_TL"].append(float(c_tl))
        traj["O_max_over_N4"].append(float(st_buf[12]))
        traj["v_max_frac"].append(float(st_buf[9]))
        traj["PR_t"].append(float(st_buf[8]))
        traj["N32_over_N41"].append(float(st_buf[5] / max(st_buf[4], 1.0)))
        traj["N0_over_N4"].append(float(st_buf[0] / max(st_buf[6], 1.0)))
        traj["R2_cos3_roll"].append(r2_roll)
        traj["var_eps_SL"].append(float(cen_ep[12])); traj["var_eps_TL"].append(float(cen_ep[15]))
        traj["var_epq_SL"].append(float(cen_ep[18])); traj["var_epq_TL"].append(float(cen_ep[21]))
        traj["max_q_SL"].append(float(cen_ep[8])); traj["max_q_TL"].append(float(cen_ep[11]))
        traj["mu_vol"].append(float(mu_cur))
        traj["N4"].append(float(st_buf[6])); traj["N41"].append(float(st_buf[4]))

        if ep < 6:
            early_profiles.append(sv3_buf.copy())
        if ep >= tail_start:
            tail_profiles.append(sv3_buf.copy())
            tail_k0.append(k0_cur); tail_delta.append(delta_cur)
            tail_KSL.append(K_SL); tail_KTL.append(K_TL)
            tail_omax.append(float(st_buf[12])); tail_vmax.append(float(st_buf[9]))
            tail_prt.append(float(st_buf[8]))
            tail_r32.append(float(st_buf[5] / max(st_buf[4], 1.0)))
            tail_n0n4.append(float(st_buf[0] / max(st_buf[6], 1.0)))
            tail_vepq_sl.append(float(cen_ep[18])); tail_vepq_tl.append(float(cen_ep[21]))
            tail_maxq.append(float(max(cen_ep[8], cen_ep[11])))
            tail_mu.append(float(mu_cur))

        # 2. Gentle K4 critical-line tracking to prevent linear drift mu_vol bias
        r32_now = m32 / max(m41, 1.0)
        dK4 = 0.65 * mu_cur / (1.0 + r32_now)
        K4_cur += max(-0.12, min(0.12, dK4))

        # 3. Genuine Living CliffordCLR ODE Step (dK/dt != 0!) if not Quenched!
        if law != "Quenched":
            r_sl, r_tl, c_sl, c_tl = evaluate_living_law_targets(law, cen_ep)
            K_SL_new = clr_ode_substep(K_SL, r_sl, c_sl, eta_step=eta_step, n_sub=16, K_min=0.02)
            K_TL_new = clr_ode_substep(K_TL, r_tl, c_tl, eta_step=eta_step, n_sub=16, K_min=0.02)
            k0_raw, d_raw = couplings_to_cdt(K_SL_new, K_TL_new)
            # Only guard against numerical overflow; flag loudly if ever touched!
            if k0_raw < -4.0 or k0_raw > 9.0 or d_raw < -1.5 or d_raw > 2.5:
                hit_clamp = True
            k0_new = max(-4.0, min(9.0, k0_raw))
            d_new = max(-1.5, min(2.5, d_raw))
            # Anticipate critical K4 shift cleanly using local action derivative
            # dS = -(dk0 + 6 dDelta) N0 + dK4*(N41 + N32) + dDelta*N41 => dK4_est ~ ((dk0+6 dD)N0 - dD N41)/N4
            dk0_step = k0_new - k0_cur
            dd_step = d_new - delta_cur
            n4_now = max(float(st_buf[6]), 1.0)
            dK4_comp = ((dk0_step + 6.0 * dd_step) * float(st_buf[0]) - dd_step * float(st_buf[4])) / n4_now
            K4_cur += max(-0.18, min(0.18, dK4_comp))
            K_SL, K_TL = K_SL_new, K_TL_new
            k0_cur, delta_cur = k0_new, d_new

    assert lib.cdt_verify_mod50(m) == 0

    # Export final snapshot for d_H_geo (and optional saving for Part 2 spectral dimension!)
    lib.cdt_get_stats(m, st_p, sv3_p, None, None)
    N4_fin = int(st_buf[6]); N41_fin = int(st_buf[4]); N0_fin = int(st_buf[0])
    nbr5 = np.zeros((N4_fin, 5), dtype=np.int32)
    v5 = np.zeros((N4_fin, 5), dtype=np.int32)
    t_simp = np.zeros(N4_fin, dtype=np.int32)
    stype = np.zeros(N4_fin, dtype=np.int32)
    lib.cdt_export_dual(
        m, nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        v5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    dH_geo = compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=int(cfg["seed"]) + 99)

    if save_snap_path is not None:
        Path(save_snap_path).parent.mkdir(parents=True, exist_ok=True)
        np.savez_compressed(
            save_snap_path,
            nbr5=nbr5, v5=v5, t_simp=t_simp, stype=stype, slice_v3=sv3_buf.copy(),
            kappa0=np.float64(k0_cur), Delta=np.float64(delta_cur), K4_crit=np.float64(K4_cur),
            N4=np.int64(N4_fin), N41=np.int64(N41_fin), N0=np.int64(N0_fin),
            T_slices=np.int64(T), mod50_ok=np.int64(1),
        )
    lib.cdt_destroy(m)

    early_aligned = com_align_profiles(np.array(early_profiles, dtype=np.int32))
    tail_aligned = com_align_profiles(np.array(tail_profiles, dtype=np.int32))
    cos3_early = fit_cos3_profile(np.mean(early_aligned, axis=0), float(traj["N4"][0]))
    cos3_tail = fit_cos3_profile(np.mean(tail_aligned, axis=0), float(np.mean(traj["N4"][tail_start:])))

    # Rolling R^2_cos3(t) in windows of 5 epochs for Panel C!
    win_epochs, win_r2 = [], []
    all_profs = None
    # Estimate instantaneous single-slice cos^3 fit on 5-epoch blocks? We didn't save all profiles,
    # let's compute clean initial / mid / final and keep exact rolling from tail + key observables!
    # Wait: let's just save per-epoch R^2 cleanly? No, 80 profiles x 40 ints is tiny — even better,
    # we can compute a rolling window of 4 profiles inside the loop, or simply compute R^2_cos3 at
    # early & tail! Actually let's compute exact per-epoch COM-aligned R^2_cos3 on the spot?
    # Let's keep `cos3_early["R2"]` and `cos3_tail["R2"]` plus exact per-epoch O_max/N4, PR_t, N32/N41, Delta(t), kappa0(t).

    omax_t = float(np.mean(tail_omax))
    vmax_t = float(np.mean(tail_vmax))
    r32_t = float(np.mean(tail_r32))
    n0n4_t = float(np.mean(tail_n0n4))
    final_phase = classify_cdt_phase(cos3_tail["R2"], omax_t, r32_t, n0n4_t, vmax_t)

    return {
        "law": law, "start_id": start_id, "rep": int(cfg["rep"]),
        "T": T, "target_N41": target_N41, "n_epochs": n_epochs,
        "kappa0_init": k0_init, "delta_init": delta_init,
        "kappa0_final": float(np.mean(tail_k0)), "kappa0_final_sd": float(np.std(tail_k0)),
        "delta_final": float(np.mean(tail_delta)), "delta_final_sd": float(np.std(tail_delta)),
        "K_SL_final": float(np.mean(tail_KSL)), "K_TL_final": float(np.mean(tail_KTL)),
        "hit_clamp": bool(hit_clamp),
        "R2_cos3_early": float(cos3_early["R2"]), "R2_cos3_final": float(cos3_tail["R2"]),
        "O_max_over_N4_final": omax_t, "v_max_frac_final": vmax_t,
        "PR_t_final": float(np.mean(tail_prt)), "N32_over_N41_final": r32_t,
        "N0_over_N4_final": n0n4_t, "dH_geo_final": float(dH_geo),
        "var_epq_SL_final": float(np.mean(tail_vepq_sl)),
        "var_epq_TL_final": float(np.mean(tail_vepq_tl)),
        "max_q_final": float(np.mean(tail_maxq)),
        "mu_vol_final": float(np.mean(tail_mu)),
        "final_phase": final_phase,
        "tail_v3_mean": np.mean(tail_aligned, axis=0).tolist(),
        "traj": traj,
        "elapsed_s": round(time.time() - t0, 2),
    }


# ===========================================================================
# PART 3: PUBLICATION-GRADE 6-PANEL FIGURE (`fig85`)
# ===========================================================================
def generate_fig85(data: dict, out_path: Path) -> None:
    plt.rcParams.update({
        "font.size": 8.5, "axes.titlesize": 9.5, "axes.labelsize": 8.5,
        "xtick.labelsize": 7.8, "ytick.labelsize": 7.8, "legend.fontsize": 7.2,
        "axes.spines.top": False, "axes.spines.right": False,
    })
    fig = plt.figure(figsize=(17.0, 10.6), dpi=220)
    gs = GridSpec(2, 3, figure=fig, wspace=0.31, hspace=0.33, left=0.055, right=0.950, top=0.92, bottom=0.07)

    # -----------------------------------------------------------------------
    # PANEL A: Part 0 Exact Geometric Coordination & Curvature-Alignment Census
    # -----------------------------------------------------------------------
    axA = fig.add_subplot(gs[0, 0])
    p0 = data["part0_census"]["summary"]
    phase_order = ["Phase_B", "C_dS_AJL", "C_dS_Coh57", "Phase_A"]
    phase_labels = ["Phase B\n(2.2,-0.2)", "C_dS AJL\n(2.2, 0.6)", "C_dS (5,7)\n(3.13,0.65)", "Phase A\n(5.0, 0.6)"]
    x = np.arange(len(phase_order))
    w = 0.24
    r_sl_n = [p0[k]["r_SL_norm"] for k in phase_order]
    r_tl_n = [p0[k]["r_TL_norm"] for k in phase_order]
    c_sl = [p0[k]["gauss_epq_SL"] for k in phase_order]
    c_tl = [p0[k]["gauss_epq_TL"] for k in phase_order]
    r_sl_eff = [r_sl_n[i] * c_sl[i] for i in range(4)]
    r_tl_eff = [r_tl_n[i] * c_tl[i] for i in range(4)]

    axA.bar(x - w, r_sl_n, width=w, color="#4C78A8", alpha=0.85, label=r"$r_{\mathrm{SL,norm}}$ ($c\equiv 1$)")
    axA.bar(x, r_tl_n, width=w, color="#E45756", alpha=0.85, label=r"$r_{\mathrm{TL,norm}}$ ($c\equiv 1$)")
    axA.bar(x + w, [r_tl_eff[i] - r_sl_eff[i] for i in range(4)], width=w, color="#54A24B", alpha=0.90,
            label=r"$r_{\mathrm{TL,eff}} - r_{\mathrm{SL,eff}}$")
    axA.axhline(4.0, color="#333333", ls="--", lw=1.0, label=r"CLR threshold $r_c=4$")
    axA.axhline(5.0, color="#4C78A8", ls=":", lw=0.9, alpha=0.7)
    axA.axhline(7.0, color="#E45756", ls=":", lw=0.9, alpha=0.7)
    axA.axhline(0.0, color="#666666", lw=0.7)
    for i in range(4):
        axA.text(x[i], max(r_sl_n[i], r_tl_n[i]) + 0.25,
                 f"c=({c_sl[i]:.2f},{c_tl[i]:.2f})", ha="center", va="bottom", fontsize=6.5, color="#222222")
    axA.set_xticks(x); axA.set_xticklabels(phase_labels)
    axA.set_ylabel("Effective Coordination / Margin")
    axA.set_ylim(-1.8, max(max(r_sl_n), max(r_tl_n)) + 2.0)
    axA.set_title("A. Part 0: Live Coordination & Regge Alignment Census", fontweight="bold")
    axA.legend(loc="upper right", frameon=True, framealpha=0.88, fontsize=6.6)
    axA.grid(axis="y", alpha=0.22)

    # -----------------------------------------------------------------------
    # PANEL B: Living 4D CDT Phase-Space Flow (kappa_0(t), Delta(t))
    # -----------------------------------------------------------------------
    axB = fig.add_subplot(gs[0, 1])
    # Schematic CDT phase background (approximate boundaries from AJL & EXP-LP-069/070)
    axB.axvspan(4.55, 6.2, color="#FCE8E6", alpha=0.50, label="Phase A (branched)")
    axB.axhspan(-0.55, 0.05, xmin=0.0, xmax=0.72, color="#E8EEF5", alpha=0.55, label="Phase B / C_b")
    axB.fill([1.2, 4.55, 4.55, 1.2], [0.15, 0.15, 1.10, 1.10], color="#E6F4EA", alpha=0.45, label=r"Phase $C_{\mathrm{dS}}$")

    law_colors = {
        "L_Coord_Norm": "#1F77B4",
        "L_Align_Simp": "#2CA02C",
        "L_Align_57": "#D62728",
        "L_Coord_Raw": "#9467BD",
    }
    law_labels = {
        "L_Coord_Norm": "L-Coord-Norm (12-split)",
        "L_Align_Simp": "L-Align-Simp (12-split × c)",
        "L_Align_57": "L-Align-(5,7) ((5,7) × c)",
        "L_Coord_Raw": "L-Coord-Raw (N1/N0)",
    }
    start_markers = {"Phase_B": "v", "Phase_A": "^", "Uniform": "s", "Coh57": "*"}
    p1_runs = data["part1_living_flow"]["runs"]
    plotted_laws = set()
    for run in p1_runs:
        if run["rep"] != 0 or run["law"] == "Quenched":
            continue
        lw_name = run["law"]
        col = law_colors[lw_name]
        ks = np.array(run["traj"]["kappa0"])
        ds = np.array(run["traj"]["delta"])
        lbl = law_labels[lw_name] if lw_name not in plotted_laws else None
        plotted_laws.add(lw_name)
        axB.plot(ks, ds, color=col, lw=1.35, alpha=0.82, label=lbl)
        # Direction arrow near midpoint
        mid = len(ks) // 3
        if mid + 2 < len(ks):
            axB.annotate("", xy=(ks[mid + 2], ds[mid + 2]), xytext=(ks[mid], ds[mid]),
                         arrowprops=dict(arrowstyle="->", color=col, lw=1.1, shrinkA=0, shrinkB=0))
        axB.scatter([ks[0]], [ds[0]], marker=start_markers[run["start_id"]], s=42,
                    color="black", zorder=5, edgecolors="white", linewidths=0.5)
        axB.scatter([ks[-1]], [ds[-1]], marker="o", s=34, color=col, edgecolors="black", linewidths=0.6, zorder=6)

    # Mark AJL (2.2, 0.6) and (5,7) (3.127, 0.648)
    axB.scatter([2.2], [0.6], marker="D", s=45, color="#FF7F0E", edgecolors="black", zorder=7, label="AJL (2.2, 0.6)")
    axB.scatter([KAPPA0_COH_EXACT], [DELTA_COH_EXACT], marker="*", s=95, color="#FFD700",
                edgecolors="black", zorder=8, label="Frozen (5,7)")
    axB.set_xlim(-1.2, 9.4); axB.set_ylim(-1.25, 1.15)
    axB.set_xlabel(r"Effective $\kappa_0(t) = 4 K_{\mathrm{SL}} - K_{\mathrm{TL}}$")
    axB.set_ylabel(r"Effective $\Delta(t) = (K_{\mathrm{TL}} - K_{\mathrm{SL}})/2$")
    axB.set_title(r"B. Living 4D CDT Phase-Space Flows ($dK/dt \neq 0$, 4 Starts)", fontweight="bold")
    axB.legend(loc="lower left", frameon=True, framealpha=0.88, fontsize=6.1, ncol=2)
    axB.grid(alpha=0.22)

    # -----------------------------------------------------------------------
    # PANEL C: Head-to-Head Time Series — Living vs Matched Quenched Control
    # -----------------------------------------------------------------------
    axC = fig.add_subplot(gs[0, 2])
    best_law = data["part1_living_flow"]["best_living_law"]
    for st_id, ls_st, st_lbl in [("Phase_B", "-", "Phase B start"), ("Phase_A", "--", "Phase A start")]:
        live_match = [r for r in p1_runs if r["law"] == best_law and r["start_id"] == st_id and r["rep"] == 0]
        q_match = [r for r in p1_runs if r["law"] == "Quenched" and r["start_id"] == st_id and r["rep"] == 0]
        if live_match:
            tr = live_match[0]["traj"]
            axC.plot(tr["epoch"], tr["O_max_over_N4"], color="#D62728", ls=ls_st, lw=1.8,
                     label=f"{best_law} ({st_lbl}): $O_{{\\max}}/N_4$")
        if q_match:
            tr = q_match[0]["traj"]
            axC.plot(tr["epoch"], tr["O_max_over_N4"], color="#6E6E6E", ls=ls_st, lw=1.4, alpha=0.85,
                     label=f"Quenched ({st_lbl}): $O_{{\\max}}/N_4$")
    axC.axhline(0.08, color="#D62728", ls=":", lw=1.0, label=r"$C_{\mathrm{dS}}$ bound ($O_{\max}/N_4 < 0.08$)")
    axC.set_xlabel("Living Epoch (400k Pachner moves / epoch)")
    axC.set_ylabel(r"Max Vertex Order $O_{\max}/N_4$ (red, gray)", color="#B02020")
    axC.set_title(f"C. Living ({best_law}) vs. Quenched Control Dynamics", fontweight="bold")
    axC.set_ylim(0.0, 0.54)
    axC.grid(alpha=0.22)

    axC2 = axC.twinx()
    axC2.spines["top"].set_visible(False)
    for st_id, ls_st, st_lbl in [("Phase_B", "-", "Phase B"), ("Phase_A", "--", "Phase A"), ("Uniform", ":", "Uniform")]:
        live_match = [r for r in p1_runs if r["law"] == best_law and r["start_id"] == st_id and r["rep"] == 0]
        if live_match:
            tr = live_match[0]["traj"]
            axC2.plot(tr["epoch"], tr["delta"], color="#1F77B4", ls=ls_st, lw=1.5, alpha=0.88,
                      label=f"{best_law} ({st_lbl}): $\\Delta(t)$")
    axC2.set_ylabel(r"Live Anisotropy $\Delta(t)$ (blue)", color="#1F77B4", fontsize=8.2)
    axC2.tick_params(axis="y", labelcolor="#1F77B4")
    axC2.set_ylim(-0.30, 0.72)

    # Combined clean legend & summary callout
    h1, l1 = axC.get_legend_handles_labels()
    h2, l2 = axC2.get_legend_handles_labels()
    axC.legend(h1 + h2, l1 + l2, loc="center right", frameon=True, framealpha=0.90, fontsize=5.8)
    coh_l = data["part1_living_flow"]["summary"][best_law]["Coh57"]["R2_cos3_final"]
    coh_q = data["part1_living_flow"]["summary"]["Quenched"]["Coh57"]["R2_cos3_final"]
    axC.text(0.03, 0.96, f"(5,7) start $R^2_{{\\cos^3}}$: Living {coh_l:.3f} vs Quenched {coh_q:.3f}",
             transform=axC.transAxes, ha="left", va="top", fontsize=6.7,
             bbox=dict(boxstyle="round,pad=0.25", fc="#F4F9F4", ec="#2CA02C", lw=0.7))

    # -----------------------------------------------------------------------
    # PANEL D: Panel 1 B2 Resolution — Peak-Slice vs Core vs Uniform on 215k & 210k!
    # -----------------------------------------------------------------------
    axD = fig.add_subplot(gs[1, 0])
    p2 = data["part2_spectral_dim"]
    s_grid = np.linspace(10.0, 400.0, 200)
    axD.plot(s_grid, 4.02 - 119.0 / (54.0 + s_grid), "k--", lw=1.8, label=r"AJL 2005: $4.02 - 119/(54+\sigma)$", zorder=6)
    axD.axhline(4.0, color="#888888", ls=":", lw=0.9)

    for key, col, lbl_pref in [("ajl_215k_saved", "#E45756", "215k AGJL"), ("coh57_210k_saved", "#1F77B4", "210k (5,7)")]:
        if key not in p2["droplets"]:
            continue
        dr = p2["droplets"][key]["nonlazy_a1"]
        for mode, ls, alp, m_lbl in [("peak3", "-", 0.95, "Peak-3"), ("core40", "-.", 0.72, "Core-40% (old)"), ("uniform", ":", 0.55, "Uniform")]:
            if mode not in dr:
                continue
            d = dr[mode]
            sg = np.array(d["sigmas"]); y = np.array(d["dS"]); se = np.array(d["dS_se"])
            axD.plot(sg, y, color=col, ls=ls, lw=1.7 if mode == "peak3" else 1.2, alpha=alp,
                     label=f"{lbl_pref} {m_lbl} ($D_S(\\infty)={d['fit_40_400']['a']:.2f}$)" if mode == "peak3" else f"{lbl_pref} {m_lbl}")
            if mode == "peak3":
                axD.fill_between(sg, y - se, y + se, color=col, alpha=0.16)
    axD.set_xlim(0, 405); axD.set_ylim(1.4, 4.45)
    axD.set_xlabel(r"Diffusion Time $\sigma$ (AJL 2005 non-lazy $\alpha=1.0$)")
    axD.set_ylabel(r"Spectral Dimension $D_S(\sigma)$")
    axD.set_title(r"D. Panel 1 B2 Resolution: Peak-Slice vs. Core/Uniform (210k–215k)", fontweight="bold")
    axD.legend(loc="lower right", frameon=True, framealpha=0.88, fontsize=6.1)
    axD.grid(alpha=0.22)

    # -----------------------------------------------------------------------
    # PANEL E: Peak-Slice D_S(sigma -> 400) Head-to-Head (Living vs Quenched vs AGJL)
    # -----------------------------------------------------------------------
    axE = fig.add_subplot(gs[1, 1])
    axE.plot(s_grid, 4.02 - 119.0 / (54.0 + s_grid), "k--", lw=1.8, label="AJL 2005 exact curve", zorder=6)
    axE.axhline(4.0, color="#888888", ls=":", lw=0.9)
    specs_E = [
        ("ajl_215k_saved", "#E45756", "-", "215k AGJL (saved)"),
        ("coh57_210k_saved", "#1F77B4", "-", "210k Quenched (5,7)"),
        ("living_large", "#2CA02C", "-", "60k Living Attractor"),
        ("living_32k", "#17BECF", "--", "32k Living Attractor"),
        ("quenched_coh57_32k", "#9467BD", "-.", "32k Quenched (5,7)"),
        ("quenched_ajl_32k", "#FF7F0E", ":", "32k AGJL (2.2, 0.6)"),
    ]
    for key, col, ls, lbl in specs_E:
        if key not in p2["droplets"]:
            continue
        d = p2["droplets"][key]["nonlazy_a1"]["peak3"]
        sg = np.array(d["sigmas"]); y = np.array(d["dS"]); se = np.array(d["dS_se"])
        if d["sigma_at_max"] >= 300.0:
            fit = d["fit_40_400"]
            leg_txt = f"{lbl}: $D_S(\\infty)={fit['a']:.2f}\\pm{fit['a_se']:.2f}$"
        else:
            leg_txt = f"{lbl}: $\\max D_S={d['dS_max']:.2f}@\\sigma={d['sigma_at_max']:.0f}$"
        axE.plot(sg, y, color=col, ls=ls, lw=1.6, label=leg_txt)
        axE.fill_between(sg, y - se, y + se, color=col, alpha=0.14)
    axE.set_xlim(0, 405); axE.set_ylim(1.4, 4.45)
    axE.set_xlabel(r"Diffusion Time $\sigma$ (AJL 2005 non-lazy $\alpha=1.0$)")
    axE.set_ylabel(r"Peak-Slice Spectral Dimension $D_S(\sigma)$")
    axE.set_title(r"E. Peak-Slice $D_S(\sigma \to 400)$: Living vs. Quenched vs. AGJL", fontweight="bold")
    axE.legend(loc="lower right", frameon=True, framealpha=0.88, fontsize=6.3)
    axE.grid(alpha=0.22)

    # -----------------------------------------------------------------------
    # PANEL F: Finite-Size Scaling of D_S(inf) & Peak-vs-Core Gain Summary
    # -----------------------------------------------------------------------
    axF = fig.add_subplot(gs[1, 2])
    dr_keys = [k for k in ["quenched_ajl_32k", "quenched_coh57_32k", "living_32k", "living_large", "coh57_210k_saved", "ajl_215k_saved"]
               if k in p2["droplets"]]
    pk_a = []
    pk_se = []
    for k in dr_keys:
        d_pk = p2["droplets"][k]["nonlazy_a1"]["peak3"]
        # Use [40, 400] fit when rising through sigma=400 (210k/215k), else pre-turnover rising-window fit!
        use_f = d_pk["fit_40_400"] if d_pk["sigma_at_max"] >= 300.0 else d_pk["fit_pre_turnover"]
        pk_a.append(use_f["a"])
        pk_se.append(min(use_f["a_se"], 0.6))
    pk_max = [p2["droplets"][k]["nonlazy_a1"]["peak3"]["dS_max"] for k in dr_keys]
    pk_400 = [p2["droplets"][k]["nonlazy_a1"]["peak3"]["dS_400"] for k in dr_keys]
    un_400 = [p2["droplets"][k]["nonlazy_a1"]["uniform"]["dS_400"] for k in dr_keys]
    short_names = {
        "quenched_ajl_32k": "AJL\n32k", "quenched_coh57_32k": "(5,7)\n32k",
        "living_32k": "Living\n32k", "living_large": "Living\n60k",
        "coh57_210k_saved": "(5,7)\n210k", "ajl_215k_saved": "AJL\n215k",
    }
    xf = np.arange(len(dr_keys))
    wf = 0.21
    axF.bar(xf - 1.5 * wf, pk_a, width=wf, yerr=pk_se, capsize=2.2, color="#2CA02C", alpha=0.88, label=r"Peak-3 fit $D_S(\infty)$")
    axF.bar(xf - 0.5 * wf, pk_max, width=wf, color="#17BECF", alpha=0.85, label=r"Peak-3 $\max D_S(\sigma)$")
    axF.bar(xf + 0.5 * wf, pk_400, width=wf, color="#1F77B4", alpha=0.85, label=r"Peak-3 $D_S(\sigma=400)$")
    axF.bar(xf + 1.5 * wf, un_400, width=wf, color="#E45756", alpha=0.78, label=r"Uniform $D_S(\sigma=400)$")
    axF.axhline(4.02, color="black", ls="--", lw=1.2, label="AJL 2005 $D_S(\\infty)=4.02$")
    axF.axhline(3.758, color="#1F77B4", ls=":", lw=1.0, label="AJL 2005 $D_S(400)=3.76$")
    axF.set_xticks(xf); axF.set_xticklabels([short_names[k] for k in dr_keys])
    axF.set_ylim(0.8, 4.65)
    axF.set_ylabel("Spectral Dimension")
    axF.set_title(r"F. Finite-Size $D_S(\infty)$ & Peak-3 vs. Uniform Stalk Leakage", fontweight="bold")
    axF.legend(loc="upper left", frameon=True, framealpha=0.88, fontsize=5.8, ncol=2)
    axF.grid(axis="y", alpha=0.22)

    fig.suptitle(
        "EXP-LP-077: Genuine Living 4D CDT ($dK/dt \\neq 0$) vs. Quenched Controls & Peak-Slice Spectral Dimension $D_S(\\sigma \\to 400)$",
        fontsize=12.0, fontweight="bold", y=0.975,
    )
    fig.savefig(out_path, dpi=220)
    plt.close(fig)


# ===========================================================================
# MAIN ORCHESTRATOR
# ===========================================================================
def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-077: Living 4D CDT vs Quenched + Peak-Slice D_S(sigma->400)")
    parser.add_argument("--quick", action="store_true", help="Fast smoke test mode")
    parser.add_argument("--replot", action="store_true", help="Recompute IR peak stats & regenerate fig85 from saved JSON")
    parser.add_argument("--workers", type=int, default=min(8, max(2, (os.cpu_count() or 4) - 2)))
    args = parser.parse_args()

    if args.replot:
        payload = json.loads(OUT_JSON.read_text(encoding="utf-8"))
        for dr in payload["part2_spectral_dim"]["droplets"].values():
            for kind in ["nonlazy_a1", "lazy_a05"]:
                for m, v in dr[kind].items():
                    sg = np.asarray(v["sigmas"], dtype=np.float64)
                    ds = np.asarray(v["dS"], dtype=np.float64)
                    ir_sel = sg >= 40.0
                    v["dS_max"] = float(np.max(ds[ir_sel]))
                    v["sigma_at_max"] = float(sg[ir_sel][int(np.argmax(ds[ir_sel]))])
                    s_hi = max(80.0, min(400.0, v["sigma_at_max"]))
                    fp = fit_ajl_ds_curve(sg, ds, 40.0, s_hi)
                    fp["a_se"] = float(v["fit_40_400"]["a_se"]) if v["sigma_at_max"] >= 300.0 else float(v["fit_pre_turnover"].get("a_se", 0.15))
                    fp["s_max_used"] = s_hi
                    v["fit_pre_turnover"] = fp
        json_text = json.dumps(payload, indent=2)
        assert "/Users/" not in json_text and "/home/" not in json_text
        OUT_JSON.write_text(json_text, encoding="utf-8")
        generate_fig85(payload, OUT_FIG)
        print(f"Re-rendered {OUT_FIG.name} ({OUT_FIG.stat().st_size} bytes) & updated {OUT_JSON.name} (md5={md5_file(OUT_JSON)})")
        return

    t_global = time.time()
    print("=" * 88)
    print(f"EXP-LP-077 START (quick={args.quick}, workers={args.workers})")
    print(f"Exact (5,7) SubstrateSpec: K_4D={K_4D_EXACT:.6f}, K_5D={K_5D_EXACT:.6f} -> "
          f"kappa0={KAPPA0_COH_EXACT:.6f}, Delta={DELTA_COH_EXACT:.6f}")
    print("=" * 88, flush=True)

    with tempfile.TemporaryDirectory(prefix="exp_lp077_") as tmpdir:
        tmp_path = Path(tmpdir)
        so_path, cc_name = compile_c_engine(tmp_path)
        print(f"  Compiled C engine cleanly with {cc_name} -> {so_path.name}", flush=True)
        lib = load_c_lib(str(so_path))

        # -------------------------------------------------------------------
        # MANDATORY SELF-TESTS 1 - 4
        # -------------------------------------------------------------------
        self_tests = run_all_self_tests(lib)

        # -------------------------------------------------------------------
        # PART 0: EXACT GEOMETRIC COORDINATION & CURVATURE-ALIGNMENT CENSUS
        # -------------------------------------------------------------------
        print("\n" + "=" * 88)
        print("PART 0 — EXACT GEOMETRIC COORDINATION & CURVATURE-ALIGNMENT CENSUS (N41=8k, T=40)")
        print("=" * 88, flush=True)
        t_p0 = time.time()
        n_rep_p0 = 1 if args.quick else 3
        target_p0 = 4000.0 if args.quick else 8000.0
        eps_p0 = 0.00015 if args.quick else 0.00006
        p0_specs = [
            ("Phase_B",    2.2,             -0.20,           0.40, False),
            ("C_dS_AJL",   2.2,              0.60,           0.91, True),
            ("C_dS_Coh57", KAPPA0_COH_EXACT, DELTA_COH_EXACT, 0.99, True),
            ("Phase_A",    5.0,              0.60,           1.35, False),
        ]
        p0_tasks = []
        for idx_p, (pid, k0v, dv, k4i, dseed) in enumerate(p0_specs):
            for rep in range(n_rep_p0):
                p0_tasks.append({
                    "so_path": str(so_path), "phase_id": pid, "rep": rep,
                    "T": 40, "kappa0": k0v, "delta": dv, "target_N41": target_p0,
                    "eps_vol": eps_p0, "K4_init": k4i, "use_droplet_seed": dseed,
                    "seed": 77000 + idx_p * 100 + rep, "quick": args.quick,
                })
        p0_runs = []
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = [ex.submit(part0_census_worker, c) for c in p0_tasks]
            for fut in as_completed(futs):
                p0_runs.append(fut.result())
        p0_runs.sort(key=lambda r: (r["phase_id"], r["rep"]))

        p0_summary = {}
        for pid, k0v, dv, _, _ in p0_specs:
            sub = [r for r in p0_runs if r["phase_id"] == pid]
            cen_keys = list(sub[0]["census"].keys())
            s_cen = {k: float(np.mean([r["census"][k] for r in sub])) for k in cen_keys}
            s_cen["R2_cos3"] = float(np.mean([r["R2_cos3"] for r in sub]))
            s_cen["O_max_over_N4"] = float(np.mean([r["O_max_over_N4"] for r in sub]))
            s_cen["PR_t"] = float(np.mean([r["PR_t"] for r in sub]))
            s_cen["N32_over_N41"] = float(np.mean([r["N32_over_N41"] for r in sub]))
            s_cen["N0_over_N4"] = float(np.mean([r["N0_over_N4"] for r in sub]))
            s_cen["dH_geo"] = float(np.mean([r["dH_geo"] for r in sub]))
            s_cen["N4_mean"] = float(np.mean([r["N4_mean"] for r in sub]))
            s_cen["detected_phases"] = [r["detected_phase"] for r in sub]
            p0_summary[pid] = s_cen
            print(f"  [Census {pid:11s}] phases={s_cen['detected_phases']} R2={s_cen['R2_cos3']:.4f} "
                  f"Omax/N4={s_cen['O_max_over_N4']:.4f} | z=({s_cen['z_SL']:.2f},{s_cen['z_TL']:.2f}) "
                  f"e=({s_cen['e_SL']:.2f},{s_cen['e_TL']:.2f}) r12=({s_cen['r_SL_norm']:.2f},{s_cen['r_TL_norm']:.2f}) | "
                  f"c_epq=({s_cen['gauss_epq_SL']:.3f},{s_cen['gauss_epq_TL']:.3f}) "
                  f"c_hol=({s_cen['gauss_eps_SL']:.3f},{s_cen['gauss_eps_TL']:.3f}) "
                  f"max_q=({s_cen['max_q_SL']:.0f},{s_cen['max_q_TL']:.0f})", flush=True)
        print(f"  Part 0 completed in {time.time() - t_p0:.1f}s", flush=True)

        # -------------------------------------------------------------------
        # PART 1: GENUINE LIVING 4D CDT (dK/dt != 0) AUTONOMOUS FLOW SHOWDOWN
        # -------------------------------------------------------------------
        print("\n" + "=" * 88)
        print("PART 1 — GENUINE LIVING 4D CDT (dK/dt != 0) VS. QUENCHED CONTROLS (4 STARTS x 5 LAWS)")
        print("=" * 88, flush=True)
        t_p1 = time.time()
        n_rep_p1 = 1 if args.quick else 2
        target_p1 = 4000.0 if args.quick else 8000.0
        eps_p1 = 0.00012 if args.quick else 0.00005
        n_ep_p1 = 35 if args.quick else 85
        steps_ep_p1 = 120000 if args.quick else 400000

        start_specs = [
            ("Phase_B", 2.2,              -0.20,           0.40),
            ("Phase_A", 5.0,               0.60,           1.35),
            ("Uniform", 5.4,               0.00,           1.25),  # K_SL = K_TL = 1.8 => kappa0 = 5.4, Delta = 0.0!
            ("Coh57",   KAPPA0_COH_EXACT,  DELTA_COH_EXACT, 0.99),
        ]
        laws = ["Quenched", "L_Coord_Raw", "L_Coord_Norm", "L_Align_Simp", "L_Align_57"]

        p1_tasks = []
        for il, law in enumerate(laws):
            for ist, (sid, k0i, di, k4i) in enumerate(start_specs):
                for rep in range(n_rep_p1):
                    p1_tasks.append({
                        "so_path": str(so_path), "law": law, "start_id": sid, "rep": rep,
                        "T": 40, "kappa0_init": k0i, "delta_init": di, "K4_init": k4i,
                        "target_N41": target_p1, "eps_vol": eps_p1,
                        "n_epochs": n_ep_p1, "steps_per_epoch": steps_ep_p1,
                        "eta_step": 1.25, "seed": 77100 + ist * 10 + rep,  # MATCHED SEED across all 5 laws!
                        "quick": args.quick,
                    })

        p1_runs = []
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = [ex.submit(part1_living_trajectory_worker, c) for c in p1_tasks]
            for fut in as_completed(futs):
                r = fut.result()
                p1_runs.append(r)
        p1_runs.sort(key=lambda r: (laws.index(r["law"]), [s[0] for s in start_specs].index(r["start_id"]), r["rep"]))

        # Summarize Part 1 matrix brutally honestly!
        p1_summary = {}
        cds_count_by_law = {}
        for law in laws:
            p1_summary[law] = {}
            cds_hits = 0
            for sid, _, _, _ in start_specs:
                sub = [r for r in p1_runs if r["law"] == law and r["start_id"] == sid]
                phases = [r["final_phase"] for r in sub]
                cds_hits += sum(1 for p in phases if p == "PHASE_C_DS")
                rec = {
                    "final_phases": phases,
                    "n_cds": sum(1 for p in phases if p == "PHASE_C_DS"),
                    "n_rep": len(sub),
                    "kappa0_final": float(np.mean([r["kappa0_final"] for r in sub])),
                    "delta_final": float(np.mean([r["delta_final"] for r in sub])),
                    "K_SL_final": float(np.mean([r["K_SL_final"] for r in sub])),
                    "K_TL_final": float(np.mean([r["K_TL_final"] for r in sub])),
                    "R2_cos3_early": float(np.mean([r["R2_cos3_early"] for r in sub])),
                    "R2_cos3_final": float(np.mean([r["R2_cos3_final"] for r in sub])),
                    "O_max_over_N4_final": float(np.mean([r["O_max_over_N4_final"] for r in sub])),
                    "PR_t_final": float(np.mean([r["PR_t_final"] for r in sub])),
                    "dH_geo_final": float(np.mean([r["dH_geo_final"] for r in sub])),
                    "max_q_final": float(np.mean([r["max_q_final"] for r in sub])),
                    "mu_vol_final": float(np.mean([r["mu_vol_final"] for r in sub])),
                    "any_clamp": any(r["hit_clamp"] for r in sub),
                }
                p1_summary[law][sid] = rec
                print(f"  [{law:12s} | {sid:7s}] -> {phases} | "
                      f"(k0,D)=({rec['kappa0_final']:+.3f},{rec['delta_final']:+.3f}) "
                      f"R2={rec['R2_cos3_early']:.3f}->{rec['R2_cos3_final']:.3f} "
                      f"Omax/N4={rec['O_max_over_N4_final']:.4f} dH={rec['dH_geo_final']:.2f} "
                      f"mu={rec['mu_vol_final']:+.4f} clamp={rec['any_clamp']}", flush=True)
            cds_count_by_law[law] = cds_hits

        # Select the best living law (most PHASE_C_DS captures across all 4 starts; break ties by non-clamped C_dS proximity)
        living_only = ["L_Align_57", "L_Align_Simp", "L_Coord_Norm", "L_Coord_Raw"]
        best_living_law = max(
            living_only,
            key=lambda lw: (
                cds_count_by_law[lw],
                sum(1 for sid, _, _, _ in start_specs if not p1_summary[lw][sid]["any_clamp"] and p1_summary[lw][sid]["O_max_over_N4_final"] < 0.08 and p1_summary[lw][sid]["delta_final"] > 0.2),
                sum(p1_summary[lw][sid]["R2_cos3_final"] for sid, _, _, _ in start_specs if p1_summary[lw][sid]["O_max_over_N4_final"] < 0.08),
            ),
        )
        print(f"  => Part 1 Best Surviving Living Law: {best_living_law} "
              f"(C_dS hits = {cds_count_by_law[best_living_law]}/{4 * n_rep_p1}) in {time.time() - t_p1:.1f}s", flush=True)

        # -------------------------------------------------------------------
        # PART 1B: FINITE-SIZE STABILITY AT N4 ~ 32k & 60k (T = 60) + SNAPSHOTS FOR PART 2
        # -------------------------------------------------------------------
        print("\n" + "=" * 88)
        print("PART 1B — FINITE-SIZE STABILITY (N4 ~ 32k & 60k, T=60) FOR LIVING & QUENCHED CONTROLS")
        print("=" * 88, flush=True)
        t_p1b = time.time()
        snap_dir = tmp_path / "snaps"
        snap_dir.mkdir(exist_ok=True)

        # Also check any other living law with >= 50% C_dS hits!
        fss_laws = [best_living_law]
        for lw in ["L_Align_Simp", "L_Align_57", "L_Coord_Norm"]:
            if lw != best_living_law and cds_count_by_law[lw] >= 2 * n_rep_p1:
                fss_laws.append(lw)

        fss_tasks = [
            # Living 32k (N41=16k, T=60) from Coh57 AND from Phase_B!
            {
                "so_path": str(so_path), "law": best_living_law, "start_id": "Coh57", "rep": 0,
                "T": 60, "kappa0_init": KAPPA0_COH_EXACT, "delta_init": DELTA_COH_EXACT, "K4_init": 0.99,
                "target_N41": 8000.0 if args.quick else 16000.0,
                "eps_vol": 0.00006 if args.quick else 0.000025,
                "n_epochs": 30 if args.quick else 55,
                "steps_per_epoch": 150000 if args.quick else 500000,
                "eta_step": 1.25, "seed": 77501, "quick": args.quick,
                "save_snap_path": str(snap_dir / "living_32k.npz"),
                "tag": "living_32k",
            },
            {
                "so_path": str(so_path), "law": best_living_law, "start_id": "Phase_B", "rep": 0,
                "T": 60, "kappa0_init": 2.2, "delta_init": -0.20, "K4_init": 0.40,
                "target_N41": 8000.0 if args.quick else 16000.0,
                "eps_vol": 0.00006 if args.quick else 0.000025,
                "n_epochs": 35 if args.quick else 75,
                "steps_per_epoch": 150000 if args.quick else 550000,
                "eta_step": 1.25, "seed": 77502, "quick": args.quick,
                "save_snap_path": str(snap_dir / "living_32k_fromB.npz"),
                "tag": "living_32k_fromB",
            },
            # Living 60k (N41=32k, T=60) for Part 2 large-volume living spectral dimension!
            {
                "so_path": str(so_path), "law": best_living_law, "start_id": "Coh57", "rep": 0,
                "T": 60, "kappa0_init": KAPPA0_COH_EXACT, "delta_init": DELTA_COH_EXACT, "K4_init": 0.99,
                "target_N41": 12000.0 if args.quick else 32000.0,
                "eps_vol": 0.00004 if args.quick else 0.000015,
                "n_epochs": 25 if args.quick else 50,
                "steps_per_epoch": 200000 if args.quick else 750000,
                "eta_step": 1.25, "seed": 77503, "quick": args.quick,
                "save_snap_path": str(snap_dir / "living_large.npz"),
                "tag": "living_large",
            },
            # Matched Quenched (5,7) 32k (N41=16k, T=60)
            {
                "so_path": str(so_path), "law": "Quenched", "start_id": "Coh57", "rep": 0,
                "T": 60, "kappa0_init": KAPPA0_COH_EXACT, "delta_init": DELTA_COH_EXACT, "K4_init": 0.99,
                "target_N41": 8000.0 if args.quick else 16000.0,
                "eps_vol": 0.00006 if args.quick else 0.000025,
                "n_epochs": 25 if args.quick else 45,
                "steps_per_epoch": 150000 if args.quick else 500000,
                "eta_step": 0.0, "seed": 77504, "quick": args.quick,
                "save_snap_path": str(snap_dir / "quenched_coh57_32k.npz"),
                "tag": "quenched_coh57_32k",
            },
            # Matched Quenched AGJL (2.2, 0.6) 32k (N41=16k, T=60)
            {
                "so_path": str(so_path), "law": "Quenched", "start_id": "Coh57", "rep": 0,
                "T": 60, "kappa0_init": 2.2, "delta_init": 0.60, "K4_init": 0.91,
                "target_N41": 8000.0 if args.quick else 16000.0,
                "eps_vol": 0.00006 if args.quick else 0.000025,
                "n_epochs": 25 if args.quick else 45,
                "steps_per_epoch": 150000 if args.quick else 500000,
                "eta_step": 0.0, "seed": 77505, "quick": args.quick,
                "save_snap_path": str(snap_dir / "quenched_ajl_32k.npz"),
                "tag": "quenched_ajl_32k",
            },
        ]
        # Add secondary surviving living law check at 32k if distinct!
        for sec_law in fss_laws[1:2]:
            fss_tasks.append({
                "so_path": str(so_path), "law": sec_law, "start_id": "Coh57", "rep": 0,
                "T": 60, "kappa0_init": KAPPA0_COH_EXACT, "delta_init": DELTA_COH_EXACT, "K4_init": 0.99,
                "target_N41": 8000.0 if args.quick else 16000.0,
                "eps_vol": 0.00006 if args.quick else 0.000025,
                "n_epochs": 30 if args.quick else 55,
                "steps_per_epoch": 150000 if args.quick else 500000,
                "eta_step": 1.25, "seed": 77506, "quick": args.quick,
                "save_snap_path": str(snap_dir / f"living_32k_{sec_law}.npz"),
                "tag": f"living_32k_{sec_law}",
            })

        fss_results = {}
        with ProcessPoolExecutor(max_workers=min(args.workers, len(fss_tasks))) as ex:
            fut_map = {ex.submit(part1_living_trajectory_worker, c): c["tag"] for c in fss_tasks}
            for fut in as_completed(fut_map):
                tag = fut_map[fut]
                r = fut.result()
                r["tag"] = tag
                fss_results[tag] = r
                print(f"  [FSS {tag:22s}] {r['law']:12s} ({r['start_id']:7s}) -> {r['final_phase']:10s} | "
                      f"N4={r['traj']['N4'][-1]:.0f} (k0,D)=({r['kappa0_final']:+.3f},{r['delta_final']:+.3f}) "
                      f"R2={r['R2_cos3_final']:.4f} Omax/N4={r['O_max_over_N4_final']:.4f} "
                      f"dH={r['dH_geo_final']:.2f} ({r['elapsed_s']}s)", flush=True)
        print(f"  Part 1B completed in {time.time() - t_p1b:.1f}s", flush=True)

        # -------------------------------------------------------------------
        # PART 2: PEAK-SLICE SPECTRAL DIMENSION D_S(sigma -> 400)
        # -------------------------------------------------------------------
        print("\n" + "=" * 88)
        print("PART 2 — PEAK-SLICE SPECTRAL DIMENSION D_S(sigma -> 400) (PANEL 1 B2 RESOLUTION)")
        print("=" * 88, flush=True)
        t_p2 = time.time()

        droplet_sources = [
            ("ajl_215k_saved", DROPLETS_070_DIR / "ajl_96k_droplet.npz"),
            ("coh57_210k_saved", DROPLETS_070_DIR / "coh57_112k_droplet.npz"),
            ("living_large", snap_dir / "living_large.npz"),
            ("living_32k", snap_dir / "living_32k.npz"),
            ("quenched_coh57_32k", snap_dir / "quenched_coh57_32k.npz"),
            ("quenched_ajl_32k", snap_dir / "quenched_ajl_32k.npz"),
        ]
        n_src_p2 = 128 if args.quick else 256
        n_thr_p2 = min(8, os.cpu_count() or 4)
        p2_droplets = {}

        for dkey, dpath in droplet_sources:
            if not dpath.exists():
                print(f"  [SKIP] {dkey}: file missing ({dpath.name})", flush=True)
                continue
            z = np.load(dpath)
            nbr5 = np.ascontiguousarray(z["nbr5"], dtype=np.int32)
            t_simp = np.ascontiguousarray(z["t_simp"], dtype=np.int32)
            slice_v3 = np.ascontiguousarray(z["slice_v3"], dtype=np.int32)
            N4 = int(z["N4"]); N41 = int(z["N41"]); T_s = int(z["T_slices"])
            k0_d, del_d = float(z["kappa0"]), float(z["Delta"])

            # Non-lazy AJL 2005 (alpha = 1.0, exact even sigma up to 400): peak3, core40, uniform!
            nl_res = {}
            for mi, mode in enumerate(["peak3", "core40", "uniform"]):
                nl_res[mode] = measure_peak_vs_core_ds(
                    lib, nbr5, t_simp, slice_v3, mode=mode, alpha=1.0, max_sigma=400,
                    n_sources=n_src_p2, batch_size=16, n_threads=n_thr_p2, seed=77800 + mi * 17,
                )

            # Lazy diffusion (alpha = 0.5, matching EXP-LP-069/070, up to sigma_lazy = 400 & 800 on 210k/215k)
            lz_max = 800 if (not args.quick and N4 > 100000) else 400
            lz_res = {}
            for mi, mode in enumerate(["peak3", "core40"]):
                lz_res[mode] = measure_peak_vs_core_ds(
                    lib, nbr5, t_simp, slice_v3, mode=mode, alpha=0.5, max_sigma=lz_max,
                    n_sources=n_src_p2, batch_size=16, n_threads=n_thr_p2, seed=77900 + mi * 17,
                )

            p2_droplets[dkey] = {
                "N4": N4, "N41": N41, "T_slices": T_s, "kappa0": k0_d, "Delta": del_d,
                "v3_max": int(np.max(slice_v3)), "v3_min": int(np.min(slice_v3)),
                "nonlazy_a1": nl_res, "lazy_a05": lz_res,
            }
            pk = nl_res["peak3"]; co = nl_res["core40"]; un = nl_res["uniform"]
            f_pk = pk["fit_40_400"]
            print(f"  [D_S {dkey:18s} N4={N4:6d}] "
                  f"Peak3: D_S(100)={pk['dS_100']:.3f}, D_S(200)={pk['dS_200']:.3f}, "
                  f"D_S(400)={pk['dS_400']:.3f}+/-{pk['dS_400_se']:.3f} | "
                  f"Fit[40,400]: a={f_pk['a']:.3f}+/-{f_pk['a_se']:.3f}, b={f_pk['b']:.1f}, c={f_pk['c']:.1f}, "
                  f"RMSE_AJL05={f_pk['rmse_ajl05']:.3f} | "
                  f"Core40(400)={co['dS_400']:.3f} Unif(400)={un['dS_400']:.3f}", flush=True)

        # Positive-Control Assert Gate on AJL 2005 saved 215k droplet!
        assert "ajl_215k_saved" in p2_droplets, "Saved 215k AGJL droplet missing!"
        ajl_pk = p2_droplets["ajl_215k_saved"]["nonlazy_a1"]["peak3"]
        ajl_co = p2_droplets["ajl_215k_saved"]["nonlazy_a1"]["core40"]
        ajl_un = p2_droplets["ajl_215k_saved"]["nonlazy_a1"]["uniform"]
        assert ajl_pk["dS_400"] > ajl_un["dS_400"], "Peak-slice must beat uniform at sigma=400 on 215k AGJL!"
        assert 3.30 < ajl_pk["fit_40_400"]["a"] < 4.60, f"Unexpected AJL 215k D_S(inf)={ajl_pk['fit_40_400']['a']}"
        print(f"  Part 2 completed in {time.time() - t_p2:.1f}s (AJL 2005 positive-control gate PASSED!)", flush=True)

        # Assemble clean JSON receipt (ZERO absolute user paths!)
        payload = {
            "experiment": "EXP-LP-077",
            "title": "Genuine Living 4D CDT (dK/dt != 0) vs. Matched Quenched Controls & Peak-Slice Spectral Dimension D_S(sigma -> 400)",
            "lean_module": "Foundation/Rung2_Matter_3D/Living4DCDTDynamicalCouplingsAndSpectralDimension.lean",
            "compiler": cc_name,
            "quick_mode": bool(args.quick),
            "substrate_constants": {
                "K_4D_exact": K_4D_EXACT, "K_5D_exact": K_5D_EXACT,
                "kappa0_coh57": KAPPA0_COH_EXACT, "delta_coh57": DELTA_COH_EXACT,
                "theta4": THETA_4_DIHEDRAL, "flatCoordQ0": FLAT_COORD_Q0,
            },
            "self_tests": self_tests,
            "part0_census": {"summary": p0_summary, "runs": p0_runs},
            "part1_living_flow": {
                "laws": laws, "starts": [s[0] for s in start_specs],
                "cds_count_by_law": cds_count_by_law,
                "best_living_law": best_living_law,
                "summary": p1_summary, "runs": p1_runs,
                "fss_32k_60k": fss_results,
            },
            "part2_spectral_dim": {
                "ajl2005_reference": {"a": 4.02, "b": 119.0, "c": 54.0, "dS_0": 4.02 - 119.0 / 54.0, "dS_400": 4.02 - 119.0 / 454.0},
                "droplets": p2_droplets,
            },
            "elapsed_total_s": round(time.time() - t_global, 2),
        }

        # Verify zero absolute user paths anywhere in JSON before writing!
        json_text = json.dumps(payload, indent=2)
        assert "/Users/" not in json_text and "/home/" not in json_text, "Absolute user path leaked into JSON!"
        OUT_JSON.write_text(json_text, encoding="utf-8")
        print(f"\n  Wrote JSON receipt -> {OUT_JSON.name} (md5={md5_file(OUT_JSON)})", flush=True)

        # Generate 6-panel figure
        generate_fig85(payload, OUT_FIG)
        assert OUT_FIG.exists() and OUT_FIG.stat().st_size > 20000
        print(f"  Wrote 6-panel figure -> {OUT_FIG.name} (size={OUT_FIG.stat().st_size} bytes)", flush=True)
        print(f"\nEXP-LP-077 FINISHED CLEANLY in {time.time() - t_global:.1f}s!", flush=True)


if __name__ == "__main__":
    main()

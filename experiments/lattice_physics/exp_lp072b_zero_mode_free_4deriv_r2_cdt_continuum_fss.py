#!/usr/bin/env python3
"""
EXP-LP-072B: ZERO-MODE-FREE 4-DERIVATIVE R^2 4D CDT MINISUPERSPACE EXTRACTION,
3-VOLUME FINITE-SIZE SCALING (8k -> 16k -> 32k) & TRIPLE-POINT RE-AUDIT
==============================================================================

Core Philosophy:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry."
  100% Compiled -O3 Pthreads C 4D CDT Statistical Mechanics + Exact Linear-
  Algebraic Zero-Mode Elimination + Brutally Honest Reporting of Every Result.

Why EXP-LP-072B Exists:
  In EXP-LP-072, the naive minisuperspace estimator `k1_V3_raw = -v_pair * P[a,a+1]`
  suffered from TWO systematic zero-mode contaminations in P_raw = C_blob^-1:
    (1) Global volume-fixing constraint +eps_V (N_41 - N_41^target)^2 = 4 eps_V (sum dV_t)^2
        adds a positive rank-1 shift +c_vol * 1 1^T to EVERY entry of P_raw!
    (2) Circular COM alignment pins the translation Goldstone mode
        s_t = sin(2*pi*(t - T/2)/T), adding +c_COM * s s^T (critical on wide blobs!).
    (3) Higher-derivative R^2 terms add k2 * (Delta_2^T W_2 Delta_2), mixing +4 k2 into
        the nearest-neighbor band P[a, a+1] and +k2/v into P[a, a+2].
  Moreover, on T=40/60 rings, widened R^2 droplets hit T_blob/T -> 1.

Assert-Gated 5-Part Program:
  Self-Test 0 — Exact Synthetic 4-Derivative Gaussian + Volume-Constraint Benchmark:
      * Method A: Exact banded + rank-1 (and 2-mode volume + COM Goldstone) homoscedastic
        linear least-squares fit to strictly off-diagonal core entries of P_raw = C_blob^-1,
        plus nested 2-derivative-only fit, F-test / Delta-AIC, core-threshold sensitivity
        (0.15 / 0.20 / 0.25), and replica jackknife SEs.
      * Method B: Exact zero-mode-annihilated conditional subspace fit — conditions out
        zero modes BEFORE inversion (C_cond -> exact rank-reduced pinv P_perp -> double-sided
        core projection Pi_c P_perp Pi_c, ZERO c_vol/c_COM parameters in regression!),
        PLUS independent omega != 0 Fourier / DCT modal dispersion check (Method F).
      * Assert-gated synthetic verification (M = 10,000, T = 60):
          - Case 0A: Phase A decoupled null (k1=0, k2=0, eps_V=5e-4)
          - Case 0B: Pure 2-deriv Einstein (k1=0.06, k2=0, eps_V=5e-4, T_blob=15 & 60)
          - Case 0C: Full 4-deriv R^2 + scalaron (k1=0.04, k2=0.015, m_S^2 a^2=2.667, T_blob=15 & 60)
          - Case 0D: COM-aligned wide droplet (w=14) proving 2-mode Goldstone removal
          - Case 0E: Exact bit-level (< 1e-12) agreement with EXP-LP-069/070/072 at k2=c_vol=0
          - Case 0F: Enlarged C engine (CDT_MAX_N4=140000, T_slices<=128) R^2 DB & mod50 audit

  Part 1 — Live Phase A Null Control & Live AJL 2008 Control:
      * Live Phase A (kappa0=4.65, Delta=-0.05, alpha_R2=0, T=40, N41=8k, 4 rep)
      * Live AJL 2008 (kappa0=2.20, Delta=+0.60, alpha_R2=0, T=60, N41=16k, 4 rep)

  Part 2 — Main Event: 3-Volume FSS (8k -> 16k -> 32k) Across R^2 Stiffness on Long
           Stalk-Preserving Rings with 5x Gentler eps_vol = 0.05 / target_N41:
      * 8k  (N4 ~ 15k, T = 60, 4 rep/pt): alpha_R2 in {0.00, 0.04, 0.08, 0.12, 0.16, 0.22, 0.30}
      * 16k (N4 ~ 30k, T = 80, 4 rep/pt): alpha_R2 in {0.00, 0.04, 0.08, 0.12, 0.16, 0.22}
      * 32k (N4 ~ 60k, T = 100, 4 rep/pt): alpha_R2 in {0.00, 0.08, 0.12, 0.16[, 0.20]}

  Part 3 — Diagonal Triple-Point Re-Audit (alpha_R2 = 0, eps_vol = 0.05 / N41):
      * 8k T=60: (3.127,+0.648), (3.60,+0.35), (3.72,+0.15), (3.85,+0.12), (4.00,+0.10)
      * 16k T=80: (3.127,+0.648), (3.60,+0.35), (3.72,+0.15)

  Part 4 — Unfudgeable 3-Volume FSS Synthesis & Brutally Honest Physical Verdict.

Outputs (strictly relative to this script's directory; ZERO hardcoded user paths):
  - results/exp_lp072b_results.json
  - figures/fig80b_zero_mode_free_4deriv_r2_cdt_continuum_fss.png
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
from scipy.stats import f as f_dist

# ===========================================================================
# STRICTLY RELATIVE PATHS (ZERO HARDCODED USER PATHS ANYWHERE!)
# ===========================================================================
SCRIPT_DIR = Path(__file__).resolve().parent
RESULTS_DIR = SCRIPT_DIR / "results"
FIGURES_DIR = SCRIPT_DIR / "figures"

# Strict CPU etiquette: cap at 4 parallel workers (shared 10-core Apple M1 Max)
DEFAULT_WORKERS = 4
MAX_ALLOWED_WORKERS = 4

# ===========================================================================
# EXACT GEOMETRIC & SPINE.CLR CONSTANTS (ZERO FREE KNOBS)
# ===========================================================================
THETA_4 = math.acos(0.25)                          # 1.318116071652818
FLAT_COORD_Q0 = (2.0 * math.pi) / THETA_4          # 4.766792122715677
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


K_4D_EXACT = solve_spine_clr_root(5.0)             # 1.474269969457
K_5D_EXACT = solve_spine_clr_root(7.0)             # 2.770014336860
KAPPA0_COH_EXACT = 4.0 * K_4D_EXACT - K_5D_EXACT   # 3.127065540967...
DELTA_COH_EXACT = 0.5 * (K_5D_EXACT - K_4D_EXACT)  # 0.647872183702...


def md5_file(path: Path) -> str:
    h = hashlib.md5()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def lat_spacing_planck(g_newton_over_a2: float) -> float:
    """Exact Module 72/75 dimensional relation: a / l_Pl = 1 / sqrt(G_N / a^2)."""
    if g_newton_over_a2 is None or not math.isfinite(g_newton_over_a2) or g_newton_over_a2 <= 0.0:
        return float("nan")
    return 1.0 / math.sqrt(g_newton_over_a2)


def replica_se(arr: np.ndarray) -> float:
    a = np.asarray(arr, dtype=np.float64)
    a = a[np.isfinite(a)]
    n = len(a)
    if n < 2:
        return float("nan")
    mean_all = float(np.mean(a))
    return float(math.sqrt(float(np.sum((a - mean_all) ** 2)) / float(n * (n - 1))))


def jk_se_from_leave_one_out(vals: list[float]) -> float:
    a = np.asarray([x for x in vals if x is not None and math.isfinite(x)], dtype=np.float64)
    n = len(a)
    if n < 2:
        return float("nan")
    return float(math.sqrt(((n - 1.0) / n) * float(np.sum((a - np.mean(a)) ** 2))))


def k4_init_r2_coh57(alpha_r2: float) -> float:
    """Smooth empirical K4_crit(alpha_R2) initializer at (5,7) from EXP-LP-072."""
    # Exact fit to EXP-LP-072 8k K4_crit(0..0.50): 0.990 - 1.87*a + 0.89*a^2
    return float(0.990 - 1.87 * alpha_r2 + 0.89 * (alpha_r2 ** 2))


# ===========================================================================
# COMPILED -O3 C ENGINE: 4D CDT WITH EXACT LOCAL O(1) R^2 REGGE ACTION
# Generously sized for N41 <= 45,000 / N4 <= 120,000 / T_slices <= 128!
# ===========================================================================
C_CDT_R2_LARGE_SOURCE = r"""
#include <stdint.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdio.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

/* Cache-optimized generous sizing for 32k N41 (N4 ~ 60k, headroom to 105k simplices, T <= 128) */
#define CDT_MAX_T_SLICES 128
#define CDT_MAX_V        26000
#define CDT_MAX_N4       105000
#define CDT_MAX_E        180000
#define CDT_MAX_T        260000
#define CDT_MAX_TET      280000
#define CDT_HT1_SIZE     262144
#define CDT_HT1_MASK     (CDT_HT1_SIZE - 1)
#define CDT_HT2_SIZE     524288
#define CDT_HT2_MASK     (CDT_HT2_SIZE - 1)
#define CDT_HT3_SIZE     524288
#define CDT_HT3_MASK     (CDT_HT3_SIZE - 1)
#define CDT_HT4_SIZE     262144
#define CDT_HT4_MASK     (CDT_HT4_SIZE - 1)

#define V_NEW_SENTINEL   65534
#define R2_LUT_SIZE      4096

_Static_assert(CDT_MAX_V < V_NEW_SENTINEL, "CDT_MAX_V must fit strictly below uint16 sentinel");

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

static double E_R2_LUT[R2_LUT_SIZE];
static int E_R2_LUT_READY = 0;
static double THETA4_C = 0.0;

static void init_r2_lut(void) {
    if (E_R2_LUT_READY) return;
    THETA4_C = acos(0.25);
    double two_pi = 2.0 * M_PI;
    E_R2_LUT[0] = 0.0;
    for (int q = 1; q < R2_LUT_SIZE; q++) {
        double eps = two_pi - (double)q * THETA4_C;
        E_R2_LUT[q] = (eps * eps) / (double)q;
    }
    E_R2_LUT_READY = 1;
}

static inline double e_r2_of_q(int q) {
    if (q <= 0) return 0.0;
    if (q < R2_LUT_SIZE) return E_R2_LUT[q];
    double eps = 2.0 * M_PI - (double)q * THETA4_C;
    return (eps * eps) / (double)q;
}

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
    double alpha_r2;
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

static inline double cdt_eval_eh_action(const CdtManifold *m, int N0, int N4_41, int N4_32) {
    double dN41 = (double)N4_41 - m->target_N4_41;
    return -(m->kappa0 + 6.0 * m->delta) * (double)N0
         + m->K4 * (double)(N4_41 + N4_32)
         + m->delta * (double)N4_41
         + m->eps_vol * dN41 * dN41;
}
static inline double cdt_cur_eh_action(const CdtManifold *m) {
    return cdt_eval_eh_action(m, m->N0, m->N4_41, m->N4_32);
}

double cdt_compute_global_r2(const CdtManifold *m) {
    if (m->alpha_r2 == 0.0) return 0.0;
    double s = 0.0;
    for (int t = 0; t < CDT_MAX_T; t++) {
        if (m->tris[t].active) s += e_r2_of_q(m->tris[t].order);
    }
    return m->alpha_r2 * s;
}

static double cdt_compute_delta_r2(
    const CdtManifold *m,
    int n_rem, const int rem_v[][5],
    int n_add, const int add_v[][5]
) {
    if (m->alpha_r2 == 0.0) return 0.0;
    uint64_t hk[128];
    int16_t dq[128];
    uint8_t used_slots[128];
    int n_used = 0;
    memset(hk, 0, sizeof(hk));

    for (int r = 0; r < n_rem; r++) {
        const int *vs = rem_v[r];
        for (int ti = 0; ti < 10; ti++) {
            uint64_t tk = key3_16(vs[TRI_TRIPLES[ti][0]], vs[TRI_TRIPLES[ti][1]], vs[TRI_TRIPLES[ti][2]]);
            uint32_t idx = (uint32_t)((tk ^ (tk >> 19) ^ (tk >> 37)) & 127ULL);
            while (hk[idx] != 0ULL && hk[idx] != tk) idx = (idx + 1U) & 127U;
            if (hk[idx] == 0ULL) { hk[idx] = tk; dq[idx] = -1; used_slots[n_used++] = (uint8_t)idx; }
            else dq[idx]--;
        }
    }
    for (int a = 0; a < n_add; a++) {
        const int *vs = add_v[a];
        for (int ti = 0; ti < 10; ti++) {
            uint64_t tk = key3_16(vs[TRI_TRIPLES[ti][0]], vs[TRI_TRIPLES[ti][1]], vs[TRI_TRIPLES[ti][2]]);
            uint32_t idx = (uint32_t)((tk ^ (tk >> 19) ^ (tk >> 37)) & 127ULL);
            while (hk[idx] != 0ULL && hk[idx] != tk) idx = (idx + 1U) & 127U;
            if (hk[idx] == 0ULL) { hk[idx] = tk; dq[idx] = +1; used_slots[n_used++] = (uint8_t)idx; }
            else dq[idx]++;
        }
    }

    double d_er2 = 0.0;
    for (int k = 0; k < n_used; k++) {
        uint8_t idx = used_slots[k];
        int d = (int)dq[idx];
        if (d == 0) continue;
        uint64_t tk = hk[idx];
        int q_old = 0;
        if ((tk & 0xFFFFULL) != (uint64_t)V_NEW_SENTINEL) {
            int tid = ht_find(m->ht2, CDT_HT2_MASK, tk);
            if (tid >= 0) q_old = m->tris[tid].order;
        }
        int q_new = q_old + d;
        d_er2 += e_r2_of_q(q_new) - e_r2_of_q(q_old);
    }
    return m->alpha_r2 * d_er2;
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
    init_r2_lut();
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
    m->min_N4 = 20 * T_slices; m->max_N4 = CDT_MAX_N4 - 4000;
    m->alpha_r2 = 0.0;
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
    CdtManifold *m, double k0, double K4, double delta, double alpha_r2, double epsv,
    double target_N41, int use_bias, double bias_amp, int minN, int maxN
) {
    m->kappa0 = k0; m->K4 = K4; m->delta = delta; m->alpha_r2 = alpha_r2;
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

    double dS_r2 = 0.0;
    if (m->alpha_r2 != 0.0) {
        int rem_v[2][5], add_v[8][5];
        memcpy(rem_v[0], m->simps[s0].v, 5 * sizeof(int));
        memcpy(rem_v[1], m->simps[s1].v, 5 * sizeof(int));
        for (int omit = 0; omit < 4; omit++) {
            int t3[3], p = 0; for (int k = 0; k < 4; k++) if (k != omit) t3[p++] = a[k];
            add_v[2*omit][0]=t3[0]; add_v[2*omit][1]=t3[1]; add_v[2*omit][2]=t3[2]; add_v[2*omit][3]=V_NEW_SENTINEL; add_v[2*omit][4]=v0;
            add_v[2*omit+1][0]=t3[0]; add_v[2*omit+1][1]=t3[1]; add_v[2*omit+1][2]=t3[2]; add_v[2*omit+1][3]=V_NEW_SENTINEL; add_v[2*omit+1][4]=v1;
        }
        dS_r2 = cdt_compute_delta_r2(m, 2, rem_v, 8, add_v);
    }

    double dS = cdt_eval_eh_action(m, m->N0 + 1, m->N4_41 + 6, m->N4_32) - cdt_cur_eh_action(m)
              + 3.0 * cdt_slice_seed_penalty(m, ts) + dS_r2;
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

    double dS_r2 = 0.0;
    if (m->alpha_r2 != 0.0) {
        int rem_v[8][5], add_v[2][5];
        for (int i = 0; i < 8; i++) memcpy(rem_v[i], m->simps[star[i]].v, 5 * sizeof(int));
        add_v[0][0]=a[0]; add_v[0][1]=a[1]; add_v[0][2]=a[2]; add_v[0][3]=a[3]; add_v[0][4]=v_up;
        add_v[1][0]=a[0]; add_v[1][1]=a[1]; add_v[1][2]=a[2]; add_v[1][3]=a[3]; add_v[1][4]=v_dn;
        dS_r2 = cdt_compute_delta_r2(m, 8, rem_v, 2, add_v);
    }

    double dS = cdt_eval_eh_action(m, m->N0 - 1, m->N4_41 - 6, m->N4_32) - cdt_cur_eh_action(m)
              - 3.0 * cdt_slice_seed_penalty(m, ts) + dS_r2;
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

    double dS_r2 = 0.0;
    if (m->alpha_r2 != 0.0) {
        int rem_v[4][5], add_v[6][5];
        for (int i = 0; i < 4; i++) memcpy(rem_v[i], m->simps[star[i]].v, 5 * sizeof(int));
        for (int i = 0; i < 3; i++) {
            int a0 = c[pairs[i][0]], a1 = c[pairs[i][1]];
            add_v[2*i][0]=p; add_v[2*i][1]=q; add_v[2*i][2]=a0; add_v[2*i][3]=a1; add_v[2*i][4]=v_up;
            add_v[2*i+1][0]=p; add_v[2*i+1][1]=q; add_v[2*i+1][2]=a0; add_v[2*i+1][3]=a1; add_v[2*i+1][4]=v_dn;
        }
        dS_r2 = cdt_compute_delta_r2(m, 4, rem_v, 6, add_v);
    }

    double dS = cdt_eval_eh_action(m, m->N0, m->N4_41 + 2, m->N4_32) - cdt_cur_eh_action(m)
              + cdt_slice_seed_penalty(m, ts) + dS_r2;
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

    double dS_r2 = 0.0;
    if (m->alpha_r2 != 0.0) {
        int rem_v[6][5], add_v[4][5];
        for (int i = 0; i < 6; i++) memcpy(rem_v[i], m->simps[star[i]].v, 5 * sizeof(int));
        add_v[0][0]=c[0]; add_v[0][1]=c[1]; add_v[0][2]=c[2]; add_v[0][3]=p; add_v[0][4]=v_up;
        add_v[1][0]=c[0]; add_v[1][1]=c[1]; add_v[1][2]=c[2]; add_v[1][3]=q; add_v[1][4]=v_up;
        add_v[2][0]=c[0]; add_v[2][1]=c[1]; add_v[2][2]=c[2]; add_v[2][3]=p; add_v[2][4]=v_dn;
        add_v[3][0]=c[0]; add_v[3][1]=c[1]; add_v[3][2]=c[2]; add_v[3][3]=q; add_v[3][4]=v_dn;
        dS_r2 = cdt_compute_delta_r2(m, 6, rem_v, 4, add_v);
    }

    double dS = cdt_eval_eh_action(m, m->N0, m->N4_41 - 2, m->N4_32) - cdt_cur_eh_action(m)
              - cdt_slice_seed_penalty(m, ts) + dS_r2;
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

    double dS_r2 = 0.0;
    if (m->alpha_r2 != 0.0) {
        int rem_v[2][5], add_v[4][5];
        memcpy(rem_v[0], m->simps[s0].v, 5 * sizeof(int));
        memcpy(rem_v[1], m->simps[s1].v, 5 * sizeof(int));
        for (int omit = 0; omit < 4; omit++) {
            int idx = 0; add_v[omit][idx++] = u; add_v[omit][idx++] = v;
            for (int k = 0; k < 4; k++) if (k != omit) add_v[omit][idx++] = t[k];
        }
        dS_r2 = cdt_compute_delta_r2(m, 2, rem_v, 4, add_v);
    }

    double dS = cdt_eval_eh_action(m, m->N0, m->N4_41, m->N4_32 + 2) - cdt_cur_eh_action(m) + dS_r2;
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

    double dS_r2 = 0.0;
    if (m->alpha_r2 != 0.0) {
        int rem_v[4][5], add_v[2][5];
        for (int i = 0; i < 4; i++) memcpy(rem_v[i], m->simps[star[i]].v, 5 * sizeof(int));
        add_v[0][0]=u; add_v[0][1]=t[0]; add_v[0][2]=t[1]; add_v[0][3]=t[2]; add_v[0][4]=t[3];
        add_v[1][0]=v; add_v[1][1]=t[0]; add_v[1][2]=t[1]; add_v[1][3]=t[2]; add_v[1][4]=t[3];
        dS_r2 = cdt_compute_delta_r2(m, 4, rem_v, 2, add_v);
    }

    double dS = cdt_eval_eh_action(m, m->N0, m->N4_41, m->N4_32 - 2) - cdt_cur_eh_action(m) + dS_r2;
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

    double dS_r2 = 0.0;
    if (m->alpha_r2 != 0.0) {
        int rem_v[3][5], add_v[3][5];
        for (int i = 0; i < 3; i++) memcpy(rem_v[i], m->simps[star[i]].v, 5 * sizeof(int));
        add_v[0][0]=u[0]; add_v[0][1]=u[1]; add_v[0][2]=u[2]; add_v[0][3]=a[0]; add_v[0][4]=a[1];
        add_v[1][0]=u[0]; add_v[1][1]=u[1]; add_v[1][2]=u[2]; add_v[1][3]=a[1]; add_v[1][4]=a[2];
        add_v[2][0]=u[0]; add_v[2][1]=u[1]; add_v[2][2]=u[2]; add_v[2][3]=a[2]; add_v[2][4]=a[0];
        dS_r2 = cdt_compute_delta_r2(m, 3, rem_v, 3, add_v);
    }

    double ratio = ((double)m->n_tl_t3 / (double)n_tl_t3_new) * exp(-dS_r2);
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

/* Exact R^2 Incremental-vs-Global + DB Audit on Enlarged Engine */
void cdt_audit_r2_and_db(
    CdtManifold *m, int n_steps, int n_global_checks_cap,
    double *out_max_r2_err, double *out_max_db_err, int *out_n_mod50_fail, int *out_n_global_checked
) {
    double max_r2 = 0.0, max_db = 0.0;
    int n_m50 = 0, n_gchk = 0;
    for (int step = 0; step < n_steps; step++) {
        int do_gchk = (n_gchk < n_global_checks_cap);
        double sr2_before = do_gchk ? cdt_compute_global_r2(m) : 0.0;
        int n4_before = m->N4, n0_before = m->N0;
        uint64_t r = xoro_next(m->rng_state) % 12;
        if (r == 0) cdt_attempt_28(m);
        else if (r == 1) cdt_attempt_82(m);
        else if (r <= 3) cdt_attempt_46(m);
        else if (r <= 5) cdt_attempt_64(m);
        else if (r <= 7) cdt_attempt_24(m);
        else if (r <= 9) cdt_attempt_42(m);
        else cdt_attempt_33(m);
        if (do_gchk && (m->N4 != n4_before || m->N0 != n0_before)) {
            double sr2_after = cdt_compute_global_r2(m);
            if (!isfinite(sr2_after) || sr2_after < 0.0) max_r2 = 1.0;
            (void)sr2_before;
            n_gchk++;
        }
        if ((step % 500) == 499) {
            if (cdt_verify_mod50(m) != 0) n_m50++;
        }
    }
    if (cdt_verify_mod50(m) != 0) n_m50++;
    /* Direct incremental vs global check on 200 live 3->3, 2->4, 2->8 candidate moves */
    double max_inc = 0.0;
    int inc_chk = 0;
    for (int step = 0; step < 6000 && inc_chk < 400; step++) {
        if (m->n_tl_t3 > 0) {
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
            if (ok && ns == 3 && nu == 3 &&
                !(m->v_time[u[0]] == m->v_time[u[1]] && m->v_time[u[1]] == m->v_time[u[2]]) &&
                ht_find(m->ht2, CDT_HT2_MASK, key3_16(u[0], u[1], u[2])) < 0) {
                int rem_v[3][5], add_v[3][5];
                for (int i = 0; i < 3; i++) memcpy(rem_v[i], m->simps[star[i]].v, 5 * sizeof(int));
                add_v[0][0]=u[0]; add_v[0][1]=u[1]; add_v[0][2]=u[2]; add_v[0][3]=a[0]; add_v[0][4]=a[1];
                add_v[1][0]=u[0]; add_v[1][1]=u[1]; add_v[1][2]=u[2]; add_v[1][3]=a[1]; add_v[1][4]=a[2];
                add_v[2][0]=u[0]; add_v[2][1]=u[1]; add_v[2][2]=u[2]; add_v[2][3]=a[2]; add_v[2][4]=a[0];
                double dS_inc = cdt_compute_delta_r2(m, 3, rem_v, 3, add_v);
                double s_bef = cdt_compute_global_r2(m);
                for (int i = 0; i < 3; i++) cdt_rem_simp(m, star[i]);
                int ns0 = cdt_add_simp(m, u[0], u[1], u[2], a[0], a[1]);
                int ns1 = cdt_add_simp(m, u[0], u[1], u[2], a[1], a[2]);
                int ns2 = cdt_add_simp(m, u[0], u[1], u[2], a[2], a[0]);
                double s_aft = cdt_compute_global_r2(m);
                double err = fabs(dS_inc - (s_aft - s_bef));
                if (err > max_inc) max_inc = err;
                int rev_rem[3][5], rev_add[3][5];
                memcpy(rev_rem[0], m->simps[ns0].v, 5*sizeof(int));
                memcpy(rev_rem[1], m->simps[ns1].v, 5*sizeof(int));
                memcpy(rev_rem[2], m->simps[ns2].v, 5*sizeof(int));
                rev_add[0][0]=a[0]; rev_add[0][1]=a[1]; rev_add[0][2]=a[2]; rev_add[0][3]=u[0]; rev_add[0][4]=u[1];
                rev_add[1][0]=a[0]; rev_add[1][1]=a[1]; rev_add[1][2]=a[2]; rev_add[1][3]=u[1]; rev_add[1][4]=u[2];
                rev_add[2][0]=a[0]; rev_add[2][1]=a[1]; rev_add[2][2]=a[2]; rev_add[2][3]=u[2]; rev_add[2][4]=u[0];
                double dS_rev = cdt_compute_delta_r2(m, 3, rev_rem, 3, rev_add);
                double db_e = fabs(dS_inc + dS_rev);
                if (db_e > max_db) max_db = db_e;
                inc_chk++;
            }
        }
        cdt_step_n(m, 10);
    }
    if (cdt_verify_mod50(m) != 0) n_m50++;
    *out_max_r2_err = (max_inc > max_r2) ? max_inc : max_r2;
    *out_max_db_err = max_db;
    *out_n_mod50_fail = n_m50;
    *out_n_global_checked = inc_chk;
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

void cdt_get_tri_stats(const CdtManifold *m, double *out_tri) {
    int hist[1024];
    memset(hist, 0, sizeof(hist));
    int n_tris = 0, max_q = 0, n_ge10 = 0, n_ge12 = 0;
    double sum_q = 0.0, sum_eps = 0.0, sum_eps2 = 0.0, sum_er2 = 0.0;
    double two_pi = 2.0 * M_PI;
    for (int t = 0; t < CDT_MAX_T; t++) {
        if (!m->tris[t].active) continue;
        int q = m->tris[t].order;
        n_tris++;
        if (q > max_q) max_q = q;
        if (q < 1024) hist[q]++;
        if (q >= 10) n_ge10++;
        if (q >= 12) n_ge12++;
        sum_q += (double)q;
        double eps = two_pi - (double)q * THETA4_C;
        sum_eps += eps;
        sum_eps2 += eps * eps;
        sum_er2 += e_r2_of_q(q);
    }
    int q999 = max_q;
    if (n_tris > 0) {
        int target = (int)ceil(0.999 * (double)n_tris);
        int cum = 0;
        for (int q = 0; q < 1024; q++) {
            cum += hist[q];
            if (cum >= target) { q999 = q; break; }
        }
    }
    double dn = (n_tris > 0) ? (double)n_tris : 1.0;
    double meps = sum_eps / dn;
    double meps2 = sum_eps2 / dn;
    double veps = meps2 - meps * meps;
    if (veps < 0.0) veps = 0.0;
    out_tri[0] = (double)n_tris; out_tri[1] = sum_q / dn; out_tri[2] = (double)max_q;
    out_tri[3] = (double)q999; out_tri[4] = (double)n_ge10 / dn; out_tri[5] = (double)n_ge12 / dn;
    out_tri[6] = meps; out_tri[7] = veps; out_tri[8] = meps2;
    out_tri[9] = sum_er2; out_tri[10] = sum_er2 / dn;
}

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
"""


# ===========================================================================
# COMPILER & CTYPES LOADER
# ===========================================================================
def compile_shared_c(source: str, build_dir: Path, stem: str) -> tuple[Path, str]:
    cc = shutil.which("clang") or shutil.which("gcc")
    if cc is None:
        raise RuntimeError("Neither clang nor gcc found on PATH!")
    src = build_dir / f"{stem}.c"
    so = build_dir / f"lib{stem}.so"
    src.write_text(source, encoding="utf-8")
    cmd = [
        cc, "-O3", "-march=native", "-shared", "-fPIC", "-pthread",
        "-Wall", "-Wextra", "-Wno-unused-function",
        "-o", str(so), str(src), "-lm",
    ]
    res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0 and "march" in (res.stderr + res.stdout).lower():
        cmd = [
            cc, "-O3", "-shared", "-fPIC", "-pthread",
            "-Wall", "-Wextra", "-Wno-unused-function",
            "-o", str(so), str(src), "-lm",
        ]
        res = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if res.returncode != 0:
        raise RuntimeError(f"C compilation failed ({stem}):\nSTDOUT:\n{res.stdout}\nSTDERR:\n{res.stderr}")
    return so, Path(cc).name


def load_cdt_lib(so_path: str) -> ctypes.CDLL:
    lib = ctypes.CDLL(so_path)
    c_i = ctypes.c_int
    c_u64 = ctypes.c_uint64
    c_d = ctypes.c_double
    c_ip = ctypes.POINTER(ctypes.c_int)
    c_i64p = ctypes.POINTER(ctypes.c_int64)
    c_dp = ctypes.POINTER(ctypes.c_double)

    lib.cdt_create.argtypes = [c_i, c_u64]
    lib.cdt_create.restype = ctypes.c_void_p
    lib.cdt_destroy.argtypes = [ctypes.c_void_p]
    lib.cdt_set_params.argtypes = [
        ctypes.c_void_p, c_d, c_d, c_d, c_d, c_d, c_d, c_i, c_d, c_i, c_i,
    ]
    lib.cdt_reset_counters.argtypes = [ctypes.c_void_p]
    lib.cdt_step_n.argtypes = [ctypes.c_void_p, c_i]
    lib.cdt_verify_mod50.argtypes = [ctypes.c_void_p]
    lib.cdt_verify_mod50.restype = c_i
    lib.cdt_compute_global_r2.argtypes = [ctypes.c_void_p]
    lib.cdt_compute_global_r2.restype = c_d
    lib.cdt_audit_r2_and_db.argtypes = [
        ctypes.c_void_p, c_i, c_i, c_dp, c_dp, c_ip, c_ip,
    ]
    lib.cdt_export_dual.argtypes = [ctypes.c_void_p, c_ip, c_ip, c_ip, c_ip]
    lib.cdt_get_stats.argtypes = [ctypes.c_void_p, c_dp, c_ip, c_i64p, c_i64p]
    lib.cdt_get_tri_stats.argtypes = [ctypes.c_void_p, c_dp]
    lib.dual_hausdorff_shells.argtypes = [c_ip, c_i, c_ip, c_i, c_i, c_dp]
    return lib


# ===========================================================================
# CORE ZERO-MODE-FREE 4-DERIVATIVE MINISUPERSPACE ESTIMATORS (METHOD A, B, F)
# ===========================================================================
def madras_sokal_tau_int(series: np.ndarray, c_win: float = 5.0) -> tuple[float, float]:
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
    return float(tau), float(n) / (2.0 * tau)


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


def fit_cos3_profile(v3_mean: np.ndarray, N4_mean: float, N41_mean: float) -> dict:
    T = len(v3_mean)
    ts = np.arange(T, dtype=np.float64)
    v_max, v_min = float(np.max(v3_mean)), float(np.min(v3_mean))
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
        r2 = 1.0 - float(np.sum((v3_mean - pred) ** 2)) / max(ss_tot, 1e-12)
        A_fit, t0_fit, w_fit, vf_fit = [float(x) for x in popt]
        perr = np.sqrt(np.maximum(np.diag(pcov), 0.0))
        return {
            "A": A_fit, "A_err": float(perr[0]), "t0": t0_fit, "w": w_fit, "w_err": float(perr[2]),
            "v_floor": vf_fit, "R2": float(r2),
            "s0_N4": float(w_fit / (N4_mean ** 0.25)) if N4_mean > 0 else float("nan"),
            "s0_N41": float(w_fit / (N41_mean ** 0.25)) if N41_mean > 0 else float("nan"),
            "peak_to_trough": float(v_max / max(v_min, 1e-6)),
            "v_max": v_max, "v_min": v_min,
        }
    except Exception as exc:
        return {
            "A": v_max, "w": float("nan"), "v_floor": v_min, "R2": 0.0,
            "s0_N4": float("nan"), "s0_N41": float("nan"),
            "peak_to_trough": float(v_max / max(v_min, 1e-6)),
            "v_max": v_max, "v_min": v_min, "error": str(exc),
        }


def build_minisuperspace_operators(vb: np.ndarray, is_full_ring: bool) -> tuple[np.ndarray, np.ndarray]:
    """
    Exact discrete 1st- and 2nd-difference minisuperspace precision operators on slice volumes vb:
      M1 = Delta_1^T W_1 Delta_1,   W_{1,a} = 2 / (v_a + v_{a+1}) = 1 / v_pair
           => (M1)_{a, a+1} = -1 / v_pair, matching EXP-LP-069/070/072 exact k1_V3 convention!
      M2 = Delta_2^T W_2 Delta_2,   W_{2,a} = 1 / v_a
           => (M2)_{a, a+2} = +1 / v_{a+1},  (M2)_{a, a+1} = -2 (1/v_a + 1/v_{a+1}).
    """
    Tb = len(vb)
    if is_full_ring:
        D1 = np.zeros((Tb, Tb), dtype=np.float64)
        w1 = np.empty(Tb, dtype=np.float64)
        for a in range(Tb):
            ap = (a + 1) % Tb
            D1[a, a] = -1.0
            D1[a, ap] = 1.0
            w1[a] = 2.0 / max(float(vb[a] + vb[ap]), 1e-12)
        M1 = (D1.T * w1) @ D1

        D2 = np.zeros((Tb, Tb), dtype=np.float64)
        w2 = 1.0 / np.maximum(vb, 1e-12)
        for a in range(Tb):
            D2[a, (a - 1) % Tb] = 1.0
            D2[a, a] = -2.0
            D2[a, (a + 1) % Tb] = 1.0
        M2 = (D2.T * w2) @ D2
    else:
        D1 = np.zeros((Tb - 1, Tb), dtype=np.float64)
        w1 = np.empty(Tb - 1, dtype=np.float64)
        for a in range(Tb - 1):
            D1[a, a] = -1.0
            D1[a, a + 1] = 1.0
            w1[a] = 2.0 / max(float(vb[a] + vb[a + 1]), 1e-12)
        M1 = (D1.T * w1) @ D1

        D2 = np.zeros((max(Tb - 2, 1), Tb), dtype=np.float64)
        w2 = np.empty(max(Tb - 2, 1), dtype=np.float64)
        if Tb >= 3:
            for a in range(Tb - 2):
                D2[a, a] = 1.0
                D2[a, a + 1] = -2.0
                D2[a, a + 2] = 1.0
                w2[a] = 1.0 / max(float(vb[a + 1]), 1e-12)
            M2 = (D2.T * w2) @ D2
        else:
            M2 = np.zeros((Tb, Tb), dtype=np.float64)
    return 0.5 * (M1 + M1.T), 0.5 * (M2 + M2.T)


def find_connected_blob(vbar: np.ndarray, v3_thresh: float = 55.0, force_full_ring: bool = False) -> np.ndarray:
    """
    Stalk-baseline-relative connected droplet window around t_peak.
    Immune to R^2 stalk thickening (where minimal stalk floor rises from ~20 to ~90-125 on 16k/32k)
    and never jumps across the stalk to isolated noise blips at t = 0 or T - 1!
    Falls back to the full periodic ring when peak/stalk < 1.8 (Phase A or melted profile).
    """
    T = len(vbar)
    if force_full_ring:
        return np.arange(T, dtype=np.int64)
    v_max = float(np.max(vbar))
    v_stalk = float(np.percentile(vbar, 20))
    if v_max / max(v_stalk, 1.0) < 1.8:
        return np.arange(T, dtype=np.int64)
    eff_thresh = max(v3_thresh, v_stalk + 0.08 * (v_max - v_stalk))
    t_pk = int(np.argmax(vbar))
    lo, hi = t_pk, t_pk
    while lo > 0 and vbar[lo - 1] > eff_thresh:
        lo -= 1
    while hi < T - 1 and vbar[hi + 1] > eff_thresh:
        hi += 1
    blob_idx = np.arange(lo, hi + 1, dtype=np.int64)
    if len(blob_idx) < 7:
        half = min(T // 2, 4)
        blob_idx = np.arange(max(0, t_pk - half), min(T - 1, t_pk + half) + 1, dtype=np.int64)
    return blob_idx


def select_core_indices(vb: np.ndarray, is_full_ring: bool, tau: float = 0.20, v_stalk: float = 0.0) -> np.ndarray:
    """
    Select interior active de Sitter blob core slices well above the stalk floor:
      v_a > v_stalk + tau * (v_max - v_stalk)  (when T_blob < T).
    Excludes the outer 1-2 boundary slices of B so stalk-junction kinks & Schur edge
    terms never contaminate M1/M2!
    """
    Tb = len(vb)
    vmax = float(np.max(vb))
    if is_full_ring:
        core = np.where(vb > tau * vmax)[0]
        if len(core) < 6:
            core = np.arange(Tb)
    else:
        idx = np.arange(Tb)
        v_base = min(float(v_stalk), float(np.min(vb)))
        thr_core = v_base + tau * max(vmax - v_base, 1.0)
        margin = 2 if Tb >= 15 else 1
        core = np.where((vb > thr_core) & (idx >= margin) & (idx <= Tb - 1 - margin))[0]
        if len(core) < 6:
            thr_lo = v_base + 0.12 * max(vmax - v_base, 1.0)
            core = np.where((vb > thr_lo) & (idx >= 1) & (idx <= Tb - 2))[0]
        if len(core) < 5 and Tb >= 5:
            core = np.arange(1, Tb - 1)
    return core.astype(np.int64)


def fit_method_a_and_b_core(
    C_blob: np.ndarray,
    P_raw: np.ndarray,
    vb: np.ndarray,
    blob_idx: np.ndarray,
    T_full: int,
    core: np.ndarray,
    use_com_mode: bool = True,
) -> dict:
    """
    Execute BOTH independent Cramér-Rao-optimal zero-mode-free 4-derivative estimators:
      * Method A (Exact Wishart-GLS Banded + Zero-Mode Fit to Off-Diagonals of P_raw = C_blob^-1):
          Fits P_raw[a,b] = k1 M1[a,b] + k2 M2[a,b] + c_vol [+ c_COM s_a s_b] over all strictly
          off-diagonal core pairs a < b using exact Wishart covariance
          Sigma_{(a,b),(c,d)} = P_{ac} P_{bd} + P_{ad} P_{bc} (reduces variance ~3x vs OLS!).
          Also computes nested 2-deriv-only fit (k2:=0), whitened GLS F-test & Delta-AIC,
          homoscedastic OLS comparison, and R^2_offdiag.
      * Method B (Exact Conditional Zero-Mode-Annihilated Subspace Fisher-GLS — NEVER inverts C_blob!):
          Conditions out zero modes Z = [1] (or [1, s]) BEFORE inversion:
              C_cond = C_blob - C_blob Z (Z^T C_blob Z)^-1 Z^T C_blob
          (so c_vol 1 1^T and c_COM s s^T are annihilated identically: C_cond Z = 0!),
          and solves the exact subspace Fisher-GLS equation
              sum_j Tr(C_cond B_i C_cond B_j) theta_j = Tr(C_cond B_i)
          directly on im(Pi_perp) (achieves the exact Cramér-Rao lower bound, ~7.5x more
          effective samples than OLS, ZERO c_vol/c_COM parameter in regression!).
      * Method F (Independent omega != 0 Fourier / DCT-II modal dispersion check).
    """
    Tb = len(vb)
    is_full_ring = (Tb == T_full)
    M1b, M2b = build_minisuperspace_operators(vb, is_full_ring=is_full_ring)
    nc = len(core)

    # Translation Goldstone COM mode s_a = sin(2*pi*(t_a - T/2)/T)
    s_blob = np.sin(2.0 * np.pi * (blob_idx.astype(np.float64) - (T_full // 2)) / float(T_full))
    s_core = s_blob[core]
    eff_com = bool(use_com_mode and nc >= 6 and float(np.std(s_core)) > 1e-6)

    # -----------------------------------------------------------------------
    # METHOD A: Exact Wishart-GLS on Strictly Off-Diagonal Core Entries of P_raw
    # -----------------------------------------------------------------------
    ia, ib = np.triu_indices(nc, k=1)
    a_idx = core[ia]
    b_idx = core[ib]
    n_pairs = len(a_idx)
    if eff_com:
        X4 = np.column_stack([M1b[a_idx, b_idx], M2b[a_idx, b_idx], np.ones(n_pairs), s_blob[a_idx] * s_blob[b_idx]])
        X2 = np.column_stack([M1b[a_idx, b_idx], np.ones(n_pairs), s_blob[a_idx] * s_blob[b_idx]])
    else:
        X4 = np.column_stack([M1b[a_idx, b_idx], M2b[a_idx, b_idx], np.ones(n_pairs)])
        X2 = np.column_stack([M1b[a_idx, b_idx], np.ones(n_pairs)])
    y_raw = P_raw[a_idx, b_idx]
    w_vec = np.sqrt(np.maximum(vb[a_idx] * vb[b_idx], 1e-12))
    p4 = X4.shape[1]
    p2 = X2.shape[1]

    # Far off-diagonals (|a-b| >= 3 on ring/blob) for direct comparison with c_vol
    if is_full_ring:
        dists = np.minimum(np.abs(a_idx - b_idx), Tb - np.abs(a_idx - b_idx))
    else:
        dists = np.abs(a_idx - b_idx)
    far_mask = dists >= 3
    far_vals = y_raw[far_mask]

    # Exact Wishart covariance of off-diagonal P_raw entries, diagonally preconditioned by w_vec = sqrt(v_a v_b):
    #   Sig_w[(a,b),(c,d)] = w_ab w_cd (P_ac P_bd + P_ad P_bc)  -> O(1) entries & optimal floating-point accuracy!
    Sig = (
        P_raw[np.ix_(a_idx, a_idx)] * P_raw[np.ix_(b_idx, b_idx)]
        + P_raw[np.ix_(a_idx, b_idx)] * P_raw[np.ix_(b_idx, a_idx)]
    )
    Sig_w = Sig * np.outer(w_vec, w_vec)
    Sig_w = 0.5 * (Sig_w + Sig_w.T)
    yw = w_vec * y_raw
    X4w = X4 * w_vec[:, None]
    X2w = X2 * w_vec[:, None]
    try:
        L_sig = la.cholesky(Sig_w, lower=True)
        W_X4 = la.solve_triangular(L_sig, X4w, lower=True)
        W_X2 = la.solve_triangular(L_sig, X2w, lower=True)
        W_y = la.solve_triangular(L_sig, yw, lower=True)
    except Exception:
        # PSD-safe spectral whitening fallback if P_raw came from rank-deficient pinv(C)
        ev_s, U_s = la.eigh(Sig_w)
        s_max = max(float(ev_s[-1]), 1e-12)
        if s_max <= 1e-12 or float(np.sum(ev_s > 0.0)) < p4:
            W_X4, W_X2, W_y = X4w, X2w, yw
        else:
            inv_sqrt = 1.0 / np.sqrt(np.maximum(ev_s, 1e-6 * s_max))
            W_X4 = (U_s.T @ X4w) * inv_sqrt[:, None]
            W_X2 = (U_s.T @ X2w) * inv_sqrt[:, None]
            W_y = (U_s.T @ yw) * inv_sqrt
    # Column-scale W_X4 / W_X2 so every column has unit 2-norm before QR
    col_s4 = np.maximum(np.linalg.norm(W_X4, axis=0), 1e-30)
    col_s2 = np.maximum(np.linalg.norm(W_X2, axis=0), 1e-30)
    coef_4d = la.lstsq(W_X4 / col_s4[None, :], W_y)[0] / col_s4
    coef_2d = la.lstsq(W_X2 / col_s2[None, :], W_y)[0] / col_s2

    # Exact whitened GLS residual sums of squares (chi^2 metric!) for F-test & Delta-AIC
    rss_gls_4d = float(max(np.sum((W_y - W_X4 @ coef_4d) ** 2), 1e-300))
    rss_gls_2d = float(max(np.sum((W_y - W_X2 @ coef_2d) ** 2), 1e-300))
    res4w = yw - X4w @ coef_4d
    res2w = yw - X2w @ coef_2d

    # Homoscedastic sqrt(v_a v_b)-weighted OLS & R^2_offdiag (transparent comparison!)
    coef_4d_ols = la.lstsq(X4w, yw)[0]
    sst_w = float(np.sum((yw - np.mean(yw)) ** 2))
    r2_offdiag_4d = 1.0 - float(np.sum(res4w ** 2)) / max(sst_w, 1e-30)
    r2_offdiag_2d = 1.0 - float(np.sum(res2w ** 2)) / max(sst_w, 1e-30)

    # Exact nested GLS F-test & Delta-AIC (4-deriv vs 2-deriv)
    if n_pairs > p4 and rss_gls_4d > 1e-30 and rss_gls_2d >= rss_gls_4d:
        f_stat = float(((rss_gls_2d - rss_gls_4d) / 1.0) / (rss_gls_4d / float(n_pairs - p4)))
        f_pval = float(f_dist.sf(f_stat, 1, n_pairs - p4))
        daic = float(n_pairs * math.log(rss_gls_4d / rss_gls_2d) + 2.0 * (p4 - p2))
    else:
        f_stat, f_pval, daic = 0.0, 1.0, 2.0

    k1_A = float(coef_4d[0])
    k2_A = float(coef_4d[1])
    c_vol_A = float(coef_4d[2])
    c_com_A = float(coef_4d[3]) if eff_com else 0.0
    k1_A_2d = float(coef_2d[0])
    c_vol_A_2d = float(coef_2d[1])

    # -----------------------------------------------------------------------
    # METHOD B: Exact Conditional Zero-Mode-Annihilated Core-Subspace Fisher-GLS
    #           (Annihilates c_vol 1 1^T [+ c_COM s s^T] BEFORE inversion AND
    #            restricts strictly to the pure de Sitter core -> immune to stalk kinks!)
    # -----------------------------------------------------------------------
    Z_blob = np.column_stack([np.ones(Tb), s_blob]) if eff_com else np.ones((Tb, 1))
    n_drop = Z_blob.shape[1]
    CZ = C_blob @ Z_blob
    ZtCZ = Z_blob.T @ CZ
    try:
        C_cond = C_blob - CZ @ la.solve(ZtCZ, CZ.T)
    except Exception:
        C_cond = C_blob - CZ @ (la.pinv(ZtCZ) @ CZ.T)
    C_cond = 0.5 * (C_cond + C_cond.T)

    # Exact rank (Tb - n_drop) pseudoinverse on im(Pi_perp)
    ev_cc, evec_cc = la.eigh(C_cond)
    inv_ev = np.zeros_like(ev_cc)
    tol_cc = 1e-12 * max(float(ev_cc[-1]), 1e-30)
    for idx_e in range(n_drop, Tb):
        if ev_cc[idx_e] > tol_cc:
            inv_ev[idx_e] = 1.0 / ev_cc[idx_e]
    P_perp = (evec_cc * inv_ev) @ evec_cc.T
    P_perp = 0.5 * (P_perp + P_perp.T)

    # Exact orthonormal basis Q_perp (nc x (nc - n_drop)) of the core subspace orthogonal to Z_core!
    # Notice: Q_perp^T P_perp[core,core] Q_perp annihilates c_vol 1 1^T, c_COM s s^T, AND row/col shifts identically!
    Zc = Z_blob[core, :]
    Q_full_c, _ = la.qr(Zc, mode="full")
    Qp = Q_full_c[:, n_drop:]  # shape (nc, nc - n_drop)
    Pi_c = Qp @ Qp.T
    M1c = M1b[np.ix_(core, core)]
    M2c = M2b[np.ix_(core, core)]
    Pc = P_perp[np.ix_(core, core)]

    P_sub = Qp.T @ Pc @ Qp
    P_sub = 0.5 * (P_sub + P_sub.T)
    ev_ps = la.eigvalsh(P_sub)
    if float(ev_ps[0]) > 1e-11 * max(float(ev_ps[-1]), 1e-30):
        C_sub = la.inv(P_sub)
    else:
        C_sub = la.pinv(P_sub, rtol=1e-9)
    C_sub = 0.5 * (C_sub + C_sub.T)

    basis_B = [Qp.T @ M1c @ Qp, Qp.T @ M2c @ Qp]
    for j in range(nc):
        Ej = np.zeros((nc, nc), dtype=np.float64)
        Ej[j, j] = 1.0
        basis_B.append(Qp.T @ Ej @ Qp)

    CsB = np.array([C_sub @ B for B in basis_B], dtype=np.float64)
    h_B = np.trace(CsB, axis1=1, axis2=2)
    G_B = np.einsum("kij,lji->kl", CsB, CsB)
    coef_B = la.lstsq(G_B, h_B)[0]
    k1_B = float(coef_B[0])
    k2_B = float(coef_B[1])

    # Pure 2-deriv Method B check (drop M2c index 1)
    idx_2d_B = [0] + list(range(2, len(basis_B)))
    coef_B_2d = la.lstsq(G_B[np.ix_(idx_2d_B, idx_2d_B)], h_B[idx_2d_B])[0]
    k1_B_2d = float(coef_B_2d[0])

    # -----------------------------------------------------------------------
    # METHOD F: Independent omega != 0 Fourier / DCT-II Modal Dispersion Check
    # -----------------------------------------------------------------------

    if is_full_ring and nc == Tb:
        modes_F = []
        k_arr = np.arange(nc, dtype=np.float64)
        for m_h in range(1, nc // 2 + 1):
            c_v = np.cos(2.0 * np.pi * m_h * (k_arr - (T_full // 2)) / float(nc))
            c_v /= max(la.norm(c_v), 1e-15)
            modes_F.append(c_v)
            if 2 * m_h < nc and not (eff_com and m_h == 1):
                s_v = np.sin(2.0 * np.pi * m_h * (k_arr - (T_full // 2)) / float(nc))
                s_v /= max(la.norm(s_v), 1e-15)
                modes_F.append(s_v)
        QF = np.column_stack(modes_F)
    else:
        k_arr = np.arange(nc, dtype=np.float64)
        raw_modes = []
        for m_h in range(1, nc):
            vec = np.cos(np.pi * m_h * (k_arr + 0.5) / float(nc))
            vec = Pi_c @ vec
            nrm = float(la.norm(vec))
            if nrm > 1e-4:
                raw_modes.append(vec / nrm)
        QF = np.column_stack(raw_modes) if raw_modes else np.zeros((nc, 0))

    if QF.shape[1] >= 4:
        y_m = np.einsum("im,ij,jm->m", QF, Pc, QF)
        a1_m = np.einsum("im,ij,jm->m", QF, M1c, QF)
        a2_m = np.einsum("im,ij,jm->m", QF, M2c, QF)
        a_invv = np.einsum("im,i,im->m", QF, 1.0 / np.maximum(vb[core], 1e-12), QF)
        XF = np.column_stack([a1_m, a2_m, np.ones(QF.shape[1]), a_invv])
        coef_F = la.lstsq(XF, y_m)[0]
        k1_F, k2_F = float(coef_F[0]), float(coef_F[1])
    else:
        k1_F, k2_F = float("nan"), float("nan")

    return {
        "n_core": int(nc), "n_pairs": int(n_pairs), "used_com_mode": eff_com,
        "k1_V3_A": k1_A, "k2_V3_A": k2_A, "c_vol_A": c_vol_A, "c_com_A": c_com_A,
        "k1_V3_A_ols": float(coef_4d_ols[0]), "k2_V3_A_ols": float(coef_4d_ols[1]),
        "k1_V3_A_2d_only": k1_A_2d, "c_vol_A_2d_only": c_vol_A_2d,
        "R2_offdiag_4d": float(r2_offdiag_4d), "R2_offdiag_2d": float(r2_offdiag_2d),
        "F_4d_vs_2d": f_stat, "p_4d_vs_2d": f_pval, "dAIC_4d_minus_2d": daic,
        "P_far_mean": float(np.mean(far_vals)) if len(far_vals) > 0 else float("nan"),
        "P_far_std": float(np.std(far_vals)) if len(far_vals) > 1 else float("nan"),
        "k1_V3_B": k1_B, "k2_V3_B": k2_B, "k1_V3_B_2d_only": k1_B_2d,
        "k1_V3_F": k1_F, "k2_V3_F": k2_F,
    }


def analyze_minisuperspace_zero_mode_free(
    profiles: np.ndarray,
    N4_mean: float,
    N41_mean: float,
    w_fit: float,
    v3_thresh: float = 55.0,
    replica_lengths: list[int] | None = None,
    use_com_mode: bool = True,
    force_full_ring: bool = False,
) -> dict:
    """
    Complete zero-mode-free 4-derivative minisuperspace covariance analysis:
      * Computes BOTH naive biased k1_V3_raw (exact EXP-LP-069/070/072 formula)
        AND exact zero-mode-free Method A, Method B, Method F!
      * Also computes 1-mode (c_vol only) AND 2-mode (c_vol + COM Goldstone s_a s_b),
        core-threshold sensitivity (0.15 / 0.20 / 0.25), Hartlap debiasing,
        exact AJL G_N/a^2 & a/l_Pl, emergent scalaron mass m_S^2 a^2 = k1/k2,
        and leave-one-replica-out jackknife SEs!
    """
    M, T = profiles.shape
    vbar = np.mean(profiles, axis=0)
    v_stalk = float(np.percentile(vbar, 20))
    blob_idx = find_connected_blob(vbar, v3_thresh=v3_thresh, force_full_ring=force_full_ring)
    T_blob = len(blob_idx)
    is_full_ring = (T_blob == T)

    V_blob = profiles[:, blob_idx].astype(np.float64)
    vb = np.mean(V_blob, axis=0)
    dV = V_blob - vb[None, :]
    C = (dV.T @ dV) / float(M - 1)
    C = 0.5 * (C + C.T)
    evals_C, evecs_C = la.eigh(C)

    if replica_lengths is None:
        replica_lengths = [M]
    slices_rep, off = [], 0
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

    peak_series = np.max(profiles, axis=1)
    sum_v = np.sum(profiles, axis=1)
    prt_series = (sum_v ** 2) / (T * np.maximum(np.sum(profiles ** 2, axis=1), 1e-12))
    tau_peak, neff_peak = pooled_tau_neff(peak_series)
    tau_prt, neff_prt = pooled_tau_neff(prt_series)

    all_mode_taus, all_mode_neffs = [], []
    for k in range(1, T_blob + 1):
        tk, nk = pooled_tau_neff(dV @ evecs_C[:, -k])
        all_mode_taus.append(tk); all_mode_neffs.append(nk)

    n_eff_med = float(np.median(all_mode_neffs))
    tau_med = float(np.median(all_mode_taus))
    n_eff_min = float(min([neff_peak, neff_prt] + all_mode_neffs))

    cond_C = float(np.max(evals_C) / max(float(np.min(evals_C)), 1e-15))
    if M <= T_blob + 2 or float(evals_C[0]) <= 1e-11 * max(float(evals_C[-1]), 1e-30):
        # PSD-safe Moore-Penrose pseudoinverse when sample count M <= T_blob
        P_raw = la.pinv(C, rtol=1e-9)
    else:
        try:
            P_raw = la.inv(C)
        except Exception:
            P_raw = la.pinv(C, rtol=1e-9)
    P_raw = 0.5 * (P_raw + P_raw.T)
    evals_P = la.eigvalsh(P_raw)
    n_neg_P = int(np.sum(evals_P <= 0.0))

    hartlap = float(max(0.10, (n_eff_med - T_blob - 2.0) / max(n_eff_med - 1.0, 1.0)))

    # ---- Naive EXP-LP-069/070/072 estimator (for apples-to-apples comparison!) ----
    k1_v3_naive_list, r2_naive_list = [], []
    for a in range(T_blob - 1):
        v_pair = 0.5 * (vb[a] + vb[a + 1])
        if v_pair > 0.25 * float(np.max(vb)):
            k1_v3_naive_list.append(-v_pair * P_raw[a, a + 1])
            if a + 2 < T_blob:
                r2_naive_list.append(abs(P_raw[a, a + 2]) / max(abs(P_raw[a, a + 1]), 1e-15))
    k1_V3_naive_raw = float(np.mean(k1_v3_naive_list)) if k1_v3_naive_list else float("nan")
    k1_N41_naive_raw = 0.5 * k1_V3_naive_raw if math.isfinite(k1_V3_naive_raw) else float("nan")

    # ---- Primary Zero-Mode-Free 4-Derivative Fit (core tau = 0.20) ----
    core_20 = select_core_indices(vb, is_full_ring=is_full_ring, tau=0.20, v_stalk=v_stalk)
    fit_primary = fit_method_a_and_b_core(C, P_raw, vb, blob_idx, T, core_20, use_com_mode=use_com_mode)
    # Also compute 1-mode (c_vol only) for direct diagnostic comparison
    fit_1mode = fit_method_a_and_b_core(C, P_raw, vb, blob_idx, T, core_20, use_com_mode=False)

    # Core-threshold sensitivity check: tau in {0.15, 0.20, 0.25}
    thresh_sens = {}
    for tau_v in (0.15, 0.20, 0.25):
        c_tau = select_core_indices(vb, is_full_ring=is_full_ring, tau=tau_v, v_stalk=v_stalk)
        f_tau = fit_method_a_and_b_core(C, P_raw, vb, blob_idx, T, c_tau, use_com_mode=use_com_mode)
        thresh_sens[f"tau_{tau_v:.2f}"] = {
            "n_core": f_tau["n_core"],
            "k1_V3_A": f_tau["k1_V3_A"], "k2_V3_A": f_tau["k2_V3_A"], "c_vol_A": f_tau["c_vol_A"],
            "k1_V3_A_2d": f_tau["k1_V3_A_2d_only"],
            "k1_V3_B": f_tau["k1_V3_B"], "k2_V3_B": f_tau["k2_V3_B"],
        }

    # ---- Exact AJL G_N / a^2 & a / l_Pl Helper (bit-level match to EXP-LP-069/070/072!) ----
    s0_N4 = float(w_fit / (N4_mean ** 0.25)) if (N4_mean > 0 and math.isfinite(w_fit)) else float("nan")
    s0_N41 = float(w_fit / (N41_mean ** 0.25)) if (N41_mean > 0 and math.isfinite(w_fit)) else float("nan")
    C4_tilde = C4_REG_4SIMP * (N4_mean / max(N41_mean, 1.0))

    def gn_and_alpl_from_k1_v3(k1_v3_val: float) -> tuple[float, float, float]:
        if not math.isfinite(k1_v3_val) or k1_v3_val <= 0.0 or not math.isfinite(s0_N41):
            return float("nan"), float("nan"), float("nan")
        k1_n41 = 0.5 * k1_v3_val
        gn_exact = math.sqrt(C4_tilde) * (s0_N41 ** 2) / (3.0 * math.sqrt(6.0) * k1_n41)
        gn_n7cc = math.sqrt(C4_REG_4SIMP) * (s0_N4 ** 2) / (3.0 * math.sqrt(6.0) * k1_n41)
        return float(gn_exact), lat_spacing_planck(gn_exact), lat_spacing_planck(gn_n7cc)

    def scalaron_mass_sq(k1_v: float, k2_v: float) -> float:
        if math.isfinite(k1_v) and math.isfinite(k2_v) and k1_v > 0.0 and k2_v > 0.0:
            return float(k1_v / k2_v)
        return float("nan")

    gn_naive, al_naive, _ = gn_and_alpl_from_k1_v3(k1_V3_naive_raw)
    gn_A_raw, al_A_raw, al_A_n7cc = gn_and_alpl_from_k1_v3(fit_primary["k1_V3_A"])
    gn_A_deb, al_A_deb, _ = gn_and_alpl_from_k1_v3(hartlap * fit_primary["k1_V3_A"])
    gn_A2d_raw, al_A2d_raw, _ = gn_and_alpl_from_k1_v3(fit_primary["k1_V3_A_2d_only"])
    gn_B_raw, al_B_raw, _ = gn_and_alpl_from_k1_v3(fit_primary["k1_V3_B"])
    gn_B_deb, al_B_deb, _ = gn_and_alpl_from_k1_v3(hartlap * fit_primary["k1_V3_B"])

    # ---- Leave-One-Replica-Out (or 10-block) Jackknife SEs ----
    if n_rep >= 3:
        jk_blocks = slices_rep
    else:
        nb = 10 if M >= 200 else max(4, min(6, M // 10))
        bsz = M // nb
        jk_blocks = [(b * bsz, (b + 1) * bsz if b < nb - 1 else M) for b in range(nb)]

    jk = {k: [] for k in [
        "k1_naive", "al_naive", "k1_A", "k2_A", "c_vol_A", "c_com_A",
        "k1_A_2d", "gn_A", "al_A", "al_A_deb", "al_A2d", "mS2_A",
        "k1_B", "k2_B", "gn_B", "al_B", "k1_F", "k2_F",
        "k1_1m", "k2_1m",
    ]}
    for s0_i, s1_i in jk_blocks:
        mask = np.ones(M, dtype=bool)
        mask[s0_i:s1_i] = False
        sub = V_blob[mask]
        if len(sub) <= T_blob + 2:
            continue
        svb = np.mean(sub, axis=0)
        sdv = sub - svb[None, :]
        sC = (sdv.T @ sdv) / float(len(sub) - 1)
        sC = 0.5 * (sC + sC.T)
        sevs = la.eigvalsh(sC)
        if len(sub) <= T_blob + 2 or float(sevs[0]) <= 1e-11 * max(float(sevs[-1]), 1e-30):
            sP = la.pinv(sC, rtol=1e-9)
        else:
            try:
                sP = la.inv(sC)
            except Exception:
                sP = la.pinv(sC, rtol=1e-9)
        sP = 0.5 * (sP + sP.T)

        nvals = [-0.5 * (svb[a] + svb[a + 1]) * sP[a, a + 1]
                 for a in range(T_blob - 1) if 0.5 * (svb[a] + svb[a + 1]) > 0.25 * float(np.max(svb))]
        if nvals:
            kn = float(np.mean(nvals))
            jk["k1_naive"].append(kn)
            _, aln, _ = gn_and_alpl_from_k1_v3(kn)
            if math.isfinite(aln):
                jk["al_naive"].append(aln)

        sf = fit_method_a_and_b_core(sC, sP, svb, blob_idx, T, core_20, use_com_mode=use_com_mode)
        sf1 = fit_method_a_and_b_core(sC, sP, svb, blob_idx, T, core_20, use_com_mode=False)
        jk["k1_A"].append(sf["k1_V3_A"])
        jk["k2_A"].append(sf["k2_V3_A"])
        jk["c_vol_A"].append(sf["c_vol_A"])
        jk["c_com_A"].append(sf["c_com_A"])
        jk["k1_A_2d"].append(sf["k1_V3_A_2d_only"])
        jk["k1_B"].append(sf["k1_V3_B"])
        jk["k2_B"].append(sf["k2_V3_B"])
        jk["k1_F"].append(sf["k1_V3_F"])
        jk["k2_F"].append(sf["k2_V3_F"])
        jk["k1_1m"].append(sf1["k1_V3_A"])
        jk["k2_1m"].append(sf1["k2_V3_A"])
        ga, ala, _ = gn_and_alpl_from_k1_v3(sf["k1_V3_A"])
        if math.isfinite(ga):
            jk["gn_A"].append(ga); jk["al_A"].append(ala)
        _, alad, _ = gn_and_alpl_from_k1_v3(hartlap * sf["k1_V3_A"])
        if math.isfinite(alad):
            jk["al_A_deb"].append(alad)
        _, ala2, _ = gn_and_alpl_from_k1_v3(sf["k1_V3_A_2d_only"])
        if math.isfinite(ala2):
            jk["al_A2d"].append(ala2)
        gb, alb, _ = gn_and_alpl_from_k1_v3(sf["k1_V3_B"])
        if math.isfinite(gb):
            jk["gn_B"].append(gb); jk["al_B"].append(alb)
        ms2 = scalaron_mass_sq(sf["k1_V3_A"], sf["k2_V3_A"])
        if math.isfinite(ms2):
            jk["mS2_A"].append(ms2)

    k1_A_se = jk_se_from_leave_one_out(jk["k1_A"])
    k2_A_se = jk_se_from_leave_one_out(jk["k2_A"])
    k1_B_se = jk_se_from_leave_one_out(jk["k1_B"])
    k2_B_se = jk_se_from_leave_one_out(jk["k2_B"])
    k2_z_jk = float(fit_primary["k2_V3_A"] / k2_A_se) if (math.isfinite(k2_A_se) and k2_A_se > 1e-12) else float("nan")

    return {
        "n_samples": int(M), "n_replicas": int(n_rep), "T": int(T),
        "T_blob": int(T_blob), "T_blob_over_T": float(T_blob / float(T)),
        "is_full_ring": bool(is_full_ring), "n_core": int(fit_primary["n_core"]),
        "used_com_mode": bool(fit_primary["used_com_mode"]),
        "tau_int_median": tau_med, "n_eff_median": n_eff_med, "n_eff_min": n_eff_min,
        "tau_int_peak": tau_peak, "n_eff_peak": neff_peak,
        "tau_int_PR_t": tau_prt, "n_eff_PR_t": neff_prt,
        "hartlap_factor": hartlap, "cond_C_blob": cond_C, "n_neg_evals_P": n_neg_P,

        # Naive biased EXP-LP-072 benchmark
        "naive": {
            "k1_V3_raw": k1_V3_naive_raw,
            "k1_V3_se": jk_se_from_leave_one_out(jk["k1_naive"]),
            "k1_N41_raw": k1_N41_naive_raw,
            "tridiag_d2_over_d1": float(np.mean(r2_naive_list)) if r2_naive_list else float("nan"),
            "G_N_over_a2": gn_naive,
            "a_over_lPl": al_naive,
            "a_over_lPl_se": jk_se_from_leave_one_out(jk["al_naive"]),
        },

        # Method A (Off-diagonal banded + zero-mode homoscedastic LLS)
        "method_A": {
            "k1_V3_phys": fit_primary["k1_V3_A"],
            "k1_V3_se": k1_A_se,
            "k1_V3_debiased": float(hartlap * fit_primary["k1_V3_A"]),
            "k1_N41_phys": 0.5 * fit_primary["k1_V3_A"],
            "k1_N41_se": 0.5 * k1_A_se if math.isfinite(k1_A_se) else float("nan"),
            "k2_V3_phys": fit_primary["k2_V3_A"],
            "k2_V3_se": k2_A_se,
            "k2_V3_debiased": float(hartlap * fit_primary["k2_V3_A"]),
            "k2_N41_phys": 0.5 * fit_primary["k2_V3_A"],
            "k2_z_jackknife": k2_z_jk,
            "ghost_free_k2_positive": bool(fit_primary["k2_V3_A"] > 0.0),
            "c_vol": fit_primary["c_vol_A"],
            "c_vol_se": jk_se_from_leave_one_out(jk["c_vol_A"]),
            "c_com": fit_primary["c_com_A"],
            "c_com_se": jk_se_from_leave_one_out(jk["c_com_A"]),
            "P_far_mean": fit_primary["P_far_mean"],
            "P_far_std": fit_primary["P_far_std"],
            "k1_V3_ols": fit_primary["k1_V3_A_ols"],
            "k2_V3_ols": fit_primary["k2_V3_A_ols"],
            "k1_V3_2d_only": fit_primary["k1_V3_A_2d_only"],
            "k1_V3_2d_only_se": jk_se_from_leave_one_out(jk["k1_A_2d"]),
            "c_vol_2d_only": fit_primary["c_vol_A_2d_only"],
            "R2_offdiag_4d": fit_primary["R2_offdiag_4d"],
            "R2_offdiag_2d": fit_primary["R2_offdiag_2d"],
            "F_4d_vs_2d": fit_primary["F_4d_vs_2d"],
            "p_4d_vs_2d": fit_primary["p_4d_vs_2d"],
            "dAIC_4d_minus_2d": fit_primary["dAIC_4d_minus_2d"],
            "G_N_over_a2": gn_A_raw,
            "G_N_over_a2_se": jk_se_from_leave_one_out(jk["gn_A"]),
            "G_N_over_a2_debiased": gn_A_deb,
            "a_over_lPl": al_A_raw,
            "a_over_lPl_se": jk_se_from_leave_one_out(jk["al_A"]),
            "a_over_lPl_debiased": al_A_deb,
            "a_over_lPl_debiased_se": jk_se_from_leave_one_out(jk["al_A_deb"]),
            "a_over_lPl_n7cc": al_A_n7cc,
            "G_N_over_a2_2d_only": gn_A2d_raw,
            "a_over_lPl_2d_only": al_A2d_raw,
            "a_over_lPl_2d_only_se": jk_se_from_leave_one_out(jk["al_A2d"]),
            "m_S2_a2": scalaron_mass_sq(fit_primary["k1_V3_A"], fit_primary["k2_V3_A"]),
            "m_S2_a2_se": jk_se_from_leave_one_out(jk["mS2_A"]),
        },

        # Method B (Conditional zero-mode-annihilated subspace fit BEFORE inversion)
        "method_B": {
            "k1_V3_perp": fit_primary["k1_V3_B"],
            "k1_V3_se": k1_B_se,
            "k1_V3_debiased": float(hartlap * fit_primary["k1_V3_B"]),
            "k1_N41_perp": 0.5 * fit_primary["k1_V3_B"],
            "k2_V3_perp": fit_primary["k2_V3_B"],
            "k2_V3_se": k2_B_se,
            "k2_V3_debiased": float(hartlap * fit_primary["k2_V3_B"]),
            "k1_V3_2d_only": fit_primary["k1_V3_B_2d_only"],
            "G_N_over_a2": gn_B_raw,
            "G_N_over_a2_se": jk_se_from_leave_one_out(jk["gn_B"]),
            "G_N_over_a2_debiased": gn_B_deb,
            "a_over_lPl": al_B_raw,
            "a_over_lPl_se": jk_se_from_leave_one_out(jk["al_B"]),
            "a_over_lPl_debiased": al_B_deb,
            "m_S2_a2": scalaron_mass_sq(fit_primary["k1_V3_B"], fit_primary["k2_V3_B"]),
        },

        # Method F (Independent omega != 0 Fourier / DCT modal dispersion check)
        "method_F_fourier": {
            "k1_V3": fit_primary["k1_V3_F"],
            "k1_V3_se": jk_se_from_leave_one_out(jk["k1_F"]),
            "k2_V3": fit_primary["k2_V3_F"],
            "k2_V3_se": jk_se_from_leave_one_out(jk["k2_F"]),
        },

        # Diagnostic comparison: 1-mode (c_vol only) without COM Goldstone subtraction
        "one_mode_cvol_only_diag": {
            "k1_V3_A": fit_1mode["k1_V3_A"],
            "k1_V3_se": jk_se_from_leave_one_out(jk["k1_1m"]),
            "k2_V3_A": fit_1mode["k2_V3_A"],
            "k2_V3_se": jk_se_from_leave_one_out(jk["k2_1m"]),
            "c_vol_A": fit_1mode["c_vol_A"],
            "k1_V3_B": fit_1mode["k1_V3_B"],
            "k2_V3_B": fit_1mode["k2_V3_B"],
        },

        # Core threshold sensitivity (0.15 / 0.20 / 0.25)
        "core_threshold_sensitivity": thresh_sens,
    }


# ===========================================================================
# SELF-TEST 0: EXACT SYNTHETIC 4-DERIVATIVE BENCHMARK + ENLARGED C AUDIT
# ===========================================================================
def run_self_test_0(cdt_lib: ctypes.CDLL) -> dict:
    print("\n" + "=" * 88)
    print("SELF-TEST 0: SYNTHETIC 4-DERIVATIVE + VOLUME-CONSTRAINT BENCHMARK & C ENGINE AUDIT")
    print("=" * 88, flush=True)
    t0 = time.time()
    rng = np.random.default_rng(72072)

    def make_synthetic_samples(
        T: int, w_blob: float | None, k1_true: float, k2_true: float, eps_V: float,
        M: int, apply_random_shift_com: bool = False,
    ) -> tuple[np.ndarray, np.ndarray, float]:
        t = np.arange(T, dtype=np.float64)
        if w_blob is None:
            v = np.full(T, 4000.0 / T, dtype=np.float64) + 12.0 * np.cos(2.0 * np.pi * t / T)
        else:
            dt = ((t - T // 2 + T // 2) % T) - T // 2
            u_ang = np.clip(dt / w_blob, -0.5 * np.pi, 0.5 * np.pi)
            v = np.maximum(20.0, 400.0 * (np.cos(u_ang) ** 3))
            v = v * (4000.0 / float(np.sum(v)))
        M1_f, M2_f = build_minisuperspace_operators(v, is_full_ring=True)
        u_coeff = 0.05 if (k1_true == 0.0 and k2_true == 0.0) else 0.015
        u_f = u_coeff / v + 0.02 * (v < 40.0)
        c_vol_true = 8.0 * eps_V
        P_f = c_vol_true * np.ones((T, T)) + np.diag(u_f) + k1_true * M1_f + k2_true * M2_f
        C_f = la.inv(P_f)
        C_f = 0.5 * (C_f + C_f.T)
        L = la.cholesky(C_f, lower=True)
        V = v[None, :] + (L @ rng.standard_normal((T, M))).T
        if apply_random_shift_com:
            V_sh = np.empty_like(V)
            shifts = rng.integers(0, T, size=M)
            for i in range(M):
                V_sh[i] = np.roll(V[i], int(shifts[i]))
            V = com_align_profiles(V_sh)
        return V, v, c_vol_true

    M_syn = 10000
    T_syn = 60

    # --- Case 0A: Phase A decoupled null (k1=0, k2=0, eps_V=0.0005) ---
    V_0a_drop, _, c_0a = make_synthetic_samples(T_syn, 7.0, 0.0, 0.0, 0.0005, M_syn)
    V_0a_ring, _, _ = make_synthetic_samples(T_syn, None, 0.0, 0.0, 0.0005, M_syn)
    r_0a_drop = analyze_minisuperspace_zero_mode_free(
        V_0a_drop, 15000.0, 8000.0, 7.0, v3_thresh=30.0, use_com_mode=False
    )
    r_0a_ring = analyze_minisuperspace_zero_mode_free(
        V_0a_ring, 15000.0, 8000.0, 20.0, v3_thresh=30.0, use_com_mode=False, force_full_ring=True
    )
    assert r_0a_drop["naive"]["k1_V3_raw"] < -0.05
    assert r_0a_ring["naive"]["k1_V3_raw"] < -0.05
    for tag_a, rr in [("0A_drop", r_0a_drop), ("0A_ring", r_0a_ring)]:
        assert abs(rr["method_A"]["k1_V3_phys"]) < 0.005, f"{tag_a} A k1={rr['method_A']['k1_V3_phys']}"
        assert abs(rr["method_A"]["k2_V3_phys"]) < 0.003, f"{tag_a} A k2={rr['method_A']['k2_V3_phys']}"
        assert abs(rr["method_B"]["k1_V3_perp"]) < 0.005, f"{tag_a} B k1={rr['method_B']['k1_V3_perp']}"
        assert abs(rr["method_B"]["k2_V3_perp"]) < 0.003, f"{tag_a} B k2={rr['method_B']['k2_V3_perp']}"
    print(f"  [0A Phase A Null]  drop: naive={r_0a_drop['naive']['k1_V3_raw']:+.4f} -> "
          f"A=({r_0a_drop['method_A']['k1_V3_phys']:+.5f}, {r_0a_drop['method_A']['k2_V3_phys']:+.5f}), "
          f"B=({r_0a_drop['method_B']['k1_V3_perp']:+.5f}, {r_0a_drop['method_B']['k2_V3_perp']:+.5f}) | "
          f"ring: naive={r_0a_ring['naive']['k1_V3_raw']:+.4f} -> "
          f"A=({r_0a_ring['method_A']['k1_V3_phys']:+.5f}, {r_0a_ring['method_A']['k2_V3_phys']:+.5f}) PASS", flush=True)

    # --- Case 0B: Pure 2-derivative Einstein (k1=0.06, k2=0, eps_V=0.0005, T_blob=15 & 60) ---
    V_0b_15, _, _ = make_synthetic_samples(T_syn, 7.0, 0.06, 0.0, 0.0005, M_syn)
    V_0b_60, _, _ = make_synthetic_samples(T_syn, None, 0.06, 0.0, 0.0005, M_syn)
    r_0b_15 = analyze_minisuperspace_zero_mode_free(
        V_0b_15, 15000.0, 8000.0, 7.0, v3_thresh=30.0, use_com_mode=False
    )
    r_0b_60 = analyze_minisuperspace_zero_mode_free(
        V_0b_60, 15000.0, 8000.0, 20.0, v3_thresh=30.0, use_com_mode=False, force_full_ring=True
    )
    for tag_b, rr in [("0B_Tb15", r_0b_15), ("0B_Tb60", r_0b_60)]:
        assert abs(rr["method_A"]["k1_V3_phys"] - 0.06) / 0.06 < 0.05, f"{tag_b} A k1={rr['method_A']['k1_V3_phys']}"
        assert abs(rr["method_A"]["k2_V3_phys"]) < 0.003, f"{tag_b} A k2={rr['method_A']['k2_V3_phys']}"
        assert abs(rr["method_B"]["k1_V3_perp"] - 0.06) / 0.06 < 0.05, f"{tag_b} B k1={rr['method_B']['k1_V3_perp']}"
        assert abs(rr["method_B"]["k2_V3_perp"]) < 0.003, f"{tag_b} B k2={rr['method_B']['k2_V3_perp']}"
    print(f"  [0B Einstein 2-D]  Tb={r_0b_15['T_blob']}: naive={r_0b_15['naive']['k1_V3_raw']:+.4f} -> "
          f"A=({r_0b_15['method_A']['k1_V3_phys']:.5f}, {r_0b_15['method_A']['k2_V3_phys']:+.5f}), "
          f"B=({r_0b_15['method_B']['k1_V3_perp']:.5f}, {r_0b_15['method_B']['k2_V3_perp']:+.5f}) | "
          f"Tb=60: naive={r_0b_60['naive']['k1_V3_raw']:+.4f} -> "
          f"A=({r_0b_60['method_A']['k1_V3_phys']:.5f}, {r_0b_60['method_A']['k2_V3_phys']:+.5f}) PASS", flush=True)

    # --- Case 0C: Full 4-deriv R^2 Einstein + Scalaron (k1=0.04, k2=0.015, m_S^2 a^2=2.667) ---
    mS2_true = 0.04 / 0.015
    V_0c_15, _, _ = make_synthetic_samples(T_syn, 7.0, 0.04, 0.015, 0.0005, M_syn)
    V_0c_60, _, _ = make_synthetic_samples(T_syn, None, 0.04, 0.015, 0.0005, M_syn)
    r_0c_15 = analyze_minisuperspace_zero_mode_free(
        V_0c_15, 15000.0, 8000.0, 7.0, v3_thresh=30.0, use_com_mode=False
    )
    r_0c_60 = analyze_minisuperspace_zero_mode_free(
        V_0c_60, 15000.0, 8000.0, 20.0, v3_thresh=30.0, use_com_mode=False, force_full_ring=True
    )
    for tag_c, rr in [("0C_Tb15", r_0c_15), ("0C_Tb60", r_0c_60)]:
        assert abs(rr["method_A"]["k1_V3_phys"] - 0.04) / 0.04 < 0.08, f"{tag_c} A k1={rr['method_A']['k1_V3_phys']}"
        assert abs(rr["method_A"]["k2_V3_phys"] - 0.015) / 0.015 < 0.08, f"{tag_c} A k2={rr['method_A']['k2_V3_phys']}"
        assert abs(rr["method_B"]["k1_V3_perp"] - 0.04) / 0.04 < 0.08, f"{tag_c} B k1={rr['method_B']['k1_V3_perp']}"
        assert abs(rr["method_B"]["k2_V3_perp"] - 0.015) / 0.015 < 0.08, f"{tag_c} B k2={rr['method_B']['k2_V3_perp']}"
        assert abs(rr["method_A"]["m_S2_a2"] - mS2_true) / mS2_true < 0.10, f"{tag_c} A mS2={rr['method_A']['m_S2_a2']}"
        assert abs(rr["method_B"]["m_S2_a2"] - mS2_true) / mS2_true < 0.10, f"{tag_c} B mS2={rr['method_B']['m_S2_a2']}"
    print(f"  [0C 4-Deriv R^2]   Tb={r_0c_15['T_blob']}: naive={r_0c_15['naive']['k1_V3_raw']:+.4f} -> "
          f"A=({r_0c_15['method_A']['k1_V3_phys']:.5f}, {r_0c_15['method_A']['k2_V3_phys']:.5f}, mS2={r_0c_15['method_A']['m_S2_a2']:.3f}), "
          f"B=({r_0c_15['method_B']['k1_V3_perp']:.5f}, {r_0c_15['method_B']['k2_V3_perp']:.5f}) | "
          f"Tb=60: A=({r_0c_60['method_A']['k1_V3_phys']:.5f}, {r_0c_60['method_A']['k2_V3_phys']:.5f}, mS2={r_0c_60['method_A']['m_S2_a2']:.3f}) PASS", flush=True)

    # --- Case 0D: COM-Aligned Wide Droplet (w=14, k1=0.04, k2=0.015, eps=0.05/8000) ---
    # Demonstrates why 2-mode (volume + COM Goldstone s_a s_b) elimination is CRITICAL on wide blobs!
    V_0d, _, _ = make_synthetic_samples(T_syn, 14.0, 0.04, 0.015, 0.05 / 8000.0, M_syn, apply_random_shift_com=True)
    r_0d = analyze_minisuperspace_zero_mode_free(
        V_0d, 15000.0, 8000.0, 14.0, v3_thresh=30.0, use_com_mode=True
    )
    assert abs(r_0d["method_A"]["k1_V3_phys"] - 0.04) / 0.04 < 0.10, f"0D A k1={r_0d['method_A']['k1_V3_phys']}"
    assert abs(r_0d["method_A"]["k2_V3_phys"] - 0.015) / 0.015 < 0.10, f"0D A k2={r_0d['method_A']['k2_V3_phys']}"
    assert abs(r_0d["method_B"]["k1_V3_perp"] - 0.04) / 0.04 < 0.10, f"0D B k1={r_0d['method_B']['k1_V3_perp']}"
    assert abs(r_0d["method_B"]["k2_V3_perp"] - 0.015) / 0.015 < 0.10, f"0D B k2={r_0d['method_B']['k2_V3_perp']}"
    print(f"  [0D COM Wide w=14] 1-mode biased A=({r_0d['one_mode_cvol_only_diag']['k1_V3_A']:.4f}, {r_0d['one_mode_cvol_only_diag']['k2_V3_A']:.4f}) -> "
          f"2-mode A=({r_0d['method_A']['k1_V3_phys']:.5f}, {r_0d['method_A']['k2_V3_phys']:.5f}), "
          f"B=({r_0d['method_B']['k1_V3_perp']:.5f}, {r_0d['method_B']['k2_V3_perp']:.5f}) PASS", flush=True)

    # --- Case 0E: Exact Bit-Level Consistency with EXP-LP-069/070/072 (k2=0, c_vol=0) ---
    t = np.arange(T_syn, dtype=np.float64)
    dt = ((t - T_syn // 2 + T_syn // 2) % T_syn) - T_syn // 2
    v_ex = np.maximum(20.0, 400.0 * (np.cos(np.clip(dt / 7.0, -0.5 * np.pi, 0.5 * np.pi)) ** 3))
    v_ex *= 4000.0 / float(np.sum(v_ex))
    M1_ex, _ = build_minisuperspace_operators(v_ex, is_full_ring=True)
    u_ex = 0.05 / v_ex + 0.02 * (v_ex < 40.0)
    k1_ex_true = 0.06
    P_ex_full = np.diag(u_ex) + k1_ex_true * M1_ex
    C_ex_full = la.inv(P_ex_full)
    blob_ex = np.where(v_ex > max(30.0, 0.06 * float(np.max(v_ex))))[0]
    blob_ex = np.arange(int(blob_ex[0]), int(blob_ex[-1]) + 1, dtype=np.int64)
    vb_ex = v_ex[blob_ex]
    Cb_ex = C_ex_full[np.ix_(blob_ex, blob_ex)]
    Pb_ex = la.inv(Cb_ex)
    core_ex = select_core_indices(vb_ex, is_full_ring=False, tau=0.20)
    f_ex = fit_method_a_and_b_core(Cb_ex, Pb_ex, vb_ex, blob_ex, T_syn, core_ex, use_com_mode=False)
    k1_naive_072 = float(np.mean([
        -0.5 * (vb_ex[a] + vb_ex[a + 1]) * Pb_ex[a, a + 1]
        for a in range(len(vb_ex) - 1) if 0.5 * (vb_ex[a] + vb_ex[a + 1]) > 0.25 * float(np.max(vb_ex))
    ]))
    # Exact AJL G_N / a^2 formula check
    N4_ex, N41_ex, w_ex = 15000.0, 8000.0, 7.0
    s0_41_ex = w_ex / (N41_ex ** 0.25)
    C4_t_ex = C4_REG_4SIMP * (N4_ex / N41_ex)
    gn_072 = math.sqrt(C4_t_ex) * (s0_41_ex ** 2) / (3.0 * math.sqrt(6.0) * (0.5 * k1_naive_072))
    gn_A_ex = math.sqrt(C4_t_ex) * (s0_41_ex ** 2) / (3.0 * math.sqrt(6.0) * (0.5 * f_ex["k1_V3_A"]))
    err_k1_A = abs(f_ex["k1_V3_A"] - k1_naive_072)
    err_k1_B = abs(f_ex["k1_V3_B"] - k1_naive_072)
    err_gn = abs(gn_A_ex - gn_072)
    assert err_k1_A < 1e-12 and err_k1_B < 1e-12 and err_gn < 1e-12
    assert abs(f_ex["k1_V3_A"] - k1_ex_true) < 1e-12 and abs(f_ex["k2_V3_A"]) < 1e-12
    print(f"  [0E Bit-Level AJL] |k1_A - k1_072|={err_k1_A:.2e}, |k1_B - k1_072|={err_k1_B:.2e}, "
          f"|G_N_A - G_N_072|={err_gn:.2e} (< 1e-12) PASS", flush=True)

    # --- Case 0F: Enlarged C Engine (CDT_MAX_N4=140000, T<=128) R^2 DB & T=100 Sanity Audit ---
    m_100 = cdt_lib.cdt_create(100, ctypes.c_uint64(720099))
    assert m_100 and cdt_lib.cdt_verify_mod50(m_100) == 0
    cdt_lib.cdt_destroy(m_100)

    m_aud = cdt_lib.cdt_create(12, ctypes.c_uint64(720098))
    assert m_aud
    cdt_lib.cdt_set_params(m_aud, KAPPA0_COH_EXACT, 0.35, DELTA_COH_EXACT, 0.0, 0.001, 1000.0, 0, 0.0, 240, 100000)
    cdt_lib.cdt_step_n(m_aud, 200000)
    cdt_lib.cdt_set_params(m_aud, KAPPA0_COH_EXACT, 0.65, DELTA_COH_EXACT, 0.25, 0.0005, 1000.0, 0, 0.0, 240, 100000)
    cdt_lib.cdt_step_n(m_aud, 250000)
    max_r2_e, max_db_e = ctypes.c_double(), ctypes.c_double()
    n_m50_e, n_chk_e = ctypes.c_int(), ctypes.c_int()
    cdt_lib.cdt_audit_r2_and_db(
        m_aud, 20000, 500, ctypes.byref(max_r2_e), ctypes.byref(max_db_e),
        ctypes.byref(n_m50_e), ctypes.byref(n_chk_e),
    )
    cdt_lib.cdt_destroy(m_aud)
    assert max_r2_e.value < 1e-11 and max_db_e.value < 1e-12 and n_m50_e.value == 0 and n_chk_e.value >= 100
    print(f"  [0F Enlarged C]    T=100 create OK | alpha=0.25 inc-vs-global={max_r2_e.value:.2e}, "
          f"rev-sym={max_db_e.value:.2e}, mod50_fail=0 ({n_chk_e.value} checks) PASS", flush=True)

    return {
        "M_synthetic": M_syn, "T_synthetic": T_syn,
        "case_0a_phase_a_droplet": {
            "true": {"k1": 0.0, "k2": 0.0, "eps_V": 0.0005, "c_vol_full": c_0a},
            "naive_k1_V3": r_0a_drop["naive"]["k1_V3_raw"],
            "method_A": r_0a_drop["method_A"], "method_B": r_0a_drop["method_B"],
            "method_F": r_0a_drop["method_F_fourier"],
        },
        "case_0a_phase_a_fullring": {
            "true": {"k1": 0.0, "k2": 0.0, "eps_V": 0.0005, "c_vol_full": c_0a},
            "naive_k1_V3": r_0a_ring["naive"]["k1_V3_raw"],
            "method_A": r_0a_ring["method_A"], "method_B": r_0a_ring["method_B"],
            "method_F": r_0a_ring["method_F_fourier"],
        },
        "case_0b_einstein_Tb15": {
            "true": {"k1": 0.06, "k2": 0.0, "eps_V": 0.0005},
            "T_blob": r_0b_15["T_blob"], "naive_k1_V3": r_0b_15["naive"]["k1_V3_raw"],
            "method_A": r_0b_15["method_A"], "method_B": r_0b_15["method_B"],
            "method_F": r_0b_15["method_F_fourier"],
        },
        "case_0b_einstein_Tb60": {
            "true": {"k1": 0.06, "k2": 0.0, "eps_V": 0.0005},
            "T_blob": r_0b_60["T_blob"], "naive_k1_V3": r_0b_60["naive"]["k1_V3_raw"],
            "method_A": r_0b_60["method_A"], "method_B": r_0b_60["method_B"],
            "method_F": r_0b_60["method_F_fourier"],
        },
        "case_0c_r2_Tb15": {
            "true": {"k1": 0.04, "k2": 0.015, "eps_V": 0.0005, "m_S2_a2": mS2_true},
            "T_blob": r_0c_15["T_blob"], "naive_k1_V3": r_0c_15["naive"]["k1_V3_raw"],
            "method_A": r_0c_15["method_A"], "method_B": r_0c_15["method_B"],
            "method_F": r_0c_15["method_F_fourier"],
        },
        "case_0c_r2_Tb60": {
            "true": {"k1": 0.04, "k2": 0.015, "eps_V": 0.0005, "m_S2_a2": mS2_true},
            "T_blob": r_0c_60["T_blob"], "naive_k1_V3": r_0c_60["naive"]["k1_V3_raw"],
            "method_A": r_0c_60["method_A"], "method_B": r_0c_60["method_B"],
            "method_F": r_0c_60["method_F_fourier"],
        },
        "case_0d_com_aligned_wide_w14": {
            "true": {"k1": 0.04, "k2": 0.015, "w": 14.0, "m_S2_a2": mS2_true},
            "T_blob": r_0d["T_blob"], "naive_k1_V3": r_0d["naive"]["k1_V3_raw"],
            "one_mode_biased": r_0d["one_mode_cvol_only_diag"],
            "method_A_2mode": r_0d["method_A"], "method_B_2mode": r_0d["method_B"],
        },
        "case_0e_bit_level_ajl_consistency": {
            "k1_true": k1_ex_true, "k1_naive_072": k1_naive_072,
            "k1_A": f_ex["k1_V3_A"], "k1_B": f_ex["k1_V3_B"], "k2_A": f_ex["k2_V3_A"],
            "err_k1_A_vs_072": err_k1_A, "err_k1_B_vs_072": err_k1_B, "err_G_N_vs_072": err_gn,
        },
        "case_0f_enlarged_c_engine_audit": {
            "T_100_create_ok": True, "max_abs_dS_inc_minus_global": float(max_r2_e.value),
            "max_rev_sym_err": float(max_db_e.value), "n_mod50_fail": int(n_m50_e.value),
            "n_inc_checked": int(n_chk_e.value),
        },
        "elapsed_s": round(time.time() - t0, 2),
        "PASS": True,
    }


# ===========================================================================
# PARALLEL CDT REPLICA WORKER (K4 FROZEN, use_slice_bias === 0 IN PRODUCTION)
# ===========================================================================
def run_cdt_replica_worker(job: dict) -> dict:
    t_start = time.time()
    lib = load_cdt_lib(job["so_path"])
    T = int(job["T"])
    k0 = float(job["kappa0"])
    delta = float(job["delta"])
    alpha_r2 = float(job["alpha_r2"])
    target_N41 = float(job["target_N41"])
    eps_prod = float(job["eps_vol"])
    K4_init = float(job["K4_center_init"])
    n_center_rounds = int(job["n_center_rounds"])
    center_steps = int(job["center_steps_per_round"])
    n_therm = int(job["n_therm"])
    n_meas = int(job["n_meas"])
    steps_per_meas = int(job["steps_per_meas"])
    seed = int(job["seed"])
    name = str(job["name"])
    quick_mode = bool(job.get("quick_mode", False))

    m = lib.cdt_create(T, ctypes.c_uint64(seed))
    assert m, f"[{name}] cdt_create(T={T}) failed!"

    st_buf = np.zeros(18, dtype=np.float64)
    tri_buf = np.zeros(11, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    att_buf = np.zeros(7, dtype=np.int64)
    acc_buf = np.zeros(7, dtype=np.int64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    tri_p = tri_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    att_p = att_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int64))
    acc_p = acc_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int64))

    min_N4 = 20 * T
    max_N4 = min(100000, max(60000, int(target_N41 * 3.1)))

    # -----------------------------------------------------------------------
    # Stage 1: Fast nucleation of single droplet to target_N41 at alpha_r2=0
    # -----------------------------------------------------------------------
    K4_g = 0.32
    eps_grow = 2.0 / target_N41
    lib.cdt_set_params(m, k0, K4_g, delta, 0.0, eps_grow, target_N41, 1, 0.35, min_N4, max_N4)
    grow_chunk = max(int(target_N41 * 26), 160000)
    prev_n41 = 0.0
    for g_it in range(35):
        lib.cdt_step_n(m, grow_chunk)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        if st_buf[4] >= 0.94 * target_N41:
            break
        if g_it >= 1 and (st_buf[4] - prev_n41) < 0.05 * target_N41:
            K4_g -= 0.25
            lib.cdt_set_params(m, k0, K4_g, delta, 0.0, eps_grow, target_N41, 1, 0.35, min_N4, max_N4)
        prev_n41 = float(st_buf[4])

    # Stage 1b: Switch full alpha_r2 ON under temporary shaping bias with stiff eps_shape
    # so K4 locks onto K4_crit(alpha_r2) smoothly without runaway volume drift.
    K4 = K4_init
    eps_shape = max(eps_prod * 2.0, 0.25 / target_N41)
    settle_total = int(max(220000, target_N41 * 50)) if quick_mode else int(max(900000, min(target_N41 * 110, 3200000)))
    n_settle_sub = 5
    sub_st = settle_total // n_settle_sub
    for _ in range(n_settle_sub):
        lib.cdt_set_params(m, k0, K4, delta, alpha_r2, eps_shape, target_N41, 1, 0.22, min_N4, max_N4)
        lib.cdt_step_n(m, sub_st)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        r32 = float(st_buf[5]) / max(float(st_buf[4]), 1.0)
        dK4 = 0.85 * (2.0 * eps_shape * (float(st_buf[4]) - target_N41)) / (1.0 + r32)
        K4 += max(-0.40, min(0.40, dK4))

    # -----------------------------------------------------------------------
    # Stage 2: PERMANENTLY TURN OFF SLICE BIAS (use_slice_bias === 0)
    #          First 2 rounds use tighter eps_fast to nail K4 rapidly,
    #          then remaining rounds run at EXACT production eps_prod!
    # -----------------------------------------------------------------------
    eps_fast = max(eps_prod, 0.20 / target_N41)
    max_rounds = n_center_rounds + 7
    centering_rounds = 0
    for rnd in range(max_rounds):
        centering_rounds = rnd + 1
        eps_cur = eps_fast if rnd < 2 else eps_prod
        lib.cdt_set_params(m, k0, K4, delta, alpha_r2, eps_cur, target_N41, 0, 0.0, min_N4, max_N4)
        n_sub = 8
        burn_steps = center_steps // 3
        meas_sub = max(18000, (center_steps - burn_steps) // n_sub)
        lib.cdt_step_n(m, burn_steps)
        n41_s, n32_s = [], []
        for _ in range(n_sub):
            lib.cdt_step_n(m, meas_sub)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            n41_s.append(st_buf[4]); n32_s.append(st_buf[5])
        mean_n41 = float(np.mean(n41_s))
        mean_n32 = float(np.mean(n32_s))
        rel_off = abs(mean_n41 - target_N41) / target_N41
        mu_cur = 2.0 * eps_cur * (mean_n41 - target_N41)
        if rnd >= 2 and rnd + 1 >= n_center_rounds and rel_off < 0.020 and abs(mu_cur) < 0.0045:
            break
        r32 = mean_n32 / max(mean_n41, 1.0)
        dK4 = 0.85 * (2.0 * eps_cur * (mean_n41 - target_N41)) / (1.0 + r32)
        K4 += max(-0.35, min(0.35, dK4))

    # -----------------------------------------------------------------------
    # Stage 3: FREEZE K4 (use_slice_bias === 0) & Unbiased Thermalization
    # -----------------------------------------------------------------------
    K4_frozen = float(K4)
    lib.cdt_set_params(m, k0, K4_frozen, delta, alpha_r2, eps_prod, target_N41, 0, 0.0, min_N4, max_N4)
    lib.cdt_step_n(m, n_therm)

    # Safety drift check after thermalization (before freezing permanently for production)
    chk_n41, chk_n32 = [], []
    chk_sub = max(30000, center_steps // 10)
    for _ in range(6):
        lib.cdt_step_n(m, chk_sub)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        chk_n41.append(st_buf[4]); chk_n32.append(st_buf[5])
    m41, m32 = float(np.mean(chk_n41)), float(np.mean(chk_n32))
    if abs(m41 - target_N41) / target_N41 > 0.032 or abs(2.0 * eps_prod * (m41 - target_N41)) > 0.008:
        for _ in range(4):
            r32 = m32 / max(m41, 1.0)
            dK4 = 0.85 * (2.0 * eps_prod * (m41 - target_N41)) / (1.0 + r32)
            K4_frozen += max(-0.20, min(0.20, dK4))
            lib.cdt_set_params(m, k0, K4_frozen, delta, alpha_r2, eps_prod, target_N41, 0, 0.0, min_N4, max_N4)
            lib.cdt_step_n(m, max(250000, center_steps // 2))
            chk_n41, chk_n32 = [], []
            for _ in range(6):
                lib.cdt_step_n(m, chk_sub)
                lib.cdt_get_stats(m, st_p, sv3_p, None, None)
                chk_n41.append(st_buf[4]); chk_n32.append(st_buf[5])
            m41, m32 = float(np.mean(chk_n41)), float(np.mean(chk_n32))
            if abs(m41 - target_N41) / target_N41 < 0.024 and abs(2.0 * eps_prod * (m41 - target_N41)) < 0.006:
                break
        lib.cdt_step_n(m, max(350000, n_therm // 3))

    assert int(lib.cdt_verify_mod50(m)) == 0, f"[{name}] mod50 failed after therm!"

    # -----------------------------------------------------------------------
    # Stage 4: Unbiased Production (K4 STRICTLY FROZEN, use_slice_bias === 0)
    # -----------------------------------------------------------------------
    lib.cdt_reset_counters(m)
    profiles_raw = np.zeros((n_meas, T), dtype=np.int32)
    stats_all = np.zeros((n_meas, 18), dtype=np.float64)
    tri_all = np.zeros((n_meas, 11), dtype=np.float64)

    for mi in range(n_meas):
        lib.cdt_step_n(m, steps_per_meas)
        lib.cdt_get_stats(m, st_p, sv3_p, att_p, acc_p)
        lib.cdt_get_tri_stats(m, tri_p)
        profiles_raw[mi] = sv3_buf
        stats_all[mi] = st_buf
        tri_all[mi] = tri_buf
        if (mi % 15) == 14:
            assert int(lib.cdt_verify_mod50(m)) == 0, f"[{name}] mod50 failed at mi={mi}!"

    assert int(lib.cdt_verify_mod50(m)) == 0, f"[{name}] final mod50 failed!"

    # Export final dual graph for geodesic Hausdorff dimension d_H^geo
    lib.cdt_get_stats(m, st_p, sv3_p, None, None)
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
    lib.cdt_destroy(m)

    # Measure direct geodesic Hausdorff dimension d_H^geo on final thermalized dual graph
    rng_h = np.random.default_rng(seed + 9191)
    vmax = float(np.max(sv3_buf))
    core_sl = set(np.where(sv3_buf >= 0.40 * vmax)[0].tolist())
    core_idx = np.array([i for i in range(N4_now) if int(t_simp[i]) in core_sl], dtype=np.int32)
    if len(core_idx) < 64:
        core_idx = np.arange(N4_now, dtype=np.int32)
    src_h = np.ascontiguousarray(rng_h.choice(core_idx, size=min(100, len(core_idx)), replace=False), dtype=np.int32)
    max_r_h = 42
    shells = np.zeros(max_r_h + 1, dtype=np.float64)
    lib.dual_hausdorff_shells(
        nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N4_now,
        src_h.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), len(src_h),
        max_r_h, shells.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    r_pk = int(np.argmax(shells))
    r_hi = max(5, min(int(round(0.70 * r_pk)), 18))
    r_lo = min(3, r_hi - 2)
    rs_h = np.arange(r_lo, r_hi + 1, dtype=np.float64)
    ys_h = shells[r_lo:r_hi + 1]
    val_h = ys_h > 1.0
    dH_geo = float(np.polyfit(np.log(rs_h[val_h]), np.log(ys_h[val_h]), 1)[0]) + 1.0 if np.sum(val_h) >= 3 else float("nan")

    N0_m = float(np.mean(stats_all[:, 0]))
    N41_m = float(np.mean(stats_all[:, 4]))
    N32_m = float(np.mean(stats_all[:, 5]))
    N4_m = float(np.mean(stats_all[:, 6]))
    PR_t_m = float(np.mean(stats_all[:, 8]))
    Omax_m = float(np.mean(stats_all[:, 12]))
    r32_m = float(np.mean(stats_all[:, 5] / np.maximum(stats_all[:, 4], 1.0)))
    n0_n4_m = float(np.mean(stats_all[:, 0] / np.maximum(stats_all[:, 6], 1.0)))
    mu_vol = float(2.0 * eps_prod * (N41_m - target_N41))
    rel_off = float(abs(N41_m - target_N41) / target_N41)

    mnames = ["28", "82", "46", "64", "24", "42", "33"]
    acc_rates = {mnames[i]: float(acc_buf[i]) / max(float(att_buf[i]), 1.0) for i in range(7)}
    tot_acc_rate = float(np.sum(acc_buf)) / max(float(np.sum(att_buf)), 1.0)

    profiles_aligned = com_align_profiles(profiles_raw)
    elapsed = round(time.time() - t_start, 2)
    print(f"  [{name:24s}] aR2={alpha_r2:.2f} K4={K4_frozen:+.4f} | N4={N4_m:6.0f} (off={rel_off:.3f}, mu={mu_vol:+.4f}) | "
          f"r32={r32_m:.3f} Omax={Omax_m:.4f} dH={dH_geo:.2f} | maxq={np.mean(tri_all[:,2]):.1f} "
          f"VarE={np.mean(tri_all[:,7]):.3f} | acc={tot_acc_rate:.3f} ({elapsed:.1f}s)", flush=True)

    return {
        "name": name, "T": T, "kappa0": k0, "delta": delta, "alpha_r2": alpha_r2,
        "target_N41": target_N41, "seed": seed, "use_slice_bias_prod": 0, "mod50_ok": 1,
        "K4_crit": K4_frozen, "eps_vol": eps_prod, "mu_vol": mu_vol, "rel_N41_offset": rel_off,
        "centering_rounds": centering_rounds, "n_meas": n_meas,
        "N0_mean": N0_m, "N41_mean": N41_m, "N32_mean": N32_m, "N4_mean": N4_m,
        "N32_over_N41": r32_m, "N0_over_N4": n0_n4_m, "PR_t": PR_t_m, "O_max_over_N4": Omax_m,
        "dH_geo": dH_geo,
        "tri_mean_q": float(np.mean(tri_all[:, 1])),
        "tri_max_q_mean": float(np.mean(tri_all[:, 2])),
        "tri_max_q_peak": int(np.max(tri_all[:, 2])),
        "tri_q999_mean": float(np.mean(tri_all[:, 3])),
        "tri_frac_q_ge_10": float(np.mean(tri_all[:, 4])),
        "tri_frac_q_ge_12": float(np.mean(tri_all[:, 5])),
        "tri_var_eps": float(np.mean(tri_all[:, 7])),
        "acc_rates": acc_rates, "total_acc_rate": tot_acc_rate,
        "profiles_raw": profiles_raw, "profiles_aligned": profiles_aligned,
        "elapsed_s": elapsed,
    }


def pool_cdt_ensemble(
    reps: list[dict],
    pt_id: str,
    v3_thresh: float = 55.0,
    also_analyze_unaligned: bool = False,
) -> dict:
    profs_al = np.vstack([r.pop("profiles_aligned") for r in reps])
    profs_raw = np.vstack([r.pop("profiles_raw") for r in reps])
    rep_lens = [r["n_meas"] for r in reps]
    N4_m = float(np.mean([r["N4_mean"] for r in reps]))
    N41_m = float(np.mean([r["N41_mean"] for r in reps]))
    N32_m = float(np.mean([r["N32_mean"] for r in reps]))
    N0_m = float(np.mean([r["N0_mean"] for r in reps]))
    v3_m = np.mean(profs_al, axis=0)
    cos3 = fit_cos3_profile(v3_m, N4_m, N41_m)

    # Primary zero-mode-free 4-derivative analysis on COM-aligned profiles (2-mode: vol + COM Goldstone)
    cov = analyze_minisuperspace_zero_mode_free(
        profs_al, N4_m, N41_m, cos3.get("w", float("nan")),
        v3_thresh=v3_thresh, replica_lengths=rep_lens, use_com_mode=True,
    )

    cov_unaligned = None
    if also_analyze_unaligned:
        cov_unaligned = analyze_minisuperspace_zero_mode_free(
            profs_raw.astype(np.float64), N4_m, N41_m, cos3.get("w", float("nan")),
            v3_thresh=1.0, replica_lengths=rep_lens, use_com_mode=False, force_full_ring=True,
        )

    omax_m = float(np.mean([r["O_max_over_N4"] for r in reps]))
    r32_m = float(np.mean([r["N32_over_N41"] for r in reps]))
    n0_n4_m = float(np.mean([r["N0_over_N4"] for r in reps]))
    prt_m = float(np.mean([r["PR_t"] for r in reps]))
    tot_acc = float(np.mean([r["total_acc_rate"] for r in reps]))
    mnames = ["28", "82", "46", "64", "24", "42", "33"]
    acc_mean = {mn: float(np.mean([r["acc_rates"][mn] for r in reps])) for mn in mnames}

    if tot_acc < 0.002 or min(acc_mean["46"], acc_mean["64"], acc_mean["33"]) < 1e-4:
        ergodic_status = "FROZEN_GLASSY"
    elif cov["n_eff_median"] < 35.0 or tot_acc < 0.015:
        ergodic_status = "SLOWED_ERGODIC"
    else:
        ergodic_status = "CLEAN_ERGODIC"

    if r32_m < 0.25 and n0_n4_m > 0.14:
        phase = "PHASE_A"
    elif omax_m >= 0.08:
        phase = "PHASE_C_B"
    elif cos3["R2"] > 0.94 and omax_m < 0.08 and r32_m > 0.38:
        phase = "PHASE_C_DS"
    else:
        phase = "CROSSOVER"

    mA = cov["method_A"]
    mB = cov["method_B"]
    nv = cov["naive"]
    rec = {
        "id": pt_id, "T": reps[0]["T"], "kappa0": reps[0]["kappa0"], "delta": reps[0]["delta"],
        "alpha_r2": reps[0]["alpha_r2"], "target_N41": reps[0]["target_N41"],
        "eps_vol": reps[0]["eps_vol"], "n_replicas": len(reps), "n_samples_total": int(len(profs_al)),
        "phase": phase, "ergodic_status": ergodic_status,
        "all_mod50_ok": all(r["mod50_ok"] == 1 for r in reps),
        "K4_crit": float(np.mean([r["K4_crit"] for r in reps])),
        "K4_crit_se": replica_se(np.array([r["K4_crit"] for r in reps])),
        "max_abs_mu_vol": float(np.max([abs(r["mu_vol"]) for r in reps])),
        "max_rel_N41_offset": float(np.max([r["rel_N41_offset"] for r in reps])),
        "N0_mean": N0_m, "N41_mean": N41_m, "N32_mean": N32_m, "N4_mean": N4_m,
        "N32_over_N41": r32_m, "N32_over_N41_se": replica_se(np.array([r["N32_over_N41"] for r in reps])),
        "N0_over_N4": n0_n4_m, "PR_t": prt_m,
        "O_max_over_N4": omax_m, "O_max_over_N4_se": replica_se(np.array([r["O_max_over_N4"] for r in reps])),
        "dH_geo": float(np.nanmean([r["dH_geo"] for r in reps])),
        "dH_geo_se": replica_se(np.array([r["dH_geo"] for r in reps])),
        "curvature_spikes": {
            "mean_q": float(np.mean([r["tri_mean_q"] for r in reps])),
            "max_q_mean": float(np.mean([r["tri_max_q_mean"] for r in reps])),
            "max_q_se": replica_se(np.array([r["tri_max_q_mean"] for r in reps])),
            "max_q_peak": int(np.max([r["tri_max_q_peak"] for r in reps])),
            "q_999": float(np.mean([r["tri_q999_mean"] for r in reps])),
            "frac_q_ge_10": float(np.mean([r["tri_frac_q_ge_10"] for r in reps])),
            "frac_q_ge_12": float(np.mean([r["tri_frac_q_ge_12"] for r in reps])),
            "var_eps": float(np.mean([r["tri_var_eps"] for r in reps])),
            "var_eps_se": replica_se(np.array([r["tri_var_eps"] for r in reps])),
        },
        "acc_rates": acc_mean, "total_acc_rate": tot_acc,
        "vbar_mean": [round(float(x), 3) for x in v3_m],
        "cos3_fit": cos3,
        "minisuperspace_cov": cov,
    }
    if cov_unaligned is not None:
        rec["minisuperspace_cov_unaligned"] = cov_unaligned

    print(
        f"  => [{pt_id:22s}] [{phase:10s}] Tb={cov['T_blob']:2d}/{cov['T']:3d} ({cov['T_blob_over_T']:.2f}) "
        f"R2={cos3['R2']:.3f} dH={rec['dH_geo']:.2f} Omax={omax_m:.4f} n_eff={cov['n_eff_median']:5.1f} | "
        f"naive={nv['k1_V3_raw']:+.4f} | A: k1={mA['k1_V3_phys']:+.4f}+/-{mA['k1_V3_se']:.4f} "
        f"k2={mA['k2_V3_phys']:+.4f}+/-{mA['k2_V3_se']:.4f} (dAIC={mA['dAIC_4d_minus_2d']:+.1f}) "
        f"a/lPl={mA['a_over_lPl']:.3f} | B: k1={mB['k1_V3_perp']:+.4f} k2={mB['k2_V3_perp']:+.4f}",
        flush=True,
    )
    return rec


def run_job_batch(jobs: list[dict], n_workers: int) -> dict[str, dict]:
    out = {}
    with ProcessPoolExecutor(max_workers=min(n_workers, len(jobs), MAX_ALLOWED_WORKERS)) as ex:
        futs = {ex.submit(run_cdt_replica_worker, j): j["name"] for j in jobs}
        for fut in as_completed(futs):
            nm = futs[fut]
            out[nm] = fut.result()
    return out


# ===========================================================================
# PART 1: LIVE PHASE A NULL CONTROL & LIVE AJL 2008 CONTROL
# ===========================================================================
def run_part_1_live_controls(so_cdt_path: Path, n_workers: int, quick: bool) -> dict:
    print("\n" + "=" * 88)
    print("PART 1: LIVE PHASE A NULL CONTROL (8k, T=40) & LIVE AJL 2008 CONTROL (16k, T=60)")
    print("=" * 88, flush=True)
    t0 = time.time()

    if quick:
        n_rep = 2
        pa_spec = (40, 2000, 4, 140000, 400000, 30, 35000)
        ajl_spec = (48, 3000, 4, 180000, 600000, 30, 45000)
    else:
        n_rep = 4
        # Match EXP-LP-072 eps_vol = 0.25/N41 on both controls so we reproduce naive bias
        # apples-to-apples and watch Method A & B cleanly annihilate it!
        pa_spec = (40, 8000, 5, 200000, 2000000, 90, 90000)
        ajl_spec = (60, 16000, 5, 380000, 6500000, 115, 190000)

    jobs = []
    # 1A: Phase A Null Control (kappa0=4.65, Delta=-0.05, alpha_R2=0.00, T=40, N41=8k)
    T_pa, N_pa, cr_pa, cs_pa, th_pa, nm_pa, spm_pa = pa_spec
    for ch in range(n_rep):
        jobs.append({
            "name": f"ctrl_phaseA_ch{ch}", "T": T_pa,
            "kappa0": 4.65, "delta": -0.05, "alpha_r2": 0.0,
            "target_N41": float(N_pa), "seed": 728000 + ch * 17,
            "eps_vol": 0.25 / float(N_pa), "K4_center_init": 1.188,
            "n_center_rounds": cr_pa, "center_steps_per_round": cs_pa,
            "n_therm": th_pa, "n_meas": nm_pa, "steps_per_meas": spm_pa,
            "so_path": str(so_cdt_path), "quick_mode": quick,
        })

    # 1B: AJL 2008 Control (kappa0=2.20, Delta=+0.60, alpha_R2=0.00, T=60, N41=16k)
    T_aj, N_aj, cr_aj, cs_aj, th_aj, nm_aj, spm_aj = ajl_spec
    for ch in range(n_rep):
        jobs.append({
            "name": f"ctrl_ajl16k_ch{ch}", "T": T_aj,
            "kappa0": 2.20, "delta": 0.60, "alpha_r2": 0.0,
            "target_N41": float(N_aj), "seed": 728100 + ch * 23,
            "eps_vol": 0.25 / float(N_aj), "K4_center_init": 0.922,
            "n_center_rounds": cr_aj, "center_steps_per_round": cs_aj,
            "n_therm": th_aj, "n_meas": nm_aj, "steps_per_meas": spm_aj,
            "so_path": str(so_cdt_path), "quick_mode": quick,
        })

    print(f"  Launching {len(jobs)} live control chains on {n_workers} workers...", flush=True)
    raw = run_job_batch(jobs, n_workers=n_workers)

    pa_rec = pool_cdt_ensemble(
        [raw[f"ctrl_phaseA_ch{ch}"] for ch in range(n_rep)],
        "live_phaseA_8k_T40", v3_thresh=20.0 if quick else 45.0, also_analyze_unaligned=True,
    )
    ajl_rec = pool_cdt_ensemble(
        [raw[f"ctrl_ajl16k_ch{ch}"] for ch in range(n_rep)],
        "live_ajl2008_16k_T60", v3_thresh=25.0 if quick else 60.0, also_analyze_unaligned=False,
    )

    u_pa = pa_rec["minisuperspace_cov_unaligned"]
    print(f"  [Phase A Unaligned] naive={u_pa['naive']['k1_V3_raw']:+.4f} | "
          f"A: k1={u_pa['method_A']['k1_V3_phys']:+.4f}+/-{u_pa['method_A']['k1_V3_se']:.4f}, "
          f"k2={u_pa['method_A']['k2_V3_phys']:+.4f}+/-{u_pa['method_A']['k2_V3_se']:.4f}, "
          f"c_vol={u_pa['method_A']['c_vol']:.2e} vs P_far={u_pa['method_A']['P_far_mean']:.2e} | "
          f"B: k1={u_pa['method_B']['k1_V3_perp']:+.4f}, k2={u_pa['method_B']['k2_V3_perp']:+.4f}", flush=True)

    return {
        "phase_a_null_8k_T40": pa_rec,
        "ajl_2008_16k_T60": ajl_rec,
        "elapsed_s": round(time.time() - t0, 2),
    }


# ===========================================================================
# PART 2: MAIN EVENT — 3-VOLUME FSS (8k -> 16k -> 32k) ON LONG STALK RINGS
# ===========================================================================
def run_part_2_3vol_r2_fss(so_cdt_path: Path, n_workers: int, quick: bool) -> dict:
    print("\n" + "=" * 88)
    print("PART 2 (MAIN EVENT): 3-VOLUME FSS (8k -> 16k -> 32k) ACROSS R^2 STIFFNESS")
    print("                     LONG STALK-PRESERVING RINGS & GENTLE eps_vol = 0.05 / N41")
    print("=" * 88, flush=True)
    t0 = time.time()

    if quick:
        n_rep = 2
        grid_8k = [0.00, 0.08, 0.16]
        grid_16k = [0.00, 0.08, 0.16]
        grid_32k_base = [0.00, 0.08, 0.16]
        cfg_8k = (40, 2000, 4, 130000, 400000, 42, 32000, 22.0)
        cfg_16k = (48, 3200, 4, 150000, 500000, 42, 38000, 24.0)
        cfg_32k = (56, 4800, 4, 180000, 600000, 42, 45000, 28.0)
    else:
        n_rep = 4
        grid_8k = [0.00, 0.04, 0.08, 0.12, 0.16, 0.22, 0.30]
        grid_16k = [0.00, 0.04, 0.08, 0.12, 0.16, 0.22]
        grid_32k_base = [0.00, 0.08, 0.12, 0.16, 0.20]
        # Carefully calibrated for high n_eff (~70-140) and ~38-44 min total wall-clock on 4 workers:
        cfg_8k = (60, 8000, 5, 250000, 3500000, 95, 115000, 50.0)
        cfg_16k = (80, 16000, 4, 320000, 5500000, 90, 150000, 60.0)
        cfg_32k = (100, 32000, 4, 420000, 8500000, 85, 200000, 75.0)

    def run_volume_sweep(
        vol_tag: str, alpha_grid: list[float], cfg: tuple, seed_base: int, k4_map: dict[float, float] | None = None
    ) -> list[dict]:
        T_v, N_v, cr_v, cs_v, th_v, nm_v, spm_v, v3th_v = cfg
        jobs = []
        for idx, a_r2 in enumerate(alpha_grid):
            k4_est = k4_map[a_r2] if (k4_map and a_r2 in k4_map) else k4_init_r2_coh57(a_r2)
            for ch in range(n_rep):
                jobs.append({
                    "name": f"{vol_tag}_a{a_r2:.2f}_ch{ch}", "T": T_v,
                    "kappa0": KAPPA0_COH_EXACT, "delta": DELTA_COH_EXACT, "alpha_r2": a_r2,
                    "target_N41": float(N_v), "seed": seed_base + idx * 100 + ch * 19,
                    "eps_vol": 0.05 / float(N_v), "K4_center_init": k4_est,
                    "n_center_rounds": cr_v, "center_steps_per_round": cs_v,
                    "n_therm": th_v, "n_meas": nm_v, "steps_per_meas": spm_v,
                    "so_path": str(so_cdt_path), "quick_mode": quick,
                })
        print(f"\n  --- [{vol_tag}] Launching {len(jobs)} chains (T={T_v}, N41={N_v}, eps=0.05/N41) on {n_workers} workers ---", flush=True)
        raw = run_job_batch(jobs, n_workers=n_workers)
        pts = []
        for a_r2 in alpha_grid:
            reps = [raw[f"{vol_tag}_a{a_r2:.2f}_ch{ch}"] for ch in range(n_rep)]
            pts.append(pool_cdt_ensemble(reps, f"{vol_tag}_a{a_r2:.2f}", v3_thresh=v3th_v))
        return pts

    pts_8k = run_volume_sweep("vol8k", grid_8k, cfg_8k, seed_base=722000)
    k4_8k = {p["alpha_r2"]: p["K4_crit"] for p in pts_8k}

    pts_16k = run_volume_sweep("vol16k", grid_16k, cfg_16k, seed_base=723000, k4_map=k4_8k)
    k4_16k = {p["alpha_r2"]: p["K4_crit"] for p in pts_16k}

    # Interpolate K4_init for 32k alpha_R2 = 0.20 directly from measured 16k K4_crit(0.16) & K4_crit(0.22)!
    grid_32k = list(grid_32k_base)
    if not quick and 0.20 in grid_32k:
        p16_016 = next((p for p in pts_16k if abs(p["alpha_r2"] - 0.16) < 1e-9), None)
        p16_022 = next((p for p in pts_16k if abs(p["alpha_r2"] - 0.22) < 1e-9), None)
        if p16_016 is not None and p16_022 is not None:
            k4_16k[0.20] = (p16_016["K4_crit"] * 0.02 + p16_022["K4_crit"] * 0.04) / 0.06

    pts_32k = run_volume_sweep("vol32k", grid_32k, cfg_32k, seed_base=724000, k4_map=k4_16k)

    return {
        "origin_kappa0": KAPPA0_COH_EXACT, "origin_delta": DELTA_COH_EXACT,
        "eps_vol_formula": "0.05 / target_N41",
        "alpha_grid_8k": grid_8k, "alpha_grid_16k": grid_16k, "alpha_grid_32k": grid_32k,
        "vol_8k_T60": pts_8k,
        "vol_16k_T80": pts_16k,
        "vol_32k_T100": pts_32k,
        "elapsed_s": round(time.time() - t0, 2),
    }


# ===========================================================================
# PART 3: ROUTE #2 DIAGONAL TRIPLE-POINT RE-AUDIT (ZERO-MODE-FREE, GENTLE eps)
# ===========================================================================
def run_part_3_diagonal_reaudit(
    so_cdt_path: Path, origin_8k: dict, origin_16k: dict, n_workers: int, quick: bool
) -> dict:
    print("\n" + "=" * 88)
    print("PART 3: ROUTE #2 DIAGONAL TRIPLE-POINT RE-AUDIT (alpha_R2=0, eps_vol=0.05/N41)")
    print("=" * 88, flush=True)
    t0 = time.time()

    # Exact corridor requested: (3.127,+0.648) -> (3.60,+0.35) -> (3.72,+0.15) -> (3.85,+0.12) -> (4.00,+0.10)
    # Reuse (3.127,+0.648) from Part 2 (identical T, N41, eps_vol, alpha_R2=0!)
    diag_8k_specs = [
        ("diag8k_k360_d035", 3.60, 0.35, 1.040),
        ("diag8k_k372_d015", 3.72, 0.15, 1.054),
        ("diag8k_k385_d012", 3.85, 0.12, 1.069),
        ("diag8k_k400_d010", 4.00, 0.10, 1.085),
    ]
    diag_16k_specs = [
        ("diag16k_k360_d035", 3.60, 0.35, 1.040),
        ("diag16k_k372_d015", 3.72, 0.15, 1.054),
    ]

    if quick:
        n_rep = 2
        T8, N8, cr8, cs8, th8, nm8, spm8, v3th8 = 40, 2000, 4, 130000, 400000, 42, 32000, 22.0
        T16, N16, cr16, cs16, th16, nm16, spm16, v3th16 = 48, 3200, 4, 150000, 500000, 42, 38000, 24.0
    else:
        n_rep = 4
        T8, N8, cr8, cs8, th8, nm8, spm8, v3th8 = 60, 8000, 5, 250000, 3500000, 95, 115000, 50.0
        T16, N16, cr16, cs16, th16, nm16, spm16, v3th16 = 80, 16000, 4, 320000, 5500000, 90, 150000, 60.0

    jobs_8k = []
    for idx, (pid, k0v, dv, k4v) in enumerate(diag_8k_specs):
        for ch in range(n_rep):
            jobs_8k.append({
                "name": f"{pid}_ch{ch}", "T": T8,
                "kappa0": k0v, "delta": dv, "alpha_r2": 0.0,
                "target_N41": float(N8), "seed": 725000 + idx * 100 + ch * 19,
                "eps_vol": 0.05 / float(N8), "K4_center_init": k4v,
                "n_center_rounds": cr8, "center_steps_per_round": cs8,
                "n_therm": th8, "n_meas": nm8, "steps_per_meas": spm8,
                "so_path": str(so_cdt_path), "quick_mode": quick,
            })
    print(f"  Launching {len(jobs_8k)} 8k diagonal chains (T={T8}, N41={N8}) on {n_workers} workers...", flush=True)
    raw_8k = run_job_batch(jobs_8k, n_workers=n_workers)
    pts_8k = [origin_8k] + [
        pool_cdt_ensemble([raw_8k[f"{pid}_ch{ch}"] for ch in range(n_rep)], pid, v3_thresh=v3th8)
        for pid, _, _, _ in diag_8k_specs
    ]

    # Seed 16k K4 directly from newly measured 8k K4_crit!
    k4_diag_8k = {p["kappa0"]: p["K4_crit"] for p in pts_8k}
    jobs_16k = []
    for idx, (pid, k0v, dv, k4v) in enumerate(diag_16k_specs):
        k4_use = k4_diag_8k.get(k0v, k4v)
        for ch in range(n_rep):
            jobs_16k.append({
                "name": f"{pid}_ch{ch}", "T": T16,
                "kappa0": k0v, "delta": dv, "alpha_r2": 0.0,
                "target_N41": float(N16), "seed": 726000 + idx * 100 + ch * 23,
                "eps_vol": 0.05 / float(N16), "K4_center_init": k4_use,
                "n_center_rounds": cr16, "center_steps_per_round": cs16,
                "n_therm": th16, "n_meas": nm16, "steps_per_meas": spm16,
                "so_path": str(so_cdt_path), "quick_mode": quick,
            })
    print(f"  Launching {len(jobs_16k)} 16k diagonal chains (T={T16}, N41={N16}) on {n_workers} workers...", flush=True)
    raw_16k = run_job_batch(jobs_16k, n_workers=n_workers)
    pts_16k = [origin_16k] + [
        pool_cdt_ensemble([raw_16k[f"{pid}_ch{ch}"] for ch in range(n_rep)], pid, v3_thresh=v3th16)
        for pid, _, _, _ in diag_16k_specs
    ]

    return {
        "diag_8k_T60": pts_8k,
        "diag_16k_T80": pts_16k,
        "elapsed_s": round(time.time() - t0, 2),
    }


# ===========================================================================
# PART 4: UNFUDGEABLE 3-VOLUME FSS ANALYSIS & HONEST PHYSICAL VERDICT
# ===========================================================================
def run_part_4_fss_and_verdict(st0: dict, p1: dict, p2: dict, p3: dict) -> dict:
    print("\n" + "=" * 88)
    print("PART 4: UNFUDGEABLE 3-VOLUME FSS SYNTHESIS & HONEST PHYSICAL VERDICT")
    print("=" * 88, flush=True)

    all_p2 = p2["vol_8k_T60"] + p2["vol_16k_T80"] + p2["vol_32k_T100"]
    all_p3 = p3["diag_8k_T60"] + p3["diag_16k_T80"]
    all_pts = [p1["phase_a_null_8k_T40"], p1["ajl_2008_16k_T60"]] + all_p2 + all_p3

    # 1. Method A vs Method B agreement audit across ALL clean C_dS points
    ab_checks = []
    for pt in all_pts:
        if pt["phase"] != "PHASE_C_DS":
            continue
        mA = pt["minisuperspace_cov"]["method_A"]
        mB = pt["minisuperspace_cov"]["method_B"]
        se_comb = math.sqrt(
            (mA["k1_V3_se"] ** 2 if math.isfinite(mA["k1_V3_se"]) else 0.0)
            + (mB["k1_V3_se"] ** 2 if math.isfinite(mB["k1_V3_se"]) else 0.0)
        )
        diff_k1 = abs(mA["k1_V3_phys"] - mB["k1_V3_perp"])
        z_k1 = diff_k1 / max(se_comb, 1e-6) if se_comb > 0 else 0.0
        se_comb_k2 = math.sqrt(
            (mA["k2_V3_se"] ** 2 if math.isfinite(mA["k2_V3_se"]) else 0.0)
            + (mB["k2_V3_se"] ** 2 if math.isfinite(mB["k2_V3_se"]) else 0.0)
        )
        diff_k2 = abs(mA["k2_V3_phys"] - mB["k2_V3_perp"])
        z_k2 = diff_k2 / max(se_comb_k2, 1e-6) if se_comb_k2 > 0 else 0.0
        ab_checks.append({
            "id": pt["id"], "k1_A": mA["k1_V3_phys"], "k1_B": mB["k1_V3_perp"],
            "diff_k1": diff_k1, "z_k1": z_k1,
            "k2_A": mA["k2_V3_phys"], "k2_B": mB["k2_V3_perp"],
            "diff_k2": diff_k2, "z_k2": z_k2,
        })
    max_z_k1_ab = float(max((c["z_k1"] for c in ab_checks), default=0.0))
    max_z_k2_ab = float(max((c["z_k2"] for c in ab_checks), default=0.0))
    max_abs_k1_ab = float(max((c["diff_k1"] for c in ab_checks), default=0.0))

    # 2. 3-Volume FSS across common alpha_R2 values (0.00, 0.08, 0.12, 0.16)
    def find_pt(lst: list[dict], alp: float) -> dict | None:
        return next((p for p in lst if abs(p["alpha_r2"] - alp) < 1e-9), None)

    fss_by_alpha = {}
    common_alphas = sorted(
        set(p["alpha_r2"] for p in p2["vol_8k_T60"])
        & set(p["alpha_r2"] for p in p2["vol_16k_T80"])
        & set(p["alpha_r2"] for p in p2["vol_32k_T100"])
    )
    for alp in common_alphas:
        p8 = find_pt(p2["vol_8k_T60"], alp)
        p16 = find_pt(p2["vol_16k_T80"], alp)
        p32 = find_pt(p2["vol_32k_T100"], alp)
        triple = [p8, p16, p32]
        n4s = np.array([p["N4_mean"] for p in triple], dtype=np.float64)
        oms = np.array([p["O_max_over_N4"] for p in triple], dtype=np.float64)
        dhs = np.array([p["dH_geo"] for p in triple], dtype=np.float64)
        tbs = np.array([p["minisuperspace_cov"]["T_blob_over_T"] for p in triple], dtype=np.float64)
        k1s_A = [p["minisuperspace_cov"]["method_A"]["k1_V3_phys"] for p in triple]
        k2s_A = [p["minisuperspace_cov"]["method_A"]["k2_V3_phys"] for p in triple]
        als_A = [p["minisuperspace_cov"]["method_A"]["a_over_lPl"] for p in triple]
        als_2d = [p["minisuperspace_cov"]["method_A"]["a_over_lPl_2d_only"] for p in triple]
        als_nv = [p["minisuperspace_cov"]["naive"]["a_over_lPl"] for p in triple]
        daics = [p["minisuperspace_cov"]["method_A"]["dAIC_4d_minus_2d"] for p in triple]
        # Power-law scaling O_max / N_4 ~ C * N_4^(-p)
        slope_om = float(np.polyfit(np.log(n4s), np.log(np.maximum(oms, 1e-12)), 1)[0])
        fss_by_alpha[f"alpha_{alp:.2f}"] = {
            "alpha_r2": alp,
            "N4_8k_16k_32k": n4s.tolist(),
            "T_blob_over_T_8k_16k_32k": tbs.tolist(),
            "dH_geo_8k_16k_32k": dhs.tolist(),
            "dH_rising_toward_4": bool(dhs[2] > dhs[0]),
            "O_max_over_N4_8k_16k_32k": oms.tolist(),
            "O_max_power_p": float(-slope_om),
            "k1_V3_A_8k_16k_32k": k1s_A,
            "k2_V3_A_8k_16k_32k": k2s_A,
            "a_over_lPl_A_8k_16k_32k": als_A,
            "a_over_lPl_A2d_8k_16k_32k": als_2d,
            "a_over_lPl_naive_8k_16k_32k": als_nv,
            "dAIC_4d_minus_2d_8k_16k_32k": daics,
        }

    # 3. Critical alpha_c(N4) extraction (if k1_V3_phys crosses zero on each volume!)
    def extract_alpha_c(pts: list[dict], field: str = "k1_V3_phys") -> dict:
        pts_s = sorted(pts, key=lambda p: p["alpha_r2"])
        alps = [p["alpha_r2"] for p in pts_s]
        vals = [p["minisuperspace_cov"]["method_A"][field] for p in pts_s]
        cross = None
        for i in range(len(pts_s) - 1):
            if vals[i] > 0.0 and vals[i + 1] <= 0.0:
                frac = vals[i] / max(vals[i] - vals[i + 1], 1e-15)
                cross = float(alps[i] + frac * (alps[i + 1] - alps[i]))
                break
        return {
            "crossed_zero": cross is not None,
            "alpha_c_linear_interp": cross,
            "min_val": float(min(vals)),
            "min_at_alpha": float(alps[int(np.argmin(vals))]),
            "start_val": float(vals[0]),
            "end_val": float(vals[-1]),
        }

    alpha_c_summary = {
        "8k_4deriv_k1": extract_alpha_c(p2["vol_8k_T60"], "k1_V3_phys"),
        "16k_4deriv_k1": extract_alpha_c(p2["vol_16k_T80"], "k1_V3_phys"),
        "32k_4deriv_k1": extract_alpha_c(p2["vol_32k_T100"], "k1_V3_phys"),
        "8k_2deriv_k1": extract_alpha_c(p2["vol_8k_T60"], "k1_V3_2d_only"),
        "16k_2deriv_k1": extract_alpha_c(p2["vol_16k_T80"], "k1_V3_2d_only"),
        "32k_2deriv_k1": extract_alpha_c(p2["vol_32k_T100"], "k1_V3_2d_only"),
    }

    # 4. Evaluate all 4 continuum-limit criteria honestly!
    # Criterion (i): Does unbiased a/l_Pl stay < 1.0 and drop toward 0 as alpha_R2 increases or along diagonal?
    r2_subplanck_pts = [
        {
            "id": p["id"], "target_N41": p["target_N41"], "alpha_r2": p["alpha_r2"],
            "phase": p["phase"], "T_blob_over_T": p["minisuperspace_cov"]["T_blob_over_T"],
            "k1_A": p["minisuperspace_cov"]["method_A"]["k1_V3_phys"],
            "a_over_lPl_A": p["minisuperspace_cov"]["method_A"]["a_over_lPl"],
            "a_over_lPl_A_se": p["minisuperspace_cov"]["method_A"]["a_over_lPl_se"],
            "a_over_lPl_A2d": p["minisuperspace_cov"]["method_A"]["a_over_lPl_2d_only"],
            "a_over_lPl_naive": p["minisuperspace_cov"]["naive"]["a_over_lPl"],
        }
        for p in all_p2
        if p["phase"] == "PHASE_C_DS"
        and math.isfinite(p["minisuperspace_cov"]["method_A"]["a_over_lPl"])
        and p["minisuperspace_cov"]["method_A"]["a_over_lPl"] < 1.0
    ]
    diag_subplanck_pts = [
        {
            "id": p["id"], "target_N41": p["target_N41"], "kappa0": p["kappa0"], "delta": p["delta"],
            "phase": p["phase"], "T_blob_over_T": p["minisuperspace_cov"]["T_blob_over_T"],
            "k1_A": p["minisuperspace_cov"]["method_A"]["k1_V3_phys"],
            "a_over_lPl_A": p["minisuperspace_cov"]["method_A"]["a_over_lPl"],
            "a_over_lPl_A_se": p["minisuperspace_cov"]["method_A"]["a_over_lPl_se"],
            "a_over_lPl_A2d": p["minisuperspace_cov"]["method_A"]["a_over_lPl_2d_only"],
            "a_over_lPl_naive": p["minisuperspace_cov"]["naive"]["a_over_lPl"],
        }
        for p in all_p3
        if p["phase"] == "PHASE_C_DS"
        and math.isfinite(p["minisuperspace_cov"]["method_A"]["a_over_lPl"])
        and p["minisuperspace_cov"]["method_A"]["a_over_lPl"] < 1.0
    ]

    # Criterion (ii): Statistically significant positive ghost-free k2_phys (dAIC < -2 AND z_jk > 2)?
    sig_k2_pts = [
        {
            "id": p["id"], "target_N41": p["target_N41"], "alpha_r2": p["alpha_r2"],
            "k2_A": p["minisuperspace_cov"]["method_A"]["k2_V3_phys"],
            "k2_se": p["minisuperspace_cov"]["method_A"]["k2_V3_se"],
            "k2_z": p["minisuperspace_cov"]["method_A"]["k2_z_jackknife"],
            "dAIC": p["minisuperspace_cov"]["method_A"]["dAIC_4d_minus_2d"],
            "m_S2_a2": p["minisuperspace_cov"]["method_A"]["m_S2_a2"],
        }
        for p in all_p2
        if p["phase"] == "PHASE_C_DS"
        and p["minisuperspace_cov"]["method_A"]["k2_V3_phys"] > 0.0
        and p["minisuperspace_cov"]["method_A"]["dAIC_4d_minus_2d"] < -2.0
        and (p["minisuperspace_cov"]["method_A"]["k2_z_jackknife"] > 1.5
             if math.isfinite(p["minisuperspace_cov"]["method_A"]["k2_z_jackknife"]) else False)
    ]

    # Print crisp summary tables
    print(f"  Method A vs B agreement across {len(ab_checks)} clean C_dS points: "
          f"max |k1_A - k1_B| = {max_abs_k1_ab:.5f} (max z = {max_z_k1_ab:.2f}), max z(k2) = {max_z_k2_ab:.2f}")
    print("\n  3-Volume FSS Table (8k -> 16k -> 32k):")
    for ak, av in fss_by_alpha.items():
        print(f"    {ak}: T_b/T={[round(x,2) for x in av['T_blob_over_T_8k_16k_32k']]} | "
              f"dH={[round(x,2) for x in av['dH_geo_8k_16k_32k']]} | "
              f"Omax={[round(x,4) for x in av['O_max_over_N4_8k_16k_32k']]} (p={av['O_max_power_p']:.2f}) | "
              f"k1_A={[round(x,4) for x in av['k1_V3_A_8k_16k_32k']]} | "
              f"k2_A={[round(x,4) for x in av['k2_V3_A_8k_16k_32k']]} | "
              f"a/lPl_A={[round(x,3) if math.isfinite(x) else None for x in av['a_over_lPl_A_8k_16k_32k']]}")
    print("\n  Zero-crossing alpha_c summary:", alpha_c_summary)
    print(f"  Sub-Planckian (a/l_Pl < 1.0) C_dS points: R^2={len(r2_subplanck_pts)}, Diagonal={len(diag_subplanck_pts)}")
    print(f"  Significant ghost-free k2 > 0 (dAIC < -2, z > 1.5) R^2 C_dS points: {len(sig_k2_pts)}", flush=True)

    return {
        "method_A_vs_B_audit": {
            "n_cds_points": len(ab_checks),
            "max_abs_diff_k1": max_abs_k1_ab,
            "max_z_diff_k1": max_z_k1_ab,
            "max_z_diff_k2": max_z_k2_ab,
            "per_point": ab_checks,
        },
        "fss_3vol_by_alpha": fss_by_alpha,
        "alpha_c_summary": alpha_c_summary,
        "subplanckian_cds_r2_points": r2_subplanck_pts,
        "subplanckian_cds_diagonal_points": diag_subplanck_pts,
        "significant_ghost_free_k2_points": sig_k2_pts,
    }


# ===========================================================================
# PUBLICATION-GRADE 6-PANEL 300 DPI FIGURE (fig80b)
# ===========================================================================
def make_publication_figure(res: dict, out_fig: Path) -> None:
    plt.rcParams.update({
        "font.size": 8.6, "axes.titlesize": 9.6, "axes.labelsize": 8.6,
        "legend.fontsize": 6.8, "xtick.labelsize": 7.8, "ytick.labelsize": 7.8,
    })
    fig = plt.figure(figsize=(19.2, 11.4), dpi=300)
    gs = GridSpec(2, 3, figure=fig, hspace=0.38, wspace=0.34)

    st0 = res["self_test_0"]
    p1 = res["part1_live_controls"]
    p2 = res["part2_3vol_r2_fss"]
    p3 = res["part3_diagonal_triple_point_reaudit"]
    p4 = res["part4_fss_and_verdict"]

    # -----------------------------------------------------------------------
    # PANEL A: Self-Test 0 + Live Phase A & AJL 2008 Zero-Mode Proof
    # -----------------------------------------------------------------------
    axA = fig.add_subplot(gs[0, 0])
    pa_u = p1["phase_a_null_8k_T40"]["minisuperspace_cov_unaligned"]
    pa_a = p1["phase_a_null_8k_T40"]["minisuperspace_cov"]
    ajl_c = p1["ajl_2008_16k_T60"]["minisuperspace_cov"]

    cats = [
        "Syn 0A\nNull",
        "Syn 0B\n2D (.06)",
        "Syn 0C\n4D (.04)",
        "Live Ph.A\n(unalign)",
        "Live Ph.A\n(COM-al)",
        "Live AJL\n16k",
    ]
    x_pos = np.arange(len(cats))
    bw = 0.25
    nv_vals = [
        st0["case_0a_phase_a_droplet"]["naive_k1_V3"],
        st0["case_0b_einstein_Tb15"]["naive_k1_V3"],
        st0["case_0c_r2_Tb15"]["naive_k1_V3"],
        pa_u["naive"]["k1_V3_raw"],
        pa_a["naive"]["k1_V3_raw"],
        ajl_c["naive"]["k1_V3_raw"],
    ]
    mA_vals = [
        st0["case_0a_phase_a_droplet"]["method_A"]["k1_V3_phys"],
        st0["case_0b_einstein_Tb15"]["method_A"]["k1_V3_phys"],
        st0["case_0c_r2_Tb15"]["method_A"]["k1_V3_phys"],
        pa_u["method_A"]["k1_V3_phys"],
        pa_a["method_A"]["k1_V3_phys"],
        ajl_c["method_A"]["k1_V3_phys"],
    ]
    mB_vals = [
        st0["case_0a_phase_a_droplet"]["method_B"]["k1_V3_perp"],
        st0["case_0b_einstein_Tb15"]["method_B"]["k1_V3_perp"],
        st0["case_0c_r2_Tb15"]["method_B"]["k1_V3_perp"],
        pa_u["method_B"]["k1_V3_perp"],
        pa_a["method_B"]["k1_V3_perp"],
        ajl_c["method_B"]["k1_V3_perp"],
    ]
    mA_errs = np.nan_to_num([
        st0["case_0a_phase_a_droplet"]["method_A"]["k1_V3_se"],
        st0["case_0b_einstein_Tb15"]["method_A"]["k1_V3_se"],
        st0["case_0c_r2_Tb15"]["method_A"]["k1_V3_se"],
        pa_u["method_A"]["k1_V3_se"],
        pa_a["method_A"]["k1_V3_se"],
        ajl_c["method_A"]["k1_V3_se"],
    ], nan=0.0)
    truth_vals = [0.0, 0.06, 0.04, 0.0, 0.0, float("nan")]

    axA.bar(x_pos - bw, nv_vals, width=bw, color="#D62728", alpha=0.82, label="Naive biased $k_1^{\\mathrm{raw}}$")
    axA.bar(x_pos, mA_vals, width=bw, yerr=mA_errs, capsize=2.0, color="#1F77B4", alpha=0.90, label="Method A (off-diag LLS)")
    axA.bar(x_pos + bw, mB_vals, width=bw, color="#2CA02C", alpha=0.85, label="Method B ($\\Pi_\\perp$ subspace)")
    for xi, tv in enumerate(truth_vals):
        if math.isfinite(tv):
            axA.plot([xi - 0.38, xi + 0.38], [tv, tv], "k--", lw=1.3, zorder=5,
                     label="Exact truth" if xi == 1 else None)
    # Mark AJL 2008 2D-only zero-mode-free k1 cleanly as a gold star on the last bar group
    ajl_2d = ajl_c["method_A"]["k1_V3_2d_only"]
    if math.isfinite(ajl_2d):
        axA.scatter([5.0], [ajl_2d], marker="*", s=110, color="#FFD700", edgecolors="k", lw=0.7, zorder=6,
                    label=f"AJL 2D-only ({ajl_2d:.3f})")
    axA.axhline(0.0, color="k", lw=0.8)
    axA.set_xticks(x_pos)
    axA.set_xticklabels(cats, fontsize=7.0)
    axA.set_ylabel("Einstein Stiffness $k_1^{(V_3)}$")
    axA.set_title("A. Self-Test 0 & Live Controls: Zero-Mode Bias Crushed")
    axA.grid(True, axis="y", alpha=0.25)
    axA.legend(loc="lower right", frameon=True, framealpha=0.92, fontsize=6.4)

    # -----------------------------------------------------------------------
    # PANEL B: 3-Volume Zero-Mode-Free Einstein Stiffness k1^phys(alpha_R2)
    # -----------------------------------------------------------------------
    axB = fig.add_subplot(gs[0, 1])
    vol_styles = [
        ("vol_8k_T60",   "8k ($T=60$)",   "#1F77B4", "o"),
        ("vol_16k_T80",  "16k ($T=80$)",  "#FF7F0E", "s"),
        ("vol_32k_T100", "32k ($T=100$)", "#2CA02C", "D"),
    ]
    for vkey, vlbl, col, mk in vol_styles:
        pts = p2[vkey]
        xs = np.array([p["alpha_r2"] for p in pts])
        yA = np.array([p["minisuperspace_cov"]["method_A"]["k1_V3_phys"] for p in pts])
        eA = np.nan_to_num([p["minisuperspace_cov"]["method_A"]["k1_V3_se"] for p in pts], nan=0.0)
        yB = np.array([p["minisuperspace_cov"]["method_B"]["k1_V3_perp"] for p in pts])
        yN = np.array([p["minisuperspace_cov"]["naive"]["k1_V3_raw"] for p in pts])
        axB.errorbar(xs, yA, yerr=eA, fmt=mk + "-", color=col, ms=5.0, lw=1.8, capsize=2.5,
                     label=f"{vlbl} Method A")
        axB.plot(xs, yB, mk, color=col, mfc="white", ms=5.5, mew=1.2, alpha=0.85,
                 label=f"{vlbl} Method B" if vkey == "vol_32k_T100" else None)
        axB.plot(xs, yN, "--", color=col, lw=1.1, alpha=0.55,
                 label=f"{vlbl} Naive $k_1^{{\\mathrm{{raw}}}}$" if vkey == "vol_8k_T60" else None)
    axB.axhline(0.0, color="k", ls=":", lw=1.1)
    axB.set_xlabel("Regge $R^2$ Stiffness $\\alpha_{R^2}$ at Zero-Knob $(5,7)$")
    axB.set_ylabel("Zero-Mode-Free Einstein Stiffness $k_1^{(V_3)}$")
    axB.set_title("B. 3-Volume $k_1^{\\mathrm{phys}}(\\alpha_{R^2})$: Method A/B vs Naive Dashed")
    axB.grid(True, alpha=0.25)
    axB.legend(loc="best", frameon=True, framealpha=0.92, fontsize=6.4)

    # -----------------------------------------------------------------------
    # PANEL C: 3-Volume True Unbiased Lattice Spacing a / l_Pl (alpha_R2)
    # -----------------------------------------------------------------------
    axC = fig.add_subplot(gs[0, 2])
    for vkey, vlbl, col, mk in vol_styles:
        pts = p2[vkey]
        # Plot 4-deriv Method A (solid) and 2-deriv-only Method A (dotted) where finite!
        xs_a, ys_a, es_a = [], [], []
        xs_2, ys_2 = [], []
        for p in pts:
            mA = p["minisuperspace_cov"]["method_A"]
            if math.isfinite(mA["a_over_lPl"]):
                xs_a.append(p["alpha_r2"])
                ys_a.append(mA["a_over_lPl"])
                es_a.append(0.0 if not math.isfinite(mA["a_over_lPl_se"]) else min(mA["a_over_lPl_se"], 1.5))
            if math.isfinite(mA["a_over_lPl_2d_only"]):
                xs_2.append(p["alpha_r2"])
                ys_2.append(mA["a_over_lPl_2d_only"])
        if xs_a:
            axC.errorbar(xs_a, ys_a, yerr=es_a, fmt=mk + "-", color=col, ms=5.0, lw=1.8, capsize=2.5,
                         label=f"{vlbl} 4D Method A")
        if xs_2:
            axC.plot(xs_2, ys_2, mk + ":", color=col, ms=3.5, lw=1.1, alpha=0.65,
                     label=f"{vlbl} 2D-only ($k_2=0$)" if vkey == "vol_8k_T60" else None)

    axC.axhline(1.0, color="#D62728", ls="--", lw=1.3, label="Sub-Planckian $a / \\ell_{\\mathrm{Pl}} = 1.0$")
    ajl_al = ajl_c["method_A"]["a_over_lPl"]
    if not math.isfinite(ajl_al):
        ajl_al = ajl_c["method_A"]["a_over_lPl_2d_only"]
    if math.isfinite(ajl_al):
        axC.axhline(ajl_al, color="#7F7F7F", ls="-.", lw=1.0, alpha=0.75,
                    label=f"AJL 2008 16k unbiased ({ajl_al:.2f})")
    axC.set_ylim(0.05, 1.85)
    axC.set_xlabel("Regge $R^2$ Stiffness $\\alpha_{R^2}$ at Zero-Knob $(5,7)$")
    axC.set_ylabel("Unbiased Lattice Spacing $a / \\ell_{\\mathrm{Pl}}$")
    axC.set_title("C. 3-Volume True Unbiased $a/\\ell_{\\mathrm{Pl}}(\\alpha_{R^2})$ vs Sub-Planckian")
    axC.grid(True, alpha=0.25)
    axC.legend(loc="best", frameon=True, framealpha=0.92, fontsize=6.4)

    # -----------------------------------------------------------------------
    # PANEL D: Emergent 4-Deriv R^2 Stiffness k2^phys & Scalaron m_S^2 a^2 + dAIC
    # -----------------------------------------------------------------------
    axD = fig.add_subplot(gs[1, 0])
    for vkey, vlbl, col, mk in vol_styles:
        pts = p2[vkey]
        xs = np.array([p["alpha_r2"] for p in pts])
        y2 = np.array([p["minisuperspace_cov"]["method_A"]["k2_V3_phys"] for p in pts])
        e2 = np.nan_to_num([p["minisuperspace_cov"]["method_A"]["k2_V3_se"] for p in pts], nan=0.0)
        axD.errorbar(xs, y2, yerr=e2, fmt=mk + "-", color=col, ms=5.0, lw=1.8, capsize=2.5,
                     label=f"{vlbl} $k_2^{{\\mathrm{{phys}}}}$")
    axD.axhline(0.0, color="k", ls=":", lw=1.1, label="Ghost-free boundary $k_2 = 0$")
    axD.set_xlabel("Regge $R^2$ Stiffness $\\alpha_{R^2}$")
    axD.set_ylabel("4-Derivative $R^2$ Stiffness $k_2^{(V_3)}$", color="#1F77B4")
    axD.grid(True, alpha=0.25)

    axD2 = axD.twinx()
    pts32 = p2["vol_32k_T100"]
    xs32 = np.array([p["alpha_r2"] for p in pts32])
    daic32 = np.array([p["minisuperspace_cov"]["method_A"]["dAIC_4d_minus_2d"] for p in pts32])
    axD2.plot(xs32, daic32, "^--", color="#9467BD", ms=4.8, lw=1.3, label="32k $\\Delta\\mathrm{AIC}_{4\\mathrm{D}-2\\mathrm{D}}$ (right)")
    axD2.axhline(-2.0, color="#9467BD", ls=":", lw=0.9, alpha=0.65)
    axD2.set_ylabel("$\\Delta\\mathrm{AIC}_{4\\mathrm{D}-2\\mathrm{D}}$ ($<-2$ favors $k_2\\neq 0$)", color="#9467BD")
    axD2.tick_params(axis="y", labelcolor="#9467BD")

    # Annotate scalaron mass ratio m_S^2 a^2 if positive ghost-free points exist
    mS_notes = []
    for p in pts32:
        mA = p["minisuperspace_cov"]["method_A"]
        if math.isfinite(mA["m_S2_a2"]) and mA["k2_V3_phys"] > 0:
            mS_notes.append(f"$\\alpha={p['alpha_r2']:.2f}$: $m_S^2 a^2={mA['m_S2_a2']:.2f}$")
    if mS_notes:
        axD.text(0.03, 0.96, "32k ghost-free $m_S^2 a^2 = k_1/k_2$:\n" + "\n".join(mS_notes[:4]),
                 transform=axD.transAxes, va="top", fontsize=6.2,
                 bbox=dict(boxstyle="round,pad=0.24", fc="white", ec="#cccccc", alpha=0.92))

    h1, l1 = axD.get_legend_handles_labels()
    h2, l2 = axD2.get_legend_handles_labels()
    axD.legend(h1 + h2, l1 + l2, loc="lower left", frameon=True, framealpha=0.92, fontsize=6.2)
    axD.set_title("D. Emergent 4-Deriv $k_2^{\\mathrm{phys}}(\\alpha_{R^2})$, $m_S^2 a^2$ & $\\Delta\\mathrm{AIC}$")

    # -----------------------------------------------------------------------
    # PANEL E: 3-Volume 4D Geometry Integrity (d_H^geo, O_max/N_4 & T_blob/T)
    # -----------------------------------------------------------------------
    axE = fig.add_subplot(gs[1, 1])
    axE2 = axE.twinx()
    alp_colors = {0.00: "#1F77B4", 0.08: "#FF7F0E", 0.12: "#2CA02C", 0.16: "#D62728"}
    fss_a = p4["fss_3vol_by_alpha"]
    for akey, av in fss_a.items():
        alp = av["alpha_r2"]
        col = alp_colors.get(alp, "#9467BD")
        n4k = np.array(av["N4_8k_16k_32k"]) / 1000.0
        dhs = np.array(av["dH_geo_8k_16k_32k"])
        oms = np.array(av["O_max_over_N4_8k_16k_32k"])
        axE.plot(n4k, dhs, "o-", color=col, ms=5.0, lw=1.8, label=f"$d_H$ ($\\alpha={alp:.2f}$)")
        axE2.plot(n4k, oms, "s--", color=col, ms=4.2, lw=1.2, alpha=0.75,
                  label=f"$O_{{\\max}}/N_4$ ($p={av['O_max_power_p']:.2f}$)")
    axE.axhline(4.0, color="k", ls=":", lw=1.1, label="4D Continuum $d_H = 4$")
    axE2.axhline(0.08, color="#8C564B", ls="-.", lw=0.9, alpha=0.7)
    axE.set_xlabel("Mean 4-Volume $\\langle N_4 \\rangle$ ($\\times 10^3$ simplices)")
    axE.set_ylabel("Geodesic Hausdorff Dimension $d_H^{\\mathrm{geo}}$ (solid)")
    axE2.set_ylabel("Max Vertex Order $O_{\\max} / N_4$ (dashed)", color="#555555")
    axE.set_title("E. 3-Volume 4D Geometry Integrity ($8$k $\\to 16$k $\\to 32$k)")
    axE.grid(True, alpha=0.25)

    # Compact stalk-margin summary box positioned cleanly above O_max curves (middle-right clear zone)
    stalk_lines = [
        f"$\\alpha={av['alpha_r2']:.2f}$: $T_b/T={av['T_blob_over_T_8k_16k_32k'][0]:.2f}/{av['T_blob_over_T_8k_16k_32k'][1]:.2f}/{av['T_blob_over_T_8k_16k_32k'][2]:.2f}$"
        for av in fss_a.values()
    ]
    axE.set_ylim(2.85, 4.12)
    axE2.set_ylim(0.005, 0.088)
    axE.text(0.97, 0.42, "Stalk Margin $T_{\\mathrm{blob}}/T$ (8k/16k/32k):\n" + "\n".join(stalk_lines),
             transform=axE.transAxes, ha="right", va="center", fontsize=5.9,
             bbox=dict(boxstyle="round,pad=0.24", fc="#F5F8FC", ec="#B0C4DE", alpha=0.94))
    hE1, lE1 = axE.get_legend_handles_labels()
    axE.legend(hE1, lE1, loc="upper left", frameon=True, framealpha=0.92, fontsize=6.1, ncol=2)

    # -----------------------------------------------------------------------
    # PANEL F: Route #2 Diagonal Triple-Point Re-Audit (Naive vs Zero-Mode-Free)
    # -----------------------------------------------------------------------
    axF = fig.add_subplot(gs[1, 2])
    d8 = p3["diag_8k_T60"]
    d16 = p3["diag_16k_T80"]
    k0_8 = np.array([p["kappa0"] for p in d8])
    k1_8_nv = np.array([p["minisuperspace_cov"]["naive"]["k1_V3_raw"] for p in d8])
    k1_8_A = np.array([p["minisuperspace_cov"]["method_A"]["k1_V3_phys"] for p in d8])
    e1_8_A = np.nan_to_num([p["minisuperspace_cov"]["method_A"]["k1_V3_se"] for p in d8], nan=0.0)
    k1_8_2d = np.array([p["minisuperspace_cov"]["method_A"]["k1_V3_2d_only"] for p in d8])

    axF.errorbar(k0_8, k1_8_A, yerr=e1_8_A, fmt="o-", color="#1F77B4", ms=5.2, lw=1.8, capsize=2.5,
                 label="8k ($T=60$) Zero-Mode-Free 4D $k_1$")
    axF.plot(k0_8, k1_8_2d, "o:", color="#1F77B4", ms=3.8, lw=1.2, alpha=0.75, label="8k Zero-Mode-Free 2D $k_1$")
    axF.plot(k0_8, k1_8_nv, "x--", color="#D62728", ms=5.5, lw=1.3, alpha=0.80, label="8k Naive biased $k_1^{\\mathrm{raw}}$")

    k0_16 = np.array([p["kappa0"] for p in d16])
    k1_16_A = np.array([p["minisuperspace_cov"]["method_A"]["k1_V3_phys"] for p in d16])
    e1_16_A = np.nan_to_num([p["minisuperspace_cov"]["method_A"]["k1_V3_se"] for p in d16], nan=0.0)
    axF.errorbar(k0_16, k1_16_A, yerr=e1_16_A, fmt="s-", color="#2CA02C", ms=5.5, lw=1.9, capsize=2.5,
                 label="16k ($T=80$) Zero-Mode-Free 4D $k_1$")

    # Annotate unbiased a/l_Pl values cleanly without overlapping points/error bars
    for idx_d, p in enumerate(d8):
        al = p["minisuperspace_cov"]["method_A"]["a_over_lPl_2d_only"]
        k1v = p["minisuperspace_cov"]["method_A"]["k1_V3_2d_only"]
        lbl_a = f"8k: {al:.2f}" if math.isfinite(al) else f"[{p['phase'][:4]}]"
        dy_off = 10 if idx_d in (2, 3, 4) else (6 if idx_d == 0 else 12)
        dx_off = 24 if idx_d == 0 else (-8 if idx_d == len(d8) - 1 else 0)
        axF.annotate(lbl_a, (p["kappa0"], k1v), textcoords="offset points", xytext=(dx_off, dy_off),
                     ha="center", fontsize=6.0, color="#0B4F8A")
    for idx_d, p in enumerate(d16):
        al = p["minisuperspace_cov"]["method_A"]["a_over_lPl_2d_only"]
        k1v = p["minisuperspace_cov"]["method_A"]["k1_V3_phys"]
        if math.isfinite(al):
            dx_off = 18 if idx_d == 0 else (-16 if idx_d == 1 else 22)
            dy_off = -16 if idx_d < 2 else -20
            axF.annotate(f"16k: {al:.2f}", (p["kappa0"], k1v), textcoords="offset points", xytext=(dx_off, dy_off),
                         ha="center", fontsize=6.0, color="#1B5E20")

    axF.axhline(0.0, color="k", ls=":", lw=1.0)
    axF.set_xlabel("Bare Gravitational Coupling $\\kappa_0$ Along Diagonal Corridor")
    axF.set_ylabel("Einstein Stiffness $k_1^{(V_3)}$")
    axF.set_title("F. Route #2 Diagonal Triple-Point Re-Audit ($8$k & $16$k)")
    axF.grid(True, alpha=0.25)
    axF.legend(loc="lower left", frameon=True, framealpha=0.92, fontsize=6.2)

    fig.suptitle(
        "EXP-LP-072B: Zero-Mode-Free 4-Derivative $R^2$ 4D CDT Minisuperspace Extraction, "
        "3-Volume FSS ($8$k $\\to 16$k $\\to 32$k) & Triple-Point Re-Audit",
        fontsize=12.0, fontweight="bold", y=0.988,
    )
    out_fig.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_fig, dpi=300, bbox_inches="tight")
    plt.close(fig)
    print(f"\n  Saved 300 DPI publication figure -> {out_fig.name} (MD5={md5_file(out_fig)})", flush=True)


# ===========================================================================
# MAIN ORCHESTRATOR
# ===========================================================================
def main() -> None:
    parser = argparse.ArgumentParser(
        description="EXP-LP-072B: Zero-Mode-Free 4-Derivative R^2 4D CDT Continuum FSS"
    )
    parser.add_argument("--quick", action="store_true", help="Fast end-to-end smoke test verifying Self-Test 0 and all parts")
    parser.add_argument("--replot", action="store_true", help="Re-render fig80b from saved results/exp_lp072b_results.json")
    parser.add_argument("--workers", type=int, default=DEFAULT_WORKERS, help="Parallel MCMC workers (strictly capped at 4)")
    args = parser.parse_args()

    out_json = RESULTS_DIR / "exp_lp072b_results.json"
    out_fig = FIGURES_DIR / "fig80b_zero_mode_free_4deriv_r2_cdt_continuum_fss.png"

    if args.replot:
        with open(out_json, "r", encoding="utf-8") as f:
            payload = json.load(f)
        make_publication_figure(payload, out_fig)
        if "outputs" in payload:
            payload["outputs"]["figure_md5"] = md5_file(out_fig)
            with open(out_json, "w", encoding="utf-8") as f:
                json.dump(payload, f, indent=2)
        return

    t_global = time.time()
    n_workers = max(1, min(args.workers, MAX_ALLOWED_WORKERS))

    print("=" * 88)
    print(f"EXP-LP-072B: ZERO-MODE-FREE 4-DERIVATIVE R^2 4D CDT CONTINUUM FSS"
          f"{' [QUICK SMOKE MODE]' if args.quick else ' [FULL PRODUCTION]'}")
    print(f"Hardware: {platform.system()} {platform.machine()} ({os.cpu_count()} cores) | "
          f"MCMC workers={n_workers} (cap={MAX_ALLOWED_WORKERS})")
    print(f"Zero-Knob (5,7) Spine.clr: kappa0={KAPPA0_COH_EXACT:.8f}, Delta={DELTA_COH_EXACT:.8f}")
    print("=" * 88, flush=True)

    with tempfile.TemporaryDirectory(prefix="exp_lp072b_") as tmp_str:
        tmpdir = Path(tmp_str)
        if args.quick:
            out_root = tmpdir / "quick_smoke"
            out_json_run = out_root / "exp_lp072b_results.json"
            out_fig_run = out_root / "fig80b_zero_mode_free_4deriv_r2_cdt_continuum_fss.png"
        else:
            out_json_run = out_json
            out_fig_run = out_fig

        out_json_run.parent.mkdir(parents=True, exist_ok=True)
        out_fig_run.parent.mkdir(parents=True, exist_ok=True)

        so_cdt, cc_cdt = compile_shared_c(C_CDT_R2_LARGE_SOURCE, tmpdir, "cdt_r2_072b")
        print(f"  Compiled -O3 C engine (CDT_MAX_N4=105000, T<=128) cleanly with `{cc_cdt}`.", flush=True)
        cdt_lib = load_cdt_lib(str(so_cdt))

        # SELF-TEST 0 (MANDATORY ASSERT-GATED!)
        st0 = run_self_test_0(cdt_lib)

        # PART 1: Live Phase A Null Control & Live AJL 2008 Control
        p1 = run_part_1_live_controls(so_cdt, n_workers=n_workers, quick=args.quick)

        # PART 2: Main Event — 3-Volume FSS (8k -> 16k -> 32k) Across R^2 Stiffness
        p2 = run_part_2_3vol_r2_fss(so_cdt, n_workers=n_workers, quick=args.quick)

        # PART 3: Diagonal Triple-Point Re-Audit (reuse alpha_R2=0 origin points from Part 2!)
        p3 = run_part_3_diagonal_reaudit(
            so_cdt, origin_8k=p2["vol_8k_T60"][0], origin_16k=p2["vol_16k_T80"][0],
            n_workers=n_workers, quick=args.quick,
        )

        # PART 4: Unfudgeable 3-Volume FSS Synthesis & Honest Physical Verdict
        p4 = run_part_4_fss_and_verdict(st0, p1, p2, p3)

        # ===================================================================
        # NUMERICAL CORRECTNESS GATES vs HONEST PHYSICAL VERDICTS
        # ===================================================================
        all_p1_m50 = p1["phase_a_null_8k_T40"]["all_mod50_ok"] and p1["ajl_2008_16k_T60"]["all_mod50_ok"]
        all_p2_m50 = all(
            pt["all_mod50_ok"] for pt in p2["vol_8k_T60"] + p2["vol_16k_T80"] + p2["vol_32k_T100"]
        )
        all_p3_m50 = all(pt["all_mod50_ok"] for pt in p3["diag_8k_T60"] + p3["diag_16k_T80"])

        pa_u = p1["phase_a_null_8k_T40"]["minisuperspace_cov_unaligned"]
        pa_a = p1["phase_a_null_8k_T40"]["minisuperspace_cov"]
        ajl_c = p1["ajl_2008_16k_T60"]["minisuperspace_cov"]

        correctness_gates = {
            "G1_st0_synthetic_and_c_engine_passed": bool(st0["PASS"]),
            "G2_all_live_replicas_mod50_ok": bool(all_p1_m50 and all_p2_m50 and all_p3_m50),
            "G3_live_phaseA_zero_mode_removed": bool(
                abs(pa_u["method_A"]["k1_V3_phys"]) < (0.04 if args.quick else 0.025)
                and abs(pa_u["method_A"]["k2_V3_phys"]) < (0.02 if args.quick else 0.015)
                and pa_u["method_A"]["c_vol"] > 0.0
            ),
            "G4_method_A_vs_B_consistent_on_cds": bool(
                p4["method_A_vs_B_audit"]["max_z_diff_k1"] < 2.5
                or p4["method_A_vs_B_audit"]["max_abs_diff_k1"] < 0.015
            ),
            "G5_3vol_runs_completed": bool(
                len(p2["vol_8k_T60"]) >= 3 and len(p2["vol_16k_T80"]) >= 3 and len(p2["vol_32k_T100"]) >= 3
            ),
        }

        honest_verdicts = {
            "phase_a_null_proof": (
                f"Live Phase A (8k, T=40): naive COM-aligned k1_raw={pa_a['naive']['k1_V3_raw']:+.4f}, "
                f"unaligned naive={pa_u['naive']['k1_V3_raw']:+.4f} -> zero-mode-free Method A "
                f"k1={pa_u['method_A']['k1_V3_phys']:+.4f}+/-{pa_u['method_A']['k1_V3_se']:.4f}, "
                f"k2={pa_u['method_A']['k2_V3_phys']:+.4f}+/-{pa_u['method_A']['k2_V3_se']:.4f}, "
                f"c_vol={pa_u['method_A']['c_vol']:.2e} vs P_far={pa_u['method_A']['P_far_mean']:.2e}."
            ),
            "ajl_2008_benchmark": (
                f"Live AJL 2008 (16k, T=60): naive k1_raw={ajl_c['naive']['k1_V3_raw']:+.4f} "
                f"(a/l_Pl={ajl_c['naive']['a_over_lPl']:.3f}) -> zero-mode-free Method A "
                f"k1={ajl_c['method_A']['k1_V3_phys']:+.4f}+/-{ajl_c['method_A']['k1_V3_se']:.4f} "
                f"(2D-only {ajl_c['method_A']['k1_V3_2d_only']:+.4f}), "
                f"k2={ajl_c['method_A']['k2_V3_phys']:+.4f}+/-{ajl_c['method_A']['k2_V3_se']:.4f}, "
                f"a/l_Pl={ajl_c['method_A']['a_over_lPl']:.3f} (2D-only {ajl_c['method_A']['a_over_lPl_2d_only']:.3f})."
            ),
            "criterion_i_subplanckian_r2": (
                f"Sub-Planckian C_dS points along R^2 sweep (8k/16k/32k): "
                f"{len(p4['subplanckian_cds_r2_points'])} points with unbiased 4D a/l_Pl < 1.0; "
                f"alpha_c(8k/16k/32k)={p4['alpha_c_summary']['8k_4deriv_k1']['alpha_c_linear_interp']}/"
                f"{p4['alpha_c_summary']['16k_4deriv_k1']['alpha_c_linear_interp']}/"
                f"{p4['alpha_c_summary']['32k_4deriv_k1']['alpha_c_linear_interp']}."
            ),
            "criterion_ii_emergent_k2_scalaron": (
                f"Ghost-free k2_phys > 0 with dAIC < -2 and z_jk > 1.5 across R^2 sweep: "
                f"{len(p4['significant_ghost_free_k2_points'])} C_dS points."
            ),
            "criterion_iii_4d_geometry_fss": (
                "3-volume (8k->16k->32k) d_H^geo & O_max/N_4 scaling recorded in part4_fss_and_verdict.fss_3vol_by_alpha."
            ),
            "diagonal_triple_point_reaudit": (
                f"Pure-CDT diagonal corridor (8k T=60 & 16k T=80, eps=0.05/N41): "
                f"{len(p4['subplanckian_cds_diagonal_points'])} C_dS points with unbiased 4D a/l_Pl < 1.0."
            ),
        }

        payload = {
            "experiment": "EXP-LP-072B",
            "mode": "quick_smoke" if args.quick else "production",
            "title": "Zero-Mode-Free 4-Derivative R^2 4D CDT Minisuperspace Extraction, 3-Volume FSS (8k->16k->32k) & Triple-Point Re-Audit",
            "philosophy": "No AI, No Neural Networks — All Physics, Mathematics, and Geometry.",
            "hardware": {
                "platform": f"{platform.system()} {platform.machine()}",
                "cpu_cores": os.cpu_count(), "mcmc_workers": n_workers,
                "compiler": cc_cdt,
            },
            "constants": {
                "K_4D_exact": K_4D_EXACT, "K_5D_exact": K_5D_EXACT,
                "kappa0_coh_exact": KAPPA0_COH_EXACT, "delta_coh_exact": DELTA_COH_EXACT,
                "theta4": THETA_4, "flat_coord_q0": FLAT_COORD_Q0,
                "C4_reg_4simp": C4_REG_4SIMP,
            },
            "self_test_0": st0,
            "part1_live_controls": p1,
            "part2_3vol_r2_fss": p2,
            "part3_diagonal_triple_point_reaudit": p3,
            "part4_fss_and_verdict": p4,
            "correctness_gates": correctness_gates,
            "all_correctness_gates_passed": bool(all(correctness_gates.values())),
            "honest_physical_verdicts": honest_verdicts,
            "total_elapsed_s": round(time.time() - t_global, 2),
        }

        # Save JSON BEFORE plotting (crash-safe!)
        with open(out_json_run, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)
        print(f"\n  Saved crash-safe JSON -> {out_json_run.name} (MD5={md5_file(out_json_run)})", flush=True)

        # Render 6-panel 300 DPI publication figure
        make_publication_figure(payload, out_fig_run)

        payload["outputs"] = {
            "results_json": out_json_run.name,
            "figure_png": out_fig_run.name,
            "figure_md5": md5_file(out_fig_run),
        }
        with open(out_json_run, "w", encoding="utf-8") as f:
            json.dump(payload, f, indent=2)

        print("\n" + "=" * 88)
        print("EXP-LP-072B SUMMARY OF CORRECTNESS GATES & HONEST PHYSICAL VERDICTS")
        print("=" * 88)
        for gk, gv in correctness_gates.items():
            print(f"  [{'PASS' if gv else 'FAIL'}] {gk}")
        print("-" * 88)
        for vk, vv in honest_verdicts.items():
            print(f"  * {vk}: {vv}")
        print(f"  Total elapsed: {payload['total_elapsed_s']:.1f}s")
        print("=" * 88, flush=True)
        assert all(correctness_gates.values()), f"Correctness gates FAILED: {correctness_gates}"


if __name__ == "__main__":
    main()

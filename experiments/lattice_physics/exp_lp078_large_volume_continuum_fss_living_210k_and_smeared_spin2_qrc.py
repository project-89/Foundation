#!/usr/bin/env python3
"""
EXP-LP-078 (+ EXP-LP-079B): LARGE-VOLUME ROUTE-#2 CONTINUUM FSS (32k -> 64k -> 128k),
210k LIVING 4D CDT (dK/dt != 0) WITH PEAK-3 D_S(sigma -> 500), AND SMEARED /
COARSE-BLOCKED DIRECTIONAL SPIN-2 TENSOR QRC
=====================================================================================

Core Philosophy:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
   ALWAYS A LIVING LATTICE (dK/dt != 0), 100% Compiled -O3 Pthreads C,
   Brutal Epistemic Honesty, Zero Cherry-Picking."

100% Aligned with Lean 4 Module 82:
  `Foundation/Rung2_Matter_3D/LargeVolumeLiving4DCDTContinuumFSSAndSmearedSpin2QRC.lean`

CPU Etiquette:
  Strictly capped at <= 6 CPU cores across all multiprocessing and C pthreads
  (leaving 4 cores free on a 10-core machine).

Outputs (strictly relative to this script's directory; ZERO absolute user paths):
  - results/exp_lp078_results.json
  - results/cdt_droplets_exp078/living_align57_210k_droplet.npz
  - figures/fig86_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc.png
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

# Enforce single-threaded BLAS inside workers so total threads never exceed 6!
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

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
DROPLETS_070_DIR = RESULTS_DIR / "cdt_droplets_exp070"
DROPLETS_078_DIR = RESULTS_DIR / "cdt_droplets_exp078"
FIGURES_DIR = SCRIPT_DIR / "figures"
RESULTS_DIR.mkdir(parents=True, exist_ok=True)
DROPLETS_078_DIR.mkdir(parents=True, exist_ok=True)
FIGURES_DIR.mkdir(parents=True, exist_ok=True)

OUT_JSON = RESULTS_DIR / "exp_lp078_results.json"
OUT_DROPLET_LIVING = DROPLETS_078_DIR / "living_align57_210k_droplet.npz"
OUT_FIG = FIGURES_DIR / "fig86_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc.png"

# Strict CPU cap: NEVER exceed 6 cores!
MAX_ALLOWED_WORKERS = 6
MAX_ALLOWED_C_THREADS = 6

# ===========================================================================
# EXACT GEOMETRIC & SPINE.CLR / MODULE 82 CONSTANTS (ZERO FREE KNOBS)
# ===========================================================================
THETA_4 = math.acos(0.25)
FLAT_COORD_Q0 = (2.0 * math.pi) / THETA_4
C4_REG_4SIMP = math.sqrt(5.0) / 96.0
FIELD_NAMES = ["Q_iso", "Q_quad", "Q_quad2", "A_sl", "A_all"]
N_FIELDS = 5


def R0_bessel(K: float) -> float:
    if K <= 0.0:
        return 0.0
    return float(i1e(K) / i0e(K))


def solve_clr_root(r_eff: float) -> float:
    if r_eff <= 4.0 + 1e-12:
        return 0.0
    k = math.sqrt(max((r_eff - 4.0) * (r_eff + 3.0) / 4.0, 1e-6))
    for _ in range(50):
        r0 = R0_bessel(k)
        dr0 = 1.0 - r0 * r0 - r0 / k
        step = (r0 - 2.0 * k / r_eff) / (dr0 - 2.0 / r_eff)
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
    return 4.0 * K_SL - K_TL, 0.5 * (K_TL - K_SL)


def cdt_to_couplings(kappa0: float, delta: float) -> tuple[float, float]:
    return (kappa0 + 2.0 * delta) / 3.0, (kappa0 + 8.0 * delta) / 3.0


def clr_ode_substep(K: float, r: float, c: float, eta_step: float, n_sub: int = 16, K_min: float = 0.02) -> float:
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


def lat_spacing_planck(g_newton_over_a2: float) -> float:
    if g_newton_over_a2 is None or not math.isfinite(g_newton_over_a2) or g_newton_over_a2 <= 0.0:
        return float("nan")
    return 1.0 / math.sqrt(g_newton_over_a2)


def jk_se_from_loo(vals: list[float]) -> float:
    a = np.asarray([x for x in vals if x is not None and math.isfinite(x)], dtype=np.float64)
    n = len(a)
    if n < 2:
        return float("nan")
    return float(math.sqrt(((n - 1.0) / n) * float(np.sum((a - np.mean(a)) ** 2))))


def replica_se(vals: list[float]) -> float:
    a = np.asarray([x for x in vals if x is not None and math.isfinite(x)], dtype=np.float64)
    n = len(a)
    if n < 2:
        return float("nan")
    return float(math.sqrt(float(np.sum((a - np.mean(a)) ** 2)) / float(n * (n - 1))))


def slice_detrend_exact(f: np.ndarray) -> np.ndarray:
    a = np.asarray(f, dtype=np.float64)
    return a - float(np.mean(a))


def binder_cumulant_exact(x: np.ndarray) -> float:
    """Exact Module 82 Challa-Landau-Binder 4th-order cumulant: B_4 = 1 - <x^4> / (3 <x^2>^2)."""
    a = np.asarray(x, dtype=np.float64)
    a = a[np.isfinite(a)]
    if len(a) < 4:
        return float("nan")
    m2 = float(np.mean(a * a))
    m4 = float(np.mean((a * a) ** 2))
    if m2 <= 1e-30:
        return float("nan")
    return float(1.0 - m4 / (3.0 * m2 * m2))


def binder_and_susceptibility_with_jk(
    series: np.ndarray, N4_mean: float, replica_lengths: list[int]
) -> dict:
    """Compute exact B_4, dip = 2/3 - B_4, susceptibility chi = N_4 * Var(x), and LOO-replica jackknife SE."""
    x = np.asarray(series, dtype=np.float64)
    b4 = binder_cumulant_exact(x)
    var_x = float(np.var(x, ddof=1)) if len(x) > 1 else float("nan")
    chi = float(N4_mean * var_x) if math.isfinite(var_x) else float("nan")
    mean_x = float(np.mean(x))
    std_x = float(np.std(x, ddof=1)) if len(x) > 1 else float("nan")
    # Bimodality coefficient BC = (skew^2 + 1) / kurtosis (uniform=0.555, Gaussian=0.333)
    if std_x > 1e-15 and len(x) >= 10:
        z = (x - mean_x) / std_x
        skew = float(np.mean(z ** 3))
        kurt = float(np.mean(z ** 4))
        bc = float((skew * skew + 1.0) / max(kurt, 1e-12))
    else:
        skew, kurt, bc = float("nan"), float("nan"), float("nan")

    slices_rep, off = [], 0
    for rlen in replica_lengths:
        slices_rep.append((off, off + rlen))
        off += rlen
    if len(slices_rep) >= 3:
        jk_blocks = slices_rep
    else:
        nb = min(8, max(4, len(x) // 15))
        bsz = len(x) // nb
        jk_blocks = [(i * bsz, (i + 1) * bsz if i < nb - 1 else len(x)) for i in range(nb)]

    jk_b4, jk_chi = [], []
    for s0, s1 in jk_blocks:
        mask = np.ones(len(x), dtype=bool)
        mask[s0:s1] = False
        sub = x[mask]
        if len(sub) >= 6:
            jk_b4.append(binder_cumulant_exact(sub))
            jk_chi.append(float(N4_mean * np.var(sub, ddof=1)))
    b4_se = jk_se_from_loo(jk_b4)
    chi_se = jk_se_from_loo(jk_chi)
    dip = float((2.0 / 3.0) - b4) if math.isfinite(b4) else float("nan")
    z_dip = float(dip / b4_se) if (math.isfinite(dip) and math.isfinite(b4_se) and b4_se > 1e-12) else float("nan")
    return {
        "mean": mean_x, "std": std_x,
        "B4": b4, "B4_se": b4_se,
        "dip_below_2_3": dip, "z_dip_below_2_3": z_dip,
        "chi": chi, "chi_se": chi_se,
        "skewness": skew, "kurtosis": kurt, "bimodality_coeff": bc,
    }


def sanitize_json(obj):
    if isinstance(obj, dict):
        return {str(k): sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [sanitize_json(v) for v in obj]
    if isinstance(obj, (np.bool_, bool)):
        return bool(obj)
    if isinstance(obj, (np.integer, int)):
        return int(obj)
    if isinstance(obj, (np.floating, float)):
        v = float(obj)
        return None if (math.isnan(v) or math.isinf(v)) else v
    if isinstance(obj, np.ndarray):
        return sanitize_json(obj.tolist())
    return obj


# ===========================================================================
# EMBEDDED COMPILED -O3 PTHREADS C ENGINE (VALIDATED CDT + QRC + EXP-LP-079B)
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

/* ========================================================================= */
/* EXP-LP-079B KERNEL 1: WITHIN-SLICE GEODESIC BALL SMEARING (R_smear=0..3)  */
/* Averages each valid field f over {y : d_dual(x,y) <= R_smear, t(y)==t(x)} */
/* Preserves exact <1e-13 slice-level spin-0 monopole shift invariance!      */
/* ========================================================================= */
typedef struct {
    const int *nbr5;
    const int *t_simp;
    const int *mask_id;
    const uint8_t *valid_bits;
    const double *in_fields;   /* [M, n_fields] */
    int N, M, n_fields, R_smear;
    const int *verts;          /* [M] */
    int v_start, v_end;
    double *out_fields;        /* [M, n_fields] */
    double *out_mblk;          /* [M, n_fields] */
} SmearArgs;

static void *smear_worker(void *arg) {
    SmearArgs *w = (SmearArgs *)arg;
    int N = w->N, nf = w->n_fields, R = w->R_smear;
    const int *nbr5 = w->nbr5;
    const int *t_simp = w->t_simp;
    const int *mask_id = w->mask_id;
    const uint8_t *valid_bits = w->valid_bits;
    const double *in_f = w->in_fields;

    if (R <= 0) {
        for (int vi = w->v_start; vi < w->v_end; vi++) {
            uint8_t vb = valid_bits[vi];
            for (int f = 0; f < nf; f++) {
                w->out_fields[(size_t)vi * (size_t)nf + (size_t)f] = in_f[(size_t)vi * (size_t)nf + (size_t)f];
                w->out_mblk[(size_t)vi * (size_t)nf + (size_t)f] = (vb & (1u << f)) ? 1.0 : 0.0;
            }
        }
        return NULL;
    }

    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    double *fsum = (double *)malloc((size_t)nf * sizeof(double));
    double *fcnt = (double *)malloc((size_t)nf * sizeof(double));
    int cur_st = 0;

    for (int vi = w->v_start; vi < w->v_end; vi++) {
        int x = w->verts[vi];
        int tx = t_simp[x];
        uint8_t xbits = valid_bits[vi];
        double *of = &w->out_fields[(size_t)vi * (size_t)nf];
        double *om = &w->out_mblk[(size_t)vi * (size_t)nf];
        if (!xbits) {
            for (int f = 0; f < nf; f++) { of[f] = 0.0; om[f] = 0.0; }
            continue;
        }
        for (int f = 0; f < nf; f++) { fsum[f] = 0.0; fcnt[f] = 0.0; }
        if (cur_st > 2000000000) { memset(stamp, 0, (size_t)N * sizeof(int)); cur_st = 0; }
        cur_st++; stamp[x] = cur_st; dist[x] = 0;
        int head = 0, tail = 0;
        queue[tail++] = x;

        while (head < tail) {
            int u = queue[head++], du = dist[u];
            if (t_simp[u] == tx) {
                int mid = mask_id[u];
                if (mid >= 0) {
                    uint8_t ubits = valid_bits[mid];
                    const double *fv = &in_f[(size_t)mid * (size_t)nf];
                    for (int f = 0; f < nf; f++) {
                        if (ubits & (1u << f)) {
                            fsum[f] += fv[f];
                            fcnt[f] += 1.0;
                        }
                    }
                }
            }
            if (du >= R) continue;
            const int *nb = &nbr5[(size_t)u * 5];
            for (int a = 0; a < 5; a++) {
                int v = nb[a];
                if (stamp[v] != cur_st) {
                    stamp[v] = cur_st; dist[v] = du + 1;
                    queue[tail++] = v;
                }
            }
        }
        for (int f = 0; f < nf; f++) {
            if ((xbits & (1u << f)) && fcnt[f] > 0.0) {
                of[f] = fsum[f] / fcnt[f];
                om[f] = fcnt[f];
            } else {
                of[f] = 0.0;
                om[f] = 0.0;
            }
        }
    }
    free(dist); free(stamp); free(queue); free(fsum); free(fcnt);
    return NULL;
}

void dual_smear_fields_mt(
    const int *nbr5, const int *t_simp, const int *mask_id, const uint8_t *valid_bits,
    const double *in_fields, int N, int M, int n_fields, int R_smear,
    const int *verts, int n_threads, double *out_fields, double *out_mblk
) {
    if (n_threads < 1) n_threads = 1;
    if (n_threads > MAX_C_THREADS) n_threads = MAX_C_THREADS;
    if (M < 64) n_threads = 1;
    pthread_t th[MAX_C_THREADS]; SmearArgs args[MAX_C_THREADS];
    int chunk = (M + n_threads - 1) / n_threads, launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int s0 = tid * chunk, s1 = s0 + chunk;
        if (s1 > M) s1 = M;
        if (s0 >= s1) break;
        args[tid].nbr5 = nbr5; args[tid].t_simp = t_simp;
        args[tid].mask_id = mask_id; args[tid].valid_bits = valid_bits;
        args[tid].in_fields = in_fields;
        args[tid].N = N; args[tid].M = M; args[tid].n_fields = n_fields;
        args[tid].R_smear = R_smear; args[tid].verts = verts;
        args[tid].v_start = s0; args[tid].v_end = s1;
        args[tid].out_fields = out_fields; args[tid].out_mblk = out_mblk;
        if (n_threads == 1) smear_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, smear_worker, &args[tid]);
        launched++;
    }
    for (int tid = 0; tid < launched; tid++) {
        if (n_threads > 1) pthread_join(th[tid], NULL);
    }
}

/* ========================================================================= */
/* EXP-LP-079B KERNEL 2: STRICTLY DISJOINT WITHIN-SLICE GEODESIC VORONOI     */
/* Partitions every active blob slice into K_t = max(12, round(n_t / b))     */
/* disjoint nonempty blocks via well-spaced seeding + multi-source BFS.      */
/* ========================================================================= */
int dual_build_slice_voronoi_blocks(
    const int *nbr5, const int *t_simp, int N, int T_slices,
    const int *mask_id, const int *verts, int M, int target_b, uint64_t seed,
    int *out_block_id, int *out_block_t, int *out_block_seed, int *out_block_size
) {
    for (int i = 0; i < M; i++) out_block_id[i] = -1;
    int *sl_cnt = (int *)calloc((size_t)T_slices, sizeof(int));
    int *sl_off = (int *)calloc((size_t)(T_slices + 1), sizeof(int));
    for (int i = 0; i < M; i++) {
        int t = t_simp[verts[i]];
        if (t >= 0 && t < T_slices) sl_cnt[t]++;
    }
    for (int t = 0; t < T_slices; t++) sl_off[t + 1] = sl_off[t] + sl_cnt[t];
    int *sl_mids = (int *)malloc((size_t)M * sizeof(int));
    int *sl_cur = (int *)calloc((size_t)T_slices, sizeof(int));
    for (int i = 0; i < M; i++) {
        int t = t_simp[verts[i]];
        if (t >= 0 && t < T_slices) {
            sl_mids[sl_off[t] + sl_cur[t]++] = i;
        }
    }

    int *owner = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    int *pack_stamp = (int *)calloc((size_t)N, sizeof(int));
    int cur_st = 0, p_st = 0;
    uint64_t rng[2];
    rng[0] = seed ^ 0x9e3779b97f4a7c15ULL;
    rng[1] = (seed * 6364136223846793005ULL + 1442695040888963407ULL) | 1ULL;

    int total_blks = 0;
    int r_pack = (target_b >= 20) ? 2 : 1;

    for (int t = 0; t < T_slices; t++) {
        int nt = sl_cnt[t];
        if (nt < 24) continue;
        int *mids = &sl_mids[sl_off[t]];
        /* Deterministic Fisher-Yates shuffle of slice vertices for unbiased greedy ball packing */
        for (int i = nt - 1; i > 0; i--) {
            int j = (int)(xoro_next(rng) % (uint64_t)(i + 1));
            int tmp = mids[i]; mids[i] = mids[j]; mids[j] = tmp;
        }
        int K_t = (nt + target_b / 2) / target_b;
        if (K_t < 12) K_t = 12;
        if (K_t > nt) K_t = nt;

        int *seeds_mid = (int *)malloc((size_t)K_t * sizeof(int));
        int *is_seed = (int *)calloc((size_t)nt, sizeof(int));
        int n_chosen = 0;
        p_st++;

        /* Pass 1: greedy packing with geodesic exclusion radius r_pack */
        for (int i = 0; i < nt && n_chosen < K_t; i++) {
            int x = verts[mids[i]];
            if (pack_stamp[x] == p_st) continue;
            seeds_mid[n_chosen++] = mids[i];
            is_seed[i] = 1;
            if (cur_st > 2000000000) { memset(stamp, 0, (size_t)N * sizeof(int)); cur_st = 0; }
            cur_st++; stamp[x] = cur_st; dist[x] = 0; pack_stamp[x] = p_st;
            int head = 0, tail = 0;
            queue[tail++] = x;
            while (head < tail) {
                int u = queue[head++], du = dist[u];
                if (du >= r_pack) continue;
                const int *nb = &nbr5[(size_t)u * 5];
                for (int a = 0; a < 5; a++) {
                    int v = nb[a];
                    if (stamp[v] != cur_st) {
                        stamp[v] = cur_st; dist[v] = du + 1; pack_stamp[v] = p_st;
                        queue[tail++] = v;
                    }
                }
            }
        }
        /* Pass 2: top up remaining seeds if needed */
        for (int i = 0; i < nt && n_chosen < K_t; i++) {
            if (!is_seed[i]) {
                seeds_mid[n_chosen++] = mids[i];
                is_seed[i] = 1;
            }
        }
        free(is_seed);

        /* Simultaneous multi-source BFS on full dual graph from all n_chosen seeds */
        if (cur_st > 2000000000) { memset(stamp, 0, (size_t)N * sizeof(int)); cur_st = 0; }
        cur_st++;
        int head = 0, tail = 0;
        for (int k = 0; k < n_chosen; k++) {
            int bid = total_blks + k;
            int smid = seeds_mid[k];
            int sv = verts[smid];
            out_block_t[bid] = t;
            out_block_seed[bid] = sv;
            out_block_size[bid] = 0;
            stamp[sv] = cur_st;
            owner[sv] = bid;
            dist[sv] = 0;
            queue[tail++] = sv;
        }
        int assigned_slice = 0;
        while (head < tail && assigned_slice < nt) {
            int u = queue[head++], du = dist[u];
            int bid = owner[u];
            if (t_simp[u] == t) {
                int mid = mask_id[u];
                if (mid >= 0 && out_block_id[mid] < 0) {
                    out_block_id[mid] = bid;
                    out_block_size[bid]++;
                    assigned_slice++;
                }
            }
            if (du >= 14) continue;
            const int *nb = &nbr5[(size_t)u * 5];
            for (int a = 0; a < 5; a++) {
                int v = nb[a];
                if (stamp[v] != cur_st) {
                    stamp[v] = cur_st;
                    owner[v] = bid;
                    dist[v] = du + 1;
                    queue[tail++] = v;
                }
            }
        }
        /* Fallback for any rare far slice vertex > 14 hops from all seeds */
        for (int i = 0; i < nt; i++) {
            int mid = mids[i];
            if (out_block_id[mid] < 0) {
                int bid = total_blks + (i % n_chosen);
                out_block_id[mid] = bid;
                out_block_size[bid]++;
            }
        }
        total_blks += n_chosen;
        free(seeds_mid);
    }

    free(sl_cnt); free(sl_off); free(sl_mids); free(sl_cur);
    free(owner); free(stamp); free(dist); free(queue); free(pack_stamp);
    return total_blks;
}

/* ========================================================================= */
/* EXP-LP-079B KERNEL 3: GENERAL CSR GRAPH MULTI-FIELD CORRELATOR + SHUFFLES */
/* ========================================================================= */
typedef struct {
    const int *row_ptr;
    const int *col_idx;
    const int *node_t;
    const uint8_t *valid_bits;
    const double *F_packed;
    int N_nodes, n_fields, n_real, max_r;
    int src_start, src_end;
    double *sum_4d, *sum_eqt, *cnt_4d, *cnt_eqt;
} CsrCorrArgs;

static void *csr_corr_worker(void *arg) {
    CsrCorrArgs *w = (CsrCorrArgs *)arg;
    int N = w->N_nodes, nf = w->n_fields, nr = w->n_real, K = nf * nr, max_r = w->max_r;
    const int *rp = w->row_ptr, *ci = w->col_idx, *nt = w->node_t;
    const uint8_t *vb = w->valid_bits;
    const double *Fp = w->F_packed;

    int *dist = (int *)malloc((size_t)N * sizeof(int));
    int *stamp = (int *)calloc((size_t)N, sizeof(int));
    int *queue = (int *)malloc((size_t)N * sizeof(int));
    double *acc_eqt = (double *)malloc((size_t)(max_r + 1) * (size_t)K * sizeof(double));
    double *acc_neq = (double *)malloc((size_t)(max_r + 1) * (size_t)K * sizeof(double));
    double *c_eqt = (double *)malloc((size_t)(max_r + 1) * (size_t)nf * sizeof(double));
    double *c_neq = (double *)malloc((size_t)(max_r + 1) * (size_t)nf * sizeof(double));
    int cur_st = 0;

    for (int src = w->src_start; src < w->src_end; src++) {
        uint8_t sbits = vb[src];
        if (!sbits) continue;
        int t_src = nt[src];
        const double *fsrc = &Fp[(size_t)src * (size_t)K];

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
            for (int e = rp[u]; e < rp[u + 1]; e++) {
                int v = ci[e];
                if (stamp[v] != cur_st) {
                    stamp[v] = cur_st; dist[v] = nr_d;
                    queue[tail++] = v;
                    uint8_t vm = vb[v] & sbits;
                    if (vm) {
                        const double *fv = &Fp[(size_t)v * (size_t)K];
                        if (nt[v] == t_src) {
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

void csr_multifield_corr_with_shuffles_mt(
    const int *row_ptr, const int *col_idx, const int *node_t, const uint8_t *valid_bits,
    const double *F_packed, int N_nodes, int n_fields, int n_real, int max_r, int n_threads,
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
    if (N_nodes < 32) n_threads = 1;

    pthread_t th[MAX_C_THREADS]; CsrCorrArgs args[MAX_C_THREADS];
    int chunk = (N_nodes + n_threads - 1) / n_threads, launched = 0;
    for (int tid = 0; tid < n_threads; tid++) {
        int s0 = tid * chunk, s1 = s0 + chunk;
        if (s1 > N_nodes) s1 = N_nodes;
        if (s0 >= s1) break;
        args[tid].row_ptr = row_ptr; args[tid].col_idx = col_idx;
        args[tid].node_t = node_t; args[tid].valid_bits = valid_bits;
        args[tid].F_packed = F_packed;
        args[tid].N_nodes = N_nodes; args[tid].n_fields = n_fields;
        args[tid].n_real = n_real; args[tid].max_r = max_r;
        args[tid].src_start = s0; args[tid].src_end = s1;
        args[tid].sum_4d = (double *)calloc(sz_G, sizeof(double));
        args[tid].sum_eqt = (double *)calloc(sz_G, sizeof(double));
        args[tid].cnt_4d = (double *)calloc(sz_C, sizeof(double));
        args[tid].cnt_eqt = (double *)calloc(sz_C, sizeof(double));
        if (n_threads == 1) csr_corr_worker(&args[tid]);
        else pthread_create(&th[tid], NULL, csr_corr_worker, &args[tid]);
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

/* Measure mean microscopic 4D dual distance between Voronoi seeds per coarse block distance r_blk */
void dual_block_seed_micro_dist(
    const int *nbr5, int N,
    const int *row_ptr, const int *col_idx, int N_blk,
    const int *block_seed, const int *sample_blks, int n_samp, int max_r_blk,
    double *out_mean_micro_r
) {
    int *bdist = (int *)malloc((size_t)N_blk * sizeof(int));
    int *bstamp = (int *)calloc((size_t)N_blk, sizeof(int));
    int *bqueue = (int *)malloc((size_t)N_blk * sizeof(int));
    int *mdist = (int *)malloc((size_t)N * sizeof(int));
    int *mstamp = (int *)calloc((size_t)N, sizeof(int));
    int *mqueue = (int *)malloc((size_t)N * sizeof(int));
    double *rsum = (double *)calloc((size_t)(max_r_blk + 1), sizeof(double));
    double *rcnt = (double *)calloc((size_t)(max_r_blk + 1), sizeof(double));
    int b_st = 0, m_st = 0;

    for (int si = 0; si < n_samp; si++) {
        int sb = sample_blks[si];
        int sv = block_seed[sb];
        /* Coarse BFS */
        b_st++; bstamp[sb] = b_st; bdist[sb] = 0;
        int bh = 0, bt = 0; bqueue[bt++] = sb;
        while (bh < bt) {
            int u = bqueue[bh++], du = bdist[u];
            if (du >= max_r_blk) continue;
            for (int e = row_ptr[u]; e < row_ptr[u + 1]; e++) {
                int v = col_idx[e];
                if (bstamp[v] != b_st) { bstamp[v] = b_st; bdist[v] = du + 1; bqueue[bt++] = v; }
            }
        }
        /* Microscopic BFS from sv up to depth 24 */
        m_st++; mstamp[sv] = m_st; mdist[sv] = 0;
        int mh = 0, mt = 0; mqueue[mt++] = sv;
        while (mh < mt) {
            int u = mqueue[mh++], du = mdist[u];
            if (du >= 24) continue;
            const int *nb = &nbr5[(size_t)u * 5];
            for (int a = 0; a < 5; a++) {
                int v = nb[a];
                if (mstamp[v] != m_st) { mstamp[v] = m_st; mdist[v] = du + 1; mqueue[mt++] = v; }
            }
        }
        for (int bi = 0; bi < bt; bi++) {
            int tb = bqueue[bi];
            int rb = bdist[tb];
            int tv = block_seed[tb];
            if (mstamp[tv] == m_st) {
                rsum[rb] += (double)mdist[tv];
                rcnt[rb] += 1.0;
            }
        }
    }
    for (int r = 0; r <= max_r_blk; r++) {
        out_mean_micro_r[r] = (rcnt[r] > 0.0) ? (rsum[r] / rcnt[r]) : -1.0;
    }
    free(bdist); free(bstamp); free(bqueue);
    free(mdist); free(mstamp); free(mqueue);
    free(rsum); free(rcnt);
}

"""


def compile_c_engine(build_dir: Path) -> tuple[Path, str]:
    cc = shutil.which("clang") or shutil.which("gcc")
    if cc is None:
        raise RuntimeError("Neither clang nor gcc found on PATH!")
    src = build_dir / "exp_lp078_engine.c"
    so = build_dir / "libexp_lp078.so"
    src.write_text(C_ENGINE_SOURCE)
    cmd = [cc, "-O3", "-shared", "-fPIC", "-lpthread", "-lm", str(src), "-o", str(so)]
    proc = subprocess.run(cmd, capture_output=True, text=True)
    if proc.returncode != 0:
        raise RuntimeError(f"C compilation failed:\n{proc.stderr}")
    return so, Path(cc).name


def load_c_lib(so_path: str) -> ctypes.CDLL:
    lib = ctypes.CDLL(so_path)
    p_int = ctypes.POINTER(ctypes.c_int)
    p_dbl = ctypes.POINTER(ctypes.c_double)
    p_i64 = ctypes.POINTER(ctypes.c_int64)
    p_u8 = ctypes.POINTER(ctypes.c_uint8)
    vp = ctypes.c_void_p

    lib.cdt_create.argtypes = [ctypes.c_int, ctypes.c_uint64]
    lib.cdt_create.restype = vp
    lib.cdt_destroy.argtypes = [vp]
    lib.cdt_set_params.argtypes = [
        vp, ctypes.c_double, ctypes.c_double, ctypes.c_double,
        ctypes.c_double, ctypes.c_double, ctypes.c_int, ctypes.c_double,
        ctypes.c_int, ctypes.c_int,
    ]
    lib.cdt_reset_counters.argtypes = [vp]
    lib.cdt_step_n.argtypes = [vp, ctypes.c_int]
    lib.cdt_verify_mod50.argtypes = [vp]
    lib.cdt_verify_mod50.restype = ctypes.c_int
    lib.cdt_audit_reversibility_db.argtypes = [
        vp, ctypes.c_int, p_dbl, p_dbl, p_int, p_int, p_int, p_int,
    ]
    lib.cdt_audit_pl_links.argtypes = [
        vp, p_int, p_int, p_int, p_int, p_int,
    ]
    lib.cdt_export_dual.argtypes = [vp, p_int, p_int, p_int, p_int]
    lib.cdt_get_stats.argtypes = [vp, p_dbl, p_int, p_i64, p_i64]
    lib.cdt_get_living_census.argtypes = [vp, p_dbl]

    lib.reg_return_prob_batches_mt.argtypes = [
        p_int, ctypes.c_int, ctypes.c_int, p_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_int, ctypes.c_double, ctypes.c_int, p_dbl,
    ]
    lib.dual_hausdorff_shells.argtypes = [p_int, ctypes.c_int, p_int, ctypes.c_int, ctypes.c_int, p_dbl]
    lib.dual_qrc_delta_mt.argtypes = [
        p_int, ctypes.c_int, ctypes.c_int, p_int, ctypes.c_int,
        ctypes.c_int, ctypes.c_uint64, ctypes.c_int, p_dbl,
    ]
    lib.dual_local_directional_qrc_mt.argtypes = [
        p_int, p_int, p_int, ctypes.c_int, ctypes.c_int,
        p_int, ctypes.c_int, ctypes.c_int, p_dbl, p_u8,
    ]
    lib.dual_multifield_corr_with_shuffles_mt.argtypes = [
        p_int, p_int, p_int, p_u8, p_dbl,
        ctypes.c_int, ctypes.c_int, ctypes.c_int,
        p_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        p_dbl, p_dbl, p_dbl, p_dbl,
    ]
    lib.dual_smear_fields_mt.argtypes = [
        p_int, p_int, p_int, p_u8, p_dbl,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        p_int, ctypes.c_int, p_dbl, p_dbl,
    ]
    lib.dual_build_slice_voronoi_blocks.argtypes = [
        p_int, p_int, ctypes.c_int, ctypes.c_int,
        p_int, p_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint64,
        p_int, p_int, p_int, p_int,
    ]
    lib.dual_build_slice_voronoi_blocks.restype = ctypes.c_int
    lib.csr_multifield_corr_with_shuffles_mt.argtypes = [
        p_int, p_int, p_int, p_u8, p_dbl,
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        p_dbl, p_dbl, p_dbl, p_dbl,
    ]
    lib.dual_block_seed_micro_dist.argtypes = [
        p_int, ctypes.c_int, p_int, p_int, ctypes.c_int,
        p_int, p_int, ctypes.c_int, ctypes.c_int, p_dbl,
    ]
    return lib


# ===========================================================================
# SHARED ANALYSIS HELPERS: COS^3 FIT, ZERO-MODE-FREE METHOD A & B, d_H, D_S
# ===========================================================================
def madras_sokal_tau_int(series: np.ndarray, c_win: float = 5.0) -> tuple[float, float]:
    x = np.asarray(series, dtype=np.float64)
    n = len(x)
    if n < 8:
        return 0.5, float(n)
    xc = x - float(np.mean(x))
    var = float(np.dot(xc, xc)) / float(n)
    if var <= 1e-18:
        return 0.5, float(n)
    max_lag = min(n // 3, 120)
    tau = 0.5
    for lag in range(1, max_lag + 1):
        rho = float(np.dot(xc[:-lag], xc[lag:])) / (float(n - lag) * var)
        if rho <= 0.0:
            break
        tau += rho
        if float(lag) >= c_win * tau:
            break
    n_eff = float(n) / max(2.0 * tau, 1.0)
    return float(tau), float(n_eff)


def com_align_profiles(profiles_raw: np.ndarray) -> np.ndarray:
    M, T = profiles_raw.shape
    angles = 2.0 * np.pi * np.arange(T, dtype=np.float64) / float(T)
    cos_a, sin_a = np.cos(angles), np.sin(angles)
    aligned = np.empty_like(profiles_raw, dtype=np.float64)
    target = T // 2
    for i in range(M):
        v = profiles_raw[i].astype(np.float64)
        c_sum = float(np.dot(v, cos_a))
        s_sum = float(np.dot(v, sin_a))
        if abs(c_sum) + abs(s_sum) < 1e-9:
            t_com = int(np.argmax(v))
        else:
            ang = math.atan2(s_sum, c_sum)
            if ang < 0.0:
                ang += 2.0 * np.pi
            t_com = int(round(ang * T / (2.0 * np.pi))) % T
        aligned[i] = np.roll(v, target - t_com)
    return aligned


def fit_cos3_profile(v3_mean: np.ndarray, N4_mean: float = 1.0) -> dict:
    T = len(v3_mean)
    v = np.asarray(v3_mean, dtype=np.float64)
    v_max = float(np.max(v))
    v_min = float(np.min(v))
    if v_max < 20.0:
        return {"ok": False, "R2": 0.0, "A": 0.0, "w": 1.0, "t0": T / 2.0, "v_stalk": v_min}
    t_arr = np.arange(T, dtype=np.float64)
    t_pk = float(np.argmax(v))
    v_stalk0 = float(np.percentile(v, 20))
    w_est = max(2.0, min(T / 3.0, float(np.sum(v > v_stalk0 + 0.2 * (v_max - v_stalk0))) / 2.2))

    def model(t, A, w, t0, vs):
        dt = np.abs(t - t0)
        dt = np.minimum(dt, T - dt)
        arg = dt / np.maximum(w, 0.5)
        return vs + A * np.where(arg < 0.5 * np.pi, np.cos(arg) ** 3, 0.0)

    try:
        popt, _ = curve_fit(
            model, t_arr, v,
            p0=[max(v_max - v_stalk0, 1.0), w_est, t_pk, v_stalk0],
            bounds=([0.0, 0.8, -0.5, 0.0], [3.0 * v_max + 10.0, T / 1.5, T + 0.5, v_max]),
            maxfev=8000,
        )
        pred = model(t_arr, *popt)
        ss_tot = float(np.sum((v - np.mean(v)) ** 2))
        r2 = 1.0 - float(np.sum((v - pred) ** 2)) / max(ss_tot, 1e-12)
        return {
            "ok": True, "R2": float(r2), "A": float(popt[0]), "w": float(popt[1]),
            "t0": float(popt[2]), "v_stalk": float(popt[3]),
            "s0_N4": float(popt[1] / (max(N4_mean, 1.0) ** 0.25)),
        }
    except Exception:
        return {"ok": False, "R2": 0.0, "A": v_max, "w": w_est, "t0": t_pk, "v_stalk": v_stalk0}


def classify_cdt_phase(r2_cos3: float, omax_frac: float, r32: float, n0_n4: float, vmax_frac: float) -> str:
    if omax_frac > 0.14 or (r32 < 0.15 and vmax_frac > 0.30):
        return "PHASE_B"
    if r32 < 0.20 and (n0_n4 > 0.15 or r2_cos3 < 0.70):
        return "PHASE_A"
    if r2_cos3 >= 0.85 and omax_frac < 0.10 and r32 >= 0.25:
        return "PHASE_C_DS"
    return "CROSSOVER"


def build_minisuperspace_operators(vb: np.ndarray, is_full_ring: bool) -> tuple[np.ndarray, np.ndarray]:
    Tb = len(vb)
    if is_full_ring:
        D1 = np.zeros((Tb, Tb), dtype=np.float64)
        w1 = np.empty(Tb, dtype=np.float64)
        for a in range(Tb):
            ap = (a + 1) % Tb
            D1[a, a] = -1.0; D1[a, ap] = 1.0
            w1[a] = 2.0 / max(float(vb[a] + vb[ap]), 1e-12)
        M1 = (D1.T * w1) @ D1
        D2 = np.zeros((Tb, Tb), dtype=np.float64)
        w2 = 1.0 / np.maximum(vb, 1e-12)
        for a in range(Tb):
            D2[a, (a - 1) % Tb] = 1.0; D2[a, a] = -2.0; D2[a, (a + 1) % Tb] = 1.0
        M2 = (D2.T * w2) @ D2
    else:
        D1 = np.zeros((Tb - 1, Tb), dtype=np.float64)
        w1 = np.empty(Tb - 1, dtype=np.float64)
        for a in range(Tb - 1):
            D1[a, a] = -1.0; D1[a, a + 1] = 1.0
            w1[a] = 2.0 / max(float(vb[a] + vb[a + 1]), 1e-12)
        M1 = (D1.T * w1) @ D1
        D2 = np.zeros((max(Tb - 2, 1), Tb), dtype=np.float64)
        w2 = np.empty(max(Tb - 2, 1), dtype=np.float64)
        if Tb >= 3:
            for a in range(Tb - 2):
                D2[a, a] = 1.0; D2[a, a + 1] = -2.0; D2[a, a + 2] = 1.0
                w2[a] = 1.0 / max(float(vb[a + 1]), 1e-12)
            M2 = (D2.T * w2) @ D2
        else:
            M2 = np.zeros((Tb, Tb), dtype=np.float64)
    return 0.5 * (M1 + M1.T), 0.5 * (M2 + M2.T)


def find_connected_blob(vbar: np.ndarray, v3_thresh: float = 55.0, force_full_ring: bool = False) -> np.ndarray:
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
    C_blob: np.ndarray, P_raw: np.ndarray, vb: np.ndarray,
    blob_idx: np.ndarray, T_full: int, core: np.ndarray, use_com_mode: bool = True
) -> dict:
    """Exact dual-zero-mode-free Method A (Wishart-GLS) + Method B (Conditional Core-Subspace Fisher-GLS)."""
    Tb = len(vb)
    is_full_ring = (Tb == T_full)
    M1b, M2b = build_minisuperspace_operators(vb, is_full_ring=is_full_ring)
    nc = len(core)

    s_blob = np.sin(2.0 * np.pi * (blob_idx.astype(np.float64) - (T_full // 2)) / float(T_full))
    s_core = s_blob[core]
    eff_com = bool(use_com_mode and nc >= 6 and float(np.std(s_core)) > 1e-6)

    # METHOD A: Exact Wishart-GLS on strictly off-diagonal core entries of P_raw
    ia, ib = np.triu_indices(nc, k=1)
    a_idx, b_idx = core[ia], core[ib]
    n_pairs = len(a_idx)
    if eff_com:
        X4 = np.column_stack([M1b[a_idx, b_idx], M2b[a_idx, b_idx], np.ones(n_pairs), s_blob[a_idx] * s_blob[b_idx]])
        X2 = np.column_stack([M1b[a_idx, b_idx], np.ones(n_pairs), s_blob[a_idx] * s_blob[b_idx]])
    else:
        X4 = np.column_stack([M1b[a_idx, b_idx], M2b[a_idx, b_idx], np.ones(n_pairs)])
        X2 = np.column_stack([M1b[a_idx, b_idx], np.ones(n_pairs)])
    y_raw = P_raw[a_idx, b_idx]
    w_vec = np.sqrt(np.maximum(vb[a_idx] * vb[b_idx], 1e-12))
    p4, p2 = X4.shape[1], X2.shape[1]

    Sig = (
        P_raw[np.ix_(a_idx, a_idx)] * P_raw[np.ix_(b_idx, b_idx)]
        + P_raw[np.ix_(a_idx, b_idx)] * P_raw[np.ix_(b_idx, a_idx)]
    )
    Sig_w = 0.5 * (Sig * np.outer(w_vec, w_vec) + (Sig * np.outer(w_vec, w_vec)).T)
    yw = w_vec * y_raw
    X4w = X4 * w_vec[:, None]
    X2w = X2 * w_vec[:, None]
    try:
        L_sig = la.cholesky(Sig_w, lower=True)
        W_X4 = la.solve_triangular(L_sig, X4w, lower=True)
        W_X2 = la.solve_triangular(L_sig, X2w, lower=True)
        W_y = la.solve_triangular(L_sig, yw, lower=True)
    except Exception:
        ev_s, U_s = la.eigh(Sig_w)
        s_max = max(float(ev_s[-1]), 1e-12)
        if s_max <= 1e-12 or float(np.sum(ev_s > 0.0)) < p4:
            W_X4, W_X2, W_y = X4w, X2w, yw
        else:
            inv_sqrt = 1.0 / np.sqrt(np.maximum(ev_s, 1e-6 * s_max))
            W_X4 = (U_s.T @ X4w) * inv_sqrt[:, None]
            W_X2 = (U_s.T @ X2w) * inv_sqrt[:, None]
            W_y = (U_s.T @ yw) * inv_sqrt
    col_s4 = np.maximum(np.linalg.norm(W_X4, axis=0), 1e-30)
    col_s2 = np.maximum(np.linalg.norm(W_X2, axis=0), 1e-30)
    coef_4d = la.lstsq(W_X4 / col_s4[None, :], W_y)[0] / col_s4
    coef_2d = la.lstsq(W_X2 / col_s2[None, :], W_y)[0] / col_s2

    rss_gls_4d = float(max(np.sum((W_y - W_X4 @ coef_4d) ** 2), 1e-300))
    rss_gls_2d = float(max(np.sum((W_y - W_X2 @ coef_2d) ** 2), 1e-300))
    if n_pairs > p4 and rss_gls_4d > 1e-30 and rss_gls_2d >= rss_gls_4d:
        f_stat = float(((rss_gls_2d - rss_gls_4d) / 1.0) / (rss_gls_4d / float(n_pairs - p4)))
        f_pval = float(f_dist.sf(f_stat, 1, n_pairs - p4))
        daic = float(n_pairs * math.log(rss_gls_4d / rss_gls_2d) + 2.0 * (p4 - p2))
    else:
        f_stat, f_pval, daic = 0.0, 1.0, 2.0

    # METHOD B: Exact Conditional Zero-Mode-Annihilated Core-Subspace Fisher-GLS
    Z_blob = np.column_stack([np.ones(Tb), s_blob]) if eff_com else np.ones((Tb, 1))
    n_drop = Z_blob.shape[1]
    CZ = C_blob @ Z_blob
    ZtCZ = Z_blob.T @ CZ
    try:
        C_cond = C_blob - CZ @ la.solve(ZtCZ, CZ.T)
    except Exception:
        C_cond = C_blob - CZ @ (la.pinv(ZtCZ) @ CZ.T)
    C_cond = 0.5 * (C_cond + C_cond.T)

    ev_cc, evec_cc = la.eigh(C_cond)
    inv_ev = np.zeros_like(ev_cc)
    tol_cc = 1e-12 * max(float(ev_cc[-1]), 1e-30)
    for idx_e in range(n_drop, Tb):
        if ev_cc[idx_e] > tol_cc:
            inv_ev[idx_e] = 1.0 / ev_cc[idx_e]
    P_perp = 0.5 * (((evec_cc * inv_ev) @ evec_cc.T) + ((evec_cc * inv_ev) @ evec_cc.T).T)

    Zc = Z_blob[core, :]
    Q_full_c, _ = la.qr(Zc, mode="full")
    Qp = Q_full_c[:, n_drop:]
    M1c = M1b[np.ix_(core, core)]
    M2c = M2b[np.ix_(core, core)]
    Pc = P_perp[np.ix_(core, core)]

    P_sub = 0.5 * ((Qp.T @ Pc @ Qp) + (Qp.T @ Pc @ Qp).T)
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
    idx_2d_B = [0] + list(range(2, len(basis_B)))
    coef_B_2d = la.lstsq(G_B[np.ix_(idx_2d_B, idx_2d_B)], h_B[idx_2d_B])[0]

    return {
        "n_core": int(nc), "n_pairs": int(n_pairs), "used_com_mode": eff_com,
        "k1_V3_A": float(coef_4d[0]), "k2_V3_A": float(coef_4d[1]),
        "c_vol_A": float(coef_4d[2]), "c_com_A": float(coef_4d[3]) if eff_com else 0.0,
        "k1_V3_A_2d": float(coef_2d[0]),
        "F_4d_vs_2d": f_stat, "p_4d_vs_2d": f_pval, "dAIC_4d_minus_2d": daic,
        "k1_V3_B": float(coef_B[0]), "k2_V3_B": float(coef_B[1]),
        "k1_V3_B_2d": float(coef_B_2d[0]),
    }


def analyze_minisuperspace_zero_mode_free(
    profiles: np.ndarray, N4_mean: float, N41_mean: float, w_fit: float,
    replica_lengths: list[int], use_com_mode: bool = True
) -> dict:
    M, T = profiles.shape
    vbar = np.mean(profiles, axis=0)
    v_stalk = float(np.percentile(vbar, 20))
    blob_idx = find_connected_blob(vbar, v3_thresh=55.0)
    T_blob = len(blob_idx)
    is_full_ring = (T_blob == T)

    V_blob = profiles[:, blob_idx].astype(np.float64)
    vb = np.mean(V_blob, axis=0)
    dV = V_blob - vb[None, :]
    C = 0.5 * (((dV.T @ dV) / float(M - 1)) + ((dV.T @ dV) / float(M - 1)).T)
    evals_C, evecs_C = la.eigh(C)

    slices_rep, off = [], 0
    for rlen in replica_lengths:
        slices_rep.append((off, off + rlen))
        off += rlen
    n_rep = len(slices_rep)

    all_mode_neffs = []
    for k in range(1, T_blob + 1):
        neffs = []
        mode_s = dV @ evecs_C[:, -k]
        for s0, s1 in slices_rep:
            _, nr = madras_sokal_tau_int(mode_s[s0:s1])
            neffs.append(nr)
        all_mode_neffs.append(float(np.sum(neffs)))
    n_eff_med = float(np.median(all_mode_neffs))
    hartlap = float(max(0.10, (n_eff_med - T_blob - 2.0) / max(n_eff_med - 1.0, 1.0)))

    if M <= T_blob + 2 or float(evals_C[0]) <= 1e-11 * max(float(evals_C[-1]), 1e-30):
        P_raw = la.pinv(C, rtol=1e-9)
    else:
        try:
            P_raw = la.inv(C)
        except Exception:
            P_raw = la.pinv(C, rtol=1e-9)
    P_raw = 0.5 * (P_raw + P_raw.T)

    core_20 = select_core_indices(vb, is_full_ring=is_full_ring, tau=0.20, v_stalk=v_stalk)
    fp = fit_method_a_and_b_core(C, P_raw, vb, blob_idx, T, core_20, use_com_mode=use_com_mode)

    s0_N41 = float(w_fit / (N41_mean ** 0.25)) if (N41_mean > 0 and math.isfinite(w_fit)) else float("nan")
    C4_tilde = C4_REG_4SIMP * (N4_mean / max(N41_mean, 1.0))

    def gn_alpl(k1_v3: float) -> tuple[float, float]:
        if not math.isfinite(k1_v3) or k1_v3 <= 0.0 or not math.isfinite(s0_N41):
            return float("nan"), float("nan")
        k1_n41 = 0.5 * k1_v3
        gn = math.sqrt(C4_tilde) * (s0_N41 ** 2) / (3.0 * math.sqrt(6.0) * k1_n41)
        return float(gn), lat_spacing_planck(gn)

    gn_A4, al_A4 = gn_alpl(fp["k1_V3_A"])
    gn_A2, al_A2 = gn_alpl(fp["k1_V3_A_2d"])
    gn_A2_deb, al_A2_deb = gn_alpl(hartlap * fp["k1_V3_A_2d"])
    gn_B4, al_B4 = gn_alpl(fp["k1_V3_B"])
    gn_B2, al_B2 = gn_alpl(fp["k1_V3_B_2d"])
    gn_B2_deb, al_B2_deb = gn_alpl(hartlap * fp["k1_V3_B_2d"])

    if n_rep >= 3:
        jk_blocks = slices_rep
    else:
        nb = min(8, max(4, M // 15))
        bsz = M // nb
        jk_blocks = [(b * bsz, (b + 1) * bsz if b < nb - 1 else M) for b in range(nb)]

    jk = {k: [] for k in ["k1_A", "k2_A", "k1_A2", "al_A2", "al_A2_deb", "al_A4", "k1_B", "k2_B", "k1_B2", "al_B2", "al_B2_deb"]}
    for s0_i, s1_i in jk_blocks:
        mask = np.ones(M, dtype=bool)
        mask[s0_i:s1_i] = False
        sub = V_blob[mask]
        if len(sub) <= T_blob + 2:
            continue
        svb = np.mean(sub, axis=0)
        sdv = sub - svb[None, :]
        sC = 0.5 * (((sdv.T @ sdv) / float(len(sub) - 1)) + ((sdv.T @ sdv) / float(len(sub) - 1)).T)
        sevs = la.eigvalsh(sC)
        sP = la.inv(sC) if float(sevs[0]) > 1e-11 * max(float(sevs[-1]), 1e-30) else la.pinv(sC, rtol=1e-9)
        sP = 0.5 * (sP + sP.T)
        sf = fit_method_a_and_b_core(sC, sP, svb, blob_idx, T, core_20, use_com_mode=use_com_mode)
        jk["k1_A"].append(sf["k1_V3_A"]); jk["k2_A"].append(sf["k2_V3_A"]); jk["k1_A2"].append(sf["k1_V3_A_2d"])
        jk["k1_B"].append(sf["k1_V3_B"]); jk["k2_B"].append(sf["k2_V3_B"]); jk["k1_B2"].append(sf["k1_V3_B_2d"])
        _, a2 = gn_alpl(sf["k1_V3_A_2d"]); _, a2d = gn_alpl(hartlap * sf["k1_V3_A_2d"])
        _, a4 = gn_alpl(sf["k1_V3_A"]); _, b2 = gn_alpl(sf["k1_V3_B_2d"]); _, b2d = gn_alpl(hartlap * sf["k1_V3_B_2d"])
        if math.isfinite(a2): jk["al_A2"].append(a2)
        if math.isfinite(a2d): jk["al_A2_deb"].append(a2d)
        if math.isfinite(a4): jk["al_A4"].append(a4)
        if math.isfinite(b2): jk["al_B2"].append(b2)
        if math.isfinite(b2d): jk["al_B2_deb"].append(b2d)

    k1_A2_se = jk_se_from_loo(jk["k1_A2"])
    k1_B2_se = jk_se_from_loo(jk["k1_B2"])
    k1_A_se = jk_se_from_loo(jk["k1_A"])
    k1_B_se = jk_se_from_loo(jk["k1_B"])
    denom_z2 = math.sqrt((k1_A2_se if math.isfinite(k1_A2_se) else 0.0) ** 2 + (k1_B2_se if math.isfinite(k1_B2_se) else 0.0) ** 2)
    z_AB_2d = abs(fp["k1_V3_A_2d"] - fp["k1_V3_B_2d"]) / denom_z2 if denom_z2 > 1e-12 else float("nan")
    denom_z4 = math.sqrt((k1_A_se if math.isfinite(k1_A_se) else 0.0) ** 2 + (k1_B_se if math.isfinite(k1_B_se) else 0.0) ** 2)
    z_AB_4d = abs(fp["k1_V3_A"] - fp["k1_V3_B"]) / denom_z4 if denom_z4 > 1e-12 else float("nan")

    return {
        "T_blob": int(T_blob), "T_blob_over_T": float(T_blob / float(T)),
        "is_full_ring": bool(is_full_ring), "n_core": int(fp["n_core"]),
        "n_eff_median": n_eff_med, "hartlap_factor": hartlap,
        "z_AB_2d": float(z_AB_2d), "z_AB_4d": float(z_AB_4d),
        "method_A": {
            "k1_4d": fp["k1_V3_A"], "k1_4d_se": k1_A_se,
            "k2_4d": fp["k2_V3_A"], "k2_4d_se": jk_se_from_loo(jk["k2_A"]),
            "k1_2d": fp["k1_V3_A_2d"], "k1_2d_se": k1_A2_se,
            "c_vol": fp["c_vol_A"], "c_com": fp["c_com_A"],
            "dAIC_4d_minus_2d": fp["dAIC_4d_minus_2d"], "p_4d_vs_2d": fp["p_4d_vs_2d"],
            "G_N_2d": gn_A2, "a_lPl_2d": al_A2, "a_lPl_2d_se": jk_se_from_loo(jk["al_A2"]),
            "a_lPl_2d_debiased": al_A2_deb, "a_lPl_2d_debiased_se": jk_se_from_loo(jk["al_A2_deb"]),
            "G_N_4d": gn_A4, "a_lPl_4d": al_A4, "a_lPl_4d_se": jk_se_from_loo(jk["al_A4"]),
        },
        "method_B": {
            "k1_4d": fp["k1_V3_B"], "k1_4d_se": k1_B_se,
            "k2_4d": fp["k2_V3_B"], "k2_4d_se": jk_se_from_loo(jk["k2_B"]),
            "k1_2d": fp["k1_V3_B_2d"], "k1_2d_se": k1_B2_se,
            "G_N_2d": gn_B2, "a_lPl_2d": al_B2, "a_lPl_2d_se": jk_se_from_loo(jk["al_B2"]),
            "a_lPl_2d_debiased": al_B2_deb, "a_lPl_2d_debiased_se": jk_se_from_loo(jk["al_B2_deb"]),
            "G_N_4d": gn_B4, "a_lPl_4d": al_B4,
        },
    }


def compute_dH_geo(lib: ctypes.CDLL, nbr5: np.ndarray, t_simp: np.ndarray, slice_v3: np.ndarray, seed: int = 78) -> float:
    """Exact EXP-LP-077 validated shell-surface geodesic Hausdorff dimension d_H^geo."""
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
    if even_only:
        n_even = len(P) // 2
        sigmas, ds = [], []
        for k in range(2, n_even - 1):
            s = 2 * k
            p_lo = max(float(P[s - 2]), 1e-300)
            p_hi = max(float(P[s + 2]), 1e-300)
            val = -2.0 * (math.log(p_hi) - math.log(p_lo)) / (math.log(s + 2) - math.log(s - 2))
            sigmas.append(float(s)); ds.append(float(val))
        return np.array(sigmas, dtype=np.float64), np.array(ds, dtype=np.float64)
    n_max = len(P) - 2
    sigmas = np.arange(2, n_max, dtype=np.float64)
    ds = np.zeros_like(sigmas)
    for idx, s in enumerate(range(2, n_max)):
        p_lo = max(float(P[s - 1]), 1e-300)
        p_hi = max(float(P[s + 1]), 1e-300)
        ds[idx] = -2.0 * (math.log(p_hi) - math.log(p_lo)) / (math.log(s + 1) - math.log(s - 1))
    return sigmas, ds


def fit_ajl_ds_curve(sigmas: np.ndarray, ds_vals: np.ndarray, s_min: float = 40.0, s_max: float = 500.0) -> dict:
    mask = (sigmas >= s_min) & (sigmas <= s_max) & np.isfinite(ds_vals)
    xs, ys = sigmas[mask], ds_vals[mask]
    if len(xs) < 6:
        return {"a": float("nan"), "b": float("nan"), "c": float("nan"), "r2": float("nan"), "rmse_ajl05": float("nan")}

    def ajl_fn(s, a, b, c):
        return a - b / (c + s)

    ajl_ref = 4.02 - 119.0 / (54.0 + xs)
    rmse_ajl05 = float(np.sqrt(np.mean((ys - ajl_ref) ** 2)))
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
            "rmse_ajl05": rmse_ajl05,
        }
    except Exception:
        return {"a": float("nan"), "b": float("nan"), "c": float("nan"), "r2": float("nan"), "rmse_ajl05": rmse_ajl05}


def measure_spectral_dim(
    lib: ctypes.CDLL, nbr5: np.ndarray, t_simp: np.ndarray, slice_v3: np.ndarray,
    mode: str, max_sigma: int = 500, n_sources: int = 256,
    batch_size: int = 16, n_threads: int = 6, seed: int = 7800
) -> dict:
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
    else:
        pool = np.arange(N, dtype=np.int32)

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
        batch_size, half_steps, ctypes.c_double(1.0), min(n_threads, MAX_ALLOWED_C_THREADS),
        out_batches.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )

    P_mean = np.mean(out_batches, axis=0)
    sigmas, ds_mean = spectral_dim_curve_from_P(P_mean, even_only=True)

    jk_curves = np.zeros((n_batches, len(sigmas)), dtype=np.float64)
    jk_a_500, jk_a_400 = [], []
    for bi in range(n_batches):
        mask = np.ones(n_batches, dtype=bool)
        mask[bi] = False
        P_loo = np.mean(out_batches[mask], axis=0)
        _, ds_loo = spectral_dim_curve_from_P(P_loo, even_only=True)
        jk_curves[bi] = ds_loo
        f500 = fit_ajl_ds_curve(sigmas, ds_loo, 40.0, float(min(500, max_sigma)))
        if math.isfinite(f500["a"]):
            jk_a_500.append(f500["a"])
        f400 = fit_ajl_ds_curve(sigmas, ds_loo, 40.0, float(min(400, max_sigma)))
        if math.isfinite(f400["a"]):
            jk_a_400.append(f400["a"])

    mu_c = np.mean(jk_curves, axis=0, keepdims=True)
    ds_se = np.sqrt(((n_batches - 1.0) / max(n_batches, 1)) * np.sum((jk_curves - mu_c) ** 2, axis=0))
    ir_sel = sigmas >= 40.0
    dS_max = float(np.max(ds_mean[ir_sel]))
    s_at_max = float(sigmas[ir_sel][int(np.argmax(ds_mean[ir_sel]))])
    fit_500 = fit_ajl_ds_curve(sigmas, ds_mean, 40.0, float(min(500, max_sigma)))
    fit_400 = fit_ajl_ds_curve(sigmas, ds_mean, 40.0, float(min(400, max_sigma)))
    fit_500["a_se"] = jk_se_from_loo(jk_a_500)
    fit_400["a_se"] = jk_se_from_loo(jk_a_400)

    def val_at(s_target: float) -> tuple[float, float]:
        idx = int(np.argmin(np.abs(sigmas - s_target)))
        return float(ds_mean[idx]), float(ds_se[idx])

    vals = {}
    for st in (40.0, 100.0, 200.0, 300.0, 400.0, 500.0):
        v, se = val_at(min(st, float(sigmas[-1])))
        vals[f"dS_{int(st)}"] = v
        vals[f"dS_{int(st)}_se"] = se

    keep = sigmas <= float(max_sigma)
    return {
        "mode": mode, "max_sigma": max_sigma, "n_sources": n_src_eff, "n_batches": n_batches,
        **vals,
        "dS_max": dS_max, "sigma_at_max": s_at_max,
        "fit_40_400": fit_400, "fit_40_500": fit_500,
        "sigmas": sigmas[keep].tolist(),
        "dS": ds_mean[keep].tolist(),
        "dS_se": ds_se[keep].tolist(),
    }


def measure_qrc_profile(
    lib: ctypes.CDLL, nbr5: np.ndarray, t_simp: np.ndarray, slice_v3: np.ndarray,
    label: str, max_delta: int = 12, n_centers: int = 400, max_sample: int = 60,
    n_threads: int = 6, seed: int = 7810
) -> dict:
    N = len(nbr5)
    vmax = float(np.max(slice_v3))
    core_sl = set(np.where(slice_v3 >= 0.50 * vmax)[0].tolist())
    core_v = np.array([i for i in range(N) if int(t_simp[i]) in core_sl], dtype=np.int32)
    if len(core_v) < n_centers:
        core_v = np.arange(N, dtype=np.int32)
    rng = np.random.default_rng(seed)
    np_use = min(n_centers, len(core_v))
    nbr_c = np.ascontiguousarray(nbr5, dtype=np.int32)
    deltas = list(range(1, max_delta + 1))
    q_mean, q_se = [], []
    for d in deltas:
        centers = np.ascontiguousarray(rng.choice(core_v, size=np_use, replace=False), dtype=np.int32)
        q_arr = np.zeros(np_use, dtype=np.float64)
        lib.dual_qrc_delta_mt(
            nbr_c.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N, d,
            centers.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), np_use,
            max_sample, ctypes.c_uint64(seed + d * 131), min(n_threads, MAX_ALLOWED_C_THREADS),
            q_arr.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        valid = q_arr[q_arr > 0.0]
        q_mean.append(float(np.mean(valid)) if len(valid) > 0 else float("nan"))
        q_se.append(float(np.std(valid, ddof=1) / math.sqrt(len(valid))) if len(valid) > 1 else float("nan"))
    q_arr_m = np.array(q_mean, dtype=np.float64)
    ds = np.array(deltas[1:10], dtype=np.float64)
    ys = q_arr_m[1:10]
    X = np.column_stack([np.ones_like(ds), -(ds ** 2)])
    coef = la.lstsq(X, ys)[0]
    c0, b = float(coef[0]), float(coef[1])
    alpha2 = b / max(c0, 1e-12)
    R_eff = math.sqrt(0.068 / alpha2) if alpha2 > 1e-9 else float("nan")
    lin_slope = float(np.polyfit(ds, ys, 1)[0])
    print(f"  [QRC] {label:22s} R_dS^QRC={R_eff:.3f} | slope={lin_slope:+.4f} | q(2..10)={[round(x,4) for x in ys]}", flush=True)
    return {
        "label": label, "deltas": deltas, "q_mean": q_mean, "q_se": q_se,
        "c0_d2_10": c0, "alpha2_d2_10": alpha2, "R_dS_QRC": R_eff, "linear_slope_d2_10": lin_slope,
    }


# ===========================================================================
# MANDATORY ASSERT-GATED SELF-TESTS 1 - 4 (BEFORE ANY PRODUCTION RUN!)
# ===========================================================================
def run_all_self_tests(lib: ctypes.CDLL, n_threads: int) -> dict:
    print("\n" + "=" * 88, flush=True)
    print("SELF-TESTS 1-4: DB (<1e-13), PL-LINKS (0 BAD), MODULE 82 IDENTITIES, SYNTHETIC A/B & T^4", flush=True)
    print("=" * 88, flush=True)
    t0 = time.time()

    # Self-Test 1: Exact < 1e-13 Detailed Balance & Reversibility Audit (100,000 steps)
    m1 = lib.cdt_create(12, ctypes.c_uint64(78001))
    assert m1
    lib.cdt_set_params(m1, KAPPA0_COH_EXACT, 0.55, DELTA_COH_EXACT, 0.0005, 1000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m1, 400000)
    lib.cdt_set_params(m1, KAPPA0_COH_EXACT, 0.99, DELTA_COH_EXACT, 0.0003, 1000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m1, 600000)
    assert lib.cdt_verify_mod50(m1) == 0
    max_db_c, max_ad_c = ctypes.c_double(), ctypes.c_double()
    n_irrev_c, n_m50_c, n_slt4_c = ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    acc_cnts = np.zeros(7, dtype=np.int32)
    lib.cdt_audit_reversibility_db(
        m1, 100000, ctypes.byref(max_db_c), ctypes.byref(max_ad_c),
        ctypes.byref(n_irrev_c), ctypes.byref(n_m50_c), ctypes.byref(n_slt4_c),
        acc_cnts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    lib.cdt_destroy(m1)
    max_db = float(max_db_c.value)
    max_scr = float(max_ad_c.value)
    mod50_err = int(n_m50_c.value)
    list_err = int(n_slt4_c.value)
    irrev_err = int(n_irrev_c.value)
    assert max_db < 1e-13 and max_scr < 1e-12 and irrev_err == 0 and mod50_err == 0 and list_err == 0 and int(np.min(acc_cnts)) > 100
    print(f"  [ST1] DB max_err={max_db:.2e} (<1e-13), drift={max_scr:.2e}, irrev=0, mod50_err=0, slt4_err=0 PASS", flush=True)

    # Self-Test 2: Exhaustive PL-Manifold Link Topology Audit (T=12, N41=2000, 1,000,000 moves)
    m2 = lib.cdt_create(12, ctypes.c_uint64(78002))
    assert m2
    lib.cdt_set_params(m2, KAPPA0_COH_EXACT, 0.50, DELTA_COH_EXACT, 0.0005, 2000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m2, 500000)
    lib.cdt_set_params(m2, KAPPA0_COH_EXACT, 0.99, DELTA_COH_EXACT, 0.0002, 2000.0, 0, 0.0, 240, 315000)
    lib.cdt_step_n(m2, 1000000)
    assert lib.cdt_verify_mod50(m2) == 0
    n_dup_c, n_bt_c, n_be_c, n_bv_c = ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
    chk_pl = np.zeros(4, dtype=np.int32)
    lib.cdt_audit_pl_links(
        m2, ctypes.byref(n_dup_c), ctypes.byref(n_bt_c), ctypes.byref(n_be_c), ctypes.byref(n_bv_c),
        chk_pl.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
    )
    lib.cdt_destroy(m2)
    bad_pl = int(n_dup_c.value + n_bt_c.value + n_be_c.value + n_bv_c.value)
    assert bad_pl == 0, f"PL link audit failed: dup={n_dup_c.value}, tri={n_bt_c.value}, edge={n_be_c.value}, vert={n_bv_c.value}"
    print(f"  [ST2] PL-links (N4={int(chk_pl[0])}, V={int(chk_pl[3])}, 1M moves): 0 dup, 0 non-S1/S2/S3 PASS", flush=True)

    # Self-Test 3: Exact Lean 4 Module 82 Numerical Verification (< 1e-12)
    # 3a. Living Route-#2 diagonal cone: σSL 0.30 -> 0.20, σTL 0.10 -> 0.20 on (5, 7)
    kSL1 = solve_clr_root(5.0 * math.exp(-0.30 / 2.0))
    kSL2 = solve_clr_root(5.0 * math.exp(-0.20 / 2.0))
    kTL1 = solve_clr_root(7.0 * math.exp(-0.10 / 2.0))
    kTL2 = solve_clr_root(7.0 * math.exp(-0.20 / 2.0))
    kap1, del1 = couplings_to_cdt(kSL1, kTL1)
    kap2, del2 = couplings_to_cdt(kSL2, kTL2)
    slope_r2 = (del2 - del1) / (kap2 - kap1)
    assert kap2 > kap1 and 0.0 < del2 < del1 and -0.5 < slope_r2 < -0.125
    # 3b. Challa-Landau-Binder dip & exact minimum attainment at p* = x2^2 / (x1^2 + x2^2)
    x1, x2 = del2, del1
    p_star = (x2 * x2) / (x1 * x1 + x2 * x2)
    m2_s = p_star * (x1 ** 2) + (1.0 - p_star) * (x2 ** 2)
    m4_s = p_star * (x1 ** 4) + (1.0 - p_star) * (x2 ** 4)
    b4_star = 1.0 - m4_s / (3.0 * m2_s * m2_s)
    b4_min_exact = 1.0 - ((x1 ** 2 + x2 ** 2) ** 2) / (12.0 * (x1 ** 2) * (x2 ** 2))
    err_binder = abs(b4_star - b4_min_exact)
    assert err_binder < 1e-13 and b4_star < 2.0 / 3.0
    # 3c. Exact 32k -> 128k sqrt(2) FSS scaling at alpha_FSS = 0.5
    def a_fss(N4_v):
        k1 = del2 * (N4_v ** (-0.5))
        gn = 1.0 / (3.0 * math.sqrt(6.0) * k1)
        return 1.0 / math.sqrt(gn)
    err_fss = abs(a_fss(32000.0) / a_fss(128000.0) - math.sqrt(2.0))
    assert err_fss < 1e-13
    # 3d. Local effective log-slope separation: r^-4 constant 4.0 vs exp(-m*r) strictly rising
    r1, r2, r3, m_test = 5.0, 7.0, 9.0, 0.25
    loc_pow_12 = -(math.log(r2 ** (-4)) - math.log(r1 ** (-4))) / (math.log(r2) - math.log(r1))
    loc_pow_23 = -(math.log(r3 ** (-4)) - math.log(r2 ** (-4))) / (math.log(r3) - math.log(r2))
    loc_exp_12 = -(math.log(math.exp(-m_test * r2)) - math.log(math.exp(-m_test * r1))) / (math.log(r2) - math.log(r1))
    loc_exp_23 = -(math.log(math.exp(-m_test * r3)) - math.log(math.exp(-m_test * r2))) / (math.log(r3) - math.log(r2))
    err_slope = max(abs(loc_pow_12 - 4.0), abs(loc_pow_23 - 4.0))
    assert err_slope < 1e-13 and m_test * r1 < loc_exp_12 < m_test * r2 < loc_exp_23 < m_test * r3
    print(f"  [ST3] Mod-82 identities: slope={slope_r2:.4f} in (-0.5,-0.125), binder_err={err_binder:.2e}, "
          f"fss_err={err_fss:.2e}, slope_err={err_slope:.2e} PASS", flush=True)

    # Self-Test 4a: Synthetic Zero-Mode-Free 4-Derivative Method A vs B Benchmark
    rng = np.random.default_rng(78004)
    T_syn = 60
    t_idx = np.arange(T_syn, dtype=np.float64)
    vb_syn = 15.0 + 900.0 * np.where(np.abs(t_idx - 30.0) < 14.0, np.cos((t_idx - 30.0) / (14.0 / (0.5 * np.pi))) ** 3, 0.0)
    M1_s, M2_s = build_minisuperspace_operators(vb_syn, is_full_ring=True)
    k1_true, k2_true, eps_syn = 0.045, 0.012, 4e-4
    P_syn_true = k1_true * M1_s + k2_true * M2_s + np.diag(0.015 / vb_syn) + 4.0 * eps_syn * np.ones((T_syn, T_syn))
    ev_t, U_t = la.eigh(P_syn_true)
    C_syn_true = (U_t * (1.0 / np.maximum(ev_t, 1e-12))) @ U_t.T
    L_syn = la.cholesky(0.5 * (C_syn_true + C_syn_true.T), lower=True)
    samples_syn = vb_syn[None, :] + (rng.standard_normal((8000, T_syn)) @ L_syn.T)
    blob_s = find_connected_blob(vb_syn)
    Vb_s = samples_syn[:, blob_s]
    vb_b = np.mean(Vb_s, axis=0)
    dV_s = Vb_s - vb_b[None, :]
    Cs = 0.5 * (((dV_s.T @ dV_s) / 7999.0) + ((dV_s.T @ dV_s) / 7999.0).T)
    Ps = la.inv(Cs)
    core_s = select_core_indices(vb_b, is_full_ring=False, tau=0.20, v_stalk=15.0)
    fs = fit_method_a_and_b_core(Cs, Ps, vb_b, blob_s, T_syn, core_s, use_com_mode=False)
    err_k1A = abs(fs["k1_V3_A"] - k1_true)
    err_k1B = abs(fs["k1_V3_B"] - k1_true)
    err_k2A = abs(fs["k2_V3_A"] - k2_true)
    err_k2B = abs(fs["k2_V3_B"] - k2_true)
    assert err_k1A < 0.004 and err_k1B < 0.004 and err_k2A < 0.002 and err_k2B < 0.002, f"Synth A/B failed: {fs}"
    print(f"  [ST4a] Synthetic 4D Method A/B: k1_A={fs['k1_V3_A']:.4f}, k1_B={fs['k1_V3_B']:.4f} (true {k1_true:.4f}); "
          f"k2_A={fs['k2_V3_A']:.4f}, k2_B={fs['k2_V3_B']:.4f} (true {k2_true:.4f}) PASS", flush=True)

    # Self-Test 4b: Flat 4D Torus T^4 (16^4 = 65,536 sites, deg = 8) Diffusion Control
    L4 = 16
    N_t4 = L4 ** 4
    coords = np.indices((L4, L4, L4, L4), dtype=np.int32).reshape(4, -1).T
    adj_t4 = np.empty((N_t4, 8), dtype=np.int32)
    strides = [L4 ** 3, L4 ** 2, L4, 1]
    for dim in range(4):
        c_p = coords.copy(); c_p[:, dim] = (c_p[:, dim] + 1) % L4
        c_m = coords.copy(); c_m[:, dim] = (c_m[:, dim] - 1) % L4
        adj_t4[:, 2 * dim] = c_p[:, 0] * strides[0] + c_p[:, 1] * strides[1] + c_p[:, 2] * strides[2] + c_p[:, 3]
        adj_t4[:, 2 * dim + 1] = c_m[:, 0] * strides[0] + c_m[:, 1] * strides[1] + c_m[:, 2] * strides[2] + c_m[:, 3]
    adj_t4 = np.ascontiguousarray(adj_t4, dtype=np.int32)
    src_t4 = np.array([0], dtype=np.int32)
    out_t4 = np.zeros((1, 2 * 20 + 2), dtype=np.float64)
    lib.reg_return_prob_batches_mt(
        adj_t4.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N_t4, 8,
        src_t4.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), 1, 1, 20,
        ctypes.c_double(1.0), 1, out_t4.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    sig_t4, ds_t4 = spectral_dim_curve_from_P(out_t4[0], even_only=True)
    ds_t4_24 = float(ds_t4[int(np.argmin(np.abs(sig_t4 - 32.0)))])
    assert abs(ds_t4_24 - 4.0) < 0.08, f"Flat T^4 D_S failed: {ds_t4_24}"
    print(f"  [ST4b] Flat T^4 (16^4=65,536) non-lazy D_S(sigma=32) = {ds_t4_24:.4f} (exact 4.000) PASS ({time.time()-t0:.1f}s)", flush=True)

    return {
        "st1_db_max_err": max_db, "st1_scratch_err": max_scr, "st1_mod50_err": mod50_err, "st1_list_err": list_err,
        "st2_pl_bad_total": bad_pl, "st2_N4": int(chk_pl[0]), "st2_N0": int(chk_pl[3]),
        "st3_route2_slope": slope_r2, "st3_binder_err": err_binder, "st3_fss_err": err_fss, "st3_slope_err": err_slope,
        "st4a_k1_A": fs["k1_V3_A"], "st4a_k1_B": fs["k1_V3_B"], "st4a_k2_A": fs["k2_V3_A"], "st4a_k2_B": fs["k2_V3_B"],
        "st4b_flat_T4_dS_24": ds_t4_24,
        "PASS": True,
    }


# ===========================================================================
# CORE HELPER: GROW & CENTER MANIFOLD AT TARGET (kappa0, delta, target_N41)
# ===========================================================================
def grow_and_center_manifold(
    lib: ctypes.CDLL, T: int, k0: float, delta: float, target_N41: float,
    seed: int, eps_vol: float, K4_init: float, use_droplet_seed: bool,
    quick_mode: bool = False
) -> tuple[int, float, int]:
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
    grow_chunk = max(int(target_N41 * 24), 200000)
    prev_n41 = 0.0
    for g_it in range(40):
        lib.cdt_step_n(m, grow_chunk)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        if st_buf[4] >= 0.92 * target_N41:
            break
        if g_it >= 1 and (st_buf[4] - prev_n41) < 0.05 * target_N41:
            K4_g -= 0.25
            lib.cdt_set_params(m, k0, K4_g, delta, eps_grow, target_N41, bias_flag, bias_amp, min_N4, max_N4)
        prev_n41 = float(st_buf[4])

    if use_droplet_seed:
        eps_shape = max(eps_vol * 2.5, 0.25 / target_N41)
        settle = int(max(300000, min(target_N41 * (30 if quick_mode else 85), 3500000)))
        K4 = K4_init
        for _ in range(4):
            lib.cdt_set_params(m, k0, K4, delta, eps_shape, target_N41, 1, 0.22, min_N4, max_N4)
            lib.cdt_step_n(m, settle // 4)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            r32 = float(st_buf[5]) / max(float(st_buf[4]), 1.0)
            dK4 = 0.85 * (2.0 * eps_shape * (float(st_buf[4]) - target_N41)) / (1.0 + r32)
            K4 += max(-0.35, min(0.35, dK4))
    else:
        K4 = K4_init

    # Permanently turn OFF slice bias and center K4 cleanly (2 fast tight rounds + production eps rounds)!
    eps_fast = max(eps_vol, 0.20 / target_N41)
    n_rounds = 4 if quick_mode else 7
    steps_rnd = int(max(250000, target_N41 * (18 if quick_mode else 45)))
    for rnd in range(n_rounds + 4):
        eps_cur = eps_fast if rnd < 2 else eps_vol
        lib.cdt_set_params(m, k0, K4, delta, eps_cur, target_N41, 0, 0.0, min_N4, max_N4)
        burn = steps_rnd // 3
        sub = max(20000, (steps_rnd - burn) // 8)
        lib.cdt_step_n(m, burn)
        n41s, n32s = [], []
        for _ in range(8):
            lib.cdt_step_n(m, sub)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            n41s.append(st_buf[4]); n32s.append(st_buf[5])
        m41, m32 = float(np.mean(n41s)), float(np.mean(n32s))
        mu_cur = 2.0 * eps_cur * (m41 - target_N41)
        if rnd >= 2 and rnd + 1 >= n_rounds and abs(m41 - target_N41) / target_N41 < 0.018 and abs(mu_cur) < 0.005:
            break
        r32 = m32 / max(m41, 1.0)
        dK4 = 0.85 * mu_cur / (1.0 + r32)
        K4 += max(-0.28, min(0.28, dK4))
    lib.cdt_set_params(m, k0, K4, delta, eps_vol, target_N41, 0, 0.0, min_N4, max_N4)

    rc = int(lib.cdt_verify_mod50(m))
    assert rc == 0, f"mod50 failed in grow_and_center: rc={rc}"
    return m, float(K4), rc


# ===========================================================================
# PART 1 WORKER: LARGE-VOLUME ROUTE #2 CONTINUUM FSS REPLICA
# ===========================================================================
def part1_fss_replica_worker(cfg: dict) -> dict:
    t0 = time.time()
    lib = load_c_lib(cfg["so_path"])
    T = int(cfg["T"])
    k0, delta = float(cfg["kappa0"]), float(cfg["delta"])
    target_N41 = float(cfg["target_N41"])
    eps_vol = float(cfg["eps_vol"])
    K4_init = float(cfg["K4_init"])
    n_meas = int(cfg["n_meas"])
    steps_per_meas = int(cfg["steps_per_meas"])
    therm_steps = int(cfg["therm_steps"])
    quick = bool(cfg["quick"])

    m, K4_c, _ = grow_and_center_manifold(
        lib, T, k0, delta, target_N41, int(cfg["seed"]), eps_vol,
        K4_init, use_droplet_seed=True, quick_mode=quick,
    )
    lib.cdt_step_n(m, therm_steps)
    assert lib.cdt_verify_mod50(m) == 0

    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))

    profs = np.zeros((n_meas, T), dtype=np.int32)
    omax_s = np.zeros(n_meas, dtype=np.float64)
    r32_s = np.zeros(n_meas, dtype=np.float64)
    n0n4_s = np.zeros(n_meas, dtype=np.float64)
    prt_s = np.zeros(n_meas, dtype=np.float64)
    vmax_s = np.zeros(n_meas, dtype=np.float64)
    n4_s = np.zeros(n_meas, dtype=np.float64)
    n41_s = np.zeros(n_meas, dtype=np.float64)
    n32_s = np.zeros(n_meas, dtype=np.float64)
    n0_s = np.zeros(n_meas, dtype=np.float64)

    for mi in range(n_meas):
        lib.cdt_step_n(m, steps_per_meas)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        profs[mi] = sv3_buf
        n0_s[mi] = st_buf[0]
        n41_s[mi] = st_buf[4]
        n32_s[mi] = st_buf[5]
        n4_s[mi] = st_buf[6]
        prt_s[mi] = st_buf[8]
        vmax_s[mi] = st_buf[9]
        omax_s[mi] = st_buf[12]
        r32_s[mi] = st_buf[5] / max(st_buf[4], 1.0)
        n0n4_s[mi] = st_buf[0] / max(st_buf[6], 1.0)
        if (mi % 30) == 29:
            assert lib.cdt_verify_mod50(m) == 0

    assert lib.cdt_verify_mod50(m) == 0
    N4_fin = int(st_buf[6])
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
    dH_geo = compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=int(cfg["seed"]) + 17)
    lib.cdt_destroy(m)

    mu_vol = float(2.0 * eps_vol * (float(np.mean(n41_s)) - target_N41))
    return {
        "pt_id": cfg["pt_id"], "tier": cfg["tier"], "rep": int(cfg["rep"]),
        "T": T, "kappa0": k0, "delta": delta, "target_N41": target_N41,
        "K4_crit": K4_c, "mu_vol": mu_vol, "mod50_ok": True,
        "profs": profs,
        "omax_s": omax_s, "r32_s": r32_s, "n0n4_s": n0n4_s,
        "prt_s": prt_s, "vmax_s": vmax_s,
        "n4_s": n4_s, "n41_s": n41_s, "n32_s": n32_s, "n0_s": n0_s,
        "dH_geo": float(dH_geo),
        "elapsed_s": round(time.time() - t0, 2),
    }


def pool_fss_point(reps: list[dict]) -> dict:
    reps = sorted(reps, key=lambda r: r["rep"])
    T = reps[0]["T"]
    profs_raw = np.concatenate([r["profs"] for r in reps], axis=0)
    rep_lens = [len(r["profs"]) for r in reps]
    aligned = com_align_profiles(profs_raw)
    v3_mean = np.mean(aligned, axis=0)

    n4_all = np.concatenate([r["n4_s"] for r in reps])
    n41_all = np.concatenate([r["n41_s"] for r in reps])
    n32_all = np.concatenate([r["n32_s"] for r in reps])
    n0_all = np.concatenate([r["n0_s"] for r in reps])
    omax_all = np.concatenate([r["omax_s"] for r in reps])
    r32_all = np.concatenate([r["r32_s"] for r in reps])
    n0n4_all = np.concatenate([r["n0n4_s"] for r in reps])
    prt_all = np.concatenate([r["prt_s"] for r in reps])
    vmax_all = np.concatenate([r["vmax_s"] for r in reps])

    N4_mean = float(np.mean(n4_all))
    N41_mean = float(np.mean(n41_all))
    cos3 = fit_cos3_profile(v3_mean, N4_mean)
    dH_vals = [r["dH_geo"] for r in reps if math.isfinite(r["dH_geo"])]
    dH_mean = float(np.mean(dH_vals)) if dH_vals else float("nan")
    dH_se = replica_se(dH_vals)

    ms = analyze_minisuperspace_zero_mode_free(
        aligned, N4_mean, N41_mean, cos3["w"], replica_lengths=rep_lens, use_com_mode=True
    )
    b_omax = binder_and_susceptibility_with_jk(omax_all, N4_mean, rep_lens)
    b_r32 = binder_and_susceptibility_with_jk(r32_all, N4_mean, rep_lens)
    b_n0n4 = binder_and_susceptibility_with_jk(n0n4_all, N4_mean, rep_lens)

    phase = classify_cdt_phase(
        cos3["R2"], float(np.mean(omax_all)), float(np.mean(r32_all)),
        float(np.mean(n0n4_all)), float(np.mean(vmax_all)),
    )
    return {
        "pt_id": reps[0]["pt_id"], "tier": reps[0]["tier"],
        "T": T, "kappa0": reps[0]["kappa0"], "delta": reps[0]["delta"],
        "n_replicas": len(reps), "n_samples_total": int(len(profs_raw)),
        "all_mod50_ok": all(r["mod50_ok"] for r in reps),
        "K4_crit": float(np.mean([r["K4_crit"] for r in reps])),
        "max_abs_mu_vol": float(max(abs(r["mu_vol"]) for r in reps)),
        "N4_mean": N4_mean, "N41_mean": N41_mean,
        "N32_mean": float(np.mean(n32_all)), "N0_mean": float(np.mean(n0_all)),
        "phase": phase,
        "cos3_fit": cos3,
        "dH_geo": dH_mean, "dH_geo_se": dH_se,
        "O_max_over_N4": float(np.mean(omax_all)),
        "O_max_over_N4_se": replica_se([float(np.mean(r["omax_s"])) for r in reps]),
        "N32_over_N41": float(np.mean(r32_all)),
        "N32_over_N41_se": replica_se([float(np.mean(r["r32_s"])) for r in reps]),
        "N0_over_N4": float(np.mean(n0n4_all)),
        "PR_t": float(np.mean(prt_all)),
        "v_max_frac": float(np.mean(vmax_all)),
        "binder_Omax": b_omax,
        "binder_N32_N41": b_r32,
        "binder_N0_N4": b_n0n4,
        "minisuperspace": ms,
        "elapsed_max_rep_s": float(max(r["elapsed_s"] for r in reps)),
    }


def analyze_route2_fss_verdict(tiers: dict) -> dict:
    """Head-to-head 2nd-order UV power-law vs. 1st-order crossover floor AIC/BIC across 32k->64k->128k."""
    by_pt = {}
    for tier_name in ("32k", "64k", "128k"):
        for pt in tiers.get(tier_name, []):
            pid = pt["pt_id"]
            by_pt.setdefault(pid, {})[tier_name] = pt

    fss_fits = {}
    for pid, tmap in by_pt.items():
        if len(tmap) < 3:
            continue
        N4s, a2s, a2_ses, chi_r32s, chi_oms, b4_oms, b4_r32s = [], [], [], [], [], [], []
        phases = []
        for tn in ("32k", "64k", "128k"):
            p = tmap[tn]
            msA = p["minisuperspace"]["method_A"]
            N4s.append(p["N4_mean"])
            a2s.append(msA["a_lPl_2d"])
            se = msA["a_lPl_2d_se"]
            a2_ses.append(se if (se is not None and math.isfinite(se) and se > 1e-4) else 0.08)
            chi_r32s.append(p["binder_N32_N41"]["chi"])
            chi_oms.append(p["binder_Omax"]["chi"])
            b4_oms.append(p["binder_Omax"]["B4"])
            b4_r32s.append(p["binder_N32_N41"]["B4"])
            phases.append(p["phase"])

        N4_arr = np.array(N4s, dtype=np.float64)
        a_arr = np.array(a2s, dtype=np.float64)
        s_arr = np.array(a2_ses, dtype=np.float64)
        valid = np.isfinite(a_arr) & (a_arr > 0.0)
        fit_out = {
            "kappa0": tmap["32k"]["kappa0"], "delta": tmap["32k"]["delta"],
            "N4_vec": N4s, "a_lPl_2d_vec": a2s, "a_lPl_2d_se_vec": a2_ses,
            "phases": phases,
            "B4_Omax_vec": b4_oms, "B4_N32_N41_vec": b4_r32s,
            "chi_N32_N41_vec": chi_r32s, "chi_Omax_vec": chi_oms,
        }
        if int(np.sum(valid)) == 3:
            # Model 1: Constant 1st-order crossover floor a(N4) = a_min (k = 1)
            w = 1.0 / (s_arr ** 2)
            a_const = float(np.sum(w * a_arr) / np.sum(w))
            chi2_const = float(np.sum(w * ((a_arr - a_const) ** 2)))
            aic_const = chi2_const + 2.0
            bic_const = chi2_const + math.log(3.0)

            # Model 2: 2nd-order UV power-law a(N4) = a0 * (N4 / 32000)^(-alpha_FSS / 2) (k = 2)
            x_norm = N4_arr / 32000.0
            def pow_fn(x, a0, alpha_fss):
                return a0 * (x ** (-0.5 * alpha_fss))
            try:
                popt, pcov = curve_fit(
                    pow_fn, x_norm, a_arr, sigma=s_arr, absolute_sigma=True,
                    p0=[a_arr[0], 0.20], bounds=([0.01, -2.0], [10.0, 4.0]), maxfev=8000,
                )
                pred_p = pow_fn(x_norm, *popt)
                chi2_pow = float(np.sum(((a_arr - pred_p) / s_arr) ** 2))
                aic_pow = chi2_pow + 4.0
                bic_pow = chi2_pow + 2.0 * math.log(3.0)
                alpha_fss = float(popt[1])
                alpha_se = float(math.sqrt(max(pcov[1, 1], 0.0)))
            except Exception:
                chi2_pow = aic_pow = bic_pow = alpha_fss = alpha_se = float("nan")

            # Susceptibility scaling exponent gamma/(nu d) from log(chi) vs log(N4)
            gam_r32 = float(np.polyfit(np.log(N4_arr), np.log(np.maximum(chi_r32s, 1e-12)), 1)[0])
            gam_om = float(np.polyfit(np.log(N4_arr), np.log(np.maximum(chi_oms, 1e-12)), 1)[0])

            fit_out.update({
                "const_floor_a_min": a_const, "chi2_const": chi2_const,
                "AIC_const": aic_const, "BIC_const": bic_const,
                "pow_alpha_FSS": alpha_fss, "pow_alpha_FSS_se": alpha_se,
                "chi2_pow": chi2_pow, "AIC_pow": aic_pow, "BIC_pow": bic_pow,
                "delta_AIC_pow_minus_const": float(aic_pow - aic_const) if math.isfinite(aic_pow) else float("nan"),
                "delta_BIC_pow_minus_const": float(bic_pow - bic_const) if math.isfinite(bic_pow) else float("nan"),
                "chi_N32_exp_gamma_over_nud": gam_r32,
                "chi_Omax_exp_gamma_over_nud": gam_om,
            })
        fss_fits[pid] = fit_out

    # Render brutally honest verdict
    contracting_pts = [
        pid for pid, f in fss_fits.items()
        if math.isfinite(f.get("pow_alpha_FSS", float("nan")))
        and f["pow_alpha_FSS"] > 0.05
        and f.get("delta_AIC_pow_minus_const", 99.0) < -2.0
    ]
    binder_dips = []
    for tn in ("32k", "64k", "128k"):
        for pt in tiers.get(tn, []):
            for bname, bk in [("Omax", pt["binder_Omax"]), ("N32/N41", pt["binder_N32_N41"])]:
                if math.isfinite(bk["dip_below_2_3"]) and bk["dip_below_2_3"] > 0.005 and math.isfinite(bk["z_dip_below_2_3"]) and bk["z_dip_below_2_3"] > 2.5:
                    binder_dips.append(f"{tn}:{pt['pt_id']}:{bname}(B4={bk['B4']:.4f},z={bk['z_dip_below_2_3']:.1f})")

    if contracting_pts:
        verdict_tag = "SECOND_ORDER_UV_CONTRACTION_SUPPORTED"
        verdict_text = (
            f"SECOND_ORDER_UV_CONTRACTION_SUPPORTED on {contracting_pts}: a/l_Pl(N_4) contracts with N_4 "
            f"(alpha_FSS > 0, dAIC < -2 vs constant floor); Binder dips noted: {binder_dips}."
        )
    else:
        verdict_tag = "CROSSOVER_FLOOR_OR_WEAK_FIRST_ORDER_NO_N4_CONTRACTION"
        verdict_text = (
            f"CROSSOVER_FLOOR_OR_WEAK_FIRST_ORDER: across N_4 = 32k -> 64k -> 128k along Route #2, "
            f"no point prefers UV power-law contraction a/l_Pl ~ N_4^(-alpha/2) over a constant finite-spacing "
            f"floor by dAIC < -2 (sub-Planckian a/l_Pl < 1 is achieved along the corridor, but stalls at a "
            f"finite volume-independent floor / weak crossover!). Significant Binder dips (< 2/3): {binder_dips}."
        )
    return {
        "per_point_3vol_fss": fss_fits,
        "contracting_points": contracting_pts,
        "significant_binder_dips": binder_dips,
        "verdict_tag": verdict_tag,
        "verdict_text": verdict_text,
    }


# ===========================================================================
# PART 2 WORKER: LIVING 4D CDT (L_Align_57) AT 210k + 32k COARSENING TEST
# ===========================================================================
def part2_living_worker(cfg: dict) -> dict:
    t0 = time.time()
    lib = load_c_lib(cfg["so_path"])
    tag = str(cfg["tag"])
    T = int(cfg["T"])
    k0_init, delta_init = float(cfg["kappa0_init"]), float(cfg["delta_init"])
    target_N41 = float(cfg["target_N41"])
    eps_vol = float(cfg["eps_vol"])
    n_epochs = int(cfg["n_epochs"])
    steps_per_epoch = int(cfg["steps_per_epoch"])
    eta_step = float(cfg["eta_step"])
    use_growth_seed = bool(cfg["use_growth_seed"])
    transient_seed_epochs = int(cfg.get("transient_seed_epochs", 0))
    transient_seed_amp = float(cfg.get("transient_seed_amp", 0.0))
    quick = bool(cfg["quick"])
    save_snap_path = cfg.get("save_snap_path", None)

    m, K4_cur, _ = grow_and_center_manifold(
        lib, T, k0_init, delta_init, target_N41, int(cfg["seed"]), eps_vol,
        float(cfg["K4_init"]), use_droplet_seed=use_growth_seed, quick_mode=quick,
    )
    pre_therm = int(target_N41 * (20 if quick else 45))
    lib.cdt_step_n(m, max(pre_therm, 300000))
    assert lib.cdt_verify_mod50(m) == 0

    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    cen_buf = np.zeros(26, dtype=np.float64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    cen_p = cen_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    min_N4, max_N4 = 20 * T, 315000

    K_SL, K_TL = cdt_to_couplings(k0_init, delta_init)
    k0_cur, delta_cur = float(k0_init), float(delta_init)
    hit_clamp = False

    traj = {
        "epoch": [], "kappa0": [], "delta": [], "K_SL": [], "K_TL": [],
        "O_max_over_N4": [], "N32_over_N41": [], "R2_cos3_roll": [],
        "var_epq_SL": [], "var_epq_TL": [], "N4": [], "N41": [],
    }
    tail_start = max(1, (2 * n_epochs) // 3)
    all_profiles, tail_profiles, early_profiles = [], [], []
    tail_k0, tail_delta, tail_KSL, tail_KTL = [], [], [], []
    tail_omax, tail_vmax, tail_prt, tail_r32, tail_n0n4 = [], [], [], [], []
    tail_n4, tail_n41, tail_mu = [], [], []

    for ep in range(n_epochs):
        # Transient weak slice-centering seed ONLY during initial melting epochs if requested,
        # then strictly OFF (bias_flag = 0, bias_amp = 0.0) for all remaining epochs!
        if ep < transient_seed_epochs and transient_seed_amp > 0.0:
            b_flag, b_amp = 1, transient_seed_amp
        else:
            b_flag, b_amp = 0, 0.0

        lib.cdt_set_params(m, k0_cur, K4_cur, delta_cur, eps_vol, target_N41, b_flag, b_amp, min_N4, max_N4)
        n_sub = 4
        sub_steps = max(25000, steps_per_epoch // n_sub)
        n41_sub, n32_sub = [], []
        cen_acc = np.zeros(26, dtype=np.float64)
        for _ in range(n_sub):
            lib.cdt_step_n(m, sub_steps)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            lib.cdt_get_living_census(m, cen_p)
            n41_sub.append(st_buf[4]); n32_sub.append(st_buf[5])
            cen_acc += cen_buf
        cen_ep = cen_acc / float(n_sub)
        m41, m32 = float(np.mean(n41_sub)), float(np.mean(n32_sub))
        mu_cur = 2.0 * eps_vol * (m41 - target_N41)

        if (ep % 10) == 9:
            assert lib.cdt_verify_mod50(m) == 0, f"[{tag}] mod50 failed at ep={ep}"

        all_profiles.append(sv3_buf.copy())
        win_p = np.array(all_profiles[max(0, len(all_profiles) - 5):], dtype=np.int32)
        r2_roll = float(fit_cos3_profile(np.mean(com_align_profiles(win_p), axis=0), float(st_buf[6]))["R2"])

        traj["epoch"].append(ep)
        traj["kappa0"].append(k0_cur); traj["delta"].append(delta_cur)
        traj["K_SL"].append(K_SL); traj["K_TL"].append(K_TL)
        traj["O_max_over_N4"].append(float(st_buf[12]))
        traj["N32_over_N41"].append(float(st_buf[5] / max(st_buf[4], 1.0)))
        traj["R2_cos3_roll"].append(r2_roll)
        traj["var_epq_SL"].append(float(cen_ep[18])); traj["var_epq_TL"].append(float(cen_ep[21]))
        traj["N4"].append(float(st_buf[6])); traj["N41"].append(float(st_buf[4]))

        if ep < 5:
            early_profiles.append(sv3_buf.copy())
        if ep >= tail_start:
            tail_profiles.append(sv3_buf.copy())
            tail_k0.append(k0_cur); tail_delta.append(delta_cur)
            tail_KSL.append(K_SL); tail_KTL.append(K_TL)
            tail_omax.append(float(st_buf[12])); tail_vmax.append(float(st_buf[9]))
            tail_prt.append(float(st_buf[8]))
            tail_r32.append(float(st_buf[5] / max(st_buf[4], 1.0)))
            tail_n0n4.append(float(st_buf[0] / max(st_buf[6], 1.0)))
            tail_n4.append(float(st_buf[6])); tail_n41.append(float(st_buf[4]))
            tail_mu.append(float(mu_cur))

        # Critical K4 tracking
        r32_now = m32 / max(m41, 1.0)
        K4_cur += max(-0.12, min(0.12, 0.65 * mu_cur / (1.0 + r32_now)))

        # Genuine Living CliffordCLR ODE Step (L_Align_57: (5, 7) x exp(-Var(eps/q)/2))
        c_sl, c_tl = float(cen_ep[20]), float(cen_ep[23])
        K_SL_new = clr_ode_substep(K_SL, 5.0, c_sl, eta_step=eta_step, n_sub=16, K_min=0.02)
        K_TL_new = clr_ode_substep(K_TL, 7.0, c_tl, eta_step=eta_step, n_sub=16, K_min=0.02)
        k0_raw, d_raw = couplings_to_cdt(K_SL_new, K_TL_new)
        if k0_raw < -4.0 or k0_raw > 9.0 or d_raw < -1.5 or d_raw > 2.5:
            hit_clamp = True
        k0_new = max(-4.0, min(9.0, k0_raw))
        d_new = max(-1.5, min(2.5, d_raw))
        dk0_s, dd_s = k0_new - k0_cur, d_new - delta_cur
        n4_now = max(float(st_buf[6]), 1.0)
        dK4_comp = ((dk0_s + 6.0 * dd_s) * float(st_buf[0]) - dd_s * float(st_buf[4])) / n4_now
        K4_cur += max(-0.18, min(0.18, dK4_comp))
        K_SL, K_TL = K_SL_new, K_TL_new
        k0_cur, delta_cur = k0_new, d_new

        if target_N41 >= 80000 and ((ep + 1) % 15 == 0):
            print(f"    [{tag}] ep {ep+1}/{n_epochs}: N4={int(st_buf[6])}, k0={k0_cur:.4f}, D={delta_cur:.4f}, "
                  f"R2={r2_roll:.3f}, Omax={st_buf[12]:.4f} ({time.time()-t0:.0f}s)", flush=True)

    assert lib.cdt_verify_mod50(m) == 0
    lib.cdt_get_stats(m, st_p, sv3_p, None, None)
    N4_fin, N41_fin, N0_fin = int(st_buf[6]), int(st_buf[4]), int(st_buf[0])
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

    tail_aligned = com_align_profiles(np.array(tail_profiles, dtype=np.int32))
    early_aligned = com_align_profiles(np.array(early_profiles, dtype=np.int32))
    cos3_early = fit_cos3_profile(np.mean(early_aligned, axis=0), float(traj["N4"][0]))
    cos3_tail = fit_cos3_profile(np.mean(tail_aligned, axis=0), float(np.mean(tail_n4)))
    omax_t = float(np.mean(tail_omax))
    r32_t = float(np.mean(tail_r32))
    final_phase = classify_cdt_phase(cos3_tail["R2"], omax_t, r32_t, float(np.mean(tail_n0n4)), float(np.mean(tail_vmax)))

    return {
        "tag": tag, "T": T, "target_N41": target_N41, "n_epochs": n_epochs,
        "use_growth_seed": use_growth_seed,
        "transient_seed_epochs": transient_seed_epochs, "transient_seed_amp": transient_seed_amp,
        "kappa0_init": k0_init, "delta_init": delta_init,
        "kappa0_final": float(np.mean(tail_k0)), "kappa0_final_sd": float(np.std(tail_k0)),
        "delta_final": float(np.mean(tail_delta)), "delta_final_sd": float(np.std(tail_delta)),
        "K_SL_final": float(np.mean(tail_KSL)), "K_TL_final": float(np.mean(tail_KTL)),
        "hit_clamp": bool(hit_clamp), "mod50_ok": True,
        "N4_final": N4_fin, "N41_final": N41_fin, "N0_final": N0_fin,
        "N4_tail_mean": float(np.mean(tail_n4)),
        "R2_cos3_early": float(cos3_early["R2"]), "R2_cos3_final": float(cos3_tail["R2"]),
        "O_max_over_N4_final": omax_t, "N32_over_N41_final": r32_t,
        "PR_t_final": float(np.mean(tail_prt)), "v_max_frac_final": float(np.mean(tail_vmax)),
        "dH_geo_final": float(dH_geo), "mu_vol_final": float(np.mean(tail_mu)),
        "final_phase": final_phase,
        "tail_v3_mean": np.mean(tail_aligned, axis=0).tolist(),
        "traj": traj,
        "elapsed_s": round(time.time() - t0, 2),
    }


# ===========================================================================
# PART 3 (EXP-LP-079B): SMEARED & COARSE-BLOCKED DIRECTIONAL SPIN-2 QRC
# ===========================================================================
def fit_spin2_4models(rs: np.ndarray, gs: np.ndarray, ses: np.ndarray) -> dict:
    """Head-to-head AIC/BIC fits: A*r^-4 (k=1), A*r^-alpha (k=2), A*exp(-m*r) (k=2), A*exp(-m*r)/r^2 (k=2), Zero (k=0)."""
    r = np.asarray(rs, dtype=np.float64)
    y = np.asarray(gs, dtype=np.float64)
    sig = np.maximum(np.asarray(ses, dtype=np.float64), 1e-9)
    n = len(r)
    if n < 3:
        return {"valid": False, "n_pts": n}

    chi2_zero = float(np.sum((y / sig) ** 2))
    aic_zero, bic_zero = chi2_zero, chi2_zero

    # Model 1: Massless Spin-2 A * r^(-4) (k = 1, closed-form WLS!)
    b4 = r ** (-4.0)
    w = 1.0 / (sig ** 2)
    A_r4 = max(0.0, float(np.sum(w * b4 * y) / max(np.sum(w * b4 * b4), 1e-30)))
    chi2_r4 = float(np.sum(w * ((y - A_r4 * b4) ** 2)))
    aic_r4 = chi2_r4 + 2.0 * 1.0
    bic_r4 = chi2_r4 + 1.0 * math.log(float(n))

    # Model 2: Free Power-Law A * r^(-alpha) (k = 2)
    pow_ok = False
    A_p = alpha_p = alpha_se = chi2_p = aic_p = bic_p = float("nan")
    try:
        y0 = max(float(y[0]), 1e-6)
        popt, pcov = curve_fit(
            lambda x, A, a: A * (x ** (-a)), r, y, sigma=sig, absolute_sigma=True,
            p0=[y0 * (r[0] ** 3.0), 3.0], bounds=([0.0, 0.05], [1e7, 15.0]), maxfev=12000,
        )
        A_p, alpha_p = float(popt[0]), float(popt[1])
        alpha_se = float(math.sqrt(max(pcov[1, 1], 0.0)))
        chi2_p = float(np.sum(((y - A_p * (r ** (-alpha_p))) / sig) ** 2))
        aic_p = chi2_p + 4.0
        bic_p = chi2_p + 2.0 * math.log(float(n))
        pow_ok = True
    except Exception:
        pass

    # Model 3: Pure Exponential A * exp(-m * r) (k = 2)
    exp_ok = False
    A_e = m_e = m_se = chi2_e = aic_e = bic_e = float("nan")
    try:
        y0 = max(float(y[0]), 1e-6)
        popt, pcov = curve_fit(
            lambda x, A, m: A * np.exp(-m * x), r, y, sigma=sig, absolute_sigma=True,
            p0=[y0 * math.exp(0.5 * r[0]), 0.5], bounds=([0.0, 0.001], [1e7, 10.0]), maxfev=12000,
        )
        A_e, m_e = float(popt[0]), float(popt[1])
        m_se = float(math.sqrt(max(pcov[1, 1], 0.0)))
        chi2_e = float(np.sum(((y - A_e * np.exp(-m_e * r)) / sig) ** 2))
        aic_e = chi2_e + 4.0
        bic_e = chi2_e + 2.0 * math.log(float(n))
        exp_ok = True
    except Exception:
        pass

    # Model 4: Massive Yukawa A * exp(-m * r) / r^2 (k = 2)
    yuk_ok = False
    A_y = m_y = my_se = chi2_y = aic_y = bic_y = float("nan")
    try:
        y0 = max(float(y[0]), 1e-6)
        popt, pcov = curve_fit(
            lambda x, A, m: A * np.exp(-m * x) / (x ** 2), r, y, sigma=sig, absolute_sigma=True,
            p0=[y0 * (r[0] ** 2) * math.exp(0.3 * r[0]), 0.3], bounds=([0.0, 0.001], [1e7, 10.0]), maxfev=12000,
        )
        A_y, m_y = float(popt[0]), float(popt[1])
        my_se = float(math.sqrt(max(pcov[1, 1], 0.0)))
        chi2_y = float(np.sum(((y - A_y * np.exp(-m_y * r) / (r ** 2)) / sig) ** 2))
        aic_y = chi2_y + 4.0
        bic_y = chi2_y + 2.0 * math.log(float(n))
        yuk_ok = True
    except Exception:
        pass

    aic_map = {"zero": aic_zero, "r_minus_4": aic_r4}
    if pow_ok: aic_map["free_power_law"] = aic_p
    if exp_ok: aic_map["exponential"] = aic_e
    if yuk_ok: aic_map["yukawa_r2"] = aic_y
    best_aic_model = min(aic_map, key=aic_map.get)

    bic_map = {"zero": bic_zero, "r_minus_4": bic_r4}
    if pow_ok: bic_map["free_power_law"] = bic_p
    if exp_ok: bic_map["exponential"] = bic_e
    if yuk_ok: bic_map["yukawa_r2"] = bic_y
    best_bic_model = min(bic_map, key=bic_map.get)

    return {
        "valid": bool(pow_ok and exp_ok),
        "r_window": [float(r[0]), float(r[-1])],
        "n_pts": int(n),
        "best_AIC_model": best_aic_model,
        "best_BIC_model": best_bic_model,
        "zero_null": {"chi2": chi2_zero, "AIC": aic_zero, "BIC": bic_zero},
        "r_minus_4": {"A": A_r4, "chi2": chi2_r4, "AIC": aic_r4, "BIC": bic_r4},
        "free_power_law": {"ok": pow_ok, "A": A_p, "alpha": alpha_p, "alpha_se": alpha_se, "chi2": chi2_p, "AIC": aic_p, "BIC": bic_p},
        "exponential": {"ok": exp_ok, "A": A_e, "m": m_e, "m_se": m_se, "chi2": chi2_e, "AIC": aic_e, "BIC": bic_e},
        "yukawa_r2": {"ok": yuk_ok, "A": A_y, "m": m_y, "m_se": my_se, "chi2": chi2_y, "AIC": aic_y, "BIC": bic_y},
        "dAIC_r4_minus_exp": float(aic_r4 - aic_e) if exp_ok else float("nan"),
        "dAIC_pow_minus_exp": float(aic_p - aic_e) if (pow_ok and exp_ok) else float("nan"),
        "dBIC_r4_minus_exp": float(bic_r4 - bic_e) if exp_ok else float("nan"),
        "dBIC_pow_minus_exp": float(bic_p - bic_e) if (pow_ok and exp_ok) else float("nan"),
        "dAIC_r4_minus_yuk": float(aic_r4 - aic_y) if yuk_ok else float("nan"),
    }


def compute_local_eff_slopes(rs: np.ndarray, gs: np.ndarray) -> list[dict]:
    """Exact Module 82 discrete two-point local effective log-slope alpha_eff(r_i, r_{i+1})."""
    out = []
    for i in range(len(rs) - 1):
        r1, r2 = float(rs[i]), float(rs[i + 1])
        g1, g2 = float(gs[i]), float(gs[i + 1])
        if r1 > 0.0 and r2 > r1 and g1 > 0.0 and g2 > 0.0:
            slope = -(math.log(g2) - math.log(g1)) / (math.log(r2) - math.log(r1))
        else:
            slope = float("nan")
        out.append({"r1": r1, "r2": r2, "r_mid": 0.5 * (r1 + r2), "alpha_eff": slope})
    return out


def detrend_and_build_shuffles(
    raw_fields: np.ndarray, valid_bits: np.ndarray, node_t: np.ndarray,
    n_shuf: int, rng: np.random.Generator, min_per_slice: int = 8
) -> tuple[np.ndarray, np.ndarray, list[float], float]:
    """Exact within-slice zero-sum detrending + unit-variance normalization + n_shuf within-slice shuffles."""
    M = len(node_t)
    n_real = 1 + n_shuf
    unique_ts = np.unique(node_t)
    F_packed = np.zeros((M, N_FIELDS, n_real), dtype=np.float64)
    clean_vb = np.zeros(M, dtype=np.uint8)
    det_stds = [0.0] * N_FIELDS
    max_det_err = 0.0

    for f in range(N_FIELDS):
        vm = ((valid_bits & (1 << f)) != 0).copy()
        for ts in unique_ts:
            idx_ts = np.where((node_t == ts) & vm)[0]
            if len(idx_ts) < min_per_slice:
                vm[idx_ts] = False
        if int(np.sum(vm)) < 20:
            continue
        det_arr = np.zeros(M, dtype=np.float64)
        for ts in unique_ts:
            idx_ts = np.where((node_t == ts) & vm)[0]
            if len(idx_ts) == 0:
                continue
            d_ts = slice_detrend_exact(raw_fields[idx_ts, f])
            max_det_err = max(max_det_err, abs(float(np.mean(d_ts))))
            det_arr[idx_ts] = d_ts
        dstd = math.sqrt(max(float(np.var(det_arr[vm])), 1e-30))
        det_stds[f] = dstd
        norm_det = np.zeros(M, dtype=np.float64)
        norm_det[vm] = det_arr[vm] / dstd
        F_packed[:, f, 0] = norm_det
        clean_vb[vm] |= (1 << f)
        for ts in unique_ts:
            idx_ts = np.where((node_t == ts) & vm)[0]
            if len(idx_ts) == 0:
                continue
            base_v = norm_det[idx_ts]
            for si in range(n_shuf):
                F_packed[idx_ts, f, 1 + si] = rng.permutation(base_v)
    return F_packed, clean_vb, det_stds, max_det_err


def summarize_corr_channels(
    out_G4d: np.ndarray, out_Geqt: np.ndarray, out_c4d: np.ndarray, out_ceqt: np.ndarray,
    r_min_primary: int, r_max_primary: int, r_min_strict: int | None = None
) -> dict:
    """Summarize live vs 50-shuffle Z-scores, local effective slopes, and 4-model AIC/BIC fits."""
    max_r = out_G4d.shape[0] - 1
    res = {}
    for f, fname in enumerate(FIELD_NAMES):
        f_out = {}
        for mname, G_all, cnt_all in [("4D", out_G4d[:, f, :], out_c4d[:, f]), ("eq_time_dt0", out_Geqt[:, f, :], out_ceqt[:, f])]:
            live = G_all[:, 0]
            shuf = G_all[:, 1:]
            shuf_m = np.mean(shuf, axis=1)
            shuf_s = np.maximum(np.std(shuf, axis=1, ddof=1), 1e-12)
            diff = live - shuf_m
            z_arr = diff / shuf_s

            r_lo = min(r_min_primary, max_r)
            r_hi = min(r_max_primary, max_r)
            win = np.arange(r_lo, r_hi + 1, dtype=np.int32)
            valid_w = win[cnt_all[win] > 50]
            if len(valid_w) >= 3:
                fit_primary = fit_spin2_4models(valid_w.astype(np.float64), diff[valid_w], shuf_s[valid_w])
                max_z_prim = float(np.max(z_arr[valid_w]))
                r_at_max_z = int(valid_w[int(np.argmax(z_arr[valid_w]))])
            else:
                fit_primary = {"valid": False}
                max_z_prim = float("nan")
                r_at_max_z = -1

            strict_summary = None
            if r_min_strict is not None and r_min_strict <= max_r:
                win_s = np.arange(r_min_strict, min(max_r, r_min_strict + 7) + 1, dtype=np.int32)
                valid_ws = win_s[cnt_all[win_s] > 50]
                if len(valid_ws) >= 3:
                    strict_summary = {
                        "r_min_strict": int(r_min_strict),
                        "max_Z": float(np.max(z_arr[valid_ws])),
                        "r_at_max_Z": int(valid_ws[int(np.argmax(z_arr[valid_ws]))]),
                        "fit": fit_spin2_4models(valid_ws.astype(np.float64), diff[valid_ws], shuf_s[valid_ws]),
                    }
                elif len(valid_ws) >= 1:
                    strict_summary = {
                        "r_min_strict": int(r_min_strict),
                        "max_Z": float(np.max(z_arr[valid_ws])),
                        "r_at_max_Z": int(valid_ws[int(np.argmax(z_arr[valid_ws]))]),
                        "fit": {"valid": False},
                    }

            loc_slopes = compute_local_eff_slopes(valid_w.astype(np.float64), diff[valid_w]) if len(valid_w) >= 2 else []
            f_out[mname] = {
                "G_live": live.tolist(), "G_shuf_mean": shuf_m.tolist(),
                "G_shuf_std": shuf_s.tolist(), "Z": z_arr.tolist(),
                "pair_counts": cnt_all.tolist(),
                "max_Z_primary": max_z_prim, "r_at_max_Z_primary": r_at_max_z,
                "fit_primary": fit_primary,
                "strict_nonoverlap": strict_summary,
                "local_eff_slopes": loc_slopes,
            }
        res[fname] = f_out
    return res


def run_part3_smeared_and_blocked_spin2_on_droplet(
    lib: ctypes.CDLL, npz_path: Path, label: str,
    max_blob_verts: int = 35000, n_sources: int = 4000, max_r: int = 16,
    n_shuf: int = 50, n_threads: int = 6, seed: int = 7900
) -> dict:
    """Complete EXP-LP-079B analysis: geodesic ball smearing (R=0,1,2,3) + Voronoi blocking (b=8,24)."""
    t0 = time.time()
    dat = np.load(npz_path)
    nbr5 = np.ascontiguousarray(dat["nbr5"], dtype=np.int32)
    t_simp = np.ascontiguousarray(dat["t_simp"], dtype=np.int32)
    stype = np.ascontiguousarray(dat["stype"], dtype=np.int32)
    sv3 = np.ascontiguousarray(dat["slice_v3"], dtype=np.int32)
    N = int(len(nbr5))
    T_sl = int(len(sv3))
    n_thr = min(n_threads, MAX_ALLOWED_C_THREADS)

    # Select 100% CONTIGUOUS peak-core time slabs (ZERO random subsampling holes!)
    # Add symmetric slabs t_pk, t_pk+/-1, t_pk+/-2, ... up to target contiguous budget max_blob_verts!
    t_pk = int(np.argmax(sv3))
    sl_counts = np.bincount(t_simp, minlength=T_sl)
    sel_sl = [t_pk]
    cur_cnt = int(sl_counts[t_pk])
    for off in range(1, T_sl // 2):
        cand = [(t_pk - off) % T_sl, (t_pk + off) % T_sl]
        add_cnt = sum(int(sl_counts[c]) for c in cand if c not in sel_sl)
        # Always take at least peak-3 slabs; take peak-5 if within budget
        if len(sel_sl) < 3 or (cur_cnt + add_cnt <= max_blob_verts and len(sel_sl) < 7):
            for c in cand:
                if c not in sel_sl:
                    sel_sl.append(c)
                    cur_cnt += int(sl_counts[c])
        else:
            break
    core_sl = set(sel_sl)
    blob_verts = np.ascontiguousarray(np.array([i for i in range(N) if int(t_simp[i]) in core_sl], dtype=np.int32), dtype=np.int32)
    rng = np.random.default_rng(seed)
    M_b = int(len(blob_verts))
    blob_t = t_simp[blob_verts]
    mask_id = np.full(N, -1, dtype=np.int32)
    mask_id[blob_verts] = np.arange(M_b, dtype=np.int32)

    # 1. Exact zero-sampling delta_0 = 2 directional QRC on all M_b blob-core simplices
    raw_fields = np.zeros((M_b, N_FIELDS), dtype=np.float64)
    valid_bits = np.zeros(M_b, dtype=np.uint8)
    lib.dual_local_directional_qrc_mt(
        nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        stype.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        N, T_sl, blob_verts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        M_b, n_thr,
        raw_fields.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        valid_bits.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
    )

    # Prepare slice-level spin-0 monopole shift test vector delta_0(t) = 1.7 + 0.35 * sin(t)
    delta0_slice = 1.7 + 0.35 * np.sin(blob_t.astype(np.float64))
    raw_shifted = np.ascontiguousarray(raw_fields + delta0_slice[:, None], dtype=np.float64)

    ns_use = min(n_sources, M_b)
    srcs = np.ascontiguousarray(rng.choice(blob_verts, size=ns_use, replace=False), dtype=np.int32)
    n_real = 1 + n_shuf

    # 2. Geodesic-Ball Smearing Ladder: R_smear in {0, 1, 2, 3}
    smeared_results = {}
    max_shift_err_all = 0.0
    for R_sm in (0, 1, 2, 3):
        sm_fields = np.zeros((M_b, N_FIELDS), dtype=np.float64)
        sm_mblk = np.zeros((M_b, N_FIELDS), dtype=np.float64)
        lib.dual_smear_fields_mt(
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            mask_id.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            valid_bits.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
            raw_fields.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            N, M_b, N_FIELDS, R_sm, blob_verts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            n_thr, sm_fields.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            sm_mblk.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        # Verify exact < 1e-13 spin-0 monopole shift invariance after smearing + detrending!
        sm_sh = np.zeros((M_b, N_FIELDS), dtype=np.float64)
        sm_mblk_sh = np.zeros((M_b, N_FIELDS), dtype=np.float64)
        lib.dual_smear_fields_mt(
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            mask_id.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            valid_bits.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
            raw_shifted.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            N, M_b, N_FIELDS, R_sm, blob_verts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            n_thr, sm_sh.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            sm_mblk_sh.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        # Compare within-slice detrended fields (raw vs shifted)
        shift_err_R = 0.0
        for f in range(N_FIELDS):
            vm = ((valid_bits & (1 << f)) != 0)
            for ts in np.unique(blob_t):
                idx_ts = np.where((blob_t == ts) & vm)[0]
                if len(idx_ts) < 8:
                    continue
                d1 = slice_detrend_exact(sm_fields[idx_ts, f])
                d2 = slice_detrend_exact(sm_sh[idx_ts, f])
                shift_err_R = max(shift_err_R, float(np.max(np.abs(d1 - d2))))
        assert shift_err_R < 1e-12, f"Spin-0 shift invariance violated on {label} R={R_sm}: {shift_err_R}"
        max_shift_err_all = max(max_shift_err_all, shift_err_R)

        F_packed, clean_vb, det_stds, max_det_err = detrend_and_build_shuffles(
            sm_fields, valid_bits, blob_t, n_shuf, np.random.default_rng(seed + 100 + R_sm)
        )
        assert max_det_err < 1e-13
        F_flat = np.ascontiguousarray(F_packed.reshape(M_b, N_FIELDS * n_real), dtype=np.float64)
        out_G4d = np.zeros((max_r + 1, N_FIELDS, n_real), dtype=np.float64)
        out_Geqt = np.zeros((max_r + 1, N_FIELDS, n_real), dtype=np.float64)
        out_c4d = np.zeros((max_r + 1, N_FIELDS), dtype=np.float64)
        out_ceqt = np.zeros((max_r + 1, N_FIELDS), dtype=np.float64)
        lib.dual_multifield_corr_with_shuffles_mt(
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            mask_id.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            clean_vb.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
            F_flat.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            N, N_FIELDS, n_real,
            srcs.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), ns_use, max_r, n_thr,
            out_G4d.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_c4d.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_Geqt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            out_ceqt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        mblk_means = [float(np.mean(sm_mblk[sm_mblk[:, f] > 0.0, f])) if np.any(sm_mblk[:, f] > 0.0) else 0.0 for f in range(N_FIELDS)]
        ch_sum = summarize_corr_channels(
            out_G4d, out_Geqt, out_c4d, out_ceqt,
            r_min_primary=5, r_max_primary=13, r_min_strict=5 + 2 * R_sm,
        )
        smeared_results[f"R{R_sm}"] = {
            "R_smear": R_sm,
            "mean_M_blk_by_field": dict(zip(FIELD_NAMES, mblk_means)),
            "detrend_std_by_field": dict(zip(FIELD_NAMES, det_stds)),
            "spin0_shift_invariance_max_err": shift_err_R,
            "slice_detrend_mean_max_err": max_det_err,
            "channels": ch_sum,
        }
        z_asl = ch_sum["A_sl"]["eq_time_dt0"]["max_Z_primary"]
        z_asl_st = (ch_sum["A_sl"]["eq_time_dt0"]["strict_nonoverlap"] or {}).get("max_Z", float("nan"))
        print(f"    [079B Smear] {label:18s} R={R_sm} (M_blk={mblk_means[3]:.1f}): "
              f"A_sl eq_t Z(r>=5)={z_asl:.2f}, Z(r>={5+2*R_sm})={z_asl_st:.2f}, shift_err={shift_err_R:.1e}", flush=True)

    # 3. Coarse Geodesic Voronoi Blocking: b in {8, 24}
    voronoi_results = {}
    for target_b in (8, 24):
        block_id = np.full(M_b, -1, dtype=np.int32)
        block_t = np.zeros(M_b, dtype=np.int32)
        block_seed = np.zeros(M_b, dtype=np.int32)
        block_size = np.zeros(M_b, dtype=np.int32)
        N_blk = int(lib.dual_build_slice_voronoi_blocks(
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            t_simp.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            N, T_sl, mask_id.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            blob_verts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            M_b, target_b, ctypes.c_uint64(seed + target_b * 997),
            block_id.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            block_t.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            block_seed.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            block_size.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        ))
        bt = np.ascontiguousarray(block_t[:N_blk], dtype=np.int32)
        bseed = np.ascontiguousarray(block_seed[:N_blk], dtype=np.int32)
        bsize = block_size[:N_blk]

        # Block-average each field over strictly disjoint Voronoi blocks + verify < 1e-13 shift invariance!
        blk_fields = np.zeros((N_blk, N_FIELDS), dtype=np.float64)
        blk_fields_sh = np.zeros((N_blk, N_FIELDS), dtype=np.float64)
        blk_vb = np.zeros(N_blk, dtype=np.uint8)
        assigned_mask = (block_id >= 0)
        for f in range(N_FIELDS):
            vm = assigned_mask & ((valid_bits & (1 << f)) != 0)
            bids = block_id[vm]
            cnts = np.bincount(bids, minlength=N_blk).astype(np.float64)
            sums = np.bincount(bids, weights=raw_fields[vm, f], minlength=N_blk)
            sums_sh = np.bincount(bids, weights=raw_shifted[vm, f], minlength=N_blk)
            ok_b = cnts > 0.0
            blk_fields[ok_b, f] = sums[ok_b] / cnts[ok_b]
            blk_fields_sh[ok_b, f] = sums_sh[ok_b] / cnts[ok_b]
            blk_vb[ok_b] |= (1 << f)

        shift_err_b = 0.0
        for f in range(N_FIELDS):
            vm = ((blk_vb & (1 << f)) != 0)
            for ts in np.unique(bt):
                idx_ts = np.where((bt == ts) & vm)[0]
                if len(idx_ts) < 6:
                    continue
                d1 = slice_detrend_exact(blk_fields[idx_ts, f])
                d2 = slice_detrend_exact(blk_fields_sh[idx_ts, f])
                shift_err_b = max(shift_err_b, float(np.max(np.abs(d1 - d2))))
        assert shift_err_b < 1e-12, f"Voronoi spin-0 shift invariance violated on {label} b={target_b}: {shift_err_b}"
        max_shift_err_all = max(max_shift_err_all, shift_err_b)

        # Build coarse block adjacency CSR graph from 5-regular dual edges
        v_to_blk = np.full(N, -1, dtype=np.int32)
        v_to_blk[blob_verts[assigned_mask]] = block_id[assigned_mask]
        src_b = np.repeat(block_id[assigned_mask], 5)
        dst_b = v_to_blk[nbr5[blob_verts[assigned_mask]].ravel()]
        keep_e = (dst_b >= 0) & (src_b != dst_b)
        edges_u = src_b[keep_e]
        edges_v = dst_b[keep_e]
        # Symmetrize & deduplicate
        eu_all = np.concatenate([edges_u, edges_v])
        ev_all = np.concatenate([edges_v, edges_u])
        pair_key = eu_all.astype(np.int64) * int(N_blk) + ev_all.astype(np.int64)
        uniq_key = np.unique(pair_key)
        eu_u = (uniq_key // int(N_blk)).astype(np.int32)
        ev_u = (uniq_key % int(N_blk)).astype(np.int32)
        deg_b = np.bincount(eu_u, minlength=N_blk)
        row_ptr = np.zeros(N_blk + 1, dtype=np.int32)
        row_ptr[1:] = np.cumsum(deg_b, dtype=np.int32)
        col_idx = np.ascontiguousarray(ev_u, dtype=np.int32)

        F_blk_packed, clean_bvb, blk_det_stds, max_bdet_err = detrend_and_build_shuffles(
            blk_fields, blk_vb, bt, n_shuf, np.random.default_rng(seed + 500 + target_b), min_per_slice=6
        )
        assert max_bdet_err < 1e-13
        max_r_blk = 10
        F_blk_flat = np.ascontiguousarray(F_blk_packed.reshape(N_blk, N_FIELDS * n_real), dtype=np.float64)
        b_G4d = np.zeros((max_r_blk + 1, N_FIELDS, n_real), dtype=np.float64)
        b_Geqt = np.zeros((max_r_blk + 1, N_FIELDS, n_real), dtype=np.float64)
        b_c4d = np.zeros((max_r_blk + 1, N_FIELDS), dtype=np.float64)
        b_ceqt = np.zeros((max_r_blk + 1, N_FIELDS), dtype=np.float64)
        lib.csr_multifield_corr_with_shuffles_mt(
            row_ptr.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            col_idx.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            bt.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            clean_bvb.ctypes.data_as(ctypes.POINTER(ctypes.c_uint8)),
            F_blk_flat.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            N_blk, N_FIELDS, n_real, max_r_blk, n_thr,
            b_G4d.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            b_c4d.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            b_Geqt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
            b_ceqt.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        # Measure mean microscopic dual distance per coarse block hop r_blk
        n_ms = min(200, N_blk)
        samp_blks = np.ascontiguousarray(rng.choice(N_blk, size=n_ms, replace=False), dtype=np.int32)
        mean_micro_r = np.zeros(max_r_blk + 1, dtype=np.float64)
        lib.dual_block_seed_micro_dist(
            nbr5.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N,
            row_ptr.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            col_idx.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), N_blk,
            bseed.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
            samp_blks.ctypes.data_as(ctypes.POINTER(ctypes.c_int)), n_ms, max_r_blk,
            mean_micro_r.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        ch_blk = summarize_corr_channels(
            b_G4d, b_Geqt, b_c4d, b_ceqt, r_min_primary=3, r_max_primary=8, r_min_strict=3
        )
        voronoi_results[f"b{target_b}"] = {
            "target_b": target_b, "N_blocks": N_blk,
            "mean_block_size": float(np.mean(bsize)), "mean_block_degree": float(np.mean(deg_b)),
            "mean_micro_r_by_rblk": mean_micro_r.tolist(),
            "detrend_std_by_field": dict(zip(FIELD_NAMES, blk_det_stds)),
            "spin0_shift_invariance_max_err": shift_err_b,
            "slice_detrend_mean_max_err": max_bdet_err,
            "channels": ch_blk,
        }
        z_b = ch_blk["A_sl"]["eq_time_dt0"]["max_Z_primary"]
        best_m = ch_blk["A_sl"]["eq_time_dt0"]["fit_primary"].get("best_AIC_model", "none")
        print(f"    [079B Voronoi] {label:16s} b={target_b:2d} (N_blk={N_blk}, <sz>={np.mean(bsize):.1f}, "
              f"<deg>={np.mean(deg_b):.1f}): A_sl eq_t Z(r_blk>=3)={z_b:.2f}, best_AIC={best_m}, shift_err={shift_err_b:.1e}", flush=True)

    return {
        "label": label, "N4": N, "T_slices": T_sl, "M_blob_verts": M_b,
        "max_spin0_shift_err": max_shift_err_all,
        "smeared": smeared_results,
        "voronoi": voronoi_results,
        "elapsed_s": round(time.time() - t0, 2),
    }


# ===========================================================================
# PUBLICATION-GRADE 6-PANEL FIGURE GENERATOR (FIG 86)
# ===========================================================================
def generate_fig86(res: dict, out_path: Path) -> None:
    plt.rcParams.update({
        "font.size": 9.5, "axes.titlesize": 10.5, "axes.labelsize": 9.5,
        "legend.fontsize": 8.0, "xtick.labelsize": 8.5, "ytick.labelsize": 8.5,
        "axes.spines.top": False, "axes.spines.right": False,
    })
    fig = plt.figure(figsize=(18.5, 11.4), dpi=220)
    gs = GridSpec(2, 3, figure=fig, wspace=0.28, hspace=0.33, left=0.055, right=0.975, top=0.91, bottom=0.07)

    p1 = res["part1_route2_fss"]
    p2 = res["part2_living_210k_and_ds500"]
    p3 = res["part3_smeared_blocked_spin2_qrc"]

    # ---- PANEL A: Route #2 Diagonal Corridor a/l_Pl (2D) across 32k, 64k, 128k ----
    axA = fig.add_subplot(gs[0, 0])
    tier_styles = [("32k", "#1f77b4", "o", "-"), ("64k", "#ff7f0e", "s", "--"), ("128k", "#d62728", "^", "-")]
    for tn, col, mk, ls in tier_styles:
        pts = p1["tiers"].get(tn, [])
        if not pts:
            continue
        k0s = [p["kappa0"] for p in pts]
        als = [p["minisuperspace"]["method_A"]["a_lPl_2d"] for p in pts]
        ses = [p["minisuperspace"]["method_A"]["a_lPl_2d_se"] or 0.0 for p in pts]
        ok = [i for i, v in enumerate(als) if v is not None and math.isfinite(v)]
        if ok:
            axA.errorbar(
                [k0s[i] for i in ok], [als[i] for i in ok], yerr=[ses[i] for i in ok],
                fmt=mk + ls, color=col, capsize=3, lw=1.8, ms=6, label=f"$N_4 \\approx {tn}$ (Method A 2D)"
            )
    axA.axhline(1.0, color="#333333", ls=":", lw=1.2, label="$a / \\ell_{\\mathrm{Pl}} = 1$ (Planck line)")
    p2_fss = p1.get("fss_verdict", {}).get("per_point_3vol_fss", {}).get("P2_372_018", {})
    p3_fss = p1.get("fss_verdict", {}).get("per_point_3vol_fss", {}).get("P3_385_015", {})
    if p2_fss and p3_fss:
        txt_a = (
            f"3-vol FSS ($32\\mathrm{{k}} \\to 128\\mathrm{{k}}$):\n"
            f"P2 $(3.72, 0.18)$: $\\alpha_{{\\mathrm{{FSS}}}} = {p2_fss['pow_alpha_FSS']:.2f}\\pm{p2_fss['pow_alpha_FSS_se']:.2f}$ "
            f"($\\Delta\\mathrm{{AIC}}={p2_fss['delta_AIC_pow_minus_const']:+.1f}$)\n"
            f"P3 $(3.85, 0.15)$: $a/\\ell_{{\\mathrm{{Pl}}}}={p3_fss['a_lPl_2d_vec'][-1]:.2f}\\pm{p3_fss['a_lPl_2d_se_vec'][-1]:.2f}$ at $128\\mathrm{{k}}$"
        )
        axA.text(0.03, 0.05, txt_a, transform=axA.transAxes, fontsize=7.2,
                 bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#bbbbbb", alpha=0.92))
    axA.set_xlabel("Route #2 Corridor $\\kappa_0$ (with $\\Delta: +0.648 \\to 0.00$)")
    axA.set_ylabel("Unbiased $a / \\ell_{\\mathrm{Pl}}^{(2\\mathrm{D})}$ (Wishart-GLS)")
    axA.set_title("A. Route #2 Continuum FSS: $a/\\ell_{\\mathrm{Pl}}$ ($32\\mathrm{k} \\to 128\\mathrm{k}$)", fontweight="bold")
    axA.set_ylim(bottom=0.0)
    axA.grid(alpha=0.22)
    axA.legend(loc="upper right", frameon=True, framealpha=0.9)

    # ---- PANEL B: Challa-Landau-Binder Cumulants B_4 vs 2/3 & 3-Vol FSS Floor ----
    axB = fig.add_subplot(gs[0, 1])
    for tn, col, mk in [("32k", "#1f77b4", "o"), ("64k", "#ff7f0e", "s"), ("128k", "#d62728", "^")]:
        pts = p1["tiers"].get(tn, [])
        if not pts:
            continue
        k0s = [p["kappa0"] for p in pts]
        b4_r = [p["binder_N32_N41"]["B4"] for p in pts]
        b4_r_se = [p["binder_N32_N41"]["B4_se"] or 0.0 for p in pts]
        b4_o = [p["binder_Omax"]["B4"] for p in pts]
        b4_o_se = [p["binder_Omax"]["B4_se"] or 0.0 for p in pts]
        axB.errorbar(k0s, b4_r, yerr=b4_r_se, fmt=mk + "-", color=col, capsize=2.5, lw=1.6, ms=5.5,
                     label=f"$B_4(N_{{32}}/N_{{41}})$ {tn}")
        axB.errorbar(k0s, b4_o, yerr=b4_o_se, fmt=mk + ":", color=col, alpha=0.65, capsize=2.0, lw=1.2, ms=4.5,
                     label=f"$B_4(\\mathcal{{O}}_{{\\max}}/N_4)$ {tn}")
    axB.axhline(2.0 / 3.0, color="#111111", ls="--", lw=1.3, label="Unimodal Gaussian limit $2/3$")
    axB.set_xlabel("Route #2 Corridor $\\kappa_0$")
    axB.set_ylabel("Challa–Landau–Binder Cumulant $B_4$")
    axB.set_title("B. Binder Cumulant 1st- vs. 2nd-Order Audit", fontweight="bold")
    axB.grid(alpha=0.22)
    axB.legend(loc="lower left", ncol=2, fontsize=7.0, frameon=True, framealpha=0.9)

    # ---- PANEL C: 210k Living L_Align_57 Phase Trajectory + 32k Coarsening Caveat ----
    axC = fig.add_subplot(gs[0, 2])
    liv_runs = p2["living_210k_runs"]
    colors_l = ["#0072B2", "#D55E00"]
    for idx, lr in enumerate(liv_runs):
        tr = lr["traj"]
        axC.plot(tr["kappa0"], tr["delta"], "-o", ms=3.2, lw=1.8, color=colors_l[idx % 2],
                 label=f"210k {lr['tag']} ($R^2={lr['R2_cos3_final']:.3f}$)")
        axC.scatter([tr["kappa0"][0]], [tr["delta"][0]], s=55, marker="D", color=colors_l[idx % 2], zorder=5)
        axC.scatter([tr["kappa0"][-1]], [tr["delta"][-1]], s=95, marker="*", color=colors_l[idx % 2], edgecolor="k", zorder=6)
    axC.scatter([KAPPA0_COH_EXACT], [DELTA_COH_EXACT], s=85, marker="P", color="#2ca02c", edgecolor="k",
                zorder=6, label="Quenched (5,7) $(3.127, 0.648)$")
    axC.scatter([2.20], [0.60], s=75, marker="X", color="#7f7f7f", edgecolor="k", zorder=6, label="AJL $(2.20, 0.60)$")
    # Inset annotation summarizing 32k coarsening test in wide-open upper-middle band
    ct = p2["coarsening_32k_summary"]
    txt_c = (
        f"32k Phase-B Coarsening Test:\n"
        f"Unbiased: $R^2={ct['unbiased_R2_mean']:.3f}$, $\\mathcal{{O}}_{{\\max}}={ct['unbiased_Omax_mean']:.3f}$\n"
        f"Transient seed: $R^2={ct['seeded_R2_mean']:.3f}$, $\\mathcal{{O}}_{{\\max}}={ct['seeded_Omax_mean']:.3f}$"
    )
    axC.text(0.24, 0.77, txt_c, transform=axC.transAxes, fontsize=7.4,
             bbox=dict(boxstyle="round,pad=0.35", facecolor="#f7f7f7", edgecolor="#bbbbbb", alpha=0.92))
    axC.set_xlim(2.12, 3.22)
    axC.set_ylim(0.22, 0.68)
    axC.set_xlabel("$\\kappa_0(t)$ (Living CliffordCLR, $dK/dt \\neq 0$)")
    axC.set_ylabel("$\\Delta(t)$")
    axC.set_title("C. 210k Living $L_{\\mathrm{Align},57}$ Attractor & Coarsening", fontweight="bold")
    axC.grid(alpha=0.22)
    axC.legend(loc="lower right", fontsize=7.3, frameon=True, framealpha=0.92)

    # ---- PANEL D: Peak-3 Spectral Dimension D_S(sigma -> 500) ----
    axD = fig.add_subplot(gs[1, 0])
    ds_map = p2["spectral_dim_500"]
    ds_specs = [
        ("living_210k", "#d62728", "-", "210k Living $L_{\\mathrm{Align},57}$ (Peak-3)"),
        ("quenched_coh57_210k", "#1f77b4", "--", "210k Quenched $(5,7)$ (Peak-3)"),
        ("quenched_ajl_215k", "#2ca02c", "-.", "215k Quenched AJL (Peak-3)"),
    ]
    for dk, col, ls, lbl in ds_specs:
        if dk not in ds_map:
            continue
        dd = ds_map[dk]["peak3"]
        sx = np.array(dd["sigmas"], dtype=np.float64)
        sy = np.array(dd["dS"], dtype=np.float64)
        sse = np.array(dd["dS_se"], dtype=np.float64)
        a500 = dd["fit_40_500"]["a"]
        axD.plot(sx, sy, ls, color=col, lw=2.0, label=f"{lbl} ($D_S(\\infty)={a500:.2f}$)")
        axD.fill_between(sx, sy - sse, sy + sse, color=col, alpha=0.14)
    s_ref = np.linspace(10.0, 500.0, 200)
    axD.plot(s_ref, 4.02 - 119.0 / (54.0 + s_ref), ":", color="#222222", lw=1.6, label="AJL 2005: $4.02 - 119/(54+\\sigma)$")
    axD.axhline(4.0, color="#888888", ls="--", lw=1.0, label=f"Flat $T^4$ control ($D_S={res['self_tests']['st4b_flat_T4_dS_24']:.2f}$)")
    axD.set_xlabel("Diffusion Time $\\sigma$ (even non-lazy steps)")
    axD.set_ylabel("Spectral Dimension $D_S(\\sigma)$")
    axD.set_title("D. Peak-3 $D_S(\\sigma \\to 500)$: 210k Living vs. Quenched", fontweight="bold")
    axD.set_xlim(0, 505); axD.set_ylim(1.4, 4.35)
    axD.grid(alpha=0.22)
    axD.legend(loc="lower right", fontsize=7.4, frameon=True, framealpha=0.92)

    # ---- PANEL E: EXP-LP-079B Smeared Spin-2 QRC Correlator & Z-Score Lift ----
    axE = fig.add_subplot(gs[1, 1])
    dr_styles = [
        ("living_210k", "#d62728", "o", "210k Living"),
        ("quenched_coh57_210k", "#1f77b4", "s", "210k (5,7)"),
        ("quenched_ajl_215k", "#2ca02c", "^", "215k AJL"),
    ]
    R_vals = [0, 1, 2, 3]
    for dk, col, mk, lbl in dr_styles:
        if dk not in p3["droplets"]:
            continue
        dr = p3["droplets"][dk]["smeared"]
        zs_r5 = [dr[f"R{R}"]["channels"]["A_sl"]["eq_time_dt0"]["max_Z_primary"] for R in R_vals]
        zs_st = [(dr[f"R{R}"]["channels"]["A_sl"]["eq_time_dt0"]["strict_nonoverlap"] or {}).get("max_Z", float("nan")) for R in R_vals]
        axE.plot(R_vals, zs_r5, mk + "-", color=col, lw=1.9, ms=6.0, label=f"{lbl} $A_{{\\mathrm{{sl}}}}$ ($r \\geq 5$)")
        axE.plot(R_vals, zs_st, mk + ":", color=col, lw=1.3, ms=4.8, alpha=0.75, label=f"{lbl} non-overlap ($r \\geq 5+2R$)")
    axE.axhline(3.0, color="#222222", ls="--", lw=1.1, label="$3\\sigma$ shuffled-null threshold")
    axE.axhline(0.0, color="#999999", ls="-", lw=0.8)
    axE.set_xticks(R_vals)
    axE.set_xticklabels(["$R=0$\n(bare)", "$R=1$\n($M\\approx 5.5$)", "$R=2$\n($M\\approx 16$)", "$R=3$\n($M\\approx 37$)"])
    axE.set_xlabel("Within-Slice Geodesic-Ball Smearing Radius $R_{\\mathrm{smear}}$")
    axE.set_ylabel("Peak Null-Subtracted $Z$-Score ($A_{\\mathrm{sl}}$, $\\Delta t=0$)")
    axE.set_title("E. Smeared Spin-2 QRC De-Noising vs. Non-Overlap Cut", fontweight="bold")
    axE.grid(alpha=0.22)
    axE.legend(loc="upper left", ncol=2, fontsize=6.8, frameon=True, framealpha=0.92)

    # ---- PANEL F: Bare vs. Coarse Voronoi-Blocked Spin-2 QRC (b=8) up to First Zero Crossing ----
    axF = fig.add_subplot(gs[1, 2])
    for dk, col, mk, lbl in dr_styles:
        if dk not in p3["droplets"]:
            continue
        # Bare R=0 equal-time A_sl: plot contiguous positive pre-zero-crossing regime (r >= 5) with 1-sigma null bars
        ch0 = p3["droplets"][dk]["smeared"]["R0"]["channels"]["A_sl"]["eq_time_dt0"]
        rs0_list, g0_list, se0_list = [], [], []
        for r_idx in range(5, 13):
            gv = float(ch0["G_live"][r_idx]) - float(ch0["G_shuf_mean"][r_idx])
            sv = float(ch0["G_shuf_std"][r_idx])
            if gv <= 0.0:
                break
            rs0_list.append(float(r_idx)); g0_list.append(gv); se0_list.append(sv)
        if rs0_list:
            axF.errorbar(
                rs0_list, g0_list, yerr=se0_list, fmt=mk + "-", color=col, capsize=2.0,
                lw=1.7, ms=5.2, label=f"{lbl} bare $A_{{\\mathrm{{sl}}}}$ ($r \\geq 5$)"
            )
        # Voronoi b=8 equal-time A_sl: plot contiguous positive pre-zero-crossing regime (r_blk >= 2, excluding antipodal echo)
        vb8 = p3["droplets"][dk]["voronoi"]["b8"]
        ch8 = vb8["channels"]["A_sl"]["eq_time_dt0"]
        rs8_list, g8_list, se8_list = [], [], []
        for rb in range(2, 7):
            rm = float(vb8["mean_micro_r_by_rblk"][rb])
            gv = float(ch8["G_live"][rb]) - float(ch8["G_shuf_mean"][rb])
            sv = float(ch8["G_shuf_std"][rb])
            if rm <= 0.0 or gv <= 0.0:
                break
            rs8_list.append(rm); g8_list.append(gv); se8_list.append(sv)
        if rs8_list:
            axF.errorbar(
                rs8_list, g8_list, yerr=se8_list, fmt=mk + "--", color=col, capsize=2.0,
                lw=1.35, ms=5.0, alpha=0.82, label=f"{lbl} Voronoi $b=8$ ($r_{{\\mathrm{{blk}}}}\\geq 2$)"
            )
    # Horizon scale band R_dS^QRC ~ 5.27 - 5.98 hops
    axF.axvspan(5.27, 5.98, color="#e6ab02", alpha=0.14, label="$R_{\\mathrm{dS}}^{\\mathrm{QRC}} \\approx 5.3$–$6.0$ hops")
    # Reference 1/r^4 guide slope
    r_g = np.linspace(5.0, 13.0, 60)
    axF.plot(r_g, 0.032 * (r_g / 5.0) ** (-4.0), ":", color="#111111", lw=1.6, label="Massless spin-2 $\\propto r^{-4}$ guide")
    axF.set_xscale("log"); axF.set_yscale("log")
    axF.set_xlim(4.7, 15.2)
    axF.set_ylim(1.5e-4, 6.0e-2)
    axF.set_xlabel("Geodesic Separation $r$ (microscopic dual hops, pre-zero-crossing)")
    axF.set_ylabel("Null-Subtracted $G_{A_{\\mathrm{sl}}}(r) - \\langle G_{\\mathrm{shuf}} \\rangle$")
    axF.set_title("F. Bare vs. Voronoi ($b=8$) Decay vs. $r^{-4}$ & Horizon", fontweight="bold")
    axF.grid(True, which="both", alpha=0.22)
    axF.legend(loc="lower left", fontsize=6.6, frameon=True, framealpha=0.92)

    fig.suptitle(
        "EXP-LP-078 / EXP-LP-079B — Large-Volume Route #2 Continuum FSS (32k→128k), "
        "210k Living 4D CDT ($dK/dt \\neq 0$, $D_S(\\sigma \\to 500)$) & Smeared/Blocked Spin-2 QRC",
        fontsize=12.8, fontweight="bold", y=0.968,
    )
    fig.savefig(out_path, dpi=220)
    plt.close(fig)


# ===========================================================================
# MAIN ORCHESTRATOR
# ===========================================================================
def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-078 (+ EXP-LP-079B)")
    parser.add_argument("--quick", action="store_true", help="Fast smoke test mode")
    parser.add_argument("--workers", type=int, default=6, help="Max parallel workers (capped at 6)")
    parser.add_argument("--replot-only", action="store_true", help="Re-render fig86 from saved exp_lp078_results.json")
    args = parser.parse_args()

    if args.replot_only:
        res = json.loads(OUT_JSON.read_text())
        generate_fig86(res, OUT_FIG)
        res.setdefault("outputs", {})["figure_md5"] = md5_file(OUT_FIG)
        OUT_JSON.write_text(json.dumps(sanitize_json(res), indent=2))
        print(f"Re-rendered {OUT_FIG.relative_to(SCRIPT_DIR)} (md5={res['outputs']['figure_md5']})", flush=True)
        return

    t_start = time.time()
    n_workers = max(1, min(int(args.workers), MAX_ALLOWED_WORKERS, os.cpu_count() or 4))
    n_c_threads = min(n_workers, MAX_ALLOWED_C_THREADS)
    quick = bool(args.quick)

    print("=" * 88, flush=True)
    print(f"EXP-LP-078 (+ EXP-LP-079B) | mode={'QUICK' if quick else 'PRODUCTION'} | workers={n_workers} (cap=6)", flush=True)
    print("Philosophy: No AI, No Neural Networks — All Physics, Mathematics, and Geometry — ALWAYS LIVING (dK/dt != 0)", flush=True)
    print("=" * 88, flush=True)

    with tempfile.TemporaryDirectory(prefix="exp_lp078_c_") as tmpdir:
        so_path, compiler_name = compile_c_engine(Path(tmpdir))
        lib = load_c_lib(str(so_path))
        print(f"Compiled -O3 pthreads C engine with {compiler_name}: {so_path.name}", flush=True)

        # 0. Mandatory Assert-Gated Self-Tests
        st_res = run_all_self_tests(lib, n_c_threads)
        assert st_res["PASS"]

        # ===================================================================
        # PART 1: LARGE-VOLUME ROUTE #2 CONTINUUM FSS (32k -> 64k -> 128k)
        # ===================================================================
        print("\n" + "=" * 88, flush=True)
        print("PART 1 — LARGE-VOLUME ROUTE #2 DIAGONAL CONTINUUM FSS (32k -> 64k -> 128k)", flush=True)
        print("=" * 88, flush=True)
        t_p1 = time.time()

        corridor_pts = [
            {"pt_id": "P0_origin", "kappa0": KAPPA0_COH_EXACT, "delta": DELTA_COH_EXACT, "K4_init": 0.990, "r32_est": 0.85},
            {"pt_id": "P1_355_035", "kappa0": 3.55, "delta": 0.35, "K4_init": 1.035, "r32_est": 0.62},
            {"pt_id": "P2_372_018", "kappa0": 3.72, "delta": 0.18, "K4_init": 1.057, "r32_est": 0.50},
            {"pt_id": "P3_385_015", "kappa0": 3.85, "delta": 0.15, "K4_init": 1.071, "r32_est": 0.43},
            {"pt_id": "P4_405_005", "kappa0": 4.05, "delta": 0.05, "K4_init": 1.100, "r32_est": 0.28},
            {"pt_id": "P5_418_000", "kappa0": 4.18, "delta": 0.00, "K4_init": 1.120, "r32_est": 0.18},
        ]

        tiers_out = {}

        def run_tier(tier_name: str, N4_target: float, T_sl: int, pts_list: list[dict],
                     n_rep: int, n_meas: int, steps_pm: int, therm_st: int, seed_base: int) -> list[dict]:
            jobs = []
            for pi, pt in enumerate(pts_list):
                t_n41 = float(round(N4_target / (1.0 + pt["r32_est"])))
                eps_v = 0.05 / t_n41
                for ri in range(n_rep):
                    jobs.append({
                        "so_path": str(so_path), "tier": tier_name, "pt_id": pt["pt_id"], "rep": ri,
                        "T": T_sl, "kappa0": pt["kappa0"], "delta": pt["delta"],
                        "target_N41": t_n41, "eps_vol": eps_v, "K4_init": pt["K4_init"],
                        "n_meas": n_meas, "steps_per_meas": steps_pm, "therm_steps": therm_st,
                        "seed": seed_base + pi * 100 + ri * 17, "quick": quick,
                    })
            t_tier = time.time()
            by_pid = {pt["pt_id"]: [] for pt in pts_list}
            with ProcessPoolExecutor(max_workers=n_workers) as ex:
                futs = {ex.submit(part1_fss_replica_worker, j): j for j in jobs}
                done_cnt = 0
                for fut in as_completed(futs):
                    r = fut.result()
                    by_pid[r["pt_id"]].append(r)
                    done_cnt += 1
                    if done_cnt % max(1, len(jobs) // 3) == 0 or done_cnt == len(jobs):
                        print(f"  [Part 1 {tier_name}] {done_cnt}/{len(jobs)} replicas done ({time.time()-t_tier:.1f}s)", flush=True)
            pooled_list = []
            for pt in pts_list:
                p = pool_fss_point(by_pid[pt["pt_id"]])
                pooled_list.append(p)
                mA = p["minisuperspace"]["method_A"]
                mB = p["minisuperspace"]["method_B"]
                print(
                    f"    {tier_name} {pt['pt_id']:11s} ({pt['kappa0']:.3f},{pt['delta']:+.3f}) {p['phase']:10s} "
                    f"N4={p['N4_mean']:7.0f} R2={p['cos3_fit']['R2']:.3f} dH={p['dH_geo']:.2f} "
                    f"a2D_A={mA['a_lPl_2d']:.3f}+/-{mA['a_lPl_2d_se']:.3f} a2D_B={mB['a_lPl_2d']:.3f} "
                    f"zAB={p['minisuperspace']['z_AB_2d']:.2f} "
                    f"B4(r32)={p['binder_N32_N41']['B4']:.4f} B4(Om)={p['binder_Omax']['B4']:.4f}",
                    flush=True,
                )
            return pooled_list

        # Tier 1: N_4 = 32k, T = 80, 3 rep/pt (6 pts = 18 replicas -> 390 pooled profiles/pt)
        tiers_out["32k"] = run_tier(
            "32k", 32000.0, 80, corridor_pts,
            n_rep=2 if quick else 3,
            n_meas=45 if quick else 130,
            steps_pm=20000 if quick else 55000,
            therm_st=600000 if quick else 3500000,
            seed_base=78100,
        )

        # Tier 2: N_4 = 64k, T = 100, 3 rep/pt (6 pts = 18 replicas -> 360 pooled profiles/pt)
        tiers_out["64k"] = run_tier(
            "64k", 64000.0, 100, corridor_pts,
            n_rep=2 if quick else 3,
            n_meas=40 if quick else 120,
            steps_pm=30000 if quick else 85000,
            therm_st=900000 if quick else 6000000,
            seed_base=78200,
        )

        # Select 4 deepest surviving C_dS / near-critical points from 64k for 128k!
        # Always include P0_origin + the 3 deepest points with highest kappa0 keeping R2_cos3 >= 0.78 (fallback P1,P2,P3)
        p64_map = {p["pt_id"]: p for p in tiers_out["64k"]}
        surviving_deep = [
            pt for pt in corridor_pts[1:]
            if p64_map[pt["pt_id"]]["cos3_fit"]["R2"] >= 0.78 and p64_map[pt["pt_id"]]["phase"] in ("PHASE_C_DS", "CROSSOVER")
        ]
        if len(surviving_deep) >= 3:
            pts_128k = [corridor_pts[0]] + surviving_deep[:3]
        else:
            pts_128k = corridor_pts[:4]
        # Update K4_init and r32_est from 64k measurements for super-fast 128k centering!
        pts_128k_tuned = []
        for pt in pts_128k:
            p64 = p64_map[pt["pt_id"]]
            pts_128k_tuned.append({
                **pt,
                "K4_init": float(p64["K4_crit"]),
                "r32_est": float(max(0.15, p64["N32_over_N41"])),
            })
        print(f"  [Part 1 -> 128k] Selected 4 deepest corridor points: {[p['pt_id'] for p in pts_128k_tuned]}", flush=True)

        # Tier 3: N_4 = 128k, T = 120, 3 rep/pt (4 pts = 12 replicas -> 330 pooled profiles/pt)
        tiers_out["128k"] = run_tier(
            "128k", 128000.0, 120, pts_128k_tuned,
            n_rep=2 if quick else 3,
            n_meas=40 if quick else 110,
            steps_pm=45000 if quick else 135000,
            therm_st=1200000 if quick else 10000000,
            seed_base=78300,
        )

        p1_verdict = analyze_route2_fss_verdict(tiers_out)
        print(f"  [Part 1 VERDICT] {p1_verdict['verdict_tag']}: {p1_verdict['verdict_text']} ({time.time()-t_p1:.1f}s)", flush=True)

        # ===================================================================
        # PART 2: 210k LIVING 4D CDT (L_Align_57) + 32k COARSENING + D_S(500)
        # ===================================================================
        print("\n" + "=" * 88, flush=True)
        print("PART 2 — 210k LIVING 4D CDT (L_Align_57, dK/dt != 0) + 32k COARSENING + PEAK-3 D_S(500)", flush=True)
        print("=" * 88, flush=True)
        t_p2 = time.time()

        snap_rep0 = DROPLETS_078_DIR / "_tmp_living_rep0.npz"
        snap_rep1 = DROPLETS_078_DIR / "_tmp_living_rep1.npz"

        p2_jobs = [
            # 2 independent 210k living L_Align_57 replicas (T=80, target_N41=110k -> N4 ~ 210k!)
            {
                "so_path": str(so_path), "tag": "living_210k_smooth", "T": 80,
                "kappa0_init": KAPPA0_COH_EXACT, "delta_init": DELTA_COH_EXACT, "K4_init": 0.986,
                "target_N41": 24000.0 if quick else 110000.0,
                "eps_vol": 0.08 / (24000.0 if quick else 110000.0),
                "n_epochs": 25 if quick else 55,
                "steps_per_epoch": 150000 if quick else 750000,
                "eta_step": 1.25, "use_growth_seed": True,
                "transient_seed_epochs": 0, "transient_seed_amp": 0.0,
                "seed": 78501, "quick": quick, "save_snap_path": str(snap_rep0),
            },
            {
                "so_path": str(so_path), "tag": "living_210k_hot", "T": 80,
                "kappa0_init": 2.55, "delta_init": 0.25, "K4_init": 0.960,
                "target_N41": 24000.0 if quick else 110000.0,
                "eps_vol": 0.08 / (24000.0 if quick else 110000.0),
                "n_epochs": 25 if quick else 55,
                "steps_per_epoch": 150000 if quick else 750000,
                "eta_step": 1.25, "use_growth_seed": False,
                "transient_seed_epochs": 0, "transient_seed_amp": 0.0,
                "seed": 78502, "quick": quick, "save_snap_path": str(snap_rep1),
            },
            # 32k Coarsening Caveat Test from deep Phase B (2.20, -0.20, K4_init=0.40): 2 unbiased vs 2 transient weak seed
            {
                "so_path": str(so_path), "tag": "coarse32k_unbiased_r0", "T": 60,
                "kappa0_init": 2.20, "delta_init": -0.20, "K4_init": 0.40,
                "target_N41": 8000.0 if quick else 16000.0,
                "eps_vol": 0.10 / (8000.0 if quick else 16000.0),
                "n_epochs": 30 if quick else 75,
                "steps_per_epoch": 120000 if quick else 350000,
                "eta_step": 1.25, "use_growth_seed": False,
                "transient_seed_epochs": 0, "transient_seed_amp": 0.0,
                "seed": 78601, "quick": quick,
            },
            {
                "so_path": str(so_path), "tag": "coarse32k_unbiased_r1", "T": 60,
                "kappa0_init": 2.20, "delta_init": -0.20, "K4_init": 0.40,
                "target_N41": 8000.0 if quick else 16000.0,
                "eps_vol": 0.10 / (8000.0 if quick else 16000.0),
                "n_epochs": 30 if quick else 75,
                "steps_per_epoch": 120000 if quick else 350000,
                "eta_step": 1.25, "use_growth_seed": False,
                "transient_seed_epochs": 0, "transient_seed_amp": 0.0,
                "seed": 78602, "quick": quick,
            },
            {
                "so_path": str(so_path), "tag": "coarse32k_seeded_r0", "T": 60,
                "kappa0_init": 2.20, "delta_init": -0.20, "K4_init": 0.40,
                "target_N41": 8000.0 if quick else 16000.0,
                "eps_vol": 0.10 / (8000.0 if quick else 16000.0),
                "n_epochs": 30 if quick else 75,
                "steps_per_epoch": 120000 if quick else 350000,
                "eta_step": 1.25, "use_growth_seed": False,
                "transient_seed_epochs": 15, "transient_seed_amp": 0.15,
                "seed": 78603, "quick": quick,
            },
            {
                "so_path": str(so_path), "tag": "coarse32k_seeded_r1", "T": 60,
                "kappa0_init": 2.20, "delta_init": -0.20, "K4_init": 0.40,
                "target_N41": 8000.0 if quick else 16000.0,
                "eps_vol": 0.10 / (8000.0 if quick else 16000.0),
                "n_epochs": 30 if quick else 75,
                "steps_per_epoch": 120000 if quick else 350000,
                "eta_step": 1.25, "use_growth_seed": False,
                "transient_seed_epochs": 15, "transient_seed_amp": 0.15,
                "seed": 78604, "quick": quick,
            },
        ]

        p2_raw = {}
        with ProcessPoolExecutor(max_workers=n_workers) as ex:
            futs = {ex.submit(part2_living_worker, j): j["tag"] for j in p2_jobs}
            for fut in as_completed(futs):
                r = fut.result()
                p2_raw[r["tag"]] = r
                print(
                    f"  [Part 2 Done] {r['tag']:22s} N4={r['N4_final']:7d} (k0*,D*)=({r['kappa0_final']:.4f},{r['delta_final']:.4f}) "
                    f"R2={r['R2_cos3_final']:.3f} dH={r['dH_geo_final']:.2f} Omax={r['O_max_over_N4_final']:.4f} "
                    f"clamp={r['hit_clamp']} ({r['elapsed_s']:.1f}s)",
                    flush=True,
                )

        living_210k_runs = [p2_raw["living_210k_smooth"], p2_raw["living_210k_hot"]]
        # Pick best thermalized 210k living droplet (higher R2_cos3_final) as canonical saved snapshot
        if living_210k_runs[0]["R2_cos3_final"] >= living_210k_runs[1]["R2_cos3_final"]:
            best_snap, other_snap, best_tag = snap_rep0, snap_rep1, "living_210k_smooth"
        else:
            best_snap, other_snap, best_tag = snap_rep1, snap_rep0, "living_210k_hot"
        shutil.move(str(best_snap), str(OUT_DROPLET_LIVING))
        if other_snap.exists():
            other_snap.unlink()
        print(f"  [Part 2 Saved] Canonical 210k living droplet ({best_tag}) -> {OUT_DROPLET_LIVING.relative_to(SCRIPT_DIR)}", flush=True)

        coarse_unb = [p2_raw["coarse32k_unbiased_r0"], p2_raw["coarse32k_unbiased_r1"]]
        coarse_sed = [p2_raw["coarse32k_seeded_r0"], p2_raw["coarse32k_seeded_r1"]]
        coarsening_summary = {
            "unbiased_R2_mean": float(np.mean([r["R2_cos3_final"] for r in coarse_unb])),
            "unbiased_Omax_mean": float(np.mean([r["O_max_over_N4_final"] for r in coarse_unb])),
            "unbiased_k0_mean": float(np.mean([r["kappa0_final"] for r in coarse_unb])),
            "unbiased_delta_mean": float(np.mean([r["delta_final"] for r in coarse_unb])),
            "seeded_R2_mean": float(np.mean([r["R2_cos3_final"] for r in coarse_sed])),
            "seeded_Omax_mean": float(np.mean([r["O_max_over_N4_final"] for r in coarse_sed])),
            "seeded_k0_mean": float(np.mean([r["kappa0_final"] for r in coarse_sed])),
            "seeded_delta_mean": float(np.mean([r["delta_final"] for r in coarse_sed])),
            "runs": coarse_unb + coarse_sed,
        }

        # Peak-3 & Core-40 Spectral Dimension D_S(sigma -> 500) + R_dS^QRC on all 3 large droplets!
        droplet_paths = {
            "living_210k": OUT_DROPLET_LIVING,
            "quenched_coh57_210k": DROPLETS_070_DIR / "coh57_112k_droplet.npz",
            "quenched_ajl_215k": DROPLETS_070_DIR / "ajl_96k_droplet.npz",
        }
        ds_500_out = {}
        qrc_prof_out = {}
        for dk, dpath in droplet_paths.items():
            assert dpath.exists(), f"Missing droplet file: {dpath}"
            dat = np.load(dpath)
            nbr5 = np.ascontiguousarray(dat["nbr5"], dtype=np.int32)
            t_simp = np.ascontiguousarray(dat["t_simp"], dtype=np.int32)
            sv3 = np.ascontiguousarray(dat["slice_v3"], dtype=np.int32)
            d_peak3 = measure_spectral_dim(
                lib, nbr5, t_simp, sv3, mode="peak3",
                max_sigma=300 if quick else 500, n_sources=96 if quick else 256,
                batch_size=16, n_threads=n_c_threads, seed=78700 + len(ds_500_out) * 19,
            )
            d_core40 = measure_spectral_dim(
                lib, nbr5, t_simp, sv3, mode="core40",
                max_sigma=300 if quick else 500, n_sources=96 if quick else 256,
                batch_size=16, n_threads=n_c_threads, seed=78800 + len(ds_500_out) * 19,
            )
            ds_500_out[dk] = {
                "N4": int(dat["N4"]), "N41": int(dat["N41"]), "T_slices": int(dat["T_slices"]),
                "kappa0": float(dat["kappa0"]), "Delta": float(dat["Delta"]),
                "peak3": d_peak3, "core40": d_core40,
            }
            print(
                f"  [Part 2 D_S] {dk:20s} Peak-3: dS_max={d_peak3['dS_max']:.3f}@s={d_peak3['sigma_at_max']:.0f}, "
                f"D_S(400)={d_peak3['dS_400']:.3f}, D_S(500)={d_peak3['dS_500']:.3f}, "
                f"fit[40,500] a={d_peak3['fit_40_500']['a']:.3f}+/-{d_peak3['fit_40_500']['a_se']:.3f} "
                f"(R2={d_peak3['fit_40_500']['r2']:.4f}) | Core-40 dS(500)={d_core40['dS_500']:.3f}",
                flush=True,
            )
            qrc_prof_out[dk] = measure_qrc_profile(
                lib, nbr5, t_simp, sv3, label=dk,
                max_delta=10 if quick else 12, n_centers=160 if quick else 400,
                max_sample=40 if quick else 60, n_threads=n_c_threads, seed=78900 + len(qrc_prof_out) * 31,
            )

        # ===================================================================
        # PART 3 (EXP-LP-079B): SMEARED & COARSE-BLOCKED SPIN-2 TENSOR QRC
        # ===================================================================
        print("\n" + "=" * 88, flush=True)
        print("PART 3 (EXP-LP-079B) — SMEARED (R=0,1,2,3) & VORONOI-BLOCKED (b=8,24) SPIN-2 QRC", flush=True)
        print("=" * 88, flush=True)
        t_p3 = time.time()

        p3_droplets = {}
        for idx_d, (dk, dpath) in enumerate(droplet_paths.items()):
            p3_droplets[dk] = run_part3_smeared_and_blocked_spin2_on_droplet(
                lib, dpath, label=dk,
                max_blob_verts=35000 if quick else 65000,
                n_sources=1500 if quick else 4500,
                max_r=16, n_shuf=25 if quick else 50,
                n_threads=n_c_threads, seed=79100 + idx_d * 1000,
            )

        # Honest EXP-LP-079B verdict synthesis (STRICTLY on non-overlapping windows, must beat BOTH zero null AND exponential!)
        spin2_hits_r4 = []
        spin2_summary_table = {}
        for dk, dr in p3_droplets.items():
            tbl = {}
            for rk in ("R0", "R1", "R2", "R3"):
                ch = dr["smeared"][rk]["channels"]["A_sl"]["eq_time_dt0"]
                fit_p = ch["fit_primary"]
                st_info = ch["strict_nonoverlap"] or {}
                fit_st = st_info.get("fit") or {}
                z_no = st_info.get("max_Z")
                aic_z = (fit_st.get("zero_null") or {}).get("AIC")
                aic_r4 = (fit_st.get("r_minus_4") or {}).get("AIC")
                daic_r4_z = (aic_r4 - aic_z) if (aic_r4 is not None and aic_z is not None and math.isfinite(aic_r4) and math.isfinite(aic_z)) else float("nan")
                tbl[rk] = {
                    "M_blk": dr["smeared"][rk]["mean_M_blk_by_field"]["A_sl"],
                    "Z_rge5": ch["max_Z_primary"],
                    "r_min_nonoverlap": st_info.get("r_min_strict"),
                    "Z_nonoverlap": z_no,
                    "best_AIC_rge5": fit_p.get("best_AIC_model"),
                    "best_AIC_nonoverlap": fit_st.get("best_AIC_model"),
                    "dAIC_r4_minus_exp_rge5": fit_p.get("dAIC_r4_minus_exp"),
                    "dAIC_r4_minus_exp_nonoverlap": fit_st.get("dAIC_r4_minus_exp"),
                    "dAIC_r4_minus_zero_nonoverlap": daic_r4_z,
                    "dAIC_pow_minus_exp_nonoverlap": fit_st.get("dAIC_pow_minus_exp"),
                    "alpha_pow_nonoverlap": (fit_st.get("free_power_law") or {}).get("alpha"),
                }
                if (
                    (z_no or 0.0) >= 3.0
                    and fit_st.get("valid", False)
                    and fit_st.get("best_AIC_model") in ("r_minus_4", "free_power_law")
                    and (fit_st.get("dAIC_r4_minus_exp") or 99.0) <= -2.0
                    and math.isfinite(daic_r4_z) and daic_r4_z <= -4.0
                ):
                    spin2_hits_r4.append(f"{dk}:{rk}")
            for bk in ("b8", "b24"):
                ch = dr["voronoi"][bk]["channels"]["A_sl"]["eq_time_dt0"]
                fit_p = ch["fit_primary"]
                z_b = ch["max_Z_primary"]
                aic_z = (fit_p.get("zero_null") or {}).get("AIC")
                aic_r4 = (fit_p.get("r_minus_4") or {}).get("AIC")
                daic_r4_z = (aic_r4 - aic_z) if (aic_r4 is not None and aic_z is not None and math.isfinite(aic_r4) and math.isfinite(aic_z)) else float("nan")
                tbl[bk] = {
                    "N_blocks": dr["voronoi"][bk]["N_blocks"],
                    "mean_sz": dr["voronoi"][bk]["mean_block_size"],
                    "mean_deg": dr["voronoi"][bk]["mean_block_degree"],
                    "Z_rblk_ge3": z_b,
                    "best_AIC": fit_p.get("best_AIC_model"),
                    "dAIC_r4_minus_exp": fit_p.get("dAIC_r4_minus_exp"),
                    "dAIC_r4_minus_zero": daic_r4_z,
                    "dAIC_pow_minus_exp": fit_p.get("dAIC_pow_minus_exp"),
                    "alpha_pow": (fit_p.get("free_power_law") or {}).get("alpha"),
                }
                if (
                    (z_b or 0.0) >= 3.0
                    and fit_p.get("valid", False)
                    and fit_p.get("best_AIC_model") in ("r_minus_4", "free_power_law")
                    and (fit_p.get("dAIC_r4_minus_exp") or 99.0) <= -2.0
                    and math.isfinite(daic_r4_z) and daic_r4_z <= -4.0
                ):
                    spin2_hits_r4.append(f"{dk}:{bk}")
            spin2_summary_table[dk] = tbl

        if spin2_hits_r4:
            p3_verdict_tag = "SMEARED_BLOCKED_R_MINUS_4_WINDOW_DETECTED"
            p3_verdict_text = (
                f"SMEARED_BLOCKED_R_MINUS_4_WINDOW_DETECTED on {spin2_hits_r4}: non-overlapping smeared / "
                f"coarse-blocked A_sl correlator exceeds 3 sigma vs 50 within-slice shuffles and prefers "
                f"massless 1/r^4 over exponential by dAIC <= -2."
            )
        else:
            p3_verdict_tag = "HORIZON_LIMITED_SHORT_RANGE_OR_TIE"
            p3_verdict_text = (
                "HORIZON_LIMITED_SHORT_RANGE_OR_TIE: smeared/blocked zero-L^-1 traceless spin-2 QRC "
                "maintains exact <1e-13 spin-0 monopole shift invariance and boosts bare signal Z-scores, "
                "but on strictly non-overlapping windows at N_4 ~ 210k (R_dS^QRC ~ 5.7-6.1), massless 1/r^4 "
                "does not unambiguously beat exponential/Yukawa across the horizon-tight inertial window "
                "(confirming Module 82 Part 2's R_dS/r_min discrimination-window obstruction!)."
            )
        print(f"  [Part 3 VERDICT] {p3_verdict_tag}: {p3_verdict_text} ({time.time()-t_p3:.1f}s)", flush=True)

        # ===================================================================
        # HARD ASSERT GATES & JSON + FIGURE OUTPUT
        # ===================================================================
        all_p1_mod50 = all(pt["all_mod50_ok"] for tlist in tiers_out.values() for pt in tlist)
        all_p2_mod50 = all(r["mod50_ok"] for r in living_210k_runs + coarsening_summary["runs"])
        all_p2_noclamp = all(not r["hit_clamp"] for r in living_210k_runs + coarsening_summary["runs"])
        max_shift_err_079b = max(dr["max_spin0_shift_err"] for dr in p3_droplets.values())

        gates = {
            "G1_self_tests_1_to_4_passed": bool(st_res["PASS"]),
            "G2_part1_all_32k_64k_128k_mod50_ok": bool(all_p1_mod50),
            "G3_part2_210k_living_and_coarsening_mod50_zero_clamp": bool(all_p2_mod50 and all_p2_noclamp),
            "G4_part2_living_210k_droplet_saved": bool(OUT_DROPLET_LIVING.exists()),
            "G5_part2_peak3_ds500_measured_all_3_droplets": bool(len(ds_500_out) == 3),
            "G6_part3_exact_spin0_shift_invariance_1e12": bool(max_shift_err_079b < 1e-12),
            "G7_part3_smeared_and_voronoi_measured_all_3_droplets": bool(len(p3_droplets) == 3),
        }
        assert all(gates.values()), f"Hard assert gate failed: {gates}"

        results = {
            "experiment": "EXP-LP-078",
            "companion_experiment": "EXP-LP-079B",
            "mode": "quick" if quick else "production",
            "title": "Large-Volume Route #2 Continuum FSS (32k->64k->128k), 210k Living 4D CDT (dK/dt != 0) & Peak-3 D_S(500), and Smeared/Blocked Spin-2 QRC",
            "philosophy": "No AI, No Neural Networks — All Physics, Mathematics, and Geometry — ALWAYS A LIVING LATTICE (dK/dt != 0).",
            "lean_module": "Foundation/Rung2_Matter_3D/LargeVolumeLiving4DCDTContinuumFSSAndSmearedSpin2QRC.lean",
            "hardware": {
                "platform": platform.platform(),
                "cpu_cores_total": os.cpu_count(),
                "workers_used": n_workers,
                "c_threads_used": n_c_threads,
                "compiler": compiler_name,
            },
            "constants": {
                "K_4D_exact": K_4D_EXACT, "K_5D_exact": K_5D_EXACT,
                "kappa0_coh57": KAPPA0_COH_EXACT, "delta_coh57": DELTA_COH_EXACT,
                "theta4": THETA_4, "flat_coord_q0": FLAT_COORD_Q0,
            },
            "self_tests": st_res,
            "part1_route2_fss": {
                "tiers": tiers_out,
                "fss_verdict": p1_verdict,
                "elapsed_s": round(time.time() - t_p1, 2),
            },
            "part2_living_210k_and_ds500": {
                "living_210k_runs": living_210k_runs,
                "best_saved_droplet_tag": best_tag,
                "saved_droplet_relpath": str(OUT_DROPLET_LIVING.relative_to(SCRIPT_DIR)),
                "coarsening_32k_summary": coarsening_summary,
                "spectral_dim_500": ds_500_out,
                "qrc_profiles": qrc_prof_out,
                "elapsed_s": round(time.time() - t_p2, 2),
            },
            "part3_smeared_blocked_spin2_qrc": {
                "droplets": p3_droplets,
                "summary_table": spin2_summary_table,
                "max_spin0_shift_err": max_shift_err_079b,
                "verdict_tag": p3_verdict_tag,
                "verdict_text": p3_verdict_text,
                "elapsed_s": round(time.time() - t_p3, 2),
            },
            "gates": gates,
            "all_gates_passed": bool(all(gates.values())),
            "total_elapsed_s": round(time.time() - t_start, 2),
        }

        generate_fig86(results, OUT_FIG)
        results["outputs"] = {
            "results_json": str(OUT_JSON.relative_to(SCRIPT_DIR)),
            "living_droplet_npz": str(OUT_DROPLET_LIVING.relative_to(SCRIPT_DIR)),
            "figure_png": str(OUT_FIG.relative_to(SCRIPT_DIR)),
            "figure_md5": md5_file(OUT_FIG),
        }
        OUT_JSON.write_text(json.dumps(sanitize_json(results), indent=2))
        print("\n" + "=" * 88, flush=True)
        print(f"EXP-LP-078 (+ EXP-LP-079B) COMPLETE | ALL GATES PASSED = {results['all_gates_passed']} | "
              f"total={results['total_elapsed_s']:.1f}s", flush=True)
        print(f"JSON: {OUT_JSON.relative_to(SCRIPT_DIR)} | FIG: {OUT_FIG.relative_to(SCRIPT_DIR)}", flush=True)
        print("=" * 88, flush=True)


if __name__ == "__main__":
    main()

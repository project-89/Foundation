#!/usr/bin/env python3
"""
EXP-LP-101B — Native C99 5D Living vs. Frozen Multi-Geometry Showdown (Rung 2.6)
================================================================================
Companion native Monte Carlo court to Lean 4 Module 101
(`LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean`) and `EXP-LP-101A`.

Runs FOUR decisive native compiled-C99 (zero `-ffast-math`, exact Kennedy-Pendleton + small-kappa
Boltzmann rejection guard + exact Best-Fisher von Mises SO(N) update) living (`dK/dt != 0`) vs.
exact-sweep-matched uniform-frozen AND profile-matched-frozen (`dK/dt = 0`) experiments:

  Part B0: Native 4D Z^4 1-loop equipartition self-test on SU(5) & SO(10) (`g_0^2 = 0.05`),
           native 10-point 4D Z^4 SU(5) plaquette calibration `P_4D^{Z^4}(g_0^2)`, and native
           10-point 4D A_4 SU(3) plaquette calibration `P_4D^{A_4}(g_0^2)` (ZERO borrowing!).
  Part B1: Hexagons vs. Squares — Native C99 Hypercubic `Z^4 x N_5` Living vs. Frozen `SU(5)` & `SO(10)`:
           - Living `SU(5)` on `Z^4 x N_5` (`r_4D=8, r_w=9, r_b=10, RATIO_VH_ISO=1.0`, Cold + Hot,
             both quenched `kappa_W = 0` and unquenched `kappa_W = 0.12`, `N_5 in {8,9,10,11,12}`,
             `xi in {N_5-1, N_5}`) + exact-sweep-matched Uniform & Profile-Matched Frozen controls.
           - Directly tests whether `Z^4`'s `1/sqrt(5)` geometric lump reduction breaks the
             four-diamond `SU(5)` C5 bare ceiling (`A_bare <= 43.7` with `xi <= N_5`)!
           - Living `SO(10)` on `Z^4 x N_5` (`N_5 in {13, 14, 15, 16}`, `xi = N_5`, Cold + Hot + Frozen).
  Part B2: Native C99 `A_4 x N_5` `SU(4)` Cyclic `N_f^eff = 16` + Decisive `L = 4` Hot-Start Cliff Test:
           - `SU(4)` with true cyclic `SU(4)^3` `N_f^eff = 16` hopping shifts (`N_5 in {6,7,8}`,
             `xi in {5.5, 6.0, 6.5, 7.0}`, Cold + Hot + exact-sweep-matched frozen controls).
           - Decisive `L = 4` (`V = 256` cells!) Cold & Hot Haar starts at `SU(4) N_5 = 7, xi = 6.0`
             for BOTH `N_f = 6` (Pati-Salam) and `N_f = 16` (Cyclic `SU(4)^3`).
  Part B3: Native C99 `A_4 x N_5` `SU(3)` Scan & Cross-Group Universal Casimir Budget Test:
           - `SU(3)` on `A_4 x N_5` (`N_5 in {4,5,6}`, `xi in {2.5, 2.75, 3.0, 3.5, 4.0}`, Cold + Hot
             + exact-sweep-matched frozen controls, `N_f^eff = 9` from 3 Trinification `27`s).
           - Empirical cross-group check of Fable's Universal Casimir Budget Law
             `delta_wall * A_bare / C_2(R)` across `SU(2), SU(3), SU(4), SU(5)` (`A_4`) and
             `SU(5), SO(10)` (`Z^4`)!
  Part B4: Living vs. Profile-Matched Frozen Dynamical Susceptibility Gain (`P3` with 4-Branch
           Control-Adjusted Continuation):
           - Equilibrates Living (`dK/dt != 0`) at `kappa_W = 0` (`K_0^*(s), P_0^*`) for 80 epochs,
             clones BOTH `K_0^*(s)` and the final gauge state into FOUR identical-seed, identical-sweep
             sibling branches (48 epochs): `liv_pert`, `liv_null` (unperturbed Living continuation!),
             `frz_pert`, and `frz_null` (unperturbed Profile-Matched Frozen continuation!).
           - Evaluates symmetric external horizontal source probes `ext_db_h = +0.15` across
             `SU(2) N_5=7`, `SU(3) N_5=5`, `SU(4) N_5=7` (`xi=6.5, 7.0`), plus half-amplitude
             `ext_db_h = +0.075` linearity check (5 seeds each on `SU(4) xi=6.5`!) and the physical
             `kappa_W = 0.12` probe, computing drift-canceled `G_adj = mean(P_liv_pert - P_liv_null) /
             mean(P_frz_pert - P_frz_null)` with exact paired delta-method uncertainty!
           - Note: hot starts use a 3-pass random-subgroup approximate Haar initialization followed by
             thermalization sweeps.
  Part B5: Preregistered gates `B01-B08`, full `tail16` unrounded histories, exact matched sweep
           audits, zero `0.0` sentinel bug on `last16_mean`, `fig117`, locked JSON + `.sha256`.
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
from pathlib import Path
from typing import Any

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import mpmath as mp
import numpy as np
from scipy.interpolate import CubicSpline, PchipInterpolator
from scipy.optimize import brentq, minimize_scalar

REPO_ROOT = Path(__file__).resolve().parents[2]
RESULTS_DIR = REPO_ROOT / "experiments/lattice_physics/results"
FIGURES_DIR = REPO_ROOT / "experiments/lattice_physics/figures"

LEAN_MOD101 = REPO_ROOT / "Foundation/Rung2_Matter_3D/LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions.lean"
EXP075_PY = REPO_ROOT / "experiments/lattice_physics/exp_lp075_two_stage_living_pq_seesaw_and_unquenched_5d_slab.py"
EXP100B_JSON = RESULTS_DIR / "exp_lp100b_results.json"
EXP101A_JSON = RESULTS_DIR / "exp_lp101a_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp101b_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp101b_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig117_exp_lp101b_z4_su5_su4_su3_and_living_gain.png"


def sanitize_json(obj: Any) -> Any:
    if isinstance(obj, float):
        return None if (math.isnan(obj) or math.isinf(obj)) else obj
    if isinstance(obj, (np.floating,)):
        v = float(obj)
        return None if (math.isnan(v) or math.isinf(v)) else v
    if isinstance(obj, (np.integer,)):
        return int(obj)
    if isinstance(obj, (np.bool_,)):
        return bool(obj)
    if isinstance(obj, dict):
        return {str(k): sanitize_json(v) for k, v in obj.items()}
    if isinstance(obj, (list, tuple)):
        return [sanitize_json(v) for v in obj]
    return obj


def sha256_file(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


def load_module_ro(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    assert spec is not None and spec.loader is not None
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def ols_slope(arr: list[float]) -> float:
    if len(arr) < 2:
        return 0.0
    x = np.arange(len(arr), dtype=np.float64)
    y = np.asarray(arr, dtype=np.float64)
    xm, ym = float(x.mean()), float(y.mean())
    denom = float(np.sum((x - xm) ** 2))
    return float(np.sum((x - xm) * (y - ym)) / denom) if denom > 0.0 else 0.0


# ---------------------------------------------------------------------------
# SELF-CONTAINED COMPILED C99 5D HYPERCUBIC Z^4 x N_5 WILSON MC ENGINE
# Identical Kennedy-Pendleton + small-kappa Boltzmann guard & Best-Fisher SO(N)
# update as exp_lp075 (zero -ffast-math!), native 4-link horizontal & vertical squares!
# ---------------------------------------------------------------------------
Z4_5D_C_SOURCE = r"""
#include <math.h>
#include <stdint.h>
#include <stdlib.h>
#include <string.h>

#ifndef M_PI
#define M_PI 3.14159265358979323846
#endif

#define MAX_SUN 6
#define MAX_SON 11

typedef struct { uint64_t s[4]; } rng_t;

static inline uint64_t splitmix64(uint64_t *x) {
    uint64_t z = (*x += 0x9e3779b97f4a7c15ULL);
    z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9ULL;
    z = (z ^ (z >> 27)) * 0x94d049bb133111ebULL;
    return z ^ (z >> 31);
}

static void rng_seed(rng_t *r, uint64_t seed) {
    uint64_t x = seed;
    for (int i = 0; i < 4; ++i) r->s[i] = splitmix64(&x);
}

static inline uint64_t rotl64(const uint64_t x, int k) {
    return (x << k) | (x >> (64 - k));
}

static inline uint64_t rng_u64(rng_t *r) {
    const uint64_t res = rotl64(r->s[1] * 5ULL, 7) * 9ULL;
    const uint64_t t = r->s[1] << 17;
    r->s[2] ^= r->s[0]; r->s[3] ^= r->s[1];
    r->s[1] ^= r->s[2]; r->s[0] ^= r->s[3];
    r->s[2] ^= t; r->s[3] = rotl64(r->s[3], 45);
    return res;
}

static inline double rng_uniform(rng_t *r) {
    return (rng_u64(r) >> 11) * (1.0 / 9007199254740992.0);
}

static inline double rng_uniform_open(rng_t *r) {
    return ((rng_u64(r) >> 11) + 0.5) * (1.0 / 9007199254740992.0);
}

static double sample_von_mises(rng_t *rng, double kappa) {
    if (!isfinite(kappa) || kappa <= 1e-13) return 2.0 * M_PI * rng_uniform(rng) - M_PI;
    if (kappa < 1.0) {
        for (int tries = 0; tries < 200000; ++tries) {
            double ang = 2.0 * M_PI * rng_uniform(rng) - M_PI;
            if (rng_uniform(rng) <= exp(kappa * (cos(ang) - 1.0))) return ang;
        }
        return 0.0;
    }
    double tau = 1.0 + sqrt(1.0 + 4.0 * kappa * kappa);
    double rho = (tau - sqrt(2.0 * tau)) / (2.0 * kappa);
    double r = (1.0 + rho * rho) / (2.0 * rho);
    for (int tries = 0; tries < 200000; ++tries) {
        double u1 = rng_uniform(rng);
        double z = cos(M_PI * u1);
        double f = (1.0 + r * z) / (r + z);
        double c = kappa * (r - f);
        double u2 = rng_uniform_open(rng);
        if (u2 < c * (2.0 - c) || log(c / u2) + 1.0 - c >= 0.0) {
            double u3 = rng_uniform(rng);
            if (f < -1.0) f = -1.0;
            if (f >  1.0) f =  1.0;
            double ang = acos(f);
            return (u3 < 0.5) ? ang : -ang;
        }
    }
    return 0.0;
}

static inline void su_id(int N, double *A) {
    memset(A, 0, sizeof(double) * 2 * N * N);
    for (int i = 0; i < N; ++i) A[2 * (i * N + i)] = 1.0;
}
static inline void su_zero(int N, double *A) { memset(A, 0, sizeof(double) * 2 * N * N); }

static inline void su_mul(int N, const double *A, const double *B, double *C) {
    double tmp[2 * MAX_SUN * MAX_SUN];
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) {
            double re = 0.0, im = 0.0;
            for (int k = 0; k < N; ++k) {
                double ar = A[2 * (i * N + k)], ai = A[2 * (i * N + k) + 1];
                double br = B[2 * (k * N + j)], bi = B[2 * (k * N + j) + 1];
                re += ar * br - ai * bi;
                im += ar * bi + ai * br;
            }
            tmp[2 * (i * N + j)] = re;
            tmp[2 * (i * N + j) + 1] = im;
        }
    memcpy(C, tmp, sizeof(double) * 2 * N * N);
}

static inline void su_mul_dag(int N, const double *A, const double *B, double *C) {
    double tmp[2 * MAX_SUN * MAX_SUN];
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) {
            double re = 0.0, im = 0.0;
            for (int k = 0; k < N; ++k) {
                double ar = A[2 * (i * N + k)], ai = A[2 * (i * N + k) + 1];
                double br = B[2 * (j * N + k)], bi = -B[2 * (j * N + k) + 1];
                re += ar * br - ai * bi;
                im += ar * bi + ai * br;
            }
            tmp[2 * (i * N + j)] = re;
            tmp[2 * (i * N + j) + 1] = im;
        }
    memcpy(C, tmp, sizeof(double) * 2 * N * N);
}

static inline void su_dag(int N, const double *A, double *B) {
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) {
            B[2 * (j * N + i)]     =  A[2 * (i * N + j)];
            B[2 * (j * N + i) + 1] = -A[2 * (i * N + j) + 1];
        }
}

static inline void su_axpy(int N, double w, const double *A, double *B) {
    int sz = 2 * N * N;
    for (int i = 0; i < sz; ++i) B[i] += w * A[i];
}

static inline double su_retr_mul(int N, const double *A, const double *B) {
    double s = 0.0;
    for (int i = 0; i < N; ++i)
        for (int k = 0; k < N; ++k) {
            double ar = A[2 * (i * N + k)], ai = A[2 * (i * N + k) + 1];
            double br = B[2 * (k * N + i)], bi = B[2 * (k * N + i) + 1];
            s += ar * br - ai * bi;
        }
    return s;
}

static void su_reunitarize(int N, double *U) {
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < i; ++j) {
            double pr = 0.0, pi = 0.0;
            for (int k = 0; k < N; ++k) {
                double ur = U[2 * (i * N + k)], ui = U[2 * (i * N + k) + 1];
                double vr = U[2 * (j * N + k)], vi = U[2 * (j * N + k) + 1];
                pr += ur * vr + ui * vi;
                pi += ui * vr - ur * vi;
            }
            for (int k = 0; k < N; ++k) {
                double vr = U[2 * (j * N + k)], vi = U[2 * (j * N + k) + 1];
                U[2 * (i * N + k)]     -= pr * vr - pi * vi;
                U[2 * (i * N + k) + 1] -= pr * vi + pi * vr;
            }
        }
        double nrm2 = 0.0;
        for (int k = 0; k < N; ++k) {
            double ur = U[2 * (i * N + k)], ui = U[2 * (i * N + k) + 1];
            nrm2 += ur * ur + ui * ui;
        }
        double inv = 1.0 / sqrt(nrm2);
        for (int k = 0; k < N; ++k) {
            U[2 * (i * N + k)]     *= inv;
            U[2 * (i * N + k) + 1] *= inv;
        }
    }
    double A[2 * MAX_SUN * MAX_SUN];
    memcpy(A, U, sizeof(double) * 2 * N * N);
    double dr = 1.0, di = 0.0;
    for (int i = 0; i < N; ++i) {
        int piv = i; double maxa = -1.0;
        for (int r = i; r < N; ++r) {
            double vr = A[2 * (r * N + i)], vi = A[2 * (r * N + i) + 1];
            double a = vr * vr + vi * vi;
            if (a > maxa) { maxa = a; piv = r; }
        }
        if (piv != i) {
            for (int c = i; c < N; ++c) {
                double tr = A[2 * (i * N + c)], ti = A[2 * (i * N + c) + 1];
                A[2 * (i * N + c)]     = A[2 * (piv * N + c)];
                A[2 * (i * N + c) + 1] = A[2 * (piv * N + c) + 1];
                A[2 * (piv * N + c)]     = tr;
                A[2 * (piv * N + c) + 1] = ti;
            }
            dr = -dr; di = -di;
        }
        double pr = A[2 * (i * N + i)], pi = A[2 * (i * N + i) + 1];
        double ndr = dr * pr - di * pi, ndi = dr * pi + di * pr;
        dr = ndr; di = ndi;
        double inv = 1.0 / (pr * pr + pi * pi);
        for (int r = i + 1; r < N; ++r) {
            double rr = A[2 * (r * N + i)], ri = A[2 * (r * N + i) + 1];
            double fr = (rr * pr + ri * pi) * inv;
            double fi = (ri * pr - rr * pi) * inv;
            for (int c = i + 1; c < N; ++c) {
                double cr = A[2 * (i * N + c)], ci = A[2 * (i * N + c) + 1];
                A[2 * (r * N + c)]     -= fr * cr - fi * ci;
                A[2 * (r * N + c) + 1] -= fr * ci + fi * cr;
            }
        }
    }
    double ang = atan2(di, dr);
    double cp = cos(-ang), sp = sin(-ang);
    int r = N - 1;
    for (int k = 0; k < N; ++k) {
        double ur = U[2 * (r * N + k)], ui = U[2 * (r * N + k) + 1];
        U[2 * (r * N + k)]     = cp * ur - sp * ui;
        U[2 * (r * N + k) + 1] = cp * ui + sp * ur;
    }
}

static void su_haar_random(int N, double *U, rng_t *rng) {
    su_id(N, U);
    for (int pass = 0; pass < 3; ++pass) {
        for (int p = 0; p < N; ++p)
            for (int q = p + 1; q < N; ++q) {
                double u1 = rng_uniform(rng), u2 = rng_uniform(rng), u3 = rng_uniform(rng);
                double s1 = sqrt(1.0 - u1), s2 = sqrt(u1);
                double r0 = s1 * sin(2.0 * M_PI * u2);
                double r1 = s1 * cos(2.0 * M_PI * u2);
                double r2 = s2 * sin(2.0 * M_PI * u3);
                double r3 = s2 * cos(2.0 * M_PI * u3);
                double r00r = r0,  r00i =  r3, r01r =  r2, r01i =  r1;
                double r10r = -r2, r10i =  r1, r11r =  r0, r11i = -r3;
                for (int j = 0; j < N; ++j) {
                    double upr = U[2 * (p * N + j)], upi = U[2 * (p * N + j) + 1];
                    double uqr = U[2 * (q * N + j)], uqi = U[2 * (q * N + j) + 1];
                    U[2 * (p * N + j)]     = r00r * upr - r00i * upi + r01r * uqr - r01i * uqi;
                    U[2 * (p * N + j) + 1] = r00r * upi + r00i * upr + r01r * uqi + r01i * uqr;
                    U[2 * (q * N + j)]     = r10r * upr - r10i * upi + r11r * uqr - r11i * uqi;
                    U[2 * (q * N + j) + 1] = r10r * upi + r10i * upr + r11r * uqi + r11i * uqr;
                }
            }
    }
    su_reunitarize(N, U);
}

static void su_link_update(int N, double *U, const double *W_weighted, int mode_or, rng_t *rng) {
    double M[2 * MAX_SUN * MAX_SUN];
    su_mul(N, U, W_weighted, M);
    for (int p = 0; p < N; ++p) {
        for (int q = p + 1; q < N; ++q) {
            double b00r = M[2 * (p * N + p)], b00i = M[2 * (p * N + p) + 1];
            double b01r = M[2 * (p * N + q)], b01i = M[2 * (p * N + q) + 1];
            double b10r = M[2 * (q * N + p)], b10i = M[2 * (q * N + p) + 1];
            double b11r = M[2 * (q * N + q)], b11i = M[2 * (q * N + q) + 1];
            double a0 = b00r + b11r;
            double a1 = -(b10i + b01i);
            double a2 = b10r - b01r;
            double a3 = b11i - b00i;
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
                    double kappa = k / (double)N;
                    double x0 = 1.0;
                    if (kappa < 1.0) {
                        for (int tries = 0; tries < 200000; ++tries) {
                            double cand = 2.0 * rng_uniform(rng) - 1.0;
                            double u = rng_uniform(rng);
                            if (u <= sqrt(fmax(0.0, 1.0 - cand * cand)) * exp(kappa * (cand - 1.0))) {
                                x0 = cand; break;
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
                                x0 = 1.0 - 2.0 * lam2; break;
                            }
                        }
                    }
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
            double r00r = r0,  r00i =  r3, r01r =  r2, r01i =  r1;
            double r10r = -r2, r10i =  r1, r11r =  r0, r11i = -r3;
            for (int j = 0; j < N; ++j) {
                double upr = U[2 * (p * N + j)], upi = U[2 * (p * N + j) + 1];
                double uqr = U[2 * (q * N + j)], uqi = U[2 * (q * N + j) + 1];
                U[2 * (p * N + j)]     = r00r * upr - r00i * upi + r01r * uqr - r01i * uqi;
                U[2 * (p * N + j) + 1] = r00r * upi + r00i * upr + r01r * uqi + r01i * uqr;
                U[2 * (q * N + j)]     = r10r * upr - r10i * upi + r11r * uqr - r11i * uqi;
                U[2 * (q * N + j) + 1] = r10r * upi + r10i * upr + r11r * uqi + r11i * uqr;
                double mpr = M[2 * (p * N + j)], mpi = M[2 * (p * N + j) + 1];
                double mqr = M[2 * (q * N + j)], mqi = M[2 * (q * N + j) + 1];
                M[2 * (p * N + j)]     = r00r * mpr - r00i * mpi + r01r * mqr - r01i * mqi;
                M[2 * (p * N + j) + 1] = r00r * mpi + r00i * mpr + r01r * mqi + r01i * mqr;
                M[2 * (q * N + j)]     = r10r * mpr - r10i * mpi + r11r * mqr - r11i * mqi;
                M[2 * (q * N + j) + 1] = r10r * mpi + r10i * mpr + r11r * mqi + r11i * mqr;
            }
        }
    }
}

static inline void so_id(int N, double *A) {
    memset(A, 0, sizeof(double) * N * N);
    for (int i = 0; i < N; ++i) A[i * N + i] = 1.0;
}
static inline void so_zero(int N, double *A) { memset(A, 0, sizeof(double) * N * N); }

static inline void so_mul(int N, const double *A, const double *B, double *C) {
    double tmp[MAX_SON * MAX_SON];
    for (int i = 0; i < N; ++i) {
        const double *Ai = A + i * N;
        double *ti = tmp + i * N;
        for (int j = 0; j < N; ++j) ti[j] = 0.0;
        for (int k = 0; k < N; ++k) {
            double aik = Ai[k];
            const double *Bk = B + k * N;
            for (int j = 0; j < N; ++j) ti[j] += aik * Bk[j];
        }
    }
    memcpy(C, tmp, sizeof(double) * N * N);
}

static inline void so_mul_T(int N, const double *A, const double *B, double *C) {
    double tmp[MAX_SON * MAX_SON];
    for (int i = 0; i < N; ++i) {
        const double *Ai = A + i * N;
        for (int j = 0; j < N; ++j) {
            const double *Bj = B + j * N;
            double s = 0.0;
            for (int k = 0; k < N; ++k) s += Ai[k] * Bj[k];
            tmp[i * N + j] = s;
        }
    }
    memcpy(C, tmp, sizeof(double) * N * N);
}

static inline void so_T(int N, const double *A, double *B) {
    for (int i = 0; i < N; ++i)
        for (int j = 0; j < N; ++j) B[j * N + i] = A[i * N + j];
}

static inline void so_axpy(int N, double w, const double *A, double *B) {
    int sz = N * N;
    for (int i = 0; i < sz; ++i) B[i] += w * A[i];
}

static inline double so_tr_mul(int N, const double *A, const double *B) {
    double s = 0.0;
    for (int i = 0; i < N; ++i)
        for (int k = 0; k < N; ++k) s += A[i * N + k] * B[k * N + i];
    return s;
}

static void so_reorthogonalize(int N, double *U) {
    for (int i = 0; i < N; ++i) {
        for (int j = 0; j < i; ++j) {
            double dot = 0.0;
            for (int k = 0; k < N; ++k) dot += U[i * N + k] * U[j * N + k];
            for (int k = 0; k < N; ++k) U[i * N + k] -= dot * U[j * N + k];
        }
        double nrm2 = 0.0;
        for (int k = 0; k < N; ++k) nrm2 += U[i * N + k] * U[i * N + k];
        double inv = 1.0 / sqrt(nrm2);
        for (int k = 0; k < N; ++k) U[i * N + k] *= inv;
    }
}

static void so_haar_random(int N, double *U, rng_t *rng) {
    so_id(N, U);
    for (int pass = 0; pass < 3; ++pass)
        for (int p = 0; p < N; ++p)
            for (int q = p + 1; q < N; ++q) {
                double th = 2.0 * M_PI * rng_uniform(rng) - M_PI;
                double ct = cos(th), st = sin(th);
                double *Up = U + p * N, *Uq = U + q * N;
                for (int j = 0; j < N; ++j) {
                    double upj = Up[j], uqj = Uq[j];
                    Up[j] = ct * upj - st * uqj;
                    Uq[j] = st * upj + ct * uqj;
                }
            }
    so_reorthogonalize(N, U);
}

static void so_link_update(int N, double *U, const double *W_weighted, int mode_or, rng_t *rng) {
    double M[MAX_SON * MAX_SON];
    so_mul(N, U, W_weighted, M);
    for (int p = 0; p < N; ++p) {
        for (int q = p + 1; q < N; ++q) {
            double a = M[p * N + p] + M[q * N + q];
            double b = M[p * N + q] - M[q * N + p];
            double A = sqrt(a * a + b * b);
            double ct, st;
            if (!isfinite(A) || A < 1e-13) {
                if (mode_or) continue;
                double th = 2.0 * M_PI * rng_uniform(rng) - M_PI;
                ct = cos(th); st = sin(th);
            } else {
                double c0 = a / A, s0 = b / A;
                if (mode_or) {
                    ct = c0 * c0 - s0 * s0;
                    st = 2.0 * c0 * s0;
                } else {
                    double dth = sample_von_mises(rng, A / (double)N);
                    double cd = cos(dth), sd = sin(dth);
                    ct = c0 * cd - s0 * sd;
                    st = s0 * cd + c0 * sd;
                }
            }
            double *Up = U + p * N, *Uq = U + q * N;
            double *Mp = M + p * N, *Mq = M + q * N;
            for (int j = 0; j < N; ++j) {
                double upj = Up[j], uqj = Uq[j];
                Up[j] = ct * upj - st * uqj;
                Uq[j] = st * upj + ct * uqj;
                double mpj = Mp[j], mqj = Mq[j];
                Mp[j] = ct * mpj - st * mqj;
                Mq[j] = st * mpj + ct * mqj;
            }
        }
    }
}

static inline int z4_idx(int L, int x0, int x1, int x2, int x3) {
    x0 = (x0 % L + L) % L; x1 = (x1 % L + L) % L;
    x2 = (x2 % L + L) % L; x3 = (x3 % L + L) % L;
    return ((x0 * L + x1) * L + x2) * L + x3;
}

static inline void z4_coords(int L, int site, int c[4]) {
    c[3] = site % L; site /= L;
    c[2] = site % L; site /= L;
    c[1] = site % L; site /= L;
    c[0] = site;
}

int run_5d_z4_slab_mc_layered(
    int L, int N5, int is_so, int N,
    const double *beta_h, const double *beta_v,
    int n_therm, int n_meas, int n_or, uint64_t seed,
    int init_mode, double *U4_io, double *V5_io,
    double *p4d_hist, double *p5d_hist
) {
    int V = L * L * L * L;
    int mat_sz = is_so ? (N * N) : (2 * N * N);
    int n_vert = (N5 > 1) ? (N5 - 1) : 0;

    int own_buf = (U4_io == NULL || (n_vert > 0 && V5_io == NULL));
    double *U4 = own_buf ? (double *)malloc(sizeof(double) * (size_t)N5 * V * 4 * mat_sz) : U4_io;
    double *V5 = (n_vert > 0) ? (own_buf ? (double *)malloc(sizeof(double) * (size_t)n_vert * V * mat_sz) : V5_io) : NULL;
    int *nb_p = (int *)malloc(sizeof(int) * (size_t)V * 4);
    int *nb_m = (int *)malloc(sizeof(int) * (size_t)V * 4);
    if (!U4 || (n_vert > 0 && !V5) || !nb_p || !nb_m) return -1;

    for (int x = 0; x < V; ++x) {
        int c[4]; z4_coords(L, x, c);
        for (int mu = 0; mu < 4; ++mu) {
            int cp[4] = {c[0], c[1], c[2], c[3]}; cp[mu] += 1;
            int cm[4] = {c[0], c[1], c[2], c[3]}; cm[mu] -= 1;
            nb_p[x * 4 + mu] = z4_idx(L, cp[0], cp[1], cp[2], cp[3]);
            nb_m[x * 4 + mu] = z4_idx(L, cm[0], cm[1], cm[2], cm[3]);
        }
    }

    rng_t rng; rng_seed(&rng, seed);
    if (init_mode == 0) {
        for (int i = 0; i < N5 * V * 4; ++i) {
            if (is_so) so_id(N, U4 + ((size_t)i) * mat_sz);
            else       su_id(N, U4 + ((size_t)i) * mat_sz);
        }
        for (int i = 0; i < n_vert * V; ++i) {
            if (is_so) so_id(N, V5 + ((size_t)i) * mat_sz);
            else       su_id(N, V5 + ((size_t)i) * mat_sz);
        }
    } else if (init_mode == 1) {
        for (int i = 0; i < N5 * V * 4; ++i) {
            if (is_so) so_haar_random(N, U4 + ((size_t)i) * mat_sz, &rng);
            else       su_haar_random(N, U4 + ((size_t)i) * mat_sz, &rng);
        }
        for (int i = 0; i < n_vert * V; ++i) {
            if (is_so) so_haar_random(N, V5 + ((size_t)i) * mat_sz, &rng);
            else       su_haar_random(N, V5 + ((size_t)i) * mat_sz, &rng);
        }
    }

    double W[2 * MAX_SON * MAX_SON], t1[2 * MAX_SON * MAX_SON], t2[2 * MAX_SON * MAX_SON], td[2 * MAX_SON * MAX_SON];
    int total_sweeps = n_therm + n_meas;

    for (int sw = 0; sw < total_sweeps; ++sw) {
        for (int pass = 0; pass < 1 + n_or; ++pass) {
            int mode_or = (pass > 0) ? 1 : 0;
            // Update horizontal links U4(s, x, mu)
            for (int s = 0; s < N5; ++s) {
                double bh = beta_h[s];
                for (int x = 0; x < V; ++x) {
                    for (int mu = 0; mu < 4; ++mu) {
                        if (is_so) so_zero(N, W); else su_zero(N, W);
                        int xpm = nb_p[x * 4 + mu];
                        if (fabs(bh) > 1e-15) {
                            for (int nu = 0; nu < 4; ++nu) {
                                if (nu == mu) continue;
                                int xpn = nb_p[x * 4 + nu];
                                int xmn = nb_m[x * 4 + nu];
                                int xpm_mn = nb_m[xpm * 4 + nu];
                                // Forward +nu staple: U_nu(x+mu) U_mu^dag(x+nu) U_nu^dag(x)
                                const double *a1 = U4 + ((size_t)((s * V + xpm) * 4 + nu)) * mat_sz;
                                const double *a2 = U4 + ((size_t)((s * V + xpn) * 4 + mu)) * mat_sz;
                                const double *a3 = U4 + ((size_t)((s * V + x)   * 4 + nu)) * mat_sz;
                                // Backward -nu staple: U_nu^dag(x+mu-nu) U_mu^dag(x-nu) U_nu(x-nu)
                                const double *b1 = U4 + ((size_t)((s * V + xpm_mn) * 4 + nu)) * mat_sz;
                                const double *b2 = U4 + ((size_t)((s * V + xmn)    * 4 + mu)) * mat_sz;
                                const double *b3 = U4 + ((size_t)((s * V + xmn)    * 4 + nu)) * mat_sz;
                                if (is_so) {
                                    so_mul_T(N, a1, a2, t1); so_mul_T(N, t1, a3, t2); so_axpy(N, bh, t2, W);
                                    so_T(N, b1, td); so_mul_T(N, td, b2, t1); so_mul(N, t1, b3, t2); so_axpy(N, bh, t2, W);
                                } else {
                                    su_mul_dag(N, a1, a2, t1); su_mul_dag(N, t1, a3, t2); su_axpy(N, bh, t2, W);
                                    su_dag(N, b1, td); su_mul_dag(N, td, b2, t1); su_mul(N, t1, b3, t2); su_axpy(N, bh, t2, W);
                                }
                            }
                        }
                        // Upward vertical staple (s < N5 - 1): V5(x+mu, s) U_mu^dag(x, s+1) V5^dag(x, s)
                        if (s < N5 - 1 && fabs(beta_v[s]) > 1e-15) {
                            double bv = beta_v[s];
                            const double *v1 = V5 + ((size_t)(s * V + xpm)) * mat_sz;
                            const double *u2 = U4 + ((size_t)(((s + 1) * V + x) * 4 + mu)) * mat_sz;
                            const double *v3 = V5 + ((size_t)(s * V + x)) * mat_sz;
                            if (is_so) {
                                so_mul_T(N, v1, u2, t1); so_mul_T(N, t1, v3, t2); so_axpy(N, bv, t2, W);
                            } else {
                                su_mul_dag(N, v1, u2, t1); su_mul_dag(N, t1, v3, t2); su_axpy(N, bv, t2, W);
                            }
                        }
                        // Downward vertical staple (s > 0): V5^dag(x+mu, s-1) U_mu^dag(x, s-1) V5(x, s-1)
                        if (s > 0 && fabs(beta_v[s - 1]) > 1e-15) {
                            double bv = beta_v[s - 1];
                            const double *v1 = V5 + ((size_t)((s - 1) * V + xpm)) * mat_sz;
                            const double *u2 = U4 + ((size_t)(((s - 1) * V + x) * 4 + mu)) * mat_sz;
                            const double *v3 = V5 + ((size_t)((s - 1) * V + x)) * mat_sz;
                            if (is_so) {
                                so_T(N, v1, td); so_mul_T(N, td, u2, t1); so_mul(N, t1, v3, t2); so_axpy(N, bv, t2, W);
                            } else {
                                su_dag(N, v1, td); su_mul_dag(N, td, u2, t1); su_mul(N, t1, v3, t2); su_axpy(N, bv, t2, W);
                            }
                        }
                        double *Ulink = U4 + ((size_t)((s * V + x) * 4 + mu)) * mat_sz;
                        if (is_so) so_link_update(N, Ulink, W, mode_or, &rng);
                        else       su_link_update(N, Ulink, W, mode_or, &rng);
                    }
                }
            }
            // Update vertical links V5(s, x)
            for (int s = 0; s < n_vert; ++s) {
                double bv = beta_v[s];
                for (int x = 0; x < V; ++x) {
                    if (is_so) so_zero(N, W); else su_zero(N, W);
                    if (fabs(bv) > 1e-15) {
                        for (int mu = 0; mu < 4; ++mu) {
                            int xpm = nb_p[x * 4 + mu];
                            int xmm = nb_m[x * 4 + mu];
                            // Forward +mu: U_mu(x, s+1) V5^dag(x+mu, s) U_mu^dag(x, s)
                            const double *f1 = U4 + ((size_t)(((s + 1) * V + x) * 4 + mu)) * mat_sz;
                            const double *f2 = V5 + ((size_t)(s * V + xpm)) * mat_sz;
                            const double *f3 = U4 + ((size_t)((s * V + x) * 4 + mu)) * mat_sz;
                            // Backward -mu: U_mu^dag(x-mu, s+1) V5^dag(x-mu, s) U_mu(x-mu, s)
                            const double *b1 = U4 + ((size_t)(((s + 1) * V + xmm) * 4 + mu)) * mat_sz;
                            const double *b2 = V5 + ((size_t)(s * V + xmm)) * mat_sz;
                            const double *b3 = U4 + ((size_t)((s * V + xmm) * 4 + mu)) * mat_sz;
                            if (is_so) {
                                so_mul_T(N, f1, f2, t1); so_mul_T(N, t1, f3, t2); so_axpy(N, bv, t2, W);
                                so_T(N, b1, td); so_mul_T(N, td, b2, t1); so_mul(N, t1, b3, t2); so_axpy(N, bv, t2, W);
                            } else {
                                su_mul_dag(N, f1, f2, t1); su_mul_dag(N, t1, f3, t2); su_axpy(N, bv, t2, W);
                                su_dag(N, b1, td); su_mul_dag(N, td, b2, t1); su_mul(N, t1, b3, t2); su_axpy(N, bv, t2, W);
                            }
                        }
                    }
                    double *Vlink = V5 + ((size_t)(s * V + x)) * mat_sz;
                    if (is_so) so_link_update(N, Vlink, W, mode_or, &rng);
                    else       su_link_update(N, Vlink, W, mode_or, &rng);
                }
            }
        }
        // Periodically reunitarize/reorthogonalize every 8 sweeps
        if ((sw & 7) == 7) {
            for (int i = 0; i < N5 * V * 4; ++i) {
                if (is_so) so_reorthogonalize(N, U4 + ((size_t)i) * mat_sz);
                else       su_reunitarize(N, U4 + ((size_t)i) * mat_sz);
            }
            for (int i = 0; i < n_vert * V; ++i) {
                if (is_so) so_reorthogonalize(N, V5 + ((size_t)i) * mat_sz);
                else       su_reunitarize(N, V5 + ((size_t)i) * mat_sz);
            }
        }
        // Measure plaquettes if past thermalization
        if (sw >= n_therm) {
            int mi = sw - n_therm;
            for (int s = 0; s < N5; ++s) {
                double sum = 0.0;
                for (int x = 0; x < V; ++x) {
                    for (int mu = 0; mu < 4; ++mu) {
                        int xpm = nb_p[x * 4 + mu];
                        for (int nu = mu + 1; nu < 4; ++nu) {
                            int xpn = nb_p[x * 4 + nu];
                            const double *u1 = U4 + ((size_t)((s * V + x)   * 4 + mu)) * mat_sz;
                            const double *u2 = U4 + ((size_t)((s * V + xpm) * 4 + nu)) * mat_sz;
                            const double *u3 = U4 + ((size_t)((s * V + xpn) * 4 + mu)) * mat_sz;
                            const double *u4 = U4 + ((size_t)((s * V + x)   * 4 + nu)) * mat_sz;
                            if (is_so) {
                                so_mul(N, u1, u2, t1); so_mul_T(N, t1, u3, t2); so_T(N, u4, td);
                                sum += so_tr_mul(N, t2, td);
                            } else {
                                su_mul(N, u1, u2, t1); su_mul_dag(N, t1, u3, t2); su_dag(N, u4, td);
                                sum += su_retr_mul(N, t2, td);
                            }
                        }
                    }
                }
                p4d_hist[mi * N5 + s] = sum / (6.0 * (double)V * (double)N);
            }
            for (int s = 0; s < n_vert; ++s) {
                double sum = 0.0;
                for (int x = 0; x < V; ++x) {
                    const double *v0 = V5 + ((size_t)(s * V + x)) * mat_sz;
                    if (is_so) so_T(N, v0, td); else su_dag(N, v0, td);
                    for (int mu = 0; mu < 4; ++mu) {
                        int xpm = nb_p[x * 4 + mu];
                        const double *u_dn = U4 + ((size_t)((s * V + x) * 4 + mu)) * mat_sz;
                        const double *v1   = V5 + ((size_t)(s * V + xpm)) * mat_sz;
                        const double *u_up = U4 + ((size_t)(((s + 1) * V + x) * 4 + mu)) * mat_sz;
                        if (is_so) {
                            so_mul(N, u_dn, v1, t1); so_mul_T(N, t1, u_up, t2);
                            sum += so_tr_mul(N, t2, td);
                        } else {
                            su_mul(N, u_dn, v1, t1); su_mul_dag(N, t1, u_up, t2);
                            sum += su_retr_mul(N, t2, td);
                        }
                    }
                }
                p5d_hist[mi * n_vert + s] = sum / (4.0 * (double)V * (double)N);
            }
        }
    }

    free(nb_p); free(nb_m);
    if (own_buf) { free(U4); if (V5) free(V5); }
    return 0;
}
"""


def compile_z4_c99_lib() -> ctypes.CDLL:
    td = tempfile.mkdtemp(prefix="exp101b_z4_")
    src = Path(td) / "z4_5d_slab.c"
    so = Path(td) / "libz4_5d_slab.so"
    src.write_text(Z4_5D_C_SOURCE, encoding="utf-8")
    subprocess.check_call(
        ["clang", "-O3", "-march=native", "-shared", "-fPIC", str(src), "-o", str(so), "-lm"],
        stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    lib = ctypes.CDLL(str(so))
    lib.run_5d_z4_slab_mc_layered.argtypes = [
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int,
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint64,
        ctypes.c_int, ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
        ctypes.POINTER(ctypes.c_double), ctypes.POINTER(ctypes.c_double),
    ]
    lib.run_5d_z4_slab_mc_layered.restype = ctypes.c_int
    return lib


# ---------------------------------------------------------------------------
# Group & Geometry Specifications + Exact 35-Digit Multi-Group CliffordCLR
# ---------------------------------------------------------------------------
GROUPS = {
    "SU(2)":  {"family": "SU", "is_so": 0, "N": 2,  "T_R": 0.5, "d_R": 2.0,  "d_G": 3,  "C2_R": 3.0 / 4.0,  "C2_G": 2.0, "beta_scale": 1.0, "Nf_default": 6.0},
    "SU(3)":  {"family": "SU", "is_so": 0, "N": 3,  "T_R": 0.5, "d_R": 3.0,  "d_G": 8,  "C2_R": 4.0 / 3.0,  "C2_G": 3.0, "beta_scale": 3.0, "Nf_default": 9.0},
    "SU(4)":  {"family": "SU", "is_so": 0, "N": 4,  "T_R": 0.5, "d_R": 4.0,  "d_G": 15, "C2_R": 15.0 / 8.0, "C2_G": 4.0, "beta_scale": 4.0, "Nf_default": 16.0},
    "SU(5)":  {"family": "SU", "is_so": 0, "N": 5,  "T_R": 0.5, "d_R": 5.0,  "d_G": 24, "C2_R": 12.0 / 5.0, "C2_G": 5.0, "beta_scale": 5.0, "Nf_default": 6.0},
    "SO(10)": {"family": "SO", "is_so": 1, "N": 10, "T_R": 1.0, "d_R": 10.0, "d_G": 45, "C2_R": 9.0 / 2.0,  "C2_G": 8.0, "beta_scale": 5.0, "Nf_default": 3.0},
}

GEOMS = {
    "A4": {"r_4D": 5, "r_wall": 6, "r_bulk": 7,  "mult_CG": math.sqrt(5.0), "ratio_vh_iso": 5.0 ** 0.75, "n_plaq_link": 12.0, "pref": 3.0 * math.pi * math.sqrt(5.0) / 5.0},
    "Z4": {"r_4D": 8, "r_wall": 9, "r_bulk": 10, "mult_CG": 1.0,            "ratio_vh_iso": 1.0,         "n_plaq_link": 6.0,  "pref": math.pi},
}


class MultiGroupCLRSolver101:
    """Exact 35-digit mpmath CliffordCLR response R_G(K) & CubicSpline for SU(2), SU(3), SU(4), SU(5), SO(10)."""

    def __init__(self, exp075_mod) -> None:
        mp.mp.dps = 35
        self._exp075 = exp075_mod
        self.splines: dict[str, CubicSpline] = {}
        self.K_peak: dict[str, float] = {}
        self.K_roots: dict[tuple[str, int], float] = {}

        k_grid = np.concatenate([
            np.linspace(0.0, 0.2, 21),
            np.linspace(0.22, 1.5, 65),
            np.linspace(1.55, 6.0, 90),
            np.linspace(6.2, 12.0, 30),
        ])

        for gn in GROUPS:
            vals = np.array([self.R_exact(gn, float(k)) for k in k_grid], dtype=np.float64)
            self.splines[gn] = CubicSpline(k_grid, vals)
            if gn == "SU(2)":
                self.K_peak[gn] = 0.0
            else:
                res = minimize_scalar(lambda K: -self.R_exact(gn, K) / K, bounds=(0.15, 2.5), method="bounded")
                self.K_peak[gn] = float(res.x)
            for r in (6, 7, 9, 10):
                self.K_roots[(gn, r)] = float(brentq(lambda K: self.R_exact(gn, K) - 2.0 * K / float(r), 0.2, 12.0, xtol=1e-13))

    def R_exact(self, gn: str, K: float) -> float:
        if K <= 0.0:
            return 0.0
        sp = GROUPS[gn]
        if sp["family"] == "SO":
            return float(self._exp075._R_SO_even_mp(sp["N"], sp["beta_scale"] * K))
        return float(self._exp075._R_SUN_mp(sp["N"], sp["beta_scale"] * K))

    def R_fast(self, gn: str, K: float) -> float:
        if K <= 0.0:
            return 0.0
        if K >= 12.0:
            return self.R_exact(gn, K)
        return float(self.splines[gn](K))


def hopping_shifts_101(geom: str, gn: str, kappa_W: float, Nf_eff: float | None = None) -> tuple[float, float]:
    """Exact leading 5D Wilson fermion hopping shifts on A_4 x N_5 (hex horiz, sq vert) and Z^4 x N_5 (sq horiz & vert)."""
    if kappa_W <= 0.0:
        return 0.0, 0.0
    sp = GROUPS[gn]
    nf = float(sp["Nf_default"] if Nf_eff is None else Nf_eff)
    w = float(sp["N"]) * nf
    db_v = float(16.0 * w * (kappa_W ** 4))
    db_h = float((16.0 * w * (kappa_W ** 4)) if geom == "Z4" else (62.5 * w * (kappa_W ** 6)))
    return db_v, db_h


# ---------------------------------------------------------------------------
# Unified Native C99 Slab Callers (`A_4 x N_5` via exp075 & `Z^4 x N_5` native)
# ---------------------------------------------------------------------------
def call_c99_a4(
    lib_a4: ctypes.CDLL, L: int, N5: int, gn: str,
    bh: np.ndarray, bv: np.ndarray, n_therm: int, n_meas: int, n_or: int, seed: int,
    init_mode: int = 0, state_bufs=None,
) -> tuple[np.ndarray, np.ndarray]:
    sp = GROUPS[gn]
    n_vert = max(1, N5 - 1)
    bh_c = np.ascontiguousarray(bh, dtype=np.float64)
    bv_c = np.ascontiguousarray(bv if len(bv) > 0 else np.zeros(1, dtype=np.float64), dtype=np.float64)
    p4_h = np.zeros((n_meas, N5), dtype=np.float64)
    p5_h = np.zeros((n_meas, n_vert), dtype=np.float64)
    if state_bufs is not None:
        U4_p = state_bufs[0].ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        VA_p = state_bufs[1].ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        VB_p = state_bufs[2].ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    else:
        U4_p = VA_p = VB_p = None
    rc = lib_a4.run_5d_slab_mc_layered(
        int(L), int(N5), 0, int(sp["is_so"]), int(sp["N"]),
        bh_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        bv_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        int(n_therm), int(n_meas), int(n_or), ctypes.c_uint64(seed),
        int(init_mode), U4_p, VA_p, VB_p,
        p4_h.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        p5_h.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    assert rc == 0, f"A4 C99 failed rc={rc}"
    return p4_h, p5_h


def call_c99_z4(
    lib_z4: ctypes.CDLL, L: int, N5: int, gn: str,
    bh: np.ndarray, bv: np.ndarray, n_therm: int, n_meas: int, n_or: int, seed: int,
    init_mode: int = 0, state_bufs=None,
) -> tuple[np.ndarray, np.ndarray]:
    sp = GROUPS[gn]
    n_vert = max(1, N5 - 1)
    bh_c = np.ascontiguousarray(bh, dtype=np.float64)
    bv_c = np.ascontiguousarray(bv if len(bv) > 0 else np.zeros(1, dtype=np.float64), dtype=np.float64)
    p4_h = np.zeros((n_meas, N5), dtype=np.float64)
    p5_h = np.zeros((n_meas, n_vert), dtype=np.float64)
    if state_bufs is not None:
        U4_p = state_bufs[0].ctypes.data_as(ctypes.POINTER(ctypes.c_double))
        V5_p = state_bufs[1].ctypes.data_as(ctypes.POINTER(ctypes.c_double)) if N5 > 1 else None
    else:
        U4_p = V5_p = None
    rc = lib_z4.run_5d_z4_slab_mc_layered(
        int(L), int(N5), int(sp["is_so"]), int(sp["N"]),
        bh_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        bv_c.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        int(n_therm), int(n_meas), int(n_or), ctypes.c_uint64(seed),
        int(init_mode), U4_p, V5_p,
        p4_h.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        p5_h.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
    )
    assert rc == 0, f"Z4 C99 failed rc={rc}"
    return p4_h, p5_h


def run_slab_trajectory_101(
    lib_a4: ctypes.CDLL,
    lib_z4: ctypes.CDLL,
    clr: MultiGroupCLRSolver101,
    tag: str,
    geom: str,             # "A4" | "Z4"
    gn: str,
    N5: int,
    xi_geom: float,
    mode: str,             # "living" | "frozen_uniform" | "frozen_profile"
    kappa_W: float = 0.12,
    Nf_eff: float | None = None,
    cold_start: bool = True,
    n_epochs: int = 48,
    L: int = 3,
    seed_base: int = 10100,
    init_Kh: np.ndarray | None = None,
    init_Kv: np.ndarray | None = None,
    init_state_bufs=None,
    return_state_bufs: bool = False,
    ext_db_h: float = 0.0,
    ext_db_v: float = 0.0,
) -> dict[str, Any]:
    """Unified C99 5D (A_4 or Z^4) x N_5 trajectory engine with exact matched sweep budgets."""
    sp = GROUPS[gn]
    gm = GEOMS[geom]
    N = sp["N"]
    is_so = sp["is_so"]
    C_G = 4.0 * math.pi * gm["mult_CG"] * (sp["T_R"] / sp["d_R"])
    V = L ** 4
    mat_sz = (N * N) if is_so else (2 * N * N)
    n_vert = N5 - 1

    db_v0, db_h0 = hopping_shifts_101(geom, gn, kappa_W, Nf_eff=Nf_eff)
    db_v = float(db_v0 + ext_db_v)
    db_h = float(db_h0 + ext_db_h)
    K_init = clr.K_roots[(gn, gm["r_bulk"])]
    Kh = np.full(N5, K_init, dtype=np.float64) if init_Kh is None else np.array(init_Kh, dtype=np.float64)
    Kv = np.full(n_vert, K_init, dtype=np.float64) if init_Kv is None else np.array(init_Kv, dtype=np.float64)

    K_cut = 0.08
    rvh = gm["ratio_vh_iso"] * (xi_geom ** 2)
    eta_dt = 2.00

    if init_state_bufs is not None:
        state_bufs = tuple(np.array(b, copy=True) for b in init_state_bufs)
        init_mode_0 = 2  # resume from cloned equilibrated configuration!
    else:
        if geom == "A4":
            state_bufs = (
                np.zeros(N5 * V * 5 * mat_sz, dtype=np.float64),
                np.zeros(n_vert * V * mat_sz, dtype=np.float64),
                np.zeros(n_vert * V * mat_sz, dtype=np.float64),
            )
        else:
            state_bufs = (
                np.zeros(N5 * V * 4 * mat_sz, dtype=np.float64),
                np.zeros(n_vert * V * mat_sz, dtype=np.float64),
            )
        init_mode_0 = 0 if cold_start else 1

    n_therm_0 = 40 if ((not cold_start) and xi_geom >= 7.0) else 28
    n_therm_step = 6
    n_meas = 10
    total_heatbath_sweeps = 0
    total_meas_sweeps = 0

    hist_Kw, hist_Kuv, hist_ia, hist_Ph_mean, hist_Ph_wall, hist_Ph_bulk, hist_Pv, hist_cap = [], [], [], [], [], [], [], []
    collapsed = False
    P4 = np.zeros(N5, dtype=np.float64)
    P5 = np.zeros(n_vert, dtype=np.float64)

    for it in range(n_epochs):
        bh = np.array([(Kh[s] + db_h) if Kh[s] > K_cut else 0.0 for s in range(N5)], dtype=np.float64)
        bv = np.array([
            (rvh * Kv[s] + db_v) if (Kh[s] > K_cut and Kh[s + 1] > K_cut and Kv[s] > K_cut) else 0.0
            for s in range(n_vert)
        ], dtype=np.float64)
        imode = init_mode_0 if it == 0 else 2
        nth = n_therm_0 if it == 0 else n_therm_step
        total_heatbath_sweeps += int(nth + n_meas)
        total_meas_sweeps += int(n_meas)

        if geom == "A4":
            p4_h, p5_h = call_c99_a4(lib_a4, L, N5, gn, bh, bv, nth, n_meas, (1 if it == 0 else 0), seed_base + 31 * it, init_mode=imode, state_bufs=state_bufs)
        else:
            p4_h, p5_h = call_c99_z4(lib_z4, L, N5, gn, bh, bv, nth, n_meas, (1 if it == 0 else 0), seed_base + 31 * it, init_mode=imode, state_bufs=state_bufs)

        P4 = 0.5 * (np.mean(p4_h, axis=0) + np.mean(p4_h, axis=0)[::-1])
        P5 = 0.5 * (np.mean(p5_h, axis=0) + np.mean(p5_h, axis=0)[::-1])

        if mode == "living":
            alive_h = Kh > K_cut
            alive_v = np.array([bool(alive_h[s] and alive_h[s + 1] and Kv[s] > K_cut) for s in range(n_vert)], dtype=bool)
            z_deg = np.zeros(N5, dtype=np.float64)
            Kh_next = np.zeros(N5, dtype=np.float64)
            r4 = float(gm["r_4D"])
            np_l = float(gm["n_plaq_link"])
            for s in range(N5):
                if not alive_h[s]:
                    z_deg[s] = r4
                    continue
                dn = 1 if (s > 0 and alive_v[s - 1]) else 0
                up = 1 if (s < N5 - 1 and alive_v[s]) else 0
                nv = dn + up
                rs = r4 + float(nv)
                z_deg[s] = rs
                p4s = max(0.0, float(P4[s]))
                p5_dn = max(0.0, float(P5[s - 1])) if dn else 0.0
                p5_up = max(0.0, float(P5[s])) if up else 0.0
                cs = (np_l * p4s + p5_dn + p5_up) / (np_l + float(nv))
                ks = float(Kh[s])
                for _ in range(32):
                    ks = max(0.0, ks + (eta_dt / 32.0) * (cs * clr.R_fast(gn, ks) - 2.0 * ks / rs))
                if ks < K_cut:
                    ks = 0.0
                Kh_next[s] = ks

            Kv_next = np.zeros(n_vert, dtype=np.float64)
            for s in range(n_vert):
                if not (Kh_next[s] > K_cut and Kh_next[s + 1] > K_cut):
                    continue
                rv = 0.5 * (z_deg[s] + z_deg[s + 1])
                cvs = max(0.0, float(P5[s]))
                kv = float(Kv[s])
                for _ in range(32):
                    kv = max(0.0, kv + (eta_dt / 32.0) * (cvs * clr.R_fast(gn, kv) - 2.0 * kv / rv))
                if kv < K_cut:
                    kv = 0.0
                Kv_next[s] = kv

            Kh = 0.5 * (Kh_next + Kh_next[::-1])
            Kv = 0.5 * (Kv_next + Kv_next[::-1])

        ia_now = float(C_G * float(np.sum(Kh)))
        cap_now = float(np.sum(P4 * Kh))
        hist_Kw.append(float(0.5 * (Kh[0] + Kh[-1])))
        hist_Kuv.append(float(Kh[0]))
        hist_ia.append(ia_now)
        hist_Ph_mean.append(float(np.mean(P4)))
        hist_Ph_wall.append(float(0.5 * (P4[0] + P4[-1])))
        hist_Ph_bulk.append(float(np.mean(P4[1:-1])) if N5 > 2 else float(P4[0]))
        hist_Pv.append(float(np.mean(P5)))
        hist_cap.append(cap_now)

        if mode == "living" and int(np.sum(Kh > K_cut)) == 0:
            collapsed = True
            break

    n_alive = int(np.sum(Kh > K_cut))
    wall_alive = bool((Kh[0] > K_cut) and (Kh[-1] > K_cut))
    if mode == "living":
        collapsed = (n_alive == 0) or (not wall_alive)

    k_peak_g = clr.K_peak[gn]
    w_tail = min(16, len(hist_Kw))
    sl_kw = ols_slope(hist_Kw[-w_tail:])
    sl_ia = ols_slope(hist_ia[-w_tail:])
    ia_final = float(C_G * float(np.sum(Kh))) if not collapsed else 0.0
    # R1 audit lesson: NEVER overwrite inv_alpha_bare_last16_mean with 0.0 sentinel! Store true mean of tail16!
    ia_tail_m = float(np.mean(hist_ia[-w_tail:]))
    ph_wall_tail_m = float(np.mean(hist_Ph_wall[-w_tail:]))
    ph_bulk_tail_m = float(np.mean(hist_Ph_bulk[-w_tail:]))
    ph_mean_tail_m = float(np.mean(hist_Ph_mean[-w_tail:]))
    pv_mean_tail_m = float(np.mean(hist_Pv[-w_tail:]))

    if mode != "living":
        stat_cls = f"{mode}_control"
    elif collapsed:
        stat_cls = "collapsed"
    elif (0.5 * (Kh[0] + Kh[-1]) <= k_peak_g) or (sl_kw < -0.005):
        stat_cls = "peeling"
    elif (
        (abs(sl_kw) <= 0.0015)
        and (abs(sl_ia) <= 0.025)
        and (abs(ia_final - ia_tail_m) <= 0.30)
        and (n_alive == N5)
    ):
        stat_cls = "stationary_alive"
    else:
        stat_cls = "alive_drifting"

    k_h_mean = float(np.mean(Kh[Kh > K_cut])) if n_alive > 0 else 0.0
    k_v_mean = float(np.mean(Kv[Kv > K_cut])) if np.any(Kv > K_cut) else 0.0
    xi_eff = float(xi_geom * math.sqrt(k_v_mean / k_h_mean)) if (k_h_mean > 0.0 and k_v_mean > 0.0) else 0.0

    rec = {
        "tag": tag, "geometry": geom, "group": gn, "N5": int(N5), "xi_geom": float(xi_geom),
        "mode": mode, "kappa_W": float(kappa_W),
        "Nf_eff": float(sp["Nf_default"] if Nf_eff is None else Nf_eff),
        "cold_start": bool(cold_start), "L": int(L), "seed_base": int(seed_base),
        "epochs_run": len(hist_Kw),
        "total_heatbath_sweeps": int(total_heatbath_sweeps),
        "total_meas_sweeps": int(total_meas_sweeps),
        "K_peak_group": float(k_peak_g),
        "n_alive_slices": n_alive, "wall_alive": wall_alive, "collapsed": collapsed,
        "stationarity_status": stat_cls,
        "K_wall_mean": float(0.5 * (Kh[0] + Kh[-1])),
        "K_bulk_mean": float(np.mean(Kh[1:-1])) if N5 > 2 else float(Kh[0]),
        "K_v_mean": k_v_mean, "xi_eff_mod77": xi_eff,
        "P_h_mean_last16": ph_mean_tail_m,
        "P_h_wall_last16": ph_wall_tail_m,
        "P_h_bulk_last16": ph_bulk_tail_m,
        "P_v_mean_last16": pv_mean_tail_m,
        "P_h_mean_final": float(np.mean(P4)),
        "P_h_wall_final": float(0.5 * (P4[0] + P4[-1])),
        "P_h_bulk_final": float(np.mean(P4[1:-1])) if N5 > 2 else float(P4[0]),
        "inv_alpha_bare": ia_final,
        "inv_alpha_bare_last16_mean": ia_tail_m,
        "coherence_capital_sum": float(hist_cap[-1]) if hist_cap else 0.0,
        "slope_Kw_last16": float(sl_kw),
        "slope_inv_alpha_last16": float(sl_ia),
        "K_h_profile": [float(x) for x in Kh],
        "K_v_profile": [float(x) for x in Kv],
        "P_h_profile": [float(x) for x in P4],
        "P_v_profile": [float(x) for x in P5],
        "K_wall_tail16": [float(x) for x in hist_Kw[-w_tail:]],
        "K_uv_tail16": [float(x) for x in hist_Kuv[-w_tail:]],
        "inv_alpha_bare_tail16": [float(x) for x in hist_ia[-w_tail:]],
    }
    if return_state_bufs:
        rec["_state_bufs"] = state_bufs
    return rec


# ---------------------------------------------------------------------------
# PART B0 — Native Calibrations & Z^4 1-Loop Equipartition Self-Test
# ---------------------------------------------------------------------------
def run_part_b0_calibrations(lib_a4: ctypes.CDLL, lib_z4: ctypes.CDLL) -> dict[str, Any]:
    # 1. Exact weak-coupling 1-loop equipartition self-test on 4D Z^4 (g0^2 = 0.05) for SU(5) & SO(10)
    # Exact analytical 1-loop value: 1 - <P> = (C_2(R) / 4) * g_0^2  with beta = (d_R / T_R) / g_0^2!
    equip_tests = {}
    for gn in ("SU(5)", "SO(10)"):
        sp = GROUPS[gn]
        g0sq = 0.05
        beta = (sp["d_R"] / sp["T_R"]) / g0sq
        p4, _ = call_c99_z4(lib_z4, 3, 1, gn, np.array([beta]), np.zeros(1), 50, 80, 1, 70001 + sp["N"], init_mode=0)
        vals = p4[:, 0]
        def_mc = 1.0 - float(np.mean(vals))
        def_se = float(np.std(vals, ddof=1) / math.sqrt(len(vals)))
        def_1l = 0.25 * sp["C2_R"] * g0sq
        rel_err = abs(def_mc - def_1l) / def_1l
        equip_tests[gn] = {
            "g0_sq": g0sq, "beta_z4": beta,
            "deficit_1loop_exact": def_1l,
            "deficit_mc": def_mc, "deficit_mc_se": def_se,
            "rel_err": rel_err, "pass_within_3pct": bool(rel_err < 0.03),
        }

    # 2. Native 4D Z^4 plaquette calibration P_4D^{Z^4}(g_0^2) for SU(5)
    g0_grid_su5 = [0.04, 0.08, 0.12, 0.16, 0.20, 0.25, 0.30, 0.36, 0.42, 0.48]
    p_z4_su5, p_z4_su5_se = [], []
    for idx, g0sq in enumerate(g0_grid_su5):
        beta = (5.0 / 0.5) / g0sq  # 2N / g0^2 = 10 / g0^2
        p4, _ = call_c99_z4(lib_z4, 3, 1, "SU(5)", np.array([beta]), np.zeros(1), 40, 48, 1, 71001 + 17 * idx, init_mode=0)
        vals = p4[:, 0]
        p_z4_su5.append(float(np.mean(vals)))
        p_z4_su5_se.append(float(np.std(vals, ddof=1) / math.sqrt(len(vals))))

    # 3. Native 4D A_4 plaquette calibration P_4D^{A_4}(g_0^2) for SU(3)
    g0_grid_su3 = [0.04, 0.08, 0.14, 0.22, 0.32, 0.44, 0.58, 0.75, 0.95, 1.15]
    p_a4_su3, p_a4_su3_se = [], []
    for idx, g0sq in enumerate(g0_grid_su3):
        beta = 2.0 * 3.0 / (math.sqrt(5.0) * g0sq)
        p4, _ = call_c99_a4(lib_a4, 3, 1, "SU(3)", np.array([beta]), np.zeros(1), 40, 48, 1, 72001 + 17 * idx, init_mode=0)
        vals = p4[:, 0]
        p_a4_su3.append(float(np.mean(vals)))
        p_a4_su3_se.append(float(np.std(vals, ddof=1) / math.sqrt(len(vals))))

    return {
        "z4_1loop_equipartition_self_tests": equip_tests,
        "z4_4d_su5_calibration": {"g0_sq_grid": g0_grid_su5, "P_MC": p_z4_su5, "P_se": p_z4_su5_se},
        "a4_4d_su3_calibration": {"g0_sq_grid": g0_grid_su3, "P_MC": p_a4_su3, "P_se": p_a4_su3_se},
    }


def make_figure_101b(out_path: Path, b1: dict, b2: dict, b3: dict, b4: dict) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(14.0, 9.8), dpi=160)
    fig.patch.set_facecolor("#0f1419")
    for ax in axes.flat:
        ax.set_facecolor("#151c24")
        ax.tick_params(colors="#d0d7de", labelsize=9)
        ax.xaxis.label.set_color("#d0d7de")
        ax.yaxis.label.set_color("#d0d7de")
        ax.title.set_color("#f0f6fc")
        for sp in ax.spines.values():
            sp.set_color("#30363d")

    # Panel 1: Z^4 vs A_4 SU(5) Living Bare Coupling vs N_5
    ax = axes[0, 0]
    z4_surv = [r for r in b1["z4_su5_runs"].values() if r["mode"] == "living" and r["cold_start"] and r["kappa_W"] == 0.0 and r["xi_geom"] == r["N5"]]
    z4_surv_unq = [r for r in b1["z4_su5_runs"].values() if r["mode"] == "living" and r["cold_start"] and r["kappa_W"] > 0.0 and r["xi_geom"] == r["N5"]]
    for lbl, rows, col, mk in [
        ("Z^4 SU(5) Living (quenched, xi=N5)", z4_surv, "#3fb950", "o"),
        ("Z^4 SU(5) Living (kappa=0.12, xi=N5)", z4_surv_unq, "#58a6ff", "s"),
    ]:
        xs = [r["N5"] for r in rows if not r["collapsed"]]
        ys = [r["inv_alpha_bare"] for r in rows if not r["collapsed"]]
        if xs:
            ax.plot(xs, ys, marker=mk, color=col, lw=2.0, ms=8, label=lbl)
        xc = [r["N5"] for r in rows if r["collapsed"]]
        if xc:
            ax.scatter(xc, [2.0] * len(xc), marker="x", color="#f85149", s=90, zorder=6)
    ax.axhline(43.7, color="#f85149", ls="--", lw=1.5, label="C5 SU(5) bare ceiling (~43.7)")
    ax.axhline(65.1, color="#d29922", ls=":", lw=1.5, label="A_4 SU(5) min alive (EXP-LP-100B: 65.1)")
    ax.set_xlabel("Slab Thickness N_5 (= xi_geom)")
    ax.set_ylabel("Living 4D Bare Coupling A_bare")
    ax.set_title("B1: Hypercubic Z^4 x N_5 SU(5) vs Four-Diamond Ceiling")
    ax.legend(fontsize=7.5, facecolor="#0f1419", edgecolor="#30363d", labelcolor="#d0d7de")
    ax.grid(color="#26303c", alpha=0.6)

    # Panel 2: L=3 vs L=4 Cold/Hot Stability at SU(4) N_5=7, xi=6.0
    ax = axes[0, 1]
    l4_keys = list(b2["l4_stability_runs"].keys())
    y_pos = np.arange(len(l4_keys))
    vals = [b2["l4_stability_runs"][k]["inv_alpha_bare"] for k in l4_keys]
    cols = [
        "#3fb950" if b2["l4_stability_runs"][k]["stationarity_status"] == "stationary_alive"
        else ("#d29922" if not b2["l4_stability_runs"][k]["collapsed"] else "#f85149")
        for k in l4_keys
    ]
    bars = ax.barh(y_pos, vals, color=cols, alpha=0.88)
    ax.axvline(44.93, color="#58a6ff", ls="--", lw=1.4, label="EXP-LP-100B L=3 Cold ref (44.93)")
    ax.set_yticks(y_pos)
    ax.set_yticklabels([k.replace("SU4_N7_xi6.0_", "") for k in l4_keys], fontsize=8.5)
    ax.set_xlabel("4D Bare Coupling A_bare (0 = Collapsed)")
    ax.set_title("B2: Decisive L=4 Cold/Hot Test at SU(4) N_5=7, xi=6.0")
    for b, v, k in zip(bars, vals, l4_keys):
        st = b2["l4_stability_runs"][k]["stationarity_status"]
        ax.text(v + 0.8, b.get_y() + b.get_height() / 2, f"{v:.2f} ({st})", va="center", color="#f0f6fc", fontsize=7.5)
    ax.set_xlim(0, 62)
    ax.legend(fontsize=7.5, facecolor="#0f1419", edgecolor="#30363d", labelcolor="#d0d7de")
    ax.grid(axis="x", color="#26303c", alpha=0.6)

    # Panel 3: Universal Casimir Budget Law Empirical Check across Stationary Groups & Geometries
    ax = axes[1, 0]
    cb_rows = b3["casimir_budget_stationary_table"]
    if cb_rows:
        x_th = [r["predicted_pref_times_C2R"] for r in cb_rows]
        y_mc = [r["empirical_delta_wall_times_A_bare"] for r in cb_rows]
        for r in cb_rows:
            col = "#58a6ff" if r["geometry"] == "A4" else "#3fb950"
            mk = "o" if r["geometry"] == "A4" else "s"
            ax.scatter(r["predicted_pref_times_C2R"], r["empirical_delta_wall_times_A_bare"], c=col, marker=mk, s=90, zorder=5)
            ax.annotate(f"{r['group']}({r['geometry']})", (r["predicted_pref_times_C2R"], r["empirical_delta_wall_times_A_bare"]),
                        textcoords="offset points", xytext=(5, 4), color="#d0d7de", fontsize=8)
        mx = max(max(x_th), max(y_mc)) * 1.15
        ax.plot([0, mx], [0, mx], color="#f0883e", ls="--", lw=1.4, label="Exact 1-loop identity y = x")
        ax.plot([0, mx], [0, 2.1 * mx], color="#8b949e", ls=":", lw=1.1, label="Non-pert wall factor ~2.1x")
    ax.set_xlabel("Analytic 1-Loop Casimir Budget (pi rho f / 3) C_2(R)")
    ax.set_ylabel("Empirical Living MC (1 - P_wall) * A_bare")
    ax.set_title("B3: Universal Casimir Budget (Stationary Slabs Only)")
    ax.legend(fontsize=7.5, facecolor="#0f1419", edgecolor="#30363d", labelcolor="#d0d7de")
    ax.grid(color="#26303c", alpha=0.6)

    # Panel 4: Control-Adjusted Living vs Profile-Matched Frozen Gain (P3, paired delta-method SE!)
    ax = axes[1, 1]
    p3_sum = b4["summary_by_case"]
    c_keys = [k for k in p3_sum.keys() if "src" in k]
    if not c_keys:
        c_keys = list(p3_sum.keys())
    xc = np.arange(len(c_keys))
    g_bulk = [p3_sum[k]["G_bulk_adj_ratio_of_means"] for k in c_keys]
    g_bulk_se = [p3_sum[k]["G_bulk_adj_delta_se"] for k in c_keys]
    g_wall = [p3_sum[k]["G_wall_adj_ratio_of_means"] for k in c_keys]
    g_wall_se = [p3_sum[k]["G_wall_adj_delta_se"] for k in c_keys]
    ax.bar(xc - 0.18, g_bulk, yerr=g_bulk_se, width=0.35, color="#58a6ff", capsize=4, label="G_bulk^adj (pert - null)")
    ax.bar(xc + 0.18, g_wall, yerr=g_wall_se, width=0.35, color="#3fb950", capsize=4, label="G_wall^adj (pert - null)")
    ax.axhline(1.0, color="#f85149", ls="--", lw=1.5, label="Profile-Matched Frozen Ceiling (G = 1)")
    ax.set_xticks(xc)
    ax.set_xticklabels([k.replace("_src", "\nsrc=").replace("_", " ") for k in c_keys], fontsize=7.5)
    ax.set_ylabel("Control-Adjusted Living Gain G_liv^adj")
    ax.set_title("B4 (P3): Control-Adjusted Living vs Profile-Frozen Gain")
    ax.legend(fontsize=7.5, facecolor="#0f1419", edgecolor="#30363d", labelcolor="#d0d7de")
    ax.grid(axis="y", color="#26303c", alpha=0.6)

    fig.suptitle("EXP-LP-101B — Native C99 5D Living vs. Frozen Multi-Geometry & Susceptibility Gain Showdown",
                 color="#f0f6fc", fontsize=12.5, fontweight="bold", y=0.98)
    plt.tight_layout(rect=[0, 0, 1, 0.955])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=160, facecolor=fig.get_facecolor())
    plt.close(fig)


def main() -> None:
    t0 = time.time()
    head, dirty = git_info()

    exp075_mod = load_module_ro("exp075_ro_101b", EXP075_PY)
    lib_a4 = exp075_mod.compile_c_engine(Path(tempfile.mkdtemp(prefix="exp101b_a4_")))
    lib_z4 = compile_z4_c99_lib()
    clr = MultiGroupCLRSolver101(exp075_mod)
    exp100b_data = json.loads(EXP100B_JSON.read_text())

    # ------------------------------------------------------------------
    # PART B0: Native Calibrations & Z^4 1-Loop Equipartition Self-Test
    # ------------------------------------------------------------------
    t_b0 = time.time()
    part_b0 = run_part_b0_calibrations(lib_a4, lib_z4)
    print(f"[B0] done in {time.time()-t_b0:.1f}s | SU(5) Z4 1L err={part_b0['z4_1loop_equipartition_self_tests']['SU(5)']['rel_err']:.4f}, SO(10) Z4 1L err={part_b0['z4_1loop_equipartition_self_tests']['SO(10)']['rel_err']:.4f}", flush=True)

    # ------------------------------------------------------------------
    # PART B1: Hypercubic Z^4 x N_5 SU(5) & SO(10) Living vs Frozen
    # ------------------------------------------------------------------
    t_b1 = time.time()
    z4_su5_specs = [
        # Quenched Z^4 SU(5) at xi = N_5 and xi = N_5 - 1
        ("Z4_SU5_N8_xi8_Q",   "Z4", "SU(5)",  8,  8.0, "living", 0.0,  6.0, True,  48, 3, 11001),
        ("Z4_SU5_N9_xi8_Q",   "Z4", "SU(5)",  9,  8.0, "living", 0.0,  6.0, True,  48, 3, 11002),
        ("Z4_SU5_N9_xi9_Q",   "Z4", "SU(5)",  9,  9.0, "living", 0.0,  6.0, True,  48, 3, 11003),
        ("Z4_SU5_N10_xi9_Q",  "Z4", "SU(5)", 10,  9.0, "living", 0.0,  6.0, True,  48, 3, 11004),
        ("Z4_SU5_N10_xi10_Q", "Z4", "SU(5)", 10, 10.0, "living", 0.0,  6.0, True,  48, 3, 11005),
        ("Z4_SU5_N11_xi10_Q", "Z4", "SU(5)", 11, 10.0, "living", 0.0,  6.0, True,  48, 3, 11006),
        ("Z4_SU5_N11_xi11_Q", "Z4", "SU(5)", 11, 11.0, "living", 0.0,  6.0, True,  48, 3, 11007),
        ("Z4_SU5_N12_xi12_Q", "Z4", "SU(5)", 12, 12.0, "living", 0.0,  6.0, True,  48, 3, 11008),
        # Unquenched kappa_W = 0.12 (Z^4 square hopping)
        ("Z4_SU5_N9_xi9_U",   "Z4", "SU(5)",  9,  9.0, "living", 0.12, 6.0, True,  48, 3, 11011),
        ("Z4_SU5_N10_xi10_U", "Z4", "SU(5)", 10, 10.0, "living", 0.12, 6.0, True,  48, 3, 11012),
        ("Z4_SU5_N11_xi11_U", "Z4", "SU(5)", 11, 11.0, "living", 0.12, 6.0, True,  48, 3, 11013),
        ("Z4_SU5_N12_xi12_U", "Z4", "SU(5)", 12, 12.0, "living", 0.12, 6.0, True,  48, 3, 11014),
        # Hot Haar metastability starts on Z^4 SU(5)
        ("Z4_SU5_N9_xi9_Q_Hot",   "Z4", "SU(5)",  9,  9.0, "living", 0.0,  6.0, False, 48, 3, 11021),
        ("Z4_SU5_N10_xi10_Q_Hot", "Z4", "SU(5)", 10, 10.0, "living", 0.0,  6.0, False, 48, 3, 11022),
        ("Z4_SU5_N10_xi10_U_Hot", "Z4", "SU(5)", 10, 10.0, "living", 0.12, 6.0, False, 48, 3, 11023),
        ("Z4_SU5_N11_xi11_U_Hot", "Z4", "SU(5)", 11, 11.0, "living", 0.12, 6.0, False, 48, 3, 11024),
        ("Z4_SU5_N12_xi12_U_Hot", "Z4", "SU(5)", 12, 12.0, "living", 0.12, 6.0, False, 48, 3, 11025),
        # Exact-sweep-matched Uniform Frozen controls on Z^4 SU(5)
        ("Z4_SU5_N10_xi10_Q_FrzUnif", "Z4", "SU(5)", 10, 10.0, "frozen_uniform", 0.0,  6.0, True, 48, 3, 11031),
        ("Z4_SU5_N10_xi10_U_FrzUnif", "Z4", "SU(5)", 10, 10.0, "frozen_uniform", 0.12, 6.0, True, 48, 3, 11032),
        ("Z4_SU5_N11_xi11_U_FrzUnif", "Z4", "SU(5)", 11, 11.0, "frozen_uniform", 0.12, 6.0, True, 48, 3, 11033),
    ]
    z4_so10_specs = [
        ("Z4_SO10_N13_xi13_Q", "Z4", "SO(10)", 13, 13.0, "living", 0.0, 3.0, True,  40, 3, 11101),
        ("Z4_SO10_N14_xi14_Q", "Z4", "SO(10)", 14, 14.0, "living", 0.0, 3.0, True,  40, 3, 11102),
        ("Z4_SO10_N15_xi15_Q", "Z4", "SO(10)", 15, 15.0, "living", 0.0, 3.0, True,  40, 3, 11103),
        ("Z4_SO10_N16_xi16_Q", "Z4", "SO(10)", 16, 16.0, "living", 0.0, 3.0, True,  40, 3, 11104),
        ("Z4_SO10_N15_xi15_Q_Hot", "Z4", "SO(10)", 15, 15.0, "living", 0.0, 3.0, False, 40, 3, 11105),
        ("Z4_SO10_N15_xi15_Q_FrzUnif", "Z4", "SO(10)", 15, 15.0, "frozen_uniform", 0.0, 3.0, True, 40, 3, 11106),
    ]

    def _exec_spec(sp_tuple):
        tag, geom, gn, N5, xi, mode, kw, nf, cold, nep, L, sb = sp_tuple
        return tag, run_slab_trajectory_101(lib_a4, lib_z4, clr, tag, geom, gn, N5, xi, mode, kw, nf, cold, nep, L, sb)

    with ThreadPoolExecutor(max_workers=8) as ex:
        res_b1_su5 = dict(ex.map(_exec_spec, z4_su5_specs))
        res_b1_so10 = dict(ex.map(_exec_spec, z4_so10_specs))

    # Add exact-sweep-matched Profile-Matched Frozen controls for the key surviving Z^4 SU(5) runs!
    z4_prof_jobs = []
    for k_src in ("Z4_SU5_N10_xi10_Q", "Z4_SU5_N10_xi10_U", "Z4_SU5_N11_xi11_U", "Z4_SU5_N12_xi12_U"):
        r = res_b1_su5[k_src]
        if not r["collapsed"]:
            z4_prof_jobs.append((
                f"{k_src}_FrzProf", "Z4", "SU(5)", r["N5"], r["xi_geom"], "frozen_profile",
                r["kappa_W"], r["Nf_eff"], True, r["epochs_run"], r["L"], r["seed_base"] + 500,
                np.array(r["K_h_profile"]), np.array(r["K_v_profile"]),
            ))

    def _exec_prof(t):
        tag, geom, gn, N5, xi, mode, kw, nf, cold, nep, L, sb, ikh, ikv = t
        return tag, run_slab_trajectory_101(lib_a4, lib_z4, clr, tag, geom, gn, N5, xi, mode, kw, nf, cold, nep, L, sb, init_Kh=ikh, init_Kv=ikv)

    with ThreadPoolExecutor(max_workers=8) as ex:
        res_b1_prof = dict(ex.map(_exec_prof, z4_prof_jobs))
    res_b1_su5.update(res_b1_prof)

    # Check if any cutoff-safe stationary Z^4 SU(5) living run clears the C5 bare ceiling (<= 43.7)!
    z4_su5_c5_survivors = [
        r for r in res_b1_su5.values()
        if r["mode"] == "living"
        and r["stationarity_status"] == "stationary_alive"
        and r["xi_geom"] <= r["N5"]
        and r["inv_alpha_bare"] <= 43.7
    ]

    # Reconciled 2-loop SU(5) C5/C1/S3c + Super-K proton-decay follow-up on surviving Z^4 SU(5) slabs (R1 P1-5):
    # Evaluates BOTH:
    #   Scheme S1 (`native_4D_Z4_cal_plus_KK`): uses B0's native 4D Z^4 SU(5) plaquette calibration P_4D^{Z^4}(g0^2)
    #     evaluated at g0^2 = 4pi/A_bare plus explicit 1-loop N_5 KK shift (7*5/(8pi))*ln(N_5) (same scheme as 100B!)
    #   Scheme S2 (`conditional_5D_MF_qstar_proxy`): direct 5D boosted A_MF = A_bare*P_5D + pure-gauge 1-loop
    #     conversion to q* = 3.4018/a (explicitly marked as conditional proxy pending reconciled 5D matching transport!)
    from scipy.integrate import solve_ivp as _solve_ivp
    exp100a_mod = load_module_ro("exp100a_ro_101b", REPO_ROOT / "experiments/lattice_physics/exp_lp100a_flat_slab_nogo_and_complete_su5_composite_higgs_audit.py")
    exp099a_mod = load_module_ro("exp099a_ro_101b", REPO_ROOT / "experiments/lattice_physics/exp_lp099a_conditional_top_down_alpha_and_threshold_audit.py")
    cats_100a = exp100a_mod.build_sector_catalogue()
    ext_pdg = exp100a_mod.PDG2024_EXTERNAL_BUNDLE
    mass_ratios = {k: ext_pdg[k] for k in ("m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ", "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ")}
    c1_DG_z4_su5 = 0.16995599 * 5.0 - 0.125 / 5.0  # Hasenfratz-Hasenfratz / Dashen-Gross exact SU(5) on Z^4
    c1_pl_z4_su5 = 2.4 / 4.0
    cal_z4 = part_b0["z4_4d_su5_calibration"]
    z4_su5_4d_interp = PchipInterpolator(np.asarray(cal_z4["g0_sq_grid"], dtype=np.float64), np.asarray(cal_z4["P_MC"], dtype=np.float64))

    def _run_2l_z4(A0, b, B, t_max, stop_idx=None):
        b_a = np.array([float(x) for x in b]); B_a = np.array([[float(x) for x in row] for row in B])
        def rhs(t, y):
            yy = np.maximum(y, 1e-6)
            return b_a / (2.0 * math.pi) + (B_a @ (1.0 / yy)) / (8.0 * math.pi ** 2)
        evs = None
        if stop_idx is not None:
            def ev(t, y): return y[stop_idx] - 1.0
            ev.terminal = True; ev.direction = -1; evs = [ev]
        sol = _solve_ivp(rhs, (0.0, t_max), A0, method="DOP853", rtol=1e-12, atol=1e-14, events=evs)
        hit = bool(evs and len(sol.t_events[0]) > 0)
        return (sol.y_events[0][0] if hit else sol.y[:, -1]), (float(sol.t_events[0][0]) if hit else float(sol.t[-1])), hit

    def _eval_z4_rg_scheme(scheme_name: str, A_u_fn) -> dict[str, Any]:
        rows = []
        for k_src in ("Z4_SU5_N9_xi9_U", "Z4_SU5_N10_xi10_Q", "Z4_SU5_N10_xi10_Q_Hot", "Z4_SU5_N10_xi10_U_Hot",
                      "Z4_SU5_N11_xi10_Q", "Z4_SU5_N11_xi11_Q", "Z4_SU5_N11_xi11_U", "Z4_SU5_N12_xi12_Q"):
            r = res_b1_su5[k_src]
            if r["collapsed"]:
                continue
            Ab = r["inv_alpha_bare"]; Pm = r["P_h_mean_last16"]; N5_r = r["N5"]
            A_u, meta_m = A_u_fn(Ab, Pm, N5_r)
            for sec_k in ("CaseC5_minimal_compH", "CaseC5_S3c_compH", "CaseC1_compH", "S3c_Singlet_Sp4_nW10"):
                sec = cats_100a[sec_k]
                b2, B2 = sec["seg2"]["b"], sec["seg2"]["B"]
                b3, B3 = sec["seg3"]["b"][:3], [row[:3] for row in sec["seg3"]["B"][:3]]
                A_s2_end, t_hc, hit = _run_2l_z4([A_u] * 4, b2, B2, 60.0, stop_idx=3)
                if (not hit) or np.any(A_s2_end[:3] <= 0.5):
                    continue
                for t3 in (3.0, 4.0, 5.0, 7.0):
                    A_mz, _, _ = _run_2l_z4(A_s2_end[:3], b3, B3, t3)
                    if np.any(A_mz <= 0.5):
                        continue
                    m = exp099a_mod.scheme_consistent_matching(A_mz.tolist(), mass_ratios, measured_delta_alpha_had5=ext_pdg["delta_alpha_had5_MZ"])
                    s2 = float(m["s2_5f_PDG_Eq10p27"]); als = float(m["alpha_s_5f_top_decoupled"]); a0 = float(m["alpha_OS_inv_0_measured_had5_arm"])
                    M_gut = ext_pdg["M_Z_GeV"] * math.exp(t_hc + t3)
                    tau_p = float(exp099a_mod.tau_p_4d_proxy(M_gut, A_u))
                    ok_s2 = abs(s2 - ext_pdg["sin2_thetaW_MSbar_MZ_5f"]) <= 0.0020
                    ok_as = abs(als - ext_pdg["alpha_s_MZ_5f"]) <= 0.0040
                    ok_a0 = abs(a0 - ext_pdg["inv_alpha_OS_0"]) <= 2.0
                    ok_p = tau_p >= 2.4e34
                    ok_h = bool(sec["strict_comp_higgs"])
                    rows.append({
                        "scheme": scheme_name, "tag": k_src, "sector": sec_k, "N5": N5_r, "xi_geom": r["xi_geom"],
                        "stationarity_status": r["stationarity_status"],
                        "A_bare": Ab, "A_U_input": A_u, **meta_m,
                        "t_hc": t_hc, "t3": t3, "sin2_thetaW_5f": s2, "alpha_s_5f": als, "inv_alpha_OS_0": a0,
                        "M_GUT_GeV": M_gut, "tau_p_4d_yr": tau_p,
                        "pdg_all3": bool(ok_s2 and ok_as and ok_a0), "superk_ok": ok_p, "strict_comp_higgs": ok_h,
                        "clears_all5": bool(ok_s2 and ok_as and ok_a0 and ok_p and ok_h and r["xi_geom"] <= N5_r),
                    })
        return {
            "scheme": scheme_name,
            "n_rows": len(rows),
            "superk_pass_count": sum(1 for row in rows if row["superk_ok"]),
            "pdg_all3_count": sum(1 for row in rows if row["pdg_all3"]),
            "clears_all5_count": sum(1 for row in rows if row["clears_all5"]),
            "rows": rows,
        }

    def _scheme_s1_native_4d_cal(Ab: float, Pm: float, N5_r: int):
        g0sq = 4.0 * math.pi / Ab
        p4d = float(max(0.1, min(1.0, float(z4_su5_4d_interp(min(g0sq, 0.48))))))
        A_mf_4d = Ab * p4d
        d_kk = (7.0 * 5.0 / (8.0 * math.pi)) * math.log(float(N5_r))
        # Also shift from boosted zero-residual scale q_MF=2.632853/a explicitly noted
        return float(A_mf_4d + d_kk), {"P_4D_cal": p4d, "A_MF_4D_cal": A_mf_4d, "Delta_A_KK_100B_formula": d_kk}

    def _scheme_s2_5d_mf_proxy(Ab: float, Pm: float, N5_r: int):
        A_mf = Ab * Pm
        A_ms_1a = A_mf - 4.0 * math.pi * (c1_DG_z4_su5 - c1_pl_z4_su5)
        A_ms_qs = A_ms_1a + (55.0 / (6.0 * math.pi)) * math.log(3.4018)
        return float(A_ms_qs), {"A_MF_5D": A_mf, "A_MS_1a_proxy": A_ms_1a, "A_MS_qstar_proxy": A_ms_qs}

    z4_rg_s1 = _eval_z4_rg_scheme("S1_native_4D_Z4_cal_plus_KK", _scheme_s1_native_4d_cal)
    z4_rg_s2 = _eval_z4_rg_scheme("S2_conditional_5D_MF_qstar_proxy", _scheme_s2_5d_mf_proxy)
    z4_su5_full_escape_hits = z4_rg_s1["clears_all5_count"] + z4_rg_s2["clears_all5_count"]
    print(
        f"[B1] done in {time.time()-t_b1:.1f}s | Z4 SU(5) C5-bare survivors={len(z4_su5_c5_survivors)} | "
        f"S1(native 4D cal): SuperK={z4_rg_s1['superk_pass_count']}/{z4_rg_s1['n_rows']}, all5={z4_rg_s1['clears_all5_count']} | "
        f"S2(5D proxy): SuperK={z4_rg_s2['superk_pass_count']}/{z4_rg_s2['n_rows']}, all5={z4_rg_s2['clears_all5_count']}",
        flush=True,
    )

    # ------------------------------------------------------------------
    # PART B2: A_4 x N_5 SU(4) Cyclic N_f=16 + Decisive L=4 Hot-Start Test
    # ------------------------------------------------------------------
    t_b2 = time.time()
    su4_nf16_specs = [
        ("A4_SU4_Nf16_N6_xi5.5",     "A4", "SU(4)", 6, 5.5, "living", 0.12, 16.0, True,  56, 3, 12001),
        ("A4_SU4_Nf16_N6_xi6.0",     "A4", "SU(4)", 6, 6.0, "living", 0.12, 16.0, True,  56, 3, 12002),
        ("A4_SU4_Nf16_N7_xi5.5",     "A4", "SU(4)", 7, 5.5, "living", 0.12, 16.0, True,  64, 3, 12003),
        ("A4_SU4_Nf16_N7_xi6.0",     "A4", "SU(4)", 7, 6.0, "living", 0.12, 16.0, True,  64, 3, 12004),
        ("A4_SU4_Nf16_N7_xi6.0_Hot", "A4", "SU(4)", 7, 6.0, "living", 0.12, 16.0, False, 64, 3, 12005),
        ("A4_SU4_Nf16_N7_xi6.5",     "A4", "SU(4)", 7, 6.5, "living", 0.12, 16.0, True,  64, 3, 12006),
        ("A4_SU4_Nf16_N7_xi6.5_Hot", "A4", "SU(4)", 7, 6.5, "living", 0.12, 16.0, False, 64, 3, 12007),
        ("A4_SU4_Nf16_N7_xi7.0",     "A4", "SU(4)", 7, 7.0, "living", 0.12, 16.0, True,  64, 3, 12008),
        ("A4_SU4_Nf16_N8_xi6.0",     "A4", "SU(4)", 8, 6.0, "living", 0.12, 16.0, True,  56, 3, 12009),
        ("A4_SU4_Nf16_N8_xi7.0",     "A4", "SU(4)", 8, 7.0, "living", 0.12, 16.0, True,  56, 3, 12010),
        ("A4_SU4_Nf16_N7_xi6.0_FrzUnif", "A4", "SU(4)", 7, 6.0, "frozen_uniform", 0.12, 16.0, True, 64, 3, 12011),
        ("A4_SU4_Nf16_N7_xi6.5_FrzUnif", "A4", "SU(4)", 7, 6.5, "frozen_uniform", 0.12, 16.0, True, 64, 3, 12012),
    ]
    # Decisive L=4 Cold & Hot Haar starts at SU(4) N_5=7, xi=6.0 (BOTH N_f=6 and N_f=16!)
    l4_stab_specs = [
        ("SU4_N7_xi6.0_Nf6_L3_Hot",   "A4", "SU(4)", 7, 6.0, "living", 0.12,  6.0, False, 64, 3, 12101),
        ("SU4_N7_xi6.0_Nf6_L4_Cold",  "A4", "SU(4)", 7, 6.0, "living", 0.12,  6.0, True,  56, 4, 12102),
        ("SU4_N7_xi6.0_Nf6_L4_Hot",   "A4", "SU(4)", 7, 6.0, "living", 0.12,  6.0, False, 56, 4, 12103),
        ("SU4_N7_xi6.0_Nf16_L4_Cold", "A4", "SU(4)", 7, 6.0, "living", 0.12, 16.0, True,  56, 4, 12104),
        ("SU4_N7_xi6.0_Nf16_L4_Hot",  "A4", "SU(4)", 7, 6.0, "living", 0.12, 16.0, False, 56, 4, 12105),
    ]

    with ThreadPoolExecutor(max_workers=8) as ex:
        res_b2_nf16 = dict(ex.map(_exec_spec, su4_nf16_specs))
        res_b2_l4 = dict(ex.map(_exec_spec, l4_stab_specs))

    # Profile-matched frozen controls for surviving N_f=16 SU(4) runs
    b2_prof_jobs = []
    for k_src in ("A4_SU4_Nf16_N7_xi6.0", "A4_SU4_Nf16_N7_xi6.5"):
        r = res_b2_nf16[k_src]
        if not r["collapsed"]:
            b2_prof_jobs.append((
                f"{k_src}_FrzProf", "A4", "SU(4)", r["N5"], r["xi_geom"], "frozen_profile",
                r["kappa_W"], r["Nf_eff"], True, r["epochs_run"], r["L"], r["seed_base"] + 500,
                np.array(r["K_h_profile"]), np.array(r["K_v_profile"]),
            ))
    with ThreadPoolExecutor(max_workers=4) as ex:
        res_b2_nf16.update(dict(ex.map(_exec_prof, b2_prof_jobs)))
    print(f"[B2] done in {time.time()-t_b2:.1f}s | L4 Nf6 Cold={res_b2_l4['SU4_N7_xi6.0_Nf6_L4_Cold']['stationarity_status']}, L4 Nf6 Hot={res_b2_l4['SU4_N7_xi6.0_Nf6_L4_Hot']['stationarity_status']}", flush=True)

    # ------------------------------------------------------------------
    # PART B3: A_4 x N_5 SU(3) Scan & Universal Casimir Budget Empirical Table
    # ------------------------------------------------------------------
    t_b3 = time.time()
    su3_specs = [
        ("A4_SU3_N4_xi2.5",      "A4", "SU(3)", 4, 2.50, "living", 0.12, 9.0, True,  56, 3, 13001),
        ("A4_SU3_N4_xi3.0",      "A4", "SU(3)", 4, 3.00, "living", 0.12, 9.0, True,  56, 3, 13002),
        ("A4_SU3_N4_xi3.5",      "A4", "SU(3)", 4, 3.50, "living", 0.12, 9.0, True,  56, 3, 13003),
        ("A4_SU3_N4_xi4.0",      "A4", "SU(3)", 4, 4.00, "living", 0.12, 9.0, True,  56, 3, 13004),
        ("A4_SU3_N5_xi2.5",      "A4", "SU(3)", 5, 2.50, "living", 0.12, 9.0, True,  56, 3, 13005),
        ("A4_SU3_N5_xi2.75",     "A4", "SU(3)", 5, 2.75, "living", 0.12, 9.0, True,  56, 3, 13006),
        ("A4_SU3_N5_xi3.0",      "A4", "SU(3)", 5, 3.00, "living", 0.12, 9.0, True,  56, 3, 13007),
        ("A4_SU3_N5_xi3.0_Hot",  "A4", "SU(3)", 5, 3.00, "living", 0.12, 9.0, False, 56, 3, 13008),
        ("A4_SU3_N5_xi3.5",      "A4", "SU(3)", 5, 3.50, "living", 0.12, 9.0, True,  56, 3, 13009),
        ("A4_SU3_N5_xi3.5_Hot",  "A4", "SU(3)", 5, 3.50, "living", 0.12, 9.0, False, 56, 3, 13010),
        ("A4_SU3_N5_xi4.0",      "A4", "SU(3)", 5, 4.00, "living", 0.12, 9.0, True,  56, 3, 13011),
        ("A4_SU3_N5_xi3.5_Q",    "A4", "SU(3)", 5, 3.50, "living", 0.0,  9.0, True,  56, 3, 13012),
        ("A4_SU3_N6_xi3.0",      "A4", "SU(3)", 6, 3.00, "living", 0.12, 9.0, True,  56, 3, 13013),
        ("A4_SU3_N6_xi3.5",      "A4", "SU(3)", 6, 3.50, "living", 0.12, 9.0, True,  56, 3, 13014),
        ("A4_SU3_N6_xi4.0",      "A4", "SU(3)", 6, 4.00, "living", 0.12, 9.0, True,  56, 3, 13015),
        ("A4_SU3_N5_xi3.5_FrzUnif", "A4", "SU(3)", 5, 3.50, "frozen_uniform", 0.12, 9.0, True, 56, 3, 13016),
    ]
    with ThreadPoolExecutor(max_workers=8) as ex:
        res_b3_su3 = dict(ex.map(_exec_spec, su3_specs))

    # Add profile-matched frozen control for A4_SU3_N5_xi3.5
    if not res_b3_su3["A4_SU3_N5_xi3.5"]["collapsed"]:
        r3 = res_b3_su3["A4_SU3_N5_xi3.5"]
        res_b3_su3["A4_SU3_N5_xi3.5_FrzProf"] = run_slab_trajectory_101(
            lib_a4, lib_z4, clr, "A4_SU3_N5_xi3.5_FrzProf", "A4", "SU(3)", r3["N5"], r3["xi_geom"],
            "frozen_profile", r3["kappa_W"], r3["Nf_eff"], True, r3["epochs_run"], r3["L"], r3["seed_base"] + 500,
            init_Kh=np.array(r3["K_h_profile"]), init_Kv=np.array(r3["K_v_profile"]),
        )

    # Assemble Cross-Group Empirical Casimir Budget Law Table (R1 P2-1: strictly separate stationary from peeling!)
    cb_stationary = []
    cb_nonstationary_peeling = []
    b3_100b = exp100b_data["parts"]["b3_native_su4_su2_5d_mc_scans"]
    b1_100b = exp100b_data["parts"]["b1_su5_multigeometry_living"]
    arch_samples = [
        ("A4", "SU(2)", b3_100b["SU2_N6_xi4.0"], "EXP-LP-100B"),
        ("A4", "SU(4)", b3_100b["SU4_N7_xi6.0"], "EXP-LP-100B"),
    ]
    su5_100b_flat = [
        r for r in b1_100b.values()
        if isinstance(r, dict) and r.get("geometry") == "flat" and r.get("stationarity_status") == "stationary_alive"
    ]
    if su5_100b_flat:
        su5_min = min(su5_100b_flat, key=lambda r: r["inv_alpha_bare"])
        arch_samples.append(("A4", "SU(5)", su5_min, "EXP-LP-100B"))

    for geom, gn, r, src in arch_samples:
        pw = float(r.get("P_h_wall_uv", r.get("P_h_wall_final", r.get("P_h_mean"))))
        delta_w = 1.0 - pw
        ia = float(r["inv_alpha_bare"])
        pred = GEOMS[geom]["pref"] * GROUPS[gn]["C2_R"]
        cb_stationary.append({
            "source": src, "tag": r["tag"], "geometry": geom, "group": gn,
            "stationarity_status": r["stationarity_status"],
            "N5": r["N5"], "xi_geom": r["xi_geom"], "inv_alpha_bare": ia,
            "delta_wall": delta_w, "empirical_delta_wall_times_A_bare": delta_w * ia,
            "predicted_pref_times_C2R": pred, "ratio_emp_over_1loop": (delta_w * ia) / pred,
        })

    fresh_pools = [
        ("A4", "SU(3)", list(res_b3_su3.values())),
        ("Z4", "SU(5)", list(res_b1_su5.values())),
        ("Z4", "SO(10)", list(res_b1_so10.values())),
    ]
    for geom, gn, pool in fresh_pools:
        alive_st = [r for r in pool if r["mode"] == "living" and r["stationarity_status"] == "stationary_alive"]
        if alive_st:
            rmin = min(alive_st, key=lambda r: r["inv_alpha_bare"])
            delta_w = 1.0 - float(rmin["P_h_wall_last16"])
            ia = float(rmin["inv_alpha_bare"])
            pred = GEOMS[geom]["pref"] * GROUPS[gn]["C2_R"]
            cb_stationary.append({
                "source": "EXP-LP-101B", "tag": rmin["tag"], "geometry": geom, "group": gn,
                "stationarity_status": rmin["stationarity_status"],
                "N5": rmin["N5"], "xi_geom": rmin["xi_geom"], "inv_alpha_bare": ia,
                "delta_wall": delta_w, "empirical_delta_wall_times_A_bare": delta_w * ia,
                "predicted_pref_times_C2R": pred, "ratio_emp_over_1loop": (delta_w * ia) / pred,
            })
        else:
            peel = [r for r in pool if r["mode"] == "living" and not r["collapsed"]]
            if peel:
                rmin = min(peel, key=lambda r: r["inv_alpha_bare"])
                delta_w = 1.0 - float(rmin["P_h_wall_last16"])
                ia = float(rmin["inv_alpha_bare"])
                pred = GEOMS[geom]["pref"] * GROUPS[gn]["C2_R"]
                cb_nonstationary_peeling.append({
                    "source": "EXP-LP-101B", "tag": rmin["tag"], "geometry": geom, "group": gn,
                    "stationarity_status": rmin["stationarity_status"],
                    "slope_Kw_last16": float(rmin["slope_Kw_last16"]),
                    "N5": rmin["N5"], "xi_geom": rmin["xi_geom"], "inv_alpha_bare": ia,
                    "delta_wall": delta_w, "empirical_delta_wall_times_A_bare": delta_w * ia,
                    "predicted_pref_times_C2R": pred, "ratio_emp_over_1loop": (delta_w * ia) / pred,
                })
    print(f"[B3] done in {time.time()-t_b3:.1f}s | SU(3) runs={len(res_b3_su3)}, stationary Casimir rows={len(cb_stationary)}, peeling contrast={len(cb_nonstationary_peeling)}", flush=True)

    # ------------------------------------------------------------------
    # PART B4 (P3): 4-Branch Control-Adjusted Living vs. Profile-Frozen Gain (R1 P1-6!)
    # ------------------------------------------------------------------
    # For EVERY seed: equilibrate Living at (kappa_W=0, ext_db_h=0) for 80 epochs, clone (Kh0, Kv0, sb0),
    # and run FOUR exact-sweep-matched (48 epochs, identical seed!) sibling continuations:
    #   (1) liv_pert (Living + source),    (2) liv_null (Living + ZERO source — drift control!)
    #   (3) frz_pert (FrozenProf + source),(4) frz_null (FrozenProf + ZERO source — drift control!)
    # Control-adjusted response: dP_liv_adj = P(liv_pert) - P(liv_null), dP_frz_adj = P(frz_pert) - P(frz_null)!
    # Uses 5 independent seeds on SU(4) xi=6.5 (src=0.15 and half-amplitude src=0.075) for clean linearity SE!
    t_b4 = time.time()
    p3_cases = [
        # (case_name, geom, group, N5, xi, Nf_eff, kappa_pert, ext_db_h, seeds)
        ("SU2_N7_xi7.0_src0.15",     "A4", "SU(2)", 7, 7.0,  6.0, 0.0,  0.15,  [14101, 14102, 14103]),
        ("SU3_N5_xi3.5_src0.15",     "A4", "SU(3)", 5, 3.5,  9.0, 0.0,  0.15,  [14201, 14202, 14203]),
        ("SU4_N7_xi6.5_src0.15",     "A4", "SU(4)", 7, 6.5, 16.0, 0.0,  0.15,  [14301, 14302, 14303, 14304, 14305]),
        ("SU4_N7_xi7.0_src0.15",     "A4", "SU(4)", 7, 7.0, 16.0, 0.0,  0.15,  [14401, 14402, 14403]),
        ("SU4_N7_xi6.5_src0.075",    "A4", "SU(4)", 7, 6.5, 16.0, 0.0,  0.075, [14501, 14502, 14503, 14504, 14505]),
        ("SU4_N7_xi6.5_kw0.12_phys", "A4", "SU(4)", 7, 6.5, 16.0, 0.12, 0.0,   [14601, 14602, 14603]),
    ]

    def _paired_ratio_delta_se(x: np.ndarray, y: np.ndarray) -> float:
        """Exact paired delta-method SE for ratio-of-means R = mean(x) / mean(y)."""
        n = len(x)
        mx, my = float(np.mean(x)), float(np.mean(y))
        if n < 2 or abs(my) < 1e-12:
            return float("nan")
        R = mx / my
        vx = float(np.var(x, ddof=1))
        vy = float(np.var(y, ddof=1))
        cxy = float(np.cov(x, y, ddof=1)[0, 1])
        # Var(mean(x)/mean(y)) ~ (1 / (n * my^2)) * (vx + R^2 * vy - 2 * R * cxy)
        var_R = max(0.0, (vx + (R ** 2) * vy - 2.0 * R * cxy) / (float(n) * (my ** 2)))
        return float(math.sqrt(var_R))

    def _run_p3_quadruplet(args):
        cname, geom, gn, N5, xi, nf, kw_p, edbh, sd = args
        # Step 1: Equilibrate Living at (kappa_W=0, ext_db_h=0) for 80 epochs
        r0 = run_slab_trajectory_101(
            lib_a4, lib_z4, clr, f"P3_{cname}_s{sd}_baseQ", geom, gn, N5, xi,
            "living", 0.0, nf, True, 80, 3, sd, return_state_bufs=True,
        )
        sb0 = r0.pop("_state_bufs")
        Kh0 = np.array(r0["K_h_profile"], dtype=np.float64)
        Kv0 = np.array(r0["K_v_profile"], dtype=np.float64)
        # Step 2: FOUR exact-sweep-matched sibling continuations from IDENTICAL (Kh0, Kv0, sb0) & RNG stream!
        r_liv_p = run_slab_trajectory_101(
            lib_a4, lib_z4, clr, f"P3_{cname}_s{sd}_livPert", geom, gn, N5, xi,
            "living", kw_p, nf, True, 48, 3, sd + 10000,
            init_Kh=Kh0, init_Kv=Kv0, init_state_bufs=sb0, ext_db_h=edbh,
        )
        r_liv_0 = run_slab_trajectory_101(
            lib_a4, lib_z4, clr, f"P3_{cname}_s{sd}_livNull", geom, gn, N5, xi,
            "living", 0.0, nf, True, 48, 3, sd + 10000,
            init_Kh=Kh0, init_Kv=Kv0, init_state_bufs=sb0, ext_db_h=0.0,
        )
        r_frz_p = run_slab_trajectory_101(
            lib_a4, lib_z4, clr, f"P3_{cname}_s{sd}_frzPert", geom, gn, N5, xi,
            "frozen_profile", kw_p, nf, True, 48, 3, sd + 10000,
            init_Kh=Kh0, init_Kv=Kv0, init_state_bufs=sb0, ext_db_h=edbh,
        )
        r_frz_0 = run_slab_trajectory_101(
            lib_a4, lib_z4, clr, f"P3_{cname}_s{sd}_frzNull", geom, gn, N5, xi,
            "frozen_profile", 0.0, nf, True, 48, 3, sd + 10000,
            init_Kh=Kh0, init_Kv=Kv0, init_state_bufs=sb0, ext_db_h=0.0,
        )
        # Control-adjusted responses (exact pert - null within each branch!)
        dPb_liv_adj = r_liv_p["P_h_bulk_last16"] - r_liv_0["P_h_bulk_last16"]
        dPb_frz_adj = r_frz_p["P_h_bulk_last16"] - r_frz_0["P_h_bulk_last16"]
        dPw_liv_adj = r_liv_p["P_h_wall_last16"] - r_liv_0["P_h_wall_last16"]
        dPw_frz_adj = r_frz_p["P_h_wall_last16"] - r_frz_0["P_h_wall_last16"]
        # Raw (pert - base) kept alongside for audit traceability
        dPb_liv_raw = r_liv_p["P_h_bulk_last16"] - r0["P_h_bulk_last16"]
        dPb_frz_raw = r_frz_p["P_h_bulk_last16"] - r0["P_h_bulk_last16"]
        dPw_liv_raw = r_liv_p["P_h_wall_last16"] - r0["P_h_wall_last16"]
        dPw_frz_raw = r_frz_p["P_h_wall_last16"] - r0["P_h_wall_last16"]

        sweeps_ok = (
            len({r_liv_p["total_heatbath_sweeps"], r_liv_0["total_heatbath_sweeps"], r_frz_p["total_heatbath_sweeps"], r_frz_0["total_heatbath_sweeps"]}) == 1
            and len({r_liv_p["total_meas_sweeps"], r_liv_0["total_meas_sweeps"], r_frz_p["total_meas_sweeps"], r_frz_0["total_meas_sweeps"]}) == 1
        )
        return cname, sd, {
            "seed": sd, "ext_db_h": edbh, "kappa_W_pert": kw_p,
            "base_stationary": r0["stationarity_status"],
            "liv_pert_stationary": r_liv_p["stationarity_status"],
            "liv_null_stationary": r_liv_0["stationarity_status"],
            "sweeps_exact_match_all4": sweeps_ok,
            "dP_bulk_liv_adj": dPb_liv_adj, "dP_bulk_frz_adj": dPb_frz_adj,
            "dP_wall_liv_adj": dPw_liv_adj, "dP_wall_frz_adj": dPw_frz_adj,
            "dP_bulk_liv_raw": dPb_liv_raw, "dP_bulk_frz_raw": dPb_frz_raw,
            "dP_wall_liv_raw": dPw_liv_raw, "dP_wall_frz_raw": dPw_frz_raw,
            "dK_wall_liv_adj": r_liv_p["K_wall_mean"] - r_liv_0["K_wall_mean"],
            "dK_bulk_liv_adj": r_liv_p["K_bulk_mean"] - r_liv_0["K_bulk_mean"],
            "dA_bare_liv_adj": r_liv_p["inv_alpha_bare"] - r_liv_0["inv_alpha_bare"],
            "G_bulk_adj": (dPb_liv_adj / dPb_frz_adj) if abs(dPb_frz_adj) > 1e-12 else None,
            "G_wall_adj": (dPw_liv_adj / dPw_frz_adj) if abs(dPw_frz_adj) > 1e-12 else None,
            "base_rec": r0, "liv_pert_rec": r_liv_p, "liv_null_rec": r_liv_0,
            "frz_pert_rec": r_frz_p, "frz_null_rec": r_frz_0,
        }

    p3_tasks = [
        (cname, geom, gn, N5, xi, nf, kw_p, edbh, sd)
        for (cname, geom, gn, N5, xi, nf, kw_p, edbh, seeds) in p3_cases
        for sd in seeds
    ]
    with ThreadPoolExecutor(max_workers=8) as ex:
        p3_raw = list(ex.map(_run_p3_quadruplet, p3_tasks))

    p3_by_case: dict[str, list[dict[str, Any]]] = {c[0]: [] for c in p3_cases}
    for cname, _, rec in p3_raw:
        p3_by_case[cname].append(rec)

    p3_summary: dict[str, Any] = {}
    for cname, rows in p3_by_case.items():
        dPb_l = np.array([r["dP_bulk_liv_adj"] for r in rows])
        dPb_f = np.array([r["dP_bulk_frz_adj"] for r in rows])
        dPw_l = np.array([r["dP_wall_liv_adj"] for r in rows])
        dPw_f = np.array([r["dP_wall_frz_adj"] for r in rows])
        dPb_lr = np.array([r["dP_bulk_liv_raw"] for r in rows])
        dPb_fr = np.array([r["dP_bulk_frz_raw"] for r in rows])
        dPw_lr = np.array([r["dP_wall_liv_raw"] for r in rows])
        dPw_fr = np.array([r["dP_wall_frz_raw"] for r in rows])
        Gb_seeds = np.array([r["G_bulk_adj"] for r in rows if r["G_bulk_adj"] is not None], dtype=np.float64)
        Gw_seeds = np.array([r["G_wall_adj"] for r in rows if r["G_wall_adj"] is not None], dtype=np.float64)
        dPw_f_se = float(np.std(dPw_f, ddof=1) / math.sqrt(len(rows)))
        dPb_f_se = float(np.std(dPb_f, ddof=1) / math.sqrt(len(rows)))
        p3_summary[cname] = {
            "n_seeds": len(rows),
            "n_base_stationary": sum(1 for r in rows if r["base_stationary"] == "stationary_alive"),
            "all_sweeps_matched": all(r["sweeps_exact_match_all4"] for r in rows),
            "dP_bulk_liv_adj_mean": float(np.mean(dPb_l)), "dP_bulk_liv_adj_se": float(np.std(dPb_l, ddof=1) / math.sqrt(len(rows))),
            "dP_bulk_frz_adj_mean": float(np.mean(dPb_f)), "dP_bulk_frz_adj_se": dPb_f_se,
            "dP_wall_liv_adj_mean": float(np.mean(dPw_l)), "dP_wall_liv_adj_se": float(np.std(dPw_l, ddof=1) / math.sqrt(len(rows))),
            "dP_wall_frz_adj_mean": float(np.mean(dPw_f)), "dP_wall_frz_adj_se": dPw_f_se,
            "snr_wall_frz_adj": float(np.mean(dPw_f) / max(dPw_f_se, 1e-12)),
            "snr_bulk_frz_adj": float(np.mean(dPb_f) / max(dPb_f_se, 1e-12)),
            "dK_wall_liv_adj_mean": float(np.mean([r["dK_wall_liv_adj"] for r in rows])),
            "dK_bulk_liv_adj_mean": float(np.mean([r["dK_bulk_liv_adj"] for r in rows])),
            "dA_bare_liv_adj_mean": float(np.mean([r["dA_bare_liv_adj"] for r in rows])),
            "G_bulk_adj_ratio_of_means": float(np.mean(dPb_l) / np.mean(dPb_f)) if abs(np.mean(dPb_f)) > 1e-12 else None,
            "G_bulk_adj_delta_se": _paired_ratio_delta_se(dPb_l, dPb_f),
            "G_wall_adj_ratio_of_means": float(np.mean(dPw_l) / np.mean(dPw_f)) if abs(np.mean(dPw_f)) > 1e-12 else None,
            "G_wall_adj_delta_se": _paired_ratio_delta_se(dPw_l, dPw_f),
            "G_bulk_raw_ratio_of_means": float(np.mean(dPb_lr) / np.mean(dPb_fr)) if abs(np.mean(dPb_fr)) > 1e-12 else None,
            "G_wall_raw_ratio_of_means": float(np.mean(dPw_lr) / np.mean(dPw_fr)) if abs(np.mean(dPw_fr)) > 1e-12 else None,
            "all_seeds_G_wall_adj_gt_1": bool(np.all(Gw_seeds > 1.0)),
            "all_seeds_G_bulk_adj_gt_1": bool(np.all(Gb_seeds > 1.0)),
        }
    g_full = p3_summary["SU4_N7_xi6.5_src0.15"]["G_wall_adj_ratio_of_means"]
    g_full_se = p3_summary["SU4_N7_xi6.5_src0.15"]["G_wall_adj_delta_se"]
    g_half = p3_summary["SU4_N7_xi6.5_src0.075"]["G_wall_adj_ratio_of_means"]
    g_half_se = p3_summary["SU4_N7_xi6.5_src0.075"]["G_wall_adj_delta_se"]
    lin_z = abs(g_full - g_half) / max(math.sqrt(g_full_se ** 2 + g_half_se ** 2), 1e-12)
    print(
        f"[B4/P3] done in {time.time()-t_b4:.1f}s | G_wall_adj(0.15): SU(2)={p3_summary['SU2_N7_xi7.0_src0.15']['G_wall_adj_ratio_of_means']:.3f}, "
        f"SU(3)={p3_summary['SU3_N5_xi3.5_src0.15']['G_wall_adj_ratio_of_means']:.3f}, "
        f"SU(4,6.5)={g_full:.3f}±{g_full_se:.3f}, SU(4,6.5,half)={g_half:.3f}±{g_half_se:.3f} (z={lin_z:.2f})",
        flush=True,
    )

    part_b1 = {
        "z4_su5_runs": res_b1_su5,
        "z4_so10_runs": res_b1_so10,
        "z4_su5_c5_ceiling_survivor_count": len(z4_su5_c5_survivors),
        "z4_su5_c5_ceiling_survivor_tags": [r["tag"] for r in z4_su5_c5_survivors],
        "z4_su5_2loop_rg_and_superk_by_scheme": {
            "S1_native_4D_Z4_cal_plus_KK": z4_rg_s1,
            "S2_conditional_5D_MF_qstar_proxy": z4_rg_s2,
        },
        "z4_su5_full_5gate_escape_hits_both_schemes": z4_su5_full_escape_hits,
    }
    part_b2 = {
        "su4_nf16_runs": res_b2_nf16,
        "l4_stability_runs": res_b2_l4,
        "l4_nf6_cold_alive": bool(not res_b2_l4["SU4_N7_xi6.0_Nf6_L4_Cold"]["collapsed"]),
        "l4_nf6_hot_alive": bool(not res_b2_l4["SU4_N7_xi6.0_Nf6_L4_Hot"]["collapsed"]),
        "l4_nf16_cold_alive": bool(not res_b2_l4["SU4_N7_xi6.0_Nf16_L4_Cold"]["collapsed"]),
        "l4_nf16_hot_alive": bool(not res_b2_l4["SU4_N7_xi6.0_Nf16_L4_Hot"]["collapsed"]),
    }
    part_b3 = {
        "su3_a4_runs": res_b3_su3,
        "casimir_budget_stationary_table": cb_stationary,
        "casimir_budget_nonstationary_peeling_contrast": cb_nonstationary_peeling,
    }
    part_b4 = {
        "summary_by_case": p3_summary,
        "half_vs_full_amplitude_linearity_test": {
            "G_wall_adj_src0.15": g_full, "se_0.15": g_full_se,
            "G_wall_adj_src0.075": g_half, "se_0.075": g_half_se,
            "z_diff": lin_z, "consistent_within_2sigma": bool(lin_z <= 2.0),
        },
        "operating_point_attribution_caveat": (
            "Each gauge group is probed near its own stationary living regime (SU(2) N5=7 xi=7.0, "
            "SU(3) N5=5 xi=3.5, SU(4) N5=7 xi=6.5 & 7.0); the observed ordering SU(4) > SU(3) > SU(2) > 1 "
            "reflects the combined gauge-group response and proximity to the living saddle-node cliff."
        ),
        "per_seed_quadruplets": p3_by_case,
    }

    make_figure_101b(OUT_FIG, part_b1, part_b2, part_b3, part_b4)

    # Exact matched sweep audit across ALL Living vs Frozen pairs in B1, B2, B3, B4!
    sweep_checks = [
        res_b1_su5["Z4_SU5_N10_xi10_Q"]["total_heatbath_sweeps"] == res_b1_su5["Z4_SU5_N10_xi10_Q_FrzUnif"]["total_heatbath_sweeps"],
        res_b1_su5["Z4_SU5_N10_xi10_U"]["total_heatbath_sweeps"] == res_b1_su5["Z4_SU5_N10_xi10_U_FrzUnif"]["total_heatbath_sweeps"],
        res_b2_nf16["A4_SU4_Nf16_N7_xi6.0"]["total_heatbath_sweeps"] == res_b2_nf16["A4_SU4_Nf16_N7_xi6.0_FrzUnif"]["total_heatbath_sweeps"],
        res_b3_su3["A4_SU3_N5_xi3.5"]["total_heatbath_sweeps"] == res_b3_su3["A4_SU3_N5_xi3.5_FrzUnif"]["total_heatbath_sweeps"],
        all(s["all_sweeps_matched"] for s in p3_summary.values()),
    ]
    for k_src in ("Z4_SU5_N10_xi10_Q", "Z4_SU5_N10_xi10_U", "Z4_SU5_N11_xi11_U", "Z4_SU5_N12_xi12_U"):
        if f"{k_src}_FrzProf" in res_b1_su5:
            sweep_checks.append(res_b1_su5[k_src]["total_heatbath_sweeps"] == res_b1_su5[f"{k_src}_FrzProf"]["total_heatbath_sweeps"])

    # STRICT SEPARATION: gates B01-B08 check TECHNICAL & STATISTICAL AUDIT INTEGRITY ONLY!
    # Physics hypotheses are evaluated independently in `verdicts.physics_outcomes` & `physics_verdict`!
    src_keys = ("SU2_N7_xi7.0_src0.15", "SU3_N5_xi3.5_src0.15", "SU4_N7_xi6.5_src0.15", "SU4_N7_xi7.0_src0.15")
    gates = {
        "B01_z4_1loop_equipartition_self_test_pass": bool(
            part_b0["z4_1loop_equipartition_self_tests"]["SU(5)"]["pass_within_3pct"]
            and part_b0["z4_1loop_equipartition_self_tests"]["SO(10)"]["pass_within_3pct"]
        ),
        "B02_native_calibrations_monotonic_and_complete": bool(
            all(part_b0["z4_4d_su5_calibration"]["P_MC"][i] > part_b0["z4_4d_su5_calibration"]["P_MC"][i + 1] for i in range(9))
            and all(part_b0["a4_4d_su3_calibration"]["P_MC"][i] > part_b0["a4_4d_su3_calibration"]["P_MC"][i + 1] for i in range(9))
        ),
        "B03_z4_su5_so10_and_both_rg_schemes_complete": bool(
            len(res_b1_su5) >= 20 and len(res_b1_so10) == 6
            and z4_rg_s1["n_rows"] >= 20 and z4_rg_s2["n_rows"] >= 20
        ),
        "B04_su4_nf16_and_l4_hot_stability_complete": bool(len(res_b2_nf16) >= 12 and len(res_b2_l4) == 5),
        "B05_su3_scan_and_stationary_casimir_budget_complete": bool(len(res_b3_su3) >= 16 and len(cb_stationary) >= 5),
        "B06_p3_4branch_control_adjusted_source_probe_high_snr": bool(
            all(p3_summary[k]["snr_wall_frz_adj"] > 5.0 and p3_summary[k]["snr_bulk_frz_adj"] > 5.0 for k in src_keys)
        ),
        "B07_p3_half_amplitude_4branch_well_resolved_and_finite": bool(
            p3_summary["SU4_N7_xi6.5_src0.075"]["snr_wall_frz_adj"] > 5.0
            and math.isfinite(lin_z)
            and all(math.isfinite(p3_summary[k]["G_wall_adj_ratio_of_means"]) and math.isfinite(p3_summary[k]["G_wall_adj_delta_se"]) for k in src_keys)
        ),
        "B08_exact_matched_sweep_budgets_living_vs_frozen_all_branches": bool(all(sweep_checks)),
    }

    audit_integrity = "AUDIT_PASS" if all(gates.values()) else "AUDIT_FAIL"
    z4_bare_escape = len(z4_su5_c5_survivors) > 0
    z4_full_escape = z4_su5_full_escape_hits > 0
    l4_survives = part_b2["l4_nf6_cold_alive"] and part_b2["l4_nf6_hot_alive"] and part_b2["l4_nf16_cold_alive"] and part_b2["l4_nf16_hot_alive"]
    p3_all_gt1 = all(
        p3_summary[k]["G_wall_adj_ratio_of_means"] > 1.0 and p3_summary[k]["all_seeds_G_wall_adj_gt_1"]
        for k in src_keys
    )
    p3_half_gt1 = (
        p3_summary["SU4_N7_xi6.5_src0.075"]["G_wall_adj_ratio_of_means"] > 1.0
        and p3_summary["SU4_N7_xi6.5_src0.075"]["all_seeds_G_wall_adj_gt_1"]
    )
    p3_linear_2sigma = bool(lin_z <= 2.0)
    p3_hierarchy = (
        p3_summary["SU4_N7_xi6.5_src0.15"]["G_wall_adj_ratio_of_means"]
        > p3_summary["SU3_N5_xi3.5_src0.15"]["G_wall_adj_ratio_of_means"]
        > p3_summary["SU2_N7_xi7.0_src0.15"]["G_wall_adj_ratio_of_means"]
        > 1.0
    )
    p3_wall_gt_bulk = (
        p3_summary["SU4_N7_xi6.5_src0.15"]["G_wall_adj_ratio_of_means"]
        > p3_summary["SU4_N7_xi6.5_src0.15"]["G_bulk_adj_ratio_of_means"]
    )
    physics_outcomes = {
        "Z4_SU5_clears_A4_C5_bare_ceiling": z4_bare_escape,
        "Z4_SU5_clears_full_5gate_RG_and_SuperK_either_scheme": z4_full_escape,
        "SU4_N7_xi6_L4_cold_and_hot_thermodynamically_alive_Nf6_and_Nf16": l4_survives,
        "P3_control_adjusted_living_gain_beats_profile_frozen_all_strong_probes": p3_all_gt1,
        "P3_control_adjusted_half_amplitude_gt_1_all_seeds": p3_half_gt1,
        "P3_half_vs_full_amplitude_consistent_within_2sigma": p3_linear_2sigma,
        "P3_nonabelian_plus_cliff_ordering_SU4_gt_SU3_gt_SU2_gt_1": p3_hierarchy,
        "P3_SU4_wall_gain_gt_bulk_gain": p3_wall_gt_bulk,
    }
    physics_verdict = (
        f"Z4_SU5_BARE_ESCAPE={'YES' if z4_bare_escape else 'NO'}__"
        f"Z4_SU5_FULL_5GATE={'YES' if z4_full_escape else 'NO'}__"
        f"SU4_L4_HOT_STABLE={'YES' if l4_survives else 'NO'}__"
        f"P3_ADJ_GAIN={'YES' if p3_all_gt1 else 'NO'}__"
        f"P3_LINEAR_2SIG={'YES' if p3_linear_2sigma else 'NO'}"
    )

    payload = sanitize_json({
        "experiment": "EXP-LP-101B",
        "title": "Native C99 5D Living vs. Frozen Multi-Geometry (Z^4/A_4), SU(4) L=4 Stability & Susceptibility Gain Showdown (Rung 2.6)",
        "lean_module": str(LEAN_MOD101.relative_to(REPO_ROOT)),
        "lean_module_sha256": sha256_file(LEAN_MOD101),
        "script_relpath": str(Path(__file__).resolve().relative_to(REPO_ROOT)),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        "git_head": head,
        "git_worktree_dirty": dirty,
        "elapsed_s": round(time.time() - t0, 3),
        "locked_input_sha256s": {
            "exp_lp100b_results.json": sha256_file(EXP100B_JSON),
            "exp_lp101a_results.json": sha256_file(EXP101A_JSON) if EXP101A_JSON.exists() else None,
        },
        "verdicts": {
            "audit_integrity": audit_integrity,
            "physics_verdict": physics_verdict,
            "physics_outcomes": physics_outcomes,
        },
        "gates": gates,
        "all_gates_passed": all(gates.values()),
        "parts": {
            "b0_native_calibrations_and_z4_equipartition": part_b0,
            "b1_z4_su5_and_so10_showdown": part_b1,
            "b2_su4_nf16_and_l4_stability": part_b2,
            "b3_su3_a4_and_casimir_budget": part_b3,
            "b4_p3_living_vs_profile_frozen_gain": part_b4,
        },
        "figure_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
        "figure_sha256": sha256_file(OUT_FIG),
    })

    OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(payload, indent=2) + "\n"
    OUT_JSON.write_text(raw, encoding="utf-8")
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n", encoding="utf-8")

    print(f"EXP-LP-101B finished in {payload['elapsed_s']}s | git_head={head[:12]} dirty={dirty}")
    print(f"  audit_integrity={audit_integrity} | physics_verdict={physics_verdict}")
    print(f"  all_gates_passed={payload['all_gates_passed']} | sha256={digest}")
    for gk, gv in gates.items():
        print(f"    {gk}: {'PASS' if gv else 'FAIL'}")


if __name__ == "__main__":
    main()

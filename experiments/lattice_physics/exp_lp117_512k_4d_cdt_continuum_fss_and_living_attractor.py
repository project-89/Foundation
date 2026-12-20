#!/usr/bin/env python3
"""
EXP-LP-117 (Rung 2.20 / Target 3C-2 — Large-Volume 32k -> 512k Constant-Aspect-Ratio 4D CDT
Continuum-Limit FSS & Living CliffordCLR Two-Start Attractor Audit).

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw.lean (Module 117)

Core Paradigm:
  "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
   ALWAYS ON A LIVING LATTICE (dK/dt != 0)."

Structural Upgrades Closing EXP-LP-115C R2's Open 4D CDT Barriers:
  1. Lifts CDT_MAX_T_SLICES from 128 -> 256 and upgrades ALL simplicial hash tables (HT1/HT2/HT3/HT4)
     from 16-bit to 21-bit vertex IDs (zero uint16_t overflow up to >2M vertices, CDT_MAX_N4 = 660,000),
     enabling a full 16x 4D spacetime volume ladder at approximately constant aspect ratio
     T / N_4^(1/4) in [5.83, 6.00] (nominal target ~6.00; exact 2.00x temporal extent doubling 80 -> 160):
       32k (T=80) -> 64k (T=96) -> 128k (T=114) -> 256k (T=136) -> 512k (T=160)
     (verified by ST1 exact detailed balance < 1e-13 and ST2 4D PL-manifold link Euler checks on BOTH
     cache-optimal small and T=160 big binaries).
  2. Switches quadratic volume fixing from N_41-only to EXACT TOTAL-N_4 fixing eps*(N_4 - N_4_bar)^2
     (Module 117 Part 1): eliminates the replica-to-replica Delta_eff = Delta - delta_K4 asymmetry
     contamination that inflated between-replica r32 variance (53%-88%) in EXP-LP-115C R2.
  3. Runs ALL FIVE volumes (32k -> 512k) fresh in one uniform pipeline with 4 independent replicas per
     (point, tier), deep N_4-scaled thermalization (20M -> 96M moves), uniform 4-replica leave-one-out
     jackknife SEs (Method A Wishart-GLS, Hartlap-debiased Method A, and Method B Conditional Fisher-GLS),
     ANOVA within-vs-between replica susceptibility decomposition, and per-replica drift & lag-1 checks
     across three decisive static points:
       - S0_K22_D60  (k0=2.20,  D=0.60): Canonical textbook Ambjorn-Gorlich-Jurkiewicz-Loll deep C_dS
       - S1_K22_D06  (k0=2.20,  D=0.06): Textbook 2nd-order C_dS <-> C_b boundary approach (D_c ~ 0.04)
       - S2_P2_372_18 (k0=3.72, D=0.18): Direct continuation of EXP-LP-078 / EXP-LP-115C Route-#2 corridor
  4. Part 2 (ALWAYS A LIVING LATTICE, dK/dt != 0): Runs zero-parameter Living CliffordCLR (L_Align_57,
     (r_SL, r_TL) = (5, 7)) across ALL FIVE scaled volumes (32k -> 512k, T = 80 -> 160) from TWO opposite
     initial conditions (Init A: (2.20, 0.60) vs. Init B: (3.72, 0.18)) against end-to-end executed
     Frozen-CLR controls (dK/dt = 0) to test both (a) autonomous two-start attractor convergence to a
     universal 4D de Sitter phase and (b) whether bare L_Align_57 self-locks at Planck scale or flows
     toward the C_b UV continuum boundary as N_4 grows 16x.
  5. Part 3 (Two-Start Hysteresis Control at 64k, T=96): Compares gentle-droplet Cold starts vs. zero-bias
     flat-cylinder Warm starts at S0_K22_D60 and S1_K22_D06 to audit initialization memory erasure.
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ProcessPoolExecutor, as_completed
from pathlib import Path
from typing import Any, Dict, List, Tuple

import mpmath as mp
import numpy as np
from scipy.optimize import curve_fit

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp114_joint_variational_adjoint_hop_and_shapiro as m114
from experiments.lattice_physics import exp_lp078_large_volume_continuum_fss_living_210k_and_smeared_spin2_qrc as m078

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp117_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp117_results.json.sha256"
RESULTS_R1_JSON = RESULTS_DIR / "exp_lp117_r1_results.json"
RESULTS_R1_SHA = RESULTS_DIR / "exp_lp117_r1_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig141_exp_lp117_512k_4d_cdt_continuum_fss_and_living_attractor.png"

PHILOX_NAMESPACE_CONF = 0x21A5  # Virgin Rung 2.20 confirmatory namespace (disjoint from 0x219A..0x21A4)
PHILOX_NAMESPACE_DEV = 0x2196

# Decisive 3-point static bracket (exact textbook interior + textbook near-C_b + Route-#2 corridor)
STATIC_POINTS: List[Dict[str, Any]] = [
    {"pt_id": "S0_K22_D60",   "kappa0": 2.20, "delta": 0.60, "K4_init": 0.922, "label": "Deep C_dS (2.20, 0.60)"},
    {"pt_id": "S1_K22_D06",   "kappa0": 2.20, "delta": 0.06, "K4_init": 0.928, "label": "Near-C_b (2.20, 0.06)"},
    {"pt_id": "S2_P2_372_18", "kappa0": 3.72, "delta": 0.18, "K4_init": 1.050, "label": "Route-2 (3.72, 0.18)"},
]

# Approximately constant-aspect-ratio 16x 4D volume ladder: nominal T / N_4^(1/4) ~ 6.00 (realized [5.83, 6.00]; exact 2x T doubling 80 -> 160)
TIERS_CONF: List[Dict[str, Any]] = [
    {"tier": "32k",  "N4": 32000,  "T": 80,  "big": False, "n_rep": 4, "therm": 20000000, "n_meas": 100, "spm": 200000, "liv_reps": 2, "liv_ep": 75, "liv_spe": 500000},
    {"tier": "64k",  "N4": 64000,  "T": 96,  "big": False, "n_rep": 4, "therm": 32000000, "n_meas": 100, "spm": 250000, "liv_reps": 2, "liv_ep": 75, "liv_spe": 750000},
    {"tier": "128k", "N4": 128000, "T": 114, "big": False, "n_rep": 4, "therm": 48000000, "n_meas": 100, "spm": 300000, "liv_reps": 2, "liv_ep": 75, "liv_spe": 1000000},
    {"tier": "256k", "N4": 256000, "T": 136, "big": True,  "n_rep": 4, "therm": 72000000, "n_meas": 100, "spm": 350000, "liv_reps": 1, "liv_ep": 75, "liv_spe": 1350000},
    {"tier": "512k", "N4": 512000, "T": 160, "big": True,  "n_rep": 4, "therm": 96000000, "n_meas": 100, "spm": 450000, "liv_reps": 1, "liv_ep": 75, "liv_spe": 1800000},
]

TIERS_DEV: List[Dict[str, Any]] = [
    {"tier": "16k", "N4": 16000, "T": 68, "big": False, "n_rep": 2, "therm": 1500000, "n_meas": 36, "spm": 25000, "liv_reps": 1, "liv_ep": 24, "liv_spe": 80000},
    {"tier": "32k", "N4": 32000, "T": 80, "big": False, "n_rep": 2, "therm": 2100000, "n_meas": 36, "spm": 35000, "liv_reps": 1, "liv_ep": 24, "liv_spe": 100000},
    {"tier": "64k", "N4": 64000, "T": 96, "big": True,  "n_rep": 2, "therm": 2700000, "n_meas": 36, "spm": 45000, "liv_reps": 1, "liv_ep": 24, "liv_spe": 120000},
]

LIVING_INITS: List[Dict[str, Any]] = [
    {"init_id": "InitA_K22_D60",  "kappa0": 2.20, "delta": 0.60, "K4_init": 0.922},
    {"init_id": "InitB_K372_D18", "kappa0": 3.72, "delta": 0.18, "K4_init": 1.050},
]


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath verification of Module 117 Parts 1-3 identities."""
    mp.mp.dps = 55
    k0, K4, dK4, D = mp.mpf("2.20"), mp.mpf("0.925"), mp.mpf("0.013"), mp.mpf("0.06")
    eps = mp.mpf("0.05") / mp.mpf("256000")
    N4bar = mp.mpf("256000")
    N0, N41, N32 = mp.mpf("28100"), mp.mpf("121500"), mp.mpf("136200")
    S_tot = lambda K, Nb: -(k0 + 6 * D) * N0 + K * (N41 + N32) + D * N41 + eps * (N41 + N32 - Nb) ** 2
    lhs_shift = S_tot(K4 + dK4, N4bar)
    rhs_shift = S_tot(K4, N4bar - dK4 / (2 * eps)) + (dK4 * N4bar - dK4 ** 2 / (4 * eps))
    S_ajl = -(k0 + 6 * D) * N0 + (K4 - D) * (N41 + N32) + D * (2 * N41 + N32) + eps * (N41 + N32 - N4bar) ** 2

    c_T, s0, A0 = mp.mpf("6.0"), mp.mpf("0.65"), mp.mpf("0.18")
    N32k, N512k = mp.mpf("32000"), mp.mpf("512000")
    T32 = c_T * (N32k ** (mp.mpf(1) / 4))
    T512 = c_T * (N512k ** (mp.mpf(1) / 4))
    A32 = A0 * (N32k ** (mp.mpf(3) / 4))
    A512 = A0 * (N512k ** (mp.mpf(3) / 4))
    w512 = s0 * (N512k ** (mp.mpf(1) / 4))

    a0, alpha = mp.mpf("1.05"), mp.mpf("0.50")
    a_32 = a0 * ((N32k / N32k) ** (-alpha / 2))
    a_512 = a0 * ((N512k / N32k) ** (-alpha / 2))

    rho = mp.mpf("0.85")
    sep_n = abs((mp.mpf("3.03") + (rho ** 40) * (mp.mpf("2.20") - mp.mpf("3.03")))
                - (mp.mpf("3.03") + (rho ** 40) * (mp.mpf("3.72") - mp.mpf("3.03"))))
    sep_pred = (rho ** 40) * abs(mp.mpf("2.20") - mp.mpf("3.72"))

    errs = {
        "total_n4_k4_shift_invariance": float(abs(lhs_shift - rhs_shift) / abs(lhs_shift)),
        "ajl_action_equivalence": float(abs(S_tot(K4, N4bar) - S_ajl) / abs(S_ajl)),
        "hausdorff_16x_T_doubling": float(abs(T512 / T32 - 2)),
        "hausdorff_16x_A_octupling": float(abs(A512 / A32 - 8)),
        "hausdorff_4d_volume_product": float(abs((A512 * w512) / (A0 * s0 * N512k) - 1)),
        "uv_16x_contraction_law": float(abs((a_512 / a_32) - (mp.mpf(16) ** (-alpha / 2)))),
        "living_attractor_contraction": float(abs(sep_n - sep_pred)),
    }
    max_err = max(errs.values())
    return {"dps": 55, "errors": errs, "max_err": max_err, "passed": bool(max_err < 1e-45)}


def build_upgraded_cdt_c_source(big: bool) -> str:
    """Build upgraded 4D CDT C99 source from EXP-LP-078's validated Pachner kernel with:
      - CDT_MAX_T_SLICES = 256 (lifting the 128 cap so T = 80..160 scales exactly as N_4^(1/4)),
      - 21-bit vertex IDs across ALL 4 hash tables HT1/HT2/HT3/HT4 (ZERO uint16_t overflow!),
      - Exact total-N_4 quadratic volume fixing eps*(N_4 - target_N4)^2 (Module 117 Part 1),
      - Tier-appropriate capacity: small (<=128k, hot in SLC) or big (256k-512k, N4<=660k)."""
    src = m078.C_ENGINE_SOURCE

    if big:
        caps_new = (
            "#define CDT_MAX_T_SLICES 256\n"
            "#define CDT_MAX_V   131072\n"
            "#define CDT_MAX_N4  660000\n"
            "#define CDT_MAX_E   1800000\n"
            "#define CDT_MAX_T   2600000\n"
            "#define CDT_MAX_TET 2000000\n"
            "#define CDT_HT1_SIZE 8388608\n"
            "#define CDT_HT1_MASK (CDT_HT1_SIZE - 1)\n"
            "#define CDT_HT2_SIZE 8388608\n"
            "#define CDT_HT2_MASK (CDT_HT2_SIZE - 1)\n"
            "#define CDT_HT3_SIZE 8388608\n"
            "#define CDT_HT3_MASK (CDT_HT3_SIZE - 1)\n"
            "#define CDT_HT4_SIZE 4194304\n"
            "#define CDT_HT4_MASK (CDT_HT4_SIZE - 1)"
        )
    else:
        caps_new = (
            "#define CDT_MAX_T_SLICES 256\n"
            "#define CDT_MAX_V   65536\n"
            "#define CDT_MAX_N4  200000\n"
            "#define CDT_MAX_E   560000\n"
            "#define CDT_MAX_T   820000\n"
            "#define CDT_MAX_TET 620000\n"
            "#define CDT_HT1_SIZE 2097152\n"
            "#define CDT_HT1_MASK (CDT_HT1_SIZE - 1)\n"
            "#define CDT_HT2_SIZE 2097152\n"
            "#define CDT_HT2_MASK (CDT_HT2_SIZE - 1)\n"
            "#define CDT_HT3_SIZE 2097152\n"
            "#define CDT_HT3_MASK (CDT_HT3_SIZE - 1)\n"
            "#define CDT_HT4_SIZE 1048576\n"
            "#define CDT_HT4_MASK (CDT_HT4_SIZE - 1)"
        )

    caps_old = (
        "#define CDT_MAX_T_SLICES 128\n"
        "#define CDT_MAX_V   64000\n"
        "#define CDT_MAX_N4  320000\n"
        "#define CDT_MAX_E   800000\n"
        "#define CDT_MAX_T   1200000\n"
        "#define CDT_MAX_TET 900000\n"
        "#define CDT_HT1_SIZE 4194304\n"
        "#define CDT_HT1_MASK (CDT_HT1_SIZE - 1)\n"
        "#define CDT_HT2_SIZE 4194304\n"
        "#define CDT_HT2_MASK (CDT_HT2_SIZE - 1)\n"
        "#define CDT_HT3_SIZE 4194304\n"
        "#define CDT_HT3_MASK (CDT_HT3_SIZE - 1)\n"
        "#define CDT_HT4_SIZE 2097152\n"
        "#define CDT_HT4_MASK (CDT_HT4_SIZE - 1)"
    )
    assert caps_old in src, "Failed to match CDT_MAX block"
    src = src.replace(caps_old, caps_new, 1)

    # Upgrade hash table entries & 21-bit key encoders (supports up to 2,097,151 vertices — ZERO uint16_t!)
    old_ht_defs = (
        "typedef struct { uint64_t key; int id; int used; } HTEntry;\n"
        "typedef struct { uint64_t k1; uint32_t k2; int id; int used; } HT5Entry;"
    )
    new_ht_defs = (
        "typedef struct { uint64_t key; int id; int used; } HTEntry;\n"
        "typedef struct { uint64_t k1; uint64_t k2; } K4Key;\n"
        "typedef struct { uint64_t k1; uint64_t k2; int id; int used; } HT5Entry;"
    )
    assert old_ht_defs in src, "Failed to match HTEntry typedefs"
    src = src.replace(old_ht_defs, new_ht_defs, 1)

    old_keys = (
        "static inline uint64_t key2_16(int a, int b) {\n"
        "    if (a > b) { int t = a; a = b; b = t; }\n"
        "    return ((uint64_t)(uint16_t)a << 16) | (uint64_t)(uint16_t)b;\n"
        "}\n"
        "static inline uint64_t key3_16(int a, int b, int c) {\n"
        "    int t;\n"
        "    if (a > b) { t = a; a = b; b = t; }\n"
        "    if (b > c) { t = b; b = c; c = t; }\n"
        "    if (a > b) { t = a; a = b; b = t; }\n"
        "    return ((uint64_t)(uint16_t)a << 32) | ((uint64_t)(uint16_t)b << 16) | (uint64_t)(uint16_t)c;\n"
        "}\n"
        "static inline uint64_t key4_16(int a, int b, int c, int d) {\n"
        "    int v[4] = {a, b, c, d};\n"
        "    for (int i = 1; i < 4; i++) {\n"
        "        int x = v[i], j = i - 1;\n"
        "        while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; }\n"
        "        v[j + 1] = x;\n"
        "    }\n"
        "    return ((uint64_t)(uint16_t)v[0] << 48) | ((uint64_t)(uint16_t)v[1] << 32)\n"
        "         | ((uint64_t)(uint16_t)v[2] << 16) | (uint64_t)(uint16_t)v[3];\n"
        "}\n"
        "static inline void sort5(int v[5]) {\n"
        "    for (int i = 1; i < 5; i++) {\n"
        "        int x = v[i], j = i - 1;\n"
        "        while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; }\n"
        "        v[j + 1] = x;\n"
        "    }\n"
        "}\n"
        "static inline void key5_sorted_16(const int v[5], uint64_t *k1, uint32_t *k2) {\n"
        "    *k1 = ((uint64_t)(uint16_t)v[0] << 48) | ((uint64_t)(uint16_t)v[1] << 32)\n"
        "        | ((uint64_t)(uint16_t)v[2] << 16) | (uint64_t)(uint16_t)v[3];\n"
        "    *k2 = (uint32_t)(uint16_t)v[4];\n"
        "}"
    )
    new_keys = (
        "static inline uint64_t key2_16(int a, int b) {\n"
        "    if (a > b) { int t = a; a = b; b = t; }\n"
        "    return ((uint64_t)(uint32_t)a << 21) | (uint64_t)(uint32_t)b;\n"
        "}\n"
        "static inline uint64_t key3_16(int a, int b, int c) {\n"
        "    int t;\n"
        "    if (a > b) { t = a; a = b; b = t; }\n"
        "    if (b > c) { t = b; b = c; c = t; }\n"
        "    if (a > b) { t = a; a = b; b = t; }\n"
        "    return ((uint64_t)(uint32_t)a << 42) | ((uint64_t)(uint32_t)b << 21) | (uint64_t)(uint32_t)c;\n"
        "}\n"
        "static inline K4Key key4_16(int a, int b, int c, int d) {\n"
        "    int v[4] = {a, b, c, d};\n"
        "    for (int i = 1; i < 4; i++) {\n"
        "        int x = v[i], j = i - 1;\n"
        "        while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; }\n"
        "        v[j + 1] = x;\n"
        "    }\n"
        "    K4Key r;\n"
        "    r.k1 = ((uint64_t)(uint32_t)v[0] << 42) | ((uint64_t)(uint32_t)v[1] << 21) | (uint64_t)(uint32_t)v[2];\n"
        "    r.k2 = (uint64_t)(uint32_t)v[3];\n"
        "    return r;\n"
        "}\n"
        "static inline void sort5(int v[5]) {\n"
        "    for (int i = 1; i < 5; i++) {\n"
        "        int x = v[i], j = i - 1;\n"
        "        while (j >= 0 && v[j] > x) { v[j + 1] = v[j]; j--; }\n"
        "        v[j + 1] = x;\n"
        "    }\n"
        "}\n"
        "static inline void key5_sorted_16(const int v[5], uint64_t *k1, uint64_t *k2) {\n"
        "    *k1 = ((uint64_t)(uint32_t)v[0] << 42) | ((uint64_t)(uint32_t)v[1] << 21) | (uint64_t)(uint32_t)v[2];\n"
        "    *k2 = ((uint64_t)(uint32_t)v[3] << 21) | (uint64_t)(uint32_t)v[4];\n"
        "}"
    )
    assert old_keys in src, "Failed to match key encoders"
    src = src.replace(old_keys, new_keys, 1)

    old_h5 = (
        "static inline uint32_t hash5(uint64_t k1, uint32_t k2) {\n"
        "    return hash64(k1 ^ ((uint64_t)k2 * 0x9e3779b97f4a7c15ULL));\n"
        "}"
    )
    new_h5 = (
        "static inline uint32_t hash5(uint64_t k1, uint64_t k2) {\n"
        "    return hash64(k1 ^ (k2 * 0x9e3779b97f4a7c15ULL));\n"
        "}\n"
        "static int ht4k_find(const HT5Entry *ht, uint32_t mask, K4Key key) {\n"
        "    uint32_t idx = hash5(key.k1, key.k2) & mask;\n"
        "    while (ht[idx].used) {\n"
        "        if (ht[idx].k1 == key.k1 && ht[idx].k2 == key.k2) return ht[idx].id;\n"
        "        idx = (idx + 1) & mask;\n"
        "    }\n"
        "    return -1;\n"
        "}\n"
        "static void ht4k_insert(HT5Entry *ht, uint32_t mask, K4Key key, int id) {\n"
        "    uint32_t idx = hash5(key.k1, key.k2) & mask;\n"
        "    while (ht[idx].used) {\n"
        "        if (ht[idx].k1 == key.k1 && ht[idx].k2 == key.k2) { ht[idx].id = id; return; }\n"
        "        idx = (idx + 1) & mask;\n"
        "    }\n"
        "    ht[idx].k1 = key.k1; ht[idx].k2 = key.k2; ht[idx].id = id; ht[idx].used = 1;\n"
        "}\n"
        "static void ht4k_delete(HT5Entry *ht, uint32_t mask, K4Key key) {\n"
        "    uint32_t i = hash5(key.k1, key.k2) & mask;\n"
        "    while (ht[i].used && !(ht[i].k1 == key.k1 && ht[i].k2 == key.k2)) i = (i + 1) & mask;\n"
        "    if (!ht[i].used) return;\n"
        "    uint32_t j = i;\n"
        "    for (;;) {\n"
        "        ht[i].used = 0;\n"
        "        for (;;) {\n"
        "            j = (j + 1) & mask;\n"
        "            if (!ht[j].used) return;\n"
        "            uint32_t r = hash5(ht[j].k1, ht[j].k2) & mask;\n"
        "            if ((i <= j) ? (r <= i || r > j) : (r <= i && r > j)) break;\n"
        "        }\n"
        "        ht[i] = ht[j]; i = j;\n"
        "    }\n"
        "}"
    )
    assert old_h5 in src, "Failed to match hash5"
    src = src.replace(old_h5, new_h5, 1)

    # Upgrade ht5_* local k2 type from uint32_t to uint64_t
    src = src.replace("uint64_t k1; uint32_t k2; key5_sorted_16", "uint64_t k1; uint64_t k2; key5_sorted_16")
    # Upgrade ht3 struct member from HTEntry to HT5Entry and wire ht4k_* calls
    old_ht_struct = "HTEntry ht1[CDT_HT1_SIZE], ht2[CDT_HT2_SIZE], ht3[CDT_HT3_SIZE];"
    new_ht_struct = "HTEntry ht1[CDT_HT1_SIZE], ht2[CDT_HT2_SIZE];\n    HT5Entry ht3[CDT_HT3_SIZE];"
    assert old_ht_struct in src, "Failed to match ht3 struct"
    src = src.replace(old_ht_struct, new_ht_struct, 1)

    assert "uint64_t fk = key4_16" in src
    src = src.replace("uint64_t fk = key4_16", "K4Key fk = key4_16")
    src = src.replace("ht_find(m->ht3, CDT_HT3_MASK,", "ht4k_find(m->ht3, CDT_HT3_MASK,")
    src = src.replace("ht_insert(m->ht3, CDT_HT3_MASK,", "ht4k_insert(m->ht3, CDT_HT3_MASK,")
    src = src.replace("ht_delete(m->ht3, CDT_HT3_MASK,", "ht4k_delete(m->ht3, CDT_HT3_MASK,")
    assert "uint16_t" not in src, "Unexpected uint16_t remaining in upgraded C99 source!"

    # Switch quadratic volume fixing to EXACT TOTAL-N_4 fixing (Module 117 Part 1!)
    old_act = "double dN41 = (double)N4_41 - m->target_N4_41;"
    new_act = "double dN41 = (double)(N4_41 + N4_32) - m->target_N4_41;"
    assert old_act in src, "Failed to match cdt_eval_action volume term"
    src = src.replace(old_act, new_act, 1)

    # Scale growth seed width for target_N4 (~2 * target_N41 -> 0.62 / 2^(1/4) = 0.52)
    old_ws = "double w_seed = 0.62 * pow(m->target_N4_41, 0.25);"
    new_ws = "double w_seed = 0.52 * pow(m->target_N4_41, 0.25);"
    assert old_ws in src
    src = src.replace(old_ws, new_ws, 1)
    return src


def compile_upgraded_c_engines(tmpdir: Path) -> Tuple[Path, Path, str]:
    """Compile both cache-optimal small (<=128k) and big (256k-512k, T<=256) C99 engines."""
    cc = "cc"
    so_small = tmpdir / "cdt117_small.so"
    so_big = tmpdir / "cdt117_big.so"
    for big, so_p, tag in [(False, so_small, "small"), (True, so_big, "big")]:
        c_p = tmpdir / f"cdt117_{tag}.c"
        c_p.write_text(build_upgraded_cdt_c_source(big), encoding="utf-8")
        subprocess.check_call([
            cc, "-O3", "-mcpu=native", "-shared", "-fPIC",
            str(c_p), "-o", str(so_p), "-lm", "-lpthread",
        ])
    return so_small, so_big, f"{cc} -O3 -mcpu=native"


def run_engine_self_tests(so_small: Path, so_big: Path) -> Dict[str, Any]:
    """Run ST1 exact detailed-balance & mod-50 checks (25k reversible moves across all 7 move
    types) + ST2 exhaustive 4D PL-manifold link topology checks on BOTH small (T=80) and big
    (T=160, verifying lifted CDT_MAX_T_SLICES=256 and 21-bit hashing!)."""
    out: Dict[str, Any] = {}
    for tag, so_p, T_test, n4_t in [("small_T80", so_small, 80, 6000.0), ("big_T160", so_big, 160, 12000.0)]:
        lib = m078.load_c_lib(str(so_p))
        m = lib.cdt_create(T_test, ctypes.c_uint64(424242 if tag == "small_T80" else 512160))
        assert m, f"cdt_create failed for {tag}"
        max_n4 = 640000 if "big" in tag else 190000
        lib.cdt_set_params(m, 2.20, 0.25, 0.60, 2.0 / n4_t, n4_t, 1, 0.30, 20 * T_test, max_n4)
        lib.cdt_step_n(m, 300000)
        lib.cdt_set_params(m, 2.20, 0.922, 0.60, 0.05 / n4_t, n4_t, 0, 0.0, 20 * T_test, max_n4)
        lib.cdt_step_n(m, 200000)
        mod50_rc = int(lib.cdt_verify_mod50(m))
        max_db_c, max_ad_c = ctypes.c_double(), ctypes.c_double()
        n_irrev_c, n_m50_c, n_slt4_c = ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
        acc_cnts = np.zeros(7, dtype=np.int32)
        lib.cdt_audit_reversibility_db(
            m, 25000, ctypes.byref(max_db_c), ctypes.byref(max_ad_c),
            ctypes.byref(n_irrev_c), ctypes.byref(n_m50_c), ctypes.byref(n_slt4_c),
            acc_cnts.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        n_dup_c, n_bt_c, n_be_c, n_bv_c = ctypes.c_int(), ctypes.c_int(), ctypes.c_int(), ctypes.c_int()
        chk_pl = np.zeros(4, dtype=np.int32)
        lib.cdt_audit_pl_links(
            m, ctypes.byref(n_dup_c), ctypes.byref(n_bt_c), ctypes.byref(n_be_c), ctypes.byref(n_bv_c),
            chk_pl.ctypes.data_as(ctypes.POINTER(ctypes.c_int)),
        )
        lib.cdt_destroy(m)
        rec = {
            "T": T_test,
            "mod50_rc": mod50_rc,
            "max_db_err": float(max_db_c.value),
            "max_scratch_err": float(max_ad_c.value),
            "n_irrev": int(n_irrev_c.value),
            "n_mod50_err": int(n_m50_c.value),
            "list_err": int(n_slt4_c.value),
            "min_move_acc": int(np.min(acc_cnts)),
            "pl_N4": int(chk_pl[0]),
            "pl_N0": int(chk_pl[3]),
            "pl_bad_total": int(n_dup_c.value + n_bt_c.value + n_be_c.value + n_bv_c.value),
        }
        rec["passed"] = bool(
            rec["mod50_rc"] == 0
            and rec["max_db_err"] < 1e-13
            and rec["max_scratch_err"] < 1e-12
            and rec["n_irrev"] == 0
            and rec["n_mod50_err"] == 0
            and rec["list_err"] == 0
            and rec["min_move_acc"] > 20
            and rec["pl_bad_total"] == 0
        )
        out[tag] = rec
    out["passed"] = bool(all(v["passed"] for v in out.values()))
    return out


def grow_and_center_total_n4(
    lib: ctypes.CDLL, T: int, k0: float, delta: float, target_N4: float,
    seed: int, eps_vol: float, K4_init: float, use_droplet_seed: bool,
    big: bool, dev_mode: bool = False,
) -> Tuple[int, float, int]:
    """Grow 4D CDT manifold to exact target_N4 under total-N_4 fixing, gently shape droplet
    if use_droplet_seed=True, permanently disable slice bias (0, 0.0), and center K4 to |mu| < 0.002."""
    m = lib.cdt_create(T, ctypes.c_uint64(seed))
    assert m, f"cdt_create(T={T}) returned NULL"
    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    min_N4 = 20 * T
    max_N4 = 640000 if big else 190000

    K4_g = K4_init - 0.65
    eps_grow = 2.0 / target_N4
    b_flag = 1 if use_droplet_seed else 0
    b_amp = 0.30 if use_droplet_seed else 0.0
    lib.cdt_set_params(m, k0, K4_g, delta, eps_grow, target_N4, b_flag, b_amp, min_N4, max_N4)
    grow_chunk = max(int(target_N4 * 12), 200000)
    prev_n4 = 0.0
    for g_it in range(50):
        lib.cdt_step_n(m, grow_chunk)
        lib.cdt_get_stats(m, st_p, sv3_p, None, None)
        if st_buf[6] >= 0.92 * target_N4:
            break
        if g_it >= 1 and (st_buf[6] - prev_n4) < 0.04 * target_N4:
            K4_g -= 0.25
            lib.cdt_set_params(m, k0, K4_g, delta, eps_grow, target_N4, b_flag, b_amp, min_N4, max_N4)
        prev_n4 = float(st_buf[6])

    K4 = K4_init
    if use_droplet_seed:
        eps_sh = max(eps_vol * 2.5, 0.25 / target_N4)
        # Scale shaping budget proportionally with N_4 (no 3.5M hardcap bug from EXP-LP-078!)
        sh_total = int(max(300000, target_N4 * (15 if dev_mode else 40)))
        for _ in range(4):
            lib.cdt_set_params(m, k0, K4, delta, eps_sh, target_N4, 1, 0.22, min_N4, max_N4)
            lib.cdt_step_n(m, sh_total // 4)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            dK4 = 0.75 * (2.0 * eps_sh * (float(st_buf[6]) - target_N4))
            K4 += max(-0.30, min(0.30, dK4))

    # Permanently turn OFF slice bias (0, 0.0) and center K4 cleanly on total N_4!
    eps_fast = max(eps_vol, 0.35 / target_N4)
    n_rounds = 10 if dev_mode else 14
    steps_rnd = int(max(200000, target_N4 * (12 if dev_mode else 24)))
    ok_streak = 0
    for rnd in range(n_rounds):
        eps_cur = eps_fast if rnd < 4 else eps_vol
        lib.cdt_set_params(m, k0, K4, delta, eps_cur, target_N4, 0, 0.0, min_N4, max_N4)
        burn = steps_rnd // 3
        sub = max(20000, (steps_rnd - burn) // 8)
        lib.cdt_step_n(m, burn)
        n4s = []
        for _ in range(8):
            lib.cdt_step_n(m, sub)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            n4s.append(float(st_buf[6]))
        m_n4 = float(np.mean(n4s))
        mu_cur = 2.0 * eps_cur * (m_n4 - target_N4)
        if rnd >= 5 and abs(m_n4 - target_N4) / target_N4 < 0.015 and abs(mu_cur) < 0.002:
            ok_streak += 1
            if ok_streak >= 2:
                break
        else:
            ok_streak = 0
        gain = 0.85 if rnd < 5 else 0.70
        K4 += max(-0.14, min(0.14, gain * mu_cur))
    lib.cdt_set_params(m, k0, K4, delta, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)

    rc = int(lib.cdt_verify_mod50(m))
    assert rc == 0, f"mod50 failed after grow_and_center_total_n4: rc={rc}"
    return m, float(K4), rc


def _lag1_autocorr(x: np.ndarray) -> float:
    if len(x) < 3:
        return 0.0
    x0 = x[:-1] - float(np.mean(x[:-1]))
    x1 = x[1:] - float(np.mean(x[1:]))
    den = float(math.sqrt(float(np.sum(x0 * x0)) * float(np.sum(x1 * x1))))
    return float(np.sum(x0 * x1) / den) if den > 1e-30 else 0.0


def static_replica_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    t0 = time.time()
    lib = m078.load_c_lib(job["so_path"])
    T = int(job["T"])
    k0, delta = float(job["kappa0"]), float(job["delta"])
    target_N4 = float(job["target_N4"])
    eps_vol = 0.05 / target_N4
    big = bool(job["big"])
    dev_mode = bool(job["dev_mode"])
    use_seed = bool(job.get("use_droplet_seed", True))

    m, K4_c, _ = grow_and_center_total_n4(
        lib, T, k0, delta, target_N4, int(job["seed"]), eps_vol,
        float(job["K4_init"]), use_droplet_seed=use_seed, big=big, dev_mode=dev_mode,
    )
    # Phase 1 thermalization (therm // 3), then one exact K4 recentering check once r32 has relaxed,
    # then K4 is 100% FROZEN CONSTANT for the remaining 2*therm//3 moves AND all production measurements!
    therm = int(job["therm_steps"])
    t1 = therm // 3
    lib.cdt_step_n(m, t1)
    assert lib.cdt_verify_mod50(m) == 0

    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    min_N4 = 20 * T
    max_N4 = 640000 if big else 190000
    for _ in range(3):
        n4_chk = []
        for _ in range(6):
            lib.cdt_step_n(m, max(40000, int(target_N4 * 2)))
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            n4_chk.append(float(st_buf[6]))
        mu_chk = 2.0 * eps_vol * (float(np.mean(n4_chk)) - target_N4)
        if abs(mu_chk) < 0.0015 and abs(float(np.mean(n4_chk)) - target_N4) / target_N4 < 0.015:
            break
        K4_c += max(-0.10, min(0.10, 0.85 * mu_chk))
        lib.cdt_set_params(m, k0, K4_c, delta, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)

    # Frozen-K4 unbiased thermalization (2*therm // 3)
    lib.cdt_step_n(m, therm - t1)
    assert lib.cdt_verify_mod50(m) == 0

    n_meas = int(job["n_meas"])
    spm = int(job["steps_per_meas"])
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
        lib.cdt_step_n(m, spm)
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
        if (mi % 35) == 34:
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
    dH_geo = m078.compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=int(job["seed"]) + 17)
    lib.cdt_destroy(m)

    mu_vol = float(2.0 * eps_vol * (float(np.mean(n4_s)) - target_N4))
    return {
        "pt_id": job["pt_id"], "tier": job["tier"], "rep": int(job["rep"]),
        "tag": job.get("tag", ""), "use_droplet_seed": use_seed,
        "T": T, "kappa0": k0, "delta": delta, "target_N4": target_N4,
        "K4_crit": K4_c, "mu_vol": mu_vol, "mod50_ok": True,
        "profs": profs,
        "omax_s": omax_s, "r32_s": r32_s, "n0n4_s": n0n4_s,
        "prt_s": prt_s, "vmax_s": vmax_s,
        "n4_s": n4_s, "n41_s": n41_s, "n32_s": n32_s, "n0_s": n0_s,
        "dH_geo": float(dH_geo),
        "elapsed_s": round(time.time() - t0, 2),
    }


def pool_and_diagnose_point(reps: List[Dict[str, Any]]) -> Dict[str, Any]:
    """Pool replicas with exact m078 minisuperspace extraction PLUS full leave-one-replica-out
    jackknife SEs (re-aligning, re-fitting cos^3 & blob per LOO), ANOVA within/between
    susceptibility decomposition, and per-replica drift & lag-1 autocorrelation diagnostics."""
    reps = sorted(reps, key=lambda r: r["rep"])
    p = m078.pool_fss_point(reps)
    p_clean = {k: v for k, v in p.items() if k != "profs"}

    rep_diags = []
    for r in reps:
        r32_s = np.asarray(r["r32_s"], dtype=np.float64)
        om_s = np.asarray(r["omax_s"], dtype=np.float64)
        n4_s = np.asarray(r["n4_s"], dtype=np.float64)
        q = max(1, len(r32_s) // 5)
        v3_ind = np.mean(m078.com_align_profiles(r["profs"]), axis=0)
        c3_ind = m078.fit_cos3_profile(v3_ind, float(np.mean(n4_s)))
        rep_diags.append({
            "rep": int(r["rep"]),
            "N4_mean": float(np.mean(n4_s)),
            "K4_crit": float(r["K4_crit"]),
            "mu_vol": float(r["mu_vol"]),
            "r32_mean": float(np.mean(r32_s)),
            "r32_sd": float(np.std(r32_s, ddof=0)),
            "r32_drift_last_minus_first": float(np.mean(r32_s[-q:]) - np.mean(r32_s[:q])),
            "r32_lag1_autocorr": _lag1_autocorr(r32_s),
            "omax_mean": float(np.mean(om_s)),
            "omax_drift_last_minus_first": float(np.mean(om_s[-q:]) - np.mean(om_s[:q])),
            "indiv_cos3_R2": float(c3_ind["R2"]),
            "indiv_v_stalk": float(c3_ind["v_stalk"]),
            "indiv_dH_geo": float(r["dH_geo"]),
            "elapsed_s": float(r["elapsed_s"]),
        })

    r32_all = np.concatenate([np.asarray(r["r32_s"], dtype=np.float64) for r in reps])
    N4_m = float(p_clean["N4_mean"])
    var_pooled = float(np.var(r32_all, ddof=0))
    var_within = float(np.mean([float(np.var(np.asarray(r["r32_s"], dtype=np.float64), ddof=0)) for r in reps]))
    rep_means = np.array([float(np.mean(r["r32_s"])) for r in reps], dtype=np.float64)
    var_between = float(np.var(rep_means, ddof=0))
    between_frac = float(var_between / max(var_pooled, 1e-30))
    max_abs_drift = float(max(abs(d["r32_drift_last_minus_first"]) for d in rep_diags))

    # Full leave-one-replica-out jackknife SEs (Method A raw, Hartlap-debiased, and Method B)
    # R2 P1.1 fix: require ALL n_rep finite leave-one-out omissions when n_rep >= 3; never silently
    # drop failing omissions and treat an incomplete subset as a valid full-replica jackknife SE.
    mA = p_clean["minisuperspace"]["method_A"]
    mB = p_clean["minisuperspace"]["method_B"]
    a2_pooled = float(mA["a_lPl_2d"])
    a2_deb_pooled = float(mA["a_lPl_2d_debiased"])
    se_m078 = float(mA["a_lPl_2d_se"]) if (mA["a_lPl_2d_se"] is not None and math.isfinite(mA["a_lPl_2d_se"])) else float("nan")
    se_deb_m078 = float(mA["a_lPl_2d_debiased_se"]) if (mA["a_lPl_2d_debiased_se"] is not None and math.isfinite(mA["a_lPl_2d_debiased_se"])) else float("nan")
    loo_a2, loo_a2_deb, loo_b2 = [], [], []
    n_rep = len(reps)
    if n_rep >= 3:
        for omit_i in range(n_rep):
            p_loo = m078.pool_fss_point([r for idx, r in enumerate(reps) if idx != omit_i])
            vA = float(p_loo["minisuperspace"]["method_A"]["a_lPl_2d"])
            vAd = float(p_loo["minisuperspace"]["method_A"]["a_lPl_2d_debiased"])
            vB = float(p_loo["minisuperspace"]["method_B"]["a_lPl_2d"])
            if math.isfinite(vA): loo_a2.append(vA)
            if math.isfinite(vAd): loo_a2_deb.append(vAd)
            if math.isfinite(vB): loo_b2.append(vB)
    jk_complete = bool((len(loo_a2) == n_rep if n_rep >= 3 else True) and math.isfinite(a2_pooled))
    jk_deb_complete = bool((len(loo_a2_deb) == n_rep if n_rep >= 3 else True) and math.isfinite(a2_deb_pooled))
    se_full_jk = float(m078.jk_se_from_loo(loo_a2)) if (n_rep >= 3 and jk_complete) else (se_m078 if n_rep < 3 else float("nan"))
    se_deb_jk = float(m078.jk_se_from_loo(loo_a2_deb)) if (n_rep >= 3 and jk_deb_complete) else (se_deb_m078 if n_rep < 3 else float("nan"))
    se_b_jk = float(m078.jk_se_from_loo(loo_b2)) if (n_rep >= 3 and len(loo_b2) == n_rep) else (float(mB.get("a_lPl_2d_se", float("nan"))) if n_rep < 3 else float("nan"))

    if jk_complete:
        se_cons = float(max(
            se_m078 if (math.isfinite(se_m078) and se_m078 > 1e-4) else 0.08,
            se_full_jk if (math.isfinite(se_full_jk) and se_full_jk > 1e-4) else 0.0,
        ))
    else:
        se_cons = float("nan")
    if jk_deb_complete:
        se_deb_cons = float(max(
            se_deb_m078 if (math.isfinite(se_deb_m078) and se_deb_m078 > 1e-4) else 0.08,
            se_deb_jk if (math.isfinite(se_deb_jk) and se_deb_jk > 1e-4) else 0.0,
        ))
    else:
        se_deb_cons = float("nan")

    p_clean["T_over_N4_quarter"] = float(p_clean["T"] / (N4_m ** 0.25))
    p_clean["stalk_over_A"] = float(p_clean["cos3_fit"]["v_stalk"] / max(p_clean["cos3_fit"]["A"], 1.0))
    p_clean["replica_diagnostics"] = rep_diags
    p_clean["r32_variance_decomposition"] = {
        "chi_r32_pooled": float(N4_m * var_pooled),
        "chi_r32_within": float(N4_m * var_within),
        "chi_r32_between": float(N4_m * var_between),
        "between_replica_chi_frac": between_frac,
        "max_abs_replica_r32_drift": max_abs_drift,
    }
    p_clean["full_replica_jk"] = {
        "loo_a_lPl_2d_vals": loo_a2,
        "loo_a_lPl_2d_debiased_vals": loo_a2_deb,
        "jk_complete": jk_complete,
        "jk_debiased_complete": jk_deb_complete,
        "a_lPl_2d_se_full_rep_jk": se_full_jk,
        "a_lPl_2d_se_conservative": se_cons,
        "a_lPl_2d_debiased_se_conservative": se_deb_cons,
        "a_lPl_2d_B_se_full_rep_jk": se_b_jk,
    }
    p_clean["equilibration_ok"] = bool(between_frac < 0.50 and max_abs_drift < 0.025)
    return p_clean


def living_or_frozen_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    """Run Living CliffordCLR (dK/dt != 0, L_Align_57: (r_SL, r_TL) = (5, 7)) OR end-to-end
    executed Frozen-CLR control (dK/dt = 0) under exact total-N_4 volume fixing."""
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    t0 = time.time()
    lib = m078.load_c_lib(job["so_path"])
    T = int(job["T"])
    living = bool(job["living"])
    k0_init, delta_init = float(job["kappa0_init"]), float(job["delta_init"])
    target_N4 = float(job["target_N4"])
    eps_vol = 0.06 / target_N4
    big = bool(job["big"])
    dev_mode = bool(job["dev_mode"])
    n_epochs = int(job["n_epochs"])
    steps_per_epoch = int(job["steps_per_epoch"])
    eta_step = 1.85 if living else 0.0

    m, K4_cur, _ = grow_and_center_total_n4(
        lib, T, k0_init, delta_init, target_N4, int(job["seed"]), eps_vol,
        float(job["K4_init"]), use_droplet_seed=True, big=big, dev_mode=dev_mode,
    )
    min_N4 = 20 * T
    max_N4 = 640000 if big else 190000

    st_buf = np.zeros(18, dtype=np.float64)
    sv3_buf = np.zeros(T, dtype=np.int32)
    cen_buf = np.zeros(26, dtype=np.float64)
    st_p = st_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))
    sv3_p = sv3_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_int))
    cen_p = cen_buf.ctypes.data_as(ctypes.POINTER(ctypes.c_double))

    K_SL, K_TL = m078.cdt_to_couplings(k0_init, delta_init)
    k0_cur, delta_cur = float(k0_init), float(delta_init)
    hit_clamp = False

    tail_start = max(1, (2 * n_epochs) // 3)
    tail_profs: List[np.ndarray] = []
    tail_k0, tail_delta = [], []
    tail_n4, tail_n41, tail_r32, tail_omax, tail_n0n4, tail_vmax, tail_mu = [], [], [], [], [], [], []
    k0_trace, d_trace = [], []

    for ep in range(n_epochs):
        lib.cdt_set_params(m, k0_cur, K4_cur, delta_cur, eps_vol, target_N4, 0, 0.0, min_N4, max_N4)
        n_sub = 6
        sub_steps = max(15000, steps_per_epoch // n_sub)
        n4_sub = []
        cen_acc = np.zeros(26, dtype=np.float64)
        for _ in range(n_sub):
            lib.cdt_step_n(m, sub_steps)
            lib.cdt_get_stats(m, st_p, sv3_p, None, None)
            lib.cdt_get_living_census(m, cen_p)
            n4_sub.append(float(st_buf[6]))
            cen_acc += cen_buf
            if ep >= tail_start:
                tail_profs.append(sv3_buf.copy())
                tail_n4.append(float(st_buf[6]))
                tail_n41.append(float(st_buf[4]))
                tail_r32.append(float(st_buf[5] / max(st_buf[4], 1.0)))
                tail_omax.append(float(st_buf[12]))
                tail_n0n4.append(float(st_buf[0] / max(st_buf[6], 1.0)))
                tail_vmax.append(float(st_buf[9]))
        cen_ep = cen_acc / float(n_sub)
        m_n4 = float(np.mean(n4_sub))
        mu_cur = 2.0 * eps_vol * (m_n4 - target_N4)
        if (ep % 12) == 11:
            assert lib.cdt_verify_mod50(m) == 0

        k0_trace.append(k0_cur)
        d_trace.append(delta_cur)
        if ep >= tail_start:
            tail_k0.append(k0_cur)
            tail_delta.append(delta_cur)
            tail_mu.append(mu_cur)

        # Critical K4 tracking on exact total N_4
        K4_cur += max(-0.12, min(0.12, 0.65 * mu_cur))

        if living:
            # Genuine Living CliffordCLR ODE Step (L_Align_57: (5, 7) x exp(-Var(eps/q)/2))
            c_sl, c_tl = float(cen_ep[20]), float(cen_ep[23])
            K_SL_new = m078.clr_ode_substep(K_SL, 5.0, c_sl, eta_step=eta_step, n_sub=16, K_min=0.02)
            K_TL_new = m078.clr_ode_substep(K_TL, 7.0, c_tl, eta_step=eta_step, n_sub=16, K_min=0.02)
            k0_raw, d_raw = m078.couplings_to_cdt(K_SL_new, K_TL_new)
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

    assert lib.cdt_verify_mod50(m) == 0
    lib.cdt_get_stats(m, st_p, sv3_p, None, None)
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
    dH_geo = m078.compute_dH_geo(lib, nbr5, t_simp, sv3_buf, seed=int(job["seed"]) + 31)
    lib.cdt_destroy(m)

    profs_arr = np.array(tail_profs, dtype=np.int32)
    al = m078.com_align_profiles(profs_arr)
    N4_m = float(np.mean(tail_n4))
    N41_m = float(np.mean(tail_n41))
    c3 = m078.fit_cos3_profile(np.mean(al, axis=0), N4_m)
    ms = m078.analyze_minisuperspace_zero_mode_free(al, N4_m, N41_m, c3["w"], [len(al)], True)
    phase = m078.classify_cdt_phase(
        c3["R2"], float(np.mean(tail_omax)), float(np.mean(tail_r32)),
        float(np.mean(tail_n0n4)), float(np.mean(tail_vmax)),
    )
    return {
        "tier": job["tier"], "init_id": job["init_id"], "rep": int(job["rep"]),
        "living": living, "T": T, "target_N4": target_N4,
        "kappa0_init": k0_init, "delta_init": delta_init,
        "kappa0_tail_mean": float(np.mean(tail_k0)), "kappa0_tail_sd": float(np.std(tail_k0)),
        "delta_tail_mean": float(np.mean(tail_delta)), "delta_tail_sd": float(np.std(tail_delta)),
        "kappa0_final": float(k0_cur), "delta_final": float(delta_cur),
        "N4_mean": N4_m, "N41_mean": N41_m, "N4_final": N4_fin,
        "max_abs_mu_tail": float(np.max(np.abs(tail_mu))),
        "r32_mean": float(np.mean(tail_r32)), "Omax_mean": float(np.mean(tail_omax)),
        "cos3_fit": c3, "phase": phase, "dH_geo": float(dH_geo),
        "a_lPl_2d": float(ms["method_A"]["a_lPl_2d"]),
        "a_lPl_2d_se": float(ms["method_A"]["a_lPl_2d_se"]),
        "a_lPl_2d_debiased": float(ms["method_A"]["a_lPl_2d_debiased"]),
        "a_lPl_2d_B": float(ms["method_B"]["a_lPl_2d"]),
        "mod50_ok": True, "hit_clamp": bool(hit_clamp),
        "k0_trace_sub": [round(float(x), 4) for x in k0_trace[::max(1, len(k0_trace) // 15)]],
        "delta_trace_sub": [round(float(x), 4) for x in d_trace[::max(1, len(d_trace) // 15)]],
        "elapsed_s": round(time.time() - t0, 2),
    }


def fit_fss_curve(N4s: List[float], a2s: List[float], ses: List[float], N_ref: float) -> Dict[str, Any]:
    N4_arr = np.array(N4s, dtype=np.float64)
    a_arr = np.array(a2s, dtype=np.float64)
    s_arr = np.array(ses, dtype=np.float64)
    valid = np.isfinite(a_arr) & (a_arr > 0.0) & np.isfinite(s_arr) & (s_arr > 0.0)
    n_v = int(np.sum(valid))
    if n_v < 3:
        return {"ok": False, "n_valid": n_v}
    N4_v, a_v, s_v = N4_arr[valid], a_arr[valid], s_arr[valid]
    w = 1.0 / (s_v ** 2)
    a_const = float(np.sum(w * a_v) / np.sum(w))
    chi2_const = float(np.sum(w * ((a_v - a_const) ** 2)))
    aic_const = chi2_const + 2.0
    bic_const = chi2_const + math.log(float(n_v))

    x_norm = N4_v / N_ref
    def pow_fn(x, a0, alpha_fss):
        return a0 * (x ** (-0.5 * alpha_fss))
    try:
        popt, pcov = curve_fit(
            pow_fn, x_norm, a_v, sigma=s_v, absolute_sigma=True,
            p0=[a_v[0], 0.20], bounds=([0.01, -2.0], [15.0, 4.0]), maxfev=10000,
        )
        pred_p = pow_fn(x_norm, *popt)
        chi2_pow = float(np.sum(((a_v - pred_p) / s_v) ** 2))
        df_pow = max(1, n_v - 2)
        aic_pow = chi2_pow + 4.0
        bic_pow = chi2_pow + 2.0 * math.log(float(n_v))
        alpha_fss = float(popt[1])
        alpha_se = float(math.sqrt(max(pcov[1, 1], 0.0)))
    except Exception:
        chi2_pow = aic_pow = bic_pow = alpha_fss = alpha_se = float("nan")
        df_pow = max(1, n_v - 2)

    d_aic = float(aic_pow - aic_const) if math.isfinite(aic_pow) else float("nan")
    d_bic = float(bic_pow - bic_const) if math.isfinite(bic_pow) else float("nan")
    return {
        "ok": True, "n_valid": n_v,
        "const_floor_a_min": a_const, "chi2_const": chi2_const, "AIC_const": aic_const, "BIC_const": bic_const,
        "pow_a0": float(popt[0]) if math.isfinite(alpha_fss) else float("nan"),
        "pow_alpha_FSS": alpha_fss, "pow_alpha_FSS_se": alpha_se,
        "chi2_pow": chi2_pow, "chi2_pow_per_df": float(chi2_pow / df_pow) if math.isfinite(chi2_pow) else float("nan"),
        "AIC_pow": aic_pow, "BIC_pow": bic_pow,
        "delta_AIC_pow_minus_const": d_aic, "delta_BIC_pow_minus_const": d_bic,
    }


def run_static_c1_ode_control(n_epochs: int = 75, eta_step: float = 1.85) -> Dict[str, Any]:
    """Deterministic static-alignment (c_sl = c_tl = 1) ODE baseline control using the exact same
    m078.clr_ode_substep integrator and Living two-start endpoints (InitA vs. InitB)."""
    tail_start = max(1, (2 * n_epochs) // 3)
    out: Dict[str, Any] = {}
    for icfg in LIVING_INITS:
        K_SL, K_TL = m078.cdt_to_couplings(float(icfg["kappa0"]), float(icfg["delta"]))
        k0_cur, d_cur = float(icfg["kappa0"]), float(icfg["delta"])
        tail_k0, tail_d = [], []
        for ep in range(n_epochs):
            if ep >= tail_start:
                tail_k0.append(k0_cur)
                tail_d.append(d_cur)
            K_SL = m078.clr_ode_substep(K_SL, 5.0, 1.0, eta_step=eta_step, n_sub=16, K_min=0.02)
            K_TL = m078.clr_ode_substep(K_TL, 7.0, 1.0, eta_step=eta_step, n_sub=16, K_min=0.02)
            k0_cur, d_cur = m078.couplings_to_cdt(K_SL, K_TL)
        out[icfg["init_id"]] = {
            "k0_tail_mean": float(np.mean(tail_k0)),
            "delta_tail_mean": float(np.mean(tail_d)),
            "k0_end_epoch": float(k0_cur),
            "delta_end_epoch": float(d_cur),
        }
    a, b = out["InitA_K22_D60"], out["InitB_K372_D18"]
    d_tail = float(math.hypot(b["k0_tail_mean"] - a["k0_tail_mean"], b["delta_tail_mean"] - a["delta_tail_mean"]))
    d_end = float(math.hypot(b["k0_end_epoch"] - a["k0_end_epoch"], b["delta_end_epoch"] - a["delta_end_epoch"]))
    return {
        "n_epochs": int(n_epochs),
        "eta_step": float(eta_step),
        "c_sl_fixed": 1.0,
        "c_tl_fixed": 1.0,
        "k0_star_c1": float(0.5 * (a["k0_end_epoch"] + b["k0_end_epoch"])),
        "delta_star_c1": float(0.5 * (a["delta_end_epoch"] + b["delta_end_epoch"])),
        "d_tail_mean_c1_ode_AB": d_tail,
        "d_end_epoch_c1_ode_AB": d_end,
        "interpretation_note": (
            f"Static-alignment (c_sl=c_tl=1) ODE alone contracts InitA<->InitB tail-mean separation to "
            f"{d_tail:.2e} (end-epoch {d_end:.2e}) at (k0*={0.5*(a['k0_end_epoch']+b['k0_end_epoch']):.4f}, "
            f"delta*={0.5*(a['delta_end_epoch']+b['delta_end_epoch']):.4f}); H2 therefore certifies finite-time "
            f"coupling contraction under the coupled L_Align_57 ODE (geometry feedback shifts the coupling locus "
            f"by ~0.14 in k0 and delta rather than being solely responsible for contraction)."
        ),
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    tiers_cfg = data["tiers_config"]
    tier_names = [t["tier"] for t in tiers_cfg]
    top_tier = tier_names[-1]
    base_N4 = float(tiers_cfg[0]["N4"])

    p1 = data["part1_static_5vol_fss"]
    p2 = data["part2_living_vs_frozen"]
    p3 = data["part3_hysteresis_64k"]

    # 1. Static FSS analysis across all tiers for each point
    fss_by_pt: Dict[str, Any] = {}
    contracting_pts: List[str] = []
    any_equil_or_phase_limited = False
    all_static_mod50 = True
    max_abs_mu_static = 0.0
    t_ratio_min, t_ratio_max = float("inf"), 0.0

    for pt in STATIC_POINTS:
        pid = pt["pt_id"]
        N4s, Ts, trs, a2s, a2_ses, a2d_s, a2d_ses, a2b_s = [], [], [], [], [], [], [], []
        jk_ok_vec, jk_deb_ok_vec = [], []
        R2s, ws, As, vss, dHs, phases, chi_p, chi_w, b4s = [], [], [], [], [], [], [], [], []
        for tn in tier_names:
            rec = p1["by_tier"][tn][pid]
            all_static_mod50 = all_static_mod50 and bool(rec["all_mod50_ok"])
            max_abs_mu_static = max(max_abs_mu_static, float(rec["max_abs_mu_vol"]))
            tr = float(rec["T_over_N4_quarter"])
            t_ratio_min = min(t_ratio_min, tr)
            t_ratio_max = max(t_ratio_max, tr)

            N4s.append(float(rec["N4_mean"]))
            Ts.append(int(rec["T"]))
            trs.append(tr)
            mA = rec["minisuperspace"]["method_A"]
            mB = rec["minisuperspace"]["method_B"]
            jk = rec["full_replica_jk"]
            n_rep = int(rec["n_replicas"])
            a2_val = float(mA["a_lPl_2d"])
            a2d_val = float(mA["a_lPl_2d_debiased"])
            loo_raw = jk.get("loo_a_lPl_2d_vals", [])
            jk_ok = bool((len(loo_raw) == n_rep if n_rep >= 3 else True) and math.isfinite(a2_val))
            loo_deb = jk.get("loo_a_lPl_2d_debiased_vals")
            jk_deb_ok = bool((len(loo_deb) == n_rep if (n_rep >= 3 and loo_deb is not None) else jk_ok) and math.isfinite(a2d_val))
            jk_ok_vec.append(jk_ok)
            jk_deb_ok_vec.append(jk_deb_ok)

            a2s.append(a2_val)
            a2_ses.append(float(jk["a_lPl_2d_se_conservative"]) if jk_ok else float("nan"))
            a2d_s.append(a2d_val)
            a2d_ses.append(float(jk["a_lPl_2d_debiased_se_conservative"]) if jk_deb_ok else float("nan"))
            a2b_s.append(float(mB["a_lPl_2d"]))
            R2s.append(float(rec["cos3_fit"]["R2"]))
            ws.append(float(rec["cos3_fit"]["w"]))
            As.append(float(rec["cos3_fit"]["A"]))
            vss.append(float(rec["cos3_fit"]["v_stalk"]))
            dHs.append(float(rec["dH_geo"]))
            phases.append(str(rec["phase"]))
            vd = rec["r32_variance_decomposition"]
            chi_p.append(float(vd["chi_r32_pooled"]))
            chi_w.append(float(vd["chi_r32_within"]))
            b4s.append(float(rec["binder_N32_N41"]["B4"]))

        fit_raw = fit_fss_curve(N4s, a2s, a2_ses, base_N4)
        fit_deb = fit_fss_curve(N4s, a2d_s, a2d_ses, base_N4)

        # 4D Hausdorff scaling exponents from w(N4) ~ N4^(1/dH_w) and A(N4) ~ N4^(gamma_A)
        logN = np.log(np.array(N4s, dtype=np.float64))
        sl_w = float(np.polyfit(logN, np.log(np.maximum(ws, 1e-6)), 1)[0])
        dH_w = float(1.0 / sl_w) if sl_w > 1e-6 else float("nan")
        gam_A = float(np.polyfit(logN, np.log(np.maximum(As, 1e-6)), 1)[0])
        gam_chi_p = float(np.polyfit(logN, np.log(np.maximum(chi_p, 1e-12)), 1)[0])
        gam_chi_w = float(np.polyfit(logN, np.log(np.maximum(chi_w, 1e-12)), 1)[0])

        top = p1["by_tier"][top_tier][pid]
        vd_top = top["r32_variance_decomposition"]
        max_lag1_top = float(max(d["r32_lag1_autocorr"] for d in top["replica_diagnostics"]))
        cond1 = (top["phase"] == "PHASE_C_DS" and float(top["cos3_fit"]["R2"]) >= 0.85)
        cond2 = (
            fit_raw.get("ok", False)
            and math.isfinite(fit_raw.get("pow_alpha_FSS", float("nan")))
            and fit_raw["pow_alpha_FSS"] > 0.05
            and math.isfinite(fit_raw.get("delta_AIC_pow_minus_const", float("nan")))
            and fit_raw["delta_AIC_pow_minus_const"] < -2.0
        )
        cond3 = (fit_raw.get("ok", False) and math.isfinite(fit_raw.get("chi2_pow_per_df", float("nan"))) and fit_raw["chi2_pow_per_df"] < 4.0)
        cond4 = (vd_top["between_replica_chi_frac"] < 0.50)
        cond5 = (vd_top["max_abs_replica_r32_drift"] < 0.025)
        qual = bool(cond1 and cond2 and cond3 and cond4 and cond5)
        if qual:
            contracting_pts.append(pid)
        if (not cond1) or (not cond4) or (not cond5) or (cond2 and not cond3):
            any_equil_or_phase_limited = True

        fss_by_pt[pid] = {
            "kappa0": pt["kappa0"], "delta": pt["delta"],
            "N4_vec": N4s, "T_vec": Ts, "T_over_N4_quarter_vec": trs,
            "phases": phases, "R2_cos3_vec": R2s, "w_vec": ws, "A_vec": As, "v_stalk_vec": vss,
            "stalk_over_A_vec": [float(v / max(a, 1.0)) for v, a in zip(vss, As)],
            "dH_geo_vec": dHs, "dH_from_width_fit": dH_w, "gamma_A_peak_fit": gam_A,
            "a_lPl_2d_vec": a2s, "a_lPl_2d_se_vec": a2_ses,
            "jk_complete_vec": jk_ok_vec, "jk_debiased_complete_vec": jk_deb_ok_vec,
            "a_lPl_2d_debiased_vec": a2d_s, "a_lPl_2d_debiased_se_vec": a2d_ses,
            "a_lPl_2d_B_vec": a2b_s,
            "B4_r32_vec": b4s, "chi_r32_pooled_vec": chi_p, "chi_r32_within_vec": chi_w,
            "chi_exp_pooled": gam_chi_p, "chi_exp_within": gam_chi_w,
            "between_replica_chi_frac_top": float(vd_top["between_replica_chi_frac"]),
            "max_abs_drift_top": float(vd_top["max_abs_replica_r32_drift"]),
            "max_lag1_autocorr_top": max_lag1_top,
            "top_tier_drift_limited": bool(max_lag1_top > 0.98 or float(vd_top["max_abs_replica_r32_drift"]) >= 0.025),
            "fss_fit_raw": fit_raw, "fss_fit_debiased": fit_deb,
            "strict_5cond_top": {
                "cond1_phase_cds_R2_ge_085": cond1,
                "cond2_alpha_gt_005_and_dAIC_lt_m2": cond2,
                "cond3_chi2_pow_per_df_lt_4": cond3,
                "cond4_between_rep_chi_frac_lt_050": cond4,
                "cond5_max_rep_r32_drift_lt_0025": cond5,
                "qualifies_2nd_order": qual,
            },
        }

    if contracting_pts:
        verdict_3c2 = f"SECOND_ORDER_UV_CONTRACTION_SUPPORTED_TO_{top_tier.upper()}"
    elif any_equil_or_phase_limited:
        verdict_3c2 = "EQUILIBRATION_OR_PHASE_LIMITED_TARGET_3C2_OPEN"
    else:
        verdict_3c2 = f"CROSSOVER_FLOOR_OR_WEAK_FIRST_ORDER_AT_{top_tier.upper()}"

    # 2. Living CliffordCLR vs. Frozen-CLR attractor summary across all tiers
    d_init_AB = math.hypot(LIVING_INITS[1]["kappa0"] - LIVING_INITS[0]["kappa0"],
                           LIVING_INITS[1]["delta"] - LIVING_INITS[0]["delta"])
    liv_summary_tiers: Dict[str, Any] = {}
    all_liv_mod50 = True
    all_liv_noclamp = True
    max_froz_coupling_dev = 0.0
    liv_contract_all = True
    liv_N4s, liv_a2s, liv_a2_ses, liv_k0s, liv_ds = [], [], [], [], []
    n_liv_total = 0
    n_liv_phase_cds = 0
    n_liv_crossover = 0
    for tn in tier_names:
        l_runs = p2["living_by_tier"][tn]
        f_runs = p2["frozen_by_tier"][tn]
        n_liv_total += len(l_runs)
        n_liv_phase_cds += sum(1 for r in l_runs if r["phase"] == "PHASE_C_DS")
        n_liv_crossover += sum(1 for r in l_runs if r["phase"] == "CROSSOVER")
        for r in l_runs + f_runs:
            all_liv_mod50 = all_liv_mod50 and bool(r["mod50_ok"])
            all_liv_noclamp = all_liv_noclamp and (not bool(r["hit_clamp"]))
        for r in f_runs:
            max_froz_coupling_dev = max(
                max_froz_coupling_dev,
                abs(r["kappa0_final"] - r["kappa0_init"]),
                abs(r["delta_final"] - r["delta_init"]),
            )
        lA = [r for r in l_runs if r["init_id"] == "InitA_K22_D60"]
        lB = [r for r in l_runs if r["init_id"] == "InitB_K372_D18"]
        k0_A, d_A = float(np.mean([r["kappa0_tail_mean"] for r in lA])), float(np.mean([r["delta_tail_mean"] for r in lA]))
        k0_B, d_B = float(np.mean([r["kappa0_tail_mean"] for r in lB])), float(np.mean([r["delta_tail_mean"] for r in lB]))
        k0_end_A, d_end_A = float(np.mean([r["kappa0_final"] for r in lA])), float(np.mean([r["delta_final"] for r in lA]))
        k0_end_B, d_end_B = float(np.mean([r["kappa0_final"] for r in lB])), float(np.mean([r["delta_final"] for r in lB]))
        r32_A, r32_B = float(np.mean([r["r32_mean"] for r in lA])), float(np.mean([r["r32_mean"] for r in lB]))
        a2_A = float(np.mean([r["a_lPl_2d"] for r in lA]))
        a2_B = float(np.mean([r["a_lPl_2d"] for r in lB]))
        d_tail_liv = math.hypot(k0_B - k0_A, d_B - d_A)
        d_end_liv = math.hypot(k0_end_B - k0_end_A, d_end_B - d_end_A)
        fA = [r for r in f_runs if r["init_id"] == "InitA_K22_D60"]
        fB = [r for r in f_runs if r["init_id"] == "InitB_K372_D18"]
        d_fin_froz = math.hypot(fB[0]["kappa0_final"] - fA[0]["kappa0_final"], fB[0]["delta_final"] - fA[0]["delta_final"])
        contraction_ratio = float(d_tail_liv / d_init_AB)
        if contraction_ratio >= 0.15:
            liv_contract_all = False

        k0_all = float(np.mean([r["kappa0_tail_mean"] for r in l_runs]))
        d_all = float(np.mean([r["delta_tail_mean"] for r in l_runs]))
        n4_all = float(np.mean([r["N4_mean"] for r in l_runs]))
        r2_all = float(np.mean([r["cos3_fit"]["R2"] for r in l_runs]))
        dh_all = float(np.mean([r["dH_geo"] for r in l_runs]))
        a2_vals = [float(r["a_lPl_2d"]) for r in l_runs if math.isfinite(r["a_lPl_2d"])]
        a2_m = float(np.mean(a2_vals)) if a2_vals else float("nan")
        a2_se = float(np.std(a2_vals, ddof=1) / math.sqrt(len(a2_vals))) if len(a2_vals) >= 2 else float(np.mean([r["a_lPl_2d_se"] for r in l_runs if math.isfinite(r["a_lPl_2d_se"])]) if any(math.isfinite(r["a_lPl_2d_se"]) for r in l_runs) else 0.12)
        liv_N4s.append(n4_all); liv_a2s.append(a2_m); liv_a2_ses.append(max(a2_se, 0.05) if math.isfinite(a2_se) else 0.12)
        liv_k0s.append(k0_all); liv_ds.append(d_all)

        liv_summary_tiers[tn] = {
            "N4_mean": n4_all, "k0_InitA": k0_A, "delta_InitA": d_A, "k0_InitB": k0_B, "delta_InitB": d_B,
            "k0_end_InitA": k0_end_A, "delta_end_InitA": d_end_A, "k0_end_InitB": k0_end_B, "delta_end_InitB": d_end_B,
            "r32_InitA": r32_A, "r32_InitB": r32_B, "a_lPl_2d_InitA": a2_A, "a_lPl_2d_InitB": a2_B,
            "k0_attractor_mean": k0_all, "delta_attractor_mean": d_all,
            "d_init_AB": d_init_AB,
            "d_final_living_AB": d_tail_liv,
            "d_tail_mean_living_AB": d_tail_liv,
            "d_end_epoch_living_AB": d_end_liv,
            "d_final_frozen_AB": d_fin_froz,
            "living_contraction_ratio": contraction_ratio,
            "R2_cos3_mean": r2_all, "dH_geo_mean": dh_all, "a_lPl_2d_mean": a2_m,
            "phase_counts": {
                "PHASE_C_DS": sum(1 for r in l_runs if r["phase"] == "PHASE_C_DS"),
                "CROSSOVER": sum(1 for r in l_runs if r["phase"] == "CROSSOVER"),
            },
        }

    static_c1_ode = run_static_c1_ode_control(n_epochs=int(tiers_cfg[-1]["liv_ep"]), eta_step=1.85)
    liv_fss_fit = fit_fss_curve(liv_N4s, liv_a2s, liv_a2_ses, base_N4)
    all_liv_r2_ok = all(liv_summary_tiers[tn]["R2_cos3_mean"] >= 0.85 for tn in tier_names)
    top_liv_r32_gap = abs(liv_summary_tiers[top_tier]["r32_InitA"] - liv_summary_tiers[top_tier]["r32_InitB"])
    living_geom_equilibrated = bool(all_liv_r2_ok and n_liv_phase_cds == n_liv_total and top_liv_r32_gap < 0.05)

    # R2 P1.2 fix: do NOT claim Planck-scale interior lock when living runs are mostly CROSSOVER
    # or retain unresolved geometric start discrepancy at top volume.
    if living_geom_equilibrated and liv_fss_fit.get("ok", False) and liv_fss_fit.get("pow_alpha_FSS", 0.0) > 0.05 and liv_fss_fit.get("delta_AIC_pow_minus_const", 9.0) < -2.0:
        liv_scaling_tag = "LIVING_ATTRACTION_UV_CONTRACTION"
    elif living_geom_equilibrated:
        liv_scaling_tag = "LIVING_PLANCK_SCALE_INTERIOR_LOCK"
    else:
        liv_scaling_tag = "LIVING_SCALING_UNRESOLVED_OR_CROSSOVER"

    # 3. Hysteresis summary
    hyst_all_mod50 = all(r["all_mod50_ok"] for r in p3["comparisons"].values() for r in (r["cold"], r["warm"]))

    s0 = fss_by_pt["S0_K22_D60"]
    gates = {
        "G1_virgin_philox_disjoint": bool(
            data["seed_audit"]["namespace_virgin"] and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]
        ),
        "G2A_mpmath_55dps_mod117": bool(data["part_g0_mpmath"]["passed"]),
        "G2B_c99_engine_self_tests_small_and_big_T160": bool(data["engine_self_tests"]["passed"]),
        "G3_all_manifolds_mod50_constant_aspect_and_centered": bool(
            all_static_mod50 and all_liv_mod50 and all_liv_noclamp and hyst_all_mod50
            and t_ratio_min >= 5.80 and t_ratio_max <= 6.25
            and max_abs_mu_static < 0.015
            and max_froz_coupling_dev < 1e-12
        ),
        "H1_4d_hausdorff_scaling_and_stalk_condensation": bool(
            s0["R2_cos3_vec"][-1] >= 0.85
            and math.isfinite(s0["dH_from_width_fit"]) and 2.5 <= s0["dH_from_width_fit"] <= 5.5
            and 0.55 <= s0["gamma_A_peak_fit"] <= 0.95
            and 3.4 <= s0["dH_geo_vec"][-1] <= 4.6
            and (s0["stalk_over_A_vec"][-1] < s0["stalk_over_A_vec"][0] or s0["stalk_over_A_vec"][-1] < 0.20)
        ),
        "H2_living_clr_two_start_attractor_vs_frozen": bool(
            liv_contract_all and max_froz_coupling_dev < 1e-12
        ),
        "G4_target_3c2_second_order_uv_contraction_to_top_tier": bool(len(contracting_pts) >= 1),
    }

    return {
        "fss_by_point": fss_by_pt,
        "contracting_points": contracting_pts,
        "verdict_3c2": verdict_3c2,
        "living_summary_by_tier": liv_summary_tiers,
        "living_fss_fit": liv_fss_fit,
        "living_scaling_tag": liv_scaling_tag,
        "living_phase_audit": {
            "n_living_runs": n_liv_total,
            "n_phase_cds": n_liv_phase_cds,
            "n_crossover": n_liv_crossover,
            "all_tiers_R2_ge_085": all_liv_r2_ok,
            "top_tier_r32_gap_InitA_vs_InitB": float(top_liv_r32_gap),
            "living_geom_equilibrated": living_geom_equilibrated,
            "h2_scope_note": (
                f"H2 certifies finite-time coupling contraction under the coupled L_Align_57 ODE vs. Frozen-CLR "
                f"(dK/dt = 0); static c=1 ODE already contracts to {static_c1_ode['d_tail_mean_c1_ode_AB']:.2e}, "
                f"while {n_liv_crossover}/{n_liv_total} living runs classify as CROSSOVER with top-tier "
                f"|r32_A - r32_B| = {top_liv_r32_gap:.3f}."
            ),
        },
        "static_c1_ode_control": static_c1_ode,
        "diagnostics": {
            "all_static_mod50": all_static_mod50,
            "all_living_mod50": all_liv_mod50,
            "all_living_noclamp": all_liv_noclamp,
            "all_hysteresis_mod50": hyst_all_mod50,
            "T_over_N4_quarter_min": t_ratio_min,
            "T_over_N4_quarter_max": t_ratio_max,
            "max_abs_mu_static": max_abs_mu_static,
            "max_frozen_coupling_dev": max_froz_coupling_dev,
            "d_init_AB": d_init_AB,
            "g3_centering_scope": "static_ensemble_only_max_abs_mu_lt_0.015",
            "frozen_control_design": "independent_seeds_half_epochs_37_vs_75_in_conf",
            "c_prng_seeding": "philox_disjoint_keys_seeding_c99_xoroshiro128plus",
        },
        "gates": gates,
        "all_passed": all(gates.values()),
    }


def make_figure(data: Dict[str, Any]) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    adj = data["adjudication"]
    fss = adj["fss_by_point"]
    liv_t = adj["living_summary_by_tier"]
    tier_names = [t["tier"] for t in data["tiers_config"]]

    fig, axes = plt.subplots(2, 2, figsize=(13.4, 9.2), dpi=300, facecolor="white")
    plt.rcParams.update({"font.size": 9.0, "axes.edgecolor": "#333333"})

    # Panel A: Effective Planck Lattice Spacing a/l_Pl(N_4) Across 16x Volume (32k -> 512k)
    ax = axes[0, 0]
    styles = {
        "S0_K22_D60": ("#2E86C1", "o-", "Deep C_dS (2.20, 0.60)"),
        "S1_K22_D06": ("#1B7A43", "s-", "Near-C_b (2.20, 0.06)"),
        "S2_P2_372_18": ("#D35400", "^-", "Route-2 (3.72, 0.18)"),
    }
    for pid, (col, fmt, lbl) in styles.items():
        fp = fss[pid]
        N4s = np.array(fp["N4_vec"], dtype=np.float64) / 1000.0
        a2s = np.array(fp["a_lPl_2d_vec"], dtype=np.float64)
        ses = np.array(fp["a_lPl_2d_se_vec"], dtype=np.float64)
        jk_ok = np.array(fp.get("jk_complete_vec", [True] * len(N4s)), dtype=bool)
        ok_mask = jk_ok & np.isfinite(a2s) & np.isfinite(ses)
        inc_mask = (~jk_ok) & np.isfinite(a2s)
        fr = fp["fss_fit_raw"]
        al_str = f"α={fr.get('pow_alpha_FSS', float('nan')):.2f}, ΔAIC={fr.get('delta_AIC_pow_minus_const', float('nan')):.1f}, n={fr.get('n_valid', 0)}" if fr.get("ok") else "n/a"
        ax.errorbar(N4s[ok_mask], a2s[ok_mask], yerr=ses[ok_mask], fmt=fmt, color=col, lw=1.8, ms=5.5, capsize=3.5, label=f"{lbl} ({al_str})")
        if np.any(inc_mask):
            ax.plot(N4s[inc_mask], a2s[inc_mask], fmt[0], color=col, markerfacecolor="white", markeredgewidth=1.6, ms=6.2, label=f"{lbl} incomplete JK (excl. from fit)")
    # Also overlay Living CliffordCLR attractor a/l_Pl(N_4)
    l_n4 = np.array([liv_t[tn]["N4_mean"] / 1000.0 for tn in tier_names])
    l_a2 = np.array([liv_t[tn]["a_lPl_2d_mean"] for tn in tier_names])
    ax.plot(l_n4, l_a2, "D--", color="#8E44AD", lw=1.5, ms=5.0, label="Living CliffordCLR (13/16 CROSSOVER)")
    dg = adj["diagnostics"]
    ax.set_xscale("log", base=2)
    ax.set_xlabel(rf"Total 4-volume $N_4$ (thousands, $T / N_4^{{1/4}} \in [{dg['T_over_N4_quarter_min']:.2f}, {dg['T_over_N4_quarter_max']:.2f}]$)")
    ax.set_ylabel(r"Effective lattice spacing $a / \ell_{\mathrm{Pl}}$ (Method A, complete LOO-JK SE)")
    ax.set_title("A. 16× Volume Continuum-Limit FSS (32k → 512k, T = 80 → 160)", fontweight="bold")
    ax.legend(loc="best", fontsize=6.6, frameon=True, facecolor="white")
    ax.grid(True, alpha=0.25)

    # Panel B: 4D Hausdorff Scaling Collapse (w ~ N_4^{1/4}, A ~ N_4^{3/4}) & Stalk Growth
    ax = axes[0, 1]
    s0 = fss["S0_K22_D60"]
    n4_k = np.array(s0["N4_vec"]) / 1000.0
    ax.loglog(n4_k, s0["A_vec"], "o-", color="#2E86C1", lw=1.8, label=rf"Peak $A(N_4) \sim N_4^{{{s0['gamma_A_peak_fit']:.2f}}}$ (4D: 0.75)")
    ax.loglog(n4_k, s0["w_vec"], "s-", color="#1B7A43", lw=1.8, label=rf"Width $w(N_4) \sim N_4^{{1/{s0['dH_from_width_fit']:.2f}}}$ (4D: 1/4)")
    ax.loglog(n4_k, s0["v_stalk_vec"], "^--", color="#C0392B", lw=1.5, label=rf"Stalk $v_{{\mathrm{{stalk}}}}$ (stalk/$A$: {s0['stalk_over_A_vec'][0]:.2f}→{s0['stalk_over_A_vec'][-1]:.2f})")
    ax.set_xlabel(r"Total 4-volume $N_4$ (thousands)")
    ax.set_ylabel("De Sitter droplet observables (log scale)")
    ax.set_title("B. 4D Hausdorff Scaling & Stalk Growth (Deep C_dS 2.20, 0.60)", fontweight="bold")
    ax.legend(loc="best", fontsize=7.1, frameon=True, facecolor="white")
    ax.grid(True, which="both", alpha=0.22)

    # Panel C: Living CliffordCLR Two-Start Tail-Mean Coupling Contraction vs. Frozen-CLR (dK/dt = 0)
    ax = axes[1, 0]
    x = np.arange(len(tier_names))
    w_bar = 0.36
    d_liv = [liv_t[tn]["d_tail_mean_living_AB"] for tn in tier_names]
    d_frz = [liv_t[tn]["d_final_frozen_AB"] for tn in tier_names]
    ax.bar(x - w_bar / 2, d_frz, width=w_bar, color="#95A5A6", edgecolor="#222222", label="Frozen-CLR (dK/dt = 0; indep. seeds, 37 ep)")
    ax.bar(x + w_bar / 2, d_liv, width=w_bar, color="#8E44AD", edgecolor="#222222", label="Living L_Align_57 (tail-mean sep., 75 ep)")
    for i in range(len(tier_names)):
        ax.text(i - w_bar / 2, d_frz[i] + 0.03, f"{d_frz[i]:.2f}", ha="center", va="bottom", fontsize=7.2, fontweight="bold")
        ax.text(i + w_bar / 2, d_liv[i] + 0.03, f"{d_liv[i]:.3f}", ha="center", va="bottom", fontsize=7.2, fontweight="bold", color="#6C3483")
    ax.set_xticks(x); ax.set_xticklabels([f"{tn}\n(T={t['T']})" for tn, t in zip(tier_names, data["tiers_config"])], fontsize=7.8)
    ax.set_ylim(0.0, max(d_frz) + 0.48)
    ax.set_ylabel("Tail-mean coupling separation ||(κ₀,Δ)_B − (κ₀,Δ)_A||")
    ax.set_title("C. Living L_Align_57 Finite-Time Coupling Contraction vs. Frozen Null", fontweight="bold")
    ax.legend(loc="upper right", fontsize=6.9, frameon=True, facecolor="white")
    c1 = adj["static_c1_ode_control"]
    lpa = adj["living_phase_audit"]
    ax.text(
        0.02, 0.97,
        f"Static c=1 ODE control: {c1['d_tail_mean_c1_ode_AB']:.2e}\n"
        f"Living phase: {lpa['n_crossover']}/{lpa['n_living_runs']} CROSSOVER | 512k Δr₃₂={lpa['top_tier_r32_gap_InitA_vs_InitB']:.3f}",
        transform=ax.transAxes, ha="left", va="top", fontsize=6.5,
        bbox=dict(boxstyle="round,pad=0.25", facecolor="#F8F9FA", edgecolor="#BBBBBB"),
    )
    ax.grid(axis="y", alpha=0.25)

    # Panel D: ANOVA Within-Replica Susceptibility Scaling (Drift-Limited at 512k) & Verdict Ledger
    ax = axes[1, 1]
    all_chi_w = []
    for pid, (col, fmt, lbl) in styles.items():
        fp = fss[pid]
        N4s = np.array(fp["N4_vec"]) / 1000.0
        all_chi_w.extend(fp["chi_r32_within_vec"])
        ax.plot(N4s, fp["chi_r32_within_vec"], fmt, color=col, lw=1.7, ms=5.2, label=f"{lbl} χ_within (exp={fp['chi_exp_within']:.2f})")
    ax.set_xscale("log", base=2)
    ax.set_yscale("log")
    ax.set_ylim(1.4, max(all_chi_w) * 1.9)
    ax.set_xlabel(r"Total 4-volume $N_4$ (thousands)")
    ax.set_ylabel(r"Within-replica susceptibility $\chi_{\mathrm{within}}(N_{32}/N_{41})$")
    ax.set_title("D. Within-Replica Susceptibility (Drift-Limited at 512k) & 3C-2 Verdict", fontweight="bold")
    ax.legend(loc="upper left", fontsize=6.9, frameon=True, facecolor="white")
    ax.grid(True, which="both", alpha=0.22)
    note_d = (
        f"Verdict: {adj['verdict_3c2']}\n"
        f"Living: {adj['living_scaling_tag']}\n"
        f"Static T/N4^(1/4) ∈ [{dg['T_over_N4_quarter_min']:.2f}, {dg['T_over_N4_quarter_max']:.2f}] | max|μ_stat|={dg['max_abs_mu_static']:.4f}\n"
        f"Gates: G1={adj['gates']['G1_virgin_philox_disjoint']} G2B={adj['gates']['G2B_c99_engine_self_tests_small_and_big_T160']} "
        f"G3={adj['gates']['G3_all_manifolds_mod50_constant_aspect_and_centered']} H1={adj['gates']['H1_4d_hausdorff_scaling_and_stalk_condensation']} "
        f"H2={adj['gates']['H2_living_clr_two_start_attractor_vs_frozen']} G4={adj['gates']['G4_target_3c2_second_order_uv_contraction_to_top_tier']}"
    )
    ax.text(
        0.985, 0.03, note_d, transform=ax.transAxes, ha="right", va="bottom", fontsize=6.2,
        bbox=dict(boxstyle="round,pad=0.28", facecolor="#F8F9FA", edgecolor="#BBBBBB"),
    )

    fig.suptitle(
        "EXP-LP-117 R2 (Module 117 / Target 3C-2): 32k → 512k 4D CDT Continuum FSS & Living CliffordCLR Audit",
        fontsize=10.6, fontweight="bold", y=0.985,
    )
    fig.tight_layout(rect=(0, 0, 1, 0.96))
    fig.savefig(FIGURE_PNG, dpi=300, facecolor="white")
    plt.close(fig)


def verify_receipt() -> None:
    if not RESULTS_JSON.exists() or not RESULTS_SHA.exists():
        raise SystemExit("ERROR: receipt or .sha256 missing")
    raw = RESULTS_JSON.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    expected_sha = RESULTS_SHA.read_text(encoding="utf-8").strip().split()[0]
    if actual_sha != expected_sha:
        raise SystemExit(f"SHA-256 MISMATCH: {actual_sha} != {expected_sha}")
    d = json.loads(raw.decode("utf-8"))
    adj = adjudicate(d)
    if (
        adj["gates"] != d["adjudication"]["gates"]
        or adj["verdict_3c2"] != d["adjudication"]["verdict_3c2"]
        or adj["living_scaling_tag"] != d["adjudication"]["living_scaling_tag"]
    ):
        raise SystemExit("ADJUDICATION RECOMPUTATION MISMATCH")
    for pid in [pt["pt_id"] for pt in STATIC_POINTS]:
        f_new = adj["fss_by_point"][pid]["fss_fit_raw"]
        f_old = d["adjudication"]["fss_by_point"][pid]["fss_fit_raw"]
        if f_new.get("n_valid") != f_old.get("n_valid"):
            raise SystemExit(f"FSS n_valid MISMATCH for {pid}")
        if f_new.get("ok") and abs(f_new["delta_AIC_pow_minus_const"] - f_old["delta_AIC_pow_minus_const"]) > 1e-9:
            raise SystemExit(f"FSS delta_AIC MISMATCH for {pid}")
    if d["mode"] == "confirmatory" and d["provenance"]["git_dirty"]:
        raise SystemExit("ERROR: confirmatory receipt has git_dirty=True")
    r2p = d.get("r2_readjudication_provenance")
    if r2p is not None:
        if d["mode"] == "confirmatory" and r2p.get("git_dirty"):
            raise SystemExit("ERROR: R2 re-adjudication receipt has git_dirty=True")
        if RESULTS_R1_JSON.exists():
            r1_actual = hashlib.sha256(RESULTS_R1_JSON.read_bytes()).hexdigest()
            if r1_actual != r2p.get("source_r1_sha256"):
                raise SystemExit(f"ERROR: source R1 archive SHA mismatch: {r1_actual} != {r2p.get('source_r1_sha256')}")
    print(
        f"VERIFY OK: {RESULTS_JSON.name} | sha256={actual_sha[:16]}... | "
        f"verdict={adj['verdict_3c2']} | living={adj['living_scaling_tag']} | gates={adj['gates']}"
    )


def run_re_adjudicate() -> None:
    """Deterministically re-adjudicate from the immutable R1 raw receipt without re-running
    unchanged 4D CDT simulations (zero simulation code changes between R1 and R2)."""
    if not RESULTS_R1_JSON.exists() or not RESULTS_R1_SHA.exists():
        raise SystemExit("ERROR: immutable R1 archive or .sha256 missing")
    prov_r2 = m114.git_provenance()
    prov_r2["script_relpath"] = str(SCRIPT_PATH.relative_to(REPO_ROOT))
    if prov_r2["git_dirty"]:
        raise SystemExit("REFUSING confirmatory R2 re-adjudication on dirty git worktree! Commit cleanly first.")
    r1_raw = RESULTS_R1_JSON.read_bytes()
    r1_sha = hashlib.sha256(r1_raw).hexdigest()
    r1_expected = RESULTS_R1_SHA.read_text(encoding="utf-8").strip().split()[0]
    if r1_sha != r1_expected:
        raise SystemExit(f"ERROR: R1 archive SHA-256 mismatch: {r1_sha} != {r1_expected}")

    payload = json.loads(r1_raw.decode("utf-8"))
    payload["analysis_revision"] = "R2_re_adjudicated_from_immutable_r1"
    payload["r2_readjudication_provenance"] = {
        **prov_r2,
        "source_r1_relpath": str(RESULTS_R1_JSON.relative_to(REPO_ROOT)),
        "source_r1_sha256": r1_sha,
    }
    payload["adjudication"] = adjudicate(payload)
    raw_txt = json.dumps(payload, indent=2) + "\n"
    RESULTS_JSON.write_text(raw_txt, encoding="utf-8")
    sha = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()
    RESULTS_SHA.write_text(f"{sha}  {RESULTS_JSON.name}\n", encoding="utf-8")
    make_figure(payload)
    adj = payload["adjudication"]
    print(f"[EXP-LP-117 R2 RE-ADJUDICATED] source_r1={r1_sha[:16]}... -> r2={sha[:16]}...")
    for pid, fp in adj["fss_by_point"].items():
        fr = fp["fss_fit_raw"]
        print(
            f"  Static {pid:12s}: n_valid={fr.get('n_valid')} jk_ok={fp['jk_complete_vec']} | "
            f"alpha={fr.get('pow_alpha_FSS', float('nan')):.3f} dAIC={fr.get('delta_AIC_pow_minus_const', float('nan')):.2f} "
            f"max_lag1={fp['max_lag1_autocorr_top']:.4f}",
            flush=True,
        )
    print(f"  Living: {adj['living_scaling_tag']} | {adj['living_phase_audit']['h2_scope_note']}", flush=True)
    verify_receipt()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["confirmatory", "dev"], default="confirmatory")
    ap.add_argument("--workers", type=int, default=8)
    ap.add_argument("--verify-only", action="store_true")
    ap.add_argument("--replot-only", action="store_true")
    ap.add_argument("--re-adjudicate", action="store_true")
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    if args.verify_only:
        verify_receipt()
        return
    if args.replot_only:
        verify_receipt()
        make_figure(json.loads(RESULTS_JSON.read_text(encoding="utf-8")))
        print(f"REPLOTTED: {FIGURE_PNG}")
        return
    if args.re_adjudicate:
        run_re_adjudicate()
        return

    prov = m114.git_provenance()
    prov["script_relpath"] = str(SCRIPT_PATH.relative_to(REPO_ROOT))
    if args.mode == "confirmatory" and prov["git_dirty"]:
        raise SystemExit("REFUSING confirmatory run on dirty git worktree! Commit cleanly first.")

    dev_mode = (args.mode == "dev")
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    tiers = TIERS_DEV if dev_mode else TIERS_CONF
    seed_reg = m114.SeedRegistry(ns)
    t0 = time.perf_counter()

    print(f"[EXP-LP-117] mode={args.mode}, ns={hex(ns)}, tiers={[t['tier'] for t in tiers]}, workers={args.workers}", flush=True)
    g0 = run_part_g0_mpmath()
    print(f"  G2A mpmath 55dps max_err = {g0['max_err']:.3e} (passed={g0['passed']})", flush=True)

    def make_seed(stage: int, a: int, b: int) -> int:
        # Philox-derived disjoint seed keys seeding the C99 engine's xoroshiro128+ PRNG
        k0_s, k1_s = seed_reg.alloc(stage, a, b)
        return int((k0_s ^ (k1_s * 2654435761)) & 0x7FFFFFFF)

    with tempfile.TemporaryDirectory(prefix="exp_lp117_cdt_") as tmpdir:
        so_small, so_big, compiler_str = compile_upgraded_c_engines(Path(tmpdir))
        st_res = run_engine_self_tests(so_small, so_big)
        print(
            f"  G2B C99 Self-Tests ({compiler_str}): passed={st_res['passed']} | "
            f"small_T80 db={st_res['small_T80']['max_db_err']:.2e} pl_bad={st_res['small_T80']['pl_bad_total']} | "
            f"big_T160 db={st_res['big_T160']['max_db_err']:.2e} pl_bad={st_res['big_T160']['pl_bad_total']}",
            flush=True,
        )
        assert st_res["passed"], f"C99 engine self-tests failed: {st_res}"

        # Build ALL jobs: Part 1 (static 5-vol), Part 2 (living vs frozen 5-vol), Part 3 (hysteresis 64k)
        p1_jobs: List[Dict[str, Any]] = []
        for ti, tcfg in enumerate(tiers):
            so_p = str(so_big if tcfg["big"] else so_small)
            for pi, pt in enumerate(STATIC_POINTS):
                for ri in range(tcfg["n_rep"]):
                    p1_jobs.append({
                        "kind": "p1", "so_path": so_p, "tier": tcfg["tier"], "pt_id": pt["pt_id"], "rep": ri,
                        "T": tcfg["T"], "kappa0": pt["kappa0"], "delta": pt["delta"],
                        "target_N4": float(tcfg["N4"]), "K4_init": pt["K4_init"],
                        "therm_steps": tcfg["therm"], "n_meas": tcfg["n_meas"], "steps_per_meas": tcfg["spm"],
                        "big": tcfg["big"], "dev_mode": dev_mode, "use_droplet_seed": True,
                        "seed": make_seed(10 + ti, pi, ri),
                    })

        p2_jobs: List[Dict[str, Any]] = []
        for ti, tcfg in enumerate(tiers):
            so_p = str(so_big if tcfg["big"] else so_small)
            for ii, icfg in enumerate(LIVING_INITS):
                for ri in range(tcfg["liv_reps"]):
                    p2_jobs.append({
                        "kind": "p2_liv", "so_path": so_p, "tier": tcfg["tier"], "init_id": icfg["init_id"], "rep": ri,
                        "living": True, "T": tcfg["T"], "target_N4": float(tcfg["N4"]),
                        "kappa0_init": icfg["kappa0"], "delta_init": icfg["delta"], "K4_init": icfg["K4_init"],
                        "n_epochs": tcfg["liv_ep"], "steps_per_epoch": tcfg["liv_spe"],
                        "big": tcfg["big"], "dev_mode": dev_mode,
                        "seed": make_seed(30 + ti, ii, ri),
                    })
                # Independent-seed executed Frozen-CLR (dK/dt = 0) control (identical epoch loop structure; 37 vs 75 epochs in conf)
                p2_jobs.append({
                    "kind": "p2_frz", "so_path": so_p, "tier": tcfg["tier"], "init_id": icfg["init_id"], "rep": 0,
                    "living": False, "T": tcfg["T"], "target_N4": float(tcfg["N4"]),
                    "kappa0_init": icfg["kappa0"], "delta_init": icfg["delta"], "K4_init": icfg["K4_init"],
                    "n_epochs": max(10, tcfg["liv_ep"] // 2), "steps_per_epoch": tcfg["liv_spe"],
                    "big": tcfg["big"], "dev_mode": dev_mode,
                    "seed": make_seed(50 + ti, ii, 0),
                })

        # Part 3: Two-start Cold vs Warm hysteresis at 64k (or 32k in dev)
        hyst_tier = tiers[1]
        p3_jobs: List[Dict[str, Any]] = []
        for pi, pt in enumerate(STATIC_POINTS[:2]):
            for si, (start_lbl, use_seed) in enumerate([("cold", True), ("warm", False)]):
                for ri in range(1 if dev_mode else 2):
                    p3_jobs.append({
                        "kind": "p3", "tag": f"{pt['pt_id']}_{start_lbl}",
                        "so_path": str(so_big if hyst_tier["big"] else so_small),
                        "tier": hyst_tier["tier"], "pt_id": pt["pt_id"], "rep": ri,
                        "T": hyst_tier["T"], "kappa0": pt["kappa0"], "delta": pt["delta"],
                        "target_N4": float(hyst_tier["N4"]), "K4_init": pt["K4_init"],
                        "therm_steps": hyst_tier["therm"], "n_meas": max(25, (hyst_tier["n_meas"] * 4) // 5),
                        "steps_per_meas": hyst_tier["spm"], "big": hyst_tier["big"], "dev_mode": dev_mode,
                        "use_droplet_seed": use_seed,
                        "seed": make_seed(70 + pi, si, ri),
                    })

        # Submit heaviest jobs FIRST (512k -> 256k -> 128k -> 64k -> 32k) for optimal load balance across workers!
        all_jobs = p1_jobs + p2_jobs + p3_jobs
        all_jobs.sort(key=lambda j: (-j["target_N4"], 0 if j["kind"] == "p1" else 1))
        print(f"  Submitting {len(all_jobs)} total 4D CDT jobs ({len(p1_jobs)} static + {len(p2_jobs)} living/frozen + {len(p3_jobs)} hysteresis)...", flush=True)

        p1_raw: Dict[str, Dict[str, List[Dict[str, Any]]]] = {t["tier"]: {pt["pt_id"]: [] for pt in STATIC_POINTS} for t in tiers}
        p2_liv_raw: Dict[str, List[Dict[str, Any]]] = {t["tier"]: [] for t in tiers}
        p2_frz_raw: Dict[str, List[Dict[str, Any]]] = {t["tier"]: [] for t in tiers}
        p3_raw: Dict[str, List[Dict[str, Any]]] = {}

        done_cnt = 0
        with ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {}
            for j in all_jobs:
                fn = living_or_frozen_worker if j["kind"].startswith("p2") else static_replica_worker
                futs[ex.submit(fn, j)] = j
            for fut in as_completed(futs):
                j = futs[fut]
                res = fut.result()
                done_cnt += 1
                if j["kind"] == "p1":
                    p1_raw[j["tier"]][j["pt_id"]].append(res)
                    print(f"    [{done_cnt:3d}/{len(all_jobs)}] P1 {j['tier']:4s} {j['pt_id']:12s} r{j['rep']} N4={np.mean(res['n4_s']):7.0f} r32={np.mean(res['r32_s']):.3f} K4={res['K4_crit']:.4f} ({res['elapsed_s']:.0f}s)", flush=True)
                elif j["kind"] == "p2_liv":
                    p2_liv_raw[j["tier"]].append(res)
                    print(f"    [{done_cnt:3d}/{len(all_jobs)}] P2 LIV {j['tier']:4s} {j['init_id']:14s} r{j['rep']} k0={res['kappa0_tail_mean']:.3f} D={res['delta_tail_mean']:.3f} R2={res['cos3_fit']['R2']:.3f} ({res['elapsed_s']:.0f}s)", flush=True)
                elif j["kind"] == "p2_frz":
                    p2_frz_raw[j["tier"]].append(res)
                    print(f"    [{done_cnt:3d}/{len(all_jobs)}] P2 FRZ {j['tier']:4s} {j['init_id']:14s} k0={res['kappa0_final']:.3f} D={res['delta_final']:.3f} ({res['elapsed_s']:.0f}s)", flush=True)
                else:
                    p3_raw.setdefault(j["tag"], []).append(res)
                    print(f"    [{done_cnt:3d}/{len(all_jobs)}] P3 HYST {j['tag']:18s} r{j['rep']} N4={np.mean(res['n4_s']):7.0f} r32={np.mean(res['r32_s']):.3f} ({res['elapsed_s']:.0f}s)", flush=True)

    # Pool Part 1 by tier & point
    p1_pooled: Dict[str, Dict[str, Any]] = {}
    for tcfg in tiers:
        tn = tcfg["tier"]
        p1_pooled[tn] = {}
        for pt in STATIC_POINTS:
            pid = pt["pt_id"]
            p1_pooled[tn][pid] = pool_and_diagnose_point(p1_raw[tn][pid])

    # Sort Part 2 deterministically
    for tcfg in tiers:
        tn = tcfg["tier"]
        p2_liv_raw[tn].sort(key=lambda r: (r["init_id"], r["rep"]))
        p2_frz_raw[tn].sort(key=lambda r: (r["init_id"], r["rep"]))

    # Pool Part 3 hysteresis comparisons
    p3_comps: Dict[str, Any] = {}
    for pt in STATIC_POINTS[:2]:
        pid = pt["pt_id"]
        pc = pool_and_diagnose_point(p3_raw[f"{pid}_cold"])
        pw = pool_and_diagnose_point(p3_raw[f"{pid}_warm"])
        p3_comps[pid] = {
            "cold": pc, "warm": pw,
            "abs_r32_diff": float(abs(pc["N32_over_N41"] - pw["N32_over_N41"])),
            "abs_R2_diff": float(abs(pc["cos3_fit"]["R2"] - pw["cos3_fit"]["R2"])),
            "abs_stalk_diff": float(abs(pc["cos3_fit"]["v_stalk"] - pw["cos3_fit"]["v_stalk"])),
        }

    payload: Dict[str, Any] = {
        "experiment_id": "EXP-LP-117",
        "rung": "Rung 2.20 (Target 3C-2 — 32k -> 512k Constant-Aspect-Ratio 4D CDT Continuum FSS & Living CliffordCLR Attractor)",
        "lean_module": "Foundation/Rung2_Matter_3D/FourDQuantumGeometryContinuumFssAndLivingCdtAttractorLaw.lean",
        "mode": args.mode,
        "tiers_config": tiers,
        "compiler": compiler_str,
        "provenance": prov,
        "seed_audit": seed_reg.summary(),
        "part_g0_mpmath": g0,
        "engine_self_tests": st_res,
        "part1_static_5vol_fss": {"by_tier": p1_pooled},
        "part2_living_vs_frozen": {"living_by_tier": p2_liv_raw, "frozen_by_tier": p2_frz_raw},
        "part3_hysteresis_64k": {"tier": hyst_tier["tier"], "T": hyst_tier["T"], "comparisons": p3_comps},
        "total_elapsed_s": round(time.perf_counter() - t0, 2),
    }
    payload["adjudication"] = adjudicate(payload)
    adj = payload["adjudication"]

    print(f"\n[EXP-LP-117] DONE in {payload['total_elapsed_s']}s | verdict_3c2={adj['verdict_3c2']} | living={adj['living_scaling_tag']}", flush=True)
    for pid, fp in adj["fss_by_point"].items():
        fr = fp["fss_fit_raw"]
        print(
            f"  Static {pid:12s}: a_vec={[round(x,3) for x in fp['a_lPl_2d_vec']]} | "
            f"R2={[round(x,3) for x in fp['R2_cos3_vec']]} | "
            f"alpha={fr.get('pow_alpha_FSS', float('nan')):.3f} dAIC={fr.get('delta_AIC_pow_minus_const', float('nan')):.2f} "
            f"btw_top={fp['between_replica_chi_frac_top']*100:.1f}% drift_top={fp['max_abs_drift_top']:.4f}",
            flush=True,
        )
    for tn, lt in adj["living_summary_by_tier"].items():
        print(
            f"  Living {tn:4s}: k0*={lt['k0_attractor_mean']:.3f} D*={lt['delta_attractor_mean']:.3f} | "
            f"d_liv={lt['d_final_living_AB']:.4f} vs d_frz={lt['d_final_frozen_AB']:.3f} "
            f"(ratio={lt['living_contraction_ratio']:.3f}) | R2={lt['R2_cos3_mean']:.3f} dH={lt['dH_geo_mean']:.2f} a2={lt['a_lPl_2d_mean']:.3f}",
            flush=True,
        )
    print(f"  Gates: {adj['gates']}", flush=True)

    if not args.no_write_receipt:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        raw_txt = json.dumps(payload, indent=2) + "\n"
        RESULTS_JSON.write_text(raw_txt, encoding="utf-8")
        sha = hashlib.sha256(raw_txt.encode("utf-8")).hexdigest()
        RESULTS_SHA.write_text(f"{sha}  {RESULTS_JSON.name}\n", encoding="utf-8")
        make_figure(payload)
        print(f"  SHA-256: {sha}")
        verify_receipt()


if __name__ == "__main__":
    main()

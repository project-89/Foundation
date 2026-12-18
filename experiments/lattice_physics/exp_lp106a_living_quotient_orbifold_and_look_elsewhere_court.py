#!/usr/bin/env python3
"""
EXP-LP-106A — Real 5D Living Quotient/Periodic Boundary-Topology Simulations
(Irges-Knechtli S^1/Z_2 Orbifold, 1-Wall Site-Link, Periodic S^1, Open 2-Wall),
Native L=4 Calibration & Directive #0 B=999 Phase-Shifted Look-Elsewhere Court
================================================================================

Strictly paired with Lean 4 Module 106
(`Foundation/Rung2_Matter_3D/LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean`)
and `EXP-LP-106B`.

Always a living, self-adjusting coupled-oscillator lattice (`dK/dt != 0`, CliffordCLR, zero free
parameters) benchmarked head-to-head against exact-sweep-matched Uniform-Frozen (`dK/dt = 0`)
controls across ALL FOUR gauge-invariant 5D boundary topologies:
  1. Open 2-Wall (`Link-Link`, N_5 in {6,7,8,9}, w=(1,...,1), r=(6,7,...,7,6))  [locked 105A/B]
  2. Periodic S^1 (`periodic_5d=1`, N_5 in {5,6,7,8}, N_5 vertical links, w=(1,...,1), r=(7,...,7))
  3. 1-Wall Site-Link Quotient (M in {11,13,15} odd cover, N_q=(M+1)/2 sites, w=(1/2,1,...,1),
     r=(7,7,...,7,6), effective volume N_eff=M/2, NO false frozen-link bulk feedback)
  4. S^1/Z_2 Orbifold (trivial gauge twist P = +1, unbroken gauge group on the geometric quotient;
     Irges-Knechtli horizontal fixed-site weight w = 1/2 [hep-lat/0411018 eqs. 4.8-4.14]:
     Site-Site for even covers M in {10,12,14,16} with w=(1/2,1,...,1,1/2), r=(7,...,7);
     Site-Link odd-cover extension for M in {11,13,15} with w=(1/2,1,...,1), r=(7,...,7,6),
     no frozen-link bulk feedback at the link-cut end).

Preregistered Gates (Astra Rung 2.11 Co-Design G1-G8):
  - G1: Clean commit check, predecessor digest verification (103A-105B + Mod106), disjoint seeds,
        and exact Fraction fixtures of Module 106 Part 3 parity conservation/flip/orbifold laws.
  - G2: Exact 5D gauge invariance on periodic S^1 (including seam plaquette v=N_5-1) and quotient
        actions across SU(2), SU(4), Sp(4), spanning-tree z_ref independence vs cut dependence,
        Polyakov winding holonomy invariance, polar conditioning (0 failures), and RK3 flow check.
  - G3: All 14 reflection spectral cases (M=10..16: Site-Site, Link-Link, Site-Link) matching
        4 sin^2(pi k / M) to < 1e-13, exact weighted quotient zero modes & living Hessians,
        exact periodic mass matrix using actual Kv[N_5-1], and limiting controls.
  - G4: Exact sweep-matched Living vs Uniform-Frozen 72-epoch L=3 simulations across xi in {5, 6},
        complete stationarity/collapse custody, and explicit separation of geometric half-step vs
        living wall deficit delta_wall (living > 0 vs frozen bare = 0).
  - G5: Native L=4 (V=256) Periodic S^1 and direct Irges-Knechtli quotient calibrations on locked
        103B (A_4D_lat) & 104B (A_lat) ladders with strict interiority (zero extrapolation),
        conditional + quadrature ladder SEs, winding holonomy, and cut-dependence diagnostics.
  - G6: Exhaustive preregistered blind catalogues for all 4 topologies across xi in {5, 6},
        explicit inherited xi <= N_eff cutoff eligibility flags, unique physical deduplication
        (merging identical t_break=0 models while keeping both weak orientations), and actual
        RG failure_reason counts.
  - G7: Live-memory byte-identical zero-leakage certificate (orig == None == +20% PDG bundle),
        validated batched C99 2-loop Pati-Salam solver (< 1e-7 vs DOP853; exact DOP853 recheck
        of all boundary/passing rows), and B=999 common-random-draw paired phase-shifted nulls
        (both 4-axis independent AND shared weak-sector phi_L=phi_R; Living vs Uniform-Frozen;
        including best-of-topologies multiplicity check).
  - G8: Independent reload of serialized JSON reproducing PDG scores, unique counts, primary
        rates T, phase-rank p-values p=(1+#{T_b>=T_0})/(B+1), and Living-vs-Frozen contrasts.
"""

from __future__ import annotations

import os
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("NUMEXPR_NUM_THREADS", "1")

import argparse
import ctypes
import hashlib
import importlib.util
import json
import math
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

SCRIPT_PATH = Path(__file__).resolve()
EXP_DIR = SCRIPT_PATH.parent
REPO_ROOT = EXP_DIR.parent.parent
RESULTS_DIR = EXP_DIR / "results"
FIGURES_DIR = EXP_DIR / "figures"

MOD106_LEAN = REPO_ROOT / "Foundation" / "Rung2_Matter_3D" / "LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean"
LOCKED_103A = RESULTS_DIR / "exp_lp103a_results.json"
LOCKED_103B = RESULTS_DIR / "exp_lp103b_results.json"
LOCKED_104A = RESULTS_DIR / "exp_lp104a_results.json"
LOCKED_104B = RESULTS_DIR / "exp_lp104b_results.json"
LOCKED_105A = RESULTS_DIR / "exp_lp105a_results.json"
LOCKED_105B = RESULTS_DIR / "exp_lp105b_results.json"

OUT_JSON = RESULTS_DIR / "exp_lp106a_results.json"
OUT_SHA = RESULTS_DIR / "exp_lp106a_results.json.sha256"
OUT_FIG = FIGURES_DIR / "fig126_exp_lp106a_living_quotient_orbifold_and_look_elsewhere.png"


def _load_module(name: str, relpath: str):
    path = REPO_ROOT / relpath
    spec = importlib.util.spec_from_file_location(name, str(path))
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


exp105b = _load_module("exp105b_106a", "experiments/lattice_physics/exp_lp105b_native_L4_thin_chiral_court_and_3regime_cliff_scaling.py")
exp105a = exp105b.exp105a
exp104b = exp105b.exp104b
exp104a = exp105a.exp104a
exp103b = exp105a.exp103b
exp103a = exp105a.exp103a
exp102b = exp105a.exp102b
exp102a = exp105a.exp102a
exp101a = exp105a.exp101a
exp100b = exp105a.exp100b
exp100a = exp105a.exp100a
exp099a = exp105a.exp099a
exp075 = exp105a.exp075

MAX_WORKERS = min(8, os.cpu_count() or 4)
RVH_ISO_A4 = float(exp102b.RVH_ISO_A4)
CG_A4_D4 = math.pi * math.sqrt(5.0) / 2.0  # C_G for SU(4), Sp(4), and Chiral_d4 (SU(2)/2)


def make_disjoint_seed(stage_id: int, job_id: int, field_idx: int, ep: int) -> int:
    """Bit-partitioned 64-bit seed generator guaranteeing zero overlap across all A0/A1/A2 jobs,
    chiral fields (0, 1), and epochs (0..71).
    Layout: [prefix 0x106A (16b) << 44] | [stage (4b) << 40] | [job (20b) << 20] | [field (8b) << 12] | [ep (12b)].
    """
    assert 0 <= stage_id < 16 and 0 <= job_id < (1 << 20) and 0 <= field_idx < 256 and 0 <= ep < 4096
    return (0x106A << 44) | (stage_id << 40) | (job_id << 20) | (field_idx << 12) | ep


def _build_a1_job_specs() -> list[tuple[int, str, str, str, int, float, str, bool]]:
    """Deterministic job table for A1 (148 equalized 72-epoch L=3 runs, unique job_id 0..147)."""
    jobs = []
    jid = 0
    for fam in ("SU4", "Chiral_d4", "Sp4"):
        for xi in (5.0, 6.0):
            for N5 in (5, 6, 7, 8):
                for mode in ("living", "frozen_uniform"):
                    tag = f"L3_{fam}_per_N{N5}_xi{int(xi)}_{'Liv' if mode=='living' else 'Frz'}_Cold"
                    jobs.append((jid, tag, fam, "periodic", N5, xi, mode, True))
                    jid += 1
            for M in range(10, 17):
                topo = "site_site" if (M % 2 == 0) else "site_link"
                for mode in ("living", "frozen_uniform"):
                    tag = f"L3_{fam}_{topo}_M{M}_xi{int(xi)}_{'Liv' if mode=='living' else 'Frz'}_Cold"
                    jobs.append((jid, tag, fam, topo, M, xi, mode, True))
                    jid += 1
    for fam in ("SU4", "Chiral_d4"):
        for xi in (5.0, 6.0):
            for topo, param in [("periodic", 6), ("site_link", 11), ("site_link", 13), ("site_site", 14)]:
                tag = f"L3_{fam}_{topo}_P{param}_xi{int(xi)}_Liv_Hot"
                jobs.append((jid, tag, fam, topo, param, xi, "living", False))
                jid += 1
    return jobs


def _build_a2_job_specs() -> list[tuple[int, str, str, str, int, float, str, bool]]:
    """Deterministic job table for A2 (18 native L=4 V=256 runs, unique job_id 0..17)."""
    raw = [
        ("L4_Chiral_per_N5_xi6_Liv", "Chiral_d4", "periodic", 5, 6.0, "living", True),
        ("L4_Chiral_per_N6_xi6_Liv", "Chiral_d4", "periodic", 6, 6.0, "living", True),
        ("L4_Chiral_per_N7_xi6_Liv", "Chiral_d4", "periodic", 7, 6.0, "living", True),
        ("L4_Chiral_per_N6_xi6_Frz", "Chiral_d4", "periodic", 6, 6.0, "frozen_uniform", True),
        ("L4_SU4_per_N6_xi6_Liv",    "SU4",       "periodic", 6, 6.0, "living", True),
        ("L4_SU4_per_N7_xi6_Liv",    "SU4",       "periodic", 7, 6.0, "living", True),
        ("L4_SU4_per_N6_xi6_Frz",    "SU4",       "periodic", 6, 6.0, "frozen_uniform", True),
        ("L4_Sp4_per_N6_xi6_Liv",    "Sp4",       "periodic", 6, 6.0, "living", True),
        ("L4_Sp4_per_N7_xi6_Liv",    "Sp4",       "periodic", 7, 6.0, "living", True),
        ("L4_Sp4_per_N6_xi6_Frz",    "Sp4",       "periodic", 6, 6.0, "frozen_uniform", True),
        ("L4_Chiral_site_link_M11_xi6_Liv", "Chiral_d4", "site_link", 11, 6.0, "living", True),
        ("L4_Chiral_site_link_M11_xi6_Frz", "Chiral_d4", "site_link", 11, 6.0, "frozen_uniform", True),
        ("L4_Chiral_site_site_M14_xi6_Liv", "Chiral_d4", "site_site", 14, 6.0, "living", True),
        ("L4_Chiral_site_site_M14_xi6_Frz", "Chiral_d4", "site_site", 14, 6.0, "frozen_uniform", True),
        ("L4_SU4_site_link_M13_xi6_Liv",    "SU4",       "site_link", 13, 6.0, "living", True),
        ("L4_SU4_site_link_M13_xi6_Frz",    "SU4",       "site_link", 13, 6.0, "frozen_uniform", True),
        ("L4_Sp4_site_link_M11_xi6_Liv",    "Sp4",       "site_link", 11, 6.0, "living", True),
        ("L4_Sp4_site_link_M11_xi6_Frz",    "Sp4",       "site_link", 11, 6.0, "frozen_uniform", True),
    ]
    return [(idx, *row) for idx, row in enumerate(raw)]


def verify_global_seed_disjointness() -> dict[str, Any]:
    """Enumerate EVERY epoch/field C99 RNG seed across A0, A1 (148x72), and A2 (18x56) and assert 0 collisions."""
    all_seeds: list[int] = []
    # A0 seeds (stage 0, job_ids 0..11)
    for j in range(12):
        all_seeds.append(make_disjoint_seed(0, j, 0, 0))
    # A1 seeds (stage 1, 148 jobs x 72 epochs x {1 or 2} fields)
    for jid, _, fam, *_ in _build_a1_job_specs():
        n_f = 2 if fam == "Chiral_d4" else 1
        for f_i in range(n_f):
            for ep in range(72):
                all_seeds.append(make_disjoint_seed(1, jid, f_i, ep))
    # A2 seeds (stage 2, 18 jobs x 56 epochs x {1 or 2} fields)
    for jid, _, fam, *_ in _build_a2_job_specs():
        n_f = 2 if fam == "Chiral_d4" else 1
        for f_i in range(n_f):
            for ep in range(56):
                all_seeds.append(make_disjoint_seed(2, jid, f_i, ep))
    n_total = len(all_seeds)
    n_unique = len(set(all_seeds))
    return {
        "total_epoch_field_seeds": n_total,
        "unique_epoch_field_seeds": n_unique,
        "n_collisions": n_total - n_unique,
        "disjoint_pass": bool(n_total == n_unique),
    }


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=REPO_ROOT, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--short"], cwd=REPO_ROOT, text=True).strip())
    return head, dirty


# ==============================================================================
# C99 WRAPPERS WITH EXPLICIT PERIODIC_5D SUPPORT (SU(2), SU(4), Sp(4))
# ==============================================================================

def _c99_step_sun_topo(
    L: int, N5: int, periodic_5d: int, N: int, bh: np.ndarray, bv: np.ndarray,
    n_therm: int, n_meas: int, n_or: int, seed: int, init_mode: int,
    U4: np.ndarray, VA: np.ndarray, VB: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Call locked C99 run_5d_slab_mc_layered with explicit periodic_5d in {0, 1}."""
    dp = ctypes.POINTER(ctypes.c_double)
    p4 = np.zeros(n_meas * N5, dtype=np.float64)
    n_vert = N5 if periodic_5d else max(0, N5 - 1)
    p5 = np.zeros(max(1, n_meas * n_vert), dtype=np.float64)
    bv_arg = np.ascontiguousarray(bv, dtype=np.float64) if n_vert > 0 else np.zeros(1, dtype=np.float64)
    bh_arg = np.ascontiguousarray(bh, dtype=np.float64)
    VA_arg = VA if n_vert > 0 else np.zeros(2 * N * N, dtype=np.float64)
    VB_arg = VB if n_vert > 0 else np.zeros(2 * N * N, dtype=np.float64)
    rc = exp103b._C99_LIB.run_5d_slab_mc_layered(
        int(L), int(N5), int(periodic_5d), 0, int(N),
        bh_arg.ctypes.data_as(dp), bv_arg.ctypes.data_as(dp),
        int(n_therm), int(n_meas), int(n_or), ctypes.c_uint64(seed),
        int(init_mode),
        U4.ctypes.data_as(dp), VA_arg.ctypes.data_as(dp), VB_arg.ctypes.data_as(dp),
        p4.ctypes.data_as(dp), p5.ctypes.data_as(dp),
    )
    if rc != 0:
        raise RuntimeError(f"C99 run_5d_slab_mc_layered failed rc={rc}")
    return (
        np.mean(p4.reshape(n_meas, N5), axis=0),
        (np.mean(p5[: n_meas * n_vert].reshape(n_meas, n_vert), axis=0) if n_vert > 0 else np.zeros(0, dtype=np.float64)),
    )


def _c99_step_sp4_topo(
    L: int, N5: int, periodic_5d: int, bh: np.ndarray, bv: np.ndarray,
    n_therm: int, n_meas: int, n_or: int, seed: int, init_mode: int,
    U4: np.ndarray, VA: np.ndarray, VB: np.ndarray,
) -> tuple[np.ndarray, np.ndarray]:
    """Call locked C99 run_5d_slab_sp4 with explicit periodic_5d in {0, 1}."""
    dp = ctypes.POINTER(ctypes.c_double)
    p4 = np.zeros(n_meas * N5, dtype=np.float64)
    n_vert = N5 if periodic_5d else max(0, N5 - 1)
    p5 = np.zeros(max(1, n_meas * n_vert), dtype=np.float64)
    bv_arg = np.ascontiguousarray(bv, dtype=np.float64) if n_vert > 0 else np.zeros(1, dtype=np.float64)
    bh_arg = np.ascontiguousarray(bh, dtype=np.float64)
    VA_arg = VA if n_vert > 0 else np.zeros(32, dtype=np.float64)
    VB_arg = VB if n_vert > 0 else np.zeros(32, dtype=np.float64)
    rc = exp104b._C99_LIB.run_5d_slab_sp4(
        int(L), int(N5), int(periodic_5d),
        bh_arg.ctypes.data_as(dp), bv_arg.ctypes.data_as(dp),
        int(n_therm), int(n_meas), int(n_or), ctypes.c_uint64(seed), int(init_mode),
        U4.ctypes.data_as(dp), VA_arg.ctypes.data_as(dp), VB_arg.ctypes.data_as(dp),
        p4.ctypes.data_as(dp), p5.ctypes.data_as(dp),
    )
    if rc != 0:
        raise RuntimeError(f"C99 run_5d_slab_sp4 failed rc={rc}")
    return (
        np.mean(p4.reshape(n_meas, N5), axis=0),
        (np.mean(p5[: n_meas * n_vert].reshape(n_meas, n_vert), axis=0) if n_vert > 0 else np.zeros(0, dtype=np.float64)),
    )


# ==============================================================================
# EXACT WEIGHTED QUOTIENT & PERIODIC HESSIAN (FIXING 102A's Kv[0] WRAP BUG!)
# ==============================================================================

def build_weighted_quotient_D(
    Kh: np.ndarray, Kv: np.ndarray, orbit_w: np.ndarray, rvh: float, periodic: bool
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Exact symmetric normalized weighted Hessian D = M^{-1/2} L M^{-1/2} where
    M = diag(orbit_w * Kh) and L is the weighted vertical Laplacian using ACTUAL Kv[N5-1]
    when periodic=True (never substituting Kv[0]!).
    """
    N5 = len(Kh)
    m_vec = np.asarray(orbit_w, dtype=np.float64) * np.asarray(Kh, dtype=np.float64)
    L_mat = np.zeros((N5, N5), dtype=np.float64)
    n_vert = N5 if periodic else (N5 - 1)
    assert len(Kv) == n_vert
    for v in range(n_vert):
        sp = (v + 1) % N5
        w_v = rvh * float(Kv[v])
        L_mat[v, v] += w_v
        L_mat[sp, sp] += w_v
        L_mat[v, sp] -= w_v
        L_mat[sp, v] -= w_v
    inv_sq = 1.0 / np.sqrt(m_vec)
    D = (inv_sq[:, None] * L_mat) * inv_sq[None, :]
    D = 0.5 * (D + D.T)
    ev, vecs = np.linalg.eigh(D)
    v0 = np.sqrt(m_vec)
    v0 /= np.linalg.norm(v0)
    return D, ev, v0


def topology_spec(topo: str, param: int) -> dict[str, Any]:
    """Canonical zero-free-parameter lattice geometry for each topology:
      - 'periodic':  param = N5 (5..8); N_q = N5, periodic=1, w=(1,...,1), r=(7,...,7), N_eff=N5
      - 'site_site': param = M (even 10,12,14,16); N_q = M/2+1, periodic=0, w=(1/2,1,...,1,1/2), r=(7,...,7), N_eff=M/2
      - 'site_link': param = M (odd  11,13,15);    N_q = (M+1)/2, periodic=0, w=(1/2,1,...,1), r=(7,...,7,6), N_eff=M/2
                     (identical up to slice reversal to the 1-Wall Site-Open quotient of a 2N-1 open cover!)
      - 'link_link': param = M (even 12,14,16,18); N_q = M/2, periodic=0, w=(1,...,1), r=(6,7,...,7,6), N_eff=M/2
    """
    if topo == "periodic":
        N5 = int(param)
        return {
            "topo": topo, "param": N5, "N_q": N5, "n_vert": N5, "periodic_5d": 1,
            "orbit_w": np.ones(N5, dtype=np.float64),
            "fixed_site_ends": (False, False),  # (s=0 is site-fixed?, s=N_q-1 is site-fixed?)
            "N_eff": float(N5),
        }
    elif topo == "site_site":
        M = int(param)
        assert M % 2 == 0 and M >= 4
        n = M // 2
        w = np.ones(n + 1, dtype=np.float64); w[0] = 0.5; w[-1] = 0.5
        return {
            "topo": topo, "param": M, "N_q": n + 1, "n_vert": n, "periodic_5d": 0,
            "orbit_w": w, "fixed_site_ends": (True, True), "N_eff": 0.5 * M,
        }
    elif topo == "site_link":
        M = int(param)
        assert M % 2 == 1 and M >= 3
        n = (M - 1) // 2
        w = np.ones(n + 1, dtype=np.float64); w[0] = 0.5
        return {
            "topo": topo, "param": M, "N_q": n + 1, "n_vert": n, "periodic_5d": 0,
            "orbit_w": w, "fixed_site_ends": (True, False), "N_eff": 0.5 * M,
        }
    elif topo == "link_link":
        M = int(param)
        assert M % 2 == 0 and M >= 4
        n = M // 2
        return {
            "topo": topo, "param": M, "N_q": n, "n_vert": n - 1, "periodic_5d": 0,
            "orbit_w": np.ones(n, dtype=np.float64), "fixed_site_ends": (False, False), "N_eff": 0.5 * M,
        }
    raise ValueError(f"Unknown topology: {topo}")


# ==============================================================================
# PERIODIC & QUOTIENT ZERO-MODE PROJECTION, WINDING HOLONOMY & SPANNING-TREE CUT
# ==============================================================================

def _project_periodic_or_quotient_zeromode(
    U4_buf: np.ndarray, VA_buf: np.ndarray, VB_buf: np.ndarray,
    weights: np.ndarray, tables: dict, N5: int, N: int, is_sp4: bool,
    periodic_5d: int, z_ref: int = 0, s_cut: int | None = None,
) -> tuple[np.ndarray, dict[str, Any]]:
    """Exact gauge-covariant zero-mode projection for both open/quotient (periodic_5d=0)
    and periodic S^1 (periodic_5d=1, explicit spanning-tree cut at link s_cut -> (s_cut+1)%N5).
    Also returns exact Polyakov winding holonomy Re Tr(W)/N when periodic_5d=1!
    """
    V = tables["V"]
    nb_plus = tables["nb_plus"]
    U4 = U4_buf.view(np.complex128).reshape(N5, V, 5, N, N)
    n_vert = N5 if periodic_5d else (N5 - 1)
    VA = VA_buf.view(np.complex128).reshape(n_vert, V, N, N)
    VB = VB_buf.view(np.complex128).reshape(n_vert, V, N, N)

    winding_A = None; winding_B = None
    if periodic_5d:
        # Exact Polyakov loop W(x) = V(0) V(1) ... V(N5-1)
        WA = VA[0].copy(); WB = VB[0].copy()
        for s in range(1, N5):
            WA = WA @ VA[s]
            WB = WB @ VB[s]
        winding_A = float(np.mean(np.real(np.trace(WA, axis1=-2, axis2=-1))) / float(N))
        winding_B = float(np.mean(np.real(np.trace(WB, axis1=-2, axis2=-1))) / float(N))
        # Cyclically roll slices so the declared spanning-tree cut sits between local N5-1 and 0!
        cut = (N5 - 1) if s_cut is None else int(s_cut) % N5
        shift = (cut + 1) % N5
        # Local index j corresponds to global slice (shift + j) % N5
        idx_s = [(shift + j) % N5 for j in range(N5)]
        U4_loc = U4[idx_s]
        VA_loc = VA[idx_s[:-1]]  # N5-1 tree links (link s_cut omitted!)
        VB_loc = VB[idx_s[:-1]]
        w_loc = np.asarray(weights, dtype=np.float64)[idx_s]
        z_loc = (z_ref - shift) % N5
    else:
        U4_loc = U4; VA_loc = VA; VB_loc = VB
        w_loc = np.asarray(weights, dtype=np.float64)
        z_loc = int(z_ref)

    TA = np.zeros((N5, V, N, N), dtype=np.complex128)
    TB = np.zeros((N5, V, N, N), dtype=np.complex128)
    IN = np.eye(N, dtype=np.complex128)[None, :, :]
    TA[z_loc] = IN; TB[z_loc] = IN
    for s in range(z_loc + 1, N5):
        TA[s] = TA[s - 1] @ VA_loc[s - 1]
        TB[s] = TB[s - 1] @ VB_loc[s - 1]
    for s in range(z_loc - 1, -1, -1):
        TA[s] = TA[s + 1] @ np.conj(np.swapaxes(VA_loc[s], -1, -2))
        TB[s] = TB[s + 1] @ np.conj(np.swapaxes(VB_loc[s], -1, -2))
    w_norm = w_loc / float(np.sum(w_loc))
    M = np.zeros((V, 5, N, N), dtype=np.complex128)
    for s in range(N5):
        TB_nb_dag = np.conj(np.swapaxes(TB[s][nb_plus], -1, -2))
        M += w_norm[s] * (TA[s][:, None, :, :] @ U4_loc[s] @ TB_nb_dag)
    if is_sp4:
        Q, st = exp104b._sp4_polar_project(M)
        st["min_sv_or_qnorm"] = st["min_sv"]
    else:
        Q, st = exp103b._sun_polar_project(M, N)
    if periodic_5d:
        st["winding_holonomy_A"] = winding_A
        st["winding_holonomy_B"] = winding_B
        st["winding_holonomy_mean"] = 0.5 * (winding_A + winding_B)
    return Q, st


def _apply_random_5d_gauge_transform_topo(
    U4_buf: np.ndarray, VA_buf: np.ndarray, VB_buf: np.ndarray,
    tables: dict, N5: int, N: int, is_sp4: bool, periodic_5d: int, seed: int,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Random 5D gauge transform preserving SU(N) or USp(4) and periodic_5d wrap link v=N5-1."""
    rng = np.random.default_rng(seed)
    V, nb_plus = tables["V"], tables["nb_plus"]
    n_vert = N5 if periodic_5d else (N5 - 1)

    def _rand_group(shape):
        if is_sp4:
            # Random USp(4) via quaternion/symplectic polar projection of M_2(H) Gaussian
            n_tot = int(np.prod(shape))
            # Build random quaternionic 2x2 matrices: blocks [[a, b], [-conj(b), conj(a)]]
            out = np.zeros((n_tot, 4, 4), dtype=np.complex128)
            for bi in range(2):
                for bj in range(2):
                    q = rng.normal(size=(n_tot, 4))
                    a = q[:, 0] + 1j * q[:, 1]
                    b = q[:, 2] + 1j * q[:, 3]
                    out[:, 2*bi,   2*bj]   = a
                    out[:, 2*bi,   2*bj+1] = b
                    out[:, 2*bi+1, 2*bj]   = -np.conj(b)
                    out[:, 2*bi+1, 2*bj+1] = np.conj(a)
            Q, _ = exp104b._sp4_polar_project(out)
            return Q.reshape(shape + (4, 4))
        return exp103b._random_sun_batch(rng, shape, N)

    gA = _rand_group((N5, V))
    gB = _rand_group((N5, V))
    U4 = U4_buf.view(np.complex128).reshape(N5, V, 5, N, N).copy()
    VA = VA_buf.view(np.complex128).reshape(n_vert, V, N, N).copy()
    VB = VB_buf.view(np.complex128).reshape(n_vert, V, N, N).copy()
    for s in range(N5):
        gB_nb_dag = np.conj(np.swapaxes(gB[s][nb_plus], -1, -2))
        U4[s] = gA[s][:, None, :, :] @ U4[s] @ gB_nb_dag
    for v in range(n_vert):
        sp = (v + 1) % N5
        VA[v] = gA[v] @ VA[v] @ np.conj(np.swapaxes(gA[sp], -1, -2))
        VB[v] = gB[v] @ VB[v] @ np.conj(np.swapaxes(gB[sp], -1, -2))
    return (
        np.ascontiguousarray(U4).view(np.float64).ravel(),
        np.ascontiguousarray(VA).view(np.float64).ravel(),
        np.ascontiguousarray(VB).view(np.float64).ravel(),
    )


# ==============================================================================
# PART A0 — PROVENANCE, PARITY FIXTURES, GAUGE/SEAM/FLOW & 14-CASE SPECTRA (G1-G3)
# ==============================================================================

def run_part_a0_checks(d103a: dict) -> dict[str, Any]:
    t0 = time.perf_counter()

    # G1: Predecessor sidecars + Mod 106 digest + exact Fraction fixtures of Module 106 Part 3
    pred_files = [LOCKED_103A, LOCKED_103B, LOCKED_104A, LOCKED_104B, LOCKED_105A, LOCKED_105B]
    pred_digests = {}
    sidecars_ok = True
    for p in pred_files:
        got = sha256_file(p)
        sc = Path(str(p) + ".sha256")
        exp_sha = sc.read_text().strip().split()[0] if sc.exists() else ""
        ok = (got == exp_sha)
        sidecars_ok = sidecars_ok and ok
        pred_digests[p.name] = {"sha256": got, "sidecar_match": ok}
    mod106_sha = sha256_file(MOD106_LEAN) if MOD106_LEAN.exists() else ""

    # Exact Fraction parity fixtures (Module 106 Part 3)
    Delta_q = Fraction(7434, 1000)
    delta_q = Delta_q / 2
    aL_q, aR_q = Fraction(-10600, 1000), Fraction(-10600, 1000)
    s_even, j_mid = 14, -7  # s + 2*j + 1 = +1 (odd midpoint!)
    S_targ_q = (aL_q + aR_q) + s_even * Delta_q
    D_targ_q = (aR_q - aL_q) + (s_even + 2 * j_mid + 1) * Delta_q
    # 1. k=2 (Open -> Periodic S^1): min dist to D_targ among |S - S_targ| < Delta_q is >= Delta_q
    k2_min_d = min(
        abs(((aR_q + Delta_q * r + 2 * delta_q) - (aL_q + Delta_q * l + 2 * delta_q)) - D_targ_q)
        for l in range(0, 15) for r in range(0, 15)
        if abs(((aL_q + Delta_q * l + 2 * delta_q) + (aR_q + Delta_q * r + 2 * delta_q)) - S_targ_q) < Delta_q
    )
    # 2. k=1 (Open -> 1-Wall with 2*delta=Delta): l=-j-1=6, r=s+j=7 hits EXACT zero error!
    l_1w, r_1w = -j_mid - 1, s_even + j_mid
    err_S_1w = abs(((aL_q + Delta_q * l_1w + delta_q) + (aR_q + Delta_q * r_1w + delta_q)) - S_targ_q)
    err_D_1w = abs(((aR_q + Delta_q * r_1w + delta_q) - (aL_q + Delta_q * l_1w + delta_q)) - D_targ_q)
    # 3. delta=0 frozen invariance: k=1 and k=2 give identical S, D to k=0
    frozen_inv_ok = all(
        ((aL_q + Delta_q * l + k * 0) + (aR_q + Delta_q * r + k * 0)) == ((aL_q + Delta_q * l) + (aR_q + Delta_q * r))
        for k in (1, 2) for l in (6, 7) for r in (7, 8)
    )
    # 4. S^1/Z_2 half-step exact odd-index representability: kD = s + 2j + 1 = 1 -> ML = 13, MR = 15 (both odd!)
    kD_q = s_even + 2 * j_mid + 1
    ML_q, MR_q = s_even - kD_q, s_even + kD_q
    orb_S_err = abs((aL_q + (Delta_q / 2) * ML_q) + (aR_q + (Delta_q / 2) * MR_q) - S_targ_q)
    orb_D_err = abs((aR_q + (Delta_q / 2) * MR_q) - (aL_q + (Delta_q / 2) * ML_q) - D_targ_q)
    parity_fixtures_ok = bool(
        k2_min_d == Delta_q and err_S_1w == 0 and err_D_1w == 0
        and frozen_inv_ok and orb_S_err == 0 and orb_D_err == 0
        and (ML_q % 2 == 1) and (MR_q % 2 == 1)
    )

    # G2: Exact 5D gauge invariance, seam plaquette, z_ref independence vs cut dependence, winding holonomy & flow
    tables2 = exp102b._build_a4_index_tables(2)
    V2 = tables2["V"]
    g2_details = {}
    g2_ok = True
    for g_idx, (gname, N, is_sp4) in enumerate([("SU2", 2, False), ("SU4", 4, False), ("Sp4", 4, True)]):
        msz = 2 * N * N
        # (a) Periodic S^1 (N5=4, periodic_5d=1, 4 vertical links wrapping s=3 -> 0!)
        N5 = 4
        bh = np.array([1.7, 1.9, 2.0, 1.8], dtype=np.float64)
        bv = np.array([25.0, 28.0, 26.0, 29.0], dtype=np.float64)
        U4 = np.zeros(N5 * V2 * 5 * msz, dtype=np.float64)
        VA = np.zeros(N5 * V2 * msz, dtype=np.float64)
        VB = np.zeros(N5 * V2 * msz, dtype=np.float64)
        step_fn = (lambda b_h, b_v, nt, nm, sd, im, u, va, vb: _c99_step_sp4_topo(2, N5, 1, b_h, b_v, nt, nm, 0, sd, im, u, va, vb)) if is_sp4 else (
            lambda b_h, b_v, nt, nm, sd, im, u, va, vb: _c99_step_sun_topo(2, N5, 1, N, b_h, b_v, nt, nm, 0, sd, im, u, va, vb)
        )
        # Generate nontrivial thermalized periodic configuration with dedicated A0 disjoint seed
        step_fn(bh, bv, 8, 2, make_disjoint_seed(0, 4 * g_idx + 0, 0, 0), 1, U4, VA, VB)
        # Measure plaquettes BEFORE gauge transform (0 therm, 1 meas with 0 updates? No: compute directly via _project & plaquettes!)
        # Actually measure via direct numpy plaquette evaluation including seam v=N5-1!
        def _direct_plaqs_periodic(u_b, va_b, vb_b):
            u = u_b.view(np.complex128).reshape(N5, V2, 5, N, N)
            va = va_b.view(np.complex128).reshape(N5, V2, N, N)
            vb = vb_b.view(np.complex128).reshape(N5, V2, N, N)
            p4_v = [exp103b.a4_mean_hex_plaq_sun(u[s], tables2, N) for s in range(N5)]
            nb_p = tables2["nb_plus"]
            p5_v = []
            for v in range(N5):
                sp = (v + 1) % N5
                # Vertical plaquette: U4(v, cell, a) * VB(v, nb_plus) * U4(sp, cell, a)^dag * VA(v, cell)^dag
                t = u[v] @ vb[v][nb_p] @ np.conj(np.swapaxes(u[sp], -1, -2)) @ np.conj(np.swapaxes(va[v], -1, -2))[:, None, :, :]
                p5_v.append(float(np.mean(np.real(np.trace(t, axis1=-2, axis2=-1))) / float(N)))
            return np.array(p4_v), np.array(p5_v)

        p4_a, p5_a = _direct_plaqs_periodic(U4, VA, VB)
        U4_g, VA_g, VB_g = _apply_random_5d_gauge_transform_topo(U4, VA, VB, tables2, N5, N, is_sp4, 1, 106100 + N + (50 if is_sp4 else 0))
        p4_b, p5_b = _direct_plaqs_periodic(U4_g, VA_g, VB_g)
        gauge_plaq_err = float(max(np.max(np.abs(p4_a - p4_b)), np.max(np.abs(p5_a - p5_b))))

        # Zero-mode projection gauge invariance, z_ref invariance (fixed cut), cut sensitivity, and winding holonomy invariance
        Q0, st0 = _project_periodic_or_quotient_zeromode(U4, VA, VB, bh, tables2, N5, N, is_sp4, 1, z_ref=0, s_cut=3)
        Q0_g, st0_g = _project_periodic_or_quotient_zeromode(U4_g, VA_g, VB_g, bh, tables2, N5, N, is_sp4, 1, z_ref=0, s_cut=3)
        Qz2, _ = _project_periodic_or_quotient_zeromode(U4, VA, VB, bh, tables2, N5, N, is_sp4, 1, z_ref=2, s_cut=3)
        Qcut1, _ = _project_periodic_or_quotient_zeromode(U4, VA, VB, bh, tables2, N5, N, is_sp4, 1, z_ref=0, s_cut=1)
        p0_0 = exp103b.a4_mean_hex_plaq_sun(Q0, tables2, N)
        p0_g = exp103b.a4_mean_hex_plaq_sun(Q0_g, tables2, N)
        p0_z2 = exp103b.a4_mean_hex_plaq_sun(Qz2, tables2, N)
        p0_cut1 = exp103b.a4_mean_hex_plaq_sun(Qcut1, tables2, N)
        zm_gauge_err = abs(p0_0 - p0_g)
        zref_err = abs(p0_0 - p0_z2)
        wind_gauge_err = abs(st0["winding_holonomy_mean"] - st0_g["winding_holonomy_mean"])
        cut_diff = abs(p0_0 - p0_cut1)

        # RK3 Wilson flow 4 vs 8 step refinement
        if is_sp4:
            pf4, _, uerr = exp104b.a4_wilson_flow_rk3_sp4(Q0, tables2, dt=0.01, n_steps=4)
            pf8, _, _ = exp104b.a4_wilson_flow_rk3_sp4(Q0, tables2, dt=0.005, n_steps=8)
        else:
            pf4, _, uerr = exp103b.a4_wilson_flow_rk3_sun(Q0, tables2, N, dt=0.01, n_steps=4)
            pf8, _, _ = exp103b.a4_wilson_flow_rk3_sun(Q0, tables2, N, dt=0.005, n_steps=8)
        flow_diff = abs(pf4 - pf8)

        # (b) Site-Link quotient (M=7 -> N_q=4, w=(0.5, 1, 1, 1), periodic_5d=0) gauge invariance & weighted projection
        w_sl = np.array([0.5, 1.0, 1.0, 1.0], dtype=np.float64)
        bh_q = w_sl * bh; bv_q = bv[:3]
        U4q = np.zeros(N5 * V2 * 5 * msz, dtype=np.float64)
        VAq = np.zeros((N5 - 1) * V2 * msz, dtype=np.float64)
        VBq = np.zeros((N5 - 1) * V2 * msz, dtype=np.float64)
        if is_sp4:
            _c99_step_sp4_topo(2, N5, 0, bh_q, bv_q, 6, 2, 0, make_disjoint_seed(0, 4 * g_idx + 2, 0, 0), 1, U4q, VAq, VBq)
        else:
            _c99_step_sun_topo(2, N5, 0, N, bh_q, bv_q, 6, 2, 0, make_disjoint_seed(0, 4 * g_idx + 2, 0, 0), 1, U4q, VAq, VBq)
        U4q_g, VAq_g, VBq_g = _apply_random_5d_gauge_transform_topo(U4q, VAq, VBq, tables2, N5, N, is_sp4, 0, 106250 + N + (50 if is_sp4 else 0))
        Qq0, stq0 = _project_periodic_or_quotient_zeromode(U4q, VAq, VBq, bh_q, tables2, N5, N, is_sp4, 0, z_ref=0)
        Qqg, _ = _project_periodic_or_quotient_zeromode(U4q_g, VAq_g, VBq_g, bh_q, tables2, N5, N, is_sp4, 0, z_ref=0)
        quot_gauge_err = abs(exp103b.a4_mean_hex_plaq_sun(Qq0, tables2, N) - exp103b.a4_mean_hex_plaq_sun(Qqg, tables2, N))

        ok_g = bool(
            gauge_plaq_err < 1e-13 and zm_gauge_err < 1e-13 and zref_err < 1e-13
            and wind_gauge_err < 1e-13 and quot_gauge_err < 1e-13
            and st0["branch_failures"] == 0 and stq0["branch_failures"] == 0
            and flow_diff < 1e-4 and uerr < 1e-12
        )
        g2_ok = g2_ok and ok_g
        g2_details[gname] = {
            "periodic_plaq_and_seam_gauge_err": gauge_plaq_err,
            "periodic_zm_gauge_err": zm_gauge_err,
            "periodic_zref_invariance_err": zref_err,
            "periodic_winding_holonomy_gauge_err": wind_gauge_err,
            "periodic_spanning_tree_cut_diff_diag": cut_diff,
            "quotient_site_link_zm_gauge_err": quot_gauge_err,
            "rk3_flow_4_vs_8_diff": flow_diff,
            "rk3_unitarity_err": uerr,
            "pass": ok_g,
        }

    # G3: All 14 reflection spectral cases (M=10..16: Site-Site, Link-Link for even M; Site-Link, Link-Site for odd M),
    # living weighted zero modes, actual Kv[N5-1] periodic check, and decoupling limiting control!
    max_spec_err = 0.0
    max_zm_err = 0.0
    spec_cases = []
    for M in range(10, 17):
        if M % 2 == 0:
            n = M // 2
            for topo_nm, expected_heavy in [("site_site", n), ("link_link", n - 1)]:
                sp = topology_spec(topo_nm, M)
                D, ev, v0 = build_weighted_quotient_D(np.ones(sp["N_q"]), np.ones(sp["n_vert"]), sp["orbit_w"], 1.0, False)
                ref = np.array([0.0] + [4.0 * math.sin(math.pi * k / M) ** 2 for k in range(1, expected_heavy + 1)])
                err = float(np.max(np.abs(ev - ref)))
                zm_err = float(np.linalg.norm(D @ v0))
                max_spec_err = max(max_spec_err, err); max_zm_err = max(max_zm_err, zm_err)
                spec_cases.append({"M": M, "kind": topo_nm, "n_sites": sp["N_q"], "n_heavy": len(ev) - 1, "spec_err": err, "zm_err": zm_err})
        else:
            n = (M - 1) // 2
            sp = topology_spec("site_link", M)
            ref = np.array([0.0] + [4.0 * math.sin(math.pi * k / M) ** 2 for k in range(1, n + 1)])
            for kind_nm, w_vec in [("site_link", sp["orbit_w"]), ("link_site", sp["orbit_w"][::-1])]:
                D, ev, v0 = build_weighted_quotient_D(np.ones(sp["N_q"]), np.ones(sp["n_vert"]), w_vec, 1.0, False)
                err = float(np.max(np.abs(ev - ref)))
                zm_err = float(np.linalg.norm(D @ v0))
                max_spec_err = max(max_spec_err, err); max_zm_err = max(max_zm_err, zm_err)
                spec_cases.append({"M": M, "kind": kind_nm, "n_sites": sp["N_q"], "n_heavy": len(ev) - 1, "spec_err": err, "zm_err": zm_err})
    # Verify periodic mass matrix ACTUALLY uses Kv[N5-1] (not Kv[0]!) on asymmetric Kv=[1, 2, 3, 4, 5]
    Kh_a = np.array([1.5, 2.0, 2.2, 2.0, 1.8])
    Kv_a = np.array([1.0, 2.0, 3.0, 4.0, 5.0])
    D_pa, ev_pa, v0_pa = build_weighted_quotient_D(Kh_a, Kv_a, np.ones(5), 10.0, True)
    seam_entry_expected = -10.0 * 5.0 / math.sqrt(1.5 * 1.8)
    periodic_seam_kv_err = abs(float(D_pa[0, 4]) - seam_entry_expected)
    periodic_asym_zm_err = float(np.linalg.norm(D_pa @ v0_pa))
    # Decoupling limit control (rvh = 0 -> all eigenvalues identically 0)
    _, ev_dec, _ = build_weighted_quotient_D(Kh_a, Kv_a[:4], np.array([0.5, 1.0, 1.0, 1.0, 1.0]), 0.0, False)
    decoupling_err = float(np.max(np.abs(ev_dec)))

    seed_disjoint = verify_global_seed_disjointness()
    g1_ok = bool(sidecars_ok and bool(mod106_sha) and parity_fixtures_ok and seed_disjoint["disjoint_pass"])
    g3_ok = bool(len(spec_cases) == 14 and max_spec_err < 1e-13 and max_zm_err < 1e-14 and periodic_seam_kv_err < 1e-14 and periodic_asym_zm_err < 1e-14 and decoupling_err == 0.0)
    elapsed = time.perf_counter() - t0
    print(f"[A0] done in {elapsed:.1f}s | G1={g1_ok} G2={g2_ok} G3={g3_ok} | seeds={seed_disjoint['unique_epoch_field_seeds']}/{seed_disjoint['total_epoch_field_seeds']} (coll={seed_disjoint['n_collisions']}) 14-case max_spec_err={max_spec_err:.2e}", flush=True)
    return {
        "elapsed_s": elapsed,
        "G1_pass": g1_ok, "G2_pass": g2_ok, "G3_pass": g3_ok,
        "mod106_lean_sha256": mod106_sha,
        "predecessor_sidecars_verified": sidecars_ok,
        "predecessor_digests": pred_digests,
        "global_seed_disjointness": seed_disjoint,
        "parity_exact_fraction_fixtures": {
            "pass": parity_fixtures_ok, "k2_min_dist": str(k2_min_d), "Delta": str(Delta_q),
            "k1_sol": [l_1w, r_1w], "k1_err_S": str(err_S_1w), "k1_err_D": str(err_D_1w),
            "frozen_delta0_invariance": frozen_inv_ok, "orb_odd_sol": [ML_q, MR_q],
        },
        "gauge_seam_zm_flow_checks": g2_details,
        "reflection_spectral_cases_14": spec_cases,
        "max_reflection_spectral_err": max_spec_err,
        "max_weighted_zm_err": max_zm_err,
        "periodic_actual_Kv_last_seam_err": periodic_seam_kv_err,
        "periodic_asym_zm_err": periodic_asym_zm_err,
        "decoupling_limit_err": decoupling_err,
    }


# ==============================================================================
# PART A1 — REAL 5D LIVING & UNIFORM-FROZEN L=3 SIMULATIONS (PERIODIC & ORBIFOLD)
# ==============================================================================

def _run_5d_topo_slab(
    clr: exp100b.MultiGroupCLRSolver, sp4_clr: exp104b.Sp4CLRSolver,
    L: int, family: str, topo: str, param: int, xi_geom: float,
    mode: str, cold_start: bool, stage_id: int, job_id: int, n_epochs: int,
    s4_shift: float, tables_L: dict | None = None,
    init_Kh: np.ndarray | None = None, init_Kv: np.ndarray | None = None,
    do_zm_l4: bool = False,
) -> dict[str, Any]:
    """Unified genuine 5D gauge-invariant living/frozen runner for Periodic S^1, Site-Site, Site-Link
    (trivial gauge twist P = +1 geometric quotient with Irges-Knechtli horizontal fixed-site weights
    w = 1/2 and odd-cover Site-Link extension with open link-cut end r = 6).
    Applies orbit weights w_s consistently across action (beta_hex[s] = w_s*scale*Kh[s]),
    bare coupling (C_G * sum w_s Kh[s]), lifted alignment c_s, weighted quotient Hessian, and L=4 zero-mode projection.
    """
    sp = topology_spec(topo, param)
    N_q = sp["N_q"]; n_vert = sp["n_vert"]; periodic_5d = sp["periodic_5d"]
    orbit_w = sp["orbit_w"]; fix0, fixN = sp["fixed_site_ends"]
    V = L ** 4
    is_sp4 = (family == "Sp4")
    two_field = (family == "Chiral_d4")
    N = 4 if (family in ("SU4", "Sp4")) else 2
    C_A, C_F = (4.0, 15.0 / 8.0) if family == "SU4" else ((3.0, 1.25) if is_sp4 else (2.0, 0.75))
    scale_b = 0.5 if two_field else 1.0
    msz = 2 * N * N
    rvh = RVH_ISO_A4 * (xi_geom ** 2)
    K_cut = 0.08
    eta_dt = 2.0

    def _R(k: float) -> float:
        if is_sp4:
            return sp4_clr.R_fast(k)
        return clr.R_fast("SU(4)" if family == "SU4" else "SU(2)", k)

    K_r7 = sp4_clr.K_r7 if is_sp4 else clr.K_r7["SU(4)" if family == "SU4" else "SU(2)"]
    Kh = np.full(N_q, K_r7, dtype=np.float64) if init_Kh is None else np.array(init_Kh, dtype=np.float64)
    Kv = np.full(n_vert, K_r7, dtype=np.float64) if init_Kv is None else np.array(init_Kv, dtype=np.float64)

    U4_A = np.zeros(N_q * V * 5 * msz, dtype=np.float64)
    VA_A = np.zeros(n_vert * V * msz, dtype=np.float64)
    VB_A = np.zeros(n_vert * V * msz, dtype=np.float64)
    if two_field:
        U4_B = np.zeros(N_q * V * 5 * msz, dtype=np.float64)
        VA_B = np.zeros(n_vert * V * msz, dtype=np.float64)
        VB_B = np.zeros(n_vert * V * msz, dtype=np.float64)

    # Exact-matched sweep schedule: L=3 uses n_therm_0=32 -> 1,178 HB sweeps (matching inherited 105A Open 2-Wall!),
    # L=4 uses n_therm_0=28 -> 918 HB sweeps (matching 103B/104B/105B cold runs!).
    init_mode_0 = 0 if cold_start else 1
    n_therm_0 = 32 if L == 3 else 28
    hist_Kmin, hist_ia, hist_Ph = [], [], []
    p0_tail, pf_tail, wind_tail, cut_diff_tail = [], [], [], []
    min_sv_all = 1e9; bfail_all = 0; total_hb = 0

    for ep in range(n_epochs):
        bh = np.array([(orbit_w[s] * scale_b * Kh[s]) if Kh[s] > K_cut else 0.0 for s in range(N_q)], dtype=np.float64)
        bv = np.array([
            (scale_b * rvh * Kv[v]) if (Kh[v] > K_cut and Kh[(v + 1) % N_q] > K_cut and Kv[v] > K_cut) else 0.0
            for v in range(n_vert)
        ], dtype=np.float64)
        imode = init_mode_0 if ep == 0 else 2
        nth = n_therm_0 if ep == 0 else 6
        total_hb += nth + 10
        seed_f0 = make_disjoint_seed(stage_id, job_id, 0, ep)

        if is_sp4:
            P4, P5 = _c99_step_sp4_topo(L, N_q, periodic_5d, bh, bv, nth, 10, (1 if ep == 0 else 0), seed_f0, imode, U4_A, VA_A, VB_A)
        else:
            P4_A, P5_A = _c99_step_sun_topo(L, N_q, periodic_5d, N, bh, bv, nth, 10, (1 if ep == 0 else 0), seed_f0, imode, U4_A, VA_A, VB_A)
            if two_field:
                seed_f1 = make_disjoint_seed(stage_id, job_id, 1, ep)
                P4_B, P5_B = _c99_step_sun_topo(L, N_q, periodic_5d, N, bh, bv, nth, 10, (1 if ep == 0 else 0), seed_f1, imode, U4_B, VA_B, VB_B)
                P4 = 0.5 * (P4_A + P4_B); P5 = 0.5 * (P5_A + P5_B)
            else:
                P4, P5 = P4_A, P5_A

        if do_zm_l4 and tables_L is not None and ep >= n_epochs - 16 and float(np.sum(bh)) > 1e-12:
            Q_A, stA = _project_periodic_or_quotient_zeromode(U4_A, VA_A, VB_A, bh, tables_L, N_q, N, is_sp4, periodic_5d, z_ref=0, s_cut=(N_q - 1))
            p0A = exp103b.a4_mean_hex_plaq_sun(Q_A, tables_L, N)
            if is_sp4:
                pfA, _, _ = exp104b.a4_wilson_flow_rk3_sp4(Q_A, tables_L, dt=0.01, n_steps=4)
            else:
                pfA, _, _ = exp103b.a4_wilson_flow_rk3_sun(Q_A, tables_L, N, dt=0.01, n_steps=4)
            min_sv_all = min(min_sv_all, float(stA["min_sv_or_qnorm"]))
            bfail_all += int(stA["branch_failures"])
            if periodic_5d:
                wind_tail.append(float(stA["winding_holonomy_mean"]))
                Q_alt, _ = _project_periodic_or_quotient_zeromode(U4_A, VA_A, VB_A, bh, tables_L, N_q, N, is_sp4, 1, z_ref=0, s_cut=(N_q // 2))
                cut_diff_tail.append(abs(p0A - exp103b.a4_mean_hex_plaq_sun(Q_alt, tables_L, N)))
            if two_field:
                Q_B, stB = _project_periodic_or_quotient_zeromode(U4_B, VA_B, VB_B, bh, tables_L, N_q, N, False, periodic_5d, z_ref=0, s_cut=(N_q - 1))
                p0B = exp103b.a4_mean_hex_plaq_sun(Q_B, tables_L, N)
                pfB, _, _ = exp103b.a4_wilson_flow_rk3_sun(Q_B, tables_L, N, dt=0.01, n_steps=4)
                min_sv_all = min(min_sv_all, float(stB["min_sv_or_qnorm"]))
                bfail_all += int(stB["branch_failures"])
                p0_tail.append(0.5 * (p0A + p0B)); pf_tail.append(0.5 * (pfA + pfB))
            else:
                p0_tail.append(p0A); pf_tail.append(pfA)

        # Respect exact physical symmetry (symmetric topologies only: periodic or site_site; NEVER symmetrize site_link!)
        if topo == "periodic":
            P4s = np.full(N_q, float(np.mean(P4)), dtype=np.float64)
            P5s = np.full(n_vert, float(np.mean(P5)), dtype=np.float64)
        elif topo == "site_site":
            P4s = 0.5 * (P4 + P4[::-1]); P5s = 0.5 * (P5 + P5[::-1])
        else:
            P4s = P4.copy(); P5s = P5.copy()

        hist_Ph.append(float(np.mean(P4s)))
        hist_Kmin.append(float(np.min(Kh)))
        hist_ia.append(float(CG_A4_D4 * np.sum(orbit_w * Kh)))

        if mode == "living":
            alive_h = Kh > K_cut
            alive_v = np.array([bool(alive_h[v] and alive_h[(v + 1) % N_q] and Kv[v] > K_cut) for v in range(n_vert)])
            dt = eta_dt / 32.0
            Kh_next = np.zeros(N_q, dtype=np.float64)
            for s in range(N_q):
                if not alive_h[s]:
                    continue
                if periodic_5d:
                    vm = (s - 1 + N_q) % N_q; vp = s
                    av_m = bool(alive_v[vm]); av_p = bool(alive_v[vp])
                    r_eff = 5.0 + (1.0 if av_m else 0.0) + (1.0 if av_p else 0.0)
                    num, den = 12.0 * max(0.0, float(P4s[s])), 12.0
                    if av_m: num += max(0.0, float(P5s[vm])); den += 1.0
                    if av_p: num += max(0.0, float(P5s[vp])); den += 1.0
                else:
                    # Quotient (site_site or site_link):
                    # Fixed-point site (w=1/2) has TWO identified vertical neighbors on the cover -> 2*P5_adj, r_eff=7!
                    # Link-cut/open end (w=1) has ONE fluctuating vertical neighbor -> 1*P5_adj, r_eff=6!
                    has_dn = (s > 0 and alive_v[s - 1])
                    has_up = (s < n_vert and alive_v[s])
                    if s == 0 and fix0:
                        r_eff = 5.0 + (2.0 if has_up else 0.0)
                        num = 12.0 * max(0.0, float(P4s[0])) + (2.0 * max(0.0, float(P5s[0])) if has_up else 0.0)
                        den = 12.0 + (2.0 if has_up else 0.0)
                    elif s == N_q - 1 and fixN:
                        r_eff = 5.0 + (2.0 if has_dn else 0.0)
                        num = 12.0 * max(0.0, float(P4s[s])) + (2.0 * max(0.0, float(P5s[s - 1])) if has_dn else 0.0)
                        den = 12.0 + (2.0 if has_dn else 0.0)
                    else:
                        r_eff = 5.0 + (1.0 if has_dn else 0.0) + (1.0 if has_up else 0.0)
                        num, den = 12.0 * max(0.0, float(P4s[s])), 12.0
                        if has_dn: num += max(0.0, float(P5s[s - 1])); den += 1.0
                        if has_up: num += max(0.0, float(P5s[s])); den += 1.0
                c_s = num / den; k = float(Kh[s])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_s * _R(k) - 2.0 * k / r_eff))
                Kh_next[s] = k if k > K_cut else 0.0

            Kv_next = np.zeros(n_vert, dtype=np.float64)
            for v in range(n_vert):
                sp_idx = (v + 1) % N_q
                if not (Kh_next[v] > K_cut and Kh_next[sp_idx] > K_cut and Kv[v] > K_cut):
                    continue
                if periodic_5d:
                    r_v = 7.0
                else:
                    # Endpoint coordination of link v connecting v and v+1
                    r_lo = 7.0 if (v > 0 or fix0) else 6.0
                    r_hi = 7.0 if (sp_idx < N_q - 1 or fixN) else 6.0
                    r_v = 0.5 * (r_lo + r_hi)
                c_v = max(0.0, float(P5s[v])); k = float(Kv[v])
                for _ in range(32):
                    k = max(0.0, k + dt * (c_v * _R(k) - 2.0 * k / r_v))
                Kv_next[v] = k if k > K_cut else 0.0
            Kh, Kv = Kh_next, Kv_next

    alive_all = bool(np.all(Kh > K_cut) and np.all(Kv > K_cut))
    slope_kmin = exp100b.ols_slope(hist_Kmin[-16:])
    slope_ia = exp100b.ols_slope(hist_ia[-16:])
    stationary = bool(alive_all and abs(slope_kmin) <= 0.004 and abs(slope_ia) <= 0.12)
    A_bare_tail = float(np.mean(hist_ia[-16:]))
    A_bare_fin = float(CG_A4_D4 * np.sum(orbit_w * Kh))

    # Exact weighted quotient/periodic 1-loop heavy strip matching on ACTUAL simulated profile
    if alive_all:
        D_q, ev_q, v0_q = build_weighted_quotient_D(Kh, Kv, orbit_w, rvh, bool(periodic_5d))
        T_heavy = float(exp103a._eval_heavy_magnetic_strip_sun(ev_q[1:], C_A=C_A, C_F=C_F, L1_list=(16, 24, 32), M34=10, M12=20)["T_total"])
        A_MSbar_M1 = float(A_bare_tail + s4_shift + T_heavy)
        zm_res = float(np.linalg.norm(D_q @ v0_q))
    else:
        T_heavy = float("nan"); A_MSbar_M1 = float("nan"); zm_res = float("nan")

    rec: dict[str, Any] = {
        "L": L, "family": family, "topo": topo, "param": param, "N_q": N_q, "N_eff": sp["N_eff"],
        "xi_geom": xi_geom, "uv_cutoff_safe": bool(xi_geom <= sp["N_eff"]),
        "mode": mode, "cold_start": cold_start, "n_epochs": n_epochs, "total_hb_sweeps": total_hb,
        "stationarity_status": "stationary_alive" if (mode != "living" or stationary) else ("alive_drifting" if alive_all else "collapsed"),
        "all_bonds_alive": alive_all,
        "K_h_profile": [float(x) for x in Kh],
        "K_v_profile": [float(x) for x in Kv],
        "orbit_w": [float(x) for x in orbit_w],
        "A_bare_last16_mean": A_bare_tail,
        "A_bare_final": A_bare_fin,
        "T_heavy_1loop": (T_heavy if math.isfinite(T_heavy) else None),
        "A_MSbar_M1": (A_MSbar_M1 if math.isfinite(A_MSbar_M1) else None),
        "weighted_zm_err": (zm_res if math.isfinite(zm_res) else None),
        "slope_Kmin_last16": float(slope_kmin),
        "slope_ia_last16": float(slope_ia),
    }
    if do_zm_l4:
        p0_arr = np.array(p0_tail, dtype=np.float64); pf_arr = np.array(pf_tail, dtype=np.float64)
        p0_m, p0_se = exp102b._jackknife_mean_se(p0_arr, n_blocks=8)
        pf_m, pf_se = exp102b._jackknife_mean_se(pf_arr, n_blocks=8)
        rec["zeromode"] = {
            "P0_mean": p0_m, "P0_se": p0_se, "P0_flow_mean": pf_m, "P0_flow_se": pf_se,
            "min_sv_or_qnorm": min_sv_all, "branch_failures": bfail_all,
            "P0_samples": p0_arr.tolist(), "P0_flow_samples": pf_arr.tolist(),
        }
        if periodic_5d:
            rec["periodic_diagnostics"] = {
                "winding_holonomy_mean": float(np.mean(wind_tail)),
                "winding_holonomy_std": float(np.std(wind_tail, ddof=1)) if len(wind_tail) > 1 else 0.0,
                "spanning_tree_cut_diff_mean": float(np.mean(cut_diff_tail)),
                "spanning_tree_cut_diff_max": float(np.max(cut_diff_tail)),
            }
    return rec


def run_part_a1_L3_topologies(
    clr: exp100b.MultiGroupCLRSolver, sp4_clr: exp104b.Sp4CLRSolver, s4_map: dict[str, float]
) -> dict[str, Any]:
    t0 = time.perf_counter()
    fam_s4 = {"SU4": float(s4_map["SU(4)"]), "Chiral_d4": float(s4_map["SU(2)"]), "Sp4": float(s4_map["Sp(4)"])}
    jobs = _build_a1_job_specs()

    print(f"[A1] running {len(jobs)} equalized 72-epoch (1,178 HB) L=3 topology simulations on {MAX_WORKERS} workers ...", flush=True)
    runs: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [
            (j[1], ex.submit(_run_5d_topo_slab, clr, sp4_clr, 3, j[2], j[3], j[4], j[5], j[6], j[7], 1, j[0], 72, fam_s4[j[2]]))
            for j in jobs
        ]
        for tag, fut in futs:
            runs[tag] = fut.result()

    sweeps_set = {r["total_hb_sweeps"] for r in runs.values()}
    all_sweeps_match = (sweeps_set == {1178})
    stat_counts = {}
    for r in runs.values():
        stat_counts[r["stationarity_status"]] = stat_counts.get(r["stationarity_status"], 0) + 1

    # Explicitly measure living vs uniform-frozen bare wall deficit on Site-Link (1 open-like end s=N_q-1) vs Site-Site (0 open ends)
    # Collapsed anchors explicitly record None (never conflated with 0.0!)
    wall_deficit_diag = {}
    for fam in ("SU4", "Chiral_d4", "Sp4"):
        for xi in (5, 6):
            r_liv_13 = runs[f"L3_{fam}_site_link_M13_xi{xi}_Liv_Cold"]
            r_frz_13 = runs[f"L3_{fam}_site_link_M13_xi{xi}_Frz_Cold"]
            r_liv_12 = runs[f"L3_{fam}_site_site_M12_xi{xi}_Liv_Cold"]
            r_liv_14 = runs[f"L3_{fam}_site_site_M14_xi{xi}_Liv_Cold"]
            kh_l = r_liv_13["K_h_profile"]; kh_f = r_frz_13["K_h_profile"]
            liv_alive = bool(r_liv_13["all_bonds_alive"])
            delta_wall_liv_bare = (CG_A4_D4 * (kh_l[len(kh_l) // 2] - kh_l[-1])) if liv_alive else None
            delta_wall_frz_bare = CG_A4_D4 * (kh_f[len(kh_f) // 2] - kh_f[-1])
            wall_deficit_diag[f"{fam}_xi{xi}"] = {
                "liv_site_link_M13_status": r_liv_13["stationarity_status"],
                "liv_site_link_M13_Kh_mid": (kh_l[len(kh_l) // 2] if liv_alive else None),
                "liv_site_link_M13_Kh_open_end": (kh_l[-1] if liv_alive else None),
                "liv_site_link_M13_Kh_fixed_site": (kh_l[0] if liv_alive else None),
                "liv_open_end_bare_deficit": delta_wall_liv_bare,
                "frz_open_end_bare_deficit": delta_wall_frz_bare,
                "liv_M12_M13_M14_A_MSbar": [r_liv_12["A_MSbar_M1"], r_liv_13["A_MSbar_M1"], r_liv_14["A_MSbar_M1"]],
            }

    elapsed = time.perf_counter() - t0
    print(f"[A1] done in {elapsed:.1f}s | {len(runs)} runs | sweeps={sorted(sweeps_set)} match_105A={all_sweeps_match} | status={stat_counts}", flush=True)
    return {
        "elapsed_s": elapsed,
        "n_runs": len(runs),
        "total_hb_sweeps_L3": 1178,
        "all_sweeps_exact_matched": all_sweeps_match,
        "stationarity_counts": stat_counts,
        "living_vs_frozen_wall_deficit_diagnostic": wall_deficit_diag,
        "runs": runs,
    }


# ==============================================================================
# PART A2 — NATIVE L=4 (V=256) PERIODIC S^1 & DIRECT QUOTIENT CALIBRATION (G5)
# ==============================================================================

def _invert_on_locked_ladder_schema(
    obs_samps: np.ndarray, ladder: list[dict], a_key: str, mean_key: str, se_key: str, n_boot: int, seed: int
) -> dict[str, Any]:
    """Invert 5D L=4 zero-mode samples on locked 103B (A_4D_lat) or 104B (A_lat) ladder strictly inside range."""
    xs = np.array([float(r[a_key]) for r in ladder], dtype=np.float64)
    ys = np.array([float(r[mean_key]) for r in ladder], dtype=np.float64)
    yses = np.array([float(r[se_key]) for r in ladder], dtype=np.float64)
    y_obs = float(np.mean(obs_samps))
    strictly_interior = bool(ys[0] < y_obs < ys[-1])
    if not strictly_interior:
        return {
            "obs_mean": y_obs, "ladder_min": float(ys[0]), "ladder_max": float(ys[-1]),
            "strictly_interior": False, "A_eq_4D_lat": None,
            "se_slab_block_boot_conditional": None, "se_with_ladder_bracket_quad": None, "n_boot_valid": 0,
        }
    a_pt = float(np.interp(y_obs, ys, xs))
    idx_hi = int(np.searchsorted(ys, y_obs))
    idx_lo = max(0, idx_hi - 1); idx_hi = min(len(ys) - 1, idx_lo + 1)
    slope = (xs[idx_hi] - xs[idx_lo]) / (ys[idx_hi] - ys[idx_lo])
    w_hi = (y_obs - ys[idx_lo]) / (ys[idx_hi] - ys[idx_lo]); w_lo = 1.0 - w_hi
    se_lad = abs(slope) * math.hypot(w_lo * yses[idx_lo], w_hi * yses[idx_hi])

    rng = np.random.default_rng(seed)
    m = len(obs_samps); blen = 2; n_blks = m // blen
    boots = []
    for _ in range(n_boot):
        starts = rng.integers(0, m, size=n_blks)
        idx = np.concatenate([(s + np.arange(blen)) % m for s in starts])
        yb = float(np.mean(obs_samps[idx]))
        if ys[0] <= yb <= ys[-1]:
            boots.append(float(np.interp(yb, ys, xs)))
    se_slab = float(np.std(boots, ddof=1)) if len(boots) >= 2 else float("nan")
    se_quad = math.hypot(se_slab, se_lad) if math.isfinite(se_slab) else float("nan")
    return {
        "obs_mean": y_obs, "ladder_min": float(ys[0]), "ladder_max": float(ys[-1]),
        "strictly_interior": True, "A_eq_4D_lat": a_pt,
        "se_slab_block_boot_conditional": se_slab,
        "se_ladder_bracket_propagated": float(se_lad),
        "se_with_ladder_bracket_quad": float(se_quad),
        "n_boot_valid": len(boots),
    }


def run_part_a2_native_L4(
    clr: exp100b.MultiGroupCLRSolver, sp4_clr: exp104b.Sp4CLRSolver,
    d103b: dict, d104b: dict, s4_map: dict[str, float],
) -> dict[str, Any]:
    t0 = time.perf_counter()
    tables4 = exp102b._build_a4_index_tables(4)
    fam_s4 = {"SU4": float(s4_map["SU(4)"]), "Chiral_d4": float(s4_map["SU(2)"]), "Sp4": float(s4_map["Sp(4)"])}

    b1_103 = d103b["parts"]["b1_cross_group_L4_openslab_calibration"]
    lad_su2 = b1_103["su2_4d_L4_ladder_cold"]
    lad_su4 = b1_103["su4_4d_L4_ladder_cold"]
    lad_sp4 = d104b["parts"]["b1_native_sp4_L4_calibration_and_thickness"]["sp4_4d_L4_ladder_cold"]

    l4_specs = _build_a2_job_specs()
    print(f"[A2] running {len(l4_specs)} native L=4 (V=256) periodic & quotient runs on {MAX_WORKERS} workers ...", flush=True)
    runs: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs = [
            (sp[1], ex.submit(_run_5d_topo_slab, clr, sp4_clr, 4, sp[2], sp[3], sp[4], sp[5], sp[6], sp[7], 2, sp[0], 56, fam_s4[sp[2]], tables4, None, None, True))
            for sp in l4_specs
        ]
        for tag, fut in futs:
            runs[tag] = fut.result()

    all_liv_interior_flow = True
    all_bfail_zero = True
    for idx, (tag, rec) in enumerate(runs.items()):
        fam = rec["family"]
        lad = lad_su4 if fam == "SU4" else (lad_sp4 if fam == "Sp4" else lad_su2)
        akey = "A_lat" if fam == "Sp4" else "A_4D_lat"
        s4_v = fam_s4[fam]
        zm = rec["zeromode"]
        all_bfail_zero = all_bfail_zero and (zm["branch_failures"] == 0)
        inv_p0 = _invert_on_locked_ladder_schema(np.array(zm["P0_samples"]), lad, akey, "P0_mean", "P0_se", 1000, 1069001 + idx)
        inv_pf = _invert_on_locked_ladder_schema(np.array(zm["P0_flow_samples"]), lad, akey, "P0_flow_mean", "P0_flow_se", 1000, 1069101 + idx)
        if rec["mode"] == "living" and (not inv_pf["strictly_interior"]):
            all_liv_interior_flow = False
        rec["nonpert_calibration"] = {
            "ladder_schema_key": akey,
            "from_P0": inv_p0,
            "from_P0_flow": inv_pf,
            "A_MSbar_P0": (inv_p0["A_eq_4D_lat"] + s4_v) if inv_p0["strictly_interior"] else None,
            "A_MSbar_flow": (inv_pf["A_eq_4D_lat"] + s4_v) if inv_pf["strictly_interior"] else None,
        }
        zm.pop("P0_samples", None); zm.pop("P0_flow_samples", None)
        print(
            f"  [L4 {tag}] status={rec['stationarity_status']} A_bare={rec['A_bare_last16_mean']:.2f} "
            f"M1={rec['A_MSbar_M1']:.2f} NP_flow={rec['nonpert_calibration']['A_MSbar_flow']} interior={inv_pf['strictly_interior']}",
            flush=True,
        )

    elapsed = time.perf_counter() - t0
    print(f"[A2] done in {elapsed:.1f}s | all_liv_interior_flow={all_liv_interior_flow} bfail_zero={all_bfail_zero}", flush=True)
    return {
        "elapsed_s": elapsed,
        "n_runs": len(runs),
        "all_living_runs_strictly_interior_flow": all_liv_interior_flow,
        "all_polar_branch_failures_zero": all_bfail_zero,
        "runs": runs,
    }


# ==============================================================================
# FAST COMPILED C99 2-LOOP PATI-SALAM BATCH EVALUATOR (VALIDATED VS DOP853!)
# ==============================================================================

_RG_C_SRC = r"""
#include <math.h>
#include <stdint.h>

static void rge_rhs(const double *y, const double *b, const double *B, const double *mask, double *dy) {
    const double c1 = 1.0 / (16.0 * M_PI * M_PI);
    const double c2 = c1 * c1;
    double y2[4];
    for (int i = 0; i < 4; ++i) y2[i] = y[i] * y[i];
    for (int i = 0; i < 4; ++i) {
        if (mask[i] == 0.0) { dy[i] = 0.0; continue; }
        double s2 = 0.0;
        for (int j = 0; j < 4; ++j) s2 += B[i * 4 + j] * y2[j];
        dy[i] = y[i] * y2[i] * (c1 * b[i] + c2 * s2);
    }
}

static void rk4_step(double *y, double h, const double *b, const double *B, const double *mask) {
    double k1[4], k2[4], k3[4], k4[4], yt[4];
    rge_rhs(y, b, B, mask, k1);
    for (int i = 0; i < 4; ++i) yt[i] = y[i] + 0.5 * h * k1[i];
    rge_rhs(yt, b, B, mask, k2);
    for (int i = 0; i < 4; ++i) yt[i] = y[i] + 0.5 * h * k2[i];
    rge_rhs(yt, b, B, mask, k3);
    for (int i = 0; i < 4; ++i) yt[i] = y[i] + h * k3[i];
    rge_rhs(yt, b, B, mask, k4);
    for (int i = 0; i < 4; ++i) y[i] += (h / 6.0) * (k1[i] + 2.0 * k2[i] + 2.0 * k3[i] + k4[i]);
}

static inline double max3(double a, double b, double c) {
    double m = a > b ? a : b;
    return m > c ? m : c;
}

/* Status codes: 0=valid, 1=non_positive_uv, 2=visible_pole_stage1, 3=hc_confined_above_MPS,
                 4=visible_pole_stage2, 5=hc_no_confinement, 6=visible_pole_stage3 */
int eval_ps_2loop_batch(
    int n_rows,
    const double *A4_arr, const double *AL_arr, const double *AR_arr, const double *Ah_arr,
    const int *mod_arr, const double *tbr_arr,
    const double *b_chiR, const double *B_chiR,
    const double *b_LR,   const double *B_LR,
    const double *b_ir,   const double *B_ir,
    const double *b_sm,   const double *B_sm,
    int *status_out, double *A1_out, double *A2_out, double *A3_out, double *thc_out
) {
    const double ghc_ir = sqrt(4.0 * M_PI);
    const double g_pole = 4.0 * sqrt(M_PI);
    const double m_all[4] = {1.0, 1.0, 1.0, 1.0};
    const double m_sm[4]  = {1.0, 1.0, 1.0, 0.0};

    for (int idx = 0; idx < n_rows; ++idx) {
        double A4 = A4_arr[idx], AL = AL_arr[idx], AR = AR_arr[idx], Ah = Ah_arr[idx];
        double t_br = tbr_arr[idx];
        const double *b_uv = (mod_arr[idx] == 0) ? b_chiR : b_LR;
        const double *B_uv = (mod_arr[idx] == 0) ? B_chiR : B_LR;

        if (!(A4 > 0.0 && AL > 0.0 && AR > 0.0 && Ah > 0.0)) {
            status_out[idx] = 1; continue;
        }
        double y[4] = {
            sqrt(4.0 * M_PI / A4), sqrt(4.0 * M_PI / AL),
            sqrt(4.0 * M_PI / AR), sqrt(4.0 * M_PI / Ah)
        };
        if (y[3] >= ghc_ir) { status_out[idx] = 3; continue; }
        if (max3(y[0], y[1], y[2]) >= g_pole) { status_out[idx] = 2; continue; }

        /* Stage 1: 0 -> -t_br */
        if (t_br > 0.0) {
            int n1 = (int)ceil(t_br / 0.02);
            if (n1 < 10) n1 = 10;
            double h1 = -t_br / (double)n1;
            int fail1 = 0;
            for (int s = 0; s < n1; ++s) {
                rk4_step(y, h1, b_uv, B_uv, m_all);
                if (!isfinite(y[0]) || !isfinite(y[1]) || !isfinite(y[2]) || !isfinite(y[3]) || max3(y[0], y[1], y[2]) >= g_pole) {
                    fail1 = 2; break;
                }
                if (y[3] >= ghc_ir) { fail1 = 3; break; }
            }
            if (fail1) { status_out[idx] = fail1; continue; }
        }

        /* Pati-Salam -> SM+4EW matching */
        double A4_m = 4.0 * M_PI / (y[0] * y[0]);
        double AL_m = 4.0 * M_PI / (y[1] * y[1]);
        double AR_m = 4.0 * M_PI / (y[2] * y[2]);
        double A1_m = 0.6 * AR_m + 0.4 * A4_m;
        double y2[4] = {
            sqrt(4.0 * M_PI / A1_m), sqrt(4.0 * M_PI / AL_m),
            sqrt(4.0 * M_PI / A4_m), y[3]
        };

        /* Stage 2: -t_br -> -90.0 until y[3] == ghc_ir */
        double t = -t_br;
        double h2 = -0.025;
        int confined = 0, pole2 = 0;
        while (t > -90.0) {
            double step = (t + h2 < -90.0) ? (-90.0 - t) : h2;
            double y_prev[4] = {y2[0], y2[1], y2[2], y2[3]};
            rk4_step(y2, step, b_ir, B_ir, m_all);
            if (!isfinite(y2[0]) || !isfinite(y2[1]) || !isfinite(y2[2]) || !isfinite(y2[3]) || max3(y2[0], y2[1], y2[2]) >= g_pole) {
                /* Check if hc crossed BEFORE pole inside this step via fine sub-stepping */
                double yf[4] = {y_prev[0], y_prev[1], y_prev[2], y_prev[3]};
                double hf = step / 40.0;
                for (int q = 0; q < 40; ++q) {
                    double yp[4] = {yf[0], yf[1], yf[2], yf[3]};
                    rk4_step(yf, hf, b_ir, B_ir, m_all);
                    if (!isfinite(yf[0]) || !isfinite(yf[1]) || !isfinite(yf[2]) || max3(yf[0], yf[1], yf[2]) >= g_pole) {
                        pole2 = 1; break;
                    }
                    if (yf[3] >= ghc_ir) {
                        /* Refine exact crossing by bisection */
                        double lo = 0.0, hi = hf;
                        for (int it = 0; it < 30; ++it) {
                            double mid = 0.5 * (lo + hi);
                            double ym[4] = {yp[0], yp[1], yp[2], yp[3]};
                            rk4_step(ym, mid, b_ir, B_ir, m_all);
                            if (ym[3] >= ghc_ir) hi = mid; else lo = mid;
                        }
                        double hstar = 0.5 * (lo + hi);
                        for (int k = 0; k < 4; ++k) y2[k] = yp[k];
                        rk4_step(y2, hstar, b_ir, B_ir, m_all);
                        t += q * hf + hstar;
                        confined = 1;
                        break;
                    }
                }
                if (!confined) pole2 = 1;
                break;
            }
            if (y2[3] >= ghc_ir) {
                /* Exact bisection inside [0, step] */
                double lo = 0.0, hi = step;
                for (int it = 0; it < 34; ++it) {
                    double mid = 0.5 * (lo + hi);
                    double ym[4] = {y_prev[0], y_prev[1], y_prev[2], y_prev[3]};
                    rk4_step(ym, mid, b_ir, B_ir, m_all);
                    if (ym[3] >= ghc_ir) hi = mid; else lo = mid;
                }
                double hstar = 0.5 * (lo + hi);
                for (int k = 0; k < 4; ++k) y2[k] = y_prev[k];
                rk4_step(y2, hstar, b_ir, B_ir, m_all);
                if (max3(y2[0], y2[1], y2[2]) >= g_pole) { pole2 = 1; break; }
                t += hstar;
                confined = 1;
                break;
            }
            t += step;
        }
        if (pole2) { status_out[idx] = 4; continue; }
        if (!confined) { status_out[idx] = 5; continue; }
        double t_hc = -t;

        /* Stage 3: -t_hc -> -(t_hc + 4.0) */
        double y3[4] = {y2[0], y2[1], y2[2], 0.0};
        int n3 = 160;
        double h3 = -4.0 / (double)n3;
        int pole3 = 0;
        for (int s = 0; s < n3; ++s) {
            rk4_step(y3, h3, b_sm, B_sm, m_sm);
            if (!isfinite(y3[0]) || !isfinite(y3[1]) || !isfinite(y3[2]) || max3(y3[0], y3[1], y3[2]) >= g_pole) {
                pole3 = 1; break;
            }
        }
        if (pole3) { status_out[idx] = 6; continue; }
        status_out[idx] = 0;
        A1_out[idx] = 4.0 * M_PI / (y3[0] * y3[0]);
        A2_out[idx] = 4.0 * M_PI / (y3[1] * y3[1]);
        A3_out[idx] = 4.0 * M_PI / (y3[2] * y3[2]);
        thc_out[idx] = t_hc;
    }
    return 0;
}
"""

_RG_C_LIB = None


def _get_rg_c_lib():
    global _RG_C_LIB
    if _RG_C_LIB is not None:
        return _RG_C_LIB
    tmp = tempfile.mkdtemp(prefix="exp106a_rg_")
    c_path = Path(tmp) / "rg_batch.c"
    so_path = Path(tmp) / "rg_batch.so"
    c_path.write_text(_RG_C_SRC)
    subprocess.check_call(["cc", "-O3", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)])
    lib = ctypes.CDLL(str(so_path))
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    lib.eval_ps_2loop_batch.argtypes = [
        ctypes.c_int, dp, dp, dp, dp, ip, dp,
        dp, dp, dp, dp, dp, dp, dp, dp,
        ip, dp, dp, dp, dp,
    ]
    lib.eval_ps_2loop_batch.restype = ctypes.c_int
    _RG_C_LIB = lib
    return lib


STATUS_MAP = {
    0: "valid", 1: "non_positive_uv", 2: "visible_pole_stage1",
    3: "hc_confined_above_MPS", 4: "visible_pole_stage2",
    5: "hc_no_confinement", 6: "visible_pole_stage3",
}


def _build_rg_betas(d103a: dict) -> dict[str, np.ndarray]:
    _f = lambda x: float(Fraction(str(x)))
    a1_103 = d103a["parts"]["a1_direct_ps_vacuum_hessian_and_betas"]["exact_rational_betas"]
    b_chiR = np.ascontiguousarray([_f(x) for x in a1_103["PS_chiR"]["b"]], dtype=np.float64)
    B_chiR = np.ascontiguousarray([[_f(x) for x in r] for r in a1_103["PS_chiR"]["B"]], dtype=np.float64)
    b_LR   = np.ascontiguousarray([_f(x) for x in a1_103["PS_chiL_chiR"]["b"]], dtype=np.float64)
    B_LR   = np.ascontiguousarray([[_f(x) for x in r] for r in a1_103["PS_chiL_chiR"]["B"]], dtype=np.float64)
    b100 = exp100b.build_ps_and_flipped_betas(exp100a)
    b_ir, B_ir = np.ascontiguousarray(b100["ps_ir"][0], dtype=np.float64), np.ascontiguousarray(b100["ps_ir"][1], dtype=np.float64)
    b_sm, B_sm = np.ascontiguousarray(b100["sm"][0], dtype=np.float64), np.ascontiguousarray(b100["sm"][1], dtype=np.float64)
    return {"b_chiR": b_chiR, "B_chiR": B_chiR, "b_LR": b_LR, "B_LR": B_LR, "b_ir": b_ir, "B_ir": B_ir, "b_sm": b_sm, "B_sm": B_sm}


def _eval_batch_clean_c99(
    betas: dict[str, np.ndarray],
    A4: np.ndarray, AL: np.ndarray, AR: np.ndarray, Ah: np.ndarray,
    mod_idx: np.ndarray, t_br: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Strictly zero-PDG-contact batch 2-loop Pati-Salam integration via compiled C99."""
    lib = _get_rg_c_lib()
    n = len(A4)
    A4c = np.ascontiguousarray(A4, dtype=np.float64)
    ALc = np.ascontiguousarray(AL, dtype=np.float64)
    ARc = np.ascontiguousarray(AR, dtype=np.float64)
    Ahc = np.ascontiguousarray(Ah, dtype=np.float64)
    mc  = np.ascontiguousarray(mod_idx, dtype=np.int32)
    tc  = np.ascontiguousarray(t_br, dtype=np.float64)
    st  = np.zeros(n, dtype=np.int32)
    a1  = np.zeros(n, dtype=np.float64)
    a2  = np.zeros(n, dtype=np.float64)
    a3  = np.zeros(n, dtype=np.float64)
    thc = np.zeros(n, dtype=np.float64)
    dp = ctypes.POINTER(ctypes.c_double); ip = ctypes.POINTER(ctypes.c_int)
    lib.eval_ps_2loop_batch(
        n, A4c.ctypes.data_as(dp), ALc.ctypes.data_as(dp), ARc.ctypes.data_as(dp), Ahc.ctypes.data_as(dp),
        mc.ctypes.data_as(ip), tc.ctypes.data_as(dp),
        betas["b_chiR"].ctypes.data_as(dp), betas["B_chiR"].ctypes.data_as(dp),
        betas["b_LR"].ctypes.data_as(dp),   betas["B_LR"].ctypes.data_as(dp),
        betas["b_ir"].ctypes.data_as(dp),   betas["B_ir"].ctypes.data_as(dp),
        betas["b_sm"].ctypes.data_as(dp),   betas["B_sm"].ctypes.data_as(dp),
        st.ctypes.data_as(ip), a1.ctypes.data_as(dp), a2.ctypes.data_as(dp), a3.ctypes.data_as(dp), thc.ctypes.data_as(dp),
    )
    return st, a1, a2, a3, thc


def _score_vectorized_pdg(
    st: np.ndarray, a1: np.ndarray, a2: np.ndarray, a3: np.ndarray, ext: dict[str, Any]
) -> dict[str, np.ndarray]:
    """Exact vectorized downstream PDG 2024 scoring (identical algebra to exp099a.scheme_consistent_matching)."""
    valid = (st == 0)
    s2_out = np.full(len(st), np.nan, dtype=np.float64)
    as_out = np.full(len(st), np.nan, dtype=np.float64)
    a0_out = np.full(len(st), np.nan, dtype=np.float64)
    z_max  = np.full(len(st), np.inf, dtype=np.float64)
    n_pass = np.zeros(len(st), dtype=np.int32)

    if np.any(valid):
        x1 = a1[valid]; x2 = a2[valid]; x3 = a3[valid]
        A6 = (5.0 / 3.0) * x1 + x2
        s2_nd = x2 / A6
        ln_mt_p = math.log(ext["m_t_pole_over_MZ"])
        ln_mt_m = math.log(ext["m_t_msbar_over_MZ"])
        inv_as5 = x3 - (1.0 / (3.0 * math.pi)) * ln_mt_p
        as5 = np.where(inv_as5 > 0.0, 1.0 / np.where(inv_as5 > 0.0, inv_as5, 1.0), np.nan)
        ds2 = -(1.0 / (A6 * math.pi)) * (1.0 / 3.0 - (8.0 / 9.0) * s2_nd) * ln_mt_m
        s2_5 = s2_nd + ds2
        L_e = -2.0 * math.log(ext["m_e_over_MZ"])
        L_mu = -2.0 * math.log(ext["m_mu_over_MZ"])
        L_tau = -2.0 * math.log(ext["m_tau_over_MZ"])
        L_t = -2.0 * ln_mt_p
        L_W = -np.log(np.maximum(1.0 - s2_nd, 1e-6))
        d_lep1 = (1.0 / (3.0 * math.pi)) * (L_e + L_mu + L_tau)
        d_lep2 = (1.0 / (4.0 * (math.pi ** 2) * A6)) * ((L_e + L_mu + L_tau) + 3.0 * 3.75)
        d_top1 = (4.0 / (9.0 * math.pi)) * L_t
        d_W = -(7.0 / (4.0 * math.pi)) * L_W - 1.0 / (6.0 * math.pi)
        d_q5 = (5.0 / (9.0 * math.pi)) * (11.0 / 3.0)
        a0_5 = (A6 + d_top1 + d_lep1 + d_lep2 + d_q5 + d_W) / (1.0 - ext["delta_alpha_had5_MZ"])

        zs2 = np.abs(s2_5 - ext["sin2_thetaW_MSbar_MZ_5f"]) / ext["sin2_thetaW_tol_theory"]
        zas = np.abs(as5  - ext["alpha_s_MZ_5f"]) / ext["alpha_s_tol_theory"]
        za0 = np.abs(a0_5 - ext["inv_alpha_OS_0"]) / ext["inv_alpha_0_tol_theory"]
        zm  = np.maximum(np.maximum(zs2, zas), za0)
        np_i = (zs2 <= 1.0).astype(np.int32) + (zas <= 1.0).astype(np.int32) + (za0 <= 1.0).astype(np.int32)

        s2_out[valid] = s2_5; as_out[valid] = as5; a0_out[valid] = a0_5
        z_max[valid] = zm; n_pass[valid] = np_i

    return {"s2": s2_out, "as": as_out, "a0": a0_out, "z_max": z_max, "n_pass": n_pass}


# ==============================================================================
# PART A3 — BLIND ZERO-LEAKAGE COURTS & B=999 PHASE-SHIFTED LOOK-ELSEWHERE NULL
# ==============================================================================

def _active_index_normalized_step(
    A_map: dict[int, float | None],
    param_to_neff: dict[int, float],
    xi_val: float,
    use_elig: bool,
    unit_index_step: int,
    fallback: float,
) -> tuple[float, str]:
    """Compute the exact index-normalized average single-step coupling spacing strictly inside
    the active opportunity subset (`elig` or `all`), using surviving anchors only:
        step = (A_last - A_first) / ((k_last - k_first) / unit_index_step).
    This equals the index-gap-weighted average of consecutive single-step slopes, so it is
    simultaneously invariant to collapsed intermediate anchors AND immune to bimodal even-odd
    sawtooth median flips when a single even->odd dip turns slightly negative.
    """
    active_keys = [k for k in sorted(A_map.keys()) if (not use_elig or param_to_neff[k] >= xi_val)]
    pts = [(k, float(A_map[k])) for k in active_keys if (A_map[k] is not None and math.isfinite(float(A_map[k])))]
    if len(pts) >= 2:
        k_span = (pts[-1][0] - pts[0][0]) / float(unit_index_step)
        if k_span > 0.0:
            mean_step = (pts[-1][1] - pts[0][1]) / k_span
            if mean_step > 0.0 and math.isfinite(mean_step):
                return float(mean_step), "active_index_normalized_span_mean"
    return float(fallback), "fallback_insufficient_surviving_anchors"


def _to_float_or_nan(v: float | None) -> float:
    return float("nan") if v is None else float(v)


def _extract_anchor(rec: dict, a_key: str, stationary_only: bool) -> tuple[float | None, str]:
    st = str(rec["stationarity_status"])
    raw_a = rec.get(a_key)
    if st == "stationary_alive" and raw_a is not None and math.isfinite(float(raw_a)):
        return float(raw_a), st
    if (not stationary_only) and st == "alive_drifting" and raw_a is not None and math.isfinite(float(raw_a)):
        return float(raw_a), st
    return None, st


def _get_topo_maps_from_runs(
    r_a1: dict, r105_anc: dict, topo_name: str, xi_i: int, liv: bool, stationary_only: bool = True
) -> dict[str, Any]:
    """Uniform anchor extraction across ALL 4 topologies preserving the full prespecified
    parameter grid (never silently dropping collapsed or drifting anchors from denominators!).
    Under primary `stationary_only=True`, only `stationary_alive` anchors enter finite RG;
    `collapsed` and `alive_drifting` anchors map to `None` with explicit failure statuses.
    """
    msuf = "Liv" if liv else "Frz"
    A4_m: dict[int, float | None] = {}; S4_m: dict[int, str] = {}
    A2_m: dict[int, float | None] = {}; S2_m: dict[int, str] = {}
    Ah_m: dict[int, float | None] = {}; Sh_m: dict[int, str] = {}
    if topo_name == "open_2wall":
        keys = (6, 7, 8, 9)
        p2n = {N5: float(N5) for N5 in keys}
        unit_step = 1
        for N5 in keys:
            A4_m[N5], S4_m[N5] = _extract_anchor(r105_anc[f"SU4_xi{xi_i}_N{N5}_Cold"], "A_MSbar_matched", stationary_only)
            A2_m[N5], S2_m[N5] = _extract_anchor(r105_anc[f"Chiral_xi{xi_i}_N{N5}_Cold"], "A_MSbar_matched", stationary_only)
            Ah_m[N5], Sh_m[N5] = _extract_anchor(r105_anc[f"Sp4_xi{xi_i}_N{N5}_Cold"], "A_MSbar_matched", stationary_only)
    elif topo_name == "periodic_S1":
        keys = (5, 6, 7, 8)
        p2n = {N5: float(N5) for N5 in keys}
        unit_step = 1
        for N5 in keys:
            A4_m[N5], S4_m[N5] = _extract_anchor(r_a1[f"L3_SU4_per_N{N5}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
            A2_m[N5], S2_m[N5] = _extract_anchor(r_a1[f"L3_Chiral_d4_per_N{N5}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
            Ah_m[N5], Sh_m[N5] = _extract_anchor(r_a1[f"L3_Sp4_per_N{N5}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
    elif topo_name == "one_wall_site_link":
        keys = (11, 13, 15)
        p2n = {M: 0.5 * M for M in keys}
        unit_step = 2
        for M in keys:
            A4_m[M], S4_m[M] = _extract_anchor(r_a1[f"L3_SU4_site_link_M{M}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
            A2_m[M], S2_m[M] = _extract_anchor(r_a1[f"L3_Chiral_d4_site_link_M{M}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
            Ah_m[M], Sh_m[M] = _extract_anchor(r_a1[f"L3_Sp4_site_link_M{M}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
    elif topo_name == "orbifold_S1_Z2":
        keys = tuple(range(10, 17))
        p2n = {M: 0.5 * M for M in keys}
        unit_step = 1
        for M in keys:
            tstr = "site_site" if (M % 2 == 0) else "site_link"
            A4_m[M], S4_m[M] = _extract_anchor(r_a1[f"L3_SU4_{tstr}_M{M}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
            A2_m[M], S2_m[M] = _extract_anchor(r_a1[f"L3_Chiral_d4_{tstr}_M{M}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
            Ah_m[M], Sh_m[M] = _extract_anchor(r_a1[f"L3_Sp4_{tstr}_M{M}_xi{xi_i}_{msuf}_Cold"], "A_MSbar_M1", stationary_only)
    else:
        raise ValueError(topo_name)
    has_drifting = any(
        s == "alive_drifting"
        for sm in (S4_m, S2_m, Sh_m)
        for s in sm.values()
    )
    return {
        "A4_map": A4_m, "A2_map": A2_m, "Ah_map": Ah_m,
        "S4_map": S4_m, "S2_map": S2_m, "Sh_map": Sh_m,
        "param_to_neff": p2n, "unit_index_step": unit_step,
        "xi_val": float(xi_i), "stationary_only": stationary_only,
        "has_any_alive_drifting_anchor": has_drifting,
    }


def _build_unique_grid_arrays(
    tmap: dict[str, Any],
    fallback_steps: tuple[float, float, float] = (3.5, 3.6, 3.5),
) -> dict[str, Any]:
    """Build exact unique physical opportunity arrays (merging identical t_break=0 models while
    preserving both weak orientations (pL, pR), collapsed and drifting anchors as explicit
    unsuccessful opportunities, and explicit xi <= N_eff cutoff flags)."""
    A4_map = tmap["A4_map"]; A2_map = tmap["A2_map"]; Ah_map = tmap["Ah_map"]
    S4_map = tmap["S4_map"]; S2_map = tmap["S2_map"]; Sh_map = tmap["Sh_map"]
    param_to_neff = tmap["param_to_neff"]; xi_val = float(tmap["xi_val"])
    unit_step = int(tmap["unit_index_step"])

    p4s = sorted(A4_map.keys()); p2s = sorted(A2_map.keys()); phs = sorted(Ah_map.keys())
    A4_l, AL_l, AR_l, Ah_l, mod_l, tbr_l, elig_l, afail_l, keys_l = [], [], [], [], [], [], [], [], []
    mt_specs = [(0, 0.0, "t0_merged"), (0, 2.0, "PS_chiR_t2"), (1, 2.0, "PS_chiL_chiR_t2")]
    for p4 in p4s:
        for pL in p2s:
            for pR in p2s:
                for ph in phs:
                    elig = bool(min(param_to_neff[p4], param_to_neff[pL], param_to_neff[pR], param_to_neff[ph]) >= xi_val)
                    avals = (A4_map[p4], A2_map[pL], A2_map[pR], Ah_map[ph])
                    sts = (S4_map[p4], S2_map[pL], S2_map[pR], Sh_map[ph])
                    if any(v is None for v in avals):
                        if any(s == "collapsed" for s in sts):
                            afail = 1  # anchor_collapsed
                        elif any(s == "alive_drifting" for s in sts):
                            afail = 2  # anchor_alive_drifting
                        else:
                            afail = 1
                    else:
                        afail = 0
                    a4v, aLv, aRv, ahv = _to_float_or_nan(avals[0]), _to_float_or_nan(avals[1]), _to_float_or_nan(avals[2]), _to_float_or_nan(avals[3])
                    for mi, tb, ml in mt_specs:
                        A4_l.append(a4v); AL_l.append(aLv); AR_l.append(aRv); Ah_l.append(ahv)
                        mod_l.append(mi); tbr_l.append(tb); elig_l.append(elig); afail_l.append(afail)
                        keys_l.append((p4, pL, pR, ph, ml))
    step_e4, src_e4 = _active_index_normalized_step(A4_map, param_to_neff, xi_val, True,  unit_step, fallback_steps[0])
    step_e2, src_e2 = _active_index_normalized_step(A2_map, param_to_neff, xi_val, True,  unit_step, fallback_steps[1])
    step_eh, src_eh = _active_index_normalized_step(Ah_map, param_to_neff, xi_val, True,  unit_step, fallback_steps[2])
    step_a4, src_a4 = _active_index_normalized_step(A4_map, param_to_neff, xi_val, False, unit_step, fallback_steps[0])
    step_a2, src_a2 = _active_index_normalized_step(A2_map, param_to_neff, xi_val, False, unit_step, fallback_steps[1])
    step_ah, src_ah = _active_index_normalized_step(Ah_map, param_to_neff, xi_val, False, unit_step, fallback_steps[2])
    return {
        "A4": np.array(A4_l, dtype=np.float64), "AL": np.array(AL_l, dtype=np.float64),
        "AR": np.array(AR_l, dtype=np.float64), "Ah": np.array(Ah_l, dtype=np.float64),
        "mod": np.array(mod_l, dtype=np.int32), "tbr": np.array(tbr_l, dtype=np.float64),
        "elig": np.array(elig_l, dtype=bool), "anchor_fail": np.array(afail_l, dtype=np.int32),
        "keys": keys_l,
        "stationary_only": bool(tmap["stationary_only"]),
        "unit_index_step": unit_step,
        "steps_elig": (step_e4, step_e2, step_eh),
        "step_sources_elig": (src_e4, src_e2, src_eh),
        "steps_all": (step_a4, step_a2, step_ah),
        "step_sources_all": (src_a4, src_a2, src_ah),
    }


def _tally_failure_reasons(st: np.ndarray, anchor_fail: np.ndarray, mask: np.ndarray | None = None) -> dict[str, int]:
    s = st if mask is None else st[mask]
    af = anchor_fail if mask is None else anchor_fail[mask]
    fail_reasons: dict[str, int] = {}
    for code in np.unique(s):
        ci = int(code)
        if ci == 0:
            continue
        if ci == 1:
            m1 = (s == 1)
            n_col = int(np.sum(m1 & (af == 1)))
            n_drf = int(np.sum(m1 & (af == 2)))
            n_pos = int(np.sum(m1 & (af == 0)))
            if n_col > 0:
                fail_reasons["anchor_collapsed"] = n_col
            if n_drf > 0:
                fail_reasons["anchor_alive_drifting"] = n_drf
            if n_pos > 0:
                fail_reasons["non_positive_uv"] = n_pos
        else:
            fail_reasons[STATUS_MAP[ci]] = int(np.sum(s == ci))
    return fail_reasons


def _summarize_court_eval(grid: dict, st: np.ndarray, sc: dict, betas: dict, ext: dict, verify_dop853: bool = False) -> dict[str, Any]:
    """Summarize both eligible-only (primary!) and all-grid (diagnostic) unique physical counts,
    optionally cross-verifying ALL passing & near-boundary rows (z_max <= 1.25) with exact SciPy DOP853!"""
    elig = grid["elig"]
    afail = grid["anchor_fail"]
    n_opp_all = len(st)
    n_opp_elig = int(np.sum(elig))
    valid_all = (st == 0)
    valid_elig = valid_all & elig

    # Exact DOP853 verification of boundary/passing rows so C99 RK4 introduces ZERO misclassifications!
    dop_rechecked = 0
    dop_mismatch = 0
    mr = {k: ext[k] for k in ("m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ", "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ")}
    n_pass_eff = sc["n_pass"].copy()
    z_max_eff = sc["z_max"].copy()
    s2_eff = sc["s2"].copy(); as_eff = sc["as"].copy(); a0_eff = sc["a0"].copy()
    if verify_dop853:
        cand_idx = np.where(sc["z_max"] <= 1.25)[0]
        for idx in cand_idx:
            dop_rechecked += 1
            bu, Bu = (betas["b_chiR"], betas["B_chiR"]) if grid["mod"][idx] == 0 else (betas["b_LR"], betas["B_LR"])
            rg = exp103a._run_patisalam_2loop_clean(
                bu, Bu, betas["b_ir"], betas["B_ir"], betas["b_sm"], betas["B_sm"],
                float(grid["A4"][idx]), float(grid["AL"][idx]), float(grid["AR"][idx]), float(grid["Ah"][idx]),
                float(grid["tbr"][idx]), 4.0,
            )
            if not rg["valid"]:
                if st[idx] == 0: dop_mismatch += 1
                n_pass_eff[idx] = 0; z_max_eff[idx] = float("inf")
                continue
            m = exp099a.scheme_consistent_matching(rg["A_IR_6f_clean"], mr, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"])
            s2v, asv, a0v = float(m["s2_5f_PDG_Eq10p27"]), float(m["alpha_s_5f_top_decoupled"]), float(m["alpha_OS_inv_0_measured_had5_arm"])
            zs2 = abs(s2v - ext["sin2_thetaW_MSbar_MZ_5f"]) / ext["sin2_thetaW_tol_theory"]
            zas = abs(asv - ext["alpha_s_MZ_5f"]) / ext["alpha_s_tol_theory"]
            za0 = abs(a0v - ext["inv_alpha_OS_0"]) / ext["inv_alpha_0_tol_theory"]
            np_d = int(zs2 <= 1.0) + int(zas <= 1.0) + int(za0 <= 1.0)
            if np_d != int(sc["n_pass"][idx]):
                dop_mismatch += 1
            n_pass_eff[idx] = np_d; z_max_eff[idx] = max(zs2, zas, za0)
            s2_eff[idx] = s2v; as_eff[idx] = asv; a0_eff[idx] = a0v

    tri_elig = int(np.sum((n_pass_eff == 3) & elig))
    two_elig = int(np.sum((n_pass_eff == 2) & elig))
    tri_all  = int(np.sum(n_pass_eff == 3))
    two_all  = int(np.sum(n_pass_eff == 2))
    n_val_elig = int(np.sum(valid_elig))
    n_val_all  = int(np.sum(valid_all))

    fail_reasons_all = _tally_failure_reasons(st, afail, None)
    fail_reasons_elig = _tally_failure_reasons(st, afail, elig)

    tri_rows = []
    for idx in np.where(n_pass_eff == 3)[0]:
        p4, pL, pR, ph, ml = grid["keys"][idx]
        tri_rows.append({
            "params_4_L_R_h": [p4, pL, pR, ph], "model_tbreak": ml,
            "cutoff_eligible": bool(elig[idx]),
            "A_uv": [float(grid["A4"][idx]), float(grid["AL"][idx]), float(grid["AR"][idx]), float(grid["Ah"][idx])],
            "sin2_thetaW_5f": float(s2_eff[idx]), "alpha_s_5f": float(as_eff[idx]), "inv_alpha_OS_0": float(a0_eff[idx]),
            "z_max": float(z_max_eff[idx]),
        })

    min_ze = float(np.min(z_max_eff[elig])) if n_opp_elig > 0 else float("inf")
    min_za = float(np.min(z_max_eff))
    return {
        "anchor_policy": "stationary_only" if grid["stationary_only"] else "including_alive_drifting",
        "physical_matching_resolved": bool(n_val_elig > 0),
        "n_unique_opportunities_all": n_opp_all,
        "n_unique_opportunities_eligible": n_opp_elig,
        "n_valid_all": n_val_all, "n_valid_eligible": n_val_elig,
        "triple_hits_eligible": tri_elig, "two_hits_eligible": two_elig,
        "triple_hits_all": tri_all, "two_hits_all": two_all,
        "T_rate_eligible": (tri_elig / n_opp_elig) if n_opp_elig > 0 else 0.0,
        "T_rate_valid_eligible": (tri_elig / n_val_elig) if n_val_elig > 0 else 0.0,
        "T_rate_all": (tri_all / n_opp_all) if n_opp_all > 0 else 0.0,
        "min_z_max_eligible": (min_ze if math.isfinite(min_ze) else None),
        "min_z_max_all": (min_za if math.isfinite(min_za) else None),
        "rg_failure_reasons": fail_reasons_all,
        "rg_failure_reasons_eligible": fail_reasons_elig,
        "dop853_boundary_rechecked": dop_rechecked,
        "dop853_class_mismatches": dop_mismatch,
        "triple_hit_rows": tri_rows,
    }


def run_part_a3_courts_and_look_elsewhere(
    d103a: dict, d105a: dict, a1: dict, a2: dict
) -> dict[str, Any]:
    t0 = time.perf_counter()
    betas = _build_rg_betas(d103a)
    ext = dict(exp101a.PDG2024_EXTERNAL_BUNDLE)
    mr = {k: ext[k] for k in ("m_e_over_MZ", "m_mu_over_MZ", "m_tau_over_MZ", "m_c_over_MZ", "m_b_over_MZ", "m_t_pole_over_MZ", "m_t_msbar_over_MZ")}

    # 1. Validate batched C99 2-loop RK4 solver against SciPy DOP853 across 160 diverse test points!
    rng_v = np.random.default_rng(106777)
    n_val_t = 160
    t_A4 = rng_v.uniform(28.0, 55.0, n_val_t)
    t_AL = rng_v.uniform(28.0, 55.0, n_val_t)
    t_AR = rng_v.uniform(28.0, 55.0, n_val_t)
    t_Ah = rng_v.uniform(26.0, 52.0, n_val_t)
    t_mod = rng_v.integers(0, 2, n_val_t, dtype=np.int32)
    t_tbr = np.where(rng_v.random(n_val_t) < 0.3, 0.0, 2.0)
    st_c, a1_c, a2_c, a3_c, _ = _eval_batch_clean_c99(betas, t_A4, t_AL, t_AR, t_Ah, t_mod, t_tbr)
    sc_c = _score_vectorized_pdg(st_c, a1_c, a2_c, a3_c, ext)
    max_s2_err = 0.0; max_as_err = 0.0; max_a0_err = 0.0; status_exact = 0
    for i in range(n_val_t):
        bu, Bu = (betas["b_chiR"], betas["B_chiR"]) if t_mod[i] == 0 else (betas["b_LR"], betas["B_LR"])
        rg = exp103a._run_patisalam_2loop_clean(bu, Bu, betas["b_ir"], betas["B_ir"], betas["b_sm"], betas["B_sm"],
                                                float(t_A4[i]), float(t_AL[i]), float(t_AR[i]), float(t_Ah[i]), float(t_tbr[i]), 4.0)
        c_valid = (st_c[i] == 0)
        if c_valid == bool(rg["valid"]):
            status_exact += 1
        if c_valid and rg["valid"]:
            m = exp099a.scheme_consistent_matching(rg["A_IR_6f_clean"], mr, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"])
            max_s2_err = max(max_s2_err, abs(sc_c["s2"][i] - float(m["s2_5f_PDG_Eq10p27"])))
            max_as_err = max(max_as_err, abs(sc_c["as"][i] - float(m["alpha_s_5f_top_decoupled"])))
            max_a0_err = max(max_a0_err, abs(sc_c["a0"][i] - float(m["alpha_OS_inv_0_measured_had5_arm"])))
    c99_rg_valid_ok = bool(status_exact == n_val_t and max_s2_err < 1e-7 and max_as_err < 1e-7 and max_a0_err < 1e-5)
    print(f"[A3] C99 vs DOP853 validation ({n_val_t} pts): status={status_exact}/{n_val_t} max_err(s2={max_s2_err:.2e}, as={max_as_err:.2e}, a0={max_a0_err:.2e})", flush=True)

    # 2. Extract calibrated A_MSbar anchor maps uniformly across ALL 4 topologies x {xi=5, xi=6} x {Living, Uniform-Frozen}
    r_a1 = a1["runs"]
    a2_105 = d105a["parts"]["a2_thin_chiral_living_slabs_and_matching" if "a2_thin_chiral_living_slabs_and_matching" in d105a["parts"] else "a2_thin_chiral_living_slabs_gaussian_energy_and_two_method"]
    r105_anc = a2_105["equalized_L3_living_72ep_anchors"]

    # 3. Live-memory zero-leakage byte-identical test on the full Orbifold S^1/Z_2 clean RG output!
    tmap_o6 = _get_topo_maps_from_runs(r_a1, r105_anc, "orbifold_S1_Z2", 6, True, stationary_only=True)
    grid_o6 = _build_unique_grid_arrays(tmap_o6)

    def _clean_cat_digest(g):
        s_o, a1_o, a2_o, a3_o, _ = _eval_batch_clean_c99(betas, g["A4"], g["AL"], g["AR"], g["Ah"], g["mod"], g["tbr"])
        h = hashlib.sha256()
        h.update(s_o.tobytes()); h.update(a1_o.tobytes()); h.update(a2_o.tobytes()); h.update(a3_o.tobytes())
        return h.hexdigest()

    d_orig = _clean_cat_digest(grid_o6)
    bmods = [m for m in list(sys.modules.values()) if m is not None and hasattr(m, "PDG2024_EXTERNAL_BUNDLE")]
    saved_b = [(m, getattr(m, "PDG2024_EXTERNAL_BUNDLE")) for m in bmods]
    try:
        for m, _ in saved_b: setattr(m, "PDG2024_EXTERNAL_BUNDLE", None)
        d_del = _clean_cat_digest(grid_o6)
        pert = {k: (v * 1.20 if isinstance(v, (int, float)) else v) for k, v in ext.items()}
        for m, _ in saved_b: setattr(m, "PDG2024_EXTERNAL_BUNDLE", pert)
        d_p20 = _clean_cat_digest(grid_o6)
    finally:
        for m, ob in saved_b: setattr(m, "PDG2024_EXTERNAL_BUNDLE", ob)
    zero_leak_ok = bool(d_orig == d_del == d_p20)

    # 4. Score all physical (phase = 0) courts under UNIFORM PRIMARY stationary_only=True policy
    #    PLUS segregated sensitivity courts for any court containing alive_drifting anchors!
    courts: dict[str, dict] = {}
    courts_drifting_sens: dict[str, dict] = {}
    grids_cache: dict[tuple[str, int, bool], dict] = {}
    for topo in ("open_2wall", "periodic_S1", "one_wall_site_link", "orbifold_S1_Z2"):
        for xi_i in (5, 6):
            for liv in (True, False):
                if topo == "open_2wall" and (not liv):
                    continue
                tmap = _get_topo_maps_from_runs(r_a1, r105_anc, topo, xi_i, liv, stationary_only=True)
                g = _build_unique_grid_arrays(tmap)
                grids_cache[(topo, xi_i, liv)] = g
                st_b, ia1_b, ia2_b, ia3_b, _ = _eval_batch_clean_c99(betas, g["A4"], g["AL"], g["AR"], g["Ah"], g["mod"], g["tbr"])
                sc = _score_vectorized_pdg(st_b, ia1_b, ia2_b, ia3_b, ext)
                key = f"{topo}_xi{xi_i}_{'Liv' if liv else 'Frz'}"
                courts[key] = _summarize_court_eval(g, st_b, sc, betas, ext, verify_dop853=True)
                print(
                    f"  [Court {key:28s}] elig={courts[key]['n_unique_opportunities_eligible']:4d} "
                    f"val={courts[key]['n_valid_eligible']:4d} tri_elig={courts[key]['triple_hits_eligible']:2d} "
                    f"(all={courts[key]['triple_hits_all']:2d}) min_z_elig={courts[key]['min_z_max_eligible']} "
                    f"(resolved={courts[key]['physical_matching_resolved']})",
                    flush=True,
                )
                if tmap["has_any_alive_drifting_anchor"]:
                    tmap_s = _get_topo_maps_from_runs(r_a1, r105_anc, topo, xi_i, liv, stationary_only=False)
                    g_s = _build_unique_grid_arrays(tmap_s)
                    st_s, ia1_s, ia2_s, ia3_s, _ = _eval_batch_clean_c99(betas, g_s["A4"], g_s["AL"], g_s["AR"], g_s["Ah"], g_s["mod"], g_s["tbr"])
                    sc_s = _score_vectorized_pdg(st_s, ia1_s, ia2_s, ia3_s, ext)
                    courts_drifting_sens[key] = _summarize_court_eval(g_s, st_s, sc_s, betas, ext, verify_dop853=True)

    # 5. Native L=4 non-perturbative single-point orbifold check at M=(13, 11, 14, 11) (Living Cold Flow vs Frozen)
    l4_orb_check = {}
    r_l4 = a2["runs"]
    for suf in ("Liv", "Frz"):
        c4 = r_l4[f"L4_SU4_site_link_M13_xi6_{suf}"]["nonpert_calibration"]["A_MSbar_flow"]
        cL = r_l4[f"L4_Chiral_site_link_M11_xi6_{suf}"]["nonpert_calibration"]["A_MSbar_flow"]
        cR = r_l4[f"L4_Chiral_site_site_M14_xi6_{suf}"]["nonpert_calibration"]["A_MSbar_flow"]
        ch = r_l4[f"L4_Sp4_site_link_M11_xi6_{suf}"]["nonpert_calibration"]["A_MSbar_flow"]
        if all(x is not None for x in (c4, cL, cR, ch)):
            sub_res = {}
            for mnm, bu, Bu in [("PS_chiR", betas["b_chiR"], betas["B_chiR"]), ("PS_chiL_chiR", betas["b_LR"], betas["B_LR"])]:
                rg = exp103a._run_patisalam_2loop_clean(bu, Bu, betas["b_ir"], betas["B_ir"], betas["b_sm"], betas["B_sm"], float(c4), float(cL), float(cR), float(ch), 2.0, 4.0)
                if rg["valid"]:
                    m = exp099a.scheme_consistent_matching(rg["A_IR_6f_clean"], mr, measured_delta_alpha_had5=ext["delta_alpha_had5_MZ"])
                    s2v, asv, a0v = float(m["s2_5f_PDG_Eq10p27"]), float(m["alpha_s_5f_top_decoupled"]), float(m["alpha_OS_inv_0_measured_had5_arm"])
                    zs2 = abs(s2v - ext["sin2_thetaW_MSbar_MZ_5f"]) / ext["sin2_thetaW_tol_theory"]
                    zas = abs(asv - ext["alpha_s_MZ_5f"]) / ext["alpha_s_tol_theory"]
                    za0 = abs(a0v - ext["inv_alpha_OS_0"]) / ext["inv_alpha_0_tol_theory"]
                    sub_res[mnm] = {"valid": True, "sin2_thetaW_5f": s2v, "alpha_s_5f": asv, "inv_alpha_OS_0": a0v, "z_max": max(zs2, zas, za0), "triple_pass": bool(max(zs2, zas, za0) <= 1.0)}
                else:
                    sub_res[mnm] = {"valid": False, "failure_reason": rg.get("failure_reason")}
            l4_orb_check[suf] = {"A_uv_L4_flow": [c4, cL, cR, ch], "cutoff_note": "M=(13,11,14,11) has N_eff=5.5 < xi=6.0 (diagnostic below inherited xi<=N_eff cutoff)", "models": sub_res}
        else:
            l4_orb_check[suf] = {"A_uv_L4_flow": [c4, cL, cR, ch], "all_strictly_interior": False}

    # 6. Directive #0 B=999 Common-Random-Draw Phase-Shifted Look-Elsewhere Nulls!
    #    Test BOTH 4-axis independent phase shifts AND shared weak-sector (phi_L == phi_R),
    #    at BOTH xi=5 (100% cutoff-eligible!) and xi=6 (eligible-only AND all-grid!), for BOTH Living & Frozen!
    B_NULL = 999
    rng_null = np.random.default_rng(1062026)
    # Draw common uniform fractions u in [-0.5, +0.5] of each active subset's own index-normalized
    # average single-step spacing (so shift = u * step in [-step/2, +step/2]).
    # Note: on living S^1/Z_2 orbifold ladders, the even-odd wall-deficit produces a nonuniform
    # alternating sawtooth (~1.4 even->odd vs ~6.0 odd->even), so this tiles a characteristic
    # single-step phase window around the physical origin rather than an exact uniform Voronoi cell.
    u4_ind = rng_null.uniform(-0.5, 0.5, size=(B_NULL, 4))
    u4_shw = u4_ind.copy()
    u4_shw[:, 2] = u4_shw[:, 1]  # phi_R == phi_L (shared weak-sector phase!)

    def _run_phase_null_for_grid(g: dict, u_draws: np.ndarray, use_elig: bool) -> dict[str, Any]:
        mask = g["elig"] if use_elig else np.ones(len(g["A4"]), dtype=bool)
        A4_0, AL_0, AR_0, Ah_0 = g["A4"][mask], g["AL"][mask], g["AR"][mask], g["Ah"][mask]
        mod_0, tbr_0 = g["mod"][mask], g["tbr"][mask]
        n_opp = len(A4_0)
        s4, s2, sh = g["steps_elig"] if use_elig else g["steps_all"]
        src4, src2, srch = g["step_sources_elig"] if use_elig else g["step_sources_all"]
        # Observed (phase = 0)
        st0, a10, a20, a30, _ = _eval_batch_clean_c99(betas, A4_0, AL_0, AR_0, Ah_0, mod_0, tbr_0)
        sc0 = _score_vectorized_pdg(st0, a10, a20, a30, ext)
        n_val_0 = int(np.sum(st0 == 0))
        T_obs = float(np.sum(sc0["n_pass"] == 3)) / n_opp
        hits_obs = int(np.sum(sc0["n_pass"] == 3))
        zmin_obs = float(np.min(sc0["z_max"]))

        T_draws = np.zeros(B_NULL, dtype=np.float64)
        hits_draws = np.zeros(B_NULL, dtype=np.int32)
        zmin_draws = np.zeros(B_NULL, dtype=np.float64)
        for b in range(B_NULL):
            d4 = u_draws[b, 0] * s4; dL = u_draws[b, 1] * s2; dR = u_draws[b, 2] * s2; dh = u_draws[b, 3] * sh
            stb, a1b, a2b, a3b, _ = _eval_batch_clean_c99(betas, A4_0 + d4, AL_0 + dL, AR_0 + dR, Ah_0 + dh, mod_0, tbr_0)
            scb = _score_vectorized_pdg(stb, a1b, a2b, a3b, ext)
            h_b = int(np.sum(scb["n_pass"] == 3))
            hits_draws[b] = h_b
            T_draws[b] = h_b / n_opp
            zmin_draws[b] = float(np.min(scb["z_max"]))

        # Record both hits AND min_z_max draws cleanly (finite guard for any all-collapsed draw)
        p_ge = float((1 + np.sum(T_draws >= T_obs - 1e-15)) / (B_NULL + 1))
        p_z_le = float((1 + np.sum(zmin_draws <= zmin_obs + 1e-15)) / (B_NULL + 1))
        fin_z = zmin_draws[np.isfinite(zmin_draws)]
        return {
            "n_opportunities": n_opp,
            "n_valid_obs": n_val_0,
            "physical_matching_resolved": bool(n_val_0 > 0),
            "B": B_NULL,
            "step_policy": "active_subset_index_normalized_span_mean_surviving_stationary_anchors",
            "used_steps_A4_A2_Ah": [float(s4), float(s2), float(sh)],
            "used_step_sources_A4_A2_Ah": [src4, src2, srch],
            "hits_obs": hits_obs,
            "T_obs": T_obs,
            "zmin_obs": zmin_obs if math.isfinite(zmin_obs) else None,
            "mean_hits_null": float(np.mean(hits_draws)),
            "mean_T_null": float(np.mean(T_draws)),
            "any_hit_prob_null": float(np.mean(hits_draws > 0)),
            "median_zmin_null": float(np.median(fin_z)) if len(fin_z) > 0 else None,
            "p_emp_T_ge_obs": p_ge,
            "p_emp_zmin_le_obs": p_z_le,
            "hits_draws_raw": hits_draws.tolist(),
            "zmin_draws_raw": [(float(z) if math.isfinite(float(z)) else None) for z in zmin_draws],
        }

    print(f"[A3] running B={B_NULL} paired phase-shifted look-elsewhere nulls (20 jobs on {MAX_WORKERS} threads) ...", flush=True)
    null_results: dict[str, dict] = {}
    null_specs = [
        ("orbifold_S1_Z2", 5, True,  True),  # Primary eligible S^1/Z_2 test (xi=5, ALL M=10..16 eligible!)
        ("orbifold_S1_Z2", 5, False, True),  # Uniform-Frozen counterpart
        ("orbifold_S1_Z2", 6, True,  True),  # xi=6 eligible-only (M=12..16)
        ("orbifold_S1_Z2", 6, False, True),
        ("orbifold_S1_Z2", 6, True,  False), # xi=6 all-grid diagnostic (includes M=10,11 below cutoff)
        ("orbifold_S1_Z2", 6, False, False),
        ("periodic_S1",    5, True,  True),
        ("periodic_S1",    5, False, True),
        ("one_wall_site_link", 5, True,  True),
        ("one_wall_site_link", 5, False, True),
    ]
    # Pre-compile C99 RG library serially before spawning 8 worker threads!
    _get_rg_c_lib()
    null_jobs = []
    for topo, xi_i, liv, use_e in null_specs:
        g = grids_cache[(topo, xi_i, liv)]
        lbl = f"{topo}_xi{xi_i}_{'Liv' if liv else 'Frz'}_{'elig' if use_e else 'all'}"
        null_results[lbl] = {}
        null_jobs.append((lbl, "indep_4axis", g, u4_ind, use_e))
        null_jobs.append((lbl, "shared_weak_phiL_eq_phiR", g, u4_shw, use_e))

    # Sort largest grids first so all 8 worker threads stay balanced with minimal tail straggling
    null_jobs.sort(key=lambda item: -(int(np.sum(item[2]["elig"])) if item[4] else len(item[2]["A4"])))
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as ex:
        futs_n = [(lbl, nk, ex.submit(_run_phase_null_for_grid, g, ud, ue)) for lbl, nk, g, ud, ue in null_jobs]
        for lbl, nk, fut in futs_n:
            null_results[lbl][nk] = fut.result()

    for topo, xi_i, liv, use_e in null_specs:
        lbl = f"{topo}_xi{xi_i}_{'Liv' if liv else 'Frz'}_{'elig' if use_e else 'all'}"
        r_ind = null_results[lbl]["indep_4axis"]
        r_shw = null_results[lbl]["shared_weak_phiL_eq_phiR"]
        print(
            f"  [Null {lbl:32s}] steps={[round(x,2) for x in r_ind['used_steps_A4_A2_Ah']]} "
            f"obs={r_ind['hits_obs']:2d} (T={r_ind['T_obs']:.5f}) | "
            f"4axis: mean={r_ind['mean_hits_null']:.2f}, P(any)={r_ind['any_hit_prob_null']:.3f}, p={r_ind['p_emp_T_ge_obs']:.4f} | "
            f"shWeak: mean={r_shw['mean_hits_null']:.2f}, P(any)={r_shw['any_hit_prob_null']:.3f}, p={r_shw['p_emp_T_ge_obs']:.4f}",
            flush=True,
        )

    # Paired Living-vs-Frozen phase contrast + Best-of-Topologies multiplicity check at xi=5 eligible!
    paired_contrasts = {}
    for base in ("orbifold_S1_Z2_xi5", "orbifold_S1_Z2_xi6", "periodic_S1_xi5", "one_wall_site_link_xi5"):
        suf_e = "elig"
        rl = null_results[f"{base}_Liv_{suf_e}"]; rf = null_results[f"{base}_Frz_{suf_e}"]
        paired_contrasts[base] = {}
        for nk in ("indep_4axis", "shared_weak_phiL_eq_phiR"):
            hl = np.array(rl[nk]["hits_draws_raw"], dtype=np.float64) / rl[nk]["n_opportunities"]
            hf = np.array(rf[nk]["hits_draws_raw"], dtype=np.float64) / rf[nk]["n_opportunities"]
            diff = hl - hf
            obs_diff = rl[nk]["T_obs"] - rf[nk]["T_obs"]
            paired_contrasts[base][nk] = {
                "living_physical_matching_resolved": bool(rl[nk]["physical_matching_resolved"]),
                "obs_T_liv_minus_frz": obs_diff,
                "null_mean_T_liv_minus_frz": float(np.mean(diff)),
                "frac_null_liv_gt_frz": float(np.mean(diff > 0.0)),
                "p_emp_diff_ge_obs": float((1 + np.sum(diff >= obs_diff - 1e-15)) / (B_NULL + 1)),
            }

    # Best-of-topologies multiplicity check across {periodic_S1, one_wall_site_link, orbifold_S1_Z2} at xi=5 eligible (Living)
    top3_keys = ["periodic_S1_xi5_Liv_elig", "one_wall_site_link_xi5_Liv_elig", "orbifold_S1_Z2_xi5_Liv_elig"]
    best_of_topos = {}
    for nk in ("indep_4axis", "shared_weak_phiL_eq_phiR"):
        obs_max_T = max(null_results[k][nk]["T_obs"] for k in top3_keys)
        null_max_T = np.maximum.reduce([
            np.array(null_results[k][nk]["hits_draws_raw"], dtype=np.float64) / null_results[k][nk]["n_opportunities"]
            for k in top3_keys
        ])
        best_of_topos[nk] = {
            "obs_max_T_across_3_topos": obs_max_T,
            "null_mean_max_T": float(np.mean(null_max_T)),
            "null_any_hit_prob_across_3_topos": float(np.mean(null_max_T > 0.0)),
            "p_emp_best_of_3": float((1 + np.sum(null_max_T >= obs_max_T - 1e-15)) / (B_NULL + 1)),
        }

    elapsed = time.perf_counter() - t0
    return {
        "elapsed_s": elapsed,
        "primary_anchor_policy": "uniform_stationary_only_with_full_prespecified_denominators",
        "c99_vs_dop853_validation": {
            "n_test_pts": n_val_t, "status_exact_matches": status_exact,
            "max_s2_err": max_s2_err, "max_as_err": max_as_err, "max_a0_err": max_a0_err,
            "pass": c99_rg_valid_ok,
        },
        "zero_leakage_live_memory_certificate": {
            "byte_identical": zero_leak_ok,
            "sha256_orig": d_orig, "sha256_del": d_del, "sha256_p20": d_p20,
        },
        "courts_all_topologies": courts,
        "courts_including_drifting_sensitivity": courts_drifting_sens,
        "native_L4_orbifold_M13_11_14_11_check": l4_orb_check,
        "phase_shifted_look_elsewhere_B999": null_results,
        "paired_living_vs_frozen_phase_contrasts": paired_contrasts,
        "best_of_3_topologies_xi5_multiplicity": best_of_topos,
    }


# ==============================================================================
# G8 — INDEPENDENT SERIALIZED RELOAD RECOMPUTATION (FULL COURT + PHASE COVERAGE)
# ==============================================================================

def verify_g8_from_serialized_json(json_path: Path) -> dict[str, Any]:
    data = json.loads(json_path.read_text())
    d103a = json.loads(LOCKED_103A.read_text())
    d105a = json.loads(LOCKED_105A.read_text())
    betas = _build_rg_betas(d103a)
    ext = dict(exp101a.PDG2024_EXTERNAL_BUNDLE)

    r_a1 = data["parts"]["a1_L3_living_vs_frozen_periodic_and_orbifold_runs"]["runs"]
    a2_105 = d105a["parts"]["a2_thin_chiral_living_slabs_and_matching" if "a2_thin_chiral_living_slabs_and_matching" in d105a["parts"] else "a2_thin_chiral_living_slabs_gaussian_energy_and_two_method"]
    r105_anc = a2_105["equalized_L3_living_72ep_anchors"]
    a3 = data["parts"]["a3_blind_courts_and_look_elsewhere"]

    max_err = 0.0

    # 1. Independently re-evaluate ALL primary (stationary_only) AND sensitivity courts from serialized A1 + 105A runs
    courts_ok = True
    sens_ok = True
    grids_re: dict[tuple[str, int, bool], dict] = {}
    for topo in ("open_2wall", "periodic_S1", "one_wall_site_link", "orbifold_S1_Z2"):
        for xi_i in (5, 6):
            for liv in (True, False):
                if topo == "open_2wall" and (not liv):
                    continue
                key = f"{topo}_xi{xi_i}_{'Liv' if liv else 'Frz'}"
                tmap = _get_topo_maps_from_runs(r_a1, r105_anc, topo, xi_i, liv, stationary_only=True)
                g = _build_unique_grid_arrays(tmap)
                grids_re[(topo, xi_i, liv)] = g
                st_b, ia1_b, ia2_b, ia3_b, _ = _eval_batch_clean_c99(betas, g["A4"], g["AL"], g["AR"], g["Ah"], g["mod"], g["tbr"])
                sc = _score_vectorized_pdg(st_b, ia1_b, ia2_b, ia3_b, ext)
                rec = _summarize_court_eval(g, st_b, sc, betas, ext, verify_dop853=True)
                stored = a3["courts_all_topologies"].get(key)
                if stored is None:
                    courts_ok = False
                    continue
                for fld in (
                    "anchor_policy", "physical_matching_resolved",
                    "n_unique_opportunities_all", "n_unique_opportunities_eligible",
                    "n_valid_all", "n_valid_eligible",
                    "triple_hits_eligible", "triple_hits_all",
                    "rg_failure_reasons", "rg_failure_reasons_eligible",
                ):
                    if rec[fld] != stored.get(fld):
                        courts_ok = False
                for zf in ("min_z_max_eligible", "min_z_max_all"):
                    if (rec[zf] is None) != (stored.get(zf) is None):
                        courts_ok = False
                    elif rec[zf] is not None:
                        diff_z = abs(float(rec[zf]) - float(stored[zf]))
                        max_err = max(max_err, diff_z)
                        if diff_z > 1e-11:
                            courts_ok = False
                if tmap["has_any_alive_drifting_anchor"]:
                    tmap_s = _get_topo_maps_from_runs(r_a1, r105_anc, topo, xi_i, liv, stationary_only=False)
                    g_s = _build_unique_grid_arrays(tmap_s)
                    st_s, ia1_s, ia2_s, ia3_s, _ = _eval_batch_clean_c99(betas, g_s["A4"], g_s["AL"], g_s["AR"], g_s["Ah"], g_s["mod"], g_s["tbr"])
                    sc_s = _score_vectorized_pdg(st_s, ia1_s, ia2_s, ia3_s, ext)
                    rec_s = _summarize_court_eval(g_s, st_s, sc_s, betas, ext, verify_dop853=True)
                    st_sens = a3.get("courts_including_drifting_sensitivity", {}).get(key)
                    if st_sens is None:
                        sens_ok = False
                    else:
                        for fld in ("n_unique_opportunities_eligible", "n_valid_eligible", "triple_hits_eligible", "triple_hits_all"):
                            if rec_s[fld] != st_sens.get(fld):
                                sens_ok = False

    # 2. Independently verify ALL phase-null active step widths, hit ranks, AND zmin ranks from serialized raw draws
    nulls = a3["phase_shifted_look_elsewhere_B999"]
    ranks_ok = True
    steps_ok = True
    for lbl, blk in nulls.items():
        # Parse lbl: f"{topo}_xi{xi_i}_{'Liv' if liv else 'Frz'}_{'elig' if use_e else 'all'}"
        parts_xi = lbl.rsplit("_xi", 1)
        topo_l = parts_xi[0]
        rest = parts_xi[1].split("_")
        xi_l = int(rest[0]); liv_l = (rest[1] == "Liv"); use_el = (rest[2] == "elig")
        g_l = grids_re[(topo_l, xi_l, liv_l)]
        exp_steps = g_l["steps_elig"] if use_el else g_l["steps_all"]
        for nk in ("indep_4axis", "shared_weak_phiL_eq_phiR"):
            d = blk[nk]
            for sv_re, sv_st in zip(exp_steps, d["used_steps_A4_A2_Ah"]):
                de = abs(float(sv_re) - float(sv_st))
                max_err = max(max_err, de)
                if de > 1e-12:
                    steps_ok = False
            arr = np.array(d["hits_draws_raw"], dtype=np.float64)
            z_raw = np.array([float("inf") if (v is None) else float(v) for v in d["zmin_draws_raw"]], dtype=np.float64)
            z_obs = float("inf") if (d["zmin_obs"] is None) else float(d["zmin_obs"])
            B = int(d["B"]); n_opp = int(d["n_opportunities"])
            T_arr = arr / n_opp
            T_obs = float(d["hits_obs"]) / n_opp
            p_rec = float((1 + np.sum(T_arr >= T_obs - 1e-15)) / (B + 1))
            pz_rec = float((1 + np.sum(z_raw <= z_obs + 1e-15)) / (B + 1))
            fin_z = z_raw[np.isfinite(z_raw)]
            med_z_rec = float(np.median(fin_z)) if len(fin_z) > 0 else None
            errs = [
                abs(p_rec - float(d["p_emp_T_ge_obs"])),
                abs(pz_rec - float(d["p_emp_zmin_le_obs"])),
                abs(float(np.mean(arr)) - float(d["mean_hits_null"])),
                abs(float(np.mean(T_arr)) - float(d["mean_T_null"])),
                abs(float(np.mean(arr > 0)) - float(d["any_hit_prob_null"])),
            ]
            if (med_z_rec is None) != (d["median_zmin_null"] is None):
                ranks_ok = False
            elif med_z_rec is not None:
                errs.append(abs(med_z_rec - float(d["median_zmin_null"])))
            max_err = max(max_err, max(errs))
            if max(errs) > 1e-12:
                ranks_ok = False

    # 3. Independently verify paired Living-vs-Frozen phase contrasts & best-of-3 topologies multiplicity
    paired_ok = True
    for base, pblk in a3["paired_living_vs_frozen_phase_contrasts"].items():
        rl = nulls[f"{base}_Liv_elig"]; rf = nulls[f"{base}_Frz_elig"]
        for nk in ("indep_4axis", "shared_weak_phiL_eq_phiR"):
            B = int(rl[nk]["B"])
            hl = np.array(rl[nk]["hits_draws_raw"], dtype=np.float64) / rl[nk]["n_opportunities"]
            hf = np.array(rf[nk]["hits_draws_raw"], dtype=np.float64) / rf[nk]["n_opportunities"]
            diff = hl - hf
            obs_diff = float(rl[nk]["T_obs"]) - float(rf[nk]["T_obs"])
            st_p = pblk[nk]
            pe = max(
                abs(obs_diff - float(st_p["obs_T_liv_minus_frz"])),
                abs(float(np.mean(diff)) - float(st_p["null_mean_T_liv_minus_frz"])),
                abs(float(np.mean(diff > 0.0)) - float(st_p["frac_null_liv_gt_frz"])),
                abs(float((1 + np.sum(diff >= obs_diff - 1e-15)) / (B + 1)) - float(st_p["p_emp_diff_ge_obs"])),
            )
            max_err = max(max_err, pe)
            if pe > 1e-12:
                paired_ok = False

    best3_ok = True
    top3_keys = ["periodic_S1_xi5_Liv_elig", "one_wall_site_link_xi5_Liv_elig", "orbifold_S1_Z2_xi5_Liv_elig"]
    for nk, st_b3 in a3["best_of_3_topologies_xi5_multiplicity"].items():
        B = int(nulls[top3_keys[0]][nk]["B"])
        obs_max_T = max(float(nulls[k][nk]["T_obs"]) for k in top3_keys)
        null_max_T = np.maximum.reduce([
            np.array(nulls[k][nk]["hits_draws_raw"], dtype=np.float64) / nulls[k][nk]["n_opportunities"]
            for k in top3_keys
        ])
        b3e = max(
            abs(obs_max_T - float(st_b3["obs_max_T_across_3_topos"])),
            abs(float(np.mean(null_max_T)) - float(st_b3["null_mean_max_T"])),
            abs(float(np.mean(null_max_T > 0.0)) - float(st_b3["null_any_hit_prob_across_3_topos"])),
            abs(float((1 + np.sum(null_max_T >= obs_max_T - 1e-15)) / (B + 1)) - float(st_b3["p_emp_best_of_3"])),
        )
        max_err = max(max_err, b3e)
        if b3e > 1e-12:
            best3_ok = False

    # 4. Independently re-score all stored triple_hit_rows using PDG tolerances
    re_tri_ok = True
    for ckey, cval in a3["courts_all_topologies"].items():
        n_el = sum(1 for r in cval["triple_hit_rows"] if r["cutoff_eligible"])
        if n_el != int(cval["triple_hits_eligible"]) or len(cval["triple_hit_rows"]) != int(cval["triple_hits_all"]):
            re_tri_ok = False
        for r in cval["triple_hit_rows"]:
            z_re = max(
                abs(r["sin2_thetaW_5f"] - ext["sin2_thetaW_MSbar_MZ_5f"]) / ext["sin2_thetaW_tol_theory"],
                abs(r["alpha_s_5f"] - ext["alpha_s_MZ_5f"]) / ext["alpha_s_tol_theory"],
                abs(r["inv_alpha_OS_0"] - ext["inv_alpha_OS_0"]) / ext["inv_alpha_0_tol_theory"],
            )
            max_err = max(max_err, abs(z_re - float(r["z_max"])))
            if z_re > 1.0 + 1e-9:
                re_tri_ok = False

    g8_pass = bool(courts_ok and sens_ok and steps_ok and ranks_ok and paired_ok and best3_ok and re_tri_ok and max_err < 1e-11)
    return {
        "G8_pass": g8_pass,
        "max_recomputation_abs_diff": max_err,
        "all_primary_courts_reproduced": courts_ok,
        "all_sensitivity_courts_reproduced": sens_ok,
        "all_active_steps_reproduced": steps_ok,
        "all_phase_hit_and_zmin_ranks_reproduced": ranks_ok,
        "all_paired_contrasts_reproduced": paired_ok,
        "all_best_of_3_reproduced": best3_ok,
        "all_triple_scores_reproduced": re_tri_ok,
    }


# ==============================================================================
# FIGURE 126 — 4-PANEL PUBLICATION FIGURE
# ==============================================================================

def make_figure_126(a1: dict, a2: dict, a3: dict, d105a: dict) -> None:
    FIGURES_DIR.mkdir(parents=True, exist_ok=True)
    fig, axes = plt.subplots(2, 2, figsize=(13.4, 9.5), dpi=160)
    fig.suptitle(
        "EXP-LP-106A: Real 5D Living Quotient/Periodic Topologies, Native $L=4$ Calibration & $B=999$ Phase-Shifted Nulls",
        fontsize=11.5, fontweight="bold", y=0.985,
    )

    # Panel A: Chiral_d4 A_MSbar(N_eff) at xi=6 (Living vs Uniform-Frozen across Open 2-Wall, Periodic S^1, Orbifold S^1/Z_2)
    ax = axes[0, 0]
    r_a1 = a1["runs"]
    a2_105 = d105a["parts"]["a2_thin_chiral_living_slabs_gaussian_energy_and_two_method"]["equalized_L3_living_72ep_anchors"]
    x_open = [6, 7, 8, 9]
    y_open = [a2_105[f"Chiral_xi6_N{n}_Cold"]["A_MSbar_matched"] for n in x_open]
    x_per = [5, 6, 7, 8]
    y_per_l = [r_a1[f"L3_Chiral_d4_per_N{n}_xi6_Liv_Cold"]["A_MSbar_M1"] for n in x_per]
    y_per_f = [r_a1[f"L3_Chiral_d4_per_N{n}_xi6_Frz_Cold"]["A_MSbar_M1"] for n in x_per]
    Ms = list(range(10, 17))
    x_orb = [0.5 * m for m in Ms]
    y_orb_l = [r_a1[f"L3_Chiral_d4_{'site_site' if m%2==0 else 'site_link'}_M{m}_xi6_Liv_Cold"]["A_MSbar_M1"] for m in Ms]
    y_orb_f = [r_a1[f"L3_Chiral_d4_{'site_site' if m%2==0 else 'site_link'}_M{m}_xi6_Frz_Cold"]["A_MSbar_M1"] for m in Ms]
    ax.plot(x_open, y_open, "o-", lw=2.0, color="#d62728", label="Open 2-Wall Living ($L=3$)")
    ax.plot(x_per,  y_per_l, "s-", lw=2.0, color="#1f77b4", label="Periodic $S^1$ Living ($L=3$)")
    ax.plot(x_orb,  y_orb_l, "^-", lw=2.0, color="#2ca02c", label="$S^1/\\mathbb{Z}_2$ Quotient Living ($L=3$)")
    ax.plot(x_orb,  y_orb_f, "^--", lw=1.4, color="#7f7f7f", alpha=0.8, label="$S^1/\\mathbb{Z}_2$ Uniform-Frozen ($dK/dt=0$)")
    ax.set_title("(A) Chiral $SU(2)$ $A_{\\overline{\\mathrm{MS}}}(N_{\\mathrm{eff}})$ at $\\xi=6$: Living vs Frozen", fontsize=9.8)
    ax.set_xlabel("Effective Slice Thickness $N_{\\mathrm{eff}}$"); ax.set_ylabel("$A_{\\overline{\\mathrm{MS}}}$ (M1)")
    ax.grid(alpha=0.25); ax.legend(fontsize=7.6, loc="upper left")

    # Panel B: Native L=4 (V=256) Non-Perturbative Calibration vs 1-Loop M1 across Periodic & Quotient runs
    ax = axes[0, 1]
    rl4 = a2["runs"]
    tags_liv = [k for k in rl4 if k.endswith("_Liv")]
    x_b = np.arange(len(tags_liv))
    m1_v = [rl4[k]["A_MSbar_M1"] for k in tags_liv]
    np_v = [rl4[k]["nonpert_calibration"]["A_MSbar_flow"] or np.nan for k in tags_liv]
    np_e = [rl4[k]["nonpert_calibration"]["from_P0_flow"]["se_with_ladder_bracket_quad"] or 0.0 for k in tags_liv]
    ax.bar(x_b - 0.18, m1_v, width=0.34, color="#aec7e8", edgecolor="#1f77b4", label="1-Loop M1 ($L=4$ profile)")
    ax.bar(x_b + 0.18, np_v, width=0.34, yerr=np_e, capsize=3, color="#2ca02c", alpha=0.85, edgecolor="#145a14", label="Native $L=4$ Non-Pert (Flowed Ladder)")
    short_l = [k.replace("L4_", "").replace("_xi6_Liv", "").replace("site_link_", "SL ").replace("site_site_", "SS ").replace("per_", "Per ") for k in tags_liv]
    ax.set_xticks(x_b); ax.set_xticklabels(short_l, rotation=32, ha="right", fontsize=7.5)
    ax.set_title("(B) Native $L=4$ ($V=256$) Periodic & Quotient Calibrations", fontsize=9.8)
    ax.set_ylabel("$A_{\\overline{\\mathrm{MS}}}$")
    ax.set_ylim(0, max(max(m1_v), max(np.nan_to_num(np_v, nan=0.0))) * 1.22)
    ax.grid(axis="y", alpha=0.25); ax.legend(fontsize=7.8, loc="upper left")

    # Panel C: Primary Court Summary (Min Worst-Observable z_max across Topologies at xi=5 & xi=6)
    ax = axes[1, 0]
    cts = a3["courts_all_topologies"]
    c_keys = [
        ("open_2wall_xi6_Liv", "Open 2W\n$\\xi=6$ Liv"),
        ("periodic_S1_xi5_Liv", "Per $S^1$\n$\\xi=5$ Liv"),
        ("periodic_S1_xi6_Liv", "Per $S^1$\n$\\xi=6$ Liv"),
        ("one_wall_site_link_xi6_Liv", "1-Wall SL\n$\\xi=6$ Liv"),
        ("orbifold_S1_Z2_xi5_Liv", "$S^1/\\mathbb{Z}_2$\n$\\xi=5$ Liv"),
        ("orbifold_S1_Z2_xi5_Frz", "$S^1/\\mathbb{Z}_2$\n$\\xi=5$ Frz"),
        ("orbifold_S1_Z2_xi6_Liv", "$S^1/\\mathbb{Z}_2$\n$\\xi=6$ Liv"),
    ]
    z_el = [(cts[k]["min_z_max_eligible"] if cts[k]["min_z_max_eligible"] is not None else np.nan) for k, _ in c_keys]
    tri_el = [cts[k]["triple_hits_eligible"] for k, _ in c_keys]
    cols_c = ["#2ca02c" if t > 0 else "#4c78a8" for t in tri_el]
    xc = np.arange(len(c_keys))
    ax.bar(xc, [0.0 if np.isnan(z) else z for z in z_el], color=cols_c, alpha=0.88, edgecolor="#222222", lw=0.7)
    ax.axhline(1.0, color="#d62728", ls="--", lw=1.4, label="Triple-Pass Threshold ($z_{\\max} \\leq 1$)")
    for i, (zv, tv) in enumerate(zip(z_el, tri_el)):
        lbl_z = f"z={zv:.2f}\n({tv} hit)" if not np.isnan(zv) else "unres.\n(0 hit)"
        ax.annotate(lbl_z, (i, 0.0 if np.isnan(zv) else zv), textcoords="offset points", xytext=(0, 4), ha="center", fontsize=7.5, fontweight="bold")
    ax.set_xticks(xc); ax.set_xticklabels([lb for _, lb in c_keys], fontsize=7.6)
    ax.set_title("(C) Eligible Courts (Stationary-Only): Best Error $z_{\\max}$", fontsize=9.8)
    ax.set_ylabel("Minimum $z_{\\max}$ (Eligible $\\xi \\leq N_{\\mathrm{eff}}$)")
    fin_z_el = [z for z in z_el if not np.isnan(z)]
    ax.set_ylim(0, (max(fin_z_el) if fin_z_el else 2.0) * 1.25)
    ax.grid(axis="y", alpha=0.25); ax.legend(fontsize=7.8, loc="upper right")

    # Panel D: B=999 Directive #0 Phase-Shifted Look-Elsewhere Distribution (Orbifold xi=5 Eligible: Living vs Frozen)
    ax = axes[1, 1]
    nl_o5 = a3["phase_shifted_look_elsewhere_B999"]["orbifold_S1_Z2_xi5_Liv_elig"]
    nf_o5 = a3["phase_shifted_look_elsewhere_B999"]["orbifold_S1_Z2_xi5_Frz_elig"]
    hl_ind = nl_o5["indep_4axis"]["hits_draws_raw"]
    hl_shw = nl_o5["shared_weak_phiL_eq_phiR"]["hits_draws_raw"]
    hf_ind = nf_o5["indep_4axis"]["hits_draws_raw"]
    mx = int(max(max(hl_ind), max(hl_shw), max(hf_ind), nl_o5["indep_4axis"]["hits_obs"], 4))
    bins = np.arange(-0.5, mx + 1.5, 1.0)
    ax.hist(hl_ind, bins=bins, alpha=0.45, color="#1f77b4", edgecolor="#1f77b4", label=f"Living 4-axis null (mean={nl_o5['indep_4axis']['mean_hits_null']:.2f}, $p$={nl_o5['indep_4axis']['p_emp_T_ge_obs']:.3f})")
    ax.hist(hl_shw, bins=bins, alpha=0.35, color="#ff7f0e", edgecolor="#ff7f0e", label=f"Living shared-weak null (mean={nl_o5['shared_weak_phiL_eq_phiR']['mean_hits_null']:.2f}, $p$={nl_o5['shared_weak_phiL_eq_phiR']['p_emp_T_ge_obs']:.3f})")
    ax.axvline(nl_o5["indep_4axis"]["hits_obs"], color="#d62728", lw=2.2, ls="--", label=f"Observed Living hits = {nl_o5['indep_4axis']['hits_obs']} (Frozen = {nf_o5['indep_4axis']['hits_obs']})")
    ax.set_title("(D) $B=999$ Phase-Shifted Look-Elsewhere Null ($S^1/\\mathbb{Z}_2, \\xi=5$ Eligible)", fontsize=9.8)
    ax.set_xlabel("Unique Triple Hits per Phase Draw"); ax.set_ylabel("Count (out of $B=999$)")
    ax.grid(alpha=0.25); ax.legend(fontsize=7.3, loc="upper right")

    fig.tight_layout(rect=(0.0, 0.01, 1.0, 0.955))
    fig.savefig(OUT_FIG, dpi=160)
    plt.close(fig)


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-106A Real 5D Quotient/Orbifold & Phase-Shifted Look-Elsewhere Court")
    parser.add_argument("--a0-only", action="store_true", help="Run A0 self-tests only (smoke test)")
    args = parser.parse_args()

    t_start = time.perf_counter()
    head, dirty = git_info()
    print(f"EXP-LP-106A | HEAD={head[:12]} dirty={dirty} | workers={MAX_WORKERS}", flush=True)

    d103a = json.loads(LOCKED_103A.read_text())
    d103b = json.loads(LOCKED_103B.read_text())
    d104a = json.loads(LOCKED_104A.read_text())
    d104b = json.loads(LOCKED_104B.read_text())
    d105a = json.loads(LOCKED_105A.read_text())
    s4_map = dict(d104a["parts"]["a1_hypercolor_betas_anomalies_and_casimir_inversion"]["four_dim_shifts_A4_and_Z4"]["A4_aeff"])

    a0 = run_part_a0_checks(d103a)
    if args.a0_only:
        print(json.dumps({"a0_only": True, "G1": a0["G1_pass"], "G2": a0["G2_pass"], "G3": a0["G3_pass"]}, indent=2))
        if not (a0["G1_pass"] and a0["G2_pass"] and a0["G3_pass"]):
            sys.exit(1)
        return

    # Initialize CLR splines SERIALLY before worker threads!
    clr = exp100b.MultiGroupCLRSolver(exp075)
    sp4_clr = exp104b.Sp4CLRSolver()

    a1 = run_part_a1_L3_topologies(clr, sp4_clr, s4_map)
    a2 = run_part_a2_native_L4(clr, sp4_clr, d103b, d104b, s4_map)
    a3 = run_part_a3_courts_and_look_elsewhere(d103a, d105a, a1, a2)
    make_figure_126(a1, a2, a3, d105a)

    g1_ok = bool(a0["G1_pass"])
    g2_ok = bool(a0["G2_pass"])
    g3_ok = bool(a0["G3_pass"])
    g4_ok = bool(a1["all_sweeps_exact_matched"] and a1["n_runs"] > 0)
    g5_ok = bool(a2["all_polar_branch_failures_zero"] and a2["all_living_runs_strictly_interior_flow"])
    g6_ok = bool(
        len(a3["courts_all_topologies"]) == 14
        and all(v["dop853_class_mismatches"] == 0 for v in a3["courts_all_topologies"].values())
        and all(v["dop853_class_mismatches"] == 0 for v in a3["courts_including_drifting_sensitivity"].values())
    )
    g7_ok = bool(a3["zero_leakage_live_memory_certificate"]["byte_identical"] and a3["c99_vs_dop853_validation"]["pass"])

    payload = {
        "experiment": "EXP-LP-106A",
        "title": "Real 5D Living Quotient/Periodic Boundary-Topology Simulations, Native L=4 Calibration & B=999 Phase-Shifted Look-Elsewhere Court",
        "git": {"head": head, "dirty": dirty},
        "script_sha256": sha256_file(SCRIPT_PATH),
        "elapsed_total_s": time.perf_counter() - t_start,
        "parts": {
            "a0_provenance_parity_gauge_seam_and_spectra": a0,
            "a1_L3_living_vs_frozen_periodic_and_orbifold_runs": a1,
            "a2_native_L4_periodic_and_quotient_calibration": a2,
            "a3_blind_courts_and_look_elsewhere": a3,
        },
        "gates": {
            "G1_clean_digests_and_exact_parity_fixtures": g1_ok,
            "G2_gauge_seam_zm_winding_polar_and_flow_checks": g2_ok,
            "G3_reflection_spectra_weighted_zm_and_periodic_Kv_last": g3_ok,
            "G4_L3_sweep_parity_living_vs_frozen_and_wall_deficit": g4_ok,
            "G5_L4_group_correct_ladders_interior_and_zero_branch_fail": g5_ok,
            "G6_exhaustive_courts_cutoff_flags_dedup_and_dop853_zero_mismatch": g6_ok,
            "G7_zero_leakage_c99_validation_and_B999_paired_nulls": g7_ok,
            "G8_serialized_reload_scores_and_phase_ranks": False,
        },
        "figure_126_relpath": str(OUT_FIG.relative_to(REPO_ROOT)),
    }

    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    g8_res = verify_g8_from_serialized_json(OUT_JSON)
    payload["parts"]["a4_g8_independent_serialized_recomputation"] = g8_res
    payload["gates"]["G8_serialized_reload_scores_and_phase_ranks"] = bool(g8_res["G8_pass"])
    all_gates_pass = bool(all(payload["gates"].values()))
    payload["audit_verdict"] = "AUDIT_PASS" if all_gates_pass else "AUDIT_FAIL"
    payload["elapsed_total_s"] = time.perf_counter() - t_start

    OUT_JSON.write_text(json.dumps(payload, indent=2) + "\n")
    digest = sha256_file(OUT_JSON)
    OUT_SHA.write_text(f"{digest}  {OUT_JSON.name}\n")
    print(f"EXP-LP-106A COMPLETE | verdict={payload['audit_verdict']} ({sum(payload['gates'].values())}/8 gates) | sha256={digest}", flush=True)


if __name__ == "__main__":
    main()

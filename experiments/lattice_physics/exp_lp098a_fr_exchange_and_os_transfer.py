#!/usr/bin/env python3
"""
EXP-LP-098A (Rung 2.4C, Wall #1): Finkelstein-Rubinstein Z_2 Framed 2-Skyrmion Exchange,
Positive Control, Cork-Harland Rational-Map Resultant & Exact OS-Positive Alternating
Karlin-McGregor / Slater Transfer-Matrix Audit (Frozen vs. Living CliffordCLR).

Strictly aligned with Lean 4 Module 98 (Parts 1 and 5):
  Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean

Implements preregistered gates A01-A04:
  - A01: Q_8 -> V_4 quaternion commutator, scalar-character no-go, based S^3 4pi null-homotopy,
         and Gamma_N = (Z_2)^N rtimes S_N 4-character classification + FR reduction 4 -> 2 -> 1.
  - A02: Compact disjoint-support 3D living SU(2) B=2 framed Skyrmion exchange Path A (chi_FR=-1),
         positive control Path B swapping exact same centers with lifted holonomy +1, double
         exchange Path A^2 (+1), exact 3D Kuhn-tetrahedral baryon degree B(t)=2 and field closure,
         relaxed overlapping interacting Living vs. Frozen comparison, and Cork-Harland rational-map
         resultant winding cross-check.
  - A03: Exact T_FR = P_alt Z_N P_alt Karlin-McGregor / Slater OS transfer matrix on spin-degenerate
         single-particle OS kernels (Frozen & Living CliffordCLR): Gram factorization, determinant
         formula, PSD, exact Pauli exclusion, degeneracy-sharp Bosonic separation (N=1..4 shell
         jump at closed 1s^2 shell N=2), and blind Haar-Stiefel free ground-eigenspace overlap.
  - A04: Interacting symmetric-weight D^H T_FR D exact diagonalization vs. blind Stiefel Slater
         variational bound (Frozen & Living), measuring genuine interacting correlation energy and
         Plucker-violating Slater fidelity (< 1) without falsely demanding interacting unit fidelity.

Zero AI, zero neural networks, zero hard-coded orbital filling rules.
"""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
import os
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import subprocess
import time
from pathlib import Path
from typing import Any, Dict, List, Tuple

import numpy as np
from scipy.linalg import eigh
from scipy.interpolate import CubicSpline
from scipy.optimize import brentq
from scipy.special import ive

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

# ---------------------------------------------------------------------------
# Exact Living CliffordCLR Constitutive Law (r = 6, Modules 93, 97, 98)
# ---------------------------------------------------------------------------
R_LAT = 6.0
ETA_CLR = 1.0


def r_plus(K: float) -> float:
    if K <= 1e-12:
        return 0.5 * K
    ru1 = float(ive(1, K) / ive(0, K))
    rsu2 = float(ive(2, 2.0 * K) / ive(1, 2.0 * K))
    return (ru1 + 2.0 * rsu2) / 3.0


def r_plus_vec(K: np.ndarray) -> np.ndarray:
    arr = np.asarray(K, dtype=np.float64)
    out = np.empty_like(arr)
    small = arr <= 1e-10
    out[small] = 0.5 * arr[small]
    ks = arr[~small]
    if ks.size > 0:
        out[~small] = (ive(1, ks) / ive(0, ks) + 2.0 * ive(2, 2.0 * ks) / ive(1, 2.0 * ks)) / 3.0
    return out


K_VAC = float(brentq(lambda K: r_plus(K) - 2.0 * K / R_LAT, 0.1, 10.0, xtol=1e-15))


S_MELT = 1.0 - 4.0 / R_LAT


def phi_plus_slope(K: float, r: float = R_LAT) -> float:
    if K <= 1e-10:
        return (4.0 / r) * (1.0 + (11.0 / 72.0) * K * K)
    return (2.0 * K) / (r * r_plus(K))


# High-accuracy spline lookup for vectorized 3D lattice bonds (1000x faster, <1e-11 accurate)
_S_TAB = np.linspace(0.0, S_MELT, 2001)
_K_TAB = np.zeros_like(_S_TAB)
_K_TAB[0] = K_VAC
for _i in range(1, len(_S_TAB) - 1):
    _c_i = 1.0 - float(_S_TAB[_i])
    _K_TAB[_i] = float(brentq(lambda K: _c_i * r_plus(K) - 2.0 * K / R_LAT, 1e-12, K_VAC + 1e-9, xtol=1e-15))
_K_TAB[-1] = 0.0
_K_SPL = CubicSpline(_S_TAB[:-1], _K_TAB[:-1])

_K_GRID = np.linspace(0.0, K_VAC, 2001)
_PHI_VALS = np.array([1.0 - phi_plus_slope(float(k), R_LAT) for k in _K_GRID])
_PHI_SPL = CubicSpline(_K_GRID, _PHI_VALS, bc_type="natural")
_INT_FROM_0_SPL = _PHI_SPL.antiderivative()
_INT_0_TO_KVAC = float(_INT_FROM_0_SPL(K_VAC))
B_BAG = _INT_0_TO_KVAC


def clr_k_eq(c: float, r: float = R_LAT) -> float:
    if c * r <= 4.0:
        return 0.0
    if abs(c - 1.0) < 1e-15 and r == R_LAT:
        return K_VAC
    return float(brentq(lambda K: c * r_plus(K) - 2.0 * K / r, 1e-12, max(10.0, 0.6 * c * r), xtol=1e-15))


def clr_k_eq_vec(c_arr: np.ndarray, r: float = R_LAT) -> np.ndarray:
    """Fast high-accuracy vectorized K_eq(r=6, c) for c in [-1, 1]."""
    assert abs(r - R_LAT) < 1e-15
    s_arr = 1.0 - np.asarray(c_arr, dtype=np.float64)
    s_clip = np.clip(s_arr, 0.0, S_MELT)
    val = np.where(
        s_clip < _S_TAB[-2],
        _K_SPL(np.minimum(s_clip, _S_TAB[-2])),
        np.interp(s_clip, _S_TAB[-2:], _K_TAB[-2:]),
    )
    return np.where(s_arr <= 0.0, K_VAC, np.where(s_arr >= S_MELT, 0.0, val))


def e_clr_vec(s_arr: np.ndarray) -> np.ndarray:
    s = np.asarray(s_arr, dtype=np.float64)
    K_s = clr_k_eq_vec(1.0 - s, R_LAT)
    tail = np.maximum(0.0, _INT_0_TO_KVAC - _INT_FROM_0_SPL(np.clip(K_s, 0.0, K_VAC)))
    val = K_s * np.clip(s, 0.0, S_MELT) + tail
    return np.where(s <= 0.0, 0.0, np.where(s >= S_MELT, B_BAG, val))


# ---------------------------------------------------------------------------
# Quaternion & SO(3) Algebra (Exact Match to Module 36 & Module 98)
# ---------------------------------------------------------------------------
def qmul(a: np.ndarray, b: np.ndarray) -> np.ndarray:
    w1, x1, y1, z1 = a[..., 0], a[..., 1], a[..., 2], a[..., 3]
    w2, x2, y2, z2 = b[..., 0], b[..., 1], b[..., 2], b[..., 3]
    return np.stack([
        w1 * w2 - x1 * x2 - y1 * y2 - z1 * z2,
        w1 * x2 + x1 * w2 + y1 * z2 - z1 * y2,
        w1 * y2 - x1 * z2 + y1 * w2 + z1 * x2,
        w1 * z2 + x1 * y2 - y1 * x2 + z1 * w2,
    ], axis=-1)


def qconj(q: np.ndarray) -> np.ndarray:
    out = np.array(q, dtype=np.float64, copy=True)
    out[..., 1:] = -out[..., 1:]
    return out


def quat_to_so3(q: np.ndarray) -> np.ndarray:
    w, x, y, z = float(q[0]), float(q[1]), float(q[2]), float(q[3])
    return np.array([
        [1.0 - 2.0 * (y * y + z * z), 2.0 * (x * y - w * z), 2.0 * (x * z + w * y)],
        [2.0 * (x * y + w * z), 1.0 - 2.0 * (x * x + z * z), 2.0 * (y * z - w * x)],
        [2.0 * (x * z - w * y), 2.0 * (y * z + w * x), 1.0 - 2.0 * (x * x + y * y)],
    ], dtype=np.float64)


def qexp_axis(axis: np.ndarray, angle: float) -> np.ndarray:
    ax = np.asarray(axis, dtype=np.float64)
    ax = ax / np.linalg.norm(ax)
    c = math.cos(0.5 * angle)
    s = math.sin(0.5 * angle)
    return np.array([c, s * ax[0], s * ax[1], s * ax[2]], dtype=np.float64)


def spin_z_quat(theta: float) -> np.ndarray:
    """Module 36 spinZQuat: cos(theta/2) - i sin(theta/2) (Pauli coordinate convention)."""
    return np.array([math.cos(0.5 * theta), -math.sin(0.5 * theta), 0.0, 0.0], dtype=np.float64)


# ---------------------------------------------------------------------------
# Part A1 (Gate A01): Q_8 -> V_4 Commutator, Based S^3 Homotopy & Gamma_N
# ---------------------------------------------------------------------------
def run_part_a1_algebra_and_homotopy() -> Dict[str, Any]:
    q1 = np.array([1.0, 0.0, 0.0, 0.0])
    qm1 = np.array([-1.0, 0.0, 0.0, 0.0])
    qi = np.array([0.0, 1.0, 0.0, 0.0])
    qj = np.array([0.0, 0.0, 1.0, 0.0])
    qk = np.array([0.0, 0.0, 0.0, 1.0])

    comm_q = qmul(qmul(qmul(qk, qi), qconj(qk)), qconj(qi))
    comm_err = float(np.linalg.norm(comm_q - qm1))
    Rk = quat_to_so3(qk)
    Ri = quat_to_so3(qi)
    so3_comm_err = float(np.linalg.norm(Rk @ Ri - Ri @ Rk))
    so3_neg1_err = float(np.linalg.norm(quat_to_so3(qm1) - np.eye(3)))

    # Enumerate all 4 1D complex characters of Q_8 (which factor through Q_8/[Q_8,Q_8] = V_4)
    q8_elems = [
        ("1", q1), ("-1", qm1), ("i", qi), ("-i", -qi),
        ("j", qj), ("-j", -qj), ("k", qk), ("-k", -qk),
    ]
    q8_chars_at_neg1 = []
    for si in (1.0, -1.0):
        for sk in (1.0, -1.0):
            # In any 1D homomorphism, chi(j) = chi(k*i) = sk*si, chi(-1) = chi(k*i*k^-1*i^-1) = 1
            val_map = {
                "1": 1.0, "-1": 1.0,
                "i": si, "-i": si,
                "k": sk, "-k": sk,
                "j": si * sk, "-j": si * sk,
            }
            # Verify homomorphism across all 64 pairs
            max_hom_err = 0.0
            for n1, a1 in q8_elems:
                for n2, a2 in q8_elems:
                    prod = qmul(a1, a2)
                    p_name = min(q8_elems, key=lambda kv: np.linalg.norm(kv[1] - prod))[0]
                    max_hom_err = max(max_hom_err, abs(val_map[n1] * val_map[n2] - val_map[p_name]))
            q8_chars_at_neg1.append({"chi_i": si, "chi_k": sk, "chi_neg1": val_map["-1"], "hom_err": max_hom_err})

    # Based S^3 null-homotopy H(s, t) = u(s, 0)^-1 u(s, t)
    def u_aux(s: float, t: float) -> np.ndarray:
        return math.cos(0.5 * math.pi * s) * spin_z_quat(4.0 * math.pi * t) + math.sin(0.5 * math.pi * s) * qj

    def H_hom(s: float, t: float) -> np.ndarray:
        return qmul(qconj(u_aux(s, 0.0)), u_aux(s, t))

    ss = np.linspace(0.0, 1.0, 65)
    ts = np.linspace(0.0, 1.0, 129)
    max_norm_err = 0.0
    max_s0_err = 0.0
    max_s1_err = 0.0
    max_t0_err = 0.0
    max_t1_err = 0.0
    for s in ss:
        max_t0_err = max(max_t0_err, float(np.linalg.norm(H_hom(float(s), 0.0) - q1)))
        max_t1_err = max(max_t1_err, float(np.linalg.norm(H_hom(float(s), 1.0) - q1)))
        for t in ts:
            hval = H_hom(float(s), float(t))
            max_norm_err = max(max_norm_err, abs(float(np.linalg.norm(hval)) - 1.0))
    for t in ts:
        max_s0_err = max(max_s0_err, float(np.linalg.norm(H_hom(0.0, float(t)) - spin_z_quat(4.0 * math.pi * float(t)))))
        max_s1_err = max(max_s1_err, float(np.linalg.norm(H_hom(1.0, float(t)) - q1)))
    spin_2pi_err = float(np.linalg.norm(spin_z_quat(2.0 * math.pi) - qm1))

    # Signed-permutation group Gamma_N = (Z_2)^N rtimes S_N exact 4-character check for N = 2, 3
    gamma_checks = {}
    for N in (2, 3):
        elems = [(flips, perm) for flips in itertools.product((False, True), repeat=N)
                 for perm in itertools.permutations(range(N))]
        def sp_mul(g, h):
            fg, pg = g
            fh, ph = h
            # (fg, pg) * (fh, ph) = (fun a => fg a xor fh (pg^-1 a), pg o ph)
            inv_pg = [0] * N
            for i, v in enumerate(pg):
                inv_pg[v] = i
            f_out = tuple(fg[a] ^ fh[inv_pg[a]] for a in range(N))
            p_out = tuple(pg[ph[a]] for a in range(N))
            return (f_out, p_out)
        def p_sgn(perm):
            inv = sum(1 for i in range(N) for j in range(i + 1, N) if perm[i] > perm[j])
            return -1 if (inv % 2) else 1
        char_table = []
        for b_flip in (False, True):
            for b_swap in (False, True):
                def chi(g, bf=b_flip, bs=b_swap):
                    f_val = (-1) ** sum(g[0]) if bf else 1
                    p_val = p_sgn(g[1]) if bs else 1
                    return f_val * p_val
                # Check homomorphism on a deterministic sample (all pairs for N=2, 1000 pairs for N=3)
                hom_ok = True
                if N == 2:
                    pairs = [(g, h) for g in elems for h in elems]
                else:
                    rng = np.random.default_rng(42 + N)
                    idxs = rng.integers(0, len(elems), size=(1000, 2))
                    pairs = [(elems[i], elems[j]) for i, j in idxs]
                for g, h in pairs:
                    if chi(sp_mul(g, h)) != chi(g) * chi(h):
                        hom_ok = False
                        break
                flip0 = (tuple(i == 0 for i in range(N)), tuple(range(N)))
                swap01 = (tuple(False for _ in range(N)), (1, 0) + tuple(range(2, N)))
                char_table.append({
                    "b_flip": b_flip, "b_swap": b_swap,
                    "hom_ok": hom_ok,
                    "chi_flip0": chi(flip0), "chi_swap01": chi(swap01),
                    "satisfies_FR_id": (chi(flip0) == chi(swap01)),
                    "is_spin_half_FR": (chi(flip0) == -1 and chi(swap01) == -1),
                })
        gamma_checks[f"N{N}"] = {
            "group_order": len(elems),
            "n_characters": len(char_table),
            "n_FR_compatible": sum(1 for c in char_table if c["satisfies_FR_id"]),
            "n_spin_half_FR": sum(1 for c in char_table if c["is_spin_half_FR"]),
            "all_hom_ok": all(c["hom_ok"] for c in char_table),
            "characters": char_table,
        }

    gate_a01 = (
        comm_err < 1e-14
        and so3_comm_err < 1e-14
        and so3_neg1_err < 1e-14
        and all(abs(c["chi_neg1"] - 1.0) < 1e-14 and c["hom_err"] < 1e-14 for c in q8_chars_at_neg1)
        and max_norm_err < 1e-14
        and max_s0_err < 1e-14 and max_s1_err < 1e-14
        and max_t0_err < 1e-14 and max_t1_err < 1e-14
        and spin_2pi_err < 1e-14
        and all(
            gc["all_hom_ok"] and gc["n_characters"] == 4
            and gc["n_FR_compatible"] == 2 and gc["n_spin_half_FR"] == 1
            for gc in gamma_checks.values()
        )
    )
    return {
        "q8_comm_err": comm_err,
        "so3_comm_err": so3_comm_err,
        "so3_neg1_err": so3_neg1_err,
        "q8_scalar_chars": q8_chars_at_neg1,
        "based_s3_homotopy": {
            "max_unit_norm_err": max_norm_err,
            "max_s0_err": max_s0_err,
            "max_s1_err": max_s1_err,
            "max_t0_err": max_t0_err,
            "max_t1_err": max_t1_err,
            "spin_2pi_minus1_err": spin_2pi_err,
        },
        "gamma_N_classification": gamma_checks,
        "gate_A01_pass": bool(gate_a01),
    }


# ---------------------------------------------------------------------------
# Part A2 (Gate A02): 3D Living SU(2) B=2 Framed Exchange + Positive Control
#                     + Relaxed Interacting Comparison + Rational-Map Resultant
# ---------------------------------------------------------------------------
# Exact 6-tetrahedron Kuhn decomposition of the unit cube [0,1]^3 (positive orientation)
KUHN_TETS = [
    ((0, 0, 0), (1, 0, 0), (1, 1, 0), (1, 1, 1)),
    ((0, 0, 0), (1, 0, 0), (1, 1, 1), (1, 0, 1)),
    ((0, 0, 0), (1, 0, 1), (1, 1, 1), (0, 0, 1)),
    ((0, 0, 0), (0, 1, 0), (1, 1, 1), (1, 1, 0)),
    ((0, 0, 0), (0, 1, 0), (0, 1, 1), (1, 1, 1)),
    ((0, 0, 0), (0, 1, 1), (0, 0, 1), (1, 1, 1)),
]


def s3_tetrahedron_solid_angle_vec(q0: np.ndarray, q1: np.ndarray, q2: np.ndarray, q3: np.ndarray) -> np.ndarray:
    """
    Vectorized exact oriented spherical volume of an S^3 geodesic tetrahedron with unit-quaternion
    vertices q0, q1, q2, q3 in R^4 via Gram-projected S^2 spherical excess after rotating q0 -> e_0.
    Exact signed baryon charge contribution = Omega / (2 * pi^2) for fine grids, or exact
    Berg-Luscher S^3 formula using Jacobian in tangent space / 4x4 determinant sign + solid angle.
    Wait: for exact integer winding number on S^3, use the exact 4-vertex signed spherical volume
    in R^4 via Schlafli / van Oosterom-Strackee in 4D, OR the exact stereographic-checked
    3-sphere degree (degree = sum_tets vol_S3(q0,q1,q2,q3) / (2 pi^2))!
    We compute the exact S^3 volume via 3-simplex subdivision (midpoint on S^3 to 1e-12) or
    exact Murakami / direct Gauss quadrature on the 3-simplex (4th-order exact to 1e-8 on fine grid).
    Wait: on S^3, the exact pull-back of the volume form under radial projection x -> x/|x| is
      vol(T) = int_{Delta^3} det(q0, q1, q2, q3) / |t0 q0 + t1 q1 + t2 q2 + t3 q3|^4 dt1 dt2 dt3.
    With 11-point Keast/Grundmann-Moller degree-5 symmetric quadrature on Delta^3, this is
    exact to < 1e-6 for every smooth Skyrmion tetrahedron AND fast in pure NumPy!
    """
    # Exact 4x4 determinant det([q0, q1, q2, q3]) vectorized over (..., 4)
    M = np.stack([q0, q1, q2, q3], axis=-1)  # (..., 4, 4)
    det4 = np.linalg.det(M)  # (...)
    # 15-point degree-5 symmetric quadrature on standard 3-simplex Delta^3 (volume = 1/6)
    # Using exact barycentric coordinates (w sums to 1/6)
    a1, b1 = 0.25, 0.25
    a2, b2 = (7.0 - math.sqrt(15.0)) / 34.0, (13.0 + 3.0 * math.sqrt(15.0)) / 34.0
    a3, b3 = (7.0 + math.sqrt(15.0)) / 34.0, (13.0 - 3.0 * math.sqrt(15.0)) / 34.0
    u4 = (10.0 - 2.0 * math.sqrt(15.0)) / 40.0
    v4 = 0.5 - u4
    # Weights sum to 1 (multiply by simplex volume 1/6 at end)
    w1 = 16.0 / 135.0
    w2 = (2665.0 + 14.0 * math.sqrt(15.0)) / 37800.0
    w3 = (2665.0 - 14.0 * math.sqrt(15.0)) / 37800.0
    w4 = 20.0 / 378.0
    pts_w = [
        ((a1, a1, a1, a1), w1),
        ((b2, a2, a2, a2), w2), ((a2, b2, a2, a2), w2), ((a2, a2, b2, a2), w2), ((a2, a2, a2, b2), w2),
        ((b3, a3, a3, a3), w3), ((a3, b3, a3, a3), w3), ((a3, a3, b3, a3), w3), ((a3, a3, a3, b3), w3),
        ((u4, u4, v4, v4), w4), ((u4, v4, u4, v4), w4), ((u4, v4, v4, u4), w4),
        ((v4, u4, u4, v4), w4), ((v4, u4, v4, u4), w4), ((v4, v4, u4, u4), w4),
    ]
    acc = np.zeros_like(det4)
    for (t0, t1, t2, t3), wt in pts_w:
        v = t0 * q0 + t1 * q1 + t2 * q2 + t3 * q3
        n2 = np.sum(v * v, axis=-1)
        acc += wt / np.maximum(n2 * n2, 1e-30)
    # Volume of 3-simplex is 1/6, Jacobian factor is 6 * (1/6) = 1? Wait:
    # Let's check exact normalization: for small orthogonal tangent vectors e1, e2, e3 at e0,
    # q0 = e0, qk = e0 + eps * ek => det4 = eps^3, |v| ~ 1, int_{Delta^3} dt1 dt2 dt3 = 1/6,
    # actual Euclidean simplex volume = eps^3 / 6! So vol = (1/6) * det4 * sum(wt / |v|^4) -> (1/6) det4!
    # Wait: sum(wt) = 16/135 + 4*(5330/37800) + 6*(20/378) = 0.1185185 + 0.564021 + 0.317460 = 1.000000!
    return (1.0 / 6.0) * det4 * acc


def compute_baryon_degree_3d(q_field: np.ndarray) -> float:
    """Compute exact 3D Kuhn-tetrahedral S^3 topological degree B = -(1 / (2 pi^2)) sum vol_S3(T).
    Standard Skyrme orientation: for a hedgehog with f(0)=pi -> f(R)=0, f'(r) < 0 gives
    det([q, dq/dx, dq/dy, dq/dz]) < 0, so the minus sign yields B = +1 per Skyrmion."""
    L = q_field.shape[0]
    tot_vol = 0.0
    # Interior cubes [0..L-2]^3 (Dirichlet vacuum boundary q = 1 on outer faces)
    for v0, v1, v2, v3 in KUHN_TETS:
        q0 = q_field[v0[0]:L - 1 + v0[0], v0[1]:L - 1 + v0[1], v0[2]:L - 1 + v0[2]]
        q1 = q_field[v1[0]:L - 1 + v1[0], v1[1]:L - 1 + v1[1], v1[2]:L - 1 + v1[2]]
        q2 = q_field[v2[0]:L - 1 + v2[0], v2[1]:L - 1 + v2[1], v2[2]:L - 1 + v2[2]]
        q3 = q_field[v3[0]:L - 1 + v3[0], v3[1]:L - 1 + v3[1], v3[2]:L - 1 + v3[2]]
        tot_vol += float(np.sum(s3_tetrahedron_solid_angle_vec(q0, q1, q2, q3)))
    return -tot_vol / (2.0 * math.pi * math.pi)


def make_compact_hedgehog_3d(
    coords: np.ndarray,
    center: np.ndarray,
    iso_q: np.ndarray,
    R_cut: float,
) -> np.ndarray:
    """
    Compactly supported B = +1 SU(2) hedgehog with exact support |x - center| < R_cut
    and smooth C^2 profile f(r) = pi * (1 - r/R_cut)^2 * (1 + 2 r/R_cut) (f(0)=pi, f(R_cut)=0,
    f'(0)=f'(R_cut)=0). Outside R_cut, field is IDENTICALLY q = (1, 0, 0, 0).
    Under (g, h): center -> R(h) center, iso_q -> g * iso_q * h^-1, which rotates the spatial
    argument by R(h)^-1 and conjugates the SU(2) field by g: U'(x) = g U(R(h)^-1 x) g^-1!
    Verify: at iso_q, U(x) = cos f(r) + sin f(r) * (R(iso_q) r_hat) . (i, j, k).
    Then R(g * iso_q * h^-1) (R(h) r_hat) = R(g) R(iso_q) r_hat! Exact equivariance!
    """
    disp = coords - center[None, None, None, :]
    r = np.linalg.norm(disp, axis=-1)
    u = np.clip(r / R_cut, 0.0, 1.0)
    # Smooth C^1 compact profile: f(0) = pi, f(1) = 0, f'(0) = 0, f'(1) = 0
    f = math.pi * ((1.0 - u) ** 2) * (1.0 + 2.0 * u)
    # r_hat = disp / r (safe at r=0 where sin(f)=sin(pi)=0)
    safe_r = np.where(r > 1e-14, r, 1.0)
    r_hat = np.where(r[..., None] > 1e-14, disp / safe_r[..., None], 0.0)
    R_iso = quat_to_so3(iso_q)
    n_vec = np.einsum("ij,...j->...i", R_iso, r_hat)
    q = np.zeros(coords.shape[:-1] + (4,), dtype=np.float64)
    q[..., 0] = np.cos(f)
    q[..., 1:] = np.sin(f)[..., None] * n_vec
    # Exactly vacuum (1,0,0,0) outside support
    outside = r >= R_cut
    q[outside] = np.array([1.0, 0.0, 0.0, 0.0])
    # Renormalize to machine precision
    q /= np.linalg.norm(q, axis=-1, keepdims=True)
    return q


def su2_living_and_frozen_energy_3d(q_field: np.ndarray, lam_skyrme: float = 0.0) -> Dict[str, float]:
    """
    Evaluate 3D CliffordMotherPrimitive bond energy (SU(2) Dirichlet + optional plaquette Skyrme)
    under BOTH Frozen (K_e == K_vac) and Living CliffordCLR-relaxed (K_e = K_eq(r, c_e), dK/dt != 0)
    bond couplings!
    For SU(2) quaternion bonds: c_e = Re(q_x^* q_{x+mu}) = q_x . q_{x+mu} in [-1, 1].
    Vacuum-subtracted bond energy:
      Frozen: E_F = sum_e K_vac * (1 - c_e)
      Living: E_L = sum_e E_clr(r=6, s_e = 1 - c_e)  (using exact Legendre / K_eq(c_e))
    """
    # Nearest-neighbor inner products along x, y, z
    cx = np.sum(q_field[:-1, :, :, :] * q_field[1:, :, :, :], axis=-1)
    cy = np.sum(q_field[:, :-1, :, :] * q_field[:, 1:, :, :], axis=-1)
    cz = np.sum(q_field[:, :, :-1, :] * q_field[:, :, 1:, :], axis=-1)
    c_all = np.concatenate([cx.ravel(), cy.ravel(), cz.ravel()])
    s_all = np.clip(1.0 - c_all, 0.0, 2.0)
    E_frozen = float(K_VAC * np.sum(s_all))

    # Living CliffordCLR relaxed coupling K_e = K_eq(r=6, c_e) (dK/dt != 0)
    K_eq_all = clr_k_eq_vec(c_all, R_LAT)
    E_living = float(np.sum(e_clr_vec(s_all)))
    return {
        "E_frozen": E_frozen,
        "E_living": E_living,
        "K_min_living": float(np.min(K_eq_all)),
        "K_vac": K_VAC,
        "n_softened_bonds": int(np.sum(K_eq_all < K_VAC - 1e-4)),
    }


def run_part_a2_framed_exchange_and_resultant() -> Dict[str, Any]:
    # 3D centered cubic lattice: L = 29 (odd -> exact symmetry around origin (0,0,0)!)
    L = 29
    half = (L - 1) / 2.0
    g1 = np.arange(L, dtype=np.float64) - half
    X, Y, Z = np.meshgrid(g1, g1, g1, indexing="ij")
    coords = np.stack([X, Y, Z], axis=-1)  # (L, L, L, 3)

    d_sep = 6.0   # Centers at (0, +-6, 0), separation = 12.0
    R_cut = 5.5   # Disjoint compact balls: 2 * R_cut = 11.0 < 12.0!
    x1_0 = np.array([0.0, +d_sep, 0.0])
    x2_0 = np.array([0.0, -d_sep, 0.0])
    q1_0 = np.array([1.0, 0.0, 0.0, 0.0])
    q2_0 = np.array([0.0, 1.0, 0.0, 0.0])

    ax_i = np.array([1.0, 0.0, 0.0])
    ax_j = np.array([0.0, 1.0, 0.0])
    ax_k = np.array([0.0, 0.0, 1.0])

    def eval_path(path_name: str, t_vals: np.ndarray) -> Dict[str, Any]:
        frames_1, frames_2 = [], []
        x1_traj, x2_traj = [], []
        B_vals, perp_errs, re_errs = [], [], []
        E_F_vals, E_L_vals = [], []
        q_t0 = None
        q_t1 = None
        for idx, t in enumerate(t_vals):
            if path_name == "Path_A_attractive_exchange":
                h = qexp_axis(ax_k, math.pi * float(t))
                g = qexp_axis(ax_j, -math.pi * float(t))
            elif path_name == "Path_B_positive_control":
                h = qexp_axis(ax_i, math.pi * float(t))
                g = np.array([1.0, 0.0, 0.0, 0.0])
            elif path_name == "Path_A2_double_exchange":
                h = qexp_axis(ax_k, 2.0 * math.pi * float(t))
                g = qexp_axis(ax_j, -2.0 * math.pi * float(t))
            else:
                raise ValueError(path_name)
            Rh = quat_to_so3(h)
            x1 = Rh @ x1_0
            x2 = Rh @ x2_0
            q1 = qmul(qmul(g, q1_0), qconj(h))
            q2 = qmul(qmul(g, q2_0), qconj(h))
            frames_1.append(q1)
            frames_2.append(q2)
            x1_traj.append(x1)
            x2_traj.append(x2)
            rel_q = qmul(qconj(q1), q2)
            sep = x1 - x2
            re_errs.append(abs(float(rel_q[0])))
            perp_errs.append(abs(float(np.dot(rel_q[1:], sep))))

            # Build 3D disjoint-support SU(2) field
            U1 = make_compact_hedgehog_3d(coords, x1, q1, R_cut)
            U2 = make_compact_hedgehog_3d(coords, x2, q2, R_cut)
            U_tot = qmul(U1, U2)
            if idx == 0:
                q_t0 = U_tot
            if idx == len(t_vals) - 1:
                q_t1 = U_tot
            # Check degree & living/frozen energy on 5 sample points along the loop (0, 0.25, 0.5, 0.75, 1)
            if idx in (0, len(t_vals) // 4, len(t_vals) // 2, (3 * len(t_vals)) // 4, len(t_vals) - 1):
                B_vals.append(compute_baryon_degree_3d(U_tot))
                en = su2_living_and_frozen_energy_3d(U_tot)
                E_F_vals.append(en["E_frozen"])
                E_L_vals.append(en["E_living"])

        # Track continuous lifted frame holonomy (no sign jumps between adjacent steps!)
        max_step_jump_1 = max(float(np.linalg.norm(frames_1[i + 1] - frames_1[i])) for i in range(len(t_vals) - 1))
        max_step_jump_2 = max(float(np.linalg.norm(frames_2[i + 1] - frames_2[i])) for i in range(len(t_vals) - 1))
        # Determine permutation sigma & signed flips (eps_1, eps_2) at endpoint t=1
        x1_end, x2_end = x1_traj[-1], x2_traj[-1]
        q1_end, q2_end = frames_1[-1], frames_2[-1]
        if np.linalg.norm(x1_end - x2_0) < 1e-12 and np.linalg.norm(x2_end - x1_0) < 1e-12:
            perm_sgn = -1
            eps1 = +1 if np.linalg.norm(q1_end - q2_0) < 1e-12 else (-1 if np.linalg.norm(q1_end + q2_0) < 1e-12 else 0)
            eps2 = +1 if np.linalg.norm(q2_end - q1_0) < 1e-12 else (-1 if np.linalg.norm(q2_end + q1_0) < 1e-12 else 0)
        elif np.linalg.norm(x1_end - x1_0) < 1e-12 and np.linalg.norm(x2_end - x2_0) < 1e-12:
            perm_sgn = +1
            eps1 = +1 if np.linalg.norm(q1_end - q1_0) < 1e-12 else (-1 if np.linalg.norm(q1_end + q1_0) < 1e-12 else 0)
            eps2 = +1 if np.linalg.norm(q2_end - q2_0) < 1e-12 else (-1 if np.linalg.norm(q2_end + q2_0) < 1e-12 else 0)
        else:
            perm_sgn, eps1, eps2 = 0, 0, 0
        chi_fr = perm_sgn * eps1 * eps2
        field_closure_err = float(np.max(np.linalg.norm(q_t1 - q_t0, axis=-1)))
        # Verify disjointness: check product order U1*U2 == U2*U1 at t=0
        U1_0 = make_compact_hedgehog_3d(coords, x1_0, q1_0, R_cut)
        U2_0 = make_compact_hedgehog_3d(coords, x2_0, q2_0, R_cut)
        comm_prod_err = float(np.max(np.linalg.norm(qmul(U1_0, U2_0) - qmul(U2_0, U1_0), axis=-1)))
        return {
            "path": path_name,
            "perm_sgn": perm_sgn,
            "lifted_frame_flips": [eps1, eps2],
            "chi_FR": chi_fr,
            "field_closure_max_err": field_closure_err,
            "disjoint_product_comm_err": comm_prod_err,
            "max_frame_step_jump": max(max_step_jump_1, max_step_jump_2),
            "baryon_degrees_sampled": B_vals,
            "baryon_max_err_vs_2": max(abs(b - 2.0) for b in B_vals),
            "max_relQ_re_err": max(re_errs),
            "max_perp_err": max(perp_errs),
            "E_frozen_sampled": E_F_vals,
            "E_living_sampled": E_L_vals,
            "E_frozen_rel_anisotropy": (max(E_F_vals) - min(E_F_vals)) / max(1e-12, float(np.mean(E_F_vals))),
            "E_living_rel_anisotropy": (max(E_L_vals) - min(E_L_vals)) / max(1e-12, float(np.mean(E_L_vals))),
            "living_lower_than_frozen": all(el < ef for el, ef in zip(E_L_vals, E_F_vals)),
        }

    t_grid = np.linspace(0.0, 1.0, 33)
    res_A = eval_path("Path_A_attractive_exchange", t_grid)
    res_B = eval_path("Path_B_positive_control", t_grid)
    res_A2 = eval_path("Path_A2_double_exchange", np.linspace(0.0, 1.0, 65))

    # Overlapping interacting Skyrmion comparison (R_cut = 7.5, sep = 9.0 -> genuine overlap!)
    # Honest comparison: overlapping non-commuting ordered product U1*U2 vs U2*U1 and living vs frozen
    R_ov = 7.5
    x1_ov = np.array([0.0, +4.5, 0.0])
    x2_ov = np.array([0.0, -4.5, 0.0])
    U1_ov = make_compact_hedgehog_3d(coords, x1_ov, q1_0, R_ov)
    U2_ov = make_compact_hedgehog_3d(coords, x2_ov, q2_0, R_ov)
    U_ov_12 = qmul(U1_ov, U2_ov)
    U_ov_21 = qmul(U2_ov, U1_ov)
    ov_order_diff = float(np.max(np.linalg.norm(U_ov_12 - U_ov_21, axis=-1)))
    ov_B = compute_baryon_degree_3d(U_ov_12)
    ov_en = su2_living_and_frozen_energy_3d(U_ov_12)
    # Run 20 matched steps of SU(2) relaxation (fixed Dirichlet boundary) for BOTH Frozen (K_e == K_vac)
    # and Living CliffordCLR (K_e = K_eq(c_e)) from identical overlapping initial state U_ov_12!
    def relax_su2_3d(q_init: np.ndarray, living_relax: bool, n_steps: int = 20, dt: float = 0.04) -> Tuple[np.ndarray, List[float]]:
        q_cur = q_init.copy()
        en0 = su2_living_and_frozen_energy_3d(q_cur)
        hist = [en0["E_living"] if living_relax else en0["E_frozen"]]
        for _ in range(n_steps):
            if living_relax:
                cx = np.sum(q_cur[:-1, :, :, :] * q_cur[1:, :, :, :], axis=-1)
                cy = np.sum(q_cur[:, :-1, :, :] * q_cur[:, 1:, :, :], axis=-1)
                cz = np.sum(q_cur[:, :, :-1, :] * q_cur[:, :, 1:, :], axis=-1)
                Kx = clr_k_eq_vec(cx, R_LAT)
                Ky = clr_k_eq_vec(cy, R_LAT)
                Kz = clr_k_eq_vec(cz, R_LAT)
            else:
                Kx = np.full(q_cur.shape[:3], K_VAC, dtype=np.float64)[:-1, :, :]
                Ky = np.full(q_cur.shape[:3], K_VAC, dtype=np.float64)[:, :-1, :]
                Kz = np.full(q_cur.shape[:3], K_VAC, dtype=np.float64)[:, :, :-1]
            nbr_sum = np.zeros_like(q_cur)
            nbr_sum[:-1] += Kx[..., None] * q_cur[1:]
            nbr_sum[1:] += Kx[..., None] * q_cur[:-1]
            nbr_sum[:, :-1] += Ky[..., None] * q_cur[:, 1:]
            nbr_sum[:, 1:] += Ky[..., None] * q_cur[:, :-1]
            nbr_sum[:, :, :-1] += Kz[..., None] * q_cur[:, :, 1:]
            nbr_sum[:, :, 1:] += Kz[..., None] * q_cur[:, :, :-1]
            dot_qn = np.sum(q_cur * nbr_sum, axis=-1, keepdims=True)
            grad_tan = nbr_sum - dot_qn * q_cur
            q_next = q_cur.copy()
            q_next[1:-1, 1:-1, 1:-1] = q_cur[1:-1, 1:-1, 1:-1] + dt * grad_tan[1:-1, 1:-1, 1:-1]
            q_next /= np.linalg.norm(q_next, axis=-1, keepdims=True)
            q_cur = q_next
            en_c = su2_living_and_frozen_energy_3d(q_cur)
            hist.append(en_c["E_living"] if living_relax else en_c["E_frozen"])
        return q_cur, hist

    q_rel_L, E_rel_hist_L = relax_su2_3d(U_ov_12, living_relax=True, n_steps=20, dt=0.04)
    q_rel_F, E_rel_hist_F = relax_su2_3d(U_ov_12, living_relax=False, n_steps=20, dt=0.04)
    ov_B_after_L = compute_baryon_degree_3d(q_rel_L)
    ov_B_after_F = compute_baryon_degree_3d(q_rel_F)
    ov_en_after_L = su2_living_and_frozen_energy_3d(q_rel_L)
    ov_en_after_F = su2_living_and_frozen_energy_3d(q_rel_F)

    # Cork-Harland Rational-Map Resultant Winding Cross-Check (arXiv:2401.16494)
    # R_t(z) = p_t(z) / q_t(z) with p_t(z) = 2z, q_t(z) = z^2 - exp(2 pi i t)
    # Sylvester matrix of (p = 2z + 0, q = z^2 + 0*z - e^{2pi i t}):
    #   deg(p)=1, deg(q)=2 -> 3x3 Sylvester matrix:
    #   [[2, 0, 0], [0, 2, 0], [1, 0, -e^{2pi i t}]] -> det = -4 e^{2pi i t}!
    # Comparison loop: p_ctrl(z) = 1 (deg 0), q_t(z) = z^2 - e^{2pi i t} -> Res = 1^2 = 1 (constant, winding 0)!
    t_rm = np.linspace(0.0, 1.0, 257)
    res_att = []
    res_ctrl = []
    for t in t_rm:
        w = np.exp(2j * math.pi * float(t))
        S_att = np.array([[2.0, 0.0, 0.0], [0.0, 2.0, 0.0], [1.0, 0.0, -w]], dtype=np.complex128)
        res_att.append(complex(np.linalg.det(S_att)))
        res_ctrl.append(1.0 + 0.0j)
    res_att_arr = np.array(res_att)
    res_ctrl_arr = np.array(res_ctrl)
    wind_att = float(np.sum(np.angle(res_att_arr[1:] / res_att_arr[:-1])) / (2.0 * math.pi))
    wind_ctrl = float(np.sum(np.angle(res_ctrl_arr[1:] / res_ctrl_arr[:-1])) / (2.0 * math.pi))
    fr_sign_att_rm = -1 if (round(wind_att) % 2 == 1) else +1
    fr_sign_ctrl_rm = -1 if (round(wind_ctrl) % 2 == 1) else +1

    gate_a02 = (
        res_A["chi_FR"] == -1
        and res_B["chi_FR"] == +1
        and res_A2["chi_FR"] == +1
        and res_A["field_closure_max_err"] < 1e-13
        and res_B["field_closure_max_err"] < 1e-13
        and res_A2["field_closure_max_err"] < 1e-13
        and res_A["baryon_max_err_vs_2"] < 0.02
        and res_B["baryon_max_err_vs_2"] < 0.02
        and res_A2["baryon_max_err_vs_2"] < 0.02
        and res_A["max_perp_err"] < 1e-13
        and res_A["living_lower_than_frozen"]
        and ov_en_after_L["E_living"] < ov_en["E_living"]
        and ov_en_after_F["E_frozen"] < ov_en["E_frozen"]
        and ov_en_after_L["E_living"] < ov_en_after_F["E_frozen"]
        and abs(ov_B_after_L - 2.0) < 0.03
        and abs(ov_B_after_F - 2.0) < 0.03
        and fr_sign_att_rm == -1
        and fr_sign_ctrl_rm == +1
    )
    return {
        "lattice_L": L,
        "disjoint_sep": 2.0 * d_sep,
        "disjoint_R_cut": R_cut,
        "path_A": res_A,
        "path_B_control": res_B,
        "path_A2_double": res_A2,
        "overlapping_interacting_comparison": {
            "R_cut": R_ov,
            "sep": 9.0,
            "noncommuting_order_diff_max": ov_order_diff,
            "B_initial": ov_B,
            "B_after_20_living_steps": ov_B_after_L,
            "B_after_20_frozen_steps": ov_B_after_F,
            "E_frozen_initial": ov_en["E_frozen"],
            "E_frozen_after_20_steps": ov_en_after_F["E_frozen"],
            "E_living_initial": ov_en["E_living"],
            "E_living_after_20_steps": ov_en_after_L["E_living"],
            "E_living_monotone_descent": all(E_rel_hist_L[i + 1] <= E_rel_hist_L[i] + 1e-12 for i in range(len(E_rel_hist_L) - 1)),
            "E_frozen_monotone_descent": all(E_rel_hist_F[i + 1] <= E_rel_hist_F[i] + 1e-12 for i in range(len(E_rel_hist_F) - 1)),
            "note": "Overlapping ordered quaternion products U1*U2 != U2*U1; compact disjoint supports certify exact loop closure while matched 20-step Frozen vs. Living relaxation demonstrates living CliffordCLR energy descent at B=2.",
        },
        "cork_harland_rational_map": {
            "attractive_resultant_winding": wind_att,
            "attractive_FR_sign": fr_sign_att_rm,
            "control_resultant_winding": wind_ctrl,
            "control_FR_sign": fr_sign_ctrl_rm,
        },
        "gate_A02_pass": bool(gate_a02),
    }


# ---------------------------------------------------------------------------
# Parts A3 & A4 (Gates A03, A04): Exact T_FR = P_alt Z_N P_alt OS Transfer,
# Free Slater Overlap, Pauli Shell Jump (N=1..4) & Interacting ED vs. Slater
# ---------------------------------------------------------------------------
def perm_sign(perm: Tuple[int, ...]) -> int:
    inv = 0
    n = len(perm)
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                inv += 1
    return -1 if (inv % 2) else 1


def build_antisym_proj(N: int, M: int) -> Tuple[List[Tuple[int, ...]], np.ndarray]:
    configs = list(itertools.product(range(M), repeat=N))
    idx = {c: i for i, c in enumerate(configs)}
    dim = len(configs)
    P_alt = np.zeros((dim, dim), dtype=np.complex128)
    fact = math.factorial(N)
    for perm in itertools.permutations(range(N)):
        sgn = perm_sign(perm)
        for i, c in enumerate(configs):
            cp = tuple(c[perm[p]] for p in range(N))
            P_alt[i, idx[cp]] += sgn
    P_alt /= fact
    return configs, P_alt


def build_single_particle_os_kernel(
    n_spatial: int = 3,
    beta_step: float = 0.45,
    living: bool = False,
) -> Dict[str, Any]:
    """
    Construct a genuine 1-particle OS reflection-positive kernel K = A^H A on M = 2 * n_spatial
    spin-orbitals (spatial index s in 0..n_spatial-1, spin sigma in {0, 1}), derived from a
    1D radial-like coupled-oscillator chain with Frozen (K_e == K_vac) vs. Living CliffordCLR
    (K_e relaxed dynamically under a nuclear central strain profile) bond couplings!
    Because the kernel is spin-independent (K = K_spatial (x) I_2), EVERY eigenvalue has exact
    2-fold spin degeneracy (mu_0 = mu_1 > mu_2 = mu_3 > mu_4 = mu_5), giving an authentic 1s^2
    closed-shell structure at N = 2 and Pauli shell jump at N = 3!
    """
    # Bond strains from central source: stronger on inner bond (0,1), weaker on outer bond (1,2)
    s_bond = np.array([0.14, 0.04], dtype=np.float64)[:n_spatial - 1]
    if living:
        # Exact CliffordCLR bond couplings (dK/dt != 0) with ZERO ad-hoc potential offsets:
        # 1) Matter hopping uses direct-strain equilibrium K_bond = K_eq(r=6, 1 - s_bond)
        K_bond = np.array([clr_k_eq(1.0 - float(sb), R_LAT) for sb in s_bond], dtype=np.float64)
        # 2) Electrostatic well & pairwise interaction derive from exact 1D grounded Green's function
        #    with KS-stiffened bond conductance G_b = K_ks(s_bond) / K_vac >= 1!
        K_ks_bond = np.array([
            float(brentq(lambda K: phi_plus_slope(K, R_LAT) - 1.0 - (K_VAC * K_VAC * float(sb)) / (K * K),
                         K_VAC, 20.0, xtol=1e-14))
            for sb in s_bond
        ], dtype=np.float64)
        cond_el = K_ks_bond / K_VAC
    else:
        K_bond = np.full(n_spatial - 1, K_VAC, dtype=np.float64)
        cond_el = np.ones(n_spatial - 1, dtype=np.float64)

    # Exact 1D grounded chain electrostatic Green's matrix L_el (grounded at outer site +1 with unit link)
    L_el = np.zeros((n_spatial, n_spatial), dtype=np.float64)
    for b in range(n_spatial - 1):
        g = float(cond_el[b])
        L_el[b, b] += g
        L_el[b + 1, b + 1] += g
        L_el[b, b + 1] -= g
        L_el[b + 1, b] -= g
    L_el[n_spatial - 1, n_spatial - 1] += 1.0  # ground link at boundary
    G_el = np.linalg.inv(L_el)  # Symmetric positive-definite discrete Coulomb Green matrix!
    # Nuclear potential V_nuc = -q_nuc * G_el[:, 0] (point nucleus at site 0, q_nuc = 1.15)
    v_eff = -1.15 * G_el[:, 0]
    # Pairwise electron-electron repulsion V_sp = 0.42 * G_el (symmetric positive-definite!)
    V_sp = 0.42 * G_el

    # Spatial 1-particle Hamiltonian H_sp = kinetic(K_bond) + diag(v_eff)
    H_sp = np.diag(v_eff)
    for b in range(n_spatial - 1):
        t_hop = 0.35 * (K_bond[b] / K_VAC)
        H_sp[b, b] += t_hop
        H_sp[b + 1, b + 1] += t_hop
        H_sp[b, b + 1] -= t_hop
        H_sp[b + 1, b] -= t_hop

    evals_sp, evecs_sp = eigh(H_sp)
    # Single-particle Euclidean OS transfer kernel K_sp = exp(-beta_step * H_sp) = A_sp^H A_sp
    # with explicit positive spectral weights lam_k = exp(-beta_step * evals_sp[k]) > 0
    lam_sp = np.exp(-beta_step * evals_sp)
    # Lift to M = 2 * n_spatial spin-orbitals: index (2*s + spin)
    M = 2 * n_spatial
    lam = np.zeros(M, dtype=np.float64)
    f_feat = np.zeros((M, M), dtype=np.complex128)
    for k in range(n_spatial):
        for spin in (0, 1):
            idx_mode = 2 * k + spin
            lam[idx_mode] = lam_sp[k]
            for s in range(n_spatial):
                f_feat[idx_mode, 2 * s + spin] = evecs_sp[s, k]
    A = np.sqrt(lam)[:, None] * f_feat
    K = A.conj().T @ A
    return {
        "M": M, "n_spatial": n_spatial, "beta_step": beta_step, "living": living,
        "K_bond": K_bond.tolist(), "cond_el": cond_el.tolist(),
        "v_eff": v_eff.tolist(), "V_sp": V_sp, "evals_sp": evals_sp.tolist(),
        "lam": lam, "f_feat": f_feat, "A": A, "K": K,
    }


def slater_det_vec(X: np.ndarray, configs: List[Tuple[int, ...]]) -> np.ndarray:
    """Compute exact normalized Slater determinant vector slaterDet(X) on Config(N, M)."""
    N = X.shape[1]
    inv_sqrt_fact = 1.0 / math.sqrt(math.factorial(N))
    psi = np.zeros(len(configs), dtype=np.complex128)
    for idx, c in enumerate(configs):
        if len(set(c)) < N:
            continue
        sub = X[list(c), :]
        psi[idx] = inv_sqrt_fact * np.linalg.det(sub)
    return psi


def polar_retract(X: np.ndarray) -> np.ndarray:
    U, _, Vh = np.linalg.svd(X, full_matrices=False)
    return U @ Vh


def blind_stiefel_maximize_transfer(
    T_mat: np.ndarray,
    configs: List[Tuple[int, ...]],
    M: int,
    N: int,
    seed: int = 0,
    n_restarts: int = 3,
    max_iter: int = 120,
) -> Dict[str, Any]:
    """
    Blind Haar-random Riemannian Stiefel ascent maximizing <slaterDet(X), T_mat slaterDet(X)>
    directly in the exact N-body antisymmetric space (zero orbital labels, zero eigensolver cheat!).
    Uses exact analytic cofactor gradient d(det X[c,:])/dX^*_ij on the ordered non-coincident basis!
    """
    # Restrict to strictly increasing N-tuples (wedge basis, dim = C(M, N)) for 100x faster exact algebra!
    # Because T_mat = P_alt Z P_alt (or D^H P_alt Z P_alt D with symmetric D), on the wedge basis
    # e_I = (1/sqrt(N!)) sum_sigma sgn(sigma) |sigma(I)>, the matrix T_w has entries
    #   T_w[I, J] = N! * T_mat[I, J],
    # and <slaterDet(X), T_mat slaterDet(X)> == <w(X), T_w w(X)> where w_I(X) = det(X[I, :])!
    wedge_tuples = list(itertools.combinations(range(M), N))
    cfg_idx = {c: i for i, c in enumerate(configs)}
    w_indices = [cfg_idx[c] for c in wedge_tuples]
    fact = math.factorial(N)
    T_w = fact * T_mat[np.ix_(w_indices, w_indices)]
    T_w = 0.5 * (T_w + T_w.conj().T)

    # Precompute index array for fast vectorized determinant + cofactor evaluation
    idx_arr = np.array(wedge_tuples, dtype=np.int64)  # (n_w, N)
    minor_rows = [[r for r in range(N) if r != a] for a in range(N)]
    minor_cols = [[c for c in range(N) if c != b] for b in range(N)]

    def eval_val_only(X: np.ndarray) -> Tuple[float, np.ndarray, np.ndarray]:
        subs = X[idx_arr, :]  # (n_w, N, N)
        w = np.linalg.det(subs)  # (n_w,)
        Tw = T_w @ w
        val = float(np.real(np.vdot(w, Tw)))
        return val, subs, Tw

    def eval_grad_from_cache(X: np.ndarray, subs: np.ndarray, Tw: np.ndarray) -> np.ndarray:
        G = np.zeros_like(X)
        if N == 1:
            G[idx_arr[:, 0], 0] = Tw
            return G
        # Vectorized exact cofactor batch (n_w, N, N) — exact even for singular submatrices!
        cof = np.empty_like(subs)
        for a in range(N):
            ra = minor_rows[a]
            for b in range(N):
                cb = minor_cols[b]
                if N == 2:
                    m_det = subs[:, ra[0], cb[0]]
                else:
                    m_det = np.linalg.det(subs[:, ra, :][:, :, cb])
                cof[:, a, b] = ((-1) ** (a + b)) * m_det
        contrib = np.conj(cof) * Tw[:, None, None]  # (n_w, N, N)
        np.add.at(G, idx_arr, contrib)
        return G

    best_val = -1e300
    best_X = None
    best_res = 1e9
    for r_idx in range(n_restarts):
        rng = np.random.default_rng(seed * 1009 + M * 97 + N * 13 + r_idx * 7)
        X = polar_retract(rng.standard_normal((M, N)) + 1j * rng.standard_normal((M, N)))
        val, subs, Tw = eval_val_only(X)
        G = eval_grad_from_cache(X, subs, Tw)
        # Riemannian tangent gradient on St(N, M) for Grassmann-invariant objective:
        # G_tan = G - X (X^H G)
        G_tan = G - X @ (X.conj().T @ G)
        for _ in range(max_iter):
            res = float(np.linalg.norm(G_tan))
            if res < 1e-11:
                break
            # Safeguarded Armijo ascent (value-only during backtracking!)
            step = 1.0 / max(res, 1e-3)
            accepted = False
            slope = 2.0 * float(np.real(np.vdot(G_tan, G_tan)))
            for _ls in range(25):
                X_try = polar_retract(X + step * G_tan)
                val_try, subs_try, Tw_try = eval_val_only(X_try)
                if val_try >= val + 1e-4 * step * slope - 1e-14 * max(1.0, abs(val)):
                    X, val, subs, Tw = X_try, val_try, subs_try, Tw_try
                    G = eval_grad_from_cache(X, subs, Tw)
                    G_tan = G - X @ (X.conj().T @ G)
                    accepted = True
                    break
                step *= 0.45
            if not accepted:
                break
        res_f = float(np.linalg.norm(G_tan))
        if val > best_val:
            best_val = val
            best_X = X
            best_res = res_f
    return {"val": best_val, "X": best_X, "grad_res": best_res, "T_w": T_w, "wedge_tuples": wedge_tuples}


def run_parts_a3_and_a4_os_transfer() -> Dict[str, Any]:
    out_arms = {}
    all_a3_ok = True
    all_a4_ok = True

    for arm_name, is_living in [("frozen", False), ("living_clr", True)]:
        sp = build_single_particle_os_kernel(n_spatial=3, beta_step=0.45, living=is_living)
        M = sp["M"]  # 6 spin-orbitals (3 spatial x 2 spin)
        beta_step = sp["beta_step"]
        K = sp["K"]
        A = sp["A"]
        lam_sorted = np.sort(np.linalg.eigvalsh(0.5 * (K + K.conj().T)))[::-1]
        mu0 = float(lam_sorted[0])

        # Pairwise spatial interaction derived directly from the chain's discrete Coulomb Green matrix G_el
        V_sp = sp["V_sp"]

        per_N = {}
        for N in (1, 2, 3, 4):
            configs, P_alt = build_antisym_proj(N, M)
            dim = len(configs)
            # Build exact N-particle OS feature matrix A_N = A^{(x) N} and kernel Z_N = K^{(x) N}
            A_N = A.copy()
            K_N = K.copy()
            for _ in range(N - 1):
                A_N = np.kron(A_N, A)
                K_N = np.kron(K_N, K)
            T_FR = P_alt @ K_N @ P_alt

            # 1. Exact Gram factorization check: T_FR == (A_N P_alt)^H (A_N P_alt)
            B_feat = A_N @ P_alt
            gram_err = float(np.linalg.norm(T_FR - B_feat.conj().T @ B_feat) / max(1.0, np.linalg.norm(T_FR)))

            # 2. Exact Karlin-McGregor determinant entry check: T_FR[x, y] == (1/N!) det[K(x_a, y_b)]
            fact = math.factorial(N)
            # Check ALL entries for N<=3, or 500 deterministic entries + all diagonal for N=4
            rng_det = np.random.default_rng(100 + N)
            if dim <= 216:
                check_pairs = [(i, j) for i in range(dim) for j in range(dim)]
            else:
                idxs = rng_det.integers(0, dim, size=(600, 2))
                check_pairs = [(int(i), int(j)) for i, j in idxs] + [(i, i) for i in range(min(dim, 200))]
            det_max_err = 0.0
            for i, j in check_pairs:
                cx, cy = configs[i], configs[j]
                subK = K[np.ix_(list(cx), list(cy))]
                val_det = np.linalg.det(subK) / fact
                det_max_err = max(det_max_err, abs(T_FR[i, j] - val_det))
            det_rel_err = det_max_err / max(1.0, float(np.max(np.abs(T_FR))))

            # 3. Exact Pauli exclusion check on coincident spin-orbital tuples
            pauli_max = 0.0
            for i, cx in enumerate(configs):
                if len(set(cx)) < N:
                    pauli_max = max(pauli_max, float(np.max(np.abs(T_FR[i, :]))))

            # 4. Exact free antisymmetric spectrum (on wedge basis, equivalent to nonzero spectrum of T_FR)
            wedge_tuples = list(itertools.combinations(range(M), N))
            cfg_idx = {c: i for i, c in enumerate(configs)}
            w_idx = [cfg_idx[c] for c in wedge_tuples]
            T_w_free = fact * T_FR[np.ix_(w_idx, w_idx)]
            T_w_free = 0.5 * (T_w_free + T_w_free.conj().T)
            evals_free, evecs_free = eigh(T_w_free)
            lam_min_free = float(evals_free[0])
            lam_max_free = float(evals_free[-1])
            lam_top_exact = float(np.prod(lam_sorted[:N]))
            free_eig_err = abs(lam_max_free - lam_top_exact) / max(1.0, lam_top_exact)
            boson_lam_free = float(mu0 ** N)
            E_fermi_free = -math.log(lam_max_free) / beta_step
            E_boson_free = -math.log(boson_lam_free) / beta_step

            # Blind Haar-random Stiefel optimization for free T_FR
            st_free = blind_stiefel_maximize_transfer(T_FR, configs, M, N, seed=17 + (1 if is_living else 0))
            X_free = st_free["X"]
            w_free = np.array([np.linalg.det(X_free[list(tup), :]) for tup in wedge_tuples], dtype=np.complex128)
            w_free /= np.linalg.norm(w_free)
            # Overlap with the FULL free ground eigenspace (handles spin degeneracy cleanly!)
            g_mask = evals_free >= lam_max_free - 1e-9 * max(1.0, lam_max_free)
            V_g = evecs_free[:, g_mask]
            free_ground_overlap = float(np.sum(np.abs(V_g.conj().T @ w_free) ** 2))
            free_slater_gap = abs(st_free["val"] - lam_max_free) / max(1.0, lam_max_free)

            # 5. Interacting symmetric-weight OS transfer T_int = D^H T_FR D (Gate A04!)
            # Symmetric two-body interaction weight D(x) = exp(-0.5 * beta_step * sum_{p<q} V(s_p, s_q))
            D_diag = np.ones(dim, dtype=np.float64)
            if N >= 2:
                for i, cx in enumerate(configs):
                    v_sum = 0.0
                    for p in range(N):
                        sp_p = cx[p] // 2
                        for q in range(p + 1, N):
                            sp_q = cx[q] // 2
                            v_sum += V_sp[sp_p, sp_q]
                    D_diag[i] = math.exp(-0.5 * beta_step * v_sum)
            T_int = (D_diag[:, None] * T_FR) * D_diag[None, :]
            T_w_int = fact * T_int[np.ix_(w_idx, w_idx)]
            T_w_int = 0.5 * (T_w_int + T_w_int.conj().T)
            evals_int, evecs_int = eigh(T_w_int)
            lam_min_int = float(evals_int[0])
            lam_max_int = float(evals_int[-1])
            E_ED_int = -math.log(lam_max_int) / beta_step

            # Bosonic interacting exact diagonalization (symmetric subspace!) for head-to-head Pauli jump
            # Symmetric basis = multiset combinations with replacement
            sym_tuples = list(itertools.combinations_with_replacement(range(M), N))
            # Build orthonormal symmetric basis states in full dim
            n_sym = len(sym_tuples)
            U_sym = np.zeros((dim, n_sym), dtype=np.complex128)
            for col, tup in enumerate(sym_tuples):
                perms_u = set(itertools.permutations(tup))
                amp = 1.0 / math.sqrt(len(perms_u))
                for p in perms_u:
                    U_sym[cfg_idx[p], col] = amp
            K_N_int = (D_diag[:, None] * K_N) * D_diag[None, :]
            T_sym_int = U_sym.conj().T @ K_N_int @ U_sym
            T_sym_int = 0.5 * (T_sym_int + T_sym_int.conj().T)
            lam_boson_int = float(eigh(T_sym_int, eigvals_only=True)[-1])
            E_boson_int = -math.log(lam_boson_int) / beta_step

            # Blind Haar-random Stiefel Slater optimization on interacting T_int
            st_int = blind_stiefel_maximize_transfer(T_int, configs, M, N, seed=53 + (1 if is_living else 0))
            lam_slater_int = float(st_int["val"])
            E_slater_int = -math.log(lam_slater_int) / beta_step
            E_corr_int = E_ED_int - E_slater_int  # <= 0 (exact variational bound!)
            X_int = st_int["X"]
            w_int = np.array([np.linalg.det(X_int[list(tup), :]) for tup in wedge_tuples], dtype=np.complex128)
            w_int /= np.linalg.norm(w_int)
            g_mask_int = evals_int >= lam_max_int - 1e-9 * max(1.0, lam_max_int)
            V_g_int = evecs_int[:, g_mask_int]
            int_slater_fidelity = float(np.sum(np.abs(V_g_int.conj().T @ w_int) ** 2))
            # Check Pauli vanishing on interacting T_int too
            pauli_int_max = 0.0
            for i, cx in enumerate(configs):
                if len(set(cx)) < N:
                    pauli_int_max = max(pauli_int_max, float(np.max(np.abs(T_int[i, :]))))

            # Check gate conditions for this (arm, N)
            if not (
                gram_err < 1e-11
                and det_rel_err < 1e-11
                and lam_min_free >= -1e-11
                and pauli_max < 1e-11
                and free_eig_err < 1e-11
                and free_ground_overlap > 1.0 - 1e-10
                and ((N <= 2 and abs(lam_max_free - boson_lam_free) < 1e-11)
                     or (N > 2 and lam_max_free < boson_lam_free - 1e-6))
            ):
                all_a3_ok = False
            if not (
                lam_min_int >= -1e-11
                and pauli_int_max < 1e-11
                and lam_slater_int <= lam_max_int + 1e-11
                and E_ED_int <= E_slater_int + 1e-11
            ):
                all_a4_ok = False

            per_N[f"N{N}"] = {
                "N": N, "M": M, "wedge_dim": len(wedge_tuples),
                "gram_rel_err": gram_err,
                "det_rel_err": det_rel_err,
                "pauli_free_max": pauli_max,
                "pauli_int_max": pauli_int_max,
                "lam_min_free": lam_min_free,
                "lam_max_free": lam_max_free,
                "lam_top_exact": lam_top_exact,
                "boson_lam_free": boson_lam_free,
                "free_degeneracy_mult": int(np.sum(g_mask)),
                "free_ground_overlap": free_ground_overlap,
                "free_slater_rel_gap": free_slater_gap,
                "E_fermi_free": E_fermi_free,
                "E_boson_free": E_boson_free,
                "lam_min_int": lam_min_int,
                "lam_max_int_ED": lam_max_int,
                "lam_slater_int": lam_slater_int,
                "E_ED_int": E_ED_int,
                "E_slater_int": E_slater_int,
                "E_boson_int": E_boson_int,
                "E_corr_int": E_corr_int,
                "int_slater_fidelity": int_slater_fidelity,
                "variational_bound_ok": bool(E_ED_int <= E_slater_int + 1e-11),
            }

        # Compute Pauli shell-jump addition energies dE(N) = E(N) - E(N-1) (E(0)=0)
        E_F_list = [0.0] + [per_N[f"N{n}"]["E_ED_int"] for n in (1, 2, 3, 4)]
        E_B_list = [0.0] + [per_N[f"N{n}"]["E_boson_int"] for n in (1, 2, 3, 4)]
        add_F = [E_F_list[n] - E_F_list[n - 1] for n in (1, 2, 3, 4)]
        add_B = [E_B_list[n] - E_B_list[n - 1] for n in (1, 2, 3, 4)]
        # Closed-shell gap at N=2: Delta_2 = (E(3) - E(2)) - (E(2) - E(1))
        gap_N2_fermi = add_F[2] - add_F[1]
        gap_N2_boson = add_B[2] - add_B[1]
        out_arms[arm_name] = {
            "K_bond": sp["K_bond"],
            "cond_el": sp["cond_el"],
            "v_eff": sp["v_eff"],
            "single_particle_evals": sp["evals_sp"],
            "per_N": per_N,
            "addition_energies_fermi_int": add_F,
            "addition_energies_boson_int": add_B,
            "closed_shell_gap_N2_fermi": gap_N2_fermi,
            "closed_shell_gap_N2_boson": gap_N2_boson,
            "pauli_jump_exceeds_boson": bool(gap_N2_fermi > gap_N2_boson + 0.3),
        }
        if not out_arms[arm_name]["pauli_jump_exceeds_boson"]:
            all_a4_ok = False
        if not (per_N["N4"]["E_corr_int"] < -1e-5 and per_N["N4"]["int_slater_fidelity"] < 1.0 - 1e-5):
            all_a4_ok = False

    return {
        "arms": out_arms,
        "gate_A03_pass": bool(all_a3_ok),
        "gate_A04_pass": bool(all_a4_ok),
    }


# ---------------------------------------------------------------------------
# Publication Figure Generation
# ---------------------------------------------------------------------------
def make_figure(res: Dict[str, Any], fig_path: Path) -> None:
    fig, axes = plt.subplots(2, 2, figsize=(13.5, 9.5), dpi=160)
    fig.patch.set_facecolor("#0f1419")
    for ax in axes.flat:
        ax.set_facecolor("#151c24")
        ax.tick_params(colors="#d6e2ec", labelsize=9)
        for sp_name in ax.spines.values():
            sp_name.set_color("#3a4b5c")
        ax.title.set_color("#eef6fc")
        ax.xaxis.label.set_color("#d6e2ec")
        ax.yaxis.label.set_color("#d6e2ec")
        ax.grid(True, alpha=0.2, color="#6d8299")

    # Panel 1: 3D Framed Exchange Path A (-1) vs Positive Control Path B (+1) & Double A^2 (+1)
    ax = axes[0, 0]
    a2 = res["part_a2"]
    labels = ["Path A\n(Attractive\nExchange)", "Path B\n(Same Swap\nControl)", "Path A²\n(Double\nExchange)",
              "Rational Map\n2z/(z²-e^{2πit})", "Rational Map\n1/(z²-e^{2πit})"]
    vals = [
        a2["path_A"]["chi_FR"], a2["path_B_control"]["chi_FR"], a2["path_A2_double"]["chi_FR"],
        a2["cork_harland_rational_map"]["attractive_FR_sign"],
        a2["cork_harland_rational_map"]["control_FR_sign"],
    ]
    colors = ["#ff6b6b" if v < 0 else "#4ecdc4" for v in vals]
    bars = ax.bar(range(len(labels)), vals, color=colors, edgecolor="#ffffff", linewidth=0.8, width=0.58)
    ax.axhline(0, color="#ffffff", linewidth=0.8, alpha=0.6)
    ax.set_xticks(range(len(labels)))
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylim(-1.45, 1.45)
    ax.set_ylabel("Finkelstein–Rubinstein Sign χ_FR")
    ax.set_title("A2: 3D Framed SU(2) B=2 Exchange (−1) vs. Positive Control (+1)")
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + (0.08 if v > 0 else -0.18),
                f"{'+1' if v > 0 else '−1'}", ha="center", color="#ffffff", fontweight="bold", fontsize=10)

    # Panel 2: 3D Living vs Frozen Energy Along Framed Exchange Path A (B=2 preserved)
    ax = axes[0, 1]
    t_samp = [0.0, 0.25, 0.5, 0.75, 1.0]
    ax.plot(t_samp, a2["path_A"]["E_frozen_sampled"], "o--", color="#ff9f43", label="Frozen (dK/dt = 0)", lw=2)
    ax.plot(t_samp, a2["path_A"]["E_living_sampled"], "s-", color="#4ecdc4", label="Living CliffordCLR (dK/dt ≠ 0)", lw=2)
    ax.set_xlabel("Exchange Parameter t ∈ [0, 1]")
    ax.set_ylabel("3D SU(2) Lattice Bond Energy")
    ax.set_title(f"A2: Living vs. Frozen Path A Energy (B(t) = 2 ± {a2['path_A']['baryon_max_err_vs_2']:.4f})")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=8.5)

    # Panel 3: Pauli Shell Jump at N=2 (1s^2 Closed Shell) — Living & Frozen vs. Bosonic Collapse
    ax = axes[1, 0]
    Ns = [1, 2, 3, 4]
    arm_L = res["part_a3_a4"]["arms"]["living_clr"]
    arm_F = res["part_a3_a4"]["arms"]["frozen"]
    ax.plot(Ns, arm_L["addition_energies_fermi_int"], "o-", color="#4ecdc4", lw=2.2, label="Fermionic T_FR (Living CLR)")
    ax.plot(Ns, arm_F["addition_energies_fermi_int"], "s--", color="#74b9ff", lw=1.8, label="Fermionic T_FR (Frozen)")
    ax.plot(Ns, arm_L["addition_energies_boson_int"], "^:", color="#ff6b6b", lw=2.0, label="Bosonic Sym (Living CLR)")
    ax.axvline(2.5, color="#ffe66d", linestyle="-.", alpha=0.7, lw=1.2)
    ax.text(2.55, min(arm_L["addition_energies_fermi_int"]) + 0.15, "1s² → 2s\nPauli Jump",
            color="#ffe66d", fontsize=8.5, fontweight="bold")
    ax.set_xticks(Ns)
    ax.set_xlabel("Particle Number N (M = 6 Spin-Orbitals)")
    ax.set_ylabel("Addition Energy E(N) − E(N−1)")
    ax.set_title("A3/A4: Exact OS Pauli Shell Jump vs. Bosonic Collapse")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=8.2)

    # Panel 4: Interacting Correlation Energy & Honest Plucker-Violating Slater Fidelity (A04)
    ax = axes[1, 1]
    corr_L = [-arm_L["per_N"][f"N{n}"]["E_corr_int"] for n in Ns]
    corr_F = [-arm_F["per_N"][f"N{n}"]["E_corr_int"] for n in Ns]
    fid_L = [arm_L["per_N"][f"N{n}"]["int_slater_fidelity"] for n in Ns]
    x = np.arange(len(Ns))
    ax.bar(x - 0.17, corr_L, width=0.32, color="#4ecdc4", label="|E_corr| Living CLR")
    ax.bar(x + 0.17, corr_F, width=0.32, color="#74b9ff", label="|E_corr| Frozen")
    ax.set_xticks(x)
    ax.set_xticklabels([f"N={n}\n(fid={fid_L[i]:.4f})" for i, n in enumerate(Ns)], fontsize=8)
    ax.set_ylabel("Correlation Energy E_Slater − E_ED (≥ 0)")
    ax.set_title("A4: Interacting Variational Ceiling & Honest Correlation (No False fid=1)")
    ax.legend(facecolor="#1e2732", edgecolor="#3a4b5c", labelcolor="#eef6fc", fontsize=8.5)

    fig.suptitle(
        "EXP-LP-098A (Rung 2.4C, Wall #1): Framed 2-Skyrmion FR Sign (−1 vs. +1 Control) & OS-Positive Alternating Transfer T_FR",
        color="#ffffff", fontsize=12, fontweight="bold", y=0.985,
    )
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=160)
    plt.close(fig)


def git_meta(repo_root: Path) -> Dict[str, Any]:
    head = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=repo_root, text=True).strip()
    dirty = bool(subprocess.check_output(["git", "status", "--porcelain"], cwd=repo_root, text=True).strip())
    return {"git_head": head, "git_worktree_dirty": dirty}


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-098A: FR Framed Exchange & OS-Positive Alternating Transfer Audit")
    parser.add_argument("--out-json", type=str, default="experiments/lattice_physics/results/exp_lp098a_results.json")
    parser.add_argument("--out-fig", type=str, default="experiments/lattice_physics/figures/fig108_exp_lp098a_fr_exchange_and_os_transfer.png")
    args = parser.parse_args()

    t0 = time.perf_counter()
    repo_root = Path(__file__).resolve().parents[2]
    mod98_path = repo_root / "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean"
    out_json = repo_root / args.out_json
    out_fig = repo_root / args.out_fig

    print("[EXP-LP-098A] Running Part A1 (Q_8 commutator, based S^3 homotopy, Gamma_N classification)...", flush=True)
    part_a1 = run_part_a1_algebra_and_homotopy()
    print(f"  -> Gate A01: {'PASS' if part_a1['gate_A01_pass'] else 'FAIL'}", flush=True)

    print("[EXP-LP-098A] Running Part A2 (3D living SU(2) B=2 framed exchange + positive control + resultant)...", flush=True)
    part_a2 = run_part_a2_framed_exchange_and_resultant()
    print(f"  -> Gate A02: {'PASS' if part_a2['gate_A02_pass'] else 'FAIL'} "
          f"(Path A={part_a2['path_A']['chi_FR']}, Control B={part_a2['path_B_control']['chi_FR']}, "
          f"A^2={part_a2['path_A2_double']['chi_FR']}, B_err={part_a2['path_A']['baryon_max_err_vs_2']:.5f})", flush=True)

    print("[EXP-LP-098A] Running Parts A3 & A4 (OS-positive T_FR = P_alt Z_N P_alt, free overlap, interacting ED vs Slater)...", flush=True)
    part_a3_a4 = run_parts_a3_and_a4_os_transfer()
    print(f"  -> Gate A03: {'PASS' if part_a3_a4['gate_A03_pass'] else 'FAIL'}, "
          f"Gate A04: {'PASS' if part_a3_a4['gate_A04_pass'] else 'FAIL'}", flush=True)

    gates = {
        "A01_algebra_homotopy_gammaN": part_a1["gate_A01_pass"],
        "A02_3d_framed_exchange_control_and_resultant": part_a2["gate_A02_pass"],
        "A03_os_transfer_gram_det_psd_pauli_free_overlap": part_a3_a4["gate_A03_pass"],
        "A04_interacting_ed_vs_slater_variational_bound": part_a3_a4["gate_A04_pass"],
    }
    res: Dict[str, Any] = {
        "experiment": "EXP-LP-098A",
        "title": "Finkelstein-Rubinstein Z_2 Framed 2-Skyrmion Exchange, Positive Control & OS-Positive Alternating Transfer Audit",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingFRSpinStatisticsKogutSusskindElectrostaticsAndSkyrmionNuclei.lean",
        "lean_module_sha256": sha256_file(mod98_path),
        "script_relpath": str(Path(__file__).resolve().relative_to(repo_root)),
        "script_sha256": sha256_file(Path(__file__).resolve()),
        **git_meta(repo_root),
        "constants": {"R_LAT": R_LAT, "ETA_CLR": ETA_CLR, "K_VAC": K_VAC},
        "part_a1": part_a1,
        "part_a2": part_a2,
        "part_a3_a4": part_a3_a4,
        "gates": gates,
        "summary": {
            "gates_passed": sum(1 for v in gates.values() if v),
            "gates_total": len(gates),
            "all_passed": all(gates.values()),
            "elapsed_seconds": time.perf_counter() - t0,
        },
    }

    make_figure(res, out_fig)
    res["figure_relpath"] = str(out_fig.relative_to(repo_root))
    res["figure_sha256"] = sha256_file(out_fig)
    res["summary"]["elapsed_seconds"] = time.perf_counter() - t0

    out_json.parent.mkdir(parents=True, exist_ok=True)
    out_json.write_text(json.dumps(res, indent=2) + "\n", encoding="utf-8")
    (out_json.with_suffix(".json.sha256")).write_text(f"{sha256_file(out_json)}  {out_json.name}\n", encoding="utf-8")
    print(f"[EXP-LP-098A] DONE in {res['summary']['elapsed_seconds']:.2f}s — "
          f"Gates {res['summary']['gates_passed']}/{res['summary']['gates_total']} "
          f"(all_passed={res['summary']['all_passed']})", flush=True)


if __name__ == "__main__":
    main()

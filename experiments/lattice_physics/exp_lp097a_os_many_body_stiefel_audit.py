#!/usr/bin/env python3
"""
EXP-LP-097A (Rung 2.4B, Track A): Exact Finite-Hilbert Many-Body Osterwalder-Schrader
Transfer-Matrix Audit, CAR/Slater-Condon Recovery, Pauli Shell Jumps & Living CliffordCLR Controls.

Strictly aligned with Lean 4 Module 97 (Parts 1, 2, and 5):
  Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean

Zero AI, zero neural networks, zero hard-coded orbital filling rules.
All computations are exact finite-dimensional linear algebra, deterministic Stiefel Riemannian
ascent/descent from Haar-random frames, and exact CliffordCLR ODE/equilibrium controls.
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
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import ive

# ---------------------------------------------------------------------------
# Exact Living CliffordCLR Constitutive Physics (Modules 93, 94, 95, 97)
# ---------------------------------------------------------------------------
R_LAT = 6.0
ETA_CLR = 1.0


def r_u1(K: float) -> float:
    if K <= 1e-12:
        return 0.5 * K
    return float(ive(1, K) / ive(0, K))


def r_su2(K: float) -> float:
    if K <= 1e-12:
        return 0.5 * K
    return float(ive(2, 2.0 * K) / ive(1, 2.0 * K))


def r_plus(K: float) -> float:
    if K <= 1e-12:
        return 0.5 * K
    return (r_u1(K) + 2.0 * r_su2(K)) / 3.0


def phi_plus_slope(r: float, K: float) -> float:
    if K <= 1e-10:
        return (4.0 / r) * (1.0 + (11.0 / 72.0) * K * K)
    return (2.0 * K) / (r * r_plus(K))


K_VAC = float(brentq(lambda K: r_plus(K) - 2.0 * K / R_LAT, 0.1, 10.0, xtol=1e-15))
S_MELT = 1.0 - 4.0 / R_LAT  # 1/3 for r = 6
B_BAG, _ = quad(lambda K: 1.0 - phi_plus_slope(R_LAT, K), 0.0, K_VAC, epsabs=1e-14, epsrel=1e-14)


def clr_k_eq(r: float, c: float) -> float:
    c_crit = 4.0 / r
    if c <= c_crit:
        return 0.0
    if abs(c - 1.0) < 1e-15 and r == R_LAT:
        return K_VAC
    return float(brentq(lambda K: c * r_plus(K) - 2.0 * K / r, 1e-12, 20.0, xtol=1e-15))


def clr_drift_plus(eta: float, r: float, c: float, K: float) -> float:
    return eta * (c * r_plus(K) - (2.0 / r) * K)


def clr_e_clr(r: float, s: float) -> float:
    """Exact relaxed bond energy E_clr(r, s) = int_0^s K_eq(r, 1 - t) dt."""
    if s <= 0.0:
        return 0.0
    if s >= 1.0 - 4.0 / r:
        return float(B_BAG if r == R_LAT else quad(lambda K: 1.0 - phi_plus_slope(r, K), 0.0, clr_k_eq(r, 1.0))[0])
    # Exact Legendre relation: E_clr(r, s) = K_eq(1-s)*s + int_{K_eq(1-s)}^{K_vac} (1 - phi_slope(K)) dK
    K_s = clr_k_eq(r, 1.0 - s)
    K_v = K_VAC if r == R_LAT else clr_k_eq(r, 1.0)
    val, _ = quad(lambda K: 1.0 - phi_plus_slope(r, K), K_s, K_v, epsabs=1e-14, epsrel=1e-14)
    return float(K_s * s + val)


def clr_softening_excess(r: float, s: float) -> float:
    """D(s) = K_vac * s - E_clr(r, s) >= 0 (Module 94/97)."""
    K_v = K_VAC if r == R_LAT else clr_k_eq(r, 1.0)
    return float(K_v * s - clr_e_clr(r, s))


def clr_free_energy_bond(r: float, s: float, K: float) -> float:
    """Off-equilibrium bond free energy F(K; s) = int_0^K (phi_slope(u) - (1 - s)) du + B_bag."""
    K_v = K_VAC if r == R_LAT else clr_k_eq(r, 1.0)
    # Shift by +B_bag so F(0; s) = B_bag and F(K_vac; 0) = 0, matching E_clr(r, s) at K = K_eq(1-s).
    # Equivalently: F(K; s) = K * s + int_K^{K_vac} (1 - phi_slope(u)) du.
    val, _ = quad(lambda u: 1.0 - phi_plus_slope(r, u), K, K_v, epsabs=1e-14, epsrel=1e-14)
    return float(K * s + val)


# ---------------------------------------------------------------------------
# Permutation Utilities & Exact S_N Projectors
# ---------------------------------------------------------------------------
def perm_sign(perm: Tuple[int, ...]) -> int:
    n = len(perm)
    inv = 0
    for i in range(n):
        for j in range(i + 1, n):
            if perm[i] > perm[j]:
                inv += 1
    return -1 if (inv % 2) else 1


def build_perm_matrices(N: int, M: int) -> Tuple[List[Tuple[Tuple[int, ...], int, np.ndarray]], np.ndarray, np.ndarray]:
    """Build exact left S_N permutation matrices U_sigma on Config(N, M) = {0..M-1}^N."""
    configs = list(itertools.product(range(M), repeat=N))
    cfg_idx = {c: i for i, c in enumerate(configs)}
    dim = len(configs)
    perms_data = []
    P_sym = np.zeros((dim, dim), dtype=np.complex128)
    P_anti = np.zeros((dim, dim), dtype=np.complex128)
    fact = math.factorial(N)
    for perm in itertools.permutations(range(N)):
        sgn = perm_sign(perm)
        U = np.zeros((dim, dim), dtype=np.complex128)
        for i, c in enumerate(configs):
            # Left action (Module 97): (U_sigma psi)(x) = psi(x o sigma)
            c_perm = tuple(c[perm[p]] for p in range(N))
            U[i, cfg_idx[c_perm]] = 1.0
        perms_data.append((perm, sgn, U))
        P_sym += U
        P_anti += sgn * U
    P_sym /= fact
    P_anti /= fact
    return perms_data, P_sym, P_anti


# ---------------------------------------------------------------------------
# Part A1 — Connected Stoquastic Positive-Transfer Witness (No-Go Wall #1)
#           & Exact N-Particle OS Reflection Positivity / Gram Isometry
# ---------------------------------------------------------------------------
def run_part_a1_os_and_nogo_wall1() -> Dict[str, Any]:
    """
    Constructs genuine N-particle Euclidean transfer matrices directly from strictly positive
    local Trotter factors (NOT postulating exp(-a H) circularly), under BOTH Frozen (dK/dt = 0)
    and Living CliffordCLR-relaxed (dK/dt != 0) bond couplings K_e.
    """
    cases = []
    for N, M_site in [(2, 3), (3, 3), (2, 4)]:
        perms_data, P_sym, P_anti = build_perm_matrices(N, M_site)
        configs = list(itertools.product(range(M_site), repeat=N))
        dim = len(configs)

        # Verify S_N projector algebra (Hermiticity, idempotence, mutual orthogonality)
        proj_herm_err = max(
            float(np.linalg.norm(P_sym - P_sym.conj().T)),
            float(np.linalg.norm(P_anti - P_anti.conj().T)),
        )
        proj_idem_err = max(
            float(np.linalg.norm(P_sym @ P_sym - P_sym)),
            float(np.linalg.norm(P_anti @ P_anti - P_anti)),
        )
        proj_orth_err = float(np.linalg.norm(P_sym @ P_anti))

        # 1. N-particle OS kernel Z_N = (Z_1)^{\otimes N} with positive spectral weights lam_a >= 0
        rng = np.random.default_rng(1000 + 10 * N + M_site)
        n_modes = M_site + 1
        lam_1 = np.array([0.85, 0.45, 0.22, 0.11, 0.05][:n_modes], dtype=np.float64)
        f_1 = rng.standard_normal((n_modes, M_site)) + 1j * rng.standard_normal((n_modes, M_site))
        # Single-particle feature matrix A_1[alpha, x] = sqrt(lam_alpha) * f_alpha(x)
        A_1 = np.sqrt(lam_1)[:, None] * f_1
        Z_1 = A_1.conj().T @ A_1
        # N-particle feature matrix A_N = A_1^{\otimes N}, Z_N = Z_1^{\otimes N}
        A_N = A_1.copy()
        Z_N = Z_1.copy()
        for _ in range(N - 1):
            A_N = np.kron(A_N, A_1)
            Z_N = np.kron(Z_N, Z_1)
        gram_err = float(np.linalg.norm(Z_N - A_N.conj().T @ A_N))
        Z_evals = np.linalg.eigvalsh(0.5 * (Z_N + Z_N.conj().T))
        os_min_eig = float(np.min(Z_evals))
        os_comm_err = max(float(np.linalg.norm(U @ Z_N - Z_N @ U)) for _, _, U in perms_data)
        # Projected OS kernels remain PSD
        os_sym_min = float(np.min(np.linalg.eigvalsh(0.5 * (P_sym @ Z_N @ P_sym + (P_sym @ Z_N @ P_sym).conj().T))))
        os_anti_min = float(np.min(np.linalg.eigvalsh(0.5 * (P_anti @ Z_N @ P_anti + (P_anti @ Z_N @ P_anti).conj().T))))

        # 2. Connected strictly positive local Trotter transfer matrix (Frozen vs Living K_e)
        # Ring/chain bonds with symmetric nuclear attraction at site 0 & positive pair repulsion.
        # Local single-particle step factor t_loc(x, y; K): strictly positive symmetric kernel
        # built directly from positive nearest-neighbor Clifford bond weights exp(beta * K_edge)
        # composed two sub-steps (t_step = t_half @ t_half) so every entry is strictly > 0!
        arm_results = {}
        for arm_name, living_flag in [("frozen", False), ("living_clr", True)]:
            # Edge strains from a symmetric dipole/central site-0 potential
            s_edges = np.array([0.12 if e == 0 else 0.04 for e in range(M_site)], dtype=np.float64)
            K_edges = np.array(
                [clr_k_eq(R_LAT, 1.0 - s) if living_flag else K_VAC for s in s_edges],
                dtype=np.float64,
            )
            dt_trot = 0.20
            # Positive symmetric 1-body local hopping factor (1-step Boltzmann transfer on ring)
            t_half = np.eye(M_site, dtype=np.float64) * 1.0
            for e in range(M_site):
                u, v = e, (e + 1) % M_site
                hop_w = dt_trot * (0.25 * K_edges[e])
                t_half[u, v] += hop_w
                t_half[v, u] += hop_w
            # Compose M_site//2 + 1 local positive steps so kernel is strictly entrywise positive everywhere
            t_1 = np.linalg.matrix_power(t_half, max(2, M_site))
            # Positive diagonal Boltzmann weights D_V(x) = exp(-0.5 * dt_trot * V(x))
            # V(x) = sum_p V_site(x_p) + sum_{p<q} V_pair(x_p, x_q), symmetric under S_N
            v_site = np.array([-0.8 if x == 0 else (-0.2 if x == 1 else 0.15 * x) for x in range(M_site)])
            diag_w = np.zeros(dim, dtype=np.float64)
            for idx, cfg in enumerate(configs):
                v_tot = sum(v_site[p] for p in cfg)
                for p in range(N):
                    for q in range(p + 1, N):
                        dist = min(abs(cfg[p] - cfg[q]), M_site - abs(cfg[p] - cfg[q]))
                        v_tot += 0.65 / (1.0 + dist)
                diag_w[idx] = math.exp(-0.5 * dt_trot * v_tot)
            T_free = t_1.copy()
            for _ in range(N - 1):
                T_free = np.kron(T_free, t_1)
            # Symmetric positive local Trotter transfer T_N = D_V * (t_1^{\otimes N}) * D_V
            T_N = (diag_w[:, None] * T_free) * diag_w[None, :]

            sym_err = float(np.linalg.norm(T_N - T_N.T))
            m_floor = float(np.min(T_N))
            cov_err = max(float(np.linalg.norm(U @ T_N - T_N @ U)) for _, _, U in perms_data)

            # Full spectrum (real symmetric)
            evals, evecs = np.linalg.eigh(T_N)
            lam_max = float(evals[-1])
            v_max = evecs[:, -1].astype(np.complex128)
            eig_res_max = float(np.linalg.norm(T_N @ v_max - lam_max * v_max))
            # Check No-Go Wall #1: ground state MUST be purely Bosonic (P_sym v = v, P_anti v = 0)
            boson_proj_err = float(np.linalg.norm(P_sym @ v_max - v_max))
            fermion_comp_of_gs = float(np.linalg.norm(P_anti @ v_max))

            # Construct exact orthonormal bases for Sym^N and Anti^N
            ev_s, U_s = np.linalg.eigh(0.5 * (P_sym + P_sym.conj().T))
            Q_sym = U_s[:, ev_s > 0.5]
            ev_a, U_a = np.linalg.eigh(0.5 * (P_anti + P_anti.conj().T))
            Q_anti = U_a[:, ev_a > 0.5]

            T_sym_red = Q_sym.conj().T @ T_N @ Q_sym
            T_anti_red = Q_anti.conj().T @ T_N @ Q_anti
            ev_sym_sec, vec_sym_sec = np.linalg.eigh(0.5 * (T_sym_red + T_sym_red.conj().T))
            ev_anti_sec, vec_anti_sec = np.linalg.eigh(0.5 * (T_anti_red + T_anti_red.conj().T))

            lam_boson = float(ev_sym_sec[-1])
            lam_fermion = float(ev_anti_sec[-1])
            psi_ferm = Q_anti @ vec_anti_sec[:, -1]
            psi_ferm /= np.linalg.norm(psi_ferm)
            # Verify psi_ferm is a genuine eigenstate of T_N in the surviving signed sector!
            ferm_eig_res = float(np.linalg.norm(T_N @ psi_ferm - lam_fermion * psi_ferm))
            ferm_anti_err = float(np.linalg.norm(P_anti @ psi_ferm - psi_ferm))

            # Exact Module 97 No-Go Wall #1 quantitative penalty inequality:
            # <|psi|, T_N |psi|> - Re <psi, T_N psi> >= 2 m ||psi||^2 > 0
            abs_psi = np.abs(psi_ferm)
            lhs_penalty = float(np.real(np.vdot(abs_psi, T_N @ abs_psi) - np.vdot(psi_ferm, T_N @ psi_ferm)))
            rhs_lower_bound = float(2.0 * m_floor * np.sum(np.abs(psi_ferm) ** 2))
            spectral_gap = lam_boson - lam_fermion
            # Effective energy gap Delta E = -(1/dt) * log(lam_fermion / lam_boson)
            eff_energy_gap = -(1.0 / dt_trot) * math.log(lam_fermion / lam_boson) if lam_fermion > 0 else float("inf")

            arm_results[arm_name] = {
                "K_edges": [float(k) for k in K_edges],
                "T_sym_err": sym_err,
                "T_cov_err": cov_err,
                "m_floor": m_floor,
                "lam_max_full": lam_max,
                "lam_boson_top": lam_boson,
                "lam_fermion_top": lam_fermion,
                "spectral_gap_boson_minus_fermion": spectral_gap,
                "eff_energy_gap_fermion_minus_boson": eff_energy_gap,
                "gs_eig_res": eig_res_max,
                "gs_boson_proj_err": boson_proj_err,
                "gs_fermion_norm": fermion_comp_of_gs,
                "fermion_surviving_eig_res": ferm_eig_res,
                "fermion_antisym_err": ferm_anti_err,
                "nogo_penalty_lhs": lhs_penalty,
                "nogo_penalty_rhs_2m": rhs_lower_bound,
                "nogo_penalty_margin": lhs_penalty - rhs_lower_bound,
                "dim_sym": int(Q_sym.shape[1]),
                "dim_anti": int(Q_anti.shape[1]),
            }

        cases.append({
            "N": N, "M_site": M_site, "dim_full": dim,
            "proj_herm_err": proj_herm_err,
            "proj_idem_err": proj_idem_err,
            "proj_orth_err": proj_orth_err,
            "os_gram_err": gram_err,
            "os_min_eig": os_min_eig,
            "os_comm_err": os_comm_err,
            "os_sym_min_eig": os_sym_min,
            "os_anti_min_eig": os_anti_min,
            "arms": arm_results,
        })
    return {"cases": cases}


# ---------------------------------------------------------------------------
# Part A2 — General-M CAR Fock Space & Exact 1-Body / 2-Body Slater-Condon
# ---------------------------------------------------------------------------
def build_car_operators(M: int) -> Tuple[List[np.ndarray], List[np.ndarray]]:
    """Exact Jordan-Wigner c_k^dag and c_k on 2^M Fock space (matching Module 86 & 97)."""
    dim = 1 << M
    c_dag = []
    c_ann = []
    for k in range(M):
        cd = np.zeros((dim, dim), dtype=np.complex128)
        ca = np.zeros((dim, dim), dtype=np.complex128)
        bit_k = 1 << k
        mask_lt = bit_k - 1
        for s in range(dim):
            # Parity of occupied modes < k
            parity = bin(s & mask_lt).count("1")
            sgn = -1.0 if (parity % 2) else 1.0
            if (s & bit_k) == 0:
                cd[s | bit_k, s] = sgn
            else:
                ca[s & ~bit_k, s] = sgn
        c_dag.append(cd)
        c_ann.append(ca)
    return c_dag, c_ann


def slater_det_vec(X: np.ndarray) -> np.ndarray:
    """Normalized Slater determinant slaterDet(X) in full M^N tensor space."""
    M, N = X.shape
    configs = list(itertools.product(range(M), repeat=N))
    inv_sqrt_fact = 1.0 / math.sqrt(math.factorial(N))
    psi = np.zeros(len(configs), dtype=np.complex128)
    for idx, cfg in enumerate(configs):
        sub = X[list(cfg), :]
        psi[idx] = inv_sqrt_fact * np.linalg.det(sub)
    return psi


def hartree_fock_L(W: np.ndarray, P: np.ndarray) -> np.ndarray:
    """Module 97 hartreeFockL(W)(P)_{ik} = sum_{j,l} (W_{ij,kl} - W_{ij,lk}) P_{lj}."""
    # Direct: sum_{j,l} W[i, j, k, l] * P[l, j]
    # Exchange: sum_{j,l} W[i, j, l, k] * P[l, j]
    return np.einsum("ijkl,lj->ik", W, P) - np.einsum("ijlk,lj->ik", W, P)


def run_part_a2_car_and_slater_condon() -> Dict[str, Any]:
    car_checks = {}
    for M in (5, 6):
        c_dag, c_ann = build_car_operators(M)
        I_fock = np.eye(1 << M, dtype=np.complex128)
        max_cc = 0.0
        max_aa = 0.0
        max_ac = 0.0
        max_adj = 0.0
        max_idem = 0.0
        for j in range(M):
            max_adj = max(max_adj, float(np.linalg.norm(c_dag[j].conj().T - c_ann[j])))
            Nj = c_dag[j] @ c_ann[j]
            max_idem = max(max_idem, float(np.linalg.norm(Nj @ Nj - Nj)))
            for k in range(M):
                max_cc = max(max_cc, float(np.linalg.norm(c_dag[j] @ c_dag[k] + c_dag[k] @ c_dag[j])))
                max_aa = max(max_aa, float(np.linalg.norm(c_ann[j] @ c_ann[k] + c_ann[k] @ c_ann[j])))
                target = I_fock if j == k else np.zeros_like(I_fock)
                max_ac = max(max_ac, float(np.linalg.norm(c_ann[j] @ c_dag[k] + c_dag[k] @ c_ann[j] - target)))
        # Exact free Fock OS trace sum_s prod_{k in s} mu_k = prod_k (1 + mu_k)
        mu = np.linspace(0.15, 0.85, M)
        fock_sum = sum(
            math.prod(mu[k] for k in range(M) if (s >> k) & 1)
            for s in range(1 << M)
        )
        fock_prod = float(np.prod(1.0 + mu))
        car_checks[f"M={M}"] = {
            "max_cc_err": max_cc,
            "max_aa_err": max_aa,
            "max_ac_err": max_ac,
            "max_adj_err": max_adj,
            "max_num_idem_err": max_idem,
            "free_fock_trace_err": abs(fock_sum - fock_prod),
        }

    # Complex Slater-Condon exact verification against Module 95 electronicEnergy
    sc_checks = []
    rng = np.random.default_rng(2026097)
    for M, N in [(5, 2), (6, 2), (5, 3)]:
        # Haar-random complex Stiefel frames X, Y
        A = rng.standard_normal((M, N)) + 1j * rng.standard_normal((M, N))
        X, _ = np.linalg.qr(A)
        B = rng.standard_normal((M, N)) + 1j * rng.standard_normal((M, N))
        Y, _ = np.linalg.qr(B)
        psiX = slater_det_vec(X)
        psiY = slater_det_vec(Y)
        overlap_err = abs(np.vdot(psiX, psiY) - np.linalg.det(X.conj().T @ Y))
        norm_err = abs(np.vdot(psiX, psiX) - 1.0)

        # Random Hermitian h and symmetric Hermitian 2-body tensor W
        H_raw = rng.standard_normal((M, M)) + 1j * rng.standard_normal((M, M))
        h = 0.5 * (H_raw + H_raw.conj().T)
        # Positive-semidefinite complex Hermitian W_{ab,kl} = sum_mu g_mu Q^mu_{ak} (Q^mu_{lb})^*
        # satisfying W[a,b,k,l] = conj(W[k,l,a,b]) and W[b,a,l,k] = W[a,b,k,l]
        W = np.zeros((M, M, M, M), dtype=np.complex128)
        for _ in range(3):
            Q_raw = rng.standard_normal((M, M)) + 1j * rng.standard_normal((M, M))
            Q = 0.5 * (Q_raw + Q_raw.conj().T)
            W += 0.3 * np.einsum("ak,bl->abkl", Q, Q)
        w_herm_err = float(np.max(np.abs(W - np.conj(np.transpose(W, (2, 3, 0, 1))))))
        w_sym_err = float(np.max(np.abs(W - np.transpose(W, (1, 0, 3, 2)))))

        # Build exact full-space oneBodyOp(h) and twoBodyOp(W) on M^N
        configs = list(itertools.product(range(M), repeat=N))
        cfg_idx = {c: i for i, c in enumerate(configs)}
        dim = len(configs)
        H1_psi = np.zeros(dim, dtype=np.complex128)
        H2_psi = np.zeros(dim, dtype=np.complex128)
        for i, c in enumerate(configs):
            for p in range(N):
                for k in range(M):
                    c2 = list(c)
                    c2[p] = k
                    H1_psi[i] += h[c[p], k] * psiX[cfg_idx[tuple(c2)]]
            for p in range(N):
                for q in range(N):
                    if p == q:
                        continue
                    for k in range(M):
                        for l in range(M):
                            c2 = list(c)
                            c2[p] = k
                            c2[q] = l
                            H2_psi[i] += 0.5 * W[c[p], c[q], k, l] * psiX[cfg_idx[tuple(c2)]]

        E1_many = float(np.real(np.vdot(psiX, H1_psi)))
        E2_many = float(np.real(np.vdot(psiX, H2_psi)))
        P = X @ X.conj().T
        L_P = hartree_fock_L(W, P)
        E1_mod95 = float(np.real(np.trace(h @ P)))
        E2_mod95 = 0.5 * float(np.real(np.trace(L_P @ P)))
        E_tot_many = E1_many + E2_many
        E_tot_mod95 = E1_mod95 + E2_mod95

        # Also check Module 95 derivative hypotheses on hartreeFockL(W): Hermiticity & Frobenius self-adjointness
        A_rand = rng.standard_normal((M, M)) + 1j * rng.standard_normal((M, M))
        A_herm = 0.5 * (A_rand + A_rand.conj().T)
        B_rand = rng.standard_normal((M, M)) + 1j * rng.standard_normal((M, M))
        B_herm = 0.5 * (B_rand + B_rand.conj().T)
        L_herm_err = float(np.linalg.norm(hartree_fock_L(W, A_herm) - hartree_fock_L(W, A_herm).conj().T))
        frob_lhs = float(np.real(np.trace(A_herm.conj().T @ hartree_fock_L(W, B_herm))))
        frob_rhs = float(np.real(np.trace(hartree_fock_L(W, A_herm).conj().T @ B_herm)))

        sc_checks.append({
            "M": M, "N": N,
            "overlap_err": float(overlap_err),
            "norm_err": float(norm_err),
            "W_herm_err": w_herm_err,
            "W_sym_err": w_sym_err,
            "E1_many": E1_many, "E1_mod95": E1_mod95, "E1_err": abs(E1_many - E1_mod95),
            "E2_many": E2_many, "E2_mod95": E2_mod95, "E2_err": abs(E2_many - E2_mod95),
            "E_tot_err": abs(E_tot_many - E_tot_mod95),
            "L_herm_err": L_herm_err,
            "L_frob_selfadj_err": abs(frob_lhs - frob_rhs),
        })
    return {"car_checks": car_checks, "slater_condon_checks": sc_checks}


# ---------------------------------------------------------------------------
# Part A3 — Occupation-Basis ED (Fermion & Boson) vs. Complex Stiefel Settling
#           on Atomic Shell Model (M = 6, 8, 10; N = 1, 2, 3, 4)
# ---------------------------------------------------------------------------
def build_shell_hamiltonian(M: int, g_int: float) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """
    Spin-orbital atomic shell model with M = 2 * n_orb spin-orbitals (orbital o, spin s in {0,1}):
    Spatial energies mimic 1s (-2.0), 2s (-0.5), 2p (-0.1, -0.1, -0.1).
    Held strictly FROZEN as N varies across 1..4 for exact Pauli shell-jump testing.
    Two-body W_{ab,kl} = g_int * sum_mu Q^mu_{ak} Q^mu_{bl} (spin-conserving, PSD, with
    non-diagonal orbital mixing so electronic correlation E_corr < 0 is physically active).
    """
    assert M % 2 == 0 and M >= 6
    n_orb = M // 2
    base_eps = [-2.0, -0.5, -0.1, -0.1, -0.1][:n_orb]
    lam = np.zeros(M, dtype=np.float64)
    for o in range(n_orb):
        lam[2 * o] = base_eps[o]
        lam[2 * o + 1] = base_eps[o]
    h = np.diag(lam).astype(np.complex128)

    # Spatial radial-shell overlap/multipole operators Q_spatial (symmetric real)
    # Channel 0: monopole density (strongest on compact 1s, weaker on diffuse 2s/2p)
    q0 = np.diag([1.25, 0.72, 0.55, 0.55, 0.55][:n_orb])
    # Off-diagonal 1s-2s monopole coupling & 2s-2p dipole coupling (drives genuine correlation!)
    q1 = np.zeros((n_orb, n_orb), dtype=np.float64)
    q1[0, 1] = q1[1, 0] = 0.45
    for o in range(2, n_orb):
        q1[1, o] = q1[o, 1] = 0.35
    q2 = np.zeros((n_orb, n_orb), dtype=np.float64)
    if n_orb >= 3:
        q2[0, 2] = q2[2, 0] = 0.28
    if n_orb >= 4:
        q2[2, 3] = q2[3, 2] = 0.30
    if n_orb >= 5:
        q2[3, 4] = q2[4, 3] = 0.30

    W = np.zeros((M, M, M, M), dtype=np.complex128)
    if g_int != 0.0:
        I2 = np.eye(2, dtype=np.float64)
        for Q_sp in (q0, q1, q2):
            Q_full = np.kron(Q_sp, I2).astype(np.complex128)
            W += g_int * np.einsum("ak,bl->abkl", Q_full, Q_full)
    return lam, h, W


def ed_fermion_occupation(h: np.ndarray, W: np.ndarray, N: int) -> Dict[str, Any]:
    """
    Exact occupation-basis diagonalization in Λ^N(C^M) of dimension C(M, N).
    Uses exact second-quantized matrix elements H = sum_{ik} h_{ik} c_i^dag c_k
    + (1/2) sum_{abkl} W_{ab,kl} c_a^dag c_b^dag c_l c_k (matching Module 97 twoBodyOp!).
    """
    M = h.shape[0]
    basis = list(itertools.combinations(range(M), N))
    idx_map = {b: i for i, b in enumerate(basis)}
    dim = len(basis)
    H = np.zeros((dim, dim), dtype=np.complex128)

    # Pre-extract nonzero entries for speed
    h_nz = [(i, k, h[i, k]) for i in range(M) for k in range(M) if abs(h[i, k]) > 1e-15]
    W_nz = [
        (a, b, k, l, W[a, b, k, l])
        for a in range(M) for b in range(M) for k in range(M) for l in range(M)
        if abs(W[a, b, k, l]) > 1e-15
    ]

    for col, ket in enumerate(basis):
        ket_mask = 0
        for orb in ket:
            ket_mask |= (1 << orb)

        # 1-body: c_i^dag c_k |ket>
        for i, k, val in h_nz:
            if not ((ket_mask >> k) & 1):
                continue
            sgn1 = -1.0 if (bin(ket_mask & ((1 << k) - 1)).count("1") % 2) else 1.0
            m1 = ket_mask ^ (1 << k)
            if (m1 >> i) & 1:
                continue
            sgn2 = -1.0 if (bin(m1 & ((1 << i) - 1)).count("1") % 2) else 1.0
            m2 = m1 | (1 << i)
            bra = tuple(o for o in range(M) if (m2 >> o) & 1)
            H[idx_map[bra], col] += val * sgn1 * sgn2

        # 2-body: (1/2) W_{ab,kl} c_a^dag c_b^dag c_l c_k |ket>
        for a, b, k, l, val in W_nz:
            if a == b or k == l:
                continue
            if not ((ket_mask >> k) & 1):
                continue
            s1 = -1.0 if (bin(ket_mask & ((1 << k) - 1)).count("1") % 2) else 1.0
            m1 = ket_mask ^ (1 << k)
            if not ((m1 >> l) & 1):
                continue
            s2 = -1.0 if (bin(m1 & ((1 << l) - 1)).count("1") % 2) else 1.0
            m2 = m1 ^ (1 << l)
            if (m2 >> b) & 1:
                continue
            s3 = -1.0 if (bin(m2 & ((1 << b) - 1)).count("1") % 2) else 1.0
            m3 = m2 | (1 << b)
            if (m3 >> a) & 1:
                continue
            s4 = -1.0 if (bin(m3 & ((1 << a) - 1)).count("1") % 2) else 1.0
            m4 = m3 | (1 << a)
            bra = tuple(o for o in range(M) if (m4 >> o) & 1)
            H[idx_map[bra], col] += 0.5 * val * s1 * s2 * s3 * s4

    herm_err = float(np.linalg.norm(H - H.conj().T))
    evals, evecs = np.linalg.eigh(0.5 * (H + H.conj().T))
    v0 = evecs[:, 0]
    eig_res = float(np.linalg.norm(H @ v0 - evals[0] * v0))
    return {
        "dim": dim,
        "E0": float(evals[0]),
        "E1": float(evals[1]) if dim > 1 else None,
        "herm_err": herm_err,
        "eig_res": eig_res,
    }


def ed_boson_occupation(h: np.ndarray, W: np.ndarray, N: int) -> Dict[str, Any]:
    """
    Exact occupation-basis diagonalization in Sym^N(C^M) of dimension C(M + N - 1, N).
    Uses exact bosonic creation/annihilation matrix elements:
      H = sum_{ik} h_{ik} b_i^dag b_k + (1/2) sum_{abkl} W_{ab,kl} b_a^dag b_b^dag b_l b_k.
    """
    M = h.shape[0]
    # Basis states as sorted N-tuples -> occupation count vectors
    basis = []
    for comb in itertools.combinations_with_replacement(range(M), N):
        occ = [0] * M
        for o in comb:
            occ[o] += 1
        basis.append(tuple(occ))
    idx_map = {b: i for i, b in enumerate(basis)}
    dim = len(basis)
    H = np.zeros((dim, dim), dtype=np.complex128)

    h_nz = [(i, k, h[i, k]) for i in range(M) for k in range(M) if abs(h[i, k]) > 1e-15]
    W_nz = [
        (a, b, k, l, W[a, b, k, l])
        for a in range(M) for b in range(M) for k in range(M) for l in range(M)
        if abs(W[a, b, k, l]) > 1e-15
    ]

    for col, occ in enumerate(basis):
        # 1-body: b_i^dag b_k |occ>
        for i, k, val in h_nz:
            nk = occ[k]
            if nk == 0:
                continue
            occ1 = list(occ)
            occ1[k] -= 1
            amp = math.sqrt(nk)
            occ1[i] += 1
            amp *= math.sqrt(occ1[i])
            H[idx_map[tuple(occ1)], col] += val * amp

        # 2-body: (1/2) W_{ab,kl} b_a^dag b_b^dag b_l b_k |occ>
        for a, b, k, l, val in W_nz:
            if occ[k] == 0:
                continue
            occ1 = list(occ)
            amp = math.sqrt(occ1[k])
            occ1[k] -= 1
            if occ1[l] == 0:
                continue
            amp *= math.sqrt(occ1[l])
            occ1[l] -= 1
            occ1[b] += 1
            amp *= math.sqrt(occ1[b])
            occ1[a] += 1
            amp *= math.sqrt(occ1[a])
            H[idx_map[tuple(occ1)], col] += 0.5 * val * amp

    herm_err = float(np.linalg.norm(H - H.conj().T))
    evals, evecs = np.linalg.eigh(0.5 * (H + H.conj().T))
    v0 = evecs[:, 0]
    eig_res = float(np.linalg.norm(H @ v0 - evals[0] * v0))
    return {
        "dim": dim,
        "E0": float(evals[0]),
        "herm_err": herm_err,
        "eig_res": eig_res,
    }


def polar_retract(Y: np.ndarray) -> np.ndarray:
    G = Y.conj().T @ Y
    G = 0.5 * (G + G.conj().T)
    ev, U = np.linalg.eigh(G)
    return Y @ (U @ np.diag(1.0 / np.sqrt(np.maximum(ev, 1e-30))) @ U.conj().T)


def settle_stiefel_hf(
    h: np.ndarray,
    W: np.ndarray,
    N: int,
    n_seeds: int = 6,
    seed_offset: int = 0,
    max_iter: int = 400,
    tol: float = 1e-12,
    extra_energy_and_fock=None,
) -> Dict[str, Any]:
    """
    Blind zero-label complex Stiefel manifold settling (Riemannian Barzilai-Borwein +
    Armijo backtracking + exact polar retraction) from n_seeds Haar-random complex frames.
    Zero orbital-label knowledge, zero virtual eigensolver during settling.
    """
    M = h.shape[0]

    def eval_fn(X: np.ndarray) -> Tuple[float, np.ndarray]:
        P = X @ X.conj().T
        L_P = hartree_fock_L(W, P)
        F = h + L_P
        E = float(np.real(np.trace(h @ P) + 0.5 * np.trace(L_P @ P)))
        if extra_energy_and_fock is not None:
            dE, dF = extra_energy_and_fock(P)
            E += dE
            F = F + dF
        return E, F

    best = None
    seed_energies = []
    for s in range(n_seeds):
        rng = np.random.default_rng(7000 + 100 * seed_offset + 17 * N + s)
        A = rng.standard_normal((M, N)) + 1j * rng.standard_normal((M, N))
        X = polar_retract(A)
        E, F = eval_fn(X)
        FX = F @ X
        G = FX - X @ (X.conj().T @ FX)  # Riemannian tangent gradient (1/2 factor absorbed in step)
        res = float(np.linalg.norm(G))
        step = 0.4
        prev_X = None
        prev_G = None
        for it in range(max_iter):
            if res < tol:
                break
            if prev_X is not None:
                s_vec = X - prev_X
                y_vec = G - prev_G
                sy = float(np.real(np.vdot(s_vec, y_vec)))
                if sy > 1e-16:
                    step = min(4.0, max(1e-3, float(np.real(np.vdot(s_vec, s_vec))) / sy))
            # Armijo backtracking along tangent geodesic retraction
            # Near machine-precision energy floor (res < 1e-6), allow gradient-norm descent
            # so float64 energy rounding (~1e-15) does not stall ||G|| at sqrt(eps) ~ 1e-8.
            accepted = False
            g_norm2 = float(np.real(np.vdot(G, G)))
            t = step
            for _ in range(30):
                X_try = polar_retract(X - t * G)
                E_try, F_try = eval_fn(X_try)
                FX_try = F_try @ X_try
                G_try = FX_try - X_try @ (X_try.conj().T @ FX_try)
                res_try = float(np.linalg.norm(G_try))
                if (E_try <= E - 1e-4 * t * g_norm2) or (res < 1e-6 and res_try < 0.95 * res and E_try <= E + 1e-13):
                    prev_X, prev_G = X, G
                    X, E, F, G, res = X_try, E_try, F_try, G_try, res_try
                    accepted = True
                    break
                t *= 0.5
            if not accepted:
                break
        orth_err = float(np.linalg.norm(X.conj().T @ X - np.eye(N)))
        seed_energies.append(E)
        rec = {"E": E, "res": res, "orth_err": orth_err, "X": X, "seed": s}
        if best is None or E < best["E"]:
            best = rec

    assert best is not None
    return {
        "E_hf_best": best["E"],
        "E_hf_spread": float(max(seed_energies) - min(seed_energies)),
        "res": best["res"],
        "orth_err": best["orth_err"],
        "X_best": best["X"],
        "seed_energies": seed_energies,
    }


def run_part_a3_ed_vs_stiefel_and_pauli_shells() -> Dict[str, Any]:
    results = []
    for M in (6, 8, 10):
        for g_label, g_int in [("free_W0", 0.0), ("repulsive_W", 0.35)]:
            lam, h, W = build_shell_hamiltonian(M, g_int)
            rows_N = []
            for N in (1, 2, 3, 4):
                ferm = ed_fermion_occupation(h, W, N)
                bos = ed_boson_occupation(h, W, N)
                hf = settle_stiefel_hf(h, W, N, n_seeds=6, seed_offset=M * 10 + (1 if g_int > 0 else 0))
                e_corr = ferm["E0"] - hf["E_hf_best"]
                rows_N.append({
                    "N": N,
                    "dim_ferm": ferm["dim"],
                    "dim_bos": bos["dim"],
                    "E0_ferm": ferm["E0"],
                    "E0_bos": bos["E0"],
                    "E_hf_stiefel": hf["E_hf_best"],
                    "E_corr": e_corr,
                    "ferm_minus_bos": ferm["E0"] - bos["E0"],
                    "ferm_herm_err": ferm["herm_err"],
                    "ferm_eig_res": ferm["eig_res"],
                    "bos_herm_err": bos["herm_err"],
                    "bos_eig_res": bos["eig_res"],
                    "hf_res": hf["res"],
                    "hf_orth_err": hf["orth_err"],
                    "hf_seed_spread": hf["E_hf_spread"],
                })
            # Ionization / addition energies: IE(N) = E(N-1) - E(N) (with E(0)=0)
            def ie_seq(key: str) -> List[float]:
                es = [0.0] + [r[key] for r in rows_N]
                return [es[k - 1] - es[k] for k in range(1, 5)]

            ie_ferm = ie_seq("E0_ferm")
            ie_hf = ie_seq("E_hf_stiefel")
            ie_bos = ie_seq("E0_bos")
            # Shell jump at N = 2 -> 3: (E(3) - E(2)) - (E(2) - E(1)) = IE(2) - IE(3)
            shell_jump_ferm = ie_ferm[1] - ie_ferm[2]
            shell_jump_hf = ie_hf[1] - ie_hf[2]
            shell_jump_bos = ie_bos[1] - ie_bos[2]
            expected_free_jump = float(lam[2] - lam[0])

            results.append({
                "M": M, "regime": g_label, "g_int": g_int,
                "lam_single_body": [float(v) for v in lam],
                "expected_free_pauli_jump": expected_free_jump,
                "by_N": rows_N,
                "IE_ferm": ie_ferm,
                "IE_hf": ie_hf,
                "IE_bos": ie_bos,
                "pauli_shell_jump_N2_to_N3_ferm": shell_jump_ferm,
                "pauli_shell_jump_N2_to_N3_hf": shell_jump_hf,
                "pauli_shell_jump_N2_to_N3_bos": shell_jump_bos,
            })
    return {"benchmarks": results}


# ---------------------------------------------------------------------------
# Part A4 — 3-Arm Living CliffordCLR (dK/dt != 0) vs. Frozen (dK/dt = 0)
#           Verification of BOTH Unsubtracted & Reference-Subtracted Signs
#           + Exact RK4 Lyapunov Descent Verification
# ---------------------------------------------------------------------------
def run_part_a4_living_vs_frozen_controls() -> Dict[str, Any]:
    """
    Finite-Hilbert atomic shell model (M = 6, N = 1..4) coupled to 3 radial dielectric shells
    e in {0, 1, 2} (inner, middle, outer) carrying bare nuclear field Q_nuc = Z = N_target (fixed Z = 4
    so screening 0 <= Q_tot <= Q_nuc holds across N = 1..4, or neutral Z = N).
    Tests both neutral (Z = N) and fixed-nucleus (Z = 4, N = 1..4) across 3 symmetric arms:
      1. Frozen (dK/dt = 0, K_e === K_vac)
      2. Independent-Living (bare-nucleus K_nuc softened, no shared electron-screening feedback)
      3. Shared-Living (full self-consistent CliffordCLR K_e(s_tot(X)))
    Explicitly verifies BOTH Module 97 Part 2 signs:
      - Unsubtracted: E_live_unsub(X) <= E_frozen_unsub(X)  (E_clr <= K_vac * s)
      - Reference-subtracted (EXP-LP-095 convention): Delta U_net = sum w u_* [D(s_nuc) - D(s_tot)] >= 0
    Plus explicit continuous-time RK4 CliffordCLR trajectory verifying Module 97 Part 5 Lyapunov descent!
    """
    M = 6
    lam, h, W = build_shell_hamiltonian(M, g_int=0.35)
    # 3 radial dielectric shells e = 0, 1, 2 with volumes w_e and orbital enclosed-charge weights c_{e, o}
    # (1s orbital o=0 is 90% enclosed inside shell 0, 99% inside shell 1, 100% inside shell 2;
    #  2s/2p orbitals o=1,2 are more diffuse: 25% inside shell 0, 75% inside shell 1, 98% inside shell 2)
    w_shell = np.array([0.8, 2.0, 4.5], dtype=np.float64)
    r_shell = np.array([0.65, 1.35, 2.40], dtype=np.float64)
    u_star = 12.0  # Well inside smooth unmelted branch (s < 1/3) so living shift is macroscopic & clean
    enc_orb = np.array([
        [0.88, 0.22, 0.14],  # shell 0 (inner)
        [0.99, 0.76, 0.65],  # shell 1 (middle)
        [1.00, 0.98, 0.95],  # shell 2 (outer)
    ], dtype=np.float64)
    # Spin-orbital enclosed weights C_enc[e, m]
    C_enc = np.repeat(enc_orb, 2, axis=1)  # shape (3, 6)

    records = []
    Z_nuc = 4.0  # Fixed Be-like nuclear charge Z = 4, varying N = 1, 2, 3, 4 (all strictly screened 0 <= Q_tot <= Z)
    Q_nuc = np.full(3, Z_nuc, dtype=np.float64)
    s_nuc = (Q_nuc ** 2) / (8.0 * math.pi * (r_shell ** 4) * u_star * K_VAC)
    assert np.all(s_nuc < S_MELT), f"s_nuc={s_nuc} exceeds s_melt={S_MELT}"
    U_bare_frozen = float(np.sum(w_shell * u_star * K_VAC * s_nuc))
    U_bare_living = float(np.sum(w_shell * u_star * np.array([clr_e_clr(R_LAT, float(s)) for s in s_nuc])))
    K_nuc_eq = np.array([clr_k_eq(R_LAT, 1.0 - float(s)) for s in s_nuc], dtype=np.float64)

    for N in (1, 2, 3, 4):
        def eval_dielectric_terms(P: np.ndarray, mode: str) -> Tuple[float, np.ndarray, Dict[str, Any]]:
            occ_m = np.real(np.diag(P))
            Q_e = C_enc @ occ_m
            Q_tot = np.maximum(0.0, Q_nuc - Q_e)
            s_tot = (Q_tot ** 2) / (8.0 * math.pi * (r_shell ** 4) * u_star * K_VAC)
            # ds_tot / d(occ_m) = -(2 Q_tot / (8 pi r^4 u_* K_vac)) * C_enc[e, m]
            ds_dQ = -(2.0 * Q_tot) / (8.0 * math.pi * (r_shell ** 4) * u_star * K_VAC)

            if mode == "frozen":
                # Unsubtracted frozen dielectric energy: sum w u_* K_vac s_tot; net = U_tot - U_bare_frozen
                # Here we measure pure dielectric correction RELATIVE to frozen baseline (0 for frozen!)
                return 0.0, np.zeros((M, M), dtype=np.complex128), {
                    "s_tot": s_tot, "U_unsub_frozen": float(np.sum(w_shell * u_star * K_VAC * s_tot)),
                    "U_unsub_living": float(np.sum(w_shell * u_star * np.array([clr_e_clr(R_LAT, float(s)) for s in s_tot]))),
                    "dU_net": 0.0, "K_eq": np.full(3, K_VAC),
                }
            elif mode == "independent_living":
                # Independent-living control: K held fixed at nuclear-softened K_nuc_eq (no electron feedback!)
                # dF/ds = K_nuc_eq; difference vs frozen K_vac is (K_nuc_eq - K_vac) * (s_tot - s_nuc)
                dU_net = float(np.sum(w_shell * u_star * (K_nuc_eq - K_VAC) * (s_tot - s_nuc)))
                # Derivative wrt P_{mm}: sum_e w_e u_* (K_nuc_eq[e] - K_vac) * ds_dQ[e] * C_enc[e, m]
                dF_diag = np.sum((w_shell * u_star * (K_nuc_eq - K_VAC) * ds_dQ)[:, None] * C_enc, axis=0)
                return dU_net, np.diag(dF_diag).astype(np.complex128), {
                    "s_tot": s_tot,
                    "U_unsub_indep": float(np.sum(w_shell * u_star * np.array([
                        clr_free_energy_bond(R_LAT, float(s_tot[e]), float(K_nuc_eq[e])) for e in range(3)
                    ]))),
                    "dU_net": dU_net, "K_eq": K_nuc_eq.copy(),
                }
            elif mode == "shared_living":
                # Full self-consistent shared-living CliffordCLR:
                # U_unsub_living(s_tot) = sum w u_* E_clr(s_tot)
                # Reference-subtracted correction vs frozen (LP095 convention):
                # Delta U_net = (U_unsub_living(s_tot) - U_bare_living) - (U_unsub_frozen(s_tot) - U_bare_frozen)
                #             = sum w u_* [D(s_nuc) - D(s_tot)] >= 0!
                K_eq_tot = np.array([clr_k_eq(R_LAT, 1.0 - float(s)) for s in s_tot], dtype=np.float64)
                D_nuc = np.array([clr_softening_excess(R_LAT, float(s)) for s in s_nuc], dtype=np.float64)
                D_tot = np.array([clr_softening_excess(R_LAT, float(s)) for s in s_tot], dtype=np.float64)
                dU_net = float(np.sum(w_shell * u_star * (D_nuc - D_tot)))
                # By envelope theorem dE_clr/ds = K_eq(1-s), so d(-D(s))/ds = K_eq(1-s) - K_vac
                dF_diag = np.sum((w_shell * u_star * (K_eq_tot - K_VAC) * ds_dQ)[:, None] * C_enc, axis=0)
                return dU_net, np.diag(dF_diag).astype(np.complex128), {
                    "s_tot": s_tot,
                    "U_unsub_frozen": float(np.sum(w_shell * u_star * K_VAC * s_tot)),
                    "U_unsub_living": float(np.sum(w_shell * u_star * np.array([clr_e_clr(R_LAT, float(s)) for s in s_tot]))),
                    "dU_net": dU_net, "K_eq": K_eq_tot,
                }
            raise ValueError(mode)

        arms = {}
        for mode in ("frozen", "independent_living", "shared_living"):
            hf = settle_stiefel_hf(
                h, W, N, n_seeds=6, seed_offset=900 + N,
                extra_energy_and_fock=lambda P, m=mode: eval_dielectric_terms(P, m)[:2],
            )
            P_fin = hf["X_best"] @ hf["X_best"].conj().T
            _, _, diag = eval_dielectric_terms(P_fin, mode)
            # Also evaluate unsubtracted energies at the settled X_fin
            s_fin = diag["s_tot"]
            U_unsub_f = float(np.sum(w_shell * u_star * K_VAC * s_fin))
            U_unsub_l = float(np.sum(w_shell * u_star * np.array([clr_e_clr(R_LAT, float(s)) for s in s_fin])))
            E_el = float(np.real(np.trace(h @ P_fin) + 0.5 * np.trace(hartree_fock_L(W, P_fin) @ P_fin)))
            arms[mode] = {
                "E_tot_ref_subtracted": hf["E_hf_best"],
                "E_el_only": E_el,
                "dU_net_vs_frozen": diag["dU_net"],
                "U_unsub_frozen_at_X": U_unsub_f,
                "U_unsub_living_at_X": U_unsub_l,
                "unsub_living_minus_frozen": U_unsub_l - U_unsub_f,
                "s_tot": [float(v) for v in s_fin],
                "K_eq": [float(v) for v in diag["K_eq"]],
                "res": hf["res"],
                "orth_err": hf["orth_err"],
            }

        # Verify joint variational ordering BEFORE reference subtraction:
        # E_el(X_L) + U_unsub_living(X_L) <= E_el(X_F) + U_unsub_frozen(X_F)
        E_joint_unsub_frozen = arms["frozen"]["E_el_only"] + arms["frozen"]["U_unsub_frozen_at_X"]
        E_joint_unsub_living = arms["shared_living"]["E_el_only"] + arms["shared_living"]["U_unsub_living_at_X"]
        # Verify reference-subtracted living shift matches LP095 sign: dU_net > 0 and E_L_sub > E_F_sub
        dE_sub_shared_minus_frozen = (
            arms["shared_living"]["E_tot_ref_subtracted"] - arms["frozen"]["E_tot_ref_subtracted"]
        )
        records.append({
            "N": N, "Z_nuc": Z_nuc,
            "s_nuc": [float(v) for v in s_nuc],
            "arms": arms,
            "E_joint_unsub_frozen": E_joint_unsub_frozen,
            "E_joint_unsub_living": E_joint_unsub_living,
            "unsub_variational_gap_L_minus_F": E_joint_unsub_living - E_joint_unsub_frozen,
            "ref_subtracted_shift_L_minus_F": dE_sub_shared_minus_frozen,
            "ref_subtracted_dU_net": arms["shared_living"]["dU_net_vs_frozen"],
            "indep_minus_shared_dU_net": (
                arms["independent_living"]["dU_net_vs_frozen"] - arms["shared_living"]["dU_net_vs_frozen"]
            ),
        })

    # Explicit continuous-time RK4 CliffordCLR ODE Lyapunov trajectory at N = 2 (fixed settled s_tot)
    s_ode = np.array(records[1]["arms"]["shared_living"]["s_tot"], dtype=np.float64)
    K_cur = np.full(3, K_VAC, dtype=np.float64)
    dt_ode = 0.05
    n_steps = 2400
    U_traj = [float(np.sum([w_shell[e] * u_star * clr_free_energy_bond(R_LAT, float(s_ode[e]), float(K_cur[e])) for e in range(3)]))]
    K_traj = [K_cur.copy().tolist()]

    # Exact initial slope from Module 97 Part 5:
    # Kdot_e(0) = -eta * R_+(K_vac) * s_e
    # Udot(0) = -sum_e w_e * u_* * eta * R_+(K_vac) * s_e^2
    Kdot_0_analytic = -ETA_CLR * r_plus(K_VAC) * s_ode
    Kdot_0_formula = np.array([clr_drift_plus(ETA_CLR, R_LAT, 1.0 - float(s_ode[e]), K_VAC) for e in range(3)])
    Udot_0_analytic = float(-np.sum(w_shell * u_star * ETA_CLR * r_plus(K_VAC) * (s_ode ** 2)))
    # Central finite difference check of dU/dt at t = 0 along linear tangent K(t) = K_vac + t * Kdot_0
    eps_t = 1e-6
    U_plus = sum(w_shell[e] * u_star * clr_free_energy_bond(R_LAT, float(s_ode[e]), float(K_VAC + eps_t * Kdot_0_analytic[e])) for e in range(3))
    U_minus = sum(w_shell[e] * u_star * clr_free_energy_bond(R_LAT, float(s_ode[e]), float(K_VAC - eps_t * Kdot_0_analytic[e])) for e in range(3))
    Udot_0_fd = float((U_plus - U_minus) / (2.0 * eps_t))

    for _ in range(n_steps):
        def rhs(Kv):
            return np.array([clr_drift_plus(ETA_CLR, R_LAT, 1.0 - float(s_ode[e]), float(Kv[e])) for e in range(3)])
        k1 = rhs(K_cur)
        k2 = rhs(K_cur + 0.5 * dt_ode * k1)
        k3 = rhs(K_cur + 0.5 * dt_ode * k2)
        k4 = rhs(K_cur + dt_ode * k3)
        K_cur = K_cur + (dt_ode / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)
        U_traj.append(float(np.sum([w_shell[e] * u_star * clr_free_energy_bond(R_LAT, float(s_ode[e]), float(K_cur[e])) for e in range(3)])))
        K_traj.append(K_cur.copy().tolist())

    U_diffs = np.diff(U_traj)
    K_eq_target = np.array([clr_k_eq(R_LAT, 1.0 - float(s)) for s in s_ode], dtype=np.float64)
    U_eq_target = float(np.sum([w_shell[e] * u_star * clr_e_clr(R_LAT, float(s_ode[e])) for e in range(3)]))

    ode_lyapunov = {
        "N_ref": 2,
        "dt": dt_ode, "n_steps": n_steps, "T_end": dt_ode * n_steps,
        "Kdot_0_analytic": [float(v) for v in Kdot_0_analytic],
        "Kdot_0_formula_err": float(np.max(np.abs(Kdot_0_analytic - Kdot_0_formula))),
        "Udot_0_analytic": Udot_0_analytic,
        "Udot_0_fd": Udot_0_fd,
        "Udot_0_rel_err": abs(Udot_0_analytic - Udot_0_fd) / max(1e-30, abs(Udot_0_analytic)),
        "max_dU_increase": float(np.max(U_diffs)),
        "U_initial": U_traj[0],
        "U_final": U_traj[-1],
        "U_eq_target": U_eq_target,
        "final_U_equil_err": abs(U_traj[-1] - U_eq_target),
        "final_K_equil_err": float(np.max(np.abs(K_cur - K_eq_target))),
        "K_final": [float(v) for v in K_cur],
        "K_eq_target": [float(v) for v in K_eq_target],
        "U_samples": U_traj[::120],
        "K_samples": K_traj[::120],
    }
    return {
        "K_vac": K_VAC, "B_bag": float(B_BAG), "s_melt": S_MELT,
        "u_star": u_star, "U_bare_frozen": U_bare_frozen, "U_bare_living": U_bare_living,
        "records": records,
        "ode_lyapunov": ode_lyapunov,
    }


# ---------------------------------------------------------------------------
# Figure Generation (300 dpi)
# ---------------------------------------------------------------------------
def make_figure(out_data: Dict[str, Any], fig_path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    fig, axes = plt.subplots(2, 2, figsize=(13.0, 9.2), dpi=300)

    # Panel A: No-Go Wall #1 — Quantitative penalty vs 2m bound & Boson vs Fermion transfer gap
    ax = axes[0, 0]
    a1_cases = out_data["parts"]["a1_os_and_nogo_wall1"]["cases"]
    labels = []
    penalties = []
    bounds = []
    gaps = []
    for c in a1_cases:
        for arm in ("frozen", "living_clr"):
            labels.append(f"N={c['N']},M={c['M_site']}\n({arm[:4]})")
            d = c["arms"][arm]
            penalties.append(d["nogo_penalty_lhs"])
            bounds.append(d["nogo_penalty_rhs_2m"])
            gaps.append(d["spectral_gap_boson_minus_fermion"])
    x = np.arange(len(labels))
    w = 0.27
    ax.bar(x - w, penalties, w, label=r"$\langle|\psi|,T|\psi|\rangle-\Re\langle\psi,T\psi\rangle$", color="#2563eb")
    ax.bar(x, bounds, w, label=r"Exact floor $2m\|\psi\|^2$ (Mod 97)", color="#dc2626")
    ax.bar(x + w, gaps, w, label=r"$\lambda_{\max}^{\rm Bos}-\lambda_{\max}^{\rm Ferm}$", color="#059669")
    ax.set_yscale("log")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, fontsize=8)
    ax.set_ylabel("Transfer Penalty / Spectral Gap (log)")
    ax.set_title("A. No-Go Wall #1: Positive Trotter Transfer Selects Bosonic Ground State")
    ax.legend(fontsize=7.5, loc="best")
    ax.grid(True, alpha=0.3)

    # Panel B: Pauli Shell Jump at N = 2 -> 3 (M = 10 interacting: Boson vs Fermion ED vs Stiefel HF)
    ax = axes[0, 1]
    a3_bms = out_data["parts"]["a3_ed_vs_stiefel_and_pauli_shells"]["benchmarks"]
    bm_m10_int = [b for b in a3_bms if b["M"] == 10 and b["regime"] == "repulsive_W"][0]
    Ns = [1, 2, 3, 4]
    ax.plot(Ns, bm_m10_int["IE_bos"], "o--", color="#dc2626", lw=2.0, label="Bosonic ED (Sym^N — collapses)")
    ax.plot(Ns, bm_m10_int["IE_ferm"], "s-", color="#2563eb", lw=2.2, label="Fermionic ED (Λ^N — Pauli cliff)")
    ax.plot(Ns, bm_m10_int["IE_hf"], "^:", color="#059669", lw=2.0, label="Blind Stiefel HF (Mod 95/97)")
    ax.axvline(2.5, color="#6b7280", ls=":", lw=1.2)
    ax.text(2.55, max(bm_m10_int["IE_ferm"]) * 0.88, "1s² → 2s¹\nPauli Cliff", fontsize=8.5, color="#374151")
    ax.set_xticks(Ns)
    ax.set_xlabel("Particle Number N (fixed shell h, M = 10, g = 0.35)")
    ax.set_ylabel("Ionization / Addition Energy IE(N)")
    ax.set_title("B. Pauli Shell Jump (N=2→3) vs. Bosonic Collapse")
    ax.legend(fontsize=8, loc="best")
    ax.grid(True, alpha=0.3)

    # Panel C: Exact Correlation Gap E_corr = E0(ED) - E_HF <= 0 across M = 6, 8, 10
    ax = axes[1, 0]
    colors = {6: "#7c3aed", 8: "#2563eb", 10: "#059669"}
    for M_val in (6, 8, 10):
        bm = [b for b in a3_bms if b["M"] == M_val and b["regime"] == "repulsive_W"][0]
        corrs = [r["E_corr"] for r in bm["by_N"]]
        ax.plot(Ns, corrs, "o-", lw=2.0, color=colors[M_val], label=f"M = {M_val} (repulsive g=0.35)")
    ax.axhline(0.0, color="#111827", lw=1.0, ls="--", label="Rayleigh-Ritz ceiling (W=0 saturates at 0)")
    ax.set_xticks(Ns)
    ax.set_xlabel("Particle Number N")
    ax.set_ylabel(r"Correlation Energy $E_{\rm corr} = E_0^{\rm ED} - E_{\rm HF} \leq 0$")
    ax.set_title("C. Exact Rayleigh-Ritz Stiefel Ceiling & Correlation Deficit")
    ax.legend(fontsize=8, loc="lower left")
    ax.grid(True, alpha=0.3)

    # Panel D: Living CliffordCLR Dual Signs & Continuous-Time RK4 Lyapunov Descent
    ax = axes[1, 1]
    a4 = out_data["parts"]["a4_living_vs_frozen_controls"]
    ode = a4["ode_lyapunov"]
    t_samp = np.linspace(0.0, ode["T_end"], len(ode["U_samples"]))
    U_rel = np.array(ode["U_samples"]) - ode["U_eq_target"]
    ax.plot(t_samp, U_rel, "o-", color="#2563eb", lw=2.0, ms=3.5, label=r"$U_{\rm live}(t) - U_{\rm eq}$ (RK4 CliffordCLR)")
    ax.axhline(0.0, color="#059669", ls="--", lw=1.2, label="Equilibrium $E_{\\rm clr}$ limit")
    ax.set_xlabel("Living CLR Relaxation Time t")
    ax.set_ylabel(r"Excess Dielectric Free Energy $U(t) - U_{\rm eq}$")
    ax.set_title("D. Living CliffordCLR Lyapunov Descent (N=2, Z=4)")
    # Inset summary box for dual sign check
    r2 = a4["records"][1]
    txt = (
        f"N=2 Dual Sign Check (Mod 97 P0-B):\n"
        f"Unsubtracted (L-F): {r2['unsub_variational_gap_L_minus_F']:+.4e} (<=0)\n"
        f"Ref-subtracted ΔU_net: {r2['ref_subtracted_dU_net']:+.4e} (>0)\n"
        f"Initial dU/dt(0): {ode['Udot_0_analytic']:+.4e} (<0)"
    )
    ax.text(0.36, 0.55, txt, transform=ax.transAxes, fontsize=7.8,
            bbox=dict(boxstyle="round,pad=0.35", fc="#f8fafc", ec="#94a3b8"))
    ax.legend(fontsize=8, loc="upper right")
    ax.grid(True, alpha=0.3)

    fig.suptitle("EXP-LP-097A (Rung 2.4B Track A): Exact Finite-Hilbert OS, Slater-Condon Stiefel & Living CLR Audit",
                 fontsize=12.0, fontweight="bold")
    fig.tight_layout(rect=[0, 0, 1, 0.96])
    fig_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(fig_path, dpi=300)
    plt.close(fig)


# ---------------------------------------------------------------------------
# Main Confirmatory Driver
# ---------------------------------------------------------------------------
def main() -> None:
    parser = argparse.ArgumentParser(description="EXP-LP-097A: Exact Finite-Hilbert OS, Slater-Condon & Living CLR Audit")
    parser.add_argument("--workers", type=int, default=1, help="Worker count (capped at 1; exact linear algebra is single-threaded)")
    parser.add_argument("--out-dir", type=str, default=None, help="Optional output directory override")
    args = parser.parse_args()

    t0 = time.perf_counter()
    script_path = Path(__file__).resolve()
    repo_root = script_path.parents[2]
    res_dir = Path(args.out_dir).resolve() if args.out_dir else (repo_root / "experiments" / "lattice_physics" / "results")
    fig_dir = (Path(args.out_dir).resolve() / "figures") if args.out_dir else (repo_root / "experiments" / "lattice_physics" / "figures")
    res_dir.mkdir(parents=True, exist_ok=True)
    fig_dir.mkdir(parents=True, exist_ok=True)

    git_head, git_dirty = "unknown", True
    try:
        git_head = subprocess.check_output(["git", "-C", str(repo_root), "rev-parse", "HEAD"], text=True).strip()
        git_dirty = bool(subprocess.check_output(["git", "-C", str(repo_root), "status", "--porcelain"], text=True).strip())
    except Exception:
        pass
    mod97_path = repo_root / "Foundation" / "Rung2_Matter_3D" / "LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean"
    mod97_sha = hashlib.sha256(mod97_path.read_bytes()).hexdigest() if mod97_path.exists() else "not_found"
    script_sha = hashlib.sha256(script_path.read_bytes()).hexdigest()

    print("=== EXP-LP-097A START (Track A: Exact Finite-Hilbert OS, CAR/Slater-Condon & Living CLR Audit) ===")

    a1 = run_part_a1_os_and_nogo_wall1()
    print("[A1] Positive local Trotter OS transfer & No-Go Wall #1:")
    for c in a1["cases"]:
        d_f = c["arms"]["frozen"]
        d_l = c["arms"]["living_clr"]
        print(
            f"  N={c['N']}, M={c['M_site']}: os_min={c['os_min_eig']:.2e}, gram_err={c['os_gram_err']:.2e} | "
            f"Frz gap={d_f['spectral_gap_boson_minus_fermion']:.4e} (gs_bos_err={d_f['gs_boson_proj_err']:.1e}, "
            f"pen-2m={d_f['nogo_penalty_margin']:+.3e}) | "
            f"Liv gap={d_l['spectral_gap_boson_minus_fermion']:.4e} (pen-2m={d_l['nogo_penalty_margin']:+.3e})"
        )

    a2 = run_part_a2_car_and_slater_condon()
    print("[A2] General-M CAR Fock space & Slater-Condon -> Module 95 recovery:")
    for k, v in a2["car_checks"].items():
        print(f"  CAR {k}: max_ac={v['max_ac_err']:.2e}, adj={v['max_adj_err']:.2e}, fock_tr={v['free_fock_trace_err']:.2e}")
    for r in a2["slater_condon_checks"]:
        print(
            f"  SC (M={r['M']},N={r['N']}): overlap={r['overlap_err']:.2e}, E1_err={r['E1_err']:.2e}, "
            f"E2_err={r['E2_err']:.2e}, L_herm={r['L_herm_err']:.2e}, L_frob={r['L_frob_selfadj_err']:.2e}"
        )

    a3 = run_part_a3_ed_vs_stiefel_and_pauli_shells()
    print("[A3] Occupation-basis ED (Boson vs Fermion) vs Blind Complex Stiefel HF:")
    for bm in a3["benchmarks"]:
        max_corr_viol = max(r["E_corr"] for r in bm["by_N"])
        min_corr = min(r["E_corr"] for r in bm["by_N"])
        print(
            f"  M={bm['M']:2d} {bm['regime']:11s}: max(E0-E_HF)={max_corr_viol:+.2e}, min(E_corr)={min_corr:+.4e} | "
            f"Pauli jump(2->3) Ferm={bm['pauli_shell_jump_N2_to_N3_ferm']:+.4f}, "
            f"HF={bm['pauli_shell_jump_N2_to_N3_hf']:+.4f}, Bos={bm['pauli_shell_jump_N2_to_N3_bos']:+.4f}"
        )

    a4 = run_part_a4_living_vs_frozen_controls()
    print("[A4] 3-Arm Living CliffordCLR (dK/dt != 0) vs Frozen (dK/dt = 0) & Dual Signs:")
    for rec in a4["records"]:
        print(
            f"  N={rec['N']} (Z={int(rec['Z_nuc'])}): unsub(L-F)={rec['unsub_variational_gap_L_minus_F']:+.4e} | "
            f"ref_sub dU_net={rec['ref_subtracted_dU_net']:+.4e} | "
            f"E_L_sub-E_F_sub={rec['ref_subtracted_shift_L_minus_F']:+.4e} | "
            f"indep-shared dU={rec['indep_minus_shared_dU_net']:+.4e}"
        )
    ode = a4["ode_lyapunov"]
    print(
        f"  RK4 Lyapunov (N=2): Udot_0_err={ode['Udot_0_rel_err']:.2e}, max_dU_inc={ode['max_dU_increase']:+.2e}, "
        f"final_U_err={ode['final_U_equil_err']:.2e}, final_K_err={ode['final_K_equil_err']:.2e}"
    )

    # --- Preregistered Acceptance Gates (7/7) ---
    g01_ok = True
    g02_ok = True
    for c in a1["cases"]:
        if c["proj_herm_err"] > 1e-12 or c["proj_idem_err"] > 1e-12 or c["proj_orth_err"] > 1e-12:
            g01_ok = False
        if c["os_gram_err"] > 1e-12 or c["os_min_eig"] < -1e-12 or c["os_comm_err"] > 1e-12:
            g02_ok = False
        if c["os_sym_min_eig"] < -1e-12 or c["os_anti_min_eig"] < -1e-12:
            g02_ok = False
        for d in c["arms"].values():
            if (
                d["T_sym_err"] > 1e-12
                or d["T_cov_err"] > 1e-12
                or d["m_floor"] <= 0.0
                or d["gs_eig_res"] > 1e-10
                or d["gs_boson_proj_err"] > 1e-11
                or d["gs_fermion_norm"] > 1e-11
                or d["fermion_surviving_eig_res"] > 1e-10
                or d["fermion_antisym_err"] > 1e-11
                or d["nogo_penalty_margin"] < -1e-12
                or d["spectral_gap_boson_minus_fermion"] <= 1e-9
            ):
                g01_ok = False

    g03_ok = all(
        max(v["max_cc_err"], v["max_aa_err"], v["max_ac_err"], v["max_adj_err"], v["max_num_idem_err"], v["free_fock_trace_err"]) < 1e-12
        for v in a2["car_checks"].values()
    )
    g04_ok = all(
        max(r["overlap_err"], r["norm_err"], r["W_herm_err"], r["W_sym_err"], r["E1_err"], r["E2_err"], r["E_tot_err"], r["L_herm_err"], r["L_frob_selfadj_err"]) < 1e-12
        for r in a2["slater_condon_checks"]
    )

    g05_ok = True
    g06_ok = True
    for bm in a3["benchmarks"]:
        for r in bm["by_N"]:
            if r["ferm_herm_err"] > 1e-11 or r["bos_herm_err"] > 1e-11 or r["ferm_eig_res"] > 1e-10 or r["bos_eig_res"] > 1e-10:
                g05_ok = False
            if r["hf_res"] > 1e-10 or r["hf_orth_err"] > 1e-12:
                g05_ok = False
            if r["E_corr"] > 1e-10:  # Variational violation!
                g05_ok = False
            if bm["regime"] == "free_W0" and abs(r["E_corr"]) > 1e-10:
                g05_ok = False
            if bm["regime"] == "repulsive_W" and r["N"] >= 2 and r["E_corr"] >= -1e-4:
                g05_ok = False
            if r["N"] >= 3 and r["ferm_minus_bos"] <= 0.1:
                g06_ok = False
        if bm["regime"] == "free_W0":
            if abs(bm["pauli_shell_jump_N2_to_N3_ferm"] - bm["expected_free_pauli_jump"]) > 1e-10:
                g06_ok = False
            if abs(bm["pauli_shell_jump_N2_to_N3_hf"] - bm["expected_free_pauli_jump"]) > 1e-10:
                g06_ok = False
            if abs(bm["pauli_shell_jump_N2_to_N3_bos"]) > 1e-10:
                g06_ok = False
        else:
            if bm["pauli_shell_jump_N2_to_N3_ferm"] <= 0.5 or bm["pauli_shell_jump_N2_to_N3_hf"] <= 0.5:
                g06_ok = False
            if bm["pauli_shell_jump_N2_to_N3_ferm"] <= bm["pauli_shell_jump_N2_to_N3_bos"] + 0.5:
                g06_ok = False

    g07_ok = (
        all(
            rec["unsub_variational_gap_L_minus_F"] < -1e-6
            and rec["ref_subtracted_dU_net"] > 1e-6
            and rec["ref_subtracted_shift_L_minus_F"] > 1e-6
            and all(arm["res"] < 1e-10 and arm["orth_err"] < 1e-12 for arm in rec["arms"].values())
            for rec in a4["records"]
        )
        and ode["Kdot_0_formula_err"] < 1e-13
        and ode["Udot_0_rel_err"] < 1e-8
        and ode["Udot_0_analytic"] < -1e-5
        and ode["max_dU_increase"] <= 1e-14
        and ode["final_U_equil_err"] < 1e-7
        and ode["final_K_equil_err"] < 1e-6
    )

    checks = {
        "G01_pos_transfer_nogo_wall_1_and_surviving_signed_sector": g01_ok,
        "G02_os_reflection_positivity_and_gram_isometry": g02_ok,
        "G03_general_car_fock_and_free_trace": g03_ok,
        "G04_slater_condon_module95_exact_recovery": g04_ok,
        "G05_ed_vs_stiefel_variational_ceiling_and_free_saturation": g05_ok,
        "G06_pauli_shell_jump_vs_bosonic_collapse": g06_ok,
        "G07_living_vs_frozen_dual_signs_and_rk4_lyapunov": g07_ok,
    }

    elapsed = time.perf_counter() - t0
    out_data: Dict[str, Any] = {
        "experiment": "EXP-LP-097A",
        "title": "Exact Finite-Hilbert Many-Body OS Transfer Audit, CAR/Slater-Condon Recovery, Pauli Shell Jumps & Living CliffordCLR Controls",
        "lean_module": "Foundation/Rung2_Matter_3D/LivingOSManyBodyFermionsGaugedAtomAndAlphaTransfer.lean",
        "environment": {
            "git_head": git_head,
            "git_worktree_dirty": git_dirty,
            "script_relpath": "experiments/lattice_physics/exp_lp097a_os_many_body_stiefel_audit.py",
            "script_sha256": script_sha,
            "lean_mod97_sha256": mod97_sha,
            "workers": args.workers,
            "elapsed_seconds": elapsed,
        },
        "parts": {
            "a1_os_and_nogo_wall1": a1,
            "a2_car_and_slater_condon": a2,
            "a3_ed_vs_stiefel_and_pauli_shells": a3,
            "a4_living_vs_frozen_controls": a4,
        },
        "checks": checks,
        "summary": {
            "checks_passed": sum(1 for v in checks.values() if v),
            "checks_total": len(checks),
            "all_passed": all(checks.values()),
            "elapsed_seconds": elapsed,
        },
    }

    fig_path = fig_dir / "fig103_exp_lp097a_os_many_body_stiefel_audit.png"
    make_figure(out_data, fig_path)
    fig_sha = hashlib.sha256(fig_path.read_bytes()).hexdigest()
    out_data["summary"]["figure_relpath"] = "experiments/lattice_physics/figures/fig103_exp_lp097a_os_many_body_stiefel_audit.png"
    out_data["summary"]["figure_sha256"] = fig_sha

    out_path = res_dir / "exp_lp097a_results.json"
    out_path.write_text(json.dumps(out_data, indent=2) + "\n", encoding="utf-8")
    out_sha = hashlib.sha256(out_path.read_bytes()).hexdigest()

    print(f"\n=== EXP-LP-097A DONE in {elapsed:.2f}s | Gates: {out_data['summary']['checks_passed']}/{out_data['summary']['checks_total']} | all_passed={out_data['summary']['all_passed']} ===")
    for k, v in checks.items():
        print(f"  [{'PASS' if v else 'FAIL'}] {k}")
    disp_out = out_path.relative_to(repo_root) if out_path.is_relative_to(repo_root) else out_path
    print(f"  Results: {disp_out} (sha256={out_sha[:16]})")
    if not out_data["summary"]["all_passed"]:
        raise SystemExit(1)


if __name__ == "__main__":
    main()

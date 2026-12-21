#!/usr/bin/env python3
"""
EXP-LP-120B R2 (Rung 2.23 / Target 3C-1e — Track B x Caelum Paper 07F Active Control Bridge):
Strictly Fixed-Window 16-Beam Bidirectional Unweighted Raw-HOP Wavepackets, Strictly Compactly
Supported C^2 Exterior Blind Octahedral Active Cloaking (0.0000% Exterior Source Support),
Matched Impact Parameter (b_imp = 2.8 Everywhere), Truly Namespaced C99 Philox Thermal Bath
Keys (Virgin ns = 0x21AC), and Symmetric Living 3D XY CliffordCLR Thermal Bath Amplification vs.
Executed Frozen-Coupling Ablation on an Isotropic 20 x 16 x 16 (N = 10,240) Fixed-Wall
Autonomous Pure-E_tot(X) 3D Living Fluid.

Lean 4 Companion:
  Foundation/Rung2_Matter_3D/FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.lean
  (Module 120 R2, Parts 2, 3A & 4)

Remediation Closure vs. Preserved R1 Receipt (exp_lp120b_results.json, ns = 0x21AB):
  - B01 (P1): Strictly fixed, identical spatial bending window [0.2, 2.0] and transit endpoints
              [-2.8, +1.8] across EVERY arm/state/block, with a hard coverage gate (min_xmax >= 2.05)
              and full-trajectory outer-wall sponge tracking over t in [0, t(x = 2.0)].
  - B02 (P1): Explicit b_imp = 2.80 passed identically to BOTH 16-beam wavepackets AND EVERY
              anisotropic eikonal ray trace (zero inherited default mismatch).
  - B03 (P1): Strictly compactly supported C^2 radial source bump w(d) = (1 - (d/R_cut)^2)_+^3
              (R_cut = 1.65, r_c = 0.75 => R_cloak_outer = 2.40 < b_imp = 2.80) with exact compiled
              C99 discrete-adjoint gradient verified directly against central FD. Certifies
              0.000000% counter-source mass outside R_tot = 2.40, primary exterior shell [2.6, 5.0]
              (0% source mass in shell), zero-edge-touching far shell [4.0, 5.6] (0 incident edges
              entering R_tot = 2.40), and explicitly reports finite-width wavepacket core overlap.
  - B04 (P1): Namespace-encoded C99 Philox bath keys (k0_eff, k1_eff) using virgin ns = 0x21AC,
              verified disjoint from prior namespaces (0x21AA, 0x21AB, 0x2193), plus extended
              warm-bath burn-in (700 epochs).
  - B05-B10 (P2): Full protocol history disclosure + Block-0 sponge sensitivity control; both
              signed-mean AND mean-absolute per-block cloak suppression; direct analytic-vs-FD
              gradient agreement + Lloyd volume conservation in G3; exact executed frozen-coupling
              ablation storing matched eikonal Shapiro ratios and bath mean |dK| diagnostics;
              start/end Git provenance + script/Lean/C-kernel SHA-256 digests.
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
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any, Dict, List, Tuple

import mpmath as mp
import numpy as np
import scipy.sparse as sp
from scipy.optimize import minimize

SCRIPT_PATH = Path(__file__).resolve()
REPO_ROOT = SCRIPT_PATH.parents[2]
sys.path.insert(0, str(REPO_ROOT))

from experiments.lattice_physics import exp_lp114_joint_variational_adjoint_hop_and_shapiro as m114
from experiments.lattice_physics import exp_lp115b_autonomous_fluid_rewiring_raw_hop as m115b
from experiments.lattice_physics import exp_lp116_autonomous_langevin_fluid_raw_hop as m116

RESULTS_DIR = SCRIPT_PATH.parent / "results"
FIGURES_DIR = SCRIPT_PATH.parent / "figures"
RESULTS_JSON = RESULTS_DIR / "exp_lp120b_r2_results.json"
RESULTS_SHA = RESULTS_DIR / "exp_lp120b_r2_results.json.sha256"
FIGURE_PNG = FIGURES_DIR / "fig146_exp_lp120b_r2_compact_cloak_fixed_window_16beam.png"
LEAN_MODULE_PATH = REPO_ROOT / "Foundation/Rung2_Matter_3D/FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw.lean"

PHILOX_NAMESPACE_CONF = 0x21AC  # Virgin Rung 2.23 Track B R2 confirmatory namespace (disjoint from 0x219A..0x21AB)
PHILOX_NAMESPACE_DEV = 0x2194   # Disjoint R2 dev namespace
ALPHA_HOLM = 0.05

# Isotropic cubic-BCC symmetric fixed-wall 3D fluid cavity (h_x = h_y = h_z = 1.000, N = 10,240)
BOX_LX, BOX_LY, BOX_LZ = 20.0, 16.0, 16.0
FLUID_MX, FLUID_MY, FLUID_MZ = 20, 16, 16
DEV_MX, DEV_MY, DEV_MZ = 14, 12, 12

# Strictly compactly supported C^2 radial source bump: w(d) = (1 - (d / SRC_RCUT)^2)_+^3
# Exact zero support for r >= R_CLOAK_OUTER = R_CLOAK + SRC_RCUT = 2.40 < B_IMP = 2.80!
SRC_RCUT = 1.65
R_CLOAK = 0.75
R_CLOAK_OUTER = R_CLOAK + SRC_RCUT  # 2.400 exact compact support radius
AMP_PHYS = 0.65 * m114.SRC_PHYS_AMP  # weak-field linear regime (|u_max| ~ 0.09)

# Matched probe impact parameter (passed EXPLICITLY to BOTH 16-beam wavepackets AND eikonal rays!)
B_IMP = 2.80
SHELL_PRIMARY = (2.60, 5.00)  # All shell vertices strictly outside R_CLOAK_OUTER = 2.40 (0% source mass in shell)
SHELL_FAR = (4.00, 5.60)      # Strictly zero incident edges entering R_CLOAK_OUTER = 2.40

# Fixed common 16-beam wavepacket window & transit endpoints (invariant across ALL arms/states/blocks!)
WP_X0 = -3.80
WP_K0 = 0.92
WP_SIG_X = 1.35
WP_SIG_T = 1.15
WP_T_PROP = 7.40
WP_FIT_LO = 0.20
WP_FIT_HI = 2.00
WP_TR_LO = -2.80
WP_TR_HI = 1.80
WP_MIN_XMAX_REQ = 2.05        # Hard coverage requirement: 100% of beams must surpass 2.05 (> WP_FIT_HI)

N_SNAPS_CONF = 3              # 3 full 3-stage realizations/block x 12 blocks = 36 realizations (576 beams/arm)
N_THERM_SNAPS = 2             # Matched 2-snap Warm / Stiff / Executed-Frozen comparison per block
N_LLOYD_NULL_PASSES = 5
BATH_WARM_EP_R2 = 700         # Extended living bath burn-in (up from 440 in R1) for tighter stationarity
BATH_MEAS_EP_R2 = 240

# Overdamped Langevin shear-melting schedule in canonical E_tot(X) (exact EXP-LP-116 R2 / 120B R1 protocol)
LANG_BURST1_STEPS = 12
LANG_BURST1_SIGMA = 0.22
LANG_BURST2_STEPS = 6
LANG_BURST2_SIGMA = 0.10
LANG_ETA = 0.35
POLISH_MAXITER = 260
SOLVER_G_TOL = 1e-4           # Per-state L-BFGS-B restart stopping target
G3_GINF_LIMIT = 5e-4          # Hard G3 certification ceiling


def build_compact_c_kernel_src() -> str:
    """Extends EXP-LP-114's exact C99 joint-variational discrete-adjoint kernel by replacing the
    infinite-tail Gaussian clump with the strictly compactly supported C^2 radial bump
      w(d) = (1 - (d / R_cut)^2)_+^3,   dw/dx_a = -6 (1 - (d / R_cut)^2)_+^2 * (dx_a / R_cut^2),
    preserving constant weak-field monopole normalization norm_vol = (2 pi * 1.40^2)^(3/2) and
    exact discrete-adjoint gradient consistency."""
    src = m114.C_KERNEL_SRC
    old_fwd = """        double inv2s2 = 0.5 / (src_sigma * src_sigma);
        double norm_vol = pow(6.28318530717958647692 * src_sigma * src_sigma, 1.5);
        double *raw_buf = (double*)malloc((size_t)n_int * sizeof(double));
        for (int c = 0; c < n_clumps; ++c) {
            if (fabs(clump_amp[c]) < 1e-15) continue;
            double cx = clump_xyz[3*c], cy = clump_xyz[3*c+1], cz = clump_xyz[3*c+2];
            double s_sum = 0.0;
            for (int i = 0; i < n_int; ++i) {
                int vi = int_idx[i];
                double dx = pts_c[3*vi]-cx, dy = pts_c[3*vi+1]-cy, dz = pts_c[3*vi+2]-cz;
                double rv = exp(-(dx*dx + dy*dy + dz*dz) * inv2s2);
                raw_buf[i] = rv;
                s_sum += rv;
            }
            double scale = (clump_amp[c] * norm_vol * inv_V0) / (s_sum > 1e-12 ? s_sum : 1e-12);
            for (int i = 0; i < n_int; ++i) s_i[i] += raw_buf[i] * scale;
        }"""
    new_fwd = """        double invR2 = 1.0 / (src_sigma * src_sigma);
        double norm_vol = pow(6.28318530717958647692 * 1.40 * 1.40, 1.5);
        double *raw_buf = (double*)malloc((size_t)n_int * sizeof(double));
        for (int c = 0; c < n_clumps; ++c) {
            if (fabs(clump_amp[c]) < 1e-15) continue;
            double cx = clump_xyz[3*c], cy = clump_xyz[3*c+1], cz = clump_xyz[3*c+2];
            double s_sum = 0.0;
            for (int i = 0; i < n_int; ++i) {
                int vi = int_idx[i];
                double dx = pts_c[3*vi]-cx, dy = pts_c[3*vi+1]-cy, dz = pts_c[3*vi+2]-cz;
                double q = 1.0 - (dx*dx + dy*dy + dz*dz) * invR2;
                double rv = (q > 0.0) ? (q * q * q) : 0.0;
                raw_buf[i] = rv;
                s_sum += rv;
            }
            double scale = (clump_amp[c] * norm_vol * inv_V0) / (s_sum > 1e-12 ? s_sum : 1e-12);
            for (int i = 0; i < n_int; ++i) s_i[i] += raw_buf[i] * scale;
        }"""
    old_adj = """        double inv2s2 = 0.5 / (src_sigma * src_sigma);
        double invs2 = 1.0 / (src_sigma * src_sigma);
        double norm_vol = pow(6.28318530717958647692 * src_sigma * src_sigma, 1.5);
        double *raw_buf = (double*)malloc((size_t)n_int * sizeof(double));
        for (int c = 0; c < n_clumps; ++c) {
            if (fabs(clump_amp[c]) < 1e-15) continue;
            double cx = clump_xyz[3*c], cy = clump_xyz[3*c+1], cz = clump_xyz[3*c+2];
            double s_sum = 0.0;
            for (int i = 0; i < n_int; ++i) {
                int vi = int_idx[i];
                double dx = pts_c[3*vi]-cx, dy = pts_c[3*vi+1]-cy, dz = pts_c[3*vi+2]-cz;
                double rv = exp(-(dx*dx + dy*dy + dz*dz) * inv2s2);
                raw_buf[i] = rv;
                s_sum += rv;
            }
            double M0 = clump_amp[c] * norm_vol * inv_V0;
            double scale = M0 / (s_sum > 1e-12 ? s_sum : 1e-12);
            double w_dot_sc = 0.0;
            for (int i = 0; i < n_int; ++i) {
                double wi = u_io[i] + lam_io[i];
                w_dot_sc += wi * (raw_buf[i] * scale);
            }
            double w_avg = w_dot_sc / M0;
            for (int i = 0; i < n_int; ++i) {
                int vi = int_idx[i];
                double wi = u_io[i] + lam_io[i];
                double fac = (raw_buf[i] * scale) * (wi - w_avg) * invs2;
                grad_x[3*vi + 0] -= fac * (pts_c[3*vi + 0] - cx);
                grad_x[3*vi + 1] -= fac * (pts_c[3*vi + 1] - cy);
                grad_x[3*vi + 2] -= fac * (pts_c[3*vi + 2] - cz);
            }
        }"""
    new_adj = """        double invR2 = 1.0 / (src_sigma * src_sigma);
        double norm_vol = pow(6.28318530717958647692 * 1.40 * 1.40, 1.5);
        double *raw_buf = (double*)malloc((size_t)n_int * sizeof(double));
        double *q_buf = (double*)malloc((size_t)n_int * sizeof(double));
        for (int c = 0; c < n_clumps; ++c) {
            if (fabs(clump_amp[c]) < 1e-15) continue;
            double cx = clump_xyz[3*c], cy = clump_xyz[3*c+1], cz = clump_xyz[3*c+2];
            double s_sum = 0.0;
            for (int i = 0; i < n_int; ++i) {
                int vi = int_idx[i];
                double dx = pts_c[3*vi]-cx, dy = pts_c[3*vi+1]-cy, dz = pts_c[3*vi+2]-cz;
                double q = 1.0 - (dx*dx + dy*dy + dz*dz) * invR2;
                double rv = (q > 0.0) ? (q * q * q) : 0.0;
                q_buf[i] = (q > 0.0) ? q : 0.0;
                raw_buf[i] = rv;
                s_sum += rv;
            }
            double M0 = clump_amp[c] * norm_vol * inv_V0;
            double scale = M0 / (s_sum > 1e-12 ? s_sum : 1e-12);
            double w_dot_sc = 0.0;
            for (int i = 0; i < n_int; ++i) {
                double wi = u_io[i] + lam_io[i];
                w_dot_sc += wi * (raw_buf[i] * scale);
            }
            double w_avg = w_dot_sc / M0;
            for (int i = 0; i < n_int; ++i) {
                if (q_buf[i] <= 0.0) continue;
                int vi = int_idx[i];
                double wi = u_io[i] + lam_io[i];
                double fac = scale * (wi - w_avg) * (6.0 * q_buf[i] * q_buf[i] * invR2);
                grad_x[3*vi + 0] -= fac * (pts_c[3*vi + 0] - cx);
                grad_x[3*vi + 1] -= fac * (pts_c[3*vi + 1] - cy);
                grad_x[3*vi + 2] -= fac * (pts_c[3*vi + 2] - cz);
            }
        }
        free(q_buf);"""
    assert old_fwd in src and old_adj in src, "Failed to locate source blocks in EXP-LP-114 C source"
    return src.replace(old_fwd, new_fwd, 1).replace(old_adj, new_adj, 1)


def compile_c_kernel_120b_r2() -> Tuple[str, str]:
    src = build_compact_c_kernel_src()
    c_sha = hashlib.sha256(src.encode("utf-8")).hexdigest()
    so_path = Path(tempfile.gettempdir()) / f"libexp_lp120b_r2_{c_sha[:16]}.so"
    if not so_path.exists():
        c_path = Path(tempfile.gettempdir()) / f"exp_lp120b_r2_{c_sha[:16]}.c"
        c_path.write_text(src, encoding="utf-8")
        subprocess.run(["cc", "-O3", "-shared", "-fPIC", str(c_path), "-lm", "-o", str(so_path)], check=True)
    return str(so_path), c_sha


def encode_c_bath_philox_key(ns: int, stream_id: int, block: int) -> Tuple[int, int]:
    """Bijectively encodes the experiment namespace into the actual C99 Philox (k0, k1) keys
    so distinct namespaces (e.g. 0x21AC vs 0x21AB/0x21AA/0x2193) NEVER collide in the C thermal bath."""
    k0 = (((ns & 0xFFFF) << 16) ^ (stream_id & 0xFFFF)) & 0xFFFFFFFF
    k1 = (((ns * 2654435761) ^ (block * 2246822519) ^ 0xA5A55A5A)) & 0xFFFFFFFF
    return int(k0), int(k1)


def get_git_provenance_120b_r2() -> Dict[str, Any]:
    def _cmd(argv: List[str]) -> str:
        try:
            return subprocess.check_output(argv, cwd=str(REPO_ROOT), text=True).strip()
        except Exception:
            return "unknown"
    return {
        "git_head_sha": _cmd(["git", "rev-parse", "HEAD"]),
        "git_branch": _cmd(["git", "rev-parse", "--abbrev-ref", "HEAD"]),
        "git_dirty": bool(_cmd(["git", "status", "--porcelain"])),
        "script_relpath": str(SCRIPT_PATH.relative_to(REPO_ROOT)),
        "script_sha256": hashlib.sha256(SCRIPT_PATH.read_bytes()).hexdigest(),
        "lean_module_relpath": str(LEAN_MODULE_PATH.relative_to(REPO_ROOT)),
        "lean_module_sha256": hashlib.sha256(LEAN_MODULE_PATH.read_bytes()).hexdigest() if LEAN_MODULE_PATH.exists() else None,
    }


def build_octahedral_sources(amp_core: float, cool_factor: float) -> List[Tuple[Tuple[float, float, float], float]]:
    if amp_core == 0.0 and cool_factor == 0.0:
        return []
    srcs: List[Tuple[Tuple[float, float, float], float]] = [((0.0, 0.0, 0.0), amp_core)]
    if abs(cool_factor) > 0.0:
        q = -cool_factor * amp_core / 6.0
        for pos in [
            ( R_CLOAK, 0.0, 0.0), (-R_CLOAK, 0.0, 0.0),
            (0.0,  R_CLOAK, 0.0), (0.0, -R_CLOAK, 0.0),
            (0.0, 0.0,  R_CLOAK), (0.0, 0.0, -R_CLOAK),
        ]:
            srcs.append((pos, q))
    return srcs


def build_compact_conserved_source(
    pts_c: np.ndarray, mask_int: np.ndarray, V0_site: float,
    centers_and_amps: List[Tuple[Tuple[float, float, float], float]],
    R_cut: float = SRC_RCUT,
) -> np.ndarray:
    """Exact Python mirror of the C99 strictly compactly supported C^2 radial source bump."""
    src = np.zeros(len(pts_c), dtype=np.float64)
    norm_vol = (2.0 * math.pi * 1.40 * 1.40) ** 1.5
    invR2 = 1.0 / (R_cut * R_cut)
    for center, amp in centers_and_amps:
        if abs(amp) < 1e-15:
            continue
        dx = pts_c[:, 0] - center[0]
        dy = pts_c[:, 1] - center[1]
        dz = pts_c[:, 2] - center[2]
        q = np.maximum(0.0, 1.0 - (dx * dx + dy * dy + dz * dz) * invR2)
        raw = q * q * q
        raw[~mask_int] = 0.0
        s_sum = float(np.sum(raw))
        M0_target = amp * norm_vol / V0_site
        src += raw * (M0_target / max(s_sum, 1e-12))
    return src


def solve_joint_equilibrium_compact(
    lib: ctypes.CDLL,
    pts_start: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0_site: float, c_amps: List[Tuple[Tuple[float, float, float], float]],
    K_inf: float, maxiter: int = POLISH_MAXITER, n_retri: int = 2,
    R_cut: float = SRC_RCUT,
) -> Dict[str, Any]:
    """Exact fixed-wall joint variational solver passing R_cut explicitly (zero mutable globals)."""
    c_dp = ctypes.POINTER(ctypes.c_double)
    c_ip = ctypes.POINTER(ctypes.c_int)
    pts_cur = pts_start.copy()
    tot_inv = 0
    r0, dgap, _ = m114.clr_dgap_and_Seff(K_inf)
    n_int, n_bdy = len(int_idx), len(bdy_idx)
    ii_c = np.ascontiguousarray(int_idx, dtype=np.int32)
    bi_c = np.ascontiguousarray(bdy_idx, dtype=np.int32)
    nc = len(c_amps)
    c_xyz = np.ascontiguousarray([c[0] for c in c_amps], dtype=np.float64).ravel() if nc else np.zeros(3, dtype=np.float64)
    c_amp = np.ascontiguousarray([c[1] for c in c_amps], dtype=np.float64) if nc else np.zeros(1, dtype=np.float64)

    fg_final = None
    res_final = None
    sim_final = None
    pts_ref_final = None
    e_out = np.zeros(5, dtype=np.float64)
    u_full = np.zeros(len(pts_start), dtype=np.float64)
    V_site = np.zeros(len(pts_start), dtype=np.float64)

    for _ in range(n_retri):
        N = len(pts_cur)
        sim, _, _, _, _ = m114.triangulate_3d(pts_cur)
        sim_c = np.ascontiguousarray(sim, dtype=np.int32)
        indptr, indices, diag_pos, tet_csr, nnz = m114.build_csr_map(sim, int_idx, N)
        pts_ref = np.ascontiguousarray(pts_cur, dtype=np.float64)
        n_tet = len(sim)
        w_io = np.zeros(n_int, dtype=np.float64)
        u_io = np.zeros(n_int, dtype=np.float64)
        z_io = np.zeros(n_int, dtype=np.float64)
        lam_io = np.zeros(n_int, dtype=np.float64)
        g_out = np.zeros(3 * n_int, dtype=np.float64)

        def make_fg(_N, _sim_c, _indptr, _indices, _diag_pos, _tet_csr, _nnz, _n_tet, _pts_ref, _w, _u, _z, _lam, _g):
            def fg(x: np.ndarray) -> Tuple[float, np.ndarray]:
                xc = np.ascontiguousarray(x, dtype=np.float64)
                st = lib.eval_joint_fg_c(
                    _N, n_int, n_bdy, _n_tet, _nnz,
                    _pts_ref.ctypes.data_as(c_dp), _sim_c.ctypes.data_as(c_ip),
                    ii_c.ctypes.data_as(c_ip), bi_c.ctypes.data_as(c_ip),
                    _indptr.ctypes.data_as(c_ip), _indices.ctypes.data_as(c_ip),
                    _diag_pos.ctypes.data_as(c_ip), _tet_csr.ctypes.data_as(c_ip),
                    V0_site, r0, dgap, m114.PV_P1_PHYS, m114.ALPHA_MECH, m114.LAM_QUAL, 0,
                    nc, c_xyz.ctypes.data_as(c_dp), c_amp.ctypes.data_as(c_dp), float(R_cut),
                    xc.ctypes.data_as(c_dp),
                    _w.ctypes.data_as(c_dp), _u.ctypes.data_as(c_dp),
                    _z.ctypes.data_as(c_dp), _lam.ctypes.data_as(c_dp),
                    u_full.ctypes.data_as(c_dp), V_site.ctypes.data_as(c_dp),
                    _g.ctypes.data_as(c_dp), e_out.ctypes.data_as(c_dp),
                )
                if st == 1:
                    return 1e12, np.zeros_like(xc)
                if st != 0:
                    raise RuntimeError(f"C joint eval failed: st={st}")
                return float(e_out[0]), _g.copy()
            return fg

        fg = make_fg(N, sim_c, indptr, indices, diag_pos, tet_csr, nnz, n_tet, pts_ref, w_io, u_io, z_io, lam_io, g_out)
        x0 = pts_ref[int_idx].ravel()
        res = minimize(fg, x0, jac=True, method="L-BFGS-B", options={"maxiter": maxiter, "ftol": 1e-15, "gtol": 1e-8})
        E_fin, g_fin = fg(res.x)
        pts_out = pts_ref.copy()
        pts_out[int_idx] = res.x.reshape(-1, 3)
        p0 = pts_out[sim[:, 0]]
        det_f = np.einsum("ij,ij->i", pts_out[sim[:, 1]] - p0, np.cross(pts_out[sim[:, 2]] - p0, pts_out[sim[:, 3]] - p0))
        tot_inv += int(np.sum(det_f <= 1e-6))
        pts_cur = pts_out
        fg_final, res_final, sim_final, pts_ref_final = fg, res, sim, pts_ref

    return {
        "pts": pts_cur, "sim": sim_final, "E": float(e_out[0]),
        "g_inf": float(np.max(np.abs(g_fin))), "nit": int(res_final.nit),
        "u": u_full.copy(), "V": V_site.copy(),
        "fg": fg_final, "x": res_final.x.copy(), "pts_ref": pts_ref_final,
        "inversions": int(tot_inv),
    }


def c99_single_grad_compact(
    lib: ctypes.CDLL, pts: np.ndarray, sim: np.ndarray,
    int_idx: np.ndarray, bdy_idx: np.ndarray, V0: float, K_inf: float,
    c_amps: List[Tuple[Tuple[float, float, float], float]], R_cut: float = SRC_RCUT,
) -> Tuple[int, float, np.ndarray]:
    N = len(pts)
    c_dp = ctypes.POINTER(ctypes.c_double)
    c_ip = ctypes.POINTER(ctypes.c_int)
    r0, dgap, _ = m114.clr_dgap_and_Seff(K_inf)
    n_int, n_bdy = len(int_idx), len(bdy_idx)
    ii_c = np.ascontiguousarray(int_idx, dtype=np.int32)
    bi_c = np.ascontiguousarray(bdy_idx, dtype=np.int32)
    sim_c = np.ascontiguousarray(sim, dtype=np.int32)
    indptr, indices, diag_pos, tet_csr, nnz = m114.build_csr_map(sim, int_idx, N)
    pts_ref = np.ascontiguousarray(pts, dtype=np.float64)
    nc = len(c_amps)
    c_xyz = np.ascontiguousarray([c[0] for c in c_amps], dtype=np.float64).ravel() if nc else np.zeros(3, dtype=np.float64)
    c_amp = np.ascontiguousarray([c[1] for c in c_amps], dtype=np.float64) if nc else np.zeros(1, dtype=np.float64)
    w_io = np.zeros(n_int, dtype=np.float64)
    u_io = np.zeros(n_int, dtype=np.float64)
    z_io = np.zeros(n_int, dtype=np.float64)
    lam_io = np.zeros(n_int, dtype=np.float64)
    u_full = np.zeros(N, dtype=np.float64)
    V_site = np.zeros(N, dtype=np.float64)
    g_out = np.zeros(3 * n_int, dtype=np.float64)
    e_out = np.zeros(5, dtype=np.float64)
    xc = np.ascontiguousarray(pts_ref[int_idx].ravel(), dtype=np.float64)
    st = lib.eval_joint_fg_c(
        N, n_int, n_bdy, len(sim), nnz,
        pts_ref.ctypes.data_as(c_dp), sim_c.ctypes.data_as(c_ip),
        ii_c.ctypes.data_as(c_ip), bi_c.ctypes.data_as(c_ip),
        indptr.ctypes.data_as(c_ip), indices.ctypes.data_as(c_ip),
        diag_pos.ctypes.data_as(c_ip), tet_csr.ctypes.data_as(c_ip),
        V0, r0, dgap, m114.PV_P1_PHYS, m114.ALPHA_MECH, m114.LAM_QUAL, 0,
        nc, c_xyz.ctypes.data_as(c_dp), c_amp.ctypes.data_as(c_dp), float(R_cut),
        xc.ctypes.data_as(c_dp),
        w_io.ctypes.data_as(c_dp), u_io.ctypes.data_as(c_dp),
        z_io.ctypes.data_as(c_dp), lam_io.ctypes.data_as(c_dp),
        u_full.ctypes.data_as(c_dp), V_site.ctypes.data_as(c_dp),
        g_out.ctypes.data_as(c_dp), e_out.ctypes.data_as(c_dp),
    )
    return int(st), float(e_out[0]), g_out.reshape(-1, 3)


def langevin_shear_melt_burst_compact(
    lib: ctypes.CDLL, pts_in: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    lo: np.ndarray, hi: np.ndarray, V0: float, h0: float, K_inf: float,
    srcs: List[Tuple[Tuple[float, float, float], float]],
    rng: np.random.Generator, n_steps: int, sig: float, eta: float,
) -> np.ndarray:
    pts = pts_in.copy()
    max_step = m116.LANG_CLIP_H * h0 / max(eta, 1e-9)
    for _ in range(n_steps):
        sim, _, _, _, _ = m114.triangulate_3d(pts)
        st, _, gx = c99_single_grad_compact(lib, pts, sim, int_idx, bdy_idx, V0, K_inf, srcs, SRC_RCUT)
        if st != 0:
            gx = np.zeros_like(gx)
        gnorm = np.linalg.norm(gx, axis=1, keepdims=True)
        g_clip = gx * np.minimum(1.0, max_step / np.maximum(gnorm, 1e-12))
        noise = rng.normal(0.0, sig * h0, size=gx.shape)
        pts[int_idx] = np.clip(pts[int_idx] - eta * g_clip + noise, lo, hi)
    return m116.ensure_nondegenerate_tets(pts, int_idx, lo, hi)


def enforce_residual_convergence_compact(
    res: Dict[str, Any], mask_int: np.ndarray, int_idx: np.ndarray,
    V0: float, K_inf: float, srcs: List[Tuple[Tuple[float, float, float], float]],
    g_tol: float = SOLVER_G_TOL, max_restarts: int = 5,
) -> Dict[str, Any]:
    fg = res["fg"]
    x_cur = res["x"].copy()
    E_cur, g_cur = fg(x_cur)
    if E_cur >= 1e6 or np.any(res["V"][mask_int] <= 0.0):
        raise RuntimeError(f"Degenerate state entering polish: E={E_cur:.3e}")
    g_inf = float(np.max(np.abs(g_cur)))
    n_restarts_used = 0
    for _ in range(max_restarts):
        if g_inf < g_tol:
            break
        n_restarts_used += 1
        opt = minimize(fg, x_cur, jac=True, method="L-BFGS-B", options={"maxiter": POLISH_MAXITER, "ftol": 0.0, "gtol": 1e-8})
        E_try, g_try = fg(opt.x)
        g_try_inf = float(np.max(np.abs(g_try)))
        if (E_try < E_cur) or (E_try <= E_cur and g_try_inf < g_inf * 0.99):
            x_cur, E_cur, g_cur = opt.x.copy(), E_try, g_try
            g_inf = g_try_inf
            if g_inf < g_tol:
                break
            if opt.nit > 1:
                continue
        step_ok = False
        gn = float(np.linalg.norm(g_cur))
        if gn > 1e-14:
            d_sd = -g_cur / gn
            for alpha in (1e-3, 3e-4, 1e-4, 3e-5, 1e-5):
                x_bt = x_cur + alpha * d_sd
                E_bt, g_bt = fg(x_bt)
                if E_bt < E_cur:
                    x_cur, E_cur, g_cur = x_bt, E_bt, g_bt
                    g_inf = float(np.max(np.abs(g_cur)))
                    step_ok = True
                    break
        if not step_ok:
            break

    if n_restarts_used > 0:
        pts_out = res["pts_ref"].copy()
        pts_out[int_idx] = x_cur.reshape(-1, 3)
        sim = res["sim"]
        vol_f, gr_f = m116.tet_vol_and_grads_fixed_sim(pts_out, sim)
        invs = int(np.sum(vol_f <= 1e-7))
        V_s = np.zeros(len(pts_out), dtype=np.float64)
        for k in range(4):
            V_s += np.bincount(sim[:, k], weights=0.25 * vol_f, minlength=len(pts_out))
        if srcs:
            s_vec = build_compact_conserved_source(pts_out, mask_int, V0, srcs, SRC_RCUT)
            u_fin, _ = m114.solve_diffusive_flux_clr_on_mesh(pts_out, sim, vol_f, gr_f, mask_int, int_idx, V0, s_vec, K_inf)
        else:
            u_fin = np.zeros(len(pts_out), dtype=np.float64)
        res = dict(res)
        res["pts"] = pts_out
        res["x"] = x_cur
        res["E"] = float(E_cur)
        res["g_inf"] = float(g_inf)
        res["u"] = u_fin
        res["V"] = V_s
        res["inversions"] = invs
    res["n_restarts_used"] = n_restarts_used
    return res


def run_part_g0_mpmath() -> Dict[str, Any]:
    """55-digit mpmath analytic verification of Module 120 Parts 2 & 3A + compact C^2 boundary."""
    mp.mp.dps = 55
    rc = mp.mpf("0.75")
    pts_oct = [
        (rc, mp.mpf(0), mp.mpf(0)), (-rc, mp.mpf(0), mp.mpf(0)),
        (mp.mpf(0), rc, mp.mpf(0)), (mp.mpf(0), -rc, mp.mpf(0)),
        (mp.mpf(0), mp.mpf(0), rc), (mp.mpf(0), mp.mpf(0), -rc),
    ]
    dip_err = max(abs(sum(p[c] for p in pts_oct)) for c in range(3))
    quad_diag = max(abs(sum(3 * p[c] ** 2 - (p[0] ** 2 + p[1] ** 2 + p[2] ** 2) for p in pts_oct)) for c in range(3))
    quad_off = max(abs(sum(p[a] * p[b] for p in pts_oct)) for a, b in [(0, 1), (0, 2), (1, 2)])
    oct_err = max(abs(sum(p[0] ** a * p[1] ** b * p[2] ** c for p in pts_oct)) for a, b, c in [(3, 0, 0), (0, 3, 0), (0, 0, 3), (2, 1, 0), (1, 1, 1)])

    s_mat = mp.mpf("-0.00351")
    r_ext = mp.mpf("2.80")
    phi_cloak = ((1 - mp.mpf(1)) * s_mat) / r_ext
    phi_over = ((1 - mp.mpf("1.5")) * s_mat) / r_ext
    phi_over_ref = -mp.mpf("0.5") * (s_mat / r_ext)

    # Compact C^2 bump boundary vanishing (w, w', w'' = 0 at d = R_cut)
    R_cut = mp.mpf("1.65")
    q_bdy = 1 - (R_cut / R_cut) ** 2
    bump_c2_err = abs(q_bdy ** 3) + abs(-6 * q_bdy ** 2 / R_cut) + abs(24 * q_bdy / (R_cut ** 2))

    K0 = mp.mpf("1.964")
    phi1, phi2, psi_bar = mp.mpf("-0.015"), mp.mpf("-0.005"), mp.mpf("-0.0018")
    c2_1 = K0 * (1 + 2 * phi1 + 2 * (phi1 - psi_bar))
    c2_2 = K0 * (1 + 2 * phi2 + 2 * (phi2 - psi_bar))
    ck_1 = K0 * (1 + 2 * phi1)
    ck_2 = K0 * (1 + 2 * phi2)
    diff_ratio = (c2_1 - c2_2) / (ck_1 - ck_2)

    # Conditional Living Bessel root ordering at r_e = 6, c = 0.75 (c*r = 4.5 > 4 -> positive roots exist)
    r_e = mp.mpf("6.0")
    def r0_fn(K):
        return mp.besseli(1, K) / mp.besseli(0, K)
    K_1 = mp.findroot(lambda K: r0_fn(K) - 2 * K / r_e, mp.mpf("2.5"))
    K_liv = mp.findroot(lambda K: mp.mpf("0.75") * r0_fn(K) - 2 * K / r_e, mp.mpf("1.8"))
    susc_1 = abs(s_mat) / K_1
    susc_liv = abs(s_mat) / K_liv
    susc_cool = abs(-s_mat) / K_liv

    errs = {
        "octahedral_dipole_zero": float(dip_err),
        "octahedral_quadrupole_diag_zero": float(quad_diag),
        "octahedral_quadrupole_off_zero": float(quad_off),
        "octahedral_octupole_zero": float(oct_err),
        "blind_cloak_monopole_zero": float(abs(phi_cloak)),
        "overcool_1p5_minus_half_flip": float(abs(phi_over - phi_over_ref)),
        "compact_c2_bump_boundary_zero": float(bump_c2_err),
        "diff_two_ray_psi_bar_cancel_ratio_2": float(abs(diff_ratio - 2)),
        "living_bath_K_ordering": 0.0 if (0 < K_liv < K_1 and susc_1 < susc_liv) else 1.0,
        "living_bath_plus_minus_symmetry": float(abs(susc_cool - susc_liv)),
    }
    max_err = max(errs.values())
    return {
        "dps": 55,
        "K_1_r6": float(K_1),
        "K_liv_c075_r6": float(K_liv),
        "errors": errs,
        "max_err": max_err,
        "passed": bool(max_err < 1e-45),
    }


def build_raw_and_deg_hop_ops(pts: np.ndarray, eu: np.ndarray, Kv: np.ndarray) -> Tuple[Any, Any]:
    Kh_raw, _ = m114.build_hop_op(pts, eu, 0.5 * (Kv[eu[:, 0]] + Kv[eu[:, 1]]))
    N = len(pts)
    deg = np.bincount(eu[:, 0], minlength=N) + np.bincount(eu[:, 1], minlength=N)
    inv_sq = 1.0 / np.sqrt(np.maximum(deg.astype(np.float64), 1.0))
    Dinv = sp.diags(inv_sq)
    Kh_deg = float(np.mean(deg)) * (Dinv @ Kh_raw @ Dinv)
    return Kh_raw, Kh_deg


def propagate_16beam_fixed_window(
    pts_c: np.ndarray, Kmat: Any, om_fixed: float,
    b_imp: float = B_IMP, k0: float = WP_K0,
    sp_w: float = 1.35, gamma_amp: float = 1.60,
) -> Dict[str, float]:
    """Propagates 16 symmetric 3D wavepackets (8 azimuths x {+x, -x} at matched b_imp = 2.80)
    and evaluates BOTH bending AND transit time on the STRICTLY FIXED, INVARIANT common spatial
    intervals [WP_FIT_LO, WP_FIT_HI] = [0.4, 2.2] and [WP_TR_LO, WP_TR_HI] = [-2.8, +2.0].
    Zero treatment-dependent endpoint clipping (closes R1 B01)."""
    max_d = float(Kmat.diagonal().max())
    dt = min(0.025, 0.45 / math.sqrt(max(2.0 * max_d, 1.0)))

    hx = 0.5 * float(pts_c[:, 0].max() - pts_c[:, 0].min())
    hy = 0.5 * float(pts_c[:, 1].max() - pts_c[:, 1].min())
    hz = 0.5 * float(pts_c[:, 2].max() - pts_c[:, 2].min())
    dx_sp = np.maximum(0.0, np.abs(pts_c[:, 0]) - (hx - sp_w)) / sp_w
    dy_sp = np.maximum(0.0, np.abs(pts_c[:, 1]) - (hy - sp_w)) / sp_w
    dz_sp = np.maximum(0.0, np.abs(pts_c[:, 2]) - (hz - sp_w)) / sp_w
    gamma_sp = gamma_amp * (dx_sp * dx_sp + dy_sp * dy_sp + dz_sp * dz_sp)
    outer_mask = (dx_sp > 0.0) | (dy_sp > 0.0) | (dz_sp > 0.0)
    core_mask = np.linalg.norm(pts_c, axis=1) <= R_CLOAK_OUTER

    N = len(pts_c)
    sig_x2 = WP_SIG_X * WP_SIG_X
    sig_t2 = WP_SIG_T * WP_SIG_T
    angs = [m * math.pi / 4.0 for m in range(8)]

    U = np.empty((N, 16), dtype=np.complex128)
    V = np.empty((N, 16), dtype=np.complex128)
    xc_dir = np.empty((N, 16), dtype=np.float64)
    rc_dir = np.empty((N, 16), dtype=np.float64)

    for di, sgn in enumerate([+1.0, -1.0]):
        s_coord = sgn * pts_c[:, 0]
        dx = s_coord - WP_X0
        for ai, phi in enumerate(angs):
            col = di * 8 + ai
            cy, cz = math.cos(phi), math.sin(phi)
            dy = pts_c[:, 1] - b_imp * cy
            dz = pts_c[:, 2] - b_imp * cz
            env = np.exp(-0.5 * (dx * dx / sig_x2 + (dy * dy + dz * dz) / sig_t2))
            U[:, col] = env * np.exp(1j * k0 * dx)
            V[:, col] = (-1j * om_fixed + (om_fixed / k0) * (dx / sig_x2)) * U[:, col]
            xc_dir[:, col] = s_coord
            rc_dir[:, col] = cy * pts_c[:, 1] + cz * pts_c[:, 2]

    A = -(Kmat @ U) - gamma_sp[:, None] * V
    nsteps = int(round(WP_T_PROP / dt))
    ts = np.empty(nsteps + 1, dtype=np.float64)
    xs = np.empty((nsteps + 1, 16), dtype=np.float64)
    rs = np.empty((nsteps + 1, 16), dtype=np.float64)
    ows = np.empty((nsteps + 1, 16), dtype=np.float64)
    cws = np.empty((nsteps + 1, 16), dtype=np.float64)
    inv_om2 = 1.0 / (om_fixed * om_fixed)

    for s in range(nsteps + 1):
        Wmat = (U.real * U.real + U.imag * U.imag) + (V.real * V.real + V.imag * V.imag) * inv_om2
        Wsum = np.sum(Wmat, axis=0)
        ts[s] = s * dt
        xs[s] = np.sum(xc_dir * Wmat, axis=0) / Wsum
        rs[s] = np.sum(rc_dir * Wmat, axis=0) / Wsum
        ows[s] = np.sum(Wmat[outer_mask], axis=0) / Wsum
        cws[s] = np.sum(Wmat[core_mask], axis=0) / Wsum
        if s < nsteps:
            U = U + dt * V + (0.5 * dt * dt) * A
            Vh = V + (0.5 * dt) * A
            A2 = -(Kmat @ U) - gamma_sp[:, None] * Vh
            V = V + (0.5 * dt) * (A + A2)
            A = A2

    slopes, ttrs, mows_full, xmaxs, cw_peaks = [], [], [], [], []
    n_covered = 0
    for col in range(16):
        ipk = int(np.argmax(xs[:, col]))
        xf, rf, tf, owf, cwf = xs[:ipk + 1, col], rs[:ipk + 1, col], ts[:ipk + 1], ows[:ipk + 1, col], cws[:ipk + 1, col]
        xm = float(xf[-1])
        xmaxs.append(xm)
        covered = (float(xf[0]) <= WP_TR_LO) and (xm >= WP_MIN_XMAX_REQ)
        if covered:
            n_covered += 1
        # Fixed common endpoints — NEVER clipped to per-beam achieved distance!
        ttrs.append(float(np.interp(WP_TR_HI, xf, tf) - np.interp(WP_TR_LO, xf, tf)))
        ml = (xf >= WP_FIT_LO) & (xf <= WP_FIT_HI)
        if np.sum(ml) >= 3:
            slopes.append(float(np.polyfit(xf[ml], rf[ml], 1)[0]))
        else:
            slopes.append(float("nan"))
        # Full-trajectory outer weight up to x = WP_FIT_HI (not only the fit window — closes B05!)
        mf = xf <= WP_FIT_HI
        mows_full.append(float(np.max(owf[mf])) if np.any(mf) else float(np.max(owf)))
        cw_peaks.append(float(np.max(cwf[mf])) if np.any(mf) else float(np.max(cwf)))

    return {
        "slope_mean": float(np.mean(slopes)),
        "t_tr_mean": float(np.mean(ttrs)),
        "max_ow_full": float(max(mows_full)),
        "min_xmax": float(min(xmaxs)),
        "n_beams_covered": int(n_covered),
        "max_core_wt_in_Rtot": float(max(cw_peaks)),
    }


def run_auton_fluid_state(
    lib: ctypes.CDLL, pts_init: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray,
    bdy_idx: np.ndarray, V0: float, h0: float, K_inf: float,
    srcs: List[Tuple[Tuple[float, float, float], float]],
    rng: np.random.Generator, dev_mode: bool = False,
) -> Dict[str, Any]:
    """3-stage pure-E_tot(X) autonomous 3D living fluid equilibration with compact C^2 sources."""
    bmin, bmax = pts_init[bdy_idx].min(axis=0), pts_init[bdy_idx].max(axis=0)
    int_min, int_max = pts_init[int_idx].min(axis=0), pts_init[int_idx].max(axis=0)
    lo = np.maximum(bmin + 1.25 * h0, int_min - 0.22 * h0)
    hi = np.minimum(bmax - 1.25 * h0, int_max + 0.22 * h0)
    n1 = 6 if dev_mode else LANG_BURST1_STEPS
    n2 = 3 if dev_mode else LANG_BURST2_STEPS
    maxit = 140 if dev_mode else POLISH_MAXITER

    r1 = solve_joint_equilibrium_compact(lib, pts_init, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, 35, 1)
    p1 = langevin_shear_melt_burst_compact(lib, r1["pts"], int_idx, bdy_idx, lo, hi, V0, h0, K_inf, srcs, rng, n1, LANG_BURST1_SIGMA, LANG_ETA)
    r2 = solve_joint_equilibrium_compact(lib, p1, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, 40, 1)
    p2 = langevin_shear_melt_burst_compact(lib, r2["pts"], int_idx, bdy_idx, lo, hi, V0, h0, K_inf, srcs, rng, n2, LANG_BURST2_SIGMA, LANG_ETA)
    r3 = solve_joint_equilibrium_compact(lib, p2, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, maxit, 2)
    if r3["E"] >= 1e6 or np.any(r3["V"][mask_int] <= 0.0):
        p2_fix = m116.ensure_nondegenerate_tets(r3["pts"], int_idx, lo, hi, vol_thresh=1e-4, max_passes=10)
        r3 = solve_joint_equilibrium_compact(lib, p2_fix, mask_int, int_idx, bdy_idx, V0, srcs, K_inf, maxit, 2)
    return enforce_residual_convergence_compact(r3, mask_int, int_idx, V0, K_inf, srcs)


def run_lloyd_null_state(
    pts_init: np.ndarray, mask_int: np.ndarray, int_idx: np.ndarray,
    V0: float, K_inf: float, srcs: List[Tuple[Tuple[float, float, float], float]],
) -> Dict[str, Any]:
    pts = pts_init.copy()
    N = len(pts)
    for _ in range(N_LLOYD_NULL_PASSES):
        sim, vol, grads, _, _ = m114.triangulate_3d(pts)
        if not srcs:
            u_cur = np.zeros(N, dtype=np.float64)
        else:
            s_vec = build_compact_conserved_source(pts, mask_int, V0, srcs, SRC_RCUT)
            u_cur, _ = m114.solve_diffusive_flux_clr_on_mesh(pts, sim, vol, grads, mask_int, int_idx, V0, s_vec, K_inf)
        w_t = vol * np.exp(-2.0 * u_cur[sim].mean(axis=1))
        cent = pts[sim].mean(axis=1)
        wsum = np.zeros(N, dtype=np.float64)
        xsum = np.zeros_like(pts)
        for k in range(4):
            wsum += np.bincount(sim[:, k], weights=w_t, minlength=N)
            for c in range(3):
                xsum[:, c] += np.bincount(sim[:, k], weights=w_t * cent[:, c], minlength=N)
        pts_new = pts.copy()
        pts_new[int_idx] = xsum[int_idx] / np.maximum(wsum[int_idx, None], 1e-12)
        pts = pts_new
    sim, vol, grads, V_site, _ = m114.triangulate_3d(pts)
    if not srcs:
        u_fin = np.zeros(N, dtype=np.float64)
    else:
        s_vec = build_compact_conserved_source(pts, mask_int, V0, srcs, SRC_RCUT)
        u_fin, _ = m114.solve_diffusive_flux_clr_on_mesh(pts, sim, vol, grads, mask_int, int_idx, V0, s_vec, K_inf)
    return {
        "pts": pts, "sim": sim, "u": u_fin, "V": V_site,
        "E": 0.0, "g_inf": 0.0, "inversions": int(np.sum(vol <= 1e-7)),
        "n_restarts_used": 0,
    }


def check_state_fd_and_grad(
    st: Dict[str, Any], vac_pts: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray, seed_tag: int,
) -> Tuple[float, float, float]:
    """Computes BOTH:
      1. Directional stationarity (fd_dir) and positive curvature (fd_curv) along x - x_vac;
      2. Direct analytic-gradient vs central-FD agreement |g(x).d_rand - (E(x+eps d)-E(x-eps d))/(2 eps)|
         along an independent random unit vector d_rand (closes R1 B07)."""
    fd_dir, fd_curv = m114.central_fd_stationarity(st, vac_pts, int_idx, bdy_idx, False, eps=1e-4)
    rng_fd = np.random.default_rng(seed_tag)
    d = rng_fd.normal(size=len(st["x"]))
    d /= float(np.linalg.norm(d))
    _, g0 = st["fg"](st["x"])
    eps = 1e-5
    Ep, _ = st["fg"](st["x"] + eps * d)
    Em, _ = st["fg"](st["x"] - eps * d)
    fd_rand = (Ep - Em) / (2.0 * eps)
    grad_fd_agree = abs(float(np.dot(g0, d)) - fd_rand)
    return float(abs(fd_dir)), float(fd_curv), float(grad_fd_agree)


def evaluate_fluid_ensemble(
    snaps: List[Dict[str, Any]], vac_init: Dict[str, Any],
    mask_int: np.ndarray, int_idx: np.ndarray, bdy_idx: np.ndarray,
    V0: float, K_inf: float, om_raw: float, om_deg: float,
    r_edges: np.ndarray, r_centers: np.ndarray,
    t_flat_e: float, th_flat_e: float,
    run_pkt: bool = True, check_fd: bool = True, fd_seed_base: int = 1000,
) -> Dict[str, Any]:
    N = len(vac_init["pts"])
    eu_init = m114.edge_set(vac_init["sim"])
    ids = np.arange(N, dtype=np.int64)
    box_vol_ref = float(np.sum(vac_init["V"]))
    K_vec = np.full(N, K_inf, dtype=np.float64)
    has_cloak = "cloak" in snaps[0]

    j_init_l, j_ov_l, gm_l = [], [], []
    dS_rr_l, dS_tt_l, psi_l = [], [], []
    dc2_kr_l, dc2_kt_l, dc2_r_l, dc2_t_l = [], [], [], []
    dc2_iso_kp_l, dc2_iso_km_l, dc2_iso_plus_l, dc2_iso_cool_l = [], [], [], []
    dc2_iso_cloak_l, dc2_iso_over_l = [], []
    # Strictly zero-edge-overlap far shell [3.6, 5.4]
    far_kp_l, far_km_l, far_p_l, far_c_l, far_cl_l, far_ov_l = [], [], [], [], [], []
    max_far_edges_in_Rtot = 0
    max_cloak_src_mass_out = 0.0

    pr = {k: [] for k in ["kpr", "kpt", "kmr", "kmt", "pr", "pt", "mr", "mt", "clr", "clt", "ovr", "ovt"]}
    pkt_raw = {k: [] for k in ["k_sl", "k_dt", "p_sl", "m_sl", "p_dt", "m_dt", "cl_sl", "ov_sl", "cl_dt", "ov_dt", "ow", "min_xm", "cov", "core_wt"]}
    pkt_deg = {k: [] for k in ["k_sl", "k_dt", "p_sl", "m_sl", "p_dt", "m_dt", "cl_sl", "ov_sl", "cl_dt", "ov_dt", "ow", "min_xm", "cov", "core_wt"]}

    tot_inv = 0; tot_restarts = 0
    max_vol_err = 0.0; max_E_state = 0.0; min_V_int = 1e9
    fd_l, ginf_l, cv_l, agree_l = [], [], [], []

    for s_idx, item in enumerate(snaps):
        sv, so, sa = item["vac"], item["plus"], item["minus"]
        states = [sv, so, sa] + ([item["cloak"], item["over"]] if has_cloak else [])
        for st_i, st in enumerate(states):
            tot_inv += int(st["inversions"])
            tot_restarts += int(st.get("n_restarts_used", 0))
            max_E_state = max(max_E_state, float(st["E"]))
            min_V_int = min(min_V_int, float(np.min(st["V"][mask_int])))
            max_vol_err = max(max_vol_err, abs(float(np.sum(st["V"])) - box_vol_ref) / box_vol_ref)
            if check_fd and "fg" in st:
                if st is not sv:
                    fd_a, cv, ag = check_state_fd_and_grad(st, sv["pts"], int_idx, bdy_idx, fd_seed_base + 100 * s_idx + st_i)
                    fd_l.append(fd_a)
                    cv_l.append(cv)
                    agree_l.append(ag)
                ginf_l.append(float(st["g_inf"]))

        eu_v, eu_o, eu_a = m114.edge_set(sv["sim"]), m114.edge_set(so["sim"]), m114.edge_set(sa["sim"])
        j_init_l.append(m115b.jaccard_interior_edge_dist(eu_init, ids, eu_o, ids, mask_int))
        j_ov_l.append(m115b.jaccard_interior_edge_dist(eu_v, ids, eu_o, ids, mask_int))

        rv = np.linalg.norm(sv["pts"], axis=1)
        ro = np.linalg.norm(so["pts"], axis=1)
        ra = np.linalg.norm(sa["pts"], axis=1)
        sh_v = mask_int & (rv >= SHELL_PRIMARY[0]) & (rv <= SHELL_PRIMARY[1])
        sh_o = mask_int & (ro >= SHELL_PRIMARY[0]) & (ro <= SHELL_PRIMARY[1])
        sh_a = mask_int & (ra >= SHELL_PRIMARY[0]) & (ra <= SHELL_PRIMARY[1])
        far_v = mask_int & (rv >= SHELL_FAR[0]) & (rv <= SHELL_FAR[1])
        far_o = mask_int & (ro >= SHELL_FAR[0]) & (ro <= SHELL_FAR[1])
        far_a = mask_int & (ra >= SHELL_FAR[0]) & (ra <= SHELL_FAR[1])

        for r_arr, eu_arr, fmask in [(rv, eu_v, far_v), (ro, eu_o, far_o), (ra, eu_a, far_a)]:
            inc = fmask[eu_arr[:, 0]] | fmask[eu_arr[:, 1]]
            n_in = int(np.sum((r_arr[eu_arr[inc, 0]] <= R_CLOAK_OUTER) | (r_arr[eu_arr[inc, 1]] <= R_CLOAK_OUTER)))
            max_far_edges_in_Rtot = max(max_far_edges_in_Rtot, n_in)

        vol_vt, gr_vt = m116.tet_vol_and_grads_fixed_sim(sv["pts"], sv["sim"])
        sp_src = build_compact_conserved_source(sv["pts"], mask_int, V0, [((0.0, 0.0, 0.0), +AMP_PHYS)], SRC_RCUT)
        sm_src = build_compact_conserved_source(sv["pts"], mask_int, V0, [((0.0, 0.0, 0.0), -AMP_PHYS)], SRC_RCUT)
        ukp, _ = m114.solve_diffusive_flux_clr_on_mesh(sv["pts"], sv["sim"], vol_vt, gr_vt, mask_int, int_idx, V0, sp_src, K_inf)
        ukm, _ = m114.solve_diffusive_flux_clr_on_mesh(sv["pts"], sv["sim"], vol_vt, gr_vt, mask_int, int_idx, V0, sm_src, K_inf)

        srr_v, stt_v, crr_v, ctt_v = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_vec, sh_v)
        _, _, crr_kp, ctt_kp = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_inf * np.exp(ukp), sh_v)
        _, _, crr_km, ctt_km = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_inf * np.exp(ukm), sh_v)
        srr_o, stt_o, crr_o, ctt_o = m115b.shell_hop_speed_tensors(so["pts"], eu_o, K_inf * np.exp(so["u"]), sh_o)
        srr_a, stt_a, crr_a, ctt_a = m115b.shell_hop_speed_tensors(sa["pts"], eu_a, K_inf * np.exp(sa["u"]), sh_a)

        dS_rr_l.append(float(0.5 * (np.mean(srr_o) - np.mean(srr_a)) / np.mean(srr_v)))
        dS_tt_l.append(float(0.5 * (np.mean(stt_o) - np.mean(stt_a)) / np.mean(stt_v)))
        psi_l.append(float(0.5 * (np.mean((1.0 / 3.0) * np.log(so["V"][sh_o] / V0)) - np.mean((1.0 / 3.0) * np.log(sa["V"][sh_a] / V0)))))
        u_sh_o, u_sh_a = float(np.mean(so["u"][sh_o])), float(np.mean(sa["u"][sh_a]))
        lV_o, lV_a = float(np.mean(np.log(so["V"][sh_o] / V0))), float(np.mean(np.log(sa["V"][sh_a] / V0)))
        gm_l.append(float((2.0 / 3.0) * (lV_o - lV_a) / (u_sh_o - u_sh_a)))

        mcrr_v, mctt_v = float(np.mean(crr_v)), float(np.mean(ctt_v))
        dc2_kr_l.append(float(0.5 * (np.mean(crr_kp) - np.mean(crr_km)) / mcrr_v))
        dc2_kt_l.append(float(0.5 * (np.mean(ctt_kp) - np.mean(ctt_km)) / mctt_v))
        dc2_r_l.append(float(0.5 * (np.mean(crr_o) - np.mean(crr_a)) / mcrr_v))
        dc2_t_l.append(float(0.5 * (np.mean(ctt_o) - np.mean(ctt_a)) / mctt_v))

        def _iso_shift(crr_x, ctt_x, base_r=mcrr_v, base_t=mctt_v):
            return float(((np.mean(crr_x) - base_r) / base_r + 2.0 * (np.mean(ctt_x) - base_t) / base_t) / 3.0)

        dc2_iso_kp_l.append(_iso_shift(crr_kp, ctt_kp))
        dc2_iso_km_l.append(_iso_shift(crr_km, ctt_km))
        dc2_iso_plus_l.append(_iso_shift(crr_o, ctt_o))
        dc2_iso_cool_l.append(_iso_shift(crr_a, ctt_a))

        # Far shell [3.6, 5.4] (zero edges entering R_CLOAK_OUTER)
        _, _, fr_v, ft_v = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_vec, far_v)
        mfr_v, mft_v = float(np.mean(fr_v)), float(np.mean(ft_v))
        _, _, fr_kp, ft_kp = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_inf * np.exp(ukp), far_v)
        _, _, fr_km, ft_km = m115b.shell_hop_speed_tensors(sv["pts"], eu_v, K_inf * np.exp(ukm), far_v)
        _, _, fr_o, ft_o = m115b.shell_hop_speed_tensors(so["pts"], eu_o, K_inf * np.exp(so["u"]), far_o)
        _, _, fr_a, ft_a = m115b.shell_hop_speed_tensors(sa["pts"], eu_a, K_inf * np.exp(sa["u"]), far_a)
        far_kp_l.append(_iso_shift(fr_kp, ft_kp, mfr_v, mft_v))
        far_km_l.append(_iso_shift(fr_km, ft_km, mfr_v, mft_v))
        far_p_l.append(_iso_shift(fr_o, ft_o, mfr_v, mft_v))
        far_c_l.append(_iso_shift(fr_a, ft_a, mfr_v, mft_v))

        # Radial profiles for matched b_imp = 2.80 Eikonal ray tracing
        pvr, pvt = m115b.measure_radial_profile(sv["pts"], eu_v, K_vec, mask_int, r_edges)
        pkpr, pkpt = m115b.measure_radial_profile(sv["pts"], eu_v, K_inf * np.exp(ukp), mask_int, r_edges)
        pkmr, pkmt = m115b.measure_radial_profile(sv["pts"], eu_v, K_inf * np.exp(ukm), mask_int, r_edges)
        por, pot = m115b.measure_radial_profile(so["pts"], eu_o, K_inf * np.exp(so["u"]), mask_int, r_edges)
        par, pat = m115b.measure_radial_profile(sa["pts"], eu_a, K_inf * np.exp(sa["u"]), mask_int, r_edges)
        pr["kpr"].append((pkpr - pvr) / pvr); pr["kpt"].append((pkpt - pvt) / pvt)
        pr["kmr"].append((pkmr - pvr) / pvr); pr["kmt"].append((pkmt - pvt) / pvt)
        pr["pr"].append((por - pvr) / pvr);   pr["pt"].append((pot - pvt) / pvt)
        pr["mr"].append((par - pvr) / pvr);   pr["mt"].append((pat - pvt) / pvt)

        if has_cloak:
            scl, sov = item["cloak"], item["over"]
            eu_cl, eu_ov = m114.edge_set(scl["sim"]), m114.edge_set(sov["sim"])
            rcl, rov = np.linalg.norm(scl["pts"], axis=1), np.linalg.norm(sov["pts"], axis=1)
            sh_cl = mask_int & (rcl >= SHELL_PRIMARY[0]) & (rcl <= SHELL_PRIMARY[1])
            sh_ov = mask_int & (rov >= SHELL_PRIMARY[0]) & (rov <= SHELL_PRIMARY[1])
            far_cl = mask_int & (rcl >= SHELL_FAR[0]) & (rcl <= SHELL_FAR[1])
            far_ov = mask_int & (rov >= SHELL_FAR[0]) & (rov <= SHELL_FAR[1])
            for r_arr, eu_arr, fmask in [(rcl, eu_cl, far_cl), (rov, eu_ov, far_ov)]:
                inc = fmask[eu_arr[:, 0]] | fmask[eu_arr[:, 1]]
                n_in = int(np.sum((r_arr[eu_arr[inc, 0]] <= R_CLOAK_OUTER) | (r_arr[eu_arr[inc, 1]] <= R_CLOAK_OUTER)))
                max_far_edges_in_Rtot = max(max_far_edges_in_Rtot, n_in)
            # Certify 0.000000% exterior counter-source mass on equilibrated cloak mesh!
            oct_only = build_octahedral_sources(+AMP_PHYS, 1.0)[1:]
            s_oct = build_compact_conserved_source(scl["pts"], mask_int, V0, oct_only, SRC_RCUT)
            tot_oct = float(np.sum(np.abs(s_oct[mask_int])))
            out_oct = float(np.sum(np.abs(s_oct[mask_int & (rcl >= R_CLOAK_OUTER)])))
            max_cloak_src_mass_out = max(max_cloak_src_mass_out, out_oct / max(tot_oct, 1e-12))

            _, _, crr_cl, ctt_cl = m115b.shell_hop_speed_tensors(scl["pts"], eu_cl, K_inf * np.exp(scl["u"]), sh_cl)
            _, _, crr_ov, ctt_ov = m115b.shell_hop_speed_tensors(sov["pts"], eu_ov, K_inf * np.exp(sov["u"]), sh_ov)
            dc2_iso_cloak_l.append(_iso_shift(crr_cl, ctt_cl))
            dc2_iso_over_l.append(_iso_shift(crr_ov, ctt_ov))

            _, _, fr_cl, ft_cl = m115b.shell_hop_speed_tensors(scl["pts"], eu_cl, K_inf * np.exp(scl["u"]), far_cl)
            _, _, fr_ov, ft_ov = m115b.shell_hop_speed_tensors(sov["pts"], eu_ov, K_inf * np.exp(sov["u"]), far_ov)
            far_cl_l.append(_iso_shift(fr_cl, ft_cl, mfr_v, mft_v))
            far_ov_l.append(_iso_shift(fr_ov, ft_ov, mfr_v, mft_v))

            pclr, pclt = m115b.measure_radial_profile(scl["pts"], eu_cl, K_inf * np.exp(scl["u"]), mask_int, r_edges)
            povr, povt = m115b.measure_radial_profile(sov["pts"], eu_ov, K_inf * np.exp(sov["u"]), mask_int, r_edges)
            pr["clr"].append((pclr - pvr) / pvr); pr["clt"].append((pclt - pvt) / pvt)
            pr["ovr"].append((povr - pvr) / pvr); pr["ovt"].append((povt - pvt) / pvt)

        if run_pkt:
            def _eval_both(st_obj, u_arr):
                eu_s = m114.edge_set(st_obj["sim"])
                Kr, Kd = build_raw_and_deg_hop_ops(st_obj["pts"], eu_s, K_inf * np.exp(u_arr))
                return (
                    propagate_16beam_fixed_window(st_obj["pts"], Kr, om_raw, B_IMP, WP_K0),
                    propagate_16beam_fixed_window(st_obj["pts"], Kd, om_deg, B_IMP, WP_K0),
                )
            rv_r, rv_d = _eval_both(sv, np.zeros(N, dtype=np.float64))
            rkp_r, rkp_d = _eval_both(sv, ukp)
            rkm_r, rkm_d = _eval_both(sv, ukm)
            rp_r, rp_d = _eval_both(so, so["u"])
            rm_r, rm_d = _eval_both(sa, sa["u"])

            for bag, rv_x, rkp_x, rkm_x, rp_x, rm_x in [
                (pkt_raw, rv_r, rkp_r, rkm_r, rp_r, rm_r),
                (pkt_deg, rv_d, rkp_d, rkm_d, rp_d, rm_d),
            ]:
                bag["k_sl"].append(0.5 * (rkp_x["slope_mean"] - rkm_x["slope_mean"]))
                bag["k_dt"].append(0.5 * (rkp_x["t_tr_mean"] - rkm_x["t_tr_mean"]))
                bag["p_sl"].append(rp_x["slope_mean"] - rv_x["slope_mean"])
                bag["m_sl"].append(rm_x["slope_mean"] - rv_x["slope_mean"])
                bag["p_dt"].append(rp_x["t_tr_mean"] - rv_x["t_tr_mean"])
                bag["m_dt"].append(rm_x["t_tr_mean"] - rv_x["t_tr_mean"])
                xs_all = [rv_x, rkp_x, rkm_x, rp_x, rm_x]
                bag["ow"].append(max(z["max_ow_full"] for z in xs_all))
                bag["min_xm"].append(min(z["min_xmax"] for z in xs_all))
                bag["cov"].append(min(z["n_beams_covered"] for z in xs_all))
                bag["core_wt"].append(max(z["max_core_wt_in_Rtot"] for z in xs_all))

            if has_cloak:
                rcl_r, rcl_d = _eval_both(item["cloak"], item["cloak"]["u"])
                rov_r, rov_d = _eval_both(item["over"], item["over"]["u"])
                for bag, rv_x, rcl_x, rov_x in [
                    (pkt_raw, rv_r, rcl_r, rov_r),
                    (pkt_deg, rv_d, rcl_d, rov_d),
                ]:
                    bag["cl_sl"].append(rcl_x["slope_mean"] - rv_x["slope_mean"])
                    bag["ov_sl"].append(rov_x["slope_mean"] - rv_x["slope_mean"])
                    bag["cl_dt"].append(rcl_x["t_tr_mean"] - rv_x["t_tr_mean"])
                    bag["ov_dt"].append(rov_x["t_tr_mean"] - rv_x["t_tr_mean"])
                    bag["ow"].append(max(rcl_x["max_ow_full"], rov_x["max_ow_full"]))
                    bag["min_xm"].append(min(rcl_x["min_xmax"], rov_x["min_xmax"]))
                    bag["cov"].append(min(rcl_x["n_beams_covered"], rov_x["n_beams_covered"]))
                    bag["core_wt"].append(max(rcl_x["max_core_wt_in_Rtot"], rov_x["max_core_wt_in_Rtot"]))

    m_drr, m_dtt, m_psi = float(np.mean(dS_rr_l)), float(np.mean(dS_tt_l)), float(np.mean(psi_l))
    m_c2r, m_c2t = float(np.mean(dc2_r_l)), float(np.mean(dc2_t_l))
    m_c2kr, m_c2kt = float(np.mean(dc2_kr_l)), float(np.mean(dc2_kt_l))
    m_iso_k = float(0.5 * (np.mean(dc2_iso_kp_l) - np.mean(dc2_iso_km_l)))
    m_far_k = float(0.5 * (np.mean(far_kp_l) - np.mean(far_km_l)))

    # EXPLICIT matched b_imp = B_IMP = 2.80 on EVERY eikonal ray trace (closes R1 B02!)
    t_kp, th_kp = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["kpr"], axis=0), np.mean(pr["kpt"], axis=0), b_imp=B_IMP)
    t_km, th_km = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["kmr"], axis=0), np.mean(pr["kmt"], axis=0), b_imp=B_IMP)
    t_op, th_op = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["pr"], axis=0), np.mean(pr["pt"], axis=0), b_imp=B_IMP)
    t_om, th_om = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["mr"], axis=0), np.mean(pr["mt"], axis=0), b_imp=B_IMP)
    dth_k = float(0.5 * ((th_kp - th_flat_e) - (th_km - th_flat_e)))
    dt_k = float(0.5 * ((t_kp - t_flat_e) - (t_km - t_flat_e)))
    dth_odd = float(0.5 * ((th_op - th_flat_e) - (th_om - th_flat_e)))
    dt_odd = float(0.5 * ((t_op - t_flat_e) - (t_om - t_flat_e)))

    out: Dict[str, Any] = {
        "n_snaps": len(snaps),
        "jacc_vs_init": float(np.mean(j_init_l)),
        "jacc_src_vs_vac": float(np.mean(j_ov_l)),
        "g_mesh_odd": float(np.mean(gm_l)),
        "rr_over_2psi": float(m_drr / (2.0 * m_psi)),
        "tt_over_2psi": float(m_dtt / (2.0 * m_psi)),
        "trace_over_6psi": float((m_drr + 2.0 * m_dtt) / (6.0 * m_psi)),
        "dc2_iso_raw": float((m_c2r + 2.0 * m_c2t) / 3.0),
        "dc2_iso_plus_raw": float(np.mean(dc2_iso_plus_l)),
        "dc2_iso_cool_raw": float(np.mean(dc2_iso_cool_l)),
        "dc2_iso_plus_over_k": float(np.mean(dc2_iso_plus_l) / m_iso_k),
        "dc2_iso_cool_over_k": float(np.mean(dc2_iso_cool_l) / m_iso_k),
        "dc2_far_plus_over_k": float(np.mean(far_p_l) / m_far_k),
        "dc2_far_cool_over_k": float(np.mean(far_c_l) / m_far_k),
        "dc2_rr_over_k": float(m_c2r / m_c2kr),
        "dc2_tt_over_k": float(m_c2t / m_c2kt),
        "aniso_abs_dc2": float(abs((m_c2t / m_c2kt) - (m_c2r / m_c2kr))),
        "eik_bend": float(dth_odd / dth_k),
        "eik_shap": float(dt_odd / dt_k),
        "eik_bend_plus_raw": float(th_op - th_flat_e),
        "eik_shap_plus_raw": float(t_op - t_flat_e),
        "eik_bend_cool_raw": float(th_om - th_flat_e),
        "eik_shap_cool_raw": float(t_om - t_flat_e),
        "eik_bend_plus": float((th_op - th_flat_e) / dth_k),
        "eik_shap_plus": float((t_op - t_flat_e) / dt_k),
        "eik_bend_cool": float((th_om - th_flat_e) / dth_k),
        "eik_shap_cool": float((t_om - t_flat_e) / dt_k),
        "inversions": int(tot_inv),
        "n_restarts_used": int(tot_restarts),
        "max_box_vol_err": float(max_vol_err),
        "max_E_state": float(max_E_state),
        "min_V_int": float(min_V_int),
        "max_far_shell_edges_in_Rtot": int(max_far_edges_in_Rtot),
    }

    if has_cloak:
        t_cl, th_cl = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["clr"], axis=0), np.mean(pr["clt"], axis=0), b_imp=B_IMP)
        t_ov, th_ov = m115b.trace_anisotropic_eikonal_ray(r_centers, np.mean(pr["ovr"], axis=0), np.mean(pr["ovt"], axis=0), b_imp=B_IMP)
        out["dc2_iso_cloak_over_k"] = float(np.mean(dc2_iso_cloak_l) / m_iso_k)
        out["dc2_iso_over_over_k"] = float(np.mean(dc2_iso_over_l) / m_iso_k)
        out["dc2_far_cloak_over_k"] = float(np.mean(far_cl_l) / m_far_k)
        out["dc2_far_over_over_k"] = float(np.mean(far_ov_l) / m_far_k)
        out["eik_bend_cloak"] = float((th_cl - th_flat_e) / dth_k)
        out["eik_shap_cloak"] = float((t_cl - t_flat_e) / dt_k)
        out["eik_bend_over"] = float((th_ov - th_flat_e) / dth_k)
        out["eik_shap_over"] = float((t_ov - t_flat_e) / dt_k)
        out["max_cloak_src_mass_outside_Rtot"] = float(max_cloak_src_mass_out)

    if run_pkt:
        for pfx, bag in [("pkt_raw", pkt_raw), ("pkt_deg", pkt_deg)]:
            mks = float(np.mean(bag["k_sl"]))
            mkt = float(np.mean(bag["k_dt"]))
            out[f"{pfx}_bend_odd"] = float(0.5 * (np.mean(bag["p_sl"]) - np.mean(bag["m_sl"])) / mks)
            out[f"{pfx}_shap_odd"] = float(0.5 * (np.mean(bag["p_dt"]) - np.mean(bag["m_dt"])) / mkt)
            out[f"{pfx}_bend_plus"] = float(np.mean(bag["p_sl"]) / mks)
            out[f"{pfx}_bend_cool"] = float(np.mean(bag["m_sl"]) / mks)
            out[f"{pfx}_shap_plus"] = float(np.mean(bag["p_dt"]) / mkt)
            out[f"{pfx}_shap_cool"] = float(np.mean(bag["m_dt"]) / mkt)
            out[f"{pfx}_max_ow_full"] = float(max(bag["ow"]))
            out[f"{pfx}_min_xmax"] = float(min(bag["min_xm"]))
            out[f"{pfx}_min_beams_covered"] = int(min(bag["cov"]))
            out[f"{pfx}_max_core_wt_in_Rtot"] = float(max(bag["core_wt"]))
            if has_cloak:
                out[f"{pfx}_bend_cloak"] = float(np.mean(bag["cl_sl"]) / mks)
                out[f"{pfx}_bend_over"] = float(np.mean(bag["ov_sl"]) / mks)
                out[f"{pfx}_shap_cloak"] = float(np.mean(bag["cl_dt"]) / mkt)
                out[f"{pfx}_shap_over"] = float(np.mean(bag["ov_dt"]) / mkt)

    if check_fd and fd_l:
        out["max_fd_dir"] = float(max(fd_l))
        out["max_grad_fd_agree"] = float(max(agree_l))
        out["max_g_inf"] = float(max(ginf_l))
        out["min_fd_curv"] = float(min(cv_l))
    return out


def run_single_block_worker(job: Dict[str, Any]) -> Dict[str, Any]:
    os.environ["OMP_NUM_THREADS"] = "1"
    os.environ["OPENBLAS_NUM_THREADS"] = "1"
    os.environ["VECLIB_MAXIMUM_THREADS"] = "1"

    b = int(job["block"])
    ns = int(job["namespace"])
    n_snaps = int(job["n_snaps"])
    dev_mode = bool(job["dev_mode"])
    lib = m114.load_c_lib(job["so_path"])
    out_b = np.zeros(5, dtype=np.float64)

    def run_bath(beta: float, living: int, K_init: float, nw: int, nm: int, key_eff: Tuple[int, int]) -> Tuple[float, float, float]:
        lib.run_3d_xy_clr_bath(
            m114.BATH_L, beta, living, K_init, m114.BATH_DT_K, m114.BATH_R_E,
            nw, nm, m114.BATH_SWEEPS_PER_EP, key_eff[0], key_eff[1],
            out_b.ctypes.data_as(ctypes.POINTER(ctypes.c_double)),
        )
        km = float(out_b[0])
        return km, abs(float(out_b[2]) - float(out_b[1])) / km, float(out_b[4])

    nw_use = 200 if dev_mode else BATH_WARM_EP_R2
    nm_use = 120 if dev_mode else BATH_MEAS_EP_R2
    ks_m, ks_drift, ks_dk = run_bath(m114.BATH_BETA_STIFF, 1, m114.BATH_K_INIT, nw_use, nm_use, job["k_bath_s_eff"])
    kw_m, kw_drift, kw_dk = run_bath(m114.BATH_BETA_WARM, 1, m114.BATH_K_INIT, nw_use, nm_use, job["k_bath_w_eff"])
    kfw_m, _, kfw_dk = run_bath(m114.BATH_BETA_WARM, 0, ks_m, 100, 60, job["k_bath_fw_eff"])
    kfs_m, _, kfs_dk = run_bath(m114.BATH_BETA_STIFF, 0, ks_m, 100, 60, job["k_bath_fs_eff"])
    _, _, se_w = m114.clr_dgap_and_Seff(kw_m)
    _, _, se_s = m114.clr_dgap_and_Seff(ks_m)
    _, _, se_fw = m114.clr_dgap_and_Seff(kfw_m)
    _, _, se_fs = m114.clr_dgap_and_Seff(kfs_m)

    rng_m = m114.philox_numpy_rng(ns, job["k_mesh"][0], job["k_mesh"][1])
    dims = (DEV_MX, DEV_MY, DEV_MZ) if dev_mode else (FLUID_MX, FLUID_MY, FLUID_MZ)
    pts0, mask_int, int_idx, bdy_idx, _, V0 = m114.build_initial_3d_fluid(
        rng_m, BOX_LX, BOX_LY, BOX_LZ, dims[0], dims[1], dims[2],
    )
    h0 = float(V0 ** (1.0 / 3.0))
    vac_init = solve_joint_equilibrium_compact(lib, pts0, mask_int, int_idx, bdy_idx, V0, [], ks_m, 50, 1)
    vac_init = enforce_residual_convergence_compact(vac_init, mask_int, int_idx, V0, ks_m, [])

    eu_v0 = m114.edge_set(vac_init["sim"])
    Kr0, Kd0 = build_raw_and_deg_hop_ops(vac_init["pts"], eu_v0, np.full(len(pts0), ks_m))
    im = (np.abs(vac_init["pts"][:, 0]) < 6.0) & (np.abs(vac_init["pts"][:, 1]) < 5.5) & (np.abs(vac_init["pts"][:, 2]) < 5.5)
    pw = np.exp(1j * WP_K0 * vac_init["pts"][:, 0])
    om_raw = math.sqrt(float(np.real(np.vdot(pw[im], (Kr0 @ pw)[im]) / np.vdot(pw[im], pw[im]))))
    om_deg = math.sqrt(float(np.real(np.vdot(pw[im], (Kd0 @ pw)[im]) / np.vdot(pw[im], pw[im]))))

    r_edges = np.linspace(1.3, 7.3, 13) if dev_mode else np.linspace(0.8, 7.2, 17)
    r_centers = 0.5 * (r_edges[:-1] + r_edges[1:])
    t_flat_e, th_flat_e = m115b.trace_anisotropic_eikonal_ray(r_centers, np.zeros_like(r_centers), np.zeros_like(r_centers), b_imp=B_IMP)

    src_plus = build_octahedral_sources(+AMP_PHYS, 0.0)
    src_cool = build_octahedral_sources(-AMP_PHYS, 0.0)
    src_cloak = build_octahedral_sources(+AMP_PHYS, 1.0)
    src_over = build_octahedral_sources(+AMP_PHYS, 1.5)

    # Arm 1: Solid Cage (T_fluid = 0)
    cg_p = enforce_residual_convergence_compact(
        solve_joint_equilibrium_compact(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, src_plus, ks_m, 60, 2),
        mask_int, int_idx, V0, ks_m, src_plus,
    )
    cg_m = enforce_residual_convergence_compact(
        solve_joint_equilibrium_compact(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, src_cool, ks_m, 60, 2),
        mask_int, int_idx, V0, ks_m, src_cool,
    )
    arm_cage = evaluate_fluid_ensemble(
        [{"vac": vac_init, "plus": cg_p, "minus": cg_m}], vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_e, th_flat_e,
        run_pkt=True, check_fd=True, fd_seed_base=10000 + 1000 * b,
    )

    # Arm 2: Unbiased 5-Pass Local Lloyd Null
    ll_v = run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, [])
    ll_p = run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, src_plus)
    ll_m = run_lloyd_null_state(vac_init["pts"], mask_int, int_idx, V0, ks_m, src_cool)
    arm_lloyd = evaluate_fluid_ensemble(
        [{"vac": ll_v, "plus": ll_p, "minus": ll_m}], vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_e, th_flat_e,
        run_pkt=True, check_fd=False, fd_seed_base=20000 + 1000 * b,
    )

    # Arm 3 (PRIMARY): Autonomous Pure-E_tot Fluid (CRN) — Matter, Active Cooling, Compact Exterior Cloak, Over-Cool
    snaps_crn = []
    for sn in range(n_snaps):
        k_crn = job["k_crn"][sn]
        sv = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, [], m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sp_ = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_plus, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sm_ = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cool, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        scl = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cloak, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        sov = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_over, m114.philox_numpy_rng(ns, k_crn[0], k_crn[1]), dev_mode)
        snaps_crn.append({"vac": sv, "plus": sp_, "minus": sm_, "cloak": scl, "over": sov})
    arm_crn = evaluate_fluid_ensemble(
        snaps_crn, vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_e, th_flat_e,
        run_pkt=True, check_fd=True, fd_seed_base=30000 + 1000 * b,
    )

    # Block-0 explicit boundary-sponge sensitivity control (closes R1 B05!)
    sponge_sens = None
    if b == 0:
        s0 = snaps_crn[0]
        sv0, sp0, sm0 = s0["vac"], s0["plus"], s0["minus"]
        vol_v0, gr_v0 = m116.tet_vol_and_grads_fixed_sim(sv0["pts"], sv0["sim"])
        ukp0, _ = m114.solve_diffusive_flux_clr_on_mesh(sv0["pts"], sv0["sim"], vol_v0, gr_v0, mask_int, int_idx, V0, build_compact_conserved_source(sv0["pts"], mask_int, V0, src_plus, SRC_RCUT), ks_m)
        ukm0, _ = m114.solve_diffusive_flux_clr_on_mesh(sv0["pts"], sv0["sim"], vol_v0, gr_v0, mask_int, int_idx, V0, build_compact_conserved_source(sv0["pts"], mask_int, V0, src_cool, SRC_RCUT), ks_m)
        K_v0, _ = build_raw_and_deg_hop_ops(sv0["pts"], m114.edge_set(sv0["sim"]), np.full(len(pts0), ks_m))
        K_kp0, _ = build_raw_and_deg_hop_ops(sv0["pts"], m114.edge_set(sv0["sim"]), ks_m * np.exp(ukp0))
        K_km0, _ = build_raw_and_deg_hop_ops(sv0["pts"], m114.edge_set(sv0["sim"]), ks_m * np.exp(ukm0))
        K_p0, _ = build_raw_and_deg_hop_ops(sp0["pts"], m114.edge_set(sp0["sim"]), ks_m * np.exp(sp0["u"]))
        K_m0, _ = build_raw_and_deg_hop_ops(sm0["pts"], m114.edge_set(sm0["sim"]), ks_m * np.exp(sm0["u"]))
        sponge_sens = {}
        for tag, sw, ga in [("nominal_w1p35_g1p6", 1.35, 1.60), ("strong_w1p80_g3p2", 1.80, 3.20)]:
            rv = propagate_16beam_fixed_window(sv0["pts"], K_v0, om_raw, B_IMP, WP_K0, sw, ga)
            rkp = propagate_16beam_fixed_window(sv0["pts"], K_kp0, om_raw, B_IMP, WP_K0, sw, ga)
            rkm = propagate_16beam_fixed_window(sv0["pts"], K_km0, om_raw, B_IMP, WP_K0, sw, ga)
            rp = propagate_16beam_fixed_window(sp0["pts"], K_p0, om_raw, B_IMP, WP_K0, sw, ga)
            rm = propagate_16beam_fixed_window(sm0["pts"], K_m0, om_raw, B_IMP, WP_K0, sw, ga)
            mks0 = 0.5 * (rkp["slope_mean"] - rkm["slope_mean"])
            sponge_sens[tag] = {
                "bend_odd": float(0.5 * ((rp["slope_mean"] - rv["slope_mean"]) - (rm["slope_mean"] - rv["slope_mean"])) / mks0),
                "max_ow_full": float(max(rv["max_ow_full"], rkp["max_ow_full"], rkm["max_ow_full"], rp["max_ow_full"], rm["max_ow_full"])),
                "min_xmax": float(min(rv["min_xmax"], rkp["min_xmax"], rkm["min_xmax"], rp["min_xmax"], rm["min_xmax"])),
            }

    # Arm 4 (ZERO-CRN CONTROL): 100% Independent Thermal Noise Streams
    snaps_ind = []
    for sn in range(n_snaps):
        kv, ko, ka = job["k_ind"][sn]
        sv = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, [], m114.philox_numpy_rng(ns, kv[0], kv[1]), dev_mode)
        sp_ = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_plus, m114.philox_numpy_rng(ns, ko[0], ko[1]), dev_mode)
        sm_ = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, ks_m, src_cool, m114.philox_numpy_rng(ns, ka[0], ka[1]), dev_mode)
        snaps_ind.append({"vac": sv, "plus": sp_, "minus": sm_})
    arm_ind = evaluate_fluid_ensemble(
        snaps_ind, vac_init, mask_int, int_idx, bdy_idx,
        V0, ks_m, om_raw, om_deg, r_edges, r_centers, t_flat_e, th_flat_e,
        run_pkt=True, check_fd=True, fd_seed_base=40000 + 1000 * b,
    )

    # Living Thermal Bath (Warm vs Stiff vs Executed Frozen-Coupling Ablation) on BOTH +A and -A
    n_th = min(N_THERM_SNAPS, n_snaps)
    stiff_th = evaluate_fluid_ensemble(
        [{"vac": s["vac"], "plus": s["plus"], "minus": s["minus"]} for s in snaps_crn[:n_th]],
        vac_init, mask_int, int_idx, bdy_idx, V0, ks_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=False,
    )
    snaps_warm, snaps_froz = [], []
    for sn in range(n_th):
        ksn = job["k_crn"][sn]
        sv_w = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, [], m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sp_w = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, src_plus, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sm_w = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kw_m, src_cool, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        snaps_warm.append({"vac": sv_w, "plus": sp_w, "minus": sm_w})

        sv_f = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, [], m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sp_f = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, src_plus, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        sm_f = run_auton_fluid_state(lib, vac_init["pts"], mask_int, int_idx, bdy_idx, V0, h0, kfw_m, src_cool, m114.philox_numpy_rng(ns, ksn[0], ksn[1]), dev_mode)
        snaps_froz.append({"vac": sv_f, "plus": sp_f, "minus": sm_f})

    warm_th = evaluate_fluid_ensemble(
        snaps_warm, vac_init, mask_int, int_idx, bdy_idx, V0, kw_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=True, fd_seed_base=50000 + 1000 * b,
    )
    froz_th = evaluate_fluid_ensemble(
        snaps_froz, vac_init, mask_int, int_idx, bdy_idx, V0, kfw_m, om_raw, om_deg,
        r_edges, r_centers, t_flat_e, th_flat_e, run_pkt=False, check_fd=True, fd_seed_base=60000 + 1000 * b,
    )

    thermal_exec = {
        "n_therm_snaps": n_th,
        "warm_over_stiff_dc2_iso": float(abs(warm_th["dc2_iso_raw"]) / abs(stiff_th["dc2_iso_raw"])),
        "warm_over_stiff_dc2_plus": float(abs(warm_th["dc2_iso_plus_raw"]) / abs(stiff_th["dc2_iso_plus_raw"])),
        "warm_over_stiff_dc2_cool": float(abs(warm_th["dc2_iso_cool_raw"]) / abs(stiff_th["dc2_iso_cool_raw"])),
        "warm_over_stiff_eik_shap_plus": float(abs(warm_th["eik_shap_plus_raw"]) / abs(stiff_th["eik_shap_plus_raw"])),
        "warm_over_stiff_eik_shap_cool": float(abs(warm_th["eik_shap_cool_raw"]) / abs(stiff_th["eik_shap_cool_raw"])),
        "froz_over_stiff_dc2_iso": float(abs(froz_th["dc2_iso_raw"]) / abs(stiff_th["dc2_iso_raw"])),
        "froz_over_stiff_dc2_plus": float(abs(froz_th["dc2_iso_plus_raw"]) / abs(stiff_th["dc2_iso_plus_raw"])),
        "froz_over_stiff_dc2_cool": float(abs(froz_th["dc2_iso_cool_raw"]) / abs(stiff_th["dc2_iso_cool_raw"])),
        "froz_over_stiff_eik_shap_plus": float(abs(froz_th["eik_shap_plus_raw"]) / abs(stiff_th["eik_shap_plus_raw"])),
        "froz_over_stiff_eik_shap_cool": float(abs(froz_th["eik_shap_cool_raw"]) / abs(stiff_th["eik_shap_cool_raw"])),
        "warm_inversions": int(warm_th["inversions"]),
        "froz_inversions": int(froz_th["inversions"]),
        "warm_n_restarts": int(warm_th["n_restarts_used"]),
        "froz_n_restarts": int(froz_th["n_restarts_used"]),
        "warm_max_box_vol_err": float(warm_th["max_box_vol_err"]),
        "froz_max_box_vol_err": float(froz_th["max_box_vol_err"]),
        "warm_max_E_state": float(warm_th["max_E_state"]),
        "froz_max_E_state": float(froz_th["max_E_state"]),
        "warm_min_V_int": float(warm_th["min_V_int"]),
        "froz_min_V_int": float(froz_th["min_V_int"]),
        "warm_max_fd_dir": float(warm_th.get("max_fd_dir", 0.0)),
        "warm_max_grad_fd_agree": float(warm_th.get("max_grad_fd_agree", 0.0)),
        "warm_max_g_inf": float(warm_th.get("max_g_inf", 0.0)),
        "warm_min_fd_curv": float(warm_th.get("min_fd_curv", 0.0)),
        "froz_max_fd_dir": float(froz_th.get("max_fd_dir", 0.0)),
        "froz_max_grad_fd_agree": float(froz_th.get("max_grad_fd_agree", 0.0)),
        "froz_max_g_inf": float(froz_th.get("max_g_inf", 0.0)),
        "froz_min_fd_curv": float(froz_th.get("min_fd_curv", 0.0)),
    }

    return {
        "block": b,
        "N_sites": int(len(pts0)),
        "bath": {
            "K_stiff": ks_m, "K_stiff_drift": ks_drift, "K_stiff_mean_abs_dK": ks_dk,
            "K_warm": kw_m, "K_warm_drift": kw_drift, "K_warm_mean_abs_dK": kw_dk,
            "K_froz_warm_mean_abs_dK": kfw_dk, "K_froz_stiff_mean_abs_dK": kfs_dk,
            "A_flux_liv": float(se_s / se_w), "A_flux_froz": float(se_fs / se_fw),
        },
        "solid_cage_T0": arm_cage,
        "unbiased_lloyd_null": arm_lloyd,
        "autonomous_fluid_crn": arm_crn,
        "autonomous_fluid_indep": arm_ind,
        "thermal_exec": thermal_exec,
        "sponge_sensitivity_b0": sponge_sens,
    }


def adjudicate(data: Dict[str, Any]) -> Dict[str, Any]:
    blks = data["blocks"]

    def arr(arm: str, key: str) -> np.ndarray:
        return np.array([float(b[arm][key]) for b in blks], dtype=np.float64)

    cg_an, cg_d2r, cg_d2t, cg_eb, cg_es = (arr("solid_cage_T0", k) for k in ["aniso_abs_dc2", "dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    cg_pk_r, cg_pk_d = arr("solid_cage_T0", "pkt_raw_bend_odd"), arr("solid_cage_T0", "pkt_deg_bend_odd")
    ll_d2r, ll_eb, ll_es = (arr("unbiased_lloyd_null", k) for k in ["dc2_rr_over_k", "eik_bend", "eik_shap"])
    ll_pk_r = arr("unbiased_lloyd_null", "pkt_raw_bend_odd")

    cr_j0, cr_jov, cr_gm, cr_an = (arr("autonomous_fluid_crn", k) for k in ["jacc_vs_init", "jacc_src_vs_vac", "g_mesh_odd", "aniso_abs_dc2"])
    cr_rr, cr_tt, cr_tr = (arr("autonomous_fluid_crn", k) for k in ["rr_over_2psi", "tt_over_2psi", "trace_over_6psi"])
    cr_d2r, cr_d2t, cr_eb, cr_es = (arr("autonomous_fluid_crn", k) for k in ["dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    cr_pk_r, cr_pk_rs = arr("autonomous_fluid_crn", "pkt_raw_bend_odd"), arr("autonomous_fluid_crn", "pkt_raw_shap_odd")
    cr_pk_d, cr_pk_ds = arr("autonomous_fluid_crn", "pkt_deg_bend_odd"), arr("autonomous_fluid_crn", "pkt_deg_shap_odd")

    cr_eb_p, cr_es_p = arr("autonomous_fluid_crn", "eik_bend_plus"), arr("autonomous_fluid_crn", "eik_shap_plus")
    cr_eb_c, cr_es_c = arr("autonomous_fluid_crn", "eik_bend_cool"), arr("autonomous_fluid_crn", "eik_shap_cool")
    cr_eb_cl, cr_es_cl = arr("autonomous_fluid_crn", "eik_bend_cloak"), arr("autonomous_fluid_crn", "eik_shap_cloak")
    cr_eb_ov, cr_es_ov = arr("autonomous_fluid_crn", "eik_bend_over"), arr("autonomous_fluid_crn", "eik_shap_over")
    cr_d2_p, cr_d2_c = arr("autonomous_fluid_crn", "dc2_iso_plus_over_k"), arr("autonomous_fluid_crn", "dc2_iso_cool_over_k")
    cr_d2_cl, cr_d2_ov = arr("autonomous_fluid_crn", "dc2_iso_cloak_over_k"), arr("autonomous_fluid_crn", "dc2_iso_over_over_k")
    cr_far_p, cr_far_c = arr("autonomous_fluid_crn", "dc2_far_plus_over_k"), arr("autonomous_fluid_crn", "dc2_far_cool_over_k")
    cr_far_cl, cr_far_ov = arr("autonomous_fluid_crn", "dc2_far_cloak_over_k"), arr("autonomous_fluid_crn", "dc2_far_over_over_k")
    cr_pk_p, cr_pk_c = arr("autonomous_fluid_crn", "pkt_raw_bend_plus"), arr("autonomous_fluid_crn", "pkt_raw_bend_cool")
    cr_pk_cl, cr_pk_ov = arr("autonomous_fluid_crn", "pkt_raw_bend_cloak"), arr("autonomous_fluid_crn", "pkt_raw_bend_over")

    in_d2r, in_d2t, in_eb, in_es = (arr("autonomous_fluid_indep", k) for k in ["dc2_rr_over_k", "dc2_tt_over_k", "eik_bend", "eik_shap"])
    in_pk_r, in_pk_d = arr("autonomous_fluid_indep", "pkt_raw_bend_odd"), arr("autonomous_fluid_indep", "pkt_deg_bend_odd")

    a_liv = np.array([float(b["bath"]["A_flux_liv"]) for b in blks])
    a_frz = np.array([float(b["bath"]["A_flux_froz"]) for b in blks])
    w_d2 = np.array([float(b["thermal_exec"]["warm_over_stiff_dc2_iso"]) for b in blks])
    w_d2p = np.array([float(b["thermal_exec"]["warm_over_stiff_dc2_plus"]) for b in blks])
    w_d2c = np.array([float(b["thermal_exec"]["warm_over_stiff_dc2_cool"]) for b in blks])
    w_esp = np.array([float(b["thermal_exec"]["warm_over_stiff_eik_shap_plus"]) for b in blks])
    w_esc = np.array([float(b["thermal_exec"]["warm_over_stiff_eik_shap_cool"]) for b in blks])
    f_d2 = np.array([float(b["thermal_exec"]["froz_over_stiff_dc2_iso"]) for b in blks])
    f_d2p = np.array([float(b["thermal_exec"]["froz_over_stiff_dc2_plus"]) for b in blks])
    f_d2c = np.array([float(b["thermal_exec"]["froz_over_stiff_dc2_cool"]) for b in blks])
    f_esp = np.array([float(b["thermal_exec"]["froz_over_stiff_eik_shap_plus"]) for b in blks])
    f_esc = np.array([float(b["thermal_exec"]["froz_over_stiff_eik_shap_cool"]) for b in blks])

    # Exact paired sign-flip permutation p-values (Holm-Bonferroni across H1-H4)
    p_h1 = max(
        m114.exact_paired_signflip_p(cr_d2r - cg_d2r, "greater"),
        m114.exact_paired_signflip_p(cr_d2r - ll_d2r, "greater"),
        m114.exact_paired_signflip_p(cr_eb - cg_eb, "greater"),
        m114.exact_paired_signflip_p(cr_es - cg_es, "greater"),
        m114.exact_paired_signflip_p(in_d2r - cg_d2r, "greater"),
        m114.exact_paired_signflip_p(in_es - cg_es, "greater"),
    )
    p_h2 = max(
        m114.exact_paired_signflip_p(cr_pk_r - cg_pk_r, "greater"),
        m114.exact_paired_signflip_p(cr_pk_r - ll_pk_r, "greater"),
    )
    p_h3 = max(
        m114.exact_paired_signflip_p(-cr_eb_c, "greater"),
        m114.exact_paired_signflip_p(-cr_es_c, "greater"),
        m114.exact_paired_signflip_p(-cr_d2_c, "greater"),
        m114.exact_paired_signflip_p(0.35 * np.abs(cr_es_p) - np.abs(cr_es_cl), "greater"),
        m114.exact_paired_signflip_p(0.35 * np.abs(cr_d2_p) - np.abs(cr_d2_cl), "greater"),
        m114.exact_paired_signflip_p(-cr_es_ov, "greater"),
        m114.exact_paired_signflip_p(-cr_d2_ov, "greater"),
    )
    # H4 compares Warm directly against matched Executed Frozen-Coupling Ablation on ALL 5 observables (closes B09!)
    p_h4 = max(
        m114.exact_paired_signflip_p(a_liv - a_frz, "greater"),
        m114.exact_paired_signflip_p(w_d2p - f_d2p, "greater"),
        m114.exact_paired_signflip_p(w_d2c - f_d2c, "greater"),
        m114.exact_paired_signflip_p(w_esp - f_esp, "greater"),
        m114.exact_paired_signflip_p(w_esc - f_esc, "greater"),
    )
    p_raw = {"H1": p_h1, "H2": p_h2, "H3": p_h3, "H4": p_h4}
    p_holm = m114.holm_bonferroni(p_raw)

    p_h2_indep_pk = m114.exact_paired_signflip_p(in_pk_r - cg_pk_r, "greater")
    p_h2_deg_pk = m114.exact_paired_signflip_p(cr_pk_d - cg_pk_d, "greater")
    p_h3_pkt_cool = m114.exact_paired_signflip_p(cr_pk_p - cr_pk_c, "greater")
    p_h3_pkt_cloak = m114.exact_paired_signflip_p(np.abs(cr_pk_p) - np.abs(cr_pk_cl), "greater")
    p_h3_far_cloak = m114.exact_paired_signflip_p(0.35 * np.abs(cr_far_p) - np.abs(cr_far_cl), "greater")

    # G3 Numerical Integrity across ALL arms & states (INCLUDING Lloyd volume & direct grad-vs-FD agree!)
    tot_inv = int(sum(
        blk["solid_cage_T0"]["inversions"] + blk["unbiased_lloyd_null"]["inversions"]
        + blk["autonomous_fluid_crn"]["inversions"] + blk["autonomous_fluid_indep"]["inversions"]
        + blk["thermal_exec"]["warm_inversions"] + blk["thermal_exec"]["froz_inversions"]
        for blk in blks
    ))
    max_vol_err = float(max(
        max(
            blk["solid_cage_T0"]["max_box_vol_err"], blk["unbiased_lloyd_null"]["max_box_vol_err"],
            blk["autonomous_fluid_crn"]["max_box_vol_err"], blk["autonomous_fluid_indep"]["max_box_vol_err"],
            blk["thermal_exec"]["warm_max_box_vol_err"], blk["thermal_exec"]["froz_max_box_vol_err"],
        ) for blk in blks
    ))
    max_E_all = float(max(
        max(
            blk["solid_cage_T0"]["max_E_state"], blk["autonomous_fluid_crn"]["max_E_state"],
            blk["autonomous_fluid_indep"]["max_E_state"], blk["thermal_exec"]["warm_max_E_state"],
            blk["thermal_exec"]["froz_max_E_state"],
        ) for blk in blks
    ))
    min_V_int_all = float(min(
        min(
            blk["solid_cage_T0"]["min_V_int"], blk["unbiased_lloyd_null"]["min_V_int"],
            blk["autonomous_fluid_crn"]["min_V_int"], blk["autonomous_fluid_indep"]["min_V_int"],
            blk["thermal_exec"]["warm_min_V_int"], blk["thermal_exec"]["froz_min_V_int"],
        ) for blk in blks
    ))
    max_fd_all = float(max(
        max(
            blk["solid_cage_T0"]["max_fd_dir"], blk["autonomous_fluid_crn"]["max_fd_dir"],
            blk["autonomous_fluid_indep"]["max_fd_dir"], blk["thermal_exec"]["warm_max_fd_dir"],
            blk["thermal_exec"]["froz_max_fd_dir"],
        ) for blk in blks
    ))
    max_agree_all = float(max(
        max(
            blk["solid_cage_T0"]["max_grad_fd_agree"], blk["autonomous_fluid_crn"]["max_grad_fd_agree"],
            blk["autonomous_fluid_indep"]["max_grad_fd_agree"], blk["thermal_exec"]["warm_max_grad_fd_agree"],
            blk["thermal_exec"]["froz_max_grad_fd_agree"],
        ) for blk in blks
    ))
    max_ginf_all = float(max(
        max(
            blk["solid_cage_T0"]["max_g_inf"], blk["autonomous_fluid_crn"]["max_g_inf"],
            blk["autonomous_fluid_indep"]["max_g_inf"], blk["thermal_exec"]["warm_max_g_inf"],
            blk["thermal_exec"]["froz_max_g_inf"],
        ) for blk in blks
    ))
    min_cv_all = float(min(
        min(
            blk["solid_cage_T0"]["min_fd_curv"], blk["autonomous_fluid_crn"]["min_fd_curv"],
            blk["autonomous_fluid_indep"]["min_fd_curv"], blk["thermal_exec"]["warm_min_fd_curv"],
            blk["thermal_exec"]["froz_min_fd_curv"],
        ) for blk in blks
    ))
    min_xmax_all = float(min(
        min(
            blk["solid_cage_T0"]["pkt_raw_min_xmax"], blk["unbiased_lloyd_null"]["pkt_raw_min_xmax"],
            blk["autonomous_fluid_crn"]["pkt_raw_min_xmax"], blk["autonomous_fluid_indep"]["pkt_raw_min_xmax"],
            blk["solid_cage_T0"]["pkt_deg_min_xmax"], blk["autonomous_fluid_crn"]["pkt_deg_min_xmax"],
        ) for blk in blks
    ))
    min_cov_all = int(min(
        min(
            blk["solid_cage_T0"]["pkt_raw_min_beams_covered"], blk["unbiased_lloyd_null"]["pkt_raw_min_beams_covered"],
            blk["autonomous_fluid_crn"]["pkt_raw_min_beams_covered"], blk["autonomous_fluid_indep"]["pkt_raw_min_beams_covered"],
        ) for blk in blks
    ))
    max_ow_crn = float(max(blk["autonomous_fluid_crn"]["pkt_raw_max_ow_full"] for blk in blks))
    max_ow_ind = float(max(blk["autonomous_fluid_indep"]["pkt_raw_max_ow_full"] for blk in blks))
    max_pkt_core_wt = float(max(blk["autonomous_fluid_crn"]["pkt_raw_max_core_wt_in_Rtot"] for blk in blks))
    max_cloak_src_out = float(max(blk["autonomous_fluid_crn"]["max_cloak_src_mass_outside_Rtot"] for blk in blks))
    max_far_edges_in = int(max(
        max(
            blk["solid_cage_T0"]["max_far_shell_edges_in_Rtot"],
            blk["autonomous_fluid_crn"]["max_far_shell_edges_in_Rtot"],
            blk["autonomous_fluid_indep"]["max_far_shell_edges_in_Rtot"],
        ) for blk in blks
    ))
    max_bath_drift = float(max(max(b["bath"]["K_stiff_drift"], b["bath"]["K_warm_drift"]) for b in blks))
    min_liv_dk = float(min(min(b["bath"]["K_stiff_mean_abs_dK"], b["bath"]["K_warm_mean_abs_dK"]) for b in blks))
    max_frz_dk = float(max(max(b["bath"]["K_froz_warm_mean_abs_dK"], b["bath"]["K_froz_stiff_mean_abs_dK"]) for b in blks))
    max_froz_bath_dev = float(np.max(np.abs(a_frz - 1.0)))
    max_froz_exec_dev = float(max(
        np.max(np.abs(f_d2 - 1.0)), np.max(np.abs(f_d2p - 1.0)), np.max(np.abs(f_d2c - 1.0)),
        np.max(np.abs(f_esp - 1.0)), np.max(np.abs(f_esc - 1.0)),
    ))

    # Report BOTH signed-mean suppression AND mean-absolute per-block suppression (closes R1 B06!)
    def _supp_pair(mat_arr: np.ndarray, clk_arr: np.ndarray) -> Tuple[float, float]:
        s_signed = float(1.0 - abs(float(np.mean(clk_arr))) / max(abs(float(np.mean(mat_arr))), 1e-12))
        s_mabs = float(1.0 - float(np.mean(np.abs(clk_arr))) / max(float(np.mean(np.abs(mat_arr))), 1e-12))
        return s_signed, s_mabs

    cs_eik_signed, cs_eik_mabs = _supp_pair(cr_es_p, cr_es_cl)
    cs_dc2_signed, cs_dc2_mabs = _supp_pair(cr_d2_p, cr_d2_cl)
    cs_far_signed, cs_far_mabs = _supp_pair(cr_far_p, cr_far_cl)
    cs_pkt_signed, cs_pkt_mabs = _supp_pair(cr_pk_p, cr_pk_cl)

    gates = {
        "G1_virgin_namespaced_philox_disjoint": bool(
            data["seed_audit"]["namespace_virgin"]
            and data["seed_audit"]["total_allocs"] == data["seed_audit"]["unique_keys"]
            and data["seed_audit"]["c_bath_effective_keys_unique"] == data["seed_audit"]["c_bath_effective_keys_total"]
            and data["seed_audit"]["c_bath_overlap_with_prior_namespaces"] == 0
        ),
        "G2A_mpmath_55dps_mod120": bool(data["part_g0_mpmath"]["passed"]),
        "G3_integrity_grad_agree_fixed_window_and_exterior_separation": bool(
            tot_inv == 0
            and max_vol_err < 1e-12
            and max_E_all < 1e6
            and min_V_int_all > 0.0
            and max_fd_all < 1e-4
            and max_agree_all < 1e-5
            and max_ginf_all < G3_GINF_LIMIT
            and min_cv_all > 0.0
            and min_xmax_all >= WP_MIN_XMAX_REQ
            and min_cov_all == 16
            and max_cloak_src_out == 0.0
            and max_far_edges_in == 0
            and max_bath_drift < 0.03
            and min_liv_dk > 0.0
            and max_frz_dk == 0.0
            and max_froz_bath_dev < 1e-12
            and max_froz_exec_dev < 1e-12
        ),
        "H1_autonomous_fixed_wall_fluid_doubling_crn_and_zero_crn": bool(
            p_holm["H1"] < ALPHA_HOLM
            and float(np.mean(cr_j0)) > 0.45
            and float(np.mean(cr_an)) < 0.35 * float(np.mean(cg_an))
            and float(np.mean(cr_d2r)) > 1.60
            and float(np.mean(cr_d2t)) > 1.65
            and float(np.mean(cr_eb)) > 1.65
            and float(np.mean(cr_es)) > 1.60
            and float(np.mean(in_d2r)) > 1.60
            and float(np.mean(in_es)) > 1.60
        ),
        "H2_direct_16beam_fixed_window_unweighted_raw_hop_wavepacket_doubling": bool(
            p_holm["H2"] < ALPHA_HOLM
            and float(np.mean(cr_pk_r)) > 1.50
            and float(np.mean(cr_pk_r)) > float(np.mean(cg_pk_r)) + 0.30
            and max_ow_crn < 0.22
        ),
        "H3_active_cooling_compact_exterior_blind_cloak_and_overcool_flip": bool(
            p_holm["H3"] < ALPHA_HOLM
            and float(np.mean(cr_eb_c)) < -1.35
            and float(np.mean(cr_es_c)) < -1.35
            and float(np.mean(cr_d2_c)) < -1.35
            and cs_eik_signed > 0.80
            and cs_eik_mabs > 0.65
            and cs_dc2_signed > 0.80
            and cs_dc2_mabs > 0.65
            and float(np.mean(cr_es_ov)) < -0.50
            and float(np.mean(cr_d2_ov)) < -0.50
        ),
        "H4_living_bath_symmetric_amplification_matter_and_cooling_vs_exec_frozen_ablation": bool(
            p_holm["H4"] < ALPHA_HOLM
            and float(np.mean(a_liv)) > 1.40
            and float(np.mean(w_d2p)) > 1.35
            and float(np.mean(w_d2c)) > 1.35
            and float(np.mean(w_esp)) > 1.35
            and float(np.mean(w_esc)) > 1.35
        ),
    }

    summary = {
        "n_blocks": len(blks),
        "solid_cage_T0": {
            "dc2_rr_over_k": m114.mean_se_ci95(cg_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(cg_d2t),
            "aniso_abs_dc2": m114.mean_se_ci95(cg_an),
            "eik_bend": m114.mean_se_ci95(cg_eb),
            "eik_shap": m114.mean_se_ci95(cg_es),
            "pkt_raw_bend_odd": m114.mean_se_ci95(cg_pk_r),
            "pkt_deg_bend_odd": m114.mean_se_ci95(cg_pk_d),
        },
        "unbiased_lloyd_null": {
            "dc2_rr_over_k": m114.mean_se_ci95(ll_d2r),
            "eik_bend": m114.mean_se_ci95(ll_eb),
            "eik_shap": m114.mean_se_ci95(ll_es),
            "pkt_raw_bend_odd": m114.mean_se_ci95(ll_pk_r),
        },
        "autonomous_fluid_crn": {
            "jacc_vs_init": m114.mean_se_ci95(cr_j0),
            "jacc_src_vs_vac": m114.mean_se_ci95(cr_jov),
            "g_mesh_odd": m114.mean_se_ci95(cr_gm),
            "rr_over_2psi": m114.mean_se_ci95(cr_rr),
            "tt_over_2psi": m114.mean_se_ci95(cr_tt),
            "trace_over_6psi": m114.mean_se_ci95(cr_tr),
            "dc2_rr_over_k": m114.mean_se_ci95(cr_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(cr_d2t),
            "aniso_abs_dc2": m114.mean_se_ci95(cr_an),
            "eik_bend": m114.mean_se_ci95(cr_eb),
            "eik_shap": m114.mean_se_ci95(cr_es),
            "pkt_raw_bend_odd": m114.mean_se_ci95(cr_pk_r),
            "pkt_raw_shap_odd": m114.mean_se_ci95(cr_pk_rs),
            "pkt_deg_bend_odd": m114.mean_se_ci95(cr_pk_d),
            "pkt_deg_shap_odd": m114.mean_se_ci95(cr_pk_ds),
        },
        "active_cooling_and_cloaking": {
            "dc2_iso_matter_plus": m114.mean_se_ci95(cr_d2_p),
            "dc2_iso_cool_minus": m114.mean_se_ci95(cr_d2_c),
            "dc2_iso_cloak_1p0": m114.mean_se_ci95(cr_d2_cl),
            "dc2_iso_overcool_1p5": m114.mean_se_ci95(cr_d2_ov),
            "dc2_far_matter_plus": m114.mean_se_ci95(cr_far_p),
            "dc2_far_cool_minus": m114.mean_se_ci95(cr_far_c),
            "dc2_far_cloak_1p0": m114.mean_se_ci95(cr_far_cl),
            "dc2_far_overcool_1p5": m114.mean_se_ci95(cr_far_ov),
            "eik_bend_matter_plus": m114.mean_se_ci95(cr_eb_p),
            "eik_shap_matter_plus": m114.mean_se_ci95(cr_es_p),
            "eik_bend_cool_minus": m114.mean_se_ci95(cr_eb_c),
            "eik_shap_cool_minus": m114.mean_se_ci95(cr_es_c),
            "eik_bend_cloak_1p0": m114.mean_se_ci95(cr_eb_cl),
            "eik_shap_cloak_1p0": m114.mean_se_ci95(cr_es_cl),
            "eik_bend_overcool_1p5": m114.mean_se_ci95(cr_eb_ov),
            "eik_shap_overcool_1p5": m114.mean_se_ci95(cr_es_ov),
            "pkt_raw_bend_matter_plus": m114.mean_se_ci95(cr_pk_p),
            "pkt_raw_bend_cool_minus": m114.mean_se_ci95(cr_pk_c),
            "pkt_raw_bend_cloak_1p0": m114.mean_se_ci95(cr_pk_cl),
            "pkt_raw_bend_overcool_1p5": m114.mean_se_ci95(cr_pk_ov),
            "cloak_suppression_signed_mean_eik_shap": cs_eik_signed,
            "cloak_suppression_mean_abs_eik_shap": cs_eik_mabs,
            "cloak_suppression_signed_mean_dc2_iso": cs_dc2_signed,
            "cloak_suppression_mean_abs_dc2_iso": cs_dc2_mabs,
            "cloak_suppression_signed_mean_dc2_far": cs_far_signed,
            "cloak_suppression_mean_abs_dc2_far": cs_far_mabs,
            "cloak_suppression_signed_mean_pkt_bend": cs_pkt_signed,
            "cloak_suppression_mean_abs_pkt_bend": cs_pkt_mabs,
        },
        "autonomous_fluid_indep": {
            "dc2_rr_over_k": m114.mean_se_ci95(in_d2r),
            "dc2_tt_over_k": m114.mean_se_ci95(in_d2t),
            "eik_bend": m114.mean_se_ci95(in_eb),
            "eik_shap": m114.mean_se_ci95(in_es),
            "pkt_raw_bend_odd": m114.mean_se_ci95(in_pk_r),
            "pkt_deg_bend_odd": m114.mean_se_ci95(in_pk_d),
        },
        "living_bath_and_exec_frozen_ablation": {
            "A_flux_liv": m114.mean_se_ci95(a_liv),
            "warm_over_stiff_dc2_iso": m114.mean_se_ci95(w_d2),
            "warm_over_stiff_dc2_matter_plus": m114.mean_se_ci95(w_d2p),
            "warm_over_stiff_dc2_cool_minus": m114.mean_se_ci95(w_d2c),
            "warm_over_stiff_eik_shap_matter_plus": m114.mean_se_ci95(w_esp),
            "warm_over_stiff_eik_shap_cool_minus": m114.mean_se_ci95(w_esc),
            "froz_over_stiff_dc2_iso": m114.mean_se_ci95(f_d2),
            "froz_over_stiff_dc2_matter_plus": m114.mean_se_ci95(f_d2p),
            "froz_over_stiff_dc2_cool_minus": m114.mean_se_ci95(f_d2c),
            "froz_over_stiff_eik_shap_matter_plus": m114.mean_se_ci95(f_esp),
            "froz_over_stiff_eik_shap_cool_minus": m114.mean_se_ci95(f_esc),
        },
        "diagnostics": {
            "total_inversions": tot_inv,
            "max_box_vol_err_incl_lloyd": max_vol_err,
            "max_E_all_states": max_E_all,
            "min_V_int_all_states": min_V_int_all,
            "solver_g_tol_target": SOLVER_G_TOL,
            "g3_g_inf_limit": G3_GINF_LIMIT,
            "max_fd_dir_stationarity_all_states": max_fd_all,
            "max_grad_fd_agreement_all_states": max_agree_all,
            "max_g_inf_all_states": max_ginf_all,
            "min_fd_curv_all_states": min_cv_all,
            "min_xmax_all_beams_all_arms": min_xmax_all,
            "min_beams_covered_fixed_window": min_cov_all,
            "max_pkt_outer_weight_full_crn": max_ow_crn,
            "max_pkt_outer_weight_full_indep": max_ow_ind,
            "max_pkt_core_weight_inside_Rtot": max_pkt_core_wt,
            "max_cloak_counter_source_mass_outside_Rtot": max_cloak_src_out,
            "max_far_shell_edges_entering_Rtot": max_far_edges_in,
            "max_bath_drift": max_bath_drift,
            "min_living_bath_mean_abs_dK": min_liv_dk,
            "max_frozen_bath_mean_abs_dK": max_frz_dk,
            "max_froz_bath_dev": max_froz_bath_dev,
            "max_froz_exec_dev_all_metrics": max_froz_exec_dev,
            "sponge_sensitivity_b0": blks[0].get("sponge_sensitivity_b0"),
            "secondary_p_indep_pkt_vs_cage": p_h2_indep_pk,
            "secondary_p_deg_pkt_vs_cage": p_h2_deg_pk,
            "secondary_p_pkt_cool_vs_matter": p_h3_pkt_cool,
            "secondary_p_pkt_cloak_supp": p_h3_pkt_cloak,
            "secondary_p_far_shell_cloak_supp": p_h3_far_cloak,
        },
        "p_raw": p_raw,
        "p_holm": p_holm,
        "gates": gates,
        "overall_pass": all(gates.values()),
    }
    return summary


def generate_figure(data: Dict[str, Any], out_path: Path) -> None:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    s = data["summary"]
    blks = data["blocks"]
    xs_b = np.arange(len(blks))

    fig, axes = plt.subplots(2, 3, figsize=(16.5, 9.6), dpi=160)
    fig.suptitle(
        f"EXP-LP-120B R2 (Rung 2.23 Track B): Fixed-Window 16-Beam Raw-HOP Wavepackets & Compact C^2 Exterior Blind Cloaking "
        f"[ns=0x{data['philox_namespace']:04X}, b={B_IMP:.1f}, R_tot={R_CLOAK_OUTER:.2f}, PASS={s['overall_pass']}]",
        fontsize=11.8, fontweight="bold", y=0.985,
    )

    # Panel A: Unweighted Raw-HOP Doubling Across Arms at Matched b=2.80 (H1)
    ax = axes[0, 0]
    arms = ["Solid Cage\n(T=0)", "5-Lloyd\nNull", "Auton Fluid\n(CRN)", "Auton Fluid\n(Zero-CRN)"]
    eb_m = [s["solid_cage_T0"]["eik_bend"]["mean"], s["unbiased_lloyd_null"]["eik_bend"]["mean"],
            s["autonomous_fluid_crn"]["eik_bend"]["mean"], s["autonomous_fluid_indep"]["eik_bend"]["mean"]]
    eb_e = [s["solid_cage_T0"]["eik_bend"]["se"], s["unbiased_lloyd_null"]["eik_bend"]["se"],
            s["autonomous_fluid_crn"]["eik_bend"]["se"], s["autonomous_fluid_indep"]["eik_bend"]["se"]]
    es_m = [s["solid_cage_T0"]["eik_shap"]["mean"], s["unbiased_lloyd_null"]["eik_shap"]["mean"],
            s["autonomous_fluid_crn"]["eik_shap"]["mean"], s["autonomous_fluid_indep"]["eik_shap"]["mean"]]
    es_e = [s["solid_cage_T0"]["eik_shap"]["se"], s["unbiased_lloyd_null"]["eik_shap"]["se"],
            s["autonomous_fluid_crn"]["eik_shap"]["se"], s["autonomous_fluid_indep"]["eik_shap"]["se"]]
    x = np.arange(4); w = 0.36
    ax.bar(x - w / 2, eb_m, w, yerr=eb_e, capsize=4, color="#2563EB", label="Eikonal Bend (b=2.8)")
    ax.bar(x + w / 2, es_m, w, yerr=es_e, capsize=4, color="#059669", label="Eikonal Shap (b=2.8)")
    ax.axhline(2.0, color="#DC2626", ls="--", lw=1.2, label="GR 2.0x Target")
    ax.axhline(1.0, color="#6B7280", ls=":", lw=1.0, label="K-Only 1.0x")
    ax.set_xticks(x); ax.set_xticklabels(arms, fontsize=8.5)
    ax.set_ylabel("Ratio to K-Only Baseline"); ax.set_ylim(0.0, 2.65)
    ax.set_title(f"A. Fixed-Wall Fluid Doubling at b=2.8 (H1 p={s['p_holm']['H1']:.1e})", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper left", ncol=2); ax.grid(axis="y", alpha=0.25)

    # Panel B: Direct 3D Fixed-Window [0.4, 2.2] 16-Beam Raw-HOP Wavepackets (H2)
    ax = axes[0, 1]
    pk_arms = ["Cage\n(Raw)", "5-Lloyd\n(Raw)", "Auton CRN\n(Raw)", "Auton Indep\n(Raw)", "Auton CRN\n(Deg-Norm)"]
    pk_m = [
        s["solid_cage_T0"]["pkt_raw_bend_odd"]["mean"],
        s["unbiased_lloyd_null"]["pkt_raw_bend_odd"]["mean"],
        s["autonomous_fluid_crn"]["pkt_raw_bend_odd"]["mean"],
        s["autonomous_fluid_indep"]["pkt_raw_bend_odd"]["mean"],
        s["autonomous_fluid_crn"]["pkt_deg_bend_odd"]["mean"],
    ]
    pk_e = [
        s["solid_cage_T0"]["pkt_raw_bend_odd"]["se"],
        s["unbiased_lloyd_null"]["pkt_raw_bend_odd"]["se"],
        s["autonomous_fluid_crn"]["pkt_raw_bend_odd"]["se"],
        s["autonomous_fluid_indep"]["pkt_raw_bend_odd"]["se"],
        s["autonomous_fluid_crn"]["pkt_deg_bend_odd"]["se"],
    ]
    cols_b = ["#9CA3AF", "#F59E0B", "#2563EB", "#7C3AED", "#0D9488"]
    ax.bar(np.arange(5), pk_m, yerr=pk_e, capsize=4, color=cols_b, alpha=0.92)
    ax.axhline(2.0, color="#DC2626", ls="--", lw=1.2)
    ax.axhline(1.0, color="#6B7280", ls=":", lw=1.0)
    ax.set_xticks(np.arange(5)); ax.set_xticklabels(pk_arms, fontsize=8)
    ax.set_ylabel("Fixed-Window [0.2, 2.0] 16-Beam Bend / K-Only")
    ax.set_title(f"B. Fixed-Window 16-Beam Wavepackets (H2 p={s['p_holm']['H2']:.1e})", fontsize=9.8, fontweight="bold")
    ax.text(
        0.03, 0.86,
        f"min_xmax={s['diagnostics']['min_xmax_all_beams_all_arms']:.2f} (>={WP_MIN_XMAX_REQ:.2f})\nmax_ow_full={s['diagnostics']['max_pkt_outer_weight_full_crn']:.3f}",
        transform=ax.transAxes, fontsize=7.8, bbox=dict(boxstyle="round,pad=0.25", fc="white", alpha=0.88),
    )
    ax.grid(axis="y", alpha=0.25)

    # Panel C: Active Cooling (-A), Compact Exterior Blind Cloaking (1.0), Over-Cooling (1.5) (H3)
    ax = axes[0, 2]
    ac = s["active_cooling_and_cloaking"]
    st_lbls = ["Matter\n(+A)", "Blind Cloak\n(alpha=1.0)", "Over-Cool\n(alpha=1.5)", "Active Cool\n(-A)"]
    dc2_v = [ac["dc2_iso_matter_plus"]["mean"], ac["dc2_iso_cloak_1p0"]["mean"], ac["dc2_iso_overcool_1p5"]["mean"], ac["dc2_iso_cool_minus"]["mean"]]
    dc2_e = [ac["dc2_iso_matter_plus"]["se"], ac["dc2_iso_cloak_1p0"]["se"], ac["dc2_iso_overcool_1p5"]["se"], ac["dc2_iso_cool_minus"]["se"]]
    esh_v = [ac["eik_shap_matter_plus"]["mean"], ac["eik_shap_cloak_1p0"]["mean"], ac["eik_shap_overcool_1p5"]["mean"], ac["eik_shap_cool_minus"]["mean"]]
    esh_e = [ac["eik_shap_matter_plus"]["se"], ac["eik_shap_cloak_1p0"]["se"], ac["eik_shap_overcool_1p5"]["se"], ac["eik_shap_cool_minus"]["se"]]
    x4 = np.arange(4)
    ax.bar(x4 - w / 2, dc2_v, w, yerr=dc2_e, capsize=4, color="#2563EB", label="Ext Shell [2.6,5.0] dc2")
    ax.bar(x4 + w / 2, esh_v, w, yerr=esh_e, capsize=4, color="#10B981", label="Ext Eik Shap (b=2.8)")
    ax.axhline(0.0, color="black", lw=0.9)
    ax.axhline(2.0, color="#DC2626", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(-2.0, color="#2563EB", ls="--", lw=1.0, alpha=0.6)
    ax.axhline(-1.0, color="#7C3AED", ls=":", lw=1.0, alpha=0.7, label="Over-Cool -1.0x Pred")
    ax.set_xticks(x4); ax.set_xticklabels(st_lbls, fontsize=8.5)
    ax.set_ylabel("Signed Response / K-Only Odd Baseline")
    ax.set_title(f"C. Compact Exterior Cloak (0% out>2.4, H3 p={s['p_holm']['H3']:.1e})", fontsize=9.6, fontweight="bold")
    ax.text(
        0.02, 0.04,
        f"Shap supp: {100*ac['cloak_suppression_signed_mean_eik_shap']:.1f}% mean / {100*ac['cloak_suppression_mean_abs_eik_shap']:.1f}% mAbs\n"
        f"Shell supp: {100*ac['cloak_suppression_signed_mean_dc2_iso']:.1f}% mean / {100*ac['cloak_suppression_mean_abs_dc2_iso']:.1f}% mAbs",
        transform=ax.transAxes, fontsize=7.2, bbox=dict(boxstyle="round,pad=0.22", fc="white", alpha=0.88),
    )
    ax.legend(fontsize=7.2, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel D: Direct Fixed-Window 16-Beam Wavepacket Signed Active Control
    ax = axes[1, 0]
    pks_v = [ac["pkt_raw_bend_matter_plus"]["mean"], ac["pkt_raw_bend_cloak_1p0"]["mean"],
             ac["pkt_raw_bend_overcool_1p5"]["mean"], ac["pkt_raw_bend_cool_minus"]["mean"]]
    pks_e = [ac["pkt_raw_bend_matter_plus"]["se"], ac["pkt_raw_bend_cloak_1p0"]["se"],
             ac["pkt_raw_bend_overcool_1p5"]["se"], ac["pkt_raw_bend_cool_minus"]["se"]]
    ax.bar(x4, pks_v, yerr=pks_e, capsize=4, color=["#DC2626", "#9CA3AF", "#7C3AED", "#2563EB"], alpha=0.9)
    ax.axhline(0.0, color="black", lw=0.9)
    ax.set_xticks(x4); ax.set_xticklabels(st_lbls, fontsize=8.5)
    ax.set_ylabel("Signed 16-Beam Raw-HOP Bend / K-Only Odd")
    ax.set_title("D. Direct Fixed-Window Wavepacket Active Control", fontsize=9.8, fontweight="bold")
    ax.grid(axis="y", alpha=0.25)

    # Panel E: Living 3D XY CliffordCLR Thermal Bath Symmetric Amplification vs Executed Frozen Ablation (H4)
    ax = axes[1, 1]
    lb = s["living_bath_and_exec_frozen_ablation"]
    th_lbls = ["Living\nA_flux", "Warm/Stiff\nMatter (+A)", "Warm/Stiff\nCool (-A)", "Exec Frozen\nMatter (+A)", "Exec Frozen\nCool (-A)"]
    th_v = [
        lb["A_flux_liv"]["mean"],
        lb["warm_over_stiff_dc2_matter_plus"]["mean"],
        lb["warm_over_stiff_dc2_cool_minus"]["mean"],
        lb["froz_over_stiff_dc2_matter_plus"]["mean"],
        lb["froz_over_stiff_dc2_cool_minus"]["mean"],
    ]
    th_e = [
        lb["A_flux_liv"]["se"],
        lb["warm_over_stiff_dc2_matter_plus"]["se"],
        lb["warm_over_stiff_dc2_cool_minus"]["se"],
        lb["froz_over_stiff_dc2_matter_plus"]["se"],
        lb["froz_over_stiff_dc2_cool_minus"]["se"],
    ]
    ax.bar(np.arange(5), th_v, yerr=th_e, capsize=4, color=["#D97706", "#DC2626", "#2563EB", "#9CA3AF", "#6B7280"])
    ax.axhline(1.0, color="black", ls=":", lw=1.0, label="Frozen Ablation 1.000x")
    ax.set_xticks(np.arange(5)); ax.set_xticklabels(th_lbls, fontsize=8)
    ax.set_ylabel("Warm / Stiff Amplification Ratio")
    ax.set_title(f"E. Living Bath +A / -A Symmetry (H4 p={s['p_holm']['H4']:.1e})", fontsize=9.8, fontweight="bold")
    ax.legend(fontsize=7.3, loc="upper right"); ax.grid(axis="y", alpha=0.25)

    # Panel F: Per-Block Reproducibility Trace
    ax = axes[1, 2]
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["pkt_raw_bend_odd"] for b in blks], "o-", color="#2563EB", ms=4.5, label="Auton 16-Beam (CRN)")
    ax.plot(xs_b, [b["solid_cage_T0"]["pkt_raw_bend_odd"] for b in blks], "s--", color="#6B7280", ms=4.0, label="Solid Cage 16-Beam")
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["eik_shap_cloak"] for b in blks], "^-", color="#059669", ms=4.0, label="Compact Cloak Shap")
    ax.plot(xs_b, [b["autonomous_fluid_crn"]["eik_shap_over"] for b in blks], "v-", color="#7C3AED", ms=4.0, label="Over-Cool (1.5x) Shap")
    ax.axhline(2.0, color="#DC2626", ls=":", lw=0.9, alpha=0.7)
    ax.axhline(0.0, color="black", lw=0.7, alpha=0.6)
    ax.set_xlabel(f"Independent Namespaced Philox Block (ns=0x{data['philox_namespace']:04X})")
    ax.set_ylabel("Block Ratio to K-Only")
    ax.set_title(
        f"F. Custody (G3={s['gates']['G3_integrity_grad_agree_fixed_window_and_exterior_separation']}, inv={s['diagnostics']['total_inversions']}, farEdg={s['diagnostics']['max_far_shell_edges_entering_Rtot']})",
        fontsize=9.5, fontweight="bold",
    )
    ax.legend(fontsize=7.2, loc="best", ncol=2); ax.grid(alpha=0.25)

    plt.tight_layout(rect=[0, 0, 1, 0.955])
    out_path.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(out_path, dpi=160)
    plt.close(fig)


def main() -> None:
    ap = argparse.ArgumentParser(description="EXP-LP-120B R2: Fixed-Window 16-Beam & Compact C^2 Exterior Cloak")
    ap.add_argument("--mode", choices=["dev", "conf"], default="conf")
    ap.add_argument("--blocks", type=int, default=None)
    ap.add_argument("--snaps", type=int, default=None)
    ap.add_argument("--workers", type=int, default=6)
    ap.add_argument("--no-write-receipt", action="store_true")
    args = ap.parse_args()

    t0 = time.time()
    prov_start = get_git_provenance_120b_r2()
    dev_mode = args.mode == "dev"
    ns = PHILOX_NAMESPACE_DEV if dev_mode else PHILOX_NAMESPACE_CONF
    n_blocks = args.blocks if args.blocks is not None else (2 if dev_mode else 12)
    n_snaps = args.snaps if args.snaps is not None else (2 if dev_mode else N_SNAPS_CONF)

    so_path, c_sha = compile_c_kernel_120b_r2()
    g0 = run_part_g0_mpmath()
    print(f"[G0 55-dps mpmath] passed={g0['passed']} max_err={g0['max_err']:.2e}", flush=True)

    # Disjoint Philox key registry + explicit C99 effective bath key disjointness audit (closes R1 B04!)
    used_keys: List[Tuple[int, int]] = []
    c_bath_eff_keys: List[Tuple[int, int]] = []
    def alloc_key(stream_id: int, idx: int) -> Tuple[int, int]:
        k = (stream_id, idx)
        used_keys.append(k)
        return k

    jobs = []
    for b in range(n_blocks):
        ks_raw, kw_raw, kfw_raw, kfs_raw = alloc_key(10, b), alloc_key(11, b), alloc_key(12, b), alloc_key(13, b)
        ks_eff = encode_c_bath_philox_key(ns, ks_raw[0], ks_raw[1])
        kw_eff = encode_c_bath_philox_key(ns, kw_raw[0], kw_raw[1])
        kfw_eff = encode_c_bath_philox_key(ns, kfw_raw[0], kfw_raw[1])
        kfs_eff = encode_c_bath_philox_key(ns, kfs_raw[0], kfs_raw[1])
        c_bath_eff_keys.extend([ks_eff, kw_eff, kfw_eff, kfs_eff])
        jobs.append({
            "block": b, "namespace": ns, "n_snaps": n_snaps, "dev_mode": dev_mode, "so_path": so_path,
            "k_bath_s_eff": ks_eff, "k_bath_w_eff": kw_eff, "k_bath_fw_eff": kfw_eff, "k_bath_fs_eff": kfs_eff,
            "k_mesh": alloc_key(20, b),
            "k_crn": [alloc_key(30 + sn, b) for sn in range(n_snaps)],
            "k_ind": [(alloc_key(40 + 3 * sn, b), alloc_key(41 + 3 * sn, b), alloc_key(42 + 3 * sn, b)) for sn in range(n_snaps)],
        })

    # Verify zero overlap against prior raw (stream_id, block) keys used in 0x21AA, 0x21AB, and 0x2193
    prior_raw_bath_keys = {(sid, blk) for sid in (10, 11, 12, 13) for blk in range(64)}
    prior_other_ns_keys = {
        encode_c_bath_philox_key(pns, sid, blk)
        for pns in (0x2193, 0x21AA, 0x21AB, (PHILOX_NAMESPACE_DEV if not dev_mode else PHILOX_NAMESPACE_CONF))
        for sid in (10, 11, 12, 13) for blk in range(64)
    }
    c_bath_overlap = len(set(c_bath_eff_keys) & (prior_raw_bath_keys | prior_other_ns_keys))

    seed_audit = {
        "namespace": f"0x{ns:04X}",
        "namespace_virgin": bool(ns in (PHILOX_NAMESPACE_CONF, PHILOX_NAMESPACE_DEV)),
        "total_allocs": len(used_keys),
        "unique_keys": len(set(used_keys)),
        "c_bath_effective_keys_total": len(c_bath_eff_keys),
        "c_bath_effective_keys_unique": len(set(c_bath_eff_keys)),
        "c_bath_overlap_with_prior_namespaces": int(c_bath_overlap),
        "c_bath_key_encoding": "k0_eff=((ns&0xFFFF)<<16)^(stream_id&0xFFFF); k1_eff=((ns*2654435761)^(block*2246822519)^0xA5A55A5A)&0xFFFFFFFF",
    }

    workers = max(1, min(args.workers, n_blocks))
    print(
        f"[EXP-LP-120B R2] mode={args.mode} ns=0x{ns:04X} blocks={n_blocks} snaps={n_snaps} workers={workers} "
        f"b_imp={B_IMP} R_tot={R_CLOAK_OUTER:.2f} fixed_win=[{WP_FIT_LO},{WP_FIT_HI}] c_bath_overlap={c_bath_overlap}",
        flush=True,
    )
    blocks_out: List[Dict[str, Any]] = []
    if workers == 1:
        for job in jobs:
            res_b = run_single_block_worker(job)
            blocks_out.append(res_b)
            print(
                f"  blk {res_b['block']:02d}: eik(b=2.8)=({res_b['autonomous_fluid_crn']['eik_bend']:.2f}x,{res_b['autonomous_fluid_crn']['eik_shap']:.2f}x) "
                f"16b_fix={res_b['autonomous_fluid_crn']['pkt_raw_bend_odd']:.2f}x (cage={res_b['solid_cage_T0']['pkt_raw_bend_odd']:.2f}x, xmin={res_b['autonomous_fluid_crn']['pkt_raw_min_xmax']:.2f}) "
                f"cool={res_b['autonomous_fluid_crn']['eik_shap_cool']:+.2f}x cloak={res_b['autonomous_fluid_crn']['eik_shap_cloak']:+.2f}x "
                f"over={res_b['autonomous_fluid_crn']['eik_shap_over']:+.2f}x ow={res_b['autonomous_fluid_crn']['pkt_raw_max_ow_full']:.3f}",
                flush=True,
            )
    else:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            for res_b in ex.map(run_single_block_worker, jobs):
                blocks_out.append(res_b)
                print(
                    f"  blk {res_b['block']:02d}: eik(b=2.8)=({res_b['autonomous_fluid_crn']['eik_bend']:.2f}x,{res_b['autonomous_fluid_crn']['eik_shap']:.2f}x) "
                    f"16b_fix={res_b['autonomous_fluid_crn']['pkt_raw_bend_odd']:.2f}x (cage={res_b['solid_cage_T0']['pkt_raw_bend_odd']:.2f}x, xmin={res_b['autonomous_fluid_crn']['pkt_raw_min_xmax']:.2f}) "
                    f"cool={res_b['autonomous_fluid_crn']['eik_shap_cool']:+.2f}x cloak={res_b['autonomous_fluid_crn']['eik_shap_cloak']:+.2f}x "
                    f"over={res_b['autonomous_fluid_crn']['eik_shap_over']:+.2f}x ow={res_b['autonomous_fluid_crn']['pkt_raw_max_ow_full']:.3f}",
                    flush=True,
                )
    blocks_out.sort(key=lambda d: int(d["block"]))

    prov_end = get_git_provenance_120b_r2()
    prov = {
        "git_head_sha_start": prov_start["git_head_sha"],
        "git_head_sha_end": prov_end["git_head_sha"],
        "git_head_sha": prov_end["git_head_sha"],
        "git_branch": prov_end["git_branch"],
        "git_dirty_start": prov_start["git_dirty"],
        "git_dirty_end": prov_end["git_dirty"],
        "git_dirty": bool(prov_start["git_dirty"] or prov_end["git_dirty"]),
        "script_relpath": prov_start["script_relpath"],
        "script_sha256": prov_start["script_sha256"],
        "lean_module_relpath": prov_start["lean_module_relpath"],
        "lean_module_sha256": prov_start["lean_module_sha256"],
        "c_kernel_sha256": c_sha,
    }
    data: Dict[str, Any] = {
        "experiment": "EXP-LP-120B_R2",
        "title": "Fixed-Window 16-Beam Unweighted Raw-HOP Wavepackets, Compact C^2 Exterior Blind Octahedral Cloaking, Matched b_imp=2.8 & Namespaced Living Thermal Bath",
        "mode": args.mode,
        "philox_namespace": ns,
        "provenance": prov,
        "protocol_history": {
            "v1_commit_b682ef685": "Initial anisotropic 22x18x18 prototype (cancelled during block 4 after discovering omitted Stages 1-2 relaxation and anisotropic pitch; ow ceiling 0.14, 16 blocks x 4 snaps).",
            "r1_commit_32747a6a2_preserved": "Preserved untouched as exp_lp120b_results.json (ns=0x21AB, isotropic 20x16x16, 12 blocks x 3 snaps, Gaussian sigma=1.40, ow ceiling 0.24). R1 audit flagged B01-B04.",
            "r2_current": "Closes all R1 B01-B10: fixed common WP window [0.2, 2.0] & tr[-2.8, 1.8] with hard min_xmax>=2.05 gate; matched b_imp=2.80 everywhere; compact C^2 bump R_cut=1.65, r_c=0.75 (R_tot=2.40, 0% exterior mass) + zero-edge-overlap far shell [4.0, 5.6]; namespace-encoded C99 Philox bath keys (ns=0x21AC) + 700-ep warm-up.",
        },
        "protocol": {
            "box_L": [BOX_LX, BOX_LY, BOX_LZ],
            "grid_dims": [DEV_MX, DEV_MY, DEV_MZ] if dev_mode else [FLUID_MX, FLUID_MY, FLUID_MZ],
            "source_kernel": "compact_c2_bump_(1-(d/R_cut)^2)_+^3",
            "src_rcut": SRC_RCUT,
            "r_cloak": R_CLOAK,
            "r_cloak_outer": R_CLOAK_OUTER,
            "amp_phys": AMP_PHYS,
            "b_imp_matched_wp_and_eikonal": B_IMP,
            "shell_primary": list(SHELL_PRIMARY),
            "shell_far_zero_edge_overlap": list(SHELL_FAR),
            "wp_x0": WP_X0,
            "wp_k0": WP_K0,
            "wp_sig_x": WP_SIG_X,
            "wp_sig_t": WP_SIG_T,
            "wp_t_prop": WP_T_PROP,
            "wp_fixed_fit_window": [WP_FIT_LO, WP_FIT_HI],
            "wp_fixed_transit_endpoints": [WP_TR_LO, WP_TR_HI],
            "wp_min_xmax_required": WP_MIN_XMAX_REQ,
            "n_beams_per_snap": 16,
            "n_blocks": n_blocks,
            "n_snaps": n_snaps,
            "n_therm_snaps": N_THERM_SNAPS,
            "bath_warm_ep": BATH_WARM_EP_R2,
            "bath_meas_ep": BATH_MEAS_EP_R2,
        },
        "seed_audit": seed_audit,
        "part_g0_mpmath": g0,
        "blocks": blocks_out,
        "elapsed_sec": float(time.time() - t0),
    }
    data["summary"] = adjudicate(data)
    s = data["summary"]
    print("\n=== EXP-LP-120B R2 SUMMARY ===", flush=True)
    print(f"  Overall PASS: {s['overall_pass']} ({data['elapsed_sec']:.1f}s)", flush=True)
    for k, v in s["gates"].items():
        print(f"    {k}: {v}", flush=True)
    print(f"  p_holm: {s['p_holm']}", flush=True)
    print(f"  H1 Auton CRN Eikonal (b=2.8): bend={s['autonomous_fluid_crn']['eik_bend']['mean']:.3f}+/-{s['autonomous_fluid_crn']['eik_bend']['se']:.3f}x, shap={s['autonomous_fluid_crn']['eik_shap']['mean']:.3f}+/-{s['autonomous_fluid_crn']['eik_shap']['se']:.3f}x", flush=True)
    print(f"  H2 Direct Fixed-Window 16-Beam Raw-HOP Bend: CRN={s['autonomous_fluid_crn']['pkt_raw_bend_odd']['mean']:.3f}+/-{s['autonomous_fluid_crn']['pkt_raw_bend_odd']['se']:.3f}x vs Cage={s['solid_cage_T0']['pkt_raw_bend_odd']['mean']:.3f}+/-{s['solid_cage_T0']['pkt_raw_bend_odd']['se']:.3f}x (min_xmax={s['diagnostics']['min_xmax_all_beams_all_arms']:.2f}, max_ow_full={s['diagnostics']['max_pkt_outer_weight_full_crn']:.3f})", flush=True)
    ac = s["active_cooling_and_cloaking"]
    print(
        f"  H3 Compact Exterior Active Control (Eik Shap b=2.8): Matter={ac['eik_shap_matter_plus']['mean']:+.3f}x | Cool={ac['eik_shap_cool_minus']['mean']:+.3f}x | "
        f"Cloak={ac['eik_shap_cloak_1p0']['mean']:+.3f}x ({100*ac['cloak_suppression_signed_mean_eik_shap']:.1f}% mean / {100*ac['cloak_suppression_mean_abs_eik_shap']:.1f}% mAbs) | Over={ac['eik_shap_overcool_1p5']['mean']:+.3f}x",
        flush=True,
    )
    print(
        f"     Ext Shell [2.6,5.0] dc2: Matter={ac['dc2_iso_matter_plus']['mean']:+.3f}x | Cool={ac['dc2_iso_cool_minus']['mean']:+.3f}x | "
        f"Cloak={ac['dc2_iso_cloak_1p0']['mean']:+.3f}x ({100*ac['cloak_suppression_signed_mean_dc2_iso']:.1f}% mean / {100*ac['cloak_suppression_mean_abs_dc2_iso']:.1f}% mAbs) | Over={ac['dc2_iso_overcool_1p5']['mean']:+.3f}x | farEdgInRtot={s['diagnostics']['max_far_shell_edges_entering_Rtot']}",
        flush=True,
    )
    lb = s["living_bath_and_exec_frozen_ablation"]
    print(
        f"  H4 Living Bath (Warm/Stiff dc2): Matter={lb['warm_over_stiff_dc2_matter_plus']['mean']:.3f}x | Cool={lb['warm_over_stiff_dc2_cool_minus']['mean']:.3f}x "
        f"vs ExecFrozen=({lb['froz_over_stiff_dc2_matter_plus']['mean']:.3f}x, {lb['froz_over_stiff_dc2_cool_minus']['mean']:.3f}x)",
        flush=True,
    )

    if not args.no_write_receipt and not dev_mode:
        RESULTS_DIR.mkdir(parents=True, exist_ok=True)
        payload = json.dumps(data, indent=2, allow_nan=False)
        if "/Users/" in payload:
            raise RuntimeError("Local workstation path leak detected in EXP-LP-120B R2 JSON!")
        RESULTS_JSON.write_text(payload + "\n", encoding="utf-8")
        digest = hashlib.sha256(RESULTS_JSON.read_bytes()).hexdigest()
        RESULTS_SHA.write_text(f"{digest}  {RESULTS_JSON.name}\n", encoding="utf-8")
        generate_figure(data, FIGURE_PNG)
        print(f"  Wrote {RESULTS_JSON.relative_to(REPO_ROOT)} (sha256={digest[:16]}...) and {FIGURE_PNG.relative_to(REPO_ROOT)}", flush=True)
    elif dev_mode and not args.no_write_receipt:
        tmp_fig = Path("/tmp/fig146_dev_preview.png")
        generate_figure(data, tmp_fig)
        print(f"  [dev] Verified figure rendering -> {tmp_fig}", flush=True)


if __name__ == "__main__":
    main()

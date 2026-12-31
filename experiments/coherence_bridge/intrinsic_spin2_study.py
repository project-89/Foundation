"""CB-014B Provenance-Bound Driver & Clean-Git Audit Engine (v2.0.0):
Intrinsic Microscopic Spin-2 & 1/r Emergence via Dynamical Shear Fluidization
on a Living Lebedev-26 Lattice.

ZERO imposed Symanzik ADM curl-curl operator. ZERO external 1/(4*pi*r) FFT Poisson kernel.

Usage:
  python3 intrinsic_spin2_study.py --rehearsal --out-dir receipts/cb-014b-rehearsal-v3 --workers 4
  python3 intrinsic_spin2_study.py --confirmatory --out-dir receipts/cb-014b --workers 8 --require-clean-git
  python3 intrinsic_spin2_study.py --audit-only receipts/cb-014b --require-clean-git
"""
from __future__ import annotations

import argparse
import hashlib
import json
import math
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np
from scipy.linalg import expm
from scipy.optimize import minimize_scalar
from scipy.special import ive
from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import intrinsic_spin2_engine as eng  # noqa: E402

SCHEMA_VERSION = "cb-014b-v2.0.1"
BUNDLE_FILES = [
    "cb-014b.md",
    "IntrinsicFluidizedSpin2Emergence.lean",
    "receipts/lean-014b.log",
    "intrinsic_spin2_engine.py",
    "intrinsic_spin2_study.py",
]

# Fixed physical parameters (v2.0.0)
L_BOX = 24
BETA_AMB = 0.38
ETA_DT = 0.25
N_THERM = 160
N_PROD = 140
K_INIT3_REF = [8.899266250764146, 8.68284214858325, 8.576200549311745]

R_WARM_CORE = 2.5
AMP_WARM_CORE = 0.11
R_COOL_ANTI = 2.8
AMP_COOL_ANTI = 0.16
G_SKY = 6.0
SKY_E4 = 16.0
SKY_M2 = 0.14
SKY_R0 = 3.4
SKY_RELAX_STEPS = 2600
SKY_RELAX_DT = 0.0025

G_EM_FAR = 0.0040
MS2_SOLID_STATIC = 0.05
MS2_MAXWELL_DYN = 0.25
MAXWELL_DT = 0.02
MAXWELL_SW_STEPS = 900   # T = 18.0
MAXWELL_WP_STEPS = 450   # T = 9.0

# Wavepacket parameters (exact lattice phase-speed calibrated, ZERO ADM, ZERO P_TT)
BEAM_X0 = 6.5
BEAM_B_CORE = 3.0
BEAM_B_FAR = 7.5
BEAM_K0 = math.pi / 2.0
BEAM_SX = 1.8
BEAM_ST_CORE = 1.8
BEAM_ST_FAR = 1.4
BEAM_DT = 0.06
BEAM_NSTEPS = 220  # T = 13.2 cleanly crossing x = 12 (flat dx ~ 8.1-8.5, x_final ~ 14.6-15.0)
PCG_TOL = 1e-8
PCG_MAXIT = 25


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def compute_bundle_digests() -> tuple[dict[str, str], str]:
    digests: dict[str, str] = {}
    h = hashlib.sha256()
    for rel in BUNDLE_FILES:
        p = HERE / rel
        d = sha256_file(p)
        digests[rel] = d
        h.update(f"{rel}:{d}\n".encode("utf-8"))
    return digests, h.hexdigest()


def git_info() -> tuple[str, bool]:
    head = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=str(HERE), text=True
    ).strip()
    st = subprocess.check_output(
        ["git", "status", "--porcelain", "--", str(HERE)], cwd=str(HERE), text=True
    ).strip()
    return head, (len(st) == 0)


def write_json_with_sidecar(path: Path, payload: dict[str, Any]) -> str:
    text = json.dumps(payload, indent=2, sort_keys=True) + "\n"
    path.write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    (path.parent / f"{path.name}.sha256").write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return digest


def verify_json_sidecar(path: Path) -> tuple[bool, str]:
    sc = path.parent / f"{path.name}.sha256"
    if not path.exists() or not sc.exists():
        return False, "missing"
    expected = sc.read_text(encoding="utf-8").strip().split()[0]
    actual = sha256_file(path)
    return (actual == expected), actual


def all_finite_recursive(obj: Any) -> bool:
    if isinstance(obj, bool):
        return True
    if isinstance(obj, (int, np.integer)):
        return True
    if isinstance(obj, (float, np.floating)):
        return math.isfinite(float(obj))
    if isinstance(obj, dict):
        return all(all_finite_recursive(v) for v in obj.values())
    if isinstance(obj, (list, tuple)):
        return all(all_finite_recursive(v) for v in obj)
    return True


def R_su2_py(K: float) -> float:
    return float(ive(2, 2.0 * K) / ive(1, 2.0 * K)) if K > 1e-12 else 0.5 * K


def F26_py(K: float) -> float:
    return K / (13.0 * R_su2_py(K)) if K > 1e-10 else 2.0 / 13.0


def lean_thm7_biref_110(K_sh: list[float]) -> dict[str, float]:
    """Exact Lean Theorem 7 (1,1,0) Schur-complement TT eigenvalues for arbitrary shell stiffnesses."""
    Km = (2.0 / 7.0) * K_sh[0] + (16.0 / 35.0) * K_sh[1] + (9.0 / 35.0) * K_sh[2]
    s1, s2, s3 = K_sh[0] / Km, K_sh[1] / Km, K_sh[2] / Km
    Sp = (17.0*s3*s2 + 45.0*s3*s1 + 8.0*s2*s2 + 50.0*s2*s1) / (210.0 * (8.0*s3 + 17.0*s2 + 5.0*s1))
    Sx = (2.0 / 105.0) * s2
    cp, cx = math.sqrt(Sp), math.sqrt(Sx)
    biref_pct = abs(cp - cx) / (0.5 * (cp + cx)) * 100.0
    return {"S_plus": float(Sp), "S_cross": float(Sx), "biref_pct": float(biref_pct)}


def mode_basis_voigt(k: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    khat = k / np.linalg.norm(k)
    ref = np.array([1.0, 0.0, 0.0]) if abs(khat[0]) < 0.9 else np.array([0.0, 1.0, 0.0])
    e1 = np.cross(khat, ref)
    e1 /= np.linalg.norm(e1)
    e2 = np.cross(khat, e1)
    s2 = math.sqrt(2.0)

    def sv(M: np.ndarray) -> np.ndarray:
        return np.array([M[0, 0], M[1, 1], M[2, 2], s2*M[0, 1], s2*M[0, 2], s2*M[1, 2]])

    Ep = (np.outer(e1, e1) - np.outer(e2, e2)) / s2
    Ex = (np.outer(e1, e2) + np.outer(e2, e1)) / s2
    Et = (np.outer(e1, e1) + np.outer(e2, e2)) / s2
    return sv(Ep), sv(Ex), sv(Et)


def grid_coords(L: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    c = np.arange(L, dtype=np.float64)
    X, Y, Z = np.meshgrid(c, c, c, indexing="ij")
    half = 0.5 * L
    dx = (X - half + half) % L - half
    dy = (Y - half + half) % L - half
    dz = (Z - half + half) % L - half
    R = np.sqrt(dx * dx + dy * dy + dz * dz)
    return X, Y, Z, R


def make_beam_init(
    L: int, pol: str, x0: float, b_imp: float, k0: float, sx: float, st: float
) -> tuple[np.ndarray, np.ndarray, float]:
    """Initialize polarized localized TT+ or TT-cross wavepacket (ZERO ADM, ZERO P_TT projection)
    using exact lattice Directed-26 phase speed c_ph(k0) along x."""
    X, Y, Z, _ = grid_coords(L)
    half = 0.5 * L
    dx = (X - x0 + half) % L - half
    dy = (Y - (half + b_imp) + half) % L - half
    dz = (Z - half + half) % L - half
    env = np.exp(-0.5 * (dx / sx) ** 2 - 0.5 * (dy * dy + dz * dz) / (st * st))
    ph = k0 * dx
    val = env * np.cos(ph)
    dval = env * (-(dx / (sx * sx)) * np.cos(ph) - k0 * np.sin(ph))

    A, B, C, _, _ = eng.build_bloch_matrices(
        np.array([k0, 0.0, 0.0]), beta_vol=eng.BETA_VOL_EINSTEIN, ms2=0.0, c_norm=eng.C_NORM_EXACT
    )
    S = A - B @ np.linalg.inv(C) @ B.conj().T
    c_ph = float(np.sqrt(np.real(S[5, 5]))) / k0

    h0 = np.zeros((6, L, L, L), dtype=np.float64)
    v0 = np.zeros((6, L, L, L), dtype=np.float64)
    inv_s2 = 1.0 / math.sqrt(2.0)
    if pol == "plus":
        h0[1] = val * inv_s2
        h0[2] = -val * inv_s2
        v0[1] = -c_ph * dval * inv_s2
        v0[2] = +c_ph * dval * inv_s2
    elif pol == "cross":
        h0[5] = val
        v0[5] = -c_ph * dval
    else:
        raise ValueError(f"Unknown pol {pol}")
    return h0, v0, c_ph


def fourier_mode_diagnostics(
    L: int, h_arr: np.ndarray, pi_arr: np.ndarray | None = None, E0: float | None = None
) -> dict[str, float]:
    """Diagnostic-only orthogonal Fourier decomposition of symmetric 3x3 tensor field into
    TT (spin-2), TrT (luminal breathing), and Longitudinal/Gauge sectors (NEVER used in evolution).
    When pi_arr and E0 are provided, also decomposes canonical transverse momentum Py = <pi, Dy h>
    orthogonally into Py_TT / E0, Py_TrT / E0, and Py_Long / E0 via Parseval's theorem."""
    ks = 2.0 * np.pi * np.fft.fftfreq(L)
    KX, KY, KZ = np.meshgrid(ks, ks, ks, indexing="ij")
    K2 = KX * KX + KY * KY + KZ * KZ
    invK2 = np.where(K2 > 0.0, 1.0 / np.where(K2 > 0.0, K2, 1.0), 0.0)
    kvec = np.stack([KX, KY, KZ], axis=0)
    P = np.zeros((3, 3, L, L, L), dtype=np.float64)
    for i in range(3):
        for j in range(3):
            P[i, j] = (1.0 if i == j else 0.0) - kvec[i] * kvec[j] * invK2
    s2 = math.sqrt(2.0)

    def split_tensor(arr: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
        fk = np.fft.fftn(arr, axes=(1, 2, 3))
        T = np.zeros((3, 3, L, L, L), dtype=np.complex128)
        T[0, 0] = fk[0]; T[1, 1] = fk[1]; T[2, 2] = fk[2]
        T[0, 1] = T[1, 0] = fk[3] / s2
        T[0, 2] = T[2, 0] = fk[4] / s2
        T[1, 2] = T[2, 1] = fk[5] / s2
        TT_full = np.einsum("ia...,ab...,jb...->ij...", P, T, P)
        tr_T = TT_full[0, 0] + TT_full[1, 1] + TT_full[2, 2]
        T_trt = 0.5 * P * tr_T[None, None, ...]
        T_tt = TT_full - T_trt
        T_long = T - TT_full
        T_tt[:, :, 0, 0, 0] = 0.0
        T_trt[:, :, 0, 0, 0] = 0.0
        T_long[:, :, 0, 0, 0] = T[:, :, 0, 0, 0]
        return T, T_tt, T_trt, T_long

    H, H_tt, H_trt, H_long = split_tensor(h_arr)
    eh = max(float(np.sum(np.abs(H) ** 2)), 1e-30)
    out = {
        "tt_frac_h": float(np.sum(np.abs(H_tt) ** 2)) / eh,
        "trt_frac_h": float(np.sum(np.abs(H_trt) ** 2)) / eh,
        "long_frac_h": float(np.sum(np.abs(H_long) ** 2)) / eh,
    }
    if pi_arr is not None:
        Pi, Pi_tt, Pi_trt, Pi_long = split_tensor(pi_arr)
        ep = max(float(np.sum(np.abs(Pi) ** 2)), 1e-30)
        out["tt_frac_pi"] = float(np.sum(np.abs(Pi_tt) ** 2)) / ep
        out["trt_frac_pi"] = float(np.sum(np.abs(Pi_trt) ** 2)) / ep
        out["long_frac_pi"] = float(np.sum(np.abs(Pi_long) ** 2)) / ep
        if E0 is not None and abs(E0) > 1e-30:
            inv_N = 1.0 / float(L ** 3)
            dy_mult = 1j * np.sin(KY)

            def py_sector(Pk: np.ndarray, Hk: np.ndarray) -> float:
                return float(np.real(np.sum(np.conj(Pk) * (dy_mult[None, None, ...] * Hk))) * inv_N) / E0

            out["Py_TT_over_E0"] = py_sector(Pi_tt, H_tt)
            out["Py_TrT_over_E0"] = py_sector(Pi_trt, H_trt)
            out["Py_Long_over_E0"] = py_sector(Pi_long, H_long)
            out["Py_tot_over_E0"] = py_sector(Pi, H)
    return out


def build_core_excision_masks(L: int, r_cut: float) -> tuple[np.ndarray, np.ndarray]:
    """Return boolean masks (site_in_core[L,L,L], edge_in_core[13*L^3]) for r < r_cut."""
    _, _, _, R = grid_coords(L)
    core_mask = R < r_cut
    dirs13 = [
        (1, 0, 0), (0, 1, 0), (0, 0, 1),
        (1, 1, 0), (1, -1, 0), (1, 0, 1), (1, 0, -1), (0, 1, 1), (0, 1, -1),
        (1, 1, 1), (1, 1, -1), (1, -1, 1), (1, -1, -1),
    ]
    edge_core = np.zeros((L, L, L, 13), dtype=bool)
    for b, (dx, dy, dz) in enumerate(dirs13):
        nbr_core = np.roll(core_mask, shift=(-dx, -dy, -dz), axis=(0, 1, 2))
        edge_core[:, :, :, b] = core_mask | nbr_core
    return core_mask, edge_core.reshape(-1)


def radial_shell_mean(field: np.ndarray, R: np.ndarray, r_int: int) -> float:
    mask = np.abs(R - float(r_int)) < 0.5
    return float(np.mean(field[mask]))


def fit_1overr_3d(field: np.ndarray, R: np.ndarray, r_min: float = 3.0, r_max: float = 9.0) -> dict[str, float]:
    """Fit field(x) = a / r + b over all 3D lattice sites with r in [r_min, r_max]."""
    mask = (R >= r_min) & (R <= r_max)
    inv_r = 1.0 / R[mask]
    y = field[mask]
    A = np.column_stack([inv_r, np.ones_like(inv_r)])
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    pred = A @ coef
    ss_res = float(np.sum((y - pred) ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = 1.0 - ss_res / max(ss_tot, 1e-30)
    return {"slope": float(coef[0]), "offset": float(coef[1]), "r2": float(r2)}


def fit_yukawa_exterior(ds_field: np.ndarray, R: np.ndarray, r_min: int = 3, r_max: int = 6) -> dict[str, float]:
    """Fit log(|r * ds_shell(r)|) = -m_K * r + c on strictly source-free exterior shells r_min..r_max."""
    rs = np.arange(r_min, r_max + 1, dtype=np.float64)
    vals = np.array([abs(radial_shell_mean(ds_field, R, int(r))) for r in rs])
    if np.any(vals <= 1e-14):
        return {"m_K": 0.0, "r2": 0.0, "vals": vals.tolist()}
    y = np.log(rs * vals)
    A = np.column_stack([-rs, np.ones_like(rs)])
    coef = np.linalg.lstsq(A, y, rcond=None)[0]
    pred = A @ coef
    ss_res = float(np.sum((y - pred) ** 2))
    ss_tot = float(np.sum((y - np.mean(y)) ** 2))
    r2 = 1.0 - ss_res / max(ss_tot, 1e-30)
    return {"m_K": float(coef[0]), "r2": float(r2), "vals": [float(v) for v in vals]}


def python_grad_hu_micro_reference(
    L: int, h: np.ndarray, u: np.ndarray, s_edge: np.ndarray,
    beta_vol: float, ms2: float, c_norm: float
) -> tuple[np.ndarray, np.ndarray, float]:
    """Independent pure-Python reference implementation of H_micro[h, u; s_edge] for C99 cross-check."""
    bonds = eng.lebedev26_directed_bonds()
    s_edge_3d = s_edge.reshape(L, L, L, 13)
    eps = np.zeros((26, L, L, L), dtype=np.float64)
    eb = np.zeros((L, L, L), dtype=np.float64)
    for b_idx, (d, r, dhat, voigt, w) in enumerate(bonds):
        eh = sum(voigt[c] * h[c] for c in range(6))
        eu = sum(dhat[a] * (np.roll(u[a], shift=(-d[0], -d[1], -d[2]), axis=(0, 1, 2)) - u[a]) for a in range(3)) / r
        eps[b_idx] = eh - eu
        eb += w * eps[b_idx]

    V = 0.0
    geps = np.zeros((26, L, L, L), dtype=np.float64)
    geb = np.zeros((L, L, L), dtype=np.float64)
    for b_idx, (d, r, dhat, voigt, w) in enumerate(bonds):
        e13 = b_idx // 2
        is_fwd = (b_idx % 2 == 0)
        if is_fwd:
            se = s_edge_3d[:, :, :, e13]
        else:
            se = np.roll(s_edge_3d[:, :, :, e13], shift=(-d[0], -d[1], -d[2]), axis=(0, 1, 2))
        ed = eps[b_idx] - eb
        ded = np.roll(ed, shift=(-d[0], -d[1], -d[2]), axis=(0, 1, 2)) - ed
        deb = np.roll(eb, shift=(-d[0], -d[1], -d[2]), axis=(0, 1, 2)) - eb
        fac = c_norm * (w / (r * r)) * se
        V += 0.5 * float(np.sum(fac * (ded * ded + beta_vol * deb * deb)))
        fd = fac * ded
        fb = fac * beta_vol * deb
        geps[b_idx] += np.roll(fd, shift=(d[0], d[1], d[2]), axis=(0, 1, 2)) - fd
        geb += (np.roll(fb, shift=(d[0], d[1], d[2]), axis=(0, 1, 2)) - fb) - (
            np.roll(fd, shift=(d[0], d[1], d[2]), axis=(0, 1, 2)) - fd
        )
        if ms2 > 0.0:
            fms = c_norm * w * ms2 * se
            V += 0.5 * float(np.sum(fms * eps[b_idx] * eps[b_idx]))
            geps[b_idx] += fms * eps[b_idx]

    gh = np.zeros((6, L, L, L), dtype=np.float64)
    gu = np.zeros((3, L, L, L), dtype=np.float64)
    for b_idx, (d, r, dhat, voigt, w) in enumerate(bonds):
        ge = geps[b_idx] + w * geb
        for c in range(6):
            gh[c] += voigt[c] * ge
        ge_shift = np.roll(ge, shift=(d[0], d[1], d[2]), axis=(0, 1, 2))
        for a in range(3):
            gu[a] += (dhat[a] / r) * (ge - ge_shift)
    return gh, gu, V


def fit_cosine_frequency(trace: np.ndarray, dt: float, w_lo: float, w_hi: float) -> float:
    """Fit damped cosine A * exp(-gam*t) * cos(w*t) cleanly to extract standing-wave frequency w."""
    t = np.arange(1, len(trace) + 1, dtype=np.float64) * dt
    # Coarse grid search for w followed by Brent refinement (2-param linear LS for cos/sin at each w)
    ws = np.linspace(w_lo, w_hi, 200)
    best_w = float(ws[0])
    best_err = 1e30

    def loss(w: float) -> float:
        c = np.cos(w * t)
        s = np.sin(w * t)
        M = np.column_stack([c, s])
        coef = np.linalg.lstsq(M, trace, rcond=None)[0]
        r = trace - M @ coef
        return float(np.dot(r, r))

    for w in ws:
        err = loss(float(w))
        if err < best_err:
            best_err = err
            best_w = float(w)
    step = float(ws[1] - ws[0])
    res = minimize_scalar(loss, bounds=(max(w_lo, best_w - 2*step), min(w_hi, best_w + 2*step)), method="bounded")
    return float(res.x)


def run_stage99_deterministic(ns: int, C0_inv_L24: np.ndarray, greens_ein_L24: Any) -> dict[str, Any]:
    """Deterministic Stage 99 suite feeding strictly into G0_global (ZERO stochastic Holm claims)."""
    t0 = time.time()
    out: dict[str, Any] = {"namespace_hex": hex(ns)}

    # 1. Disjoint-key Wood S^3 vMF sampler verification
    wood_rows = []
    for idx, kap in enumerate([0.5, 2.0, 8.0, 20.0]):
        k0 = ((ns ^ 0x00007000) | idx) & 0xFFFFFFFF
        k1 = (0xA5A55A5A ^ (idx * 0x13579BDF) ^ ns) & 0xFFFFFFFF
        r = eng.verify_wood_s3_sampler(kap, 400000, k0, k1)
        exact_m1 = float(ive(2, kap) / ive(1, kap))
        r["kappa"] = kap
        r["exact_m1"] = exact_m1
        r["z_err"] = abs(r["mean_t"] - exact_m1) / max(r["se_t"], 1e-15)
        wood_rows.append(r)
    out["wood_s3_sampler"] = wood_rows

    # 2. U_CLR(K) 5-point derivative audit across 139 off-knot points
    K_pts = np.linspace(0.2007, 14.0007, 139)
    out["u_clr_quadrature"] = eng.verify_uclr_table(K_pts)

    # 3. Exhaustive 16^3 3D Brillouin-zone ghost- and doubler-freedom + O(q^4) gauge scaling
    L_bz = 16
    ks_bz = 2.0 * np.pi * np.fft.fftfreq(L_bz)
    min_C, min_S, min_S3 = 1e9, 1e9, 1e9
    for ix in range(L_bz):
        for iy in range(L_bz):
            for iz in range(L_bz):
                if ix == 0 and iy == 0 and iz == 0:
                    continue
                k = np.array([ks_bz[ix], ks_bz[iy], ks_bz[iz]], dtype=np.float64)
                A, B, C, _, _ = eng.build_bloch_matrices(k, beta_vol=eng.BETA_VOL_EINSTEIN, ms2=0.0, c_norm=1.0)
                eC = np.linalg.eigvalsh(C)
                if eC[0] < min_C:
                    min_C = float(eC[0])
                S = A - B @ np.linalg.inv(C) @ B.conj().T
                eS = np.linalg.eigvalsh(S)
                if eS[0] < min_S:
                    min_S = float(eS[0])
                if eS[3] < min_S3:
                    min_S3 = float(eS[3])
    # Continuum O(q^4) gauge suppression vs pinned-vertex A(k) along generic (3,2,1)
    kdir = np.array([3.0, 2.0, 1.0], dtype=np.float64) / math.sqrt(14.0)
    gauge_ratios = {}
    pinned_gauge_ratio_1e4 = 0.0
    for q_val in [0.25, 0.05, 1e-4]:
        k = q_val * kdir
        A, B, C, _, _ = eng.build_bloch_matrices(k, beta_vol=eng.BETA_VOL_EINSTEIN, ms2=0.0, c_norm=1.0)
        S = A - B @ np.linalg.inv(C) @ B.conj().T
        eS = np.sort(np.linalg.eigvalsh(S))
        vp, _, _ = mode_basis_voigt(k)
        l_tt = float(np.real(vp @ S @ vp))
        gauge_ratios[f"q_{q_val}"] = float(eS[2] / l_tt)
        if q_val == 1e-4:
            # Pure longitudinal gauge vector k⊗k
            s2 = math.sqrt(2.0)
            M_L = np.outer(kdir, kdir)
            vgL = np.array([M_L[0, 0], M_L[1, 1], M_L[2, 2], s2*M_L[0, 1], s2*M_L[0, 2], s2*M_L[1, 2]])
            pinned_gauge_ratio_1e4 = float(np.real(vgL @ A @ vgL) / l_tt)
    out["full_bz_16"] = {
        "min_eig_C": min_C,
        "min_eig_S": min_S,
        "min_4th_eig_S": min_S3,
        "gauge_ratio_q025": gauge_ratios["q_0.25"],
        "gauge_ratio_q005": gauge_ratios["q_0.05"],
        "gauge_ratio_q1e4": gauge_ratios["q_0.0001"],
        "shrink_factor_025_to_005": gauge_ratios["q_0.25"] / max(gauge_ratios["q_0.05"], 1e-30),
        "pinned_gauge_ratio_q1e4": pinned_gauge_ratio_1e4,
    }

    # 4. Birefringence architecture separation along (1,1,0) at q = 1e-6 (continuum limit)
    # Reports BOTH directional Rayleigh quotients (v_TT^H S v_TT) AND full diagonalized Schur eigenvalues + overlaps
    q_biref = 1e-6
    k110 = q_biref * np.array([1.0, 1.0, 0.0]) / math.sqrt(2.0)
    vp110, vx110, vt110 = mode_basis_voigt(k110)

    def eval_biref_shell(sm: tuple[float, float, float]) -> dict[str, float]:
        A, B, C, _, _ = eng.build_bloch_matrices(k110, beta_vol=eng.BETA_VOL_EINSTEIN, ms2=0.0, c_norm=1.0, shell_mult=sm)
        S = A - B @ np.linalg.inv(C) @ B.conj().T
        lp_ray = float(np.real(vp110 @ S @ vp110)) / (q_biref ** 2)
        lx_ray = float(np.real(vx110 @ S @ vx110)) / (q_biref ** 2)
        cp_r, cx_r = math.sqrt(lp_ray), math.sqrt(lx_ray)
        ev, vec = np.linalg.eigh(S / (q_biref ** 2))
        ov_p = np.abs(vec.conj().T @ vp110) ** 2
        ov_x = np.abs(vec.conj().T @ vx110) ** 2
        ov_t = np.abs(vec.conj().T @ vt110) ** 2
        ip, ix = int(np.argmax(ov_p)), int(np.argmax(ov_x))
        lp_eig, lx_eig = float(ev[ip]), float(ev[ix])
        cp_e, cx_e = math.sqrt(max(lp_eig, 0.0)), math.sqrt(max(lx_eig, 0.0))
        return {
            "lp": lp_ray,
            "lx": lx_ray,
            "biref_pct": abs(cp_r - cx_r) / (0.5 * (cp_r + cx_r)) * 100.0,
            "eig_lp": lp_eig,
            "eig_lx": lx_eig,
            "eig_biref_pct": abs(cp_e - cx_e) / (0.5 * (cp_e + cx_e)) * 100.0,
            "eig_ov_plus": float(ov_p[ip]),
            "eig_ov_trt_mix": float(ov_t[ip]),
            "eig_ov_cross": float(ov_x[ix]),
        }

    def eval_biref_central_thm7(sm: tuple[float, float, float]) -> dict[str, float]:
        """Exact central-spring Schur directional Rayleigh quotients matching Lean Theorem 7."""
        bonds = eng.lebedev26_directed_bonds()
        A = np.zeros((6, 6), dtype=np.complex128)
        B = np.zeros((6, 3), dtype=np.complex128)
        C = np.zeros((3, 3), dtype=np.complex128)
        for b_idx, (d, r, dhat, voigt, w) in enumerate(bonds):
            e13 = b_idx // 2
            sh = 0 if e13 < 3 else (1 if e13 < 9 else 2)
            kd = float(np.dot(k110, d))
            gf = sm[sh] * 4.0 * (math.sin(0.5 * kd) ** 2) / (r * r)
            vu = (-(np.exp(1j * kd) - 1.0) / r) * dhat
            A += w * gf * np.outer(voigt, voigt)
            B += w * gf * np.outer(voigt, vu)
            C += w * gf * np.outer(vu.conj(), vu)
        S = A - B @ np.linalg.inv(C) @ B.conj().T
        lp = float(np.real(vp110 @ S @ vp110)) / (q_biref ** 2)
        lx = float(np.real(vx110 @ S @ vx110)) / (q_biref ** 2)
        cp, cx = math.sqrt(lp), math.sqrt(lx)
        return {"lp": lp, "lx": lx, "biref_pct": abs(cp - cx) / (0.5 * (cp + cx)) * 100.0}

    biref_leb = eval_biref_shell((1.0, 1.0, 1.0))
    biref_fcc = eval_biref_shell((0.0, 35.0 / 16.0, 0.0))
    biref_scfcc = eval_biref_shell((7.0 / 10.0, 7.0 / 4.0, 0.0))
    biref_unnorm = eval_biref_shell((3.0, 12.0, 27.0))
    Km_ref = (2.0/7.0)*K_INIT3_REF[0] + (16.0/35.0)*K_INIT3_REF[1] + (9.0/35.0)*K_INIT3_REF[2]
    sm_raw = (K_INIT3_REF[0]/Km_ref, K_INIT3_REF[1]/Km_ref, K_INIT3_REF[2]/Km_ref)
    biref_raw_live = eval_biref_shell(sm_raw)
    biref_raw_central = eval_biref_central_thm7(sm_raw)
    lean_raw = lean_thm7_biref_110(K_INIT3_REF)
    out["birefringence_separation"] = {
        "lebedev26": biref_leb,
        "single_fcc": biref_fcc,
        "dual_sc_fcc": biref_scfcc,
        "unnorm_cb14": biref_unnorm,
        "raw_living_Keq3": biref_raw_live,
        "raw_living_central": biref_raw_central,
        "lean_thm7_raw_live_err": max(
            abs(biref_raw_central["lp"] - lean_raw["S_plus"]),
            abs(biref_raw_central["lx"] - lean_raw["S_cross"]),
        ),
    }

    # 5. 6-direction finite-size dispersion (BOTH fixed-q = 2*pi/L AND commensurate integer modes) L=24 -> L=32
    dirs6 = [(1, 0, 0), (1, 1, 0), (1, 1, 1), (2, 1, 0), (2, 1, 1), (3, 2, 1)]
    disp_L = {}
    for L_test in [24, 32]:
        q_val = 2.0 * math.pi / L_test
        speeds, birefs, rows = [], [], []
        c_speeds, c_birefs, c_rows = [], [], []
        for dt_vec in dirs6:
            k = q_val * np.array(dt_vec, dtype=np.float64) / np.linalg.norm(dt_vec)
            A, B, C, _, _ = eng.build_bloch_matrices(k, beta_vol=eng.BETA_VOL_EINSTEIN, ms2=0.0, c_norm=eng.C_NORM_EXACT)
            S = A - B @ np.linalg.inv(C) @ B.conj().T
            vp, vx, _ = mode_basis_voigt(k)
            cp = math.sqrt(float(np.real(vp @ S @ vp))) / q_val
            cx = math.sqrt(float(np.real(vx @ S @ vx))) / q_val
            br = abs(cp - cx) / (0.5 * (cp + cx)) * 100.0
            speeds.extend([cp, cx]); birefs.append(br)
            rows.append({"dir": list(dt_vec), "c_plus": cp, "c_cross": cx, "biref_pct": br})

            kc = (2.0 * math.pi / L_test) * np.array(dt_vec, dtype=np.float64)
            qc = float(np.linalg.norm(kc))
            Ac, Bc, Cc, _, _ = eng.build_bloch_matrices(kc, beta_vol=eng.BETA_VOL_EINSTEIN, ms2=0.0, c_norm=eng.C_NORM_EXACT)
            Sc = Ac - Bc @ np.linalg.inv(Cc) @ Bc.conj().T
            cp_c = math.sqrt(float(np.real(vp @ Sc @ vp))) / qc
            cx_c = math.sqrt(float(np.real(vx @ Sc @ vx))) / qc
            br_c = abs(cp_c - cx_c) / (0.5 * (cp_c + cx_c)) * 100.0
            c_speeds.extend([cp_c, cx_c]); c_birefs.append(br_c)
            c_rows.append({"n_vec": list(dt_vec), "q": qc, "c_plus": cp_c, "c_cross": cx_c, "biref_pct": br_c})

        aniso = (max(speeds) - min(speeds)) / float(np.mean(speeds)) * 100.0
        c_aniso = (max(c_speeds) - min(c_speeds)) / float(np.mean(c_speeds)) * 100.0
        disp_L[f"L{L_test}"] = {
            "aniso_pct": aniso,
            "max_biref_pct": max(birefs),
            "dirs": rows,
            "comm_aniso_pct": c_aniso,
            "comm_max_biref_pct": max(c_birefs),
            "comm_dirs": c_rows,
        }

    # Flat-space L=24 real-time PCG wavepacket null + diagnostic-only Fourier mode content
    ones24 = np.ones((L_BOX, L_BOX, L_BOX), dtype=np.float64)
    hp, vp_i, cph = make_beam_init(L_BOX, "plus", BEAM_X0, BEAM_B_CORE, BEAM_K0, BEAM_SX, BEAM_ST_CORE)
    hx, vx_i, _ = make_beam_init(L_BOX, "cross", BEAM_X0, BEAM_B_CORE, BEAM_K0, BEAM_SX, BEAM_ST_CORE)
    hp_f0, vp_f0, _ = make_beam_init(L_BOX, "plus", BEAM_X0, BEAM_B_FAR, BEAM_K0, BEAM_SX, BEAM_ST_FAR)
    hx_f0, vx_f0, _ = make_beam_init(L_BOX, "cross", BEAM_X0, BEAM_B_FAR, BEAM_K0, BEAM_SX, BEAM_ST_FAR)
    flat_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, None, ones24, 1, C0_inv_L24, hp, vp_i, BEAM_DT, BEAM_NSTEPS, return_final_state=True
    )
    flat_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, None, ones24, 1, C0_inv_L24, hx, vx_i, BEAM_DT, BEAM_NSTEPS, return_final_state=True
    )
    flat_p_mode = fourier_mode_diagnostics(L_BOX, flat_p.pop("h_final"), flat_p.pop("pi_final"), flat_p["E0"])
    flat_x_mode = fourier_mode_diagnostics(L_BOX, flat_x.pop("h_final"), flat_x.pop("pi_final"), flat_x["E0"])
    beam_init_modes = {
        "core_plus": fourier_mode_diagnostics(L_BOX, hp, vp_i),
        "core_cross": fourier_mode_diagnostics(L_BOX, hx, vx_i),
        "far_plus": fourier_mode_diagnostics(L_BOX, hp_f0, vp_f0),
        "far_cross": fourier_mode_diagnostics(L_BOX, hx_f0, vx_f0),
    }

    # C99 vs pure-Python force cross-check on inhomogeneous random 8^3 field (disjoint seed 0xCB14B777)
    rng_chk = np.random.default_rng(0xCB14B777)
    L_c = 8
    h_c = rng_chk.normal(size=(6, L_c, L_c, L_c))
    u_c = rng_chk.normal(size=(3, L_c, L_c, L_c))
    se_c = 1.0 + 0.25 * rng_chk.uniform(-1.0, 1.0, size=(13 * L_c**3,))
    gh_c99, gu_c99, V_c99 = eng.eval_grad_hu_micro(L_c, h_c, u_c, se_c, eng.BETA_VOL_EINSTEIN, 0.15, eng.C_NORM_EXACT)
    gh_py, gu_py, V_py = python_grad_hu_micro_reference(L_c, h_c, u_c, se_c, eng.BETA_VOL_EINSTEIN, 0.15, eng.C_NORM_EXACT)
    out["six_dir_dispersion_and_crosscheck"] = {
        "L24": disp_L["L24"],
        "L32": disp_L["L32"],
        "c_ph_beam": cph,
        "beam_init_modes": beam_init_modes,
        "flat_wave_plus": flat_p,
        "flat_wave_cross": flat_x,
        "flat_wave_plus_final_modes": flat_p_mode,
        "flat_wave_cross_final_modes": flat_x_mode,
        "c99_vs_py_gh_rel": float(np.max(np.abs(gh_c99 - gh_py)) / max(np.max(np.abs(gh_py)), 1e-30)),
        "c99_vs_py_gu_rel": float(np.max(np.abs(gu_c99 - gu_py)) / max(np.max(np.abs(gu_py)), 1e-30)),
        "c99_vs_py_V_rel": abs(V_c99 - V_py) / max(abs(V_py), 1e-30),
    }

    # 6. Real-time 3D ETD-linear Maxwell viscoelastic shear fluidization + exact expm & dt/2 convergence
    C0_inv_ms = eng.precompute_C0_inv_flat(L_BOX, beta_vol=eng.BETA_VOL_EINSTEIN, ms2=MS2_MAXWELL_DYN, c_norm=eng.C_NORM_EXACT)
    X24, Y24, _, R24 = grid_coords(L_BOX)
    ang110 = (2.0 * math.pi / L_BOX) * (X24 + Y24)
    cs = np.cos(ang110)
    h_sw = np.zeros((6, L_BOX, L_BOX, L_BOX), dtype=np.float64)
    v_sw = np.zeros((6, L_BOX, L_BOX, L_BOX), dtype=np.float64)
    inv_2s2 = 1.0 / (2.0 * math.sqrt(2.0))
    h_sw[0] = -cs * inv_2s2
    h_sw[1] = -cs * inv_2s2
    h_sw[2] = cs / math.sqrt(2.0)
    h_sw[3] = 0.5 * cs
    k110_24 = np.array([2.0*math.pi/L_BOX, 2.0*math.pi/L_BOX, 0.0])
    A0, B0, C0m, _, _ = eng.build_bloch_matrices(k110_24, eng.BETA_VOL_EINSTEIN, 0.0, eng.C_NORM_EXACT)
    S0 = A0 - B0 @ np.linalg.inv(C0m) @ B0.conj().T
    vp24, _, _ = mode_basis_voigt(k110_24)
    w0_sq = float(np.real(vp24 @ S0 @ vp24))
    w0_exact = math.sqrt(w0_sq)
    As, Bs, Cs, _, _ = eng.build_bloch_matrices(k110_24, eng.BETA_VOL_EINSTEIN, MS2_MAXWELL_DYN, eng.C_NORM_EXACT)
    Ss = As - Bs @ np.linalg.inv(Cs) @ Bs.conj().T
    w_sol_sq = float(np.real(vp24 @ Ss @ vp24))
    ws_exact = math.sqrt(w_sol_sq)
    ws_sq = w_sol_sq - w0_sq

    def exact_semidiscrete_maxwell_sw(
        ms2_v: float, gf_v: float, dt_v: float, n_st: int, relx_v: int, wlo_v: float, whi_v: float
    ) -> tuple[float, float]:
        wsq = ws_sq if ms2_v > 0.0 else 0.0
        M = np.array([[0.0, 1.0, 0.0], [-(w0_sq + wsq), 0.0, wsq], [gf_v, 0.0, -gf_v]], dtype=np.float64)
        y = np.array([1.0, 0.0, 1.0 if (relx_v and ms2_v > 0.0) else 0.0], dtype=np.float64)
        E0_ref = 0.5 * (w0_sq * y[0] ** 2 + wsq * (y[0] - y[2]) ** 2)
        Mstep = expm(M * dt_v)
        tr = np.zeros(n_st, dtype=np.float64)
        for st_i in range(n_st):
            y = Mstep @ y
            tr[st_i] = y[0]
        E1_ref = 0.5 * (y[1] ** 2 + w0_sq * y[0] ** 2 + wsq * (y[0] - y[2]) ** 2)
        w_ref = fit_cosine_frequency(tr, dt_v, wlo_v, whi_v)
        return w_ref, E1_ref / max(E0_ref, 1e-30)

    maxwell_res: dict[str, Any] = {
        "w0_exact": w0_exact,
        "w_solid_exact": ws_exact,
        "dt_base": MAXWELL_DT,
        "T_sw": MAXWELL_DT * MAXWELL_SW_STEPS,
        "T_wp": MAXWELL_DT * MAXWELL_WP_STEPS,
    }
    for key, ms2, gf, relx, wlo, whi in [
        ("fluidized", 0.0, 0.0, 0, 0.20, 0.60),
        ("solid", MS2_MAXWELL_DYN, 0.0, 0, 1.00, 1.80),
        ("damped", MS2_MAXWELL_DYN, 2.0, 0, 0.20, 1.80),
        ("maxwell_mid", MS2_MAXWELL_DYN, 100.0, 1, 0.20, 0.60),
        ("maxwell_fast", MS2_MAXWELL_DYN, 800.0, 1, 0.20, 0.60),
        ("maxwell_fast_unrelaxed", MS2_MAXWELL_DYN, 800.0, 0, 0.20, 0.60),
    ]:
        cb = C0_inv_ms if ms2 > 0.0 else C0_inv_L24
        if ms2 > 0.0 and gf > 0.0:
            p1 = eng.phi1_etd_py(gf * MAXWELL_DT)
            ce = eng.precompute_C0_inv_flat(L_BOX, eng.BETA_VOL_EINSTEIN, ms2 * p1, eng.C_NORM_EXACT)
        else:
            ce = cb
        ht, _, d6_sw = eng.run_maxwell_fluidization_3d(
            L_BOX, C0_inv_L24, cb, ce, ms2, gf, h_sw, v_sw, MAXWELL_DT, MAXWELL_SW_STEPS, init_eps0_relaxed=relx
        )
        _, _, d6_wp = eng.run_maxwell_fluidization_3d(
            L_BOX, C0_inv_L24, cb, ce, ms2, gf, hp, vp_i, MAXWELL_DT, MAXWELL_WP_STEPS, init_eps0_relaxed=relx
        )
        w_fit = fit_cosine_frequency(ht, MAXWELL_DT, wlo, whi)
        w_expm, E_expm = exact_semidiscrete_maxwell_sw(ms2, gf, MAXWELL_DT, MAXWELL_SW_STEPS, relx, wlo, whi)
        E_rat = d6_sw["E_end"] / max(d6_sw["E_init"], 1e-30)
        maxwell_res[key] = {
            "ms2": ms2,
            "gamma_f": gf,
            "init_eps0_relaxed": relx,
            "w_sw": w_fit,
            "w_sw_expm": w_expm,
            "w_sw_expm_rel_err": abs(w_fit - w_expm) / max(w_expm, 1e-30),
            "E_ratio_sw": E_rat,
            "E_ratio_expm": E_expm,
            "E_ratio_expm_abs_err": abs(E_rat - E_expm),
            "wp_dx": d6_wp["dx_travel"],
            "max_step_dE_sw": d6_sw["max_step_dE"],
            "max_pcg_res": max(d6_sw["max_pcg_rel_res"], d6_wp["max_pcg_rel_res"]),
        }

    dt_half = 0.5 * MAXWELL_DT
    ce_mid_h = eng.precompute_C0_inv_flat(
        L_BOX, eng.BETA_VOL_EINSTEIN, MS2_MAXWELL_DYN * eng.phi1_etd_py(100.0 * dt_half), eng.C_NORM_EXACT
    )
    ht_mh, _, d6_mh = eng.run_maxwell_fluidization_3d(
        L_BOX, C0_inv_L24, C0_inv_ms, ce_mid_h, MS2_MAXWELL_DYN, 100.0, h_sw, v_sw,
        dt_half, 2 * MAXWELL_SW_STEPS, init_eps0_relaxed=1
    )
    w_mh = fit_cosine_frequency(ht_mh, dt_half, 0.20, 0.60)
    E_mh = d6_mh["E_end"] / max(d6_mh["E_init"], 1e-30)
    ce_fast_h = eng.precompute_C0_inv_flat(
        L_BOX, eng.BETA_VOL_EINSTEIN, MS2_MAXWELL_DYN * eng.phi1_etd_py(800.0 * dt_half), eng.C_NORM_EXACT
    )
    _, _, d6_fh = eng.run_maxwell_fluidization_3d(
        L_BOX, C0_inv_L24, C0_inv_ms, ce_fast_h, MS2_MAXWELL_DYN, 800.0, hp, vp_i,
        dt_half, 2 * MAXWELL_WP_STEPS, init_eps0_relaxed=1
    )
    maxwell_res["dt_refinement"] = {
        "dt_half": dt_half,
        "mid_w_sw_rel_diff": abs(w_mh - maxwell_res["maxwell_mid"]["w_sw"]) / max(w_mh, 1e-30),
        "mid_E_ratio_abs_diff": abs(E_mh - maxwell_res["maxwell_mid"]["E_ratio_sw"]),
        "fast_wp_dx_rel_diff": abs(d6_fh["dx_travel"] - maxwell_res["maxwell_fast"]["wp_dx"]) / max(abs(d6_fh["dx_travel"]), 1e-30),
    }
    out["maxwell_3d_fluidization"] = maxwell_res

    # 7. Exact 3D L=24 microscopic 10-field (h, u, Phi) benchmark + real-space C99 residual + L=32 convergence
    rho_g = np.exp(-0.5 * (R24 / 1.5) ** 2)
    rho_g /= float(np.sum(rho_g))
    rho_zm = rho_g - float(np.mean(rho_g))
    h_ein, u_ein, Phi_ein, Psi_ein = eng.solve_10field_from_greens(rho_g, greens_ein_L24)
    res_10f = eng.eval_10field_residual(L_BOX, h_ein, u_ein, Phi_ein, rho_zm, eng.BETA_VOL_EINSTEIN, 0.0, eng.KAPPA_PHI_EXACT)

    greens_cau_L24 = eng.precompute_10field_greens(L_BOX, eng.BETA_VOL_CAUCHY, 0.0, eng.KAPPA_PHI_EXACT)
    greens_sol_L24 = eng.precompute_10field_greens(L_BOX, eng.BETA_VOL_EINSTEIN, MS2_SOLID_STATIC, eng.KAPPA_PHI_EXACT)
    _, _, Phi_cau, Psi_cau = eng.solve_10field_from_greens(rho_g, greens_cau_L24)
    _, _, Phi_sol, Psi_sol = eng.solve_10field_from_greens(rho_g, greens_sol_L24)

    def summarize_10f(Ph: np.ndarray, Ps: np.ndarray, R_arr: np.ndarray, r_hi: float) -> dict[str, float]:
        Ph_s = Ph - Ph[0, 0, 0]
        Ps_s = Ps - Ps[0, 0, 0]
        fp = fit_1overr_3d(Ph_s, R_arr, 3.0, r_hi)
        fs = fit_1overr_3d(Ps_s, R_arr, 3.0, r_hi)
        return {
            "phi_r2": fp["r2"], "phi_slope": fp["slope"],
            "psi_r2": fs["r2"], "psi_slope": fs["slope"],
            "gamma_slope": fs["slope"] / max(abs(fp["slope"]), 1e-30),
        }

    # Also L=32 continuum slope convergence check (target continuum slope = (105/16)/(4*pi) = 0.522227)
    target_slope = (105.0 / 16.0) / (4.0 * math.pi)
    _, _, _, R32 = grid_coords(32)
    rho32 = np.exp(-0.5 * (R32 / 1.5) ** 2)
    rho32 /= float(np.sum(rho32))
    greens_ein_L32 = eng.precompute_10field_greens(32, eng.BETA_VOL_EINSTEIN, 0.0, eng.KAPPA_PHI_EXACT)
    _, _, Phi32, Psi32 = eng.solve_10field_from_greens(rho32, greens_ein_L32)
    s24_ein = summarize_10f(Phi_ein, Psi_ein, R24, 9.0)
    s32_ein = summarize_10f(Phi32, Psi32, R32, 12.0)
    out["intrinsic_10field_benchmark"] = {
        "realspace_residual": res_10f,
        "einstein_L24": s24_ein,
        "einstein_L32": s32_ein,
        "target_continuum_slope": target_slope,
        "slope_err_L24": abs(s24_ein["phi_slope"] - target_slope) / target_slope,
        "slope_err_L32": abs(s32_ein["phi_slope"] - target_slope) / target_slope,
        "cauchy_L24": summarize_10f(Phi_cau, Psi_cau, R24, 9.0),
        "solid_L24": summarize_10f(Phi_sol, Psi_sol, R24, 9.0),
    }

    # 8. Analytic inhomogeneous PCG Schur lensing & weak-field Einstein doubling (+0.05 & -0.15)
    #    with diagnostic-only Fourier TT / breathing / gauge decomposition at exit
    s_anti = 1.0 + 0.05 * np.exp(-(R24 ** 2) / (2.0 * R_COOL_ANTI ** 2))
    se_anti = eng.site_to_edge_stiffness(L_BOX, s_anti)
    ap_liv = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_anti, s_anti, 1, C0_inv_L24, hp, vp_i, BEAM_DT, BEAM_NSTEPS, return_final_state=True
    )
    ap_frz = eng.run_intrinsic_bond_spring_wave(L_BOX, se_anti, s_anti, 0, C0_inv_L24, hp, vp_i, BEAM_DT, BEAM_NSTEPS)
    ax_liv = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_anti, s_anti, 1, C0_inv_L24, hx, vx_i, BEAM_DT, BEAM_NSTEPS, return_final_state=True
    )
    ax_frz = eng.run_intrinsic_bond_spring_wave(L_BOX, se_anti, s_anti, 0, C0_inv_L24, hx, vx_i, BEAM_DT, BEAM_NSTEPS)

    s_warm = 1.0 - 0.15 * np.exp(-(R24 ** 2) / (2.0 * R_COOL_ANTI ** 2))
    se_warm = eng.site_to_edge_stiffness(L_BOX, s_warm)
    wp_liv = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_warm, s_warm, 1, C0_inv_L24, hp, vp_i, BEAM_DT, BEAM_NSTEPS, return_final_state=True
    )
    wx_liv = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_warm, s_warm, 1, C0_inv_L24, hx, vx_i, BEAM_DT, BEAM_NSTEPS, return_final_state=True
    )
    ap_mode = fourier_mode_diagnostics(L_BOX, ap_liv.pop("h_final"), ap_liv.pop("pi_final"), ap_liv["E0"])
    ax_mode = fourier_mode_diagnostics(L_BOX, ax_liv.pop("h_final"), ax_liv.pop("pi_final"), ax_liv["E0"])
    wp_mode = fourier_mode_diagnostics(L_BOX, wp_liv.pop("h_final"), wp_liv.pop("pi_final"), wp_liv["E0"])
    wx_mode = fourier_mode_diagnostics(L_BOX, wx_liv.pop("h_final"), wx_liv.pop("pi_final"), wx_liv["E0"])
    ap_init_m = fourier_mode_diagnostics(L_BOX, hp, vp_i / s_anti[None, ...], ap_liv["E0"])
    ax_init_m = fourier_mode_diagnostics(L_BOX, hx, vx_i / s_anti[None, ...], ax_liv["E0"])
    wp_init_m = fourier_mode_diagnostics(L_BOX, hp, vp_i / s_warm[None, ...], wp_liv["E0"])
    wx_init_m = fourier_mode_diagnostics(L_BOX, hx, vx_i / s_warm[None, ...], wx_liv["E0"])
    ap_mode["D_Py_TT_share"] = (ap_mode["Py_TT_over_E0"] - ap_init_m["Py_TT_over_E0"]) / ap_liv["D_def"]
    ax_mode["D_Py_TT_share"] = (ax_mode["Py_TT_over_E0"] - ax_init_m["Py_TT_over_E0"]) / ax_liv["D_def"]
    wp_mode["D_Py_TT_share"] = (wp_mode["Py_TT_over_E0"] - wp_init_m["Py_TT_over_E0"]) / wp_liv["D_def"]
    wx_mode["D_Py_TT_share"] = (wx_mode["Py_TT_over_E0"] - wx_init_m["Py_TT_over_E0"]) / wx_liv["D_def"]
    out["inhomogeneous_pcg_lensing"] = {
        "anti_005_plus_Zs": ap_liv,
        "anti_005_plus_Z1": ap_frz,
        "anti_005_cross_Zs": ax_liv,
        "anti_005_cross_Z1": ax_frz,
        "doubling_plus": ap_liv["D_def"] / ap_frz["D_def"],
        "doubling_cross": ax_liv["D_def"] / ax_frz["D_def"],
        "warm_015_plus_Zs": wp_liv,
        "warm_015_cross_Zs": wx_liv,
        "anti_005_plus_final_modes": ap_mode,
        "anti_005_cross_final_modes": ax_mode,
        "warm_015_plus_final_modes": wp_mode,
        "warm_015_cross_final_modes": wx_mode,
    }

    # 9. Canonical L=24 full-energy (E0+E2+E4) B=-1 Skyrmion
    e_sky, sky_diag = eng.relax_skyrmion(L_BOX, SKY_E4, SKY_M2, SKY_R0, SKY_RELAX_STEPS, SKY_RELAX_DT)
    out["skyrmion_canon"] = sky_diag
    out["elapsed_sec"] = time.time() - t0
    return out, e_sky


def build_thermal_profiles(e_sky: np.ndarray) -> dict[str, np.ndarray]:
    _, _, _, R = grid_coords(L_BOX)
    beta_zero = np.full((L_BOX, L_BOX, L_BOX), BETA_AMB, dtype=np.float64)
    # Strictly compact-support C^1 warm core (identically 0 for r >= 2.5)
    u = np.clip(R / R_WARM_CORE, 0.0, 1.0)
    w_warm = np.where(R < R_WARM_CORE, (1.0 - u * u) ** 2, 0.0)
    beta_warm = BETA_AMB - AMP_WARM_CORE * w_warm
    # Active cooling anti-bowl
    beta_cool = BETA_AMB + AMP_COOL_ANTI * np.exp(-(R * R) / (2.0 * R_COOL_ANTI ** 2))
    # Full-energy B=-1 Skyrmion thermal bowl (normalized e_sky sums to 1)
    e_norm = e_sky / float(np.sum(e_sky))
    beta_sky = BETA_AMB - G_SKY * e_norm
    return {
        "zero": beta_zero,
        "warm_core": beta_warm,
        "cool_anti": beta_cool,
        "sky_core": beta_sky,
    }


def _worker_run_block(args_tuple: tuple[Any, ...]) -> dict[str, Any]:
    (
        blk_id, ns, profiles, C0_inv_L24,
        greens_ein, greens_cau, greens_sol,
        beams_init, flat_dx_ref,
    ) = args_tuple
    t0 = time.time()
    _, _, _, R = grid_coords(L_BOX)
    k0, k1 = eng.philox_key_cb14b(ns, 1, blk_id)

    baths: dict[str, dict[str, Any]] = {}
    for arm_name, beta_arr in profiles.items():
        baths[arm_name] = {}
        for mode_name, frz in [("live", 0), ("frz", 1)]:
            se, ss, ulat, diag = eng.run_lebedev26_living_bath(
                L_BOX, beta_arr, K_INIT3_REF, ETA_DT, N_THERM, N_PROD, frz, k0, k1
            )
            baths[arm_name][mode_name] = {"s_edge": se, "s_site": ss, "u_lat": ulat, "diag": diag}

    # --- Pillar 1: Living equilibrium, shell order, Lean Thm 7 raw birefringence, live-zero wave ---
    d_z_live = baths["zero"]["live"]["diag"]
    k_sh = d_z_live["K_sh"]
    c_sh = d_z_live["c_sh"]
    clr_err = max(abs(c_sh[i] - F26_py(k_sh[i])) for i in range(3))
    raw_biref = lean_thm7_biref_110(k_sh)
    # Shell-normalized vacuum speed calibration: under reciprocal inertia Z^-1 = s, c_live(s) = s (Lean Thm 8)
    s_mean_vac = float(np.mean(baths["zero"]["live"]["s_site"]))
    c_vac_cal = s_mean_vac

    hp_c, vp_c, hx_c, vx_c, hp_f, vp_f, hx_f, vx_f = beams_init
    # Core b=3.0 wavepackets on zero (live & frz)
    w_z_live_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["zero"]["live"]["s_edge"], baths["zero"]["live"]["s_site"], 1,
        C0_inv_L24, hp_c, vp_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    w_z_live_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["zero"]["live"]["s_edge"], baths["zero"]["live"]["s_site"], 1,
        C0_inv_L24, hx_c, vx_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    w_z_frz_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["zero"]["frz"]["s_edge"], baths["zero"]["frz"]["s_site"], 1,
        C0_inv_L24, hp_c, vp_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    w_z_frz_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["zero"]["frz"]["s_edge"], baths["zero"]["frz"]["s_site"], 1,
        C0_inv_L24, hx_c, vx_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    # Also Z_inv=1 on zero live for clean cool_anti Z=1 CRN baseline
    w_z_live_p_z1 = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["zero"]["live"]["s_edge"], baths["zero"]["live"]["s_site"], 0,
        C0_inv_L24, hp_c, vp_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    w_z_live_x_z1 = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["zero"]["live"]["s_edge"], baths["zero"]["live"]["s_site"], 0,
        C0_inv_L24, hx_c, vx_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )

    p1 = {
        "K_sh": k_sh,
        "c_sh": c_sh,
        "clr_max_err": float(clr_err),
        "raw_shell_biref_pct": raw_biref["biref_pct"],
        "s_mean_vac": s_mean_vac,
        "c_vac_cal": c_vac_cal,
        "zero_wave_plus": w_z_live_p,
        "zero_wave_cross": w_z_live_x,
        "zero_dx_shift_plus": abs(w_z_live_p["dx_travel"] - flat_dx_ref[0]) / max(abs(flat_dx_ref[0]), 1e-12),
        "zero_dx_shift_cross": abs(w_z_live_x["dx_travel"] - flat_dx_ref[1]) / max(abs(flat_dx_ref[1]), 1e-12),
    }

    # --- Pillar 2: Nonlocal Yukawa screening vs. intrinsic microscopic 10-field 1/r & PPN-gamma ---
    ds_warm_live = baths["warm_core"]["live"]["s_site"] - baths["zero"]["live"]["s_site"]
    ds_warm_frz = baths["warm_core"]["frz"]["s_site"] - baths["zero"]["frz"]["s_site"]
    du_warm_live = baths["warm_core"]["live"]["u_lat"] - baths["zero"]["live"]["u_lat"]
    du_warm_frz = baths["warm_core"]["frz"]["u_lat"] - baths["zero"]["frz"]["u_lat"]
    du_sky_live = baths["sky_core"]["live"]["u_lat"] - baths["zero"]["live"]["u_lat"]
    du_sky_frz = baths["sky_core"]["frz"]["u_lat"] - baths["zero"]["frz"]["u_lat"]

    yuk_fit = fit_yukawa_exterior(ds_warm_live, R, 3, 6)
    ds_w_live_0 = float(ds_warm_live[L_BOX // 2, L_BOX // 2, L_BOX // 2])
    ds_w_frz_0 = float(ds_warm_frz[L_BOX // 2, L_BOX // 2, L_BOX // 2])
    ds_w_live_7 = radial_shell_mean(ds_warm_live, R, 7)

    # Solve exact microscopic 10-field (h, u, Phi) equilibrium directly from living excess energy!
    _, _, Phi_wl_ein, Psi_wl_ein = eng.solve_10field_from_greens(du_warm_live, greens_ein)
    _, _, Phi_wf_ein, Psi_wf_ein = eng.solve_10field_from_greens(du_warm_frz, greens_ein)
    _, _, Phi_wl_cau, Psi_wl_cau = eng.solve_10field_from_greens(du_warm_live, greens_cau)
    _, _, Phi_wl_sol, Psi_wl_sol = eng.solve_10field_from_greens(du_warm_live, greens_sol)
    _, _, Phi_sl_ein, Psi_sl_ein = eng.solve_10field_from_greens(du_sky_live, greens_ein)
    _, _, Phi_sf_ein, Psi_sf_ein = eng.solve_10field_from_greens(du_sky_frz, greens_ein)

    def shift_corner(arr: np.ndarray) -> np.ndarray:
        return arr - float(arr[0, 0, 0])

    Phi_wl_s, Psi_wl_s = shift_corner(Phi_wl_ein), shift_corner(Psi_wl_ein)
    Phi_wf_s, Psi_wf_s = shift_corner(Phi_wf_ein), shift_corner(Psi_wf_ein)
    Phi_wc_s, Psi_wc_s = shift_corner(Phi_wl_cau), shift_corner(Psi_wl_cau)
    Phi_ws_s, Psi_ws_s = shift_corner(Phi_wl_sol), shift_corner(Psi_wl_sol)
    Phi_sl_s = shift_corner(Phi_sl_ein)
    Phi_sf_s = shift_corner(Phi_sf_ein)

    f_phi_ein = fit_1overr_3d(Phi_wl_s, R, 3.0, 9.0)
    f_psi_ein = fit_1overr_3d(Psi_wl_s, R, 3.0, 9.0)
    f_phi_cau = fit_1overr_3d(Phi_wc_s, R, 3.0, 9.0)
    f_psi_cau = fit_1overr_3d(Psi_wc_s, R, 3.0, 9.0)
    f_phi_sol = fit_1overr_3d(Phi_ws_s, R, 3.0, 9.0)
    f_psi_sol = fit_1overr_3d(Psi_ws_s, R, 3.0, 9.0)

    phi_wl_0 = float(Phi_wl_s[L_BOX // 2, L_BOX // 2, L_BOX // 2])
    phi_wl_7 = radial_shell_mean(Phi_wl_s, R, 7)
    phi_wf_7 = radial_shell_mean(Phi_wf_s, R, 7)
    phi_sl_7 = radial_shell_mean(Phi_sl_s, R, 7)
    phi_sf_7 = radial_shell_mean(Phi_sf_s, R, 7)
    yuk_persist_7 = abs(ds_w_live_7) / max(abs(ds_w_live_0), 1e-12)
    em_persist_7 = abs(phi_wl_7) / max(abs(phi_wl_0), 1e-12)

    p2 = {
        "dU_warm_live": float(np.sum(du_warm_live)),
        "dU_warm_frz": float(np.sum(du_warm_frz)),
        "warm_halo_energy_frac_r_ge_2p5": float(np.sum(du_warm_live[R >= R_WARM_CORE])) / max(float(np.sum(du_warm_live)), 1e-12),
        "dU_sky_live": float(np.sum(du_sky_live)),
        "dU_sky_frz": float(np.sum(du_sky_frz)),
        "ds_warm_live_0": ds_w_live_0,
        "ds_warm_frz_0": ds_w_frz_0,
        "ds_warm_live_7": ds_w_live_7,
        "yukawa_mK": yuk_fit["m_K"],
        "yukawa_r2": yuk_fit["r2"],
        "yuk_persist_7": yuk_persist_7,
        "em_persist_7": em_persist_7,
        "reach_ratio_7": em_persist_7 / max(yuk_persist_7, 1e-12),
        "phi_ein_r2": f_phi_ein["r2"],
        "psi_ein_r2": f_psi_ein["r2"],
        "gamma_ein": f_psi_ein["slope"] / max(abs(f_phi_ein["slope"]), 1e-30),
        "gamma_cau": f_psi_cau["slope"] / max(abs(f_phi_cau["slope"]), 1e-30),
        "gamma_sol": f_psi_sol["slope"] / max(abs(f_phi_sol["slope"]), 1e-30),
        "phi_warm_live_7": phi_wl_7,
        "phi_warm_frz_7": phi_wf_7,
        "phi_sky_live_7": phi_sl_7,
        "phi_sky_frz_7": phi_sf_7,
    }

    # --- Pillar 3: Real-time 3D inhomogeneous PCG bond-spring spin-2 wavepacket lensing ---
    all_waves = [w_z_live_p, w_z_live_x, w_z_frz_p, w_z_frz_x, w_z_live_p_z1, w_z_live_x_z1]

    def run_pair_core(
        arm: str, mode: str, liv_in: int, capture_modes: bool = False
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        rp = eng.run_intrinsic_bond_spring_wave(
            L_BOX, baths[arm][mode]["s_edge"], baths[arm][mode]["s_site"], liv_in,
            C0_inv_L24, hp_c, vp_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT,
            return_final_state=capture_modes,
        )
        rx = eng.run_intrinsic_bond_spring_wave(
            L_BOX, baths[arm][mode]["s_edge"], baths[arm][mode]["s_site"], liv_in,
            C0_inv_L24, hx_c, vx_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT,
            return_final_state=capture_modes,
        )
        all_waves.extend([rp, rx])
        return rp, rx

    ca_live_p, ca_live_x = run_pair_core("cool_anti", "live", 1, capture_modes=True)
    ca_live_p_mode = fourier_mode_diagnostics(L_BOX, ca_live_p.pop("h_final"), ca_live_p.pop("pi_final"), ca_live_p["E0"])
    ca_live_x_mode = fourier_mode_diagnostics(L_BOX, ca_live_x.pop("h_final"), ca_live_x.pop("pi_final"), ca_live_x["E0"])
    ca_live_p_z1, ca_live_x_z1 = run_pair_core("cool_anti", "live", 0)
    ca_frz_p, ca_frz_x = run_pair_core("cool_anti", "frz", 1)
    wc_live_p, wc_live_x = run_pair_core("warm_core", "live", 1)
    wc_frz_p, wc_frz_x = run_pair_core("warm_core", "frz", 1)
    sk_live_p, sk_live_x = run_pair_core("sky_core", "live", 1)
    sk_frz_p, sk_frz_x = run_pair_core("sky_core", "frz", 1)

    # Far-field b=7.5: raw Yukawa living bond stiffness vs. intrinsic 10-field emergent 1/r metric
    zf_live_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["zero"]["live"]["s_edge"], baths["zero"]["live"]["s_site"], 1,
        C0_inv_L24, hp_f, vp_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    zf_live_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["zero"]["live"]["s_edge"], baths["zero"]["live"]["s_site"], 1,
        C0_inv_L24, hx_f, vx_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    yf_live_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["warm_core"]["live"]["s_edge"], baths["warm_core"]["live"]["s_site"], 1,
        C0_inv_L24, hp_f, vp_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    yf_live_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, baths["warm_core"]["live"]["s_edge"], baths["warm_core"]["live"]["s_site"], 1,
        C0_inv_L24, hx_f, vx_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    all_waves.extend([zf_live_p, zf_live_x, yf_live_p, yf_live_x])

    # Emergent 1/r optical metric s_em = exp(-G_EM_FAR * (Phi_s + Psi_s)) (live and frz)
    s_em_live = np.exp(-G_EM_FAR * (Phi_wl_s + Psi_wl_s))
    se_em_live = eng.site_to_edge_stiffness(L_BOX, s_em_live)
    s_em_frz = np.exp(-G_EM_FAR * (Phi_wf_s + Psi_wf_s))
    se_em_frz = eng.site_to_edge_stiffness(L_BOX, s_em_frz)
    em_core_depth = float(1.0 - s_em_live[L_BOX // 2, L_BOX // 2, L_BOX // 2])

    # Core b=3.0 pass on s_em_live for amplitude-free (G_EM-invariant) falloff ratio R_em = D(7.5)/D(3.0)
    emc_live_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_em_live, s_em_live, 1, C0_inv_L24, hp_c, vp_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    emc_live_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_em_live, s_em_live, 1, C0_inv_L24, hx_c, vx_c, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    emf_live_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_em_live, s_em_live, 1, C0_inv_L24, hp_f, vp_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT,
        return_final_state=True,
    )
    emf_live_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_em_live, s_em_live, 1, C0_inv_L24, hx_f, vx_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT,
        return_final_state=True,
    )
    emf_live_p_mode = fourier_mode_diagnostics(L_BOX, emf_live_p.pop("h_final"), emf_live_p.pop("pi_final"), emf_live_p["E0"])
    emf_live_x_mode = fourier_mode_diagnostics(L_BOX, emf_live_x.pop("h_final"), emf_live_x.pop("pi_final"), emf_live_x["E0"])
    emf_frz_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_em_frz, s_em_frz, 1, C0_inv_L24, hp_f, vp_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    emf_frz_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_em_frz, s_em_frz, 1, C0_inv_L24, hx_f, vx_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    all_waves.extend([emc_live_p, emc_live_x, emf_live_p, emf_live_x, emf_frz_p, emf_frz_x])

    # Prespecified exterior-only radial-excision control (r < 2.5 flattened strictly to zero / 1.0 baseline)
    core_site_mask, core_edge_mask = build_core_excision_masks(L_BOX, R_WARM_CORE)
    ss_wl_exc = np.where(core_site_mask, baths["zero"]["live"]["s_site"], baths["warm_core"]["live"]["s_site"])
    se_wl_exc = np.where(core_edge_mask, baths["zero"]["live"]["s_edge"], baths["warm_core"]["live"]["s_edge"])
    s_em_exc = np.where(core_site_mask, 1.0, s_em_live)
    se_em_exc = np.where(core_edge_mask, 1.0, se_em_live)

    yf_exc_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_wl_exc, ss_wl_exc, 1, C0_inv_L24, hp_f, vp_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    yf_exc_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_wl_exc, ss_wl_exc, 1, C0_inv_L24, hx_f, vx_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    emf_exc_p = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_em_exc, s_em_exc, 1, C0_inv_L24, hp_f, vp_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    emf_exc_x = eng.run_intrinsic_bond_spring_wave(
        L_BOX, se_em_exc, s_em_exc, 1, C0_inv_L24, hx_f, vx_f, BEAM_DT, BEAM_NSTEPS, pcg_tol=PCG_TOL, pcg_maxit=PCG_MAXIT
    )
    all_waves.extend([yf_exc_p, yf_exc_x, emf_exc_p, emf_exc_x])

    p3 = {
        "cool_anti_live_p": ca_live_p["D_def"] - w_z_live_p["D_def"],
        "cool_anti_live_x": ca_live_x["D_def"] - w_z_live_x["D_def"],
        "cool_anti_live_p_Z1": ca_live_p_z1["D_def"] - w_z_live_p_z1["D_def"],
        "cool_anti_live_x_Z1": ca_live_x_z1["D_def"] - w_z_live_x_z1["D_def"],
        "cool_anti_frz_p": ca_frz_p["D_def"] - w_z_frz_p["D_def"],
        "cool_anti_frz_x": ca_frz_x["D_def"] - w_z_frz_x["D_def"],
        "cool_anti_live_Dy_p": ca_live_p["D_y"] - w_z_live_p["D_y"],
        "cool_anti_live_Dy_x": ca_live_x["D_y"] - w_z_live_x["D_y"],
        "cool_anti_live_p_tt_frac_final": ca_live_p_mode["tt_frac_h"],
        "cool_anti_live_x_tt_frac_final": ca_live_x_mode["tt_frac_h"],
        "cool_anti_live_p_trt_frac_final": ca_live_p_mode["trt_frac_h"],
        "cool_anti_live_x_trt_frac_final": ca_live_x_mode["trt_frac_h"],
        "warm_core_live_p": wc_live_p["D_def"] - w_z_live_p["D_def"],
        "warm_core_live_x": wc_live_x["D_def"] - w_z_live_x["D_def"],
        "warm_core_frz_p": wc_frz_p["D_def"] - w_z_frz_p["D_def"],
        "warm_core_frz_x": wc_frz_x["D_def"] - w_z_frz_x["D_def"],
        "sky_core_live_p": sk_live_p["D_def"] - w_z_live_p["D_def"],
        "sky_core_live_x": sk_live_x["D_def"] - w_z_live_x["D_def"],
        "sky_core_frz_p": sk_frz_p["D_def"] - w_z_frz_p["D_def"],
        "sky_core_frz_x": sk_frz_x["D_def"] - w_z_frz_x["D_def"],
        "core_em_live_p": emc_live_p["D_def"],
        "core_em_live_x": emc_live_x["D_def"],
        "em_core_depth": em_core_depth,
        "far_yuk_live_p": yf_live_p["D_def"] - zf_live_p["D_def"],
        "far_yuk_live_x": yf_live_x["D_def"] - zf_live_x["D_def"],
        "far_em_live_p": emf_live_p["D_def"],
        "far_em_live_x": emf_live_x["D_def"],
        "far_em_frz_p": emf_frz_p["D_def"],
        "far_em_frz_x": emf_frz_x["D_def"],
        "far_em_live_Dy_p": emf_live_p["D_y"],
        "far_em_live_Dy_x": emf_live_x["D_y"],
        "far_em_live_p_tt_frac_final": emf_live_p_mode["tt_frac_h"],
        "far_em_live_x_tt_frac_final": emf_live_x_mode["tt_frac_h"],
        "far_em_live_p_trt_frac_final": emf_live_p_mode["trt_frac_h"],
        "far_em_live_x_trt_frac_final": emf_live_x_mode["trt_frac_h"],
        "far_yuk_exc_p": yf_exc_p["D_def"] - zf_live_p["D_def"],
        "far_yuk_exc_x": yf_exc_x["D_def"] - zf_live_x["D_def"],
        "far_em_exc_p": emf_exc_p["D_def"],
        "far_em_exc_x": emf_exc_x["D_def"],
    }
    p3["cool_doubling_p"] = p3["cool_anti_live_p"] / p3["cool_anti_live_p_Z1"] if abs(p3["cool_anti_live_p_Z1"]) > 1e-12 else 0.0
    p3["cool_doubling_x"] = p3["cool_anti_live_x"] / p3["cool_anti_live_x_Z1"] if abs(p3["cool_anti_live_x_Z1"]) > 1e-12 else 0.0
    p3["R_falloff_em_p"] = p3["far_em_live_p"] / max(p3["core_em_live_p"], 1e-12)
    p3["R_falloff_em_x"] = p3["far_em_live_x"] / max(p3["core_em_live_x"], 1e-12)
    p3["R_falloff_yuk_p"] = abs(p3["far_yuk_live_p"]) / max(abs(p3["warm_core_live_p"]), 1e-12)
    p3["R_falloff_yuk_x"] = abs(p3["far_yuk_live_x"]) / max(abs(p3["warm_core_live_x"]), 1e-12)
    p3["falloff_reach_ratio_p"] = p3["R_falloff_em_p"] / max(p3["R_falloff_yuk_p"], 1e-12)
    p3["falloff_reach_ratio_x"] = p3["R_falloff_em_x"] / max(p3["R_falloff_yuk_x"], 1e-12)
    p3["exc_reach_ratio_p"] = p3["far_em_exc_p"] / max(abs(p3["far_yuk_exc_p"]), 1e-12)
    p3["exc_reach_ratio_x"] = p3["far_em_exc_x"] / max(abs(p3["far_yuk_exc_x"]), 1e-12)

    # Bath & wave integrity summaries
    bath_diags = {f"{a}_{m}": baths[a][m]["diag"] for a in profiles for m in ("live", "frz")}
    min_K_all = min(d["min_K"] for d in bath_diags.values())
    max_K_all = max(d["max_K"] for d in bath_diags.values())
    max_ne_all = max(d["max_ne"] for d in bath_diags.values())
    max_fl_zero = max(baths["zero"]["live"]["diag"]["first_law_err"], baths["zero"]["frz"]["diag"]["first_law_err"])
    max_eq_zero = max(baths["zero"]["live"]["diag"]["eq_drift_rel"], baths["zero"]["frz"]["diag"]["eq_drift_rel"])
    max_wave_dE = max(w["dE_rel"] for w in all_waves)
    max_wave_pcg_res = max(w["max_pcg_rel_res"] for w in all_waves)

    return {
        "block_id": blk_id,
        "namespace_hex": hex(ns),
        "p1": p1,
        "p2": p2,
        "p3": p3,
        "integrity": {
            "min_K_all": min_K_all,
            "max_K_all": max_K_all,
            "max_ne_all": max_ne_all,
            "max_first_law_zero": max_fl_zero,
            "max_eq_drift_zero": max_eq_zero,
            "max_wave_dE_rel": max_wave_dE,
            "max_wave_pcg_rel_res": max_wave_pcg_res,
        },
        "elapsed_sec": time.time() - t0,
    }


def evaluate_g0_global(s99: dict[str, Any], blocks: list[dict[str, Any]]) -> dict[str, bool]:
    g: dict[str, bool] = {}

    # 1. Wood S^3 sampler
    g["g0_wood_s3_sampler"] = all(
        r["z_err"] < 4.5 and r["max_norm_err"] < 1e-13 and r["max_orth_mean"] < 0.01
        for r in s99["wood_s3_sampler"]
    )
    # 2. U_CLR quadrature
    uc = s99["u_clr_quadrature"]
    g["g0_u_clr_quadrature"] = (
        uc["max_val_err"] < 1e-11 and uc["max_der_err"] < 1e-11 and uc["min_hbond"] >= -1e-13
    )
    # 3. Exhaustive 16^3 BZ ghost & doubler freedom + O(q^4) continuum gauge suppression
    bz = s99["full_bz_16"]
    g["g0_full_bz_ghost_and_doubler_freedom"] = (
        bz["min_eig_C"] > 1e-4
        and bz["min_eig_S"] > -1e-12
        and bz["min_4th_eig_S"] > 1e-3
        and bz["shrink_factor_025_to_005"] > 15.0
        and bz["gauge_ratio_q1e4"] < 1e-6
        and bz["pinned_gauge_ratio_q1e4"] > 2.5
    )
    # 4. Birefringence architecture separation (BOTH directional Rayleigh quotients AND full diagonalized eigenvalues)
    bs = s99["birefringence_separation"]
    g["g0_birefringence_architecture_separation"] = (
        bs["lebedev26"]["biref_pct"] < 1e-10
        and bs["lebedev26"]["eig_biref_pct"] < 1e-10
        and abs(bs["lebedev26"]["lp"] - 2.0 / 105.0) < 1e-12
        and abs(bs["lebedev26"]["lx"] - 2.0 / 105.0) < 1e-12
        and bs["single_fcc"]["biref_pct"] > 90.0
        and bs["single_fcc"]["eig_biref_pct"] > 90.0
        and bs["dual_sc_fcc"]["biref_pct"] > 45.0
        and bs["dual_sc_fcc"]["eig_biref_pct"] > 45.0
        and bs["unnorm_cb14"]["biref_pct"] > 15.0
        and bs["unnorm_cb14"]["eig_biref_pct"] > 15.0
        and bs["lean_thm7_raw_live_err"] < 1e-12
    )
    # 5. 6-direction finite-size dispersion (fixed-q AND commensurate modes) + flat null + C99-vs-Python cross-check
    sd = s99["six_dir_dispersion_and_crosscheck"]
    g["g0_6dir_intrinsic_spin2_dispersion_and_finitesize"] = (
        sd["L32"]["aniso_pct"] < sd["L24"]["aniso_pct"]
        and sd["L32"]["max_biref_pct"] < sd["L24"]["max_biref_pct"]
        and sd["L32"]["aniso_pct"] < 0.20
        and sd["L32"]["max_biref_pct"] < 0.15
        and sd["L32"]["comm_aniso_pct"] < sd["L24"]["comm_aniso_pct"]
        and sd["L32"]["comm_max_biref_pct"] < sd["L24"]["comm_max_biref_pct"]
        and sd["L32"]["comm_aniso_pct"] < 2.0
        and sd["L32"]["comm_max_biref_pct"] < 1.0
        and abs(sd["flat_wave_plus"]["D_def"]) < 1e-11
        and abs(sd["flat_wave_cross"]["D_def"]) < 1e-11
        and sd["flat_wave_plus"]["dE_rel"] < 5e-4
        and sd["flat_wave_cross"]["dE_rel"] < 5e-4
        and sd["c99_vs_py_gh_rel"] < 1e-12
        and sd["c99_vs_py_gu_rel"] < 1e-12
        and sd["c99_vs_py_V_rel"] < 1e-12
    )
    # 6. Real-time 3D ETD-linear Maxwell viscoelastic shear fluidization + exact expm & dt/2 convergence
    mx = s99["maxwell_3d_fluidization"]
    w0, ws = mx["w0_exact"], mx["w_solid_exact"]
    dx_fl = mx["fluidized"]["wp_dx"]
    dtr = mx["dt_refinement"]
    g["g0_real_time_maxwell_viscoelastic_fluidization"] = (
        abs(mx["fluidized"]["w_sw"] - w0) / w0 < 0.01
        and abs(mx["solid"]["w_sw"] - ws) / ws < 0.01
        and mx["solid"]["w_sw"] > 3.5 * w0
        and mx["solid"]["wp_dx"] < 0.80 * dx_fl
        and mx["damped"]["E_ratio_sw"] < 0.10
        and mx["damped"]["E_ratio_expm_abs_err"] < 0.005
        and mx["maxwell_mid"]["w_sw_expm_rel_err"] < 0.005
        and mx["maxwell_mid"]["E_ratio_expm_abs_err"] < 0.005
        and 0.70 < mx["maxwell_mid"]["E_ratio_sw"] < 0.78
        and mx["maxwell_mid"]["max_step_dE_sw"] <= 1e-9
        and mx["maxwell_fast"]["w_sw_expm_rel_err"] < 0.005
        and mx["maxwell_fast"]["E_ratio_expm_abs_err"] < 0.005
        and abs(mx["maxwell_fast"]["w_sw"] - w0) / w0 < 0.01
        and mx["maxwell_fast"]["E_ratio_sw"] > 0.95
        and mx["maxwell_fast"]["max_step_dE_sw"] <= 1e-9
        and abs(mx["maxwell_fast"]["wp_dx"] - dx_fl) / max(abs(dx_fl), 1e-12) < 0.01
        and abs(mx["maxwell_fast_unrelaxed"]["w_sw"] - w0) / w0 < 0.01
        and mx["maxwell_fast_unrelaxed"]["max_step_dE_sw"] <= 1e-9
        and dtr["mid_w_sw_rel_diff"] < 0.005
        and dtr["mid_E_ratio_abs_diff"] < 0.005
        and dtr["fast_wp_dx_rel_diff"] < 0.005
    )
    # 7. Exact 3D 10-field 1/r + Cauchy + Solid + C99 real-space residual
    f10 = s99["intrinsic_10field_benchmark"]
    g["g0_intrinsic_10field_1overr_cauchy_and_realspace_residual"] = (
        f10["realspace_residual"]["max_res"] < 1e-12
        and f10["einstein_L24"]["phi_r2"] > 0.999
        and f10["einstein_L24"]["psi_r2"] > 0.999
        and abs(f10["einstein_L24"]["gamma_slope"] - 1.0) < 0.005
        and f10["slope_err_L32"] < f10["slope_err_L24"]
        and f10["cauchy_L24"]["phi_r2"] > 0.999
        and f10["cauchy_L24"]["psi_r2"] > 0.999
        and abs(f10["cauchy_L24"]["gamma_slope"] - 5.0 / 7.0) < 0.005
        and f10["solid_L24"]["phi_r2"] < 0.98
        and f10["solid_L24"]["gamma_slope"] < 0.20
    )
    # 8. Analytic inhomogeneous PCG Schur lensing, weak-field Einstein doubling & TT dominance
    il = s99["inhomogeneous_pcg_lensing"]
    il_waves = [
        il["anti_005_plus_Zs"], il["anti_005_plus_Z1"],
        il["anti_005_cross_Zs"], il["anti_005_cross_Z1"],
        il["warm_015_plus_Zs"], il["warm_015_cross_Zs"],
    ]
    il_modes = [
        il["anti_005_plus_final_modes"], il["anti_005_cross_final_modes"],
        il["warm_015_plus_final_modes"], il["warm_015_cross_final_modes"],
    ]
    g["g0_inhomogeneous_pcg_schur_lensing_and_einstein_doubling"] = (
        all(w["max_pcg_rel_res"] < 1e-7 and w["dE_rel"] < 5e-4 for w in il_waves)
        and all(m["tt_frac_h"] > 0.70 and m["D_Py_TT_share"] > 0.75 for m in il_modes)
        and il["anti_005_plus_Zs"]["D_def"] < -0.015
        and il["anti_005_cross_Zs"]["D_def"] < -0.015
        and il["warm_015_plus_Zs"]["D_def"] > 0.04
        and il["warm_015_cross_Zs"]["D_def"] > 0.04
        and 1.85 <= il["doubling_plus"] <= 2.25
        and 1.85 <= il["doubling_cross"] <= 2.25
    )
    # 9. Canonical B=-1 Skyrmion
    sk = s99["skyrmion_canon"]
    g["g0_skyrmion_full_energy"] = (
        sk["B"] == -1 and sk["sum_rel_err"] < 1e-11 and sk["max_proj_grad"] < 2e-6
    )
    # 10-12. Per-block bath & wave integrity
    g["g0_first_law_and_equilibration"] = all(
        b["integrity"]["max_first_law_zero"] < 1e-6 and b["integrity"]["max_eq_drift_zero"] < 0.008
        for b in blocks
    )
    g["g0_living_bath_collapse_free"] = all(
        b["integrity"]["min_K_all"] > 2.0 and b["integrity"]["max_K_all"] < 15.0 and b["integrity"]["max_ne_all"] < 1e-12
        for b in blocks
    )
    g["g0_per_block_pcg_and_energy_stability"] = all(
        b["integrity"]["max_wave_dE_rel"] < 1e-3 and b["integrity"]["max_wave_pcg_rel_res"] < 1e-6
        for b in blocks
    )
    g["g0_all_finite"] = all_finite_recursive(s99) and all_finite_recursive(blocks)
    return g


def evaluate_block_hypotheses(b: dict[str, Any]) -> dict[str, bool]:
    p1, p2, p3 = b["p1"], b["p2"], b["p3"]
    k = p1["K_sh"]
    h1 = (
        k[0] > k[1] > k[2] > 2.0
        and p1["clr_max_err"] < 0.02
        and p1["raw_shell_biref_pct"] < 1.5
        and abs(p1["c_vac_cal"] - 1.0) < 0.01
        and abs(p1["zero_wave_plus"]["D_def"]) < 0.015
        and abs(p1["zero_wave_cross"]["D_def"]) < 0.015
        and p1["zero_dx_shift_plus"] < 0.02
        and p1["zero_dx_shift_cross"] < 0.02
    )
    h2a = (
        p2["dU_warm_live"] > 1.30 * p2["dU_warm_frz"]
        and p2["dU_warm_frz"] > 0.0
        and abs(p2["ds_warm_live_0"]) > 1.25 * abs(p2["ds_warm_frz_0"])
        and p2["ds_warm_live_0"] < 0.0
        and p2["yukawa_mK"] > 0.80
        and p2["yukawa_r2"] > 0.90
        and p2["yuk_persist_7"] < 0.015
        and p2["phi_ein_r2"] > 0.99
        and p2["psi_ein_r2"] > 0.99
        and p2["reach_ratio_7"] > 10.0
    )
    h2b = (
        p2["phi_warm_live_7"] > 1.30 * p2["phi_warm_frz_7"] > 0.0
        and p2["phi_sky_live_7"] > 1.30 * p2["phi_sky_frz_7"] > 0.0
        and 0.97 <= p2["gamma_ein"] <= 1.03
        and 0.69 <= p2["gamma_cau"] <= 0.74
        and p2["gamma_sol"] < 0.25
        and (p2["gamma_ein"] - p2["gamma_cau"]) > 0.20
        and (p2["gamma_cau"] - p2["gamma_sol"]) > 0.40
    )
    h3a = (
        p3["cool_anti_live_p"] < 0.0 and p3["cool_anti_live_x"] < 0.0
        and p3["cool_anti_frz_p"] < 0.0 and p3["cool_anti_frz_x"] < 0.0
        and abs(p3["cool_anti_live_p"]) > 1.20 * abs(p3["cool_anti_frz_p"])
        and abs(p3["cool_anti_live_x"]) > 1.20 * abs(p3["cool_anti_frz_x"])
        and 1.75 <= p3["cool_doubling_p"] <= 2.35
        and 1.75 <= p3["cool_doubling_x"] <= 2.35
        and p3["warm_core_live_p"] > 1.20 * p3["warm_core_frz_p"] > 0.0
        and p3["warm_core_live_x"] > 1.20 * p3["warm_core_frz_x"] > 0.0
        and p3["sky_core_live_p"] > 1.20 * p3["sky_core_frz_p"] > 0.0
        and p3["sky_core_live_x"] > 1.20 * p3["sky_core_frz_x"] > 0.0
    )
    em_p, em_x = p3["far_em_live_p"], p3["far_em_live_x"]
    pol_diff = abs(em_p - em_x) / max(0.5 * (abs(em_p) + abs(em_x)), 1e-12)
    h3b = (
        em_p > 0.0 and em_x > 0.0
        and p3["core_em_live_p"] > 0.0 and p3["core_em_live_x"] > 0.0
        and pol_diff < 0.20
        and p3["em_core_depth"] < abs(p2["ds_warm_live_0"])
        and p3["falloff_reach_ratio_p"] > 2.5
        and p3["falloff_reach_ratio_x"] > 2.5
        and p3["far_em_exc_p"] > 15.0 * abs(p3["far_yuk_exc_p"])
        and p3["far_em_exc_x"] > 15.0 * abs(p3["far_yuk_exc_x"])
        and em_p > 1.30 * p3["far_em_frz_p"] > 0.0
        and em_x > 1.30 * p3["far_em_frz_x"] > 0.0
    )
    return {
        "H1_p1_living_equilibrium_shell_order_and_intrinsic_null": bool(h1),
        "H2a_p2_intrinsic_1overr_outreaches_living_yukawa_screening": bool(h2a),
        "H2b_p2_living_amplification_and_einstein_vs_cauchy_solid_ppn": bool(h2b),
        "H3a_p3_living_antibowl_and_skyrmion_intrinsic_spin2_lensing": bool(h3a),
        "H3b_p3_far_field_intrinsic_1overr_lensing_vs_yukawa_reach": bool(h3b),
    }


def holm_bonferroni(pvals: dict[str, float], alpha: float = 0.05) -> dict[str, dict[str, Any]]:
    items = sorted(pvals.items(), key=lambda kv: (kv[1], kv[0]))
    m = len(items)
    out: dict[str, dict[str, Any]] = {}
    running_max = 0.0
    for rank, (name, p_raw) in enumerate(items):
        p_adj = min(1.0, max(running_max, p_raw * (m - rank)))
        running_max = p_adj
        out[name] = {"p_raw": float(p_raw), "p_holm": float(p_adj), "pass": bool(p_adj < alpha)}
    return out


def build_summary(
    mode: str,
    ns: int,
    s99: dict[str, Any],
    blocks: list[dict[str, Any]],
    git_head: str,
    git_clean: bool,
    bundle_digests: dict[str, str],
    bundle_sha: str,
) -> dict[str, Any]:
    g0 = evaluate_g0_global(s99, blocks)
    g0_all = all(g0.values())
    n_blk = len(blocks)

    per_blk_h = [evaluate_block_hypotheses(b) for b in blocks]
    h_names = list(per_blk_h[0].keys())
    counts: dict[str, int] = {}
    p_raws: dict[str, float] = {}
    for hn in h_names:
        k = sum(1 for bh in per_blk_h if bh[hn])
        counts[hn] = k
        p_raws[hn] = float(binomtest(k, n_blk, 0.5, alternative="greater").pvalue)

    holm = holm_bonferroni(p_raws, alpha=0.05)
    hyp_summary = {}
    for hn in h_names:
        hyp_summary[hn] = {
            "k": counts[hn],
            "n": n_blk,
            "p_raw": holm[hn]["p_raw"],
            "p_holm": holm[hn]["p_holm"],
            "pass": bool(g0_all and holm[hn]["pass"]),
        }

    def m_std(vals: list[float]) -> dict[str, float]:
        arr = np.array(vals, dtype=np.float64)
        return {"mean": float(np.mean(arr)), "std": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0}

    desc = {
        "p1_K_SC": m_std([b["p1"]["K_sh"][0] for b in blocks]),
        "p1_K_FCC": m_std([b["p1"]["K_sh"][1] for b in blocks]),
        "p1_K_BCC": m_std([b["p1"]["K_sh"][2] for b in blocks]),
        "p1_raw_shell_biref_pct": m_std([b["p1"]["raw_shell_biref_pct"] for b in blocks]),
        "p2_yukawa_mK": m_std([b["p2"]["yukawa_mK"] for b in blocks]),
        "p2_reach_ratio_7": m_std([b["p2"]["reach_ratio_7"] for b in blocks]),
        "p2_gamma_ein": m_std([b["p2"]["gamma_ein"] for b in blocks]),
        "p2_gamma_cau": m_std([b["p2"]["gamma_cau"] for b in blocks]),
        "p2_gamma_sol": m_std([b["p2"]["gamma_sol"] for b in blocks]),
        "p2_warm_live_over_frz_phi7": m_std([b["p2"]["phi_warm_live_7"] / b["p2"]["phi_warm_frz_7"] for b in blocks]),
        "p2_sky_live_over_frz_phi7": m_std([b["p2"]["phi_sky_live_7"] / b["p2"]["phi_sky_frz_7"] for b in blocks]),
        "p3_cool_anti_live_p": m_std([b["p3"]["cool_anti_live_p"] for b in blocks]),
        "p3_cool_anti_live_x": m_std([b["p3"]["cool_anti_live_x"] for b in blocks]),
        "p3_cool_anti_live_over_frz_p": m_std([abs(b["p3"]["cool_anti_live_p"]) / max(abs(b["p3"]["cool_anti_frz_p"]), 1e-12) for b in blocks]),
        "p3_cool_doubling_p": m_std([b["p3"]["cool_doubling_p"] for b in blocks]),
        "p3_cool_doubling_x": m_std([b["p3"]["cool_doubling_x"] for b in blocks]),
        "p3_warm_live_over_frz_p": m_std([b["p3"]["warm_core_live_p"] / max(b["p3"]["warm_core_frz_p"], 1e-12) for b in blocks]),
        "p3_sky_live_over_frz_p": m_std([b["p3"]["sky_core_live_p"] / max(b["p3"]["sky_core_frz_p"], 1e-12) for b in blocks]),
        "p3_far_em_live_p": m_std([b["p3"]["far_em_live_p"] for b in blocks]),
        "p3_far_em_live_x": m_std([b["p3"]["far_em_live_x"] for b in blocks]),
        "p3_falloff_reach_ratio_p": m_std([b["p3"]["falloff_reach_ratio_p"] for b in blocks]),
        "p3_falloff_reach_ratio_x": m_std([b["p3"]["falloff_reach_ratio_x"] for b in blocks]),
        "p3_exc_reach_ratio_p": m_std([b["p3"]["exc_reach_ratio_p"] for b in blocks]),
        "p3_exc_reach_ratio_x": m_std([b["p3"]["exc_reach_ratio_x"] for b in blocks]),
        "p3_em_core_depth": m_std([b["p3"]["em_core_depth"] for b in blocks]),
        "p3_far_em_live_over_frz_p": m_std([b["p3"]["far_em_live_p"] / max(b["p3"]["far_em_frz_p"], 1e-12) for b in blocks]),
        "p3_cool_anti_tt_frac_final_p": m_std([b["p3"]["cool_anti_live_p_tt_frac_final"] for b in blocks]),
        "p3_far_em_tt_frac_final_p": m_std([b["p3"]["far_em_live_p_tt_frac_final"] for b in blocks]),
    }
    if not all_finite_recursive(desc) or not all_finite_recursive(hyp_summary):
        g0["g0_all_finite"] = False
        g0_all = False

    def pillar_verdict(req: list[str]) -> str:
        if not g0_all:
            return "INTEGRITY_HOLD"
        return "PASS" if all(hyp_summary[r]["pass"] for r in req) else "FAIL"

    verdicts = {
        "V1_p1_living_lebedev26_intrinsic_spin2_substrate": pillar_verdict([
            "H1_p1_living_equilibrium_shell_order_and_intrinsic_null"
        ]),
        "V2_p2_intrinsic_1overr_gravity_and_cauchy_breaking_ppn": pillar_verdict([
            "H2a_p2_intrinsic_1overr_outreaches_living_yukawa_screening",
            "H2b_p2_living_amplification_and_einstein_vs_cauchy_solid_ppn",
        ]),
        "V3_p3_living_control_of_intrinsic_bond_spring_spin2_lensing": pillar_verdict([
            "H3a_p3_living_antibowl_and_skyrmion_intrinsic_spin2_lensing",
            "H3b_p3_far_field_intrinsic_1overr_lensing_vs_yukawa_reach",
        ]),
    }

    return {
        "schema_version": SCHEMA_VERSION,
        "mode": mode,
        "namespace_hex": hex(ns),
        "n_blocks": n_blk,
        "git_head": git_head,
        "git_clean": git_clean,
        "c99_source_sha256": eng.c99_source_sha256(),
        "pre_run_bundle_files": bundle_digests,
        "pre_run_bundle_sha256": bundle_sha,
        "G0_global_all_pass": g0_all,
        "G0_global": g0,
        "hypotheses": hyp_summary,
        "verdicts": verdicts,
        "descriptive_means": desc,
    }


def audit_directory(out_dir: Path, require_clean_git: bool) -> int:
    head, clean = git_info()
    if require_clean_git and not clean:
        print("AUDIT FAIL: coherence_bridge/ git working tree is dirty.", file=sys.stderr)
        return 2
    bundle_digests, bundle_sha = compute_bundle_digests()

    sum_path = out_dir / "summary.json"
    s99_path = out_dir / "stage99.json"
    ok_sum, _ = verify_json_sidecar(sum_path)
    ok_s99, _ = verify_json_sidecar(s99_path)
    if not ok_sum or not ok_s99:
        print(f"AUDIT FAIL: missing or mismatched sidecar (summary={ok_sum}, stage99={ok_s99}).", file=sys.stderr)
        return 2

    archived = json.loads(sum_path.read_text(encoding="utf-8"))
    s99 = json.loads(s99_path.read_text(encoding="utf-8"))

    # Check no absolute /Users/ paths
    for p in [sum_path, s99_path]:
        if "/Users/" in p.read_text(encoding="utf-8"):
            print(f"AUDIT FAIL: absolute path leaked in {p.name}.", file=sys.stderr)
            return 2

    n_blk = int(archived["n_blocks"])
    blocks = []
    for blk_id in range(1, n_blk + 1):
        bp = out_dir / f"block_{blk_id:02d}.json"
        ok_b, _ = verify_json_sidecar(bp)
        if not ok_b:
            print(f"AUDIT FAIL: sidecar mismatch on {bp.name}.", file=sys.stderr)
            return 2
        txt = bp.read_text(encoding="utf-8")
        if "/Users/" in txt:
            print(f"AUDIT FAIL: absolute path leaked in {bp.name}.", file=sys.stderr)
            return 2
        b = json.loads(txt)
        if int(b["block_id"]) != blk_id:
            print(f"AUDIT FAIL: block_id mismatch in {bp.name}.", file=sys.stderr)
            return 2
        blocks.append(b)

    # Verify bundle digest & C99 hash match current locked tree
    if archived["pre_run_bundle_sha256"] != bundle_sha:
        print(f"AUDIT FAIL: bundle sha mismatch (archived={archived['pre_run_bundle_sha256'][:16]} vs live={bundle_sha[:16]}).", file=sys.stderr)
        return 2
    if archived["c99_source_sha256"] != eng.c99_source_sha256():
        print("AUDIT FAIL: c99_source_sha256 mismatch.", file=sys.stderr)
        return 2

    # Recompute entire summary directly from raw stage99 + blocks
    ns = int(archived["namespace_hex"], 16)
    recomp = build_summary(
        archived["mode"], ns, s99, blocks,
        archived["git_head"], archived["git_clean"], bundle_digests, bundle_sha
    )
    for key in ["G0_global_all_pass", "G0_global", "hypotheses", "verdicts"]:
        if recomp[key] != archived[key]:
            print(f"AUDIT FAIL: recomputed {key} differs from archived summary.json!", file=sys.stderr)
            return 2

    print(f"AUDIT OK: {out_dir.name} ({n_blk} blocks, bundle={bundle_sha[:16]}, G0={sum(recomp['G0_global'].values())}/{len(recomp['G0_global'])}, verdicts={recomp['verdicts']})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="CB-014B Intrinsic Microscopic Spin-2 & 1/r Emergence Runner")
    ap.add_argument("--rehearsal", action="store_true", help="Run disjoint rehearsal (N=4, 0xCB14BB00)")
    ap.add_argument("--confirmatory", action="store_true", help="Run locked confirmatory (N=16, 0xCB14B000)")
    ap.add_argument("--audit-only", type=str, default=None, help="Audit existing receipt directory")
    ap.add_argument("--out-dir", type=str, default=None, help="Output receipt directory")
    ap.add_argument("--workers", type=int, default=4, help="Parallel worker processes")
    ap.add_argument("--require-clean-git", action="store_true", help="Fail if coherence_bridge/ is dirty")
    args = ap.parse_args()

    if args.audit_only:
        return audit_directory(Path(args.audit_only), args.require_clean_git)

    if args.rehearsal == args.confirmatory:
        print("Specify exactly one of --rehearsal, --confirmatory, or --audit-only.", file=sys.stderr)
        return 2
    if not args.out_dir:
        print("--out-dir is required.", file=sys.stderr)
        return 2

    mode = "confirmatory" if args.confirmatory else "rehearsal"
    ns = eng.CB14B_NS if args.confirmatory else eng.CB14B_REH_NS
    n_blocks = 16 if args.confirmatory else 4
    require_clean = args.require_clean_git or args.confirmatory

    head, clean = git_info()
    if require_clean and not clean:
        print("ABORT: --confirmatory / --require-clean-git requires a clean coherence_bridge/ git tree!", file=sys.stderr)
        return 2

    bundle_digests, bundle_sha = compute_bundle_digests()
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    t_start = time.time()
    print(f"[CB-014B] mode={mode}, N={n_blocks}, ns={hex(ns)}, head={head[:12]}, clean={clean}, bundle={bundle_sha[:16]}")

    # Precompute shared operators once
    eng.get_cb14b_lib()
    C0_inv_L24 = eng.precompute_C0_inv_flat(L_BOX, eng.BETA_VOL_EINSTEIN, 0.0, eng.C_NORM_EXACT)
    greens_ein = eng.precompute_10field_greens(L_BOX, eng.BETA_VOL_EINSTEIN, 0.0, eng.KAPPA_PHI_EXACT)
    greens_cau = eng.precompute_10field_greens(L_BOX, eng.BETA_VOL_CAUCHY, 0.0, eng.KAPPA_PHI_EXACT)
    greens_sol = eng.precompute_10field_greens(L_BOX, eng.BETA_VOL_EINSTEIN, MS2_SOLID_STATIC, eng.KAPPA_PHI_EXACT)

    print("[CB-014B] Running Stage 99 deterministic suite...")
    s99, e_sky = run_stage99_deterministic(ns, C0_inv_L24, greens_ein)
    write_json_with_sidecar(out_dir / "stage99.json", s99)
    print(f"[CB-014B] Stage 99 completed in {s99['elapsed_sec']:.1f}s.")

    profiles = build_thermal_profiles(e_sky)
    hp_c, vp_c, _ = make_beam_init(L_BOX, "plus", BEAM_X0, BEAM_B_CORE, BEAM_K0, BEAM_SX, BEAM_ST_CORE)
    hx_c, vx_c, _ = make_beam_init(L_BOX, "cross", BEAM_X0, BEAM_B_CORE, BEAM_K0, BEAM_SX, BEAM_ST_CORE)
    hp_f, vp_f, _ = make_beam_init(L_BOX, "plus", BEAM_X0, BEAM_B_FAR, BEAM_K0, BEAM_SX, BEAM_ST_FAR)
    hx_f, vx_f, _ = make_beam_init(L_BOX, "cross", BEAM_X0, BEAM_B_FAR, BEAM_K0, BEAM_SX, BEAM_ST_FAR)
    beams_init = (hp_c, vp_c, hx_c, vx_c, hp_f, vp_f, hx_f, vx_f)

    flat_dx_ref = (
        float(s99["six_dir_dispersion_and_crosscheck"]["flat_wave_plus"]["dx_travel"]),
        float(s99["six_dir_dispersion_and_crosscheck"]["flat_wave_cross"]["dx_travel"]),
    )
    tasks = [
        (blk_id, ns, profiles, C0_inv_L24, greens_ein, greens_cau, greens_sol, beams_init, flat_dx_ref)
        for blk_id in range(1, n_blocks + 1)
    ]

    blocks: list[dict[str, Any]] = []
    print(f"[CB-014B] Running {n_blocks} independent worlds across {args.workers} workers...")
    with ProcessPoolExecutor(max_workers=args.workers) as ex:
        for res in ex.map(_worker_run_block, tasks):
            blk_id = int(res["block_id"])
            write_json_with_sidecar(out_dir / f"block_{blk_id:02d}.json", res)
            blocks.append(res)
            if args.confirmatory:
                print(f"  block_{blk_id:02d}: completed ({res['elapsed_sec']:.1f}s)")
            else:
                bh = evaluate_block_hypotheses(res)
                n_ok = sum(bh.values())
                print(f"  block_{blk_id:02d}: {n_ok}/5 hypotheses passed ({res['elapsed_sec']:.1f}s)")

    blocks.sort(key=lambda b: int(b["block_id"]))
    summary = build_summary(mode, ns, s99, blocks, head, clean, bundle_digests, bundle_sha)
    summary["total_wall_sec"] = time.time() - t_start
    write_json_with_sidecar(out_dir / "summary.json", summary)

    print(f"\n[CB-014B] COMPLETE in {summary['total_wall_sec']:.1f}s!")
    print(f"  G0_global: {sum(summary['G0_global'].values())}/{len(summary['G0_global'])} -> {summary['G0_global']}")
    for hn, hv in summary["hypotheses"].items():
        print(f"  {hn}: {hv['k']}/{hv['n']} (p_raw={hv['p_raw']:.3e}, p_holm={hv['p_holm']:.3e}, pass={hv['pass']})")
    print(f"  Verdicts: {summary['verdicts']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

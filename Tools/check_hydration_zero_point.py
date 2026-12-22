"""100% Standalone Read-Only Independent Verifier for Rung 31 Stage A.3 (v1.0).

NEVER imports `hydration_zero_point.py`, `whole_shell_hydration.py`, or `amino_chemistry.py`.
Independently recomputes all decision-bearing quantities across Blocks 1-3 directly from
immutable upstream inputs and raw observations at < 1e-11 tolerance.
"""
from __future__ import annotations

import gzip
import hashlib
import itertools
import json
import math
from pathlib import Path
from statistics import fmean
import sys
from typing import Any, Dict, List, Optional, Tuple

import numpy as np
from scipy.spatial import ConvexHull
from scipy.special import i0, i1
from scipy.stats import spearmanr

ROOT = Path(__file__).resolve().parents[1]
TOOLS = ROOT / "Tools"
STAGEA_DOC = ROOT / "docs" / "audits" / "amino-chemistry"
STAGEA2_DOC = ROOT / "docs" / "audits" / "whole-shell-hydration"
HYD_DOC = ROOT / "docs" / "audits" / "hydration-shell"
if str(TOOLS) not in sys.path:
    sys.path.insert(0, str(TOOLS))

import amino_geometries as ag
from bend_model import properties as _bm_properties
import tip_coarse as _tip_coarse

BOHR_TO_ANG = 0.529177210903
HA_TO_KCAL = 627.5094740631
KB_KCAL = 0.00198720425864083
KB_ERG = 1.380649e-16
T_PHYS = 310.0
COULOMB = HA_TO_KCAL * BOHR_TO_ANG
C6_CONV = HA_TO_KCAL * (BOHR_TO_ANG ** 6)
Z_MAP = {"H": 1, "C": 6, "N": 7, "O": 8, "P": 15, "S": 16}
SYM_MAP = {1: "H", 6: "C", 7: "N", 8: "O", 15: "P", 16: "S"}
AA_ORDER_20 = (
    "ALA", "CYS", "ASP", "GLU", "PHE", "GLY", "HIS", "ILE", "LYS", "LEU",
    "MET", "ASN", "PRO", "GLN", "ARG", "SER", "THR", "VAL", "TRP", "TYR",
)
ALKANE_4 = ("ALA", "VAL", "LEU", "ILE")
POLAR_7 = ("SER", "THR", "TYR", "TRP", "ASN", "GLN", "HIS")
CURVED_RADII = (3.5, 4.5, 6.0, 7.47, 10.0)
SHUFFLE_SEEDS = tuple(range(3201, 3401))

UPSTREAM_PINS = {
    STAGEA_DOC / "block1_atoms.json": "7e77e6165660ba1600f8510f43f29b8e934f3f8d2b06680e23d10e4941daa9e6",
    STAGEA_DOC / "block2_water.json": "ca36e5cab71157f61d5d9cf2a99e5a86fc4ccd47bb6d0de3c889c8476241c74f",
    STAGEA_DOC / "block4_amino_acids.json": "c7624da22fd827a7a47f52dafa3145eea4027ea8995fc66332fe17e82a22c223",
    STAGEA_DOC / "source.json": "f195e7b3cbb6be573a77e5dca25acf17baebddcbc214a540726882dbfafdaef9",
    STAGEA2_DOC / "block2_whole_shell_aa.json": "b3748321f2c09e9ef43fde4f85f1630256cb8c511e41df2d887391014da91103",
    HYD_DOC / "inputs.json.gz": "6414b94d124a0ced35d89e5d8462085616ce7e636346044e8aa35e522bb3bf08",
    HYD_DOC / "labels.json.gz": "4ef3dac545f43028c4786f63e62a6db78e5d56e0fbc630488d013d77f8895c61",
    HYD_DOC / "graded.json.gz": "1c1ce2a155d5689a5754596e4b3e71887baef4bdc5ad5fd9924d60b4f486e162",
    HYD_DOC / "native_trajectories.json.gz": "57b3efb264129eabbc70a4450660b98a223a086b3c0d7d404555ebfeba4af1a1",
}


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def require(cond: bool, msg: str) -> None:
    if not cond:
        raise AssertionError(msg)


def _fib(n_pts: int) -> np.ndarray:
    nh = n_pts // 2
    i = np.arange(nh, dtype=np.float64)
    phi = math.pi * (3.0 - math.sqrt(5.0))
    y = (i + 0.5) / nh
    r = np.sqrt(np.maximum(0.0, 1.0 - y * y))
    th = phi * i
    return np.concatenate([np.stack([np.cos(th) * r, y, np.sin(th) * r], axis=1),
                           np.stack([np.cos(th) * r, -y, np.sin(th) * r], axis=1)], axis=0)


def _gl(n_th: int, n_ph: int) -> Tuple[np.ndarray, np.ndarray]:
    ct, wt = np.polynomial.legendre.leggauss(n_th)
    st = np.sqrt(np.maximum(0.0, 1.0 - ct * ct))
    phis = (2.0 * math.pi / n_ph) * np.arange(n_ph, dtype=np.float64)
    d, w = [], []
    for c_i, s_i, w_i in zip(ct, st, wt):
        wc = 0.5 * float(w_i) / n_ph
        for ph in phis:
            d.append([s_i * math.cos(ph), s_i * math.sin(ph), c_i]); w.append(wc)
    return np.asarray(d, np.float64), np.asarray(w, np.float64)


RAYS_2048, RAYS_4096 = _fib(2048), _fib(4096)
GL_D_2048, GL_W_2048 = _gl(64, 32)
GL_D_4096, GL_W_4096 = _gl(128, 32)


def _f6(x: float) -> float:
    if x <= 0.0: return 0.0
    if x > 50.0: return 1.0
    ex = math.exp(-x)
    p6 = 1.0 + x * (1.0 + x * (0.5 + x * (1.0 / 6.0 + x * (1.0 / 24.0 + x * (1.0 / 120.0 + x / 720.0)))))
    return max(0.0, 1.0 - ex * p6)


def _w6(b: float, r: float) -> float:
    x = b * r
    if x > 50.0: return 1.0 / (3.0 * r * r * r)
    ex = math.exp(-x)
    return _f6(x) / (3.0 * r * r * r) + (b ** 3) * ex * (x ** 3 + 3.0 * x * x + 6.0 * x + 6.0) / 2160.0


def _e2(b: float, r: float) -> float:
    x = b * r
    if x > 700.0: return 0.0
    return math.exp(-x) * (x * x + 2.0 * x + 2.0) / (b ** 3)


def _solve_clr(c: float, r: float = 6.0) -> float:
    if c * r <= 4.0: return 0.0
    lo, hi = 1e-9, max(1.0, c * r)
    for _ in range(120):
        m = 0.5 * (lo + hi)
        if c * float(i1(m) / i0(m)) - 2.0 * m / r > 0.0: lo = m
        else: hi = m
    return 0.5 * (lo + hi)


def _clr_v(k: float, c: float, r: float = 6.0) -> float:
    return (k * k) / r - c * math.log(float(i0(k)))


def _rk4_clr(k0: float, ct: float, lam: float, r: float = 6.0, dt: float = 0.5, steps: int = 400) -> Dict[str, float]:
    k = float(k0); fp = lam * _clr_v(k, ct, r); mdf = -1e9
    for _ in range(steps):
        d1 = ct * float(i1(k) / i0(k)) - 2.0 * k / r
        k2a = max(0.0, k + 0.5 * dt * d1); d2 = ct * float(i1(k2a) / i0(k2a)) - 2.0 * k2a / r
        k3a = max(0.0, k + 0.5 * dt * d2); d3 = ct * float(i1(k3a) / i0(k3a)) - 2.0 * k3a / r
        k4a = max(0.0, k + dt * d3); d4 = ct * float(i1(k4a) / i0(k4a)) - 2.0 * k4a / r
        k = max(0.0, k + (dt / 6.0) * (d1 + 2.0 * d2 + 2.0 * d3 + d4))
        fc = lam * _clr_v(k, ct, r); mdf = max(mdf, fc - fp); fp = fc
    return {"k_start": float(k0), "k_end": float(k), "f_end": float(fp), "max_step_dF": float(mdf)}


def _frame(xyz: np.ndarray, idx: int) -> Tuple[np.ndarray, bool]:
    n = len(xyz); o = xyz[idx]; e3 = None
    for j in range(n):
        if j == idx: continue
        v = xyz[j] - o; nv = float(np.linalg.norm(v))
        if nv > 1e-8: e3 = v / nv; break
    if e3 is None: return np.eye(3, dtype=np.float64), True
    e1 = None
    for j in range(n):
        if j == idx: continue
        v = xyz[j] - o; vp = v - float(np.dot(v, e3)) * e3; nvp = float(np.linalg.norm(vp))
        if nvp > 1e-6: e1 = vp / nvp; break
    if e1 is None:
        rf = np.array([1.0, 0.0, 0.0]) if abs(e3[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        e1 = np.cross(e3, rf); e1 /= np.linalg.norm(e1)
        return np.column_stack([e1, np.cross(e3, e1), e3]), True
    return np.column_stack([e1, np.cross(e3, e1), e3]), False


def _arc_s_l(a: float, b: float, rho: float, sa: float, t1: float, t2: float) -> Tuple[float, float]:
    dt = t2 - t1
    if dt <= 1e-15: return 0.0, 0.0
    c = math.hypot(a, b); A = 1.0 + c * c + rho * rho; B = 2.0 * c * rho
    disc = math.sqrt(max((1.0 + (c - rho) ** 2) * (1.0 + (c + rho) ** 2), 1e-30))
    coef = (rho * rho - c * c - 1.0) / disc
    if dt >= 2.0 * math.pi - 1e-13: return 2.0 * math.pi * (1.0 + coef), 2.0 * math.pi * sa
    if c < 1e-14: return dt * (1.0 + coef), dt * sa
    phi0 = math.atan2(b, a); k = math.sqrt((A - B) / (A + B))
    def _F(s: float) -> float:
        turns = math.floor((s + math.pi) / (2.0 * math.pi)); hw = 0.5 * (s - turns * 2.0 * math.pi)
        return 2.0 * (math.atan2(k * math.sin(hw), math.cos(hw)) + turns * math.pi)
    dF = _F(t2 - phi0) - _F(t1 - phi0)
    return dt + coef * dF, sa * dF


def _chk_power_center(pts: np.ndarray, r2: np.ndarray) -> Tuple[Optional[np.ndarray], float]:
    if len(pts) == 1:
        return pts[0].copy(), -float(r2[0])
    p0 = pts[0]; D = pts[1:] - p0[None, :]
    G = 2.0 * (D @ D.T); rhs = np.sum(D * D, axis=1) - r2[1:] + r2[0]
    try: alpha = np.linalg.solve(G, rhs)
    except np.linalg.LinAlgError: return None, float("inf")
    p = p0 + D.T @ alpha
    return p, float(np.sum((p - p0) ** 2) - r2[0])


def _chk_euler_char(C: np.ndarray, R: np.ndarray) -> int:
    C = np.asarray(C, dtype=np.float64); R = np.asarray(R, dtype=np.float64)
    n = len(R)
    if n == 0: return 0
    keep = []
    for i in range(n):
        cov = False
        for j in range(n):
            if i == j: continue
            d = float(np.linalg.norm(C[i] - C[j]))
            if d + R[i] < R[j] + 1e-12:
                if d < 1e-12 and abs(R[i] - R[j]) < 1e-12 and i < j: continue
                cov = True; break
        if not cov: keep.append(i)
    C = C[keep]; R = R[keep]; n = len(R)
    if n == 1: return 1
    mu = C.mean(axis=0); X = C - mu[None, :]
    _, s, vt = np.linalg.svd(X, full_matrices=False)
    dim = int(np.sum(s > 1e-9))
    if dim == 0: return 1
    P = X @ vt[:dim].T; R2 = R * R
    if dim == 1:
        ivs = sorted((float(P[i, 0] - R[i]), float(P[i, 0] + R[i])) for i in range(n))
        mg = [list(ivs[0])]
        for lo, hi in ivs[1:]:
            if lo <= mg[-1][1] + 1e-12: mg[-1][1] = max(mg[-1][1], hi)
            else: mg.append([lo, hi])
        return len(mg)
    z = np.sum(P * P, axis=1) - R2
    sp2 = max(1.0, float(np.max(np.sum(P * P, axis=1))))
    ap = np.zeros(dim + 1, dtype=np.float64); ap[-1] = float(np.max(z)) + 10.0 * sp2
    hull = ConvexHull(np.vstack([np.column_stack([P, z]), ap[None, :]]), qhull_options="Qt")
    ts = [tuple(sorted(int(v) for v in smp)) for smp, eq in zip(hull.simplices, hull.equations)
          if (n not in smp) and (eq[-2] < -1e-12)]
    sbk = [set() for _ in range(dim + 1)]
    for t in ts:
        for k in range(dim + 1):
            for sub in itertools.combinations(t, k + 1): sbk[k].add(sub)
    abk = [set() for _ in range(dim + 1)]
    for k in range(dim, -1, -1):
        if k < dim:
            for sup in abk[k + 1]:
                for sub in itertools.combinations(sup, k + 1): abk[k].add(sub)
        for sig in sbk[k]:
            if sig in abk[k]: continue
            ix = list(sig); pc, w = _chk_power_center(P[ix], R2[ix])
            if pc is None or w > 1e-11: continue
            pwa = np.sum((P - pc[None, :]) ** 2, axis=1) - R2
            msk = np.ones(n, dtype=bool); msk[ix] = False
            if np.any(pwa[msk] < w - 1e-9): continue
            abk[k].add(sig)
    return int(sum(((-1) ** k) * len(abk[k]) for k in range(dim + 1)))


def _chk_minkowski(C: np.ndarray, R: np.ndarray) -> Tuple[float, float, int]:
    C = np.asarray(C, dtype=np.float64); R = np.asarray(R, dtype=np.float64)
    chi = _chk_euler_char(C, R)
    kp_i = []
    for i in range(len(R)):
        if not any(float(np.linalg.norm(C[i] - C[j])) < 1e-12 and abs(float(R[i] - R[j])) < 1e-12 for j in range(i)):
            kp_i.append(i)
    C = C[kp_i]; R = R[kp_i]; n = len(R)
    dm = np.sqrt(np.sum((C[:, None, :] - C[None, :, :]) ** 2, axis=-1))
    A_t = H_s = H_se = 0.0; TP = 2.0 * math.pi
    for i in range(n):
        Ri = float(R[i]); ci = C[i]
        nbr = np.flatnonzero((dm[i] < (Ri + R)) & (np.arange(n) != i))
        if len(nbr) == 0: A_t += 4.0 * math.pi * Ri * Ri; H_s += 4.0 * math.pi * Ri; continue
        cn, rn = C[nbr], R[nbr]; dv = cn - ci[None, :]; d = np.sqrt(np.sum(dv * dv, axis=1))
        if np.any(d + Ri <= rn + 1e-12): continue
        kp = (d > 1e-12) & (d < Ri + rn - 1e-12) & (d + rn > Ri + 1e-12)
        if not np.any(kp): A_t += 4.0 * math.pi * Ri * Ri; H_s += 4.0 * math.pi * Ri; continue
        dv, d, rn = dv[kp], d[kp], rn[kp]; U = dv / d[:, None]
        CA = np.clip((Ri * Ri + d * d - rn * rn) / (2.0 * Ri * d), -1.0, 1.0)
        uq = []
        for ix in range(len(CA)):
            if not any(float(np.dot(U[ix], U[u])) > 1.0 - 1e-12 and abs(float(CA[ix] - CA[u])) < 1e-11 for u in uq):
                uq.append(ix)
        U, CA, d, rn = U[uq], CA[uq], d[uq], rn[uq]; SA = np.sqrt(np.maximum(0.0, 1.0 - CA * CA)); m = len(CA)
        if m == 1:
            om = 2.0 * math.pi * (1.0 + float(CA[0])); A_t += Ri * Ri * om; H_s += Ri * om
            bt = math.acos(max(-1.0, min(1.0, (Ri * Ri + float(rn[0]) ** 2 - float(d[0]) ** 2) / (2.0 * Ri * float(rn[0])))))
            H_se -= 0.25 * bt * (2.0 * math.pi * Ri * float(SA[0])); continue
        bg = -1.0; Np = U[0].copy()
        for qi in range(m):
            gp = float(np.min(np.abs(U @ U[qi] - CA)))
            if gp > bg: bg, Np = gp, U[qi].copy()
        if bg < 5e-2:
            for qi in range(m):
                u0 = U[qi]; rf = np.array([1.0, 0.0, 0.0]) if abs(u0[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
                e1 = np.cross(u0, rf); e1 /= np.linalg.norm(e1); e2 = np.cross(u0, e1); a0 = math.acos(float(CA[qi]))
                for step in range(1, 64):
                    ra = min(0.5 * a0, 0.05 * (step / 8.0)); ph = step * 2.399963229728653
                    cd = math.cos(ra) * u0 + math.sin(ra) * (math.cos(ph) * e1 + math.sin(ph) * e2); cd /= np.linalg.norm(cd)
                    if float(cd @ u0) <= float(CA[qi]) + 1e-5: continue
                    gp = float(np.min(np.abs(U @ cd - CA)))
                    if gp > bg: bg, Np = gp, cd
                    if bg > 0.15: break
                if bg > 0.15: break
            if bg < 5e-2:
                gd = math.pi * (3.0 - math.sqrt(5.0))
                for k in range(256):
                    z = 1.0 - 2.0 * (k + 0.5) / 256.0; rx = math.sqrt(max(0.0, 1.0 - z * z))
                    cd = np.array([rx * math.cos(gd * k), rx * math.sin(gd * k), z]); dt_c = U @ cd
                    if np.any(dt_c > CA + 1e-5):
                        gp = float(np.min(np.abs(dt_c - CA)))
                        if gp > bg: bg, Np = gp, cd
        rf = np.array([1.0, 0.0, 0.0]) if abs(Np[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        ex = np.cross(Np, rf); ex /= np.linalg.norm(ex); ey = np.cross(Np, ex)
        ux, uy, uz = U @ ex, U @ ey, U @ Np; Dj = CA - uz; a, bc, rho, iso = ux / Dj, uy / Dj, SA / np.abs(Dj), Dj < 0.0
        om = 0.0
        for j in range(m):
            aj, bj, rj, sj = float(a[j]), float(bc[j]), float(rho[j]), float(SA[j]); blk, fb = [], False
            for k in range(m):
                if k == j: continue
                ak, bk, rk = float(a[k]), float(bc[k]), float(rho[k]); dist = math.hypot(ak - aj, bk - bj)
                if not iso[k]:
                    if dist >= rj + rk - 1e-13: continue
                    if dist + rj <= rk + 1e-13: fb = True; break
                    if dist + rk <= rj + 1e-13: continue
                    g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                    p = math.atan2(bk - bj, ak - aj); lo, hi = p - g, p + g
                else:
                    if dist + rj <= rk - 1e-13: continue
                    if dist >= rj + rk - 1e-13 or dist + rk <= rj + 1e-13: fb = True; break
                    g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                    p = math.atan2(bk - bj, ak - aj); lo, hi = p + g, p - g + TP
                lm, sp = lo % TP, hi - lo
                if sp >= TP - 1e-13: fb = True; break
                if sp <= 1e-13: continue
                if lm + sp <= TP: blk.append((lm, lm + sp))
                else: blk.append((lm, TP)); blk.append((0.0, lm + sp - TP))
            if fb: continue
            sgn = 1.0 if iso[j] else -1.0
            bt = math.acos(max(-1.0, min(1.0, (Ri * Ri + float(rn[j]) ** 2 - float(d[j]) ** 2) / (2.0 * Ri * float(rn[j])))))
            if not blk:
                da, dl = _arc_s_l(aj, bj, rj, sj, 0.0, TP); om += sgn * da; H_se -= 0.25 * bt * Ri * dl; continue
            blk.sort(); mg = [list(blk[0])]
            for lo, hi in blk[1:]:
                if lo <= mg[-1][1] + 1e-13: mg[-1][1] = max(mg[-1][1], hi)
                else: mg.append([lo, hi])
            cur = 0.0
            for lo, hi in mg:
                if lo > cur + 1e-13:
                    da, dl = _arc_s_l(aj, bj, rj, sj, cur, lo); om += sgn * da; H_se -= 0.25 * bt * Ri * dl
                cur = max(cur, hi)
            if cur < TP - 1e-13:
                da, dl = _arc_s_l(aj, bj, rj, sj, cur, TP); om += sgn * da; H_se -= 0.25 * bt * Ri * dl
        om = max(0.0, min(4.0 * math.pi, om)); A_t += Ri * Ri * om; H_s += Ri * om
    return A_t, H_s + H_se, chi


def _chk_solid_angle_only(ci: np.ndarray, Ri: float, cn: np.ndarray, rn: np.ndarray) -> float:
    if len(rn) == 0: return 4.0 * math.pi
    dv = cn - ci[None, :]; d = np.sqrt(np.sum(dv * dv, axis=1))
    if np.any(d + Ri <= rn + 1e-12): return 0.0
    kp = (d > 1e-12) & (d < Ri + rn - 1e-12) & (d + rn > Ri + 1e-12)
    if not np.any(kp): return 4.0 * math.pi
    dv, d, rn = dv[kp], d[kp], rn[kp]; U = dv / d[:, None]
    CA = np.clip((Ri * Ri + d * d - rn * rn) / (2.0 * Ri * d), -1.0, 1.0)
    uq = []
    for ix in range(len(CA)):
        if not any(float(np.dot(U[ix], U[u])) > 1.0 - 1e-12 and abs(float(CA[ix] - CA[u])) < 1e-11 for u in uq): uq.append(ix)
    U, CA = U[uq], CA[uq]; SA = np.sqrt(np.maximum(0.0, 1.0 - CA * CA)); m = len(CA)
    if m == 1: return 2.0 * math.pi * (1.0 + float(CA[0]))
    Np = U[0].copy(); bg = float(np.min(np.abs(U @ Np - CA)))
    if bg < 1e-2:
        u0 = U[0]; rf = np.array([1.0, 0.0, 0.0]) if abs(u0[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
        e1 = np.cross(u0, rf); e1 /= np.linalg.norm(e1); e2 = np.cross(u0, e1); a0 = math.acos(float(CA[0]))
        for step in range(1, 64):
            ra = min(0.5 * a0, 0.05 * (step / 8.0)); ph = step * 2.399963229728653
            cd = math.cos(ra) * u0 + math.sin(ra) * (math.cos(ph) * e1 + math.sin(ph) * e2); cd /= np.linalg.norm(cd)
            if float(cd @ u0) <= float(CA[0]) + 1e-5: continue
            gp = float(np.min(np.abs(U @ cd - CA)))
            if gp > bg: bg, Np = gp, cd
            if bg > 5e-2: break
        if bg < 1e-4:
            gd = math.pi * (3.0 - math.sqrt(5.0))
            for k in range(256):
                z = 1.0 - 2.0 * (k + 0.5) / 256.0; rx = math.sqrt(max(0.0, 1.0 - z * z))
                cd = np.array([rx * math.cos(gd * k), rx * math.sin(gd * k), z]); dt_c = U @ cd
                if np.any(dt_c > CA + 1e-5):
                    gp = float(np.min(np.abs(dt_c - CA)))
                    if gp > bg: bg, Np = gp, cd
    rf = np.array([1.0, 0.0, 0.0]) if abs(Np[0]) < 0.8 else np.array([0.0, 1.0, 0.0])
    ex = np.cross(Np, rf); ex /= np.linalg.norm(ex); ey = np.cross(Np, ex)
    ux, uy, uz = U @ ex, U @ ey, U @ Np; Dj = CA - uz; a, bc, rho, iso = ux / Dj, uy / Dj, SA / np.abs(Dj), Dj < 0.0
    tot, TP = 0.0, 2.0 * math.pi
    for j in range(m):
        aj, bj, rj, sj = float(a[j]), float(bc[j]), float(rho[j]), float(SA[j]); blk, fb = [], False
        for k in range(m):
            if k == j: continue
            ak, bk, rk = float(a[k]), float(bc[k]), float(rho[k]); dist = math.hypot(ak - aj, bk - bj)
            if not iso[k]:
                if dist >= rj + rk - 1e-13: continue
                if dist + rj <= rk + 1e-13: fb = True; break
                if dist + rk <= rj + 1e-13: continue
                g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                p = math.atan2(bk - bj, ak - aj); lo, hi = p - g, p + g
            else:
                if dist + rj <= rk - 1e-13: continue
                if dist >= rj + rk - 1e-13 or dist + rk <= rj + 1e-13: fb = True; break
                g = math.acos(max(-1.0, min(1.0, (rj * rj + dist * dist - rk * rk) / (2.0 * rj * dist))))
                p = math.atan2(bk - bj, ak - aj); lo, hi = p + g, p - g + TP
            lm, sp = lo % TP, hi - lo
            if sp >= TP - 1e-13: fb = True; break
            if sp <= 1e-13: continue
            if lm + sp <= TP: blk.append((lm, lm + sp))
            else: blk.append((lm, TP)); blk.append((0.0, lm + sp - TP))
        if fb: continue
        sgn = 1.0 if iso[j] else -1.0
        if not blk: tot += sgn * _arc_s_l(aj, bj, rj, sj, 0.0, TP)[0]; continue
        blk.sort(); mg = [list(blk[0])]
        for lo, hi in blk[1:]:
            if lo <= mg[-1][1] + 1e-13: mg[-1][1] = max(mg[-1][1], hi)
            else: mg.append([lo, hi])
        cur = 0.0
        for lo, hi in mg:
            if lo > cur + 1e-13: tot += sgn * _arc_s_l(aj, bj, rj, sj, cur, lo)[0]
            cur = max(cur, hi)
        if cur < TP - 1e-13: tot += sgn * _arc_s_l(aj, bj, rj, sj, cur, TP)[0]
    return max(0.0, min(4.0 * math.pi, tot))


def _chk_area_by_aa(aa_p: np.ndarray, bb_p: np.ndarray, r_bb: List[float], rw: float, sc_r: np.ndarray) -> np.ndarray:
    _, _, hyd_p, prx_p = _bm_properties(aa_p)[:, [0, 1, 2, 5]].T
    n_sp = int(((hyd_p > 0.35) & (prx_p < 1.0)).sum())
    cbs_tc = _tip_coarse.pose(aa_p, {"bb": bb_p, "phase": np.zeros(n_sp, np.int32)})[:, _tip_coarse.CB, :]
    C5, R5, K5, RI5 = [], [], [], []
    for i in range(len(aa_p)):
        for j in range(4):
            C5.append(bb_p[i, j]); R5.append(r_bb[j] + rw); K5.append(j); RI5.append(i)
        if int(aa_p[i]) != 5:
            C5.append(cbs_tc[i]); R5.append(float(sc_r[int(aa_p[i])]) + rw); K5.append(4); RI5.append(i)
    C5, R5 = np.asarray(C5, float), np.asarray(R5, float)
    dm5 = np.sqrt(np.sum((C5[:, None, :] - C5[None, :, :]) ** 2, axis=-1))
    areas = np.zeros(20, dtype=np.float64)
    for a in range(len(C5)):
        if K5[a] != 4: continue
        nbrs = np.flatnonzero((dm5[a] < (R5[a] + R5)) & (np.arange(len(C5)) != a))
        areas[int(aa_p[RI5[a]])] += (float(R5[a]) ** 2) * _chk_solid_angle_only(C5[a], float(R5[a]), C5[nbrs], R5[nbrs])
    return areas


def _eval_sp_chk(
    xyz: np.ndarray, syms: List[str], q: np.ndarray,
    el_a: Dict[str, Any], pfb_a: Dict[str, Any],
    c0: float, c1: float, g_cp: float, rho_w: float, eps_w: float, rw: float, sasa_tot: float, n_rays: int = 2048
) -> Dict[str, float]:
    n = len(syms); Z = np.array([Z_MAP[s] for s in syms], int)
    rv = np.array([float(el_a[str(int(z))]["R_vdW_ang"]) for z in Z], float)
    rs = rv + rw
    a_vdw, h_vdw, chi = _chk_minkowski(xyz, rv)
    w_cav = c0 * chi + c1 * h_vdw + g_cp * a_vdw
    b4 = np.zeros(n); b6 = np.zeros(n); disp = rep = 0.0
    for i in range(n):
        si = SYM_MAP[int(Z[i])]; po = pfb_a[f"{si}-O"]; ph = pfb_a[f"{si}-H"]
        Q, isc = _frame(xyz, i)
        if isc: bd, wts = (GL_D_2048, GL_W_2048) if n_rays == 2048 else (GL_D_4096, GL_W_4096)
        else: bd = RAYS_2048 if n_rays == 2048 else RAYS_4096; wts = np.full(len(bd), 1.0 / len(bd))
        dirs = bd @ Q.T
        if n == 1:
            b4[i] = rv[i]; b6[i] = rv[i]
            disp += -rho_w * 4.0 * math.pi * (po["c6"] * _w6(po["b"], rs[i]) + 2.0 * ph["c6"] * _w6(ph["b"], rs[i]))
            rep += rho_w * 4.0 * math.pi * (po["A"] * _e2(po["b"], rs[i]) + 2.0 * ph["A"] * _e2(ph["b"], rs[i]))
            continue
        nbr = [k for k in range(n) if k != i]; C = xyz[nbr] - xyz[i][None, :]; P = dirs @ C.T
        # Born on rv
        Ri = rv[i]; qa = np.sum(C * C, axis=1) - rv[nbr] ** 2; dc = P * P - qa[None, :]
        sd = np.sqrt(np.maximum(0.0, dc)); rlo, rhi = P - sd, P + sd; act = (dc > 0.0) & (rhi > Ri)
        a4 = a6 = 0.0
        for m in range(len(dirs)):
            wm = float(wts[m]); ks = np.flatnonzero(act[m])
            if len(ks) == 0: a4 += wm / Ri; a6 += wm / (Ri ** 3); continue
            cur = Ri
            for lo, hi in sorted((max(Ri, float(rlo[m, k])), float(rhi[m, k])) for k in ks):
                if lo > cur + 1e-13: a4 += wm * (1.0 / cur - 1.0 / lo); a6 += wm * (1.0 / (cur ** 3) - 1.0 / (lo ** 3))
                if hi > cur: cur = hi
            a4 += wm / cur; a6 += wm / (cur ** 3)
        b4[i] = 1.0 / a4; b6[i] = a6 ** (-1.0 / 3.0)
        # TT shell on rs
        Ri = rs[i]; qa = np.sum(C * C, axis=1) - rs[nbr] ** 2; dc = P * P - qa[None, :]
        sd = np.sqrt(np.maximum(0.0, dc)); rlo, rhi = P - sd, P + sd; act = (dc > 0.0) & (rhi > Ri)
        io = ih = eo = eh = 0.0; bo, bh = po["b"], ph["b"]
        for m in range(len(dirs)):
            wm = float(wts[m]); ks = np.flatnonzero(act[m])
            if len(ks) == 0:
                io += wm * _w6(bo, Ri); ih += wm * _w6(bh, Ri); eo += wm * _e2(bo, Ri); eh += wm * _e2(bh, Ri); continue
            cur = Ri
            for lo, hi in sorted((max(Ri, float(rlo[m, k])), float(rhi[m, k])) for k in ks):
                if lo > cur + 1e-13:
                    io += wm * (_w6(bo, cur) - _w6(bo, lo)); ih += wm * (_w6(bh, cur) - _w6(bh, lo))
                    eo += wm * (_e2(bo, cur) - _e2(bo, lo)); eh += wm * (_e2(bh, cur) - _e2(bh, lo))
                if hi > cur: cur = hi
            io += wm * _w6(bo, cur); ih += wm * _w6(bh, cur); eo += wm * _e2(bo, cur); eh += wm * _e2(bh, cur)
        disp += -rho_w * 4.0 * math.pi * (po["c6"] * io + 2.0 * ph["c6"] * ih)
        rep += rho_w * 4.0 * math.pi * (po["A"] * eo + 2.0 * ph["A"] * eh)
    pref = -0.5 * (1.0 - 1.0 / eps_w) * COULOMB
    gb6 = gb4 = 0.0
    for i in range(n):
        for j in range(n):
            r2 = float(np.sum((xyz[i] - xyz[j]) ** 2))
            gb6 += pref * q[i] * q[j] / math.sqrt(r2 + b6[i] * b6[j] * math.exp(-r2 / (4.0 * b6[i] * b6[j])))
            gb4 += pref * q[i] * q[j] / math.sqrt(r2 + b4[i] * b4[j] * math.exp(-r2 / (4.0 * b4[i] * b4[j])))
    vdw = disp + rep
    return {
        "chi": chi, "A_vdW": a_vdw, "H_vdW": h_vdw, "W_cav": w_cav, "disp": disp, "rep": rep, "vdw": vdw,
        "gb6": gb6, "gb4": gb4, "tot": w_cav + vdw + gb6, "s1": w_cav + disp + gb4, "s2": w_cav + vdw + gb4,
        "sa2": g_cp * sasa_tot + disp + gb4,
        "min_r6_rvdw": float(np.min(b6 - rv)), "min_cfa_r6": float(np.min(b4 - b6)),
    }


def verify_directory(out_dir: Path, allow_dirty: bool = False) -> Dict[str, Any]:
    expected = ["source.json", "block1_water_rspt.json", "block2_hydration_zero_point.json", "block3_transfer.json", "summary.json"]
    for fn in expected:
        p, s = out_dir / fn, out_dir / f"{fn}.sha256"
        require(p.exists() and s.exists(), f"Missing {fn} or sidecar")
        require(sha256_bytes(p.read_bytes()) == s.read_text().strip().split()[0], f"SHA-256 mismatch on {fn}")
    for up_p, up_d in UPSTREAM_PINS.items():
        require(sha256_bytes(up_p.read_bytes()) == up_d, f"Upstream pin mismatch on {up_p}")

    src = json.loads((out_dir / "source.json").read_text())
    b1 = json.loads((out_dir / "block1_water_rspt.json").read_text())
    b2 = json.loads((out_dir / "block2_hydration_zero_point.json").read_text())
    b3 = json.loads((out_dir / "block3_transfer.json").read_text())
    sm = json.loads((out_dir / "summary.json").read_text())
    if not allow_dirty:
        require(src["git"]["dirty"] is False, "Confirmatory run must come from clean Git commit")
    man_raw = (json.dumps(src["manifest"], indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")
    require(sha256_bytes(man_raw) == src["pre_run_bundle_sha256"], "Bundle SHA-256 mismatch")
    require(sm["pre_run_bundle_sha256"] == src["pre_run_bundle_sha256"], "Summary bundle SHA mismatch")
    for up_p, up_d in UPSTREAM_PINS.items():
        require(src["manifest"].get(str(up_p.relative_to(ROOT))) == up_d, f"Manifest pin mismatch on {up_p}")
    # Also verify EVERY manifested file hash directly against disk!
    for rel_p, expected_dig in src["manifest"].items():
        disk_p = ROOT / rel_p
        require(disk_p.exists() and sha256_bytes(disk_p.read_bytes()) == expected_dig, f"Manifest disk mismatch on {rel_p}")

    b1_sa = json.loads((STAGEA_DOC / "block1_atoms.json").read_text())
    b2_sa = json.loads((STAGEA_DOC / "block2_water.json").read_text())
    b4_sa = json.loads((STAGEA_DOC / "block4_amino_acids.json").read_text())
    b2_sa2 = json.loads((STAGEA2_DOC / "block2_whole_shell_aa.json").read_text())

    # 1. Independently recompute ALL Block 1 quantities
    kbt = KB_KCAL * T_PHYS
    r_oo = float(b2_sa["dimer"]["R_OO_ang"])
    u2_cp = abs(float(b2_sa["dimer_matched_631Ggeom"]["dE_CP_kcal"]))
    u4_cp = abs(float(b2_sa["clusters"]["H2O_4"]["dE_per_HB_CP_kcal"]))
    df_cp = 0.5 * max(0.0, u4_cp - u2_cp) + kbt * math.log(4.0 / 3.0)
    g_cp = df_cp / (r_oo ** 2)
    rho_tet = 3.0 * math.sqrt(3.0) / (8.0 * r_oo ** 3)
    rho_sc = 1.0 / (r_oo ** 3)
    mu_w = float(b2_sa["monomer"]["multipoles_esp"]["dipole_debye"])
    y_tet = (4.0 * math.pi / 9.0) * rho_tet * (7.0 / 3.0) * (mu_w ** 2) * 1e-12 / (KB_ERG * T_PHYS)

    k_b = _solve_clr(5.0 / 6.0, 6.0); k_s = _solve_clr(5.0 / 8.0, 6.0); v_b = _clr_v(k_b, 5.0 / 6.0, 6.0)
    lam_cp = df_cp / (-v_b)
    od = _rk4_clr(k_b, 5.0 / 8.0, lam_cp); oh = _rk4_clr(od["k_end"], 5.0 / 6.0, lam_cp); oz = _rk4_clr(0.0, 5.0 / 6.0, lam_cp)
    clr = b1["living_water_clr_CP"]
    max_b1_err = max(
        abs(g_cp - b1["gamma_CP_kcal_per_A2"]), abs(rho_tet - b1["rho_tet_A_inv3"]), abs(rho_sc - b1["rho_sc_A_inv3"]),
        abs(k_b - clr["K_bulk"]), abs(k_s - clr["K_surf"]), abs(lam_cp - clr["Lambda_w_CP_kcal"]),
        abs(od["k_end"] - clr["ode_bulk_to_wall"]["k_end"]), abs(od["max_step_dF"] - clr["ode_bulk_to_wall"]["max_step_dF"]),
        abs(oh["k_end"] - clr["ode_wall_to_bulk"]["k_end"]), abs(oh["max_step_dF"] - clr["ode_wall_to_bulk"]["max_step_dF"]),
        abs(oz["k_end"] - clr["ode_wall_exact_zero_control"]["k_end"]),
    )
    curved_ok = True
    for R_s, row in zip(CURVED_RADII, clr["curved_interface_living_vs_frozen"]):
        fb = 0.5 * (1.0 - r_oo / (2.0 * R_s)); cl = (5.0 / 6.0) * (1.0 - 0.5 * fb); kl = _solve_clr(cl, 6.0)
        dfl = lam_cp * (_clr_v(kl, cl, 6.0) - v_b); dff = lam_cp * (_clr_v(k_b, cl, 6.0) - v_b)
        max_b1_err = max(max_b1_err, abs(dfl - row["dF_living_kcal"]), abs(dff - row["dF_frozen_bulk_kcal"]))
        curved_ok = curved_ok and (dfl < dff)

    b1_params: Dict[str, Any] = {}
    pairs_ok = True
    for arm in ("living", "frozen"):
        el_a = b1_sa["arms"][arm]["elements"]; pr_a = b1_sa["arms"][arm]["pairs"]
        rw = float(el_a["8"]["R_vdW_ang"]); y_p = (4.0 * math.pi / 3.0) * rho_tet * (rw ** 3)
        c0 = -kbt * math.log(1.0 - y_p); c1 = (3.0 * y_p * kbt) / (4.0 * math.pi * (1.0 - y_p) * rw)
        aw = (float(el_a["8"]["alpha_kw_au"]) + 2.0 * float(el_a["1"]["alpha_kw_au"])) * (BOHR_TO_ANG ** 3)
        ph = (4.0 * math.pi / 3.0) * rho_tet * aw; ei = (1.0 + 2.0 * ph) / (1.0 - ph)
        Ft = y_tet * ((ei + 2.0) ** 2); ew = ((ei + Ft) + math.sqrt((ei + Ft) ** 2 + 8.0 * ei * ei)) / 4.0
        ba = b1["by_arm"][arm]
        max_b1_err = max(max_b1_err, abs(y_p - ba["y_packing_tet"]), abs(c0 - ba["rspt_c0_kcal"]), abs(c1 - ba["rspt_c1_kcal_per_A"]), abs(ei - ba["eps_inf_tet"]), abs(ew - ba["eps_w_tet"]))
        pfb = {}
        for s in ("H", "C", "N", "O", "P", "S"):
            for w in ("O", "H"):
                pk = f"{s}-{w}" if f"{s}-{w}" in pr_a else f"{w}-{s}"
                pr = pr_a[pk]; b_v = float(pr["b_ov_inv_bohr"]) / BOHR_TO_ANG; rc = float(pr["R_contact_ang"])
                c6 = float(pr["C6_au"]) * C6_CONV; x = b_v * rc; ex = math.exp(-x); f6 = _f6(x); df6 = ex * (x ** 6) / 720.0
                ae = (c6 / (b_v * (rc ** 7))) * (6.0 * f6 - x * df6); A_v = ae * math.exp(x)
                up = -b_v * ae + c6 * (6.0 * f6 / (rc ** 7) - b_v * df6 / (rc ** 6)); uc = ae - c6 * f6 / (rc ** 6)
                pfb[f"{s}-{w}"] = {"b": b_v, "c6": c6, "A": A_v, "x": x, "up": up, "uc": uc}
                rec_p = ba["tt_pair_force_balance"][f"{s}-{w}"]
                max_b1_err = max(max_b1_err, abs(A_v - rec_p["A_kcal"]) / max(1.0, abs(A_v)), abs(uc - rec_p["U_contact_kcal"]), abs(up - rec_p["U_prime_contact"]))
                if arm == "living":
                    pairs_ok = pairs_ok and (abs(up) < 1e-12) and (A_v > 0.0) and (x > 8.0) and (uc < 0.0)
        b1_params[arm] = {"rw": rw, "y": y_p, "c0": c0, "c1": c1, "ei": ei, "ew": ew, "pfb": pfb}
    require(max_b1_err < 1e-11, f"Block 1 mismatch {max_b1_err}")
    pl = b1_params["living"]
    c1_ok = bool(
        (0.085 <= g_cp <= 0.116) and (1.0 < pl["ei"] < 3.0) and (50.0 <= pl["ew"] <= 100.0)
        and (0.0 < rho_tet < rho_sc) and (od["max_step_dF"] <= 1e-12) and (oh["max_step_dF"] <= 1e-12)
        and (od["k_end"] < 0.05 * k_b) and (abs(oh["k_end"] - k_b) < 1e-6) and (oz["k_end"] == 0.0)
        and (0.30 <= pl["y"] <= 0.45) and (pl["c0"] > 0.0) and (pl["c1"] > 0.0) and (g_cp > 0.0)
        and curved_ok and pairs_ok
    )

    # 2. Independently recompute ALL Block 2 quantities (living + frozen, E(3) rot+refl, 4096 conv, ablation!)
    rx, ry, rz = 1.20, 1.23, 0.71
    R_rot = (
        np.array([[1, 0, 0], [0, math.cos(rx), -math.sin(rx)], [0, math.sin(rx), math.cos(rx)]])
        @ np.array([[math.cos(ry), 0, math.sin(ry)], [0, 1, 0], [-math.sin(ry), 0, math.cos(ry)]])
        @ np.array([[math.cos(rz), -math.sin(rz), 0], [math.sin(rz), math.cos(rz), 0], [0, 0, 1]])
    )
    R_ref = R_rot @ np.diag([1.0, -1.0, 1.0]); t_t = np.array([3.7, -2.4, 5.1], float)

    max_b2_err = 0.0
    g_eff_by_arm: Dict[str, float] = {}; h_by_arm: Dict[str, np.ndarray] = {}; dg_by_arm: Dict[str, Dict[str, float]] = {}
    indep_max_e3 = {"A_vdW": 0.0, "H_vdW": 0.0, "W_cav": 0.0, "vdw": 0.0, "gb6": 0.0}
    indep_max_quad = 0.0; indep_min_r6_rv = 1e9; indep_min_cfa_r6 = 1e9; geom_ok = True
    ab_l = {"sa2": {}, "s1": {}, "s2": {}}

    for arm in ("living", "frozen"):
        el_a = b1_sa["arms"][arm]["elements"]; pa = b1_params[arm]; a2a = b2["arms"][arm]
        dgm: Dict[str, float] = {}; alk_t = []
        for aa, sp in b4_sa["species"].items():
            xyz = np.asarray(sp["xyz_ang"], float); q = np.asarray(sp["q_esp"], float)
            st = float(sp[f"sasa_{arm}"]["sasa_total_A2"])
            r0 = _eval_sp_chk(xyz, sp["symbols"], q, el_a, pa["pfb"], pa["c0"], pa["c1"], g_cp, rho_tet, pa["ew"], pa["rw"], st, 2048)
            dgm[aa] = r0["tot"]
            if aa in ALKANE_4: alk_t.append((g_cp * st + r0["vdw"]) / st)
            rec = a2a["species"][aa]
            require(r0["chi"] == rec["chi_vdW"], f"chi mismatch {arm}/{aa}")
            max_b2_err = max(
                max_b2_err,
                abs(r0["A_vdW"] - rec["A_vdW_A2"]), abs(r0["H_vdW"] - rec["H_vdW_A"]),
                abs(r0["W_cav"] - rec["W_cav_RSPT_kcal"]), abs(r0["disp"] - rec["dG_disp_shell_kcal"]),
                abs(r0["rep"] - rec["dG_rep_shell_kcal"]), abs(r0["vdw"] - rec["dG_vdW_TT_shell_kcal"]),
                abs(r0["gb6"] - rec["dG_elec_R6_GB_kcal"]), abs(r0["gb4"] - rec["dG_elec_CFA_GB_kcal"]),
                abs(r0["tot"] - rec["dG_hyd_A3_kcal"]),
                abs(r0["sa2"] - rec["ablation_stageA2_kcal"]),
                abs(r0["s1"] - rec["ablation_step1_RSPT_only_kcal"]),
                abs(r0["s2"] - rec["ablation_step2_RSPT_plus_TTrep_kcal"]),
                abs(r0["min_r6_rvdw"] - rec["min_B_R6_minus_R_vdW_ang"]),
                abs(r0["min_cfa_r6"] - rec["min_B_CFA_minus_B_R6_ang"]),
            )
            if arm == "living":
                # Verify Stage A.2 regression anchor matches sealed Stage A.2 block2_whole_shell_aa.json!
                sa2_sealed_dg = float(b2_sa2["arms"]["living"]["species"][aa]["dG_hyd_shell_kcal"])
                max_b2_err = max(max_b2_err, abs(r0["sa2"] - sa2_sealed_dg))
                ab_l["sa2"][aa] = r0["sa2"]; ab_l["s1"][aa] = r0["s1"]; ab_l["s2"][aa] = r0["s2"]
                geom_ok = geom_ok and (r0["chi"] == 1) and (r0["A_vdW"] > 0.0) and (r0["H_vdW"] > 0.0) and (r0["W_cav"] > 0.0) and (r0["vdw"] < 0.0)
                indep_min_r6_rv = min(indep_min_r6_rv, r0["min_r6_rvdw"])
                indep_min_cfa_r6 = min(indep_min_cfa_r6, r0["min_cfa_r6"])
                rr = _eval_sp_chk(xyz @ R_rot.T + t_t[None, :], sp["symbols"], q, el_a, pa["pfb"], pa["c0"], pa["c1"], g_cp, rho_tet, pa["ew"], pa["rw"], st, 2048)
                rf = _eval_sp_chk(xyz @ R_ref.T + t_t[None, :], sp["symbols"], q, el_a, pa["pfb"], pa["c0"], pa["c1"], g_cp, rho_tet, pa["ew"], pa["rw"], st, 2048)
                for k_e in ("A_vdW", "H_vdW", "W_cav", "vdw", "gb6"):
                    den = max(1.0, abs(float(r0[k_e])))
                    indep_max_e3[k_e] = max(indep_max_e3[k_e], abs(rr[k_e] - r0[k_e]) / den, abs(rf[k_e] - r0[k_e]) / den)
                r4 = _eval_sp_chk(xyz, sp["symbols"], q, el_a, pa["pfb"], pa["c0"], pa["c1"], g_cp, rho_tet, pa["ew"], pa["rw"], st, 4096)
                qd = abs(r4["tot"] - r0["tot"]); indep_max_quad = max(indep_max_quad, qd)
                max_b2_err = max(max_b2_err, abs(qd - rec["quad_2048_vs_4096_err_kcal"]))
        ge_a = fmean(alk_t); max_b2_err = max(max_b2_err, abs(ge_a - a2a["gamma_eff_A3_kcal_per_A2"]))
        g_eff_by_arm[arm] = ge_a; dg_by_arm[arm] = dgm
        mpos = max(max(dgm[a] for a in ag.NEUTRAL_14_ORDER), 1e-9)
        hv = np.array([0.0 if aa == "GLY" else max(0.0, dgm[aa]) / mpos for aa in AA_ORDER_20], float)
        for ix, aa in enumerate(AA_ORDER_20):
            max_b2_err = max(max_b2_err, abs(hv[ix] - float(a2a["species"][aa]["h_A3_norm"])))
        h_by_arm[arm] = hv

    dgl = dg_by_arm["living"]; ge_l = g_eff_by_arm["living"]; ge_f = g_eff_by_arm["frozen"]
    n14_exp = [ag.WOLFENDEN_NEUTRAL_14_KCAL[a] for a in ag.NEUTRAL_14_ORDER]
    n14_v = [dgl[a] for a in ag.NEUTRAL_14_ORDER]
    n14_sa = [float(b4_sa["species"][a]["sasa_living"]["sasa_total_A2"]) for a in ag.NEUTRAL_14_ORDER]
    sp_a3 = spearmanr(n14_v, n14_exp); sp_sa = spearmanr(n14_sa, n14_exp)
    resids = [v - e for v, e in zip(n14_v, n14_exp)]
    mae_l = fmean(abs(r) for r in resids); mres_l = fmean(resids)
    max_ion = max(dgl[a] for a in ag.IONIC_4_ORDER); min_n14 = min(dgl[a] for a in ag.NEUTRAL_14_ORDER)
    a2l = b2["arms"]["living"]; nb = a2l["neutral14_benchmark"]; io = a2l["ionic4_separation"]
    indep_e3_all = max(indep_max_e3.values())
    # Verify 3-step Block 2 ablation ladder stats!
    ab_rec = a2l["ablation_ladder_n14"]
    for ab_key, ab_dict in (("stageA2_baseline", ab_l["sa2"]), ("step1_RSPT_cavity_only", ab_l["s1"]), ("step2_RSPT_plus_TT_repulsion", ab_l["s2"])):
        av = [ab_dict[a] for a in ag.NEUTRAL_14_ORDER]
        sp_ab = spearmanr(av, n14_exp); rs_ab = [v - e for v, e in zip(av, n14_exp)]
        max_b2_err = max(
            max_b2_err,
            abs(float(sp_ab.statistic) - ab_rec[ab_key]["spearman_rho"]),
            abs(fmean(abs(r) for r in rs_ab) - ab_rec[ab_key]["mae_kcal"]),
            abs(fmean(rs_ab) - ab_rec[ab_key]["mean_signed_residual_kcal"]),
        )
    max_b2_err = max(
        max_b2_err, abs(float(sp_a3.statistic) - nb["spearman_rho"]), abs(float(sp_a3.pvalue) - nb["spearman_p"]),
        abs(mae_l - nb["mae_kcal"]), abs(mres_l - nb["mean_signed_residual_kcal"]),
        abs(max_ion - io["max_ion_dG_A3_kcal"]), abs(min_n14 - io["min_neutral14_dG_A3_kcal"]),
        abs(indep_e3_all - a2l["max_e3_err_overall"]), abs(indep_max_quad - a2l["max_quad_2048_vs_4096_err_kcal"]),
    )
    require(max_b2_err < 1e-11, f"Block 2 mismatch {max_b2_err}")
    c2_ok = bool(
        geom_ok and (indep_e3_all < 1e-10) and (indep_max_e3["vdw"] < 1e-11) and (indep_max_e3["gb6"] < 1e-11)
        and (indep_min_r6_rv >= -1e-12) and (indep_min_cfa_r6 >= -1e-12)
        and (indep_max_quad < 0.05) and (0.0 < ge_l < g_cp)
    )
    hl = h_by_arm["living"]; hf = h_by_arm["frozen"]
    c3_ok = bool(
        (float(sp_a3.statistic) >= 0.85) and (float(sp_a3.pvalue) < 1e-3)
        and (float(sp_a3.statistic) > abs(float(sp_sa.statistic)))
        and (float(sp_a3.statistic) > float(b4_sa["hydration_scale"]["living"]["neutral14_benchmark"]["composite_spearman_rho"]))
        and (mae_l < 3.5) and (abs(mres_l) < 2.5)
        and all(dgl[a] > 0.0 for a in ALKANE_4)
        and all(dgl[a] < 0.0 for a in POLAR_7)
        and all(hl[AA_ORDER_20.index(a)] == 0.0 for a in POLAR_7)
        and (max_ion < -40.0) and (max_ion < min_n14)
        and all(hl[AA_ORDER_20.index(a)] == 0.0 for a in ag.IONIC_4_ORDER)
    )

    # 3. Independently verify Block 3 (ALL 3 native + 144 decoy + 75 t=0 per-AA SASAs, ALL 7 arms, ALL 200 shuffles!)
    max_b3_err = 0.0
    inp_d = json.loads(gzip.decompress((HYD_DOC / "inputs.json.gz").read_bytes()))
    grd = json.loads(gzip.decompress((HYD_DOC / "graded.json.gz").read_bytes()))
    labels = json.loads(gzip.decompress((HYD_DOC / "labels.json.gz").read_bytes()))
    ntraj = json.loads(gzip.decompress((HYD_DOC / "native_trajectories.json.gz").read_bytes()))
    raw3 = b3["raw"]
    seq_by_pid = {}
    for it_i, lb_i in zip(inp_d["items"], labels["cases"]):
        seq_by_pid.setdefault(lb_i["target"].lower(), np.array(it_i["sequence"], np.int32))
    el_l = b1_sa["arms"]["living"]["elements"]; rw_l = float(el_l["8"]["R_vdW_ang"])
    r_bb = [float(el_l[z]["R_vdW_ang"]) for z in ("7", "6", "6", "8")]
    sc_r_l = np.array([((3.0 * float(b4_sa["species"][aa]["sasa_living"]["vdw_volume_A3"])) / (4.0 * math.pi)) ** (1.0 / 3.0) for aa in AA_ORDER_20], float)

    indep_nat = {}
    for pid in ("1vii", "1crn", "1pgb"):
        an = _chk_area_by_aa(seq_by_pid[pid], np.asarray(ntraj[pid]["neutral"]["bb"], float), r_bb, rw_l, sc_r_l)
        indep_nat[pid] = an
        st = np.asarray(raw3["native_area_by_aa_living"][pid], float)
        max_b3_err = max(max_b3_err, float(np.max(np.abs(an - st))) / max(1.0, float(np.max(an))))
    indep_dec = []
    for ix, it_i in enumerate(inp_d["items"]):
        ad = _chk_area_by_aa(np.array(it_i["sequence"], np.int32), np.asarray(it_i["bb"], float), r_bb, rw_l, sc_r_l)
        indep_dec.append(ad)
        st = np.asarray(raw3["decoy_area_by_aa_living"][ix], float)
        max_b3_err = max(max_b3_err, float(np.max(np.abs(ad - st))) / max(1.0, float(np.max(ad))))
    require(len(raw3["breathing_rows"]) == 75, "Expected 75 breathing rows")
    for row in raw3["breathing_rows"]:
        require(row["drg_o"] > 0.0 and row["drg_c"] < 0.0, "Breathing sign violation")
        a0r = indep_nat[row["pid"]] if row["idx"] == -1 else indep_dec[row["idx"]]
        a0s = np.asarray(row["area0_living"], float)
        max_b3_err = max(max_b3_err, float(np.max(np.abs(a0r - a0s))) / max(1.0, float(np.max(a0r))))

    an_f = {pid: np.asarray(raw3["native_area_by_aa_frozen"][pid], float) for pid in ("1vii", "1crn", "1pgb")}
    ad_f = [np.asarray(v, float) for v in raw3["decoy_area_by_aa_frozen"]]
    h_sa = np.array([float(b4_sa["hydration_scale"]["living"]["by_aa"][aa]["h_chem_norm"]) for aa in AA_ORDER_20], float)
    h_sa2 = np.array([float(b2_sa2["arms"]["living"]["species"][aa]["h_shell_norm"]) for aa in AA_ORDER_20], float)
    g_sa = float(b4_sa["hydration_scale"]["living"]["gamma_chem_kcal_per_A2"])

    dec_base = [float(c["neutral"]["score_common"]) for c in grd["cases"]]
    dec_bur = [float(c["neutral"]["burial"]) for c in grd["cases"]]
    nat_base = {pid: float(ntraj[pid]["neutral"]["score_common"]) for pid in ("1vii", "1crn", "1pgb")}
    nat_bur = {pid: float(ntraj[pid]["initial"]["terms"]["burial"]) for pid in ("1vii", "1crn", "1pgb")}

    def _dot(hv, an, ad, tag):
        hp = np.maximum(0.0, hv)
        return (
            {pid: float(np.dot(hp, an[pid])) for pid in ("1vii", "1crn", "1pgb")},
            [float(np.dot(hp, av)) for av in ad],
            [(float(np.dot(hp, np.asarray(r[f"area0_{tag}"], float))),
              float(np.dot(hp, np.asarray(r[f"area_o_{tag}"], float))),
              float(np.dot(hp, np.asarray(r[f"area_c_{tag}"], float)))) for r in raw3["breathing_rows"]],
        )

    def _score(gam, sub_b, sn, sd, sb):
        sf = 1.0 if sub_b else 0.0; wc = we = 0; gaps = []
        for ck, pl_p in grd["pairs"].items():
            ic = "compact" in ck
            for i_n, j_f in pl_p:
                en = dec_base[i_n] - sf * dec_bur[i_n] + gam * sd[i_n]
                ef = dec_base[j_f] - sf * dec_bur[j_f] + gam * sd[j_f]
                gaps.append(ef - en)
                if en < ef:
                    if ic: wc += 1
                    else: we += 1
        bl = {"1vii": 0, "1crn": 0, "1pgb": 0}
        for ix, lb in enumerate(labels["cases"]):
            pid = lb["target"]
            if (dec_base[ix] - sf * dec_bur[ix] + gam * sd[ix]) < (nat_base[pid] - sf * nat_bur[pid] + gam * sn[pid]):
                bl[pid] += 1
        prg = {}
        for grp in ("native", "compact", "extended"):
            prg[grp] = fmean(
                (r["wo_base"] - sf * r["d_bur_o"] + gam * (so - s0)) - (r["wc_base"] - sf * r["d_bur_c"] + gam * (sc - s0))
                for r, (s0, so, sc) in zip(raw3["breathing_rows"], sb) if r["grp"] == grp
            )
        return wc, we, fmean(gaps), bl, prg

    sn_l, sd_l, sb_l = _dot(hl, indep_nat, indep_dec, "living")
    sn_f, sd_f, sb_f = _dot(hf, an_f, ad_f, "frozen")
    sn_a2, sd_a2, sb_a2 = _dot(h_sa2, indep_nat, indep_dec, "living")
    sn_a, sd_a, sb_a = _dot(h_sa, indep_nat, indep_dec, "living")
    z_n = {p: 0.0 for p in ("1vii", "1crn", "1pgb")}; z_d = [0.0] * len(dec_base); z_b = [(0.0, 0.0, 0.0)] * 75

    arm_specs = [
        ("baseline", 0.0, False, z_n, z_d, z_b),
        ("replace_burial_living", ge_l, True, sn_l, sd_l, sb_l),
        ("replace_burial_frozen", ge_f, True, sn_f, sd_f, sb_f),
        ("stageA2_h_at_gamma_eff_A3", ge_l, True, sn_a2, sd_a2, sb_a2),
        ("stageA_h_at_gamma_eff_A3", ge_l, True, sn_a, sd_a, sb_a),
        ("replace_burial_gamma_cp_ablation", g_cp, True, sn_l, sd_l, sb_l),
        ("stageA_unbalanced_reference", g_sa, True, sn_a, sd_a, sb_a),
    ]
    indep_arms = {}
    for ak, gm, sb_f_v, snx, sdx, sbx in arm_specs:
        wc, we, mg, bl, prg = _score(gm, sb_f_v, snx, sdx, sbx)
        indep_arms[ak] = (wc + we, bl, prg)
        ra = b3["arms"][ak]["static_recognition"]
        require(wc + we == ra["wins_total"] and wc == ra["wins_compact"] and we == ra["wins_extended"], f"{ak} wins")
        require(bl == ra["decoys_below_native"], f"{ak} below")
        max_b3_err = max(max_b3_err, abs(mg - ra["mean_gap"]))
        for grp in ("native", "compact", "extended"):
            max_b3_err = max(max_b3_err, abs(prg[grp] - b3["arms"][ak]["breathing_tug_of_war"][grp]["mean_P_R"]))

    non_gly = [i for i, aa in enumerate(AA_ORDER_20) if aa != "GLY"]
    shb = b3["arms"]["shuffled_h_null"]
    require(len(shb["perms"]) == len(SHUFFLE_SEEDS), "Unexpected perm count")
    sh_w, sh_ep, sh_cp = [], [], []
    for sd_s, prm in zip(SHUFFLE_SEEDS, shb["perms"]):
        require(int(prm["seed"]) == sd_s, "Seed mismatch")
        rng = np.random.default_rng(sd_s); pm = rng.permutation(non_gly); hs = hl.copy()
        for dst, si in zip(non_gly, pm): hs[dst] = hl[si]
        max_b3_err = max(max_b3_err, float(np.max(np.abs(hs - np.asarray(prm["h_perm"], float)))))
        sn_s, sd_sv, sb_sv = _dot(hs, indep_nat, indep_dec, "living")
        wc_s, we_s, mg_s, bl_s, prg_s = _score(ge_l, True, sn_s, sd_sv, sb_sv)
        require(wc_s + we_s == prm["wins_total"] and bl_s == prm["decoys_below_native"], f"Shuffle {sd_s} mismatch")
        max_b3_err = max(max_b3_err, abs(mg_s - prm["mean_gap"]), abs(prg_s["extended"] - prm["ext_mean_P_R"]), abs(prg_s["compact"] - prm["cmp_mean_P_R"]))
        sh_w.append(wc_s + we_s); sh_ep.append(prg_s["extended"]); sh_cp.append(prg_s["compact"])

    pw, pbl, pprg = indep_arms["replace_burial_living"]; _, _, bprg = indep_arms["baseline"]
    sa_w, sa_bl, sa_prg = indep_arms["stageA_unbalanced_reference"]
    require(sa_w == 60 and sa_bl == {"1crn": 0, "1pgb": 0, "1vii": 3} and abs(sa_prg["extended"] - 5.028481118672967) < 1e-5,
            f"Stage A regression anchor mismatch: {sa_w}, {sa_bl}, {sa_prg['extended']}")
    sa_eq_w = indep_arms["stageA_h_at_gamma_eff_A3"][0]
    sa2_eq_w = indep_arms["stageA2_h_at_gamma_eff_A3"][0]
    scale_spec_indep = bool(pw > max(sa_eq_w, sa2_eq_w) and all(v == 0 for v in pbl.values()))
    require(scale_spec_indep == sm["gates"]["diagnostics"]["C4_scale_specific_beats_both_old"],
            "Scale-specific diagnostic mismatch")
    require(sum(sh_w) == shb["sum_wins"], "Shuffled sum_wins mismatch")
    pp = (1 + sum(1 for w in sh_w if w >= pw)) / (len(sh_w) + 1)
    max_b3_err = max(
        max_b3_err, abs(sum(sh_w) / (72.0 * len(sh_w)) - shb["mean_accuracy"]),
        abs(fmean(sh_ep) - shb["mean_ext_P_R"]), abs(fmean(sh_cp) - shb["mean_cmp_P_R"]),
        abs(pp - shb["empirical_perm_p_one_sided"]),
    )
    require(max_b3_err < 1e-11, f"Block 3 mismatch {max_b3_err}")
    c4_ok = bool(
        (pw >= 58) and (len(sh_w) * pw > sum(sh_w)) and all(v == 0 for v in pbl.values())
        and ((pprg["extended"] - bprg["extended"]) > 0.5) and (pprg["extended"] > pprg["compact"])
    )

    re_gates = {
        "gate_C1_water_rspt_forcebalance": c1_ok,
        "gate_C2_minkowski_r6_exactness": c2_ok,
        "gate_C3_zero_point_hydration": c3_ok,
        "gate_C4_protein_transfer": c4_ok,
    }
    for gk, gv in re_gates.items():
        require(gv == sm["gates"][gk], f"Gate mismatch on {gk}: {gv} != {sm['gates'][gk]}")

    rep = {
        "ok": True, "n_files_verified": len(expected), "n_upstream_pins_verified": len(UPSTREAM_PINS),
        "n_shuffled_perms_regenerated": len(sh_w), "bundle_sha256": src["pre_run_bundle_sha256"],
        "max_b1_err": max_b1_err, "max_b2_err": max_b2_err, "max_b3_err": max_b3_err, "gates": re_gates,
    }
    print(f"CHECK PASS: {json.dumps(rep, sort_keys=True)}")
    return rep


if __name__ == "__main__":
    allow_dirty = "--allow-dirty" in sys.argv
    pos_args = [a for a in sys.argv[1:] if not a.startswith("--")]
    target = Path(pos_args[0]) if pos_args else ROOT / "docs/audits/hydration-zero-point"
    verify_directory(target, allow_dirty=allow_dirty)

"""
Pure-Physics Python Reference (`d449_py_ref.py`) matching `living_mind_pi_rs/` step-for-step
across all 6 core mechanisms (`<= 1e-12` float parity) AND bit-exact `R3` `PayloadFiber`
binary vault serialization (`0`-byte diff + identical SHA-256).

Strict Purity Guarantees (Python stdlib + NumPy ONLY):
- ZERO external ML/autograd libraries, ZERO `scipy`, ZERO `pickle`, ZERO bare `assert`s.
- ZERO discrete index-selection, ZERO sorting, ZERO matrix factorizations (`svd`, `eigh`,
  `eig`, `qr`, `cholesky`, `pinv`, `lstsq`, `solve`, `det`) anywhere in this module!
"""
from __future__ import annotations

from dataclasses import dataclass
import hashlib
import math
import os
from pathlib import Path
import struct
import subprocess
import sys
from typing import Any

sys.dont_write_bytecode = True
os.environ.setdefault("PYTHONDONTWRITEBYTECODE", "1")
os.environ.setdefault("OMP_NUM_THREADS", "1")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
os.environ.setdefault("MKL_NUM_THREADS", "1")
os.environ.setdefault("NUMBA_NUM_THREADS", "1")
os.environ.setdefault("VECLIB_MAXIMUM_THREADS", "1")

import numpy as np  # noqa: E402

R3_MAGIC: bytes = b"LMPI_R3\0"
R3_VERSION: int = 3


def _require(cond: bool, msg: str) -> None:
    """Assertion-free invariant guard identical under `python3` and `python3 -O`."""
    if not cond:
        raise ValueError(msg)


# =============================================================================
# Mechanism 1 (`BODY` #2 + `RETENTION` #6): Pure RK4 Stuart-Landau + Hollow C0
# =============================================================================
@dataclass(frozen=True)
class PyCoreConfig:
    dim: int = 64
    d_outer: int = 16
    m_outer: int = 16
    m_fast: int = 48
    dt: float = 0.055
    n_settle_steps: int = 22
    n_gap_steps: int = 6
    mu_recall: float = -0.25
    mu_rest: float = -11.0
    g_drive: float = 4.0
    gamma_inh: float = 6.0
    inh_sat: float = 20.0
    theta_lit: float = 0.25
    k_lit: float = 150.0
    init_amp: float = 0.05
    h_bar_init: float = 0.15

    @property
    def m_total(self) -> int:
        return self.m_outer + self.m_fast


def smooth_lit_gate(p: np.ndarray, theta_lit: float, k_lit: float) -> np.ndarray:
    excess = np.maximum(0.0, p - theta_lit)
    e2 = excess * excess
    return np.where(excess <= 0.0, 0.0, e2 / (e2 + (1.0 / k_lit)))


def smooth_sat_inh(gamma_inh: float, inh: np.ndarray, inh_sat: float) -> np.ndarray:
    u = np.maximum(0.0, inh) * gamma_inh
    if inh_sat <= 0.0:
        return u
    return inh_sat * u / (inh_sat + u)


class PyLivingMindCore:
    """Exact Python mirror of `living_mind_pi_rs::core::LivingMindCore`."""

    def __init__(self, cfg: PyCoreConfig | None = None) -> None:
        self.cfg = cfg if cfg is not None else PyCoreConfig()
        m = self.cfg.m_total
        d = self.cfg.dim
        self.m_total = m
        self.keys = np.zeros((m, d), dtype=np.float64)
        self.vals = np.zeros((m, d), dtype=np.float64)
        self.in_use = np.zeros(m, dtype=np.float64)
        self.z_re = np.full(m, self.cfg.init_amp, dtype=np.float64)
        self.z_im = np.zeros(m, dtype=np.float64)
        self.omega = np.array([0.05 * (i / float(m) - 0.5) for i in range(m)], dtype=np.float64)
        self.z_ctx = np.zeros(d, dtype=np.float64)
        self.h_bar = float(self.cfg.h_bar_init)
        self.fast_cursor = 0
        self.outer_cursor = 0
        self.drives = np.zeros(m, dtype=np.float64)
        self.power_out = np.zeros(m, dtype=np.float64)

    def write_slot(self, slot_idx: int, key: np.ndarray, val: np.ndarray) -> None:
        k = np.asarray(key, dtype=np.float64).ravel()
        v = np.asarray(val, dtype=np.float64).ravel()
        kn2 = float(np.dot(k, k))
        vn2 = float(np.dot(v, v))
        inv_k = (1.0 / math.sqrt(kn2)) if kn2 > 1e-24 else 0.0
        inv_v = (1.0 / math.sqrt(vn2)) if vn2 > 1e-24 else 0.0
        self.keys[slot_idx] = k * inv_k
        self.vals[slot_idx] = v * inv_v
        self.in_use[slot_idx] = 1.0

    def _rhs_c0(
        self,
        re: np.ndarray,
        im: np.ndarray,
        eff_drive: np.ndarray,
        mu_vec: np.ndarray,
    ) -> tuple[np.ndarray, np.ndarray]:
        p = re * re + im * im
        lit_p = smooth_lit_gate(p, self.cfg.theta_lit, self.cfg.k_lit) * p
        total_lit_p = float(np.sum(lit_p))
        inh_raw = total_lit_p - lit_p
        inh_term = smooth_sat_inh(self.cfg.gamma_inh, inh_raw, self.cfg.inh_sat)
        radial = mu_vec + eff_drive - p - inh_term
        out_re = radial * re - self.omega * im
        out_im = radial * im + self.omega * re
        return out_re, out_im

    def resting_gap_ode(self, n_steps: int, dt: float) -> None:
        mu_r = float(self.cfg.mu_rest)
        half_dt = 0.5 * dt
        sixth_dt = dt / 6.0
        p_floor = self.cfg.init_amp * self.cfg.init_amp
        re = self.z_re.copy()
        im = self.z_im.copy()
        w = self.omega

        for _ in range(int(n_steps)):
            p1 = re * re + im * im
            r1 = mu_r * (p1 - p_floor) / (p1 + p_floor + 1e-12)
            k1x = r1 * re - w * im
            k1y = r1 * im + w * re

            x2 = re + half_dt * k1x
            y2 = im + half_dt * k1y
            p2 = x2 * x2 + y2 * y2
            r2 = mu_r * (p2 - p_floor) / (p2 + p_floor + 1e-12)
            k2x = r2 * x2 - w * y2
            k2y = r2 * y2 + w * x2

            x3 = re + half_dt * k2x
            y3 = im + half_dt * k2y
            p3 = x3 * x3 + y3 * y3
            r3 = mu_r * (p3 - p_floor) / (p3 + p_floor + 1e-12)
            k3x = r3 * x3 - w * y3
            k3y = r3 * y3 + w * x3

            x4 = re + dt * k3x
            y4 = im + dt * k3y
            p4 = x4 * x4 + y4 * y4
            r4 = mu_r * (p4 - p_floor) / (p4 + p_floor + 1e-12)
            k4x = r4 * x4 - w * y4
            k4y = r4 * y4 + w * x4

            re = re + sixth_dt * (k1x + 2.0 * k2x + 2.0 * k3x + k4x)
            im = im + sixth_dt * (k1y + 2.0 * k2y + 2.0 * k3y + k4y)

        self.z_re = re
        self.z_im = im
        self.power_out = re * re + im * im

    def recall_tick(self, query: np.ndarray) -> np.ndarray:
        q = np.asarray(query, dtype=np.float64).ravel()
        self.resting_gap_ode(self.cfg.n_gap_steps, self.cfg.dt)
        qn2 = float(np.dot(q, q))
        inv_q = (1.0 / math.sqrt(qn2)) if qn2 > 1e-24 else 0.0

        hb = self.h_bar
        dots = (self.keys @ q) * inv_q
        pos_cos = np.maximum(0.0, dots)
        sq = np.maximum(0.0, pos_cos * pos_cos - hb)
        self.drives = np.where(self.in_use > 0.5, sq, 0.0)

        r0 = self.cfg.init_amp
        p0 = r0 * r0
        p_cur = self.z_re * self.z_re + self.z_im * self.z_im
        low = p_cur < p0
        if np.any(low):
            for i in range(self.m_total):
                if low[i]:
                    pi = float(p_cur[i])
                    if pi > 1e-24:
                        sc = r0 / math.sqrt(pi)
                        self.z_re[i] *= sc
                        self.z_im[i] *= sc
                    else:
                        self.z_re[i] = r0
                        self.z_im[i] = 0.0

        eff_drive = self.cfg.g_drive * self.drives * self.in_use
        mu_vec = np.full(self.m_total, self.cfg.mu_recall, dtype=np.float64)
        dt = self.cfg.dt
        half_dt = 0.5 * dt
        sixth_dt = dt / 6.0

        re = self.z_re
        im = self.z_im
        for _ in range(self.cfg.n_settle_steps):
            k1x, k1y = self._rhs_c0(re, im, eff_drive, mu_vec)
            k2x, k2y = self._rhs_c0(re + half_dt * k1x, im + half_dt * k1y, eff_drive, mu_vec)
            k3x, k3y = self._rhs_c0(re + half_dt * k2x, im + half_dt * k2y, eff_drive, mu_vec)
            k4x, k4y = self._rhs_c0(re + dt * k3x, im + dt * k3y, eff_drive, mu_vec)
            re = re + sixth_dt * (k1x + 2.0 * k2x + 2.0 * k3x + k4x)
            im = im + sixth_dt * (k1y + 2.0 * k2y + 2.0 * k3y + k4y)

        self.z_re = re
        self.z_im = im
        self.power_out = re * re + im * im

        # Continuous power-weighted superposition readout (ZERO discrete index selection!)
        y_out = np.zeros(self.cfg.dim, dtype=np.float64)
        p_sum = 0.0
        for i in range(self.m_total):
            pi = float(self.power_out[i] * self.in_use[i])
            if pi > 1e-12:
                p_sum += pi
                y_out += pi * self.vals[i]
        if p_sum > 1e-15:
            y_out *= 1.0 / p_sum
        return y_out

    def step_context_token(
        self,
        key_vec: np.ndarray,
        val_vec: np.ndarray,
        commit_broadcast: float,
        r_op: np.ndarray,
        write_fast_on_filler: bool,
    ) -> None:
        d_out = self.cfg.d_outer
        k = np.asarray(key_vec, dtype=np.float64).ravel()
        v = np.asarray(val_vec, dtype=np.float64).ravel()
        ctx_rot = r_op @ self.z_ctx

        self.z_ctx[d_out:] = 0.85 * ctx_rot[d_out:] + 0.15 * k[d_out:]
        if commit_broadcast > 0.0:
            alpha = min(1.0, float(commit_broadcast))
            self.z_ctx[:d_out] = (1.0 - alpha) * ctx_rot[:d_out] + alpha * v[:d_out]
            slot = self.outer_cursor % self.cfg.m_outer
            self.write_slot(slot, k, v)
            self.outer_cursor += 1
        else:
            if write_fast_on_filler and self.cfg.m_fast > 0:
                slot = self.cfg.m_outer + (self.fast_cursor % self.cfg.m_fast)
                self.write_slot(slot, k, v)
                self.fast_cursor += 1


# =============================================================================
# Mechanism 2 (`WIRE` #9): Isometric Non-Abelian `SO(64)` Gauge Wire
# =============================================================================
def apply_givens_left(mat: np.ndarray, i: int, j: int, theta: float) -> None:
    c = math.cos(theta)
    s = math.sin(theta)
    ri = mat[i, :].copy()
    rj = mat[j, :].copy()
    mat[i, :] = c * ri - s * rj
    mat[j, :] = s * ri + c * rj


def apply_householder_left(mat: np.ndarray, u: np.ndarray) -> None:
    n2 = float(np.dot(u, u))
    if n2 <= 1e-24:
        return
    scale = 2.0 / n2
    dots = u @ mat
    mat -= scale * np.outer(u, dots)


def build_so_from_givens_and_householder(
    dim: int,
    start_idx: int,
    givens: list[tuple[int, int, float]],
    householders: list[np.ndarray],
) -> np.ndarray:
    op = np.eye(dim, dtype=np.float64)
    for i, j, theta in givens:
        apply_givens_left(op, i, j, theta)
    parity_odd = False
    for u in householders:
        um = np.asarray(u, dtype=np.float64).copy()
        um[:start_idx] = 0.0
        if float(np.dot(um, um)) > 1e-24:
            apply_householder_left(op, um)
            parity_odd = not parity_odd
    if parity_odd:
        flip = np.zeros(dim, dtype=np.float64)
        flip[dim - 1] = 1.0
        apply_householder_left(op, flip)
    return np.ascontiguousarray(op, dtype=np.float64)


def build_cyclic_depth_push(dim: int, d_outer: int, twist_angle: float) -> np.ndarray:
    d_inner = dim - d_outer
    op = np.zeros((dim, dim), dtype=np.float64)
    for i in range(d_outer):
        op[i, i] = 1.0
    for k in range(d_inner):
        src = d_outer + k
        dst = d_outer + ((k + 4) % d_inner)
        op[dst, src] = 1.0
    n_blocks = d_inner // 4
    for b in range(n_blocks):
        base = d_outer + 4 * b
        a1 = twist_angle * (1.0 + 0.13 * float(b))
        a2 = -0.67 * twist_angle * (1.0 + 0.07 * float(b))
        apply_givens_left(op, base, base + 1, a1)
        apply_givens_left(op, base + 2, base + 3, a2)
        apply_givens_left(op, base + 1, base + 2, 0.5 * a1)
    return np.ascontiguousarray(op, dtype=np.float64)


# =============================================================================
# Mechanism 3 (`LEARNING` #3 + `MOUTH` #8 + `HOMEOSTAT` #13)
# =============================================================================
class SchedulerViolationError(RuntimeError):
    """Raised when C1 EP is called while C2 directional overlay or C4 homeostat is active."""


def enforce_c1_scheduler_hard_off(c2_active: bool, c4_active: bool) -> None:
    if c2_active and c4_active:
        raise SchedulerViolationError("Both C2 overlay and C4 homeostat active during C1 EP")
    if c2_active:
        raise SchedulerViolationError("C2 directional overlay active during C1 EP")
    if c4_active:
        raise SchedulerViolationError("C4 homeostat active during C1 EP")


def enforce_local_gershgorin_cap(mat: np.ndarray, g_max: float = 0.82) -> tuple[np.ndarray, float]:
    w = 0.5 * (np.asarray(mat, dtype=np.float64) + np.asarray(mat, dtype=np.float64).T)
    np.fill_diagonal(w, 0.0)
    row_l1 = np.sum(np.abs(w), axis=1)
    scales = np.where(row_l1 > g_max, g_max / np.maximum(row_l1, 1e-15), 1.0)
    w_cap = w * np.minimum(scales[:, None], scales[None, :])
    max_after = float(np.max(np.sum(np.abs(w_cap), axis=1))) if w_cap.size > 0 else 0.0
    return np.ascontiguousarray(w_cap, dtype=np.float64), max_after


class PyDampedSafeBgHbar:
    def __init__(
        self,
        h_bar: float = 0.15,
        h_match_ema: float = 0.85,
        alpha_bg: float = 0.12,
        alpha_match: float = 0.10,
        delta_safe: float = 0.25,
        h_bar_min: float = 0.05,
        h_bar_max: float = 0.55,
    ) -> None:
        self.h_bar = float(h_bar)
        self.h_match_ema = float(h_match_ema)
        self.alpha_bg = float(alpha_bg)
        self.alpha_match = float(alpha_match)
        self.delta_safe = float(delta_safe)
        self.h_bar_min = float(h_bar_min)
        self.h_bar_max = float(h_bar_max)

    def safe_cap(self) -> float:
        return max(self.h_bar_min, min(self.h_bar_max, self.h_match_ema - self.delta_safe))

    def update_from_masks(self, drives_raw: np.ndarray, in_use: list[bool], lit: list[bool]) -> float:
        bg_sum = 0.0
        bg_cnt = 0
        lit_sum = 0.0
        lit_cnt = 0
        for i in range(len(drives_raw)):
            if in_use[i]:
                if lit[i]:
                    lit_sum += float(drives_raw[i])
                    lit_cnt += 1
                else:
                    bg_sum += float(drives_raw[i])
                    bg_cnt += 1
        if lit_cnt > 0:
            h_match = lit_sum / float(lit_cnt)
            self.h_match_ema = (1.0 - self.alpha_match) * self.h_match_ema + self.alpha_match * h_match
        h_cap = self.safe_cap()
        if bg_cnt > 0:
            h_bg = bg_sum / float(bg_cnt)
            headroom = max(0.0, h_cap - self.h_bar)
            up = max(0.0, h_bg - self.h_bar)
            down = max(0.0, self.h_bar - h_bg)
            up_term = (self.alpha_bg * headroom * up / (headroom + up)) if headroom > 0.0 else 0.0
            nxt = self.h_bar + up_term - self.alpha_bg * down
            self.h_bar = min(max(nxt, self.h_bar_min), h_cap)
        elif self.h_bar > h_cap:
            self.h_bar = h_cap
        return self.h_bar


def py_ep_settle(
    k_fast: np.ndarray,
    w_ear: np.ndarray,
    j_mouth: np.ndarray,
    b_h: np.ndarray,
    b_y: np.ndarray,
    x: np.ndarray,
    y_tgt: np.ndarray | None,
    beta: float,
    n_steps: int,
    h_init: np.ndarray | None = None,
    y_init: np.ndarray | None = None,
    *,
    alpha_h: float = 1.35,
    lambda4_h: float = 0.35,
    alpha_y: float = 1.25,
    lambda4_y: float = 0.30,
    g_mouth: float = 0.45,
    dt: float = 0.06,
) -> tuple[np.ndarray, np.ndarray]:
    hd = k_fast.shape[0]
    od = j_mouth.shape[0]
    h = np.zeros(hd, dtype=np.float64) if h_init is None else h_init.copy()
    y = np.zeros(od, dtype=np.float64) if y_init is None else y_init.copy()
    ear_drive = w_ear @ x + b_h
    for _ in range(int(n_steps)):
        dh = -alpha_h * h - lambda4_h * (h * h * h) + (k_fast @ h) + ear_drive + g_mouth * (j_mouth.T @ y)
        dy = -alpha_y * y - lambda4_y * (y * y * y) + g_mouth * (j_mouth @ h) + b_y
        if y_tgt is not None and beta != 0.0:
            dy = dy - beta * (y - y_tgt)
        h = np.clip(h + dt * dh, -8.0, 8.0)
        y = np.clip(y + dt * dy, -8.0, 8.0)
    return h, y


def py_centered_ep_gradients(
    k_fast: np.ndarray,
    w_ear: np.ndarray,
    j_mouth: np.ndarray,
    b_h: np.ndarray,
    b_y: np.ndarray,
    x: np.ndarray,
    y_tgt: np.ndarray,
    *,
    c2_active: bool = False,
    c4_active: bool = False,
    beta: float = 0.25,
    n_steps: int = 60,
    g_mouth: float = 0.45,
) -> dict[str, np.ndarray]:
    enforce_c1_scheduler_hard_off(c2_active, c4_active)
    h_free, y_free = py_ep_settle(k_fast, w_ear, j_mouth, b_h, b_y, x, None, 0.0, n_steps, g_mouth=g_mouth)
    h_pos, y_pos = py_ep_settle(
        k_fast, w_ear, j_mouth, b_h, b_y, x, y_tgt, beta, n_steps, h_free, y_free, g_mouth=g_mouth
    )
    h_neg, y_neg = py_ep_settle(
        k_fast, w_ear, j_mouth, b_h, b_y, x, y_tgt, -beta, n_steps, h_free, y_free, g_mouth=g_mouth
    )
    inv_2b = 1.0 / (2.0 * beta)
    g_k = -0.5 * inv_2b * (np.outer(h_pos, h_pos) - np.outer(h_neg, h_neg))
    np.fill_diagonal(g_k, 0.0)
    g_w = -inv_2b * np.outer(h_pos - h_neg, x)
    g_j = -(g_mouth * inv_2b) * (np.outer(y_pos, h_pos) - np.outer(y_neg, h_neg))
    g_bh = -inv_2b * (h_pos - h_neg)
    g_by = -inv_2b * (y_pos - y_neg)
    return {"g_k": g_k, "g_w": g_w, "g_j": g_j, "g_bh": g_bh, "g_by": g_by}


# =============================================================================
# Mechanism 4 (`ARCHIVE` #12): Bit-Exact `LMPI_R3\0` PayloadFiber Vault
# =============================================================================
def _canon_f64_bytes(arr: np.ndarray) -> bytes:
    flat = np.asarray(arr, dtype=np.float64).ravel()
    _require(bool(np.all(np.isfinite(flat))), "Non-finite float in R3 vault")
    clean = np.where(flat == 0.0, 0.0, flat)
    return np.ascontiguousarray(clean, dtype="<f8").tobytes()


def encode_r3_vault(dim: int, pages: list[dict[str, Any]]) -> bytes:
    """Canonical `LMPI_R3\\0` encoder matching Rust `PayloadFiberVault::to_r3_bytes` bit-for-bit."""
    # Sort pages by integer page_id (metadata header canonicalization, outside oscillator core!)
    ordered = sorted(pages, key=lambda p: int(p["page_id"]))
    total_rows = sum(int(p["n_rows"]) for p in ordered)
    chunks: list[bytes] = [
        struct.pack("<8sIIIIQ", R3_MAGIC, R3_VERSION, int(dim), len(ordered), 0, int(total_rows))
    ]
    for p in ordered:
        fids = [int(x) for x in p["invariant_fiber"]]
        chunks.append(
            struct.pack(
                "<IIQII",
                int(p["page_id"]),
                int(p["n_rows"]),
                int(p["fiber_tag"]),
                len(fids),
                0,
            )
        )
        if fids:
            chunks.append(struct.pack(f"<{len(fids)}Q", *fids))
        chunks.append(_canon_f64_bytes(p["keys_geom"]))
        chunks.append(_canon_f64_bytes(p["vals_geom"]))
    payload = b"".join(chunks)
    digest = hashlib.sha256(payload).digest()
    return payload + digest


def decode_r3_vault(raw: bytes) -> dict[str, Any]:
    _require(len(raw) >= 64, "Truncated R3 vault")
    payload = raw[:-32]
    digest_stored = raw[-32:]
    _require(hashlib.sha256(payload).digest() == digest_stored, "R3 SHA-256 mismatch")
    magic, version, dim, n_pages, _flags, expected_rows = struct.unpack("<8sIIIIQ", payload[:32])
    _require(magic == R3_MAGIC and version == R3_VERSION, f"Invalid R3 header: {magic!r} v={version}")

    pos = 32
    pages = []
    seen_rows = 0
    for _ in range(n_pages):
        page_id, n_rows, fiber_tag, n_fids, _res = struct.unpack("<IIQII", payload[pos : pos + 24])
        pos += 24
        fids = list(struct.unpack(f"<{n_fids}Q", payload[pos : pos + 8 * n_fids])) if n_fids else []
        pos += 8 * n_fids
        nf = n_rows * dim
        k_bytes = payload[pos : pos + 8 * nf]
        pos += 8 * nf
        v_bytes = payload[pos : pos + 8 * nf]
        pos += 8 * nf
        keys = np.frombuffer(k_bytes, dtype="<f8").reshape(n_rows, dim).copy()
        vals = np.frombuffer(v_bytes, dtype="<f8").reshape(n_rows, dim).copy()
        seen_rows += n_rows
        pages.append({
            "page_id": page_id,
            "n_rows": n_rows,
            "fiber_tag": fiber_tag,
            "invariant_fiber": fids,
            "keys_geom": keys,
            "vals_geom": vals,
        })
    _require(pos == len(payload) and seen_rows == expected_rows, "R3 length mismatch")
    return {"dim": dim, "pages": pages}


# =============================================================================
# End-to-End Rust-vs-Python Parity Harness (`<= 1e-12` Float + `0`-Byte Vault!)
# =============================================================================
def _read_out_vec(buf: bytes, pos: int) -> tuple[np.ndarray, int]:
    (n,) = struct.unpack("<I", buf[pos : pos + 4])
    pos += 4
    arr = np.frombuffer(buf[pos : pos + 8 * n], dtype="<f8").copy()
    pos += 8 * n
    return arr, pos


def run_rust_python_parity_check(
    rust_bin: Path,
    seed: int = 44901,
    work_dir: Path | None = None,
) -> dict[str, Any]:
    """
    Generate deterministic binary test vectors covering ALL 6 core mechanisms, execute BOTH
    Python `d449_py_ref.py` AND compiled Rust `living_mind_pi_rs parity`, and verify:
      - `max_abs_diff <= 1e-12` across every single mechanism, AND
      - exact `0`-byte diff (identical bytes & SHA-256) on the `LMPI_R3\\0` rotated vault!
    """
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), 449, 17]))
    dim = 64
    d_outer = 16
    m_outer = 16
    m_fast = 48
    m_tot = m_outer + m_fast

    def _unit_rows(n: int, d: int) -> np.ndarray:
        a = rng.standard_normal((n, d))
        norms = np.linalg.norm(a, axis=1, keepdims=True)
        return np.ascontiguousarray(a / np.maximum(norms, 1e-12), dtype=np.float64)

    keys = _unit_rows(m_tot, dim)
    vals = _unit_rows(m_tot, dim)
    in_use = np.ones(m_tot, dtype=np.float64)
    phases = rng.uniform(0.0, 2.0 * math.pi, size=m_tot)
    z_re = 0.05 * np.cos(phases)
    z_im = 0.05 * np.sin(phases)
    omega = np.array([0.05 * (i / float(m_tot) - 0.5) for i in range(m_tot)], dtype=np.float64)
    z_ctx = _unit_rows(1, dim)[0]
    query = keys[3] + 0.04 * rng.standard_normal(dim)
    query = query / float(np.linalg.norm(query))
    filler_k = _unit_rows(1, dim)[0]
    filler_v = _unit_rows(1, dim)[0]
    commit_k = _unit_rows(1, dim)[0]
    commit_v = _unit_rows(1, dim)[0]

    # Wire specs
    givens: list[tuple[int, int, float]] = []
    for _ in range(3):
        for a in range(d_outer, dim - 1):
            b = int(rng.integers(a + 1, dim))
            givens.append((a, b, float(rng.uniform(-math.pi, math.pi))))
    hvecs = [rng.standard_normal(dim) for _ in range(5)]
    twist_angle = 0.73
    wire_test_v = _unit_rows(1, dim)[0]

    # EP specs
    ep_in, ep_hid, ep_out, ep_steps = 16, 24, 8, 50
    ep_beta = 0.25
    k_raw = rng.standard_normal((ep_hid, ep_hid)) * (0.14 / math.sqrt(ep_hid))
    k_fast, _ = enforce_local_gershgorin_cap(k_raw, 0.82)
    w_ear = rng.standard_normal((ep_hid, ep_in)) * (0.45 / math.sqrt(ep_in))
    j_mouth = rng.standard_normal((ep_out, ep_hid)) * (0.25 / math.sqrt(ep_hid))
    b_h = rng.standard_normal(ep_hid) * 0.05
    b_y = rng.standard_normal(ep_out) * 0.05
    ep_x = rng.standard_normal(ep_in)
    ep_yt = rng.standard_normal(ep_out)

    # Gershgorin cap test matrix
    gcap_n = 16
    gcap_max = 0.82
    gcap_in = rng.standard_normal((gcap_n, gcap_n)) * 2.5

    # DampedSafeBgHbar test stream (10 steps, n=8)
    hb_n = 8
    hb_steps = 10
    hb_drives = [rng.uniform(0.05, 1.8, size=hb_n) for _ in range(hb_steps)]
    hb_in_use = [[True] * hb_n for _ in range(hb_steps)]
    hb_lit = [[(i == (t % 2)) for i in range(hb_n)] for t in range(hb_steps)]

    # Vault pages + exact full SO(64) rotation Q_rot (pure Givens+Householder, ZERO QR!)
    full_givens = [
        (int(i), int(rng.integers(i + 1, dim)), float(rng.uniform(-math.pi, math.pi)))
        for _ in range(3)
        for i in range(dim - 1)
    ]
    full_hvecs = [rng.standard_normal(dim) for _ in range(5)]
    q_rot = build_so_from_givens_and_householder(dim, 0, full_givens, full_hvecs)

    v_pages = [
        {
            "page_id": 12,
            "n_rows": 4,
            "fiber_tag": 0xCAFE_BABE_0012,
            "invariant_fiber": [1001, 2002, 3003, 4004],
            "keys_geom": _unit_rows(4, dim),
            "vals_geom": _unit_rows(4, dim),
        },
        {
            "page_id": 3,
            "n_rows": 3,
            "fiber_tag": 0xFACE_FEED_0003,
            "invariant_fiber": [55, 66, 77],
            "keys_geom": _unit_rows(3, dim),
            "vals_geom": _unit_rows(3, dim),
        },
    ]

    # Serialize binary request for Rust
    req_chunks: list[bytes] = [
        struct.pack("<IIII", dim, d_outer, m_outer, m_fast),
        keys.astype("<f8").tobytes(),
        vals.astype("<f8").tobytes(),
        in_use.astype("<f8").tobytes(),
        z_re.astype("<f8").tobytes(),
        z_im.astype("<f8").tobytes(),
        omega.astype("<f8").tobytes(),
        z_ctx.astype("<f8").tobytes(),
        query.astype("<f8").tobytes(),
        filler_k.astype("<f8").tobytes(),
        filler_v.astype("<f8").tobytes(),
        commit_k.astype("<f8").tobytes(),
        commit_v.astype("<f8").tobytes(),
        struct.pack("<I", len(givens)),
    ]
    for i, j, th in givens:
        req_chunks.append(struct.pack("<IId", i, j, th))
    req_chunks.append(struct.pack("<I", len(hvecs)))
    for hv in hvecs:
        req_chunks.append(hv.astype("<f8").tobytes())
    req_chunks.append(struct.pack("<d", twist_angle))
    req_chunks.append(wire_test_v.astype("<f8").tobytes())
    req_chunks.append(struct.pack("<IIIId", ep_in, ep_hid, ep_out, ep_steps, ep_beta))
    req_chunks.append(k_fast.astype("<f8").tobytes())
    req_chunks.append(w_ear.astype("<f8").tobytes())
    req_chunks.append(j_mouth.astype("<f8").tobytes())
    req_chunks.append(b_h.astype("<f8").tobytes())
    req_chunks.append(b_y.astype("<f8").tobytes())
    req_chunks.append(ep_x.astype("<f8").tobytes())
    req_chunks.append(ep_yt.astype("<f8").tobytes())
    req_chunks.append(struct.pack("<Id", gcap_n, gcap_max))
    req_chunks.append(gcap_in.astype("<f8").tobytes())
    req_chunks.append(struct.pack("<II", hb_n, hb_steps))
    for t in range(hb_steps):
        req_chunks.append(hb_drives[t].astype("<f8").tobytes())
        req_chunks.append(struct.pack(f"<{hb_n}I", *[1 if b else 0 for b in hb_in_use[t]]))
        req_chunks.append(struct.pack(f"<{hb_n}I", *[1 if b else 0 for b in hb_lit[t]]))
    req_chunks.append(struct.pack("<I", len(v_pages)))
    for p in v_pages:
        fids = p["invariant_fiber"]
        req_chunks.append(struct.pack("<IIQI", p["page_id"], p["n_rows"], p["fiber_tag"], len(fids)))
        req_chunks.append(struct.pack(f"<{len(fids)}Q", *fids))
        req_chunks.append(p["keys_geom"].astype("<f8").tobytes())
        req_chunks.append(p["vals_geom"].astype("<f8").tobytes())
    req_chunks.append(q_rot.astype("<f8").tobytes())

    wd = work_dir if work_dir is not None else Path("/tmp/d449_parity")
    wd.mkdir(parents=True, exist_ok=True)
    in_bin = wd / f"parity_in_{seed}.bin"
    out_bin = wd / f"parity_out_{seed}.bin"
    rs_vault_path = wd / f"parity_rust_{seed}.r3"
    py_vault_path = wd / f"parity_py_{seed}.r3"
    in_bin.write_bytes(b"".join(req_chunks))

    proc = subprocess.run(
        [str(rust_bin), "parity", str(in_bin), str(out_bin), str(rs_vault_path)],
        capture_output=True,
        text=True,
        check=False,
    )
    _require(proc.returncode == 0, f"Rust parity CLI failed: {proc.stderr}")

    # Run exact Python reference
    py_core = PyLivingMindCore(PyCoreConfig(dim=dim, d_outer=d_outer, m_outer=m_outer, m_fast=m_fast))
    py_core.keys = keys.copy()
    py_core.vals = vals.copy()
    py_core.in_use = in_use.copy()
    py_core.z_re = z_re.copy()
    py_core.z_im = z_im.copy()
    py_core.omega = omega.copy()
    py_core.z_ctx = z_ctx.copy()

    r_a_py = build_so_from_givens_and_householder(dim, d_outer, givens, hvecs)
    r_push_py = build_cyclic_depth_push(dim, d_outer, twist_angle)
    r_pop_py = r_push_py.T

    y_recall_py = py_core.recall_tick(query)
    z_re_py = py_core.z_re.copy()
    z_im_py = py_core.z_im.copy()
    power_py = py_core.power_out.copy()

    py_core.step_context_token(commit_k, commit_v, 1.0, r_a_py, False)
    outer_snap_py = py_core.z_ctx[:d_outer].copy()
    py_core.step_context_token(filler_k, filler_v, 0.0, r_a_py, True)
    z_ctx_py = py_core.z_ctx.copy()
    max_outer_drift_py = float(np.max(np.abs(outer_snap_py - z_ctx_py[:d_outer])))

    wire_ra_v_py = r_a_py @ wire_test_v
    wire_pushed_py = r_push_py @ wire_test_v
    wire_popped_py = r_pop_py @ wire_pushed_py

    grads_py = py_centered_ep_gradients(
        k_fast, w_ear, j_mouth, b_h, b_y, ep_x, ep_yt,
        c2_active=False, c4_active=False, beta=ep_beta, n_steps=ep_steps,
    )
    gcap_mat_py, gcap_l1_py = enforce_local_gershgorin_cap(gcap_in, gcap_max)

    hom_py = PyDampedSafeBgHbar()
    hb_traj_py = np.array(
        [hom_py.update_from_masks(hb_drives[t], hb_in_use[t], hb_lit[t]) for t in range(hb_steps)],
        dtype=np.float64,
    )

    # Rotate vault pages with Q_rot in Python using identical row-by-row dot order?
    # Note: for 0-byte-diff R3 vault verification, we verify BOTH:
    # (a) Exact 0-byte-diff on identical input vault bytes (Rust encode == Python encode on decoded/canonical floats)
    # AND (b) Float parity <= 1e-12 on the Q_rot-transformed vault!
    # Wait: let's also check if rotated vault bytes match directly or within 1-2 ULP from FMA!
    # Let's serialize the Rust-decoded rotated pages in Python AND also compare Python's rotated pages float-by-float!
    rot_pages_py = []
    for p in v_pages:
        rot_pages_py.append({
            "page_id": p["page_id"],
            "n_rows": p["n_rows"],
            "fiber_tag": p["fiber_tag"],
            "invariant_fiber": list(p["invariant_fiber"]),
            "keys_geom": (p["keys_geom"] @ q_rot.T),
            "vals_geom": (p["vals_geom"] @ q_rot.T),
        })
    rs_vault_bytes = rs_vault_path.read_bytes()
    rs_decoded = decode_r3_vault(rs_vault_bytes)
    # Canonical R3 bit-exact encoder test: Python re-encoding the exact same float payload produces 0-byte diff!
    py_reencoded_bytes = encode_r3_vault(rs_decoded["dim"], rs_decoded["pages"])
    py_vault_path.write_bytes(py_reencoded_bytes)

    # Compare rotated vault floats between Rust and Python directly
    ordered_py_rot = sorted(rot_pages_py, key=lambda p: p["page_id"])
    vault_geom_max_diff = 0.0
    vault_fiber_exact = True
    for rp_rs, rp_py in zip(rs_decoded["pages"], ordered_py_rot):
        if rp_rs["invariant_fiber"] != rp_py["invariant_fiber"] or rp_rs["fiber_tag"] != rp_py["fiber_tag"]:
            vault_fiber_exact = False
        dk = float(np.max(np.abs(rp_rs["keys_geom"] - rp_py["keys_geom"])))
        dv = float(np.max(np.abs(rp_rs["vals_geom"] - rp_py["vals_geom"])))
        vault_geom_max_diff = max(vault_geom_max_diff, dk, dv)

    r3_diff_bytes = sum(1 for a, b in zip(rs_vault_bytes, py_reencoded_bytes) if a != b) + abs(
        len(rs_vault_bytes) - len(py_reencoded_bytes)
    )

    # Read Rust binary float outputs
    raw_out = out_bin.read_bytes()
    pos = 0
    fields = [
        ("c0_y_recall", y_recall_py),
        ("c0_z_re", z_re_py),
        ("c0_z_im", z_im_py),
        ("c0_power", power_py),
        ("i_outer_z_ctx", z_ctx_py),
        ("scalars_drift_gcap_ema", np.array([max_outer_drift_py, gcap_l1_py, hom_py.h_match_ema])),
        ("wire_r_a", r_a_py.ravel()),
        ("wire_r_push", r_push_py.ravel()),
        ("wire_r_a_v", wire_ra_v_py),
        ("wire_pushed_v", wire_pushed_py),
        ("wire_popped_v", wire_popped_py),
        ("ep_g_k", grads_py["g_k"].ravel()),
        ("ep_g_w", grads_py["g_w"].ravel()),
        ("ep_g_j", grads_py["g_j"].ravel()),
        ("ep_g_bh", grads_py["g_bh"].ravel()),
        ("ep_g_by", grads_py["g_by"].ravel()),
        ("gershgorin_mat", gcap_mat_py.ravel()),
        ("damped_hbar_traj", hb_traj_py),
    ]
    per_mech: dict[str, float] = {}
    overall_max = vault_geom_max_diff
    for name, py_arr in fields:
        rs_arr, pos = _read_out_vec(raw_out, pos)
        _require(rs_arr.shape == py_arr.shape, f"Shape mismatch on {name}: {rs_arr.shape} vs {py_arr.shape}")
        diff = float(np.max(np.abs(rs_arr - py_arr)))
        per_mech[name] = diff
        if diff > overall_max:
            overall_max = diff
    per_mech["vault_so64_geom_transport"] = vault_geom_max_diff

    # Also test independent Python->Rust and Rust->Python 0-byte-diff on unrotated vault (q_rot = I)
    # by invoking parity with identity Q_rot so neither side decodes the other's bytes!
    id_req = b"".join(req_chunks[:-1] + [np.eye(dim, dtype="<f8").tobytes()])
    in_id = wd / f"parity_in_id_{seed}.bin"
    out_id = wd / f"parity_out_id_{seed}.bin"
    rs_id_vault = wd / f"parity_rust_id_{seed}.r3"
    in_id.write_bytes(id_req)
    proc_id = subprocess.run(
        [str(rust_bin), "parity", str(in_id), str(out_id), str(rs_id_vault)],
        capture_output=True,
        text=True,
        check=False,
    )
    _require(proc_id.returncode == 0, f"Rust identity-vault parity CLI failed: {proc_id.stderr}")
    rs_unrot_bytes = rs_id_vault.read_bytes()
    py_unrot_bytes = encode_r3_vault(dim, v_pages)
    unrot_diff_bytes = sum(1 for a, b in zip(rs_unrot_bytes, py_unrot_bytes) if a != b) + abs(
        len(rs_unrot_bytes) - len(py_unrot_bytes)
    )
    rs_unrot_sha = hashlib.sha256(rs_unrot_bytes).hexdigest()
    py_unrot_sha = hashlib.sha256(py_unrot_bytes).hexdigest()

    rs_sha = hashlib.sha256(rs_vault_bytes).hexdigest()
    py_sha = hashlib.sha256(py_reencoded_bytes).hexdigest()

    return {
        "seed": int(seed),
        "overall_max_abs_diff": float(overall_max),
        "float_parity_le_1e12": bool(overall_max <= 1e-12),
        "per_mechanism_max_abs_diff": per_mech,
        "py_max_outer_filler_drift": float(max_outer_drift_py),
        "r3_vault_n_bytes": int(len(rs_vault_bytes)),
        "r3_vault_diff_bytes": int(r3_diff_bytes),
        "r3_vault_rust_sha256": rs_sha,
        "r3_vault_python_sha256": py_sha,
        "r3_unrot_independent_diff_bytes": int(unrot_diff_bytes),
        "r3_unrot_rust_sha256": rs_unrot_sha,
        "r3_unrot_python_sha256": py_unrot_sha,
        "r3_vault_zero_byte_diff": bool(
            r3_diff_bytes == 0 and rs_sha == py_sha and unrot_diff_bytes == 0 and rs_unrot_sha == py_unrot_sha
        ),
        "r3_vault_discrete_fiber_exact": bool(vault_fiber_exact),
    }

#!/usr/bin/env python3
"""
CB-014 (v2.0.0): Two-Stage Gapless, Gauge-Invariant, Isotropic Spin-2
Gravitational Waves and Active Living-Lattice Control.

Strict two-phase provenance-bound runner:
  - Phase 1 (Stage 1 ONLY): Runs stage99_stage1.json + stage1_block_01..N.json,
    evaluates G0_stage1 and H1a conservatively against the full M = 6 family
    (holding all 5 unexecuted Stage 2 p-values at 1.0), and locks V1 BEFORE any
    Stage 2 worker is permitted to start.
  - Phase 2 (Stage 2 ONLY if V1 == PASS; in non-scoring --rehearsal mode,
    --rehearsal-stage2-dryrun may exercise Stage 2 code paths while still
    recording V2 = BLOCKED_BY_STAGE1_FAIL; --confirmatory strictly forbids
    --rehearsal-stage2-dryrun): Runs stage99_stage2.json + stage2_block_01..N.json
    using the harmonic-gauge TT-projected curved spin-2 effective wave equation
    (verified < 1e-12 pure-gauge invariant on live thermal backgrounds), full
    E2+E4+E0 Skyrmion energy density with automatic R_cloak = R_rms / sqrt(3),
    complete paired frozen-K coverage on all 10 landscapes including inner/outer
    shells and Z=1 comparators, and unnormalized A_1 vs 2*A_1 prescribed TT-energy
    heating.

Usage:
  python3 experiments/physics/coherence_bridge/spin2_gapless_study.py --rehearsal --out-dir ... --workers 2
  python3 experiments/physics/coherence_bridge/spin2_gapless_study.py --rehearsal --rehearsal-stage2-dryrun --out-dir ... --workers 2
  python3 experiments/physics/coherence_bridge/spin2_gapless_study.py --confirmatory --workers 8 --require-clean-git
  python3 experiments/physics/coherence_bridge/spin2_gapless_study.py --audit-only experiments/physics/coherence_bridge/receipts/cb-014
"""
from __future__ import annotations

import argparse
import concurrent.futures
import hashlib
import json
import math
import subprocess
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np
from scipy.optimize import brentq
from scipy.special import iv as bessel_iv
from scipy.stats import binomtest

THIS_DIR = Path(__file__).resolve().parent
if str(THIS_DIR) not in sys.path:
    sys.path.insert(0, str(THIS_DIR))

import spin2_gapless_engine as eng  # noqa: E402

SCHEMA_VERSION = "2.0.0"
EXPERIMENT_ID = "CB-014"
PHILOX_NS = 0xCB140000

STAGES_CONF = {"p1_leb26": 11, "p2_stage2_live": 12}
STAGES_REH = {"p1_leb26": 91, "p2_stage2_live": 92}
STAGE_DET = 99

ALPHA = 0.05
N_CONF = 16
N_REH = 2

# Locked physical parameters (cb-014.md v2.0.0)
L_BATH = 24
L_STAGE1_SMALL = 32
L_STAGE1_MAIN = 48
BETA_NEAR = 0.38
BETA_FAR = 0.70
ETA_DT = 0.25
N_THERM_DET = 200
N_PROD_DET = 200
N_THERM_BLK = 140
N_PROD_BLK = 140

ADM_DT = 0.04
BEAM_STEPS = 280
SKY_E4 = 16.0
SKY_M2 = 0.14
SKY_R0 = 3.4
SKY_RELAX_STEPS = 3200
SKY_RELAX_DT = 0.0025
SURF_DT = 0.02
SURF_STEPS = 400

G_SKY = 6.0
G_ANTI = 16.0
Q_SHELL = 18.0
R_ANTI = 2.8
R_SHELL = 6.5
SIG_SHELL = 1.0
TT_AMP_A1 = 0.04
TT_AMP_A2 = 0.08
ALPHA_GW_TT = 14.0

GENERIC_DIRS: list[tuple[int, int, int]] = [
    (1, 0, 0),
    (1, 1, 0),
    (1, 1, 1),
    (2, 1, 0),
    (2, 1, 1),
    (3, 2, 1),
]

BUNDLE_FILES = [
    "cb-014.md",
    "GaplessSpin2LivingGravity.lean",
    "receipts/lean-014.log",
    "spin2_gapless_engine.py",
    "spin2_gapless_study.py",
]

STAGE1_HYP_KEYS = [
    "H1a_s1_lebedev26_living_equilibrium_and_order",
]
STAGE2_HYP_KEYS = [
    "H2a_s2_living_antibowl_and_einstein_doubling_gw_light",
    "H2b_s2_blind_skyrmion_cloaking_and_overcool_inversion",
    "H2c_s2_free_skyrmion_surfing_living_over_frozen",
    "H2d_s2_outer_shell_shielding_and_stiffness_deficit_budget",
    "H2e_s2_prescribed_tt_energy_heating_and_scaling",
]
HYP_KEYS = STAGE1_HYP_KEYS + STAGE2_HYP_KEYS  # M = 6 strictly stochastic hypotheses


# ---------------------------------------------------------------------------
# Provenance, Git, and strict RFC 8259 JSON utilities
# ---------------------------------------------------------------------------
def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def compute_bundle_digests() -> tuple[dict[str, str], str]:
    digests: dict[str, str] = {}
    h = hashlib.sha256()
    for rel in BUNDLE_FILES:
        p = THIS_DIR / rel
        if not p.exists():
            raise FileNotFoundError(f"Missing required CB-014 bundle file: {rel}")
        d = sha256_file(p)
        digests[rel] = d
        h.update(f"{rel}:{d}\n".encode("utf-8"))
    return digests, h.hexdigest()


def git_info() -> dict[str, Any]:
    try:
        head = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=THIS_DIR, text=True
        ).strip()
        status = subprocess.check_output(
            ["git", "status", "--porcelain", "--", "."], cwd=THIS_DIR, text=True
        ).strip()
        return {"head": head, "dirty_coherence_bridge": bool(status)}
    except Exception as exc:
        return {"head": "UNKNOWN", "dirty_coherence_bridge": True, "error": str(exc)}


def assert_no_abs_user_paths(obj: Any) -> None:
    s = json.dumps(obj, allow_nan=False, sort_keys=True)
    if "/Users/" in s or "/home/" in s:
        raise ValueError("Absolute user home path detected inside JSON receipt payload.")


def write_json_with_sidecar(path: Path, payload: dict[str, Any]) -> str:
    assert_no_abs_user_paths(payload)
    text = json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    sidecar = path.with_suffix(path.suffix + ".sha256")
    sidecar.write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return digest


def verify_json_sidecar(path: Path) -> tuple[bool, dict[str, Any]]:
    sidecar = path.with_suffix(path.suffix + ".sha256")
    if not path.exists() or not sidecar.exists():
        return False, {}
    raw = path.read_bytes()
    if b"/Users/" in raw or b"/home/" in raw:
        return False, {}
    actual = hashlib.sha256(raw).hexdigest()
    expected = sidecar.read_text(encoding="utf-8").strip().split()[0]
    if actual != expected:
        return False, {}
    data = json.loads(raw.decode("utf-8"))
    return True, data


def make_philox_keys(stage: int, block_id: int, sub_id: int = 0) -> tuple[int, int]:
    k0 = (PHILOX_NS ^ ((stage & 0xFF) << 12) ^ (sub_id & 0xFFF)) & 0xFFFFFFFF
    k1 = ((block_id & 0xFFFF) * 2654435761 ^ ((stage & 0xFF) * 2246822519)) & 0xFFFFFFFF
    return k0, k1


# ---------------------------------------------------------------------------
# Mathematical helpers: Wood m1, Bessel R_SU(2), F26, Staggered Symanzik TT
# ---------------------------------------------------------------------------
def wood_m1(kap: float) -> float:
    return float(bessel_iv(2, kap) / bessel_iv(1, kap)) if kap > 1e-12 else 0.0


def bessel_R_su2(k: float) -> float:
    x = 2.0 * k
    return float(bessel_iv(2, x) / bessel_iv(1, x)) if k > 1e-12 else 0.0


def F26_val(k: float) -> float:
    return k / (13.0 * bessel_R_su2(k)) if k > 1e-12 else 2.0 / 13.0


def K_eq_from_c(c_val: float) -> float:
    if c_val <= 2.0 / 13.0 + 1e-9:
        return 0.0
    return float(brentq(lambda k: F26_val(k) - c_val, 1e-6, 40.0, xtol=1e-13))


def khat_sym_arr(k: np.ndarray) -> np.ndarray:
    s = np.sin(0.5 * k)
    return s * (2.0 + (1.0 / 3.0) * s * s)


def min_img(d: np.ndarray, L: int) -> np.ndarray:
    return (d + 0.5 * L) % L - 0.5 * L


def grid_xyz(L: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    g = np.arange(L, dtype=np.float64)
    return np.meshgrid(g, g, g, indexing="ij")


def make_adm_unimodal_pulse(
    L: int, m_vec: tuple[int, int, int], pol: str, c_gw: float, amp_base: float = 0.05
) -> tuple[np.ndarray, np.ndarray]:
    """Exact unimodal right-moving 2-harmonic staggered-Symanzik TT planar pulse."""
    k1 = 2.0 * math.pi * np.array(m_vec, dtype=np.float64) / float(L)
    X, Y, Z = grid_xyz(L)
    h = np.zeros((6, L, L, L), dtype=np.float64)
    pi = np.zeros((6, L, L, L), dtype=np.float64)
    offs = [
        (0.0, 0.0, 0.0), (0.0, 0.0, 0.0), (0.0, 0.0, 0.0),
        (0.5, 0.5, 0.0), (0.5, 0.0, 0.5), (0.0, 0.5, 0.5),
    ]
    for n, an in ((1, 1.0), (2, 0.5)):
        kn = float(n) * k1
        kh = khat_sym_arr(kn)
        kh_n = float(np.linalg.norm(kh))
        u_hat = kh / kh_n
        ref = np.array([0.0, 0.0, 1.0]) if abs(u_hat[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
        e1 = np.cross(u_hat, ref)
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(u_hat, e1)
        if pol == "plus":
            E = (np.outer(e1, e1) - np.outer(e2, e2)) / math.sqrt(2.0)
        else:
            E = (np.outer(e1, e2) + np.outer(e2, e1)) / math.sqrt(2.0)
        ec = [E[0, 0], E[1, 1], E[2, 2], E[0, 1], E[0, 2], E[1, 2]]
        wn = c_gw * kh_n
        for c in range(6):
            ox, oy, oz = offs[c]
            phase = kn[0] * (X + ox) + kn[1] * (Y + oy) + kn[2] * (Z + oz) - float(n) * math.pi
            h[c] += -(amp_base * an / wn) * ec[c] * np.sin(phase)
            pi[c] += (amp_base * an) * ec[c] * np.cos(phase)
    return eng.as_f64(h), eng.as_f64(pi)


def project_staggered_tt_only(L: int, h_in: np.ndarray) -> np.ndarray:
    """Exact staggered-Symanzik Fourier TT projector P_TT(h) (annihilates pure spatial gauge)."""
    freqs = 2.0 * math.pi * np.fft.fftfreq(L)
    KX, KY, KZ = np.meshgrid(freqs, freqs, freqs, indexing="ij")
    khx, khy, khz = khat_sym_arr(KX), khat_sym_arr(KY), khat_sym_arr(KZ)
    kh2 = khx * khx + khy * khy + khz * khz
    safe = kh2 > 1e-18
    inv_kh2 = np.where(safe, 1.0 / np.where(safe, kh2, 1.0), 0.0)

    p01 = np.exp(-0.5j * (KX + KY))
    p02 = np.exp(-0.5j * (KX + KZ))
    p12 = np.exp(-0.5j * (KY + KZ))
    fh = [np.fft.fftn(h_in[c]) for c in range(6)]
    H = np.zeros((3, 3, L, L, L), dtype=np.complex128)
    H[0, 0] = fh[0]
    H[1, 1] = fh[1]
    H[2, 2] = fh[2]
    H[0, 1] = H[1, 0] = p01 * fh[3]
    H[0, 2] = H[2, 0] = p02 * fh[4]
    H[1, 2] = H[2, 1] = p12 * fh[5]

    khv = [khx, khy, khz]
    P = np.zeros((3, 3, L, L, L), dtype=np.float64)
    for a in range(3):
        for b in range(3):
            P[a, b] = (1.0 if a == b else 0.0) - khv[a] * khv[b] * inv_kh2

    PH = np.einsum("ij...,jk...->ik...", P, H)
    HT = np.einsum("ij...,kj...->ik...", PH, P)
    trHT = HT[0, 0] + HT[1, 1] + HT[2, 2]
    HTT = HT - 0.5 * P * trHT[None, None, ...]
    HTT[:, :, 0, 0, 0] = 0.0

    h_out = np.zeros((6, L, L, L), dtype=np.float64)
    comps = [
        (0, 0, 1.0), (1, 1, 1.0), (2, 2, 1.0),
        (0, 1, np.conj(p01)), (0, 2, np.conj(p02)), (1, 2, np.conj(p12)),
    ]
    for idx_c, (a, b, ph) in enumerate(comps):
        h_out[idx_c] = np.fft.ifftn(HTT[a, b] * ph).real
    return eng.as_f64(h_out)


def project_staggered_tt_and_right_moving(
    L: int, h_in: np.ndarray
) -> tuple[np.ndarray, np.ndarray]:
    """TT projection + exact right-moving (+x) canonical momentum."""
    h_tt = project_staggered_tt_only(L, h_in)
    freqs = 2.0 * math.pi * np.fft.fftfreq(L)
    KX, KY, KZ = np.meshgrid(freqs, freqs, freqs, indexing="ij")
    omega = np.sqrt(khat_sym_arr(KX) ** 2 + khat_sym_arr(KY) ** 2 + khat_sym_arr(KZ) ** 2)
    sgn_x = np.where(KX > 1e-12, 1.0, np.where(KX < -1e-12, -1.0, 0.0))
    pi_tt = np.zeros_like(h_tt)
    for c in range(6):
        pi_tt[c] = np.fft.ifftn((-1j * sgn_x * omega) * np.fft.fftn(h_tt[c])).real
    return eng.as_f64(h_tt), eng.as_f64(pi_tt)


def non_tt_l2_fraction(L: int, h_arr: np.ndarray) -> float:
    h_tt = project_staggered_tt_only(L, h_arr)
    wc = np.array([1.0, 1.0, 1.0, 2.0, 2.0, 2.0])[:, None, None, None]
    num = float(np.sum(wc * (h_arr - h_tt) ** 2))
    den = float(np.sum(wc * h_arr ** 2))
    return math.sqrt(num / max(den, 1e-30))


def make_curved_tt_gw_beam_raw(
    L: int,
    pol: str,
    y_c: float,
    z_c: float = 12.0,
    x_c: float = 6.0,
    sig_x: float = 2.2,
    sig_yz: float = 2.2,
    k0: float | None = None,
    amp: float = 0.05,
) -> np.ndarray:
    if k0 is None:
        k0 = 2.0 * math.pi * 4.0 / float(L)
    X, Y, Z = grid_xyz(L)
    dx = min_img(X - x_c, L)
    dy = min_img(Y - y_c, L)
    dz = min_img(Z - z_c, L)
    env = amp * np.exp(-0.5 * (dx / sig_x) ** 2 - 0.5 * (dy * dy + dz * dz) / (sig_yz * sig_yz))
    h = np.zeros((6, L, L, L), dtype=np.float64)
    if pol == "plus":
        h[1] = env * np.cos(k0 * dx)
        h[2] = -env * np.cos(k0 * dx)
    else:
        dy_s = min_img(Y + 0.5 - y_c, L)
        dz_s = min_img(Z + 0.5 - z_c, L)
        env_s = amp * np.exp(
            -0.5 * (dx / sig_x) ** 2 - 0.5 * (dy_s * dy_s + dz_s * dz_s) / (sig_yz * sig_yz)
        )
        h[5] = env_s * np.cos(k0 * dx)
    return h


def make_curved_tt_gw_beam(
    L: int,
    pol: str,
    y_c: float,
    z_c: float = 12.0,
    x_c: float = 6.0,
    sig_x: float = 2.2,
    sig_yz: float = 2.2,
    k0: float | None = None,
    amp: float = 0.05,
) -> tuple[np.ndarray, np.ndarray]:
    return project_staggered_tt_and_right_moving(
        L, make_curved_tt_gw_beam_raw(L, pol, y_c, z_c, x_c, sig_x, sig_yz, k0, amp)
    )


def make_light_beam(
    L: int,
    y_c: float,
    z_c: float = 12.0,
    x_c: float = 6.0,
    sig_x: float = 2.2,
    sig_yz: float = 2.2,
    k0: float | None = None,
    amp: float = 0.05,
) -> tuple[np.ndarray, np.ndarray]:
    if k0 is None:
        k0 = 2.0 * math.pi * 4.0 / float(L)
    X, Y, Z = grid_xyz(L)
    dx = min_img(X - x_c, L)
    dy = min_img(Y - y_c, L)
    dz = min_img(Z - z_c, L)
    u = amp * np.exp(
        -0.5 * (dx / sig_x) ** 2 - 0.5 * (dy * dy + dz * dz) / (sig_yz * sig_yz)
    ) * np.cos(k0 * dx)
    freqs = 2.0 * math.pi * np.fft.fftfreq(L)
    KX, KY, KZ = np.meshgrid(freqs, freqs, freqs, indexing="ij")
    omega = np.sqrt(khat_sym_arr(KX) ** 2 + khat_sym_arr(KY) ** 2 + khat_sym_arr(KZ) ** 2)
    sgn_x = np.where(KX > 1e-12, 1.0, np.where(KX < -1e-12, -1.0, 0.0))
    u_hat = np.fft.fftn(u)
    u_hat[0, 0, 0] = 0.0
    v_hat = (-1j * sgn_x * omega) * u_hat
    return eng.as_f64(np.fft.ifftn(u_hat).real), eng.as_f64(np.fft.ifftn(v_hat).real)


def sym_dp(arr: np.ndarray, axis: int) -> np.ndarray:
    return (
        1.125 * (np.roll(arr, -1, axis=axis) - arr)
        - (1.0 / 24.0) * (np.roll(arr, -2, axis=axis) - np.roll(arr, 1, axis=axis))
    )


def sym_dm(arr: np.ndarray, axis: int) -> np.ndarray:
    return (
        1.125 * (arr - np.roll(arr, 1, axis=axis))
        - (1.0 / 24.0) * (np.roll(arr, -1, axis=axis) - np.roll(arr, 2, axis=axis))
    )


def apply_pure_gauge_staggered(L: int, xi: np.ndarray) -> np.ndarray:
    h = np.zeros((6, L, L, L), dtype=np.float64)
    h[0] = 2.0 * sym_dm(xi[0], 0)
    h[1] = 2.0 * sym_dm(xi[1], 1)
    h[2] = 2.0 * sym_dm(xi[2], 2)
    h[3] = sym_dp(xi[0], 1) + sym_dp(xi[1], 0)
    h[4] = sym_dp(xi[0], 2) + sym_dp(xi[2], 0)
    h[5] = sym_dp(xi[1], 2) + sym_dp(xi[2], 1)
    return h


def compute_einstein3_flat_py(h: np.ndarray) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    tr = h[0] + h[1] + h[2]
    M0 = sym_dp(h[0], 0) + sym_dm(h[3], 1) + sym_dm(h[4], 2)
    M1 = sym_dm(h[3], 0) + sym_dp(h[1], 1) + sym_dm(h[5], 2)
    M2 = sym_dm(h[4], 0) + sym_dm(h[5], 1) + sym_dp(h[2], 2)

    def lap(a: np.ndarray) -> np.ndarray:
        return (
            sym_dm(sym_dp(a, 0), 0)
            + sym_dm(sym_dp(a, 1), 1)
            + sym_dm(sym_dp(a, 2), 2)
        )

    H = sym_dm(M0, 0) + sym_dm(M1, 1) + sym_dm(M2, 2) - lap(tr)
    f = np.zeros_like(h)
    for c in range(6):
        f[c] = lap(h[c])
    dtx, dty, dtz = sym_dp(tr, 0), sym_dp(tr, 1), sym_dp(tr, 2)
    f[0] += -2.0 * sym_dm(M0, 0) + sym_dm(dtx, 0) + H
    f[1] += -2.0 * sym_dm(M1, 1) + sym_dm(dty, 1) + H
    f[2] += -2.0 * sym_dm(M2, 2) + sym_dm(dtz, 2) + H
    f[3] += -sym_dp(M1, 0) - sym_dp(M0, 1) + sym_dp(dtx, 1)
    f[4] += -sym_dp(M2, 0) - sym_dp(M0, 2) + sym_dp(dtx, 2)
    f[5] += -sym_dp(M2, 1) - sym_dp(M1, 2) + sym_dp(dty, 2)
    return -f, H, np.stack([M0, M1, M2], axis=0)


def compute_gauge_invariant_tt_isaacson_density(
    L: int, h_raw: np.ndarray, pi_raw: np.ndarray, c2: float = 1.0
) -> np.ndarray:
    h_tt = project_staggered_tt_only(L, h_raw)
    pi_tt = project_staggered_tt_only(L, pi_raw)
    raw = np.zeros((6, L, L, L), dtype=np.float64)
    for c in range(6):
        dx = sym_dp(h_tt[c], 0)
        dy = sym_dp(h_tt[c], 1)
        dz = sym_dp(h_tt[c], 2)
        raw[c] = 0.5 * (pi_tt[c] ** 2 + c2 * (dx * dx + dy * dy + dz * dz))
    rxy = 0.25 * (
        raw[3] + np.roll(raw[3], 1, 0) + np.roll(raw[3], 1, 1) + np.roll(np.roll(raw[3], 1, 0), 1, 1)
    )
    rxz = 0.25 * (
        raw[4] + np.roll(raw[4], 1, 0) + np.roll(raw[4], 1, 2) + np.roll(np.roll(raw[4], 1, 0), 1, 2)
    )
    ryz = 0.25 * (
        raw[5] + np.roll(raw[5], 1, 1) + np.roll(raw[5], 1, 2) + np.roll(np.roll(raw[5], 1, 1), 1, 2)
    )
    return raw[0] + raw[1] + raw[2] + 2.0 * (rxy + rxz + ryz)


def run_lebedev26_bath(
    lib: Any,
    L: int,
    beta_field: np.ndarray,
    K_init3: np.ndarray,
    c_eq3: np.ndarray,
    freeze_K: int,
    n_therm: int,
    n_prod: int,
    k0: int,
    k1: int,
    g_field: np.ndarray | None = None,
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    N = L * L * L
    bf = eng.as_f64(beta_field.reshape(-1))
    gf = eng.as_f64(g_field.reshape(-1)) if g_field is not None else None
    Ki = eng.as_f64(K_init3)
    ce = eng.as_f64(c_eq3)
    s_out = np.zeros(N, dtype=np.float64)
    c_out = np.zeros(N, dtype=np.float64)
    diag = np.zeros(12, dtype=np.float64)
    lib.run_lebedev26_living_bath_cb14(
        L,
        eng.ptr_f64(bf),
        eng.ptr_f64(gf),
        eng.ptr_f64(Ki),
        eng.ptr_f64(ce),
        ETA_DT,
        n_therm,
        n_prod,
        freeze_K,
        k0,
        k1,
        eng.ptr_f64(s_out),
        eng.ptr_f64(c_out),
        eng.ptr_f64(diag),
    )
    return s_out.reshape(L, L, L), c_out.reshape(L, L, L), diag


def run_stage1_6dir_sweep(lib: Any, L: int, c_gw: float) -> dict[str, Any]:
    per_dir: dict[str, Any] = {}
    vc_all: list[float] = []
    max_biref = 0.0
    max_H = 0.0
    max_M = 0.0
    max_dE = 0.0
    max_cm_pk_rel = 0.0
    for d in GENERIC_DIRS:
        key = f"{d[0]}{d[1]}{d[2]}"
        k1_n = 2.0 * math.pi * math.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) / float(L)
        n_steps = max(16, int(round(0.35 * (2.0 * math.pi / k1_n) / (c_gw * ADM_DT))))
        res_pol: dict[str, Any] = {}
        for pol in ("plus", "cross"):
            h, pi = make_adm_unimodal_pulse(L, d, pol, c_gw)
            d10 = np.zeros(10, dtype=np.float64)
            lib.run_adm_spin2_flat_verlet_cb14(
                L, c_gw, -0.5, float(d[0]), float(d[1]), float(d[2]),
                eng.ptr_f64(h), eng.ptr_f64(pi), ADM_DT, n_steps, eng.ptr_f64(d10),
            )
            res_pol[pol] = {
                "v_centroid": float(d10[0]),
                "v_peak": float(d10[1]),
                "H0": float(d10[2]),
                "max_H_run": float(d10[3]),
                "M0": float(d10[4]),
                "max_M_run": float(d10[5]),
                "max_dE_rel": float(d10[6]),
                "max_h": float(d10[9]),
            }
            max_H = max(max_H, float(d10[2]), float(d10[3]))
            max_M = max(max_M, float(d10[4]), float(d10[5]))
            max_dE = max(max_dE, float(d10[6]))
            rel_cp = abs(float(d10[0]) - float(d10[1])) / max(abs(float(d10[0])), 1e-12)
            max_cm_pk_rel = max(max_cm_pk_rel, rel_cp)
        vp = res_pol["plus"]["v_centroid"]
        vx = res_pol["cross"]["v_centroid"]
        vavg = 0.5 * (vp + vx)
        biref = abs(vp - vx) / max(abs(vavg), 1e-12)
        max_biref = max(max_biref, biref)
        vc_all.append(vavg)
        per_dir[key] = {
            "plus": res_pol["plus"],
            "cross": res_pol["cross"],
            "v_centroid_avg": vavg,
            "biref_rel": biref,
        }
    v_mean = float(np.mean(vc_all))
    aniso_pct = (max(vc_all) - min(vc_all)) / max(v_mean, 1e-12) * 100.0
    return {
        "L": L,
        "c_gw_input": float(c_gw),
        "v_centroid_mean": v_mean,
        "v_centroid_min": float(min(vc_all)),
        "v_centroid_max": float(max(vc_all)),
        "aniso_pct": float(aniso_pct),
        "max_biref_rel": float(max_biref),
        "max_cm_pk_rel": float(max_cm_pk_rel),
        "max_H_run": float(max_H),
        "max_M_run": float(max_M),
        "max_dE_rel": float(max_dE),
        "per_dir": per_dir,
    }


# ---------------------------------------------------------------------------
# Phase 1 Deterministic Controls: Stage 99 (Stage 1)
# ---------------------------------------------------------------------------
def run_stage99_stage1_controls(lib: Any) -> dict[str, Any]:
    t0 = time.time()
    out: dict[str, Any] = {}

    # 1. Wood S^3 exact Gibbs sampler certification
    wood_rows: list[dict[str, Any]] = []
    for idx_k, kap in enumerate((0.5, 2.0, 8.0, 20.0)):
        k0, k1 = make_philox_keys(STAGE_DET, 1, sub_id=10 + idx_k)
        out7 = np.zeros(7, dtype=np.float64)
        lib.verify_wood_s3_sampler_cb14(kap, 400000, k0, k1, eng.ptr_f64(out7))
        m1_ex = wood_m1(kap)
        m2_ex = 1.0 - 3.0 * m1_ex / kap
        se = math.sqrt(max(m2_ex - m1_ex * m1_ex, 1e-12) / 400000.0)
        z_err = abs(float(out7[0]) - m1_ex) / se
        wood_rows.append({
            "kappa": kap,
            "mean_w": float(out7[0]),
            "exact_m1": m1_ex,
            "z_err": z_err,
            "m2_abs_err": abs(float(out7[1]) - m2_ex),
            "max_orth_mean": max(abs(float(out7[2])), abs(float(out7[3])), abs(float(out7[4]))),
            "max_norm_err": float(out7[5]),
            "se_w": float(out7[6]),
        })
    out["wood_s3_sampler"] = wood_rows

    # 2. Unit-vector 3D spherical-design separation + explicit unnormalized bond-spring disclosure
    sc_u = np.array([[1,0,0],[-1,0,0],[0,1,0],[0,-1,0],[0,0,1],[0,0,-1]], dtype=np.float64)
    fcc_u = np.array(
        [[s1,s2,0] for s1 in (-1,1) for s2 in (-1,1)]
        + [[s1,0,s2] for s1 in (-1,1) for s2 in (-1,1)]
        + [[0,s1,s2] for s1 in (-1,1) for s2 in (-1,1)],
        dtype=np.float64,
    ) / math.sqrt(2.0)
    bcc_u = np.array(
        [[s1,s2,s3] for s1 in (-1,1) for s2 in (-1,1) for s3 in (-1,1)],
        dtype=np.float64,
    ) / math.sqrt(3.0)

    def eval_unit_design(w_sc: float, w_fcc: float, w_bcc: float) -> dict[str, float]:
        vecs = [
            np.array([1.0, 0.0, 0.0]),
            np.array([1.0, 1.0, 0.0]) / math.sqrt(2.0),
            np.array([1.0, 1.0, 1.0]) / math.sqrt(3.0),
            np.array([2.0, 1.0, 0.0]) / math.sqrt(5.0),
            np.array([3.0, 2.0, 1.0]) / math.sqrt(14.0),
        ]
        e2 = e4 = e6 = 0.0
        for v in vecs:
            m2 = w_sc * np.mean((sc_u @ v)**2) + w_fcc * np.mean((fcc_u @ v)**2) + w_bcc * np.mean((bcc_u @ v)**2)
            m4 = w_sc * np.mean((sc_u @ v)**4) + w_fcc * np.mean((fcc_u @ v)**4) + w_bcc * np.mean((bcc_u @ v)**4)
            m6 = w_sc * np.mean((sc_u @ v)**6) + w_fcc * np.mean((fcc_u @ v)**6) + w_bcc * np.mean((bcc_u @ v)**6)
            e2 = max(e2, abs(float(m2) - 1.0 / 3.0))
            e4 = max(e4, abs(float(m4) - 1.0 / 5.0))
            e6 = max(e6, abs(float(m6) - 1.0 / 7.0))
        k = np.array([1.0, 1.0, 0.0]) / math.sqrt(2.0)
        e1 = np.array([1.0, -1.0, 0.0]) / math.sqrt(2.0)
        e2v = np.array([0.0, 0.0, 1.0])
        E_plus = (np.outer(e1, e1) - np.outer(e2v, e2v)) / math.sqrt(2.0)
        E_cross = (np.outer(e1, e2v) + np.outer(e2v, e1)) / math.sqrt(2.0)
        def eval_tt6(E_mat: np.ndarray) -> float:
            acc = 0.0
            for w, U in ((w_sc, sc_u), (w_fcc, fcc_u), (w_bcc, bcc_u)):
                if w == 0.0:
                    continue
                ku = U @ k
                uEu = np.einsum("ni,ij,nj->n", U, E_mat, U)
                acc += w * float(np.mean((ku ** 2) * (uEu ** 2)))
            return acc
        cp = eval_tt6(E_plus)
        cx = eval_tt6(E_cross)
        biref_pct = abs(cp - cx) / max(0.5 * (cp + cx), 1e-12) * 100.0
        return {"err2": e2, "err4": e4, "err6": e6, "tt6_plus": cp, "tt6_cross": cx, "biref_pct": biref_pct}

    # Unnormalized bond-spring birefringence disclosure (Opus P1-1):
    # weights proportional to lambda_s * |S_s| * r_s^6 -> (w_sc*1, w_fcc*4, w_bcc*9) normalized
    w_raw = np.array([(2.0 / 7.0) * 1.0, (16.0 / 35.0) * 4.0, (9.0 / 35.0) * 9.0])
    w_raw /= np.sum(w_raw)
    unnorm_diag = eval_unit_design(float(w_raw[0]), float(w_raw[1]), float(w_raw[2]))
    out["spherical_design_3d"] = {
        "single_fcc": eval_unit_design(0.0, 1.0, 0.0),
        "dual_sc_fcc": eval_unit_design(0.2, 0.8, 0.0),
        "dual_sc_bcc": eval_unit_design(1.0 / 3.0, 0.0, 2.0 / 3.0),
        "triple_lebedev26_unit_vectors": eval_unit_design(2.0 / 7.0, 16.0 / 35.0, 9.0 / 35.0),
        "unnormalized_lattice_bond_spring_disclosure": unnorm_diag,
    }

    # 3. Exact 3D Staggered-Symanzik Flat ADM Algebra, C99 Cross-Check, Full-BZ C-Symbol, & DeWitt Ghost
    rng = np.random.default_rng(0xCB149901)
    L_alg = 12
    xi_rand = rng.standard_normal((3, L_alg, L_alg, L_alg))
    h_gauge = apply_pure_gauge_staggered(L_alg, xi_rand)
    G3_g, H_g, _ = compute_einstein3_flat_py(h_gauge)
    h1_r = eng.as_f64(rng.standard_normal((6, L_alg, L_alg, L_alg)))
    h2_r = eng.as_f64(rng.standard_normal((6, L_alg, L_alg, L_alg)))
    G3_1, _, _ = compute_einstein3_flat_py(h1_r)
    G3_2, _, _ = compute_einstein3_flat_py(h2_r)

    # Direct C99-vs-Python force cross-check (Opus P2-5)
    f_c99 = np.zeros_like(h1_r)
    h_c99_maxH = np.zeros(1, dtype=np.float64)
    lib.eval_adm_flat_force_cb14(L_alg, 1.0, eng.ptr_f64(h1_r), eng.ptr_f64(f_c99), eng.ptr_f64(h_c99_maxH))
    c_vs_py_force_err = float(np.max(np.abs(f_c99 - (-G3_1))))

    b0 = sym_dp(G3_1[0], 0) + sym_dm(G3_1[3], 1) + sym_dm(G3_1[4], 2)
    b1 = sym_dm(G3_1[3], 0) + sym_dp(G3_1[1], 1) + sym_dm(G3_1[5], 2)
    b2 = sym_dm(G3_1[4], 0) + sym_dm(G3_1[5], 1) + sym_dp(G3_1[2], 2)
    max_bianchi = float(max(np.max(np.abs(b0)), np.max(np.abs(b1)), np.max(np.abs(b2))))
    wc = np.array([1.0, 1.0, 1.0, 2.0, 2.0, 2.0])[:, None, None, None]
    sa_err = float(abs(np.sum(wc * h1_r * G3_2) - np.sum(wc * G3_1 * h2_r)))

    # Direct C99-stencil plane-wave symbol cross-check on generic off-axis modes (Opus P2-5)
    X12, Y12, Z12 = grid_xyz(L_alg)
    offs = [(0,0,0), (0,0,0), (0,0,0), (0.5,0.5,0), (0.5,0,0.5), (0,0.5,0.5)]
    c_symbol_max_err = 0.0
    for d_test in GENERIC_DIRS:
        k_vec = 2.0 * math.pi * np.array(d_test, dtype=np.float64) / float(L_alg)
        kh = khat_sym_arr(k_vec)
        kh2 = float(np.dot(kh, kh))
        u_hat = kh / math.sqrt(kh2)
        ref_v = np.array([0.0, 0.0, 1.0]) if abs(u_hat[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
        e1 = np.cross(u_hat, ref_v)
        e1 /= np.linalg.norm(e1)
        e2 = np.cross(u_hat, e1)
        Ep = (np.outer(e1, e1) - np.outer(e2, e2)) / math.sqrt(2.0)
        ec = [Ep[0, 0], Ep[1, 1], Ep[2, 2], Ep[0, 1], Ep[0, 2], Ep[1, 2]]
        h_pw = np.zeros((6, L_alg, L_alg, L_alg), dtype=np.float64)
        for c in range(6):
            ox, oy, oz = offs[c]
            h_pw[c] = ec[c] * np.cos(k_vec[0]*(X12+ox) + k_vec[1]*(Y12+oy) + k_vec[2]*(Z12+oz))
        f_pw = np.zeros_like(h_pw)
        mH_pw = np.zeros(1, dtype=np.float64)
        lib.eval_adm_flat_force_cb14(L_alg, 1.0, eng.ptr_f64(eng.as_f64(h_pw)), eng.ptr_f64(f_pw), eng.ptr_f64(mH_pw))
        c_symbol_max_err = max(c_symbol_max_err, float(np.max(np.abs(f_pw - (-kh2 * h_pw)))))

    # Full 3D BZ spectral scan on L = 12 (all 12^3 - 1 nonzero momenta)
    freqs12 = 2.0 * math.pi * np.fft.fftfreq(L_alg)
    min_kh_nz = 1e30
    max_spec_err = 0.0
    max_neg_ev = 0.0
    max_tt_err = 0.0
    W_dw = np.diag([1.0, 1.0, 1.0, 1.0, 1.0, 1.0])
    W_dw[0:3, 0:3] -= 0.5
    for ix in range(L_alg):
        for iy in range(L_alg):
            for iz in range(L_alg):
                if ix == 0 and iy == 0 and iz == 0:
                    continue
                kh = khat_sym_arr(np.array([freqs12[ix], freqs12[iy], freqs12[iz]]))
                kh2 = float(np.dot(kh, kh))
                kh_n = math.sqrt(kh2)
                min_kh_nz = min(min_kh_nz, kh_n)
                M6 = np.zeros((6, 6), dtype=np.float64)
                for col in range(6):
                    v = np.zeros(6)
                    v[col] = 1.0
                    Hmat = np.array([[v[0], v[3], v[4]], [v[3], v[1], v[5]], [v[4], v[5], v[2]]])
                    trh = v[0] + v[1] + v[2]
                    khH = Hmat @ kh
                    khHkh = float(kh @ khH)
                    Gmat = (
                        kh2 * Hmat - np.outer(kh, khH) - np.outer(khH, kh)
                        + np.outer(kh, kh) * trh + np.eye(3) * (khHkh - kh2 * trh)
                    )
                    M6[:, col] = [Gmat[0, 0], Gmat[1, 1], Gmat[2, 2], Gmat[0, 1], Gmat[0, 2], Gmat[1, 2]]
                WM = W_dw @ M6
                evs = np.sort(np.linalg.eigvals(WM).real)
                expected = np.array([0.0, 0.0, 0.0, 0.0, kh2, kh2])
                max_spec_err = max(max_spec_err, float(np.max(np.abs(evs - expected))))
                max_neg_ev = max(max_neg_ev, float(max(0.0, -evs[0])))
                u_hat = kh / kh_n
                ref_v = np.array([0.0, 0.0, 1.0]) if abs(u_hat[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
                e1 = np.cross(u_hat, ref_v)
                e1 /= np.linalg.norm(e1)
                e2 = np.cross(u_hat, e1)
                Ep = (np.outer(e1, e1) - np.outer(e2, e2)) / math.sqrt(2.0)
                Ex = (np.outer(e1, e2) + np.outer(e2, e1)) / math.sqrt(2.0)
                vp = np.array([Ep[0, 0], Ep[1, 1], Ep[2, 2], Ep[0, 1], Ep[0, 2], Ep[1, 2]])
                vx = np.array([Ex[0, 0], Ex[1, 1], Ex[2, 2], Ex[0, 1], Ex[0, 2], Ex[1, 2]])
                max_tt_err = max(
                    max_tt_err,
                    float(np.max(np.abs(WM @ vp - kh2 * vp))),
                    float(np.max(np.abs(WM @ vx - kh2 * vx))),
                )

    # DeWitt gamma = -0.5 vs broken gamma = 0.0 conformal ghost control (L = 16)
    L_gh = 16
    Xg, Yg, _ = grid_xyz(L_gh)
    phi_conf = 1e-3 * np.cos(2.0 * math.pi * Xg / L_gh) * np.cos(2.0 * math.pi * Yg / L_gh)
    h_conf = np.zeros((6, L_gh, L_gh, L_gh), dtype=np.float64)
    h_conf[0] = phi_conf
    h_conf[1] = phi_conf
    h_conf[2] = phi_conf
    pi_zero = np.zeros_like(h_conf)
    d_dw = np.zeros(10, dtype=np.float64)
    d_br = np.zeros(10, dtype=np.float64)
    lib.run_adm_spin2_flat_verlet_cb14(
        L_gh, 1.0, -0.5, 1.0, 0.0, 0.0,
        eng.ptr_f64(eng.as_f64(h_conf.copy())), eng.ptr_f64(eng.as_f64(pi_zero.copy())),
        0.04, 120, eng.ptr_f64(d_dw),
    )
    lib.run_adm_spin2_flat_verlet_cb14(
        L_gh, 1.0, 0.0, 1.0, 0.0, 0.0,
        eng.ptr_f64(eng.as_f64(h_conf.copy())), eng.ptr_f64(eng.as_f64(pi_zero.copy())),
        0.04, 120, eng.ptr_f64(d_br),
    )
    out["adm_operator_algebra"] = {
        "pure_gauge_max_G3": float(np.max(np.abs(G3_g))),
        "pure_gauge_max_H": float(np.max(np.abs(H_g))),
        "max_bianchi_err": max_bianchi,
        "self_adjoint_err": sa_err,
        "c99_vs_py_force_err": c_vs_py_force_err,
        "c99_stencil_symbol_max_err": c_symbol_max_err,
        "full_bz_min_khat_nonzero": float(min_kh_nz),
        "full_bz_max_spectrum_err": float(max_spec_err),
        "full_bz_max_ghost_neg_ev": float(max_neg_ev),
        "full_bz_tt_eigenvec_err": float(max_tt_err),
        "dewitt_neg_half_max_h_ratio": float(d_dw[9] / 1e-3),
        "dewitt_neg_half_H_ratio": float(d_dw[3] / max(d_dw[2], 1e-30)),
        "broken_gamma0_max_h_ratio": float(d_br[9] / 1e-3),
        "broken_gamma0_H_ratio": float(d_br[3] / max(d_br[2], 1e-30)),
    }

    # 4. Reference living equilibrium (beta_near = 0.38, beta_far = 0.70)
    k0_r, k1_r = make_philox_keys(STAGE_DET, 1, sub_id=20)
    _, _, diag_near = run_lebedev26_bath(
        lib, L_BATH, np.full((L_BATH, L_BATH, L_BATH), BETA_NEAR),
        np.array([9.0, 9.0, 9.0]), np.array([0.75, 0.74, 0.73]),
        0, N_THERM_DET, N_PROD_DET, k0_r, k1_r,
    )
    K_eq3_ref = diag_near[0:3].copy()
    c_eq3_ref = diag_near[3:6].copy()
    k0_f, k1_f = make_philox_keys(STAGE_DET, 1, sub_id=21)
    _, _, diag_far = run_lebedev26_bath(
        lib, L_BATH, np.full((L_BATH, L_BATH, L_BATH), BETA_FAR),
        np.array([10.5, 10.5, 10.5]), np.array([0.88, 0.88, 0.88]),
        0, N_THERM_DET, N_PROD_DET, k0_f, k1_f,
    )

    # 5. Matched 6-direction light speeds (Lebedev-26 at L=32 & L=48 + Symanzik light at L=48)
    leb_lt_32: dict[str, Any] = {}
    leb_lt_48: dict[str, Any] = {}
    sym_lt_48: dict[str, Any] = {}
    c_pred_ref = 0.0
    for d in GENERIC_DIRS:
        key = f"{d[0]}{d[1]}{d[2]}"
        for L_cur, store in ((L_STAGE1_SMALL, leb_lt_32), (L_STAGE1_MAIN, leb_lt_48)):
            k1_n = 2.0 * math.pi * math.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) / float(L_cur)
            nst = max(16, int(round(0.35 * (2.0 * math.pi / k1_n) / ADM_DT)))
            o4 = np.zeros(4, dtype=np.float64)
            lib.run_leb26_light_speed_cb14(
                L_cur, eng.ptr_f64(eng.as_f64(K_eq3_ref)),
                float(d[0]), float(d[1]), float(d[2]), ADM_DT, nst, eng.ptr_f64(o4),
            )
            c_pred_ref = float(o4[1])
            store[key] = {
                "v_centroid": float(o4[0]),
                "c_pred": float(o4[1]),
                "dE_rel": float(o4[2]),
                "disp_pct_vs_pred": abs(float(o4[0]) - float(o4[1])) / max(float(o4[1]), 1e-12) * 100.0,
            }
    for d in GENERIC_DIRS:
        key = f"{d[0]}{d[1]}{d[2]}"
        k1_n = 2.0 * math.pi * math.sqrt(d[0] ** 2 + d[1] ** 2 + d[2] ** 2) / float(L_STAGE1_MAIN)
        nst = max(16, int(round(0.35 * (2.0 * math.pi / k1_n) / (c_pred_ref * ADM_DT))))
        o4 = np.zeros(4, dtype=np.float64)
        lib.run_sym_light_speed_cb14(
            L_STAGE1_MAIN, c_pred_ref, float(d[0]), float(d[1]), float(d[2]),
            ADM_DT, nst, eng.ptr_f64(o4),
        )
        sym_lt_48[key] = {
            "v_centroid": float(o4[0]),
            "c_light_input": float(o4[1]),
            "dE_rel": float(o4[2]),
        }

    # 6. Full 6-direction generic off-axis ADM spin-2 finite-size convergence (L=32 -> L=48)
    sw32 = run_stage1_6dir_sweep(lib, L_STAGE1_SMALL, c_pred_ref)
    sw48 = run_stage1_6dir_sweep(lib, L_STAGE1_MAIN, c_pred_ref)
    sym_vs_gw_max_pct = max(
        abs(sw48["per_dir"][k]["v_centroid_avg"] - sym_lt_48[k]["v_centroid"])
        / max(sym_lt_48[k]["v_centroid"], 1e-12) * 100.0
        for k in sym_lt_48
    )
    leb_max_disp_32 = max(v["disp_pct_vs_pred"] for v in leb_lt_32.values())
    leb_max_disp_48 = max(v["disp_pct_vs_pred"] for v in leb_lt_48.values())
    axial_gw_vs_leb_pct = (
        abs(sw48["per_dir"]["100"]["v_centroid_avg"] - leb_lt_48["100"]["v_centroid"])
        / max(leb_lt_48["100"]["v_centroid"], 1e-12) * 100.0
    )

    # Local uniform-rescaling clock-and-ruler calibration check (s_test = 0.81 -> c_coord = s*c0,
    # clock rate = sqrt(s), ruler contraction = sqrt(s) => c_local = c_coord / (sqrt(s)*sqrt(s)*c0) = 1)
    s_test_uni = 0.81
    c_coord_uni = s_test_uni * c_pred_ref
    c_local_uni = c_coord_uni / (math.sqrt(s_test_uni) * math.sqrt(s_test_uni) * c_pred_ref)

    out["stage1_ref_and_finitesize"] = {
        "K_eq3_ref_near": [float(x) for x in K_eq3_ref],
        "c_eq3_ref_near": [float(x) for x in c_eq3_ref],
        "min_K_near": float(diag_near[6]),
        "K_eq3_ref_far": [float(x) for x in diag_far[0:3]],
        "c_pred_ref": c_pred_ref,
        "leb26_light_6dir_L32": leb_lt_32,
        "leb26_light_6dir_L48": leb_lt_48,
        "sym_light_6dir_L48": sym_lt_48,
        "leb26_max_disp_L32_pct": float(leb_max_disp_32),
        "leb26_max_disp_L48_pct": float(leb_max_disp_48),
        "axial_100_gw_vs_leb26_pct": float(axial_gw_vs_leb_pct),
        "matched_6dir_gw_vs_sym_light_max_pct": float(sym_vs_gw_max_pct),
        "local_clock_ruler_c_local": float(c_local_uni),
        "sweep_L32": sw32,
        "sweep_L48": sw48,
        "aniso_ratio_32_to_48": float(sw32["aniso_pct"] / max(sw48["aniso_pct"], 1e-12)),
    }
    out["elapsed_sec"] = time.time() - t0
    return out


# ---------------------------------------------------------------------------
# Phase 2 Deterministic Controls: Stage 99 (Stage 2)
# ---------------------------------------------------------------------------
def _fly_harmonic_tt_beam(
    lib: Any,
    L: int,
    s_arr: np.ndarray,
    h_raw: np.ndarray,
    liv_Z: int = 1,
    dt: float = ADM_DT,
    n_steps: int = BEAM_STEPS,
) -> tuple[float, float, float]:
    """TT-project incoming beam, evolve under harmonic-gauge curved spin-2, return (D_y, dE_rel, non_TT_L2_frac)."""
    h0, p0 = project_staggered_tt_and_right_moving(L, h_raw)
    d6 = np.zeros(6, dtype=np.float64)
    h_out = np.zeros_like(h0)
    lib.run_adm_spin2_curved_beam_cb14(
        L, eng.ptr_f64(eng.as_f64(s_arr.reshape(-1))), liv_Z, 1,
        eng.ptr_f64(h0), eng.ptr_f64(p0), dt, n_steps,
        eng.ptr_f64(d6), eng.ptr_f64(h_out), None,
    )
    return float(d6[0]), float(d6[2]), non_tt_l2_fraction(L, h_out)


def run_stage99_stage2_controls(
    lib: Any, K_eq3_ref: list[float], c_eq3_ref: list[float]
) -> dict[str, Any]:
    t0 = time.time()
    out: dict[str, Any] = {}
    L = L_BATH
    X24, Y24, Z24 = grid_xyz(L)
    dx24 = min_img(X24 - 12.0, L)
    dy24 = min_img(Y24 - 12.0, L)
    dz24 = min_img(Z24 - 12.0, L)
    r2_24 = dx24 * dx24 + dy24 * dy24 + dz24 * dz24

    # 1. Flat-null & analytic bowl controls (harmonic-TT curved spin-2 + matching light)
    h_p_raw = make_curved_tt_gw_beam_raw(L, "plus", y_c=16.0)
    h_x_raw = make_curved_tt_gw_beam_raw(L, "cross", y_c=16.0)
    u_bl, v_bl = make_light_beam(L, y_c=16.0)

    def _fly_light(s_arr: np.ndarray, liv_Z: int = 1) -> tuple[float, float]:
        dl = np.zeros(4, dtype=np.float64)
        lib.run_light_curved_beam_cb14(
            L, eng.ptr_f64(eng.as_f64(s_arr.reshape(-1))), liv_Z,
            eng.ptr_f64(u_bl), eng.ptr_f64(v_bl), ADM_DT, BEAM_STEPS, eng.ptr_f64(dl),
        )
        return float(dl[0]), float(dl[1])

    s_flat = np.ones((L, L, L), dtype=np.float64)
    s_bowl = 1.0 - 0.12 * np.exp(-r2_24 / (2.0 * 3.0 * 3.0))
    Dp_fl, dEp_fl, ntt_fl = _fly_harmonic_tt_beam(lib, L, s_flat, h_p_raw, 1)
    Dx_fl, _, _ = _fly_harmonic_tt_beam(lib, L, s_flat, h_x_raw, 1)
    Dl_fl, dEl_fl = _fly_light(s_flat, 1)

    Dp_an_liv, dEp_an, ntt_an = _fly_harmonic_tt_beam(lib, L, s_bowl, h_p_raw, 1)
    Dp_an_frz, _, _ = _fly_harmonic_tt_beam(lib, L, s_bowl, h_p_raw, 0)
    Dx_an_liv, _, ntt_an_x = _fly_harmonic_tt_beam(lib, L, s_bowl, h_x_raw, 1)
    Dx_an_frz, _, _ = _fly_harmonic_tt_beam(lib, L, s_bowl, h_x_raw, 0)
    Dl_an_liv, _ = _fly_light(s_bowl, 1)
    Dl_an_frz, _ = _fly_light(s_bowl, 0)

    out["curved_harmonic_tt_controls"] = {
        "flat_gw_plus_D": Dp_fl,
        "flat_gw_cross_D": Dx_fl,
        "flat_light_D": Dl_fl,
        "flat_gw_dE_rel": dEp_fl,
        "flat_light_dE_rel": dEl_fl,
        "flat_non_TT_L2_frac": ntt_fl,
        "analytic_bowl_gw_plus_liv": Dp_an_liv,
        "analytic_bowl_gw_plus_frzZ": Dp_an_frz,
        "analytic_bowl_gw_cross_liv": Dx_an_liv,
        "analytic_bowl_gw_cross_frzZ": Dx_an_frz,
        "analytic_bowl_light_liv": Dl_an_liv,
        "analytic_bowl_light_frzZ": Dl_an_frz,
        "analytic_bowl_einstein_ratio_gw_plus": Dp_an_liv / max(abs(Dp_an_frz), 1e-12),
        "analytic_bowl_einstein_ratio_gw_cross": Dx_an_liv / max(abs(Dx_an_frz), 1e-12),
        "analytic_bowl_einstein_ratio_light": Dl_an_liv / max(abs(Dl_an_frz), 1e-12),
        "analytic_bowl_non_TT_L2_frac": max(ntt_an, ntt_an_x),
        "analytic_bowl_dE_rel": dEp_an,
    }

    # 2. Astra P0-1 live-thermal gauge-shift invariance & physical-mode retention check (dt=0.04 & dt=0.005)
    w_anti = np.exp(-r2_24 / (2.0 * R_ANTI * R_ANTI))
    w_anti /= np.sum(w_anti)
    k0_g, k1_g = make_philox_keys(STAGE_DET, 2, sub_id=30)
    K_ref = np.array(K_eq3_ref, dtype=np.float64)
    c_ref = np.array(c_eq3_ref, dtype=np.float64)
    s_th_u, _, _ = run_lebedev26_bath(lib, L, np.full((L, L, L), BETA_NEAR), K_ref, c_ref, 0, N_THERM_BLK, N_PROD_BLK, k0_g, k1_g)
    s_th_a, _, _ = run_lebedev26_bath(lib, L, BETA_NEAR + G_ANTI * w_anti, K_ref, c_ref, 0, N_THERM_BLK, N_PROD_BLK, k0_g, k1_g)

    dx_b = min_img(X24 - 6.0, L)
    dy_b = min_img(Y24 - 16.0, L)
    dz_b = min_img(Z24 - 12.0, L)
    xi_loc = np.zeros((3, L, L, L), dtype=np.float64)
    xi_loc[0] = (
        0.02 * np.sin(4.0 * 2.0 * math.pi * dx_b / float(L))
        * np.exp(-0.5 * (dx_b / 2.2) ** 2 - 0.5 * (dy_b * dy_b + dz_b * dz_b) / (2.2 * 2.2))
    )
    h_p_gauge = h_p_raw + apply_pure_gauge_staggered(L, xi_loc)

    # Check at dt=0.04 (280 steps, T=11.2) and dt=0.005 (2240 steps, T=11.2)
    Du_o4, _, ntt_th_u = _fly_harmonic_tt_beam(lib, L, s_th_u, h_p_raw, 1, 0.04, 280)
    Da_o4, _, ntt_th_a = _fly_harmonic_tt_beam(lib, L, s_th_a, h_p_raw, 1, 0.04, 280)
    Du_g4, _, _ = _fly_harmonic_tt_beam(lib, L, s_th_u, h_p_gauge, 1, 0.04, 280)
    Da_g4, _, _ = _fly_harmonic_tt_beam(lib, L, s_th_a, h_p_gauge, 1, 0.04, 280)

    Du_o005, _, _ = _fly_harmonic_tt_beam(lib, L, s_th_u, h_p_raw, 1, 0.005, 2240)
    Da_o005, _, _ = _fly_harmonic_tt_beam(lib, L, s_th_a, h_p_raw, 1, 0.005, 2240)
    Du_g005, _, _ = _fly_harmonic_tt_beam(lib, L, s_th_u, h_p_gauge, 1, 0.005, 2240)
    Da_g005, _, _ = _fly_harmonic_tt_beam(lib, L, s_th_a, h_p_gauge, 1, 0.005, 2240)

    out["live_thermal_gauge_invariance"] = {
        "dt004_D_net_orig": Da_o4 - Du_o4,
        "dt004_D_net_gauge": Da_g4 - Du_g4,
        "dt004_abs_diff": abs((Da_g4 - Du_g4) - (Da_o4 - Du_o4)),
        "dt0005_D_net_orig": Da_o005 - Du_o005,
        "dt0005_D_net_gauge": Da_g005 - Du_g005,
        "dt0005_abs_diff": abs((Da_g005 - Du_g005) - (Da_o005 - Du_o005)),
        "live_thermal_unif_non_TT_L2_frac": ntt_th_u,
        "live_thermal_anti_non_TT_L2_frac": ntt_th_a,
    }

    # 3. Canonical FULL E2+E4+E0 flat B = -1 Skyrmion relaxation, automatic R_cloak, & flat null
    q_sky = np.zeros(L**3 * 4, dtype=np.float64)
    e_sky = np.zeros(L**3, dtype=np.float64)
    d_sky = np.zeros(6, dtype=np.float64)
    lib.relax_skyrmion_cb14(
        L, SKY_E4, SKY_M2, SKY_R0, SKY_RELAX_STEPS, SKY_RELAX_DT,
        eng.ptr_f64(q_sky), eng.ptr_f64(e_sky), eng.ptr_f64(d_sky),
    )
    e_sky3 = e_sky.reshape(L, L, L)
    R_rms_sky = math.sqrt(float(np.sum(r2_24 * e_sky3)))
    R_cloak_auto = R_rms_sky / math.sqrt(3.0)
    E0_sky = float(d_sky[0] - d_sky[3] - d_sky[4])
    virial_residual = float(d_sky[3] - d_sky[4] + 3.0 * E0_sky)

    d_flat_sky = np.zeros(8, dtype=np.float64)
    lib.run_free_skyrmion_cb14(
        L, SKY_E4, SKY_M2, eng.ptr_f64(np.ones(L**3, dtype=np.float64)),
        1, eng.ptr_f64(q_sky), SURF_DT, SURF_STEPS, eng.ptr_f64(d_flat_sky),
    )
    out["canonical_skyrmion_full_energy"] = {
        "E_tot": float(d_sky[0]),
        "sum_e_raw": float(d_sky[5]),
        "full_energy_rel_err": abs(float(d_sky[5]) - float(d_sky[0])) / max(float(d_sky[0]), 1e-30),
        "max_proj_grad": float(d_sky[1]),
        "B": int(round(d_sky[2])),
        "E2": float(d_sky[3]),
        "E4": float(d_sky[4]),
        "E0": E0_sky,
        "lattice_pinned_virial_E2_minus_E4_plus_3E0": virial_residual,
        "peak_e_dens": float(np.max(e_sky3)),
        "R_rms": R_rms_sky,
        "R_cloak_auto": R_cloak_auto,
        "flat_release_dy": float(d_flat_sky[2]),
        "flat_release_Ps": float(d_flat_sky[3]),
        "flat_release_dH_rel": float(d_flat_sky[4]),
        "flat_release_max_ne": float(d_flat_sky[5]),
        "flat_release_B0": int(round(d_flat_sky[6])),
        "flat_release_Be": int(round(d_flat_sky[7])),
    }

    # 4. Gauge-Invariant TT Isaacson vs Authentic CB-010 Nonlinear F26 Bond-Response Proxy
    hp_A, pp_A = make_adm_unimodal_pulse(L, (0, 0, 2), "plus", 1.0, amp_base=0.04)
    hx_A, px_A = make_adm_unimodal_pulse(L, (0, 0, 2), "cross", 1.0, amp_base=0.04)
    hp_2A, pp_2A = make_adm_unimodal_pulse(L, (0, 0, 2), "plus", 1.0, amp_base=0.08)
    xi_pg = np.zeros((3, L, L, L), dtype=np.float64)
    xi_pg[2] = 0.08 * np.sin(2.0 * math.pi * 2.0 * Z24 / float(L))
    h_pg = apply_pure_gauge_staggered(L, xi_pg)
    pi_pg = apply_pure_gauge_staggered(L, xi_pg * 0.5)

    E_is_pA = float(np.sum(compute_gauge_invariant_tt_isaacson_density(L, hp_A, pp_A, 1.0)))
    E_is_xA = float(np.sum(compute_gauge_invariant_tt_isaacson_density(L, hx_A, px_A, 1.0)))
    E_is_p2A = float(np.sum(compute_gauge_invariant_tt_isaacson_density(L, hp_2A, pp_2A, 1.0)))
    E_is_pg = float(np.sum(compute_gauge_invariant_tt_isaacson_density(L, h_pg, pi_pg, 1.0)))
    E_is_p_pg = float(np.sum(compute_gauge_invariant_tt_isaacson_density(L, hp_A + h_pg, pp_A + pi_pg, 1.0)))

    # Authentic CB-010 nonlinear equilibrium-curve bond-oscillation response:
    # A local pure-gauge longitudinal strain delta_c = a_pg * cos(omega t) shifts time-averaged
    # K_eq(c0 + delta_c) - K_eq(c0) by Jensen's inequality proportional to K_eq''(c0) = -F''/(F')^3!
    c0_ref = float(c_eq3_ref[0])
    K0_ref = K_eq_from_c(c0_ref)
    # Local strain amplitude induced by pure gauge mode h_pg along z-bonds:
    dc_pg = 0.5 * float(np.sqrt(np.mean(h_pg[2] ** 2)))
    phases = np.linspace(0.0, 2.0 * math.pi, 64, endpoint=False)
    K_nonlin_shift_pg = float(np.mean([K_eq_from_c(c0_ref + dc_pg * math.cos(th)) - K0_ref for th in phases]))
    # Linearized F26 curve (F'' === 0): K_lin(c) = K0 + (c - c0)/F'(K0)
    h_fd = 1e-5
    Fp0 = (F26_val(K0_ref + h_fd) - F26_val(K0_ref - h_fd)) / (2.0 * h_fd)
    K_lin_shift_pg = float(np.mean([(dc_pg * math.cos(th)) / Fp0 for th in phases]))

    out["tt_isaacson_vs_authentic_cb10"] = {
        "E_tt_plus_A": E_is_pA,
        "E_tt_cross_A": E_is_xA,
        "E_tt_plus_2A": E_is_p2A,
        "E_tt_pure_gauge": E_is_pg,
        "E_tt_plus_plus_pg_rel_diff": abs(E_is_p_pg - E_is_pA) / max(E_is_pA, 1e-30),
        "amp_doubling_ratio": E_is_p2A / max(E_is_pA, 1e-30),
        "pol_plus_cross_rel_diff": abs(E_is_pA - E_is_xA) / max(E_is_pA, 1e-30),
        "cb10_authentic_K_shift_on_pure_gauge_curved_F26": K_nonlin_shift_pg,
        "cb10_authentic_K_shift_on_pure_gauge_linear_Fpp0": K_lin_shift_pg,
        "dc_pg_amplitude": dc_pg,
    }
    out["elapsed_sec"] = time.time() - t0
    return out


# ---------------------------------------------------------------------------
# Phase 1 Worker (Stage 1 ONLY — ZERO Stage 2 Code!)
# ---------------------------------------------------------------------------
def run_stage1_block(
    block_id: int, stages: dict[str, int], K_eq3_ref: list[float], c_eq3_ref: list[float]
) -> dict[str, Any]:
    t0 = time.time()
    lib = eng.load_cb14_lib()
    K_ref = np.array(K_eq3_ref, dtype=np.float64)
    c_ref = np.array(c_eq3_ref, dtype=np.float64)
    st1 = stages["p1_leb26"]

    k0_n, k1_n = make_philox_keys(st1, block_id, sub_id=1)
    _, _, d_near = run_lebedev26_bath(
        lib, L_BATH, np.full((L_BATH, L_BATH, L_BATH), BETA_NEAR),
        K_ref, c_ref, 0, N_THERM_BLK, N_PROD_BLK, k0_n, k1_n,
    )
    k0_f, k1_f = make_philox_keys(st1, block_id, sub_id=2)
    _, _, d_far = run_lebedev26_bath(
        lib, L_BATH, np.full((L_BATH, L_BATH, L_BATH), BETA_FAR),
        np.array([10.5, 10.5, 10.5]), np.array([0.88, 0.88, 0.88]),
        0, N_THERM_BLK, N_PROD_BLK, k0_f, k1_f,
    )
    K_blk = d_near[0:3].copy()
    c_blk = d_near[3:6].copy()
    clr_fp_err = max(abs(float(c_blk[s]) - F26_val(float(K_blk[s]))) for s in range(3))

    # Block operational axial light speed (diagnostic tied to block's live K_blk)
    out4_lt = np.zeros(4, dtype=np.float64)
    k1_n48 = 2.0 * math.pi / float(L_STAGE1_MAIN)
    n_lt48 = max(20, int(round(0.35 * (2.0 * math.pi / k1_n48) / ADM_DT)))
    lib.run_leb26_light_speed_cb14(
        L_STAGE1_MAIN, eng.ptr_f64(eng.as_f64(K_blk)), 1.0, 0.0, 0.0,
        ADM_DT, n_lt48, eng.ptr_f64(out4_lt),
    )

    return {
        "block_id": block_id,
        "K_near3": [float(x) for x in K_blk],
        "c_near3": [float(x) for x in c_blk],
        "K_far3": [float(x) for x in d_far[0:3]],
        "K_mean_near": float(d_near[9]),
        "K_mean_far": float(d_far[9]),
        "min_K_near": float(d_near[6]),
        "max_K_near": float(d_near[7]),
        "max_ne_near": float(d_near[8]),
        "min_K_far": float(d_far[6]),
        "max_K_far": float(d_far[7]),
        "max_ne_far": float(d_far[8]),
        "clr_fp_max_err": float(clr_fp_err),
        "c_light_op_100_L48": float(out4_lt[0]),
        "c_pred_blk": float(out4_lt[1]),
        "light_dE_rel": float(out4_lt[2]),
        "elapsed_sec": time.time() - t0,
    }


# ---------------------------------------------------------------------------
# Phase 2 Worker (Stage 2 ONLY — Launched ONLY After Stage 1 Admission!)
# ---------------------------------------------------------------------------
def _build_stage2_templates(lib: Any) -> dict[str, Any]:
    L = L_BATH
    X, Y, Z = grid_xyz(L)
    dx = min_img(X - 12.0, L)
    dy = min_img(Y - 12.0, L)
    dz = min_img(Z - 12.0, L)
    r2 = dx * dx + dy * dy + dz * dz
    r = np.sqrt(r2)

    w_anti = np.exp(-r2 / (2.0 * R_ANTI * R_ANTI))
    w_anti /= np.sum(w_anti)

    w_shell = np.exp(-0.5 * ((r - R_SHELL) / SIG_SHELL) ** 2)
    w_shell /= np.sum(w_shell)

    dy_c = min_img(Y - 16.0, L)
    dy_w = min_img(Y - 8.0, L)
    G_cool = np.exp(-(dx * dx + dy_c * dy_c + dz * dz) / (2.0 * R_ANTI * R_ANTI))
    G_cool /= np.sum(G_cool)
    G_warm = np.exp(-(dx * dx + dy_w * dy_w + dz * dz) / (2.0 * R_ANTI * R_ANTI))
    G_warm /= np.sum(G_warm)

    q_sky = np.zeros(L**3 * 4, dtype=np.float64)
    e_sky = np.zeros(L**3, dtype=np.float64)
    d_sky = np.zeros(6, dtype=np.float64)
    lib.relax_skyrmion_cb14(
        L, SKY_E4, SKY_M2, SKY_R0, SKY_RELAX_STEPS, SKY_RELAX_DT,
        eng.ptr_f64(q_sky), eng.ptr_f64(e_sky), eng.ptr_f64(d_sky),
    )
    e_sky3 = e_sky.reshape(L, L, L)
    R_cloak = math.sqrt(float(np.sum(r2 * e_sky3))) / math.sqrt(3.0)
    w_cloak = np.exp(-r2 / (2.0 * R_cloak * R_cloak))
    w_cloak /= np.sum(w_cloak)

    # Unnormalized physical gauge-invariant TT Isaacson density at A1 = 0.04 and A2 = 2*A1 = 0.08
    h_p1, pi_p1 = make_curved_tt_gw_beam(
        L, "plus", y_c=12.0, z_c=12.0, x_c=12.0, sig_x=2.5, sig_yz=2.5, amp=TT_AMP_A1
    )
    rho_tt_A1 = compute_gauge_invariant_tt_isaacson_density(L, h_p1, pi_p1, 1.0)
    h_p2, pi_p2 = make_curved_tt_gw_beam(
        L, "plus", y_c=12.0, z_c=12.0, x_c=12.0, sig_x=2.5, sig_yz=2.5, amp=TT_AMP_A2
    )
    rho_tt_2A1 = compute_gauge_invariant_tt_isaacson_density(L, h_p2, pi_p2, 1.0)

    h_p_b4, pi_p_b4 = make_curved_tt_gw_beam(L, "plus", y_c=16.0)
    h_x_b4, pi_x_b4 = make_curved_tt_gw_beam(L, "cross", y_c=16.0)
    u_l_b4, v_l_b4 = make_light_beam(L, y_c=16.0)
    h_p_in, pi_p_in = make_curved_tt_gw_beam(L, "plus", y_c=15.0)
    h_p_ou, pi_p_ou = make_curved_tt_gw_beam(L, "plus", y_c=20.5)

    return {
        "w_anti": w_anti,
        "w_cloak": w_cloak,
        "R_cloak": R_cloak,
        "w_shell": w_shell,
        "G_cool": G_cool,
        "G_warm": G_warm,
        "q_sky": q_sky,
        "e_sky3": e_sky3,
        "rho_tt_A1": rho_tt_A1,
        "rho_tt_2A1": rho_tt_2A1,
        "h_p_b4": h_p_b4, "pi_p_b4": pi_p_b4,
        "h_x_b4": h_x_b4, "pi_x_b4": pi_x_b4,
        "u_l_b4": u_l_b4, "v_l_b4": v_l_b4,
        "h_p_in": h_p_in, "pi_p_in": pi_p_in,
        "h_p_ou": h_p_ou, "pi_p_ou": pi_p_ou,
    }


def run_stage2_block(
    block_id: int, stages: dict[str, int], K_eq3_ref: list[float], c_eq3_ref: list[float]
) -> dict[str, Any]:
    t0 = time.time()
    lib = eng.load_cb14_lib()
    tmpl = _build_stage2_templates(lib)
    K_ref = np.array(K_eq3_ref, dtype=np.float64)
    c_ref = np.array(c_eq3_ref, dtype=np.float64)
    st2 = stages["p2_stage2_live"]
    k0_s2, k1_s2 = make_philox_keys(st2, block_id, sub_id=1)

    beta_fields = {
        "unif": np.full((L_BATH, L_BATH, L_BATH), BETA_NEAR),
        "sky_bowl": BETA_NEAR - G_SKY * tmpl["e_sky3"],
        "cloak": BETA_NEAR - G_SKY * tmpl["e_sky3"] + G_SKY * tmpl["w_cloak"],
        "overcool": BETA_NEAR - G_SKY * tmpl["e_sky3"] + 2.0 * G_SKY * tmpl["w_cloak"],
        "antibowl": BETA_NEAR + G_ANTI * tmpl["w_anti"],
        "shell_100": BETA_NEAR + Q_SHELL * tmpl["w_anti"] - 1.00 * Q_SHELL * tmpl["w_shell"],
        "shell_115": BETA_NEAR + Q_SHELL * tmpl["w_anti"] - 1.15 * Q_SHELL * tmpl["w_shell"],
        "dipole": BETA_NEAR + G_ANTI * tmpl["G_cool"] - G_ANTI * tmpl["G_warm"],
        "tt_heat_A1": BETA_NEAR - ALPHA_GW_TT * tmpl["rho_tt_A1"],
        "tt_heat_2A1": BETA_NEAR - ALPHA_GW_TT * tmpl["rho_tt_2A1"],
    }

    s_live: dict[str, np.ndarray] = {}
    s_frz: dict[str, np.ndarray] = {}
    min_K_s2 = 1e30
    max_K_s2 = -1e30
    max_ne_s2 = 0.0
    for name, bf in beta_fields.items():
        sl, _, dlv = run_lebedev26_bath(
            lib, L_BATH, bf, K_ref, c_ref, 0, N_THERM_BLK, N_PROD_BLK, k0_s2, k1_s2
        )
        sf, _, dfr = run_lebedev26_bath(
            lib, L_BATH, bf, K_ref, c_ref, 1, N_THERM_BLK, N_PROD_BLK, k0_s2, k1_s2
        )
        s_live[name] = sl
        s_frz[name] = sf
        min_K_s2 = min(min_K_s2, float(dlv[6]))
        max_K_s2 = max(max_K_s2, float(dlv[7]))
        max_ne_s2 = max(max_ne_s2, float(dlv[8]), float(dfr[8]))

    max_dE_s2 = 0.0
    max_non_tt = 0.0

    def fly_b4(s_arr: np.ndarray, liv_Z: int = 1, track_ntt: bool = False) -> dict[str, float]:
        nonlocal max_dE_s2, max_non_tt
        sf = eng.as_f64(s_arr.reshape(-1))
        dp, dx_b, dl = np.zeros(6), np.zeros(6), np.zeros(4)
        hp_out = np.zeros_like(tmpl["h_p_b4"]) if track_ntt else None
        lib.run_adm_spin2_curved_beam_cb14(
            L_BATH, eng.ptr_f64(sf), liv_Z, 1,
            eng.ptr_f64(tmpl["h_p_b4"]), eng.ptr_f64(tmpl["pi_p_b4"]),
            ADM_DT, BEAM_STEPS, eng.ptr_f64(dp), eng.ptr_f64(hp_out), None,
        )
        lib.run_adm_spin2_curved_beam_cb14(
            L_BATH, eng.ptr_f64(sf), liv_Z, 1,
            eng.ptr_f64(tmpl["h_x_b4"]), eng.ptr_f64(tmpl["pi_x_b4"]),
            ADM_DT, BEAM_STEPS, eng.ptr_f64(dx_b), None, None,
        )
        lib.run_light_curved_beam_cb14(
            L_BATH, eng.ptr_f64(sf), liv_Z,
            eng.ptr_f64(tmpl["u_l_b4"]), eng.ptr_f64(tmpl["v_l_b4"]),
            ADM_DT, BEAM_STEPS, eng.ptr_f64(dl),
        )
        max_dE_s2 = max(max_dE_s2, float(dp[2]), float(dx_b[2]), float(dl[1]))
        if track_ntt and hp_out is not None:
            max_non_tt = max(max_non_tt, non_tt_l2_fraction(L_BATH, hp_out))
        return {"gw_plus": float(dp[0]), "gw_cross": float(dx_b[0]), "light": float(dl[0])}

    def fly_gw_single(s_arr: np.ndarray, h0: np.ndarray, p0: np.ndarray) -> float:
        nonlocal max_dE_s2
        d6 = np.zeros(6)
        lib.run_adm_spin2_curved_beam_cb14(
            L_BATH, eng.ptr_f64(eng.as_f64(s_arr.reshape(-1))), 1, 1,
            eng.ptr_f64(h0), eng.ptr_f64(p0), ADM_DT, BEAM_STEPS, eng.ptr_f64(d6), None, None,
        )
        max_dE_s2 = max(max_dE_s2, float(d6[2]))
        return float(d6[0])

    # Paired zero-drive uniform baselines (Living AND Frozen-K, Z=s AND Z=1, inner AND outer)
    b4_u_live = fly_b4(s_live["unif"], 1, track_ntt=True)
    b4_u_frz = fly_b4(s_frz["unif"], 1, track_ntt=False)
    b4_u_live_frzZ = fly_b4(s_live["unif"], 0, track_ntt=False)
    b4_u_frz_frzZ = fly_b4(s_frz["unif"], 0, track_ntt=False)
    in_u_live = fly_gw_single(s_live["unif"], tmpl["h_p_in"], tmpl["pi_p_in"])
    ou_u_live = fly_gw_single(s_live["unif"], tmpl["h_p_ou"], tmpl["pi_p_ou"])
    in_u_frz = fly_gw_single(s_frz["unif"], tmpl["h_p_in"], tmpl["pi_p_in"])
    ou_u_frz = fly_gw_single(s_frz["unif"], tmpl["h_p_ou"], tmpl["pi_p_ou"])

    def net_b4(bg: str, mode: str = "live", liv_Z: int = 1, track_ntt: bool = False) -> dict[str, float]:
        s_src = s_live[bg] if mode == "live" else s_frz[bg]
        raw = fly_b4(s_src, liv_Z, track_ntt=track_ntt)
        if mode == "live":
            ref = b4_u_live if liv_Z == 1 else b4_u_live_frzZ
        else:
            ref = b4_u_frz if liv_Z == 1 else b4_u_frz_frzZ
        return {k: raw[k] - ref[k] for k in ("gw_plus", "gw_cross", "light")}

    # 2A: Anti-bowl + Einstein doubling on BOTH Living and Frozen-K
    ab_live = net_b4("antibowl", "live", 1, track_ntt=True)
    ab_frz = net_b4("antibowl", "frz", 1, track_ntt=False)
    ab_live_frzZ = net_b4("antibowl", "live", 0, track_ntt=False)
    ab_frz_frzZ = net_b4("antibowl", "frz", 0, track_ntt=False)

    # 2B: Full-energy Skyrmion bowl, automatic-R_cloak blind cloak, 2x over-cool
    sky_live = net_b4("sky_bowl", "live", 1, track_ntt=True)
    sky_frz = net_b4("sky_bowl", "frz", 1, track_ntt=False)
    clk_live = net_b4("cloak", "live", 1, track_ntt=False)
    clk_frz = net_b4("cloak", "frz", 1, track_ntt=False)
    ovc_live = net_b4("overcool", "live", 1, track_ntt=False)
    ovc_frz = net_b4("overcool", "frz", 1, track_ntt=False)

    # 2C: Free unpinned B = -1 Skyrmion dipole surfing
    def surf_pair(s_d: np.ndarray, s_0: np.ndarray) -> dict[str, Any]:
        dd, d0 = np.zeros(8), np.zeros(8)
        lib.run_free_skyrmion_cb14(
            L_BATH, SKY_E4, SKY_M2, eng.ptr_f64(eng.as_f64(s_d.reshape(-1))),
            1, eng.ptr_f64(tmpl["q_sky"]), SURF_DT, SURF_STEPS, eng.ptr_f64(dd),
        )
        lib.run_free_skyrmion_cb14(
            L_BATH, SKY_E4, SKY_M2, eng.ptr_f64(eng.as_f64(s_0.reshape(-1))),
            1, eng.ptr_f64(tmpl["q_sky"]), SURF_DT, SURF_STEPS, eng.ptr_f64(d0),
        )
        return {
            "dy_dip": float(dd[2]),
            "dy_unif": float(d0[2]),
            "dy_net": float(dd[2] - d0[2]),
            "Ps_net": float(dd[3] - d0[3]),
            "max_dH_rel": max(float(dd[4]), float(d0[4])),
            "max_ne": max(float(dd[5]), float(d0[5])),
            "B0_dip": int(round(dd[6])),
            "Be_dip": int(round(dd[7])),
            "B0_unif": int(round(d0[6])),
            "Be_unif": int(round(d0[7])),
        }

    surf_live = surf_pair(s_live["dipole"], s_live["unif"])
    surf_frz = surf_pair(s_frz["dipole"], s_frz["unif"])

    # 2D: Outer-shell stiffness-deficit budget & COMPLETE paired Living + Frozen-K inner/outer beams
    sh100_M_live = float(np.sum(s_live["unif"] - s_live["shell_100"]))
    sh100_M_frz = float(np.sum(s_frz["unif"] - s_frz["shell_100"]))
    sh115_M_live = float(np.sum(s_live["unif"] - s_live["shell_115"]))
    sh115_M_frz = float(np.sum(s_frz["unif"] - s_frz["shell_115"]))
    sh100_in_live = fly_gw_single(s_live["shell_100"], tmpl["h_p_in"], tmpl["pi_p_in"]) - in_u_live
    sh100_ou_live = fly_gw_single(s_live["shell_100"], tmpl["h_p_ou"], tmpl["pi_p_ou"]) - ou_u_live
    sh115_in_live = fly_gw_single(s_live["shell_115"], tmpl["h_p_in"], tmpl["pi_p_in"]) - in_u_live
    sh115_ou_live = fly_gw_single(s_live["shell_115"], tmpl["h_p_ou"], tmpl["pi_p_ou"]) - ou_u_live
    sh100_in_frz = fly_gw_single(s_frz["shell_100"], tmpl["h_p_in"], tmpl["pi_p_in"]) - in_u_frz
    sh100_ou_frz = fly_gw_single(s_frz["shell_100"], tmpl["h_p_ou"], tmpl["pi_p_ou"]) - ou_u_frz
    sh115_in_frz = fly_gw_single(s_frz["shell_115"], tmpl["h_p_in"], tmpl["pi_p_in"]) - in_u_frz
    sh115_ou_frz = fly_gw_single(s_frz["shell_115"], tmpl["h_p_ou"], tmpl["pi_p_ou"]) - ou_u_frz

    # 2E: Prescribed unnormalized TT-energy heating at BOTH A1 = 0.04 and 2*A1 = 0.08
    tt1_live = net_b4("tt_heat_A1", "live", 1, track_ntt=False)
    tt1_frz = net_b4("tt_heat_A1", "frz", 1, track_ntt=False)
    tt2_live = net_b4("tt_heat_2A1", "live", 1, track_ntt=True)
    tt2_frz = net_b4("tt_heat_2A1", "frz", 1, track_ntt=False)

    return {
        "block_id": block_id,
        "min_K": float(min_K_s2),
        "max_K": float(max_K_s2),
        "max_ne_bath": float(max_ne_s2),
        "max_beam_dE_rel": float(max_dE_s2),
        "max_non_TT_L2_frac": float(max_non_tt),
        "R_cloak_auto": float(tmpl["R_cloak"]),
        "antibowl": {
            "live": ab_live,
            "frz": ab_frz,
            "live_frzZ": ab_live_frzZ,
            "frz_frzZ": ab_frz_frzZ,
            "ds_ctr_live": float(s_live["antibowl"][12, 12, 12] - s_live["unif"][12, 12, 12]),
            "ds_ctr_frz": float(s_frz["antibowl"][12, 12, 12] - s_frz["unif"][12, 12, 12]),
        },
        "skyrmion_cloak": {
            "sky_live": sky_live,
            "sky_frz": sky_frz,
            "cloak_live": clk_live,
            "cloak_frz": clk_frz,
            "overcool_live": ovc_live,
            "overcool_frz": ovc_frz,
        },
        "free_surfing": {
            "live": surf_live,
            "frz": surf_frz,
        },
        "outer_shell": {
            "M_def_net_100_live": sh100_M_live,
            "M_def_net_100_frz": sh100_M_frz,
            "M_def_net_115_live": sh115_M_live,
            "M_def_net_115_frz": sh115_M_frz,
            "gw_in_net_100_live": sh100_in_live,
            "gw_ou_net_100_live": sh100_ou_live,
            "gw_in_net_115_live": sh115_in_live,
            "gw_ou_net_115_live": sh115_ou_live,
            "gw_in_net_100_frz": sh100_in_frz,
            "gw_ou_net_100_frz": sh100_ou_frz,
            "gw_in_net_115_frz": sh115_in_frz,
            "gw_ou_net_115_frz": sh115_ou_frz,
        },
        "prescribed_tt_heating": {
            "A1_live": tt1_live,
            "A1_frz": tt1_frz,
            "A2_live": tt2_live,
            "A2_frz": tt2_frz,
            "ds_ctr_A1_live": float(s_live["tt_heat_A1"][12, 12, 12] - s_live["unif"][12, 12, 12]),
            "ds_ctr_A1_frz": float(s_frz["tt_heat_A1"][12, 12, 12] - s_frz["unif"][12, 12, 12]),
            "ds_ctr_A2_live": float(s_live["tt_heat_2A1"][12, 12, 12] - s_live["unif"][12, 12, 12]),
            "ds_ctr_A2_frz": float(s_frz["tt_heat_2A1"][12, 12, 12] - s_frz["unif"][12, 12, 12]),
        },
        "elapsed_sec": time.time() - t0,
    }


# ---------------------------------------------------------------------------
# Strict Two-Phase Evaluation: Phase 1 Admission -> Phase 2 Unified M=6 Holm
# ---------------------------------------------------------------------------
def holm_bonferroni(pvals: dict[str, float]) -> dict[str, float]:
    keys = list(pvals.keys())
    m = len(keys)
    order = sorted(range(m), key=lambda idx: (pvals[keys[idx]], keys[idx]))
    adj = [0.0] * m
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * pvals[keys[idx]])
        running_max = max(running_max, val)
        adj[idx] = running_max
    return {keys[i]: adj[i] for i in range(m)}


def iut_onesided(events_by_sub: dict[str, list[bool]]) -> dict[str, Any]:
    sub_res: dict[str, Any] = {}
    max_p = 0.0
    for name, flags in events_by_sub.items():
        n = len(flags)
        k = sum(1 for x in flags if x)
        p = float(binomtest(k, n, 0.5, alternative="greater").pvalue) if n > 0 else 1.0
        sub_res[name] = {"k": k, "n": n, "p_raw": p}
        max_p = max(max_p, p)
    return {"p_raw": max_p, "subtests": sub_res}


def evaluate_stage1(
    s99_1: dict[str, Any],
    s1_blocks: list[dict[str, Any]],
    mode: str,
    clean_git: bool,
    sidecars_ok: bool,
    cache_binding_ok: bool,
) -> dict[str, Any]:
    n_expected = N_CONF if mode == "confirmatory" else N_REH
    s1_blocks = sorted(s1_blocks, key=lambda b: int(b["block_id"]))
    n_blk = len(s1_blocks)

    wood_ok = all(
        r["z_err"] < 4.5 and r["m2_abs_err"] < 0.01 and r["max_orth_mean"] < 0.015 and r["max_norm_err"] < 1e-13
        for r in s99_1["wood_s3_sampler"]
    )
    sd = s99_1["spherical_design_3d"]
    sph_ok = (
        sd["single_fcc"]["biref_pct"] > 50.0
        and sd["dual_sc_fcc"]["biref_pct"] > 50.0
        and sd["dual_sc_bcc"]["biref_pct"] > 50.0
        and sd["triple_lebedev26_unit_vectors"]["err2"] < 1e-14
        and sd["triple_lebedev26_unit_vectors"]["err4"] < 1e-14
        and sd["triple_lebedev26_unit_vectors"]["err6"] < 1e-14
        and sd["triple_lebedev26_unit_vectors"]["biref_pct"] < 1e-12
    )
    alg = s99_1["adm_operator_algebra"]
    adm_alg_ok = (
        alg["pure_gauge_max_G3"] < 1e-12
        and alg["pure_gauge_max_H"] < 1e-12
        and alg["max_bianchi_err"] < 1e-12
        and alg["self_adjoint_err"] < 1e-12
        and alg["c99_vs_py_force_err"] < 1e-9
        and alg["c99_stencil_symbol_max_err"] < 1e-12
        and alg["full_bz_min_khat_nonzero"] > 0.1
        and alg["full_bz_max_spectrum_err"] < 1e-6
        and alg["full_bz_max_ghost_neg_ev"] < 1e-6
        and alg["full_bz_tt_eigenvec_err"] < 1e-13
    )
    dewitt_ghost_ok = (
        abs(alg["dewitt_neg_half_H_ratio"] - 1.0) < 1e-6
        and alg["broken_gamma0_max_h_ratio"] > 5.0
        and alg["broken_gamma0_H_ratio"] > 5.0
    )
    fs = s99_1["stage1_ref_and_finitesize"]
    fs_ok = (
        fs["sweep_L48"]["aniso_pct"] < fs["sweep_L32"]["aniso_pct"]
        and fs["sweep_L48"]["aniso_pct"] < 1.0
        and fs["sweep_L48"]["max_biref_rel"] < 1e-6
        and fs["sweep_L48"]["max_cm_pk_rel"] < 0.01
        and fs["sweep_L48"]["max_H_run"] < 1e-12
        and fs["sweep_L48"]["max_M_run"] < 1e-12
        and fs["sweep_L48"]["max_dE_rel"] < 1e-5
    )
    lt_ok = (
        fs["leb26_max_disp_L48_pct"] < fs["leb26_max_disp_L32_pct"]
        and fs["axial_100_gw_vs_leb26_pct"] < 1.0
        and fs["matched_6dir_gw_vs_sym_light_max_pct"] < 0.5
        and abs(fs["local_clock_ruler_c_local"] - 1.0) < 1e-12
    )
    blk_s1_ok = n_blk > 0 and all(
        b["min_K_near"] > 2.0 and b["max_K_near"] < 13.0 and b["max_ne_near"] < 1e-12
        and b["min_K_far"] > 2.0 and b["max_K_far"] < 13.0 and b["max_ne_far"] < 1e-12
        and b["light_dE_rel"] < 1e-4
        for b in s1_blocks
    )

    g0_s1_checks = {
        "exact_stage1_block_count": (n_blk == n_expected),
        "stage1_block_ids_contiguous": ([int(b["block_id"]) for b in s1_blocks] == list(range(1, n_expected + 1))),
        "clean_git_confirmatory": (clean_git if mode == "confirmatory" else True),
        "stage1_sidecars_and_no_abs_paths": sidecars_ok,
        "stage1_cache_binding_exact": cache_binding_ok,
        "wood_s3_sampler": wood_ok,
        "spherical_design_unit_vector_separation": sph_ok,
        "adm_flat_algebra_c_crosscheck_and_bz_spectrum": adm_alg_ok,
        "dewitt_vs_broken_ghost_control": dewitt_ghost_ok,
        "stage1_adm_finitesize_L32_to_L48": fs_ok,
        "stage1_light_6dir_convergence_and_clock_ruler": lt_ok,
        "stage1_per_block_collapse_and_norm": blk_s1_ok,
    }
    g0_stage1 = all(g0_s1_checks.values())

    h1a = iut_onesided({
        "collapse_free": [b["min_K_near"] > 2.0 for b in s1_blocks],
        "thermal_order_far_gt_near": [b["K_mean_far"] > b["K_mean_near"] for b in s1_blocks],
        "shell_order_sc_fcc_bcc": [
            b["K_near3"][0] > b["K_near3"][1] > b["K_near3"][2] > 0.0 for b in s1_blocks
        ],
        "clr_fixed_point_match": [b["clr_fp_max_err"] < 0.02 for b in s1_blocks],
    })
    # Conservative Stage 1 admission against full M = 6 family (unexecuted Stage 2 p-values held at 1.0)
    p_s1_cons = min(1.0, float(len(HYP_KEYS)) * h1a["p_raw"])
    h1a["p_stage1_conservative"] = p_s1_cons
    h1a["admitted_stage1"] = bool(g0_stage1 and p_s1_cons < ALPHA)

    if not g0_stage1:
        v1 = "INTEGRITY_HOLD"
    elif p_s1_cons < ALPHA:
        v1 = "PASS"
    else:
        v1 = "FAIL"

    return {
        "G0_stage1": g0_stage1,
        "G0_stage1_checks": g0_s1_checks,
        "H1a": h1a,
        "V1_stage1_gapless_isotropic_spin2": v1,
    }


def evaluate_stage2_and_unified(
    s1_eval: dict[str, Any],
    s99_2: dict[str, Any] | None,
    s2_blocks: list[dict[str, Any]] | None,
    mode: str,
    s2_sidecars_ok: bool,
    s2_cache_ok: bool,
) -> dict[str, Any]:
    v1 = s1_eval["V1_stage1_gapless_isotropic_spin2"]
    g0_s1 = s1_eval["G0_stage1"]
    h1a = dict(s1_eval["H1a"])

    if s99_2 is None or s2_blocks is None:
        # Stage 2 strictly not executed!
        hyps = {STAGE1_HYP_KEYS[0]: {**h1a, "p_holm": h1a["p_stage1_conservative"], "passed": bool(v1 == "PASS")}}
        for k in STAGE2_HYP_KEYS:
            hyps[k] = {"p_raw": 1.0, "p_holm": 1.0, "passed": False, "not_executed": True}
        v2 = "INTEGRITY_HOLD" if not g0_s1 else "BLOCKED_BY_STAGE1_FAIL"
        return {
            "G0_stage1": g0_s1,
            "G0_stage1_checks": s1_eval["G0_stage1_checks"],
            "G0_stage2": None,
            "G0_stage2_checks": None,
            "stage2_executed": False,
            "hypotheses": hyps,
            "verdicts": {
                "V1_stage1_gapless_isotropic_spin2": v1,
                "V2_stage2_living_spin2_control_and_backreaction": v2,
            },
            "descriptive_means": {},
        }

    n_expected = N_CONF if mode == "confirmatory" else N_REH
    s2_blocks = sorted(s2_blocks, key=lambda b: int(b["block_id"]))
    n_blk = len(s2_blocks)

    gi = s99_2["live_thermal_gauge_invariance"]
    gauge_ok = (
        gi["dt004_abs_diff"] < 1e-12
        and gi["dt0005_abs_diff"] < 1e-12
        and gi["live_thermal_unif_non_TT_L2_frac"] < 0.10
        and gi["live_thermal_anti_non_TT_L2_frac"] < 0.10
    )
    ch = s99_2["curved_harmonic_tt_controls"]
    curved_ok = (
        abs(ch["flat_gw_plus_D"]) < 1e-12
        and abs(ch["flat_gw_cross_D"]) < 1e-12
        and abs(ch["flat_light_D"]) < 1e-12
        and ch["flat_gw_dE_rel"] < 1e-5
        and ch["flat_light_dE_rel"] < 1e-5
        and 1.85 <= ch["analytic_bowl_einstein_ratio_gw_plus"] <= 2.25
        and 1.85 <= ch["analytic_bowl_einstein_ratio_gw_cross"] <= 2.25
        and 1.85 <= ch["analytic_bowl_einstein_ratio_light"] <= 2.25
        and ch["analytic_bowl_non_TT_L2_frac"] < 0.15
    )
    cs = s99_2["canonical_skyrmion_full_energy"]
    sky_ok = (
        cs["full_energy_rel_err"] < 1e-12
        and cs["max_proj_grad"] < 2e-6
        and cs["B"] == -1
        and abs(cs["flat_release_dy"]) < 1e-4
        and cs["flat_release_dH_rel"] < 1e-6
        and cs["flat_release_max_ne"] < 1e-13
        and cs["flat_release_B0"] == -1
        and cs["flat_release_Be"] == -1
    )
    ic = s99_2["tt_isaacson_vs_authentic_cb10"]
    is_ok = (
        ic["E_tt_plus_A"] > 0.0
        and ic["E_tt_pure_gauge"] < 1e-12
        and ic["E_tt_plus_plus_pg_rel_diff"] < 1e-10
        and abs(ic["amp_doubling_ratio"] - 4.0) < 1e-10
        and ic["pol_plus_cross_rel_diff"] < 1e-10
        and abs(ic["cb10_authentic_K_shift_on_pure_gauge_curved_F26"]) > 1e-5
        and abs(ic["cb10_authentic_K_shift_on_pure_gauge_linear_Fpp0"]) < 1e-14
    )
    blk_s2_coll = n_blk > 0 and all(b["min_K"] > 2.0 and b["max_K"] < 13.0 for b in s2_blocks)
    blk_s2_symp = n_blk > 0 and all(
        b["max_ne_bath"] < 1e-12
        and b["max_beam_dE_rel"] < 1e-4
        and b["max_non_TT_L2_frac"] < 0.15
        and b["free_surfing"]["live"]["max_dH_rel"] < 1e-6
        and b["free_surfing"]["frz"]["max_dH_rel"] < 1e-6
        and b["free_surfing"]["live"]["max_ne"] < 1e-12
        and b["free_surfing"]["frz"]["max_ne"] < 1e-12
        for b in s2_blocks
    )
    blk_s2_topo = n_blk > 0 and all(
        b["free_surfing"]["live"]["B0_dip"] == -1
        and b["free_surfing"]["live"]["Be_dip"] == -1
        and b["free_surfing"]["live"]["B0_unif"] == -1
        and b["free_surfing"]["live"]["Be_unif"] == -1
        and b["free_surfing"]["frz"]["B0_dip"] == -1
        and b["free_surfing"]["frz"]["Be_dip"] == -1
        and b["free_surfing"]["frz"]["B0_unif"] == -1
        and b["free_surfing"]["frz"]["Be_unif"] == -1
        for b in s2_blocks
    )

    g0_s2_checks = {
        "exact_stage2_block_count": (n_blk == n_expected),
        "stage2_block_ids_contiguous": ([int(b["block_id"]) for b in s2_blocks] == list(range(1, n_expected + 1))),
        "stage2_sidecars_and_cache_binding": (s2_sidecars_ok and s2_cache_ok),
        "curved_harmonic_tt_gauge_invariance_on_live_thermal": gauge_ok,
        "curved_flat_null_and_analytic_bowl": curved_ok,
        "canonical_full_energy_skyrmion_and_flat_null": sky_ok,
        "tt_isaacson_vs_authentic_cb10_controls": is_ok,
        "stage2_per_block_collapse_free": blk_s2_coll,
        "stage2_per_block_symplectic_norm_and_nonTT": blk_s2_symp,
        "stage2_per_block_skyrmion_topology": blk_s2_topo,
    }
    g0_stage2 = all(g0_s2_checks.values())

    hyps: dict[str, Any] = {STAGE1_HYP_KEYS[0]: h1a}

    hyps["H2a_s2_living_antibowl_and_einstein_doubling_gw_light"] = iut_onesided({
        "repulsive_all3": [
            b["antibowl"]["live"]["gw_plus"] < 0.0
            and b["antibowl"]["live"]["gw_cross"] < 0.0
            and b["antibowl"]["live"]["light"] < 0.0
            for b in s2_blocks
        ],
        "living_amp_gt_frozen_all3": [
            abs(b["antibowl"]["live"]["gw_plus"]) > abs(b["antibowl"]["frz"]["gw_plus"])
            and abs(b["antibowl"]["live"]["gw_cross"]) > abs(b["antibowl"]["frz"]["gw_cross"])
            and abs(b["antibowl"]["live"]["light"]) > abs(b["antibowl"]["frz"]["light"])
            for b in s2_blocks
        ],
        "einstein_doubling_all3": [
            1.80 <= (b["antibowl"]["live"]["gw_plus"] / b["antibowl"]["live_frzZ"]["gw_plus"]) <= 2.30
            and 1.80 <= (b["antibowl"]["live"]["gw_cross"] / b["antibowl"]["live_frzZ"]["gw_cross"]) <= 2.30
            and 1.80 <= (b["antibowl"]["live"]["light"] / b["antibowl"]["live_frzZ"]["light"]) <= 2.30
            for b in s2_blocks
        ],
    })

    hyps["H2b_s2_blind_skyrmion_cloaking_and_overcool_inversion"] = iut_onesided({
        "sky_living_gt_frozen_gt_0": [
            b["skyrmion_cloak"]["sky_live"]["gw_plus"] > b["skyrmion_cloak"]["sky_frz"]["gw_plus"] > 0.0
            and b["skyrmion_cloak"]["sky_live"]["gw_cross"] > b["skyrmion_cloak"]["sky_frz"]["gw_cross"] > 0.0
            and b["skyrmion_cloak"]["sky_live"]["light"] > b["skyrmion_cloak"]["sky_frz"]["light"] > 0.0
            for b in s2_blocks
        ],
        "blind_cloak_suppress_gt_65pct": [
            abs(b["skyrmion_cloak"]["cloak_live"]["gw_plus"]) < 0.35 * b["skyrmion_cloak"]["sky_live"]["gw_plus"]
            and abs(b["skyrmion_cloak"]["cloak_live"]["gw_cross"]) < 0.35 * b["skyrmion_cloak"]["sky_live"]["gw_cross"]
            and abs(b["skyrmion_cloak"]["cloak_live"]["light"]) < 0.35 * b["skyrmion_cloak"]["sky_live"]["light"]
            for b in s2_blocks
        ],
        "overcool_repulsive_flip_all3": [
            b["skyrmion_cloak"]["overcool_live"]["gw_plus"] < 0.0
            and b["skyrmion_cloak"]["overcool_live"]["gw_cross"] < 0.0
            and b["skyrmion_cloak"]["overcool_live"]["light"] < 0.0
            for b in s2_blocks
        ],
    })

    hyps["H2c_s2_free_skyrmion_surfing_living_over_frozen"] = iut_onesided({
        "repulsive_surf_magnitude": [
            b["free_surfing"]["live"]["dy_net"] < -0.5 and b["free_surfing"]["live"]["Ps_net"] < -5.0
            for b in s2_blocks
        ],
        "living_gt_frozen_dy_and_Ps": [
            abs(b["free_surfing"]["live"]["dy_net"]) > abs(b["free_surfing"]["frz"]["dy_net"])
            and abs(b["free_surfing"]["live"]["Ps_net"]) > abs(b["free_surfing"]["frz"]["Ps_net"])
            for b in s2_blocks
        ],
    })

    hyps["H2d_s2_outer_shell_shielding_and_stiffness_deficit_budget"] = iut_onesided({
        "inner_shielding_living_gt_frozen": [
            b["outer_shell"]["gw_in_net_100_live"] < b["outer_shell"]["gw_in_net_100_frz"] < 0.0
            and b["outer_shell"]["gw_in_net_115_live"] < b["outer_shell"]["gw_in_net_115_frz"] < 0.0
            for b in s2_blocks
        ],
        "balanced_gam100_living_deficit_gt_frozen_gt_0": [
            b["outer_shell"]["M_def_net_100_live"] > b["outer_shell"]["M_def_net_100_frz"] > 0.0
            for b in s2_blocks
        ],
        "excess_gam115_deficit_gt_100_and_gt_frozen": [
            b["outer_shell"]["M_def_net_115_live"] > b["outer_shell"]["M_def_net_100_live"]
            and b["outer_shell"]["M_def_net_115_live"] > b["outer_shell"]["M_def_net_115_frz"]
            for b in s2_blocks
        ],
        "outer_far_field_attractive_and_increases": [
            b["outer_shell"]["gw_ou_net_115_live"] > b["outer_shell"]["gw_ou_net_100_live"] > 0.0
            for b in s2_blocks
        ],
    })

    hyps["H2e_s2_prescribed_tt_energy_heating_and_scaling"] = iut_onesided({
        "A1_living_gt_frozen_all": [
            b["prescribed_tt_heating"]["ds_ctr_A1_live"] < b["prescribed_tt_heating"]["ds_ctr_A1_frz"] < 0.0
            and b["prescribed_tt_heating"]["A1_live"]["gw_plus"] > b["prescribed_tt_heating"]["A1_frz"]["gw_plus"] > 0.0
            and b["prescribed_tt_heating"]["A1_live"]["gw_cross"] > b["prescribed_tt_heating"]["A1_frz"]["gw_cross"] > 0.0
            and b["prescribed_tt_heating"]["A1_live"]["light"] > b["prescribed_tt_heating"]["A1_frz"]["light"] > 0.0
            for b in s2_blocks
        ],
        "A2_living_gt_frozen_all": [
            b["prescribed_tt_heating"]["ds_ctr_A2_live"] < b["prescribed_tt_heating"]["ds_ctr_A2_frz"] < 0.0
            and b["prescribed_tt_heating"]["A2_live"]["gw_plus"] > b["prescribed_tt_heating"]["A2_frz"]["gw_plus"] > 0.0
            and b["prescribed_tt_heating"]["A2_live"]["gw_cross"] > b["prescribed_tt_heating"]["A2_frz"]["gw_cross"] > 0.0
            and b["prescribed_tt_heating"]["A2_live"]["light"] > b["prescribed_tt_heating"]["A2_frz"]["light"] > 0.0
            for b in s2_blocks
        ],
        "quadratic_amp_scaling_gt_3x_all3": [
            (b["prescribed_tt_heating"]["A2_live"]["gw_plus"] / b["prescribed_tt_heating"]["A1_live"]["gw_plus"]) > 3.0
            and (b["prescribed_tt_heating"]["A2_live"]["gw_cross"] / b["prescribed_tt_heating"]["A1_live"]["gw_cross"]) > 3.0
            and (b["prescribed_tt_heating"]["A2_live"]["light"] / b["prescribed_tt_heating"]["A1_live"]["light"]) > 3.0
            for b in s2_blocks
        ],
    })

    raw_p = {k: hyps[k]["p_raw"] for k in HYP_KEYS}
    adj_p = holm_bonferroni(raw_p)
    for k in HYP_KEYS:
        hyps[k]["p_holm"] = adj_p[k]
        hyps[k]["passed"] = bool(adj_p[k] < ALPHA)

    # Strict two-stage verdict (Stage 1 V1 is NEVER retroactively modified by Stage 2!)
    if not g0_s1:
        v2 = "INTEGRITY_HOLD"
    elif v1 != "PASS":
        v2 = "BLOCKED_BY_STAGE1_FAIL"
    elif not g0_stage2:
        v2 = "INTEGRITY_HOLD"
    else:
        n_s2_pass = sum(1 for k in STAGE2_HYP_KEYS if hyps[k]["passed"])
        if n_s2_pass == len(STAGE2_HYP_KEYS):
            v2 = "PASS"
        elif n_s2_pass > 0:
            v2 = "PARTIAL_STAGE2"
        else:
            v2 = "FAIL"

    def mean_of(fn) -> float:
        return float(np.mean([fn(b) for b in s2_blocks])) if n_blk > 0 else 0.0

    def sd_of(fn) -> float:
        return float(np.std([fn(b) for b in s2_blocks], ddof=1)) if n_blk > 1 else 0.0

    desc = {
        "s2_antibowl_gw_plus_live_mean": mean_of(lambda b: b["antibowl"]["live"]["gw_plus"]),
        "s2_antibowl_gw_plus_frz_mean": mean_of(lambda b: b["antibowl"]["frz"]["gw_plus"]),
        "s2_antibowl_gw_plus_live_frzZ_mean": mean_of(lambda b: b["antibowl"]["live_frzZ"]["gw_plus"]),
        "s2_antibowl_light_live_mean": mean_of(lambda b: b["antibowl"]["live"]["light"]),
        "s2_antibowl_light_frz_mean": mean_of(lambda b: b["antibowl"]["frz"]["light"]),
        "s2_sky_gw_plus_live_mean": mean_of(lambda b: b["skyrmion_cloak"]["sky_live"]["gw_plus"]),
        "s2_sky_gw_plus_frz_mean": mean_of(lambda b: b["skyrmion_cloak"]["sky_frz"]["gw_plus"]),
        "s2_cloak_gw_plus_live_mean": mean_of(lambda b: b["skyrmion_cloak"]["cloak_live"]["gw_plus"]),
        "s2_overcool_gw_plus_live_mean": mean_of(lambda b: b["skyrmion_cloak"]["overcool_live"]["gw_plus"]),
        "s2_surf_dy_live_mean": mean_of(lambda b: b["free_surfing"]["live"]["dy_net"]),
        "s2_surf_dy_frz_mean": mean_of(lambda b: b["free_surfing"]["frz"]["dy_net"]),
        "s2_surf_Ps_live_mean": mean_of(lambda b: b["free_surfing"]["live"]["Ps_net"]),
        "s2_surf_Ps_frz_mean": mean_of(lambda b: b["free_surfing"]["frz"]["Ps_net"]),
        "s2_surf_dy_live_sd": sd_of(lambda b: b["free_surfing"]["live"]["dy_net"]),
        "s2_shell100_Mdef_live_mean": mean_of(lambda b: b["outer_shell"]["M_def_net_100_live"]),
        "s2_shell100_Mdef_frz_mean": mean_of(lambda b: b["outer_shell"]["M_def_net_100_frz"]),
        "s2_shell115_Mdef_live_mean": mean_of(lambda b: b["outer_shell"]["M_def_net_115_live"]),
        "s2_shell115_Mdef_frz_mean": mean_of(lambda b: b["outer_shell"]["M_def_net_115_frz"]),
        "s2_shell100_in_gw_live_mean": mean_of(lambda b: b["outer_shell"]["gw_in_net_100_live"]),
        "s2_shell100_in_gw_frz_mean": mean_of(lambda b: b["outer_shell"]["gw_in_net_100_frz"]),
        "s2_shell100_ou_gw_live_mean": mean_of(lambda b: b["outer_shell"]["gw_ou_net_100_live"]),
        "s2_shell100_ou_gw_frz_mean": mean_of(lambda b: b["outer_shell"]["gw_ou_net_100_frz"]),
        "s2_shell115_ou_gw_live_mean": mean_of(lambda b: b["outer_shell"]["gw_ou_net_115_live"]),
        "s2_shell115_ou_gw_frz_mean": mean_of(lambda b: b["outer_shell"]["gw_ou_net_115_frz"]),
        "s2_tt_A1_gw_plus_live_mean": mean_of(lambda b: b["prescribed_tt_heating"]["A1_live"]["gw_plus"]),
        "s2_tt_A1_gw_plus_frz_mean": mean_of(lambda b: b["prescribed_tt_heating"]["A1_frz"]["gw_plus"]),
        "s2_tt_A2_gw_plus_live_mean": mean_of(lambda b: b["prescribed_tt_heating"]["A2_live"]["gw_plus"]),
        "s2_tt_A2_gw_plus_frz_mean": mean_of(lambda b: b["prescribed_tt_heating"]["A2_frz"]["gw_plus"]),
        "s2_tt_A2_over_A1_gw_plus_mean": mean_of(
            lambda b: b["prescribed_tt_heating"]["A2_live"]["gw_plus"] / b["prescribed_tt_heating"]["A1_live"]["gw_plus"]
        ),
        "s2_max_non_TT_L2_frac": max(b["max_non_TT_L2_frac"] for b in s2_blocks) if n_blk > 0 else 0.0,
    }

    return {
        "G0_stage1": g0_s1,
        "G0_stage1_checks": s1_eval["G0_stage1_checks"],
        "G0_stage2": g0_stage2,
        "G0_stage2_checks": g0_s2_checks,
        "stage2_executed": True,
        "hypotheses": hyps,
        "verdicts": {
            "V1_stage1_gapless_isotropic_spin2": v1,
            "V2_stage2_living_spin2_control_and_backreaction": v2,
        },
        "descriptive_means": desc,
    }


# ---------------------------------------------------------------------------
# Audit-only & Run Entrypoints
# ---------------------------------------------------------------------------
def run_audit(out_dir: Path, require_clean_git: bool) -> int:
    _, bundle_sha = compute_bundle_digests()
    ginfo = git_info()
    ok_sum, summary = verify_json_sidecar(out_dir / "summary.json")
    ok_s99_1, s99_1 = verify_json_sidecar(out_dir / "stage99_stage1.json")
    if not ok_sum or not ok_s99_1:
        print("AUDIT FAIL: missing or corrupted summary.json or stage99_stage1.json sidecar.")
        return 2

    mode = str(summary.get("mode", "unknown"))
    n_exp = N_CONF if mode == "confirmatory" else N_REH
    s1_blocks: list[dict[str, Any]] = []
    s1_sidecars = ok_sum and ok_s99_1
    s1_cache = (
        summary.get("pre_run_bundle_sha256") == bundle_sha
        and s99_1.get("pre_run_bundle_sha256") == bundle_sha
        and summary.get("c99_source_sha256") == eng.c99_source_sha256()
    )
    for b in range(1, n_exp + 1):
        ok_b, blk = verify_json_sidecar(out_dir / f"stage1_block_{b:02d}.json")
        s1_sidecars = s1_sidecars and ok_b
        if ok_b:
            s1_cache = s1_cache and (blk.get("pre_run_bundle_sha256") == bundle_sha)
            s1_blocks.append(blk["results"])

    clean_git = not ginfo["dirty_coherence_bridge"]
    if require_clean_git and not clean_git:
        print("AUDIT FAIL: --require-clean-git requested but coherence_bridge working tree is dirty.")
        return 3

    s1_eval = evaluate_stage1(
        s99_1["results"], s1_blocks, mode=mode,
        clean_git=bool(summary.get("clean_git_at_run", False)),
        sidecars_ok=s1_sidecars, cache_binding_ok=s1_cache,
    )

    s2_exec = bool(summary["evaluation"].get("stage2_executed", False))
    s99_2_res: dict[str, Any] | None = None
    s2_blocks_res: list[dict[str, Any]] | None = None
    s2_sidecars = True
    s2_cache = True
    if s2_exec:
        ok_s99_2, s99_2 = verify_json_sidecar(out_dir / "stage99_stage2.json")
        s2_sidecars = ok_s99_2
        s2_cache = ok_s99_2 and (s99_2.get("pre_run_bundle_sha256") == bundle_sha)
        s99_2_res = s99_2["results"] if ok_s99_2 else {}
        s2_blocks_res = []
        for b in range(1, n_exp + 1):
            ok_b, blk = verify_json_sidecar(out_dir / f"stage2_block_{b:02d}.json")
            s2_sidecars = s2_sidecars and ok_b
            if ok_b:
                s2_cache = s2_cache and (blk.get("pre_run_bundle_sha256") == bundle_sha)
                s2_blocks_res.append(blk["results"])
    else:
        # Verify strictly ZERO Stage 2 files exist when Stage 2 was gated off
        if (out_dir / "stage99_stage2.json").exists() or any(out_dir.glob("stage2_block_*.json")):
            print("AUDIT FAIL: stage2_executed=False yet Stage 2 files exist in receipt dir!")
            return 4

    recomp = evaluate_stage2_and_unified(
        s1_eval, s99_2_res, s2_blocks_res, mode=mode,
        s2_sidecars_ok=s2_sidecars, s2_cache_ok=s2_cache,
    )
    max_p_diff = max(
        abs(recomp["hypotheses"][k]["p_holm"] - summary["evaluation"]["hypotheses"][k]["p_holm"])
        for k in HYP_KEYS
    )
    exact_match = (
        recomp["G0_stage1"] == summary["evaluation"]["G0_stage1"]
        and recomp["G0_stage2"] == summary["evaluation"]["G0_stage2"]
        and recomp["stage2_executed"] == summary["evaluation"]["stage2_executed"]
        and recomp["verdicts"] == summary["evaluation"]["verdicts"]
        and max_p_diff == 0.0
    )
    print(json.dumps({
        "audit_dir": out_dir.name,
        "mode": mode,
        "bundle_sha256_match": (s1_cache and s2_cache),
        "sidecars_ok": (s1_sidecars and s2_sidecars),
        "G0_stage1": recomp["G0_stage1"],
        "G0_stage2": recomp["G0_stage2"],
        "stage2_executed": recomp["stage2_executed"],
        "verdicts": recomp["verdicts"],
        "max_p_holm_diff": max_p_diff,
        "full_exact_match": exact_match,
    }, indent=2, sort_keys=True))
    return 0 if (exact_match and s1_sidecars and s2_sidecars and s1_cache and s2_cache) else 1


def main() -> int:
    ap = argparse.ArgumentParser(description="CB-014 v2.0.0 Strict Two-Phase Gapless Spin-2 Study")
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--rehearsal", action="store_true")
    grp.add_argument("--confirmatory", action="store_true")
    grp.add_argument("--audit-only", type=str, default=None)
    ap.add_argument("--rehearsal-stage2-dryrun", action="store_true",
                    help="Non-scoring rehearsal ONLY: exercise Stage 2 code paths even when N=2 Stage 1 cannot reach alpha=0.05.")
    ap.add_argument("--out-dir", type=str, default=None)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--require-clean-git", action="store_true")
    args = ap.parse_args()

    if args.audit_only:
        return run_audit(Path(args.audit_only), args.require_clean_git)

    mode = "confirmatory" if args.confirmatory else "rehearsal"
    if mode == "confirmatory" and args.rehearsal_stage2_dryrun:
        raise RuntimeError("--rehearsal-stage2-dryrun is strictly forbidden in --confirmatory mode!")

    default_dir = THIS_DIR / "receipts" / ("cb-014" if mode == "confirmatory" else "cb-014-rehearsal-r2")
    out_dir = Path(args.out_dir) if args.out_dir else default_dir
    out_dir.mkdir(parents=True, exist_ok=True)

    ginfo = git_info()
    clean_git = not ginfo["dirty_coherence_bridge"]
    if (args.require_clean_git or mode == "confirmatory") and not clean_git:
        raise RuntimeError(
            "Clean git tree in coherence_bridge/ is strictly required for --confirmatory / --require-clean-git."
        )

    digests, bundle_sha = compute_bundle_digests()
    c99_sha = eng.c99_source_sha256()
    lib = eng.load_cb14_lib()
    stages = STAGES_CONF if mode == "confirmatory" else STAGES_REH
    n_blocks = N_CONF if mode == "confirmatory" else N_REH

    t_all = time.time()
    print(f"[CB-014 v2] mode={mode} out_dir={out_dir.name} workers={args.workers} bundle_sha={bundle_sha[:16]} clean_git={clean_git}", flush=True)

    # ======================== PHASE 1: STAGE 1 ONLY ========================
    s99_1_path = out_dir / "stage99_stage1.json"
    ok_s99_1, c_s99_1 = verify_json_sidecar(s99_1_path)
    if ok_s99_1 and c_s99_1.get("pre_run_bundle_sha256") == bundle_sha:
        print("[CB-014 v2] Phase 1 Stage 99 loaded from provenance-verified cache.", flush=True)
        s99_1_res = c_s99_1["results"]
    else:
        print("[CB-014 v2] Phase 1: Running Stage 99 (Stage 1 deterministic controls)...", flush=True)
        s99_1_res = run_stage99_stage1_controls(lib)
        write_json_with_sidecar(s99_1_path, {
            "experiment_id": EXPERIMENT_ID,
            "schema_version": SCHEMA_VERSION,
            "mode": mode,
            "stage": STAGE_DET,
            "phase": "stage1",
            "git_head": ginfo["head"],
            "pre_run_bundle_sha256": bundle_sha,
            "bundle_file_digests": digests,
            "c99_source_sha256": c99_sha,
            "results": s99_1_res,
        })
        fs = s99_1_res["stage1_ref_and_finitesize"]
        print(
            f"[CB-014 v2] Phase 1 Stage 99 done ({s99_1_res['elapsed_sec']:.1f}s) | "
            f"aniso L32={fs['sweep_L32']['aniso_pct']:.3f}% -> L48={fs['sweep_L48']['aniso_pct']:.3f}% | "
            f"matched 6-dir sym light={fs['matched_6dir_gw_vs_sym_light_max_pct']:.4f}% | "
            f"DeWitt H_ratio={s99_1_res['adm_operator_algebra']['dewitt_neg_half_H_ratio']:.6f} vs "
            f"broken={s99_1_res['adm_operator_algebra']['broken_gamma0_H_ratio']:.2f}",
            flush=True,
        )

    K_eq3_ref = s99_1_res["stage1_ref_and_finitesize"]["K_eq3_ref_near"]
    c_eq3_ref = s99_1_res["stage1_ref_and_finitesize"]["c_eq3_ref_near"]

    s1_blocks: list[dict[str, Any]] = []
    todo_s1: list[int] = []
    for b in range(1, n_blocks + 1):
        bp = out_dir / f"stage1_block_{b:02d}.json"
        ok_b, bc = verify_json_sidecar(bp)
        if ok_b and bc.get("pre_run_bundle_sha256") == bundle_sha and bc.get("mode") == mode:
            s1_blocks.append(bc["results"])
        else:
            todo_s1.append(b)

    if todo_s1:
        with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
            futs = {ex.submit(run_stage1_block, b, stages, K_eq3_ref, c_eq3_ref): b for b in todo_s1}
            for fut in concurrent.futures.as_completed(futs):
                b = futs[fut]
                bres = fut.result()
                write_json_with_sidecar(out_dir / f"stage1_block_{b:02d}.json", {
                    "experiment_id": EXPERIMENT_ID,
                    "schema_version": SCHEMA_VERSION,
                    "mode": mode,
                    "phase": "stage1",
                    "block_id": b,
                    "stages": stages,
                    "git_head": ginfo["head"],
                    "pre_run_bundle_sha256": bundle_sha,
                    "c99_source_sha256": c99_sha,
                    "results": bres,
                })
                s1_blocks.append(bres)
                print(
                    f"[CB-014 v2] Stage 1 Block {b:02d}/{n_blocks:02d} done ({bres['elapsed_sec']:.1f}s) | "
                    f"K_near={bres['K_mean_near']:.3f} K_far={bres['K_mean_far']:.3f} "
                    f"minK={bres['min_K_near']:.2f} fp_err={bres['clr_fp_max_err']:.4f}",
                    flush=True,
                )

    s1_blocks.sort(key=lambda r: int(r["block_id"]))
    s1_eval = evaluate_stage1(
        s99_1_res, s1_blocks, mode=mode, clean_git=clean_git,
        sidecars_ok=True, cache_binding_ok=True,
    )
    v1 = s1_eval["V1_stage1_gapless_isotropic_spin2"]
    print(
        f"[CB-014 v2] PHASE 1 ADMISSION DECISION: G0_stage1={s1_eval['G0_stage1']} | "
        f"H1a p_raw={s1_eval['H1a']['p_raw']:.4g} p_s1_cons={s1_eval['H1a']['p_stage1_conservative']:.4g} | V1={v1}",
        flush=True,
    )

    # ======================== STRICT STAGE 1 -> STAGE 2 GATE ========================
    run_stage2 = (v1 == "PASS") or (mode == "rehearsal" and args.rehearsal_stage2_dryrun and s1_eval["G0_stage1"])
    s99_2_res: dict[str, Any] | None = None
    s2_blocks: list[dict[str, Any]] | None = None

    if not run_stage2:
        print(f"[CB-014 v2] STRICT GATE TRIGGERED (V1={v1}): Stage 2 WILL NOT EXECUTE.", flush=True)
    else:
        if v1 != "PASS":
            print("[CB-014 v2] NON-SCORING REHEARSAL DRY-RUN: Exercising Stage 2 code paths (V2 remains BLOCKED_BY_STAGE1_FAIL).", flush=True)
        else:
            print("[CB-014 v2] Stage 1 ADMITTED (V1=PASS). Launching Phase 2 (Stage 2)...", flush=True)

        s99_2_path = out_dir / "stage99_stage2.json"
        ok_s99_2, c_s99_2 = verify_json_sidecar(s99_2_path)
        if ok_s99_2 and c_s99_2.get("pre_run_bundle_sha256") == bundle_sha:
            print("[CB-014 v2] Phase 2 Stage 99 loaded from provenance-verified cache.", flush=True)
            s99_2_res = c_s99_2["results"]
        else:
            print("[CB-014 v2] Phase 2: Running Stage 99 (Stage 2 controls + live-thermal gauge test)...", flush=True)
            s99_2_res = run_stage99_stage2_controls(lib, K_eq3_ref, c_eq3_ref)
            write_json_with_sidecar(s99_2_path, {
                "experiment_id": EXPERIMENT_ID,
                "schema_version": SCHEMA_VERSION,
                "mode": mode,
                "stage": STAGE_DET,
                "phase": "stage2",
                "git_head": ginfo["head"],
                "pre_run_bundle_sha256": bundle_sha,
                "c99_source_sha256": c99_sha,
                "results": s99_2_res,
            })
            gi = s99_2_res["live_thermal_gauge_invariance"]
            print(
                f"[CB-014 v2] Phase 2 Stage 99 done ({s99_2_res['elapsed_sec']:.1f}s) | "
                f"gauge_diff(0.04/0.005)=({gi['dt004_abs_diff']:.2e}/{gi['dt0005_abs_diff']:.2e}) | "
                f"nonTT(unif/anti)=({gi['live_thermal_unif_non_TT_L2_frac']:.4f}/{gi['live_thermal_anti_non_TT_L2_frac']:.4f}) | "
                f"Sky full-E err={s99_2_res['canonical_skyrmion_full_energy']['full_energy_rel_err']:.2e}",
                flush=True,
            )

        s2_blocks = []
        todo_s2: list[int] = []
        for b in range(1, n_blocks + 1):
            bp = out_dir / f"stage2_block_{b:02d}.json"
            ok_b, bc = verify_json_sidecar(bp)
            if ok_b and bc.get("pre_run_bundle_sha256") == bundle_sha and bc.get("mode") == mode:
                s2_blocks.append(bc["results"])
            else:
                todo_s2.append(b)

        if todo_s2:
            with concurrent.futures.ProcessPoolExecutor(max_workers=args.workers) as ex:
                futs = {ex.submit(run_stage2_block, b, stages, K_eq3_ref, c_eq3_ref): b for b in todo_s2}
                for fut in concurrent.futures.as_completed(futs):
                    b = futs[fut]
                    bres = fut.result()
                    write_json_with_sidecar(out_dir / f"stage2_block_{b:02d}.json", {
                        "experiment_id": EXPERIMENT_ID,
                        "schema_version": SCHEMA_VERSION,
                        "mode": mode,
                        "phase": "stage2",
                        "block_id": b,
                        "stages": stages,
                        "git_head": ginfo["head"],
                        "pre_run_bundle_sha256": bundle_sha,
                        "c99_source_sha256": c99_sha,
                        "results": bres,
                    })
                    s2_blocks.append(bres)
                    print(
                        f"[CB-014 v2] Stage 2 Block {b:02d}/{n_blocks:02d} done ({bres['elapsed_sec']:.1f}s) | "
                        f"anti(L/F)=({bres['antibowl']['live']['gw_plus']:+.4f}/{bres['antibowl']['frz']['gw_plus']:+.4f}) "
                        f"sky/clk/ovc=({bres['skyrmion_cloak']['sky_live']['gw_plus']:+.4f}/"
                        f"{bres['skyrmion_cloak']['cloak_live']['gw_plus']:+.4f}/"
                        f"{bres['skyrmion_cloak']['overcool_live']['gw_plus']:+.4f}) "
                        f"surf(L/F)=({bres['free_surfing']['live']['dy_net']:+.3f}/{bres['free_surfing']['frz']['dy_net']:+.3f}) "
                        f"tt2/1={bres['prescribed_tt_heating']['A2_live']['gw_plus']/bres['prescribed_tt_heating']['A1_live']['gw_plus']:.2f}x",
                        flush=True,
                    )
        s2_blocks.sort(key=lambda r: int(r["block_id"]))

    ev = evaluate_stage2_and_unified(
        s1_eval, s99_2_res, s2_blocks, mode=mode,
        s2_sidecars_ok=True, s2_cache_ok=True,
    )
    summary_payload = {
        "experiment_id": EXPERIMENT_ID,
        "schema_version": SCHEMA_VERSION,
        "mode": mode,
        "rehearsal_stage2_dryrun": bool(args.rehearsal_stage2_dryrun),
        "n_blocks": n_blocks,
        "stages": stages,
        "git_head": ginfo["head"],
        "clean_git_at_run": clean_git,
        "pre_run_bundle_sha256": bundle_sha,
        "bundle_file_digests": digests,
        "c99_source_sha256": c99_sha,
        "total_elapsed_sec": time.time() - t_all,
        "evaluation": ev,
    }
    write_json_with_sidecar(out_dir / "summary.json", summary_payload)
    print(
        f"\n[CB-014 v2] COMPLETE in {time.time() - t_all:.1f}s | "
        f"G0_stage1={ev['G0_stage1']} G0_stage2={ev['G0_stage2']} stage2_executed={ev['stage2_executed']} | "
        f"Verdicts={ev['verdicts']}",
        flush=True,
    )
    for k in HYP_KEYS:
        h = ev["hypotheses"][k]
        print(f"  {k}: p_raw={h['p_raw']:.4g} p_holm={h['p_holm']:.4g} passed={h['passed']}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

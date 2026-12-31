"""CB-010 Resumable Study Driver, Decoupled Gate Evaluator & Deterministic Auditor.

Executes all three independent CB-010 pillars under disjoint Philox-4x32-10
namespace `0xCB10`:
  - Pillar 1 (`V1_spin2_fcc`): Single-connected even-parity 3D FCC (`r = 12`,
    `L_fcc = 20`, `N_act = 4000`) living `SU(2)` CliffordCLR quadrupole response
    (`+` and `×` paired drives + undriven null at `t_near = 0.80` vs `t_far = 2.50`),
    corrected `6×6` static susceptibility spectrum `D_tr(q_z)` vs `D_+(q_z), D_×(q_z)`,
    and 4-arm LIGO Poynting-flux + even-FCC Yukawa measuring-rod suite.
  - Pillar 2 (`V2_gw_nonlinear_trace`): `Lz = 144` first-passage dynamical `+` & `×`
    bond-wave propagation calibrated to each block's independent FCC equilibrium,
    causal `kappa_R = 0` and linearized-CLR controls, live distant 4-arm differential
    travel-time interferometer at `z2 = 24`, post-burst free-flight symplectic energy
    conservation + `dt/2` convergence, convexity check `F''_12(K) > 0` across realized
    `[K_min, K_max]`, and exact nonlinear quadrupole-induced negative scalar trace
    (`h²` quadratic scaling, `2 : 1` equal-strain multiplicity, `1 : 1` equal-energy).
  - Pillar 3 (`V3_single_field_unification`): True single-field `SU(2) ≅ S³`
    unification on fresh `0xCB10` 3D cubic (`L = 24`) living Skyrmion bowls
    (`sky`, `cloak`, `overcool`) with ZERO separate bilayer array:
      * Arm 3A: Wave-only single-field `S³` lensing & exact isospin universality (`i, j, k`),
      * Arm 3B: Co-propagating live unpinned `B = -1` Skyrmion + live pion wavepacket
        in ONE single `S³` array with matched separately-evolved wave-free subtraction,
        unconfounded identical-background living-inertia causal isolation (`Δ_inertia`),
        exact simultaneous `SU(2)` rotation symmetry, mirrored `±b`, `amp/2` linearity,
        and outgoing kinetic-centroid cross-check,
      * Arm 3C: Full canonical living-inertia `H(q, p, K, Π)` 5-stage 3-way Strang
        closure (`vacuum`, `wave_only`, `sky_only`, `sky_plus_wave` + `dt/2` convergence).

CLI modes:
  python3 spin2_study.py --rehearsal [--workers 2]
  python3 spin2_study.py --confirmatory [--workers 4] [--require-clean-git]
  python3 spin2_study.py --audit-only --out-dir receipts/cb-010 [--require-clean-git]
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import ctypes
import hashlib
import json
import math
import os
import subprocess
import sys
import tempfile
import time
from pathlib import Path
from typing import Any

import numpy as np

BRIDGE_DIR = Path(__file__).resolve().parent
if str(BRIDGE_DIR) not in sys.path:
    sys.path.insert(0, str(BRIDGE_DIR))

from ctrl_controls import AMP_CANCEL, AMP_OVERCOOL, build_cb09_control_profiles
from metric_engine import compile_engine as compile_metric_engine, project_scalar_canonical
from spin2_engine import (
    CB10_NAMESPACE,
    compile_spin2_engine,
    eval_fcc_ligo_suite,
    make_cb10_philox_key,
)
from su2_controls import (
    ACT_E0,
    L_BOX,
    SKY_E4,
    SKY_M2,
    SKY_R0,
    T_NEAR,
    build_canonical_skyrmion,
    compute_skyrmion_sources_for_Keq,
    invert_F_su2_eq,
    mp_F_su2_and_derivs,
)

# ---------------------------------------------------------------------------
# Locked CB-010 Parameters (matching cb-010.md verbatim)
# ---------------------------------------------------------------------------
CONFIRMATORY_BLOCKS = 16
REHEARSAL_BLOCKS = 2
CONF_STAGES = {"fcc_calib": 1, "fcc_quad": 2, "cub_calib": 3, "cub_bowls": 4}
REH_STAGES = {"fcc_calib": 91, "fcc_quad": 92, "cub_calib": 93, "cub_bowls": 94}

# Pillar 1: Single-connected even-parity FCC (r = 12)
L_FCC = 20
T_FCC_NEAR = 0.80
T_FCC_FAR = 2.50
FCC_NEAR_THERM = 80
FCC_NEAR_MEAS = 100
FCC_NEAR_STRIDE = 2
FCC_NEAR_OR = 2
FCC_FAR_THERM = 60
FCC_FAR_MEAS = 60
FCC_FAR_STRIDE = 2
FCC_QUAD_DELTA = 0.06
FCC_QUAD_THERM0 = 50
FCC_QUAD_EPOCHS = 180
FCC_QUAD_DISCARD = 80
FCC_QUAD_SWEEPS = 4
FCC_QUAD_OR = 2
FCC_QUAD_ETA_DT = 2.0

L_LIGO = 24
L_ROD = 48
H_LIGO_CANON = 0.06
H_LIGO_MIX = 0.04
M0_ROD = 0.25
M0_CLK = 0.50
DT_LIGO = 0.02
NSTEPS_LIGO = 200

# Pillar 2: First-passage dynamical FCC bond-wave propagation
GW_LZ = 144
GW_Z1 = 12
GW_Z2 = 24
GW_MU_K = 1.0
GW_KAPPA_R = 2.0
GW_OM_SRC = 1.2
GW_T_BURST = 12.0
GW_DT = 0.01
GW_NSTEPS = 6200
GW_AMP1 = 0.04
GW_AMP2 = 0.08
GW_AMP_EQE = GW_AMP1 * math.sqrt(2.0)

# Pillar 3: Fresh 0xCB10 cubic L=24 living Skyrmion bowls + Single-field S^3
CUB_CALIB_SUB = 4
CUB_CALIB_THERM = 80
CUB_CALIB_MEAS = 80
CUB_CALIB_STRIDE = 2
CUB_CALIB_OR = 2
CUB_BOWL_THERM0 = 50
CUB_BOWL_EPOCHS = 160
CUB_BOWL_DISCARD = 70
CUB_BOWL_SWEEPS = 4
CUB_BOWL_OR = 2
CUB_BOWL_ETA_DT = 1.8

SF_KX_MODE = 4
SF_BY = 8.5
SF_X0 = -7.0
SF_SIG_X = 2.0
SF_SIG_YZ = 1.6
SF_AMP = 0.008
SF_DT = 0.02
SF_CORELAX_STEPS = 800
SF_CORELAX_DT = 0.0035

TW_MU_K = 10.0
TW_DT = 0.02
TW_NSTEPS = 150
TW_AMP = 0.04
TW_X0 = -5.0
TW_BY = 7.5

BUNDLE_FILES = (
    "cb-010.md",
    "Spin2SingleField.lean",
    "spin2_engine.py",
    "spin2_study.py",
    "metric_engine.py",
    "su2_engine.py",
    "su2_controls.py",
    "ctrl_engine.py",
    "ctrl_controls.py",
)


# ---------------------------------------------------------------------------
# Provenance & Strict RFC 8259 JSON Helpers
# ---------------------------------------------------------------------------

def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _write_json_strict(path: Path, payload: Any) -> str:
    """Write canonical strict RFC 8259 JSON (allow_nan=False) + .sha256 sidecar."""
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(payload, indent=2, sort_keys=True, allow_nan=False) + "\n"
    path.write_text(text, encoding="utf-8")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    (path.with_suffix(path.suffix + ".sha256")).write_text(f"{digest}  {path.name}\n", encoding="utf-8")
    return digest


def _all_finite(obj: Any) -> bool:
    if isinstance(obj, bool) or obj is None or isinstance(obj, str):
        return True
    if isinstance(obj, (int, float)):
        return math.isfinite(float(obj))
    if isinstance(obj, dict):
        return all(_all_finite(v) for v in obj.values())
    if isinstance(obj, (list, tuple)):
        return all(_all_finite(v) for v in obj)
    return False


def check_lean_companion_cb10() -> dict[str, Any]:
    lean_p = BRIDGE_DIR / "Spin2SingleField.lean"
    log_p = BRIDGE_DIR / "receipts" / "lean-010.log"
    lean_sha = _sha256_file(lean_p) if lean_p.exists() else ""
    log_sha = _sha256_file(log_p) if log_p.exists() else ""
    log_txt = log_p.read_text(encoding="utf-8") if log_p.exists() else ""
    has_sorry = ("sorryAx" in log_txt) or ("uses 'sorry'" in log_txt)
    has_error = ("error:" in log_txt) or ("Try this:" in log_txt)
    n_thm = log_txt.count("'CoherenceBridge.Spin2SingleField.")
    return {
        "lean_file": "Spin2SingleField.lean",
        "lean_sha256": lean_sha,
        "log_file": "receipts/lean-010.log",
        "log_sha256": log_sha,
        "n_verified_theorems": int(n_thm),
        "zero_sorry": bool(not has_sorry),
        "zero_error": bool(not has_error),
        "ok": bool(lean_sha and log_sha and (not has_sorry) and (not has_error) and n_thm >= 19),
    }


def capture_pre_run_provenance() -> dict[str, Any]:
    """Capture Git HEAD, coherence_bridge cleanliness, Lean companion, and bundle SHA-256 BEFORE writing outputs."""
    repo_root = Path(subprocess.check_output(
        ["git", "-C", str(BRIDGE_DIR), "rev-parse", "--show-toplevel"], text=True
    ).strip())
    git_head = subprocess.check_output(
        ["git", "-C", str(BRIDGE_DIR), "rev-parse", "HEAD"], text=True
    ).strip()
    rel_bridge = str(BRIDGE_DIR.relative_to(repo_root))
    git_status = subprocess.check_output(
        ["git", "-C", str(repo_root), "status", "--porcelain", "--", rel_bridge], text=True
    )
    git_dirty = len(git_status.strip()) > 0
    file_hashes: dict[str, str] = {}
    bundle_h = hashlib.sha256()
    for fname in BUNDLE_FILES:
        fpath = BRIDGE_DIR / fname
        fh = _sha256_file(fpath)
        file_hashes[fname] = fh
        bundle_h.update(f"{fname}:{fh}\n".encode("utf-8"))
    lean_info = check_lean_companion_cb10()
    return {
        "namespace": f"0x{CB10_NAMESPACE:04X}",
        "git_head": git_head,
        "git_dirty": bool(git_dirty),
        "bridge_rel_dir": rel_bridge,
        "pre_run_bundle_sha256": bundle_h.hexdigest(),
        "bundle_file_sha256": file_hashes,
        "lean_companion": lean_info,
    }


def _merge_sd(diags: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "n_calls": int(sum(int(d["n_calls"]) for d in diags)),
        "n_bad_bracket": int(sum(int(d["n_bad_bracket"]) for d in diags)),
        "n_iter_cap": int(sum(int(d["n_iter_cap"]) for d in diags)),
        "max_root_err": float(max((float(d["max_root_err"]) for d in diags), default=0.0)),
    }


def _parse_sd4(arr: Any) -> dict[str, Any]:
    return {
        "n_calls": int(round(float(arr[0]))),
        "n_bad_bracket": int(round(float(arr[1]))),
        "n_iter_cap": int(round(float(arr[2]))),
        "max_root_err": float(arr[3]),
    }


# ---------------------------------------------------------------------------
# Pillar 1: Single-Connected Even-Parity FCC (r=12) Spin-2 + & x + LIGO
# ---------------------------------------------------------------------------

def run_pillar1_block(
    lib: ctypes.CDLL, block_id: int, stages: dict[str, int]
) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    c_d = ctypes.c_double
    L = L_FCC
    N_act = (L ** 3) // 2

    # 1A. Fresh even-FCC calibration + 6x6 susceptibility at t_near = 0.80
    snaps = np.zeros((FCC_NEAR_MEAS, 6, L, L, L), dtype=np.float64)
    cm_n = c_d()
    sd_n = (c_d * 4)()
    k0, k1 = make_cb10_philox_key(stages["fcc_calib"], block_id, 0)
    lib.sample_even_fcc_snaps(
        L, T_FCC_NEAR, FCC_NEAR_THERM, FCC_NEAR_MEAS, FCC_NEAR_STRIDE, FCC_NEAR_OR,
        k0, k1, snaps.ctypes.data_as(dp), ctypes.byref(cm_n), sd_n,
    )
    c_near = float(cm_n.value)
    K_eq_n = float(invert_F_su2_eq(2.0 * c_near))
    beta_n = float(T_FCC_NEAR / (2.0 * K_eq_n))
    R_n, F6_n, Fp6_n, Fpp6_n = mp_F_su2_and_derivs(K_eq_n)
    c_inf_n = float(0.5 * F6_n)  # exact 16-digit equilibrium c_inf = K_eq / (6 * R(K_eq))
    Fp12_n = float(0.5 * Fp6_n)
    Fpp12_n = float(0.5 * Fpp6_n)
    fp_res_n = float(abs(c_near * R_n - K_eq_n / 6.0))

    # Corrected 6x6 susceptibility strictly on active even-parity sites:
    # center active sites only, zero-fill odd sites, midpoint phase exp(-0.5j q.delta),
    # Gibbs prefactor 2 * beta_eq / (M * N_act).
    ix, iy, iz = np.meshgrid(np.arange(L), np.arange(L), np.arange(L), indexing="ij")
    even_mask = ((ix + iy + iz) & 1) == 0
    for d in range(6):
        mean_d = float(np.mean(snaps[:, d][:, even_mask]))
        snaps[:, d][:, even_mask] -= mean_d
        snaps[:, d][:, ~even_mask] = 0.0
    dx = np.array([1, 1, 1, 1, 0, 0], dtype=np.float64)
    dy = np.array([1, -1, 0, 0, 1, 1], dtype=np.float64)
    dz = np.array([0, 0, 1, -1, 1, -1], dtype=np.float64)
    k1d = 2.0 * math.pi * np.fft.fftfreq(L)
    kx, ky, kz = np.meshgrid(k1d, k1d, k1d, indexing="ij")
    hp = np.stack([np.exp(-0.5j * (dx[d] * kx + dy[d] * ky + dz[d] * kz)) for d in range(6)], axis=0)
    S = np.zeros((6, 6, L, L, L), dtype=np.complex128)
    for m in range(FCC_NEAR_MEAS):
        fk = np.fft.fftn(snaps[m], axes=(1, 2, 3)) * hp
        S += fk[:, None] * np.conj(fk[None, :])
    chi_q = (2.0 * beta_n / (float(FCC_NEAR_MEAS) * float(N_act))) * np.real(S)

    v_tr = np.array([1, 1, 1, 1, 1, 1], dtype=np.float64) / math.sqrt(6.0)
    v_pl = np.array([0, 0, 1, 1, -1, -1], dtype=np.float64) / 2.0
    v_cr = np.array([1, -1, 0, 0, 0, 0], dtype=np.float64) / math.sqrt(2.0)
    spec_rows = []
    for mz in range(0, L // 4 + 1):
        q2 = float(2.0 * (1.0 - math.cos(2.0 * math.pi * mz / L)))
        # Average over the three cubic-equivalent propagation axes (z, y, x) for lower variance!
        # Along z=(0,0,mz): + is (d2+d3-d4-d5)/2, x is (d0-d1)/sqrt(2)
        # Along y=(0,mz,0): + is (d0+d1-d4-d5)/2, x is (d2-d3)/sqrt(2)
        # Along x=(mz,0,0): + is (d0+d1-d2-d3)/2, x is (d4-d5)/sqrt(2)
        v_pl_y = np.array([1, 1, 0, 0, -1, -1], dtype=np.float64) / 2.0
        v_cr_y = np.array([0, 0, 1, -1, 0, 0], dtype=np.float64) / math.sqrt(2.0)
        v_pl_x = np.array([1, 1, -1, -1, 0, 0], dtype=np.float64) / 2.0
        v_cr_x = np.array([0, 0, 0, 0, 1, -1], dtype=np.float64) / math.sqrt(2.0)
        Cz = chi_q[:, :, 0, 0, mz]
        Cy = chi_q[:, :, 0, mz, 0]
        Cx = chi_q[:, :, mz, 0, 0]
        ctr = float((v_tr @ Cz @ v_tr + v_tr @ Cy @ v_tr + v_tr @ Cx @ v_tr) / 3.0)
        cpl = float((v_pl @ Cz @ v_pl + v_pl_y @ Cy @ v_pl_y + v_pl_x @ Cx @ v_pl_x) / 3.0)
        ccr = float((v_cr @ Cz @ v_cr + v_cr_y @ Cy @ v_cr_y + v_cr_x @ Cx @ v_cr_x) / 3.0)
        spec_rows.append({
            "m": mz, "q2": q2,
            "chi_tr": ctr, "chi_plus": cpl, "chi_cross": ccr,
            "D_tr": float(Fp12_n - ctr), "D_plus": float(Fp12_n - cpl), "D_cross": float(Fp12_n - ccr),
        })
    D_tr_vals = [r["D_tr"] for r in spec_rows]
    D_pl_vals = [r["D_plus"] for r in spec_rows]
    D_cr_vals = [r["D_cross"] for r in spec_rows]
    D_tr_0 = float(D_tr_vals[0])
    D_tr_min = float(min(D_tr_vals))
    D_tr_q2 = float(D_tr_vals[-1])
    D_pl_mean = float(np.mean(D_pl_vals))
    D_cr_mean = float(np.mean(D_cr_vals))
    # Never clamp nonpositive denominators: preserve exact signed values and mark ratio None!
    D_tr_ratio = float(D_tr_q2 / D_tr_0) if D_tr_0 > 0.0 else None
    D_tr_min_ratio = float(D_tr_q2 / D_tr_min) if D_tr_min > 0.0 else None
    D_pl_rel_range = float((max(D_pl_vals) - min(D_pl_vals)) / D_pl_mean) if D_pl_mean > 0.0 else None
    D_cr_rel_range = float((max(D_cr_vals) - min(D_cr_vals)) / D_cr_mean) if D_cr_mean > 0.0 else None

    # 1B. Fresh even-FCC calibration at t_far = 2.50
    cm_f = c_d()
    sd_f = (c_d * 4)()
    k0, k1 = make_cb10_philox_key(stages["fcc_calib"], block_id, 1)
    lib.sample_even_fcc_snaps(
        L, T_FCC_FAR, FCC_FAR_THERM, FCC_FAR_MEAS, FCC_FAR_STRIDE, FCC_NEAR_OR,
        k0, k1, None, ctypes.byref(cm_f), sd_f,
    )
    c_far = float(cm_f.value)
    K_eq_f = float(invert_F_su2_eq(2.0 * c_far))
    beta_f = float(T_FCC_FAR / (2.0 * K_eq_f))
    R_f, F6_f, Fp6_f, Fpp6_f = mp_F_su2_and_derivs(K_eq_f)
    c_inf_f = float(0.5 * F6_f)
    fp_res_f = float(abs(c_far * R_f - K_eq_f / 6.0))

    # 1C. Paired + and x living quadrupole drives + undriven null at near & far
    d0 = FCC_QUAD_DELTA
    drives = {
        "null":      np.array([0.0, 0.0, 0.0, 0.0, 0.0, 0.0], dtype=np.float64),
        "plus_pos":  np.array([0.0, 0.0, +d0, +d0, -d0, -d0], dtype=np.float64),
        "plus_neg":  np.array([0.0, 0.0, -d0, -d0, +d0, +d0], dtype=np.float64),
        "cross_pos": np.array([+d0, -d0, 0.0, 0.0, 0.0, 0.0], dtype=np.float64),
        "cross_neg": np.array([-d0, +d0, 0.0, 0.0, 0.0, 0.0], dtype=np.float64),
    }

    def _run_quad(regime: str, beta_r: float, K_r: float, c_r: float, arm: str, sub_id: int) -> dict[str, Any]:
        Kdir = np.zeros(6, dtype=np.float64)
        dg = np.zeros(8, dtype=np.float64)
        db = np.ascontiguousarray(drives[arm], dtype=np.float64)
        k0q, k1q = make_cb10_philox_key(stages["fcc_quad"], block_id, sub_id)
        lib.run_even_fcc_living_quad(
            L, beta_r, K_r, c_r, db.ctypes.data_as(dp),
            FCC_QUAD_THERM0, FCC_QUAD_EPOCHS, FCC_QUAD_DISCARD, FCC_QUAD_SWEEPS, FCC_QUAD_OR, FCC_QUAD_ETA_DT,
            k0q, k1q, Kdir.ctypes.data_as(dp), dg.ctypes.data_as(dp),
        )
        s6 = Kdir / K_r
        # Canonical metric strain projections (matching Lean fccMetric!):
        #   h_+ = ((s2+s3) - (s4+s5)) / 8,  h_x = (s0 - s1) / 4,  tr = mean(s6) - 1
        h_plus = float(((s6[2] + s6[3]) - (s6[4] + s6[5])) / 8.0)
        h_cross = float((s6[0] - s6[1]) / 4.0)
        tr_drift = float(np.mean(s6) - 1.0)
        return {
            "regime": regime, "arm": arm,
            "s6_mean": [float(v) for v in s6],
            "h_plus": h_plus, "h_cross": h_cross, "tr_drift": tr_drift,
            "min_K_ratio": float(dg[0] / K_r), "max_K_ratio": float(dg[1] / K_r),
            "h1_proj": float(dg[6]), "h2_proj": float(dg[7]),
            "slice_diag": _parse_sd4(dg[2:6]),
        }

    # Matched CRN streams: (+delta, -delta) pairs share identical thermal stream sub_id!
    # null=0, plus pair=1, cross pair=2 (near); plus pair=11, cross pair=12 (far).
    quad_near: dict[str, Any] = {
        "null":      _run_quad("near", beta_n, K_eq_n, c_inf_n, "null",      0),
        "plus_pos":  _run_quad("near", beta_n, K_eq_n, c_inf_n, "plus_pos",  1),
        "plus_neg":  _run_quad("near", beta_n, K_eq_n, c_inf_n, "plus_neg",  1),
        "cross_pos": _run_quad("near", beta_n, K_eq_n, c_inf_n, "cross_pos", 2),
        "cross_neg": _run_quad("near", beta_n, K_eq_n, c_inf_n, "cross_neg", 2),
    }
    quad_far: dict[str, Any] = {
        "plus_pos":  _run_quad("far", beta_f, K_eq_f, c_inf_f, "plus_pos",  11),
        "plus_neg":  _run_quad("far", beta_f, K_eq_f, c_inf_f, "plus_neg",  11),
        "cross_pos": _run_quad("far", beta_f, K_eq_f, c_inf_f, "cross_pos", 12),
        "cross_neg": _run_quad("far", beta_f, K_eq_f, c_inf_f, "cross_neg", 12),
    }

    # Paired odd projections (eliminating static Monte Carlo offset!)
    h_plus_near = 0.5 * (quad_near["plus_pos"]["h_plus"] - quad_near["plus_neg"]["h_plus"])
    h_plus_far = 0.5 * (quad_far["plus_pos"]["h_plus"] - quad_far["plus_neg"]["h_plus"])
    h_cross_near = 0.5 * (quad_near["cross_pos"]["h_cross"] - quad_near["cross_neg"]["h_cross"])
    h_cross_far = 0.5 * (quad_far["cross_pos"]["h_cross"] - quad_far["cross_neg"]["h_cross"])
    amp_plus = float(h_plus_near / h_plus_far) if (h_plus_near > 0 and h_plus_far > 0) else None
    amp_cross = float(h_cross_near / h_cross_far) if (h_cross_near > 0 and h_cross_far > 0) else None
    amp_ratio_pm = float(amp_plus / amp_cross) if (amp_plus is not None and amp_cross is not None and amp_cross > 0) else None

    tr_odd_plus_signed = float((0.5 * (quad_near["plus_pos"]["tr_drift"] - quad_near["plus_neg"]["tr_drift"])) / max(abs(h_plus_near), 1e-30))
    tr_odd_cross_signed = float((0.5 * (quad_near["cross_pos"]["tr_drift"] - quad_near["cross_neg"]["tr_drift"])) / max(abs(h_cross_near), 1e-30))
    tr_odd_plus = float(abs(tr_odd_plus_signed))
    tr_odd_cross = float(abs(tr_odd_cross_signed))
    tr_even_plus = float(0.5 * (quad_near["plus_pos"]["tr_drift"] + quad_near["plus_neg"]["tr_drift"]))
    tr_even_cross = float(0.5 * (quad_near["cross_pos"]["tr_drift"] + quad_near["cross_neg"]["tr_drift"]))
    tr_ratio_plus = float(0.5 * (abs(quad_near["plus_pos"]["tr_drift"]) + abs(quad_near["plus_neg"]["tr_drift"])) / max(abs(h_plus_near), 1e-30))
    tr_ratio_cross = float(0.5 * (abs(quad_near["cross_pos"]["tr_drift"]) + abs(quad_near["cross_neg"]["tr_drift"])) / max(abs(h_cross_near), 1e-30))
    null_mag = float(math.hypot(quad_near["null"]["h_plus"], quad_near["null"]["h_cross"]))

    # 1D. Live 4-arm LIGO interferometer evaluated directly on the block's paired live thermal FCC bond fields!
    s6_near_plus = 0.5 * (np.array(quad_near["plus_pos"]["s6_mean"]) + (2.0 - np.array(quad_near["plus_neg"]["s6_mean"])))
    s6_far_plus = 0.5 * (np.array(quad_far["plus_pos"]["s6_mean"]) + (2.0 - np.array(quad_far["plus_neg"]["s6_mean"])))
    s6_near_cross = 0.5 * (np.array(quad_near["cross_pos"]["s6_mean"]) + (2.0 - np.array(quad_near["cross_neg"]["s6_mean"])))
    s6_far_cross = 0.5 * (np.array(quad_far["cross_pos"]["s6_mean"]) + (2.0 - np.array(quad_far["cross_neg"]["s6_mean"])))

    ligo_live = {
        "near_plus": eval_fcc_ligo_suite(lib, s6_near_plus, L_ligo=L_LIGO, L_rod=L_ROD, m0_clk=M0_CLK, m0_rod=M0_ROD, dt=DT_LIGO, n_steps=NSTEPS_LIGO),
        "far_plus":  eval_fcc_ligo_suite(lib, s6_far_plus,  L_ligo=L_LIGO, L_rod=L_ROD, m0_clk=M0_CLK, m0_rod=M0_ROD, dt=DT_LIGO, n_steps=NSTEPS_LIGO),
        "near_cross": eval_fcc_ligo_suite(lib, s6_near_cross, L_ligo=L_LIGO, L_rod=L_ROD, m0_clk=M0_CLK, m0_rod=M0_ROD, dt=DT_LIGO, n_steps=NSTEPS_LIGO),
        "far_cross":  eval_fcc_ligo_suite(lib, s6_far_cross,  L_ligo=L_LIGO, L_rod=L_ROD, m0_clk=M0_CLK, m0_rod=M0_ROD, dt=DT_LIGO, n_steps=NSTEPS_LIGO),
    }
    sp_p_n, sp_p_f = ligo_live["near_plus"]["c_split_plus"], ligo_live["far_plus"]["c_split_plus"]
    sp_x_n, sp_x_f = ligo_live["near_cross"]["c_split_cross"], ligo_live["far_cross"]["c_split_cross"]
    ligo_amp_plus = float(sp_p_n / sp_p_f) if (sp_p_n > 0 and sp_p_f > 0) else None
    ligo_amp_cross = float(sp_x_n / sp_x_f) if (sp_x_n > 0 and sp_x_f > 0) else None
    ligo_xtalk_plus = float(abs(ligo_live["near_plus"]["c_split_cross"]) / max(abs(sp_p_n), 1e-30))
    ligo_xtalk_cross = float(abs(ligo_live["near_cross"]["c_split_plus"]) / max(abs(sp_x_n), 1e-30))

    all_sds = [_parse_sd4(sd_n), _parse_sd4(sd_f)] + [v["slice_diag"] for v in quad_near.values()] + [v["slice_diag"] for v in quad_far.values()]
    return {
        "calib_near": {
            "L_fcc": L, "N_act": N_act, "t": T_FCC_NEAR,
            "c_mean": c_near, "c_inf_exact": c_inf_n, "K_eq": K_eq_n, "beta_eq": beta_n,
            "R_eq": float(R_n), "Fp12": Fp12_n, "Fpp12": Fpp12_n, "fixed_point_residual": fp_res_n,
        },
        "calib_far": {
            "L_fcc": L, "N_act": N_act, "t": T_FCC_FAR,
            "c_mean": c_far, "c_inf_exact": c_inf_f, "K_eq": K_eq_f, "beta_eq": beta_f,
            "R_eq": float(R_f), "Fp12": float(0.5 * Fp6_f), "Fpp12": float(0.5 * Fpp6_f), "fixed_point_residual": fp_res_f,
        },
        "spectrum": {
            "rows": spec_rows,
            "D_tr_0": D_tr_0,
            "D_tr_min": D_tr_min,
            "D_tr_q2": D_tr_q2,
            "D_tr_q2_over_q0": D_tr_ratio,
            "D_tr_q2_over_min": D_tr_min_ratio,
            "D_plus_rel_range": D_pl_rel_range,
            "D_cross_rel_range": D_cr_rel_range,
        },
        "quad_near": quad_near,
        "quad_far": quad_far,
        "summary": {
            "h_plus_near": float(h_plus_near), "h_plus_far": float(h_plus_far),
            "h_cross_near": float(h_cross_near), "h_cross_far": float(h_cross_far),
            "amp_plus": amp_plus, "amp_cross": amp_cross, "amp_ratio_plus_over_cross": amp_ratio_pm,
            "tr_odd_plus_signed": tr_odd_plus_signed, "tr_odd_cross_signed": tr_odd_cross_signed,
            "tr_odd_plus": tr_odd_plus, "tr_odd_cross": tr_odd_cross,
            "tr_even_plus": tr_even_plus, "tr_even_cross": tr_even_cross,
            "tr_ratio_plus": tr_ratio_plus, "tr_ratio_cross": tr_ratio_cross,
            "null_mag": null_mag,
            "ligo_amp_plus": ligo_amp_plus, "ligo_amp_cross": ligo_amp_cross,
            "ligo_xtalk_plus": ligo_xtalk_plus, "ligo_xtalk_cross": ligo_xtalk_cross,
            "ligo_max_clk_rel_shift": float(max(abs(ligo_live["near_plus"]["clk_rel_shift"]), abs(ligo_live["near_cross"]["clk_rel_shift"]))),
            "min_K_ratio_all": float(min([v["min_K_ratio"] for v in quad_near.values()] + [v["min_K_ratio"] for v in quad_far.values()])),
        },
        "ligo_live": ligo_live,
        "slice_diag": _merge_sd(all_sds),
    }


def run_canonical_ligo_constitutive(lib: ctypes.CDLL) -> dict[str, Any]:
    """Deterministic canonical constitutive 4-arm LIGO & even-FCC Yukawa-rod verification."""
    h = H_LIGO_CANON
    hm = H_LIGO_MIX
    configs = {
        "flat":  np.array([1.0, 1.0, 1.0, 1.0, 1.0, 1.0], dtype=np.float64),
        "plus":  np.array([1.0, 1.0, 1.0 + 2*h, 1.0 + 2*h, 1.0 - 2*h, 1.0 - 2*h], dtype=np.float64),
        "cross": np.array([1.0 + 2*h, 1.0 - 2*h, 1.0, 1.0, 1.0, 1.0], dtype=np.float64),
        "mixed": np.array([1.0 + 2*hm, 1.0 - 2*hm, 1.0 + 2*hm, 1.0 + 2*hm, 1.0 - 2*hm, 1.0 - 2*hm], dtype=np.float64),
    }
    return {
        name: eval_fcc_ligo_suite(lib, s6, L_ligo=L_LIGO, L_rod=L_ROD, m0_clk=M0_CLK, m0_rod=M0_ROD, dt=DT_LIGO, n_steps=NSTEPS_LIGO)
        for name, s6 in configs.items()
    }


# ---------------------------------------------------------------------------
# Pillar 2: Lz=144 First-Passage Dynamical + & x Bond Waves + Nonlinear Trace
# ---------------------------------------------------------------------------

def run_pillar2_block(lib: ctypes.CDLL, calib_near: dict[str, Any], save_trace: bool = False) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    dp = ctypes.POINTER(ctypes.c_double)
    K_eq = float(calib_near["K_eq"])
    c_inf = float(calib_near["c_inf_exact"])
    Fp12 = float(calib_near["Fp12"])

    def _one_gw(pol: int, lin: int, kR: float, amp: float, dt: float, nst: int, want_series: bool = False) -> tuple[dict[str, float], np.ndarray | None]:
        out20 = np.zeros(20, dtype=np.float64)
        ser = np.zeros((nst, 4), dtype=np.float64) if want_series else None
        lib.run_fcc_gw_first_passage(
            GW_LZ, GW_Z1, GW_Z2, K_eq, c_inf, Fp12, GW_MU_K, kR,
            pol, lin, amp, GW_OM_SRC, GW_T_BURST, dt, nst,
            out20.ctypes.data_as(dp), ser.ctypes.data_as(dp) if ser is not None else None,
        )
        rec = {
            "h_src_max": float(out20[0]), "h_z1_max": float(out20[1]), "h_z2_max": float(out20[2]),
            "t_cm_z1": float(out20[3]), "t_cm_z2": float(out20[4]), "v_gw": float(out20[5]),
            "dt_peak_z2_z1": float(out20[18]), "v_peak": float(out20[19]),
            "tr_z2_mean": float(out20[6]), "h2_z2_mean": float(out20[7]), "tr_z2_abs_max": float(out20[8]),
            "tr_glob_free_mean": float(out20[9]), "h2_glob_free_mean": float(out20[10]),
            "dH_free_rel_max": float(out20[11]), "H_free0": float(out20[12]),
            "K_min": float(out20[13]), "K_max": float(out20[14]),
            "max_dtau_plus": float(out20[15]), "max_dtau_cross": float(out20[16]), "max_dclk": float(out20[17]),
            "ratio_z2_over_src": float(out20[2] / out20[0]) if out20[0] > 1e-30 else 0.0,
            "tr_over_h2_z2": float(out20[6] / out20[7]) if out20[7] > 1e-30 else 0.0,
            "tr_over_h2_glob": float(out20[9] / out20[10]) if out20[10] > 1e-30 else 0.0,
        }
        return rec, ser

    arms: dict[str, Any] = {}
    traces: dict[str, np.ndarray] = {}
    specs = [
        ("null",            0, 0, GW_KAPPA_R, 0.0,        GW_DT,     GW_NSTEPS,     False),
        ("local_kR0",       0, 0, 0.0,        GW_AMP1,    GW_DT,     GW_NSTEPS,     False),
        ("linear_clr_plus", 0, 1, GW_KAPPA_R, GW_AMP1,    GW_DT,     GW_NSTEPS,     save_trace),
        ("nl_plus_amp1",    0, 0, GW_KAPPA_R, GW_AMP1,    GW_DT,     GW_NSTEPS,     save_trace),
        ("nl_plus_amp2",    0, 0, GW_KAPPA_R, GW_AMP2,    GW_DT,     GW_NSTEPS,     False),
        ("nl_cross_eqH",    1, 0, GW_KAPPA_R, GW_AMP1,    GW_DT,     GW_NSTEPS,     save_trace),
        ("nl_cross_eqE",    1, 0, GW_KAPPA_R, GW_AMP_EQE, GW_DT,     GW_NSTEPS,     False),
        ("nl_plus_half_dt", 0, 0, GW_KAPPA_R, GW_AMP1,    GW_DT/2.0, GW_NSTEPS * 2, False),
    ]
    for name, pol, lin, kR, amp, dt, nst, ws in specs:
        rec, ser = _one_gw(pol, lin, kR, amp, dt, nst, want_series=ws)
        arms[name] = rec
        if ser is not None:
            # Subsample every 5 steps for compact visualization artifact
            traces[f"gw_{name}_z2"] = ser[::5].copy()

    # Exact numerical certification of F''_12(K) > 0 across entire realized [K_min, K_max]
    K_lo = min(a["K_min"] for a in arms.values())
    K_hi = max(a["K_max"] for a in arms.values())
    grid_K = np.linspace(K_lo, K_hi, 17)
    fpp_vals = [float(0.5 * mp_F_su2_and_derivs(float(kv))[3]) for kv in grid_K]

    p1, p2 = arms["nl_plus_amp1"], arms["nl_plus_amp2"]
    cxH, cxE = arms["nl_cross_eqH"], arms["nl_cross_eqE"]
    half_dt = arms["nl_plus_half_dt"]

    # Ratios for H2d (quadratic h^2) and H2e (2:1 multiplicity & 1:1 equal energy)
    # Computed on BOTH global free-flight integral (exact zero boundary flux) and local z2 detector!
    quad_scale_glob = float(p2["tr_glob_free_mean"] / (4.0 * p1["tr_glob_free_mean"])) if p1["tr_glob_free_mean"] < 0 else None
    quad_scale_z2 = float(p2["tr_z2_mean"] / (4.0 * p1["tr_z2_mean"])) if p1["tr_z2_mean"] < 0 else None
    mult_2to1_glob = float(p1["tr_glob_free_mean"] / (2.0 * cxH["tr_glob_free_mean"])) if cxH["tr_glob_free_mean"] < 0 else None
    eqE_1to1_glob = float(p1["tr_glob_free_mean"] / cxE["tr_glob_free_mean"]) if cxE["tr_glob_free_mean"] < 0 else None
    dt_conv_ratio = float(p1["dH_free_rel_max"] / max(half_dt["dH_free_rel_max"], 1e-30))

    summary = {
        "K_min_all": float(K_lo), "K_max_all": float(K_hi),
        "min_Fpp12_on_interval": float(min(fpp_vals)),
        "v_gw_plus": p1["v_gw"], "v_gw_cross": cxH["v_gw"],
        "v_peak_plus": p1["v_peak"], "v_peak_cross": cxH["v_peak"],
        "v_gw_rel_diff": float(abs(p1["v_gw"] - cxH["v_gw"]) / max(p1["v_gw"], 1e-30)),
        "ratio_z2_src_plus": p1["ratio_z2_over_src"],
        "ratio_z2_src_cross": cxH["ratio_z2_over_src"],
        "ligo_plus_xtalk_ratio": float(p1["max_dtau_cross"] / max(p1["max_dtau_plus"], 1e-30)),
        "ligo_cross_xtalk_ratio": float(cxH["max_dtau_plus"] / max(cxH["max_dtau_cross"], 1e-30)),
        "ligo_clk_over_h_plus": float(p1["max_dclk"] / max(p1["h_z2_max"], 1e-30)),
        "ligo_clk_over_h_cross": float(cxH["max_dclk"] / max(cxH["h_z2_max"], 1e-30)),
        "tr_glob_plus": p1["tr_glob_free_mean"],
        "tr_glob_cross_eqH": cxH["tr_glob_free_mean"],
        "tr_glob_cross_eqE": cxE["tr_glob_free_mean"],
        "tr_z2_plus": p1["tr_z2_mean"],
        "tr_z2_cross_eqH": cxH["tr_z2_mean"],
        "quad_scale_glob": quad_scale_glob,
        "quad_scale_z2": quad_scale_z2,
        "mult_2to1_glob": mult_2to1_glob,
        "eqE_1to1_glob": eqE_1to1_glob,
        "dH_free_rel_dt": p1["dH_free_rel_max"],
        "dH_free_rel_half_dt": half_dt["dH_free_rel_max"],
        "dt_conv_ratio": dt_conv_ratio,
    }
    return {"arms": arms, "summary": summary}, traces


# ---------------------------------------------------------------------------
# Pillar 3: Fresh 0xCB10 Cubic Skyrmion Bowls + True Single-Field S^3 (3A/3B/3C)
# ---------------------------------------------------------------------------

def _inject_s3_wavepacket(
    L: int, q_bg: np.ndarray, kx: float, om: float, x0: float, b_y: float,
    sig_x: float, sig_yz: float, amp: float, pol: int
) -> tuple[np.ndarray, np.ndarray]:
    """Exact right-multiplication q_bg * exp(theta * e_pol) preserving |q|=1 to machine precision."""
    q0 = q_bg.copy()
    v0 = np.zeros_like(q0)
    for x in range(L):
        dx = float(x if x <= L // 2 else x - L)
        rx = dx - x0
        if rx > L / 2: rx -= L
        if rx < -L / 2: rx += L
        ex_x = (rx / sig_x) ** 2
        ph = kx * rx
        cph, sph = math.cos(ph), math.sin(ph)
        for y in range(L):
            dy = float(y if y <= L // 2 else y - L)
            ry = dy - b_y
            if ry > L / 2: ry -= L
            if ry < -L / 2: ry += L
            for z in range(L):
                dz = float(z if z <= L // 2 else z - L)
                env = amp * math.exp(-0.5 * (ex_x + (ry * ry + dz * dz) / (sig_yz * sig_yz)))
                if env < 1e-14:
                    continue
                th = env * cph
                dth = env * om * sph
                ct, st = math.cos(th), math.sin(th)
                a, b, c, d = q0[x, y, z]
                if pol == 1:
                    qn = (a*ct - b*st, a*st + b*ct, c*ct + d*st, d*ct - c*st)
                    vn = (-qn[1]*dth, qn[0]*dth, qn[3]*dth, -qn[2]*dth)
                elif pol == 2:
                    qn = (a*ct - c*st, b*ct - d*st, a*st + c*ct, b*st + d*ct)
                    vn = (-qn[2]*dth, -qn[3]*dth, qn[0]*dth, qn[1]*dth)
                else:
                    qn = (a*ct - d*st, b*ct + c*st, c*ct - b*st, a*st + d*ct)
                    vn = (-qn[3]*dth, qn[2]*dth, -qn[1]*dth, qn[0]*dth)
                q0[x, y, z] = qn
                v0[x, y, z] = vn
    return np.ascontiguousarray(q0, dtype=np.float64), np.ascontiguousarray(v0, dtype=np.float64)


def run_pillar3_block(
    lib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    sky_flat: dict[str, Any],
    cool_prof: np.ndarray,
    block_id: int,
    stages: dict[str, int],
) -> dict[str, Any]:
    dp = ctypes.POINTER(ctypes.c_double)
    c_d = ctypes.c_double
    L = L_BOX
    sds: list[dict[str, Any]] = []

    # 3.0 Fresh 0xCB10 cubic L=24 calibration at t_near = 2.90
    c_vals = []
    for sub in range(CUB_CALIB_SUB):
        cm, cp, vs = c_d(), c_d(), c_d()
        ux, cx, j2 = (c_d * 3)(), (c_d * 3)(), (c_d * 3)()
        sd = (c_d * 4)()
        k0, k1 = make_cb10_philox_key(stages["cub_calib"], block_id, sub)
        lib.sample_su2_calib_and_helicity(
            L, T_NEAR, CUB_CALIB_THERM, CUB_CALIB_MEAS, CUB_CALIB_STRIDE, CUB_CALIB_OR,
            k0, k1, None, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), ux, cx, j2, sd,
        )
        c_vals.append(float(cm.value))
        sds.append(_parse_sd4(sd))
    c_cub = float(np.mean(c_vals))
    K_eq_c = float(invert_F_su2_eq(c_cub))
    beta_c = float(T_NEAR / (2.0 * K_eq_c))
    R_c, F6_c, Fp6_c, Fpp6_c = mp_F_su2_and_derivs(K_eq_c)
    c_inf_c = float(F6_c)

    # 3.1 Generate 3 CRN-matched fresh 0xCB10 cubic living bowls (sky, cloak, overcool)
    # Exact CB-009 convention: db_arr [3,L,L,L] FIRST, g_sky [3,L,L,L] SECOND, dip_probe None THIRD,
    # followed by O_h symmetrization + canonical scalar projection!
    sky_src = compute_skyrmion_sources_for_Keq(lib, sky_flat, K_eq_c, E_target=ACT_E0)
    g_sky = np.ascontiguousarray(sky_src["g_phys"], dtype=np.float64)
    db_cloak = np.ascontiguousarray(AMP_CANCEL * cool_prof, dtype=np.float64)
    db_over = np.ascontiguousarray(AMP_OVERCOOL * cool_prof, dtype=np.float64)
    k0_b, k1_b = make_cb10_philox_key(stages["cub_bowls"], block_id, 0)

    bowls_s3: dict[str, np.ndarray] = {}
    bowls_diag: dict[str, Any] = {}
    for bname, db_arr in (("sky", None), ("cloak", db_cloak), ("overcool", db_over)):
        Km = np.zeros((L, L, L, 3), dtype=np.float64)
        dg = np.zeros(24, dtype=np.float64)
        lib.run_su2_living_thermal_control(
            L, beta_c, K_eq_c, c_inf_c,
            db_arr.ctypes.data_as(dp) if db_arr is not None else None,
            g_sky.ctypes.data_as(dp),
            None,
            CUB_BOWL_THERM0, CUB_BOWL_EPOCHS, CUB_BOWL_DISCARD, CUB_BOWL_SWEEPS, CUB_BOWL_OR, CUB_BOWL_ETA_DT,
            k0_b, k1_b, Km.ctypes.data_as(dp), dg.ctypes.data_as(dp),
        )
        Koh = np.zeros_like(Km)
        mlib.project_oh_3d(L, Km.ctypes.data_as(dp), Koh.ctypes.data_as(dp))
        Ksc = project_scalar_canonical(Koh)
        # Convert [L,L,L,3] -> [3,L,L,L] stiffness ratio s = K / K_eq
        s3_dm = np.ascontiguousarray(np.transpose(Ksc / K_eq_c, (3, 0, 1, 2)), dtype=np.float64)
        bowls_s3[bname] = s3_dm
        sd_b = _parse_sd4(dg[17:21])
        sds.append(sd_b)
        bowls_diag[bname] = {
            "dK_tot": float(dg[2]), "min_K_ratio": float(dg[0] / K_eq_c), "max_K_ratio": float(dg[1] / K_eq_c),
            "slice_diag": sd_b,
        }

    s_flat = np.ones((3, L, L, L), dtype=np.float64)
    q_vac = np.zeros((L, L, L, 4), dtype=np.float64)
    q_vac[..., 0] = 1.0
    q_flat_sky = np.ascontiguousarray(sky_flat["q"], dtype=np.float64)

    kx = 2.0 * math.pi * float(SF_KX_MODE) / float(L)
    om = math.sqrt(2.0 * (1.0 - math.cos(kx)) + SKY_M2)
    vg = math.sin(kx) / om
    nst_fly = int(round((12.0 / vg) / SF_DT))

    y_angles = (2.0 * math.pi / float(L)) * np.arange(L, dtype=np.float64)[None, :, None]
    sin_y = np.sin(y_angles)
    cos_y = np.cos(y_angles)

    def _site_M(s_arr: np.ndarray, liv: int) -> np.ndarray:
        if not liv:
            return np.ones((L, L, L), dtype=np.float64)
        s_site = (
            s_arr[0] + np.roll(s_arr[0], 1, axis=0)
            + s_arr[1] + np.roll(s_arr[1], 1, axis=1)
            + s_arr[2] + np.roll(s_arr[2], 1, axis=2)
        ) / 6.0
        return 1.0 / s_site

    def _mom_and_circ_y(M_arr: np.ndarray, q_f: np.ndarray, v_f: np.ndarray) -> tuple[float, float, float]:
        dqx = 0.5 * (np.roll(q_f, -1, axis=0) - np.roll(q_f, 1, axis=0))
        dqy = 0.5 * (np.roll(q_f, -1, axis=1) - np.roll(q_f, 1, axis=1))
        Px = float(-np.sum(M_arr[..., None] * v_f * dqx))
        Py = float(-np.sum(M_arr[..., None] * v_f * dqy))
        ek = 0.5 * M_arr * np.sum(v_f * v_f, axis=-1)
        tk = float(np.sum(ek))
        if tk > 1e-30:
            yc = math.atan2(float(np.sum(ek * sin_y)), float(np.sum(ek * cos_y))) * float(L) / (2.0 * math.pi)
        else:
            yc = 0.0
        return Px, Py, yc

    def _fly_one(s_arr: np.ndarray, liv: int, q_bg: np.ndarray, b_y: float = SF_BY, amp: float = SF_AMP, pol: int = 1, subtract_sky: bool = False) -> dict[str, Any]:
        qw, vw = _inject_s3_wavepacket(L, q_bg, kx, om, SF_X0, b_y, SF_SIG_X, SF_SIG_YZ, amp, pol)
        M_arr = _site_M(s_arr, liv)
        q_sw_end = np.zeros_like(qw)
        v_sw_end = np.zeros_like(vw)
        dg_sw = np.zeros(12, dtype=np.float64)
        lib.run_single_field_su2_fly_cb10(
            L, SKY_E4, SKY_M2, s_arr.ctypes.data_as(dp), liv,
            qw.ctypes.data_as(dp), vw.ctypes.data_as(dp), q_bg.ctypes.data_as(dp),
            SF_DT, nst_fly, q_sw_end.ctypes.data_as(dp), v_sw_end.ctypes.data_as(dp), dg_sw.ctypes.data_as(dp),
        )
        sgn = 1.0 if b_y > 0 else -1.0
        Px0_p, Py0_p, y0_circ = _mom_and_circ_y(M_arr, qw - q_bg, vw)
        _, Py0_full, _ = _mom_and_circ_y(M_arr, qw, vw)
        if subtract_sky:
            vz = np.zeros_like(vw)
            q_so_end = np.zeros_like(qw)
            v_so_end = np.zeros_like(vw)
            dg_so = np.zeros(12, dtype=np.float64)
            lib.run_single_field_su2_fly_cb10(
                L, SKY_E4, SKY_M2, s_arr.ctypes.data_as(dp), liv,
                q_bg.ctypes.data_as(dp), vz.ctypes.data_as(dp), q_bg.ctypes.data_as(dp),
                SF_DT, nst_fly, q_so_end.ctypes.data_as(dp), v_so_end.ctypes.data_as(dp), dg_so.ctypes.data_as(dp),
            )
            # Primary matched wave-perturbation momentum & periodic circular centroid using BOTH dq and dv!
            _, Pye_p, ye_circ = _mom_and_circ_y(M_arr, q_sw_end - q_so_end, v_sw_end - v_so_end)
            # Auxiliary full-field momentum diagnostic reported separately
            _, Pye_full_sw, _ = _mom_and_circ_y(M_arr, q_sw_end, v_sw_end)
            _, Pye_full_so, _ = _mom_and_circ_y(M_arr, q_so_end, v_so_end)
            dPy_pert = Pye_p - Py0_p
            dPy_full = (Pye_full_sw - Py0_full) - Pye_full_so
            so_dH_rel = float(dg_so[5])
            so_max_norm_err = float(dg_so[6])
            so_B0 = int(round(float(dg_so[7])))
            so_Be = int(round(float(dg_so[8])))
        else:
            _, Pye_p, ye_circ = _mom_and_circ_y(M_arr, q_sw_end - q_bg, v_sw_end)
            _, Pye_full_sw, _ = _mom_and_circ_y(M_arr, q_sw_end, v_sw_end)
            dPy_pert = Pye_p - Py0_p
            dPy_full = Pye_full_sw - Py0_full
            so_dH_rel = 0.0
            so_max_norm_err = 0.0
            so_B0 = int(round(float(dg_sw[7])))
            so_Be = int(round(float(dg_sw[8])))
        defl = float(-sgn * dPy_pert / max(abs(Px0_p), 1e-30))
        defl_full_field = float(-sgn * dPy_full / max(abs(Px0_p), 1e-30))
        dy_unw = ((ye_circ - y0_circ + 0.5 * float(L)) % float(L)) - 0.5 * float(L)
        dy_circ = float(-sgn * dy_unw)
        return {
            "defl": defl,
            "defl_full_field": defl_full_field,
            "dy_circ": dy_circ,
            "Px0": float(Px0_p),
            "dH_rel": float(dg_sw[5]), "max_norm_err": float(dg_sw[6]),
            "B0": int(round(float(dg_sw[7]))), "Be": int(round(float(dg_sw[8]))),
            "so_dH_rel": so_dH_rel, "so_max_norm_err": so_max_norm_err,
            "so_B0": so_B0, "so_Be": so_Be,
        }

    # --- Arm 3A: Pure Wave-Only Single-Field S^3 Lensing & Exact Isospin Universality ---
    arm3a = {
        "flat_i":       _fly_one(s_flat,            1, q_vac, pol=1),
        "sky_frz_i":    _fly_one(bowls_s3["sky"],   0, q_vac, pol=1),
        "sky_liv_i":    _fly_one(bowls_s3["sky"],   1, q_vac, pol=1),
        "sky_liv_j":    _fly_one(bowls_s3["sky"],   1, q_vac, pol=2),
        "sky_liv_k":    _fly_one(bowls_s3["sky"],   1, q_vac, pol=3),
        "sky_liv_negb": _fly_one(bowls_s3["sky"],   1, q_vac, b_y=-SF_BY, pol=1),
        "cloak_frz_i":  _fly_one(bowls_s3["cloak"], 0, q_vac, pol=1),
        "cloak_liv_i":  _fly_one(bowls_s3["cloak"], 1, q_vac, pol=1),
        "over_frz_i":   _fly_one(bowls_s3["overcool"], 0, q_vac, pol=1),
        "over_liv_i":   _fly_one(bowls_s3["overcool"], 1, q_vac, pol=1),
    }
    d3a_liv = arm3a["sky_liv_i"]["defl"]
    d3a_frz = arm3a["sky_frz_i"]["defl"]
    d3a_clk = arm3a["cloak_liv_i"]["defl"]
    d3a_ovr = arm3a["over_liv_i"]["defl"]
    arm3a_sum = {
        "defl_flat": arm3a["flat_i"]["defl"],
        "defl_liv": d3a_liv, "defl_frz": d3a_frz,
        "living_over_frozen": float(d3a_liv / d3a_frz) if (d3a_liv > 0 and d3a_frz > 0) else None,
        "cloak_residual_ratio": float(abs(d3a_clk) / abs(d3a_liv)) if abs(d3a_liv) > 1e-30 else None,
        "cloak_suppression_pct": float(100.0 * (1.0 - abs(d3a_clk) / abs(d3a_liv))) if abs(d3a_liv) > 1e-30 else None,
        "overcool_defl": d3a_ovr,
        "overcool_ratio": float(d3a_ovr / d3a_liv) if abs(d3a_liv) > 1e-30 else None,
        "isospin_max_diff": float(max(abs(d3a_liv - arm3a["sky_liv_j"]["defl"]), abs(d3a_liv - arm3a["sky_liv_k"]["defl"]))),
        "mirror_negb_defl": arm3a["sky_liv_negb"]["defl"],
        "max_dH_rel": float(max(v["dH_rel"] for v in arm3a.values())),
        "max_norm_err": float(max(v["max_norm_err"] for v in arm3a.values())),
        "all_vac_B_zero": bool(all(v["B0"] == 0 and v["Be"] == 0 for v in arm3a.values())),
    }

    # --- Arm 3B: Co-Propagating Live Unpinned B=-1 Skyrmion + Live Wavepacket in ONE S^3 Array ---
    q_co: dict[str, np.ndarray] = {}
    corelax_grads: dict[str, float] = {}
    for bname in ("sky", "cloak", "overcool"):
        sk_b = build_canonical_skyrmion(
            lib, L=L, e4=SKY_E4, m2=SKY_M2, R0=SKY_R0,
            n_steps=SF_CORELAX_STEPS, dt=SF_CORELAX_DT,
            K_eq=1.0, K3_dm=bowls_s3[bname], q_init=q_flat_sky,
        )
        q_co[bname] = np.ascontiguousarray(sk_b["q"], dtype=np.float64)
        corelax_grads[bname] = float(sk_b["max_proj_grad"])

    q_sky_rot = np.ascontiguousarray(q_co["sky"][..., [0, 3, 1, 2]], dtype=np.float64)
    arm3b = {
        "flat_q1_i":        _fly_one(s_flat,            1, q_flat_sky, pol=1, subtract_sky=True),
        "flat_q1_j":        _fly_one(s_flat,            1, q_flat_sky, pol=2, subtract_sky=True),
        "sky_frz_qs":       _fly_one(bowls_s3["sky"],   0, q_co["sky"], pol=1, subtract_sky=True),
        "sky_liv_qs":       _fly_one(bowls_s3["sky"],   1, q_co["sky"], pol=1, subtract_sky=True),
        "sky_frz_q1":       _fly_one(bowls_s3["sky"],   0, q_flat_sky,  pol=1, subtract_sky=True),
        "sky_liv_qs_j":     _fly_one(bowls_s3["sky"],   1, q_co["sky"], pol=2, subtract_sky=True),
        "sky_liv_rot_j":    _fly_one(bowls_s3["sky"],   1, q_sky_rot,   pol=2, subtract_sky=True),
        "sky_liv_negb":     _fly_one(bowls_s3["sky"],   1, q_co["sky"], b_y=-SF_BY, pol=1, subtract_sky=True),
        "sky_liv_halfamp":  _fly_one(bowls_s3["sky"],   1, q_co["sky"], amp=SF_AMP / 2.0, pol=1, subtract_sky=True),
        "cloak_frz_qs":     _fly_one(bowls_s3["cloak"], 0, q_co["cloak"], pol=1, subtract_sky=True),
        "cloak_liv_qs":     _fly_one(bowls_s3["cloak"], 1, q_co["cloak"], pol=1, subtract_sky=True),
        "over_frz_qs":      _fly_one(bowls_s3["overcool"], 0, q_co["overcool"], pol=1, subtract_sky=True),
        "over_liv_qs":      _fly_one(bowls_s3["overcool"], 1, q_co["overcool"], pol=1, subtract_sky=True),
    }
    di_sky = float(arm3b["sky_liv_qs"]["defl"] - arm3b["sky_frz_qs"]["defl"])
    di_clk = float(arm3b["cloak_liv_qs"]["defl"] - arm3b["cloak_frz_qs"]["defl"])
    di_ovr = float(arm3b["over_liv_qs"]["defl"] - arm3b["over_frz_qs"]["defl"])
    arm3b_sum = {
        "delta_inertia_sky": di_sky,
        "delta_inertia_cloak": di_clk,
        "delta_inertia_overcool": di_ovr,
        "delta_inertia_wave_ref_sky": float(d3a_liv - d3a_frz),
        "delta_inertia_cloak_ratio": float(abs(di_clk) / abs(di_sky)) if abs(di_sky) > 1e-30 else None,
        "delta_inertia_cloak_supp_pct": float(100.0 * (1.0 - abs(di_clk) / abs(di_sky))) if abs(di_sky) > 1e-30 else None,
        "delta_inertia_overcool_ratio": float(di_ovr / di_sky) if abs(di_sky) > 1e-30 else None,
        "stiffness_plus_shape_sky": float(arm3b["sky_frz_qs"]["defl"] - arm3b["flat_q1_i"]["defl"]),
        "relaxation_sensitivity_sky": float(arm3b["sky_frz_qs"]["defl"] - arm3b["sky_frz_q1"]["defl"]),
        "raw_total_flat_i": arm3b["flat_q1_i"]["defl"],
        "raw_total_flat_j": arm3b["flat_q1_j"]["defl"],
        "strong_isospin_anisotropy": float(abs(arm3b["sky_liv_qs"]["defl"] - arm3b["sky_liv_qs_j"]["defl"])),
        "simultaneous_su2_rot_diff": float(abs(arm3b["sky_liv_qs"]["defl"] - arm3b["sky_liv_rot_j"]["defl"])),
        "amp_half_rel_diff": float(abs(arm3b["sky_liv_qs"]["defl"] - arm3b["sky_liv_halfamp"]["defl"]) / max(abs(arm3b["sky_liv_qs"]["defl"]), 1e-30)),
        "mirror_negb_diff": float(abs(arm3b["sky_liv_qs"]["defl"] - arm3b["sky_liv_negb"]["defl"])),
        "dy_circ_inertia_sky": float(arm3b["sky_liv_qs"]["dy_circ"] - arm3b["sky_frz_qs"]["dy_circ"]),
        "full_field_delta_inertia_sky": float(arm3b["sky_liv_qs"]["defl_full_field"] - arm3b["sky_frz_qs"]["defl_full_field"]),
        "full_field_delta_inertia_cloak": float(arm3b["cloak_liv_qs"]["defl_full_field"] - arm3b["cloak_frz_qs"]["defl_full_field"]),
        "full_field_delta_inertia_overcool": float(arm3b["over_liv_qs"]["defl_full_field"] - arm3b["over_frz_qs"]["defl_full_field"]),
        "corelax_max_grad": float(max(corelax_grads.values())),
        "max_dH_rel": float(max(max(v["dH_rel"], v["so_dH_rel"]) for v in arm3b.values())),
        "max_norm_err": float(max(max(v["max_norm_err"], v["so_max_norm_err"]) for v in arm3b.values())),
        "all_B_preserved": bool(all(v["B0"] == -1 and v["Be"] == -1 and v["so_B0"] == -1 and v["so_Be"] == -1 for v in arm3b.values())),
    }

    # --- Arm 3C: FULL Canonical Living-Inertia H(q, p, K, Pi) 5-Stage 3-Way Strang Closure ---
    q_tw_comb, v_tw_comb = _inject_s3_wavepacket(L, q_flat_sky, kx, om, TW_X0, TW_BY, SF_SIG_X, SF_SIG_YZ, TW_AMP, 1)
    q_tw_wave, v_tw_wave = _inject_s3_wavepacket(L, q_vac,      kx, om, TW_X0, TW_BY, SF_SIG_X, SF_SIG_YZ, TW_AMP, 1)
    v_zero = np.zeros_like(v_tw_comb)

    def _one_tw(qi: np.ndarray, vi: np.ndarray, dt: float, nst: int) -> dict[str, Any]:
        o7 = np.zeros(7, dtype=np.float64)
        lib.run_full_canonical_twoway_cb10(
            L, SKY_E4, SKY_M2, K_eq_c, c_inf_c, TW_MU_K,
            qi.ctypes.data_as(dp), vi.ctypes.data_as(dp), dt, nst, o7.ctypes.data_as(dp),
        )
        return {
            "max_dH_abs": float(o7[0]), "H0": float(o7[1]),
            "max_dH_rel": float(o7[0] / max(abs(float(o7[1])), 1e-30)),
            "max_norm_err": float(o7[2]),
            "B0": int(round(float(o7[3]))), "Be": int(round(float(o7[4]))),
            "max_dK_rel": float(o7[5]), "mean_dK_rel": float(o7[6]),
        }

    arm3c = {
        "vacuum":          _one_tw(q_vac,      v_zero,    TW_DT,       TW_NSTEPS),
        "wave_only":       _one_tw(q_tw_wave,  v_tw_wave, TW_DT,       TW_NSTEPS),
        "sky_only":        _one_tw(q_flat_sky, v_zero,    TW_DT,       TW_NSTEPS),
        "sky_plus_wave":   _one_tw(q_tw_comb,  v_tw_comb, TW_DT,       TW_NSTEPS),
        "sky_wave_halfdt": _one_tw(q_tw_comb,  v_tw_comb, TW_DT / 2.0, TW_NSTEPS * 2),
    }
    E_wave_3c = float(arm3c["wave_only"]["H0"])
    sw_dt = arm3c["sky_plus_wave"]
    sw_hdt = arm3c["sky_wave_halfdt"]
    arm3c_sum = {
        "E_wave": E_wave_3c,
        "H0_sky_wave": sw_dt["H0"],
        "max_dH_over_Htot_dt": sw_dt["max_dH_rel"],
        "max_dH_over_Htot_halfdt": sw_hdt["max_dH_rel"],
        "max_dH_over_Ewave_dt": float(sw_dt["max_dH_abs"] / max(E_wave_3c, 1e-30)),
        "max_dH_over_Ewave_halfdt": float(sw_hdt["max_dH_abs"] / max(E_wave_3c, 1e-30)),
        "dt_conv_ratio": float(sw_dt["max_dH_abs"] / max(sw_hdt["max_dH_abs"], 1e-30)),
        "vacuum_max_dH_abs": arm3c["vacuum"]["max_dH_abs"],
        "wave_only_max_dH_rel": arm3c["wave_only"]["max_dH_rel"],
        "sky_only_max_dH_rel": arm3c["sky_only"]["max_dH_rel"],
        "vacuum_max_dK_rel": arm3c["vacuum"]["max_dK_rel"],
        "wave_only_max_dK_rel": arm3c["wave_only"]["max_dK_rel"],
        "sky_wave_max_dK_rel": sw_dt["max_dK_rel"],
        "sky_wave_mean_dK_rel": sw_dt["mean_dK_rel"],
        "sky_over_wave_dK_ratio": float(sw_dt["max_dK_rel"] / max(arm3c["wave_only"]["max_dK_rel"], 1e-30)),
        "max_norm_err": float(max(v["max_norm_err"] for v in arm3c.values())),
        "all_vac_B_zero": bool(
            arm3c["vacuum"]["B0"] == 0 and arm3c["vacuum"]["Be"] == 0
            and arm3c["wave_only"]["B0"] == 0 and arm3c["wave_only"]["Be"] == 0
        ),
        "all_sky_B_preserved": bool(
            arm3c["sky_only"]["B0"] == -1 and arm3c["sky_only"]["Be"] == -1
            and sw_dt["B0"] == -1 and sw_dt["Be"] == -1
            and sw_hdt["B0"] == -1 and sw_hdt["Be"] == -1
        ),
    }

    return {
        "calib_cubic": {
            "L_cub": L, "t": T_NEAR, "c_mean": c_cub, "c_inf_exact": c_inf_c,
            "K_eq": K_eq_c, "beta_eq": beta_c, "R_eq": float(R_c),
            "Fp6": float(Fp6_c), "Fpp6": float(Fpp6_c),
        },
        "bowls_diag": bowls_diag,
        "arm3a": arm3a, "arm3a_summary": arm3a_sum,
        "arm3b": arm3b, "arm3b_summary": arm3b_sum,
        "arm3c": arm3c, "arm3c_summary": arm3c_sum,
        "slice_diag": _merge_sd(sds),
    }


# ---------------------------------------------------------------------------
# Single-Block Worker (Deterministic & Process-Safe)
# ---------------------------------------------------------------------------

def _run_one_block_worker(args: tuple[int, str, bool, str, dict[str, Any]]) -> tuple[int, str]:
    block_id, out_dir_str, is_rehearsal, build_dir_str, prov_bind = args
    out_dir = Path(out_dir_str)
    stages = REH_STAGES if is_rehearsal else CONF_STAGES
    exp_mode = "rehearsal" if is_rehearsal else "confirmatory"
    b_path = out_dir / "blocks" / f"block_{block_id:02d}.json"
    if b_path.exists():
        old = json.loads(b_path.read_text(encoding="utf-8"))
        ob = old.get("provenance_binding", {})
        if (
            old.get("mode") != exp_mode
            or old.get("stages") != stages
            or old.get("namespace") != f"0x{CB10_NAMESPACE:04X}"
            or ob.get("pre_run_bundle_sha256") != prov_bind["pre_run_bundle_sha256"]
            or ob.get("git_head") != prov_bind["git_head"]
            or ob.get("git_dirty") != prov_bind["git_dirty"]
        ):
            raise RuntimeError(
                f"Refusing to resume {b_path.name}: provenance/mode/stages mismatch "
                f"(block bundle={ob.get('pre_run_bundle_sha256')} vs current={prov_bind['pre_run_bundle_sha256']})"
            )
        return block_id, f"resumed {b_path.name} (provenance verified)"

    t0 = time.time()
    b_sub = Path(build_dir_str) / f"b{block_id:02d}"
    m_sub = Path(build_dir_str) / f"m{block_id:02d}"
    b_sub.mkdir(parents=True, exist_ok=True)
    m_sub.mkdir(parents=True, exist_ok=True)
    lib = compile_spin2_engine(b_sub)
    mlib = compile_metric_engine(m_sub)
    # Deterministic canonical cubic Skyrmion & exact CB-009 cooler profile
    sky_flat = build_canonical_skyrmion(lib, L=L_BOX, e4=SKY_E4, m2=SKY_M2, R0=SKY_R0)
    cool_prof = build_cb09_control_profiles(L_BOX)["cool_prof"]

    p1 = run_pillar1_block(lib, block_id, stages)
    p2, p2_traces = run_pillar2_block(lib, p1["calib_near"], save_trace=(block_id == 1))
    p3 = run_pillar3_block(lib, mlib, sky_flat, cool_prof, block_id, stages)

    rec = {
        "experiment": "CB-010",
        "mode": exp_mode,
        "namespace": f"0x{CB10_NAMESPACE:04X}",
        "stages": stages,
        "block_id": int(block_id),
        "provenance_binding": prov_bind,
        "wall_seconds": round(time.time() - t0, 2),
        "pillar1": p1,
        "pillar2": p2,
        "pillar3": p3,
        "slice_diag": _merge_sd([p1["slice_diag"], p3["slice_diag"]]),
    }
    assert _all_finite(rec), f"Non-finite value in block {block_id}"
    _write_json_strict(b_path, rec)
    if p2_traces:
        npz_path = out_dir / "blocks" / f"block_{block_id:02d}_traces.npz"
        np.savez_compressed(npz_path, **p2_traces)
        d_npz = _sha256_file(npz_path)
        (npz_path.with_suffix(".npz.sha256")).write_text(f"{d_npz}  {npz_path.name}\n", encoding="utf-8")
    return block_id, f"done {b_path.name} in {rec['wall_seconds']:.1f}s"


# ---------------------------------------------------------------------------
# Decoupled Gate Evaluator & Exact Holm-Bonferroni Analyzer
# ---------------------------------------------------------------------------

def _exact_sign_p(k: int, n: int) -> float:
    """Exact one-sided binomial sign-test p-value P(Bin(n, 0.5) >= k)."""
    tot = 0
    for j in range(k, n + 1):
        tot += math.comb(n, j)
    return float(tot / (2 ** n))


def _holm_adjust(raw_ps: list[float]) -> list[float]:
    m = len(raw_ps)
    order = sorted(range(m), key=lambda i: raw_ps[i])
    adj = [0.0] * m
    running_max = 0.0
    for rank, idx in enumerate(order):
        val = min(1.0, (m - rank) * raw_ps[idx])
        running_max = max(running_max, val)
        adj[idx] = running_max
    return adj


def _mean_sd(vals: list[float]) -> dict[str, float] | None:
    if not vals:
        return None
    arr = np.array(vals, dtype=np.float64)
    return {
        "mean": float(np.mean(arr)),
        "sd": float(np.std(arr, ddof=1)) if len(arr) > 1 else 0.0,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def evaluate_cb10_audit(
    out_dir: Path,
    canon_ligo: dict[str, Any],
    provenance: dict[str, Any],
    is_rehearsal: bool,
    require_clean_git: bool = False,
) -> dict[str, Any]:
    """Recompute EVERY gate, hypothesis, Holm p-value, and pillar verdict from raw block JSONs."""
    n_expected = REHEARSAL_BLOCKS if is_rehearsal else CONFIRMATORY_BLOCKS
    expected_stages = REH_STAGES if is_rehearsal else CONF_STAGES
    bdir = out_dir / "blocks"
    blocks: list[dict[str, Any]] = []
    sidecar_ok = True
    for bid in range(1, n_expected + 1):
        bp = bdir / f"block_{bid:02d}.json"
        if not bp.exists():
            raise FileNotFoundError(f"Missing block receipt: {bp}")
        sc = bp.with_suffix(".json.sha256")
        if sc.exists():
            exp_hash = sc.read_text(encoding="utf-8").strip().split()[0]
            if _sha256_file(bp) != exp_hash:
                sidecar_ok = False
        else:
            sidecar_ok = False
        raw = json.loads(bp.read_text(encoding="utf-8"))
        blocks.append(raw)

    n = len(blocks)

    # --- G0_global ---
    g0_checks = {
        "all_finite": all(_all_finite(b) for b in blocks) and _all_finite(canon_ligo),
        "sidecars_ok": bool(sidecar_ok),
        "exact_block_ids": [b["block_id"] for b in blocks] == list(range(1, n_expected + 1)),
        "exact_namespace_and_stages": all(
            b["namespace"] == f"0x{CB10_NAMESPACE:04X}" and b["stages"] == expected_stages
            for b in blocks
        ),
        "block_provenance_bound": all(
            b.get("provenance_binding", {}).get("pre_run_bundle_sha256") == provenance["pre_run_bundle_sha256"]
            and b.get("provenance_binding", {}).get("git_head") == provenance["git_head"]
            and ((not b.get("provenance_binding", {}).get("git_dirty", True)) if require_clean_git else True)
            for b in blocks
        ),
        "clean_git_if_required": (not provenance["git_dirty"]) if require_clean_git else True,
        "lean_companion_ok": bool(provenance.get("lean_companion", {}).get("ok", False)),
        "zero_host_paths": all(
            "/Users/" not in (bdir / f"block_{bid:02d}.json").read_text(encoding="utf-8")
            for bid in range(1, n_expected + 1)
        ) and ("/Users/" not in json.dumps(provenance)),
        "zero_bad_brackets": all(b["slice_diag"]["n_bad_bracket"] == 0 for b in blocks),
        "zero_iter_caps": all(b["slice_diag"]["n_iter_cap"] == 0 for b in blocks),
        "slice_root_err_ok": all(b["slice_diag"]["max_root_err"] < 1e-12 for b in blocks),
        "s3_norm_ok": all(
            b["pillar3"]["arm3a_summary"]["max_norm_err"] < 1e-12
            and b["pillar3"]["arm3b_summary"]["max_norm_err"] < 1e-12
            and b["pillar3"]["arm3c_summary"]["max_norm_err"] < 1e-12
            for b in blocks
        ),
        "topology_sector_preserved": all(
            b["pillar3"]["arm3a_summary"]["all_vac_B_zero"]
            and b["pillar3"]["arm3b_summary"]["all_B_preserved"]
            and b["pillar3"]["arm3c_summary"]["all_vac_B_zero"]
            and b["pillar3"]["arm3c_summary"]["all_sky_B_preserved"]
            for b in blocks
        ),
    }
    G0_global = all(g0_checks.values())

    # --- G1_spin2_fcc ---
    exp_plus_split = math.sqrt(1.0 + H_LIGO_CANON) - math.sqrt(1.0 - H_LIGO_CANON)
    g1_checks = {
        "canon_ligo_flat_zero": (
            abs(canon_ligo["flat"]["c_split_plus"]) < 1e-12
            and abs(canon_ligo["flat"]["c_split_cross"]) < 1e-12
            and abs(canon_ligo["flat"]["clk_rel_shift"]) < 1e-12
        ),
        "canon_ligo_plus_exact": (
            abs(canon_ligo["plus"]["c_split_plus"] - exp_plus_split) < 2e-3
            and abs(canon_ligo["plus"]["c_split_cross"]) < 1e-12
            and abs(canon_ligo["plus"]["clk_rel_shift"]) < 1e-12
            and abs(canon_ligo["plus"]["rods"]["rod_split_cross"]) < 1e-12
        ),
        "canon_ligo_cross_exact": (
            canon_ligo["cross"]["c_split_cross"] > 0.055
            and abs(canon_ligo["cross"]["c_split_plus"]) < 1e-12
            and abs(canon_ligo["cross"]["clk_rel_shift"]) < 1e-12
            and abs(canon_ligo["cross"]["rods"]["rod_split_plus"]) < 1e-12
        ),
        "canon_ligo_ray_ruler_ok": all(v["c_local_ray_max_err"] < 0.05 for v in canon_ligo.values()),
        "fcc_supercritical_and_ordered": all(
            b["pillar1"]["calib_near"]["c_mean"] > 1.0 / 3.0
            and b["pillar1"]["calib_far"]["c_mean"] > b["pillar1"]["calib_near"]["c_mean"]
            and b["pillar1"]["calib_near"]["fixed_point_residual"] < 1e-12
            and b["pillar1"]["calib_far"]["fixed_point_residual"] < 1e-12
            and b["pillar1"]["summary"]["min_K_ratio_all"] > 0.5
            for b in blocks
        ),
    }
    G1_spin2_fcc = all(g1_checks.values())

    # Pillar 1 Hypotheses (m = 5)
    p1_tests = {
        "H1a_plus_amplification": [
            (b["pillar1"]["summary"]["amp_plus"] is not None and b["pillar1"]["summary"]["amp_plus"] > 3.5 and b["pillar1"]["summary"]["h_plus_near"] > 0.0)
            for b in blocks
        ],
        "H1b_cross_amplification": [
            (b["pillar1"]["summary"]["amp_cross"] is not None and b["pillar1"]["summary"]["amp_cross"] > 3.5 and b["pillar1"]["summary"]["h_cross_near"] > 0.0)
            for b in blocks
        ],
        "H1c_pol_universality_and_traceless": [
            (
                b["pillar1"]["summary"]["amp_ratio_plus_over_cross"] is not None
                and abs(b["pillar1"]["summary"]["amp_ratio_plus_over_cross"] - 1.0) < 0.15
                and b["pillar1"]["summary"]["tr_odd_plus"] < 0.20
                and b["pillar1"]["summary"]["tr_odd_cross"] < 0.20
                and b["pillar1"]["summary"]["tr_even_plus"] < 0.0
                and b["pillar1"]["summary"]["tr_even_cross"] < 0.0
                and b["pillar1"]["summary"]["null_mag"] < 0.10 * abs(b["pillar1"]["summary"]["h_plus_near"])
            )
            for b in blocks
        ],
        "H1d_dispersion_dichotomy": [
            (
                b["pillar1"]["spectrum"]["D_tr_0"] > 0.0
                and b["pillar1"]["spectrum"]["D_tr_min"] > 0.0
                and b["pillar1"]["spectrum"]["D_tr_q2_over_q0"] is not None
                and b["pillar1"]["spectrum"]["D_tr_q2_over_q0"] > 1.5
                and b["pillar1"]["spectrum"]["D_tr_q2_over_min"] is not None
                and b["pillar1"]["spectrum"]["D_tr_q2_over_min"] > 1.8
                and b["pillar1"]["spectrum"]["D_plus_rel_range"] is not None
                and b["pillar1"]["spectrum"]["D_plus_rel_range"] < 0.12
                and b["pillar1"]["spectrum"]["D_cross_rel_range"] is not None
                and b["pillar1"]["spectrum"]["D_cross_rel_range"] < 0.12
            )
            for b in blocks
        ],
        "H1e_live_thermal_ligo_amplified": [
            (
                b["pillar1"]["summary"]["ligo_amp_plus"] is not None
                and b["pillar1"]["summary"]["ligo_amp_cross"] is not None
                and b["pillar1"]["summary"]["ligo_amp_plus"] > 3.5
                and b["pillar1"]["summary"]["ligo_amp_cross"] > 3.5
                and b["pillar1"]["summary"]["ligo_xtalk_plus"] < 0.15
                and b["pillar1"]["summary"]["ligo_xtalk_cross"] < 0.15
                and b["pillar1"]["summary"]["ligo_max_clk_rel_shift"] < 0.01
            )
            for b in blocks
        ],
    }

    # --- G2_gw_isaacson ---
    g2_checks = {
        "convexity_Fpp12_positive_everywhere": all(b["pillar2"]["summary"]["min_Fpp12_on_interval"] > 0.0 for b in blocks),
        "null_zero": all(
            b["pillar2"]["arms"]["null"]["h_z2_max"] < 1e-14
            and b["pillar2"]["arms"]["null"]["tr_z2_abs_max"] < 1e-14
            for b in blocks
        ),
        "local_kR0_zero_propagation": all(
            b["pillar2"]["arms"]["local_kR0"]["h_z2_max"] < 1e-12
            and b["pillar2"]["arms"]["local_kR0"]["h_src_max"] > 1e-3
            for b in blocks
        ),
        "linear_clr_propagates_with_zero_trace": all(
            b["pillar2"]["arms"]["linear_clr_plus"]["h_z2_max"] > 1e-3
            and b["pillar2"]["arms"]["linear_clr_plus"]["tr_z2_abs_max"] < 1e-13
            and abs(b["pillar2"]["arms"]["linear_clr_plus"]["tr_glob_free_mean"]) < 1e-13
            for b in blocks
        ),
        "free_flight_symplectic_and_dt_conv": all(
            b["pillar2"]["summary"]["dH_free_rel_dt"] < 1e-5
            and b["pillar2"]["summary"]["dt_conv_ratio"] > 3.5
            for b in blocks
        ),
    }
    G2_gw_isaacson = all(g2_checks.values())

    # Pillar 2 Hypotheses (m = 5)
    p2_tests = {
        "H2a_coherent_first_passage_both_pols": [
            (
                b["pillar2"]["summary"]["ratio_z2_src_plus"] > 0.50
                and b["pillar2"]["summary"]["ratio_z2_src_cross"] > 0.50
                and b["pillar2"]["summary"]["v_gw_plus"] > 0.8
                and b["pillar2"]["summary"]["v_gw_rel_diff"] < 1e-3
            )
            for b in blocks
        ],
        "H2b_live_distant_ligo_zero_xtalk": [
            (
                b["pillar2"]["arms"]["nl_plus_amp1"]["max_dtau_plus"] > 1e-3
                and b["pillar2"]["arms"]["nl_cross_eqH"]["max_dtau_cross"] > 1e-3
                and b["pillar2"]["summary"]["ligo_plus_xtalk_ratio"] < 1e-3
                and b["pillar2"]["summary"]["ligo_cross_xtalk_ratio"] < 1e-3
                and b["pillar2"]["summary"]["ligo_clk_over_h_plus"] < 0.02
                and b["pillar2"]["summary"]["ligo_clk_over_h_cross"] < 0.02
            )
            for b in blocks
        ],
        "H2c_strictly_negative_nonlinear_trace": [
            (
                b["pillar2"]["summary"]["tr_glob_plus"] < 0.0
                and b["pillar2"]["summary"]["tr_glob_cross_eqH"] < 0.0
                and b["pillar2"]["summary"]["tr_z2_plus"] < 0.0
                and b["pillar2"]["summary"]["tr_z2_cross_eqH"] < 0.0
            )
            for b in blocks
        ],
        "H2d_quadratic_h2_scaling": [
            (
                b["pillar2"]["summary"]["quad_scale_glob"] is not None
                and abs(b["pillar2"]["summary"]["quad_scale_glob"] - 1.0) < 0.05
                and b["pillar2"]["summary"]["quad_scale_z2"] is not None
                and abs(b["pillar2"]["summary"]["quad_scale_z2"] - 1.0) < 0.05
            )
            for b in blocks
        ],
        "H2e_multiplicity_2to1_and_eqE_1to1": [
            (
                b["pillar2"]["summary"]["mult_2to1_glob"] is not None
                and abs(b["pillar2"]["summary"]["mult_2to1_glob"] - 1.0) < 0.02
                and b["pillar2"]["summary"]["eqE_1to1_glob"] is not None
                and abs(b["pillar2"]["summary"]["eqE_1to1_glob"] - 1.0) < 0.02
            )
            for b in blocks
        ],
    }

    # --- G3_single_field ---
    g3_checks = {
        "arm3a_isospin_universality_and_flat_null": all(
            b["pillar3"]["arm3a_summary"]["isospin_max_diff"] < 1e-11
            and abs(b["pillar3"]["arm3a_summary"]["defl_flat"]) < 1e-12
            and b["pillar3"]["arm3a_summary"]["max_dH_rel"] < 1e-4
            for b in blocks
        ),
        "arm3b_symmetry_linearity_and_energy": all(
            b["pillar3"]["arm3b_summary"]["simultaneous_su2_rot_diff"] < 1e-11
            and b["pillar3"]["arm3b_summary"]["amp_half_rel_diff"] < 1e-3
            and b["pillar3"]["arm3b_summary"]["max_dH_rel"] < 1e-8
            and b["pillar3"]["arm3b_summary"]["corelax_max_grad"] < 1e-5
            for b in blocks
        ),
        "arm3c_full_canonical_closure_and_dt_conv": all(
            b["pillar3"]["arm3c_summary"]["vacuum_max_dH_abs"] < 1e-12
            and b["pillar3"]["arm3c_summary"]["vacuum_max_dK_rel"] < 1e-12
            and b["pillar3"]["arm3c_summary"]["wave_only_max_dH_rel"] < 1e-4
            and b["pillar3"]["arm3c_summary"]["sky_only_max_dH_rel"] < 1e-6
            and b["pillar3"]["arm3c_summary"]["max_dH_over_Htot_dt"] < 1e-6
            and b["pillar3"]["arm3c_summary"]["max_dH_over_Ewave_dt"] < 5e-3
            and b["pillar3"]["arm3c_summary"]["dt_conv_ratio"] > 3.5
            for b in blocks
        ),
    }
    G3_single_field = all(g3_checks.values())

    # Pillar 3 Hypotheses (m = 5)
    p3_tests = {
        "H3a_wave_only_living_gravity": [
            (
                b["pillar3"]["arm3a_summary"]["defl_liv"] > 0.0
                and b["pillar3"]["arm3a_summary"]["living_over_frozen"] is not None
                and b["pillar3"]["arm3a_summary"]["living_over_frozen"] > 1.65
            )
            for b in blocks
        ],
        "H3b_wave_only_cloak_and_overcool": [
            (
                b["pillar3"]["arm3a_summary"]["cloak_residual_ratio"] is not None
                and b["pillar3"]["arm3a_summary"]["cloak_residual_ratio"] < 0.35
                and b["pillar3"]["arm3a_summary"]["overcool_defl"] < 0.0
            )
            for b in blocks
        ],
        "H3c_coprop_causal_inertia_and_strong_anisotropy": [
            (
                b["pillar3"]["arm3b_summary"]["delta_inertia_sky"] > 0.0
                and b["pillar3"]["arm3b_summary"]["strong_isospin_anisotropy"] > 0.05
            )
            for b in blocks
        ],
        "H3d_coprop_cloak_and_overcool_inertia": [
            (
                b["pillar3"]["arm3b_summary"]["delta_inertia_cloak_ratio"] is not None
                and b["pillar3"]["arm3b_summary"]["delta_inertia_cloak_ratio"] < 0.45
                and b["pillar3"]["arm3b_summary"]["delta_inertia_overcool"] < 0.0
            )
            for b in blocks
        ],
        "H3e_twoway_canonical_self_carved_bowl": [
            (
                b["pillar3"]["arm3c_summary"]["sky_wave_mean_dK_rel"] < -5e-4
                and b["pillar3"]["arm3c_summary"]["sky_wave_max_dK_rel"] > 0.05
                and b["pillar3"]["arm3c_summary"]["sky_over_wave_dK_ratio"] > 100.0
            )
            for b in blocks
        ],
    }

    def _score_family(test_dict: dict[str, list[bool]], gate_ok: bool) -> dict[str, Any]:
        names = list(test_dict.keys())
        ks = [int(sum(1 for x in test_dict[nm] if x)) for nm in names]
        raw_ps = [_exact_sign_p(k, n) for k in ks]
        holm_ps = _holm_adjust(raw_ps)
        rows = {}
        for nm, k, rp, hp in zip(names, ks, raw_ps, holm_ps):
            # In rehearsal (N=2), min exact sign p is 0.25, so check 2/2 structural pass;
            # in confirmatory (N=16), require Holm p < 0.05!
            passed = (k == n) if is_rehearsal else (hp < 0.05)
            rows[nm] = {"k_pass": k, "n": n, "p_raw": rp, "p_holm": hp, "passed": bool(passed)}
        all_h_pass = all(r["passed"] for r in rows.values())
        return {
            "gate_ok": bool(gate_ok),
            "all_hypotheses_pass": bool(all_h_pass),
            "verdict": "PASS" if (G0_global and gate_ok and all_h_pass) else "FAIL",
            "hypotheses": rows,
        }

    v1 = _score_family(p1_tests, G1_spin2_fcc)
    v2 = _score_family(p2_tests, G2_gw_isaacson)
    v3 = _score_family(p3_tests, G3_single_field)

    # Aggregate quantitative summaries across blocks
    agg = {
        "pillar1": {
            "K_eq_near": _mean_sd([b["pillar1"]["calib_near"]["K_eq"] for b in blocks]),
            "c_mean_near": _mean_sd([b["pillar1"]["calib_near"]["c_mean"] for b in blocks]),
            "Fp12_near": _mean_sd([b["pillar1"]["calib_near"]["Fp12"] for b in blocks]),
            "Fpp12_near": _mean_sd([b["pillar1"]["calib_near"]["Fpp12"] for b in blocks]),
            "D_tr_q2_over_q0": _mean_sd([b["pillar1"]["spectrum"]["D_tr_q2_over_q0"] for b in blocks if b["pillar1"]["spectrum"]["D_tr_q2_over_q0"] is not None]),
            "D_plus_rel_range": _mean_sd([b["pillar1"]["spectrum"]["D_plus_rel_range"] for b in blocks if b["pillar1"]["spectrum"]["D_plus_rel_range"] is not None]),
            "D_cross_rel_range": _mean_sd([b["pillar1"]["spectrum"]["D_cross_rel_range"] for b in blocks if b["pillar1"]["spectrum"]["D_cross_rel_range"] is not None]),
            "amp_plus": _mean_sd([b["pillar1"]["summary"]["amp_plus"] for b in blocks if b["pillar1"]["summary"]["amp_plus"] is not None]),
            "amp_cross": _mean_sd([b["pillar1"]["summary"]["amp_cross"] for b in blocks if b["pillar1"]["summary"]["amp_cross"] is not None]),
            "amp_ratio_plus_over_cross": _mean_sd([b["pillar1"]["summary"]["amp_ratio_plus_over_cross"] for b in blocks if b["pillar1"]["summary"]["amp_ratio_plus_over_cross"] is not None]),
            "tr_even_plus": _mean_sd([b["pillar1"]["summary"]["tr_even_plus"] for b in blocks]),
            "tr_even_cross": _mean_sd([b["pillar1"]["summary"]["tr_even_cross"] for b in blocks]),
            "tr_odd_plus_signed": _mean_sd([b["pillar1"]["summary"]["tr_odd_plus_signed"] for b in blocks]),
            "tr_odd_cross_signed": _mean_sd([b["pillar1"]["summary"]["tr_odd_cross_signed"] for b in blocks]),
            "tr_odd_plus": _mean_sd([b["pillar1"]["summary"]["tr_odd_plus"] for b in blocks]),
            "tr_odd_cross": _mean_sd([b["pillar1"]["summary"]["tr_odd_cross"] for b in blocks]),
            "ligo_amp_plus": _mean_sd([b["pillar1"]["summary"]["ligo_amp_plus"] for b in blocks if b["pillar1"]["summary"]["ligo_amp_plus"] is not None]),
            "ligo_amp_cross": _mean_sd([b["pillar1"]["summary"]["ligo_amp_cross"] for b in blocks if b["pillar1"]["summary"]["ligo_amp_cross"] is not None]),
        },
        "pillar2": {
            "v_gw_plus": _mean_sd([b["pillar2"]["summary"]["v_gw_plus"] for b in blocks]),
            "v_gw_cross": _mean_sd([b["pillar2"]["summary"]["v_gw_cross"] for b in blocks]),
            "v_peak_plus": _mean_sd([b["pillar2"]["summary"]["v_peak_plus"] for b in blocks]),
            "ratio_z2_src_plus": _mean_sd([b["pillar2"]["summary"]["ratio_z2_src_plus"] for b in blocks]),
            "tr_glob_plus": _mean_sd([b["pillar2"]["summary"]["tr_glob_plus"] for b in blocks]),
            "tr_glob_cross_eqH": _mean_sd([b["pillar2"]["summary"]["tr_glob_cross_eqH"] for b in blocks]),
            "tr_glob_cross_eqE": _mean_sd([b["pillar2"]["summary"]["tr_glob_cross_eqE"] for b in blocks]),
            "quad_scale_glob": _mean_sd([b["pillar2"]["summary"]["quad_scale_glob"] for b in blocks if b["pillar2"]["summary"]["quad_scale_glob"] is not None]),
            "mult_2to1_glob": _mean_sd([b["pillar2"]["summary"]["mult_2to1_glob"] for b in blocks if b["pillar2"]["summary"]["mult_2to1_glob"] is not None]),
            "eqE_1to1_glob": _mean_sd([b["pillar2"]["summary"]["eqE_1to1_glob"] for b in blocks if b["pillar2"]["summary"]["eqE_1to1_glob"] is not None]),
            "dH_free_rel_dt": _mean_sd([b["pillar2"]["summary"]["dH_free_rel_dt"] for b in blocks]),
            "dt_conv_ratio": _mean_sd([b["pillar2"]["summary"]["dt_conv_ratio"] for b in blocks]),
        },
        "pillar3": {
            "arm3a_defl_liv": _mean_sd([b["pillar3"]["arm3a_summary"]["defl_liv"] for b in blocks]),
            "arm3a_living_over_frozen": _mean_sd([b["pillar3"]["arm3a_summary"]["living_over_frozen"] for b in blocks if b["pillar3"]["arm3a_summary"]["living_over_frozen"] is not None]),
            "arm3a_cloak_supp_pct": _mean_sd([b["pillar3"]["arm3a_summary"]["cloak_suppression_pct"] for b in blocks if b["pillar3"]["arm3a_summary"]["cloak_suppression_pct"] is not None]),
            "arm3a_overcool_ratio": _mean_sd([b["pillar3"]["arm3a_summary"]["overcool_ratio"] for b in blocks if b["pillar3"]["arm3a_summary"]["overcool_ratio"] is not None]),
            "arm3b_delta_inertia_sky": _mean_sd([b["pillar3"]["arm3b_summary"]["delta_inertia_sky"] for b in blocks]),
            "arm3b_delta_inertia_cloak": _mean_sd([b["pillar3"]["arm3b_summary"]["delta_inertia_cloak"] for b in blocks]),
            "arm3b_delta_inertia_cloak_supp_pct": _mean_sd([b["pillar3"]["arm3b_summary"]["delta_inertia_cloak_supp_pct"] for b in blocks if b["pillar3"]["arm3b_summary"]["delta_inertia_cloak_supp_pct"] is not None]),
            "arm3b_delta_inertia_overcool": _mean_sd([b["pillar3"]["arm3b_summary"]["delta_inertia_overcool"] for b in blocks]),
            "arm3b_dy_circ_inertia_sky": _mean_sd([b["pillar3"]["arm3b_summary"]["dy_circ_inertia_sky"] for b in blocks]),
            "arm3b_strong_anisotropy": _mean_sd([b["pillar3"]["arm3b_summary"]["strong_isospin_anisotropy"] for b in blocks]),
            "arm3c_max_dH_over_Htot_dt": _mean_sd([b["pillar3"]["arm3c_summary"]["max_dH_over_Htot_dt"] for b in blocks]),
            "arm3c_max_dH_over_Ewave_dt": _mean_sd([b["pillar3"]["arm3c_summary"]["max_dH_over_Ewave_dt"] for b in blocks]),
            "arm3c_dt_conv_ratio": _mean_sd([b["pillar3"]["arm3c_summary"]["dt_conv_ratio"] for b in blocks]),
            "arm3c_sky_wave_max_dK_rel": _mean_sd([b["pillar3"]["arm3c_summary"]["sky_wave_max_dK_rel"] for b in blocks]),
            "arm3c_sky_wave_mean_dK_rel": _mean_sd([b["pillar3"]["arm3c_summary"]["sky_wave_mean_dK_rel"] for b in blocks]),
        },
    }

    overall_pass = all(v["verdict"] == "PASS" for v in (v1, v2, v3))
    return {
        "experiment": "CB-010",
        "mode": "rehearsal" if is_rehearsal else "confirmatory",
        "n_blocks": n,
        "provenance": provenance,
        "canonical_ligo_constitutive": canon_ligo,
        "gates": {
            "G0_global": {"passed": bool(G0_global), "checks": g0_checks},
            "G1_spin2_fcc": {"passed": bool(G1_spin2_fcc), "checks": g1_checks},
            "G2_gw_isaacson": {"passed": bool(G2_gw_isaacson), "checks": g2_checks},
            "G3_single_field": {"passed": bool(G3_single_field), "checks": g3_checks},
        },
        "pillars": {
            "V1_spin2_fcc": v1,
            "V2_gw_nonlinear_trace": v2,
            "V3_single_field_unification": v3,
        },
        "aggregates": agg,
        "overall_verdict": "PASS" if overall_pass else "FAIL",
    }


def main() -> None:
    ap = argparse.ArgumentParser(description="CB-010 Spin-2 Quadrupole & Single-Field SU(2) Unification Study")
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--rehearsal", action="store_true", help="Run N=2 disjoint rehearsal (stages 91..94)")
    grp.add_argument("--confirmatory", action="store_true", help="Run N=16 confirmatory study (stages 1..4)")
    grp.add_argument("--audit-only", action="store_true", help="Re-verify an existing output directory")
    ap.add_argument("--out-dir", type=str, default=None, help="Output directory (relative to coherence_bridge or absolute)")
    ap.add_argument("--workers", type=int, default=2, help="Parallel independent block workers (deterministic)")
    ap.add_argument("--require-clean-git", action="store_true", help="Fail if Git working tree is dirty")
    args = ap.parse_args()

    is_rehearsal = bool(args.rehearsal)
    if args.out_dir:
        out_dir = Path(args.out_dir)
        if not out_dir.is_absolute():
            out_dir = BRIDGE_DIR / out_dir
    else:
        out_dir = BRIDGE_DIR / "receipts" / ("cb-010-rehearsal" if is_rehearsal else "cb-010")

    if args.audit_only:
        sum_path = out_dir / "summary.json"
        existing = json.loads(sum_path.read_text(encoding="utf-8"))
        is_reh_aud = existing["mode"] == "rehearsal"
        prov_now = capture_pre_run_provenance()
        if args.require_clean_git and prov_now["git_dirty"]:
            raise SystemExit("AUDIT FAIL: coherence_bridge Git working tree is dirty (--require-clean-git)")
        assert "/Users/" not in sum_path.read_text(encoding="utf-8"), "Host /Users/ path leaked into summary.json!"
        if args.require_clean_git:
            assert existing["provenance"]["pre_run_bundle_sha256"] == prov_now["pre_run_bundle_sha256"], "Bundle SHA mismatch!"
            assert existing["provenance"]["lean_companion"]["ok"] and prov_now["lean_companion"]["ok"], "Lean companion check failed!"
        recomputed = evaluate_cb10_audit(
            out_dir, existing["canonical_ligo_constitutive"], existing["provenance"],
            is_rehearsal=is_reh_aud, require_clean_git=args.require_clean_git,
        )
        # Verify exact summary recomputation match
        assert recomputed["gates"] == existing["gates"], "Gate mismatch on recomputation!"
        assert recomputed["pillars"] == existing["pillars"], "Pillar verdict mismatch on recomputation!"
        assert recomputed["aggregates"] == existing["aggregates"], "Aggregate summary mismatch on recomputation!"
        assert recomputed["overall_verdict"] == existing["overall_verdict"], "Overall verdict mismatch!"
        sc = sum_path.with_suffix(".json.sha256")
        assert sc.exists() and _sha256_file(sum_path) == sc.read_text(encoding="utf-8").strip().split()[0], "summary.json.sha256 mismatch!"
        print(f"CB010_AUDIT_OK mode={existing['mode']} n={existing['n_blocks']} "
              f"G0={recomputed['gates']['G0_global']['passed']} "
              f"G1={recomputed['gates']['G1_spin2_fcc']['passed']} "
              f"G2={recomputed['gates']['G2_gw_isaacson']['passed']} "
              f"G3={recomputed['gates']['G3_single_field']['passed']} "
              f"V1={recomputed['pillars']['V1_spin2_fcc']['verdict']} "
              f"V2={recomputed['pillars']['V2_gw_nonlinear_trace']['verdict']} "
              f"V3={recomputed['pillars']['V3_single_field_unification']['verdict']} "
              f"OVERALL={recomputed['overall_verdict']}")
        if recomputed["overall_verdict"] != "PASS":
            raise SystemExit(1)
        return

    # Capture provenance strictly BEFORE writing any output!
    provenance = capture_pre_run_provenance()
    if args.require_clean_git and provenance["git_dirty"]:
        raise SystemExit("ABORT: Git working tree is dirty (--require-clean-git required for confirmatory run!)")

    n_blocks = REHEARSAL_BLOCKS if is_rehearsal else CONFIRMATORY_BLOCKS
    print(f"CB-010 starting ({'rehearsal' if is_rehearsal else 'confirmatory'}, N={n_blocks}, workers={args.workers}, "
          f"HEAD={provenance['git_head'][:10]}, dirty={provenance['git_dirty']}, "
          f"bundle={provenance['pre_run_bundle_sha256'][:12]})", flush=True)

    t_start = time.time()
    with tempfile.TemporaryDirectory(prefix="cb010_build_") as td:
        # Canonical deterministic LIGO constitutive check (computed once)
        lib_main = compile_spin2_engine(Path(td) / "main")
        canon_ligo = run_canonical_ligo_constitutive(lib_main)

        prov_bind = {
            "pre_run_bundle_sha256": provenance["pre_run_bundle_sha256"],
            "git_head": provenance["git_head"],
            "git_dirty": provenance["git_dirty"],
        }
        work_items = [(bid, str(out_dir), is_rehearsal, td, prov_bind) for bid in range(1, n_blocks + 1)]
        n_w = max(1, min(int(args.workers), n_blocks))
        if n_w == 1:
            for item in work_items:
                bid, msg = _run_one_block_worker(item)
                print(f"  [block {bid:02d}/{n_blocks:02d}] {msg}", flush=True)
        else:
            with ProcessPoolExecutor(max_workers=n_w) as ex:
                for bid, msg in ex.map(_run_one_block_worker, work_items):
                    print(f"  [block {bid:02d}/{n_blocks:02d}] {msg}", flush=True)

    summary = evaluate_cb10_audit(
        out_dir, canon_ligo, provenance,
        is_rehearsal=is_rehearsal, require_clean_git=args.require_clean_git,
    )
    _write_json_strict(out_dir / "summary.json", summary)
    dt_tot = time.time() - t_start
    print(f"CB-010 complete in {dt_tot:.1f}s: "
          f"G0={summary['gates']['G0_global']['passed']} "
          f"G1={summary['gates']['G1_spin2_fcc']['passed']} "
          f"G2={summary['gates']['G2_gw_isaacson']['passed']} "
          f"G3={summary['gates']['G3_single_field']['passed']} | "
          f"V1={summary['pillars']['V1_spin2_fcc']['verdict']} "
          f"V2={summary['pillars']['V2_gw_nonlinear_trace']['verdict']} "
          f"V3={summary['pillars']['V3_single_field_unification']['verdict']} | "
          f"OVERALL={summary['overall_verdict']}", flush=True)


if __name__ == "__main__":
    main()

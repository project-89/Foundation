"""CB-016 Provenance-Bound Driver & Clean-Git Audit Engine (v2.0.0):
Resonant, Harmonic, & Laser-Like Coherent Amplification on a Living Lebedev-26 Lattice
+ Conditional Real-World Coupling & Energy-Budget Projection.

Pure physics, mathematics, and geometry (zero AI, zero neural networks).
Always uses a living 3D Lebedev-26 SU(2) + CliffordCLR lattice (dK/dt != 0) paired under CRN
with ONE consistent open-loop frozen-K comparator (freeze_K = 1) plus matched-amplitude /
equal-absorbed-power, off-resonance, phase-scrambled, common-factor, single-tone, and DC controls.

Usage:
  python3 resonant_energy_study.py --rehearsal --out-dir receipts/cb-016-rehearsal-v3 --workers 4
  python3 resonant_energy_study.py --confirmatory --out-dir receipts/cb-016 --workers 8 --require-clean-git
  python3 resonant_energy_study.py --audit-only receipts/cb-016 --require-clean-git
"""
from __future__ import annotations

import argparse
import ctypes
import hashlib
import json
import math
import platform
import subprocess
import sys
import time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
from typing import Any

import numpy as np
import scipy
from scipy.special import ive
from scipy.stats import binomtest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import resonant_energy_engine as eng  # noqa: E402

SCHEMA_VERSION = "cb-016-v2.0.2"
BUNDLE_FILES = [
    "cb-016.md",
    "ResonantCouplingEnergyBridge.lean",
    "receipts/lean-016.log",
    "resonant_energy_engine.py",
    "resonant_energy_study.py",
]

# Fixed living-lattice parameters (v2.0.0)
L_BOX = 16
BETA_AMB = 0.38
ETA_DT = 0.25
N_THERM = 160
N_PROD = 140
K_INIT3_REF = [8.899266250764146, 8.68284214858325, 8.576200549311745]
DBETA_COOL_CAV = 0.06

# Cavity PDE parameters (m_* = 2 along x, lambda = 8 sites, omega_0 = 2 sin(pi/8) = 0.765367)
M_TARGET = 2
OMEGA0_EXACT = 2.0 * math.sin(math.pi * M_TARGET / L_BOX)
DT_PDE = 0.08
N_SS_WIN = 820        # ~8 full carrier periods
N_SS_WIN_IGN = 1640   # ~16 full periods (split in half for stationarity check)
F_REF_MATCHED = 0.04  # Q * f_amp = F_REF_MATCHED => constant stored energy across Q

# Pillar 1A Q-sweep
Q_LOW = 10.0
Q_MID = 40.0
Q_HIGH = 120.0
STEPS_Q10 = 2200
STEPS_Q40 = 7000
STEPS_Q120 = 18000

# Pillar 1B N=8 phased array (pure spatial phasing, CW omega_live, 16 static random phase draws)
N_EMIT = 8
Q_ARRAY = 20.0
STEPS_ARRAY = 3600
N_INCOH_DRAWS = 16
A_EMIT = 0.25

# Pillar 1C living static self-detuning vs phase-locked frequency tracking
Q_TRACK = 60.0
STEPS_TRACK = 9500

# Pillar 2A real-time dynamic sinusoidal bath transfer function & parametric 2*omega ignition
DBETA_OSC_DYN = 0.12
P_OSC_SLOW = 400       # passband period (epochs); 3 cycles = 1200 epochs, demodulate cycles 2..3
N_CYC_SLOW = 3
P_OSC_FAST = 24        # stopband period (epochs); 6 cycles = 144 epochs, demodulate cycles 2..6
N_CYC_FAST = 6

Q_PARAM = 15.0         # h_th = 2 / Q = 0.133333
H_TH_PARAM = 2.0 / Q_PARAM
BETA_SAT_PARAM = 0.25
H_PARAM_SUB = 0.5 * H_TH_PARAM     # 0.066667 (sub-threshold)
H_PARAM_ABOVE = 2.4 * H_TH_PARAM   # 0.320000 (above-threshold showcase)
W_PARAM_OFF_FRAC = 0.55            # w_p / 2 = 0.275*w_vac < w_min(1,0,0), outside principal 3D band
STEPS_PARAM = 9500
STEPS_PARAM_IGN = 28000            # ensures full clamped steady state even for small random seed projections
SEED_RMS_PARAM = 3.0e-3            # E_init ~ 1e-4, > 1e6x below clamped steady state (~185)
SCRAMBLE_PERIOD_Q40 = 40           # 3.2 time units (~0.4 carrier periods, genuine broadband phase incoherence)
N_SCRAM_DRAWS_Q40 = 4

# Pillar 2B pumped two-tone sum-frequency up-conversion (m1=3, m2=1 -> m_*=2; w1=0.62*w, w2=0.38*w)
M_TONE1 = 3
M_TONE2 = 1
W1_FRAC = 0.62
W2_FRAC = 0.38
W1_DET_FRAC = 0.82
W2_DET_FRAC = 0.50
F_TONE1 = 0.08
H_TONE2_FIXED = 0.025
TONE2_DYN_SCALE = 0.15  # maps measured slow dynamic bath swing (~0.175 live / ~0.111 frz) into weak-coupling regime
Q_MIX = 40.0
STEPS_MIX = 7000

# Pillar 2C converged 400-epoch real-time pulsed living-bond CLR memory + 80-epoch free decay
R_PULSE_CORE = 3.5
DBETA_PULSE = 0.10
N_ACTIVE_PULSE = 400  # 100 cycles of 2 OFF / 2 ON (reaches true late-window steady state)
N_DECAY_PULSE = 80    # 80-epoch free-decay tail measuring memory time tau_mem directly
N_MEAS_PULSE = N_ACTIVE_PULSE + N_DECAY_PULSE

# CODATA 2018/2022 SI physical constants (for unscored conditional Pillar 3 projection)
SI_G = 6.67430e-11          # m^3 kg^-1 s^-2
SI_C = 299792458.0          # m s^-1
SI_MU0 = 4.0e-7 * math.pi   # H m^-1
SI_G_EARTH = 9.80665        # m s^-2
SI_MPL_GEV = 2.43536e18     # GeV (reduced Planck mass)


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


def env_metadata() -> dict[str, str]:
    cc_ver = "unknown"
    try:
        cc_ver = subprocess.check_output(["cc", "--version"], text=True).splitlines()[0].strip()
    except Exception:
        pass
    return {
        "python": sys.version.split()[0],
        "numpy": np.__version__,
        "scipy": scipy.__version__,
        "platform": platform.platform(),
        "cc": cc_ver,
    }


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


def build_cos_mode_field(L: int, m_x: int, amp: float = 1.0) -> np.ndarray:
    x = np.arange(L, dtype=np.float64)[:, None, None]
    kx = 2.0 * math.pi * float(m_x) / float(L)
    arr = np.broadcast_to(amp * np.cos(kx * x), (L, L, L)).copy()
    return arr.ravel()


def build_broadband_seed(L: int, seed_u64: int, rms: float) -> np.ndarray:
    rng = np.random.default_rng(seed_u64)
    arr = rng.standard_normal(L * L * L)
    arr -= float(np.mean(arr))
    cur_rms = float(np.sqrt(np.mean(arr * arr)))
    return arr * (rms / cur_rms)


def build_pulse_core_profile(L: int, r_cut: float, amp: float) -> tuple[np.ndarray, np.ndarray]:
    g = np.arange(L, dtype=np.float64) - 0.5 * L
    X, Y, Z = np.meshgrid(g, g, g, indexing="ij")
    R = np.sqrt(X * X + Y * Y + Z * Z)
    mask = (R < r_cut)
    prof = np.zeros_like(R)
    u = R[mask] / r_cut
    prof[mask] = amp * (1.0 - u * u) ** 2
    return prof.ravel(), mask.astype(np.int32).ravel()


def build_emitter_geometry(L: int, n_emit: int = N_EMIT, amp: float = A_EMIT) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """8 point emitters at exact +-1 antinodes of m_* = 2: x in {0, 4, 8, 12} x y in {0, 4}, z = L//2.
    cos(2*pi*2*x/16) = (+1, -1, +1, -1); alternating phases (0, pi, 0, pi) add constructively on
    (2,0,0) with sum = 8 while canceling orthogonal (0,2,0) and (0,0,2) identically."""
    assert n_emit == 8 and L == 16
    mid = L // 2
    idxs, amps, phases = [], [], []
    for yi in (0, 4):
        for j, x in enumerate((0, 4, 8, 12)):
            idxs.append((x * L + yi) * L + mid)
            amps.append(amp)
            phases.append(0.0 if (j % 2 == 0) else math.pi)
    return (
        np.array(idxs, dtype=np.int32),
        np.array(amps, dtype=np.float64),
        np.array(phases, dtype=np.float64),
    )


def demodulate_fundamental(ts: np.ndarray, period: int, drop_cycles: int = 1) -> tuple[float, float]:
    """Exact discrete Fourier demodulation at period `period` after dropping `drop_cycles` transient cycles."""
    sl = ts[drop_cycles * period:]
    t = np.arange(sl.size, dtype=np.float64)
    z = 2.0 * np.mean((sl - float(np.mean(sl))) * np.exp(-1j * 2.0 * math.pi * t / float(period)))
    return float(abs(z)), float(math.degrees(np.angle(z)))


# ============================================================================
# CONDITIONAL SI-UNIT PROJECTION (UNSCORED PILLAR 3 — TRACK 1 & TRACK 2)
# ============================================================================
def einstein_grad_energy_floor_si(a_ms2: float) -> float:
    """Conditional weak-field Einstein-frame conformal-scalar gradient energy density floor
    u_grad >= 3 a^2 / (8 pi G) [J/m^3] (bridge-audit.md Sec 3)."""
    return 3.0 * (a_ms2 ** 2) / (8.0 * math.pi * SI_G)


def cryo_wallplug_factor(Th: float, Tc: float, eta_cryo: float) -> float:
    if Tc >= Th:
        return 1.0
    return 1.0 + (Th - Tc) / (eta_cryo * Tc)


def compute_si_projection_deterministic() -> dict[str, Any]:
    """Unscored conditional SI-unit projection (audited deterministically in G0.6):
    conformal-scalar gradient floors, peak-field + form-factor-corrected quench-safe Nb SRF vs Cu
    with Carnot cryogenic wall-plug penalty, Einstein-frame Z, SIM-12 audit, and candidate Tier-A
    analog hardware platforms (strictly separating cavity maintenance power from actuator threshold)."""
    u_1g = einstein_grad_energy_floor_si(SI_G_EARTH)
    u_1e9g = einstein_grad_energy_floor_si(1.0e-9 * SI_G_EARTH)
    u_torsion = einstein_grad_energy_floor_si(1.0e-13)
    u_atom = einstein_grad_energy_floor_si(1.0e-11)

    # Peak-surface-field + geometry form-factor corrected quench-safe 1.3 GHz Nb SRF operating point
    # (B_pk = 0.15 T < ~0.20-0.24 T Nb superheating/quench limit; Grassellino et al. arXiv:1701.06077;
    #  realistic TM010/TESLA cell magnetic form factor eta_geom = <B^2> / B_pk^2 = 0.25)
    f_srf = 1.3e9
    w_srf = 2.0 * math.pi * f_srf
    Q_srf = 2.0e10
    Q_cu = 2.0e4
    Th = 300.0
    Tc_srf = 2.0
    eta_cryo = 0.20
    cryo_mult_srf = cryo_wallplug_factor(Th, Tc_srf, eta_cryo)  # 746.0x
    V_bench = 1.0e-3   # 1 liter nominal mode volume (note: 1.3 GHz single TESLA cell is ~3.5 L)
    V_macro = 1.0      # 1 m^3 macroscopic volume

    U_min_1g_1m3 = V_macro * u_1g
    P_rf_1g_q1 = w_srf * U_min_1g_1m3
    P_rf_1g_cu = w_srf * U_min_1g_1m3 / Q_cu
    P_rf_1g_srf = w_srf * U_min_1g_1m3 / Q_srf
    P_wall_1g_srf = P_rf_1g_srf * cryo_mult_srf

    B_pk_srf = 0.15
    eta_geom_srf = 0.25
    u_em_srf = eta_geom_srf * (B_pk_srf ** 2) / (2.0 * SI_MU0)
    U_em_srf = u_em_srf * V_bench
    P_rf_srf_op = w_srf * U_em_srf / Q_srf
    P_wall_srf_op = P_rf_srf_op * cryo_mult_srf

    U_em_cu_matched_wall = Q_cu * P_wall_srf_op / w_srf
    U_em_q1_matched_wall = P_wall_srf_op / w_srf
    srf_vs_cu_wallplug_gain = U_em_srf / U_em_cu_matched_wall  # exact (Q_srf/Q_cu)/cryo_mult_srf = 1340.48x

    # Optimistic necessary energy-budget lower bound eta_{c,floor} = U_min(a_det, V_bench) / U_em
    # (does NOT yet include source coupling law, spatial mode overlap, frequency modulation match,
    #  or torsion-balance transfer function; see Wagner et al. arXiv:1207.2442)
    U_min_torsion_bench = V_bench * u_torsion
    U_min_atom_bench = V_bench * u_atom
    eta_floor_torsion_srf = U_min_torsion_bench / U_em_srf
    eta_floor_torsion_cu = U_min_torsion_bench / U_em_cu_matched_wall
    eta_floor_atom_srf = U_min_atom_bench / U_em_srf

    # Ordinary Newtonian gravity control of U_em_srf at r = 0.10 m
    a_newton_srf = SI_G * (U_em_srf / (SI_C ** 2)) / (0.10 ** 2)

    # Einstein-frame kinetic normalization Z (bridge-audit.md Sec 3, M_m = 15 TeV benchmark)
    M_m_GeV = 1.5e4
    F_bm = 2.0
    Z_bm = 1.0 / F_bm + 1.5 * (SI_MPL_GEV ** 2) * ((1.0 / M_m_GeV) ** 2)

    # SIM-12 energy-closed audit (f_W = 924 MHz, q_W = 60.84 rad/m, a_eff = 1.725e-13 m)
    P_sim12_gamma1 = 3.41e21
    theta_sim12 = 60.84 * 1.725e-13
    # Non-underflowing numerical verification of |e^{i*theta} - 1|^2 = 4 sin^2(theta/2)
    kin_test_angles = [1.0e-3, 0.5, math.pi]
    kin_id_max_err = max(
        abs(((1.0 - math.cos(th)) ** 2 + math.sin(th) ** 2) - 4.0 * (math.sin(0.5 * th) ** 2))
        for th in kin_test_angles
    )
    kin_half_angle_sim12_sq = 4.0 * (math.sin(0.5 * theta_sim12) ** 2)

    # Track 2 candidate Tier-A analog hardware platforms (zero speculative vacuum eta_c)
    # Strictly separates cavity maintenance dissipation (P_maint = omega U / Q) from parametric
    # stiffness threshold depth (h_th = 2/Q); any drive-power scaling depends on transducer law.
    f_piezo = 2.0e4
    w_piezo = 2.0 * math.pi * f_piezo
    Q_piezo = 40.0
    U_piezo_j = 5.0e-4
    P_piezo_maint_w = w_piezo * U_piezo_j / Q_piezo

    return {
        "einstein_conformal_floors_J_m3": {
            "u_1g": u_1g, "u_1e9g": u_1e9g, "u_torsion_1e13": u_torsion, "u_atom_1e11": u_atom,
        },
        "macro_1g_1m3": {
            "U_min_J": U_min_1g_1m3, "P_rf_q1_W": P_rf_1g_q1, "P_rf_cu_W": P_rf_1g_cu,
            "P_rf_srf_W": P_rf_1g_srf, "P_wall_srf_W": P_wall_1g_srf,
            "q_ratio_check_err": abs((P_rf_1g_srf / P_rf_1g_cu) - (Q_cu / Q_srf)),
        },
        "bench_1L_srf_vs_cu": {
            "f_Hz": f_srf, "Q_srf": Q_srf, "Q_cu": Q_cu,
            "B_pk_srf_T": B_pk_srf, "eta_geom_srf": eta_geom_srf,
            "cryo_wallplug_mult": cryo_mult_srf,
            "U_em_srf_J": U_em_srf, "P_rf_srf_W": P_rf_srf_op, "P_wall_srf_W": P_wall_srf_op,
            "U_em_cu_matched_wall_J": U_em_cu_matched_wall,
            "U_em_q1_matched_wall_J": U_em_q1_matched_wall,
            "srf_vs_cu_wallplug_gain": srf_vs_cu_wallplug_gain,
            "eta_floor_torsion_srf": eta_floor_torsion_srf,
            "eta_floor_torsion_cu": eta_floor_torsion_cu,
            "eta_floor_atom_srf": eta_floor_atom_srf,
            "a_newton_srf_10cm_ms2": a_newton_srf,
        },
        "einstein_frame_Z_15TeV": {
            "F": F_bm, "M_m_GeV": M_m_GeV, "Z": Z_bm,
            "amp_suppress_1_over_sqrtZ": 1.0 / math.sqrt(Z_bm),
            "exceeds_1_over_F": bool(Z_bm > 1.0 / F_bm),
        },
        "sim12_upgrade_audit": {
            "P_base_gamma1_W_rad2": P_sim12_gamma1,
            "theta_qa": theta_sim12,
            "kin_half_angle_sim12_sq": kin_half_angle_sim12_sq,
            "kin_identity_max_err_nonunderflow": kin_id_max_err,
            "P_srf_rf_W_rad2": P_sim12_gamma1 / Q_srf,
            "P_srf_wall_W_rad2": (P_sim12_gamma1 / Q_srf) * cryo_mult_srf,
        },
        "track2_candidate_tierA_platforms": {
            "piezo_metamaterial": {
                "f_Hz": f_piezo, "Q": Q_piezo, "h_th_stiffness": 2.0 / Q_piezo,
                "U_stored_J": U_piezo_j, "P_maintenance_W": P_piezo_maint_w,
                "note": "P_maintenance is cavity dissipation at U_stored; actuator threshold power depends on shunt transducer impedance.",
            },
            "yig_magnonic": {
                "f_Hz": 3.0e9, "Q_typ": 2000.0, "h_th_stiffness": 2.0 / 2000.0,
                "literature_ref": "Neumann et al., arXiv:0902.3157 (parallel-pumping threshold depends on field orientation and confinement).",
            },
        },
    }


# ============================================================================
# STAGE 99: PURE DETERMINISTIC INTEGRITY, PDE & SI AUDITS (G0_global)
# ============================================================================
def run_stage99_deterministic(namespace: int) -> dict[str, Any]:
    lib = eng.get_cb16_lib()
    dp = ctypes.POINTER(ctypes.c_double)
    u32 = ctypes.c_uint32

    # G0.1 Wood S^3 vMF sampler
    wood_rows = []
    wood_ok = True
    for idx, kap in enumerate([0.5, 2.0, 8.0, 20.0]):
        k0 = (namespace ^ 0x00007000) | idx
        k1 = 0x517CC1B7 ^ (idx * 0x9E3779B9 & 0xFFFFFFFF)
        out7 = np.zeros(7, dtype=np.float64)
        lib.verify_wood_s3_sampler_cb16(kap, 20000, u32(k0), u32(k1), out7.ctypes.data_as(dp))
        exact_mean = R_su2_py(0.5 * kap)
        z_err = abs(out7[0] - exact_mean) / max(out7[6], 1e-12)
        ok = (z_err < 4.5) and (out7[5] < 1e-13) and (out7[2] < 0.02)
        wood_ok = wood_ok and ok
        wood_rows.append({
            "kappa": kap, "sample_mean": float(out7[0]), "exact_mean": exact_mean,
            "z_err": float(z_err), "max_orth_mean": float(out7[2]), "max_norm_err": float(out7[5]),
            "pass": bool(ok),
        })

    # G0.2 U_CLR quadrature & 5-point derivative audit
    K_pts = np.linspace(0.2007, 14.0007, 139, dtype=np.float64)
    out4 = np.zeros(4, dtype=np.float64)
    lib.verify_uclr_table_cb16(len(K_pts), K_pts.ctypes.data_as(dp), out4.ctypes.data_as(dp))
    uclr_ok = (out4[0] < 1e-11) and (out4[1] < 1e-11) and (out4[2] >= -1e-13)

    # G0.3 4th-order isotropic Lebedev-26 Laplacian, C99-vs-Python, self-adjointness, symplectic & dt/2
    rng = np.random.default_rng(0xCB160777)
    L_t = L_BOX
    N_t = L_t ** 3
    s_edge_rand = 0.7 + 0.6 * rng.random(13 * N_t)
    s_site_ones = np.ones(N_t, dtype=np.float64)
    s_edge_ones = np.ones(13 * N_t, dtype=np.float64)
    h1 = rng.standard_normal(N_t)
    h2 = rng.standard_normal(N_t)
    Lh1 = eng.eval_laplacian(L_t, s_edge_rand, h1)
    Lh2 = eng.eval_laplacian(L_t, s_edge_rand, h2)
    dx13 = [1, 0, 0, 1, 1, 1, 1, 0, 0, 1, 1, 1, 1]
    dy13 = [0, 1, 0, 1, -1, 0, 0, 1, 1, 1, 1, -1, -1]
    dz13 = [0, 0, 1, 0, 0, 1, -1, 1, -1, 1, -1, 1, -1]
    w13 = [eng.ISO_W_SC]*3 + [eng.ISO_W_FCC]*6 + [eng.ISO_W_BCC]*4
    h1_3d = h1.reshape(L_t, L_t, L_t)
    se_4d = s_edge_rand.reshape(L_t, L_t, L_t, 13)
    Lh1_py = np.zeros_like(h1_3d)
    for b in range(13):
        h_fwd = np.roll(np.roll(np.roll(h1_3d, -dx13[b], axis=0), -dy13[b], axis=1), -dz13[b], axis=2)
        flux = w13[b] * se_4d[:, :, :, b] * (h_fwd - h1_3d)
        Lh1_py += flux
        Lh1_py -= np.roll(np.roll(np.roll(flux, dx13[b], axis=0), dy13[b], axis=1), dz13[b], axis=2)
    lap_c_py_err = float(np.max(np.abs(Lh1 - Lh1_py.ravel())))
    self_adj_err = float(abs(np.dot(h2, Lh1) - np.dot(h1, Lh2)) / (1.0 + abs(np.dot(h2, Lh1))))
    neg_semidef_val = float(-np.dot(h1, Lh1))
    w_ray_unif = eng.eval_rayleigh_omega(L_t, s_edge_ones, s_site_ones, M_TARGET)
    w_ray_err = abs(w_ray_unif - OMEGA0_EXACT)
    q_iso = 0.1
    iso_dirs = [(1.0, 0.0, 0.0), (1.0/math.sqrt(2.0), 1.0/math.sqrt(2.0), 0.0),
                (1.0/math.sqrt(3.0), 1.0/math.sqrt(3.0), 1.0/math.sqrt(3.0))]
    c2_iso = []
    for ux, uy, uz in iso_dirs:
        w2 = sum(2.0 * w13[b] * (1.0 - math.cos(q_iso * (ux*dx13[b] + uy*dy13[b] + uz*dz13[b]))) for b in range(13))
        c2_iso.append(w2 / (q_iso ** 2))
    iso_aniso = (max(c2_iso) - min(c2_iso)) / np.mean(c2_iso)
    h0_symp = build_cos_mode_field(L_t, M_TARGET, 0.25)
    p0_zero = np.zeros(N_t, dtype=np.float64)
    res_symp = eng.run_cavity_pde(
        L_t, s_edge_rand, 0.8 + 0.4 * rng.random(N_t), h0_symp, p0_zero,
        0.0, 0.0, DT_PDE, 1500, 100, M_TARGET, w_ray_unif,
    )
    symp_dE_rel = abs(res_symp["E_final"] - res_symp["E_init"]) / max(res_symp["E_init"], 1e-12)
    f_m2 = build_cos_mode_field(L_t, M_TARGET, F_REF_MATCHED / Q_LOW)
    res_dt1 = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, p0_zero, p0_zero,
        OMEGA0_EXACT / Q_LOW, 0.0, DT_PDE, 1500, 400, M_TARGET, OMEGA0_EXACT,
        drive_mode=1, f_spatial=f_m2, omega_d=OMEGA0_EXACT,
    )
    res_dt2 = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, p0_zero, p0_zero,
        OMEGA0_EXACT / Q_LOW, 0.0, 0.5 * DT_PDE, 3000, 800, M_TARGET, OMEGA0_EXACT,
        drive_mode=1, f_spatial=f_m2, omega_d=OMEGA0_EXACT,
    )
    dt_conv_res = abs(res_dt1["E_ss"] - res_dt2["E_ss"]) / max(res_dt2["E_ss"], 1e-12)
    h_seed_det = build_cos_mode_field(L_t, M_TARGET, 0.05)
    res_pdt1 = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, h_seed_det, p0_zero,
        OMEGA0_EXACT / Q_PARAM, BETA_SAT_PARAM, DT_PDE, 3500, 600, M_TARGET, OMEGA0_EXACT,
        param_mode=1, h_p=H_PARAM_ABOVE, omega_p=2.0 * OMEGA0_EXACT,
    )
    res_pdt2 = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, h_seed_det, p0_zero,
        OMEGA0_EXACT / Q_PARAM, BETA_SAT_PARAM, 0.5 * DT_PDE, 7000, 1200, M_TARGET, OMEGA0_EXACT,
        param_mode=1, h_p=H_PARAM_ABOVE, omega_p=2.0 * OMEGA0_EXACT,
    )
    dt_conv_par = abs(res_pdt1["E_ss"] - res_pdt2["E_ss"]) / max(res_pdt2["E_ss"], 1e-12)
    lap_ok = (
        lap_c_py_err < 1e-12
        and self_adj_err < 1e-12
        and neg_semidef_val > 0.0
        and w_ray_err < 1e-12
        and iso_aniso < 1e-6
        and symp_dE_rel < 1e-3
        and dt_conv_res < 0.005
        and dt_conv_par < 0.005
    )

    # G0.4 Analytic Q-scaling & N-emitter coherent array (equal-amplitude AND equal-power focusing)
    U_analytic = (N_t / 4.0) * (F_REF_MATCHED ** 2) / (OMEGA0_EXACT ** 2)
    q_audit = {}
    q_ok = True
    for Q_val, nst in [(Q_LOW, STEPS_Q10), (Q_MID, STEPS_Q40), (Q_HIGH, STEPS_Q120)]:
        f_q = build_cos_mode_field(L_t, M_TARGET, F_REF_MATCHED / Q_val)
        rr = eng.run_cavity_pde(
            L_t, s_edge_ones, s_site_ones, p0_zero, p0_zero,
            OMEGA0_EXACT / Q_val, 0.0, DT_PDE, nst, N_SS_WIN, M_TARGET, OMEGA0_EXACT,
            drive_mode=1, f_spatial=f_q, omega_d=OMEGA0_EXACT,
        )
        P_analytic = OMEGA0_EXACT * U_analytic / Q_val
        u_err = abs(rr["E_ss"] - U_analytic) / U_analytic
        p_err = abs(rr["P_in_ss"] - P_analytic) / P_analytic
        ok_q = (u_err < 0.04) and (p_err < 0.04) and (rr["first_law_rel_err"] < 0.005)
        q_ok = q_ok and ok_q
        q_audit[f"Q{int(Q_val)}"] = {
            "E_ss": rr["E_ss"], "U_analytic": U_analytic, "u_rel_err": u_err,
            "P_in_ss": rr["P_in_ss"], "P_analytic": P_analytic, "p_rel_err": p_err,
            "first_law_rel_err": rr["first_law_rel_err"], "pass": bool(ok_q),
        }
    p_ratio_q120_q10 = q_audit["Q120"]["P_in_ss"] / q_audit["Q10"]["P_in_ss"]
    # Energy-normalized Q-scaling ratio (P/E)_120 / (P/E)_10 = 1/12
    pe_ratio_q120_q10 = (q_audit["Q120"]["P_in_ss"] / q_audit["Q120"]["E_ss"]) / (q_audit["Q10"]["P_in_ss"] / q_audit["Q10"]["E_ss"])
    e_idx, e_amp, e_phi_coh = build_emitter_geometry(L_t)
    rr_coh = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, p0_zero, p0_zero,
        OMEGA0_EXACT / Q_ARRAY, 0.0, DT_PDE, STEPS_ARRAY, N_SS_WIN, M_TARGET, OMEGA0_EXACT,
        drive_mode=3, omega_d=OMEGA0_EXACT,
        emit_idx=e_idx, emit_amp=e_amp, emit_phase=e_phi_coh, incoh_emit=0,
    )
    incoh_mode, incoh_mode_per_w = [], []
    for _ in range(16):
        phi_r = rng.uniform(0.0, 2.0 * math.pi, size=N_EMIT)
        rr_i = eng.run_cavity_pde(
            L_t, s_edge_ones, s_site_ones, p0_zero, p0_zero,
            OMEGA0_EXACT / Q_ARRAY, 0.0, DT_PDE, STEPS_ARRAY, N_SS_WIN, M_TARGET, OMEGA0_EXACT,
            drive_mode=3, omega_d=OMEGA0_EXACT,
            emit_idx=e_idx, emit_amp=e_amp, emit_phase=phi_r, incoh_emit=0,
        )
        incoh_mode.append(rr_i["E_mode_ss"])
        incoh_mode_per_w.append(rr_i["E_mode_ss"] / max(rr_i["P_in_ss"], 1e-30))
    array_gain_eq_amp = rr_coh["E_mode_ss"] / float(np.mean(incoh_mode))
    coh_mode_per_w = rr_coh["E_mode_ss"] / max(rr_coh["P_in_ss"], 1e-30)
    array_focus_eq_pow = coh_mode_per_w / float(np.mean(incoh_mode_per_w))
    q_over_w_target = Q_ARRAY / OMEGA0_EXACT
    q40_u_over_p_err = abs((q_audit["Q40"]["E_ss"] / q_audit["Q40"]["P_in_ss"]) - (Q_MID / OMEGA0_EXACT)) / (Q_MID / OMEGA0_EXACT)
    q_ok = (
        q_ok
        and (abs(p_ratio_q120_q10 - (Q_LOW / Q_HIGH)) < 0.006)
        and (abs(pe_ratio_q120_q10 - (Q_LOW / Q_HIGH)) < 0.003)
        and (5.0 < array_gain_eq_amp < 14.0)
        and (array_focus_eq_pow > 2.5)
        and (0.5 * q_over_w_target < coh_mode_per_w <= 1.02 * q_over_w_target)
        and (q40_u_over_p_err < 0.03)
    )

    # G0.5 Analytic 2*omega parametric threshold, growth rate, clamping, common-factor H(t)=m(t)H0
    # negative control (zero pumping!), AND Manley-Rowe RK4 check (Lean Thms 2 & 3)
    res_sub_flat = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, h_seed_det, p0_zero,
        OMEGA0_EXACT / Q_PARAM, BETA_SAT_PARAM, DT_PDE, 4000, 600, M_TARGET, OMEGA0_EXACT,
        param_mode=1, h_p=H_PARAM_SUB, omega_p=2.0 * OMEGA0_EXACT,
    )
    # Common-factor negative control: param_mode = 4 (H(t) = (1 + h_p cos(2wt)) H_0) at h_p = 2.4 * h_th!
    res_common_fac = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, h_seed_det, p0_zero,
        OMEGA0_EXACT / Q_PARAM, BETA_SAT_PARAM, DT_PDE, 4000, 600, M_TARGET, OMEGA0_EXACT,
        param_mode=4, h_p=H_PARAM_ABOVE, omega_p=2.0 * OMEGA0_EXACT,
    )
    g_eff_th = 0.25 * OMEGA0_EXACT * H_PARAM_ABOVE - OMEGA0_EXACT / (2.0 * Q_PARAM)
    beta_eff_3d = (3.0 / 32.0) * BETA_SAT_PARAM
    A_ss_sq_th = g_eff_th / beta_eff_3d
    E_ss_th = (N_t / 4.0) * (OMEGA0_EXACT ** 2) * A_ss_sq_th
    # Measure linear-regime exponential growth rate (2 * g_eff for energy) from tiny seed (no saturation yet)
    h_tiny = build_cos_mode_field(L_t, M_TARGET, 1.0e-5)
    r_g1 = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, h_tiny, p0_zero,
        OMEGA0_EXACT / Q_PARAM, 0.0, DT_PDE, 1000, 200, M_TARGET, OMEGA0_EXACT,
        param_mode=1, h_p=H_PARAM_ABOVE, omega_p=2.0 * OMEGA0_EXACT,
    )
    r_g2 = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, h_tiny, p0_zero,
        OMEGA0_EXACT / Q_PARAM, 0.0, DT_PDE, 2500, 200, M_TARGET, OMEGA0_EXACT,
        param_mode=1, h_p=H_PARAM_ABOVE, omega_p=2.0 * OMEGA0_EXACT,
    )
    g_amp_meas = 0.5 * math.log(r_g2["E_ss"] / max(r_g1["E_ss"], 1e-30)) / (1500.0 * DT_PDE)
    g_amp_rel_err = abs(g_amp_meas - g_eff_th) / g_eff_th

    res_abv_flat = eng.run_cavity_pde(
        L_t, s_edge_ones, s_site_ones, h_seed_det, p0_zero,
        OMEGA0_EXACT / Q_PARAM, BETA_SAT_PARAM, DT_PDE, 7000, N_SS_WIN, M_TARGET, OMEGA0_EXACT,
        param_mode=1, h_p=H_PARAM_ABOVE, omega_p=2.0 * OMEGA0_EXACT,
    )
    par_amp_rel_err = abs(res_abv_flat["E_ss"] - E_ss_th) / E_ss_th
    par_pbal_ratio = (res_abv_flat["P_diss_lin_ss"] + res_abv_flat["P_diss_sat_ss"]) / max(res_abv_flat["P_param_ss"], 1e-12)
    par_lin_frac = res_abv_flat["P_diss_lin_ss"] / max(res_abv_flat["P_param_ss"], 1e-12)
    par_lin_frac_th = H_TH_PARAM / H_PARAM_ABOVE

    # RK4 audit of exact closed 3-wave Manley-Rowe ODE (Lean Theorem 3)
    w1_mr, w2_mr, w3_mr, kap_mr = 0.62, 0.38, 1.00, 0.75
    a1, a2, a3 = 1.1, 0.85, 0.15
    I1_0 = w1_mr * a1 * a1 + w3_mr * a3 * a3
    I2_0 = w2_mr * a2 * a2 + w3_mr * a3 * a3
    Emr_0 = w1_mr**2 * a1**2 + w2_mr**2 * a2**2 + w3_mr**2 * a3**2
    dt_mr = 0.005
    def mr_rhs(x1: float, x2: float, x3: float) -> tuple[float, float, float]:
        return (-kap_mr * x2 * x3 / w1_mr, -kap_mr * x1 * x3 / w2_mr, kap_mr * x1 * x2 / w3_mr)
    for _ in range(2000):
        k1 = mr_rhs(a1, a2, a3)
        k2 = mr_rhs(a1 + 0.5*dt_mr*k1[0], a2 + 0.5*dt_mr*k1[1], a3 + 0.5*dt_mr*k1[2])
        k3 = mr_rhs(a1 + 0.5*dt_mr*k2[0], a2 + 0.5*dt_mr*k2[1], a3 + 0.5*dt_mr*k2[2])
        k4 = mr_rhs(a1 + dt_mr*k3[0], a2 + dt_mr*k3[1], a3 + dt_mr*k3[2])
        a1 += (dt_mr / 6.0) * (k1[0] + 2*k2[0] + 2*k3[0] + k4[0])
        a2 += (dt_mr / 6.0) * (k1[1] + 2*k2[1] + 2*k3[1] + k4[1])
        a3 += (dt_mr / 6.0) * (k1[2] + 2*k2[2] + 2*k3[2] + k4[2])
    mr_err = max(
        abs((w1_mr * a1 * a1 + w3_mr * a3 * a3) - I1_0) / I1_0,
        abs((w2_mr * a2 * a2 + w3_mr * a3 * a3) - I2_0) / I2_0,
        abs((w1_mr**2 * a1**2 + w2_mr**2 * a2**2 + w3_mr**2 * a3**2) - Emr_0) / Emr_0,
    )
    param_mr_ok = (
        res_sub_flat["E_final"] < 0.05 * res_sub_flat["E_init"]
        and res_common_fac["E_final"] < 0.05 * res_common_fac["E_init"]
        and g_amp_rel_err < 0.06
        and par_amp_rel_err < 0.08
        and abs(par_pbal_ratio - 1.0) < 0.02
        and abs(par_lin_frac - par_lin_frac_th) < 0.04
        and res_abv_flat["first_law_rel_err"] < 0.005
        and res_abv_flat["shell_purity_ss"] <= 1.0 + 1e-12
        and mr_err < 1e-8
    )

    # G0.6 Deterministic conditional SI energy floors, cryogenic trade-off, Einstein Z & SIM-12
    si = compute_si_projection_deterministic()
    si_ok = (
        abs(si["einstein_conformal_floors_J_m3"]["u_1g"] - 1.720e11) / 1.720e11 < 0.005
        and si["macro_1g_1m3"]["U_min_J"] > 1.7e11
        and si["macro_1g_1m3"]["q_ratio_check_err"] < 1e-12
        and si["bench_1L_srf_vs_cu"]["cryo_wallplug_mult"] > 740.0
        and si["bench_1L_srf_vs_cu"]["srf_vs_cu_wallplug_gain"] > 1300.0
        and si["bench_1L_srf_vs_cu"]["eta_floor_torsion_srf"] < 1.0e-20
        and si["einstein_frame_Z_15TeV"]["exceeds_1_over_F"]
        and si["sim12_upgrade_audit"]["kin_identity_max_err_nonunderflow"] < 1e-14
        and si["sim12_upgrade_audit"]["kin_half_angle_sim12_sq"] <= si["sim12_upgrade_audit"]["theta_qa"] ** 2
        and si["track2_candidate_tierA_platforms"]["piezo_metamaterial"]["P_maintenance_W"] < 3.0
    )

    return {
        "g0_wood_s3_sampler": {"rows": wood_rows, "pass": bool(wood_ok)},
        "g0_u_clr_quadrature": {
            "max_val_err": float(out4[0]), "max_der_err": float(out4[1]),
            "min_hbond": float(out4[2]), "hmin_bond": float(out4[3]), "pass": bool(uclr_ok),
        },
        "g0_isotropic_leb26_laplacian_and_conservation": {
            "lap_c_py_err": lap_c_py_err, "self_adj_err": self_adj_err,
            "neg_semidef_val": neg_semidef_val, "w_ray_unif": w_ray_unif,
            "w_ray_err": w_ray_err, "iso_aniso_q01": float(iso_aniso),
            "symp_dE_rel": float(symp_dE_rel),
            "dt_conv_res": float(dt_conv_res), "dt_conv_par": float(dt_conv_par),
            "pass": bool(lap_ok),
        },
        "g0_analytic_q_scaling_and_coherent_array": {
            "q_sweep": q_audit,
            "p_ratio_q120_q10": float(p_ratio_q120_q10),
            "pe_ratio_q120_q10": float(pe_ratio_q120_q10),
            "p_ratio_target": Q_LOW / Q_HIGH,
            "array_gain_eq_amp_16draws": float(array_gain_eq_amp),
            "array_focus_eq_pow_16draws": float(array_focus_eq_pow),
            "coh_mode_per_w": float(coh_mode_per_w),
            "q_over_w_target": float(q_over_w_target),
            "q40_u_over_p_err": float(q40_u_over_p_err),
            "E_coh_flat": rr_coh["E_mode_ss"],
            "P_coh_flat": rr_coh["P_in_ss"],
            "E_incoh_flat_mean": float(np.mean(incoh_mode)),
            "pass": bool(q_ok),
        },
        "g0_analytic_parametric_threshold_and_manley_rowe": {
            "sub_E_ratio": float(res_sub_flat["E_final"] / max(res_sub_flat["E_init"], 1e-30)),
            "common_factor_H_mH0_E_ratio": float(res_common_fac["E_final"] / max(res_common_fac["E_init"], 1e-30)),
            "g_amp_meas": float(g_amp_meas),
            "g_amp_theory": float(g_eff_th),
            "g_amp_rel_err": float(g_amp_rel_err),
            "abv_E_ss": res_abv_flat["E_ss"],
            "abv_E_ss_rwa_theory": float(E_ss_th),
            "abv_rwa_rel_err": float(par_amp_rel_err),
            "abv_pbal_ratio": float(par_pbal_ratio),
            "abv_lin_frac": float(par_lin_frac),
            "abv_lin_frac_theory": float(par_lin_frac_th),
            "abv_shell_purity": res_abv_flat["shell_purity_ss"],
            "abv_first_law_rel_err": res_abv_flat["first_law_rel_err"],
            "manley_rowe_rk4_err": float(mr_err),
            "pass": bool(param_mr_ok),
        },
        "g0_deterministic_si_energy_walls_and_cryo_budget": {
            "si_projection": si,
            "pass": bool(si_ok),
        },
    }


# ============================================================================
# SHARED PURE PREDICATE EVALUATOR (USED IN BOTH RUN & --audit-only!)
# ============================================================================
HYP_KEYS = [
    "H1_p1_continuous_q_power_reduction_and_coherent_array",
    "H2_p1_living_self_detuning_and_phase_locked_recovery",
    "H3_p2_dynamic_bath_gain_bandwidth_and_converged_parametric_ignition",
    "H4_p2_pumped_sum_frequency_mixing_and_converged_pulsed_clr_memory",
]


def evaluate_block_predicates(blk: dict[str, Any]) -> dict[str, bool]:
    """Single source of truth for per-block stochastic predicates (M = 4 Holm family)."""
    ls = blk["living_susceptibility"]
    p1q = blk["p1_resonant_q_and_array"]
    p1t = blk["p1_living_tracking"]
    p2p = blk["p2_dynamic_bath_and_parametric_laser"]
    p2m = blk["p2_harmonic_mix_and_clr_memory"]

    H1_pass = bool(
        (p1q["p_ratio_120_10"] < 0.10)
        and (p1q["P_q120"] < p1q["P_q40"] < p1q["P_q10"])
        and (0.80 <= p1q["u_ratio_120_10"] <= 1.25)
        and (0.80 <= p1q["u_ratio_40_10"] <= 1.25)
        and (0.95 <= p1q["q_scaling_alpha_E"] <= 1.05)
        and (p1q["max_pbal_err"] < 0.03)
        and (p1q["res_vs_off_q40"] > 100.0)
        and (p1q["res_vs_scram_q40"] > 20.0)
        and (p1q["arr_coh_ratio_eq_amp"] > 4.0)
        and (p1q["arr_focus_ratio_eq_pow"] > 2.0)
        and (0.5 < p1q["arr_coh_mode_per_w_over_q_w"] <= 1.02)
        and (p1q["q40_u_over_p_rel_err"] < 0.03)
    )

    H2_pass = bool(
        (ls["ds_cool_live"] > 1.30 * ls["ds_cool_frz"])
        and (ls["ds_cool_frz"] > 0.0)
        and (ls["dw_live"] > 1.30 * ls["dw_frz"])
        and (ls["dw_frz"] > 0.0)
        and (p1t["E_untracked_live"] < p1t["E_untracked_frz"])
        and (p1t["E_untracked_frz"] < 0.50 * p1t["E_vac"])
        and (p1t["trk_recovery_ratio"] > 10.0)
        and (0.85 <= p1t["trk_vs_vac_ratio"] <= 1.35)
    )

    H3_pass = bool(
        # Real-time dynamic sinusoidal bath transfer function & gain-bandwidth roll-off
        (p2p["A_slow_live"] > 1.30 * p2p["A_slow_frz"])
        and (p2p["A_slow_frz"] > 0.0)
        and (abs(p2p["phi_slow_live_deg"]) > abs(p2p["phi_slow_frz_deg"]))
        and (p2p["A_fast_live"] < 0.25 * p2p["A_slow_live"])
        and (p2p["R_dyn_fast"] < p2p["R_dyn_slow"])
        # Showcase 2*omega laser from broadband seed
        and (p2p["seed_shell_purity"] < 0.05)
        and (p2p["par_gain_sub"] > 1000.0)
        and (0.90 < p2p["shell_purity_abv"] <= 1.0 + 1e-12)
        and (p2p["abv_stationarity_err"] < 0.05)
        and (p2p["par_gain_off"] > 1000.0)
        and (p2p["par_gain_scram"] > 1000.0)
        and (0.95 <= p2p["par_tot_diss_over_pump"] <= 1.05)
        and (p2p["P_diss_lin_abv"] < p2p["P_param_abv"])
        # Dynamic-bath-driven converged parametric ignition (living above threshold, frozen decaying)
        and (p2p["A_slow_live"] > 1.05 * H_TH_PARAM)
        and (p2p["A_slow_frz"] < 0.95 * H_TH_PARAM)
        and (p2p["ign_live_stationarity_err"] < 0.05)
        and (0.95 <= p2p["ign_live_diss_over_pump"] <= 1.05)
        and (p2p["P_diss_lin_ign_live"] < p2p["P_param_ign_live"])
        and (p2p["E_ign_frz_over_init"] < 0.05)
        and (p2p["par_ign_ratio"] > 1000.0)
    )

    H4_pass = bool(
        # Pumped two-tone sum-frequency up-conversion + dynamic-bath-scaled living boost
        (p2m["mix_selectivity"] > 20.0)
        and (p2m["E_mix_live_dyn"] > 1.50 * p2m["E_mix_frz_dyn"])
        and (p2m["E_mix_frz_dyn"] > 0.0)
        # Converged 400-epoch real-time pulsed living-bond CLR memory + 80-epoch relaxation time
        and (p2m["rep_late_drift"] < 0.10)
        and (p2m["dc_late_drift"] < 0.10)
        and (p2m["ds_single_live"] > 0.0)
        and (p2m["rep_vs_single"] > 10.0)
        and (p2m["ds_rep_ss_live"] > 1.20 * p2m["ds_rep_ss_frz"])
        and (p2m["ds_rep_ss_frz"] > 0.0)
        and (0.80 <= p2m["rep_vs_dc"] <= 1.20)
        and (p2m["tau_mem_live"] > p2m["tau_mem_frz"])
        and (p2m["tau_mem_frz"] > 0.0)
    )

    return {
        "H1_p1_continuous_q_power_reduction_and_coherent_array": H1_pass,
        "H2_p1_living_self_detuning_and_phase_locked_recovery": H2_pass,
        "H3_p2_dynamic_bath_gain_bandwidth_and_converged_parametric_ignition": H3_pass,
        "H4_p2_pumped_sum_frequency_mixing_and_converged_pulsed_clr_memory": H4_pass,
    }


# ============================================================================
# PER-WORLD WORKER (N INDEPENDENT LIVING 3D LEBEDEV-26 WORLDS)
# ============================================================================
def run_single_block(args: tuple[int, int]) -> dict[str, Any]:
    blk, namespace = args
    L = L_BOX
    N = L ** 3
    p0_zero = np.zeros(N, dtype=np.float64)

    # 1. CRN-paired Living (freeze_K=0) vs Open-Loop Frozen-K (freeze_K=1) equilibrium baths
    beta_zero = np.full(N, BETA_AMB, dtype=np.float64)
    beta_cool = np.full(N, BETA_AMB + DBETA_COOL_CAV, dtype=np.float64)

    k0_z, k1_z = eng.make_cb16_key(namespace, 1, blk, 0)
    k0_c, k1_c = eng.make_cb16_key(namespace, 2, blk, 0)

    b_zero_live = eng.run_bath(L, beta_zero, K_INIT3_REF, ETA_DT, N_THERM, N_PROD, 0, k0_z, k1_z)
    b_zero_frz  = eng.run_bath(L, beta_zero, K_INIT3_REF, ETA_DT, N_THERM, N_PROD, 1, k0_z, k1_z)
    b_cool_live = eng.run_bath(L, beta_cool, K_INIT3_REF, ETA_DT, N_THERM, N_PROD, 0, k0_c, k1_c)
    b_cool_frz  = eng.run_bath(L, beta_cool, K_INIT3_REF, ETA_DT, N_THERM, N_PROD, 1, k0_c, k1_c)

    s_z_live = float(np.mean(b_zero_live["s_site"]))
    s_z_frz  = float(np.mean(b_zero_frz["s_site"]))
    s_c_live = float(np.mean(b_cool_live["s_site"]))
    s_c_frz  = float(np.mean(b_cool_frz["s_site"]))

    ds_cool_live = s_c_live - s_z_live
    ds_cool_frz  = s_c_frz - s_z_frz
    chi_s_live = ds_cool_live / DBETA_COOL_CAV
    chi_s_frz  = ds_cool_frz / DBETA_COOL_CAV
    R_chi = chi_s_live / max(chi_s_frz, 1e-12)

    w_vac_live  = eng.eval_rayleigh_omega(L, b_zero_live["s_edge"], b_zero_live["s_site"], M_TARGET)
    w_vac_frz   = eng.eval_rayleigh_omega(L, b_zero_frz["s_edge"], b_zero_frz["s_site"], M_TARGET)
    w_cool_live = eng.eval_rayleigh_omega(L, b_cool_live["s_edge"], b_cool_live["s_site"], M_TARGET)
    w_cool_frz  = eng.eval_rayleigh_omega(L, b_cool_frz["s_edge"], b_cool_frz["s_site"], M_TARGET)

    dw_live = w_cool_live - w_vac_live
    dw_frz  = w_cool_frz - w_vac_frz

    fl_errs = []

    # ------------------------------------------------------------------------
    # PILLAR 1A: Matched-energy resonant Q-sweep (Q=10, 40, 120) + controls
    # ------------------------------------------------------------------------
    f_q10  = build_cos_mode_field(L, M_TARGET, F_REF_MATCHED / Q_LOW)
    f_q40  = build_cos_mode_field(L, M_TARGET, F_REF_MATCHED / Q_MID)
    f_q120 = build_cos_mode_field(L, M_TARGET, F_REF_MATCHED / Q_HIGH)

    r_q10 = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_LOW, 0.0, DT_PDE, STEPS_Q10, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_q10, omega_d=w_vac_live,
    )
    r_q40 = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_MID, 0.0, DT_PDE, STEPS_Q40, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_q40, omega_d=w_vac_live,
    )
    r_q120 = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_HIGH, 0.0, DT_PDE, STEPS_Q120, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_q120, omega_d=w_vac_live,
    )
    r_q40_off = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_MID, 0.0, DT_PDE, STEPS_Q40, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_q40, omega_d=1.35 * w_vac_live,
    )
    # 4-draw averaged temporal phase-scrambled control (genuine broadband incoherence, low tail variance)
    scram_Es = []
    for sd in range(N_SCRAM_DRAWS_Q40):
        k0_sc, k1_sc = eng.make_cb16_key(namespace, 10, blk, sd)
        r_sc = eng.run_cavity_pde(
            L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
            w_vac_live / Q_MID, 0.0, DT_PDE, STEPS_Q40, N_SS_WIN, M_TARGET, w_vac_live,
            drive_mode=2, f_spatial=f_q40, omega_d=w_vac_live,
            scramble_period=SCRAMBLE_PERIOD_Q40, k0=k0_sc, k1=k1_sc,
        )
        scram_Es.append(r_sc["E_ss"])
        fl_errs.append(r_sc["first_law_rel_err"])
    E_q40_scram_mean = float(np.mean(scram_Es))
    for rr in [r_q10, r_q40, r_q120, r_q40_off]:
        fl_errs.append(rr["first_law_rel_err"])

    # Energy-normalized Q-scaling exponent alpha_E (ideal = 1.000)
    pe10 = r_q10["P_in_ss"] / max(r_q10["E_ss"], 1e-30)
    pe120 = r_q120["P_in_ss"] / max(r_q120["E_ss"], 1e-30)
    q_scaling_alpha_E = math.log(pe10 / max(pe120, 1e-30)) / math.log(Q_HIGH / Q_LOW)

    # ------------------------------------------------------------------------
    # PILLAR 1B: 8-emitter pure spatial CW phased array (equal-amp & equal-power)
    # ------------------------------------------------------------------------
    e_idx, e_amp, e_phi_coh = build_emitter_geometry(L)
    r_arr_coh = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_ARRAY, 0.0, DT_PDE, STEPS_ARRAY, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=3, omega_d=w_vac_live,
        emit_idx=e_idx, emit_amp=e_amp, emit_phase=e_phi_coh, incoh_emit=0,
    )
    fl_errs.append(r_arr_coh["first_law_rel_err"])
    rng_arr = np.random.default_rng((namespace << 16) ^ (11 << 8) ^ blk)
    incoh_mode_list, incoh_pin_list, incoh_mode_per_w_list = [], [], []
    for _ in range(N_INCOH_DRAWS):
        phi_rand = rng_arr.uniform(0.0, 2.0 * math.pi, size=N_EMIT)
        r_ai = eng.run_cavity_pde(
            L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
            w_vac_live / Q_ARRAY, 0.0, DT_PDE, STEPS_ARRAY, N_SS_WIN, M_TARGET, w_vac_live,
            drive_mode=3, omega_d=w_vac_live,
            emit_idx=e_idx, emit_amp=e_amp, emit_phase=phi_rand, incoh_emit=0,
        )
        incoh_mode_list.append(r_ai["E_mode_ss"])
        incoh_pin_list.append(r_ai["P_in_ss"])
        incoh_mode_per_w_list.append(r_ai["E_mode_ss"] / max(r_ai["P_in_ss"], 1e-30))
        fl_errs.append(r_ai["first_law_rel_err"])
    E_arr_incoh_mean = float(np.mean(incoh_mode_list))
    P_arr_incoh_mean = float(np.mean(incoh_pin_list))
    arr_coh_ratio_eq_amp = r_arr_coh["E_mode_ss"] / max(E_arr_incoh_mean, 1e-30)
    coh_mode_per_w = r_arr_coh["E_mode_ss"] / max(r_arr_coh["P_in_ss"], 1e-30)
    incoh_mode_per_w_mean = float(np.mean(incoh_mode_per_w_list))
    arr_focus_ratio_eq_pow = coh_mode_per_w / max(incoh_mode_per_w_mean, 1e-30)
    arr_coh_mode_per_w_over_q_w = coh_mode_per_w / (Q_ARRAY / w_vac_live)
    q40_u_over_p_rel_err = abs((r_q40["E_ss"] / max(r_q40["P_in_ss"], 1e-30)) - (Q_MID / w_vac_live)) / (Q_MID / w_vac_live)

    # ------------------------------------------------------------------------
    # PILLAR 1C: Living static self-detuning vs phase-locked frequency tracking
    # ------------------------------------------------------------------------
    f_trk = build_cos_mode_field(L, M_TARGET, F_REF_MATCHED / Q_TRACK)
    r_trk_vac = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_TRACK, 0.0, DT_PDE, STEPS_TRACK, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_trk, omega_d=w_vac_live,
    )
    r_trk_untrk_live = eng.run_cavity_pde(
        L, b_cool_live["s_edge"], b_cool_live["s_site"], p0_zero, p0_zero,
        w_cool_live / Q_TRACK, 0.0, DT_PDE, STEPS_TRACK, N_SS_WIN, M_TARGET, w_cool_live,
        drive_mode=1, f_spatial=f_trk, omega_d=w_vac_live,
    )
    r_trk_untrk_frz = eng.run_cavity_pde(
        L, b_cool_frz["s_edge"], b_cool_frz["s_site"], p0_zero, p0_zero,
        w_cool_frz / Q_TRACK, 0.0, DT_PDE, STEPS_TRACK, N_SS_WIN, M_TARGET, w_cool_frz,
        drive_mode=1, f_spatial=f_trk, omega_d=w_vac_frz,
    )
    r_trk_locked_live = eng.run_cavity_pde(
        L, b_cool_live["s_edge"], b_cool_live["s_site"], p0_zero, p0_zero,
        w_cool_live / Q_TRACK, 0.0, DT_PDE, STEPS_TRACK, N_SS_WIN, M_TARGET, w_cool_live,
        drive_mode=1, f_spatial=f_trk, omega_d=w_cool_live,
    )
    r_trk_locked_frz = eng.run_cavity_pde(
        L, b_cool_frz["s_edge"], b_cool_frz["s_site"], p0_zero, p0_zero,
        w_cool_frz / Q_TRACK, 0.0, DT_PDE, STEPS_TRACK, N_SS_WIN, M_TARGET, w_cool_frz,
        drive_mode=1, f_spatial=f_trk, omega_d=w_cool_frz,
    )
    for rr in [r_trk_vac, r_trk_untrk_live, r_trk_untrk_frz, r_trk_locked_live, r_trk_locked_frz]:
        fl_errs.append(rr["first_law_rel_err"])

    # ------------------------------------------------------------------------
    # PILLAR 2A: Real-time sinusoidal 3D living bath transfer function & converged 2*omega ignition
    # ------------------------------------------------------------------------
    db_unif = np.full(N, DBETA_OSC_DYN, dtype=np.float64)
    mask_all = np.ones(N, dtype=np.int32)
    ep_slow = np.arange(P_OSC_SLOW * N_CYC_SLOW, dtype=np.float64)
    sched_slow = np.cos(2.0 * math.pi * ep_slow / float(P_OSC_SLOW))
    ep_fast = np.arange(P_OSC_FAST * N_CYC_FAST, dtype=np.float64)
    sched_fast = np.cos(2.0 * math.pi * ep_fast / float(P_OSC_FAST))

    k0_ds, k1_ds = eng.make_cb16_key(namespace, 18, blk, 0)
    k0_df, k1_df = eng.make_cb16_key(namespace, 19, blk, 0)
    dyn_slow_live = eng.run_pulsed_clr_memory(L, BETA_AMB, db_unif, mask_all, sched_slow, K_INIT3_REF, ETA_DT, N_THERM, 0, k0_ds, k1_ds)
    dyn_slow_frz  = eng.run_pulsed_clr_memory(L, BETA_AMB, db_unif, mask_all, sched_slow, K_INIT3_REF, ETA_DT, N_THERM, 1, k0_ds, k1_ds)
    dyn_fast_live = eng.run_pulsed_clr_memory(L, BETA_AMB, db_unif, mask_all, sched_fast, K_INIT3_REF, ETA_DT, N_THERM, 0, k0_df, k1_df)
    dyn_fast_frz  = eng.run_pulsed_clr_memory(L, BETA_AMB, db_unif, mask_all, sched_fast, K_INIT3_REF, ETA_DT, N_THERM, 1, k0_df, k1_df)

    A_slow_live, phi_slow_live = demodulate_fundamental(dyn_slow_live["s_core_ts"], P_OSC_SLOW, drop_cycles=1)
    A_slow_frz,  phi_slow_frz  = demodulate_fundamental(dyn_slow_frz["s_core_ts"],  P_OSC_SLOW, drop_cycles=1)
    A_fast_live, phi_fast_live = demodulate_fundamental(dyn_fast_live["s_core_ts"], P_OSC_FAST, drop_cycles=1)
    A_fast_frz,  phi_fast_frz  = demodulate_fundamental(dyn_fast_frz["s_core_ts"],  P_OSC_FAST, drop_cycles=1)
    R_dyn_slow = A_slow_live / max(A_slow_frz, 1e-12)
    R_dyn_fast = A_fast_live / max(A_fast_frz, 1e-12)

    h_seed = build_broadband_seed(L, (namespace << 16) ^ (20 << 8) ^ blk, SEED_RMS_PARAM)
    r_seed_chk = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], h_seed, p0_zero,
        0.0, 0.0, DT_PDE, 1, 1, M_TARGET, w_vac_live,
    )
    seed_shell_purity = r_seed_chk["shell_purity_ss"]

    r_par_sub = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], h_seed, p0_zero,
        w_vac_live / Q_PARAM, BETA_SAT_PARAM, DT_PDE, STEPS_PARAM, N_SS_WIN, M_TARGET, w_vac_live,
        param_mode=1, h_p=H_PARAM_SUB, omega_p=2.0 * w_vac_live,
    )
    r_par_abv = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], h_seed, p0_zero,
        w_vac_live / Q_PARAM, BETA_SAT_PARAM, DT_PDE, STEPS_PARAM, N_SS_WIN_IGN, M_TARGET, w_vac_live,
        param_mode=1, h_p=H_PARAM_ABOVE, omega_p=2.0 * w_vac_live,
    )
    r_par_off = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], h_seed, p0_zero,
        w_vac_live / Q_PARAM, BETA_SAT_PARAM, DT_PDE, STEPS_PARAM, N_SS_WIN, M_TARGET, w_vac_live,
        param_mode=1, h_p=H_PARAM_ABOVE, omega_p=W_PARAM_OFF_FRAC * w_vac_live,
    )
    k0_ps, k1_ps = eng.make_cb16_key(namespace, 21, blk, 0)
    r_par_scram = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], h_seed, p0_zero,
        w_vac_live / Q_PARAM, BETA_SAT_PARAM, DT_PDE, STEPS_PARAM, N_SS_WIN, M_TARGET, w_vac_live,
        param_mode=2, h_p=H_PARAM_ABOVE, omega_p=2.0 * w_vac_live,
        scramble_period=100, k0=k0_ps, k1=k1_ps,
    )
    # Dynamic-bath-driven stiffness-channel parametric ignition (using measured A_slow_live / A_slow_frz!)
    r_par_ign_live = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], h_seed, p0_zero,
        w_vac_live / Q_PARAM, BETA_SAT_PARAM, DT_PDE, STEPS_PARAM_IGN, N_SS_WIN_IGN, M_TARGET, w_vac_live,
        param_mode=1, h_p=A_slow_live, omega_p=2.0 * w_vac_live,
    )
    r_par_ign_frz = eng.run_cavity_pde(
        L, b_zero_frz["s_edge"], b_zero_frz["s_site"], h_seed, p0_zero,
        w_vac_frz / Q_PARAM, BETA_SAT_PARAM, DT_PDE, STEPS_PARAM_IGN, N_SS_WIN_IGN, M_TARGET, w_vac_frz,
        param_mode=1, h_p=A_slow_frz, omega_p=2.0 * w_vac_frz,
    )
    for rr in [r_par_sub, r_par_abv, r_par_off, r_par_scram, r_par_ign_live, r_par_ign_frz]:
        fl_errs.append(rr["first_law_rel_err"])

    # ------------------------------------------------------------------------
    # PILLAR 2B: Pumped two-tone sum-frequency up-conversion (w1 + w2 = w_live)
    # ------------------------------------------------------------------------
    f_t1 = build_cos_mode_field(L, M_TONE1, F_TONE1)
    mod_t2 = eng.build_two_tone_bond_modulation(L, M_TONE2)

    r_mix_match = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_MIX, 0.0, DT_PDE, STEPS_MIX, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_t1, omega_d=W1_FRAC * w_vac_live,
        param_mode=3, mod_bond_spatial=mod_t2, h_p=H_TONE2_FIXED, omega_p=W2_FRAC * w_vac_live,
    )
    r_mix_t1_only = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_MIX, 0.0, DT_PDE, STEPS_MIX, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_t1, omega_d=W1_FRAC * w_vac_live,
    )
    # Tone-2-only control seeded with small broadband noise h_seed (non-trivial null control!)
    r_mix_t2_only = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], h_seed, p0_zero,
        w_vac_live / Q_MIX, 0.0, DT_PDE, STEPS_MIX, N_SS_WIN, M_TARGET, w_vac_live,
        param_mode=3, mod_bond_spatial=mod_t2, h_p=H_TONE2_FIXED, omega_p=W2_FRAC * w_vac_live,
    )
    r_mix_detuned = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_MIX, 0.0, DT_PDE, STEPS_MIX, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_t1, omega_d=W1_DET_FRAC * w_vac_live,
        param_mode=3, mod_bond_spatial=mod_t2, h_p=H_TONE2_FIXED, omega_p=W2_DET_FRAC * w_vac_live,
    )
    # Dynamic-bath-scaled living vs open-loop frozen-K Tone-2 modulation
    h_t2_live_dyn = TONE2_DYN_SCALE * A_slow_live
    h_t2_frz_dyn  = TONE2_DYN_SCALE * A_slow_frz
    r_mix_live_dyn = eng.run_cavity_pde(
        L, b_zero_live["s_edge"], b_zero_live["s_site"], p0_zero, p0_zero,
        w_vac_live / Q_MIX, 0.0, DT_PDE, STEPS_MIX, N_SS_WIN, M_TARGET, w_vac_live,
        drive_mode=1, f_spatial=f_t1, omega_d=W1_FRAC * w_vac_live,
        param_mode=3, mod_bond_spatial=mod_t2, h_p=h_t2_live_dyn, omega_p=W2_FRAC * w_vac_live,
    )
    r_mix_frz_dyn = eng.run_cavity_pde(
        L, b_zero_frz["s_edge"], b_zero_frz["s_site"], p0_zero, p0_zero,
        w_vac_frz / Q_MIX, 0.0, DT_PDE, STEPS_MIX, N_SS_WIN, M_TARGET, w_vac_frz,
        drive_mode=1, f_spatial=f_t1, omega_d=W1_FRAC * w_vac_frz,
        param_mode=3, mod_bond_spatial=mod_t2, h_p=h_t2_frz_dyn, omega_p=W2_FRAC * w_vac_frz,
    )
    for rr in [r_mix_match, r_mix_t1_only, r_mix_t2_only, r_mix_detuned, r_mix_live_dyn, r_mix_frz_dyn]:
        fl_errs.append(rr["first_law_rel_err"])
    mix_param_power_share = r_mix_match["P_param_ss"] / max(r_mix_match["P_in_ss"] + r_mix_match["P_param_ss"], 1e-30)

    # ------------------------------------------------------------------------
    # PILLAR 2C: Converged 400-epoch real-time pulsed living-bond CLR memory + 80-epoch free decay
    # ------------------------------------------------------------------------
    db_core, core_mask = build_pulse_core_profile(L, R_PULSE_CORE, DBETA_PULSE)
    sched_zero = np.zeros(N_MEAS_PULSE, dtype=np.float64)
    sched_single = np.zeros(N_MEAS_PULSE, dtype=np.float64)
    sched_single[N_ACTIVE_PULSE - 2:N_ACTIVE_PULSE] = 1.0  # 1 pulse of 2 sweeps ending at ep = 399
    sched_rep = np.zeros(N_MEAS_PULSE, dtype=np.float64)
    for ep in range(N_ACTIVE_PULSE):
        if (ep % 4) in (2, 3):
            sched_rep[ep] = 1.0  # 100 cycles (2 OFF / 2 ON), 100th pulse ends at ep = 399
    sched_dc = np.zeros(N_MEAS_PULSE, dtype=np.float64)
    sched_dc[0:N_ACTIVE_PULSE] = 0.5  # exact 50% equal-mean steady DC drive

    k0_p, k1_p = eng.make_cb16_key(namespace, 30, blk, 0)
    pm_z_l = eng.run_pulsed_clr_memory(L, BETA_AMB, db_core, core_mask, sched_zero, K_INIT3_REF, ETA_DT, N_THERM, 0, k0_p, k1_p)
    pm_s_l = eng.run_pulsed_clr_memory(L, BETA_AMB, db_core, core_mask, sched_single, K_INIT3_REF, ETA_DT, N_THERM, 0, k0_p, k1_p)
    pm_r_l = eng.run_pulsed_clr_memory(L, BETA_AMB, db_core, core_mask, sched_rep, K_INIT3_REF, ETA_DT, N_THERM, 0, k0_p, k1_p)
    pm_d_l = eng.run_pulsed_clr_memory(L, BETA_AMB, db_core, core_mask, sched_dc, K_INIT3_REF, ETA_DT, N_THERM, 0, k0_p, k1_p)

    pm_z_f = eng.run_pulsed_clr_memory(L, BETA_AMB, db_core, core_mask, sched_zero, K_INIT3_REF, ETA_DT, N_THERM, 1, k0_p, k1_p)
    pm_r_f = eng.run_pulsed_clr_memory(L, BETA_AMB, db_core, core_mask, sched_rep, K_INIT3_REF, ETA_DT, N_THERM, 1, k0_p, k1_p)

    ep_end = N_ACTIVE_PULSE - 1
    diff_rep_l = pm_r_l["s_core_ts"] - pm_z_l["s_core_ts"]
    diff_dc_l  = pm_d_l["s_core_ts"] - pm_z_l["s_core_ts"]
    diff_rep_f = pm_r_f["s_core_ts"] - pm_z_f["s_core_ts"]

    ds_single_live = float(pm_s_l["s_core_ts"][ep_end] - pm_z_l["s_core_ts"][ep_end])
    ds_rep_peak_live = float(diff_rep_l[ep_end])
    # Late-window convergence check: [280..340] vs [340..400] (15 full cycles each)
    rep_w1 = float(np.mean(diff_rep_l[280:340]))
    rep_w2 = float(np.mean(diff_rep_l[340:400]))
    dc_w1  = float(np.mean(diff_dc_l[280:340]))
    dc_w2  = float(np.mean(diff_dc_l[340:400]))
    rep_late_drift = abs(rep_w2 - rep_w1) / max(abs(rep_w2), 1e-12)
    dc_late_drift  = abs(dc_w2 - dc_w1) / max(abs(dc_w2), 1e-12)
    ds_rep_ss_live = rep_w2
    ds_dc_ss_live  = dc_w2
    ds_rep_ss_frz  = float(np.mean(diff_rep_f[340:400]))
    # Integrated free-decay memory relaxation time tau_mem = sum_{t=0..79} diff(t) / ds_ss [epochs]
    mem_tail_live = float(np.sum(diff_rep_l[N_ACTIVE_PULSE:N_MEAS_PULSE]))
    mem_tail_frz  = float(np.sum(diff_rep_f[N_ACTIVE_PULSE:N_MEAS_PULSE]))
    tau_mem_live = mem_tail_live / max(ds_rep_ss_live, 1e-12)
    tau_mem_frz  = mem_tail_frz / max(ds_rep_ss_frz, 1e-12)

    # Bath health aggregation across ALL equilibrium, sinusoidal dynamic, and pulsed baths
    all_baths = [b_zero_live, b_zero_frz, b_cool_live, b_cool_frz]
    all_sched = [dyn_slow_live, dyn_slow_frz, dyn_fast_live, dyn_fast_frz,
                 pm_z_l, pm_s_l, pm_r_l, pm_d_l, pm_z_f, pm_r_f]
    min_K_blk = min(min(b["min_K"] for b in all_baths), min(p["min_K"] for p in all_sched))
    max_K_blk = max(max(b["max_K"] for b in all_baths), max(p["max_K"] for p in all_sched))
    max_ne_blk = max(max(b["max_ne"] for b in all_baths), max(p["max_ne"] for p in all_sched))
    max_bath_fl = max(b["first_law_err"] for b in all_baths)
    z_live_drift = abs(b_zero_live["K_mean_h2"] - b_zero_live["K_mean_h1"]) / max(b_zero_live["K_mean_h1"], 1e-12)
    z_frz_drift  = abs(b_zero_frz["K_mean_h2"] - b_zero_frz["K_mean_h1"]) / max(b_zero_frz["K_mean_h1"], 1e-12)
    max_wave_fl = max(fl_errs)

    p_ratio_120_10 = r_q120["P_in_ss"] / max(r_q10["P_in_ss"], 1e-30)
    u_ratio_120_10 = r_q120["E_ss"] / max(r_q10["E_ss"], 1e-30)
    u_ratio_40_10  = r_q40["E_ss"] / max(r_q10["E_ss"], 1e-30)
    q10_pbal  = abs(r_q10["P_in_ss"] - r_q10["P_diss_lin_ss"]) / max(r_q10["P_in_ss"], 1e-30)
    q40_pbal  = abs(r_q40["P_in_ss"] - r_q40["P_diss_lin_ss"]) / max(r_q40["P_in_ss"], 1e-30)
    q120_pbal = abs(r_q120["P_in_ss"] - r_q120["P_diss_lin_ss"]) / max(r_q120["P_in_ss"], 1e-30)

    par_tot_diss_over_pump = (r_par_abv["P_diss_lin_ss"] + r_par_abv["P_diss_sat_ss"]) / max(r_par_abv["P_param_ss"], 1e-30)
    abv_stat_err = abs(r_par_abv["E_ss_h2"] - r_par_abv["E_ss_h1"]) / max(r_par_abv["E_ss_h2"], 1e-30)
    ign_live_stat_err = abs(r_par_ign_live["E_ss_h2"] - r_par_ign_live["E_ss_h1"]) / max(r_par_ign_live["E_ss_h2"], 1e-30)
    ign_live_diss_over_pump = (r_par_ign_live["P_diss_lin_ss"] + r_par_ign_live["P_diss_sat_ss"]) / max(r_par_ign_live["P_param_ss"], 1e-30)

    mix_ctrl_max = max(r_mix_t1_only["E_mode_ss"], r_mix_t2_only["E_mode_ss"], r_mix_detuned["E_mode_ss"], 1e-30)

    rec: dict[str, Any] = {
        "block": blk,
        "bath_health": {
            "min_K": min_K_blk, "max_K": max_K_blk, "max_ne": max_ne_blk,
            "max_bath_fl": max_bath_fl, "z_live_drift": z_live_drift, "z_frz_drift": z_frz_drift,
            "max_wave_fl": max_wave_fl,
        },
        "living_susceptibility": {
            "s_zero_live": s_z_live, "s_zero_frz": s_z_frz,
            "s_cool_live": s_c_live, "s_cool_frz": s_c_frz,
            "ds_cool_live": ds_cool_live, "ds_cool_frz": ds_cool_frz,
            "chi_s_live": chi_s_live, "chi_s_frz": chi_s_frz, "R_chi": R_chi,
            "w_vac_live": w_vac_live, "w_vac_frz": w_vac_frz,
            "w_cool_live": w_cool_live, "w_cool_frz": w_cool_frz,
            "dw_live": dw_live, "dw_frz": dw_frz,
        },
        "p1_resonant_q_and_array": {
            "E_q10": r_q10["E_ss"], "E_q40": r_q40["E_ss"], "E_q120": r_q120["E_ss"],
            "P_q10": r_q10["P_in_ss"], "P_q40": r_q40["P_in_ss"], "P_q120": r_q120["P_in_ss"],
            "p_ratio_120_10": p_ratio_120_10,
            "u_ratio_120_10": u_ratio_120_10,
            "u_ratio_40_10": u_ratio_40_10,
            "q_scaling_alpha_E": q_scaling_alpha_E,
            "max_pbal_err": max(q10_pbal, q40_pbal, q120_pbal),
            "E_q40_off": r_q40_off["E_ss"],
            "res_vs_off_q40": r_q40["E_ss"] / max(r_q40_off["E_ss"], 1e-30),
            "E_q40_scram_mean": E_q40_scram_mean,
            "res_vs_scram_q40": r_q40["E_ss"] / max(E_q40_scram_mean, 1e-30),
            "E_arr_coh": r_arr_coh["E_mode_ss"],
            "P_arr_coh": r_arr_coh["P_in_ss"],
            "E_arr_incoh_mean": E_arr_incoh_mean,
            "P_arr_incoh_mean": P_arr_incoh_mean,
            "arr_coh_ratio_eq_amp": arr_coh_ratio_eq_amp,
            "arr_focus_ratio_eq_pow": arr_focus_ratio_eq_pow,
            "arr_coh_mode_per_w_over_q_w": arr_coh_mode_per_w_over_q_w,
            "q40_u_over_p_rel_err": q40_u_over_p_rel_err,
        },
        "p1_living_tracking": {
            "E_vac": r_trk_vac["E_ss"],
            "E_untracked_live": r_trk_untrk_live["E_ss"],
            "E_untracked_frz": r_trk_untrk_frz["E_ss"],
            "E_tracked_live": r_trk_locked_live["E_ss"],
            "E_tracked_frz": r_trk_locked_frz["E_ss"],
            "trk_recovery_ratio": r_trk_locked_live["E_ss"] / max(r_trk_untrk_live["E_ss"], 1e-30),
            "trk_vs_vac_ratio": r_trk_locked_live["E_ss"] / max(r_trk_vac["E_ss"], 1e-30),
        },
        "p2_dynamic_bath_and_parametric_laser": {
            "A_slow_live": A_slow_live, "A_slow_frz": A_slow_frz,
            "phi_slow_live_deg": phi_slow_live, "phi_slow_frz_deg": phi_slow_frz,
            "R_dyn_slow": R_dyn_slow,
            "A_fast_live": A_fast_live, "A_fast_frz": A_fast_frz,
            "phi_fast_live_deg": phi_fast_live, "phi_fast_frz_deg": phi_fast_frz,
            "R_dyn_fast": R_dyn_fast,
            "seed_shell_purity": seed_shell_purity,
            "E_sub": r_par_sub["E_ss"], "E_abv": r_par_abv["E_ss"],
            "E_off": r_par_off["E_ss"], "E_scram": r_par_scram["E_ss"],
            "shell_purity_abv": r_par_abv["shell_purity_ss"],
            "abv_stationarity_err": abv_stat_err,
            "par_gain_sub": r_par_abv["E_ss"] / max(r_par_sub["E_ss"], 1e-30),
            "par_gain_off": r_par_abv["E_ss"] / max(r_par_off["E_ss"], 1e-30),
            "par_gain_scram": r_par_abv["E_ss"] / max(r_par_scram["E_ss"], 1e-30),
            "P_param_abv": r_par_abv["P_param_ss"],
            "P_diss_lin_abv": r_par_abv["P_diss_lin_ss"],
            "P_diss_sat_abv": r_par_abv["P_diss_sat_ss"],
            "par_tot_diss_over_pump": par_tot_diss_over_pump,
            "E_ign_live": r_par_ign_live["E_ss"],
            "E_ign_live_h1": r_par_ign_live["E_ss_h1"],
            "E_ign_live_h2": r_par_ign_live["E_ss_h2"],
            "ign_live_stationarity_err": ign_live_stat_err,
            "P_param_ign_live": r_par_ign_live["P_param_ss"],
            "P_diss_lin_ign_live": r_par_ign_live["P_diss_lin_ss"],
            "P_diss_sat_ign_live": r_par_ign_live["P_diss_sat_ss"],
            "ign_live_diss_over_pump": ign_live_diss_over_pump,
            "E_ign_frz": r_par_ign_frz["E_ss"],
            "E_ign_frz_over_init": r_par_ign_frz["E_final"] / max(r_par_ign_frz["E_init"], 1e-30),
            "par_ign_ratio": r_par_ign_live["E_ss"] / max(r_par_ign_frz["E_ss"], 1e-30),
        },
        "p2_harmonic_mix_and_clr_memory": {
            "E_mix_match": r_mix_match["E_mode_ss"],
            "E_mix_t1_only": r_mix_t1_only["E_mode_ss"],
            "E_mix_t2_only": r_mix_t2_only["E_mode_ss"],
            "E_mix_detuned": r_mix_detuned["E_mode_ss"],
            "mix_selectivity": r_mix_match["E_mode_ss"] / mix_ctrl_max,
            "mix_param_power_share": mix_param_power_share,
            "h_t2_live_dyn": h_t2_live_dyn, "h_t2_frz_dyn": h_t2_frz_dyn,
            "E_mix_live_dyn": r_mix_live_dyn["E_mode_ss"],
            "E_mix_frz_dyn": r_mix_frz_dyn["E_mode_ss"],
            "mix_live_vs_frz_dyn": r_mix_live_dyn["E_mode_ss"] / max(r_mix_frz_dyn["E_mode_ss"], 1e-30),
            "ds_single_live": ds_single_live,
            "ds_rep_peak_live": ds_rep_peak_live,
            "rep_vs_single": ds_rep_peak_live / max(ds_single_live, 1e-12),
            "ds_rep_ss_live": ds_rep_ss_live,
            "ds_dc_ss_live": ds_dc_ss_live,
            "rep_vs_dc": ds_rep_ss_live / max(ds_dc_ss_live, 1e-12),
            "rep_late_drift": rep_late_drift,
            "dc_late_drift": dc_late_drift,
            "ds_rep_ss_frz": ds_rep_ss_frz,
            "rep_live_vs_frz": ds_rep_ss_live / max(ds_rep_ss_frz, 1e-12),
            "mem_tail_live": mem_tail_live,
            "mem_tail_frz": mem_tail_frz,
            "tau_mem_live": tau_mem_live,
            "tau_mem_frz": tau_mem_frz,
        },
        # Unscored conditional projection inputs (NOT part of Holm statistical family)
        "p3_conditional_projection_inputs": {
            "linear_transducer_threshold_power_factor_static": 1.0 / (R_chi ** 2),
            "linear_transducer_threshold_power_factor_dyn_slow": 1.0 / (R_dyn_slow ** 2),
            "linear_transducer_threshold_power_factor_dyn_fast": 1.0 / (R_dyn_fast ** 2),
        },
    }
    rec["predicates"] = evaluate_block_predicates(rec)
    return rec


# ============================================================================
# AGGREGATION, HOLM-BONFERRONI (M = 4) & EXACT SUMMARY RECOMPUTATION
# ============================================================================
def recompute_summary_from_blocks(stage99: dict[str, Any], blocks: list[dict[str, Any]]) -> dict[str, Any]:
    n_blk = len(blocks)

    max_bath_fl = max(b["bath_health"]["max_bath_fl"] for b in blocks)
    max_z_drift = max(max(b["bath_health"]["z_live_drift"], b["bath_health"]["z_frz_drift"]) for b in blocks)
    g0_fl_ok = (max_bath_fl < 1e-6) and (max_z_drift < 0.010)

    min_K_all = min(b["bath_health"]["min_K"] for b in blocks)
    max_K_all = max(b["bath_health"]["max_K"] for b in blocks)
    max_ne_all = max(b["bath_health"]["max_ne"] for b in blocks)
    g0_bath_ok = (min_K_all > 2.0) and (max_K_all < 15.0) and (max_ne_all < 1e-12)

    max_wave_fl = max(b["bath_health"]["max_wave_fl"] for b in blocks)
    g0_wave_fl_ok = (max_wave_fl < 0.02)

    g0_gates = {
        "g0_wood_s3_sampler": bool(stage99["g0_wood_s3_sampler"]["pass"]),
        "g0_u_clr_quadrature": bool(stage99["g0_u_clr_quadrature"]["pass"]),
        "g0_isotropic_leb26_laplacian_and_conservation": bool(stage99["g0_isotropic_leb26_laplacian_and_conservation"]["pass"]),
        "g0_analytic_q_scaling_and_coherent_array": bool(stage99["g0_analytic_q_scaling_and_coherent_array"]["pass"]),
        "g0_analytic_parametric_threshold_and_manley_rowe": bool(stage99["g0_analytic_parametric_threshold_and_manley_rowe"]["pass"]),
        "g0_deterministic_si_energy_walls_and_cryo_budget": bool(stage99["g0_deterministic_si_energy_walls_and_cryo_budget"]["pass"]),
        "g0_first_law_and_equilibration": bool(g0_fl_ok),
        "g0_living_bath_collapse_free": bool(g0_bath_ok),
        "g0_per_block_wave_energy_conservation": bool(g0_wave_fl_ok),
    }

    # Re-evaluate EVERY block predicate from archived raw metrics (zero trust in cached booleans!)
    re_preds = [evaluate_block_predicates(b) for b in blocks]

    raw_list = []
    for hk in HYP_KEYS:
        k = sum(1 for p in re_preds if p[hk])
        p_raw = float(binomtest(k, n_blk, 0.5, alternative="greater").pvalue)
        raw_list.append((hk, k, p_raw))

    order = sorted(range(len(raw_list)), key=lambda i: raw_list[i][2])
    m_tot = len(raw_list)
    p_holm_map: dict[str, float] = {}
    running_max = 0.0
    for rank, idx in enumerate(order):
        hk, _, p_raw = raw_list[idx]
        adj = min(1.0, p_raw * (m_tot - rank))
        running_max = max(running_max, adj)
        p_holm_map[hk] = running_max

    hypotheses: dict[str, Any] = {}
    for hk, k, p_raw in raw_list:
        ph = p_holm_map[hk]
        hypotheses[hk] = {
            "k": k, "n": n_blk, "p_raw": p_raw, "p_holm": ph,
            "pass": bool(ph < 0.05),
        }

    def mean_path(sec: str, key: str) -> float:
        return float(np.mean([b[sec][key] for b in blocks]))

    descriptive_means = {
        "R_chi_static_mean": mean_path("living_susceptibility", "R_chi"),
        "chi_s_live_mean": mean_path("living_susceptibility", "chi_s_live"),
        "chi_s_frz_mean": mean_path("living_susceptibility", "chi_s_frz"),
        "p_ratio_120_10_mean": mean_path("p1_resonant_q_and_array", "p_ratio_120_10"),
        "q_scaling_alpha_E_mean": mean_path("p1_resonant_q_and_array", "q_scaling_alpha_E"),
        "res_vs_off_q40_mean": mean_path("p1_resonant_q_and_array", "res_vs_off_q40"),
        "res_vs_scram_q40_mean": mean_path("p1_resonant_q_and_array", "res_vs_scram_q40"),
        "arr_coh_ratio_eq_amp_mean": mean_path("p1_resonant_q_and_array", "arr_coh_ratio_eq_amp"),
        "arr_focus_ratio_eq_pow_mean": mean_path("p1_resonant_q_and_array", "arr_focus_ratio_eq_pow"),
        "P_arr_coh_over_incoh_mean": float(np.mean([
            b["p1_resonant_q_and_array"]["P_arr_coh"] / max(b["p1_resonant_q_and_array"]["P_arr_incoh_mean"], 1e-30)
            for b in blocks
        ])),
        "trk_recovery_ratio_mean": mean_path("p1_living_tracking", "trk_recovery_ratio"),
        "A_slow_live_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "A_slow_live"),
        "A_slow_frz_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "A_slow_frz"),
        "phi_slow_live_deg_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "phi_slow_live_deg"),
        "phi_slow_frz_deg_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "phi_slow_frz_deg"),
        "R_dyn_slow_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "R_dyn_slow"),
        "A_fast_live_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "A_fast_live"),
        "R_dyn_fast_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "R_dyn_fast"),
        "par_gain_sub_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "par_gain_sub"),
        "shell_purity_abv_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "shell_purity_abv"),
        "par_tot_diss_over_pump_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "par_tot_diss_over_pump"),
        "E_ign_live_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "E_ign_live"),
        "ign_live_stationarity_err_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "ign_live_stationarity_err"),
        "ign_live_diss_over_pump_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "ign_live_diss_over_pump"),
        "par_ign_ratio_mean": mean_path("p2_dynamic_bath_and_parametric_laser", "par_ign_ratio"),
        "mix_selectivity_mean": mean_path("p2_harmonic_mix_and_clr_memory", "mix_selectivity"),
        "mix_param_power_share_mean": mean_path("p2_harmonic_mix_and_clr_memory", "mix_param_power_share"),
        "mix_live_vs_frz_dyn_mean": mean_path("p2_harmonic_mix_and_clr_memory", "mix_live_vs_frz_dyn"),
        "rep_vs_single_mean": mean_path("p2_harmonic_mix_and_clr_memory", "rep_vs_single"),
        "rep_vs_dc_mean": mean_path("p2_harmonic_mix_and_clr_memory", "rep_vs_dc"),
        "rep_late_drift_mean": mean_path("p2_harmonic_mix_and_clr_memory", "rep_late_drift"),
        "dc_late_drift_mean": mean_path("p2_harmonic_mix_and_clr_memory", "dc_late_drift"),
        "rep_live_vs_frz_mean": mean_path("p2_harmonic_mix_and_clr_memory", "rep_live_vs_frz"),
        "tau_mem_live_mean": mean_path("p2_harmonic_mix_and_clr_memory", "tau_mem_live"),
        "tau_mem_frz_mean": mean_path("p2_harmonic_mix_and_clr_memory", "tau_mem_frz"),
        "cond_threshold_power_factor_dyn_slow_mean": mean_path(
            "p3_conditional_projection_inputs", "linear_transducer_threshold_power_factor_dyn_slow"
        ),
        "cond_threshold_power_factor_dyn_fast_mean": mean_path(
            "p3_conditional_projection_inputs", "linear_transducer_threshold_power_factor_dyn_fast"
        ),
        "max_bath_fl": max_bath_fl,
        "max_z_drift": max_z_drift,
        "min_K_all": min_K_all,
        "max_K_all": max_K_all,
        "max_ne_all": max_ne_all,
        "max_wave_fl": max_wave_fl,
    }

    # Unscored Pillar 3 conditional projection summary (explicitly NOT a scored verdict)
    si_det = stage99["g0_deterministic_si_energy_walls_and_cryo_budget"]["si_projection"]
    conditional_p3_projection = {
        "scored": False,
        "status": "CONDITIONAL_PROJECTION",
        "macro_1g_1m3_U_min_J": si_det["macro_1g_1m3"]["U_min_J"],
        "srf_1L_quench_safe_Bpk_0p15T_U_em_J": si_det["bench_1L_srf_vs_cu"]["U_em_srf_J"],
        "srf_1L_P_rf_W": si_det["bench_1L_srf_vs_cu"]["P_rf_srf_W"],
        "srf_1L_P_wall_W": si_det["bench_1L_srf_vs_cu"]["P_wall_srf_W"],
        "srf_vs_cu_ideal_wallplug_gain": si_det["bench_1L_srf_vs_cu"]["srf_vs_cu_wallplug_gain"],
        "optimistic_eta_floor_torsion_srf": si_det["bench_1L_srf_vs_cu"]["eta_floor_torsion_srf"],
        "measured_alpha_E_mean": descriptive_means["q_scaling_alpha_E_mean"],
        "measured_R_dyn_slow_mean": descriptive_means["R_dyn_slow_mean"],
        "measured_R_dyn_fast_mean": descriptive_means["R_dyn_fast_mean"],
        "cond_linear_transducer_power_factor_passband": descriptive_means["cond_threshold_power_factor_dyn_slow_mean"],
        "cond_linear_transducer_power_factor_stopband": descriptive_means["cond_threshold_power_factor_dyn_fast_mean"],
    }

    finite_ok = all_finite_recursive({
        "stage99": stage99, "blocks": blocks, "hypotheses": hypotheses,
        "descriptive_means": descriptive_means, "conditional_p3_projection": conditional_p3_projection,
    })
    g0_gates["g0_all_finite"] = bool(finite_ok)
    g0_all_pass = all(g0_gates.values())

    verdicts = {
        "G0_global": "PASS" if g0_all_pass else "FAIL",
        "V1_p1_resonant_q_buildup_coherent_array_and_living_tracking": (
            "PASS" if (
                g0_all_pass
                and hypotheses["H1_p1_continuous_q_power_reduction_and_coherent_array"]["pass"]
                and hypotheses["H2_p1_living_self_detuning_and_phase_locked_recovery"]["pass"]
            ) else "FAIL"
        ),
        "V2_p2_dynamic_bath_parametric_ignition_harmonic_mixing_and_clr_memory": (
            "PASS" if (
                g0_all_pass
                and hypotheses["H3_p2_dynamic_bath_gain_bandwidth_and_converged_parametric_ignition"]["pass"]
                and hypotheses["H4_p2_pumped_sum_frequency_mixing_and_converged_pulsed_clr_memory"]["pass"]
            ) else "FAIL"
        ),
        "P3_conditional_si_energy_and_hardware_projection": "CONDITIONAL_PROJECTION",
    }

    return {
        "g0_gates": g0_gates,
        "hypotheses": hypotheses,
        "verdicts": verdicts,
        "descriptive_means": descriptive_means,
        "conditional_p3_projection": conditional_p3_projection,
        "recomputed_block_predicates": re_preds,
    }


# ============================================================================
# CLI DRIVER (--rehearsal, --confirmatory, --audit-only)
# ============================================================================
def run_campaign(mode: str, out_dir: Path, workers: int, require_clean_git: bool) -> int:
    t0 = time.time()
    head, is_clean = git_info()
    # Confirmatory runs ALWAYS enforce clean Git automatically
    must_be_clean = require_clean_git or (mode == "confirmatory")
    if must_be_clean and not is_clean:
        print(f"ERROR: git working tree in {HERE} is dirty (clean Git required).", file=sys.stderr)
        return 2

    digests, bundle_sha = compute_bundle_digests()
    out_dir.mkdir(parents=True, exist_ok=True)
    namespace = eng.CB16_REH_NS if mode == "rehearsal" else eng.CB16_NS
    n_blocks = 4 if mode == "rehearsal" else 16

    print(f"CB-016 ({SCHEMA_VERSION}) mode={mode} N={n_blocks} ns=0x{namespace:08X} workers={workers}")
    print(f"git_head={head} clean={is_clean} bundle_sha={bundle_sha[:16]}... c99_sha={eng.get_c99_sha256()[:16]}...")

    eng.get_cb16_lib()

    stage99 = run_stage99_deterministic(namespace)
    write_json_with_sidecar(out_dir / "stage99_deterministic.json", stage99)
    print(f"stage99 done in {time.time() - t0:.1f}s")

    blocks: list[dict[str, Any]] = []
    if workers > 1:
        with ProcessPoolExecutor(max_workers=workers) as ex:
            for res in ex.map(run_single_block, [(b, namespace) for b in range(1, n_blocks + 1)]):
                blocks.append(res)
                b_id = res["block"]
                write_json_with_sidecar(out_dir / f"block_{b_id:02d}.json", res)
                if mode == "rehearsal":
                    passed = sum(1 for v in res["predicates"].values() if v)
                    rd = res["p2_dynamic_bath_and_parametric_laser"]["R_dyn_slow"]
                    print(f"  block {b_id:02d}/{n_blocks} done ({time.time() - t0:.1f}s) preds={passed}/4 R_dyn_slow={rd:.3f}")
                else:
                    print(f"  block {b_id:02d}/{n_blocks} archived ({time.time() - t0:.1f}s)")
    else:
        for b in range(1, n_blocks + 1):
            res = run_single_block((b, namespace))
            blocks.append(res)
            write_json_with_sidecar(out_dir / f"block_{b:02d}.json", res)
            if mode == "rehearsal":
                passed = sum(1 for v in res["predicates"].values() if v)
                rd = res["p2_dynamic_bath_and_parametric_laser"]["R_dyn_slow"]
                print(f"  block {b:02d}/{n_blocks} done ({time.time() - t0:.1f}s) preds={passed}/4 R_dyn_slow={rd:.3f}")
            else:
                print(f"  block {b:02d}/{n_blocks} archived ({time.time() - t0:.1f}s)")

    blocks.sort(key=lambda r: r["block"])
    agg = recompute_summary_from_blocks(stage99, blocks)

    summary = {
        "schema_version": SCHEMA_VERSION,
        "mode": mode,
        "n_blocks": n_blocks,
        "namespace": f"0x{namespace:08X}",
        "git_head": head,
        "git_clean": is_clean,
        "environment": env_metadata(),
        "bundle_digests": digests,
        "pre_run_bundle_sha256": bundle_sha,
        "c99_source_sha256": eng.get_c99_sha256(),
        "elapsed_sec": round(time.time() - t0, 2),
        "g0_gates": agg["g0_gates"],
        "hypotheses": agg["hypotheses"],
        "verdicts": agg["verdicts"],
        "descriptive_means": agg["descriptive_means"],
        "conditional_p3_projection": agg["conditional_p3_projection"],
    }
    write_json_with_sidecar(out_dir / "summary.json", summary)

    print("\n=== CB-016 SUMMARY ===")
    g0_pass_n = sum(1 for v in agg["g0_gates"].values() if v)
    print(f"G0_global: {agg['verdicts']['G0_global']} ({g0_pass_n}/{len(agg['g0_gates'])})")
    for k, v in agg["g0_gates"].items():
        if not v:
            print(f"  [G0 FAIL] {k}")
    for hk in HYP_KEYS:
        h = agg["hypotheses"][hk]
        print(f"  {hk}: {h['k']}/{h['n']} p_raw={h['p_raw']:.4g} p_holm={h['p_holm']:.4g} pass={h['pass']}")
    for vk, vv in agg["verdicts"].items():
        print(f"  VERDICT {vk}: {vv}")
    return 0


def run_audit(out_dir: Path, require_clean_git: bool) -> int:
    head, is_clean = git_info()
    if require_clean_git and not is_clean:
        print(f"AUDIT FAIL: git tree in {HERE} is dirty.", file=sys.stderr)
        return 2

    summary_path = out_dir / "summary.json"
    stage99_path = out_dir / "stage99_deterministic.json"
    ok_s, _ = verify_json_sidecar(summary_path)
    ok_99, _ = verify_json_sidecar(stage99_path)
    if not ok_s or not ok_99:
        print("AUDIT FAIL: missing or corrupted summary/stage99 sidecar.", file=sys.stderr)
        return 1

    summary = json.loads(summary_path.read_text(encoding="utf-8"))
    stage99 = json.loads(stage99_path.read_text(encoding="utf-8"))
    n_blocks = int(summary["n_blocks"])
    blocks = []
    for b in range(1, n_blocks + 1):
        bp = out_dir / f"block_{b:02d}.json"
        ok_b, _ = verify_json_sidecar(bp)
        if not ok_b:
            print(f"AUDIT FAIL: block_{b:02d}.json sidecar mismatch.", file=sys.stderr)
            return 1
        blocks.append(json.loads(bp.read_text(encoding="utf-8")))

    _, cur_bundle_sha = compute_bundle_digests()
    if summary.get("pre_run_bundle_sha256") != cur_bundle_sha:
        print("AUDIT FAIL: pre_run_bundle_sha256 does not match current locked bundle.", file=sys.stderr)
        return 1
    if summary.get("c99_source_sha256") != eng.get_c99_sha256():
        print("AUDIT FAIL: c99_source_sha256 mismatch.", file=sys.stderr)
        return 1

    recomp = recompute_summary_from_blocks(stage99, blocks)
    # Verify per-block archived predicates match fresh re-evaluation from raw metrics
    for blk, rp in zip(blocks, recomp["recomputed_block_predicates"]):
        if blk.get("predicates") != rp:
            print(f"AUDIT FAIL: block {blk['block']} archived predicates mismatch fresh evaluation.", file=sys.stderr)
            return 1
    if recomp["g0_gates"] != summary["g0_gates"]:
        print("AUDIT FAIL: recomputed g0_gates mismatch.", file=sys.stderr)
        return 1
    if recomp["hypotheses"] != summary["hypotheses"]:
        print("AUDIT FAIL: recomputed hypotheses mismatch.", file=sys.stderr)
        return 1
    if recomp["verdicts"] != summary["verdicts"]:
        print("AUDIT FAIL: recomputed verdicts mismatch.", file=sys.stderr)
        return 1
    # Verify descriptive_means and conditional_p3_projection match recomputation to < 1e-12
    for key, val in recomp["descriptive_means"].items():
        if key not in summary.get("descriptive_means", {}) or abs(float(summary["descriptive_means"][key]) - float(val)) > 1e-12 * (1.0 + abs(float(val))):
            print(f"AUDIT FAIL: descriptive_means['{key}'] mismatch.", file=sys.stderr)
            return 1
    for key, val in recomp["conditional_p3_projection"].items():
        if isinstance(val, (int, float)) and not isinstance(val, bool):
            if abs(float(summary["conditional_p3_projection"][key]) - float(val)) > 1e-12 * (1.0 + abs(float(val))):
                print(f"AUDIT FAIL: conditional_p3_projection['{key}'] mismatch.", file=sys.stderr)
                return 1
        elif summary["conditional_p3_projection"].get(key) != val:
            print(f"AUDIT FAIL: conditional_p3_projection['{key}'] mismatch.", file=sys.stderr)
            return 1

    if summary["mode"] == "confirmatory":
        if not summary.get("git_clean", False):
            print("AUDIT FAIL: confirmatory run was executed on a dirty git tree.", file=sys.stderr)
            return 1
        if summary.get("namespace") != f"0x{eng.CB16_NS:08X}":
            print("AUDIT FAIL: confirmatory namespace mismatch.", file=sys.stderr)
            return 1

    print(f"AUDIT OK: {out_dir} ({summary['mode']}, N={n_blocks}, bundle={cur_bundle_sha[:16]}..., head={head[:12]})")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description="CB-016 Resonant, Harmonic, & Laser-Like Energy Study")
    grp = ap.add_mutually_exclusive_group(required=True)
    grp.add_argument("--rehearsal", action="store_true")
    grp.add_argument("--confirmatory", action="store_true")
    grp.add_argument("--audit-only", type=str, metavar="DIR")
    ap.add_argument("--out-dir", type=str, default=None)
    ap.add_argument("--workers", type=int, default=4)
    ap.add_argument("--require-clean-git", action="store_true")
    args = ap.parse_args()

    if args.audit_only:
        return run_audit(Path(args.audit_only), args.require_clean_git)
    mode = "rehearsal" if args.rehearsal else "confirmatory"
    if not args.out_dir:
        ap.error("--out-dir is required for --rehearsal or --confirmatory")
    return run_campaign(mode, Path(args.out_dir), args.workers, args.require_clean_git)


if __name__ == "__main__":
    raise SystemExit(main())

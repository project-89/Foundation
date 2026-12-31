"""CB-009 physical controls:
  - Stage 1 (`calibrate_cb09_block_operating_point`, `0xCB09`): fresh per-block 3D SU(2) ≅ S³
    operating-point calibration at `t_near = 2.90` and `t_far = 5.00`, with full slice diagnostics.
  - Stage 2 (`run_pillar1_antibowl_block`, `0xCB09` -> `V1_thermal_antibowl`):
    Microscopic O(4)-symmetric thermal anti-bowl (`Δβ_e = +0.05` on 6 origin-star bonds,
    `g_e ≡ 0`, ZERO hand-inserted negative mass!), near-vs-far living amplification (`H1`),
    signed outward (repulsive!) `Spin(3)` bilayer (`H2a`) and dimer-free cubic AFM (`H2b`) light
    bending at `b = 3.4` on BOTH `FULL` and strict 6-bond-excluded vacuum exterior (`EXT6`), plus
    local uniform-medium constitutive clock speedup & living Yukawa rod expansion at each block's
    settled production-mean center stiffness `s_center > 1` (`H3`).
  - Stage 3 (`run_pillar2_skyrmion_control_block`, `0xCB09` -> `V2_skyrmion_shield_steer`):
    Active gravitational control around CB-008's real, unpinned Derrick-relaxed 3D S³ topological
    Skyrmion (`e4 = 24.0, m2 = 0.14, B = -1`, ZERO pinned origin star; matter source `g_phys` held
    fixed during thermal response, explicitly disclosed). Uses preregistered fixed blind gain
    `AMP_CANCEL = 0.117` (calibrated in prior exploratory probe, ZERO per-block tuning!) across
    9 matched-CRN arms (`sky_only`, `cooler_only`, `sink_only`, `sky_cloak`, `sky_overcool`,
    `sky_bal` (`γ = 1.00`, exact `ΣΔβ = 0`), `sky_excess` (`γ = 1.15 > T_h/T_c`), `dip_plus`,
    `dip_minus`), including `R_CUT ∈ {11.0, 11.5, 11.95}` taper-sensitivity diagnostics,
    taper-independent box-integrated monopole `dK_tot`, and signed odd/even dipole decomposition.
  - Stage 4 (`run_pillar3_live_pacing_block`, `0xCB09` -> `V3_live_3d_pacing`):
    Dynamic 3D live continuing-CLR (`dK/dt ≠ 0`) gravitational beam steering across 7 CRN-matched
    schedules (`zero`, `burst_early`, `burst_launch`, `burst_mid`, `paced_L2`, `paced_transit_L2`,
    `paced_L1`) over exact 700 transit steps (`12×44 + 4×43`, zero truncation), running all 3 arms
    (live, exact recorded-history replay, duration-weighted frozen time-average) with pre-update
    `drive_response_proxy`, signed Hamiltonian update jumps, work-adjusted closure, and both-layer
    spin norm checks.

Disjoint Philox-4x32-10 namespace: `0xCB09`.
"""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
import ctypes
import math
from typing import Any

import mpmath as mp
import numpy as np

from ctrl_engine import make_cb09_philox_key
from metric_engine import embed_bowl, project_scalar_canonical, site_mean_3d
from spin_controls import (
    DT_BI,
    DT_CUB,
    IMPACT_B,
    J_PAR,
    J_PERP,
    KX_BI_NULL,
    KX_CUB_NULL,
    NX_FLY,
    NY_FLY,
    NZ_FLY,
    R_CUT,
    TWIN_BI_NULL,
    TWIN_CUB_NULL,
    _run_bilayer_one,
    _run_cubic_one,
    build_bilayer_flying_packet,
    build_cubic_afm_flying_packet,
    build_scalar_cubic_matched_packet,
    run_ruler_and_clock_block,
)
from su2_controls import (
    ACT_E0,
    L_BOX,
    SKY_E4,
    SKY_IMPACT_B,
    SKY_M2,
    SKY_R0,
    T_FAR,
    T_NEAR,
    _run_matched_minkg_fly,
    build_canonical_skyrmion,
    compute_skyrmion_sources_for_Keq,
    invert_F_su2_eq,
    mp_F_su2_and_derivs,
)

# ---------------------------------------------------------------------------
# Preregistered CB-009 Physical & Control Constants (LOCKED BEFORE RUN)
# ---------------------------------------------------------------------------
# Calibration (fresh 0xCB09 streams)
CALIB_NEAR_SUB = 6
CALIB_NEAR_THERM = 80
CALIB_NEAR_MEAS = 80
CALIB_NEAR_STRIDE = 2
CALIB_NEAR_OR = 2

CALIB_FAR_SUB = 4
CALIB_FAR_THERM = 60
CALIB_FAR_MEAS = 60
CALIB_FAR_STRIDE = 2

# Pillar 1: Microscopic 6-bond cooled thermal anti-bowl
ANTI_DBETA = 0.05
ANTI_THERM0 = 60
ANTI_EPOCHS = 300
ANTI_DISCARD = 120   # 180 production epochs
ANTI_SWEEPS = 4
ANTI_OR = 2
ANTI_ETA_DT = 1.8

# Pillar 2: Real unpinned 3D Skyrmion active cloaking, inversion, shell & dipole
CTRL_THERM0 = 60
CTRL_EPOCHS = 260
CTRL_DISCARD = 100   # 160 production epochs
CTRL_SWEEPS = 4
CTRL_OR = 2
CTRL_ETA_DT = 1.8

COOL_RC = 3.2
SINK_RS = 9.2
SINK_WS = 1.0
AMP_CANCEL = 0.117           # Blind fixed gain calibrated from exploratory probe (ZERO per-block fit)
OVERCOOL_MULT = 1.5
AMP_OVERCOOL = OVERCOOL_MULT * AMP_CANCEL
GAMMA_BAL = 1.00             # Exact balanced imposed modulation (ΣΔβ = 0)
GAMMA_EXCESS = 1.15          # Excess warming shell (> T_h/T_c ≈ 1.00023)
TAPER_RCUTS = (11.0, R_CUT, 11.95)  # Primary R_CUT = 11.5 plus boundary taper sensitivity diagnostics
OUTER_DIAG_B = 10.5          # Diagnostic only (overlaps embedding taper 9.5..11.5)

DIP_Y0 = 4.0
DIP_W = 2.2
AMP_DIP = 0.03               # Clean linear-regime zero-monopole transverse dipole amplitude

# Pillar 3: Dynamic 3D live continuing-CLR pacing vs bursts
PACE_N_PRE = 12
PACE_N_TRANS = 16
PACE_M_TOT = PACE_N_PRE + PACE_N_TRANS   # 28 epochs
PACE_TOTAL_STEPS = 700                   # Exact (TWIN_BI_NULL[1] - TWIN_BI_NULL[0]) / DT_BI = 14.0 / 0.02
PACE_STEPS_PER_INT = [44] * 12 + [43] * 4  # Exact partition summing to 700 (zero truncation!)
assert sum(PACE_STEPS_PER_INT) == PACE_TOTAL_STEPS and len(PACE_STEPS_PER_INT) == PACE_N_TRANS
PACE_U_BURST = 0.16
PACE_B_L2 = PACE_U_BURST ** 2            # 0.0256
PACE_SWEEPS = 4
PACE_OR = 2
PACE_ETA_DT = 1.8

MAX_WORKERS = 8


def _merge_slice_diags(diags: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "n_calls": int(sum(int(d["n_calls"]) for d in diags)),
        "n_bad_bracket": int(sum(int(d["n_bad_bracket"]) for d in diags)),
        "n_iter_cap": int(sum(int(d["n_iter_cap"]) for d in diags)),
        "max_root_err": float(max((float(d["max_root_err"]) for d in diags), default=0.0)),
    }


def _parse_ctrl_diag(dg: np.ndarray, K_eq: float) -> dict[str, Any]:
    return {
        "min_K": float(dg[0]),
        "max_K": float(dg[1]),
        "min_K_ratio": float(dg[0] / K_eq),
        "max_K_ratio": float(dg[1] / K_eq),
        "dK_tot": float(dg[2]),
        "dK_h1": float(dg[3]),
        "dK_h2": float(dg[4]),
        "cool_energy_contrast": float(dg[5]),
        "warm_energy_contrast": float(dg[6]),
        "drive_response_proxy": float(dg[7]),
        "dK_core": float(dg[8]),
        "dK_core_h1": float(dg[9]),
        "dK_core_h2": float(dg[10]),
        "dK_shell": float(dg[11]),
        "dK_shell_h1": float(dg[12]),
        "dK_shell_h2": float(dg[13]),
        "dK_dip_odd": float(dg[14]),
        "dK_dip_odd_h1": float(dg[15]),
        "dK_dip_odd_h2": float(dg[16]),
        "slice_diag": {
            "n_calls": int(round(float(dg[17]))),
            "n_bad_bracket": int(round(float(dg[18]))),
            "n_iter_cap": int(round(float(dg[19]))),
            "max_root_err": float(dg[20]),
        },
        "n_prod": int(round(float(dg[21]))),
        "cnt_h1": int(round(float(dg[22]))),
        "cnt_h2": int(round(float(dg[23]))),
    }


# ---------------------------------------------------------------------------
# 0. Deterministic Geometry & Solver Verification (`0xCB09` stage 5 / 95)
# ---------------------------------------------------------------------------

def build_cb09_control_profiles(L: int = L_BOX) -> dict[str, np.ndarray]:
    """Deterministic periodic-midpoint profiles for Pillar 1 star, Pillar 2 core/shell/dipole, and Pillar 3."""
    star_db = np.zeros((3, L, L, L), dtype=np.float64)
    for mu, idx in (
        (0, (0, 0, 0)), (0, (L - 1, 0, 0)),
        (1, (0, 0, 0)), (1, (0, L - 1, 0)),
        (2, (0, 0, 0)), (2, (0, 0, L - 1)),
    ):
        star_db[mu, idx[0], idx[1], idx[2]] = ANTI_DBETA

    cool_prof = np.zeros((3, L, L, L), dtype=np.float64)
    sink_prof = np.zeros((3, L, L, L), dtype=np.float64)
    dip_unit = np.zeros((3, L, L, L), dtype=np.float64)
    half = 0.5 * L
    for x in range(L):
        dx = float(x if x <= L // 2 else x - L)
        for y in range(L):
            dy = float(y if y <= L // 2 else y - L)
            for z in range(L):
                dz = float(z if z <= L // 2 else z - L)
                for mu in range(3):
                    mx = dx + (0.5 if mu == 0 else 0.0)
                    my = dy + (0.5 if mu == 1 else 0.0)
                    mz = dz + (0.5 if mu == 2 else 0.0)
                    if mx > half:
                        mx -= L
                    if mx < -half:
                        mx += L
                    if my > half:
                        my -= L
                    if my < -half:
                        my += L
                    if mz > half:
                        mz -= L
                    if mz < -half:
                        mz += L
                    r = math.sqrt(mx * mx + my * my + mz * mz)
                    cool_prof[mu, x, y, z] = math.exp(-((r / COOL_RC) ** 2))
                    sink_prof[mu, x, y, z] = math.exp(-(((r - SINK_RS) / SINK_WS) ** 2))
                    r_up2 = mx * mx + (my - DIP_Y0) ** 2 + mz * mz
                    r_dn2 = mx * mx + (my + DIP_Y0) ** 2 + mz * mz
                    dip_unit[mu, x, y, z] = math.exp(-(r_up2 / (DIP_W ** 2))) - math.exp(-(r_dn2 / (DIP_W ** 2)))

    cool_prof /= float(np.sum(cool_prof))
    sink_prof /= float(np.sum(sink_prof))
    dip_unit -= float(np.mean(dip_unit))
    return {
        "star_db": np.ascontiguousarray(star_db, dtype=np.float64),
        "cool_prof": np.ascontiguousarray(cool_prof, dtype=np.float64),
        "sink_prof": np.ascontiguousarray(sink_prof, dtype=np.float64),
        "dip_unit": np.ascontiguousarray(dip_unit, dtype=np.float64),
    }


def build_cb09_pacing_schedules() -> dict[str, np.ndarray]:
    """Preregistered 7-schedule ladder for Pillar 3 (`M = 28`: 12 pre-launch + 16 transit)."""
    u_l2 = math.sqrt(PACE_B_L2 / float(PACE_M_TOT))
    u_tr = math.sqrt(PACE_B_L2 / float(PACE_N_TRANS))  # exact 0.04
    u_l1 = PACE_U_BURST / float(PACE_M_TOT)
    scheds = {
        "zero": np.zeros(PACE_M_TOT, dtype=np.float64),
        "burst_early": np.array([PACE_U_BURST if m == 0 else 0.0 for m in range(PACE_M_TOT)], dtype=np.float64),
        "burst_launch": np.array([PACE_U_BURST if m == PACE_N_PRE else 0.0 for m in range(PACE_M_TOT)], dtype=np.float64),
        "burst_mid": np.array([PACE_U_BURST if m == PACE_N_PRE + PACE_N_TRANS // 2 - 2 else 0.0 for m in range(PACE_M_TOT)], dtype=np.float64),
        "paced_L2": np.full(PACE_M_TOT, u_l2, dtype=np.float64),
        "paced_transit_L2": np.array([0.0 if m < PACE_N_PRE else u_tr for m in range(PACE_M_TOT)], dtype=np.float64),
        "paced_L1": np.full(PACE_M_TOT, u_l1, dtype=np.float64),
    }
    return {k: np.ascontiguousarray(v, dtype=np.float64) for k, v in scheds.items()}


def run_cb09_deterministic_checks(clib: ctypes.CDLL, stage_det: int = 5) -> dict[str, Any]:
    """Verify exact I_2/I_1 Bessel math, smooth-CRN S³ slice moments (0xCB09), and canonical unpinned Skyrmion."""
    dp = ctypes.POINTER(ctypes.c_double)
    Ks = np.array([0.0, 1e-6, 1e-4, 1e-2, 0.1, 0.5, 1.0, 2.0, 5.0, 12.0, 30.0, 80.0], dtype=np.float64)
    R_out = np.zeros_like(Ks)
    F_out = np.zeros_like(Ks)
    clib.eval_su2_bessel_table(len(Ks), Ks.ctypes.data_as(dp), R_out.ctypes.data_as(dp), F_out.ctypes.data_as(dp))
    ctx = mp.mp.clone()
    ctx.dps = 50
    max_R_err = 0.0
    max_F_err = 0.0
    for idx, k in enumerate(Ks):
        if k == 0.0:
            r_ref, f_ref = 0.0, 2.0 / 3.0
        else:
            x = ctx.mpf(2) * ctx.mpf(float(k))
            r_ref = float(ctx.besseli(2, x) / ctx.besseli(1, x))
            f_ref = float(ctx.mpf(float(k)) / (ctx.mpf(3) * (ctx.besseli(2, x) / ctx.besseli(1, x))))
        max_R_err = max(max_R_err, abs(float(R_out[idx]) - r_ref))
        max_F_err = max(max_F_err, abs(float(F_out[idx]) - f_ref))

    # Smooth-CRN S³ slice moment verification on 0xCB09 stage_det
    slice_tests = []
    slice_diags = []
    for idx, a_val in enumerate((0.0, 1.5, 6.0, 20.0)):
        k0, k1 = make_cb09_philox_key(stage_det, 1, sub_id=idx)
        out = np.zeros(10, dtype=np.float64)
        clib.verify_su2_slice_moments(float(a_val), 2000, 40000, k0, k1, out.ctypes.data_as(dp))
        mean_w = float(out[0])
        mean_w2 = float(out[3])
        if a_val == 0.0:
            ref_w, ref_w2 = 0.0, 0.25
        else:
            xa = ctx.mpf(float(a_val))
            rw_mp = ctx.besseli(2, xa) / ctx.besseli(1, xa)
            ref_w = float(rw_mp)
            ref_w2 = float(1 - 3 * rw_mp / xa)
        err_w = abs(mean_w - ref_w)
        err_w2 = abs(mean_w2 - ref_w2)
        sd = {
            "n_calls": int(round(float(out[6]))),
            "n_bad_bracket": int(round(float(out[7]))),
            "n_iter_cap": int(round(float(out[8]))),
            "max_root_err": float(out[9]),
        }
        slice_diags.append(sd)
        slice_tests.append({
            "a": float(a_val),
            "mean_w": mean_w,
            "ref_w": ref_w,
            "se_w": float(out[2]),
            "abs_err_w": err_w,
            "mean_w2": mean_w2,
            "ref_w2": ref_w2,
            "se_w2": float(out[5]),
            "abs_err_w2": err_w2,
            "slice_diag": sd,
        })

    # Canonical unpinned Derrick-relaxed 3D S³ topological Skyrmion
    sky = build_canonical_skyrmion(clib, L=L_BOX, e4=SKY_E4, m2=SKY_M2, R0=SKY_R0)
    b_all = list(sky["B_t1_diags"]) + list(sky["B_t2_diags"])
    sky_summary = {
        "L": L_BOX,
        "e4": SKY_E4,
        "m2": SKY_M2,
        "R0": SKY_R0,
        "B_t1_diags": list(sky["B_t1_diags"]),
        "B_t2_diags": list(sky["B_t2_diags"]),
        "B_num": float(np.mean(b_all)),
        "all_B_minus_one": bool(all(int(v) == -1 for v in b_all)),
        "E2": float(sky["E2"]),
        "E4": float(sky["E4"]),
        "E0": float(sky["E0"]),
        "E_tot": float(sky["E_tot"]),
        "derrick_ratio_E2_over_E4": float(sky["E2"] / max(sky["E4"], 1e-30)),
        "vir_res": float(sky["vir_res"]),
        "max_proj_grad": float(sky["max_proj_grad"]),
        "min_adm": float(sky["min_adm"]),
        "com_norm": float(sky["com_norm"]),
    }

    # Exact schedule budget verification
    scheds = build_cb09_pacing_schedules()
    sched_budgets = {}
    for name, u in scheds.items():
        sched_budgets[name] = {
            "L2": float(np.sum(u * u)),
            "L1": float(np.sum(np.abs(u))),
            "max_abs_u": float(np.max(np.abs(u))),
            "n_active": int(np.sum(np.abs(u) > 0.0)),
        }

    # Profile symmetry & zero-monopole verification
    profs = build_cb09_control_profiles(L_BOX)
    profile_checks = {
        "star_sum_dbeta": float(np.sum(profs["star_db"])),
        "cool_sum": float(np.sum(profs["cool_prof"])),
        "sink_sum": float(np.sum(profs["sink_prof"])),
        "dip_sum": float(np.sum(profs["dip_unit"])),
        "dip_max_abs": float(np.max(np.abs(profs["dip_unit"]))),
        "bal_sum_dbeta": float(np.sum(AMP_CANCEL * profs["cool_prof"] - GAMMA_BAL * AMP_CANCEL * profs["sink_prof"])),
        "excess_sum_dbeta": float(np.sum(AMP_CANCEL * profs["cool_prof"] - GAMMA_EXCESS * AMP_CANCEL * profs["sink_prof"])),
        "cool_max_dbeta": float(np.max(AMP_CANCEL * profs["cool_prof"])),
        "sink_excess_max_abs_dbeta": float(np.max(GAMMA_EXCESS * AMP_CANCEL * profs["sink_prof"])),
        "Th_over_Tc_excess": float(
            (1.0 + float(np.max(AMP_CANCEL * profs["cool_prof"])))
            / (1.0 - float(np.max(GAMMA_EXCESS * AMP_CANCEL * profs["sink_prof"])))
        ),
        "Th_over_Tc_dipole": float(
            (1.0 + float(np.max(AMP_DIP * profs["dip_unit"])))
            / (1.0 - float(np.max(-AMP_DIP * profs["dip_unit"])))
        ),
    }

    return {
        "bessel_max_R_err": max_R_err,
        "bessel_max_F_err": max_F_err,
        "slice_tests": slice_tests,
        "slice_diag": _merge_slice_diags(slice_diags),
        "skyrmion_canonical": sky_summary,
        "schedule_budgets": sched_budgets,
        "profile_checks": profile_checks,
        "steps_per_int": list(PACE_STEPS_PER_INT),
        "steps_total": int(sum(PACE_STEPS_PER_INT)),
    }, sky


# ---------------------------------------------------------------------------
# 1. Stage 1: Fresh 0xCB09 Per-Block SU(2) Operating-Point Calibration
# ---------------------------------------------------------------------------

def _sample_cb09_regime(
    clib: ctypes.CDLL,
    L: int,
    t_val: float,
    stage_id: int,
    block_id: int,
    sub_base: int,
    n_sub: int,
    n_therm: int,
    n_meas: int,
    stride: int,
    n_or: int,
    max_workers: int = MAX_WORKERS,
) -> dict[str, Any]:
    def _one_sub(sc: int) -> dict[str, Any]:
        k0, k1 = make_cb09_philox_key(stage_id, block_id, sub_id=sub_base + sc)
        cm, cp, vs = ctypes.c_double(), ctypes.c_double(), ctypes.c_double()
        ux = (ctypes.c_double * 3)()
        cx = (ctypes.c_double * 3)()
        j2 = (ctypes.c_double * 3)()
        sd = (ctypes.c_double * 4)()
        clib.sample_su2_calib_and_helicity(
            L, t_val, n_therm, n_meas, stride, n_or, k0, k1,
            None, ctypes.byref(cm), ctypes.byref(cp), ctypes.byref(vs), ux, cx, j2, sd,
        )
        return {
            "c": float(cm.value),
            "cp": float(cp.value),
            "vs": float(vs.value),
            "ups": [float(ux[a]) for a in range(3)],
            "j2": [float(j2[a]) for a in range(3)],
            "sd": {
                "n_calls": int(round(float(sd[0]))),
                "n_bad_bracket": int(round(float(sd[1]))),
                "n_iter_cap": int(round(float(sd[2]))),
                "max_root_err": float(sd[3]),
            },
        }

    with ThreadPoolExecutor(max_workers=min(max_workers, n_sub)) as ex:
        outs = list(ex.map(_one_sub, range(n_sub)))

    c_m = float(np.mean([o["c"] for o in outs]))
    cp_m = float(np.mean([o["cp"] for o in outs]))
    K_eq = invert_F_su2_eq(c_m)
    R_eq, F_eq, Fp_eq, Fpp_eq = mp_F_su2_and_derivs(K_eq)
    beta_eq = t_val / (2.0 * K_eq)
    ups_dir = np.mean(np.array([o["ups"] for o in outs], dtype=np.float64), axis=0)
    ups_mean = float(np.mean(ups_dir))
    iso_err = float(np.max(np.abs(ups_dir - ups_mean)) / max(abs(ups_mean), 1e-30))
    return {
        "t": float(t_val),
        "c_mean": c_m,
        "cp_mean": cp_m,
        "var_single": float(np.mean([o["vs"] for o in outs])),
        "K_eq": float(K_eq),
        "beta_eq": float(beta_eq),
        "R_eq": float(R_eq),
        "F_eq": float(F_eq),
        "Fp_eq": float(Fp_eq),
        "Fpp_eq": float(Fpp_eq),
        "fixed_point_residual": float(abs(c_m * R_eq - K_eq / 3.0)),
        "ups_over_2K_xyz": [float(v) for v in ups_dir],
        "ups_over_2K_mean": ups_mean,
        "ups_isotropy_rel_err": iso_err,
        "slice_diag": _merge_slice_diags([o["sd"] for o in outs]),
    }


def calibrate_cb09_block_operating_point(
    clib: ctypes.CDLL,
    block_id: int,
    stage_id: int = 1,
    L: int = L_BOX,
    max_workers: int = MAX_WORKERS,
) -> dict[str, Any]:
    """Fresh 0xCB09 per-block 3D SU(2) calibration at t_near = 2.90 and t_far = 5.00."""
    near = _sample_cb09_regime(
        clib, L, T_NEAR, stage_id, block_id, 0,
        CALIB_NEAR_SUB, CALIB_NEAR_THERM, CALIB_NEAR_MEAS, CALIB_NEAR_STRIDE, CALIB_NEAR_OR,
        max_workers=max_workers,
    )
    far = _sample_cb09_regime(
        clib, L, T_FAR, stage_id, block_id, 32,
        CALIB_FAR_SUB, CALIB_FAR_THERM, CALIB_FAR_MEAS, CALIB_FAR_STRIDE, CALIB_NEAR_OR,
        max_workers=max_workers,
    )
    return {
        "L": L,
        "near": near,
        "far": far,
        "slice_diag": _merge_slice_diags([near["slice_diag"], far["slice_diag"]]),
    }


# ---------------------------------------------------------------------------
# 2. Stage 2 (Pillar 1): Microscopic 3D O(4)-Symmetric Thermal Anti-Bowl
# ---------------------------------------------------------------------------

def _eval_repulsive_bending_suite(
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    K_field: np.ndarray,
    K_eq: float,
    pkt_bi: dict[str, Any],
    pkt_cub: dict[str, Any],
    pkt_mkg: dict[str, Any],
    max_workers: int = MAX_WORKERS,
) -> dict[str, Any]:
    """Signed outward (repulsive!) bending suite — dedicated signed helpers, parallelized across species."""
    Kx, Ky, Kz, Ss = [
        np.ascontiguousarray(a, dtype=np.float64)
        for a in embed_bowl(mlib, K_field, K_eq, NX_FLY, NY_FLY, NZ_FLY, R_CUT)
    ]
    with ThreadPoolExecutor(max_workers=min(max_workers, 4)) as ex:
        f_liv = ex.submit(_run_bilayer_one, slib, pkt_bi, Kx, Ky, Kz, Ss, 0, DT_BI, TWIN_BI_NULL[1], False)
        f_frz = ex.submit(_run_bilayer_one, slib, pkt_bi, Kx, Ky, Kz, Ss, 1, DT_BI, TWIN_BI_NULL[1], False)
        f_cub = ex.submit(_run_cubic_one, slib, pkt_cub, Kx, Ky, Kz, Ss, DT_CUB, TWIN_CUB_NULL[1])
        f_mkg = ex.submit(_run_matched_minkg_fly, slib, pkt_mkg, Kx, Ky, Kz, DT_CUB, TWIN_CUB_NULL[1])
        r_liv = f_liv.result()
        r_frz = f_frz.result()
        r_cub = f_cub.result()
        defl_mkg = float(f_mkg.result())

    dl = float(r_liv["deflect_nl"])
    df = float(r_frz["deflect_nl"])
    dc = float(r_cub["deflect_nl"])
    dm = float(defl_mkg)
    # Dedicated signed outward (repulsive) ratios: nullable when sign is not outward (strict JSON)
    bi_out_ratio = float((-dl) / (-df)) if (dl < 0.0 and df < 0.0) else None
    cub_out_ratio = float((-dc) / (-dm)) if (dc < 0.0 and dm < 0.0) else None
    return {
        "bi_liv": dl,
        "bi_frz": df,
        "bi_outward_ratio": bi_out_ratio,
        "cub_liv": dc,
        "minkg": dm,
        "cub_outward_ratio": cub_out_ratio,
        "max_dH": float(max(r_liv["dH_rel"], r_frz["dH_rel"], r_cub["dH_rel"])),
        "max_norm_err": float(max(r_liv["norm_err"], r_frz["norm_err"], r_cub["norm_err"])),
    }


def run_pillar1_antibowl_block(
    clib: ctypes.CDLL,
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    calib: dict[str, Any],
    profs: dict[str, np.ndarray],
    block_id: int,
    stage_id: int = 2,
    max_workers: int = MAX_WORKERS,
) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    """Pillar 1 (`V1_thermal_antibowl`): 6-bond local cooling anti-bowl (`g_e ≡ 0`), FULL + EXT6 + H3."""
    dp = ctypes.POINTER(ctypes.c_double)
    L = L_BOX
    star_db = profs["star_db"]

    def _run_one(reg_name: str, sub_id: int) -> tuple[str, np.ndarray, np.ndarray, dict[str, Any]]:
        op = calib[reg_name]
        Km = np.zeros((L, L, L, 3), dtype=np.float64)
        dg = np.zeros(24, dtype=np.float64)
        k0, k1 = make_cb09_philox_key(stage_id, block_id, sub_id=sub_id)
        clib.run_su2_living_thermal_control(
            L, op["beta_eq"], op["K_eq"], op["c_mean"],
            star_db.ctypes.data_as(dp), None, None,
            ANTI_THERM0, ANTI_EPOCHS, ANTI_DISCARD, ANTI_SWEEPS, ANTI_OR, ANTI_ETA_DT,
            k0, k1, Km.ctypes.data_as(dp), dg.ctypes.data_as(dp),
        )
        Koh = np.zeros_like(Km)
        mlib.project_oh_3d(L, Km.ctypes.data_as(dp), Koh.ctypes.data_as(dp))
        Ksc = project_scalar_canonical(Koh)
        return reg_name, Km, Ksc, _parse_ctrl_diag(dg, op["K_eq"])

    with ThreadPoolExecutor(max_workers=2) as ex:
        futs = [ex.submit(_run_one, "near", 1), ex.submit(_run_one, "far", 2)]
        res = {r[0]: (r[1], r[2], r[3]) for r in [f.result() for f in futs]}

    Km_n, Ksc_n, dg_n = res["near"]
    Km_f, Ksc_f, dg_f = res["far"]
    K_eq_n = calib["near"]["K_eq"]

    # Strict 6-cooled-bond-excluded vacuum-exterior field (EXT6)
    Ksc_ext6 = Ksc_n.copy()
    for mu, idx in (
        (0, (0, 0, 0)), (0, (L - 1, 0, 0)),
        (1, (0, 0, 0)), (1, (0, L - 1, 0)),
        (2, (0, 0, 0)), (2, (0, 0, L - 1)),
    ):
        Ksc_ext6[idx[0], idx[1], idx[2], mu] = K_eq_n

    pkt_bi = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=IMPACT_B)
    pkt_cub = build_cubic_afm_flying_packet(KX_CUB_NULL, 0.0, TWIN_CUB_NULL[0], b=IMPACT_B)
    pkt_mkg = build_scalar_cubic_matched_packet(KX_CUB_NULL, TWIN_CUB_NULL[0], b=IMPACT_B)

    bend_full = _eval_repulsive_bending_suite(slib, mlib, Ksc_n, K_eq_n, pkt_bi, pkt_cub, pkt_mkg, max_workers=max_workers)
    bend_ext6 = _eval_repulsive_bending_suite(slib, mlib, Ksc_ext6, K_eq_n, pkt_bi, pkt_cub, pkt_mkg, max_workers=max_workers)

    # H3: Local uniform-medium constitutive check at block's settled production-mean center stiffness s_center
    rc = run_ruler_and_clock_block(slib, mlib, calib, {"K_sc_phys": Ksc_n})
    om_ratio = float(rc["om_bowl"] / rc["om_flat"])
    L_phys_ratio_32 = float(rc["L32"]["kappa_flat"] / rc["L32"]["kappa_liv"])
    L_phys_ratio_24 = float(rc["L24"]["kappa_flat"] / rc["L24"]["kappa_liv"])
    rc["om_ratio"] = om_ratio
    rc["L_phys_ratio_32"] = L_phys_ratio_32
    rc["L_phys_ratio_24"] = L_phys_ratio_24

    amp_near_over_far = (
        float((-dg_n["dK_tot"]) / (-dg_f["dK_tot"]))
        if (dg_n["dK_tot"] < 0.0 and dg_f["dK_tot"] < 0.0)
        else None
    )
    ext6_overlap_frac_bi = float(1.0 - bend_ext6["bi_liv"] / bend_full["bi_liv"]) if bend_full["bi_liv"] != 0.0 else None
    ext6_overlap_frac_cub = float(1.0 - bend_ext6["cub_liv"] / bend_full["cub_liv"]) if bend_full["cub_liv"] != 0.0 else None

    rec = {
        "near": dg_n,
        "far": dg_f,
        "amp_near_over_far": amp_near_over_far,
        "s_center_mean": float(rc["s_center"]),
        "bending_full": bend_full,
        "bending_ext6": bend_ext6,
        "ext6_overlap_frac_bi": ext6_overlap_frac_bi,
        "ext6_overlap_frac_cub": ext6_overlap_frac_cub,
        "constitutive_clock_rod": rc,
        "slice_diag": _merge_slice_diags([dg_n["slice_diag"], dg_f["slice_diag"]]),
    }
    arrays = {
        "K_anti_near_mean": Km_n,
        "K_anti_near_sc": Ksc_n,
        "K_anti_far_mean": Km_f,
    }
    return rec, arrays


# ---------------------------------------------------------------------------
# 3. Stage 3 (Pillar 2): Real Unpinned 3D Skyrmion Cloaking, Inversion,
#    Balanced/Excess Outer Shell & Zero-Monopole Transverse Dipole Steerer
# ---------------------------------------------------------------------------

def run_pillar2_skyrmion_control_block(
    clib: ctypes.CDLL,
    slib: ctypes.CDLL,
    mlib: ctypes.CDLL,
    calib: dict[str, Any],
    sky: dict[str, Any],
    profs: dict[str, np.ndarray],
    block_id: int,
    stage_id: int = 3,
    max_workers: int = MAX_WORKERS,
) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    """Pillar 2 (`V2_skyrmion_shield_steer`): 9 matched-CRN arms + taper sensitivity diagnostics."""
    dp = ctypes.POINTER(ctypes.c_double)
    L = L_BOX
    op = calib["near"]
    K_eq = op["K_eq"]

    sky_src = compute_skyrmion_sources_for_Keq(clib, sky, K_eq, E_target=ACT_E0)
    g_sky = np.ascontiguousarray(sky_src["g_phys"], dtype=np.float64)
    cool_p = profs["cool_prof"]
    sink_p = profs["sink_prof"]
    dip_u = profs["dip_unit"]

    db_cool = np.ascontiguousarray(AMP_CANCEL * cool_p, dtype=np.float64)
    db_over = np.ascontiguousarray(AMP_OVERCOOL * cool_p, dtype=np.float64)
    db_sink = np.ascontiguousarray(-GAMMA_EXCESS * AMP_CANCEL * sink_p, dtype=np.float64)
    db_bal = np.ascontiguousarray(AMP_CANCEL * cool_p - GAMMA_BAL * AMP_CANCEL * sink_p, dtype=np.float64)
    db_exc = np.ascontiguousarray(AMP_CANCEL * cool_p - GAMMA_EXCESS * AMP_CANCEL * sink_p, dtype=np.float64)
    db_dp = np.ascontiguousarray(+AMP_DIP * dip_u, dtype=np.float64)
    db_dm = np.ascontiguousarray(-AMP_DIP * dip_u, dtype=np.float64)

    # All 7 monopole/shell arms share matched CRN stream sub_id=10; dipole pair shares sub_id=20
    arm_specs = [
        ("sky_only",     None,    g_sky, False, 10, True),
        ("cooler_only",  db_cool, None,  False, 10, True),
        ("sink_only",    db_sink, None,  False, 10, True),
        ("sky_cloak",    db_cool, g_sky, False, 10, True),
        ("sky_overcool", db_over, g_sky, False, 10, True),
        ("sky_bal",      db_bal,  g_sky, False, 10, True),
        ("sky_excess",   db_exc,  g_sky, False, 10, True),
        ("dip_plus",     db_dp,   None,  True,  20, False),
        ("dip_minus",    db_dm,   None,  True,  20, False),
    ]

    def _run_arm(spec: tuple[Any, ...]) -> tuple[str, np.ndarray, np.ndarray, dict[str, Any]]:
        name, db_arr, g_arr, use_dip_probe, sub_id, do_oh = spec
        Km = np.zeros((L, L, L, 3), dtype=np.float64)
        dg = np.zeros(24, dtype=np.float64)
        k0, k1 = make_cb09_philox_key(stage_id, block_id, sub_id=sub_id)
        clib.run_su2_living_thermal_control(
            L, op["beta_eq"], K_eq, op["c_mean"],
            db_arr.ctypes.data_as(dp) if db_arr is not None else None,
            g_arr.ctypes.data_as(dp) if g_arr is not None else None,
            dip_u.ctypes.data_as(dp) if use_dip_probe else None,
            CTRL_THERM0, CTRL_EPOCHS, CTRL_DISCARD, CTRL_SWEEPS, CTRL_OR, CTRL_ETA_DT,
            k0, k1, Km.ctypes.data_as(dp), dg.ctypes.data_as(dp),
        )
        if do_oh:
            Koh = np.zeros_like(Km)
            mlib.project_oh_3d(L, Km.ctypes.data_as(dp), Koh.ctypes.data_as(dp))
            Kuse = project_scalar_canonical(Koh)
        else:
            Kuse = Km
        info = _parse_ctrl_diag(dg, K_eq)
        info["sum_dbeta"] = float(np.sum(db_arr)) if db_arr is not None else 0.0
        if db_arr is not None:
            mx_p = max(0.0, float(np.max(db_arr)))
            mx_n = max(0.0, float(np.max(-db_arr)))
            info["Th_over_Tc"] = float((1.0 + mx_p) / max(1.0 - mx_n, 1e-12))
        else:
            info["Th_over_Tc"] = 1.0
        return name, Km, Kuse, info

    with ThreadPoolExecutor(max_workers=min(max_workers, len(arm_specs))) as ex:
        arm_outs = list(ex.map(_run_arm, arm_specs))

    Km_map = {a[0]: a[1] for a in arm_outs}
    Kuse_map = {a[0]: a[2] for a in arm_outs}
    arm_info = {a[0]: a[3] for a in arm_outs}

    pkt_b7 = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=SKY_IMPACT_B)
    pkt_b10 = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=OUTER_DIAG_B)
    pkt_b0 = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=0.0)

    def _fly(Kfield: np.ndarray, pkt: dict[str, Any], branch: int = 0, rcut: float = R_CUT) -> dict[str, float]:
        Kx, Ky, Kz, Ss = [
            np.ascontiguousarray(a, dtype=np.float64)
            for a in embed_bowl(mlib, Kfield, K_eq, NX_FLY, NY_FLY, NZ_FLY, rcut)
        ]
        r = _run_bilayer_one(slib, pkt, Kx, Ky, Kz, Ss, branch, DT_BI, TWIN_BI_NULL[1], run_tangent=False)
        return {
            "defl": float(r["deflect_nl"]),
            "dH_rel": float(r["dH_rel"]),
            "norm_err": float(r["norm_err"]),
        }

    # Build list of all fly-through jobs and run in parallel
    fly_jobs: list[tuple[str, np.ndarray, dict[str, Any], int, float]] = []
    for name in ("sky_only", "cooler_only", "sink_only", "sky_cloak", "sky_overcool", "sky_bal", "sky_excess"):
        fly_jobs.append((f"{name}_b7", Kuse_map[name], pkt_b7, 0, R_CUT))
    for name in ("sky_only", "sky_cloak", "sky_bal", "sky_excess"):
        fly_jobs.append((f"{name}_b10_diag", Kuse_map[name], pkt_b10, 0, R_CUT))
        # Taper sensitivity diagnostics at R_CUT = 11.0 and 11.95
        for rc_tag, rc_val in (("rc110", 11.0), ("rc1195", 11.95)):
            fly_jobs.append((f"{name}_b7_{rc_tag}", Kuse_map[name], pkt_b7, 0, rc_val))
    for name in ("dip_plus", "dip_minus"):
        fly_jobs.append((f"{name}_liv", Kuse_map[name], pkt_b0, 0, R_CUT))
        fly_jobs.append((f"{name}_frz", Kuse_map[name], pkt_b0, 1, R_CUT))

    with ThreadPoolExecutor(max_workers=min(max_workers, len(fly_jobs))) as ex:
        fly_res = dict(zip([j[0] for j in fly_jobs], ex.map(lambda j: _fly(*j[1:]), fly_jobs)))

    max_dH = max(v["dH_rel"] for v in fly_res.values())
    max_ne = max(v["norm_err"] for v in fly_res.values())

    d_sky = fly_res["sky_only_b7"]["defl"]
    d_cool = fly_res["cooler_only_b7"]["defl"]
    d_sink = fly_res["sink_only_b7"]["defl"]
    d_cloak = fly_res["sky_cloak_b7"]["defl"]
    d_over = fly_res["sky_overcool_b7"]["defl"]
    d_bal = fly_res["sky_bal_b7"]["defl"]
    d_exc = fly_res["sky_excess_b7"]["defl"]

    dp_liv = fly_res["dip_plus_liv"]["defl"]
    dp_frz = fly_res["dip_plus_frz"]["defl"]
    dm_liv = fly_res["dip_minus_liv"]["defl"]
    dm_frz = fly_res["dip_minus_frz"]["defl"]

    taper_diag = {}
    for rc_key, rc_suf in (("11.0", "_rc110"), ("11.5", ""), ("11.95", "_rc1195")):
        ds = fly_res[f"sky_only_b7{rc_suf}"]["defl"]
        dc = fly_res[f"sky_cloak_b7{rc_suf}"]["defl"]
        db = fly_res[f"sky_bal_b7{rc_suf}"]["defl"]
        de = fly_res[f"sky_excess_b7{rc_suf}"]["defl"]
        taper_diag[rc_key] = {
            "sky_b7": ds,
            "cloak_b7": dc,
            "bal_b7": db,
            "excess_b7": de,
            "cloak_suppression_frac": float(1.0 - abs(dc) / max(abs(ds), 1e-30)),
            "bal_suppression_frac": float(1.0 - abs(db) / max(abs(ds), 1e-30)),
            "excess_suppression_frac": float(1.0 - abs(de) / max(abs(ds), 1e-30)),
        }

    rec = {
        "sky_g_phys_sum": float(np.sum(g_sky)),
        "arms": arm_info,
        "b7_primary": {
            "sky_only": d_sky,
            "cooler_only": d_cool,
            "sink_only": d_sink,
            "sky_cloak": d_cloak,
            "sky_overcool": d_over,
            "sky_bal": d_bal,
            "sky_excess": d_exc,
            "cloak_suppression_frac": float(1.0 - abs(d_cloak) / max(abs(d_sky), 1e-30)),
            "overcool_ratio": float(d_over / d_sky) if d_sky > 0.0 else None,
            "bal_suppression_frac": float(1.0 - abs(d_bal) / max(abs(d_sky), 1e-30)),
            "excess_suppression_frac": float(1.0 - abs(d_exc) / max(abs(d_sky), 1e-30)),
        },
        "b10_outer_diagnostic": {
            "sky_only": fly_res["sky_only_b10_diag"]["defl"],
            "sky_cloak": fly_res["sky_cloak_b10_diag"]["defl"],
            "sky_bal": fly_res["sky_bal_b10_diag"]["defl"],
            "sky_excess": fly_res["sky_excess_b10_diag"]["defl"],
            "excess_over_sky_ratio": float(
                fly_res["sky_excess_b10_diag"]["defl"] / max(abs(fly_res["sky_only_b10_diag"]["defl"]), 1e-30)
            ),
        },
        "taper_sensitivity_diagnostic": taper_diag,
        "monopole_taper_independent": {
            "dK_sky_only": arm_info["sky_only"]["dK_tot"],
            "dK_cooler_only": arm_info["cooler_only"]["dK_tot"],
            "dK_sink_only": arm_info["sink_only"]["dK_tot"],
            "dK_sky_cloak": arm_info["sky_cloak"]["dK_tot"],
            "dK_sky_overcool": arm_info["sky_overcool"]["dK_tot"],
            "dK_sky_bal": arm_info["sky_bal"]["dK_tot"],
            "dK_sky_excess": arm_info["sky_excess"]["dK_tot"],
            "bal_over_sky_ratio": float(arm_info["sky_bal"]["dK_tot"] / arm_info["sky_only"]["dK_tot"]),
            "excess_over_sky_ratio": float(arm_info["sky_excess"]["dK_tot"] / arm_info["sky_only"]["dK_tot"]),
            "excess_minus_sky": float(arm_info["sky_excess"]["dK_tot"] - arm_info["sky_only"]["dK_tot"]),
        },
        "dipole_steerer": {
            "plus_liv": dp_liv,
            "plus_frz": dp_frz,
            "plus_L_over_F": float(dp_liv / dp_frz) if (dp_liv > 0.0 and dp_frz > 0.0) else None,
            "minus_liv": dm_liv,
            "minus_frz": dm_frz,
            "minus_L_over_F": float((-dm_liv) / (-dm_frz)) if (dm_liv < 0.0 and dm_frz < 0.0) else None,
            "antisymmetry_ratio": float(dm_liv / dp_liv) if dp_liv != 0.0 else None,
            "antisymmetry_err": float(abs(dm_liv / dp_liv + 1.0)) if dp_liv != 0.0 else None,
            "odd_steering_mean": float(0.5 * (dp_liv - dm_liv)),
            "even_monopole_dK_plus": arm_info["dip_plus"]["dK_tot"],
            "even_monopole_dK_minus": arm_info["dip_minus"]["dK_tot"],
            "even_monopole_dK_mean": float(0.5 * (arm_info["dip_plus"]["dK_tot"] + arm_info["dip_minus"]["dK_tot"])),
        },
        "max_dH": float(max_dH),
        "max_norm_err": float(max_ne),
        "slice_diag": _merge_slice_diags([arm_info[k]["slice_diag"] for k in arm_info]),
    }
    arrays = {
        "K_sky_only_sc": Kuse_map["sky_only"],
        "K_sky_cloak_sc": Kuse_map["sky_cloak"],
        "K_sky_overcool_sc": Kuse_map["sky_overcool"],
        "K_sky_bal_sc": Kuse_map["sky_bal"],
        "K_sky_excess_sc": Kuse_map["sky_excess"],
        "K_dip_plus_mean": Km_map["dip_plus"],
        "K_dip_minus_mean": Km_map["dip_minus"],
    }
    return rec, arrays


# ---------------------------------------------------------------------------
# 4. Stage 4 (Pillar 3): Dynamic 3D Live Continuing-CLR Pacing vs Bursts
# ---------------------------------------------------------------------------

def run_pillar3_live_pacing_block(
    clib: ctypes.CDLL,
    calib: dict[str, Any],
    profs: dict[str, np.ndarray],
    block_id: int,
    stage_id: int = 4,
    max_workers: int = MAX_WORKERS,
) -> dict[str, Any]:
    """Pillar 3 (`V3_live_3d_pacing`): 7 CRN-matched schedules across exact 700 transit steps."""
    dp = ctypes.POINTER(ctypes.c_double)
    ip = ctypes.POINTER(ctypes.c_int)
    L = L_BOX
    op = calib["near"]
    K_eq = op["K_eq"]
    dip_u = profs["dip_unit"]
    scheds = build_cb09_pacing_schedules()
    steps_arr = np.ascontiguousarray(np.array(PACE_STEPS_PER_INT, dtype=np.int32))
    pkt = build_bilayer_flying_packet(KX_BI_NULL, 0.0, TWIN_BI_NULL[0], b=0.0)
    SA0 = np.ascontiguousarray(pkt["SA0"], dtype=np.float64)
    SB0 = np.ascontiguousarray(pkt["SB0"], dtype=np.float64)
    k0, k1 = make_cb09_philox_key(stage_id, block_id, sub_id=0)

    def _run_sched(item: tuple[str, np.ndarray]) -> tuple[str, dict[str, Any]]:
        name, u_arr = item
        drp_ep = np.zeros(PACE_M_TOT, dtype=np.float64)
        dg = np.zeros(24, dtype=np.float64)
        clib.run_su2_live_paced_steering(
            L, NX_FLY, NY_FLY, NZ_FLY,
            op["beta_eq"], K_eq, op["c_mean"],
            dip_u.ctypes.data_as(dp), u_arr.ctypes.data_as(dp),
            PACE_N_PRE, PACE_N_TRANS, steps_arr.ctypes.data_as(ip),
            R_CUT, SA0.ctypes.data_as(dp), SB0.ctypes.data_as(dp),
            J_PAR, J_PERP, DT_BI, PACE_SWEEPS, PACE_OR, PACE_ETA_DT,
            k0, k1, drp_ep.ctypes.data_as(dp), dg.ctypes.data_as(dp),
        )
        dl = float(dg[0])
        dr = float(dg[1])
        da = float(dg[2])
        return name, {
            "L2": float(np.sum(u_arr * u_arr)),
            "L1": float(np.sum(np.abs(u_arr))),
            "defl_live": dl,
            "defl_replay": dr,
            "defl_avg": da,
            "replay_abs_err": float(abs(dr - dl)),
            "max_dH_int": float(dg[3]),
            "work_closure_rel": float(dg[4]),
            "sum_dH_jump": float(dg[5]),
            "H_init": float(dg[6]),
            "H_final": float(dg[7]),
            "dH_avg": float(dg[8]),
            "max_ne_A": float(dg[9]),
            "max_ne_B": float(dg[10]),
            "min_K": float(dg[11]),
            "max_K": float(dg[12]),
            "min_K_ratio": float(dg[11] / K_eq),
            "max_K_ratio": float(dg[12] / K_eq),
            "max_abs_dK_live": float(dg[13]),
            "max_dip_K": float(dg[14]),
            "sum_drive_response_proxy": float(dg[15]),
            "drp_per_ep": [float(v) for v in drp_ep],
            "total_steps": int(round(float(dg[20]))),
            "Px0": float(dg[21]),
            "slice_diag": {
                "n_calls": int(round(float(dg[16]))),
                "n_bad_bracket": int(round(float(dg[17]))),
                "n_iter_cap": int(round(float(dg[18]))),
                "max_root_err": float(dg[19]),
            },
        }

    with ThreadPoolExecutor(max_workers=min(max_workers, len(scheds))) as ex:
        s_map = dict(ex.map(_run_sched, list(scheds.items())))

    d0_live = s_map["zero"]["defl_live"]
    d0_avg = s_map["zero"]["defl_avg"]
    for name, info in s_map.items():
        info["net_defl_live"] = float(info["defl_live"] - d0_live)
        info["net_defl_avg"] = float(info["defl_avg"] - d0_avg)
        drp = info["sum_drive_response_proxy"]
        info["defl_per_drp_diag"] = float(abs(info["net_defl_live"]) / drp) if drp > 1e-12 else None

    b_early = abs(s_map["burst_early"]["net_defl_live"])
    b_launch = abs(s_map["burst_launch"]["net_defl_live"])
    b_mid = abs(s_map["burst_mid"]["net_defl_live"])
    best_burst = max(b_early, b_launch, b_mid)
    p_l2 = abs(s_map["paced_L2"]["net_defl_live"])
    p_tr = abs(s_map["paced_transit_L2"]["net_defl_live"])
    p_l1 = abs(s_map["paced_L1"]["net_defl_live"])
    bm_avg = abs(s_map["burst_mid"]["net_defl_avg"])

    return {
        "schedules": s_map,
        "comparisons": {
            "best_prereg_burst_abs": float(best_burst),
            "paced_L2_over_best_burst": float(p_l2 / max(best_burst, 1e-30)),
            "paced_transit_L2_over_best_burst": float(p_tr / max(best_burst, 1e-30)),
            "paced_L1_over_burst_early": float(p_l1 / max(b_early, 1e-30)),
            "paced_L1_over_burst_launch": float(p_l1 / max(b_launch, 1e-30)),
            "paced_L2_over_sqrtM_paced_L1": float(p_l2 / max(math.sqrt(PACE_M_TOT) * p_l1, 1e-30)),
            "burst_mid_live_over_avg": float(b_mid / max(bm_avg, 1e-30)),
        },
        "slice_diag": _merge_slice_diags([s_map[k]["slice_diag"] for k in s_map]),
    }

"""CB-004 per-block ledger verification: probe work balance, harmonic Ehrenfest momentum, nonlinear residual, clock invariants."""
from __future__ import annotations

import math
from typing import Any

import numpy as np

from probe_controls import CLK_SHIFT


def symmetric_mismatch(a: float, b: float) -> float:
    """Dimensionless symmetric relative mismatch 2|a - b| / (|a| + |b|)."""
    den = abs(a) + abs(b)
    if den <= 1e-30:
        return float("inf")
    return 2.0 * abs(a - b) / den


def check_block_ledger(block_row: dict[str, Any]) -> dict[str, Any]:
    """Recompute and audit all deterministic physical ledger checks on one saved block row."""
    fly = block_row["flying_near"]
    fly_far_null = block_row["flying_far"]["null"]
    fly_all = [fly[sp] for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")] + [fly_far_null]
    max_H_drift_fly = max(r["max_rel_H_drift"] for r in fly_all)
    max_Hmod_drift_fly = max(r["max_rel_Hmod_drift"] for r in fly_all)
    max_ehren_fly = max(r["ehren_rel_residual"] for r in fly_all)
    min_flux_snap = min(r["flux_ratio"] for r in fly_all)
    max_flux_snap = max(r["flux_ratio"] for r in fly_all)

    ff = block_row["resting_freefall"]
    max_ehren_ff = max(ff[k]["max_ehren_rel_err"] for k in ("nat_m1", "nat_m2", "fix_m1", "fix_m2"))
    max_H_drift_ff = max(ff[k]["max_rel_H_drift"] for k in ("nat_m1", "nat_m2", "fix_m1", "fix_m2"))
    max_Hmod_drift_ff = max(ff[k]["max_rel_Hmod_drift"] for k in ("nat_m1", "nat_m2", "fix_m1", "fix_m2"))

    clk = block_row["clocks"]
    # Exact fixed-clock invariant: w_B^2 - w_A^2 == CLK_SHIFT (9.0) at every snapshot
    w_fA = clk["fix_A"]["w_true"]
    w_fB = clk["fix_B"]["w_true"]
    fixed_shift_err = abs((w_fB * w_fB - w_fA * w_fA) - CLK_SHIFT)
    max_H_drift_clk = max(clk[k]["max_rel_H_drift"] for k in ("nat_A", "nat_B", "fix_A", "fix_B"))
    max_Hmod_drift_clk = max(clk[k]["max_rel_Hmod_drift"] for k in ("nat_A", "nat_B", "fix_A", "fix_B"))

    live = block_row["live_clr"]
    max_work_H0 = max(
        live[sp][br]["work_rel_err_H0"]
        for sp in ("null", "mass_heavy")
        for br in ("src_on_fb_on", "src_off_fb_on")
    )
    max_jump_H0 = max(
        live[sp]["src_on_fb_on"]["jump_rel_err_H0"]
        for sp in ("null", "mass_heavy")
    )
    max_jump_Wabs = max(
        live[sp]["src_on_fb_on"]["jump_rel_err_Wabs"]
        for sp in ("null", "mass_heavy")
    )
    max_work_Wabs = max(
        live[sp]["src_on_fb_on"]["work_rel_err_Wabs"]
        for sp in ("null", "mass_heavy")
    )
    min_rms_dK_live_src = min(
        live[sp]["src_on_fb_on"]["rms_dK_evol"]
        for sp in ("null", "mass_heavy")
    )
    min_K_live = min(
        live[sp][br]["min_K_live"]
        for sp in ("null", "mass_heavy")
        for br in ("src_on_fb_on", "src_off_fb_on")
    )

    live_fluxes = [
        live[sp][br]["flux_ratio"]
        for sp in ("null", "mass_heavy")
        for br in ("src_on_fb_on", "src_off_fb_on")
    ]
    min_flux = min(min_flux_snap, min(live_fluxes))
    max_flux = max(max_flux_snap, max(live_fluxes))

    stress_near = block_row["bowl_near_meta"]["stress_sym"]
    stress_far = block_row["bowl_far_meta"]["stress_sym"]
    site_mean_proj_err = max(
        float(stress_near["site_mean_preservation_err"]),
        float(stress_far["site_mean_preservation_err"]),
    )
    return {
        "max_H_drift_fly": float(max_H_drift_fly),
        "max_Hmod_drift_fly": float(max_Hmod_drift_fly),
        "max_ehren_fly": float(max_ehren_fly),
        "flux_range": [float(min_flux), float(max_flux)],
        "snap_flux_range": [float(min_flux_snap), float(max_flux_snap)],
        "live_flux_range": [float(min(live_fluxes)), float(max(live_fluxes))],
        "max_ehren_ff": float(max_ehren_ff),
        "max_H_drift_ff": float(max_H_drift_ff),
        "max_Hmod_drift_ff": float(max_Hmod_drift_ff),
        "fixed_clock_shift_err": float(fixed_shift_err),
        "max_H_drift_clk": float(max_H_drift_clk),
        "max_Hmod_drift_clk": float(max_Hmod_drift_clk),
        "max_live_work_rel_H0": float(max_work_H0),
        "max_live_jump_rel_H0": float(max_jump_H0),
        "max_live_jump_rel_Wabs": float(max_jump_Wabs),
        "max_live_work_rel_Wabs": float(max_work_Wabs),
        "min_live_rms_dK_src": float(min_rms_dK_live_src),
        "min_live_K": float(min_K_live),
        "site_mean_proj_err": float(site_mean_proj_err),
        "stationary_near": bool(block_row["bowl_near_meta"]["stationary_alive"]),
        "stationary_far": bool(block_row["bowl_far_meta"]["stationary_alive"]),
        "all_finite": bool(all(
            math.isfinite(v) for v in (
                max_H_drift_fly, max_Hmod_drift_fly, max_ehren_fly, min_flux, max_flux,
                max_ehren_ff, max_H_drift_ff, max_Hmod_drift_ff, fixed_shift_err,
                max_H_drift_clk, max_Hmod_drift_clk, max_work_H0, max_jump_H0, max_jump_Wabs,
                max_work_Wabs, min_rms_dK_live_src, min_K_live,
                site_mean_proj_err,
            )
        )),
    }

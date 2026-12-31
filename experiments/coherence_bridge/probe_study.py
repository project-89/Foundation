"""CB-004: 3D living-lattice probe and clock universality, effective geometry, directional stress, and live continuing-CLR passage."""
from __future__ import annotations

from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import math
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
import time
from typing import Any

import mpmath
import numpy as np
import scipy

from extract_slab import PIN
from probe_bowls import (
    BOWL_SCHEDULE,
    H_SOURCE,
    L_BOWL,
    N_BLOCKS,
    calibrate_uniform_operating_points,
    generate_bowl_ensemble,
)
from probe_controls import (
    AMP_PRIM,
    CLK_DT,
    CLK_FAR_OFFSET_Y,
    CLK_OFFSET_Y,
    CLK_T_END,
    DT_FLY,
    FF_MU_1,
    FF_MU_2,
    N_COMP,
    NX_FLY,
    NY_FLY,
    NZ_FLY,
    PLANES_REL,
    R_CUT,
    build_flying_packet,
    build_identical_eigenvector_clocks,
    build_resting_freefall_packets,
    calibrate_flying_species,
    run_bound_clock,
    run_flying_born_comparator,
    run_flying_probe,
    run_homogeneous_local_speed_calibration,
    run_live_clr_passage,
    run_resting_freefall,
)
from probe_engine import (
    C99_SHA256,
    PHILOX_NAMESPACE,
    check_engine_primitives,
    compile_engine,
    embed_bowl,
    make_philox_key,
    project_scalar_canonical,
    smooth_endpoint_average,
)
from probe_ledger import check_block_ledger
from probe_score import compute_block_metrics, summarize_study
from thickness_study import clean, encode

HERE = Path(__file__).resolve().parent
BUNDLE = (
    "UniversalityMetric.lean",
    "probe_engine.py",
    "probe_bowls.py",
    "probe_controls.py",
    "probe_ledger.py",
    "probe_score.py",
    "probe_audit.py",
    "probe_rehearse.py",
    "probe_study.py",
    "cb-004.md",
    "review-004.md",
)


def bundle() -> str:
    return sha256(b"".join(f.encode() + b"\0" + (HERE / f).read_bytes() + b"\0" for f in BUNDLE)).hexdigest()


def manifest(out: Path) -> str:
    """SHA-256 manifest covering lock, checks, summary, all raw block JSONs, and all raw block NPZs."""
    files = (
        ["lock.json", "checks.json", "summary.json"]
        + sorted(p.name for p in out.glob("block-*.json"))
        + sorted(p.name for p in out.glob("block-*.npz"))
    )
    return "".join(sha256((out / f).read_bytes()).hexdigest() + "  " + f + "\n" for f in files)


def _flat_pack(Nx: int, Ny: int, Nz: int) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    ones = np.ones((Nx, Ny, Nz), dtype=np.float64)
    return ones, ones, ones, ones


def _run_flat_references(lib, species: dict[str, Any], fly_pkts: dict[str, tuple[np.ndarray, np.ndarray]],
                         ff_pkts: dict[float, list[tuple[np.ndarray, np.ndarray]]],
                         clk_near: dict[str, Any]) -> dict[str, Any]:
    K_fly_flat = _flat_pack(NX_FLY, NY_FLY, NZ_FLY)
    K_cmp_flat = _flat_pack(N_COMP, N_COMP, N_COMP)

    fly_jobs = list(species.keys())
    with ThreadPoolExecutor(max_workers=8) as pool:
        fly_vals = list(pool.map(
            lambda sp: run_flying_probe(
                lib, fly_pkts[sp][0], fly_pkts[sp][1], K_fly_flat,
                species[sp]["mu"], species[sp]["native"], species[sp]["t0"], species[sp]["t1"],
                compute_ehren=True,
            ),
            fly_jobs,
        ))
    fly_flat = dict(zip(fly_jobs, fly_vals))

    ff_jobs = [("nat_m1", FF_MU_1, True), ("nat_m2", FF_MU_2, True), ("fix_m1", FF_MU_1, False), ("fix_m2", FF_MU_2, False)]
    with ThreadPoolExecutor(max_workers=4) as pool:
        ff_vals = list(pool.map(lambda j: run_resting_freefall(lib, ff_pkts, K_cmp_flat, j[1], j[2]), ff_jobs))
    ff_flat = {j[0]: v for j, v in zip(ff_jobs, ff_vals)}

    clk_jobs = [("nat_A", "A", True), ("nat_B", "B", True), ("fix_A", "A", False), ("fix_B", "B", False)]
    with ThreadPoolExecutor(max_workers=4) as pool:
        clk_vals = list(pool.map(lambda j: run_bound_clock(lib, clk_near, j[1], K_cmp_flat, j[2]), clk_jobs))
    clk_flat = {j[0]: v for j, v in zip(clk_jobs, clk_vals)}

    return {"flying": fly_flat, "resting_freefall": ff_flat, "clocks": clk_flat}


def _evaluate_deterministic_controls(
    lib,
    ops: dict[str, Any],
    mean_near_sym: np.ndarray,
    species: dict[str, Any],
    fly_pkts: dict[str, tuple[np.ndarray, np.ndarray]],
    clk_near: dict[str, Any],
    clk_far: dict[str, Any],
    flat_ref: dict[str, Any],
    stage_amp: int = 5,
) -> dict[str, Any]:
    """Deterministic integrity controls outside the 16-block sign family:
    core-only, anti-well, exact canonical scalar projection, naive smoothing comparator,
    far clock control, homogeneous CB-002 local light-speed check, step-halving,
    and live continuing-CLR 4-branch + A^2 amplitude scan."""
    K_inf = ops["near"]["K_eq"]
    K_anti = 2.0 * K_inf - mean_near_sym
    K_proj = project_scalar_canonical(mean_near_sym / K_inf) * K_inf
    K_smoo = smooth_endpoint_average(mean_near_sym / K_inf) * K_inf

    K_real_fly = embed_bowl(lib, mean_near_sym, K_inf, NX_FLY, NY_FLY, NZ_FLY, R_CUT, core_only=False)
    K_core_fly = embed_bowl(lib, mean_near_sym, K_inf, NX_FLY, NY_FLY, NZ_FLY, R_CUT, core_only=True)
    K_anti_fly = embed_bowl(lib, K_anti, K_inf, NX_FLY, NY_FLY, NZ_FLY, R_CUT, core_only=False)
    K_proj_fly = embed_bowl(lib, K_proj, K_inf, NX_FLY, NY_FLY, NZ_FLY, R_CUT, core_only=False)

    # Flying deterministic controls on mean near bowl
    ctrl_jobs = []
    for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy"):
        for tag, Kp in (("real", K_real_fly), ("core", K_core_fly), ("anti", K_anti_fly), ("proj", K_proj_fly)):
            ctrl_jobs.append((sp, tag, Kp))
    with ThreadPoolExecutor(max_workers=8) as pool:
        ctrl_vals = list(pool.map(
            lambda j: run_flying_probe(
                lib, fly_pkts[j[0]][0], fly_pkts[j[0]][1], j[2],
                species[j[0]]["mu"], species[j[0]]["native"], species[j[0]]["t0"], species[j[0]]["t1"],
                compute_ehren=(j[1] == "real"),
            ),
            ctrl_jobs,
        ))
    fly_ctrl: dict[str, dict[str, Any]] = {sp: {} for sp in species}
    for (sp, tag, _), val in zip(ctrl_jobs, ctrl_vals):
        fly_ctrl[sp][tag] = {
            "daP": val["daP"] - flat_ref["flying"][sp]["daP"],
            "daY": val["daY"] - flat_ref["flying"][sp]["daY"],
            "dT": val["transit_T"] - flat_ref["flying"][sp]["transit_T"],
            "flux_ratio": val["flux_ratio"],
            "max_rel_H_drift": val["max_rel_H_drift"],
            "ehren_rel_residual": val["ehren_rel_residual"],
        }

    # Timestep-halving (dt/2 = 0.025) sensitivity check on ALL FIVE H3 species (flat-subtracted daP and dT)
    dt_half = 0.5 * DT_FLY
    all_fly_sp = ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")
    K_flat_fly = _flat_pack(NX_FLY, NY_FLY, NZ_FLY)
    half_pkts = {
        sp: build_flying_packet(species[sp]["kx"], species[sp]["mu"], species[sp]["t0"], dt=dt_half)
        for sp in all_fly_sp
    }
    h_jobs = [
        (sp, is_real, half_pkts[sp][0], half_pkts[sp][1], K_real_fly if is_real else K_flat_fly)
        for sp in all_fly_sp
        for is_real in (False, True)
    ]
    with ThreadPoolExecutor(max_workers=8) as pool:
        h_vals = list(pool.map(
            lambda j: run_flying_probe(
                lib, j[2], j[3], j[4], species[j[0]]["mu"], species[j[0]]["native"],
                species[j[0]]["t0"], species[j[0]]["t1"], dt_half, PLANES_REL, False,
            ),
            h_jobs,
        ))
    by_sp_half: dict[str, dict[bool, dict[str, Any]]] = {}
    for (sp, is_real, *_), val in zip(h_jobs, h_vals):
        by_sp_half.setdefault(sp, {})[is_real] = val
    per_sp_dt: dict[str, dict[str, Any]] = {}
    for sp in all_fly_sp:
        da_h = by_sp_half[sp][True]["daP"] - by_sp_half[sp][False]["daP"]
        dT_h = by_sp_half[sp][True]["transit_T"] - by_sp_half[sp][False]["transit_T"]
        da_ref = fly_ctrl[sp]["real"]["daP"]
        dT_ref = fly_ctrl[sp]["real"]["dT"]
        per_sp_dt[sp] = {
            "daP_dt_half": float(da_h),
            "daP_rel_diff": float(abs(da_h - da_ref) / max(abs(da_ref), 1e-30)),
            "dT_dt_half": float(dT_h),
            "dT_rel_diff": float(abs(dT_h - dT_ref) / max(abs(dT_ref), 1e-30)),
            "dT_same_sign": bool(dT_h * dT_ref > 0.0),
        }
    dt_half_check = {
        "dt_primary": float(DT_FLY),
        "dt_half": float(dt_half),
        "per_species": per_sp_dt,
        "max_daP_rel_diff": float(max(v["daP_rel_diff"] for v in per_sp_dt.values())),
        "max_dT_rel_diff": float(max(v["dT_rel_diff"] for v in per_sp_dt.values())),
        "all_dT_same_sign": bool(all(v["dT_same_sign"] for v in per_sp_dt.values())),
    }

    # Bound clocks on mean near bowl: real vs exact scalar proj vs naive smoothing vs anti vs far location + dt/2
    K_real_c = embed_bowl(lib, mean_near_sym, K_inf, N_COMP, N_COMP, N_COMP, R_CUT, core_only=False)
    K_proj_c = embed_bowl(lib, K_proj, K_inf, N_COMP, N_COMP, N_COMP, R_CUT, core_only=False)
    K_smoo_c = embed_bowl(lib, K_smoo, K_inf, N_COMP, N_COMP, N_COMP, R_CUT, core_only=False)
    K_anti_c = embed_bowl(lib, K_anti, K_inf, N_COMP, N_COMP, N_COMP, R_CUT, core_only=False)
    K_flat_c = _flat_pack(N_COMP, N_COMP, N_COMP)

    clk_ctrl_jobs = []
    for cname, wh, nat in (("nat_A", "A", True), ("nat_B", "B", True), ("fix_A", "A", False), ("fix_B", "B", False)):
        for tag, Kp, clk_obj in (
            ("real", K_real_c, clk_near),
            ("proj", K_proj_c, clk_near),
            ("smoo", K_smoo_c, clk_near),
            ("anti", K_anti_c, clk_near),
            ("far_site", K_real_c, clk_far),
            ("far_flat", K_flat_c, clk_far),
        ):
            clk_ctrl_jobs.append((cname, tag, clk_obj, wh, Kp, nat))
    with ThreadPoolExecutor(max_workers=8) as pool:
        clk_ctrl_vals = list(pool.map(lambda j: run_bound_clock(lib, j[2], j[3], j[4], j[5]), clk_ctrl_jobs))
    clk_ctrl: dict[str, dict[str, Any]] = {c: {} for c in ("nat_A", "nat_B", "fix_A", "fix_B")}
    for (cname, tag, _, _, _, _), val in zip(clk_ctrl_jobs, clk_ctrl_vals):
        wf = flat_ref["clocks"][cname]["w_true"]
        clk_ctrl[cname][tag] = {
            "w_true": val["w_true"],
            "dnu_rel": (val["w_true"] - wf) / wf,
            "rayleigh_pred": val["rayleigh_pred"],
        }
    # Far-site redshift relative to far-site flat (should be ~0 since r = 16 > R_cut = 11.5)
    for cname in clk_ctrl:
        wf_far = clk_ctrl[cname]["far_flat"]["w_true"]
        clk_ctrl[cname]["far_site_dnu_rel"] = (clk_ctrl[cname]["far_site"]["w_true"] - wf_far) / wf_far

    # CB-002 homogeneous local light-speed invariance calibration
    hom_local_speed = run_homogeneous_local_speed_calibration(lib, clk_near)

    # Live continuing-CLR 4-branch isolation (src=On/Off x fb=On/Off) + A^2 amplitude scan on mean near bowl
    K_init_src = mean_near_sym.copy()
    K_init_zero = np.full_like(mean_near_sym, K_inf)
    t0_amp, t1_amp = -36.0, 40.0
    th_amp0, p_amp0 = build_flying_packet(species["mass_heavy"]["kx"], species["mass_heavy"]["mu"], t0_amp)
    amp_jobs = []
    for a_idx, amp in enumerate((1e-4, 1e-3, 1e-2)):
        scale = amp / AMP_PRIM
        k0, k1 = make_philox_key(stage_amp, a_idx, sub_id=2)
        for fb in (True, False):
            amp_jobs.append((amp, fb, th_amp0 * scale, p_amp0 * scale, k0, k1))
    # Also 4-branch check for null at primary amplitude
    k0_n4, k1_n4 = make_philox_key(stage_amp, 10, sub_id=3)
    four_branch_jobs = [
        ("src_on_fb_on",   True,  True),
        ("src_off_fb_on",  False, True),
        ("src_on_fb_off",  True,  False),
        ("src_off_fb_off", False, False),
    ]
    with ThreadPoolExecutor(max_workers=8) as pool:
        f_amp = [pool.submit(
            run_live_clr_passage,
            lib, j[2], j[3], species["mass_heavy"]["mu"], True, ops["near"],
            K_init_src, True, j[1], t0_amp, t1_amp, j[4], j[5],
        ) for j in amp_jobs]
        f_n4 = [pool.submit(
            run_live_clr_passage,
            lib, fly_pkts["null"][0], fly_pkts["null"][1], 0.0, True, ops["near"],
            K_init_src if j[1] else K_init_zero, j[1], j[2],
            species["null"]["t0"], species["null"]["t1"], k0_n4, k1_n4,
        ) for j in four_branch_jobs]
        amp_res_list = [f.result() for f in f_amp]
        n4_res_list = [f.result() for f in f_n4]

    amp_scan: dict[str, Any] = {}
    by_amp: dict[float, dict[bool, dict[str, Any]]] = {}
    for (amp, fb, *_), r in zip(amp_jobs, amp_res_list):
        by_amp.setdefault(amp, {})[fb] = r
    for amp in (1e-4, 1e-3, 1e-2):
        r_on = by_amp[amp][True]
        r_off = by_amp[amp][False]
        wake_diff = r_on["K_final_L"] - r_off["K_final_L"]
        amp_scan[f"A_{amp:.0e}"] = {
            "amplitude": float(amp),
            "peak_fb_l2": float(r_on["peak_fb_l2"]),
            "wake_K_l2": float(np.linalg.norm(wake_diff)),
            "wake_K_max_abs": float(np.max(np.abs(wake_diff))),
            "jump_rel_err_Wabs": float(r_on["jump_rel_err_Wabs"]),
            "work_rel_err_H0": float(r_on["work_rel_err_H0"]),
            "work_rel_err_Wabs": float(r_on["work_rel_err_Wabs"]),
            "rms_dK_evol": float(r_on["rms_dK_evol"]),
        }
    fb_1e4 = amp_scan["A_1e-04"]["peak_fb_l2"]
    fb_1e3 = amp_scan["A_1e-03"]["peak_fb_l2"]
    fb_1e2 = amp_scan["A_1e-02"]["peak_fb_l2"]
    amp_scan["fb_scaling_1e3_over_1e4"] = float(fb_1e3 / max(fb_1e4, 1e-30))
    amp_scan["fb_scaling_1e2_over_1e3"] = float(fb_1e2 / max(fb_1e3, 1e-30))

    null_four_branch = {}
    for (tag, _, _), r in zip(four_branch_jobs, n4_res_list):
        r_clean = {k: v for k, v in r.items() if k != "K_final_L"}
        null_four_branch[tag] = r_clean
    null_four_branch["wake_K_l2_src_on"] = float(np.linalg.norm(n4_res_list[0]["K_final_L"] - n4_res_list[2]["K_final_L"]))
    null_four_branch["wake_K_l2_src_off"] = float(np.linalg.norm(n4_res_list[1]["K_final_L"] - n4_res_list[3]["K_final_L"]))

    return {
        "flying_mean_bowl": fly_ctrl,
        "dt_halving": dt_half_check,
        "clocks_mean_bowl": clk_ctrl,
        "homogeneous_local_speed_cb002": hom_local_speed,
        "live_clr_amplitude_scan": amp_scan,
        "live_clr_null_four_branch": null_four_branch,
    }


def _submit_block_jobs(
    pool: ThreadPoolExecutor,
    lib,
    b: int,
    bowl_near: dict[str, Any],
    bowl_far: dict[str, Any],
    ops: dict[str, Any],
    species: dict[str, Any],
    fly_pkts: dict[str, tuple[np.ndarray, np.ndarray]],
    ff_pkts: dict[float, list[tuple[np.ndarray, np.ndarray]]],
    clk_near: dict[str, Any],
    stage_live: int = 4,
) -> dict[str, Any]:
    """Submit all confirmatory jobs for ONE block onto a shared ThreadPoolExecutor (bit-exact deterministic)."""
    K_near_sym = bowl_near["K_sym"]
    K_far_sym = bowl_far["K_sym"]
    K_inf_n = ops["near"]["K_eq"]
    K_inf_f = ops["far"]["K_eq"]

    K_near_proj = project_scalar_canonical(K_near_sym / K_inf_n) * K_inf_n
    K_near_fly = embed_bowl(lib, K_near_sym, K_inf_n, NX_FLY, NY_FLY, NZ_FLY, R_CUT, core_only=False)
    K_near_proj_fly = embed_bowl(lib, K_near_proj, K_inf_n, NX_FLY, NY_FLY, NZ_FLY, R_CUT, core_only=False)
    K_far_fly = embed_bowl(lib, K_far_sym, K_inf_f, NX_FLY, NY_FLY, NZ_FLY, R_CUT, core_only=False)
    K_near_cmp = embed_bowl(lib, K_near_sym, K_inf_n, N_COMP, N_COMP, N_COMP, R_CUT, core_only=False)

    fly_specs = [("near", sp, K_near_fly) for sp in ("null", "mass_light", "mass_heavy", "fix_light", "fix_heavy")] + [
        ("far", "null", K_far_fly)
    ]
    # Primary H4 comparators evaluate strictly on the canonical site-mean-preserving scalar field K_scalar;
    # full-field born_full_scalar is retained alongside as a diagnostic isolating directional-stress contribution.
    born_specs = [
        ("born_scalar", sp, 1.0, K_near_proj_fly) for sp in ("null", "mass_light", "mass_heavy")
    ] + [
        ("born_gr", sp, 2.0, K_near_proj_fly) for sp in ("null", "mass_light", "mass_heavy")
    ] + [
        ("born_full_scalar", sp, 1.0, K_near_fly) for sp in ("null", "mass_light", "mass_heavy")
    ]
    ff_specs = [("nat_m1", FF_MU_1, True), ("nat_m2", FF_MU_2, True), ("fix_m1", FF_MU_1, False), ("fix_m2", FF_MU_2, False)]
    clk_specs = [("nat_A", "A", True), ("nat_B", "B", True), ("fix_A", "A", False), ("fix_B", "B", False)]

    K_zero_L = np.full_like(K_near_sym, K_inf_n)
    k0_n, k1_n = make_philox_key(stage_live, b, sub_id=4)
    k0_m, k1_m = make_philox_key(stage_live, b, sub_id=5)
    live_specs = [
        ("mass_heavy", "src_on_fb_on",  species["mass_heavy"]["mu"], True, K_near_sym, True,  k0_m, k1_m),
        ("mass_heavy", "src_off_fb_on", species["mass_heavy"]["mu"], True, K_zero_L,   False, k0_m, k1_m),
        ("null",       "src_on_fb_on",  0.0,                         True, K_near_sym, True,  k0_n, k1_n),
        ("null",       "src_off_fb_on", 0.0,                         True, K_zero_L,   False, k0_n, k1_n),
    ]

    f_live = [pool.submit(
        run_live_clr_passage, lib, fly_pkts[sp][0], fly_pkts[sp][1], mu, nat, ops["near"],
        K_in, has_src, True, species[sp]["t0"], species[sp]["t1"], k0, k1,
    ) for sp, _, mu, nat, K_in, has_src, k0, k1 in live_specs]
    f_fly = [pool.submit(
        run_flying_probe, lib, fly_pkts[sp][0], fly_pkts[sp][1], Kp,
        species[sp]["mu"], species[sp]["native"], species[sp]["t0"], species[sp]["t1"],
        DT_FLY, PLANES_REL, True, 0,
    ) for _, sp, Kp in fly_specs]
    f_born = [pool.submit(
        run_flying_born_comparator, lib, fly_pkts[sp][0], fly_pkts[sp][1], Kb,
        species[sp]["mu"], True, bsc, species[sp]["t0"], species[sp]["t1"], DT_FLY, PLANES_REL,
    ) for _, sp, bsc, Kb in born_specs]
    f_clk = [pool.submit(run_bound_clock, lib, clk_near, wh, K_near_cmp, nat) for _, wh, nat in clk_specs]
    f_ff = [pool.submit(run_resting_freefall, lib, ff_pkts, K_near_cmp, mu, nat) for _, mu, nat in ff_specs]
    return dict(
        b=b, bowl_near=bowl_near, bowl_far=bowl_far,
        fly_specs=fly_specs, born_specs=born_specs, ff_specs=ff_specs, clk_specs=clk_specs, live_specs=live_specs,
        f_live=f_live, f_fly=f_fly, f_born=f_born, f_clk=f_clk, f_ff=f_ff,
    )


def _collect_block_results(handle: dict[str, Any]) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    res_fly = [f.result() for f in handle["f_fly"]]
    res_born = [f.result() for f in handle["f_born"]]
    res_ff = [f.result() for f in handle["f_ff"]]
    res_clk = [f.result() for f in handle["f_clk"]]
    res_live = [f.result() for f in handle["f_live"]]

    flying_near = {sp: v for (reg, sp, _), v in zip(handle["fly_specs"], res_fly) if reg == "near"}
    flying_far = {sp: v for (reg, sp, _), v in zip(handle["fly_specs"], res_fly) if reg == "far"}
    born_scalar = {sp: v for (tag, sp, _, _), v in zip(handle["born_specs"], res_born) if tag == "born_scalar"}
    born_gr = {sp: v for (tag, sp, _, _), v in zip(handle["born_specs"], res_born) if tag == "born_gr"}
    born_full_scalar = {sp: v for (tag, sp, _, _), v in zip(handle["born_specs"], res_born) if tag == "born_full_scalar"}
    resting_ff = {nm: v for (nm, _, _), v in zip(handle["ff_specs"], res_ff)}
    clocks = {nm: v for (nm, _, _), v in zip(handle["clk_specs"], res_clk)}

    live_clr: dict[str, dict[str, Any]] = {"null": {}, "mass_heavy": {}}
    live_finals: dict[str, np.ndarray] = {}
    for (sp, br, *_), val in zip(handle["live_specs"], res_live):
        Kf = val.pop("K_final_L")
        live_clr[sp][br] = val
        if br == "src_on_fb_on":
            live_finals[f"K_live_{sp}_final"] = Kf

    bowl_near = handle["bowl_near"]
    bowl_far = handle["bowl_far"]
    bowl_near_meta = {k: v for k, v in bowl_near.items() if k not in ("K_raw", "K_sym", "K_final")}
    bowl_far_meta = {k: v for k, v in bowl_far.items() if k not in ("K_raw", "K_sym", "K_final")}

    row = {
        "block": int(handle["b"]),
        "bowl_near_meta": bowl_near_meta,
        "bowl_far_meta": bowl_far_meta,
        "flying_near": flying_near,
        "flying_far": flying_far,
        "born_scalar": born_scalar,
        "born_gr": born_gr,
        "born_full_scalar": born_full_scalar,
        "resting_freefall": resting_ff,
        "clocks": clocks,
        "live_clr": live_clr,
    }
    npz_arrays = {
        "K_near_raw": bowl_near["K_raw"],
        "K_near_sym": bowl_near["K_sym"],
        "K_far_raw": bowl_far["K_raw"],
        "K_far_sym": bowl_far["K_sym"],
        **live_finals,
    }
    return row, npz_arrays


def _evaluate_one_block(
    lib,
    b: int,
    bowl_near: dict[str, Any],
    bowl_far: dict[str, Any],
    ops: dict[str, Any],
    species: dict[str, Any],
    fly_pkts: dict[str, tuple[np.ndarray, np.ndarray]],
    ff_pkts: dict[float, list[tuple[np.ndarray, np.ndarray]]],
    clk_near: dict[str, Any],
    stage_live: int = 4,
) -> tuple[dict[str, Any], dict[str, np.ndarray]]:
    """Run all confirmatory observables (flying 5+1, Born scalar+GR, free-fall 4, clocks 4, live-CLR 4) for ONE block."""
    with ThreadPoolExecutor(max_workers=8) as pool:
        h = _submit_block_jobs(pool, lib, b, bowl_near, bowl_far, ops, species, fly_pkts, ff_pkts, clk_near, stage_live)
        return _collect_block_results(h)


def evaluate_gates(
    ops: dict[str, Any],
    prim: dict[str, Any],
    det: dict[str, Any],
    block_ledgers: list[dict[str, Any]],
) -> tuple[dict[str, bool], float]:
    """Evaluate the nine deterministic integrity gates G1-G9 (strictly outside the 10-test Holm family)."""
    fly_m = det["flying_mean_bowl"]
    max_core_frac = max(abs(fly_m[sp]["core"]["daP"]) / max(abs(fly_m[sp]["real"]["daP"]), 1e-30)
                        for sp in ("null", "mass_light", "mass_heavy"))
    anti_ok = all(
        fly_m[sp]["anti"]["daP"] * fly_m[sp]["real"]["daP"] < 0.0
        and abs(fly_m[sp]["anti"]["daP"] + fly_m[sp]["real"]["daP"]) / max(abs(fly_m[sp]["real"]["daP"]), 1e-30) < 0.05
        for sp in ("null", "mass_light", "mass_heavy")
    )
    hom_ok = all(
        abs(r["c_local_nat_A"] - 1.0) < 1e-3 and abs(r["c_local_nat_B"] - 1.0) < 1e-3 and r["nat_B_over_A_ratio_err"] < 1e-4
        for r in det["homogeneous_local_speed_cb002"]
    )
    amp = det["live_clr_amplitude_scan"]
    amp_ok = (
        95.0 <= amp["fb_scaling_1e3_over_1e4"] <= 105.0
        and 95.0 <= amp["fb_scaling_1e2_over_1e3"] <= 105.0
        and amp["A_1e-02"]["wake_K_l2"] > 0.0
    )
    dth = det["dt_halving"]
    gates = {
        "G1_engine_and_adjoint": bool(
            prim["max_bessel_err"] < 1e-14
            and prim["slice_detailed_balance_err"] < 5e-3
            and prim["two_sheet_energy_rel_err"] < 1e-13
            and prim["two_sheet_antisymmetry_err"] < 1e-13
            and prim["embedding_adjoint_rel_err"] < 1e-13
        ),
        "G2_operating_points_and_stationarity": bool(
            ops["near"]["positive_stable_branch"]
            and ops["far"]["positive_stable_branch"]
            and ops["near"]["drift_gap"] < ops["far"]["drift_gap"]
            and all(l["stationary_near"] and l["stationary_far"] and l["all_finite"] for l in block_ledgers)
        ),
        "G3_core_and_antiwell_controls": bool(max_core_frac < 0.10 and anti_ok),
        "G4_flux_and_symplectic_drift": bool(
            all(0.985 <= l["flux_range"][0] and l["flux_range"][1] <= 1.015 for l in block_ledgers)
            and all(
                l["max_Hmod_drift_fly"] < 1e-5 and l["max_Hmod_drift_ff"] < 1e-5 and l["max_Hmod_drift_clk"] < 1e-5
                and l["max_H_drift_fly"] < 1e-4 and l["max_H_drift_ff"] < 1e-2 and l["max_H_drift_clk"] < 1e-2
                for l in block_ledgers
            )
        ),
        "G5_harmonic_ehrenfest_and_dt_convergence": bool(
            all(l["max_ehren_fly"] < 1e-6 and l["max_ehren_ff"] < 1e-3 for l in block_ledgers)
            and dth["max_daP_rel_diff"] < 0.02
            and dth["max_dT_rel_diff"] < 0.02
            and dth["all_dT_same_sign"]
        ),
        "G6_scalar_projection_site_mean_preserved": bool(
            all(l["site_mean_proj_err"] < 1e-13 for l in block_ledgers)
        ),
        "G7_clock_invariants_and_cb002_local_speed": bool(
            all(l["fixed_clock_shift_err"] < 1e-3 for l in block_ledgers)
            and hom_ok
            and all(abs(det["clocks_mean_bowl"][c]["far_site_dnu_rel"]) < 1e-7 for c in ("nat_A", "nat_B"))
        ),
        "G8_live_clr_active_motion_and_work_balance": bool(
            all(l["min_live_rms_dK_src"] > 1e-6 and l["min_live_K"] > 0.5 for l in block_ledgers)
            and all(
                l["max_live_jump_rel_H0"] < 1e-12
                and l["max_live_jump_rel_Wabs"] < 1e-5
                and l["max_live_work_rel_H0"] < 1e-5
                for l in block_ledgers
            )
        ),
        "G9_live_clr_reciprocal_backreaction_a2_scaling": bool(amp_ok),
    }
    return gates, float(max_core_frac)


def rebuild(out: Path) -> dict[str, Any]:
    """Deterministically reconstruct full summary, gates, ledgers, Holm tests, and verdicts strictly from raw files."""
    checks = json.loads((out / "checks.json").read_bytes())
    flat_ref = checks["flat_reference"]
    species = checks["species_calibration"]
    ops = checks["operating_points"]
    det = checks["deterministic_controls"]
    prim = checks["engine_primitives"]

    npz_files = sorted(out.glob("block-*.npz"))
    json_files = sorted(out.glob("block-*.json"))
    assert len(npz_files) == N_BLOCKS and len(json_files) == N_BLOCKS

    block_ledgers, block_metrics = [], []
    philox_keys_seen: set[tuple[int, int]] = set()
    for b in range(N_BLOCKS):
        row = json.loads((out / f"block-{b:02d}.json").read_bytes())
        assert row["block"] == b
        with np.load(out / f"block-{b:02d}.npz", allow_pickle=False) as f:
            assert set(f.files) >= {"K_near_raw", "K_near_sym", "K_far_raw", "K_far_sym"}
            assert f["K_near_sym"].shape == (L_BOWL, L_BOWL, L_BOWL, 3)
            assert np.all(np.isfinite(f["K_near_sym"])) and np.all(np.isfinite(f["K_far_sym"]))
        for kpair in (
            tuple(row["bowl_near_meta"]["philox_key"]),
            tuple(row["bowl_far_meta"]["philox_key"]),
            tuple(row["live_clr"]["null"]["src_on_fb_on"]["philox_key"]),
            tuple(row["live_clr"]["mass_heavy"]["src_on_fb_on"]["philox_key"]),
        ):
            assert kpair not in philox_keys_seen, f"Duplicate Philox key {kpair}"
            philox_keys_seen.add(kpair)
        block_ledgers.append(check_block_ledger(row))
        block_metrics.append(compute_block_metrics(row, flat_ref, species))

    gates, max_core_frac = evaluate_gates(ops, prim, det, block_ledgers)
    summary = summarize_study(block_metrics, gates)
    summary["block_ledgers"] = block_ledgers
    summary["block_metrics"] = block_metrics
    summary["philox_namespace"] = hex(PHILOX_NAMESPACE)
    summary["n_unique_philox_keys"] = len(philox_keys_seen)
    summary["max_core_deflection_frac"] = float(max_core_frac)
    return summary


def run(head: str, foundation: Path, out: Path) -> None:
    t_wall = time.perf_counter()
    clean(HERE, head)
    clean(foundation, PIN)
    meta = dict(
        head=head,
        pre_run_bundle_sha256=bundle(),
        foundation=PIN,
        c99_sha256=C99_SHA256,
        philox_namespace=hex(PHILOX_NAMESPACE),
        python=sys.version.split()[0],
        clang=subprocess.check_output(["clang", "--version"], text=True).splitlines()[0],
        numpy=np.__version__,
        scipy=scipy.__version__,
        mpmath=mpmath.__version__,
    )
    out.mkdir(parents=True, exist_ok=False)
    (out / "lock.json").write_bytes(encode(meta))
    print("CB-004 lock:", meta, flush=True)

    with TemporaryDirectory() as tmp:
        lib = compile_engine(tmp)
        prim = check_engine_primitives(lib)
        print("Engine primitives:", prim, flush=True)

        ops = calibrate_uniform_operating_points(lib, stage_id=1)
        print("L=24 operating points:", {k: {m: round(v[m], 6) for m in ("c_mean", "K_eq", "beta_eq", "drift_gap")} for k, v in ops.items()}, flush=True)

        species = calibrate_flying_species()
        fly_pkts = {
            sp: build_flying_packet(species[sp]["kx"], species[sp]["mu"], species[sp]["t0"])
            for sp in species
        }
        ff_pkts = build_resting_freefall_packets()
        clk_near = build_identical_eigenvector_clocks(N_COMP, CLK_OFFSET_Y)
        clk_far = build_identical_eigenvector_clocks(N_COMP, CLK_FAR_OFFSET_Y)

        flat_ref = _run_flat_references(lib, species, fly_pkts, ff_pkts, clk_near)
        print(f"Flat references ready ({time.perf_counter() - t_wall:.1f}s)", flush=True)

        bowls = generate_bowl_ensemble(lib, ops, n_blocks=N_BLOCKS, max_workers=8)
        print(f"Generated {N_BLOCKS} near + {N_BLOCKS} far L=24 living bowls ({time.perf_counter() - t_wall:.1f}s)", flush=True)

        mean_near_sym = np.mean([blk["K_sym"] for blk in bowls["near"]], axis=0)
        det = _evaluate_deterministic_controls(lib, ops, mean_near_sym, species, fly_pkts, clk_near, clk_far, flat_ref)
        print(f"Deterministic controls done ({time.perf_counter() - t_wall:.1f}s)", flush=True)

        checks_payload = {
            "engine_primitives": prim,
            "operating_points": ops,
            "species_calibration": species,
            "clock_spec": {
                "lamA": clk_near["lamA"], "lamB": clk_near["lamB"],
                "wA": clk_near["wA"], "wB": clk_near["wB"],
                "bond_frac_A": clk_near["bond_frac_A"], "bond_frac_B": clk_near["bond_frac_B"],
                "exact_fixed_ratio": clk_near["exact_fixed_ratio"],
                "r_rms": clk_near["r_rms"], "bnd_leak": clk_near["bnd_leak"],
            },
            "flat_reference": flat_ref,
            "deterministic_controls": det,
        }
        (out / "checks.json").write_bytes(encode(checks_payload))

        with ThreadPoolExecutor(max_workers=8) as pool:
            for b0 in range(0, N_BLOCKS, 4):
                batch_end = min(b0 + 4, N_BLOCKS)
                handles = [
                    _submit_block_jobs(pool, lib, b, bowls["near"][b], bowls["far"][b], ops, species, fly_pkts, ff_pkts, clk_near)
                    for b in range(b0, batch_end)
                ]
                for b, h in zip(range(b0, batch_end), handles):
                    row, npz_arrays = _collect_block_results(h)
                    (out / f"block-{b:02d}.json").write_bytes(encode(row))
                    np.savez_compressed(out / f"block-{b:02d}.npz", **dict(sorted(npz_arrays.items())))
                    print(f"Recorded block-{b:02d} ({time.perf_counter() - t_wall:.1f}s)", flush=True)

    summary = rebuild(out)
    (out / "summary.json").write_bytes(encode(summary))
    clean(HERE, head)
    clean(foundation, PIN)
    (out / "SHA256SUMS").write_text(manifest(out))
    print("CB-004 gates:", summary["gates"], flush=True)
    print("CB-004 verdicts:", summary["verdicts"], flush=True)
    print(f"Total elapsed: {time.perf_counter() - t_wall:.1f}s", flush=True)


if __name__ == "__main__":
    if sys.argv[1] == "verify":
        out = Path(sys.argv[2])
        meta = json.loads((out / "lock.json").read_bytes())
        assert meta["pre_run_bundle_sha256"] == bundle() and meta["foundation"] == PIN
        assert meta["c99_sha256"] == C99_SHA256
        assert manifest(out) == (out / "SHA256SUMS").read_text()
        assert encode(rebuild(out)) == (out / "summary.json").read_bytes()
        print("Verified CB-004 bundle digest, SHA256SUMS, all 16 living-bowl blocks, 9 gates, 10 Holm tests, and 3 verdicts.")
    else:
        run(sys.argv[1], Path(sys.argv[2]), Path(sys.argv[3]))

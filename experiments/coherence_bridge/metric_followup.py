"""CB-006 post-lock diagnostic autopsy and interactive visual explorer builder.

Reads ONLY the locked confirmatory archive `receipts/cb-006/`, runs read-only
post-lock Rayleigh tidal-gradient decomposition & zero-tidal uniform-shift clock
controls for H6, writes `receipts/metric-006-followup.json`, and renders
`metric-006.html` from `metric_view.html.in`.
"""
from __future__ import annotations

import json
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import Any

import numpy as np

from metric_controls import CLK_A_MU, CLK_B_MU, N_COMP, R_CUT, build_bound_clock_eigenvector
from metric_engine import compile_engine, embed_bowl

HERE = Path(__file__).resolve().parent
RECEIPTS = HERE / "receipts" / "cb-006"
OUT_JSON = HERE / "receipts" / "metric-006-followup.json"
TMPL = HERE / "metric_view.html.in"
OUT_HTML = HERE / "metric-006.html"


def _stat(vals: list[float]) -> dict[str, float]:
    a = np.asarray(vals, dtype=np.float64)
    sd = float(np.std(a, ddof=1)) if len(a) > 1 else 0.0
    return {
        "mean": float(np.mean(a)),
        "sd": sd,
        "se": float(sd / np.sqrt(len(a))) if len(a) > 1 else 0.0,
        "min": float(np.min(a)),
        "max": float(np.max(a)),
    }


def _clock_tidal_autopsy(blocks: list[dict[str, Any]]) -> dict[str, Any]:
    """Decompose the H6 lapse finite-cavity tidal-gradient bias vs uniform zero-tidal control."""
    clk = build_bound_clock_eigenvector()
    v11 = clk["v11"]
    N = N_COMP
    c0 = N // 2
    mh = 5

    def _embed(y_off: int, mu_pair: tuple[float, float]) -> tuple[np.ndarray, np.ndarray]:
        cy = (c0 + y_off) % N
        v32 = np.zeros((N, N, N), dtype=np.float64)
        mu2 = np.full((N, N, N), mu_pair[1], dtype=np.float64)
        mu2[c0, cy, c0] = mu_pair[0]
        for dx in range(-mh, mh + 1):
            for dy in range(-mh, mh + 1):
                for dz in range(-mh, mh + 1):
                    v32[(c0 + dx) % N, (cy + dy) % N, (c0 + dz) % N] = v11[dx + mh, dy + mh, dz + mh]
        return v32, mu2

    v_near, muA_near = _embed(4, CLK_A_MU)
    _, muB_near = _embed(4, CLK_B_MU)
    v_far, muA_far = _embed(16, CLK_A_MU)
    _, muB_far = _embed(16, CLK_B_MU)

    dxn = np.roll(v_near, -1, 0) - v_near
    dyn = np.roll(v_near, -1, 1) - v_near
    dzn = np.roll(v_near, -1, 2) - v_near
    E_bond = float(np.sum(dxn * dxn + dyn * dyn + dzn * dzn))
    E_muA = float(np.sum(muA_near * v_near * v_near))
    E_muB = float(np.sum(muB_near * v_near * v_near))

    def _rayleigh_pair(Kx: np.ndarray, Ky: np.ndarray, Kz: np.ndarray, Ss: np.ndarray) -> dict[str, float]:
        def _eval(v: np.ndarray, mu2: np.ndarray, lam: float, is_dual: bool) -> float:
            dx = np.roll(v, -1, 0) - v
            dy = np.roll(v, -1, 1) - v
            dz = np.roll(v, -1, 2) - v
            dL = float(np.sum((Kx - 1.0) * dx * dx + (Ky - 1.0) * dy * dy + (Kz - 1.0) * dz * dz))
            if is_dual:
                return dL / (2.0 * lam) + 0.5 * float(np.sum((Ss - 1.0) * v * v))
            dR = float(np.sum((Ss - 1.0) * mu2 * v * v))
            return (dL + dR) / (2.0 * lam)

        dA_d = _eval(v_near, muA_near, clk["lamA"], True) - _eval(v_far, muA_far, clk["lamA"], True)
        dB_d = _eval(v_near, muB_near, clk["lamB"], True) - _eval(v_far, muB_far, clk["lamB"], True)
        dA_l = _eval(v_near, muA_near, clk["lamA"], False) - _eval(v_far, muA_far, clk["lamA"], False)
        dB_l = _eval(v_near, muB_near, clk["lamB"], False) - _eval(v_far, muB_far, clk["lamB"], False)
        return {"ray_dual": float(dA_d / dB_d), "ray_lapse": float(dA_l / dB_l)}

    def _spatial_avgs(Kx: np.ndarray, Ky: np.ndarray, Kz: np.ndarray, Ss: np.ndarray) -> dict[str, float]:
        def _one(v: np.ndarray, muA: np.ndarray, muB: np.ndarray) -> tuple[float, float, float, float]:
            dx = np.roll(v, -1, 0) - v
            dy = np.roll(v, -1, 1) - v
            dz = np.roll(v, -1, 2) - v
            sb = float(np.sum((Kx - 1.0) * dx * dx + (Ky - 1.0) * dy * dy + (Kz - 1.0) * dz * dz)) / E_bond
            ss = float(np.sum((Ss - 1.0) * v * v))
            sA = float(np.sum((Ss - 1.0) * muA * v * v)) / E_muA
            sB = float(np.sum((Ss - 1.0) * muB * v * v)) / E_muB
            return sb, ss, sA, sB

        n = _one(v_near, muA_near, muB_near)
        f = _one(v_far, muA_far, muB_far)
        d = [a - b for a, b in zip(n, f)]
        return {
            "delta_s_bond": float(d[0]),
            "delta_s_site": float(d[1]),
            "delta_s_muA_shell": float(d[2]),
            "delta_s_muB_ctr_shell": float(d[3]),
            "bond_over_site": float(d[0] / d[1]),
            "muA_over_muB": float(d[2] / d[3]),
        }

    # Zero-tidal uniform-shift control (exact s = 1 - 1e-4 at near, 1 at far)
    eps = -1.0e-4
    u_ones = np.ones((N, N, N), dtype=np.float64)
    u_shift = np.full((N, N, N), 1.0 + eps, dtype=np.float64)

    def _eval_uniform(is_dual: bool) -> float:
        def _ev(v: np.ndarray, mu2: np.ndarray, lam: float) -> float:
            dx = np.roll(v, -1, 0) - v
            dy = np.roll(v, -1, 1) - v
            dz = np.roll(v, -1, 2) - v
            dL = float(np.sum(eps * (dx * dx + dy * dy + dz * dz)))
            if is_dual:
                return dL / (2.0 * lam) + 0.5 * eps * float(np.sum(v * v))
            return (dL + eps * float(np.sum(mu2 * v * v))) / (2.0 * lam)

        return float(_ev(v_near, muA_near, clk["lamA"]) / _ev(v_near, muB_near, clk["lamB"]))

    uniform_dual = _eval_uniform(True)
    uniform_lapse = _eval_uniform(False)
    del u_ones, u_shift

    with TemporaryDirectory() as td:
        lib = compile_engine(td)
        s_list = []
        per_block_tidal = []
        for b in blocks:
            bid = b["block"]
            npz = np.load(RECEIPTS / f"block-{bid:02d}.npz")
            s_phys = npz["K_sc_phys"] / float(b["calib"]["near"]["K_eq"])
            s_list.append(s_phys)
            Kx, Ky, Kz, Ss = embed_bowl(lib, s_phys, 1.0, N, N, N, R_CUT)
            av = _spatial_avgs(Kx, Ky, Kz, Ss)
            s3 = float(Ss[c0, (c0 + 3) % N, c0] - 1.0)
            s4 = float(Ss[c0, (c0 + 4) % N, c0] - 1.0)
            per_block_tidal.append({
                "block": bid,
                "dual_ratio": float(b["clocks"]["dual"]["split_ratio"]),
                "lapse_ratio": float(b["clocks"]["lapse"]["split_ratio"]),
                "ray_dual": float(b["clocks"]["dual"]["rayleigh_split_ratio"]),
                "ray_lapse": float(b["clocks"]["lapse"]["rayleigh_split_ratio"]),
                "shift_B_lapse": float(b["clocks"]["lapse"]["shift_B"]),
                "s_y3": s3,
                "s_y4": s4,
                "muA_over_muB": av["muA_over_muB"],
                "bond_over_site": av["bond_over_site"],
                "h6_pass": bool(b["score"]["wins"]["H6_coord_cavity_clock_split"]),
            })

        s_mean = np.mean(s_list, axis=0)
        Kx, Ky, Kz, Ss = embed_bowl(lib, s_mean, 1.0, N, N, N, R_CUT)
        ens_ray = _rayleigh_pair(Kx, Ky, Kz, Ss)
        ens_av = _spatial_avgs(Kx, Ky, Kz, Ss)
        radial_profile = [
            {"y": y, "ds_site": float(Ss[c0, (c0 + y) % N, c0] - 1.0)}
            for y in range(13)
        ]

    lap_ex = np.array([r["lapse_ratio"] - 1.0 for r in per_block_tidal])
    tidal_mu = np.array([r["muA_over_muB"] - 1.0 for r in per_block_tidal])
    inv_depth = np.array([1.0 / abs(r["shift_B_lapse"]) for r in per_block_tidal])
    corr_mu = float(np.corrcoef(lap_ex, tidal_mu)[0, 1])
    corr_inv = float(np.corrcoef(lap_ex, inv_depth)[0, 1])

    exact_dual = float(clk["exact_dual_split_ratio"])
    return {
        "exact_dual_split": exact_dual,
        "uniform_zero_tidal_dual": uniform_dual,
        "uniform_zero_tidal_lapse": uniform_lapse,
        "center_v2_weight": float(v_near[c0, (c0 + 4) % N, c0] ** 2),
        "center_muA_weight": 0.0,
        "center_muB_weight": float((CLK_B_MU[0] * v_near[c0, (c0 + 4) % N, c0] ** 2) / E_muB),
        "ensemble_mean_ray_dual": ens_ray["ray_dual"],
        "ensemble_mean_ray_lapse": ens_ray["ray_lapse"],
        "ensemble_spatial_avgs": ens_av,
        "y3_over_y4_steepness": float(radial_profile[3]["ds_site"] / radial_profile[4]["ds_site"]),
        "radial_profile": radial_profile,
        "corr_lapse_excess_vs_muA_tidal": corr_mu,
        "corr_lapse_excess_vs_inv_depth": corr_inv,
        "dual_within_3pct_count": int(sum(abs(r["dual_ratio"] - exact_dual) / exact_dual < 0.03 for r in per_block_tidal)),
        "dual_max_rel_err": float(max(abs(r["dual_ratio"] - exact_dual) / exact_dual for r in per_block_tidal)),
        "lapse_within_6pct_count": int(sum(abs(r["lapse_ratio"] - 1.0) < 0.06 for r in per_block_tidal)),
        "dual_gt_lapse_count": int(sum(r["dual_ratio"] > r["lapse_ratio"] for r in per_block_tidal)),
        "dual_minus_lapse_stats": _stat([r["dual_ratio"] - r["lapse_ratio"] for r in per_block_tidal]),
        "per_block": per_block_tidal,
    }


def main() -> None:
    lock = json.loads((RECEIPTS / "lock.json").read_text(encoding="utf-8"))
    checks = json.loads((RECEIPTS / "checks.json").read_text(encoding="utf-8"))
    summary = json.loads((RECEIPTS / "summary.json").read_text(encoding="utf-8"))
    timings = json.loads((RECEIPTS / "timings.json").read_text(encoding="utf-8"))
    blocks = [
        json.loads((RECEIPTS / f"block-{i:02d}.json").read_text(encoding="utf-8"))
        for i in range(16)
    ]

    h6_autopsy = _clock_tidal_autopsy(blocks)
    ledgers = [b["ledger"] for b in blocks]

    per_block = []
    for b in blocks:
        fly = b["flying"]
        act = b["active_tolman"]
        cl = b["closed_recoil"]
        rul = b["ruler"]
        cal = b["calib"]
        sc = b["score"]["metrics"]
        per_block.append({
            "block": b["block"],
            "delta_XY_fixed_beta": float(sc["delta_XY_fixed_beta"]),
            "delta_XY_eq_path": float(sc["delta_XY_eq_path"]),
            "null_dual_over_lapse": float(sc["null_daP_dual_over_lapse"]),
            "null_dual_over_born_dual": float(fly["null"]["dual"]["daP"] / fly["null"]["born_dual"]["daP"]),
            "null_dual_over_born_legacy": float(fly["null"]["dual"]["daP"] / fly["null"]["born_legacy_2b"]["daP"]),
            "heavy_dT18_lapse": float(sc["heavy_dT18_lapse"]),
            "heavy_dT18_dual": float(sc["heavy_dT18_dual"]),
            "heavy_dT12_lapse": float(sc["heavy_dT12_lapse"]),
            "heavy_dT12_dual": float(sc["heavy_dT12_dual"]),
            "ff_wep_dual": float(sc["ff_wep_rel_diff_dual"]),
            "ff_dual_vs_lapse": float(sc["ff_dual_vs_lapse_err"]),
            "clk_dual": float(sc["clk_dual_split_ratio"]),
            "clk_lapse": float(sc["clk_lapse_split_ratio"]),
            "h6_pass": bool(b["score"]["wins"]["H6_coord_cavity_clock_split"]),
            "ruler_slope_dual": float(sc["ruler_slope_dual"]),
            "ruler_c_local_slope": float(sc["ruler_c_local_slope_dual"]),
            "bowl_dual": float(sc["ruler_bowl_contraction_dual"]),
            "bowl_lapse": float(sc["ruler_bowl_contraction_lapse"]),
            "act_clk_dual": float(sc["act_clk_dual_ratio"]),
            "act_clk_lapse": float(sc["act_clk_lapse_ratio"]),
            "act_wf_dual": float(sc["act_wf_dual_ratio"]),
            "act_wf_lapse": float(sc["act_wf_lapse_ratio"]),
            "near_over_far_total": float(sc["near_over_far_amp_total"]),
            "near_over_far_loc": float(sc["near_over_far_amp_loc"]),
            "eq_recoil_ratio": float(cl["equal_comp"]["recoil_ratio_abs"]),
            "eq_vel_ratio": float(cl["equal_comp"]["vel_recoil_ratio_abs"]),
            "eq_gain": float(cl["equal_comp"]["closure_gain"]),
            "mix_gain": float(cl["mixed_comp"]["closure_gain"]),
            "eq_norm_res": float(cl["equal_comp"]["norm_closed_residual"]),
            "mix_norm_res": float(cl["mixed_comp"]["norm_closed_residual"]),
            "mix_P_mat": float(cl["mixed_comp"]["max_P_mat_imbalance"]),
            "eq_P_mat": float(cl["equal_comp"]["max_P_mat_imbalance"]),
            "min_K_all": float(b["ledger"]["min_K_all"]),
            "max_dK_hi": float(b["ledger"]["max_dK_hi_occ"]),
            "max_Pi_hi": float(b["ledger"]["max_Pi_hi_occ"]),
            "val_iso": float(b["ledger"]["val_iso_rel_rms"]),
            "m_0": float(cal["near"]["m_0"]),
        })

    aggregates = {
        "delta_XY_fixed_beta": _stat([r["delta_XY_fixed_beta"] for r in per_block]),
        "delta_XY_eq_path": _stat([r["delta_XY_eq_path"] for r in per_block]),
        "null_dual_over_lapse": _stat([r["null_dual_over_lapse"] for r in per_block]),
        "null_dual_over_born_dual": _stat([r["null_dual_over_born_dual"] for r in per_block]),
        "null_dual_over_born_legacy": _stat([r["null_dual_over_born_legacy"] for r in per_block]),
        "heavy_dT18_lapse": _stat([r["heavy_dT18_lapse"] for r in per_block]),
        "heavy_dT18_dual": _stat([r["heavy_dT18_dual"] for r in per_block]),
        "wep_fly_rel_diff": _stat([b["score"]["metrics"]["wep_fly_rel_diff"] for b in blocks]),
        "mass_dual_over_born_lapse": _stat([b["score"]["metrics"]["mass_dual_over_born_lapse"] for b in blocks]),
        "ff_wep_dual": _stat([r["ff_wep_dual"] for r in per_block]),
        "ff_dual_vs_lapse": _stat([r["ff_dual_vs_lapse"] for r in per_block]),
        "clk_dual": _stat([r["clk_dual"] for r in per_block]),
        "clk_lapse": _stat([r["clk_lapse"] for r in per_block]),
        "ruler_slope_dual": _stat([r["ruler_slope_dual"] for r in per_block]),
        "ruler_c_local_slope": _stat([r["ruler_c_local_slope"] for r in per_block]),
        "bowl_dual": _stat([r["bowl_dual"] for r in per_block]),
        "bowl_lapse": _stat([r["bowl_lapse"] for r in per_block]),
        "act_clk_dual": _stat([r["act_clk_dual"] for r in per_block]),
        "act_clk_lapse": _stat([r["act_clk_lapse"] for r in per_block]),
        "act_wf_dual": _stat([r["act_wf_dual"] for r in per_block]),
        "act_wf_lapse": _stat([r["act_wf_lapse"] for r in per_block]),
        "near_over_far_total": _stat([r["near_over_far_total"] for r in per_block]),
        "near_over_far_loc": _stat([r["near_over_far_loc"] for r in per_block]),
        "eq_recoil_ratio": _stat([r["eq_recoil_ratio"] for r in per_block]),
        "eq_vel_ratio": _stat([r["eq_vel_ratio"] for r in per_block]),
        "eq_gain": _stat([r["eq_gain"] for r in per_block]),
        "mix_gain": _stat([r["mix_gain"] for r in per_block]),
        "eq_norm_res": _stat([r["eq_norm_res"] for r in per_block]),
        "mix_norm_res": _stat([r["mix_norm_res"] for r in per_block]),
        "mix_P_mat": _stat([r["mix_P_mat"] for r in per_block]),
        "eq_P_mat": _stat([r["eq_P_mat"] for r in per_block]),
    }

    ledger_extrema = {
        "min_K_all": float(min(l["min_K_all"] for l in ledgers)),
        "static_min_K": float(checks["static_uclr_validation"]["min_K_overall"]),
        "any_collapse_lt_1p25": bool(any(l["any_collapse_lt_1p25"] for l in ledgers) or checks["static_uclr_validation"]["any_collapse_lt_1p25"]),
        "max_val_iso": float(max(l["val_iso_rel_rms"] for l in ledgers)),
        "max_val_aniso": float(max(l["val_aniso_rel_rms"] for l in ledgers)),
        "max_helicity_iso": float(max(l["max_helicity_isotropy_err"] for l in ledgers)),
        "max_active_euler": float(max(l["max_active_euler_err"] for l in ledgers)),
        "max_active_jump": float(max(l["max_active_jump_err"] for l in ledgers)),
        "max_clock_rayleigh": float(max(l["max_clock_rayleigh_err"] for l in ledgers)),
        "max_ruler_cg": float(max(l["max_ruler_cg_res"] for l in ledgers)),
        "max_y4_rel_dH": float(max(l["max_y4_rel_dH"] for l in ledgers)),
        "max_stage_mom_res": float(max(l["max_stage_momentum_res_err"] for l in ledgers)),
        "max_nyq_occ": float(max(l["max_nyq_occ"] for l in ledgers)),
        "max_q_hi_occ": float(max(l["max_q_hi_occ"] for l in ledgers)),
        "max_p_hi_occ": float(max(l["max_p_hi_occ"] for l in ledgers)),
        "max_dK_hi_occ": float(max(l["max_dK_hi_occ"] for l in ledgers)),
        "max_Pi_hi_occ": float(max(l["max_Pi_hi_occ"] for l in ledgers)),
    }

    payload = {
        "study": "CB-006",
        "git_head": lock["git_head"],
        "pre_run_bundle_sha256": lock["pre_run_bundle_sha256"],
        "c99_sha256": lock["c99_sha256"],
        "foundation_pin": lock["foundation_pin"],
        "timings_sec": timings,
        "gates": summary["gates"],
        "verdicts": summary["verdicts"],
        "wins": summary["wins"],
        "holm_p": summary["holm_p"],
        "holm_pass": summary["holm_pass"],
        "n_holm_pass": summary["n_holm_pass"],
        "setup_meta": lock["setup_meta"],
        "primitives": checks["primitives"],
        "deterministic_controls": checks["deterministic_controls"],
        "static_uclr_validation": checks["static_uclr_validation"],
        "aggregates": aggregates,
        "ledger_extrema": ledger_extrema,
        "h6_tidal_autopsy": h6_autopsy,
        "per_block": per_block,
    }

    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    if TMPL.exists():
        html = TMPL.read_text(encoding="utf-8").replace("__DATA__", json.dumps(payload, separators=(",", ":")))
        OUT_HTML.write_text(html, encoding="utf-8")
        print(f"Wrote {OUT_JSON.name} and {OUT_HTML.name} ({len(html)} bytes)")
    else:
        print(f"Wrote {OUT_JSON.name} (template {TMPL.name} not yet created)")

    print(
        f"H6 Autopsy: uniform_dual={h6_autopsy['uniform_zero_tidal_dual']:.6f}, "
        f"uniform_lapse={h6_autopsy['uniform_zero_tidal_lapse']:.6f}, "
        f"ens_ray_dual={h6_autopsy['ensemble_mean_ray_dual']:.6f}, "
        f"ens_ray_lapse={h6_autopsy['ensemble_mean_ray_lapse']:.6f}, "
        f"y3/y4={h6_autopsy['y3_over_y4_steepness']:.2f}x, "
        f"corr(lapse_ex, muA_tidal)={h6_autopsy['corr_lapse_excess_vs_muA_tidal']:.4f}, "
        f"corr(lapse_ex, 1/|dB|)={h6_autopsy['corr_lapse_excess_vs_inv_depth']:.4f}"
    )


if __name__ == "__main__":
    main()

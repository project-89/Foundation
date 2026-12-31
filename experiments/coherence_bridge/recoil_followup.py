"""CB-005 post-lock diagnostics and interactive HTML chart generator (read-only over receipts/cb-005)."""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import numpy as np

from thickness_study import encode

HERE = Path(__file__).resolve().parent
RECEIPTS = HERE / "receipts" / "cb-005"
OUT_JSON = HERE / "receipts" / "recoil-005-followup.json"
TEMPLATE = HERE / "recoil_view.html.in"
OUT_HTML = HERE / "recoil-005.html"


def _mean_se(vals: list[float]) -> dict[str, float]:
    arr = np.asarray(vals, dtype=np.float64)
    se = float(np.std(arr, ddof=1) / math.sqrt(len(arr))) if len(arr) > 1 else 0.0
    return {
        "mean": float(np.mean(arr)),
        "se": se,
        "min": float(np.min(arr)),
        "max": float(np.max(arr)),
    }


def build_followup(receipt_dir: Path = RECEIPTS) -> dict[str, Any]:
    lock = json.loads((receipt_dir / "lock.json").read_bytes())
    checks = json.loads((receipt_dir / "checks.json").read_bytes())
    summary = json.loads((receipt_dir / "summary.json").read_bytes())
    n_blocks = int(summary["n_blocks"])
    raw_blocks = [json.loads((receipt_dir / f"block-{b:02d}.json").read_bytes()) for b in range(n_blocks)]

    bm = summary["block_metrics"]
    bl = summary["block_ledgers"]
    ag = summary["aggregates"]
    det = checks["deterministic_controls"]

    # Pillar 1 radial bowl profiles (mean ± SE across 16 blocks) + half1 vs half2 stationarity diagnosis
    p1_branches = ("nat_A", "nat_B", "fix_A", "fix_B", "far_nat_A")
    shell_keys = ("center", "r1", "r2", "r3", "r4", "r5", "r6")
    p1_shells = {
        br: {sk: _mean_se([rb["pillar1"][br]["shells"][sk] for rb in raw_blocks]) for sk in shell_keys}
        for br in p1_branches
    }
    p1_probe_live = {
        br: _mean_se([rb["pillar1"][br]["probe_live_inward_dy"] for rb in raw_blocks])
        for br in ("nat_A", "nat_B", "fix_A", "fix_B")
    }
    p1_probe_snap = {
        br: _mean_se([rb["pillar1"][br]["probe_snap_inward_dy"] for rb in raw_blocks])
        for br in ("nat_A", "nat_B", "fix_A", "fix_B")
    }
    p1_stationarity_diag = {}
    for br in ("nat_A", "nat_B"):
        h1 = np.array([0.5 * (rb["pillar1"][br]["shells_half1"]["r2"] + rb["pillar1"][br]["shells_half1"]["r3"]) for rb in raw_blocks])
        h2 = np.array([0.5 * (rb["pillar1"][br]["shells_half2"]["r2"] + rb["pillar1"][br]["shells_half2"]["r3"]) for rb in raw_blocks])
        diff = h2 - h1
        se = float(np.std(diff, ddof=1) / math.sqrt(n_blocks))
        p1_stationarity_diag[br] = {
            "mean_half1": float(np.mean(h1)),
            "mean_half2": float(np.mean(h2)),
            "mean_diff": float(np.mean(diff)),
            "se_diff": se,
            "z_score": float(np.mean(diff) / max(se, 1e-30)),
            "rel_shift": float((np.mean(h2) - np.mean(h1)) / max(np.mean(h1), 1e-30)),
        }

    # Pillar 2B wake-drag curve across all 6 eta values (live MC 16-block mean ± SE vs deterministic comparator)
    eta_grid = [float(r["eta"]) for r in raw_blocks[0]["pillar2_wake"]["eta_rows"]]
    wake_curve = []
    for i, eta in enumerate(eta_grid):
        drags = [float(rb["pillar2_wake"]["eta_rows"][i]["drag"]) for rb in raw_blocks]
        dips = [float(rb["pillar2_wake"]["eta_rows"][i]["wake_dipole"]) for rb in raw_blocks]
        det_row = det["det_wake_comparator"]["rows"][i]
        wake_curve.append({
            "eta": eta,
            "mc_drag": _mean_se(drags),
            "mc_dipole": _mean_se(dips),
            "det_drag": float(det_row["drag"]),
            "det_dipole": float(det_row["wake_dipole"]),
        })

    # Pillar 3 closed radiation window time series (mean across 16 blocks at t in {0, 2, 4, 6, 8})
    t_win = raw_blocks[0]["pillar3_closed"]["window_series_mean"]["t"]
    p3_window = []
    for ti, tv in enumerate(t_win):
        p3_window.append({
            "t": float(tv),
            "PA": _mean_se([rb["pillar3_closed"]["window_series_mean"]["PA"][ti] for rb in raw_blocks]),
            "PB": _mean_se([rb["pillar3_closed"]["window_series_mean"]["PB"][ti] for rb in raw_blocks]),
            "PK": _mean_se([rb["pillar3_closed"]["window_series_mean"]["PK"][ti] for rb in raw_blocks]),
            "P_mat": _mean_se([rb["pillar3_closed"]["window_series_mean"]["P_mat"][ti] for rb in raw_blocks]),
            "P_tot": _mean_se([rb["pillar3_closed"]["window_series_mean"]["P_tot"][ti] for rb in raw_blocks]),
            "H_K": _mean_se([rb["pillar3_closed"]["window_series_mean"]["H_K"][ti] for rb in raw_blocks]),
        })

    # Stage 1 calibration summary across 16 blocks
    cal_summary = {
        k: _mean_se([float(rb["calib"]["near"][k]) for rb in raw_blocks])
        for k in ("K_eq", "c_mean", "beta_eq", "Fp_eq", "g_b", "g_s", "k_s", "m_0", "kappa_eff", "m_K")
    }
    cal_val_iso = _mean_se([float(l["heldout_iso_rms"]) for l in bl])
    cal_val_ani = _mean_se([float(l["heldout_aniso_rms"]) for l in bl])

    # Per-block compact series for interactive plotting and audit inspection
    per_block = []
    for b, (m, lg) in enumerate(zip(bm, bl)):
        per_block.append({
            "block": b,
            "val_iso": float(lg["heldout_iso_rms"]),
            "val_ani": float(lg["heldout_aniso_rms"]),
            "stat_mis": float(lg["p1_max_stationarity_mismatch"]),
            "p1_nat_ratio": float(m["p1_nat_ratio"]),
            "p1_fix_ratio": float(m["p1_fix_ratio"]),
            "p1_near_far": float(m["p1_near_far_ratio"]),
            "p1_probe_nat": float(m["p1_probe_nat_ratio"]),
            "p1_probe_fix": float(m["p1_probe_fix_ratio"]),
            "p2_raw_ratio": float(m["p2_open"]["abs_dyA_over_dyB"]),
            "p2_inertia_ratio": float(m["p2_open"]["time_int_inertia_ratio"]),
            "p2_imbal": float(m["p2_open"]["imbal_open"]),
            "p2_fixB": float(m["p2_open"]["fixB_dPA_ratio"]),
            "p2_wake_turnover": float(m["p2_wake"]["turnover_ratio"]),
            "p3_ratio": float(m["p3_closed"]["abs_dyA_over_dyB"]),
            "p3_fixB": float(m["p3_closed"]["fixB_dPA_ratio"]),
            "p3_norm_mat": float(m["p3_closed"]["norm_matter_imbal"]),
            "p3_norm_tot": float(m["p3_closed"]["norm_total_imbal"]),
            "p3_gain": float(m["p3_closed"]["closure_gain_factor"]),
            "h6_pass": bool(m["margins"]["H6_open_unequal_centroid_ratio"] > 0.0),
        })

    # Worst-case ledger extrema across all 16 blocks
    ledger_extrema = {
        "max_val_iso": float(max(l["heldout_iso_rms"] for l in bl)),
        "mean_val_iso": float(cal_val_iso["mean"]),
        "n_blocks_val_iso_ge_0p10": int(sum(1 for l in bl if l["heldout_iso_rms"] >= 0.10)),
        "max_val_ani": float(max(l["heldout_aniso_rms"] for l in bl)),
        "max_p1_euler_err": float(max(l["p1_max_euler_err"] for l in bl)),
        "max_p1_jump_err": float(max(l["p1_max_jump_err"] for l in bl)),
        "max_p2a_jump_err": float(max(l["p2a_max_jump_err"] for l in bl)),
        "max_p1_stat_mis": float(max(l["p1_max_stationarity_mismatch"] for l in bl)),
        "n_blocks_stat_mis_ge_0p25": int(sum(1 for l in bl if l["p1_max_stationarity_mismatch"] >= 0.25)),
        "min_K_all": float(min(min(l["p1_min_K"], l["p2a_min_K"], l["p2b_min_K"], l["p3_min_K"]) for l in bl)),
        "max_p3_H_drift": float(max(l["p3_max_H_rel_drift"] for l in bl)),
        "max_p3_H_over_HK": float(max(l["p3_max_H_over_HK"] for l in bl)),
        "max_p3_kick_err": float(max(l["p3_max_kick_closure_err"] for l in bl)),
        "max_p3_coord_nyq": float(max(l["p3_max_nyquist_frac"] for l in bl)),
        "max_p3_coord_hi": float(max(l["p3_max_high_freq_frac"] for l in bl)),
        "max_p3_mom_nyq": float(max(l["p3_max_mom_nyquist_frac"] for l in bl)),
        "max_p3_mom_hi": float(max(l["p3_max_mom_high_freq_frac"] for l in bl)),
    }

    return {
        "lock": lock,
        "setup_meta": checks["setup_meta"],
        "cal_summary": cal_summary,
        "cal_val_iso": cal_val_iso,
        "cal_val_ani": cal_val_ani,
        "static_val": checks["static_calibration_validation"],
        "deterministic_controls": det,
        "gates": summary["gates"],
        "verdicts": summary["verdicts"],
        "holm_tests": {
            h: {
                "wins": int(t["wins"]),
                "n": int(t["n"]),
                "p_exact": float(t["p_exact_one_sided"]),
                "p_holm": float(t["p_holm"]),
                "passed": bool(t["passed_holm"]),
                "mean_margin": float(t["mean_margin"]),
                "min_margin": float(t["min_margin"]),
            }
            for h, t in summary["holm_tests"].items()
        },
        "aggregates": ag,
        "p1_shells": p1_shells,
        "p1_probe_live": p1_probe_live,
        "p1_probe_snap": p1_probe_snap,
        "p1_stationarity_diag": p1_stationarity_diag,
        "wake_curve": wake_curve,
        "p3_window": p3_window,
        "ledger_extrema": ledger_extrema,
        "per_block": per_block,
    }


def render_html(payload: dict[str, Any], template_path: Path = TEMPLATE, out_html: Path = OUT_HTML) -> None:
    tmpl = template_path.read_text()
    assert "__DATA__" in tmpl, "Template missing __DATA__ placeholder"
    data_js = json.dumps(payload, allow_nan=False, separators=(",", ":"), sort_keys=True)
    out_html.write_text(tmpl.replace("__DATA__", data_js))


if __name__ == "__main__":
    payload = build_followup()
    OUT_JSON.write_bytes(encode(payload))
    if TEMPLATE.exists():
        render_html(payload)
        print(f"Wrote {OUT_JSON.name} and {OUT_HTML.name}")
    else:
        print(f"Wrote {OUT_JSON.name} (template pending)")

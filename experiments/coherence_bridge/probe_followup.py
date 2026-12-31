"""CB-004 post-lock diagnostics and interactive HTML chart generator (read-only over receipts/cb-004)."""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import numpy as np

from thickness_study import encode

HERE = Path(__file__).resolve().parent
RECEIPTS = HERE / "receipts" / "cb-004"
OUT_JSON = HERE / "receipts" / "probe-004-followup.json"
TEMPLATE = HERE / "probe_view.html.in"
OUT_HTML = HERE / "probe-004.html"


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

    # Shell radial profiles (mean ± SE across 16 blocks for near and far)
    shell_keys = ["core"] + [f"shell_{i}" for i in range(1, 9)]
    shells_near = {k: _mean_se([rb["bowl_near_meta"]["shells"][k] for rb in raw_blocks]) for k in shell_keys}
    shells_far = {k: _mean_se([rb["bowl_far_meta"]["shells"][k] for rb in raw_blocks]) for k in shell_keys}

    # Diagnostic full-field Born vs canonical-projected Born separation
    R_born_full = {
        sp: _mean_se([m["R_born_full_scalar"][sp] for m in bm])
        for sp in ("mass_light", "mass_heavy")
    }
    proj_vs_full_born_diff = {
        sp: _mean_se([
            abs(m["R_born_scalar"][sp] - m["R_born_full_scalar"][sp]) / abs(m["R_born_full_scalar"][sp])
            for m in bm
        ])
        for sp in ("mass_light", "mass_heavy")
    }

    # Mean-bowl clock controls: real vs canonical proj vs naive smoothing (demonstrating Astra's smoothing catch)
    clk_m = det["clocks_mean_bowl"]
    clk_mean_controls = {}
    for c in ("nat_A", "nat_B", "fix_A", "fix_B"):
        d_real = clk_m[c]["real"]["dnu_rel"]
        d_proj = clk_m[c]["proj"]["dnu_rel"]
        d_smoo = clk_m[c]["smoo"]["dnu_rel"]
        clk_mean_controls[c] = {
            "real_dnu": float(d_real),
            "proj_dnu": float(d_proj),
            "smoo_dnu": float(d_smoo),
            "real_over_proj": float(d_real / d_proj),
            "real_over_smoo": float(d_real / d_smoo),
            "far_site_dnu": float(clk_m[c]["far_site_dnu_rel"]),
        }

    # Per-block series for interactive plotting
    per_block = []
    for b, m in enumerate(bm):
        per_block.append({
            "block": b,
            "R_m1": float(m["R_P"]["mass_light"]),
            "R_m2": float(m["R_P"]["mass_heavy"]),
            "R_f1": float(m["R_P"]["fix_light"]),
            "R_f2": float(m["R_P"]["fix_heavy"]),
            "R_b0_m1": float(m["R_born_scalar"]["mass_light"]),
            "R_b0_m2": float(m["R_born_scalar"]["mass_heavy"]),
            "R_b1_m1": float(m["R_born_gr"]["mass_light"]),
            "R_b1_m2": float(m["R_born_gr"]["mass_heavy"]),
            "wep_mis_pct": float(100.0 * m["wep_fly_mismatch"]),
            "dT_null": float(m["dT"]["null"]),
            "dT_m1": float(m["dT"]["mass_light"]),
            "dT_m2": float(m["dT"]["mass_heavy"]),
            "dT_f1": float(m["dT"]["fix_light"]),
            "dT_f2": float(m["dT"]["fix_heavy"]),
            "daP_near": float(m["daP"]["null"]),
            "daP_far": float(m["daP_null_far"]),
            "clk_nat_A": float(m["clock_dnu"]["nat_A"]),
            "clk_nat_B": float(m["clock_dnu"]["nat_B"]),
            "clk_fix_A": float(m["clock_dnu"]["fix_A"]),
            "clk_fix_B": float(m["clock_dnu"]["fix_B"]),
            "Q_res": float(m["Q_aniso_residual"]),
            "live_da_null": float(m["live_subtracted"]["ratios_vs_snapshot"]["daP_null"]),
            "live_dT_null": float(m["live_subtracted"]["ratios_vs_snapshot"]["dT_null"]),
            "live_da_m2": float(m["live_subtracted"]["ratios_vs_snapshot"]["daP_mass_heavy"]),
            "live_dT_m2": float(m["live_subtracted"]["ratios_vs_snapshot"]["dT_mass_heavy"]),
        })

    # Worst-case ledger extrema across all 16 blocks
    ledger_extrema = {
        "max_H_drift_fly": float(max(l["max_H_drift_fly"] for l in bl)),
        "max_Hmod_drift_fly": float(max(l["max_Hmod_drift_fly"] for l in bl)),
        "max_ehren_fly": float(max(l["max_ehren_fly"] for l in bl)),
        "min_flux_all": float(min(l["flux_range"][0] for l in bl)),
        "max_flux_all": float(max(l["flux_range"][1] for l in bl)),
        "max_ehren_ff": float(max(l["max_ehren_ff"] for l in bl)),
        "max_Hmod_drift_ff": float(max(l["max_Hmod_drift_ff"] for l in bl)),
        "max_Hmod_drift_clk": float(max(l["max_Hmod_drift_clk"] for l in bl)),
        "max_fixed_clock_shift_err": float(max(l["fixed_clock_shift_err"] for l in bl)),
        "max_site_mean_proj_err": float(max(l["site_mean_proj_err"] for l in bl)),
        "max_live_jump_rel_H0": float(max(l["max_live_jump_rel_H0"] for l in bl)),
        "max_live_jump_rel_Wabs": float(max(l["max_live_jump_rel_Wabs"] for l in bl)),
        "max_live_work_rel_H0": float(max(l["max_live_work_rel_H0"] for l in bl)),
        "min_live_rms_dK_src": float(min(l["min_live_rms_dK_src"] for l in bl)),
        "min_live_K": float(min(l["min_live_K"] for l in bl)),
    }

    near_far_ratio = float(abs(ag["daP"]["null"]["mean"]) / abs(ag["daP_null_far"]["mean"]))

    return {
        "lock": lock,
        "operating_points": checks["operating_points"],
        "clock_spec": checks["clock_spec"],
        "verdicts": summary["verdicts"],
        "gates": summary["gates"],
        "tests": {
            h: {
                "wins": int(t["wins"]),
                "n": int(t["n"]),
                "p_exact": float(t["p_exact_one_sided"]),
                "p_holm": float(t["p_holm"]),
                "passed": bool(t["passed_holm"]),
                "mean_margin": float(t["mean_margin"]),
                "min_margin": float(t["min_margin"]),
            }
            for h, t in summary["tests"].items()
        },
        "aggregates": ag,
        "R_born_full_scalar": R_born_full,
        "proj_vs_full_born_diff": proj_vs_full_born_diff,
        "near_over_far_null_ratio": near_far_ratio,
        "max_core_deflection_frac": float(summary["max_core_deflection_frac"]),
        "dt_halving": det["dt_halving"],
        "clocks_mean_controls": clk_mean_controls,
        "homogeneous_local_speed_cb002": det["homogeneous_local_speed_cb002"],
        "live_clr_amplitude_scan": det["live_clr_amplitude_scan"],
        "live_clr_null_four_branch": det["live_clr_null_four_branch"],
        "shells_near": shells_near,
        "shells_far": shells_far,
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

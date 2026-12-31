"""CB-006B post-lock confirmation diagnostics comparing CB-006 vs CB-006B across all 16
fresh independent blocks and rendering the self-contained interactive visual `metric-006b.html`."""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
R6 = HERE / "receipts" / "cb-006"
R6B = HERE / "receipts" / "cb-006b"
OUT_JSON = HERE / "receipts" / "metric-006b-followup.json"
TMPL = HERE / "metric_confirm_view.html.in"
OUT_HTML = HERE / "metric-006b.html"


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


def main() -> None:
    lock = json.loads((R6B / "lock.json").read_text(encoding="utf-8"))
    checks = json.loads((R6B / "checks.json").read_text(encoding="utf-8"))
    summary = json.loads((R6B / "summary.json").read_text(encoding="utf-8"))
    timings = json.loads((R6B / "timings.json").read_text(encoding="utf-8"))
    s6 = json.loads((R6 / "summary.json").read_text(encoding="utf-8"))

    b6 = [json.loads((R6 / f"block-{i:02d}.json").read_text(encoding="utf-8")) for i in range(16)]
    b6b = [json.loads((R6B / f"block-{i:02d}.json").read_text(encoding="utf-8")) for i in range(16)]
    ledgers = [b["ledger"] for b in b6b]

    per_block = []
    for i in range(16):
        sc = b6b[i]["score"]["metrics"]
        sc6 = b6[i]["score"]["metrics"]
        per_block.append({
            "block": i,
            "cb006_clk_dual": float(sc6["clk_dual_split_ratio"]),
            "cb006_clk_lapse": float(sc6["clk_lapse_split_ratio"]),
            "cb006_h6_pass": bool(b6[i]["score"]["wins"]["H6_coord_cavity_clock_split"]),
            "clk_dual": float(sc["clk_dual_split_ratio"]),
            "clk_lapse": float(sc["clk_lapse_split_ratio"]),
            "clk_ray_err": float(b6b[i]["ledger"]["max_clock_rayleigh_err"]),
            "delta_XY_fixed_beta": float(sc["delta_XY_fixed_beta"]),
            "null_dual_over_lapse": float(sc["null_daP_dual_over_lapse"]),
            "wep_fly": float(sc["wep_fly_rel_diff"]),
            "heavy_dT18_lapse": float(sc["heavy_dT18_lapse"]),
            "heavy_dT18_dual": float(sc["heavy_dT18_dual"]),
            "ff_wep_dual": float(sc["ff_wep_rel_diff_dual"]),
            "ruler_slope_dual": float(sc["ruler_slope_dual"]),
            "ruler_c_local_slope": float(sc["ruler_c_local_slope_dual"]),
            "bowl_dual": float(sc["ruler_bowl_contraction_dual"]),
            "bowl_lapse": float(sc["ruler_bowl_contraction_lapse"]),
            "min_K_all": float(b6b[i]["ledger"]["min_K_all"]),
        })

    payload: dict[str, Any] = {
        "study": "CB-006B",
        "git_head": lock["git_head"],
        "pre_run_bundle_sha256": lock["pre_run_bundle_sha256"],
        "c99_sha256": lock["c99_sha256"],
        "timings_sec": timings,
        "gates": summary["gates"],
        "verdicts": summary["verdicts"],
        "wins": summary["wins"],
        "holm_p": summary["holm_p"],
        "setup_meta": lock["setup_meta"],
        "uniform_clock_control": checks["deterministic_controls"]["uniform_clock_control"],
        "flying_controls": checks["deterministic_controls"]["flying_controls"],
        "static_uclr_validation": {
            k: v for k, v in checks["static_uclr_validation"].items() if k != "min_K_per_run"
        },
        "compare_cb006": {
            "cb006_clk_lapse_mean": float(s6["metric_stats"]["clk_lapse_split_ratio"]["mean"]),
            "cb006_clk_lapse_max": float(s6["metric_stats"]["clk_lapse_split_ratio"]["max"]),
            "cb006_clk_lapse_sd": float(s6["metric_stats"]["clk_lapse_split_ratio"]["sd"]),
            "cb006_clk_dual_sd": float(s6["metric_stats"]["clk_dual_split_ratio"]["sd"]),
            "cb006_h6_wins": int(s6["wins"]["H6_coord_cavity_clock_split"]),
            "cb006_delta_XY_mean": float(s6["metric_stats"]["delta_XY_fixed_beta"]["mean"]),
            "cb006_null_ratio_mean": float(s6["metric_stats"]["null_daP_dual_over_lapse"]["mean"]),
            "cb006_ruler_slope_mean": float(s6["metric_stats"]["ruler_slope_dual"]["mean"]),
        },
        "aggregates": {
            "clk_dual": _stat([r["clk_dual"] for r in per_block]),
            "clk_lapse": _stat([r["clk_lapse"] for r in per_block]),
            "delta_XY_fixed_beta": _stat([r["delta_XY_fixed_beta"] for r in per_block]),
            "null_dual_over_lapse": _stat([r["null_dual_over_lapse"] for r in per_block]),
            "wep_fly": _stat([r["wep_fly"] for r in per_block]),
            "heavy_dT18_lapse": _stat([r["heavy_dT18_lapse"] for r in per_block]),
            "heavy_dT18_dual": _stat([r["heavy_dT18_dual"] for r in per_block]),
            "ff_wep_dual": _stat([r["ff_wep_dual"] for r in per_block]),
            "ruler_slope_dual": _stat([r["ruler_slope_dual"] for r in per_block]),
            "ruler_c_local_slope": _stat([r["ruler_c_local_slope"] for r in per_block]),
            "bowl_dual": _stat([r["bowl_dual"] for r in per_block]),
            "bowl_lapse": _stat([r["bowl_lapse"] for r in per_block]),
        },
        "ledger_extrema": {
            "min_K_all": float(min(l["min_K_all"] for l in ledgers)),
            "static_min_K": float(checks["static_uclr_validation"]["min_K_overall"]),
            "max_val_iso": float(max(l["val_iso_rel_rms"] for l in ledgers)),
            "max_clock_rayleigh_err": float(max(l["max_clock_rayleigh_err"] for l in ledgers)),
            "max_clock_Hmod_drift": float(max(l["max_clock_Hmod_drift"] for l in ledgers)),
            "max_ruler_cg_res": float(max(l["max_ruler_cg_res"] for l in ledgers)),
        },
        "per_block": per_block,
    }

    OUT_JSON.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    html = TMPL.read_text(encoding="utf-8").replace("__DATA__", json.dumps(payload, separators=(",", ":")))
    OUT_HTML.write_text(html, encoding="utf-8")
    print(f"Wrote {OUT_JSON.name} and {OUT_HTML.name} ({len(html)} bytes)")


if __name__ == "__main__":
    main()

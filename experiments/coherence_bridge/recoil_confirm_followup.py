"""CB-005B post-lock diagnostics and interactive HTML explorer (read-only over receipts/cb-005b & receipts/cb-005)."""
from __future__ import annotations

import json
import math
from pathlib import Path
from typing import Any

import numpy as np

from recoil_followup import build_followup as build_cb005_followup
from thickness_study import encode

HERE = Path(__file__).resolve().parent
RECEIPTS_B = HERE / "receipts" / "cb-005b"
RECEIPTS_A = HERE / "receipts" / "cb-005"
OUT_JSON = HERE / "receipts" / "recoil-005b-followup.json"
TEMPLATE = HERE / "recoil_confirm_view.html.in"
OUT_HTML = HERE / "recoil-005b.html"


def build_confirm_followup() -> dict[str, Any]:
    payload = build_cb005_followup(RECEIPTS_B)
    prior = build_cb005_followup(RECEIPTS_A)

    # Extract per-subchain diagnostics across all 16 blocks x 10 sub-chains = 160 realizations
    n_blocks = int(payload["setup_meta"]["n_blocks"])
    raw_blocks = [json.loads((RECEIPTS_B / f"block-{b:02d}.json").read_bytes()) for b in range(n_blocks)]

    all_sub_mis_A: list[float] = []
    all_sub_mis_B: list[float] = []
    blk_sub_max: list[dict[str, Any]] = []
    for b, rb in enumerate(raw_blocks):
        sA = [float(x) for x in rb["pillar1"]["nat_A"]["per_subchain_stat_mis"]]
        sB = [float(x) for x in rb["pillar1"]["nat_B"]["per_subchain_stat_mis"]]
        all_sub_mis_A.extend(sA)
        all_sub_mis_B.extend(sB)
        blk_sub_max.append({
            "block": b,
            "max_sub_A": float(max(sA)),
            "max_sub_B": float(max(sB)),
            "worst_sc": int(np.argmax(np.maximum(sA, sB))),
            "min_K_p1": float(min(rb["pillar1"][k]["min_K_live"] for k in ("nat_A", "nat_B", "fix_A", "fix_B", "far_nat_A"))),
            "per_sub_A": sA,
            "per_sub_B": sB,
        })

    stat_15 = [r["stat_mis"] for r in payload["per_block"] if r["block"] != 8]
    payload["subchain_diag"] = {
        "n_subchains_per_block": len(raw_blocks[0]["pillar1"]["nat_A"]["per_subchain_stat_mis"]),
        "total_subchains": len(all_sub_mis_A),
        "n_subchains_gt_0p8": int(sum(1 for a, b in zip(all_sub_mis_A, all_sub_mis_B) if max(a, b) > 0.8)),
        "max_stat_mis_other_15_blocks": float(max(stat_15)),
        "mean_stat_mis_other_15_blocks": float(np.mean(stat_15)),
        "blk08_stat_mis": float(payload["per_block"][8]["stat_mis"]),
        "blk08_worst_subchain": blk_sub_max[8],
        "per_block_sub": blk_sub_max,
    }

    # Compact CB-005 vs CB-005B comparison block for Tab 1 & Tab 2
    payload["compare_cb005"] = {
        "aggregates": prior["aggregates"],
        "cal_val_iso": prior["cal_val_iso"],
        "cal_val_ani": prior["cal_val_ani"],
        "ledger_extrema": prior["ledger_extrema"],
        "holm_wins": {k: int(v["wins"]) for k, v in prior["holm_tests"].items()},
        "per_block_val_iso": [float(r["val_iso"]) for r in prior["per_block"]],
        "per_block_stat_mis": [float(r["stat_mis"]) for r in prior["per_block"]],
        "static_r2_r5_rel_rms": float(prior["static_val"]["exterior_r2_r5_rel_rms"]),
    }
    return payload


def render_html(payload: dict[str, Any], template_path: Path = TEMPLATE, out_html: Path = OUT_HTML) -> None:
    tmpl = template_path.read_text()
    assert "__DATA__" in tmpl, "Template missing __DATA__ placeholder"
    data_js = json.dumps(payload, allow_nan=False, separators=(",", ":"), sort_keys=True)
    out_html.write_text(tmpl.replace("__DATA__", data_js))


if __name__ == "__main__":
    payload = build_confirm_followup()
    OUT_JSON.write_bytes(encode(payload))
    if TEMPLATE.exists():
        render_html(payload)
        print(f"Wrote {OUT_JSON.name} and {OUT_HTML.name}")
    else:
        print(f"Wrote {OUT_JSON.name} (template pending)")

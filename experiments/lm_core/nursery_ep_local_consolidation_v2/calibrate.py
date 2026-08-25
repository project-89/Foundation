#!/usr/bin/env python3
"""Creditless bounded alpha calibration on disclosed V1 seeds."""

from __future__ import annotations

import argparse
import json
import os
import signal
import sys
import time
from pathlib import Path
from typing import Any, Mapping, Sequence

import numpy as np

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_ep_local_consolidation_v2.model import (
    base_carrier,
    calibration_codes,
    merge_consolidated_carrier,
    split_consolidated_carrier,
    train_association,
)
from experiments.lm_core.nursery_ep_mode_lineage_v1.model import (
    FORWARD,
    fingerprint_distance,
)
from experiments.lm_core.nursery_ep_mode_lineage_v1.runner import evaluate


SEEDS = tuple(range(2026082501, 2026082505)) + tuple(range(2026082511, 2026082515))
ALPHAS = (0.0, 2.0, 4.0, 8.0, 16.0, 32.0, 64.0)
ORDER = (-2, -1, 0, 1, 2)
ENDPOINTS = {
    "final": 0.8,
    "growth": 0.75,
    "merge": 0.75,
    "drop": 0.25,
    "signature": 0.35,
    "new": 0.75,
    "per_label": 0.625,
}
PREREG_VIEW: dict[str, Any] = {
    "execution": {
        "cue_steps": 800,
        "query_replicates": 8,
        "release_sample_count": 64,
        "release_sample_stride": 4,
        "release_steps": 800,
    }
}


def run_unit(seed: int, alpha: float) -> dict[str, Any]:
    carrier = base_carrier()
    codes = calibration_codes(seed)
    acquired: list[int] = []
    first: dict[int, float] = {}
    pre_growth: Mapping[str, Any] | None = None
    post_growth: Mapping[str, Any] | None = None
    for ordinal, source in enumerate(ORDER):
        carrier = train_association(
            carrier,
            source=source,
            target=FORWARD[source],
            codes=codes,
            master_seed=seed,
            stage=f"write-{ordinal}",
            alpha=alpha,
            hardness_max=1.0,
            passes=8,
            innovation_base_size=32 if len(carrier.coupling) > 32 else None,
            base_update_scale=0.5,
        )
        acquired.append(source)
        current = evaluate(
            carrier.coupling,
            groups=carrier.groups,
            acquired=acquired,
            codes=codes,
            master_seed=seed,
            prereg=PREREG_VIEW,
        )
        first[source] = current["by_source"][str(source)]["fidelity"]
        if ordinal == 2:
            pre_growth = current
            carrier, _ = split_consolidated_carrier(
                carrier, count=4, sibling_coupling=3.0
            )
            post_growth = evaluate(
                carrier.coupling,
                groups=carrier.groups,
                acquired=acquired,
                codes=codes,
                master_seed=seed,
                prereg=PREREG_VIEW,
            )
    assert pre_growth is not None and post_growth is not None
    before_merge = evaluate(
        carrier.coupling,
        groups=carrier.groups,
        acquired=acquired,
        codes=codes,
        master_seed=seed,
        prereg=PREREG_VIEW,
    )
    carrier = merge_consolidated_carrier(carrier)
    final = evaluate(
        carrier.coupling,
        groups=carrier.groups,
        acquired=acquired,
        codes=codes,
        master_seed=seed,
        prereg=PREREG_VIEW,
    )
    final_by_source = {
        source: final["by_source"][str(source)]["fidelity"] for source in acquired
    }
    growth_drift = max(
        fingerprint_distance(
            pre_growth["by_source"][str(source)]["mean_fingerprint"],
            post_growth["by_source"][str(source)]["mean_fingerprint"],
        )
        for source in ORDER[:3]
    )
    merge_drift = max(
        fingerprint_distance(
            before_merge["by_source"][str(source)]["mean_fingerprint"],
            final["by_source"][str(source)]["mean_fingerprint"],
        )
        for source in ORDER
    )
    return {
        "final_correct": final["correct"],
        "final_total": final["total"],
        "final_by_source": final_by_source,
        "growth_correct": post_growth["correct"],
        "growth_total": post_growth["total"],
        "growth_drift": growth_drift,
        "merge_drift": merge_drift,
        "maximum_drop": max(first[source] - final_by_source[source] for source in acquired),
        "new_fidelity": final_by_source[2],
        "seed": seed,
    }


def summarize(alpha: float, units: Sequence[Mapping[str, Any]]) -> dict[str, Any]:
    final = sum(unit["final_correct"] for unit in units) / sum(unit["final_total"] for unit in units)
    growth = sum(unit["growth_correct"] for unit in units) / sum(unit["growth_total"] for unit in units)
    per_label = {
        str(source): float(np.mean([unit["final_by_source"][source] for unit in units]))
        for source in ORDER
    }
    row = {
        "alpha": alpha,
        "final_fidelity": final,
        "growth_fidelity": growth,
        "maximum_growth_drift": max(unit["growth_drift"] for unit in units),
        "maximum_merge_drift": max(unit["merge_drift"] for unit in units),
        "maximum_seed_drop": max(unit["maximum_drop"] for unit in units),
        "minimum_label_fidelity": min(per_label.values()),
        "new_association_fidelity": float(np.mean([unit["new_fidelity"] for unit in units])),
        "per_label_fidelity": per_label,
        "seed_drops": {str(unit["seed"]): unit["maximum_drop"] for unit in units},
    }
    row["passed"] = bool(
        row["final_fidelity"] >= ENDPOINTS["final"]
        and row["growth_fidelity"] >= ENDPOINTS["growth"]
        and row["maximum_growth_drift"] <= ENDPOINTS["signature"]
        and row["maximum_merge_drift"] <= ENDPOINTS["signature"]
        and row["maximum_seed_drop"] <= ENDPOINTS["drop"]
        and row["minimum_label_fidelity"] >= ENDPOINTS["per_label"]
        and row["new_association_fidelity"] >= ENDPOINTS["new"]
    )
    return row


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    args = parser.parse_args()
    if not args.out.is_absolute() or args.out.exists():
        raise RuntimeError("calibration output must be a new absolute path")
    started = time.monotonic()

    def timeout(_signum: int, _frame: Any) -> None:
        raise TimeoutError("V2 calibration exceeded its 15-minute ceiling")

    old_handler = signal.signal(signal.SIGALRM, timeout)
    signal.alarm(900)
    try:
        rows = []
        for alpha in ALPHAS:
            rows.append(summarize(alpha, [run_unit(seed, alpha) for seed in SEEDS]))
            print(json.dumps(rows[-1], sort_keys=True), file=sys.stderr, flush=True)
        passing = [row for row in rows if row["passed"]]
        result = {
            "claim_ceiling": "Creditless V1-seed mechanism calibration; no scientific credit.",
            "elapsed_seconds": time.monotonic() - started,
            "rows": rows,
            "schema": "nursery-ep-local-consolidation-v2-calibration-v1",
            "selected_alpha": passing[0]["alpha"] if passing else None,
            "status": "calibration_pass" if passing else "calibration_negative",
        }
        raw = (json.dumps(result, indent=2, sort_keys=True) + "\n").encode()
        descriptor = os.open(args.out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(descriptor, "wb", closefd=True) as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        print(json.dumps({"output": str(args.out), "selected_alpha": result["selected_alpha"], "status": result["status"]}, sort_keys=True))
        return 0 if passing else 1
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)


if __name__ == "__main__":
    raise SystemExit(main())

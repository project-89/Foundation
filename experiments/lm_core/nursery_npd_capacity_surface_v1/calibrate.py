#!/usr/bin/env python3
"""Run the frozen bounded gain calibration and emit one compact result."""

from __future__ import annotations

import argparse
import json
import os
import signal
import sys
import time
from pathlib import Path
from typing import Any, Mapping

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_npd_capacity_surface_v1.model import (
    ARMS,
    fairness_record,
    run_surface,
)


CALIBRATION_SEEDS = (2026082501, 2026082502)
QUALIFICATION_SEEDS = (2026082531, 2026082532, 2026082533, 2026082534)
GAINS = (0.01, 0.025, 0.05, 0.1)


def stable_bytes(value: Mapping[str, Any]) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=False) + "\n").encode("utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--timeout-seconds", type=int, default=840)
    return parser.parse_args()


def timeout_handler(signum: int, frame: object) -> None:
    del signum, frame
    raise TimeoutError("NPD capacity calibration exceeded its frozen time ceiling")


def selectable(per_seed: Mapping[str, Mapping[str, int]]) -> bool:
    for seed in CALIBRATION_SEEDS:
        capacities = per_seed[str(seed)]
        if not (
            capacities["deep"] >= 5
            and capacities["deep"] >= capacities["flat"] + 2
            and capacities["deep"] >= capacities["shallow"] + 1
            and capacities["deep"] >= capacities["scrambled"] + 2
        ):
            return False
    return True


def main() -> int:
    args = parse_args()
    if args.timeout_seconds != 840:
        raise RuntimeError("timeout must equal the frozen 840-second ceiling")
    if args.out.exists():
        raise FileExistsError(args.out)
    old_handler = signal.signal(signal.SIGALRM, timeout_handler)
    signal.alarm(args.timeout_seconds)
    started = time.monotonic()
    try:
        rows: list[dict[str, Any]] = []
        for gain in GAINS:
            fairness = [fairness_record(seed, gain) for seed in CALIBRATION_SEEDS]
            if not all(row["passed"] for row in fairness):
                raise RuntimeError(f"fairness gate failed at gain {gain}")
            surfaces: list[dict[str, Any]] = []
            capacities: dict[str, dict[str, int]] = {}
            for seed in CALIBRATION_SEEDS:
                capacities[str(seed)] = {}
                for arm in ARMS:
                    surface = run_surface(seed, arm, gain)
                    surfaces.append(surface)
                    capacities[str(seed)][arm] = int(surface["capacity"])
                    print(
                        json.dumps(
                            {"arm": arm, "capacity": surface["capacity"], "gain": gain, "seed": seed},
                            sort_keys=True,
                        ),
                        file=sys.stderr,
                        flush=True,
                    )
            rows.append(
                {
                    "capacities": capacities,
                    "fairness": fairness,
                    "gain": gain,
                    "selectable": selectable(capacities),
                    "surfaces": surfaces,
                }
            )
        passing = [row for row in rows if row["selectable"]]
        selected_gain = passing[0]["gain"] if passing else None
        result = {
            "calibration_seeds": list(CALIBRATION_SEEDS),
            "claim_ceiling": "Creditless bounded mechanism calibration; no scientific, generic NPD, growth, Nursery, Living Mind, or capability credit.",
            "elapsed_seconds": time.monotonic() - started,
            "experiment_id": "NURSERY_NPD_CAPACITY_SURFACE_V1",
            "qualification_seeds": list(QUALIFICATION_SEEDS),
            "qualification_seeds_touched": False,
            "rows": rows,
            "schema": "nursery-npd-capacity-surface-v1-calibration-v1",
            "scientific_credit": False,
            "selected_gain": selected_gain,
            "status": "calibration_pass" if selected_gain is not None else "calibration_negative",
        }
        raw = stable_bytes(result)
        descriptor = os.open(args.out, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
        with os.fdopen(descriptor, "wb", closefd=True) as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
        print(json.dumps({"output": str(args.out), "selected_gain": selected_gain, "status": result["status"]}, sort_keys=True))
        return 0 if selected_gain is not None else 1
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, old_handler)


if __name__ == "__main__":
    raise SystemExit(main())

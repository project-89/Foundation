#!/usr/bin/env python3
"""Run the preregistered rung-0 N2 learned-sequence noise toy cohort."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import sys
from pathlib import Path
from typing import Any

import numpy as np

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from core import Model, STATES, expected_map, learn, make_codes, query, training_pairs
else:
    from .core import Model, STATES, expected_map, learn, make_codes, query, training_pairs


SCHEMA = "foundation-fable-n2-noise-config-v1"
RESULT_SCHEMA = "foundation-fable-n2-noise-results-v1"
ARMS = ("forward", "reverse", "scrambled")


def canonical_json(value: Any) -> bytes:
    return (json.dumps(value, sort_keys=True, separators=(",", ":")) + "\n").encode()


def load_config(path: Path) -> tuple[dict[str, Any], str]:
    raw = path.read_bytes()
    config = json.loads(raw)
    validate_config(config)
    return config, hashlib.sha256(raw).hexdigest()


def validate_config(config: dict[str, Any]) -> None:
    if config.get("schema") != SCHEMA:
        raise ValueError(f"schema must be {SCHEMA}")
    if config.get("claim_ceiling") != "rung_0_toy":
        raise ValueError("claim_ceiling must remain rung_0_toy")
    if tuple(config.get("arms", ())) != ARMS:
        raise ValueError(f"arms must be exactly {list(ARMS)}")
    train = config.get("train_seeds")
    holdout = config.get("holdout_seeds")
    if not train or not holdout or len(set(train)) != len(train) or len(set(holdout)) != len(holdout):
        raise ValueError("train_seeds and holdout_seeds must be nonempty and unique")
    if set(train) & set(holdout):
        raise ValueError("train and holdout seeds must be disjoint")
    grid = config.get("noise_grid", {})
    for key in ("cue_sigma", "dynamics_sigma"):
        values = grid.get(key)
        if not values or values[0] != 0.0 or values != sorted(set(values)):
            raise ValueError(f"{key} must be unique, sorted, and start at 0.0")
        if any(value < 0.0 for value in values):
            raise ValueError(f"{key} cannot contain negative values")
    model = config.get("model", {})
    positive = ("nodes_per_slot", "gain", "dt", "cue_strength", "relax_steps", "learning_rate", "laps")
    if any(float(model.get(key, 0)) <= 0 for key in positive):
        raise ValueError("all model size, gain, time, learning, and dose fields must be positive")
    gains = model.get("block_gains")
    if not isinstance(gains, list) or len(gains) != 3 or any(value <= 0 for value in gains):
        raise ValueError("block_gains must contain three positive numbers")


def _condition_key(cue_sigma: float, dynamics_sigma: float) -> str:
    return f"cue={cue_sigma:g}|dynamics={dynamics_sigma:g}"


def _graceful_degradation(
    condition_rows: list[dict[str, Any]],
    cue_grid: list[float],
    dynamics_grid: list[float],
) -> dict[str, Any]:
    by_key = {row["condition"]: row["successor_fidelity"] for row in condition_rows}
    matrix = [
        [by_key[_condition_key(cue, dynamics)] for dynamics in dynamics_grid]
        for cue in cue_grid
    ]
    conservative: list[list[float]] = []
    for cue_index in range(len(cue_grid)):
        row: list[float] = []
        for dynamics_index in range(len(dynamics_grid)):
            row.append(
                min(
                    matrix[i][j]
                    for i in range(cue_index + 1)
                    for j in range(dynamics_index + 1)
                )
            )
        conservative.append(row)
    increases = 0
    comparisons = 0
    for i, row in enumerate(matrix):
        for j, value in enumerate(row):
            if i:
                comparisons += 1
                increases += int(value > matrix[i - 1][j])
            if j:
                comparisons += 1
                increases += int(value > matrix[i][j - 1])
    return {
        "clean_fidelity": matrix[0][0],
        "terminal_fidelity": matrix[-1][-1],
        "mean_grid_fidelity": float(np.mean(matrix)),
        "raw_adjacent_increases": increases,
        "raw_adjacent_comparisons": comparisons,
        "conservative_worst_so_far_envelope": conservative,
        "note": "The envelope is descriptive; it is not a fitted response or a claim of monotonicity.",
    }


def run_experiment(config: dict[str, Any]) -> dict[str, Any]:
    model_config = config["model"]
    model = Model(
        nodes_per_slot=int(model_config["nodes_per_slot"]),
        gain=float(model_config["gain"]),
        dt=float(model_config["dt"]),
        cue_strength=float(model_config["cue_strength"]),
        relax_steps=int(model_config["relax_steps"]),
        block_gains=tuple(float(value) for value in model_config["block_gains"]),
    )
    cue_grid = [float(value) for value in config["noise_grid"]["cue_sigma"]]
    dynamics_grid = [float(value) for value in config["noise_grid"]["dynamics_sigma"]]
    learning_rate = float(model_config["learning_rate"])
    laps = int(model_config["laps"])
    arm_results: dict[str, Any] = {}

    for arm_index, arm in enumerate(ARMS):
        observations: dict[str, list[dict[str, Any]]] = {
            _condition_key(cue, dynamics): []
            for cue in cue_grid
            for dynamics in dynamics_grid
        }
        symmetry_checks: list[bool] = []
        schedules: list[dict[str, Any]] = []
        for train_seed in config["train_seeds"]:
            codes = make_codes(model.nodes_per_slot, int(train_seed))
            teaching_rng = np.random.default_rng(int(train_seed) + 100_003 * (arm_index + 1))
            pairs = training_pairs(arm, laps, teaching_rng)
            coupling = learn(model, codes, pairs, learning_rate)
            symmetry_checks.append(bool(np.array_equal(coupling, coupling.T)))
            schedules.append(
                {
                    "train_seed": train_seed,
                    "sha256": hashlib.sha256(canonical_json(pairs)).hexdigest(),
                    "events": len(pairs),
                }
            )
            target_map = expected_map(arm)
            for holdout_seed in config["holdout_seeds"]:
                for cue_index, cue_sigma in enumerate(cue_grid):
                    for dynamics_index, dynamics_sigma in enumerate(dynamics_grid):
                        correct = 0
                        overlaps: list[float] = []
                        predictions: list[dict[str, int]] = []
                        for current in STATES:
                            stream_seed = (
                                int(holdout_seed) * 1_000_003
                                + int(train_seed) * 10_007
                                + arm_index * 1_009
                                + cue_index * 101
                                + dynamics_index * 17
                                + (current + 1)
                            )
                            prediction, overlap = query(
                                model,
                                coupling,
                                codes,
                                current,
                                cue_sigma,
                                dynamics_sigma,
                                np.random.default_rng(stream_seed),
                            )
                            expected = target_map[current]
                            correct += int(prediction == expected)
                            overlaps.append(overlap)
                            predictions.append({"current": current, "predicted": prediction, "expected": expected})
                        observations[_condition_key(cue_sigma, dynamics_sigma)].append(
                            {
                                "train_seed": train_seed,
                                "holdout_seed": holdout_seed,
                                "correct": correct,
                                "total": len(STATES),
                                "mean_overlap": float(np.mean(overlaps)),
                                "predictions": predictions,
                            }
                        )

        condition_rows: list[dict[str, Any]] = []
        for cue_sigma in cue_grid:
            for dynamics_sigma in dynamics_grid:
                key = _condition_key(cue_sigma, dynamics_sigma)
                trials = observations[key]
                condition_rows.append(
                    {
                        "condition": key,
                        "cue_sigma": cue_sigma,
                        "dynamics_sigma": dynamics_sigma,
                        "successor_fidelity": sum(row["correct"] for row in trials)
                        / sum(row["total"] for row in trials),
                        "mean_readout_overlap": float(np.mean([row["mean_overlap"] for row in trials])),
                        "trials": trials,
                    }
                )
        arm_results[arm] = {
            "scored_against": "forward" if arm == "scrambled" else arm,
            "teaching_schedules": schedules,
            "symmetric_after_training": all(symmetry_checks),
            "conditions": condition_rows,
            "graceful_degradation": _graceful_degradation(condition_rows, cue_grid, dynamics_grid),
        }

    return {
        "schema": RESULT_SCHEMA,
        "claim_ceiling": "rung_0_toy",
        "interpretation": config["interpretation"],
        "train_seeds": config["train_seeds"],
        "holdout_seeds": config["holdout_seeds"],
        "noise_grid": config["noise_grid"],
        "arms": arm_results,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    arguments = parser.parse_args(argv)
    config, config_sha = load_config(arguments.config)

    required = config["environment"]
    actual_python = platform.python_version()
    actual_numpy = np.__version__
    if actual_python != required["python"] or actual_numpy != required["numpy"]:
        raise RuntimeError(
            f"environment mismatch: required Python {required['python']}/NumPy {required['numpy']}; "
            f"got Python {actual_python}/NumPy {actual_numpy}"
        )

    arguments.out_dir.mkdir(parents=True, exist_ok=False)
    results = run_experiment(config)
    results["config_sha256"] = config_sha
    results["environment"] = {"python": actual_python, "numpy": actual_numpy}
    (arguments.out_dir / "results.json").write_bytes(canonical_json(results))
    summary = {
        "schema": "foundation-fable-n2-noise-summary-v1",
        "claim_ceiling": "rung_0_toy",
        "config_sha256": config_sha,
        "arms": {
            arm: payload["graceful_degradation"]
            for arm, payload in results["arms"].items()
        },
    }
    (arguments.out_dir / "summary.json").write_bytes(canonical_json(summary))
    print(json.dumps(summary, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

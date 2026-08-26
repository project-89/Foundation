#!/usr/bin/env python3
"""Execute the frozen governed multiwell append-and-recall assay."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import time
from typing import Any, Iterable, Mapping, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_multiwell_append_recall_v2 import model


SCIENTIFIC_SEEDS = (2026082801, 2026082802, 2026082803, 2026082804)
SYNTHETIC_SEED = 990207
COMMAND_ID = "RUN_NURSERY_MULTIWELL_APPEND_RECALL_V2_SCIENTIFIC"
INTERNAL_TIMEOUT_SECONDS = 480
OUTPUT_LIMIT_BYTES = 5_000_000
OUTPUT_FILES = (
    "result.json",
    "EXPERIMENT_JOURNAL.md",
    "output-manifest.json",
    "COMPLETE.json",
)
GOVERNED_OUTPUT = Path(
    "experiments/lm_core/results/nursery_multiwell_append_recall_v2/governed-v2"
)
GOVERNED_CLAIM = Path(
    "experiments/lm_core/execution_leases/nursery_multiwell_append_recall_v2/governed-v2.json"
)
PREREG_RELATIVE = Path(
    "experiments/lm_core/nursery_multiwell_append_recall_v2/scientific_preregistration.json"
)
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_MULTIWELL_APPEND_RECALL_V2_DESIGN_2026-08-26.md"
)
HYPOTHESIS_RELATIVE = Path("experiments/lm_core/hypotheses/LMHYP-0034.json")
SOURCE_PATHS = (
    "experiments/lm_core/hypotheses/LMHYP-0034.json",
    "experiments/lm_core/protocols/NURSERY_MULTIWELL_APPEND_RECALL_V2_DESIGN_2026-08-26.md",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/model.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/runner.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/validate_results.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/source_contract_check.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/scientific_preregistration.json",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/requirements-science.lock",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/README.md",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/PUBLISHER_ADAPTER_ACTIVATION_PLAN.md",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/tests/__init__.py",
    "experiments/lm_core/nursery_multiwell_append_recall_v2/tests/test_multiwell_append_recall.py",
    "experiments/lm_core/command_center/research_registration.py",
    "experiments/lm_core/command_center/scientific_result_publisher.py",
    "experiments/lm_core/tests/test_research_runtime.py",
    "experiments/lm_core/tests/test_scientific_result_publisher.py",
)


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        while block := handle.read(1024 * 1024):
            digest.update(block)
    return digest.hexdigest()


def load_json(path: Path, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as exc:
        raise model.MultiwellError(f"cannot read {label}: {exc}") from exc
    model.require(isinstance(value, dict), f"{label} is not an object")
    return value


def source_manifest() -> dict[str, str]:
    result: dict[str, str] = {}
    for relative in SOURCE_PATHS:
        path = ROOT / relative
        model.require(path.is_file(), f"reviewed source path absent: {relative}")
        result[relative] = sha256_file(path)
    return result


def _write_closed(path: Path, raw: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o444)
    try:
        with os.fdopen(descriptor, "wb", closefd=True) as handle:
            handle.write(raw)
            handle.flush()
            os.fsync(handle.fileno())
    except BaseException:
        try:
            path.unlink()
        except FileNotFoundError:
            pass
        raise


def write_closed_json(path: Path, value: Any) -> bytes:
    raw = model.stable_json_bytes(value)
    _write_closed(path, raw)
    return raw


def _sealed_artifact(path: Path, relative: str) -> dict[str, Any]:
    info = path.stat(follow_symlinks=False)
    model.require(stat.S_ISREG(info.st_mode), f"output is not regular: {relative}")
    model.require(info.st_nlink == 1, f"output is linked: {relative}")
    model.require(info.st_mode & 0o222 == 0, f"output is writable: {relative}")
    return {"bytes": info.st_size, "path": relative, "sha256": sha256_file(path)}


def select_governed_activity(activity: Mapping[str, Any]) -> dict[str, Any]:
    active = activity.get("active")
    model.require(isinstance(active, list), "Foundation activity projection is malformed")
    matches: list[dict[str, Any]] = []
    for row in active:
        if not isinstance(row, dict):
            continue
        work_id = row.get("work_id")
        object_sha = row.get("object_sha256")
        if not isinstance(work_id, str) or not isinstance(object_sha, str):
            continue
        relative = Path(
            f"program/living_mind/work_objects/{work_id}/work_spec/{object_sha}.json"
        )
        path = ROOT / relative
        if not path.is_file():
            continue
        spec = load_json(path, "active multiwell WorkSpec")
        if spec.get("question", {}).get("protocol_evidence_id") == model.PROTOCOL_ID:
            matches.append({**row, "spec": spec})
    model.require(len(matches) == 1, "exactly one active multiwell scientific Work is required")
    selected = matches[0]
    model.require(
        selected.get("actor") == "foundation-ci",
        "governed scientific execution requires packet-assigned executor custody",
    )
    commands = selected["spec"].get("exact_commands")
    model.require(
        isinstance(commands, list)
        and len(commands) == 1
        and isinstance(commands[0], dict)
        and commands[0].get("command_id") == COMMAND_ID,
        "governed scientific command identity drift",
    )
    return selected


def require_governed_executor_custody() -> dict[str, Any]:
    result = subprocess.run(
        [str(ROOT / "foundationctl"), "lm-work-activity-list"],
        cwd=ROOT,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
        timeout=120,
    )
    model.require(result.returncode == 0, "Foundation activity projection failed")
    try:
        activity = json.loads(result.stdout)
    except json.JSONDecodeError as exc:
        raise model.MultiwellError("Foundation activity projection is not JSON") from exc
    return select_governed_activity(activity)


def _median(values: Iterable[float]) -> float:
    rows = np.asarray(list(values), dtype=np.float64)
    model.require(rows.size > 0 and bool(np.isfinite(rows).all()), "empty/nonfinite median")
    return float(np.median(rows))






def _aggregate_cells(cells: Mapping[str, Mapping[str, Any]], addresses: Iterable[int]) -> dict[str, Any]:
    selected = [cells[str(address)] for address in addresses]
    model.require(selected, "cannot aggregate an empty cell set")
    direct = [float(row["direct"]["fidelity"]) for row in selected]
    cue_rows = [row["cue_withdrawal"] for row in selected if row["cue_withdrawal"] is not None]
    return {
        "direct_fidelity": float(np.mean(direct)),
        "direct_passed": all(bool(row["direct"]["passed"]) for row in selected),
        "cue_fidelity": float(np.mean([row["cue"]["fidelity"] for row in cue_rows])) if cue_rows else None,
        "cue_passed": all(bool(row["cue"]["passed"]) for row in cue_rows) if cue_rows else True,
        "withdrawal_fidelity": float(np.mean([row["withdrawal"]["fidelity"] for row in cue_rows])) if cue_rows else None,
        "withdrawal_passed": all(bool(row["withdrawal"]["passed"]) for row in cue_rows) if cue_rows else True,
    }






def run_scenario_batch(
    seeds: Sequence[int],
    scenarios: Mapping[str, Mapping[str, Any]],
    *,
    direct_duration: float,
    cue_duration: float,
    withdrawal_duration: float,
    dt: float,
    replicates: int,
    deadline: float,
    timings: dict[str, Any] | None = None,
) -> dict[str, dict[str, dict[str, Any]]]:
    """Run heterogeneous carrier scenarios in one direct and three cue paths."""

    phase_started = time.monotonic()
    direct_initial_rows: list[np.ndarray] = []
    direct_carrier_rows: list[np.ndarray] = []
    direct_active_rows: list[np.ndarray] = []
    direct_additive_rows: list[bool] = []
    direct_meta: dict[tuple[str, int, int], tuple[slice, np.ndarray]] = {}
    cursor = 0
    for scenario_id, scenario in scenarios.items():
        carrier = scenario["carrier"]
        lane = int(scenario.get("lane", 0))
        padded, active, additive = model.padded_carrier(carrier)
        for seed in seeds:
            for address in scenario["targets"]:
                perturb = model.exact_rms_perturbations(
                    seed,
                    f"lane={lane}/target={address}/stream=direct-initial",
                    replicates,
                    0.20,
                )
                initial = model.wrap(model.harmonic_state(address)[None, :] + perturb)
                direct_initial_rows.append(initial)
                direct_carrier_rows.extend([padded] * replicates)
                direct_active_rows.extend([active] * replicates)
                direct_additive_rows.extend([additive] * replicates)
                direct_meta[(scenario_id, seed, address)] = (
                    slice(cursor, cursor + replicates),
                    perturb,
                )
                cursor += replicates
    direct_initial = np.concatenate(direct_initial_rows, axis=0)
    direct_started = time.monotonic()
    direct_terminal = model.evolve_rk4_batched_carriers(
        direct_initial,
        np.stack(direct_carrier_rows),
        np.stack(direct_active_rows),
        np.asarray(direct_additive_rows, dtype=bool),
        duration=direct_duration,
        dt=dt,
        deadline=deadline,
    )
    direct_finished = time.monotonic()

    cue_initial_rows: list[np.ndarray] = []
    cue_target_rows: list[np.ndarray] = []
    cue_carrier_rows: list[np.ndarray] = []
    cue_active_rows: list[np.ndarray] = []
    cue_additive_rows: list[bool] = []
    cue_meta: dict[
        tuple[str, int, int], tuple[slice, np.ndarray, tuple[int, ...]]
    ] = {}
    cursor = 0
    for scenario_id, scenario in scenarios.items():
        if not bool(scenario.get("cue", True)):
            continue
        carrier = scenario["carrier"]
        lane = int(scenario.get("lane", 0))
        padded, active, additive = model.padded_carrier(carrier)
        scores = tuple(scenario["scores"])
        for seed in seeds:
            for address in scenario["targets"]:
                distractors = tuple(row for row in scores if row != address)
                model.require(distractors, "cued scenario lacks a distractor")
                perturbations = np.concatenate(
                    [
                        model.exact_rms_perturbations(
                            seed,
                            f"lane={lane}/target={address}/distractor={distractor}/stream=cue-initial",
                            1,
                            0.10,
                        )
                        for distractor in distractors
                    ],
                    axis=0,
                )
                initial = np.stack(
                    [
                        model.cue_initial_state(address, distractor, perturbation)
                        for distractor, perturbation in zip(
                            distractors, perturbations, strict=True
                        )
                    ]
                )
                count = len(distractors)
                cue_initial_rows.append(initial)
                cue_target_rows.extend([model.harmonic_state(address)] * count)
                cue_carrier_rows.extend([padded] * count)
                cue_active_rows.extend([active] * count)
                cue_additive_rows.extend([additive] * count)
                cue_meta[(scenario_id, seed, address)] = (
                    slice(cursor, cursor + count),
                    perturbations,
                    distractors,
                )
                cursor += count
    cue_initial = np.concatenate(cue_initial_rows, axis=0)
    cue_targets = np.stack(cue_target_rows)
    cue_rows_array = np.stack(cue_carrier_rows)
    cue_active_array = np.stack(cue_active_rows)
    cue_additive_array = np.asarray(cue_additive_rows, dtype=bool)
    cue_started = time.monotonic()
    cued = model.evolve_rk4_batched_carriers(
        cue_initial,
        cue_rows_array,
        cue_active_array,
        cue_additive_array,
        duration=cue_duration,
        dt=dt,
        cue_target=cue_targets,
        cue_strength=model.CUE_STRENGTH,
        deadline=deadline,
    )
    cue_finished = time.monotonic()
    no_cue_started = time.monotonic()
    no_cue = model.evolve_rk4_batched_carriers(
        cue_initial,
        cue_rows_array,
        cue_active_array,
        cue_additive_array,
        duration=cue_duration,
        dt=dt,
        deadline=deadline,
    )
    no_cue_finished = time.monotonic()
    withdrawal_started = time.monotonic()
    withdrawn = model.evolve_rk4_batched_carriers(
        cued,
        cue_rows_array,
        cue_active_array,
        cue_additive_array,
        duration=withdrawal_duration,
        dt=dt,
        deadline=deadline,
    )
    withdrawal_finished = time.monotonic()

    result: dict[str, dict[str, dict[str, Any]]] = {}
    required_correct = math.ceil(0.9375 * replicates)
    for scenario_id, scenario in scenarios.items():
        scores = tuple(scenario["scores"])
        by_seed: dict[str, dict[str, Any]] = {}
        for seed in seeds:
            cells: dict[str, Any] = {}
            for address in scenario["targets"]:
                direct_slice, perturb = direct_meta[(scenario_id, seed, address)]
                initial = direct_initial[direct_slice]
                terminal = direct_terminal[direct_slice]
                target = model.harmonic_state(address)
                initial_error = model.relational_error(initial, target)
                correct, terminal_error = model.classify_modes(
                    terminal, scores, output_only=False, requested=address
                )
                initial_median = _median(initial_error)
                terminal_median = _median(terminal_error)
                direct = {
                    "classification_sha256": model.sha256_bytes(
                        np.ascontiguousarray(correct, dtype=np.uint8).tobytes()
                    ),
                    "correct": int(np.count_nonzero(correct)),
                    "fidelity": float(np.mean(correct)),
                    "initial_error_median": initial_median,
                    "passed": bool(
                        int(np.count_nonzero(correct)) >= required_correct
                        and terminal_median <= 0.10 * initial_median
                        and terminal_median <= 0.03
                    ),
                    "perturbation_sha256": model.digest_float64(perturb),
                    "replicates": replicates,
                    "terminal_error_median": terminal_median,
                    "terminal_to_initial_median_ratio": terminal_median
                    / max(initial_median, 1e-15),
                }
                if (scenario_id, seed, address) not in cue_meta:
                    cue_withdrawal = None
                else:
                    cue_slice, perturbations, distractors = cue_meta[
                        (scenario_id, seed, address)
                    ]
                    cue_correct, cue_error = model.classify_modes(
                        cued[cue_slice], scores, output_only=True, requested=address
                    )
                    _, no_cue_error = model.classify_modes(
                        no_cue[cue_slice], scores, output_only=True, requested=address
                    )
                    withdrawal_correct, withdrawal_error = model.classify_modes(
                        withdrawn[cue_slice], scores, output_only=True, requested=address
                    )
                    cue_fidelity = float(np.mean(cue_correct))
                    withdrawal_fidelity = float(np.mean(withdrawal_correct))
                    cue_error_median = _median(cue_error)
                    withdrawal_error_median = _median(withdrawal_error)
                    relative_advantage = 1.0 - cue_error / np.maximum(
                        no_cue_error, 1e-15
                    )
                    cue_withdrawal = {
                        "cue": {
                            "classification_sha256": model.sha256_bytes(
                                np.ascontiguousarray(
                                    cue_correct, dtype=np.uint8
                                ).tobytes()
                            ),
                            "correct": int(np.count_nonzero(cue_correct)),
                            "fidelity": cue_fidelity,
                            "output_error_median": cue_error_median,
                            "paired_no_cue_relative_advantage_median": _median(
                                relative_advantage
                            ),
                            "passed": bool(
                                cue_fidelity >= 0.75
                                and cue_error_median <= 0.25
                                and _median(relative_advantage) >= 0.30
                            ),
                        },
                        "distractor_count": len(distractors),
                        "initial_sha256": model.digest_float64(cue_initial[cue_slice]),
                        "per_distractor_perturbation_sha256": {
                            str(distractor): model.digest_float64(
                                perturbations[index : index + 1]
                            )
                            for index, distractor in enumerate(distractors)
                        },
                        "perturbation_sha256": model.digest_float64(perturbations),
                        "withdrawal": {
                            "classification_sha256": model.sha256_bytes(
                                np.ascontiguousarray(
                                    withdrawal_correct, dtype=np.uint8
                                ).tobytes()
                            ),
                            "correct": int(np.count_nonzero(withdrawal_correct)),
                            "fidelity": withdrawal_fidelity,
                            "fidelity_drop": cue_fidelity - withdrawal_fidelity,
                            "output_error_median": withdrawal_error_median,
                            "passed": bool(
                                withdrawal_fidelity >= 0.75
                                and withdrawal_error_median <= 0.25
                                and cue_fidelity - withdrawal_fidelity <= 0.05 + 1e-15
                            ),
                        },
                    }
                cells[str(address)] = {
                    "direct": direct,
                    "cue_withdrawal": cue_withdrawal,
                }
            by_seed[str(seed)] = {
                "cells": cells,
                "pooled": _aggregate_cells(cells, scenario["targets"]),
            }
        result[scenario_id] = by_seed
    finished = time.monotonic()
    if timings is not None:
        timings.update(
            {
                "cue_preparation_seconds": cue_started - direct_finished,
                "cue_seconds": cue_finished - cue_started,
                "cue_states": int(len(cue_initial)),
                "direct_preparation_seconds": direct_started - phase_started,
                "direct_seconds": direct_finished - direct_started,
                "direct_states": int(len(direct_initial)),
                "no_cue_seconds": no_cue_finished - no_cue_started,
                "scenario_count": len(scenarios),
                "scoring_seconds": finished - withdrawal_finished,
                "total_seconds": finished - phase_started,
                "withdrawal_seconds": withdrawal_finished - withdrawal_started,
            }
        )
    return result


def _structural_for(carrier: model.Carrier, addresses: Sequence[int]) -> dict[str, Any]:
    cells = {
        str(address): model.structural_metrics(carrier, address)
        for address in addresses
    }
    nonerasure = all(
        row["energy_abs"] <= 1e-12 and row["gradient_rms"] <= 1e-11
        for row in cells.values()
    )
    margin = all(
        row["transverse_min_eigenvalue"] >= model.TRANSVERSE_GATE
        for row in cells.values()
    )
    return {"cells": cells, "margin_passed": margin, "stationarity_passed": nonerasure}


def _nested_ep(
    seed: int, target: int, carrier: model.Carrier, *, lane: int = 0
) -> dict[str, Any]:
    """Small nested-prefix paired estimator; descriptive, never a primary gate."""

    chains = 512
    initial = np.empty((chains, model.N), dtype=np.float64)
    free_noise = np.empty((64, chains, model.N), dtype=np.float64)
    signed_noise = np.empty((64, chains, model.N), dtype=np.float64)
    for chain in range(chains):
        initial[chain] = model.rng_for(
            seed, f"lane={lane}/target={target}/chain={chain}/stream=ep-initial"
        ).standard_normal(model.N)
        free_noise[:, chain] = model.rng_for(
            seed, f"lane={lane}/target={target}/chain={chain}/stream=ep-free-noise"
        ).standard_normal((64, model.N))
        signed_noise[:, chain] = model.rng_for(
            seed, f"lane={lane}/target={target}/chain={chain}/stream=ep-signed-noise"
        ).standard_normal((64, model.N))
    state = model.wrap(initial)
    target_state = model.harmonic_state(target)
    scale = math.sqrt(2.0 * 0.01 / 20.0)
    for step in range(64):
        drift = model.carrier_drift(
            state,
            carrier,
            cue_target=target_state,
            cue_strength=6.0,
        )
        state = model.wrap(state + 0.01 * drift + scale * free_noise[step])
    plus = state.copy()
    minus = state.copy()
    for step in range(64):
        shared = scale * signed_noise[step]
        base_plus = model.carrier_drift(plus, carrier)
        base_minus = model.carrier_drift(minus, carrier)
        plus[..., model.N_SOURCE :] += 0.0
        nudge_plus = np.zeros_like(plus)
        nudge_minus = np.zeros_like(minus)
        nudge = 0.1 * np.sin(target_state[model.N_SOURCE :] - plus[:, model.N_SOURCE :])
        nudge_plus[:, model.N_SOURCE :] = nudge
        nudge = -0.1 * np.sin(target_state[model.N_SOURCE :] - minus[:, model.N_SOURCE :])
        nudge_minus[:, model.N_SOURCE :] = nudge
        plus = model.wrap(plus + 0.01 * (base_plus + nudge_plus) + shared)
        minus = model.wrap(minus + 0.01 * (base_minus + nudge_minus) + shared)
    plus_observable = np.cos(plus[:, model.EDGE_V] - plus[:, model.EDGE_U])
    minus_observable = np.cos(minus[:, model.EDGE_V] - minus[:, model.EDGE_U])
    contrasts = (np.cumsum(plus_observable - minus_observable, axis=0)) / 0.2
    estimates = {count: contrasts[count - 1] / count for count in (32, 128, 512)}
    oracle = np.cos(model.desired_gap_row(target))
    return {
        str(count): {
            "cosine_to_512": 1.0 if count == 512 else model.cosine(estimates[count], estimates[512]),
            "cosine_to_supported_coordinate": model.cosine(estimates[count], oracle),
            "digest_sha256": model.digest_float64(estimates[count]),
            "norm": float(np.linalg.norm(estimates[count])),
        }
        for count in (32, 128, 512)
    } | {
        "initial_stream_sha256": model.digest_float64(initial),
        "paired_signed_stream_sha256": model.digest_float64(signed_noise),
    }


def _prefix_receipt(prefix: int) -> dict[str, Any]:
    bank = model.MemoryBank.prefix(prefix)
    return {
        "addresses": list(bank.addresses),
        "digest_sha256": bank.digest(),
        "row_receipts": bank.row_receipts(),
    }


def scenario_definitions(*, include_controls: bool) -> dict[str, dict[str, Any]]:
    scenarios: dict[str, dict[str, Any]] = {}
    for prefix in range(1, 6):
        bank = model.MemoryBank.prefix(prefix)
        scenarios[f"primary-{prefix}"] = {
            "carrier": model.Carrier("product", bank),
            "cue": prefix in (4, 5),
            "scores": bank.addresses,
            "targets": bank.addresses,
        }
    if include_controls:
        final_bank = model.MemoryBank.prefix(5)
        scenarios.update(
            {
                "edge-label-scramble": {
                    "carrier": model.Carrier("product", model.scramble_bank(final_bank)),
                    "cue": True,
                    "scores": model.STORED_ADDRESSES,
                    "targets": model.STORED_ADDRESSES,
                },
                "overwrite": {
                    "carrier": model.Carrier("product", model.overwrite_bank()),
                    "cue": True,
                    "scores": model.STORED_ADDRESSES,
                    "targets": model.STORED_ADDRESSES,
                },
                "additive-pairwise": {
                    "carrier": model.Carrier("additive", final_bank),
                    "cue": True,
                    "scores": model.STORED_ADDRESSES,
                    "targets": model.STORED_ADDRESSES,
                },
                "unwritten": {
                    "carrier": model.Carrier("product", final_bank),
                    "cue": True,
                    "scores": (*model.STORED_ADDRESSES, model.UNWRITTEN_ADDRESS),
                    "targets": (model.UNWRITTEN_ADDRESS,),
                },
            }
        )
        for address in model.STORED_ADDRESSES:
            scenarios[f"supported-oracle-{address}"] = {
                "carrier": model.Carrier(
                    "product",
                    model.MemoryBank((address,), model.desired_gap_rows((address,))),
                ),
                "cue": True,
                "scores": model.STORED_ADDRESSES,
                "targets": (address,),
            }
    return scenarios


def run_units_batched(
    seeds: Sequence[int],
    *,
    direct_duration: float,
    cue_duration: float,
    withdrawal_duration: float,
    dt: float,
    replicates: int,
    deadline: float,
    include_controls: bool,
) -> list[dict[str, Any]]:
    scenarios = scenario_definitions(include_controls=include_controls)
    dynamics = run_scenario_batch(
        seeds,
        scenarios,
        direct_duration=direct_duration,
        cue_duration=cue_duration,
        withdrawal_duration=withdrawal_duration,
        dt=dt,
        replicates=replicates,
        deadline=deadline,
    )
    units: list[dict[str, Any]] = []
    final_carrier = model.Carrier("product", model.MemoryBank.prefix(5))
    for seed in seeds:
        prefixes: dict[str, Any] = {}
        for prefix in range(1, 6):
            bank = model.MemoryBank.prefix(prefix)
            carrier = model.Carrier("product", bank)
            prefixes[str(prefix)] = {
                "dynamic": dynamics[f"primary-{prefix}"][str(seed)],
                "memory_receipt": _prefix_receipt(prefix),
                "structural": _structural_for(carrier, bank.addresses),
            }
        pre = model.MemoryBank.prefix(4)
        post = pre.append(5)
        prefix_bytes_preserved = bool(
            np.ascontiguousarray(pre.rows, dtype="<f8").tobytes()
            == np.ascontiguousarray(post.rows[:4], dtype="<f8").tobytes()
        )
        p4 = prefixes["4"]["dynamic"]
        p5 = prefixes["5"]["dynamic"]
        p5_old = _aggregate_cells(p5["cells"], (1, 2, 3, 4))
        paired_direct = all(
            p4["cells"][str(address)]["direct"]["perturbation_sha256"]
            == p5["cells"][str(address)]["direct"]["perturbation_sha256"]
            for address in (1, 2, 3, 4)
        )
        paired_cue = True
        for address in (1, 2, 3, 4):
            left = p4["cells"][str(address)]["cue_withdrawal"][
                "per_distractor_perturbation_sha256"
            ]
            right = p5["cells"][str(address)]["cue_withdrawal"][
                "per_distractor_perturbation_sha256"
            ]
            paired_cue = paired_cue and all(
                right.get(distractor) == digest
                for distractor, digest in left.items()
            )
        append = {
            "old_direct_fidelity_drop": p4["pooled"]["direct_fidelity"]
            - p5_old["direct_fidelity"],
            "old_cue_fidelity_drop": p4["pooled"]["cue_fidelity"]
            - p5_old["cue_fidelity"],
            "old_withdrawal_fidelity_drop": p4["pooled"]["withdrawal_fidelity"]
            - p5_old["withdrawal_fidelity"],
            "paired_direct_bytes_preserved": paired_direct,
            "paired_existing_distractor_bytes_preserved": paired_cue,
            "prefix_bytes_preserved": prefix_bytes_preserved,
        }
        append["passed"] = bool(
            prefix_bytes_preserved
            and paired_direct
            and paired_cue
            and append["old_direct_fidelity_drop"] <= 0.05 + 1e-15
            and append["old_cue_fidelity_drop"] <= 0.10 + 1e-15
            and append["old_withdrawal_fidelity_drop"] <= 0.10 + 1e-15
            and p5["cells"]["5"]["direct"]["passed"]
            and p5["cells"]["5"]["cue_withdrawal"]["cue"]["passed"]
            and p5["cells"]["5"]["cue_withdrawal"]["withdrawal"]["passed"]
        )

        controls: dict[str, Any] = {}
        specificity_passed = True
        overwrite_valid: bool | None = None
        scramble_full_pass: bool | None = None
        if include_controls:
            unwritten_dynamic = dynamics["unwritten"][str(seed)]["cells"][
                str(model.UNWRITTEN_ADDRESS)
            ]
            unwritten_structural = model.structural_metrics(
                final_carrier, model.UNWRITTEN_ADDRESS
            )
            unwritten_passed = bool(
                unwritten_dynamic["cue_withdrawal"]["withdrawal"]["fidelity"]
                <= 0.25
                and unwritten_structural["gradient_rms"] > 0.10
            )
            controls["unwritten"] = {
                "dynamic": unwritten_dynamic,
                "passed": unwritten_passed,
                "structural": unwritten_structural,
            }

            scramble_carrier = scenarios["edge-label-scramble"]["carrier"]
            scramble_structural = _structural_for(
                scramble_carrier, model.STORED_ADDRESSES
            )
            scramble_dynamic = dynamics["edge-label-scramble"][str(seed)]
            scramble_full_pass = bool(
                scramble_structural["stationarity_passed"]
                and scramble_structural["margin_passed"]
                and scramble_dynamic["pooled"]["direct_passed"]
                and scramble_dynamic["pooled"]["cue_passed"]
                and scramble_dynamic["pooled"]["withdrawal_passed"]
            )
            controls["edge_label_scramble"] = {
                "dynamic": scramble_dynamic,
                "full_stack_passed": scramble_full_pass,
                "passed": not scramble_full_pass,
                "structural": scramble_structural,
            }

            overwrite_dynamic = dynamics["overwrite"][str(seed)]
            overwrite_old = _aggregate_cells(overwrite_dynamic["cells"], (1, 2, 3, 4))
            overwrite_new = overwrite_dynamic["cells"]["5"]
            overwrite_old_max = max(
                overwrite_old["direct_fidelity"],
                float(overwrite_old["cue_fidelity"]),
                float(overwrite_old["withdrawal_fidelity"]),
            )
            overwrite_valid = bool(
                overwrite_new["direct"]["passed"]
                and overwrite_new["cue_withdrawal"]["cue"]["passed"]
                and overwrite_new["cue_withdrawal"]["withdrawal"]["passed"]
                and overwrite_old_max <= 0.25
            )
            controls["overwrite"] = {
                "dynamic": overwrite_dynamic,
                "old_pooled_fidelity_max": overwrite_old_max,
                "passed": overwrite_valid,
            }
            additive_carrier = scenarios["additive-pairwise"]["carrier"]
            controls["additive_pairwise"] = {
                "dynamic": dynamics["additive-pairwise"][str(seed)],
                "structural": _structural_for(additive_carrier, model.STORED_ADDRESSES),
            }
            controls["supported_oracle"] = {
                "cells": {
                    str(address): {
                        "dynamic": dynamics[f"supported-oracle-{address}"][str(seed)][
                            "cells"
                        ][str(address)],
                        "structural": model.structural_metrics(
                            scenarios[f"supported-oracle-{address}"]["carrier"],
                            address,
                        ),
                    }
                    for address in model.STORED_ADDRESSES
                }
            }
            controls["nested_ep"] = {
                str(address): _nested_ep(seed, address, final_carrier)
                for address in model.STORED_ADDRESSES
            }
            specificity_passed = unwritten_passed
        hard_control_diagnostics = {
            "both_failed": (
                bool(not overwrite_valid and scramble_full_pass)
                if include_controls
                else None
            ),
            "evaluated": include_controls,
            "overwrite_passed": overwrite_valid,
            "scramble_full_stack_passed": scramble_full_pass,
            "scramble_passed": (
                bool(not scramble_full_pass) if include_controls else None
            ),
        }

        predicates = {
            "append_retention": bool(append["passed"]),
            "cue_withdrawal": all(
                prefixes[str(prefix)]["dynamic"]["pooled"]["withdrawal_passed"]
                for prefix in (4, 5)
            ),
            "direct_return": all(
                row["dynamic"]["pooled"]["direct_passed"] for row in prefixes.values()
            ),
            "nonerasure": bool(
                prefix_bytes_preserved
                and all(
                    row["structural"]["stationarity_passed"]
                    for row in prefixes.values()
                )
            ),
            "source_capture": all(
                prefixes[str(prefix)]["dynamic"]["pooled"]["cue_passed"]
                for prefix in (4, 5)
            ),
            "specificity": specificity_passed,
            "transverse_margin": all(
                row["structural"]["margin_passed"] for row in prefixes.values()
            ),
        }
        units.append(
            {
                "append": append,
                "controls": controls,
                "hard_control_diagnostics": hard_control_diagnostics,
                "predicates": predicates,
                "prefixes": prefixes,
                "seed": seed,
            }
        )
    return units

def classify(
    units: Sequence[Mapping[str, Any]], *, hard_controls_required: bool = True
) -> str:
    model.require(bool(units), "terminal classification requires at least one unit")
    model.require(type(hard_controls_required) is bool, "hard-control mode drift")
    if hard_controls_required:
        diagnostics = [unit.get("hard_control_diagnostics") for unit in units]
        model.require(
            all(
                isinstance(row, Mapping)
                and row.get("evaluated") is True
                and type(row.get("overwrite_passed")) is bool
                and type(row.get("scramble_passed")) is bool
                for row in diagnostics
            ),
            "hard-control diagnostics are incomplete",
        )
        overwrite_failed = any(not row["overwrite_passed"] for row in diagnostics)
        scramble_failed = any(not row["scramble_passed"] for row in diagnostics)
        if overwrite_failed and scramble_failed:
            return "MULTIWELL_BOTH_HARD_CONTROLS_FAILED"
        if overwrite_failed:
            return "MULTIWELL_OVERWRITE_CONTROL_FAILED"
        if scramble_failed:
            return "MULTIWELL_SCRAMBLE_CONTROL_FAILED"
    predicates = {
        key: all(bool(unit["predicates"][key]) for unit in units)
        for key in units[0]["predicates"]
    }
    if not predicates["nonerasure"]:
        return "MULTIWELL_NONERASURE_FAILURE"
    if not predicates["transverse_margin"]:
        return "STATIONARY_WITHOUT_TRANSVERSE_MARGIN"
    if not predicates["direct_return"]:
        return "SUPPORTED_TRANSVERSE_MODES_NO_DIRECT_RETURN"
    if not predicates["source_capture"]:
        return "SUPPORTED_LOCAL_FIVE_MODE_CARRIER_NO_SOURCE_CAPTURE"
    if not predicates["cue_withdrawal"]:
        return "SUPPORTED_SOURCE_CAPTURE_NO_CUE_WITHDRAWAL"
    if not predicates["append_retention"]:
        return "SUPPORTED_CUE_RECALL_NOT_APPEND_RETAINED"
    if not predicates["specificity"]:
        return "SUPPORTED_FIVE_MODE_APPEND_RECALL_UNSPECIFIC"
    return "SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL"


def _journal(result: Mapping[str, Any], elapsed: float) -> bytes:
    lines = [
        "# NURSERY_MULTIWELL_APPEND_RECALL_V2 experiment journal",
        "",
        f"- Terminal: `{result['terminal_token']}`",
        f"- Scientific credit at execution: `{str(result['scientific_credit']).lower()}`",
        f"- Seeds completed: `{len(result['units'])}`",
        f"- Runtime: `{elapsed:.6f}` seconds",
        "- Bulk states retained: `false`",
        "",
        "The machine result contains the exact frozen gates, compact per-cell scalars,",
        "persisted per-seed hard-control diagnostics, RNG digests, and append receipts.",
        "No trajectory or state was retained. Hard-control failures are valid credit-false",
        "scientific terminals; integrity, nonfinite, and custody failures remain INVALID_ASSAY.",
        "A fresh result referee and distinct Decision maker must interpret this terminal.",
        "",
    ]
    return "\n".join(lines).encode("utf-8")


def _enforce_output(out: Path, *, complete: bool) -> list[dict[str, Any]]:
    actual = sorted(path.name for path in out.iterdir())
    expected = list(OUTPUT_FILES if complete else OUTPUT_FILES[:2])
    model.require(actual == sorted(expected), "output path census drift")
    rows = [_sealed_artifact(out / name, name) for name in actual]
    model.require(sum(row["bytes"] for row in rows) <= OUTPUT_LIMIT_BYTES, "output exceeds byte ceiling")
    return rows


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=("governed", "synthetic"), required=True)
    parser.add_argument("--out-dir", type=Path, required=True)
    parser.add_argument("--lease-claim", type=Path)
    args = parser.parse_args()
    governed = args.mode == "governed"
    if governed:
        model.require(args.out_dir == GOVERNED_OUTPUT, "governed output path drift")
        model.require(args.lease_claim == GOVERNED_CLAIM, "governed claim path drift")
        out = ROOT / args.out_dir
        claim_path = ROOT / args.lease_claim
        try:
            activity = require_governed_executor_custody()
        except model.MultiwellError as exc:
            print(f"READINESS-REFUSAL: {exc}", file=sys.stderr)
            return 2
        seeds = SCIENTIFIC_SEEDS
        direct_duration = model.DIRECT_DURATION
        cue_duration = model.CUE_DURATION
        withdrawal_duration = model.WITHDRAW_DURATION
        replicates = 16
        include_controls = True
    else:
        model.require(args.out_dir.is_absolute(), "synthetic output must be absolute")
        model.require(args.lease_claim is None, "synthetic mode cannot issue a lease claim")
        out = args.out_dir
        claim_path = None
        activity = None
        seeds = (SYNTHETIC_SEED,)
        direct_duration = 0.04
        cue_duration = 0.04
        withdrawal_duration = 0.04
        replicates = 2
        include_controls = False

    model.require(not out.exists(), "output directory already exists")
    model.require(sys.version_info[:3] == (3, 12, 11), "exact CPython 3.12.11 is required")
    model.require(np.__version__ == "2.2.6", "exact NumPy 2.2.6 is required")
    prereg = load_json(ROOT / PREREG_RELATIVE, "scientific preregistration")
    model.require(prereg["protocol_evidence_id"] == model.PROTOCOL_ID, "protocol identity drift")
    model.require(
        prereg["execution"]["command_id"] == COMMAND_ID,
        "scientific command identity drift",
    )
    model.require(prereg["execution"]["rk4_dt"] == model.DT, "RK4 step-size drift")
    model.require(
        prereg["execution"]["master_seeds"] == list(SCIENTIFIC_SEEDS),
        "scientific master-seed identity drift",
    )
    model.require(prereg["execution"]["phase_timeout_seconds"] == INTERNAL_TIMEOUT_SECONDS, "timeout drift")
    model.validate_graph()
    structural = model.validate_structural_census()
    force_sign = model.validate_force_sign()
    sources = source_manifest()
    started = time.monotonic()
    deadline = started + INTERNAL_TIMEOUT_SECONDS

    def timed_out(_signum: int, _frame: Any) -> None:
        raise TimeoutError("multiwell experiment exceeded 480-second internal wall")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(INTERNAL_TIMEOUT_SECONDS)
    try:
        out.mkdir(parents=True)
        if governed:
            model.require(claim_path is not None and not claim_path.exists(), "lease claim already exists")
            spec = activity["spec"]
            claim = {
                "credit": False,
                "experiment_id": model.EXPERIMENT_ID,
                "output_directory": GOVERNED_OUTPUT.as_posix(),
                "preregistration_sha256": sha256_file(ROOT / PREREG_RELATIVE),
                "protocol_evidence_id": model.PROTOCOL_ID,
                "schema": "nursery-multiwell-append-recall-v2-execution-claim-v1",
                "work_id": spec["work_id"],
                "work_spec_sha256": spec["object_sha256"],
            }
            write_closed_json(claim_path, claim)
        units = run_units_batched(
            seeds,
            direct_duration=direct_duration,
            cue_duration=cue_duration,
            withdrawal_duration=withdrawal_duration,
            dt=float(prereg["execution"]["rk4_dt"]),
            replicates=replicates,
            deadline=deadline,
            include_controls=include_controls,
        )
        token = classify(units, hard_controls_required=governed)
        aggregate_predicates = {
            key: all(bool(unit["predicates"][key]) for unit in units)
            for key in units[0]["predicates"]
        }
        result = {
            "schema": "nursery-multiwell-append-recall-v2-result-v1",
            "experiment_id": model.EXPERIMENT_ID,
            "governed": governed,
            "status": "scientific_execution_complete" if governed else "synthetic_source_check",
            "scientific_credit": False,
            "terminal_token": token,
            "claim_ceiling": prereg["claim_ceiling"],
            "configuration": {
                "cue_duration": cue_duration,
                "direct_duration": direct_duration,
                "rk4_dt": float(prereg["execution"]["rk4_dt"]),
                "replicates": replicates,
                "seeds": list(seeds),
                "withdrawal_duration": withdrawal_duration,
            },
            "custody": {
                "design_sha256": sha256_file(ROOT / DESIGN_RELATIVE),
                "graph": model.graph_census(),
                "hypothesis_sha256": sha256_file(ROOT / HYPOTHESIS_RELATIVE),
                "preregistration": {
                    "bytes": (ROOT / PREREG_RELATIVE).stat().st_size,
                    "path": PREREG_RELATIVE.as_posix(),
                    "sha256": sha256_file(ROOT / PREREG_RELATIVE),
                },
                "source_manifest": sources,
                "work_id": activity["spec"]["work_id"] if governed else None,
                "work_spec_sha256": activity["spec"]["object_sha256"] if governed else None,
            },
            "source_guards": {
                "force_sign": force_sign,
                "structural_census": structural,
            },
            "summary": {
                "passed": token == "SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL",
                "predicates": aggregate_predicates,
            },
            "units": units,
        }
        model.require(model.all_finite(result), "result contains a nonfinite or unsupported value")
        result_raw = write_closed_json(out / "result.json", result)
        journal_raw = _journal(result, time.monotonic() - started)
        _write_closed(out / "EXPERIMENT_JOURNAL.md", journal_raw)
        if governed:
            covered = [
                _sealed_artifact(out / "EXPERIMENT_JOURNAL.md", "EXPERIMENT_JOURNAL.md"),
                _sealed_artifact(out / "result.json", "result.json"),
            ]
            covered.sort(key=lambda row: row["path"])
            manifest_raw = write_closed_json(
                out / "output-manifest.json",
                {
                    "covered_bytes": sum(row["bytes"] for row in covered),
                    "credit": False,
                    "exclusions": ["output-manifest.json", "COMPLETE.json"],
                    "file_count": len(covered),
                    "files": covered,
                    "result_path": "result.json",
                    "result_sha256": model.sha256_bytes(result_raw),
                    "schema": "nursery-multiwell-append-recall-v2-output-manifest-v1",
                },
            )
            write_closed_json(
                out / "COMPLETE.json",
                {
                    "credit": False,
                    "output_manifest_sha256": model.sha256_bytes(manifest_raw),
                    "result_sha256": model.sha256_bytes(result_raw),
                    "schema": "nursery-multiwell-append-recall-v2-complete-v1",
                    "terminal_token": token,
                },
            )
        _enforce_output(out, complete=governed)
        print(
            json.dumps(
                {
                    "result_bytes": len(result_raw),
                    "result_sha256": model.sha256_bytes(result_raw),
                    "terminal_token": token,
                },
                sort_keys=True,
            )
        )
        return 0
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.MultiwellError, TimeoutError) as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)

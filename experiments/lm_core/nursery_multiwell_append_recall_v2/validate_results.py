#!/usr/bin/env python3
"""Fail-closed validation for the compact multiwell result corpus."""

from __future__ import annotations

import argparse
import json
import math
from pathlib import Path
import stat
import sys
from typing import Any

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_multiwell_append_recall_v2 import model, runner


FORBIDDEN_KEYS = {
    "states",
    "trajectories",
    "matrices",
    "checkpoints",
    "per_step",
    "raw_chains",
    "noise_arrays",
}

CONTROL_KEYS = {
    "additive_pairwise",
    "edge_label_scramble",
    "nested_ep",
    "overwrite",
    "supported_oracle",
    "unwritten",
}
DIRECT_KEYS = {
    "classification_sha256",
    "correct",
    "fidelity",
    "initial_error_median",
    "passed",
    "perturbation_sha256",
    "replicates",
    "terminal_error_median",
    "terminal_to_initial_median_ratio",
}
CUE_CELL_KEYS = {
    "cue",
    "distractor_count",
    "initial_sha256",
    "per_distractor_perturbation_sha256",
    "perturbation_sha256",
    "withdrawal",
}
CUE_KEYS = {
    "classification_sha256",
    "correct",
    "fidelity",
    "output_error_median",
    "paired_no_cue_relative_advantage_median",
    "passed",
}
WITHDRAWAL_KEYS = {
    "classification_sha256",
    "correct",
    "fidelity",
    "fidelity_drop",
    "output_error_median",
    "passed",
}
POOLED_KEYS = {
    "cue_fidelity",
    "cue_passed",
    "direct_fidelity",
    "direct_passed",
    "withdrawal_fidelity",
    "withdrawal_passed",
}
HARD_CONTROL_DIAGNOSTIC_KEYS = {
    "both_failed",
    "evaluated",
    "overwrite_passed",
    "scramble_full_stack_passed",
    "scramble_passed",
}


def _close(left: float, right: float, tolerance: float = 1e-12) -> bool:
    if type(left) not in (int, float) or type(right) not in (int, float):
        return False
    return abs(float(left) - float(right)) <= tolerance


def _exact_keys(value: Any, expected: set[str], label: str) -> dict[str, Any]:
    model.require(isinstance(value, dict) and set(value) == expected, f"{label} key census drift")
    return value


def _hex64(value: Any, label: str) -> str:
    model.require(
        isinstance(value, str)
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value),
        f"{label} digest drift",
    )
    return value


def _bounded_count(value: Any, maximum: int, label: str) -> int:
    model.require(
        type(value) is int and 0 <= value <= maximum,
        f"{label} correct-count range drift",
    )
    return value


def _finite_scalar(value: Any, label: str) -> float:
    model.require(
        type(value) in (int, float) and math.isfinite(float(value)),
        f"{label} scalar drift",
    )
    return float(value)


def _direct_pass(row: Any, *, expected_replicates: int) -> bool:
    direct = _exact_keys(row, DIRECT_KEYS, "direct cell")
    model.require(
        type(direct["replicates"]) is int
        and direct["replicates"] == expected_replicates,
        "direct replicate census drift",
    )
    _hex64(direct["classification_sha256"], "direct classification")
    _hex64(direct["perturbation_sha256"], "direct perturbation")
    correct = _bounded_count(direct["correct"], expected_replicates, "direct")
    initial = _finite_scalar(direct["initial_error_median"], "direct initial error")
    terminal = _finite_scalar(direct["terminal_error_median"], "direct terminal error")
    ratio = _finite_scalar(
        direct["terminal_to_initial_median_ratio"], "direct error ratio"
    )
    model.require(
        all(math.isfinite(value) for value in (initial, terminal, ratio))
        and initial >= 0.0
        and terminal >= 0.0,
        "direct error scalar drift",
    )
    expected = bool(
        correct >= math.ceil(0.9375 * expected_replicates)
        and terminal <= 0.10 * initial
        and terminal <= 0.03
    )
    model.require(
        _close(direct["fidelity"], correct / expected_replicates),
        "direct fidelity arithmetic drift",
    )
    model.require(
        _close(ratio, terminal / max(initial, 1e-15)),
        "direct error-ratio arithmetic drift",
    )
    model.require(type(direct["passed"]) is bool and direct["passed"] is expected, "direct gate boolean drift")
    return expected


def _cue_pass(
    row: Any,
    *,
    expected_distractors: tuple[int, ...],
) -> tuple[bool, bool]:
    cell = _exact_keys(row, CUE_CELL_KEYS, "cue/withdrawal cell")
    count = len(expected_distractors)
    model.require(
        type(cell["distractor_count"]) is int
        and cell["distractor_count"] == count,
        "cue distractor-count drift",
    )
    expected_keys = {str(address) for address in expected_distractors}
    per_distractor = cell["per_distractor_perturbation_sha256"]
    model.require(
        isinstance(per_distractor, dict) and set(per_distractor) == expected_keys,
        "cue distractor-key census drift",
    )
    for address, digest in per_distractor.items():
        _hex64(digest, f"cue distractor {address}")
    _hex64(cell["initial_sha256"], "cue initial state")
    _hex64(cell["perturbation_sha256"], "cue perturbation bank")
    cue = _exact_keys(cell["cue"], CUE_KEYS, "cue endpoint")
    withdrawal = _exact_keys(
        cell["withdrawal"], WITHDRAWAL_KEYS, "withdrawal endpoint"
    )
    _hex64(cue["classification_sha256"], "cue classification")
    _hex64(withdrawal["classification_sha256"], "withdrawal classification")
    cue_correct = _bounded_count(cue["correct"], count, "cue")
    withdrawal_correct = _bounded_count(
        withdrawal["correct"], count, "withdrawal"
    )
    cue_fidelity = cue_correct / count
    withdrawal_fidelity = withdrawal_correct / count
    cue_error = _finite_scalar(cue["output_error_median"], "cue output error")
    advantage = _finite_scalar(
        cue["paired_no_cue_relative_advantage_median"], "cue advantage"
    )
    withdrawal_error = _finite_scalar(
        withdrawal["output_error_median"], "withdrawal output error"
    )
    fidelity_drop = _finite_scalar(
        withdrawal["fidelity_drop"], "withdrawal fidelity drop"
    )
    model.require(
        all(
            math.isfinite(value)
            for value in (cue_error, advantage, withdrawal_error, fidelity_drop)
        )
        and cue_error >= 0.0
        and withdrawal_error >= 0.0,
        "cue/withdrawal scalar drift",
    )
    model.require(
        _close(cue["fidelity"], cue_fidelity),
        "cue fidelity arithmetic drift",
    )
    model.require(
        _close(withdrawal["fidelity"], withdrawal_fidelity),
        "withdrawal fidelity arithmetic drift",
    )
    model.require(
        _close(fidelity_drop, cue_fidelity - withdrawal_fidelity),
        "withdrawal drop arithmetic drift",
    )
    cue_expected = bool(
        cue_fidelity >= 0.75 and cue_error <= 0.25 and advantage >= 0.30
    )
    withdrawal_expected = bool(
        withdrawal_fidelity >= 0.75
        and withdrawal_error <= 0.25
        and fidelity_drop <= 0.05 + 1e-15
    )
    model.require(
        type(cue["passed"]) is bool and cue["passed"] is cue_expected,
        "cue gate boolean drift",
    )
    model.require(
        type(withdrawal["passed"]) is bool
        and withdrawal["passed"] is withdrawal_expected,
        "withdrawal gate boolean drift",
    )
    return cue_expected, withdrawal_expected


def _structural_pass(
    row: Any,
    *,
    carrier: model.Carrier,
    address: int,
) -> tuple[bool, bool]:
    expected = model.structural_metrics(carrier, address)
    model.require(
        isinstance(row, dict)
        and set(row) == set(expected)
        and all(
            type(row[key]) is type(value) and row[key] == value
            for key, value in expected.items()
        ),
        "structural metric recomputation drift",
    )
    stationarity = bool(
        expected["energy_abs"] <= 1e-12
        and expected["gradient_rms"] <= 1e-11
    )
    margin = expected["transverse_min_eigenvalue"] >= model.TRANSVERSE_GATE
    return stationarity, margin


def _structural_record(
    record: Any,
    *,
    carrier: model.Carrier,
    addresses: tuple[int, ...],
) -> tuple[bool, bool]:
    value = _exact_keys(
        record,
        {"cells", "margin_passed", "stationarity_passed"},
        "structural record",
    )
    cells = value["cells"]
    expected_keys = {str(address) for address in addresses}
    model.require(
        isinstance(cells, dict) and set(cells) == expected_keys,
        "structural cell/address census drift",
    )
    rows = [
        _structural_pass(cells[str(address)], carrier=carrier, address=address)
        for address in addresses
    ]
    stationarity = all(row[0] for row in rows)
    margin = all(row[1] for row in rows)
    model.require(
        type(value["stationarity_passed"]) is bool
        and value["stationarity_passed"] is stationarity,
        "stationarity aggregate drift",
    )
    model.require(
        type(value["margin_passed"]) is bool
        and value["margin_passed"] is margin,
        "margin aggregate drift",
    )
    return stationarity, margin


def _pooled_record(
    record: Any,
    *,
    cells: dict[str, Any],
    addresses: tuple[int, ...],
) -> dict[str, Any]:
    pooled = _exact_keys(record, POOLED_KEYS, "pooled dynamic record")
    expected = runner._aggregate_cells(cells, addresses)
    for key, value in expected.items():
        observed = pooled[key]
        if value is None or isinstance(value, bool):
            model.require(observed is value, f"pooled {key} drift")
        else:
            model.require(_close(observed, value), f"pooled {key} drift")
    return expected


def _dynamic_record(
    record: Any,
    *,
    targets: tuple[int, ...],
    scores: tuple[int, ...],
    cue_expected: bool,
    direct_replicates: int,
    seed: int,
) -> dict[str, Any]:
    value = _exact_keys(record, {"cells", "pooled"}, "dynamic record")
    cells = value["cells"]
    expected_keys = {str(address) for address in targets}
    model.require(
        isinstance(cells, dict) and set(cells) == expected_keys,
        "dynamic cell/address census drift",
    )
    for address in targets:
        cell = _exact_keys(
            cells[str(address)], {"cue_withdrawal", "direct"}, "dynamic cell"
        )
        _direct_pass(cell["direct"], expected_replicates=direct_replicates)
        if cue_expected:
            distractors = tuple(row for row in scores if row != address)
            _cue_pass(
                cell["cue_withdrawal"],
                expected_distractors=distractors,
            )
        else:
            model.require(
                cell["cue_withdrawal"] is None,
                "uncued prefix unexpectedly contains cue evidence",
            )
        _validate_cell_rng(
            cell,
            seed=seed,
            address=address,
            distractors=distractors if cue_expected else None,
            direct_replicates=direct_replicates,
        )
    _pooled_record(value["pooled"], cells=cells, addresses=targets)
    return value


def _validate_cell_rng(
    cell: dict[str, Any],
    *,
    seed: int,
    address: int,
    distractors: tuple[int, ...] | None,
    direct_replicates: int,
) -> None:
    expected_direct = model.exact_rms_perturbations(
        seed,
        f"lane=0/target={address}/stream=direct-initial",
        direct_replicates,
        0.20,
    )
    model.require(
        cell["direct"]["perturbation_sha256"]
        == model.digest_float64(expected_direct),
        "direct RNG digest drift",
    )
    if distractors is None:
        return
    expected_rows = [
        model.exact_rms_perturbations(
            seed,
            (
                f"lane=0/target={address}/distractor={distractor}"
                "/stream=cue-initial"
            ),
            1,
            0.10,
        )
        for distractor in distractors
    ]
    expected_perturbations = np.concatenate(expected_rows, axis=0)
    expected_initial = np.stack(
        [
            model.cue_initial_state(address, distractor, perturbation)
            for distractor, perturbation in zip(
                distractors, expected_perturbations, strict=True
            )
        ]
    )
    cue = cell["cue_withdrawal"]
    model.require(
        cue["per_distractor_perturbation_sha256"]
        == {
            str(distractor): model.digest_float64(expected_rows[index])
            for index, distractor in enumerate(distractors)
        }
        and cue["perturbation_sha256"]
        == model.digest_float64(expected_perturbations)
        and cue["initial_sha256"] == model.digest_float64(expected_initial),
        "cue RNG digest drift",
    )


def _mean_cell_fidelity(
    cells: dict[str, Any], addresses: tuple[int, ...], phase: str
) -> float:
    values: list[float] = []
    for address in addresses:
        cell = cells[str(address)]
        if phase == "direct":
            values.append(float(cell["direct"]["fidelity"]))
        else:
            values.append(float(cell["cue_withdrawal"][phase]["fidelity"]))
    return sum(values) / len(values)


def _validate_nested_ep(value: Any) -> None:
    cells = _exact_keys(
        value,
        {str(address) for address in model.STORED_ADDRESSES},
        "nested EP target census",
    )
    for address in model.STORED_ADDRESSES:
        row = _exact_keys(
            cells[str(address)],
            {"32", "128", "512", "initial_stream_sha256", "paired_signed_stream_sha256"},
            "nested EP cell",
        )
        _hex64(row["initial_stream_sha256"], "nested EP initial stream")
        _hex64(row["paired_signed_stream_sha256"], "nested EP paired stream")
        for count in (32, 128, 512):
            estimate = _exact_keys(
                row[str(count)],
                {"cosine_to_512", "cosine_to_supported_coordinate", "digest_sha256", "norm"},
                "nested EP prefix",
            )
            _hex64(estimate["digest_sha256"], "nested EP estimate")
            cosine_512 = _finite_scalar(
                estimate["cosine_to_512"], "nested EP cosine-to-512"
            )
            cosine_oracle = _finite_scalar(
                estimate["cosine_to_supported_coordinate"],
                "nested EP cosine-to-oracle",
            )
            norm = _finite_scalar(estimate["norm"], "nested EP norm")
            model.require(
                all(math.isfinite(item) for item in (cosine_512, cosine_oracle, norm))
                and -1.0 - 1e-12 <= cosine_512 <= 1.0 + 1e-12
                and -1.0 - 1e-12 <= cosine_oracle <= 1.0 + 1e-12
                and norm >= 0.0,
                "nested EP scalar drift",
            )
            if count == 512:
                model.require(cosine_512 == 1.0, "nested EP terminal prefix drift")


def _validate_rng_pairing(
    prefixes: dict[str, Any], controls: dict[str, Any]
) -> None:
    p5_cells = prefixes["5"]["dynamic"]["cells"]
    full_arms = (
        controls["edge_label_scramble"]["dynamic"]["cells"],
        controls["overwrite"]["dynamic"]["cells"],
        controls["additive_pairwise"]["dynamic"]["cells"],
    )
    oracle = controls["supported_oracle"]["cells"]
    for address in model.STORED_ADDRESSES:
        key = str(address)
        direct_digest = p5_cells[key]["direct"]["perturbation_sha256"]
        for prefix in range(address, 6):
            model.require(
                prefixes[str(prefix)]["dynamic"]["cells"][key]["direct"][
                    "perturbation_sha256"
                ]
                == direct_digest,
                "primary direct RNG pairing drift",
            )
        for cells in full_arms:
            model.require(
                cells[key]["direct"]["perturbation_sha256"] == direct_digest,
                "control direct RNG pairing drift",
            )
        model.require(
            oracle[key]["dynamic"]["direct"]["perturbation_sha256"]
            == direct_digest,
            "oracle direct RNG pairing drift",
        )

        p5_cue = p5_cells[key]["cue_withdrawal"]
        expected_map = p5_cue["per_distractor_perturbation_sha256"]
        for cells in full_arms:
            observed = cells[key]["cue_withdrawal"]
            model.require(
                observed["per_distractor_perturbation_sha256"] == expected_map
                and observed["perturbation_sha256"] == p5_cue["perturbation_sha256"]
                and observed["initial_sha256"] == p5_cue["initial_sha256"],
                "control cue RNG pairing drift",
            )
        oracle_cue = oracle[key]["dynamic"]["cue_withdrawal"]
        model.require(
            oracle_cue["per_distractor_perturbation_sha256"] == expected_map
            and oracle_cue["perturbation_sha256"] == p5_cue["perturbation_sha256"]
            and oracle_cue["initial_sha256"] == p5_cue["initial_sha256"],
            "oracle cue RNG pairing drift",
        )
        if address <= 4:
            p4_map = prefixes["4"]["dynamic"]["cells"][key]["cue_withdrawal"][
                "per_distractor_perturbation_sha256"
            ]
            model.require(
                all(expected_map[distractor] == digest for distractor, digest in p4_map.items()),
                "append cue RNG pairing drift",
            )


def recompute_unit(
    unit: Any,
    *,
    governed: bool,
) -> tuple[dict[str, bool], bool]:
    value = _exact_keys(
        unit,
        {
            "append",
            "controls",
            "hard_control_diagnostics",
            "predicates",
            "prefixes",
            "seed",
        },
        "unit",
    )
    model.require(type(value["seed"]) is int, "unit seed type drift")
    direct_replicates = 16 if governed else 2
    prefixes = value["prefixes"]
    model.require(
        isinstance(prefixes, dict) and set(prefixes) == {"1", "2", "3", "4", "5"},
        "prefix census drift",
    )
    all_stationary = True
    all_margin = True
    all_direct = True
    for prefix in range(1, 6):
        record = _exact_keys(
            prefixes[str(prefix)],
            {"dynamic", "memory_receipt", "structural"},
            "prefix record",
        )
        bank = model.MemoryBank.prefix(prefix)
        carrier = model.Carrier("product", bank)
        model.require(
            record["memory_receipt"] == runner._prefix_receipt(prefix),
            "memory receipt drift",
        )
        stationarity, margin = _structural_record(
            record["structural"], carrier=carrier, addresses=bank.addresses
        )
        dynamic = _dynamic_record(
            record["dynamic"],
            targets=bank.addresses,
            scores=bank.addresses,
            cue_expected=prefix in (4, 5),
            direct_replicates=direct_replicates,
            seed=value["seed"],
        )
        all_stationary = all_stationary and stationarity
        all_margin = all_margin and margin
        all_direct = all_direct and bool(dynamic["pooled"]["direct_passed"])

    p4 = prefixes["4"]["dynamic"]["cells"]
    p5 = prefixes["5"]["dynamic"]["cells"]
    old = (1, 2, 3, 4)
    direct_drop = _mean_cell_fidelity(p4, old, "direct") - _mean_cell_fidelity(
        p5, old, "direct"
    )
    cue_drop = _mean_cell_fidelity(p4, old, "cue") - _mean_cell_fidelity(
        p5, old, "cue"
    )
    withdrawal_drop = _mean_cell_fidelity(
        p4, old, "withdrawal"
    ) - _mean_cell_fidelity(p5, old, "withdrawal")
    append = _exact_keys(
        value["append"],
        {
            "old_cue_fidelity_drop",
            "old_direct_fidelity_drop",
            "old_withdrawal_fidelity_drop",
            "paired_direct_bytes_preserved",
            "paired_existing_distractor_bytes_preserved",
            "passed",
            "prefix_bytes_preserved",
        },
        "append receipt",
    )
    model.require(
        _close(append["old_direct_fidelity_drop"], direct_drop),
        "append direct-drop drift",
    )
    model.require(
        _close(append["old_cue_fidelity_drop"], cue_drop),
        "append cue-drop drift",
    )
    model.require(
        _close(append["old_withdrawal_fidelity_drop"], withdrawal_drop),
        "append withdrawal-drop drift",
    )
    direct_paired = all(
        p4[str(address)]["direct"]["perturbation_sha256"]
        == p5[str(address)]["direct"]["perturbation_sha256"]
        for address in old
    )
    cue_paired = all(
        all(
            p5[str(address)]["cue_withdrawal"][
                "per_distractor_perturbation_sha256"
            ].get(distractor)
            == digest
            for distractor, digest in p4[str(address)]["cue_withdrawal"][
                "per_distractor_perturbation_sha256"
            ].items()
        )
        for address in old
    )
    receipt_paired = prefixes["4"]["memory_receipt"]["row_receipts"] == prefixes[
        "5"
    ]["memory_receipt"]["row_receipts"][:4]
    for key, expected in (
        ("paired_direct_bytes_preserved", direct_paired),
        ("paired_existing_distractor_bytes_preserved", cue_paired),
        ("prefix_bytes_preserved", receipt_paired),
    ):
        model.require(type(append[key]) is bool and append[key] is expected, f"append {key} drift")
    new = p5["5"]
    new_cue, new_withdrawal = _cue_pass(
        new["cue_withdrawal"], expected_distractors=(1, 2, 3, 4)
    )
    append_expected = bool(
        receipt_paired
        and direct_paired
        and cue_paired
        and direct_drop <= 0.05 + 1e-15
        and cue_drop <= 0.10 + 1e-15
        and withdrawal_drop <= 0.10 + 1e-15
        and _direct_pass(new["direct"], expected_replicates=direct_replicates)
        and new_cue
        and new_withdrawal
    )
    model.require(
        type(append["passed"]) is bool and append["passed"] is append_expected,
        "append gate boolean drift",
    )

    controls = value["controls"]
    if not governed:
        model.require(controls == {}, "synthetic unit unexpectedly contains governed controls")
        hard_control_diagnostics = {
            "both_failed": None,
            "evaluated": False,
            "overwrite_passed": None,
            "scramble_full_stack_passed": None,
            "scramble_passed": None,
        }
        specificity = True
    else:
        controls = _exact_keys(controls, CONTROL_KEYS, "governed six-control census")
        scenarios = runner.scenario_definitions(include_controls=True)
        final_carrier = model.Carrier("product", model.MemoryBank.prefix(5))

        unwritten = _exact_keys(
            controls["unwritten"], {"dynamic", "passed", "structural"}, "unwritten control"
        )
        unwritten_dynamic = _exact_keys(
            unwritten["dynamic"], {"cue_withdrawal", "direct"}, "unwritten dynamic cell"
        )
        _direct_pass(
            unwritten_dynamic["direct"], expected_replicates=direct_replicates
        )
        _cue_pass(
            unwritten_dynamic["cue_withdrawal"],
            expected_distractors=model.STORED_ADDRESSES,
        )
        _validate_cell_rng(
            unwritten_dynamic,
            seed=value["seed"],
            address=model.UNWRITTEN_ADDRESS,
            distractors=model.STORED_ADDRESSES,
            direct_replicates=direct_replicates,
        )
        _structural_pass(
            unwritten["structural"],
            carrier=final_carrier,
            address=model.UNWRITTEN_ADDRESS,
        )
        unwritten_expected = bool(
            float(
                unwritten_dynamic["cue_withdrawal"]["withdrawal"]["fidelity"]
            )
            <= 0.25
            and float(unwritten["structural"]["gradient_rms"]) > 0.10
        )
        model.require(
            type(unwritten["passed"]) is bool
            and unwritten["passed"] is unwritten_expected,
            "unwritten control drift",
        )

        scramble = _exact_keys(
            controls["edge_label_scramble"],
            {"dynamic", "full_stack_passed", "passed", "structural"},
            "edge-label scramble control",
        )
        scramble_carrier = scenarios["edge-label-scramble"]["carrier"]
        scramble_stationary, scramble_margin = _structural_record(
            scramble["structural"],
            carrier=scramble_carrier,
            addresses=model.STORED_ADDRESSES,
        )
        scramble_dynamic = _dynamic_record(
            scramble["dynamic"],
            targets=model.STORED_ADDRESSES,
            scores=model.STORED_ADDRESSES,
            cue_expected=True,
            direct_replicates=direct_replicates,
            seed=value["seed"],
        )
        scramble_full = bool(
            scramble_stationary
            and scramble_margin
            and scramble_dynamic["pooled"]["direct_passed"]
            and scramble_dynamic["pooled"]["cue_passed"]
            and scramble_dynamic["pooled"]["withdrawal_passed"]
        )
        model.require(
            type(scramble["full_stack_passed"]) is bool
            and scramble["full_stack_passed"] is scramble_full,
            "scramble stack drift",
        )
        model.require(
            type(scramble["passed"]) is bool
            and scramble["passed"] is (not scramble_full),
            "scramble control drift",
        )

        overwrite = _exact_keys(
            controls["overwrite"],
            {"dynamic", "old_pooled_fidelity_max", "passed"},
            "overwrite control",
        )
        overwrite_dynamic = _dynamic_record(
            overwrite["dynamic"],
            targets=model.STORED_ADDRESSES,
            scores=model.STORED_ADDRESSES,
            cue_expected=True,
            direct_replicates=direct_replicates,
            seed=value["seed"],
        )
        overwrite_cells = overwrite_dynamic["cells"]
        old_max = max(
            _mean_cell_fidelity(overwrite_cells, old, "direct"),
            _mean_cell_fidelity(overwrite_cells, old, "cue"),
            _mean_cell_fidelity(overwrite_cells, old, "withdrawal"),
        )
        model.require(
            _close(overwrite["old_pooled_fidelity_max"], old_max),
            "overwrite old-fidelity drift",
        )
        overwrite_new = overwrite_cells["5"]
        overwrite_new_cue, overwrite_new_withdrawal = _cue_pass(
            overwrite_new["cue_withdrawal"],
            expected_distractors=(1, 2, 3, 4),
        )
        overwrite_expected = bool(
            _direct_pass(
                overwrite_new["direct"], expected_replicates=direct_replicates
            )
            and overwrite_new_cue
            and overwrite_new_withdrawal
            and old_max <= 0.25
        )
        model.require(
            type(overwrite["passed"]) is bool
            and overwrite["passed"] is overwrite_expected,
            "overwrite control drift",
        )

        additive = _exact_keys(
            controls["additive_pairwise"],
            {"dynamic", "structural"},
            "additive diagnostic",
        )
        additive_carrier = scenarios["additive-pairwise"]["carrier"]
        _structural_record(
            additive["structural"],
            carrier=additive_carrier,
            addresses=model.STORED_ADDRESSES,
        )
        _dynamic_record(
            additive["dynamic"],
            targets=model.STORED_ADDRESSES,
            scores=model.STORED_ADDRESSES,
            cue_expected=True,
            direct_replicates=direct_replicates,
            seed=value["seed"],
        )

        oracle = _exact_keys(
            controls["supported_oracle"], {"cells"}, "supported oracle diagnostic"
        )
        oracle_cells = _exact_keys(
            oracle["cells"],
            {str(address) for address in model.STORED_ADDRESSES},
            "supported oracle target census",
        )
        for address in model.STORED_ADDRESSES:
            key = str(address)
            oracle_cell = _exact_keys(
                oracle_cells[key], {"dynamic", "structural"}, "supported oracle cell"
            )
            oracle_carrier = scenarios[f"supported-oracle-{address}"]["carrier"]
            _structural_pass(
                oracle_cell["structural"], carrier=oracle_carrier, address=address
            )
            dynamic_cell = _exact_keys(
                oracle_cell["dynamic"], {"cue_withdrawal", "direct"}, "oracle dynamic cell"
            )
            _direct_pass(
                dynamic_cell["direct"], expected_replicates=direct_replicates
            )
            _cue_pass(
                dynamic_cell["cue_withdrawal"],
                expected_distractors=tuple(
                    row for row in model.STORED_ADDRESSES if row != address
                ),
            )
            _validate_cell_rng(
                dynamic_cell,
                seed=value["seed"],
                address=address,
                distractors=tuple(
                    row for row in model.STORED_ADDRESSES if row != address
                ),
                direct_replicates=direct_replicates,
            )

        _validate_nested_ep(controls["nested_ep"])
        _validate_rng_pairing(prefixes, controls)
        hard_control_diagnostics = {
            "both_failed": bool(not overwrite_expected and scramble_full),
            "evaluated": True,
            "overwrite_passed": overwrite_expected,
            "scramble_full_stack_passed": scramble_full,
            "scramble_passed": not scramble_full,
        }
        specificity = unwritten_expected

    reported_hard_controls = _exact_keys(
        value["hard_control_diagnostics"],
        HARD_CONTROL_DIAGNOSTIC_KEYS,
        "hard-control diagnostics",
    )
    if governed:
        model.require(
            all(type(row) is bool for row in reported_hard_controls.values()),
            "hard-control diagnostic type drift",
        )
    else:
        model.require(
            reported_hard_controls["evaluated"] is False
            and all(
                reported_hard_controls[key] is None
                for key in HARD_CONTROL_DIAGNOSTIC_KEYS - {"evaluated"}
            ),
            "synthetic hard-control diagnostic type drift",
        )
    model.require(
        reported_hard_controls == hard_control_diagnostics,
        "hard-control diagnostic projection drift",
    )
    predicates = {
        "append_retention": append_expected,
        "cue_withdrawal": all(
            _cue_pass(
                cell["cue_withdrawal"],
                expected_distractors=tuple(
                    address
                    for address in range(1, int(prefix) + 1)
                    if address != int(cell_address)
                ),
            )[1]
            for prefix in ("4", "5")
            for cell_address, cell in prefixes[prefix]["dynamic"]["cells"].items()
        ),
        "direct_return": all_direct,
        "nonerasure": all_stationary and receipt_paired,
        "source_capture": all(
            _cue_pass(
                cell["cue_withdrawal"],
                expected_distractors=tuple(
                    address
                    for address in range(1, int(prefix) + 1)
                    if address != int(cell_address)
                ),
            )[0]
            for prefix in ("4", "5")
            for cell_address, cell in prefixes[prefix]["dynamic"]["cells"].items()
        ),
        "specificity": specificity,
        "transverse_margin": all_margin,
    }
    reported = _exact_keys(value["predicates"], set(predicates), "unit predicate")
    model.require(
        all(type(item) is bool for item in reported.values())
        and reported == predicates,
        "unit predicate projection drift",
    )
    return predicates, hard_control_diagnostics


def recompute_evidence(
    units: Any,
    *,
    governed: bool,
) -> dict[str, Any]:
    model.require(type(governed) is bool, "governed recomputation contract absent")
    model.require(
        isinstance(units, list) and units,
        "unit evidence absent",
    )
    recomputed = [recompute_unit(unit, governed=governed) for unit in units]
    predicates = {
        key: all(row[0][key] for row in recomputed) for key in recomputed[0][0]
    }
    if governed:
        overwrite_passed = all(bool(row[1]["overwrite_passed"]) for row in recomputed)
        scramble_passed = all(bool(row[1]["scramble_passed"]) for row in recomputed)
        hard_control_diagnostics = {
            "both_failed": not overwrite_passed and not scramble_passed,
            "evaluated": True,
            "overwrite_passed": overwrite_passed,
            "scramble_full_stack_passed": not scramble_passed,
            "scramble_passed": scramble_passed,
        }
    else:
        hard_control_diagnostics = {
            "both_failed": None,
            "evaluated": False,
            "overwrite_passed": None,
            "scramble_full_stack_passed": None,
            "scramble_passed": None,
        }
    projected = [
        {"hard_control_diagnostics": row[1], "predicates": row[0]}
        for row in recomputed
    ]
    return {
        "hard_control_diagnostics": hard_control_diagnostics,
        "predicates": predicates,
        "terminal_token": runner.classify(
            projected, hard_controls_required=governed
        ),
    }
















def _forbidden_key(value: Any) -> str | None:
    if isinstance(value, dict):
        for key, row in value.items():
            if key in FORBIDDEN_KEYS:
                return key
            found = _forbidden_key(row)
            if found is not None:
                return found
    elif isinstance(value, list):
        for row in value:
            found = _forbidden_key(row)
            if found is not None:
                return found
    return None


def _load_stable(path: Path, label: str) -> tuple[dict[str, Any], bytes]:
    info = path.stat(follow_symlinks=False)
    model.require(stat.S_ISREG(info.st_mode), f"{label} is not regular")
    model.require(info.st_nlink == 1, f"{label} is linked")
    model.require(info.st_mode & 0o222 == 0, f"{label} is writable")
    raw = path.read_bytes()
    model.require(len(raw) <= runner.OUTPUT_LIMIT_BYTES, f"{label} exceeds byte ceiling")
    try:
        value = json.loads(raw)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise model.MultiwellError(f"{label} is invalid JSON: {exc}") from exc
    model.require(isinstance(value, dict), f"{label} is not an object")
    model.require(raw == model.stable_json_bytes(value), f"{label} is not stable JSON")
    return value, raw


def validate_result(path: Path, *, governed: bool = True) -> dict[str, Any]:
    model.require(type(governed) is bool, "governed result contract absent")
    result, result_raw = _load_stable(path, "multiwell result")
    model.require(_forbidden_key(result) is None, "result contains a forbidden bulk key")
    model.require(model.all_finite(result), "result contains nonfinite evidence")
    _exact_keys(
        result,
        {
            "claim_ceiling",
            "configuration",
            "custody",
            "experiment_id",
            "governed",
            "schema",
            "scientific_credit",
            "source_guards",
            "status",
            "summary",
            "terminal_token",
            "units",
        },
        "result envelope",
    )
    model.require(result.get("schema") == "nursery-multiwell-append-recall-v2-result-v1", "result schema drift")
    model.require(result.get("experiment_id") == model.EXPERIMENT_ID, "experiment identity drift")
    model.require(result.get("governed") is governed, "governed flag drift")
    expected_status = "scientific_execution_complete" if governed else "synthetic_source_check"
    model.require(result.get("status") == expected_status, "completion status drift")
    model.require(result.get("scientific_credit") is False, "execution claimed scientific credit")
    token = result.get("terminal_token")
    model.require(token in model.TERMINAL_TOKENS, "invalid terminal token")
    units = result.get("units")
    model.require(
        isinstance(units, list)
        and len(units) == (len(runner.SCIENTIFIC_SEEDS) if governed else 1),
        "unit evidence census drift",
    )
    evidence = recompute_evidence(units, governed=governed)
    model.require(token == evidence["terminal_token"], "terminal classifier does not recompute")
    expected_seeds = list(runner.SCIENTIFIC_SEEDS if governed else (runner.SYNTHETIC_SEED,))
    prereg = runner.load_json(ROOT / runner.PREREG_RELATIVE, "scientific preregistration")
    expected_configuration = {
        "cue_duration": model.CUE_DURATION if governed else 0.04,
        "direct_duration": model.DIRECT_DURATION if governed else 0.04,
        "rk4_dt": model.DT,
        "replicates": 16 if governed else 2,
        "seeds": expected_seeds,
        "withdrawal_duration": model.WITHDRAW_DURATION if governed else 0.04,
    }
    model.require(result["configuration"] == expected_configuration, "configuration custody drift")
    model.require([unit["seed"] for unit in units] == expected_seeds, "unit seed order drift")
    aggregate = evidence["predicates"]
    summary = _exact_keys(result["summary"], {"passed", "predicates"}, "result summary")
    model.require(summary["predicates"] == aggregate, "predicate aggregation drift")
    positive = token == "SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL"
    model.require(type(summary["passed"]) is bool and summary["passed"] is positive, "summary/token mismatch")
    model.require(result.get("claim_ceiling") == prereg["claim_ceiling"], "claim ceiling drift")
    custody = _exact_keys(
        result["custody"],
        {
            "design_sha256",
            "graph",
            "hypothesis_sha256",
            "preregistration",
            "source_manifest",
            "work_id",
            "work_spec_sha256",
        },
        "result custody",
    )
    model.require(
        custody["source_manifest"] == runner.source_manifest(),
        "source manifest differs from reviewed bytes",
    )
    model.require(
        custody["design_sha256"]
        == runner.sha256_file(ROOT / runner.DESIGN_RELATIVE),
        "design receipt drift",
    )
    model.require(
        custody["hypothesis_sha256"]
        == runner.sha256_file(ROOT / runner.HYPOTHESIS_RELATIVE),
        "hypothesis receipt drift",
    )
    prereg_path = ROOT / runner.PREREG_RELATIVE
    model.require(
        custody["preregistration"]
        == {
            "bytes": prereg_path.stat().st_size,
            "path": runner.PREREG_RELATIVE.as_posix(),
            "sha256": runner.sha256_file(prereg_path),
        },
        "preregistration receipt drift",
    )
    graph = model.graph_census()
    model.require(custody["graph"] == graph, "graph census drift")
    if not governed:
        model.require(
            custody["work_id"] is None and custody["work_spec_sha256"] is None,
            "synthetic result acquired governed Work custody",
        )
    _exact_keys(
        result["source_guards"],
        {"force_sign", "structural_census"},
        "source guard",
    )
    model.require(
        result["source_guards"]
        == {
            "force_sign": model.validate_force_sign(),
            "structural_census": model.validate_structural_census(),
        },
        "source-guard receipt drift",
    )
    if governed:
        out = path.parent
        actual = sorted(row.name for row in out.iterdir())
        model.require(actual == sorted(runner.OUTPUT_FILES), "governed output census drift")
        manifest, manifest_raw = _load_stable(out / "output-manifest.json", "output manifest")
        completion, _ = _load_stable(out / "COMPLETE.json", "completion seal")
        covered = [
            runner._sealed_artifact(out / "EXPERIMENT_JOURNAL.md", "EXPERIMENT_JOURNAL.md"),
            runner._sealed_artifact(out / "result.json", "result.json"),
        ]
        covered.sort(key=lambda row: row["path"])
        expected_manifest = {
            "covered_bytes": sum(row["bytes"] for row in covered),
            "credit": False,
            "exclusions": ["output-manifest.json", "COMPLETE.json"],
            "file_count": 2,
            "files": covered,
            "result_path": "result.json",
            "result_sha256": model.sha256_bytes(result_raw),
            "schema": "nursery-multiwell-append-recall-v2-output-manifest-v1",
        }
        model.require(manifest == expected_manifest, "output manifest drift")
        model.require(
            completion
            == {
                "credit": False,
                "output_manifest_sha256": model.sha256_bytes(manifest_raw),
                "result_sha256": model.sha256_bytes(result_raw),
                "schema": "nursery-multiwell-append-recall-v2-complete-v1",
                "terminal_token": token,
            },
            "completion hash chain drift",
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--result", type=Path, required=True)
    parser.add_argument("--synthetic", action="store_true")
    args = parser.parse_args()
    path = args.result
    if not args.synthetic:
        expected = ROOT / runner.GOVERNED_OUTPUT / "result.json"
        model.require(path.resolve() == expected.resolve(), "result is outside governed output")
    result = validate_result(path, governed=not args.synthetic)
    print(
        f"MULTIWELL_APPEND_RECALL_V2_RESULT_PASS: {result['terminal_token']} "
        f"{runner.sha256_file(path)}"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except model.MultiwellError as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)

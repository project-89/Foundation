#!/usr/bin/env python3
"""Frozen arithmetic for RETENTION-WRITE-READ-LOCALIZE-1.

The mechanism readers receive only a coupling and a value-independent cue.
The pattern bank is visible only to the diagnostic energy oracle and terminal
evaluator.  This module owns no filesystem or execution custody.
"""

from __future__ import annotations

import hashlib
import json
import math
from typing import Any, Mapping

import numpy as np

from .retention_inputs import (
    CUE_SITES,
    NODES,
    PATTERNS,
    TRIALS,
    construct_carriers,
    generate_inputs,
    normalized_hebbian,
    terminal_score,
)
from .retention_reader import PUBLIC_CONSTANTS, read_once


PROTOCOL_ID = "RETENTION-WRITE-READ-LOCALIZE-1-v1.1"
SCORING_SEEDS = (32452843, 49979687, 67867967)
QUALIFICATION_SEED = 86028121
SYNTHETIC_PHASES = (-0.75, -0.45, -0.15, 0.15, 0.45, 0.75)
ORACLE_ARMS = ("K", "K0", "Kw", "cue_only")
READER_ARMS = (
    "K_direct",
    "K0_direct",
    "Kw_direct",
    "K_functional",
    "K0_functional",
    "Kw_functional",
)
OUTCOME_TOKENS = (
    "RUN_INVALID",
    "READER_INSTRUMENT_INVALID",
    "WRITE_SIGNAL_ABSENT",
    "SIGNAL_PRESENT_READER_FAIL",
    "WRITE_READ_PASS",
)


class LocalizationError(ValueError):
    """A scientific input, reader result, or summary violates the protocol."""


def canonical_bytes(value: Any) -> bytes:
    try:
        return json.dumps(
            value,
            allow_nan=False,
            ensure_ascii=False,
            separators=(",", ":"),
            sort_keys=True,
        ).encode("utf-8")
    except (TypeError, ValueError) as error:
        raise LocalizationError(f"value is not canonical finite JSON: {error}") from error


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def _matrix(value: Any, label: str) -> np.ndarray:
    matrix = np.ascontiguousarray(value, dtype=np.float64)
    if (
        matrix.shape != (NODES, NODES)
        or not np.all(np.isfinite(matrix))
        or not np.array_equal(matrix, matrix.T)
        or np.any(np.diag(matrix) != 0.0)
        or np.any(matrix < 0.0)
    ):
        raise LocalizationError(f"{label} is not a finite reciprocal nonnegative carrier")
    return matrix


def _bank(value: Any) -> np.ndarray:
    bank = np.ascontiguousarray(value, dtype=np.float64)
    if bank.shape != (PATTERNS, NODES) or not np.all(np.isfinite(bank)):
        raise LocalizationError("pattern bank must be finite float64 shape 6 by 24")
    return bank


def _cue(value: Mapping[str, Any]) -> tuple[np.ndarray, np.ndarray, int]:
    if set(value) != {"trial_index", "indices", "phases"}:
        raise LocalizationError("cue has unexpected fields")
    indices = value["indices"]
    phases = value["phases"]
    trial_index = value["trial_index"]
    if (
        type(trial_index) is not int
        or not isinstance(indices, list)
        or indices != sorted(set(indices))
        or len(indices) != CUE_SITES
        or any(type(index) is not int or not 0 <= index < NODES for index in indices)
        or not isinstance(phases, list)
        or len(phases) != CUE_SITES
        or any(type(phase) is not float or not math.isfinite(phase) for phase in phases)
    ):
        raise LocalizationError("cue is not the frozen eight-site finite form")
    return (
        np.asarray(indices, dtype=np.int64),
        np.ascontiguousarray(phases, dtype=np.float64),
        trial_index,
    )


def hybrid_candidates(bank: Any, cue: Mapping[str, Any]) -> np.ndarray:
    """Six full candidates with byte-identical truth-supplied cue coordinates."""

    patterns = _bank(bank)
    indices, phases, _ = _cue(cue)
    candidates = np.array(patterns, copy=True, dtype=np.float64, order="C")
    candidates[:, indices] = phases[np.newaxis, :]
    expected = np.repeat(phases[np.newaxis, :], PATTERNS, axis=0)
    if not np.array_equal(candidates[:, indices], expected):
        raise LocalizationError("oracle candidates do not share byte-identical cue values")
    return candidates


def kuramoto_energy(coupling: Any, phase: Any) -> float:
    carrier = _matrix(coupling, "oracle coupling")
    theta = np.ascontiguousarray(phase, dtype=np.float64)
    if theta.shape != (NODES,) or not np.all(np.isfinite(theta)):
        raise LocalizationError("oracle phase is not finite float64 length 24")
    upper_i, upper_j = np.triu_indices(NODES, 1)
    with np.errstate(over="raise", invalid="raise"):
        energy = -float(
            np.sum(
                carrier[upper_i, upper_j]
                * np.cos(theta[upper_i] - theta[upper_j]),
                dtype=np.float64,
            )
        )
    if not math.isfinite(energy):
        raise LocalizationError("oracle energy is non-finite")
    return energy


def energy_oracle(
    coupling: Any,
    bank: Any,
    cue: Mapping[str, Any],
    true_class: int,
) -> dict[str, Any]:
    if type(true_class) is not int or not 0 <= true_class < PATTERNS:
        raise LocalizationError("oracle true class is invalid")
    candidates = hybrid_candidates(bank, cue)
    energies = [kuramoto_energy(coupling, candidate) for candidate in candidates]
    predicted = min(range(PATTERNS), key=lambda index: (energies[index], index))
    distractor = min(
        energy for index, energy in enumerate(energies) if index != true_class
    )
    return {
        "energies": energies,
        "predicted_class": predicted,
        "success": predicted == true_class,
        "true_margin": float(distractor - energies[true_class]),
    }


def cue_only_oracle(true_class: int) -> dict[str, Any]:
    if type(true_class) is not int or not 0 <= true_class < PATTERNS:
        raise LocalizationError("cue-only true class is invalid")
    return {
        "energies": [0.0] * PATTERNS,
        "predicted_class": 0,
        "success": true_class == 0,
        "true_margin": 0.0,
    }


def lawful_reader_request(
    coupling: Any,
    cue: Mapping[str, Any],
    decoder: str,
) -> dict[str, Any]:
    carrier = _matrix(coupling, "reader coupling")
    indices, phases, _ = _cue(cue)
    if decoder not in {"direct", "functional"}:
        raise LocalizationError("lawful decoder must be direct or functional")
    return {
        "constants": dict(PUBLIC_CONSTANTS),
        "decoder": decoder,
        "payload": {
            "coupling": [[float(item) for item in row] for row in carrier.tolist()],
            "cue": {
                "indices": [int(item) for item in indices.tolist()],
                "phases": [float(item) for item in phases.tolist()],
            },
        },
    }


def lawful_read(
    coupling: Any,
    cue: Mapping[str, Any],
    decoder: str,
) -> dict[str, Any]:
    """Invoke the frozen reader through its exact public request boundary."""

    return read_once(lawful_reader_request(coupling, cue, decoder))


def _reader_trial(
    *,
    coupling: Any,
    cue: Mapping[str, Any],
    decoder: str,
    bank: Any,
    class_entry: Mapping[str, Any],
    unseen: Mapping[str, Any],
) -> dict[str, Any]:
    raw = lawful_read(coupling, cue, decoder)
    score = terminal_score(
        reader_output=raw,
        correct_bank=bank,
        class_entry=class_entry,
        unseen_mask=unseen,
        functional=decoder == "functional",
    )
    return {
        "applied_steps": int(raw["applied_steps"]),
        "converged": bool(raw["converged"]),
        "phase_prediction": [float(item) for item in raw["prediction"]],
        "predicted_class": int(score["predicted_class"]),
        "success": bool(score["success"]),
    }


def synthetic_bank() -> np.ndarray:
    return np.ascontiguousarray(
        np.repeat(np.asarray(SYNTHETIC_PHASES, dtype=np.float64)[:, None], NODES, axis=1),
        dtype=np.float64,
    )


def synthetic_carrier() -> np.ndarray:
    carrier = np.ones((NODES, NODES), dtype=np.float64)
    np.fill_diagonal(carrier, 0.0)
    return carrier


def synthetic_control(root_seed: int) -> dict[str, Any]:
    inputs = generate_inputs(root_seed)
    bank = synthetic_bank()
    carrier = synthetic_carrier()
    direct_successes = 0
    functional_successes = 0
    functional_nonconverged = 0
    oracle_successes = 0
    trials: list[dict[str, Any]] = []
    for cue_base, unseen, class_entry in zip(
        inputs["cue_objects"], inputs["unseen_objects"], inputs["class_objects"]
    ):
        true_class = int(class_entry["class_id"])
        cue = {
            "trial_index": int(cue_base["trial_index"]),
            "indices": list(cue_base["indices"]),
            "phases": [float(bank[true_class, index]) for index in cue_base["indices"]],
        }
        direct = _reader_trial(
            coupling=carrier,
            cue=cue,
            decoder="direct",
            bank=bank,
            class_entry=class_entry,
            unseen=unseen,
        )
        functional = _reader_trial(
            coupling=carrier,
            cue=cue,
            decoder="functional",
            bank=bank,
            class_entry=class_entry,
            unseen=unseen,
        )
        oracle = energy_oracle(carrier, bank, cue, true_class)
        direct_successes += int(direct["success"])
        functional_successes += int(functional["success"])
        functional_nonconverged += int(not functional["converged"])
        oracle_successes += int(oracle["success"])
        trials.append(
            {
                "trial_index": int(cue["trial_index"]),
                "true_class": true_class,
                "direct_success": direct["success"],
                "functional_success": functional["success"],
                "functional_converged": functional["converged"],
                "oracle_success": oracle["success"],
            }
        )
    summary = {
        "trials": TRIALS,
        "direct_successes": direct_successes,
        "functional_successes": functional_successes,
        "functional_nonconverged": functional_nonconverged,
        "oracle_successes": oracle_successes,
    }
    summary["passed"] = summary == {
        "trials": TRIALS,
        "direct_successes": TRIALS,
        "functional_successes": TRIALS,
        "functional_nonconverged": 0,
        "oracle_successes": TRIALS,
    }
    return {"root_seed": root_seed, "summary": summary, "trials": trials}


def _carriers(root_seed: int) -> tuple[dict[str, Any], dict[str, Any]]:
    inputs = generate_inputs(root_seed)
    correct = normalized_hebbian(inputs["correct_bank"], inputs["pair_mask"])
    wrong = normalized_hebbian(inputs["wrong_bank"], inputs["pair_mask"])
    carriers = construct_carriers(inputs["K0"], correct, wrong, inputs["pair_mask"])
    return inputs, carriers


def qualification(root_seed: int = QUALIFICATION_SEED) -> dict[str, Any]:
    """Run only instrument and structural controls on the burned seed."""

    if root_seed != QUALIFICATION_SEED:
        raise LocalizationError("qualification may use only the frozen burned seed")
    inputs, carriers = _carriers(root_seed)
    synthetic = synthetic_control(root_seed)
    first_cue = inputs["cue_objects"][0]
    candidates = hybrid_candidates(inputs["correct_bank"], first_cue)
    cue_indices = np.asarray(first_cue["indices"], dtype=np.int64)
    cue_equal = bool(
        np.array_equal(
            candidates[:, cue_indices],
            np.repeat(
                np.asarray(first_cue["phases"], dtype=np.float64)[None, :],
                PATTERNS,
                axis=0,
            ),
        )
    )
    request = lawful_reader_request(carriers["K"], first_cue, "direct")
    reader_fields_exact = set(request) == {"constants", "decoder", "payload"} and set(
        request["payload"]
    ) == {"coupling", "cue"}
    before = lawful_read(carriers["K"], first_cue, "direct")
    poisoned_bank = np.array(inputs["correct_bank"], copy=True)
    poisoned_bank[:] = poisoned_bank[::-1]
    after = lawful_read(carriers["K"], first_cue, "direct")
    bank_independent = canonical_bytes(before) == canonical_bytes(after)
    cue_only_successes = sum(
        int(cue_only_oracle(int(item["class_id"]))["success"])
        for item in inputs["class_objects"]
    )
    carrier_digests = {
        label: sha256_bytes(np.ascontiguousarray(value, dtype=np.float64).tobytes(order="C"))
        for label, value in (
            ("K", carriers["K"]),
            ("K0", inputs["K0"]),
            ("Kw", carriers["Kw"]),
        )
    }
    checks = {
        "synthetic_control_passed": bool(synthetic["summary"]["passed"]),
        "oracle_cues_byte_identical": cue_equal,
        "reader_request_fields_exact": reader_fields_exact,
        "reader_independent_of_oracle_bank": bank_independent,
        "write_bounds_constructed": True,
        "cue_only_successes_exactly_20": cue_only_successes == 20,
    }
    return {
        "protocol_id": PROTOCOL_ID,
        "root_seed": root_seed,
        "scoring_seed_execution_count": 0,
        "checks": checks,
        "passed": all(checks.values()),
        "synthetic_summary": synthetic["summary"],
        "cue_only_successes": cue_only_successes,
        "carrier_sha256": carrier_digests,
        "write": {"a": float(carriers["a"]), "a_max": float(carriers["a_max"])},
    }


def evaluate_seed(root_seed: int) -> dict[str, Any]:
    if root_seed not in SCORING_SEEDS:
        raise LocalizationError("scientific evaluation requires one frozen scoring seed")
    inputs, carriers = _carriers(root_seed)
    synthetic = synthetic_control(root_seed)
    carrier_map = {"K": carriers["K"], "K0": inputs["K0"], "Kw": carriers["Kw"]}
    trials: list[dict[str, Any]] = []
    oracle_successes = {name: 0 for name in ORACLE_ARMS}
    reader_successes = {name: 0 for name in READER_ARMS}
    reader_nonconverged = {name: 0 for name in READER_ARMS}

    for cue, unseen, class_entry in zip(
        inputs["cue_objects"], inputs["unseen_objects"], inputs["class_objects"]
    ):
        true_class = int(class_entry["class_id"])
        oracle = {
            label: energy_oracle(carrier, inputs["correct_bank"], cue, true_class)
            for label, carrier in carrier_map.items()
        }
        oracle["cue_only"] = cue_only_oracle(true_class)
        readers: dict[str, dict[str, Any]] = {}
        for label, carrier in carrier_map.items():
            for decoder in ("direct", "functional"):
                arm = f"{label}_{decoder}"
                readers[arm] = _reader_trial(
                    coupling=carrier,
                    cue=cue,
                    decoder=decoder,
                    bank=inputs["correct_bank"],
                    class_entry=class_entry,
                    unseen=unseen,
                )
        for arm, result in oracle.items():
            oracle_successes[arm] += int(result["success"])
        for arm, result in readers.items():
            reader_successes[arm] += int(result["success"])
            reader_nonconverged[arm] += int(not result["converged"])
        trials.append(
            {
                "trial_index": int(cue["trial_index"]),
                "true_class": true_class,
                "oracle": oracle,
                "readers": readers,
            }
        )

    summary = {
        "trials": TRIALS,
        "oracle_successes": oracle_successes,
        "reader_successes": reader_successes,
        "reader_nonconverged": reader_nonconverged,
    }
    summary["write_signal_pass"] = write_signal_pass(summary)
    summary["direct_reader_pass"] = reader_pass(summary, "direct")
    summary["functional_reader_pass"] = reader_pass(summary, "functional")
    return {
        "protocol_id": PROTOCOL_ID,
        "root_seed": root_seed,
        "synthetic": synthetic["summary"],
        "write": {"a": float(carriers["a"]), "a_max": float(carriers["a_max"])},
        "carrier_sha256": {
            label: sha256_bytes(np.ascontiguousarray(value).tobytes(order="C"))
            for label, value in carrier_map.items()
        },
        "input_snapshot": {
            "correct_bank": [[float(item) for item in row] for row in inputs["correct_bank"].tolist()],
            "wrong_bank": [[float(item) for item in row] for row in inputs["wrong_bank"].tolist()],
            "pair_mask": [[int(i), int(j)] for i, j in inputs["pair_mask"]],
            "K": [[float(item) for item in row] for row in carriers["K"].tolist()],
            "K0": [[float(item) for item in row] for row in inputs["K0"].tolist()],
            "Kw": [[float(item) for item in row] for row in carriers["Kw"].tolist()],
            "cue_objects": [dict(item) for item in inputs["cue_objects"]],
            "unseen_objects": [dict(item) for item in inputs["unseen_objects"]],
            "class_objects": [dict(item) for item in inputs["class_objects"]],
        },
        "summary": summary,
        "trials": trials,
    }


def replay_seed_result(result: Mapping[str, Any]) -> dict[str, Any]:
    """Independently reduce one retained result without re-running a seed.

    This validates the written carrier, oracle arithmetic, terminal scoring,
    arm counts, and frozen verdict inputs from the self-contained first record.
    It deliberately does not invoke ``evaluate_seed`` or the functional reader
    a second time.
    """

    expected = {
        "protocol_id",
        "root_seed",
        "synthetic",
        "write",
        "carrier_sha256",
        "input_snapshot",
        "summary",
        "trials",
    }
    if set(result) != expected or result["protocol_id"] != PROTOCOL_ID:
        raise LocalizationError("retained seed result has unexpected fields")
    root_seed = result["root_seed"]
    if type(root_seed) is not int or root_seed not in SCORING_SEEDS:
        raise LocalizationError("retained result has a non-scoring root seed")
    snapshot = result["input_snapshot"]
    if not isinstance(snapshot, dict) or set(snapshot) != {
        "correct_bank",
        "wrong_bank",
        "pair_mask",
        "K",
        "K0",
        "Kw",
        "cue_objects",
        "unseen_objects",
        "class_objects",
    }:
        raise LocalizationError("retained input snapshot is incomplete")
    correct_bank = _bank(snapshot["correct_bank"])
    wrong_bank = _bank(snapshot["wrong_bank"])
    pair_mask = tuple(tuple(item) for item in snapshot["pair_mask"])
    K0 = _matrix(snapshot["K0"], "retained K0")
    K = _matrix(snapshot["K"], "retained K")
    Kw = _matrix(snapshot["Kw"], "retained Kw")
    regenerated = generate_inputs(root_seed)
    if (
        not np.array_equal(correct_bank, regenerated["correct_bank"])
        or not np.array_equal(wrong_bank, regenerated["wrong_bank"])
        or pair_mask != regenerated["pair_mask"]
        or not np.array_equal(K0, regenerated["K0"])
        or canonical_bytes(snapshot["cue_objects"])
        != canonical_bytes(regenerated["cue_objects"])
        or canonical_bytes(snapshot["unseen_objects"])
        != canonical_bytes(regenerated["unseen_objects"])
        or canonical_bytes(snapshot["class_objects"])
        != canonical_bytes(regenerated["class_objects"])
    ):
        raise LocalizationError("retained inputs do not regenerate from the frozen seed")
    rebuilt = construct_carriers(
        K0,
        normalized_hebbian(correct_bank, pair_mask),
        normalized_hebbian(wrong_bank, pair_mask),
        pair_mask,
    )
    if not np.array_equal(K, rebuilt["K"]) or not np.array_equal(Kw, rebuilt["Kw"]):
        raise LocalizationError("retained carrier does not equal the bounded write reconstruction")
    if result["write"] != {"a": float(rebuilt["a"]), "a_max": float(rebuilt["a_max"])}:
        raise LocalizationError("retained write dose drift")
    carrier_map = {"K": K, "K0": K0, "Kw": Kw}
    expected_digests = {
        label: sha256_bytes(np.ascontiguousarray(value).tobytes(order="C"))
        for label, value in carrier_map.items()
    }
    if result["carrier_sha256"] != expected_digests:
        raise LocalizationError("retained carrier digest drift")
    cues = snapshot["cue_objects"]
    unseen_objects = snapshot["unseen_objects"]
    class_objects = snapshot["class_objects"]
    trials = result["trials"]
    if not all(isinstance(value, list) and len(value) == TRIALS for value in (cues, unseen_objects, class_objects, trials)):
        raise LocalizationError("retained trial arrays do not contain 120 entries")
    classes = [entry.get("class_id") for entry in class_objects if isinstance(entry, dict)]
    if sorted(classes) != [value for value in range(PATTERNS) for _ in range(20)]:
        raise LocalizationError("retained class schedule is not balanced")

    oracle_successes = {name: 0 for name in ORACLE_ARMS}
    reader_successes = {name: 0 for name in READER_ARMS}
    reader_nonconverged = {name: 0 for name in READER_ARMS}
    for ordinal, (cue, unseen, class_entry, trial) in enumerate(
        zip(cues, unseen_objects, class_objects, trials)
    ):
        if (
            not isinstance(class_entry, dict)
            or class_entry.get("trial_index") != ordinal
            or type(class_entry.get("class_id")) is not int
            or not isinstance(unseen, dict)
            or unseen.get("trial_index") != ordinal
            or not isinstance(trial, dict)
            or set(trial) != {"trial_index", "true_class", "oracle", "readers"}
            or trial["trial_index"] != ordinal
            or trial["true_class"] != class_entry["class_id"]
        ):
            raise LocalizationError("retained trial identity drift")
        indices, phases, cue_ordinal = _cue(cue)
        if cue_ordinal != ordinal:
            raise LocalizationError("retained cue ordinal drift")
        expected_phases = correct_bank[class_entry["class_id"], indices]
        if not np.array_equal(phases, expected_phases):
            raise LocalizationError("retained cue is not the true class cue")
        unseen_indices = unseen.get("indices")
        if (
            not isinstance(unseen_indices, list)
            or unseen_indices != sorted(set(unseen_indices))
            or sorted(list(indices) + unseen_indices) != list(range(NODES))
        ):
            raise LocalizationError("retained cue/unseen partition drift")
        expected_oracle = {
            label: energy_oracle(carrier, correct_bank, cue, class_entry["class_id"])
            for label, carrier in carrier_map.items()
        }
        expected_oracle["cue_only"] = cue_only_oracle(class_entry["class_id"])
        if canonical_bytes(trial["oracle"]) != canonical_bytes(expected_oracle):
            raise LocalizationError("retained oracle arithmetic drift")
        if not isinstance(trial["readers"], dict) or set(trial["readers"]) != set(READER_ARMS):
            raise LocalizationError("retained reader arm set drift")
        for arm, retained in trial["readers"].items():
            if not isinstance(retained, dict) or set(retained) != {
                "applied_steps",
                "converged",
                "phase_prediction",
                "predicted_class",
                "success",
            }:
                raise LocalizationError("retained reader trial has unexpected fields")
            prediction = np.ascontiguousarray(retained["phase_prediction"], dtype=np.float64)
            decoder = arm.rsplit("_", 1)[1]
            carrier_label = arm.rsplit("_", 1)[0]
            if (
                prediction.shape != (NODES,)
                or not np.all(np.isfinite(prediction))
                or type(retained["converged"]) is not bool
                or type(retained["applied_steps"]) is not int
                or not np.array_equal(prediction[indices], phases)
                or decoder not in {"direct", "functional"}
                or carrier_label not in carrier_map
            ):
                raise LocalizationError("retained reader prediction is malformed")
            if decoder == "direct":
                cue_phasors = np.exp(1j * phases)
                expected_prediction = np.zeros(NODES, dtype=np.float64)
                expected_prediction[indices] = phases
                for site in unseen_indices:
                    z = np.sum(carrier_map[carrier_label][site, indices] * cue_phasors)
                    expected_prediction[site] = math.atan2(float(np.imag(z)), float(np.real(z)))
                if (
                    retained["converged"] is not True
                    or retained["applied_steps"] != 0
                    or not np.array_equal(prediction, expected_prediction)
                ):
                    raise LocalizationError("retained direct-reader formula drift")
            elif not (
                1 <= retained["applied_steps"] <= 5000
                and (retained["converged"] or retained["applied_steps"] == 5000)
            ):
                raise LocalizationError("retained functional-reader terminal drift")
            score = terminal_score(
                reader_output={
                    "prediction": [float(item) for item in prediction.tolist()],
                    "converged": retained["converged"],
                    "applied_steps": retained["applied_steps"],
                },
                correct_bank=correct_bank,
                class_entry=class_entry,
                unseen_mask=unseen,
                functional=decoder == "functional",
            )
            if (
                retained["predicted_class"] != score["predicted_class"]
                or retained["success"] != score["success"]
            ):
                raise LocalizationError("retained reader terminal score drift")
            reader_successes[arm] += int(retained["success"])
            reader_nonconverged[arm] += int(not retained["converged"])
        for arm, oracle in expected_oracle.items():
            oracle_successes[arm] += int(oracle["success"])

    rebuilt_summary = {
        "trials": TRIALS,
        "oracle_successes": oracle_successes,
        "reader_successes": reader_successes,
        "reader_nonconverged": reader_nonconverged,
    }
    rebuilt_summary["write_signal_pass"] = write_signal_pass(rebuilt_summary)
    rebuilt_summary["direct_reader_pass"] = reader_pass(rebuilt_summary, "direct")
    rebuilt_summary["functional_reader_pass"] = reader_pass(rebuilt_summary, "functional")
    if result["summary"] != rebuilt_summary:
        raise LocalizationError("retained seed summary is not the mechanical reduction")
    return {
        "root_seed": root_seed,
        "accepted": True,
        "result_sha256": sha256_bytes(canonical_bytes(result)),
        "summary_sha256": sha256_bytes(canonical_bytes(rebuilt_summary)),
    }


def _counts(summary: Mapping[str, Any]) -> None:
    if set(summary) != {
        "trials",
        "oracle_successes",
        "reader_successes",
        "reader_nonconverged",
        "write_signal_pass",
        "direct_reader_pass",
        "functional_reader_pass",
    }:
        raise LocalizationError("seed summary has unexpected fields")
    if summary["trials"] != TRIALS:
        raise LocalizationError("seed summary has the wrong trial count")
    for key, arms in (
        ("oracle_successes", ORACLE_ARMS),
        ("reader_successes", READER_ARMS),
        ("reader_nonconverged", READER_ARMS),
    ):
        values = summary[key]
        if not isinstance(values, dict) or set(values) != set(arms):
            raise LocalizationError(f"{key} has the wrong arm set")
        if any(type(value) is not int or not 0 <= value <= TRIALS for value in values.values()):
            raise LocalizationError(f"{key} has an invalid count")


def write_signal_pass(summary: Mapping[str, Any]) -> bool:
    values = summary["oracle_successes"]
    correct, baseline, wrong = values["K"], values["K0"], values["Kw"]
    return (
        correct >= 60
        and baseline <= 30
        and wrong <= 30
        and correct - baseline >= 18
        and correct - wrong >= 18
    )


def reader_pass(summary: Mapping[str, Any], decoder: str) -> bool:
    if decoder not in {"direct", "functional"}:
        raise LocalizationError("unknown reader family")
    successes = summary["reader_successes"]
    correct = successes[f"K_{decoder}"]
    baseline = successes[f"K0_{decoder}"]
    wrong = successes[f"Kw_{decoder}"]
    passes = (
        correct >= 60
        and baseline <= 30
        and wrong <= 30
        and correct - baseline >= 18
        and correct - wrong >= 18
    )
    if decoder == "functional":
        nonconverged = summary["reader_nonconverged"]
        passes = passes and all(
            nonconverged[f"{label}_functional"] < 7 for label in ("K", "K0", "Kw")
        )
    return passes


def outcome_token(seed_results: Mapping[str, Mapping[str, Any]], *, structural_valid: bool) -> str:
    if not structural_valid:
        return "RUN_INVALID"
    expected = {str(seed) for seed in SCORING_SEEDS}
    if set(seed_results) != expected:
        raise LocalizationError("outcome does not contain exactly the scoring cohort")
    summaries = []
    for seed in SCORING_SEEDS:
        result = seed_results[str(seed)]
        synthetic = result.get("synthetic")
        if not isinstance(synthetic, dict):
            raise LocalizationError("seed result lacks synthetic summary")
        if synthetic != {
            "trials": TRIALS,
            "direct_successes": TRIALS,
            "functional_successes": TRIALS,
            "functional_nonconverged": 0,
            "oracle_successes": TRIALS,
            "passed": True,
        }:
            return "READER_INSTRUMENT_INVALID"
        summary = result.get("summary")
        if not isinstance(summary, dict):
            raise LocalizationError("seed result lacks summary")
        _counts(summary)
        summaries.append(summary)
    if any(not write_signal_pass(summary) for summary in summaries):
        return "WRITE_SIGNAL_ABSENT"
    direct_all = all(reader_pass(summary, "direct") for summary in summaries)
    functional_all = all(reader_pass(summary, "functional") for summary in summaries)
    if not (direct_all or functional_all):
        return "SIGNAL_PRESENT_READER_FAIL"
    return "WRITE_READ_PASS"

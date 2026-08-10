"""Frozen pure inputs and arithmetic for RETENTION v1.4--v1.6.

This module owns no state, subprocess, file, or result lifecycle.  It contains
only the preregistered keyed draws, reciprocal write construction, terminal
WORLD evaluator, and total outcome precedence.  The causal coordinator records
these values; the separate replay independently recomputes them.
"""

from __future__ import annotations

import math
from typing import Any, Mapping

import numpy as np

from rig import KeyedRNGFactory
from .u1_body import validate_runtime_coupling
from .u1_causal_seam import derive_instance


INPUTS_ID = "lm-core-retention-inputs-v1.6"
RNG_ALGORITHM_ID = "lm-core-sha256-seedsequence-pcg64dxsm-v2"
ARM = "retention_static_k_v1_4_common"
EPISODE = 0
REPLICATE = 0
SAMPLE = 0
NODES = 24
PATTERNS = 6
TRIALS = 120
CUE_SITES = 8
MASK_PAIRS = 55
DELAY_STEPS = 200
TOUCH_TOLERANCE = 1e-12
MAX_WRITE_FRACTION = 0.25
MAX_ENTRY_WRITE = 0.10

ARMS = (
    "correct_functional",
    "correct_direct",
    "no_write_functional",
    "theta_snapshot",
    "wrong_content_functional",
)
FUNCTIONAL_ARMS = (
    "correct_functional",
    "no_write_functional",
    "wrong_content_functional",
)
OUTCOME_TOKENS = (
    "RUN_INVALID",
    "READ_NOT_CARRIER_NATIVE",
    "READ_NOT_CONTENT_SPECIFIC",
    "INCONCLUSIVE_NONCONVERGENCE",
    "DECODER_SPLIT_INCONCLUSIVE",
    "K_DOES_NOT_RETAIN",
    "K_RETAINS_STATIC",
)


class RetentionInputError(ValueError):
    """A frozen input, write, score, or summary is invalid."""


def _stream(
    factory: KeyedRNGFactory,
    *,
    organ: str,
    component: str,
    operation: str,
) -> tuple[dict[str, Any], np.random.Generator]:
    descriptor, generator = factory.stream(
        organ,
        ARM,
        EPISODE,
        REPLICATE,
        component=component,
        operation=operation,
        sample=SAMPLE,
    )
    if descriptor["key"]["algorithm_id"] != RNG_ALGORITHM_ID:
        raise RetentionInputError("keyed RNG algorithm identity drift")
    return descriptor, generator


def generate_inputs(root_seed: int) -> dict[str, Any]:
    """Execute the exact seven streams and frozen draw order once."""

    factory = KeyedRNGFactory(root_seed)
    instance = derive_instance(
        rng_factory=factory,
        organ="BODY",
        arm=ARM,
        episode=EPISODE,
        replicate=REPLICATE,
        component="C0",
        nodes=NODES,
    )

    correct_descriptor, correct_rng = _stream(
        factory,
        organ="WORLD",
        component="C2",
        operation="retention_v1_4_correct_pattern_bank",
    )
    wrong_descriptor, wrong_rng = _stream(
        factory,
        organ="WORLD",
        component="C2",
        operation="retention_v1_4_wrong_pattern_bank",
    )
    mask_descriptor, mask_rng = _stream(
        factory,
        organ="RETENTION",
        component="C2",
        operation="retention_v1_4_write_mask_55",
    )
    cue_descriptor, cue_rng = _stream(
        factory,
        organ="WORLD",
        component="C4",
        operation="retention_v1_4_cue_masks_120",
    )
    schedule_descriptor, schedule_rng = _stream(
        factory,
        organ="WORLD",
        component="C4",
        operation="retention_v1_4_class_schedule_120",
    )

    # The order of these calls is contract text, not an implementation detail.
    correct_bank = np.ascontiguousarray(
        correct_rng.uniform(-np.pi, np.pi, size=(PATTERNS, NODES)),
        dtype=np.float64,
    )
    wrong_bank = np.ascontiguousarray(
        wrong_rng.uniform(-np.pi, np.pi, size=(PATTERNS, NODES)),
        dtype=np.float64,
    )
    pair_universe = tuple(
        (i, j) for i in range(NODES) for j in range(i + 1, NODES)
    )
    if len(pair_universe) != 276:
        raise RetentionInputError("unordered pair universe does not contain 276 pairs")
    mask_indices = np.ascontiguousarray(
        mask_rng.choice(276, size=MASK_PAIRS, replace=False, shuffle=True),
        dtype=np.int64,
    )
    pair_mask = tuple(sorted(pair_universe[int(index)] for index in mask_indices))
    cue_indices = tuple(
        tuple(
            int(index)
            for index in np.sort(
                np.ascontiguousarray(
                    cue_rng.choice(
                        NODES, size=CUE_SITES, replace=False, shuffle=True
                    ),
                    dtype=np.int64,
                )
            )
        )
        for _ in range(TRIALS)
    )
    schedule = np.ascontiguousarray(
        schedule_rng.permutation(
            np.repeat(np.arange(PATTERNS, dtype=np.int64), 20)
        ),
        dtype=np.int64,
    )

    coupling = np.ascontiguousarray(instance["runtime_coupling"], dtype=np.float64)
    phase = np.ascontiguousarray(instance["initial_phase"], dtype=np.float64)
    validate_runtime_coupling(coupling, NODES)
    if phase.shape != (NODES,) or not np.all(np.isfinite(phase)):
        raise RetentionInputError("initial BODY phase is not finite float64 length 24")
    if (
        correct_bank.shape != (PATTERNS, NODES)
        or wrong_bank.shape != (PATTERNS, NODES)
        or schedule.shape != (TRIALS,)
        or sorted(int(value) for value in schedule)
        != [value for value in range(PATTERNS) for _ in range(20)]
        or len(set(pair_mask)) != MASK_PAIRS
        or any(len(set(cue)) != CUE_SITES for cue in cue_indices)
    ):
        raise RetentionInputError("frozen input dimensions or balance failed")

    cue_objects = []
    unseen_objects = []
    class_objects = []
    for trial_index, (indices, class_id_raw) in enumerate(zip(cue_indices, schedule)):
        class_id = int(class_id_raw)
        unseen = tuple(index for index in range(NODES) if index not in indices)
        cue_objects.append(
            {
                "trial_index": trial_index,
                "indices": list(indices),
                "phases": [float(correct_bank[class_id, index]) for index in indices],
            }
        )
        unseen_objects.append(
            {"trial_index": trial_index, "indices": list(unseen)}
        )
        class_objects.append(
            {"trial_index": trial_index, "class_id": class_id}
        )

    descriptors = {
        "coupling": instance["coupling_descriptor"],
        "initial_phase": instance["phase_descriptor"],
        "correct_bank": correct_descriptor,
        "wrong_bank": wrong_descriptor,
        "pair_mask": mask_descriptor,
        "cue_masks": cue_descriptor,
        "class_schedule": schedule_descriptor,
    }
    stream_ids = [value["stream_id"] for value in descriptors.values()]
    if len(stream_ids) != 7 or len(set(stream_ids)) != 7:
        raise RetentionInputError("the seven keyed streams are not distinct")
    return {
        "root_seed": root_seed,
        "descriptors": descriptors,
        "K0": coupling,
        "initial_phase": phase,
        "correct_bank": correct_bank,
        "wrong_bank": wrong_bank,
        "pair_mask": pair_mask,
        "cue_objects": tuple(cue_objects),
        "unseen_objects": tuple(unseen_objects),
        "class_objects": tuple(class_objects),
    }


def normalized_hebbian(bank: Any, pair_mask: Any) -> np.ndarray:
    patterns = np.ascontiguousarray(bank, dtype=np.float64)
    pairs = tuple(tuple(item) for item in pair_mask)
    if patterns.shape != (PATTERNS, NODES) or not np.all(np.isfinite(patterns)):
        raise RetentionInputError("pattern bank must be finite float64 shape 6 by 24")
    if (
        len(pairs) != MASK_PAIRS
        or pairs != tuple(sorted(set(pairs)))
        or any(len(pair) != 2 or not 0 <= pair[0] < pair[1] < NODES for pair in pairs)
    ):
        raise RetentionInputError("pair mask is not the frozen sorted 55-pair form")
    raw = np.zeros((NODES, NODES), dtype=np.float64)
    with np.errstate(over="raise", invalid="raise"):
        for i, j in pairs:
            value = float(
                np.sum(np.cos(patterns[:, i] - patterns[:, j]), dtype=np.float64)
                / PATTERNS
            )
            raw[i, j] = value
            raw[j, i] = value
        norm = float(np.linalg.norm(raw, ord="fro"))
    if not math.isfinite(norm) or norm == 0.0:
        raise RetentionInputError("raw Hebbian matrix has zero or non-finite norm")
    result = np.ascontiguousarray(raw / norm, dtype=np.float64)
    if not np.all(np.isfinite(result)):
        raise RetentionInputError("normalized proposal is non-finite")
    return result


def _proposal(value: Any, label: str) -> np.ndarray:
    proposal = np.ascontiguousarray(value, dtype=np.float64)
    if (
        proposal.shape != (NODES, NODES)
        or not np.all(np.isfinite(proposal))
        or not np.array_equal(proposal, proposal.T)
        or np.any(np.diag(proposal) != 0.0)
    ):
        raise RetentionInputError(f"{label} proposal has invalid matrix geometry")
    return proposal


def _capacity(base: np.ndarray, proposal: np.ndarray) -> float:
    with np.errstate(over="raise", divide="raise", invalid="raise"):
        norm_cap = MAX_WRITE_FRACTION * float(np.linalg.norm(base, ord="fro"))
        max_abs = float(np.max(np.abs(proposal)))
        entry_cap = MAX_ENTRY_WRITE / max_abs
        negative = proposal < 0.0
        nonnegative_cap = (
            float(np.min(base[negative] / (-proposal[negative])))
            if np.any(negative)
            else math.inf
        )
    result = min(norm_cap, entry_cap, nonnegative_cap)
    if not math.isfinite(result) or result <= 0.0:
        raise RetentionInputError("proposal has no finite positive admissible dose")
    return result


def construct_carriers(K0: Any, U: Any, Uw: Any, pair_mask: Any) -> dict[str, Any]:
    base = validate_runtime_coupling(K0, NODES)
    correct = _proposal(U, "correct")
    wrong = _proposal(Uw, "wrong")
    expected_pairs = set(tuple(item) for item in pair_mask)
    a_max = min(_capacity(base, correct), _capacity(base, wrong))
    a = float(np.nextafter(np.float64(a_max), np.float64(0.0)))
    if not math.isfinite(a) or a <= 0.0:
        raise RetentionInputError("common write dose is not finite and positive")
    K = np.ascontiguousarray(base + a * correct, dtype=np.float64)
    Kw = np.ascontiguousarray(base + a * wrong, dtype=np.float64)
    for label, carrier, proposal in (("K", K, correct), ("Kw", Kw, wrong)):
        validate_runtime_coupling(carrier, NODES)
        delta = np.ascontiguousarray(carrier - base, dtype=np.float64)
        touched = {
            (i, j)
            for i in range(NODES)
            for j in range(i + 1, NODES)
            if abs(float(delta[i, j])) > TOUCH_TOLERANCE
        }
        if touched != expected_pairs:
            raise RetentionInputError(f"{label} does not touch exactly the frozen pair mask")
        if not np.array_equal(delta, delta.T) or np.any(np.diag(delta) != 0.0):
            raise RetentionInputError(f"{label} write is not reciprocal with zero diagonal")
        if float(np.linalg.norm(delta, ord="fro")) > MAX_WRITE_FRACTION * float(
            np.linalg.norm(base, ord="fro")
        ):
            raise RetentionInputError(f"{label} exceeds the Frobenius write budget")
        if float(np.max(np.abs(delta))) > MAX_ENTRY_WRITE:
            raise RetentionInputError(f"{label} exceeds the entrywise write budget")
    return {"a_max": a_max, "a": a, "K": K, "Kw": Kw}


def terminal_score(
    *,
    reader_output: Mapping[str, Any],
    correct_bank: Any,
    class_entry: Mapping[str, Any],
    unseen_mask: Mapping[str, Any],
    functional: bool,
) -> dict[str, Any]:
    if set(reader_output) != {"prediction", "converged", "applied_steps"}:
        raise RetentionInputError("reader output has unexpected fields")
    prediction = np.ascontiguousarray(reader_output["prediction"], dtype=np.float64)
    bank = np.ascontiguousarray(correct_bank, dtype=np.float64)
    indices = unseen_mask.get("indices")
    trial_index = unseen_mask.get("trial_index")
    if (
        prediction.shape != (NODES,)
        or bank.shape != (PATTERNS, NODES)
        or not np.all(np.isfinite(prediction))
        or not np.all(np.isfinite(bank))
        or not isinstance(indices, list)
        or len(indices) != NODES - CUE_SITES
        or indices != sorted(set(indices))
        or class_entry.get("trial_index") != trial_index
        or type(class_entry.get("class_id")) is not int
        or not 0 <= class_entry["class_id"] < PATTERNS
        or type(reader_output["converged"]) is not bool
        or type(reader_output["applied_steps"]) is not int
    ):
        raise RetentionInputError("terminal evaluator input is malformed")
    sims = np.mean(
        np.cos(prediction[np.asarray(indices)] - bank[:, np.asarray(indices)]),
        axis=1,
        dtype=np.float64,
    )
    predicted_class = int(np.argmax(sims))
    converged = bool(reader_output["converged"])
    success = predicted_class == class_entry["class_id"] and (
        converged or not functional
    )
    return {
        "trial_index": trial_index,
        "true_class": class_entry["class_id"],
        "predicted_class": predicted_class,
        "success": bool(success),
        "reader_converged": converged,
    }


def outcome_token(
    seed_summaries: Mapping[str, Mapping[str, Mapping[str, int]]],
    *,
    structural_valid: bool,
) -> str:
    """Apply the preregistered first-match precedence to seed-level counts."""

    if not structural_valid:
        return "RUN_INVALID"
    if not seed_summaries:
        raise RetentionInputError("outcome requires at least one seed summary")
    for summary in seed_summaries.values():
        if set(summary) != set(ARMS):
            raise RetentionInputError("seed summary does not contain all five arms")
        for arm, values in summary.items():
            if set(values) != {"successes", "nonconverged", "trials"}:
                raise RetentionInputError(f"{arm} summary has unexpected fields")
            if values["trials"] != TRIALS or not all(
                type(values[key]) is int and 0 <= values[key] <= TRIALS
                for key in ("successes", "nonconverged")
            ):
                raise RetentionInputError(f"{arm} summary count is invalid")
    summaries = tuple(seed_summaries.values())
    if any(
        summary["no_write_functional"]["successes"] > 30
        or summary["theta_snapshot"]["successes"] > 30
        for summary in summaries
    ):
        return "READ_NOT_CARRIER_NATIVE"
    if any(
        summary["wrong_content_functional"]["successes"] > 30
        for summary in summaries
    ):
        return "READ_NOT_CONTENT_SPECIFIC"
    if any(
        summary[arm]["nonconverged"] >= 7
        for summary in summaries
        for arm in FUNCTIONAL_ARMS
    ):
        return "INCONCLUSIVE_NONCONVERGENCE"
    if any(
        abs(
            summary["correct_functional"]["successes"]
            - summary["correct_direct"]["successes"]
        )
        > 18
        for summary in summaries
    ):
        return "DECODER_SPLIT_INCONCLUSIVE"
    if any(
        summary["correct_functional"]["successes"] < 60
        for summary in summaries
    ):
        return "K_DOES_NOT_RETAIN"
    return "K_RETAINS_STATIC"

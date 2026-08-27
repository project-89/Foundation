"""Frozen seedless P2/P4 cue-association causal-localization mechanics."""

from __future__ import annotations

from dataclasses import dataclass
import math
from statistics import median
import time
from typing import Any, Mapping, Sequence

import numpy as np

from experiments.lm_core.nursery_cue_association_frontier_v1_1 import model as cue


DIAGNOSTIC_ID = "NURSERY_CUE_ASSOCIATION_P2_P4_LOCALIZATION_V1"
SCHEMA = "nursery-cue-association-p2-p4-localization-v1-diagnostic-v1"
PREFIXES = (2, 4)
FIELD_NAMES = ("A0", "CRM", "CRM_XP", "CNLMS", "BLS")
CONDITIONS = ("correct", "mismatched", "neutral")
PAIR_ORDER = tuple(
    (prefix, target, distractor)
    for prefix in PREFIXES
    for target in range(1, prefix + 1)
    for distractor in range(1, prefix + 1)
    if distractor != target
)
PULSE_DURATION = 20.0
RELEASE_DURATION = 20.0
ENDPOINT_ERROR_MAX = 0.25
FIDELITY_MIN = 0.75
FIDELITY_DROP_MAX = 0.05
COMPARATOR_ADVANTAGE_MIN = 0.30
SPECIFICITY_TARGET_FIDELITY_MAX = 0.25
MAP_CROSSTALK_MAX = 0.25
MAP_GAIN_MIN = 0.75
ALGEBRA_TOLERANCE = 1e-12
EXPECTED_CELL_COUNT = 210
EXPECTED_ENDPOINT_RECEIPT_COUNT = 420

EXPECTED_CRM_DIGESTS = {
    2: "0750fd2b94f75f6881fb029385e6e229bbe52acfed374a255e34b93ad6841aea",
    4: "1eee2adc0fe4aa6c95dfeaaef2c2daddcec3b4cf21456cc0f0170df9cb9aab6c",
}
EXPECTED_TRANSIENT_DIGESTS = {
    2: (
        "4f09e3cbeafda3d2bf5efc9e4ebe8b1cc237e34d4ae910c7413a8ac7f55d5d68",
        "ad8670f28bffd4c2b80d45ad91ff93f07d4127477593bf5a9fc319623f5472c1",
        "8daa729e0904bceb68660de0bfb5c8ed3408f78ef558699738a278024354c9bc",
        "2a595a2d51d2bdd2f89634fa3e56d074c52a0d19edfc087911755d295761d5ee",
        "19bf307d0c14cc854782b1de6b14244cf0a79a102179aaf052491580eca4ab68",
        "2ce904033374b2a37cd3bf7b1f01b5f9988cd6ca60d4fc7b7df0717c6ff1fae4",
        "71849f0f9a35b016207ea4b463a73611207eb5d02ca75cfd48aadf31c49af111",
        "c9132712b64f7ed98b8c98276152f8808db21f55ac230a18ba57c2e70d3f1e54",
    ),
    4: (
        "29283dd12ae1280f4927f86db9cc3fb655da5b56cad0765575b88c02e284dd9c",
        "21abda128bfe25e46d36cc2a878e22e93c7f84980c28a242f5ed5f45daa25880",
        "e33f99edd944094b0b8662ffaa8bad998748d4a78f62c3f42147b8ca058fd540",
        "71b7f9c7e146313d23450594a08242c06d65bb835a50f5fbecb3e05e61495f9f",
        "e96ea54408b22ba4140491858d281a94ca0cce7b61dbdf0eb1e18f606c65745d",
        "52ee6b7cae53527e164c7904aed61824761a5ded84f7cf12eeea4e7bb0eb4f13",
        "696d6ebfda2e37e33debd7a0777c4bc396758f32696bfae1c3ba3bd32dc11eb1",
        "bf58e59e70ff727e6d0466cd83ce5f73386edf55ac6d44213b3266fa68c45f52",
        "2219353558350d8ed3bb0e2a663e9da4f465a691005d8f9c1a862c2584da52eb",
        "f29595a22e133e340b17c4c01138cebdca4bff4b4ede270a8bf4c97b5575c4a0",
        "5832110e2a025c558012024f6c10fe1e36450c214481eee9495888fa827c01ea",
        "98c866035bbad1d0d085c83626e59f5f411e34cd1042beb8ae269516df3b5c63",
        "2247a90aef68767551f2548b3d0866364a735c4d49fd27aac0aff6111374bd9e",
        "0e63de12aa414fd1458d6a123a1a629d1b9f76afb8cfdeac7b15a4fdadecc7fe",
        "b4a021117e52d962da2d3805a58c34cc8ffa06273ab6d62b4f355705bc39ea52",
        "39cc02b97fe05d7417556c5ac750c29fb35e9470a74db1c62375c3f5e0f820d9",
    ),
}

TERMINAL_TOKENS = (
    "INVALID_MECHANISM_DIAGNOSTIC",
    "CARRIER_ONLY_BIAS_OR_TRANSPORT",
    "BOUNDED_ORACLE_FIELD_NO_TRANSPORT",
    "COMPLETION_LABELS_INSUFFICIENTLY_DISCRIMINATIVE",
    "COMPLETED_CUE_NONORTHOGONAL_CROSSTALK",
    "SOURCE_LOCAL_NLMS_UPDATE_FAILED",
    "POSITIVE_ONLY_NLMS_NEUTRAL_LEAKAGE",
    "CRM_RUNNING_MEAN_DILUTION_LOCALIZED",
    "CRM_SUFFICIENT_ON_DETERMINISTIC_P2_P4",
    "CRM_FAILURE_CNLMS_REPAIR_SUPPORTED",
    "NLMS_REPAIR_NOT_SUFFICIENT",
)


class LocalizationError(RuntimeError):
    """A frozen localization invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise LocalizationError(message)


def phasors(state: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    theta = np.asarray(state, dtype=np.float64)
    require(theta.shape == (cue.N,), "phasor state shape drift")
    require(bool(np.isfinite(theta).all()), "nonfinite phasor state")
    return (
        np.exp(1j * theta[: cue.N_SOURCE]),
        np.exp(1j * theta[cue.N_SOURCE :]),
    )


def observation(state: np.ndarray) -> np.ndarray:
    source, output = phasors(state)
    result = np.outer(output, np.conj(source))
    require(
        np.max(np.abs(result - cue.local_correlation(state))) <= ALGEBRA_TOLERANCE,
        "literal observation differs from activated local correlation",
    )
    return result


def association_norm(association: np.ndarray) -> float:
    matrix = np.asarray(association, dtype=np.complex128)
    require(matrix.shape == (cue.N_OUTPUT, cue.N_SOURCE), "association shape drift")
    require(bool(np.isfinite(matrix).all()), "nonfinite association")
    return float(np.linalg.norm(matrix))


def source_error(state: np.ndarray, target: int) -> float:
    theta = np.asarray(state, dtype=np.float64)[: cue.N_SOURCE]
    desired = cue.harmonic_state(target)[: cue.N_SOURCE]
    residual = cue.v2.gauge_center(cue.wrap(theta - desired))
    return float(np.sqrt(np.mean(residual**2)))


def source_receipt(state: np.ndarray, prefix: int, requested: int) -> dict[str, Any]:
    addresses = tuple(range(1, prefix + 1))
    distances = [source_error(state, address) for address in addresses]
    order = sorted(range(prefix), key=lambda index: (distances[index], addresses[index]))
    margin = None if prefix == 1 else float(distances[order[1]] - distances[order[0]])
    unique = margin is None or margin > ALGEBRA_TOLERANCE
    closest = addresses[order[0]]
    requested_error = distances[addresses.index(requested)]
    return {
        "closest_address": closest,
        "distance_by_address": distances,
        "margin_to_second": margin,
        "requested": requested,
        "requested_correct": bool(unique and closest == requested),
        "requested_error": requested_error,
        "unique": unique,
    }


def endpoint_receipt(state: np.ndarray, prefix: int, requested: int) -> dict[str, Any]:
    receipt = dict(cue.endpoint_receipt(state, prefix, requested))
    receipt["requested_endpoint_pass"] = bool(
        receipt["output_unique"]
        and receipt["output_closest_address"] == requested
        and receipt["output_requested_error"] <= ENDPOINT_ERROR_MAX
    )
    return receipt


def selected_pass(receipt: Mapping[str, Any], selected: int) -> bool:
    addresses = tuple(int(value) for value in receipt["addresses"])
    error = float(receipt["output_distance_by_address"][addresses.index(selected)])
    return bool(
        receipt["output_unique"]
        and int(receipt["output_closest_address"]) == selected
        and error <= ENDPOINT_ERROR_MAX
    )


def selected_error(receipt: Mapping[str, Any], selected: int) -> float:
    addresses = tuple(int(value) for value in receipt["addresses"])
    return float(receipt["output_distance_by_address"][addresses.index(selected)])


def update_nlms(
    association: np.ndarray, state: np.ndarray
) -> tuple[np.ndarray, float]:
    """Literal completion-gated normalized residual update, mu=1."""

    source, output = phasors(state)
    matrix = np.asarray(association, dtype=np.complex128)
    prediction = matrix @ source / float(cue.N_SOURCE)
    denominator = float(np.vdot(source, source).real)
    require(abs(denominator - cue.N_SOURCE) <= ALGEBRA_TOLERANCE, "phasor norm drift")
    result = matrix + (
        cue.N_SOURCE
        * np.outer(output - prediction, np.conj(source))
        / denominator
    )
    residual = float(
        np.linalg.norm(result @ source / cue.N_SOURCE - output)
        / math.sqrt(cue.N_OUTPUT)
    )
    require(residual <= ALGEBRA_TOLERANCE, "NLMS lost current-sample interpolation")
    return result, residual


def ideal_bls(prefix: int) -> tuple[np.ndarray, dict[str, Any]]:
    """Bounded min-norm LS map for the commanded orthogonal harmonic pairs."""

    require(prefix in PREFIXES, "BLS prefix drift")
    matrix = cue.zero_association()
    errors: dict[str, float] = {}
    for target in range(1, prefix + 1):
        source, output = phasors(cue.harmonic_state(target))
        matrix += np.outer(output, np.conj(source))
    for target in range(1, prefix + 1):
        source, output = phasors(cue.harmonic_state(target))
        errors[str(target)] = float(
            np.max(np.abs(matrix @ source / cue.N_SOURCE - output))
        )
    neutral = np.ones(cue.N_SOURCE, dtype=np.complex128)
    neutral_error = float(np.max(np.abs(matrix @ neutral / cue.N_SOURCE)))
    expected_norm = float(cue.N_SOURCE * math.sqrt(prefix))
    actual_norm = association_norm(matrix)
    passed = bool(
        max(errors.values()) <= ALGEBRA_TOLERANCE
        and neutral_error <= ALGEBRA_TOLERANCE
        and abs(actual_norm - expected_norm) <= ALGEBRA_TOLERANCE
    )
    return matrix, {
        "derivation": "7*U*pinv(S)=sum_t(u_t*s_t^H) for S^H*S=7I",
        "expected_frobenius_norm": expected_norm,
        "frobenius_norm": actual_norm,
        "max_abs_error_by_target": errors,
        "neutral_max_abs_response": neutral_error,
        "passed": passed,
    }


def _carrier_envelope(carrier: cue.Carrier) -> tuple[np.ndarray, np.ndarray, bool]:
    row, active, additive = cue.padded_carrier(carrier)
    return row, active, bool(additive)


@dataclass(frozen=True)
class ReplayData:
    completed: tuple[np.ndarray, ...]
    crm: np.ndarray
    nlms: np.ndarray
    prefix: int
    records: tuple[dict[str, Any], ...]
    replay_matches: bool


def replay_training(prefix: int, *, deadline: float) -> ReplayData:
    """Replay activated CRM feedback while training CNLMS on identical labels."""

    require(prefix in PREFIXES, "training prefix drift")
    carrier = cue.shared_carrier(prefix)
    before = carrier.bank.digest()
    row, active, additive = _carrier_envelope(carrier)
    crm = cue.zero_association()
    nlms = cue.zero_association()
    completed_states: list[np.ndarray] = []
    records: list[dict[str, Any]] = []
    presentation = 0
    for clamp_strength in cue.TRAIN_TARGET_CLAMP_SCHEDULE:
        for target in range(1, prefix + 1):
            require(time.monotonic() < deadline, "training replay exceeded deadline")
            presentation += 1
            distractor = target % prefix + 1
            target_state = cue.harmonic_state(target)
            initial = cue.cue_initial_state(
                target, distractor, np.zeros(cue.N, dtype=np.float64)
            )
            transient = cue.evolve_association_rk4_batched(
                initial[None, :],
                row[None, ...],
                active[None, ...],
                np.asarray([additive], dtype=bool),
                crm[None, ...],
                duration=cue.TRAIN_STAGE_DURATION,
                cue_targets=target_state[None, :],
                cue_strengths=np.asarray([cue.CUE_STRENGTH], dtype=np.float64),
                source_masks=np.ones((1, cue.N_SOURCE), dtype=np.float64),
                association_strengths=np.asarray(
                    [cue.ASSOCIATION_DRIVE_STRENGTH], dtype=np.float64
                ),
                output_targets=target_state[None, :],
                output_clamp_strengths=np.asarray([clamp_strength], dtype=np.float64),
                deadline=deadline,
            )[0]
            completed, label = cue.completion_gated_observation(
                transient, carrier, deadline=deadline
            )
            require(
                np.max(np.abs(label - observation(completed))) <= ALGEBRA_TOLERANCE,
                "completion label drift",
            )
            crm += (label - crm) / float(presentation)
            nlms, interpolation = update_nlms(nlms, completed)
            transient_digest = cue.digest_float64(transient)
            records.append(
                {
                    "clamp_strength": float(clamp_strength),
                    "completed_endpoint": endpoint_receipt(completed, prefix, target),
                    "completed_endpoint_sha256": cue.digest_float64(completed),
                    "completed_source": source_receipt(completed, prefix, target),
                    "crm_association_sha256_after": cue.association_digest(crm),
                    "distractor": distractor,
                    "nlms_association_sha256_after": cue.association_digest(nlms),
                    "nlms_interpolation_residual": interpolation,
                    "presentation": presentation,
                    "target": target,
                    "transient_endpoint_sha256": transient_digest,
                }
            )
            completed_states.append(completed)
    actual_transient = tuple(row_["transient_endpoint_sha256"] for row_ in records)
    replay_matches = bool(
        actual_transient == EXPECTED_TRANSIENT_DIGESTS[prefix]
        and cue.association_digest(crm) == EXPECTED_CRM_DIGESTS[prefix]
    )
    require(before == carrier.bank.digest(), "training replay mutated carrier")
    return ReplayData(
        completed=tuple(completed_states),
        crm=crm,
        nlms=nlms,
        prefix=prefix,
        records=tuple(records),
        replay_matches=replay_matches,
    )


def training_metrics(replay: ReplayData) -> dict[str, Any]:
    prefix = replay.prefix
    output_pass = [
        bool(row["completed_endpoint"]["requested_endpoint_pass"])
        for row in replay.records
    ]
    source_pass = [
        bool(row["completed_source"]["requested_correct"])
        and float(row["completed_source"]["requested_error"]) <= ENDPOINT_ERROR_MAX
        for row in replay.records
    ]
    output_errors = [
        float(row["completed_endpoint"]["output_requested_error"])
        for row in replay.records
    ]
    source_errors = [
        float(row["completed_source"]["requested_error"])
        for row in replay.records
    ]
    representatives: list[np.ndarray] = []
    representative_valid = True
    for target in range(1, prefix + 1):
        phasor_rows = [
            phasors(state)[0]
            for state, record in zip(replay.completed, replay.records, strict=True)
            if int(record["target"]) == target
        ]
        circular = np.mean(np.stack(phasor_rows), axis=0)
        if float(np.min(np.abs(circular))) <= ALGEBRA_TOLERANCE:
            representative_valid = False
            circular = np.ones(cue.N_SOURCE, dtype=np.complex128)
        representatives.append(circular / np.abs(circular))
    matrix = np.stack(representatives, axis=1)
    gram = np.conj(matrix).T @ matrix / cue.N_SOURCE
    singular_values = np.linalg.svd(matrix / math.sqrt(cue.N_SOURCE), compute_uv=False)
    rank = int(np.count_nonzero(singular_values > ALGEBRA_TOLERANCE))
    off_diagonal = gram - np.diag(np.diag(gram))
    coherence = float(np.max(np.abs(off_diagonal)))
    output_fidelity = sum(output_pass) / len(output_pass)
    source_fidelity = sum(source_pass) / len(source_pass)
    output_labels_pass = bool(
        output_fidelity >= FIDELITY_MIN
        and median(output_errors) <= ENDPOINT_ERROR_MAX
    )
    source_discriminative_pass = bool(
        representative_valid
        and source_fidelity >= FIDELITY_MIN
        and median(source_errors) <= ENDPOINT_ERROR_MAX
        and rank == prefix
    )
    completion_labels_pass = bool(output_labels_pass and source_discriminative_pass)
    cue_geometry_pass = bool(coherence <= MAP_CROSSTALK_MAX)
    final_residual: dict[str, float] = {}
    for name, association in (("CRM", replay.crm), ("CNLMS", replay.nlms)):
        values = []
        for state in replay.completed:
            source, output = phasors(state)
            values.append(
                float(
                    np.linalg.norm(association @ source / cue.N_SOURCE - output)
                    / math.sqrt(cue.N_OUTPUT)
                )
            )
        final_residual[name] = float(median(values))
    return {
        "completion_labels_pass": completion_labels_pass,
        "completed_output_error_median": float(median(output_errors)),
        "completed_output_fidelity": output_fidelity,
        "completed_source_error_median": float(median(source_errors)),
        "completed_source_fidelity": source_fidelity,
        "cue_geometry_pass": cue_geometry_pass,
        "final_training_residual_median": final_residual,
        "gram_abs": [[float(abs(value)) for value in row] for row in gram],
        "gram_rank": rank,
        "max_off_diagonal_coherence": coherence,
        "output_labels_pass": output_labels_pass,
        "representative_valid": representative_valid,
        "singular_values": [float(value) for value in singular_values],
        "source_discriminative_pass": source_discriminative_pass,
    }


def field_metrics(prefix: int, association: np.ndarray, bls_norm: float) -> dict[str, Any]:
    target_rows: list[dict[str, Any]] = []
    for target in range(1, prefix + 1):
        source, desired = phasors(cue.harmonic_state(target))
        response = association @ source / cue.N_SOURCE
        alpha = complex(np.vdot(desired, response) / cue.N_OUTPUT)
        cross = []
        for other in range(1, prefix + 1):
            if other == target:
                continue
            _other_source, other_output = phasors(cue.harmonic_state(other))
            cross.append(abs(complex(np.vdot(other_output, response) / cue.N_OUTPUT)))
        leakage = max(cross, default=0.0) / max(abs(alpha), 1e-15)
        response_error = float(
            np.linalg.norm(response - desired) / math.sqrt(cue.N_OUTPUT)
        )
        target_rows.append(
            {
                "cross_leakage_ratio": float(leakage),
                "response_error": response_error,
                "signed_target_gain": float(alpha.real),
                "target": target,
                "target_gain_abs": float(abs(alpha)),
            }
        )
    neutral = np.ones(cue.N_SOURCE, dtype=np.complex128)
    neutral_response = float(
        np.linalg.norm(association @ neutral / cue.N_SOURCE)
        / math.sqrt(cue.N_OUTPUT)
    )
    norm = association_norm(association)
    map_pass = bool(
        all(
            row["signed_target_gain"] >= MAP_GAIN_MIN
            and row["cross_leakage_ratio"] <= MAP_CROSSTALK_MAX
            and row["response_error"] <= ENDPOINT_ERROR_MAX
            for row in target_rows
        )
        and neutral_response <= MAP_CROSSTALK_MAX
    )
    return {
        "association_frobenius_norm": norm,
        "association_norm_to_bls": norm / bls_norm,
        "map_pass": map_pass,
        "neutral_response_norm": neutral_response,
        "targets": target_rows,
    }


def neutral_initial(distractor: int) -> np.ndarray:
    state = cue.harmonic_state(distractor).copy()
    state[: cue.N_SOURCE] = 0.0
    return cue.wrap(state)


def _append_carrier(
    carrier: cue.Carrier,
    rows: list[np.ndarray],
    active: list[np.ndarray],
    additive: list[bool],
) -> None:
    row, mask, kind = _carrier_envelope(carrier)
    rows.append(row)
    active.append(mask)
    additive.append(kind)


def evaluate_dynamics(
    associations: Mapping[int, Mapping[str, np.ndarray]], *, deadline: float
) -> list[dict[str, Any]]:
    initial: list[np.ndarray] = []
    carriers: list[cue.Carrier] = []
    matrices: list[np.ndarray] = []
    cue_targets: list[np.ndarray] = []
    cue_strengths: list[float] = []
    metadata: list[dict[str, Any]] = []
    for prefix, target, distractor in PAIR_ORDER:
        carrier = cue.shared_carrier(prefix)
        neutral = neutral_initial(distractor)
        for field in FIELD_NAMES:
            association = associations[prefix][field]
            for condition in CONDITIONS:
                if condition == "correct":
                    state = neutral
                    cue_target = cue.harmonic_state(target)
                    cue_strength = cue.CUE_STRENGTH
                    selected = target
                elif condition == "mismatched":
                    state = neutral
                    cue_target = cue.harmonic_state(distractor)
                    cue_strength = cue.CUE_STRENGTH
                    selected = distractor
                else:
                    state = neutral
                    cue_target = np.zeros(cue.N, dtype=np.float64)
                    cue_strength = 0.0
                    selected = distractor
                initial.append(state)
                carriers.append(carrier)
                matrices.append(association)
                cue_targets.append(cue_target)
                cue_strengths.append(cue_strength)
                metadata.append(
                    {
                        "association_sha256": cue.association_digest(association),
                        "condition": condition,
                        "distractor": distractor,
                        "expected_selection": selected,
                        "field": field,
                        "initial_sha256": cue.digest_float64(state),
                        "prefix": prefix,
                        "requested_target": target,
                    }
                )
    count = len(metadata)
    require(count == EXPECTED_CELL_COUNT, "dynamics cell census drift")
    carrier_rows: list[np.ndarray] = []
    carrier_active: list[np.ndarray] = []
    carrier_additive: list[bool] = []
    for carrier in carriers:
        _append_carrier(carrier, carrier_rows, carrier_active, carrier_additive)
    pulse = cue.evolve_association_rk4_batched(
        np.stack(initial),
        np.stack(carrier_rows),
        np.stack(carrier_active),
        np.asarray(carrier_additive, dtype=bool),
        np.stack(matrices),
        duration=PULSE_DURATION,
        cue_targets=np.stack(cue_targets),
        cue_strengths=np.asarray(cue_strengths, dtype=np.float64),
        source_masks=np.ones((count, cue.N_SOURCE), dtype=np.float64),
        association_strengths=np.full(
            count, cue.ASSOCIATION_DRIVE_STRENGTH, dtype=np.float64
        ),
        deadline=deadline,
    )
    release = cue.v2.evolve_rk4_batched_carriers(
        pulse,
        np.stack(carrier_rows),
        np.stack(carrier_active),
        np.asarray(carrier_additive, dtype=bool),
        duration=RELEASE_DURATION,
        dt=cue.DT,
        deadline=deadline,
    )
    for record, pulse_state, release_state in zip(metadata, pulse, release, strict=True):
        prefix = int(record["prefix"])
        requested = int(record["requested_target"])
        selected = int(record["expected_selection"])
        pulse_receipt = endpoint_receipt(pulse_state, prefix, requested)
        release_receipt = endpoint_receipt(release_state, prefix, requested)
        record["pulse_endpoint"] = pulse_receipt
        record["pulse_expected_selection_pass"] = selected_pass(
            pulse_receipt, selected
        )
        record["release_endpoint"] = release_receipt
        record["release_expected_selection_pass"] = selected_pass(
            release_receipt, selected
        )
    return metadata


def _condition_rows(
    cells: Sequence[dict[str, Any]], field: str, prefix: int, condition: str
) -> list[dict[str, Any]]:
    selected = [
        row
        for row in cells
        if row["field"] == field
        and int(row["prefix"]) == prefix
        and row["condition"] == condition
    ]
    require(len(selected) == prefix * (prefix - 1), "condition cell census drift")
    return selected


def _paired_advantage(
    numerator: Sequence[dict[str, Any]], comparator: Sequence[dict[str, Any]]
) -> float:
    require(len(numerator) == len(comparator), "paired comparator census drift")
    by_pair = {
        (int(row["requested_target"]), int(row["distractor"])): row
        for row in comparator
    }
    values = []
    for row in numerator:
        key = (int(row["requested_target"]), int(row["distractor"]))
        control = by_pair[key]
        error = float(row["pulse_endpoint"]["output_requested_error"])
        control_error = float(control["pulse_endpoint"]["output_requested_error"])
        values.append(1.0 - error / max(control_error, 1e-15))
    return float(median(values))


def summarize_field(
    cells: Sequence[dict[str, Any]], field: str, prefix: int
) -> dict[str, Any]:
    correct = _condition_rows(cells, field, prefix, "correct")
    mismatched = _condition_rows(cells, field, prefix, "mismatched")
    neutral = _condition_rows(cells, field, prefix, "neutral")
    a0_correct = _condition_rows(cells, "A0", prefix, "correct")
    cue_fidelity = sum(
        bool(row["pulse_endpoint"]["requested_endpoint_pass"]) for row in correct
    ) / len(correct)
    release_fidelity = sum(
        bool(row["release_endpoint"]["requested_endpoint_pass"]) for row in correct
    ) / len(correct)
    cue_error = float(
        median(float(row["pulse_endpoint"]["output_requested_error"]) for row in correct)
    )
    release_error = float(
        median(float(row["release_endpoint"]["output_requested_error"]) for row in correct)
    )
    versus_a0 = _paired_advantage(correct, a0_correct)
    versus_neutral = _paired_advantage(correct, neutral)
    correct_pass = bool(
        cue_fidelity >= FIDELITY_MIN
        and cue_error <= ENDPOINT_ERROR_MAX
        and release_fidelity >= FIDELITY_MIN
        and release_error <= ENDPOINT_ERROR_MAX
        and cue_fidelity - release_fidelity <= FIDELITY_DROP_MAX + 1e-15
        and versus_a0 >= COMPARATOR_ADVANTAGE_MIN
        and versus_neutral >= COMPARATOR_ADVANTAGE_MIN
    )

    def specificity(rows: Sequence[dict[str, Any]]) -> dict[str, Any]:
        target_fidelity = sum(
            bool(row["release_endpoint"]["requested_endpoint_pass"]) for row in rows
        ) / len(rows)
        follows = sum(
            bool(row["release_expected_selection_pass"]) for row in rows
        ) / len(rows)
        selected_errors = [
            selected_error(row["release_endpoint"], int(row["expected_selection"]))
            for row in rows
        ]
        passed = bool(
            target_fidelity <= SPECIFICITY_TARGET_FIDELITY_MAX
            and follows >= FIDELITY_MIN
            and median(selected_errors) <= ENDPOINT_ERROR_MAX
        )
        return {
            "follows_expected_fidelity": follows,
            "passed": passed,
            "requested_target_fidelity": target_fidelity,
            "selected_output_error_median": float(median(selected_errors)),
        }

    mismatched_summary = specificity(mismatched)
    neutral_summary = specificity(neutral)
    specificity_pass = bool(
        mismatched_summary["passed"] and neutral_summary["passed"]
    )
    return {
        "correct": {
            "cue_fidelity": cue_fidelity,
            "cue_output_error_median": cue_error,
            "paired_advantage_over_a0_correct": versus_a0,
            "paired_advantage_over_neutral": versus_neutral,
            "passed": correct_pass,
            "release_fidelity": release_fidelity,
            "release_fidelity_drop": cue_fidelity - release_fidelity,
            "release_output_error_median": release_error,
        },
        "dynamic_pass": bool(correct_pass and specificity_pass),
        "field": field,
        "mismatched": mismatched_summary,
        "neutral": neutral_summary,
        "prefix": prefix,
        "specificity_pass": specificity_pass,
    }


def classifier(inputs: Mapping[str, Any]) -> str:
    if not bool(inputs.get("probe_valid")):
        return TERMINAL_TOKENS[0]
    if not bool(inputs.get("carrier_control_pass")):
        return TERMINAL_TOKENS[1]
    if not bool(inputs.get("bls_control_pass")):
        return TERMINAL_TOKENS[2]
    if not bool(inputs.get("completion_labels_pass")):
        return TERMINAL_TOKENS[3]
    if not bool(inputs.get("cue_geometry_pass")):
        return TERMINAL_TOKENS[4]
    if not bool(inputs.get("nlms_update_pass")):
        return TERMINAL_TOKENS[5]
    if bool(inputs.get("positive_only_nlms_neutral_leakage")):
        return TERMINAL_TOKENS[6]
    crm_pass = bool(inputs.get("crm_pass"))
    nlms_pass = bool(inputs.get("nlms_pass"))
    if bool(inputs.get("crm_dilution_localized")):
        return TERMINAL_TOKENS[7]
    if crm_pass:
        return TERMINAL_TOKENS[8]
    if nlms_pass:
        return TERMINAL_TOKENS[9]
    return TERMINAL_TOKENS[10]


def build_core(*, deadline: float) -> dict[str, Any]:
    require(time.monotonic() < deadline, "diagnostic deadline already expired")
    cue.validate_graph()
    cue.validate_structural_census()
    replays = {prefix: replay_training(prefix, deadline=deadline) for prefix in PREFIXES}
    training = {prefix: training_metrics(replay) for prefix, replay in replays.items()}
    associations: dict[int, dict[str, np.ndarray]] = {}
    bls_algebra: dict[str, Any] = {}
    maps: dict[str, dict[str, Any]] = {}
    for prefix in PREFIXES:
        bls, algebra = ideal_bls(prefix)
        bls_algebra[str(prefix)] = algebra
        associations[prefix] = {
            "A0": cue.zero_association(),
            "CRM": replays[prefix].crm,
            "CRM_XP": prefix * replays[prefix].crm,
            "CNLMS": replays[prefix].nlms,
            "BLS": bls,
        }
        maps[str(prefix)] = {
            field: field_metrics(prefix, matrix, algebra["frobenius_norm"])
            for field, matrix in associations[prefix].items()
        }
    cells = evaluate_dynamics(associations, deadline=deadline)
    dynamics_summary: dict[str, dict[str, Any]] = {
        str(prefix): {
            field: summarize_field(cells, field, prefix) for field in FIELD_NAMES
        }
        for prefix in PREFIXES
    }

    def every_prefix(field: str, key: str) -> bool:
        return all(bool(dynamics_summary[str(prefix)][field][key]) for prefix in PREFIXES)

    carrier_control = all(
        dynamics_summary[str(prefix)]["A0"][condition]["passed"]
        for prefix in PREFIXES
        for condition in ("mismatched", "neutral")
    )
    bls_dynamic = every_prefix("BLS", "dynamic_pass")
    bls_static = all(
        bls_algebra[str(prefix)]["passed"]
        and maps[str(prefix)]["BLS"]["map_pass"]
        for prefix in PREFIXES
    )
    bls_control = bool(bls_dynamic and bls_static)
    completion_labels = all(
        training[prefix]["completion_labels_pass"] for prefix in PREFIXES
    )
    cue_geometry = all(training[prefix]["cue_geometry_pass"] for prefix in PREFIXES)
    nlms_update = all(
        float(record["nlms_interpolation_residual"]) <= ALGEBRA_TOLERANCE
        for replay in replays.values()
        for record in replay.records
    )

    field_pass: dict[str, bool] = {}
    correct_pass: dict[str, bool] = {}
    specificity_pass: dict[str, bool] = {}
    mismatched_pass: dict[str, bool] = {}
    neutral_pass: dict[str, bool] = {}
    for field in ("CRM", "CRM_XP", "CNLMS"):
        correct_pass[field] = all(
            dynamics_summary[str(prefix)][field]["correct"]["passed"]
            for prefix in PREFIXES
        )
        mismatched_pass[field] = all(
            dynamics_summary[str(prefix)][field]["mismatched"]["passed"]
            for prefix in PREFIXES
        )
        neutral_pass[field] = all(
            dynamics_summary[str(prefix)][field]["neutral"]["passed"]
            for prefix in PREFIXES
        )
        specificity_pass[field] = every_prefix(field, "specificity_pass")
        field_pass[field] = bool(
            correct_pass[field]
            and specificity_pass[field]
            and (
                field == "CRM"
                or all(maps[str(prefix)][field]["map_pass"] for prefix in PREFIXES)
            )
        )
    neutral_leakage_rows = []
    for prefix in PREFIXES:
        cnlms_neutral = dynamics_summary[str(prefix)]["CNLMS"]["neutral"]
        a0_neutral = dynamics_summary[str(prefix)]["A0"]["neutral"]
        bls_neutral = dynamics_summary[str(prefix)]["BLS"]["neutral"]
        neutral_leakage_rows.append(
            bool(
                not cnlms_neutral["passed"]
                and float(maps[str(prefix)]["CNLMS"]["neutral_response_norm"])
                > MAP_CROSSTALK_MAX
                and a0_neutral["passed"]
                and bls_neutral["passed"]
            )
        )
    positive_only_nlms_neutral_leakage = bool(
        correct_pass["CNLMS"]
        and mismatched_pass["CNLMS"]
        and any(neutral_leakage_rows)
    )
    dilution_rows = []
    for prefix in PREFIXES:
        for crm_row, scaled_row in zip(
            maps[str(prefix)]["CRM"]["targets"],
            maps[str(prefix)]["CRM_XP"]["targets"],
            strict=True,
        ):
            crm_gain = float(crm_row["signed_target_gain"])
            scaled_gain = float(scaled_row["signed_target_gain"])
            dilution_rows.append(
                bool(
                    abs(prefix * crm_gain - scaled_gain) <= ALGEBRA_TOLERANCE
                    and crm_gain < MAP_GAIN_MIN
                    and scaled_gain >= MAP_GAIN_MIN
                    and float(crm_row["cross_leakage_ratio"])
                    <= MAP_CROSSTALK_MAX
                )
            )
    dilution_signature = all(dilution_rows)
    crm_dilution_localized = bool(
        not field_pass["CRM"]
        and field_pass["CRM_XP"]
        and field_pass["CNLMS"]
        and dilution_signature
    )
    replay_matches = all(replay.replay_matches for replay in replays.values())
    probe_valid = bool(
        replay_matches
        and len(PAIR_ORDER) == 14
        and len(cells) == EXPECTED_CELL_COUNT
        and tuple(associations[2]) == FIELD_NAMES
        and tuple(associations[4]) == FIELD_NAMES
        and all(bls_algebra[str(prefix)]["passed"] for prefix in PREFIXES)
        and cue.all_finite(cells)
    )
    inputs = {
        "bls_control_pass": bls_control,
        "carrier_control_pass": carrier_control,
        "completion_labels_pass": completion_labels,
        "crm_dilution_localized": crm_dilution_localized,
        "crm_pass": field_pass["CRM"],
        "crm_xp_pass": field_pass["CRM_XP"],
        "cue_geometry_pass": cue_geometry,
        "nlms_pass": field_pass["CNLMS"],
        "nlms_update_pass": nlms_update,
        "positive_only_nlms_neutral_leakage": positive_only_nlms_neutral_leakage,
        "probe_valid": probe_valid,
        "scaled_crm_dilution_signature_pass": dilution_signature,
    }
    result = {
        "classification_inputs": inputs,
        "configuration": {
            "association_strength": cue.ASSOCIATION_DRIVE_STRENGTH,
            "cell_count": len(cells),
            "endpoint_receipt_count": 2 * len(cells),
            "conditions": list(CONDITIONS),
            "cue_strength": cue.CUE_STRENGTH,
            "dt": cue.DT,
            "fields": list(FIELD_NAMES),
            "pair_count": len(PAIR_ORDER),
            "prefixes": list(PREFIXES),
            "pulse_duration": PULSE_DURATION,
            "release_duration": RELEASE_DURATION,
            "rng_calls": 0,
            "scientific_seed_instantiation": False,
            "training_clamp_schedule": list(cue.TRAIN_TARGET_CLAMP_SCHEDULE),
            "training_completion_duration": cue.TRAIN_COMPLETION_DURATION,
            "training_stage_duration": cue.TRAIN_STAGE_DURATION,
            "zero_perturbation": True,
        },
        "controls": {
            "bls_algebra": bls_algebra,
            "bls_control_pass": bls_control,
            "carrier_control_pass": carrier_control,
            "completion_labels_pass": completion_labels,
            "cue_geometry_pass": cue_geometry,
            "nlms_update_pass": nlms_update,
            "replay_matches": replay_matches,
        },
        "diagnostic_id": DIAGNOSTIC_ID,
        "dynamics_cells": cells,
        "dynamics_summary": dynamics_summary,
        "field_maps": maps,
        "schema": SCHEMA,
        "scientific_credit": False,
        "status": "diagnostic_complete",
        "terminal_token": classifier(inputs),
        "training": {
            str(prefix): {
                "crm_association_sha256": cue.association_digest(replays[prefix].crm),
                "expected_crm_association_sha256": EXPECTED_CRM_DIGESTS[prefix],
                "metrics": training[prefix],
                "nlms_association_sha256": cue.association_digest(replays[prefix].nlms),
                "presentations": list(replays[prefix].records),
                "replay_matches": replays[prefix].replay_matches,
            }
            for prefix in PREFIXES
        },
    }
    require(cue.all_finite(result), "diagnostic contains unsupported evidence")
    require(time.monotonic() < deadline, "diagnostic exceeded internal wall")
    return result

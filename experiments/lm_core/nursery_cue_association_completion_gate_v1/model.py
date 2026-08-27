"""Frozen seedless P2/P4 completion-gate causal diagnostic.

The diagnostic branches each exact teacher endpoint into the already activated
autonomous completion and one source-cue-held completion.  Both branches feed
the same literal CNLMS update.  Dynamic comparators always begin at a complete
stored address h_d; the all-ones source phasor is used only for a static map
leakage calculation.
"""

from __future__ import annotations

from dataclasses import dataclass
import math
from statistics import median
import time
from typing import Any, Mapping, Sequence

import numpy as np

from experiments.lm_core.nursery_cue_association_frontier_v1_1 import model as cue
from experiments.lm_core.nursery_cue_association_p2_p4_localization_v1 import (
    model as predecessor,
)


DIAGNOSTIC_ID = "NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_V1"
SCHEMA = "nursery-cue-association-completion-gate-v1-diagnostic-v1"
PREFIXES = (2, 4)
FIELD_NAMES = ("A0", "BLS", "ACNLMS", "HCNLMS")
COMPLETION_GATES = ("autonomous", "source_held")
CONDITIONS = ("correct", "no_cue")
PAIR_ORDER = tuple(
    (prefix, target, distractor)
    for prefix in PREFIXES
    for target in range(1, prefix + 1)
    for distractor in range(1, prefix + 1)
    if target != distractor
)
NO_CUE_ORDER = tuple(
    (prefix, distractor)
    for prefix in PREFIXES
    for distractor in range(1, prefix + 1)
)

PULSE_DURATION = 20.0
RELEASE_DURATION = 20.0
COMPLETION_DURATION = 20.0
ENDPOINT_ERROR_MAX = 0.25
FIDELITY_MIN = 0.75
FIDELITY_DROP_MAX = 0.05
COMPARATOR_ADVANTAGE_MIN = 0.30
FALSE_TARGET_FIDELITY_MAX = 0.25
MAP_CROSSTALK_MAX = 0.25
MAP_GAIN_MIN = 0.75
ALGEBRA_TOLERANCE = 1e-12
EXPECTED_TEACHER_ENDPOINT_COUNT = 24
EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT = 48
EXPECTED_DYNAMIC_CELL_COUNT = 80
EXPECTED_DYNAMIC_ENDPOINT_RECEIPT_COUNT = 160
EXPECTED_TOTAL_ENDPOINT_RECEIPT_COUNT = 208

EXPECTED_TRANSIENT_DIGESTS = predecessor.EXPECTED_TRANSIENT_DIGESTS
EXPECTED_CRM_DIGESTS = predecessor.EXPECTED_CRM_DIGESTS
EXPECTED_AUTONOMOUS_COMPLETION_DIGESTS = {
    2: (
        "5c862782eb85219f6076cfc0464b4f6ad314b2aec0dac072d5c529bd71b084ab",
        "dd2c55b1f33a767079cb349b51f74b8316da108f57e8a79df6aafe914c82fec9",
        "bb23354b70d403e1bbef6ae6cabaed97c908f4b57c9be26d7d7187c6f90d8115",
        "fe147220b6d9fcd237c013e491c5d142df9a7015483ba962c9f779b2605783b5",
        "6e140950d85d7ce7aa05aa9a11ccef82f26032dda2f558699bb7f27606c6f317",
        "05d0f50c9bdb205b1ebd0380cc26b3fcabaeb9a87140d7236006c1e2ce09d89d",
        "56f1a6f8f22d7aa18f97710e455940a1a5667bcb92952d4c349db0fa494faab0",
        "f50123df57a446d333ca26932a8cccfb207cb6e4212ac423b1a08c2ca47824f9",
    ),
    4: (
        "e2dffa739f700166a5b4f3bff43824ebb3b8f3fc64c910670edcc31e583d202a",
        "2ee4a500ee734fa1f21d4ac3175fb07fe3edd96bcee366a235718350d5a48971",
        "059c15f3cf6fce2d20954bff036d7fa2e1f028c9da4a6bc2b892773b97f57f20",
        "53c24cf55aa6c6a46cbda5fe60627e17011070fd2b1b3a4c89749c5f2f639c80",
        "5fa2bc7943bfc96a58ccc08f7ab0a5581cf5901f2eb9f536063660021f9f8986",
        "4def4ae16bd950a21764fddf6f640f6da96ae5b0191b48db48b7e1b499c6ba69",
        "66194ed74495481d87e9029acf01a3515ede38d38db6b2a3d8047a844cab7c91",
        "d5ec2fed8cc08315881822b31e1f3fed6e607240528d35162b84898954549b86",
        "9d2bf5fe4a555f4471e1701ccdb65c1d22a1bb96f581c3be9d09c8c53ef41ea5",
        "8d7de00cf6a6a8bc5cab8a6790e6cfdcd63e2f2e0b30c60749cd07fdba513335",
        "7797d236da775c230d89756f30e71a4515817b9e5f8d71f692a704721fb102e2",
        "4f5f303282cf0f061f737d396bc6191b2a26b042dce9cfa099ce861e0d7414a9",
        "d377f685f4c530592562448cd658a21ae1e8b0a8bbd6d5edef32e17c5c253b3e",
        "0609400be178619bea633b325204b879ed24883b84a31cebfdf4c545745fb439",
        "ae0b0ee0879bf6ef8a25fe17bda245f0aa1066ffa99fda6adbae6b59eb4a143b",
        "416435129c9db321998bbe435a91a301fc1f3ad993fbda3a6bfafd2ca39ab2de",
    ),
}

EXPECTED_ACNLMS_DIGESTS = {
    2: "2831aef433a6e971634eed41ea817979d1af4a9f487cdf17cd9e9f0c001adc0d",
    4: "f508585fc0baf6ee2282bd203c32c03d62ccd3432fa0374e34115853ea0850ec",
}

TERMINAL_TOKENS = (
    "INVALID_COMPLETION_GATE_DIAGNOSTIC",
    "FROZEN_TEACHER_ENDPOINT_REPLAY_MISMATCH",
    "AUTONOMOUS_COMPLETION_REPLAY_MISMATCH",
    "CARRIER_COMPATIBLE_HD_RETENTION_FAILED",
    "BOUNDED_COMMAND_ADDRESS_TRANSPORT_FAILED",
    "SOURCE_HELD_COMPLETION_SOURCE_CONTROL_FAILED",
    "SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED",
    "SOURCE_HELD_COMPLETION_GEOMETRY_FAILED",
    "COMPLETION_GATED_CNLMS_UPDATE_FAILED",
    "SOURCE_HELD_CNLMS_STATIC_S0_LEAKAGE",
    "SOURCE_HELD_CNLMS_COMMAND_MAP_FAILED",
    "SOURCE_HELD_LABELS_NO_DYNAMIC_TRANSPORT",
    "AUTONOMOUS_COMPLETION_SUFFICIENT_ON_VALID_HD_STARTS",
    "SOURCE_HELD_COMPLETION_REPAIR_SUPPORTED",
    "COMPLETION_GATE_EFFECT_NOT_LOCALIZED",
)


class CompletionGateError(RuntimeError):
    """A frozen completion-gate invariant failed."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise CompletionGateError(message)


def phasors(state: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    return predecessor.phasors(state)


def update_cnlms(
    association: np.ndarray, state: np.ndarray
) -> tuple[np.ndarray, float]:
    """Literal source-local normalized residual update, mu=1."""

    return predecessor.update_nlms(association, state)


def common_hd_initial(distractor: int) -> np.ndarray:
    """Return one complete stored address; never splice s0 into a state."""

    require(distractor in cue.v2.STORED_ADDRESSES, "unknown distractor address")
    return cue.harmonic_state(distractor).copy()


def _carrier_envelope(carrier: cue.Carrier) -> tuple[np.ndarray, np.ndarray, bool]:
    row, active, additive = cue.padded_carrier(carrier)
    return row, active, bool(additive)


def source_held_completion(
    transient: np.ndarray,
    carrier: cue.Carrier,
    target: int,
    *,
    deadline: float,
) -> np.ndarray:
    """Complete with only the commanded source cue held; no output teacher."""

    row, active, additive = _carrier_envelope(carrier)
    return cue.evolve_association_rk4_batched(
        transient[None, :],
        row[None, ...],
        active[None, ...],
        np.asarray([additive], dtype=bool),
        cue.zero_association()[None, ...],
        duration=COMPLETION_DURATION,
        cue_targets=cue.harmonic_state(target)[None, :],
        cue_strengths=np.asarray([cue.CUE_STRENGTH], dtype=np.float64),
        source_masks=np.ones((1, cue.N_SOURCE), dtype=np.float64),
        association_strengths=np.zeros(1, dtype=np.float64),
        deadline=deadline,
    )[0]


def _source_compact(state: np.ndarray, prefix: int, requested: int) -> dict[str, Any]:
    receipt = predecessor.source_receipt(state, prefix, requested)
    return {
        "closest_address": int(receipt["closest_address"]),
        "requested_correct": bool(receipt["requested_correct"]),
        "requested_error": float(receipt["requested_error"]),
        "unique": bool(receipt["unique"]),
    }


def _output_compact(state: np.ndarray, prefix: int, requested: int) -> dict[str, Any]:
    receipt = predecessor.endpoint_receipt(state, prefix, requested)
    return {
        "closest_address": int(receipt["output_closest_address"]),
        "margin_to_second": float(receipt["output_margin_to_second"]),
        "requested_correct": bool(receipt["requested_output_correct"]),
        "requested_error": float(receipt["output_requested_error"]),
        "requested_pass": bool(receipt["requested_endpoint_pass"]),
        "unique": bool(receipt["output_unique"]),
    }


def _running_mean(association: np.ndarray, state: np.ndarray, count: int) -> np.ndarray:
    label = predecessor.observation(state)
    return association + (label - association) / float(count)


@dataclass(frozen=True)
class ReplayData:
    autonomous: tuple[np.ndarray, ...]
    source_held: tuple[np.ndarray, ...]
    autonomous_cnlms: np.ndarray
    held_cnlms: np.ndarray
    autonomous_crm: np.ndarray
    held_crm: np.ndarray
    prefix: int
    records: tuple[dict[str, Any], ...]
    teacher_replay_matches: bool
    autonomous_replay_matches: bool


def replay_completion_gates(prefix: int, *, deadline: float) -> ReplayData:
    """Replay one frozen teacher stream and branch only at completion."""

    require(prefix in PREFIXES, "completion prefix drift")
    carrier = cue.shared_carrier(prefix)
    carrier_digest = carrier.bank.digest()
    baseline_crm = cue.zero_association()
    held_crm = cue.zero_association()
    autonomous_cnlms = cue.zero_association()
    held_cnlms = cue.zero_association()
    autonomous_states: list[np.ndarray] = []
    held_states: list[np.ndarray] = []
    records: list[dict[str, Any]] = []
    presentation = 0
    for clamp_strength in cue.TRAIN_TARGET_CLAMP_SCHEDULE:
        for target in range(1, prefix + 1):
            require(time.monotonic() < deadline, "teacher replay exceeded deadline")
            presentation += 1
            distractor = target % prefix + 1
            target_state = cue.harmonic_state(target)
            initial = cue.cue_initial_state(
                target, distractor, np.zeros(cue.N, dtype=np.float64)
            )
            row, active, additive = _carrier_envelope(carrier)
            transient = cue.evolve_association_rk4_batched(
                initial[None, :],
                row[None, ...],
                active[None, ...],
                np.asarray([additive], dtype=bool),
                baseline_crm[None, ...],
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
            autonomous, autonomous_label = cue.completion_gated_observation(
                transient, carrier, deadline=deadline
            )
            held = source_held_completion(
                transient, carrier, target, deadline=deadline
            )
            baseline_crm += (autonomous_label - baseline_crm) / float(presentation)
            held_crm = _running_mean(held_crm, held, presentation)
            autonomous_cnlms, autonomous_residual = update_cnlms(
                autonomous_cnlms, autonomous
            )
            held_cnlms, held_residual = update_cnlms(held_cnlms, held)
            records.append(
                {
                    "autonomous": {
                        "association_sha256_after": cue.association_digest(
                            autonomous_cnlms
                        ),
                        "interpolation_residual": autonomous_residual,
                        "output": _output_compact(autonomous, prefix, target),
                        "source": _source_compact(autonomous, prefix, target),
                        "state_sha256": cue.digest_float64(autonomous),
                    },
                    "baseline_crm_sha256_after": cue.association_digest(baseline_crm),
                    "clamp_strength": float(clamp_strength),
                    "distractor": distractor,
                    "presentation": presentation,
                    "source_held": {
                        "association_sha256_after": cue.association_digest(held_cnlms),
                        "interpolation_residual": held_residual,
                        "output": _output_compact(held, prefix, target),
                        "source": _source_compact(held, prefix, target),
                        "state_sha256": cue.digest_float64(held),
                    },
                    "target": target,
                    "transient_endpoint_sha256": cue.digest_float64(transient),
                }
            )
            autonomous_states.append(autonomous)
            held_states.append(held)
    actual_transient = tuple(row["transient_endpoint_sha256"] for row in records)
    actual_autonomous = tuple(row["autonomous"]["state_sha256"] for row in records)
    teacher_match = bool(
        actual_transient == EXPECTED_TRANSIENT_DIGESTS[prefix]
        and cue.association_digest(baseline_crm) == EXPECTED_CRM_DIGESTS[prefix]
    )
    autonomous_match = bool(
        actual_autonomous == EXPECTED_AUTONOMOUS_COMPLETION_DIGESTS[prefix]
        and cue.association_digest(autonomous_cnlms)
        == EXPECTED_ACNLMS_DIGESTS[prefix]
    )
    require(carrier.bank.digest() == carrier_digest, "completion replay mutated carrier")
    return ReplayData(
        autonomous=tuple(autonomous_states),
        source_held=tuple(held_states),
        autonomous_cnlms=autonomous_cnlms,
        held_cnlms=held_cnlms,
        autonomous_crm=baseline_crm,
        held_crm=held_crm,
        prefix=prefix,
        records=tuple(records),
        teacher_replay_matches=teacher_match,
        autonomous_replay_matches=autonomous_match,
    )


def completion_metrics(
    states: Sequence[np.ndarray],
    records: Sequence[Mapping[str, Any]],
    prefix: int,
    gate: str,
    association: np.ndarray,
) -> dict[str, Any]:
    require(gate in COMPLETION_GATES, "completion gate drift")
    require(len(states) == len(records) == 4 * prefix, "completion census drift")
    source_pass: list[bool] = []
    output_pass: list[bool] = []
    source_errors: list[float] = []
    output_errors: list[float] = []
    residuals: list[float] = []
    representatives: list[np.ndarray] = []
    for state, record in zip(states, records, strict=True):
        target = int(record["target"])
        source = predecessor.source_receipt(state, prefix, target)
        output = predecessor.endpoint_receipt(state, prefix, target)
        source_pass.append(
            bool(source["requested_correct"])
            and float(source["requested_error"]) <= ENDPOINT_ERROR_MAX
        )
        output_pass.append(bool(output["requested_endpoint_pass"]))
        source_errors.append(float(source["requested_error"]))
        output_errors.append(float(output["output_requested_error"]))
        x, y = phasors(state)
        residuals.append(
            float(np.linalg.norm(association @ x / cue.N_SOURCE - y) / math.sqrt(cue.N_OUTPUT))
        )
    representative_valid = True
    for target in range(1, prefix + 1):
        rows = [
            phasors(state)[0]
            for state, record in zip(states, records, strict=True)
            if int(record["target"]) == target
        ]
        circular = np.mean(np.stack(rows), axis=0)
        if float(np.min(np.abs(circular))) <= ALGEBRA_TOLERANCE:
            representative_valid = False
            circular = np.ones(cue.N_SOURCE, dtype=np.complex128)
        representatives.append(circular / np.abs(circular))
    matrix = np.stack(representatives, axis=1)
    gram = np.conj(matrix).T @ matrix / cue.N_SOURCE
    singular = np.linalg.svd(matrix / math.sqrt(cue.N_SOURCE), compute_uv=False)
    rank = int(np.count_nonzero(singular > ALGEBRA_TOLERANCE))
    off_diagonal = gram - np.diag(np.diag(gram))
    coherence = float(np.max(np.abs(off_diagonal)))
    source_fidelity = sum(source_pass) / len(source_pass)
    output_fidelity = sum(output_pass) / len(output_pass)
    residual_fidelity = sum(value <= ENDPOINT_ERROR_MAX for value in residuals) / len(residuals)
    source_control_pass = bool(
        source_fidelity >= FIDELITY_MIN
        and median(source_errors) <= ENDPOINT_ERROR_MAX
    )
    output_latch_pass = bool(
        output_fidelity >= FIDELITY_MIN
        and median(output_errors) <= ENDPOINT_ERROR_MAX
    )
    geometry_pass = bool(
        representative_valid and rank == prefix and coherence <= MAP_CROSSTALK_MAX
    )
    final_fit_pass = bool(
        residual_fidelity >= FIDELITY_MIN
        and median(residuals) <= ENDPOINT_ERROR_MAX
    )
    return {
        "final_fit_fidelity": residual_fidelity,
        "final_fit_pass": final_fit_pass,
        "final_fit_residual_median": float(median(residuals)),
        "gate": gate,
        "geometry_pass": geometry_pass,
        "gram_abs": [[float(abs(value)) for value in row] for row in gram],
        "gram_rank": rank,
        "max_off_diagonal_coherence": coherence,
        "output_error_median": float(median(output_errors)),
        "output_fidelity": output_fidelity,
        "output_latch_pass": output_latch_pass,
        "representative_valid": representative_valid,
        "singular_values": [float(value) for value in singular],
        "source_control_pass": source_control_pass,
        "source_error_median": float(median(source_errors)),
        "source_fidelity": source_fidelity,
    }


def static_field_metrics(prefix: int, association: np.ndarray) -> dict[str, Any]:
    """Commanded-address map metrics plus a static-only s0 response."""

    target_rows: list[dict[str, Any]] = []
    for target in range(1, prefix + 1):
        source, desired = phasors(cue.harmonic_state(target))
        response = association @ source / cue.N_SOURCE
        alpha = complex(np.vdot(desired, response) / cue.N_OUTPUT)
        cross = []
        for other in range(1, prefix + 1):
            if other == target:
                continue
            _source, other_output = phasors(cue.harmonic_state(other))
            cross.append(abs(complex(np.vdot(other_output, response) / cue.N_OUTPUT)))
        leakage = max(cross, default=0.0) / max(abs(alpha), 1e-15)
        error = float(np.linalg.norm(response - desired) / math.sqrt(cue.N_OUTPUT))
        target_rows.append(
            {
                "cross_leakage_ratio": float(leakage),
                "response_error": error,
                "signed_target_gain": float(alpha.real),
                "target": target,
                "target_gain_abs": float(abs(alpha)),
            }
        )
    s0_phasor = np.ones(cue.N_SOURCE, dtype=np.complex128)
    s0_response = float(
        np.linalg.norm(association @ s0_phasor / cue.N_SOURCE)
        / math.sqrt(cue.N_OUTPUT)
    )
    command_pass = all(
        row["signed_target_gain"] >= MAP_GAIN_MIN
        and row["cross_leakage_ratio"] <= MAP_CROSSTALK_MAX
        and row["response_error"] <= ENDPOINT_ERROR_MAX
        for row in target_rows
    )
    s0_pass = s0_response <= MAP_CROSSTALK_MAX
    return {
        "association_frobenius_norm": float(np.linalg.norm(association)),
        "command_map_pass": bool(command_pass),
        "map_pass": bool(command_pass and s0_pass),
        "s0_dynamic_cells": 0,
        "s0_leakage_pass": bool(s0_pass),
        "s0_response_norm": s0_response,
        "targets": target_rows,
    }


def ideal_bls(prefix: int) -> tuple[np.ndarray, dict[str, Any]]:
    return predecessor.ideal_bls(prefix)


def _append_dynamic_cell(
    *,
    prefix: int,
    requested: int,
    distractor: int,
    field: str,
    condition: str,
    association: np.ndarray,
    initial: list[np.ndarray],
    carriers: list[cue.Carrier],
    matrices: list[np.ndarray],
    cue_targets: list[np.ndarray],
    cue_strengths: list[float],
    metadata: list[dict[str, Any]],
) -> None:
    state = common_hd_initial(distractor)
    require(
        float(cue.relational_error(state, cue.harmonic_state(distractor)))
        <= ALGEBRA_TOLERANCE,
        "common h_d start is not carrier compatible",
    )
    initial.append(state)
    carriers.append(cue.shared_carrier(prefix))
    matrices.append(association)
    cue_targets.append(
        cue.harmonic_state(requested)
        if condition == "correct"
        else np.zeros(cue.N, dtype=np.float64)
    )
    cue_strengths.append(cue.CUE_STRENGTH if condition == "correct" else 0.0)
    metadata.append(
        {
            "association_sha256": cue.association_digest(association),
            "condition": condition,
            "distractor": distractor,
            "field": field,
            "initial_address": distractor,
            "initial_sha256": cue.digest_float64(state),
            "prefix": prefix,
            "requested_address": requested,
        }
    )


def evaluate_dynamics(
    associations: Mapping[int, Mapping[str, np.ndarray]], *, deadline: float
) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Run 56 correct cells and 24 deduplicated h_d no-cue cells."""

    initial: list[np.ndarray] = []
    carriers: list[cue.Carrier] = []
    matrices: list[np.ndarray] = []
    cue_targets: list[np.ndarray] = []
    cue_strengths: list[float] = []
    metadata: list[dict[str, Any]] = []
    for prefix, target, distractor in PAIR_ORDER:
        for field in FIELD_NAMES:
            _append_dynamic_cell(
                prefix=prefix,
                requested=target,
                distractor=distractor,
                field=field,
                condition="correct",
                association=associations[prefix][field],
                initial=initial,
                carriers=carriers,
                matrices=matrices,
                cue_targets=cue_targets,
                cue_strengths=cue_strengths,
                metadata=metadata,
            )
    for prefix, distractor in NO_CUE_ORDER:
        for field in FIELD_NAMES:
            _append_dynamic_cell(
                prefix=prefix,
                requested=distractor,
                distractor=distractor,
                field=field,
                condition="no_cue",
                association=associations[prefix][field],
                initial=initial,
                carriers=carriers,
                matrices=matrices,
                cue_targets=cue_targets,
                cue_strengths=cue_strengths,
                metadata=metadata,
            )
    count = len(metadata)
    require(count == EXPECTED_DYNAMIC_CELL_COUNT, "dynamic cell census drift")
    rows: list[np.ndarray] = []
    active: list[np.ndarray] = []
    additive: list[bool] = []
    for carrier in carriers:
        row, mask, kind = _carrier_envelope(carrier)
        rows.append(row)
        active.append(mask)
        additive.append(kind)
    pulse = cue.evolve_association_rk4_batched(
        np.stack(initial),
        np.stack(rows),
        np.stack(active),
        np.asarray(additive, dtype=bool),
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
        np.stack(rows),
        np.stack(active),
        np.asarray(additive, dtype=bool),
        duration=RELEASE_DURATION,
        dt=cue.DT,
        deadline=deadline,
    )
    internal: list[dict[str, Any]] = []
    compact: list[dict[str, Any]] = []
    for record, pulse_state, release_state in zip(
        metadata, pulse, release, strict=True
    ):
        prefix = int(record["prefix"])
        requested = int(record["requested_address"])
        pulse_full = predecessor.endpoint_receipt(pulse_state, prefix, requested)
        release_full = predecessor.endpoint_receipt(release_state, prefix, requested)
        internal.append(
            {
                **record,
                "pulse_full": pulse_full,
                "release_full": release_full,
            }
        )
        compact.append(
            {
                **record,
                "pulse_endpoint": _output_compact(pulse_state, prefix, requested),
                "release_endpoint": _output_compact(
                    release_state, prefix, requested
                ),
            }
        )
    return internal, compact


def _correct_rows(
    cells: Sequence[Mapping[str, Any]], prefix: int, field: str
) -> list[Mapping[str, Any]]:
    rows = [
        row
        for row in cells
        if row["condition"] == "correct"
        and int(row["prefix"]) == prefix
        and row["field"] == field
    ]
    require(len(rows) == prefix * (prefix - 1), "correct cell census drift")
    return rows


def _no_cue_rows(
    cells: Sequence[Mapping[str, Any]], prefix: int, field: str
) -> list[Mapping[str, Any]]:
    rows = [
        row
        for row in cells
        if row["condition"] == "no_cue"
        and int(row["prefix"]) == prefix
        and row["field"] == field
    ]
    require(len(rows) == prefix, "no-cue cell census drift")
    return rows


def summarize_dynamics(
    cells: Sequence[Mapping[str, Any]], prefix: int, field: str
) -> dict[str, Any]:
    correct = _correct_rows(cells, prefix, field)
    no_cue = _no_cue_rows(cells, prefix, field)
    a0_correct = _correct_rows(cells, prefix, "A0")
    a0_by_pair = {
        (int(row["requested_address"]), int(row["distractor"])): row
        for row in a0_correct
    }
    no_cue_by_distractor = {int(row["distractor"]): row for row in no_cue}
    pulse_pass = [bool(row["pulse_full"]["requested_endpoint_pass"]) for row in correct]
    release_pass = [
        bool(row["release_full"]["requested_endpoint_pass"]) for row in correct
    ]
    pulse_errors = [float(row["pulse_full"]["output_requested_error"]) for row in correct]
    release_errors = [
        float(row["release_full"]["output_requested_error"]) for row in correct
    ]
    versus_a0: list[float] = []
    versus_no_cue: list[float] = []
    for row in correct:
        target = int(row["requested_address"])
        distractor = int(row["distractor"])
        error = float(row["pulse_full"]["output_requested_error"])
        a0_error = float(
            a0_by_pair[(target, distractor)]["pulse_full"]["output_requested_error"]
        )
        no_cue_error = predecessor.selected_error(
            no_cue_by_distractor[distractor]["pulse_full"], target
        )
        versus_a0.append(1.0 - error / max(a0_error, 1e-15))
        versus_no_cue.append(1.0 - error / max(no_cue_error, 1e-15))
    pulse_fidelity = sum(pulse_pass) / len(pulse_pass)
    release_fidelity = sum(release_pass) / len(release_pass)
    correct_pass = bool(
        pulse_fidelity >= FIDELITY_MIN
        and median(pulse_errors) <= ENDPOINT_ERROR_MAX
        and release_fidelity >= FIDELITY_MIN
        and median(release_errors) <= ENDPOINT_ERROR_MAX
        and pulse_fidelity - release_fidelity <= FIDELITY_DROP_MAX + 1e-15
        and median(versus_a0) >= COMPARATOR_ADVANTAGE_MIN
        and median(versus_no_cue) >= COMPARATOR_ADVANTAGE_MIN
    )
    no_cue_pulse_pass = [
        bool(row["pulse_full"]["requested_endpoint_pass"]) for row in no_cue
    ]
    no_cue_release_pass = [
        bool(row["release_full"]["requested_endpoint_pass"]) for row in no_cue
    ]
    no_cue_pulse_errors = [
        float(row["pulse_full"]["output_requested_error"]) for row in no_cue
    ]
    no_cue_release_errors = [
        float(row["release_full"]["output_requested_error"]) for row in no_cue
    ]
    false_targets: list[bool] = []
    for row in no_cue:
        distractor = int(row["distractor"])
        for target in range(1, prefix + 1):
            if target != distractor:
                false_targets.append(
                    predecessor.selected_pass(row["release_full"], target)
                )
    no_cue_pulse_fidelity = sum(no_cue_pulse_pass) / len(no_cue_pulse_pass)
    no_cue_release_fidelity = sum(no_cue_release_pass) / len(no_cue_release_pass)
    false_target_fidelity = sum(false_targets) / len(false_targets)
    no_cue_pass = bool(
        no_cue_pulse_fidelity >= FIDELITY_MIN
        and median(no_cue_pulse_errors) <= ENDPOINT_ERROR_MAX
        and no_cue_release_fidelity >= FIDELITY_MIN
        and median(no_cue_release_errors) <= ENDPOINT_ERROR_MAX
        and false_target_fidelity <= FALSE_TARGET_FIDELITY_MAX
    )
    return {
        "correct": {
            "paired_advantage_over_a0_correct": float(median(versus_a0)),
            "paired_advantage_over_no_cue": float(median(versus_no_cue)),
            "passed": correct_pass,
            "pulse_error_median": float(median(pulse_errors)),
            "pulse_fidelity": pulse_fidelity,
            "release_error_median": float(median(release_errors)),
            "release_fidelity": release_fidelity,
            "release_fidelity_drop": pulse_fidelity - release_fidelity,
        },
        "dynamic_pass": bool(correct_pass and no_cue_pass),
        "field": field,
        "no_cue": {
            "false_requested_target_fidelity": false_target_fidelity,
            "passed": no_cue_pass,
            "pulse_distractor_error_median": float(median(no_cue_pulse_errors)),
            "pulse_distractor_fidelity": no_cue_pulse_fidelity,
            "release_distractor_error_median": float(median(no_cue_release_errors)),
            "release_distractor_fidelity": no_cue_release_fidelity,
        },
        "prefix": prefix,
    }


def classifier(inputs: Mapping[str, Any]) -> str:
    if not bool(inputs.get("probe_valid")):
        return TERMINAL_TOKENS[0]
    if not bool(inputs.get("teacher_endpoint_replay_matches")):
        return TERMINAL_TOKENS[1]
    if not bool(inputs.get("autonomous_completion_replay_matches")):
        return TERMINAL_TOKENS[2]
    if not bool(inputs.get("carrier_compatible_hd_retention_pass")):
        return TERMINAL_TOKENS[3]
    if not bool(inputs.get("bls_control_pass")):
        return TERMINAL_TOKENS[4]
    if not bool(inputs.get("held_source_control_pass")):
        return TERMINAL_TOKENS[5]
    if not bool(inputs.get("held_output_latch_pass")):
        return TERMINAL_TOKENS[6]
    if not bool(inputs.get("held_geometry_pass")):
        return TERMINAL_TOKENS[7]
    if not bool(inputs.get("cnlms_update_pass")):
        return TERMINAL_TOKENS[8]
    if not bool(inputs.get("held_s0_leakage_pass")):
        return TERMINAL_TOKENS[9]
    if not bool(inputs.get("held_command_map_pass")):
        return TERMINAL_TOKENS[10]
    if not bool(inputs.get("held_transport_pass")):
        return TERMINAL_TOKENS[11]
    if bool(inputs.get("autonomous_transport_pass")):
        return TERMINAL_TOKENS[12]
    if bool(inputs.get("completion_gate_effect_pass")):
        return TERMINAL_TOKENS[13]
    return TERMINAL_TOKENS[14]


def build_core(*, deadline: float) -> dict[str, Any]:
    require(time.monotonic() < deadline, "completion-gate deadline already expired")
    cue.validate_graph()
    cue.validate_structural_census()
    replays = {
        prefix: replay_completion_gates(prefix, deadline=deadline)
        for prefix in PREFIXES
    }
    training_metrics: dict[str, dict[str, Any]] = {}
    associations: dict[int, dict[str, np.ndarray]] = {}
    field_maps: dict[str, dict[str, Any]] = {}
    bls_algebra: dict[str, Any] = {}
    for prefix, replay in replays.items():
        autonomous_metrics = completion_metrics(
            replay.autonomous,
            replay.records,
            prefix,
            "autonomous",
            replay.autonomous_cnlms,
        )
        held_metrics = completion_metrics(
            replay.source_held,
            replay.records,
            prefix,
            "source_held",
            replay.held_cnlms,
        )
        training_metrics[str(prefix)] = {
            "autonomous": autonomous_metrics,
            "source_held": held_metrics,
        }
        bls, algebra = ideal_bls(prefix)
        bls_algebra[str(prefix)] = algebra
        associations[prefix] = {
            "A0": cue.zero_association(),
            "BLS": bls,
            "ACNLMS": replay.autonomous_cnlms,
            "HCNLMS": replay.held_cnlms,
        }
        field_maps[str(prefix)] = {
            field: static_field_metrics(prefix, matrix)
            for field, matrix in associations[prefix].items()
        }
        field_maps[str(prefix)]["ACRM_STATIC_ONLY"] = static_field_metrics(
            prefix, replay.autonomous_crm
        )
        field_maps[str(prefix)]["HCRM_STATIC_ONLY"] = static_field_metrics(
            prefix, replay.held_crm
        )

    internal_cells, compact_cells = evaluate_dynamics(
        associations, deadline=deadline
    )
    dynamics_summary = {
        str(prefix): {
            field: summarize_dynamics(internal_cells, prefix, field)
            for field in FIELD_NAMES
        }
        for prefix in PREFIXES
    }

    teacher_match = all(
        replay.teacher_replay_matches for replay in replays.values()
    )
    autonomous_match = all(
        replay.autonomous_replay_matches for replay in replays.values()
    )
    carrier_pass = all(
        dynamics_summary[str(prefix)]["A0"]["no_cue"]["passed"]
        for prefix in PREFIXES
    )
    bls_control = all(
        bls_algebra[str(prefix)]["passed"]
        and field_maps[str(prefix)]["BLS"]["map_pass"]
        and dynamics_summary[str(prefix)]["BLS"]["dynamic_pass"]
        for prefix in PREFIXES
    )
    held_source = all(
        training_metrics[str(prefix)]["source_held"]["source_control_pass"]
        for prefix in PREFIXES
    )
    held_output = all(
        training_metrics[str(prefix)]["source_held"]["output_latch_pass"]
        for prefix in PREFIXES
    )
    held_geometry = all(
        training_metrics[str(prefix)]["source_held"]["geometry_pass"]
        for prefix in PREFIXES
    )
    cnlms_update = all(
        float(record[gate]["interpolation_residual"]) <= ALGEBRA_TOLERANCE
        for replay in replays.values()
        for record in replay.records
        for gate in COMPLETION_GATES
    )
    held_s0 = all(
        field_maps[str(prefix)]["HCNLMS"]["s0_leakage_pass"]
        for prefix in PREFIXES
    )
    held_command = all(
        field_maps[str(prefix)]["HCNLMS"]["command_map_pass"]
        and training_metrics[str(prefix)]["source_held"]["final_fit_pass"]
        for prefix in PREFIXES
    )
    autonomous_transport = all(
        dynamics_summary[str(prefix)]["ACNLMS"]["dynamic_pass"]
        and field_maps[str(prefix)]["ACNLMS"]["map_pass"]
        for prefix in PREFIXES
    )
    held_transport = all(
        dynamics_summary[str(prefix)]["HCNLMS"]["dynamic_pass"]
        and field_maps[str(prefix)]["HCNLMS"]["map_pass"]
        for prefix in PREFIXES
    )

    p4_records = replays[4].records
    autonomous_errors = [
        float(record["autonomous"]["output"]["requested_error"])
        for record in p4_records
    ]
    held_errors = [
        float(record["source_held"]["output"]["requested_error"])
        for record in p4_records
    ]
    p4_advantage = float(
        median(
            1.0 - held / max(autonomous, 1e-15)
            for autonomous, held in zip(
                autonomous_errors, held_errors, strict=True
            )
        )
    )
    p4_fidelity_lift = (
        training_metrics["4"]["source_held"]["output_fidelity"]
        - training_metrics["4"]["autonomous"]["output_fidelity"]
    )
    p2_nonregression = bool(
        training_metrics["2"]["source_held"]["output_fidelity"]
        >= training_metrics["2"]["autonomous"]["output_fidelity"]
        - FIDELITY_DROP_MAX
        and training_metrics["2"]["source_held"]["output_error_median"]
        <= ENDPOINT_ERROR_MAX
    )
    autonomous_p4_failed = not bool(
        training_metrics["4"]["autonomous"]["output_latch_pass"]
    )
    completion_effect = bool(
        p2_nonregression
        and autonomous_p4_failed
        and training_metrics["4"]["source_held"]["source_control_pass"]
        and training_metrics["4"]["source_held"]["output_latch_pass"]
        and p4_advantage >= COMPARATOR_ADVANTAGE_MIN
        and p4_fidelity_lift >= COMPARATOR_ADVANTAGE_MIN
    )
    probe_valid = bool(
        len(PAIR_ORDER) == 14
        and len(NO_CUE_ORDER) == 6
        and sum(len(replay.records) for replay in replays.values())
        == EXPECTED_TEACHER_ENDPOINT_COUNT
        and len(compact_cells) == EXPECTED_DYNAMIC_CELL_COUNT
        and tuple(associations[2]) == FIELD_NAMES
        and tuple(associations[4]) == FIELD_NAMES
        and all(bls_algebra[str(prefix)]["passed"] for prefix in PREFIXES)
        and cue.all_finite(compact_cells)
    )
    inputs = {
        "autonomous_completion_replay_matches": autonomous_match,
        "autonomous_transport_pass": autonomous_transport,
        "bls_control_pass": bls_control,
        "carrier_compatible_hd_retention_pass": carrier_pass,
        "cnlms_update_pass": cnlms_update,
        "completion_gate_effect_pass": completion_effect,
        "held_command_map_pass": held_command,
        "held_geometry_pass": held_geometry,
        "held_output_latch_pass": held_output,
        "held_s0_leakage_pass": held_s0,
        "held_source_control_pass": held_source,
        "held_transport_pass": held_transport,
        "probe_valid": probe_valid,
        "teacher_endpoint_replay_matches": teacher_match,
    }
    result = {
        "classification_inputs": inputs,
        "completion_gate_effect": {
            "autonomous_p4_output_latch_failed": autonomous_p4_failed,
            "p2_held_nonregression": p2_nonregression,
            "p4_held_vs_autonomous_output_advantage_median": p4_advantage,
            "p4_output_fidelity_lift": p4_fidelity_lift,
            "passed": completion_effect,
        },
        "configuration": {
            "association_strength": cue.ASSOCIATION_DRIVE_STRENGTH,
            "completion_duration": COMPLETION_DURATION,
            "completion_endpoint_receipt_count": EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT,
            "completion_gates": list(COMPLETION_GATES),
            "conditions": list(CONDITIONS),
            "cue_strength": cue.CUE_STRENGTH,
            "dt": cue.DT,
            "dynamic_cell_count": len(compact_cells),
            "dynamic_endpoint_receipt_count": 2 * len(compact_cells),
            "fields": list(FIELD_NAMES),
            "no_cue_cell_count": len(NO_CUE_ORDER) * len(FIELD_NAMES),
            "no_dynamic_s0": True,
            "ordered_pair_count": len(PAIR_ORDER),
            "output_limit_bytes": 512 * 1024,
            "prefixes": list(PREFIXES),
            "pulse_duration": PULSE_DURATION,
            "release_duration": RELEASE_DURATION,
            "requested_cell_count": len(PAIR_ORDER) * len(FIELD_NAMES),
            "rng_calls": 0,
            "scientific_seed_instantiation": False,
            "teacher_endpoint_count": sum(
                len(replay.records) for replay in replays.values()
            ),
            "total_endpoint_receipt_count": (
                EXPECTED_COMPLETION_ENDPOINT_RECEIPT_COUNT
                + 2 * len(compact_cells)
            ),
            "wall_seconds": 90,
            "zero_perturbation": True,
        },
        "controls": {
            "bls_algebra": bls_algebra,
            "bls_control_pass": bls_control,
            "carrier_compatible_hd_retention_pass": carrier_pass,
            "static_s0_only": True,
        },
        "diagnostic_id": DIAGNOSTIC_ID,
        "dynamics_cells": compact_cells,
        "dynamics_summary": dynamics_summary,
        "field_maps": field_maps,
        "schema": SCHEMA,
        "scientific_credit": False,
        "status": "diagnostic_complete",
        "terminal_token": classifier(inputs),
        "training": {
            str(prefix): {
                "autonomous_cnlms_sha256": cue.association_digest(
                    replays[prefix].autonomous_cnlms
                ),
                "autonomous_crm_sha256": cue.association_digest(
                    replays[prefix].autonomous_crm
                ),
                "autonomous_replay_matches": replays[
                    prefix
                ].autonomous_replay_matches,
                "completion_metrics": training_metrics[str(prefix)],
                "held_cnlms_sha256": cue.association_digest(
                    replays[prefix].held_cnlms
                ),
                "held_crm_sha256": cue.association_digest(
                    replays[prefix].held_crm
                ),
                "presentations": list(replays[prefix].records),
                "teacher_replay_matches": replays[
                    prefix
                ].teacher_replay_matches,
            }
            for prefix in PREFIXES
        },
    }
    require(cue.all_finite(result), "completion-gate result contains unsupported evidence")
    require(time.monotonic() < deadline, "completion-gate diagnostic exceeded wall")
    return result


cue.validate_graph()

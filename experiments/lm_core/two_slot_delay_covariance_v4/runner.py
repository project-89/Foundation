#!/usr/bin/env python3
"""Governed one-shot scientific runner for Two-Slot Delay Covariance V4.

Default invocation is inert.  ``--scientific`` requires a live external,
content-addressed execution authorization and consumes its lease before the
first frozen PCG64 generator can be instantiated.  ``--synthetic-self-test``
uses a disjoint tiny namespace and cannot address units 1000..1023.
"""

from __future__ import annotations

import argparse
import copy
import os
import sys
import tempfile
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Mapping

# The governed launcher executes this file through ``runpy.run_path`` from the
# repository root, which does not add the script directory to ``sys.path``.
# Bootstrap only this frozen local-module directory before importing siblings.
HERE = Path(__file__).resolve().parent
if str(HERE) not in sys.path:
    sys.path.insert(0, str(HERE))

from common import (
    AppendOnlyStore,
    LEDGER_GENESIS_SHA256,
    V4Error,
    consume_lease,
    f64le_bytes,
    jcs_bytes,
    jcs_sha256,
    parse_f64le,
    parse_i64le,
    parse_json_bytes,
    publish_no_replace,
    require,
    sha256_bytes,
    strict_relative_path,
    utc_now_text,
    validate_authorization,
    validate_static_contract,
    verify_blob,
)
from model import (
    CUE_PERM,
    FORWARD,
    LABELS,
    REVERSE,
    SCORED_ARMS,
    SEMANTIC_TRAINING_ARMS,
    TRAINED_ARMS,
    UNLABELED,
    ScientificSeedBank,
    SyntheticSeedBank,
    adjoint_witness,
    codebook_from_offsets,
    decode_slot,
    ep_update,
    exact_reciprocity,
    hebb_update,
    live_loss,
    slot_swap_matrix,
    slot_swap_unordered_observables,
    slot_swap_vector,
    student_langevin,
    teacher_transition,
    unordered_observables,
    validate_scientific_seed_plan,
)


WRITE_STAGE = "TRAIN_AFTER_TEACHER_VALIDATION"
LOSS_DEFINITION = "loss(theta,target)=sum_{j in logical L}(1-cos(theta_j-theta_L(target,j)))/16"
NUDGE_FORCE_DEFINITION = "minus:H+nudge*loss;plus:H-nudge*loss;same_nonnudge_inputs_and_signed_noise"
OBSERVABLE_DEFINITION = "O_ij(theta)=cos(theta_i-theta_j),canonical_unordered_pairs_lexicographic"
TEACHER_PREDICATES = {
    "FWD": "decoded==forward_map(source) and decoded!=source",
    "REV": "decoded==reverse_map(source) and decoded!=source",
    "PASS_SHUFFLED": "decoded==pass_shift_target(pass,source) and decoded!=source and decoded!=forward_map(source)",
}


@dataclass
class TrainingStep:
    pass_index: int
    source: int
    scientific_target: int
    commanded_target: int
    teacher: dict[str, Any]
    teacher_valid: bool
    teacher_row: Any
    training_initial_row: Any
    noise_rows: list[Any]
    k_before: Any
    delta: Any
    k_after: Any
    telemetry: dict[str, Any]
    telemetry_blob: dict[str, Any]
    stage_artifacts: dict[str, Any]


@dataclass
class TrainingComputation:
    unit_id: int
    semantic_arm_id: str
    rule: str
    steps: list[TrainingStep]
    final_canonical: Any
    invalid_write: bool


def seed_row_id(unit: int | str, scope: str, owner: str, role: str, counter: int) -> str:
    return f"{unit}/{scope}/{owner}/{role}/{counter}"


def arm_by_id(freeze: Mapping[str, Any]) -> dict[str, dict[str, Any]]:
    return {arm["id"]: arm for arm in freeze["arms"]}


def target_for(teach: str, source_index: int, pass_index: int, freeze: Mapping[str, Any]) -> int:
    source = LABELS[source_index]
    if teach == "FWD":
        return FORWARD[source]
    if teach == "REV":
        return REVERSE[source]
    if teach == "PASS_SHUFFLED":
        shift = freeze["frozen_interventions"]["time_shuffle"]["pass_shift_schedule"][pass_index]
        return LABELS[(source_index + shift) % len(LABELS)]
    raise V4Error(f"trained arm has unsupported teacher: {teach}")


def preload_unit_shared(unit: int, bank: ScientificSeedBank) -> dict[str, list[Any]]:
    rows: dict[str, list[Any]] = {}
    for role, stop in (
        ("code_offset", 10),
        ("teacher_training_initial", 40),
        ("teacher_query_initial", 50),
        ("query_student_initial", 50),
        ("query_student_langevin", 50),
    ):
        rows[role] = [
            bank.draw(seed_row_id(unit, "UNIT_SHARED", "SHARED", role, counter))
            for counter in range(stop)
        ]
    return rows


def store_array(store: AppendOnlyStore, array: Any, kind: str) -> dict[str, Any]:
    return store.put_f64(array, kind=kind)


def load_f64_artifact(root: Path, descriptor: Mapping[str, Any]) -> Any:
    import numpy as np

    payload = verify_blob(root, descriptor)
    shape, raw = parse_f64le(payload)
    return np.frombuffer(raw, dtype="<f8").reshape(shape).copy()


def _swap_flat_steps(array: Any) -> Any:
    import numpy as np

    value = np.asarray(array, dtype=np.float64)
    require(value.ndim == 1 and value.size % 32 == 0, "flattened phase/noise bank is not divisible into 32-vectors")
    return slot_swap_vector(value.reshape((-1, 32))).reshape(value.shape)


def materialize_physical_stage_artifacts(
    store: AppendOnlyStore,
    artifacts: Mapping[str, Mapping[str, Any]],
    *,
    physical_swap: bool,
) -> dict[str, dict[str, Any]]:
    """Retain raw physical arrays while preserving canonical logical artifacts."""

    if not physical_swap:
        return {name: dict(descriptor) for name, descriptor in artifacts.items()}
    matrix_names = {
        "delta",
        "measured_contrast",
        "implemented_direction",
        "nominal_ep_write",
        "physical_after",
    }
    vector_names = {
        "training_initial",
        "terminal",
        "free_start",
        "free_terminal",
        "minus_start",
        "plus_start",
        "minus_terminal",
        "plus_terminal",
    }
    sample_names = {"free_samples", "minus_samples", "plus_samples"}
    flattened_names = {"noise", "free_noise", "signed_noise"}
    observable_names = {"free_observables", "minus_observables", "plus_observables"}
    physical: dict[str, dict[str, Any]] = {}
    for name, descriptor in artifacts.items():
        value = load_f64_artifact(store.root, descriptor)
        if name in matrix_names:
            transformed = slot_swap_matrix(value)
        elif name in vector_names or name in sample_names:
            transformed = slot_swap_vector(value)
        elif name in flattened_names:
            transformed = _swap_flat_steps(value)
        elif name in observable_names:
            transformed = slot_swap_unordered_observables(value)
        else:
            # Port-local target codes and scalar loss arrays retain their value;
            # their physical slot is stated by the surrounding swapped arm.
            transformed = value
        physical[name] = store_array(store, transformed, f"physical-swapped-{name}")
    return physical


def simultaneous_query_records(
    base_records: list[dict[str, Any]],
    store: AppendOnlyStore,
) -> list[dict[str, Any]]:
    """Materialize Pi(base) raw query arrays without a second RNG or solver."""

    records = copy.deepcopy(base_records)
    for record in records:
        artifacts = record["artifacts"]
        for stem in ("student_initial", "student_noise", "student_terminal"):
            canonical = artifacts[f"{stem}_canonical"]
            value = load_f64_artifact(store.root, canonical)
            transformed = _swap_flat_steps(value) if stem == "student_noise" else slot_swap_vector(value)
            artifacts[f"{stem}_raw"] = store_array(store, transformed, f"simultaneous-{stem}-raw")
        artifacts["physical_coordinate_map"] = "Pi(P,L)=(L,P); canonical descriptors are Pi^-1(raw)"
    return records


def _ep_telemetry(
    store: AppendOnlyStore,
    freeze: Mapping[str, Any],
    *,
    target_code: Any,
    free_start: Any,
    free_terminal: Any,
    free_samples: Any,
    minus_terminal: Any,
    minus_samples: Any,
    plus_terminal: Any,
    plus_samples: Any,
    contrast: Any,
    delta: Any,
    physical_after: Any,
    free_noise: Any,
    signed_noise: Any,
    clamp_code: Any,
    k_before: Any,
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    ep = freeze["learning"]["centered_ep"]
    artifacts = {
        "loss_target": store_array(store, target_code, "ep-loss-target"),
        "free_start": store_array(store, free_start, "ep-free-start"),
        "free_terminal": store_array(store, free_terminal, "ep-free-terminal"),
        "minus_start": store_array(store, free_terminal, "ep-minus-start"),
        "plus_start": store_array(store, free_terminal, "ep-plus-start"),
        "minus_terminal": store_array(store, minus_terminal, "ep-minus-terminal"),
        "plus_terminal": store_array(store, plus_terminal, "ep-plus-terminal"),
        "free_samples": store_array(store, free_samples, "ep-free-samples"),
        "minus_samples": store_array(store, minus_samples, "ep-minus-samples"),
        "plus_samples": store_array(store, plus_samples, "ep-plus-samples"),
        "free_loss_samples": store_array(store, live_loss(free_samples, target_code), "ep-free-loss"),
        "minus_loss_samples": store_array(store, live_loss(minus_samples, target_code), "ep-minus-loss"),
        "plus_loss_samples": store_array(store, live_loss(plus_samples, target_code), "ep-plus-loss"),
        "free_observables": store_array(store, unordered_observables(free_samples), "ep-free-observables"),
        "minus_observables": store_array(store, unordered_observables(minus_samples), "ep-minus-observables"),
        "plus_observables": store_array(store, unordered_observables(plus_samples), "ep-plus-observables"),
        "measured_contrast": store_array(store, contrast, "ep-measured-contrast"),
        "implemented_direction": store_array(store, delta, "ep-implemented-direction"),
        "nominal_ep_write": store_array(store, delta, "ep-nominal-write"),
        "physical_after": store_array(store, physical_after, "ep-physical-after-simulated"),
    }
    common_input = jcs_sha256(
        {
            "free_terminal": artifacts["free_terminal"]["sha256"],
            "signed_noise": signed_noise.blob["sha256"],
            "clamp_code": sha256_bytes(f64le_bytes(clamp_code)),
            "K_before": sha256_bytes(f64le_bytes(k_before)),
            "nudge_force_definition": sha256_bytes(NUDGE_FORCE_DEFINITION.encode("utf-8")),
        }
    )
    debt_status = {
        "DEVICE_WRITE": "UNAVAILABLE",
        "PROJECTION": "UNAVAILABLE",
        "ALIGNMENT": "UNAVAILABLE",
        "NUDGE": "UNAVAILABLE",
        "SETTLE": "UNAVAILABLE",
        "SAMPLING": "UNAVAILABLE",
        "CALIBRATION": "UNAVAILABLE",
        "OBSERVATION": "UNAVAILABLE",
    }
    telemetry = {
        "thermal_beta": ep["thermal_inverse_temperature_beta"],
        "nudge": ep["nudge"],
        "step_size": ep["step_size"],
        "weight_decay": ep["weight_decay"],
        "loss_id": ep["loss_id"],
        "loss_definition_sha256": sha256_bytes(LOSS_DEFINITION.encode("utf-8")),
        "loss_target_sha256": artifacts["loss_target"]["sha256"],
        "free_loss_samples_sha256": artifacts["free_loss_samples"]["sha256"],
        "minus_loss_samples_sha256": artifacts["minus_loss_samples"]["sha256"],
        "plus_loss_samples_sha256": artifacts["plus_loss_samples"]["sha256"],
        "nudge_force_definition_sha256": sha256_bytes(NUDGE_FORCE_DEFINITION.encode("utf-8")),
        "minus_nonnudge_inputs_sha256": common_input,
        "plus_nonnudge_inputs_sha256": common_input,
        "free_start_state_sha256": artifacts["free_start"]["sha256"],
        "minus_start_state_sha256": artifacts["minus_start"]["sha256"],
        "plus_start_state_sha256": artifacts["plus_start"]["sha256"],
        "free_terminal_state_sha256": artifacts["free_terminal"]["sha256"],
        "minus_terminal_state_sha256": artifacts["minus_terminal"]["sha256"],
        "plus_terminal_state_sha256": artifacts["plus_terminal"]["sha256"],
        "free_sample_array_sha256": artifacts["free_samples"]["sha256"],
        "minus_sample_array_sha256": artifacts["minus_samples"]["sha256"],
        "plus_sample_array_sha256": artifacts["plus_samples"]["sha256"],
        "sample_count": ep.get("sample_count", freeze["operational_dynamics"]["student"]["ep_samples_per_phase"]),
        "sample_stride": freeze["operational_dynamics"]["student"]["ep_sample_stride_steps"],
        "local_observable_definition_sha256": sha256_bytes(OBSERVABLE_DEFINITION.encode("utf-8")),
        "free_observable_samples_sha256": artifacts["free_observables"]["sha256"],
        "minus_observable_samples_sha256": artifacts["minus_observables"]["sha256"],
        "plus_observable_samples_sha256": artifacts["plus_observables"]["sha256"],
        "measured_contrast_sha256": artifacts["measured_contrast"]["sha256"],
        "measured_contrast_status": "MEASURED",
        "exact_gradient_value_or_null": None,
        "exact_gradient_status": "UNAVAILABLE",
        "exact_gradient_source_sha256_or_null": None,
        "ideal_gain_value_or_null": None,
        "ideal_gain_status": "UNAVAILABLE",
        "ideal_gain_chart_sha256_or_null": None,
        "ideal_innovation_sha256_or_null": None,
        "ideal_innovation_status": "UNAVAILABLE",
        "implemented_direction_sha256": artifacts["implemented_direction"]["sha256"],
        "implemented_direction_status": "MEASURED",
        "nominal_ep_write_sha256": artifacts["nominal_ep_write"]["sha256"],
        "physical_after_sha256": artifacts["physical_after"]["sha256"],
        "device_write_residual_sha256_or_null": None,
        "device_write_residual_norm_or_null": None,
        "device_write_residual_status": "UNAVAILABLE",
        "projection_residual_sha256_or_null": None,
        "projection_residual_norm_or_null": None,
        "projection_residual_status": "UNAVAILABLE",
        "alignment_residual_or_null": None,
        "alignment_residual_status": "UNAVAILABLE",
        "nudge_error_or_null": None,
        "nudge_error_status": "UNAVAILABLE",
        "settle_error_or_null": None,
        "settle_error_status": "UNAVAILABLE",
        "sampling_error_or_null": None,
        "sampling_error_status": "UNAVAILABLE",
        "calibration_error_or_null": None,
        "calibration_error_status": "UNAVAILABLE",
        "observation_error_or_null": None,
        "observation_error_status": "UNAVAILABLE",
        "debt_status_record_sha256": jcs_sha256(debt_status),
        "telemetry_record_sha256": "",
    }
    expected_fields = freeze["learning"]["eight_debt_telemetry"]["required_ep_event_fields"]
    require(set(telemetry) == set(expected_fields), "EP telemetry field set drift")
    preimage = dict(telemetry)
    preimage.pop("telemetry_record_sha256")
    telemetry["telemetry_record_sha256"] = jcs_sha256(preimage)
    telemetry_blob = store.put_blob(jcs_bytes(telemetry) + b"\n", kind="ep-telemetry-jcs")
    require(telemetry_blob["sha256"] == sha256_bytes(jcs_bytes(telemetry) + b"\n"), "telemetry blob seal failure")
    artifacts["free_noise"] = free_noise.blob
    artifacts["signed_noise"] = signed_noise.blob
    return telemetry, telemetry_blob, artifacts


def _hebb_telemetry(
    store: AppendOnlyStore,
    terminal: Any,
    delta: Any,
    training_initial: Any,
    noise: Any,
) -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    artifacts = {
        "training_initial": store_array(store, training_initial, "hebb-training-initial"),
        "terminal": store_array(store, terminal, "hebb-terminal"),
        "delta": store_array(store, delta, "hebb-delta"),
        "noise": noise.blob,
    }
    telemetry = {
        "schema": "two-slot-delay-covariance-v4-hebb-telemetry-v1",
        "training_initial_sha256": artifacts["training_initial"]["sha256"],
        "terminal_state_sha256": artifacts["terminal"]["sha256"],
        "delta_sha256": artifacts["delta"]["sha256"],
        "noise_sha256": artifacts["noise"]["sha256"],
    }
    blob = store.put_blob(jcs_bytes(telemetry) + b"\n", kind="hebb-telemetry-jcs")
    return telemetry, blob, artifacts


def train_semantic_arm(
    unit: int,
    arm: Mapping[str, Any],
    codes: Any,
    shared: Mapping[str, list[Any]],
    bank: ScientificSeedBank,
    store: AppendOnlyStore,
    freeze: Mapping[str, Any],
) -> TrainingComputation:
    import numpy as np

    student = freeze["operational_dynamics"]["student"]
    ep = freeze["learning"]["centered_ep"]
    coupling = np.zeros((32, 32), dtype=np.float64)
    steps: list[TrainingStep] = []
    invalid = False
    for pass_index in range(8):
        for source_index, source in enumerate(LABELS):
            counter = 5 * pass_index + source_index
            scientific_target = FORWARD[source]
            commanded = target_for(arm["teach"], source_index, pass_index, freeze)
            teacher_row = shared["teacher_training_initial"][counter]
            teacher = teacher_transition(source, commanded, teacher_row.array, freeze)
            if arm["teach"] == "PASS_SHUFFLED":
                teacher_valid = (
                    teacher["decoded"] == commanded
                    and teacher["decoded"] != source
                    and teacher["decoded"] != scientific_target
                )
            else:
                teacher_valid = teacher["decoded"] == commanded and teacher["decoded"] != source
            invalid = invalid or not teacher_valid
            scope, owner = arm["seed_scope"], arm["seed_owner"]
            initial_row = bank.draw(seed_row_id(unit, scope, owner, "training_initial", counter))
            initial = initial_row.array.reshape(32)
            k_before = coupling.copy()
            noise_rows: list[Any] = []
            if arm["rule"] == "HEBB":
                noise = bank.draw(seed_row_id(unit, scope, owner, "hebb_langevin", counter))
                noise_rows.append(noise)
                if arm["train_ports"] == "LIVE_LIVE":
                    p_label, l_label = commanded, commanded
                else:
                    p_label, l_label = source, commanded
                terminal, no_samples = student_langevin(
                    initial,
                    coupling,
                    noise.array,
                    dt=student["dt"],
                    beta=student["thermal_inverse_temperature_beta"],
                    clamp_indices=slice(0, 16),
                    clamp_code=codes[0, LABELS.index(p_label)],
                    clamp_strength=student["previous_cue_strength"],
                    secondary_clamp_indices=slice(16, 32),
                    secondary_clamp_code=codes[1, LABELS.index(l_label)],
                    secondary_clamp_strength=student["live_hebb_clamp_strength"],
                )
                require(no_samples.size == 0, "Hebb relax unexpectedly sampled")
                proposal, delta = hebb_update(coupling, terminal, freeze) if teacher_valid else (coupling.copy(), np.zeros_like(coupling))
                telemetry, telemetry_blob, stage = _hebb_telemetry(store, terminal, delta, initial, noise)
            elif arm["rule"] == "CENTERED_EP":
                free_noise = bank.draw(seed_row_id(unit, scope, owner, "ep_free_langevin", counter))
                signed_noise = bank.draw(seed_row_id(unit, scope, owner, "ep_signed_langevin", counter))
                noise_rows.extend((free_noise, signed_noise))
                if arm["train_ports"] == "LIVE_LIVE":
                    p_label = commanded
                else:
                    p_label = source
                target_code = codes[1, LABELS.index(commanded)]
                free_terminal, free_samples = student_langevin(
                    initial,
                    coupling,
                    free_noise.array,
                    dt=student["dt"],
                    beta=student["thermal_inverse_temperature_beta"],
                    clamp_indices=slice(0, 16),
                    clamp_code=codes[0, LABELS.index(p_label)],
                    clamp_strength=student["previous_cue_strength"],
                    burn_in=student["ep_burn_in_steps_per_phase"],
                    sample_count=student["ep_samples_per_phase"],
                    sample_stride=student["ep_sample_stride_steps"],
                )
                minus_terminal, minus_samples = student_langevin(
                    free_terminal.copy(),
                    coupling,
                    signed_noise.array,
                    dt=student["dt"],
                    beta=student["thermal_inverse_temperature_beta"],
                    clamp_indices=slice(0, 16),
                    clamp_code=codes[0, LABELS.index(p_label)],
                    clamp_strength=student["previous_cue_strength"],
                    loss_code=target_code,
                    signed_nudge=ep["nudge"],
                    burn_in=student["ep_burn_in_steps_per_phase"],
                    sample_count=student["ep_samples_per_phase"],
                    sample_stride=student["ep_sample_stride_steps"],
                )
                plus_terminal, plus_samples = student_langevin(
                    free_terminal.copy(),
                    coupling,
                    signed_noise.array,
                    dt=student["dt"],
                    beta=student["thermal_inverse_temperature_beta"],
                    clamp_indices=slice(0, 16),
                    clamp_code=codes[0, LABELS.index(p_label)],
                    clamp_strength=student["previous_cue_strength"],
                    loss_code=target_code,
                    signed_nudge=-ep["nudge"],
                    burn_in=student["ep_burn_in_steps_per_phase"],
                    sample_count=student["ep_samples_per_phase"],
                    sample_stride=student["ep_sample_stride_steps"],
                )
                minus_observables = unordered_observables(minus_samples)
                plus_observables = unordered_observables(plus_samples)
                if teacher_valid:
                    proposal, delta, contrast = ep_update(coupling, minus_observables, plus_observables, freeze)
                else:
                    proposal, delta = coupling.copy(), np.zeros_like(coupling)
                    contrast = np.zeros_like(coupling)
                telemetry, telemetry_blob, stage = _ep_telemetry(
                    store,
                    freeze,
                    target_code=target_code,
                    free_start=initial,
                    free_terminal=free_terminal,
                    free_samples=free_samples,
                    minus_terminal=minus_terminal,
                    minus_samples=minus_samples,
                    plus_terminal=plus_terminal,
                    plus_samples=plus_samples,
                    contrast=contrast,
                    delta=delta,
                    physical_after=proposal,
                    free_noise=free_noise,
                    signed_noise=signed_noise,
                    clamp_code=codes[0, LABELS.index(p_label)],
                    k_before=k_before,
                )
            else:
                raise V4Error(f"unsupported training rule: {arm['rule']}")
            require(exact_reciprocity(proposal), "training proposal violates exact reciprocity")
            coupling = proposal
            steps.append(
                TrainingStep(
                    pass_index,
                    source,
                    scientific_target,
                    commanded,
                    teacher,
                    teacher_valid,
                    teacher_row,
                    initial_row,
                    noise_rows,
                    k_before,
                    delta,
                    coupling.copy(),
                    telemetry,
                    telemetry_blob,
                    stage,
                )
            )
    require(len(steps) == 40, "trained arm did not produce forty ordered opportunities")
    return TrainingComputation(unit, arm["id"], arm["rule"], steps, coupling, invalid)


def materialize_training(
    computation: TrainingComputation,
    arm_id: str,
    store: AppendOnlyStore,
    freeze: Mapping[str, Any],
    *,
    physical_swap: bool,
) -> tuple[list[dict[str, Any]], dict[str, Any], dict[str, Any]]:
    ledger: list[dict[str, Any]] = []
    previous = LEDGER_GENESIS_SHA256
    trace_steps: list[dict[str, Any]] = []
    raw_phase_artifacts: list[dict[str, Any]] = []
    required = freeze["write_ledger"]["required_per_event"]
    beta = freeze["operational_dynamics"]["student"]["thermal_inverse_temperature_beta"]
    for ordinal, step in enumerate(computation.steps):
        raw_before = slot_swap_matrix(step.k_before) if physical_swap else step.k_before
        raw_delta = slot_swap_matrix(step.delta) if physical_swap else step.delta
        raw_after = slot_swap_matrix(step.k_after) if physical_swap else step.k_after
        descriptors = {
            "K_before_raw": store_array(store, raw_before, "write-K-before-raw"),
            "K_before_canonical": store_array(store, step.k_before, "write-K-before-canonical"),
            "delta_raw": store_array(store, raw_delta, "write-delta-raw"),
            "delta_canonical": store_array(store, step.delta, "write-delta-canonical"),
            "K_after_raw": store_array(store, raw_after, "write-K-after-raw"),
            "K_after_canonical": store_array(store, step.k_after, "write-K-after-canonical"),
            "teacher_before": store_array(store, step.teacher["before"], "teacher-training-before"),
            "teacher_after": store_array(store, step.teacher["after"], "teacher-training-after"),
        }
        rng_rows = [step.teacher_row, step.training_initial_row, *step.noise_rows]
        state_before = {row.row_id: row.state_before_sha256 for row in rng_rows}
        state_after = {row.row_id: row.state_after_sha256 for row in rng_rows}
        event = {
            "write_id": f"{computation.unit_id}/{arm_id}/{WRITE_STAGE}/{step.pass_index}/{step.source}",
            "unit_id": computation.unit_id,
            "arm_id": arm_id,
            "stage": WRITE_STAGE,
            "pass": step.pass_index,
            "source_label": step.source,
            "scientific_forward_target": step.scientific_target,
            "commanded_teacher_target": step.commanded_target,
            "decoded_post_release_target": step.teacher["decoded"],
            "teacher_valid": step.teacher_valid,
            "teacher_validation_predicate_sha256": sha256_bytes(
                TEACHER_PREDICATES[
                    "PASS_SHUFFLED" if "TIME_SHUFFLE" in arm_id else "REV" if "REV" in arm_id else "FWD"
                ].encode("utf-8")
            ),
            "seed_manifest_sha256": freeze["seed_contract"]["manifest"]["sha256"],
            "rng_manifest_row_ids": [row.row_id for row in rng_rows],
            "rng_state_before_sha256_by_role": state_before,
            "rng_state_after_sha256_by_role": state_after,
            "thermal_beta_or_null": beta,
            "nudge_or_null": freeze["learning"]["centered_ep"]["nudge"] if computation.rule == "CENTERED_EP" else None,
            "step_size": freeze["learning"]["centered_ep" if computation.rule == "CENTERED_EP" else "hebb"]["step_size"],
            "loss_id_or_null": freeze["learning"]["centered_ep"]["loss_id"] if computation.rule == "CENTERED_EP" else None,
            "loss_definition_sha256_or_null": sha256_bytes(LOSS_DEFINITION.encode("utf-8")) if computation.rule == "CENTERED_EP" else None,
            "telemetry_record_sha256": step.telemetry["telemetry_record_sha256"] if computation.rule == "CENTERED_EP" else step.telemetry_blob["sha256"],
            "K_before_raw_sha256": descriptors["K_before_raw"]["sha256"],
            "K_before_canonical_sha256": descriptors["K_before_canonical"]["sha256"],
            "delta_raw_sha256": descriptors["delta_raw"]["sha256"],
            "delta_canonical_sha256": descriptors["delta_canonical"]["sha256"],
            "K_after_raw_sha256": descriptors["K_after_raw"]["sha256"],
            "K_after_canonical_sha256": descriptors["K_after_canonical"]["sha256"],
            "reciprocity_exact": exact_reciprocity(raw_after),
            "write_applied": step.teacher_valid,
            "previous_event_sha256": previous,
            "event_sha256": "",
        }
        require(set(event) == set(required), "write-event field set drift")
        event_preimage = dict(event)
        event_preimage.pop("event_sha256")
        event["event_sha256"] = jcs_sha256(event_preimage)
        previous = event["event_sha256"]
        ledger.append(event)
        trace_steps.append(
            {
                "ordinal": ordinal,
                "source": step.source,
                "scientific_target": step.scientific_target,
                "commanded_target": step.commanded_target,
                "teacher_decoded": step.teacher["decoded"],
                "teacher_valid": step.teacher_valid,
                "rng_manifest_row_ids": [row.row_id for row in rng_rows],
                "telemetry_record_sha256": event["telemetry_record_sha256"],
                "delta_canonical_sha256": event["delta_canonical_sha256"],
                "K_after_canonical_sha256": event["K_after_canonical_sha256"],
            }
        )
        raw_phase_artifacts.append(
            {
                "ordinal": ordinal,
                **descriptors,
                "canonical_stage_artifacts": step.stage_artifacts,
                "physical_stage_artifacts": materialize_physical_stage_artifacts(
                    store,
                    step.stage_artifacts,
                    physical_swap=physical_swap,
                ),
                "physical_swap": physical_swap,
                "telemetry": step.telemetry_blob,
            }
        )
    final_raw = slot_swap_matrix(computation.final_canonical) if physical_swap else computation.final_canonical
    artifact = {
        "physical_matrix": store_array(store, final_raw, "learned-matrix-physical"),
        "canonical_matrix": store_array(store, computation.final_canonical, "learned-matrix-canonical"),
        "physical_swap": physical_swap,
        "source_semantic_arm_id": computation.semantic_arm_id,
    }
    trace = {"training_steps": trace_steps, "final_canonical_matrix_sha256": artifact["canonical_matrix"]["sha256"]}
    return ledger, artifact, {"canonical_training_trace": trace, "raw_stage_artifacts": raw_phase_artifacts}


def evaluate_arm(
    unit: int,
    arm: Mapping[str, Any],
    coupling: Any,
    codes: Any,
    shared: Mapping[str, list[Any]],
    store: AppendOnlyStore,
    freeze: Mapping[str, Any],
) -> tuple[list[dict[str, Any]], float, float]:
    import numpy as np

    student = freeze["operational_dynamics"]["student"]
    records: list[dict[str, Any]] = []
    forward_correct = 0
    reverse_correct = 0
    for counter in range(50):
        source_index, query_replica = divmod(counter, 10)
        source = LABELS[source_index]
        presented = CUE_PERM[source] if arm["read_ports"] == "CUE_PERM_ONLY" else source
        initial_row = shared["query_student_initial"][counter]
        noise_row = shared["query_student_langevin"][counter]
        teacher_row = shared["teacher_query_initial"][counter]
        initial = initial_row.array.reshape(32)
        if arm["read_ports"] == "SWAPPED":
            clamp_slice, read_slice = slice(16, 32), slice(0, 16)
            clamp_code = codes[1, LABELS.index(presented)]
            read_codes = codes[0]
        else:
            clamp_slice, read_slice = slice(0, 16), slice(16, 32)
            clamp_code = codes[0, LABELS.index(presented)]
            read_codes = codes[1]
        terminal, no_samples = student_langevin(
            initial,
            coupling,
            noise_row.array,
            dt=student["dt"],
            beta=student["thermal_inverse_temperature_beta"],
            clamp_indices=clamp_slice,
            clamp_code=clamp_code,
            clamp_strength=student["previous_cue_strength"],
        )
        require(no_samples.size == 0, "query unexpectedly sampled")
        decoded, tie, scores = decode_slot(terminal[read_slice], read_codes)
        teacher = teacher_transition(source, None if decoded == UNLABELED else decoded, teacher_row.array, freeze)
        delivered = decoded != UNLABELED and teacher["decoded"] == decoded
        f_correct = bool(delivered and teacher["decoded"] == FORWARD[source])
        r_correct = bool(delivered and teacher["decoded"] == REVERSE[source])
        forward_correct += int(f_correct)
        reverse_correct += int(r_correct)
        terminal_artifact = store_array(store, terminal, "query-student-terminal")
        artifacts = {
            "student_initial_canonical": initial_row.blob,
            "student_initial_raw": initial_row.blob,
            "student_noise_canonical": noise_row.blob,
            "student_noise_raw": noise_row.blob,
            "student_terminal_canonical": terminal_artifact,
            "student_terminal_raw": terminal_artifact,
            "teacher_before": store_array(store, teacher["before"], "query-teacher-before"),
            "teacher_after": store_array(store, teacher["after"], "query-teacher-after"),
            "physical_coordinate_map": "identity",
        }
        records.append(
            {
                "counter": counter,
                "source_label": source,
                "query_replica": query_replica,
                "presented_cue": presented,
                "scored_forward_target": FORWARD[source],
                "scored_reverse_target": REVERSE[source],
                "decoded_label": decoded,
                "tie": tie,
                "scores": scores,
                "teacher_command": None if decoded == UNLABELED else decoded,
                "teacher_decoded": teacher["decoded"],
                "delivered": delivered,
                "forward_correct": f_correct,
                "reverse_correct": r_correct,
                "rng_manifest_row_ids": [initial_row.row_id, noise_row.row_id, teacher_row.row_id],
                "student_initial_sha256": initial_row.blob["sha256"],
                "student_noise_sha256": noise_row.blob["sha256"],
                "teacher_initial_noise_sha256": teacher_row.blob["sha256"],
                "artifacts": artifacts,
            }
        )
    return records, forward_correct / 50.0, reverse_correct / 50.0


def execute_scientific(
    authorization_path: Path,
    authorization_sha256: str,
    out_dir: Path,
) -> dict[str, Any]:
    authorization = validate_authorization(
        authorization_path,
        authorization_sha256,
        expected_output=out_dir,
        verify_runtime_environment=True,
    )
    static = validate_static_contract(hostile=True)
    freeze = static["freeze"]
    seed_plan = validate_scientific_seed_plan(freeze)
    lease = consume_lease(authorization)
    store = AppendOnlyStore(authorization.output_path, authorization.value["bindings"]["max_output_bytes"])
    publish_no_replace(
        store.root / "execution-start.json",
        jcs_bytes(
            {
                "schema": "two-slot-delay-covariance-v4-execution-start-v1",
                "started_at_utc": utc_now_text(),
                "authorization_sha256": authorization.sha256,
                "lease_consumption_sha256": lease["sha256"],
                "freeze_sha256": authorization.value["bindings"]["freeze_sha256"],
                "manifest_sha256": authorization.value["bindings"]["seed_manifest_sha256"],
                "runner_seed_plan_rows": seed_plan["planned_rows"],
                "runner_seed_plan_sha256": seed_plan["planned_row_ids_sha256"],
                "hostile_contract_mutants_rejected": static["hostile_mutants_rejected"],
                "credit": False,
            }
        )
        + b"\n",
    )
    bank = ScientificSeedBank(authorization, lease, store)
    arms = arm_by_id(freeze)
    unit_chunk_refs: list[dict[str, Any]] = []
    for unit in freeze["seed_contract"]["unit_ids"]:
        shared = preload_unit_shared(unit, bank)
        offsets = [float(row.array[0]) for row in shared["code_offset"]]
        codes = codebook_from_offsets(offsets)
        codes_blob = store_array(store, codes, "unit-codebook")
        computations: dict[str, TrainingComputation] = {}
        # Covariance pairs are computed exactly once in logical coordinates.
        for arm_id in SEMANTIC_TRAINING_ARMS:
            computations[arm_id] = train_semantic_arm(unit, arms[arm_id], codes, shared, bank, store, freeze)
        materialized: dict[str, dict[str, Any]] = {}
        for arm_id in TRAINED_ARMS:
            source_id = {
                "V4_H_SIMULTANEOUS": "V4_H_FWD",
                "V4_E_SIMULTANEOUS": "V4_E_FWD",
            }.get(arm_id, arm_id)
            swapped = arm_id in {"V4_H_SIMULTANEOUS", "V4_E_SIMULTANEOUS", "V4_H_TRAIN_ONLY", "V4_E_TRAIN_ONLY"}
            ledger, artifact, trace = materialize_training(computations[source_id], arm_id, store, freeze, physical_swap=swapped)
            materialized[arm_id] = {"ledger": ledger, "artifact": artifact, "trace": trace}
        # Copy and zero artifacts have exactly zero training writes.
        for arm_id, source in (
            ("V4_H_READ_ONLY", "V4_H_FWD"),
            ("V4_E_READ_ONLY", "V4_E_FWD"),
            ("V4_H_CUE_PERM", "V4_H_FWD"),
            ("V4_E_CUE_PERM", "V4_E_FWD"),
        ):
            source_artifact = materialized[source]["artifact"]
            materialized[arm_id] = {
                "ledger": [],
                "artifact": {
                    "physical_matrix": source_artifact["physical_matrix"],
                    "canonical_matrix": source_artifact["canonical_matrix"],
                    "physical_swap": False,
                    "copied_from": source,
                },
                "trace": {"copied_from": source, "source_canonical_sha256": source_artifact["canonical_matrix"]["sha256"]},
            }
        import numpy as np

        zero = np.zeros((32, 32), dtype=np.float64)
        zero_blob = store_array(store, zero, "zero-matrix")
        materialized["V4_NO_WRITE"] = {
            "ledger": [],
            "artifact": {"physical_matrix": zero_blob, "canonical_matrix": zero_blob, "physical_swap": False, "zero_matrix": True},
            "trace": {"zero_matrix_sha256": zero_blob["sha256"]},
        }
        query_cache: dict[str, tuple[list[dict[str, Any]], float, float]] = {}
        for arm_id in SCORED_ARMS:
            if arm_id in {"V4_H_SIMULTANEOUS", "V4_E_SIMULTANEOUS"}:
                base_id = "V4_H_FWD" if arm_id.startswith("V4_H") else "V4_E_FWD"
                base_records, forward_fidelity, reverse_fidelity = query_cache[base_id]
                queries = simultaneous_query_records(base_records, store)
                execution_mode = "exact_slot_permutation_of_covariance_base"
            else:
                artifact = materialized[arm_id]["artifact"]
                raw_matrix = _load_matrix_for_execution(store.root, artifact["physical_matrix"])
                queries, forward_fidelity, reverse_fidelity = evaluate_arm(
                    unit, arms[arm_id], raw_matrix, codes, shared, store, freeze
                )
                query_cache[arm_id] = (queries, forward_fidelity, reverse_fidelity)
                execution_mode = "direct"
            witness = None
            if arm_id in {"V4_H_FWD", "V4_E_FWD"}:
                canonical_matrix = _load_matrix_for_execution(store.root, materialized[arm_id]["artifact"]["canonical_matrix"])
                witness = adjoint_witness(canonical_matrix, codes)
            canonical_trace = {
                **materialized[arm_id]["trace"].get("canonical_training_trace", materialized[arm_id]["trace"]),
                "queries": [
                    {
                        "counter": record["counter"],
                        "source_label": record["source_label"],
                        "presented_cue": record["presented_cue"],
                        "decoded_label": record["decoded_label"],
                        "tie": record["tie"],
                        "teacher_decoded": record["teacher_decoded"],
                        "delivered": record["delivered"],
                        "rng_manifest_row_ids": record["rng_manifest_row_ids"],
                        "student_initial_canonical_sha256": record["artifacts"]["student_initial_canonical"]["sha256"],
                        "student_noise_canonical_sha256": record["artifacts"]["student_noise_canonical"]["sha256"],
                        "student_terminal_canonical_sha256": record["artifacts"]["student_terminal_canonical"]["sha256"],
                        "teacher_command": record["teacher_command"],
                    }
                    for record in queries
                ],
            }
            training_global_swap = arms[arm_id]["train_ports"] == "SWAPPED"
            evaluation_global_swap = arm_id in {"V4_H_SIMULTANEOUS", "V4_E_SIMULTANEOUS"}
            swapped_codes_blob = (
                store_array(store, codes[::-1].copy(), "unit-codebook-physical-swapped")
                if training_global_swap or evaluation_global_swap
                else codes_blob
            )
            body = {
                "kind": "unit-arm",
                "unit_id": unit,
                "arm_id": arm_id,
                "rule": arms[arm_id]["rule"],
                "role": arms[arm_id]["role"],
                "execution_mode": execution_mode,
                "codebook": {
                    "canonical": codes_blob,
                    "training_raw": swapped_codes_blob if training_global_swap else codes_blob,
                    "evaluation_raw": swapped_codes_blob if evaluation_global_swap else codes_blob,
                    "training_global_swap": training_global_swap,
                    "evaluation_global_swap": evaluation_global_swap,
                },
                "artifact": materialized[arm_id]["artifact"],
                "training_ledger": materialized[arm_id]["ledger"],
                "training_raw_artifacts": materialized[arm_id]["trace"].get("raw_stage_artifacts", []),
                "queries": queries,
                "forward_fidelity": forward_fidelity,
                "reverse_fidelity": reverse_fidelity,
                "adjoint_witness": witness,
                "canonical_complete_trace_sha256": jcs_sha256(canonical_trace),
                "canonical_complete_trace": canonical_trace,
                "claim_ceiling": "finite_five_label_toy_only_no_credit",
            }
            reference = store.append_chunk(body)
            unit_chunk_refs.append({"unit_id": unit, "arm_id": arm_id, **reference})
    # Bootstrap streams are frozen scientific rows too.  Materialize every one
    # exactly once after all unit trajectories are sealed; the independent
    # validator alone interprets these arrays as resample indices.
    bootstrap_rows: list[dict[str, Any]] = []
    for comparison_id in freeze["statistics"]["bootstrap_comparison_ids"]:
        draw = bank.draw(
            seed_row_id("ALL", "COMPARISON", comparison_id, "unit_bootstrap", 0)
        )
        bootstrap_rows.append(
            {
                "comparison_id": comparison_id,
                "row_id": draw.row_id,
                "array": draw.blob,
                "state_before_sha256": draw.state_before_sha256,
                "state_after_sha256": draw.state_after_sha256,
            }
        )
    bank.assert_complete()
    seed_refs: list[dict[str, Any]] = []
    for batch in bank.consumption_chunks():
        seed_refs.append(store.append_chunk({"kind": "seed-consumption", "receipts": batch}))
    sealed_chunk_index = store.seal_index()
    raw_index = {
        "schema": "two-slot-delay-covariance-v4-raw-index-v1",
        "authorization_sha256": authorization.sha256,
        "unit_arm_chunks": unit_chunk_refs,
        "seed_consumption_chunks": seed_refs,
        "bootstrap_rows": bootstrap_rows,
        "chunk_count": store.sequence,
        "final_chunk_index_sha256": store.previous_index_sha256,
        "sealed_chunk_index": sealed_chunk_index,
        "seed_rows_consumed": len(bank.consumed),
        "seed_manifest_sha256": static["manifest_sha256"],
        "credit": False,
    }
    publish_no_replace(store.root / "raw-index.json", jcs_bytes(raw_index) + b"\n")
    # The independent validator computes statistics, rejects the two frozen
    # result sentinels, publishes results/manifest, and seals COMPLETE.
    from validate_results import validate_and_finalize

    return validate_and_finalize(
        store.root,
        authorization_path=authorization.path,
        authorization_sha256=authorization.sha256,
        finalize=True,
    )


def _load_matrix_for_execution(root: Path, descriptor: Mapping[str, Any]) -> Any:
    import numpy as np
    from common import parse_f64le, verify_blob

    payload = verify_blob(root, descriptor)
    shape, raw = parse_f64le(payload)
    require(shape == (32, 32), "matrix artifact shape mismatch")
    return np.frombuffer(raw, dtype="<f8").reshape(shape).copy()


RUNTIME_HOSTILE_ATTACK_IDS = (
    "duplicate-json-key",
    "nonfinite-json-token",
    "inexact-jcs-integer",
    "negative-zero-jcs",
    "negative-zero-f64",
    "nonfinite-f64",
    "truncated-f64-envelope",
    "truncated-i64-envelope",
    "path-traversal",
    "nonnormalized-path",
    "no-replace-collision",
    "output-quota-overrun",
    "append-after-seal",
    "reserved-chunk-field",
    "hardlinked-blob",
    "unauthorized-scientific-seed-bank",
    "synthetic-seed-reuse",
    "oversized-synthetic-draw",
    "incomplete-write-sentinel",
    "one-ulp-asymmetry-sentinel",
)


def synthetic_custody_hostile_self_test(freeze: Mapping[str, Any]) -> dict[str, Any]:
    """Exercise runtime/custody rejection paths without opening scientific seeds."""

    import numpy as np
    from validate_results import ledger_defect_code

    rejected: list[str] = []

    def must_reject(attack_id: str, attack: Any) -> None:
        try:
            attack()
        except V4Error:
            rejected.append(attack_id)
        else:
            raise V4Error(f"synthetic hostile attack survived: {attack_id}")

    must_reject(
        "duplicate-json-key",
        lambda: parse_json_bytes(b'{"same":1,"same":2}', "synthetic duplicate-key mutant"),
    )
    must_reject(
        "nonfinite-json-token",
        lambda: parse_json_bytes(b'{"value":NaN}', "synthetic nonfinite mutant"),
    )
    must_reject("inexact-jcs-integer", lambda: jcs_bytes(2**53))
    must_reject("negative-zero-jcs", lambda: jcs_bytes(-0.0))
    must_reject(
        "negative-zero-f64",
        lambda: f64le_bytes(np.asarray([-0.0], dtype=np.float64)),
    )
    must_reject(
        "nonfinite-f64",
        lambda: f64le_bytes(np.asarray([np.inf], dtype=np.float64)),
    )
    f64_payload = f64le_bytes(np.asarray([1.0], dtype=np.float64))
    must_reject("truncated-f64-envelope", lambda: parse_f64le(f64_payload[:-1]))
    must_reject("truncated-i64-envelope", lambda: parse_i64le(b"I64LEv1\0"))

    with tempfile.TemporaryDirectory(prefix="v4-synthetic-hostile-") as temporary:
        root = Path(temporary).resolve()
        must_reject(
            "path-traversal",
            lambda: strict_relative_path(root, "../escape", "synthetic path mutant"),
        )
        must_reject(
            "nonnormalized-path",
            lambda: strict_relative_path(root, "nested//alias", "synthetic path mutant"),
        )

        publication = root / "no-replace.bin"
        publish_no_replace(publication, b"first")
        must_reject("no-replace-collision", lambda: publish_no_replace(publication, b"second"))

        quota = AppendOnlyStore(root / "synthetic-quota", 1)
        must_reject("output-quota-overrun", lambda: quota.put_blob(b"12", kind="synthetic-quota"))

        sealed = AppendOnlyStore(root / "synthetic-sealed", 1024 * 1024)
        sealed.append_chunk({"kind": "synthetic-before-seal"})
        sealed.seal_index()
        must_reject("append-after-seal", lambda: sealed.append_chunk({"kind": "synthetic-after-seal"}))

        reserved = AppendOnlyStore(root / "synthetic-reserved", 1024 * 1024)
        must_reject(
            "reserved-chunk-field",
            lambda: reserved.append_chunk({"kind": "synthetic", "sequence": 17}),
        )

        hardlinked = AppendOnlyStore(root / "synthetic-hardlink", 1024 * 1024)
        descriptor = hardlinked.put_blob(b"hardlink-mutant", kind="synthetic-hardlink")
        source = hardlinked.root / descriptor["path"]
        os.link(source, hardlinked.root / "hardlink-alias.bin")
        must_reject("hardlinked-blob", lambda: verify_blob(hardlinked.root, descriptor))

        unauthorized = AppendOnlyStore(root / "synthetic-no-authority", 1024 * 1024)
        must_reject(
            "unauthorized-scientific-seed-bank",
            lambda: ScientificSeedBank(None, {}, unauthorized),  # type: ignore[arg-type]
        )

        synthetic = SyntheticSeedBank(
            AppendOnlyStore(root / "synthetic-reuse", 1024 * 1024)
        )
        synthetic.draw("reuse", 0, 1, "normal")
        must_reject("synthetic-seed-reuse", lambda: synthetic.draw("reuse", 0, 1, "normal"))
        must_reject(
            "oversized-synthetic-draw",
            lambda: synthetic.draw("oversized", 1, 4097, "normal"),
        )

        sentinel_chunk = {"training_ledger": [], "training_raw_artifacts": []}
        defect = ledger_defect_code(
            root,
            0,
            "V4_H_FWD",
            sentinel_chunk,
            freeze,
            {},
            sentinel_mode=True,
        )
        require(defect == "INVALID-WRITE-SENTINEL", "incomplete-write sentinel survived")
        rejected.append("incomplete-write-sentinel")

        asymmetric = np.zeros((32, 32), dtype=np.float64)
        asymmetric[0, 16] = np.nextafter(asymmetric[0, 16], np.inf)
        require(not exact_reciprocity(asymmetric), "one-ulp asymmetry sentinel survived")
        rejected.append("one-ulp-asymmetry-sentinel")

    require(tuple(rejected) == RUNTIME_HOSTILE_ATTACK_IDS, "runtime hostile census/order drifted")
    return {
        "runtime_hostile_attacks_rejected": len(rejected),
        "runtime_hostile_attack_ids": rejected,
        "scientific_seed_instantiated": False,
        "scientific_unit_ids": [],
    }


def synthetic_self_test(out_dir: Path) -> dict[str, Any]:
    """Exercise mechanics and custody on tiny disposable streams only."""

    require("synthetic" in out_dir.name.lower(), "synthetic output name must say synthetic")
    static = validate_static_contract(hostile=True)
    seed_plan = validate_scientific_seed_plan(static["freeze"])
    custody = synthetic_custody_hostile_self_test(static["freeze"])
    store = AppendOnlyStore(out_dir.resolve(strict=False), 64 * 1024 * 1024)
    bank = SyntheticSeedBank(store)
    offsets = [float(bank.draw("code_offset", index, 1, "uniform").array[0]) for index in range(10)]
    codes = codebook_from_offsets(offsets)
    normal = bank.draw("normal", 0, 32 * 12, "normal")
    uniform = bank.draw("uniform", 0, 32, "uniform")
    import numpy as np

    zero = np.zeros((32, 32), dtype=np.float64)
    terminal, samples = student_langevin(
        uniform.array,
        zero,
        normal.array,
        dt=0.01,
        beta=20.0,
        clamp_indices=slice(0, 16),
        clamp_code=codes[0, 0],
        clamp_strength=6.0,
    )
    require(samples.size == 0, "synthetic schedule produced samples")
    proposal, delta = hebb_update(zero, terminal, static["freeze"])
    require(exact_reciprocity(proposal), "synthetic Hebb update broke reciprocity")
    swapped = slot_swap_matrix(proposal)
    require(np.array_equal(slot_swap_matrix(swapped), proposal), "slot permutation is not involutive")
    chunk = store.append_chunk(
        {
            "kind": "synthetic-self-test",
            "scientific_seed_instantiated": False,
            "scientific_unit_ids": [],
            "hostile_contract_mutants_rejected": static["hostile_mutants_rejected"],
            "runtime_hostile_attacks_rejected": custody["runtime_hostile_attacks_rejected"],
            "runtime_hostile_attack_ids": custody["runtime_hostile_attack_ids"],
            "codebook": store_array(store, codes, "synthetic-codebook"),
            "terminal": store_array(store, terminal, "synthetic-terminal"),
            "proposal": store_array(store, proposal, "synthetic-proposal"),
            "delta": store_array(store, delta, "synthetic-delta"),
        }
    )
    sealed_chunk_index = store.seal_index()
    result = {
        "schema": "two-slot-delay-covariance-v4-synthetic-self-test-v1",
        "status": "PASS",
        "scientific_execution_performed": False,
        "scientific_seed_instantiated": False,
        "scientific_unit_ids": [],
        "synthetic_namespace": bank.namespace,
        "hostile_contract_mutants_rejected": 36,
        "runtime_hostile_attacks_rejected": custody["runtime_hostile_attacks_rejected"],
        "runtime_hostile_attack_ids": custody["runtime_hostile_attack_ids"],
        "runner_seed_plan_rows": seed_plan["planned_rows"],
        "runner_seed_plan_sha256": seed_plan["planned_row_ids_sha256"],
        "sealed_chunk_index": sealed_chunk_index,
        "chunk": chunk,
    }
    publish_no_replace(store.root / "synthetic-results.json", jcs_bytes(result) + b"\n")
    return result


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--scientific", action="store_true")
    mode.add_argument("--synthetic-self-test", action="store_true")
    parser.add_argument("--authorization", type=Path)
    parser.add_argument("--authorization-sha256")
    parser.add_argument("--out-dir", required=True, type=Path)
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        if args.scientific:
            require(args.authorization is not None, "--scientific requires --authorization")
            require(args.authorization_sha256 is not None, "--scientific requires --authorization-sha256")
            require(args.out_dir.is_absolute(), "scientific --out-dir must be absolute and match authorization")
            result = execute_scientific(
                args.authorization,
                args.authorization_sha256,
                args.out_dir,
            )
        else:
            require(args.authorization is None and args.authorization_sha256 is None, "synthetic mode rejects authorization inputs")
            require(args.out_dir.is_absolute(), "synthetic --out-dir must be absolute")
            result = synthetic_self_test(args.out_dir)
        print(jcs_bytes(result).decode("utf-8"))
        return 0
    except V4Error as exc:
        print(
            jcs_bytes(
                {
                    "schema": "two-slot-delay-covariance-v4-preflight-failure-v1",
                    "status": "REJECTED",
                    "reason": str(exc),
                    "scientific_credit": False,
                }
            ).decode("utf-8"),
            file=sys.stderr,
        )
        return 2


if __name__ == "__main__":
    raise SystemExit(main())

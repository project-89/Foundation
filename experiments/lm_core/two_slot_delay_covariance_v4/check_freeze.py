#!/usr/bin/env python3
"""Static validator and seed-manifest builder for the V4 draft.

This program never imports or runs the oscillator implementation.  Its emit mode expands only the
hash-derived logical seed ledger; its default mode is read-only and validates the frozen design,
prose seams, and byte-exact seed manifest.
"""

from __future__ import annotations

import argparse
import copy
import hashlib
import json
from pathlib import Path
from typing import Any, Iterable


ROOT = Path(__file__).resolve().parents[3]
FREEZE = ROOT / "docs/TWO_SLOT_DELAY_COVARIANCE_V4_FREEZE_DRAFT_2026-08-20.json"
PREREG = ROOT / "docs/TWO_SLOT_DELAY_COVARIANCE_V4_PREREG_DRAFT_2026-08-20.md"
LEAN = ROOT / "Foundation/Rung0_Substrate/CenteredEPRefinesTwoSlotProtectedUpdate.lean"
SEED_ROW_SCHEMA = "two-slot-delay-covariance-v4-seed-row-v1"
SEED_PREFIX = "two-slot-delay-covariance-v4-seed-v2"

EXPECTED_EP_EVENT_FIELDS = [
    "thermal_beta",
    "nudge",
    "step_size",
    "weight_decay",
    "loss_id",
    "loss_definition_sha256",
    "loss_target_sha256",
    "free_loss_samples_sha256",
    "minus_loss_samples_sha256",
    "plus_loss_samples_sha256",
    "nudge_force_definition_sha256",
    "minus_nonnudge_inputs_sha256",
    "plus_nonnudge_inputs_sha256",
    "free_start_state_sha256",
    "minus_start_state_sha256",
    "plus_start_state_sha256",
    "free_terminal_state_sha256",
    "minus_terminal_state_sha256",
    "plus_terminal_state_sha256",
    "free_sample_array_sha256",
    "minus_sample_array_sha256",
    "plus_sample_array_sha256",
    "sample_count",
    "sample_stride",
    "local_observable_definition_sha256",
    "free_observable_samples_sha256",
    "minus_observable_samples_sha256",
    "plus_observable_samples_sha256",
    "measured_contrast_sha256",
    "measured_contrast_status",
    "exact_gradient_value_or_null",
    "exact_gradient_status",
    "exact_gradient_source_sha256_or_null",
    "ideal_gain_value_or_null",
    "ideal_gain_status",
    "ideal_gain_chart_sha256_or_null",
    "ideal_innovation_sha256_or_null",
    "ideal_innovation_status",
    "implemented_direction_sha256",
    "implemented_direction_status",
    "nominal_ep_write_sha256",
    "physical_after_sha256",
    "device_write_residual_sha256_or_null",
    "device_write_residual_norm_or_null",
    "device_write_residual_status",
    "projection_residual_sha256_or_null",
    "projection_residual_norm_or_null",
    "projection_residual_status",
    "alignment_residual_or_null",
    "alignment_residual_status",
    "nudge_error_or_null",
    "nudge_error_status",
    "settle_error_or_null",
    "settle_error_status",
    "sampling_error_or_null",
    "sampling_error_status",
    "calibration_error_or_null",
    "calibration_error_status",
    "observation_error_or_null",
    "observation_error_status",
    "debt_status_record_sha256",
    "telemetry_record_sha256",
]

LEDGER_GENESIS_PREIMAGE = b"two-slot-delay-covariance-v4-ledger-genesis-v1\0"
EXPECTED_LEDGER_GENESIS_SHA256 = "84b4a8371e4f08eb8a7f21c3a1dd38dae9bad0c87dae2927405e0af1bc0784ab"
EXPECTED_CUE_PERMUTATION = {
    "map": {"-2": -1, "-1": -2, "0": 1, "1": 2, "2": 0},
    "properties_required": [
        "bijection on labels_in_order",
        "no fixed point",
        "not an automorphism of the directed forward cycle: cue_perm(forward_map(w)) != forward_map(cue_perm(w)) for at least one w",
    ],
    "retained_source": "w=labels_in_order[source_index]; source_index, query counter, scientific source, and scored target remain keyed to w",
    "presented_cue": "cue_perm(w) is clamped into logical P",
    "scored_target": "forward_map(w), not forward_map(cue_perm(w))",
    "query_equation": "for source_index i and query_replica q: (retained_source,presented_P,scored_target)=(labels_in_order[i],cue_perm(labels_in_order[i]),forward_map(labels_in_order[i]))",
    "mutation": "evaluation cue only; learned matrix, candidate codes, decoded label, score map, and actuation remain unchanged",
}
EXPECTED_LIVE_LIVE = {
    "source": "w=labels_in_order[source_index]",
    "scientific_forward_target": "y=forward_map(w)",
    "normal_slot_equation": "(P_label,L_label)=(w,y)",
    "live_live_slot_equation": "(P_label,L_label)=(y,y)",
    "teacher_equation": "command and validate the teacher transition w->y before the write",
    "query_and_score_equation": "query remains normal: clamp w at P, read L, and score against y=forward_map(w)",
}
EXPECTED_COUNTER_BINDINGS = {
    "coordinate_domains": "source_index i in 0..4 with w=labels_in_order[i]; pass p in 0..7; query_replica q in 0..9; slot_index s(P)=0 and s(L)=1",
    "code_offset": "counter=5*s+i",
    "teacher_training_initial": "counter=5*p+i",
    "training_initial": "counter=5*p+i",
    "hebb_langevin": "counter=5*p+i",
    "ep_free_langevin": "counter=5*p+i",
    "ep_signed_langevin": "counter=5*p+i",
    "teacher_query_initial": "counter=10*i+q",
    "query_student_initial": "counter=10*i+q",
    "query_student_langevin": "counter=10*i+q",
    "unit_bootstrap": "counter=0; unit='ALL'; owner=comparison_id from statistics.bootstrap_comparison_ids",
    "bijection_rule": "each formula is a bijection from its frozen coordinate product onto that role's half-open counter interval; no alternate counter derivation is allowed",
}
EXPECTED_TELEMETRY_RECORD_HASH = {
    "stored_field": "telemetry_record_sha256",
    "preimage_source": "the exact object whose field-name set is learning.eight_debt_telemetry.required_ep_event_fields",
    "omitted_fields": ["telemetry_record_sha256"],
    "omission_rule": "omit telemetry_record_sha256 before canonicalization; null, empty-string, zero, or fixed-point placeholders are forbidden",
    "equation": "telemetry_record_sha256=SHA256(RFC8785(telemetry_record without telemetry_record_sha256))",
}
EXPECTED_WRITE_EVENT_HASH = {
    "stored_field": "event_sha256",
    "preimage_source": "the exact object whose field-name set is write_ledger.required_per_event",
    "omitted_fields": ["event_sha256"],
    "included_chain_field": "previous_event_sha256",
    "omission_rule": "omit event_sha256 before canonicalization; null, empty-string, zero, or fixed-point placeholders are forbidden",
    "equation": "event_sha256=SHA256(RFC8785(write event without event_sha256))",
}
EXPECTED_LEDGER_HASH_CHAIN = {
    "partition": "one independent chain for each ordered (unit_id,arm_id) with arm_id in trained_arm_ids",
    "event_order": "ordinal=5*pass+source_index, with pass in 0..7 and source_label=labels_in_order[source_index] for source_index in 0..4",
    "genesis_preimage": "UTF8('two-slot-delay-covariance-v4-ledger-genesis-v1\\0'), including exactly one terminal NUL byte",
    "genesis_sha256": EXPECTED_LEDGER_GENESIS_SHA256,
    "first_link": "the ordinal-0 event has previous_event_sha256 equal to genesis_sha256",
    "successor_link": "for ordinal n in 1..39, previous_event_sha256 equals event_sha256 of ordinal n-1",
    "event_hash_binding": "event_sha256 is computed by canonical_hashing.write_event_hash",
}

# Filled from the reviewed v2 nested contract.  Keeping these values in executable source means a
# mutant cannot bless itself merely by rewriting the JSON's adjacent seal table.
EXPECTED_CONTRACT_SEALS: dict[str, str] = {
    "/adjoint_witness": "9d3fdf09df631e79cc1e7339d35a12d84d4a69385e37fdf728002ed711fe6d42",
    "/arms": "792209eafb3ed23a2fd0c4f4a2a80248d04a103606a19b0818ea5493aee9eaae",
    "/authority": "dde19a9d95dd27c21c342a4f6146f0db03e31e48796d5efe4cdb46c5fae1601c",
    "/canonical_hashing": "1c6895034c81228497e6fdfa340a0452175ba8062cc178efa19c484d9c8fdc4a",
    "/claim_ceiling": "4673c03d1c7b8dd20e92e22ff1d377682d1c6f56593b53930680ead029fec4c6",
    "/comparison_ids": "3e3980b43d834ec0b467f7b940e15190d225d115fcac98519965bd268a189043",
    "/environment_contract": "1437b430d992706018ce90a30f4113a6a1eb1c73bfff82b4b2439877ea07a125",
    "/evaluation": "1ccc65203408287e06f592d75c093904535b5ccbd460dbb1a017ec99318e73d1",
    "/frozen_interventions": "96aee8a9d82f3bf88494fa2b2018b9554fa874170295190f609487b8e94dcb15",
    "/gates": "8be80b962e76181a13fa55ae4594dac2412c8c7bae90190313a0f03102ba900c",
    "/learning": "b3c75da73355fbd70e32c46a939f4ba327d943fdd3291ffaab72e266b8aa1c5d",
    "/learning/eight_debt_telemetry": "9355eaf100e8ba5986119cb8423b83ecef3f1fb9fabb24cde767e34ebeec39bc",
    "/lineage": "826edf189fb6d940a0684e39c55eba5499193f96fda9ad3c44a658a4183724f3",
    "/operational_dynamics": "f1b116d66f3f6e36bbd59ca610401e51f583f7ddf2f06f1441eb3f9238b677ac",
    "/ports_and_covariance": "9c7b346c472c318865631a0fe51a728149f6ea0a87e732823709756f435cb047",
    "/provenance": "dd18d947945ad0d6490aacd788448bf7e8c67129955f2fc0b9a8a979c275fb38",
    "/seed_contract": "bc16b4e405b88fb693bca5d2fb566bb8ff609b10e6e79aea014c713d69334bbb",
    "/state_space": "a6e3d9df3efd2ed0179d84333f09e965c3effab6f624d16cc607e762d2624391",
    "/statistics": "691f7cb3790ccd04c6c69b4d259d170ff23e8ab21d803817101d5f2b19eb42d3",
    "/status_logic": "e6fa58a3785499ff59d0417bbaa08ddbf6c2404a337be56a43a8e01740e4e938",
    "/status_priority": "4a07977caf380252e4628a19927ff2064feff62adf55c2d8d4a80dc76d45638e",
    "/theorem_binding": "d02cbc0da95715a121614ac4072f5218d1012f1d24b29bcce061c2f82de1bfc6",
    "/write_ledger": "e966a29cf0549d2474867ab128213f53bfd0ba961665df5d541cda3e11fe51a9",
}


class FreezeError(RuntimeError):
    pass


def require(condition: bool, message: str) -> None:
    if not condition:
        raise FreezeError(message)


def load_freeze() -> dict[str, Any]:
    with FREEZE.open("r", encoding="utf-8") as handle:
        value = json.load(handle)
    require(isinstance(value, dict), "freeze root must be an object")
    return value


def path_value(value: Any, path: str | list[str]) -> Any:
    parts = path if isinstance(path, list) else [part for part in path.split("/") if part]
    current = value
    for part in parts:
        current = current[int(part)] if isinstance(current, list) else current[part]
    return current


def set_path_value(value: Any, path: str, replacement: Any) -> None:
    parts = [part for part in path.split("/") if part]
    parent = path_value(value, parts[:-1])
    final = parts[-1]
    if isinstance(parent, list):
        parent[int(final)] = replacement
    else:
        parent[final] = replacement


def contract_digest(value: Any) -> str:
    payload = json.dumps(
        value, sort_keys=True, separators=(",", ":"), ensure_ascii=False
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def calculated_contract_seals(freeze: dict[str, Any]) -> dict[str, str]:
    return {
        path: contract_digest(path_value(freeze, path))
        for path in freeze["contract_seals"]["paths"]
    }


def seed_message(
    namespace: str,
    unit: int | str,
    scope: str,
    owner: str,
    role: str,
    counter: int,
) -> bytes:
    return (
        f"{SEED_PREFIX}\0namespace={namespace}\0unit={unit}\0scope={scope}"
        f"\0owner={owner}\0role={role}\0counter={counter}"
    ).encode("utf-8")


def u63(message: bytes) -> int:
    return int.from_bytes(hashlib.sha256(message).digest()[:8], "big") & 0x7FFF_FFFF_FFFF_FFFF


def row_sort_key(row: dict[str, Any]) -> tuple[Any, ...]:
    unit = row["unit"]
    unit_key = (0, unit) if isinstance(unit, int) else (1, str(unit))
    return unit_key + (row["scope"], row["owner"], row["role"], row["counter"])


def expand_seed_rows(freeze: dict[str, Any]) -> list[dict[str, Any]]:
    seed = freeze["seed_contract"]
    namespace = seed["namespace"]
    units = seed["unit_ids"]
    rows: list[dict[str, Any]] = []
    for contract in seed["stream_contracts"]:
        owners = (
            path_value(freeze, contract["owners_from_path"])
            if "owners_from_path" in contract
            else contract["owners"]
        )
        row_units: Iterable[int | str] = ["ALL"] if contract["scope"] == "COMPARISON" else units
        for unit in row_units:
            for owner in owners:
                for role in contract["roles"]:
                    for counter in range(role["counter_start"], role["counter_stop_exclusive"]):
                        message = seed_message(
                            namespace, unit, contract["scope"], owner, role["role"], counter
                        )
                        row_id = f"{unit}/{contract['scope']}/{owner}/{role['role']}/{counter}"
                        rows.append(
                            {
                                "counter": counter,
                                "draw_count": role["draw_count"],
                                "draw_distribution": role["draw_distribution"],
                                "namespace": namespace,
                                "owner": owner,
                                "role": role["role"],
                                "row_id": row_id,
                                "schema": SEED_ROW_SCHEMA,
                                "scope": contract["scope"],
                                "u63": u63(message),
                                "unit": unit,
                            }
                        )
    return sorted(rows, key=row_sort_key)


def manifest_bytes(rows: list[dict[str, Any]]) -> bytes:
    return "".join(
        json.dumps(row, sort_keys=True, separators=(",", ":"), ensure_ascii=False) + "\n"
        for row in rows
    ).encode("utf-8")


def manifest_path(freeze: dict[str, Any]) -> Path:
    return ROOT / freeze["seed_contract"]["manifest"]["path"]


def emit_manifest(freeze: dict[str, Any]) -> None:
    rows = expand_seed_rows(freeze)
    payload = manifest_bytes(rows)
    path = manifest_path(freeze)
    path.write_bytes(payload)
    print(
        json.dumps(
            {
                "manifest": str(path.relative_to(ROOT)),
                "row_count": len(rows),
                "sha256": hashlib.sha256(payload).hexdigest(),
            },
            sort_keys=True,
        )
    )


def check_topology(freeze: dict[str, Any]) -> None:
    expected_top = {
        "schema",
        "status",
        "authority",
        "lineage",
        "provenance",
        "theorem_binding",
        "environment_contract",
        "state_space",
        "frozen_interventions",
        "operational_dynamics",
        "learning",
        "ports_and_covariance",
        "adjoint_witness",
        "arms",
        "write_ledger",
        "canonical_hashing",
        "seed_contract",
        "evaluation",
        "comparison_ids",
        "statistics",
        "gates",
        "status_priority",
        "status_logic",
        "claim_ceiling",
        "contract_seals",
    }
    require(set(freeze) == expected_top, "top-level keys are not schema-closed")
    require(freeze["schema"] == "two-slot-delay-covariance-v4-prereg-draft-v2", "wrong schema")
    require(freeze["status"] == "DRAFT_NO_EXECUTION_AUTHORITY", "draft status changed")
    authority = freeze["authority"]
    require(authority["execution_authorized"] is False, "execution must remain unauthorized")
    require(authority["credit"] is False, "credit must remain false")
    require(authority["candidate_exists"] is False, "draft may not claim a Candidate")


def check_maps(freeze: dict[str, Any]) -> None:
    state = freeze["state_space"]
    labels = state["labels_in_order"]
    keys = {str(label) for label in labels}
    forward = state["forward_map"]
    reverse = state["reverse_map"]
    require(set(forward) == keys and set(reverse) == keys, "map domains differ from label bank")
    require(set(forward.values()) == set(labels), "forward map is not a permutation")
    require(set(reverse.values()) == set(labels), "reverse map is not a permutation")
    for label in labels:
        require(reverse[str(forward[str(label)])] == label, "reverse is not forward inverse")
        require(forward[str(reverse[str(label)])] == label, "forward is not reverse inverse")
    require(state["chance_fidelity"] == 1 / len(labels), "chance is not exact 1/label_count")

    interventions = freeze["frozen_interventions"]
    require(set(interventions) == {"cue_permutation", "live_live", "time_shuffle"}, "intervention schema drifted")
    require(interventions["cue_permutation"] == EXPECTED_CUE_PERMUTATION, "cue control mapping drifted")
    require(interventions["live_live"] == EXPECTED_LIVE_LIVE, "live/live control mapping drifted")
    cue = interventions["cue_permutation"]["map"]
    require(set(cue) == keys and set(cue.values()) == set(labels), "cue permutation is not bijective")
    require(all(cue[str(label)] != label for label in labels), "cue permutation has a fixed point")
    noncommuting = [
        label
        for label in labels
        if cue[str(forward[str(label)])] != forward[str(cue[str(label)])]
    ]
    require(noncommuting, "cue permutation is a directed-cycle automorphism")

    schedule = freeze["frozen_interventions"]["time_shuffle"]["pass_shift_schedule"]
    passes = freeze["learning"]["passes_per_edge"]
    require(len(schedule) == passes, "shuffle schedule does not cover every pass")
    pass_maps: list[tuple[int, ...]] = []
    for shift in schedule:
        targets = tuple(labels[(index + shift) % len(labels)] for index in range(len(labels)))
        require(set(targets) == set(labels), "shuffle pass is not target-balanced")
        require(all(target != source for source, target in zip(labels, targets)), "shuffle contains self")
        require(
            all(target != forward[str(source)] for source, target in zip(labels, targets)),
            "shuffle contains designated forward target",
        )
        pass_maps.append(targets)
    require(len(set(pass_maps)) >= 2, "shuffle does not vary across passes")


def check_operational_contract(freeze: dict[str, Any]) -> None:
    student = freeze["operational_dynamics"]["student"]
    learning = freeze["learning"]
    ep = learning["centered_ep"]
    require(student["thermal_inverse_temperature_beta"] > 0, "thermal beta must be positive")
    require(student["cue_jitter_sd"] == 0.0, "uncustodied cue jitter must remain disabled")
    require(
        student["cue_jitter_rule"]
        == "Exactly zero in training and query; no jitter RNG role, manifest row, draw, transform, or covariance action exists.",
        "zero-jitter custody rule drifted",
    )
    require(ep["thermal_inverse_temperature_beta"] == student["thermal_inverse_temperature_beta"], "beta drift")
    require(ep["nudge"] > 0 and ep["step_size"] > 0, "nudge and step must be positive")
    require(ep["phase_energy"]["free"] == "H", "free phase energy drift")
    require("lambda=-nudge" in ep["phase_energy"]["minus"], "minus phase sign is not explicit")
    require("lambda=+nudge" in ep["phase_energy"]["plus"], "plus phase sign is not explicit")
    require(
        student["ep_total_steps_per_phase"]
        == student["ep_burn_in_steps_per_phase"]
        + student["ep_samples_per_phase"] * student["ep_sample_stride_steps"],
        "EP phase total does not equal burn-in plus sampling tail",
    )
    labels = freeze["state_space"]["labels_in_order"]
    require(
        learning["expected_writes_per_trained_arm_unit"]
        == learning["passes_per_edge"] * len(labels),
        "write count does not equal pass/label product",
    )
    require(ep["exact_gradient"]["v4_status"] == "UNAVAILABLE", "exactGradient was laundered")
    require(ep["ideal_gain"]["v4_status"] == "UNAVAILABLE", "idealGain was laundered")
    residuals = learning["ex_ante_residual_bounds"]
    require(residuals["status"] == "NOT_FROZEN_NO_REFINEMENT_CLAIM", "residual-bound status drift")
    debts = learning["eight_debt_telemetry"]["debt_ids_in_equation_order"]
    require(
        debts
        == [
            "DEVICE_WRITE",
            "PROJECTION",
            "ALIGNMENT",
            "NUDGE",
            "SETTLE",
            "SAMPLING",
            "CALIBRATION",
            "OBSERVATION",
        ],
        "eight-debt order changed",
    )
    require(residuals["required_bound_ids"] == debts, "residual bound IDs and telemetry debts differ")
    telemetry = learning["eight_debt_telemetry"]
    require(
        telemetry["required_ep_event_fields"] == EXPECTED_EP_EVENT_FIELDS,
        "EP telemetry field list is not exact",
    )
    require(
        len(telemetry["required_ep_event_fields"])
        == len(set(telemetry["required_ep_event_fields"])),
        "EP telemetry contains duplicate field names",
    )
    require(
        telemetry["status_vocabulary"]
        == ["MEASURED", "CERTIFIED_REFERENCE", "CERTIFIED_PROTECTED_CHART", "UNAVAILABLE"],
        "telemetry status vocabulary drifted",
    )


def check_arms_and_gates(freeze: dict[str, Any]) -> None:
    arms = freeze["arms"]
    arm_ids = [arm["id"] for arm in arms]
    require(len(arm_ids) == len(set(arm_ids)), "duplicate arm ID")
    by_id = {arm["id"]: arm for arm in arms}
    trained = freeze["write_ledger"]["trained_arm_ids"]
    require(len(trained) == len(set(trained)), "duplicate trained arm ID")
    require(set(trained) == {arm["id"] for arm in arms if arm["artifact"] == "TRAIN"}, "trained arm ledger drift")
    for arm_id in ["V4_H_READ_ONLY", "V4_E_READ_ONLY", "V4_H_CUE_PERM", "V4_E_CUE_PERM"]:
        require(by_id[arm_id]["rule"] == "COPY", f"{arm_id} must copy, not retrain")
        require(by_id[arm_id]["artifact"].startswith("COPY_"), f"{arm_id} lacks source lineage")
    for arm_id in ["V4_H_LIVE_LIVE", "V4_E_LIVE_LIVE"]:
        require(by_id[arm_id]["teach"] == "FWD", f"{arm_id} teacher mapping drifted")
        require(by_id[arm_id]["train_ports"] == "LIVE_LIVE", f"{arm_id} slot mapping drifted")
        require(by_id[arm_id]["read_ports"] == "NORMAL", f"{arm_id} query mapping drifted")
    for arm_id in ["V4_H_CUE_PERM", "V4_E_CUE_PERM"]:
        require(by_id[arm_id]["read_ports"] == "CUE_PERM_ONLY", f"{arm_id} cue mapping drifted")

    comparisons = freeze["comparison_ids"]
    require(len(comparisons) == len(set(comparisons)), "duplicate comparison ID")
    pairs = freeze["ports_and_covariance"]["covariance_pairs"]
    require(
        {pair["comparison_id"] for pair in pairs}
        == {"COV_H_NORMAL_SIMULTANEOUS", "COV_E_NORMAL_SIMULTANEOUS"},
        "covariance comparison IDs drifted",
    )
    require(all(pair["comparison_id"] in comparisons for pair in pairs), "covariance pair missing comparison")
    for pair in pairs:
        normal = by_id[pair["normal_arm"]]
        simultaneous = by_id[pair["simultaneous_arm"]]
        require(normal["seed_scope"] == "COVARIANCE_PAIR", "normal covariance arm is not pair-scoped")
        require(simultaneous["seed_scope"] == "COVARIANCE_PAIR", "simultaneous arm is not pair-scoped")
        require(normal["seed_owner"] == pair["seed_owner"], "normal covariance owner mismatch")
        require(simultaneous["seed_owner"] == pair["seed_owner"], "simultaneous covariance owner mismatch")

    event_fields = set(freeze["write_ledger"]["required_per_event"])
    require(
        {
            "stage",
            "rng_manifest_row_ids",
            "nudge_or_null",
            "loss_definition_sha256_or_null",
            "telemetry_record_sha256",
            "K_before_canonical_sha256",
            "delta_canonical_sha256",
            "K_after_canonical_sha256",
        }
        <= event_fields,
        "write event omits stage/RNG/nudge/loss/telemetry/canonical hashes",
    )
    require(len(event_fields) == len(freeze["write_ledger"]["required_per_event"]), "duplicate write-event field")
    canonical = freeze["canonical_hashing"]
    require(canonical["telemetry_record_hash"] == EXPECTED_TELEMETRY_RECORD_HASH, "telemetry hash preimage drifted")
    require(canonical["write_event_hash"] == EXPECTED_WRITE_EVENT_HASH, "event hash preimage drifted")
    require(
        canonical["artifact_retention_rule"]
        == "Hash references never substitute for the underlying immutable raw artifact.",
        "hash references may replace raw artifacts",
    )
    ledger_chain = freeze["write_ledger"]["hash_chain"]
    require(ledger_chain == EXPECTED_LEDGER_HASH_CHAIN, "ledger hash-chain contract drifted")
    require(
        hashlib.sha256(LEDGER_GENESIS_PREIMAGE).hexdigest() == ledger_chain["genesis_sha256"],
        "ledger genesis digest is not its frozen preimage",
    )
    require("No reverse-map behavior is required" in freeze["gates"]["one_sided_destructive"], "one-sided gate launders reverse")
    require("Only when" in freeze["gates"]["conditional_adjoint"], "adjoint gate is not conditional")


def check_statistics_and_status(freeze: dict[str, Any]) -> None:
    stats = freeze["statistics"]
    comparisons = stats["comparison_contracts"]
    comparison_ids = freeze["comparison_ids"]
    require([item["id"] for item in comparisons] == comparison_ids, "comparison contract order drifted")
    require(len(comparison_ids) == len(set(comparison_ids)), "comparison IDs are not unique")
    comparison_keys = {
        "id",
        "left_endpoint",
        "right_endpoint",
        "direction",
        "family_id",
        "p_value_rule",
        "tie_zero_rule",
        "bootstrap_stream",
        "conditional_gate",
        "required_for_tokens",
    }
    require(all(set(item) == comparison_keys for item in comparisons), "comparison schema is not closed")

    families = stats["family_contracts"]
    family_keys = {"id", "alpha", "method", "members", "conditional_gate"}
    require(all(set(family) == family_keys for family in families), "family schema is not closed")
    family_ids = [family["id"] for family in families]
    require(len(family_ids) == len(set(family_ids)), "family IDs are not unique")
    by_family = {family["id"]: family for family in families}
    flattened = [member for family in families for member in family["members"]]
    require(len(flattened) == len(set(flattened)), "comparison appears in multiple families")
    require(set(flattened) == set(comparison_ids), "families do not partition comparisons")

    covariance_ids = {"COV_H_NORMAL_SIMULTANEOUS", "COV_E_NORMAL_SIMULTANEOUS"}
    directional_ids = [item["id"] for item in comparisons if item["id"] not in covariance_ids]
    require(stats["bootstrap_comparison_ids"] == directional_ids, "bootstrap comparison order drifted")
    for item in comparisons:
        require(item["id"] in by_family[item["family_id"]]["members"], "comparison/family mismatch")
        if item["id"] in covariance_ids:
            require(item["direction"] == "BYTE_EXACT_EQUALITY", "covariance direction is not exact")
            require(item["p_value_rule"] == "NONE", "covariance comparison has a p-value")
            require(item["tie_zero_rule"] == "ANY_BYTE_MISMATCH_FAILURE", "covariance mismatch rule drifted")
            require(item["bootstrap_stream"] is None, "covariance comparison consumes bootstrap RNG")
        else:
            require(item["direction"] == "LEFT_GT_RIGHT", "directional comparison direction drifted")
            require(item["p_value_rule"] == "EXACT_ONE_SIDED_SIGN_24_V1", "p-value rule drifted")
            require(item["tie_zero_rule"] == "D_LE_ZERO_FAILURE", "tie/zero rule drifted")
            require(
                item["bootstrap_stream"]
                == f"ALL/COMPARISON/{item['id']}/unit_bootstrap/0",
                "bootstrap stream does not bind comparison ID",
            )
    for family in families:
        if family["id"] == "FAMILY_COVARIANCE_EXACT":
            require(family["alpha"] is None, "exact covariance family has alpha")
            require(family["method"] == "BYTE_EXACT_CANONICAL_EQUALITY", "covariance family method drifted")
        else:
            require(family["alpha"] == 0.05, "statistical family alpha drifted")
            require(
                family["method"]
                == "EXACT_ONE_SIDED_SIGN_24_V1_PLUS_PAIRED_UNIT_BOOTSTRAP_100000_V1",
                "statistical family method drifted",
            )
    require(stats["holm"]["family_alpha"] == 0.05, "Holm alpha drifted")
    require(stats["holm"]["ordering"] == "Sort ascending by (raw_p,comparison_id UTF-8 byte order).", "Holm ordering drifted")
    require(stats["sign_test"]["success"] == "D_u>0", "sign-test direction drifted")
    require("D_u<=0" in stats["sign_test"]["tie_zero_negative"], "zero/tie convention drifted")
    require(stats["bootstrap"]["resamples"] == 100000, "bootstrap count drifted")
    require(stats["bootstrap"]["sample_size"] == 24, "bootstrap sample size drifted")

    base_families = stats["terminal_dependencies"]["BASE_SUPPORT_FAMILIES"]
    adjoint_families = stats["terminal_dependencies"]["ADJOINT_SUPPORT_FAMILIES"]
    require(
        base_families
        == [
            "FAMILY_PRIMARY_AND_REVERSE_CHANCE",
            "FAMILY_ONE_SIDED_FORWARD_DAMAGE",
            "FAMILY_OTHER_DESTRUCTIVE",
            "FAMILY_COVARIANCE_EXACT",
        ],
        "base terminal dependencies drifted",
    )
    require(adjoint_families == ["FAMILY_OPTIONAL_ADJOINT"], "adjoint family dependency drifted")
    require(stats["terminal_dependencies"]["ADJOINT_SUPPORT_GATES"] == ["ALL_ADJOINT_WITNESSES"], "adjoint gate dependency drifted")

    priority = freeze["status_priority"]
    expected_priority = [
        "INVALID-ENVIRONMENT",
        "INVALID-SEED",
        "INVALID-EXECUTION",
        "INVALID-WRITE",
        "INVALID-RECIPROCITY",
        "INVALID-VALIDATOR",
        "SUPPORTED-ADJOINT-TOY",
        "SUPPORTED-TOY",
        "NEGATIVE",
    ]
    require(priority == expected_priority, "terminal first-true priority drifted")
    logic = freeze["status_logic"]
    require(set(logic["predicates"]) == set(priority), "terminal predicate set differs from priority")
    require("first token" in logic["selection_rule"], "terminal selection is not first-true")
    require(logic["predicates"]["SUPPORTED-ADJOINT-TOY"] == "adjoint_support", "strong token predicate drifted")
    require(logic["predicates"]["SUPPORTED-TOY"] == "base_support AND NOT adjoint_support", "base token is not exclusive")

    # Exhaust all Boolean gate receipts.  The executable decision model must choose exactly one token.
    for mask in range(1 << 9):
        env, seed, execution, write, reciprocal, sentinels, base, witness, adjoint_family = [
            bool(mask & (1 << bit)) for bit in range(9)
        ]
        all_valid = env and seed and execution and write and reciprocal and sentinels
        base_support = all_valid and base
        adjoint_support = base_support and witness and adjoint_family
        truth = {
            "INVALID-ENVIRONMENT": not env,
            "INVALID-SEED": env and not seed,
            "INVALID-EXECUTION": env and seed and not execution,
            "INVALID-WRITE": env and seed and execution and not write,
            "INVALID-RECIPROCITY": env and seed and execution and write and not reciprocal,
            "INVALID-VALIDATOR": env and seed and execution and write and reciprocal and not sentinels,
            "SUPPORTED-ADJOINT-TOY": adjoint_support,
            "SUPPORTED-TOY": base_support and not adjoint_support,
            "NEGATIVE": all_valid and not base,
        }
        selected = [token for token in priority if truth[token]]
        require(len(selected) == 1, f"terminal predicates are not exclusive/exhaustive for mask {mask}")


def check_contract_seals(freeze: dict[str, Any]) -> None:
    declared = freeze["contract_seals"]
    require(
        declared["canonicalization"]
        == "SHA256(UTF8(json.dumps(value,sort_keys=true,separators=(',',':'),ensure_ascii=false)))",
        "contract-seal canonicalization drifted",
    )
    require(declared["paths"] == EXPECTED_CONTRACT_SEALS, "declared contract seals differ from checker")
    require(calculated_contract_seals(freeze) == EXPECTED_CONTRACT_SEALS, "nested contract digest mismatch")


def hostile_mutant_self_test(freeze: dict[str, Any]) -> int:
    mutants: list[tuple[str, str, Any]] = [
        ("READ_ONLY_PORT", "/ports_and_covariance/read_only_swap", "evaluate normally"),
        ("PAIRED_RNG", "/seed_contract/covariance_rng_rule", "derive a second seed"),
        ("COVARIANCE_TUPLE", "/ports_and_covariance/covariance_pairs/0/normal_arm", "V4_H_REV"),
        ("COVARIANCE_ARM_OWNER", "/arms/0/seed_owner", "V4_H_FWD"),
        ("SHUFFLE_VALIDATION", "/state_space/teacher_lattice/teacher_validation_shuffled", "validate forward"),
        ("CUE_MAP", "/frozen_interventions/cue_permutation/map/-2", -2),
        ("SHUFFLE_SCHEDULE", "/frozen_interventions/time_shuffle/pass_shift_schedule/0", 1),
        ("ADJOINT_WITNESS", "/adjoint_witness/per_unit_witness", "transpose means reverse"),
        ("CLAIM_CEILING", "/claim_ceiling/forbidden/5", "rank growth allowed"),
        ("GATE_REVERSE", "/gates/one_sided_destructive", "reverse behavior required"),
        ("STATUS_PRIORITY", "/status_priority/6", "SUPPORTED-TOY"),
        ("TELEMETRY_FIELD", "/learning/eight_debt_telemetry/required_ep_event_fields/6", "target_hash_removed"),
        ("WRITE_STAGE", "/write_ledger/write_stage", "POST_HOC"),
        ("CANONICAL_HASH", "/canonical_hashing/logical_canonicalization", "physical order"),
        ("FAMILY_ALPHA", "/statistics/family_contracts/0/alpha", 0.1),
        ("COMPARISON_ENDPOINT", "/statistics/comparison_contracts/0/left_endpoint", "wrong_endpoint"),
        ("COMPARISON_DIRECTION", "/statistics/comparison_contracts/0/direction", "TWO_SIDED"),
        ("COMPARISON_FAMILY", "/statistics/comparison_contracts/0/family_id", "FAMILY_OTHER_DESTRUCTIVE"),
        ("P_VALUE_RULE", "/statistics/comparison_contracts/0/p_value_rule", "ASYMPTOTIC_T_TEST"),
        ("ZERO_CONVENTION", "/statistics/comparison_contracts/0/tie_zero_rule", "DROP_ZERO"),
        ("HOLM_ORDERING", "/statistics/holm/ordering", "sort by arm order"),
        ("BOOTSTRAP_STREAM", "/statistics/comparison_contracts/0/bootstrap_stream", "shared/bootstrap"),
        ("TERMINAL_DEPENDENCY", "/statistics/comparison_contracts/0/required_for_tokens", ["SUPPORTED-TOY"]),
        ("CUE_JITTER_NONZERO", "/operational_dynamics/student/cue_jitter_sd", 0.1),
        ("TELEMETRY_SELF_HASH", "/canonical_hashing/telemetry_record_hash/omitted_fields/0", "NONE"),
        ("EVENT_SELF_HASH", "/canonical_hashing/write_event_hash/omitted_fields/0", "NONE"),
        ("LEDGER_GENESIS", "/write_ledger/hash_chain/genesis_sha256", "0" * 64),
        ("LEDGER_CHAIN", "/write_ledger/hash_chain/successor_link", "chains may skip events"),
        ("LIVE_LIVE_EQUATION", "/frozen_interventions/live_live/live_live_slot_equation", "(P_label,L_label)=(w,y)"),
        ("CUE_PRESENTED", "/frozen_interventions/cue_permutation/presented_cue", "w is clamped into logical P"),
        ("CUE_RETAINED", "/frozen_interventions/cue_permutation/retained_source", "source becomes cue_perm(w)"),
        ("CUE_SCORED_TARGET", "/frozen_interventions/cue_permutation/scored_target", "forward_map(cue_perm(w))"),
        ("COUNTER_PASS_LABEL", "/seed_contract/counter_bindings/training_initial", "counter=p+i"),
        ("COUNTER_QUERY", "/seed_contract/counter_bindings/query_student_initial", "counter=i+q"),
        ("COUNTER_CODE_OFFSET", "/seed_contract/counter_bindings/code_offset", "counter=s+i"),
    ]
    rejected = 0
    for mutant_id, path, replacement in mutants:
        mutant = copy.deepcopy(freeze)
        set_path_value(mutant, path, replacement)
        try:
            check_contract_seals(mutant)
        except FreezeError:
            rejected += 1
        else:
            raise FreezeError(f"hostile mutant survived: {mutant_id}")

    # A mutant that edits its adjacent JSON seal must still fail the checker's independent seal table.
    self_resealed = copy.deepcopy(freeze)
    set_path_value(self_resealed, "/statistics/holm/family_alpha", 0.1)
    self_resealed["contract_seals"]["paths"]["/statistics"] = contract_digest(
        self_resealed["statistics"]
    )
    try:
        check_contract_seals(self_resealed)
    except FreezeError:
        rejected += 1
    else:
        raise FreezeError("self-resealed statistics mutant survived")
    return rejected


def check_seed_manifest(freeze: dict[str, Any]) -> tuple[int, str]:
    seed = freeze["seed_contract"]
    require(seed["namespace"] not in seed["excluded_namespaces"], "namespace reuses excluded namespace")
    units = seed["unit_ids"]
    require(len(units) == 24 and len(units) == len(set(units)), "unit schedule is not 24 unique units")
    require(units == list(range(1000, 1024)), "unit schedule drifted")
    require(seed["counter_bindings"] == EXPECTED_COUNTER_BINDINGS, "counter-coordinate bindings drifted")
    role_intervals: dict[str, set[tuple[int, int]]] = {}
    for stream in seed["stream_contracts"]:
        for role in stream["roles"]:
            role_intervals.setdefault(role["role"], set()).add(
                (role["counter_start"], role["counter_stop_exclusive"])
            )
    expected_intervals = {
        "code_offset": (0, 10),
        "teacher_training_initial": (0, 40),
        "training_initial": (0, 40),
        "hebb_langevin": (0, 40),
        "ep_free_langevin": (0, 40),
        "ep_signed_langevin": (0, 40),
        "teacher_query_initial": (0, 50),
        "query_student_initial": (0, 50),
        "query_student_langevin": (0, 50),
        "unit_bootstrap": (0, 1),
    }
    require(set(role_intervals) == set(expected_intervals), "seed role set drifted")
    for role, interval in expected_intervals.items():
        require(role_intervals[role] == {interval}, f"counter interval drifted: {role}")
    require(all("jitter" not in role.lower() for role in role_intervals), "jitter RNG role exists while jitter is zero")

    labels = freeze["state_space"]["labels_in_order"]
    passes = freeze["learning"]["passes_per_edge"]
    query_replicas = freeze["evaluation"]["queries_per_unit_arm"] // len(labels)
    require({5 * slot + index for slot in range(2) for index in range(len(labels))} == set(range(10)),
            "code-offset counter formula is not bijective")
    require({5 * pass_ + index for pass_ in range(passes) for index in range(len(labels))} == set(range(40)),
            "pass/label counter formula is not bijective")
    require(query_replicas == 10, "query replica count drifted")
    require({10 * index + query for index in range(len(labels)) for query in range(query_replicas)} == set(range(50)),
            "label/query counter formula is not bijective")
    rows = expand_seed_rows(freeze)
    row_ids = [row["row_id"] for row in rows]
    values = [row["u63"] for row in rows]
    require(len(row_ids) == len(set(row_ids)), "duplicate seed row ID")
    require(len(values) == len(set(values)), "u63 collision inside manifest")
    require(not set(values).intersection(seed["excluded_literal_seeds"]), "literal pilot seed collision")
    payload = manifest_bytes(rows)
    digest = hashlib.sha256(payload).hexdigest()
    contract = seed["manifest"]
    require(contract["row_count"] == len(rows), "manifest row_count seal is wrong")
    require(contract["sha256"] == digest, "manifest SHA-256 seal is wrong")
    path = manifest_path(freeze)
    require(path.is_file(), "seed manifest file is missing")
    require(path.read_bytes() == payload, "seed manifest bytes differ from deterministic expansion")

    query_draws = freeze["operational_dynamics"]["student"]["query_steps"] * 32
    hebb_draws = freeze["operational_dynamics"]["student"]["hebb_relax_steps"] * 32
    ep_draws = freeze["operational_dynamics"]["student"]["ep_total_steps_per_phase"] * 32
    role_counts = {
        (contract_["scope"], role["role"]): role["draw_count"]
        for contract_ in seed["stream_contracts"]
        for role in contract_["roles"]
    }
    require(role_counts[("UNIT_SHARED", "query_student_langevin")] == query_draws, "query draw count drift")
    require(role_counts[("COVARIANCE_PAIR", "hebb_langevin")] == hebb_draws, "Hebb draw count drift")
    require(role_counts[("COVARIANCE_PAIR", "ep_free_langevin")] == ep_draws, "EP draw count drift")
    return len(rows), digest


def check_prose_and_lean(freeze: dict[str, Any]) -> None:
    prose = PREREG.read_text(encoding="utf-8")
    for phrase in [
        "EXECUTION NOT AUTHORIZED",
        "COV_H_NORMAL_SIMULTANEOUS",
        "COV_E_NORMAL_SIMULTANEOUS",
        "exactGradient",
        "UNAVAILABLE",
        "nonzero novelty",
        "protected-rank growth",
        "The adjoint does not get a crown for free",
        "Cue jitter is exactly zero",
        "(P_label,L_label)=(y,y)",
        "(retained_source,presented_P,scored_target)=(w,cue_perm(w),forward_map(w))",
        "Hashes cannot eat their own tails",
        EXPECTED_LEDGER_GENESIS_SHA256,
        "5*p+i",
    ]:
        require(phrase in prose, f"prereg prose missing required seam: {phrase}")
    lean = LEAN.read_text(encoding="utf-8")
    require("centeredFiniteTempEP_conditionalResidualDecomposition" in lean, "Lean capstone rename missing")
    require("centeredEP_exactRefinement_of_zeroResiduals" in lean, "Lean zero-residual name missing")
    require("centeredFiniteTempEP_refines_protectedTwoSlotUpdate" not in lean, "old laundering name remains")
    require("centeredEP_exactly_refines_regularizedProtectedUpdate" not in lean, "old exact name remains")
    require("sorry" not in lean, "Lean file contains sorry")
    require("exactly eight named debts" in lean, "Lean eight-debt comment missing")
    require("exactly seven named debts" not in lean, "Lean debt count still says seven")
    require(
        freeze["theorem_binding"]["capstone_declaration"].split(".")[-1]
        == "centeredFiniteTempEP_conditionalResidualDecomposition",
        "JSON theorem binding drifted",
    )


def validate(freeze: dict[str, Any]) -> None:
    check_topology(freeze)
    check_maps(freeze)
    check_operational_contract(freeze)
    check_arms_and_gates(freeze)
    check_statistics_and_status(freeze)
    check_contract_seals(freeze)
    rows, digest = check_seed_manifest(freeze)
    check_prose_and_lean(freeze)
    print(
        json.dumps(
            {
                "checks": "PASS",
                "execution_performed": False,
                "manifest_rows": rows,
                "manifest_sha256": digest,
                "schema": freeze["schema"],
            },
            sort_keys=True,
        )
    )


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument(
        "--emit-seed-manifest",
        action="store_true",
        help="write only the deterministically derived logical seed manifest; never run the model",
    )
    modes.add_argument(
        "--print-contract-seals",
        action="store_true",
        help="print deterministic nested-contract digests without validating or running the model",
    )
    modes.add_argument(
        "--hostile-self-test",
        action="store_true",
        help="validate the freeze and require every frozen hostile contract mutant to be rejected",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    freeze = load_freeze()
    if args.emit_seed_manifest:
        emit_manifest(freeze)
    elif args.print_contract_seals:
        print(json.dumps(calculated_contract_seals(freeze), indent=2, sort_keys=True))
    elif args.hostile_self_test:
        validate(freeze)
        print(
            json.dumps(
                {
                    "hostile_mutants": hostile_mutant_self_test(freeze),
                    "hostile_self_test": "PASS",
                    "execution_performed": False,
                },
                sort_keys=True,
            )
        )
    else:
        validate(freeze)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

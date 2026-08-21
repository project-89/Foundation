#!/usr/bin/env python3
"""Static validator and seed-manifest builder for the V4 draft.

This program never imports or runs the oscillator implementation.  Its emit mode expands only the
hash-derived logical seed ledger; its default mode is read-only and validates the frozen design,
prose seams, and byte-exact seed manifest.
"""

from __future__ import annotations

import argparse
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
            freeze[contract["owners_from"]]
            if "owners_from" in contract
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
        "gates",
        "status_priority",
        "status_logic",
        "claim_ceiling",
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

    cue = freeze["frozen_interventions"]["cue_permutation"]["map"]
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
    required_telemetry = {
        "thermal_beta",
        "nudge",
        "step_size",
        "loss_id",
        "nudge_force_definition_sha256",
        "minus_nonnudge_inputs_sha256",
        "plus_nonnudge_inputs_sha256",
        "free_sample_array_sha256",
        "minus_sample_array_sha256",
        "plus_sample_array_sha256",
        "exact_gradient_value_or_null",
        "ideal_gain_value_or_null",
        "implemented_direction_sha256",
        "nominal_ep_write_sha256",
        "physical_after_sha256",
        "device_write_residual_sha256_or_null",
        "device_write_residual_norm_or_null",
        "projection_residual_sha256_or_null",
        "projection_residual_norm_or_null",
        "alignment_residual_or_null",
        "nudge_error_or_null",
        "settle_error_or_null",
        "sampling_error_or_null",
        "calibration_error_or_null",
        "observation_error_or_null",
    }
    present = set(learning["eight_debt_telemetry"]["required_ep_event_fields"])
    require(required_telemetry <= present, "EP telemetry omits load-bearing fields")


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
    require("No reverse-map behavior is required" in freeze["gates"]["one_sided_destructive"], "one-sided gate launders reverse")
    require("Only when" in freeze["gates"]["conditional_adjoint"], "adjoint gate is not conditional")


def check_seed_manifest(freeze: dict[str, Any]) -> tuple[int, str]:
    seed = freeze["seed_contract"]
    require(seed["namespace"] not in seed["excluded_namespaces"], "namespace reuses excluded namespace")
    units = seed["unit_ids"]
    require(len(units) == 24 and len(units) == len(set(units)), "unit schedule is not 24 unique units")
    require(units == list(range(1000, 1024)), "unit schedule drifted")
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
    ]:
        require(phrase in prose, f"prereg prose missing required seam: {phrase}")
    lean = LEAN.read_text(encoding="utf-8")
    require("centeredFiniteTempEP_conditionalResidualDecomposition" in lean, "Lean capstone rename missing")
    require("centeredEP_exactRefinement_of_zeroResiduals" in lean, "Lean zero-residual name missing")
    require("centeredFiniteTempEP_refines_protectedTwoSlotUpdate" not in lean, "old laundering name remains")
    require("centeredEP_exactly_refines_regularizedProtectedUpdate" not in lean, "old exact name remains")
    require("sorry" not in lean, "Lean file contains sorry")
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
    parser.add_argument(
        "--emit-seed-manifest",
        action="store_true",
        help="write only the deterministically derived logical seed manifest; never run the model",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    freeze = load_freeze()
    if args.emit_seed_manifest:
        emit_manifest(freeze)
    else:
        validate(freeze)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

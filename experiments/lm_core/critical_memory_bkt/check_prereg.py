#!/usr/bin/env python3
"""Fail-closed semantic checker for the unexecuted joint BKT preregistration.

The checker validates schema, provenance, complete seed derivation, censor/adjudication semantics,
and a hostile in-memory mutation battery.  It does not simulate, fit, unblind, authorize, or execute
the experiment.
"""

from __future__ import annotations

import copy
import hashlib
import json
import math
from pathlib import Path
from typing import Any, Callable


HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREREG = HERE / "joint_prereg.json"
SCHEMA = HERE / "joint_prereg.schema.json"


class PreregError(ValueError):
    """A deterministic preregistration-contract failure."""


def require(condition: bool, message: str) -> None:
    if not condition:
        raise PreregError(message)


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def canonical_json(value: Any) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")


def recursive_seed_values(value: Any) -> set[int]:
    found: set[int] = set()
    if isinstance(value, dict):
        for key, child in value.items():
            if key == "seed" and isinstance(child, int):
                found.add(child)
            elif key == "seeds" and isinstance(child, list):
                found.update(item for item in child if isinstance(item, int))
            found.update(recursive_seed_values(child))
    elif isinstance(value, list):
        for child in value:
            found.update(recursive_seed_values(child))
    return found


def validate_schema_envelope(data: dict[str, Any], schema: dict[str, Any]) -> None:
    require(schema.get("$id") == "critical-memory-bkt-joint-prereg-v2", "schema id changed")
    require(schema.get("type") == "object", "schema root must be an object")
    require(schema.get("additionalProperties") is False, "schema must reject unknown top-level fields")
    required = schema.get("required")
    properties = schema.get("properties")
    require(isinstance(required, list), "schema required list missing")
    require(isinstance(properties, dict), "schema properties missing")
    require(set(required) == set(properties), "schema required/properties mismatch")
    require(set(data) == set(required), "prereg top-level fields do not exactly match schema")
    for field, rule in properties.items():
        if "const" in rule:
            require(data[field] == rule["const"], f"schema const failed: {field}")
        expected_type = rule.get("type")
        if expected_type == "object":
            require(isinstance(data[field], dict), f"schema type failed: {field}")
        elif expected_type == "array":
            require(isinstance(data[field], list), f"schema type failed: {field}")
        elif expected_type == "string":
            require(isinstance(data[field], str), f"schema type failed: {field}")


EXPECTED_MUTANTS = [
    "MUT_EXECUTION_AUTHORITY_TRUE",
    "MUT_PRIOR_SEED_COLLISION",
    "MUT_TRAJECTORY_SEED_FORMULA_MISMATCH",
    "MUT_SEED_CENSUS_DIGEST_MISMATCH",
    "MUT_DROP_NONPOSITIVE_POINT",
    "MUT_ABSOLUTE_SIGNED_ACF",
    "MUT_DISABLE_GAUGE_GATE",
    "MUT_ENABLE_CAP_IMPUTATION",
    "MUT_SECOND_Z_PREDICATE",
    "MUT_WIDEN_DYNAMIC_EQUIVALENCE_AFTER_FREEZE",
    "MUT_HELICITY_CONFIRMED_LANGUAGE",
    "MUT_CLIP_CONNECTED_TASK_SIGNAL",
    "MUT_DROP_REQUIRED_RECEIPT",
]


EXPECTED_INVALID_REASONS = [
    "INVALID-SCHEMA",
    "INVALID-PROVENANCE",
    "INVALID-SEED",
    "INVALID-CALIBRATION",
    "INVALID-SAME-CHAIN",
    "INVALID-STATIONARITY",
    "INVALID-CENSOR-CAP",
]


EXPECTED_SCIENTIFIC_TOKENS = [
    "Z-CENSORED",
    "JOINT-COMPATIBLE",
    "SPATIAL-ONLY",
    "TEMPORAL-ONLY",
    "HELICITY-ONLY",
    "NULL",
    "PARTIAL",
]


def validate(data: dict[str, Any], schema: dict[str, Any], check_files: bool) -> None:
    validate_schema_envelope(data, schema)

    require(data["status"] == "DRAFT_UNEXECUTED", "status must remain unexecuted")
    require(data["execution_authorized"] is False, "execution must remain unauthorized")
    require(data["frozen_by_commit_before_execution"] is True, "commit freeze gate missing")
    require(
        set(data["hypothesis_bindings"]) == {"LMHYP-0006", "LMHYP-0020", "LMHYP-0021"},
        "hypothesis bindings changed",
    )

    provenance = data["provenance_and_freshness"]
    artifacts = provenance["predecessor_artifacts"]
    require(len(artifacts) == 10, "predecessor provenance table must contain exactly ten artifacts")
    require(len({item["path"] for item in artifacts}) == len(artifacts), "duplicate provenance path")
    declared_result_seed_union: set[int] = set()
    for item in artifacts:
        require(len(item["sha256"]) == 64, f"bad provenance digest: {item['path']}")
        require(item["bytes"] > 0, f"bad provenance byte count: {item['path']}")
        artifact_path = ROOT / item["path"]
        if check_files:
            raw = artifact_path.read_bytes()
            require(len(raw) == item["bytes"], f"provenance bytes changed: {item['path']}")
            require(sha256_bytes(raw) == item["sha256"], f"provenance hash changed: {item['path']}")
            if item["path"].endswith("_results.json"):
                observed = sorted(recursive_seed_values(json.loads(raw)))
                require(observed == item.get("seed_values"), f"result seed census changed: {item['path']}")
        declared_result_seed_union.update(item.get("seed_values", []))
    require(sorted(declared_result_seed_union) == provenance["prior_seed_union"], "prior seed union incomplete")

    fresh_units = provenance["fresh_unit_seeds"]
    init_codes = provenance["initialization_codes"]
    stream_codes = provenance["trajectory_stream_codes"]
    derived = sorted(
        unit * 1000 + init_code * 100 + stream_code
        for unit in fresh_units
        for init_code in init_codes.values()
        for stream_code in stream_codes.values()
    )
    require(sorted(provenance["explicit_trajectory_seeds"]) == derived, "trajectory seed formula mismatch")
    expected_new = (
        list(fresh_units)
        + list(provenance["explicit_trajectory_seeds"])
        + list(provenance["synthetic_calibration_seeds"])
        + list(provenance["analysis_seeds"].values())
    )
    require(provenance["all_new_seed_values"] == expected_new, "all-new seed manifest incomplete")
    require(len(expected_new) == len(set(expected_new)), "new seed manifest contains a collision")
    require(set(expected_new).isdisjoint(provenance["prior_seed_union"]), "new/prior seed collision")
    require(provenance["collision_count"] == 0, "collision count must be zero")
    census_payload = {
        "prior_seed_union": provenance["prior_seed_union"],
        "all_new_seed_values": provenance["all_new_seed_values"],
    }
    require(
        sha256_bytes(canonical_json(census_payload)) == provenance["seed_census_sha256"],
        "seed census digest mismatch",
    )

    physical = data["physical_object"]
    require(physical["noise_D"] == 1.0, "noise D changed")
    require("typed XYGreenStiffness" in physical["green_stiffness_role"], "Green stiffness role untyped")
    require("no identification with bare beta" in physical["green_stiffness_role"], "bare/stiffness guard missing")
    require("compatibility adjudication only" in physical["comparison_value_role"], "2/pi role changed")

    cohort = data["fresh_cohort"]
    require(cohort["sizes_L"] == sorted(set(cohort["sizes_L"])), "sizes must be sorted and unique")
    require(len(cohort["sizes_L"]) == 5, "size ladder changed")
    require(set(cohort["critical_window_betas"]).issubset(cohort["betas"]), "critical beta missing")
    require(cohort["unit_seeds"] == fresh_units, "cohort and census unit seeds disagree")
    require(cohort["ordered_and_disordered_initializations"] is True, "paired starts disabled")
    require(cohort["production_samples"] >= 12000, "production record shortened")

    same_chain = data["same_chain_contract"]
    expected_observables = {
        "G_L(r)",
        "signed_C_L(t)",
        "tau_q(L)",
        "helicity",
        "energy",
        "vortex_density",
        "global_order_r",
        "magnetization_magnitude",
    }
    require(same_chain["required"] is True, "same-chain contract disabled")
    require(set(same_chain["observables_from_identical_admitted_samples"]) == expected_observables,
            "same-chain observable set changed")
    require(same_chain["coupled_censoring"] is True, "coupled censoring disabled")

    gauge = data["gauge_contract"]
    require(0 < gauge["r_gauge_min"] < 1, "low-magnetization gauge threshold invalid")
    require(gauge["minimum_valid_origin_fraction_per_lag"] >= 0.8, "gauge-origin gate weakened")
    require(gauge["signed_acf"] is True, "temporal ACF must remain signed")
    require(gauge["absolute_value_forbidden"] is True, "absolute signed-ACF mutation admitted")
    require("never drop, clip, reflect" in gauge["negative_lags_or_values_policy"], "signed-value policy weakened")

    correlation = data["correlated_error_contract"]
    require("moving-block bootstrap" in correlation["time_dependence"], "correlated time errors ignored")
    require("used unchanged for every competing model" in correlation["covariance_estimator"],
            "model-specific covariance oracle admitted")
    require("original-scale generalized least squares" in correlation["likelihood"], "GLS contract missing")
    require("independent-point AIC" in correlation["likelihood"], "independent-error prohibition missing")

    spatial = data["spatial_channel"]
    required_spatial_models = {
        "POWER",
        "EXPONENTIAL",
        "STRETCHED_EXPONENTIAL",
        "POWER_WITH_CUTOFF",
        "EXPONENTIAL_WITH_OFFSET",
        "POWER_WITH_OFFSET",
    }
    require(set(spatial["models"]) == required_spatial_models, "spatial alternative family incomplete")
    require([window["id"] for window in spatial["fit_windows"]] == ["PRIMARY", "INNER", "OUTER"],
            "spatial windows changed")
    require("no point is removed" in spatial["nonpositive_policy"], "spatial nonpositive points may be dropped")
    require("log transforms are forbidden" in spatial["nonpositive_policy"], "spatial log-oracle admitted")
    require(spatial["classification"]["delta_aicc_against_every_alternative_min"] >= 6,
            "spatial model-separation gate weakened")
    require(spatial["classification"]["bootstrap_replicates"] == 2000, "spatial bootstrap changed")

    temporal = data["temporal_channel"]
    required_temporal_models = {
        "POWER",
        "EXPONENTIAL",
        "STRETCHED_EXPONENTIAL",
        "POWER_WITH_CUTOFF",
        "DAMPED_COSINE",
    }
    require(set(temporal["models"]) == required_temporal_models, "temporal alternative family incomplete")
    require([window["id"] for window in temporal["lag_windows"]] == ["PRIMARY", "EARLY", "LATE"],
            "temporal windows changed")
    require("signed values are retained" in temporal["nonpositive_policy"], "signed ACF points may be dropped")
    require("absolute value" in temporal["estimator"], "absolute-value prohibition missing")
    require(temporal["classification"]["delta_aicc_against_every_alternative_min"] >= 6,
            "temporal model-separation gate weakened")
    require(temporal["classification"]["bootstrap_replicates"] == 2000, "temporal bootstrap changed")
    calibration = temporal["bidirectional_calibration"]
    require(calibration["required_before_unblinding"] is True, "calibration moved after unblinding")
    require(calibration["negative_value_retention_required"] is True, "negative-value mutant unguarded")
    require(calibration["gauge_censor_recovery_required"] is True, "gauge mutant unguarded")

    relaxation = data["relaxation_and_censoring"]
    require(relaxation["predicate_id"] == "Z_RESOLVED_V2", "z predicate identifier changed")
    require(len(relaxation["crossing_levels_q"]) == 3, "tau crossing levels changed")
    require(math.isclose(relaxation["crossing_levels_q"][-1], math.exp(-1), abs_tol=1e-15),
            "e^-1 crossing changed")
    require(relaxation["forbid_cap_imputation"] is True, "record-cap imputation admitted")
    total_cells = len(cohort["sizes_L"]) * len(cohort["critical_window_betas"])
    require(relaxation["critical_window_total_cells"] == total_cells, "critical-window cell count inconsistent")
    require(relaxation["critical_window_max_censored_cells"] == 5, "critical censor count changed")
    require(
        math.isclose(
            relaxation["critical_window_max_censor_fraction"],
            relaxation["critical_window_max_censored_cells"] / total_cells,
        ),
        "critical censor count/fraction inconsistent",
    )
    zreq = relaxation["z_resolved_requirements"]
    require(zreq["minimum_admissible_sizes"] == 4, "z admissible-size gate changed")
    require(zreq["minimum_exact_crossing_sizes_per_q"] == 3, "z exact-crossing gate changed")
    require(zreq["minimum_total_exact_or_right_censored_sizes_per_q"] == 4,
            "z total-information gate changed")
    require(zreq["bootstrap_replicates"] == 2000, "z bootstrap changed")
    require(zreq["z_ci_max_width"] <= 1.0, "z CI-width gate weakened")
    require("no second minimum-size or censor rule exists" in relaxation["single_source_rule"],
            "second z predicate admitted")
    require(set(relaxation["failure_map"]) == {
        "critical_censor_cap_failed",
        "colocated_spatial_temporal_but_Z_RESOLVED_V2_false",
        "no_colocated_spatial_temporal_beta",
    }, "z failure map changed")

    scaling = data["dynamic_scaling_equivalence"]
    require(scaling["relation"] == "delta_dynamic = alpha - eta/z", "dynamic contrast changed")
    require("never imposed" in scaling["status"], "dynamic relation leaked into fitting")
    require("jointly resample the same unit-seed" in scaling["paired_resampling"],
            "dynamic bootstrap is not paired")
    require(scaling["bootstrap_replicates"] == 2000, "dynamic bootstrap changed")
    require(scaling["equivalence_ci_level"] == 0.9, "dynamic equivalence CI changed")
    require(scaling["equivalence_margin"] == 0.08, "dynamic equivalence margin changed")
    require(scaling["maximum_ci_width"] == 0.1, "dynamic equivalence width changed")
    require("wholly inside [-0.08,0.08]" in scaling["pass_rule"], "dynamic equivalence is not two-sided")

    helicity = data["helicity_channel"]
    require(set(helicity["free_parameters"]) == {"Acrit", "C", "S", "Q", "beta_c"},
            "helicity parameters must all remain free")
    require("0.636" not in helicity["primary_free_amplitude_surface"], "2/pi leaked into helicity fit")
    require(helicity["compatibility_label"] == "HELICITY-COMPATIBLE-WITH-2PI",
            "helicity containment label changed")
    require(helicity["maximum_ci_width_for_compatibility"] == 0.12,
            "helicity compatibility width changed")
    forbidden_helicity_words = {"CONFIRMED", "CONVERGED", "EQUAL", "PROVEN"}
    comparison_upper = helicity["comparison_to_two_over_pi"].upper()
    require(all(word not in comparison_upper for word in forbidden_helicity_words),
            "helicity containment was promoted beyond compatibility")
    require(any(abs(x - 0.8) < 1e-12 for x in helicity["anti_smuggling_synthetic_amplitudes"]),
            "helicity anti-smuggling control missing")

    stationarity = data["stationarity_and_censoring"]
    require(set(stationarity["diagnostics"]) == {
        "energy", "vortex_density", "helicity", "global_order_r", "magnetization_magnitude"
    }, "stationarity diagnostics incomplete")
    require(stationarity["rank_normalized_rhat_max"] <= 1.05, "R-hat gate weakened")
    require(stationarity["bulk_ess_min"] >= 400, "ESS gate weakened")
    require(stationarity["minimum_admitted_unit_seeds_per_cell"] == 3, "cell seed gate changed")

    controls = data["off_critical_controls"]
    require(set(controls["hot_betas"]).issubset(cohort["betas"]), "hot controls missing")
    require(set(controls["cold_betas"]).issubset(cohort["betas"]), "cold controls missing")
    require(controls["control_outcomes_are_reported_not_relabelled"] is True,
            "control relabeling admitted")

    task = data["connected_task_signal_optional"]
    require(task["enters_primary_token"] is False, "optional task signal leaked into primary token")
    require(task["connected_signal"] == "S_task(k) = observed_metric(k) - null_baseline(k)",
            "task signal is not explicitly connected/null-subtracted")
    require(task["clipping_or_absolute_value_forbidden"] is True, "task-signal clipping admitted")
    require("simultaneous 95% lower band" in task["nonnegative_receipt_rule"],
            "task nonnegativity receipt weakened")
    require("NO-CONNECTED-TASK-SIGNAL" in task["failure"], "task failure token missing")

    secondary = data["secondary_only"]
    require("no heterogeneous richness scalar" in secondary["rule"], "richness-unit ceiling missing")

    records = data["semantic_record_contract"]
    expected_receipts = {
        "provenance_receipt",
        "seed_census_receipt",
        "same_chain_receipt",
        "stationarity_receipt",
        "gauge_receipt",
        "coupled_censor_receipt",
        "model_comparison_receipt",
        "Z_RESOLVED_V2_receipt",
        "paired_dynamic_equivalence_receipt",
        "helicity_compatibility_receipt",
        "adjudication_receipt",
    }
    require(set(records["required_receipts"]) == expected_receipts, "semantic receipt set incomplete")
    require(records["unknown_fields"] == "forbidden in adjudication records", "unknown fields admitted")

    require(data["validation_mutants"] == EXPECTED_MUTANTS, "mutation battery manifest changed")
    adjudication = data["adjudication"]
    require(adjudication["invalid_reason_priority"] == EXPECTED_INVALID_REASONS,
            "invalid-reason priority changed")
    require(adjudication["scientific_decision_order"] == EXPECTED_SCIENTIFIC_TOKENS,
            "scientific decision priority changed")
    require(set(adjudication["definitions"]) == set(EXPECTED_SCIENTIFIC_TOKENS),
            "scientific token definitions incomplete")
    require(adjudication["tokens_mutually_exclusive_and_exhaustive"] is True,
            "adjudication is not exhaustive")
    require(adjudication["no_posthoc_threshold_or_window_changes"] is True,
            "post-hoc model/window changes admitted")

    forbidden_claims = " ".join(data["claim_ceiling"]["forbids"])
    for phrase in [
        "rigorous BKT theorem",
        "protected memory",
        "unbounded capacity",
        "protected-rank growth",
        "NPD",
    ]:
        require(phrase in forbidden_claims, f"claim ceiling missing: {phrase}")


def mutation_functions() -> list[tuple[str, Callable[[dict[str, Any]], None]]]:
    def authority(data: dict[str, Any]) -> None:
        data["execution_authorized"] = True

    def prior_collision(data: dict[str, Any]) -> None:
        data["provenance_and_freshness"]["prior_seed_union"].append(271)

    def trajectory_formula(data: dict[str, Any]) -> None:
        data["provenance_and_freshness"]["explicit_trajectory_seeds"][0] += 1

    def census_digest(data: dict[str, Any]) -> None:
        data["provenance_and_freshness"]["seed_census_sha256"] = "0" * 64

    def drop_nonpositive(data: dict[str, Any]) -> None:
        data["spatial_channel"]["nonpositive_policy"] = "drop nonpositive points"

    def absolute_acf(data: dict[str, Any]) -> None:
        data["gauge_contract"]["absolute_value_forbidden"] = False

    def disable_gauge(data: dict[str, Any]) -> None:
        data["gauge_contract"]["r_gauge_min"] = 0

    def cap_imputation(data: dict[str, Any]) -> None:
        data["relaxation_and_censoring"]["forbid_cap_imputation"] = False

    def second_z(data: dict[str, Any]) -> None:
        data["relaxation_and_censoring"]["single_source_rule"] = "a second z rule is allowed"

    def widen_dynamic(data: dict[str, Any]) -> None:
        data["dynamic_scaling_equivalence"]["equivalence_margin"] = 0.2

    def confirm_helicity(data: dict[str, Any]) -> None:
        data["helicity_channel"]["comparison_to_two_over_pi"] = "CONFIRMED by containment"

    def clip_task(data: dict[str, Any]) -> None:
        data["connected_task_signal_optional"]["clipping_or_absolute_value_forbidden"] = False

    def drop_receipt(data: dict[str, Any]) -> None:
        data["semantic_record_contract"]["required_receipts"].pop()

    functions = [
        authority,
        prior_collision,
        trajectory_formula,
        census_digest,
        drop_nonpositive,
        absolute_acf,
        disable_gauge,
        cap_imputation,
        second_z,
        widen_dynamic,
        confirm_helicity,
        clip_task,
        drop_receipt,
    ]
    return list(zip(EXPECTED_MUTANTS, functions, strict=True))


def run_mutation_battery(data: dict[str, Any], schema: dict[str, Any]) -> list[str]:
    rejected: list[str] = []
    for mutant_id, mutate in mutation_functions():
        mutant = copy.deepcopy(data)
        mutate(mutant)
        try:
            validate(mutant, schema, check_files=False)
        except PreregError:
            rejected.append(mutant_id)
        else:
            raise PreregError(f"mutation escaped semantic checker: {mutant_id}")
    return rejected


def main() -> None:
    prereg_raw = PREREG.read_bytes()
    schema_raw = SCHEMA.read_bytes()
    data = json.loads(prereg_raw)
    schema = json.loads(schema_raw)
    try:
        validate(data, schema, check_files=True)
        rejected = run_mutation_battery(data, schema)
    except (KeyError, TypeError, json.JSONDecodeError, OSError, PreregError) as error:
        raise SystemExit(f"PREREG CHECK FAILED: {error}") from error

    print("PREREG SEMANTIC CHECK PASSED")
    print(f"prereg_path={PREREG}")
    print(f"prereg_sha256={sha256_bytes(prereg_raw)}")
    print(f"schema_path={SCHEMA}")
    print(f"schema_sha256={sha256_bytes(schema_raw)}")
    print(f"mutants_rejected={len(rejected)}/{len(EXPECTED_MUTANTS)}")
    print("execution_authorized=false")


if __name__ == "__main__":
    main()

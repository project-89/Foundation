#!/usr/bin/env python3
"""Fail-closed semantic checker for the unexecuted joint BKT preregistration.

The checker validates schema, provenance, complete seed derivation, censor/adjudication semantics,
and a hostile in-memory mutation battery.  It does not simulate, fit, unblind, authorize, or execute
the experiment.
"""

from __future__ import annotations

import ast
import copy
import hashlib
import json
import math
from pathlib import Path
import re
from typing import Any, Callable

try:
    from . import joint_analysis
except ImportError:
    import joint_analysis  # type: ignore[no-redef]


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


def require_exact_keys(value: Any, expected: set[str], path: str) -> None:
    require(isinstance(value, dict), f"{path} must be an object")
    require(set(value) == expected, f"{path} keys changed")


def python_rng_argument_expressions(raw: str) -> list[str]:
    tree = ast.parse(raw)
    found: list[tuple[int, str]] = []
    for node in ast.walk(tree):
        if (
            isinstance(node, ast.Call)
            and isinstance(node.func, ast.Attribute)
            and node.func.attr == "default_rng"
        ):
            require(len(node.args) == 1, "default_rng call must have exactly one positional seed")
            expression = ast.get_source_segment(raw, node.args[0])
            require(expression is not None, "could not recover default_rng seed expression")
            found.append((node.lineno, expression))
    return [expression for _, expression in sorted(found)]


def python_keyword_seed_expressions(raw: str) -> list[str]:
    tree = ast.parse(raw)
    found: list[tuple[int, str]] = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call):
            for keyword in node.keywords:
                if keyword.arg == "seed":
                    expression = ast.get_source_segment(raw, keyword.value)
                    require(expression is not None, "could not recover indirect seed expression")
                    found.append((node.lineno, expression))
    return [expression for _, expression in sorted(found)]


def expand_seed_audit(audits: list[dict[str, Any]]) -> tuple[list[int], list[dict[str, Any]]]:
    literal_values: set[int] = set()
    ranges: list[dict[str, Any]] = []
    expanded: set[int] = set()
    for audit in audits:
        literal_values.update(audit["literal_values"])
        expanded.update(audit["literal_values"])
        for interval in audit["ranges"]:
            require(interval["start_inclusive"] < interval["stop_exclusive"], "empty seed interval")
            ranges.append(interval)
            expanded.update(range(interval["start_inclusive"], interval["stop_exclusive"]))
    return sorted(expanded), sorted(
        ranges,
        key=lambda item: (item["start_inclusive"], item["stop_exclusive"], item["source_expression"]),
    )


def scientific_predicates(
    joint_exists: bool,
    unresolved_exists: bool,
    spatial: bool,
    temporal: bool,
    helicity: bool,
) -> dict[str, bool]:
    no_beta_set = not joint_exists and not unresolved_exists
    channel_count = int(spatial) + int(temporal) + int(helicity)
    return {
        "JOINT-COMPATIBLE": joint_exists,
        "Z-CENSORED": not joint_exists and unresolved_exists,
        "SPATIAL-ONLY": no_beta_set and spatial and not temporal and not helicity,
        "TEMPORAL-ONLY": no_beta_set and temporal and not spatial and not helicity,
        "HELICITY-ONLY": no_beta_set and helicity and not spatial and not temporal,
        "NULL": no_beta_set and channel_count == 0,
        "PARTIAL": no_beta_set and channel_count >= 2,
    }


def validate_scientific_partition() -> None:
    for joint_exists in (False, True):
        for unresolved_exists in (False, True):
            for spatial in (False, True):
                for temporal in (False, True):
                    for helicity in (False, True):
                        truth = scientific_predicates(
                            joint_exists, unresolved_exists, spatial, temporal, helicity
                        )
                        require(sum(truth.values()) == 1, "scientific token partition is not exact")


def validate_nested_offset_calibration() -> None:
    """Deterministic, seedless V3 calibration of repaired nested-model gates."""
    x = [float(index) for index in range(1, 13)]
    covariance = [
        [1e-6 if row == column else 0.0 for column in range(len(x))]
        for row in range(len(x))
    ]
    pure = joint_analysis.compare_models(
        x, [0.8*value**-0.25 for value in x], covariance, channel="spatial"
    )
    require(pure["winner"] == "POWER", "seedless exact-power calibration did not select POWER")
    require(
        pure["power_margin_against_best_nonnested_alternative"] >= 6.0,
        "seedless exact-power calibration cannot pass the repaired nonnested AICc gate",
    )
    require(
        abs(pure["nested_power_with_offset"]["parameters"]["c"]) <= 1e-12,
        "seedless exact-power calibration did not recover c=0",
    )
    pure_equivalence = joint_analysis.nested_offset_equivalence_receipt(
        [-0.005 + 0.0005*index for index in range(21)]
    )
    require(pure_equivalence["passed"] is True,
            "seedless c=0 equivalence calibration cannot pass")
    for planted in (-0.06, 0.06):
        receipt = joint_analysis.compare_models(
            x,
            [0.8*value**-0.25 + planted for value in x],
            covariance,
            channel="spatial",
        )
        require(receipt["winner"] == "POWER_WITH_OFFSET",
                "seedless planted-offset calibration did not select POWER_WITH_OFFSET")
        fitted = receipt["nested_power_with_offset"]["parameters"]["c"]
        require(fitted*planted > 0.0 and abs(fitted) > 0.03,
                "seedless planted-offset calibration did not recover offset direction")
        samples = [planted-0.005 + 0.0005*index for index in range(21)]
        equivalence = joint_analysis.nested_offset_equivalence_receipt(samples)
        require(equivalence["passed"] is False,
                "seedless planted-offset calibration incorrectly passed equivalence")
        if planted > 0:
            require(equivalence["offset_ci"][0] > 0.0,
                    "positive planted-offset interval crosses zero")
        else:
            require(equivalence["offset_ci"][1] < 0.0,
                    "negative planted-offset interval crosses zero")

    for channel in ("spatial", "temporal"):
        if channel == "spatial":
            pure_values = [0.8*value**-0.25 for value in x]
        else:
            pure_values = [0.8*(1.0+value)**-0.25 for value in x]
        pure_receipt = joint_analysis.compare_models(
            x, pure_values, covariance, channel=channel
        )
        require(pure_receipt["winner"] == "POWER",
                f"seedless {channel} zero-cutoff calibration did not select POWER")
        pure_kappa = pure_receipt["nested_power_with_cutoff"]["parameters"]["kappa"]
        require(abs(pure_kappa) <= 1e-12,
                f"seedless {channel} zero-cutoff calibration did not recover kappa=0")
        pure_cutoff_equivalence = joint_analysis.nested_cutoff_equivalence_receipt(
            [0.00001*index/20.0 for index in range(21)],
            window_max=max(x),
            channel=channel,
        )
        require(pure_cutoff_equivalence["passed"] is True,
                f"seedless {channel} zero-cutoff equivalence cannot pass")
        for attenuation in (0.08, 0.16):
            if channel == "spatial":
                planted_values = [
                    0.8*value**-0.25*math.exp(-attenuation*value/max(x))
                    for value in x
                ]
            else:
                planted_values = [
                    0.8*(1.0+value)**-0.25*math.exp(-attenuation*value/max(x))
                    for value in x
                ]
            planted_receipt = joint_analysis.compare_models(
                x, planted_values, covariance, channel=channel
            )
            require(planted_receipt["winner"] == "POWER_WITH_CUTOFF",
                    f"seedless {channel} planted-cutoff calibration did not select cutoff")
            fitted_kappa = planted_receipt["nested_power_with_cutoff"]["parameters"]["kappa"]
            require(fitted_kappa*max(x) > 0.03,
                    f"seedless {channel} planted cutoff was absorbed into POWER")
            kappa_center = attenuation/max(x)
            kappa_samples = [
                kappa_center + (index-10)*0.0001/max(x)
                for index in range(21)
            ]
            cutoff_equivalence = joint_analysis.nested_cutoff_equivalence_receipt(
                kappa_samples, window_max=max(x), channel=channel
            )
            require(cutoff_equivalence["passed"] is False,
                    f"seedless {channel} planted cutoff incorrectly passed equivalence")
            require(cutoff_equivalence["attenuation_ci"][0] > 0.03,
                    f"seedless {channel} planted-cutoff interval did not clear margin")


def validate_helicity_anti_smuggling_calibration() -> None:
    """The free surface recovers planted amplitudes without a 2/pi start."""
    planted = (0.5, 2.0 / math.pi, 0.8)
    for amplitude in planted:
        rows = []
        for L in (32, 48, 64, 96, 128):
            for beta in (1.05, 1.10, 1.12, 1.14, 1.18):
                value = (
                    amplitude * (1.0 + 1.0 / (2.0 * (math.log(L) + 4.0)))
                    + 1.2 * (beta - 1.12)
                    - 0.5 * (beta - 1.12) ** 2
                )
                rows.append({"L": L, "beta": beta, "g": value})
        receipt = joint_analysis.fit_helicity_surface(rows)
        require(receipt["optimizer_initial_amplitudes"] == [0.45, 0.65, 0.85],
                "helicity fitter changed its anti-smuggling starts")
        require(receipt.get("optimizer_initial_amplitudes_executed") is True,
                "helicity fitter merely reported but did not execute its starts")
        require(receipt.get("profiled_linear_grid_guard_executed") is True,
                "helicity fitter lost its deterministic profiled grid guard")
        require(all(abs(value - 2.0/math.pi) > 1e-12
                    for value in receipt["optimizer_initial_amplitudes"]),
                "helicity fitter initialized at two over pi")
        require(abs(receipt["parameters"]["Acrit"] - amplitude) <= 0.015,
                "helicity fitter failed a planted anti-smuggling amplitude")


def validate_schema_envelope(data: dict[str, Any], schema: dict[str, Any]) -> None:
    require(schema.get("$id") == "critical-memory-bkt-joint-prereg-v3", "schema id changed")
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


def validate_nested_shape(data: dict[str, Any]) -> None:
    require_exact_keys(
        data["pre_execution_design_correction"],
        {
            "correction_id", "status", "trigger", "replaced_rule", "replacement_rule",
            "additional_static_closures",
            "science_seed_rng_initializations_before_correction",
            "scientific_outputs_examined_before_correction",
            "requires_new_prereg_software_and_execution_governance_seals",
        },
        "pre_execution_design_correction",
    )
    require_exact_keys(data["claim_ceiling"], {"tier", "permits", "forbids"}, "claim_ceiling")

    provenance = data["provenance_and_freshness"]
    require_exact_keys(
        provenance,
        {
            "census_scope", "predecessor_artifacts", "bound_artifact_seed_audit",
            "prior_seed_universe", "fresh_unit_seeds", "initialization_codes",
            "trajectory_stream_codes", "trajectory_seed_formula", "explicit_trajectory_seeds",
            "analysis_seeds", "synthetic_calibration_seeds", "all_new_seed_values",
            "collision_count", "seed_census_sha256", "freshness_rule",
        },
        "provenance_and_freshness",
    )
    for item in provenance["predecessor_artifacts"]:
        expected = {"path", "sha256", "bytes", "role"}
        if item["path"].endswith("_results.json"):
            expected.add("seed_values")
        require_exact_keys(item, expected, f"predecessor_artifacts[{item.get('path', '?')}]")
    for audit in provenance["bound_artifact_seed_audit"]:
        require_exact_keys(
            audit,
            {
                "path", "audit_kind", "literal_values", "ranges",
                "default_rng_argument_expressions", "indirect_seed_expressions",
            },
            f"bound_artifact_seed_audit[{audit.get('path', '?')}]",
        )
        for interval in audit["ranges"]:
            require_exact_keys(
                interval,
                {"start_inclusive", "stop_exclusive", "source_expression"},
                "bound_artifact_seed_audit.range",
            )
    prior = provenance["prior_seed_universe"]
    require_exact_keys(
        prior,
        {
            "literal_values", "dynamic_ranges", "expanded_count", "expanded_sha256",
            "expanded_hash_encoding",
        },
        "prior_seed_universe",
    )
    for interval in prior["dynamic_ranges"]:
        require_exact_keys(
            interval,
            {"start_inclusive", "stop_exclusive", "source_path", "source_expression"},
            "prior_seed_universe.dynamic_ranges",
        )
    require_exact_keys(provenance["initialization_codes"], {"ordered", "disordered"}, "initialization_codes")
    require_exact_keys(provenance["trajectory_stream_codes"], {"anneal", "production"}, "trajectory_stream_codes")
    require_exact_keys(
        provenance["analysis_seeds"],
        {
            "stationarity", "spatial_block_bootstrap", "temporal_block_bootstrap",
            "paired_dynamic_bootstrap", "helicity_bootstrap", "connected_task_null_bootstrap",
        },
        "analysis_seeds",
    )

    require_exact_keys(
        data["physical_object"],
        {
            "model", "dynamics", "noise_D", "bare_coupling_relation", "green_stiffness_role",
            "renormalized_stiffness_symbol", "universal_comparison_value", "comparison_value_role",
        },
        "physical_object",
    )
    cohort = data["fresh_cohort"]
    require_exact_keys(
        cohort,
        {
            "sizes_L", "betas", "critical_window_betas", "unit_seeds",
            "ordered_and_disordered_initializations", "initialization_pairing", "dt",
            "anneal_steps", "burn_steps_by_L", "production_samples", "sample_stride",
        },
        "fresh_cohort",
    )
    require_exact_keys(cohort["burn_steps_by_L"], {"32", "48", "64", "96", "128"}, "burn_steps_by_L")
    require_exact_keys(
        data["same_chain_contract"],
        {"required", "unit", "observables_from_identical_admitted_samples", "coupled_censoring", "rule"},
        "same_chain_contract",
    )
    require_exact_keys(
        data["gauge_contract"],
        {
            "phase_gauge", "r_gauge_min", "minimum_valid_origin_fraction_per_lag", "signed_acf",
            "absolute_value_forbidden", "negative_lags_or_values_policy", "failure",
        },
        "gauge_contract",
    )
    require_exact_keys(
        data["correlated_error_contract"],
        {
            "resampling_unit", "time_dependence", "spatial_sufficient_statistic_rule",
            "block_length_rule", "covariance_estimator", "covariance_regularizer",
            "likelihood",
        },
        "correlated_error_contract",
    )

    spatial = data["spatial_channel"]
    require_exact_keys(
        spatial,
        {"observable", "distance", "fit_windows", "models", "all_amplitudes_free", "nonpositive_policy", "classification", "beta_level_classification"},
        "spatial_channel",
    )
    for window in spatial["fit_windows"]:
        require_exact_keys(window, {"id", "r_min", "r_max", "minimum_points"}, "spatial.fit_window")
    require_exact_keys(
        spatial["classification"],
        {
            "nonnested_alternatives_for_delta_aicc",
            "delta_aicc_against_every_nonnested_alternative_min",
            "nested_power_with_offset_rule", "nested_power_with_cutoff_rule",
            "eta_bounds", "bootstrap_replicates",
            "bootstrap_valid_fraction_min", "window_eta_max_difference", "criterion",
        },
        "spatial.classification",
    )
    require_exact_keys(
        spatial["classification"]["nested_power_with_offset_rule"],
        {
            "model", "exact_nesting_point", "paired_bootstrap_ci_level",
            "offset_equivalence_margin_abs", "maximum_offset_ci_width", "pass_rule",
            "planted_calibration_offsets", "calibration_rule",
        },
        "spatial.classification.nested_power_with_offset_rule",
    )
    require_exact_keys(
        spatial["classification"]["nested_power_with_cutoff_rule"],
        {
            "model", "parameterization", "exact_nesting_point", "equivalence_coordinate",
            "paired_bootstrap_ci_level", "maximum_equivalent_attenuation",
            "maximum_attenuation_ci_width", "pass_rule",
            "planted_calibration_attenuations", "calibration_rule",
        },
        "spatial.classification.nested_power_with_cutoff_rule",
    )
    require_exact_keys(
        spatial["beta_level_classification"],
        {"domain", "total_size_cells_per_beta", "minimum_passing_size_cells", "rule"},
        "spatial.beta_level_classification",
    )

    temporal = data["temporal_channel"]
    require_exact_keys(
        temporal,
        {
            "observable", "estimator", "evaluated_lag_samples", "lag_grid_rule",
            "origin_bootstrap_rule", "lag_windows", "models", "nonpositive_policy",
            "classification", "beta_level_classification", "bidirectional_calibration",
        },
        "temporal_channel",
    )
    for window in temporal["lag_windows"]:
        require_exact_keys(
            window,
            {"id", "lag_min_samples", "lag_max_fraction_of_record", "minimum_time_origins"},
            "temporal.lag_window",
        )
    require_exact_keys(
        temporal["classification"],
        {
            "nonnested_alternatives_for_delta_aicc",
            "delta_aicc_against_every_nonnested_alternative_min",
            "nested_power_with_cutoff_rule", "alpha_bounds", "bootstrap_replicates",
            "bootstrap_valid_fraction_min", "window_alpha_max_difference", "criterion",
        },
        "temporal.classification",
    )
    require_exact_keys(
        temporal["beta_level_classification"],
        {"domain", "total_size_cells_per_beta", "minimum_passing_size_cells", "rule"},
        "temporal.beta_level_classification",
    )
    require_exact_keys(
        temporal["classification"]["nested_power_with_cutoff_rule"],
        {
            "model", "parameterization", "exact_nesting_point", "equivalence_coordinate",
            "paired_bootstrap_ci_level", "maximum_equivalent_attenuation",
            "maximum_attenuation_ci_width", "pass_rule",
            "planted_calibration_attenuations", "calibration_rule",
        },
        "temporal.classification.nested_power_with_cutoff_rule",
    )
    require_exact_keys(
        temporal["bidirectional_calibration"],
        {
            "required_before_unblinding", "planted_power_alphas", "planted_exponential_taus",
            "planted_signed_damped_cosines", "planted_low_magnetization_failures",
            "absolute_exponent_error_max", "correct_family_rate_min",
            "time_shuffle_false_power_rate_max", "negative_value_retention_required",
            "gauge_censor_recovery_required",
        },
        "temporal.bidirectional_calibration",
    )

    relaxation = data["relaxation_and_censoring"]
    require_exact_keys(
        relaxation,
        {
            "predicate_id", "crossing_levels_q", "crossing_definition", "absent_crossing",
            "forbid_cap_imputation", "z_model", "fit", "critical_window_total_cells",
            "critical_window_max_censored_cells", "critical_window_max_censor_fraction",
            "cell_admissible", "beta_admissible", "z_resolved_requirements",
            "single_source_rule", "failure_map",
        },
        "relaxation_and_censoring",
    )
    require_exact_keys(
        relaxation["z_resolved_requirements"],
        {
            "critical_censor_cap_passes", "beta_must_be_in_critical_window",
            "minimum_admissible_sizes", "minimum_exact_crossing_sizes_per_q",
            "minimum_total_exact_or_right_censored_sizes_per_q", "joint_fit_converged",
            "bootstrap_replicates", "bootstrap_valid_fraction_min", "z_ci_bounds",
            "z_ci_max_width", "q_specific_difference_from_shared_max",
        },
        "z_resolved_requirements",
    )
    require_exact_keys(relaxation["failure_map"], set(EXPECTED_FAILURE_MAP), "failure_map")

    require_exact_keys(
        data["dynamic_scaling_equivalence"],
        {
            "relation", "status", "paired_resampling", "cross_size_exponent_aggregation",
            "bootstrap_replicates",
            "bootstrap_valid_fraction_min", "equivalence_ci_level", "equivalence_margin",
            "maximum_ci_width", "pass_rule", "same_beta_required", "beta_colocation_tolerance",
        },
        "dynamic_scaling_equivalence",
    )
    helicity = data["helicity_channel"]
    require_exact_keys(
        helicity,
        {
            "observable", "primary_free_amplitude_surface", "free_parameters", "fit_bounds",
            "optimizer_initial_amplitudes", "stationarity_series",
            "bootstrap_replicates", "bootstrap_valid_fraction_min", "minimum_sizes",
            "minimum_admitted_cells",
            "compatibility_label", "compatibility_rule", "maximum_ci_width_for_compatibility",
            "comparison_to_two_over_pi", "anti_smuggling_synthetic_amplitudes",
            "anti_smuggling_rule",
        },
        "helicity_channel",
    )
    require_exact_keys(helicity["fit_bounds"], {"Acrit", "C", "S", "Q", "beta_c"}, "helicity.fit_bounds")

    require_exact_keys(
        data["stationarity_and_censoring"],
        {
            "blocks_per_trajectory", "diagnostics", "split_half_standardized_difference_max",
            "absolute_drift_over_record_in_sd_max", "rank_normalized_rhat_max", "bulk_ess_min",
            "minimum_admitted_unit_seeds_per_cell", "initialization_pair_standardized_difference_max",
            "cell_rule", "global_rule",
        },
        "stationarity_and_censoring",
    )
    require_exact_keys(
        data["off_critical_controls"],
        {
            "hot_betas", "hot_prediction", "cold_betas", "cold_prediction",
            "negative_instrument_controls", "control_outcomes_are_reported_not_relabelled",
        },
        "off_critical_controls",
    )
    require_exact_keys(
        data["connected_task_signal_optional"],
        {
            "enters_primary_token", "observed_metric", "null_baseline", "connected_signal",
            "nonnegative_receipt_rule", "clipping_or_absolute_value_forbidden", "failure", "ceiling",
        },
        "connected_task_signal_optional",
    )
    require_exact_keys(data["secondary_only"], {"optional_observables", "rule"}, "secondary_only")

    records = data["semantic_record_contract"]
    require_exact_keys(
        records,
        {
            "trajectory_primary_key", "required_raw_fields", "required_receipts",
            "adjudication_record_contract", "unknown_fields", "missing_or_duplicate_primary_key",
            "nonfinite_numeric",
        },
        "semantic_record_contract",
    )
    record_adjudication = records["adjudication_record_contract"]
    require_exact_keys(
        record_adjudication,
        {
            "required_fields", "allowed_fields", "beta_map_domain", "scientific_truth_domain",
            "terminal_rule", "witness_rule",
        },
        "semantic_record_contract.adjudication_record_contract",
    )

    adjudication = data["adjudication"]
    require_exact_keys(
        adjudication,
        {
            "invalid_reason_priority", "scientific_token_set", "beta_quantifiers", "definitions",
            "deterministic_algorithm", "tokens_mutually_exclusive_and_exhaustive",
            "no_posthoc_threshold_or_window_changes",
        },
        "adjudication",
    )
    require_exact_keys(
        adjudication["beta_quantifiers"],
        {
            "critical_beta_domain", "joint_passing_beta", "unresolved_colocation_beta",
            "joint_witness_selection", "z_censored_witness_selection", "global_channel_flags",
        },
        "adjudication.beta_quantifiers",
    )
    require_exact_keys(adjudication["definitions"], set(EXPECTED_SCIENTIFIC_TOKENS), "adjudication.definitions")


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
    "MUT_TERMINAL_MAP_VALUE",
    "MUT_UNKNOWN_NESTED_OVERRIDE",
    "MUT_HELICITY_COMPATIBILITY_WEAKENING",
    "MUT_ABSENT_CROSSING_AS_EXACT",
    "MUT_CLAIM_PERMIT_RIGOROUS_BKT",
    "MUT_MULTI_BETA_TOKEN_OVERLAP",
    "MUT_DROP_ADJUDICATION_FIELD",
    "MUT_HIDE_PREEXECUTION_DESIGN_CORRECTION",
    "MUT_REINTRODUCE_NESTED_MODELS_IN_AICC_GATE",
    "MUT_DROP_NESTED_OFFSET_EQUIVALENCE",
    "MUT_WIDEN_NESTED_OFFSET_EQUIVALENCE",
    "MUT_DROP_SPATIAL_CUTOFF_EQUIVALENCE",
    "MUT_WIDEN_SPATIAL_CUTOFF_EQUIVALENCE",
    "MUT_DROP_TEMPORAL_CUTOFF_EQUIVALENCE",
    "MUT_WIDEN_TEMPORAL_CUTOFF_EQUIVALENCE",
    "MUT_TEMPORAL_LAG_GRID_CHANGED",
    "MUT_TEMPORAL_ARTIFICIAL_BLOCK_JOIN",
    "MUT_SHARED_Z_POINT_SSE",
    "MUT_HELICITY_STARTS_AT_TWO_OVER_PI",
]


EXPECTED_TEMPORAL_LAGS = [
    0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 11, 13, 15, 18, 21, 24, 28, 33, 38,
    45, 52, 61, 72, 84, 98, 114, 134, 156, 182, 213, 249, 291, 340, 397,
    464, 542, 633, 739, 864, 1009, 1179, 1378, 1610, 1881, 2198, 2568, 3000,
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
    "JOINT-COMPATIBLE",
    "Z-CENSORED",
    "SPATIAL-ONLY",
    "TEMPORAL-ONLY",
    "HELICITY-ONLY",
    "NULL",
    "PARTIAL",
]


EXPECTED_CLAIM_PERMITS = [
    "finite-size evidence for colocated spatial and signed temporal algebraic envelopes",
    "an empirical paired-bootstrap equivalence test of alpha and eta divided by z",
    "an empirical compatibility comparison between a free helicity amplitude and two over pi",
]


EXPECTED_CLAIM_FORBIDS = [
    "a rigorous BKT theorem or an infinite-volume XY lower bound",
    "a proof of the Nelson-Kosterlitz jump",
    "identifying bare beta with Green-kernel or renormalized stiffness",
    "identifying autocorrelation or connected task signal with semantic or protected memory",
    "unbounded capacity in a fixed finite substrate",
    "protected-rank growth, novelty acquisition, or task generalization",
    "claiming that NPD or effective rank increased or caused memory",
]


EXPECTED_FAILURE_MAP = {
    "critical_censor_cap_failed": "INVALID-CENSOR-CAP",
    "colocated_spatial_temporal_but_Z_RESOLVED_V2_false": "Z-CENSORED",
    "no_colocated_spatial_temporal_beta": "continue channel adjudication",
}


EXPECTED_ABSENT_CROSSING = "right-censored at the maximum admitted lag"
EXPECTED_HELICITY_RULE = (
    "the free Acrit 95% paired-unit-bootstrap CI contains 0.6366197723675814 "
    "and its full width is at most 0.12"
)


EXPECTED_BETA_QUANTIFIERS = {
    "critical_beta_domain": [1.1, 1.12, 1.14, 1.18],
    "joint_passing_beta": (
        "beta is in the critical domain; spatial POWER and temporal POWER both pass at beta; "
        "Z_RESOLVED_V2 passes at beta; paired dynamic equivalence passes at beta; and a "
        "HELICITY-COMPATIBLE-WITH-2PI location lies within absolute beta distance 0.04"
    ),
    "unresolved_colocation_beta": (
        "beta is in the critical domain; spatial POWER and temporal POWER both pass at beta; "
        "and Z_RESOLVED_V2 is false at beta"
    ),
    "joint_witness_selection": (
        "the minimum numeric joint_passing_beta, or null when the set is empty"
    ),
    "z_censored_witness_selection": (
        "the minimum numeric unresolved_colocation_beta only when the joint_passing_beta set "
        "is empty, otherwise null"
    ),
    "global_channel_flags": (
        "S,T,H mean respectively that any spatial POWER flag, any temporal POWER flag, or any "
        "HELICITY-COMPATIBLE-WITH-2PI flag passes anywhere in its frozen analysis domain"
    ),
}


EXPECTED_SCIENTIFIC_DEFINITIONS = {
    "JOINT-COMPATIBLE": (
        "valid and within the critical censor cap; the joint_passing_beta set is nonempty"
    ),
    "Z-CENSORED": (
        "valid and within the critical censor cap; the joint_passing_beta set is empty and the "
        "unresolved_colocation_beta set is nonempty"
    ),
    "SPATIAL-ONLY": "valid; both beta sets are empty; S is true; T and H are false",
    "TEMPORAL-ONLY": "valid; both beta sets are empty; T is true; S and H are false",
    "HELICITY-ONLY": "valid; both beta sets are empty; H is true; S and T are false",
    "NULL": "valid; both beta sets are empty; S, T, and H are all false",
    "PARTIAL": (
        "valid; both beta sets are empty and at least two of S, T, and H are true; this includes "
        "non-colocation, resolved dynamic non-equivalence, fit-window instability, and "
        "free-helicity incompatibility"
    ),
}


EXPECTED_ADJUDICATION_ALGORITHM = (
    "emit the first present invalid reason in invalid_reason_priority; otherwise compute the two "
    "beta sets and S,T,H, require exactly one of the seven disjoint scientific definitions to be "
    "true, and emit that unique token"
)


EXPECTED_ADJUDICATION_FIELDS = [
    "invalid_reasons_present",
    "critical_censor_count",
    "critical_censor_fraction",
    "spatial_power_by_beta",
    "temporal_power_by_beta",
    "Z_RESOLVED_V2_by_beta",
    "dynamic_equivalence_by_beta",
    "helicity_compatibility_locations",
    "joint_passing_betas",
    "unresolved_colocation_betas",
    "has_spatial_power",
    "has_temporal_power",
    "has_helicity_compatibility",
    "joint_witness_beta_or_null",
    "z_censored_witness_beta_or_null",
    "scientific_predicate_truth",
    "terminal_token",
]


EXPECTED_ARTIFACT_LITERALS = {
    "docs/EDGE_MEMORY_V2_PREREG_2026-07-05.md": [42, 43, 44, 101, 102, 103],
    "docs/EDGE_MEMORY_V2_VERDICT_2026-07-05.md": [101, 102, 103],
    "docs/HELICITY_V3_PREREG_2026-07-05.md": [101, 102, 103],
    "docs/HELICITY_V4_PREREG_2026-07-08.md": [101, 102, 103, 104],
    "experiments/ep_kuramoto/edge_memory_v2.py": [
        0, 1, 2, 101, 102, 103, 801, 802, 803, 1001, 1002, 1003,
        1040, 1070, 1100, 1160, 1250, 1401, 1402, 1403, 1601, 1602, 1603, 9999,
    ],
    "experiments/ep_kuramoto/helicity_v3.py": [0, 7, 101, 102, 103, 1601, 1602, 1603],
    "experiments/ep_kuramoto/helicity_v4.py": [
        0, 1, 2, 3, 101, 102, 103, 104, 1601, 1602, 1603, 1604, 20260708,
    ],
    "experiments/ep_kuramoto/edge_memory_v2_results.json": [101, 102, 103],
    "experiments/ep_kuramoto/helicity_v3_results.json": [101, 102, 103],
    "experiments/ep_kuramoto/helicity_v4_results.json": [101, 102, 103, 104],
}


EXPECTED_RUNNER_RNG_ARGUMENTS = {
    "experiments/ep_kuramoto/edge_memory_v2.py": [
        "seed + 700", "seed + 900", "seed + 1300", "seed + 1500", "seed",
        "9999", "0", "1", "2", "seed",
    ],
    "experiments/ep_kuramoto/helicity_v3.py": ["seed + 1500", "0", "7"],
    "experiments/ep_kuramoto/helicity_v4.py": [
        "seed + 1500", "RNG_BOOT_SEED", "RNG_BOOT_SEED", "0", "seed",
    ],
}


EXPECTED_RUNNER_INDIRECT_SEEDS = {
    "experiments/ep_kuramoto/edge_memory_v2.py": [
        "1000 + int(al * 1000)", "2000 + abs(hash(kind)) % 1000",
        "101", "101", "101", "101",
    ],
    "experiments/ep_kuramoto/helicity_v3.py": ["101", "101", "101"],
    "experiments/ep_kuramoto/helicity_v4.py": ["1", "2", "3"],
}


EXPECTED_PROCESS_HASH_RANGE = {
    "start_inclusive": 2000,
    "stop_exclusive": 3000,
    "source_expression": "2000 + abs(hash(kind)) % 1000",
}


# Final defense-in-depth lock for the complete frozen semantic payload.  Explicit checks above
# provide local failure messages; this digest makes every remaining nested value fail closed too.
EXPECTED_PREREG_CANONICAL_SHA256 = (
    "b55fa0ee16b7528d3bfc3c24c38be2d9d1d40f394850fede85d3d978f4dfbd15"
)


def validate(data: dict[str, Any], schema: dict[str, Any], check_files: bool) -> None:
    validate_schema_envelope(data, schema)
    validate_nested_shape(data)

    require(data["prereg_id"] == "LM-BKT-ST-JOINT-2026-08-20-V3", "prereg id changed")
    require(data["status"] == "DRAFT_UNEXECUTED", "status must remain unexecuted")
    require(data["execution_authorized"] is False, "execution must remain unauthorized")
    require(data["frozen_by_commit_before_execution"] is True, "commit freeze gate missing")
    require(
        data["design_parent_commit"] == "8bee79321b74b7a88d967b08220792a22757684e",
        "V3 prospective-correction parent changed",
    )
    correction = data["pre_execution_design_correction"]
    require(correction["correction_id"] == "BKT-V3-NESTED-POWER-EXTENSIONS-001",
            "pre-execution correction id changed")
    require(correction["status"] == "PROSPECTIVE_BEFORE_EXECUTION",
            "pre-execution correction status changed")
    require(correction["science_seed_rng_initializations_before_correction"] == 0,
            "correction no longer predates science RNG initialization")
    require(correction["scientific_outputs_examined_before_correction"] is False,
            "correction no longer predates scientific output examination")
    require(correction["requires_new_prereg_software_and_execution_governance_seals"] is True,
            "V3 successor-governance requirement removed")
    require("exactly contains POWER at c=0" in correction["trigger"] and "kappa=1/xi" in correction["trigger"],
            "exact-nesting trigger changed")
    require("three genuinely nonnested alternatives" in correction["replacement_rule"],
            "prospective replacement rule changed")
    require(correction["additional_static_closures"] == [
        "beta-level spatial and temporal POWER flags are prospectively fixed at at least 4 passing size cells of 5 over all 9 frozen betas",
        "Z_RESOLVED_V2 uses every stationarity-and-gauge-admissible temporal size and is not conditioned on either channel POWER flag",
        "data-dependent numerical nonconvergence emits a typed unresolved false predicate while custody, provenance, or replay faults remain terminal-invalid",
    ], "pre-execution static closure list changed")
    require(
        set(data["hypothesis_bindings"]) == {"LMHYP-0006", "LMHYP-0020", "LMHYP-0021"},
        "hypothesis bindings changed",
    )
    claim = data["claim_ceiling"]
    require(claim["tier"] == "EMPIRICAL", "claim tier changed")
    require(claim["permits"] == EXPECTED_CLAIM_PERMITS, "claim permit set changed")
    require(claim["forbids"] == EXPECTED_CLAIM_FORBIDS, "claim prohibition set changed")

    provenance = data["provenance_and_freshness"]
    require(
        provenance["census_scope"]
        == "every numeric RNG initializer or seed domain declared by all ten bound predecessor artifacts: documentation and result seed labels are enumerated; every runner default_rng argument and indirect seed call is inventoried; the process-salted 2000 + abs(hash(kind)) % 1000 stream is conservatively expanded to the full integer interval 2000..2999",
        "seed census scope changed",
    )
    artifacts = provenance["predecessor_artifacts"]
    require(len(artifacts) == 10, "predecessor provenance table must contain exactly ten artifacts")
    require(len({item["path"] for item in artifacts}) == len(artifacts), "duplicate provenance path")
    require({item["path"] for item in artifacts} == set(EXPECTED_ARTIFACT_LITERALS),
            "bound predecessor artifact set changed")
    audits = provenance["bound_artifact_seed_audit"]
    require(len(audits) == 10, "bound seed audit must contain exactly ten artifacts")
    require(len({item["path"] for item in audits}) == len(audits), "duplicate seed-audit path")
    require({item["path"] for item in audits} == set(EXPECTED_ARTIFACT_LITERALS),
            "seed-audit artifact set is incomplete")
    audit_by_path = {item["path"]: item for item in audits}

    for item in artifacts:
        require(len(item["sha256"]) == 64, f"bad provenance digest: {item['path']}")
        require(item["bytes"] > 0, f"bad provenance byte count: {item['path']}")
        audit = audit_by_path[item["path"]]
        require(audit["literal_values"] == EXPECTED_ARTIFACT_LITERALS[item["path"]],
                f"seed literals incomplete: {item['path']}")
        is_runner = item["path"] in EXPECTED_RUNNER_RNG_ARGUMENTS
        is_result = item["path"].endswith("_results.json")
        expected_kind = (
            "PYTHON_RNG_INVENTORY" if is_runner else
            "RESULT_SEED_KEYS" if is_result else
            "DOCUMENT_LITERAL"
        )
        require(audit["audit_kind"] == expected_kind, f"seed audit kind changed: {item['path']}")
        require(
            audit["default_rng_argument_expressions"]
            == EXPECTED_RUNNER_RNG_ARGUMENTS.get(item["path"], []),
            f"default_rng inventory changed: {item['path']}",
        )
        require(
            audit["indirect_seed_expressions"]
            == EXPECTED_RUNNER_INDIRECT_SEEDS.get(item["path"], []),
            f"indirect seed inventory changed: {item['path']}",
        )
        expected_ranges = (
            [EXPECTED_PROCESS_HASH_RANGE]
            if item["path"] == "experiments/ep_kuramoto/edge_memory_v2.py"
            else []
        )
        require(audit["ranges"] == expected_ranges, f"dynamic seed ranges changed: {item['path']}")

        artifact_path = ROOT / item["path"]
        if check_files:
            raw = artifact_path.read_bytes()
            require(len(raw) == item["bytes"], f"provenance bytes changed: {item['path']}")
            require(sha256_bytes(raw) == item["sha256"], f"provenance hash changed: {item['path']}")
            if is_result:
                observed = sorted(recursive_seed_values(json.loads(raw)))
                require(observed == item.get("seed_values"), f"result seed census changed: {item['path']}")
                require(observed == audit["literal_values"], f"result audit seed set changed: {item['path']}")
            elif is_runner:
                source = raw.decode("utf-8")
                require(
                    python_rng_argument_expressions(source)
                    == audit["default_rng_argument_expressions"],
                    f"runner default_rng call inventory changed: {item['path']}",
                )
                require(
                    python_keyword_seed_expressions(source)
                    == audit["indirect_seed_expressions"],
                    f"runner indirect seed call inventory changed: {item['path']}",
                )
            else:
                source = raw.decode("utf-8")
                for literal in audit["literal_values"]:
                    require(
                        re.search(rf"(?<!\d){literal}(?!\d)", source) is not None,
                        f"documented seed literal missing: {item['path']}:{literal}",
                    )

    prior = provenance["prior_seed_universe"]
    expanded_prior, audit_ranges = expand_seed_audit(audits)
    audit_literal_union = sorted({value for audit in audits for value in audit["literal_values"]})
    require(prior["literal_values"] == audit_literal_union, "prior literal universe is incomplete")
    expected_prior_ranges = [
        {
            **EXPECTED_PROCESS_HASH_RANGE,
            "source_path": "experiments/ep_kuramoto/edge_memory_v2.py",
        }
    ]
    require(prior["dynamic_ranges"] == expected_prior_ranges, "prior dynamic range universe changed")
    require(audit_ranges == [EXPECTED_PROCESS_HASH_RANGE], "seed audit range expansion changed")
    require(prior["expanded_count"] == len(expanded_prior), "prior expanded seed count changed")
    require(
        prior["expanded_hash_encoding"]
        == "SHA-256 of the compact JSON array of sorted unique expanded integer values",
        "prior seed hash encoding changed",
    )
    require(
        prior["expanded_sha256"] == sha256_bytes(canonical_json(expanded_prior)),
        "prior expanded seed digest changed",
    )

    fresh_units = provenance["fresh_unit_seeds"]
    init_codes = provenance["initialization_codes"]
    stream_codes = provenance["trajectory_stream_codes"]
    require(fresh_units == [271, 277, 281, 283], "fresh unit seeds changed")
    require(init_codes == {"ordered": 0, "disordered": 1}, "initialization codes changed")
    require(stream_codes == {"anneal": 1, "production": 2}, "trajectory stream codes changed")
    require(
        provenance["trajectory_seed_formula"]
        == "fresh_unit_seed*1000 + initialization_code*100 + trajectory_stream_code",
        "trajectory seed formula text changed",
    )
    derived = sorted(
        unit * 1000 + init_code * 100 + stream_code
        for unit in fresh_units
        for init_code in init_codes.values()
        for stream_code in stream_codes.values()
    )
    require(sorted(provenance["explicit_trajectory_seeds"]) == derived, "trajectory seed formula mismatch")
    require(provenance["synthetic_calibration_seeds"] == list(range(880001, 880011)),
            "synthetic calibration seed manifest changed")
    analysis_seed_order = [
        "stationarity", "spatial_block_bootstrap", "temporal_block_bootstrap",
        "paired_dynamic_bootstrap", "helicity_bootstrap", "connected_task_null_bootstrap",
    ]
    require(
        [provenance["analysis_seeds"][name] for name in analysis_seed_order]
        == list(range(99082001, 99082007)),
        "analysis seed manifest changed",
    )
    expected_new = (
        list(fresh_units)
        + list(provenance["explicit_trajectory_seeds"])
        + list(provenance["synthetic_calibration_seeds"])
        + [provenance["analysis_seeds"][name] for name in analysis_seed_order]
    )
    require(provenance["all_new_seed_values"] == expected_new, "all-new seed manifest incomplete")
    require(len(expected_new) == len(set(expected_new)), "new seed manifest contains a collision")
    collision_count = len(set(expected_new).intersection(expanded_prior))
    require(provenance["collision_count"] == collision_count, "collision count receipt is wrong")
    require(collision_count == 0, "new/prior seed collision")
    census_payload = {
        "prior_seed_values": expanded_prior,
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
    require(
        "once for each original physical frame" in correlation["spatial_sufficient_statistic_rule"]
        and "operationally forbidden" in correlation["spatial_sufficient_statistic_rule"],
        "spatial bootstrap sufficient-statistic rule changed",
    )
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
    spatial_classification = spatial["classification"]
    expected_nonnested = {
        "EXPONENTIAL", "STRETCHED_EXPONENTIAL", "EXPONENTIAL_WITH_OFFSET",
    }
    require(set(spatial_classification["nonnested_alternatives_for_delta_aicc"]) == expected_nonnested,
            "spatial nonnested comparison set changed")
    require("POWER_WITH_OFFSET" not in spatial_classification["nonnested_alternatives_for_delta_aicc"],
            "exactly nested offset model reentered the AICc separation gate")
    require("POWER_WITH_CUTOFF" not in spatial_classification["nonnested_alternatives_for_delta_aicc"],
            "zero-boundary cutoff model reentered the AICc separation gate")
    require(spatial_classification["delta_aicc_against_every_nonnested_alternative_min"] == 6.0,
            "spatial nonnested model-separation gate changed")
    nested_offset = spatial_classification["nested_power_with_offset_rule"]
    require(nested_offset["model"] == "POWER_WITH_OFFSET", "nested offset model changed")
    require(nested_offset["exact_nesting_point"] == "c=0", "nested offset point changed")
    require(nested_offset["paired_bootstrap_ci_level"] == 0.9,
            "nested offset interval level changed")
    require(nested_offset["offset_equivalence_margin_abs"] == 0.03,
            "nested offset equivalence margin changed")
    require(nested_offset["maximum_offset_ci_width"] == 0.04,
            "nested offset maximum interval width changed")
    require(nested_offset["planted_calibration_offsets"] == [0.0, -0.06, 0.06],
            "nested offset calibration set changed")
    require("wholly inside [-0.03,0.03]" in nested_offset["pass_rule"],
            "nested offset equivalence rule weakened")
    require("entirely on the planted side of zero" in nested_offset["calibration_rule"],
            "nested offset bidirectional calibration weakened")
    spatial_cutoff = spatial_classification["nested_power_with_cutoff_rule"]
    require(spatial_cutoff["model"] == "POWER_WITH_CUTOFF", "spatial cutoff model changed")
    require("kappa=1/xi" in spatial_cutoff["parameterization"],
            "spatial cutoff parameterization changed")
    require(spatial_cutoff["exact_nesting_point"] == "kappa=0",
            "spatial cutoff nesting point changed")
    require(spatial_cutoff["equivalence_coordinate"] == "end-window attenuation h=kappa*d_max",
            "spatial cutoff equivalence coordinate changed")
    require(spatial_cutoff["paired_bootstrap_ci_level"] == 0.9,
            "spatial cutoff interval level changed")
    require(spatial_cutoff["maximum_equivalent_attenuation"] == 0.03,
            "spatial cutoff equivalence margin changed")
    require(spatial_cutoff["maximum_attenuation_ci_width"] == 0.04,
            "spatial cutoff interval width changed")
    require(spatial_cutoff["planted_calibration_attenuations"] == [0.0, 0.08, 0.16],
            "spatial cutoff calibration set changed")
    require("wholly inside [0,0.03]" in spatial_cutoff["pass_rule"],
            "spatial cutoff equivalence rule weakened")
    require("lower bound greater than 0.03" in spatial_cutoff["calibration_rule"],
            "spatial cutoff calibration weakened")
    require(spatial_classification["bootstrap_replicates"] == 2000, "spatial bootstrap changed")
    spatial_beta = spatial["beta_level_classification"]
    require(
        spatial_beta["domain"] == "all 9 frozen beta values"
        and spatial_beta["total_size_cells_per_beta"] == 5
        and spatial_beta["minimum_passing_size_cells"] == 4
        and "at least 4 of its 5 size cells" in spatial_beta["rule"],
        "spatial beta-level channel quantifier changed",
    )
    validate_nested_offset_calibration()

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
    require(temporal["evaluated_lag_samples"] == EXPECTED_TEMPORAL_LAGS,
            "temporal evaluation grid changed")
    require("complete temporal evaluation domain" in temporal["lag_grid_rule"],
            "temporal grid admitted implicit lags")
    require("true endpoint separation" in temporal["origin_bootstrap_rule"]
            and "artificial block joins" in temporal["origin_bootstrap_rule"],
            "temporal bootstrap may correlate across artificial block joins")
    require(
        "floor(start*n_lag/n_full)" in temporal["origin_bootstrap_rule"]
        and "preserving cross-lag pairing" in temporal["origin_bootstrap_rule"],
        "temporal bootstrap lost its shared normalized block-start mapping",
    )
    require("signed values are retained" in temporal["nonpositive_policy"], "signed ACF points may be dropped")
    require("absolute value" in temporal["estimator"], "absolute-value prohibition missing")
    temporal_classification = temporal["classification"]
    temporal_beta = temporal["beta_level_classification"]
    require(
        temporal_beta["domain"] == "all 9 frozen beta values"
        and temporal_beta["total_size_cells_per_beta"] == 5
        and temporal_beta["minimum_passing_size_cells"] == 4
        and "at least 4 of its 5 size cells" in temporal_beta["rule"],
        "temporal beta-level channel quantifier changed",
    )
    require(set(temporal_classification["nonnested_alternatives_for_delta_aicc"]) == {
        "EXPONENTIAL", "STRETCHED_EXPONENTIAL", "DAMPED_COSINE",
    }, "temporal nonnested comparison set changed")
    require("POWER_WITH_CUTOFF" not in temporal_classification["nonnested_alternatives_for_delta_aicc"],
            "temporal zero-boundary cutoff reentered the AICc separation gate")
    require(temporal_classification["delta_aicc_against_every_nonnested_alternative_min"] == 6.0,
            "temporal nonnested model-separation gate changed")
    temporal_cutoff = temporal_classification["nested_power_with_cutoff_rule"]
    require(temporal_cutoff["model"] == "POWER_WITH_CUTOFF", "temporal cutoff model changed")
    require("kappa=1/tau_c" in temporal_cutoff["parameterization"],
            "temporal cutoff parameterization changed")
    require(temporal_cutoff["exact_nesting_point"] == "kappa=0",
            "temporal cutoff nesting point changed")
    require(temporal_cutoff["equivalence_coordinate"] == "end-window attenuation h=kappa*t_max",
            "temporal cutoff equivalence coordinate changed")
    require(temporal_cutoff["paired_bootstrap_ci_level"] == 0.9,
            "temporal cutoff interval level changed")
    require(temporal_cutoff["maximum_equivalent_attenuation"] == 0.03,
            "temporal cutoff equivalence margin changed")
    require(temporal_cutoff["maximum_attenuation_ci_width"] == 0.04,
            "temporal cutoff interval width changed")
    require(temporal_cutoff["planted_calibration_attenuations"] == [0.0, 0.08, 0.16],
            "temporal cutoff calibration set changed")
    require("wholly inside [0,0.03]" in temporal_cutoff["pass_rule"],
            "temporal cutoff equivalence rule weakened")
    require("lower bound greater than 0.03" in temporal_cutoff["calibration_rule"],
            "temporal cutoff calibration weakened")
    require(temporal_classification["bootstrap_replicates"] == 2000, "temporal bootstrap changed")
    calibration = temporal["bidirectional_calibration"]
    require(calibration["required_before_unblinding"] is True, "calibration moved after unblinding")
    require(calibration["negative_value_retention_required"] is True, "negative-value mutant unguarded")
    require(calibration["gauge_censor_recovery_required"] is True, "gauge mutant unguarded")

    relaxation = data["relaxation_and_censoring"]
    require(relaxation["predicate_id"] == "Z_RESOLVED_V2", "z predicate identifier changed")
    require(len(relaxation["crossing_levels_q"]) == 3, "tau crossing levels changed")
    require(math.isclose(relaxation["crossing_levels_q"][-1], math.exp(-1), abs_tol=1e-15),
            "e^-1 crossing changed")
    require(relaxation["absent_crossing"] == EXPECTED_ABSENT_CROSSING,
            "absent crossing ceased to be right-censored")
    require("lognormal interval/right-censored likelihood" in relaxation["fit"]
            and "both bracketing bounds" in relaxation["fit"]
            and "survival probabilities" in relaxation["fit"],
            "shared-z fit is not the frozen censoring likelihood")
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
    require(relaxation["failure_map"] == EXPECTED_FAILURE_MAP, "z failure map changed")

    scaling = data["dynamic_scaling_equivalence"]
    require(scaling["relation"] == "delta_dynamic = alpha - eta/z", "dynamic contrast changed")
    require("never imposed" in scaling["status"], "dynamic relation leaked into fitting")
    require("jointly resample the same unit-seed" in scaling["paired_resampling"],
            "dynamic bootstrap is not paired")
    require(
        "equal-weight arithmetic mean" in scaling["cross_size_exponent_aggregation"]
        and "alpha_mean - eta_mean/shared_z" in scaling["cross_size_exponent_aggregation"],
        "dynamic cross-size aggregation is under-specified",
    )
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
    require(helicity["compatibility_rule"] == EXPECTED_HELICITY_RULE,
            "helicity compatibility rule changed")
    require(helicity["bootstrap_replicates"] == 2000, "helicity bootstrap changed")
    require(helicity["bootstrap_valid_fraction_min"] == 0.9,
            "helicity bootstrap-validity gate changed")
    require(helicity["minimum_sizes"] == 4, "helicity minimum-size gate changed")
    require(helicity["minimum_admitted_cells"] == 20,
            "helicity minimum-cell gate changed")
    require(
        helicity["anti_smuggling_synthetic_amplitudes"] == [0.5, 0.6366197723675814, 0.8],
        "helicity anti-smuggling amplitudes changed",
    )
    require(helicity["optimizer_initial_amplitudes"] == [0.45, 0.65, 0.85],
            "helicity optimizer starts changed")
    require(
        "center both lattice-current components" in helicity["stationarity_series"]
        and "mean equals the reported" in helicity["stationarity_series"],
        "helicity stationarity series is not centered on the reported observable",
    )
    require(all(abs(value-2.0/math.pi) > 1e-12
                for value in helicity["optimizer_initial_amplitudes"]),
            "helicity optimizer was initialized at two over pi")
    require("only the post-fit interval-containment receipt" in helicity["anti_smuggling_rule"],
            "helicity comparison leaked into fitting")
    forbidden_helicity_words = {"CONFIRMED", "CONVERGED", "EQUAL", "PROVEN"}
    comparison_upper = helicity["comparison_to_two_over_pi"].upper()
    require(all(word not in comparison_upper for word in forbidden_helicity_words),
            "helicity containment was promoted beyond compatibility")
    require(any(abs(x - 0.8) < 1e-12 for x in helicity["anti_smuggling_synthetic_amplitudes"]),
            "helicity anti-smuggling control missing")
    validate_helicity_anti_smuggling_calibration()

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
    record_adjudication = records["adjudication_record_contract"]
    require(record_adjudication["required_fields"] == EXPECTED_ADJUDICATION_FIELDS,
            "adjudication required-field contract changed")
    require(record_adjudication["allowed_fields"] == EXPECTED_ADJUDICATION_FIELDS,
            "adjudication allowed-field contract changed")
    require(record_adjudication["scientific_truth_domain"] == EXPECTED_SCIENTIFIC_TOKENS,
            "adjudication truth domain changed")
    require(
        record_adjudication["beta_map_domain"]
        == "every by-beta map has exactly the four keys 1.10, 1.12, 1.14, 1.18 and no others",
        "adjudication beta-map domain changed",
    )
    require(
        record_adjudication["terminal_rule"]
        == "after validity passes, scientific_predicate_truth contains exactly one true value and terminal_token equals that value; unknown or duplicate fields are INVALID-SCHEMA",
        "adjudication terminal rule changed",
    )
    require(
        record_adjudication["witness_rule"]
        == "joint_witness_beta_or_null is the smallest joint_passing_beta when nonempty, otherwise null; z_censored_witness_beta_or_null is the smallest unresolved_colocation_beta only when joint_passing_betas is empty, otherwise null",
        "adjudication witness rule changed",
    )

    require(data["validation_mutants"] == EXPECTED_MUTANTS, "mutation battery manifest changed")
    adjudication = data["adjudication"]
    require(adjudication["invalid_reason_priority"] == EXPECTED_INVALID_REASONS,
            "invalid-reason priority changed")
    require(adjudication["scientific_token_set"] == EXPECTED_SCIENTIFIC_TOKENS,
            "scientific token set changed")
    require(adjudication["beta_quantifiers"] == EXPECTED_BETA_QUANTIFIERS,
            "multi-beta quantifiers changed")
    require(adjudication["definitions"] == EXPECTED_SCIENTIFIC_DEFINITIONS,
            "scientific token definitions changed")
    require(adjudication["deterministic_algorithm"] == EXPECTED_ADJUDICATION_ALGORITHM,
            "adjudication algorithm changed")
    validate_scientific_partition()
    require(adjudication["tokens_mutually_exclusive_and_exhaustive"] is True,
            "adjudication is not exhaustive")
    require(adjudication["no_posthoc_threshold_or_window_changes"] is True,
            "post-hoc model/window changes admitted")

    forbidden_claims = " ".join(claim["forbids"])
    for phrase in [
        "rigorous BKT theorem",
        "protected memory",
        "unbounded capacity",
        "protected-rank growth",
        "NPD",
    ]:
        require(phrase in forbidden_claims, f"claim ceiling missing: {phrase}")
    require(
        sha256_bytes(canonical_json(data)) == EXPECTED_PREREG_CANONICAL_SHA256,
        "frozen canonical prereg payload changed",
    )


def mutation_functions() -> list[tuple[str, Callable[[dict[str, Any]], None]]]:
    def authority(data: dict[str, Any]) -> None:
        data["execution_authorized"] = True

    def prior_collision(data: dict[str, Any]) -> None:
        data["provenance_and_freshness"]["prior_seed_universe"]["literal_values"].append(271)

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

    def terminal_map_value(data: dict[str, Any]) -> None:
        data["relaxation_and_censoring"]["failure_map"]["critical_censor_cap_failed"] = (
            "Z-CENSORED"
        )

    def unknown_nested_override(data: dict[str, Any]) -> None:
        data["adjudication"]["terminal_override"] = "JOINT-COMPATIBLE"

    def weaken_helicity(data: dict[str, Any]) -> None:
        data["helicity_channel"]["compatibility_rule"] = (
            "the free Acrit interval contains 0.6366197723675814"
        )

    def exact_absent_crossing(data: dict[str, Any]) -> None:
        data["relaxation_and_censoring"]["absent_crossing"] = (
            "exactly imputed at the maximum admitted lag"
        )

    def permit_rigorous_bkt(data: dict[str, Any]) -> None:
        data["claim_ceiling"]["permits"].append("a rigorous BKT theorem")

    def overlap_multi_beta_tokens(data: dict[str, Any]) -> None:
        data["adjudication"]["definitions"]["Z-CENSORED"] = (
            "valid and within the critical censor cap; the unresolved_colocation_beta set is "
            "nonempty"
        )

    def drop_adjudication_field(data: dict[str, Any]) -> None:
        data["semantic_record_contract"]["adjudication_record_contract"][
            "required_fields"
        ].pop()

    def hide_preexecution_correction(data: dict[str, Any]) -> None:
        data["pre_execution_design_correction"]["scientific_outputs_examined_before_correction"] = True

    def reintroduce_nested_models_aicc(data: dict[str, Any]) -> None:
        data["spatial_channel"]["classification"]["nonnested_alternatives_for_delta_aicc"].append(
            "POWER_WITH_OFFSET"
        )
        data["temporal_channel"]["classification"]["nonnested_alternatives_for_delta_aicc"].append(
            "POWER_WITH_CUTOFF"
        )

    def drop_nested_offset_equivalence(data: dict[str, Any]) -> None:
        data["spatial_channel"]["classification"]["nested_power_with_offset_rule"]["pass_rule"] = (
            "POWER_WITH_OFFSET is ignored"
        )

    def widen_nested_offset_equivalence(data: dict[str, Any]) -> None:
        data["spatial_channel"]["classification"]["nested_power_with_offset_rule"][
            "offset_equivalence_margin_abs"
        ] = 0.3

    def drop_spatial_cutoff_equivalence(data: dict[str, Any]) -> None:
        data["spatial_channel"]["classification"]["nested_power_with_cutoff_rule"]["pass_rule"] = (
            "POWER_WITH_CUTOFF is ignored"
        )

    def widen_spatial_cutoff_equivalence(data: dict[str, Any]) -> None:
        data["spatial_channel"]["classification"]["nested_power_with_cutoff_rule"][
            "maximum_equivalent_attenuation"
        ] = 0.3

    def drop_temporal_cutoff_equivalence(data: dict[str, Any]) -> None:
        data["temporal_channel"]["classification"]["nested_power_with_cutoff_rule"]["pass_rule"] = (
            "POWER_WITH_CUTOFF is ignored"
        )

    def widen_temporal_cutoff_equivalence(data: dict[str, Any]) -> None:
        data["temporal_channel"]["classification"]["nested_power_with_cutoff_rule"][
            "maximum_equivalent_attenuation"
        ] = 0.3

    def temporal_lag_grid_changed(data: dict[str, Any]) -> None:
        data["temporal_channel"]["evaluated_lag_samples"][-1] = 2999

    def temporal_artificial_block_join(data: dict[str, Any]) -> None:
        data["temporal_channel"]["origin_bootstrap_rule"] = (
            "concatenate resampled phase blocks and score every join as physical time"
        )

    def shared_z_point_sse(data: dict[str, Any]) -> None:
        data["relaxation_and_censoring"]["fit"] = (
            "point-estimate least squares with a hinge penalty"
        )

    def helicity_starts_at_two_over_pi(data: dict[str, Any]) -> None:
        data["helicity_channel"]["optimizer_initial_amplitudes"][1] = 2.0/math.pi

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
        terminal_map_value,
        unknown_nested_override,
        weaken_helicity,
        exact_absent_crossing,
        permit_rigorous_bkt,
        overlap_multi_beta_tokens,
        drop_adjudication_field,
        hide_preexecution_correction,
        reintroduce_nested_models_aicc,
        drop_nested_offset_equivalence,
        widen_nested_offset_equivalence,
        drop_spatial_cutoff_equivalence,
        widen_spatial_cutoff_equivalence,
        drop_temporal_cutoff_equivalence,
        widen_temporal_cutoff_equivalence,
        temporal_lag_grid_changed,
        temporal_artificial_block_join,
        shared_z_point_sse,
        helicity_starts_at_two_over_pi,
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

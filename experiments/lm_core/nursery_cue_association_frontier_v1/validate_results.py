#!/usr/bin/env python3
"""Independent schema, arithmetic, pairing, terminal, and corpus validator."""

from __future__ import annotations

import argparse
import hashlib
import json
import math
from pathlib import Path
import stat
import sys
from typing import Any, Mapping, Sequence

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1 import model, runner


TOP_KEYS = {
    "claim_ceiling",
    "command_id",
    "configuration",
    "custody",
    "experiment_id",
    "governed",
    "protocol_id",
    "schema",
    "scientific_credit",
    "source_guards",
    "status",
    "summary",
    "training",
    "units",
}
UNIT_KEYS = {
    "controls",
    "degraded_cue",
    "entry_pass",
    "prefixes",
    "retained_entry_pass",
    "seed_commitment_sha256",
    "unit_index",
}
PREFIX_KEYS = {"addresses", "carrier_sha256", "summary", "targets"}
TARGET_KEYS = {"distractors", "summary"}
PAIR_KEYS = {
    "arms",
    "checksum_only",
    "mixed_initial_sha256",
    "perturbation_sha256",
    "shared_carrier_sha256",
    "trained_association_sha256",
}
ARM_KEYS = {"cue_end", "release_end"}
ENDPOINT_KEYS = {
    "addresses",
    "full_closest_address",
    "full_distance_by_address",
    "full_margin_to_second",
    "full_requested_rank",
    "full_unique",
    "output_closest_address",
    "output_distance_by_address",
    "output_margin_to_second",
    "output_requested_error",
    "output_requested_rank",
    "output_unique",
    "requested",
    "requested_output_correct",
    "state_sha256",
}
TARGET_SUMMARY_KEYS = {
    "direct",
    "learned",
    "learned_dropout",
    "learned_half_strength",
    "oracle",
    "untrained",
    "wrong_cue",
}
TRANSPORT_KEYS = {
    "cue_correct",
    "cue_fidelity",
    "cue_output_error_median",
    "entry_passed",
    "paired_no_cue_relative_advantage_median",
    "paired_untrained_relative_advantage_median",
    "release_correct",
    "release_fidelity",
    "release_fidelity_drop",
    "release_output_error_median",
    "release_passed",
    "retained_entry_passed",
    "trial_count",
}
DIRECT_KEYS = {
    "correct",
    "fidelity",
    "initial_error_median",
    "passed",
    "perturbation_sha256",
    "replicates",
    "terminal_error_median",
    "terminal_to_initial_median_ratio",
}
WRONG_KEYS = {"passed", "release_target_correct", "release_target_fidelity", "trial_count"}
PREFIX_SUMMARY_KEYS = {
    "checksum_only",
    "direct_passed",
    "learned_dropout_retained_passed",
    "learned_entry_passed",
    "learned_half_strength_retained_passed",
    "learned_retained_entry_passed",
    "oracle_entry_passed",
    "oracle_retention_passed",
    "untrained_retained_passed",
    "wrong_cue_passed",
}
CONTROL_KEYS = {
    "direct_passed",
    "oracle_entry_passed",
    "oracle_retention_passed",
    "wrong_cue_passed",
}
DEGRADED_KEYS = {"dropout_retained_pass", "half_strength_retained_pass"}
SUMMARY_KEYS = {
    "controls",
    "degraded_cue",
    "entry_pass",
    "retained_entry_pass",
    "terminal_token",
}
CONFIGURATION_KEYS = {
    "association_drive_strength",
    "cue_strength",
    "direct_duration",
    "direct_perturbation_rms",
    "direct_replicates",
    "dropout_source_mask",
    "frontier_prefixes",
    "half_cue_strength",
    "master_seed_text",
    "pair_perturbation_rms",
    "prefixes",
    "pulse_duration",
    "release_duration",
    "rk4_dt",
    "training_stage_duration",
    "training_target_clamp_schedule",
    "unit_count",
}
CUSTODY_KEYS = {
    "design_sha256",
    "formal_cue_receipt_sha256",
    "hypothesis_sha256",
    "preregistration_sha256",
    "source_manifest",
    "theory_sha256",
    "v2_model_sha256",
    "v2_result_review_sha256",
    "v2_result_sha256",
    "work_id",
    "work_spec_sha256",
}
SOURCE_GUARD_KEYS = {
    "graph",
    "structural_census_sha256",
    "v2_carrier_mechanics_imported_directly",
}


def _exact(value: Any, keys: set[str], label: str) -> dict[str, Any]:
    model.require(isinstance(value, dict) and set(value) == keys, f"{label} key census drift")
    return value


def _hex64(value: Any, label: str) -> str:
    model.require(
        isinstance(value, str)
        and len(value) == 64
        and all(character in "0123456789abcdef" for character in value),
        f"{label} digest drift",
    )
    return value


def _scalar(value: Any, label: str, *, nonnegative: bool = False) -> float:
    model.require(type(value) in (int, float) and math.isfinite(float(value)), f"{label} scalar drift")
    result = float(value)
    if nonnegative:
        model.require(result >= 0.0, f"{label} must be nonnegative")
    return result


def _close(left: Any, right: Any, tolerance: float = 1e-12) -> bool:
    return type(left) in (int, float) and abs(float(left) - float(right)) <= tolerance


def _same(actual: Mapping[str, Any], expected: Mapping[str, Any], label: str) -> None:
    model.require(set(actual) == set(expected), f"{label} key drift")
    for key, value in expected.items():
        observed = actual[key]
        if type(value) is float:
            model.require(_close(observed, value), f"{label}.{key} arithmetic drift")
        else:
            model.require(observed == value, f"{label}.{key} drift")


def _endpoint(row: Any, *, prefix: int, requested: int) -> dict[str, Any]:
    endpoint = _exact(row, ENDPOINT_KEYS, "endpoint")
    addresses = list(range(1, prefix + 1))
    model.require(endpoint["addresses"] == addresses, "endpoint address order drift")
    model.require(endpoint["requested"] == requested, "endpoint requested-address drift")
    full = endpoint["full_distance_by_address"]
    output = endpoint["output_distance_by_address"]
    model.require(
        isinstance(full, list)
        and isinstance(output, list)
        and len(full) == len(output) == prefix,
        "endpoint distance-vector census drift",
    )
    full_values = [_scalar(value, "full distance", nonnegative=True) for value in full]
    output_values = [_scalar(value, "output distance", nonnegative=True) for value in output]

    def ranking(values: Sequence[float]) -> tuple[int, float | None, int, bool]:
        order = sorted(range(prefix), key=lambda index: (values[index], addresses[index]))
        margin = None if prefix == 1 else values[order[1]] - values[order[0]]
        unique = margin is None or margin > model.TIE_TOLERANCE
        return addresses[order[0]], margin, order.index(addresses.index(requested)) + 1, unique

    full_best, full_margin, full_rank, full_unique = ranking(full_values)
    out_best, out_margin, out_rank, out_unique = ranking(output_values)
    model.require(endpoint["full_closest_address"] == full_best, "full closest drift")
    model.require(endpoint["full_requested_rank"] == full_rank, "full rank drift")
    model.require(endpoint["full_unique"] is full_unique, "full uniqueness drift")
    model.require(endpoint["output_closest_address"] == out_best, "output closest drift")
    model.require(endpoint["output_requested_rank"] == out_rank, "output rank drift")
    model.require(endpoint["output_unique"] is out_unique, "output uniqueness drift")
    model.require(
        endpoint["requested_output_correct"] is bool(out_unique and out_best == requested),
        "requested correctness drift",
    )
    model.require(
        _close(endpoint["output_requested_error"], output_values[requested - 1]),
        "requested output error drift",
    )
    if full_margin is None:
        model.require(endpoint["full_margin_to_second"] is None, "P1 full margin drift")
        model.require(endpoint["output_margin_to_second"] is None, "P1 output margin drift")
    else:
        model.require(_close(endpoint["full_margin_to_second"], full_margin), "full margin drift")
        model.require(_close(endpoint["output_margin_to_second"], out_margin), "output margin drift")
    _hex64(endpoint["state_sha256"], "endpoint state")
    return endpoint


def _transport(
    actual: Any,
    cue: Sequence[dict[str, Any]],
    release: Sequence[dict[str, Any]],
    no_cue: Sequence[dict[str, Any]],
    untrained: Sequence[dict[str, Any]] | None,
    label: str,
) -> dict[str, Any]:
    row = _exact(actual, TRANSPORT_KEYS, label)
    expected = model.transport_summary(cue, release, no_cue, untrained)
    _same(row, expected, label)
    return row


def _direct(row: Any, *, governed: bool) -> bool:
    direct = _exact(row, DIRECT_KEYS, "direct")
    replicates = model.DIRECT_REPLICATES if governed else 2
    model.require(direct["replicates"] == replicates, "direct replicate drift")
    correct = direct["correct"]
    model.require(type(correct) is int and 0 <= correct <= replicates, "direct correct drift")
    initial = _scalar(direct["initial_error_median"], "direct initial", nonnegative=True)
    terminal = _scalar(direct["terminal_error_median"], "direct terminal", nonnegative=True)
    ratio = _scalar(direct["terminal_to_initial_median_ratio"], "direct ratio", nonnegative=True)
    model.require(_close(direct["fidelity"], correct / replicates), "direct fidelity drift")
    model.require(_close(ratio, terminal / max(initial, 1e-15)), "direct ratio arithmetic drift")
    required = model.DIRECT_CORRECT_MIN if governed else replicates
    expected = bool(
        correct >= required
        and ratio <= model.DIRECT_TERMINAL_TO_INITIAL_RATIO_MAX
        and terminal <= model.DIRECT_TERMINAL_ERROR_MAX
    )
    model.require(direct["passed"] is expected, "direct pass drift")
    _hex64(direct["perturbation_sha256"], "direct perturbation")
    return expected


def _training(training: Any) -> None:
    model.require(isinstance(training, dict) and set(training) == {str(p) for p in model.ALL_PREFIXES}, "training prefix census drift")
    for prefix in model.ALL_PREFIXES:
        row = training[str(prefix)]
        model.require(
            isinstance(row, dict)
            and set(row)
            == {
                "association_sha256",
                "carrier_bytes_preserved",
                "endpoint_receipts",
                "learning_rule",
                "presentation_count",
                "target_clamp_schedule",
                "target_order",
            },
            "training receipt key drift",
        )
        _hex64(row["association_sha256"], "association")
        model.require(row["carrier_bytes_preserved"] is True, "training mutated carrier")
        model.require(
            row["learning_rule"]
            == "online_running_mean(exp(i*(output_phase-source_phase)))",
            "training learning-rule drift",
        )
        model.require(row["target_clamp_schedule"] == list(model.TRAIN_TARGET_CLAMP_SCHEDULE), "training schedule drift")
        model.require(row["target_order"] == list(range(1, prefix + 1)), "training target order drift")
        expected_count = prefix * len(model.TRAIN_TARGET_CLAMP_SCHEDULE)
        model.require(row["presentation_count"] == expected_count, "training presentation count drift")
        receipts = row["endpoint_receipts"]
        model.require(isinstance(receipts, list) and len(receipts) == expected_count, "training endpoint census drift")
        expected_rows = [
            (strength, target)
            for strength in model.TRAIN_TARGET_CLAMP_SCHEDULE
            for target in range(1, prefix + 1)
        ]
        for index, (receipt, expected) in enumerate(zip(receipts, expected_rows, strict=True), start=1):
            model.require(
                isinstance(receipt, dict)
                and set(receipt) == {"clamp_strength", "endpoint_sha256", "presentation", "target"},
                "training endpoint key drift",
            )
            model.require(receipt["presentation"] == index, "training terminal order drift")
            model.require(_close(receipt["clamp_strength"], expected[0]), "training clamp drift")
            model.require(receipt["target"] == expected[1], "training target drift")
            _hex64(receipt["endpoint_sha256"], "training endpoint")


def validate_result(result: Any, *, governed: bool) -> dict[str, Any]:
    top = _exact(result, TOP_KEYS, "result")
    model.require(model.all_finite(top), "result contains nonfinite/unsupported data")
    model.require(top["schema"] == "nursery-cue-association-frontier-v1-result-v1", "result schema drift")
    model.require(top["experiment_id"] == model.EXPERIMENT_ID, "experiment identity drift")
    model.require(top["protocol_id"] == model.PROTOCOL_ID, "protocol identity drift")
    model.require(top["command_id"] == model.COMMAND_ID, "command identity drift")
    model.require(top["governed"] is governed, "governed flag drift")
    model.require(top["scientific_credit"] is False, "result attempted scientific self-credit")
    expected_status = "scientific_execution_complete" if governed else "synthetic_source_check"
    model.require(top["status"] == expected_status, "result status drift")
    prereg = runner.load_json(ROOT / runner.PREREG_RELATIVE, "scientific preregistration")
    model.require(top["claim_ceiling"] == prereg["claim_ceiling"], "claim ceiling drift")

    config = _exact(top["configuration"], CONFIGURATION_KEYS, "configuration")
    expected_units = 4 if governed else 1
    expected_replicates = model.DIRECT_REPLICATES if governed else 2
    expected_duration = model.CUE_DURATION if governed else 0.02
    expected_direct_duration = model.v2.DIRECT_DURATION if governed else 0.02
    model.require(config["prefixes"] == list(model.ALL_PREFIXES), "prefix configuration drift")
    model.require(config["frontier_prefixes"] == list(model.FRONTIER_PREFIXES), "frontier configuration drift")
    model.require(config["unit_count"] == expected_units, "unit configuration drift")
    model.require(config["direct_replicates"] == expected_replicates, "direct replicate configuration drift")
    for key in ("pulse_duration", "release_duration"):
        model.require(_close(config[key], expected_duration), f"{key} drift")
    model.require(_close(config["direct_duration"], expected_direct_duration), "direct duration drift")
    model.require(_close(config["rk4_dt"], model.DT), "RK4 drift")
    model.require(
        _close(config["association_drive_strength"], model.ASSOCIATION_DRIVE_STRENGTH)
        and _close(config["cue_strength"], model.CUE_STRENGTH)
        and _close(config["half_cue_strength"], model.HALF_CUE_STRENGTH)
        and _close(config["direct_perturbation_rms"], model.DIRECT_PERTURBATION_RMS)
        and _close(config["pair_perturbation_rms"], model.PAIR_PERTURBATION_RMS)
        and _close(config["training_stage_duration"], model.TRAIN_STAGE_DURATION),
        "frozen scalar configuration drift",
    )
    model.require(config["training_target_clamp_schedule"] == list(model.TRAIN_TARGET_CLAMP_SCHEDULE), "training schedule config drift")
    model.require(config["dropout_source_mask"] == list(model.DROPOUT_SOURCE_MASK), "dropout mask drift")
    seed_text = list(model.SCIENTIFIC_SEED_TEXT) if governed else [str(model.SYNTHETIC_SEED)]
    model.require(config["master_seed_text"] == seed_text, "seed text config drift")

    guards = _exact(top["source_guards"], SOURCE_GUARD_KEYS, "source guards")
    model.require(guards["v2_carrier_mechanics_imported_directly"] is True, "V2 mechanics guard drift")
    model.require(guards["graph"] == model.graph_census(), "graph guard drift")
    model.require(guards["structural_census_sha256"] == model.EXPECTED_STRUCTURAL_CENSUS_SHA256, "structural digest drift")
    custody = _exact(top["custody"], CUSTODY_KEYS, "custody")
    custody_paths = {
        "design_sha256": runner.DESIGN_RELATIVE,
        "formal_cue_receipt_sha256": runner.FORMAL_RELATIVE,
        "hypothesis_sha256": runner.HYPOTHESIS_RELATIVE,
        "preregistration_sha256": runner.PREREG_RELATIVE,
        "theory_sha256": runner.THEORY_RELATIVE,
        "v2_model_sha256": runner.V2_MODEL_RELATIVE,
        "v2_result_review_sha256": runner.V2_RESULT_REVIEW_RELATIVE,
        "v2_result_sha256": runner.V2_RESULT_RELATIVE,
    }
    for key, relative in custody_paths.items():
        _hex64(custody[key], f"custody {key}")
        model.require(
            custody[key] == runner.sha256_file(ROOT / relative),
            f"custody identity drift: {key}",
        )
    if governed:
        model.require(
            isinstance(custody["work_id"], str)
            and custody["work_id"].startswith("lmw2-")
            and isinstance(custody["work_spec_sha256"], str),
            "governed Work custody drift",
        )
        _hex64(custody["work_spec_sha256"], "governed WorkSpec")
    else:
        model.require(
            custody["work_id"] is None and custody["work_spec_sha256"] is None,
            "synthetic result claimed Work custody",
        )
    source_manifest = custody["source_manifest"]
    model.require(isinstance(source_manifest, dict) and set(source_manifest) == set(runner.SOURCE_PATHS), "source manifest path census drift")
    for relative, digest in source_manifest.items():
        _hex64(digest, f"source {relative}")
        model.require(digest == runner.sha256_file(ROOT / relative), f"source identity drift: {relative}")
    _training(top["training"])

    units = top["units"]
    model.require(isinstance(units, list) and len(units) == expected_units, "unit census drift")
    direct_pairing: dict[tuple[int, int], str] = {}
    pair_pairing: dict[tuple[int, int, int], str] = {}
    recomputed_units: list[dict[str, Any]] = []
    for unit_index, unit_value in enumerate(units):
        unit = _exact(unit_value, UNIT_KEYS, "unit")
        model.require(unit["unit_index"] == unit_index, "unit order drift")
        model.require(unit["seed_commitment_sha256"] == model.seed_commitment(seed_text[unit_index]), "seed commitment drift")
        prefixes = unit["prefixes"]
        model.require(isinstance(prefixes, dict) and set(prefixes) == {str(p) for p in model.ALL_PREFIXES}, "unit prefix census drift")
        prefix_summaries: dict[int, dict[str, Any]] = {}
        for prefix in model.ALL_PREFIXES:
            row = _exact(prefixes[str(prefix)], PREFIX_KEYS, "prefix")
            addresses = list(range(1, prefix + 1))
            model.require(row["addresses"] == addresses, "prefix address drift")
            model.require(row["carrier_sha256"] == model.shared_carrier(prefix).bank.digest(), "carrier digest drift")
            targets = row["targets"]
            model.require(isinstance(targets, dict) and set(targets) == {str(a) for a in addresses}, "target census drift")
            target_summaries: list[dict[str, Any]] = []
            for target in addresses:
                target_row = _exact(targets[str(target)], TARGET_KEYS, "target")
                expected_distractors = [model.P1_SENTINEL] if prefix == 1 else [a for a in addresses if a != target]
                distractors = target_row["distractors"]
                model.require(isinstance(distractors, dict) and set(distractors) == {str(a) for a in expected_distractors}, "distractor census drift")
                arm_rows: dict[str, list[dict[str, Any]]] = {arm: [] for arm in runner.PULSE_ARMS}
                release_rows: dict[str, list[dict[str, Any]]] = {arm: [] for arm in runner.PULSE_ARMS}
                for distractor in expected_distractors:
                    pair = _exact(distractors[str(distractor)], PAIR_KEYS, "pair")
                    model.require(pair["checksum_only"] is (prefix == 1), "P1 checksum flag drift")
                    for key in ("mixed_initial_sha256", "perturbation_sha256", "shared_carrier_sha256", "trained_association_sha256"):
                        _hex64(pair[key], f"pair {key}")
                    model.require(pair["shared_carrier_sha256"] == row["carrier_sha256"], "pair carrier drift")
                    pair_key = (unit_index, target, distractor)
                    if pair_key in pair_pairing:
                        model.require(pair_pairing[pair_key] == pair["perturbation_sha256"], "cross-prefix pair-byte drift")
                    else:
                        pair_pairing[pair_key] = pair["perturbation_sha256"]
                    arms = pair["arms"]
                    model.require(isinstance(arms, dict) and set(arms) == set(runner.PULSE_ARMS), "arm census drift")
                    for arm in runner.PULSE_ARMS:
                        arm_row = _exact(arms[arm], ARM_KEYS, "arm")
                        arm_rows[arm].append(_endpoint(arm_row["cue_end"], prefix=prefix, requested=target))
                        release_rows[arm].append(_endpoint(arm_row["release_end"], prefix=prefix, requested=target))

                summary = _exact(target_row["summary"], TARGET_SUMMARY_KEYS, "target summary")
                direct_passed = _direct(summary["direct"], governed=governed)
                direct_key = (unit_index, target)
                if direct_key in direct_pairing:
                    model.require(direct_pairing[direct_key] == summary["direct"]["perturbation_sha256"], "cross-prefix direct-byte drift")
                else:
                    direct_pairing[direct_key] = summary["direct"]["perturbation_sha256"]
                no_cue = arm_rows["learned_no_cue"]
                untrained = arm_rows["untrained_correct"]
                learned = _transport(summary["learned"], arm_rows["learned_correct"], release_rows["learned_correct"], no_cue, untrained, "learned")
                learned_dropout = _transport(summary["learned_dropout"], arm_rows["learned_dropout"], release_rows["learned_dropout"], no_cue, untrained, "dropout")
                learned_half = _transport(summary["learned_half_strength"], arm_rows["learned_half_strength"], release_rows["learned_half_strength"], no_cue, untrained, "half")
                oracle = _transport(summary["oracle"], arm_rows["target_specific_oracle"], release_rows["target_specific_oracle"], no_cue, None, "oracle")
                untrained_summary = _transport(summary["untrained"], untrained, release_rows["untrained_correct"], no_cue, None, "untrained")
                wrong = _exact(summary["wrong_cue"], WRONG_KEYS, "wrong cue")
                expected_wrong = model.wrong_cue_summary(release_rows["learned_wrong"])
                _same(wrong, expected_wrong, "wrong cue")
                target_summaries.append(
                    {
                        "direct": direct_passed,
                        "dropout": learned_dropout["retained_entry_passed"],
                        "entry": learned["entry_passed"],
                        "half": learned_half["retained_entry_passed"],
                        "oracle_entry": oracle["entry_passed"],
                        "oracle_retention": oracle["retained_entry_passed"],
                        "retained": learned["retained_entry_passed"],
                        "untrained": untrained_summary["retained_entry_passed"],
                        "wrong": wrong["passed"],
                    }
                )
            expected_prefix = {
                "checksum_only": prefix == 1,
                "direct_passed": all(item["direct"] for item in target_summaries),
                "learned_dropout_retained_passed": all(item["dropout"] for item in target_summaries),
                "learned_entry_passed": all(item["entry"] for item in target_summaries),
                "learned_half_strength_retained_passed": all(item["half"] for item in target_summaries),
                "learned_retained_entry_passed": all(item["retained"] for item in target_summaries),
                "oracle_entry_passed": all(item["oracle_entry"] for item in target_summaries),
                "oracle_retention_passed": all(item["oracle_retention"] for item in target_summaries),
                "untrained_retained_passed": all(item["untrained"] for item in target_summaries),
                "wrong_cue_passed": all(item["wrong"] for item in target_summaries),
            }
            prefix_summary = _exact(row["summary"], PREFIX_SUMMARY_KEYS, "prefix summary")
            _same(prefix_summary, expected_prefix, "prefix summary")
            prefix_summaries[prefix] = expected_prefix

        entry = [prefix_summaries[p]["learned_entry_passed"] for p in model.FRONTIER_PREFIXES]
        retained = [prefix_summaries[p]["learned_retained_entry_passed"] for p in model.FRONTIER_PREFIXES]
        controls = {
            "direct_passed": all(prefix_summaries[p]["direct_passed"] for p in model.ALL_PREFIXES),
            "oracle_entry_passed": all(prefix_summaries[p]["oracle_entry_passed"] for p in model.FRONTIER_PREFIXES),
            "oracle_retention_passed": all(prefix_summaries[p]["oracle_retention_passed"] for p in model.FRONTIER_PREFIXES),
            "wrong_cue_passed": all(prefix_summaries[p]["wrong_cue_passed"] for p in model.FRONTIER_PREFIXES),
        }
        degraded = {
            "dropout_retained_pass": [prefix_summaries[p]["learned_dropout_retained_passed"] for p in model.FRONTIER_PREFIXES],
            "half_strength_retained_pass": [prefix_summaries[p]["learned_half_strength_retained_passed"] for p in model.FRONTIER_PREFIXES],
        }
        _same(_exact(unit["controls"], CONTROL_KEYS, "unit controls"), controls, "unit controls")
        model.require(unit["entry_pass"] == entry, "unit entry vector drift")
        model.require(unit["retained_entry_pass"] == retained, "unit retention vector drift")
        model.require(_exact(unit["degraded_cue"], DEGRADED_KEYS, "unit degraded") == degraded, "unit degraded vector drift")
        recomputed_units.append({"controls": controls, "degraded_cue": degraded, "entry_pass": entry, "retained_entry_pass": retained})

    controls = {key: all(unit["controls"][key] for unit in recomputed_units) for key in CONTROL_KEYS}
    entry = [all(unit["entry_pass"][index] for unit in recomputed_units) for index in range(4)]
    retained = [all(unit["retained_entry_pass"][index] for unit in recomputed_units) for index in range(4)]
    degraded = {
        key: [all(unit["degraded_cue"][key][index] for unit in recomputed_units) for index in range(4)]
        for key in DEGRADED_KEYS
    }
    terminal = model.classify_terminal(
        direct_passed=controls["direct_passed"],
        oracle_entry_passed=controls["oracle_entry_passed"],
        oracle_retention_passed=controls["oracle_retention_passed"],
        wrong_cue_passed=controls["wrong_cue_passed"],
        entry_pass=entry,
        retained_entry_pass=retained,
    )
    summary = _exact(top["summary"], SUMMARY_KEYS, "summary")
    _same(summary["controls"], controls, "summary controls")
    model.require(summary["entry_pass"] == entry, "summary entry drift")
    model.require(summary["retained_entry_pass"] == retained, "summary retention drift")
    model.require(summary["degraded_cue"] == degraded, "summary degraded drift")
    model.require(summary["terminal_token"] == terminal, "terminal drift")
    model.require(terminal in model.TERMINAL_TOKENS, "terminal outside frozen vocabulary")
    return top


def _sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_corpus(out: Path, *, governed: bool) -> dict[str, Any]:
    model.require(out.is_dir(), "result root missing")
    actual = sorted(path.name for path in out.iterdir())
    model.require(actual == sorted(runner.OUTPUT_FILES), "four-file corpus drift")
    total = 0
    for name in actual:
        info = (out / name).stat(follow_symlinks=False)
        model.require(stat.S_ISREG(info.st_mode) and info.st_nlink == 1, "corpus file type drift")
        model.require(info.st_mode & 0o222 == 0, "corpus file is writable")
        total += info.st_size
    model.require(total <= runner.OUTPUT_LIMIT_BYTES, "corpus byte ceiling exceeded")
    result = json.loads((out / "result.json").read_text(encoding="utf-8"))
    validate_result(result, governed=governed)
    manifest = json.loads((out / "output-manifest.json").read_text(encoding="utf-8"))
    complete = json.loads((out / "COMPLETE.json").read_text(encoding="utf-8"))
    _exact(
        manifest,
        {
            "covered_bytes",
            "credit",
            "exclusions",
            "file_count",
            "files",
            "result_path",
            "result_sha256",
            "schema",
        },
        "output manifest",
    )
    model.require(
        manifest["schema"]
        == "nursery-cue-association-frontier-v1-output-manifest-v1"
        and manifest["credit"] is False
        and manifest["exclusions"] == ["output-manifest.json", "COMPLETE.json"]
        and manifest["file_count"] == 2
        and manifest["result_path"] == "result.json",
        "output manifest contract drift",
    )
    expected_covered = []
    for name in ("EXPERIMENT_JOURNAL.md", "result.json"):
        expected_covered.append(
            {
                "bytes": (out / name).stat().st_size,
                "path": name,
                "sha256": _sha256(out / name),
            }
        )
    expected_covered.sort(key=lambda row: row["path"])
    model.require(
        manifest["files"] == expected_covered
        and manifest["covered_bytes"] == sum(row["bytes"] for row in expected_covered),
        "output manifest coverage drift",
    )
    _exact(
        complete,
        {
            "credit",
            "output_manifest_sha256",
            "result_sha256",
            "schema",
            "terminal_token",
        },
        "completion marker",
    )
    model.require(
        complete["schema"] == "nursery-cue-association-frontier-v1-complete-v1"
        and complete["credit"] is False,
        "completion marker contract drift",
    )
    model.require(manifest["result_sha256"] == _sha256(out / "result.json"), "manifest result hash drift")
    model.require(complete["result_sha256"] == manifest["result_sha256"], "complete result hash drift")
    model.require(complete["output_manifest_sha256"] == _sha256(out / "output-manifest.json"), "complete manifest hash drift")
    model.require(complete["terminal_token"] == result["summary"]["terminal_token"], "complete terminal drift")
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--result-dir", type=Path, required=True)
    parser.add_argument("--mode", choices=("governed", "synthetic"), required=True)
    args = parser.parse_args()
    result = validate_corpus(args.result_dir, governed=args.mode == "governed")
    print(
        "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_RESULT_PASS: "
        f"{result['summary']['terminal_token']} {_sha256(args.result_dir / 'result.json')}"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.AssociationError, OSError, ValueError, json.JSONDecodeError) as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)

#!/usr/bin/env python3
"""Fail-closed validation for the compact multiwell result corpus."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import stat
import sys
from typing import Any

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_multiwell_append_recall_v1 import model, runner


FORBIDDEN_KEYS = {
    "states",
    "trajectories",
    "matrices",
    "checkpoints",
    "per_step",
    "raw_chains",
    "noise_arrays",
}


def _close(left: float, right: float, tolerance: float = 1e-12) -> bool:
    return abs(float(left) - float(right)) <= tolerance


def _direct_pass(row: dict[str, Any]) -> bool:
    replicates = int(row["replicates"])
    correct = int(row["correct"])
    initial = float(row["initial_error_median"])
    terminal = float(row["terminal_error_median"])
    expected = bool(
        correct >= __import__("math").ceil(0.9375 * replicates)
        and terminal <= 0.10 * initial
        and terminal <= 0.03
    )
    model.require(_close(row["fidelity"], correct / replicates), "direct fidelity arithmetic drift")
    model.require(
        _close(row["terminal_to_initial_median_ratio"], terminal / max(initial, 1e-15)),
        "direct error-ratio arithmetic drift",
    )
    model.require(row["passed"] is expected, "direct gate boolean drift")
    return expected


def _cue_pass(row: dict[str, Any]) -> tuple[bool, bool]:
    count = int(row["distractor_count"])
    model.require(count > 0, "cue cell has no distractors")
    cue = row["cue"]
    withdrawal = row["withdrawal"]
    cue_fidelity = int(cue["correct"]) / count
    withdrawal_fidelity = int(withdrawal["correct"]) / count
    model.require(_close(cue["fidelity"], cue_fidelity), "cue fidelity arithmetic drift")
    model.require(
        _close(withdrawal["fidelity"], withdrawal_fidelity),
        "withdrawal fidelity arithmetic drift",
    )
    model.require(
        _close(withdrawal["fidelity_drop"], cue_fidelity - withdrawal_fidelity),
        "withdrawal drop arithmetic drift",
    )
    cue_expected = bool(
        cue_fidelity >= 0.75
        and float(cue["output_error_median"]) <= 0.25
        and float(cue["paired_no_cue_relative_advantage_median"]) >= 0.30
    )
    withdrawal_expected = bool(
        withdrawal_fidelity >= 0.75
        and float(withdrawal["output_error_median"]) <= 0.25
        and cue_fidelity - withdrawal_fidelity <= 0.05 + 1e-15
    )
    model.require(cue["passed"] is cue_expected, "cue gate boolean drift")
    model.require(
        withdrawal["passed"] is withdrawal_expected,
        "withdrawal gate boolean drift",
    )
    per_distractor = row.get("per_distractor_perturbation_sha256")
    model.require(
        isinstance(per_distractor, dict)
        and len(per_distractor) == count
        and all(isinstance(value, str) and len(value) == 64 for value in per_distractor.values()),
        "per-distractor pairing receipt drift",
    )
    return cue_expected, withdrawal_expected


def _structural_pass(row: dict[str, Any]) -> tuple[bool, bool]:
    stationarity = bool(
        float(row["energy_abs"]) <= 1e-12
        and float(row["gradient_rms"]) <= 1e-11
    )
    margin = float(row["transverse_min_eigenvalue"]) >= model.TRANSVERSE_GATE
    return stationarity, margin


def _mean_cell_fidelity(cells: dict[str, Any], addresses: tuple[int, ...], phase: str) -> float:
    values: list[float] = []
    for address in addresses:
        cell = cells[str(address)]
        if phase == "direct":
            values.append(float(cell["direct"]["fidelity"]))
        else:
            values.append(float(cell["cue_withdrawal"][phase]["fidelity"]))
    return sum(values) / len(values)


def recompute_unit(unit: dict[str, Any]) -> tuple[dict[str, bool], bool]:
    prefixes = unit["prefixes"]
    model.require(set(prefixes) == {"1", "2", "3", "4", "5"}, "prefix census drift")
    all_stationary = True
    all_margin = True
    all_direct = True
    for prefix in range(1, 6):
        record = prefixes[str(prefix)]
        expected_receipt = runner._prefix_receipt(prefix)
        model.require(record["memory_receipt"] == expected_receipt, "memory receipt drift")
        structural_cells = record["structural"]["cells"]
        expected_addresses = {str(address) for address in range(1, prefix + 1)}
        model.require(set(structural_cells) == expected_addresses, "structural cell census drift")
        stationarity_rows: list[bool] = []
        margin_rows: list[bool] = []
        for row in structural_cells.values():
            stationarity, margin = _structural_pass(row)
            stationarity_rows.append(stationarity)
            margin_rows.append(margin)
        model.require(
            record["structural"]["stationarity_passed"] is all(stationarity_rows),
            "stationarity aggregate drift",
        )
        model.require(
            record["structural"]["margin_passed"] is all(margin_rows),
            "margin aggregate drift",
        )
        all_stationary = all_stationary and all(stationarity_rows)
        all_margin = all_margin and all(margin_rows)
        dynamic_cells = record["dynamic"]["cells"]
        model.require(set(dynamic_cells) == expected_addresses, "dynamic cell census drift")
        direct_rows = [_direct_pass(cell["direct"]) for cell in dynamic_cells.values()]
        model.require(
            record["dynamic"]["pooled"]["direct_passed"] is all(direct_rows),
            "direct aggregate drift",
        )
        all_direct = all_direct and all(direct_rows)
        if prefix in (4, 5):
            cue_rows = [_cue_pass(cell["cue_withdrawal"]) for cell in dynamic_cells.values()]
            model.require(
                record["dynamic"]["pooled"]["cue_passed"]
                is all(row[0] for row in cue_rows),
                "cue aggregate drift",
            )
            model.require(
                record["dynamic"]["pooled"]["withdrawal_passed"]
                is all(row[1] for row in cue_rows),
                "withdrawal aggregate drift",
            )
        else:
            model.require(
                all(cell["cue_withdrawal"] is None for cell in dynamic_cells.values()),
                "early prefix unexpectedly contains cue evidence",
            )

    p4 = prefixes["4"]["dynamic"]["cells"]
    p5 = prefixes["5"]["dynamic"]["cells"]
    old = (1, 2, 3, 4)
    direct_drop = _mean_cell_fidelity(p4, old, "direct") - _mean_cell_fidelity(
        p5, old, "direct"
    )
    cue_drop = _mean_cell_fidelity(p4, old, "cue") - _mean_cell_fidelity(p5, old, "cue")
    withdrawal_drop = _mean_cell_fidelity(
        p4, old, "withdrawal"
    ) - _mean_cell_fidelity(p5, old, "withdrawal")
    append = unit["append"]
    model.require(_close(append["old_direct_fidelity_drop"], direct_drop), "append direct-drop drift")
    model.require(_close(append["old_cue_fidelity_drop"], cue_drop), "append cue-drop drift")
    model.require(
        _close(append["old_withdrawal_fidelity_drop"], withdrawal_drop),
        "append withdrawal-drop drift",
    )
    direct_paired = all(
        p4[str(address)]["direct"]["perturbation_sha256"]
        == p5[str(address)]["direct"]["perturbation_sha256"]
        for address in old
    )
    cue_paired = all(
        all(
            p5[str(address)]["cue_withdrawal"][
                "per_distractor_perturbation_sha256"
            ].get(distractor)
            == digest
            for distractor, digest in p4[str(address)]["cue_withdrawal"][
                "per_distractor_perturbation_sha256"
            ].items()
        )
        for address in old
    )
    model.require(append["paired_direct_bytes_preserved"] is direct_paired, "append direct pairing drift")
    model.require(
        append["paired_existing_distractor_bytes_preserved"] is cue_paired,
        "append cue pairing drift",
    )
    receipt_paired = prefixes["4"]["memory_receipt"]["row_receipts"] == prefixes["5"][
        "memory_receipt"
    ]["row_receipts"][:4]
    model.require(append["prefix_bytes_preserved"] is receipt_paired, "append row pairing drift")
    new = p5["5"]
    new_cue, new_withdrawal = _cue_pass(new["cue_withdrawal"])
    append_expected = bool(
        receipt_paired
        and direct_paired
        and cue_paired
        and direct_drop <= 0.05 + 1e-15
        and cue_drop <= 0.10 + 1e-15
        and withdrawal_drop <= 0.10 + 1e-15
        and _direct_pass(new["direct"])
        and new_cue
        and new_withdrawal
    )
    model.require(append["passed"] is append_expected, "append gate boolean drift")

    controls = unit["controls"]
    if not controls:
        control_valid = True
        specificity = True
    else:
        model.require(
            set(controls)
            == {"unwritten", "edge_label_scramble", "overwrite", "additive_pairwise", "supported_oracle", "nested_ep"},
            "control census drift",
        )
        unwritten = controls["unwritten"]
        _cue_pass(unwritten["dynamic"]["cue_withdrawal"])
        unwritten_expected = bool(
            float(unwritten["dynamic"]["cue_withdrawal"]["withdrawal"]["fidelity"])
            <= 0.25
            and float(unwritten["structural"]["gradient_rms"]) > 0.10
        )
        model.require(unwritten["passed"] is unwritten_expected, "unwritten control drift")
        scramble = controls["edge_label_scramble"]
        scramble_structural = [
            _structural_pass(row) for row in scramble["structural"]["cells"].values()
        ]
        scramble_direct = [
            _direct_pass(cell["direct"]) for cell in scramble["dynamic"]["cells"].values()
        ]
        scramble_cue = [
            _cue_pass(cell["cue_withdrawal"])
            for cell in scramble["dynamic"]["cells"].values()
        ]
        scramble_full = bool(
            all(row[0] for row in scramble_structural)
            and all(row[1] for row in scramble_structural)
            and all(scramble_direct)
            and all(row[0] for row in scramble_cue)
            and all(row[1] for row in scramble_cue)
        )
        model.require(scramble["full_stack_passed"] is scramble_full, "scramble stack drift")
        model.require(scramble["passed"] is (not scramble_full), "scramble control drift")
        overwrite = controls["overwrite"]
        overwrite_cells = overwrite["dynamic"]["cells"]
        for cell in overwrite_cells.values():
            _direct_pass(cell["direct"])
            _cue_pass(cell["cue_withdrawal"])
        old_max = max(
            _mean_cell_fidelity(overwrite_cells, old, "direct"),
            _mean_cell_fidelity(overwrite_cells, old, "cue"),
            _mean_cell_fidelity(overwrite_cells, old, "withdrawal"),
        )
        model.require(_close(overwrite["old_pooled_fidelity_max"], old_max), "overwrite old-fidelity drift")
        overwrite_new = overwrite_cells["5"]
        overwrite_new_cue, overwrite_new_withdrawal = _cue_pass(
            overwrite_new["cue_withdrawal"]
        )
        overwrite_expected = bool(
            _direct_pass(overwrite_new["direct"])
            and overwrite_new_cue
            and overwrite_new_withdrawal
            and old_max <= 0.25
        )
        model.require(overwrite["passed"] is overwrite_expected, "overwrite control drift")
        control_valid = bool(overwrite_expected and not scramble_full)
        specificity = unwritten_expected
    model.require(unit["control_valid"] is control_valid, "control-valid boolean drift")
    predicates = {
        "append_retention": append_expected,
        "cue_withdrawal": all(
            _cue_pass(cell["cue_withdrawal"])[1]
            for prefix in ("4", "5")
            for cell in prefixes[prefix]["dynamic"]["cells"].values()
        ),
        "direct_return": all_direct,
        "nonerasure": all_stationary and receipt_paired,
        "source_capture": all(
            _cue_pass(cell["cue_withdrawal"])[0]
            for prefix in ("4", "5")
            for cell in prefixes[prefix]["dynamic"]["cells"].values()
        ),
        "specificity": specificity,
        "transverse_margin": all_margin,
    }
    model.require(unit["predicates"] == predicates, "unit predicate projection drift")
    return predicates, control_valid


def recompute_evidence(units: list[dict[str, Any]]) -> dict[str, Any]:
    model.require(units, "unit evidence absent")
    recomputed = [recompute_unit(unit) for unit in units]
    predicates = {
        key: all(row[0][key] for row in recomputed) for key in recomputed[0][0]
    }
    control_valid = all(row[1] for row in recomputed)
    projected = [
        {"control_valid": row[1], "predicates": row[0]} for row in recomputed
    ]
    return {
        "control_valid": control_valid,
        "predicates": predicates,
        "terminal_token": runner.classify(projected),
    }


def _forbidden_key(value: Any) -> str | None:
    if isinstance(value, dict):
        for key, row in value.items():
            if key in FORBIDDEN_KEYS:
                return key
            found = _forbidden_key(row)
            if found is not None:
                return found
    elif isinstance(value, list):
        for row in value:
            found = _forbidden_key(row)
            if found is not None:
                return found
    return None


def _load_stable(path: Path, label: str) -> tuple[dict[str, Any], bytes]:
    info = path.stat(follow_symlinks=False)
    model.require(stat.S_ISREG(info.st_mode), f"{label} is not regular")
    model.require(info.st_nlink == 1, f"{label} is linked")
    model.require(info.st_mode & 0o222 == 0, f"{label} is writable")
    raw = path.read_bytes()
    model.require(len(raw) <= runner.OUTPUT_LIMIT_BYTES, f"{label} exceeds byte ceiling")
    try:
        value = json.loads(raw)
    except (UnicodeError, json.JSONDecodeError) as exc:
        raise model.MultiwellError(f"{label} is invalid JSON: {exc}") from exc
    model.require(isinstance(value, dict), f"{label} is not an object")
    model.require(raw == model.stable_json_bytes(value), f"{label} is not stable JSON")
    return value, raw


def validate_result(path: Path, *, governed: bool = True) -> dict[str, Any]:
    result, result_raw = _load_stable(path, "multiwell result")
    model.require(_forbidden_key(result) is None, "result contains a forbidden bulk key")
    model.require(model.all_finite(result), "result contains nonfinite evidence")
    model.require(result.get("schema") == "nursery-multiwell-append-recall-v1-result-v1", "result schema drift")
    model.require(result.get("experiment_id") == model.EXPERIMENT_ID, "experiment identity drift")
    model.require(result.get("governed") is governed, "governed flag drift")
    expected_status = "scientific_execution_complete" if governed else "synthetic_source_check"
    model.require(result.get("status") == expected_status, "completion status drift")
    model.require(result.get("scientific_credit") is False, "execution claimed scientific credit")
    token = result.get("terminal_token")
    model.require(token in model.TERMINAL_TOKENS and token != "INVALID_ASSAY", "invalid terminal token")
    units = result.get("units")
    model.require(isinstance(units, list) and units, "unit evidence absent")
    evidence = recompute_evidence(units)
    model.require(token == evidence["terminal_token"], "terminal classifier does not recompute")
    expected_seeds = list(runner.SCIENTIFIC_SEEDS if governed else (runner.SYNTHETIC_SEED,))
    prereg = runner.load_json(ROOT / runner.PREREG_RELATIVE, "scientific preregistration")
    expected_configuration = {
        "cue_duration": model.CUE_DURATION if governed else 0.04,
        "direct_duration": model.DIRECT_DURATION if governed else 0.04,
        "rk4_dt": model.DT,
        "replicates": 16 if governed else 2,
        "seeds": expected_seeds,
        "withdrawal_duration": model.WITHDRAW_DURATION if governed else 0.04,
    }
    model.require(result["configuration"] == expected_configuration, "configuration custody drift")
    model.require([unit["seed"] for unit in units] == expected_seeds, "unit seed order drift")
    aggregate = evidence["predicates"]
    model.require(result["summary"]["predicates"] == aggregate, "predicate aggregation drift")
    positive = token == "SUPPORTED_FIVE_MODE_MULTIWELL_APPEND_RECALL"
    model.require(result["summary"]["passed"] is positive, "summary/token mismatch")
    model.require(result.get("claim_ceiling") == prereg["claim_ceiling"], "claim ceiling drift")
    model.require(
        result["custody"]["source_manifest"] == runner.source_manifest(),
        "source manifest differs from reviewed bytes",
    )
    model.require(
        result["custody"]["design_sha256"]
        == runner.sha256_file(ROOT / runner.DESIGN_RELATIVE),
        "design receipt drift",
    )
    model.require(
        result["custody"]["hypothesis_sha256"]
        == runner.sha256_file(ROOT / runner.HYPOTHESIS_RELATIVE),
        "hypothesis receipt drift",
    )
    prereg_path = ROOT / runner.PREREG_RELATIVE
    model.require(
        result["custody"]["preregistration"]
        == {
            "bytes": prereg_path.stat().st_size,
            "path": runner.PREREG_RELATIVE.as_posix(),
            "sha256": runner.sha256_file(prereg_path),
        },
        "preregistration receipt drift",
    )
    graph = model.graph_census()
    model.require(result["custody"]["graph"] == graph, "graph census drift")
    model.require(
        result["source_guards"]
        == {
            "force_sign": model.validate_force_sign(),
            "structural_census": model.validate_structural_census(),
        },
        "source-guard receipt drift",
    )
    if governed:
        out = path.parent
        actual = sorted(row.name for row in out.iterdir())
        model.require(actual == sorted(runner.OUTPUT_FILES), "governed output census drift")
        manifest, manifest_raw = _load_stable(out / "output-manifest.json", "output manifest")
        completion, _ = _load_stable(out / "COMPLETE.json", "completion seal")
        covered = [
            runner._sealed_artifact(out / "EXPERIMENT_JOURNAL.md", "EXPERIMENT_JOURNAL.md"),
            runner._sealed_artifact(out / "result.json", "result.json"),
        ]
        covered.sort(key=lambda row: row["path"])
        expected_manifest = {
            "covered_bytes": sum(row["bytes"] for row in covered),
            "credit": False,
            "exclusions": ["output-manifest.json", "COMPLETE.json"],
            "file_count": 2,
            "files": covered,
            "result_path": "result.json",
            "result_sha256": model.sha256_bytes(result_raw),
            "schema": "nursery-multiwell-append-recall-v1-output-manifest-v1",
        }
        model.require(manifest == expected_manifest, "output manifest drift")
        model.require(
            completion
            == {
                "credit": False,
                "output_manifest_sha256": model.sha256_bytes(manifest_raw),
                "result_sha256": model.sha256_bytes(result_raw),
                "schema": "nursery-multiwell-append-recall-v1-complete-v1",
                "terminal_token": token,
            },
            "completion hash chain drift",
        )
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--result", type=Path, required=True)
    parser.add_argument("--synthetic", action="store_true")
    args = parser.parse_args()
    path = args.result
    if not args.synthetic:
        expected = ROOT / runner.GOVERNED_OUTPUT / "result.json"
        model.require(path.resolve() == expected.resolve(), "result is outside governed output")
    result = validate_result(path, governed=not args.synthetic)
    print(
        f"MULTIWELL_APPEND_RECALL_V1_RESULT_PASS: {result['terminal_token']} "
        f"{runner.sha256_file(path)}"
    )
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except model.MultiwellError as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)

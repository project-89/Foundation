#!/usr/bin/env python3
"""Independent structural/result validator for a joint BKT output volume.

Validation is read-only.  It verifies the external authorization binding, every
append-only raw chunk chain, trajectory primary-key uniqueness, raw-frame to
observable/trajectory receipt replay, the complete cohort-analysis replay, the
sealed file inventory, and deterministic adjudication replay.  It never
repairs, resumes, relabels, or authorizes a run.
"""

from __future__ import annotations

import argparse
import json
import math
import os
import stat
import sys
from pathlib import Path
from typing import Any, Mapping, Sequence

try:
    from . import joint_analysis, joint_runner
except ImportError:
    import joint_analysis  # type: ignore[no-redef]
    import joint_runner  # type: ignore[no-redef]


class ResultValidationError(RuntimeError):
    """The output volume is not a complete immutable scientific result."""


REQUIRED_RECEIPT_INDEX = {
    "provenance_receipt": "#/provenance_receipt",
    "seed_census_receipt": "#/seed_census_receipt",
    "same_chain_receipt": "#/same_chain_receipt",
    "stationarity_receipt": "#/stationarity_receipt",
    "gauge_receipt": "#/gauge_receipt",
    "coupled_censor_receipt": "#/coupled_censor_receipt",
    "model_comparison_receipt": "#/model_comparison_receipt",
    "Z_RESOLVED_V2_receipt": "#/Z_RESOLVED_V2_receipts",
    "paired_dynamic_equivalence_receipt": "#/paired_dynamic_equivalence_receipts",
    "helicity_compatibility_receipt": "#/helicity_compatibility_receipt",
    "adjudication_receipt": "adjudication.json",
}

ADJUDICATION_FIELDS = {
    "invalid_reasons_present", "critical_censor_count", "critical_censor_fraction",
    "spatial_power_by_beta", "temporal_power_by_beta", "Z_RESOLVED_V2_by_beta",
    "dynamic_equivalence_by_beta", "helicity_compatibility_locations",
    "joint_passing_betas", "unresolved_colocation_betas", "has_spatial_power",
    "has_temporal_power", "has_helicity_compatibility",
    "joint_witness_beta_or_null", "z_censored_witness_beta_or_null",
    "scientific_predicate_truth", "terminal_token",
}


def _require(condition: bool, message: str) -> None:
    if not condition:
        raise ResultValidationError(message)


def _read_json(path: Path, label: str, *, canonical_line: bool = True) -> dict[str, Any]:
    try:
        raw = path.read_bytes()
        return joint_runner.strict_json(raw, label, canonical_line=canonical_line)
    except (OSError, joint_runner.RunnerError) as error:
        raise ResultValidationError(f"{label} is invalid: {error}") from error


def _ensure_literal_output(output: Path) -> None:
    _require(output.is_absolute(), "output must be an absolute path")
    _require(not output.is_symlink(), "output root may not be a symlink")
    try:
        mode = output.stat().st_mode
    except OSError as error:
        raise ResultValidationError(f"output is unavailable: {error}") from error
    _require(stat.S_ISDIR(mode), "output is not a directory")
    for path in output.rglob("*"):
        _require(not path.is_symlink(), f"output contains a symlink: {path.relative_to(output)}")
        _require(path.is_dir() or path.is_file(), f"output contains a special file: {path.relative_to(output)}")


def _verify_chain(
    trajectory_dir: Path, expected_key: str, *, expected_L: int | None = None
) -> dict[str, Any]:
    chain_path = trajectory_dir / "chunk_chain.jsonl"
    try:
        lines = chain_path.read_bytes().splitlines(keepends=True)
    except OSError as error:
        raise ResultValidationError(f"chunk chain is unavailable: {error}") from error
    _require(len(lines) == 48, "trajectory chunk chain does not contain exactly 48 records")
    previous = joint_runner.ZERO_DIGEST
    next_sample = 0
    payload_paths: set[str] = set()
    for index, line in enumerate(lines):
        try:
            record = joint_runner.strict_json(line, f"chunk chain record {index}", canonical_line=True)
        except joint_runner.RunnerError as error:
            raise ResultValidationError(str(error)) from error
        expected_fields = {
            "schema_version", "trajectory_key_sha256", "chunk_index", "path", "bytes",
            "payload_sha256", "previous_record_sha256", "sample_start_inclusive",
            "sample_stop_exclusive", "record_sha256",
        }
        _require(set(record) == expected_fields, "chunk chain record has unexpected fields")
        _require(record["schema_version"] == "critical-memory-bkt-chunk-chain-record-v1", "chunk chain version changed")
        _require(record["trajectory_key_sha256"] == expected_key, "chunk chain crossed trajectory custody")
        _require(record["chunk_index"] == index, "chunk chain index is missing, duplicate, or reordered")
        _require(record["previous_record_sha256"] == previous, "chunk chain predecessor digest is broken")
        _require(record["sample_start_inclusive"] == next_sample, "chunk samples are missing, duplicate, or reordered")
        _require(record["sample_stop_exclusive"] - record["sample_start_inclusive"] == 250, "raw chunk is not exactly 250 samples")
        name = record["path"]
        _require(name == f"chunk-{index:04d}.bkt" and name not in payload_paths, "chunk path is not canonical and unique")
        payload_paths.add(name)
        path = trajectory_dir / name
        _require(path.parent == trajectory_dir and path.is_file() and not path.is_symlink(), "chunk payload is missing or nonliteral")
        raw = path.read_bytes()
        _require(record["bytes"] == len(raw), "chunk byte count changed")
        _require(record["payload_sha256"] == joint_runner.sha256_bytes(raw), "chunk payload digest changed")
        body = dict(record)
        claimed_record_sha = body.pop("record_sha256")
        observed_record_sha = joint_runner.sha256_bytes(joint_runner.canonical_bytes(body))
        _require(claimed_record_sha == observed_record_sha, "chunk record self-digest changed")
        try:
            header, arrays = joint_runner.decode_chunk(raw)
        except joint_runner.RunnerError as error:
            raise ResultValidationError(f"chunk payload is malformed: {error}") from error
        _require(header["trajectory_key_sha256"] == expected_key, "chunk header crossed trajectory custody")
        if expected_L is not None:
            _require(header["L"]==expected_L,"chunk lattice size disagrees with trajectory key")
        _require(header["chunk_index"] == index, "chunk header index disagrees with chain")
        _require(header["sample_start_inclusive"] == next_sample and header["sample_stop_exclusive"] == record["sample_stop_exclusive"], "chunk header sample interval disagrees with chain")
        _require(all(math.isfinite(value) for values in arrays.values() for value in values), "chunk contains nonfinite numeric data")
        previous = claimed_record_sha
        next_sample = record["sample_stop_exclusive"]
    actual_payloads = {path.name for path in trajectory_dir.glob("chunk-*.bkt")}
    _require(actual_payloads == payload_paths, "trajectory directory has a missing or extra raw chunk")
    _require(next_sample == 12000, "trajectory raw chain does not cover exactly 12000 samples")
    return {"chunk_count": len(lines), "sample_count": next_sample, "chain_root_sha256": previous}


def _verify_trajectory_semantic_replay(
    receipt: Mapping[str, Any], trajectory_dir: Path, chain_root_sha256: str,
    *,
    prereg: Mapping[str, Any],
    science_capability: joint_runner._ScienceCapability,
) -> None:
    """Recompute every trajectory-level receipt field from the sealed chunks."""
    primary = receipt["primary_key"]
    L = int(primary["L"])
    frames = joint_runner._load_phase_frames(trajectory_dir, L)
    raw_observables = joint_runner._load_observable_records(trajectory_dir)
    _require(len(frames) == len(raw_observables) == 12000,
             "trajectory semantic replay did not recover 12000 samples")
    cohort = prereg["fresh_cohort"]
    plan = joint_runner.TrajectoryPlan(
        L=L,
        beta=float(primary["beta"]),
        unit_seed=int(primary["unit_seed"]),
        initialization=str(primary["initialization"]),
        anneal_seed=int(primary["anneal_seed"]),
        production_seed=int(primary["production_seed"]),
        dt=float(cohort["dt"]),
        anneal_steps=int(cohort["anneal_steps"]),
        burn_steps=int(cohort["burn_steps_by_L"][str(L)]),
        production_samples=int(cohort["production_samples"]),
        sample_stride=int(cohort["sample_stride"]),
        chunk_samples=250,
    )
    try:
        dynamics_replay = joint_runner.replay_recorded_dynamics(
            plan,
            frames,
            trajectory_key_sha256=str(receipt["trajectory_key_sha256"]),
            science_capability=science_capability,
        )
    except joint_runner.RunnerError as error:
        raise ResultValidationError(f"deterministic dynamics replay failed: {error}") from error
    _require(dynamics_replay["passed"] is True,
             "deterministic dynamics replay did not pass")
    for index, (frame, recorded) in enumerate(zip(frames, raw_observables, strict=True)):
        recomputed = joint_analysis.frame_observables(frame, L)
        _require(
            joint_runner.canonical_bytes(recomputed)
            == joint_runner.canonical_bytes(recorded),
            f"raw observable payload disagrees with phase frame at sample {index}",
        )
    diagnostics = {
        name: [record[name] for record in raw_observables]
        for name in ("energy", "vortex_density", "magnetization_magnitude")
    }
    helicity = joint_analysis.helicity_from_moments(
        raw_observables, L, float(primary["beta"])
    )
    diagnostics["helicity"] = joint_analysis.helicity_stationarity_series(
        raw_observables, L, float(primary["beta"])
    )
    diagnostics["global_order_r"] = [
        record["magnetization_magnitude"] for record in raw_observables
    ]
    stationarity = joint_analysis.trajectory_stationarity(
        diagnostics, sample_stride=10
    )
    spatial_contributions = [
        joint_analysis.spatial_frame_contribution(frame, L) for frame in frames
    ]
    spatial = joint_analysis.spatial_correlation_from_contributions(
        spatial_contributions, L
    )
    temporal_lags = [
        int(value) for value in receipt["signed_temporal_correlation"]["lag_samples"]
    ]
    temporal_contributions = joint_analysis.temporal_origin_contributions(
        frames, L, lags=temporal_lags, r_gauge_min=0.1
    )
    temporal = joint_analysis.temporal_correlation_from_contributions(
        temporal_contributions, temporal_lags
    )
    temporal["site_pair_counts"] = [
        int(count) * L * L for count in temporal["gauge_valid_origins"]
    ]
    valid_fraction = [
        count / (12000 - lag)
        for lag, count in zip(
            temporal["lag_samples"], temporal["gauge_valid_origins"], strict=True
        )
    ]
    gauge_pass = all(value >= 0.8 for value in valid_fraction)
    block_size = 3000
    spatial_blocks = [
        joint_analysis.spatial_correlation_from_contributions(
            spatial_contributions[
                index * block_size:(index + 1) * block_size
            ],
            L,
        )
        for index in range(4)
    ]
    block_lags = [lag for lag in temporal_lags if lag <= 750]
    temporal_blocks = []
    for index in range(4):
        start = index * block_size
        sliced = {
            lag: temporal_contributions[lag][start:start + block_size - lag]
            for lag in block_lags
        }
        block = joint_analysis.temporal_correlation_from_contributions(
            sliced, block_lags
        )
        block["site_pair_counts"] = [
            int(count) * L * L for count in block["gauge_valid_origins"]
        ]
        temporal_blocks.append(block)
    expected = {
        "schema_version": "critical-memory-bkt-trajectory-receipt-v1",
        "primary_key": dict(primary),
        "trajectory_key_sha256": joint_runner.sha256_bytes(
            joint_runner.canonical_bytes(primary)
        ),
        "sample_count": 12000,
        "sample_stride": 10,
        "chunk_count": 48,
        "sample_chunk_sha256_chain": chain_root_sha256,
        "stationarity_receipt": stationarity,
        "gauge_receipt": {
            "minimum_required_fraction": 0.8,
            "valid_origin_fraction": valid_fraction,
            "passed": gauge_pass,
        },
        "coupled_censor_receipt": {
            "censored": not stationarity["passed"] or not gauge_pass,
            "all_channels_coupled": True,
        },
        "helicity": helicity,
        "signed_spatial_correlation": spatial,
        "signed_temporal_correlation": temporal,
        "stationarity_block_spatial": spatial_blocks,
        "stationarity_block_temporal": temporal_blocks,
    }
    _require(
        joint_runner.canonical_bytes(receipt)
        == joint_runner.canonical_bytes(expected),
        "trajectory receipt does not equal full deterministic raw-chunk replay",
    )


def _load_trajectory_receipts(path: Path) -> list[dict[str, Any]]:
    try:
        lines = path.read_bytes().splitlines(keepends=True)
    except OSError as error:
        raise ResultValidationError(f"trajectory ledger is unavailable: {error}") from error
    receipts: list[dict[str, Any]] = []
    for index, line in enumerate(lines, start=1):
        try:
            receipts.append(joint_runner.strict_json(line, f"trajectory receipt {index}", canonical_line=True))
        except joint_runner.RunnerError as error:
            raise ResultValidationError(str(error)) from error
    _require(len(receipts) == 360, "trajectory ledger does not contain exactly 360 receipts")
    return receipts


def _verify_trajectories(
    output: Path, expected_bindings: Mapping[str,str] | None = None,
    *,
    science_capability: joint_runner._ScienceCapability,
) -> dict[str, Any]:
    receipts = _load_trajectory_receipts(output / "trajectory_receipts.jsonl")
    _, prereg = joint_runner.load_and_validate_static_contract()
    expected_grid = {
        (int(L), float(beta), int(unit), initialization)
        for L in prereg["fresh_cohort"]["sizes_L"]
        for beta in prereg["fresh_cohort"]["betas"]
        for unit in prereg["fresh_cohort"]["unit_seeds"]
        for initialization in ("ordered", "disordered")
    }
    roots = output / "trajectories"
    _require(roots.is_dir() and not roots.is_symlink(), "trajectory root is missing or nonliteral")
    seen: set[str] = set()
    observed_grid: set[tuple[int,float,int,str]] = set()
    chain_roots: list[str] = []
    for receipt in receipts:
        primary = receipt.get("primary_key")
        _require(isinstance(primary, dict), "trajectory receipt lacks a primary key")
        _require(set(primary)=={
            "prereg_sha256","code_sha256","environment_sha256","L","beta","unit_seed",
            "initialization","anneal_seed","production_seed",
        },"trajectory primary key has unexpected fields")
        if expected_bindings is not None:
            for name in ("prereg_sha256","code_sha256","environment_sha256"):
                _require(primary[name]==expected_bindings[name],f"trajectory {name} binding changed")
        initialization=str(primary["initialization"])
        _require(initialization in {"ordered","disordered"},"trajectory initialization changed")
        init_code=0 if initialization=="ordered" else 1
        unit=int(primary["unit_seed"])
        _require(primary["anneal_seed"]==unit*1000+init_code*100+1,
                 "trajectory anneal seed derivation changed")
        _require(primary["production_seed"]==unit*1000+init_code*100+2,
                 "trajectory production seed derivation changed")
        grid_key = (int(primary["L"]), float(primary["beta"]), unit, initialization)
        _require(grid_key in expected_grid, "trajectory lies outside the frozen cohort grid")
        observed_grid.add(grid_key)
        digest = joint_runner.sha256_bytes(joint_runner.canonical_bytes(primary))
        _require(receipt.get("trajectory_key_sha256") == digest, "trajectory receipt does not bind its primary key")
        _require(digest not in seen, "duplicate trajectory primary key")
        seen.add(digest)
        _require(receipt.get("sample_count") == 12000 and receipt.get("sample_stride") == 10 and receipt.get("chunk_count") == 48, "trajectory receipt changed the frozen time partition")
        coupled = receipt.get("coupled_censor_receipt")
        _require(isinstance(coupled, dict) and coupled.get("all_channels_coupled") is True, "trajectory censoring is not coupled")
        _require(
            receipt.get("signed_temporal_correlation", {}).get("lag_samples")
            == prereg["temporal_channel"]["evaluated_lag_samples"],
            "trajectory temporal lag domain differs from the preregistered grid",
        )
        chain = _verify_chain(roots / digest, digest, expected_L=int(primary["L"]))
        _require(receipt.get("sample_chunk_sha256_chain") == chain["chain_root_sha256"], "trajectory receipt does not bind the raw chain root")
        _verify_trajectory_semantic_replay(
            receipt, roots / digest, chain["chain_root_sha256"],
            prereg=prereg,
            science_capability=science_capability,
        )
        chain_roots.append(chain["chain_root_sha256"])
    actual = {path.name for path in roots.iterdir() if path.is_dir()}
    _require(actual == seen, "trajectory root contains a missing or extra trajectory")
    _require(observed_grid==expected_grid,"trajectory ledger does not equal the frozen cohort grid")
    return {
        "trajectory_count": len(receipts),
        "chain_roots_sha256": joint_runner.sha256_bytes(joint_runner.canonical_bytes(sorted(chain_roots))),
    }


def _verify_manifest(output: Path) -> dict[str, Any]:
    manifest = _read_json(output / "run_manifest.json", "run manifest")
    expected_fields = {"schema_version", "allow_extra", "files", "file_count", "total_bytes", "inventory_sha256"}
    _require(set(manifest) == expected_fields, "run manifest has unexpected fields")
    _require(manifest["schema_version"] == "critical-memory-bkt-output-manifest-v1" and manifest["allow_extra"] is False, "run manifest is not fail-closed")
    files = manifest["files"]
    _require(isinstance(files, list), "run manifest files are invalid")
    _require(
        files == sorted(
            files,
            key=lambda item: str(item.get("path", ""))
            if isinstance(item, dict) else "",
        ),
        "run manifest inventory is not in canonical path order",
    )
    expected_paths: set[str] = set()
    total = 0
    for item in files:
        _require(isinstance(item, dict) and set(item) == {"path", "bytes", "sha256"}, "manifest file identity is malformed")
        relative = item["path"]
        _require(isinstance(relative, str) and not relative.startswith("/") and ".." not in Path(relative).parts, "manifest path escapes output")
        _require(relative not in expected_paths, "manifest repeats a path")
        expected_paths.add(relative)
        path = output / relative
        _require(path.is_file() and not path.is_symlink(), f"manifest file is missing: {relative}")
        raw = path.read_bytes()
        _require(item["bytes"] == len(raw) and item["sha256"] == joint_runner.sha256_bytes(raw), f"manifest identity changed: {relative}")
        total += len(raw)
    _require(manifest["file_count"] == len(files), "manifest file count changed")
    _require(manifest["total_bytes"] == total, "manifest total bytes changed")
    _require(manifest["inventory_sha256"] == joint_runner.sha256_bytes(joint_runner.canonical_bytes(files)), "manifest inventory digest changed")
    actual = {
        path.relative_to(output).as_posix()
        for path in output.rglob("*")
        if path.is_file()
        and path.relative_to(output).as_posix()
        not in {"run_manifest.json", "RUN_COMPLETE.json"}
    }
    _require(actual == expected_paths, "output contains an unsealed extra file or omits a sealed file")
    return manifest


def _verify_analysis_and_adjudication(
    output: Path, gate: joint_runner.ExecutionGate | None = None,
    *,
    science_capability: joint_runner._ScienceCapability | None = None,
) -> dict[str, Any]:
    analysis = _read_json(output / "analysis.json", "cohort analysis")
    adjudication = _read_json(output / "adjudication.json", "adjudication")
    _require(analysis.get("schema_version") == "critical-memory-bkt-cohort-analysis-v1", "cohort analysis version changed")
    _require(analysis.get("same_chain") is True and analysis.get("signed_original_scale") is True, "cohort analysis violates same-chain signed original-scale law")
    _require(analysis.get("analysis_pipeline_complete") is True,
             "cohort analysis left a preregistered pipeline component unresolved")
    _require(
        analysis.get("required_receipt_index") == REQUIRED_RECEIPT_INDEX,
        "cohort analysis does not instantiate exactly the eleven frozen receipts",
    )
    provenance = analysis.get("provenance_receipt")
    _require(
        isinstance(provenance, dict)
        and provenance.get("trajectory_primary_keys_unique") is True
        and provenance.get("complete_frozen_grid") is True
        and provenance.get("passed") is True,
        "provenance receipt is incomplete",
    )
    seed_census = analysis.get("seed_census_receipt")
    _require(
        isinstance(seed_census, dict)
        and seed_census.get("collision_count") == 0
        and seed_census.get("passed") is True
        and seed_census.get("initialized_analysis_streams") == [
            "spatial_block_bootstrap", "temporal_block_bootstrap",
            "paired_dynamic_bootstrap", "helicity_bootstrap",
        ]
        and seed_census.get("registered_but_uninstantiated_analysis_streams")
        == ["stationarity", "connected_task_null_bootstrap"],
        "seed-census receipt is incomplete or initializes an absent channel",
    )
    same_chain = analysis.get("same_chain_receipt")
    _require(
        isinstance(same_chain, dict)
        and same_chain.get("all_channels_coupled") is True
        and same_chain.get("all_model_inputs_come_from_embedded_trajectory_receipts") is True
        and same_chain.get("passed") is True,
        "same-chain receipt is incomplete",
    )
    stationarity = analysis.get("stationarity_receipt")
    gauge = analysis.get("gauge_receipt")
    coupled = analysis.get("coupled_censor_receipt")
    model_comparison = analysis.get("model_comparison_receipt")
    _require(
        isinstance(stationarity, dict)
        and stationarity.get("initialization_pair_count") == 180
        and stationarity.get("pair_receipts_embedded_in_cells") is True,
        "stationarity receipt is incomplete",
    )
    _require(
        isinstance(gauge, dict)
        and gauge.get("trajectory_count") == 360
        and gauge.get("signed_values_preserved") is True,
        "gauge receipt is incomplete",
    )
    _require(
        isinstance(coupled, dict) and coupled.get("all_channels_coupled") is True,
        "coupled-censor receipt is incomplete",
    )
    _require(
        isinstance(model_comparison, dict)
        and model_comparison.get("cell_count") == 45
        and model_comparison.get("original_scale_correlated_gls") is True
        and model_comparison.get("nonnested_aicc_and_nested_equivalence_separated") is True
        and model_comparison.get("cell_receipts_embedded") is True,
        "model-comparison receipt is incomplete",
    )
    for cell_id,cell in analysis.get("cells",{}).items():
        if not isinstance(cell,dict) or not cell.get("admissible"):
            continue
        admissions=cell.get("pair_admission_receipts")
        _require(isinstance(admissions,dict) and len(admissions)==4,
                 f"{cell_id} lacks four ordered/disordered admission receipts")
        _require(sum(bool(item.get("passed")) for item in admissions.values())==cell.get("admitted_unit_pairs"),
                 f"{cell_id} admitted-pair count disagrees with stationarity receipts")
        for window in cell.get("spatial_windows",{}).values():
            bootstrap=window.get("bootstrap",{})
            _require("nested_offset_equivalence" in bootstrap and "nested_cutoff_equivalence" in bootstrap,
                     f"{cell_id} spatial window lacks V3 nested-extension receipts")
            comparison=window.get("comparison",{})
            _require("power_margin_against_best_nonnested_alternative" in comparison,
                     f"{cell_id} spatial window lacks the repaired nonnested comparison")
            if bootstrap.get("valid_fraction",0.0) < 0.9 or bootstrap.get("unresolved_reason"):
                _require(
                    bootstrap.get("passed") is False
                    and comparison.get("nonnested_models_all_converged") is False
                    and comparison.get("unresolved_reason") == bootstrap.get("unresolved_reason"),
                    f"{cell_id} spatial unresolved window is not fail-closed",
                )
            else:
                _require(comparison.get("nonnested_models_all_converged") is True,
                         f"{cell_id} spatial window did not compare every nonnested family")
        for window in cell.get("temporal_windows",{}).values():
            bootstrap=window.get("bootstrap",{})
            _require("nested_cutoff_equivalence" in bootstrap,
                     f"{cell_id} temporal window lacks the V3 cutoff-boundary receipt")
            comparison=window.get("comparison",{})
            _require("power_margin_against_best_nonnested_alternative" in comparison,
                     f"{cell_id} temporal window lacks the repaired nonnested comparison")
            if bootstrap.get("valid_fraction",0.0) < 0.9 or bootstrap.get("unresolved_reason"):
                _require(
                    bootstrap.get("passed") is False
                    and comparison.get("nonnested_models_all_converged") is False
                    and comparison.get("unresolved_reason") == bootstrap.get("unresolved_reason"),
                    f"{cell_id} temporal unresolved window is not fail-closed",
                )
            else:
                _require(comparison.get("nonnested_models_all_converged") is True,
                         f"{cell_id} temporal window did not compare every nonnested family")
    z_receipts=analysis.get("Z_RESOLVED_V2_receipts")
    dynamic_receipts=analysis.get("paired_dynamic_equivalence_receipts")
    _require(isinstance(z_receipts,dict) and set(z_receipts)=={"1.10","1.12","1.14","1.18"},
             "shared-z receipt domain changed")
    _require(isinstance(dynamic_receipts,dict) and set(dynamic_receipts)==set(z_receipts),
             "paired dynamic receipt domain changed")
    _require(isinstance(analysis.get("helicity_compatibility_receipt"),dict),
             "free-amplitude helicity receipt is missing")
    _require(
        type(analysis.get("has_spatial_power_global")) is bool
        and type(analysis.get("has_temporal_power_global")) is bool,
        "global channel POWER flags are not explicit booleans",
    )
    frozen_beta_domain = {
        f"{float(beta):.2f}" for beta in gate.prereg["fresh_cohort"]["betas"]
    } if gate is not None else {
        "0.80","0.95","1.05","1.10","1.12","1.14","1.18","1.30","1.60"
    }
    spatial_all = analysis.get("spatial_power_all_betas")
    temporal_all = analysis.get("temporal_power_all_betas")
    _require(
        isinstance(spatial_all,dict) and set(spatial_all)==frozen_beta_domain
        and isinstance(temporal_all,dict) and set(temporal_all)==frozen_beta_domain
        and analysis["has_spatial_power_global"] is any(spatial_all.values())
        and analysis["has_temporal_power_global"] is any(temporal_all.values()),
        "global channel POWER flags do not equal their all-beta quantifiers",
    )
    off_critical = analysis.get("off_critical_control_receipt")
    _require(isinstance(off_critical, dict)
             and off_critical.get("control_outcomes_are_reported_not_relabelled") is True
             and set(off_critical.get("hot", {})) == {"0.80", "0.95"}
             and set(off_critical.get("cold", {})) == {"1.30", "1.60"},
             "off-critical report-only control receipt is incomplete")
    instrument = analysis.get("negative_instrument_control_receipt")
    _require(isinstance(instrument, dict)
             and instrument.get("enters_primary_token") is False
             and instrument.get("site_permutation", {}).get("passed") is True,
             "negative instrument-control receipt is incomplete")
    task = analysis.get("connected_task_signal_receipt")
    _require(isinstance(task, dict)
             and task.get("status") == "NOT_INSTANTIATED_NO_REGISTERED_TASK_ARTIFACT"
             and task.get("terminal_token") == "NO-CONNECTED-TASK-SIGNAL"
             and task.get("enters_primary_token") is False,
             "absent connected-task channel was not explicitly receipted")
    secondary = analysis.get("secondary_observables_receipt")
    _require(isinstance(secondary, dict)
             and secondary.get("enters_primary_token") is False
             and secondary.get("heterogeneous_scalar_interpretation_forbidden") is True,
             "optional richness diagnostics lack an explicit claim ceiling")
    _require(gate is not None,
             "full cohort-analysis replay requires the bound execution gate")
    _require(science_capability is not None,
             "full cohort-analysis replay requires an active science capability")
    _require(
        provenance.get("prereg_sha256")
        == gate.authorization["preregistration"]["sha256"]
        and provenance.get("code_sha256")
        == joint_runner.bound_code_sha256(gate.authorization)
        and provenance.get("environment_sha256")
        == gate.authorization["environment"]["sha256"]
        and provenance.get("calibration_receipt_sha256")
        == gate.authorization["calibration_receipt"]["sha256"],
        "provenance receipt differs from the execution gate",
    )
    frozen_provenance = gate.prereg["provenance_and_freshness"]
    frozen_census_digests = joint_runner.seed_census_digests(
        frozen_provenance, frozen_provenance["all_new_seed_values"]
    )
    _require(
        seed_census.get("all_new_seed_values_sha256")
        == frozen_census_digests["all_new_seed_values_sha256"]
        and seed_census.get("prior_seed_universe_sha256")
        == frozen_census_digests["prior_seed_universe_sha256"]
        and seed_census.get("full_seed_census_sha256")
        == frozen_census_digests["full_seed_census_sha256"]
        == frozen_provenance["seed_census_sha256"],
        "seed-census receipt differs from the preregistered census",
    )
    try:
        replayed_analysis = joint_runner.build_cohort_analysis(
            output / "trajectory_receipts.jsonl",
            gate.prereg,
            calibration_receipt=gate.calibration_receipt,
            calibration_receipt_sha256=gate.authorization["calibration_receipt"]["sha256"],
            science_capability=science_capability,
        )
    except (OSError, joint_runner.RunnerError, joint_analysis.AnalysisError) as error:
        raise ResultValidationError(
            f"full cohort-analysis replay failed: {error}"
        ) from error
    _require(
        joint_runner.canonical_bytes(analysis)
        == joint_runner.canonical_bytes(replayed_analysis),
        "cohort analysis does not equal deterministic raw-chain replay",
    )
    invalid = ["INVALID-CENSOR-CAP"] if analysis.get("critical_censor_count", 21) > 5 else []
    try:
        replay = joint_analysis.adjudicate(
            invalid_reasons=invalid,
            spatial_by_beta=analysis["spatial_power_by_beta"],
            temporal_by_beta=analysis["temporal_power_by_beta"],
            has_spatial_power_global=analysis["has_spatial_power_global"],
            has_temporal_power_global=analysis["has_temporal_power_global"],
            z_resolved_by_beta=analysis["Z_RESOLVED_V2_by_beta"],
            dynamic_by_beta=analysis["dynamic_equivalence_by_beta"],
            helicity_locations=analysis["helicity_compatibility_locations"],
            critical_censor_count=analysis["critical_censor_count"],
        )
    except (KeyError, TypeError, joint_analysis.AnalysisError) as error:
        raise ResultValidationError(f"adjudication replay inputs are invalid: {error}") from error
    _require(adjudication == replay, "adjudication does not equal deterministic replay")
    _require(set(adjudication) == ADJUDICATION_FIELDS,
             "adjudication record does not have exactly the frozen 17 fields")
    truth = adjudication.get("scientific_predicate_truth")
    _require(
        isinstance(truth, dict)
        and set(truth) == {
            "JOINT-COMPATIBLE", "Z-CENSORED", "SPATIAL-ONLY", "TEMPORAL-ONLY",
            "HELICITY-ONLY", "NULL", "PARTIAL",
        },
        "adjudication scientific truth domain changed",
    )
    if adjudication["invalid_reasons_present"]:
        _require(not any(truth.values()),
                 "invalid adjudication leaked a scientific predicate")
        _require(
            adjudication["terminal_token"]
            == adjudication["invalid_reasons_present"][0],
            "invalid adjudication terminal does not follow priority",
        )
    else:
        _require(sum(bool(value) for value in truth.values()) == 1,
                 "valid adjudication does not select exactly one scientific predicate")
    return adjudication


def _result_bindings(gate: joint_runner.ExecutionGate) -> dict[str, str]:
    return {
        "authorization_sha256": gate.authorization_sha256,
        "prereg_sha256": str(gate.authorization["preregistration"]["sha256"]),
        "code_sha256": joint_runner.bound_code_sha256(gate.authorization),
        "environment_sha256": str(gate.authorization["environment"]["sha256"]),
    }


def _verify_spent_global_claim(
    gate: joint_runner.ExecutionGate, started: Mapping[str, Any]
) -> None:
    custody = (
        joint_runner._git_common_directory()
        / "foundation_joint_bkt_one_shot_claims"
    )
    try:
        custody_mode = os.lstat(custody).st_mode
    except OSError as error:
        raise ResultValidationError(
            f"global one-shot custody is unavailable: {error}"
        ) from error
    _require(
        stat.S_ISDIR(custody_mode)
        and not stat.S_ISLNK(custody_mode)
        and stat.S_IMODE(custody_mode) == 0o700,
        "global one-shot custody is not a private literal mode-0700 directory",
    )
    claim_path = custody / f"{gate.lease['volume_id']}.claim.json"
    try:
        claim_mode = os.lstat(claim_path).st_mode
    except OSError as error:
        raise ResultValidationError(
            f"global one-shot claim is unavailable: {error}"
        ) from error
    _require(
        stat.S_ISREG(claim_mode)
        and not stat.S_ISLNK(claim_mode)
        and stat.S_IMODE(claim_mode) == 0o444,
        "global one-shot claim is not a literal read-only regular file",
    )
    try:
        claim = joint_runner.strict_json(
            claim_path.read_bytes(), "global one-shot claim", canonical_line=True
        )
    except (OSError, joint_runner.RunnerError) as error:
        raise ResultValidationError(f"global one-shot claim is invalid: {error}") from error
    expected = {
        "schema_version": "critical-memory-bkt-global-claim-v1",
        "authority": "one-shot-default-invalid",
        "authorization_sha256": gate.authorization_sha256,
        "authorization_work_id": gate.lease["authorization_work_id"],
        "authorization_decision_object_sha256": gate.lease[
            "authorization_decision_object_sha256"
        ],
        "scientific_work_id": gate.lease["scientific_work_id"],
        "scientific_work_spec_object_sha256": gate.lease[
            "scientific_work_spec_object_sha256"
        ],
        "scientific_candidate_object_sha256": gate.lease[
            "scientific_candidate_object_sha256"
        ],
        "volume_id": gate.lease["volume_id"],
        "execution_id": gate.lease["execution_id"],
        "nonce_sha256": gate.lease["nonce_sha256"],
        "default_terminal": "RUN_INVALID",
    }
    _require(claim == expected, "global one-shot claim differs from authorization")
    _require(
        started.get("global_claim_path_sha256")
        == joint_runner.sha256_bytes(str(claim_path).encode("utf-8")),
        "execution-started receipt does not bind the spent global claim path",
    )


def validate_output(
    output: Path,
    *,
    gate: joint_runner.ExecutionGate | None = None,
) -> dict[str, Any]:
    _ensure_literal_output(output)
    _require(not (output / "RUN_INVALID.json").exists(), "output carries a terminal RUN_INVALID receipt")
    _require(gate is not None, "result validation requires the exact execution gate")
    bindings = _result_bindings(gate)
    started = _read_json(output / "execution_started.json", "execution-started receipt")
    complete = _read_json(output / "RUN_COMPLETE.json", "RUN_COMPLETE receipt")
    _require(set(started) == {
        "schema_version", "authorization_sha256", "global_claim_path_sha256",
        "work_id", "volume_id", "execution_id", "default_terminal",
    }, "execution-started receipt has unexpected fields")
    _require(started.get("schema_version") == "critical-memory-bkt-execution-started-v1"
             and started.get("default_terminal") == "RUN_INVALID",
             "execution-started receipt weakened default-invalid semantics")
    _require(started.get("authorization_sha256") == bindings["authorization_sha256"],
             "execution-started authorization changed")
    _require(started.get("work_id") == gate.lease["scientific_work_id"]
             and started.get("volume_id") == gate.lease["volume_id"]
             and started.get("execution_id") == gate.lease["execution_id"],
             "execution-started identity differs from the one-shot lease")
    _verify_spent_global_claim(gate, started)
    _require(set(complete) == {
        "schema_version", "authorization_sha256", "trajectory_count",
        "manifest_sha256", "terminal_token",
    }, "RUN_COMPLETE receipt has unexpected fields")
    _require(complete.get("schema_version") == "critical-memory-bkt-run-complete-v1",
             "RUN_COMPLETE version changed")
    _require(complete.get("authorization_sha256") == bindings["authorization_sha256"],
             "RUN_COMPLETE authorization changed")
    # Seal the complete byte inventory before spending deterministic replay
    # work on a potentially hostile or internally inconsistent volume.
    manifest = _verify_manifest(output)
    _require(
        complete.get("manifest_sha256")
        == joint_runner.sha256_bytes(joint_runner.canonical_bytes(manifest)),
        "RUN_COMPLETE manifest digest changed",
    )
    science_capability = joint_runner._issue_science_capability(gate)
    try:
        trajectories = _verify_trajectories(
            output, bindings, science_capability=science_capability
        )
        adjudication = _verify_analysis_and_adjudication(
            output, gate, science_capability=science_capability
        )
    finally:
        joint_runner._revoke_science_capability(science_capability)
    _require(complete.get("trajectory_count") == trajectories["trajectory_count"], "RUN_COMPLETE trajectory count changed")
    _require(complete.get("terminal_token") == adjudication["terminal_token"], "RUN_COMPLETE terminal token changed")
    return {
        "schema_version": "critical-memory-bkt-result-validation-v1",
        "verdict": "PASS",
        "authority": "structural-and-preregistered-result-validation-only",
        "trajectory_count": trajectories["trajectory_count"],
        "chain_roots_sha256": trajectories["chain_roots_sha256"],
        "manifest_inventory_sha256": manifest["inventory_sha256"],
        "terminal_token": adjudication["terminal_token"],
    }


def validate_result_authorization(
    authorization_path: Path, output: Path
) -> joint_runner.ExecutionGate:
    """Revalidate the full immutable gate while accepting its completed output."""
    try:
        return joint_runner.validate_execution_gate(
            authorization_path,
            completed_output=output,
        )
    except (
        KeyError, TypeError, joint_runner.RunnerError,
        joint_runner.living_mind_work_objects.WorkObjectError,
    ) as error:
        raise ResultValidationError(f"execution authorization is invalid: {error}") from error


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--authorization", type=Path, required=True)
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        gate = validate_result_authorization(args.authorization, args.output)
        result = validate_output(args.output, gate=gate)
    except (OSError, joint_runner.RunnerError, ResultValidationError) as error:
        print(f"JOINT BKT RESULT VALIDATION FAILED: {error}", file=sys.stderr)
        return 1
    print(joint_runner.canonical_bytes(result).decode())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

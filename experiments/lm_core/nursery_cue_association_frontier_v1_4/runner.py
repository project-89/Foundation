#!/usr/bin/env python3
"""V1.4 custody shell with post-simulation absolute oracle adjudication."""

from __future__ import annotations

import copy
from contextlib import contextmanager
from pathlib import Path
import sys
from typing import Any, Iterator, Mapping, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1_2 import (
    runner as v1,
)
from experiments.lm_core.nursery_cue_association_frontier_v1_3 import runner as predecessor
from experiments.lm_core.nursery_cue_association_frontier_v1_4 import model


_runtime = v1._runtime
_BASE_BUILD_RESULT = _runtime.build_result
_BASE_RUN_UNIT = _runtime.run_unit

INTERNAL_TIMEOUT_SECONDS = v1.INTERNAL_TIMEOUT_SECONDS
OUTPUT_LIMIT_BYTES = v1.OUTPUT_LIMIT_BYTES
OUTPUT_FILES = v1.OUTPUT_FILES
CLAIM_SCHEMA = "nursery-cue-association-frontier-v1-4-execution-claim-v1"
RESULT_SCHEMA = "nursery-cue-association-frontier-v1-4-result-v1"
OUTPUT_MANIFEST_SCHEMA = (
    "nursery-cue-association-frontier-v1-4-output-manifest-v1"
)
COMPLETE_SCHEMA = "nursery-cue-association-frontier-v1-4-complete-v1"
JOURNAL_TITLE = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_4"
VALIDATION_PASS_TOKEN = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_4_RESULT_PASS"
GOVERNED_OUTPUT = Path(
    "experiments/lm_core/results/nursery_cue_association_frontier_v1_4/"
    "governed-v1-4"
)
GOVERNED_CLAIM = Path(
    "experiments/lm_core/execution_leases/"
    "nursery_cue_association_frontier_v1_4/governed-v1-4.json"
)
PREREG_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/"
    "scientific_preregistration.json"
)
ORACLE_SCHEMA_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/"
    "oracle_control.schema.json"
)
DESIGN_RELATIVE = Path("experiments/lm_core/nursery_cue_association_frontier_v1_4/AMENDMENT.md")
HYPOTHESIS_RELATIVE = v1.HYPOTHESIS_RELATIVE
THEORY_RELATIVE = v1.THEORY_RELATIVE
FAILED_RUN_SCAR_RELATIVE = v1.FAILED_RUN_SCAR_RELATIVE
FORMAL_RELATIVE = v1.FORMAL_RELATIVE
V2_MODEL_RELATIVE = v1.V2_MODEL_RELATIVE
V2_RESULT_RELATIVE = v1.V2_RESULT_RELATIVE
V2_RESULT_REVIEW_RELATIVE = v1.V2_RESULT_REVIEW_RELATIVE
PULSE_ARMS = v1.PULSE_ARMS

SOURCE_PATHS = tuple(dict.fromkeys((
    *v1.SOURCE_PATHS,
    *predecessor.SOURCE_PATHS,
    DESIGN_RELATIVE.as_posix(),
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/validate_results.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/source_contract_check.py",
    PREREG_RELATIVE.as_posix(),
    ORACLE_SCHEMA_RELATIVE.as_posix(),
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/requirements-science.lock",
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/README.md",
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/tests/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_4/tests/test_comparator_successor.py",
)))

RUNTIME_BINDING = _runtime.ProtocolRuntimeBinding(
    model_module=model,
    governed_output=GOVERNED_OUTPUT,
    governed_claim=GOVERNED_CLAIM,
    prereg_relative=PREREG_RELATIVE,
    design_relative=DESIGN_RELATIVE,
    source_paths=SOURCE_PATHS,
    claim_schema=CLAIM_SCHEMA,
    result_schema=RESULT_SCHEMA,
    output_manifest_schema=OUTPUT_MANIFEST_SCHEMA,
    complete_schema=COMPLETE_SCHEMA,
    journal_title=JOURNAL_TITLE,
    validation_pass_token=VALIDATION_PASS_TOKEN,
)


@contextmanager
def bound_runtime() -> Iterator[None]:
    with _runtime.use_runtime_binding(RUNTIME_BINDING):
        yield


sha256_file = _runtime.sha256_file


def load_json(path: Path, label: str) -> dict[str, Any]:
    with bound_runtime():
        return _runtime.load_json(path, label)


def source_manifest() -> dict[str, str]:
    with bound_runtime():
        return _runtime.source_manifest()


def write_governed_claim(
    claim_path: Path,
    activity: Mapping[str, Any],
    *,
    preregistration_sha256: str,
) -> dict[str, Any]:
    with bound_runtime():
        return _runtime.write_governed_claim(
            claim_path,
            activity,
            preregistration_sha256=preregistration_sha256,
        )


def require_governed_executor_custody() -> dict[str, Any]:
    with bound_runtime():
        return _runtime.require_governed_executor_custody()


def _oracle_receipts(
    target: Mapping[str, Any],
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], list[dict[str, Any]]]:
    distractors = target.get("distractors")
    model.require(
        isinstance(distractors, Mapping) and bool(distractors),
        "oracle target distractor census drift",
    )
    cue: list[dict[str, Any]] = []
    release: list[dict[str, Any]] = []
    no_cue: list[dict[str, Any]] = []
    for pair in distractors.values():
        model.require(isinstance(pair, Mapping), "oracle pair drift")
        arms = pair.get("arms")
        model.require(isinstance(arms, Mapping), "oracle arm census drift")
        oracle = arms.get("target_specific_oracle")
        comparator = arms.get("learned_no_cue")
        model.require(
            isinstance(oracle, Mapping) and isinstance(comparator, Mapping),
            "oracle/comparator arm absent",
        )
        cue.append(oracle["cue_end"])
        release.append(oracle["release_end"])
        no_cue.append(comparator["cue_end"])
    return cue, release, no_cue


def _readjudicate_unit_in_place(unit: dict[str, Any]) -> None:
    prefixes = unit.get("prefixes")
    model.require(isinstance(prefixes, dict), "unit prefix census drift")
    for prefix in prefixes.values():
        model.require(isinstance(prefix, dict), "prefix row drift")
        targets = prefix.get("targets")
        model.require(isinstance(targets, dict) and bool(targets), "target census drift")
        for target in targets.values():
            model.require(isinstance(target, dict), "target row drift")
            cue, release, no_cue = _oracle_receipts(target)
            summary = target.get("summary")
            model.require(isinstance(summary, dict), "target summary drift")
            summary["oracle"] = model.oracle_transport_summary(
                cue, release, no_cue
            )
        prefix_summary = prefix.get("summary")
        model.require(isinstance(prefix_summary, dict), "prefix summary drift")
        prefix_summary["oracle_entry_passed"] = all(
            target["summary"]["oracle"]["entry_passed"]
            for target in targets.values()
        )
        prefix_summary["oracle_retention_passed"] = all(
            target["summary"]["oracle"]["retained_entry_passed"]
            for target in targets.values()
        )
    controls = unit.get("controls")
    model.require(isinstance(controls, dict), "unit control drift")
    controls["oracle_entry_passed"] = all(
        prefixes[str(prefix)]["summary"]["oracle_entry_passed"]
        for prefix in model.FRONTIER_PREFIXES
    )
    controls["oracle_retention_passed"] = all(
        prefixes[str(prefix)]["summary"]["oracle_retention_passed"]
        for prefix in model.FRONTIER_PREFIXES
    )


def readjudicate_oracle_controls(result: Mapping[str, Any]) -> dict[str, Any]:
    """Return a copy with only oracle summaries/control booleans readjudicated."""

    revised = copy.deepcopy(result)
    units = revised.get("units")
    model.require(isinstance(units, list) and bool(units), "result unit census drift")
    for unit in units:
        model.require(isinstance(unit, dict), "result unit drift")
        _readjudicate_unit_in_place(unit)
    summary = revised.get("summary")
    model.require(isinstance(summary, dict), "result summary drift")
    controls = summary.get("controls")
    model.require(isinstance(controls, dict), "result control drift")
    controls["oracle_entry_passed"] = all(
        unit["controls"]["oracle_entry_passed"] for unit in units
    )
    controls["oracle_retention_passed"] = all(
        unit["controls"]["oracle_retention_passed"] for unit in units
    )
    summary["terminal_token"] = model.classify_terminal(
        direct_passed=controls["direct_passed"],
        oracle_entry_passed=controls["oracle_entry_passed"],
        oracle_retention_passed=controls["oracle_retention_passed"],
        wrong_cue_passed=controls["wrong_cue_passed"],
        entry_pass=summary["entry_pass"],
        retained_entry_pass=summary["retained_entry_pass"],
    )
    return revised


def run_unit(*args: Any, **kwargs: Any) -> dict[str, Any]:
    with bound_runtime():
        unit = copy.deepcopy(_BASE_RUN_UNIT(*args, **kwargs))
    _readjudicate_unit_in_place(unit)
    return unit


def build_result(
    seed_values: Sequence[int],
    **kwargs: Any,
) -> dict[str, Any]:
    with bound_runtime():
        result = _BASE_BUILD_RESULT(seed_values, **kwargs)
    return readjudicate_oracle_controls(result)


def write_corpus(
    out: Path,
    result: Mapping[str, Any],
    *,
    elapsed: float,
) -> None:
    with bound_runtime():
        _runtime.write_corpus(out, result, elapsed=elapsed)


@contextmanager
def _bound_execution_runtime() -> Iterator[None]:
    """Route the shared CLI through V1.4's post-simulation adjudicator."""

    with bound_runtime():
        previous = _runtime.build_result
        _runtime.build_result = build_result
        try:
            yield
        finally:
            _runtime.build_result = previous


def main() -> int:
    with _bound_execution_runtime():
        return _runtime.main()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.AssociationError, TimeoutError) as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)

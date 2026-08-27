#!/usr/bin/env python3
"""Run the V1.2 custody envelope over the shared V1 runtime."""

from __future__ import annotations

from contextlib import contextmanager
from pathlib import Path
import sys
from typing import Any, Iterator, Mapping, Sequence

import numpy as np

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_frontier_v1_1 import runner as v1
from experiments.lm_core.nursery_cue_association_frontier_v1_2 import model


_runtime = v1.v1


INTERNAL_TIMEOUT_SECONDS = v1.INTERNAL_TIMEOUT_SECONDS
OUTPUT_LIMIT_BYTES = v1.OUTPUT_LIMIT_BYTES
OUTPUT_FILES = v1.OUTPUT_FILES
CLAIM_SCHEMA = "nursery-cue-association-frontier-v1-2-execution-claim-v1"
RESULT_SCHEMA = "nursery-cue-association-frontier-v1-2-result-v1"
OUTPUT_MANIFEST_SCHEMA = (
    "nursery-cue-association-frontier-v1-2-output-manifest-v1"
)
COMPLETE_SCHEMA = "nursery-cue-association-frontier-v1-2-complete-v1"
JOURNAL_TITLE = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2"
VALIDATION_PASS_TOKEN = "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_RESULT_PASS"
GOVERNED_OUTPUT = Path(
    "experiments/lm_core/results/nursery_cue_association_frontier_v1_2/"
    "governed-v1-2"
)
GOVERNED_CLAIM = Path(
    "experiments/lm_core/execution_leases/"
    "nursery_cue_association_frontier_v1_2/governed-v1-2.json"
)
PREREG_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/"
    "scientific_preregistration.json"
)
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_2_DESIGN_2026-08-27.md"
)
HYPOTHESIS_RELATIVE = v1.HYPOTHESIS_RELATIVE
THEORY_RELATIVE = v1.THEORY_RELATIVE
FAILED_RUN_SCAR_RELATIVE = v1.FAILED_RUN_SCAR_RELATIVE
FORMAL_RELATIVE = v1.FORMAL_RELATIVE
V2_MODEL_RELATIVE = v1.V2_MODEL_RELATIVE
V2_RESULT_RELATIVE = v1.V2_RESULT_RELATIVE
V2_RESULT_REVIEW_RELATIVE = v1.V2_RESULT_REVIEW_RELATIVE
PULSE_ARMS = v1.PULSE_ARMS

SOURCE_PATHS = (
    HYPOTHESIS_RELATIVE.as_posix(),
    DESIGN_RELATIVE.as_posix(),
    THEORY_RELATIVE.as_posix(),
    FAILED_RUN_SCAR_RELATIVE.as_posix(),
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/validate_results.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/source_contract_check.py",
    PREREG_RELATIVE.as_posix(),
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/requirements-science.lock",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/README.md",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/tests/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_2/tests/test_successor_bindings.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1_1/validate_results.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/__init__.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/model.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/runner.py",
    "experiments/lm_core/nursery_cue_association_frontier_v1/validate_results.py",
    "experiments/lm_core/command_center/research_registration.py",
    "experiments/lm_core/command_center/scientific_result_publisher.py",
    V2_MODEL_RELATIVE.as_posix(),
    FORMAL_RELATIVE.as_posix(),
    V2_RESULT_RELATIVE.as_posix(),
    V2_RESULT_REVIEW_RELATIVE.as_posix(),
)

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


def run_unit(*args: Any, **kwargs: Any) -> dict[str, Any]:
    with bound_runtime():
        return _runtime.run_unit(*args, **kwargs)


def build_result(
    seed_values: Sequence[int],
    **kwargs: Any,
) -> dict[str, Any]:
    with bound_runtime():
        return _runtime.build_result(seed_values, **kwargs)


def write_corpus(
    out: Path,
    result: Mapping[str, Any],
    *,
    elapsed: float,
) -> None:
    with bound_runtime():
        _runtime.write_corpus(out, result, elapsed=elapsed)


def main() -> int:
    with bound_runtime():
        return _runtime.main()


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (model.AssociationError, TimeoutError) as exc:
        print(f"INVALID_ASSAY: {exc}", file=sys.stderr)
        raise SystemExit(2)

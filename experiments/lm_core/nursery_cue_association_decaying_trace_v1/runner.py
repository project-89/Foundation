#!/usr/bin/env python3
"""Generate the frozen seedless P2/P4 decaying-trace summary."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import signal
import sys
import time
from typing import Any

ROOT = Path(__file__).resolve().parents[3]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from experiments.lm_core.nursery_cue_association_decaying_trace_v1 import model


INTERNAL_WALL_SECONDS = 120
RESULT_LIMIT_BYTES = 512 * 1024
PACKAGE_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_decaying_trace_v1"
)
RESULT_RELATIVE = PACKAGE_RELATIVE / "diagnostic_summary.json"
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_CUE_ASSOCIATION_DECAYING_TRACE_V1_DESIGN_2026-08-27.md"
)
TEST_RELATIVE = Path(
    "experiments/lm_core/tests/test_cue_association_decaying_trace.py"
)
SOURCE_PATHS = (
    (PACKAGE_RELATIVE / "README.md").as_posix(),
    (PACKAGE_RELATIVE / "__init__.py").as_posix(),
    (PACKAGE_RELATIVE / "model.py").as_posix(),
    (PACKAGE_RELATIVE / "runner.py").as_posix(),
    (PACKAGE_RELATIVE / "source_contract_check.py").as_posix(),
    TEST_RELATIVE.as_posix(),
    DESIGN_RELATIVE.as_posix(),
)

OUTPUT_LATCH_RESULT_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_output_latch_factorial_v1/"
    "diagnostic_summary.json"
)
OUTPUT_LATCH_RESULT_SHA256 = (
    "48e237351c69d9f7f90ceae73169d2a9c0d36edf40a2cf17749735a2c6174f73"
)
COMPLETION_RESULT_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_completion_gate_v1/"
    "diagnostic_summary.json"
)
COMPLETION_RESULT_SHA256 = (
    "f45bf5e635af82e495575a3cc6392a6ee1a4fb02ab331781c2826c061fbb767c"
)


def stable_bytes(value: Any) -> bytes:
    return model.cue.stable_json_bytes(value)


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def source_manifest() -> dict[str, str]:
    return {relative: sha256_file(ROOT / relative) for relative in SOURCE_PATHS}


def load_predecessor() -> tuple[dict[str, Any], dict[int, dict[str, Any]]]:
    """Bind exact 48e ideal-latch evidence and its f45 BLS controls."""

    output_path = ROOT / OUTPUT_LATCH_RESULT_RELATIVE
    model.require(
        sha256_file(output_path) == OUTPUT_LATCH_RESULT_SHA256,
        "output-latch predecessor digest drift",
    )
    output = json.loads(output_path.read_bytes())
    model.require(
        output.get("diagnostic_id")
        == "NURSERY_CUE_ASSOCIATION_OUTPUT_LATCH_FACTORIAL_V1"
        and output.get("terminal_token") == "OUTPUT_TEACHER_LATCH_REPAIR_SUPPORTED"
        and output.get("scientific_credit") is False,
        "output-latch predecessor semantics drift",
    )
    output_config = output.get("configuration", {})
    model.require(
        output_config.get("teacher_endpoint_count") == 24
        and output_config.get("completion_endpoint_receipt_count") == 144
        and output_config.get("dynamic_cell_count") == 80
        and output_config.get("rng_calls") == 0
        and output.get("classification_inputs", {}).get("latch_repair_pass") is True,
        "output-latch predecessor census or support drift",
    )

    completion_path = ROOT / COMPLETION_RESULT_RELATIVE
    model.require(
        sha256_file(completion_path) == COMPLETION_RESULT_SHA256,
        "completion-gate control digest drift",
    )
    completion_result = json.loads(completion_path.read_bytes())
    controls = completion_result.get("controls", {})
    model.require(
        completion_result.get("diagnostic_id")
        == "NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_V1"
        and completion_result.get("terminal_token")
        == "SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED"
        and completion_result.get("scientific_credit") is False
        and controls.get("carrier_compatible_hd_retention_pass") is True
        and controls.get("bls_control_pass") is True,
        "completion-gate control semantics drift",
    )
    model.require(
        output.get("predecessor_binding", {}).get("result_sha256")
        == COMPLETION_RESULT_SHA256,
        "48e does not bind the exact f45 control result",
    )

    fixtures: dict[int, dict[str, Any]] = {}
    for prefix in model.PREFIXES:
        training = output.get("training", {}).get(str(prefix), {})
        rows = training.get("presentations", [])
        model.require(len(rows) == 4 * prefix, f"P{prefix} 48e row census drift")
        fixtures[prefix] = {
            "baseline_after_digests": tuple(
                row.get("baseline_association_sha256_after") for row in rows
            ),
            "baseline_before_digests": tuple(
                row.get("baseline_association_sha256_before") for row in rows
            ),
            "l20_cnlms_digest": training.get("arm_association_sha256", {}).get(
                "L20"
            ),
            "l20_completion_digests": tuple(
                row.get("branches", {}).get("L20", {}).get("state_sha256")
                for row in rows
            ),
            "s20_cnlms_digest": training.get("arm_association_sha256", {}).get(
                "S20"
            ),
            "s20_completion_digests": tuple(
                row.get("branches", {}).get("S20", {}).get("state_sha256")
                for row in rows
            ),
            "teacher_trace_digests": tuple(
                row.get("teacher_trace_sha256") for row in rows
            ),
            "transient_endpoint_digests": tuple(
                row.get("transient_endpoint_sha256") for row in rows
            ),
        }
        model.require(
            all(
                isinstance(value, str) and len(value) == 64
                for key, value in fixtures[prefix].items()
                if key.endswith("_digest")
            )
            and all(
                isinstance(value, str) and len(value) == 64
                for key, values in fixtures[prefix].items()
                if key.endswith("_digests")
                for value in values
            ),
            f"P{prefix} 48e fixture digest malformed",
        )
    binding = {
        "completion_gate": {
            "diagnostic_id": completion_result["diagnostic_id"],
            "result_sha256": COMPLETION_RESULT_SHA256,
            "terminal_token": completion_result["terminal_token"],
        },
        "inherited_carrier_bls_controls_pass": True,
        "output_latch": {
            "diagnostic_id": output["diagnostic_id"],
            "result_sha256": OUTPUT_LATCH_RESULT_SHA256,
            "terminal_token": output["terminal_token"],
        },
    }
    return binding, fixtures


def build_summary(*, deadline: float | None = None) -> dict[str, Any]:
    deadline = (
        deadline
        if deadline is not None
        else time.monotonic() + INTERNAL_WALL_SECONDS
    )
    binding, fixtures = load_predecessor()
    result = model.build_core(
        deadline=deadline,
        predecessor_controls_pass=binding["inherited_carrier_bls_controls_pass"],
        predecessor_fixtures=fixtures,
    )
    result["claim_ceiling"] = (
        "Exact seedless zero-perturbation P2/P4 localization of one event-written "
        "seven-complex-state trace with half-life exactly 20 seconds. A support "
        "terminal nominates only this deterministic engineering mechanism for "
        "later production integration and a separately frozen fresh disjoint "
        "scientific cohort. It grants no scientific result, learned recall, "
        "generalized learning, capacity, growth, Nursery, Living Mind, architecture, "
        "safety, capability, biology, biological memory, or biological plausibility "
        "claim."
    )
    result["predecessor_binding"] = binding
    result["source_manifest"] = source_manifest()
    model.require(model.cue.all_finite(result), "summary contains unsupported evidence")
    model.require(time.monotonic() < deadline, "summary exceeded internal wall")
    return result


def write_exclusive(path: Path, raw: bytes) -> None:
    model.require(len(raw) <= RESULT_LIMIT_BYTES, "summary exceeds 512 KiB")
    model.require(path.parent.is_dir(), "summary parent is absent")
    flags = os.O_WRONLY | os.O_CREAT | os.O_EXCL
    if hasattr(os, "O_NOFOLLOW"):
        flags |= os.O_NOFOLLOW
    descriptor = os.open(path, flags, 0o444)
    try:
        with os.fdopen(descriptor, "wb", closefd=False) as stream:
            stream.write(raw)
            stream.flush()
            os.fsync(stream.fileno())
    finally:
        os.close(descriptor)
    path.chmod(0o444)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True, type=Path)
    parser.add_argument("--timeout-seconds", type=int, default=INTERNAL_WALL_SECONDS)
    args = parser.parse_args()
    model.require(
        args.timeout_seconds == INTERNAL_WALL_SECONDS,
        "only the frozen 120-second internal wall is allowed",
    )

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("decaying-trace diagnostic exceeded 120 seconds")

    previous = signal.signal(signal.SIGALRM, timed_out)
    signal.alarm(INTERNAL_WALL_SECONDS)
    try:
        summary = build_summary(deadline=time.monotonic() + INTERNAL_WALL_SECONDS)
        raw = stable_bytes(summary)
        write_exclusive(args.out, raw)
    finally:
        signal.alarm(0)
        signal.signal(signal.SIGALRM, previous)
    print(f"{summary['terminal_token']}: {sha256_bytes(raw)}")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, TimeoutError, OSError, ValueError) as exc:
        print(f"INVALID_DECAYING_OUTPUT_TRACE_DIAGNOSTIC: {exc}", file=sys.stderr)
        raise SystemExit(2)

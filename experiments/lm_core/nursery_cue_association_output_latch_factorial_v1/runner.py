#!/usr/bin/env python3
"""Generate the frozen seedless P2/P4 output-latch factorial summary."""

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

from experiments.lm_core.nursery_cue_association_output_latch_factorial_v1 import (
    model,
)


INTERNAL_WALL_SECONDS = 120
RESULT_LIMIT_BYTES = 512 * 1024
PACKAGE_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_output_latch_factorial_v1"
)
RESULT_RELATIVE = PACKAGE_RELATIVE / "diagnostic_summary.json"
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_CUE_ASSOCIATION_OUTPUT_LATCH_FACTORIAL_V1_DESIGN_2026-08-27.md"
)
TEST_RELATIVE = Path(
    "experiments/lm_core/tests/test_cue_association_output_latch_factorial.py"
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

PREDECESSOR_RESULT_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_completion_gate_v1/"
    "diagnostic_summary.json"
)
PREDECESSOR_RESULT_SHA256 = (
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
    """Bind f45 and derive every A20/S20 fixture directly from its JSON."""

    path = ROOT / PREDECESSOR_RESULT_RELATIVE
    model.require(
        sha256_file(path) == PREDECESSOR_RESULT_SHA256,
        "completion-gate predecessor digest drift",
    )
    result = json.loads(path.read_bytes())
    model.require(
        result.get("diagnostic_id")
        == "NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_V1"
        and result.get("terminal_token")
        == "SOURCE_HELD_COMPLETION_OUTPUT_LATCH_FAILED"
        and result.get("scientific_credit") is False,
        "completion-gate predecessor semantics drift",
    )
    configuration = result.get("configuration", {})
    model.require(
        configuration.get("teacher_endpoint_count") == 24
        and configuration.get("completion_endpoint_receipt_count") == 48
        and configuration.get("dynamic_cell_count") == 80
        and configuration.get("total_endpoint_receipt_count") == 208
        and configuration.get("rng_calls") == 0,
        "completion-gate predecessor census drift",
    )
    controls = result.get("controls", {})
    classification = result.get("classification_inputs", {})
    inherited_pass = bool(
        controls.get("carrier_compatible_hd_retention_pass")
        and controls.get("bls_control_pass")
        and classification.get("teacher_endpoint_replay_matches")
        and classification.get("autonomous_completion_replay_matches")
    )
    model.require(inherited_pass, "inherited h_d/BLS controls did not pass")
    fixtures: dict[int, dict[str, Any]] = {}
    for prefix in model.PREFIXES:
        training = result.get("training", {}).get(str(prefix), {})
        rows = training.get("presentations", [])
        model.require(len(rows) == 4 * prefix, f"P{prefix} predecessor rows drift")
        fixtures[prefix] = {
            "a20_cnlms_digest": training.get("autonomous_cnlms_sha256"),
            "a20_completion_digests": tuple(
                row.get("autonomous", {}).get("state_sha256") for row in rows
            ),
            "baseline_crm_digest": training.get("autonomous_crm_sha256"),
            "s20_cnlms_digest": training.get("held_cnlms_sha256"),
            "s20_completion_digests": tuple(
                row.get("source_held", {}).get("state_sha256") for row in rows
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
            f"P{prefix} predecessor fixture digest malformed",
        )
    return (
        {
            "diagnostic_id": result["diagnostic_id"],
            "inherited_hd_bls_control_pass": inherited_pass,
            "result_sha256": PREDECESSOR_RESULT_SHA256,
            "terminal_token": result["terminal_token"],
        },
        fixtures,
    )


def build_summary(*, deadline: float | None = None) -> dict[str, Any]:
    deadline = deadline if deadline is not None else time.monotonic() + INTERNAL_WALL_SECONDS
    binding, fixtures = load_predecessor()
    result = model.build_core(
        deadline=deadline,
        inherited_controls_pass=binding["inherited_hd_bls_control_pass"],
        predecessor_fixtures=fixtures,
    )
    result["claim_ceiling"] = (
        "Exact seedless zero-perturbation P2/P4 output-latch by coupling "
        "localization and nomination of at most one deterministic repair. "
        "The perfect 20-second seven-cell trace is an engineered ideal local "
        "eligibility-latch ceiling, not evidence of biological plausibility. "
        "No scientific or learned-recall credit, stochastic evidence, P3/P5 "
        "frontier, generalized learning, capacity, growth, biological-memory, "
        "Nursery, Living Mind, architecture, safety, or capability claim."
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
        raise TimeoutError("output-latch factorial exceeded 120 seconds")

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
    except (
        model.OutputLatchError,
        model.cue.AssociationError,
        TimeoutError,
        OSError,
        ValueError,
    ) as exc:
        print(f"INVALID_OUTPUT_LATCH_FACTORIAL: {exc}", file=sys.stderr)
        raise SystemExit(2)

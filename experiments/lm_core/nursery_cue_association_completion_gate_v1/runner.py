#!/usr/bin/env python3
"""Generate the frozen seedless P2/P4 completion-gate summary."""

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

from experiments.lm_core.nursery_cue_association_completion_gate_v1 import model


INTERNAL_WALL_SECONDS = 90
RESULT_LIMIT_BYTES = 512 * 1024
PACKAGE_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_completion_gate_v1"
)
RESULT_RELATIVE = PACKAGE_RELATIVE / "diagnostic_summary.json"
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_CUE_ASSOCIATION_COMPLETION_GATE_V1_DESIGN_2026-08-27.md"
)
TEST_RELATIVE = Path(
    "experiments/lm_core/tests/test_cue_association_completion_gate.py"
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
    "experiments/lm_core/nursery_cue_association_p2_p4_localization_v1/"
    "diagnostic_summary.json"
)
PREDECESSOR_RESULT_SHA256 = (
    "83695d5190e0f4dc26cea7ea638dafb9f8ea6d604b79b2694e01abd981080c4a"
)


def stable_bytes(value: Any) -> bytes:
    return model.cue.stable_json_bytes(value)


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def source_manifest() -> dict[str, str]:
    return {relative: sha256_file(ROOT / relative) for relative in SOURCE_PATHS}


def validate_predecessor_binding() -> dict[str, Any]:
    path = ROOT / PREDECESSOR_RESULT_RELATIVE
    model.require(
        sha256_file(path) == PREDECESSOR_RESULT_SHA256,
        "P2/P4 predecessor result digest drift",
    )
    result = json.loads(path.read_bytes())
    model.require(
        result.get("diagnostic_id")
        == "NURSERY_CUE_ASSOCIATION_P2_P4_LOCALIZATION_V1"
        and result.get("terminal_token") == "CARRIER_ONLY_BIAS_OR_TRANSPORT"
        and result.get("scientific_credit") is False,
        "P2/P4 predecessor semantics drift",
    )
    configuration = result.get("configuration", {})
    model.require(
        configuration.get("cell_count") == 210
        and configuration.get("endpoint_receipt_count") == 420
        and configuration.get("rng_calls") == 0,
        "P2/P4 predecessor census drift",
    )
    for prefix in model.PREFIXES:
        training = result.get("training", {}).get(str(prefix), {})
        presentations = training.get("presentations", [])
        model.require(
            tuple(row.get("transient_endpoint_sha256") for row in presentations)
            == model.EXPECTED_TRANSIENT_DIGESTS[prefix],
            f"P{prefix} teacher fixtures drift",
        )
        model.require(
            tuple(row.get("completed_endpoint_sha256") for row in presentations)
            == model.EXPECTED_AUTONOMOUS_COMPLETION_DIGESTS[prefix],
            f"P{prefix} autonomous fixtures drift",
        )
        model.require(
            training.get("crm_association_sha256")
            == model.EXPECTED_CRM_DIGESTS[prefix]
            and training.get("nlms_association_sha256")
            == model.EXPECTED_ACNLMS_DIGESTS[prefix],
            f"P{prefix} learned fixtures drift",
        )
    return {
        "diagnostic_id": result["diagnostic_id"],
        "result_sha256": PREDECESSOR_RESULT_SHA256,
        "terminal_token": result["terminal_token"],
    }


def build_summary(*, deadline: float | None = None) -> dict[str, Any]:
    deadline = deadline if deadline is not None else time.monotonic() + INTERNAL_WALL_SECONDS
    binding = validate_predecessor_binding()
    result = model.build_core(deadline=deadline)
    result["claim_ceiling"] = (
        "Exact seedless zero-perturbation P2/P4 completion-gate localization "
        "and nomination of at most one candidate repair. No scientific or "
        "learned-recall credit, fresh-seed evidence, P3/P5 frontier, degraded-cue "
        "robustness, generalized learning, capacity, growth, biological-memory, "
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
        "only the frozen 90-second internal wall is allowed",
    )

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("completion-gate diagnostic exceeded 90 seconds")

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
        model.CompletionGateError,
        model.cue.AssociationError,
        TimeoutError,
        OSError,
        ValueError,
    ) as exc:
        print(f"INVALID_COMPLETION_GATE_DIAGNOSTIC: {exc}", file=sys.stderr)
        raise SystemExit(2)

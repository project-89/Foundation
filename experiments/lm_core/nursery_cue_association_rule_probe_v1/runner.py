#!/usr/bin/env python3
"""Generate the compact seedless P2 cue-association rule-probe summary."""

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

from experiments.lm_core.nursery_cue_association_rule_probe_v1 import model


INTERNAL_WALL_SECONDS = 30
RESULT_LIMIT_BYTES = 256 * 1024
PACKAGE_RELATIVE = Path("experiments/lm_core/nursery_cue_association_rule_probe_v1")
RESULT_RELATIVE = PACKAGE_RELATIVE / "diagnostic_summary.json"
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_CUE_ASSOCIATION_RULE_PROBE_V1_DESIGN_2026-08-26.md"
)
TEST_RELATIVE = Path("experiments/lm_core/tests/test_cue_association_rule_probe.py")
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
    "experiments/lm_core/nursery_cue_p2_field_alignment_v1_diagnostic/"
    "diagnostic_summary.json"
)
PREDECESSOR_RESULT_SHA256 = (
    "dcc07fe2df5c8f68c3490000391563d6f24a7ced0c0625538c31e18e929a8705"
)
PREDECESSOR_DECISION_SHA256 = (
    "3992c6df7825b3c3dbec3437827f638db9bbbe51ea15eb8758a034ed4d9a926a"
)
PREDECESSOR_DECISION_RELATIVE = Path(
    "program/living_mind/work_objects/lmw2-726595d37fa91dc22838655db10c3021/"
    f"decision/{PREDECESSOR_DECISION_SHA256}.json"
)
PREDECESSOR_DECISION_FILE_SHA256 = (
    "1d2fa2faf323ae4f825c1521d4b7fb28ac951ba666cdf79df65f8dbfe02886aa"
)


def stable_bytes(value: Any) -> bytes:
    return model.cue.stable_json_bytes(value)


def sha256_bytes(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


def sha256_file(path: Path) -> str:
    return sha256_bytes(path.read_bytes())


def source_manifest() -> dict[str, str]:
    return {relative: sha256_file(ROOT / relative) for relative in SOURCE_PATHS}


def validate_predecessor_binding() -> dict[str, str]:
    result_path = ROOT / PREDECESSOR_RESULT_RELATIVE
    decision_path = ROOT / PREDECESSOR_DECISION_RELATIVE
    model.require(
        sha256_file(result_path) == PREDECESSOR_RESULT_SHA256,
        "activated predecessor result digest drift",
    )
    model.require(
        sha256_file(decision_path) == PREDECESSOR_DECISION_FILE_SHA256,
        "activated predecessor Decision file drift",
    )
    result = json.loads(result_path.read_bytes())
    decision = json.loads(decision_path.read_bytes())
    model.require(
        result.get("terminal_token") == "P2_CLAMP_CONTAMINATED_LABELS"
        and result.get("scientific_credit") is False,
        "predecessor result semantics drift",
    )
    model.require(
        decision.get("object_sha256") == PREDECESSOR_DECISION_SHA256
        and decision.get("disposition") == "complete",
        "predecessor Decision semantics drift",
    )
    return {
        "decision_sha256": PREDECESSOR_DECISION_SHA256,
        "result_sha256": PREDECESSOR_RESULT_SHA256,
    }


def build_summary(*, deadline: float | None = None) -> dict[str, Any]:
    deadline = deadline if deadline is not None else time.monotonic() + INTERNAL_WALL_SECONDS
    binding = validate_predecessor_binding()
    result = model.build_core(deadline=deadline)
    result["claim_ceiling"] = (
        "Exact deterministic P2 zero-start engineering localization and one "
        "candidate source-local prediction-error update only. No learned-recall "
        "or scientific credit, P3-P5 frontier, generalization, capacity, growth, "
        "biological-memory, Nursery, Living Mind, safety, architecture, or capability claim."
    )
    result["predecessor_binding"] = binding
    result["source_manifest"] = source_manifest()
    model.require(model.cue.all_finite(result), "summary contains unsupported evidence")
    model.require(time.monotonic() < deadline, "summary exceeded internal wall")
    return result


def write_exclusive(path: Path, raw: bytes) -> None:
    model.require(len(raw) <= RESULT_LIMIT_BYTES, "summary exceeds 256 KiB")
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
        "only the frozen 30-second internal wall is allowed",
    )

    def timed_out(_signum: int, _frame: object) -> None:
        raise TimeoutError("P2 rule probe exceeded 30 seconds")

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
        model.RuleProbeError,
        model.cue.AssociationError,
        TimeoutError,
        OSError,
        ValueError,
    ) as exc:
        print(f"INVALID_P2_RULE_PROBE: {exc}", file=sys.stderr)
        raise SystemExit(2)

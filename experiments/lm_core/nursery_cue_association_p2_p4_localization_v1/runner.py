#!/usr/bin/env python3
"""Generate the frozen seedless P2/P4 causal-localization summary."""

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

from experiments.lm_core.nursery_cue_association_p2_p4_localization_v1 import model


INTERNAL_WALL_SECONDS = 120
RESULT_LIMIT_BYTES = 2 * 1024 * 1024
PACKAGE_RELATIVE = Path(
    "experiments/lm_core/nursery_cue_association_p2_p4_localization_v1"
)
RESULT_RELATIVE = PACKAGE_RELATIVE / "diagnostic_summary.json"
DESIGN_RELATIVE = Path(
    "experiments/lm_core/protocols/"
    "NURSERY_CUE_ASSOCIATION_P2_P4_LOCALIZATION_V1_DESIGN_2026-08-27.md"
)
TEST_RELATIVE = Path(
    "experiments/lm_core/tests/test_cue_association_p2_p4_localization.py"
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
    "experiments/lm_core/results/nursery_cue_association_frontier_v1_1/"
    "governed-v1-1/result.json"
)
PREDECESSOR_RESULT_SHA256 = (
    "7b71a40e48d3cade0025823f812c36ebe9f73b20f2a8b218dd13d2bbaf53f13d"
)
RESULT_REVIEW_OBJECT_SHA256 = (
    "e19844bdf54467764607cd8095518c351a55305f1a159d20fc65900157ac52ed"
)
RESULT_REVIEW_RELATIVE = Path(
    "program/living_mind/work_objects/"
    "lmw2-25c7fcdc46873a4c4d957e14ca0e7c5d/review/"
    f"{RESULT_REVIEW_OBJECT_SHA256}.json"
)
RESULT_REVIEW_FILE_SHA256 = (
    "e6484a74abc4c5e073f9e9d5a0d2ad61ebaa017dbb07c62f5cd5db3772e11df2"
)
RESULT_REVIEW_REPORT_RELATIVE = Path(
    "experiments/lm_core/reconciliation/v2_receipts/"
    "lmw2-25c7fcdc46873a4c4d957e14ca0e7c5d/"
    "NURSERY_CUE_ASSOCIATION_FRONTIER_V1_1_RESULT_REVIEW_2026-08-27.md"
)
RESULT_REVIEW_REPORT_SHA256 = (
    "51547806728a20d32e0789f499716f9ddd5b188390abf04610c6b501095fa62a"
)

PREDECESSOR_MARGINS = {
    "P2": {
        "cue_error_median": 0.00636185921376603,
        "cue_vs_no_cue_advantage": 0.03530825806206489,
        "cue_vs_no_cue_gate_margin": -0.2646917419379351,
        "cue_vs_wrong_advantage": 0.996719055868676,
        "no_cue_error_median": 0.006621150725885518,
        "wrong_error_median": 1.9390330829440043,
        "wrong_specificity_margin": 0.25,
    },
    "P3": {
        "cue_error_median": 1.0748263974049723,
        "cue_vs_no_cue_advantage": -0.00734866491299957,
        "cue_vs_no_cue_gate_margin": -0.30734866491299956,
        "cue_vs_wrong_advantage": 0.42926236333436724,
        "no_cue_error_median": 1.1060451244477996,
        "wrong_error_median": 1.895397301735779,
        "wrong_specificity_margin": 0.25,
    },
    "P4": {
        "cue_error_median": 1.5318585645904643,
        "cue_vs_no_cue_advantage": 0.015425283827156355,
        "cue_vs_no_cue_gate_margin": -0.28457471617284363,
        "cue_vs_wrong_advantage": 0.16051887874477572,
        "no_cue_error_median": 1.600437815337839,
        "wrong_error_median": 1.861539324373441,
        "wrong_specificity_margin": -0.08333333333333331,
    },
    "P5": {
        "cue_error_median": 1.6357247888944055,
        "cue_vs_no_cue_advantage": 0.007312743937639032,
        "cue_vs_no_cue_gate_margin": -0.29268725606236096,
        "cue_vs_wrong_advantage": 0.10449404478865548,
        "no_cue_error_median": 1.7038197259256256,
        "wrong_error_median": 1.8852317808732595,
        "wrong_specificity_margin": 0.0,
    },
}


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
    review_path = ROOT / RESULT_REVIEW_RELATIVE
    report_path = ROOT / RESULT_REVIEW_REPORT_RELATIVE
    model.require(
        sha256_file(result_path) == PREDECESSOR_RESULT_SHA256,
        "V1.1 result digest drift",
    )
    model.require(
        sha256_file(review_path) == RESULT_REVIEW_FILE_SHA256,
        "V1.1 result Review file drift",
    )
    model.require(
        sha256_file(report_path) == RESULT_REVIEW_REPORT_SHA256,
        "V1.1 result Review report drift",
    )
    result = json.loads(result_path.read_bytes())
    review = json.loads(review_path.read_bytes())
    model.require(
        result.get("summary", {}).get("terminal_token")
        == "CUE_ASSOCIATION_WRONG_CUE_SPECIFICITY_FAILED",
        "V1.1 terminal drift",
    )
    controls = result.get("summary", {}).get("controls", {})
    model.require(
        controls
        == {
            "direct_passed": True,
            "oracle_entry_passed": True,
            "oracle_retention_passed": True,
            "wrong_cue_passed": False,
        },
        "V1.1 control semantics drift",
    )
    model.require(
        result.get("summary", {}).get("entry_pass") == [False] * 4
        and result.get("summary", {}).get("retained_entry_pass") == [False] * 4,
        "V1.1 negative frontier drift",
    )
    for prefix in model.PREFIXES:
        training = result.get("training", {}).get(str(prefix), {})
        model.require(
            training.get("association_sha256") == model.EXPECTED_CRM_DIGESTS[prefix],
            f"V1.1 P{prefix} CRM fixture drift",
        )
        model.require(
            tuple(row.get("endpoint_sha256") for row in training.get("endpoint_receipts", []))
            == model.EXPECTED_TRANSIENT_DIGESTS[prefix],
            f"V1.1 P{prefix} transient fixture drift",
        )
    model.require(
        review.get("object_sha256") == RESULT_REVIEW_OBJECT_SHA256
        and review.get("review_kind") == "result"
        and review.get("verdict") == "PASS"
        and review.get("report", {}).get("sha256") == RESULT_REVIEW_REPORT_SHA256,
        "V1.1 result Review semantics drift",
    )
    return {
        "result_review_object_sha256": RESULT_REVIEW_OBJECT_SHA256,
        "result_sha256": PREDECESSOR_RESULT_SHA256,
    }


def build_summary(*, deadline: float | None = None) -> dict[str, Any]:
    deadline = deadline if deadline is not None else time.monotonic() + INTERNAL_WALL_SECONDS
    binding = validate_predecessor_binding()
    result = model.build_core(deadline=deadline)
    result["claim_ceiling"] = (
        "Exact seedless zero-perturbation P2/P4 engineering mechanism localization "
        "and nomination of at most one source-local repair. No scientific or "
        "learned-recall credit, fresh-seed evidence, P3/P5 frontier, degraded-cue "
        "robustness, generalization, capacity, growth, biological-memory, Nursery, "
        "Living Mind, architecture, safety, or capability claim."
    )
    result["predecessor_binding"] = binding
    result["predecessor_margins"] = PREDECESSOR_MARGINS
    result["source_manifest"] = source_manifest()
    model.require(model.cue.all_finite(result), "summary contains unsupported evidence")
    model.require(time.monotonic() < deadline, "summary exceeded internal wall")
    return result


def write_exclusive(path: Path, raw: bytes) -> None:
    model.require(len(raw) <= RESULT_LIMIT_BYTES, "summary exceeds 2 MiB")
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
        raise TimeoutError("P2/P4 localization exceeded 120 seconds")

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
        model.LocalizationError,
        model.cue.AssociationError,
        TimeoutError,
        OSError,
        ValueError,
    ) as exc:
        print(f"INVALID_MECHANISM_DIAGNOSTIC: {exc}", file=sys.stderr)
        raise SystemExit(2)

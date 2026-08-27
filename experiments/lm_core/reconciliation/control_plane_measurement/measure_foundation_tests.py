#!/usr/bin/env python3
"""Run the exact Foundation unittest manifest with per-test creditless telemetry."""

from __future__ import annotations

import argparse
import atexit
from collections import Counter, defaultdict
import datetime as dt
import hashlib
import io
import json
import os
from pathlib import Path
import resource
import re
import stat
import sys
import time
from typing import Any, Iterable, Mapping
import unittest

try:
    import fcntl
except ImportError:  # pragma: no cover - supported Foundation hosts are POSIX.
    fcntl = None  # type: ignore[assignment]

import foundation_measure_hooks as hooks


SCHEMA_VERSION = 1
FOUNDATION_SELECTOR_PREFIXES = (
    "test_foundationctl.",
    "test_foundationctl_integration.",
)


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="microseconds").replace(
        "+00:00", "Z"
    )


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def write_all(descriptor: int, payload: bytes) -> None:
    view = memoryview(payload)
    while view:
        try:
            written = os.write(descriptor, view)
        except InterruptedError:
            continue
        if written <= 0:
            raise OSError("short telemetry report write")
        view = view[written:]


def atomic_json(path: Path, payload: Mapping[str, Any]) -> None:
    encoded = (json.dumps(dict(payload), indent=2, sort_keys=True) + "\n").encode(
        "utf-8"
    )
    temporary = path.with_name(f".{path.name}.{os.getpid()}.tmp")
    descriptor = os.open(temporary, os.O_WRONLY | os.O_CREAT | os.O_EXCL, 0o600)
    try:
        write_all(descriptor, encoded)
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    os.replace(temporary, path)


def usage_snapshot() -> dict[str, float]:
    own = resource.getrusage(resource.RUSAGE_SELF)
    children = resource.getrusage(resource.RUSAGE_CHILDREN)
    return {
        "self_user_seconds": own.ru_utime,
        "self_system_seconds": own.ru_stime,
        "children_user_seconds": children.ru_utime,
        "children_system_seconds": children.ru_stime,
    }


def usage_delta(after: Mapping[str, float], before: Mapping[str, float]) -> dict[str, float]:
    result = {key: max(0.0, after[key] - before[key]) for key in before}
    result["total_seconds"] = sum(result.values())
    return result


def iter_tests(suite: unittest.TestSuite) -> Iterable[unittest.TestCase]:
    for value in suite:
        if isinstance(value, unittest.TestSuite):
            yield from iter_tests(value)
        else:
            yield value


def set_current_test(test_id: str | None) -> None:
    path_text = os.environ.get("FOUNDATION_TELEMETRY_CURRENT_ITEM_FILE")
    if not path_text:
        return
    encoded = b"" if test_id is None else (test_id + "\n").encode(
        "ascii", errors="strict"
    )
    flags = (
        os.O_WRONLY
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0)
    )
    try:
        descriptor = os.open(path_text, flags)
        try:
            metadata = os.fstat(descriptor)
            expected = (
                int(os.environ["FOUNDATION_TELEMETRY_CURRENT_ITEM_DEV"]),
                int(os.environ["FOUNDATION_TELEMETRY_CURRENT_ITEM_INO"]),
            )
            if (
                not stat.S_ISREG(metadata.st_mode)
                or (metadata.st_dev, metadata.st_ino) != expected
            ):
                raise OSError("current-item identity changed")
            if fcntl is not None:
                fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
            os.ftruncate(descriptor, 0)
            os.lseek(descriptor, 0, os.SEEK_SET)
            write_all(descriptor, encoded)
        finally:
            try:
                if fcntl is not None:
                    fcntl.flock(descriptor, fcntl.LOCK_UN)
            finally:
                os.close(descriptor)
    except (OSError, KeyError, ValueError):
        hooks.mark_instrumentation_failure("current_test_update_failed")


class TimingTextResult(unittest.TextTestResult):
    def __init__(self, *args: Any, **kwargs: Any) -> None:
        super().__init__(*args, **kwargs)
        self.timings: list[dict[str, Any]] = []
        self._starts: dict[str, tuple[int, dict[str, float], str | None]] = {}
        self._statuses: dict[str, str] = {}

    def startTest(self, test: unittest.case.TestCase) -> None:
        test_id = test.id()
        prior = os.environ.get(hooks.TEST_ID_ENV)
        os.environ[hooks.TEST_ID_ENV] = test_id
        set_current_test(test_id)
        self._starts[test_id] = (time.monotonic_ns(), usage_snapshot(), prior)
        self._statuses[test_id] = "running"
        super().startTest(test)

    def addSuccess(self, test: unittest.case.TestCase) -> None:
        self._statuses[test.id()] = "success"
        super().addSuccess(test)

    def addFailure(self, test: unittest.case.TestCase, err: Any) -> None:
        self._statuses[test.id()] = "failure"
        super().addFailure(test, err)

    def addError(self, test: unittest.case.TestCase, err: Any) -> None:
        self._statuses[test.id()] = "error"
        super().addError(test, err)

    def addSkip(self, test: unittest.case.TestCase, reason: str) -> None:
        self._statuses[test.id()] = "skipped"
        super().addSkip(test, reason)

    def addExpectedFailure(self, test: unittest.case.TestCase, err: Any) -> None:
        self._statuses[test.id()] = "expected_failure"
        super().addExpectedFailure(test, err)

    def addUnexpectedSuccess(self, test: unittest.case.TestCase) -> None:
        self._statuses[test.id()] = "unexpected_success"
        super().addUnexpectedSuccess(test)

    def addSubTest(self, test: unittest.case.TestCase, subtest: Any, err: Any) -> None:
        if err is not None:
            self._statuses[test.id()] = (
                "failure" if issubclass(err[0], test.failureException) else "error"
            )
        super().addSubTest(test, subtest, err)

    def stopTest(self, test: unittest.case.TestCase) -> None:
        test_id = test.id()
        finished_ns = time.monotonic_ns()
        finished_usage = usage_snapshot()
        started_ns, started_usage, prior = self._starts.pop(test_id)
        self.timings.append(
            {
                "test_id": test_id,
                "status": self._statuses.pop(test_id, "unknown"),
                "wall_seconds": (finished_ns - started_ns) / 1_000_000_000,
                "cpu": usage_delta(finished_usage, started_usage),
            }
        )
        if prior is None:
            os.environ.pop(hooks.TEST_ID_ENV, None)
        else:
            os.environ[hooks.TEST_ID_ENV] = prior
        set_current_test(None)
        super().stopTest(test)


def load_events(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    events: list[dict[str, Any]] = []
    errors: list[str] = []
    descriptor = os.open(
        path,
        os.O_RDONLY
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0),
    )
    try:
        metadata = os.fstat(descriptor)
        expected = (
            int(os.environ[hooks.EVENTS_DEV_ENV]),
            int(os.environ[hooks.EVENTS_INO_ENV]),
        )
        if (
            not stat.S_ISREG(metadata.st_mode)
            or (metadata.st_dev, metadata.st_ino) != expected
            or metadata.st_size > 256 * 1024 * 1024
        ):
            return [], ["event_transcript_not_bounded_regular_file"]
        if fcntl is not None:
            fcntl.flock(descriptor, fcntl.LOCK_SH | fcntl.LOCK_NB)
        with os.fdopen(descriptor, "rb", closefd=False) as handle:
            for line_number, raw_line in enumerate(handle, 1):
                try:
                    value = json.loads(raw_line)
                    if not isinstance(value, dict):
                        raise TypeError("event is not an object")
                    events.append(value)
                except Exception as exc:
                    errors.append(f"line_{line_number}_{type(exc).__name__}")
    finally:
        try:
            if fcntl is not None:
                fcntl.flock(descriptor, fcntl.LOCK_UN)
        finally:
            os.close(descriptor)
    return events, errors


def merge_operation_counts(
    timings: list[dict[str, Any]], events: list[dict[str, Any]]
) -> None:
    by_test: dict[str, Counter[str]] = defaultdict(Counter)
    for event in events:
        binding = event.get("test_id_binding", {})
        test_id = (
            str(binding.get("sha256"))
            if isinstance(binding, dict) and binding.get("sha256")
            else "__unattributed__"
        )
        if event.get("kind") == "strict_validation_in_process":
            by_test[test_id]["strict_validation_entries"] += 1
        elif event.get("kind") == "subprocess_spawn":
            by_test[test_id]["subprocess_spawns"] += 1
            if event.get("is_git"):
                by_test[test_id]["git_commands"] += 1
            if event.get("is_foundationctl"):
                by_test[test_id]["foundationctl_invocations"] += 1
            if event.get("is_strict_check"):
                by_test[test_id]["literal_check_strict_requests"] += 1
        blind_spots: list[str] = []
        reason = event.get("instrumentation_blind_spot")
        if event.get("kind") == "instrumentation_blind_spot":
            event_reason = event.get("reason")
            if isinstance(event_reason, str):
                blind_spots.append(event_reason)
        if (
            isinstance(reason, str)
            and event.get("kind") in {"subprocess_spawn", "subprocess_spawn_error"}
            and (event.get("is_python") or event.get("is_foundationctl"))
            and not event.get("instrumentation_propagated", False)
        ):
            blind_spots.append(reason)
        observation_reasons = event.get("observation_blind_spots")
        if isinstance(observation_reasons, list):
            blind_spots.extend(
                value for value in observation_reasons if isinstance(value, str)
            )
        for blind_spot in blind_spots:
            by_test[test_id][f"blind_spot:{blind_spot}"] += 1
    fields = (
        "subprocess_spawns",
        "git_commands",
        "foundationctl_invocations",
        "strict_validation_entries",
        "literal_check_strict_requests",
    )
    for timing in timings:
        observed = by_test[
            hashlib.sha256(os.fsencode(timing["test_id"])).hexdigest()
        ]
        timing["observed_operations"] = {
            field: observed.get(field, 0) for field in fields
        }
        timing["observed_operations"]["accounting_blind_spot_reason_counts"] = {
            key.removeprefix("blind_spot:"): count
            for key, count in sorted(observed.items())
            if key.startswith("blind_spot:")
        }


def baseline_manifest(repo: Path) -> tuple[list[str], dict[str, Any]]:
    path = repo / "experiments/lm_core/reconciliation/control_plane_cost_baseline.json"
    payload = json.loads(path.read_text(encoding="utf-8"))
    expected = [
        row["test_id"] for row in payload["measurement"]["full_receipt"]["tests"]
    ]
    return expected, {
        "path": str(path.relative_to(repo)),
        "bytes": path.stat().st_size,
        "sha256": sha256_file(path),
        "measurement_commit": payload["authority"][
            "registered_audit_and_measurement_baseline"
        ]["commit"],
        "prior_result_successful": payload["measurement"]["exact_summary"]["successful"],
        "prior_stale_map_failures": len(
            payload["measurement"]["stale_formal_map_test_failures"]
        ),
    }


def test_id_digest(ids_in_order: Iterable[str]) -> str:
    return hashlib.sha256("\n".join(ids_in_order).encode("utf-8")).hexdigest()


def reconcile_foundation_manifest(
    current_ids: list[str], baseline_ids: list[str]
) -> dict[str, Any]:
    """Keep the historical census immutable while admitting explicit additions.

    Every baseline ID must remain present in its original relative order.  New
    IDs may appear anywhere, but are surfaced in current discovery order.  A
    duplicate on either side, a removed baseline ID, or a reordered baseline ID
    makes the relation non-compatible.
    """

    if any(type(value) is not str for value in [*baseline_ids, *current_ids]):
        raise ValueError("Foundation test manifest IDs must be strings")
    baseline_unique = len(baseline_ids) == len(set(baseline_ids))
    current_unique = len(current_ids) == len(set(current_ids))
    baseline_set = set(baseline_ids)
    observed_baseline_ids = [
        test_id for test_id in current_ids if test_id in baseline_set
    ]
    additions = [test_id for test_id in current_ids if test_id not in baseline_set]
    order_preserved = observed_baseline_ids == baseline_ids
    return {
        "relation": "immutable_baseline_ordered_subsequence",
        "compatible": baseline_unique and current_unique and order_preserved,
        "baseline_count": len(baseline_ids),
        "baseline_ids_sha256": test_id_digest(baseline_ids),
        "baseline_ids_unique": baseline_unique,
        "current_count": len(current_ids),
        "current_ids_unique": current_unique,
        "baseline_order_preserved": order_preserved,
        "addition_count": len(additions),
        "addition_ids_in_order": additions,
        "addition_ids_sha256": test_id_digest(additions),
    }


_PRIMARY_RESULT: unittest.TextTestResult | None = None
_TEST_TELEMETRY_INSTALLED = False
_TEST_TELEMETRY_STARTED_NS = 0
_TEST_TELEMETRY_USAGE: dict[str, float] = {}


def _safe_test_id(value: str, suite_name: str) -> bool:
    if not re.fullmatch(r"[A-Za-z0-9_.]+", value):
        return False
    if suite_name == "foundation":
        return value.startswith(
            (
                "test_foundationctl.",
                "test_foundationctl_integration.",
                "tests.test_foundationctl.",
                "tests.test_foundationctl_integration.",
            )
        )
    return value.startswith(("test_", "experiments.lm_core.tests.test_"))


def _finish_attached_test_events() -> None:
    """Append a bounded summary; only the parent observer writes the report."""

    result = _PRIMARY_RESULT
    suite_name = os.environ.get("FOUNDATION_TELEMETRY_TEST_SUITE")
    if suite_name not in {"foundation", "living-mind"}:
        return
    try:
        timings = list(getattr(result, "_foundation_timings", [])) if result else []
        running = list(getattr(result, "_foundation_starts", {})) if result else []
        unknown_rows = sum(row.get("status") == "unknown" for row in timings)
        usage = usage_delta(usage_snapshot(), _TEST_TELEMETRY_USAGE)
        hooks.append_event(
            "test_run_summary",
            suite=suite_name,
            result_present=result is not None,
            successful=bool(result and result.wasSuccessful()),
            tests_run=int(result.testsRun if result else 0),
            failures=len(result.failures) if result else 0,
            errors=len(result.errors) if result else 0,
            skipped=len(result.skipped) if result else 0,
            expected_failures=len(result.expectedFailures) if result else 0,
            unexpected_successes=len(result.unexpectedSuccesses) if result else 0,
            timing_row_count=len(timings),
            running_row_count=len(running),
            unknown_row_count=unknown_rows,
            unsafe_test_id_count=int(
                getattr(result, "_foundation_unsafe_test_ids", 0)
            ) if result else 1,
            unpaired_outcome_count=int(
                getattr(result, "_foundation_unpaired_outcomes", 0)
            ) if result else 1,
            strict_wrapper_installed=bool(
                getattr(result, "_foundation_strict_wrapper_installed", False)
            ),
            started_monotonic_ns=_TEST_TELEMETRY_STARTED_NS,
            finished_monotonic_ns=time.monotonic_ns(),
            cpu=usage,
        )
    except BaseException:
        hooks.mark_instrumentation_failure("test_telemetry_update_failed")
    finally:
        set_current_test(None)


def build_attached_test_report(
    *,
    events: list[dict[str, Any]],
    suite_name: str,
    root_pid: int,
    full_manifest: bool,
    expected_foundation_ids: list[str] | None,
    foundation_baseline: dict[str, Any] | None,
    transcript_parse_error_count: int,
) -> dict[str, Any]:
    """Build a parent-owned report from root-only, append-only test events."""

    if suite_name not in {"foundation", "living-mind"}:
        raise ValueError("unknown attached test suite")
    root_events = [event for event in events if event.get("pid") == root_pid]
    summary_rows = [
        event for event in root_events if event.get("kind") == "test_run_summary"
    ]
    timing_events = [
        event for event in root_events if event.get("kind") == "test_finished"
    ]
    timings: list[dict[str, Any]] = []
    malformed_timing_rows = 0
    allowed_statuses = {
        "success", "failure", "error", "skipped", "expected_failure",
        "unexpected_success",
    }
    for event in timing_events:
        test_id = event.get("safe_test_id")
        status_value = event.get("status")
        wall_seconds = event.get("wall_seconds")
        cpu = event.get("cpu")
        if (
            not isinstance(test_id, str)
            or not _safe_test_id(test_id, suite_name)
            or status_value not in allowed_statuses
            or not isinstance(wall_seconds, (int, float))
            or wall_seconds < 0
            or not isinstance(cpu, dict)
        ):
            malformed_timing_rows += 1
            continue
        timings.append(
            {
                "test_id": test_id,
                "status": status_value,
                "wall_seconds": float(wall_seconds),
                "cpu": cpu,
            }
        )
    merge_operation_counts(timings, events)
    ids_in_order = [row["test_id"] for row in timings]
    summary = summary_rows[0] if len(summary_rows) == 1 else {}
    manifest_compatibility: dict[str, Any] | None = None
    if suite_name == "foundation" and full_manifest:
        manifest_compatibility = reconcile_foundation_manifest(
            ids_in_order, expected_foundation_ids or []
        )
    manifest_match = (
        manifest_compatibility["compatible"]
        if manifest_compatibility is not None
        else None
    )
    strict_expected = suite_name == "foundation"
    strict_installed = summary.get("strict_wrapper_installed") is True
    tests_run = summary.get("tests_run")
    accounting_complete = bool(
        len(summary_rows) == 1
        and not transcript_parse_error_count
        and not malformed_timing_rows
        and isinstance(tests_run, int)
        and tests_run == len(timings)
        and summary.get("timing_row_count") == len(timings)
        and summary.get("running_row_count") == 0
        and summary.get("unknown_row_count") == 0
        and summary.get("unsafe_test_id_count") == 0
        and summary.get("unpaired_outcome_count") == 0
        and (not strict_expected or strict_installed)
        and (not full_manifest or suite_name != "foundation" or manifest_match)
    )
    started_ns = summary.get("started_monotonic_ns")
    finished_ns = summary.get("finished_monotonic_ns")
    wall_seconds = (
        (finished_ns - started_ns) / 1_000_000_000
        if isinstance(started_ns, int)
        and isinstance(finished_ns, int)
        and finished_ns >= started_ns
        else None
    )
    pattern = "test_foundationctl*.py" if suite_name == "foundation" else "test_*.py"
    return {
        "schema_version": SCHEMA_VERSION,
        "artifact_kind": "foundation-creditless-test-telemetry",
        "authority": "diagnostic_only_no_execution_review_integration_promotion_or_credit",
        "suite": suite_name,
        "finished_at": utc_now(),
        "selection": {
            "mode": "discovery" if full_manifest else "selector",
            "pattern": pattern if full_manifest else None,
            "attached_to_unchanged_unittest_argv": True,
        },
        "manifest": {
            "match": manifest_match,
            "compatibility": manifest_compatibility,
            "ids_in_order": ids_in_order,
            "ids_sha256": test_id_digest(ids_in_order),
            "baseline": foundation_baseline,
            "previous_two_stale_map_outcomes_are_historical_non_green_cost_evidence": True,
        },
        "result": {
            "successful": summary.get("successful") is True,
            "tests_run": tests_run if isinstance(tests_run, int) else 0,
            "failures": summary.get("failures"),
            "errors": summary.get("errors"),
            "skipped": summary.get("skipped"),
            "expected_failures": summary.get("expected_failures"),
            "unexpected_successes": summary.get("unexpected_successes"),
        },
        "timing": {
            "clock": "time.monotonic",
            "wall_seconds": wall_seconds,
            "cpu": summary.get("cpu"),
        },
        "tests": timings,
        "instrumentation": {
            "parent_owned_post_hoc_report": True,
            "root_pid_only": True,
            "summary_event_count": len(summary_rows),
            "timing_event_count": len(timing_events),
            "malformed_timing_row_count": malformed_timing_rows,
            "strict_in_process_wrapper_installed": strict_installed,
            "strict_in_process_wrapper_expected": strict_expected,
            "event_parse_error_count": transcript_parse_error_count,
            "accounting_complete": accounting_complete,
            "per_test_cpu_note": "RUSAGE_SELF plus reaped RUSAGE_CHILDREN delta includes in-process hook overhead",
        },
        "raw_child_output_persisted": False,
        "raw_environment_values_persisted": False,
    }


def install_attached_test_telemetry() -> bool:
    """Attach timing to the existing unittest runner without replacing its argv."""

    global _TEST_TELEMETRY_INSTALLED, _TEST_TELEMETRY_STARTED_NS
    global _TEST_TELEMETRY_USAGE
    if _TEST_TELEMETRY_INSTALLED:
        return True
    suite_name = os.environ.get("FOUNDATION_TELEMETRY_TEST_SUITE")
    if suite_name not in {"foundation", "living-mind"}:
        return False
    originals = {
        name: getattr(unittest.TextTestResult, name)
        for name in (
            "startTest", "stopTest", "addSuccess", "addFailure", "addError",
            "addSkip", "addExpectedFailure", "addUnexpectedSuccess", "addSubTest",
        )
    }

    def is_primary(result: unittest.TextTestResult) -> bool:
        return result is _PRIMARY_RESULT

    def start_test(result: unittest.TextTestResult, test: unittest.case.TestCase) -> None:
        global _PRIMARY_RESULT
        if _PRIMARY_RESULT is None:
            _PRIMARY_RESULT = result
            result._foundation_timings = []  # type: ignore[attr-defined]
            result._foundation_starts = {}  # type: ignore[attr-defined]
            result._foundation_statuses = {}  # type: ignore[attr-defined]
            result._foundation_unsafe_test_ids = 0  # type: ignore[attr-defined]
            result._foundation_unpaired_outcomes = 0  # type: ignore[attr-defined]
            module = sys.modules.get("test_foundationctl") or sys.modules.get(
                "tests.test_foundationctl"
            )
            ctl = getattr(module, "CTL", None)
            result._foundation_strict_wrapper_installed = bool(  # type: ignore[attr-defined]
                ctl is not None and hooks.wrap_validate_program(ctl)
            )
        if is_primary(result):
            try:
                test_id = test.id()
                if not _safe_test_id(test_id, suite_name):
                    result._foundation_unsafe_test_ids += 1  # type: ignore[attr-defined]
                    test_id = "__unsafe_test_id__"
                prior = os.environ.get(hooks.TEST_ID_ENV)
                os.environ[hooks.TEST_ID_ENV] = test_id
                set_current_test(test_id)
                result._foundation_starts[test_id] = (  # type: ignore[attr-defined]
                    time.monotonic_ns(), usage_snapshot(), prior
                )
                result._foundation_statuses[test_id] = "running"  # type: ignore[attr-defined]
            except BaseException:
                hooks.mark_instrumentation_failure("test_telemetry_update_failed")
        originals["startTest"](result, test)

    def set_status(name: str, status: str):
        original = originals[name]

        def method(result: unittest.TextTestResult, test: unittest.case.TestCase, *args: Any) -> None:
            if is_primary(result):
                try:
                    test_id = test.id()
                    if (
                        _safe_test_id(test_id, suite_name)
                        and test_id in result._foundation_starts  # type: ignore[attr-defined]
                    ):
                        result._foundation_statuses[test_id] = status  # type: ignore[attr-defined]
                    else:
                        result._foundation_unpaired_outcomes += 1  # type: ignore[attr-defined]
                except BaseException:
                    hooks.mark_instrumentation_failure("test_telemetry_update_failed")
            original(result, test, *args)

        return method

    def add_subtest(
        result: unittest.TextTestResult,
        test: unittest.case.TestCase,
        subtest: Any,
        err: Any,
    ) -> None:
        if is_primary(result) and err is not None:
            try:
                test_id = test.id()
                if _safe_test_id(test_id, suite_name):
                    result._foundation_statuses[test_id] = (  # type: ignore[attr-defined]
                        "failure"
                        if issubclass(err[0], test.failureException)
                        else "error"
                    )
            except BaseException:
                hooks.mark_instrumentation_failure("test_telemetry_update_failed")
        originals["addSubTest"](result, test, subtest, err)

    def stop_test(result: unittest.TextTestResult, test: unittest.case.TestCase) -> None:
        if is_primary(result):
            try:
                test_id = test.id()
                if _safe_test_id(test_id, suite_name):
                    started_ns, started_usage, prior = result._foundation_starts.pop(  # type: ignore[attr-defined]
                        test_id
                    )
                    row = {
                        "test_id": test_id,
                        "status": result._foundation_statuses.pop(  # type: ignore[attr-defined]
                            test_id, "unknown"
                        ),
                        "wall_seconds": (
                            time.monotonic_ns() - started_ns
                        ) / 1_000_000_000,
                        "cpu": usage_delta(usage_snapshot(), started_usage),
                    }
                    result._foundation_timings.append(row)  # type: ignore[attr-defined]
                    try:
                        hooks.append_event(
                            "test_finished",
                            safe_test_id=test_id,
                            status=row["status"],
                            wall_seconds=row["wall_seconds"],
                            cpu=row["cpu"],
                        )
                    except BaseException:
                        hooks.mark_instrumentation_failure(
                            "test_telemetry_update_failed"
                        )
                    if prior is None:
                        os.environ.pop(hooks.TEST_ID_ENV, None)
                    else:
                        os.environ[hooks.TEST_ID_ENV] = prior
                    set_current_test(None)
            except BaseException:
                hooks.mark_instrumentation_failure("test_telemetry_update_failed")
        originals["stopTest"](result, test)

    unittest.TextTestResult.startTest = start_test  # type: ignore[assignment]
    unittest.TextTestResult.stopTest = stop_test  # type: ignore[assignment]
    unittest.TextTestResult.addSuccess = set_status("addSuccess", "success")  # type: ignore[assignment]
    unittest.TextTestResult.addFailure = set_status("addFailure", "failure")  # type: ignore[assignment]
    unittest.TextTestResult.addError = set_status("addError", "error")  # type: ignore[assignment]
    unittest.TextTestResult.addSkip = set_status("addSkip", "skipped")  # type: ignore[assignment]
    unittest.TextTestResult.addExpectedFailure = set_status(  # type: ignore[assignment]
        "addExpectedFailure", "expected_failure"
    )
    unittest.TextTestResult.addUnexpectedSuccess = set_status(  # type: ignore[assignment]
        "addUnexpectedSuccess", "unexpected_success"
    )
    unittest.TextTestResult.addSubTest = add_subtest  # type: ignore[assignment]
    _TEST_TELEMETRY_STARTED_NS = time.monotonic_ns()
    _TEST_TELEMETRY_USAGE = usage_snapshot()
    atexit.register(_finish_attached_test_events)
    _TEST_TELEMETRY_INSTALLED = True
    return True


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("selectors", nargs="*")
    parser.add_argument("--suite", choices=("foundation", "living-mind"), required=True)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--verbosity", type=int, choices=(0, 1, 2), default=1)
    return parser.parse_args(argv)


def main(argv: list[str]) -> int:
    if argv and argv[0] == "focused-silent":
        if len(argv) != 3 or argv[1] not in {"foundation", "living-mind"}:
            raise SystemExit("usage: focused-silent SUITE SELECTOR")
        suite_name, selector = argv[1:]
        allowed = (
            selector.startswith(FOUNDATION_SELECTOR_PREFIXES)
            or selector.startswith("tests.test_foundationctl.")
        ) if suite_name == "foundation" else bool(
            re.fullmatch(r"experiments\.lm_core\.tests\.test_[A-Za-z0-9_.]+", selector)
        )
        if not allowed:
            raise SystemExit("focused selector is outside the named suite")
        repo = Path(__file__).resolve().parents[4]
        for path in (repo, repo / "tests", repo / "experiments/lm_core/tests"):
            if str(path) not in sys.path:
                sys.path.insert(0, str(path))
        suite = unittest.defaultTestLoader.loadTestsFromName(selector)
        result = unittest.TextTestRunner(
            stream=io.StringIO(), verbosity=0
        ).run(suite)
        return 0 if result.wasSuccessful() else 1
    args = parse_args(argv)
    repo = args.repo.resolve()
    output = args.output.resolve()
    try:
        output.relative_to(repo)
    except ValueError:
        pass
    else:
        raise SystemExit("test telemetry output must be outside the repository")
    if output.exists():
        raise SystemExit(f"refusing to overwrite test telemetry report: {output}")
    output.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    if args.suite == "foundation":
        tests_dir = repo / "tests"
        pattern = "test_foundationctl*.py"
        selector_allowed = lambda value: value.startswith(FOUNDATION_SELECTOR_PREFIXES)
    else:
        tests_dir = repo / "experiments/lm_core/tests"
        pattern = "test_*.py"
        selector_allowed = lambda value: bool(
            re.fullmatch(r"test_[A-Za-z0-9_.]+", value)
        )
    for selector in args.selectors:
        if not selector_allowed(selector):
            raise SystemExit(f"selector outside {args.suite} tests: {selector}")

    for path in (tests_dir, repo):
        path_text = str(path)
        if path_text not in sys.path:
            sys.path.insert(0, path_text)
    loader = unittest.defaultTestLoader
    if args.selectors:
        suite = loader.loadTestsFromNames(args.selectors)
        selection: dict[str, Any] = {
            "mode": "selectors",
            "selectors": list(args.selectors),
        }
    else:
        suite = loader.discover(
            start_dir=str(tests_dir),
            pattern=pattern,
            top_level_dir=str(tests_dir),
        )
        selection = {"mode": "discovery", "pattern": pattern}
    discovered_ids = [test.id() for test in iter_tests(suite)]
    for test_id in discovered_ids:
        if not re.fullmatch(r"[A-Za-z0-9_.]+", test_id):
            raise SystemExit("discovered test ID is not safe telemetry text")
    if args.suite == "foundation":
        expected_ids, baseline = baseline_manifest(repo)
        manifest_compatibility = (
            reconcile_foundation_manifest(discovered_ids, expected_ids)
            if not args.selectors
            else None
        )
        manifest_match = (
            manifest_compatibility["compatible"]
            if manifest_compatibility is not None
            else None
        )
    else:
        expected_ids = []
        baseline = None
        manifest_compatibility = None
        manifest_match = None
    if manifest_match is False:
        report = {
            "schema_version": SCHEMA_VERSION,
            "artifact_kind": "foundation-creditless-test-telemetry",
            "authority": "diagnostic_only_no_credit",
            "suite": args.suite,
            "selection": selection,
            "manifest": {
                "match": False,
                "compatibility": manifest_compatibility,
                "discovered_count": len(discovered_ids),
                "expected_count": len(expected_ids),
                "discovered_ids_sha256": test_id_digest(discovered_ids),
                "expected_ids_sha256": test_id_digest(expected_ids),
                "baseline": baseline,
            },
            "result": {"successful": False, "tests_run": 0},
            "raw_child_output_persisted": False,
        }
        atomic_json(output, report)
        print("FATAL: Foundation test manifest differs from LMWORK-0052", file=sys.stderr)
        return 86

    strict_wrapper_installed = False
    module = sys.modules.get("test_foundationctl")
    ctl = getattr(module, "CTL", None)
    if ctl is not None:
        strict_wrapper_installed = hooks.wrap_validate_program(ctl)

    started_at = utc_now()
    wall_start = time.monotonic_ns()
    usage_start = usage_snapshot()
    runner = unittest.TextTestRunner(
        verbosity=args.verbosity,
        resultclass=TimingTextResult,
    )
    result = runner.run(suite)
    usage_end = usage_snapshot()
    wall_end = time.monotonic_ns()
    finished_at = utc_now()
    set_current_test(None)

    event_path_text = os.environ.get(hooks.EVENTS_ENV)
    events: list[dict[str, Any]] = []
    parse_errors: list[str] = []
    if event_path_text:
        try:
            events, parse_errors = load_events(Path(event_path_text))
        except BaseException as exc:
            parse_errors = [f"event_transcript_read_{type(exc).__name__}"]
    timings = list(result.timings)
    merge_operation_counts(timings, events)
    source_files = [
        {
            "path": str(path.relative_to(repo)),
            "bytes": path.stat().st_size,
            "sha256": sha256_file(path),
        }
        for path in sorted(tests_dir.glob(pattern))
    ]
    report = {
        "schema_version": SCHEMA_VERSION,
        "artifact_kind": "foundation-creditless-test-telemetry",
        "authority": "diagnostic_only_no_execution_review_integration_promotion_or_credit",
        "suite": args.suite,
        "started_at": started_at,
        "finished_at": finished_at,
        "selection": {
            **selection,
            "discovered_test_count": len(discovered_ids),
            "source_files": source_files,
        },
        "manifest": {
            "match": manifest_match,
            "compatibility": manifest_compatibility,
            "ids_in_order": discovered_ids,
            "ids_sha256": test_id_digest(discovered_ids),
            "baseline": baseline,
            "previous_two_stale_map_outcomes_are_historical_non_green_cost_evidence": True,
        },
        "result": {
            "successful": result.wasSuccessful(),
            "tests_run": result.testsRun,
            "failures": len(result.failures),
            "errors": len(result.errors),
            "skipped": len(result.skipped),
            "expected_failures": len(result.expectedFailures),
            "unexpected_successes": len(result.unexpectedSuccesses),
        },
        "timing": {
            "clock": "time.monotonic",
            "wall_seconds": (wall_end - wall_start) / 1_000_000_000,
            "cpu": usage_delta(usage_end, usage_start),
        },
        "tests": timings,
        "instrumentation": {
            "strict_in_process_wrapper_installed": strict_wrapper_installed,
            "strict_in_process_wrapper_expected": args.suite == "foundation",
            "event_transcript_present": bool(event_path_text),
            "events_visible_at_report_time": len(events),
            "event_parse_errors": parse_errors,
            "accounting_complete": bool(event_path_text)
            and not parse_errors
            and (args.suite != "foundation" or strict_wrapper_installed),
            "per_test_cpu_note": "RUSAGE_SELF plus reaped RUSAGE_CHILDREN delta includes in-process observer overhead",
        },
        "raw_child_output_persisted": False,
        "raw_environment_values_persisted": False,
    }
    atomic_json(output, report)
    print(f"{args.suite} test telemetry written", file=sys.stderr)
    return 0 if result.wasSuccessful() else 1


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

#!/usr/bin/env python3
"""Stream one gate live while writing a bounded, creditless telemetry receipt.

Child stdout and stderr remain separate byte streams.  The observer hashes and
relays every byte in order on its original file descriptor; it never stores raw
child output.  Quiet-period heartbeat and receipt lines are framed observer
records on stderr and are excluded from the child-stderr digest.
"""

from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import datetime as dt
import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import platform
import re
import resource
import selectors
import signal
import subprocess
import stat
import sys
import time
from typing import Any, Iterable, Mapping

try:
    import fcntl
except ImportError:  # pragma: no cover - supported Foundation hosts are POSIX.
    fcntl = None  # type: ignore[assignment]

_HOOKS_PATH = Path(__file__).resolve().parent / "foundation_measure_hooks.py"
_HOOKS_SPEC = importlib.util.spec_from_file_location(
    "foundation_measure_hooks", _HOOKS_PATH
)
if _HOOKS_SPEC is None or _HOOKS_SPEC.loader is None:  # pragma: no cover
    raise ImportError("cannot load Foundation telemetry hooks")
hooks = importlib.util.module_from_spec(_HOOKS_SPEC)
_HOOKS_SPEC.loader.exec_module(hooks)
sys.modules["foundation_measure_hooks"] = hooks


SCHEMA_VERSION = 1
HEARTBEAT_PREFIX = b"\x1eFOUNDATION_TELEMETRY_HEARTBEAT "
FRAME_SUFFIX = b"\x1f\n"
DEFAULT_HEARTBEAT_SECONDS = 25.0
MAX_HEARTBEAT_SECONDS = 30.0
DEFAULT_RSS_INTERVAL_MS = 1000
SECRET_PATTERN = re.compile(
    r"(?i)(?:password|passwd|secret|token|credential|authorization|bearer|api[_-]?key)"
)
SAFE_LABEL_PATTERN = re.compile(r"[A-Za-z0-9_.:/ -]{1,128}\Z")
ALLOWED_GATE_LABELS = {
    "lean-build", "genviews-axiom", "program-strict", "program-views",
    "research-hypotheses", "research-backlog",
    "living-mind-status", "foundation-tests", "living-mind-tests",
    "n2-regressions", "generated-diff", "cert-r0-value", "cert-clr-repulsion",
    "cert-alpha-readout", "cert-noise-band", "cert-bessel-ratios",
    "cert-lt03-decalibration", "cert-annealed-extinction",
    "cert-binding-verdict", "cert-edge-memory-instrument", "cert-edge-verdicts",
    "fixture-pass", "fixture-fail", "fixture-timeout", "fixture-signal",
    "fixture-binary", "fixture-dual-stream", "fixture-secret",
    "fixture-site-chain", "fixture-import-collision", "fixture-pythonpath",
    "fixture-real-foundation", "fixture-marker-failure", "fixture-group-signal",
    "fixture-target-term", "fixture-pgrp", "fixture-heartbeat",
    "fixture-current-item",
}
KNOWN_FAILURE_CODES = {
    "attach_event_append_failed", "current_test_update_failed",
    "event_transcript_read_failed", "failure_marker_append_failed",
    "instrumentation_path_mismatch", "later_strict_event_append_failed",
    "profiler_blind_spot_append_failed", "repository_after_snapshot_failed",
    "root_spawn_event_append_failed", "rss_observer_failed",
    "sitecustomize_attach_failed", "spawn_error_event_append_failed",
    "spawn_event_append_failed", "strict_event_append_failed",
    "strict_profile_event_append_failed", "tracked_file_after_snapshot_failed",
    "targeted_job_control_signal_ambiguous",
    "test_report_build_failed", "test_report_write_failed",
    "test_telemetry_update_failed",
    "unknown_instrumentation_failure",
}
KNOWN_BLIND_SPOT_REASONS = {
    "environment_mapping_not_safely_inspected",
    "expected_python_attach_missing",
    "instrumentation_directory_not_on_pythonpath",
    "opaque_argv_not_inspected",
    "opaque_cwd_not_inspected",
    "opaque_executable_override_not_inspected",
    "opaque_shell_flag_not_inspected",
    "native_root_descendant_launches_unobservable",
    "preexisting_sys_profile_not_replaced",
    "python_ignores_environment_or_user_paths",
    "shell_execution_not_decomposed",
    "telemetry_event_path_not_propagated",
    "telemetry_event_stream_redirected",
}
TRACKED_GENERATED_PATHS = (
    "generated/registry.yaml",
    "generated/program_status.md",
    "generated/program_graph.json",
    "generated/living_mind_status.md",
    "generated/living_mind_inventory.json",
    "experiments/lm_core/STATUS.md",
)
OBSERVER_SELF_TEST_ID_PREFIX = (
    "experiments.lm_core.tests.test_control_plane_measurement."
)
APPROVED_OBSERVER_SELF_TEST_BLIND_SPOTS = {
    "environment_mapping_not_safely_inspected",
    "instrumentation_directory_not_on_pythonpath",
    "opaque_argv_not_inspected",
    "opaque_cwd_not_inspected",
    "python_ignores_environment_or_user_paths",
    "telemetry_event_stream_redirected",
}
EXPLICIT_LOWER_BOUND_REASON_VOCABULARY = {
    "lean-build": {"native_root_descendant_launches_unobservable"},
    "genviews-axiom": {"native_root_descendant_launches_unobservable"},
    "program-strict": {"opaque_cwd_not_inspected"},
    "program-views": {"opaque_cwd_not_inspected"},
    "research-hypotheses": {
        "native_root_descendant_launches_unobservable",
        "opaque_cwd_not_inspected",
    },
    "research-backlog": {
        "native_root_descendant_launches_unobservable",
        "opaque_cwd_not_inspected",
    },
    "living-mind-status": {"opaque_cwd_not_inspected"},
    "foundation-tests": {"opaque_cwd_not_inspected"},
    "living-mind-tests": {
        "environment_mapping_not_safely_inspected",
        "instrumentation_directory_not_on_pythonpath",
        "opaque_argv_not_inspected",
        "opaque_cwd_not_inspected",
        "python_ignores_environment_or_user_paths",
        "telemetry_event_path_not_propagated",
        "telemetry_event_stream_redirected",
    },
    "generated-diff": {"native_root_descendant_launches_unobservable"},
}
TEST_GATE_SUITES = {
    "foundation-tests": "foundation",
    "living-mind-tests": "living-mind",
}
UNATTRIBUTED_TEST_ID = "__unattributed__"
UNATTRIBUTED_TEST_ID_SHA256 = hashlib.sha256(
    os.fsencode(UNATTRIBUTED_TEST_ID)
).hexdigest()
NATIVE_ROOT_BLIND_SPOT = "native_root_descendant_launches_unobservable"
PROCESS_ACCOUNTING_COVERAGE_NOTE = (
    "Python subprocess launches inheriting the hook are observed; native/C "
    "launches and Python -E/-I descendants are disclosed blind spots, never zeros."
)


class TelemetryError(RuntimeError):
    """A fail-closed observer configuration or accounting error."""


def validate_observer_self_test_lower_bounds(
    receipt: Mapping[str, Any], report: Mapping[str, Any]
) -> dict[str, Any]:
    """Accept only exact, test-attributed unknowns created by observer tests."""

    accounting = receipt.get("process_accounting", {})
    if accounting.get("complete"):
        raise TelemetryError("observer self-test exception used for complete accounting")
    if accounting.get("missing_python_attach_pids"):
        raise TelemetryError("observer self-test gate has a missing Python attach")
    reason_counts = accounting.get("instrumentation_blind_spot_reason_counts")
    binding_counts = accounting.get(
        "instrumentation_blind_spot_test_binding_counts"
    )
    if (
        not isinstance(reason_counts, dict)
        or not reason_counts
        or not isinstance(binding_counts, dict)
        or set(reason_counts) - APPROVED_OBSERVER_SELF_TEST_BLIND_SPOTS
        or set(binding_counts) != set(reason_counts)
    ):
        raise TelemetryError("observer self-test gate has an unapproved unknown")
    ids_in_order = report.get("manifest", {}).get("ids_in_order")
    timing_rows = report.get("tests")
    if not isinstance(ids_in_order, list) or not isinstance(timing_rows, list):
        raise TelemetryError("observer self-test report has no discovered ID manifest")
    if [row.get("test_id") for row in timing_rows] != ids_in_order:
        raise TelemetryError("observer self-test timing order differs from manifest")
    discovered_ids = {
        value for value in ids_in_order if isinstance(value, str)
    }
    expected_reason_counts: Counter[str] = Counter()
    expected_binding_counts: dict[str, Counter[str]] = defaultdict(Counter)
    attributed_test_ids: set[str] = set()
    for row in timing_rows:
        test_id = row.get("test_id")
        operations = row.get("observed_operations", {})
        reasons = operations.get("accounting_blind_spot_reason_counts", {})
        if not isinstance(reasons, dict):
            raise TelemetryError("observer self-test reason row is malformed")
        if not reasons:
            continue
        if (
            not isinstance(test_id, str)
            or test_id not in discovered_ids
            or not test_id.startswith(OBSERVER_SELF_TEST_ID_PREFIX)
            or set(reasons) - APPROVED_OBSERVER_SELF_TEST_BLIND_SPOTS
        ):
            raise TelemetryError("unknown is not bound to a discovered observer test")
        digest = hashlib.sha256(os.fsencode(test_id)).hexdigest()
        attributed_test_ids.add(test_id)
        for reason, count in reasons.items():
            if type(count) is not int or count <= 0:
                raise TelemetryError("observer self-test reason count is invalid")
            expected_reason_counts[reason] += count
            expected_binding_counts[reason][digest] += count
    normalized_reason_counts = dict(sorted(expected_reason_counts.items()))
    normalized_binding_counts = {
        reason: dict(sorted(counts.items()))
        for reason, counts in sorted(expected_binding_counts.items())
    }
    if normalized_reason_counts != dict(sorted(reason_counts.items())):
        raise TelemetryError("observer self-test event/report reason totals differ")
    if normalized_binding_counts != binding_counts:
        raise TelemetryError("observer self-test event/report attribution differs")
    return {
        "accepted_explicit_lower_bound": True,
        "global_accounting_complete": False,
        "approved_reason_counts": normalized_reason_counts,
        "attributed_tracked_test_count": len(attributed_test_ids),
        "event_report_histograms_equal": True,
    }


def utc_now() -> str:
    return dt.datetime.now(dt.timezone.utc).isoformat(timespec="microseconds").replace(
        "+00:00", "Z"
    )


def write_all(descriptor: int, payload: bytes) -> None:
    """Write all bytes, handling partial writes and EINTR explicitly."""

    view = memoryview(payload)
    while view:
        try:
            written = os.write(descriptor, view)
        except InterruptedError:
            continue
        if written <= 0:
            raise OSError("telemetry relay made no progress")
        view = view[written:]


def sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(block)
    return digest.hexdigest()


def _append_ndjson(path: Path, event: Mapping[str, Any]) -> None:
    if fcntl is None:
        raise TelemetryError("Foundation telemetry requires POSIX fcntl.flock")
    encoded = (
        json.dumps(dict(event), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        + "\n"
    ).encode("utf-8")
    descriptor = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_APPEND, 0o600)
    try:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
        write_all(descriptor, encoded)
    finally:
        try:
            fcntl.flock(descriptor, fcntl.LOCK_UN)
        finally:
            os.close(descriptor)


def _append_ndjson_fd(descriptor: int, event: Mapping[str, Any]) -> None:
    if fcntl is None:
        raise TelemetryError("Foundation telemetry requires POSIX fcntl.flock")
    encoded = (
        json.dumps(dict(event), sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        + "\n"
    ).encode("utf-8")
    fcntl.flock(descriptor, fcntl.LOCK_EX)
    try:
        write_all(descriptor, encoded)
    finally:
        fcntl.flock(descriptor, fcntl.LOCK_UN)


def _append_marker_fd(descriptor: int, code: str) -> None:
    encoded = (code + "\n").encode("ascii", errors="strict")
    if fcntl is not None:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
    try:
        write_all(descriptor, encoded)
    finally:
        if fcntl is not None:
            fcntl.flock(descriptor, fcntl.LOCK_UN)


def read_same_fd(descriptor: int, maximum_bytes: int) -> tuple[bytes, os.stat_result]:
    if fcntl is not None:
        fcntl.flock(descriptor, fcntl.LOCK_EX)
    try:
        metadata = os.fstat(descriptor)
        if not stat.S_ISREG(metadata.st_mode):
            raise TelemetryError("telemetry descriptor is no longer a regular file")
        if metadata.st_size > maximum_bytes:
            raise TelemetryError("telemetry diagnostic file exceeds its bound")
        os.lseek(descriptor, 0, os.SEEK_SET)
        chunks: list[bytes] = []
        remaining = metadata.st_size
        while remaining:
            block = os.read(descriptor, min(1024 * 1024, remaining))
            if not block:
                raise TelemetryError("telemetry diagnostic file ended early")
            chunks.append(block)
            remaining -= len(block)
        return b"".join(chunks), metadata
    finally:
        if fcntl is not None:
            fcntl.flock(descriptor, fcntl.LOCK_UN)


def path_binding(path: Path, repo: Path | None = None) -> dict[str, Any]:
    encoded = os.fsencode(str(path))
    relation = "unclassified"
    if repo is not None:
        if path == repo:
            relation = "repository_root"
        elif _is_within(path, repo):
            relation = "repository_descendant"
        else:
            relation = "outside_repository"
    return {
        "bytes": len(encoded),
        "sha256": hashlib.sha256(encoded).hexdigest(),
        "relation": relation,
        "raw_value_persisted": False,
    }


def _event(run_id: str, label: str, kind: str, **payload: Any) -> dict[str, Any]:
    return {
        "schema_version": SCHEMA_VERSION,
        "kind": kind,
        "time_ns": time.time_ns(),
        "monotonic_ns": time.monotonic_ns(),
        "pid": os.getpid(),
        "ppid": os.getppid(),
        "run_id": run_id,
        "gate_label": label,
        "test_id": "__observer__",
        "observer_owned": True,
        **payload,
    }


def _atomic_json(path: Path, payload: Mapping[str, Any]) -> None:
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


def _atomic_json_at(
    directory_descriptor: int, filename: str, payload: Mapping[str, Any]
) -> None:
    encoded = (json.dumps(dict(payload), indent=2, sort_keys=True) + "\n").encode(
        "utf-8"
    )
    temporary = f".{filename}.{os.getpid()}.tmp"
    descriptor = os.open(
        temporary,
        os.O_WRONLY | os.O_CREAT | os.O_EXCL,
        0o600,
        dir_fd=directory_descriptor,
    )
    try:
        write_all(descriptor, encoded)
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    os.replace(
        temporary,
        filename,
        src_dir_fd=directory_descriptor,
        dst_dir_fd=directory_descriptor,
    )


def _load_test_measurement_module(instrumentation_dir: Path) -> Any:
    module_path = instrumentation_dir / "measure_foundation_tests.py"
    spec = importlib.util.spec_from_file_location(
        "_foundation_measure_tests_parent", module_path
    )
    if spec is None or spec.loader is None:
        raise TelemetryError("cannot load per-test telemetry report builder")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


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
    delta = {key: max(0.0, after[key] - before[key]) for key in before}
    delta["self_total_seconds"] = (
        delta["self_user_seconds"] + delta["self_system_seconds"]
    )
    delta["completed_children_total_seconds"] = (
        delta["children_user_seconds"] + delta["children_system_seconds"]
    )
    delta["total_seconds"] = (
        delta["self_total_seconds"] + delta["completed_children_total_seconds"]
    )
    return delta


class ObserverProcesses:
    """Run and account for observer-owned commands outside measured counters."""

    def __init__(self, events_path: Path, events_descriptor: int, run_id: str, label: str) -> None:
        self.events_path = events_path
        self.events_descriptor = events_descriptor
        self.run_id = run_id
        self.label = label
        self.counts: Counter[str] = Counter({"telemetry_wrapper": 1})
        self.append(
            _event(run_id, label, "observer_process", role="telemetry_wrapper"),
        )

    def append(self, event: Mapping[str, Any]) -> None:
        _append_ndjson_fd(self.events_descriptor, event)

    def run(self, argv: list[str], *, cwd: Path) -> subprocess.CompletedProcess[bytes]:
        executable = Path(argv[0]).name
        self.counts[executable] += 1
        proc = hooks.original_popen()(
            argv,
            cwd=cwd,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        append_failed = False
        try:
            self.append(
                _event(
                    self.run_id,
                    self.label,
                    "observer_process_spawn",
                    argv=argv,
                    cwd=path_binding(cwd),
                    child_pid=proc.pid,
                    executable=(
                        executable if executable in {"git", "ps"} else "<observer>"
                    ),
                ),
            )
        except BaseException:
            append_failed = True
        stdout, stderr = proc.communicate()
        if append_failed:
            raise TelemetryError("observer process event append failed")
        return subprocess.CompletedProcess(argv, proc.returncode, stdout, stderr)


def git_bytes(observer: ObserverProcesses, repo: Path, *args: str) -> bytes:
    proc = observer.run(["git", *args], cwd=repo)
    if proc.returncode:
        message = proc.stderr.decode("utf-8", errors="replace").strip()
        raise TelemetryError(message or f"git {' '.join(args)} returned {proc.returncode}")
    return proc.stdout


def repository_snapshot(observer: ObserverProcesses, repo: Path) -> dict[str, Any]:
    status = git_bytes(observer, repo, "status", "--porcelain=v1")
    return {
        "head": git_bytes(observer, repo, "rev-parse", "HEAD").decode().strip(),
        "tree": git_bytes(observer, repo, "rev-parse", "HEAD^{tree}").decode().strip(),
        "status_porcelain_v1": {
            "bytes": len(status),
            "sha256": hashlib.sha256(status).hexdigest(),
            "entry_count": len(status.splitlines()),
            "clean": not status,
            "raw_paths_persisted": False,
        },
    }


def file_snapshot(repo: Path, paths: Iterable[str]) -> list[dict[str, Any]]:
    rows: list[dict[str, Any]] = []
    for relative_text in sorted(set(paths)):
        relative = Path(relative_text)
        if relative.is_absolute() or ".." in relative.parts:
            raise TelemetryError(f"tracked telemetry path escapes repository: {relative_text}")
        path = repo / relative
        try:
            path.parent.resolve().relative_to(repo)
        except ValueError as exc:
            raise TelemetryError(
                f"tracked telemetry path resolves outside repository: {relative_text}"
            ) from exc
        try:
            descriptor = os.open(
                path,
                os.O_RDONLY
                | getattr(os, "O_NONBLOCK", 0)
                | getattr(os, "O_NOFOLLOW", 0),
            )
        except FileNotFoundError:
            rows.append({"path": relative.as_posix(), "exists": False})
            continue
        try:
            metadata = os.fstat(descriptor)
            if not stat.S_ISREG(metadata.st_mode):
                raise TelemetryError(
                    f"tracked telemetry path is not regular: {relative.as_posix()}"
                )
            if metadata.st_size > 512 * 1024 * 1024:
                raise TelemetryError(
                    f"tracked telemetry path exceeds bound: {relative.as_posix()}"
                )
            digest = hashlib.sha256()
            remaining = metadata.st_size
            while remaining:
                block = os.read(descriptor, min(1024 * 1024, remaining))
                if not block:
                    raise TelemetryError(
                        f"tracked telemetry path ended early: {relative.as_posix()}"
                    )
                digest.update(block)
                remaining -= len(block)
            rows.append(
                {
                    "path": relative.as_posix(),
                    "exists": True,
                    "bytes": metadata.st_size,
                    "sha256": digest.hexdigest(),
                }
            )
        finally:
            os.close(descriptor)
    return rows


def _is_within(path: Path, parent: Path) -> bool:
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def validate_output_dir(output_dir: Path, repo: Path) -> Path:
    candidate = output_dir.expanduser()
    if not candidate.is_absolute():
        candidate = Path.cwd() / candidate
    original = candidate.lstat()
    if not stat.S_ISDIR(original.st_mode):
        raise TelemetryError("telemetry output must be a pre-created directory")
    if stat.S_IMODE(original.st_mode) != 0o700:
        raise TelemetryError("telemetry output directory permissions must be 0700")
    resolved = candidate.resolve(strict=True)
    if _is_within(resolved, repo):
        raise TelemetryError("telemetry output directory must be outside the repository")
    descriptor = os.open(
        candidate,
        os.O_RDONLY
        | getattr(os, "O_DIRECTORY", 0)
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0),
    )
    try:
        metadata = os.fstat(descriptor)
        if (
            not stat.S_ISDIR(metadata.st_mode)
            or (metadata.st_dev, metadata.st_ino)
            != (original.st_dev, original.st_ino)
        ):
            raise TelemetryError("telemetry output directory identity changed")
    finally:
        os.close(descriptor)
    return resolved


def validate_import_injection(
    instrumentation_dir: Path, prior_pythonpath: str | None
) -> dict[str, Any]:
    """Fail before spawn unless a pre-existing sitecustomize is safely chained."""

    module_names = sorted(path.stem for path in instrumentation_dir.glob("*.py"))
    search_path = []
    for value in sys.path:
        candidate = Path(value or os.getcwd()).resolve()
        if candidate != instrumentation_dir:
            search_path.append(value)
    if prior_pythonpath is not None:
        for value in prior_pythonpath.split(os.pathsep):
            candidate = Path(value or os.getcwd()).resolve()
            if candidate != instrumentation_dir and value not in search_path:
                search_path.append(value)
    collisions: list[dict[str, str]] = []
    chained_sitecustomize: dict[str, Any] | None = None
    for module_name in module_names:
        spec = importlib.machinery.PathFinder.find_spec(module_name, search_path)
        if spec is None or spec.origin in (None, "built-in", "frozen"):
            continue
        origin = Path(spec.origin).resolve()
        if not _is_within(origin, instrumentation_dir):
            if module_name == "sitecustomize" and callable(
                getattr(spec.loader, "get_code", None)
            ):
                chained_sitecustomize = {
                    "origin_binding": path_binding(origin),
                    "bytes": origin.stat().st_size if origin.is_file() else None,
                    "sha256": sha256_file(origin) if origin.is_file() else None,
                    "loader": (
                        type(spec.loader).__name__
                        if type(spec.loader).__name__
                        in {"SourceFileLoader", "SourcelessFileLoader"}
                        else "<other>"
                    ),
                }
                continue
            collisions.append(
                {"module": module_name, "existing_origin_binding": path_binding(origin)}
            )
    if collisions:
        names = ", ".join(row["module"] for row in collisions)
        raise TelemetryError(f"PYTHONPATH instrumentation would shadow: {names}")
    return {
        "checked_module_names": module_names,
        "collisions": [],
        "chained_preexisting_sitecustomize": chained_sitecustomize,
        "result": "pass",
    }


def _descendants(rows: Mapping[int, tuple[int, int]], root_pid: int) -> set[int]:
    found = {root_pid}
    changed = True
    while changed:
        changed = False
        for pid, (ppid, _rss) in rows.items():
            if pid not in found and ppid in found:
                found.add(pid)
                changed = True
    return found


def sample_process_tree(
    observer: ObserverProcesses,
    repo: Path,
    root_pid: int,
) -> tuple[int | None, int, str | None, set[int]]:
    proc = observer.run(["/bin/ps", "-axo", "pid=,ppid=,rss="], cwd=repo)
    if proc.returncode:
        return None, 0, f"ps_nonzero_exit_{proc.returncode}", set()
    rows: dict[int, tuple[int, int]] = {}
    try:
        for line in proc.stdout.decode("ascii", errors="strict").splitlines():
            fields = line.split()
            if len(fields) == 3:
                pid, ppid, rss_kib = map(int, fields)
                rows[pid] = (ppid, rss_kib)
    except (UnicodeError, ValueError) as exc:
        return None, 0, f"{type(exc).__name__}: {exc}", set()
    measured = _descendants(rows, root_pid)
    rss_kib = sum(rows[pid][1] for pid in measured if pid in rows)
    return rss_kib * 1024, len(measured), None, measured


def load_events(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    return parse_events_bytes(path.read_bytes())


def parse_events_bytes(payload: bytes) -> tuple[list[dict[str, Any]], list[str]]:
    events: list[dict[str, Any]] = []
    errors: list[str] = []
    for line_number, raw_line in enumerate(payload.splitlines(), 1):
        try:
            value = json.loads(raw_line)
            if not isinstance(value, dict):
                raise TypeError("event is not an object")
            events.append(value)
        except Exception as exc:
            errors.append(f"line_{line_number}_{type(exc).__name__}")
    return events, errors


def path_identity(path: Path, original: os.stat_result) -> tuple[bool, os.stat_result | None]:
    try:
        current = path.lstat()
    except FileNotFoundError:
        return False, None
    return (
        stat.S_ISREG(current.st_mode)
        and current.st_dev == original.st_dev
        and current.st_ino == original.st_ino,
        current,
    )


def directory_path_identity(
    path: Path, original: os.stat_result
) -> tuple[bool, os.stat_result | None]:
    try:
        current = path.lstat()
    except FileNotFoundError:
        return False, None
    return (
        stat.S_ISDIR(current.st_mode)
        and current.st_dev == original.st_dev
        and current.st_ino == original.st_ino,
        current,
    )


def sorted_counter(counter: Counter[str]) -> dict[str, int]:
    return dict(sorted(counter.items(), key=lambda item: (-item[1], item[0])))


def summarize_events(events: list[dict[str, Any]]) -> dict[str, Any]:
    spawns = [event for event in events if event.get("kind") == "subprocess_spawn"]
    roots = [event for event in events if event.get("kind") == "measured_root_spawn"]
    measured = roots + spawns
    executable_counts = Counter(str(row.get("executable", "<unknown>")) for row in measured)
    git_counts = Counter(
        str(row.get("git_subcommand") or "<none>")
        for row in measured
        if row.get("is_git")
    )
    ctl_counts = Counter(
        str(row.get("foundationctl_subcommand") or "<none>")
        for row in measured
        if row.get("is_foundationctl")
    )
    blind_spot_reasons: Counter[str] = Counter()
    blind_spot_test_bindings: dict[str, Counter[str]] = defaultdict(Counter)

    def add_blind_spot(reason: Any, row: Mapping[str, Any]) -> None:
        safe_reason = str(reason) if reason in KNOWN_BLIND_SPOT_REASONS else "<unknown>"
        binding = row.get("test_id_binding", {})
        digest = binding.get("sha256") if isinstance(binding, dict) else None
        safe_digest = (
            digest
            if isinstance(digest, str) and re.fullmatch(r"[0-9a-f]{64}", digest)
            else "__unattributed__"
        )
        blind_spot_reasons[safe_reason] += 1
        blind_spot_test_bindings[safe_reason][safe_digest] += 1

    for row in events:
        reason: Any = None
        if row.get("kind") == "instrumentation_blind_spot":
            reason = row.get("reason")
        elif (
            row.get("kind") in {"subprocess_spawn", "subprocess_spawn_error"}
            and (row.get("is_python") or row.get("is_foundationctl"))
            and not row.get("instrumentation_propagated", False)
        ):
            reason = row.get("instrumentation_blind_spot")
        if reason is not None:
            add_blind_spot(reason, row)
        observation_reasons = row.get("observation_blind_spots", [])
        if isinstance(observation_reasons, list):
            for observation_reason in observation_reasons:
                add_blind_spot(observation_reason, row)
    attached_pids = {
        int(row["pid"])
        for row in events
        if row.get("kind") == "python_instrumentation_attached"
        and isinstance(row.get("pid"), int)
    }
    expected_python_pids = {
        int(row["child_pid"])
        for row in measured
        if isinstance(row.get("child_pid"), int)
        and (
            bool(row.get("is_python"))
            or bool(row.get("is_foundationctl"))
        )
        and not row.get("python_isolated", False)
        and (
            row.get("kind") == "measured_root_spawn"
            or row.get("instrumentation_propagated", False)
        )
    }
    missing_attach_pids = sorted(expected_python_pids - attached_pids)
    measured_by_pid = {
        int(row["child_pid"]): row
        for row in measured
        if isinstance(row.get("child_pid"), int)
    }
    for missing_pid in missing_attach_pids:
        add_blind_spot(
            "expected_python_attach_missing",
            measured_by_pid.get(missing_pid, {}),
        )
    return {
        "measured_process_launches_observed": len(measured),
        "measured_root_processes": len(roots),
        "instrumented_descendant_spawns": len(spawns),
        "executable_counts": sorted_counter(executable_counts),
        "git": {
            "command_count": sum(bool(row.get("is_git")) for row in measured),
            "subcommand_counts": sorted_counter(git_counts),
        },
        "foundationctl": {
            "invocation_count": sum(
                bool(row.get("is_foundationctl")) for row in measured
            ),
            "subcommand_counts": sorted_counter(ctl_counts),
        },
        "strict_validation": {
            "observed_entries": sum(
                row.get("kind") == "strict_validation_in_process" for row in events
            ),
            "literal_check_strict_requests": sum(
                bool(row.get("is_strict_check")) for row in measured
            ),
            "note": "literal requests are a subset and are not added to entries",
        },
        "python_instrumentation_attach_count": sum(
            row.get("kind") == "python_instrumentation_attached" for row in events
        ),
        "expected_python_attach_pids": sorted(expected_python_pids),
        "missing_python_attach_pids": missing_attach_pids,
        "instrumentation_blind_spot_count": (
            sum(blind_spot_reasons.values())
        ),
        "instrumentation_blind_spot_reason_counts": sorted_counter(
            blind_spot_reasons
        ),
        "instrumentation_blind_spot_test_binding_counts": {
            reason: dict(sorted(counts.items()))
            for reason, counts in sorted(blind_spot_test_bindings.items())
        },
        "raw_blind_spot_event_rows_persisted": False,
    }


def _introduced_at(observer: ObserverProcesses, repo: Path, relative_path: str) -> str:
    output = git_bytes(
        observer,
        repo,
        "log",
        "--diff-filter=A",
        "--format=%H",
        "--",
        relative_path,
    ).decode("ascii", errors="strict").splitlines()
    if not output:
        raise TelemetryError(f"no Git introduction found for {relative_path}")
    return output[-1]


def audit_binding(repo: Path, observer: ObserverProcesses) -> dict[str, Any]:
    baseline_path = repo / "experiments/lm_core/reconciliation/control_plane_cost_baseline.json"
    report_path = (
        repo
        / "experiments/lm_core/reconciliation/CONTROL_PLANE_INVARIANT_COST_AUDIT_2026-08-13.md"
    )
    baseline = json.loads(baseline_path.read_text(encoding="utf-8"))
    measurement = baseline["measurement"]
    registry_path = repo / "program/living_mind/work_registry.json"
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    work_row = next(
        row for row in registry["work_items"] if row.get("id") == "LMWORK-0052"
    )
    event_rows: dict[str, tuple[str, dict[str, Any]]] = {}
    for event_path in sorted((repo / "program/events").glob("*.json")):
        event = json.loads(event_path.read_text(encoding="utf-8"))
        payload = event.get("payload", {})
        if payload.get("work_id") == "LMWORK-0052":
            event_rows[event["id"]] = (str(event_path.relative_to(repo)), event)
    adjudication_id = "20260814T013940Z-LM-CORE-RIG-decision-905bb5df88d8"
    adjudication_path, adjudication = event_rows[adjudication_id]
    adjudication_payload = adjudication["payload"]
    review_id = adjudication_payload["review_event_id"]
    review_path, review = event_rows[review_id]
    review_payload = review["payload"]
    submission_id = review_payload["submission_event_id"]
    submission_path, submission = event_rows[submission_id]
    submission_payload = submission["payload"]
    expected_introductions = {
        submission_id: "7f9a04070821a9c5efc0485ea67b740112e49fbb",
        review_id: "e78ed4acbb5564278932ff97167a97328b1d3a8b",
        adjudication_id: "9d339e07afb9cda36636bff0b04de9f80000e402",
    }
    introductions = {
        submission_id: _introduced_at(observer, repo, submission_path),
        review_id: _introduced_at(observer, repo, review_path),
        adjudication_id: _introduced_at(observer, repo, adjudication_path),
    }
    causal_checks = {
        "work_complete": work_row.get("queue_state") == "complete",
        "submission_exact": submission_id
        == "20260814T012514Z-LM-CORE-RIG-decision-f297e2844084",
        "submission_creditless": submission_payload.get("credit") is False,
        "submission_role": submission_payload.get("role") == "integrator",
        "review_exact": review_id
        == "20260814T013455Z-LM-CORE-RIG-referee-0753d3406e7e",
        "review_pass": review_payload.get("verdict") == "PASS",
        "review_creditless": review_payload.get("credit") is False,
        "review_role": review_payload.get("role") == "referee",
        "review_binds_submission": review_payload.get("submission_event_id")
        == submission_id,
        "review_submission_content": review_payload.get(
            "submission_event_content_sha256"
        )
        == submission.get("content_sha256"),
        "review_submission_authority": review_payload.get(
            "submission_authority_commit"
        )
        == submission_payload.get("authority_commit"),
        "adjudication_pass": adjudication_payload.get("verdict") == "PASS",
        "adjudication_creditless": adjudication_payload.get("credit") is False,
        "adjudication_role": adjudication_payload.get("role") == "adjudicator",
        "adjudication_complete": adjudication_payload.get("queue_state") == "complete",
        "adjudication_no_activated_dependents": adjudication_payload.get(
            "activated_dependents"
        )
        == [],
        "adjudication_binds_review": adjudication_payload.get("review_event_id")
        == review_id,
        "adjudication_review_content": adjudication_payload.get(
            "review_event_content_sha256"
        )
        == review.get("content_sha256"),
        "adjudication_candidate_commit": adjudication_payload.get(
            "reviewed_commit"
        )
        == review_payload.get("reviewed_commit"),
        "adjudication_candidate_tree": adjudication_payload.get("reviewed_tree")
        == review_payload.get("reviewed_tree"),
        "actors_distinct": len(
            {submission.get("actor"), review.get("actor"), adjudication.get("actor")}
        )
        == 3,
        "exact_introductions": introductions == expected_introductions,
    }
    failed_causal_checks = sorted(
        name for name, passed in causal_checks.items() if not passed
    )
    if failed_causal_checks:
        raise TelemetryError(
            "LMWORK-0052 causal authority mismatch: "
            + ", ".join(failed_causal_checks)
        )
    work_row_encoded = json.dumps(
        work_row, sort_keys=True, separators=(",", ":"), ensure_ascii=True
    ).encode("utf-8")
    return {
        "work_item_id": baseline.get("work_item_id"),
        "cost_baseline": {
            "path": str(baseline_path.relative_to(repo)),
            "bytes": baseline_path.stat().st_size,
            "sha256": sha256_file(baseline_path),
            "status": baseline.get("status"),
        },
        "human_report": {
            "path": str(report_path.relative_to(repo)),
            "bytes": report_path.stat().st_size,
            "sha256": sha256_file(report_path),
        },
        "measurement_authority": baseline["authority"],
        "bound_environment": baseline["environment"],
        "invariant_coverage": baseline["invariant_coverage"],
        "completed_authority": {
            "registry": {
                "path": str(registry_path.relative_to(repo)),
                "bytes": registry_path.stat().st_size,
                "sha256": sha256_file(registry_path),
                "work_queue_state": work_row.get("queue_state"),
                "work_row_canonical_sha256": hashlib.sha256(work_row_encoded).hexdigest(),
            },
            "candidate": {
                "commit": review_payload["reviewed_commit"],
                "tree": review_payload["reviewed_tree"],
                "submission_authority_commit": review_payload[
                    "submission_authority_commit"
                ],
            },
            "submission": {
                "event_path": submission_path,
                "event_id": submission_id,
                "content_sha256": submission["content_sha256"],
                "event_file_sha256": sha256_file(repo / submission_path),
                "introduction_commit": introductions[submission_id],
                "credit": submission_payload["credit"],
                "role": submission_payload["role"],
            },
            "pass_review": {
                "event_path": review_path,
                "event_id": review["id"],
                "content_sha256": review["content_sha256"],
                "event_file_sha256": sha256_file(repo / review_path),
                "introduction_commit": introductions[review_id],
                "verdict": review_payload["verdict"],
                "review_kind": review_payload["review_kind"],
            },
            "adjudication": {
                "event_path": adjudication_path,
                "event_id": adjudication["id"],
                "content_sha256": adjudication["content_sha256"],
                "event_file_sha256": sha256_file(repo / adjudication_path),
                "introduction_commit": introductions[adjudication_id],
                "verdict": adjudication_payload["verdict"],
                "queue_state": adjudication_payload["queue_state"],
            },
            "causal_checks": causal_checks,
        },
        "prior_green_convergence_receipt": baseline["prior_cost_context"][
            "convergence_receipt"
        ],
        "prior_non_green_instrumented_receipt": {
            "binding": measurement["binding"],
            "exact_summary": measurement["exact_summary"],
            "interpretation": measurement["interpretation"],
            "stale_formal_map_test_failures": measurement[
                "stale_formal_map_test_failures"
            ],
        },
    }


def sanitize_label(value: str) -> str:
    collapsed = "".join(character if 32 <= ord(character) < 127 else "?" for character in value)
    return collapsed.replace("\x1e", "?").replace("\x1f", "?")[:512]


def validate_public_label(value: str) -> str:
    if (
        value not in ALLOWED_GATE_LABELS
        or not SAFE_LABEL_PATTERN.fullmatch(value)
    ):
        raise TelemetryError("gate label is not safe diagnostic text")
    return value


SAFE_ROOT_TEMPLATES: dict[str, tuple[str, ...]] = {
    "lean-build": ("lake", "--no-cache", "build"),
    "genviews-axiom": ("lake", "env", "lean", "--run", "Tools/GenViews.lean"),
    "program-strict": ("./foundationctl", "check", "--strict"),
    "program-views": ("./foundationctl", "render", "--check"),
    "research-hypotheses": (
        "./researchctl", "hypotheses", "--check", "--json",
    ),
    "research-backlog": ("./researchctl", "backlog", "check", "--json"),
    "living-mind-status": ("<python>", "experiments/lm_core/render_status.py", "--check"),
    "foundation-tests": (
        "<python>", "-m", "unittest", "discover", "-s", "tests", "-p",
        "test_foundationctl*.py",
    ),
    "living-mind-tests": (
        "<python>", "ci/run_living_mind_unittest.py", "discover", "-s",
        "experiments/lm_core/tests", "-p", "test_*.py",
    ),
    "n2-regressions": ("<python>", "certs/n2_strict_minima/test_checker.py"),
    "generated-diff": (
        "git", "diff", "--exit-code", "generated/registry.yaml",
        "generated/program_status.md", "generated/program_graph.json",
        "generated/living_mind_status.md", "generated/living_mind_inventory.json",
        "experiments/lm_core/STATUS.md",
    ),
    "cert-r0-value": ("<python>", "certs/R0_value/r0_cert.py"),
    "cert-clr-repulsion": ("<python>", "certs/clr_repulsion/repel_cert.py"),
    "cert-alpha-readout": ("<python>", "certs/alpha_readout/alpha_cert.py"),
    "cert-noise-band": ("<python>", "certs/noise_band/noise_band_cert.py"),
    "cert-bessel-ratios": ("<python>", "certs/bessel_ratios/bessel_ratios_cert.py"),
    "cert-lt03-decalibration": ("<python>", "certs/lt03_decalibration/decalibration_cert.py"),
    "cert-annealed-extinction": ("<python>", "certs/annealed_extinction/annealed_extinction_cert.py"),
    "cert-binding-verdict": ("<python>", "certs/binding_verdict/verdict_record_cert.py"),
    "cert-edge-memory-instrument": ("<python>", "certs/edge_memory_instrument/instrument_cert.py"),
    "cert-edge-verdicts": ("<python>", "certs/edge_verdicts/verdict_record_cert.py"),
}
SAFE_FOCUSED_ROOTS = {
    "foundation-tests": (
        "<python>", "-m", "unittest",
        "tests.test_foundationctl.ProgramValidationTests.test_write_scope_collision_is_prefix_aware",
    ),
    "living-mind-tests": (
        "<python>", "-m", "unittest",
        "experiments.lm_core.tests.test_control_plane_measurement.ControlPlaneMeasurementTests.test_write_all_retries_eintr_and_partial_writes",
    ),
}
SAFE_SILENT_FOCUSED_ROOTS = {
    "foundation-tests": (
        "<python>", "<test-runner>", "focused-silent", "foundation",
        "tests.test_foundationctl.ProgramValidationTests.test_write_scope_collision_is_prefix_aware",
    ),
    "living-mind-tests": (
        "<python>", "<test-runner>", "focused-silent", "living-mind",
        "experiments.lm_core.tests.test_control_plane_measurement.ControlPlaneMeasurementTests.test_write_all_retries_eintr_and_partial_writes",
    ),
}


def safe_root_argv_binding(
    label: str, argv: list[str], repo: Path, output_dir: Path
) -> dict[str, Any]:
    """Bind only frozen gate commands whose every dynamic token is validated."""

    template = SAFE_ROOT_TEMPLATES.get(label)
    if template is None:
        return {
            "mode": "focused_fixture_unbound",
            "exact": False,
            "argc": len(argv),
            "raw_values_persisted": False,
            "value_digests_persisted": False,
        }
    focused_template = SAFE_FOCUSED_ROOTS.get(label)
    silent_focused_template = SAFE_SILENT_FOCUSED_ROOTS.get(label)
    if (
        silent_focused_template is not None
        and len(argv) == len(silent_focused_template)
    ):
        template = silent_focused_template
    elif focused_template is not None and len(argv) == len(focused_template):
        template = focused_template
    if len(argv) != len(template):
        raise TelemetryError(f"root argv does not match frozen gate {label}")
    test_runner = (
        repo
        / "experiments/lm_core/reconciliation/control_plane_measurement/measure_foundation_tests.py"
    ).resolve()
    for index, (actual, expected) in enumerate(zip(argv, template)):
        matched = actual == expected
        if expected == "<python>":
            matched = Path(actual).resolve() == Path(sys.executable).resolve()
        elif expected == "<test-runner>":
            matched = Path(actual).resolve() == test_runner
        elif expected == "<repo>":
            matched = Path(actual).resolve() == repo
        elif expected in {"<foundation-report>", "<living-mind-report>"}:
            expected_name = (
                "foundation-tests.json"
                if expected == "<foundation-report>"
                else "living-mind-tests.json"
            )
            actual_path = Path(actual).resolve()
            matched = actual_path.parent == output_dir and actual_path.name == expected_name
        if not matched:
            raise TelemetryError(
                f"root argv token {index} does not match frozen gate {label}"
            )
    digest = hashlib.sha256()
    for value in argv:
        encoded = os.fsencode(value)
        digest.update(len(encoded).to_bytes(8, "big"))
        digest.update(encoded)
    return {
        "mode": "frozen_safe_gate_template",
        "template_id": label,
        "exact": True,
        "argc": len(argv),
        "length_delimited_argv_sha256": digest.hexdigest(),
        "raw_values_persisted": False,
        "per_value_digests_persisted": False,
        "credential_policy": "commitment emitted only after exact frozen-template match",
    }


def current_item(
    descriptor: int, expected: os.stat_result, fallback: str
) -> str:
    try:
        if fcntl is not None:
            fcntl.flock(descriptor, fcntl.LOCK_SH | fcntl.LOCK_NB)
        metadata = os.fstat(descriptor)
        if (
            not stat.S_ISREG(metadata.st_mode)
            or (metadata.st_dev, metadata.st_ino)
            != (expected.st_dev, expected.st_ino)
            or metadata.st_size > 512
        ):
            return fallback
        os.lseek(descriptor, 0, os.SEEK_SET)
        raw = os.read(descriptor, 513)
        if len(raw) > 512:
            return fallback
        value = raw.decode("utf-8", errors="strict").strip()
    except (OSError, UnicodeError, BlockingIOError):
        return fallback
    finally:
        try:
            if fcntl is not None:
                fcntl.flock(descriptor, fcntl.LOCK_UN)
        except OSError:
            pass
    if not value.startswith("test_"):
        return fallback
    if not re.fullmatch(r"[A-Za-z0-9_.]+", value):
        return fallback
    return value


def signal_processes(pids: Iterable[int], signum: int) -> bool:
    sent = False
    for pid in sorted(set(pids), reverse=True):
        try:
            os.kill(pid, signum)
            sent = True
        except ProcessLookupError:
            pass
    return sent


def parse_args(argv: list[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--label", required=True)
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--repo", type=Path, default=Path.cwd())
    parser.add_argument("--sequence", type=int, default=0)
    parser.add_argument(
        "--heartbeat-seconds",
        type=float,
        default=float(
            os.environ.get(
                "FOUNDATION_TELEMETRY_HEARTBEAT_SECONDS",
                str(DEFAULT_HEARTBEAT_SECONDS),
            )
        ),
    )
    parser.add_argument(
        "--rss-interval-ms",
        type=int,
        default=int(
            os.environ.get(
                "FOUNDATION_TELEMETRY_RSS_INTERVAL_MS",
                str(DEFAULT_RSS_INTERVAL_MS),
            )
        ),
    )
    parser.add_argument("--timeout-seconds", type=float)
    parser.add_argument("--require-clean-repository", action="store_true")
    parser.add_argument("--track", action="append", default=[])
    parser.add_argument("command", nargs=argparse.REMAINDER)
    args = parser.parse_args(argv)
    if args.command and args.command[0] == "--":
        args.command = args.command[1:]
    if not args.command:
        parser.error("a command is required after --")
    if not 0.05 <= args.heartbeat_seconds <= MAX_HEARTBEAT_SECONDS:
        parser.error("--heartbeat-seconds must be between 0.05 and 30")
    if not 20 <= args.rss_interval_ms <= 5000:
        parser.error("--rss-interval-ms must be between 20 and 5000")
    if args.timeout_seconds is not None and args.timeout_seconds <= 0:
        parser.error("--timeout-seconds must be positive")
    if args.sequence < 0:
        parser.error("--sequence must be nonnegative")
    return args


def _read_bounded_bytes_at(
    directory_descriptor: int,
    filename: str,
    maximum_bytes: int,
    expected_identity: tuple[int, int, int, int] | None = None,
) -> bytes:
    descriptor = os.open(
        filename,
        os.O_RDONLY
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0),
        dir_fd=directory_descriptor,
    )
    try:
        before = os.fstat(descriptor)
        identity = (
            before.st_dev, before.st_ino, before.st_size,
            stat.S_IMODE(before.st_mode),
        )
        if (
            not stat.S_ISREG(before.st_mode)
            or before.st_size > maximum_bytes
            or (expected_identity is not None and identity != expected_identity)
        ):
            raise TelemetryError("event transcript is not a bounded regular file")
        chunks: list[bytes] = []
        remaining = before.st_size
        while remaining:
            block = os.read(descriptor, min(1024 * 1024, remaining))
            if not block:
                raise TelemetryError("event transcript ended early")
            chunks.append(block)
            remaining -= len(block)
        after = os.fstat(descriptor)
        if (
            (after.st_dev, after.st_ino, after.st_size, stat.S_IMODE(after.st_mode))
            != identity
        ):
            raise TelemetryError("event transcript changed while it was read")
        return b"".join(chunks)
    finally:
        os.close(descriptor)


def _read_bounded_json_at(
    directory_descriptor: int,
    filename: str,
    expected_identity: tuple[int, int, int, int],
    maximum_bytes: int = 64 * 1024 * 1024,
) -> tuple[dict[str, Any], bytes]:
    payload = _read_bounded_bytes_at(
        directory_descriptor, filename, maximum_bytes, expected_identity
    )
    value = json.loads(payload)
    if not isinstance(value, dict):
        raise TelemetryError("verification artifact is not a JSON object")
    return value, payload


def _validate_run_file_census(
    directory_descriptor: int, gate_count: int
) -> dict[str, tuple[int, int, int, int]]:
    receipt_pattern = re.compile(
        r"gate-[0-9]{3}-[a-z0-9-]+-[0-9]+-[0-9]+\.json\Z"
    )
    event_pattern = re.compile(
        r"gate-[0-9]{3}-[a-z0-9-]+-[0-9]+-[0-9]+\.events\.ndjson\Z"
    )
    names = os.listdir(directory_descriptor)
    expected_count = gate_count * 2 + 2
    if len(names) != expected_count or len(set(names)) != len(names):
        raise TelemetryError("telemetry run file census has an extra or missing entry")
    receipt_count = 0
    event_count = 0
    report_names = {"foundation-tests.json", "living-mind-tests.json"}
    identities: dict[str, tuple[int, int, int, int]] = {}
    for name in names:
        metadata = os.stat(
            name, dir_fd=directory_descriptor, follow_symlinks=False
        )
        if (
            not stat.S_ISREG(metadata.st_mode)
            or stat.S_IMODE(metadata.st_mode) != 0o600
        ):
            raise TelemetryError("telemetry run entries must be regular mode-0600 files")
        identities[name] = (
            metadata.st_dev, metadata.st_ino, metadata.st_size,
            stat.S_IMODE(metadata.st_mode),
        )
        if receipt_pattern.fullmatch(name):
            receipt_count += 1
        elif event_pattern.fullmatch(name):
            event_count += 1
        elif name not in report_names:
            raise TelemetryError("telemetry run file census contains an unknown name")
    if receipt_count != gate_count or event_count != gate_count:
        raise TelemetryError("telemetry receipt/event filename census mismatch")
    return identities


def _vault_content_snapshot(
    directory_descriptor: int,
    identities: Mapping[str, tuple[int, int, int, int]],
) -> dict[str, Any]:
    rows: dict[str, dict[str, Any]] = {}
    manifest = bytearray()
    total_bytes = 0
    for name in sorted(identities):
        payload = _read_bounded_bytes_at(
            directory_descriptor,
            name,
            256 * 1024 * 1024,
            identities[name],
        )
        digest = hashlib.sha256(payload).hexdigest()
        total_bytes += len(payload)
        rows[name] = {"bytes": len(payload), "sha256": digest}
        manifest.extend(f"{digest}  ./{name}\n".encode("utf-8"))
    return {
        "file_count": len(rows),
        "total_bytes": total_bytes,
        "canonical_manifest_sha256": hashlib.sha256(manifest).hexdigest(),
        "files": rows,
    }


def _directory_path_still_bound(
    path: Path, original: os.stat_result
) -> bool:
    try:
        current = path.lstat()
    except FileNotFoundError:
        return False
    return (
        stat.S_ISDIR(current.st_mode)
        and stat.S_IMODE(current.st_mode) == 0o700
        and (current.st_dev, current.st_ino) == (original.st_dev, original.st_ino)
    )


def _exclusive_json_at(
    directory_descriptor: int, filename: str, payload: Mapping[str, Any]
) -> None:
    encoded = (json.dumps(dict(payload), indent=2, sort_keys=True) + "\n").encode(
        "utf-8"
    )
    descriptor = os.open(
        filename,
        os.O_WRONLY | os.O_CREAT | os.O_EXCL | getattr(os, "O_NOFOLLOW", 0),
        0o600,
        dir_fd=directory_descriptor,
    )
    try:
        os.fchmod(descriptor, 0o600)
        created = os.fstat(descriptor)
        if (
            not stat.S_ISREG(created.st_mode)
            or stat.S_IMODE(created.st_mode) != 0o600
        ):
            raise TelemetryError("summary settlement file is not mode-0600 regular")
        write_all(descriptor, encoded)
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _identity_digest(value: str) -> dict[str, Any]:
    encoded = os.fsencode(value)
    return {
        "bytes": len(encoded),
        "sha256": hashlib.sha256(encoded).hexdigest(),
        "raw_value_persisted": False,
    }


def _verify_event_identity(
    events: list[dict[str, Any]], run_id: str, label: str
) -> None:
    expected_run_binding = _identity_digest(run_id)
    expected_label_binding = _identity_digest(label)
    for event in events:
        if event.get("schema_version") != SCHEMA_VERSION or not isinstance(
            event.get("kind"), str
        ):
            raise TelemetryError("event transcript row has an invalid schema or kind")
        has_raw_identity = "run_id" in event or "gate_label" in event
        has_hashed_identity = (
            "run_id_binding" in event or "gate_label_binding" in event
        )
        if has_raw_identity == has_hashed_identity:
            raise TelemetryError("event row has absent or mixed run/gate identity")
        if has_raw_identity:
            if event.get("run_id") != run_id or event.get("gate_label") != label:
                raise TelemetryError("event row has a cross-run or cross-gate identity")
        elif (
            event.get("run_id_binding") != expected_run_binding
            or event.get("gate_label_binding") != expected_label_binding
        ):
            raise TelemetryError("event row has a cross-run or cross-gate digest")


def _verify_observer_process_accounting(
    events: list[dict[str, Any]], accounting: Mapping[str, Any]
) -> None:
    counts: Counter[str] = Counter()
    for event in events:
        if event.get("kind") == "observer_process":
            if event.get("role") != "telemetry_wrapper":
                raise TelemetryError("observer process role is unknown")
            counts["telemetry_wrapper"] += 1
        elif event.get("kind") == "observer_process_spawn":
            executable = event.get("executable")
            if executable not in {"git", "ps"}:
                raise TelemetryError("observer subprocess class is unknown")
            counts[executable] += 1
    expected_counts = dict(sorted(counts.items(), key=lambda item: (-item[1], item[0])))
    observer = accounting.get("observer_processes")
    if (
        not isinstance(observer, dict)
        or expected_counts.get("telemetry_wrapper") != 1
        or observer.get("counts") != expected_counts
        or type(observer.get("total")) is not int
        or observer.get("total") != sum(expected_counts.values())
        or observer.get("excluded_from_measured_process_counts") is not True
        or set(observer) != {
            "counts", "total", "excluded_from_measured_process_counts"
        }
    ):
        raise TelemetryError("observer/measured process separation drifted")


def _verify_bound_event_transcript(
    directory_descriptor: int,
    receipt_name: str,
    receipt: Mapping[str, Any],
    identities: Mapping[str, tuple[int, int, int, int]],
) -> tuple[str, bytes, list[dict[str, Any]], dict[str, Any]]:
    gate = receipt.get("gate", {})
    label = gate.get("label")
    sequence = gate.get("sequence")
    run_id = receipt.get("run_id")
    if (
        not isinstance(label, str)
        or type(sequence) is not int
        or not isinstance(run_id, str)
    ):
        raise TelemetryError("receipt gate/run identity is malformed")
    match = re.fullmatch(
        rf"([0-9]+)-([0-9]+)-{sequence:03d}-{re.escape(label)}", run_id
    )
    if match is None:
        raise TelemetryError("receipt run identity does not bind its gate")
    expected_stem = (
        f"gate-{sequence:03d}-{label}-{match.group(1)}-{match.group(2)}"
    )
    if receipt_name != f"{expected_stem}.json":
        raise TelemetryError("receipt filename does not bind its gate/run identity")
    event_name = f"{expected_stem}.events.ndjson"
    if event_name not in identities:
        raise TelemetryError("receipt has no exactly named event transcript")
    payload = _read_bounded_bytes_at(
        directory_descriptor,
        event_name,
        256 * 1024 * 1024,
        identities[event_name],
    )
    transcript = receipt.get("instrumentation", {}).get(
        "spawn_event_transcript", {}
    )
    if (
        not isinstance(transcript, dict)
        or type(transcript.get("bytes")) is not int
        or transcript.get("bytes") != len(payload)
        or transcript.get("sha256") != hashlib.sha256(payload).hexdigest()
        or transcript.get("read_error") is not False
        or transcript.get("parse_errors") != []
        or transcript.get("path_identity_preserved") is not True
        or transcript.get("descriptor_identity_preserved") is not True
    ):
        raise TelemetryError("event transcript bytes, digest, or identity drifted")
    events, parse_errors = parse_events_bytes(payload)
    if (
        parse_errors
        or type(transcript.get("event_count")) is not int
        or transcript.get("event_count") != len(events)
    ):
        raise TelemetryError("event transcript parse/count binding drifted")
    _verify_event_identity(events, run_id, label)
    return event_name, payload, events, summarize_events(events)


def _positive_reason_histograms(
    accounting: Mapping[str, Any]
) -> tuple[dict[str, int], dict[str, dict[str, int]]]:
    reason_counts = accounting.get("instrumentation_blind_spot_reason_counts")
    binding_counts = accounting.get(
        "instrumentation_blind_spot_test_binding_counts"
    )
    if (
        not isinstance(reason_counts, dict)
        or not reason_counts
        or not isinstance(binding_counts, dict)
        or not binding_counts
    ):
        raise TelemetryError("process-accounting reason histograms are malformed")
    if set(binding_counts) != set(reason_counts):
        raise TelemetryError("process-accounting reason/binding keys differ")
    normalized_reasons: dict[str, int] = {}
    normalized_bindings: dict[str, dict[str, int]] = {}
    for reason, count in reason_counts.items():
        if not isinstance(reason, str) or type(count) is not int or count <= 0:
            raise TelemetryError("process-accounting reason count is not positive integral")
        bindings = binding_counts.get(reason)
        if not isinstance(bindings, dict) or not bindings:
            raise TelemetryError("process-accounting test-binding histogram is empty")
        normalized: dict[str, int] = {}
        for digest, binding_count in bindings.items():
            if (
                not isinstance(digest, str)
                or type(binding_count) is not int
                or binding_count <= 0
                or (
                    digest != "__unattributed__"
                    and re.fullmatch(r"[0-9a-f]{64}", digest) is None
                )
            ):
                raise TelemetryError("process-accounting binding count is malformed")
            normalized[digest] = binding_count
        if sum(normalized.values()) != count:
            raise TelemetryError("process-accounting reason/binding totals differ")
        normalized_reasons[reason] = count
        normalized_bindings[reason] = normalized
    blind_spot_count = accounting.get("instrumentation_blind_spot_count")
    if (
        type(blind_spot_count) is not int
        or blind_spot_count != sum(normalized_reasons.values())
    ):
        raise TelemetryError("process-accounting aggregate reason total differs")
    return normalized_reasons, normalized_bindings


def _event_blind_spot_reasons(event: Mapping[str, Any]) -> list[str]:
    reasons: list[str] = []
    if event.get("kind") == "instrumentation_blind_spot" and isinstance(
        event.get("reason"), str
    ):
        reasons.append(event["reason"])
    if (
        event.get("kind") in {"subprocess_spawn", "subprocess_spawn_error"}
        and (event.get("is_python") or event.get("is_foundationctl"))
        and not event.get("instrumentation_propagated", False)
        and isinstance(event.get("instrumentation_blind_spot"), str)
    ):
        reasons.append(event["instrumentation_blind_spot"])
    observations = event.get("observation_blind_spots")
    if isinstance(observations, list):
        reasons.extend(value for value in observations if isinstance(value, str))
    return reasons


def _verify_native_root_pair(
    events: list[dict[str, Any]],
    reason_counts: Mapping[str, int],
    binding_counts: Mapping[str, Mapping[str, int]],
) -> int:
    native_rows = [
        event
        for event in events
        if NATIVE_ROOT_BLIND_SPOT in _event_blind_spot_reasons(event)
    ]
    intents = [
        event for event in native_rows
        if event.get("kind") == "measured_root_spawn_intent"
    ]
    spawns = [
        event for event in native_rows
        if event.get("kind") == "measured_root_spawn"
    ]
    if (
        len(native_rows) != 2
        or len(intents) != 1
        or len(spawns) != 1
        or reason_counts.get(NATIVE_ROOT_BLIND_SPOT) != 2
        or binding_counts.get(NATIVE_ROOT_BLIND_SPOT)
        != {"__unattributed__": 2}
        or intents[0].get("child_pid") is not None
        or type(spawns[0].get("child_pid")) is not int
        or events.index(intents[0]) >= events.index(spawns[0])
        or type(intents[0].get("time_ns")) is not int
        or type(spawns[0].get("time_ns")) is not int
        or intents[0]["time_ns"] >= spawns[0]["time_ns"]
        or type(intents[0].get("monotonic_ns")) is not int
        or type(spawns[0].get("monotonic_ns")) is not int
        or intents[0]["monotonic_ns"] >= spawns[0]["monotonic_ns"]
    ):
        raise TelemetryError("native-root disclosure is not one exact intent/spawn pair")
    volatile = {"kind", "time_ns", "monotonic_ns", "child_pid"}
    intent_payload = {
        key: value for key, value in intents[0].items() if key not in volatile
    }
    spawn_payload = {
        key: value for key, value in spawns[0].items() if key not in volatile
    }
    if intent_payload != spawn_payload:
        raise TelemetryError("native-root intent/spawn causal payloads differ")
    return 1


def _verify_test_report(
    *,
    suite: str,
    report: Mapping[str, Any],
    events: list[dict[str, Any]],
    repo: Path,
    test_measurement_module: Any,
) -> dict[str, str]:
    ids_in_order = report.get("manifest", {}).get("ids_in_order")
    timing_rows = report.get("tests")
    if (
        not isinstance(ids_in_order, list)
        or not ids_in_order
        or not all(isinstance(value, str) for value in ids_in_order)
        or len(set(ids_in_order)) != len(ids_in_order)
        or not isinstance(timing_rows, list)
        or [row.get("test_id") for row in timing_rows if isinstance(row, dict)]
        != ids_in_order
        or report.get("manifest", {}).get("ids_sha256")
        != hashlib.sha256("\n".join(ids_in_order).encode("utf-8")).hexdigest()
    ):
        raise TelemetryError("per-test report manifest/order/digest is malformed")
    roots = [
        event.get("child_pid")
        for event in events
        if event.get("kind") == "measured_root_spawn"
    ]
    if len(roots) != 1 or type(roots[0]) is not int:
        raise TelemetryError("test gate has no unique measured root")
    expected_foundation_ids: list[str] | None = None
    foundation_baseline: dict[str, Any] | None = None
    if suite == "foundation":
        expected_foundation_ids, foundation_baseline = (
            test_measurement_module.baseline_manifest(repo)
        )
    rebuilt = test_measurement_module.build_attached_test_report(
        events=events,
        suite_name=suite,
        root_pid=roots[0],
        full_manifest=True,
        expected_foundation_ids=expected_foundation_ids,
        foundation_baseline=foundation_baseline,
        transcript_parse_error_count=0,
    )
    stable_fields = (
        "schema_version", "artifact_kind", "authority", "suite", "selection",
        "manifest", "result", "timing", "tests", "instrumentation",
        "raw_child_output_persisted", "raw_environment_values_persisted",
    )
    if any(report.get(field) != rebuilt.get(field) for field in stable_fields):
        raise TelemetryError("per-test report differs from its event transcript")
    statuses = Counter(row.get("status") for row in timing_rows)
    result = report.get("result", {})
    if (
        set(statuses) - {"success", "skipped", "expected_failure"}
        or result.get("failures") != statuses.get("failure", 0)
        or result.get("errors") != statuses.get("error", 0)
        or result.get("skipped") != statuses.get("skipped", 0)
        or result.get("expected_failures") != statuses.get("expected_failure", 0)
        or result.get("unexpected_successes")
        != statuses.get("unexpected_success", 0)
    ):
        raise TelemetryError("per-test outcomes contradict the green suite summary")
    return {
        hashlib.sha256(os.fsencode(test_id)).hexdigest(): test_id
        for test_id in ids_in_order
    }


def _reconcile_test_bindings(
    *,
    report: Mapping[str, Any],
    events: list[dict[str, Any]],
    reason_counts: Mapping[str, int],
    binding_counts: Mapping[str, Mapping[str, int]],
    discovered_by_digest: Mapping[str, str],
) -> dict[str, Any]:
    for event in events:
        if "run_id_binding" not in event:
            continue
        binding = event.get("test_id_binding")
        if not isinstance(binding, dict):
            raise TelemetryError("test event has no exact test identity binding")
        digest = binding.get("sha256")
        if digest == UNATTRIBUTED_TEST_ID_SHA256:
            expected_binding = _identity_digest(UNATTRIBUTED_TEST_ID)
        elif isinstance(digest, str) and digest in discovered_by_digest:
            expected_binding = _identity_digest(discovered_by_digest[digest])
        else:
            raise TelemetryError("test event contains an undiscovered test digest")
        if binding != expected_binding:
            raise TelemetryError("test event identity binding is malformed")
        if event.get("kind") == "test_finished":
            safe_test_id = event.get("safe_test_id")
            if (
                not isinstance(safe_test_id, str)
                or safe_test_id not in discovered_by_digest.values()
                or binding != _identity_digest(safe_test_id)
            ):
                raise TelemetryError("test-finished identity was transplanted")
    expected: dict[str, Counter[str]] = defaultdict(Counter)
    attributed_test_ids: set[str] = set()
    for row in report.get("tests", []):
        test_id = row["test_id"]
        digest = hashlib.sha256(os.fsencode(test_id)).hexdigest()
        reasons = row.get("observed_operations", {}).get(
            "accounting_blind_spot_reason_counts", {}
        )
        if not isinstance(reasons, dict):
            raise TelemetryError("per-test reason histogram is malformed")
        for reason, count in reasons.items():
            if not isinstance(reason, str) or type(count) is not int or count <= 0:
                raise TelemetryError("per-test reason count is not positive integral")
            expected[reason][digest] += count
            attributed_test_ids.add(test_id)
    reserved_count = 0
    for reason in set(expected) | set(binding_counts):
        actual = dict(binding_counts.get(reason, {}))
        unknown = set(actual) - set(discovered_by_digest)
        if unknown - {UNATTRIBUTED_TEST_ID_SHA256}:
            raise TelemetryError("test gate contains an undiscovered test digest")
        if "__unattributed__" in actual:
            raise TelemetryError("test gate contains a literal unattributed binding")
        reserved = actual.pop(UNATTRIBUTED_TEST_ID_SHA256, 0)
        if reserved:
            if reason != "opaque_cwd_not_inspected":
                raise TelemetryError("reserved suite binding has an unauthorized reason")
            reserved_count += reserved
        if actual != dict(expected.get(reason, {})):
            raise TelemetryError("event/report test-binding histograms differ")
    transcript_reserved_count = 0
    for event in events:
        binding = event.get("test_id_binding", {})
        if not isinstance(binding, dict) or binding.get("sha256") != UNATTRIBUTED_TEST_ID_SHA256:
            continue
        for reason in _event_blind_spot_reasons(event):
            if reason == "opaque_cwd_not_inspected":
                if event.get("kind") != "subprocess_spawn":
                    raise TelemetryError("reserved suite reason is not setup/teardown work")
                transcript_reserved_count += 1
            else:
                raise TelemetryError("reserved suite binding carries another reason")
    if transcript_reserved_count != reserved_count:
        raise TelemetryError("reserved suite binding is not transcript-derived")
    if sum(reason_counts.values()) != sum(
        sum(values.values()) for values in binding_counts.values()
    ):
        raise TelemetryError("test gate reason/binding totals differ")
    return {
        "discovered_test_count": len(discovered_by_digest),
        "attributed_test_count": len(attributed_test_ids),
        "reserved_unattributed_opaque_cwd_count": reserved_count,
        "event_report_histograms_equal": True,
    }


def validate_explicit_lower_bound(
    *,
    receipt: Mapping[str, Any],
    events: list[dict[str, Any]],
    recomputed_accounting: Mapping[str, Any],
    report: Mapping[str, Any] | None,
    repo: Path,
    test_measurement_module: Any,
) -> dict[str, Any]:
    label = receipt.get("gate", {}).get("label")
    accounting = receipt.get("process_accounting", {})
    if not isinstance(label, str) or not isinstance(accounting, dict):
        raise TelemetryError("gate process accounting is malformed")
    for key, value in recomputed_accounting.items():
        if accounting.get(key) != value:
            raise TelemetryError(f"event/receipt accounting differs at {key}")
    if accounting.get("coverage_note") != PROCESS_ACCOUNTING_COVERAGE_NOTE:
        raise TelemetryError("process-accounting coverage note drifted")
    _verify_observer_process_accounting(events, accounting)
    if accounting.get("missing_python_attach_pids") != []:
        raise TelemetryError("gate has a missing expected Python attach")
    complete = accounting.get("complete")
    if type(complete) is not bool:
        raise TelemetryError("gate accounting completeness flag is malformed")
    expected_semantics = (
        "exact_for_observed_process_tree"
        if complete
        else "lower_bounds_with_explicit_unknowns"
    )
    if accounting.get("classified_counts_semantics") != expected_semantics:
        raise TelemetryError("gate process-accounting semantics drifted")
    if complete:
        if (
            accounting.get("instrumentation_blind_spot_count") != 0
            or accounting.get("instrumentation_blind_spot_reason_counts") != {}
            or accounting.get("instrumentation_blind_spot_test_binding_counts") != {}
        ):
            raise TelemetryError("complete gate contains an explicit unknown")
        return {
            "label": label,
            "classification": "exact",
            "global_accounting_complete": True,
            "reason_counts": {},
        }
    reason_counts, binding_counts = _positive_reason_histograms(accounting)
    vocabulary = EXPLICIT_LOWER_BOUND_REASON_VOCABULARY.get(label)
    if not vocabulary or not set(reason_counts).issubset(vocabulary):
        raise TelemetryError("gate process accounting has a cross-gate reason")
    canonical_reason_counts = dict(reason_counts)
    native_pair_count = 0
    if NATIVE_ROOT_BLIND_SPOT in reason_counts:
        native_pair_count = _verify_native_root_pair(
            events, reason_counts, binding_counts
        )
        canonical_reason_counts[NATIVE_ROOT_BLIND_SPOT] = native_pair_count
    test_reconciliation: dict[str, Any] | None = None
    suite = TEST_GATE_SUITES.get(label)
    if suite is not None:
        if report is None:
            raise TelemetryError("test gate has no per-test report")
        discovered = _verify_test_report(
            suite=suite,
            report=report,
            events=events,
            repo=repo,
            test_measurement_module=test_measurement_module,
        )
        test_reconciliation = _reconcile_test_bindings(
            report=report,
            events=events,
            reason_counts=reason_counts,
            binding_counts=binding_counts,
            discovered_by_digest=discovered,
        )
    return {
        "label": label,
        "classification": "explicit_lower_bound",
        "global_accounting_complete": False,
        "receipt_reason_counts": dict(sorted(reason_counts.items())),
        "canonical_causal_reason_counts": dict(
            sorted(canonical_reason_counts.items())
        ),
        "native_root_intent_spawn_pair_count": native_pair_count,
        "test_reconciliation": test_reconciliation,
        "event_receipt_histograms_equal": True,
    }


def _git_verify(repo: Path, *arguments: str) -> bytes:
    proc = hooks.original_popen()(
        ["git", *arguments],
        cwd=repo,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
    )
    stdout, _stderr = proc.communicate()
    if proc.returncode:
        raise TelemetryError("verification Git query failed")
    return stdout


def _verify_run_held(
    *,
    repo: Path,
    output_dir: Path,
    output_descriptor: int,
    output_identity: os.stat_result,
    expected_labels: list[str],
    source_dir: Path | None,
    source_descriptor: int | None,
    source_identity: os.stat_result | None,
    source_contract: Mapping[str, Any] | None,
) -> int:
    initial_identities = _validate_run_file_census(
        output_descriptor, len(expected_labels)
    )
    initial_snapshot = _vault_content_snapshot(
        output_descriptor, initial_identities
    )
    source_identities: dict[str, tuple[int, int, int, int]] | None = None
    source_snapshot: dict[str, Any] | None = None
    if source_descriptor is not None:
        if source_identity is None or source_contract is None or source_dir is None:
            raise TelemetryError("source-vault replay contract is incomplete")
        if (source_identity.st_dev, source_identity.st_ino) == (
            output_identity.st_dev, output_identity.st_ino
        ):
            raise TelemetryError("source vault and replay destination are identical")
        source_identities = _validate_run_file_census(
            source_descriptor, len(expected_labels)
        )
        source_snapshot = _vault_content_snapshot(
            source_descriptor, source_identities
        )
        expected_source = {
            "file_count": source_contract["file_count"],
            "total_bytes": source_contract["total_bytes"],
            "canonical_manifest_sha256": source_contract[
                "canonical_manifest_sha256"
            ],
        }
        observed_source = {
            key: source_snapshot[key] for key in expected_source
        }
        if observed_source != expected_source:
            raise TelemetryError("source vault differs from its frozen manifest")
        if initial_snapshot != source_snapshot:
            raise TelemetryError("replay destination is not a byte-copy of source vault")
        if any(
            initial_identities[name][:2] == source_identities[name][:2]
            for name in initial_identities
        ):
            raise TelemetryError("replay destination shares a source-vault inode")

    receipt_names = sorted(
        name for name in initial_identities
        if name.startswith("gate-") and name.endswith(".json")
    )
    event_names = {
        name for name in initial_identities if name.endswith(".events.ndjson")
    }
    receipt_pairs: list[tuple[str, dict[str, Any], bytes]] = []
    for name in receipt_names:
        receipt, payload = _read_bounded_json_at(
            output_descriptor, name, initial_identities[name]
        )
        receipt_pairs.append((name, receipt, payload))
    receipt_pairs.sort(
        key=lambda row: int(row[1].get("gate", {}).get("sequence", -1))
    )
    receipts = [receipt for _name, receipt, _payload in receipt_pairs]
    observed_labels = [row.get("gate", {}).get("label") for row in receipts]
    observed_sequences = [row.get("gate", {}).get("sequence") for row in receipts]
    if observed_labels != expected_labels or observed_sequences != list(
        range(len(expected_labels))
    ):
        raise TelemetryError("telemetry gate label/order census mismatch")

    reports_by_suite: dict[str, dict[str, Any]] = {}
    test_reports: list[dict[str, Any]] = []
    for suite, filename in (
        ("foundation", "foundation-tests.json"),
        ("living-mind", "living-mind-tests.json"),
    ):
        report, report_payload = _read_bounded_json_at(
            output_descriptor,
            filename,
            initial_identities[filename],
            256 * 1024 * 1024,
        )
        if (
            report.get("suite") != suite
            or report.get("result", {}).get("successful") is not True
            or report.get("instrumentation", {}).get("accounting_complete") is not True
        ):
            raise TelemetryError("per-test telemetry report is non-green")
        if suite == "foundation" and report.get("manifest", {}).get("match") is not True:
            raise TelemetryError("Foundation test manifest/order differs from baseline")
        reports_by_suite[suite] = report
        test_reports.append(
            {
                "suite": suite,
                "file": filename,
                "bytes": len(report_payload),
                "sha256": hashlib.sha256(report_payload).hexdigest(),
                "tests_run": report["result"]["tests_run"],
                "ids_sha256": report["manifest"]["ids_sha256"],
            }
        )
    test_measurement_module = _load_test_measurement_module(
        Path(__file__).resolve().parent
    )

    candidate_heads: set[str] = set()
    candidate_trees: set[str] = set()
    receipt_rows: list[dict[str, Any]] = []
    accounting_details: list[dict[str, Any]] = []
    consumed_event_names: set[str] = set()
    for name, receipt, receipt_payload in receipt_pairs:
        outcome = receipt.get("outcome", {})
        instrumentation = receipt.get("instrumentation", {})
        repository = receipt.get("repository", {})
        command = receipt.get("command", {})
        if receipt.get("artifact_kind") != "foundation-creditless-gate-telemetry":
            raise TelemetryError("unexpected gate receipt kind")
        if instrumentation.get("valid") is not True:
            raise TelemetryError("gate telemetry integrity is non-green")
        event_name, event_payload, events, recomputed_accounting = (
            _verify_bound_event_transcript(
                output_descriptor, name, receipt, initial_identities
            )
        )
        if event_name in consumed_event_names:
            raise TelemetryError("duplicate event transcript binding")
        consumed_event_names.add(event_name)
        label = receipt["gate"]["label"]
        suite = TEST_GATE_SUITES.get(label)
        if suite is not None and instrumentation.get("per_test_report") != {
            "accounting_complete": True,
            "child_received_report_path": False,
            "expected": True,
            "written_by_parent": True,
        }:
            raise TelemetryError("test gate receipt does not bind its parent report")
        accounting_details.append(
            validate_explicit_lower_bound(
                receipt=receipt,
                events=events,
                recomputed_accounting=recomputed_accounting,
                report=reports_by_suite.get(suite) if suite is not None else None,
                repo=repo,
                test_measurement_module=test_measurement_module,
            )
        )
        if command.get("argv_binding", {}).get("exact") is not True:
            raise TelemetryError("gate root argv is not exactly bound")
        if (
            type(outcome.get("exit_status")) is not int
            or outcome.get("exit_status") != 0
            or outcome.get("signal") is not None
            or outcome.get("timed_out") is not False
            or outcome.get("child_streams_complete") is not True
        ):
            raise TelemetryError("measured gate child outcome is non-green")
        identity_flags = (
            "clean_precondition_required", "clean_precondition_met",
            "head_identity", "tree_identity", "tracked_status_identity",
            "tracked_file_byte_identity",
        )
        before = repository.get("before")
        after = repository.get("after")
        if (
            not isinstance(before, dict)
            or before != after
            or any(repository.get(flag) is not True for flag in identity_flags)
        ):
            raise TelemetryError("gate repository identity/cleanliness is non-green")
        causal = receipt.get("lmwork_0052_audit_binding", {}).get(
            "completed_authority", {}
        ).get("causal_checks", {})
        if not causal or not all(value is True for value in causal.values()):
            raise TelemetryError("LMWORK-0052 causal binding is non-green")
        candidate_heads.add(before["head"])
        candidate_trees.add(before["tree"])
        receipt_rows.append(
            {
                "sequence": receipt["gate"]["sequence"],
                "label": label,
                "file": name,
                "bytes": len(receipt_payload),
                "sha256": hashlib.sha256(receipt_payload).hexdigest(),
                "event_file": event_name,
                "event_bytes": len(event_payload),
                "event_sha256": hashlib.sha256(event_payload).hexdigest(),
            }
        )
    if len(candidate_heads) != 1 or len(candidate_trees) != 1:
        raise TelemetryError("gate receipts do not bind one candidate")
    if consumed_event_names != event_names:
        raise TelemetryError("event transcript filename census is not bijective")

    current_head = _git_verify(repo, "rev-parse", "HEAD").decode().strip()
    current_tree = _git_verify(repo, "rev-parse", "HEAD^{tree}").decode().strip()
    current_status = _git_verify(repo, "status", "--porcelain=v1")
    if current_head not in candidate_heads or current_tree not in candidate_trees or current_status:
        raise TelemetryError("repository is not the clean measured candidate after run")
    final_identities = _validate_run_file_census(
        output_descriptor, len(expected_labels)
    )
    if (
        final_identities != initial_identities
        or _vault_content_snapshot(output_descriptor, final_identities)
        != initial_snapshot
        or not _directory_path_still_bound(output_dir, output_identity)
    ):
        raise TelemetryError("replay destination changed during verification")
    replay_source: dict[str, Any] | None = None
    if source_descriptor is not None:
        assert source_identities is not None
        assert source_snapshot is not None
        assert source_dir is not None
        assert source_identity is not None
        final_source_identities = _validate_run_file_census(
            source_descriptor, len(expected_labels)
        )
        if (
            final_source_identities != source_identities
            or _vault_content_snapshot(source_descriptor, final_source_identities)
            != source_snapshot
            or not _directory_path_still_bound(source_dir, source_identity)
        ):
            raise TelemetryError("source vault changed during replay verification")
        replay_source = {
            "file_count": source_snapshot["file_count"],
            "total_bytes": source_snapshot["total_bytes"],
            "canonical_manifest_sha256": source_snapshot[
                "canonical_manifest_sha256"
            ],
            "source_and_destination_distinct": True,
            "destination_was_exact_byte_copy_before_summary": True,
            "source_rechecked_before_and_after_atomic_publish": True,
        }

    exact_gate_count = sum(
        row["classification"] == "exact" for row in accounting_details
    )
    lower_bound_gate_count = len(accounting_details) - exact_gate_count
    global_process_accounting_complete = lower_bound_gate_count == 0
    summary = {
        "schema_version": SCHEMA_VERSION,
        "artifact_kind": "foundation-creditless-telemetry-run-summary",
        "authority": "diagnostic_only_no_credit",
        "verified_at": utc_now(),
        "candidate": {"commit": current_head, "tree": current_tree},
        "gate_count": len(receipts),
        "expected_labels_in_order": expected_labels,
        "receipts": receipt_rows,
        "test_reports": test_reports,
        "replay_source": replay_source,
        "process_accounting": {
            "global_complete": global_process_accounting_complete,
            "exact_gate_count": exact_gate_count,
            "explicit_lower_bound_gate_count": lower_bound_gate_count,
            "gates": accounting_details,
            "semantics": "exact counts or transcript-proved explicit lower bounds; unknowns remain incomplete",
        },
        "integrity": {
            "all_gate_receipts_valid": True,
            "all_process_accounting_complete_or_exactly_approved_explicit_lower_bounds": True,
            "global_process_accounting_complete": global_process_accounting_complete,
            "all_root_argv_exactly_bound": True,
            "all_repositories_clean_and_identical": True,
            "no_tty_bypass": True,
            "foundation_manifest_matches_lmwork_0052": True,
        },
    }
    pending_name = f".run-summary.{os.getpid()}.pending"
    final_name = "run-summary.json"
    pending_created = False
    published = False

    def source_is_intact() -> bool:
        if source_descriptor is None:
            return True
        assert source_identities is not None and source_snapshot is not None
        assert source_dir is not None and source_identity is not None
        return (
            _validate_run_file_census(source_descriptor, len(expected_labels))
            == source_identities
            and _vault_content_snapshot(source_descriptor, source_identities)
            == source_snapshot
            and _directory_path_still_bound(source_dir, source_identity)
        )

    def prior_destination_is_intact() -> bool:
        identities = {
            name: (
                metadata.st_dev, metadata.st_ino, metadata.st_size,
                stat.S_IMODE(metadata.st_mode),
            )
            for name in initial_identities
            for metadata in [os.stat(
                name, dir_fd=output_descriptor, follow_symlinks=False
            )]
        }
        return (
            identities == initial_identities
            and _vault_content_snapshot(output_descriptor, initial_identities)
            == initial_snapshot
            and _directory_path_still_bound(output_dir, output_identity)
        )

    try:
        _exclusive_json_at(output_descriptor, pending_name, summary)
        pending_created = True
        pending_metadata = os.stat(
            pending_name, dir_fd=output_descriptor, follow_symlinks=False
        )
        pending_identity = (
            pending_metadata.st_dev, pending_metadata.st_ino,
            pending_metadata.st_size, stat.S_IMODE(pending_metadata.st_mode),
        )
        pending_summary, _pending_bytes = _read_bounded_json_at(
            output_descriptor, pending_name, pending_identity
        )
        if (
            set(os.listdir(output_descriptor))
            != set(initial_identities) | {pending_name}
            or not prior_destination_is_intact()
            or pending_summary != summary
            or not source_is_intact()
        ):
            raise TelemetryError("vault changed before atomic summary publish")
        os.link(
            pending_name,
            final_name,
            src_dir_fd=output_descriptor,
            dst_dir_fd=output_descriptor,
            follow_symlinks=False,
        )
        published = True
        os.unlink(pending_name, dir_fd=output_descriptor)
        pending_created = False
        final_metadata = os.stat(
            final_name, dir_fd=output_descriptor, follow_symlinks=False
        )
        final_identity = (
            final_metadata.st_dev, final_metadata.st_ino, final_metadata.st_size,
            stat.S_IMODE(final_metadata.st_mode),
        )
        final_summary, _final_bytes = _read_bounded_json_at(
            output_descriptor, final_name, final_identity
        )
        if (
            set(os.listdir(output_descriptor))
            != set(initial_identities) | {final_name}
            or not prior_destination_is_intact()
            or final_summary != summary
            or not source_is_intact()
        ):
            raise TelemetryError("vault changed after atomic summary publish")
    except BaseException:
        if published:
            try:
                os.unlink(final_name, dir_fd=output_descriptor)
            except OSError:
                pass
        if pending_created:
            try:
                os.unlink(pending_name, dir_fd=output_descriptor)
            except OSError:
                pass
        raise
    return 0


def verify_run(argv: list[str]) -> int:
    parser = argparse.ArgumentParser(
        description="Verify one complete out-of-repository telemetry run"
    )
    parser.add_argument("--output-dir", type=Path, required=True)
    parser.add_argument("--repo", type=Path, required=True)
    parser.add_argument("--expected-label", action="append", default=[])
    parser.add_argument("--source-vault", type=Path)
    parser.add_argument("--source-file-count", type=int)
    parser.add_argument("--source-total-bytes", type=int)
    parser.add_argument("--source-manifest-sha256")
    args = parser.parse_args(argv)
    repo = args.repo.resolve()
    output_dir = validate_output_dir(args.output_dir, repo)
    expected_labels = list(args.expected_label)
    if not expected_labels or any(
        label not in SAFE_ROOT_TEMPLATES for label in expected_labels
    ):
        raise TelemetryError("verification label census is absent or unknown")
    if len(set(expected_labels)) != len(expected_labels):
        raise TelemetryError("verification label census contains a duplicate")
    source_values = (
        args.source_vault,
        args.source_file_count,
        args.source_total_bytes,
        args.source_manifest_sha256,
    )
    if any(value is not None for value in source_values) != all(
        value is not None for value in source_values
    ):
        raise TelemetryError("source-vault replay contract is only partially specified")
    source_contract: dict[str, Any] | None = None
    source_dir: Path | None = None
    if args.source_vault is not None:
        if (
            type(args.source_file_count) is not int
            or args.source_file_count <= 0
            or type(args.source_total_bytes) is not int
            or args.source_total_bytes <= 0
            or not isinstance(args.source_manifest_sha256, str)
            or re.fullmatch(r"[0-9a-f]{64}", args.source_manifest_sha256) is None
        ):
            raise TelemetryError("source-vault replay contract is malformed")
        source_dir = validate_output_dir(args.source_vault, repo)
        source_contract = {
            "file_count": args.source_file_count,
            "total_bytes": args.source_total_bytes,
            "canonical_manifest_sha256": args.source_manifest_sha256,
        }
    open_flags = (
        os.O_RDONLY
        | getattr(os, "O_DIRECTORY", 0)
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0)
    )
    output_descriptor = os.open(output_dir, open_flags)
    source_descriptor: int | None = None
    try:
        output_identity = os.fstat(output_descriptor)
        if not stat.S_ISDIR(output_identity.st_mode):
            raise TelemetryError("replay destination is not a held directory")
        source_identity: os.stat_result | None = None
        if source_dir is not None:
            source_descriptor = os.open(source_dir, open_flags)
            source_identity = os.fstat(source_descriptor)
            if not stat.S_ISDIR(source_identity.st_mode):
                raise TelemetryError("source vault is not a held directory")
        return _verify_run_held(
            repo=repo,
            output_dir=output_dir,
            output_descriptor=output_descriptor,
            output_identity=output_identity,
            expected_labels=expected_labels,
            source_dir=source_dir,
            source_descriptor=source_descriptor,
            source_identity=source_identity,
            source_contract=source_contract,
        )
    finally:
        if source_descriptor is not None:
            os.close(source_descriptor)
        os.close(output_descriptor)


def run_gate(args: argparse.Namespace) -> tuple[int, int | None, Path]:
    if not sys.flags.isolated or not sys.flags.no_site:
        raise TelemetryError(
            "supported observer entrypoint requires Python -I -S"
        )
    observer_scope_wall_start = time.monotonic()
    observer_scope_usage_start = usage_snapshot()
    repo = args.repo.expanduser().resolve()
    if not (repo / ".git").exists() and not (repo / "foundationctl").is_file():
        raise TelemetryError(f"not a Foundation repository: {repo}")
    output_dir = validate_output_dir(args.output_dir, repo)
    output_directory_descriptor = os.open(
        output_dir,
        os.O_RDONLY
        | getattr(os, "O_DIRECTORY", 0)
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0),
    )
    output_directory_identity = os.fstat(output_directory_descriptor)
    if not stat.S_ISDIR(output_directory_identity.st_mode):
        os.close(output_directory_descriptor)
        raise TelemetryError("telemetry output is not a held directory")
    instrumentation_dir = Path(__file__).resolve().parent
    prior_pythonpath = os.environ.get("PYTHONPATH")
    import_guard = validate_import_injection(
        instrumentation_dir, prior_pythonpath
    )

    label = validate_public_label(args.label)
    slug = "".join(character.lower() if character.isalnum() else "-" for character in label)
    slug = "-".join(part for part in slug.split("-") if part)[:64] or "gate"
    run_id = f"{time.time_ns()}-{os.getpid()}-{args.sequence:03d}-{slug}"
    stem = f"gate-{args.sequence:03d}-{slug}-{run_id.split('-', 1)[0]}-{os.getpid()}"
    receipt_name = f"{stem}.json"
    events_name = f"{stem}.events.ndjson"
    marker_name = f".{stem}.instrumentation-failures"
    current_item_name = f".{stem}.current"
    receipt_path = output_dir / receipt_name
    events_path = output_dir / events_name
    failure_marker_path = output_dir / marker_name
    current_item_path = output_dir / current_item_name
    if receipt_path.exists() or events_path.exists():
        raise TelemetryError("refusing to overwrite an existing telemetry receipt")
    events_descriptor = os.open(
        events_name,
        os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_EXCL,
        0o600,
        dir_fd=output_directory_descriptor,
    )
    events_identity = os.fstat(events_descriptor)
    marker_descriptor = os.open(
        marker_name,
        os.O_RDWR | os.O_APPEND | os.O_CREAT | os.O_EXCL,
        0o600,
        dir_fd=output_directory_descriptor,
    )
    marker_identity = os.fstat(marker_descriptor)
    current_item_descriptor = os.open(
        current_item_name,
        os.O_RDWR
        | os.O_CREAT
        | os.O_EXCL
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0),
        0o600,
        dir_fd=output_directory_descriptor,
    )
    current_item_identity = os.fstat(current_item_descriptor)

    observer = ObserverProcesses(events_path, events_descriptor, run_id, label)
    before = repository_snapshot(observer, repo)
    tracked_paths = tuple(args.track) if args.track else TRACKED_GENERATED_PATHS
    files_before = file_snapshot(repo, tracked_paths)
    binding = audit_binding(repo, observer)

    child_env = dict(os.environ)
    child_env[hooks.EVENTS_ENV] = str(events_path)
    child_env[hooks.EVENTS_DEV_ENV] = str(events_identity.st_dev)
    child_env[hooks.EVENTS_INO_ENV] = str(events_identity.st_ino)
    child_env[hooks.INSTRUMENTATION_DIR_ENV] = str(instrumentation_dir)
    child_env[hooks.RUN_ID_ENV] = run_id
    child_env[hooks.GATE_LABEL_ENV] = label
    child_env[hooks.FAILURE_MARKER_ENV] = str(failure_marker_path)
    child_env[hooks.FAILURE_MARKER_DEV_ENV] = str(marker_identity.st_dev)
    child_env[hooks.FAILURE_MARKER_INO_ENV] = str(marker_identity.st_ino)
    child_env["FOUNDATION_TELEMETRY_CURRENT_ITEM_FILE"] = str(current_item_path)
    child_env["FOUNDATION_TELEMETRY_CURRENT_ITEM_DEV"] = str(
        current_item_identity.st_dev
    )
    child_env["FOUNDATION_TELEMETRY_CURRENT_ITEM_INO"] = str(
        current_item_identity.st_ino
    )
    child_env["PYTHONPATH"] = str(instrumentation_dir) + (
        os.pathsep + prior_pythonpath if prior_pythonpath is not None else ""
    )

    root_argv = [os.fspath(value) for value in args.command]
    root_argv_binding = safe_root_argv_binding(label, root_argv, repo, output_dir)
    root_classification = hooks.classify_argv(root_argv, False)
    root_observation_blind_spots = (
        ["native_root_descendant_launches_unobservable"]
        if not root_classification.get("is_python")
        and not root_classification.get("is_foundationctl")
        else []
    )
    test_measurement_module: Any | None = None
    test_report_name: str | None = None
    test_suite_name: str | None = None
    test_full_manifest = False
    expected_foundation_ids: list[str] | None = None
    foundation_baseline: dict[str, Any] | None = None
    if label in {"foundation-tests", "living-mind-tests"}:
        suite_name = "foundation" if label == "foundation-tests" else "living-mind"
        report_name = f"{suite_name}-tests.json"
        report_path = output_dir / report_name
        if report_path.exists():
            raise TelemetryError("refusing to overwrite per-test telemetry report")
        test_measurement_module = _load_test_measurement_module(instrumentation_dir)
        test_report_name = report_name
        test_suite_name = suite_name
        test_full_manifest = "discover" in root_argv
        if suite_name == "foundation":
            expected_foundation_ids, foundation_baseline = (
                test_measurement_module.baseline_manifest(repo)
            )
        child_env["FOUNDATION_TELEMETRY_TEST_SUITE"] = suite_name
        child_env["FOUNDATION_TELEMETRY_TEST_ROOT"] = "1"
        child_env["FOUNDATION_TELEMETRY_TEST_FULL_MANIFEST"] = (
            "1" if test_full_manifest else "0"
        )
    observer.append(
        _event(
            run_id,
            label,
            "measured_root_spawn_intent",
            argv=root_argv_binding,
            cwd=path_binding(Path.cwd().resolve(), repo),
            observer_owned=False,
            observation_blind_spots=root_observation_blind_spots,
            **root_classification,
        ),
    )

    received_signals: list[int] = []
    root_pid: int | None = None
    original_handlers: dict[int, Any] = {}
    known_measured_pids: set[int] = set()
    forwarded_term_count = 0
    job_control_signal_deadline: float | None = None
    job_control_signals = {signal.SIGINT, signal.SIGHUP, signal.SIGQUIT}

    def forward_signal(signum: int, _frame: Any) -> None:
        nonlocal forwarded_term_count, job_control_signal_deadline
        received_signals.append(signum)
        if signum == signal.SIGTERM and root_pid is not None:
            for pid in sorted(known_measured_pids | {root_pid}, reverse=True):
                try:
                    os.kill(pid, signum)
                except ProcessLookupError:
                    pass
            forwarded_term_count += 1
        elif signum in job_control_signals:
            job_control_signal_deadline = time.monotonic() + 2.0

    handled_signals = [signal.SIGINT, signal.SIGTERM, signal.SIGHUP, signal.SIGQUIT]
    for signum in handled_signals:
        original_handlers[signum] = signal.getsignal(signum)
        signal.signal(signum, forward_signal)

    started_at = utc_now()
    wall_start = time.monotonic()
    usage_start = usage_snapshot()
    proc: subprocess.Popen[bytes] | None = None
    stream_hashes = {"stdout": hashlib.sha256(), "stderr": hashlib.sha256()}
    stream_bytes = {"stdout": 0, "stderr": 0}
    heartbeat_times: list[float] = []
    rss_peak_bytes: int | None = None
    rss_peak_processes = 0
    rss_samples = 0
    rss_errors: list[str] = []
    observer_failure_codes: Counter[str] = Counter()
    timed_out = False
    timeout_term_sent_at: float | None = None
    timeout_kill_sent = False
    post_exit_cleanup = False
    post_exit_term_attempted = False
    post_exit_kill_attempted = False
    forced_pipe_close = False
    post_exit_at: float | None = None
    returncode: int | None = None
    root_rusage: resource.struct_rusage | None = None

    def record_observer_failure(code: str) -> None:
        observer_failure_codes[code] += 1
        try:
            _append_marker_fd(marker_descriptor, code)
        except BaseException:
            observer_failure_codes["failure_marker_append_failed"] += 1

    def poll_root() -> None:
        nonlocal returncode, root_rusage
        if proc is None or returncode is not None:
            return
        try:
            waited_pid, wait_status, waited_usage = os.wait4(proc.pid, os.WNOHANG)
        except ChildProcessError:
            if proc.returncode is not None:
                returncode = proc.returncode
            return
        if waited_pid:
            returncode = os.waitstatus_to_exitcode(wait_status)
            root_rusage = waited_usage
            proc.returncode = returncode

    def take_rss_sample() -> None:
        nonlocal rss_peak_bytes, rss_peak_processes, rss_samples
        try:
            rss_bytes, process_count, rss_error, measured_pids = sample_process_tree(
                observer, repo, root_pid if root_pid is not None else -1
            )
        except BaseException:
            record_observer_failure("rss_observer_failed")
            rss_samples += 1
            if len(rss_errors) < 10:
                rss_errors.append("observer_process_failure")
            return
        known_measured_pids.update(measured_pids)
        rss_samples += 1
        if rss_bytes is not None:
            rss_peak_bytes = max(rss_peak_bytes or 0, rss_bytes)
            rss_peak_processes = max(rss_peak_processes, process_count)
        elif rss_error and len(rss_errors) < 10:
            rss_errors.append(rss_error)

    try:
        proc = hooks.original_popen()(
            root_argv,
            cwd=Path.cwd(),
            env=child_env,
            stdin=None,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        root_pid = proc.pid
        known_measured_pids.add(proc.pid)
        pending_terms = sum(value == signal.SIGTERM for value in received_signals)
        while forwarded_term_count < pending_terms:
            signal_processes({proc.pid}, signal.SIGTERM)
            forwarded_term_count += 1
        try:
            observer.append(
            _event(
                run_id,
                label,
                "measured_root_spawn",
                argv=root_argv_binding,
                cwd=path_binding(Path.cwd().resolve(), repo),
                child_pid=proc.pid,
                observer_owned=False,
                observation_blind_spots=root_observation_blind_spots,
                **root_classification,
            )
            )
        except BaseException:
            record_observer_failure("root_spawn_event_append_failed")
        if proc.stdout is None or proc.stderr is None:  # defensive type narrowing.
            raise TelemetryError("measured child pipes were not created")

        selector = selectors.DefaultSelector()
        descriptors = {
            proc.stdout.fileno(): ("stdout", 1),
            proc.stderr.fileno(): ("stderr", 2),
        }
        for descriptor_number in descriptors:
            os.set_blocking(descriptor_number, False)
            selector.register(descriptor_number, selectors.EVENT_READ)

        heartbeat_interval = args.heartbeat_seconds
        rss_interval = args.rss_interval_ms / 1000.0
        last_child_activity = wall_start
        next_heartbeat = last_child_activity + heartbeat_interval
        next_rss_sample = wall_start
        timeout_deadline = (
            wall_start + args.timeout_seconds
            if args.timeout_seconds is not None
            else None
        )

        while selector.get_map() or returncode is None:
            poll_root()
            now = time.monotonic()
            if (
                job_control_signal_deadline is not None
                and now >= job_control_signal_deadline
                and returncode is None
            ):
                record_observer_failure("targeted_job_control_signal_ambiguous")
                signal_processes(known_measured_pids | {proc.pid}, signal.SIGTERM)
                job_control_signal_deadline = None
            if (
                timeout_deadline is not None
                and now >= timeout_deadline
                and not timed_out
                and returncode is None
            ):
                timed_out = True
                timeout_term_sent_at = now
                take_rss_sample()
                signal_processes(known_measured_pids | {proc.pid}, signal.SIGTERM)
            if (
                timed_out
                and timeout_term_sent_at is not None
                and now - timeout_term_sent_at >= 2.0
                and returncode is None
                and not timeout_kill_sent
            ):
                timeout_kill_sent = signal_processes(
                    known_measured_pids | {proc.pid}, signal.SIGKILL
                )

            if returncode is not None and post_exit_at is None:
                post_exit_at = now
            if (
                returncode is not None
                and selector.get_map()
                and post_exit_at is not None
                and now - post_exit_at >= 1.0
                and not post_exit_term_attempted
            ):
                post_exit_term_attempted = True
                post_exit_cleanup = signal_processes(
                    known_measured_pids - {proc.pid}, signal.SIGTERM
                )
            if (
                returncode is not None
                and selector.get_map()
                and post_exit_at is not None
                and now - post_exit_at >= 3.0
                and not post_exit_kill_attempted
            ):
                post_exit_kill_attempted = True
                signal_processes(known_measured_pids - {proc.pid}, signal.SIGKILL)
            if (
                returncode is not None
                and selector.get_map()
                and post_exit_at is not None
                and now - post_exit_at >= 4.0
            ):
                forced_pipe_close = True
                for key in list(selector.get_map().values()):
                    selector.unregister(key.fd)
                proc.stdout.close()
                proc.stderr.close()

            deadlines: list[float] = []
            if returncode is None:
                deadlines.extend((next_heartbeat, next_rss_sample))
                if job_control_signal_deadline is not None:
                    deadlines.append(job_control_signal_deadline)
            if timeout_deadline is not None and not timed_out:
                deadlines.append(timeout_deadline)
            if timed_out and timeout_term_sent_at is not None and not timeout_kill_sent:
                deadlines.append(timeout_term_sent_at + 2.0)
            if post_exit_at is not None and selector.get_map():
                if not post_exit_term_attempted:
                    deadlines.append(post_exit_at + 1.0)
                if not post_exit_kill_attempted:
                    deadlines.append(post_exit_at + 3.0)
                deadlines.append(post_exit_at + 4.0)
            select_timeout = (
                max(0.0, min(deadlines) - time.monotonic()) if deadlines else 0.1
            )
            ready = selector.select(select_timeout)
            child_activity = False
            for key, _mask in ready:
                descriptor_number = int(key.fd)
                stream_name, destination = descriptors[descriptor_number]
                try:
                    block = os.read(descriptor_number, 65536)
                except BlockingIOError:
                    continue
                except InterruptedError:
                    continue
                if not block:
                    selector.unregister(descriptor_number)
                    continue
                stream_hashes[stream_name].update(block)
                stream_bytes[stream_name] += len(block)
                write_all(destination, block)
                child_activity = True
            now = time.monotonic()
            if child_activity:
                last_child_activity = now
                next_heartbeat = now + heartbeat_interval

            if now >= next_rss_sample and returncode is None:
                take_rss_sample()
                next_rss_sample = now + rss_interval

            now = time.monotonic()
            poll_root()
            if now >= next_heartbeat and returncode is None:
                elapsed = now - wall_start
                item = current_item(
                    current_item_descriptor, current_item_identity, label
                )
                frame = (
                    HEARTBEAT_PREFIX
                    + f"item={item} elapsed_seconds={elapsed:.3f}".encode(
                        "ascii", errors="replace"
                    )
                    + FRAME_SUFFIX
                )
                write_all(2, frame)
                heartbeat_times.append(now)
                next_heartbeat = now + heartbeat_interval

        poll_root()
    finally:
        if proc is not None and returncode is None:
            signal_processes(known_measured_pids | {proc.pid}, signal.SIGTERM)
            reap_deadline = time.monotonic() + 2.0
            while returncode is None and time.monotonic() < reap_deadline:
                poll_root()
                if returncode is None:
                    time.sleep(0.01)
            if returncode is None:
                signal_processes(known_measured_pids | {proc.pid}, signal.SIGKILL)
                while returncode is None:
                    poll_root()
                    if returncode is None:
                        time.sleep(0.01)
        for signum, handler in original_handlers.items():
            signal.signal(signum, handler)
        # The parent-owned descriptor remains live through receipt construction;
        # path replacement is detected below and never followed.

    wall_end = time.monotonic()
    usage_end = usage_snapshot()
    try:
        after = repository_snapshot(observer, repo)
    except BaseException:
        record_observer_failure("repository_after_snapshot_failed")
        after = {
            "head": None,
            "tree": None,
            "status_porcelain_v1": None,
            "observer_error": True,
        }
    try:
        files_after = file_snapshot(repo, tracked_paths)
    except BaseException:
        record_observer_failure("tracked_file_after_snapshot_failed")
        files_after = []
    finished_at = utc_now()
    output_directory_path_preserved, _output_directory_path_metadata = (
        directory_path_identity(output_dir, output_directory_identity)
    )
    events_path_identity, events_path_metadata = path_identity(
        events_path, events_identity
    )
    try:
        event_bytes, events_descriptor_metadata = read_same_fd(
            events_descriptor, 256 * 1024 * 1024
        )
        events_read_error = False
    except BaseException:
        event_bytes = b""
        events_descriptor_metadata = os.fstat(events_descriptor)
        events_read_error = True
        record_observer_failure("event_transcript_read_failed")
    events, parse_errors = parse_events_bytes(event_bytes)
    counters = summarize_events(events)
    events_sha256 = hashlib.sha256(event_bytes).hexdigest() if not events_read_error else None
    test_report_written = False
    test_report_accounting_complete: bool | None = None
    if (
        test_measurement_module is not None
        and test_report_name is not None
        and test_suite_name is not None
        and root_pid is not None
    ):
        try:
            test_report = test_measurement_module.build_attached_test_report(
                events=events,
                suite_name=test_suite_name,
                root_pid=root_pid,
                full_manifest=test_full_manifest,
                expected_foundation_ids=expected_foundation_ids,
                foundation_baseline=foundation_baseline,
                transcript_parse_error_count=len(parse_errors),
            )
            test_report_accounting_complete = bool(
                test_report.get("instrumentation", {}).get("accounting_complete")
            )
            _atomic_json_at(
                output_directory_descriptor, test_report_name, test_report
            )
            test_report_written = True
        except BaseException:
            record_observer_failure("test_report_build_failed")
    marker_path_identity, marker_path_metadata = path_identity(
        failure_marker_path, marker_identity
    )
    current_item_path_identity, current_item_path_metadata = path_identity(
        current_item_path, current_item_identity
    )
    marker_codes: Counter[str] = Counter()
    marker_unknown_lines = 0
    try:
        marker_bytes, marker_descriptor_metadata = read_same_fd(
            marker_descriptor, 65536
        )
        marker_read_error = False
        for raw_line in marker_bytes.splitlines():
            try:
                value = raw_line.decode("ascii", errors="strict")
            except UnicodeError:
                marker_unknown_lines += 1
                continue
            if value in KNOWN_FAILURE_CODES:
                marker_codes[value] += 1
            else:
                marker_unknown_lines += 1
        marker_sha256 = hashlib.sha256(marker_bytes).hexdigest()
    except BaseException:
        marker_bytes = b""
        marker_descriptor_metadata = os.fstat(marker_descriptor)
        marker_sha256 = None
        marker_read_error = True
        marker_unknown_lines = 1
    after_status = after.get("status_porcelain_v1")
    after_clean = bool(
        isinstance(after_status, dict) and after_status.get("clean", False)
    )
    instrumentation_valid = not (
        parse_errors
        or events_read_error
        or not output_directory_path_preserved
        or not events_path_identity
        or marker_read_error
        or marker_descriptor_metadata.st_size
        or not marker_path_identity
        or not current_item_path_identity
        or counters["missing_python_attach_pids"]
        or observer_failure_codes
        or forced_pipe_close
        or before["head"] != after.get("head")
        or before["tree"] != after.get("tree")
        or before["status_porcelain_v1"] != after.get("status_porcelain_v1")
        or files_before != files_after
        or (
            args.require_clean_repository
            and not before["status_porcelain_v1"]["clean"]
        )
        or (
            args.require_clean_repository
            and not after_clean
        )
    )
    child_signal_number = (
        -returncode if returncode is not None and returncode < 0 else None
    )
    exit_status = returncode if returncode is not None and returncode >= 0 else None
    # A signal received by the supervisor is routing information, not authority
    # to overwrite a normally handled child result. Re-signal only when the
    # measured child itself died by signal (and timeout does not own status 124).
    wrapper_resignal = (
        child_signal_number if child_signal_number and not timed_out else None
    )
    combined_cpu = usage_delta(usage_end, usage_start)
    measured_root_cpu = {
        "user_seconds": root_rusage.ru_utime if root_rusage is not None else None,
        "system_seconds": root_rusage.ru_stime if root_rusage is not None else None,
        "total_seconds": (
            root_rusage.ru_utime + root_rusage.ru_stime
            if root_rusage is not None
            else None
        ),
        "includes_in_process_hook_overhead": True,
    }
    observer_child_cpu = {
        "user_seconds": (
            max(0.0, combined_cpu["children_user_seconds"] - root_rusage.ru_utime)
            if root_rusage is not None
            else None
        ),
        "system_seconds": (
            max(0.0, combined_cpu["children_system_seconds"] - root_rusage.ru_stime)
            if root_rusage is not None
            else None
        ),
        "method": "RUSAGE_CHILDREN delta minus wait4 measured-root rusage",
    }
    if timed_out:
        wrapper_status = 124
    elif exit_status not in (None, 0):
        wrapper_status = exit_status
    else:
        wrapper_status = exit_status if exit_status is not None else 1
    heartbeat_offsets = [value - wall_start for value in heartbeat_times]
    heartbeat_gaps = [
        heartbeat_times[index] - heartbeat_times[index - 1]
        for index in range(1, len(heartbeat_times))
    ]
    observer_pre_serialization_wall_end = time.monotonic()
    observer_pre_serialization_usage_end = usage_snapshot()
    observer_scope_usage = usage_delta(
        observer_pre_serialization_usage_end, observer_scope_usage_start
    )
    observer_scope_child_cpu = {
        "user_seconds": (
            max(
                0.0,
                observer_scope_usage["children_user_seconds"]
                - (root_rusage.ru_utime if root_rusage is not None else 0.0),
            )
        ),
        "system_seconds": (
            max(
                0.0,
                observer_scope_usage["children_system_seconds"]
                - (root_rusage.ru_stime if root_rusage is not None else 0.0),
            )
        ),
        "method": "run_gate RUSAGE_CHILDREN delta minus wait4 measured-root rusage",
    }
    receipt = {
        "schema_version": SCHEMA_VERSION,
        "artifact_kind": "foundation-creditless-gate-telemetry",
        "authority": "diagnostic_only_no_execution_review_integration_promotion_or_credit",
        "run_id": run_id,
        "gate": {"label": label, "sequence": args.sequence},
        "started_at": started_at,
        "finished_at": finished_at,
        "command": {
            "argv_binding": root_argv_binding,
            "raw_argv_persisted": False,
            "cwd_binding": path_binding(Path.cwd().resolve(), repo),
            "raw_cwd_persisted": False,
            "timeout_seconds": args.timeout_seconds,
            "stdin": "inherited",
            "stdout": "live_relay_original_fd",
            "stderr": "live_relay_original_fd_with_framed_observer_records",
            "session_and_process_group_changed": False,
        },
        "outcome": {
            "returncode": returncode,
            "exit_status": exit_status,
            "signal": child_signal_number,
            "timed_out": timed_out,
            "wrapper_received_signals": received_signals,
            "targeted_sigterm_forward_count": forwarded_term_count,
            "timeout_sigkill_sent": timeout_kill_sent,
            "post_exit_descendant_cleanup_sent": post_exit_cleanup,
            "post_exit_term_attempted": post_exit_term_attempted,
            "post_exit_kill_attempted": post_exit_kill_attempted,
            "forced_pipe_close": forced_pipe_close,
            "child_streams_complete": not forced_pipe_close,
            "reported_wrapper_exit": (
                None if wrapper_resignal is not None else wrapper_status
            ),
            "wrapper_resignals": wrapper_resignal,
            "signal_delivery_contract": {
                "sigterm": "supported targeted cancellation; forwarded once per wrapper receipt",
                "sigint_sigquit_sighup": "assumed terminal/job-control process-group delivery; not forwarded",
                "posix_scope_ambiguity_disclosed": True,
                "targeted_job_control_signal_is_bounded_and_non_green_if_child_survives": True,
            },
        },
        "streams": {
            "stdout": {
                "bytes": stream_bytes["stdout"],
                "sha256": stream_hashes["stdout"].hexdigest(),
                "raw_output_persisted": False,
            },
            "stderr": {
                "bytes": stream_bytes["stderr"],
                "sha256": stream_hashes["stderr"].hexdigest(),
                "raw_output_persisted": False,
                "observer_frames_excluded_from_digest": True,
            },
        },
        "timing": {
            "clock": "time.monotonic",
            "wall_seconds": wall_end - wall_start,
            "measured_root_cpu": measured_root_cpu,
            "observer_self_cpu": {
                "user_seconds": combined_cpu["self_user_seconds"],
                "system_seconds": combined_cpu["self_system_seconds"],
            },
            "observer_child_cpu": observer_child_cpu,
            "combined_rusage_delta_disclosed_for_reconciliation": combined_cpu,
            "observer_overhead_accounting": {
                "scope": "run_gate entry through pre-receipt JSON serialization",
                "wall_seconds": (
                    observer_pre_serialization_wall_end
                    - observer_scope_wall_start
                ),
                "setup_wall_seconds": wall_start - observer_scope_wall_start,
                "relay_wall_seconds": wall_end - wall_start,
                "post_relay_wall_seconds": (
                    observer_pre_serialization_wall_end - wall_end
                ),
                "self_cpu": {
                    "user_seconds": observer_scope_usage["self_user_seconds"],
                    "system_seconds": observer_scope_usage["self_system_seconds"],
                },
                "observer_child_cpu": observer_scope_child_cpu,
                "combined_rusage_delta": observer_scope_usage,
                "excludes": [
                    "Python startup and module import before run_gate entry",
                    "final JSON serialization, fsync, rename, descriptor cleanup, and process exit",
                ],
                "not_claimed_as_total_process_lifetime_overhead": True,
            },
        },
        "heartbeats": {
            "stream": "observer_stderr",
            "framing": "RS + FOUNDATION_TELEMETRY_HEARTBEAT + fields + US + LF",
            "configured_interval_seconds": args.heartbeat_seconds,
            "count": len(heartbeat_times),
            "first_elapsed_seconds": heartbeat_offsets[0] if heartbeat_offsets else None,
            "maximum_inter_heartbeat_seconds": max(heartbeat_gaps) if heartbeat_gaps else None,
            "child_stream_activity_resets_quiet_period": True,
        },
        "memory": {
            "method": "observer-owned /bin/ps process-tree sampling",
            "sample_interval_ms": args.rss_interval_ms,
            "sampled_peak_process_tree_rss_bytes": rss_peak_bytes,
            "sampled_peak_process_count": rss_peak_processes,
            "sample_count": rss_samples,
            "sample_errors": rss_errors,
            "limitation": "peaks shorter than the interval and descendants reparented before a sample can be missed",
        },
        "process_accounting": {
            **counters,
            "complete": counters["instrumentation_blind_spot_count"] == 0,
            "classified_counts_semantics": (
                "exact_for_observed_process_tree"
                if counters["instrumentation_blind_spot_count"] == 0
                else "lower_bounds_with_explicit_unknowns"
            ),
            "observer_processes": {
                "total": sum(observer.counts.values()),
                "counts": sorted_counter(observer.counts),
                "excluded_from_measured_process_counts": True,
            },
            "coverage_note": "Python subprocess launches inheriting the hook are observed; native/C launches and Python -E/-I descendants are disclosed blind spots, never zeros.",
        },
        "instrumentation": {
            "valid": instrumentation_valid,
            "recommended_separate_enforcement_exit": (
                0 if instrumentation_valid else 86
            ),
            "child_outcome_is_never_rewritten_by_telemetry_validity": True,
            "observer_failure_code_counts": sorted_counter(observer_failure_codes),
            "failure_marker": {
                "path_identity_preserved": marker_path_identity,
                "descriptor_identity_preserved": (
                    marker_descriptor_metadata.st_dev == marker_identity.st_dev
                    and marker_descriptor_metadata.st_ino == marker_identity.st_ino
                ),
                "bytes": marker_descriptor_metadata.st_size,
                "sha256": marker_sha256,
                "read_error": marker_read_error,
                "recognized_code_counts": sorted_counter(marker_codes),
                "unknown_line_count": marker_unknown_lines,
                "raw_content_persisted": False,
                "removed_after_settlement_when_path_identity_preserved": (
                    marker_path_identity
                ),
            },
            "current_item_channel": {
                "path_identity_preserved": current_item_path_identity,
                "descriptor_identity_preserved": (
                    os.fstat(current_item_descriptor).st_dev
                    == current_item_identity.st_dev
                    and os.fstat(current_item_descriptor).st_ino
                    == current_item_identity.st_ino
                ),
                "nonblocking_same_descriptor_reads": True,
                "raw_path_persisted": False,
            },
            "package_directory_binding": path_binding(instrumentation_dir, repo),
            "measure_gate_sha256": sha256_file(Path(__file__).resolve()),
            "hooks_sha256": sha256_file(instrumentation_dir / "foundation_measure_hooks.py"),
            "sitecustomize_sha256": sha256_file(instrumentation_dir / "sitecustomize.py"),
            "python": sys.version,
            "platform": platform.platform(),
            "pythonpath_policy": {
                "instrumentation_prefix_added": True,
                "prior_value_present": prior_pythonpath is not None,
                "prior_value_preserved_verbatim": True,
                "raw_value_persisted": False,
                "import_shadow_guard": import_guard,
            },
            "environment_policy": {
                "added_namespace": "FOUNDATION_TELEMETRY_*",
                "raw_environment_persisted": False,
                "environment_values_persisted": False,
            },
            "output_directory": {
                "path_identity_preserved": output_directory_path_preserved,
                "held_descriptor_identity_preserved": (
                    os.fstat(output_directory_descriptor).st_dev
                    == output_directory_identity.st_dev
                    and os.fstat(output_directory_descriptor).st_ino
                    == output_directory_identity.st_ino
                ),
                "settlement_uses_directory_descriptor_relative_operations": True,
                "raw_path_persisted": False,
            },
            "per_test_report": {
                "expected": test_report_name is not None,
                "written_by_parent": test_report_written,
                "accounting_complete": test_report_accounting_complete,
                "child_received_report_path": False,
            },
            "spawn_event_transcript": {
                "path_binding": path_binding(events_path, repo),
                "path_identity_preserved": events_path_identity,
                "descriptor_identity_preserved": (
                    events_descriptor_metadata.st_dev == events_identity.st_dev
                    and events_descriptor_metadata.st_ino == events_identity.st_ino
                ),
                "bytes": events_descriptor_metadata.st_size,
                "sha256": events_sha256,
                "read_error": events_read_error,
                "event_count": len(events),
                "parse_errors": parse_errors,
                "raw_child_output_included": False,
                "raw_environment_values_included": False,
            },
        },
        "repository": {
            "root_binding": path_binding(repo),
            "before": before,
            "after": after,
            "head_identity": before["head"] == after.get("head"),
            "tree_identity": before["tree"] == after.get("tree"),
            "tracked_status_identity": (
                before["status_porcelain_v1"] == after.get("status_porcelain_v1")
            ),
            "tracked_files_before": files_before,
            "tracked_files_after": files_after,
            "tracked_file_byte_identity": files_before == files_after,
            "clean_precondition_required": args.require_clean_repository,
            "clean_precondition_met": (
                before["status_porcelain_v1"]["clean"]
                and after_clean
            ),
            "identity_is_telemetry_integrity_requirement": True,
        },
        "lmwork_0052_audit_binding": binding,
    }
    try:
        _atomic_json_at(output_directory_descriptor, receipt_name, receipt)
    except BaseException:
        # Settlement failure belongs to the observer.  The measured child's
        # already-recorded outcome remains authoritative and is never replaced.
        pass
    if marker_path_identity:
        try:
            os.unlink(marker_name, dir_fd=output_directory_descriptor)
        except OSError:
            pass
    if current_item_path_identity:
        try:
            os.unlink(current_item_name, dir_fd=output_directory_descriptor)
        except OSError:
            pass
    for descriptor in (
        marker_descriptor,
        events_descriptor,
        current_item_descriptor,
        output_directory_descriptor,
    ):
        try:
            os.close(descriptor)
        except OSError:
            pass
    return wrapper_status, wrapper_resignal, receipt_path


def main(argv: list[str]) -> int:
    if argv and argv[0] == "verify-run":
        try:
            return verify_run(argv[1:])
        except (OSError, ValueError, KeyError, json.JSONDecodeError, TelemetryError) as exc:
            write_all(
                2,
                f"FATAL: Foundation telemetry run verification: {exc}\n".encode(
                    "utf-8"
                ),
            )
            return 86
    args = parse_args(argv)
    if os.isatty(1) or os.isatty(2):
        validate_public_label(args.label)
        os.execvp(args.command[0], args.command)
        return 127  # pragma: no cover - exec either replaces us or raises.
    try:
        status, resignum, _receipt_path = run_gate(args)
    except (OSError, ValueError, KeyError, json.JSONDecodeError, TelemetryError) as exc:
        write_all(2, f"FATAL: Foundation telemetry: {exc}\n".encode("utf-8"))
        return 86
    if resignum is not None:
        signal.signal(resignum, signal.SIG_DFL)
        os.kill(os.getpid(), resignum)
        time.sleep(1)  # pragma: no cover - a terminating signal never returns.
        return 128 + resignum
    return status


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

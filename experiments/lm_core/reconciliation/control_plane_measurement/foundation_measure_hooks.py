"""Inherited, stdlib-only process instrumentation for Foundation telemetry.

The hook observes Python ``subprocess.Popen`` launches and strict
``validate_program`` entries.  It never stores environment values or child
output.  Every event is appended under an advisory file lock so concurrently
instrumented descendants cannot splice NDJSON records together.
"""

from __future__ import annotations

import functools
import hashlib
import inspect
import json
import os
from pathlib import Path
import subprocess
import stat
import sys
import time
from typing import Any, Mapping

try:  # Foundation's supported CI platforms are POSIX; keep the failure clear.
    import fcntl
except ImportError:  # pragma: no cover - exercised only on unsupported hosts.
    fcntl = None  # type: ignore[assignment]


SCHEMA_VERSION = 1
EVENTS_ENV = "FOUNDATION_TELEMETRY_EVENTS"
INSTRUMENTATION_DIR_ENV = "FOUNDATION_TELEMETRY_INSTRUMENTATION_DIR"
RUN_ID_ENV = "FOUNDATION_TELEMETRY_RUN_ID"
GATE_LABEL_ENV = "FOUNDATION_TELEMETRY_GATE_LABEL"
TEST_ID_ENV = "FOUNDATION_TELEMETRY_TEST_ID"
FAILURE_MARKER_ENV = "FOUNDATION_TELEMETRY_FAILURE_MARKER"
EVENTS_DEV_ENV = "FOUNDATION_TELEMETRY_EVENTS_DEV"
EVENTS_INO_ENV = "FOUNDATION_TELEMETRY_EVENTS_INO"
FAILURE_MARKER_DEV_ENV = "FOUNDATION_TELEMETRY_FAILURE_MARKER_DEV"
FAILURE_MARKER_INO_ENV = "FOUNDATION_TELEMETRY_FAILURE_MARKER_INO"

_ORIGINAL_POPEN = subprocess.Popen
_INSTALLED = False
KNOWN_GIT_SUBCOMMANDS = {
    "add", "branch", "cat-file", "checkout", "clone", "commit", "config",
    "diff", "diff-tree", "init", "log", "ls-files", "ls-tree", "merge",
    "merge-base", "restore", "rev-list", "rev-parse", "show", "status",
    "switch", "update-index", "worktree",
}
KNOWN_FOUNDATIONCTL_SUBCOMMANDS = {
    "check", "render", "status", "next", "session-start", "sessions",
    "session-renew", "handoff", "message-send", "inbox", "lm-work-list",
    "lm-schedule", "lm-work-show", "lm-context", "lm-claim",
    "lm-intake-record", "lm-work-register", "lm-work-register-batch",
    "lm-claim-status", "lm-release", "lm-reservation-abandon",
    "lm-claim-abandon", "lm-operation-list", "lm-operation-reconcile",
    "lm-source-read", "lm-source-search", "lm-patch", "lm-run",
    "lm-formal-seal", "lm-formal-check", "record-artifact",
    "capture-living-mind-import", "record-living-mind-import", "record-import",
    "record-referee", "lm-work-adjudicate", "transition",
}
KNOWN_MARKER_REASONS = {
    "attach_event_append_failed", "current_test_update_failed",
    "instrumentation_path_mismatch", "later_strict_event_append_failed",
    "profiler_blind_spot_append_failed", "sitecustomize_attach_failed",
    "spawn_error_event_append_failed", "spawn_event_append_failed",
    "strict_event_append_failed", "strict_profile_event_append_failed",
    "test_report_build_failed", "test_report_write_failed",
    "test_telemetry_update_failed",
    "unknown_instrumentation_failure",
}


def original_popen() -> type[subprocess.Popen[Any]]:
    """Return the uninstrumented Popen class for observer-owned processes."""

    return _ORIGINAL_POPEN


def _write_all(descriptor: int, payload: bytes) -> None:
    view = memoryview(payload)
    while view:
        try:
            written = os.write(descriptor, view)
        except InterruptedError:
            continue
        if written <= 0:
            raise OSError("short append to telemetry event transcript")
        view = view[written:]


def _open_exact_append(
    path_text: str,
    *,
    expected_dev_text: str | None,
    expected_ino_text: str | None,
) -> int:
    """Open one parent-created regular file without following or waiting on it."""

    if expected_dev_text is None or expected_ino_text is None:
        raise OSError("telemetry append identity is absent")
    expected = (int(expected_dev_text), int(expected_ino_text))
    descriptor = os.open(
        path_text,
        os.O_WRONLY
        | os.O_APPEND
        | getattr(os, "O_NONBLOCK", 0)
        | getattr(os, "O_NOFOLLOW", 0),
    )
    try:
        metadata = os.fstat(descriptor)
        if not stat.S_ISREG(metadata.st_mode):
            raise OSError("telemetry append target is not regular")
        if (metadata.st_dev, metadata.st_ino) != expected:
            raise OSError("telemetry append identity changed")
        return descriptor
    except BaseException:
        os.close(descriptor)
        raise


def _lock_append_bounded(descriptor: int, payload: bytes) -> None:
    if len(payload) > 65536:
        raise OSError("telemetry record exceeds append bound")
    if fcntl is None:
        raise RuntimeError("Foundation telemetry requires POSIX fcntl.flock")
    deadline = time.monotonic() + 0.05
    while True:
        try:
            fcntl.flock(descriptor, fcntl.LOCK_EX | fcntl.LOCK_NB)
            break
        except BlockingIOError:
            if time.monotonic() >= deadline:
                raise OSError("telemetry append lock remained busy")
            time.sleep(0.001)
    try:
        _write_all(descriptor, payload)
    finally:
        fcntl.flock(descriptor, fcntl.LOCK_UN)


def _identity_digest(value: str) -> dict[str, Any]:
    encoded = os.fsencode(value)
    return {
        "bytes": len(encoded),
        "sha256": hashlib.sha256(encoded).hexdigest(),
        "raw_value_persisted": False,
    }


def append_event(kind: str, **payload: Any) -> None:
    """Append one complete NDJSON event, serializing writers with ``flock``."""

    event_path_text = os.environ.get(EVENTS_ENV)
    if not event_path_text:
        return
    if fcntl is None:
        raise RuntimeError("Foundation telemetry requires POSIX fcntl.flock")
    event = {
        "schema_version": SCHEMA_VERSION,
        "kind": kind,
        "time_ns": time.time_ns(),
        "monotonic_ns": time.monotonic_ns(),
        "pid": os.getpid(),
        "ppid": os.getppid(),
        "run_id_binding": _identity_digest(os.environ.get(RUN_ID_ENV, "unknown")),
        "gate_label_binding": _identity_digest(
            os.environ.get(GATE_LABEL_ENV, "unknown")
        ),
        "test_id_binding": _identity_digest(
            os.environ.get(TEST_ID_ENV, "__unattributed__")
        ),
        **payload,
    }
    encoded = (
        json.dumps(event, sort_keys=True, separators=(",", ":"), ensure_ascii=True)
        + "\n"
    ).encode("utf-8")
    descriptor = _open_exact_append(
        event_path_text,
        expected_dev_text=os.environ.get(EVENTS_DEV_ENV),
        expected_ino_text=os.environ.get(EVENTS_INO_ENV),
    )
    try:
        _lock_append_bounded(descriptor, encoded)
    finally:
        os.close(descriptor)


def mark_instrumentation_failure(reason: str) -> None:
    """Best-effort fixed-code disclosure that never replaces child behavior."""

    marker_text = os.environ.get(FAILURE_MARKER_ENV)
    if not marker_text:
        return
    safe_reason = (
        reason if reason in KNOWN_MARKER_REASONS else "unknown_instrumentation_failure"
    )
    encoded = (safe_reason + "\n").encode("ascii", errors="replace")
    try:
        descriptor = _open_exact_append(
            marker_text,
            expected_dev_text=os.environ.get(FAILURE_MARKER_DEV_ENV),
            expected_ino_text=os.environ.get(FAILURE_MARKER_INO_ENV),
        )
        try:
            _lock_append_bounded(descriptor, encoded)
        finally:
            os.close(descriptor)
    except BaseException:
        # There is nowhere safer to report. The parent additionally checks
        # attach events for every Python launch it knows should inherit hooks.
        pass


def _exact_text(value: Any) -> str | None:
    if type(value) is str:
        return value
    if type(value) is bytes:
        return os.fsdecode(value)
    return None


def _safe_argv_snapshot(raw_args: Any) -> list[str] | None:
    """Inspect only inert built-ins, after stdlib Popen consumed its arguments."""

    scalar = _exact_text(raw_args)
    if scalar is not None:
        return [scalar]
    if type(raw_args) not in (list, tuple):
        return None
    result: list[str] = []
    for item in raw_args:
        text = _exact_text(item)
        if text is None:
            return None
        result.append(text)
    return result


def argv_receipt(argv: list[str]) -> dict[str, Any]:
    """Describe argv shape without creating a low-entropy credential oracle."""

    return {
        "argc": len(argv),
        "values_classified_but_not_bound": True,
        "raw_values_persisted": False,
        "value_digests_persisted": False,
    }


def opaque_argv_receipt() -> dict[str, Any]:
    return {
        "argc": None,
        "values_classified_but_not_bound": False,
        "opaque_input_not_consumed_by_observer": True,
        "raw_values_persisted": False,
        "value_digests_persisted": False,
    }


def _first_non_option(values: list[str]) -> str | None:
    for value in values:
        if not value.startswith("-"):
            return value
    return None


def _python_script_index(argv: list[str]) -> int | None:
    index = 1
    while index < len(argv):
        value = argv[index]
        if value == "--":
            return index + 1 if index + 1 < len(argv) else None
        if value in {"-c", "-m"}:
            return None
        if value in {"-W", "-X"}:
            index += 2
            continue
        if value.startswith("-") and value != "-":
            index += 1
            continue
        return index
    return None


def classify_argv(
    argv: list[str],
    shell_form: bool,
    executable_override: str | None = None,
) -> dict[str, Any]:
    """Classify an exact argv without interpreting shell-form command text."""

    if shell_form:
        return {
            "executable": "shell",
            "is_python": False,
            "is_git": False,
            "git_subcommand": None,
            "is_foundationctl": False,
            "foundationctl_subcommand": None,
            "is_strict_check": False,
            "python_isolated": False,
        }

    executable_text = executable_override if executable_override is not None else (
        argv[0] if argv else ""
    )
    basename = os.path.basename(executable_text)
    is_git = basename == "git"
    raw_git_subcommand = _first_non_option(argv[1:]) if is_git else None
    git_subcommand = (
        raw_git_subcommand
        if raw_git_subcommand in KNOWN_GIT_SUBCOMMANDS
        else ("<other>" if raw_git_subcommand is not None else None)
    )
    is_python = basename.startswith("python")
    ctl_index: int | None = 0 if basename == "foundationctl" else None
    if is_python:
        script_index = _python_script_index(argv)
        if script_index is not None and os.path.basename(argv[script_index]) == "foundationctl":
            ctl_index = script_index
    is_foundationctl = ctl_index is not None
    ctl_tail = argv[ctl_index + 1 :] if ctl_index is not None else []
    raw_ctl_subcommand = _first_non_option(ctl_tail) if is_foundationctl else None
    ctl_subcommand = (
        raw_ctl_subcommand
        if raw_ctl_subcommand in KNOWN_FOUNDATIONCTL_SUBCOMMANDS
        else ("<other>" if raw_ctl_subcommand is not None else None)
    )
    python_isolated = is_python and any(
        option in argv[1 : (_python_script_index(argv) or len(argv))]
        for option in ("-E", "-I")
    )
    return {
        "executable": (
            "git" if is_git else "foundationctl" if is_foundationctl else "python" if is_python else "<other>"
        ),
        "is_python": is_python,
        "is_git": is_git,
        "git_subcommand": git_subcommand,
        "is_foundationctl": is_foundationctl,
        "foundationctl_subcommand": ctl_subcommand,
        "is_strict_check": (
            is_foundationctl and ctl_subcommand == "check" and "--strict" in ctl_tail
        ),
        "python_isolated": python_isolated,
    }


def cwd_receipt(value: Any) -> dict[str, Any]:
    if value is None:
        return {"kind": "inherited", "raw_value_persisted": False}
    text = _exact_text(value)
    if text is None:
        return {
            "kind": "opaque",
            "observer_did_not_invoke_path_protocol": True,
            "raw_value_persisted": False,
        }
    encoded = os.fsencode(text)
    return {
        "kind": "explicit",
        "value_binding_persisted": False,
        "raw_value_persisted": False,
    }


def _environment_text(
    environment: Mapping[Any, Any], key: str
) -> tuple[str | None, bool]:
    if type(environment) not in (dict, type(os.environ)):
        return None, False
    for candidate in (key, os.fsencode(key)):
        try:
            value = environment.get(candidate)
        except BaseException:
            return None, False
        if value is not None:
            text = _exact_text(value)
            return text, text is not None
    return None, True


def _propagation_state(
    child_env: Any,
    *,
    python_isolated: bool,
) -> tuple[bool, str | None]:
    environment: Mapping[Any, Any] = os.environ if child_env is None else child_env
    event_path, event_known = _environment_text(environment, EVENTS_ENV)
    instrumentation_dir, directory_known = _environment_text(
        environment, INSTRUMENTATION_DIR_ENV
    )
    pythonpath, pythonpath_known = _environment_text(environment, "PYTHONPATH")
    if not (event_known and directory_known and pythonpath_known):
        return False, "environment_mapping_not_safely_inspected"
    pythonpath = pythonpath or ""
    path_parts = pythonpath.split(os.pathsep) if pythonpath else []
    if python_isolated:
        return False, "python_ignores_environment_or_user_paths"
    if not event_path:
        return False, "telemetry_event_path_not_propagated"
    parent_event_path = os.environ.get(EVENTS_ENV)
    if parent_event_path and event_path != parent_event_path:
        return False, "telemetry_event_stream_redirected"
    if not instrumentation_dir or instrumentation_dir not in path_parts:
        return False, "instrumentation_directory_not_on_pythonpath"
    return True, None


def install_subprocess_hook() -> None:
    """Install a Popen-compatible observing subclass exactly once."""

    global _INSTALLED
    if _INSTALLED or getattr(subprocess.Popen, "_foundation_telemetry_hook", False):
        _INSTALLED = True
        return

    class TelemetryPopen(_ORIGINAL_POPEN):  # type: ignore[misc]
        _foundation_telemetry_hook = True

        @functools.wraps(_ORIGINAL_POPEN.__init__)
        def __init__(self, *popenargs: Any, **kwargs: Any) -> None:
            # Merely retain references before spawning. Invoking an arbitrary
            # iterable, Mapping, PathLike, __str__, or __bool__ here can consume
            # or mutate legal Popen inputs and is therefore forbidden.
            raw_args = kwargs["args"] if "args" in kwargs else (
                popenargs[0] if popenargs else None
            )
            raw_env = kwargs["env"] if "env" in kwargs else None
            raw_cwd = kwargs["cwd"] if "cwd" in kwargs else None
            raw_shell = kwargs["shell"] if "shell" in kwargs else False
            raw_executable = kwargs["executable"] if "executable" in kwargs else None
            spawn_error: BaseException | None = None
            try:
                super().__init__(*popenargs, **kwargs)
            except BaseException as exc:
                spawn_error = exc

            argv = _safe_argv_snapshot(raw_args)
            observation_blind_spots: list[str] = []
            if argv is None:
                argv_metadata = opaque_argv_receipt()
                observation_blind_spots.append("opaque_argv_not_inspected")
                classification = classify_argv([], False)
            else:
                argv_metadata = argv_receipt(argv)
                if type(raw_shell) is bool:
                    shell_form = raw_shell
                else:
                    shell_form = False
                    observation_blind_spots.append("opaque_shell_flag_not_inspected")
                if raw_executable is None:
                    executable_override = None
                else:
                    executable_override = _exact_text(raw_executable)
                    if executable_override is None:
                        observation_blind_spots.append(
                            "opaque_executable_override_not_inspected"
                        )
                classification = classify_argv(
                    argv, shell_form, executable_override
                )
                if shell_form:
                    observation_blind_spots.append(
                        "shell_execution_not_decomposed"
                    )
            cwd_metadata = cwd_receipt(raw_cwd)
            if cwd_metadata["kind"] == "opaque":
                observation_blind_spots.append("opaque_cwd_not_inspected")
            child_env = raw_env
            propagated, propagation_blind_spot = _propagation_state(
                child_env,
                python_isolated=bool(classification["python_isolated"]),
            )
            if propagation_blind_spot == "environment_mapping_not_safely_inspected":
                observation_blind_spots.append(propagation_blind_spot)

            if spawn_error is not None:
                try:
                    append_event(
                        "subprocess_spawn_error",
                        argv=argv_metadata,
                        shell_form=(raw_shell if type(raw_shell) is bool else None),
                        cwd=cwd_metadata,
                        error_type=(
                            type(spawn_error).__name__
                            if type(spawn_error).__name__
                            in {
                                "FileNotFoundError", "PermissionError", "OSError",
                                "TypeError", "ValueError", "IndexError",
                            }
                            else "<other>"
                        ),
                        instrumentation_propagated=propagated,
                        instrumentation_blind_spot=propagation_blind_spot,
                        observation_blind_spots=observation_blind_spots,
                        **classification,
                    )
                except BaseException:
                    mark_instrumentation_failure("spawn_error_event_append_failed")
                raise spawn_error.with_traceback(spawn_error.__traceback__)
            try:
                append_event(
                    "subprocess_spawn",
                    argv=argv_metadata,
                    shell_form=(raw_shell if type(raw_shell) is bool else None),
                    cwd=cwd_metadata,
                    child_pid=self.pid,
                    instrumentation_propagated=propagated,
                    instrumentation_blind_spot=propagation_blind_spot,
                    observation_blind_spots=observation_blind_spots,
                    **classification,
                )
            except BaseException:
                mark_instrumentation_failure("spawn_event_append_failed")

    TelemetryPopen.__name__ = "Popen"
    TelemetryPopen.__qualname__ = "Popen"
    subprocess.Popen = TelemetryPopen  # type: ignore[assignment]
    _INSTALLED = True


def wrap_validate_program(module: Any) -> bool:
    """Count direct strict validator entries in an imported foundationctl module."""

    original = getattr(module, "validate_program", None)
    if not callable(original) or getattr(original, "_foundation_telemetry_hook", False):
        return False
    signature = inspect.signature(original)

    @functools.wraps(original)
    def observed_validate_program(*args: Any, **kwargs: Any) -> Any:
        bound = signature.bind_partial(*args, **kwargs)
        if bool(bound.arguments.get("strict", False)):
            try:
                append_event("strict_validation_in_process")
            except BaseException:
                mark_instrumentation_failure("strict_event_append_failed")
        return original(*args, **kwargs)

    observed_validate_program._foundation_telemetry_hook = True  # type: ignore[attr-defined]
    module.validate_program = observed_validate_program
    return True


def install_strict_call_profiler() -> bool:
    """Count the CLI's strict entry, then immediately remove profiler overhead."""

    if sys.getprofile() is not None:
        try:
            append_event(
                "instrumentation_blind_spot",
                reason="preexisting_sys_profile_not_replaced",
            )
        except BaseException:
            mark_instrumentation_failure("profiler_blind_spot_append_failed")
        return False

    installed_at = time.monotonic_ns()

    def profile(frame: Any, event: str, _arg: Any) -> Any:
        if (
            event == "call"
            and frame.f_code.co_name == "observed_validate_program"
            and Path(frame.f_code.co_filename).resolve() == Path(__file__).resolve()
        ):
            # The in-process wrapper owns this entry and logs it exactly once.
            sys.setprofile(None)
            return None
        if (
            event == "call"
            and frame.f_code.co_name == "validate_program"
            and Path(frame.f_code.co_filename).name == "foundationctl"
            and bool(frame.f_locals.get("strict", False))
        ):
            sys.setprofile(None)
            original = frame.f_globals.get("validate_program")
            if callable(original) and not getattr(
                original, "_foundation_telemetry_hook", False
            ):
                signature = inspect.signature(original)

                @functools.wraps(original)
                def later_validate_program(*args: Any, **kwargs: Any) -> Any:
                    bound = signature.bind_partial(*args, **kwargs)
                    if bool(bound.arguments.get("strict", False)):
                        try:
                            append_event(
                                "strict_validation_in_process",
                                profiler_active_nanoseconds=0,
                                profiler_removed_after_entry=True,
                            )
                        except BaseException:
                            mark_instrumentation_failure(
                                "later_strict_event_append_failed"
                            )
                    return original(*args, **kwargs)

                later_validate_program._foundation_telemetry_hook = True  # type: ignore[attr-defined]
                frame.f_globals["validate_program"] = later_validate_program
            try:
                append_event(
                    "strict_validation_in_process",
                    profiler_active_nanoseconds=time.monotonic_ns() - installed_at,
                    profiler_removed_after_entry=True,
                )
            except BaseException:
                mark_instrumentation_failure("strict_profile_event_append_failed")
        return profile

    sys.setprofile(profile)
    return True

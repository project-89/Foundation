"""Attach Foundation telemetry only inside an explicitly measured process tree."""

from __future__ import annotations

import importlib.machinery
import os
from pathlib import Path
import sys


def _run_preexisting_sitecustomize() -> None:
    """Execute the displaced sitecustomize under its original module identity."""

    instrumentation_dir = Path(__file__).resolve().parent
    search_path = [
        value
        for value in sys.path
        if Path(value or os.getcwd()).resolve() != instrumentation_dir
    ]
    spec = importlib.machinery.PathFinder.find_spec("sitecustomize", search_path)
    if spec is None or spec.origin in (None, "built-in", "frozen"):
        return
    origin = Path(spec.origin).resolve()
    if origin == Path(__file__).resolve():
        return
    get_code = getattr(spec.loader, "get_code", None)
    if not callable(get_code):
        raise ImportError(
            "pre-existing sitecustomize loader cannot be chained without shadowing"
        )
    code = get_code("sitecustomize")
    if code is None:
        raise ImportError("pre-existing sitecustomize loader returned no code")
    saved = {
        "__file__": globals().get("__file__"),
        "__loader__": globals().get("__loader__"),
        "__package__": globals().get("__package__"),
        "__spec__": globals().get("__spec__"),
    }
    try:
        globals()["__file__"] = str(origin)
        globals()["__loader__"] = spec.loader
        globals()["__package__"] = spec.parent
        globals()["__spec__"] = spec
        exec(code, globals(), globals())
    finally:
        globals().update(saved)


_run_preexisting_sitecustomize()

# The chained module may deliberately alter or delete globals; rebind the few
# names the instrumentation attachment itself relies on.
import os
from pathlib import Path
import sys


if os.environ.get("FOUNDATION_TELEMETRY_EVENTS"):
    expected = os.environ.get("FOUNDATION_TELEMETRY_INSTRUMENTATION_DIR")
    actual = str(Path(__file__).resolve().parent)
    if not expected or str(Path(expected).resolve()) != actual:
        try:
            from foundation_measure_hooks import mark_instrumentation_failure

            mark_instrumentation_failure("instrumentation_path_mismatch")
        except BaseException:
            pass
    else:
        try:
            from foundation_measure_hooks import (
                append_event,
                install_strict_call_profiler,
                install_subprocess_hook,
                mark_instrumentation_failure,
            )

            install_subprocess_hook()
            test_root = os.environ.pop("FOUNDATION_TELEMETRY_TEST_ROOT", None) == "1"
            test_owner = os.environ.get("FOUNDATION_TELEMETRY_TEST_OWNER_PID")
            if test_root:
                os.environ["FOUNDATION_TELEMETRY_TEST_OWNER_PID"] = str(os.getpid())
                test_owner = str(os.getpid())
            if (
                os.environ.get("FOUNDATION_TELEMETRY_TEST_SUITE")
                and test_owner == str(os.getpid())
            ):
                from measure_foundation_tests import install_attached_test_telemetry

                install_attached_test_telemetry()
            profiler_installed = False
            if any(Path(arg).name == "foundationctl" for arg in sys.argv):
                profiler_installed = install_strict_call_profiler()
            try:
                append_event(
                    "python_instrumentation_attached",
                    profiler_installed=profiler_installed,
                )
            except BaseException:
                mark_instrumentation_failure("attach_event_append_failed")
        except BaseException:
            try:
                from foundation_measure_hooks import mark_instrumentation_failure

                mark_instrumentation_failure("sitecustomize_attach_failed")
            except BaseException:
                pass

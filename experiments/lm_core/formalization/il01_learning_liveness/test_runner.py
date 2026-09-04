#!/usr/bin/env python3
"""Stdlib fake-process tests only. Never invoke Lean/Lake or begin a real attempt."""
import contextlib
import errno
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock

SPEC = importlib.util.spec_from_file_location("il01_runner_under_test", Path(__file__).with_name("run_focused.py"))
R = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(R)
PRODUCTION_BUDGET = R.BUDGET_SECONDS
PRODUCTION_LIMIT = R.MAX_INVOCATIONS


class RunnerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="il01-fake-runner-")
        self.root = Path(self.temp.name).resolve()
        self.base = self.root / R.RELATIVE_BASE
        self.base.mkdir(parents=True)
        self.write("Foundation/Existing.lean", b"-- inherited fake source; never compiled\n")
        for relative in R.CONTROL_SHA256:
            self.write(relative, ("fixture " + relative + "\n").encode())
        for relative in R.INSTRUMENTS + R.HYPOTHESES:
            self.write(relative, ("fixture " + relative + "\n").encode())
        self.git("init", "-q")
        self.git("add", ".")
        self.git("-c", "user.name=IL01 Fake Test", "-c", "user.email=il01-test@invalid", "commit", "-qm", "fixture")
        tree = self.git("rev-parse", "HEAD:Foundation").decode().strip()
        controls = {p: R.sha256((self.root / p).read_bytes()) for p in R.CONTROL_SHA256}
        self.constants = mock.patch.multiple(R, FOUNDATION_TREE=tree, CONTROL_SHA256=controls,
                                             BUDGET_SECONDS=30, MAX_INVOCATIONS=4)
        self.constants.start()
        self.runner = R.Runner(self.root)
        self.command = mock.patch.object(self.runner, "command", side_effect=self.fake_command)
        self.command.start()

    def tearDown(self):
        self.command.stop()
        self.constants.stop()
        self.temp.cleanup()

    def write(self, relative, data):
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)
        return path

    def git(self, *args):
        return subprocess.check_output(["git", *args], cwd=self.root, stderr=subprocess.STDOUT)

    def fake_command(self, mode, folder):
        return [sys.executable, "-P", "-B", "-S", "-c",
                "import sys; print('fake stdout', flush=True); print('fake stderr', file=sys.stderr, flush=True)"]

    def start(self):
        self.assertEqual(self.runner.run("begin"), 0)
        self.write(R.OWNER, b"-- fake owner fixture; never compiled\n")

    def records(self):
        return [json.loads(p.read_text()) for p in sorted(self.runner.attempt.glob("invocations/*/record.json"))]

    def test_production_limits_and_exact_commands(self):
        self.assertEqual((PRODUCTION_BUDGET, PRODUCTION_LIMIT), (7200, 72))
        self.assertEqual(R.MODES, ("begin", "build", "audit", "check"))
        folder = self.base / "attempt/invocations/001"
        prefix = ["lake", "-f", "lakefile.toml", "-R", "--rehash", "--no-cache"]
        self.assertEqual(R.Runner.command(self.runner, "build", folder), prefix + ["build", R.MODULE])
        self.assertEqual(R.Runner.command(self.runner, "audit", folder), prefix + ["env", "lean", "--run",
                         str((folder / "combined_audit.lean").relative_to(self.root))])

    def test_missing_begin_rejected(self):
        with self.assertRaisesRegex(R.Rejected, "Missing immutable"):
            self.runner.run("build")
        self.assertFalse(self.runner.attempt.exists())

    def test_begin_is_readonly_once_and_before_edit(self):
        self.start()
        begin, digest = self.runner.load_begin()
        self.assertEqual(begin["deadline_wall_ns"] - begin["start_wall_ns"], 30_000_000_000)
        self.assertEqual(digest, R.sha256((self.runner.attempt / "begin.json").read_bytes()))
        self.assertFalse((self.runner.attempt / "begin.json").stat().st_mode & 0o222)
        with self.assertRaisesRegex(R.Rejected, "already exists"):
            self.runner.run("begin")

    def test_existing_owner_rejects_begin(self):
        self.write(R.OWNER, b"premature fake source")
        with self.assertRaisesRegex(R.Rejected, "precede"):
            self.runner.run("begin")
        self.assertFalse(self.runner.attempt.exists())

    def test_uncommitted_instrument_rejects_begin(self):
        self.write(R.INSTRUMENTS[0], b"changed fixture")
        with self.assertRaisesRegex(R.Rejected, "Uncommitted"):
            self.runner.run("begin")

    def test_rewritten_begin_rejected(self):
        self.start()
        path = self.runner.attempt / "begin.json"
        record = json.loads(path.read_text())
        record["start_wall_ns"] += 1
        path.chmod(0o644)
        path.write_bytes(R.canonical(record))
        path.chmod(0o444)
        with self.assertRaisesRegex(R.Rejected, "seal mismatch"):
            self.runner.run("build")
        self.assertEqual(self.records(), [])

    def test_missing_start_seal_rejected(self):
        self.start()
        (self.runner.attempt / "begin.sha256").unlink()
        with self.assertRaises(OSError):
            self.runner.run("audit")

    def test_rewritten_start_and_seal_fail_original_anchor(self):
        self.start()
        path = self.runner.attempt / "begin.json"
        record = json.loads(path.read_text())
        record["start_wall_ns"] += 1
        record["deadline_wall_ns"] += 1
        path.chmod(0o644)
        path.write_bytes(R.canonical(record))
        path.chmod(0o444)
        seal_path = path.with_suffix(".sha256")
        seal_path.chmod(0o644)
        seal_path.write_text(R.sha256(path.read_bytes()) + "\n")
        seal_path.chmod(0o444)
        with self.assertRaisesRegex(R.Rejected, "anchor mismatch"):
            self.runner.run("build")

    def test_remaining_start_anchor_blocks_reset(self):
        self.start()
        for path in self.runner.attempt.iterdir():
            path.unlink()
        self.runner.attempt.rmdir()
        (self.root / R.OWNER).unlink()
        with self.assertRaisesRegex(R.Rejected, "already exists"):
            self.runner.run("begin")

    def test_two_call_check_and_combined_artifact(self):
        self.start()
        begin_bytes = (self.runner.attempt / "begin.json").read_bytes()
        self.assertEqual(self.runner.run("check"), 0)
        records = self.records()
        self.assertEqual([r["mode"] for r in records], ["build", "audit"])
        self.assertEqual([r["invocation_cost"] for r in records], [1, 1])
        self.assertEqual([r["invocation_number"] for r in records], [1, 2])
        self.assertEqual([r["status"] for r in records], ["finished", "finished"])
        folder = self.runner.attempt / "invocations/002"
        combined = (self.base / "axiom_audit.lean").read_bytes() + b"\n" + (self.base / "expected_contract.lean").read_bytes()
        self.assertEqual((folder / "combined_audit.lean").read_bytes(), combined)
        self.assertEqual(records[1]["audit_artifact"]["combined_audit_sha256"], R.sha256(combined))
        self.assertEqual((self.runner.attempt / "begin.json").read_bytes(), begin_bytes)
        for number, record in enumerate(records, 1):
            output = (self.runner.attempt / f"invocations/{number:03d}/raw.log").read_bytes()
            self.assertIn(b"fake stdout", output)
            self.assertIn(b"fake stderr", output)
            self.assertEqual(record["raw_output_sha256"], R.sha256(output))
            self.assertEqual((self.runner.attempt / f"invocations/{number:03d}/source" / R.OWNER).read_bytes(),
                             (self.root / R.OWNER).read_bytes())

    def test_check_preflights_two_remaining_calls(self):
        with mock.patch.object(R, "MAX_INVOCATIONS", 2):
            self.start()
            self.assertEqual(self.runner.run("build"), 0)
            with self.assertRaisesRegex(R.Rejected, "needed=2"):
                self.runner.run("check")
            self.assertEqual(len(self.records()), 1)
            self.assertEqual(self.runner.run("audit"), 0)
            with self.assertRaisesRegex(R.Rejected, "budget exhausted"):
                self.runner.run("build")
            self.assertEqual(len(self.records()), 2)

    def test_check_failfast_only_charges_started_build(self):
        self.start()
        self.runner.command.side_effect = lambda *_: [sys.executable, "-B", "-S", "-c", "raise SystemExit(7)"]
        self.assertEqual(self.runner.run("check"), 7)
        self.assertEqual([r["mode"] for r in self.records()], ["build"])

    def test_second_check_child_uses_original_deadline(self):
        self.runner.command.side_effect = lambda mode, _: [sys.executable, "-B", "-S", "-c",
            "import time; time.sleep(0.12)" if mode == "build" else "import time; time.sleep(10)"]
        with mock.patch.object(R, "BUDGET_SECONDS", 0.4):
            self.start()
            self.assertEqual(self.runner.run("check"), 124)
            records = self.records()
            self.assertEqual([r["status"] for r in records], ["finished", "timed_out"])
            self.assertEqual(records[0]["original_deadline_wall_ns"], records[1]["original_deadline_wall_ns"])
            self.assertEqual(records[0]["begin_sha256"], records[1]["begin_sha256"])

    def test_expired_attempt_rejected_before_call(self):
        with mock.patch.object(R, "BUDGET_SECONDS", 0.01):
            self.start()
            time.sleep(0.02)
            with self.assertRaisesRegex(R.Rejected, "budget exhausted"):
                self.runner.run("build")
        self.assertEqual(self.records(), [])

    def test_deadline_kills_process_group(self):
        sentinel = self.root / "grandchild-survived"
        grandchild = f"import time,pathlib; time.sleep(0.7); pathlib.Path({str(sentinel)!r}).write_text('bad')"
        code = f"import subprocess,sys,time; subprocess.Popen([sys.executable,'-B','-S','-c',{grandchild!r}]); print('child ready',flush=True); time.sleep(10)"
        self.runner.command.side_effect = lambda *_: [sys.executable, "-B", "-S", "-c", code]
        with mock.patch.object(R, "BUDGET_SECONDS", 0.25):
            self.start()
            self.assertEqual(self.runner.run("build"), 124)
            self.assertEqual(self.records()[0]["status"], "timed_out")
        time.sleep(0.8)
        self.assertFalse(sentinel.exists(), "deadline must kill descendants, not just the parent")

    def io_failure_has_no_orphan(self, kind):
        self.start()
        sentinel = self.root / "io-error-grandchild-survived"
        grandchild = f"import time,pathlib; time.sleep(0.6); pathlib.Path({str(sentinel)!r}).write_text('bad')"
        code = f"import subprocess,sys,time; subprocess.Popen([sys.executable,'-B','-S','-c',{grandchild!r}]); print('IOFAIL_READY',flush=True); time.sleep(10)"
        self.runner.command.side_effect = lambda *_: [sys.executable, "-B", "-S", "-c", code]
        original_open, original_popen = Path.open, subprocess.Popen
        original_stdout = sys.stdout
        started = []

        class FailingBuffer:
            def write(self, _):
                raise BrokenPipeError(errno.EPIPE, "fake forwarded stdout closed")

            def flush(self):
                pass

        class ForwardedStdout:
            buffer = FailingBuffer()

            def write(self, value):
                return original_stdout.write(value)

            def flush(self):
                original_stdout.flush()

        class FailingRawLog:
            def __init__(self, stream):
                self.stream = stream

            def __enter__(self):
                return self

            def __exit__(self, *_):
                self.stream.close()

            def write(self, _):
                raise OSError(errno.ENOSPC, "fake raw-log disk full")

            def flush(self):
                self.stream.flush()

        def open_file(path, mode="r", *args, **kwargs):
            stream = original_open(path, mode, *args, **kwargs)
            if kind == "raw" and path.name == "raw.log" and mode == "xb":
                return FailingRawLog(stream)
            return stream

        def spawn(argv, *args, **kwargs):
            process = original_popen(argv, *args, **kwargs)
            if argv[0] == sys.executable:
                started.append(process)
            return process

        with mock.patch.object(Path, "open", open_file), mock.patch.object(R.subprocess, "Popen", spawn):
            with mock.patch.object(R.sys, "stdout", ForwardedStdout() if kind == "stdout" else original_stdout):
                self.assertEqual(self.runner.run("build"), 126)
        self.assertEqual(len(started), 1)
        self.assertIsNotNone(started[0].returncode, "started parent must be reaped")
        record = self.records()[0]
        self.assertEqual((record["status"], record["invocation_cost"]), ("io_failed", 1))
        self.assertIn("io_error", record)
        self.assertNotIn("spawn_error", record)
        self.assertEqual(self.runner.used(self.runner.load_begin()[1]), 1)
        time.sleep(0.7)
        self.assertFalse(sentinel.exists(), "I/O failure must kill delayed descendants")

    def test_raw_log_enospc_kills_and_reaps_group(self):
        self.io_failure_has_no_orphan("raw")

    def test_forwarded_stdout_broken_pipe_kills_and_reaps_group(self):
        self.io_failure_has_no_orphan("stdout")

    def test_concurrent_runner_rejected(self):
        self.start()
        marker = self.root / "fake-running"
        code = f"import pathlib,time; pathlib.Path({str(marker)!r}).write_text('ready'); time.sleep(0.4)"
        self.runner.command.side_effect = lambda *_: [sys.executable, "-B", "-S", "-c", code]
        result = []
        worker = threading.Thread(target=lambda: result.append(self.runner.run("build")))
        worker.start()
        try:
            deadline = time.monotonic() + 2
            while not marker.exists() and time.monotonic() < deadline:
                time.sleep(0.01)
            self.assertTrue(marker.exists())
            with self.assertRaisesRegex(R.Rejected, "Concurrent"):
                R.Runner(self.root).run("build")
        finally:
            worker.join(timeout=3)
        self.assertEqual(result, [0])
        self.assertEqual(len(self.records()), 1)

    def test_inherited_drift_and_extra_source_rejected(self):
        self.start()
        path = self.root / "Foundation/Existing.lean"
        original = path.read_bytes()
        path.write_bytes(b"changed inherited fixture")
        with self.assertRaisesRegex(R.Rejected, "Inherited source drift"):
            self.runner.run("build")
        path.write_bytes(original)
        self.write("Foundation/Unexpected.lean", b"ungranted fixture")
        with self.assertRaisesRegex(R.Rejected, "inventory drift"):
            self.runner.run("build")

    def test_instrument_drift_before_call_rejected(self):
        self.start()
        self.write(R.INSTRUMENTS[0], b"changed fixture")
        with self.assertRaisesRegex(R.Rejected, "Frozen"):
            self.runner.run("build")
        self.assertEqual(self.records(), [])

    def test_source_drift_during_call_fails(self):
        self.start()
        code = f"import pathlib,time; pathlib.Path({str(self.root / R.OWNER)!r}).write_text('changed fixture'); time.sleep(0.3)"
        self.runner.command.side_effect = lambda *_: [sys.executable, "-B", "-S", "-c", code]
        self.assertEqual(self.runner.run("build"), 125)
        self.assertEqual(self.records()[0]["status"], "input_drift")

    def test_instrument_edit_and_restore_during_call_fails(self):
        self.start()
        path = self.root / R.INSTRUMENTS[0]
        code = f"import pathlib,time; p=pathlib.Path({str(path)!r}); b=p.read_bytes(); p.write_bytes(b'changed'); p.write_bytes(b); time.sleep(0.2)"
        self.runner.command.side_effect = lambda *_: [sys.executable, "-B", "-S", "-c", code]
        self.assertEqual(self.runner.run("audit"), 125)
        self.assertEqual(self.records()[0]["status"], "input_drift")

    def test_unfinished_call_cannot_be_reused(self):
        self.start()
        folder = self.runner.attempt / "invocations/001"
        folder.mkdir(parents=True)
        (folder / "running.json").write_text('{}\n')
        with self.assertRaises(OSError):
            self.runner.run("build")

    def test_retained_output_rewrite_rejected(self):
        self.start()
        self.assertEqual(self.runner.run("build"), 0)
        raw = self.runner.attempt / "invocations/001/raw.log"
        raw.chmod(0o644)
        raw.write_bytes(b"rewritten output")
        raw.chmod(0o444)
        with self.assertRaisesRegex(R.Rejected, "snapshot drift"):
            self.runner.run("build")
        self.assertEqual(len(self.records()), 1)

    def test_spawn_failure_is_retained_and_charged(self):
        self.start()
        self.runner.command.side_effect = lambda *_: [str(self.root / "missing-fake-executable")]
        self.assertEqual(self.runner.run("build"), 127)
        record = self.records()[0]
        self.assertEqual((record["status"], record["invocation_cost"]), ("spawn_failed", 1))
        self.assertEqual(self.runner.used(self.runner.load_begin()[1]), 1)

    def test_bad_modes_and_arbitrary_cost_argv_rejected(self):
        with self.assertRaisesRegex(R.Rejected, "Unknown"):
            self.runner.run("anything")
        for argv in (["anything"], ["build", "--cost", "0"], ["build", "echo", "bypass"]):
            with contextlib.redirect_stderr(io.StringIO()), self.assertRaises(SystemExit) as raised:
                R.main(argv)
            self.assertEqual(raised.exception.code, 2)
        self.assertFalse(self.runner.attempt.exists())


if __name__ == "__main__":
    if len(sys.argv) != 1:
        raise SystemExit("test_runner.py accepts no arguments")
    result = unittest.TextTestRunner(verbosity=2).run(unittest.defaultTestLoader.loadTestsFromTestCase(RunnerTests))
    if result.wasSuccessful():
        print(f"IL01_RUNNER_FAKE_TESTS_OK tests={result.testsRun}", flush=True)
    raise SystemExit(0 if result.wasSuccessful() else 1)

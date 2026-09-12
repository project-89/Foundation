"""Focused synthetic process tests; no Lean, learner or transformer execution."""
import contextlib
import errno
import io
import json
import os
from pathlib import Path
import signal
import stat
import subprocess
import sys
import tempfile
import time
import unittest
from unittest.mock import Mock, call, patch

from experiments.lm_core.substrate_hybrid.sh06_translation import process_control as P
from experiments.lm_core.substrate_hybrid.sh06_translation import test_translation as H


def absent():
    return ProcessLookupError(errno.ESRCH, "no such group")


def denied():
    return PermissionError(errno.EPERM, "cannot signal group")


class GroupControlTests(unittest.TestCase):
    def process(self, code=0):
        value = Mock(pid=123456, returncode=code)
        value.wait.return_value = code
        return value

    def test_probe_only_esrch_is_absence(self):
        for effect, expected in ((None, True), (absent(), False)):
            with self.subTest(effect=effect), patch.object(P.os, "killpg", side_effect=effect):
                self.assertIs(P.group_present(123456), expected)
        for error in (denied(), OSError(errno.EINVAL, "bad signal")):
            with self.subTest(error=error), patch.object(P.os, "killpg", side_effect=error):
                with self.assertRaises(OSError):
                    P.group_present(123456)

    def test_absence_skips_signal_but_reaps_leader(self):
        process = self.process(7)
        with patch.object(P.os, "killpg", side_effect=absent()) as kill:
            self.assertEqual(P.stop_group(process), 7)
        self.assertEqual(kill.call_args_list, [call(process.pid, 0), call(process.pid, 0)])
        process.wait.assert_called_once()
        self.assertGreater(process.wait.call_args.kwargs["timeout"], 0)
        self.assertLessEqual(process.wait.call_args.kwargs["timeout"], 10)

    def test_existing_group_is_killed_once_even_if_leader_exited(self):
        process = self.process()
        with patch.object(P.os, "killpg", side_effect=[None, None, absent()]) as kill:
            self.assertEqual(P.stop_group(process), 0)
        self.assertEqual(kill.call_args_list,
                         [call(process.pid, 0), call(process.pid, signal.SIGKILL),
                          call(process.pid, 0)])

    def test_esrch_signal_race_still_requires_reaping_and_absence(self):
        process = self.process()
        with patch.object(P.os, "killpg", side_effect=[None, absent(), absent()]):
            self.assertEqual(P.stop_group(process), 0)
        process.wait.assert_called_once()

    def test_eperm_followed_by_proven_absence_and_reap_can_finish(self):
        process = self.process(-signal.SIGKILL)
        with patch.object(P.os, "killpg", side_effect=[None, denied(), absent(), absent()]):
            self.assertEqual(P.stop_group(process), -signal.SIGKILL)
        process.wait.assert_called_once()

    def test_eperm_followed_by_present_or_unknown_stays_failure(self):
        for second_probe in (None, denied()):
            process = self.process()
            with self.subTest(second_probe=second_probe), patch.object(
                    P.os, "killpg", side_effect=[None, denied(), second_probe]):
                with self.assertRaises(PermissionError):
                    P.stop_group(process)
            process.wait.assert_not_called()

    def test_probe_permission_error_does_not_signal_or_claim_absence(self):
        process = self.process()
        with patch.object(P.os, "killpg", side_effect=denied()) as kill:
            with self.assertRaises(PermissionError):
                P.stop_group(process)
        kill.assert_called_once_with(process.pid, 0)
        process.wait.assert_not_called()

    def test_reaping_failure_is_not_absence_success(self):
        process = self.process()
        process.wait.side_effect = subprocess.TimeoutExpired("fixture", 10)
        with patch.object(P.os, "killpg", side_effect=absent()):
            with self.assertRaises(subprocess.TimeoutExpired):
                P.stop_group(process)

    def test_persistent_group_exhausts_shared_budget(self):
        process = self.process()
        with patch.object(P.os, "killpg", return_value=None), patch.object(
                P.time, "monotonic", side_effect=[0, 0, 11]):
            with self.assertRaisesRegex(RuntimeError, "did not quiesce"):
                P.stop_group(process)
        self.assertEqual(process.wait.call_args.kwargs["timeout"], 10)


class ChildIntegrationTests(unittest.TestCase):
    def setUp(self):
        # Preserve these small, synthetic fixtures in this native run's TMPDIR.
        self.output = Path(tempfile.mkdtemp(prefix="sh06-process-check-"))

    def run_child(self, source, timeout=3):
        with contextlib.redirect_stdout(io.StringIO()):
            return H.child([sys.executable, "-I", "-B", "-c", source], Path.cwd(),
                           self.output, "fixture", dict(os.environ),
                           time.monotonic() + 15, timeout)

    def receipt(self):
        return json.loads((self.output / "fixture.json").read_bytes())

    def assert_sealed(self):
        for suffix in (".stdout", ".stderr", ".json"):
            self.assertEqual(stat.S_IMODE((self.output / ("fixture" + suffix)).stat().st_mode),
                             0o444)
        self.assertFalse((self.output / "fixture.unsealed.json").exists())

    def test_normal_exit_has_sealed_success_receipt(self):
        self.assertEqual(self.run_child("print('ok')"), b"ok\n")
        record = self.receipt()
        self.assertEqual(record["exit"], 0)
        self.assertIsNone(record["stop"])
        self.assert_sealed()

    def test_nonzero_exit_is_preserved_failure(self):
        with self.assertRaisesRegex(RuntimeError, "fixture failed"):
            self.run_child("raise SystemExit(7)")
        self.assertEqual(self.receipt()["exit"], 7)
        self.assertIsNone(self.receipt()["stop"])
        self.assert_sealed()

    def test_timeout_remains_failure_after_successful_cleanup(self):
        with self.assertRaisesRegex(RuntimeError, "fixture failed"):
            self.run_child("import time; time.sleep(30)", timeout=0.1)
        self.assertEqual(self.receipt()["stop"], "timeout")
        self.assertNotEqual(self.receipt()["exit"], 0)
        self.assert_sealed()

    def test_descendant_is_removed_after_leader_exits(self):
        raw = self.run_child(
            "import os,subprocess,sys; "
            "p=subprocess.Popen([sys.executable,'-I','-B','-c','import time; time.sleep(30)']); "
            "print(os.getpgrp(),flush=True)")
        self.assertFalse(P.group_present(int(raw)))
        self.assertEqual(self.receipt()["exit"], 0)
        self.assert_sealed()

    def test_output_limit_is_not_turned_into_success(self):
        with self.assertRaisesRegex(RuntimeError, "fixture failed"):
            self.run_child("import sys,time; sys.stdout.write('x'*(8*1024**2+1)); "
                           "sys.stdout.flush(); time.sleep(30)")
        self.assertEqual(self.receipt()["stop"], "output_limit")
        self.assert_sealed()

    def test_cleanup_failure_preserves_timeout_without_sealing(self):
        process = Mock(pid=123456, returncode=None)
        process.poll.return_value = None
        with patch.object(H.subprocess, "Popen", return_value=process), patch.object(
                H, "stop_group", side_effect=denied()):
            with self.assertRaises(PermissionError):
                self.run_child("unused", timeout=-1)
        self.assertFalse((self.output / "fixture.json").exists())
        record = json.loads((self.output / "fixture.unsealed.json").read_bytes())
        self.assertEqual(record["status"], "cleanup_failed")
        self.assertFalse(record["streams_sealed"])
        self.assertEqual(record["stop_observed"], "timeout")
        for suffix in (".stdout", ".stderr"):
            self.assertNotEqual(stat.S_IMODE((self.output / ("fixture" + suffix)).stat().st_mode),
                                0o444)

    def test_eperm_absence_race_does_not_erase_timeout_verdict(self):
        process = Mock(pid=123456, returncode=-signal.SIGKILL)
        process.poll.return_value = None
        process.wait.return_value = -signal.SIGKILL
        with patch.object(H.subprocess, "Popen", return_value=process), patch.object(
                P.os, "killpg", side_effect=[None, denied(), absent(), absent()]):
            with self.assertRaisesRegex(RuntimeError, "fixture failed"):
                self.run_child("unused", timeout=-1)
        self.assertEqual(self.receipt()["stop"], "timeout")
        self.assertEqual(self.receipt()["exit"], -signal.SIGKILL)
        self.assert_sealed()

    def test_cleanup_failure_preserves_output_limit_without_sealing(self):
        process = Mock(pid=123456, returncode=None)
        process.poll.return_value = None

        def launch(*args, **kwargs):
            kwargs["stdout"].write(b"x" * (8 * 1024**2 + 1))
            kwargs["stdout"].flush()
            return process

        with patch.object(H.subprocess, "Popen", side_effect=launch), patch.object(
                H, "stop_group", side_effect=denied()):
            with self.assertRaises(PermissionError):
                self.run_child("unused")
        self.assertFalse((self.output / "fixture.json").exists())
        record = json.loads((self.output / "fixture.unsealed.json").read_bytes())
        self.assertEqual(record["stop_observed"], "output_limit")
        self.assertFalse(record["streams_sealed"])

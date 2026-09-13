"""Mock-only checker tests: no Lean, Lake, model, science or real child launch."""
from contextlib import ExitStack, redirect_stdout
import io
from pathlib import Path
from types import SimpleNamespace
import unittest
from unittest.mock import Mock, patch

from . import formal_check as F


def clean_audit():
    return "\n".join(f"'RR01.{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
                     for name in F.OWNED)


class Stream:
    def __init__(self, number):
        self.number, self.closed = number, False
    def fileno(self):
        return self.number
    def close(self):
        self.closed = True


class Selector:
    def __init__(self):
        self.entries = {}
    def __enter__(self):
        return self
    def __exit__(self, *_):
        return False
    def register(self, stream, _event, data):
        self.entries[stream] = SimpleNamespace(fileobj=stream, data=data)
    def unregister(self, stream):
        del self.entries[stream]
    def get_map(self):
        return self.entries
    def select(self, _timeout):
        return [(key, None) for key in list(self.entries.values())]


class FormalCheckerTests(unittest.TestCase):
    def test_inventory_and_source_bytes_preserved(self):
        source = Path(F.__file__).with_name("Reliability.lean").read_text()
        audit = F.audit_input(source)
        import re
        self.assertEqual(re.sub(r"#print axioms RR01\.[A-Za-z_0-9]+\n\n?", "", audit), source + "\n")
        self.assertEqual(audit.count("#print axioms RR01."), 21)
        self.assertLess(audit.index("#print axioms RR01.trueBitMean"),
                        audit.index("theorem inherited_true_bit_mean"))

    def test_inventory_missing_duplicate_and_extra_rejected(self):
        source = Path(F.__file__).with_name("Reliability.lean").read_text()
        for changed in (source.replace("theorem zero_center", "theorem alien", 1),
                        source + "\ntheorem zero_center : True := by trivial\n",
                        source + "\ndef extra := 0\n"):
            with self.subTest(changed=changed[-70:]), self.assertRaises(ValueError):
                F.audit_input(changed)

    def test_proof_escapes_rejected(self):
        source = Path(F.__file__).with_name("Reliability.lean").read_text()
        for escape in ("sorry", "admit", "native_decide", "sorryAx", "axiom x : True",
                       "unsafe def x := 0", "opaque x : Nat", "partial def x := 0"):
            with self.subTest(escape=escape), self.assertRaises(ValueError):
                F.audit_input(source + "\n" + escape)

    def test_complete_allowlist_and_axiom_free(self):
        self.assertEqual(len(F.parse_axioms(clean_audit())), 21)
        empty = "\n".join(f"'RR01.{name}' does not depend on any axioms" for name in F.OWNED)
        self.assertTrue(all(not values for values in F.parse_axioms(empty).values()))

    def test_missing_duplicate_and_unknown_axioms_fail(self):
        good = clean_audit()
        for changed in (good.replace("'RR01.trueBitMean'", "'Other.trueBitMean'"),
                        good + "\n" + good.splitlines()[0],
                        good.replace("propext", "sorryAx", 1)):
            with self.subTest(changed=changed[:80]), self.assertRaises(ValueError):
                F.parse_axioms(changed)

    def test_deadline_before_resource_probe(self):
        budget = F.Budget()
        budget.deadline = -1
        with patch.object(F.subprocess, "check_output") as probe, self.assertRaises(TimeoutError):
            budget.check()
        probe.assert_not_called()

    def test_disk_floor_fail_closed(self):
        budget = F.Budget()
        with patch.object(F.shutil, "disk_usage", return_value=SimpleNamespace(free=F.FREE_BYTES - 1)), \
             patch.object(F.subprocess, "check_output") as probe, self.assertRaises(RuntimeError):
            budget.check()
        probe.assert_not_called()

    def test_group_and_checker_rss_not_unrelated_process(self):
        with patch.object(F.os, "getpid", return_value=10), \
             patch.object(F.shutil, "disk_usage", return_value=SimpleNamespace(free=F.FREE_BYTES)), \
             patch.object(F.subprocess, "check_output", return_value="10 7 100\n20 20 200\n21 20 300\n30 30 99999999\n"):
            budget = F.Budget()
            budget.check(20)
        self.assertEqual(budget.peak_observed_rss, 600 * 1024)

    def test_rss_ceiling_rejected_and_recorded(self):
        with patch.object(F.os, "getpid", return_value=10), \
             patch.object(F.shutil, "disk_usage", return_value=SimpleNamespace(free=F.FREE_BYTES)), \
             patch.object(F.subprocess, "check_output", return_value=f"10 7 100\n20 20 {F.RSS_BYTES // 1024 + 1}\n"):
            budget = F.Budget()
            with self.assertRaises(RuntimeError):
                budget.check(20)
            self.assertGreater(budget.peak_observed_rss, F.RSS_BYTES)

    def test_resource_probe_errors_fail_closed(self):
        for output in ("malformed", "20 20 unknown", "", "20 20 1\n20 20 2"):
            with patch.object(F.shutil, "disk_usage", return_value=SimpleNamespace(free=F.FREE_BYTES)), \
                 patch.object(F.subprocess, "check_output", return_value=output), self.assertRaises(ValueError):
                F.Budget().check(20)

    def test_aggregate_stream_limit_and_flush(self):
        out = SimpleNamespace(buffer=io.BytesIO(), flush=Mock())
        budget = F.Budget()
        with patch.object(F.sys, "stdout", out):
            budget.emit("stdout", b"progress")
            self.assertEqual(out.buffer.getvalue(), b"progress")
            out.flush.assert_called_once()
            budget.stream_bytes["stdout"] = F.STREAM_BYTES
            with self.assertRaises(RuntimeError):
                budget.emit("stdout", b"x")

    def exercise_child(self, *, code=0, group=False, interrupt=False, payload=b"proof"):
        process = SimpleNamespace(pid=20, stdin=Stream(1), stdout=Stream(2), stderr=Stream(3),
                                  poll=Mock(return_value=code), wait=Mock(return_value=code))
        chunks = {2: [b"progress\n", b""], 3: [b"diagnostic\n", b""]}
        budget = Mock()
        if interrupt:
            budget.check.side_effect = [None, InterruptedError("stop")]
        with ExitStack() as stack:
            popen = stack.enter_context(patch.object(F.subprocess, "Popen", return_value=process))
            stack.enter_context(patch.object(F.selectors, "DefaultSelector", Selector))
            stack.enter_context(patch.object(F.os, "set_blocking"))
            stack.enter_context(patch.object(F.os, "read", side_effect=lambda fd, _: chunks[fd].pop(0)))
            write = stack.enter_context(patch.object(F.os, "write", side_effect=lambda _fd, b: len(b)))
            stack.enter_context(patch.object(F, "group_present", return_value=group))
            stop = stack.enter_context(patch.object(F, "stop_group"))
            if code or group or interrupt:
                with self.assertRaises((RuntimeError, InterruptedError)):
                    F.run_bounded(["never-executed"], budget, payload)
            else:
                self.assertEqual(F.run_bounded(["never-executed"], budget, payload), "progress\n")
                budget.emit.assert_any_call("stdout", b"progress\n")
                budget.emit.assert_any_call("stderr", b"diagnostic\n")
                if payload:
                    write.assert_called_once_with(1, payload)
            popen.assert_called_once()
            self.assertTrue(popen.call_args.kwargs["start_new_session"])
            self.assertEqual(stop.call_count, int(group))
        self.assertTrue(all(s.closed for s in (process.stdin, process.stdout, process.stderr)))

    def test_mocked_child_stream_and_input(self):
        self.exercise_child()

    def test_mocked_build_closes_empty_stdin(self):
        self.exercise_child(payload=b"")

    def test_mocked_nonzero_is_failure_without_retry(self):
        self.exercise_child(code=1)

    def test_mocked_live_descendant_is_failure_and_cleanup(self):
        self.exercise_child(group=True)

    def test_mocked_interruption_cleans_owned_group(self):
        self.exercise_child(group=True, interrupt=True)

    def test_preflight_precedes_child_launch(self):
        budget = Mock()
        budget.check.side_effect = RuntimeError("no headroom")
        with patch.object(F.subprocess, "Popen") as popen, self.assertRaises(RuntimeError):
            F.run_bounded(["never-executed"], budget)
        popen.assert_not_called()

    def test_main_exact_commands_and_no_early_success(self):
        for failure in (False, True):
            output = io.StringIO()
            effects = ["", RuntimeError("failed compile")] if failure else ["", clean_audit()]
            with patch.object(F, "run_bounded", side_effect=effects) as run, \
                 patch.object(F.signal, "signal", return_value="previous"), redirect_stdout(output):
                if failure:
                    with self.assertRaises(RuntimeError):
                        F.main()
                else:
                    F.main()
            self.assertEqual(run.call_count, 2)
            self.assertEqual(run.call_args_list[0].args[0], ["lake", "--no-cache", "build",
                             "Foundation.Rung0_Substrate.ExecutableAssociationKernel"])
            self.assertEqual(run.call_args_list[1].args[0], ["lake", "env", "lean", "--memory=4096",
                             "--threads=1", "--stdin"])
            self.assertEqual('"owned_axioms"' in output.getvalue(), not failure)
            self.assertIn('"formal_resource_accounting"', output.getvalue())


if __name__ == "__main__":
    unittest.main()

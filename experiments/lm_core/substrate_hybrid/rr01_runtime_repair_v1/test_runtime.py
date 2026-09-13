"""Synthetic cache and real small child-process qualification; no Lean/model."""
import errno
import json
import os
from pathlib import Path
import signal
import sys
import tempfile
import unittest
from unittest.mock import Mock, patch

from . import cache as c
from . import process_control as p


class CensusTests(unittest.TestCase):
    def test_darwin_unknown_primary_state_is_present(self):
        for state in ("?", "?s", "?N+", "?<"):
            with self.subTest(state=state):
                rows = p.parse_census(f"1 1 501 32 Ss\n42 42 501 3136 {state}\n", self_pid=1)
                self.assertEqual(rows[1], (42, 42, 501, 3136, state))
                self.assertEqual(p.members(rows, 42, 501), [rows[1]])

    def test_unknown_state_cannot_certify_group_absence(self):
        rows = p.parse_census("1 1 501 32 Ss\n42 42 501 0 ?\n", self_pid=1)
        process = Mock(pid=42, poll=Mock(return_value=0))
        send = Mock()
        with patch.object(p.os, "getuid", return_value=501), self.assertRaises(RuntimeError):
            p.finish_group(process, terminate=False, snapshot=Mock(return_value=rows), signal_group=send)
        process.wait.assert_not_called()
        send.assert_not_called()

    def test_unknown_state_preserves_foreign_uid_signal_refusal(self):
        rows = p.parse_census("1 1 501 32 Ss\n42 42 -2 0 ?s\n", self_pid=1)
        process = Mock(pid=42, poll=Mock(return_value=None))
        send = Mock()
        with patch.object(p.os, "getuid", return_value=501), self.assertRaises(PermissionError):
            p.finish_group(process, terminate=True, snapshot=Mock(return_value=rows), signal_group=send)
        send.assert_not_called()

    def test_invalid_identity_and_state_diagnostics_keep_exact_row(self):
        cases = [("0 0 501 0 S", "identity")]
        cases += [(f"42 42 501 0 {state}", "state") for state in ("S?", "??", "@", "1")]
        for row, reason in cases:
            with self.subTest(row=row), self.assertRaises(ValueError) as caught:
                p.parse_census("1 1 501 32 Ss\n" + row + "\n", self_pid=1)
            self.assertIn("malformed process census " + reason + ":", str(caught.exception))
            self.assertIn(repr(row), str(caught.exception))

    def test_signed_and_unsigned_uid_normalization(self):
        for raw, canonical in (("-2", 4294967294), ("4294967294", 4294967294),
                               ("-2147483648", 2147483648), ("0", 0),
                               ("2147483647", 2147483647), ("4294967295", 4294967295)):
            with self.subTest(uid=raw):
                rows = p.parse_census(f"1 1 501 32 Ss\n42 42 {raw} 3136 Ss\n", self_pid=1)
                self.assertEqual(len(rows), 2)
                self.assertEqual(rows[1], (42, 42, canonical, 3136, "Ss"))
                self.assertEqual(p.members(rows, 42, canonical), [rows[1]])

    def test_invalid_uid_and_foreign_ownership_stay_rejected(self):
        for raw in ("-2147483649", "4294967296", "--2", "+2", "-", "2.0", "unknown"):
            with self.subTest(uid=raw), self.assertRaises(ValueError):
                p.parse_census(f"1 1 {raw} 32 Ss\n", self_pid=1)
        for raw in ("-1 1 501 32 Ss", "1 -1 501 32 Ss", "1 1 501 -32 Ss"):
            with self.subTest(row=raw), self.assertRaises(ValueError):
                p.parse_census(raw, self_pid=1)
        rows = p.parse_census("1 1 501 32 Ss\n42 42 -2 3136 Ss\n", self_pid=1)
        process = Mock(pid=42, poll=Mock(return_value=None))
        send = Mock()
        with patch.object(p.os, "getuid", return_value=501), self.assertRaises(PermissionError):
            p.finish_group(process, terminate=True, snapshot=Mock(return_value=rows), signal_group=send)
        send.assert_not_called()

    def test_valid_census_counts_zombies(self):
        rows = p.parse_census("1 1 0 32 Ss\n42 42 501 0 Z\n", self_pid=1)
        self.assertEqual(len(p.members(rows, 42, 501)), 1)

    def test_empty_duplicate_missing_and_malformed_census(self):
        for raw in ("", "42 42 501 0 Z", "1 1 0 32 Ss\n1 1 0 32 Ss", "1 1 0 -1 Ss",
                    "1 1 0 0", "1 1 0 0 S !!!", "1 1 0 0 S\n\n"):
            with self.subTest(raw=raw), self.assertRaises(ValueError):
                p.parse_census(raw, self_pid=1)

    def test_mixed_uid_is_not_owned(self):
        with self.assertRaises(PermissionError):
            p.members([(5, 5, 501, 10, "S"), (6, 5, 0, 1, "S")], 5, 501)

    def test_failed_ps_is_not_absence(self):
        with patch.object(p.subprocess, "run", side_effect=TimeoutError("census timeout")):
            with self.assertRaises(TimeoutError):
                p.census()

    def test_stderr_or_overquota_ps_is_rejected(self):
        for stdout, stderr in ((b"1 1 0 0 S", b"warning"), (b"x" * (8 * 1024**2 + 1), b"")):
            with patch.object(p.subprocess, "run", return_value=Mock(stdout=stdout, stderr=stderr)):
                with self.assertRaises(ValueError):
                    p.census()

    def test_single_empty_snapshot_is_insufficient(self):
        process = Mock(pid=876543, poll=Mock(return_value=0))
        snap = Mock(side_effect=[[], ValueError("second census malformed")])
        with self.assertRaises(ValueError):
            p.finish_group(process, terminate=False, snapshot=snap)
        self.assertEqual(snap.call_count, 2)
        process.wait.assert_not_called()

    def test_two_empty_snapshots_and_reaped_leader(self):
        process = Mock(pid=876543, poll=Mock(return_value=0))
        snap = Mock(return_value=[])
        result = p.finish_group(process, terminate=False, snapshot=snap)
        self.assertGreaterEqual(result["empty_censuses"], 2)
        self.assertGreaterEqual(result["separation_seconds"], p.ABSENCE_GAP)
        process.wait.assert_called_once()

    def test_unreaped_leader_cannot_pass(self):
        process = Mock(pid=876543, poll=Mock(return_value=None))
        with self.assertRaises(RuntimeError):
            p.finish_group(process, terminate=False, snapshot=Mock(return_value=[]))

    def test_termination_eperm_remains_failure(self):
        process = Mock(pid=876543, poll=Mock(return_value=None))
        rows = [(process.pid, process.pid, os.getuid(), 1, "S")]
        send = Mock(side_effect=PermissionError(errno.EPERM, "test denial"))
        with self.assertRaises(PermissionError):
            p.finish_group(process, terminate=True, snapshot=Mock(return_value=rows), signal_group=send)
        send.assert_called_once_with(process.pid, signal.SIGTERM)

    def test_ownership_error_never_signals(self):
        process = Mock(pid=876543, poll=Mock(return_value=None))
        rows = [(process.pid, process.pid, os.getuid() + 1, 1, "S")]
        send = Mock()
        with self.assertRaises(PermissionError):
            p.finish_group(process, terminate=True, snapshot=Mock(return_value=rows), signal_group=send)
        send.assert_not_called()

    def test_esrch_requires_subsequent_empty_observations(self):
        process = Mock(pid=876543, poll=Mock(side_effect=[None, 0, 0]))
        rows = [(process.pid, process.pid, os.getuid(), 1, "S")]
        snap = Mock(side_effect=[rows, [], []])
        send = Mock(side_effect=ProcessLookupError(errno.ESRCH, "disappearance race"))
        result = p.finish_group(process, terminate=True, snapshot=snap, signal_group=send)
        self.assertEqual(result["empty_censuses"], 2)
        self.assertEqual(snap.call_count, 3)

    def test_both_errors_preserved(self):
        first, second = RuntimeError("RSS ceiling"), PermissionError("cleanup denied")
        error = p.SupervisionFailure(first, second, 123)
        self.assertIs(error.original, first)
        self.assertIs(error.cleanup, second)


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="rr01-synthetic-cache-")
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve()
        self.source, self.target = self.root / "source", self.root / "target"
        self.source.mkdir()
        self.target.mkdir()
        self.paths = [".lake/build/a.olean", ".lake/build/b.trace"]
        (self.source / ".lake/build").mkdir(parents=True)
        for name in self.paths:
            (self.source / name).write_bytes(("synthetic fixture: " + name).encode())
        self.inventory = [c.identity(self.source, name) for name in self.paths]

    def test_synthetic_cow_restore_and_exact_existing_files(self):
        first = c.restore_files(self.source, self.target, self.inventory, self.paths)
        self.assertEqual(first["cloned_files"], 2)
        second = c.restore_files(self.source, self.target, self.inventory, self.paths)
        self.assertEqual(second["cloned_files"], 0)
        for name in self.paths:
            self.assertNotEqual((self.source / name).stat().st_ino, (self.target / name).stat().st_ino)

    def test_conflicting_target_stops_before_any_clone(self):
        path = self.target / self.paths[1]
        path.parent.mkdir(parents=True)
        path.write_bytes(b"conflict")
        clone = Mock()
        with self.assertRaises(ValueError):
            c.restore_files(self.source, self.target, self.inventory, self.paths, clone=clone)
        clone.assert_not_called()
        self.assertEqual(path.read_bytes(), b"conflict")

    def test_mutated_donor_stops_before_clone(self):
        (self.source / self.paths[1]).write_bytes(b"mutated")
        clone = Mock()
        with self.assertRaises(ValueError):
            c.restore_files(self.source, self.target, self.inventory, self.paths, clone=clone)
        clone.assert_not_called()

    def test_no_physical_copy_fallback(self):
        clone = Mock(side_effect=OSError(errno.ENOTSUP, "fixture clone unavailable"))
        with self.assertRaises(OSError):
            c.restore_files(self.source, self.target, self.inventory, self.paths, clone=clone)
        clone.assert_called_once()
        self.assertFalse((self.target / self.paths[0]).exists())

    def test_inventory_is_closed(self):
        for inventory in ([], self.inventory + self.inventory[:1], self.inventory[::-1],
                          [self.inventory[0], self.inventory[0]],
                          [dict(self.inventory[0], path="../escape"), self.inventory[1]],
                          [dict(self.inventory[0], bytes=True), self.inventory[1]],
                          [dict(self.inventory[0], sha256="wrong"), self.inventory[1]]):
            with self.subTest(inventory=inventory), self.assertRaises(ValueError):
                c.validate_inventory(inventory, self.paths)

    def test_duplicate_json_key(self):
        with self.assertRaises(ValueError):
            json.loads('{"x":1,"x":2}', object_pairs_hook=c.pairs)

    def test_path_traversal_and_absolute_paths(self):
        for name in ("../escape", "/tmp/escape", "a/../escape", "a//b", "a/./b", ""):
            with self.subTest(name=name), self.assertRaises(ValueError):
                c.safe_path(self.target, name, missing=True)

    def test_source_symlink_rejected(self):
        path = self.source / self.paths[0]
        path.unlink()
        path.symlink_to(self.source / self.paths[1])
        with self.assertRaises(ValueError):
            c.restore_files(self.source, self.target, self.inventory, self.paths)

    def test_destination_parent_symlink_rejected(self):
        (self.target / ".lake").symlink_to(self.source / ".lake", target_is_directory=True)
        with self.assertRaises(ValueError):
            c.restore_files(self.source, self.target, self.inventory, self.paths)

    def test_multiply_linked_source_rejected(self):
        os.link(self.source / self.paths[0], self.root / "source-alias")
        with self.assertRaises(ValueError):
            c.restore_files(self.source, self.target, self.inventory, self.paths)

    def test_multiply_linked_identical_target_rejected(self):
        target = self.target / self.paths[0]
        target.parent.mkdir(parents=True)
        target.write_bytes((self.source / self.paths[0]).read_bytes())
        os.link(target, self.root / "target-alias")
        with self.assertRaises(ValueError):
            c.restore_files(self.source, self.target, self.inventory, self.paths)

    def test_no_setup_metadata_in_real_inventory(self):
        paths = c.artifact_paths()
        self.assertEqual(len(paths), 77)
        self.assertEqual(len(set(paths)), 77)
        self.assertFalse(any("setup.json" in path for path in paths))


class WrapperTests(unittest.TestCase):
    """Production binding guards with entirely synthetic roots and Git answers."""
    def setUp(self):
        temp = tempfile.TemporaryDirectory(prefix="rr01-wrapper-fixture-")
        self.addCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        donor = root / "foundation-research-runs" / c.DONOR_RUN / "worktree"
        self.target = root / "foundation-research-runs/20260913T160000Z-12345678-fixture-12345678/worktree"
        self.common, self.toolchain = root / "common", root / "toolchain"
        sources = sorted("Foundation/Rung0_Substrate/" + name + ".lean" for name in c.MODULES)
        marker = ".lake/foundation-cache/" + c.EXPECTED_KEY + ".json"
        receipt_base = "foundation-coordination-v1/research-runtime-v1/runs/" + c.DONOR_WORK + "/" + c.DONOR_RUN + "/"
        receipts = [receipt_base + name for name in ("receipt.json", "stdout.txt")]
        def populate(where, paths):
            for name in paths:
                path = where / name
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(("synthetic-wrapper " + name).encode())
            return [c.identity(where, name) for name in sorted(paths)]
        self.manifest = {"schema_version": 1, "capture": "retrospectively_authenticated_not_originally_sealed",
            "donor": str(donor), "foundation_tree": c.BUILD_TREE, "discrepancy": {},
            "sources": populate(donor, sources), "controls": populate(donor, c.CONTROLS),
            "artifacts": populate(donor, c.artifact_paths()), "mathlib_marker": populate(donor, [marker]),
            "historical_receipts": populate(self.common, receipts),
            "toolchain": populate(self.toolchain, c.TOOLCHAIN_FILES)}
        populate(self.target, sources + list(c.CONTROLS) + [marker, ".git"])
        self.git = Mock(side_effect=lambda where, *args: str(self.common) if args == ("rev-parse", "--git-common-dir") else (c.BUILD_TREE if args == ("rev-parse", "HEAD:Foundation") else ""))
        self.restore = Mock(return_value={"authenticated_files": 77, "cloned_files": 77})
        for item in (patch.object(c, "DONOR_ROOT", donor), patch.object(c, "TOOLCHAIN_ROOT", self.toolchain),
                     patch.object(c, "git", self.git), patch.object(c, "restore_files", self.restore),
                     patch.object(c, "read_manifest", side_effect=lambda: (self.manifest, json.dumps(self.manifest).encode())),
                     patch.dict(c.os.environ, {}, clear=True)):
            item.start()
            self.addCleanup(item.stop)

    def reject(self):
        with self.assertRaises((ValueError, FileNotFoundError)):
            c.restore_supplement(self.target, Mock())
        self.restore.assert_not_called()

    def test_valid_wrapper_binding(self):
        result = c.restore_supplement(self.target, Mock())
        self.assertTrue(result["no_build_preflight_required"])
        self.restore.assert_called_once()

    def test_nonbroker_root_rejected(self):
        with self.assertRaises(ValueError):
            c.restore_supplement(self.target.parent, Mock())
        self.restore.assert_not_called()

    def test_wrong_donor_cohort_rejected(self):
        self.manifest["donor"] += "-other"
        self.reject()

    def test_source_tree_drift_rejected(self):
        self.git.side_effect = lambda where, *args: str(self.common) if args == ("rev-parse", "--git-common-dir") else "wrong tree"
        self.reject()

    def test_dirty_source_rejected(self):
        self.git.side_effect = lambda where, *args: str(self.common) if args == ("rev-parse", "--git-common-dir") else (c.BUILD_TREE if args == ("rev-parse", "HEAD:Foundation") else " M Foundation/file.lean")
        self.reject()

    def test_source_bytes_drift_rejected(self):
        (self.target / self.manifest["sources"][0]["path"]).write_bytes(b"changed")
        self.reject()

    def test_control_bytes_drift_rejected(self):
        (self.target / "lakefile.toml").write_bytes(b"changed")
        self.reject()

    def test_marker_drift_rejected(self):
        (self.target / self.manifest["mathlib_marker"][0]["path"]).write_bytes(b"changed")
        self.reject()

    def test_receipt_drift_rejected(self):
        (self.common / self.manifest["historical_receipts"][0]["path"]).write_bytes(b"changed")
        self.reject()

    def test_executable_bytes_drift_rejected(self):
        (self.toolchain / "bin/lean").write_bytes(b"changed")
        self.reject()

    def test_loader_override_rejected(self):
        with patch.dict(c.os.environ, {"DYLD_LIBRARY_PATH": "/not-authorized"}):
            self.reject()


class RealProcessTests(unittest.TestCase):
    def failed(self, code, *, seconds=10, stream_bytes=p.STREAM_BYTES, expected=RuntimeError):
        budget = p.Budget(seconds=seconds, stream_bytes=stream_bytes)
        with self.assertRaises(p.SupervisionFailure) as caught:
            p.run_bounded([sys.executable, "-c", code], budget)
        error = caught.exception
        self.assertIsInstance(error.original, expected)
        self.assertIsNone(error.cleanup)
        self.assertFalse(p.members(p.census(), error.pgid, os.getuid()))
        return error

    def test_normal_exit_and_payload(self):
        text = p.run_bounded([sys.executable, "-c", "import sys; print(sys.stdin.read()); print('stderr fixture', file=sys.stderr)"],
                             p.Budget(seconds=10), b"payload fixture")
        self.assertEqual(text, "payload fixture\n")

    def test_nonzero_exit_preserved(self):
        self.failed("raise SystemExit(7)")

    def test_deadline_terminates_owned_child(self):
        self.failed("import time; time.sleep(60)", seconds=1.2, expected=TimeoutError)

    def test_sigterm_ignoring_child_escalates(self):
        self.failed("import signal,time; signal.signal(signal.SIGTERM,signal.SIG_IGN); print('ignoring TERM',flush=True); time.sleep(60)",
                    seconds=1.2, expected=TimeoutError)

    def test_output_ceiling_terminates_child(self):
        self.failed("import os,time; os.write(1,b'x'*2048); time.sleep(60)", stream_bytes=1024)

    def test_surviving_grandchild_after_leader_exit(self):
        self.failed("import subprocess,sys; p=subprocess.Popen([sys.executable,'-c','import time; time.sleep(60)'],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); print('grandchild',p.pid,flush=True)")


def main():
    # Do not run even the small qualification below the formal headroom floor.
    p.Budget(seconds=120).check()
    suite = unittest.TestSuite(unittest.defaultTestLoader.loadTestsFromTestCase(cls)
                               for cls in (CensusTests, CacheTests, WrapperTests, RealProcessTests))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.wasSuccessful():
        raise SystemExit(1)
    print(json.dumps({"rr01_engineering_qualification": {"tests": result.testsRun,
        "real_process_tests": 6, "real_donor_cache_used": False,
        "lean_invoked": False, "science_invoked": False, "credit": False}}, sort_keys=True), flush=True)


if __name__ == "__main__":
    main()

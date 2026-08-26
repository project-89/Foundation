from __future__ import annotations

from contextlib import redirect_stderr, redirect_stdout
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import time
import unittest
from unittest import mock

from ci import lean_cache as cache
from ci import lean_workspace as workspace


MATHLIB_REV = "d568c8c09630de097a046763c17b9ea99f95f950"


class LeanWorkspaceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        base = Path(self.temporary.name)
        self.repo = base / "worktree-a"
        self.repo.mkdir()
        self.shared = base / "git-common-cache"
        self._write_inputs(self.repo)
        self._write_fake_cache(self.repo)
        minimum = mock.patch.object(cache, "MIN_MATHLIB_OLEANS", 2)
        minimum.start()
        self.addCleanup(minimum.stop)

    @staticmethod
    def _write_inputs(repo: Path) -> None:
        repo.joinpath("lean-toolchain").write_text(
            "leanprover/lean4:v4.31.0-rc1\n", encoding="utf-8"
        )
        repo.joinpath("lake-manifest.json").write_text(
            json.dumps(
                {
                    "packagesDir": ".lake/packages",
                    "packages": [
                        {"name": "mathlib", "rev": MATHLIB_REV, "type": "git"}
                    ],
                },
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )

    @staticmethod
    def _write_fake_cache(repo: Path) -> None:
        packages = repo / ".lake/packages"
        git = packages / "mathlib/.git"
        git.mkdir(parents=True)
        git.joinpath("HEAD").write_text(MATHLIB_REV + "\n", encoding="ascii")
        artifact_root = repo / cache.MATHLIB_ARTIFACT_ROOT
        for relative, payload in (
            ("Mathlib.olean", b"root"),
            ("Mathlib/Tactic.olean", b"tactic"),
        ):
            artifact = artifact_root / relative
            artifact.parent.mkdir(parents=True, exist_ok=True)
            artifact.write_bytes(payload)
            Path(str(artifact) + ".hash").write_bytes(b"lake-hash")
        build = repo / ".lake/build/lib/lean"
        build.mkdir(parents=True)
        build.joinpath("branch-local.olean").write_bytes(b"local")

    def _migrate(self) -> dict[str, object]:
        value = cache.receipt(self.repo)
        cache.write_receipt(self.repo, value)
        with (
            mock.patch.object(cache, "acquire", return_value=value),
            mock.patch.object(cache, "verify", return_value=value),
        ):
            return workspace.migrate_shared(self.repo, self.shared)

    @staticmethod
    def _ok_runner(argv, *, cwd, check):
        return subprocess.CompletedProcess(argv, 0)

    def test_migrate_is_a_rename_and_preserves_local_build(self) -> None:
        source = self.repo / ".lake/packages"
        source_inode = source.stat().st_ino
        result = self._migrate()

        target = Path(str(result["entry"])) / "packages"
        self.assertTrue(source.is_symlink())
        self.assertEqual(source.resolve(), target.resolve())
        self.assertEqual(target.stat().st_ino, source_inode)
        self.assertTrue(self.repo.joinpath(".lake/build/lib/lean/branch-local.olean").is_file())
        self.assertTrue(Path(str(result["entry"]), workspace.READY_FILE).is_file())

    def test_failed_post_move_verification_restores_sole_warm_cache(self) -> None:
        value = cache.receipt(self.repo)
        cache.write_receipt(self.repo, value)
        with (
            mock.patch.object(cache, "acquire", return_value=value),
            mock.patch.object(
                cache, "verify", side_effect=cache.CacheError("injected failure")
            ),
            self.assertRaisesRegex(cache.CacheError, "injected failure"),
        ):
            workspace.migrate_shared(self.repo, self.shared)
        source = self.repo / ".lake/packages"
        self.assertTrue(source.is_dir())
        self.assertFalse(source.is_symlink())
        _, entry = workspace.cache_entry(self.repo, self.shared)
        self.assertFalse(entry.exists())

    def test_second_worktree_links_only_dependencies(self) -> None:
        self._migrate()
        second = Path(self.temporary.name) / "worktree-b"
        second.mkdir()
        self._write_inputs(second)
        local_build = second / ".lake/build/lib/lean"
        local_build.mkdir(parents=True)
        local_build.joinpath("other-branch.olean").write_bytes(b"other")

        result = workspace.link_shared(second, self.shared)

        self.assertTrue(result["linked"])
        self.assertTrue(second.joinpath(".lake/packages").is_symlink())
        self.assertTrue(local_build.joinpath("other-branch.olean").is_file())
        cache.verify(second, runner=self._ok_runner)

    def test_shared_verify_reports_local_build_boundary(self) -> None:
        self._migrate()
        value = cache.receipt(self.repo)

        def fake_verify(repo, *, runner):
            probe = runner(
                (sys.executable, "-c", "print('lake preflight noise')"),
                cwd=repo,
                check=False,
            )
            self.assertEqual(probe.stdout, "lake preflight noise\n")
            return value

        with mock.patch.object(cache, "verify", side_effect=fake_verify):
            result = workspace.verify_shared(self.repo, self.shared)
        self.assertEqual(result["status"], "verified_shared_dependencies")
        self.assertFalse(result["local_build_shared"])
        self.assertEqual(result["artifact_count"], 2)

    def test_populated_local_cache_is_never_silently_deleted(self) -> None:
        self._migrate()
        second = Path(self.temporary.name) / "worktree-b"
        second.mkdir()
        self._write_inputs(second)
        local = second / ".lake/packages"
        local.mkdir(parents=True)
        local.joinpath("unique-byte").write_bytes(b"keep me")

        with self.assertRaisesRegex(workspace.WorkspaceCacheError, "populated"):
            workspace.link_shared(second, self.shared)
        self.assertEqual(local.joinpath("unique-byte").read_bytes(), b"keep me")

        result = workspace.link_shared(
            second, self.shared, quarantine_local=True
        )
        quarantine = Path(result["quarantined"][0])
        self.assertEqual(quarantine.joinpath("unique-byte").read_bytes(), b"keep me")
        self.assertTrue(local.is_symlink())

    def test_toolchain_change_cannot_reuse_entry(self) -> None:
        self._migrate()
        second = Path(self.temporary.name) / "worktree-b"
        second.mkdir()
        self._write_inputs(second)
        second.joinpath("lean-toolchain").write_text(
            "leanprover/lean4:v4.31.0\n", encoding="utf-8"
        )
        with self.assertRaisesRegex(workspace.WorkspaceCacheError, "no ready"):
            workspace.link_shared(second, self.shared)

    def test_locked_runner_binds_key_and_links_first(self) -> None:
        self._migrate()
        second = Path(self.temporary.name) / "worktree-b"
        second.mkdir()
        self._write_inputs(second)
        calls: list[tuple[object, object, object]] = []

        def runner(argv, *, cwd, env, check):
            calls.append((argv, cwd, env[workspace.LOCK_ENV]))
            return subprocess.CompletedProcess(argv, 7)

        exit_code = workspace.run_locked(
            second, self.shared, ("probe",), runner=runner
        )
        self.assertEqual(exit_code, 7)
        self.assertEqual(calls[0][0], ["probe"])
        self.assertEqual(calls[0][1], second)
        self.assertEqual(calls[0][2], cache.cache_identity(second)["key"])
        self.assertTrue(second.joinpath(".lake/packages").is_symlink())

    def test_file_lock_excludes_a_second_process(self) -> None:
        path = workspace.lock_path(self.repo, self.shared)
        child = (
            "import fcntl,os,sys; "
            "fd=os.open(sys.argv[1], os.O_RDWR); "
            "fcntl.flock(fd, fcntl.LOCK_EX); os.close(fd)"
        )
        with workspace.exclusive_lock(self.repo, self.shared):
            process = subprocess.Popen((sys.executable, "-c", child, str(path)))
            self.addCleanup(lambda: process.kill() if process.poll() is None else None)
            time.sleep(0.05)
            self.assertIsNone(process.poll())
        self.assertEqual(process.wait(timeout=2), 0)

    def test_locked_runner_preserves_child_signal_semantics(self) -> None:
        self._migrate()
        runner = mock.Mock(
            return_value=subprocess.CompletedProcess(("probe",), -15)
        )
        with (
            mock.patch.object(workspace.signal, "signal") as reset_signal,
            mock.patch.object(workspace.os, "kill") as kill,
        ):
            self.assertEqual(
                workspace.run_locked(
                    self.repo, self.shared, ("probe",), runner=runner
                ),
                143,
            )
        reset_signal.assert_called_once_with(15, workspace.signal.SIG_DFL)
        kill.assert_called_once_with(workspace.os.getpid(), 15)

    def test_outer_lock_supports_python_wrapper_spawning_bare_lake(self) -> None:
        self._migrate()
        fake_bin = Path(self.temporary.name) / "bin"
        fake_bin.mkdir()
        observed = Path(self.temporary.name) / "bare-lake-observed"
        fake_lake = fake_bin / "lake"
        key = str(cache.cache_identity(self.repo)["key"])
        fake_lake.write_text(
            f"#!{sys.executable}\n"
            "import os,pathlib,sys\n"
            f"assert os.environ[{workspace.LOCK_ENV!r}] == {key!r}\n"
            f"pathlib.Path({str(observed)!r}).write_text(' '.join(sys.argv[1:]))\n",
            encoding="utf-8",
        )
        fake_lake.chmod(0o755)
        wrapper = (
            "import subprocess; "
            "subprocess.run(['lake','--no-cache','build','Formal.Target'],check=True)"
        )
        current_path = os.environ.get("PATH", "")
        with mock.patch.dict(
            os.environ, {"PATH": str(fake_bin) + os.pathsep + current_path}
        ):
            self.assertEqual(
                workspace.run_locked(
                    self.repo, self.shared, (sys.executable, "-c", wrapper)
                ),
                0,
            )
        self.assertEqual(
            observed.read_text(encoding="utf-8"),
            "--no-cache build Formal.Target",
        )

    def test_nested_workspace_wrapper_fails_fast_instead_of_deadlocking(self) -> None:
        self._migrate()
        key = str(cache.cache_identity(self.repo)["key"])
        with (
            mock.patch.dict(os.environ, {workspace.LOCK_ENV: key}),
            self.assertRaisesRegex(
                workspace.WorkspaceCacheError, "nested Lean workspace wrapper"
            ),
        ):
            workspace.run_locked(self.repo, self.shared, ("probe",))

    def test_standalone_verifier_rejects_unlocked_shared_writer(self) -> None:
        self._migrate()
        with (
            mock.patch.dict("os.environ", {}, clear=True),
            redirect_stderr(io.StringIO()),
        ):
            self.assertEqual(
                cache.main(("--repo", str(self.repo), "verify")),
                42,
            )
        key = str(cache.cache_identity(self.repo)["key"])
        value = cache.receipt(self.repo)
        with (
            mock.patch.dict("os.environ", {workspace.LOCK_ENV: key}, clear=True),
            mock.patch.object(cache, "verify", return_value=value),
            redirect_stdout(io.StringIO()),
        ):
            self.assertEqual(
                cache.main(("--repo", str(self.repo), "verify")),
                0,
            )

    def test_documented_genviews_command_is_interpreted(self) -> None:
        repository = Path(__file__).resolve().parents[3]
        readme = repository.joinpath("README.md").read_text(encoding="utf-8")
        lakefile = repository.joinpath("lakefile.toml").read_text(encoding="utf-8")
        self.assertIn("lake env lean --run Tools/GenViews.lean", readme)
        self.assertNotIn("lake exe gen_views", readme)
        self.assertNotIn('name = "gen_views"', lakefile)


if __name__ == "__main__":
    unittest.main()

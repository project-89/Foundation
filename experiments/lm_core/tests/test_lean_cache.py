from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest
from unittest import mock


REPO = Path(__file__).resolve().parents[3]
SPEC = importlib.util.spec_from_file_location(
    "foundation_lean_cache", REPO / "ci" / "lean_cache.py"
)
assert SPEC is not None and SPEC.loader is not None
CACHE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(CACHE)


class LeanCacheTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.repo = Path(self.temporary.name)
        (self.repo / "lean-toolchain").write_text(
            "leanprover/lean4:v4.31.0-rc1\n", encoding="utf-8"
        )
        (self.repo / "lake-manifest.json").write_text(
            json.dumps(
                {
                    "packagesDir": ".lake/packages",
                    "packages": [
                        {
                            "name": "mathlib",
                            "rev": "d568c8c09630de097a046763c17b9ea99f95f950",
                            "type": "git",
                        }
                    ]
                },
                sort_keys=True,
            )
            + "\n",
            encoding="utf-8",
        )
        self.artifact_root = self.repo / CACHE.MATHLIB_ARTIFACT_ROOT
        self._artifact("Mathlib.olean", b"root-olean", b"root-hash")
        self._artifact("Mathlib/Tactic.olean", b"tactic-olean", b"tactic-hash")
        mathlib_git = self.repo / ".lake/packages/mathlib/.git"
        mathlib_git.mkdir(parents=True)
        mathlib_git.joinpath("HEAD").write_text(
            "d568c8c09630de097a046763c17b9ea99f95f950\n", encoding="ascii"
        )
        minimum = mock.patch.object(CACHE, "MIN_MATHLIB_OLEANS", 2)
        minimum.start()
        self.addCleanup(minimum.stop)

    def _artifact(self, relative: str, payload: bytes, hash_bytes: bytes) -> None:
        path = self.artifact_root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(payload)
        Path(str(path) + ".hash").write_bytes(hash_bytes)

    def _seal(self) -> dict[str, object]:
        value = CACHE.receipt(self.repo)
        CACHE.write_receipt(self.repo, value)
        return value

    @staticmethod
    def _ok_runner(argv, *, cwd, check):
        return subprocess.CompletedProcess(argv, 0)

    def test_key_is_bound_to_exact_toolchain_and_manifest_bytes(self) -> None:
        original = CACHE.cache_identity(self.repo)
        (self.repo / "lean-toolchain").write_text(
            "leanprover/lean4:v4.31.0\n", encoding="utf-8"
        )
        toolchain_changed = CACHE.cache_identity(self.repo)
        self.assertNotEqual(original["key"], toolchain_changed["key"])

        (self.repo / "lean-toolchain").write_text(
            "leanprover/lean4:v4.31.0-rc1\n", encoding="utf-8"
        )
        manifest = json.loads((self.repo / "lake-manifest.json").read_text())
        manifest["packages"][0]["rev"] = "0" * 40
        (self.repo / "lake-manifest.json").write_text(
            json.dumps(manifest, sort_keys=True) + "\n", encoding="utf-8"
        )
        manifest_changed = CACHE.cache_identity(self.repo)
        self.assertNotEqual(original["key"], manifest_changed["key"])

    def test_online_acquire_uses_only_exact_cache_argv_and_seals_receipt(self) -> None:
        calls: list[tuple[object, object, object]] = []

        def runner(argv, *, cwd, check):
            calls.append((argv, cwd, check))
            return subprocess.CompletedProcess(argv, 0)

        value = CACHE.acquire(self.repo, runner=runner)
        self.assertEqual(
            calls,
            [
                (CACHE.ACQUIRE_ARGV, self.repo, False),
                (CACHE.PREFLIGHT_ARGV, self.repo, False),
            ],
        )
        self.assertEqual(CACHE.verify(self.repo, runner=self._ok_runner), value)
        self.assertEqual(
            value["acquisition"],
            {
                "argv": ["lake", "exe", "cache", "get"],
                "network": "explicit_acquire_only",
            },
        )

    def test_offline_acquire_runs_only_no_build_no_cache_preflight(self) -> None:
        with self.assertRaises(CACHE.CacheError):
            CACHE.acquire(
                self.repo,
                offline=True,
                runner=lambda *args, **kwargs: self.fail("runner called offline"),
            )
        expected = self._seal()

        calls: list[object] = []

        def runner(argv, *, cwd, check):
            calls.append(argv)
            return subprocess.CompletedProcess(argv, 0)

        observed = CACHE.acquire(
            self.repo,
            offline=True,
            runner=runner,
        )
        self.assertEqual(observed, expected)
        self.assertEqual(calls, [CACHE.PREFLIGHT_ARGV])
        self.assertIn("--no-build", CACHE.PREFLIGHT_ARGV)
        self.assertIn("--no-cache", CACHE.PREFLIGHT_ARGV)

    def test_verified_restore_skips_network_even_without_offline_flag(self) -> None:
        expected = self._seal()
        calls: list[object] = []

        def runner(argv, *, cwd, check):
            calls.append(argv)
            return subprocess.CompletedProcess(argv, 0)

        observed = CACHE.acquire(
            self.repo,
            runner=runner,
        )
        self.assertEqual(observed, expected)
        self.assertEqual(calls, [CACHE.PREFLIGHT_ARGV])

    def test_verify_rejects_lake_preflight_failure_for_partial_cache(self) -> None:
        (self.artifact_root / "Mathlib/Tactic.olean").unlink()
        self._artifact(
            "Mathlib/Unrelated.olean", b"unrelated", b"unrelated-hash"
        )
        self._seal()

        def needs_build(argv, *, cwd, check):
            self.assertEqual(argv, CACHE.PREFLIGHT_ARGV)
            return subprocess.CompletedProcess(argv, 3)

        with self.assertRaisesRegex(CACHE.CacheError, "not already built"):
            CACHE.verify(self.repo, runner=needs_build)

    def test_checkout_mismatch_fails_before_lake_can_fetch(self) -> None:
        self._seal()
        (self.repo / ".lake/packages/mathlib/.git/HEAD").write_text(
            "0" * 40 + "\n", encoding="ascii"
        )
        with self.assertRaisesRegex(CACHE.CacheError, "not detached"):
            CACHE.verify(
                self.repo,
                runner=lambda *args, **kwargs: self.fail(
                    "Lake invoked with a mismatched checkout"
                ),
            )

    def test_rehash_metadata_census_rejects_same_size_olean_tamper(self) -> None:
        self._seal()
        target = self.artifact_root / "Mathlib/Tactic.olean"
        self.assertEqual(len(target.read_bytes()), len(b"EVIL-CONTENT"))
        target.write_bytes(b"EVIL-CONTENT")

        def rehash(argv, *, cwd, check):
            self.assertEqual(argv, CACHE.PREFLIGHT_ARGV)
            Path(str(target) + ".hash").write_bytes(b"rehash-detected-evil")
            return subprocess.CompletedProcess(argv, 0)

        with self.assertRaisesRegex(CACHE.CacheError, "census differs"):
            CACHE.verify(self.repo, runner=rehash)

    def test_forensic_precondition_rejects_receipts_or_oleans(self) -> None:
        with self.assertRaisesRegex(CACHE.CacheError, "repository-local Lake"):
            CACHE.assert_forensic(self.repo)
        shutil.rmtree(self.repo / ".lake")
        CACHE.assert_forensic(self.repo)
        (self.repo / ".lake").write_text("not a directory", encoding="utf-8")
        with self.assertRaisesRegex(CACHE.CacheError, "repository-local Lake"):
            CACHE.assert_forensic(self.repo)

    def test_default_and_forensic_workflows_are_separate(self) -> None:
        default = (REPO / ".github/workflows/foundation-ci.yml").read_text()
        forensic = (REPO / ".github/workflows/foundation-forensic.yml").read_text()
        gate = (REPO / "ci/check.sh").read_text()
        negative = (REPO / "ci/negative_test.sh").read_text()
        rung_negative = (REPO / "ci/rung_negative_test.sh").read_text()
        probe = (REPO / "ci/negative_probe.sh").read_text()

        self.assertIn("actions/cache@v4", default)
        self.assertIn("path: ~/.cache/mathlib/*.ltar", default)
        self.assertNotIn("path: ~/.cache/mathlib\n", default)
        self.assertNotIn("curl-*", default)
        self.assertNotIn(".lake/packages", default)
        self.assertIn("ci/lean_cache.py key", default)
        self.assertIn("ci/lean_cache.py acquire", default)
        self.assertNotIn("forensic-rebuild", default)
        self.assertIn("schedule:", forensic)
        self.assertIn("release:", forensic)
        self.assertIn("workflow_dispatch:", forensic)
        self.assertNotIn("actions/cache@", forensic)
        self.assertNotIn("lean_cache.py acquire", forensic)
        self.assertIn("FOUNDATION_LEAN_BUILD_MODE: forensic-rebuild", forensic)
        self.assertLess(
            gate.index('ci/lean_cache.py --repo "$PWD" verify'),
            gate.index("run_gate lean-build lake --no-cache build"),
        )
        for script in (negative, rung_negative):
            self.assertLess(
                script.index("source ci/negative_probe.sh"),
                script.index("run_negative_probe "),
            )
            self.assertNotIn("lake --no-cache build", script)
        self.assertLess(
            probe.index('ci/lean_cache.py --repo "$PWD" verify'),
            probe.index("lake --no-cache build"),
        )


if __name__ == "__main__":
    unittest.main()

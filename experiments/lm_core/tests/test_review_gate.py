"""Hostile controls for the single-use detached review transaction."""

from __future__ import annotations

import argparse
import importlib.util
import json
import os
from pathlib import Path
import shutil
import stat
import subprocess
import sys
import tempfile
import threading
import time
import unittest
from unittest import mock


ROOT = Path(__file__).resolve().parents[3]
MODULE_PATH = ROOT / "ci/review_gate.py"


def load_module(path=MODULE_PATH):
    spec = importlib.util.spec_from_file_location("tested_" + path.stem, path)
    if spec is None or spec.loader is None:
        raise RuntimeError("cannot load review gate")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


GATE = load_module()
SMOKE = load_module(ROOT / "ci/review_smoke.py")


def git(repo: Path, *arguments: str) -> str:
    result = subprocess.run(
        ["git", *arguments],
        cwd=repo,
        text=True,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        check=False,
    )
    if result.returncode:
        raise AssertionError(result.stderr)
    return result.stdout.strip()


def initialized_repo(root: Path) -> tuple[str, str]:
    root.mkdir()
    git(root, "init", "-b", "main")
    git(root, "config", "user.email", "review-gate@example.invalid")
    git(root, "config", "user.name", "Review Gate Test")
    (root / "tracked.txt").write_text("base\n", encoding="utf-8")
    (root / "program/packets").mkdir(parents=True)
    (root / "program/policy.json").write_text(
        json.dumps(
            {
                "active_stages": ["proposed"],
                "transitions": {"scout": ["proposed"], "proposed": []},
                "wip_limits": {
                    "active_packets": 5,
                    "by_work_kind": {"formal": 2},
                },
            }
        ),
        encoding="utf-8",
    )
    (root / "program/packets/TEST-REVIEW.json").write_text(
        json.dumps(
            {
                "id": "TEST-REVIEW",
                "stage": "proposed",
                "work_kind": "formal",
                "roles": {"author": "owner", "referee": "independent"},
                "write_scope": [
                    "candidate.txt",
                    "ci/review_gate.py",
                    "docs/referee_transcripts",
                ],
                "prerequisites": [],
            }
        ),
        encoding="utf-8",
    )
    git(root, "add", "tracked.txt", "program")
    git(root, "commit", "-m", "base")
    return git(root, "rev-parse", "HEAD"), git(root, "rev-parse", "HEAD^{tree}")


def private_control_root(parent: Path) -> Path:
    root = parent / "control"
    root.mkdir(mode=0o700)
    for name in (
        "readiness",
        "readiness-runs",
        "fuses-by-review",
        "fuses-by-candidate",
        "attestations",
        "cutovers",
    ):
        (root / name).mkdir(mode=0o700)
    return root


def dummy_readiness(candidate: str, tree: str, expected_main: str) -> dict[str, object]:
    return {
        "packet_id": "TEST-REVIEW",
        "candidate_commit": candidate,
        "candidate_tree": tree,
        "expected_main": expected_main,
        "owner_role": "author",
        "referee_report_path": "docs/referee_transcripts/TEST_REVIEW.md",
        "receipt_key": f"readiness/TEST-REVIEW.{candidate}.json",
        "receipt_sha256": "f" * 64,
    }


def write_green_readiness(
    repo: Path,
    root: Path,
    candidate: str,
    tree: str,
    expected_main: str,
) -> dict[str, object]:
    report = "docs/referee_transcripts/TEST_REVIEW.md"
    contract, blockers = GATE.immutable_readiness_contract(
        repo,
        packet_id="TEST-REVIEW",
        candidate=candidate,
        candidate_tree=tree,
        expected_main=expected_main,
        referee_report=report,
        owner_role="author",
    )
    if blockers:
        raise AssertionError(blockers)
    attempt = Path(tempfile.mkdtemp(prefix="synthetic.", dir=root / "readiness-runs"))
    attempt.chmod(0o700)
    runtime = GATE._python_binding(Path(sys.executable))
    identity = {
        "head": candidate,
        "tree": tree,
        "detached": False,
        "status_sha256": GATE.sha256_bytes(b""),
        "clean": True,
    }
    checks = []
    for index, (name, argv) in enumerate(
        GATE.readiness_commands(repo, Path(runtime["path"]))
    ):
        log = attempt / f"{index:02d}-{name}.log"
        log.write_bytes(b"green\n")
        log.chmod(0o600)
        checks.append(
            {
                "name": name,
                "argv": list(argv),
                "invocation": 1,
                "exit_status": 0,
                "elapsed_seconds": 0.1,
                "log_path": str(log),
                "log_bytes": log.stat().st_size,
                "log_sha256": GATE.sha256_file(log),
                "repository_before": identity,
                "repository_after": identity,
            }
        )
    controller = subprocess.run(
        ["git", "show", f"{candidate}:ci/review_gate.py"],
        cwd=repo,
        check=True,
        stdout=subprocess.PIPE,
    ).stdout
    record = {
        "schema_version": GATE.SCHEMA_VERSION,
        "kind": GATE.KIND_READINESS,
        "packet_id": "TEST-REVIEW",
        "candidate": {"commit": candidate, "tree": tree},
        "expected_main": expected_main,
        "owner_role": "author",
        "referee_report_path": report,
        "controller": {
            "commit": candidate,
            "source_path": "ci/review_gate.py",
            "source_sha256": GATE.sha256_bytes(controller),
        },
        "structural_contract": contract,
        "worktree_identity": identity,
        "runtime": runtime,
        "attempt_root": str(attempt),
        "checks": checks,
        "blockers": [],
        "checked_at": "2026-08-28T00:00:00+00:00",
        "status": "green",
        "review_eligible": True,
    }
    path = GATE.readiness_path(root, "TEST-REVIEW", candidate)
    GATE.atomic_replace_write(path, GATE.stable_json_bytes(record))
    _record, binding = GATE._validate_green_readiness(
        repo,
        root,
        packet_id="TEST-REVIEW",
        candidate=candidate,
        candidate_tree=tree,
        expected_main=expected_main,
        referee_report=report,
        owner_role="author",
    )
    return binding


class ReviewGateTests(unittest.TestCase):
    def test_review_and_candidate_fuses_are_both_single_use(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            root = private_control_root(parent)
            candidate = "a" * 40
            tree = "b" * 40
            expected_main = "c" * 40
            record, digest = GATE.consume_review_fuse(
                root,
                review_id="review-one",
                candidate=candidate,
                candidate_tree=tree,
                expected_main=expected_main,
                readiness=dummy_readiness(candidate, tree, expected_main),
                run_root=parent / "run",
            )
            review_path, candidate_path = GATE.fuse_paths(
                root, "review-one", candidate
            )
            self.assertEqual(review_path.read_bytes(), candidate_path.read_bytes())
            self.assertEqual(review_path.stat().st_ino, candidate_path.stat().st_ino)
            self.assertEqual(stat.S_IMODE(review_path.stat().st_mode), 0o600)
            self.assertEqual(digest, GATE.sha256_bytes(GATE.stable_json_bytes(record)))
            with self.assertRaisesRegex(GATE.ReviewGateError, "review gate already"):
                GATE.consume_review_fuse(
                    root,
                    review_id="review-one",
                    candidate="d" * 40,
                    candidate_tree=tree,
                    expected_main=expected_main,
                    readiness=dummy_readiness("d" * 40, tree, expected_main),
                    run_root=parent / "other",
                )
            # Simulate a crash between the authoritative record and its
            # candidate index.  The record scan must still burn the candidate.
            candidate_path.unlink()
            with self.assertRaisesRegex(GATE.ReviewGateError, "candidate already"):
                GATE.consume_review_fuse(
                    root,
                    review_id="review-two",
                    candidate=candidate,
                    candidate_tree=tree,
                    expected_main=expected_main,
                    readiness=dummy_readiness(candidate, tree, expected_main),
                    run_root=parent / "other",
                )

    def test_smoke_rejects_unrecordable_ids_and_baseline_drift(self) -> None:
        with mock.patch.dict(sys.modules), mock.patch.object(sys, "path", list(sys.path)):
            sys.path.insert(0, str(SMOKE.MEASUREMENT))
            import measure_foundation_tests as recorder

            base = ["test_foundationctl.A.first", "test_foundationctl.B.second"]
            for ids, reason in (
                ([], "no tests"),
                ([*base, "test_foundationctl_negative_probes.C.run"], "cannot register"),
                ([*base, base[0]], "duplicate"),
                (base[::-1], "reordered"),
                (base[:1], "missing"),
            ):
                with self.subTest(ids=ids), self.assertRaisesRegex(RuntimeError, reason):
                    SMOKE.check_ids(recorder, "foundation", ids, base)
            SMOKE.check_ids(recorder, "foundation", [*base, "test_foundationctl.C.run"], base)

    def test_smoke_detects_publisher_permission_and_reserve_failures(self) -> None:
        with mock.patch.object(SMOKE.subprocess, "run") as wrapper:
            with mock.patch.object(SMOKE.shutil, "disk_usage", return_value=argparse.Namespace(free=0)):
                with self.assertRaisesRegex(RuntimeError, "reserve"):
                    SMOKE.check_environment()
            previous = os.umask(0o077)
            try:
                with mock.patch.object(SMOKE.shutil, "disk_usage", return_value=argparse.Namespace(free=8 * 1024**3)):
                    with self.assertRaisesRegex(RuntimeError, "0444"):
                        SMOKE.check_environment()
            finally:
                os.umask(previous)
            wrapper.assert_not_called()

    def test_preflight_failure_cannot_spend_the_review_fuse(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            repo = parent / "repo"
            main, _ = initialized_repo(repo)
            git(repo, "switch", "-c", "candidate")
            (repo / "ci").mkdir()
            (repo / "ci/review_gate.py").write_bytes(MODULE_PATH.read_bytes())
            git(repo, "add", "ci/review_gate.py")
            git(repo, "commit", "-m", "candidate")
            candidate = git(repo, "rev-parse", "HEAD")
            tree = git(repo, "rev-parse", "HEAD^{tree}")
            root = GATE.control_root(repo)
            args = argparse.Namespace(
                repo=repo, review_id="preflight-red", packet="TEST-REVIEW",
                candidate=candidate, expected_main=main, owner_role="author",
                referee_report="docs/referee_transcripts/TEST_REVIEW.md",
                cache_source=parent, python=Path(sys.executable), output_root=parent / "run",
            )
            # A failed owner probe skips the slower checks and records the blocker.
            failed = {"exit_status": 1, "log_sha256": "a" * 64}
            with (
                mock.patch.object(GATE, "resolve_cert_python", return_value=args.python),
                mock.patch.object(GATE, "run_streamed", return_value=failed) as run,
                mock.patch("builtins.print"),
            ):
                self.assertEqual(GATE.run_readiness(args), 1)
            run.assert_called_once()
            self.assertEqual(run.call_args.kwargs["argv"], GATE.smoke_command(args.python))
            receipt = GATE.read_json(GATE.readiness_path(root, args.packet, candidate))
            self.assertFalse(receipt["review_eligible"])
            self.assertEqual(receipt["blockers"][0]["details"]["check"], "review-smoke")
            self.assertTrue(all(row["invocation"] == 0 for row in receipt["checks"][1:]))

            # Even a green owner can have different settings from the reviewer.
            write_green_readiness(repo, root, candidate, tree, main)
            with (
                mock.patch.object(GATE, "cache_source_path", return_value=parent),
                mock.patch.object(GATE, "resolve_cert_python", return_value=args.python),
                mock.patch.object(GATE, "run_streamed", return_value=failed) as run,
                mock.patch.object(GATE, "clone_cache") as clone,
                mock.patch.object(GATE, "consume_review_fuse") as consume,
            ):
                with self.assertRaisesRegex(GATE.ReviewGateError, "review-smoke"):
                    GATE.run_review(args)
            run.assert_called_once()
            self.assertEqual(run.call_args.kwargs["argv"], (*GATE.smoke_command(args.python), "--quick"))
            clone.assert_not_called()
            consume.assert_not_called()
            for path in GATE.fuse_paths(root, args.review_id, candidate):
                self.assertFalse(path.exists())

    def test_review_records_reject_duplicate_json_keys(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "record.json"
            path.write_text('{"review_id":"one","review_id":"two"}\n')
            path.chmod(0o600)
            with self.assertRaisesRegex(GATE.ReviewGateError, "cannot read"):
                GATE.read_json(path)

    def test_environment_sanitizer_removes_every_foundation_override(self) -> None:
        with mock.patch.dict(
            os.environ,
            {
                "FOUNDATION_OFFLINE": "1",
                "FOUNDATION_PYTHON": "/counterfeit/python",
                "FOUNDATION_TELEMETRY_OUTPUT_DIR": "/counterfeit/vault",
                "SAFE_UNRELATED": "kept",
            },
            clear=True,
        ):
            environment = GATE.sanitize_environment({"FOUNDATION_ALLOWED": "exact"})
        self.assertEqual(environment["SAFE_UNRELATED"], "kept")
        self.assertEqual(environment["FOUNDATION_ALLOWED"], "exact")
        self.assertNotIn("FOUNDATION_OFFLINE", environment)
        self.assertNotIn("FOUNDATION_PYTHON", environment)
        self.assertNotIn("FOUNDATION_TELEMETRY_OUTPUT_DIR", environment)

    def test_cert_python_keeps_the_venv_symlink_as_executed(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            repo = parent / "repo"
            repo.mkdir()
            executable = parent / "venv/bin/python"
            executable.parent.mkdir(parents=True)
            executable.symlink_to(Path(sys.executable).resolve())
            with mock.patch.object(
                GATE, "common_git_dir", return_value=parent / "git-common"
            ), mock.patch.object(
                GATE.subprocess, "run", return_value=mock.Mock(returncode=0)
            ):
                resolved = GATE.resolve_cert_python(repo, executable)
            self.assertEqual(resolved, executable.absolute())
            self.assertNotEqual(resolved, executable.resolve())

    def test_candidate_must_be_detached_exact_and_clean(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory) / "repo"
            commit, tree = initialized_repo(repo)
            with self.assertRaisesRegex(GATE.ReviewGateError, "not the exact clean detached"):
                GATE.require_exact_detached_candidate(repo, commit, tree)
            git(repo, "switch", "--detach", commit)
            identity = GATE.require_exact_detached_candidate(repo, commit, tree)
            self.assertTrue(identity["detached"])
            (repo / "tracked.txt").write_text("dirty\n", encoding="utf-8")
            with self.assertRaisesRegex(GATE.ReviewGateError, "not the exact clean detached"):
                GATE.require_exact_detached_candidate(repo, commit, tree)

    def test_cache_clone_verifier_rejects_shared_inode_and_accepts_copy(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            source = parent / "source"
            destination = parent / "destination"
            source.mkdir()
            (source / "nested").mkdir()
            (source / "nested/data").write_bytes(b"cache bytes")
            (source / "link").symlink_to("nested/data")
            shutil.copytree(source, destination, symlinks=True)
            summary = GATE.verify_cache_clone(source, destination)
            self.assertEqual(summary["regular_files"], 1)
            self.assertEqual(summary["symlinks"], 1)
            destination.unlink(missing_ok=True) if destination.is_symlink() else None
            shutil.rmtree(destination)
            destination.mkdir()
            (destination / "nested").mkdir()
            os.link(source / "nested/data", destination / "nested/data")
            (destination / "link").symlink_to("nested/data")
            with self.assertRaisesRegex(GATE.ReviewGateError, "shares an inode"):
                GATE.verify_cache_clone(source, destination)

    def test_repository_watcher_kills_on_mid_command_mutation(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            repo = parent / "repo"
            commit, tree = initialized_repo(repo)
            git(repo, "switch", "--detach", commit)
            identity = GATE.require_exact_detached_candidate(repo, commit, tree)

            def mutate() -> None:
                time.sleep(0.5)
                # Recreate the exact incident: HEAD becomes symbolic even though
                # it still names the same commit/tree and the files stay clean.
                git(repo, "switch", "main")

            actor = threading.Thread(target=mutate)
            actor.start()
            started = time.monotonic()
            with self.assertRaisesRegex(GATE.ReviewGateError, "identity changed"):
                GATE.run_streamed(
                    repo=repo,
                    argv=(sys.executable, "-c", "import time; time.sleep(30)"),
                    log_path=parent / "watch.log",
                    environment=GATE.sanitize_environment(),
                    expected_identity=identity,
                )
            actor.join()
            self.assertLess(time.monotonic() - started, 5.0)

    def test_exactly_once_suite_census_rejects_retry_or_omission(self) -> None:
        rows = [
            {"name": name, "argv": list(argv), "invocation": 1}
            for name, argv in GATE.SUITES
        ]
        GATE.validate_invocation_census(rows)
        retried = [dict(row) for row in rows]
        retried[0]["invocation"] = 2
        with self.assertRaisesRegex(GATE.ReviewGateError, "exactly once"):
            GATE.validate_invocation_census(retried)
        with self.assertRaisesRegex(GATE.ReviewGateError, "census differs"):
            GATE.validate_invocation_census(rows[:-1])

    def test_structural_readiness_surfaces_stage_wip_scope_and_role_blockers(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            repo = Path(directory) / "repo"
            main, _tree = initialized_repo(repo)
            git(repo, "switch", "-c", "candidate")
            packet_path = repo / "program/packets/TEST-REVIEW.json"
            packet = json.loads(packet_path.read_text(encoding="utf-8"))
            packet["stage"] = "scout"
            packet["roles"]["referee"] = packet["roles"]["author"]
            packet["write_scope"] = ["tracked.txt"]
            packet_path.write_text(json.dumps(packet), encoding="utf-8")
            for name in ("ACTIVE-ONE", "ACTIVE-TWO"):
                active = dict(packet)
                active.update(
                    {
                        "id": name,
                        "stage": "proposed",
                        "roles": {"author": name, "referee": f"fresh-{name}"},
                    }
                )
                (repo / f"program/packets/{name}.json").write_text(
                    json.dumps(active), encoding="utf-8"
                )
            (repo / "candidate.txt").write_text("candidate\n", encoding="utf-8")
            git(repo, "add", "program", "candidate.txt")
            git(repo, "commit", "-m", "blocked candidate")
            candidate = git(repo, "rev-parse", "HEAD")
            tree = git(repo, "rev-parse", "HEAD^{tree}")
            _contract, blockers = GATE.immutable_readiness_contract(
                repo,
                packet_id="TEST-REVIEW",
                candidate=candidate,
                candidate_tree=tree,
                expected_main=main,
                referee_report="docs/referee_transcripts/TEST_REVIEW.md",
                owner_role="author",
            )
            codes = {row["code"] for row in blockers}
            self.assertTrue(
                {
                    "packet_not_proposed",
                    "referee_not_independent",
                    "referee_report_out_of_scope",
                    "candidate_paths_out_of_scope",
                    "prospective_kind_wip_exceeded",
                }
                <= codes
            )

    def test_green_readiness_rejects_counterfeit_receipt_and_log(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            repo = parent / "repo"
            main, _tree = initialized_repo(repo)
            git(repo, "switch", "-c", "candidate")
            (repo / "candidate.txt").write_text("candidate\n", encoding="utf-8")
            (repo / "ci").mkdir()
            (repo / "ci/review_gate.py").write_bytes(b"controller\n")
            git(repo, "add", "candidate.txt", "ci/review_gate.py")
            git(repo, "commit", "-m", "candidate")
            candidate = git(repo, "rev-parse", "HEAD")
            tree = git(repo, "rev-parse", "HEAD^{tree}")
            root = GATE.control_root(repo)
            binding = write_green_readiness(repo, root, candidate, tree, main)
            self.assertEqual(binding["packet_id"], "TEST-REVIEW")
            receipt_path = root / str(binding["receipt_key"])
            receipt = GATE.read_json(receipt_path)
            receipt["review_eligible"] = False
            GATE.atomic_replace_write(receipt_path, GATE.stable_json_bytes(receipt))
            with self.assertRaisesRegex(GATE.ReviewGateError, "exact green"):
                GATE._validate_green_readiness(
                    repo,
                    root,
                    packet_id="TEST-REVIEW",
                    candidate=candidate,
                    candidate_tree=tree,
                    expected_main=main,
                    referee_report="docs/referee_transcripts/TEST_REVIEW.md",
                    owner_role="author",
                )
            binding = write_green_readiness(repo, root, candidate, tree, main)
            record = GATE.read_json(root / str(binding["receipt_key"]))
            Path(record["checks"][0]["log_path"]).write_bytes(b"counterfeit\n")
            with self.assertRaisesRegex(GATE.ReviewGateError, "readiness log changed"):
                GATE._validate_green_readiness(
                    repo,
                    root,
                    packet_id="TEST-REVIEW",
                    candidate=candidate,
                    candidate_tree=tree,
                    expected_main=main,
                    referee_report="docs/referee_transcripts/TEST_REVIEW.md",
                    owner_role="author",
                )

    def test_review_refuses_without_green_readiness_before_run_root_or_fuse(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            repo = parent / "repo"
            main, _tree = initialized_repo(repo)
            git(repo, "switch", "-c", "candidate")
            (repo / "candidate.txt").write_text("candidate\n", encoding="utf-8")
            git(repo, "add", "candidate.txt")
            git(repo, "commit", "-m", "candidate")
            args = argparse.Namespace(
                repo=repo,
                review_id="no-readiness",
                packet="TEST-REVIEW",
                candidate="HEAD",
                expected_main=main,
                referee_report="docs/referee_transcripts/TEST_REVIEW.md",
                owner_role="author",
                cache_source=parent,
                python=None,
                output_root=None,
                keep_worktrees=False,
            )
            root = GATE.control_root(repo)
            with mock.patch.object(
                GATE, "cache_source_path", return_value=parent
            ), mock.patch.object(
                GATE,
                "_validate_green_readiness",
                side_effect=GATE.ReviewGateError("readiness absent"),
            ), mock.patch.object(GATE, "_new_run_root") as new_run_root:
                with self.assertRaisesRegex(GATE.ReviewGateError, "readiness absent"):
                    GATE.run_review(args)
            new_run_root.assert_not_called()
            review_path, candidate_path = GATE.fuse_paths(
                root, "no-readiness", git(repo, "rev-parse", "HEAD")
            )
            self.assertFalse(review_path.exists())
            self.assertFalse(candidate_path.exists())

    def test_green_attestation_can_cut_over_once_under_exact_cas(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            parent = Path(directory)
            repo = parent / "repo"
            old, _old_tree = initialized_repo(repo)
            git(repo, "switch", "-c", "candidate")
            (repo / "candidate.txt").write_text("candidate\n", encoding="utf-8")
            (repo / "ci").mkdir()
            controller_bytes = b"test review controller\n"
            (repo / "ci/review_gate.py").write_bytes(controller_bytes)
            git(repo, "add", "candidate.txt", "ci/review_gate.py")
            git(repo, "commit", "-m", "candidate")
            candidate = git(repo, "rev-parse", "HEAD")
            candidate_tree = git(repo, "rev-parse", "HEAD^{tree}")
            git(repo, "switch", "main")
            root = GATE.control_root(repo)
            run_root = parent / "run"
            run_root.mkdir(mode=0o700)
            readiness = write_green_readiness(
                repo, root, candidate, candidate_tree, old
            )
            fuse, fuse_sha256 = GATE.consume_review_fuse(
                root,
                review_id="cutover-once",
                candidate=candidate,
                candidate_tree=candidate_tree,
                expected_main=old,
                readiness=readiness,
                run_root=run_root,
            )
            suites = []
            for name, argv in GATE.SUITES:
                log = run_root / f"{name}.log"
                log.write_bytes(b"green\n")
                log.chmod(0o600)
                suites.append(
                    {
                        "name": name,
                        "argv": list(argv),
                        "invocation": 1,
                        "exit_status": 0,
                        "log_path": str(log),
                        "log_bytes": log.stat().st_size,
                        "log_sha256": GATE.sha256_file(log),
                    }
                )
            attestation = {
                "schema_version": GATE.SCHEMA_VERSION,
                "kind": GATE.KIND_ATTESTATION,
                "review_id": "cutover-once",
                "candidate": {"commit": candidate, "tree": candidate_tree},
                "expected_main": old,
                "readiness": readiness,
                "controller": {
                    "commit": candidate,
                    "source_path": "ci/review_gate.py",
                    "source_sha256": GATE.sha256_bytes(controller_bytes),
                },
                "fuse": fuse,
                "fuse_sha256": fuse_sha256,
                "started_at": "2026-08-28T00:00:00+00:00",
                "finished_at": "2026-08-28T00:01:00+00:00",
                "run_root": str(run_root),
                "cache_clone": {
                    "regular_files": 1,
                    "symlinks": 0,
                    "directories": 1,
                    "canonical_manifest_sha256": "d" * 64,
                    "all_regular_inodes_distinct": True,
                    "all_bytes_and_symlink_targets_equal": True,
                },
                "preflight": [
                    {"name": name, "exit_status": 0}
                    for name in GATE.PREFLIGHT_NAMES
                ],
                "suites": suites,
                "outcome": "green",
                "cutover_eligible": True,
                "error": None,
            }
            GATE.exclusive_write(
                root / "attestations/cutover-once.json",
                GATE.stable_json_bytes(attestation),
            )
            args = argparse.Namespace(
                repo=repo, review_id="cutover-once", main_worktree=repo
            )
            git(repo, "commit", "--allow-empty", "-m", "main moved")
            moved = git(repo, "rev-parse", "HEAD")
            with self.assertRaisesRegex(GATE.ReviewGateError, "main moved"):
                GATE.cutover_review(args)
            self.assertFalse((root / "cutovers/cutover-once.json").exists())
            git(repo, "switch", "--detach", moved)
            git(repo, "update-ref", "refs/heads/main", old, moved)
            git(repo, "switch", "main")
            self.assertEqual(GATE.cutover_review(args), 0)
            self.assertEqual(git(repo, "rev-parse", "refs/heads/main"), candidate)
            self.assertEqual(git(repo, "rev-parse", "HEAD"), candidate)
            self.assertEqual(git(repo, "status", "--porcelain"), "")
            with self.assertRaisesRegex(GATE.ReviewGateError, "already consumed"):
                GATE.cutover_review(args)
            (run_root / "positive.log").write_bytes(b"counterfeit\n")
            with self.assertRaisesRegex(GATE.ReviewGateError, "suite log changed"):
                GATE._validate_green_attestation(
                    repo, root, "cutover-once"
                )

    def test_cli_exposes_no_retry_or_override_switch(self) -> None:
        help_text = GATE.build_parser().format_help()
        run_help = GATE.build_parser()._subparsers._group_actions[0].choices[
            "run"
        ].format_help()
        combined = help_text + run_help
        self.assertNotIn("--retry", combined)
        self.assertNotIn("--override", combined)
        self.assertNotIn("--force", combined)


if __name__ == "__main__":
    unittest.main()

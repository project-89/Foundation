from __future__ import annotations

import json
import hashlib
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from experiments.lm_core.command_center import research_executor as executor
from experiments.lm_core.command_center import work_objects


PROJECT_ROOT = Path(__file__).resolve().parents[3]


class ResearchExecutorTests(unittest.TestCase):
    def setUp(self) -> None:
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        self.repo = self.root / "repo"
        self.coord = self.root / "coord"
        self.repo.mkdir()
        subprocess.run(["git", "init", "-b", "main"], cwd=self.repo, check=True, capture_output=True)
        subprocess.run(["git", "config", "user.name", "Test"], cwd=self.repo, check=True)
        subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=self.repo, check=True)
        (self.repo / "marker.txt").write_text("base\n", encoding="utf-8")
        subprocess.run(["git", "add", "marker.txt"], cwd=self.repo, check=True)
        subprocess.run(["git", "commit", "-m", "base"], cwd=self.repo, check=True, capture_output=True)
        self.commit = self.git("rev-parse", "HEAD")
        self.tree = self.git("rev-parse", "HEAD^{tree}")
        self.fake_ctl = self.root / "foundationctl-fake"
        self.fake_ctl.write_text(
            """#!/usr/bin/env python3
import json, os, pathlib, sys
if os.environ.get('PYTHONDONTWRITEBYTECODE') != '1' or os.environ.get('PYTHONNOUSERSITE') != '1':
    print('control-plane Python isolation missing', file=sys.stderr)
    raise SystemExit(2)
command = sys.argv[1]
if command == 'session-start':
    role = sys.argv[sys.argv.index('--role') + 1]
    candidate_path = any(arg.startswith('program/living_mind/work_objects/lmw2-') and arg.endswith('/candidate') for arg in sys.argv)
    if role == 'builder' and not candidate_path:
        print('missing Candidate publication lease', file=sys.stderr)
        raise SystemExit(2)
    if role == 'executor' and candidate_path:
        print('scientific executor may not lease Candidate publication', file=sys.stderr)
        raise SystemExit(2)
    print('test-session')
    print('coord_home=/tmp/fake')
elif command == 'handoff':
    print('program/events/fake-handoff.json')
elif command == 'lm-work-object-publish':
    record = json.load(sys.stdin)
    relative = pathlib.Path('program/living_mind/work_objects') / record['work_id'] / 'candidate' / (record['object_sha256'] + '.json')
    relative.parent.mkdir(parents=True, exist_ok=True)
    relative.write_text(json.dumps(record, indent=2, sort_keys=True, ensure_ascii=False) + '\\n')
    print(json.dumps({'path': relative.as_posix(), 'object_sha256': record['object_sha256']}))
else:
    print(json.dumps({'ok': True, 'command': command}))
""",
            encoding="utf-8",
        )
        self.fake_ctl.chmod(0o755)

    def tearDown(self) -> None:
        self.temp.cleanup()

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=self.repo, text=True, check=True,
            stdout=subprocess.PIPE,
        ).stdout.strip()

    def spec(self, work_id: str, command_id: str, argv: list[str]) -> dict:
        environment_root = self.root / "environment-probe"
        environment_root.mkdir(exist_ok=True)
        _, environment = executor.safe_environment(environment_root)
        return {
            "work_id": work_id,
            "object_sha256": (work_id[-1] * 64),
            "display_id": f"TEST_{work_id[-4:].upper()}",
            "generation": 0,
            "scope": {"write_paths": [
                "experiments/output",
                f"experiments/receipts/{work_id}",
            ]},
            "exact_commands": [{
                "argv": argv,
                "command_id": command_id,
                "cwd": ".",
                "environment_sha256": environment["sha256"],
            }],
        }

    def execute(
        self,
        spec: dict,
        timeout: float = 5,
        max_output: int = 4096,
        *,
        seal_candidate: bool = True,
        allow_new_attempt: bool = False,
        scientific_readiness: bool = False,
    ):
        with mock.patch.dict(os.environ, {"FOUNDATIONCTL": str(self.fake_ctl)}):
            return executor.execute_once(
                repo_root=self.repo,
                coord_home=self.coord,
                spec=spec,
                command=spec["exact_commands"][0],
                authority_commit=self.commit,
                authority_tree=self.tree,
                actor="builder",
                provider="other",
                model="test",
                context_sha256="c" * 64,
                timeout_seconds=timeout,
                max_output_bytes=max_output,
                min_free_bytes=0,
                allow_new_attempt=allow_new_attempt,
                seal_candidate_after_run=seal_candidate,
                scientific_readiness=scientific_readiness,
            )

    def test_pass_and_failure_create_truthful_receipts_and_close_custody(self) -> None:
        passed = self.spec(
            "lmw2-" + "1" * 32,
            "PASS",
            [sys.executable, "-c", "import sys; print('alive'); print('warn', file=sys.stderr)"],
        )
        code, receipt = self.execute(passed)
        self.assertEqual(code, 0)
        self.assertEqual(receipt["outcome"], "passed")
        self.assertEqual(receipt["command_outcome"], "passed")
        self.assertEqual(receipt["exit_code"], 0)
        self.assertTrue(receipt["cleanup"]["activity_stopped"])
        self.assertTrue(receipt["cleanup"]["handoff"])
        self.assertEqual(Path(receipt["stdout"]["path"]).read_text().strip(), "alive")
        self.assert_candidate_is_truthful(receipt, passed)

        failed = self.spec(
            "lmw2-" + "2" * 32,
            "FAIL",
            [sys.executable, "-c", "import sys; print('nope', file=sys.stderr); sys.exit(7)"],
        )
        code, receipt = self.execute(failed)
        self.assertEqual(code, 1)
        self.assertEqual(receipt["outcome"], "failed")
        self.assertEqual(receipt["exit_code"], 7)
        self.assertFalse(receipt["credit"])
        self.assert_candidate_is_truthful(receipt, failed)

    def assert_candidate_is_truthful(self, receipt: dict, spec: dict) -> None:
        seal = receipt["candidate_seal"]
        self.assertEqual(seal["status"], "published")
        worktree = Path(receipt["worktree"])
        candidate = json.loads((worktree / seal["object_path"]).read_text(encoding="utf-8"))
        schema = json.loads((PROJECT_ROOT / "program/living_mind/candidate.schema.json").read_text())
        self.assertEqual(work_objects.schema_errors(candidate, schema), [])
        self.assertEqual(candidate["object_sha256"], work_objects.object_sha256(candidate))
        work_objects._validate_candidate_semantics(candidate, spec)
        work_objects.validate_candidate_git_seal(worktree, candidate)

    def integrate_candidate(self, receipt: dict) -> None:
        publication_commit = receipt["candidate_seal"]["publication_commit"]
        subprocess.run(
            ["git", "merge", "--ff-only", publication_commit],
            cwd=self.repo,
            check=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        self.commit = self.git("rev-parse", "HEAD")
        self.tree = self.git("rev-parse", "HEAD^{tree}")

    def test_focused_receipt_identity_separates_work_spec_generations(self) -> None:
        work_id = "lmw2-" + "d" * 32
        g0 = self.spec(
            work_id,
            "SAME_COMMAND",
            [sys.executable, "-c", "print('generation zero')"],
        )
        code, first = self.execute(g0)
        self.assertEqual(code, 0)
        self.assert_candidate_is_truthful(first, g0)
        first_worktree = Path(first["worktree"])
        first_candidate = json.loads(
            (first_worktree / first["candidate_seal"]["object_path"]).read_text(
                encoding="utf-8"
            )
        )
        first_path = first_candidate["focused_receipts"][0]["receipt_path"]
        first_raw = (first_worktree / first_path).read_bytes()
        self.assertTrue(
            first_path.endswith(
                f"/SAME_COMMAND.g0.{g0['object_sha256']}.operational.json"
            )
        )

        self.integrate_candidate(first)
        g1 = json.loads(json.dumps(g0))
        g1["generation"] = 1
        g1["object_sha256"] = "e" * 64
        code, second = self.execute(g1, allow_new_attempt=True)
        self.assertEqual(code, 0)
        self.assert_candidate_is_truthful(second, g1)
        second_worktree = Path(second["worktree"])
        second_candidate = json.loads(
            (second_worktree / second["candidate_seal"]["object_path"]).read_text(
                encoding="utf-8"
            )
        )
        second_path = second_candidate["focused_receipts"][0]["receipt_path"]
        self.assertTrue(
            second_path.endswith(
                f"/SAME_COMMAND.g1.{g1['object_sha256']}.operational.json"
            )
        )
        self.assertNotEqual(first_path, second_path)
        self.assertEqual((second_worktree / first_path).read_bytes(), first_raw)
        self.assertTrue((second_worktree / second_path).is_file())

    def test_exact_focused_receipt_identity_never_replaces_existing_evidence(self) -> None:
        spec = self.spec(
            "lmw2-" + "e" * 32,
            "NO_REPLACE",
            [sys.executable, "-c", "print('first authority')"],
        )
        code, first = self.execute(spec)
        self.assertEqual(code, 0)
        self.integrate_candidate(first)
        first_candidate = json.loads(
            (
                Path(first["worktree"])
                / first["candidate_seal"]["object_path"]
            ).read_text(encoding="utf-8")
        )
        receipt_path = first_candidate["focused_receipts"][0]["receipt_path"]

        code, replay = self.execute(spec, allow_new_attempt=True)
        self.assertEqual(code, 1)
        self.assertEqual(replay["outcome"], "candidate_error")
        self.assertEqual(replay["candidate_seal"]["status"], "error")
        self.assertIn("File exists", replay["candidate_seal"]["reason"])
        replay_worktree = Path(replay["worktree"])
        self.assertEqual(
            (replay_worktree / receipt_path).read_bytes(),
            (Path(first["worktree"]) / receipt_path).read_bytes(),
        )

    def test_historical_command_only_receipt_paths_remain_valid(self) -> None:
        spec = self.spec(
            "lmw2-" + "f" * 32,
            "LEGACY_PATH",
            [sys.executable, "-c", "print('historical')"],
        )
        command = spec["exact_commands"][0]
        legacy_path = (
            f"experiments/receipts/{spec['work_id']}/"
            f"{command['command_id']}.operational.json"
        )
        candidate = {
            "changed_paths": [legacy_path],
            "content_inventory": [{"path": legacy_path}],
            "focused_receipts": [{
                "argv_sha256": hashlib.sha256(
                    executor.stable_json(command["argv"]).encode()
                ).hexdigest(),
                "command_id": command["command_id"],
                "environment_sha256": command["environment_sha256"],
                "exit_code": 0,
                "passed": True,
                "receipt_path": legacy_path,
            }],
        }

        # The validator remains path-shape agnostic, so already sealed v1
        # Candidates retain their original meaning after the naming cutover.
        work_objects._validate_candidate_semantics(candidate, spec)
        historical = json.loads(
            (
                PROJECT_ROOT
                / "experiments/lm_core/tests/fixtures/work_objects/candidate.valid.json"
            ).read_text(encoding="utf-8")
        )
        schema = json.loads(
            (PROJECT_ROOT / "program/living_mind/candidate.schema.json").read_text()
        )
        self.assertNotIn(".g0.", historical["focused_receipts"][0]["receipt_path"])
        self.assertEqual(work_objects.schema_errors(historical, schema), [])

    def test_timeout_is_not_retried_and_output_is_bounded(self) -> None:
        timed = self.spec(
            "lmw2-" + "3" * 32,
            "TIMEOUT",
            [sys.executable, "-c", "import time; print('start', flush=True); time.sleep(5)"],
        )
        code, receipt = self.execute(timed, timeout=0.1)
        self.assertEqual(code, 124)
        self.assertEqual(receipt["outcome"], "timeout")
        with self.assertRaisesRegex(executor.ExecutionError, "already has a receipt"):
            self.execute(timed, timeout=0.1)

        loud = self.spec(
            "lmw2-" + "4" * 32,
            "LOUD",
            [sys.executable, "-c", "print('x' * 20000)"],
        )
        code, receipt = self.execute(loud, max_output=1024)
        self.assertEqual(code, 0)
        self.assertTrue(receipt["stdout_truncated"])
        self.assertEqual(receipt["stdout"]["bytes"], 1024)

    def test_main_advance_does_not_reset_one_shot_receipt(self) -> None:
        spec = self.spec(
            "lmw2-" + "7" * 32,
            "ONCE",
            [sys.executable, "-c", "print('once')"],
        )
        code, _ = self.execute(spec)
        self.assertEqual(code, 0)
        (self.repo / "later.txt").write_text("unrelated main movement\n", encoding="utf-8")
        subprocess.run(["git", "add", "later.txt"], cwd=self.repo, check=True)
        subprocess.run(
            ["git", "commit", "-m", "later authority"],
            cwd=self.repo,
            check=True,
            capture_output=True,
        )
        self.commit = self.git("rev-parse", "HEAD")
        self.tree = self.git("rev-parse", "HEAD^{tree}")
        with self.assertRaisesRegex(executor.ExecutionError, "main advance does not reset"):
            self.execute(spec)

    def test_formal_cache_is_verified_and_cloned_copy_on_write(self) -> None:
        source = self.repo / ".lake"
        source.mkdir()
        (source / "marker").write_text("verified\n", encoding="utf-8")
        worktree = self.root / "formal-worktree"
        worktree.mkdir()
        spec = self.spec("lmw2-" + "8" * 32, "FORMAL", ["lake", "env", "lean", "X.lean"])
        spec["controls"] = {"scheduling": {"resource_class": "formalization"}}

        verifier_calls: list[Path] = []

        def fake_run(argv, cwd, *, check=True):
            verifier_calls.append(cwd)
            return subprocess.CompletedProcess(argv, 0, stdout="Mathlib cache verified: key (8113 artifacts)\n", stderr="")

        def fake_clone(cache_source: Path, cache_target: Path) -> str:
            self.assertEqual(cache_source, source)
            shutil.copytree(cache_source, cache_target)
            return "test-clone"

        with mock.patch.object(executor, "run_command", side_effect=fake_run), mock.patch.object(
            executor, "_clone_tree_copy_on_write", side_effect=fake_clone
        ):
            result = executor.prepare_lean_cache(self.repo, worktree, spec)
        self.assertEqual(result["status"], "verified_copy_on_write")
        self.assertEqual(result["clone_method"], "test-clone")
        self.assertEqual(verifier_calls, [self.repo, worktree])
        self.assertEqual((worktree / ".lake/marker").read_text(), "verified\n")

    def test_nonformal_run_does_not_touch_lean_cache(self) -> None:
        spec = self.spec("lmw2-" + "9" * 32, "PLAIN", [sys.executable, "-c", "pass"])
        worktree = self.root / "plain-worktree"
        worktree.mkdir()
        self.assertEqual(
            executor.prepare_lean_cache(self.repo, worktree, spec),
            {"status": "not_required"},
        )
        self.assertFalse((worktree / ".lake").exists())

    def test_formal_environment_binds_login_elan_without_changing_plain_profile(self) -> None:
        plain = executor.safe_environment_profile()
        formal = executor.safe_environment_profile(formal=True)
        self.assertNotIn("ELAN_HOME", plain["variables"])
        self.assertEqual(formal["variables"]["ELAN_HOME"], "$ELAN_HOME")
        self.assertNotEqual(plain["sha256"], formal["sha256"])
        run_root = self.root / "formal-environment"
        run_root.mkdir()
        with mock.patch.object(
            executor.pwd,
            "getpwuid",
            return_value=mock.Mock(pw_dir=str(self.root / "login")),
        ):
            (self.root / "login/.elan").mkdir(parents=True)
            actual, record = executor.safe_environment(run_root, formal=True)
        self.assertEqual(actual["ELAN_HOME"], str((self.root / "login/.elan").resolve()))
        self.assertEqual(
            actual["PATH"],
            f"{(self.root / 'login/.elan').resolve()}/bin:{executor.BASE_EXECUTION_PATH}",
        )
        self.assertEqual(record, formal)

    def test_environment_profile_ignores_inherited_path(self) -> None:
        with mock.patch.dict(os.environ, {"PATH": "/hostile/agent/path"}):
            plain = executor.safe_environment_profile()
            formal = executor.safe_environment_profile(formal=True)
        with mock.patch.dict(os.environ, {"PATH": "/different/coordinator/path"}):
            self.assertEqual(executor.safe_environment_profile(), plain)
            self.assertEqual(executor.safe_environment_profile(formal=True), formal)
        self.assertEqual(plain["variables"]["PATH"], executor.BASE_EXECUTION_PATH)
        self.assertEqual(formal["variables"]["PATH"], executor.FORMAL_EXECUTION_PATH)

    def test_control_plane_environment_overrides_hostile_bytecode_settings(self) -> None:
        with mock.patch.dict(
            os.environ,
            {"PYTHONDONTWRITEBYTECODE": "0", "PYTHONNOUSERSITE": "0"},
        ):
            environment = executor._control_plane_environment()
            self.assertEqual(os.environ["PYTHONDONTWRITEBYTECODE"], "0")
            self.assertEqual(os.environ["PYTHONNOUSERSITE"], "0")
        self.assertEqual(environment["PYTHONDONTWRITEBYTECODE"], "1")
        self.assertEqual(environment["PYTHONNOUSERSITE"], "1")

    def test_environment_mismatch_is_operational_only(self) -> None:
        spec = self.spec(
            "lmw2-" + "6" * 32,
            "MISMATCH",
            [sys.executable, "-c", "print('operational only')"],
        )
        spec["exact_commands"][0]["environment_sha256"] = "e" * 64
        code, receipt = self.execute(spec)
        self.assertEqual(code, 0)
        self.assertEqual(receipt["candidate_seal"], {
            "status": "deferred",
            "reason": "actual_environment_does_not_match_registered_environment",
        })

    def test_scientific_run_has_immutable_executor_custody_and_no_candidate(self) -> None:
        spec = self.spec(
            "lmw2-" + "a" * 32,
            "SCIENCE",
            [sys.executable, "-c", "print('sealed science transport only')"],
        )
        spec["gate"] = "scientific"
        with self.assertRaisesRegex(executor.ExecutionError, "--no-seal-candidate"):
            self.execute(spec)
        with self.assertRaisesRegex(executor.ExecutionError, "retry override"):
            self.execute(spec, seal_candidate=False, allow_new_attempt=True)
        with self.assertRaisesRegex(executor.ExecutionError, "stream limit"):
            self.execute(
                spec,
                seal_candidate=False,
                max_output=executor.SCIENTIFIC_MAX_STREAM_BYTES + 1,
            )
        mismatch = json.loads(json.dumps(spec))
        mismatch["exact_commands"][0]["environment_sha256"] = "e" * 64
        with self.assertRaisesRegex(executor.ExecutionError, "environment contract mismatch"):
            self.execute(mismatch, seal_candidate=False)
        self.assertFalse(
            (
                self.coord
                / "research-runtime-v1"
                / "runs"
                / spec["work_id"]
            ).exists()
        )
        code, receipt = self.execute(spec, seal_candidate=False)
        self.assertEqual(code, 0)
        self.assertEqual(receipt["receipt_kind"], "operational_execution_v2")
        self.assertEqual(receipt["executor"]["role"], "executor")
        self.assertEqual(receipt["candidate_seal"], {"status": "not_attempted"})
        self.assertEqual(set(receipt["resources"]), {"wall_seconds", "cpu_seconds", "peak_rss_bytes"})
        run_dir = Path(receipt["stdout"]["path"]).parent
        for name in ("stdout.txt", "stderr.txt", "receipt.json"):
            self.assertEqual((run_dir / name).stat().st_mode & 0o222, 0)

    def test_scientific_readiness_receipt_does_not_spend_execution(self) -> None:
        spec = self.spec(
            "lmw2-" + "c" * 32,
            "SCIENCE_READINESS",
            [sys.executable, "-c", "import sys; sys.exit(2)"],
        )
        spec["gate"] = "scientific"
        code, readiness = self.execute(spec, scientific_readiness=True)
        self.assertEqual(code, 1)
        self.assertEqual(readiness["exit_code"], 2)
        self.assertEqual(readiness["execution_mode"], "candidate_readiness")
        self.assertEqual(readiness["executor"]["role"], "builder")
        self.assertEqual(
            executor.executed_command_ids(self.coord, spec["work_id"]),
            [],
        )
        self.assert_candidate_is_truthful(readiness, spec)

        code, scientific = self.execute(spec, seal_candidate=False)
        self.assertEqual(code, 1)
        self.assertEqual(scientific["execution_mode"], "scientific_execution")
        self.assertEqual(
            executor.executed_command_ids(self.coord, spec["work_id"]),
            ["SCIENCE_READINESS"],
        )

    def test_partial_or_malformed_scientific_attempt_blocks_replay(self) -> None:
        spec = self.spec(
            "lmw2-" + "b" * 32,
            "SCIENCE_PARTIAL",
            [sys.executable, "-c", "print('must not launch')"],
        )
        spec["gate"] = "scientific"
        attempt = (
            self.coord
            / "research-runtime-v1"
            / "runs"
            / spec["work_id"]
            / "partial-attempt"
        )
        attempt.mkdir(parents=True)
        (attempt / "state.json").write_text(
            json.dumps(
                {
                    "command_id": "SCIENCE_PARTIAL",
                    "stage": "preparing",
                    "work_id": spec["work_id"],
                }
            )
        )
        with self.assertRaisesRegex(executor.ExecutionError, "already has a receipt"):
            self.execute(spec, seal_candidate=False)
        self.assertEqual(
            executor.executed_command_ids(self.coord, spec["work_id"]),
            ["SCIENCE_PARTIAL"],
        )
        (attempt / "receipt.json").write_text('{"truncated":')
        with self.assertRaisesRegex(executor.ExecutionError, "malformed"):
            executor.executed_command_ids(self.coord, spec["work_id"])

    def test_stop_targets_one_exact_active_process(self) -> None:
        work_id = "lmw2-" + "5" * 32
        run_id = "run-stop-test"
        sleeper = shutil.which("sleep")
        if sleeper is None:
            self.fail("POSIX sleep executable is unavailable")
        self.assertNotEqual(Path(sleeper).resolve(), Path(sys.executable).resolve())
        process = subprocess.Popen(
            [sleeper, "60"],
            start_new_session=True,
        )
        self.assertEqual(os.getpgid(process.pid), process.pid)
        observed = subprocess.run(
            ["ps", "-p", str(process.pid), "-o", "lstart="],
            text=True, stdout=subprocess.PIPE, check=True,
        ).stdout.strip()
        run_dir = self.coord / "research-runtime-v1" / "runs" / work_id / run_id
        executor.atomic_json(run_dir / "state.json", {
            "command_id": "SLEEP",
            "pid": process.pid,
            "process_start_sha256": hashlib.sha256(observed.encode()).hexdigest(),
            "run_id": run_id,
            "stage": "running",
            "work_id": work_id,
        })
        request = executor.stop_execution(
            self.coord, work_id, run_id, "operator", "enough sleeping"
        )
        process.wait(timeout=5)
        self.assertEqual(process.returncode, -signal.SIGTERM)
        self.assertEqual(request["run_id"], run_id)
        self.assertTrue((run_dir / "stop-request.json").is_file())


if __name__ == "__main__":
    unittest.main()

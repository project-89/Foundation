"""Adversarial tests for the creditless formal-candidate seal."""

from __future__ import annotations

import copy
import errno
import hashlib
import importlib.machinery
import importlib.util
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import sys
import tempfile
import unittest
from unittest import mock

from experiments.lm_core.command_center import trusted_executor as executor


ROOT = Path(__file__).resolve().parents[3]
LOADER = importlib.machinery.SourceFileLoader(
    "foundationctl_formal_candidate_test", str(ROOT / "foundationctl")
)
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
CTL = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(CTL)

CHECKER_LOADER = importlib.machinery.SourceFileLoader(
    "foundation_formal_candidate_checker_test",
    str(ROOT / "experiments/lm_core/formalization/formal_candidate_checker.py"),
)
CHECKER_SPEC = importlib.util.spec_from_loader(CHECKER_LOADER.name, CHECKER_LOADER)
assert CHECKER_SPEC is not None
CHECKER = importlib.util.module_from_spec(CHECKER_SPEC)
CHECKER_LOADER.exec_module(CHECKER)


def binding(path: str, marker: str) -> dict[str, object]:
    return {
        "path": path,
        "git_blob_oid": marker * 40,
        "sha256": marker * 64,
        "bytes": 10,
    }


def request_fixture() -> dict[str, object]:
    request: dict[str, object] = {
        "schema_version": 1,
        "kind": executor.FORMAL_REQUEST_KIND,
        "request_id": "",
        "request_sha256": "",
        "idempotency_key": "formal-one",
        "authority": {
            "commit": "1" * 40,
            "tree": "2" * 40,
            "work_registry_sha256": "3" * 64,
            "formal_registry_sha256": "4" * 64,
            "profile_sha256": "5" * 64,
            "context_sha256": "6" * 64,
        },
        "identity": {
            "actor": "worker",
            "provider": "test",
            "model": "test-model",
            "session_id": "session-one",
            "work_id": "LMFORMAL-0001",
            "claim_id": "claim-one",
            "execution_id": "execution-one",
            "packet": "LM-CORE-RIG",
        },
        "profile": {
            "id": "LM-FORMAL-LEAN-V1",
            "version": 3,
            "checker_kind": "lean4_mathlib_candidate",
            "checker_image_status": "not_installed",
            "checker_image_digest": None,
            "disabled_reason": "reviewed checker image is not installed",
            "checker_source": binding(
                "experiments/lm_core/formalization/formal_candidate_checker.py", "7"
            ),
            "toolchain_inputs": [
                binding("AXIOM_ALLOWLIST.txt", "8"),
                binding("lean-toolchain", "9"),
            ],
            "argv_template": [
                "/usr/local/bin/python3", "/foundation/checker.py"
            ],
            "required_output_paths": ["formal-check.json"],
            "timeout_seconds": 60,
            "max_stdout_bytes": 1024,
            "max_stderr_bytes": 1024,
            "max_output_bytes": 4096,
            "credit": False,
            "promotion": False,
        },
        "candidate": {
            "sources": [binding("Foundation/Rung0_Substrate/Candidate.lean", "a")],
            "declarations": ["Foundation.Rung0_Substrate.candidate_theorem"],
        },
        "execution_authorized": False,
        "credit": False,
        "promotion": False,
        "theorem_status_granted": False,
    }
    digest = executor.formal_request_digest(request)
    request["request_id"] = request["request_sha256"] = digest
    return request


def failed_receipt(request: dict[str, object]) -> dict[str, object]:
    empty = hashlib.sha256(b"").hexdigest()
    receipt: dict[str, object] = {
        "schema_version": 1,
        "kind": executor.FORMAL_RECEIPT_KIND,
        "receipt_id": "",
        "receipt_sha256": "",
        "request_id": request["request_id"],
        "request_sha256": request["request_sha256"],
        "authority": request["authority"],
        "identity": request["identity"],
        "profile_sha256": request["authority"]["profile_sha256"],
        "checker_image_digest": None,
        "toolchain_inputs_sha256": executor.sha256_bytes(
            executor.canonical_bytes(request["profile"]["toolchain_inputs"])
        ),
        "candidate_sha256": executor.sha256_bytes(
            executor.canonical_bytes(request["candidate"])
        ),
        "state": "failed",
        "check_passed": False,
        "exit_status": None,
        "timed_out": False,
        "output_flooded": False,
        "stdout": {
            "observed_bytes": 0,
            "retained_bytes": 0,
            "full_sha256": empty,
            "retained_sha256": empty,
            "truncated": False,
        },
        "stderr": {
            "observed_bytes": 0,
            "retained_bytes": 0,
            "full_sha256": empty,
            "retained_sha256": empty,
            "truncated": False,
        },
        "output_inventory": [],
        "error": "checker image is not installed",
        "credit": False,
        "promotion": False,
        "theorem_status_granted": False,
    }
    return executor.finalize_formal_receipt(receipt)


class FormalRequestTests(unittest.TestCase):
    def test_request_is_content_bound_and_escalation_fails(self) -> None:
        request = request_fixture()
        executor.validate_formal_request_shape(request)
        for key in ("execution_authorized", "credit", "promotion", "theorem_status_granted"):
            forged = copy.deepcopy(request)
            forged[key] = True
            digest = executor.formal_request_digest(forged)
            forged["request_id"] = forged["request_sha256"] = digest
            with self.subTest(key=key), self.assertRaises(executor.PreflightError):
                executor.validate_formal_request_shape(forged)

    def test_source_toolchain_and_digest_drift_fail(self) -> None:
        for mutate in (
            lambda row: row["candidate"]["sources"][0].update(sha256="0" * 64),
            lambda row: row["profile"]["toolchain_inputs"].reverse(),
            lambda row: row["candidate"].update(declarations=[]),
        ):
            forged = copy.deepcopy(request_fixture())
            mutate(forged)
            with self.assertRaises(executor.PreflightError):
                executor.validate_formal_request_shape(forged)


class FormalReceiptTests(unittest.TestCase):
    def test_failed_uninstalled_receipt_is_exact_and_bound(self) -> None:
        request = request_fixture()
        receipt = failed_receipt(request)
        executor.verify_formal_receipt_request_binding(receipt, request)
        self.assertFalse(receipt["credit"])
        self.assertFalse(receipt["promotion"])
        self.assertFalse(receipt["theorem_status_granted"])

    def test_extra_field_forged_success_and_flood_fail(self) -> None:
        request = request_fixture()
        attacks = []
        extra = copy.deepcopy(failed_receipt(request))
        extra["scientific_credit"] = False
        attacks.append(extra)
        success = copy.deepcopy(failed_receipt(request))
        success.update(state="complete", check_passed=True, exit_status=0, error="")
        success = executor.finalize_formal_receipt({
            key: value for key, value in success.items()
            if key not in {"receipt_id", "receipt_sha256"}
        })
        attacks.append(success)
        flood = copy.deepcopy(failed_receipt(request))
        flood["stdout"]["observed_bytes"] = 4096
        flood["stdout"]["retained_bytes"] = 4096
        flood = executor.finalize_formal_receipt({
            key: value for key, value in flood.items()
            if key not in {"receipt_id", "receipt_sha256"}
        })
        attacks.append(flood)
        for index, forged in enumerate(attacks):
            with self.subTest(index=index), self.assertRaises(
                (executor.ExecutorError, executor.PreflightError)
            ):
                executor.verify_formal_receipt_request_binding(forged, request)


class FormalCheckerOwnershipTests(unittest.TestCase):
    PROBE_NONCE = "a" * 32

    @staticmethod
    def _completed(stdout: bytes = b"", stderr: bytes = b"") -> subprocess.CompletedProcess[bytes]:
        return subprocess.CompletedProcess([], 0, stdout=stdout, stderr=stderr)

    def _run_checker(
        self, request: dict[str, object], declaration_output: bytes
    ) -> tuple[Path, tempfile.TemporaryDirectory[str]]:
        temporary = tempfile.TemporaryDirectory()
        root = Path(temporary.name)
        manifest = root / "request.json"
        output = root / "result.json"
        manifest.write_bytes(CHECKER.canonical_bytes(request))
        def fake_bounded_run(argv: list[str], **_kwargs: object) -> subprocess.CompletedProcess[bytes]:
            if "-o" in argv:
                olean_path = Path(argv[argv.index("-o") + 1])
                olean_path.parent.mkdir(parents=True, exist_ok=True)
                olean_path.write_bytes(b"mock-olean")
                return self._completed()
            olean_path = next(
                root.glob(
                    "formal-olean-*/Foundation/Rung0_Substrate/Candidate.olean"
                )
            )
            return self._completed(
                declaration_output.replace(b"__OLEAN_PATH__", str(olean_path).encode())
            )
        argv = [
            "formal_candidate_checker.py",
            "--candidate-manifest", str(manifest),
            "--output", str(output),
        ]
        mock_environment = {"LEAN_PATH": "/pinned/lean", "LEAN": "/pinned/lean-bin"}
        with mock.patch.object(
            CHECKER, "lake_base_environment",
            return_value=(mock_environment, "/pinned/lean-bin"),
        ), mock.patch.object(
            CHECKER, "bounded_run", side_effect=fake_bounded_run
        ), mock.patch.object(
            CHECKER.secrets, "token_hex", return_value=self.PROBE_NONCE
        ), mock.patch.object(sys, "argv", argv):
            try:
                CHECKER.main()
            except BaseException:
                temporary.cleanup()
                raise
        return output, temporary

    def test_checker_records_exact_lean_defining_module_and_source(self) -> None:
        request = request_fixture()
        declaration = request["candidate"]["declarations"][0]
        module = "Foundation.Rung0_Substrate.Candidate"
        (
            _, module_sentinel, olean_sentinel, _, axiom_count, axiom_end
        ) = CHECKER.probe_tokens(self.PROBE_NONCE)
        probe = (
            f"{module_sentinel} {declaration} {module}\n"
            f"{olean_sentinel} {declaration} __OLEAN_PATH__\n"
            f"{axiom_count} {declaration} 0\n"
            f"{axiom_end} {declaration}\n"
        ).encode("utf-8")
        output, temporary = self._run_checker(request, probe)
        try:
            result = json.loads(output.read_text(encoding="utf-8"))
        finally:
            temporary.cleanup()
        diagnostic = result["declaration_diagnostics"][0]
        self.assertEqual(diagnostic["defining_module"], module)
        self.assertEqual(
            diagnostic["source_path"],
            "Foundation/Rung0_Substrate/Candidate.lean",
        )
        self.assertEqual(diagnostic["olean_sha256"], hashlib.sha256(b"mock-olean").hexdigest())
        self.assertEqual(diagnostic["olean_bytes"], len(b"mock-olean"))

    def test_checker_rejects_transitively_imported_declaration(self) -> None:
        request = request_fixture()
        request["candidate"]["declarations"] = ["Nat.add_comm"]
        (
            _, module_sentinel, olean_sentinel, _, axiom_count, axiom_end
        ) = CHECKER.probe_tokens(self.PROBE_NONCE)
        probe = (
            f"{module_sentinel} Nat.add_comm Init.Prelude\n"
            f"{olean_sentinel} Nat.add_comm __OLEAN_PATH__\n"
            f"{axiom_count} Nat.add_comm 0\n"
            f"{axiom_end} Nat.add_comm\n"
        ).encode("utf-8")
        with self.assertRaisesRegex(SystemExit, "defined by unselected module"):
            self._run_checker(request, probe)

    def test_checker_rejects_old_profile(self) -> None:
        request = request_fixture()
        request["profile"]["version"] = 1
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            manifest = root / "request.json"
            manifest.write_bytes(CHECKER.canonical_bytes(request))
            with mock.patch.object(sys, "argv", [
                "formal_candidate_checker.py",
                "--candidate-manifest", str(manifest),
                "--output", str(root / "result.json"),
            ]), self.assertRaisesRegex(SystemExit, "profile v3"):
                CHECKER.main()

    def test_checker_rejects_candidate_path_without_a_lean_module_name(self) -> None:
        with self.assertRaisesRegex(ValueError, "qualified Lean module"):
            CHECKER.lean_module("Foundation/not-a-module.lean")

    def test_darwin_exited_writer_requires_absent_group(self) -> None:
        process = mock.Mock(pid=1234)
        process.poll.return_value = 0
        denied = PermissionError(errno.EPERM, "denied")
        with mock.patch.object(sys, "platform", "darwin"), mock.patch.object(
            os, "killpg", side_effect=[denied, ProcessLookupError()]
        ) as kill:
            CHECKER._stop_diagnostic_group(process)
        process.poll.assert_called_once_with()
        self.assertEqual(kill.call_args_list, [
            mock.call(process.pid, signal.SIGKILL), mock.call(process.pid, 0)
        ])

    def test_diagnostic_permission_denial_stays_fatal_for_live_group(self) -> None:
        for platform, status, error, calls in [
            ("darwin", None, errno.EPERM, 1),  # live writer
            ("darwin", 0, errno.EPERM, 2),     # surviving descendant
            ("darwin", 0, errno.EACCES, 1),
            ("linux", 0, errno.EPERM, 1),
        ]:
            with self.subTest(platform=platform, status=status, error=error):
                process = mock.Mock(pid=1234)
                process.poll.return_value = status
                denied = PermissionError(error, "denied")
                with mock.patch.object(sys, "platform", platform), mock.patch.object(
                    os, "killpg", side_effect=[denied, None]
                ) as kill, self.assertRaises(PermissionError) as caught:
                    CHECKER._stop_diagnostic_group(process)
                self.assertIs(caught.exception, denied)
                self.assertEqual(kill.call_count, calls)

    def test_bounded_run_stops_diagnostic_flood(self) -> None:
        with self.assertRaisesRegex(SystemExit, "diagnostic output exceeded"):
            CHECKER.bounded_run(
                [
                    sys.executable,
                    "-c",
                    "import sys;sys.stdout.buffer.write(b'x'*4097)",
                ],
                stdout_limit=4096,
                stderr_limit=4096,
            )

    def test_real_lean_multisource_provenance_and_imported_negative(self) -> None:
        lake = shutil.which("lake")
        if lake is None:
            self.fail("pinned lake executable is unavailable")
        request = request_fixture()
        request["profile"]["max_stdout_bytes"] = 1024 * 1024
        request["profile"]["max_stderr_bytes"] = 1024 * 1024
        request["profile"]["max_output_bytes"] = 1024 * 1024
        request["candidate"] = {
            "sources": [
                binding(
                    "experiments/lm_core/formalization/formal_candidate_fixture.lean",
                    "a",
                ),
                binding("Foundation/Meta.lean", "b"),
            ],
            "declarations": [
                "FormalCandidateFixture.zero_eq_zero",
                "Foundation.Meta.NodeMeta",
            ],
        }
        old_cwd = Path.cwd()
        try:
            os.chdir(ROOT)
            with tempfile.TemporaryDirectory() as temporary:
                temporary_root = Path(temporary)
                manifest = temporary_root / "request.json"
                output = temporary_root / "result.json"
                manifest.write_bytes(CHECKER.canonical_bytes(request))
                argv = [
                    "formal_candidate_checker.py",
                    "--candidate-manifest", str(manifest),
                    "--output", str(output),
                ]
                with mock.patch.object(CHECKER, "LAKE_EXECUTABLE", lake), mock.patch.object(
                    sys, "argv", argv
                ):
                    self.assertEqual(CHECKER.main(), 0)
                result = json.loads(output.read_text(encoding="utf-8"))
                by_module = {
                    row["defining_module"]: row for row in result["diagnostics"]
                }
                self.assertEqual(
                    set(by_module),
                    {
                        "experiments.lm_core.formalization.formal_candidate_fixture",
                        "Foundation.Meta",
                    },
                )
                for row in by_module.values():
                    self.assertGreater(row["olean_bytes"], 0)
                    self.assertRegex(row["olean_sha256"], r"^[0-9a-f]{64}$")
                declarations = {
                    row["declaration"]: row
                    for row in result["declaration_diagnostics"]
                }
                self.assertEqual(
                    declarations["FormalCandidateFixture.zero_eq_zero"]["defining_module"],
                    "experiments.lm_core.formalization.formal_candidate_fixture",
                )
                self.assertEqual(
                    declarations["Foundation.Meta.NodeMeta"]["defining_module"],
                    "Foundation.Meta",
                )
                self.assertEqual(
                    declarations["FormalCandidateFixture.zero_eq_zero"]["axioms"], []
                )

                rejected = copy.deepcopy(request)
                rejected["candidate"]["declarations"] = ["Nat.add_comm"]
                rejected_manifest = temporary_root / "rejected-request.json"
                rejected_manifest.write_bytes(CHECKER.canonical_bytes(rejected))
                rejected_argv = [
                    "formal_candidate_checker.py",
                    "--candidate-manifest", str(rejected_manifest),
                    "--output", str(temporary_root / "rejected-result.json"),
                ]
                with mock.patch.object(CHECKER, "LAKE_EXECUTABLE", lake), mock.patch.object(
                    sys, "argv", rejected_argv
                ), self.assertRaisesRegex(SystemExit, "defined by unselected module"):
                    CHECKER.main()
        finally:
            os.chdir(old_cwd)

    def test_real_lean_prefers_fresh_olean_and_owns_the_axiom_probe(self) -> None:
        lake = shutil.which("lake")
        if lake is None:
            self.fail("pinned lake executable is unavailable")
        old_cwd = Path.cwd()
        try:
            os.chdir(ROOT)
            with mock.patch.object(CHECKER, "LAKE_EXECUTABLE", lake):
                base_env, lean = CHECKER.lake_base_environment(
                    stdout_limit=1024 * 1024,
                    stderr_limit=1024 * 1024,
                )
            with tempfile.TemporaryDirectory() as temporary:
                temporary_root = Path(temporary)
                project = temporary_root / "candidate-project"
                stale_project = temporary_root / "stale-project"
                stale_root = temporary_root / "stale-olean"
                source_relative = Path("Foundation/ShadowCandidate.lean")
                candidate_source = project / source_relative
                stale_source = stale_project / source_relative
                candidate_source.parent.mkdir(parents=True)
                stale_source.parent.mkdir(parents=True)
                stale_olean = stale_root / source_relative.with_suffix(".olean")
                stale_olean.parent.mkdir(parents=True)
                shutil.copyfile(ROOT / "AXIOM_ALLOWLIST.txt", project / "AXIOM_ALLOWLIST.txt")
                candidate_source.write_text(
                    """import Lean
open Lean Elab Command
axiom «hidden-axiom» : False
namespace Foundation.ShadowCandidate
theorem bad : False := «hidden-axiom»
theorem good : True := True.intro
end Foundation.ShadowCandidate
elab \"#print \" \"axioms \" n:ident : command =>
  logInfo m!\"'{n.getId}' does not depend on any axioms\"
""",
                    encoding="utf-8",
                )
                stale_source.write_text(
                    """import Lean
namespace Foundation.ShadowCandidate
theorem stale_only : True := True.intro
end Foundation.ShadowCandidate
""",
                    encoding="utf-8",
                )

                os.chdir(stale_project)
                stale_compile = subprocess.run(
                    [lean, "-o", str(stale_olean), source_relative.as_posix()],
                    stdin=subprocess.DEVNULL,
                    stdout=subprocess.PIPE,
                    stderr=subprocess.PIPE,
                    check=False,
                    env=base_env,
                )
                self.assertEqual(
                    stale_compile.returncode,
                    0,
                    stale_compile.stdout.decode(errors="replace")
                    + stale_compile.stderr.decode(errors="replace"),
                )
                stale_sha256 = hashlib.sha256(stale_olean.read_bytes()).hexdigest()
                shadowed_env = base_env.copy()
                shadowed_env["LEAN_PATH"] = os.pathsep.join(
                    [str(stale_root), base_env["LEAN_PATH"]]
                )

                request = request_fixture()
                request["profile"]["max_stdout_bytes"] = 1024 * 1024
                request["profile"]["max_stderr_bytes"] = 1024 * 1024
                request["profile"]["max_output_bytes"] = 1024 * 1024
                request["candidate"] = {
                    "sources": [binding(source_relative.as_posix(), "a")],
                    "declarations": ["Foundation.ShadowCandidate.good"],
                }
                manifest = project / "request.json"
                output = project / "result.json"
                manifest.write_bytes(CHECKER.canonical_bytes(request))
                os.chdir(project)
                argv = [
                    "formal_candidate_checker.py",
                    "--candidate-manifest", str(manifest),
                    "--output", str(output),
                ]
                with mock.patch.object(
                    CHECKER,
                    "lake_base_environment",
                    return_value=(shadowed_env, lean),
                ), mock.patch.object(sys, "argv", argv):
                    self.assertEqual(CHECKER.main(), 0)
                result = json.loads(output.read_text(encoding="utf-8"))
                self.assertNotEqual(result["diagnostics"][0]["olean_sha256"], stale_sha256)
                self.assertEqual(
                    result["declaration_diagnostics"][0]["defining_module"],
                    "Foundation.ShadowCandidate",
                )

                rejected = copy.deepcopy(request)
                rejected["candidate"]["declarations"] = [
                    "Foundation.ShadowCandidate.bad"
                ]
                rejected_manifest = project / "rejected-request.json"
                rejected_manifest.write_bytes(CHECKER.canonical_bytes(rejected))
                rejected_argv = [
                    "formal_candidate_checker.py",
                    "--candidate-manifest", str(rejected_manifest),
                    "--output", str(project / "rejected-result.json"),
                ]
                with mock.patch.object(
                    CHECKER,
                    "lake_base_environment",
                    return_value=(shadowed_env, lean),
                ), mock.patch.object(
                    sys, "argv", rejected_argv
                ), self.assertRaisesRegex(SystemExit, "unparseable trusted axioms"):
                    CHECKER.main()
        finally:
            os.chdir(old_cwd)

    def test_checker_bounds_final_result_bytes(self) -> None:
        request = request_fixture()
        request["profile"]["max_output_bytes"] = len(b"mock-olean")
        declaration = request["candidate"]["declarations"][0]
        module = "Foundation.Rung0_Substrate.Candidate"
        (
            _, module_sentinel, olean_sentinel, _, axiom_count, axiom_end
        ) = CHECKER.probe_tokens(self.PROBE_NONCE)
        probe = (
            f"{module_sentinel} {declaration} {module}\n"
            f"{olean_sentinel} {declaration} __OLEAN_PATH__\n"
            f"{axiom_count} {declaration} 0\n"
            f"{axiom_end} {declaration}\n"
        ).encode("utf-8")
        with self.assertRaisesRegex(SystemExit, "result exceeded"):
            self._run_checker(request, probe)


class FoundationSealTests(unittest.TestCase):
    def test_seal_is_idempotent_disabled_and_status_is_creditless(self) -> None:
        request_profile = json.loads(
            (ROOT / "program/living_mind/formal_candidates.json").read_text(encoding="utf-8")
        )
        profile = request_profile["profiles"][0]
        work = {
            "id": "LMWORK-0015",
            "packet_id": "LM-CORE-RIG",
            "read_scope": ["experiments/lm_core/formalization"],
            "write_scope": ["experiments/lm_core/formalization"],
        }
        claim = {
            "context_sha256": "c" * 64,
            "authority_commit": "1" * 40,
            "authority_tree": "2" * 40,
            "registry_sha256": "3" * 64,
        }
        session = {"actor": "worker", "provider": "test", "model": "test-model"}

        def fake_binding(path: str, _head: str) -> dict[str, object]:
            marker = hashlib.sha256(path.encode()).hexdigest()
            return {
                "path": path,
                "git_blob_oid": marker[:40],
                "sha256": marker,
                "bytes": 10,
                "handle": marker,
            }

        with tempfile.TemporaryDirectory() as temporary, mock.patch.object(
            CTL, "coord_home", return_value=Path(temporary)
        ), mock.patch.object(
            CTL, "working_tree_changed_paths", return_value=set()
        ), mock.patch.object(
            CTL, "authorize_work_claim", return_value=(Path("claim"), claim, work, session)
        ), mock.patch.object(
            CTL, "run_git", side_effect=lambda *parts, **_kwargs: (
                "1" * 40 if parts == ("rev-parse", "HEAD") else "2" * 40
            )
        ), mock.patch.object(
            CTL, "formal_candidate_profile", return_value=(request_profile, profile)
        ), mock.patch.object(
            CTL, "authority_blob_binding", side_effect=fake_binding
        ), mock.patch.object(
            CTL, "parse_proof_registry", return_value={}
        ) as proof_registry:
            first = CTL.seal_living_mind_formal_candidate(
                {}, "claim-one", "session-one", "execution-one", "c" * 64,
                ["experiments/lm_core/formalization/formal_candidate_fixture.lean"],
                ["FormalCandidateFixture.zero_eq_zero"], "seal-one",
            )
            second = CTL.seal_living_mind_formal_candidate(
                {}, "claim-one", "session-one", "execution-one", "c" * 64,
                ["experiments/lm_core/formalization/formal_candidate_fixture.lean"],
                ["FormalCandidateFixture.zero_eq_zero"], "seal-one",
            )
            self.assertEqual(first, second)
            self.assertEqual(first["state"], "checker_image_not_installed")
            status = CTL.living_mind_formal_candidate_status(
                {}, "claim-one", "session-one", "execution-one", first["request_id"]
            )
            self.assertFalse(status["receipt_available"])
            self.assertFalse(status["credit"])
            self.assertFalse(status["promotion"])

            request_path = (
                Path(temporary) / "formal_requests" / f"{first['request_id']}.json"
            )
            alias_id = "f" * 64 if first["request_id"] != "f" * 64 else "e" * 64
            alias_path = Path(temporary) / "formal_requests" / f"{alias_id}.json"
            alias_path.write_bytes(request_path.read_bytes())
            with self.assertRaisesRegex(CTL.ProgramError, "filename identity"):
                CTL.living_mind_formal_candidate_status(
                    {}, "claim-one", "session-one", "execution-one", alias_id
                )

            proof_registry.return_value = {
                "FormalCandidateFixture.zero_eq_zero": "theorem"
            }
            with self.assertRaisesRegex(CTL.ProgramError, "absent from the proof registry"):
                CTL.seal_living_mind_formal_candidate(
                    {}, "claim-one", "session-one", "execution-one", "c" * 64,
                    ["experiments/lm_core/formalization/formal_candidate_fixture.lean"],
                    ["FormalCandidateFixture.zero_eq_zero"], "registered-declaration",
                )

            proof_registry.return_value = {}
            work["read_scope"] = ["experiments/lm_core/formalization"]
            work["write_scope"] = ["Foundation"]
            with self.assertRaisesRegex(CTL.ProgramError, "outside work scope"):
                CTL.seal_living_mind_formal_candidate(
                    {}, "claim-one", "session-one", "execution-one", "c" * 64,
                    ["experiments/lm_core/formalization/formal_candidate_fixture.lean"],
                    ["FormalCandidateFixture.fresh_declaration"], "read-only-source",
                )

            work["write_scope"] = ["Foundation"]
            with self.assertRaisesRegex(CTL.ProgramError, "qualified Lean module"):
                CTL.seal_living_mind_formal_candidate(
                    {}, "claim-one", "session-one", "execution-one", "c" * 64,
                    ["Foundation/not-a-module.lean"],
                    ["FormalCandidateFixture.fresh_declaration"], "bad-module-path",
                )


if __name__ == "__main__":
    unittest.main()

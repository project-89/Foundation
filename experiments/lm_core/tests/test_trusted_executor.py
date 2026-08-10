"""Adversarial unit tests for the creditless trusted Docker executor."""

from __future__ import annotations

import copy
import hashlib
import io
import json
import os
from pathlib import Path
import subprocess
import tarfile
import tempfile
import unittest

from experiments.lm_core.command_center import trusted_executor as executor


def git(root: Path, *arguments: str) -> str:
    completed = subprocess.run(
        ["git", *arguments], cwd=root, stdout=subprocess.PIPE,
        stderr=subprocess.PIPE, text=True, check=True,
    )
    return completed.stdout.strip()


def make_tar(entries: list[tuple[str, bytes | str, str]]) -> bytes:
    """Build (name, payload-or-target, kind) entries for output attacks."""
    stream = io.BytesIO()
    with tarfile.open(fileobj=stream, mode="w") as archive:
        for name, value, kind in entries:
            member = tarfile.TarInfo(name)
            if kind == "file":
                assert isinstance(value, bytes)
                member.size = len(value)
                member.mode = 0o666
                archive.addfile(member, io.BytesIO(value))
            elif kind == "symlink":
                member.type = tarfile.SYMTYPE
                member.linkname = str(value)
                archive.addfile(member)
            elif kind == "hardlink":
                member.type = tarfile.LNKTYPE
                member.linkname = str(value)
                archive.addfile(member)
            elif kind == "fifo":
                member.type = tarfile.FIFOTYPE
                archive.addfile(member)
            elif kind == "directory":
                member.type = tarfile.DIRTYPE
                archive.addfile(member)
            else:
                raise AssertionError(kind)
    return stream.getvalue()


class RequestFixture:
    def __init__(self, directory: Path):
        self.root = directory.resolve() / "foundation"
        self.root.mkdir()
        git(self.root, "init", "-q")
        git(self.root, "config", "user.email", "test@example.invalid")
        git(self.root, "config", "user.name", "Trusted Executor Test")
        source = self.root / "experiments/lm_core/fixture.py"
        source.parent.mkdir(parents=True)
        source.write_bytes(b"print('fixture')\n")
        self.execution = {
            "enabled": True,
            "class": "scientific_creditless",
            "backend": "docker_desktop_v1",
            "image_digest": "sha256:" + "a" * 64,
            "argv": ["/usr/local/bin/python3", "experiments/lm_core/fixture.py"],
            "cwd": "/foundation",
            "environment": {
                "LANG": "C", "LC_ALL": "C", "PYTHONHASHSEED": "0",
                "PYTHONNOUSERSITE": "1", "TZ": "UTC",
                "PATH": "/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin",
            },
            "stdin": "empty", "network": "none", "timeout_seconds": 30,
            "resources": {"cpus": 1, "memory_bytes": 67_108_864, "pids": 16},
            "input_paths": ["experiments/lm_core/fixture.py"],
            "output_contract": {
                "required_paths": ["result.json"], "allow_extra": False,
                "max_files": 2, "max_total_bytes": 4096, "max_file_bytes": 4096,
            },
        }
        self.command_record = {
            "id": "LM-TEST-RUN", "title": "test", "profile": "registered_science",
            "argv": ["context-only"], "cwd": "FOUNDATION_ROOT", "timeout_seconds": 30,
            "mutation": "isolated_output_only", "execution": self.execution,
        }
        registry = {
            "schema_version": 1, "id": "fixture", "max_active_claims": 1,
            "concurrency_limits": [], "work_items": [], "commands": [self.command_record],
        }
        registry_path = self.root / executor.REGISTRY_PATH
        registry_path.parent.mkdir(parents=True)
        registry_path.write_bytes(executor.canonical_bytes(registry))
        git(self.root, "add", ".")
        git(self.root, "commit", "-qm", "fixture authority")
        commit = git(self.root, "rev-parse", "HEAD")
        tree = git(self.root, "rev-parse", "HEAD^{tree}")
        oid = git(self.root, "rev-parse", "HEAD:experiments/lm_core/fixture.py")
        source_bytes = source.read_bytes()
        self.context = "b" * 64
        self.request = {
            "schema_version": 1, "request_id": "", "request_sha256": "",
            "idempotency_key": "execution-one",
            "authority": {
                "commit": commit, "tree": tree,
                "registry_sha256": executor.sha256_bytes(registry_path.read_bytes()),
                "context_sha256": self.context,
            },
            "identity": {
                "actor": "foundation-ci", "provider": "trusted",
                "model": "none", "session_id": "session-one",
                "work_id": "LMWORK-TEST", "claim_id": "claim-one",
                "execution_id": "execution-one", "packet": "LM-CORE-RIG",
            },
            "command": {
                "id": self.command_record["id"],
                "command_record_sha256": executor.sha256_bytes(
                    executor.canonical_bytes(self.command_record)
                ),
                "class": self.execution["class"], "backend": self.execution["backend"],
                "image_digest": self.execution["image_digest"],
                "argv": self.execution["argv"], "cwd": self.execution["cwd"],
                "environment": self.execution["environment"],
                "stdin": self.execution["stdin"], "network": self.execution["network"],
                "timeout_seconds": self.execution["timeout_seconds"],
                "resources": self.execution["resources"],
                "input_bindings": [{
                    "path": "experiments/lm_core/fixture.py", "git_blob_oid": oid,
                    "sha256": executor.sha256_bytes(source_bytes), "bytes": len(source_bytes),
                }],
                "output_contract": self.execution["output_contract"],
            },
            "credit": False,
        }
        digest = executor.request_digest(self.request)
        self.request["request_id"] = digest
        self.request["request_sha256"] = digest

    @property
    def bytes(self) -> bytes:
        return executor.canonical_bytes(self.request)


class CanonicalRequestTests(unittest.TestCase):
    def test_duplicate_nonfinite_and_noncanonical_json_are_rejected(self) -> None:
        for data, pattern in (
            (b'{"a":1,"a":2}\n', "duplicate"),
            (b'{"a":NaN}\n', "non-finite"),
            (b'{"b":1, "a":2}\n', "canonical"),
        ):
            with self.subTest(data=data), self.assertRaisesRegex(executor.PreflightError, pattern):
                executor.strict_json(data)

    def test_request_digest_excludes_only_its_two_digest_fields(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            executor.validate_request_shape(fixture.request)
            changed = copy.deepcopy(fixture.request)
            changed["identity"]["actor"] = "different"
            self.assertNotEqual(executor.request_digest(changed), fixture.request["request_id"])

    def test_command_surface_rejects_shell_code_and_credit(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            for mutation, pattern in (
                (("command", "argv", ["/bin/sh", "script"]), "non-shell"),
                (("command", "argv", ["/usr/bin/python3", "-c", "print(1)"]), "code-string"),
                (("credit", None, True), "credit:false"),
            ):
                candidate = copy.deepcopy(fixture.request)
                first, second, value = mutation
                if second is None:
                    candidate[first] = value
                else:
                    candidate[first][second] = value
                digest = executor.request_digest(candidate)
                candidate["request_id"] = candidate["request_sha256"] = digest
                with self.subTest(mutation=mutation), self.assertRaisesRegex(
                    executor.PreflightError, pattern
                ):
                    executor.validate_request_shape(candidate)


class AuthorityAndMaterializationTests(unittest.TestCase):
    def test_clean_exact_authority_and_blob_materialize(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            checked = executor.verify_request(
                fixture.root, fixture.bytes, expected_context_sha256=fixture.context,
            )
            destination = Path(temporary) / "inputs"
            executor.materialize_inputs(fixture.root, checked, destination)
            target = destination / "experiments/lm_core/fixture.py"
            self.assertEqual(target.read_bytes(), b"print('fixture')\n")
            self.assertEqual(target.stat().st_mode & 0o777, 0o444)
            self.assertEqual(destination.stat().st_mode & 0o777, 0o555)

    def test_dirty_tree_and_forged_blob_fail_before_docker(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            (fixture.root / "untracked").write_text("dirt", encoding="utf-8")
            with self.assertRaisesRegex(executor.PreflightError, "dirty"):
                executor.verify_request(fixture.root, fixture.bytes)
            (fixture.root / "untracked").unlink()
            forged = copy.deepcopy(fixture.request)
            forged["command"]["input_bindings"][0]["sha256"] = "0" * 64
            digest = executor.request_digest(forged)
            forged["request_id"] = forged["request_sha256"] = digest
            with self.assertRaisesRegex(executor.PreflightError, "blob bytes drifted"):
                executor.verify_request(fixture.root, executor.canonical_bytes(forged))

    def test_command_record_drift_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            forged = copy.deepcopy(fixture.request)
            forged["command"]["timeout_seconds"] = 31
            digest = executor.request_digest(forged)
            forged["request_id"] = forged["request_sha256"] = digest
            with self.assertRaisesRegex(executor.PreflightError, "registry record"):
                executor.verify_request(fixture.root, executor.canonical_bytes(forged))


class DockerProjectionTests(unittest.TestCase):
    def test_input_helper_is_pinned_confined_and_volume_is_reverified(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            input_volume, collector, keeper = executor.deterministic_input_resource_names(
                fixture.request
            )
            for mode in ("extract", "archive"):
                argv = executor.build_input_helper_argv(
                    Path("/trusted/docker"), collector, input_volume, mode=mode
                )
                joined = "\0".join(argv)
                self.assertIn(executor.INPUT_HELPER_IMAGE_ID, argv)
                self.assertIn("--network\0none", joined)
                self.assertIn("--read-only", argv)
                self.assertNotIn("type=bind", joined)
                expected_user = "0:0"
                self.assertEqual(argv[argv.index("--user") + 1], expected_user)
            output_argv = executor.build_input_helper_argv(
                Path("/trusted/docker"), collector, input_volume,
                mode="archive", target="/output",
            )
            self.assertEqual(
                output_argv[output_argv.index("--user") + 1],
                executor.NON_ROOT_USER,
            )
            archive = executor.build_input_archive(fixture.root, fixture.request)
            executor.verify_input_archive(archive, fixture.request)
            wrong = make_tar([
                ("experiments/lm_core/fixture.py", b"wrong\n", "file")
            ])
            with self.assertRaisesRegex(executor.PreflightError, "differs"):
                executor.verify_input_archive(wrong, fixture.request)
            keeper_argv = executor.build_volume_keeper_argv(
                Path("/trusted/docker"), keeper, input_volume,
                executor.deterministic_resource_names(fixture.request)[1],
            )
            self.assertIn("--detach", keeper_argv)
            self.assertNotIn("type=bind", "\0".join(keeper_argv))

    def test_environment_is_order_independent_but_duplicate_and_drift_fail(self) -> None:
        self.assertEqual(
            executor.exact_docker_environment(["PATH=/bin", "LANG=C"]),
            {"LANG": "C", "PATH": "/bin"},
        )
        for candidate, pattern in (
            (["LANG=C", "LANG=en_US"], "duplicate"),
            (["LANG"], "malformed"),
            ("LANG=C", "unexpected shape"),
        ):
            with self.subTest(candidate=candidate), self.assertRaisesRegex(
                executor.PreflightError, pattern
            ):
                executor.exact_docker_environment(candidate)

    def test_projection_has_no_host_authority_surface(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            docker = Path("/trusted/docker")
            container, volume = executor.deterministic_resource_names(fixture.request)
            input_volume, _collector, _keeper = executor.deterministic_input_resource_names(
                fixture.request
            )
            argv = executor.build_docker_create_argv(
                docker, fixture.request, container, volume, input_volume,
            )
            joined = "\0".join(argv)
            for expected in (
                "--network\0none", "--read-only", "--user\0" + executor.NON_ROOT_USER,
                "--cap-drop\0ALL", "no-new-privileges=true", "noexec",
                f"type=volume,source={input_volume},target=/foundation,readonly",
                f"type=volume,source={volume},target=/output",
            ):
                self.assertIn(expected, joined)
            for forbidden in ("type=bind", "/var/run/docker.sock", "--privileged", "--device"):
                self.assertNotIn(forbidden, joined)

    def test_inspector_rejects_a_late_bind_mount(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            docker = Path("/trusted/docker")
            container, volume = executor.deterministic_resource_names(fixture.request)
            input_volume, _collector, _keeper = executor.deterministic_input_resource_names(
                fixture.request
            )
            argv = executor.build_docker_create_argv(
                docker, fixture.request, container, volume, input_volume
            )
            argv[argv.index("--mount") + 1] = "type=bind,source=/,target=/host"
            with self.assertRaisesRegex(executor.PreflightError, "host bind"):
                executor.inspect_docker_create_argv(
                    argv, docker, fixture.request, container, volume, input_volume
                )


class OutputValidationTests(unittest.TestCase):
    CONTRACT = {
        "required_paths": ["result.json"], "allow_extra": False,
        "max_files": 2, "max_total_bytes": 1024, "max_file_bytes": 1024,
    }

    def extract(self, archive: bytes, temporary: str) -> list[dict[str, object]]:
        archive_path = Path(temporary) / "output.tar"
        archive_path.write_bytes(archive)
        return executor.extract_validated_output_tar(
            archive_path, Path(temporary) / "out", self.CONTRACT,
        )

    def test_regular_declared_output_is_inventoried_exactly(self) -> None:
        payload = b'{"ok":true}\n'
        with tempfile.TemporaryDirectory() as temporary:
            inventory = self.extract(make_tar([("result.json", payload, "file")]), temporary)
            self.assertEqual(inventory, [{
                "path": "result.json", "bytes": len(payload),
                "sha256": hashlib.sha256(payload).hexdigest(), "mode": "0444",
            }])

    def test_symlink_hardlink_fifo_escape_extra_and_empty_dir_are_rejected(self) -> None:
        attacks = {
            "symlink": [("result.json", "/etc/passwd", "symlink")],
            "hardlink": [("result.json", "other", "hardlink")],
            "fifo": [("result.json", b"", "fifo")],
            "escape": [("../result.json", b"x", "file")],
            "extra": [("result.json", b"x", "file"), ("wish.json", b"x", "file")],
            "empty_dir": [("result.json", b"x", "file"), ("smuggled", b"", "directory")],
        }
        for name, entries in attacks.items():
            with self.subTest(attack=name), tempfile.TemporaryDirectory() as temporary:
                with self.assertRaises((executor.OutputViolation, executor.PreflightError)):
                    self.extract(make_tar(entries), temporary)

    def test_output_budget_is_enforced_before_materialization(self) -> None:
        contract = dict(self.CONTRACT, max_total_bytes=3, max_file_bytes=3)
        with tempfile.TemporaryDirectory() as temporary:
            archive_path = Path(temporary) / "output.tar"
            archive_path.write_bytes(make_tar([("result.json", b"four", "file")]))
            with self.assertRaisesRegex(executor.OutputViolation, "max_file_bytes"):
                executor.extract_validated_output_tar(
                    archive_path, Path(temporary) / "out", contract,
                )


class ReceiptTests(unittest.TestCase):
    def test_receipt_is_tamper_evident_and_creditless(self) -> None:
        receipt = executor.finalize_receipt({
            "schema_version": 1, "kind": "living_mind_creditless_run",
            "receipt_id": "", "receipt_sha256": "", "state": "complete",
            "output_inventory": [], "credit": False,
        })
        executor.verify_receipt_shape(receipt)
        forged = dict(receipt, credit=True)
        with self.assertRaisesRegex(executor.ExecutorError, "credit"):
            executor.verify_receipt_shape(forged)
        forged = dict(receipt, state="failed")
        with self.assertRaisesRegex(executor.ExecutorError, "digest"):
            executor.verify_receipt_shape(forged)


class _ImmediateProcess:
    def __init__(self, returncode: int = 0):
        self.returncode = returncode

    def poll(self) -> int:
        return self.returncode

    def wait(self, timeout: float | None = None) -> int:
        return self.returncode

    def kill(self) -> None:
        self.returncode = -9


class _FakeDocker(executor.DockerCLI):
    def __init__(self, binary: Path, request: dict, archive: bytes):
        super().__init__(binary)
        self.request = request
        self.image = request["command"]["image_digest"]
        self.archive = archive
        self.containers: set[str] = set()
        self.running_containers: set[str] = set()
        self.volumes: set[str] = set()
        self.starts = 0

    def run(self, arguments, *, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE):
        arguments = list(arguments)
        output = b""
        status = 0
        if arguments[:2] == ["image", "inspect"]:
            inspected = arguments[-1]
            output = (inspected + "\n").encode()
        elif arguments[:2] == ["volume", "create"]:
            self.volumes.add(arguments[-1])
            output = (arguments[-1] + "\n").encode()
        elif arguments and arguments[0] == "run":
            name = arguments[arguments.index("--name") + 1]
            self.containers.add(name)
            if "--detach" in arguments:
                self.running_containers.add(name)
            if "-c" in arguments:
                output = make_tar([
                    (
                        "experiments/lm_core/fixture.py",
                        b"print('fixture')\n",
                        "file",
                    )
                ])
        elif arguments and arguments[0] == "create":
            self.containers.add(arguments[arguments.index("--name") + 1])
            output = b"container-id\n"
        elif arguments[:2] == ["container", "inspect"]:
            if arguments[-1] not in self.containers:
                status = 1
            elif "{{.State.ExitCode}}" in arguments:
                output = b"0\n"
            elif "{{.State.Status}}" in arguments:
                output = (
                    b"running\n"
                    if arguments[-1] in self.running_containers
                    else b"exited\n"
                )
            else:
                name = arguments[-1]
                _container, volume = executor.deterministic_resource_names(self.request)
                input_volume, _collector, _keeper = executor.deterministic_input_resource_names(
                    self.request
                )
                command = self.request["command"]
                inspection = [{
                    "Name": "/" + name,
                    "Config": {
                        "Entrypoint": [command["argv"][0]], "Cmd": command["argv"][1:],
                        "Image": command["image_digest"], "WorkingDir": command["cwd"],
                        "User": executor.NON_ROOT_USER,
                        # Docker preserves image-defined key position when an
                        # explicit --env value overrides it.  Order is not an
                        # authority property; unique exact key/value equality is.
                        "Env": [
                            f"PATH={command['environment']['PATH']}",
                            *[
                                f"{key}={command['environment'][key]}"
                                for key in sorted(command["environment"])
                                if key != "PATH"
                            ],
                        ],
                        "OpenStdin": False, "AttachStdin": False,
                    },
                    "HostConfig": {
                        "NetworkMode": "none", "ReadonlyRootfs": True,
                        "Privileged": False, "PidsLimit": command["resources"]["pids"],
                        "Memory": command["resources"]["memory_bytes"],
                        "MemorySwap": command["resources"]["memory_bytes"],
                        "NanoCpus": int(command["resources"]["cpus"] * 1_000_000_000),
                        "CapDrop": ["ALL"], "SecurityOpt": ["no-new-privileges=true"],
                        "Binds": None, "Devices": [],
                        "LogConfig": {
                            "Type": "local",
                            "Config": {
                                "compress": "false",
                                "max-file": "1",
                                "max-size": str(executor.DEFAULT_LOG_LIMIT_BYTES),
                            },
                        },
                        "Tmpfs": {"/tmp": "rw,noexec,nosuid,nodev,size=16777216"},
                    },
                    "Mounts": [
                        {
                            "Type": "volume", "Name": input_volume,
                            "Destination": "/foundation", "RW": False,
                        },
                        {
                            "Type": "volume", "Name": volume,
                            "Destination": "/output", "RW": True,
                        },
                    ],
                }]
                output = json.dumps(inspection).encode() + b"\n"
        elif arguments[:2] == ["volume", "inspect"]:
            status = 0 if arguments[-1] in self.volumes else 1
        elif arguments[:2] == ["container", "rm"]:
            self.containers.discard(arguments[-1])
            self.running_containers.discard(arguments[-1])
        elif arguments[:2] == ["volume", "rm"]:
            self.volumes.discard(arguments[-1])
        result = subprocess.CompletedProcess(arguments, status, output, b"fake error" if status else b"")
        if check and status:
            raise executor.ExecutorError("fake docker failure")
        return result

    def run_input(self, arguments, input_bytes):
        self.last_input_archive = input_bytes
        return self.run(arguments)

    def popen(self, arguments, *, stdout, stderr):
        if arguments[:2] == ["start", "--attach"]:
            self.starts += 1
            stdout.write(b"child stdout\n")
            stderr.write(b"child stderr\n")
        elif arguments and arguments[0] in {"cp", "run"}:
            stdout.write(self.archive)
        return _ImmediateProcess()


class SupervisorMockTests(unittest.TestCase):
    def test_complete_run_is_sealed_and_idempotent_without_a_second_child(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary).resolve()
            fixture = RequestFixture(base)
            docker_path = base / "docker"
            docker_path.write_bytes(b"fake docker executable\n")
            docker_path.chmod(0o700)
            storage = base / "storage"
            storage.mkdir(mode=0o700)
            git_binary = executor._default_git_binary()
            supervisor = executor.TrustedExecutor(
                foundation_root=fixture.root, storage_root=storage,
                docker_binary=docker_path,
                docker_sha256=executor.sha256_bytes(docker_path.read_bytes()),
                git_binary=git_binary,
                git_sha256=executor.sha256_bytes(git_binary.read_bytes()),
                expected_context_sha256=fixture.context,
            )
            fake = _FakeDocker(
                docker_path, fixture.request,
                make_tar([("result.json", b'{"result":true}\n', "file")]),
            )
            supervisor.docker = fake
            first = supervisor.execute(fixture.bytes)
            self.assertEqual(first["state"], "complete")
            self.assertIs(first["credit"], False)
            self.assertEqual(fake.starts, 1)
            second = supervisor.execute(fixture.bytes)
            self.assertEqual(second["receipt_sha256"], first["receipt_sha256"])
            self.assertEqual(fake.starts, 1, "idempotent replay consumed the cohort twice")
            run_key = executor.sha256_bytes(b"execution-one")
            run_dir = storage / run_key
            self.assertEqual(run_dir.stat().st_mode & 0o777, 0o555)
            self.assertEqual((run_dir / "receipt.json").stat().st_mode & 0o777, 0o444)
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)


if __name__ == "__main__":
    unittest.main()

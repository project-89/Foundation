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
from unittest import mock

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
        git(self.root, "init", "-q", "-b", "main")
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
        self.publish()

    def publish(self, request: dict | None = None) -> Path:
        candidate = self.request if request is None else request
        common = Path(git(
            self.root, "rev-parse", "--path-format=absolute", "--git-common-dir"
        ))
        directory = common / "foundation-coordination-v1" / "run_requests"
        directory.mkdir(parents=True, exist_ok=True)
        path = directory / f"{candidate['request_sha256']}.json"
        path.write_bytes(executor.canonical_bytes(candidate))
        return path

    @property
    def bus_request_path(self) -> Path:
        common = Path(git(
            self.root, "rev-parse", "--path-format=absolute", "--git-common-dir"
        ))
        return (
            common / "foundation-coordination-v1" / "run_requests"
            / f"{self.request['request_sha256']}.json"
        )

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

    def test_only_clean_symbolic_main_without_hidden_index_flags_is_authority(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            source = "experiments/lm_core/fixture.py"

            git(fixture.root, "switch", "-q", "-c", "feature-alias")
            with self.assertRaisesRegex(executor.PreflightError, "symbolic HEAD refs/heads/main"):
                executor.verify_request(fixture.root, fixture.bytes)
            git(fixture.root, "switch", "-q", "main")

            git(fixture.root, "checkout", "-q", "--detach")
            with self.assertRaisesRegex(executor.PreflightError, "symbolic HEAD refs/heads/main"):
                executor.verify_request(fixture.root, fixture.bytes)
            git(fixture.root, "switch", "-q", "main")

            git(fixture.root, "update-index", "--assume-unchanged", source)
            with self.assertRaisesRegex(executor.PreflightError, "assume-unchanged"):
                executor.verify_request(fixture.root, fixture.bytes)
            git(fixture.root, "update-index", "--no-assume-unchanged", source)

            git(fixture.root, "update-index", "--skip-worktree", source)
            with self.assertRaisesRegex(executor.PreflightError, "skip-worktree"):
                executor.verify_request(fixture.root, fixture.bytes)
            git(fixture.root, "update-index", "--no-skip-worktree", source)

            original_run_git = executor._run_git

            def drift_local_main(root, *arguments, **kwargs):
                if arguments == (
                    "rev-parse", "--verify", "refs/heads/main^{commit}",
                ):
                    return b"0" * 40 + b"\n"
                return original_run_git(root, *arguments, **kwargs)

            with mock.patch.object(
                executor, "_run_git", side_effect=drift_local_main
            ), self.assertRaisesRegex(executor.PreflightError, "local main ref differs"):
                executor.verify_request(fixture.root, fixture.bytes)

    def test_request_must_be_the_exact_content_addressed_coordination_bus_object(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            expected = fixture.bus_request_path.read_bytes()
            fixture.bus_request_path.unlink()
            with self.assertRaisesRegex(executor.PreflightError, "coordination-bus run request"):
                executor.verify_request(fixture.root, fixture.bytes)

            fixture.bus_request_path.write_bytes(expected + b" ")
            with self.assertRaisesRegex(executor.PreflightError, "bytes differ"):
                executor.verify_request(fixture.root, fixture.bytes)

            fixture.bus_request_path.unlink()
            target = fixture.bus_request_path.with_suffix(".target")
            target.write_bytes(expected)
            fixture.bus_request_path.symlink_to(target)
            with self.assertRaisesRegex(executor.PreflightError, "missing, aliased"):
                executor.verify_request(fixture.root, fixture.bytes)

    def test_coordination_bus_object_rejects_hardlinks_and_read_time_identity_drift(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            fixture = RequestFixture(Path(temporary))
            second_name = fixture.bus_request_path.with_suffix(".hardlink")
            os.link(fixture.bus_request_path, second_name)
            with self.assertRaisesRegex(executor.PreflightError, "single-link"):
                executor.verify_request(fixture.root, fixture.bytes)
            second_name.unlink()

            original_identity = executor._stable_file_identity
            calls = 0

            def inject_post_read_drift(metadata):
                nonlocal calls
                calls += 1
                identity = original_identity(metadata)
                if calls == 3:
                    return (*identity[:-1], identity[-1] + 1)
                return identity

            with mock.patch.object(
                executor, "_stable_file_identity", side_effect=inject_post_read_drift
            ), self.assertRaisesRegex(executor.PreflightError, "changed while being read"):
                executor.verify_request(fixture.root, fixture.bytes)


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
                Path("/trusted/docker"), collector,
                executor.deterministic_resource_names(fixture.request)[1],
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
    def __init__(
        self,
        returncode: int | None = 0,
        stderr_bytes: bytes = b"",
        stdout_bytes: bytes = b"",
    ):
        self.returncode = returncode
        self.stdout = io.BytesIO(stdout_bytes)
        self.stderr = io.BytesIO(stderr_bytes)
        self.wait_called = False
        self.kill_called = False

    def poll(self) -> int | None:
        return self.returncode

    def wait(self, timeout: float | None = None) -> int:
        self.wait_called = True
        if self.returncode is None:
            raise subprocess.TimeoutExpired("fake", timeout)
        return self.returncode

    def kill(self) -> None:
        self.kill_called = True
        self.returncode = -9


class _FakeDocker(executor.DockerCLI):
    def __init__(self, binary: Path, request: dict, archive: bytes):
        super().__init__(binary)
        self.request = request
        self.image = request["command"]["image_digest"]
        self.archive = archive
        self.containers: set[str] = set()
        self.running_containers: set[str] = set()
        self.started_containers: set[str] = set()
        self.volumes: set[str] = set()
        self.volume_bytes: dict[str, bytes] = {}
        self.volume_owners: dict[str, str] = {}
        self.volume_options: dict[str, dict[str, str]] = {}
        self.container_mounts: dict[str, set[str]] = {}
        self.starts = 0

    @staticmethod
    def _mount_sources(arguments) -> set[str]:
        sources: set[str] = set()
        for index, token in enumerate(arguments[:-1]):
            if token != "--mount":
                continue
            fields = dict(
                field.split("=", 1)
                for field in arguments[index + 1].split(",")
                if "=" in field
            )
            if fields.get("type") == "volume" and "source" in fields:
                sources.add(fields["source"])
        return sources

    def run(self, arguments, *, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE):
        arguments = list(arguments)
        output = b""
        status = 0
        if arguments[:2] == ["image", "inspect"]:
            inspected = arguments[-1]
            output = (inspected + "\n").encode()
        elif arguments[:2] == ["volume", "create"]:
            name = arguments[-1]
            self.volumes.add(name)
            self.volume_bytes.setdefault(name, b"")
            raw_options = [
                arguments[index + 1]
                for index, token in enumerate(arguments[:-1])
                if token == "--opt"
            ]
            self.volume_options[name] = dict(
                option.split("=", 1) for option in raw_options
            )
            options = self.volume_options[name]["o"]
            parsed_options = dict(
                field.split("=", 1) for field in options.split(",") if "=" in field
            )
            self.volume_owners[name] = (
                f"{parsed_options.get('uid')}:{parsed_options.get('gid')}"
            )
            output = (name + "\n").encode()
        elif arguments and arguments[0] == "run":
            name = arguments[arguments.index("--name") + 1]
            self.containers.add(name)
            mounts = self._mount_sources(arguments)
            self.container_mounts[name] = mounts
            if "--detach" in arguments:
                self.running_containers.add(name)
            elif "-x" in arguments:
                if len(mounts) != 1:
                    status = 1
                else:
                    self.volume_bytes[next(iter(mounts))] = self.last_input_archive
            elif "-c" in arguments:
                if len(mounts) != 1:
                    status = 1
                else:
                    output = self.volume_bytes[next(iter(mounts))]
        elif arguments and arguments[0] == "create":
            name = arguments[arguments.index("--name") + 1]
            self.containers.add(name)
            self.container_mounts[name] = self._mount_sources(arguments)
            output = b"container-id\n"
        elif arguments[:2] == ["container", "inspect"]:
            if arguments[-1] not in self.containers:
                status = 1
                error = f"Error: No such container: {arguments[-1]}\n".encode()
            elif any(
                token == "{{.State.Status}}\t{{.State.StartedAt}}\t{{.State.ExitCode}}"
                for token in arguments
            ):
                name = arguments[-1]
                status_text = (
                    "running" if name in self.running_containers else "exited"
                )
                started_at = (
                    "2026-08-10T00:00:00.000000000Z"
                    if name in self.started_containers
                    else "0001-01-01T00:00:00Z"
                )
                output = f"{status_text}\t{started_at}\t0\n".encode()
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
            if status:
                error = f"Error: No such volume: {arguments[-1]}\n".encode()
            else:
                name = arguments[-1]
                output = json.dumps([{
                    "Name": name,
                    "Driver": "local",
                    "Options": self.volume_options.get(name, {}),
                }]).encode() + b"\n"
        elif arguments[:2] == ["container", "rm"]:
            name = arguments[-1]
            if name not in self.containers:
                status = 1
                error = f"Error: No such container: {name}\n".encode()
            else:
                self.containers.remove(name)
                self.running_containers.discard(name)
                self.started_containers.discard(name)
                self.container_mounts.pop(name, None)
        elif arguments[:2] == ["container", "kill"]:
            name = arguments[-1]
            if name not in self.containers:
                status = 1
                error = f"Error: No such container: {name}\n".encode()
            else:
                self.running_containers.discard(name)
        elif arguments[:2] == ["volume", "rm"]:
            name = arguments[-1]
            if name not in self.volumes:
                status = 1
                error = f"Error: No such volume: {name}\n".encode()
            elif any(name in mounts for mounts in self.container_mounts.values()):
                status = 1
                error = f"volume {name} is in use\n".encode()
            else:
                self.volumes.remove(name)
                self.volume_bytes.pop(name, None)
                self.volume_owners.pop(name, None)
                self.volume_options.pop(name, None)
        result = subprocess.CompletedProcess(
            arguments, status, output,
            error if status and "error" in locals() else (b"fake error" if status else b""),
        )
        if check and status:
            raise executor.ExecutorError("fake docker failure")
        return result

    def run_input(self, arguments, input_bytes):
        self.last_input_archive = input_bytes
        return self.run(arguments)

    def popen(self, arguments, *, stdout, stderr):
        if arguments[:2] == ["start", "--attach"]:
            self.starts += 1
            container = arguments[-1]
            self.started_containers.add(container)
            output_volumes = [
                volume for volume in self.container_mounts.get(container, set())
                if volume and not volume.endswith("-input")
            ]
            if len(output_volumes) == 1:
                self.volume_bytes[output_volumes[0]] = self.archive
            child_stdout = b"child stdout\n"
            child_stderr = b"child stderr\n"
            if stdout == subprocess.PIPE and stderr == subprocess.PIPE:
                return _ImmediateProcess(0, child_stderr, child_stdout)
            stdout.write(child_stdout)
            stderr.write(child_stderr)
        elif arguments and arguments[0] == "run":
            name = arguments[arguments.index("--name") + 1]
            self.containers.add(name)
            mounts = self._mount_sources(arguments)
            self.container_mounts[name] = mounts
            helper_error = b""
            helper_status = 0
            if any("target=/output" in token for token in arguments):
                source = next(iter(mounts)) if len(mounts) == 1 else ""
                if (
                    not source
                    or arguments[arguments.index("--user") + 1]
                    != self.volume_owners.get(source)
                ):
                    helper_error = b"permission denied\n"
                    helper_status = 1
                if (
                    len(mounts) != 1
                    or next(iter(mounts)) not in self.volumes
                    or not any(
                        keeper in self.running_containers
                        and next(iter(mounts)) in self.container_mounts.get(keeper, set())
                        for keeper in self.containers
                        if keeper.endswith("-keeper")
                    )
                ):
                    helper_error = b"output volume is not held by the keeper\n"
                    helper_status = 1
            helper_stdout = b""
            if helper_status == 0 and len(mounts) == 1:
                helper_stdout = self.volume_bytes.get(next(iter(mounts)), b"")
                if stdout != subprocess.PIPE:
                    stdout.write(helper_stdout)
            return _ImmediateProcess(helper_status, helper_error, helper_stdout)
        return _ImmediateProcess()


class _InspectFailureDocker(_FakeDocker):
    def run(self, arguments, *, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE):
        if list(arguments)[:2] in (["container", "inspect"], ["volume", "inspect"]):
            return subprocess.CompletedProcess(arguments, 125, b"", b"daemon unavailable\n")
        return super().run(arguments, check=check, stdout=stdout, stderr=stderr)


class _KeeperDiesAfterChildDocker(_FakeDocker):
    def popen(self, arguments, *, stdout, stderr):
        process = super().popen(arguments, stdout=stdout, stderr=stderr)
        if list(arguments)[:2] == ["start", "--attach"]:
            _input, _collector, keeper = executor.deterministic_input_resource_names(
                self.request
            )
            self.running_containers.discard(keeper)
        return process


class _HelperStderrFloodDocker(_FakeDocker):
    def popen(self, arguments, *, stdout, stderr):
        process = super().popen(arguments, stdout=stdout, stderr=stderr)
        if arguments and arguments[0] == "run" and any(
            "target=/output" in token for token in arguments
        ):
            return _ImmediateProcess(
                process.returncode,
                b"x" * (executor.HELPER_LOG_LIMIT_BYTES + 12345),
                process.stdout.read(),
            )
        return process


class _PrelaunchFailureDocker(_FakeDocker):
    def __init__(self, binary: Path, request: dict, archive: bytes):
        super().__init__(binary, request, archive)
        self.fail_keeper_inspect_once = False

    def run_input(self, arguments, input_bytes):
        super().run_input(arguments, input_bytes)
        self.fail_keeper_inspect_once = True
        raise executor.ExecutorError("injected input extractor failure")

    def run(self, arguments, *, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE):
        arguments = list(arguments)
        if (
            self.fail_keeper_inspect_once
            and arguments[:2] == ["container", "inspect"]
            and arguments[-1].endswith("-keeper")
        ):
            self.fail_keeper_inspect_once = False
            return subprocess.CompletedProcess(
                arguments, 125, b"", b"injected daemon inspection failure\n"
            )
        return super().run(arguments, check=check, stdout=stdout, stderr=stderr)


class _LiveOutputHelperDocker(_FakeDocker):
    def __init__(self, binary: Path, request: dict, archive: bytes):
        super().__init__(binary, request, archive)
        self.live_helper: _ImmediateProcess | None = None

    def popen(self, arguments, *, stdout, stderr):
        process = super().popen(arguments, stdout=stdout, stderr=stderr)
        if arguments and arguments[0] == "run" and any(
            "target=/output" in token for token in arguments
        ):
            self.live_helper = _ImmediateProcess(None, process.stderr.read())
            self.live_helper.stdout = io.BytesIO(process.stdout.read())
            return self.live_helper
        return process


class _FailOnceOutputVolumeRemovalDocker(_FakeDocker):
    def __init__(self, binary: Path, request: dict, archive: bytes):
        super().__init__(binary, request, archive)
        self.failed_output_removal = False

    def run(self, arguments, *, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE):
        arguments = list(arguments)
        _container, output_volume = executor.deterministic_resource_names(self.request)
        if (
            not self.failed_output_removal
            and arguments[:2] == ["volume", "rm"]
            and arguments[-1] == output_volume
        ):
            self.failed_output_removal = True
            return subprocess.CompletedProcess(
                arguments, 1, b"", b"injected output-volume removal failure\n"
            )
        return super().run(arguments, check=check, stdout=stdout, stderr=stderr)


class _FinalLogBurstDocker(_FakeDocker):
    def popen(self, arguments, *, stdout, stderr):
        process = super().popen(arguments, stdout=stdout, stderr=stderr)
        if list(arguments)[:2] == ["start", "--attach"]:
            if stdout == subprocess.PIPE and stderr == subprocess.PIPE:
                process.stdout = io.BytesIO(process.stdout.read() + b"s" * 257)
                process.stderr = io.BytesIO(process.stderr.read() + b"e" * 193)
            else:
                stdout.write(b"s" * 257)
                stderr.write(b"e" * 193)
        return process


class _AttachFailureDocker(_FakeDocker):
    def popen(self, arguments, *, stdout, stderr):
        if list(arguments)[:2] == ["start", "--attach"]:
            self.starts += 1
            return _ImmediateProcess(125, b"injected Docker attach failure\n")
        return super().popen(arguments, stdout=stdout, stderr=stderr)


class _SubstitutedVolumeDocker(_FakeDocker):
    def __init__(self, binary: Path, request: dict, archive: bytes):
        super().__init__(binary, request, archive)
        self.substituted = False

    def run(self, arguments, *, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE):
        result = super().run(
            arguments, check=check, stdout=stdout, stderr=stderr
        )
        arguments = list(arguments)
        if arguments[:2] == ["volume", "create"] and not self.substituted:
            self.substituted = True
            self.volume_options[arguments[-1]] = {
                "type": "none", "device": "/host", "o": "bind"
            }
        return result


def prepare_interrupted_run(
    supervisor: executor.TrustedExecutor,
    fake: _FakeDocker,
    fixture: RequestFixture,
    storage: Path,
) -> Path:
    """Materialize the durable state left by a crash after child launch."""
    container, volume = executor.deterministic_resource_names(fixture.request)
    input_volume, collector, keeper = executor.deterministic_input_resource_names(
        fixture.request
    )
    run_dir = storage / executor.sha256_bytes(b"execution-one")
    run_dir.mkdir(mode=0o700)
    executor._write_new(run_dir / "request.json", fixture.bytes, 0o444)
    now = executor.utc_now()
    executor._atomic_journal(run_dir / "journal.json", {
        "schema_version": 1,
        "request_sha256": fixture.request["request_sha256"],
        "container": container,
        "volume": volume,
        "input_volume": input_volume,
        "collector": collector,
        "keeper": keeper,
        "child_started": True,
        "state": "running",
        "started_at": now,
        "updated_at": now,
    })
    fake.containers.update({container, collector, keeper})
    fake.running_containers.update({container, keeper})
    fake.volumes.update({volume, input_volume})
    fake.volume_bytes.update({volume: b"", input_volume: b""})
    fake.volume_owners.update({
        volume: executor.NON_ROOT_USER,
        input_volume: "0:0",
    })
    fake.container_mounts.update({
        container: {volume, input_volume},
        collector: {input_volume},
        keeper: {volume, input_volume},
    })
    supervisor.docker = fake
    return run_dir


def install_pending_receipt(
    supervisor: executor.TrustedExecutor,
    request: dict,
    run_dir: Path,
    *,
    state: str = "failed",
) -> dict:
    """Install a digest-valid pending receipt into an interrupted journal."""
    stdout_path = run_dir / "stdout.bin"
    stderr_path = run_dir / "stderr.bin"
    stdout_path.touch(exist_ok=True)
    stderr_path.touch(exist_ok=True)
    container, volume = executor.deterministic_resource_names(request)
    input_volume, _collector, _keeper = executor.deterministic_input_resource_names(
        request
    )
    receipt = supervisor._new_receipt(
        request,
        started_at=executor.utc_now(),
        ended_at=executor.utc_now(),
        state=state,
        exit_status=0 if state == "complete" else None,
        timed_out=False,
        flooded=False,
        stdout_path=stdout_path,
        stderr_path=stderr_path,
        output_inventory=[],
        cleanup={
            "attempted": True,
            "container_removed": True,
            "collector_removed": True,
            "keeper_removed": True,
            "volume_removed": False,
            "input_volume_removed": True,
            "errors": ["injected pending cleanup failure"],
        },
        error=None if state == "complete" else "interrupted",
        recovered=False,
        create_argv=executor.build_docker_create_argv(
            supervisor.docker_binary, request, container, volume, input_volume
        ),
    )
    journal_path = run_dir / "journal.json"
    journal = json.loads(journal_path.read_text())
    journal.update({
        "state": "postlaunch_cleanup_failed",
        "pending_receipt": receipt,
        "updated_at": executor.utc_now(),
    })
    executor._atomic_journal(journal_path, journal)
    return receipt


class SupervisorMockTests(unittest.TestCase):
    def test_programmatic_execute_and_recover_require_the_coordination_bus_object(self) -> None:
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
            fake = _FakeDocker(docker_path, fixture.request, b"")
            supervisor.docker = fake

            fixture.bus_request_path.unlink()
            with self.assertRaisesRegex(executor.PreflightError, "coordination-bus run request"):
                supervisor.execute(fixture.bytes)
            self.assertEqual(fake.starts, 0)

            fixture.publish()
            prepare_interrupted_run(supervisor, fake, fixture, storage)
            fixture.bus_request_path.unlink()
            with self.assertRaisesRegex(executor.PreflightError, "coordination-bus run request"):
                supervisor.recover(fixture.bytes)
            self.assertEqual(fake.starts, 0)

    def test_first_journal_failure_rolls_back_and_does_not_wedge_idempotency(self) -> None:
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
            original_atomic_journal = executor._atomic_journal
            failed = False

            def fail_first_journal(path, value):
                nonlocal failed
                if path.name == "journal.json" and not failed:
                    failed = True
                    raise OSError("injected first-journal failure")
                return original_atomic_journal(path, value)

            with mock.patch.object(
                executor, "_atomic_journal", side_effect=fail_first_journal
            ), self.assertRaisesRegex(OSError, "first-journal failure"):
                supervisor.execute(fixture.bytes)
            run_dir = storage / executor.sha256_bytes(b"execution-one")
            self.assertFalse(run_dir.exists())
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)
            receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "complete")
            self.assertEqual(fake.starts, 1)

    def test_cleanup_never_treats_unknown_inspection_failure_as_absence(self) -> None:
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
            fake = _InspectFailureDocker(docker_path, fixture.request, b"")
            container, volume = executor.deterministic_resource_names(fixture.request)
            input_volume, collector, keeper = executor.deterministic_input_resource_names(
                fixture.request
            )
            fake.containers.update({container, collector, keeper})
            fake.volumes.update({volume, input_volume})
            supervisor.docker = fake
            cleanup = supervisor._cleanup(
                container, volume, input_volume, collector, keeper
            )
            self.assertEqual(len(cleanup["errors"]), 5)
            self.assertFalse(cleanup["container_removed"])
            self.assertFalse(cleanup["collector_removed"])
            self.assertFalse(cleanup["keeper_removed"])
            self.assertFalse(cleanup["volume_removed"])
            self.assertFalse(cleanup["input_volume_removed"])
            self.assertEqual(fake.containers, {container, collector, keeper})
            self.assertEqual(fake.volumes, {volume, input_volume})

    def test_idempotent_volume_substitution_is_rejected_before_child(self) -> None:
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
            fake = _SubstitutedVolumeDocker(docker_path, fixture.request, b"")
            supervisor.docker = fake
            with self.assertRaisesRegex(executor.PreflightError, "tmpfs/owner"):
                supervisor.execute(fixture.bytes)
            self.assertEqual(fake.starts, 0)
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_output_archive_checks_size_after_immediate_helper_exit(self) -> None:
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
            oversized = b"x" * (16 * 1024 * 1024 + 2)
            fake = _FakeDocker(docker_path, fixture.request, oversized)
            volume = "foundation-lm-" + "a" * 24
            keeper = "foundation-lm-" + "a" * 24 + "-keeper"
            fake.containers.add(keeper)
            fake.running_containers.add(keeper)
            fake.container_mounts[keeper] = {volume}
            fake.volumes.add(volume)
            fake.volume_bytes[volume] = oversized
            fake.volume_owners[volume] = executor.NON_ROOT_USER
            supervisor.docker = fake
            with self.assertRaisesRegex(executor.OutputViolation, "byte budget"):
                supervisor._copy_output_archive(
                    volume,
                    "foundation-lm-" + "a" * 24 + "-collector",
                    keeper,
                    base / "output.tar",
                    1,
                )
            self.assertLessEqual(
                (base / "output.tar").stat().st_size,
                1 + 16 * 1024 * 1024 + 1,
            )

    def test_full_run_rejects_final_burst_archive_and_cleans_every_resource(self) -> None:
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
            valid_tar = make_tar([("result.json", b'{"result":true}\n', "file")])
            fake = _FakeDocker(
                docker_path, fixture.request,
                valid_tar + b"\0" * (16 * 1024 * 1024 + 2048),
            )
            supervisor.docker = fake
            receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertIn("byte budget", receipt["error"])
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)
            self.assertFalse(receipt["credit"])

    def test_helper_stderr_is_capped_in_failed_sealed_receipt(self) -> None:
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
            fake = _HelperStderrFloodDocker(
                docker_path, fixture.request,
                make_tar([("result.json", b'{"result":true}\n', "file")]),
            )
            supervisor.docker = fake
            receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertIn("stderr byte limit", receipt["error"])
            diagnostic = receipt["output_helper_stderr"]
            self.assertTrue(diagnostic["present"])
            self.assertEqual(diagnostic["bytes"], executor.HELPER_LOG_LIMIT_BYTES)
            self.assertEqual(
                diagnostic["observed_bytes"],
                executor.HELPER_LOG_LIMIT_BYTES + 12345,
            )
            self.assertTrue(diagnostic["truncated"])
            self.assertEqual(
                diagnostic["full_sha256"],
                executor.sha256_bytes(
                    b"x" * (executor.HELPER_LOG_LIMIT_BYTES + 12345)
                ),
            )
            run_dir = storage / executor.sha256_bytes(b"execution-one")
            self.assertEqual(
                (run_dir / diagnostic["path"]).stat().st_size,
                executor.HELPER_LOG_LIMIT_BYTES,
            )
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_keeper_loss_after_child_exit_cannot_seal_complete(self) -> None:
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
            fake = _KeeperDiesAfterChildDocker(
                docker_path, fixture.request,
                make_tar([("result.json", b'{"result":true}\n', "file")]),
            )
            supervisor.docker = fake
            receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertIn("keeper stopped", receipt["error"])
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_attach_failure_without_proven_start_cannot_seal_complete(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            base = Path(temporary).resolve()
            fixture = RequestFixture(base)
            empty_contract = {
                "required_paths": [],
                "allow_extra": False,
                "max_files": 1,
                "max_total_bytes": 4096,
                "max_file_bytes": 4096,
            }
            fixture.execution["output_contract"] = empty_contract
            fixture.command_record["execution"] = fixture.execution
            registry_path = fixture.root / executor.REGISTRY_PATH
            registry = json.loads(registry_path.read_text())
            registry["commands"] = [fixture.command_record]
            registry_path.write_bytes(executor.canonical_bytes(registry))
            git(fixture.root, "add", executor.REGISTRY_PATH)
            git(fixture.root, "commit", "-qm", "allow empty-output attack fixture")
            fixture.request["authority"].update({
                "commit": git(fixture.root, "rev-parse", "HEAD"),
                "tree": git(fixture.root, "rev-parse", "HEAD^{tree}"),
                "registry_sha256": executor.sha256_bytes(registry_path.read_bytes()),
            })
            fixture.request["command"].update({
                "command_record_sha256": executor.sha256_bytes(
                    executor.canonical_bytes(fixture.command_record)
                ),
                "output_contract": empty_contract,
            })
            digest = executor.request_digest(fixture.request)
            fixture.request["request_id"] = digest
            fixture.request["request_sha256"] = digest
            fixture.publish()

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
            fake = _AttachFailureDocker(
                docker_path, fixture.request, make_tar([])
            )
            _container, output_volume = executor.deterministic_resource_names(
                fixture.request
            )
            fake.volume_bytes[output_volume] = make_tar([])
            supervisor.docker = fake
            receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertIsNone(receipt["exit_status"])
            self.assertIn("could not prove that the child ever started", receipt["error"])
            self.assertFalse(receipt["credit"])
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_prelaunch_cleanup_failure_keeps_recoverable_journal(self) -> None:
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
            fake = _PrelaunchFailureDocker(docker_path, fixture.request, b"")
            supervisor.docker = fake
            with self.assertRaisesRegex(executor.ExecutorError, "requiring explicit recover"):
                supervisor.execute(fixture.bytes)
            run_dir = storage / executor.sha256_bytes(b"execution-one")
            self.assertTrue((run_dir / "journal.json").is_file())
            self.assertEqual(
                json.loads((run_dir / "journal.json").read_text())["state"],
                "prelaunch_cleanup_failed",
            )
            with self.assertRaisesRegex(executor.ExecutorError, "positively proved"):
                supervisor.recover(fixture.bytes)
            self.assertFalse(run_dir.exists())
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_partial_helper_metadata_failure_cannot_skip_cleanup(self) -> None:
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
            original_atomic_journal = executor._atomic_journal

            def partial_metadata(path, value):
                if path.name == "output-helper.stderr.json":
                    path.write_bytes(b"{")
                    raise OSError("injected metadata fsync failure")
                return original_atomic_journal(path, value)

            with mock.patch.object(
                executor, "_atomic_journal", side_effect=partial_metadata
            ):
                receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertIn("output helper capture failed", receipt["error"])
            self.assertIn(
                "metadata unavailable",
                receipt["output_helper_stderr"]["capture_error"],
            )
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_thread_start_failure_reaps_helper_and_cleans_resources(self) -> None:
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
            fake = _LiveOutputHelperDocker(
                docker_path, fixture.request,
                make_tar([("result.json", b'{"result":true}\n', "file")]),
            )
            supervisor.docker = fake
            original_start = executor.threading.Thread.start

            def fail_helper_start(thread):
                if thread.name.startswith("foundation-lm-output-helper-"):
                    raise OSError("injected thread-start failure")
                return original_start(thread)

            with mock.patch.object(
                executor.threading.Thread,
                "start",
                autospec=True,
                side_effect=fail_helper_start,
            ):
                receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertIn("thread-start failure", receipt["error"])
            self.assertIsNotNone(fake.live_helper)
            assert fake.live_helper is not None
            self.assertTrue(fake.live_helper.kill_called)
            self.assertTrue(fake.live_helper.wait_called)
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_thread_constructor_failure_reaps_helper_and_cleans_resources(self) -> None:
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
            fake = _LiveOutputHelperDocker(
                docker_path, fixture.request,
                make_tar([("result.json", b'{"result":true}\n', "file")]),
            )
            supervisor.docker = fake
            original_thread = executor.threading.Thread

            def fail_helper_constructor(*args, **kwargs):
                if str(kwargs.get("name", "")).startswith(
                    "foundation-lm-output-helper-"
                ):
                    raise OSError("injected thread-constructor failure")
                return original_thread(*args, **kwargs)

            with mock.patch.object(
                executor.threading,
                "Thread",
                side_effect=fail_helper_constructor,
            ):
                receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertIn("thread-constructor failure", receipt["error"])
            self.assertIsNotNone(fake.live_helper)
            assert fake.live_helper is not None
            self.assertTrue(fake.live_helper.kill_called)
            self.assertTrue(fake.live_helper.wait_called)
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_missing_helper_metadata_is_disclosed_in_failed_receipt(self) -> None:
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
            original_atomic_journal = executor._atomic_journal

            def missing_metadata(path, value):
                if path.name == "output-helper.stderr.json":
                    raise OSError("injected absent metadata failure")
                return original_atomic_journal(path, value)

            with mock.patch.object(
                executor, "_atomic_journal", side_effect=missing_metadata
            ):
                receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertIn("metadata OSError", receipt["error"])
            self.assertIn(
                "metadata absent",
                receipt["output_helper_stderr"]["capture_error"],
            )
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_cleanup_failure_requires_recovery_before_receipt_is_sealed(self) -> None:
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
            fake = _FailOnceOutputVolumeRemovalDocker(
                docker_path, fixture.request,
                make_tar([("result.json", b'{"result":true}\n', "file")]),
            )
            supervisor.docker = fake
            with self.assertRaisesRegex(executor.ExecutorError, "explicit recover"):
                supervisor.execute(fixture.bytes)
            run_dir = storage / executor.sha256_bytes(b"execution-one")
            self.assertFalse((run_dir / "receipt.json").exists())
            self.assertEqual(
                json.loads((run_dir / "journal.json").read_text())["state"],
                "postlaunch_cleanup_failed",
            )
            recovered = supervisor.recover(fixture.bytes)
            self.assertEqual(recovered["state"], "failed")
            self.assertTrue(recovered["recovered"])
            self.assertFalse(recovered["cleanup"]["errors"])
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_immediate_final_log_burst_is_failed_and_retained_bounded(self) -> None:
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
            fake = _FinalLogBurstDocker(
                docker_path, fixture.request,
                make_tar([("result.json", b'{"result":true}\n', "file")]),
            )
            supervisor.docker = fake
            with mock.patch.object(executor, "DEFAULT_LOG_LIMIT_BYTES", 64):
                receipt = supervisor.execute(fixture.bytes)
            self.assertEqual(receipt["state"], "failed")
            self.assertTrue(receipt["output_flooded"])
            self.assertEqual(receipt["stdout"]["bytes"], 64)
            self.assertEqual(receipt["stderr"]["bytes"], 64)
            self.assertEqual(receipt["stdout"]["observed_bytes"], 270)
            self.assertEqual(receipt["stderr"]["observed_bytes"], 206)
            self.assertTrue(receipt["stdout"]["truncated"])
            self.assertTrue(receipt["stderr"]["truncated"])
            self.assertEqual(
                receipt["stdout"]["full_sha256"],
                executor.sha256_bytes(b"child stdout\n" + b"s" * 257),
            )
            self.assertEqual(
                receipt["stderr"]["full_sha256"],
                executor.sha256_bytes(b"child stderr\n" + b"e" * 193),
            )
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_oversized_logs_are_truncated_before_a_failing_fsync(self) -> None:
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
            fake = _FinalLogBurstDocker(
                docker_path, fixture.request,
                make_tar([("result.json", b'{"result":true}\n', "file")]),
            )
            supervisor.docker = fake
            real_fsync = executor.os.fsync
            failed = False

            def fail_first_post_child_fsync(descriptor):
                nonlocal failed
                if fake.starts and not failed:
                    failed = True
                    self.assertLessEqual(os.fstat(descriptor).st_size, 64)
                    raise OSError("injected bounded-log fsync failure")
                return real_fsync(descriptor)

            with mock.patch.object(
                executor, "DEFAULT_LOG_LIMIT_BYTES", 64
            ), mock.patch.object(
                executor.os, "fsync", side_effect=fail_first_post_child_fsync
            ):
                receipt = supervisor.execute(fixture.bytes)
            self.assertTrue(failed)
            self.assertEqual(receipt["state"], "failed")
            self.assertTrue(receipt["output_flooded"])
            self.assertIn("bounded-log fsync failure", receipt["error"])
            self.assertLessEqual(receipt["stdout"]["bytes"], 64)
            self.assertLessEqual(receipt["stderr"]["bytes"], 64)
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_interrupted_recovery_cleans_before_retrying_receipt_construction(self) -> None:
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
            fake = _FakeDocker(docker_path, fixture.request, b"")
            run_dir = prepare_interrupted_run(supervisor, fake, fixture, storage)
            original_new_receipt = supervisor._new_receipt
            calls = 0

            def fail_once(*args, **kwargs):
                nonlocal calls
                calls += 1
                if calls == 1:
                    raise OSError("injected first receipt read failure")
                return original_new_receipt(*args, **kwargs)

            with mock.patch.object(supervisor, "_new_receipt", side_effect=fail_once):
                recovered = supervisor.recover(fixture.bytes)
            self.assertEqual(calls, 2)
            self.assertEqual(recovered["state"], "failed")
            self.assertTrue(recovered["recovered"])
            self.assertIn("first receipt read failure", recovered["error"])
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)
            self.assertEqual(
                json.loads((run_dir / "journal.json").read_text())["state"],
                "sealed",
            )

    def test_interrupted_recovery_retains_journal_if_receipt_cannot_be_built(self) -> None:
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
            fake = _FakeDocker(docker_path, fixture.request, b"")
            run_dir = prepare_interrupted_run(supervisor, fake, fixture, storage)
            with mock.patch.object(
                supervisor,
                "_new_receipt",
                side_effect=OSError("injected persistent receipt failure"),
            ), self.assertRaisesRegex(executor.ExecutorError, "could not seal"):
                supervisor.recover(fixture.bytes)
            self.assertFalse((run_dir / "receipt.json").exists())
            self.assertEqual(
                json.loads((run_dir / "journal.json").read_text())["state"],
                "postlaunch_receipt_failed",
            )
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_interrupted_recovery_cleanup_failure_requires_second_recover(self) -> None:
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
            fake = _FailOnceOutputVolumeRemovalDocker(
                docker_path, fixture.request, b""
            )
            run_dir = prepare_interrupted_run(supervisor, fake, fixture, storage)
            with self.assertRaisesRegex(executor.ExecutorError, "resource absence"):
                supervisor.recover(fixture.bytes)
            self.assertFalse((run_dir / "receipt.json").exists())
            self.assertEqual(
                json.loads((run_dir / "journal.json").read_text())["state"],
                "postlaunch_cleanup_failed",
            )
            self.assertTrue(fake.volumes)
            recovered = supervisor.recover(fixture.bytes)
            self.assertEqual(recovered["state"], "failed")
            self.assertTrue(recovered["recovered"])
            self.assertFalse(recovered["cleanup"]["errors"])
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_invalid_pending_receipt_cannot_skip_cleanup(self) -> None:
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
            fake = _FakeDocker(docker_path, fixture.request, b"")
            run_dir = prepare_interrupted_run(supervisor, fake, fixture, storage)
            journal_path = run_dir / "journal.json"
            journal = json.loads(journal_path.read_text())
            journal["state"] = "postlaunch_cleanup_failed"
            journal["updated_at"] = executor.utc_now()
            executor._atomic_journal(journal_path, journal)
            with self.assertRaisesRegex(executor.ExecutorError, "pending receipt was invalid"):
                supervisor.recover(fixture.bytes)
            self.assertFalse((run_dir / "receipt.json").exists())
            self.assertEqual(
                json.loads(journal_path.read_text())["state"],
                "postlaunch_receipt_failed",
            )
            self.assertFalse(fake.containers)
            self.assertFalse(fake.volumes)

    def test_foreign_or_complete_pending_receipt_cannot_be_sealed(self) -> None:
        for kind in ("foreign", "complete"):
            with self.subTest(kind=kind), tempfile.TemporaryDirectory() as temporary:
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
                fake = _FakeDocker(docker_path, fixture.request, b"")
                run_dir = prepare_interrupted_run(supervisor, fake, fixture, storage)
                pending_request = fixture.request
                pending_state = "complete" if kind == "complete" else "failed"
                if kind == "foreign":
                    pending_request = copy.deepcopy(fixture.request)
                    pending_request["identity"]["execution_id"] = "foreign-execution"
                    digest = executor.request_digest(pending_request)
                    pending_request["request_id"] = digest
                    pending_request["request_sha256"] = digest
                install_pending_receipt(
                    supervisor, pending_request, run_dir, state=pending_state
                )
                with self.assertRaisesRegex(
                    executor.ExecutorError, "pending receipt was invalid"
                ):
                    supervisor.recover(fixture.bytes)
                self.assertFalse((run_dir / "receipt.json").exists())
                self.assertEqual(
                    json.loads((run_dir / "journal.json").read_text())["state"],
                    "postlaunch_receipt_failed",
                )
                self.assertFalse(fake.containers)
                self.assertFalse(fake.volumes)

    def test_recover_rejects_same_idempotency_key_for_different_request(self) -> None:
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
            original = supervisor.execute(fixture.bytes)
            changed = copy.deepcopy(fixture.request)
            changed["identity"]["execution_id"] = "different-execution"
            digest = executor.request_digest(changed)
            changed["request_id"] = changed["request_sha256"] = digest
            fixture.publish(changed)
            with self.assertRaisesRegex(executor.ExecutorError, "different request"):
                supervisor.recover(executor.canonical_bytes(changed))
            self.assertEqual(fake.starts, 1)
            self.assertEqual(original["request_sha256"], fixture.request["request_sha256"])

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

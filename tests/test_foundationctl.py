import copy
import fcntl
import hashlib
import importlib.machinery
import importlib.util
import inspect
import json
import os
import subprocess
import shutil
import sys
import tempfile
import time
import tomllib
import unittest
from contextlib import ExitStack, redirect_stderr, redirect_stdout
from io import StringIO
from pathlib import Path
from types import SimpleNamespace
from unittest import mock


ROOT = Path(__file__).resolve().parents[1]
LOADER = importlib.machinery.SourceFileLoader("foundationctl_module", str(ROOT / "foundationctl"))
SPEC = importlib.util.spec_from_loader(LOADER.name, LOADER)
assert SPEC is not None
CTL = importlib.util.module_from_spec(SPEC)
LOADER.exec_module(CTL)


def load_fresh_foundationctl(name):
    loader = importlib.machinery.SourceFileLoader(name, str(ROOT / "foundationctl"))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    assert spec is not None
    module = importlib.util.module_from_spec(spec)
    loader.exec_module(module)
    return module


class PreparedValue:
    """Job-local immutable input reuse, never a production validation cache."""

    def __init__(self):
        self._key = None
        self._value = None

    def get(self, identity, build):
        key = identity()
        if key != self._key:
            # A failed/drifting construction must never leave a reusable value.
            self._key = self._value = None
            value = build()
            if identity() != key:
                raise AssertionError("prepared fixture inputs changed while building")
            self._value = copy.deepcopy(value)
            self._key = key
        return copy.deepcopy(self._value)


_PROGRAM_FIXTURE = PreparedValue()
_PROGRAM_FIXTURE_FUNCTIONS = {
    name: value for name, value in vars(CTL).items()
    if inspect.isfunction(inspect.unwrap(value))
}
_PROGRAM_FIXTURE_PATHS = {
    name: value for name, value in vars(CTL).items() if isinstance(value, Path)
}
_PROGRAM_FIXTURE_CONSTANTS = {
    name: copy.deepcopy(value) for name, value in vars(CTL).items()
    if name.isupper() and not name.startswith("_")
    and isinstance(value, (str, int, float, bool, tuple, list, dict, set, frozenset))
}


def program_fixture_identity(ctl):
    # Render scope is insufficient: strict validation also checks live reports,
    # arbitrary artifact paths and parent evidence availability. Bind all source
    # bytes (without .lake/.venv caches), plus those explicit live dependencies.
    inventory = subprocess.run(
        [ctl.git_executable(), "ls-files", "--cached", "--others", "--exclude-standard", "-z", "--", "."],
        cwd=ctl.ROOT, text=True, capture_output=True, check=True,
    ).stdout
    entries = set(inventory.split("\0")) - {""}
    entries.update(str(path.relative_to(ctl.ROOT)) for path in (ctl.ROOT / "program").rglob("*"))
    # The source inventory binds symlink text, not referent bytes. Refuse
    # aliases (including directory aliases) rather than under-keying a reader.
    checked = set()
    for relative in entries:
        path = ctl.ROOT / relative
        while path != ctl.ROOT and path not in checked:
            if path.is_symlink():
                raise AssertionError(f"unsupported symlink in prepared fixture: {path}")
            checked.add(path)
            path = path.parent
    paths = set()
    for directory, field in ((ctl.CLAIMS_DIR, "evidence"), (ctl.PACKETS_DIR, "artifacts")):
        records, errors = ctl.load_records(directory)
        if errors:
            raise AssertionError(errors)
        for record in records.values():
            for value in record.get(field, []):
                if isinstance(value, dict) and isinstance(value.get("path"), str):
                    paths.add((value.get("repo", "foundation"), value["path"]))
            formal = record.get("formalization", {})
            for kind in ("certs", "instrument_regressions"):
                paths.update(("foundation", path) for path in formal.get(kind, []))
    events, errors = ctl.load_records(ctl.EVENTS_DIR)
    if errors:
        raise AssertionError(errors)
    for event in events.values():
        payload = event.get("payload", {})
        for value in (payload.get("report"), payload.get("source", {}).get("snapshot_path")):
            if isinstance(value, str) and value:
                paths.add(("foundation", value))
    live = []
    for repo, relative in sorted(paths):
        present, resolved = ctl.repo_path_status(relative, repo)
        metadata = None
        if present and repo == "foundation":
            path = Path(resolved)
            metadata = (path.stat().st_mode, ctl.sha256_file(path) if path.is_file() else None)
        live.append((repo, relative, present, resolved, metadata))
    return (
        str(ctl.ROOT.resolve()), id(ctl),
        ctl.run_git("rev-parse", "HEAD", "HEAD^{tree}", cwd=ctl.ROOT, check=True),
        ctl.render_git_state_sha256(),
        ctl.render_source_inventory_sha256((".",)),
        hashlib.sha256(ctl.run_git("for-each-ref", "--format=%(refname) %(objectname)", cwd=ctl.ROOT, check=True).encode()).hexdigest(),
        tuple(live),
    )


def prepared_program_context():
    def identity():
        # Fixture acquisition must happen before a test patches the validator.
        # The observing telemetry wrapper preserves __wrapped__; call it when
        # constructing so the real strict entry still appears in measurements.
        for name, original in _PROGRAM_FIXTURE_FUNCTIONS.items():
            current = getattr(CTL, name)
            if name == "validate_program" and getattr(current, "_foundation_telemetry_hook", False) is True:
                current = inspect.unwrap(current)
            if current is not original:
                raise AssertionError(f"prepared fixture requested under patched CTL.{name}")
        for name, original in _PROGRAM_FIXTURE_PATHS.items():
            if getattr(CTL, name) != original:
                raise AssertionError(f"prepared fixture requested under patched CTL.{name}")
        for name, original in _PROGRAM_FIXTURE_CONSTANTS.items():
            if getattr(CTL, name) != original:
                raise AssertionError(f"prepared fixture requested under patched CTL.{name}")
        return program_fixture_identity(CTL)

    def build():
        errors, warnings, context = CTL.validate_program(strict=True)
        if errors or warnings:
            raise AssertionError(f"prepared program is not strictly valid: {(errors, warnings)}")
        return context

    return _PROGRAM_FIXTURE.get(identity, build)


class PreparedFixtureTests(unittest.TestCase):
    def test_prepared_value_builds_once_and_returns_independent_copies(self):
        fixture = PreparedValue()
        original = {"events": [{"value": 1}]}
        build = mock.Mock(return_value=original)
        first = fixture.get(lambda: "exact-inputs", build)
        first["events"][0]["value"] = 2
        original["events"][0]["value"] = 3
        self.assertEqual(fixture.get(lambda: "exact-inputs", build), {"events": [{"value": 1}]})
        build.assert_called_once_with()

    def test_prepared_value_changed_identity_rebuilds(self):
        fixture = PreparedValue()
        build = mock.Mock(side_effect=({"version": 1}, {"version": 2}))
        self.assertEqual(fixture.get(lambda: "first", build), {"version": 1})
        self.assertEqual(fixture.get(lambda: "second", build), {"version": 2})
        self.assertEqual(build.call_count, 2)

    def test_prepared_value_failed_or_drifting_build_is_not_cached(self):
        fixture = PreparedValue()
        with self.assertRaisesRegex(RuntimeError, "failed"):
            fixture.get(lambda: "first", mock.Mock(side_effect=RuntimeError("failed")))
        with self.assertRaisesRegex(AssertionError, "inputs changed"):
            fixture.get(mock.Mock(side_effect=("first", "second")), lambda: {"bad": True})
        self.assertEqual(fixture.get(lambda: "second", lambda: {"good": True}), {"good": True})

    def test_prepared_program_rejects_patched_readers_before_reuse(self):
        with mock.patch.object(CTL, "read_json") as reader:
            with self.assertRaisesRegex(AssertionError, "patched CTL.read_json"):
                prepared_program_context()
        reader.assert_not_called()

    def test_prepared_program_rejects_patched_root_before_reuse(self):
        with mock.patch.object(CTL, "ROOT", Path("/nonexistent/fixture-root")):
            with self.assertRaisesRegex(AssertionError, "patched CTL.ROOT"):
                prepared_program_context()

    def test_prepared_program_rejects_patched_cached_readers(self):
        with mock.patch.object(CTL, "event_intro_index_at") as reader:
            with self.assertRaisesRegex(AssertionError, "patched CTL.event_intro_index_at"):
                prepared_program_context()
        reader.assert_not_called()

    def test_prepared_program_rejects_patched_policy_constants(self):
        with mock.patch.object(CTL, "REFEREE_REPORT_BLOB_ENFORCEMENT_CUTOVER", "2099-01-01T00:00:00Z"):
            with self.assertRaisesRegex(AssertionError, "patched CTL.REFEREE_REPORT_BLOB_ENFORCEMENT_CUTOVER"):
                prepared_program_context()

    def test_program_fixture_identity_binds_live_report_and_ignored_evidence(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory).resolve()
            def git(*args):
                return subprocess.run(["git", *args], cwd=root, text=True, capture_output=True, check=True).stdout.strip()
            git("init", "-q")
            git("config", "user.email", "fixture@example.invalid")
            git("config", "user.name", "Fixture Test")
            for name in ("claims", "packets", "events"):
                (root / "program" / name).mkdir(parents=True)
            report = root / "docs/referee_transcripts/report.md"
            report.parent.mkdir(parents=True)
            report.write_text("original report\n", encoding="utf-8")
            evidence = root / "ignored-evidence.txt"
            evidence.write_text("original evidence\n", encoding="utf-8")
            (root / ".gitignore").write_text("ignored-evidence.txt\n", encoding="utf-8")
            (root / "program/events/report.json").write_text(json.dumps({"id": "report", "payload": {"report": "docs/referee_transcripts/report.md"}}), encoding="utf-8")
            (root / "program/packets/evidence.json").write_text(json.dumps({"id": "evidence", "artifacts": [{"path": "ignored-evidence.txt"}]}), encoding="utf-8")
            empty = root / "empty-evidence"
            empty.mkdir()
            (root / "program/claims/directory.json").write_text(json.dumps({"id": "directory", "evidence": [{"path": "empty-evidence"}]}), encoding="utf-8")
            git("add", ".")
            git("commit", "-qm", "fixture input identity")
            module = load_fresh_foundationctl("fixture_identity_test")
            module.ROOT = root
            module.CLAIMS_DIR = root / "program/claims"
            module.PACKETS_DIR = root / "program/packets"
            module.EVENTS_DIR = root / "program/events"
            first = program_fixture_identity(module)
            report.write_text("corrupted report\n", encoding="utf-8")
            second = program_fixture_identity(module)
            self.assertNotEqual(first, second)
            # HEAD/tree/index/refs are unchanged; the live-byte key must move.
            self.assertEqual(first[2:4], second[2:4])
            self.assertEqual(first[5], second[5])
            evidence.write_text("corrupted ignored evidence\n", encoding="utf-8")
            third = program_fixture_identity(module)
            self.assertNotEqual(second, third)
            self.assertEqual(second[4], third[4])
            empty.rmdir()
            fourth = program_fixture_identity(module)
            self.assertNotEqual(third, fourth)
            self.assertEqual(third[4], fourth[4])
            git("branch", "new-history-ref")
            fifth = program_fixture_identity(module)
            self.assertNotEqual(fourth[5], fifth[5])
            self.assertEqual(fourth[2:5], fifth[2:5])
            report.unlink()
            report.symlink_to(evidence)
            with self.assertRaisesRegex(AssertionError, "unsupported symlink"):
                program_fixture_identity(module)
            evidence.write_text("changed referent\n", encoding="utf-8")
            with self.assertRaisesRegex(AssertionError, "unsupported symlink"):
                program_fixture_identity(module)


class ProgramValidationTests(unittest.TestCase):
    _living_mind_import_cache = None
    _formal_release_binding_cache = {}

    def test_review_readiness_and_run_forward_one_exact_packet_binding(self):
        readiness = SimpleNamespace(
            packet="TEST-PACKET",
            candidate="HEAD",
            expected_main="refs/heads/main",
            referee_report="docs/referee_transcripts/TEST_PACKET.md",
            owner_role="author",
            python=None,
        )
        run = SimpleNamespace(
            **vars(readiness),
            review_id="test-review",
            cache_source=Path("/tmp/cache-source"),
            output_root=None,
            keep_worktrees=False,
        )
        with mock.patch.object(CTL, "run_review_gate_tool", return_value=0) as tool:
            self.assertEqual(CTL.cmd_review_readiness(readiness), 0)
            self.assertEqual(
                tool.call_args.args[0],
                [
                    "readiness",
                    "--packet",
                    "TEST-PACKET",
                    "--candidate",
                    "HEAD",
                    "--expected-main",
                    "refs/heads/main",
                    "--referee-report",
                    "docs/referee_transcripts/TEST_PACKET.md",
                    "--owner-role",
                    "author",
                ],
            )
            self.assertEqual(CTL.cmd_review_run(run), 0)
            self.assertEqual(tool.call_args.args[0][:13], [
                "run", "--review-id", "test-review", "--packet", "TEST-PACKET",
                "--candidate", "HEAD", "--expected-main", "refs/heads/main",
                "--referee-report", "docs/referee_transcripts/TEST_PACKET.md",
                "--owner-role", "author",
            ])
            self.assertEqual(tool.call_args.args[0][13], "--cache-source")

    def test_active_review_lease_seals_only_its_private_run_root(self):
        with tempfile.TemporaryDirectory() as directory:
            common = Path(directory) / "common"
            control = common / "foundation-review-control-v1"
            run_root = Path(directory) / "private-review"
            reviewed = run_root / "positive"
            unrelated = Path(directory) / "unrelated"
            control.mkdir(parents=True)
            reviewed.mkdir(parents=True)
            unrelated.mkdir()
            lock_path = control / ".lock"
            lock_path.touch(mode=0o600)
            nonce = "a" * 64
            active_path = control / ".active.json"
            active_path.write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "diagnostic_only": True,
                        "review_id": "review-one",
                        "candidate_commit": "b" * 40,
                        "run_root": str(run_root),
                        "controller_pid": 1,
                        "nonce": nonce,
                        "acquired_at": "2026-08-28T00:00:00+00:00",
                    }
                )
            )
            active_path.chmod(0o600)
            holder = subprocess.Popen(
                [
                    sys.executable,
                    "-c",
                    (
                        "import fcntl,sys,time; "
                        "h=open(sys.argv[1],'r'); "
                        "fcntl.flock(h.fileno(),fcntl.LOCK_EX); "
                        "print('ready',flush=True); time.sleep(30)"
                    ),
                    str(lock_path),
                ],
                text=True,
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                start_new_session=True,
            )
            try:
                assert holder.stdout is not None
                self.assertEqual(holder.stdout.readline().strip(), "ready")
                with mock.patch.object(
                    CTL, "git_common_dir", return_value=common
                ), mock.patch.object(CTL, "ROOT", reviewed), mock.patch.dict(
                    os.environ, {}, clear=True
                ):
                    with self.assertRaisesRegex(CTL.ProgramError, "sealed"):
                        CTL.enforce_single_use_review_lease()
                with mock.patch.object(
                    CTL, "git_common_dir", return_value=common
                ), mock.patch.object(CTL, "ROOT", reviewed), mock.patch.dict(
                    os.environ,
                    {"FOUNDATION_REVIEW_LEASE_NONCE": nonce},
                    clear=True,
                ):
                    CTL.enforce_single_use_review_lease()
                with mock.patch.object(
                    CTL, "git_common_dir", return_value=common
                ), mock.patch.object(CTL, "ROOT", unrelated), mock.patch.dict(
                    os.environ, {}, clear=True
                ):
                    CTL.enforce_single_use_review_lease()
            finally:
                holder.terminate()
                holder.wait(timeout=5)
                if holder.stdout is not None:
                    holder.stdout.close()
                if holder.stderr is not None:
                    holder.stderr.close()

    def test_legacy_render_import_does_not_load_v2_work_objects(self):
        with mock.patch.object(
            importlib,
            "import_module",
            side_effect=AssertionError("legacy render imported v2 work objects"),
        ) as import_module:
            module = load_fresh_foundationctl("foundationctl_without_v2_for_render")
            with mock.patch.object(
                module, "cmd_render", return_value=0
            ) as render, mock.patch.object(
                sys, "argv", ["foundationctl", "render", "--check"]
            ):
                self.assertEqual(module.main(), 0)
        import_module.assert_not_called()
        render.assert_called_once()

    def test_v2_work_objects_load_once_and_install_exact_exception_aliases(self):
        class ExactWorkObjectError(ValueError):
            pass

        class ExactForensicRequired(ExactWorkObjectError):
            pass

        marker = object()
        work_objects = SimpleNamespace(
            WorkObjectError=ExactWorkObjectError,
            ForensicRequired=ExactForensicRequired,
            marker=marker,
        )
        with mock.patch.object(
            importlib, "import_module", return_value=work_objects
        ) as import_module:
            module = load_fresh_foundationctl("foundationctl_with_lazy_v2")
            self.assertIs(module._WORK_OBJECTS_MODULE.marker, marker)
            self.assertIs(module._WORK_OBJECTS_MODULE.marker, marker)
        import_module.assert_called_once_with(
            "experiments.lm_core.command_center.work_objects"
        )
        self.assertIs(module.V2WorkObjectError, ExactWorkObjectError)
        self.assertIs(module.V2ForensicRequired, ExactForensicRequired)

    def test_v2_command_reports_missing_work_objects_explicitly(self):
        missing = ModuleNotFoundError("work_objects deliberately absent")
        with mock.patch.object(
            importlib, "import_module", side_effect=missing
        ) as import_module:
            module = load_fresh_foundationctl("foundationctl_without_v2_for_command")
            with mock.patch.object(
                sys,
                "argv",
                ["foundationctl", "lm-work-object-check", "--work", "lmw2-" + "1" * 32],
            ), redirect_stderr(StringIO()) as stderr:
                self.assertEqual(module.main(), 2)
        import_module.assert_called_once_with(
            "experiments.lm_core.command_center.work_objects"
        )
        self.assertEqual(
            stderr.getvalue(),
            "ERROR: Living Mind v2 work-object authority module is unavailable: "
            "experiments.lm_core.command_center.work_objects\n",
        )

    def test_committed_program_is_strictly_valid(self):
        errors, warnings, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        # Never freeze yesterday's generated node count into the test suite.  The
        # registry is the compiled authority and this assertion follows it.
        self.assertEqual(context["proof_decls"], CTL.parse_proof_registry())
        self.assertGreaterEqual(len(context["claims"]), 25)
        self.assertGreaterEqual(len(context["architecture"]["organs"]), 18)

    def test_generated_views_are_deterministic(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        with mock.patch.object(
            CTL,
            "living_mind_formal_frontier",
            wraps=CTL.living_mind_formal_frontier,
        ) as formal_frontier, mock.patch.object(
            CTL, "build_work_slots", wraps=CTL.build_work_slots
        ) as work_frontier, mock.patch.object(
            CTL, "build_scheduler_plan", wraps=CTL.build_scheduler_plan
        ) as scheduler:
            views_a = CTL.generated_program_view_contents(context)
            self.assertEqual(formal_frontier.call_count, 1)
            self.assertEqual(work_frontier.call_count, 1)
            self.assertEqual(scheduler.call_count, 1)
            views_b = CTL.generated_program_view_contents(context)
            self.assertEqual(formal_frontier.call_count, 2)
            self.assertEqual(work_frontier.call_count, 2)
            self.assertEqual(scheduler.call_count, 2)

        self.assertEqual(views_a, views_b)
        legacy_status_bundle = CTL.build_living_mind_projection_bundle(context)
        legacy_inventory_bundle = CTL.build_living_mind_projection_bundle(context)
        legacy_views = (
            (CTL.GENERATED_STATUS, CTL.generated_status(context)),
            (CTL.GENERATED_GRAPH, CTL.stable_json(CTL.generated_graph(context))),
            (
                CTL.GENERATED_LM_STATUS,
                CTL._generated_living_mind_status(context, legacy_status_bundle),
            ),
            (
                CTL.GENERATED_LM_INVENTORY,
                CTL.stable_json(
                    CTL._living_mind_inventory(context, legacy_inventory_bundle)
                ),
            ),
        )
        self.assertEqual(views_a, legacy_views)
        rendered = dict(views_a)
        living_inventory = json.loads(rendered[CTL.GENERATED_LM_INVENTORY])
        self.assertEqual(
            len(living_inventory["proof_declarations"]), len(context["proof_decls"])
        )
        self.assertTrue(
            all(item["cited"] for item in living_inventory["tracked_lm_core_dev_artifacts"])
        )
        self.assertFalse(
            [item for item in living_inventory["files"] if item.get("missing")]
        )

    def test_projection_bundle_is_immutable_and_constructed_once(self):
        context = {
            "architecture": {"id": "architecture"},
            "living_mind_evidence": {"records": []},
            "living_mind_work_registry": {"work_items": []},
        }
        formal = {"rows": [{"declaration": "Foundation.Example"}]}
        work = {"slots": [{"id": "slot-one"}], "counts": {"total_slots": 1}}
        scheduler = {"launch_candidates": [{"work_id": "LMWORK-TEST"}]}
        mechanisms = {"schema_version": 1}
        with mock.patch.object(
            CTL, "living_mind_formal_frontier", return_value=formal
        ) as formal_frontier, mock.patch.object(
            CTL, "read_json", return_value=mechanisms
        ) as read_mechanisms, mock.patch.object(
            CTL, "build_work_slots", return_value=work
        ) as work_frontier, mock.patch.object(
            CTL, "build_scheduler_plan", return_value=scheduler
        ) as build_scheduler:
            bundle = CTL.build_living_mind_projection_bundle(context)

        formal_frontier.assert_called_once_with(context)
        read_mechanisms.assert_called_once_with(CTL.LM_MECHANISMS_PATH)
        work_frontier.assert_called_once_with(
            context["architecture"],
            mechanisms,
            context["living_mind_evidence"],
            context["living_mind_work_registry"],
        )
        build_scheduler.assert_called_once_with(context["living_mind_work_registry"])
        formal["rows"][0]["declaration"] = "mutated-after-construction"
        work["slots"][0]["id"] = "mutated-after-construction"
        first = bundle.formal_frontier()
        first["rows"][0]["declaration"] = "mutated-decoded-copy"
        self.assertEqual(
            bundle.formal_frontier()["rows"][0]["declaration"],
            "Foundation.Example",
        )
        self.assertEqual(bundle.work_frontier()["slots"][0]["id"], "slot-one")
        self.assertEqual(bundle.work_frontier()["scheduler"], scheduler)
        with self.assertRaises(AttributeError):
            bundle.formal_frontier_json = "{}"

    def test_full_view_reuses_bundle_only_within_one_command(self):
        first = CTL.LivingMindProjectionBundle('{"generation": 1}\n', '{}\n')
        second = CTL.LivingMindProjectionBundle('{"generation": 2}\n', '{}\n')
        seen = []

        def render_status(context, bundle):
            seen.append(("status", context, bundle))
            return f"status-{bundle.formal_frontier()['generation']}"

        def render_inventory(context, bundle):
            seen.append(("inventory", context, bundle))
            return {"generation": bundle.formal_frontier()["generation"]}

        contexts = ({"command": 1}, {"command": 2})
        with mock.patch.object(
            CTL,
            "build_living_mind_projection_bundle",
            side_effect=(first, second),
        ) as build_bundle, mock.patch.object(
            CTL, "_generated_living_mind_status", side_effect=render_status
        ), mock.patch.object(
            CTL, "_living_mind_inventory", side_effect=render_inventory
        ):
            rendered = [
                dict(CTL.generated_living_mind_view_contents(context))
                for context in contexts
            ]

        self.assertEqual(
            build_bundle.call_args_list,
            [mock.call(contexts[0]), mock.call(contexts[1])],
        )
        self.assertEqual(
            [(kind, context["command"], bundle) for kind, context, bundle in seen],
            [
                ("status", 1, first),
                ("inventory", 1, first),
                ("status", 2, second),
                ("inventory", 2, second),
            ],
        )
        self.assertEqual(rendered[0][CTL.GENERATED_LM_STATUS], "status-1")
        self.assertEqual(
            json.loads(rendered[1][CTL.GENERATED_LM_INVENTORY]),
            {"generation": 2},
        )

    def test_render_authority_movement_fails_before_output(self):
        base = CTL.RenderAuthorityToken("a" * 40, "b" * 40, "c" * 64, "d" * 64)
        movements = (
            CTL.RenderAuthorityToken("e" * 40, base.tree, base.git_state_sha256, base.source_inventory_sha256),
            CTL.RenderAuthorityToken(base.head, base.tree, base.git_state_sha256, "f" * 64),
        )
        args = SimpleNamespace(check=False, living_mind_only=False)
        for moved in movements:
            with self.subTest(moved=moved), mock.patch.object(
                CTL, "render_authority_token", side_effect=(base, moved)
            ), mock.patch.object(
                CTL, "validate_program", return_value=([], [], {"context": True})
            ), mock.patch.object(
                CTL,
                "generated_program_view_contents",
                return_value=((CTL.GENERATED_STATUS, "new"),),
            ), mock.patch.object(CTL, "atomic_write_group") as publish:
                with self.assertRaisesRegex(
                    CTL.ProgramError, "render authority changed"
                ):
                    CTL.cmd_render(args)
                publish.assert_not_called()

    def test_cmd_render_generated_output_tamper_never_reports_success(self):
        token = CTL.RenderAuthorityToken("a" * 40, "b" * 40, "c" * 64, "d" * 64)
        real_atomic_write_group = CTL.atomic_write_group
        for check in (True, False):
            with self.subTest(check=check), tempfile.TemporaryDirectory() as temporary:
                output_path = Path(temporary) / "generated.txt"
                output_path.write_text("expected", encoding="utf-8")
                guard_calls = 0

                def mutate_during_final_guard(*_args, **_kwargs):
                    nonlocal guard_calls
                    guard_calls += 1
                    if guard_calls == (1 if check else 2):
                        output_path.write_text("tampered", encoding="utf-8")

                args = SimpleNamespace(check=check, living_mind_only=False)
                with mock.patch.object(
                    CTL, "render_authority_token", return_value=token
                ), mock.patch.object(
                    CTL, "validate_program", return_value=([], [], {"context": True})
                ), mock.patch.object(
                    CTL,
                    "authority_bound_generated_view_contents",
                    return_value=((output_path, "expected"),),
                ), mock.patch.object(
                    CTL,
                    "require_render_authority",
                    side_effect=mutate_during_final_guard,
                ), mock.patch.object(
                    CTL, "atomic_write_group", side_effect=real_atomic_write_group
                ):
                    with redirect_stdout(StringIO()) as output:
                        if check:
                            self.assertEqual(CTL.cmd_render(args), 1)
                        else:
                            with self.assertRaisesRegex(
                                CTL.ProgramError,
                                "post-publication currentness failed",
                            ):
                                CTL.cmd_render(args)
                    self.assertNotIn("PROGRAM VIEWS CURRENT", output.getvalue())
                    self.assertNotIn("wrote ", output.getvalue())

    def test_cmd_render_source_movement_on_final_output_read_never_succeeds(self):
        token = CTL.RenderAuthorityToken("a" * 40, "b" * 40, "c" * 64, "d" * 64)
        moved = CTL.RenderAuthorityToken(token.head, token.tree, token.git_state_sha256, "e" * 64)
        real_verify_outputs = CTL.require_exact_rendered_outputs
        real_stale_outputs = CTL.stale_rendered_output_paths
        for check in (True, False):
            with self.subTest(check=check), tempfile.TemporaryDirectory() as temporary:
                output_path = Path(temporary) / "generated.txt"
                output_path.write_text("expected", encoding="utf-8")
                final_output_seen = False
                output_reads = 0

                def verify_outputs(expected):
                    nonlocal final_output_seen, output_reads
                    real_verify_outputs(expected)
                    output_reads += 1
                    final_output_seen = output_reads == 2

                def stale_outputs(expected):
                    nonlocal final_output_seen, output_reads
                    stale = real_stale_outputs(expected)
                    output_reads += 1
                    final_output_seen = output_reads == 2
                    return stale

                def token_after_output(*_args, **_kwargs):
                    return moved if final_output_seen else token

                args = SimpleNamespace(check=check, living_mind_only=False)
                patches = [
                    mock.patch.object(CTL, "render_authority_token", side_effect=token_after_output),
                    mock.patch.object(CTL, "validate_program", return_value=([], [], {"context": True})),
                    mock.patch.object(
                        CTL,
                        "authority_bound_generated_view_contents",
                        return_value=((output_path, "expected"),),
                    ),
                ]
                if check:
                    patches.append(
                        mock.patch.object(CTL, "stale_rendered_output_paths", side_effect=stale_outputs)
                    )
                else:
                    patches.extend((
                        mock.patch.object(CTL, "atomic_write_group"),
                        mock.patch.object(CTL, "require_exact_rendered_outputs", side_effect=verify_outputs),
                    ))
                with ExitStack() as stack:
                    for patch in patches:
                        stack.enter_context(patch)
                    diagnostic = (
                        "render authority changed"
                        if check
                        else "post-publication currentness failed"
                    )
                    with self.assertRaisesRegex(CTL.ProgramError, diagnostic):
                        CTL.cmd_render(args)

    def test_cmd_render_check_preserves_aggregate_relative_stale_diagnostic(self):
        token = CTL.RenderAuthorityToken("a" * 40, "b" * 40, "c" * 64, "d" * 64)
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first = root / "generated" / "first.md"
            second = root / "generated" / "second.json"
            args = SimpleNamespace(check=True, living_mind_only=False)
            with mock.patch.object(CTL, "ROOT", root), mock.patch.object(
                CTL, "render_authority_token", return_value=token
            ), mock.patch.object(
                CTL, "validate_program", return_value=([], [], {"context": True})
            ), mock.patch.object(
                CTL,
                "authority_bound_generated_view_contents",
                return_value=((first, "expected"), (second, "expected")),
            ), redirect_stdout(StringIO()) as output:
                self.assertEqual(CTL.cmd_render(args), 1)
        self.assertEqual(
            output.getvalue(),
            "FAIL: generated program views are stale: "
            "generated/first.md, generated/second.json\n",
        )

    def test_render_source_inventory_binds_same_path_untracked_bytes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            source = root / "program" / "events" / "untracked.json"
            source.parent.mkdir(parents=True)
            source.write_text('{"value":"before"}\n', encoding="utf-8")
            with mock.patch.object(CTL, "ROOT", root):
                before = CTL.render_source_inventory_sha256(("program",))
                source.write_text('{"value":"after!"}\n', encoding="utf-8")
                after = CTL.render_source_inventory_sha256(("program",))
        self.assertNotEqual(before, after)

    def test_render_source_inventory_binds_ignored_program_topology_and_bytes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            root.joinpath(".gitignore").write_text(
                "program/ignored.json\nprogram/imports/ignored/\n", encoding="utf-8"
            )
            source = root / "program" / "ignored.json"
            source.parent.mkdir()
            source.write_text('{"value":"before"}\n', encoding="utf-8")
            payload = root / "program" / "imports" / "ignored" / "raw.bin"
            payload.parent.mkdir(parents=True)
            payload.write_bytes(b"payload-before")
            with mock.patch.object(CTL, "ROOT", root):
                before = CTL.render_source_inventory_sha256(("program",))
                source.write_text('{"value":"after!"}\n', encoding="utf-8")
                after_json = CTL.render_source_inventory_sha256(("program",))
                payload.write_bytes(b"payload-after!")
                after_payload = CTL.render_source_inventory_sha256(("program",))
                (payload.parent / "stray-directory").mkdir()
                after_topology = CTL.render_source_inventory_sha256(("program",))
        self.assertNotEqual(before, after_json)
        self.assertNotEqual(after_json, after_payload)
        self.assertNotEqual(after_payload, after_topology)

    def test_render_git_state_binds_full_staged_index(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            staged = root / "docs" / "LIVING_MIND-new.md"
            staged.parent.mkdir(parents=True)
            staged.write_text("first!\n", encoding="utf-8")
            subprocess.run(["git", "add", str(staged)], cwd=root, check=True)
            with mock.patch.object(CTL, "ROOT", root):
                before = CTL.render_git_state_sha256()
                staged.write_text("second\n", encoding="utf-8")
                subprocess.run(["git", "add", str(staged)], cwd=root, check=True)
                after = CTL.render_git_state_sha256()
        self.assertNotEqual(before, after)

    def test_cmd_render_stable_missing_authority_preserves_validation_diagnostic(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            authority = root / "authority.json"
            authority.write_text("{}\n", encoding="utf-8")
            subprocess.run(["git", "add", "authority.json"], cwd=root, check=True)
            subprocess.run(
                [
                    "git", "-c", "user.name=Test", "-c", "user.email=test@example.com",
                    "commit", "-qm", "authority",
                ],
                cwd=root,
                check=True,
            )
            authority.unlink()
            args = SimpleNamespace(check=True, living_mind_only=False)
            with mock.patch.object(CTL, "ROOT", root), mock.patch.object(
                CTL, "RENDER_AUTHORITY_PATHS", ("authority.json",)
            ), mock.patch.object(
                CTL,
                "validate_program",
                return_value=(["missing required file: authority.json"], [], {}),
            ), redirect_stdout(StringIO()) as output:
                self.assertEqual(CTL.cmd_render(args), 1)
        self.assertEqual(output.getvalue(), "FAIL: missing required file: authority.json\n")

    def _assert_rendered_handoff_authority_case(
        self, stage, publish_count, session, event, args
    ):
        real_atomic_write_group = CTL.atomic_write_group
        real_require_exact_rendered_outputs = CTL.require_exact_rendered_outputs
        with ExitStack() as stack:
            temporary = stack.enter_context(tempfile.TemporaryDirectory())
            root = Path(temporary)
            event_path = root / "program" / "events" / "event-one.json"
            for name, value in (
                ("ROOT", root),
                ("RENDER_AUTHORITY_PATHS", ("program",)),
                ("EVENTS_DIR", event_path.parent),
                ("GENERATED_STATUS", root / "generated" / "program_status.md"),
                ("GENERATED_GRAPH", root / "generated" / "program_graph.json"),
                (
                    "GENERATED_LM_STATUS",
                    root / "generated" / "living_mind_status.md",
                ),
                (
                    "GENERATED_LM_INVENTORY",
                    root / "generated" / "living_mind_inventory.json",
                ),
            ):
                stack.enter_context(mock.patch.object(CTL, name, value))
            for name, return_value in (
                ("coord_home", root / "coord"),
                ("bus_lock", ExitStack()),
                ("find_session", (root / "coord" / "session.json", session)),
                ("authorize_session", (root / "coord" / "session.json", session)),
                ("read_json", {"roles": ["author"]}),
                ("active_work_claims", []),
                ("build_durable_event", (event_path, event)),
                ("validate_program", ([], [], {"prospective": True})),
            ):
                stack.enter_context(
                    mock.patch.object(CTL, name, return_value=return_value)
                )

            event_path.parent.mkdir(parents=True)
            root.joinpath("coord").mkdir()
            subprocess.run(["git", "init", "-q", str(root)], check=True)
            subprocess.run(
                [
                    "git", "-c", "user.name=Test", "-c", "user.email=test@example.com",
                    "commit", "--allow-empty", "-qm", "initial",
                ],
                cwd=root,
                check=True,
            )
            publish_calls = 0
            output_verify_calls = 0

            def generated_contents(*_args, **_kwargs):
                if stage == "before":
                    (root / "program" / "unrelated.json").write_text(
                        "changed\n", encoding="utf-8"
                    )
                return ((root / "generated" / "program_status.md", "status"),)

            def publish(writes):
                nonlocal publish_calls
                publish_calls += 1
                real_atomic_write_group(writes)
                if stage == "after":
                    (root / "program" / "unrelated.json").write_text(
                        "changed\n", encoding="utf-8"
                    )
                elif stage == "event":
                    event_path.write_text("tampered\n", encoding="utf-8")
                elif stage == "event-delete":
                    event_path.unlink()
                elif stage == "event-replace":
                    replacement = root / "replacement-event.json"
                    replacement.write_text("tampered\n", encoding="utf-8")
                    event_path.unlink()
                    event_path.symlink_to(replacement)
                elif stage == "output":
                    (root / "generated" / "program_status.md").write_text(
                        "tampered", encoding="utf-8"
                    )

            def verify_outputs(writes):
                nonlocal output_verify_calls
                output_verify_calls += 1
                real_require_exact_rendered_outputs(writes)
                if stage == "source-last-output" and output_verify_calls == 2:
                    (root / "program" / "unrelated.json").write_text(
                        "changed\n", encoding="utf-8"
                    )

            stack.enter_context(
                mock.patch.object(
                    CTL,
                    "require_exact_rendered_outputs",
                    side_effect=verify_outputs,
                )
            )
            stack.enter_context(
                mock.patch.object(
                    CTL,
                    "authority_bound_generated_view_contents",
                    side_effect=generated_contents,
                )
            )
            stack.enter_context(
                mock.patch.object(CTL, "atomic_write_group", side_effect=publish)
            )
            if stage == "exact":
                with redirect_stdout(StringIO()) as output:
                    self.assertEqual(CTL.cmd_handoff(args), 0)
                self.assertEqual(output.getvalue(), "program/events/event-one.json\n")
                self.assertEqual(
                    event_path.read_text(encoding="utf-8"), CTL.stable_json(event)
                )
            elif stage == "before":
                with self.assertRaisesRegex(
                    CTL.ProgramError, "render authority changed"
                ):
                    CTL.cmd_handoff(args)
                self.assertFalse(event_path.exists())
                self.assertFalse((root / "coord" / "session.json").exists())
            else:
                with self.assertRaisesRegex(
                    CTL.RecoveryRequiredError,
                    r"publication completed at event program/events/event-one.json "
                    r"and closed session session-one.*do not retry.*strict/render recovery",
                ):
                    CTL.cmd_handoff(args)
                if stage == "event-delete":
                    self.assertFalse(event_path.exists())
                else:
                    self.assertTrue(event_path.exists())
                closed_session = json.loads(
                    (root / "coord" / "session.json").read_text(encoding="utf-8")
                )
                self.assertEqual(closed_session["status"], "paused")
                self.assertEqual(
                    closed_session["handoff_event"],
                    "program/events/event-one.json",
                )
            self.assertEqual(publish_calls, publish_count)

    def test_rendered_handoff_rechecks_authority_around_publication(self):
        session = {
            "id": "session-one",
            "packet": "LM-CORE-RIG",
            "actor": "worker",
            "provider": "test",
            "model": "test-model",
            "role": "author",
        }
        event = {"schema_version": 1, "id": "event-one", "kind": "handoff"}
        args = SimpleNamespace(
            session="session-one",
            summary="summary",
            summary_file=None,
            status="paused",
            next_action=[],
            validation=[],
            render_generated=True,
        )
        cases = (
            ("exact", 1),
            ("before", 0),
            ("after", 1),
            ("event", 1),
            ("event-delete", 1),
            ("event-replace", 1),
            ("output", 1),
            ("source-last-output", 1),
        )
        for stage, publish_count in cases:
            with self.subTest(stage=stage):
                self._assert_rendered_handoff_authority_case(
                    stage, publish_count, session, event, args
                )

    def test_living_mind_formal_declaration_map_is_current(self):
        checker = (
            ROOT
            / "experiments"
            / "lm_core"
            / "reconciliation"
            / "formal_map"
            / "build_formal_declaration_map.py"
        )
        result = subprocess.run(
            [sys.executable, str(checker), "--check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def _living_mind_fixture(self):
        claims, claim_errors = CTL.load_records(CTL.CLAIMS_DIR)
        self.assertEqual(claim_errors, [])
        imports = type(self)._living_mind_import_cache
        if imports is None:
            events, event_errors = CTL.load_records(CTL.EVENTS_DIR)
            self.assertEqual(event_errors, [])
            import_errors, imports = CTL.living_mind_import_validation_errors(
                CTL.read_json(CTL.LM_IMPORT_SCHEMA_PATH), events
            )
            self.assertEqual(import_errors, [])
            type(self)._living_mind_import_cache = imports
        return (
            CTL.read_json(CTL.LM_EVIDENCE_PATH),
            CTL.read_json(CTL.LM_EVIDENCE_SCHEMA_PATH),
            CTL.read_json(CTL.ARCH_PATH),
            claims,
            imports,
        )

    def _living_mind_errors(self, mutate, *, tracked_dev_extra=None):
        evidence, schema, architecture, claims, imports = self._living_mind_fixture()
        mutate(evidence)
        real_run_git = CTL.run_git

        def run_git_with_extra(*args, **kwargs):
            value = real_run_git(*args, **kwargs)
            if args == ("ls-files", "experiments/lm_core/dev") and tracked_dev_extra:
                lines = [line for line in value.splitlines() if line]
                lines.extend(tracked_dev_extra)
                return "\n".join(lines)
            if args == ("ls-files",) and tracked_dev_extra:
                lines = [line for line in value.splitlines() if line]
                lines.extend(tracked_dev_extra)
                return "\n".join(lines)
            return value

        # Semantic mutations do not need to re-hash every immutable source object;
        # source-object identity has a separate test below.
        with (
            mock.patch.object(CTL, "living_mind_source_object_errors", return_value=[]),
            mock.patch.object(CTL, "run_git", side_effect=run_git_with_extra),
            mock.patch.object(CTL, "commit_is_ancestor", return_value=True),
        ):
            return CTL.living_mind_evidence_validation_errors(
                evidence, schema, architecture, claims, imports
            )

    def test_living_mind_source_object_requires_exact_committed_blob(self):
        evidence = CTL.read_json(CTL.LM_EVIDENCE_PATH)
        source = copy.deepcopy(evidence["records"][0]["source_objects"][1])

        tree_source = copy.deepcopy(source)
        tree_source["path"] = "experiments/lm_core/audit"
        errors = CTL.living_mind_source_object_errors(tree_source, "source")
        self.assertTrue(any("expected 'blob'" in error for error in errors), errors)

        wrong_hash = copy.deepcopy(source)
        wrong_hash["sha256"] = "0" * 64
        errors = CTL.living_mind_source_object_errors(wrong_hash, "source")
        self.assertTrue(any("SHA-256/byte count" in error for error in errors), errors)

        wrong_oid = copy.deepcopy(source)
        wrong_oid["git_blob_oid"] = "0" * 40
        errors = CTL.living_mind_source_object_errors(wrong_oid, "source")
        self.assertTrue(any("git_blob_oid" in error for error in errors), errors)

        escaped = copy.deepcopy(source)
        escaped["path"] = "../outside.md"
        errors = CTL.living_mind_source_object_errors(escaped, "source")
        self.assertTrue(any("normalized and repository-relative" in error for error in errors), errors)

        nonancestor = copy.deepcopy(source)
        nonancestor["commit"] = "19f151f1fd743aad6904515b578b59190f1c9ae4"
        errors = CTL.living_mind_source_object_errors(nonancestor, "source")
        self.assertTrue(any("not in HEAD ancestry" in error for error in errors), errors)

    def test_living_mind_import_git_proof_recomputes_commit_tree_and_blob(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            repo = Path(tmp_text)
            subprocess.run(["git", "init", "-q"], cwd=repo, check=True)
            subprocess.run(
                ["git", "config", "user.email", "import-proof@example.invalid"],
                cwd=repo,
                check=True,
            )
            subprocess.run(
                ["git", "config", "user.name", "Import Proof"], cwd=repo, check=True
            )
            source = repo / "nested" / "evidence.bin"
            source.parent.mkdir()
            source.write_bytes(b"historical\x00evidence\xff")
            subprocess.run(["git", "add", "nested/evidence.bin"], cwd=repo, check=True)
            subprocess.run(["git", "commit", "-qm", "evidence"], cwd=repo, check=True)
            commit = subprocess.run(
                ["git", "rev-parse", "HEAD"], cwd=repo, text=True,
                capture_output=True, check=True,
            ).stdout.strip()
            object_format = subprocess.run(
                ["git", "rev-parse", "--show-object-format"], cwd=repo, text=True,
                capture_output=True, check=True,
            ).stdout.strip()
            raw_commits, graph = CTL.collect_commit_closure(repo, [commit])
            self.assertEqual(set(raw_commits), {commit})
            self.assertEqual(CTL.git_object_oid("commit", raw_commits[commit], object_format), commit)
            tree_path, mode, blob_oid, raw_trees = CTL.capture_tree_path(
                repo, graph[commit][0], "nested/evidence.bin", object_format
            )
            self.assertEqual(mode, "100644")
            self.assertEqual(len(tree_path), 2)
            self.assertEqual(set(tree_path), set(raw_trees))
            blob = CTL.git_object_bytes(repo, blob_oid, "blob")
            self.assertEqual(blob, b"historical\x00evidence\xff")
            self.assertEqual(CTL.git_object_oid("blob", blob, object_format), blob_oid)
            self.assertNotEqual(
                CTL.git_object_oid("blob", blob + b"tamper", object_format), blob_oid
            )
            duplicate_tree = (
                f"tree {graph[commit][0]}\ntree {graph[commit][0]}\n"
                "author Test <test@example.invalid> 1 +0000\n"
                "committer Test <test@example.invalid> 1 +0000\n\nmessage\n"
            ).encode("ascii")
            with self.assertRaisesRegex(CTL.ProgramError, "exactly one tree"):
                CTL.parse_commit_object(duplicate_tree)

    def test_living_mind_import_request_rejects_aliases_duplicates_and_bad_witnesses(self):
        def source(source_id, path="evidence/result.json"):
            return {
                "id": source_id,
                "repository": "WAYFARING",
                "commit": "1" * 40,
                "path": path,
                "expected_blob_oid": "2" * 40,
                "expected_sha256": "3" * 64,
                "expected_bytes": 10,
                "observed_ref": "refs/heads/main",
                "intended_role": "result",
                "why": "historical custody",
            }

        request = {
            "schema_version": 1,
            "id": "LM-HISTORICAL-IMPORT-REQUEST-TEST",
            "authority": "capture_request_only_non_promoting_no_credit",
            "bundle_id": "LMHI-TEST-V1",
            "packet_id": "LM-CORE-RIG",
            "purpose": "test exact capture",
            "sources": [source("IMPQ-001"), source("IMPQ-002", "evidence/review.md")],
            "causal_witnesses": [
                {
                    "id": "LMCW-RESULT-REVIEW",
                    "earlier_source_id": "IMPQ-001",
                    "later_source_id": "IMPQ-002",
                    "relation": "strict_ancestor",
                }
            ],
            "scope_limitations": ["custody only"],
        }
        self.assertEqual(CTL.import_request_errors(request, "request"), [])

        traversal = copy.deepcopy(request)
        traversal["sources"][0]["path"] = "../escape"
        self.assertTrue(
            any("normalized" in error for error in CTL.import_request_errors(traversal, "request"))
        )
        duplicate = copy.deepcopy(request)
        duplicate["sources"][1] = copy.deepcopy(duplicate["sources"][0])
        self.assertTrue(
            any("duplicate source" in error for error in CTL.import_request_errors(duplicate, "request"))
        )
        bad_role = copy.deepcopy(request)
        bad_role["sources"][0]["intended_role"] = "preregistration-ish"
        self.assertTrue(
            any("intended_role" in error for error in CTL.import_request_errors(bad_role, "request"))
        )
        self_witness = copy.deepcopy(request)
        self_witness["causal_witnesses"][0]["later_source_id"] = "IMPQ-001"
        self.assertTrue(
            any("cannot relate a source to itself" in error for error in CTL.import_request_errors(self_witness, "request"))
        )

    def test_living_mind_import_receipts_are_permanently_non_promoting(self):
        artifact = {
            "kind": CTL.LM_IMPORT_ARTIFACT_KIND,
            "path": "program/imports/living_mind/LMHI-TEST-V1/manifest.json",
            "status": "verified",
            "gate_role": "built_candidate",
            "receipt_event_id": "receipt-import",
        }
        spec = {"gate_roles": ["built_candidate"], "minimum": 1}
        self.assertFalse(CTL.artifact_matches_gate_spec(artifact, spec))
        errors = CTL.transition_artifact_errors(
            {"artifacts": [artifact]}, "building->ready_to_fire", None,
            {"transition_artifact_requirements": {"building->ready_to_fire": spec}},
        )
        self.assertTrue(any("requires at least 1" in error for error in errors), errors)
        receipt = {
            "id": "receipt-import",
            "kind": "artifact",
            "packet": "LM-CORE-RIG",
            "payload": {
                "kind": CTL.LM_IMPORT_ARTIFACT_KIND,
                "path": artifact["path"],
            },
        }
        self.assertTrue(CTL.is_non_promoting_artifact_event(receipt))
        errors = CTL.artifact_matches_receipt_errors(
            "LM-CORE-RIG", artifact, "receipt-import", {"receipt-import": receipt}
        )
        self.assertEqual(
            errors,
            ["historical import receipt receipt-import is permanently non-promoting"],
        )
        aliases = [
            "./program/imports/living_mind/LMHI-TEST-V1/manifest.json",
            "program//imports/living_mind/LMHI-TEST-V1/manifest.json",
            "scratch/../program/imports/living_mind/LMHI-TEST-V1/manifest.json",
            "program\\imports\\living_mind\\LMHI-TEST-V1\\manifest.json",
            str(CTL.ROOT / "program/imports/living_mind/LMHI-TEST-V1/manifest.json"),
        ]
        for path_alias in aliases:
            with self.subTest(path_alias=path_alias):
                self.assertTrue(CTL.is_living_mind_import_path(path_alias))
                aliased_artifact = dict(artifact, path=path_alias)
                self.assertFalse(CTL.artifact_matches_gate_spec(aliased_artifact, spec))
                aliased_event = copy.deepcopy(receipt)
                aliased_event["payload"]["path"] = path_alias
                self.assertTrue(CTL.is_non_promoting_artifact_event(aliased_event))

    def test_living_mind_import_proof_kind_type_and_path_cannot_be_relabelled(self):
        oid = "a" * 40
        valid = {
            "kind": "commit_proof",
            "repository": "WAYFARING",
            "git_type": "commit",
            "git_oid": oid,
            "path": f"program/imports/living_mind/LMHI-TEST-V1/proof/WAYFARING/commits/{oid}.raw",
        }
        self.assertEqual(
            CTL.living_mind_import_payload_contract_errors(
                "LMHI-TEST-V1", valid, "payload"
            ),
            [],
        )
        fake_blob = dict(valid, git_type="blob")
        self.assertTrue(
            any(
                "kind/git_type" in error
                for error in CTL.living_mind_import_payload_contract_errors(
                    "LMHI-TEST-V1", fake_blob, "payload"
                )
            )
        )
        aliased = dict(valid, path=f"program/imports/living_mind/LMHI-TEST-V1/proof/{oid}.raw")
        self.assertTrue(
            any(
                "not canonical" in error
                for error in CTL.living_mind_import_payload_contract_errors(
                    "LMHI-TEST-V1", aliased, "payload"
                )
            )
        )

    def test_living_mind_import_bundle_replays_without_origin_and_fails_closed(self):
        self.maxDiff = None
        schema = CTL.read_json(CTL.LM_IMPORT_SCHEMA_PATH)

        def git(repo, *args):
            return subprocess.run(
                ["git", *args], cwd=repo, text=True, capture_output=True, check=True
            ).stdout.strip()

        def initialize(repo):
            repo.mkdir(parents=True)
            git(repo, "init", "-q", "-b", "main")
            git(repo, "config", "user.email", "import-e2e@example.invalid")
            git(repo, "config", "user.name", "Import E2E")

        with tempfile.TemporaryDirectory() as tmp_text:
            temp_root = Path(tmp_text)
            origin = (temp_root / "origin").resolve()
            foundation = (temp_root / "foundation").resolve()
            initialize(origin)
            (origin / "README.md").write_text("root\n", encoding="utf-8")
            git(origin, "add", "README.md")
            git(origin, "commit", "-qm", "root")
            origin_root = git(origin, "rev-parse", "HEAD")
            prereg_bytes = b"frozen before result\n"
            result_bytes = b'{"verdict":"negative"}\n'
            (origin / "prereg.md").write_bytes(prereg_bytes)
            (origin / "result.json").write_bytes(result_bytes)
            git(origin, "add", "prereg.md", "result.json")
            git(origin, "commit", "-qm", "same-commit historical pair")
            source_commit = git(origin, "rev-parse", "HEAD")
            object_format = git(origin, "rev-parse", "--show-object-format")
            raw_commits, graph = CTL.collect_commit_closure(origin, [source_commit])

            source_specs = [
                ("IMPQ-001", "prereg.md", prereg_bytes, "preregistration"),
                ("IMPQ-002", "result.json", result_bytes, "result"),
            ]
            raw_trees = {}
            captured_sources = []
            for source_id, path_text, expected_bytes, role in source_specs:
                tree_path, mode, blob_oid, path_trees = CTL.capture_tree_path(
                    origin, graph[source_commit][0], path_text, object_format
                )
                raw_trees.update(path_trees)
                self.assertEqual(CTL.git_object_bytes(origin, blob_oid, "blob"), expected_bytes)
                captured_sources.append(
                    (source_id, path_text, expected_bytes, role, tree_path, mode, blob_oid)
                )

            initialize(foundation)
            (foundation / "foundationctl").write_text("#!/bin/sh\n", encoding="utf-8")
            git(foundation, "add", "foundationctl")
            git(foundation, "commit", "-qm", "foundation root")
            foundation_root = git(foundation, "rev-parse", "HEAD")
            registry_path = foundation / "program" / "repositories.json"
            request_path = (
                foundation
                / "experiments/lm_core/reconciliation/LM_HISTORICAL_IMPORT_REQUEST_TEST.json"
            )
            registry_path.parent.mkdir(parents=True)
            request_path.parent.mkdir(parents=True)
            registry_path.write_text(
                json.dumps(
                    {
                        "roots": [
                            {"id": "FOUNDATION", "root_commit": foundation_root, "canonical_ref": "main"},
                            {"id": "WAYFARING", "root_commit": origin_root, "canonical_ref": "main"},
                        ]
                    },
                    sort_keys=True,
                ),
                encoding="utf-8",
            )
            request_sources = []
            for source_id, path_text, content, role, _, _, blob_oid in captured_sources:
                request_sources.append(
                    {
                        "id": source_id,
                        "repository": "WAYFARING",
                        "commit": source_commit,
                        "path": path_text,
                        "expected_blob_oid": blob_oid,
                        "expected_sha256": hashlib.sha256(content).hexdigest(),
                        "expected_bytes": len(content),
                        "observed_ref": None,
                        "intended_role": role,
                        "why": "synthetic historical custody",
                    }
                )
            witness = {
                "id": "LMCW-SAME-COMMIT",
                "earlier_source_id": "IMPQ-001",
                "later_source_id": "IMPQ-002",
                "relation": "same_commit",
            }
            request = {
                "schema_version": 1,
                "id": "LM-HISTORICAL-IMPORT-REQUEST-TEST",
                "authority": "capture_request_only_non_promoting_no_credit",
                "bundle_id": "LMHI-TEST-E2E-V1",
                "packet_id": "LM-CORE-RIG",
                "purpose": "exercise the complete historical import validator",
                "sources": request_sources,
                "causal_witnesses": [witness],
                "scope_limitations": ["self-consistent custody, not signed origin attestation"],
            }
            request_path.write_text(json.dumps(request, sort_keys=True), encoding="utf-8")
            git(foundation, "add", "program/repositories.json", str(request_path.relative_to(foundation)))
            git(foundation, "commit", "-qm", "freeze import request")
            request_commit = git(foundation, "rev-parse", "HEAD")

            bundle_id = request["bundle_id"]
            bundle_rel = f"program/imports/living_mind/{bundle_id}"
            bundle = foundation / bundle_rel
            bundle.mkdir(parents=True)
            inventory = []

            def write_payload(relative, content, kind, git_type, oid):
                path = bundle / relative
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(content)
                inventory.append(
                    {
                        "path": f"{bundle_rel}/{relative}",
                        "kind": kind,
                        "repository": "WAYFARING",
                        "git_type": git_type,
                        "git_oid": oid,
                        "sha256": hashlib.sha256(content).hexdigest(),
                        "bytes": len(content),
                    }
                )

            for oid, content in sorted(raw_commits.items()):
                write_payload(f"proof/WAYFARING/commits/{oid}.raw", content, "commit_proof", "commit", oid)
            for oid, content in sorted(raw_trees.items()):
                write_payload(f"proof/WAYFARING/trees/{oid}.raw", content, "tree_proof", "tree", oid)
            manifest_sources = []
            for source_id, path_text, content, role, tree_path, mode, blob_oid in captured_sources:
                write_payload(f"objects/{source_id}.raw", content, "source_blob", "blob", blob_oid)
                manifest_sources.append(
                    {
                        "id": source_id,
                        "repository": "WAYFARING",
                        "commit": source_commit,
                        "path": path_text,
                        "mode": mode,
                        "blob_oid": blob_oid,
                        "sha256": hashlib.sha256(content).hexdigest(),
                        "bytes": len(content),
                        "custody_path": f"{bundle_rel}/objects/{source_id}.raw",
                        "tree_path_oids": tree_path,
                        "intended_role": role,
                        "canonical_reachability": "reachable",
                        "observed_refs": [],
                    }
                )
            inventory.sort(key=lambda item: item["path"])

            def binding(path_text):
                content = (foundation / path_text).read_bytes()
                return {
                    "commit": request_commit,
                    "path": path_text,
                    "git_blob_oid": git(foundation, "rev-parse", f"{request_commit}:{path_text}"),
                    "sha256": hashlib.sha256(content).hexdigest(),
                    "bytes": len(content),
                }

            manifest = {
                "schema_version": 1,
                "id": bundle_id,
                "packet_id": "LM-CORE-RIG",
                "authority": "verbatim_historical_custody_non_promoting_no_credit",
                "request_binding": binding(str(request_path.relative_to(foundation))),
                "capture_binding": binding("foundationctl"),
                "origin_repositories": [
                    {
                        "id": "WAYFARING",
                        "object_format": object_format,
                        "registered_root_commit": origin_root,
                        "captured_root_commits": [origin_root],
                        "canonical_ref": "refs/heads/main",
                        "source_commits": [source_commit],
                        "captured_ref_tips": [
                            {"ref": "refs/heads/main", "commit": source_commit}
                        ],
                    }
                ],
                "sources": manifest_sources,
                "causal_witnesses": [witness],
                "payload_inventory": inventory,
                "bundle_payload_sha256": CTL.record_sha256(inventory),
            }
            manifest_path = bundle / "manifest.json"
            manifest_path.write_text(CTL.stable_json(manifest), encoding="utf-8")
            git(foundation, "add", bundle_rel)
            git(foundation, "commit", "-qm", "capture historical bundle")

            receipt_payload = {
                "session": "synthetic-session",
                "role": "scout",
                "kind": CTL.LM_IMPORT_ARTIFACT_KIND,
                "path": f"{bundle_rel}/manifest.json",
                "repo": "foundation",
                "sha256": CTL.sha256_file(manifest_path),
                "bytes": manifest_path.stat().st_size,
                "bundle_id": bundle_id,
                "bundle_payload_sha256": manifest["bundle_payload_sha256"],
                "source_count": 2,
                "non_promoting": True,
                "request_commit": request_commit,
                "request_path": str(request_path.relative_to(foundation)),
                "claim": CTL.LM_IMPORT_RECEIPT_CLAIM,
            }
            events = {
                "receipt": {
                    "kind": "artifact",
                    "packet": "LM-CORE-RIG",
                    "actor": "synthetic",
                    "payload": receipt_payload,
                }
            }

            original_run_git = CTL.run_git
            original_commit_exists = CTL.commit_exists

            def temp_run_git(*args, cwd=None, check=True):
                return original_run_git(
                    *args, cwd=foundation if cwd is None else cwd, check=check
                )

            def temp_commit_exists(commit, cwd=None):
                return original_commit_exists(
                    commit, cwd=foundation if cwd is None else cwd
                )

            with mock.patch.multiple(
                CTL,
                ROOT=foundation,
                LM_IMPORT_ROOT=foundation / "program/imports/living_mind",
                REPOSITORIES_PATH=registry_path,
                run_git=temp_run_git,
                commit_exists=temp_commit_exists,
            ):
                CTL.commit_is_ancestor.cache_clear()
                shutil.rmtree(origin)
                errors, imports = CTL.living_mind_import_validation_errors(schema, events)
                self.assertEqual(errors, [])
                self.assertEqual(imports[bundle_id]["receipt_event_id"], "receipt")
                symlink_alias = foundation / "docs/import-link"
                symlink_alias.parent.mkdir(parents=True, exist_ok=True)
                symlink_alias.symlink_to(manifest_path)
                self.assertTrue(CTL.is_living_mind_import_path("docs/import-link"))
                symlink_alias.unlink()
                with mock.patch.object(
                    CTL,
                    "validate_program",
                    return_value=([], [], {"packets": {"LM-CORE-RIG": {}}}),
                ):
                    with self.assertRaisesRegex(
                        CTL.ProgramError, "cannot serve as a referee report"
                    ):
                        CTL.cmd_referee(
                            SimpleNamespace(
                                packet="LM-CORE-RIG",
                                report=str(manifest_path),
                            )
                        )

                original_manifest = manifest_path.read_bytes()
                altered = json.loads(original_manifest)
                altered["sources"][0]["intended_role"] = "result"
                manifest_path.write_text(CTL.stable_json(altered), encoding="utf-8")
                errors, _ = CTL.living_mind_import_validation_errors(schema, events)
                self.assertTrue(any("intended role drifts" in error for error in errors), errors)
                manifest_path.write_bytes(original_manifest)

                altered = json.loads(original_manifest)
                altered["causal_witnesses"][0]["relation"] = "strict_ancestor"
                manifest_path.write_text(CTL.stable_json(altered), encoding="utf-8")
                errors, _ = CTL.living_mind_import_validation_errors(schema, events)
                self.assertTrue(any("differs from preserved graph" in error for error in errors), errors)
                manifest_path.write_bytes(original_manifest)

                for kind in ("commit_proof", "tree_proof", "source_blob"):
                    row = next(item for item in inventory if item["kind"] == kind)
                    path = foundation / row["path"]
                    original = path.read_bytes()
                    path.write_bytes(original + b"tamper")
                    errors, _ = CTL.living_mind_import_validation_errors(schema, events)
                    self.assertTrue(any("mismatch" in error or "differs" in error for error in errors), errors)
                    path.write_bytes(original)

                source_path = foundation / manifest_sources[0]["custody_path"]
                source_original = source_path.read_bytes()
                source_path.unlink()
                errors, _ = CTL.living_mind_import_validation_errors(schema, events)
                self.assertTrue(any("missing" in error or "not a regular file" in error for error in errors), errors)
                source_path.write_bytes(source_original)

                extra_path = bundle / "extra.raw"
                extra_path.write_bytes(b"extra")
                errors, _ = CTL.living_mind_import_validation_errors(schema, events)
                self.assertTrue(any("extra=" in error for error in errors), errors)
                extra_path.unlink()

                gitlink_path = f"{bundle_rel}/gitlink"
                git(foundation, "update-index", "--add", "--cacheinfo", f"160000,{request_commit},{gitlink_path}")
                git(foundation, "commit", "-qm", "synthetic gitlink attack")
                errors, _ = CTL.living_mind_import_validation_errors(schema, events)
                self.assertTrue(any("committed bundle tree differs" in error for error in errors), errors)
            CTL.commit_is_ancestor.cache_clear()

    def test_living_mind_ledger_rejects_unmapped_or_misowned_evidence(self):
        mutations = {
            "unknown organ": (
                lambda value: value["records"][4]["mapping"]["organ_ids"].append("UNKNOWN"),
                "unknown organ ids",
            ),
            "unknown rung": (
                lambda value: value["records"][4]["mapping"]["rung_ids"].append("UNKNOWN-1"),
                "unknown rung ids",
            ),
            "rung without owner": (
                lambda value: value["records"][4]["mapping"].update(rung_ids=["BODY-1"]),
                "is not mapped with owner organ BODY",
            ),
            "unknown claim": (
                lambda value: value["records"][4]["claim_ids"].append("LM-UNKNOWN-CLAIM"),
                "unknown claim ids",
            ),
            "wrong owner claim": (
                lambda value: value["records"][4].update(claim_ids=["LM-BODY-RECIPROCAL"]),
                "claim ids must exactly match mapped organ ownership",
            ),
            "mapping plus reason": (
                lambda value: value["records"][4]["mapping"].update(
                    unassigned_reason="a narrative escape hatch"
                ),
                "mapping or an explicit unassigned reason, never both",
            ),
        }
        for label, (mutate, expected) in mutations.items():
            with self.subTest(label=label):
                errors = self._living_mind_errors(mutate)
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_living_mind_ledger_rejects_relations_duplicates_and_credit(self):
        def cycle(value):
            value["records"][2]["relations"].append(
                {"type": "supports", "target": "LMEV-0006"}
            )

        def duplicate_record(value):
            value["records"].append(copy.deepcopy(value["records"][-1]))

        def duplicate_source(value):
            value["records"][0]["source_objects"].append(
                copy.deepcopy(value["records"][0]["source_objects"][0])
            )

        mutations = {
            "unknown relation": (
                lambda value: value["records"][0]["relations"].append(
                    {"type": "supports", "target": "LMEV-9999"}
                ),
                "unknown target LMEV-9999",
            ),
            "self relation": (
                lambda value: value["records"][0]["relations"].append(
                    {"type": "supports", "target": "LMEV-0001"}
                ),
                "self-relation is forbidden",
            ),
            "relation cycle": (cycle, "Living Mind evidence relation dependency cycle"),
            "duplicate record": (duplicate_record, "duplicate evidence record ids"),
            "duplicate source": (duplicate_source, "duplicate source object"),
            "credit promotion": (
                lambda value: value["records"][0]["credit"].update(rung=True),
                "schema const must be False",
            ),
        }
        for label, (mutate, expected) in mutations.items():
            with self.subTest(label=label):
                errors = self._living_mind_errors(mutate)
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_living_mind_ledger_rejects_status_promotion_and_missing_basis(self):
        def reviewed_without_review(value):
            value["records"][4]["states"]["reviewed"] = "reviewed_pass"

        def demonstration_without_basis(value):
            record = value["records"][4]
            record["kind"] = "empirical_result"
            record["states"]["demonstrated"] = "development_demonstration"

        mutations = {
            "protocol promoted": (
                lambda value: value["records"][4]["states"].update(
                    demonstrated="development_demonstration"
                ),
                "protocol/audit records cannot be demonstrated",
            ),
            "independent validation": (
                lambda value: value["records"][4]["states"].update(
                    independently_validated="independently_validated"
                ),
                "schema const must be 'not_independently_validated'",
            ),
            "integration": (
                lambda value: value["records"][4]["states"].update(integrated="integrated"),
                "schema const must be 'not_integrated'",
            ),
            "review without source": (
                reviewed_without_review,
                "documentary review state requires an independent_review source",
            ),
            "demonstration without runner/result": (
                demonstration_without_basis,
                "development demonstration requires preregistration",
            ),
            "retraction without correction": (
                lambda value: value["records"][4].update(disposition="retracted"),
                "retracted disposition requires correction/retraction evidence",
            ),
        }
        for label, (mutate, expected) in mutations.items():
            with self.subTest(label=label):
                errors = self._living_mind_errors(mutate)
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_living_mind_ledger_derives_git_causal_witness_order(self):
        evidence, schema, architecture, claims, imports = self._living_mind_fixture()
        record = evidence["records"][5]
        prereg = next(
            source for source in record["source_objects"]
            if source["role"] == "preregistration"
        )
        result = next(
            source for source in record["source_objects"] if source["role"] == "result"
        )
        prereg["role"], result["role"] = result["role"], prereg["role"]
        with mock.patch.object(
            CTL, "living_mind_source_object_errors", return_value=[]
        ):
            errors = CTL.living_mind_evidence_validation_errors(
                evidence, schema, architecture, claims, imports
            )
        self.assertTrue(
            any("chronology must equal Git-derived" in error for error in errors),
            errors,
        )

        evidence, schema, architecture, claims, imports = self._living_mind_fixture()
        record = evidence["records"][5]
        implementation = next(
            source for source in record["source_objects"]
            if source["role"] == "implementation"
        )
        review = next(
            source for source in record["source_objects"]
            if source["role"] == "independent_review"
        )
        implementation["role"], review["role"] = review["role"], implementation["role"]
        with mock.patch.object(
            CTL, "living_mind_source_object_errors", return_value=[]
        ):
            errors = CTL.living_mind_evidence_validation_errors(
                evidence, schema, architecture, claims, imports
            )
        self.assertTrue(
            any("independent review must strictly follow result" in error for error in errors),
            errors,
        )

    def test_living_mind_chronology_is_derived_and_disposition_symmetric(self):
        def record_by_id(value, record_id):
            return next(record for record in value["records"] if record["id"] == record_id)

        for disposition in ("positive", "negative"):
            with self.subTest(disposition=disposition):
                def same_commit(value):
                    record = record_by_id(value, "LMEV-0006")
                    result_commit = next(
                        source["commit"]
                        for source in record["source_objects"]
                        if source["role"] == "result"
                    )
                    for source in record["source_objects"]:
                        if source["role"] in {"preregistration", "preregistration_amendment"}:
                            source["commit"] = result_commit
                    record["chronology"] = "same_commit"
                    record["disposition"] = disposition
                    record["states"]["demonstrated"] = "source_reported"

                errors = self._living_mind_errors(same_commit)
                self.assertFalse(
                    [error for error in errors if "chronology" in error], errors
                )

        def partially_witnessed(value):
            record = record_by_id(value, "LMEV-0006")
            result_commit = next(
                source["commit"]
                for source in record["source_objects"]
                if source["role"] == "result"
            )
            amendment = next(
                source for source in record["source_objects"]
                if source["role"] == "preregistration_amendment"
            )
            amendment["commit"] = result_commit
            record["chronology"] = "partially_witnessed"
            record["states"]["demonstrated"] = "source_reported"

        errors = self._living_mind_errors(partially_witnessed)
        self.assertFalse([error for error in errors if "chronology" in error], errors)

        def absent(value):
            record = record_by_id(value, "LMEV-0006")
            for source in record["source_objects"]:
                if source["role"] in {"preregistration", "preregistration_amendment"}:
                    source["role"] = "implementation"
            record["chronology"] = "absent"
            record["states"]["demonstrated"] = "source_reported"

        errors = self._living_mind_errors(absent)
        self.assertFalse([error for error in errors if "chronology" in error], errors)

        errors = self._living_mind_errors(
            lambda value: record_by_id(value, "LMEV-0004").update(chronology="absent")
        )
        self.assertTrue(
            any("chronology must equal Git-derived 'not_applicable'" in error for error in errors),
            errors,
        )

    def test_living_mind_nonwitnessed_chronology_cannot_be_demonstration(self):
        def mutate(value):
            record = next(record for record in value["records"] if record["id"] == "LMEV-0006")
            result_commit = next(
                source["commit"]
                for source in record["source_objects"]
                if source["role"] == "result"
            )
            for source in record["source_objects"]:
                if source["role"] in {"preregistration", "preregistration_amendment"}:
                    source["commit"] = result_commit
            record["chronology"] = "same_commit"

        errors = self._living_mind_errors(mutate)
        self.assertTrue(
            any(
                "development demonstration requires witnessed preregistration chronology" in error
                for error in errors
            ),
            errors,
        )

    def test_living_mind_chronology_vocabulary_is_closed(self):
        evidence, schema, architecture, claims, imports = self._living_mind_fixture()
        chronology = (
            schema["properties"]["records"]["items"]["properties"]["chronology"]["enum"]
        )
        self.assertEqual(set(chronology), CTL.LM_EVIDENCE_CHRONOLOGY_TYPES)
        chronology.append("claimed_preregistered")
        errors = CTL.living_mind_evidence_validation_errors(
            evidence, schema, architecture, claims, imports
        )
        self.assertTrue(
            any("chronology vocabulary drifts" in error for error in errors), errors
        )

    def test_living_mind_semantic_checks_fail_closed_after_schema_errors(self):
        _, schema, architecture, claims, imports = self._living_mind_fixture()
        malformed = {
            "schema_version": 1,
            "id": "LM-EVIDENCE-V1",
            "authority": "creditless_reconciliation_only_no_claim_packet_capability_or_rung_credit",
            "architecture_binding": [],
            "records": [{"id": {"not": "a string"}, "mapping": "not-an-object"}],
        }
        errors = CTL.living_mind_evidence_validation_errors(
            malformed, schema, architecture, claims, imports
        )
        self.assertTrue(errors)
        self.assertTrue(any("schema" in error for error in errors), errors)

    def test_living_mind_manifest_relations_and_markdown_have_teeth(self):
        errors = self._living_mind_errors(
            lambda value: value["records"][0]["source_objects"][2].update(
                sha256="0" * 64
            )
        )
        self.assertTrue(any("audit manifest file set/digests" in error for error in errors), errors)

        errors = self._living_mind_errors(
            lambda value: value["records"][5]["relations"].append(
                copy.deepcopy(value["records"][5]["relations"][0])
            )
        )
        self.assertTrue(any("array items must be unique" in error for error in errors), errors)
        self.assertEqual(CTL.markdown_cell("one|two\nthree"), "one\\|two three")

    def test_living_mind_ledger_rejects_uncited_dev_artifact_and_blank_prose(self):
        errors = self._living_mind_errors(
            lambda value: None,
            tracked_dev_extra=["experiments/lm_core/dev/uncited_future_result.json"],
        )
        self.assertTrue(any("lack evidence records" in error for error in errors), errors)
        for field, mutate in {
            "title": lambda value: value["records"][0].update(title=" \t "),
            "statement": lambda value: value["records"][0].update(statement="\n  "),
            "limitations": lambda value: value["records"][0]["limitations"].append("   "),
        }.items():
            with self.subTest(field=field):
                errors = self._living_mind_errors(mutate)
                self.assertTrue(any("non-whitespace text" in error for error in errors), errors)

    def test_json_loader_rejects_duplicate_keys_and_malformed_input(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)
            duplicate = tmp / "duplicate.json"
            duplicate.write_text('{"records": [], "records": []}\n', encoding="utf-8")
            malformed = tmp / "malformed.json"
            malformed.write_text('{"records": [}\n', encoding="utf-8")
            for path in (duplicate, malformed):
                with self.subTest(path=path.name), self.assertRaises(CTL.ProgramError):
                    CTL.read_json(path)

    def test_ci_enforces_living_mind_views_and_local_rig_checks(self):
        script = (ROOT / "ci/check.sh").read_text(encoding="utf-8")
        self.assertRegex(script, r"experiments/lm_core/render_status\.py[^\n]*--check")
        self.assertRegex(script, r"unittest[^\n]*experiments/lm_core")
        self.assertIn("researchctl hypotheses --check", script)
        self.assertIn("researchctl backlog check", script)
        for path in (
            "generated/registry.yaml",
            "generated/program_status.md",
            "generated/program_graph.json",
            "generated/living_mind_status.md",
            "generated/living_mind_inventory.json",
            "experiments/lm_core/STATUS.md",
        ):
            with self.subTest(path=path):
                self.assertIn(path, script)

    def test_write_scope_collision_is_prefix_aware(self):
        self.assertTrue(CTL.scopes_overlap("program", "program/claims"))
        self.assertTrue(CTL.scopes_overlap("program/claims", "program//claims"))
        self.assertTrue(CTL.scopes_overlap("program/claims", "program/./claims"))
        self.assertTrue(CTL.scopes_overlap("*", "Foundation"))
        self.assertFalse(CTL.scopes_overlap("program", "Foundation"))
        self.assertFalse(CTL.scopes_overlap("experiments/n2", "experiments/ear"))

    def test_write_scope_rejects_escape_and_glob_ambiguity(self):
        self.assertEqual(CTL.checked_scope("program/claims"), "program/claims")
        with self.assertRaises(CTL.ProgramError):
            CTL.checked_scope("../parent")
        with self.assertRaises(CTL.ProgramError):
            CTL.checked_scope("program/*.json")
        with self.assertRaises(CTL.ProgramError):
            CTL.checked_scope("program//claims")
        with self.assertRaises(CTL.ProgramError):
            CTL.checked_scope("program/./claims")

    def test_bus_lock_is_bounded_and_holder_is_diagnostic_only(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            lock_path = home / ".lock"
            lock_path.touch()
            existing_holder = {
                "schema_version": 1,
                "diagnostic_only": True,
                "nonce": "held-by-test",
                "pid": 4242,
                "operation": "holder",
                "acquired_at": "2026-08-10T00:00:00Z",
                "worktree": "/diagnostic/only",
            }
            (home / ".lock-holder.json").write_text(
                CTL.stable_json(existing_holder), encoding="utf-8"
            )
            with lock_path.open("a+", encoding="utf-8") as held:
                fcntl.flock(held.fileno(), fcntl.LOCK_EX | fcntl.LOCK_NB)
                started = time.monotonic()
                with self.assertRaisesRegex(
                    CTL.ProgramError, "bounded wait.*diagnostic_holder"
                ):
                    with CTL.bus_lock(
                        home,
                        timeout_seconds=0.02,
                        poll_seconds=0.002,
                        operation="contender",
                    ):
                        self.fail("contended lock unexpectedly acquired")
                self.assertLess(time.monotonic() - started, 0.5)
                self.assertEqual(
                    CTL.read_json(home / ".lock-holder.json"), existing_holder
                )
                fcntl.flock(held.fileno(), fcntl.LOCK_UN)
            with CTL.bus_lock(
                home,
                timeout_seconds=0.1,
                poll_seconds=0.002,
                operation="winner",
            ):
                holder = CTL.read_json(home / ".lock-holder.json")
                self.assertTrue(holder["diagnostic_only"])
                self.assertEqual(holder["operation"], "winner")
                self.assertEqual(holder["pid"], os.getpid())
            self.assertFalse((home / ".lock-holder.json").exists())

    def test_worker_write_scope_removes_only_exact_broker_paths(self):
        work = {
            "write_scope": [
                "experiments/lm_core/protocols/example.md",
                "program/events",
                "program/living_mind/intake.json",
                "program/living_mind/work_registry.json",
            ]
        }
        self.assertEqual(
            CTL.living_mind_worker_write_scope(work),
            [
                "experiments/lm_core/protocols/example.md",
                "program/living_mind/intake.json",
            ],
        )

    def test_disjoint_worker_source_leases_coexist_and_overlap_rejects(self):
        packet = {
            "write_scope": ["*"],
            "roles": {"author": "worker"},
            "role_write_scope": {},
        }
        context = {
            "packets": {"LM-TEST": packet},
            "policy": {"roles": ["author"], "role_scoped_write_roles": []},
        }
        first_work = {
            "write_scope": [
                "experiments/lm_core/a",
                *CTL.LM_BROKER_RELEASE_PATHS,
            ]
        }
        second_work = {
            "write_scope": [
                "experiments/lm_core/b",
                *CTL.LM_BROKER_RELEASE_PATHS,
            ]
        }

        def args(paths):
            return SimpleNamespace(
                actor="worker",
                provider="other",
                model="test",
                packet="LM-TEST",
                role="author",
                mode="write",
                path=paths,
                ttl_hours=1.0,
                allow_main=False,
                allow_dirty=False,
                recovery_note="",
            )

        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)
            home = tmp / "coord"
            roots = [tmp / name for name in ("one", "two", "three")]
            for root in roots:
                root.mkdir()
            with mock.patch.object(
                CTL, "focused_session_start_context", return_value=context
            ), mock.patch.object(
                CTL, "coord_home", return_value=home
            ), mock.patch.object(
                CTL,
                "run_git",
                side_effect=lambda *parts, **_kwargs: (
                    "" if parts[:2] == ("status", "--porcelain")
                    else "codex/test" if parts[:2] == ("branch", "--show-current")
                    else "1" * 40 if parts[:2] == ("rev-parse", "HEAD")
                    else ""
                ),
            ), redirect_stdout(StringIO()):
                with mock.patch.object(CTL, "ROOT", roots[0]):
                    CTL.cmd_session_start(
                        args(CTL.living_mind_worker_write_scope(first_work))
                    )
                with mock.patch.object(CTL, "ROOT", roots[1]):
                    CTL.cmd_session_start(
                        args(CTL.living_mind_worker_write_scope(second_work))
                    )
                self.assertEqual(len(CTL.active_sessions(home)), 2)
                with mock.patch.object(CTL, "ROOT", roots[2]), self.assertRaisesRegex(
                    CTL.ProgramError, "write-scope collision"
                ):
                    CTL.cmd_session_start(args(["experiments/lm_core/a/child"]))

    def test_session_start_hot_path_does_not_replay_global_registry(self):
        packet = {
            "write_scope": ["*"],
            "roles": {"author": "worker"},
            "role_write_scope": {},
        }
        context = {
            "packets": {"LM-TEST": packet},
            "policy": {"roles": ["author"], "role_scoped_write_roles": []},
        }
        args = SimpleNamespace(
            actor="worker",
            provider="other",
            model="test",
            packet="LM-TEST",
            role="author",
            mode="read",
            path=None,
            ttl_hours=1.0,
            allow_main=False,
            allow_dirty=False,
            recovery_note="",
        )
        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text) / "coord"
        ), mock.patch.object(
            CTL, "focused_session_start_context", return_value=context
        ) as focused, mock.patch.object(
            CTL, "validate_program", side_effect=AssertionError("global replay entered hot path")
        ), mock.patch.object(
            CTL,
            "run_git",
            side_effect=lambda *parts, **_kwargs: (
                "" if parts[:2] == ("status", "--porcelain")
                else "codex/test" if parts[:2] == ("branch", "--show-current")
                else "1" * 40 if parts[:2] == ("rev-parse", "HEAD")
                else ""
            ),
        ), redirect_stdout(StringIO()):
            CTL.cmd_session_start(args)
        focused.assert_called_once_with("LM-TEST")

    def test_launch_preflight_is_read_only_and_fail_closed(self):
        work_id = "lmw2-" + "1" * 32
        spec_sha = "2" * 64
        command = {
            "argv": [sys.executable, "-c", "pass"],
            "command_id": "TEST_EXACT",
            "cwd": ".",
            "environment_sha256": "3" * 64,
        }
        spec = {
            "object_type": "work_spec",
            "object_sha256": spec_sha,
            "work_id": work_id,
            "gate": "engineering",
            "exact_commands": [command],
            "controls": {"require_clean_main_candidate": True},
            "scope": {"write_paths": ["experiments/lm_core/preflight-test"]},
        }
        checked = {
            "verdict": "PASS",
            "projection": {
                "work_spec_sha256": spec_sha,
                "stage": "registered",
                "next_role": "producer",
            },
        }
        packet_context = {
            "packets": {
                "LM-CORE-RIG": {
                    "roles": {"builder": "builder"},
                    "write_scope": ["*"],
                    "role_write_scope": {},
                }
            },
            "policy": {"roles": ["builder"], "role_scoped_write_roles": []},
        }
        args = SimpleNamespace(
            work=work_id,
            command="TEST_EXACT",
            work_spec_sha=None,
            actor="builder",
            min_free_gb=0.0,
            allow_new_attempt=False,
            readiness_candidate=False,
            no_seal_candidate=False,
        )
        with mock.patch.object(CTL, "require_living_mind_v2"), mock.patch.object(
            CTL._WORK_OBJECTS_MODULE, "check_work", return_value=checked
        ), mock.patch.object(
            CTL._WORK_OBJECTS_MODULE, "load_affected_objects", return_value=[spec]
        ), mock.patch.object(
            CTL, "focused_session_start_context", return_value=packet_context
        ), mock.patch.object(
            CTL, "v2_activity_projection", return_value={"active": [], "diagnostics": []}
        ), mock.patch.object(
            CTL, "active_sessions", return_value=[]
        ), mock.patch.object(
            CTL, "recorded_command_attempts", return_value=[]
        ) as attempts, mock.patch.object(
            CTL,
            "run_git",
            side_effect=lambda *parts, **_kwargs: (
                "main" if parts[:2] == ("branch", "--show-current")
                else "" if parts[:2] == ("status", "--porcelain")
                else "4" * 40 if parts == ("rev-parse", "HEAD")
                else "5" * 40 if parts == ("rev-parse", "HEAD^{tree}")
                else ""
            ),
        ), redirect_stdout(StringIO()) as output:
            self.assertEqual(CTL.cmd_lm_run_preflight(args), 0)
        result = json.loads(output.getvalue())
        self.assertFalse(result["dispatch_authorized"])
        self.assertFalse(result["credit"])
        self.assertEqual(result["command_id"], "TEST_EXACT")
        self.assertEqual(
            result["write_scope"],
            [
                "experiments/lm_core/preflight-test",
                f"program/living_mind/work_objects/{work_id}/candidate",
            ],
        )
        attempts.assert_called_once_with(work_id, "TEST_EXACT")

        with mock.patch.object(CTL, "require_living_mind_v2"), mock.patch.object(
            CTL._WORK_OBJECTS_MODULE, "check_work", return_value=checked
        ), mock.patch.object(
            CTL._WORK_OBJECTS_MODULE, "load_affected_objects", return_value=[spec]
        ), mock.patch.object(
            CTL, "focused_session_start_context", return_value=packet_context
        ), mock.patch.object(
            CTL, "v2_activity_projection", return_value={"active": [], "diagnostics": []}
        ), mock.patch.object(CTL, "active_sessions", return_value=[]), mock.patch.object(
            CTL, "recorded_command_attempts", return_value=["already-sealed"]
        ), mock.patch.object(
            CTL,
            "run_git",
            side_effect=lambda *parts, **_kwargs: (
                "main" if parts[:2] == ("branch", "--show-current")
                else "" if parts[:2] == ("status", "--porcelain")
                else "4" * 40
            ),
        ), self.assertRaisesRegex(CTL.ProgramError, "already has recorded attempt"):
            CTL.cmd_lm_run_preflight(args)

        args.allow_new_attempt = True
        with mock.patch.object(CTL, "require_living_mind_v2"), mock.patch.object(
            CTL._WORK_OBJECTS_MODULE, "check_work", return_value=checked
        ), mock.patch.object(
            CTL._WORK_OBJECTS_MODULE, "load_affected_objects", return_value=[spec]
        ), mock.patch.object(
            CTL, "focused_session_start_context", return_value=packet_context
        ), mock.patch.object(
            CTL, "v2_activity_projection", return_value={"active": [], "diagnostics": []}
        ), mock.patch.object(CTL, "active_sessions", return_value=[]), mock.patch.object(
            CTL, "recorded_command_attempts", return_value=["engineering-scar"]
        ), mock.patch.object(
            CTL,
            "run_git",
            side_effect=lambda *parts, **_kwargs: (
                "main" if parts[:2] == ("branch", "--show-current")
                else "" if parts[:2] == ("status", "--porcelain")
                else "4" * 40 if parts == ("rev-parse", "HEAD")
                else "5" * 40 if parts == ("rev-parse", "HEAD^{tree}")
                else ""
            ),
        ), redirect_stdout(StringIO()) as retry_output:
            self.assertEqual(CTL.cmd_lm_run_preflight(args), 0)
        self.assertTrue(json.loads(retry_output.getvalue())["allow_new_attempt"])

    def test_launch_scope_admission_mirrors_exact_role_and_science_retry_law(self):
        work_id = "lmw2-" + "7" * 32
        source = "experiments/lm_core/exact-output"
        candidate = f"program/living_mind/work_objects/{work_id}/candidate"
        spec = {
            "work_id": work_id,
            "gate": "engineering",
            "scope": {"write_paths": [source]},
        }
        context = {
            "packets": {
                "LM-CORE-RIG": {
                    "write_scope": ["experiments/lm_core", "program/living_mind"],
                    "role_write_scope": {"builder": [source, candidate]},
                }
            },
            "policy": {
                "roles": ["builder", "executor"],
                "role_scoped_write_roles": ["builder"],
            },
        }
        self.assertEqual(
            CTL.v2_launch_write_scope_admission(
                spec,
                role="builder",
                packet_context=context,
                include_candidate_namespace=True,
            ),
            [source, candidate],
        )
        descendant = copy.deepcopy(spec)
        descendant["scope"]["write_paths"] = [source + "/child"]
        with self.assertRaisesRegex(CTL.ProgramError, "builder authority"):
            CTL.v2_launch_write_scope_admission(
                descendant,
                role="builder",
                packet_context=context,
                include_candidate_namespace=True,
            )
        scientific = {"gate": "scientific"}
        with self.assertRaisesRegex(CTL.ProgramError, "forbids retry override"):
            CTL.v2_launch_mode(
                scientific,
                no_seal_candidate=True,
                readiness_candidate=False,
                allow_new_attempt=True,
            )

    def test_work_spec_publication_rejects_unleasable_scope_before_mutation(self):
        record = {
            "object_type": "work_spec",
            "work_id": "lmw2-" + "8" * 32,
            "gate": "engineering",
            "scope": {"write_paths": ["Foundation/Rung0_Substrate/Stranded.lean"]},
        }
        context = {
            "packets": {
                "LM-CORE-RIG": {
                    "roles": {"builder": "builder"},
                    "write_scope": ["experiments/lm_core", "program/living_mind"],
                    "role_write_scope": {},
                }
            },
            "policy": {
                "roles": ["builder"],
                "role_scoped_write_roles": [],
            },
        }
        args = SimpleNamespace(record_file="-")
        with mock.patch.object(CTL, "require_living_mind_v2"), mock.patch.object(
            CTL, "read_v2_record_argument", return_value=record
        ), mock.patch.object(
            CTL, "focused_session_start_context", return_value=context
        ), mock.patch.object(
            CTL._WORK_OBJECTS_MODULE, "publish_object"
        ) as publish, self.assertRaisesRegex(
            CTL.ProgramError, "escapes packet authority"
        ):
            CTL.cmd_lm_work_object_publish(args)
        publish.assert_not_called()

    def test_launch_preflight_attempt_census_excludes_readiness_candidate(self):
        work_id = "lmw2-" + "6" * 32
        command_id = "RUN_SCIENCE_ONCE"
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text) / "coord"
            runs = home / "research-runtime-v1" / "runs" / work_id
            readiness = runs / "readiness"
            readiness.mkdir(parents=True)
            (readiness / "receipt.json").write_text(
                json.dumps(
                    {
                        "command_id": command_id,
                        "execution_mode": "candidate_readiness",
                    }
                ),
                encoding="utf-8",
            )
            (readiness / "state.json").write_text(
                json.dumps({"command_id": command_id, "stage": "finished"}),
                encoding="utf-8",
            )
            with mock.patch.object(CTL, "coord_home", return_value=home):
                self.assertEqual(CTL.recorded_command_attempts(work_id, command_id), [])

            scientific = runs / "scientific"
            scientific.mkdir()
            (scientific / "receipt.json").write_text(
                json.dumps(
                    {
                        "command_id": command_id,
                        "execution_mode": "scientific_execution",
                    }
                ),
                encoding="utf-8",
            )
            with mock.patch.object(CTL, "coord_home", return_value=home):
                self.assertEqual(
                    CTL.recorded_command_attempts(work_id, command_id),
                    ["scientific"],
                )

    def test_v2_scheduler_projects_hundreds_of_disjoint_lanes_deterministically(self):
        rows = [
            {
                "work_id": f"lmw2-{index:032x}",
                "display_id": f"LMWORK_SCALE_{index:03d}",
                "stage": "registered",
                "next_action": "publish_candidate",
                "next_role": "producer",
                "dependencies": [],
                "scope": {
                    "read_paths": [f"science/scale/{index}"],
                    "write_paths": [f"science/scale/{index}"],
                },
                "scheduling": {
                    "priority": "P1",
                    "concurrency_group": f"lane-{index}",
                    "resource_class": f"resource-{index}",
                    "conflicts_with": [],
                },
            }
            for index in range(256)
        ]
        forward = CTL.build_v2_scheduler_plan(rows, max_active=256)
        reverse = CTL.build_v2_scheduler_plan(list(reversed(rows)), max_active=256)
        self.assertEqual(forward, reverse)
        self.assertEqual(len(forward["launch_candidates"]), 256)
        self.assertTrue(all(row["readiness"] == "ready" for row in forward["work"]))

        overlapping = copy.deepcopy(rows)
        for row in overlapping:
            row["scope"] = {
                "read_paths": ["science/shared"],
                "write_paths": ["science/shared"],
            }
        serialized = CTL.build_v2_scheduler_plan(overlapping, max_active=256)
        self.assertEqual(len(serialized["launch_candidates"]), 1)
        self.assertEqual(
            sum(row["readiness"] == "queued_capacity" for row in serialized["work"]),
            255,
        )

    def _living_mind_work_fixture(self):
        claims, claim_errors = CTL.load_records(CTL.CLAIMS_DIR)
        packets, packet_errors = CTL.load_records(CTL.PACKETS_DIR)
        self.assertEqual(claim_errors, [])
        self.assertEqual(packet_errors, [])
        return (
            CTL.read_json(CTL.LM_WORK_REGISTRY_PATH),
            CTL.read_json(CTL.LM_WORK_REGISTRY_SCHEMA_PATH),
            CTL.read_json(CTL.ARCH_PATH),
            claims,
            packets,
            CTL.read_json(CTL.LM_EVIDENCE_PATH),
            CTL.parse_proof_registry(),
        )

    def _living_mind_work_errors(self, mutate):
        registry, schema, architecture, claims, packets, evidence, proof_decls = (
            self._living_mind_work_fixture()
        )
        mutate(registry)
        return CTL.living_mind_work_registry_validation_errors(
            registry, schema, architecture, claims, packets, evidence, proof_decls
        )

    def _living_mind_command_context_fixture(self):
        return prepared_program_context()

    def _submitted_living_mind_work_context_fixture(self):
        """Build the historical submitted-state fixture these lifecycle tests need.

        The canonical registry legitimately advances over time.  Lifecycle unit
        tests must construct their own pre-adjudication state instead of
        inheriting whatever state LMWORK-0001 has reached at current HEAD.
        """
        context = self._living_mind_command_context_fixture()
        work_index = CTL.living_mind_work_index(
            context["living_mind_work_registry"]
        )
        work_index["LMWORK-0001"]["queue_state"] = "submitted"
        work_index["LMEXP-0001"]["queue_state"] = "paused"
        return context

    def _contextual_work_registry_reader(self, context):
        """Read the synthetic registry while preserving all other real fixtures."""
        original_read_json = CTL.read_json

        def read(path):
            if Path(path) == CTL.LM_WORK_REGISTRY_PATH:
                return copy.deepcopy(context["living_mind_work_registry"])
            return original_read_json(path)

        return read

    def test_lm_claim_binds_worker_scope_and_atomically_enforces_resource_limit(self):
        registry = CTL.read_json(CTL.LM_WORK_REGISTRY_PATH)
        work = CTL.living_mind_work_index(registry)["LMWORK-0012"]
        # Exercise the claim path from a synthetic ready state; canonical work
        # may legitimately advance to a terminal lifecycle state over time.
        work["queue_state"] = "ready"
        registry["resource_limits"][work["resource_class"]] = 1
        context = {"living_mind_work_registry": registry}
        bundle = {
            "authority": {
                "commit": CTL.run_git("rev-parse", "HEAD"),
                "tree": CTL.run_git("rev-parse", "HEAD^{tree}"),
                "work_registry_sha256": CTL.sha256_file(
                    CTL.LM_WORK_REGISTRY_PATH
                ),
            },
            "work": work,
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
            "broker_release_scope": list(CTL.LM_BROKER_RELEASE_PATHS),
            "context_sha256": "4" * 64,
        }
        observed_required_paths = []

        def authorize(_home, session_id, _packet, _roles, **kwargs):
            observed_required_paths.append(tuple(kwargs["required_paths"]))
            return Path("session.json"), {
                "id": session_id,
                "actor": "worker",
                "provider": "test",
                "model": "test-model",
                "expires_at": "2099-01-01T00:00:00Z",
            }

        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text)
        ), mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "living_mind_work_context", return_value=bundle
        ), mock.patch.object(
            CTL, "authorize_session", side_effect=authorize
        ):
            claimed = CTL.claim_living_mind_work(
                context,
                work["id"],
                "session-one",
                bundle["context_sha256"],
                "execution-one",
                "claim-one",
            )
            self.assertEqual(claimed["resource_class"], work["resource_class"])
            self.assertEqual(
                claimed["worker_write_scope"],
                CTL.living_mind_worker_write_scope(work),
            )
            self.assertEqual(
                observed_required_paths[0],
                tuple(CTL.living_mind_worker_write_scope(work)),
            )
            with self.assertRaisesRegex(CTL.ProgramError, "resource class design is full"):
                CTL.claim_living_mind_work(
                    context,
                    work["id"],
                    "session-two",
                    bundle["context_sha256"],
                    "execution-two",
                    "claim-two",
                )
            claim_path = Path(tmp_text) / "work_claims" / f"{claimed['id']}.json"
            tampered = CTL.read_json(claim_path)
            tampered["resource_class"] = "formalization"
            with self.assertRaisesRegex(CTL.ProgramError, "binding drifted"):
                CTL.validate_active_work_claim_bindings([tampered], registry)
            del tampered["resource_class"]
            with self.assertRaisesRegex(CTL.ProgramError, "lacks resource/scope binding"):
                CTL.validate_work_claim(tampered, claim_path)

    def test_lm_claim_rebuilds_authority_under_lock_before_publication(self):
        """A queue transition between context issue and lock acquisition stops claim."""

        registry = CTL.read_json(CTL.LM_WORK_REGISTRY_PATH)
        work = CTL.living_mind_work_index(registry)["LMWORK-0012"]
        work["queue_state"] = "ready"
        issued_context = {"living_mind_work_registry": registry}
        bundle = {
            "authority": {
                "commit": "1" * 40,
                "tree": "2" * 40,
                "work_registry_sha256": "3" * 64,
            },
            "work": work,
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
            "broker_release_scope": list(CTL.LM_BROKER_RELEASE_PATHS),
            "context_sha256": "4" * 64,
        }
        locked_context = copy.deepcopy(issued_context)
        CTL.living_mind_work_index(
            locked_context["living_mind_work_registry"]
        )[work["id"]]["queue_state"] = "paused"

        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text)
        ), mock.patch.object(
            CTL, "living_mind_work_context", return_value=bundle
        ), mock.patch.object(
            CTL,
            "validated_living_mind_command_context",
            return_value=locked_context,
        ), mock.patch.object(
            CTL, "authorize_session"
        ) as authorize, self.assertRaisesRegex(
            CTL.ProgramError, r"became paused before claim publication"
        ):
            CTL.claim_living_mind_work(
                issued_context,
                work["id"],
                "session-one",
                bundle["context_sha256"],
                "execution-one",
                "claim-one",
            )
        authorize.assert_not_called()

    def test_lm_claim_rechecks_exact_authority_immediately_before_publication(self):
        registry = CTL.read_json(CTL.LM_WORK_REGISTRY_PATH)
        work = CTL.living_mind_work_index(registry)["LMWORK-0012"]
        work["queue_state"] = "ready"
        context = {"living_mind_work_registry": registry}
        bundle = {
            "authority": {
                "commit": "1" * 40,
                "tree": "2" * 40,
                "work_registry_sha256": "3" * 64,
            },
            "work": work,
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
            "broker_release_scope": list(CTL.LM_BROKER_RELEASE_PATHS),
            "context_sha256": "4" * 64,
        }
        session = {
            "id": "session-one",
            "actor": "worker",
            "provider": "test",
            "model": "test-model",
            "expires_at": "2099-01-01T00:00:00Z",
        }

        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text)
        ), mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "living_mind_work_context", return_value=bundle
        ), mock.patch.object(
            CTL, "authorize_session", return_value=(Path("session.json"), session)
        ), mock.patch.object(
            CTL, "active_work_claims", return_value=[]
        ), mock.patch.object(
            CTL, "begin_idempotent_operation"
        ) as begin, self.assertRaisesRegex(
            CTL.ProgramError, r"authority moved before claim publication"
        ):
            CTL.claim_living_mind_work(
                context,
                work["id"],
                session["id"],
                bundle["context_sha256"],
                "execution-one",
                "claim-one",
            )
        begin.assert_not_called()

    def test_lm_claim_defensively_rechecks_dependencies_before_launch(self):
        """Even a validation-bypassed ready bit cannot launch past a blocker."""

        registry = CTL.read_json(CTL.LM_WORK_REGISTRY_PATH)
        work_index = CTL.living_mind_work_index(registry)
        successor = work_index["LMWORK-0033"]
        prerequisite = work_index["LMWORK-0034"]
        self.assertEqual(successor["queue_state"], "paused")
        self.assertEqual(prerequisite["queue_state"], "blocked")
        successor["queue_state"] = "ready"
        successor["depends_on"] = sorted(
            set(successor.get("depends_on", [])) | {prerequisite["id"]}
        )
        context = {"living_mind_work_registry": registry}
        with self.assertRaisesRegex(
            CTL.ProgramError,
            r'(?s)LMWORK-0033 has incomplete registered dependencies: .*blocked.*LMWORK-0034',
        ), mock.patch.object(CTL, "living_mind_work_context") as build_context:
            CTL.claim_living_mind_work(
                context,
                successor["id"],
                "session-one",
                "a" * 64,
                "execution-one",
                "claim-one",
            )
        build_context.assert_not_called()

    def _committed_formal_release_binding(self, work_id):
        cached = type(self)._formal_release_binding_cache.get(work_id)
        if cached is not None:
            return copy.deepcopy(cached)
        events, errors = CTL.load_records(CTL.EVENTS_DIR)
        self.assertEqual(errors, [])
        matches = [
            event
            for event in events.values()
            if event.get("payload", {}).get("work_id") == work_id
            and isinstance(
                event.get("payload", {}).get("formal_submission"), dict
            )
        ]
        self.assertEqual(len(matches), 1)
        payload = matches[0]["payload"]
        fixture = {
            "provider": payload["provider"],
            "model": payload["model"],
            "formal_submission": payload["formal_submission"],
        }
        type(self)._formal_release_binding_cache[work_id] = fixture
        return copy.deepcopy(fixture)

    def _write_release_reservation_operation(
        self,
        home,
        *,
        registry=None,
        work_id="LMFORMAL-0011",
        state="complete",
        status="complete",
        session_id="session-one",
        key="release-one",
    ):
        target_queue_state = {
            "complete": "submitted",
            "paused": "paused",
            "blocked": "blocked",
            "failed": "blocked",
        }[status]
        authority_commit = None
        if registry is None:
            registry_path = str(CTL.LM_WORK_REGISTRY_PATH.relative_to(CTL.ROOT))
            for submission_commit in CTL.run_git(
                "log", "--format=%H", "--", registry_path
            ).splitlines():
                parents = CTL.run_git(
                    "rev-list", "--parents", "-n", "1", submission_commit
                ).split()
                if len(parents) != 2:
                    continue
                before = CTL.committed_file_bytes(parents[1], registry_path)
                after = CTL.committed_file_bytes(submission_commit, registry_path)
                if before is None or after is None:
                    continue
                before_registry = json.loads(before)
                after_registry = json.loads(after)
                before_work = CTL.living_mind_work_index(before_registry).get(work_id)
                after_work = CTL.living_mind_work_index(after_registry).get(work_id)
                if (
                    isinstance(before_work, dict)
                    and isinstance(after_work, dict)
                    and before_work.get("queue_state") == "ready"
                    and after_work.get("queue_state") == "submitted"
                ):
                    authority_commit = parents[1]
                    source_registry = before_registry
                    break
            self.assertIsNotNone(authority_commit)
        else:
            authority_commit = CTL.run_git("rev-parse", "HEAD")
            source_registry = copy.deepcopy(registry)
        source_work = CTL.living_mind_work_index(source_registry)[work_id]
        source_work["queue_state"] = "ready"
        registry = copy.deepcopy(source_registry)
        work = CTL.living_mind_work_index(registry)[work_id]
        work["queue_state"] = target_queue_state
        head = authority_commit
        tree = CTL.run_git("rev-parse", f"{head}^{{tree}}")
        source_registry_bytes = CTL.stable_json(source_registry)
        source_registry_sha256 = hashlib.sha256(
            source_registry_bytes.encode("utf-8")
        ).hexdigest()
        packet = CTL.committed_packet_record(head, work["packet_id"])
        self.assertIsInstance(packet, dict)
        actor = packet["roles"]["integrator"]
        formal_fixture = (
            self._committed_formal_release_binding(work_id)
            if status == "complete"
            else None
        )
        provider = formal_fixture["provider"] if formal_fixture else "openai"
        model = formal_fixture["model"] if formal_fixture else "test-model"
        claim_idempotency_key = "claim-one-key"
        execution_id = "execution-one"
        claim_id = (
            f"20260812T000000Z-{work['id']}-"
            f"{hashlib.sha256((session_id + execution_id + claim_idempotency_key).encode()).hexdigest()[:8]}"
        )
        ended_at = "2026-08-12T00:01:00Z"
        summary = f"formal source released as {status} for journal replay"
        context_substance = {
            "authority": {
                "repository": "FOUNDATION",
                "commit": head,
                "tree": tree,
                "work_registry_sha256": source_registry_sha256,
            },
            "work": source_work,
            "worker_write_scope": CTL.living_mind_worker_write_scope(source_work),
            "broker_release_scope": list(CTL.LM_BROKER_RELEASE_PATHS),
        }
        context_sha256 = hashlib.sha256(
            CTL.stable_json(context_substance).encode("utf-8")
        ).hexdigest()
        context_path = home / "contexts" / f"{context_sha256}.json"
        context_path.parent.mkdir(parents=True, exist_ok=True)
        context_path.write_text(
            CTL.stable_json({
                **context_substance,
                "context_sha256": context_sha256,
            }),
            encoding="utf-8",
        )
        source_session = {
            "schema_version": 1,
            "id": session_id,
            "actor": actor,
            "provider": provider,
            "model": model,
            "packet": work["packet_id"],
            "role": "integrator",
            "mode": "write",
            "write_scope": CTL.living_mind_worker_write_scope(source_work),
            "branch": "codex/test",
            "worktree": str(CTL.ROOT),
            "base_commit": head,
            "started_at": "2026-08-12T00:00:00Z",
            "expires_at": "2026-08-12T08:00:00Z",
            "status": "complete",
            "ended_at": ended_at,
            "recovery_note": "test release completed",
        }
        source_session_path = home / "sessions" / f"{session_id}.json"
        source_session_path.parent.mkdir(parents=True, exist_ok=True)
        source_session_path.write_text(
            CTL.stable_json(source_session), encoding="utf-8"
        )
        claim = {
            "schema_version": 1,
            "id": claim_id,
            "work_id": work["id"],
            "question_key": work["question_key"],
            "session_id": session_id,
            "actor": actor,
            "provider": provider,
            "model": model,
            "packet": work["packet_id"],
            "concurrency_group": work["concurrency_group"],
            "resource_class": work.get(
                "resource_class", work["concurrency_group"]
            ),
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
            "authority_commit": head,
            "authority_tree": tree,
            "registry_sha256": source_registry_sha256,
            "context_sha256": context_sha256,
            "idempotency_key": claim_idempotency_key,
            "execution_id": execution_id,
            "started_at": "2026-08-12T00:00:00Z",
            "expires_at": "2026-08-12T08:00:00Z",
            "status": status,
            "summary": summary,
            "ended_at": ended_at,
        }
        event = {
            "schema_version": 1,
            "kind": "decision",
            "packet": work["packet_id"],
            "actor": claim["actor"],
            "at": "2026-08-12T00:01:00Z",
            "commit": head,
            "branch": "codex/test",
            "payload": {
                "session": session_id,
                "role": "integrator",
                "decision": "submit_living_mind_work",
                "work_id": work["id"],
                "claim_id": claim_id,
                "execution_id": claim["execution_id"],
                "previous_queue_state": "ready",
                "queue_state": target_queue_state,
                "worker_status": status,
                "summary": summary,
                "authority_commit": head,
                "context_sha256": claim["context_sha256"],
                "credit": False,
            },
        }
        formal_request_id = None
        if status == "complete":
            binding = copy.deepcopy(formal_fixture)
            formal_submission = binding["formal_submission"]
            request = formal_submission["request"]
            request["identity"] = {
                "actor": event["actor"],
                "provider": provider,
                "model": model,
                "session_id": session_id,
                "work_id": work["id"],
                "claim_id": claim_id,
                "execution_id": claim["execution_id"],
                "packet": event["packet"],
            }
            request["authority"]["context_sha256"] = claim["context_sha256"]
            request_digest = CTL._load_trusted_executor_module().formal_request_digest(
                request
            )
            request["request_id"] = request_digest
            request["request_sha256"] = request_digest
            formal_submission["formal_request_sha256"] = request_digest
            event["payload"].update(binding)
            formal_request_id = request_digest
        event["content_sha256"] = CTL.event_content_sha256(event)
        event["id"] = (
            "20260812T000100Z-LM-CORE-RIG-decision-"
            + event["content_sha256"][:12]
        )
        event_path = CTL.EVENTS_DIR / f"{event['id']}.json"
        if not hasattr(self, "_synthetic_journal_event_intros"):
            self._synthetic_journal_event_intros = {}
            patcher = mock.patch.object(
                CTL,
                "exact_event_introduction_commits",
                side_effect=lambda candidate, _path: list(
                    self._synthetic_journal_event_intros.get(
                        candidate.get("id"), []
                    )
                ),
            )
            patcher.start()
            self.addCleanup(patcher.stop)
        self._synthetic_journal_event_intros[event["id"]] = [head]
        response = {
            "claim_id": claim_id,
            "work_id": work["id"],
            "status": status,
            "queue_state": target_queue_state,
            "ended_at": ended_at,
            "event_id": event["id"],
            "event_path": str(event_path.relative_to(CTL.ROOT)),
            "credit": False,
            "restart_required": True,
        }
        claim_path = home / "work_claims" / f"{claim_id}.json"
        active_claim = dict(claim)
        for field in ("summary", "ended_at"):
            active_claim.pop(field, None)
        active_claim["status"] = "active"
        claim_path.parent.mkdir(parents=True, exist_ok=True)
        claim_path.write_text(CTL.stable_json(active_claim), encoding="utf-8")
        recovery = CTL.recovery_write_plan(
            home,
            (
                (CTL.LM_WORK_REGISTRY_PATH, CTL.stable_json(registry)),
                (event_path, CTL.stable_json(event)),
                (claim_path, CTL.stable_json(claim)),
            ),
            response,
        )
        registry_write = next(
            row for row in recovery["writes"]
            if row["root"] == "repository"
            and row["path"] == "program/living_mind/work_registry.json"
        )
        registry_write["preimage"] = source_registry_bytes
        registry_write["preimage_sha256"] = source_registry_sha256
        operation = {
            "schema_version": 1,
            "session_id": session_id,
            "tool": "lm-release",
            "key": key,
            "request_sha256": hashlib.sha256(CTL.stable_json({
                "claim_id": claim_id,
                "session_id": session_id,
                "execution_id": claim["execution_id"],
                "status": response["status"],
                "summary": summary,
                "formal_request_id": formal_request_id,
            }).encode("utf-8")).hexdigest(),
            "state": state,
            "claim_id": claim_id,
            "packet": work["packet_id"],
            "recovery": recovery,
        }
        if state == "complete":
            operation["response"] = response
        path = CTL.operation_record_path(home, session_id, "lm-release", key)
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(CTL.stable_json(operation), encoding="utf-8")
        return path, operation, registry, work, claim, event, response

    def _write_reservation_disposition_operation(
        self,
        home,
        source_registry,
        work,
        source,
        *,
        session_id="adjudicator-session",
        session_role="adjudicator",
        mapped_packet_id=None,
        unmapped=False,
    ):
        authority_registry = copy.deepcopy(source_registry)
        if unmapped:
            authority_registry["work_items"] = [
                row
                for row in authority_registry["work_items"]
                if row.get("id") != work["id"]
            ]
            authority_work = None
        else:
            authority_work = CTL.living_mind_work_index(authority_registry)[work["id"]]
            authority_work["queue_state"] = "ready"
            if mapped_packet_id is not None:
                authority_work["packet_id"] = mapped_packet_id
        authority_bytes = CTL.stable_json(authority_registry).encode("utf-8")
        head = CTL.run_git("rev-parse", "HEAD")
        tree = CTL.run_git("rev-parse", "HEAD^{tree}")
        actor = "fresh-lm-core-evidence-adjudicator"
        session = {
            "schema_version": 1,
            "id": session_id,
            "actor": actor,
            "provider": "openai",
            "model": "test-model",
            "packet": source["packet"],
            "role": session_role,
            "mode": "write",
            "write_scope": [],
            "branch": "codex/test",
            "worktree": str(CTL.ROOT),
            "base_commit": head,
            "started_at": "2026-08-12T00:30:00Z",
            "expires_at": "2026-08-12T02:00:00Z",
            "status": "complete",
            "ended_at": "2026-08-12T01:30:00Z",
            "recovery_note": "test disposition complete",
        }
        session_path = home / "sessions" / f"{session_id}.json"
        session_path.parent.mkdir(parents=True, exist_ok=True)
        session_path.write_text(CTL.stable_json(session), encoding="utf-8")
        request = {
            "source_operation_id": source["operation_id"],
            "source_operation_sha256": source["source_operation_sha256"],
            "reason": "candidate branch intentionally abandoned",
        }
        response = {
            "schema_version": 1,
            "kind": "living_mind_release_reservation_disposition",
            "disposition": "abandoned",
            "source_operation_id": source["operation_id"],
            "source_operation_sha256": source["source_operation_sha256"],
            "work_id": source["work_id"],
            "question_key": source["question_key"],
            "packet": source["packet"],
            "submission_event_id": source["submission_event_id"],
            "submission_event_content_sha256": source[
                "submission_event_content_sha256"
            ],
            "mapped_work_id": None if authority_work is None else work["id"],
            "mapped_work_record_sha256": (
                None
                if authority_work is None
                else CTL.living_mind_work_record_sha256(authority_work)
            ),
            "adjudicator_session_id": session_id,
            "adjudicator_actor": actor,
            "adjudicator_role": "adjudicator",
            "adjudicator_provider": session["provider"],
            "adjudicator_model": session["model"],
            "session_started_at": session["started_at"],
            "session_base_commit": session["base_commit"],
            "session_branch": session["branch"],
            "session_worktree": session["worktree"],
            "authority_commit": head,
            "authority_tree": tree,
            "registry_sha256": hashlib.sha256(authority_bytes).hexdigest(),
            "reason": request["reason"],
            "disposed_at": "2026-08-12T01:00:00Z",
            "repository_mutated": False,
            "credit": False,
        }
        CTL.record_idempotent_response(
            home,
            session_id,
            "lm-reservation-abandon",
            "abandon-one",
            request,
            response,
        )
        return authority_bytes, session_path

    @staticmethod
    def _disposition_committed_bytes(authority_bytes):
        authority_commit = CTL.run_git("rev-parse", "HEAD")
        registry_path = str(CTL.LM_WORK_REGISTRY_PATH.relative_to(CTL.ROOT))
        original = CTL.committed_file_bytes

        def read(commit, path):
            if commit == authority_commit and path == registry_path:
                return authority_bytes
            return original(commit, path)

        return read

    @staticmethod
    def _reseal_recovery_value(operation, root, path, value):
        row = next(
            item for item in operation["recovery"]["writes"]
            if item["root"] == root and item["path"] == path
        )
        row["postimage"] = CTL.stable_json(value)
        row["postimage_sha256"] = hashlib.sha256(
            row["postimage"].encode("utf-8")
        ).hexdigest()

    def _reseal_formal_release_operation(
        self, operation, event, claim, response
    ):
        binding = event["payload"]["formal_submission"]
        request = binding["request"]
        digest = CTL._load_trusted_executor_module().formal_request_digest(request)
        request["request_id"] = digest
        request["request_sha256"] = digest
        binding["formal_request_sha256"] = digest
        event["content_sha256"] = CTL.event_content_sha256(event)
        self._reseal_recovery_value(
            operation, "repository", response["event_path"], event
        )
        operation["request_sha256"] = hashlib.sha256(
            CTL.stable_json({
                "claim_id": claim["id"],
                "session_id": claim["session_id"],
                "execution_id": claim["execution_id"],
                "status": response["status"],
                "summary": claim["summary"],
                "formal_request_id": digest,
            }).encode("utf-8")
        ).hexdigest()

    def test_submitted_release_reservation_blocks_stale_ready_claim_and_schedule(self):
        registry = copy.deepcopy(CTL.read_json(CTL.LM_WORK_REGISTRY_PATH))
        work = CTL.living_mind_work_index(registry)["LMFORMAL-0011"]
        work["queue_state"] = "ready"
        reservation = {
            "work_id": work["id"],
            "question_key": work["question_key"],
            "operation_id": "a" * 64,
            "submission_event_id": "submission-event",
        }
        context = {"living_mind_work_registry": registry}
        bundle = {
            "authority": {
                "commit": "1" * 40,
                "tree": "2" * 40,
                "work_registry_sha256": "3" * 64,
            },
            "work": work,
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
            "broker_release_scope": list(CTL.LM_BROKER_RELEASE_PATHS),
            "context_sha256": "4" * 64,
        }
        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text)
        ), mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "living_mind_work_context", return_value=bundle
        ), mock.patch.object(
            CTL, "submitted_work_reservations", return_value=[reservation]
        ), mock.patch.object(
            CTL, "authorize_session"
        ) as authorize, self.assertRaisesRegex(
            CTL.ProgramError, "submitted cross-worktree reservation"
        ):
            CTL.claim_living_mind_work(
                context,
                work["id"],
                "session-one",
                bundle["context_sha256"],
                "execution-one",
                "claim-one",
            )
        authorize.assert_not_called()

        plan = CTL.build_scheduler_plan(
            registry,
            active_work_ids=CTL.reserved_ready_work_ids(registry, [reservation]),
        )
        by_id = {row["work_id"]: row for row in plan["work"]}
        self.assertEqual(by_id[work["id"]]["readiness"], "active")
        self.assertNotIn(
            work["id"], {row["work_id"] for row in plan["launch_candidates"]}
        )

        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text)
        ), mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "living_mind_v2_active", return_value=False
        ), mock.patch.object(
            CTL, "active_work_claims", return_value=[]
        ), mock.patch.object(
            CTL, "submitted_work_reservations", return_value=[reservation]
        ):
            output = StringIO()
            with redirect_stdout(output):
                self.assertEqual(
                    CTL.cmd_lm_schedule(SimpleNamespace(json=True)), 0
                )
        rendered = json.loads(output.getvalue())
        rendered_row = next(
            row for row in rendered["work"] if row["work_id"] == work["id"]
        )
        self.assertEqual(rendered_row["readiness"], "active")
        self.assertNotIn(
            work["id"],
            {row["work_id"] for row in rendered["launch_candidates"]},
        )

    def test_terminal_local_work_makes_old_submitted_reservation_inert(self):
        registry = copy.deepcopy(CTL.read_json(CTL.LM_WORK_REGISTRY_PATH))
        work = CTL.living_mind_work_index(registry)["LMFORMAL-0011"]
        work["queue_state"] = "complete"
        reservation = {
            "work_id": work["id"],
            "question_key": work["question_key"],
            "operation_id": "a" * 64,
            "submission_event_id": "submission-event",
        }
        self.assertEqual(CTL.reserved_ready_work_ids(registry, [reservation]), [])

    def test_submitted_reservation_identity_disagreement_fails_closed(self):
        registry = copy.deepcopy(CTL.read_json(CTL.LM_WORK_REGISTRY_PATH))
        first = CTL.living_mind_work_index(registry)["LMFORMAL-0011"]
        second = next(
            row for row in registry["work_items"] if row["id"] != first["id"]
        )
        reservation = {
            "work_id": first["id"],
            "question_key": second["question_key"],
            "operation_id": "a" * 64,
            "submission_event_id": "submission-event",
        }
        with self.assertRaisesRegex(CTL.ProgramError, "identity disagrees"):
            CTL.reserved_ready_work_ids(registry, [reservation])

    def test_unknown_submitted_reservation_fails_closed(self):
        registry = copy.deepcopy(CTL.read_json(CTL.LM_WORK_REGISTRY_PATH))
        reservation = {
            "work_id": "LMWORK-FUTURE-ONLY",
            "question_key": "FUTURE:QUESTION:NOT:ON:THIS:BRANCH",
            "operation_id": "a" * 64,
        }
        with self.assertRaisesRegex(CTL.ProgramError, "unknown to this work registry"):
            CTL.reserved_ready_work_ids(registry, [reservation])

    def test_effective_active_work_ids_deduplicate_every_authority_surface(self):
        registry = copy.deepcopy(CTL.read_json(CTL.LM_WORK_REGISTRY_PATH))
        work = CTL.living_mind_work_index(registry)["LMFORMAL-0011"]
        work["queue_state"] = "submitted"
        claim = {
            "id": "claim-one",
            "work_id": work["id"],
            "question_key": work["question_key"],
            "packet": work["packet_id"],
            "concurrency_group": work["concurrency_group"],
            "resource_class": work["resource_class"],
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
        }
        reservation = {
            "work_id": work["id"],
            "question_key": work["question_key"],
            "operation_id": "a" * 64,
        }
        # Other canonical work may also be submitted.  The invariant here is
        # set union across all three authority surfaces, not a frozen singleton.
        expected = sorted(
            row["id"]
            for row in registry["work_items"]
            if row["queue_state"] == "submitted"
        )
        effective = CTL.effective_active_work_ids(
            registry, [claim], [reservation]
        )
        self.assertEqual(effective, expected)
        self.assertEqual(effective.count(work["id"]), 1)

    def test_effective_active_work_ids_rejects_split_brain_live_claims(self):
        registry = copy.deepcopy(CTL.read_json(CTL.LM_WORK_REGISTRY_PATH))
        work = CTL.living_mind_work_index(registry)["LMFORMAL-0011"]
        claim = {
            "id": "claim-one",
            "work_id": work["id"],
            "question_key": work["question_key"],
            "packet": work["packet_id"],
            "concurrency_group": work["concurrency_group"],
            "resource_class": work["resource_class"],
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
        }
        second = {**claim, "id": "claim-two"}
        with self.assertRaisesRegex(
            CTL.ProgramError, "duplicate active work-claim work_id"
        ):
            CTL.effective_active_work_ids(registry, [claim, second], [])

    def test_direct_claim_counts_submitted_reservations_before_session_authorization(self):
        base = copy.deepcopy(CTL.read_json(CTL.LM_WORK_REGISTRY_PATH))
        ids = list(CTL.living_mind_work_index(base))
        target_id = "LMWORK-0012"
        blocker_id = next(item for item in ids if item not in {target_id})

        def run_case(mode):
            registry = copy.deepcopy(base)
            index = CTL.living_mind_work_index(registry)
            target = index[target_id]
            blocker = index[blocker_id]
            target["queue_state"] = "ready"
            target["depends_on"] = []
            blocker["queue_state"] = "ready"
            registry["max_active_claims"] = 8
            target["conflicts_with"] = []
            blocker["conflicts_with"] = []
            registry["concurrency_limits"][target["concurrency_group"]] = 8
            registry["resource_limits"][target["resource_class"]] = 8
            if mode == "global":
                registry["max_active_claims"] = 1
                expected = "work-claim limit is full"
            elif mode == "group":
                blocker["concurrency_group"] = target["concurrency_group"]
                registry["concurrency_limits"][target["concurrency_group"]] = 1
                expected = "concurrency group .* is full"
            elif mode == "resource":
                blocker["resource_class"] = target["resource_class"]
                registry["resource_limits"][target["resource_class"]] = 1
                expected = "resource class .* is full"
            else:
                blocker["conflicts_with"] = [target["id"]]
                expected = "conflicting work is active"
            reservation = {
                "work_id": blocker["id"],
                "question_key": blocker["question_key"],
                "operation_id": "a" * 64,
            }
            context = {"living_mind_work_registry": registry}
            bundle = {
                "authority": {
                    "commit": "1" * 40,
                    "tree": "2" * 40,
                    "work_registry_sha256": "3" * 64,
                },
                "work": target,
                "worker_write_scope": CTL.living_mind_worker_write_scope(target),
                "broker_release_scope": list(CTL.LM_BROKER_RELEASE_PATHS),
                "context_sha256": "4" * 64,
            }
            with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
                CTL, "coord_home", return_value=Path(tmp_text)
            ), mock.patch.object(
                CTL, "validated_living_mind_command_context", return_value=context
            ), mock.patch.object(
                CTL, "living_mind_work_context", return_value=bundle
            ), mock.patch.object(
                CTL, "submitted_work_reservations", return_value=[reservation]
            ), mock.patch.object(
                CTL, "active_work_claims", return_value=[]
            ), mock.patch.object(
                CTL, "authorize_session"
            ) as authorize, self.assertRaisesRegex(CTL.ProgramError, expected):
                CTL.claim_living_mind_work(
                    context,
                    target["id"],
                    "session-one",
                    bundle["context_sha256"],
                    "execution-one",
                    f"claim-{mode}",
                )
            authorize.assert_not_called()

        for mode in ("global", "group", "resource", "conflict"):
            with self.subTest(mode=mode):
                run_case(mode)

    def test_release_journal_reservation_rejects_resealed_cross_object_drift(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            path, operation, _registry, work, claim, _event, _response = (
                self._write_release_reservation_operation(home)
            )
            reservations = CTL.submitted_work_reservations(home)
            self.assertEqual(reservations[0]["work_id"], work["id"])
            self.assertEqual(
                reservations[0]["question_key"], work["question_key"]
            )

            # Re-sealing one postimage defeats a digest-only check.  The
            # cross-object work/question relation must still reject it.
            claim["question_key"] = "FORGED:OTHER:QUESTION"
            self._reseal_recovery_value(
                operation,
                "coordination",
                f"work_claims/{claim['id']}.json",
                claim,
            )
            path.write_text(CTL.stable_json(operation), encoding="utf-8")
            with self.assertRaisesRegex(CTL.ProgramError, "bindings disagree"):
                CTL.submitted_work_reservations(home)

    def test_formal_release_journal_roundtrips_share_the_binding_policy(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            _path, _operation, _registry, work, _claim, event, _response = (
                self._write_release_reservation_operation(home)
            )
            self.assertIn("formal_submission", event["payload"])
            reservations = CTL._validated_release_work_reservations(home)
            self.assertEqual(len(reservations), 1)
            self.assertEqual(reservations[0]["work_id"], work["id"])

        for index, status in enumerate(("paused", "blocked", "failed"), start=1):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                _path, _operation, _registry, _work, _claim, event, response = (
                    self._write_release_reservation_operation(
                        home,
                        status=status,
                        session_id=f"negative-session-{index}",
                        key=f"negative-release-{index}",
                    )
                )
                self.assertNotIn("formal_submission", event["payload"])
                self.assertEqual(
                    (response["status"], response["queue_state"]),
                    (status, "paused" if status == "paused" else "blocked"),
                )
                self.assertEqual(
                    CTL._validated_release_work_reservations(home), []
                )

    def test_real_frozen_release_bus_replays_all_cutover_and_42_reservations(self):
        """The exact pre-repair journal remains a permanent compatibility test."""

        expected = (
            ("03fcf5cbd2fb9229ce6bd764a19bbedff2c0ab0b44c958d3db9a820f1ed8aa3a", "LMWORK-0027"),
            ("07ee1bf4e94fcbbdcce0316df919ce238f10ab6f42dbc621e105ff7383d5452d", "LMFORMAL-0002"),
            ("0912bd5476b3b420131e30e7cc2940e0206a342f86a687062b80df2c8d0b8451", "LMWORK-0009"),
            ("0de2e9dc9fd9059a72b62be82a99aa9a9c0533328decdfae591add502420c831", "LMWORK-0025"),
            ("0e673da3d5f9336fdecbbb9e6f6f2c9c74cabfca4d710742aec0888ad289e288", "LMWORK-0047"),
            ("1a583f783b57363f33933fba37f0ddf5358837a2594ed00cf5391f8c4c1b76bf", "LMWORK-0032"),
            ("23e139b9aaaa540525b877d74eff90d83ed774e5f04f49eaf054ccdbe50fad90", "LMWORK-0030"),
            ("2906aa15092ab98b16cf8fb8fa3255bec4be6da17cfce17965b4c411b090e872", "LMFORMAL-0003"),
            ("2f89292b71d0163d6fb651c0b2f27761301c34b2307ff84e676a8d0d7dbea481", "LMWORK-0012"),
            ("3372c76df1ee38bb67c2a80eacfd5d627b7f8b3d0827e2dd28e4441cc6b9f452", "LMFORMAL-0015"),
            ("38c22cbc9acdb55cc457cf986334df76c8ca98314c551f58b08934dfdc927835", "LMWORK-0001"),
            ("471e3d93f7df814e41c4c914975f02eaa9a77cce05f25f7e6cbd8c5a57fde995", "LMWORK-0034"),
            ("5ba5fa50fc75ea8f28ea4245ab041c32a2172bc66fb8ee8378d5baaa3842ac74", "LMWORK-0013"),
            ("641b0890abefc0b4ed7504d467beab90e71346e2a886a1c72bbf31170f684973", "LMFORMAL-0014"),
            ("6e1e98d2da317a5d0e60100fbd0563adfcb87369699802ebb8d5f0babf17aea0", "LMFORMAL-0011"),
            ("6ead5d5c9ec2204b8207dda47d99c5e019ba443c324e928242ceeb3c124798b9", "LMWORK-0014"),
            ("79010f85f0f3da260077bb8f76ffad8f31221f0f72d995fe17e612506b19d45b", "LMWORK-0048"),
            ("7d9e3decce345456752811fbfbd1f7528a40c1e037286f8e11bd8fa529a6d75c", "LMWORK-0031"),
            ("822b779e36ccd0b2e1ff913bfe1450db77f298f99b2d75ba22f9a3e889de7051", "LMWORK-0028"),
            ("855c33c64789508f5aa2ab2dedec1748440afa9178b1c80f43d574455fa98c50", "LMWORK-0016"),
            ("87a2b0417d3f6d7c51a2a5af136f2845b641407934254df0edc4fb5713814800", "LMWORK-0015"),
            ("9386b36e496130d28ab54e53f238f85a6fb2dc9523c5fc5f10521a5da12de736", "LMFORMAL-0006"),
            ("94307bff007b2da5b946356bdf78a6b12e0ceea1ef725c362318837361a674ec", "LMFORMAL-0001"),
            ("94ada10b087fab2bac27ec3ff36f8d8bee174b568508ecbe41a3dce84dc6656c", "LMWORK-0042"),
            ("998442bad2a6b3e2154a71e07543280c17186c570a42bfb2a5b9470c2252490c", "LMFORMAL-0004"),
            ("9c4c7bb1e3c5976809d30355bf1b3871f3d512645ccb90d21f6f93038592ff96", "LMFORMAL-0007"),
            ("a8bc5fec47b656b54e7701d666d6577675819fe0ca3d288f446a4557e2a0885e", "LMWORK-0037"),
            ("aec3b92ba173b3a1efb3a318e141e00c3ed2edf690a6a45fb5260ef9bd813e79", "LMFORMAL-0016"),
            ("b2fe31e958994f138fd3a1fa1ef6d30af5ac80e580fa1ce03acdce294efc2c32", "LMFORMAL-0012"),
            ("b6e92ad3f5a6b54a2a762218ccfdc9c49ce40709fa1fbdeb2a2530edadc7cdcc", "LMWORK-0029"),
            ("ba1d3dfcfb9a17b470b1a1b2599285ad9ae535438572eadbb14856a88dbb9dfa", "LMWORK-0044"),
            ("bbe8f58f1495e2935e68a56563106e41404967712f40805855d8ee766525cff5", "LMWORK-0026"),
            ("be606c57c5d66f6793fe811606d0068300fff9294d3795abb0aa1f8a391830ef", "LMWORK-0035"),
            ("c2910c157fe69b402cfc943861e93cc159635b70d87cad2f70ad9c199a8e082c", "LMWORK-0046"),
            ("c7c6ff5abc4bd1569724fb60eb63aba5b2c7f4c7a1a973e6e932395818f3a59e", "LMWORK-0024"),
            ("c897fca13e08a8dc8467b7d0efdfb3acaa7a6accd94d36883dc425f265d2e87c", "LMWORK-0043"),
            ("d181a776a616dba1d94128ebe4ff0158f6e8b9dd6fe3e9f54aa16a2d8e7e341c", "LMWORK-0012"),
            ("e5c7da105cb9f205955e1c26b33c919ff45462c187e32cfe97f4503f303b8b0f", "LMWORK-0017"),
            ("ebb8f59f5961b2323d447219b59799b3f8a3a880d02d6ed9f6910f0beae952f3", "LMFORMAL-0008"),
            ("ebcee861ccafad1a5fc56765685d8e16a3702f319e98a3bde6c0aa5ca41bd610", "LMFORMAL-0005"),
            ("ee05555620176965fd84200745b4d8504f138ba83ba7ad4b3f78565bedb76ad6", "LMWORK-0022"),
            ("f190690ea7a692b8cde7e303b55da6485e520b5bb84e8aaea402a6197fa82620", "LMFORMAL-0009"),
        )
        source_home = CTL.coord_home()
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            for operation_id, _work_id in expected:
                source_operation = source_home / "operations" / f"{operation_id}.json"
                operation = CTL.read_json(source_operation)
                destination = home / "operations" / source_operation.name
                destination.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_operation, destination)

                session_id = operation["session_id"]
                source_session = source_home / "sessions" / f"{session_id}.json"
                destination_session = home / "sessions" / source_session.name
                destination_session.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_session, destination_session)

                claim_write = next(
                    row
                    for row in operation["recovery"]["writes"]
                    if row["root"] == "coordination"
                    and row["path"].startswith("work_claims/")
                )
                pre_claim = json.loads(claim_write["preimage"])
                context_sha256 = pre_claim["context_sha256"]
                source_context = source_home / "contexts" / f"{context_sha256}.json"
                destination_context = home / "contexts" / source_context.name
                destination_context.parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(source_context, destination_context)

            reservations = CTL._validated_release_work_reservations(home)
            self.assertEqual(
                tuple((row["operation_id"], row["work_id"]) for row in reservations),
                expected,
            )
            self.assertEqual(len(reservations), 42)
            observed_cutover = {
                row["work_id"]
                for row in reservations
                if row["work_id"].startswith("LMFORMAL-000")
            }
            self.assertEqual(
                observed_cutover,
                {f"LMFORMAL-{index:04d}" for index in range(1, 10)},
            )
            receipt = "\n".join(
                f"{row['operation_id']}:{row['source_operation_sha256']}:"
                f"{row['work_id']}:{row['submission_event_id']}"
                for row in reservations
            )
            self.assertEqual(
                hashlib.sha256(receipt.encode("utf-8")).hexdigest(),
                "cab04b20ae394fcd037440a20f5a7f5809889a0c87ea9f7d6dd0af4168e8fb86",
            )

    def test_formal_release_journal_rejects_fully_resealed_forbidden_bindings(self):
        fixture = self._committed_formal_release_binding("LMFORMAL-0011")
        for index, status in enumerate(("paused", "blocked", "failed"), start=1):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                path, operation, _registry, _work, claim, event, response = (
                    self._write_release_reservation_operation(
                        home,
                        status=status,
                        session_id=f"forged-negative-session-{index}",
                        key=f"forged-negative-release-{index}",
                    )
                )
                event["payload"].update(copy.deepcopy(fixture))
                event["content_sha256"] = CTL.event_content_sha256(event)
                self._reseal_recovery_value(
                    operation,
                    "repository",
                    response["event_path"],
                    event,
                )
                operation["request_sha256"] = hashlib.sha256(
                    CTL.stable_json({
                        "claim_id": claim["id"],
                        "session_id": claim["session_id"],
                        "execution_id": claim["execution_id"],
                        "status": status,
                        "summary": claim["summary"],
                        "formal_request_id": fixture["formal_submission"][
                            "formal_request_sha256"
                        ],
                    }).encode("utf-8")
                ).hexdigest()
                path.write_text(CTL.stable_json(operation), encoding="utf-8")
                with self.assertRaisesRegex(
                    CTL.ProgramError,
                    r"formal release binding failed .*formal_submission is forbidden",
                ):
                    CTL._validated_release_work_reservations(home)

    def test_formal_release_journal_rejects_fully_resealed_invalid_tuples(self):
        wrong_queue = {
            "complete": "blocked",
            "paused": "blocked",
            "blocked": "paused",
            "failed": "paused",
        }
        for index, (status, queue_state) in enumerate(wrong_queue.items(), start=1):
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                path, operation, registry, work, claim, event, response = (
                    self._write_release_reservation_operation(
                        home,
                        status=status,
                        session_id=f"invalid-tuple-session-{index}",
                        key=f"invalid-tuple-release-{index}",
                    )
                )
                work["queue_state"] = queue_state
                claim["status"] = status
                event["payload"]["queue_state"] = queue_state
                event["content_sha256"] = CTL.event_content_sha256(event)
                response["queue_state"] = queue_state
                operation["response"]["queue_state"] = queue_state
                operation["recovery"]["response"]["queue_state"] = queue_state
                self._reseal_recovery_value(
                    operation,
                    "repository",
                    "program/living_mind/work_registry.json",
                    registry,
                )
                self._reseal_recovery_value(
                    operation,
                    "repository",
                    response["event_path"],
                    event,
                )
                self._reseal_recovery_value(
                    operation,
                    "coordination",
                    f"work_claims/{claim['id']}.json",
                    claim,
                )
                path.write_text(CTL.stable_json(operation), encoding="utf-8")
                with self.assertRaisesRegex(
                    CTL.ProgramError, "release journal bindings disagree"
                ):
                    CTL._validated_release_work_reservations(home)

    def test_formal_release_journal_rejects_resealed_cross_work_request(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            path, operation, _registry, _work, claim, event, response = (
                self._write_release_reservation_operation(home)
            )
            donor = self._committed_formal_release_binding("LMFORMAL-0012")
            event["payload"].update(copy.deepcopy(donor))
            self._reseal_formal_release_operation(
                operation, event, claim, response
            )
            path.write_text(CTL.stable_json(operation), encoding="utf-8")
            with self.assertRaisesRegex(
                CTL.ProgramError,
                r"formal release durable authority failed .*"
                r"(identity mismatch|historical formal work authority mismatch|"
                r"candidate source is outside historical work/profile scope)",
            ):
                CTL._validated_release_work_reservations(home)

    def test_formal_release_journal_rejects_resealed_request_identity_transplants(self):
        mutations = {
            "actor": "claude-fable",
            "provider": "anthropic",
            "model": "claude-opus-5",
            "session_id": "forged-session",
            "work_id": "LMFORMAL-0012",
            "claim_id": "forged-claim",
            "execution_id": "forged-execution",
            "packet": "LM-MINIMAL-ADAPTIVE-LOOP",
        }
        for field, replacement in mutations.items():
            with self.subTest(field=field), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                path, operation, _registry, _work, claim, event, response = (
                    self._write_release_reservation_operation(home)
                )
                request = event["payload"]["formal_submission"]["request"]
                request["identity"][field] = replacement
                self._reseal_formal_release_operation(
                    operation, event, claim, response
                )
                path.write_text(CTL.stable_json(operation), encoding="utf-8")
                with self.assertRaisesRegex(
                    CTL.ProgramError, "copied formal request identity mismatch"
                ):
                    CTL._validated_release_work_reservations(home)

    def test_formal_release_journal_rejects_resealed_authority_transplants(self):
        for field in ("commit", "context_sha256"):
            with self.subTest(field=field), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                path, operation, _registry, _work, claim, event, response = (
                    self._write_release_reservation_operation(home)
                )
                authority = event["payload"]["formal_submission"]["request"][
                    "authority"
                ]
                authority[field] = (
                    CTL.run_git("rev-parse", f"{authority['commit']}^")
                    if field == "commit"
                    else "0" * 64
                )
                self._reseal_formal_release_operation(
                    operation, event, claim, response
                )
                path.write_text(CTL.stable_json(operation), encoding="utf-8")
                with self.assertRaisesRegex(
                    CTL.ProgramError,
                    r"(submission payload authority differs|"
                    r"copied formal request authority mismatch)",
                ):
                    CTL._validated_release_work_reservations(home)

    def test_formal_release_journal_rejects_missing_exact_git_introduction(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            _path, _operation, _registry, _work, _claim, event, _response = (
                self._write_release_reservation_operation(home)
            )
            self._synthetic_journal_event_intros[event["id"]] = []
            with self.assertRaisesRegex(
                CTL.ProgramError,
                "sealed request authority is not ancestral to submission introduction",
            ):
                CTL._validated_release_work_reservations(home)

    def test_exact_event_introduction_search_binds_all_ref_bytes(self):
        events, errors = CTL.load_records(CTL.EVENTS_DIR)
        self.assertEqual(errors, [])
        event = next(
            row
            for row in events.values()
            if row.get("payload", {}).get("work_id") == "LMFORMAL-0011"
            and isinstance(row.get("payload", {}).get("formal_submission"), dict)
        )
        path = event["_path"]
        introductions = CTL.exact_event_introduction_commits(event, path)
        self.assertTrue(introductions)
        self.assertTrue(all(CTL.commit_exists(row) for row in introductions))

        forged = copy.deepcopy(event)
        forged["payload"]["summary"] = "fully resealed bytes never introduced"
        forged["content_sha256"] = CTL.event_content_sha256(forged)
        self.assertEqual(
            CTL.exact_event_introduction_commits(forged, path), []
        )

    def test_release_reservation_binds_event_hash_path_and_runtime_identity(self):
        mutations = {
            "unsafe event path": "unsafe",
            "stale event hash": "event_hash",
            "session mismatch": "session",
            "execution mismatch": "execution",
            "context mismatch": "context",
            "actor mismatch": "actor",
            "ended-at mismatch": "ended_at",
            "read-only source session": "read_mode",
            "source session scope mismatch": "write_scope",
        }
        for label, mutation in mutations.items():
            with self.subTest(label=label), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                path, operation, _registry, _work, claim, event, response = (
                    self._write_release_reservation_operation(home)
                )
                if mutation == "unsafe":
                    bad = "program/events/../events/forged.json"
                    operation["response"]["event_path"] = bad
                    operation["recovery"]["response"]["event_path"] = bad
                    expected = "event path is unsafe"
                elif mutation == "event_hash":
                    event["payload"]["summary"] = "changed without resealing"
                    self._reseal_recovery_value(
                        operation,
                        "repository",
                        response["event_path"],
                        event,
                    )
                    expected = "event identity drifted"
                elif mutation == "session":
                    claim["session_id"] = "session-two"
                    self._reseal_recovery_value(
                        operation,
                        "coordination",
                        f"work_claims/{claim['id']}.json",
                        claim,
                    )
                    expected = "bindings disagree"
                elif mutation == "execution":
                    claim["execution_id"] = "execution-two"
                    self._reseal_recovery_value(
                        operation,
                        "coordination",
                        f"work_claims/{claim['id']}.json",
                        claim,
                    )
                    expected = "bindings disagree"
                elif mutation == "context":
                    claim["context_sha256"] = "5" * 64
                    self._reseal_recovery_value(
                        operation,
                        "coordination",
                        f"work_claims/{claim['id']}.json",
                        claim,
                    )
                    expected = "bindings disagree"
                elif mutation == "actor":
                    event["actor"] = "other-worker"
                    event["content_sha256"] = CTL.event_content_sha256(event)
                    self._reseal_recovery_value(
                        operation,
                        "repository",
                        response["event_path"],
                        event,
                    )
                    expected = "bindings disagree"
                elif mutation in {"read_mode", "write_scope"}:
                    session_path = home / "sessions/session-one.json"
                    session = CTL.read_json(session_path)
                    if mutation == "read_mode":
                        session["mode"] = "read"
                    else:
                        session["write_scope"] = []
                    session_path.write_text(
                        CTL.stable_json(session), encoding="utf-8"
                    )
                    expected = "bindings disagree"
                else:
                    operation["response"]["ended_at"] = "2026-08-12T00:02:00Z"
                    operation["recovery"]["response"]["ended_at"] = (
                        "2026-08-12T00:02:00Z"
                    )
                    expected = "bindings disagree"
                path.write_text(CTL.stable_json(operation), encoding="utf-8")
                with self.assertRaisesRegex(CTL.ProgramError, expected):
                    CTL.submitted_work_reservations(home)

    def test_release_reservation_running_failed_complete_lifecycle(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            path, operation, _registry, work, _claim, _event, response = (
                self._write_release_reservation_operation(home, state="running")
            )
            self.assertEqual(
                [row["work_id"] for row in CTL.submitted_work_reservations(home)],
                [work["id"]],
            )
            CTL.finish_idempotent_operation(path, state="failed", error="rolled back")
            self.assertEqual(CTL.submitted_work_reservations(home), [])

            path.unlink()
            path, operation, _registry, work, _claim, _event, response = (
                self._write_release_reservation_operation(home, state="running")
            )
            CTL.finish_idempotent_operation(
                path, state="complete", response=response
            )
            self.assertEqual(
                [row["work_id"] for row in CTL.submitted_work_reservations(home)],
                [work["id"]],
            )

    def test_release_reservation_preserves_terminal_legacy_claim_binding(self):
        """Old closed releases may predate resource/scope fields, not identity."""

        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            path, operation, _registry, work, claim, _event, _response = (
                self._write_release_reservation_operation(home)
            )
            claim_path = f"work_claims/{claim['id']}.json"
            row = next(
                item for item in operation["recovery"]["writes"]
                if item["root"] == "coordination" and item["path"] == claim_path
            )
            pre_claim = json.loads(row["preimage"])
            post_claim = json.loads(row["postimage"])
            for value in (pre_claim, post_claim):
                value.pop("resource_class", None)
                value.pop("worker_write_scope", None)
            row["preimage"] = CTL.stable_json(pre_claim)
            row["preimage_sha256"] = hashlib.sha256(
                row["preimage"].encode("utf-8")
            ).hexdigest()
            row["postimage"] = CTL.stable_json(post_claim)
            row["postimage_sha256"] = hashlib.sha256(
                row["postimage"].encode("utf-8")
            ).hexdigest()
            path.write_text(CTL.stable_json(operation), encoding="utf-8")
            legacy_sha = hashlib.sha256(path.read_bytes()).hexdigest()
            with mock.patch.dict(
                CTL.LEGACY_RELEASE_PRECLAIM_BINDINGS,
                {path.name: legacy_sha},
            ):
                reservations = CTL.submitted_work_reservations(home)
                self.assertEqual(
                    [(item["work_id"], item["question_key"]) for item in reservations],
                    [(work["id"], work["question_key"])],
                )

    def test_release_reservation_requires_source_session_and_context_authority(self):
        for mutation in ("missing-session", "wrong-role", "missing-context"):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                _path, _operation, _registry, _work, claim, *_ = (
                    self._write_release_reservation_operation(home)
                )
                session_path = home / "sessions" / "session-one.json"
                context_path = home / "contexts" / f"{claim['context_sha256']}.json"
                if mutation == "missing-session":
                    session_path.unlink()
                    expected = "release source authority is unavailable"
                elif mutation == "wrong-role":
                    session = CTL.read_json(session_path)
                    session["role"] = "builder"
                    session_path.write_text(CTL.stable_json(session), encoding="utf-8")
                    expected = "release journal bindings disagree"
                else:
                    context_path.unlink()
                    expected = "release source authority is unavailable"
                with self.assertRaisesRegex(CTL.ProgramError, expected):
                    CTL.submitted_work_reservations(home)

    def test_release_reservation_survives_late_expiry_observation(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            self._write_release_reservation_operation(home)
            session_path = home / "sessions" / "session-one.json"
            session = CTL.read_json(session_path)
            session["status"] = "expired"
            session["ended_at"] = "2026-08-12T09:00:00Z"
            session_path.write_text(CTL.stable_json(session), encoding="utf-8")
            self.assertEqual(
                [row["work_id"] for row in CTL.submitted_work_reservations(home)],
                ["LMFORMAL-0011"],
            )

    def test_release_reservation_rejects_impossible_session_terminal_times(self):
        mutations = (
            ("expired", "2026-08-12T07:59:59Z", "expired session observation precedes expiry"),
            ("complete", "2026-08-12T08:00:01Z", "terminal session exceeds its lease"),
        )
        for status, ended_at, expected in mutations:
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                self._write_release_reservation_operation(home)
                session_path = home / "sessions" / "session-one.json"
                session = CTL.read_json(session_path)
                session["status"] = status
                session["ended_at"] = ended_at
                session_path.write_text(CTL.stable_json(session), encoding="utf-8")
                with self.assertRaisesRegex(CTL.ProgramError, expected):
                    CTL.submitted_work_reservations(home)

    def test_exact_legacy_unjournaled_release_is_bound_by_whole_file_sha(self):
        legacy = (
            '{\n  "key": "pilot-20260809-command-center-v1:release",\n'
            '  "request_sha256": "4e8edfd48805f6bc125a1d9da92e8b0254662a609b43cc38de1b697c1a7a06e9",\n'
            '  "response": {\n    "claim_id": "20260809T060059Z-LMWORK-0001-c4c159fa",\n'
            '    "ended_at": "2026-08-09T06:03:48.526532Z",\n'
            '    "status": "complete",\n    "work_id": "LMWORK-0001"\n  },\n'
            '  "schema_version": 1,\n'
            '  "session_id": "20260809T050216Z-codex-sol-10c7365c",\n'
            '  "state": "complete",\n  "tool": "lm-release"\n}\n'
        )
        name = "3429ad0789b6834cdaa395a2b4d008e891e5b004a91dab18b8966679b32dafac.json"
        self.assertEqual(len(legacy.encode("utf-8")), 449)
        self.assertEqual(
            hashlib.sha256(legacy.encode("utf-8")).hexdigest(),
            "bca7c2285742134830ef56edd4529784bb6979a064d318eff1f81da4b377eef1",
        )
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            operations = home / "operations"
            operations.mkdir()
            path = operations / name
            path.write_text(legacy, encoding="utf-8")
            self.assertEqual(CTL.submitted_work_reservations(home), [])
            path.write_text(legacy + " ", encoding="utf-8")
            with self.assertRaisesRegex(CTL.ProgramError, "lacks recovery authority"):
                CTL.submitted_work_reservations(home)

    def test_append_only_disposition_reopens_only_its_exact_reservation(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            _path, _operation, source_registry, work, _claim, _event, _response = (
                self._write_release_reservation_operation(home)
            )
            source = CTL._validated_release_work_reservations(home)[0]
            authority_bytes, _session_path = (
                self._write_reservation_disposition_operation(
                    home, source_registry, work, source
                )
            )
            with mock.patch.object(
                CTL,
                "committed_file_bytes",
                side_effect=self._disposition_committed_bytes(authority_bytes),
            ):
                self.assertEqual(CTL.submitted_work_reservations(home), [])

    def test_unmapped_disposition_uses_null_binding_and_disposes_only_its_source(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            _path, _operation, registry, work, *_ = (
                self._write_release_reservation_operation(home)
            )
            source = CTL._validated_release_work_reservations(home)[0]
            authority_bytes, _session_path = (
                self._write_reservation_disposition_operation(
                    home, registry, work, source, unmapped=True
                )
            )
            with mock.patch.object(
                CTL,
                "committed_file_bytes",
                side_effect=self._disposition_committed_bytes(authority_bytes),
            ):
                self.assertEqual(CTL.submitted_work_reservations(home), [])

    def test_reservation_disposition_survives_late_expiry_observation(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            _path, _operation, registry, work, *_ = (
                self._write_release_reservation_operation(home)
            )
            source = CTL._validated_release_work_reservations(home)[0]
            authority_bytes, session_path = self._write_reservation_disposition_operation(
                home, registry, work, source
            )
            session = CTL.read_json(session_path)
            session["status"] = "expired"
            session["ended_at"] = "2026-08-12T03:00:00Z"
            session_path.write_text(CTL.stable_json(session), encoding="utf-8")
            with mock.patch.object(
                CTL,
                "committed_file_bytes",
                side_effect=self._disposition_committed_bytes(authority_bytes),
            ):
                self.assertEqual(CTL.submitted_work_reservations(home), [])

    def test_reservation_disposition_rejects_impossible_session_terminal_times(self):
        mutations = (
            (
                "expired",
                "2026-08-12T01:59:59Z",
                "expired session observation precedes expiry",
            ),
            (
                "complete",
                "2026-08-12T02:00:01Z",
                "terminal session exceeds its lease",
            ),
        )
        for status, ended_at, expected in mutations:
            with self.subTest(status=status), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                _path, _operation, registry, work, *_ = (
                    self._write_release_reservation_operation(home)
                )
                source = CTL._validated_release_work_reservations(home)[0]
                authority_bytes, session_path = (
                    self._write_reservation_disposition_operation(
                        home, registry, work, source
                    )
                )
                session = CTL.read_json(session_path)
                session["status"] = status
                session["ended_at"] = ended_at
                session_path.write_text(CTL.stable_json(session), encoding="utf-8")
                with mock.patch.object(
                    CTL,
                    "committed_file_bytes",
                    side_effect=self._disposition_committed_bytes(authority_bytes),
                ), self.assertRaisesRegex(CTL.ProgramError, expected):
                    CTL.submitted_work_reservations(home)

    def test_reservation_disposition_rejects_missing_or_wrong_role_session(self):
        for mutation in ("missing", "wrong-role"):
            with self.subTest(mutation=mutation), tempfile.TemporaryDirectory() as tmp_text:
                home = Path(tmp_text)
                _path, _operation, registry, work, *_ = (
                    self._write_release_reservation_operation(home)
                )
                source = CTL._validated_release_work_reservations(home)[0]
                authority_bytes, session_path = (
                    self._write_reservation_disposition_operation(
                        home,
                        registry,
                        work,
                        source,
                        session_role=("builder" if mutation == "wrong-role" else "adjudicator"),
                    )
                )
                if mutation == "missing":
                    session_path.unlink()
                    expected = "disposition session is unavailable"
                else:
                    expected = "disposition work/role authority drifted"
                with mock.patch.object(
                    CTL,
                    "committed_file_bytes",
                    side_effect=self._disposition_committed_bytes(authority_bytes),
                ), self.assertRaisesRegex(CTL.ProgramError, expected):
                    CTL.submitted_work_reservations(home)

    def test_reservation_disposition_rejects_cross_packet_mapping(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            _path, _operation, registry, work, *_ = (
                self._write_release_reservation_operation(home)
            )
            source = CTL._validated_release_work_reservations(home)[0]
            authority_bytes, _session_path = (
                self._write_reservation_disposition_operation(
                    home,
                    registry,
                    work,
                    source,
                    mapped_packet_id="OTHER-PACKET",
                )
            )
            with mock.patch.object(
                CTL,
                "committed_file_bytes",
                side_effect=self._disposition_committed_bytes(authority_bytes),
            ), self.assertRaisesRegex(
                CTL.ProgramError, "disposition work/role authority drifted"
            ):
                CTL.submitted_work_reservations(home)

    def test_reservation_disposition_rejects_orphaned_source_operation(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            source_path, _operation, registry, work, *_ = (
                self._write_release_reservation_operation(home)
            )
            source = CTL._validated_release_work_reservations(home)[0]
            authority_bytes, _session_path = (
                self._write_reservation_disposition_operation(
                    home, registry, work, source
                )
            )
            source_path.unlink()
            with mock.patch.object(
                CTL,
                "committed_file_bytes",
                side_effect=self._disposition_committed_bytes(authority_bytes),
            ), self.assertRaisesRegex(
                CTL.ProgramError, "disposition bindings disagree"
            ):
                CTL.submitted_work_reservations(home)

    def test_reservation_disposition_cannot_clear_running_source_operation(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            _path, _operation, registry, work, *_ = (
                self._write_release_reservation_operation(home, state="running")
            )
            source = CTL._validated_release_work_reservations(home)[0]
            self.assertEqual(source["source_operation_state"], "running")
            authority_bytes, _session_path = (
                self._write_reservation_disposition_operation(
                    home, registry, work, source
                )
            )
            with mock.patch.object(
                CTL,
                "committed_file_bytes",
                side_effect=self._disposition_committed_bytes(authority_bytes),
            ), self.assertRaisesRegex(
                CTL.ProgramError, "disposition bindings disagree"
            ):
                CTL.submitted_work_reservations(home)

    def test_unjournaled_release_without_allowlisted_identity_is_rejected(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            path = CTL.operation_record_path(
                home, "session-one", "lm-release", "release-one"
            )
            path.parent.mkdir(parents=True)
            path.write_text(
                CTL.stable_json({
                    "schema_version": 1,
                    "session_id": "session-one",
                    "tool": "lm-release",
                    "key": "release-one",
                    "request_sha256": "a" * 64,
                    "state": "complete",
                }),
                encoding="utf-8",
            )
            with self.assertRaisesRegex(CTL.ProgramError, "lacks recovery authority"):
                CTL.submitted_work_reservations(home)

    def test_canonical_mcp_successor_chain_keeps_failed_deployment_inactive(self):
        context = self._living_mind_command_context_fixture()
        registry = context["living_mind_work_registry"]
        work = CTL.living_mind_work_index(registry)
        self.assertEqual(work["LMWORK-0033"]["queue_state"], "paused")
        self.assertEqual(work["LMWORK-0038"]["queue_state"], "ready")
        self.assertEqual(work["LMWORK-0039"]["queue_state"], "paused")
        self.assertIn("LMWORK-0038", work["LMWORK-0039"]["depends_on"])
        self.assertEqual(work["LMWORK-0040"]["queue_state"], "paused")
        self.assertIn("LMWORK-0039", work["LMWORK-0040"]["depends_on"])

        # Exercise this chain without allowing unrelated canonical submissions
        # to consume its scheduler capacity.  The registry is living authority:
        # occupancy elsewhere may advance while these four records and their
        # dependency relationship remain exactly correct.
        isolated_ids = {
            "LMWORK-0033",
            "LMWORK-0038",
            "LMWORK-0039",
            "LMWORK-0040",
        }
        pending = list(isolated_ids)
        while pending:
            work_id = pending.pop()
            for dependency in work[work_id].get("depends_on", []):
                if dependency not in isolated_ids:
                    isolated_ids.add(dependency)
                    pending.append(dependency)
        isolated_registry = copy.deepcopy(registry)
        isolated_registry["work_items"] = [
            row
            for row in isolated_registry["work_items"]
            if row["id"] in isolated_ids
        ]
        for row in isolated_registry["work_items"]:
            row["conflicts_with"] = [
                work_id
                for work_id in row.get("conflicts_with", [])
                if work_id in isolated_ids
            ]
        capacity = len(isolated_registry["work_items"])
        isolated_registry["max_active_claims"] = capacity
        isolated_registry["concurrency_limits"] = {
            row["concurrency_group"]: capacity
            for row in isolated_registry["work_items"]
        }
        isolated_registry["resource_limits"] = {
            row.get("resource_class", row["concurrency_group"]): capacity
            for row in isolated_registry["work_items"]
        }
        isolated_registry["scheduler_policy"] = {
            "manual_only_work_ids": [
                work_id
                for work_id in registry.get("scheduler_policy", {}).get(
                    "manual_only_work_ids", []
                )
                if work_id in isolated_ids
            ]
        }

        plan = CTL.build_scheduler_plan(isolated_registry)
        launch_ids = {row["work_id"] for row in plan["launch_candidates"]}
        self.assertIn("LMWORK-0038", launch_ids)
        self.assertNotIn("LMWORK-0033", launch_ids)
        self.assertNotIn("LMWORK-0039", launch_ids)
        self.assertNotIn("LMWORK-0040", launch_ids)

    def test_handoff_accepts_only_exact_completed_broker_release_postimage(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            root = Path(tmp_text) / "repo"
            home = Path(tmp_text) / "coord"
            registry_path = root / "program/living_mind/work_registry.json"
            event_path = root / "program/events/release.json"
            registry_path.parent.mkdir(parents=True)
            event_path.parent.mkdir(parents=True)
            registry_path.write_text('{"state":"submitted"}\n', encoding="utf-8")
            event = {
                "schema_version": 1,
                "id": "release",
                "kind": "decision",
                "packet": "LM-CORE-RIG",
                "actor": "worker",
                "at": "2026-08-10T00:00:00Z",
                "commit": "1" * 40,
                "branch": "codex/test",
                "payload": {"session": "session-one"},
            }
            event["content_sha256"] = CTL.event_content_sha256(event)
            event_path.write_text(CTL.stable_json(event), encoding="utf-8")
            operation = {
                "schema_version": 1,
                "session_id": "session-one",
                "tool": "lm-release",
                "state": "complete",
                "response": {"event_path": "program/events/release.json"},
                "recovery": {
                    "mode": "publish_group",
                    "writes": [
                        {
                            "root": "repository",
                            "path": "program/living_mind/work_registry.json",
                            "postimage_sha256": hashlib.sha256(
                                registry_path.read_bytes()
                            ).hexdigest(),
                        },
                        {
                            "root": "repository",
                            "path": "program/events/release.json",
                            "postimage_sha256": hashlib.sha256(
                                event_path.read_bytes()
                            ).hexdigest(),
                        },
                    ],
                },
            }
            operations = home / "operations"
            operations.mkdir(parents=True)
            (operations / ("a" * 64 + ".json")).write_text(
                CTL.stable_json(operation), encoding="utf-8"
            )
            session = {"id": "session-one", "packet": "LM-CORE-RIG"}
            with mock.patch.object(CTL, "ROOT", root), mock.patch.object(
                CTL, "LM_WORK_REGISTRY_PATH", registry_path
            ):
                self.assertTrue(
                    CTL.session_owns_broker_release_path(
                        session,
                        "program/living_mind/work_registry.json",
                        home=home,
                    )
                )
                registry_path.write_text('{"state":"tampered"}\n', encoding="utf-8")
                self.assertFalse(
                    CTL.session_owns_broker_release_path(
                        session,
                        "program/living_mind/work_registry.json",
                        home=home,
                    )
                )
                self.assertFalse(
                    CTL.session_owns_broker_release_path(
                        session, "foundationctl", home=home
                    )
                )

    def test_release_brokers_journal_paths_for_source_only_worker_session(self):
        context = self._living_mind_command_context_fixture()
        work = CTL.living_mind_work_index(context["living_mind_work_registry"])[
            "LMWORK-0012"
        ]
        work["queue_state"] = "ready"
        head = CTL.run_git("rev-parse", "HEAD")
        tree = CTL.run_git("rev-parse", "HEAD^{tree}")
        claim = {
            "schema_version": 1,
            "id": "claim-one",
            "work_id": work["id"],
            "question_key": work["question_key"],
            "session_id": "session-one",
            "actor": "worker",
            "provider": "openai",
            "model": "test-model",
            "packet": work["packet_id"],
            "concurrency_group": work["concurrency_group"],
            "resource_class": work["resource_class"],
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
            "authority_commit": head,
            "authority_tree": tree,
            "registry_sha256": "b" * 64,
            "context_sha256": "a" * 64,
            "idempotency_key": "claim-key",
            "execution_id": "execution-one",
            "started_at": "2026-08-10T00:00:00Z",
            "expires_at": "2026-08-10T08:00:00Z",
            "status": "active",
        }
        session = {
            "id": "session-one",
            "actor": "worker",
            "provider": "openai",
            "model": "test-model",
            "role": "author",
            "write_scope": CTL.living_mind_worker_write_scope(work),
        }
        self.assertFalse(
            any(
                CTL.session_covers(session, path)
                for path in CTL.LM_BROKER_RELEASE_PATHS
            )
        )
        captured = {}

        def fake_event(packet, actor, kind, payload):
            event = {
                "schema_version": 1,
                "id": "release-event",
                "kind": kind,
                "packet": packet,
                "actor": actor,
                "at": "2026-08-10T00:00:00Z",
                "commit": head,
                "branch": "codex/test",
                "payload": payload,
            }
            event["content_sha256"] = CTL.event_content_sha256(event)
            return ROOT / "program/events/release-event.json", event

        def capture_write_group(writes):
            captured["writes"] = list(writes)

        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            claim_path = home / "work_claims" / "claim-one.json"
            with (
                mock.patch.object(CTL, "coord_home", return_value=home),
                mock.patch.object(
                    CTL,
                    "authorize_work_claim",
                    return_value=(claim_path, claim, work, session),
                ),
                mock.patch.object(
                    CTL,
                    "living_mind_work_registry_validation_errors",
                    return_value=[],
                ),
                mock.patch.object(CTL, "build_durable_event", side_effect=fake_event),
                mock.patch.object(
                    CTL,
                    "living_mind_work_adjudication_binding_errors",
                    return_value=[],
                ),
                mock.patch.object(
                    CTL, "atomic_write_group", side_effect=capture_write_group
                ),
            ):
                response = CTL.release_living_mind_work(
                    context,
                    claim["id"],
                    session["id"],
                    "execution-one",
                    "complete",
                    "source work complete",
                    "release-one",
                )
        self.assertEqual(response["queue_state"], "submitted")
        repository_paths = {
            str(path.relative_to(ROOT))
            for path, _content in captured["writes"]
            if path.is_relative_to(ROOT)
        }
        self.assertEqual(
            repository_paths,
            {
                "program/living_mind/work_registry.json",
                "program/events/release-event.json",
            },
        )

    def test_authority_stale_claim_can_be_abandoned_without_repository_mutation(self):
        context = self._living_mind_command_context_fixture()
        work = CTL.living_mind_work_index(context["living_mind_work_registry"])[
            "LMWORK-0010"
        ]
        # The abandonment seam is defined only for ready work.  Construct that
        # pre-claim state locally instead of inheriting the canonical row's
        # current lifecycle position.
        work["queue_state"] = "ready"
        session_id = "session-one"
        execution_id = "execution-one"
        idempotency_key = "claim-one"
        started_at = "2026-08-11T00:00:00Z"
        claim_id = (
            f"20260811T000000Z-{work['id']}-"
            + hashlib.sha256(
                (session_id + execution_id + idempotency_key).encode()
            ).hexdigest()[:8]
        )
        session = {
            "id": session_id,
            "actor": "integrator",
            "provider": "openai",
            "model": "test-model",
            "role": "integrator",
        }
        claim = {
            "schema_version": 1,
            "id": claim_id,
            "work_id": work["id"],
            "question_key": work["question_key"],
            "session_id": session_id,
            "actor": session["actor"],
            "provider": session["provider"],
            "model": session["model"],
            "packet": work["packet_id"],
            "concurrency_group": work["concurrency_group"],
            "resource_class": work["resource_class"],
            "worker_write_scope": CTL.living_mind_worker_write_scope(work),
            "authority_commit": "1" * 40,
            "authority_tree": "2" * 40,
            "registry_sha256": "3" * 64,
            "context_sha256": "4" * 64,
            "idempotency_key": idempotency_key,
            "execution_id": execution_id,
            "started_at": started_at,
            "expires_at": "2099-08-11T00:00:00Z",
            "status": "active",
        }
        current_commit = "5" * 40
        current_tree = "6" * 40
        current_registry = "7" * 64
        summary = "authority moved before any registered mutation"
        with tempfile.TemporaryDirectory() as tmp_text:
            home = Path(tmp_text)
            claims = home / "work_claims"
            claims.mkdir()
            claim_path = claims / f"{claim_id}.json"
            claim_path.write_text(CTL.stable_json(claim), encoding="utf-8")

            def fake_git(*parts, **_kwargs):
                if parts == ("rev-parse", "HEAD"):
                    return current_commit
                if parts == ("rev-parse", "HEAD^{tree}"):
                    return current_tree
                raise AssertionError(parts)

            with (
                mock.patch.object(CTL, "coord_home", return_value=home),
                mock.patch.object(
                    CTL,
                    "authorize_session",
                    return_value=(home / "session.json", session),
                ),
                mock.patch.object(CTL, "running_claim_operations", return_value=[]),
                mock.patch.object(CTL, "run_git", side_effect=fake_git),
                mock.patch.object(CTL, "sha256_file", return_value=current_registry),
            ):
                response = CTL.abandon_stale_living_mind_claim(
                    context, claim_id, session_id, execution_id, summary
                )
                repeated = CTL.abandon_stale_living_mind_claim(
                    context, claim_id, session_id, execution_id, summary
                )
            closed = CTL.read_json(claim_path)
        self.assertEqual(response, repeated)
        self.assertFalse(response["repository_mutated"])
        self.assertEqual(response["queue_state"], "ready")
        self.assertEqual(
            response["stale_fields"],
            ["authority_commit", "authority_tree", "registry_sha256"],
        )
        self.assertEqual(closed["status"], "blocked")
        self.assertEqual(
            closed["abandonment"]["authority"],
            "coordination_bus_only_no_repository_event",
        )

    def test_batch_registration_is_bounded_atomic_and_emits_per_record_receipts(self):
        registry = CTL.read_json(CTL.LM_WORK_REGISTRY_PATH)
        registrar = CTL.living_mind_work_index(registry)["LMWORK-0010"]
        template = copy.deepcopy(
            CTL.living_mind_work_index(registry)["LMWORK-0012"]
        )
        # Newly registered fixture records must be nonterminal regardless of
        # the lifecycle state reached by the canonical template at current HEAD.
        template["queue_state"] = "ready"
        records = []
        for suffix in (91, 92):
            record = copy.deepcopy(template)
            record["id"] = f"LMWORK-{suffix:04d}"
            record["question_key"] = f"CONTROL:BATCH:{suffix}"
            record["title"] = f"batch fixture {suffix}"
            records.append(record)
        context = {
            "living_mind_work_registry": registry,
            "architecture": {},
            "claims": {},
            "packets": {"LM-CORE-RIG": {}},
            "living_mind_evidence": {},
            "proof_decls": {},
            "events": {},
        }
        claim = {"context_sha256": "a" * 64}
        session = {"actor": "integrator", "role": "integrator"}
        captured = {}
        event_number = iter((1, 2))

        def fake_event(packet, actor, kind, payload):
            number = next(event_number)
            event = {
                "schema_version": 1,
                "id": f"batch-event-{number}",
                "kind": kind,
                "packet": packet,
                "actor": actor,
                "at": f"2026-08-10T00:00:0{number}Z",
                "commit": "1" * 40,
                "branch": "codex/test",
                "payload": payload,
            }
            event["content_sha256"] = CTL.event_content_sha256(event)
            return ROOT / f"program/events/batch-event-{number}.json", event

        def validate_registry(prospective, *_args):
            captured["prospective"] = prospective
            return []

        def capture_write_group(writes):
            captured["writes"] = list(writes)

        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text)
        ), mock.patch.object(
            CTL,
            "authorize_work_claim",
            return_value=(Path(tmp_text) / "claim.json", claim, registrar, session),
        ), mock.patch.object(
            CTL, "authorize_session", return_value=(Path("session.json"), session)
        ), mock.patch.object(
            CTL,
            "living_mind_work_registry_validation_errors",
            side_effect=validate_registry,
        ) as registry_validation, mock.patch.object(
            CTL, "build_durable_event", side_effect=fake_event
        ), mock.patch.object(
            CTL, "schema_errors", return_value=[]
        ), mock.patch.object(
            CTL, "living_mind_work_adjudication_binding_errors", return_value=[]
        ), mock.patch.object(
            CTL,
            "run_git",
            side_effect=lambda *parts, **_kwargs: "1" * 40,
        ), mock.patch.object(
            CTL, "atomic_write_group", side_effect=capture_write_group
        ):
            response = CTL.register_living_mind_work_batch(
                context,
                "claim-one",
                "session-one",
                "execution-one",
                "a" * 64,
                records,
                "batch-one",
            )
        self.assertEqual(registry_validation.call_count, 1)
        self.assertEqual(response["registered_count"], 2)
        self.assertTrue(response["restart_required"])
        self.assertEqual(response["parent_claim_status"], "complete")
        self.assertEqual(
            [row["work_id"] for row in response["records"]],
            ["LMWORK-0091", "LMWORK-0092"],
        )
        for receipt, record in zip(response["records"], records):
            self.assertEqual(
                receipt["work_record_sha256"],
                hashlib.sha256(CTL.stable_json(record).encode("utf-8")).hexdigest(),
            )
        prospective_ids = {
            row["id"] for row in captured["prospective"]["work_items"]
        }
        self.assertTrue({"LMWORK-0091", "LMWORK-0092"} <= prospective_ids)
        self.assertEqual(len(captured["writes"]), 4)

        with self.assertRaisesRegex(CTL.ProgramError, "exceeds 16 records"):
            CTL.register_living_mind_work_batch(
                context,
                "claim",
                "session",
                "execution",
                "a" * 64,
                [copy.deepcopy(records[0]) for _ in range(17)],
                "too-many",
            )

        with tempfile.TemporaryDirectory() as tmp_text, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp_text)
        ), mock.patch.object(
            CTL,
            "authorize_work_claim",
            return_value=(Path(tmp_text) / "claim.json", claim, registrar, session),
        ), mock.patch.object(
            CTL, "authorize_session", return_value=(Path("session.json"), session)
        ), mock.patch.object(
            CTL,
            "living_mind_work_registry_validation_errors",
            return_value=["synthetic prospective failure"],
        ), mock.patch.object(CTL, "atomic_write_group") as write_group:
            with self.assertRaisesRegex(CTL.ProgramError, "prospective failure"):
                CTL.register_living_mind_work_batch(
                    context,
                    "claim-two",
                    "session-two",
                    "execution-two",
                    "a" * 64,
                    records,
                    "batch-invalid",
                )
        write_group.assert_not_called()

    def test_living_mind_work_registry_rejects_duplicate_or_unbound_questions(self):
        mutations = {
            "duplicate question": (
                lambda value: value["work_items"][1].update(
                    question_key=value["work_items"][0]["question_key"]
                ),
                "question_key values must be globally unique",
            ),
            "unknown evidence": (
                lambda value: value["work_items"][1]["focus"]["evidence_ids"].append(
                    "LMEV-9999"
                ),
                "unknown evidence",
            ),
            "unknown formal declaration": (
                lambda value: value["work_items"][1]["focus"]["formal_context"].append(
                    {
                        "declaration": "Foundation.Does.Not.Exist",
                        "relation": "explicit_unlinked_context",
                        "justification": "adversarial fixture",
                    }
                ),
                "unknown Lean declarations",
            ),
            "write scope escape": (
                lambda value: value["work_items"][0]["write_scope"].append("Foundation"),
                "escapes packet",
            ),
            "ready with incomplete dependency": (
                lambda value: (
                    value["work_items"][0].update(queue_state="submitted"),
                    value["work_items"][1].update(
                        queue_state="ready",
                        target_slots=["LMRUNG-RETENTION-1"],
                        primary_target_slot="LMRUNG-RETENTION-1",
                    ),
                ),
                "ready work has incomplete dependencies",
            ),
            "dependency cycle": (
                lambda value: value["work_items"][0]["depends_on"].append("LMEXP-0001"),
                "Living Mind work dependency dependency cycle",
            ),
            "shell disguised as read only": (
                lambda value: value["commands"].append(
                    {
                        "id": "ZZ-EVIL-WRITE",
                        "title": "not read only",
                        "profile": "foundationctl_check_strict",
                        "argv": ["/bin/sh", "-c", "touch experiments/lm_core/PWNED"],
                        "cwd": "FOUNDATION_ROOT",
                        "timeout_seconds": 10,
                        "mutation": "read_only",
                    }
                ),
                "argv/cwd must exactly match profile",
            ),
            "git administration scope": (
                lambda value: value["work_items"][0]["read_scope"].append(".git/config"),
                "cannot enter Git administration",
            ),
        }
        for label, (mutate, expected) in mutations.items():
            with self.subTest(label=label):
                errors = self._living_mind_work_errors(mutate)
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_registered_science_command_contract_rejects_escape_surfaces(self):
        def command_fixture():
            return {
                "id": "ZZ-SCIENCE-CANARY",
                "title": "confined science canary",
                "profile": "registered_science",
                "argv": ["/usr/local/bin/python", "/foundation/Foundation.lean"],
                "cwd": "FOUNDATION_ROOT",
                "timeout_seconds": 60,
                "mutation": "isolated_output_only",
                "execution": {
                    "enabled": True,
                    "class": "scientific_creditless",
                    "backend": "docker_desktop_v1",
                    "image_digest": "sha256:" + "a" * 64,
                    "argv": ["/usr/local/bin/python", "/foundation/Foundation.lean"],
                    "cwd": "/foundation",
                    "environment": dict(CTL.LM_EXECUTION_ENVIRONMENT),
                    "stdin": "empty",
                    "network": "none",
                    "timeout_seconds": 60,
                    "resources": {
                        "cpus": 1.0,
                        "memory_bytes": 134217728,
                        "pids": 32,
                    },
                    "input_paths": ["Foundation.lean"],
                    "output_contract": {
                        "required_paths": ["result.json"],
                        "allow_extra": False,
                        "max_files": 2,
                        "max_total_bytes": 4096,
                        "max_file_bytes": 4096,
                    },
                },
            }

        attacks = {
            "shell": (
                lambda row: row["execution"].update(
                    argv=["/bin/sh", "-c", "touch /foundation/PWNED"]
                ),
                "shell or env dispatch is forbidden",
            ),
            "host path": (
                lambda row: row["execution"].update(
                    argv=["/usr/local/bin/python", "/private/tmp/host-secret"]
                ),
                "undeclared absolute path",
            ),
            "output escape": (
                lambda row: row["execution"]["output_contract"].update(
                    required_paths=["../escape"]
                ),
                "unsafe required output path",
            ),
            "uncommitted input": (
                lambda row: row["execution"].update(
                    input_paths=["experiments/lm_core/does-not-exist.py"]
                ),
                "authority input is not a regular file",
            ),
            "authority drift": (
                lambda row: row.update(argv=["/usr/bin/false", "different"]),
                "authority argv and execution argv differ",
            ),
        }
        for label, (attack, expected) in attacks.items():
            def mutate(registry, attack=attack):
                row = command_fixture()
                attack(row)
                registry["commands"].append(row)

            with self.subTest(label=label):
                errors = self._living_mind_work_errors(mutate)
                self.assertTrue(any(expected in error for error in errors), errors)

    def test_registered_run_seals_request_without_executing(self):
        context = {
            "living_mind_work_registry": CTL.read_json(CTL.LM_WORK_REGISTRY_PATH)
        }
        work = copy.deepcopy(
            CTL.living_mind_work_index(context["living_mind_work_registry"])[
                "LMWORK-0001"
            ]
        )
        command = {
            "id": "LM-SCIENCE-CANARY",
            "profile": "registered_science",
            "mutation": "isolated_output_only",
            "execution": {
                "enabled": True,
                "class": "scientific_creditless",
                "backend": "docker_desktop_v1",
                "image_digest": "sha256:" + "b" * 64,
                "argv": ["/usr/local/bin/python", "/foundation/canary.py"],
                "cwd": "/foundation",
                "environment": dict(CTL.LM_EXECUTION_ENVIRONMENT),
                "stdin": "empty",
                "network": "none",
                "timeout_seconds": 60,
                "resources": {"cpus": 1.0, "memory_bytes": 134217728, "pids": 32},
                "input_paths": ["experiments/lm_core/canary.py"],
                "output_contract": {
                    "required_paths": ["result.json"],
                    "allow_extra": False,
                    "max_files": 1,
                    "max_total_bytes": 4096,
                    "max_file_bytes": 4096,
                },
            },
        }
        work["allowed_command_ids"] = [command["id"]]
        context["living_mind_work_registry"]["commands"].append(command)
        context["living_mind_work_registry"]["work_items"][0] = work
        claim = {
            "context_sha256": "c" * 64,
            "authority_commit": "1" * 40,
            "authority_tree": "2" * 40,
            "registry_sha256": "3" * 64,
        }
        session = {
            "actor": "worker",
            "provider": "test",
            "model": "test-model",
        }
        binding = {
            "path": "experiments/lm_core/canary.py",
            "git_blob_oid": "4" * 40,
            "sha256": "5" * 64,
            "bytes": 100,
            "handle": "6" * 64,
        }
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp)
        ), mock.patch.object(
            CTL, "authorize_work_claim", return_value=(Path("claim"), claim, work, session)
        ), mock.patch.object(
            CTL,
            "require_clean_main_science_authority",
            return_value=("1" * 40, "2" * 40),
        ) as main_gate, mock.patch.object(
            CTL, "authority_blob_binding", return_value=binding
        ), mock.patch.object(
            CTL, "atomic_write_group", wraps=CTL.atomic_write_group
        ) as write_group:
            first = CTL.run_living_mind_command(
                context,
                "claim-1",
                "session-1",
                "execution-1",
                "c" * 64,
                command["id"],
                "request-1",
            )
            second = CTL.run_living_mind_command(
                context,
                "claim-1",
                "session-1",
                "execution-1",
                "c" * 64,
                command["id"],
                "request-1",
            )
            self.assertEqual(first, second)
            self.assertFalse(first["credit"])
            request = CTL.read_json(
                Path(tmp) / "run_requests" / f"{first['request_id']}.json"
            )
            substance = {
                key: value
                for key, value in request.items()
                if key not in {"request_id", "request_sha256"}
            }
            self.assertEqual(
                request["request_sha256"],
                hashlib.sha256(CTL.canonical_compact_json_bytes(substance)).hexdigest(),
            )
            self.assertFalse(request["credit"])
            self.assertNotIn(str(ROOT), CTL.stable_json(request))
            from experiments.lm_core.command_center import trusted_executor

            trusted_executor.validate_request_shape(request)
            self.assertEqual(main_gate.call_count, 4)
            self.assertEqual(write_group.call_count, 1)

            main_gate.side_effect = [
                ("1" * 40, "2" * 40),
                ("7" * 40, "8" * 40),
            ]
            with self.assertRaisesRegex(
                CTL.ProgramError, "authority drifted before request publication"
            ):
                CTL.run_living_mind_command(
                    context,
                    "claim-1",
                    "session-1",
                    "execution-1",
                    "c" * 64,
                    command["id"],
                    "request-drift",
                )
            self.assertEqual(write_group.call_count, 1)

    def test_clean_main_science_authority_rejects_partial_views(self):
        with mock.patch.object(
            CTL,
            "working_tree_index_promise_paths",
            return_value={"program/living_mind/work_registry.json"},
        ), self.assertRaisesRegex(CTL.ProgramError, "index promises"):
            CTL.require_clean_main_science_authority()

        with mock.patch.object(
            CTL, "working_tree_index_promise_paths", return_value=set()
        ), mock.patch.object(
            CTL, "working_tree_changed_paths", return_value={"dirty.txt"}
        ), self.assertRaisesRegex(CTL.ProgramError, "clean Foundation worktree"):
            CTL.require_clean_main_science_authority()

        cases = {
            "feature_alias": (
                "refs/heads/codex/feature", "1" * 40, "1" * 40,
                "symbolic refs/heads/main",
            ),
            "detached": ("", "1" * 40, "1" * 40, "symbolic refs/heads/main"),
            "stale_main": (
                "refs/heads/main", "1" * 40, "2" * 40,
                "differs from the local main tip",
            ),
            "missing_main": (
                "refs/heads/main", "1" * 40, "",
                "differs from the local main tip",
            ),
        }
        for label, (symbolic, head, main_tip, expected) in cases.items():
            def fake_git(*parts, **_kwargs):
                values = {
                    ("symbolic-ref", "--quiet", "HEAD"): symbolic,
                    ("rev-parse", "HEAD"): head,
                    ("rev-parse", "--verify", "refs/heads/main"): main_tip,
                    ("rev-parse", "HEAD^{tree}"): "3" * 40,
                }
                return values[parts]

            with self.subTest(label=label), mock.patch.object(
                CTL, "working_tree_index_promise_paths", return_value=set()
            ), mock.patch.object(
                CTL, "working_tree_changed_paths", return_value=set()
            ), mock.patch.object(CTL, "run_git", side_effect=fake_git), self.assertRaisesRegex(
                CTL.ProgramError, expected
            ):
                CTL.require_clean_main_science_authority()

        def clean_git(*parts, **_kwargs):
            return {
                ("symbolic-ref", "--quiet", "HEAD"): "refs/heads/main",
                ("rev-parse", "HEAD"): "1" * 40,
                ("rev-parse", "--verify", "refs/heads/main"): "1" * 40,
                ("rev-parse", "HEAD^{tree}"): "2" * 40,
            }[parts]

        with mock.patch.object(
            CTL, "working_tree_index_promise_paths", return_value=set()
        ), mock.patch.object(
            CTL, "working_tree_changed_paths", return_value=set()
        ), mock.patch.object(CTL, "run_git", side_effect=clean_git):
            self.assertEqual(
                CTL.require_clean_main_science_authority(),
                ("1" * 40, "2" * 40),
            )

    def _work_adjudication_fixture(self):
        context = self._submitted_living_mind_work_context_fixture()
        submission = next(
            event for event in context["events"].values()
            if event.get("payload", {}).get("decision") == "submit_living_mind_work"
            and event.get("payload", {}).get("work_id") == "LMWORK-0001"
        )
        reviewed = "1" * 40
        review = {
            "schema_version": 1,
            "id": "review-work-1",
            "kind": "referee",
            "packet": "LM-CORE-RIG",
            "actor": "fresh-lm-core-software-referee",
            "at": "2026-08-09T20:00:00Z",
            "commit": reviewed,
            "branch": "codex/test",
            "content_sha256": "2" * 64,
            "_path": "program/events/review-work-1.json",
            "payload": {
                "session": "review-session",
                "role": "built_rig_referee",
                "review_kind": "software",
                "verdict": "PASS",
                "work_id": "LMWORK-0001",
                "question_key": "CONTROL:FOUNDATION_COMMAND_CENTER:MVP_V1",
                "submission_event_id": submission["id"],
                "submission_event_content_sha256": submission["content_sha256"],
                "submission_intro_commit": "0" * 40,
                "submission_authority_commit": submission["payload"].get(
                    "authority_commit"
                ),
                "submission_context_sha256": submission["payload"].get(
                    "context_sha256"
                ),
                "reviewed_commit": reviewed,
                "reviewed_tree": "3" * 40,
                "work_registry_sha256": "4" * 64,
                "work_record_sha256": CTL.living_mind_work_record_sha256(
                    CTL.living_mind_work_index(
                        context["living_mind_work_registry"]
                    )["LMWORK-0001"]
                ),
                "protocol_evidence_id": "not_applicable",
                "report": "README.md",
                "sha256": "a" * 64,
                "bytes": 100,
                "credit": False,
            },
        }
        context["events"][review["id"]] = review
        return context, submission, review













    def _work_review_case(self, review_kind, resource_class):
        context = self._submitted_living_mind_work_context_fixture()
        work = CTL.living_mind_work_index(
            context["living_mind_work_registry"]
        )["LMWORK-0001"]
        work["resource_class"] = resource_class
        submission = next(
            event for event in context["events"].values()
            if event.get("payload", {}).get("decision") == "submit_living_mind_work"
            and event.get("payload", {}).get("work_id") == work["id"]
        )
        return context, work, submission

    def _invoke_work_review_producer(
        self,
        review_kind,
        resource_class,
        *,
        session_role=None,
        actor=None,
        verdict="PASS",
        work_id="LMWORK-0001",
        submission_event="valid",
        packet="LM-CORE-RIG",
        latest_submission=None,
        fresh_registry=None,
        fresh_events=None,
        head_after_preflight=None,
        report_race=False,
        expect_event,
    ):
        context, work, submission = self._work_review_case(
            review_kind, resource_class
        )
        if packet not in context["packets"]:
            context["packets"][packet] = copy.deepcopy(
                context["packets"]["LM-CORE-RIG"]
            )
        if submission_event == "valid":
            submission_id = submission["id"]
        elif submission_event == "other":
            submission_id = next(
                event["id"] for event in context["events"].values()
                if event.get("payload", {}).get("decision")
                == "submit_living_mind_work"
                and event.get("payload", {}).get("work_id") != work["id"]
            )
        else:
            submission_id = submission_event
        expected_role = CTL.living_mind_work_review_role(
            review_kind, resource_class
        )
        session_role = session_role or expected_role or "built_rig_referee"
        actor = actor or f"fresh-{review_kind}-reviewer"
        reviewed_commit = CTL.run_git("rev-parse", "HEAD")
        args = SimpleNamespace(
            packet=packet,
            session=f"{review_kind}-review-session",
            review_kind=review_kind,
            verdict=verdict,
            report=str(ROOT / "README.md"),
            summary=f"exact {review_kind} work review",
            reviewed_commit=reviewed_commit,
            work=work_id,
            submission_event=submission_id,
            artifact_receipt=[],
            punch_closure_receipt=[],
            independence="fresh actor",
        )
        captured = {}
        fresh_registry = copy.deepcopy(
            fresh_registry
            if fresh_registry is not None
            else context["living_mind_work_registry"]
        )
        fresh_events = copy.deepcopy(
            fresh_events if fresh_events is not None else context["events"]
        )
        latest_submission = latest_submission or submission
        original_read_json = CTL.read_json
        original_run_git = CTL.run_git
        packet_record = copy.deepcopy(context["packets"]["LM-CORE-RIG"])
        packet_record["roles"][session_role] = actor

        def read(path):
            if Path(path) == CTL.LM_WORK_REGISTRY_PATH:
                return copy.deepcopy(fresh_registry)
            return original_read_json(path)

        head_reads = 0

        def run_git(*parts, **kwargs):
            nonlocal head_reads
            if parts[:2] == ("rev-parse", "HEAD"):
                head_reads += 1
                if head_after_preflight is not None and head_reads >= 2:
                    return head_after_preflight
            return original_run_git(*parts, **kwargs)

        def authorize(_home, _session, _packet, allowed_roles, **_kwargs):
            captured["allowed_roles"] = allowed_roles
            if session_role not in allowed_roles:
                raise CTL.ProgramError("session role is not authorized")
            return Path("session.json"), {
                "id": args.session,
                "actor": actor,
                "role": session_role,
            }

        def durable(event_packet, event_actor, kind, payload):
            captured.update(
                packet=event_packet,
                actor=event_actor,
                kind=kind,
                payload=payload,
            )
            return ROOT / f"program/events/fake-{review_kind}-review.json"

        with tempfile.TemporaryDirectory() as tmp, ExitStack() as stack:
            stack.enter_context(
                mock.patch.object(
                    CTL, "validate_program", return_value=([], [], context)
                )
            )
            stack.enter_context(
                mock.patch.object(CTL, "event_intro_commit", return_value="0" * 40)
            )
            stack.enter_context(
                mock.patch.object(CTL, "commit_is_ancestor", return_value=True)
            )
            stack.enter_context(
                mock.patch.object(
                    CTL,
                    "latest_git_introduced_event",
                    return_value=latest_submission,
                )
            )
            stack.enter_context(
                mock.patch.object(
                    CTL, "load_records", return_value=(fresh_events, [])
                )
            )
            stack.enter_context(mock.patch.object(CTL, "read_json", side_effect=read))
            stack.enter_context(
                mock.patch.object(
                    CTL, "committed_packet_record", return_value=packet_record
                )
            )
            stack.enter_context(
                mock.patch.object(CTL, "authorize_session", side_effect=authorize)
            )
            stack.enter_context(
                mock.patch.object(CTL, "working_tree_changed_paths", return_value=set())
            )
            stack.enter_context(
                mock.patch.object(CTL, "coord_home", return_value=Path(tmp))
            )
            durable_mock = stack.enter_context(
                mock.patch.object(CTL, "durable_event", side_effect=durable)
            )
            if head_after_preflight is not None:
                stack.enter_context(
                    mock.patch.object(CTL, "run_git", side_effect=run_git)
                )
            if report_race:
                stack.enter_context(
                    mock.patch.object(
                        CTL,
                        "require_worktree_matches_commit",
                        side_effect=[
                            None,
                            CTL.ProgramError("referee report changed after preflight"),
                        ],
                    )
                )
            stack.enter_context(redirect_stdout(StringIO()))
            try:
                CTL.cmd_referee(args)
            finally:
                self.assertEqual(durable_mock.call_count, 1 if expect_event else 0)
        return captured, context, work, submission

    def _work_review_binding_errors(
        self,
        review_kind,
        resource_class,
        role,
        *,
        mutate=None,
        latest_submission=None,
    ):
        context, submission, review = self._work_adjudication_fixture()
        work = CTL.living_mind_work_index(
            context["living_mind_work_registry"]
        )["LMWORK-0001"]
        work["resource_class"] = resource_class
        review["payload"].update(
            review_kind=review_kind,
            role=role,
            work_record_sha256=CTL.living_mind_work_record_sha256(work),
        )
        if mutate is not None:
            mutate(work, submission, review)
        registry_bytes = b"synthetic reviewed work registry"
        review["payload"]["work_registry_sha256"] = hashlib.sha256(
            registry_bytes
        ).hexdigest()
        packet = copy.deepcopy(context["packets"]["LM-CORE-RIG"])
        packet["roles"][review["payload"]["role"]] = review["actor"]
        packet["roles"][submission["payload"]["role"]] = submission["actor"]

        def intro(event):
            return "0" * 40 if event.get("id") == submission["id"] else "5" * 40

        with mock.patch.object(
            CTL, "committed_living_mind_work_record", return_value=work
        ), mock.patch.object(
            CTL, "committed_packet_record", return_value=packet
        ), mock.patch.object(
            CTL, "packet_record_for_event_role", return_value=packet
        ), mock.patch.object(
            CTL, "event_intro_commit", side_effect=intro
        ), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=True
        ), mock.patch.object(
            CTL,
            "latest_git_introduced_event",
            return_value=latest_submission or submission,
        ), mock.patch.object(
            CTL, "committed_file_bytes", return_value=registry_bytes
        ), mock.patch.object(
            CTL, "committed_blob_metadata", return_value=("a" * 64, 100)
        ):
            return CTL.living_mind_work_referee_binding_errors(
                review,
                context["events"],
                context["living_mind_work_registry"],
            )

    def _invoke_work_adjudication(
        self,
        review_kind,
        resource_class,
        role,
        *,
        mutate=None,
        latest_review=None,
        fresh_events=None,
        expect_write,
    ):
        context, submission, review = self._work_adjudication_fixture()
        work = CTL.living_mind_work_index(
            context["living_mind_work_registry"]
        )["LMWORK-0001"]
        work["resource_class"] = resource_class
        review["payload"].update(review_kind=review_kind, role=role)
        args = SimpleNamespace(
            work=work["id"],
            session=f"{review_kind}-adjudicator-session",
            review_event=review["id"],
            to="complete",
            activate_dependent=[],
            reason=f"exact direct {review_kind} review passed",
            idempotency_key=f"adjudicate-{review_kind}",
        )
        if mutate is not None:
            mutate(work, submission, review, args, context)
        latest_review = latest_review or review
        fresh_events = fresh_events or context["events"]
        captured = {}

        def fake_git(*parts, **_kwargs):
            if parts[:2] == ("rev-parse", "HEAD"):
                return "5" * 40
            if parts and parts[0] == "rev-parse":
                return review["payload"]["reviewed_tree"]
            if parts and parts[0] == "diff":
                return f"program/events/{review['id']}.json"
            if parts[:2] == ("status", "--porcelain"):
                return ""
            if parts[:2] == ("branch", "--show-current"):
                return "codex/test"
            raise AssertionError(parts)

        def capture_writes(writes):
            rows = list(writes)
            captured["registry"] = json.loads(rows[0][1])
            captured["event"] = json.loads(rows[1][1])

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value="5" * 40
        ), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=True
        ), mock.patch.object(
            CTL, "latest_git_introduced_event", return_value=latest_review
        ), mock.patch.object(
            CTL, "packet_role_at_commit", return_value=True
        ), mock.patch.object(
            CTL, "run_git", side_effect=fake_git
        ), mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp)
        ), mock.patch.object(
            CTL, "load_records", return_value=(fresh_events, [])
        ), mock.patch.object(
            CTL,
            "read_json",
            side_effect=self._contextual_work_registry_reader(context),
        ), mock.patch.object(
            CTL,
            "authorize_session",
            return_value=(
                Path(tmp) / "session.json",
                {
                    "id": args.session,
                    "actor": f"fresh-{review_kind}-adjudicator",
                    "role": "adjudicator",
                },
            ),
        ), mock.patch.object(
            CTL, "atomic_write_group", side_effect=capture_writes
        ) as writes, mock.patch.object(
            CTL, "living_mind_work_registry_validation_errors", return_value=[]
        ), redirect_stdout(StringIO()):
            try:
                CTL.cmd_lm_work_adjudicate(args)
            finally:
                self.assertEqual(writes.call_count, 1 if expect_write else 0)
        return captured, context, work, submission, review

    def test_living_mind_work_review_classifier_and_positive_matrix(self):
        cases = (
            ("prereg", "design", "referee"),
            ("design", "design", "referee"),
            ("software", "infrastructure", "built_rig_referee"),
            ("built_rig", "infrastructure", "built_rig_referee"),
        )
        for review_kind, resource_class, role in cases:
            with self.subTest(review_kind=review_kind):
                self.assertEqual(
                    CTL.living_mind_work_review_role(
                        review_kind, resource_class
                    ),
                    role,
                )
                captured, _context, work, submission = (
                    self._invoke_work_review_producer(
                        review_kind,
                        resource_class,
                        expect_event=True,
                    )
                )
                payload = captured["payload"]
                self.assertEqual(
                    set(payload),
                    {
                        "session", "role", "review_kind", "verdict", "report",
                        "sha256", "bytes", "summary", "reviewed_commit",
                        "artifact_receipt_ids", "punch_closure_receipt_ids",
                        "independence", "work_id", "question_key",
                        "submission_event_id", "submission_event_content_sha256",
                        "submission_intro_commit", "submission_authority_commit",
                        "submission_context_sha256", "reviewed_tree",
                        "work_registry_sha256", "work_record_sha256",
                        "protocol_evidence_id", "credit",
                    },
                )
                self.assertEqual(captured["allowed_roles"], {role})
                self.assertEqual(payload["role"], role)
                self.assertEqual(payload["review_kind"], review_kind)
                self.assertEqual(payload["verdict"], "PASS")
                self.assertEqual(
                    payload["session"], f"{review_kind}-review-session"
                )
                self.assertEqual(payload["work_id"], work["id"])
                self.assertEqual(payload["question_key"], work["question_key"])
                self.assertEqual(payload["submission_event_id"], submission["id"])
                self.assertEqual(
                    payload["submission_event_content_sha256"],
                    submission["content_sha256"],
                )
                self.assertEqual(payload["submission_intro_commit"], "0" * 40)
                self.assertEqual(
                    payload["submission_authority_commit"],
                    submission["payload"].get("authority_commit"),
                )
                self.assertEqual(
                    payload["submission_context_sha256"],
                    submission["payload"].get("context_sha256"),
                )
                self.assertEqual(
                    payload["reviewed_commit"],
                    CTL.run_git("rev-parse", "HEAD"),
                )
                self.assertEqual(
                    payload["reviewed_tree"],
                    CTL.run_git("rev-parse", "HEAD^{tree}"),
                )
                self.assertEqual(
                    payload["work_record_sha256"],
                    CTL.living_mind_work_record_sha256(work),
                )
                self.assertEqual(
                    payload["work_registry_sha256"],
                    CTL.sha256_file(CTL.LM_WORK_REGISTRY_PATH),
                )
                self.assertEqual(
                    payload["protocol_evidence_id"],
                    work["protocol_evidence_id"],
                )
                report_bytes = (ROOT / "README.md").read_bytes()
                self.assertEqual(payload["report"], "README.md")
                self.assertEqual(
                    payload["sha256"], hashlib.sha256(report_bytes).hexdigest()
                )
                self.assertEqual(payload["bytes"], len(report_bytes))
                self.assertEqual(
                    payload["summary"], f"exact {review_kind} work review"
                )
                self.assertEqual(payload["artifact_receipt_ids"], [])
                self.assertEqual(payload["punch_closure_receipt_ids"], [])
                self.assertEqual(payload["independence"], "fresh actor")
                self.assertFalse(payload["credit"])
                self.assertEqual(
                    self._work_review_binding_errors(
                        review_kind, resource_class, role
                    ),
                    [],
                )

        for review_kind, resource_class in (
            ("prereg", "infrastructure"),
            ("design", "infrastructure"),
            ("artifact", "design"),
            ("unknown", "design"),
            (None, "design"),
            ([], "design"),
        ):
            with self.subTest(
                rejected_kind=review_kind, resource_class=resource_class
            ):
                self.assertIsNone(
                    CTL.living_mind_work_review_role(
                        review_kind, resource_class
                    )
                )

    def test_living_mind_work_review_rejects_contract_and_cross_role_matrix(self):
        bad_contracts = (
            ("prereg", "infrastructure", {}, "kind/resource"),
            ("design", "infrastructure", {}, "kind/resource"),
            ("artifact", "design", {}, "kind/resource"),
            ("unknown", "design", {}, "kind/resource"),
            (
                "software",
                "infrastructure",
                {"verdict": "PASS-WITH-PUNCHES"},
                "exactly PASS or FATAL",
            ),
            (
                "software",
                "infrastructure",
                {"submission_event": None},
                "requires both",
            ),
            (
                "software",
                "infrastructure",
                {"work_id": None},
                "requires both",
            ),
            (
                "software",
                "infrastructure",
                {"submission_event": "missing-event"},
                "invalid submitted-work event",
            ),
            (
                "software",
                "infrastructure",
                {"submission_event": "other"},
                "invalid submitted-work event",
            ),
            (
                "software",
                "infrastructure",
                {"packet": "OTHER-PACKET"},
                "packet differs",
            ),
        )
        for review_kind, resource_class, kwargs, expected in bad_contracts:
            with self.subTest(
                review_kind=review_kind,
                resource_class=resource_class,
                kwargs=kwargs,
            ), self.assertRaisesRegex(CTL.ProgramError, expected):
                self._invoke_work_review_producer(
                    review_kind,
                    resource_class,
                    expect_event=False,
                    **kwargs,
                )

        roles = tuple(CTL.read_json(CTL.POLICY_PATH)["roles"])
        for review_kind, resource_class, expected_role in (
            ("prereg", "design", "referee"),
            ("design", "design", "referee"),
            ("software", "infrastructure", "built_rig_referee"),
            ("built_rig", "infrastructure", "built_rig_referee"),
        ):
            for role in roles:
                if role == expected_role:
                    continue
                with self.subTest(
                    review_kind=review_kind, cross_role=role
                ), self.assertRaisesRegex(CTL.ProgramError, "not authorized"):
                    self._invoke_work_review_producer(
                        review_kind,
                        resource_class,
                        session_role=role,
                        expect_event=False,
                    )
                errors = self._work_review_binding_errors(
                    review_kind, resource_class, role
                )
                self.assertTrue(
                    any(
                        f"requires the {expected_role} role" in error
                        for error in errors
                    ),
                    errors,
                )

    def test_living_mind_work_review_revalidates_under_lock(self):
        with self.assertRaisesRegex(
            CTL.ProgramError, "HEAD changed after referee preflight"
        ):
            self._invoke_work_review_producer(
                "software",
                "infrastructure",
                head_after_preflight="f" * 40,
                expect_event=False,
            )

        context, work, _submission = self._work_review_case(
            "software", "infrastructure"
        )
        drifted_registry = copy.deepcopy(context["living_mind_work_registry"])
        CTL.living_mind_work_index(drifted_registry)[work["id"]][
            "resource_class"
        ] = "design"
        with self.assertRaisesRegex(
            CTL.ProgramError, "work registry changed after referee preflight"
        ):
            self._invoke_work_review_producer(
                "software",
                "infrastructure",
                fresh_registry=drifted_registry,
                expect_event=False,
            )

        fresh_events = copy.deepcopy(context["events"])
        submission = next(
            event for event in fresh_events.values()
            if event.get("payload", {}).get("decision")
            == "submit_living_mind_work"
            and event.get("payload", {}).get("work_id") == work["id"]
        )
        submission["content_sha256"] = "e" * 64
        with self.assertRaisesRegex(
            CTL.ProgramError, "work submission changed after referee preflight"
        ):
            self._invoke_work_review_producer(
                "software",
                "infrastructure",
                fresh_events=fresh_events,
                expect_event=False,
            )
        with self.assertRaisesRegex(
            CTL.ProgramError, "report changed after preflight"
        ):
            self._invoke_work_review_producer(
                "software",
                "infrastructure",
                report_race=True,
                expect_event=False,
            )

    def test_living_mind_work_referee_replay_rejects_binding_drift(self):
        mutations = (
            (
                "non-design prereg",
                "prereg",
                "infrastructure",
                "referee",
                lambda _work, _submission, _review: None,
                "not adjudicable",
            ),
            (
                "artifact",
                "artifact",
                "design",
                "built_rig_referee",
                lambda _work, _submission, _review: None,
                "not adjudicable",
            ),
            (
                "wrong question",
                "software",
                "infrastructure",
                "built_rig_referee",
                lambda _work, _submission, review: review["payload"].update(
                    question_key="CONTROL:WRONG"
                ),
                "question key mismatch",
            ),
            (
                "work-record drift",
                "software",
                "infrastructure",
                "built_rig_referee",
                lambda _work, _submission, review: review["payload"].update(
                    work_record_sha256="0" * 64
                ),
                "work-record digest mismatch",
            ),
            (
                "report drift",
                "software",
                "infrastructure",
                "built_rig_referee",
                lambda _work, _submission, review: review["payload"].update(
                    bytes=101
                ),
                "report byte count mismatch",
            ),
            (
                "self review",
                "software",
                "infrastructure",
                "built_rig_referee",
                lambda _work, submission, review: review.update(
                    actor=submission["actor"]
                ),
                "different actors",
            ),
        )
        for label, review_kind, resource_class, role, mutate, expected in mutations:
            with self.subTest(label=label):
                errors = self._work_review_binding_errors(
                    review_kind,
                    resource_class,
                    role,
                    mutate=mutate,
                )
                self.assertTrue(
                    any(expected in error for error in errors), errors
                )

        _context, _work, submission = self._work_review_case(
            "software", "infrastructure"
        )
        newer_submission = copy.deepcopy(submission)
        newer_submission["id"] = "newer-submission"
        errors = self._work_review_binding_errors(
            "software",
            "infrastructure",
            "built_rig_referee",
            latest_submission=newer_submission,
        )
        self.assertTrue(
            any("latest causal submission" in error for error in errors),
            errors,
        )

    def test_living_mind_work_review_direct_adjudication_matrix(self):
        for review_kind, resource_class, role in (
            ("prereg", "design", "referee"),
            ("design", "design", "referee"),
            ("software", "infrastructure", "built_rig_referee"),
            ("built_rig", "infrastructure", "built_rig_referee"),
        ):
            with self.subTest(review_kind=review_kind):
                captured, _context, work, submission, review = (
                    self._invoke_work_adjudication(
                        review_kind,
                        resource_class,
                        role,
                        expect_write=True,
                    )
                )
                self.assertEqual(
                    CTL.living_mind_work_index(captured["registry"])[
                        work["id"]
                    ]["queue_state"],
                    "complete",
                )
                payload = captured["event"]["payload"]
                self.assertEqual(payload["review_event_id"], review["id"])
                self.assertEqual(
                    payload["submission_event_id"], submission["id"]
                )
                self.assertEqual(payload["verdict"], "PASS")
                self.assertFalse(payload["credit"])

    def test_living_mind_work_adjudication_rejects_inconsistent_or_drifting_review(self):
        mutations = (
            (
                "artifact",
                lambda _work, _submission, review, _args, _context:
                    review["payload"].update(review_kind="artifact"),
                "exact PASS",
            ),
            (
                "cross role",
                lambda _work, _submission, review, _args, _context:
                    review["payload"].update(role="referee"),
                "exact PASS",
            ),
            (
                "non-design prereg",
                lambda work, _submission, review, _args, _context: (
                    work.update(resource_class="infrastructure"),
                    review["payload"].update(
                        review_kind="prereg", role="referee"
                    ),
                ),
                "exact PASS",
            ),
            (
                "wrong review",
                lambda _work, _submission, _review, args, _context:
                    setattr(args, "review_event", "missing-review"),
                "exact PASS",
            ),
            (
                "wrong submission",
                lambda _work, _submission, review, _args, _context:
                    review["payload"].update(
                        submission_event_id="missing-submission"
                    ),
                "exact submitted-work event",
            ),
            (
                "wrong question",
                lambda _work, _submission, review, _args, _context:
                    review["payload"].update(question_key="CONTROL:WRONG"),
                "exact PASS",
            ),
            (
                "cross packet",
                lambda _work, _submission, review, _args, _context:
                    review.update(packet="OTHER-PACKET"),
                "exact PASS",
            ),
            (
                "punched",
                lambda _work, _submission, review, _args, _context:
                    review["payload"].update(verdict="PASS-WITH-PUNCHES"),
                "exact PASS",
            ),
        )
        for label, mutate, expected in mutations:
            with self.subTest(label=label), self.assertRaisesRegex(
                CTL.ProgramError, expected
            ):
                self._invoke_work_adjudication(
                    "software",
                    "infrastructure",
                    "built_rig_referee",
                    mutate=mutate,
                    expect_write=False,
                )

        context, _submission, review = self._work_adjudication_fixture()
        newer_review = copy.deepcopy(review)
        newer_review["id"] = "newer-review"
        with self.assertRaisesRegex(
            CTL.ProgramError, "latest causal review"
        ):
            self._invoke_work_adjudication(
                "software",
                "infrastructure",
                "built_rig_referee",
                latest_review=newer_review,
                expect_write=False,
            )

        fresh_events = copy.deepcopy(context["events"])
        fresh_events[review["id"]]["content_sha256"] = "f" * 64
        with self.assertRaisesRegex(
            CTL.ProgramError, "review or submission event changed"
        ):
            self._invoke_work_adjudication(
                "software",
                "infrastructure",
                "built_rig_referee",
                fresh_events=fresh_events,
                expect_write=False,
            )

    def test_living_mind_work_adjudication_replay_rechecks_classifier(self):
        context, submission, review = self._work_adjudication_fixture()
        work = CTL.living_mind_work_index(
            context["living_mind_work_registry"]
        )["LMWORK-0001"]
        candidate_commit = review["payload"]["reviewed_commit"]
        adjudication_commit = "5" * 40
        introduction_commit = "6" * 40
        pre_registry = copy.deepcopy(context["living_mind_work_registry"])
        post_registry, transition_errors = (
            CTL.prospective_living_mind_work_adjudication(
                pre_registry, work["id"], "complete", []
            )
        )
        self.assertEqual(transition_errors, [])
        decision = {
            "id": "adjudication-review-kind",
            "kind": "decision",
            "packet": "LM-CORE-RIG",
            "actor": "fresh-adjudicator",
            "commit": adjudication_commit,
            "_path": "program/events/adjudication-review-kind.json",
            "payload": {
                "session": "adjudicator-session",
                "role": "adjudicator",
                "decision": "adjudicate_living_mind_work",
                "work_id": work["id"],
                "submission_event_id": submission["id"],
                "review_event_id": review["id"],
                "review_event_content_sha256": review["content_sha256"],
                "reviewed_commit": candidate_commit,
                "previous_queue_state": "submitted",
                "queue_state": "complete",
                "verdict": "PASS",
                "reason": "exact review passed",
                "activated_dependents": [],
                "credit": False,
            },
        }
        packet = copy.deepcopy(context["packets"]["LM-CORE-RIG"])
        packet["roles"]["adjudicator"] = decision["actor"]
        events = dict(context["events"])
        events[decision["id"]] = decision

        def intro(event):
            if event.get("id") == review["id"]:
                return adjudication_commit
            if event.get("id") == decision["id"]:
                return introduction_commit
            return "0" * 40

        def committed_registry(commit):
            return (
                pre_registry
                if commit == adjudication_commit
                else post_registry
                if commit == introduction_commit
                else None
            )

        with mock.patch.object(
            CTL, "committed_living_mind_work_record", return_value=work
        ), mock.patch.object(
            CTL,
            "committed_living_mind_work_registry",
            side_effect=committed_registry,
        ), mock.patch.object(
            CTL, "committed_packet_record", return_value=packet
        ), mock.patch.object(
            CTL, "event_intro_commit", side_effect=intro
        ), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=True
        ), mock.patch.object(
            CTL, "latest_git_introduced_event", return_value=review
        ), mock.patch.object(
            CTL,
            "run_git",
            return_value=f"program/events/{review['id']}.json",
        ):
            self.assertEqual(
                CTL.living_mind_work_adjudication_binding_errors(
                    decision, events, post_registry
                ),
                [],
            )
            for label, review_kind, role, resource_class in (
                ("cross role", "software", "referee", "infrastructure"),
                ("non-design prereg", "prereg", "referee", "infrastructure"),
                ("artifact", "artifact", "built_rig_referee", "infrastructure"),
            ):
                with self.subTest(label=label):
                    review["payload"].update(
                        review_kind=review_kind, role=role
                    )
                    work["resource_class"] = resource_class
                    errors = (
                        CTL.living_mind_work_adjudication_binding_errors(
                            decision, events, post_registry
                        )
                    )
                    self.assertTrue(
                        any("exact work review" in error for error in errors),
                        errors,
                    )
            review["payload"].update(
                review_kind="software", role="built_rig_referee"
            )
            work["resource_class"] = "infrastructure"
    def test_living_mind_work_lifecycle_accepts_candidate_then_review_commit_only(self):
        context, submission, review = self._work_adjudication_fixture()
        candidate_commit = review["payload"]["reviewed_commit"]
        review_intro_commit = "5" * 40
        decision_intro_commit = "6" * 40
        packet = copy.deepcopy(context["packets"]["LM-CORE-RIG"])
        work = copy.deepcopy(
            CTL.living_mind_work_index(context["living_mind_work_registry"])[
                "LMWORK-0001"
            ]
        )
        pre_registry = copy.deepcopy(context["living_mind_work_registry"])
        post_registry, transition_errors = (
            CTL.prospective_living_mind_work_adjudication(
                pre_registry,
                "LMWORK-0001",
                "complete",
                ["LMEXP-0001"],
            )
        )
        self.assertEqual(transition_errors, [])
        decision = {
            "schema_version": 1,
            "id": "adjudicate-work-1",
            "kind": "decision",
            "packet": "LM-CORE-RIG",
            "actor": "fresh-lm-core-evidence-adjudicator",
            "at": "2026-08-09T20:01:00Z",
            "commit": review_intro_commit,
            "branch": "codex/test",
            "content_sha256": "6" * 64,
            "_path": "program/events/adjudicate-work-1.json",
            "payload": {
                "session": "adjudicator-session",
                "role": "adjudicator",
                "decision": "adjudicate_living_mind_work",
                "work_id": "LMWORK-0001",
                "submission_event_id": submission["id"],
                "review_event_id": review["id"],
                "review_event_content_sha256": review["content_sha256"],
                "reviewed_commit": candidate_commit,
                "previous_queue_state": "submitted",
                "queue_state": "complete",
                "verdict": "PASS",
                "reason": "fresh exact review passed",
                "activated_dependents": ["LMEXP-0001"],
                "credit": False,
            },
        }
        events = dict(context["events"])
        events[decision["id"]] = decision

        def intro(event):
            if event.get("payload", {}).get("decision") == "submit_living_mind_work":
                return "0" * 40
            if event.get("id") == review["id"]:
                return review_intro_commit
            if event.get("id") == decision["id"]:
                return decision_intro_commit
            return None

        def committed_registry(commit):
            if commit == review_intro_commit:
                return pre_registry
            if commit == decision_intro_commit:
                return post_registry
            return None

        with mock.patch.object(
            CTL, "committed_living_mind_work_record", return_value=work
        ), mock.patch.object(
            CTL, "committed_living_mind_work_registry", side_effect=committed_registry
        ), mock.patch.object(
            CTL, "committed_packet_record", return_value=packet
        ), mock.patch.object(
            CTL, "event_intro_commit", side_effect=intro
        ), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=True
        ), mock.patch.object(
            CTL, "committed_blob_metadata", return_value=("a" * 64, 100)
        ):
            self.assertEqual(
                CTL.living_mind_work_referee_binding_errors(
                    review, events, context["living_mind_work_registry"]
                ),
                [],
            )
            with mock.patch.object(
                CTL,
                "committed_living_mind_work_record",
                side_effect=lambda commit, _work_id: (
                    work if commit == candidate_commit else None
                ),
            ):
                authority_errors = CTL.living_mind_work_referee_binding_errors(
                    review, events, context["living_mind_work_registry"]
                )
            self.assertTrue(
                any(
                    "submission work record is absent from historical authority" in error
                    for error in authority_errors
                ),
                authority_errors,
            )
            cross_packet_work = copy.deepcopy(work)
            cross_packet_work["packet_id"] = "OTHER-PACKET"
            with mock.patch.object(
                CTL,
                "committed_living_mind_work_record",
                side_effect=lambda commit, _work_id: (
                    cross_packet_work if commit == candidate_commit else work
                    if commit == submission["commit"] else None
                ),
            ):
                reviewed_cross_packet_errors = (
                    CTL.living_mind_work_referee_binding_errors(
                        review, events, context["living_mind_work_registry"]
                    )
                )
            self.assertTrue(
                any(
                    "reviewed work record crosses packet authority" in error
                    for error in reviewed_cross_packet_errors
                ),
                reviewed_cross_packet_errors,
            )
            with mock.patch.object(
                CTL,
                "committed_living_mind_work_record",
                side_effect=lambda commit, _work_id: (
                    work if commit == candidate_commit else cross_packet_work
                    if commit == submission["commit"] else None
                ),
            ):
                cross_packet_errors = CTL.living_mind_work_referee_binding_errors(
                    review, events, context["living_mind_work_registry"]
                )
            self.assertTrue(
                any(
                    "submission work record crosses packet authority" in error
                    for error in cross_packet_errors
                ),
                cross_packet_errors,
            )
            newer_submission = copy.deepcopy(submission)
            newer_submission.update(
                id="newer-work-submission",
                at="2026-08-09T23:59:59Z",
                content_sha256="f" * 64,
                _path="program/events/newer-work-submission.json",
            )
            events_with_newer = dict(events)
            events_with_newer[newer_submission["id"]] = newer_submission
            stale_errors = CTL.living_mind_work_referee_binding_errors(
                review, events_with_newer, context["living_mind_work_registry"]
            )
            self.assertTrue(
                any(
                    "does not bind the latest causal submission" in error
                    for error in stale_errors
                ),
                stale_errors,
            )
            self.assertEqual(
                CTL.living_mind_work_adjudication_binding_errors(
                    decision, events, context["living_mind_work_registry"]
                ),
                [],
            )
            wrong_post = copy.deepcopy(post_registry)
            CTL.living_mind_work_index(wrong_post)["LMEXP-0001"][
                "queue_state"
            ] = "paused"
            with mock.patch.object(
                CTL,
                "committed_living_mind_work_registry",
                side_effect=lambda commit: (
                    pre_registry if commit == review_intro_commit else wrong_post
                    if commit == decision_intro_commit else None
                ),
            ):
                mismatch_errors = CTL.living_mind_work_adjudication_binding_errors(
                    decision, events, post_registry
                )
            self.assertTrue(
                any("exact declared adjudication transition" in error for error in mismatch_errors),
                mismatch_errors,
            )
            decision["commit"] = "7" * 40
            errors = CTL.living_mind_work_adjudication_binding_errors(
                decision, events, post_registry
            )
        self.assertTrue(
            any("exact HEAD" in error for error in errors),
            errors,
        )

    def test_living_mind_work_review_binds_latest_submission_and_stays_creditless(self):
        context = self._submitted_living_mind_work_context_fixture()
        submission = next(
            event for event in context["events"].values()
            if event.get("payload", {}).get("decision") == "submit_living_mind_work"
            and event.get("payload", {}).get("work_id") == "LMWORK-0001"
        )
        captured = {}

        def fake_event(packet, actor, kind, payload):
            captured.update(
                {"packet": packet, "actor": actor, "kind": kind, "payload": payload}
            )
            return ROOT / "program/events/fake-work-review.json"

        args = SimpleNamespace(
            packet="LM-CORE-RIG",
            session="review-session",
            review_kind="software",
            verdict="PASS",
            report=str(ROOT / "README.md"),
            summary="exact command-center review",
            reviewed_commit=CTL.run_git("rev-parse", "HEAD"),
            work="LMWORK-0001",
            submission_event=submission["id"],
            artifact_receipt=[],
            punch_closure_receipt=[],
            independence="fresh actor",
        )
        packet = copy.deepcopy(context["packets"]["LM-CORE-RIG"])
        packet["roles"]["built_rig_referee"] = (
            "fresh-lm-core-software-referee"
        )
        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            CTL, "validate_program", return_value=([], [], context)
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value="0" * 40
        ), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=True
        ), mock.patch.object(
            CTL, "latest_git_introduced_event", return_value=submission
        ), mock.patch.object(
            CTL, "load_records", return_value=(context["events"], [])
        ), mock.patch.object(
            CTL,
            "read_json",
            side_effect=self._contextual_work_registry_reader(context),
        ), mock.patch.object(
            CTL, "committed_packet_record", return_value=packet
        ), mock.patch.object(
            CTL,
            "authorize_session",
            return_value=(
                Path(tmp) / "session.json",
                {
                    "id": "review-session",
                    "actor": "fresh-lm-core-software-referee",
                    "role": "built_rig_referee",
                },
            ),
        ), mock.patch.object(
            CTL, "working_tree_changed_paths", return_value=set()
        ), mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp)
        ), mock.patch.object(
            CTL, "durable_event", side_effect=fake_event
        ), redirect_stdout(StringIO()):
            self.assertEqual(CTL.cmd_referee(args), 0)
        self.assertEqual(captured["payload"]["work_id"], "LMWORK-0001")
        self.assertEqual(
            captured["payload"]["submission_event_id"], submission["id"]
        )
        self.assertEqual(captured["payload"]["reviewed_commit"], args.reviewed_commit)
        self.assertRegex(captured["payload"]["sha256"], r"^[0-9a-f]{64}$")
        self.assertGreater(captured["payload"]["bytes"], 0)
        self.assertFalse(captured["payload"]["credit"])

    def test_living_mind_work_adjudication_activates_only_explicit_ready_dependency(self):
        context, submission, review = self._work_adjudication_fixture()
        args = SimpleNamespace(
            work="LMWORK-0001",
            session="adjudicator-session",
            review_event=review["id"],
            to="complete",
            activate_dependent=["LMEXP-0001"],
            reason="exact software review passed",
            idempotency_key="adjudicate-one",
        )
        captured = {}

        def fake_git(*parts, **_kwargs):
            if parts[:2] == ("rev-parse", "HEAD"):
                return "5" * 40
            if parts[:2] == ("rev-parse", f"{review['payload']['reviewed_commit']}^{{tree}}"):
                return review["payload"]["reviewed_tree"]
            if parts and parts[0] == "diff":
                return "program/events/review-work-1.json"
            if parts[:2] == ("status", "--porcelain"):
                return ""
            if parts[:2] == ("branch", "--show-current"):
                return "codex/test"
            raise AssertionError(parts)

        def capture_writes(writes):
            rows = list(writes)
            captured["registry"] = json.loads(rows[0][1])
            captured["event"] = json.loads(rows[1][1])

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value="5" * 40
        ), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=True
        ), mock.patch.object(
            CTL, "latest_git_introduced_event", return_value=review
        ), mock.patch.object(
            CTL, "packet_role_at_commit", return_value=True
        ), mock.patch.object(
            CTL, "run_git", side_effect=fake_git
        ), mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp)
        ), mock.patch.object(
            CTL, "load_records", return_value=(context["events"], [])
        ), mock.patch.object(
            CTL,
            "read_json",
            side_effect=self._contextual_work_registry_reader(context),
        ), mock.patch.object(
            CTL,
            "authorize_session",
            return_value=(
                Path(tmp) / "session.json",
                {
                    "id": "adjudicator-session",
                    "actor": "fresh-lm-core-evidence-adjudicator",
                    "role": "adjudicator",
                },
            ),
        ), mock.patch.object(
            CTL, "atomic_write_group", side_effect=capture_writes
        ), mock.patch.object(
            CTL, "living_mind_work_registry_validation_errors", return_value=[]
        ), mock.patch.object(
            CTL, "living_mind_work_adjudication_binding_errors", return_value=[]
        ), redirect_stdout(StringIO()):
            self.assertEqual(CTL.cmd_lm_work_adjudicate(args), 0)
        index = CTL.living_mind_work_index(captured["registry"])
        self.assertEqual(index["LMWORK-0001"]["queue_state"], "complete")
        self.assertEqual(index["LMEXP-0001"]["queue_state"], "ready")
        self.assertEqual(captured["event"]["payload"]["verdict"], "PASS")
        self.assertFalse(captured["event"]["payload"]["credit"])

    def test_living_mind_work_adjudication_rechecks_head_inside_lock(self):
        context, _submission, review = self._work_adjudication_fixture()
        args = SimpleNamespace(
            work="LMWORK-0001",
            session="adjudicator-session",
            review_event=review["id"],
            to="complete",
            activate_dependent=["LMEXP-0001"],
            reason="exact software review passed",
            idempotency_key="adjudicate-race",
        )
        head_reads = iter(["5" * 40, "6" * 40])

        def fake_git(*parts, **_kwargs):
            if parts[:2] == ("rev-parse", "HEAD"):
                return next(head_reads)
            if parts and parts[0] == "rev-parse":
                return review["payload"]["reviewed_tree"]
            if parts and parts[0] == "diff":
                return "program/events/review-work-1.json"
            if parts[:2] == ("status", "--porcelain"):
                return ""
            raise AssertionError(parts)

        with tempfile.TemporaryDirectory() as tmp, mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value="5" * 40
        ), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=True
        ), mock.patch.object(
            CTL, "latest_git_introduced_event", return_value=review
        ), mock.patch.object(
            CTL, "packet_role_at_commit", return_value=True
        ), mock.patch.object(
            CTL, "run_git", side_effect=fake_git
        ), mock.patch.object(
            CTL, "coord_home", return_value=Path(tmp)
        ), mock.patch.object(
            CTL, "atomic_write_group"
        ) as write_group, self.assertRaisesRegex(
            CTL.ProgramError, "HEAD changed after work-adjudication preflight"
        ):
            CTL.cmd_lm_work_adjudicate(args)
        write_group.assert_not_called()

    def test_event_role_authority_uses_historical_packet_not_current_roles(self):
        event = {
            "packet": "LM-CORE-RIG",
            "commit": "1" * 40,
            "_path": "program/events/historical-role.json",
        }
        historical = {"roles": {"built_rig_referee": "old-referee"}}
        current = {"roles": {"built_rig_referee": "new-referee"}}
        with mock.patch.object(
            CTL, "committed_file_bytes", return_value=b"{}"
        ), mock.patch.object(
            CTL, "committed_packet_record", return_value=historical
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value="2" * 40
        ):
            resolved = CTL.packet_record_for_event_role(event, current)
        self.assertEqual(
            resolved["roles"]["built_rig_referee"], "old-referee"
        )

        with mock.patch.object(
            CTL, "committed_file_bytes", return_value=None
        ), mock.patch.object(
            CTL, "committed_packet_record", side_effect=[None, historical]
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value="3" * 40
        ), mock.patch.object(
            CTL, "run_git", return_value="3" * 40
        ):
            resolved = CTL.packet_record_for_event_role(event, current)
        self.assertIsNone(resolved)

        with mock.patch.object(
            CTL, "committed_file_bytes", return_value=None
        ), mock.patch.object(
            CTL, "committed_packet_record", return_value=None
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value=None
        ), mock.patch.object(
            CTL, "run_git", return_value="1" * 40
        ):
            resolved = CTL.packet_record_for_event_role(event, current)
        self.assertIsNone(resolved)

        creation = dict(event)
        creation.update(
            kind="decision",
            payload={"action": "packet-created", "stage": "scout"},
        )
        with mock.patch.object(
            CTL, "committed_file_bytes", return_value=None
        ), mock.patch.object(
            CTL, "committed_packet_record", side_effect=[None, historical]
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value="3" * 40
        ), mock.patch.object(
            CTL, "run_git", return_value="3" * 40
        ):
            resolved = CTL.packet_record_for_event_role(creation, current)
        self.assertEqual(resolved, historical)

    def test_historical_packet_authority_rejects_duplicate_keys_or_wrong_identity(self):
        duplicate_roles = (
            b'{"id":"LM-CORE-RIG","roles":{"adjudicator":"honest"},'
            b'"roles":{"adjudicator":"attacker"}}'
        )
        with mock.patch.object(
            CTL, "committed_file_bytes", return_value=duplicate_roles
        ):
            self.assertIsNone(
                CTL.committed_packet_record("1" * 40, "LM-CORE-RIG")
            )
        wrong_identity = b'{"id":"OTHER","roles":{"adjudicator":"attacker"}}'
        with mock.patch.object(
            CTL, "committed_file_bytes", return_value=wrong_identity
        ):
            self.assertIsNone(
                CTL.committed_packet_record("1" * 40, "LM-CORE-RIG")
            )
        malformed_roles = (
            b'{"id":"LM-CORE-RIG","roles":[]}',
            b'{"id":"LM-CORE-RIG","roles":{"adjudicator":7}}',
        )
        for malformed in malformed_roles:
            with self.subTest(malformed=malformed), mock.patch.object(
                CTL, "committed_file_bytes", return_value=malformed
            ):
                self.assertIsNone(
                    CTL.committed_packet_record("1" * 40, "LM-CORE-RIG")
                )

    def test_living_mind_work_adjudication_rejects_verdict_drift_and_self_adjudication(self):
        context, _submission, review = self._work_adjudication_fixture()
        args = SimpleNamespace(
            work="LMWORK-0001",
            session="adjudicator-session",
            review_event=review["id"],
            to="blocked",
            activate_dependent=[],
            reason="must match fatal",
            idempotency_key="adjudicate-two",
        )
        with mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), self.assertRaisesRegex(CTL.ProgramError, "exact FATAL"):
            CTL.cmd_lm_work_adjudicate(args)

        args.to = "complete"
        review["payload"]["verdict"] = "PASS"
        with mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "event_intro_commit", return_value="5" * 40
        ), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=True
        ), mock.patch.object(
            CTL, "latest_git_introduced_event", return_value=review
        ), mock.patch.object(
            CTL, "packet_role_at_commit", return_value=True
        ), mock.patch.object(
            CTL,
            "run_git",
            side_effect=lambda *parts, **_kwargs: (
                "5" * 40 if parts[:2] == ("rev-parse", "HEAD")
                else review["payload"]["reviewed_tree"]
                if parts and parts[0] == "rev-parse"
                else "program/events/review-work-1.json"
                if parts and parts[0] == "diff"
                else ""
            ),
        ), mock.patch.object(
            CTL, "coord_home", return_value=Path(tempfile.mkdtemp())
        ), mock.patch.object(
            CTL, "load_records", return_value=(context["events"], [])
        ), mock.patch.object(
            CTL,
            "read_json",
            side_effect=self._contextual_work_registry_reader(context),
        ), mock.patch.object(
            CTL,
            "authorize_session",
            return_value=(
                Path("session.json"),
                {
                    "id": "adjudicator-session",
                    "actor": review["actor"],
                    "role": "adjudicator",
                },
            ),
        ), self.assertRaisesRegex(CTL.ProgramError, "distinct from submitter and reviewer"):
            CTL.cmd_lm_work_adjudicate(args)

    def test_living_mind_context_is_deterministic_and_carries_corrections(self):
        errors, warnings, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        self.assertEqual(warnings, [])
        first = CTL.living_mind_work_context("LMEXP-0001", context)
        second = CTL.living_mind_work_context("LMEXP-0001", context)
        self.assertEqual(first, second)
        payload = dict(first)
        digest = payload.pop("context_sha256")
        self.assertEqual(
            digest,
            hashlib.sha256(CTL.stable_json(payload).encode("utf-8")).hexdigest(),
        )
        focused_ids = {row["id"] for row in first["focus_evidence"]}
        self.assertTrue({"LMEV-0046", "LMEV-0058", "LMEV-0059", "LMEV-0060"} <= focused_ids)
        encoded = CTL.stable_json(first)
        self.assertNotIn(str(ROOT), encoded)
        self.assertNotIn("generated_at", encoded)
        self.assertNotIn("next_action", first["packet"])
        self.assertFalse(first["packet_next_action"]["executable"])
        self.assertEqual(
            first["packet_next_action"]["status"],
            "stale_completed_work_reference",
        )
        self.assertEqual(
            first["packet_next_action"]["referenced_work_states"]["LMEXP-0001"],
            "complete",
        )
        self.assertEqual(
            first["packet_next_action"]["stale_completed_work_ids"],
            ["LMEXP-0001"],
        )
        self.assertNotIn("Claim ready work item LMEXP-0001", encoded)
        for row in first["formal_context"]:
            self.assertEqual(row["selection"]["relation"], "explicit_unlinked_context")
            self.assertFalse(any(row["formal_map"]["credit"].values()))

    def test_work_disposition_exposes_fatal_reason_without_executing_prose(self):
        context = self._living_mind_command_context_fixture()
        disposition = CTL.living_mind_work_disposition("LMWORK-0034", context)
        self.assertEqual(disposition["queue_state"], "blocked")
        self.assertEqual(disposition["verdict"], "FATAL")
        self.assertEqual(
            disposition["disposition_event_id"],
            "20260812T045942Z-LM-CORE-RIG-decision-411ec6ee07ce",
        )
        self.assertIn("leave LMWORK-0033 inactive", disposition["reason"])
        self.assertEqual(
            disposition["historical_prose_references"]["authority"],
            "non_executable_reference_only",
        )
        self.assertIn(
            "LMWORK-0033",
            disposition["historical_prose_references"]["work_ids"],
        )
        self.assertEqual(
            disposition["successor_binding"],
            {
                "authority": "registered_dependency_edges_only",
                "status": "none_registered",
                "work_ids": [],
            },
        )

        def synthetic_binding(path, head):
            return {
                "path": path,
                "git_blob_oid": "1" * 40,
                "sha256": hashlib.sha256(path.encode("utf-8")).hexdigest(),
                "bytes": len(path.encode("utf-8")),
                "handle": hashlib.sha256(
                    f"test-source\0{head}\0{path}".encode("utf-8")
                ).hexdigest(),
            }

        with mock.patch.object(
            CTL, "authority_blob_binding", side_effect=synthetic_binding
        ):
            bundle = CTL.living_mind_work_context("LMWORK-0034", context)
        self.assertEqual(
            bundle["work_disposition"]["disposition_event_id"],
            disposition["disposition_event_id"],
        )
        self.assertEqual(len(bundle["dependency_dispositions"]), 3)

        output = StringIO()
        with mock.patch.object(
            CTL, "validated_living_mind_command_context", return_value=context
        ), mock.patch.object(
            CTL, "active_work_claims", return_value=[]
        ), redirect_stdout(output):
            self.assertEqual(
                CTL.cmd_lm_work_show(SimpleNamespace(work="LMWORK-0034", json=True)),
                0,
            )
        shown = json.loads(output.getvalue())
        self.assertEqual(
            shown["work_disposition"]["disposition_event_id"],
            disposition["disposition_event_id"],
        )

    def test_work_disposition_does_not_cross_attribute_batch_session_handoff(self):
        context = self._living_mind_command_context_fixture()
        shared_session = "shared-registration-session"
        registration_a = {
            "id": "register-a",
            "kind": "decision",
            "packet": "LM-CORE-RIG",
            "at": "2026-08-12T00:00:00Z",
            "payload": {
                "session": shared_session,
                "work_id": "LMWORK-0038",
                "decision": "register_living_mind_work",
            },
        }
        registration_b = {
            "id": "register-b",
            "kind": "decision",
            "packet": "LM-CORE-RIG",
            "at": "2026-08-12T00:00:01Z",
            "payload": {
                "session": shared_session,
                "work_id": "LMWORK-0039",
                "decision": "register_living_mind_work",
            },
        }
        handoff = {
            "id": "shared-handoff",
            "kind": "handoff",
            "packet": "LM-CORE-RIG",
            "at": "2026-08-12T00:00:02Z",
            "payload": {
                "session": shared_session,
                "next_actions": ["Launch LMWORK-9999."],
            },
        }
        context["events"] = {
            event["id"]: event
            for event in (registration_a, registration_b, handoff)
        }

        disposition = CTL.living_mind_work_disposition("LMWORK-0038", context)
        self.assertEqual(disposition["handoff_event_ids"], [])
        self.assertEqual(
            disposition["ambiguous_session_handoffs"],
            {
                "authority": "non_work_specific_session_reference_only",
                "event_ids": ["shared-handoff"],
            },
        )
        self.assertNotIn(
            "LMWORK-9999",
            disposition["historical_prose_references"]["work_ids"],
        )

        context["events"] = {
            event["id"]: event for event in (registration_a, handoff)
        }
        singleton = CTL.living_mind_work_disposition("LMWORK-0038", context)
        self.assertEqual(singleton["handoff_event_ids"], ["shared-handoff"])
        self.assertEqual(
            singleton["handoff_attribution"],
            {
                "authority": "direct_work_id_or_singleton_session_association_only",
                "direct_work_id_event_ids": [],
                "singleton_session_event_ids": ["shared-handoff"],
            },
        )
        self.assertEqual(
            singleton["ambiguous_session_handoffs"]["event_ids"], []
        )
        self.assertIn(
            "LMWORK-9999",
            singleton["historical_prose_references"]["work_ids"],
        )

        handoff["payload"]["work_id"] = "LMWORK-0038"
        context["events"] = {
            event["id"]: event for event in (registration_a, registration_b, handoff)
        }
        direct = CTL.living_mind_work_disposition("LMWORK-0038", context)
        self.assertEqual(
            direct["handoff_attribution"]["direct_work_id_event_ids"],
            ["shared-handoff"],
        )

    def test_living_mind_patch_parser_fails_closed(self):
        valid = """diff --git a/experiments/lm_core/README.md b/experiments/lm_core/README.md
--- a/experiments/lm_core/README.md
+++ b/experiments/lm_core/README.md
@@ -1 +1 @@
-old
+new
"""
        self.assertEqual(
            CTL.patch_target_paths(valid), ["experiments/lm_core/README.md"]
        )
        attacks = (
            valid.replace("experiments/lm_core/README.md", "../outside"),
            valid + "GIT binary patch\n",
            valid.replace(
                "diff --git a/experiments/lm_core/README.md b/experiments/lm_core/README.md",
                "diff --git a/experiments/lm_core/README.md b/foundationctl",
            ),
            valid + "rename from experiments/lm_core/README.md\n",
            valid.replace("experiments/lm_core/README.md", ".git/config"),
            valid.replace("experiments/lm_core/README.md", "experiments/.git/config"),
        )
        for patch in attacks:
            with self.subTest(patch=patch[:80]), self.assertRaises(CTL.ProgramError):
                CTL.patch_target_paths(patch)
        self.assertTrue(CTL.living_mind_broker_reserved_path("foundationctl"))
        self.assertTrue(CTL.living_mind_broker_reserved_path(
            "experiments/lm_core/command_center/mcp_server.py"
        ))
        self.assertFalse(CTL.living_mind_broker_reserved_path(
            "experiments/lm_core/adapters/body.py"
        ))
        self.assertTrue(CTL.living_mind_worker_reserved_path(
            "program/living_mind/evidence.json"
        ))
        self.assertTrue(CTL.living_mind_worker_reserved_path(
            "program/events/example.json"
        ))
        self.assertFalse(CTL.living_mind_worker_reserved_path(
            "experiments/lm_core/adapters/body.py"
        ))

    def test_living_mind_paths_reject_parent_symlinks_and_case_aliases(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "allowed").mkdir()
            (root / "outside").mkdir()
            (root / "outside" / "secret.txt").write_text("secret\n", encoding="utf-8")
            (root / "allowed" / "link").symlink_to(root / "outside", target_is_directory=True)
            (root / "Case.txt").write_text("case\n", encoding="utf-8")
            with mock.patch.object(CTL, "ROOT", root):
                with self.assertRaisesRegex(CTL.ProgramError, "symlink"):
                    CTL.unaliased_worktree_path("allowed/link/secret.txt")
                with self.assertRaisesRegex(CTL.ProgramError, "case-fold"):
                    CTL.unaliased_worktree_path("case.txt")
                with self.assertRaisesRegex(CTL.ProgramError, "Git administration"):
                    CTL.checked_living_mind_scope("nested/.git/config")

    def test_living_mind_context_file_is_content_addressed(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            payload = {"schema_version": 1, "kind": "living_mind_work_context", "work": {"id": "X"}}
            digest = hashlib.sha256(CTL.stable_json(payload).encode("utf-8")).hexdigest()
            bundle = {**payload, "context_sha256": digest}
            path = home / "contexts" / f"{digest}.json"
            path.parent.mkdir()
            path.write_text(CTL.stable_json(bundle), encoding="utf-8")
            _, loaded = CTL.verified_work_context_file(home, digest)
            self.assertEqual(loaded, bundle)
            bundle["work"]["id"] = "TAMPERED"
            path.write_text(CTL.stable_json(bundle), encoding="utf-8")
            with self.assertRaisesRegex(CTL.ProgramError, "content-address"):
                CTL.verified_work_context_file(home, digest)

    def test_living_mind_legacy_closed_claim_does_not_reopen_unbound_authority(self):
        legacy = {
            "schema_version": 1,
            "id": "legacy-claim",
            "work_id": "LMWORK-0001",
            "question_key": "legacy-question",
            "session_id": "legacy-session",
            "actor": "legacy-actor",
            "provider": "legacy-provider",
            "model": "legacy-model",
            "packet": "LM-CORE-RIG",
            "concurrency_group": "legacy-group",
            "authority_commit": "0" * 40,
            "authority_tree": "1" * 40,
            "registry_sha256": "2" * 64,
            "context_sha256": "3" * 64,
            "idempotency_key": "legacy-key",
            "started_at": "2026-01-01T00:00:00Z",
            "expires_at": "2026-01-01T01:00:00Z",
            "status": "complete",
        }
        self.assertEqual(
            CTL.validate_work_claim(legacy, Path("legacy.json"))["status"],
            "complete",
        )
        legacy["status"] = "active"
        with self.assertRaisesRegex(CTL.ProgramError, "lacks execution binding"):
            CTL.validate_work_claim(legacy, Path("legacy.json"))

    def test_living_mind_interrupted_publish_has_idempotent_trusted_recovery(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp)
            root = base / "repo"
            home = base / "coord"
            (root / "scope").mkdir(parents=True)
            (root / "program/packets").mkdir(parents=True)
            packet_path = root / "program/packets/LM-CORE-RIG.json"
            packet_path.write_text(
                json.dumps({"roles": {"scout": "codex-sol"}}), encoding="utf-8"
            )
            home.mkdir()
            first = root / "scope/first.txt"
            second = root / "scope/second.txt"
            first.write_text("before\n", encoding="utf-8")
            response = {"queue_state": "submitted"}
            recovery_session = {
                "id": "worker-session",
                "packet": "LM-CORE-RIG",
                "mode": "write",
                "worktree": str(root),
                "branch": "codex/test",
                "role": "scout",
                "actor": "codex-sol",
                "status": "active",
                "expires_at": "2099-01-01T00:00:00Z",
                "write_scope": ["scope"],
                "role_scope_exact": False,
            }
            with mock.patch.object(CTL, "ROOT", root), mock.patch.object(
                CTL, "find_session", return_value=(home / "session.json", recovery_session)
            ), mock.patch.object(
                CTL, "packet_path", return_value=packet_path
            ), mock.patch.object(
                CTL, "run_git", return_value="codex/test"
            ), mock.patch.object(CTL, "ensure_session_changes_covered"):
                plan = CTL.recovery_write_plan(
                    home,
                    ((first, "after\n"), (second, "created\n")),
                    response,
                )
                operation = CTL.begin_idempotent_operation(
                    home,
                    "worker-session",
                    "lm-release",
                    "recovery-forward",
                    {"request": "one"},
                    claim_id="claim",
                    packet="LM-CORE-RIG",
                    recovery=plan,
                )
                CTL.atomic_write(first, "after\n")
                recovered = CTL.reconcile_living_mind_operation(
                    home, operation.stem, "worker-session", "roll-forward"
                )
                self.assertEqual(recovered["state"], "complete")
                self.assertEqual(first.read_text(encoding="utf-8"), "after\n")
                self.assertEqual(second.read_text(encoding="utf-8"), "created\n")

                guarded_plan = CTL.recovery_write_plan(
                    home,
                    ((first, "guarded\n"), (second, "guarded\n")),
                    {"guarded": True},
                )
                guarded = CTL.begin_idempotent_operation(
                    home,
                    "worker-session",
                    "lm-release",
                    "recovery-authority",
                    {"request": "guarded"},
                    claim_id="claim",
                    packet="LM-CORE-RIG",
                    recovery=guarded_plan,
                )
                recovery_session["status"] = "complete"
                with self.assertRaisesRegex(CTL.ProgramError, "remain active"):
                    CTL.reconcile_living_mind_operation(
                        home, guarded.stem, "worker-session", "roll-forward"
                    )
                recovery_session["status"] = "active"
                recovery_session["expires_at"] = "2000-01-01T00:00:00Z"
                with self.assertRaisesRegex(CTL.ProgramError, "unexpired"):
                    CTL.reconcile_living_mind_operation(
                        home, guarded.stem, "worker-session", "roll-forward"
                    )
                recovery_session["expires_at"] = "2099-01-01T00:00:00Z"
                other = {
                    "id": "successor",
                    "mode": "write",
                    "worktree": str(root),
                    "write_scope": ["scope"],
                }
                with mock.patch.object(CTL, "active_sessions", return_value=[other]):
                    with self.assertRaisesRegex(CTL.ProgramError, "active writer"):
                        CTL.reconcile_living_mind_operation(
                            home, guarded.stem, "worker-session", "roll-forward"
                        )
                recovered = CTL.reconcile_living_mind_operation(
                    home, guarded.stem, "worker-session", "roll-back"
                )
                self.assertEqual(recovered["state"], "failed")

                uncertain_plan = CTL.recovery_write_plan(
                    home,
                    ((first, "uncertain\n"), (second, "uncertain\n")),
                    {"recovered": True},
                )
                uncertain = CTL.begin_idempotent_operation(
                    home,
                    "worker-session",
                    "lm-release",
                    "recovery-required",
                    {"request": "three"},
                    claim_id="claim",
                    packet="LM-CORE-RIG",
                    recovery=uncertain_plan,
                )
                CTL.atomic_write(first, "uncertain\n")
                CTL.mark_idempotent_operation_recovery_required(
                    uncertain, "simulated incomplete rollback"
                )
                uncertain_record = CTL.read_json(uncertain)
                self.assertEqual(uncertain_record["state"], "running")
                self.assertTrue(uncertain_record["recovery_required"])
                recovered = CTL.reconcile_living_mind_operation(
                    home, uncertain.stem, "worker-session", "roll-forward"
                )
                self.assertEqual(recovered["state"], "complete")
                self.assertEqual(first.read_text(encoding="utf-8"), "uncertain\n")
                self.assertEqual(second.read_text(encoding="utf-8"), "uncertain\n")

                rollback_plan = CTL.recovery_write_plan(
                    home,
                    ((first, "newer\n"), (second, "changed\n")),
                    {"unused": True},
                )
                rollback = CTL.begin_idempotent_operation(
                    home,
                    "worker-session",
                    "lm-patch",
                    "recovery-back",
                    {"request": "two"},
                    claim_id="claim",
                    packet="LM-CORE-RIG",
                    recovery=rollback_plan,
                )
                CTL.atomic_write(first, "newer\n")
                CTL.atomic_write(second, "changed\n")
                recovered = CTL.reconcile_living_mind_operation(
                    home, rollback.stem, "worker-session", "roll-back"
                )
                self.assertEqual(recovered["state"], "failed")
                self.assertEqual(first.read_text(encoding="utf-8"), "uncertain\n")
                self.assertEqual(second.read_text(encoding="utf-8"), "uncertain\n")

    def test_living_mind_mcp_surface_has_no_identity_arguments(self):
        server = ROOT / "experiments/lm_core/command_center/mcp_server.py"
        result = subprocess.run(
            [sys.executable, str(server), "--self-check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        manifest = json.loads(result.stdout)
        self.assertFalse(manifest["identity_arguments_exposed"])
        self.assertFalse(manifest["scientific_execution_enabled"])
        self.assertFalse(manifest["command_execution_enabled"])
        self.assertTrue(manifest["registered_run_request_enabled"])
        self.assertTrue(manifest["formal_candidate_seal_enabled"])
        self.assertFalse(manifest["formal_candidate_execution_enabled"])
        self.assertTrue(manifest["tools_annotated"])
        self.assertEqual(len(manifest["tools"]), 11)
        self.assertRegex(manifest["server_instructions_sha256"], r"^[0-9a-f]{64}$")

        codex_config = (
            ROOT / "experiments/lm_core/command_center/client-config.example.toml"
        ).read_text(encoding="utf-8")
        codex_value = tomllib.loads(codex_config)
        self.assertIn('default_tools_approval_mode = "writes"', codex_config)
        for tool in manifest["tools"]:
            self.assertIn(f'"{tool}"', codex_config)
        self.assertNotIn('"work_register"', codex_config)
        self.assertIn("foundation_mcp_launcher.py", codex_config)
        for binding in (
            "FOUNDATION_MCP_PYTHON_SHA256",
            "FOUNDATION_MCP_LAUNCHER_SHA256",
            "FOUNDATION_MCP_SERVER_SHA256",
            "FOUNDATION_CONTROL_SHA256",
            "FOUNDATION_MCP_LOCK_SHA256",
            "FOUNDATION_GIT_BIN",
            "FOUNDATION_GIT_SHA256",
            "FOUNDATION_RG_BIN",
            "FOUNDATION_RG_SHA256",
            "FOUNDATION_WORKER_MODEL",
            "FOUNDATION_WORKER_EFFORT",
        ):
            self.assertIn(binding, codex_config)

        trusted_mcp_path = (
            ROOT / "experiments/lm_core/command_center/trusted_launcher.py"
        )
        trusted_mcp_source = trusted_mcp_path.read_text(encoding="utf-8")
        trusted_mcp_loader = importlib.machinery.SourceFileLoader(
            "foundation_trusted_mcp_launcher", str(trusted_mcp_path)
        )
        trusted_mcp_spec = importlib.util.spec_from_loader(
            trusted_mcp_loader.name, trusted_mcp_loader
        )
        self.assertIsNotNone(trusted_mcp_spec)
        trusted_mcp = importlib.util.module_from_spec(trusted_mcp_spec)
        trusted_mcp_loader.exec_module(trusted_mcp)
        self.assertIn("os.execve", trusted_mcp_source)

        claude_launcher_path = (
            ROOT / "experiments/lm_core/command_center/trusted_claude_launcher.py"
        )
        claude_loader = importlib.machinery.SourceFileLoader(
            "foundation_trusted_claude_launcher", str(claude_launcher_path)
        )
        claude_spec = importlib.util.spec_from_loader(claude_loader.name, claude_loader)
        self.assertIsNotNone(claude_spec)
        claude_launcher = importlib.util.module_from_spec(claude_spec)
        claude_loader.exec_module(claude_launcher)
        claude_source = claude_launcher_path.read_text(encoding="utf-8")
        self.assertIn('"--print"', claude_source)
        self.assertIn('"--tools", ""', claude_source)
        self.assertIn('"--no-session-persistence"', claude_source)
        self.assertIn('"--model", model', claude_source)
        self.assertIn('"--effort", effort', claude_source)
        self.assertEqual(
            {name.removeprefix("mcp__foundation_living_mind__") for name in claude_launcher.TOOLS},
            set(manifest["tools"]),
        )
        claude_config = json.loads((
            ROOT / "experiments/lm_core/command_center/claude-client-config.example.json"
        ).read_text(encoding="utf-8"))
        codex_environment = set(
            codex_value["mcp_servers"]["foundation_living_mind"]["env"]
        )
        claude_environment = set(
            claude_config["mcpServers"]["foundation_living_mind"]["env"]
        )
        self.assertEqual(set(manifest["launch_environment"]), codex_environment)
        self.assertEqual(codex_environment, claude_environment)
        self.assertEqual(claude_environment, set(trusted_mcp.FORWARDED_ENVIRONMENT))
        self.assertEqual(claude_environment, set(claude_launcher.MCP_ENVIRONMENT))

        with tempfile.TemporaryDirectory() as tmp:
            fence_root = Path(tmp).resolve()
            fence_root.chmod(0o700)
            descriptor = claude_launcher.acquire_execution_fence(
                str(fence_root), "one-execution"
            )
            try:
                with self.assertRaisesRegex(SystemExit, "already owned"):
                    claude_launcher.acquire_execution_fence(
                        str(fence_root), "one-execution"
                    )
            finally:
                fcntl.flock(descriptor, fcntl.LOCK_UN)
                os.close(descriptor)
            replacement = claude_launcher.acquire_execution_fence(
                str(fence_root), "one-execution"
            )
            fcntl.flock(replacement, fcntl.LOCK_UN)
            os.close(replacement)

        runtime_lock = (
            ROOT / "experiments/lm_core/command_center/requirements-mcp.lock"
        ).read_text(encoding="utf-8")
        self.assertIn("mcp==2.0.0", runtime_lock)
        self.assertIn(
            "sha256:1cb4c75d2d2c7b8c1d756355e5d82a39f2822cc7f13e22a2051d7ca3592349d6",
            runtime_lock,
        )

    def test_packet_write_scope_is_narrowing_only(self):
        allowed = ["program", "generated/program_*", "foundationctl"]
        self.assertTrue(CTL.packet_scope_allows("program/claims", allowed))
        self.assertTrue(CTL.packet_scope_allows("generated/program_status.md", allowed))
        self.assertTrue(CTL.packet_scope_allows("foundationctl", allowed))
        self.assertFalse(CTL.packet_scope_allows("generated/registry.yaml", allowed))
        self.assertFalse(CTL.packet_scope_allows("experiments", allowed))

    def test_ci_cert_discovery_ignores_comments(self):
        script = """
        # certs/fake/comment_only.py
        \"$CERT_PYTHON\" certs/real/check.py
        """
        self.assertEqual(CTL.ci_executed_certs(script), {"certs/real/check.py"})

    def test_instrument_regression_cannot_double_as_claim_cert_or_evidence(self):
        path = "certs/n2_strict_minima/test_checker.py"
        self.assertEqual(
            CTL.formalization_machine_check_errors(
                "claim", {"certs": [], "instrument_regressions": [path]}, {path}
            ),
            [],
        )
        errors = CTL.formalization_machine_check_errors(
            "claim", {"certs": [path], "instrument_regressions": [path]}, {path}
        )
        self.assertTrue(any("cannot also be claim certificates" in error for error in errors))
        claims = {
            "REGRESSION-OWNER": {
                "formalization": {"certs": [], "instrument_regressions": [path]},
                "evidence": [],
            },
            "COSTUME-CLAIM": {
                "formalization": {"certs": []},
                "evidence": [{"kind": "costume", "path": path, "status": "verified"}],
            },
        }
        errors = CTL.instrument_evidence_overlap_errors(claims)
        self.assertTrue(any("cannot also be claim evidence" in error for error in errors))

    def test_typed_prerequisite_requires_exact_outcome(self):
        packet = {
            "prerequisites": [
                {"packet": "UPSTREAM", "acceptable_stages": ["void"]}
            ]
        }
        self.assertTrue(CTL.prerequisites_satisfied(packet, {"UPSTREAM": {"stage": "void"}}))
        self.assertFalse(CTL.prerequisites_satisfied(packet, {"UPSTREAM": {"stage": "complete"}}))

    def test_lifecycle_gate_role_and_exact_review_receipts(self):
        policy = {
            "transition_artifact_requirements": {
                "building->ready_to_fire": {
                    "statuses": ["verified"],
                    "gate_roles": ["built_candidate"],
                    "minimum": 1,
                    "review_bound": True,
                }
            }
        }
        artifact = {
            "kind": "software",
            "path": "foundationctl",
            "status": "verified",
            "gate_role": "built_candidate",
            "receipt_event_id": "receipt-1",
        }
        evidence = {"payload": {"artifact_receipt_ids": ["receipt-1"]}}
        self.assertEqual(
            CTL.transition_artifact_errors(
                {"artifacts": [artifact]}, "building->ready_to_fire", evidence, policy
            ),
            [],
        )
        wrong_role = dict(artifact, gate_role="freeze_candidate")
        errors = CTL.transition_artifact_errors(
            {"artifacts": [wrong_role]}, "building->ready_to_fire", evidence, policy
        )
        self.assertIn("requires at least 1", errors[0])
        extra = {"payload": {"artifact_receipt_ids": ["receipt-1", "unreviewed"]}}
        errors = CTL.transition_artifact_errors(
            {"artifacts": [artifact]}, "building->ready_to_fire", extra, policy
        )
        self.assertIn("extra=['unreviewed']", errors[0])

    def test_review_bound_rotation_is_causal_exact_and_replay_checked(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        transition_id = (
            "20260712T002227Z-LM-SEMANTIC-EAR-MOUTH-transition-14904bbb6d6f"
        )
        transition = copy.deepcopy(context["events"][transition_id])
        packet = CTL.committed_packet_record(
            transition["commit"], "LM-SEMANTIC-EAR-MOUTH"
        )
        self.assertIsNotNone(packet)
        packet = copy.deepcopy(packet)
        v13_receipts = [
            "20260711T183051Z-LM-SEMANTIC-EAR-MOUTH-artifact-f7a6197880d8",
            "20260711T183052Z-LM-SEMANTIC-EAR-MOUTH-artifact-3dde8c41ea01",
        ]
        v14_receipts = [
            "20260711T221147Z-LM-SEMANTIC-EAR-MOUTH-artifact-56b3d97de614",
            "20260711T221152Z-LM-SEMANTIC-EAR-MOUTH-artifact-d1116e7a75f8",
        ]
        evidence = context["events"][transition["payload"]["evidence_event_id"]]
        rotated, accepted, updates, rotation_errors = CTL.review_bound_artifact_rotation(
            packet,
            "proposed->frozen",
            evidence,
            context["policy"],
            context["events"],
            candidate_commit=transition["commit"],
        )
        self.assertEqual(rotation_errors, [])
        self.assertEqual(accepted, v14_receipts)
        by_receipt = {
            artifact["receipt_event_id"]: artifact
            for artifact in rotated["artifacts"]
            if artifact.get("receipt_event_id")
        }
        self.assertTrue(all(by_receipt[item]["status"] == "superseded" for item in v13_receipts))
        self.assertTrue(all(by_receipt[item]["status"] == "frozen" for item in v14_receipts))

        self.assertEqual(transition["payload"]["artifact_receipt_ids"], accepted)
        self.assertEqual(transition["payload"]["artifact_status_updates"], updates)
        self.assertEqual(
            CTL.review_bound_transition_artifact_errors(
                rotated,
                "proposed->frozen",
                evidence,
                transition,
                context["policy"],
                context["events"],
            ),
            [],
        )

        omitted = copy.deepcopy(transition)
        omitted["payload"]["artifact_receipt_ids"] = accepted[:-1]
        omitted_errors = CTL.review_bound_transition_artifact_errors(
            rotated, "proposed->frozen", evidence, omitted, context["policy"], context["events"]
        )
        self.assertTrue(any("snapshot differs" in error for error in omitted_errors), omitted_errors)
        extra = copy.deepcopy(transition)
        extra["payload"]["artifact_receipt_ids"] = accepted + [v13_receipts[0]]
        extra_errors = CTL.review_bound_transition_artifact_errors(
            rotated, "proposed->frozen", evidence, extra, context["policy"], context["events"]
        )
        self.assertTrue(any("snapshot differs" in error for error in extra_errors), extra_errors)
        update_tamper = copy.deepcopy(transition)
        update_tamper["payload"]["artifact_status_updates"][0]["to_status"] = "verified"
        update_errors = CTL.review_bound_transition_artifact_errors(
            rotated,
            "proposed->frozen",
            evidence,
            update_tamper,
            context["policy"],
            context["events"],
        )
        self.assertTrue(any("status snapshot differs" in error for error in update_errors), update_errors)

        wrong_role = copy.deepcopy(packet)
        next(
            item for item in wrong_role["artifacts"]
            if item.get("receipt_event_id") == v14_receipts[0]
        )["gate_role"] = "built_candidate"
        self.assertTrue(any(
            "wrong gate role" in error
            for error in CTL.review_bound_artifact_rotation(
                wrong_role,
                "proposed->frozen",
                evidence,
                context["policy"],
                context["events"],
                candidate_commit=transition["commit"],
            )[3]
        ))
        wrong_live_role = copy.deepcopy(rotated)
        next(
            item for item in wrong_live_role["artifacts"]
            if item.get("receipt_event_id") == v14_receipts[0]
        )["gate_role"] = "built_candidate"
        wrong_live_errors = CTL.review_bound_transition_artifact_errors(
            wrong_live_role,
            "proposed->frozen",
            evidence,
            transition,
            context["policy"],
            context["events"],
        )
        self.assertTrue(any("gate role drift" in error for error in wrong_live_errors))

        incomplete_evidence = {
            "payload": {"artifact_receipt_ids": [v14_receipts[0]]}
        }
        incomplete_errors = CTL.review_bound_artifact_rotation(
            packet,
            "proposed->frozen",
            incomplete_evidence,
            context["policy"],
            context["events"],
            candidate_commit=transition["commit"],
        )[3]
        self.assertTrue(any("causal candidate cohort" in error for error in incomplete_errors))
        mixed_generation_evidence = {
            "payload": {"artifact_receipt_ids": v13_receipts + v14_receipts}
        }
        mixed_errors = CTL.review_bound_artifact_rotation(
            packet,
            "proposed->frozen",
            mixed_generation_evidence,
            context["policy"],
            context["events"],
            candidate_commit=transition["commit"],
        )[3]
        self.assertTrue(any("exactly one receipt-introduction cohort" in error for error in mixed_errors))
        prepromoted_packet = copy.deepcopy(packet)
        next(
            item for item in prepromoted_packet["artifacts"]
            if item.get("receipt_event_id") == v14_receipts[0]
        )["status"] = "frozen"
        prepromoted_errors = CTL.review_bound_artifact_rotation(
            prepromoted_packet,
            "proposed->frozen",
            evidence,
            context["policy"],
            context["events"],
            candidate_commit=transition["commit"],
        )[3]
        self.assertTrue(any("unauthorized candidate status" in error for error in prepromoted_errors))

        kind_policy = copy.deepcopy(context["policy"])
        kind_policy["transition_artifact_requirements"]["proposed->frozen"]["kinds"] = [
            "fresh-prereg-v1.4"
        ]
        kind_rotated, _, _, kind_errors = CTL.review_bound_artifact_rotation(
            packet,
            "proposed->frozen",
            incomplete_evidence,
            kind_policy,
            context["events"],
            candidate_commit=transition["commit"],
        )
        self.assertEqual(kind_errors, [])
        fixture = next(
            item for item in kind_rotated["artifacts"]
            if item.get("receipt_event_id") == v14_receipts[1]
        )
        self.assertEqual(fixture["status"], "present")

        uncommitted_receipt_events = copy.deepcopy(context["events"])
        uncommitted_receipt_events[v14_receipts[0]].pop("_path", None)
        uncommitted_errors = CTL.review_bound_artifact_rotation(
            packet,
            "proposed->frozen",
            evidence,
            context["policy"],
            uncommitted_receipt_events,
            candidate_commit=transition["commit"],
        )[3]
        self.assertTrue(any("has no committed introduction" in error for error in uncommitted_errors))
        real_event_intro = CTL.event_intro_commit
        with mock.patch.object(
            CTL,
            "event_intro_commit",
            side_effect=lambda event: (
                CTL.run_git("rev-parse", "HEAD")
                if event and event.get("id") == v14_receipts[0]
                else real_event_intro(event)
            ),
        ):
            later_receipt_errors = CTL.review_bound_artifact_rotation(
                packet,
                "proposed->frozen",
                evidence,
                context["policy"],
                context["events"],
                candidate_commit=CTL.ARTIFACT_STATE_ANCHOR_COMMIT,
            )[3]
        self.assertTrue(
            any("is not an ancestor of candidate" in error for error in later_receipt_errors)
        )
        nonmatching_events = copy.deepcopy(context["events"])
        nonmatching_events[v14_receipts[0]] = copy.deepcopy(
            context["events"][v14_receipts[1]]
        )
        nonmatching_errors = CTL.review_bound_artifact_rotation(
            packet,
            "proposed->frozen",
            evidence,
            context["policy"],
            nonmatching_events,
            candidate_commit=transition["commit"],
        )[3]
        self.assertTrue(any("unknown or wrong artifact receipt" in error for error in nonmatching_errors))

        missing = copy.deepcopy(rotated)
        missing["artifacts"] = [
            item for item in missing["artifacts"]
            if item.get("receipt_event_id") != v14_receipts[0]
        ]
        missing_errors = CTL.review_bound_transition_artifact_errors(
            missing,
            "proposed->frozen",
            evidence,
            transition,
            context["policy"],
            context["events"],
        )
        self.assertTrue(any("absent from current packet" in error for error in missing_errors), missing_errors)
        drift = copy.deepcopy(rotated)
        next(
            item for item in drift["artifacts"]
            if item.get("receipt_event_id") == v14_receipts[0]
        )["sha256"] = "0" * 64
        drift_errors = CTL.review_bound_transition_artifact_errors(
            drift,
            "proposed->frozen",
            evidence,
            transition,
            context["policy"],
            context["events"],
        )
        self.assertTrue(any("sha256 mismatch" in error for error in drift_errors), drift_errors)

        replay_packet = copy.deepcopy(context["packets"][packet["id"]])
        self.assertEqual(
            CTL.artifact_status_replay_errors(replay_packet, context["events"]), []
        )
        next(
            item for item in replay_packet["artifacts"]
            if item.get("receipt_event_id") == v14_receipts[0]
        )["status"] = "present"
        replay_errors = CTL.artifact_status_replay_errors(
            replay_packet, context["events"]
        )
        self.assertTrue(any("differs from immutable transition tail" in error for error in replay_errors))

        wrong_predecessor = copy.deepcopy(transition)
        wrong_predecessor["payload"]["from"] = "building"
        predecessor_errors = CTL.review_bound_transition_artifact_errors(
            rotated,
            "proposed->frozen",
            evidence,
            wrong_predecessor,
            context["policy"],
            context["events"],
        )
        self.assertTrue(any("committed predecessor stage" in error for error in predecessor_errors))
        wrong_prefix_packet = copy.deepcopy(rotated)
        wrong_prefix_packet["history"][0]["reason"] += " tampered"
        prefix_errors = CTL.review_bound_transition_artifact_errors(
            wrong_prefix_packet,
            "proposed->frozen",
            evidence,
            transition,
            context["policy"],
            context["events"],
            history_index=len(wrong_prefix_packet["history"]),
        )
        self.assertTrue(any("exact current history prefix" in error for error in prefix_errors))

    def test_unreviewed_receipt_status_cannot_be_hand_promoted(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        packet = copy.deepcopy(context["packets"]["LM-SEMANTIC-EAR-MOUTH"])
        receipt_id = "20260713T163001Z-LM-SEMANTIC-EAR-MOUTH-artifact-60fb2eae0f57"
        artifact = next(
            item for item in packet["artifacts"]
            if item.get("receipt_event_id") == receipt_id
        )
        immutable_status = artifact["status"]
        artifact["status"] = "present" if immutable_status != "present" else "frozen"
        errors, _, _ = CTL.validate_program(
            strict=True, packet_overrides={packet["id"]: packet}
        )
        self.assertTrue(
            any(
                f"differs from immutable transition tail '{immutable_status}'" in error
                for error in errors
            ),
            errors,
        )

    def test_policy_cannot_postpone_compiled_causal_boundaries(self):
        real_read_json = CTL.read_json
        for field, forged in (
            ("event_sourcing_cutover", "2099-01-01T00:00:00Z"),
            ("enforcement_cutover", "2099-01-01T00:00:00Z"),
            ("artifact_transition_snapshot_cutover", "2099-01-01T00:00:00Z"),
            ("artifact_status_baseline_commit", CTL.run_git("rev-parse", "HEAD")),
        ):
            policy = copy.deepcopy(real_read_json(CTL.POLICY_PATH))
            policy[field] = forged

            def read_with_forged_policy(path, *, _policy=policy):
                return _policy if path == CTL.POLICY_PATH else real_read_json(path)

            with mock.patch.object(CTL, "read_json", side_effect=read_with_forged_policy):
                errors, _, _ = CTL.validate_program(strict=True)
            self.assertTrue(
                any(f"policy {field} cannot relax" in error for error in errors),
                (field, errors),
            )

    def test_handoff_role_is_audit_metadata_not_packet_authority(self):
        target_ids = {
            "20260827T163009Z-LM-CORE-RIG-handoff-6b834a6ccb6e",
            "20260827T170901Z-LM-CORE-RIG-handoff-4d5b78b7214d",
        }
        original = CTL.packet_record_for_event_role

        def reject_handoff_role_lookup(event, current_packet=None):
            if event.get("id") in target_ids:
                raise AssertionError("handoff role metadata entered authority lookup")
            return original(event, current_packet)

        with mock.patch.object(
            CTL,
            "packet_record_for_event_role",
            side_effect=reject_handoff_role_lookup,
        ):
            errors, warnings, context = CTL.validate_program(strict=True)

        self.assertEqual((errors, warnings), ([], []))
        self.assertTrue(target_ids.issubset(context["events"]))
        for event_id in target_ids:
            event = context["events"][event_id]
            self.assertEqual(event["kind"], "handoff")
            packet = original(event)
            self.assertIsNotNone(packet)
            self.assertNotEqual(
                packet.get("roles", {}).get(event["payload"]["role"]),
                event["actor"],
            )

    def test_handoff_audit_records_still_require_session_shape(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        event_id = "20260827T163009Z-LM-CORE-RIG-handoff-6b834a6ccb6e"
        malformed = copy.deepcopy(context["events"][event_id])
        del malformed["payload"]["session"]
        errors, _, _ = CTL.validate_program(
            strict=True,
            event_overrides={event_id: malformed},
        )
        self.assertTrue(
            any("every non-legacy event requires a bound session id" in error for error in errors),
            errors,
        )

    def test_handoff_quarantine_policy_is_inert_audit_annotation(self):
        real_read_json = CTL.read_json
        base_errors, base_warnings, base_context = CTL.validate_program(strict=True)
        self.assertEqual((base_errors, base_warnings), ([], []))
        self.assertNotIn("non_authoritative_handoff_ids", base_context)

        def authority_projection(context):
            work_ids = CTL.living_mind_work_index(
                context["living_mind_work_registry"]
            )
            return {
                "claims": context["claims"],
                "packet_stages_and_roles": {
                    packet_id: (packet.get("stage"), packet.get("roles"))
                    for packet_id, packet in context["packets"].items()
                },
                "capability_paths": context["architecture"]["capability_paths"],
                "capability_profiles": context["architecture"]["capability_profiles"],
                "work_dispositions": {
                    work_id: CTL.living_mind_work_disposition(work_id, context)
                    for work_id in work_ids
                },
                "rendered_views": CTL.generated_program_view_contents(context),
            }

        expected = authority_projection(base_context)
        for annotation in (None, "legacy prose", {"missing-event": {"wrong": True}}):
            policy = copy.deepcopy(base_context["policy"])
            if annotation is None:
                policy.pop("non_authoritative_handoff_quarantine", None)
            else:
                policy["non_authoritative_handoff_quarantine"] = annotation

            def read_with_audit_annotation(path, *, _policy=policy):
                return _policy if path == CTL.POLICY_PATH else real_read_json(path)

            with mock.patch.object(
                CTL, "read_json", side_effect=read_with_audit_annotation
            ):
                errors, warnings, context = CTL.validate_program(strict=True)
            self.assertEqual((errors, warnings), (base_errors, base_warnings))
            self.assertEqual(authority_projection(context), expected)

    def test_router_recovery_ignores_legacy_quarantine_annotation(self):
        router_bytes = b"exact router bytes\n"
        router_sha256 = hashlib.sha256(router_bytes).hexdigest()
        router_blob = "1" * 40
        activation_sha256 = "2" * 64
        certificate = {"object_sha256": activation_sha256}

        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "foundationctl").write_bytes(router_bytes)
            base_recovery = {
                "activation_object_sha256": activation_sha256,
                "command_router": {
                    "bytes": len(router_bytes),
                    "git_blob": router_blob,
                    "path": "foundationctl",
                    "sha256": router_sha256,
                },
                "effect": CTL.COMMAND_ROUTER_RECOVERY_EFFECT,
                "quarantine_event_ids": ["historical-audit-row"],
                "reason": "exact router recovery",
            }
            for annotation in (["historical-audit-row"], "wrong", None):
                recovery = copy.deepcopy(base_recovery)
                if annotation is None:
                    del recovery["quarantine_event_ids"]
                else:
                    recovery["quarantine_event_ids"] = annotation
                policy = {"command_router_activation_recovery": recovery}
                work_objects = SimpleNamespace(
                    _validate_blob_binding=lambda *_args, **_kwargs: None,
                    load_activation=lambda _root: certificate,
                )

                def read_recovery_inputs(path, *, _policy=policy):
                    return _policy if path == CTL.POLICY_PATH else certificate

                with mock.patch.object(CTL, "ROOT", root), mock.patch.object(
                    CTL, "read_json", side_effect=read_recovery_inputs
                ), mock.patch.object(
                    CTL, "run_git", return_value=router_blob
                ), mock.patch.object(
                    CTL, "validate_program", return_value=([], [], {})
                ), mock.patch.object(
                    CTL, "_WORK_OBJECTS_MODULE", work_objects
                ):
                    recovered = CTL.command_router_activation_recovery(
                        CTL.V2WorkObjectError(
                            "activation-bound authority file drifted: foundationctl"
                        )
                    )
                self.assertEqual(recovered, certificate)

    def test_command_router_activation_recovery_is_not_a_general_bypass(self):
        self.assertIsNone(
            CTL.command_router_activation_recovery(
                CTL.V2WorkObjectError("activation-bound authority file drifted: another-file")
            )
        )

    def test_command_router_activation_recovery_rejects_identity_drift(self):
        policy = copy.deepcopy(CTL.read_json(CTL.POLICY_PATH))
        policy["command_router_activation_recovery"]["command_router"]["sha256"] = "0" * 64
        original_read_json = CTL.read_json

        def read_wrong_recovery(path):
            return policy if path == CTL.POLICY_PATH else original_read_json(path)

        with mock.patch.object(CTL, "read_json", side_effect=read_wrong_recovery):
            self.assertIsNone(
                CTL.command_router_activation_recovery(
                    CTL.V2WorkObjectError(
                        "activation-bound authority file drifted: foundationctl"
                    )
                )
            )

    def test_post_anchor_event_cannot_backdate_out_of_enforcement(self):
        event = {
            "at": "2000-01-01T00:00:00Z",
            "commit": "5151bdef3b4a14251a41b0991d233dae37e8bac7",
        }
        self.assertTrue(
            CTL.durable_event_enforcement_applies(
                event, {"enforcement_cutover": "2099-01-01T00:00:00Z"}
            )
        )

    def test_packet_registration_cannot_cite_future_receipt(self):
        head = CTL.run_git("rev-parse", "HEAD")
        receipt_id = "future-receipt"
        artifact = {
            "kind": "fixture",
            "path": "AGENT.md",
            "repo": "foundation",
            "status": "present",
            "sha256": CTL.sha256_file(CTL.ROOT / "AGENT.md"),
            "bytes": (CTL.ROOT / "AGENT.md").stat().st_size,
            "commit": head,
            "receipt_event_id": receipt_id,
            "gate_role": "freeze_candidate",
        }
        receipt = {
            "id": receipt_id,
            "kind": "artifact",
            "packet": "TEST-PACKET",
            "at": "2026-07-11T23:00:00Z",
            "commit": head,
            "payload": {
                "kind": "fixture",
                "path": "AGENT.md",
                "repo": "foundation",
                "sha256": artifact["sha256"],
                "bytes": artifact["bytes"],
            },
        }
        packet = {"id": "TEST-PACKET", "artifacts": [artifact], "history": []}
        with (
            mock.patch.object(
                CTL,
                "packet_artifact_initial_records_at",
                return_value={receipt_id: (head, copy.deepcopy(artifact))},
            ),
            mock.patch.object(CTL, "event_intro_commit", return_value="future-intro"),
            mock.patch.object(CTL, "commit_is_ancestor", return_value=False),
        ):
            errors = CTL.artifact_status_replay_errors(
                packet, {receipt_id: receipt}
            )
        self.assertTrue(
            any("not an ancestor of its first packet registration" in error for error in errors),
            errors,
        )

    def test_historical_v13_freeze_does_not_depend_on_live_statuses(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        packet = copy.deepcopy(context["packets"]["LM-SEMANTIC-EAR-MOUTH"])
        transition_id = "20260711T184732Z-LM-SEMANTIC-EAR-MOUTH-transition-e6bcb9f36963"
        transition = context["events"][transition_id]
        evidence = context["events"][transition["payload"]["evidence_event_id"]]
        reviewed = set(evidence["payload"]["artifact_receipt_ids"])
        for artifact in packet["artifacts"]:
            if artifact.get("receipt_event_id") in reviewed:
                artifact["status"] = "superseded"
        self.assertEqual(
            CTL.review_bound_transition_artifact_errors(
                packet,
                "proposed->frozen",
                evidence,
                transition,
                context["policy"],
                context["events"],
            ),
            [],
        )

    def test_committed_bytes_are_the_artifact_identity(self):
        head = CTL.run_git("rev-parse", "HEAD")
        committed = CTL.committed_file_bytes(head, "AGENT.md")
        self.assertIsNotNone(committed)
        self.assertEqual(committed, (ROOT / "AGENT.md").read_bytes())

    def test_parent_mine_root_is_worktree_stable(self):
        self.assertEqual(CTL.primary_worktree_root(), CTL.git_common_dir().parent)
        self.assertEqual(CTL.parent_mine_root(), CTL.primary_worktree_root().parent)

    def test_expired_sessions_are_reaped(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            path = home / "sessions" / "expired.json"
            path.parent.mkdir(parents=True)
            path.write_text(
                json.dumps(
                    {
                        "schema_version": 1,
                        "id": "expired",
                        "actor": "test",
                        "provider": "other",
                        "model": "test",
                        "packet": "OPS-CONTROL-PLANE",
                        "role": "auditor",
                        "mode": "read",
                        "write_scope": [],
                        "branch": "test",
                        "worktree": str(ROOT),
                        "base_commit": "0" * 40,
                        "started_at": "1999-01-01T00:00:00Z",
                        "status": "active",
                        "expires_at": "2000-01-01T00:00:00Z",
                        "recovery_note": "",
                    }
                ),
                encoding="utf-8",
            )
            self.assertEqual(CTL.active_sessions(home), [])
            saved = json.loads(path.read_text(encoding="utf-8"))
            self.assertEqual(saved["status"], "expired")

    def test_atomic_write_never_leaves_partial_temp(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "nested" / "record.json"
            CTL.atomic_write(path, "{\"ok\": true}\n")
            self.assertEqual(path.read_text(encoding="utf-8"), "{\"ok\": true}\n")
            self.assertEqual(list(path.parent.glob(".record.json.*")), [])

    def test_atomic_write_group_rolls_back_partial_publish(self):
        with tempfile.TemporaryDirectory() as tmp:
            parent = Path(tmp)
            existing = parent / "existing.txt"
            new = parent / "new.txt"
            existing.write_text("before\n", encoding="utf-8")
            real_replace = os.replace

            def fail_new_destination(source, destination):
                if Path(destination) == new:
                    raise OSError("injected replacement failure")
                return real_replace(source, destination)

            with mock.patch.object(CTL.os, "replace", side_effect=fail_new_destination):
                with self.assertRaises(OSError):
                    CTL.atomic_write_group(
                        ((existing, "after\n"), (new, "created\n"))
                    )
            self.assertEqual(existing.read_text(encoding="utf-8"), "before\n")
            self.assertFalse(new.exists())
            self.assertEqual(list(parent.glob(".*.*")), [])

    def test_malformed_session_fails_closed(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            path = home / "sessions" / "broken.json"
            path.parent.mkdir(parents=True)
            path.write_text("{not-json", encoding="utf-8")
            with self.assertRaises(CTL.ProgramError):
                CTL.active_sessions(home)

    def test_event_content_hash_detects_edits(self):
        event = {
            "schema_version": 1,
            "kind": "decision",
            "packet": "OPS-CONTROL-PLANE",
            "actor": "tester",
            "at": "2026-07-11T00:00:00Z",
            "commit": "0" * 40,
            "branch": "test",
            "payload": {"decision": "hold"},
        }
        digest = CTL.event_content_sha256(event)
        event["content_sha256"] = digest
        event["id"] = f"event-{digest[:12]}"
        self.assertEqual(CTL.event_content_sha256(event), digest)
        event["payload"]["decision"] = "fire"
        self.assertNotEqual(CTL.event_content_sha256(event), digest)

    def test_event_introduction_bytes_and_candidate_ancestry_are_immutable(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        event = next(
            copy.deepcopy(item)
            for item in context["events"].values()
            if CTL.event_intro_commit(item) == CTL.ARTIFACT_STATE_ANCHOR_COMMIT
        )
        label = event["_path"]
        event["payload"]["summary"] = "mined-prefix mutation still forbidden"
        byte_errors = CTL.event_introduction_integrity_errors(event, label)
        self.assertTrue(any("event bytes differ" in error for error in byte_errors))

        event["commit"] = "ae13f42086d535d2f4704967f00a41be01702467"
        with mock.patch.object(
            CTL, "event_intro_commit", return_value=CTL.run_git("rev-parse", "HEAD")
        ):
            causal_errors = CTL.event_introduction_integrity_errors(event, label)
        self.assertTrue(
            any("not an ancestor of event introduction" in error for error in causal_errors)
        )

    def test_superseded_artifact_receipt_uses_historical_blob_not_live_path(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        receipt_id = "20260711T211715Z-LM-SEMANTIC-EAR-MOUTH-artifact-c361f9e281b4"
        event = copy.deepcopy(context["events"][receipt_id])
        with mock.patch.object(
            CTL, "sha256_file", side_effect=AssertionError("must not read live superseded path")
        ):
            self.assertEqual(CTL.artifact_event_blob_errors(event, event["_path"]), [])
        event["payload"]["sha256"] = "0" * 64
        self.assertTrue(any(
            "claimed commit blob" in error
            for error in CTL.artifact_event_blob_errors(event, event["_path"])
        ))

    def test_historical_review_selection_excludes_future_commits(self):
        spec = {"kind": "referee", "review_kind": ["prereg"]}
        old_pass = {
            "id": "review-old",
            "kind": "referee",
            "packet": "PACKET",
            "actor": "referee",
            "at": "2026-07-11T10:00:00Z",
            "payload": {"role": "referee", "review_kind": "prereg", "verdict": "PASS"},
        }
        transition = {
            "id": "transition-old",
            "kind": "transition",
            "packet": "PACKET",
            "actor": "referee",
            "at": "2026-07-11T10:01:00Z",
            "commit": "c1",
            "payload": {},
        }
        # It lies about its clock, but its Git introduction is later than the
        # transition. Timestamp-only selection would retroactively pick it.
        future_fatal = {
            "id": "review-future",
            "kind": "referee",
            "packet": "PACKET",
            "actor": "referee",
            "at": "2000-01-01T00:00:00Z",
            "payload": {"role": "referee", "review_kind": "prereg", "verdict": "FATAL"},
        }
        intros = {
            "review-old": "c1",
            "transition-old": "c2",
            "review-future": "c3",
        }
        ancestors = {("c1", "c1"), ("c2", "c2"), ("c3", "c3"), ("c1", "c2"),
                     ("c1", "c3"), ("c2", "c3")}
        with (
            mock.patch.object(CTL, "event_intro_commit", side_effect=lambda event: intros[event["id"]]),
            mock.patch.object(CTL, "commit_is_ancestor", side_effect=lambda left, right: (left, right) in ancestors),
        ):
            selected = CTL.matching_transition_evidence(
                {"old": old_pass, "future": future_fatal},
                "PACKET", "referee", "referee", spec,
                historical_transition=transition,
            )
            self.assertIs(selected, old_pass)
            error = CTL.historical_evidence_availability_error(future_fatal, transition)
            self.assertIn("is not an ancestor", error or "")

    def test_review_after_transition_introduction_cannot_rewrite_fatal_history(self):
        spec = {"kind": "referee", "review_kind": ["prereg"]}
        lawful_fatal = {
            "id": "review-fatal",
            "kind": "referee",
            "packet": "PACKET",
            "actor": "referee",
            "at": "2026-07-11T10:00:00Z",
            "payload": {
                "role": "referee",
                "review_kind": "prereg",
                "verdict": "FATAL",
            },
        }
        future_pass = copy.deepcopy(lawful_fatal)
        # Even a forged old clock cannot make a post-candidate review available.
        future_pass.update(id="review-pass", at="2000-01-01T00:00:00Z")
        future_pass["payload"] = dict(lawful_fatal["payload"], verdict="PASS")
        transition = {
            "id": "transition-blocked",
            "kind": "transition",
            "packet": "PACKET",
            "actor": "referee",
            "at": "2026-07-11T10:01:00Z",
            "commit": "candidate",
            "payload": {"from": "proposed", "to": "referee_blocked"},
        }
        intros = {
            "review-fatal": "fatal-intro",
            "review-pass": "future-intro",
            "transition-blocked": "transition-intro",
        }
        chain = ["fatal-intro", "candidate", "transition-intro", "future-intro"]
        ancestors = {
            (left, right)
            for left_index, left in enumerate(chain)
            for right in chain[left_index:]
        }
        with (
            mock.patch.object(
                CTL,
                "event_intro_commit",
                side_effect=lambda event: intros[event["id"]],
            ),
            mock.patch.object(
                CTL,
                "commit_is_ancestor",
                side_effect=lambda left, right: (left, right) in ancestors,
            ),
        ):
            selected = CTL.matching_transition_evidence(
                {"fatal": lawful_fatal, "pass": future_pass},
                "PACKET",
                "referee",
                "referee",
                spec,
                historical_transition=transition,
            )
            self.assertIs(selected, lawful_fatal)
            error = CTL.historical_evidence_availability_error(
                future_pass, transition
            )
            self.assertIn("transition introduction", error or "")

    def test_review_introduced_between_candidate_and_transition_is_available(self):
        spec = {"kind": "referee", "review_kind": ["software"]}
        review = {
            "id": "review-between",
            "kind": "referee",
            "packet": "OPS-DOMAIN-ROLE-SCOPE",
            "actor": "fresh-domain-scope-referee",
            "at": "2026-07-17T20:00:00Z",
            "payload": {
                "role": "referee",
                "review_kind": "software",
                "verdict": "PASS",
            },
        }
        future_ordered = copy.deepcopy(review)
        future_ordered.update(id="review-orders-after", at="2026-07-17T20:02:00Z")
        transition = {
            "id": "transition-after-review",
            "kind": "transition",
            "packet": "OPS-DOMAIN-ROLE-SCOPE",
            "actor": "fresh-domain-scope-referee",
            "at": "2026-07-17T20:01:00Z",
            "commit": "062dae64",
            "payload": {"from": "proposed", "to": "referee_blocked"},
        }
        intros = {
            "review-between": "42f0f1c7",
            "review-orders-after": "42f0f1c7",
            "transition-after-review": "5a8d1a24",
        }
        ancestors = {
            ("062dae64", "062dae64"),
            ("42f0f1c7", "42f0f1c7"),
            ("5a8d1a24", "5a8d1a24"),
            ("062dae64", "42f0f1c7"),
            ("062dae64", "5a8d1a24"),
            ("42f0f1c7", "5a8d1a24"),
        }
        with (
            mock.patch.object(
                CTL,
                "event_intro_commit",
                side_effect=lambda event: intros[event["id"]],
            ),
            mock.patch.object(
                CTL,
                "commit_is_ancestor",
                side_effect=lambda left, right: (left, right) in ancestors,
            ),
        ):
            self.assertFalse(CTL.commit_is_ancestor("42f0f1c7", "062dae64"))
            selected = CTL.matching_transition_evidence(
                {"accepted": review, "future": future_ordered},
                "OPS-DOMAIN-ROLE-SCOPE",
                "fresh-domain-scope-referee",
                "referee",
                spec,
                historical_transition=transition,
            )
            self.assertIs(selected, review)
            self.assertIsNone(
                CTL.historical_evidence_availability_error(review, transition)
            )
            self.assertIn(
                "orders after transition",
                CTL.historical_evidence_availability_error(
                    future_ordered, transition
                ) or "",
            )

    def test_future_review_cannot_justify_an_earlier_transition(self):
        base_errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(base_errors, [])
        packet = context["packets"]["LM-SEMANTIC-EAR-MOUTH"]
        transition_id = packet["history"][1]["event_id"]
        transition = copy.deepcopy(context["events"][transition_id])
        future_reviews = [
            event
            for event in context["events"].values()
            if event.get("packet") == packet["id"]
            and event.get("kind") == "referee"
            and CTL.historical_evidence_availability_error(event, transition) is not None
        ]
        self.assertTrue(future_reviews)
        transition["payload"]["evidence_event_id"] = future_reviews[-1]["id"]
        errors, _, _ = CTL.validate_program(
            strict=True,
            event_overrides={transition_id: transition},
        )
        self.assertTrue(
            any("review is not causally available to transition" in error for error in errors),
            errors,
        )

    def test_later_causal_fatal_dominates_even_when_backdated(self):
        spec = {"kind": "referee", "review_kind": ["prereg"]}
        old_pass = {
            "id": "review-pass",
            "kind": "referee",
            "packet": "PACKET",
            "actor": "referee",
            "at": "2099-01-01T00:00:00Z",
            "payload": {"role": "referee", "review_kind": "prereg", "verdict": "PASS"},
        }
        later_fatal = {
            "id": "review-fatal",
            "kind": "referee",
            "packet": "PACKET",
            "actor": "referee",
            "at": "2000-01-01T00:00:00Z",
            "payload": {"role": "referee", "review_kind": "prereg", "verdict": "FATAL"},
        }
        later_transition = {
            "id": "transition-later",
            "at": "2026-07-11T12:00:00Z",
            "commit": "c2",
        }
        intros = {"review-pass": "c1", "review-fatal": "c2", "transition-later": "c3"}
        ancestors = {
            ("c1", "c1"), ("c2", "c2"), ("c3", "c3"),
            ("c1", "c2"), ("c1", "c3"), ("c2", "c3"),
        }
        with (
            mock.patch.object(CTL, "event_intro_commit", side_effect=lambda event: intros[event["id"]]),
            mock.patch.object(CTL, "commit_is_ancestor", side_effect=lambda left, right: (left, right) in ancestors),
        ):
            selected = CTL.matching_transition_evidence(
                {"pass": old_pass, "fatal": later_fatal},
                "PACKET", "referee", "referee", spec,
                historical_transition=later_transition,
            )
            self.assertIs(selected, later_fatal)

    def test_live_selection_uses_git_order_then_current_session_transaction(self):
        committed_pass = {
            "id": "committed-pass",
            "at": "2099-01-01T00:00:00Z",
            "payload": {"session": "old", "verdict": "PASS"},
        }
        committed_fatal = {
            "id": "committed-fatal",
            "at": "2000-01-01T00:00:00Z",
            "payload": {"session": "old", "verdict": "FATAL"},
        }
        current_pass = {
            "id": "current-pass",
            "at": "1999-01-01T00:00:00Z",
            "payload": {"session": "current", "verdict": "PASS"},
        }
        intros = {
            "committed-pass": "c1",
            "committed-fatal": "c2",
            "current-pass": None,
        }
        ancestors = {("c1", "c1"), ("c2", "c2"), ("c1", "c2")}
        with (
            mock.patch.object(CTL, "event_intro_commit", side_effect=lambda event: intros[event["id"]]),
            mock.patch.object(CTL, "commit_is_ancestor", side_effect=lambda left, right: (left, right) in ancestors),
            mock.patch.object(CTL, "run_git", return_value="c2"),
        ):
            selected = CTL.latest_live_transition_evidence(
                [committed_pass, committed_fatal], "current"
            )
            self.assertIs(selected, committed_fatal)
            selected = CTL.latest_live_transition_evidence(
                [committed_pass, committed_fatal, current_pass], "current"
            )
            self.assertIs(selected, current_pass)

    def test_concurrent_frontier_is_conservative_but_branch_history_is_local(self):
        concurrent_pass = {
            "id": "concurrent-pass",
            "at": "2099-01-01T00:00:00Z",
            "payload": {"session": "pass-branch", "verdict": "PASS"},
        }
        concurrent_fatal = {
            "id": "concurrent-fatal",
            "at": "2000-01-01T00:00:00Z",
            "payload": {"session": "fatal-branch", "verdict": "FATAL"},
        }
        pass_branch_transition = {
            "id": "pass-branch-transition",
            "at": "2099-01-01T00:01:00Z",
            "commit": "pass-commit",
        }
        intros = {
            "concurrent-pass": "pass-commit",
            "concurrent-fatal": "fatal-commit",
            "pass-branch-transition": "pass-transition-commit",
        }
        ancestors = {
            ("pass-commit", "pass-commit"),
            ("fatal-commit", "fatal-commit"),
            ("pass-transition-commit", "pass-transition-commit"),
            ("pass-commit", "pass-transition-commit"),
            ("pass-commit", "merge-commit"),
            ("fatal-commit", "merge-commit"),
        }
        with (
            mock.patch.object(CTL, "event_intro_commit", side_effect=lambda event: intros[event["id"]]),
            mock.patch.object(CTL, "commit_is_ancestor", side_effect=lambda left, right: (left, right) in ancestors),
            mock.patch.object(CTL, "run_git", return_value="merge-commit"),
        ):
            branch_local = CTL.latest_causally_available_event(
                [concurrent_pass, concurrent_fatal], pass_branch_transition
            )
            self.assertIs(branch_local, concurrent_pass)
            merged_live = CTL.latest_live_transition_evidence(
                [concurrent_pass, concurrent_fatal], "new-session"
            )
            self.assertIs(merged_live, concurrent_fatal)

    def test_event_intro_cache_is_revision_scoped_across_head_advance(self):
        path = "program/events/cache-head-advance.json"
        head_one, head_two = "1" * 40, "2" * 40
        intro_one, intro_two = "a" * 40, "b" * 40
        heads = iter((head_one, head_two))

        def fake_git(*args, **_kwargs):
            if args == ("rev-parse", "HEAD"):
                return next(heads)
            if args[:2] == ("log", head_one):
                return f"{intro_one}\n\n{path}\n"
            if args[:2] == ("log", head_two):
                return f"{intro_two}\n\n{path}\n"
            raise AssertionError(args)

        CTL.event_path_intro_commit_at.cache_clear()
        CTL.event_intro_index_at.cache_clear()
        try:
            with mock.patch.object(CTL, "run_git", side_effect=fake_git):
                self.assertEqual(CTL.event_path_intro_commit(path), intro_one)
                self.assertEqual(CTL.event_path_intro_commit(path), intro_two)
        finally:
            CTL.event_path_intro_commit_at.cache_clear()
            CTL.event_intro_index_at.cache_clear()

    def test_event_intro_single_pass_index_matches_per_path_oldest_addition(self):
        head = CTL.run_git("rev-parse", "HEAD")
        event_paths = CTL.run_git("ls-files", "program/events/*.json").splitlines()
        self.assertGreaterEqual(len(event_paths), 3)
        sample = [event_paths[0], event_paths[len(event_paths) // 2], event_paths[-1]]
        CTL.event_intro_index_at.cache_clear()
        index = CTL.event_intro_index_at(head)
        for path in sample:
            with self.subTest(path=path):
                self.assertEqual(
                    index.get(path), CTL.event_path_intro_commit_at(path, head)
                )

    def test_cat_file_batch_parser_handles_blob_missing_and_nonblob_fail_closed(self):
        specs = [
            f"{'1' * 40}:program/events/blob.json",
            f"{'2' * 40}:program/events/missing.json",
            f"{'3' * 40}:program/events/tree.json",
        ]
        output = (
            f"{'a' * 40} blob 3\n".encode("ascii")
            + b"abc\n"
            + f"{specs[1]} missing\n".encode("ascii")
            + f"{'b' * 40} tree 0\n\n".encode("ascii")
        )
        self.assertEqual(
            CTL.parse_git_cat_file_batch(specs, output),
            [b"abc", None, None],
        )

    def test_cat_file_batch_parser_rejects_malformed_truncated_and_trailing_output(self):
        spec = f"{'1' * 40}:program/events/event.json"
        oid = "a" * 40
        malformed_outputs = {
            "missing header": b"",
            "non-ascii header": b"\xff\n",
            "malformed header": b"not-an-object-header\n",
            "truncated bytes": f"{oid} blob 4\nabc\n".encode("ascii"),
            "trailing bytes": f"{oid} blob 3\nabc\nextra".encode("ascii"),
        }
        for case, output in malformed_outputs.items():
            with self.subTest(case=case):
                with self.assertRaises(CTL.ProgramError):
                    CTL.parse_git_cat_file_batch([spec], output)

    def test_committed_object_preload_preserves_unicode_paths_with_nul_protocol(self):
        head = CTL.run_git("rev-parse", "HEAD")
        path_text = "docs/café.md"
        key = CTL.committed_file_preload_key(head, path_text)
        CTL._COMMITTED_FILE_BYTES_PRELOAD.pop(key, None)
        CTL._COMMITTED_OBJECT_PRELOAD.pop(key, None)
        self.assertEqual(
            CTL.preload_committed_object_pairs(
                [(head, path_text)], label="Unicode-path probe"
            ),
            [],
        )
        self.assertIn(key, CTL._COMMITTED_OBJECT_PRELOAD)
        self.assertIsNone(CTL._COMMITTED_OBJECT_PRELOAD[key])

    def test_validation_history_queries_are_revision_bound(self):
        revision = "a" * 40
        with (
            mock.patch.object(CTL, "validation_head", return_value=revision),
            mock.patch.object(CTL, "run_git", return_value="") as run_mock,
        ):
            self.assertIsNone(CTL.packet_intro_commit("program/packets/PROBE.json"))
        self.assertEqual(run_mock.call_args.args[:2], ("log", revision))

    def test_event_introduction_batch_preload_matches_git_and_preserves_tamper_detection(self):
        events, load_errors = CTL.load_records(CTL.EVENTS_DIR)
        self.assertEqual(load_errors, [])
        head = CTL.run_git("rev-parse", "HEAD")
        CTL.event_intro_index_at.cache_clear()
        intro_index = CTL.event_intro_index_at(head)
        candidates = sorted(
            (
                event
                for event in events.values()
                if event.get("_path") in intro_index
            ),
            key=lambda event: event["_path"],
        )
        sample = [
            candidates[0],
            candidates[len(candidates) // 2],
            candidates[-1],
        ]
        expected: dict[tuple[str, str], bytes] = {}
        for event in sample:
            path_text = event["_path"]
            intro_commit = intro_index[path_text]
            proc = subprocess.run(
                [CTL.git_executable(), "show", f"{intro_commit}:{path_text}"],
                cwd=ROOT,
                capture_output=True,
                check=False,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            expected[(intro_commit, path_text)] = proc.stdout

        CTL._COMMITTED_FILE_BYTES_PRELOAD.clear()
        CTL._committed_file_bytes_from_git.cache_clear()
        with mock.patch.object(CTL.subprocess, "run", wraps=subprocess.run) as run_mock:
            preload_errors = CTL.preload_event_introduction_bytes(sample, head)
        self.assertEqual(preload_errors, [])
        self.assertEqual(run_mock.call_count, 1)

        with mock.patch.object(
            CTL,
            "_committed_file_bytes_from_git",
            side_effect=AssertionError("preloaded introduction must not fall back to git show"),
        ):
            for event in sample:
                path_text = event["_path"]
                intro_commit = intro_index[path_text]
                self.assertEqual(
                    CTL.committed_file_bytes(intro_commit, path_text),
                    expected[(intro_commit, path_text)],
                )

            tampered = copy.deepcopy(sample[1])
            tampered["payload"]["batch_preload_tamper"] = True
            with mock.patch.object(CTL, "commit_is_ancestor", return_value=True):
                tamper_errors = CTL.event_introduction_integrity_errors(
                    tampered, tampered["_path"]
                )
            self.assertTrue(
                any("event bytes differ" in error for error in tamper_errors),
                tamper_errors,
            )

    def test_event_introduction_batch_preload_parser_failure_cannot_fall_back(self):
        commit = "1" * 40
        path_text = "program/events/fail-closed.json"
        event = {"_path": path_text}
        CTL._COMMITTED_FILE_BYTES_PRELOAD.clear()
        CTL._committed_file_bytes_from_git.cache_clear()
        malformed = subprocess.CompletedProcess(
            args=[], returncode=0, stdout=b"malformed\n", stderr=b""
        )
        with (
            mock.patch.object(
                CTL, "event_intro_index_at", return_value={path_text: commit}
            ),
            mock.patch.object(CTL.subprocess, "run", return_value=malformed),
        ):
            preload_errors = CTL.preload_event_introduction_bytes([event], "2" * 40)
        self.assertTrue(
            any("failed closed" in error for error in preload_errors),
            preload_errors,
        )
        with mock.patch.object(
            CTL,
            "_committed_file_bytes_from_git",
            side_effect=AssertionError("failed preload must not fall back"),
        ):
            self.assertIsNone(CTL.committed_file_bytes(commit, path_text))

    def test_validation_commit_graph_matches_git_and_marks_missing_candidates(self):
        head = CTL.run_git("rev-parse", "HEAD")
        row = CTL.run_git("rev-list", "--parents", "-n", "1", head).split()
        self.assertGreaterEqual(len(row), 2)
        parent = row[1]
        missing = "f" * 64
        types, parents = CTL.validation_commit_graph(
            head,
            event_overrides={"probe": {"commit": missing}},
        )
        self.assertEqual(types[head], "commit")
        self.assertEqual(types[missing], "missing")
        type_token = CTL._VALIDATION_COMMIT_TYPES.set(types)
        parent_token = CTL._VALIDATION_COMMIT_PARENTS.set(parents)
        try:
            self.assertTrue(CTL.commit_exists(head))
            self.assertFalse(CTL.commit_exists(missing))
            self.assertTrue(CTL.commit_is_ancestor(parent, head))
            self.assertFalse(CTL.commit_is_ancestor(head, parent))
            with mock.patch.object(
                CTL,
                "_commit_exists_from_git",
                side_effect=AssertionError("snapshot must fail closed"),
            ):
                self.assertFalse(CTL.commit_exists("e" * 40))
        finally:
            CTL._VALIDATION_COMMIT_PARENTS.reset(parent_token)
            CTL._VALIDATION_COMMIT_TYPES.reset(type_token)

    def test_validation_commit_graph_reads_escaped_semantic_commit_values(self):
        head = CTL.run_git("rev-parse", "HEAD")
        candidate = "f" * 64
        with tempfile.TemporaryDirectory() as temp_dir:
            program = Path(temp_dir)
            (program / "escaped.json").write_text(
                '{"commit":"' + ("\\u0066" * 64) + '"}\n',
                encoding="utf-8",
            )
            with mock.patch.object(CTL, "PROGRAM", program):
                types, _parents = CTL.validation_commit_graph(head)
        self.assertIn(candidate, types)
        self.assertEqual(types[candidate], "missing")

    def test_validation_snapshot_rejects_a_concurrent_head_move(self):
        first = "1" * 40
        second = "2" * 40
        context = {"sentinel": True}
        with (
            mock.patch.object(CTL, "run_git", side_effect=[first, second]),
            mock.patch.object(
                CTL,
                "validation_commit_graph",
                return_value=({first: "commit"}, {first: ()}),
            ),
            mock.patch.object(
                CTL,
                "_validate_program_impl",
                return_value=([], [], context),
            ),
        ):
            errors, warnings, actual = CTL.validate_program(strict=True)
        self.assertEqual(warnings, [])
        self.assertIs(actual, context)
        self.assertIn(
            "HEAD changed while the program registry was being validated", errors
        )
        self.assertIsNone(CTL._VALIDATION_HEAD.get())

    def test_evidence_source_preload_preserves_identity_checks_without_git_fallback(self):
        evidence = CTL.read_json(CTL.LM_EVIDENCE_PATH)
        source = next(
            source
            for record in evidence["records"]
            for source in record.get("source_objects", [])
            if source.get("repository", "FOUNDATION") == "FOUNDATION"
        )
        CTL._COMMITTED_FILE_BYTES_PRELOAD.clear()
        CTL._COMMITTED_OBJECT_PRELOAD.clear()
        self.assertEqual(CTL.preload_living_mind_evidence_objects(evidence), [])
        key = CTL.committed_file_preload_key(source["commit"], source["path"])
        self.assertIn(key, CTL._COMMITTED_OBJECT_PRELOAD)
        with (
            mock.patch.object(CTL, "commit_exists", return_value=True),
            mock.patch.object(CTL, "commit_is_ancestor", return_value=True),
            mock.patch.object(
                CTL, "run_git", side_effect=AssertionError("unexpected Git fallback")
            ),
            mock.patch.object(CTL, "validation_head", return_value=source["commit"]),
        ):
            self.assertEqual(CTL.living_mind_source_object_errors(source, "source"), [])
            tampered = dict(source)
            tampered["sha256"] = "0" * 64
            errors = CTL.living_mind_source_object_errors(tampered, "source")
        self.assertTrue(any("SHA-256/byte count" in error for error in errors), errors)

    def test_event_causal_object_preload_binds_historical_packet_bytes(self):
        events, load_errors = CTL.load_records(CTL.EVENTS_DIR)
        self.assertEqual(load_errors, [])
        head = CTL.run_git("rev-parse", "HEAD")
        event = next(
            row
            for row in events.values()
            if isinstance(row.get("commit"), str)
            and isinstance(row.get("packet"), str)
            and subprocess.run(
                [
                    CTL.git_executable(),
                    "cat-file",
                    "-e",
                    f"{row['commit']}:program/packets/{CTL.safe_name(row['packet'])}.json",
                ],
                cwd=ROOT,
                capture_output=True,
                check=False,
            ).returncode
            == 0
        )
        CTL._COMMITTED_FILE_BYTES_PRELOAD.clear()
        CTL._COMMITTED_OBJECT_PRELOAD.clear()
        self.assertEqual(CTL.preload_validation_event_objects([event], head), [])
        packet_path = f"program/packets/{CTL.safe_name(event['packet'])}.json"
        key = CTL.committed_file_preload_key(event["commit"], packet_path)
        self.assertIn(key, CTL._COMMITTED_OBJECT_PRELOAD)
        with mock.patch.object(
            CTL,
            "_committed_file_bytes_from_git",
            side_effect=AssertionError("preloaded packet must not fall back"),
        ):
            self.assertIsNotNone(
                CTL.committed_file_bytes(event["commit"], packet_path)
            )

    def test_same_commit_review_order_is_deterministic_and_bounded(self):
        transition = {
            "id": "review-m",
            "at": "2026-07-11T12:00:00Z",
        }
        before = {"id": "review-a", "at": transition["at"]}
        latest_before = {"id": "review-l", "at": transition["at"]}
        after = {"id": "review-z", "at": transition["at"]}
        with (
            mock.patch.object(CTL, "event_intro_commit", return_value="same-commit"),
            mock.patch.object(CTL, "commit_is_ancestor", return_value=True),
        ):
            self.assertIs(
                CTL.latest_causally_available_event([before, after, latest_before], transition),
                latest_before,
            )
            self.assertIn(
                "orders after transition",
                CTL.historical_evidence_availability_error(after, transition) or "",
            )

    def test_integrator_may_import_only_exact_preexisting_same_packet_event(self):
        path = CTL.EVENTS_DIR / "20260711T100726Z-LM-N2-C9-THEORY-handoff-0beab7692d84.json"
        self.assertTrue(path.is_file())
        session = {
            "id": "integration-session",
            "role": "integrator",
            "packet": "LM-N2-C9-THEORY",
            "started_at": "2099-01-01T00:00:00Z",
        }
        relative = str(path.relative_to(CTL.ROOT))
        self.assertTrue(CTL.session_owns_event_path(session, relative))
        self.assertFalse(CTL.session_owns_event_path(dict(session, role="builder"), relative))
        self.assertFalse(CTL.session_owns_event_path(dict(session, packet="OPS-CONTROL-PLANE"), relative))

    def test_architecture_paths_and_interfaces_are_typed(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        architecture = context["architecture"]
        self.assertEqual(architecture["id"], "LM-ARCH-V3")
        self.assertEqual(architecture["schema_version"], 4)
        self.assertEqual(architecture["map_status"], "synthesis_only")
        self.assertIn("WORLD", {organ["id"] for organ in architecture["organs"]})
        self.assertGreaterEqual(len(architecture["interfaces"]), 70)
        self.assertEqual(len(architecture["coverage_frontier"]), 10)
        self.assertEqual(
            {item["id"] for item in architecture["ablation_profiles"]},
            {"ABLATION-LANGUAGE-REMOVABLE"},
        )
        self.assertTrue(all("from_port" in item and "latency" in item for item in architecture["interfaces"]))
        self.assertEqual(
            {
                profile["id"]: len(profile["bindings"])
                for profile in architecture["capability_profiles"]
            },
            {
                "PROFILE-MINIMAL-ADAPTIVE": 9,
                "PROFILE-CONTINUAL-LANGUAGE": 7,
                "PROFILE-AUTONOMOUS-NONLINGUISTIC": 0,
                "PROFILE-PI-PRODUCT": 7,
                "PROFILE-ANALOG": 9,
            },
        )
        autonomous = next(
            item for item in architecture["capability_profiles"]
            if item["id"] == "PROFILE-AUTONOMOUS-NONLINGUISTIC"
        )
        self.assertEqual(autonomous["control_class"], "autonomous_candidate")
        self.assertEqual(autonomous["controller"]["id"], "AGENCY")
        self.assertTrue(autonomous["claims_grounded_autonomous_loop"])
        self.assertTrue(all(
            profile["counts_as_autonomy_evidence"] is False
            and all(binding["counts_as_autonomy_evidence"] is False for binding in profile["bindings"])
            for profile in architecture["capability_profiles"]
        ))
        pi_path = next(
            item for item in architecture["capability_paths"]
            if item["id"] == "PATH-PI-PRODUCT"
        )
        self.assertIn("externally_scripted_grounded_loop", pi_path["required_capabilities"])
        self.assertNotIn("grounded_world_loop", pi_path["required_capabilities"])
        input_ports = {
            (organ["id"], port["id"]): port
            for organ in architecture["organs"]
            for port in organ["input_ports"]
        }
        canonical_bindings = CTL.canonical_capability_binding_contracts(input_ports)
        for profile in architecture["capability_profiles"]:
            self.assertEqual(
                {binding["id"]: binding for binding in profile["bindings"]},
                canonical_bindings[profile["id"]],
            )
        self.assertEqual(
            CTL.record_sha256(
                CTL.normalized_capability_profile_registry(architecture["capability_profiles"])
            ),
            CTL.REQUIRED_CAPABILITY_PROFILE_REGISTRY_SHA256,
        )

    def test_semantic_composite_rungs_close_independently_with_exact_receipts(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        schema = CTL.read_json(CTL.ARCH_SCHEMA_PATH)
        targets = {
            "EAR-2": ("EAR", "LM-EAR-SEMANTIC"),
            "SEPARATION-2": ("SEPARATION", "LM-SEPARATION-SEMANTIC"),
            "MOUTH-3": ("MOUTH", "LM-MOUTH-LEARNED"),
        }
        commit = "a" * 40
        digest = "b" * 64
        size = 1234
        positive_result = json.dumps({
            "payload": {
                "tokens": {
                    "ear": "EAR-2-PASS",
                    "separation": "SEPARATION-2-PASS",
                    "mouth": "MOUTH-3-PASS",
                }
            }
        }).encode("utf-8")

        for step_id, (organ_id, _) in targets.items():
            organ = next(item for item in context["architecture"]["organs"] if item["id"] == organ_id)
            step = next(item for item in organ["experiment_ladder"] if item["id"] == step_id)
            self.assertEqual(
                CTL.record_sha256(step["predicate"]),
                CTL.REQUIRED_LADDER_CLOSURE_CONTRACTS[step_id]["predicate_sha256"],
            )

        def closed_fixture(step_ids):
            architecture = copy.deepcopy(context["architecture"])
            claims = copy.deepcopy(context["claims"])
            packets = copy.deepcopy(context["packets"])
            events = copy.deepcopy(context["events"])
            packet = packets["LM-SEMANTIC-EAR-MOUTH"]
            packet["stage"] = "complete"
            for step_id in step_ids:
                organ_id, claim_id = targets[step_id]
                organ = next(item for item in architecture["organs"] if item["id"] == organ_id)
                step = next(item for item in organ["experiment_ladder"] if item["id"] == step_id)
                event_id = f"event-semantic-{step_id.lower()}"
                step.update({
                    "status": "complete",
                    "evidence_class": "empirical_result",
                    "artifacts": [{
                        "path": CTL.SEMANTIC_EAR_MOUTH_RESULT_PATH,
                        "sha256": digest,
                        "bytes": size,
                        "commit": commit,
                        "claim_id": claim_id,
                        "packet_id": "LM-SEMANTIC-EAR-MOUTH",
                        "event_id": event_id,
                        "evidence_kind": "empirical_result",
                        "artifact_kind": "experiment-result",
                        "verification_command": CTL.SEMANTIC_EAR_MOUTH_ADJUDICATOR,
                    }],
                })
                claims[claim_id]["evidence"].append({
                    "kind": "verdict",
                    "path": CTL.SEMANTIC_EAR_MOUTH_RESULT_PATH,
                    "status": "verified",
                })
                packet["artifacts"].append({
                    "kind": "experiment-result",
                    "path": CTL.SEMANTIC_EAR_MOUTH_RESULT_PATH,
                    "status": "verified",
                    "sha256": digest,
                    "bytes": size,
                    "commit": commit,
                    "receipt_event_id": event_id,
                    "gate_role": "verdict",
                })
                events[event_id] = {
                    "id": event_id,
                    "kind": "artifact",
                    "packet": "LM-SEMANTIC-EAR-MOUTH",
                    "commit": commit,
                    "payload": {
                        "path": CTL.SEMANTIC_EAR_MOUTH_RESULT_PATH,
                        "sha256": digest,
                        "bytes": size,
                        "claim": claim_id,
                        "kind": "experiment-result",
                        "command": CTL.SEMANTIC_EAR_MOUTH_ADJUDICATOR,
                    },
                }
            return architecture, claims, packets, events

        for step_ids in (
            ("EAR-2",),
            ("SEPARATION-2",),
            ("MOUTH-3",),
            ("EAR-2", "MOUTH-3"),
            tuple(targets),
        ):
            with self.subTest(closed=step_ids):
                fixture = closed_fixture(step_ids)
                with mock.patch.object(
                    CTL, "committed_blob_metadata", return_value=(digest, size)
                ), mock.patch.object(
                    CTL, "committed_file_bytes", return_value=positive_result
                ):
                    observed = CTL.architecture_validation_errors(
                        *fixture[:3], schema, events=fixture[3]
                    )
                self.assertEqual(observed, [])

        architecture, claims, packets, events = closed_fixture(("EAR-2",))
        ear = next(item for item in architecture["organs"] if item["id"] == "EAR")
        receipt = next(item for item in ear["experiment_ladder"] if item["id"] == "EAR-2")["artifacts"][0]
        receipt["verification_command"] = "python3 wrong_adjudicator.py"
        events[receipt["event_id"]]["payload"]["command"] = receipt["verification_command"]
        with mock.patch.object(
            CTL, "committed_blob_metadata", return_value=(digest, size)
        ), mock.patch.object(CTL, "committed_file_bytes", return_value=positive_result):
            observed = CTL.architecture_validation_errors(
                architecture, claims, packets, schema, events=events
            )
        self.assertTrue(any("closure artifact differs from preregistration" in item for item in observed))

        architecture, claims, packets, events = closed_fixture(("EAR-2",))
        ear = next(item for item in architecture["organs"] if item["id"] == "EAR")
        receipt = next(item for item in ear["experiment_ladder"] if item["id"] == "EAR-2")["artifacts"][0]
        wrong_path = "experiments/ep_kuramoto/other_results.json"
        receipt["path"] = wrong_path
        events[receipt["event_id"]]["payload"]["path"] = wrong_path
        next(
            item for item in packets["LM-SEMANTIC-EAR-MOUTH"]["artifacts"]
            if item.get("receipt_event_id") == receipt["event_id"]
        )["path"] = wrong_path
        claims["LM-EAR-SEMANTIC"]["evidence"][-1]["path"] = wrong_path
        with mock.patch.object(
            CTL, "committed_blob_metadata", return_value=(digest, size)
        ), mock.patch.object(CTL, "committed_file_bytes", return_value=positive_result):
            observed = CTL.architecture_validation_errors(
                architecture, claims, packets, schema, events=events
            )
        self.assertTrue(any("closure artifact differs from preregistration" in item for item in observed))

        architecture, claims, packets, events = closed_fixture(("EAR-2", "MOUTH-3"))
        ear = next(item for item in architecture["organs"] if item["id"] == "EAR")
        mouth = next(item for item in architecture["organs"] if item["id"] == "MOUTH")
        ear_receipt = next(item for item in ear["experiment_ladder"] if item["id"] == "EAR-2")["artifacts"][0]
        mouth_receipt = next(item for item in mouth["experiment_ladder"] if item["id"] == "MOUTH-3")["artifacts"][0]
        mouth_receipt["event_id"] = ear_receipt["event_id"]
        with mock.patch.object(
            CTL, "committed_blob_metadata", return_value=(digest, size)
        ), mock.patch.object(CTL, "committed_file_bytes", return_value=positive_result):
            observed = CTL.architecture_validation_errors(
                architecture, claims, packets, schema, events=events
            )
        self.assertTrue(any("closure receipt event is reused" in item for item in observed))

        architecture, claims, packets, events = closed_fixture(("SEPARATION-2",))
        separation = next(item for item in architecture["organs"] if item["id"] == "SEPARATION")
        receipt = next(
            item for item in separation["experiment_ladder"] if item["id"] == "SEPARATION-2"
        )["artifacts"][0]
        events[receipt["event_id"]]["payload"]["claim"] = "LM-EAR-SEMANTIC"
        with mock.patch.object(
            CTL, "committed_blob_metadata", return_value=(digest, size)
        ), mock.patch.object(CTL, "committed_file_bytes", return_value=positive_result):
            observed = CTL.architecture_validation_errors(
                architecture, claims, packets, schema, events=events
            )
        self.assertTrue(any("closure receipt event mismatch" in item for item in observed))

        negative_tokens = {
            "EAR-2": ("ear", "EAR-2-LEARNED-NOT-USEFUL", "EAR-2-PASS"),
            "SEPARATION-2": ("separation", "SEPARATION-2-FAIL", "SEPARATION-2-PASS"),
            "MOUTH-3": ("mouth", "MOUTH-3-INERT", "MOUTH-3-PASS"),
        }
        for step_id, (axis, negative_token, positive_token) in negative_tokens.items():
            with self.subTest(negative_token=step_id):
                architecture, claims, packets, events = closed_fixture((step_id,))
                tokens = {
                    "ear": "EAR-2-PASS",
                    "separation": "SEPARATION-2-PASS",
                    "mouth": "MOUTH-3-PASS",
                }
                tokens[axis] = negative_token
                negative_result = json.dumps({"payload": {"tokens": tokens}}).encode("utf-8")
                with mock.patch.object(
                    CTL, "committed_blob_metadata", return_value=(digest, size)
                ), mock.patch.object(CTL, "committed_file_bytes", return_value=negative_result):
                    observed = CTL.architecture_validation_errors(
                        architecture, claims, packets, schema, events=events
                    )
                self.assertTrue(any(
                    f"is not required positive token {positive_token!r}" in item
                    for item in observed
                ))

    def test_architecture_referee_mutations_fail_closed(self):
        errors, _, context = CTL.validate_program(strict=True)
        self.assertEqual(errors, [])
        schema = CTL.read_json(CTL.ARCH_SCHEMA_PATH)
        base_architecture = context["architecture"]
        base_packets = context["packets"]

        def rejected(
            name,
            mutation,
            expected,
            packet_mutation=None,
            event_mutation=None,
            claim_mutation=None,
        ):
            with self.subTest(mutation=name):
                architecture = copy.deepcopy(base_architecture)
                claims = copy.deepcopy(context["claims"])
                packets = copy.deepcopy(base_packets)
                events = copy.deepcopy(context["events"])
                mutation(architecture)
                if claim_mutation is not None:
                    claim_mutation(claims)
                if packet_mutation is not None:
                    packet_mutation(packets)
                if event_mutation is not None:
                    event_mutation(events)
                observed = CTL.architecture_validation_errors(
                    architecture, claims, packets, schema,
                    events=events,
                )
                self.assertTrue(
                    any(expected in error for error in observed),
                    f"expected {expected!r}; got {observed}",
                )

        rejected(
            "empty exogenous channels",
            lambda architecture: architecture.__setitem__("exogenous_channels", []),
            "exogenous IDs drift",
        )
        rejected(
            "empty thesis boundaries",
            lambda architecture: architecture.__setitem__("thesis_boundaries", []),
            "thesis IDs drift",
        )
        rejected(
            "deleted dependency interface",
            lambda architecture: architecture.__setitem__(
                "interfaces",
                [item for item in architecture["interfaces"] if item["id"] != "IF-LEARNING-EAR"],
            ),
            "dependency LEARNING has no declared interface",
        )

        def add_unproduced_thought_input(architecture):
            thought = next(item for item in architecture["organs"] if item["id"] == "THOUGHT")
            thought["input_ports"].append({
                "id": "oracle_whisper",
                "description": "undeclared adversarial input",
                "representation": "opaque oracle payload",
                "units": "none",
                "gauge": "none",
                "clocks": ["C2"],
                "required": True,
                "arbitration": "single_producer",
            })

        rejected(
            "unproduced thought input",
            add_unproduced_thought_input,
            "THOUGHT.oracle_whisper has no producer",
        )

        def complete_without_artifacts(architecture):
            for organ in architecture["organs"]:
                for step in organ["experiment_ladder"]:
                    step["status"] = "complete"
                    step["evidence_class"] = "empirical_result"
                    step["artifacts"] = []

        rejected(
            "all ladders complete without artifacts",
            complete_without_artifacts,
            "terminal rung lacks artifact receipt",
        )

        def remove_world_from_language_paths(architecture):
            for path in architecture["capability_paths"]:
                if path["id"] in {"PATH-CONTINUAL-LANGUAGE", "PATH-PI-PRODUCT"}:
                    path["nodes"].remove("WORLD")

        rejected(
            "world removed from language and Pi profiles",
            remove_world_from_language_paths,
            "required node profile drift",
        )

        def placeholder_gap_ids(architecture):
            for index, gap in enumerate(architecture["coverage_frontier"]):
                gap["id"] = f"GAP-PLACEHOLDER-{index}"

        rejected(
            "named gaps replaced by placeholders",
            placeholder_gap_ids,
            "coverage gap IDs drift",
        )
        rejected(
            "architecture packet drops EP claim",
            lambda architecture: None,
            "packet/architecture claim parity failed",
            lambda packets: packets["LM-ARCH-V3"]["claim_ids"].remove("LM-EP-LOCAL-LEARNING"),
        )
        rejected(
            "required EAR to BODY drive removed",
            lambda architecture: architecture.__setitem__(
                "interfaces",
                [item for item in architecture["interfaces"] if item["id"] != "IF-EAR-BODY"],
            ),
            "missing required runtime interface IF-EAR-BODY",
        )

        def erase_latency(architecture):
            del architecture["interfaces"][0]["latency"]

        rejected("interface latency erased", erase_latency, "missing required property 'latency'")

        def make_feedback_same_epoch(architecture):
            interface = next(item for item in architecture["interfaces"] if item["id"] == "IF-EAR-BODY")
            interface["latency"] = {
                "basis_clock": interface["producer_clock"],
                "min_ticks": 0,
                "max_ticks": 1,
                "delivery": "same_epoch",
            }

        rejected("feedback reads same epoch", make_feedback_same_epoch, "feedback must use next_epoch")

        def duplicate_world_writer(architecture):
            duplicate = copy.deepcopy(
                next(item for item in architecture["interfaces"] if item["id"] == "IF-MOUTH-WORLD")
            )
            duplicate["id"] = "IF-AGENCY-WORLD"
            duplicate["from"] = "AGENCY"
            duplicate["from_port"] = "decision"
            architecture["interfaces"].append(duplicate)

        rejected("ambiguous parallel actuator", duplicate_world_writer, "exactly one world writer")

        def prose_trainable(architecture):
            body = next(item for item in architecture["organs"] if item["id"] == "BODY")
            body["trainable_parameters"] = ["reciprocal couplings"]

        rejected("prose-only trainable", prose_trainable, "schema expected object")

        def unknown_parameter_information(architecture):
            body = next(item for item in architecture["organs"] if item["id"] == "BODY")
            body["trainable_parameters"][0]["local_information_ports"].append("global_oracle")

        rejected(
            "parameter reads undeclared information",
            unknown_parameter_information,
            "unknown local information ports",
        )

        def untyped_goal_source(architecture):
            goal = next(item for item in architecture["exogenous_channels"] if item["id"] == "EX-GOAL")
            del goal["source"]["id"]

        rejected("goal source identity removed", untyped_goal_source, "external source lacks id")
        rejected(
            "language ablation removed",
            lambda architecture: architecture.__setitem__("ablation_profiles", []),
            "language ablation IDs drift",
        )

        def empty_capability_profile(architecture):
            architecture["capability_paths"][0]["required_capabilities"] = []

        rejected(
            "capability profile erased",
            empty_capability_profile,
            "schema array shorter than minItems",
        )

        def rename_capability_profile(architecture):
            architecture["capability_paths"][0]["profile_id"] = "PROFILE-PLACEHOLDER"

        rejected(
            "capability profile identity replaced",
            rename_capability_profile,
            "required capability profile drift",
        )

        def remove_required_profile_binding(architecture):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == "PROFILE-MINIMAL-ADAPTIVE"
            )
            profile["bindings"] = [
                item for item in profile["bindings"]
                if item["target"] != {"organ": "EAR", "port": "archive_replay"}
            ]

        rejected(
            "missing profile binding cannot borrow from omitted ARCHIVE",
            remove_required_profile_binding,
            "required input EAR.archive_replay has 0 active sources",
        )

        def duplicate_profile_producer(architecture):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == "PROFILE-MINIMAL-ADAPTIVE"
            )
            duplicate = copy.deepcopy(profile["bindings"][0])
            duplicate["id"] = "BIND-MINIMAL-EAR-REPLAY-OFF-DUPLICATE"
            profile["bindings"].append(duplicate)

        rejected(
            "duplicate profile producer",
            duplicate_profile_producer,
            "required input EAR.archive_replay has 2 active sources",
        )

        def smuggle_omitted_organ_as_profile_source(architecture):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == "PROFILE-MINIMAL-ADAPTIVE"
            )
            binding = next(
                item for item in profile["bindings"]
                if item["target"] == {"organ": "EAR", "port": "archive_replay"}
            )
            binding["source"]["kind"] = "organ_port"
            binding["source"]["id"] = "ARCHIVE.replay_drive"

        rejected(
            "omitted organ producer smuggled through profile binding",
            smuggle_omitted_organ_as_profile_source,
            "an omitted organ cannot be smuggled in as a profile producer",
        )

        def capability_binding(architecture, profile_id, binding_id):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == profile_id
            )
            return next(item for item in profile["bindings"] if item["id"] == binding_id)

        def decision_source_impersonates_agency(architecture):
            binding = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-MOUTH-DECISION"
            )
            binding["source"]["id"] = "AGENCY.decision"

        rejected(
            "allowed external-controller tag hides AGENCY source identity",
            decision_source_impersonates_agency,
            "canonical full semantic contract drift",
        )

        def replay_constant_impersonates_archive(architecture):
            binding = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-EAR-REPLAY-OFF"
            )
            binding["source"]["id"] = "ARCHIVE.replay_drive"

        rejected(
            "allowed constant tag hides ARCHIVE source identity",
            replay_constant_impersonates_archive,
            "canonical full semantic contract drift",
        )

        def source_description_claims_omitted_organ(architecture):
            binding = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-EAR-REPLAY-OFF"
            )
            binding["source"]["description"] = "Directly copied from omitted ARCHIVE.replay_drive."

        rejected(
            "source prose claims omitted organ under allowed tag",
            source_description_claims_omitted_organ,
            "canonical full semantic contract drift",
        )

        def budget_quantity_becomes_oracle(architecture):
            binding = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-MOUTH-DECISION"
            )
            binding["budget"]["quantity"] = "unbounded_oracle_bits"

        rejected(
            "budget quantity becomes oracle",
            budget_quantity_becomes_oracle,
            "exact finite budget contract drift",
        )

        def budget_units_become_oracle(architecture):
            binding = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-MOUTH-DECISION"
            )
            binding["budget"]["units"] = "oracle answers per action"

        rejected(
            "budget units become oracle",
            budget_units_become_oracle,
            "exact finite budget contract drift",
        )

        def budget_accounting_disclaimed(architecture):
            binding = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-MOUTH-DECISION"
            )
            binding["budget"]["accounting"] = "not actually accounted"

        rejected(
            "budget accounting is disclaimed",
            budget_accounting_disclaimed,
            "exact finite budget contract drift",
        )

        def rename_reviewed_binding(architecture):
            binding = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-MOUTH-DECISION"
            )
            binding["id"] = "BIND-MINIMAL-MOUTH-DECISION-RENAMED"

        rejected(
            "reviewed binding identity renamed",
            rename_reviewed_binding,
            "exact canonical binding IDs drift",
        )

        def select_alternate_legal_decision_clock(architecture):
            binding = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-MOUTH-DECISION"
            )
            binding["consumer_clock"] = "C2"
            binding["consumer_phase"] = "before_C2_read"

        rejected(
            "alternate target-legal decision clock changes execution phase",
            select_alternate_legal_decision_clock,
            "canonical full semantic contract drift",
        )

        def swap_cross_profile_sources(architecture):
            minimal = capability_binding(
                architecture, "PROFILE-MINIMAL-ADAPTIVE", "BIND-MINIMAL-MOUTH-DECISION"
            )
            continual = capability_binding(
                architecture, "PROFILE-CONTINUAL-LANGUAGE", "BIND-CONTINUAL-MOUTH-DECISION"
            )
            minimal["source"], continual["source"] = continual["source"], minimal["source"]

        rejected(
            "cross-binding source swap",
            swap_cross_profile_sources,
            "canonical full semantic contract drift",
        )

        def drift_profile_registry_outside_binding_table(architecture):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == "PROFILE-MINIMAL-ADAPTIVE"
            )
            profile["controller"]["description"] = "Unreviewed controller semantics."

        rejected(
            "order-normalized profile registry drift",
            drift_profile_registry_outside_binding_table,
            "capability profile registry differs from the reviewed semantic contract",
        )

        def profile_binding_unknown_port(architecture):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == "PROFILE-MINIMAL-ADAPTIVE"
            )
            profile["bindings"][0]["target"]["port"] = "oracle_replay"

        rejected(
            "profile binding targets unknown port",
            profile_binding_unknown_port,
            "unknown target input port EAR.oracle_replay",
        )

        def profile_binding_payload_mismatch(architecture):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == "PROFILE-MINIMAL-ADAPTIVE"
            )
            profile["bindings"][0]["payload"]["units"] = "oracle units"

        rejected(
            "profile binding payload mismatch",
            profile_binding_payload_mismatch,
            "payload units mismatches target EAR.archive_replay",
        )

        def profile_binding_clock_mismatch(architecture):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == "PROFILE-MINIMAL-ADAPTIVE"
            )
            profile["bindings"][0]["consumer_clock"] = "C5"
            profile["bindings"][0]["consumer_phase"] = "before_C5_read"

        rejected(
            "profile binding clock mismatch",
            profile_binding_clock_mismatch,
            "consumer clock absent from target port",
        )

        def inflate_external_profile_to_autonomy(architecture):
            profile = next(
                item for item in architecture["capability_profiles"]
                if item["id"] == "PROFILE-MINIMAL-ADAPTIVE"
            )
            profile["control_class"] = "autonomous_candidate"
            profile["claims_autonomy"] = True
            profile["claims_grounded_autonomous_loop"] = True
            profile["controller"] = {
                "kind": "included_organ",
                "id": "AGENCY",
                "description": "Adversarial autonomy inflation with AGENCY omitted.",
            }

        rejected(
            "external controller relabelled as autonomy",
            inflate_external_profile_to_autonomy,
            "claims autonomy without active AGENCY->MOUTH->WORLD decision route",
        )

        def free_form_phase(architecture):
            architecture["interfaces"][0]["phase_semantics"]["producer_phase"] = "whenever"

        rejected("free-form interface phase", free_form_phase, "producer phase must be")

        def inconsistent_delivery_phase(architecture):
            target = architecture["exogenous_channels"][0]["targets"][0]
            target["phase_semantics"]["ordering"] = "same_epoch_after_producer"

        rejected(
            "exogenous delivery/phase disagreement",
            inconsistent_delivery_phase,
            "phase ordering disagrees with latency delivery",
        )

        def add_world_backdoor(architecture):
            world = next(item for item in architecture["organs"] if item["id"] == "WORLD")
            port = copy.deepcopy(world["input_ports"][0])
            port["id"] = "backdoor_action"
            world["input_ports"].append(port)
            interface = copy.deepcopy(
                next(item for item in architecture["interfaces"] if item["id"] == "IF-MOUTH-WORLD")
            )
            interface["id"] = "IF-MOUTH-WORLD-BACKDOOR"
            interface["to_port"] = "backdoor_action"
            architecture["interfaces"].append(interface)

        rejected("alternate WORLD mutation port", add_world_backdoor, "WORLD input-port set drift")

        def leave_language_enabled(architecture):
            architecture["ablation_profiles"][0]["disabled_nodes"] = ["LANGUAGE"]
            architecture["ablation_profiles"][0]["disabled_ports"] = ["EAR.teacher_geometry"]

        rejected("partial language ablation", leave_language_enabled, "exact disabled_ports profile drift")

        def fake_terminal_path(architecture):
            step = architecture["organs"][0]["experiment_ladder"][0]
            step["status"] = "complete"
            step["evidence_class"] = "machine_checked"
            step["artifacts"] = ["AGENT.md"]

        rejected("path-only terminal evidence", fake_terminal_path, "closure receipt is not typed")

        regression_path = "certs/n2_strict_minima/test_checker.py"

        def dress_instrument_as_terminal(architecture, status, evidence_class, artifact_kind):
            organ = next(item for item in architecture["organs"] if item["id"] == "N2")
            step = organ["experiment_ladder"][0]
            commit = CTL.run_git("rev-parse", "HEAD")
            digest, size = CTL.committed_blob_metadata(commit, regression_path)
            step.update({
                "status": status,
                "packet_id": "LM-N2-C9-THEORY",
                "evidence_class": evidence_class,
                "artifacts": [{
                    "path": regression_path,
                    "sha256": digest,
                    "bytes": size,
                    "commit": commit,
                    "claim_id": "LM-N2-STEERING",
                    "packet_id": "LM-N2-C9-THEORY",
                    "event_id": f"event-regression-{status}",
                    "evidence_kind": evidence_class,
                    "artifact_kind": artifact_kind,
                    "verification_command": f"python3 {regression_path}",
                }],
            })

        def add_instrument_evidence_costume(claims):
            claims["LM-N2-STEERING"]["evidence"].append({
                "kind": "costume",
                "path": regression_path,
                "status": "verified",
            })

        for status, evidence_class, artifact_kind in (
            ("complete", "empirical_result", "experiment-result"),
            ("void", "void_receipt", "void-receipt"),
            ("referee_blocked", "referee_report", "referee-report"),
        ):
            rejected(
                f"instrument regression dressed as {status} closure",
                lambda architecture, s=status, e=evidence_class, a=artifact_kind:
                    dress_instrument_as_terminal(architecture, s, e, a),
                "instrument regression cannot close a terminal rung",
                claim_mutation=add_instrument_evidence_costume,
            )

        def hollow_named_gap(architecture):
            gap = architecture["coverage_frontier"][0]
            gap["blocks"] = []
            gap["hidden_assumptions"] = []
            gap["strongest_nulls"] = []
            gap["lean_targets"] = []

        rejected("hollow named gap", hollow_named_gap, "identity contract drift")

        def reverse_parameter_bounds(architecture):
            bounds = architecture["organs"][1]["trainable_parameters"][0]["bounds"]
            bounds["lower"]["coefficient"] = 10
            bounds["upper"]["coefficient"] = -10

        rejected("reversed parameter bounds", reverse_parameter_bounds, "bounds are not ordered")

        def bless_exogenous_autonomy(architecture):
            architecture["exogenous_channels"][0]["legality"]["counts_as_autonomy_evidence"] = True

        rejected(
            "exogenous channel counts as autonomous evidence",
            bless_exogenous_autonomy,
            "exogenous data cannot count as autonomous evidence",
        )

        def forge_typed_terminal(architecture):
            step = architecture["organs"][0]["experiment_ladder"][0]
            digest, size = CTL.committed_blob_metadata(CTL.run_git("rev-parse", "HEAD"), "foundationctl")
            step.update({
                "status": "complete",
                "packet_id": "LM-ARCH-V3",
                "evidence_class": "machine_checked",
                "artifacts": [{
                    "path": "foundationctl",
                    "sha256": digest,
                    "bytes": size,
                    "commit": CTL.run_git("rev-parse", "HEAD"),
                    "claim_id": "LM-WORLD-ACTION-LOOP",
                    "packet_id": "LM-ARCH-V3",
                    "event_id": "event-forged-terminal",
                    "evidence_kind": "machine_checked",
                    "artifact_kind": "machine-certificate",
                    "verification_command": "./foundationctl check --strict",
                }],
            })

        def forge_terminal_packet(packets):
            packet = packets["LM-ARCH-V3"]
            packet["stage"] = "complete"
            digest, size = CTL.committed_blob_metadata(CTL.run_git("rev-parse", "HEAD"), "foundationctl")
            packet["artifacts"].append({
                "kind": "generic-file",
                "path": "foundationctl",
                "status": "verified",
                "sha256": digest,
                "bytes": size,
                "commit": CTL.run_git("rev-parse", "HEAD"),
                "receipt_event_id": "event-forged-terminal",
                "gate_role": "verdict",
            })

        def forge_terminal_event(events):
            digest, size = CTL.committed_blob_metadata(CTL.run_git("rev-parse", "HEAD"), "foundationctl")
            events["event-forged-terminal"] = {
                "id": "event-forged-terminal",
                "kind": "artifact",
                "packet": "LM-ARCH-V3",
                "commit": CTL.run_git("rev-parse", "HEAD"),
                "payload": {
                    "path": "foundationctl",
                    "sha256": digest,
                    "bytes": size,
                    "claim": "LM-WORLD-ACTION-LOOP",
                    "kind": "machine-certificate",
                    "command": "./foundationctl check --strict",
                },
            }

        rejected(
            "typed arbitrary bytes impersonate closure",
            forge_typed_terminal,
            "certificate closure is absent from claim formalization",
            packet_mutation=forge_terminal_packet,
            event_mutation=forge_terminal_event,
        )

        def delete_selected_decision(architecture):
            agency = next(item for item in architecture["organs"] if item["id"] == "AGENCY")
            agency["output_ports"] = [port for port in agency["output_ports"] if port["id"] != "decision"]

        rejected("selected decision output deleted", delete_selected_decision, "unknown output port AGENCY.decision")

        def add_hidden_language_route(architecture):
            ear = next(item for item in architecture["organs"] if item["id"] == "EAR")
            port = copy.deepcopy(ear["output_ports"][0])
            port["id"] = "covert_utterance"
            port["description"] = "utterance token stream"
            port["representation"] = "utterance token stream"
            port["ablation_class"] = "nonlanguage"
            ear["output_ports"].append(port)

        rejected("unclassified hidden language surface", add_hidden_language_route, "port registry differs")

        def placeholder_gap_obligations(architecture):
            gap = architecture["coverage_frontier"][0]
            gap["hidden_assumptions"] = ["x"]
            gap["strongest_nulls"] = ["x"]
            gap["lean_targets"] = ["x"]

        rejected("placeholder gap obligations", placeholder_gap_obligations, "gap registry differs")

        def covert_goal_oracle(architecture):
            goal = next(item for item in architecture["exogenous_channels"] if item["id"] == "EX-GOAL")
            goal["source"]["id"] = "covert_answer_oracle"
            goal["provenance"]["required_fields"] = ["x"]
            goal["budget"]["accounting"] = "x"
            goal["legality"]["information_radius"] = "global answer key"

        rejected("exogenous oracle costume", covert_goal_oracle, "exogenous registry differs")

        def zero_tick_same_clock(architecture):
            interface = next(
                item for item in architecture["interfaces"]
                if item["producer_clock"] == item["consumer_clock"]
                and item["latency"]["delivery"] == "same_epoch"
            )
            interface["latency"]["min_ticks"] = 0

        rejected(
            "zero-tick after-commit same-clock route",
            zero_tick_same_clock,
            "same_epoch after-commit delivery requires min_ticks >= 1",
        )

        def orphan_autonomous_task_nudge(architecture):
            architecture["ablation_profiles"][0]["disabled_ports"].remove("LEARNING.task_nudge")

        rejected(
            "autonomous ablation orphans task nudge",
            orphan_autonomous_task_nudge,
            "required live input LEARNING.task_nudge is orphaned",
        )

        def rewrite_open_rung_predicate(architecture):
            architecture["organs"][0]["experiment_ladder"][0]["predicate"] = "x"

        rejected(
            "unreviewed ladder contract rewrite",
            rewrite_open_rung_predicate,
            "experiment ladder differs from the reviewed preregistered contract",
        )

    def test_clean_parent_import_records_git_root_path_and_blob(self):
        with tempfile.TemporaryDirectory() as tmp_text:
            tmp = Path(tmp_text)
            git_root = tmp / "wayfaring"
            mine = git_root / "06_intelligence/coherence_lattice"
            mine.mkdir(parents=True)
            source = mine / "source.txt"
            source.write_text("mined bytes\n", encoding="utf-8")
            subprocess.run(["git", "init"], cwd=git_root, check=True, capture_output=True)
            subprocess.run(["git", "config", "user.email", "test@example.invalid"], cwd=git_root, check=True)
            subprocess.run(["git", "config", "user.name", "Test"], cwd=git_root, check=True)
            subprocess.run(["git", "add", "source.txt"], cwd=mine, check=True)
            subprocess.run(["git", "commit", "-m", "source"], cwd=git_root, check=True, capture_output=True)

            captured = {}

            def fake_event(packet, actor, kind, payload):
                captured.update({"packet": packet, "actor": actor, "kind": kind, "payload": payload})
                return ROOT / "program/events/fake-event.json"

            args = SimpleNamespace(
                packet="FND-LEAN-MIND-BRIDGES",
                session="session-test",
                source="source.txt",
                destination="AGENT.md",
                source_snapshot=None,
                claim="LM-BODY-RECIPROCAL",
                transformation="object split and re-tier",
            )
            session = {"id": "session-test", "actor": "author-test", "role": "author"}
            with (
                mock.patch.object(CTL, "parent_mine_root", return_value=mine),
                mock.patch.object(CTL, "coord_home", return_value=tmp / "bus"),
                mock.patch.object(CTL, "authorize_session", return_value=(tmp / "session.json", session)),
                mock.patch.object(CTL, "durable_event", side_effect=fake_event),
                redirect_stdout(StringIO()),
            ):
                self.assertEqual(CTL.cmd_import(args), 0)
            source_meta = captured["payload"]["source"]
            self.assertEqual(source_meta["git_root_relative_path"], "06_intelligence/coherence_lattice/source.txt")
            self.assertTrue(source_meta["tracked"])
            self.assertFalse(source_meta["dirty_at_import"])
            self.assertRegex(source_meta["head_blob_oid"], r"^[0-9a-f]{40,64}$")
            self.assertIsNone(source_meta["snapshot_path"])


class FormalFrontierStatusV2Tests(unittest.TestCase):
    """Hostile tests for the four independent, creditless formal-status axes."""

    def fixture(self):
        proof = {"Legacy.Assumed": "assumed", "Legacy.Proven": "proven"}
        claims = {
            "LM-BOUND": {
                "_path": "program/claims/LM-BOUND.json",
                "formalization": {"lean_decls": ["Legacy.Proven"]},
            },
            "LM-UNRESOLVED": {
                "_path": "program/claims/LM-UNRESOLVED.json",
                "formalization": {"lean_decls": ["Missing.Output"]},
            },
        }
        work = {
            "id": "LMFORMAL-9000",
            "work_type": "formalization",
            "queue_state": "submitted",
            "packet_id": "LM-CORE-RIG",
            "focus": {"formal_context": [{
                "declaration": "Legacy.Proven",
                "justification": "input context only",
                "relation": "explicit_unlinked_context",
            }]},
        }
        registry = {"work_items": [work]}
        binding = {
            "binding_version": 1,
            "formal_request_sha256": "a" * 64,
            "request": {},
            "candidate_sources": [{
                "path": "Foundation/New.lean",
                "git_blob_oid": "b" * 40,
                "sha256": "c" * 64,
                "bytes": 7,
            }],
            "declared_outputs": ["New.Output"],
        }
        event = {
            "id": "event-one",
            "kind": "decision",
            "content_sha256": "d" * 64,
            "payload": {
                "decision": "submit_living_mind_work",
                "work_id": work["id"],
                "formal_submission": binding,
            },
        }
        packets = {
            "LM-CORE-RIG": {
                "_path": "program/packets/LM-CORE-RIG.json",
                "write_scope": ["Foundation"],
            }
        }
        return {
            "proof_registry": proof,
            "claims": claims,
            "work_registry": registry,
            "events": {event["id"]: event},
            "packets": packets,
            "legacy_declarations": ["Legacy.Assumed", "Legacy.Proven"],
            "registry_authority": {"projection_sha256": "e" * 64},
            "work_registry_authority": {
                "path": "program/living_mind/work_registry.json",
                "sha256": "6" * 64,
            },
            "work_record_authorities": {
                "LMFORMAL-9000": {
                    "work_id": "LMFORMAL-9000",
                    "queue_state": "submitted",
                    "record_sha256": "7" * 64,
                }
            },
            "cutover_authority": {
                "id": "cutover",
                "base": {"commit": "8" * 40},
                "legacy_registry": {"projection_sha256": "9" * 64},
            },
            "claim_authorities": {
                claim_id: {"path": claim["_path"], "sha256": "f" * 64}
                for claim_id, claim in claims.items()
            },
            "packet_authorities": {
                "LM-CORE-RIG": {
                    "path": "program/packets/LM-CORE-RIG.json",
                    "sha256": "1" * 64,
                }
            },
            "packet_scope_allows": CTL.packet_scope_allows,
        }

    @staticmethod
    def by_decl(projected):
        return {row["declaration"]: row for row in projected["rows"]}

    def test_formal_source_snapshot_scope_excludes_its_tests_and_outputs(self):
        paths = CTL.formal_frontier_source_pathspecs()
        self.assertEqual(paths, sorted(set(paths)))
        self.assertTrue({
            "generated/registry.yaml",
            "program/claims",
            "program/events",
            "program/packets",
            "program/living_mind/work_registry.json",
            "experiments/lm_core/reconciliation/formal_map/formal_submission_cutover.json",
            "experiments/lm_core/reconciliation/formal_map/formal_submission_cutover.schema.json",
        }.issubset(paths))
        self.assertNotIn("foundationctl", paths)
        self.assertFalse(any(path.startswith("tests/") for path in paths))
        self.assertFalse(any("formal_declaration_map" in path for path in paths))
        self.assertFalse(any(path.startswith("generated/living_mind_") for path in paths))

    def test_formal_source_snapshot_ignores_seal_and_test_commits_but_advances_on_input(self):
        with tempfile.TemporaryDirectory() as temporary:
            repo = Path(temporary)

            def git(*args):
                proc = subprocess.run(
                    ["git", *args], cwd=repo, text=True, capture_output=True, check=False
                )
                self.assertEqual(proc.returncode, 0, proc.stderr or proc.stdout)
                return proc.stdout.strip()

            def commit(path_text, content, message):
                path = repo / path_text
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(content, encoding="utf-8")
                git("add", path_text)
                git("commit", "-m", message)
                return git("rev-parse", "HEAD")

            git("init", "-q")
            git("config", "user.name", "formal snapshot test")
            git("config", "user.email", "formal-snapshot@example.invalid")
            first_source = commit("program/claims/A.json", "{}\n", "authority")
            commit("tests/test_projection.py", "# test only\n", "test only")
            sealed = commit(
                "generated/living_mind_inventory.json", "{}\n", "generated seal"
            )

            def exists(commit_id):
                return subprocess.run(
                    ["git", "cat-file", "-e", f"{commit_id}^{{commit}}"],
                    cwd=repo,
                    capture_output=True,
                    check=False,
                ).returncode == 0

            with mock.patch.object(CTL, "commit_exists", side_effect=exists), mock.patch.object(
                CTL, "run_git", side_effect=git
            ):
                self.assertEqual(
                    CTL.formal_frontier_source_snapshot_commit(
                        sealed, ["program/claims"]
                    ),
                    first_source,
                )
                next_source = commit(
                    "program/claims/A.json", '{"changed": true}\n', "authority advances"
                )
                self.assertEqual(
                    CTL.formal_frontier_source_snapshot_commit(
                        next_source, ["program/claims"]
                    ),
                    next_source,
                )

    def test_formal_projection_is_identical_across_pinned_generated_only_descendants(self):
        _errors, _warnings, context = CTL.validate_program(strict=True)
        parent = "2acbfb6ed14948de9670cae06eb9696210062ed1"
        head = "4448ea2a6e243a6a20df29faeb1475b03301a8eb"
        changed_paths = set(
            CTL.run_git("diff", "--name-only", parent, head).splitlines()
        )
        self.assertEqual(
            changed_paths,
            {
                "experiments/lm_core/reconciliation/FORMAL_DECLARATION_MAP_2026-08-07.md",
                "experiments/lm_core/reconciliation/formal_map/formal_declaration_map.json",
                "experiments/lm_core/reconciliation/formal_map/formal_declaration_map.tsv",
                "generated/living_mind_inventory.json",
                "generated/program_graph.json",
                "generated/program_status.md",
            },
        )
        self.assertEqual(
            CTL.formal_frontier_source_snapshot_commit(head),
            CTL.formal_frontier_source_snapshot_commit(parent),
        )
        with mock.patch.object(CTL, "validation_head", return_value=parent):
            before = CTL.stable_json(CTL.living_mind_formal_frontier(context))
        with mock.patch.object(CTL, "validation_head", return_value=head):
            after = CTL.stable_json(CTL.living_mind_formal_frontier(context))
        self.assertEqual(before, after)

    def durable_submission_fixture(self):
        context = prepared_program_context()
        registration = context["events"][
            "20260812T093158Z-LM-CORE-RIG-decision-03a6afba9ccf"
        ]
        head = CTL.event_intro_commit(registration)
        self.assertIsNotNone(head)
        registry_bytes = CTL.committed_file_bytes(
            head, str(CTL.LM_WORK_REGISTRY_PATH.relative_to(ROOT))
        )
        self.assertIsNotNone(registry_bytes)
        historical_registry = json.loads(registry_bytes)
        registry = copy.deepcopy(historical_registry)
        work = CTL.living_mind_work_index(registry)["LMFORMAL-0011"]
        self.assertEqual(work["queue_state"], "ready")
        work["queue_state"] = "submitted"
        context = copy.deepcopy(context)
        context["living_mind_work_registry"] = historical_registry
        context["events"] = {
            event_id: event
            for event_id, event in context["events"].items()
            if "formal_submission" not in event.get("payload", {})
        }
        context_sha256 = "a" * 64
        authority, request_profile, _profile = CTL.formal_candidate_authority_at_commit(head)
        authority["context_sha256"] = context_sha256
        source_path = "Foundation/Rung0_Substrate/FiedlerEdgeIntegrity.lean"
        source_meta = CTL.committed_tree_blob_inventory(head, [source_path])[source_path]
        source = {
            "path": source_path,
            "git_blob_oid": source_meta[0],
            "sha256": source_meta[1],
            "bytes": source_meta[2],
        }
        substance = {
            "schema_version": 1,
            "kind": "living_mind_creditless_formal_check_request",
            "idempotency_key": "formal-status-v2-test",
            "authority": authority,
            "identity": {
                "actor": "formal-status-v2-test",
                "provider": "other",
                "model": "test-model",
                "session_id": "test-session",
                "work_id": work["id"],
                "claim_id": "test-claim",
                "execution_id": "test-execution",
                "packet": work["packet_id"],
            },
            "profile": request_profile,
            "candidate": {
                "sources": [source],
                "declarations": ["Foundation.Test.FutureDeclaration"],
            },
            "execution_authorized": False,
            "credit": False,
            "promotion": False,
            "theorem_status_granted": False,
        }
        trusted = CTL._load_trusted_executor_module()
        digest = trusted.formal_request_digest(substance)
        request = {**substance, "request_id": digest, "request_sha256": digest}
        trusted.validate_formal_request_shape(request)
        event = {
            "id": "20990101T000000Z-LM-CORE-RIG-decision-formaltest",
            "kind": "decision",
            "packet": work["packet_id"],
            "actor": substance["identity"]["actor"],
            "commit": head,
            "content_sha256": "b" * 64,
            "_path": "program/events/20990101T000000Z-LM-CORE-RIG-decision-formaltest.json",
            "payload": {
                "session": substance["identity"]["session_id"],
                "role": "integrator",
                "provider": substance["identity"]["provider"],
                "model": substance["identity"]["model"],
                "decision": "submit_living_mind_work",
                "work_id": work["id"],
                "claim_id": substance["identity"]["claim_id"],
                "execution_id": substance["identity"]["execution_id"],
                "previous_queue_state": "ready",
                "queue_state": "submitted",
                "worker_status": "complete",
                "summary": "test durable formal submission",
                "authority_commit": head,
                "context_sha256": context_sha256,
                "credit": False,
                "formal_submission": {
                    "binding_version": 1,
                    "formal_request_sha256": digest,
                    "request": request,
                    "candidate_sources": [source],
                    "declared_outputs": ["Foundation.Test.FutureDeclaration"],
                },
            },
        }
        return context, registry, event

    def test_historical_submission_fixture_excludes_all_later_real_submissions(self):
        errors, warnings, live_context = CTL.validate_program(strict=True)
        self.assertEqual((errors, warnings), ([], []))
        real_submission_ids = {
            event_id
            for event_id, event in live_context["events"].items()
            if "formal_submission" in event.get("payload", {})
        }
        self.assertGreaterEqual(len(real_submission_ids), 2)

        context, registry, event = self.durable_submission_fixture()
        self.assertFalse(
            any(
                "formal_submission" in existing.get("payload", {})
                for existing in context["events"].values()
            )
        )
        self.assertEqual(
            self.validate_formal_submissions(
                {**context["events"], event["id"]: event}, registry
            ),
            [],
        )

    @staticmethod
    def validate_formal_submissions(events, registry):
        real_intro = CTL.event_intro_commit

        def synthetic_intro(event):
            if str(event.get("id", "")).startswith("20990101T000000Z-"):
                return event.get("commit")
            return real_intro(event)

        with mock.patch.object(CTL, "event_intro_commit", side_effect=synthetic_intro):
            return CTL.living_mind_formal_submission_binding_errors(events, registry)

    @staticmethod
    def reseal_event_request(event):
        trusted = CTL._load_trusted_executor_module()
        request = event["payload"]["formal_submission"]["request"]
        digest = trusted.formal_request_digest(request)
        request["request_id"] = digest
        request["request_sha256"] = digest
        event["payload"]["formal_submission"]["formal_request_sha256"] = digest
        event["payload"]["formal_submission"]["candidate_sources"] = copy.deepcopy(
            request["candidate"]["sources"]
        )
        event["payload"]["formal_submission"]["declared_outputs"] = list(
            request["candidate"]["declarations"]
        )

    def test_A01_A02_A18_A19_independent_statuses_and_legacy_boundary(self):
        projected = CTL.project_formal_frontier(**self.fixture())
        rows = self.by_decl(projected)
        self.assertEqual(
            (
                rows["Legacy.Assumed"]["kernel_status"],
                rows["Legacy.Assumed"]["work_status"],
                rows["Legacy.Assumed"]["claim_link_status"],
                rows["Legacy.Assumed"]["packet_scope_status"],
            ),
            ("assumed", "legacy_unlinked", "claim_orphaned", "unknown_no_candidate_source_binding"),
        )
        self.assertEqual(rows["New.Output"]["kernel_status"], "not_registered")
        self.assertEqual(rows["New.Output"]["work_status"], "mapped_submitted")
        self.assertEqual(
            rows["New.Output"]["authority"]["work_status"]["records"][0]["work_id"],
            "LMFORMAL-9000",
        )
        self.assertEqual(
            rows["Legacy.Assumed"]["authority"]["work_status"]["cutover"]["id"],
            "cutover",
        )
        self.assertEqual(rows["Missing.Output"]["claim_link_status"], "unresolved_claim_reference")
        self.assertEqual(rows["Missing.Output"]["work_status"], "missing_no_durable_relation")

    def test_A04_context_is_reverse_index_only(self):
        fixture = self.fixture()
        projected = CTL.project_formal_frontier(**fixture)
        row = self.by_decl(projected)["Legacy.Proven"]
        self.assertEqual(row["context_work_ids"], ["LMFORMAL-9000"])
        self.assertEqual(row["work_status"], "legacy_unlinked")
        fixture["work_registry"]["work_items"][0]["focus"]["formal_context"] = []
        changed = self.by_decl(CTL.project_formal_frontier(**fixture))["Legacy.Proven"]
        self.assertEqual(changed["work_status"], row["work_status"])
        self.assertEqual(changed["claim_link_status"], row["claim_link_status"])

    def test_A03_completed_legacy_work_without_relation_creates_no_edge(self):
        fixture = self.fixture()
        before = CTL.stable_json(CTL.project_formal_frontier(**fixture))
        fixture["work_registry"]["work_items"].append({
            "id": "LMFORMAL-8999",
            "work_type": "formalization",
            "queue_state": "complete",
            "packet_id": "LM-CORE-RIG",
            "focus": {"formal_context": []},
        })
        fixture["work_record_authorities"]["LMFORMAL-8999"] = {
            "work_id": "LMFORMAL-8999",
            "queue_state": "complete",
            "record_sha256": "4" * 64,
        }
        after = CTL.stable_json(CTL.project_formal_frontier(**fixture))
        self.assertEqual(before, after)

    def test_A08_projector_is_independent_of_historical_prose_and_filesystem(self):
        fixture = self.fixture()
        with mock.patch.object(Path, "read_bytes", side_effect=AssertionError("filesystem read")):
            projected = CTL.project_formal_frontier(**fixture)
        self.assertEqual(self.by_decl(projected)["Legacy.Proven"]["kernel_status"], "proven")

    def test_A05_A21_one_excluded_source_makes_whole_cohort_outside(self):
        fixture = self.fixture()
        sources = fixture["events"]["event-one"]["payload"]["formal_submission"]["candidate_sources"]
        sources.append({
            "path": "experiments/outside.lean",
            "git_blob_oid": "2" * 40,
            "sha256": "3" * 64,
            "bytes": 8,
        })
        rows = self.by_decl(CTL.project_formal_frontier(**fixture))
        self.assertEqual(rows["New.Output"]["packet_scope_status"], "outside_current_scope")

    def test_A06_duplicate_relation_is_ambiguous_not_latest_wins(self):
        fixture = self.fixture()
        second_work = copy.deepcopy(fixture["work_registry"]["work_items"][0])
        second_work["id"] = "LMFORMAL-9001"
        fixture["work_registry"]["work_items"].append(second_work)
        fixture["work_record_authorities"]["LMFORMAL-9001"] = {
            "work_id": "LMFORMAL-9001",
            "queue_state": "submitted",
            "record_sha256": "8" * 64,
        }
        second = copy.deepcopy(fixture["events"]["event-one"])
        second["id"] = "event-two"
        second["content_sha256"] = "4" * 64
        second["payload"]["work_id"] = second_work["id"]
        second["payload"]["formal_submission"]["formal_request_sha256"] = "5" * 64
        fixture["events"][second["id"]] = second
        row = self.by_decl(CTL.project_formal_frontier(**fixture))["New.Output"]
        self.assertEqual(row["work_status"], "ambiguous_multiple_relations")
        self.assertEqual(row["packet_scope_status"], "ambiguous_source_binding")

    def test_A07_missing_packet_is_explicit_unknown(self):
        fixture = self.fixture()
        fixture["packets"].clear()
        row = self.by_decl(CTL.project_formal_frontier(**fixture))["New.Output"]
        self.assertEqual(row["packet_scope_status"], "unknown_missing_packet")

    def test_legal_retired_work_is_explicit_not_a_projection_crash(self):
        fixture = self.fixture()
        fixture["work_registry"]["work_items"][0]["queue_state"] = "retired"
        fixture["work_record_authorities"]["LMFORMAL-9000"]["queue_state"] = "retired"
        row = self.by_decl(CTL.project_formal_frontier(**fixture))["New.Output"]
        self.assertEqual(row["work_status"], "mapped_retired")

    def test_A23_A24_closed_vocabularies_and_credit_never_true(self):
        fixture = self.fixture()
        fixture["work_registry"]["work_items"][0]["queue_state"] = "free_form"
        with self.assertRaisesRegex(CTL.FormalProjectionError, "queue state"):
            CTL.project_formal_frontier(**fixture)
        fixture = self.fixture()
        projected = CTL.project_formal_frontier(**fixture)
        self.assertEqual(projected["summary"]["credit_true_total"], 0)
        self.assertTrue(all(not any(row["credit"].values()) for row in projected["rows"]))
        self.assertEqual(
            set(projected["status_vocabularies"]),
            {"kernel_status", "work_status", "claim_link_status", "packet_scope_status"},
        )

    def test_A25_input_order_is_byte_deterministic(self):
        fixture = self.fixture()
        first = CTL.stable_json(CTL.project_formal_frontier(**fixture))
        fixture["proof_registry"] = dict(reversed(list(fixture["proof_registry"].items())))
        fixture["claims"] = dict(reversed(list(fixture["claims"].items())))
        fixture["events"] = dict(reversed(list(fixture["events"].items())))
        second = CTL.stable_json(CTL.project_formal_frontier(**fixture))
        self.assertEqual(first, second)

    def test_A14_A27_submission_binding_shape_is_exact_and_nonempty(self):
        binding = self.fixture()["events"]["event-one"]["payload"]["formal_submission"]
        self.assertEqual(CTL.formal_submission_binding_shape_errors(binding, "event"), [])
        for mutation, needle in (
            ({**binding, "formal_request_sha256": "bad"}, "digest"),
            ({key: value for key, value in binding.items() if key != "candidate_sources"}, "fields"),
            ({**binding, "candidate_sources": []}, "nonempty"),
            ({**binding, "declared_outputs": []}, "declared outputs"),
        ):
            with self.subTest(needle=needle):
                errors = CTL.formal_submission_binding_shape_errors(mutation, "event")
                self.assertTrue(any(needle in error for error in errors), errors)

    def test_formal_release_binding_policy_is_total_over_status_product(self):
        expected = {
            ("complete", "submitted"): CTL.FORMAL_RELEASE_BINDING_REQUIRED,
            ("paused", "paused"): CTL.FORMAL_RELEASE_BINDING_FORBIDDEN,
            ("blocked", "blocked"): CTL.FORMAL_RELEASE_BINDING_FORBIDDEN,
            ("failed", "blocked"): CTL.FORMAL_RELEASE_BINDING_FORBIDDEN,
        }
        statuses = (None, "complete", "paused", "blocked", "failed", "unknown")
        queues = (None, "ready", "submitted", "paused", "blocked", "complete")
        for status in statuses:
            for queue in queues:
                with self.subTest(status=status, queue=queue):
                    self.assertEqual(
                        CTL.formal_release_binding_policy(
                            "formalization", status, queue
                        ),
                        expected.get(
                            (status, queue), CTL.FORMAL_RELEASE_BINDING_INVALID
                        ),
                    )
        for work_type in (None, "infrastructure", "experiment", "formal"):
            self.assertEqual(
                CTL.formal_release_binding_policy(
                    work_type, "complete", "submitted"
                ),
                CTL.FORMAL_RELEASE_BINDING_OUTSIDE,
            )

    def test_formal_release_binding_presence_matrix(self):
        binding = self.fixture()["events"]["event-one"]["payload"][
            "formal_submission"
        ]

        def errors(status, queue, marker="absent", work_type="formalization"):
            payload = {"worker_status": status, "queue_state": queue}
            if marker != "absent":
                payload["formal_submission"] = marker
            return CTL.formal_release_event_binding_errors(
                {"payload": payload}, {"work_type": work_type}, "release"
            )

        self.assertEqual(errors("complete", "submitted", binding), [])
        for marker in ("absent", None, {}):
            with self.subTest(required_binding=marker):
                self.assertTrue(errors("complete", "submitted", marker))
        for status, queue in (
            ("paused", "paused"),
            ("blocked", "blocked"),
            ("failed", "blocked"),
        ):
            self.assertEqual(errors(status, queue), [])
            for marker in (None, {}, binding):
                with self.subTest(status=status, forbidden_binding=marker):
                    self.assertTrue(errors(status, queue, marker))
        self.assertTrue(errors("complete", "blocked"))
        self.assertEqual(
            errors("complete", "submitted", "absent", "infrastructure"), []
        )
        self.assertTrue(
            errors("complete", "submitted", binding, "infrastructure")
        )

    def test_negative_formal_releases_roundtrip_without_entering_candidate_census(self):
        context, registry, template = self.durable_submission_fixture()
        base_events = dict(context["events"])
        for index, (status, queue) in enumerate((
            ("paused", "paused"),
            ("blocked", "blocked"),
            ("failed", "blocked"),
        ), start=1):
            with self.subTest(status=status):
                event = copy.deepcopy(template)
                event["id"] = f"20990101T000000Z-LM-CORE-RIG-decision-negative{index}"
                event["_path"] = f"program/events/{event['id']}.json"
                event["payload"]["worker_status"] = status
                event["payload"]["queue_state"] = queue
                event["payload"].pop("formal_submission")
                self.assertEqual(
                    self.validate_formal_submissions(
                        {**base_events, event["id"]: event}, registry
                    ),
                    [],
                )

                attached = copy.deepcopy(event)
                attached["payload"]["formal_submission"] = copy.deepcopy(
                    template["payload"]["formal_submission"]
                )
                errors = self.validate_formal_submissions(
                    {**base_events, attached["id"]: attached}, registry
                )
                self.assertTrue(any("forbidden" in error for error in errors), errors)

        missing = copy.deepcopy(template)
        del missing["payload"]["formal_submission"]
        errors = self.validate_formal_submissions(
            {**base_events, missing["id"]: missing}, registry
        )
        self.assertTrue(any("formal_submission" in error for error in errors), errors)
        mismatch = copy.deepcopy(missing)
        mismatch["payload"]["queue_state"] = "blocked"
        errors = self.validate_formal_submissions(
            {**base_events, mismatch["id"]: mismatch}, registry
        )
        self.assertTrue(any("invalid formal release status tuple" in error for error in errors), errors)

    def test_A28_A29_formal_request_argument_is_mandatory_only_for_complete_formal(self):
        context = {"living_mind_work_registry": {"work_items": []}, "events": {}}
        claim = {"context_sha256": "a" * 64}
        session = {"actor": "worker", "provider": "openai", "model": "test", "role": "integrator"}
        work = {"id": "LMFORMAL-9000", "work_type": "formalization", "packet_id": "LM-CORE-RIG"}
        with tempfile.TemporaryDirectory() as temporary, mock.patch.object(
            CTL, "coord_home", return_value=Path(temporary)
        ), mock.patch.object(
            CTL, "authorize_work_claim", return_value=(Path(temporary) / "claim", claim, work, session)
        ):
            with self.assertRaisesRegex(CTL.ProgramError, "requires --formal-request-id"):
                CTL.release_living_mind_work(
                    context, "claim", "session", "execution", "complete", "done", "key"
                )
            for index, status in enumerate(("paused", "blocked", "failed"), start=2):
                with self.subTest(status=status), self.assertRaisesRegex(
                    CTL.ProgramError, "legal only"
                ):
                    CTL.release_living_mind_work(
                        context,
                        "claim",
                        "session",
                        "execution",
                        status,
                        status,
                        f"key{index}",
                        "b" * 64,
                    )
            work["work_type"] = "infrastructure"
            with self.assertRaisesRegex(CTL.ProgramError, "legal only"):
                CTL.release_living_mind_work(
                    context, "claim", "session", "execution", "complete", "done", "key3", "c" * 64
                )

    def test_blocked_formal_release_journal_replays_without_candidate_binding(self):
        context, _registry, _template = self.durable_submission_fixture()
        work = copy.deepcopy(
            CTL.living_mind_work_index(context["living_mind_work_registry"])[
                "LMFORMAL-0011"
            ]
        )
        self.assertEqual(work["queue_state"], "ready")
        claim = {"context_sha256": "a" * 64, "work_id": work["id"]}
        session = {
            "actor": "formal-negative-test",
            "provider": "openai",
            "model": "test-model",
            "role": "integrator",
        }
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            claim_path = home / "work_claims" / "claim.json"
            claim_path.parent.mkdir(parents=True)
            claim_path.write_text(CTL.stable_json({"status": "active"}), encoding="utf-8")
            with (
                mock.patch.object(CTL, "coord_home", return_value=home),
                mock.patch.object(CTL, "bus_lock", return_value=mock.MagicMock()),
                mock.patch.object(CTL, "existing_idempotent_response", return_value=None),
                mock.patch.object(
                    CTL,
                    "authorize_work_claim",
                    return_value=(claim_path, claim, work, session),
                ),
                mock.patch.object(CTL, "atomic_write_group"),
            ):
                response = CTL.release_living_mind_work(
                    context,
                    "claim",
                    "session",
                    "execution",
                    "blocked",
                    "blocked formal candidate; no theorem submission",
                    "negative-formal-journal",
                )
            self.assertEqual(
                (response["status"], response["queue_state"]),
                ("blocked", "blocked"),
            )
            operation_paths = list((home / "operations").glob("*.json"))
            self.assertEqual(len(operation_paths), 1)
            operation = CTL.read_json(operation_paths[0])
            self.assertEqual(operation["state"], "complete")
            writes = operation["recovery"]["writes"]
            registry_write = next(
                row for row in writes
                if row["root"] == "repository"
                and row["path"] == "program/living_mind/work_registry.json"
            )
            event_write = next(
                row for row in writes
                if row["root"] == "repository"
                and row["path"].startswith("program/events/")
            )
            prospective = json.loads(registry_write["postimage"])
            event = json.loads(event_write["postimage"])
            event["_path"] = event_write["path"]
            self.assertNotIn("formal_submission", event["payload"])
            self.assertEqual(
                CTL.living_mind_work_index(prospective)[work["id"]]["queue_state"],
                "blocked",
            )
            self.assertEqual(
                self.validate_formal_submissions(
                    {**context["events"], event["id"]: event}, prospective
                ),
                [],
            )

    def test_A09_A13_durable_request_revalidates_every_authority_axis(self):
        context, registry, event = self.durable_submission_fixture()
        events = {**context["events"], event["id"]: event}
        self.assertEqual(self.validate_formal_submissions(events, registry), [])
        mutations = (
            ("identity", lambda request: request["identity"].__setitem__("claim_id", "other")),
            ("context", lambda request: request["authority"].__setitem__("context_sha256", "c" * 64)),
            ("work registry", lambda request: request["authority"].__setitem__("work_registry_sha256", "d" * 64)),
            ("formal registry", lambda request: request["authority"].__setitem__("formal_registry_sha256", "e" * 64)),
            ("profile digest", lambda request: request["authority"].__setitem__("profile_sha256", "f" * 64)),
            ("profile", lambda request: request["profile"].__setitem__("timeout_seconds", 599)),
            ("candidate", lambda request: request["candidate"]["sources"][0].__setitem__("sha256", "1" * 64)),
        )
        for label, mutate in mutations:
            with self.subTest(label=label):
                changed = copy.deepcopy(event)
                mutate(changed["payload"]["formal_submission"]["request"])
                self.reseal_event_request(changed)
                errors = self.validate_formal_submissions(
                    {**context["events"], changed["id"]: changed}, registry
                )
                self.assertTrue(errors, label)

    def test_A10_session_and_execution_mismatch_fail_after_resealing(self):
        context, registry, event = self.durable_submission_fixture()
        for field in ("session_id", "execution_id"):
            with self.subTest(field=field):
                changed = copy.deepcopy(event)
                changed["payload"]["formal_submission"]["request"]["identity"][field] = (
                    f"forged-{field}"
                )
                self.reseal_event_request(changed)
                errors = self.validate_formal_submissions(
                    {**context["events"], changed["id"]: changed}, registry
                )
                self.assertTrue(
                    any("identity mismatch" in error for error in errors), errors
                )

    def test_A11_submission_commit_payload_and_sealed_authority_are_one_chain(self):
        _context, _registry, event = self.durable_submission_fixture()
        binding = event["payload"]["formal_submission"]
        head = binding["request"]["authority"]["commit"]
        with mock.patch.object(CTL, "event_intro_commit", return_value=head):
            self.assertEqual(
                CTL.formal_submission_event_causal_errors(event, binding, "event"),
                [],
            )
            changed = copy.deepcopy(event)
            changed["commit"] = "1" * 40
            errors = CTL.formal_submission_event_causal_errors(
                changed, changed["payload"]["formal_submission"], "event"
            )
            self.assertTrue(any("event commit differs" in error for error in errors), errors)
            changed = copy.deepcopy(event)
            changed["payload"]["authority_commit"] = "2" * 40
            errors = CTL.formal_submission_event_causal_errors(
                changed, changed["payload"]["formal_submission"], "event"
            )
            self.assertTrue(any("payload authority differs" in error for error in errors), errors)
        with mock.patch.object(CTL, "event_intro_commit", return_value="3" * 40), mock.patch.object(
            CTL, "commit_is_ancestor", return_value=False
        ):
            errors = CTL.formal_submission_event_causal_errors(event, binding, "event")
        self.assertTrue(any("not ancestral" in error for error in errors), errors)

    def test_A11_request_tree_drift_fails_after_resealing(self):
        context, registry, event = self.durable_submission_fixture()
        changed = copy.deepcopy(event)
        changed["payload"]["formal_submission"]["request"]["authority"]["tree"] = (
            "4" * 40
        )
        self.reseal_event_request(changed)
        errors = self.validate_formal_submissions(
            {**context["events"], changed["id"]: changed}, registry
        )
        self.assertTrue(any("authority mismatch" in error for error in errors), errors)

    def test_A12_context_work_and_packet_mismatch_fail_after_resealing(self):
        context, registry, event = self.durable_submission_fixture()
        mutations = (
            ("context", lambda request: request["authority"].__setitem__("context_sha256", "5" * 64)),
            ("work", lambda request: request["identity"].__setitem__("work_id", "LMFORMAL-9999")),
            ("packet", lambda request: request["identity"].__setitem__("packet", "OTHER-PACKET")),
        )
        for label, mutate in mutations:
            with self.subTest(label=label):
                changed = copy.deepcopy(event)
                mutate(changed["payload"]["formal_submission"]["request"])
                self.reseal_event_request(changed)
                errors = self.validate_formal_submissions(
                    {**context["events"], changed["id"]: changed}, registry
                )
                self.assertTrue(errors, label)

    def test_formal_referee_rejects_candidate_source_drift_at_review_commit(self):
        _context, _registry, event = self.durable_submission_fixture()
        payload = event["payload"]
        reviewed_commit = payload["authority_commit"]
        self.assertEqual(
            CTL.formal_submission_candidate_review_errors(
                payload, reviewed_commit, "review"
            ),
            [],
        )
        source = payload["formal_submission"]["candidate_sources"][0]
        with mock.patch.object(
            CTL,
            "committed_tree_blob_inventory",
            return_value={
                source["path"]: (source["git_blob_oid"], "6" * 64, source["bytes"])
            },
        ):
            errors = CTL.formal_submission_candidate_review_errors(
                payload, reviewed_commit, "review"
            )
        self.assertTrue(any("exact submitted candidate source" in error for error in errors), errors)

    def test_A15_A16_reuse_and_missing_binding_fail_closed(self):
        context, registry, event = self.durable_submission_fixture()
        duplicate = copy.deepcopy(event)
        duplicate["id"] += "-duplicate"
        duplicate["_path"] = duplicate["_path"].replace(".json", "-duplicate.json")
        errors = self.validate_formal_submissions(
            {**context["events"], event["id"]: event, duplicate["id"]: duplicate},
            registry,
        )
        self.assertTrue(any("already used" in error for error in errors), errors)
        missing = copy.deepcopy(event)
        del missing["payload"]["formal_submission"]
        errors = self.validate_formal_submissions(
            {**context["events"], missing["id"]: missing}, registry
        )
        self.assertTrue(any("formal_submission" in error for error in errors), errors)

    def test_A17_exact_legacy_allowlist_and_A20_creditless_checker_absence(self):
        errors, warnings, context = CTL.validate_program(strict=True)
        self.assertEqual((errors, warnings), ([], []))
        manifest = CTL.read_json(CTL.LM_FORMAL_CUTOVER_PATH)
        self.assertEqual(len(manifest["legacy_submission_events"]), 9)
        self.assertEqual(
            manifest["legacy_formal_work_ids"],
            [f"LMFORMAL-{index:04d}" for index in range(1, 10)],
        )
        # The immutable cutover is the sole binding-less exception.  Every
        # allowlisted row has candidate-submission status, and none can be
        # mistaken for one of the newly lawful negative releases.
        for row in manifest["legacy_submission_events"]:
            legacy = context["events"][row["event_id"]]
            payload = legacy["payload"]
            self.assertEqual(
                CTL.formal_release_binding_policy(
                    "formalization",
                    payload["worker_status"],
                    payload["queue_state"],
                ),
                CTL.FORMAL_RELEASE_BINDING_REQUIRED,
            )
            self.assertNotIn("formal_submission", payload)
        fixture = self.fixture()
        row = self.by_decl(CTL.project_formal_frontier(**fixture))["New.Output"]
        self.assertEqual(row["packet_scope_status"], "within_current_scope")
        self.assertFalse(any(row["credit"].values()))

    def test_A22_cutover_corruption_and_unknown_formal_event_fail_closed(self):
        context, registry, event = self.durable_submission_fixture()
        unknown = copy.deepcopy(event)
        unknown["payload"]["work_id"] = "LMFORMAL-9999"
        errors = self.validate_formal_submissions(
            {**context["events"], unknown["id"]: unknown}, registry
        )
        self.assertTrue(any("outside known formal work" in error for error in errors), errors)
        real_read_json = CTL.read_json
        manifest = copy.deepcopy(real_read_json(CTL.LM_FORMAL_CUTOVER_PATH))
        manifest["base"]["tree"] = "0" * 40

        def changed_read_json(path):
            return manifest if path == CTL.LM_FORMAL_CUTOVER_PATH else real_read_json(path)

        with mock.patch.object(CTL, "read_json", side_effect=changed_read_json):
            errors = self.validate_formal_submissions(
                context["events"], context["living_mind_work_registry"]
            )
        self.assertTrue(any("base tree mismatch" in error for error in errors), errors)

    def test_A22_cutover_cannot_advance_and_reclassify_prospective_history(self):
        errors, warnings, context = CTL.validate_program(strict=True)
        self.assertEqual((errors, warnings), ([], []))
        real_inventory = CTL.committed_tree_blob_inventory
        head = CTL.validation_head()
        cutover_paths = {
            str(CTL.LM_FORMAL_CUTOVER_PATH.relative_to(ROOT)),
            str(CTL.LM_FORMAL_CUTOVER_SCHEMA_PATH.relative_to(ROOT)),
        }

        def advanced_inventory(commit, paths):
            result = real_inventory(commit, paths)
            if commit == head and set(paths) == cutover_paths:
                result = dict(result)
                path = sorted(cutover_paths)[0]
                blob, _digest, size = result[path]
                result[path] = (blob, "0" * 64, size)
            return result

        with mock.patch.object(
            CTL, "committed_tree_blob_inventory", side_effect=advanced_inventory
        ):
            errors = CTL.living_mind_formal_submission_binding_errors(
                context["events"], context["living_mind_work_registry"]
            )
        self.assertTrue(
            any("differs from immutable introduction" in error for error in errors),
            errors,
        )

    def test_A04_real_context_shape_is_rejected_when_malformed(self):
        fixture = self.fixture()
        fixture["work_registry"]["work_items"][0]["focus"]["formal_context"][0][
            "relation"
        ] = "invented_relation"
        with self.assertRaisesRegex(CTL.FormalProjectionError, "unknown relation"):
            CTL.project_formal_frontier(**fixture)

    def test_A15_idempotency_identity_includes_formal_request(self):
        context = {"living_mind_work_registry": {"work_items": []}, "events": {}}
        captured = []

        def capture(_home, _session, _tool, _key, request):
            captured.append(request)
            raise CTL.ProgramError("stop after idempotency identity")

        with tempfile.TemporaryDirectory() as temporary, mock.patch.object(
            CTL, "coord_home", return_value=Path(temporary)
        ), mock.patch.object(CTL, "existing_idempotent_response", side_effect=capture):
            for digest in ("2" * 64, "3" * 64):
                with self.assertRaisesRegex(CTL.ProgramError, "stop after"):
                    CTL.release_living_mind_work(
                        context, "claim", "session", "execution", "complete", "done", "same-key", digest
                    )
        self.assertNotEqual(captured[0], captured[1])
        self.assertEqual([row["formal_request_id"] for row in captured], ["2" * 64, "3" * 64])

    def test_A26_historical_candidate_validation_never_retargets_live_bytes(self):
        context, registry, event = self.durable_submission_fixture()
        with mock.patch.object(
            CTL,
            "authority_blob_binding",
            side_effect=AssertionError("live retarget attempted"),
        ):
            errors = self.validate_formal_submissions(
                {**context["events"], event["id"]: event}, registry
            )
        self.assertEqual(errors, [])

    def test_MCP_formal_completion_is_explicitly_CLI_only_and_fail_closed(self):
        source = (
            ROOT / "experiments/lm_core/command_center/mcp_server.py"
        ).read_text(encoding="utf-8")
        self.assertIn(
            "def work_release(status: str, summary: str, idempotency_key: str)", source
        )
        self.assertNotIn("def work_release(formal_request", source)
        context = {"living_mind_work_registry": {"work_items": []}, "events": {}}
        claim = {"context_sha256": "a" * 64}
        session = {"actor": "mcp", "provider": "other", "model": "mcp", "role": "integrator"}
        work = {"id": "LMFORMAL-9000", "work_type": "formalization", "packet_id": "LM-CORE-RIG"}
        with tempfile.TemporaryDirectory() as temporary, mock.patch.object(
            CTL, "coord_home", return_value=Path(temporary)
        ), mock.patch.object(
            CTL, "authorize_work_claim", return_value=(Path(temporary) / "claim", claim, work, session)
        ):
            with self.assertRaisesRegex(CTL.ProgramError, "requires --formal-request-id"):
                CTL.release_living_mind_work(
                    context, "claim", "session", "execution", "complete", "mcp cannot supply", "mcp-key"
                )

    def test_A30_generated_surfaces_are_byte_current(self):
        render = subprocess.run(
            [str(ROOT / "foundationctl"), "render", "--check"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(render.returncode, 0, render.stdout + render.stderr)
        formal_map = subprocess.run(
            [
                sys.executable,
                str(ROOT / "experiments/lm_core/reconciliation/formal_map/build_formal_declaration_map.py"),
                "--check",
            ],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(formal_map.returncode, 0, formal_map.stdout + formal_map.stderr)

    def test_A09_A14_positive_release_publishes_full_revalidated_request(self):
        context, _registry, event = self.durable_submission_fixture()
        request = event["payload"]["formal_submission"]["request"]
        digest = request["request_sha256"]
        work = copy.deepcopy(
            CTL.living_mind_work_index(context["living_mind_work_registry"])["LMFORMAL-0011"]
        )
        claim = {
            "work_id": work["id"],
            "context_sha256": request["authority"]["context_sha256"],
            "registry_sha256": CTL.sha256_file(CTL.LM_WORK_REGISTRY_PATH),
        }
        session = {
            **request["identity"],
            "role": "integrator",
        }
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary)
            request_path = home / "formal_requests" / f"{digest}.json"
            request_path.parent.mkdir(parents=True)
            request_path.write_text(CTL.stable_json(request), encoding="utf-8")
            claim_path = home / "work_claims" / "test-claim.json"
            atomic_group = mock.Mock()
            real_run_git = CTL.run_git
            authority_commit = request["authority"]["commit"]

            def run_at_authority(*args, **kwargs):
                if args == ("rev-parse", "HEAD"):
                    return authority_commit
                if args == ("rev-parse", "HEAD^{tree}"):
                    return real_run_git("rev-parse", f"{authority_commit}^{{tree}}")
                return real_run_git(*args, **kwargs)

            def binding_at_authority(path_text, head):
                self.assertEqual(head, authority_commit)
                metadata = CTL.committed_tree_blob_inventory(head, [path_text]).get(
                    path_text
                )
                self.assertIsNotNone(metadata)
                source = {
                    "path": path_text,
                    "git_blob_oid": metadata[0],
                    "sha256": metadata[1],
                    "bytes": metadata[2],
                }
                return {
                    **source,
                    "handle": hashlib.sha256(
                        (
                            f"lm-source-v1\0{head}\0{path_text}\0"
                            f"{source['git_blob_oid']}"
                        ).encode("utf-8")
                    ).hexdigest(),
                }

            with (
                mock.patch.object(CTL, "coord_home", return_value=home),
                mock.patch.object(CTL, "run_git", side_effect=run_at_authority),
                mock.patch.object(
                    CTL, "authority_blob_binding", side_effect=binding_at_authority
                ),
                mock.patch.object(CTL, "bus_lock", return_value=mock.MagicMock()),
                mock.patch.object(CTL, "existing_idempotent_response", return_value=None),
                mock.patch.object(
                    CTL,
                    "authorize_work_claim",
                    return_value=(claim_path, claim, work, session),
                ),
                mock.patch.object(CTL, "recovery_write_plan", return_value={}),
                mock.patch.object(CTL, "begin_idempotent_operation", return_value=home / "op.json"),
                mock.patch.object(CTL, "atomic_write_group", atomic_group),
                mock.patch.object(CTL, "finish_idempotent_operation"),
            ):
                response = CTL.release_living_mind_work(
                    context,
                    "test-claim",
                    request["identity"]["session_id"],
                    request["identity"]["execution_id"],
                    "complete",
                    "positive durable submission",
                    "positive-release",
                    digest,
                )
        self.assertEqual(response["queue_state"], "submitted")
        published = atomic_group.call_args.args[0]
        event_payload = json.loads(published[1][1])["payload"]
        self.assertEqual(event_payload["formal_submission"]["request"], request)
        self.assertEqual(event_payload["formal_submission"]["formal_request_sha256"], digest)

    def test_generated_board_exposes_typed_rows_without_credit(self):
        errors, warnings, context = CTL.validate_program(strict=True)
        self.assertEqual((errors, warnings), ([], []))
        status = CTL.generated_living_mind_status(context)
        inventory = CTL.living_mind_inventory(context)
        self.assertIn("## Formal frontier (derived, creditless)", status)
        self.assertEqual(inventory["formal_frontier"]["summary"]["credit_true_total"], 0)
        self.assertEqual(
            len(inventory["formal_frontier"]["rows"]),
            inventory["formal_frontier"]["summary"]["rows"],
        )


if __name__ == "__main__":
    unittest.main()
